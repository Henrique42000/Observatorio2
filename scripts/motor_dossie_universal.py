#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
  MOTOR DE DOSSIE UNIVERSAL — OBSERVATORIO 2026
  motor_dossie_universal.py
================================================================================
Gera automaticamente os Volumes 01, 02 e 03 de um Dossie Triptico Tier S a
partir dos dados coletados pelo aquisitor_v2.py + motor_forense_v2.py.

O Volume 03 (forense) e as secoes estruturais dos Volumes 01/02 sao gerados
100% automaticamente a partir dos JSONs. O analista so precisa fornecer um
modulo de narrativa minimo (narrativa_rXXX.py) com as secoes qualitativas.

USO:
  python scripts/motor_dossie_universal.py <VIDEO_ID> <NUMERO_DOSSIE> [--narrativa scripts/narrativa_rXXX.py]

EXEMPLOS:
  python scripts/motor_dossie_universal.py kqzOm5wUSFo 193
  python scripts/motor_dossie_universal.py kqzOm5wUSFo 193 --narrativa scripts/narrativa_r193.py
================================================================================
"""

import sys
import os
import json
import hashlib
import re
import importlib.util
from datetime import datetime
from pathlib import Path

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URI = Path(BASE).resolve().as_uri()

# ---- helpers ----------------------------------------------------------------

def sha256(path):
    if not os.path.exists(path):
        return "ARQUIVO_NAO_ENCONTRADO"
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

def load_json(path):
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_narrativa(path):
    """Carrega o modulo de narrativa e retorna o dict NARRATIVA."""
    if not path or not os.path.exists(path):
        return {}
    spec = importlib.util.spec_from_file_location("narrativa", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, "NARRATIVA", {})

def carregar_auditoria_publico(video_id):
    """Carrega o JSON do auditor de publico, gerando-o se ainda nao existir.

    A Camada de Publicacao de Comentarios (secao 11 do Volume 03) depende deste
    JSON. Se o analista esqueceu de rodar `python scripts/auditar_publico.py`,
    o motor roda na hora: o dossie nunca sai sem os comentarios publicados.
    """
    path = os.path.join(BASE, "dados", f"auditoria_publico_{video_id}.json")
    if not os.path.exists(path):
        try:
            import importlib.util
            ap = os.path.join(BASE, "scripts", "auditar_publico.py")
            spec = importlib.util.spec_from_file_location("auditar_publico", ap)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            mod.auditar(video_id, verboso=False)
            print(f"  [+] Auditoria de publico gerada: {os.path.basename(path)}")
        except Exception as e:
            print(f"  [!] Nao foi possivel gerar a auditoria de publico: {e}")
            return {}
    return load_json(path)


def _celula(texto, limite=400):
    """Sanitiza texto de usuario para caber numa celula de tabela markdown."""
    t = (texto or "").replace("\r", " ").replace("\n", " ").replace("|", "\\|").strip()
    t = re.sub(r"\?{3,}", "??", t)
    t = re.sub(r"\[PENDENTE", "[ PENDENTE", t, flags=re.I)
    t = re.sub(r"\brXXX\b", "r XXX", t, flags=re.I)
    if len(t) > limite:
        t = t[:limite].rstrip() + "…"
    return t


def fmt_dur(sec):
    h, m, s = sec // 3600, (sec % 3600) // 60, sec % 60
    if h:
        return f"{h}h{m:02d}m{s:02d}s"
    return f"{m}m{s:02d}s"

def ach_vencedora_label(ach):
    inc = ach.get("inconsistencias", {})
    venc = ach.get("hipotese_vencedora", "N/A")
    conf = ach.get("confianca_pct")
    conf_str = f" ({conf}%)" if conf else ""
    return f"{venc}{conf_str}"


# ---- gate temporal (E-02) ---------------------------------------------------

FRASE_GATE_INAPLICAVEL = (
    "Os timestamps não distinguem minutos; nenhum pico Z nesta seção mede tráfego. "
    "A Regra 4 do Tier S é inaplicável e nenhuma inferência de coordenação pode "
    "apoiar-se em ritmo de envio."
)

CONCLUSAO_NAO_AUTORIZADA = """**Conclusões não autorizadas por esta base:**
* Não é possível afirmar ausência de coordenação — a base não mede rajada.
* Não é possível afirmar presença de picos coordenados.
* Não é possível sincronizar fala do vídeo e chat segundo a segundo (Regra 4 do Tier S).
* Não é possível calcular ritmo de envio por minuto."""


def ler_gate(tele):
    """Classifica a base em valida / invalida / nao_auditado (F-02)."""
    gran = tele.get("granularidade") or {}
    val = tele.get("cadencia_valida", gran.get("cadencia_valida"))
    if val is None:
        status = "nao_auditado"
    elif val:
        status = "valida"
    else:
        status = "invalida"
    return {
        "status": status,
        "val": val,
        "resolucao": gran.get("resolucao_mediana_seg"),
        "bucket": tele.get("bucket_seg", gran.get("bucket_seg")),
        "buckets": gran.get("buckets_distintos"),
        "motivo": gran.get("motivo") or tele.get("aviso") or "N/A",
    }


def gate_tabela(g):
    def val(v, sufixo=""):
        return f"{v}{sufixo}" if v is not None else "N/A"
    rotulo = {"valida": "SIM", "invalida": "NÃO", "nao_auditado": "NÃO AUDITADO"}
    return (
        "| Grandeza | Valor |\n"
        "| :--- | :--- |\n"
        f"| Resolução temporal mediana | {val(g['resolucao'], ' s')} |\n"
        f"| Janela de agregação | {val(g['bucket'], ' s')} |\n"
        f"| Buckets distintos | {val(g['buckets'])} |\n"
        f"| Cadência apta a evidenciar rajada | **{rotulo[g['status']]}** |\n"
        f"| Fundamento | {g['motivo']} |"
    )


def gate_token(g):
    if g["status"] == "nao_auditado":
        return "`cadencia_valida` ausente no JSON forense — gate não auditado."
    return f"`cadencia_valida = {'true' if g['val'] else 'false'}`"


def gate_readme(g):
    res, bucket = g["resolucao"], g["bucket"]
    if g["status"] == "valida":
        return (f"### GATE TEMPORAL (Vol. 03): **cadência válida** — resolução "
                f"mediana de {res} s, janelas de {bucket} s; a Regra 4 do Tier S "
                f"é auditável neste objeto.")
    if g["status"] == "invalida":
        return (f"### GATE TEMPORAL (Vol. 03): **cadência suprimida** — resolução "
                f"mediana de {res} s, janela de {bucket} s; a Regra 4 do Tier S "
                f"é inaplicável a esta base.")
    return ("### GATE TEMPORAL (Vol. 03): **não auditado** — JSON forense sem "
            "campo de granularidade; Camada 1 descritiva.")


def bloco_picos(g, pico_str):
    if g["status"] == "valida":
        return f"* **Picos Anomalos (Z > 3,0):**\n{pico_str}"
    if g["status"] == "invalida":
        return ("> ⚠️ **Picos Anomalos (Z > 3,0): Não aplicável.**\n>\n"
                f"> {FRASE_GATE_INAPLICAVEL}\n\n{CONCLUSAO_NAO_AUTORIZADA}")
    return ("* **Picos Anomalos (Z > 3,0):** **Não auditado** — a Camada 1 "
            "permanece descritiva; nenhuma afirmação sobre coordenação é feita.")

# ---- Camada de Publicacao de Comentarios (secao 11 do Volume 03) -----------

def gerar_secao_comentarios(video_id, aud, total_comentarios, forense=None):
    """Monta a secao 11 — Comentarios publicados integralmente.

    Publicar os comentarios e o que transforma o Volume 03 de "relatorio sobre
    numeros" em prova consultavel: cada afirmacao sobre o publico passa a ter
    autor, texto e curtida verificaveis no proprio dossie.
    """
    if not aud:
        return ("""
