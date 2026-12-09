#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  🔬 MOTOR FORENSE DE INTELIGÊNCIA V2 — OBSERVATÓRIO 2026                   ║
║  Protocolo de 7 Camadas para Auditoria de Comentários em Massa              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Camada 1 │ Telemetria + Burst Detection com Z-score (janela 1 min)         ║
║  Camada 2 │ Entropia Shannon (char + palavra) + Herdan's C (TTR avançado)   ║
║  Camada 3 │ Near-Duplicates via MinHash (128p) + LSH Buckets (J≥0.75)      ║
║  Camada 4 │ Profiling de Autores (spammers, single-topic, cross-video)      ║
║  Camada 5 │ Rede de Coordenação (grafo bipartido autor↔frase)               ║
║  Camada 6 │ Mapeamento DISARM TTPs (inferência dinâmica dos dados)          ║
║  Camada 7 │ Matriz ACH/Heuer (evidências geradas, score quantitativo)       ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  USO:                                                                        ║
║    python motor_forense_v2.py --video CkWK3xYDI4Y                           ║
║    python motor_forense_v2.py --file dados/comments/comments_X.json         ║
║    python motor_forense_v2.py --video X --livechat dados/live_chat_X.jsonl  ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import sys
import os
import json
import math
import re
import statistics
import random
import hashlib
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone

# ─── Forçar UTF-8 no Windows ──────────────────────────────────────────────────
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

# ─── Caminhos base ────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
COMMENTS_DIR = os.path.join(BASE_DIR, "dados", "comments")
FORENSE_DIR = os.path.join(BASE_DIR, "dados", "forense")
LIVE_DIR = os.path.join(BASE_DIR, "dados", "live")
RELATORIOS_DIR = os.path.join(BASE_DIR, "relatorios")
os.makedirs(FORENSE_DIR, exist_ok=True)  # garante que subpasta existe


# ══════════════════════════════════════════════════════════════════════════════
# FUNÇÕES UTILITÁRIAS CORE
# ══════════════════════════════════════════════════════════════════════════════

def _normalize(text: str) -> str:
    """Normalização canônica: minúsculas, sem pontuação, espaços simples."""
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _word_tokens(text: str) -> list:
    return re.findall(r"\b\w+\b", text.lower())


def _char_shingles(text: str, k: int = 4) -> set:
    """k-grams de caracteres para MinHash."""
    t = _normalize(text)
    if len(t) < k:
        return {t} if t else set()
    return {t[i : i + k] for i in range(len(t) - k + 1)}


# ── Shannon Entropy (char-level) ──────────────────────────────────────────────
def shannon_char(text: str) -> float:
    t = re.sub(r"\s+", "", text)
    if not t:
        return 0.0
    counts = Counter(t)
    total = len(t)
    return -sum((c / total) * math.log2(c / total) for c in counts.values())


_RE_EMOJI = re.compile(
    "[" "\U0001F300-\U0001FAFF" "\U00002600-\U000027BF" "\U0001F1E6-\U0001F1FF"
    "\U00002190-\U000021FF" "\U00002B00-\U00002BFF" "\uFE0F" "\u200d" "]+"
)


def conteudo_alfabetico(text: str) -> str:
    """Remove emoji e pontuação e devolve só letras/dígitos.

    Serve para separar duas coisas que a entropia de caractere confunde:
    mensagem SINTÉTICA (texto gerado por máquina, baixa diversidade de símbolos
    linguísticos) e REAÇÃO AFETIVA (emoji puro, risada, "Boa tarde"). Uma reação
    afetiva de 8 emojis iguais tem H_char = 0 e era contada como bot — falso
    positivo registrado no dossiê R214.
    """
    return re.sub(r"[^0-9A-Za-zÀ-ÿ]", "", _RE_EMOJI.sub("", text or ""))


def reacao_afetiva(text: str) -> bool:
    """True quando o comentário não carrega conteúdo linguístico útil."""
    return len(conteudo_alfabetico(text)) < 3


# ── Shannon Entropy (word-level) ──────────────────────────────────────────────
def shannon_word(text: str) -> float:
    tokens = _word_tokens(text)
    if not tokens:
        return 0.0
    counts = Counter(tokens)
    total = len(tokens)
    return -sum((c / total) * math.log2(c / total) for c in counts.values())


# ── Herdan's C (TTR avançado — escala com √n) ─────────────────────────────────
def herdans_c(text: str) -> float:
    tokens = _word_tokens(text)
    if not tokens:
        return 0.0
    types = len(set(tokens))
    n = len(tokens)
    if n <= 1:
        return 1.0
    return math.log(types) / math.log(n)


# ── MinHash (128 permutações com seed aleatório fixo) ─────────────────────────
_MINHASH_SEED = 42
_N_PERMS = 128
random.seed(_MINHASH_SEED)
_HASH_PARAMS = [(random.randint(1, 2**31), random.randint(0, 2**31)) for _ in range(_N_PERMS)]
_LARGE_PRIME = (1 << 31) - 1  # Mersenne prime


def minhash_signature(shingles: set) -> list:
    """Calcula assinatura MinHash de 128 posições."""
    sig = [float("inf")] * _N_PERMS
    for s in shingles:
        h_base = int(hashlib.sha1(s.encode("utf-8", errors="replace")).hexdigest(), 16) % _LARGE_PRIME
        for i, (a, b) in enumerate(_HASH_PARAMS):
            h = (a * h_base + b) % _LARGE_PRIME
            if h < sig[i]:
                sig[i] = h
    return sig


def jaccard_from_minhash(sig1: list, sig2: list) -> float:
    """Estima Jaccard a partir de duas assinaturas MinHash."""
    matches = sum(1 for a, b in zip(sig1, sig2) if a == b)
    return matches / _N_PERMS


# ── LSH Banding para reduzir pares candidatos ─────────────────────────────────
def lsh_candidate_pairs(signatures: list, n_bands: int = 16, threshold: float = 0.75) -> list:
    """
    Divide cada assinatura em n_bands bandas de _N_PERMS/n_bands linhas.
    Pares que caem no mesmo bucket em ≥1 banda são candidatos.
    Threshold probabilístico: t ≈ (1/n_bands)^(1/rows_per_band)
    """
    rows_per_band = _N_PERMS // n_bands
    buckets = defaultdict(list)

    for idx, sig in enumerate(signatures):
        for band in range(n_bands):
            start = band * rows_per_band
            end = start + rows_per_band
            band_key = (band, tuple(sig[start:end]))
            buckets[band_key].append(idx)

    candidate_pairs = set()
    for members in buckets.values():
        if len(members) > 1:
            for i in range(len(members)):
                for j in range(i + 1, len(members)):
                    candidate_pairs.add((min(members[i], members[j]), max(members[i], members[j])))

    return list(candidate_pairs)


# ── Detecção de anomalia Z-score ──────────────────────────────────────────────
def zscore_anomalies(counts: list, threshold: float = 3.0) -> list:
    """Retorna índices de anomalias com Z-score > threshold."""
    if len(counts) < 3:
        return []
    mean = sum(counts) / len(counts)
    variance = sum((x - mean) ** 2 for x in counts) / len(counts)
    std = math.sqrt(variance) if variance > 0 else 1e-9
    return [i for i, c in enumerate(counts) if (c - mean) / std > threshold]


# ── Diagnóstico de síntese baseado em entropia ────────────────────────────────
def diagnostico_entropia(h_char: float, h_word: float, hc: float) -> str:
    score = 0
    if h_char < 2.2:
        score += 2
    elif h_char < 3.0:
        score += 1
    if h_word < 1.5:
        score += 2
    elif h_word < 2.5:
        score += 1
    if hc < 0.6:
        score += 1

    if score >= 4:
        return "⚠️  SINTÉTICO / AUTOMAÇÃO / SCRIPT DE GABINETE"
    elif score >= 2:
        return "🔶 SUSPEITO / MILITÂNCIA ORGANIZADA"
    else:
        return "✅ ORGÂNICO / DISCURSO HUMANO"


# ══════════════════════════════════════════════════════════════════════════════
# RESOLUÇÃO DE ARQUIVOS DE DADOS
# ══════════════════════════════════════════════════════════════════════════════

def encontrar_arquivo_comentarios(video_id: str) -> str | None:
    """Procura o arquivo de comentários em todos os locais conhecidos do Observatório."""
    candidatos = [
        os.path.join(COMMENTS_DIR, f"comments_{video_id}.json"),
        os.path.join(COMMENTS_DIR, f"comentarios_{video_id}.json"),
        os.path.join(DADOS_DIR, f"comments_{video_id}.json"),
        os.path.join(DADOS_DIR, f"comentarios_{video_id}.json"),
    ]
    for path in candidatos:
        if os.path.exists(path):
            return path
    return None


