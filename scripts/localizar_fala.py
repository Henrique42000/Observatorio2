#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  🎯 LOCALIZAR FALA — OBSERVATÓRIO 2026                                     ║
║  Dá o instante REAL em que uma citação começa a ser falada.                ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Por que isto existe: a legenda automática do YouTube carimba um cue pelo    ║
║  tempo em que ele COMEÇA, e uma citação no meio de um bloco longo herda o    ║
║  tempo do bloco — vários segundos antes de ser dita. Este script reconstrói  ║
║  a linha de tempo palavra a palavra a partir de `segments_ts_<ID>.json` (ou  ║
║  do VTT) e devolve o início exato de cada ocorrência, com a margem de        ║
║  erro do próprio caption.                                                    ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  USO:                                                                       ║
║    python scripts/localizar_fala.py <VIDEO_ID> "trecho da fala"             ║
║    python scripts/localizar_fala.py <VIDEO_ID> --checar dossie.md           ║
║      (audita todos os [hh:mm:ss] citados no arquivo contra a fonte)         ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import sys
import os
import re
import json
import argparse
import unicodedata

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
TRANSCRIPTS_DIR = os.path.join(BASE_DIR, "dados", "transcripts")
SUBS_DIR = os.path.join(BASE_DIR, "dados", "subs")

# Resolução do próprio caption: o cue cobre uma janela de fala, não um instante.
TOLERANCIA_CAPTION = 8
# Abertura máxima de uma elipse `[...]` na citação do analista.
ABERTURA_MAX = 45


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s).lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip()


def tok_norm(s: str) -> list:
    return [t for t in (re.sub(r"[^\w]", "", w) for w in norm(s).split()) if t]


def hhmmss(seg: int) -> str:
    return f"{seg // 3600:02d}:{(seg % 3600) // 60:02d}:{seg % 60:02d}"


def _as_seg(valor, default=0) -> int:
    """Converte start/end de qualquer formato de artefato em segundos inteiros."""
    if valor is None:
        return default
    if isinstance(valor, (int, float)):
        v = int(valor)
        return v // 1000 if v > 10_000_000 else v  # valores acima de ~2,7h são milissegundos
    s = str(valor).strip()
    m = re.match(r"(?:(\d{1,3}):)?(\d{1,2}):(\d{2})(?:[.,](\d{1,3}))?$", s)
    if m:
        h, mi, se = int(m.group(1) or 0), int(m.group(2)), int(m.group(3))
        return h * 3600 + mi * 60 + se
    try:
        return _as_seg(float(s))
    except ValueError:
        return default


def _timeline_vtt(video_id: str):
    """Tokens com o tempo do próprio cue — a melhor estimativa de início real."""
    for nome in (f"{video_id}.pt.vtt", f"{video_id}.pt-orig.vtt", f"subs_{video_id}.pt.vtt"):
        p = os.path.join(SUBS_DIR, nome)
        if not os.path.exists(p):
            continue
        sys.path.insert(0, BASE_DIR)
        from scripts.aquisitor_v2 import parsear_vtt
        frags = parsear_vtt(open(p, encoding="utf-8").read())
        if not frags:
            continue
        tl = []
        for i, (t, texto) in enumerate(frags):
            fim = frags[i + 1][0] if i + 1 < len(frags) else t + 4
            for w in tok_norm(texto):
                tl.append((w, t, max(t, min(fim, t + 8))))
        if tl:
            return tl, os.path.basename(p)
    return None, None


def _timeline_segments(video_id: str):
    """Fallback: `segments_ts_*.json` (blocos legados herdam o tempo do 1º cue)."""
    p_json = os.path.join(TRANSCRIPTS_DIR, f"segments_ts_{video_id}.json")
    if not os.path.exists(p_json):
        return None, None
    dados = json.load(open(p_json, encoding="utf-8"))
    if isinstance(dados, dict):
        dados = dados.get("segments") or dados.get("cues") or []
    tl = []
    for s in dados:
        if not isinstance(s, dict):
            continue
        ini = _as_seg(s.get("start") or s.get("start_ms") or s.get("timestamp"))
        fim = _as_seg(s.get("end") or s.get("end_ms"), ini + 4)
        for w in tok_norm(s.get("text") or s.get("utf8") or ""):
            tl.append((w, ini, min(max(fim, ini), ini + 12)))
    return (tl, "segments_ts") if tl else (None, None)