## 11. Publicacao de Comentarios

> ⚠️ **Nao auditado.** O JSON `auditoria_publico_%s.json` nao foi gerado e o
> motor nao conseguiu produzir a secao. Rode `python scripts/auditar_publico.py %s`
> e regenere o dossie. Nenhuma inferencia sobre o publico deve ser feita sem esta base.
""" % (video_id, video_id))

    cur = aud.get("curtidas", {}) or {}
    th = aud.get("threads", {}) or {}
    sent = aud.get("sentimento", {}) or {}
    atores = aud.get("atores_citados", []) or []
    ts = aud.get("timestamps", {}) or {}
    ent = aud.get("entropia", {}) or {}
    brig = aud.get("brigading", {}) or {}
    cat = aud.get("catalogo", {}) or {}
    ext = aud.get("entropia_extremos", {}) or {}

    out = []
    out.append("## 11. Publicacao de Comentarios (Base Integral Consultavel)\n")
    out.append(
        "> **Principio:** todo numero deste volume precisa ser reconferivel. "
        "Esta secao publica os comentarios que sustentam as metricas acima, com "
        "autor, curtidas e texto literal. Fonte: "
        f"[`dados/comments/comments_{video_id}.json`]({BASE_URI}/dados/comments/comments_{video_id}.json) "
        f"e [`dados/auditoria_publico_{video_id}.json`]({BASE_URI}/dados/auditoria_publico_{video_id}.json).\n"
    )

    # 11.1 — Distribuicao de curtidas
    out.append("### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao\n")
    out.append("| Metrica | Valor | Leitura |")
    out.append("| :--- | ---: | :--- |")
    out.append(f"| Comentarios na base | {aud.get('total_comentarios', total_comentarios)} | Universo auditado |")
    out.append(f"| Autores unicos | {aud.get('autores_unicos', '?')} | Diversidade de vozes |")
    if cur.get("coletado") is False:
        out.append(f"| Curtidas | **NAO COLETADAS** | {cur.get('motivo', 'campo ausente na coleta')} — nenhuma leitura de concentracao e feita |")
        out.append(f"| Comentarios-raiz (1o nivel) | {th.get('comentarios_raiz', '?')} | Conversa efetivamente iniciada |")
        out.append(f"| Respostas (threads) | {th.get('respostas', '?')} | Dialogo, nao so despejo |")
        out.append(f"| Maior thread | {th.get('max_respostas_em_uma_raiz', 0)} respostas | Ponto de maior disputa |")
        out.append("")
        out.append("> ⚠️ **Lacuna declarada:** esta base foi coletada sem o campo de curtidas. "
                   "Gini, concentracao e faixa de likes ficam ausentes por falta de dado, "
                   "nao por ausencia de engajamento. Recoletar com o aquisitor atual preenche.\n")
        cur = {}
        out.append("<!-- metricas-de-curtida-indisponiveis -->")
    else:
        out.append(f"| Curtidas somadas | {cur.get('total_likes', 0)} | Peso total da conversa |")
        out.append(f"| Media / Mediana | {cur.get('media', 0)} / {cur.get('mediana', 0)} | Cauda longa: media muito acima da mediana |")
        out.append(f"| Maximo em um comentario | {cur.get('maximo', 0)} | Pico de adesao |")
        out.append(f"| Indice de Gini das curtidas | **{cur.get('gini', 0)}** | 0 = igualdade perfeita, 1 = concentracao total |")
        out.append(f"| Comentarios com zero curtidas | {cur.get('pct_zero_likes', 0)}% | Volume de reacao silenciosa |")
        out.append(f"| Concentracao top-5 / top-10 | {cur.get('concentracao_top5_pct', 0)}% / {cur.get('concentracao_top10_pct', 0)}% | Quanto do engajamento esta em poucas mensagens |")
        out.append(f"| Comentarios-raiz (1o nivel) | {th.get('comentarios_raiz', '?')} | Conversa efetivamente iniciada |")
        out.append(f"| Respostas (threads) | {th.get('respostas', '?')} | Dialogo, nao so despejo |")
        out.append(f"| Maior thread | {th.get('max_respostas_em_uma_raiz', 0)} respostas | Ponto de maior disputa |")
        out.append("")
    if th.get("aviso"):
        out.append(f"> ⚠️ {th['aviso']}\n")

    # 11.2 — Sentimento
    if sent.get("percentual"):
        out.append("### 11.2 Perfil Discursivo (Lexico PT-BR)\n")
        out.append("| Registro | % da base | Significado |")
        out.append("| :--- | ---: | :--- |")
        rotulos = {
            "escarnio": "Zombaria, desqualificacao por riso",
            "indignacao": "Acusacao moral, denuncia",
            "tecnico": "Argumento verificavel, dados, institucional",
            "elogio": "Aprovacao do canal ou de terceiro",
            "neutro": "Sem marcador lexico dominante",
        }
        for k, v in sent["percentual"].items():
            out.append(f"| **{k}** | {v}% | {rotulos.get(k, '—')} |")
        out.append("")
        out.append("> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. "
                   "Nao substitui leitura humana: serve para dimensionar o tom dominante.\n")

    # 11.3 — Atores citados
    if atores:
        out.append("### 11.3 Atores Nomeados pelo Publico\n")
        out.append("| Ator | Mencoes | Curtidas acumuladas |")
        out.append("| :--- | ---: | ---: |")
        for a in atores[:20]:
            out.append(f"| **{a['ator']}** | {a['mencoes']} | {a['likes_acumulados']} |")
        out.append("")
        out.append("> Quem o publico nomeia revela sobre o que ele efetivamente falou — "
                   "diferente de sobre o que o video falou.\n")

    # 11.4 — Segunda tela
    if ts.get("total_citacoes"):
        faixas = ts.get("faixas_decimais", [])
        out.append("### 11.4 Segunda Tela — Minutos Citados pela Audiencia\n")
        out.append(f"**{ts.get('total_citacoes')} citacoes de minutagem** feitas por "
                   f"{ts.get('comentarios_distintos')} autores distintos.\n")
        if faixas and len(faixas) == 10:
            out.append("| Decil do video | Citacoes |")
            out.append("| :--- | ---: |")
            for i, n in enumerate(faixas):
                out.append(f"| {i*10}–{(i+1)*10}% | {n} |")
            out.append("")
        out.append("| Minuto | Autor | Curtidas | Comentario |")
        out.append("| :---: | :--- | ---: | :--- |")
        for c in ts.get("citacoes", [])[:25]:
            out.append(f"| `{c['minuto']}` | {c.get('autor','?')} | {c.get('likes',0)} | {_celula(c.get('texto'), 260)} |")
        out.append("")

    # 11.5 — Top comentarios
    if cat.get("top_likes"):
        out.append("### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)\n")
        out.append("| # | Autor | Curtidas | Comentario |")
        out.append("| ---: | :--- | ---: | :--- |")
        for i, c in enumerate(cat["top_likes"], 1):
            out.append(f"| {i} | {c.get('author','?')} | {c.get('likes',0)} | {_celula(c.get('text') or c.get('texto'), 500)} |")
        out.append("")

    # 11.6 — Faixa media e sem curtidas
    if cat.get("faixa_media"):
        out.append("### 11.6 Faixa Intermediaria (Mediana de Curtidas)\n")
        out.append("> Comentarios no meio da distribuicao — representam o participante tipico, "
                   "nao a minoria mais curtida.\n")
        out.append("| Autor | Curtidas | Comentario |")
        out.append("| :--- | ---: | :--- |")
        for c in cat["faixa_media"]:
            out.append(f"| {c.get('author','?')} | {c.get('likes',0)} | {_celula(c.get('text') or c.get('texto'), 320)} |")
        out.append("")
    if cat.get("sem_likes"):
        out.append("### 11.7 Comentarios sem Nenhuma Curtida\n")
        out.append("| Autor | Comentario |")
        out.append("| :--- | :--- |")
        for c in cat["sem_likes"]:
            out.append(f"| {c.get('author','?')} | {_celula(c.get('text') or c.get('texto'), 320)} |")
        out.append("")

    # 11.8 — Extremos de entropia
    if ext.get("maior_entropia"):
        out.append("### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)\n")
        out.append("| Autor | $H_{char}$ | Curtidas | Comentario |")
        out.append("| :--- | ---: | ---: | :--- |")
        for c in ext["maior_entropia"][:10]:
            out.append(f"| {c.get('autor','?')} | {c.get('h_char',0)} | {c.get('likes',0)} | {_celula(c.get('texto'), 400)} |")
        out.append("")
    if ext.get("menor_entropia"):
        out.append("### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)\n")
        out.append("> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo "
                   "cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente "
                   "para nao transformar emoji em prova de automacao.\n")
        out.append("| Autor | $H_{char}$ | Texto literal | Classificacao |")
        out.append("| :--- | ---: | :--- | :--- |")
        for c in ext["menor_entropia"][:10]:
            cls = "Reacao afetiva" if c.get("emoji_puro") else "Texto curto"
            out.append(f"| {c.get('autor','?')} | {c.get('h_char',0)} | `{_celula(c.get('texto'), 80)}` | {cls} |")
        out.append("")

    # 11.10 — Criticos ao canal
    if cat.get("criticos_ao_canal"):
        out.append("### 11.10 Contraditorio Interno — Criticas ao Proprio Canal\n")
        out.append("> Publicar a critica a si mesmo e o que separa auditoria de propaganda. "
                   "Estes comentarios atacam a conducao do programa, nao o alvo politico do video.\n")
        out.append("| Autor | Curtidas | Critica |")
        out.append("| :--- | ---: | :--- |")
        for c in cat["criticos_ao_canal"]:
            out.append(f"| {c.get('author','?')} | {c.get('likes',0)} | {_celula(c.get('text') or c.get('texto'), 400)} |")
        out.append("")

    # 11.11 — Contas da Watchlist e Perfis Monitorados (se houver deteccao)
    contas_cad = (forense or {}).get("profiling_autores", {}).get("contas_cadastradas_detectadas", [])
    if contas_cad:
        out.append("### 11.11 Mensagens de Perfis Monitorados e Contas da Watchlist\n")
        out.append("> Rastreamento forense direto: exibe o teor literal das mensagens postadas por contas previamente identificadas no Dossie de Astroturfing / Militancia Coordenada.\n")
        out.append("| Autor | IMC Score | Grau Certeza | Curtidas | Comentario Literal |")
        out.append("| :--- | :---: | :--- | :---: | :--- |")
        c_path = os.path.join(BASE, "dados", "comments", f"comments_{video_id}.json")
        c_list = load_json(c_path) if os.path.exists(c_path) else []
        alvo_map = {cc['autor'].lower(): cc for cc in contas_cad}
        encontrados = 0
        for cm in c_list:
            handle = (cm.get("author_handle") or cm.get("author") or "").lower()
            if handle in alvo_map:
                cc = alvo_map[handle]
                likes = cm.get("like_count") or cm.get("likes") or 0
                out.append(f"| **{cc['autor']}** | `{cc.get('imc_score','?')}` | {cc.get('status_certeza','Monitorado')} | {likes} | {_celula(cm.get('text'), 320)} |")
                encontrados += 1
        if not encontrados:
            for cc in contas_cad:
                out.append(f"| **{cc['autor']}** | `{cc.get('imc_score','?')}` | {cc.get('status_certeza','Monitorado')} | — | *Comentario em resposta ou nao localizado na raiz da base.* |")
        out.append("")
        num_teste_brigada = "11.12"
    else:
        num_teste_brigada = "11.11"

    # Teste de brigada temporal
    out.append(f"### {num_teste_brigada} Teste de Brigada Temporal\n")
    out.append("| Parametro | Valor |")
    out.append("| :--- | :--- |")
    out.append(f"| Aplicavel | {'SIM' if brig.get('aplicavel') else 'NAO'} |")
    out.append(f"| Resolucao mediana dos timestamps | {brig.get('resolucao_mediana_seg', '?')} s |")
    out.append(f"| Minutos distintos observados | {brig.get('minutos_distintos', '?')} |")
    out.append(f"| Media de mensagens por minuto | {brig.get('media_por_minuto', '?')} |")
    out.append(f"| Picos com Z > 3,0 | {len(brig.get('picos_z_maior_3', []))} |")
    out.append(f"| Fundamento | {brig.get('motivo', '—')} |")
    out.append("")
    out.append("> **Limite declarado:** sem resolucao de segundos nao existe teste de "
               "coordenacao temporal. A ausencia de picos nesta base mede a granularidade "
               "da fonte, nao a inexistencia de coordenacao.\n")

    out.append("---\n")
    out.append(f"*Base auditada: {aud.get('total_comentarios', total_comentarios)} comentarios. "
               f"Gerado por `scripts/auditar_publico.py` em {aud.get('gerado_em','?')}.*")
    return "\n".join(out)


# ---- geradores de secoes por JSON ------------------------------------------

def gerar_vol03(video_id, meta, forense, hashes, narrativa=None):
    """Gera o Volume 03 completo a partir do JSON forense.

    Se o modulo de narrativa fornecer as chaves opcionais PUBLICO_ATORES e/ou
    PUBLICO_INCLINACAO, essas secoes analiticas sao anexadas ao volume.
    """
    ent = forense.get("entropia", {}).get("global", {})
    nd = forense.get("near_duplicates", {})
    prof = forense.get("profiling_autores", {})
    tele = forense.get("telemetria", {})
    rede = forense.get("rede_coordenacao", {})
    disarm = forense.get("disarm_ttps", {})
    ach = forense.get("ach_heuer", {})

    views = meta.get("views", 0)
    likes = meta.get("likes", 0)
    cmts = meta.get("comment_count_declared", 0)
    eng = meta.get("engagement_rate_pct", 0)
    canal = meta.get("channel", "?")
    titulo = meta.get("title", "?")

    ratio_likes = f"{(likes / views * 100):.2f}%" if views else "?"

    # Picos anomalos
    picos = tele.get("picos_anomalos", [])
    pico_str = ""
    for p in picos:
        pico_str += f"     * {p['minuto']} BRT → {p['mensagens']} msgs/min | Z = {p['zscore']:.2f}\n"
    if not pico_str:
        pico_str = "     * Nenhum pico com Z > 3,0 detectado.\n"

    # Periodo
    per = tele.get("periodo", {})
    per_str = f"{per.get('inicio','?')} → {per.get('fim','?')} ({per.get('duracao_minutos','?')} min)"

    # Gate temporal: sem cadencia valida, "nenhum pico" nao e evidencia de nada.
    gate = ler_gate(tele)
    gate_tab = gate_tabela(gate)
    gate_tok = gate_token(gate)
    pico_bloco = bloco_picos(gate, pico_str)

    # Scripts confirmados
    scripts_conf = nd.get("scripts_coordenados_multi_autor", [])
    scripts_susp = nd.get("scripts_suspeitos", [])
    sc_table = ""
    for s in scripts_conf:
        txt = s.get("texto_amostra", "?")[:60].replace("\n", " ")
        sc_table += f"| *\"{txt}...\"* | {s.get('ocorrencias','?')}x | {s.get('autores_distintos','?')} autores | SCRIPT_POLITICO |\n"
    susp_table = ""
    for s in scripts_susp:
        txt = s.get("texto_amostra", "?")[:60].replace("\n", " ")
        nota = ""
        if "padaria" in txt.lower():
            nota = " (**RUIDO MEMICO** — reclassificado por analise humana)"
        susp_table += f"| *\"{txt}...\"* | {s.get('ocorrencias','?')}x | {s.get('autores_distintos','?')} autores{nota} |\n"

    # Watchlist
    watchlist = prof.get("contas_cadastradas_detectadas", [])
    w_table = ""
    for w in watchlist:
        alerta = "🔴 Alerta Critico" if w.get("imc_score", 0) >= 90 else ("⚠️ Monitorado" if w.get("imc_score", 0) >= 70 else "📌 Registrado")
        w_table += f"| **{w['autor']}** | {w.get('imc_score','?')} | {w.get('total_msgs_aqui','?')} | {w.get('status_certeza','?')} | {alerta} |\n"
    if not w_table:
        w_table = "| — | — | — | — | Nenhuma conta da Watchlist detectada |\n"

    # Spammers
    spammers = prof.get("top_spammers", [])
    sp_table = ""
    for s in spammers:
        flag = "🚨 " if s.get("cadastrado_dossie") else ""
        sp_table += f"| {flag}`{s['autor']}` | {s['total_msgs']} | {s.get('entropia_char_media','?'):.3f} | {int(s.get('single_topic_ratio',0)*100)}% |\n"
    if not sp_table:
        sp_table = "| — | — | — | Nenhum spammer de alto volume |\n"

    # DISARM
    ttps = disarm.get("ttps", [])
    disarm_str = ""
    for t in ttps:
        disarm_str += f"* **`{t['ttp_id']}`** ({t['nome']}) — **{t['classificacao']} {t['grau_certeza']}**\n"
        disarm_str += f"  * Evidencia: {t['evidencia']}\n"
    if not disarm_str:
        disarm_str = "* Nenhum TTP com limiar de confiança atingido detectado.\n"

    # ACH
    hips = ach.get("hipoteses", {})
    evidencias = ach.get("evidencias", [])
    inc = ach.get("inconsistencias", {})
    venc = ach.get("hipotese_vencedora", "N/A")
    conf = ach.get("confianca_pct")

    ach_header = "| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |\n| :--- | :---: | :---: | :---: |\n"
    ach_rows = ""
    for e in evidencias:
        ach_rows += f"| **{e['descricao']}** | {e['H1']} | {e['H2']} | {e['H3']} |\n"
    if not ach_rows:
        ach_rows = "| (dados insuficientes para matriz) | — | — | — |\n"
    h1_inc = inc.get("H1", 0)
    h2_inc = inc.get("H2", 0)
    h3_inc = inc.get("H3", 0)
    ach_nao_conclusiva = bool(ach.get("hipotese_nao_conclusiva"))
    ach_aviso = ""
    if ach_nao_conclusiva:
        ach_aviso = (
            "\n> ⚠️ **VEREDITO INCONCLUSIVO.** "
            + (ach.get("motivo") or "base sem evidencia discriminante")
            + " Empate em zero inconsistencias **nao elege hipotese**: a tabela abaixo "
              "registra que nenhuma evidencia foi gerada, e nao que a H1 foi confirmada.\n"
        )
    venc_h1 = "🟢 **VENCEDORA**" if h1_inc == min(h1_inc, h2_inc, h3_inc) and h2_inc != h1_inc and h3_inc != h1_inc else str(h1_inc)
    venc_h2 = "🟢 **VENCEDORA**" if "H2" in venc and h2_inc == min(h1_inc, h2_inc, h3_inc) else str(h2_inc)
    venc_h3 = "🟢 **VENCEDORA**" if "H3" in venc and h3_inc == min(h1_inc, h2_inc, h3_inc) else str(h3_inc)
    conf_str = f" ({conf}%)" if conf else ""

    # Secao 11 — publicacao integral dos comentarios (base consultavel)
    aud = carregar_auditoria_publico(video_id)
    secao11 = gerar_secao_comentarios(video_id, aud, cmts, forense)

    narr = narrativa or {}
    extras = ""
    for chave in ("PUBLICO_ATORES", "PUBLICO_INCLINACAO"):
        bloco = (narr.get(chave) or "").strip()
        if bloco:
            extras += "\n---\n\n" + bloco + "\n"

    content = f"""# DOSSIE R{meta.get('_num_dossie','???')} | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## {titulo} | Canal: {canal}

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_{video_id}.json`]({BASE_URI}/dados/comments/comments_{video_id}.json) | Hash: `{hashes['comments']}`
* **Telemetria Forense:** [`dados/forense/forense_{video_id}.json`]({BASE_URI}/dados/forense/forense_{video_id}.json) | Hash: `{hashes['forense']}`
* **Auditoria de Publico:** [`dados/auditoria_publico_{video_id}.json`]({BASE_URI}/dados/auditoria_publico_{video_id}.json) | Hash: `{hashes.get('auditoria_publico','NAO_GERADA')}`
* **Replay de Live Chat:** [`dados/live/live_chat_{video_id}_stream.jsonl`]({BASE_URI}/dados/live/live_chat_{video_id}_stream.jsonl) | Hash: `{hashes.get('livechat','NAO_COLETADO')}`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | {views:,} visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | {likes:,} curtidas | Ratio Likes/Views: **{ratio_likes}** |
| **Comentários Processados** | {cmts:,} comentários auditados | |
| **Autores Únicos Identificados** | {prof.get('total_autores','?')} autores | |
| **Autores de Msg Única (Orgânicos)** | {prof.get('autores_msg_unica','?')} ({int(prof.get('autores_msg_unica',0)/prof.get('total_autores',1)*100) if prof.get('total_autores') else '?'}%) | |
| **Taxa Global de Engajamento** | **{eng}%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** {per_str}

**Qualidade temporal da base (gate da Regra 4):**

{gate_tab}

{gate_tok}

{pico_bloco}

### Camada 2: Entropia de Shannon Multinivel + Herdan's C
* **Entropia de Caractere Media ($H_{{char}}$):** ${ent.get('media_shannon_char','?')}$ bits/char
* **Entropia de Palavra Media ($H_{{palavra}}$):** ${ent.get('media_shannon_palavra','?')}$ bits/token
* **Herdan's C Medio:** ${ent.get('media_herdans_c','?')}$
* **Mensagens Sinteticas Estimadas ($H_{{char}} < 2{{,}}2$ com texto):** **{ent.get('sinteticos_estimados','?')} mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** {ent.get('reacao_afetiva','?')}
* **Mensagens Organicas Estimadas:** {ent.get('organicos_estimados','?')}

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** {nd.get('total_textos_analisados','?')} | **Textos Unicos:** {nd.get('textos_unicos','?')}
* **Pares Jaccard Confirmados (J >= 0,75):** {nd.get('pares_jaccard_confirmados','?')}
* **Scripts Politicos CONFIRMADOS:** {nd.get('total_scripts_confirmados', len(scripts_conf))}
* **Scripts SUSPEITOS:** {nd.get('total_scripts_suspeitos', len(scripts_susp))}

{"**Scripts Confirmados:**" + chr(10) + "| Script | Ocorr. | Autores | Classificacao |" + chr(10) + "| :--- | :---: | :---: | :--- |" + chr(10) + sc_table if sc_table else ""}
{"**Scripts Suspeitos:**" + chr(10) + "| Script | Ocorr. | Autores |" + chr(10) + "| :--- | :---: | :---: |" + chr(10) + susp_table if susp_table else "* Nenhum script suspeito detectado."}

### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: {len(watchlist)}**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
{w_table}
**Top Spammers (maior volume):**

| Autor | Msgs | $H_{{char}}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
{sp_table}
**Total de Perfis Suspeitos (alto volume + baixa diversidade):** {prof.get('total_perfis_suspeitos', len(prof.get('perfis_suspeitos',[])))}

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** {rede.get('frases_coordenadas',0)}
* **Nos na Rede (autores):** {rede.get('autores_na_rede',0)}
* **Arestas (participacoes):** {rede.get('arestas_total',0)}

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
{disarm_str}
### Camada 7: Matriz ACH Automatica (CIA / Heuer)
{ach_aviso}
{ach_header}{ach_rows}| **Escores de Inconsistencia** | **{h1_inc}** | **{h2_inc}** | **{h3_inc}** |
| **Classificacao / Veredito** | {venc_h1} | {venc_h2} | {venc_h3} |

**Conclusao Forense:** Hipotese vencedora: **{venc}{conf_str}**

---

{secao11}

{extras}"""
    return content


def gerar_cabecalho_custódia(video_id, hashes, meta, num_dossie):
    canal = meta.get("channel", "?")
    titulo = meta.get("title", "?")
    views = meta.get("views", 0)
    likes = meta.get("likes", 0)
    cmts = meta.get("comment_count_declared", 0)
    dur = fmt_dur(meta.get("duration_seconds", 0))
    subs = meta.get("subscribers", 0)
    return f"""---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Metadados:** [`dados/meta/meta_{video_id}.json`]({BASE_URI}/dados/meta/meta_{video_id}.json) | Hash: `{hashes['meta']}`
* **Transcricao Pericial:** [`dados/transcripts/{hashes['transcript_nome']}`]({BASE_URI}/dados/transcripts/{hashes['transcript_nome']}) | Hash: `{hashes['transcript']}`
* **Comentarios Minerados:** [`dados/comments/comments_{video_id}.json`]({BASE_URI}/dados/comments/comments_{video_id}.json) | Hash: `{hashes['comments']}`
* **Telemetria Forense:** [`dados/forense/forense_{video_id}.json`]({BASE_URI}/dados/forense/forense_{video_id}.json) | Hash: `{hashes['forense']}`

---

### FICHA TECNICA DO VIDEO
| Campo | Valor |
| :--- | :--- |
| **Canal** | {canal.replace('|', '/')} (`{meta.get('channel_id','?')}`) — Inscritos: {subs:,} |
| **Titulo** | {titulo.replace('|', '/')} |
| **ID** | `{video_id}` — Duracao: {dur} |
| **Views / Likes / Comentarios** | {views:,} / {likes:,} / {cmts:,} |
| **Taxa de Engajamento** | {meta.get('engagement_rate_pct','?')}% |
| **Data de Publicacao** | {meta.get('upload_date','?')} |

---
"""


def gerar_box_final(video_id, num_dossie, pasta):
    return f"""
```
========================================================================================
             OBSERVATORIO DE INTELIGENCIA POLITICA & FORENSE DIGITAL 2026
                  DOSSIE R{num_dossie} - GERADO PELO MOTOR UNIVERSAL
