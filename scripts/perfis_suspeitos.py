#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lista mecânica de autores, falas e comportamentos suspeitos de um vídeo coletado.

Lê `dados/comments/comments_<ID>.json` + `dados/forense/forense_<ID>.json` +
`dados/base_contas_inorganicas_bots.json` e grava `relatorios/SUSPEITOS_<ID>.md`.

Por que existe: o Motor V2 conta os scripts coordenados, mas não os atribui a
autores nem cruza o handle com o histórico cross-video do projeto — que é o que
sustenta (ou derruba) uma acusação de CIB.

Uso:
    python scripts/perfis_suspeitos.py <VIDEO_ID> [--min-msgs 3] [--sem-cross-video]
"""

import argparse
import glob
import hashlib
import json
import math
import os
import re
import sys
import unicodedata
from collections import Counter, defaultdict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE_DIR, "dados")
REL = os.path.join(BASE_DIR, "relatorios")

STOPWORDS = set("""a o as os um uma e é de da do das dos em no na nos nas para com sem que se
como mais menos muito muita não sim eu tu ele ela nós vocês meu minha seu sua dele dela por
quando onde quem qual quais isso isto aquilo já foi ser são está estão sendo ter tem temos
aí eh ah ai la ca so tbm q k pq vlw abs bjo pra pro num nas""".split())

PADROES = {
    "slogan/branding partidário": r"futuro.{0,20}glorioso|#?14\b|🐆|🟨⬛⬜|missa?o (o|é|:)",
    "recrutamento/convite operacional": r"topa (fazer|participar)|entrar no (grupo|whats|zape)|me chama (no|na) (priv|direct|dm)|chama no (priv|direct|dm|zap)|grupo do (zap|whats)|(whatsapp|telegram|pix)( |:)|se inscreva no canal|link na bio|doac?ao|doa(?:r|ndo) (o )?valor",
    "incitação a medida judicial/denúncia": r"vou (te |o |vos )?(processar|denunciar)|denúncia|notifica(r|ção)|crime eleitoral|justiça eleitoral|pq rf|cartório",
    "etiquetamento de terceiros (@)": r"(?<![\w.+-])@[A-Za-z0-9_.\-]{3,30}",
    "ataque pessoal/qualificação moral": r"\b(escravo|alienado|manipula|lacaio|pagista|baba|idiota|otário|lixo|cafetina|mentiroso|corrompid|mamador)\w*\b",
    "texto em língua estrangeira": r"\b(the|you|and for|with|is not|hello)\b",
}


def norm(txt: str) -> list:
    txt = unicodedata.normalize("NFKD", txt or "")
    return re.sub(r"[^a-z0-9 ]+", " ", txt.lower() + " ").split()


def toks(txt: str) -> set:
    return {t for t in norm(txt) if t not in STOPWORDS and len(t) > 2}


def h_char(txt: str) -> float:
    c = Counter(txt)
    n = sum(c.values())
    if not n:
        return 0.0
    return -sum((v / n) * math.log2(v / n) for v in c.values())


def jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if a and b else 0.0


def celula(txt: str) -> str:
    """Texto seguro dentro de tabela markdown."""
    return re.sub(r"\s+", " ", str(txt)).replace("|", "¦").strip()


def lista_comentarios(dados) -> list:
    """comments_*.json nem sempre é uma lista: alguns arquivos são envelope ou dict."""
    if isinstance(dados, list):
        return [c for c in dados if isinstance(c, dict)]
    if isinstance(dados, dict):
        for chave in ("comments", "comentarios", "itens", "data", "result"):
            if isinstance(dados.get(chave), list):
                return [c for c in dados[chave] if isinstance(c, dict)]
        return [v for v in dados.values() if isinstance(v, dict) and ("author" in v or "text" in v)]
    return []


def carregar(video_id: str):
    cs = lista_comentarios(json.load(open(os.path.join(DADOS, "comments", f"comments_{video_id}.json"),
                                          encoding="utf-8")))
    fp = os.path.join(DADOS, "forense", f"forense_{video_id}.json")
    forn = json.load(open(fp, encoding="utf-8")) if os.path.exists(fp) else {}
    mp = os.path.join(DADOS, "meta", f"meta_{video_id}.json")
    meta = json.load(open(mp, encoding="utf-8")) if os.path.exists(mp) else {}
    return cs, forn, meta


def base_inorganica() -> dict:
    p = os.path.join(DADOS, "base_contas_inorganicas_bots.json")
    if not os.path.exists(p):
        return {}
    dados = json.load(open(p, encoding="utf-8"))
    return {pf["author_id"]: pf for pf in dados.get("perfis", []) if pf.get("author_id")}


def cross_video(author_ids: set, este: str) -> dict:
    """Em quantos outros vídeos do acervo cada author_id aparece, e com quantas msgs.

    Só entram arquivos canônicos (`comments_<11 caracteres>.json`): as variantes
    `.snapshot-*`, `.info` e `.bak` duplicariam a mesma coleta sob outro nome.
    """
    out = defaultdict(dict)
    for arq in sorted(glob.glob(os.path.join(DADOS, "comments", "comments_*.json"))):
        vid = re.sub(r"^comments_|\.json$", "", os.path.basename(arq))
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", vid) or vid == este:
            continue
        try:
            dados = lista_comentarios(json.load(open(arq, encoding="utf-8")))
        except Exception:
            continue
        cont = Counter(c.get("author_id") for c in dados if c.get("author_id") in author_ids)
        for aid, q in cont.items():
            out[aid][vid] = q
    return out


BRANDING = re.compile(r"renan santos|#?\s*14\b|🐆|🟨⬛⬜|futuro.{0,20}glorioso|missa?o\b|1️⃣4️⃣|vencer ou morrer",
                      re.I)
# Mais estreita que BRANDING: só o que é marca ostensiva, não a palavra corrente "missão".
SLOGAN = re.compile(r"renan santos|🐆|🟨⬛⬜|1️⃣|futuro.{0,20}glorioso|vencer ou morrer", re.I)
LOUCACAO = re.compile(r"\b(otimo|otima|muito bom|muito bom|excelente|parabens|perfeito|maravilhoso|"
                      r"impecavel|necessario|cirurgico|sensacional|show|top|gosto|obrigado|valeu)\b", re.I)


def info_cluster(texto: str) -> tuple:
    """(tem marca de branding, é só louvação genérica) — o Jaccard não diferencia isso."""
    t = celula(texto)
    return bool(BRANDING.search(t)), bool(LOUCACAO.search(t)) and not BRANDING.search(t)


def anel_respostas(cs: list, minimo: int = 3) -> list:
    """Duplas que respondem uma à outra acima do ruído — anel de conversa, não audiência difusa."""
    dono = {c.get("id"): c.get("author") for c in cs}
    arcos = defaultdict(int)
    for c in cs:
        if not c.get("is_reply"):
            continue
        a, b = c.get("author"), dono.get(c.get("parent_id"))
        if a and b and a != b:
            arcos[(a, b)] += 1
    pares = {}
    for (a, b), q in arcos.items():
        chave = tuple(sorted((a, b)))
        d = pares.setdefault(chave, {"a": chave[0], "b": chave[1], "a_para_b": 0, "b_para_a": 0})
        if a == chave[0]:
            d["a_para_b"] = q
        else:
            d["b_para_a"] = q
    saida = [d for d in pares.values() if d["a_para_b"] + d["b_para_a"] >= minimo]
    return sorted(saida, key=lambda d: -(d["a_para_b"] + d["b_para_a"]))


def perfis(cs: list, min_msgs: int) -> list:
    por_autor = defaultdict(list)
    for c in cs:
        if c.get("author"):
            por_autor[c["author"]].append(c)
    ids = {c.get("id"): c.get("author") for c in cs}
    linhas = []
    for autor, msgs in por_autor.items():
        n = len(msgs)
        if n < min_msgs:
            continue
        corpus = " ".join(m.get("text", "") for m in msgs)
        tokens = [t for t in norm(corpus) if t not in STOPWORDS and len(t) > 2]
        top = Counter(tokens).most_common(1)[0] if tokens else ("—", 0)
        unicos = len({(m.get("text") or "").strip().lower() for m in msgs})
        alvos_pai = [ids[m["parent_id"]] for m in msgs if m.get("parent_id") in ids]
        cross = sum(1 for a in alvos_pai if a != autor)
        selfrep = sum(1 for a in alvos_pai if a == autor)
        linhas.append({
            "autor": autor,
            "author_id": msgs[0].get("author_id"),
            "uploader": bool(msgs[0].get("author_is_uploader")),
            "msgs": n,
            "unicos": unicos,
            "repeticoes": n - unicos,
            "primeiras": sum(1 for m in msgs if m.get("parent_id") == "root"),
            "selfrep": selfrep,
            "cross": cross,
            "cross_pct": round(100 * cross / n),
            "likes": sum(int(m.get("likes") or 0) for m in msgs),
            "h_char": round(h_char(corpus[:20000]), 3),
            "monotopia": round(100 * top[1] / max(len(tokens), 1)),
            "termo": top[0],
            "editados": sum(1 for m in msgs if m.get("editado")),
        })
    return sorted(linhas, key=lambda x: (-x["msgs"], -x["likes"]))


def scripts(cs: list, limiar: float = 0.75) -> list:
    """Grupos de near-duplicate com os autores nomeados (união-achaque)."""
    pares = [(c, toks(c.get("text", ""))) for c in cs if len(toks(c.get("text", ""))) >= 2]
    pai = list(range(len(pares)))

    def raiz(i):
        while pai[i] != i:
            pai[i] = pai[pai[i]]
            i = pai[i]
        return i

    for i in range(len(pares)):
        for j in range(i + 1, len(pares)):
            a, b = pares[i][1], pares[j][1]
            # Filtro barato: Jaccard ≥ 0,75 exige conjuntos de tamanho comparável.
            if len(b) * 4 < len(a) or len(a) * 4 < len(b):
                continue
            if jaccard(a, b) >= limiar:
                ra, rb = raiz(i), raiz(j)
                if ra != rb:
                    pai[rb] = ra
    grupos = defaultdict(list)
    for i, (c, _) in enumerate(pares):
        grupos[raiz(i)].append(c)
    saida = []
    for membros in grupos.values():
        autores = sorted({m["author"] for m in membros})
        if len(membros) < 2 or len(autores) < 2:
            continue
        mais_longa = max(membros, key=lambda m: len(m.get("text") or ""))
        mais_curtas = min(membros, key=lambda m: len(m.get("text") or ""))
        marca, louvacao = info_cluster(mais_longa.get("text") or "")
        saida.append({
            "ocorrencias": len(membros),
            "autores": autores,
            "variacoes": len({(m.get("text") or "").strip().lower() for m in membros}),
            "likes": sum(int(m.get("likes") or 0) for m in membros),
            "branding": marca,
            "louvacao": louvacao,
            "amostra": celula(mais_longa.get("text"))[:170],
            "curta": celula(mais_curtas.get("text"))[:70],
            "itens": [(m["author"], celula(m.get("text"))[:230]) for m in
                      sorted(membros, key=lambda m: (m["author"].lower(), len(m.get("text") or "")))],
        })
    return sorted(saida, key=lambda g: (-len(g["autores"]), -g["ocorrencias"]))


def padroes_de_conduta(cs: list, alvos: set) -> dict:
    ach = defaultdict(list)
    for c in cs:
        if c.get("author") not in alvos:
            continue
        txt = c.get("text") or ""
        for nome, rex in PADROES.items():
            m = re.search(rex, txt, re.I | re.S)
            if m:
                ach[nome].append({"msg": c, "trecho": m.group(0)})
    return ach


def contagem_na_base_toda(cs: list) -> dict:
    """As mesmas condutas medidas sobre TODA a base, para não enganar com o recorte."""
    out = {}
    for nome, rex in PADROES.items():
        r = re.compile(rex, re.I | re.S)
        msgs = [c for c in cs if r.search(c.get("text") or "")]
        out[nome] = (len(msgs), len({c.get("author") for c in msgs if c.get("author")}))
    return out


def bandeiras(linhas: list, cs: list, xv: dict, base: dict) -> list:
    """Comportamentos observáveis empilhados por conta: duas ou mais bandeiras = linha revista."""
    slogan = defaultdict(int)
    for c in cs:
        a = c.get("author")
        if a and SLOGAN.search(c.get("text") or ""):
            slogan[a] += 1
    saida = []
    for l in linhas:
        fl = []
        nv = len(xv.get(l["author_id"], {})) + 1
        if l["uploader"]:
            continue
        if l["likes"] == 0 and l["msgs"] >= 5:
            fl.append(f"zero alcance ({l['msgs']} msgs, 0 likes)")
        if l["selfrep"] >= 5:
            fl.append(f"monólogo: {l['selfrep']} continuações do próprio fio")
        if l["repeticoes"] >= 3:
            fl.append(f"repete o próprio texto ({l['repeticoes']}×)")
        pf = base.get(l["author_id"]) or {}
        if pf:
            fl.append(f"já cadastrada (IMC {pf.get('score', '—')})")
        if slogan.get(l["autor"], 0) >= 2:
            fl.append(f"marca partidária em {slogan[l['autor']]} msgs")
        if nv >= 5:
            fl.append(f"ativa em {nv} vídeos do acervo")
        if len(fl) >= 2:
            saida.append({"autor": l["autor"], "msgs": l["msgs"], "likes": l["likes"],
                          "editados": l["editados"], "fl": fl})
    return sorted(saida, key=lambda d: (-len(d["fl"]), -d["msgs"]))


def montar(video_id, meta, forn, cs, linhas, scripts_v, condutas, xv, base, min_msgs, aneis) -> str:
    gran = forn.get("telemetria", {}).get("granularidade", {})
    L = []
    p = L.append
    p(f"# 🕵️ AUTORES, FALAS E CONDUTAS SUSPEITAS — `{video_id}`")
    p("")
    p(f"> **{meta.get('title', '—')}** · canal **{meta.get('channel', '—')}** · "
      f"publicado {meta.get('upload_date', '—')} · {meta.get('views', '—')} views · "
      f"{meta.get('likes', '—')} likes · {meta.get('comment_count_declared', '—')} comentários declarados.")
    p(f"> Base efetivamente analisada: **{len(cs):,} mensagens** de "
      f"**{len({c.get('author') for c in cs}):,} autores**; aqui entram **{len(linhas)}** autores "
      f"com ≥ {min_msgs} mensagens e todos os que participam de script compartilhado.")
    p("")
    p("## 0. Condição de prova (antes de ler qualquer linha abaixo)")
    p("")
    cad = gran.get("cadencia_valida")
    p(f"- Resolução temporal da base: **{gran.get('bucket_seg', '—')} s** por bucket "
      f"({gran.get('buckets_distintos', '—')} buckets distintos). "
      f"Cadência apta a evidenciar rajada: **{'🟢 SIM' if cad else '🟥 NÃO'}** — "
      f"{gran.get('motivo', 'motivo não registrado no JSON do motor')}.")
    p("- Portanto **nenhuma linha desta lista usa ritmo de envio como indício**. O que sustenta suspeita "
      "aqui é conteúdo repetido, autoria declarada e histórico cross-video.")
    resolv = Counter(int(c.get("resolucao_seg") or 0) for c in cs)

    def _unidade(r):
        if r >= 3600:
            return f"{r // 3600} h"
        if r >= 60:
            return f"{r // 60} min"
        return f"{r} s"

    detalhe = ", ".join(f"**{q:,}** mensagens com resolução de {_unidade(r)}"
                        for r, q in sorted(resolv.items(), key=lambda t: -t[1]) if r)
    edit = sum(1 for c in cs if c.get("editado"))
    p(f"- Composição real da base, medida nesta execução (não herdada do motor): {detalhe}; "
      f"**{edit}** mensagens marcadas como editadas. A mediana é "
      f"{gran.get('resolucao_mediana_seg', '—')} s — a cauda fina não devolve cadência por minuto, "
      "porque só cobre os comentários colhidos na primeira hora após o upload.")
    p("- Repetição por si só não prova coordenação: slogan replicado por militante convencido e por "
      "script de gabinete geram o mesmo Jaccard. A coluna 'Cadastro' diz se a conta **já estava** "
      "registrada no dossiê de contas inorgânicas; quando diz `—`, a suspeita é **de padrão**, não de pertencimento.")
    p("- **A string de polo do cadastro ('Pró-MBL', 'Anti-MBL / Pró-Nando') não é prova de adesão e não "
      "deve ser citada como tal.** Ela sai de `detector_militancia_coordenada.py`, que conta acertos de "
      "léxico em duas listas e nomeia o polo com `tp_anti > tp_mbl * 1,5` — com `tp_mbl = 0`, **um único "
      "acerto** batiza a conta. E a contagem é por substring, sem distinguir uso de citação: a palavra "
      "dita pelo acusador virou a adesão do réu.")
    def _tp(pf):
        d1 = (pf.get("imc_breakdown") or {}).get("D1_narrativa") or 0
        return max(0, round((d1 - 10) / 5))

    nomeados = [pf for pf in base.values() if pf.get("polo") and pf["polo"] != "Neutro / Misto"]
    fragil = sum(1 for pf in nomeados if _tp(pf) <= 1)
    pct_fragil = round(100 * fragil / len(nomeados)) if nomeados else 0
    p(f"- Medido no dossiê de contas agora: **{fragil} de {len(nomeados)}** polos nomeados "
      f"({pct_fragil}%) repousam em ≤ 1 acerto de léxico. Use o cadastro para **identidade e histórico**, "
      "nunca para polaridade; a polaridade se lê das mensagens da própria conta.")
    src = os.path.join(DADOS, "comments", f"comments_{video_id}.json")
    try:
        sha = hashlib.sha256(open(src, "rb").read()).hexdigest()
        p(f"- Cadeia de custódia (Regra 1 do Tier S): SHA-256 de `dados/comments/comments_{video_id}.json` "
          f"= `{sha}`.")
    except OSError:
        pass
    p("")
    p("## 1. Scripts quase-idênticos com autoria nominal (Jaccard ≥ 0,75)")
    p("")
    p("Classificados por **força probatória**, não por contagem: grupo de louvação genérica tem o mesmo "
      "Jaccard de um script de gabinete, mas não prova nada. `🐆` = traz marca do Missão/Renan Santos; "
      "`📣` = só louvação ao canal (baixa informação).")
    p("")
    p("| Ocorr. | Autores | Variações | Likes | Natureza | Quem postou | Texto |")
    p("| :---: | :---: | :---: | :---: | :---: | :--- | :--- |")
    ordenados = sorted(scripts_v, key=lambda g: (not g["branding"], g["louvacao"],
                                                 -len(g["autores"]), -g["ocorrencias"]))
    for g in ordenados[:30]:
        nomes = ", ".join(f"`{a}`" for a in g["autores"][:8])
        if len(g["autores"]) > 8:
            nomes += f" … (+{len(g['autores']) - 8})"
        natureza = "🐆 script Missão" if g["branding"] else ("📣 louvação" if g["louvacao"] else "—")
        p(f"| {g['ocorrencias']} | {len(g['autores'])} | {g['variacoes']} | {g['likes']} | {natureza} | "
          f"{nomes} | `{g['amostra']}` |")
    if not scripts_v:
        p("| — | — | — | — | — | — | nenhum grupo com ≥2 autores |")
    p("")
    p("## 2. Autores por volume, diversidade e forma de participação")
    p("")
    p("O coletor marca `is_reply` em **todas** as mensagens (o InnerTube devolve `parentCommentId` até "
      "para comentário de primeira camada), então esse campo não informa nada. As três colunas de "
      "participação foram recalculadas sobre `parent_id`: **Topo** = comentário aberto na página do "
      "vídeo (`parent_id = root`); **→ outrem** = resposta a fio de outra conta; **auto-thread** = "
      "continuação que a conta escreve no próprio fio.")
    p("")
    p("| Autor | Msgs | Textos únicos | Repetições | Topo | → outrem | auto-thread | Likes | H_char | Monotopia | Cadastro |")
    p("| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |")
    for l in linhas[:45]:
        pf = base.get(l["author_id"]) or {}
        cad = f"IMC {pf.get('score', '—')} · {pf.get('categoria', '—')}" if pf else "—"
        marcador = " *(canal autor)*" if l["uploader"] else ""
        p(f"| `{l['autor']}`{marcador} | {l['msgs']} | {l['unicos']} | {l['repeticoes']} | "
          f"{l['primeiras']} | {l['cross']} | {l['selfrep']} | "
          f"{l['likes']} | {l['h_char']} | {l['monotopia']}% `{l['termo']}` | {cad} |")
    p("")
    p("## 3. Anel de respostas (quem responde de quem, acima do ruído)")
    p("")
    p("Duas contas que se respondem em cadeia longa não são audiência difusa: são conversa privada "
      "publicada. Volume alto **sem** likes é o segundo indício — a mensagem não chegou a ninguém.")
    p("")
    p("| Conta A | Conta B | A→B | B→A | Total | Likes somados de A e B |")
    p("| :--- | :--- | :---: | :---: | :---: | :---: |")
    likes_por_autor = defaultdict(int)
    for c in cs:
        if c.get("author"):
            likes_por_autor[c["author"]] += int(c.get("likes") or 0)
    for d in aneis[:20]:
        total = d["a_para_b"] + d["b_para_a"]
        p(f"| `{d['a']}` | `{d['b']}` | {d['a_para_b']} | {d['b_para_a']} | {total} | "
          f"{likes_por_autor.get(d['a'], 0) + likes_por_autor.get(d['b'], 0)} |")
    if not aneis:
        p("| — | — | — | — | — | nenhuma dupla com ≥ 3 respostas mútuas |")
    p("")
    p("## 4. Cross-video: os mesmos `author_id` em outros vídeos do acervo")
    p("")
    p("Estar em muitos vídeos não é anomalia — é o rastro que permite dizer se a mesma mão reaparece "
      "onde o mesmo assunto está. Só contam arquivos canônicos (`comments_<ID>.json`); variantes de "
      "snapshot/`.info` ficam de fora para não duplicar a mesma coleta.")
    p("")
    p("| Autor | Vídeos no acervo | Msgs somadas | Outros vídeos (msg) |")
    p("| :--- | :---: | :---: | :--- |")
    ordenadas = sorted(linhas, key=lambda l: -len(xv.get(l["author_id"], {})))
    mostradas = 0
    for l in ordenadas:
        outros = xv.get(l["author_id"], {})
        if not outros:
            continue
        detalhes = ", ".join(f"`{v}`×{q}" for v, q in sorted(outros.items(), key=lambda t: -t[1])[:6])
        if len(outros) > 6:
            detalhes += " …"
        p(f"| `{l['autor']}` | {len(outros) + 1} | {l['msgs'] + sum(outros.values())} | {detalhes} |")
        mostradas += 1
        if mostradas >= 25:
            break
    if not mostradas:
        p("| — | — | — | nenhum autor desta lista aparece em outro vídeo coletado |")
    p("")
    p("## 5. Condutas observáveis no texto")
    p("")
    p("Escopo: **somente os autores desta lista** (≥ "
      f"{min_msgs} mensagens). As duas últimas colunas dão o mesmo padrão medido sobre a base inteira — "
      "se o número sobe muito, o padrão é fala corriqueira do público, não conduta de poucos. "
      "A coluna 'trecho' é **a literalidade que disparou a expressão regular**, não um resumo: "
      "o enquadramento (a quem serve o ato) é decisão do analista, não do script.")
    p("")
    p("| Conduta | Msgs (recorte) | Autores (recorte) | Msgs (base toda) | Autores (base toda) | Trecho que disparou | Quem |")
    p("| :--- | :---: | :---: | :---: | :---: | :--- | :--- |")
    total_base = contagem_na_base_toda(cs)
    for nome, hits in sorted(condutas.items(), key=lambda t: -len(t[1])):
        autores = sorted({h["msg"]["author"] for h in hits})
        candidatos = [h for h in hits if not h["msg"].get("author_is_uploader")] or hits
        mais_likada = max(candidatos, key=lambda h: int(h["msg"].get("likes") or 0))
        tb, ab = total_base.get(nome, (0, 0))
        p(f"| **{nome}** | {len(hits)} | {len(autores)} | {tb} | {ab} | "
          f"`{celula(mais_likada['trecho'])[:40]}` — “{celula(mais_likada['msg'].get('text'))[:110]}” | "
          f"`{', '.join(a for a in autores[:4])}`{' …' if len(autores) > 4 else ''} |")
    if not condutas:
        p("| — | — | — | — | — | nenhuma conduta expressiva no recorte | — |")
    p("")
    marcas = [g for g in scripts_v if g["branding"]]
    aid = {c.get("author"): c.get("author_id") for c in cs}
    p("## 6. Falas literais dos grupos com marca partidária (🐆)")
    p("")
    p(f"São **{len(marcas)}** os grupos de §1 que carregam marca de partido/movimento. Aqui entra cada "
      "mensagem desses grupos, escrita como foi digitada — é a lista de falas repetidas, sem paráfrase. "
      "'Cadastro' é o que já constava no dossiê de contas inorgânicas antes desta coleta.")
    p("")
    for n, g in enumerate(marcas, 1):
        p(f"### 6.{n} `{g['amostra'][:80]}`")
        p("")
        p(f"{g['ocorrencias']} mensagens de {len(g['autores'])} autores distintos · "
          f"{g['variacoes']} variações de grafia · {g['likes']} likes somados.")
        p("")
        p("| Autor | Fala literal | Cadastro |")
        p("| :--- | :--- | :--- |")
        for autor, texto in g["itens"]:
            pf = base.get(aid.get(autor)) or {}
            cad = f"IMC {pf.get('score', '—')} · {pf.get('categoria', '—')}" if pf else "—"
            p(f"| `{celula(autor)}` | “{texto}” | {cad} |")
        p("")
    fls = bandeiras(linhas, cs, xv, base)
    p("## 7. Comportamentos empilhados por conta (≥ 2 bandeiras)")
    p("")
    p("Bandeira não é culpa: cada uma é uma anomalia mensurável nesta base. O peso vem do empilhamento "
      "— e nenhuma delas substitui os 3 vértices da Regra 3. Volume e edição ficam fora das bandeiras "
      "(escrever muito e editar o comentário são atos banais); a conta do canal está fora da tabela "
      "porque responder na própria página é ofício, não operação.")
    p("")
    p("| Conta | Msgs | Likes | Editadas | Bandeiras |")
    p("| :--- | :---: | :---: | :---: | :--- |")
    for d in fls[:40]:
        p(f"| `{d['autor']}` | {d['msgs']} | {d['likes']} | {d['editados']} | {' · '.join(d['fl'])} |")
    if not fls:
        p("| — | — | — | — | nenhuma conta acumulou 2 bandeiras |")
    p("")
    p("---")
    p("")
    p(f"*Gerado por `scripts/perfis_suspeitos.py` sobre `dados/comments/comments_{video_id}.json` "
      f"(hash em §0). Nada aqui é acusação individual: cada linha é indício de padrão, e indício de "
      f"padrão não eleva fato sem os 3 vértices da Regra 3 do Tier S.*")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video_id")
    ap.add_argument("--min-msgs", type=int, default=3)
    ap.add_argument("--sem-cross-video", action="store_true",
                    help="pula o varredura dos 256 arquivos de comentários (mais rápida)")
    args = ap.parse_args()

    cs, forn, meta = carregar(args.video_id)
    base = base_inorganica()
    linhas = perfis(cs, args.min_msgs)
    scripts_v = scripts(cs)
    alvos = {l["autor"] for l in linhas} | {a for g in scripts_v for a in g["autores"]}
    condutas = padroes_de_conduta(cs, alvos)
    aneis = anel_respostas(cs)
    xv = {} if args.sem_cross_video else cross_video({l["author_id"] for l in linhas if l["author_id"]},
                                                     args.video_id)

    os.makedirs(REL, exist_ok=True)
    out = os.path.join(REL, f"SUSPEITOS_{args.video_id}.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write(montar(args.video_id, meta, forn, cs, linhas, scripts_v, condutas, xv, base,
                       args.min_msgs, aneis))

    print(f"[+] {out}")
    print(f"    base: {len(cs):,} msgs · autores ≥{args.min_msgs} msgs: {len(linhas)} · "
          f"scripts multi-autor: {len(scripts_v)} · condutas tipificadas: {len(condutas)} · "
          f"cruzados cross-video: {sum(1 for l in linhas if xv.get(l['author_id']))}")


if __name__ == "__main__":
    main()
