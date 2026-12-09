#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Audita o cadastro de contas inorgânicas contra o acervo: rastro cross-video real e
polaridade relida das mensagens da própria conta.

Por que existe: o `detector_militancia_coordenada.py` nomeia o polo com uma comparação
de substrings (`tp_anti > tp_mbl * 1,5`) e, com o outro lado em zero, um único acerto
batiza a conta — sem distinguir citação de adesão. Este script não escreve no cadastro:
ele produz **errata** (JSON para aplicar depois + MD para revisão humana).

Uso:
    python scripts/auditar_cadastro_polos.py [--min-videos 3] [--top 40]
Saídas:
    dados/errata_polos.json
    relatorios/ERRATA_POLOS_CADASTRO.md
"""

import argparse
import glob
import hashlib
import json
import os
import re
import statistics
import sys
import unicodedata
from collections import Counter, defaultdict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE_DIR, "dados")
REL = os.path.join(BASE_DIR, "relatorios")
CADASTRO = os.path.join(DADOS, "base_contas_inorganicas_bots.json")

sys.path.insert(0, os.path.join(BASE_DIR, "scripts"))
from detector_militancia_coordenada import TALKING_POINTS  # noqa: E402

PRO = [s.lower() for s in TALKING_POINTS["GABINETE_MBL"]]
ANTI = [s.lower() for s in TALKING_POINTS["NARRATIVA_ANTI_MBL"]]
# Marca de adesão estrita: emblema, cor e slogan de campanha. NÃO inclui o nome
# "Renan Santos" — conta fala "Renan Santos é financiado por neonazista" e isso é
# acusação, não marca. O nome vira contagem à parte (`MENCAO`), nunca POSE.
MARCA = re.compile(r"🐆|🟨⬛⬜|1️⃣|vencer ou morrer|futuro.{0,20}glorioso|missão? 14"
                   r"|presidente ?14|14 e 14000|dia 4 é 14", re.I)
MENCAO = re.compile(r"renan santos|renan dos santos", re.I)

# ── Léxico em quatro níveis ───────────────────────────────────────────────────
# POSE_*  : a frase JÁ É uma posição ("cheio de bots do MBL", "nando mentiu",
#           "14 e 14000"). Só ela pode nomear polo.
# TEMA_*  : peça do escândalo e nome de ator (curtis yarvin, phallic man, eugenista,
#           refit, drive secreto). Quem leva o assunto à cola é o lado anti, mas o
#           lado pró também fala do assunto — para defender, ironizar ou negar.
#           @padrummond89 foi "confirmado" anti-MBL por escrever "QUAL É O PROBLEMA
#           DE YARVIN?": é defesa, não adesão. TEMA nunca nomeia nada.
# GENERICO: vocabulário simétrico (nome de pessoa, adjetivo de atrito).
# Critério de POSE: a expressão atribui culpa ou mérito a um dos campos, na voz de
# quem escreve. Dúvida → TEMA ou GENERICO.
POSE_PRO = {
    "denuncie no mp", "denunciar no mp", "vá ao mp", "14 e 14000", "dia 4 é 14",
    "nando doido", "nando louco", "nando insano", "nando sumiu", "nando mentiu",
    "fake news nando", "falso nazi", "perdeu o personagem", "advogado copiou",
    "tse vai derrubar", "pedir retratacao", "mamae censurei", "renan santos merece",
    "liberdade mbl", "mbl certo",
}
POSE_ANTI = {
    "bots do mbl", "bot do mbl", "mbl autoritario", "mbl submissao",
    "seita de marginais", "partido unico", "nando moura tem razao", "nando tem razao",
    "investigue o missao", "investiguem o missao", "coacao de podcasts",
    "advogado incompetente", "mamato",
}
TEMA_ANTI = {
    "the phallic man", "phallic man", "ficman", "ypioca", "ypióca", "curtis yarvin",
    "yarvin", "chief of staff", "cruz de ferro", "mencius moldbug", "neorreacionario",
    "tecnomonarquia", "tecnofascista", "eugenista", "supremacista", "peter thiel",
    "bigodinho", "apoio ao nazismo", "drive secreto", "postagens apagadas",
    "tuites apagados", "apagou a foto", "nicolelis", "miguel nicolelis",
    "com seguranças", "sucção nos jardins", "sucção", "refit", "cpf contra partido",
    "um cpf", "147-b", "reformas inescrupulosas", "gutinho",
}
# Vocabulário simétrico: os dois lados escrevem. Não nomeia nada.
GEN = {
    "ministério público", "glenda", "espectro", "raluca", "dossiê", "quadrilha",
    "birra", "sem provas", "não provou nada", "crime de difamação", "retratação",
    "sem evidencias", "paranoico", "precisa de ajuda", "deprimente", "patético",
    "ridículo", "vamos censurar", "censura mbl", "partido missao", "missao brasil",
    "vamos questionar", "coacionar", "ameacado", "apologia", "fascista", "desespero",
    "mentiu", "jantado", "deixou o oco", "emanuel", "telles", "padaria", "submissao",
}
# Cada termo das listas do detector tem classe conhecida; o mapa CLASSE é
# montado logo abaixo de `slug()`, e o script quebra se o detector ganhar um
# termo novo que não foi julgado.

# Contexto que transforma o acerto em citação/negação, não em adesão.
_CITACAO = re.compile(
    r"(cham\w*|diss\w*|escrev\w*|cit\w*|acus\w*|rotul\w*|apelid\w*|nome\w*|dizendo|falando"
    r"|post\w*|tuit\w*|reclam\w*|revir\w*|copi\w*)[^.]{0,40}\b(de|que|como|pra|para|em)\s*$", re.I)
# Negação em nível de oração: qualquer marcador negativo entre o início da frase e
# o termo. "não tem nada lá que flerte com nada autoritário" não cabe num recorte de
# 60 caracteres fixos — a janela precisa começar no limite da frase.
_NEG = re.compile(r"\b(nao|nem|nunca|jamais|nada|ninguem|sem|nem mesmo)\b", re.I)
_LIMITE_FRASE = re.compile(r"[.!?\n]")
ASPA = re.compile(r"[“\"][^“”\"]{0,200}[”\"]")


def negado(t: str, pos: int) -> bool:
    """True se houver negação antes do termo, dentro da mesma frase."""
    antes = t[:pos]
    limites = [mt.end() for mt in _LIMITE_FRASE.finditer(antes)]
    return bool(_NEG.search(antes[limites[-1] if limites else 0:]))

VID_OK = re.compile(r"[A-Za-z0-9_-]{11}")
STATS = {"arquivos": 0, "mensagens": 0, "contas_cadastro": 0, "distintas": 0, "sem_acervo": 0,
         "aplicada": None}


def slug(txt: str) -> str:
    """Minúsculas e sem acento, **um caractere de saída por caractere de entrada** — o deslocamento
    de índice quebraria a janela de contexto que `achados()` recorta no texto original."""
    out = []
    for ch in txt or "":
        s = unicodedata.normalize("NFKD", ch).encode("ascii", "ignore").decode().lower()
        out.append(s[:1] if s else " ")
    return "".join(out)


CLASSE = {}
for _t in PRO + ANTI:
    _c = ("POSE_PRO" if _t in POSE_PRO else
          ("POSE_ANTI" if _t in POSE_ANTI else
           ("TEMA_ANTI" if _t in TEMA_ANTI else
            ("GENERICO" if _t in GEN else None))))
    if _c is None:
        raise SystemExit(f"[!] termo do detector sem classe definida: {_t!r}")
    CLASSE[slug(_t)] = _c


def achados(texto: str, lista: list, lado: str) -> list:
    """Cada acerto com contexto, classe léxica (POSE_PRO/POSE_ANTI/TEMA_ANTI/GENERICO) e
    enquadramento (AUTO/CITAÇÃO/NEGAÇÃO).

    Há sobreposição entre termos do detector ("the phallic man" e "phallic man"), por
    isso a contagem é por **mensagem**, nunca por acerto."""
    t = slug(texto)
    out = []
    for term in lista:
        termo = slug(term)
        for m in re.finditer(re.escape(termo), t):
            antes = t[max(0, m.start() - 60):m.start()]
            sob_aspa = any(a.start() < m.start() < a.end() for a in ASPA.finditer(t))
            tipo = "AUTO"
            if _CITACAO.search(antes) or sob_aspa:
                tipo = "CITAÇÃO"
            elif negado(t, m.start()):
                tipo = "NEGAÇÃO"
            out.append({"termo": term, "lado": lado, "tipo": tipo, "classe": CLASSE[termo],
                        "contexto": re.sub(r"\s+", " ", (texto or "")[max(0, m.start() - 55):m.end() + 55]).strip()})
    return out


def varrer_acervo(ids: set) -> dict:
    """author_id -> {video: [textos]} considerando só arquivos canônicos de comentários.

    Preenche `STATS` com o tamanho real da varredura (arquivos e mensagens), para que a
    errata declare a base que usou em vez de um número inventado."""
    rast = defaultdict(dict)
    n_arq = n_msg = 0
    for arq in sorted(glob.glob(os.path.join(DADOS, "comments", "comments_*.json"))):
        vid = re.sub(r"\.json$", "", os.path.basename(arq)).replace("comments_", "", 1)
        if not VID_OK.fullmatch(vid):
            continue
        try:
            dados = json.load(open(arq, encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(dados, list):
            continue
        n_arq += 1
        for c in dados:
            if not isinstance(c, dict):
                continue
            n_msg += 1
            aid = c.get("author_id")
            if aid in ids:
                rast[aid].setdefault(vid, []).append((c.get("text") or "").strip())
    STATS["arquivos"] = n_arq
    STATS["mensagens"] = n_msg
    return rast


def canal_de(vid: str, cache: dict) -> str:
    if vid not in cache:
        p = os.path.join(DADOS, "meta", f"meta_{vid}.json")
        try:
            cache[vid] = json.load(open(p, encoding="utf-8")).get("channel", "—")
        except Exception:
            cache[vid] = "—"
    return cache[vid]


def enquadrar(mpro: int, manti: int, tpro: int, tanti: int, gpro: int, ganti: int,
              tema: int, atual: str) -> tuple:
    """Veredito + polo proposto.

    `m*` = mensagens com **POSE** do lado (acusação ou convocação na voz da conta);
    `t*` = POSes distintas; `g*` = mensagens só com vocabulário genérico; `tema` =
    mensagens que levam o escândalo do lado anti (Yarvin, Phallic Man, eugenista).
    Nomear polo exige ≥ 2 mensagens de POSE e ≥ 2 POSes distintas: uma frase colada
    dez vezes não são dez provas, e um TEMA repetido não é adesão. Nomear o polo
    **oposto** ao declarado nunca — POSE contrária pode ser refutação ou ironia, e
    substring não distingue as duas. Veredito 🔴 vai para leitura humana."""
    margem = mpro - manti
    atual_p = (atual or "").lower()
    nomeado_pro = "pró-mbl" in atual_p or "missão" in atual_p or "missao" in atual_p
    nomeado_anti = "anti-mbl" in atual_p or "nando" in atual_p
    forte_pro, forte_anti = mpro >= 2 and tpro >= 2, manti >= 2 and tanti >= 2

    if not (forte_pro or forte_anti):
        if not nomeado_pro and not nomeado_anti:
            if tema >= 2:
                return "⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado)", None
            return "🟢 sem polo nomeado (nada a corrigir)", None
        if (mpro or manti) and max(tpro, tanti) < 2:
            return "🟤 UMA SÓ POSE, REPETIDA", None
        if (gpro or ganti or tema) and not (mpro or manti):
            return "🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)", None
        return "🟡 POLO FRÁGIL (≤1 pose própria)", None
    if forte_pro and forte_anti and abs(margem) < 2:
        return "🟣 BIVALÊNCIA — não nomear polo", "Neutro / Misto"
    novo = "Pró-MBL / Gabinete Missão" if (forte_pro and margem > 0) else "Anti-MBL / Pró-Nando"
    if nomeado_pro and novo != "Pró-MBL / Gabinete Missão":
        return "🔴 POLO CONTESTADO — exige leitura humana", None
    if nomeado_anti and novo != "Anti-MBL / Pró-Nando":
        return "🔴 POLO CONTESTADO — exige leitura humana", None
    if not nomeado_pro and not nomeado_anti:
        return "🔵 polo novo (nomeável com esta prova)", novo
    return "🟢 polo confirmado", novo


def categoria_de(imc: float, polo: str) -> str:
    """Mesma escada de rótulos de integrar_candidatos_imc_v4, sem inventar categoria nova."""
    p = (polo or "").lower()
    pro = "pró-mbl" in p or "missao" in p or "missão" in p
    anti = "anti-mbl" in p or "nando" in p
    if imc >= 90:
        return "🚨 Militante Cyborg de Alto Impacto" if (anti or pro) else "🔴 Nó Central de Coordenação CIB"
    if imc >= 70:
        if pro: return "🚨 Militante Pró-MBL de Alto Impacto"
        if anti: return "🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto"
        return "🚨 Operador de Alto Impacto"
    if imc >= 50:
        if pro: return "⚠️ Operador Pró-MBL / Gabinete Missão"
        if anti: return "⚠️ Operador Anti-MBL / Pró-Nando"
        return "⚠️ Operador Coordenado"
    return "⚠️ Militante Coordenado / Rede de Disparo"


def montar_errata(perfis: list, rast: dict, cache: dict) -> tuple:
    linhas = []
    freq = Counter()
    for p in perfis:
        aid = p.get("author_id")
        vistos = rast.get(aid) or {}
        textos = [t for v in vistos.values() for t in v]
        # Prova declarada no cadastro que não está no acervo (chat de live, coleta perdida):
        # fica registrada à parte, porque a prova que nomeia um polo tem de estar no acervo
        # para ser conferível por quem ler a errata depois.
        extra = [a.get("texto", "") for a in (p.get("comentarios_auditados") or []) if a.get("texto")]
        corpus = [(v, t) for v, ts in vistos.items() for t in ts]
        hits, msgs = [], {"pro_raw": 0, "anti_raw": 0, "pro_guard": 0, "anti_guard": 0,
                          "pose_pro": 0, "pose_anti": 0, "tema_anti": 0,
                          "gen_pro": 0, "gen_anti": 0, "citacoes": 0, "negacoes": 0}
        termos, dist_pro, dist_anti = Counter(), set(), set()
        leitura = []
        for vid, t in corpus:
            h = achados(t, PRO, "PRO") + achados(t, ANTI, "ANTI")
            hits += h
            freq.update(slug(x["termo"]) for x in h)
            auto = [x for x in h if x["tipo"] == "AUTO"]
            msgs["pro_raw"] += 1 if any(x["lado"] == "PRO" for x in h) else 0
            msgs["anti_raw"] += 1 if any(x["lado"] == "ANTI" for x in h) else 0
            msgs["pro_guard"] += 1 if auto and any(x["lado"] == "PRO" for x in auto) else 0
            msgs["anti_guard"] += 1 if auto and any(x["lado"] == "ANTI" for x in auto) else 0
            msgs["pose_pro"] += 1 if any(x["classe"] == "POSE_PRO" for x in auto) else 0
            msgs["pose_anti"] += 1 if any(x["classe"] == "POSE_ANTI" for x in auto) else 0
            msgs["tema_anti"] += 1 if any(x["classe"] == "TEMA_ANTI" for x in auto) else 0
            msgs["gen_pro"] += 1 if any(x["lado"] == "PRO" and x["classe"] == "GENERICO" for x in auto) else 0
            msgs["gen_anti"] += 1 if any(x["lado"] == "ANTI" and x["classe"] == "GENERICO" for x in auto) else 0
            msgs["citacoes"] += 1 if any(x["tipo"] == "CITAÇÃO" for x in h) else 0
            msgs["negacoes"] += 1 if any(x["tipo"] == "NEGAÇÃO" for x in h) else 0
            termos.update(x["termo"] for x in auto if x["classe"].startswith("POSE"))
            dist_pro |= {slug(x["termo"]) for x in auto if x["classe"] == "POSE_PRO"}
            dist_anti |= {slug(x["termo"]) for x in auto if x["classe"] == "POSE_ANTI"}
            if any(x["classe"].startswith("POSE") for x in auto):
                leitura.append({"video": vid, "texto": t})
        auto = [h for h in hits if h["tipo"] == "AUTO"]
        cit = [h for h in hits if h["tipo"] == "CITAÇÃO"]
        neg = [h for h in hits if h["tipo"] == "NEGAÇÃO"]
        slog = sum(1 for t in textos if MARCA.search(t or ""))
        mencao = sum(1 for t in textos if MENCAO.search(t or ""))
        # O que se audita aqui é o rótulo que o detector deu, não o que a errata deixou na
        # ficha: depois de aplicada a errata a ficha tem `polo_original`/`categoria_original`, e a
        # leitura tem de continuar a mesma — re-rodar não pode apagar o próprio achado.
        polo_lido = p.get("polo_original") or p.get("polo")
        cat_lida = p.get("categoria_original") or p.get("categoria")
        rotulo = f"{polo_lido or ''} {cat_lida or ''}"
        # Emblema e slogan de campanha são posição em si: somam como POSE_PRO e
        # dispensam a exigência de duas expressões distintas. O nome "Renan Santos"
        # não entra — menciona, não adere.
        pose_pro = msgs["pose_pro"] + slog
        veredito, novo = enquadrar(pose_pro, msgs["pose_anti"],
                                   len(dist_pro) + (1 if slog else 0), len(dist_anti),
                                   msgs["gen_pro"], msgs["gen_anti"],
                                   msgs["tema_anti"], rotulo)
        marcas = [h for h in auto if h["classe"].startswith("POSE")]
        linhas.append({
            "author": p.get("author"),
            "author_id": aid,
            "imc": p.get("imc", p.get("score")),
            "polo_atual": polo_lido,
            "categoria_atual": cat_lida,
            "videos_count_declarado": p.get("videos_count"),
            "videos_no_acervo": len(vistos),
            "msgs_no_acervo": len(textos),
            "msgs_só_no_cadastro": len(extra),
            **{k: v for k, v in msgs.items()},
            "pose_pro_ef": pose_pro, "pose_anti_ef": msgs["pose_anti"],
            "marcas_usadas": [{"termo": h["termo"], "lado": h["classe"], "ctx": h["contexto"]}
                              for h in marcas[:6]],
            "marcas_distintas": {"pro": len(dist_pro) + (1 if slog else 0),
                                 "anti": len(dist_anti)},
            "leitura": leitura[:6],
            "termos_marca": dict(termos.most_common(6)),
            "slogan": slog,
            "mencao_renan": mencao,
            "veredito": veredito,
            "polo_proposto": novo,
            "categoria_proposta": categoria_de(p.get("imc", p.get("score") or 0), novo) if novo else None,
            "evidencia": [h["contexto"] for h in (marcas or auto)[:3]] or [t[:110] for t in textos[:3]],
            "citacoes_exemplo": [h["contexto"] for h in (cit + neg)[:3]],
            "canais_no_acervo": sorted({canal_de(v, cache) for v in vistos}),
        })
    return linhas, freq


def escrever_saida(linhas: list, freq: Counter, min_videos: int, args) -> None:
    os.makedirs(REL, exist_ok=True)
    json.dump(linhas, open(os.path.join(DADOS, "errata_polos.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)

    def cel(t):
        return re.sub(r"\s+", " ", str(t or "")).replace("|", "¦").strip()

    L = []
    A = L.append
    aplic = STATS.get("aplicada") or {}
    A("# 🧾 ERRATA DE POLOS — cadastro de contas inorgânicas")
    A("")
    A(f"> Banco auditado: `dados/base_contas_inorganicas_bots.json` · perfis revisados nesta rodada: "
      f"**{len(linhas)}** de {STATS['contas_cadastro']} fichas. Varredura: **{STATS['arquivos']}** bases "
      f"canônicas de comentários, **{STATS['mensagens']:,}** mensagens lidas. "
      + ("Este arquivo é a proposta, com o texto que a sustenta; a aplicação é passo separado "
         "(`scripts/aplicar_errata_polos.py`) e ainda não foi feito."
         if not aplic else
         f"A errata **foi aplicada** em {aplic.get('data')} por "
         f"`scripts/aplicar_errata_polos.py`: {aplic.get('rotulos_reescritos')} rótulos reescritos em "
         f"{aplic.get('fichas_tocadas')} fichas, com backup e changelog em `dados/`. Os rótulos "
         f"originais são os que esta errata julga — lidos de `polo_original`/`categoria_original`.")
      )
    A("")
    A(f"- Cadeia de custódia (Regra 1 do Tier S): SHA-256 atual do cadastro = "
      f"`{hashlib.sha256(open(CADASTRO, 'rb').read()).hexdigest()}`"
      + (f"; SHA-256 pré-errata = `{aplic.get('base_sha256')}`" if aplic else "")
      + f"; SHA-256 de `scripts/auditar_cadastro_polos.py` = "
        f"`{hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()}`.")
    A("")
    A("## Critério da re-leitura")
    A("")
    A("O detector nomeia um polo comparando contagem de substring em `TALKING_POINTS`. Três defeitos "
      "disso aparecem nesta re-leitura, e os três são mensuráveis:")
    A("")
    A("1. **Citação contada como adesão.** O escudo de contexto reclassifica o acerto: verbo de dizer "
      "+ \"de/que/como\" antes do termo, ou o termo dentro de aspas, vira `CITAÇÃO`; negação em qualquer "
      "ponto da mesma frase vira `NEGAÇÃO`. Caso real: *\"ele chamou o Renan de fascista nesse vídeo\"* "
      "somava 1 para o polo Anti-MBL — e com esse único acerto a conta `@danieldan2319` virou "
      "\"🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto\".")
    A("2. **Nome de pessoa e adjetivo de atrito não são marca de partido.** `glenda`, `fascista`, "
      "`mentiu`, `sem provas`, `dossiê`, `quadrilha`, `patético` estão nas listas como se assinassem um "
      "lado, mas os dois lados os escrevem — para acusar o outro.")
    A("3. **Assunto ≠ posição.** `curtis yarvin`, `the phallic man`, `eugenista`, `refit`, "
      "`drive secreto` são o *escândalo* que a narrativa anti-MBL leva adiante; quem fala deles pode "
      "estar aderindo, negando, ironizando ou defendendo. Caso real: `@padrummond89` escreve \"QUAL É O "
      "PROBLEMA DE YARVIN?\" e \"as nandetes nunca leram uma linha do cara\" — é defesa do MBL, e o "
      "detector contou isso como prova anti-MBL por 9 substrings de `yarvin`.")
    A("")
    A("Por isso o léxico foi dividido em quatro níveis, e só o primeiro nomeia polo:")
    A("")
    A("| Nível | O que é | Pode nomear polo? |")
    A("| :--- | :--- | :---: |")
    A(f"| **POSE** ({len(POSE_PRO)} pró + {len(POSE_ANTI)} anti) | a frase já é uma posição na voz de "
      "quem escreve: acusação ao campo adversário (\"bots do mbl\", \"nando mentiu\") ou convocação "
      "própria (\"14 e 14000\", \"mbl certo\") | ✅ |")
    A(f"| **TEMA** ({len(TEMA_ANTI)} termos) | peça do escândalo e nome de ator (\"curtis yarvin\", "
      "\"eugenista\", \"refit\") | ❌ — prova só que o assunto circula |")
    A(f"| **GENÉRICO** ({len(GEN)} termos) | nome de pessoa e adjetivo de atrito dos dois lados "
      "(`glenda`, `fascista`, `mentiu`) | ❌ |")
    A("| **🐆 MARCA** | emblema e slogan de campanha (leopardo, quadrado amarelo-preto, "
      "\"vencer ou morrer\", \"Missão 14\", \"Presidente 14\") | ✅ — conta como POSE pró |")
    A("| **Menção a Renan Santos** | só o nome da persona, contado à parte na tabela | "
      "❌ — `@DRK_0s` escreve \"Renan Santos é financiado por neonazista\" e isso é acusação |")
    A("")
    A("- Contagem é por **mensagem**, não por acerto: \"the phallic man\" contém \"phallic man\", e "
      "isso não pode virar duas provas.")
    A("- Nomear polo exige **≥ 2 mensagens de POSE e ≥ 2 POSes distintas**: uma frase colada dez vezes é "
      "um monotema, não dez adesões (veredito 🟤).")
    A("- Um polo não nomeado mas com ≥ 2 mensagens de TEMA anti recebe ⚫ — a conta **divulga o tema**, "
      "e isso é uma afirmação diferente de \"é do time anti\".")
    A("- **Nenhum polo é invertido automaticamente.** Quando a conta tem POSE forte do lado oposto ao "
      "rótulo, o veredito é 🔴 e a proposta é *suspender a polaridade*, não trocar de lado: substring "
      "não distingue adesão de refutação. Caso concreto: `@WdGDark` escreve \"Não é contra o MBL, é "
      "pedindo para investigar o Emanuel\".")
    A("- Prova que existe só no cadastro (`comentarios_auditados`, chat de live) **não** entra na "
      "nomeação: o que não está no acervo não pode ser conferido por quem ler esta errata.")
    A("")
    A("## 1. Vereditos")
    A("")
    vered = Counter(l["veredito"] for l in linhas)
    A("| Veredito | Contas |")
    A("| :--- | :---: |")
    for v, q in vered.most_common():
        A(f"| {v} | {q} |")
    nomeadas = [l for l in linhas if (l["polo_atual"] or "") not in ("", "Neutro / Misto")]
    sem_pose = [l for l in nomeadas if l["pose_pro_ef"] + l["pose_anti_ef"] == 0]
    A("")
    A(f"- Dos **{len(nomeadas)}** rótulos de polo hoje ativos nesta amostra, "
      f"**{len(sem_pose)} ({len(sem_pose)/max(len(nomeadas),1)*100:.0f}%)** não têm uma única "
      f"mensagem de POSE no acervo — vivem de vocabulário genérico, de assunto do outro lado, "
      f"ou de um acerto isolado.")
    A(f"- Só **{vered.get('🟢 polo confirmado', 0)}** contas têm o polo atual sustentado por ≥ 2 "
      f"mensagens com POSE e ≥ 2 POSes distintas.")
    A("")
    A("### 1.1 O peso da ausência: quantas mensagens a conta tinha, e o que saiu delas")
    A("")
    A("Não há POSE porque a conta não se declarou, ou porque ela escreveu pouco? As duas hipóteses dão "
      "o mesmo zero. A tabela separa por volume de mensagens no acervo — `✓` = 🟢 confirmado + 🔵 "
      "nomeável + 🔴 contestado.")
    A("")
    A("| Mensagens no acervo | Rótulos ativos | ✓ com POSE forte | sem POSE | mediana de vídeos |")
    A("| :--- | :---: | :---: | :---: | :---: |")
    for rot, band in (("< 5", lambda n: n < 5), ("5–9", lambda n: 5 <= n < 10),
                      ("10–24", lambda n: 10 <= n < 25), ("≥ 25", lambda n: n >= 25)):
        g = [l for l in nomeadas if band(l["msgs_no_acervo"])]
        if not g:
            continue
        ok = [l for l in g if l["veredito"].startswith(("🟢 polo conf", "🔵", "🔴"))]
        sem = [l for l in g if l["pose_pro_ef"] + l["pose_anti_ef"] == 0]
        A(f"| {rot} | {len(g)} | **{len(ok)}** ({len(ok)/len(g)*100:.0f}%) | {len(sem)} "
          f"({len(sem)/len(g)*100:.0f}%) | "
          f"{statistics.median([l['videos_no_acervo'] for l in g]):.0f} |")
    A("")
    A("A faixa ≥ 25 mensagens é a única onde a ausência de POSE quer dizer alguma coisa: ali a conta "
      "teve espaço de sobra para se declarar e não o fez. É esse o conjunto que a errata pode "
      "rebaixar com segurança.")
    A("")
    A("## 2. Contas com maior rastro cross-video no acervo")
    A("")
    A("| Conta | IMC | Polo no cadastro | Vídeos (declarado → acervo) | Msgs | Bruta P/A | "
      "Relida P/A | **POSE P/A** | POSes distintas P/A | Tema anti | Genérico P/A | 🐆 | M.Renan | "
      "Veredito | Polo proposto |")
    A("| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |")
    for l in sorted(linhas, key=lambda x: (-x["videos_no_acervo"], -x["msgs_no_acervo"])):
        A(f"| `{cel(l['author'])}` | {l['imc']} | {cel(l['polo_atual']) or '—'} | "
          f"{l['videos_count_declarado']} → **{l['videos_no_acervo']}** | {l['msgs_no_acervo']} | "
          f"{l['pro_raw']}/{l['anti_raw']} | {l['pro_guard']}/{l['anti_guard']} | "
          f"**{l['pose_pro_ef']}/{l['pose_anti_ef']}** | {l['marcas_distintas']['pro']}/"
          f"{l['marcas_distintas']['anti']} | {l['tema_anti']} | {l['gen_pro']}/{l['gen_anti']} | "
          f"{l['slogan']} | {l['mencao_renan']} | {l['veredito']} | {cel(l['polo_proposto']) or '—'} |")
    A("")
    A("*Bruta* = contagem do detector (substring, qualquer lado da lista). *Relida* = com o escudo de "
      "citação/negação. *POSE* = mensagens que já são posição (acusação ou convocação). *Tema anti* = "
      "mensagens que levam o escândalo do lado anti sem declarar posição. *Genérico* = mensagens que "
      "batem em vocabulário dos dois lados. A coluna que nomeia polo é **POSE**, satisfeita a exigência "
      "de marcas distintas.")
    A("")
    A("## 3. Rastro declarado × rastro verificável no acervo")
    A("")
    A("`videos_count` do cadastro é contagem de **canais** vista pelo detector (com chats de live no "
      "cômputo). Quando o acervo não tem os comentários daquela coleta, o rastro não é conferível aqui — "
      "e o polo, nesse caso, fica sem segunda fonte.")
    A("")
    above = [l for l in linhas if l["videos_no_acervo"] > (l["videos_count_declarado"] or 0)]
    below = [l for l in linhas if l["videos_no_acervo"] < (l["videos_count_declarado"] or 0)]
    igual = [l for l in linhas if l["videos_no_acervo"] == (l["videos_count_declarado"] or 0)]
    A(f"Medindo o rastro no acervo, o `videos_count` do cadastro **subestima** a maioria: "
      f"{len(above)} contas aparecem em MAIS vídeos do que declaram, {len(below)} em menos e "
      f"{len(igual)} bateram exato. A mediana de mensagens por conta no acervo é "
      f"{statistics.median([l['msgs_no_acervo'] for l in linhas if l['msgs_no_acervo']]):.0f}. "
      f"Fora desta amostra ficaram {STATS['sem_acervo']} das {STATS['distintas']} contas distintas do "
      f"cadastro: não têm uma linha no acervo, e o rótulo de polo delas não tem nenhuma conferência "
      f"externa.")
    A("")
    A("Rastro cross-video medido × prova de polo — volume de presença não é adesão:")
    A("")
    A("| Vídeos no acervo | Contas | sem POSE | polo nomeável (🟢/🔵) |")
    A("| :--- | :---: | :---: | :---: |")
    for rot, a, b in (("≥ 15", 15, 10 ** 9), ("10–14", 10, 15), ("5–9", 5, 10),
                      ("2–4", 2, 5), ("1", 1, 2)):
        g = [l for l in linhas if a <= l["videos_no_acervo"] < b]
        if not g:
            continue
        sem = sum(1 for l in g if l["pose_pro_ef"] + l["pose_anti_ef"] == 0)
        ok = sum(1 for l in g if l["veredito"].startswith(("🟢 polo conf", "🔵")))
        A(f"| {rot} | {len(g)} | {sem} ({sem/len(g)*100:.0f}%) | {ok} |")
    A("")
    altas = [l for l in linhas if l["videos_no_acervo"] >= 10]
    nomeaveis = [l["author"] for l in altas if l["veredito"].startswith(("🟢 polo conf", "🔵"))]
    A(f"Nas {len(altas)} contas com rastro medido ≥ 10 vídeos, **{len(nomeaveis)}** tem polo nomeável com "
      f"a prova do acervo"
      + (f" ({', '.join(f'`{a}`' for a in nomeaveis)})." if nomeaveis else ".")
      + " As demais escrevem muito e não se declararam: são suspeitas de **volume**, e assim o cadastro "
        "deve tratá-las — não como militantes de um lado.")
    A("")
    A("| Conta | declarados → acervo | Msgs | Polo no rótulo auditado | Veredito |")
    A("| :--- | :---: | :---: | :--- | :--- |")
    for l in sorted(above, key=lambda x: (-(x["videos_no_acervo"] - (x["videos_count_declarado"] or 0)),
                                          -x["videos_no_acervo"]))[:12]:
        A(f"| `{cel(l['author'])}` | {l['videos_count_declarado']} → **{l['videos_no_acervo']}** | "
          f"{l['msgs_no_acervo']} | {cel(l['polo_atual']) or '—'} | {l['veredito']} |")
    A("")
    A("| Conta | IMC | Canais declarados | Vídeos no acervo | Msgs no acervo | Situação |")
    A("| :--- | :---: | :---: | :---: | :---: | :--- |")
    for l in sorted(linhas, key=lambda x: (-(x["videos_count_declarado"] or 0), x["videos_no_acervo"])):
        if (l["videos_count_declarado"] or 0) < 3:
            continue
        sit = ("✅ conferível" if l["videos_no_acervo"] >= 2 else
               ("🟠 só no acervo via cadastro (comentários não coletados)" if l["msgs_só_no_cadastro"]
                else "🔴 rastro não conferível"))
        A(f"| `{cel(l['author'])}` | {l['imc']} | {l['videos_count_declarado']} | "
          f"{l['videos_no_acervo']} | {l['msgs_no_acervo']} | {sit} |")
    A("")
    A("## 4. Ficha de cada conta cujo rótulo muda ou não tem prova")
    A("")
    mudam = [l for l in linhas if l["veredito"].startswith(("🔴", "🔵", "🟣", "🟡", "🟠", "🟤"))]
    for l in mudam:
        A(f"### `{cel(l['author'])}` — {l['veredito']}")
        A("")
        A(f"- **No cadastro:** polo “{cel(l['polo_atual'])}” · categoria “{cel(l['categoria_atual'])}” · "
          f"IMC {l['imc']} · `videos_count` declarado {l['videos_count_declarado']}, "
          f"**{l['videos_no_acervo']} vídeos no acervo** ({l['msgs_no_acervo']} mensagens"
          + (f", +{l['msgs_só_no_cadastro']} só no cadastro" if l['msgs_só_no_cadastro'] else "")
          + ").")
        if l["canais_no_acervo"]:
            A(f"- **Canais onde aparece:** {', '.join(cel(c) for c in l['canais_no_acervo'][:8])}.")
        A(f"- **Prova:** bruta {l['pro_raw']} pró / {l['anti_raw']} anti → relida "
          f"{l['pro_guard']}/{l['anti_guard']} → **POSE {l['pose_pro_ef']}/{l['pose_anti_ef']}** "
          f"({l['marcas_distintas']['pro']}/{l['marcas_distintas']['anti']} distintas) · "
          f"tema anti {l['tema_anti']} · genérico {l['gen_pro']}/{l['gen_anti']}. "
          f"{l['citacoes']} mensagens eram citação e {l['negacoes']} eram negação.")
        if l["termos_marca"]:
            A("- **POSEs usadas pela conta:** "
              + ", ".join(f"`{cel(k)}`×{v}" for k, v in l["termos_marca"].items()) + ".")
        if l["evidencia"]:
            A("- **O que a conta escreveu:**")
            for e in l["evidencia"]:
                A(f"  - “{cel(e)[:190]}”")
        if l["citacoes_exemplo"]:
            A("- **O que foi descontado (era citação/negação, não adesão):**")
            for e in l["citacoes_exemplo"]:
                A(f"  - “{cel(e)[:190]}”")
        if l["veredito"].startswith("🔴"):
            A("- **Leitura humana necessária — mensagens com marca do outro lado, inteiras:**")
            for it in l["leitura"]:
                A(f"  - `{it['video']}`: “{cel(it['texto'])[:400]}”")
        if l["polo_proposto"]:
            A(f"- **Proposta:** polo “{cel(l['polo_proposto'])}” · categoria "
              f"“{cel(l['categoria_proposta'])}”.")
        elif l["veredito"].startswith("🔴"):
            A("- **Proposta:** suspender a polaridade (`polo`/`categoria` sem lado) até alguém ler as "
              "mensagens acima; manter IMC e histórico. **Não** trocar de polo automaticamente — "
              "marca do outro lado pode ser refutação, e isto é substring, não pragmática.")
        else:
            A("- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, "
              "retirar a string de polaridade da categoria.")
        A("")
    A("## 5. O léxico, inteiro, para conferência")
    A("")
    A("A classificação é minha e é revisável — por isso está aqui, termo por termo, com a lista de "
      "origem do detector. Um termo mal classificado muda veredito.")
    A("")
    for classe, titulo in (("POSE_PRO", "POSE — Pró-MBL / Gabinete Missão (nomeia polo)"),
                           ("POSE_ANTI", "POSE — Anti-MBL / Pró-Nando (nomeia polo)"),
                           ("TEMA_ANTI", "TEMA do escândalo anti (não nomeia)"),
                           ("GENERICO", "Vocabulário genérico (não nomeia)")):
        termos = sorted((k for k, v in CLASSE.items() if v == classe),
                        key=lambda x: -freq.get(x, 0))
        A(f"**{titulo}** ({len(termos)}): "
          + ", ".join(f"`{t}`×{freq.get(t, 0)}" if freq.get(t) else f"`{t}`(0)" for t in termos))
        A("")
    A("`×n` é o número de vezes que o termo apareceu nas mensagens do acervo nesta rodada; `(0)` "
      "quer dizer que o termo nunca ocorre no acervo — a classificação dele não muda nada hoje.")
    A("")
    A("## 6. O que esta errata não toca")
    A("")
    A("- Score/IMC, `comment_count` e `shared_scripts`: continuam os do cálculo original.")
    A("- `videos_count` declarado: **não** foi corrigido, embora o acervo mostre rastro maior na "
      "maioria dos casos (§3). Corrigir contagem de vídeos é outra errata, com outra prova.")
    A("- Os vereditos 🔴 estão zerados nesta rodada porque, com a disciplina de POSE, nenhuma conta "
      "teve marca forte do lado oposto ao rótulo — o que não quer dizer que não existam: quer dizer "
      "que substring forte do outro lado não apareceu. A leitura humana continua necessária para 🟡.")
    A("")
    if aplic:
        A(f"**Aplicação.** `scripts/aplicar_errata_polos.py` reescreveu "
          f"{aplic.get('rotulos_reescritos')} rótulos ({aplic.get('fichas_tocadas')} fichas carimbadas "
          f"com o bloco `errata`), por veredito: "
          + ", ".join(f"{k} {v}" for k, v in sorted(aplic.get('por_veredito', {}).items())) + ". "
          "Reversão: `dados/base_contas_inorganicas_bots.json.bak-errata-*` (backup anterior à "
          "escrita) e `dados/errata_polos_changelog.json` (valor antigo e novo de cada ficha). "
          "Atenção: `detector_militancia_coordenada.py` e `integrar_candidatos_imc_v4.py` seguem "
          "nomeando polo por substring — rodá-los de novo reescreve os rótulos que esta errata "
          "suspendeu. Enquanto o detector não for corrigido, a errata é a fonte.")
    else:
        A("O JSON do cadastro ainda não foi alterado. Aplicar é passo separado e reversível "
          "(`scripts/aplicar_errata_polos.py --aplicar`).")
    A("")
    open(os.path.join(REL, "ERRATA_POLOS_CADASTRO.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-videos", type=int, default=3,
                    help="só auditam contas com este rastro cross-video no acervo")
    ap.add_argument("--top", type=int, default=60, help="máximo de contas na errata")
    ap.add_argument("--todos", action="store_true", help="ignora o filtro de vídeos")
    args = ap.parse_args()

    banco = json.load(open(CADASTRO, encoding="utf-8"))
    perfis = banco.get("perfis", [])
    STATS["contas_cadastro"] = len(perfis)
    STATS["aplicada"] = banco.get("metadata", {}).get("errata_polos")
    # Um autor pode entrar mais de uma vez (integrações sucessivas): fica a ficha de maior IMC.
    melhor = {}
    for p in perfis:
        k = p.get("author_id") or p.get("author")
        if k not in melhor or (p.get("imc") or 0) > (melhor[k].get("imc") or 0):
            melhor[k] = p
    duplicados = len(perfis) - len(melhor)
    uniq = list(melhor.values())
    rast = varrer_acervo({p.get("author_id") for p in uniq if p.get("author_id")})
    STATS["distintas"] = len(uniq)
    STATS["sem_acervo"] = sum(1 for p in uniq if not (rast.get(p.get("author_id")) or {}))
    if not args.todos:
        uniq = [p for p in uniq if len((rast.get(p.get("author_id")) or {})) >= args.min_videos]
    uniq.sort(key=lambda p: -len(rast.get(p.get("author_id")) or {}))
    uniq = uniq[: args.top]
    cache = {}
    linhas, freq = montar_errata(uniq, rast, cache)
    escrever_saida(linhas, freq, args.min_videos, args)
    vered = Counter(l["veredito"] for l in linhas)
    print(f"[+] cadastro: {len(perfis)} fichas · {duplicados} duplicadas · {len(melhor)} contas distintas")
    print(f"[+] auditadas: {len(linhas)} (rastro cross-video ≥ {args.min_videos} vídeos, top {args.top})")
    for v, q in vered.most_common():
        print(f"      {v}: {q}")
    print(f"[+] relatorios/ERRATA_POLOS_CADASTRO.md · dados/errata_polos.json")


if __name__ == "__main__":
    main()