_CACHE_LINHA = {}


def linha_de_tempo(video_id: str) -> tuple:
    """([(palavra, ini, fim)], fonte). O VTT vence sempre que existir."""
    if video_id in _CACHE_LINHA:
        return _CACHE_LINHA[video_id]
    tl, fonte = _timeline_vtt(video_id)
    if not tl:
        tl, fonte = _timeline_segments(video_id)
    if not tl:
        raise FileNotFoundError(
            f"Sem VTT em dados/subs/ e sem segments_ts_{video_id}.json. "
            "Rode: python scripts/aquisitor_v2.py <URL> --force"
        )
    _CACHE_LINHA[video_id] = (tl, fonte)
    return tl, fonte


def blocos_carimbados(video_id: str) -> dict:
    """{hh:mm:ss: texto do bloco} — a convenção de ancoragem usada nos dossiês."""
    p = os.path.join(TRANSCRIPTS_DIR, f"transcript_ts_{video_id}.txt")
    if not os.path.exists(p):
        return {}
    blocos = {}
    for m in re.finditer(r"^\[(\d{2}:\d{2}:\d{2})\] (.*)$",
                         open(p, encoding="utf-8").read(), flags=re.M):
        blocos.setdefault(m.group(1), []).append(m.group(2))
    return {k: " | ".join(v) for k, v in blocos.items()}


_CACHE_INTERVALOS = {}


def _intervalos_blocos(video_id: str) -> list:
    """[(ini, fim)] dos blocos de `transcript_ts_<ID>.txt`, em ordem.

    O fim de um bloco é o carimbo do seguinte. Serve apenas para nomear o turno
    que contém um instante — a busca em si é feita na linha de tempo de tokens.
    """
    if video_id in _CACHE_INTERVALOS:
        return _CACHE_INTERVALOS[video_id]
    stamps = sorted(set(_seg(k) for k in blocos_carimbados(video_id)))
    out = []
    for i, t in enumerate(stamps):
        fim = stamps[i + 1] if i + 1 < len(stamps) else t + 600
        out.append((t, max(fim, t + 1)))
    _CACHE_INTERVALOS[video_id] = out
    return out


def localizar(video_id: str, frase: str, tolerancia: int = 6) -> list:
    """Occorrências de `frase`, com início real e trecho vizinho.

    `[...]`, `…` e `...` dentro da citação são tratados como LACUNA: os pedaços
    precisam aparecer nessa ordem, mas não precisam ser contíguos. Sem isso, toda
    citação elidida pelo analista apareceria como "não localizada". A lacuna é
    limitada a `ABERTURA_MAX` segundos — sem esse teto, o 1º fragmento de uma
    fala casa com o 2º de outra dez minutos depois e a "ocorrência" inventada
    passa no teste.
    """
    timeline, fonte = linha_de_tempo(video_id)
    lacunas = [tok_norm(p) for p in re.split(r"\[\s*\.{2,}\s*\]|…|\.{3,}", frase) if tok_norm(p)]
    alvo = lacunas[0] if lacunas else []
    if not alvo:
        return []
    achados = []
    n = len(timeline)
    i = 0
    while i <= n - len(alvo):
        if [t[0] for t in timeline[i:i + len(alvo)]] != alvo:
            i += 1
            continue
        # confere as lacunas seguintes, em ordem, dentro de uma janela
        pos, ok, fim = i + len(alvo), True, i + len(alvo) - 1
        for segmento in lacunas[1:]:
            k = pos
            while k <= n - len(segmento):
                if [t[0] for t in timeline[k:k + len(segmento)]] == segmento:
                    fim = k + len(segmento) - 1
                    pos = fim + 1
                    break
                k += 1
            else:
                ok = False
                break
        if ok and timeline[fim][1] - timeline[i][1] > ABERTURA_MAX:
            ok = False
        if ok:
            ini = timeline[i][1]
            contexto = " ".join(t[0] for t in timeline[max(0, i - 5):fim + 6])
            achados.append({"inicio": hhmmss(ini), "inicio_seg": ini,
                            "fim_seg": timeline[fim][2], "tolerancia_seg": tolerancia,
                            "contexto": contexto, "fonte": fonte})
            i = fim + 1
        else:
            i += 1
    return achados


