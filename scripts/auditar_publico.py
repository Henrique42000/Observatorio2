#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
  AUDITOR DE PÚBLICO — OBSERVATÓRIO 2026
  scripts/auditar_publico.py
================================================================================
Camada complementar ao Motor Forense V2. Enquanto o V2 responde "há
coordenação?", este auditor responde "o que o público disse, sobre quem, com
que sentimento e em que minuto do vídeo?" — as perguntas que o Volume 03 do
dossiê tríptico precisa publicar.

MÉTRICAS GERADAS (JSON em dados/auditoria_publico_<ID>.json):
  • Distribuição de curtidas (soma, média, mediana, Gini, concentração top-5/10)
  • Taxa de resposta e profundidade de thread (replies por comentário-raiz)
  • Coocorrência de atores (quem responde quem) e alerta de brigading temporal
  • Sentimento por léxico PT-BR (escárnio, indignação, elogio, técnico, neutro)
  • Extração de atores nomeados (NER por dicionário do Observatório)
  • Timestamps citados no texto → mapa de segunda tela vs. duração do vídeo
  • Reação afetiva de baixa entropia (emoji puro) — separada de "bot"
  • Catálogo de comentários: top por curtida, por entropia, por faixa, críticos

USO:
  python scripts/auditar_publico.py <VIDEO_ID>
  python scripts/auditar_publico.py <VIDEO_ID> --json
  python scripts/auditar_publico.py --todos