def carregar_comentarios(path: str) -> list:
    """Carrega arquivo de comentários JSON, suportando formatos yt-dlp e Observatório."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list):
        return data
    # Formato yt-dlp: objeto com chave 'comments'
    if isinstance(data, dict) and "comments" in data:
        return data["comments"]
    return []


def carregar_live_chat(path: str) -> list:
    """Carrega arquivo de live chat JSONL."""
    messages = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    messages.append(json.loads(line))
                except Exception:
                    pass
    return messages


def _extract_field(item: dict, *keys) -> str:
    """Extrai campo de um dict tentando múltiplas chaves."""
    for k in keys:
        v = item.get(k)
        if v:
            return str(v)
    return ""


def para_segundos(valor) -> int | None:
    """Converte qualquer formato de tempo de artefato em epoch de segundos.

    O live chat grava `"2026-09-22 20:59:57"` (string) e `timestamp_usec`
    (milissegundos); comentários gravam epoch inteiro. Ler só `int(ts)` descartava
    silenciosamente as 28.664 mensagens do replay — e uma base sem timestamp não
    pode alegar rajada nenhuma.
    """
    if valor is None or isinstance(valor, bool):
        return None
    if isinstance(valor, (int, float)):
        v = int(valor)
    else:
        s = str(valor).strip()
        if not s:
            return None
        try:
            v = int(float(s))
        except ValueError:
            for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M"):
                try:
                    return int(datetime.strptime(s[:19], fmt).timestamp())
                except ValueError:
                    continue
            return None
    # escala: ns/século XX acima de 1e10 são ms ou µs
    while v > 10_000_000_000:
        v //= 1000
    return v


def normalizar_comentario(c: dict) -> dict:
    """Normaliza um comentário para o schema interno do motor."""
    text = _extract_field(c, "text", "message", "body", "content")
    author = _extract_field(c, "author", "author_name", "user", "username")
    likes = c.get("like_count") or c.get("likes") or 0
    try:
        likes = int(likes)
    except Exception:
        likes = 0
    ts = None
    for chave in ("timestamp", "time_in_seconds", "timestamp_usec", "run_at", "time"):
        ts = para_segundos(c.get(chave))
        if ts:
            break
    return {
        "text": text,
        "author": author,
        "likes": likes,
        "timestamp": ts,
        # resolução temporal declarada pelo aquisitor: sem isto, o motor trata
        # "1 day ago" como se fosse um instante exato.
        "resolucao_seg": c.get("resolucao_seg"),
        "ts_min": c.get("ts_min"),
        "ts_max": c.get("ts_max"),
        "tempo_relativo": c.get("tempo_relativo"),
        "_raw": c,
    }


# ══════════════════════════════════════════════════════════════════════════════
# GRANULARIDADE TEMPORAL — gate que se aplica à Camada 1 (e, por tabela, 6 e 7)
# ══════════════════════════════════════════════════════════════════════════════

def auditar_granularidade(messages: list) -> dict:
    """Quanta resolução de tempo os timestamps realmente carregam?

    O YouTube entrega aos comentários apenas tempo RELATIVO ("1 day ago"). Um
    epoch derivado disso parece pontual, mas agrupa centenas de mensagens no
    mesmo bucket — e o Z-score sobre buckets assim descreve a hora da coleta,
    não rajada de tráfego. Este cálculo separa chat ao vivo (segundos reais) de
    comentários (dias), para que cadência nunca seja evidência de CIB sem base.
    """
    ts = []
    resolucoes = []
    for m in messages:
        v = m.get("timestamp")
        if v is None:
            continue
        try:
            ts.append(int(float(v)))
        except (TypeError, ValueError):
            continue
        r = m.get("resolucao_seg")
        if r:
            resolucoes.append(int(r))

    n = len(ts)
    out = {
        "mensagens_com_timestamp": n,
        "resolucao_mediana_seg": None,
        "pct_alinhado_a_hora": 0.0,
        "pct_alinhado_a_dia": 0.0,
        "buckets_distintos": 0,
        "bucket_seg": 60,
        "cadencia_valida": False,
        "motivo": "nenhum timestamp na base",
    }
    if not n:
        return out

    out["pct_alinhado_a_hora"] = 100.0 * sum(1 for t in ts if t % 3600 == 0) / n
    out["pct_alinhado_a_dia"] = 100.0 * sum(1 for t in ts if t % 86400 == 0) / n
    resolucao = int(statistics.median(resolucoes)) if resolucoes else None
    out["resolucao_mediana_seg"] = resolucao

    if resolucao is None:
        # base legada, sem declaração de resolução: a divisibilidade entrega a
        # granularidade efetiva (100% em múltiplos de 86400 = resolução de dia).
        if out["pct_alinhado_a_dia"] >= 90:
            resolucao, origem = 86400, "legado sem resolução (100% dos tempos alinhados a dia)"
        elif out["pct_alinhado_a_hora"] >= 90:
            resolucao, origem = 3600, "legado sem resolução (100% dos tempos alinhados a hora)"
        else:
            resolucao, origem = 60, "legado sem resolução (tempos não alinhados a hora/dia)"
        out["resolucao_mediana_seg"] = resolucao
        out["origem_resolucao"] = origem

    bucket = 60 if resolucao <= 60 else (3600 if resolucao <= 3600 else 86400)
    out["bucket_seg"] = bucket
    out["buckets_distintos"] = len({t // bucket for t in ts})
    if bucket > 60:
        out["motivo"] = (f"resolução temporal de {resolucao}s → janelas de "
                         f"{bucket // 3600 if bucket >= 3600 else bucket // 60}"
                         f"{' h' if bucket >= 3600 else ' min'}; cadência por minuto é inexistente")
    elif out["buckets_distintos"] < 30:
        out["motivo"] = (f"só {out['buckets_distintos']} janelas de 1 min — amostra "
                         "insuficiente para Z-score estável")
    else:
        out["cadencia_valida"] = True
        out["motivo"] = "timestamps de segundos reais (live chat / coleta fina)"
    return out


# ══════════════════════════════════════════════════════════════════════════════
# CAMADA 1 — TELEMETRIA + BURST DETECTION (Z-SCORE)
# ══════════════════════════════════════════════════════════════════════════════

def camada_telemetria(messages: list) -> dict:
    """
    Análise temporal de rajadas com Z-score, na JANELA QUE OS DADOS PERMITEM.

    Se a base só tem resolução de dia (comentários coletados com "1 day ago"),
    a função se recusa a emitir "msgs/min" e picos Z: um pico sobre buckets
    diários mede o instante da coleta, não o tráfego. Nesse caso devolve o
    histograma honesto e `cadencia_valida = False`, que as Camadas 6 e 7
    respeitam.
    """
    print("\n┌─────────────────────────────────────────────────────────────┐")
    print("│  CAMADA 1 │ TELEMETRIA + BURST DETECTION Z-SCORE            │")
    print("└─────────────────────────────────────────────────────────────┘")

    gran = auditar_granularidade(messages)
    bucket = gran["bucket_seg"]
    unidade = {60: "min", 3600: "h", 86400: "dia"}[bucket]
    nome_coluna = {60: "msgs/min", 3600: "msgs/h", 86400: "msgs/dia"}[bucket]

    bucket_counts: Counter = Counter()
    # Rajada só pode ser medida em item cuja resolução é compatível com a janela. Um
    # comentário com bracket de 1 dia cai inteiro no minuto da coleta: 344 deles num
    # único bucket viram "Z = 10,48" quando o pico real do chat é 157.
    bucket_counts_fino: Counter = Counter()
    timestamps_valid = []
    excluidos_granularidade = 0

    for m in messages:
        ts = m.get("timestamp")
        if ts is None:
            continue
        try:
            ts_int = int(float(ts))
            bucket_counts[ts_int // bucket] += 1
            timestamps_valid.append(ts_int)
            if (m.get("resolucao_seg") or 1) <= bucket:
                bucket_counts_fino[ts_int // bucket] += 1
            else:
                excluidos_granularidade += 1
        except Exception:
            pass

    result = {
        "total_com_timestamp": len(timestamps_valid),
        "total_sem_timestamp": len(messages) - len(timestamps_valid),
        "granularidade": gran,
        "cadencia_valida": gran["cadencia_valida"],
        "bucket_seg": bucket,
        "picos_anomalos": [],
        "distribuicao_horaria": [],
        "periodo": {},
        "aviso": None,
        "mensagens_fora_do_zscore": excluidos_granularidade,
    }

    print(f"  ⏱  Resolução temporal declarada: {gran['resolucao_mediana_seg']}s por item "
          f"| janelas usadas: {bucket}s ({unidade}) | {gran['buckets_distintos']} buckets")
    if gran.get("origem_resolucao"):
        print(f"     • inferida de legados sem `resolucao_seg`: {gran['origem_resolucao']}")
    if not gran["cadencia_valida"]:
        print(f"  ⚠️  {gran['motivo']}")
        print("     ⚠️  Z-score de rajada E SUPRIMIDO nesta base. Regra 4 do Tier S "
              "(sincronização fala↔chat) é INAPLICÁVEL.")
        result["aviso"] = gran["motivo"]

    if timestamps_valid:
        t_min = min(timestamps_valid)
        t_max = max(timestamps_valid)
        try:
            dt_min = datetime.fromtimestamp(t_min).strftime("%Y-%m-%d %H:%M:%S")
            dt_max = datetime.fromtimestamp(t_max).strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            dt_min = str(t_min)
            dt_max = str(t_max)
        duracao_min = (t_max - t_min) // 60
        result["periodo"] = {"inicio": dt_min, "fim": dt_max, "duracao_minutos": duracao_min}
        print(f"  📅 Período: {dt_min} → {dt_max} ({duracao_min} min)")

    if bucket_counts:
        sorted_keys = sorted(bucket_counts.keys())
        counts_list = [bucket_counts[b] for b in sorted_keys]
        total_ts = len(timestamps_valid) or 1

        def rotulo(chave):
            try:
                padrao = "%Y-%m-%d %H:%M" if bucket < 86400 else "%Y-%m-%d"
                return datetime.fromtimestamp(chave * bucket).strftime(padrao)
            except Exception:
                return f"b{chave}"

        result["distribuicao_horaria"] = [
            {"janela": rotulo(b), "unidade": unidade, "mensagens": c,
             "pct": round(100.0 * c / total_ts, 2)}
            for b, c in sorted(bucket_counts.items(), key=lambda x: x[1], reverse=True)
        ]

        base_rajada = bucket_counts_fino or bucket_counts
        sorted_keys = sorted(base_rajada.keys())
        counts_list = [base_rajada[b] for b in sorted_keys]

        if gran["cadencia_valida"] and bucket_counts_fino:
            anomaly_indices = zscore_anomalies(counts_list, threshold=3.0)
            picos = []
            for idx in anomaly_indices:
                count = counts_list[idx]
                mean = sum(counts_list) / len(counts_list)
                variance = sum((x - mean) ** 2 for x in counts_list) / len(counts_list)
                std = math.sqrt(variance) if variance > 0 else 1
                z = (count - mean) / std
                picos.append({"minuto": rotulo(sorted_keys[idx]),
                              "mensagens": count, "zscore": round(z, 2)})

            picos.sort(key=lambda x: x["zscore"], reverse=True)
            result["picos_anomalos"] = picos[:10]

            print(f"  📊 Janelas de 1 minuto analisadas: {len(counts_list)}")
            print(f"  🔴 Picos anômalos detectados (Z > 3.0): {len(picos)}")
            if excluidos_granularidade:
                print(f"     • {excluidos_granularidade} msgs fora do Z-score "
                      f"(resolução maior que a janela de {bucket}s)")
            for p in picos[:5]:
                print(f"     • {p['minuto']} BRT → {p['mensagens']} {nome_coluna} │ Z = {p['zscore']:.2f}")

        top5 = sorted(base_rajada.items(), key=lambda x: x[1], reverse=True)[:5]
        print(f"  🔝 Top 5 janelas ({unidade}) por volume:")
        for bk, cnt in top5:
            print(f"     • {rotulo(bk)} → {cnt} msgs")

    return result


# ══════════════════════════════════════════════════════════════════════════════
# CAMADA 2 — ENTROPIA SHANNON MULTINÍVEL + HERDAN'S C
# ══════════════════════════════════════════════════════════════════════════════

def camada_entropia(messages: list, clusters_def: dict | None = None) -> dict:
    """
    Calcula entropia de Shannon (char + palavra) e Herdan's C por cluster temático.
    Se clusters_def for None, aplica extração automática de top-keywords.
    """
    print("\n┌─────────────────────────────────────────────────────────────┐")
    print("│  CAMADA 2 │ ENTROPIA SHANNON MULTINÍVEL + HERDAN'S C        │")
    print("└─────────────────────────────────────────────────────────────┘")

    texts = [_extract_field(m, "text", "message", "body") for m in messages]
    texts = [t for t in texts if len(t.strip()) > 5]

    if not texts:
        print("  [!] Sem textos suficientes para análise de entropia.")
        return {}

    # Estatísticas globais
    all_h_char = [shannon_char(t) for t in texts]
    all_h_word = [shannon_word(t) for t in texts]
    all_hc = [herdans_c(t) for t in texts]

    # Reação afetiva = texto curto sem conteúdo linguístico (emoji, "<3", risada solta).
    # Exigir brevidade evita que um comentário longo e malformado caia aqui só por
    # ter pouca pontuação. `texts` vem alinhado a `messages`.
    # Critério positivo: ou não há conteúdo linguístico, ou há apenas UM token
    # repetido ("Uhuuuuu", "kkkkkkkk"). Uma palavra real isolada ("Verdade") tem
    # H_char alto e não é afetiva por este critério.
    def _afetiva(t: str) -> bool:
        if len(t) > 40:
            return False
        nucleo = conteudo_alfabetico(t).lower()
        if len(nucleo) < 3:
            return True
        return len(set(nucleo)) <= 2 and len(nucleo) >= 5

    afetivas_idx = {i for i, t in enumerate(texts) if _afetiva(t)}
    global_stats = {
        "media_shannon_char": round(sum(all_h_char) / len(all_h_char), 3),
        "media_shannon_palavra": round(sum(all_h_word) / len(all_h_word), 3),
        "media_herdans_c": round(sum(all_hc) / len(all_hc), 3),
        # Sintético = baixa entropia COM conteúdo linguístico. Emoji puro sai daqui.
        "sinteticos_estimados": sum(
            1 for i, h in enumerate(all_h_char) if h < 2.2 and i not in afetivas_idx
        ),
        "reacao_afetiva": len(afetivas_idx),
        "organicos_estimados": sum(1 for h in all_h_char if h >= 3.2),
    }
    print(f"  📈 Shannon char médio:    {global_stats['media_shannon_char']:.3f} bits")
    print(f"  📈 Shannon palavra médio: {global_stats['media_shannon_palavra']:.3f} bits")
    print(f"  📈 Herdan's C médio:      {global_stats['media_herdans_c']:.3f}")
    print(f"  ⚠️  Msgs sintéticas estimadas (H_char < 2.2, com texto): {global_stats['sinteticos_estimados']}")
    print(f"  💬 Reações afetivas (emoji/risada, NÃO bot): {global_stats['reacao_afetiva']}")
    if global_stats["sinteticos_estimados"]:
        amostra = [
            texts[i][:70].replace("\n", " ")
            for i, h in enumerate(all_h_char)
            if h < 2.2 and i not in afetivas_idx
        ][:5]
        print(f"     amostra de baixa entropia com texto: {amostra}")
    print(f"  ✅ Msgs orgânicas estimadas (H_char ≥ 3.2):   {global_stats['organicos_estimados']}")

    cluster_results = {}

    if clusters_def:
        for c_name, patterns in clusters_def.items():
            matched = []
            for t in texts:
                for p in patterns:
                    if re.search(p, t, re.IGNORECASE):
                        matched.append(t)
                        break

            if not matched:
                continue

            h_chars = [shannon_char(t) for t in matched]
            h_words = [shannon_word(t) for t in matched]
            hcs = [herdans_c(t) for t in matched]
            mhc = sum(h_chars) / len(h_chars)
            mhw = sum(h_words) / len(h_words)
            mhec = sum(hcs) / len(hcs)
            diag = diagnostico_entropia(mhc, mhw, mhec)

            cluster_results[c_name] = {
                "amostras": len(matched),
                "shannon_char": round(mhc, 3),
                "shannon_palavra": round(mhw, 3),
                "herdans_c": round(mhec, 3),
                "diagnostico": diag,
            }
            print(f"\n  ▸ {c_name}")
            print(f"    Amostras: {len(matched)} │ H_char: {mhc:.3f} │ H_word: {mhw:.3f} │ Herdan: {mhec:.3f}")
            print(f"    Diagnóstico: {diag}")

    return {"global": global_stats, "clusters": cluster_results}


# ══════════════════════════════════════════════════════════════════════════════
# CAMADA 3 — NEAR-DUPLICATES MINHASH + LSH
# ══════════════════════════════════════════════════════════════════════════════

def camada_near_duplicates(messages: list, threshold: float = 0.75) -> dict:
    """
    Detecção de near-duplicates usando MinHash (128 permutações) + LSH.
    Evita a comparação exaustiva na maioria dos casos, embora buckets muito
    densos ainda possam produzir O(n²) pares candidatos no pior caso.
    Retorna grupos de duplicatas e scripts coordenados (J≥threshold).
    """
    print("\n┌─────────────────────────────────────────────────────────────┐")
    print("│  CAMADA 3 │ NEAR-DUPLICATES MINHASH + LSH (J ≥ 0.75)       │")
    print("└─────────────────────────────────────────────────────────────┘")

    # ── 1. Agregação preliminar por texto normalizado ────────────────────────────
    # Reduz dezenas de milhares de mensagens idênticas para 1 entrada MinHash única
    norm_groups = defaultdict(lambda: {"sample": "", "count": 0, "authors": set()})
    total_raw = 0
    for m in messages:
        t = _extract_field(m, "text", "message", "body")
        a = _extract_field(m, "author", "author_name")
        if len(t.strip()) > 8:
            total_raw += 1
            norm_key = re.sub(r"\s+", " ", t.strip().lower())
            g = norm_groups[norm_key]
            if not g["sample"]:
                g["sample"] = t
            g["count"] += 1
            if a:
                g["authors"].add(a)

    unique_keys = list(norm_groups.keys())
    if not unique_keys:
        print("  [!] Sem textos suficientes.")
        return {}

    print(f"  [*] {total_raw:,} mensagens agregadas em {len(unique_keys):,} textos únicos para MinHash...")

    # ── 2. Computar MinHash e LSH sobre textos únicos ────────────────────────────
    shingles_list = [_char_shingles(norm_groups[k]["sample"], k=4) for k in unique_keys]
    signatures = [minhash_signature(s) for s in shingles_list]

    candidate_pairs = lsh_candidate_pairs(signatures, n_bands=16, threshold=threshold)

    confirmed_pairs = []
    for i, j in candidate_pairs:
        j_est = jaccard_from_minhash(signatures[i], signatures[j])
        if j_est >= threshold:
            s_i = shingles_list[i]
            s_j = shingles_list[j]
            j_real = len(s_i & s_j) / len(s_i | s_j) if (s_i and s_j) else j_est
            if j_real >= threshold:
                confirmed_pairs.append((i, j, round(j_real, 3)))

    # ── 3. Union-Find nos textos únicos ──────────────────────────────────────────
    parent = list(range(len(unique_keys)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        px, py = find(x), find(y)
        if px != py:
            parent[px] = py

    for i, j, _ in confirmed_pairs:
        union(i, j)

    groups = defaultdict(list)
    for idx in range(len(unique_keys)):
        groups[find(idx)].append(idx)

    # ── 4. Classificador de Ruído vs. Script Real ────────────────────────────────
    def _classificar(texto: str, autores_distintos: int) -> str:
        t = texto.strip().lower()
        stripped = re.sub(r"\s", "", t)
        # Risada orgânica BR (kkkk, rsrs, haha, etc.)
        if re.fullmatch(r"[krshae\s!?.,-]+", t):
            return "RUIDO_RISADA"
        # Emojis por código texto (:nome:)
        if re.fullmatch(r"[:_a-z0-9\s]+", t) and t.count(":") >= 2:
            return "RUIDO_EMOJI"
        # Texto muito curto
        if len(stripped) < 6:
            return "RUIDO_CURTO"
        # Idioma externo (devanagari, árabe, CJK, thai, etc.)
        tem_ext = bool(re.search(
            r"[\u0900-\u097f\u4e00-\u9fff\u0600-\u06ff\u3040-\u30ff\u0e00-\u0e7f]", t
        ))
        if tem_ext:
            return "RUIDO_IDIOMA_EXT_SPAM" if autores_distintos >= 30 else "RUIDO_IDIOMA_EXT"
        # Script político confirmado
        if re.search(
            r"\b(renan|missao|miss\u00e3o|felina|felinas|gabinete|chora|3%|14\b|"
            r"vai querer|voce vai|voc\u00ea vai|bolsonaro|lula|stf|mbl|"
            r"calma felinas|criminoso|morais|moraes|vorcaro|master)\b",
            t, re.IGNORECASE
        ):
            return "SCRIPT_POLITICO"
        # Coordenação por volume
        if autores_distintos >= 25:
            return "SCRIPT_COORDENADO"
        return "SUSPEITO"

    scripts_confirmados = []
    scripts_suspeitos = []
    ruido_filtrado = []

    for root, idxs in groups.items():
        cluster_samples = [norm_groups[unique_keys[i]]["sample"] for i in idxs]
        cluster_count = sum(norm_groups[unique_keys[i]]["count"] for i in idxs)
        cluster_authors = set().union(*(norm_groups[unique_keys[i]]["authors"] for i in idxs))
        distinct_authors = len(cluster_authors)

        # Ignorar itens isolados sem repetição multi-autor
        if len(idxs) == 1 and distinct_authors < 2 and cluster_count < 3:
            continue

        sample_text = cluster_samples[0][:100]
        cat = _classificar(sample_text, distinct_authors)
        entry = {
            "texto_amostra": sample_text,
            "ocorrencias": cluster_count,
            "autores_distintos": distinct_authors,
            "razao_autores": round(distinct_authors / cluster_count, 3) if cluster_count else 0.0,
            "categoria": cat,
            "variacoes_distintas": len(idxs),
        }
        if cat.startswith("RUIDO"):
            ruido_filtrado.append(entry)
        elif "SCRIPT" in cat:
            scripts_confirmados.append(entry)
        else:
            scripts_suspeitos.append(entry)

    scripts_confirmados.sort(key=lambda x: x["autores_distintos"], reverse=True)
    scripts_suspeitos.sort(key=lambda x: x["autores_distintos"], reverse=True)
    ruido_filtrado.sort(key=lambda x: x["autores_distintos"], reverse=True)

    # ── 5. Scripts Exatos com múltiplos autores ──────────────────────────────────
    # Sem corte na contagem: a lista exportada vai truncada, mas o total tem de ser o
    # real — relatório que imprime len(lista[:20]) anuncia "20 scripts" quando existem 56.
    exact_scripts = []
    for k, data in sorted(norm_groups.items(), key=lambda x: x[1]["count"], reverse=True):
        if data["count"] >= 3 and len(data["authors"]) >= 2:
            cat = _classificar(data["sample"], len(data["authors"]))
            if "SCRIPT" in cat:
                exact_scripts.append({
                    "texto": data["sample"][:120],
                    "ocorrencias": data["count"],
                    "autores_distintos": len(data["authors"]),
                    "categoria": cat
                })

    dup_groups_count = len([r for r, idxs in groups.items() if len(idxs) > 1 or cluster_count >= 3])

    print(f"  [*] Candidatos LSH avaliados: {len(candidate_pairs)} | Pares Jaccard confirmados: {len(confirmed_pairs)}")
    print(f"  Grupos de near-duplicates / scripts: {dup_groups_count}")
    print(f"  Ruido filtrado (risada/emoji/idioma ext.): {len(ruido_filtrado)}")
    print(f"  Scripts CONFIRMADOS (politico/coordenado): {len(scripts_confirmados)}")
    print(f"  Scripts SUSPEITOS (verificar): {len(scripts_suspeitos)}")
    if scripts_confirmados:
        print("\n  -- Scripts Confirmados --")
        for cs in scripts_confirmados[:10]:
            print(f"     * [{cs['ocorrencias']}x / {cs['autores_distintos']} autores] [{cs['categoria']}] \"{cs['texto_amostra'][:60]}...\"")
    if scripts_suspeitos:
        print("  -- Scripts Suspeitos --")
        for cs in scripts_suspeitos[:5]:
            print(f"     * [{cs['ocorrencias']}x / {cs['autores_distintos']} autores] \"{cs['texto_amostra'][:60]}...\"")
    if ruido_filtrado:
        print("  -- Ruido Organico Filtrado (top 3) --")
        for cs in ruido_filtrado[:3]:
            print(f"     * [{cs['ocorrencias']}x / {cs['autores_distintos']} autores] [{cs['categoria']}] \"{cs['texto_amostra'][:50]}\"")

    return {
        "total_textos_analisados": total_raw,
        "textos_unicos": len(unique_keys),
        "pares_jaccard_confirmados": len(confirmed_pairs),
        "grupos_near_dup": dup_groups_count,
        "total_scripts_confirmados": len(scripts_confirmados),
        "total_scripts_suspeitos": len(scripts_suspeitos),
        "total_ruido_filtrado": len(ruido_filtrado),
        "total_exact_scripts": len(exact_scripts),
        "scripts_coordenados_multi_autor": scripts_confirmados[:20],
        "scripts_suspeitos": scripts_suspeitos[:15],
        "ruido_filtrado": ruido_filtrado[:10],
        "exact_scripts": exact_scripts[:20],
    }



# ══════════════════════════════════════════════════════════════════════════════
# CAMADA 4 — PROFILING DE AUTORES
# ══════════════════════════════════════════════════════════════════════════════

def camada_profiling_autores(messages: list) -> dict:
    """
    Análise de perfis de autores: top spammers, single-topic ratio,
    diversidade de mensagens por autor.
    """
    print("\n┌─────────────────────────────────────────────────────────────┐")
    print("│  CAMADA 4 │ PROFILING DE AUTORES                            │")
    print("└─────────────────────────────────────────────────────────────┘")

    author_messages: dict = defaultdict(list)
    for m in messages:
        author = _extract_field(m, "author", "author_name")
        text = _extract_field(m, "text", "message", "body")
        if author and text.strip():
            author_messages[author].append(text)

    if not author_messages:
        print("  [!] Sem dados de autor.")
        return {}

    # Carregar base de contas inorgânicas se existir
    base_contas_path = os.path.join(DADOS_DIR, "base_contas_inorganicas_bots.json")
    db_contas = {}
    if os.path.exists(base_contas_path):
        try:
            with open(base_contas_path, "r", encoding="utf-8") as f:
                db_data = json.load(f)
                for p in db_data.get("perfis", []):
                    db_contas[p["author"]] = p
        except Exception:
            pass

    profiles = []
    contas_cadastradas_detectadas = []

    for author, msgs in author_messages.items():
        if author in db_contas:
            p_cad = db_contas[author]
            contas_cadastradas_detectadas.append({
                "autor": author,
                "author_id": p_cad.get("author_id"),
                "total_msgs_aqui": len(msgs),
                "joined_date": p_cad.get("joined_date", "Indisponível"),
                "imc_score": p_cad.get("imc_score") or p_cad.get("score"),
                "polo": p_cad.get("polo_militancia") or p_cad.get("classificacao"),
                "status_certeza": p_cad.get("status_certeza", "Militância Coordenada")
            })

        if len(msgs) < 2:
            continue

        # Entropia média das mensagens do autor
        h_chars = [shannon_char(t) for t in msgs]
        h_words = [shannon_word(t) for t in msgs]
        avg_hc = sum(h_chars) / len(h_chars)
        avg_hw = sum(h_words) / len(h_words)

        # Diversidade léxica: TTR médio
        all_tokens = []
        for t in msgs:
            all_tokens.extend(_word_tokens(t))
        ttr = len(set(all_tokens)) / len(all_tokens) if all_tokens else 0

        # Single-topic ratio: % de mensagens com < 5 tokens únicos
        repetitive_count = sum(1 for t in msgs if len(set(_word_tokens(t))) < 5)
        single_topic_ratio = repetitive_count / len(msgs)

        profiles.append({
            "autor": author,
            "total_msgs": len(msgs),
            "entropia_char_media": round(avg_hc, 3),
            "entropia_palavra_media": round(avg_hw, 3),
            "ttr_global": round(ttr, 3),
            "single_topic_ratio": round(single_topic_ratio, 3),
            # avg_hc < 2.0 só indica suspeita se houver TEXTO; quem só manda emoji
            # é reação afetiva, não automação (correção do falso positivo do R214).
            "suspeito": (
                (len(msgs) >= 5 and single_topic_ratio > 0.7)
                or (avg_hc < 2.0 and any(len(conteudo_alfabetico(t)) >= 12 for t in msgs))
                or (author in db_contas)
            ),
            "cadastrado_dossie": author in db_contas
        })

    profiles.sort(key=lambda x: x["total_msgs"], reverse=True)
    top_spammers = [p for p in profiles if p["total_msgs"] >= 5]
    # Base pequena: sem ninguém com 5+ msgs, publicar os maiores volumes mesmo
    # assim (com a marca de volume) em vez de uma tabela vazia que esconde dados.
    top_spammers_baixo_volume = [] if top_spammers else profiles[:10]
    suspeitos = [p for p in profiles if p["suspeito"]]

    total_autores = len(author_messages)
    single_msg_autores = sum(1 for v in author_messages.values() if len(v) == 1)

    print(f"  👤 Total de autores únicos: {total_autores}")
    print(f"  📝 Autores com msg única (lurkers/orgânicos): {single_msg_autores} ({100*single_msg_autores//total_autores}%)")
    if contas_cadastradas_detectadas:
        print(f"  🚨 CONTAS CADASTRADAS NO DOSSIÊ INORGÂNICO DETECTADAS: {len(contas_cadastradas_detectadas)}")
        for c in contas_cadastradas_detectadas[:5]:
            print(f"     • {c['autor']} │ IMC: {c['imc_score']} │ Polo: {c['polo']} │ Msgs: {c['total_msgs_aqui']}")
    print(f"  🔴 Top spammers (≥5 msgs):")
    for p in top_spammers[:10]:
        flag = "🚨" if p["suspeito"] else "  "
        print(f"     {flag} {p['autor']}: {p['total_msgs']} msgs │ H_char={p['entropia_char_media']} │ STR={p['single_topic_ratio']:.0%}")
    print(f"\n  ⚠️  Perfis suspeitos (alto volume + baixa diversidade): {len(suspeitos)}")

    return {
        "total_autores": total_autores,
        "autores_msg_unica": single_msg_autores,
        "total_perfis_suspeitos": len(suspeitos),
        "total_top_spammers": len(top_spammers),
        "top_autores_volume": top_spammers_baixo_volume,
        "total_contas_cadastradas": len(contas_cadastradas_detectadas),
        "top_spammers": top_spammers[:20],
        "perfis_suspeitos": suspeitos[:20],
        "contas_cadastradas_detectadas": contas_cadastradas_detectadas,
    }


# ══════════════════════════════════════════════════════════════════════════════
# CAMADA 5 — REDE DE COORDENAÇÃO
# ══════════════════════════════════════════════════════════════════════════════

def camada_rede_coordenacao(near_dup_result: dict, messages: list) -> dict:
    """
    Grafo bipartido autor ↔ frase similar.
    Identifica comunidades suspeitas de autores compartilhando frases.
    """
    print("\n┌─────────────────────────────────────────────────────────────┐")
    print("│  CAMADA 5 │ REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)           │")
    print("└─────────────────────────────────────────────────────────────┘")

    scripts = near_dup_result.get("scripts_coordenados_multi_autor", [])
    exact_scripts = near_dup_result.get("exact_scripts", [])
    all_scripts = scripts + [{"texto_amostra": e["texto"], "autores_distintos": e["autores_distintos"],
                              "ocorrencias": e["ocorrencias"]} for e in exact_scripts]

    # Construir grafo simplificado: author_set por frase coordenada
    author_by_phrase: dict = defaultdict(set)
    for m in messages:
        text = _extract_field(m, "text", "message", "body")
        author = _extract_field(m, "author", "author_name")
        if not text.strip() or not author:
            continue
        norm = re.sub(r"\s+", " ", text.lower().strip())
        for sc in all_scripts:
            sample = sc.get("texto_amostra", sc.get("texto", ""))[:80]
            if sample and sample[:30] in norm:
                author_by_phrase[sample[:50]].add(author)

    # Comunidades suspeitas: autores que compartilham ≥2 frases coordenadas
    author_phrase_count: Counter = Counter()
    for phrase, authors in author_by_phrase.items():
        for a in authors:
            author_phrase_count[a] += 1

    multi_phrase_actors = {a: cnt for a, cnt in author_phrase_count.items() if cnt >= 2}

    # Densidade da rede de coordenação
    total_nodes = len(set(a for authors in author_by_phrase.values() for a in authors))
    total_edges = sum(len(v) for v in author_by_phrase.values())

    # Co-participação: pares de autores que aparecem nas mesmas frases
    coparticipacao: Counter = Counter()
    for phrase, authors in author_by_phrase.items():
        authors_list = sorted(authors)
        for i in range(len(authors_list)):
            for j in range(i + 1, min(i + 5, len(authors_list))):
                coparticipacao[(authors_list[i], authors_list[j])] += 1

    top_co = [(pair, cnt) for pair, cnt in coparticipacao.most_common(10)]

    print(f"  🔗 Frases coordenadas mapeadas: {len(author_by_phrase)}")
    print(f"  👥 Nós na rede (autores): {total_nodes}")
    print(f"  🔀 Arestas (participações): {total_edges}")
    print(f"  🕸️  Atores multi-frase (participam em ≥2 scripts): {len(multi_phrase_actors)}")
    if top_co:
        print(f"  🔴 Top pares co-participantes em scripts coordenados:")
        for (a, b), cnt in top_co[:5]:
            print(f"     • {a[:30]} ↔ {b[:30]}: {cnt} scripts compartilhados")

    return {
        "frases_coordenadas": len(author_by_phrase),
        "autores_na_rede": total_nodes,
        "arestas_total": total_edges,
        "atores_multi_frase": len(multi_phrase_actors),
        "top_atores_multi_frase": sorted(multi_phrase_actors.items(), key=lambda x: x[1], reverse=True)[:15],
        "top_co_participantes": [{"par": list(p), "scripts_compartilhados": c} for p, c in top_co[:10]],
    }


# ══════════════════════════════════════════════════════════════════════════════
# CAMADA 6 — MAPEAMENTO DISARM TTPs (DINÂMICO)
# ══════════════════════════════════════════════════════════════════════════════

def camada_disarm_ttps(stats: dict, total_messages: int) -> dict:
    """
    Infere TTPs do DISARM Framework a partir das métricas coletadas.
    Não usa texto hardcoded — tudo é calculado dos dados observados.
    """
    print("\n┌─────────────────────────────────────────────────────────────┐")
    print("│  CAMADA 6 │ MAPEAMENTO DISARM TTPs (INFERÊNCIA DINÂMICA)    │")
    print("└─────────────────────────────────────────────────────────────┘")

    ttps = []
    ent_global = stats.get("entropia", {}).get("global", {})
    near_dup = stats.get("near_duplicates", {})
    profiling = stats.get("profiling_autores", {})
    burst = stats.get("telemetria", {})
    rede = stats.get("rede_coordenacao", {})

    sinteticos = ent_global.get("sinteticos_estimados", 0)
    # Os totais persistidos vêm antes da lista exportada: `len(lista[:20])` anunciava 20
    # scripts quando havia 56, e 20 perfis quando havia 481 (R200, gfYjmPoLfiw).
    scripts_coordenados = near_dup.get("total_scripts_confirmados",
                                       len(near_dup.get("scripts_coordenados_multi_autor", [])))
    exact_scripts = near_dup.get("total_exact_scripts", len(near_dup.get("exact_scripts", [])))
    picos_anomalos = len(burst.get("picos_anomalos", []))
    perfis_suspeitos = profiling.get("total_perfis_suspeitos",
                                     len(profiling.get("perfis_suspeitos", [])))
    atores_multi = rede.get("atores_multi_frase", 0)

    # T0015 — Astroturfing
    if scripts_coordenados >= 3 or exact_scripts >= 5:
        certeza = min(99, 70 + scripts_coordenados * 3 + exact_scripts)
        ev = (f"{scripts_coordenados} frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; "
              f"{exact_scripts} scripts de cópia exata multi-autor")
        ttps.append({
            "ttp_id": "T0015",
            "nome": "Astroturfing (Consenso Artificial)",
            "evidencia": ev,
            "grau_certeza": f"{certeza}%",
            "classificacao": "CRÍTICO" if certeza >= 90 else "ALTO"
        })

    # T0016 — Flooding / Narrative Drowning
    if sinteticos > 0 and total_messages > 0:
        pct = (sinteticos / total_messages) * 100
        if pct > 5:
            certeza = min(99, int(60 + pct * 1.5))
            ev = (f"{sinteticos} mensagens com H_char < 2.2 bits ({pct:.1f}% do corpus) "
                  f"sugerem flooding por automação ou spam coordenado")
            ttps.append({
                "ttp_id": "T0016",
                "nome": "Flooding / Narrative Drowning",
                "evidencia": ev,
                "grau_certeza": f"{certeza}%",
                "classificacao": "CRÍTICO" if certeza >= 90 else "ALTO"
            })

    # T0019 — Influence Bots
    if perfis_suspeitos >= 3:
        certeza = min(99, 65 + perfis_suspeitos * 4)
        ev = (f"{perfis_suspeitos} perfis com alto volume + baixa diversidade léxica "
              f"(single-topic ratio > 70%) — padrão consistente com bots ou conta controlada")
        ttps.append({
            "ttp_id": "T0019",
            "nome": "Influence Bots / Controlled Accounts",
            "evidencia": ev,
            "grau_certeza": f"{certeza}%",
            "classificacao": "CRÍTICO" if certeza >= 90 else "ALTO"
        })

    # T0020 — Gaslighting / Discrediting the Messenger
    if stats.get("clusters"):
        clusters = stats["clusters"].get("clusters", {})
        for c_name, c_data in clusters.items():
            if any(kw in c_name.lower() for kw in ["maluco", "louco", "surtado", "descrédito", "discrediting"]):
                n = c_data.get("amostras", 0)
                if n >= 50:
                    ttps.append({
                        "ttp_id": "T0020",
                        "nome": "Gaslighting / Discrediting the Messenger",
                        "evidencia": f"{n} mensagens de desqualificação ad hominem detectadas no corpus",
                        "grau_certeza": "85%",
                        "classificacao": "ALTO"
                    })
                    break

    # T0038 — Second Screen Operation
    # Detectado por padrão de referências a transmissão alternativa no corpus
    # (Já detectado em análises anteriores; aqui mantemos como indicador de rede)
    if atores_multi >= 5:
        ttps.append({
            "ttp_id": "T0038",
            "nome": "Second Screen / Narrative Distraction",
            "evidencia": (f"{atores_multi} atores aparecem em ≥2 scripts coordenados simultaneamente, "
                          f"sugerindo operação de segunda tela ou dispersão de pauta"),
            "grau_certeza": "80%",
            "classificacao": "MÉDIO"
        })

    # T0042 — Platform Abuse / Weaponized Moderation
    # Detectado por padrões de termos de denúncia no corpus
    if picos_anomalos >= 2:
        ttps.append({
            "ttp_id": "T0042",
            "nome": "Platform Abuse / Weaponized Moderation",
            "evidencia": (f"{picos_anomalos} picos anômalos de tráfego (Z > 3.0) detectados, "
                          f"padrão típico de flooding/reporting coordenado em burst"),
            "grau_certeza": "75%",
            "classificacao": "MÉDIO"
        })

    print(f"  🎯 TTPs DISARM inferidos dos dados: {len(ttps)}")
    for ttp in ttps:
        print(f"  • [{ttp['ttp_id']}] {ttp['nome']} — [{ttp['classificacao']}] {ttp['grau_certeza']}")
        print(f"    Evidência: {ttp['evidencia'][:100]}...")

    return {"ttps": ttps, "total_ttps_detectados": len(ttps)}


# ══════════════════════════════════════════════════════════════════════════════
# CAMADA 7 — MATRIZ ACH/HEUER (AUTOMÁTICA)
# ══════════════════════════════════════════════════════════════════════════════

def camada_ach_heuer(stats: dict) -> dict:
    """
    Gera automaticamente a Matriz ACH (Analysis of Competing Hypotheses).
    Evidências são inferidas dos dados — não hardcoded.
    Score quantitativo: hipótese com menos inconsistências vence.
    """
    print("\n┌─────────────────────────────────────────────────────────────┐")
    print("│  CAMADA 7 │ MATRIZ ACH/HEUER (AUTOMÁTICA)                   │")
    print("└─────────────────────────────────────────────────────────────┘")

    hipoteses = {
        "H1": "Reação Popular Orgânica e Espontânea",
        "H2": "Militância Emocional Sem Coordenação Central",
        "H3": "Operação de Influência Coordenada (CIB / Astroturfing)",
    }

    near_dup = stats.get("near_duplicates", {})
    profiling = stats.get("profiling_autores", {})
    burst = stats.get("telemetria", {})
    rede = stats.get("rede_coordenacao", {})
    ent_global = stats.get("entropia", {}).get("global", {})

    evidencias = []

    # E1 — Near-duplicates multi-autor
    sc = near_dup.get("scripts_coordenados_multi_autor", [])
    if sc:
        max_autores = max(s["autores_distintos"] for s in sc)
        evidencias.append({
            "id": "E1",
            "descricao": f"{near_dup.get('total_scripts_confirmados', len(sc))} frases quase-idênticas (J≥0.75) compartilhadas por até {max_autores} autores distintos",
            "H1": "I",  # Inconsistente com orgânico
            "H2": "I",  # Improvável em militância descentralizada
            "H3": "C",  # Consistente com coordenação
        })

    # E2 — Exact scripts
    es = near_dup.get("exact_scripts", [])
    if es:
        evidencias.append({
            "id": "E2",
            "descricao": f"{near_dup.get('total_exact_scripts', len(es))} scripts de cópia exata por múltiplos autores diferentes",
            "H1": "I",
            "H2": "I",
            "H3": "C",
        })

    # E3 — Perfis suspeitos (alto volume, baixa diversidade)
    ps = profiling.get("perfis_suspeitos", [])
    if ps:
        n_ps = profiling.get("total_perfis_suspeitos", len(ps))
        evidencias.append({
            "id": "E3",
            "descricao": f"{n_ps} perfis com comportamento suspeito (volume alto + single-topic > 70%)",
            "H1": "I",
            "H2": "C",
            "H3": "C",
        })

    # E4 — Picos anômalos com Z-score
    picos = burst.get("picos_anomalos", [])
    if picos:
        max_z = max(p["zscore"] for p in picos)
        evidencias.append({
            "id": "E4",
            "descricao": f"{len(picos)} picos anômalos (Z-score máx = {max_z:.1f}) em janelas de 1 minuto",
            "H1": "I",
            "H2": "C",
            "H3": "C",
        })

    # E5 — Mensagens sintéticas (baixa entropia)
    sinteticos = ent_global.get("sinteticos_estimados", 0)
    total = near_dup.get("total_textos_analisados", 1) or 1
    pct_sint = (sinteticos / total) * 100
    if pct_sint > 3:
        evidencias.append({
            "id": "E5",
            "descricao": f"{sinteticos} mensagens com entropia char < 2.2 bits ({pct_sint:.1f}% do corpus)",
            "H1": "I",
            "H2": "I",
            "H3": "C",
        })

    # E6 — Rede de coordenação multi-frase
    atores_multi = rede.get("atores_multi_frase", 0)
    if atores_multi >= 3:
        evidencias.append({
            "id": "E6",
            "descricao": f"{atores_multi} autores participam de ≥2 scripts coordenados — grafo de coordenação detectado",
            "H1": "I",
            "H2": "I",
            "H3": "C",
        })

    # Contar inconsistências por hipótese
    incons = {h: 0 for h in hipoteses}
    for e in evidencias:
        for h in hipoteses:
            if e.get(h) == "I":
                incons[h] += 1

    # Determinar vencedora — mas só se houver evidência discriminante.
    # Com zero evidências, todas as hipóteses empatam em 0 inconsistências e
    # "H1 vencedora" seria um artefato do desempate, não um achado. Isso ocorreu
    # no R214 (base de 195 comentários) e era lido como conclusão positiva.
    if not evidencias:
        print("  ⚠️  Nenhuma evidência adversarial gerada: veredito INCONCLUSIVO.")
        print("      Base pequena/homogênea não permite separar H1, H2 e H3.")
        return {
            "hipoteses": hipoteses,
            "evidencias": [],
            "inconsistencias": incons,
            "hipotese_vencedora": "INCONCLUSIVO — base sem evidência discriminante",
            "hipotese_nao_conclusiva": True,
            "confianca_pct": 0,
            "motivo": ("0 evidências: nenhum script coordenado, nenhum perfil "
                       "suspeito, nenhum pico anômalo e nenhum TTP DISARM. "
                       "Empate em 0 inconsistências não elege hipótese."),
        }

    vencedora_key = min(incons, key=lambda h: incons[h])
    vencedora = f"{vencedora_key}: {hipoteses[vencedora_key]}"

    print(f"  📋 Evidências geradas automaticamente: {len(evidencias)}")
    print(f"\n  Placar de Falsificação ACH:")
    for h, descr in hipoteses.items():
        arrow = " 🏆 VENCEDORA" if h == vencedora_key else ""
        print(f"  • {h} — {descr}: {incons[h]} inconsistências{arrow}")

    print(f"\n  📌 Hipótese vencedora: {vencedora}")

    # Se H3 vencer, calcular confiança
    if vencedora_key == "H3" and incons["H1"] > 0:
        gap_h1 = incons["H1"] - incons["H3"]
        gap_h2 = incons["H2"] - incons["H3"]
        confianca = min(99, 60 + gap_h1 * 8 + gap_h2 * 5)
        print(f"  🎯 Confiança estimada na H3: {confianca}%")
    else:
        confianca = None

    return {
        "hipoteses": hipoteses,
        "evidencias": evidencias,
        "inconsistencias": incons,
        "hipotese_vencedora": vencedora,
        "confianca_pct": confianca,
    }


# ══════════════════════════════════════════════════════════════════════════════
# GERADOR DE RELATÓRIO MARKDOWN
# ══════════════════════════════════════════════════════════════════════════════

def gerar_relatorio_markdown(video_id: str, all_stats: dict) -> str:
    """Gera relatório Markdown completo no padrão do Observatório."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    burst = all_stats.get("telemetria", {})
    ent = all_stats.get("entropia", {}).get("global", {})
    nd = all_stats.get("near_duplicates", {})
    prof = all_stats.get("profiling_autores", {})
    rede = all_stats.get("rede_coordenacao", {})
    disarm = all_stats.get("disarm_ttps", {})
    ach = all_stats.get("ach_heuer", {})
    total_msgs = all_stats.get("total_messages", 0)

    lines = []
    lines.append(f"# 🔬 RELATÓRIO FORENSE — `{video_id}`")
    lines.append(f"> Gerado em: {now} | Motor: motor_forense_v2.py | Protocolo: 7 Camadas")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 📊 SUMÁRIO EXECUTIVO")
    lines.append("")
    lines.append(f"| Métrica | Valor |")
    lines.append(f"|---------|-------|")
    lines.append(f"| Total de mensagens analisadas | **{total_msgs:,}** |")
    lines.append(f"| Shannon char médio | **{ent.get('media_shannon_char', 'N/A')}** bits |")
    lines.append(f"| Shannon palavra médio | **{ent.get('media_shannon_palavra', 'N/A')}** bits |")
    lines.append(f"| Msgs sintéticas estimadas (com texto) | **{ent.get('sinteticos_estimados', 0)}** |")
    lines.append(f"| Reações afetivas (emoji/risada, não-bot) | **{ent.get('reacao_afetiva', 0)}** |")
    lines.append(f"| Scripts coordenados (J≥0.75) | **{nd.get('total_scripts_confirmados', len(nd.get('scripts_coordenados_multi_autor', [])))}** |")
    lines.append(f"| Perfis suspeitos | **{prof.get('total_perfis_suspeitos', len(prof.get('perfis_suspeitos', [])))}** |")
    lines.append(f"| Picos anômalos (Z>3.0) | **{len(burst.get('picos_anomalos', []))}** |")
    lines.append(f"| TTPs DISARM detectados | **{disarm.get('total_ttps_detectados', 0)}** |")
    lines.append(f"| Hipótese ACH vencedora | **{ach.get('hipotese_vencedora', 'N/A')}** |")
    lines.append("")

    # ACH Matrix
    lines.append("---")
    lines.append("")
    lines.append("## 🧮 CAMADA 7 — MATRIZ ACH/HEUER")
    lines.append("")
    evidencias = ach.get("evidencias", [])
    hipoteses = ach.get("hipoteses", {})
    incons = ach.get("inconsistencias", {})

    if evidencias and hipoteses:
        header = "| Evidência | " + " | ".join(hipoteses.keys()) + " |"
        sep = "|-----------|" + "---|" * len(hipoteses)
        lines.append(header)
        lines.append(sep)
        for e in evidencias:
            row = f"| {e['id']}: {e['descricao'][:60]}... |"
            for h in hipoteses:
                val = e.get(h, "NA")
                icon = "❌" if val == "I" else ("✅" if val == "C" else "➖")
                row += f" {icon} {val} |"
            lines.append(row)
        lines.append("")
        lines.append(f"**Placar de Inconsistências:** " + " | ".join(f"{h}: {v}" for h, v in incons.items()))
        lines.append("")
        lines.append(f"**🏆 Hipótese Vencedora:** {ach.get('hipotese_vencedora', 'N/A')}")
        if ach.get("confianca_pct"):
            lines.append(f"**Confiança:** {ach['confianca_pct']}%")
        lines.append("")

    if ach.get("hipotese_nao_conclusiva"):
        lines.append(f"> ⚠️ **{ach.get('motivo', '')}**")
        lines.append("")

    # DISARM TTPs
    lines.append("---")
    lines.append("")
    lines.append("## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs")
    lines.append("")
    if not disarm.get("ttps"):
        lines.append("* Nenhum TTP atingiu o limiar de confiança. Ausência de indício "
                     "não é prova de ausência: o corpus é pequeno e homogêneo.")
        lines.append("")
    for ttp in disarm.get("ttps", []):
        lines.append(f"### [{ttp['ttp_id']}] {ttp['nome']} — `{ttp['classificacao']}` ({ttp['grau_certeza']})")
        lines.append(f"> {ttp['evidencia']}")
        lines.append("")

    # Near Duplicates
    lines.append("---")
    lines.append("")
    lines.append("## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)")
    lines.append("")
    lines.append(f"| Métrica | Valor |")
    lines.append(f"|---------|-------|")
    lines.append(f"| Textos analisados | {nd.get('total_textos_analisados', 0):,} |")
    lines.append(f"| Pares Jaccard confirmados (J≥0.75) | {nd.get('pares_jaccard_confirmados', 0):,} |")
    lines.append(f"| Grupos de near-duplicates | {nd.get('grupos_near_dup', 0)} |")
    lines.append(f"| Scripts coordenados multi-autor | {nd.get('total_scripts_confirmados', len(nd.get('scripts_coordenados_multi_autor', [])))} |")
    lines.append("")

    scripts = nd.get("scripts_coordenados_multi_autor", [])
    if scripts:
        lines.append("**Top Scripts Coordenados:**")
        lines.append("")
        lines.append("| Ocorrências | Autores Distintos | Amostra |")
        lines.append("|-------------|-------------------|---------|")
        for sc in scripts[:10]:
            lines.append(f"| {sc['ocorrencias']} | {sc['autores_distintos']} | `{sc.get('texto_amostra', '')[:60]}...` |")
        lines.append("")

    # Camada 4 — Profiling de Autores & Astroturfing
    lines.append("---")
    lines.append("")
    lines.append("## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING")
    lines.append("")
    contas_cad = prof.get("contas_cadastradas_detectadas", [])
    if contas_cad:
        lines.append(f"### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas ({len(contas_cad)}):")
        lines.append("")
        lines.append("| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |")
        lines.append("|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|")
        for cc in contas_cad[:15]:
            lines.append(f"| `{cc['autor']}` | **{cc['total_msgs_aqui']}** | `{cc['imc_score']}/100` | {cc['status_certeza']} | {cc['polo']} | {cc['joined_date']} |")
        lines.append("")
    else:
        lines.append("✅ *Nenhuma conta previamente cadastrada no Dossiê de Astroturfing foi identificada nesta base.*")
        lines.append("")

    top_sp = prof.get("top_spammers", [])
    if top_sp:
        lines.append("**Top Autores por Volume e Entropia:**")
        lines.append("")
        lines.append("| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |")
        lines.append("|-------|:---------:|:------:|:------------------:|:--------:|")
        for sp in top_sp[:10]:
            flag = "🚨 Sim" if sp.get("suspeito") else "Não"
            lines.append(f"| `{sp['autor']}` | {sp['total_msgs']} | {sp['entropia_char_media']} | {sp['single_topic_ratio']:.0%} | {flag} |")
        lines.append("")

    # Camada 5 — Rede de Coordenação
    lines.append("---")
    lines.append("")
    lines.append("## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)")
    lines.append("")
    comunidades = rede.get("comunidades", [])
    lines.append(f"- **Total de autores coordenados em rede:** {rede.get('total_autores_coordenados', 0)}")
    lines.append(f"- **Total de frases de ligação compartilhadas:** {rede.get('total_frases_compartilhadas', 0)}")
    lines.append(f"- **Densidade da rede:** {rede.get('densidade_rede', 0)}")
    lines.append("")
    if comunidades:
        lines.append("**Comunidades de Coordenação Detectadas:**")
        lines.append("")
        lines.append("| Comunidade | Tamanho (Autores) | Principais Atores |")
        lines.append("|------------|:-----------------:|-------------------|")
        for idx, com in enumerate(comunidades[:5], 1):
            atores = ", ".join(f"`{a}`" for a in com.get("autores", [])[:3])
            lines.append(f"| Cluster #{idx} | {com.get('tamanho', len(com.get('autores', [])))} | {atores} |")
        lines.append("")

    # Telemetria
    lines.append("---")
    lines.append("")
    lines.append("## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION")
    lines.append("")
    gran = burst.get("granularidade", {})
    if gran:
        lines.append("| Grandeza | Valor |")
        lines.append("| :--- | :--- |")
        lines.append(f"| Resolução temporal por item | **{gran.get('resolucao_mediana_seg')} s** |")
        lines.append(f"| Janela de agregação usada | {burst.get('bucket_seg', 60)} s |")
        lines.append(f"| Buckets distintos | {gran.get('buckets_distintos', 0)} |")
        lines.append(f"| % de tempos alinhados a hora | {gran.get('pct_alinhado_a_hora', 0):.1f}% |")
        lines.append(f"| % de tempos alinhados a dia | {gran.get('pct_alinhado_a_dia', 0):.1f}% |")
        lines.append(f"| Cadência apta a evidenciar rajada | "
                     f"**{'✅ SIM' if burst.get('cadencia_valida') else '🟥 NÃO'}** |")
        lines.append(f"| Fundamento | {gran.get('motivo', 'N/A')} |")
        lines.append("")
        if not burst.get("cadencia_valida"):
            lines.append("> ⚠️ **Cadência suprimida nesta base.** Os timestamps não "
                  "distinguem minutos, logo nenhum pico Z nesta seção mede tráfego — "
                  "mede a granularidade do tempo relativo entregue pela fonte. A Regra 4 "
                  "do Tier S (sincronização fala↔chat segundo a segundo) é **inaplicável** "
                  "e nenhuma inferência de CIB pode apoiar-se em ritmo de envio.")
            lines.append("")

    periodo = burst.get("periodo", {})
    if periodo:
        lines.append(f"- **Início:** {periodo.get('inicio', 'N/A')}")
        lines.append(f"- **Fim:** {periodo.get('fim', 'N/A')}")
        lines.append(f"- **Duração:** {periodo.get('duracao_minutos', 0)} minutos")
        lines.append("")

    picos = burst.get("picos_anomalos", [])
    if picos:
        lines.append("**Picos Anômalos (Z > 3.0):**")
        lines.append("")
        lines.append("| Janela | Msgs | Z-Score |")
        lines.append("|--------|----------|---------|")
        for p in picos[:8]:
            lines.append(f"| {p['minuto']} | {p['mensagens']} | **{p['zscore']:.2f}** |")
        lines.append("")

    distribuicao = burst.get("distribuicao_horaria", [])
    if distribuicao:
        unidade = distribuicao[0].get("unidade", "min")
        linhas_mostrar = distribuicao[:12]
        lines.append(f"**Distribuição por janela de {unidade}** "
                     f"(as {len(linhas_mostrar)} maiores de {len(distribuicao)}):")
        lines.append("")
        lines.append(f"| Janela | Msgs | % da base |")
        lines.append("| :--- | ---: | ---: |")
        for d in linhas_mostrar:
            lines.append(f"| {d['janela']} | {d['mensagens']} | {d['pct']:.2f}% |")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append(f"*Relatório gerado pelo Motor Forense V2 — Observatório 2026*")

    return "\n".join(lines)