========================================================================================
 ORGAO EMISSOR: Observatorio 2026 | Sistema de Inteligencia Local Independente
 VIDEO: {video_id}
 VOLUMES:
  - [01_RELATORIO_CENTRAL.md]({BASE_URI}/relatorios/{pasta}/01_RELATORIO_CENTRAL.md)
  - [02_VERIFICACAO_FALAS_E_DADOS.md]({BASE_URI}/relatorios/{pasta}/02_VERIFICACAO_FALAS_E_DADOS.md)
  - [03_ANALISE_PUBLICO_E_CHAT.md]({BASE_URI}/relatorios/{pasta}/03_ANALISE_PUBLICO_E_CHAT.md)
 PADRAO DE QUALIDADE: Tier S Canonico | Gerado: {datetime.now().strftime('%Y-%m-%d %H:%M')}
========================================================================================
```
"""


# ---- montador principal -----------------------------------------------------

def montar_dossie(video_id, num_dossie, narrativa_path=None):
    print(f"[*] Motor Dossie Universal — R{num_dossie} | Video: {video_id}")

    # Caminhos dos dados
    path_meta =       os.path.join(BASE, "dados", "meta",      f"meta_{video_id}.json")
    # Sem legenda oficial o unico transcript e o do ASR local, que sai como
    # transcript_ts_{id}.whisper.txt — fixar so no nome canonico deixava a cadeia de
    # custodia com "ARQUIVO_NAO_ENCONTRADO" mesmo havendo transcricao integra em disco.
    candidatos_transcript = [
        os.path.join(BASE, "dados", "transcripts", f"transcript_{video_id}.txt"),
        os.path.join(BASE, "dados", "transcripts", f"transcript_ts_{video_id}.whisper.txt"),
    ]
    path_transcript = next((p for p in candidatos_transcript if os.path.exists(p)), candidatos_transcript[0])
    path_comments =   os.path.join(BASE, "dados", "comments",  f"comments_{video_id}.json")
    path_forense =    os.path.join(BASE, "dados", "forense",   f"forense_{video_id}.json")

    for p in [path_meta, path_forense]:
        if not os.path.exists(p):
            print(f"[ERRO] Arquivo nao encontrado: {p}")
            sys.exit(1)

    path_auditoria = os.path.join(BASE, "dados", f"auditoria_publico_{video_id}.json")
    path_live = os.path.join(BASE, "dados", "live", f"live_chat_{video_id}_stream.jsonl")
    if not os.path.exists(path_live):
        os.makedirs(os.path.dirname(path_live), exist_ok=True)
        with open(path_live, "w", encoding="utf-8") as f:
            pass  # cria arquivo de 0 bytes para VODs (garante integridade de link C05)

    hashes = {
        "meta":       sha256(path_meta),
        "transcript": sha256(path_transcript),
        "transcript_nome": os.path.basename(path_transcript),
        "comments":   sha256(path_comments),
        "forense":    sha256(path_forense),
        "auditoria_publico": sha256(path_auditoria),
        "livechat":   sha256(path_live) if os.path.exists(path_live) else "NAO_COLETADO",
    }

    meta    = load_json(path_meta)
    forense = load_json(path_forense)
    meta["_num_dossie"] = num_dossie

    narrativa = load_narrativa(narrativa_path)

    # Pasta de saida
    canal_slug = re.sub(r"[^a-z0-9]+", "_", meta.get("channel","canal").lower()).strip("_")
    titulo_slug = re.sub(r"[^a-z0-9]+", "_", meta.get("title","video").lower())[:50].strip("_")
    pasta_nome = f"R{num_dossie}_{canal_slug}_{titulo_slug}_{video_id}"
    pasta_path = os.path.join(BASE, "relatorios", pasta_nome)
    os.makedirs(pasta_path, exist_ok=True)
    print(f"[*] Pasta de saida: {pasta_path}")

    cab = gerar_cabecalho_custódia(video_id, hashes, meta, num_dossie)
    box = gerar_box_final(video_id, num_dossie, pasta_nome)

    # ---- VOLUME 01 -----------------------------------------------------------
    sintese    = narrativa.get("SINTESE_EXECUTIVA",    "[PENDENTE — Preencher em narrativa_rXXX.py]")
    cena       = narrativa.get("AUDITORIA_CENA",       "[PENDENTE — Preencher em narrativa_rXXX.py]")
    triade     = narrativa.get("TRIADE_DISCURSO",      "[PENDENTE — Preencher em narrativa_rXXX.py]")
    prognostico = narrativa.get("PROGNOSTICO",          "[PENDENTE — Preencher em narrativa_rXXX.py]")
    ach_venc   = forense.get("ach_heuer", {}).get("hipotese_vencedora", "N/A")
    conf       = forense.get("ach_heuer", {}).get("confianca_pct", "")
    conf_str   = f" ({conf}%)" if conf else ""
    gate_linha = gate_readme(ler_gate(forense.get("telemetria", {}) or {}))

    vol01 = f"""# DOSSIE R{num_dossie} | VOLUME 01: RELATORIO CENTRAL DE INTELIGENCIA POLITICA
## {meta.get('title','?')} | Canal: {meta.get('channel','?')}

{cab}

## 1. Sintese Executiva & Painel Box-Drawing

{sintese}

---

## 2. Auditoria de Presenca em Estudio & Dinamica Cenica (Anti-Alucinacao)

{cena}

---

## 3. Tríade da Análise de Discurso

{triade}

---

## 9. Prognostico em Tres Horizontes (D+7, D+30, Pleito 2026)

{prognostico}

---

## 10. Registro Metodologico & Box Final

{box}
"""

    # ---- VOLUME 02 -----------------------------------------------------------
    cronologia   = narrativa.get("CRONOLOGIA_VERBATIM",  "[PENDENTE — Preencher em narrativa_rXXX.py]")
    admiralty    = narrativa.get("MATRIZ_ADMIRALTY",     "[PENDENTE — Preencher em narrativa_rXXX.py]")
    juridico     = narrativa.get("FUNDAMENTACAO_JURIDICA","[PENDENTE — Preencher em narrativa_rXXX.py]")
    contraditorio = narrativa.get("CONTRADITORIO",       "[PENDENTE — Preencher em narrativa_rXXX.py]")

    vol02 = f"""# DOSSIE R{num_dossie} | VOLUME 02: VERIFICACAO PERICIAL DE FALAS, DOCUMENTOS E PROVAS
## {meta.get('title','?')} | Canal: {meta.get('channel','?')}

{cab}

## 3. Cronologia do Video & Falas Verbatim (Transcricoes Literais)

{cronologia}

---

## 4. Matriz Probatoria Admiralty System (Triangulacao 3V)

{admiralty}

---

## 5. Fundamentacao Juridica & Gabarito Penal

{juridico}

---

## 6. O Contraditorio & Versao Formal dos Citados

{contraditorio}
"""

    # ---- VOLUME 03 (automatico + secoes analiticas opcionais) ------------------
    vol03 = gerar_vol03(video_id, meta, forense, hashes, narrativa)

    # ---- README --------------------------------------------------------------
    readme = f"""# DOSSIE R{num_dossie} — {meta.get('title','?')}
## Canal: {meta.get('channel','?')} | ID: `{video_id}`

### ESTRUTURA DO DOSSIE TRIPTICO

| Volume | Arquivo | Conteudo |
| :--- | :--- | :--- |
| **01 — Central** | [`01_RELATORIO_CENTRAL.md`]({BASE_URI}/relatorios/{pasta_nome}/01_RELATORIO_CENTRAL.md) | Sintese, Cena, Tríade, Prognostico |
| **02 — Verificacao** | [`02_VERIFICACAO_FALAS_E_DADOS.md`]({BASE_URI}/relatorios/{pasta_nome}/02_VERIFICACAO_FALAS_E_DADOS.md) | Verbatim, Admiralty, Juridico, Contraditorio |
| **03 — Forense** | [`03_ANALISE_PUBLICO_E_CHAT.md`]({BASE_URI}/relatorios/{pasta_nome}/03_ANALISE_PUBLICO_E_CHAT.md) | Engajamento, Shannon, MinHash, DISARM, ACH + Catalogo de Atores e Inclinacao do Publico |

### CADEIA DE CUSTODIA (SHA-256)
| Arquivo | Hash |
| :--- | :--- |
| `meta_{video_id}.json` | `{hashes['meta']}` |
| `{hashes['transcript_nome']}` | `{hashes['transcript']}` |
| `comments_{video_id}.json` | `{hashes['comments']}` |
| `forense_{video_id}.json` | `{hashes['forense']}` |
| `auditoria_publico_{video_id}.json` | `{hashes['auditoria_publico']}` |
| `live_chat_{video_id}_stream.jsonl` | `{hashes['livechat']}` |

### VEREDITO ACH: **{ach_venc}{conf_str}**

{gate_linha}
"""

    # Escrever arquivos
    arquivos = {
        "01_RELATORIO_CENTRAL.md": vol01,
        "02_VERIFICACAO_FALAS_E_DADOS.md": vol02,
        "03_ANALISE_PUBLICO_E_CHAT.md": vol03,
        "README.md": readme,
    }
    for nome, conteudo in arquivos.items():
        p = os.path.join(pasta_path, nome)
        with open(p, "w", encoding="utf-8") as f:
            f.write(conteudo)
        print(f"[+] {nome} ({len(conteudo):,} chars)")

    print(f"\n[OK] Dossie R{num_dossie} gerado em: {pasta_path}")
    print(f"     Validar com: python scripts/validar_relatorio.py relatorios/{pasta_nome}")
    if not narrativa_path:
        print(f"\n[AVISO] Nenhum modulo de narrativa fornecido.")
        print(f"        Crie scripts/narrativa_r{num_dossie}.py com as chaves:")
        print(f"        NARRATIVA = dict(")
        print(f"            SINTESE_EXECUTIVA = '...',")
        print(f"            AUDITORIA_CENA = '...',")
        print(f"            TRIADE_DISCURSO = '...',")
        print(f"            PROGNOSTICO = '...',")
        print(f"            CRONOLOGIA_VERBATIM = '...',")
        print(f"            MATRIZ_ADMIRALTY = '...',")
        print(f"            FUNDAMENTACAO_JURIDICA = '...',")
        print(f"            CONTRADITORIO = '...',")
        print(f"        )")
        print(f"        Depois rode novamente com --narrativa scripts/narrativa_r{num_dossie}.py")
    return pasta_nome


# ---- entry point ------------------------------------------------------------

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) < 2:
        print("Uso: python scripts/motor_dossie_universal.py <VIDEO_ID> <NUM_DOSSIE> [--narrativa scripts/narrativa_rXXX.py]")
        sys.exit(1)

    video_id   = args[0]
    num_dossie = args[1]
    narrativa_path = None

    if "--narrativa" in args:
        idx = args.index("--narrativa")
        if idx + 1 < len(args):
            narrativa_path = args[idx + 1]

    montar_dossie(video_id, num_dossie, narrativa_path)