# *"citação"* [ts] / "citação" [ts], [ts] – [ts]
_FALA = r'((?:(?!\*")[^"]){6,220}?)'
# [ts] *"citação"* / [ts] "citação"
_PRE = re.compile('\\[(\\d{2}:\\d{2}:\\d{2})\\]\\s*\\*?"(' + _FALA + ')"')
_ASPAS = re.compile(r'[“"]([^”"]{6,220})[”"]\*?')
_1TS = re.compile(r'([^[]{0,3})\[(\d{2}:\d{2}:\d{2})\]')


def _carimbos_seguidos(celula: str, pos: int, pre_starts: set) -> list:
    """Run of stamps that follows a citation, e.g. `"a"* [00:00:02], [00:12:27]`.

    Só entram carimbos colados à citação (até 3 caracteres de separação): com
    margem maior, `"Artur Petry" citado em [00:10:22]` viraria citação verbatim da
    legenda, que ali escreve "Artur Petri". Um carimbo que abre a construção
    `[ts] "fala"` pertence à fala de cima, não à de baixo, e encerra a sequência.
    """
    ts = []
    while True:
        m = _1TS.match(celula, pos)
        if not m:
            return ts
        if m.start() + len(m.group(1)) in pre_starts:
            return ts
        ts.append(m.group(2))
        pos = m.end()


def _citacoes_da_celula(celula: str) -> list:
    """[(carimbo, fala, cadeia)] numa célula de tabela (ou num período de prosa).

    Cadeia é a notação que os volumes usam para grafias do mesmo nome ou do mesmo
    tema: `*"Rodrigão"* / *"Rodrigo"* [00:00:02], [00:12:27]`. As citações ligadas
    por separadores curtos sem carimbo formam um grupo, e os carimbos que seguem o
    grupo são divididos entre elas:
      - contagens iguais → emparelhamento posicional;
      - contagens diferentes → o laudo não disse qual termo pertence a qual
        carimbo, então cada termo é testado contra todos e vale o mais próximo.
    Cadeia nunca é adivinhada para aspas de destaque (`"censura"`), que ficam sem
    carimbo próprio e são ignoradas — o que se audita é citação verbatim.
    """
    achados_pre = [m for m in _PRE.finditer(celula)
                   if ";" not in m.group(2) and "*" not in m.group(2)]
    pre_starts = {m.start() for m in _PRE.finditer(celula)}
    usados = [m.span() for m in _PRE.finditer(celula)]
    pares = [(m.group(1), m.group(2), [m.group(1)]) for m in achados_pre]

    dentro = lambda p: any(a <= p < b for a, b in usados)
    aspas = [m for m in _ASPAS.finditer(celula)
             if ";" not in m.group(1) and "*" not in m.group(1) and not dentro(m.start())]
    i = 0
    while i < len(aspas):
        j = i
        while j + 1 < len(aspas):
            sep = celula[aspas[j].end():aspas[j + 1].start()]
            if len(sep) <= 8 and "[" not in sep:
                j += 1
            else:
                break
        grupo = aspas[i:j + 1]
        limite = aspas[j + 1].start() if j + 1 < len(aspas) else len(celula)
        carimbos = [t for t in _carimbos_seguidos(celula[:limite], grupo[-1].end(), pre_starts)]
        falas = [g.group(1) for g in grupo]
        if len(falas) == len(carimbos):
            for fala, ts in zip(falas, carimbos):
                pares.append((ts, fala, carimbos if len(carimbos) > 1 else [ts]))
        else:
            for fala in falas:
                for ts in carimbos:
                    pares.append((ts, fala, carimbos))
        i = j + 1
    return pares