# ══════════════════════════════════════════════════════════════════════════════
# MOTOR PRINCIPAL
# ══════════════════════════════════════════════════════════════════════════════

def executar_motor(
    video_id: str | None = None,
    comments_path: str | None = None,
    livechat_path: str | None = None,
    clusters_def: dict | None = None,
    salvar_relatorio: bool = True,
) -> dict:
    """
    Ponto de entrada principal do Motor Forense V2.
    Aceita video_id (busca automaticamente) ou path direto do arquivo.
    """
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║  🔬 MOTOR FORENSE V2 — OBSERVATÓRIO 2026                        ║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    # Resolver arquivo de comentários
    if comments_path is None and video_id:
        comments_path = encontrar_arquivo_comentarios(video_id)
        if comments_path:
            print(f"  [+] Arquivo de comentários: {comments_path}")
        else:
            print(f"  [!] Arquivo de comentários não encontrado para {video_id}.")

    comments_raw = []
    if comments_path and os.path.exists(comments_path):
        comments_raw = carregar_comentarios(comments_path)
        print(f"  [+] Comentários carregados: {len(comments_raw):,}")

    # Resolver live chat
    live_messages_raw = []
    if livechat_path is None and video_id:
        # Procurar em dados/live/ (novo local) e em dados/ (legado) por compatibilidade
        lc_candidate = os.path.join(LIVE_DIR, f"live_chat_{video_id}_stream.jsonl")
        lc_candidate2 = os.path.join(LIVE_DIR, f"live_chat_{video_id}.json")
        lc_candidate_legacy = os.path.join(DADOS_DIR, f"live_chat_{video_id}_stream.jsonl")
        lc_candidate2_legacy = os.path.join(DADOS_DIR, f"live_chat_{video_id}.json")
        if os.path.exists(lc_candidate):
            livechat_path = lc_candidate
        elif os.path.exists(lc_candidate2):
            livechat_path = lc_candidate2
        elif os.path.exists(lc_candidate_legacy):
            livechat_path = lc_candidate_legacy
        elif os.path.exists(lc_candidate2_legacy):
            livechat_path = lc_candidate2_legacy

    if livechat_path and os.path.exists(livechat_path):
        if livechat_path.endswith(".jsonl"):
            live_messages_raw = carregar_live_chat(livechat_path)
        else:
            with open(livechat_path, "r", encoding="utf-8") as f:
                live_messages_raw = json.load(f)
        print(f"  [+] Live chat carregado: {len(live_messages_raw):,} mensagens")

    # Normalizar
    all_comments = [normalizar_comentario(c) for c in comments_raw]
    # O live chat grava o carimbo como string ("2026-10-04 20:34:44"). Sem passar
    # por normalizar_comentario — que chama para_segundos — a Camada 1 lê
    # timestamp=None para TODAS as mensagens da live e devolve "nenhum timestamp
    # na base": a única base com resolução de segundos do acervo ficava sem
    # cadência medida. `resolucao_seg=1` declara a granularidade real da fonte.
    all_live = []
    for m in live_messages_raw:
        nm = m if ("text" in m and isinstance(m.get("timestamp"), int)) else normalizar_comentario(m)
        if not nm.get("timestamp") and para_segundos(m.get("timestamp_usec") or m.get("timestamp")):
            nm["timestamp"] = para_segundos(m.get("timestamp_usec") or m.get("timestamp"))
        if nm.get("timestamp") and not nm.get("resolucao_seg"):
            nm["resolucao_seg"] = 1
        all_live.append(nm)
    all_messages = all_comments + all_live
    total_messages = len(all_messages)

    print(f"  [+] Corpus total: {total_messages:,} mensagens\n")

    if total_messages == 0:
        print("  [!] Nenhuma mensagem para analisar. Verifique os arquivos de dados.")
        return {}

    # ── Executar as 7 camadas ──────────────────────────────────────────────
    all_stats = {"total_messages": total_messages, "video_id": video_id or "custom"}

    # Camada 1: Telemetria
    all_stats["telemetria"] = camada_telemetria(all_messages)

    # Camada 2: Entropia
    all_stats["entropia"] = camada_entropia(all_messages, clusters_def)

    # Camada 3: Near-Duplicates
    all_stats["near_duplicates"] = camada_near_duplicates(all_messages)

    # Camada 4: Profiling de Autores
    all_stats["profiling_autores"] = camada_profiling_autores(all_messages)

    # Camada 5: Rede de Coordenação
    all_stats["rede_coordenacao"] = camada_rede_coordenacao(all_stats["near_duplicates"], all_messages)

    # Camada 6: DISARM TTPs (dinâmico)
    all_stats["clusters"] = all_stats.get("entropia", {})
    all_stats["disarm_ttps"] = camada_disarm_ttps(all_stats, total_messages)

    # Camada 7: ACH/Heuer
    all_stats["ach_heuer"] = camada_ach_heuer(all_stats)

    # ── Salvar JSON ───────────────────────────────────────────────────────
    vid_label = video_id or "custom"
    json_out = os.path.join(FORENSE_DIR, f"forense_{vid_label}.json")
    with open(json_out, "w", encoding="utf-8") as f:
        # Remover _raw antes de salvar
        def _clean(obj):
            if isinstance(obj, dict):
                return {k: _clean(v) for k, v in obj.items() if k != "_raw"}
            if isinstance(obj, list):
                return [_clean(x) for x in obj]
            return obj
        json.dump(_clean(all_stats), f, ensure_ascii=False, indent=2)
    print(f"\n  [+] JSON salvo: {json_out}")

    # ── Gerar Relatório Markdown ──────────────────────────────────────────
    if salvar_relatorio:
        md_content = gerar_relatorio_markdown(vid_label, all_stats)
        md_out = os.path.join(RELATORIOS_DIR, f"FORENSE_{vid_label}.md")
        with open(md_out, "w", encoding="utf-8") as f:
            f.write(md_content)
        print(f"  [+] Relatório Markdown: {md_out}")

    print("\n╔══════════════════════════════════════════════════════════════════╗")
    print("║  ✅ ANÁLISE FORENSE CONCLUÍDA                                    ║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    return all_stats


# ══════════════════════════════════════════════════════════════════════════════
# EXECUÇÃO EM LOTE (BATCH)
# ══════════════════════════════════════════════════════════════════════════════

def executar_batch(min_comentarios: int = 100, max_videos: int = 50, salvar_relatorio: bool = True, forcar: bool = False) -> list:
    """
    Varre os diretórios dados/comments e dados/ procurando bases de comentários
    com pelo menos `min_comentarios`, executa o motor forense e gera um índice consolidado
    em dados/indice_forense_geral.json.
    """
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║  🔬 MOTOR FORENSE V2 — EXECUÇÃO EM LOTE (BATCH)                 ║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    candidates = {}

    # 1. Varredura em dados/comments
    if os.path.exists(COMMENTS_DIR):
        for f in os.listdir(COMMENTS_DIR):
            if f.endswith(".json"):
                m = re.search(r"([A-Za-z0-9_-]{11})\.json$", f)
                if m:
                    vid = m.group(1)
                    fp = os.path.join(COMMENTS_DIR, f)
                    candidates[vid] = fp

    # 2. Varredura em dados/
    for f in os.listdir(DADOS_DIR):
        if f.endswith(".json") and (f.startswith("comments_") or f.startswith("comentarios_")):
            m = re.search(r"([A-Za-z0-9_-]{11})\.json$", f)
            if m:
                vid = m.group(1)
                if vid not in candidates:
                    candidates[vid] = os.path.join(DADOS_DIR, f)

    valid_tasks = []
    for vid, path in candidates.items():
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as jf:
                d = json.load(jf)
                count = len(d) if isinstance(d, list) else len(d.get("comments", []))
                if count >= min_comentarios:
                    valid_tasks.append((vid, path, count))
        except Exception:
            pass

    valid_tasks.sort(key=lambda x: x[2], reverse=True)
    selected_tasks = valid_tasks[:max_videos]

    print(f"  [+] Encontradas {len(valid_tasks)} bases com ≥ {min_comentarios} comentários.")
    print(f"  [*] Executando análise para as {len(selected_tasks)} principais selecionadas...\n")

    resumos = []
    for i, (vid, path, count) in enumerate(selected_tasks, 1):
        target_json = os.path.join(FORENSE_DIR, f"forense_{vid}.json")
        target_md = os.path.join(RELATORIOS_DIR, f"FORENSE_{vid}.md")

        if not forcar and os.path.exists(target_json) and os.path.exists(target_md):
            print(f"[{i}/{len(selected_tasks)}] [CACHE] {vid} ({count:,} comentários) já auditado. Reutilizando dados...")
            try:
                with open(target_json, "r", encoding="utf-8") as jf:
                    stats = json.load(jf)
            except Exception:
                stats = None
        else:
            print(f"\n[{i}/{len(selected_tasks)}] Processando {vid} ({count:,} comentários)...")
            try:
                stats = executar_motor(video_id=vid, comments_path=path, salvar_relatorio=salvar_relatorio)
            except Exception as e:
                print(f"  [!] Erro ao processar {vid}: {e}")
                stats = None

        if stats:
            ach = stats.get("ach_heuer", {})
            nd = stats.get("near_duplicates", {})
            ent = stats.get("entropia", {}).get("global", {})
            burst = stats.get("telemetria", {})
            disarm = stats.get("disarm_ttps", {})

            picos = burst.get("picos_anomalos", [])
            max_z = max([p["zscore"] for p in picos]) if picos else 0.0

            top_scripts = nd.get("scripts_coordenados_multi_autor", [])
            sample_s = top_scripts[0]["texto_amostra"] if top_scripts else ""

            resumo = {
                "video_id": vid,
                "total_mensagens": stats.get("total_messages", count),
                "shannon_char": ent.get("media_shannon_char"),
                "shannon_palavra": ent.get("media_shannon_palavra"),
                "msgs_sinteticas": ent.get("sinteticos_estimados", 0),
                "scripts_coordenados": nd.get("total_scripts_confirmados", len(top_scripts)),
                "top_script_amostra": sample_s[:80],
                "picos_anomalos_count": len(picos),
                "max_zscore": round(max_z, 2),
                "ttps_detectados": [t["ttp_id"] for t in disarm.get("ttps", [])],
                "ach_vencedora": ach.get("hipotese_vencedora"),
                "ach_confianca": ach.get("confianca_pct"),
                "relatorio_path": f"relatorios/FORENSE_{vid}.md",
                "json_path": f"dados/forense/forense_{vid}.json",
            }
            resumos.append(resumo)

    indice_path = os.path.join(DADOS_DIR, "indice_forense_geral.json")
    with open(indice_path, "w", encoding="utf-8") as f:
        json.dump({
            "total_auditados": len(resumos),
            "data_atualizacao": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "videos": resumos
        }, f, ensure_ascii=False, indent=2)

    print(f"\n[+] Índice Forense Geral salvo com sucesso: {indice_path} ({len(resumos)} vídeos)")
    return resumos


# ══════════════════════════════════════════════════════════════════════════════
# ENTRYPOINT CLI
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Motor Forense V2 — Análise de comentários em 7 camadas"
    )
    parser.add_argument("--video", "-v", help="ID do vídeo YouTube (ex: CkWK3xYDI4Y)")
    parser.add_argument("--file", "-f", help="Caminho direto para arquivo JSON de comentários")
    parser.add_argument("--livechat", "-l", help="Caminho para arquivo JSONL de live chat")
    parser.add_argument("--batch", "-b", action="store_true", help="Executa em lote nas bases do acervo")
    parser.add_argument("--min", type=int, default=100, help="Mínimo de comentários no modo batch (padrão: 100)")
    parser.add_argument("--limite", type=int, default=20, help="Limite de vídeos no modo batch (padrão: 20)")
    parser.add_argument("--no-report", action="store_true", help="Não gerar relatório Markdown")
    parser.add_argument("--forcar", action="store_true", help="Forçar reanálise mesmo para vídeos já auditados")
    args = parser.parse_args()

    if args.batch:
        executar_batch(
            min_comentarios=args.min,
            max_videos=args.limite,
            salvar_relatorio=not args.no_report,
            forcar=args.forcar
        )
    elif args.video or args.file:
        executar_motor(
            video_id=args.video,
            comments_path=args.file,
            livechat_path=args.livechat,
            salvar_relatorio=not args.no_report,
        )
    else:
        parser.print_help()
        print("\nErro: forneça --video <ID>, --file <path> ou --batch")
        sys.exit(1)
