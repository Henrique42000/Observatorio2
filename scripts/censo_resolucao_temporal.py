#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  📊 CENSO DE RESOLUÇÃO TEMPORAL — OBSERVATÓRIO 2026                        ║
║  Mede a resolução de tempo de cada base e cruza com os laudos que          ║
║  alegaram cadência (R-7).                                                   ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Por que isto existe: um Z-score por minuto só significa alguma coisa se os ║
║  timestamps distinguirem minutos. Comentários coletados pelo YouTube têm     ║
║  resolução de DIA; laudos que declararam "rajada (Z > 3)" sobre essa base    ║
║  mediram o instante da coleta, não o tráfego. Este censo lista TODAS as      ║
║  bases, TODOS os relatórios com alegação de cadência e o veredito de         ║
║  reauditoria. 100% local, sem rede.                                         ║
╚══════════════════════════════════════════════════════════════════════════════╝
USO:
    python scripts/censo_resolucao_temporal.py            # censo completo
    python scripts/censo_resolucao_temporal.py --so-vermelho
"""

import sys
import os
import re
import json
import argparse
import importlib.util
from collections import Counter

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

_MOTOR = os.path.join(BASE_DIR, "scripts", "motor_forense_v2.py")
_spec = importlib.util.spec_from_file_location("motor_forense_v2", _MOTOR)
motor = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(motor)

COMMENTS_DIR = os.path.join(BASE_DIR, "dados", "comments")
LIVE_DIR = os.path.join(BASE_DIR, "dados", "live")
REL_DIR = os.path.join(BASE_DIR, "relatorios")
SAIDA_MD = os.path.join(REL_DIR, "CENSO_RESOLUCAO_TEMPORAL.md")
SAIDA_JSON = os.path.join(BASE_DIR, "dados", "censo_resolucao_temporal.json")

# Alegações de cadência: ritmo por minuto, Z-score de rajada, burst.
CLAIMS = [
    ("msgs/min", re.compile(r"msgs?/min", re.I)),
    ("Z>3", re.compile(r"Z\s*[>≥]\s*3", re.I)),
    ("Z-score", re.compile(r"z[- ]?score", re.I)),
    ("rajada/burst", re.compile(r"\b(rajada|burst)\b", re.I)),
    ("CIB", re.compile(r"\b(CIB|astroturf\w*|H3\b)", re.I)),
]
# O arquivo já declara a limitação de granularidade por conta própria?
JA_AUDITADO = re.compile(
    r"granularidade|resolu[cç][ãa]o temporal|cad[êe]ncia (suprimida|inexistente|n[ãa]o)"
    r"|tempo relativo|\bbucket\b", re.I)


def carregar_lista(caminho: str):
    """Lê um artefato de base em qualquer um dos layouts históricos."""
    try:
        dados = json.load(open(caminho, encoding="utf-8"))
    except Exception:
        return None
    if isinstance(dados, dict):
        for k in ("comments", "comentarios", "items", "data"):
            if isinstance(dados.get(k), list):
                return dados[k]
        return None
    if isinstance(dados, list):
        return dados
    return None


def carregar_jsonl(caminho: str):
    itens = []
    try:
        with open(caminho, encoding="utf-8") as f:
            for linha in f:
                linha = linha.strip()
                if not linha:
                    continue
                try:
                    itens.append(json.loads(linha))
                except Exception:
                    continue
    except Exception:
        return None
    return itens or None


def medir(caminho: str, itens: list) -> dict:
    """Aplica o MESMO gate do Motor V2 sobre uma base."""
    msgs = [motor.normalizar_comentario(c) for c in itens if isinstance(c, dict)]
    gran = motor.auditar_granularidade(msgs)
    return {
        "arquivo": os.path.relpath(caminho, BASE_DIR).replace("\\", "/"),
        "itens": len(itens),
        "com_timestamp": gran["mensagens_com_timestamp"],
        "resolucao_seg": gran["resolucao_mediana_seg"],
        "buckets": gran["buckets_distintos"],
        "pct_hora": round(gran["pct_alinhado_a_hora"], 1),
        "pct_dia": round(gran["pct_alinhado_a_dia"], 1),
        "cadencia_valida": gran["cadencia_valida"],
        "motivo": gran["motivo"],
        "origem": gran.get("origem_resolucao"),
    }


def universo_ids() -> set:
    """IDs confiáveis do projeto, lidos de `dados/meta/meta_<ID>.json`.

    Extrair o ID por posição num nome de arquivo é frágil (`comments_` tem 9
    caracteres, `live_chat_..._stream` tem sufixo). O inventário de metadados é a
    fonte autoritativa; os demais nomes são casados por substring contra ele.
    """
    ids = set()
    for subpasta, padrao in (("meta", r"meta_([A-Za-z0-9_-]{11})\.json$"),
                             ("comments", r"^(?:comments|comentarios)_([A-Za-z0-9_-]{11})\.json$"),
                             ("forense", r"^forense_([A-Za-z0-9_-]{11})\.json$"),
                             ("live", r"^(?:live_chat|chat|bursts_live_chat)_([A-Za-z0-9_-]{11})(?:_stream)?\.(?:json|jsonl)$")):
        d = os.path.join(BASE_DIR, "dados", subpasta)
        if not os.path.isdir(d):
            continue
        for nome in os.listdir(d):
            m = re.search(padrao, nome)
            if m:
                ids.add(m.group(1))
    return ids


def ids_no_nome(nome: str, universo: set) -> list:
    return [i for i in universo if i in nome]


def coletar_bases(universo: set) -> list:
    bases = []
    for subpasta in ("comments", "live"):
        d = os.path.join(BASE_DIR, "dados", subpasta)
        if not os.path.isdir(d):
            continue
        for nome in sorted(os.listdir(d)):
            p = os.path.join(d, nome)
            if not os.path.isfile(p):
                continue
            if nome.endswith(".json"):
                itens = carregar_lista(p)
            elif nome.endswith((".jsonl", ".txt")):
                itens = carregar_jsonl(p)
            else:
                continue
            if not itens:
                continue
            m = medir(p, itens)
            m["video_id"] = (ids_no_nome(nome, universo) or [None])[0]
            m["pasta"] = subpasta
            bases.append(m)
    return bases


def alegacoes_de(texto: str) -> list:
    return [rotulo for rotulo, rx in CLAIMS if rx.search(texto)]


def ids_no_relatorio(texto: str, caminho_rel: str, universo: set, rx_ids) -> list:
    """O vídeo COBERTO pelo relatório é o do caminho, não os citados no corpo.

    Um dossiê sobre `VJAEdd40mW0` menciona uma dezena de outros IDs na genealogia
    do meme; tratá-los como bases cobertas faria o censo dizer que o laudo usou
    dados que ele apenas referenciou. Só um relatório sem ID no caminho (análise
    transversal) usa as ocorrências do texto.
    """
    no_caminho = ids_no_nome(caminho_rel, universo)
    if no_caminho:
        return no_caminho[:4]
    contagem = Counter(rx_ids.findall(texto))
    return [i for i, _ in contagem.most_common(4) if i in universo]


def classificar(relatorio: dict, bases_por_id: dict) -> str:
    """🔴 = cadência alegada sobre base sem resolução de minuto (R-7).

    Uma base pode ser de comentários (resolução de dia) E de live chat (segundos
    reais) para o mesmo vídeo; nesse caso o laudo precisa dizer qual alimentou a
    Camada 1, e o veredito é 🟠 até isso estar registrado.
    """
    claims = relatorio["alegacoes"]
    if not claims:
        return "🟢 sem alegação de cadência"
    tem_minuto = "msgs/min" in claims or "Z>3" in claims or "rajada/burst" in claims
    if not tem_minuto:
        return "🟢 só vocabulário forense"
    cobertos = [b for i in relatorio["ids"] for b in bases_por_id.get(i, [])]
    if not cobertos:
        return "🟡 cadência alegada, base não localizável"
    validas = [b for b in cobertos if b["cadencia_valida"]]
    invalidas = [b for b in cobertos if not b["cadencia_valida"]]
    if not invalidas:
        return "🟢 base tem resolução de minuto"
    pior = max(b["resolucao_seg"] or 0 for b in invalidas)
    motivo = invalidas[0]["motivo"]
    if validas:
        return (f"🟠 misto: há base de {pior}s e base de minuto; conferir qual "
                "alimentou a Camada 1")
    prefixo = "🔴 REAUDITAR (R-7)" if pior > 60 else "🔺 REAUDITAR (amostra)"
    if relatorio.get("ja_auditado"):
        prefixo = "🟣 registrou a limitação"
    return f"{prefixo}: {motivo}"


def coletar_relatorios(universo: set, bases_por_id: dict) -> list:
    rx_ids = re.compile("|".join(re.escape(i) for i in sorted(universo)))
    rels = []
    for raiz, _dirs, arquivos in os.walk(REL_DIR):
        for nome in arquivos:
            if not nome.endswith(".md"):
                continue
            p = os.path.join(raiz, nome)
            if os.path.abspath(p) == os.path.abspath(SAIDA_MD):
                continue
            try:
                texto = open(p, encoding="utf-8").read()
            except Exception:
                continue
            claims = alegacoes_de(texto)
            rel = {
                "arquivo": os.path.relpath(p, BASE_DIR).replace("\\", "/"),
                "alegacoes": claims,
                "ja_auditado": bool(JA_AUDITADO.search(texto)),
                # o ID mora na PASTA do dossiê (R196_..._VJAEdd40mW0), não no nome do volume
                "ids": ids_no_relatorio(texto, os.path.relpath(p, BASE_DIR), universo, rx_ids),
                "tamanho_kb": round(len(texto.encode("utf-8")) / 1024, 1),
            }
            rel["veredito"] = classificar(rel, bases_por_id)
            rels.append(rel)
    return rels


def gerar_md(bases: list, rels: list, bases_por_id: dict) -> str:
    L = []
    A = L.append
    validas = [b for b in bases if b["cadencia_valida"]]
    vermelhas = [r for r in rels if r["veredito"].startswith(("🔴", "🔺"))]
    amarelas = [r for r in rels if r["veredito"].startswith("🟡")]
    por_resolucao = Counter(b["resolucao_seg"] for b in bases)

    A("# 📊 CENSO DE RESOLUÇÃO TEMPORAL — OBSERVATÓRIO 2026")
    A("")
    A("Este censo responde à pendência **R-7**: quantos laudos do projeto alegaram "
      "cadência de rajada sobre bases cuja resolução temporal não permite tal alegação? "
      "A métrica é exatamente a do gate agora embutido no Motor V2 "
      "(`auditar_granularidade`), aplicada às bases já arquivadas.")
    A("")
    A("## 1. Síntese")
    A("")
    A("| Grandeza | Valor |")
    A("| :--- | :---: |")
    A(f"| Bases de comentários/chat inventariadas | **{len(bases)}** |")
    A(f"| Bases aptas a evidenciar cadência (janela de 1 min + ≥30 janelas) | "
      f"**{len(validas)}** ({100*len(validas)/max(1,len(bases)):.1f}%) |")
    A(f"| Relatórios varridos | **{len(rels)}** |")
    A(f"| Relatórios com alegação de cadência | "
      f"**{sum(1 for r in rels if r['alegacoes'])}** |")
    A(f"| 🔴 REAUDITAR (R-7, resolução grossa) | "
      f"**{sum(1 for r in rels if r['veredito'].startswith('🔴'))}** |")
    A(f"| 🔺 REAUDITAR (janelas insuficientes) | "
      f"**{sum(1 for r in rels if r['veredito'].startswith('🔺'))}** |")
    A(f"| 🟣 já registrou a limitação no próprio texto | "
      f"**{sum(1 for r in rels if r['veredito'].startswith('🟣'))}** |")
    A(f"| 🟠 base mista (grossa e fina no mesmo vídeo) | "
      f"**{sum(1 for r in rels if r['veredito'].startswith('🟠'))}** |")
    A(f"| 🟡 cadência alegada sem base localizável | **{len(amarelas)}** |")
    A("")
    A("### Distribuição da resolução temporal das bases")
    A("")
    A("| Resolução (s) | Equivale a | Bases |")
    A("| :--- | :--- | :---: |")
    for res, n in sorted(por_resolucao.items(), key=lambda x: (x[0] is None, x[0])):
        rot = {1: "segundo a segundo", 60: "minuto", 3600: "hora", 86400: "dia"}.get(res, "—")
        A(f"| {res if res is not None else 'sem timestamp'} | {rot} | {n} |")
    A("")
    A("## 2. 🔴 Fila de reauditoria (R-7)")
    A("")
    if not vermelhas:
        A("_Nenhum relatório ficou exposto a esta falha._")
    else:
        A("🔴 = alegou ritmo de rajada sobre base com resolução maior que um minuto "
          "(o Z-score mede o instante da coleta, não o tráfego). "
          "🔺 = resolução de minuto ok, mas janelas demais/demais poucas para um Z "
          "estável. 🟠 = o vídeo tem base grossa E base fina, e o laudo não diz qual "
          "alimentou a Camada 1. 🟣 = o texto já declara a granularidade, então a "
          "alegação não é cega — sai da fila.")
        A("")
        A("| Relatório | KB | Alegações | Base (resolução/janelas) | IDs |")
        A("| :--- | :---: | :--- | :--- | :--- |")
        for r in sorted(vermelhas, key=lambda x: (x["veredito"], x["arquivo"])):
            bases_rel = [b for i in r["ids"] for b in bases_por_id.get(i, [])]
            res = ", ".join(f"{b['resolucao_seg']}s/{b['buckets']}b" for b in bases_rel) or "—"
            A(f"| [{os.path.basename(r['arquivo'])}](file:///{BASE_DIR.replace(chr(92), '/')}/{r['arquivo']}) "
              f"| {r['tamanho_kb']} | {', '.join(r['alegacoes'])} | {res} | {', '.join(r['ids']) or '—'} |")
    A("")
    A("## 3. Bases inventariadas")
    A("")
    A("| Base | Itens | c/ ts | Resolução | Buckets | %hora | %dia | Cadência |")
    A("| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |")
    for b in sorted(bases, key=lambda x: (not x["cadencia_valida"], -(x["resolucao_seg"] or 0), x["arquivo"])):
        A(f"| {b['arquivo']} | {b['itens']:,} | {b['com_timestamp']:,} | "
          f"{b['resolucao_seg']}s | {b['buckets']} | {b['pct_hora']}% | {b['pct_dia']}% | "
          f"{'✅' if b['cadencia_valida'] else '🟥'} |")
    A("")
    A("## 4. Como reproduzir")
    A("")
    A("```")
    A("python scripts/censo_resolucao_temporal.py")
    A("```")
    A("")
    A("Saídas: este arquivo e `dados/censo_resolucao_temporal.json` (máquina-legível, "
      "para triagem automática dos dossiês).")
    A("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="Censo de resolução temporal dos acervos")
    ap.add_argument("--so-vermelho", action="store_true",
                    help="imprime só a fila de reauditoria no terminal")
    args = ap.parse_args()

    universo = universo_ids()
    bases = coletar_bases(universo)
    bases_por_id = {}
    for b in bases:
        if b["video_id"]:
            bases_por_id.setdefault(b["video_id"], []).append(b)
    rels = coletar_relatorios(universo, bases_por_id)

    with open(SAIDA_JSON, "w", encoding="utf-8") as f:
        json.dump({"bases": bases, "relatorios": rels}, f, ensure_ascii=False, indent=1)
    md = gerar_md(bases, rels, bases_por_id)
    with open(SAIDA_MD, "w", encoding="utf-8") as f:
        f.write(md)

    vermelhas = [r for r in rels if r["veredito"].startswith(("🔴", "🔺"))]
    print(f"[✓] {len(bases)} bases | {len(rels)} relatórios varridos | "
          f"{len(vermelhas)} na fila de reauditoria")
    print(f"[✓] {os.path.relpath(SAIDA_MD, BASE_DIR)}")
    print(f"[✓] {os.path.relpath(SAIDA_JSON, BASE_DIR)}")
    for r in vermelhas[:40]:
        print(f"   🔴 {r['arquivo']}  ({', '.join(r['alegacoes'])})  ids={r['ids']}")


if __name__ == "__main__":
    main()