def extrair_citacoes(texto: str) -> list:
    """[(timestamp, fala, cadeia)] nas convenções usadas pelos volumes."""
    pares = []
    vistos = set()
    for linha in texto.splitlines():
        for celula in linha.split("|"):
            for ts, fala, cadeia in _citacoes_da_celula(celula):
                chave = (ts, fala)
                if chave in vistos:
                    continue
                vistos.add(chave)
                pares.append((ts, fala, cadeia))
    return pares


def _melhor_variante(video_id: str, fala: str, seg_ts: int):
    """Listas de variantes (`"a" / "b" / "c"`) são citadas como bloco único.

    Cada variante é procurada sozinha e vale a que cair mais perto do carimbo —
    é o que os dossiês querem dizer ao listar as grafias que a legenda produz para
    o mesmo nome. Sem isso, toda lista de variantes viraria 🔴 falso.
    """
    pedacos = [p.strip("“”\" ") for p in re.split(r"\s/\s|\s\|\s", fala) if len(tok_norm(p)) >= 2]
    if len(pedacos) < 2:
        return None, False
    candidatas = []
    for p in pedacos:
        hits = localizar(video_id, p)
        if hits:
            candidatas.append(min(hits, key=lambda h: abs(h["inicio_seg"] - seg_ts)))
    if not candidatas:
        return None, False
    return min(candidatas, key=lambda h: abs(h["inicio_seg"] - seg_ts)), True


def _turno_de(video_id: str, seg: int) -> str:
    """Carimbo do bloco que contém o instante `seg` (início do turno)."""
    turno = "—"
    for ini, fim in _intervalos_blocos(video_id):
        if ini <= seg < fim:
            turno = hhmmss(ini)
            break
        if ini > seg:
            break
    return turno