================================================================================
"""

import sys
import os
import re
import json
import math
import argparse
import statistics
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMENTS_DIR = os.path.join(BASE, "dados", "comments")
DADOS_DIR = os.path.join(BASE, "dados")
META_DIR = os.path.join(BASE, "dados", "meta")
BRT = timezone(timedelta(hours=-3))

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


# ══════════════════════════════════════════════════════════════════════════════
# LÉXICOS — dicionários curados, PT-BR, sem dependência externa
# ══════════════════════════════════════════════════════════════════════════════

LEXICO = {
    "escarnio": [
        "familicia", "burro", "burra", "idiota", "imbecil", "patetico", "patéticos",
        "vergonha", "piada", "ridiculo", "ridículo", "palhaço", "palhacada",
        "mimimi", "chorar", "chorando", "derretendo", "fugiu", "fugitivo",
        "covarde", "paspalho", "verme", "lixo", "nojento", "humilhação",
        "humilhado", "acabou", "fracasso", "fracassado", "murchando", "deleite",
        "rir", "risada", "kkk", "hahaha", "kakaka", "hahahaha",
    ],
    "indignacao": [
        "revoltante", "absurdo", "inaceitavel", "inaceitável", "crime", "criminoso",
        "impunidade", "corrupto", "corrupção", "ladrao", "ladrão", "mentira",
        "mentiroso", "fraude", "golpe", "golpista", "ditadura", "censura",
        "perseguição", "perseguicao", "injustiça", "injustica",
    ],
    "elogio": [
        "parabens", "parabéns", "excelente", "otimo", "ótimo", "maravilhoso",
        "perfeito", "sensacional", "jornalismo de verdade", "admiro",
        "obrigado", "obrigada", "amo", "melhor canal", "respeito",
    ],
    "tecnico": [
        "urna", "urnas", "hardware", "software", "lacre", "lacres", "mesario",
        "mesário", "tse", "stf", "artigo", "art.", "constituicao", "constituição",
        "imunidade", "inquérito", "inquerito", "pf", "decisão", "decisao",
        "processo", "lei", "código", "codigo", "boletim", "seção", "secao",
        "entropia", "dados", "pesquisa", "estatística", "estatistica", "fonte",
        "green card", "visto", "deportação", "deportacao",
    ],
}

# Dicionário de atores monitorados (NER determinístico, sem modelo externo)
ATORES = {
    "Flávio Bolsonaro": [r"\bfl[áa]vio\b", r"\bflavinho\b"],
    "Jair Bolsonaro": [r"\bbolsonaro\b(?!\s*(filho|jr))", r"\bjair\b", r"\bmito\b"],
    "Eduardo Bolsonaro": [r"\beduardo\b"],
    "Michelle Bolsonaro": [r"\bmichelle\b", r"\rmicheque\b"],
    "Carlos Bolsonaro": [r"\bcarlos bolsonaro\b", r"\b03\b"],
    "Renan Santos": [r"\brenan\b", r"\bmiss[ãa]o\b"],
    "Lula": [r"\blula\b", r"\bpt\b", r"\bpetista"],
    "Donald Trump": [r"\btrump\b"],
    "New York Times": [r"\bnyt\b", r"\bnew york times\b"],
    "Globo": [r"\bglobo\b", r"\bglobonews\b", r"\bjornal nacional\b"],
    "Kássio Nunes Marques": [r"\bk[áa]ssio\b", r"\bkasio\b"],
    "André Mendonça": [r"\bmendon[çc]a\b"],
    "Alexandre de Moraes": [r"\bmoraes\b"],
    "Paulo Figueiredo": [r"\bpaulo figueiredo\b", r"\bfigueiredo\b"],
    "Valdemar Costa Neto": [r"\bvaldemar\b"],
    "Marco Rubio": [r"\brubio\b"],
    "Tarcísio de Freitas": [r"\btarc[íi]sio\b"],
    "MBL": [r"\bmbl\b", r"\bmiss[ãa]o\b"],
    "TSE": [r"\btse\b"],
    "STF": [r"\bstf\b", r"\bsupremo\b"],
    "Danilo Talarico": [r"\btalarico\b"],
    "Joe Rogan": [r"\brogan\b"],
    "Cauê Moura": [r"\bcau[êe]\b", r"\bcauez[ãa]o\b"],
    "Load Comics": [r"\bloud\b", r"\bload\b"],
    "Urna eletrônica": [r"\burna\b"],
    "Dark Horse": [r"\bdark horse\b"],
    "Banco Master": [r"\bmaster\b", r"\bvorcaro\b"],
}

RE_TIMESTAMP = re.compile(r"(?<![\d:])(\d{1,2}):([0-5]\d)(?![\d:])")
RE_EMOJI = re.compile(
    "[" "\U0001F300-\U0001FAFF" "\U00002600-\U000027BF" "\U0001F1E6-\U0001F1FF"
    "\U00002190-\U000021FF" "\U00002B00-\U00002BFF" "\uFE0F" "\u200d" "]+"
)


# ══════════════════════════════════════════════════════════════════════════════
# UTILITÁRIOS
# ══════════════════════════════════════════════════════════════════════════════

def normalizar(texto: str) -> str:
    t = unicodedata.normalize("NFKD", texto or "")
    t = "".join(c for c in t if not unicodedata.combining(c))
    return t.lower()


def shannon_char(texto: str) -> float:
    t = re.sub(r"\s+", "", RE_EMOJI.sub("", texto or ""))
    if not t:
        return 0.0
    c = Counter(t)
    n = len(t)
    return -sum((v / n) * math.log2(v / n) for v in c.values())


def so_emoji(texto: str) -> bool:
    """True quando o comentário não tem conteúdo alfabético útil."""
    sem = RE_EMOJI.sub("", texto or "")
    letras = re.sub(r"[^0-9A-Za-zÀ-ÿ]", "", sem)
    return len(letras) < 3


def gini(valores: list) -> float:
    v = sorted(x for x in valores if x >= 0)
    n = len(v)
    if n == 0 or sum(v) == 0:
        return 0.0
    acumulado = sum((i + 1) * x for i, x in enumerate(v))
    return round((2 * acumulado) / (n * sum(v)) - (n + 1) / n, 4)


def fmt_int(n) -> str:
    return f"{int(n):,}".replace(",", ".")


def ts_para_seg(mm, ss):
    return int(mm) * 60 + int(ss)


def carregar(video_id: str):
    path = os.path.join(COMMENTS_DIR, f"comments_{video_id}.json")
    if not os.path.exists(path):
        return None, None
    with open(path, "r", encoding="utf-8") as f:
        dados = json.load(f)
    comentarios = dados if isinstance(dados, list) else dados.get("comentarios", [])
    meta = {}
    mp = os.path.join(META_DIR, f"meta_{video_id}.json")
    if os.path.exists(mp):
        with open(mp, "r", encoding="utf-8") as f:
            meta = json.load(f)
    return comentarios, meta


# ══════════════════════════════════════════════════════════════════════════════
# ANÁLISES
# ══════════════════════════════════════════════════════════════════════════════

def analisar_curtidas(comentarios):
    likes = [c.get("likes", 0) or 0 for c in comentarios]
    # Bases antigas foram coletadas sem o campo de curtidas (todas zeradas). Publicar
    # "Gini = 0, 100% sem curtida" seria afirmar concentracao nula sobre dado ausente.
    # O bloco declara a lacuna em vez de fabricar leitura.
    if likes and not any(likes):
        return {
            "coletado": False,
            "motivo": "campo 'likes' ausente ou zerado em toda a base (coleta antiga)",
            "total_likes": 0, "media": 0, "mediana": 0, "maximo": 0, "gini": None,
            "pct_zero_likes": 100.0, "concentracao_top5_pct": None,
            "concentracao_top10_pct": None, "concentracao_top10pct_pct": None,
        }
    total = sum(likes)
    ordenado = sorted(likes, reverse=True)
    n = len(likes) or 1
    top5 = sum(ordenado[:5])
    top10 = sum(ordenado[:10])
    top10pct = sum(ordenado[: max(1, n // 10)])
    return {
        "coletado": True,
        "total_likes": total,
        "media": round(statistics.mean(likes), 2) if likes else 0,
        "mediana": statistics.median(likes) if likes else 0,
        "maximo": max(likes) if likes else 0,
        "gini": gini(likes),
        "pct_zero_likes": round(100 * sum(1 for x in likes if x == 0) / n, 1),
        "concentracao_top5_pct": round(100 * top5 / total, 1) if total else 0,
        "concentracao_top10_pct": round(100 * top10 / total, 1) if total else 0,
        "concentracao_top10pct_pct": round(100 * top10pct / total, 1) if total else 0,
    }


def analisar_threads(comentarios):
    """Estrutura de conversação da base.

    ATENÇÃO: o aquisitor grava `is_reply: true` em TODOS os itens, porque ele
    baixa também as threads de resposta e achata tudo numa lista única. Ler esse
    campo como "resposta" produz um falso 100%. O que distingue de fato uma
    resposta é o `parent_id` apontar para o id de outro comentário da própria
    base; o resto é raiz (comentário de primeiro nível).
    """
    ids = {c.get("id") for c in comentarios if c.get("id")}
    raizes, respostas = [], []
    for c in comentarios:
        pid = c.get("parent_id")
        if pid and pid in ids and pid != c.get("id"):
            respostas.append(c)
        else:
            raizes.append(c)

    por_raiz = Counter(c.get("parent_id") for c in respostas)
    top_raizes = []
    mapa = {c.get("id"): c for c in comentarios}
    for pid, n in por_raiz.most_common(5):
        r = mapa.get(pid) or {}
        top_raizes.append({
            "raiz_id": pid,
            "autor_raiz": r.get("author"),
            "respostas": n,
            "texto_raiz": (r.get("text") or "")[:160],
        })
    autores_resposta = Counter(c.get("author") for c in respostas)
    autores_raiz = Counter(c.get("author") for c in raizes)
    return {
        "comentarios_raiz": len(raizes),
        "respostas": len(respostas),
        "taxa_resposta_pct": round(100 * len(respostas) / max(1, len(comentarios)), 1),
        "raizes_com_resposta": len(por_raiz),
        "max_respostas_em_uma_raiz": max(por_raiz.values()) if por_raiz else 0,
        "top_raizes": top_raizes,
        "top_respondedores": [
            {"autor": a, "respostas": n} for a, n in autores_resposta.most_common(8) if a
        ],
        "top_autores_raiz": [
            {"autor": a, "comentarios": n} for a, n in autores_raiz.most_common(8) if a
        ],
        "aviso": ("O campo is_reply da fonte é sempre true (threads achatadas); "
                  "a classificação acima usa parent_id."),
    }


RE_REVIRAVOLTA = re.compile(
    r"\b(mesmo assim|apesar de|ainda assim|no entanto|porém|porem|mas o povo|"
    r"e mesmo com|contudo)\b", re.IGNORECASE
)


def tem_reviravolta(texto: str) -> bool:
    """Detecta o padrão 'cita o discurso do adversário e o subverte no fim'.

    Caso real (R214, @SoviEhTI): o comentário abre com "AS ELEIÇÕES FORAM
    FRAUDADAS... O TRUMP TEM RAZÃO" e fecha com "E MESMO COM TODAS ESSAS
    FRAUDES... O LULA VENCEU!". Lido só pela primeira linha, seria classificado
    no polo oposto. O marcador de reviravolta na segunda metade do texto é o
    sinal que impede esse erro.
    """
    if not texto:
        return False
    metade = texto[len(texto) // 2:]
    return bool(RE_REVIRAVOLTA.search(metade))


def analisar_sentimento(comentarios):
    contagem = Counter()
    por_comentario = []
    for c in comentarios:
        t = normalizar(c.get("text", ""))
        achados = {k: sum(1 for w in v if w in t) for k, v in LEXICO.items()}
        dominante = max(achados, key=achados.get) if any(achados.values()) else "neutro"
        contagem[dominante] += 1
        por_comentario.append((dominante, c))
    total = len(comentarios) or 1
    return {
        "distribuicao": {k: v for k, v in contagem.most_common()},
        "percentual": {k: round(100 * v / total, 1) for k, v in contagem.most_common()},
        "por_comentario": por_comentario,
    }


def analisar_atores(comentarios):
    contagem = Counter()
    likes_por_ator = Counter()
    for c in comentarios:
        t = normalizar(c.get("text", ""))
        for ator, padroes in ATORES.items():
            if any(re.search(p, t) for p in padroes):
                contagem[ator] += 1
                likes_por_ator[ator] += c.get("likes", 0) or 0
    return [
        {"ator": a, "mencoes": n, "likes_acumulados": likes_por_ator[a]}
        for a, n in contagem.most_common()
    ]


def analisar_timestamps(comentarios, duracao_seg):
    citados = []
    for c in comentarios:
        texto = c.get("text", "") or ""
        for m in RE_TIMESTAMP.finditer(texto):
            seg = ts_para_seg(m.group(1), m.group(2))
            if duracao_seg and seg > duracao_seg:
                continue
            citados.append({
                "minuto": f"{m.group(1).zfill(2)}:{m.group(2)}",
                "segundos": seg,
                "autor": c.get("author"),
                "likes": c.get("likes", 0),
                "texto": texto[:220],
            })
    citados.sort(key=lambda x: x["segundos"])
    # mapa de 10 faixas do vídeo
    faixas = Counter()
    if duracao_seg:
        largura = duracao_seg / 10
        for c in citados:
            faixas[int(min(9, c["segundos"] // largura))] += 1
    return {
        "total_citacoes": len(citados),
        "comentarios_distintos": len({c["autor"] for c in citados}),
        "faixas_decimais": [faixas.get(i, 0) for i in range(10)],
        "citacoes": citados,
    }


def analisar_entropia(comentarios):
    linhas = []
    for c in comentarios:
        t = c.get("text", "") or ""
        linhas.append({
            "autor": c.get("author"),
            "likes": c.get("likes", 0),
            "h_char": round(shannon_char(t), 2),
            "chars": len(t),
            "emoji_puro": so_emoji(t),
            "reviravolta": tem_reviravolta(t),
            "texto": t,
        })
    linhas.sort(key=lambda x: x["h_char"])
    afetivos = [l for l in linhas if l["emoji_puro"]]
    return {
        "h_char_media": round(statistics.mean([l["h_char"] for l in linhas]), 3) if linhas else 0,
        "h_char_mediana": round(statistics.median([l["h_char"] for l in linhas]), 3) if linhas else 0,
        "abaixo_limiar_sintetico": sum(1 for l in linhas if l["h_char"] < 2.2),
        "reacao_afetiva_sem_conteudo": len(afetivos),
        "menor_entropia": linhas[:10],
        "maior_entropia": list(reversed(linhas[-10:])),
        "afetivos": afetivos,
    }


def detectar_brigading(comentarios):
    """Concentração temporal: muitas mensagens no mesmo minuto real de postagem."""
    por_minuto = Counter()
    for c in comentarios:
        ts = c.get("ts_min")
        if ts:
            por_minuto[ts // 60] += 1
    if not por_minuto:
        return {"aplicavel": False, "motivo": "sem timestamps utilizáveis"}
    valores = list(por_minuto.values())
    media = statistics.mean(valores)
    desvio = statistics.pstdev(valores) if len(valores) > 1 else 0
    picos = [
        {"minuto_epoch": k * 60, "mensagens": v, "zscore": round((v - media) / desvio, 2)}
        for k, v in por_minuto.items()
        if desvio and (v - media) / desvio > 3.0
    ]
    resolucao = statistics.median([c.get("resolucao_seg") or 0 for c in comentarios if c.get("ts_min")]) if por_minuto else 0
    return {
        "aplicavel": bool(resolucao and resolucao <= 60),
        "resolucao_mediana_seg": resolucao,
        "minutos_distintos": len(por_minuto),
        "media_por_minuto": round(media, 2),
        "picos_z_maior_3": picos,
        "motivo": "cadência válida" if resolucao and resolucao <= 60 else
                  f"resolução de {int(resolucao)}s impede leitura por minuto",
    }


def selecionar_catalogo(comentarios, sent, duracao_seg):
    """Monta os blocos de comentários que vão para o relatório."""
    base = [c for c in comentarios if (c.get("text") or "").strip()]

    top = sorted(base, key=lambda c: c.get("likes", 0), reverse=True)[:25]

    com_ts = []
    for c in base:
        if RE_TIMESTAMP.search(c.get("text", "") or ""):
            com_ts.append(c)
    com_ts.sort(key=lambda c: c.get("likes", 0), reverse=True)

    sem_likes = [c for c in base if (c.get("likes") or 0) == 0][:12]
    meio = sorted(base, key=lambda c: c.get("likes", 0))
    faixa_media = meio[len(meio) // 2 - 6: len(meio) // 2 + 6] if len(meio) > 12 else []

    # Crítica DIRIGIDA ao canal: exige o alvo (canal/apresentador) na mesma frase
    # do verbo crítico. Sem isso a lista captura comentários que criticam o alvo
    # político do vídeo (falso positivo registrado no R214).
    alvos = ["canal", "caue", "cauê", "cauez", "loud", "load", "buba", "bulacha",
             "vocês", "voces", "vcs", "programa", "podcast", "corte", "edit"]
    verbos = ["corta", "groselha", "pesquisa antes", "errou", "erro", "mentiu",
              "não sabe", "nao sabe", "péssimo", "pessimo", "decadência",
              "decadencia", "piorou", "enche", "interrompe"]
    criticos = []
    for c in base:
        t = normalizar(c.get("text", ""))
        if any(w in t for w in verbos) and any(a in t for a in alvos):
            criticos.append(c)
    criticos.sort(key=lambda c: c.get("likes", 0), reverse=True)

    return {
        "top_likes": top,
        "com_timestamp": com_ts[:25],
        "sem_likes": sem_likes,
        "faixa_media": faixa_media,
        "criticos_ao_canal": criticos[:12],
    }


# ══════════════════════════════════════════════════════════════════════════════
# ORQUESTRADOR
# ══════════════════════════════════════════════════════════════════════════════

def auditar(video_id: str, verboso: bool = True) -> dict:
    comentarios, meta = carregar(video_id)
    if comentarios is None:
        raise SystemExit(f"[ERRO] comments_{video_id}.json não encontrado em dados/comments/")

    duracao = meta.get("duration_seconds", 0) or 0
    sent = analisar_sentimento(comentarios)

    out = {
        "video_id": video_id,
        "gerado_em": datetime.now(BRT).strftime("%Y-%m-%d %H:%M:%S BRT"),
        "total_comentarios": len(comentarios),
        "autores_unicos": len({c.get("author") for c in comentarios}),
        "duracao_video_seg": duracao,
        "curtidas": analisar_curtidas(comentarios),
        "threads": analisar_threads(comentarios),
        "sentimento": {
            "distribuicao": sent["distribuicao"],
            "percentual": sent["percentual"],
        },
        "atores_citados": analisar_atores(comentarios),
        "timestamps": analisar_timestamps(comentarios, duracao),
        "entropia": {k: v for k, v in analisar_entropia(comentarios).items()
                     if k not in ("menor_entropia", "maior_entropia", "afetivos")},
        "brigading": detectar_brigading(comentarios),
        "reviravoltas_ironicas": [
            {"autor": c.get("author"), "likes": c.get("likes", 0),
             "texto": (c.get("text") or "")[:300]}
            for c in comentarios if tem_reviravolta(c.get("text") or "")
        ][:15],
        "catalogo": selecionar_catalogo(comentarios, sent, duracao),
        "entropia_extremos": {
            k: analisar_entropia(comentarios)[k]
            for k in ("menor_entropia", "maior_entropia")
        },
    }

    path = os.path.join(DADOS_DIR, f"auditoria_publico_{video_id}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    if verboso:
        cur = out["curtidas"]
        print(f"\n  🔎 AUDITORIA DE PÚBLICO — {video_id}")
        print(f"  {'─' * 62}")
        print(f"  Comentários: {fmt_int(out['total_comentarios'])} | Autores: {fmt_int(out['autores_unicos'])}")
        if cur.get("coletado") is False:
            print(f"  Likes: NAO COLETADOS — {cur['motivo']}")
        else:
            print(f"  Likes: {fmt_int(cur['total_likes'])} | média {cur['media']} | mediana {cur['mediana']} | Gini {cur['gini']}")
        if cur.get("coletado") is not False:
            print(f"  Concentração: top-5 = {cur['concentracao_top5_pct']}% | top-10 = {cur['concentracao_top10_pct']}%")
            print(f"  Sem like algum: {cur['pct_zero_likes']}%")
        th = out["threads"]
        print(f"  Threads: {th['comentarios_raiz']} raízes | {th['respostas']} respostas "
              f"| maior thread {th['max_respostas_em_uma_raiz']}")
        print(f"  Sentimento: " + " | ".join(f"{k}={v}%" for k, v in out["sentimento"]["percentual"].items()))
        print(f"  Atores mais citados: " + ", ".join(
            f"{a['ator']}({a['mencoes']})" for a in out["atores_citados"][:6]))
        print(f"  Timestamps citados: {out['timestamps']['total_citacoes']} "
              f"por {out['timestamps']['comentarios_distintos']} autores")
        print(f"  Emoji puro (não-bot): {out['entropia']['reacao_afetiva_sem_conteudo']}")
        print(f"  Brigading: {out['brigading']['motivo']}")
        print(f"  [+] JSON: {path}")

    return out


def main():
    ap = argparse.ArgumentParser(description="Auditor de público — Observatório 2026")
    ap.add_argument("video_id", nargs="?", help="ID do vídeo")
    ap.add_argument("--todos", action="store_true", help="Auditar todas as bases de comentários")
    ap.add_argument("--json", action="store_true", help="Imprimir JSON no stdout")
    args = ap.parse_args()

    if args.todos:
        arquivos = sorted(f for f in os.listdir(COMMENTS_DIR) if f.startswith("comments_"))
        ok = 0
        for f in arquivos:
            vid = f[len("comments_"):-len(".json")]
            try:
                auditar(vid, verboso=False)
                ok += 1
            except SystemExit:
                continue
        print(f"\n[OK] {ok}/{len(arquivos)} bases auditadas.")
        return

    if not args.video_id:
        ap.error("informe um VIDEO_ID ou use --todos")

    out = auditar(args.video_id, verboso=not args.json)
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