def auditar_arquivo(video_id: str, caminho: str) -> int:
    """Confere cada `[hh:mm:ss] "citação"` do arquivo contra a fonte primária.

    A verdade é a LINHA DE TEMPO de tokens (VTT), não o arquivo de blocos: assim o
    veredito não depende de quão grossa ou fina é a segmentação do dossiê.
      🟢 a frase começa a ≤ TOLERANCIA_CAPTION segundos do carimbo citado — ou do
         trecho citado, quando a célula dá vários carimbos para vários termos
         (cadeia): aí a afirmação do laudo é a FAIXA, e cair nela é verde;
      🟡 a frase existe, mas o carimbo está a mais de TOLERANCIA_CAPTION do instante
         real — ou é lista de variantes, onde o carimbo é uma aproximação;
      🟠 a frase está escrita no bloco carimbado, mas os tokens não casam com o VTT
         (legenda corrompida naquele trecho) — exige leitura humana;
      🔴 a frase não existe na fonte primária.
    """
    texto = open(caminho, encoding="utf-8").read()
    citacoes = extrair_citacoes(texto)
    if not citacoes:
        print('  (nenhuma citação no padrão [hh:mm:ss] "..." encontrada)')
        return 0

    blocos = blocos_carimbados(video_id)
    contagens = {"ok": 0, "deslocada": 0, "falha": 0, "sem_tokens": 0}
    for ts, fala, cadeia in citacoes:
        seg_ts = _seg(ts)
        bloco = norm(blocos.get(ts, ""))
        pedacos = [norm(p) for p in re.split(r"\[\s*\.{2,}\s*\]|…|\.{3,}", fala) if norm(p)]
        no_carimbo = bool(bloco) and all(p in bloco for p in pedacos)

        alvo = min((_seg(t) for t in cadeia), default=seg_ts)
        fim_faixa = max((_seg(t) for t in cadeia), default=seg_ts)
        distancia = lambda h: min(abs(h["inicio_seg"] - alvo),
                                  abs(h["inicio_seg"] - fim_faixa))

        hits = localizar(video_id, fala)
        real = min(hits, key=distancia) if hits else None
        variante = False
        if real is None:
            real, variante = _melhor_variante(video_id, fala, alvo)

        if real is None:
            if no_carimbo:
                contagens["sem_tokens"] += 1
                print(f'  🟠 [{ts}] está no bloco carimbado, mas os tokens não casam com a '
                      f'linha de tempo (legenda corrompida no trecho): “{fala[:44].strip()}”')
            else:
                contagens["falha"] += 1
                print(f"  🔴 [{ts}] NÃO LOCALIZADA: {fala[:66]!r}")
            continue

        delta = real["inicio_seg"] - seg_ts
        # Cadeia de carimbos: a célula lista vários termos e vários carimbos sem dizer
        # qual termo pertence a qual carimbo. O que se afirma é a FAIXA, então o
        # veredito mede a distância dela, não a de um único carimbo.
        em_faixa = (len(set(cadeia)) > 1
                    and alvo - TOLERANCIA_CAPTION <= real["inicio_seg"] <= fim_faixa + TOLERANCIA_CAPTION)
        if variante and abs(delta) <= TOLERANCIA_CAPTION:
            contagens["ok"] += 1
            print(f'  🟢 [{ts}] “{fala[:44].strip()}” — variante localizada em {real["inicio"]}')
        elif abs(delta) <= TOLERANCIA_CAPTION:
            contagens["ok"] += 1
            print(f'  🟢 [{ts}] “{fala[:58].strip()}”')
        elif em_faixa:
            contagens["ok"] += 1
            mais_perto = alvo if abs(real["inicio_seg"] - alvo) <= abs(real["inicio_seg"] - fim_faixa) else fim_faixa
            print(f'  🟢 [{ts}] “{fala[:44].strip()}” — cadeia de carimbos, casa com '
                  f'{hhmmss(mais_perto)} (início real {real["inicio"]})')
        else:
            contagens["deslocada"] += 1
            motivo = ("lista de variantes citada, instante exato em " + real["inicio"]
                      if variante else
                      f"a frase começa em {real['inicio']} (turno de {_turno_de(video_id, real['inicio_seg'])})")
            print(f'  🟡 [{ts}] {motivo} ({delta:+d}s): “{fala[:40].strip()}”')

    print(f"\n  {len(citacoes)} citações: {contagens['ok']} 🟢 exatas, "
          f"{contagens['deslocada']} 🟡 deslocadas, "
          f"{contagens['sem_tokens']} 🟠 no carimbo mas sem tokens, "
          f"{contagens['falha']} 🔴 ausentes.")
    return contagens["falha"]


def _seg(hhmmss_str: str) -> int:
    h, m, s = (int(x) for x in hhmmss_str.split(":"))
    return h * 3600 + m * 60 + s


def main():
    ap = argparse.ArgumentParser(description="Localiza o instante real de uma fala.")
    ap.add_argument("video_id")
    ap.add_argument("frase", nargs="?", help="trecho exato (ignora acentos e pontuação)")
    ap.add_argument("--checar", metavar="ARQUIVO.md",
                    help="audita todas as citações [hh:mm:ss] de um volume do dossiê")
    args = ap.parse_args()

    if args.checar:
        auditar_arquivo(args.video_id, args.checar)
        return

    if not args.frase:
        ap.error("falta a frase a localizar (ou use --checar)")

    hits = localizar(args.video_id, args.frase)
    if not hits:
        print(f"🔴 nenhuma ocorrência de {args.frase!r}")
        print("   (busca por token normalizado: sem acento, sem pontuação, sem caixa)")
        sys.exit(1)
    for h in hits:
        print(f"🕐 {h['inicio']}  (janela {h['inicio_seg']}–{h['fim_seg']}s, "
              f"±{h['tolerancia_seg']}s, fonte: {h['fonte']})")
        print(f"   …{h['contexto']}…")


if __name__ == "__main__":
    main()
