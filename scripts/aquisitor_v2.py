#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  📡 AQUISITOR DE DADOS V2 — OBSERVATÓRIO 2026                              ║
║  Pipeline robusto de coleta, deduplicação e enriquecimento de dados        ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Funcionalidades:                                                            ║
║  • Retry com backoff exponencial (3 tentativas: 5/15/45s)                  ║
║  • Resolução unificada de paths (dados/, dados/comments/, comentarios_*)   ║
║  • Verificação de completude (coletados vs comment_count do vídeo)         ║
║  • Suporte a cookies para age-restricted / members-only                    ║
║  • Coleta de live chat com parser de timestamp UTC→BRT                     ║
║  • Metadados enriquecidos (engagement rate, upload_date, etc.)             ║
║  • Deduplicação inteligente ao mesclar datasets                            ║
║  • Flag --force para forçar re-download ignorando cache                    ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  USO:                                                                        ║
║    python aquisitor_v2.py <URL_ou_ID>                                       ║
║    python aquisitor_v2.py <URL> --force                                     ║
║    python aquisitor_v2.py <URL> --cookies cookies.txt                       ║
║    python aquisitor_v2.py <URL> --live-chat                                 ║
║    python aquisitor_v2.py <URL> --analisar   (coleta + análise forense)    ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import sys
import os
import json
import time
import re
import argparse
from datetime import datetime, timezone, timedelta
from collections import Counter

# ─── Forçar UTF-8 no Windows ──────────────────────────────────────────────────
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

# ─── Caminhos base ────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
DADOS_DIR = os.path.join(BASE_DIR, "dados")
COMMENTS_DIR = os.path.join(BASE_DIR, "dados", "comments")
META_DIR = os.path.join(BASE_DIR, "dados", "meta")
LIVE_DIR = os.path.join(BASE_DIR, "dados", "live")
TRANSCRIPTS_DIR = os.path.join(BASE_DIR, "dados", "transcripts")

for _d in [DADOS_DIR, COMMENTS_DIR, META_DIR, LIVE_DIR, TRANSCRIPTS_DIR]:
    os.makedirs(_d, exist_ok=True)

# ─── Fuso BRT (UTC-3) ─────────────────────────────────────────────────────────
BRT = timezone(timedelta(hours=-3))


# ══════════════════════════════════════════════════════════════════════════════
# UTILITÁRIOS
# ══════════════════════════════════════════════════════════════════════════════

def extrair_video_id(url_ou_id: str) -> str:
    """Extrai o ID de 11 caracteres de qualquer formato de URL YouTube."""
    url_ou_id = url_ou_id.strip()
    # youtu.be/XXXXXXXXXXX
    m = re.search(r"youtu\.be/([A-Za-z0-9_-]{11})", url_ou_id)
    if m:
        return m.group(1)
    # watch?v=XXXXXXXXXXX ou ?v=XXXXXXXXXXX
    m = re.search(r"[?&]v=([A-Za-z0-9_-]{11})", url_ou_id)
    if m:
        return m.group(1)
    # shorts/XXXXXXXXXXX ou embed/XXXXXXXXXXX ou live/XXXXXXXXXXX
    m = re.search(r"(?:shorts|embed|live)/([A-Za-z0-9_-]{11})", url_ou_id)
    if m:
        return m.group(1)
    # ID puro de 11 chars
    if re.match(r"^[A-Za-z0-9_-]{11}$", url_ou_id):
        return url_ou_id
    raise ValueError(f"Não foi possível extrair o ID do vídeo de: {url_ou_id}")


def encontrar_cache(video_id: str) -> str | None:
    """Procura arquivo de comentários em todos os locais conhecidos."""
    candidatos = [
        os.path.join(COMMENTS_DIR, f"comments_{video_id}.json"),
        os.path.join(COMMENTS_DIR, f"comentarios_{video_id}.json"),
        os.path.join(DADOS_DIR, f"comments_{video_id}.json"),
        os.path.join(DADOS_DIR, f"comentarios_{video_id}.json"),
    ]
    for p in candidatos:
        if os.path.exists(p):
            return p
    return None


def contar_comentarios_cache(video_id: str) -> int:
    """Conta quantos comentários já estão em cache."""
    path = encontrar_cache(video_id)
    if not path:
        return 0
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            return len(data)
        if isinstance(data, dict):
            return len(data.get("comments", []))
    except Exception:
        pass
    return 0


# ─── Tempo relativo do YouTube → intervalo (bracket) ──────────────────────────
#
# O InnerTube NUNCA entrega o instante exato de um comentário: entrega uma
# string relativa (`commentEntityPayload.properties.publishedTime`, ex.:
# "34 minutes ago") e, a partir dela, o yt-dlp deriva um epoch pontual que
# aparenta precisão de segundos mas não tem nenhuma. O schema abaixo preserva
# a string original e a converte no que ela realmente é: um intervalo
# [ts_min, ts_max] com resolução declarada.
#
# Convenção do YouTube: "N minutes ago" significa >= N e < N+1 unidades no
# instante da coleta, logo ts in (cap - (N+1)u, cap - N*u].

_UNIT_SECONDS = {
    "second": 1, "seconds": 1, "segundo": 1, "segundos": 1,
    "minute": 60, "minutes": 60, "min": 60, "minuto": 60, "minutos": 60,
    "hour": 3600, "hours": 3600, "hr": 3600, "hrs": 3600,
    "hora": 3600, "horas": 3600,
    "day": 86400, "days": 86400, "dia": 86400, "dias": 86400,
    "week": 604800, "weeks": 604800, "semana": 604800, "semanas": 604800,
    "month": 2592000, "months": 2592000, "mes": 2592000,
    "mês": 2592000, "meses": 2592000,
    "year": 31536000, "years": 31536000, "ano": 31536000, "anos": 31536000,
}

_REL_RE = re.compile(
    r"(\d+)\s*(seconds?|secs?|minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?"
    r"|segundos?|minutos?|horas?|dias?|semanas?|meses?|mês|anos?)\s*(?:ago|atrás|atras|back)?",
    re.IGNORECASE,
)

# "Yesterday / Ontem / Today / Hoje" não têm contagem, mas delimitam o dia.
_DAY_WORDS = {
    "today": 0.0, "hoje": 0.0,
    "yesterday": 1.0, "ontem": 1.0,
}


def interpretar_tempo_relativo(texto: str | None, capturado_em: int) -> dict | None:
    """Converte '34 minutes ago' / 'há 2 dias' no intervalo real do comentário.

    Retorna None quando o texto não é interpretável (ex.: data absoluta),
    deixando o chamador decidir a política de fallback.
    """
    if not texto:
        return None
    limpo = re.sub(r"\(edited\)|editado|\(modificado\)", "", str(texto), flags=re.I).strip()
    low = limpo.lower()

    m = _REL_RE.search(limpo)
    if m:
        n = int(m.group(1))
        unidade = re.sub(r"[^a-zâê]", "", m.group(2).lower())
        u = _UNIT_SECONDS.get(unidade)
        if u is None:  # "month"/"mes" com acento removido já cobre; guarda-chuva
            for k, v in _UNIT_SECONDS.items():
                if k.startswith(unidade[:3]):
                    u = v
                    break
        if u is None:
            return None
        ts_max = capturado_em - n * u
        ts_min = capturado_em - (n + 1) * u
        resolucao = u
    else:
        dia = next((d for w, d in _DAY_WORDS.items() if w in low), None)
        if dia is None:
            return None
        # "Yesterday": entre a meia-noite de ontem e a de hoje (relativa ao cap em UTC-3)
        base = (capturado_em // 86400) * 86400
        ts_max = base - int(dia) * 86400 + 86400
        ts_min = ts_max - 86400
        resolucao = 86400

    return {
        "tempo_relativo": limpo,
        "capturado_em": capturado_em,
        "ts_min": ts_min,
        "ts_max": ts_max,
        "timestamp": (ts_min + ts_max) // 2,
        "resolucao_seg": resolucao,
        "editado": bool(re.search(r"\(edited\)|editado", str(texto), re.I)),
    }


def normalizar_comentario(raw: dict, capturado_em: int | None = None) -> dict:
    """Converte um comentário raw (yt-dlp ou API) para schema interno padrão.

    Preserva SEMPRE a string relativa original e o instante da coleta, para que
    a resolução temporal real do dado fique auditável em camadas posteriores.
    """
    capturado_em = int(capturado_em or time.time())

    # Campos text
    text = raw.get("text") or raw.get("message") or raw.get("body") or raw.get("content") or ""
    author = raw.get("author") or raw.get("author_name") or raw.get("user") or ""
    if not author and isinstance(raw.get("commenter"), dict):
        author = raw["commenter"].get("displayName", "")
    author_id = raw.get("author_id") or ""
    likes = raw.get("like_count") or raw.get("likes") or 0
    try:
        likes = int(likes)
    except Exception:
        likes = 0
    ts = raw.get("timestamp") or raw.get("time_in_seconds")
    parent_id = raw.get("parent") or raw.get("parent_id")
    comment_id = raw.get("id") or raw.get("comment_id")

    time_text = raw.get("_time_text") or raw.get("tempo_relativo") or raw.get("publishedTimeText")
    bracket = interpretar_tempo_relativo(time_text, capturado_em)

    item = {
        "id": comment_id,
        "author": str(author)[:200] if author else "",
        "author_id": str(author_id)[:100] if author_id else "",
        "text": str(text)[:2000] if text else "",
        "likes": likes,
        "timestamp": ts,
        "parent_id": parent_id,
        "is_reply": bool(parent_id),
        "is_pinned": bool(raw.get("is_pinned")),
        "author_is_uploader": raw.get("author_is_uploader"),
        "author_is_verified": raw.get("author_is_verified"),
        "tempo_relativo": (str(time_text) if time_text else None),
        "capturado_em": capturado_em,
    }

    if bracket:
        item.update({
            "timestamp": bracket["timestamp"],
            "ts_min": bracket["ts_min"],
            "ts_max": bracket["ts_max"],
            "resolucao_seg": bracket["resolucao_seg"],
            "editado": bracket["editado"],
            "origem_timestampo": "bracket_tempo_relativo",
        })
    else:
        # Sem texto interpretável: o epoch herdado (se houver) não tem resolução
        # conhecida — marcamos como dia para o motor se recusar a alegar cadência.
        item.update({
            "ts_min": None,
            "ts_max": None,
            "resolucao_seg": None,
            "editado": None,
            "origem_timestampo": "desconhecida",
        })
    return item


def refinar_por_intersecao(antigo: dict, novo: dict) -> dict:
    """Interseção de brackets entre duas coletas do mesmo comentário.

    Uma segunda coleta N dias depois apaga dias inteiros de incerteza:
    "2 days ago" (coleta A) ∩ "4 days ago" (coleta B) deixa o comentário com
    resolução de 1 dia em vez de 2. O campo `snapshots` mantém o histórico.
    """
    merged = dict(novo)
    a_min, a_max = antigo.get("ts_min"), antigo.get("ts_max")
    b_min, b_max = novo.get("ts_min"), novo.get("ts_max")

    if None not in (a_min, a_max, b_min, b_max):
        lo, hi = max(a_min, b_min), min(a_max, b_max)
        if lo >= hi:  # discordância (ex.: edição do comentário): fica o mais novo
            lo, hi = b_min, b_max
        merged["ts_min"], merged["ts_max"] = lo, hi
        merged["timestamp"] = (lo + hi) // 2
        merged["resolucao_seg"] = hi - lo
        merged["origem_timestampo"] = "intersecao_de_snapshots"
    elif antigo.get("resolucao_seg") and not merged.get("resolucao_seg"):
        for k in ("ts_min", "ts_max", "timestamp", "resolucao_seg",
                  "tempo_relativo", "capturado_em", "origem_timestampo"):
            merged[k] = antigo.get(k)

    historico = list(antigo.get("snapshots") or [])
    historico.append({
        "capturado_em": antigo.get("capturado_em"),
        "tempo_relativo": antigo.get("tempo_relativo"),
    })
    historico.append({"capturado_em": novo.get("capturado_em"),
                      "tempo_relativo": novo.get("tempo_relativo")})
    merged["snapshots"] = [h for h in historico if h.get("capturado_em")]
    return merged


def mesclar_snapshots(existing: list, fresh: list) -> tuple[list, dict]:
    """Mescla uma nova coleta ao arquivo existente, apertando os brackets."""
    por_id = {}
    pos_sem_id = []
    for c in existing:
        cid = c.get("id")
        if cid:
            por_id[cid] = c
        else:
            pos_sem_id.append(c)

    stats = {"novos": 0, "atualizados": 0, "preservados": len(existing)}
    out = []
    vistos = set()
    for c in fresh:
        cid = c.get("id")
        if cid and cid in por_id:
            out.append(refinar_por_intersecao(por_id[cid], c))
            vistos.add(cid)
            stats["atualizados"] += 1
        else:
            out.append(c)
            if cid:
                vistos.add(cid)
            stats["novos"] += 1
    for cid, c in por_id.items():
        if cid not in vistos:
            out.append(c)  # não retornado nesta coleta: mantém o que já se sabia
    return out + pos_sem_id, stats



def deduplicar_comentarios(comments: list) -> list:
    """Remove duplicatas por ID ou por (author, text) par."""
    seen_ids = set()
    seen_pairs = set()
    unique = []
    for c in comments:
        cid = c.get("id")
        pair = (c.get("author", "")[:50], c.get("text", "")[:100])
        if cid and cid in seen_ids:
            continue
        if pair in seen_pairs:
            continue
        if cid:
            seen_ids.add(cid)
        seen_pairs.add(pair)
        unique.append(c)
    return unique


# ══════════════════════════════════════════════════════════════════════════════
# COLETOR YT-DLP COM RETRY E BACKOFF
# ══════════════════════════════════════════════════════════════════════════════

def coletar_com_ytdlp(
    video_id: str,
    cookies_path: str | None = None,
    max_comments: int = 100000,
    verbose: bool = True,
    comment_sort: str = "newest",
) -> dict | None:
    """
    Coleta metadados e comentários via yt-dlp.
    Retry automático com backoff exponencial (5s → 15s → 45s).

    `hl=en` é deliberado: o YouTube só entrega o tempo do comentário como texto
    relativo, e o parser de brackets abaixo reconoce as duas línguas — mas com
    `lang=en` a string vem no formato estável "N minutes ago", o que também
    vale para comentários redigidos em português (a língua do corpo não muda).
    """
    try:
        import yt_dlp
    except ImportError:
        print("  [!] yt-dlp não instalado. Execute: pip install yt-dlp")
        return None

    url = f"https://www.youtube.com/watch?v={video_id}"

    ydl_opts = {
        "getcomments": True,
        "extractor_args": {
            "youtube": {
                "max_comments": [str(max_comments)],
                "comment_sort": [comment_sort],
                "lang": ["en"],
            }
        },
        "skip_download": True,
        "quiet": not verbose,
        "no_warnings": not verbose,
    }

    if cookies_path and os.path.exists(cookies_path):
        ydl_opts["cookiefile"] = cookies_path
        if verbose:
            print(f"  [+] Usando cookies: {cookies_path}")

    max_retries = 3
    wait_times = [5, 15, 45]

    for attempt in range(max_retries):
        try:
            if verbose and attempt > 0:
                print(f"  [*] Tentativa {attempt+1}/{max_retries}...")
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
            return info
        except Exception as e:
            err_msg = str(e)
            if attempt < max_retries - 1:
                wait = wait_times[attempt]
                if verbose:
                    print(f"  [!] Erro (tentativa {attempt+1}): {err_msg[:80]}")
                    print(f"  [*] Aguardando {wait}s antes de nova tentativa...")
                time.sleep(wait)
            else:
                if verbose:
                    print(f"  [✗] Falha após {max_retries} tentativas: {err_msg[:100]}")
                return None

    return None


# ══════════════════════════════════════════════════════════════════════════════
# COLETOR DE LIVE CHAT
# ══════════════════════════════════════════════════════════════════════════════

def coletar_live_chat(
    video_id: str,
    cookies_path: str | None = None,
    output_path: str | None = None,
    verbose: bool = True,
) -> list:
    """
    Coleta o replay do live chat via yt-dlp.
    Parsea timestamps para BRT e salva em JSONL.
    """
    try:
        import yt_dlp
    except ImportError:
        print("  [!] yt-dlp não instalado.")
        return []

    url = f"https://www.youtube.com/watch?v={video_id}"

    if output_path is None:
        output_path = os.path.join(LIVE_DIR, f"live_chat_{video_id}_stream.jsonl")

    # Se já existe e tem conteúdo, oferecer para usar cache
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        if size > 1000:
            if verbose:
                print(f"  [+] Live chat já em cache ({size/1024:.0f} KB): {output_path}")
            # Carregar do cache
            messages = []
            with open(output_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        try:
                            messages.append(json.loads(line))
                        except Exception:
                            pass
            return messages

    if verbose:
        print(f"  [*] Coletando live chat replay de {video_id}...")

    ydl_opts = {
        "skip_download": True,
        "quiet": not verbose,
        "no_warnings": True,
        "writesubtitles": False,
    }

    if cookies_path and os.path.exists(cookies_path):
        ydl_opts["cookiefile"] = cookies_path

    messages = []
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)

        # Extrair live chat do campo subtitles/live_chat
        live_chat_data = info.get("live_chat", []) or []

        # Também tentar subtitles["live_chat"]
        if not live_chat_data:
            subs = info.get("subtitles", {}) or {}
            live_chat_data = subs.get("live_chat", [])

        if verbose:
            print(f"  [+] Mensagens de live chat encontradas: {len(live_chat_data)}")

        # Parsear e salvar
        with open(output_path, "w", encoding="utf-8") as f_out:
            for msg in live_chat_data:
                if not isinstance(msg, dict):
                    continue
                # Converter timestamp
                ts = msg.get("timestamp")
                ts_brt = None
                if ts:
                    try:
                        ts_int = int(float(ts))
                        dt_brt = datetime.fromtimestamp(ts_int, tz=BRT)
                        ts_brt = dt_brt.strftime("%Y-%m-%d %H:%M:%S BRT")
                    except Exception:
                        ts_brt = str(ts)

                record = {
                    "author": msg.get("author", msg.get("author_name", "")),
                    "message": msg.get("message", msg.get("text", "")),
                    "timestamp": ts,
                    "timestamp_brt": ts_brt,
                    "amount": msg.get("amount"),  # SuperChat
                    "type": msg.get("type", "chat"),
                }
                messages.append(record)
                f_out.write(json.dumps(record, ensure_ascii=False) + "\n")

        if verbose:
            print(f"  [+] Live chat salvo em: {output_path}")

    except Exception as e:
        if verbose:
            print(f"  [!] Erro ao coletar live chat: {e}")

    return messages


# ══════════════════════════════════════════════════════════════════════════════
# COLETOR DE TRANSCRIÇÃO
# ══════════════════════════════════════════════════════════════════════════════

def _tok(s: str) -> list:
    """Tokens minúsculos sem pontuação (marcadores `>>` não participam da comparação)."""
    return [t for t in (re.sub(r"[^\w]", "", w) for w in s.lower().split()) if t]


def _normalizar_texto_cue(texto: str) -> str:
    """Decodifica entidades, remove tags/estilos e isola o marcador de locutor `>>`."""
    import html as _html
    t = re.sub(r"<[^>]+>", " ", texto)
    t = re.sub(r"\{\\[^}]*\}", " ", t)
    t = _html.unescape(t)
    t = re.sub(r"^[🎤🎙]", "", t)
    t = re.sub(r">+", " >> ", t)
    return " ".join(t.split()).strip()


def parsear_vtt(raw: str) -> list:
    """Extrai fragmentos de um VTT como [(inicio_seg, texto), ...], com o tempo.

    A legenda automática do YouTube usa janela rolante: cada cue repete o rabo do
    anterior e acrescenta palavras novas. Aqui a sobreposição é cortada e a marcação de
    troca de locutor (`>>`) é preservada — é o único sinal de diarização que a
    legenda entrega. Nada nesta função descarta a marca de tempo: foi exatamente
    um `re.sub(r"\\d{2}:\\d{2}.*?\\n")` que, no passado, apagava todos os cues
    antes de salvar o arquivo.
    """
    corpo = re.sub(r"^WEBVTT.*?\n\n", "", raw, flags=re.DOTALL)
    corpo = re.sub(r"^(NOTE\b|Kind:|Language:).*?\n\n", "", corpo, flags=re.DOTALL | re.MULTILINE)
    cues = []
    buffer: list = []          # últimos tokens emitidos: a janela rolante repete mais de um cue
    for bloco in re.split(r"\n\s*\n", corpo):
        linhas = [l.strip() for l in bloco.splitlines() if l.strip()]
        if len(linhas) < 2:
            continue
        idx_timing = next((i for i, l in enumerate(linhas) if "-->" in l), None)
        if idx_timing is None:
            continue
        inicio = linhas[idx_timing].split("-->")[0].strip().split(" ")[0]
        m = re.match(r"(?:(\d+):)?(\d{1,2}):(\d{1,2})[.,](\d{3})", inicio)
        if not m:
            continue
        ini_seg = int(m.group(1) or 0) * 3600 + int(m.group(2)) * 60 + int(m.group(3))

        bruto = _normalizar_texto_cue(" ".join(linhas[idx_timing + 1:]))
        turnos = [p.strip() for p in re.split(r"\s>>\s|^>>\s*", bruto) if p.strip()]
        if not turnos:
            continue

        for i, turno in enumerate(turnos):
            palavras = turno.split()
            if i > 0:
                buffer = []  # virada de locutor: o rabinho do turno anterior não é repetição
            # corta a sobreposição com a cauda já emitida da janela rolante
            for k in range(min(len(buffer), len(palavras), 16), 0, -1):
                if _tok(" ".join(palavras[:k])) == buffer[-k:]:
                    palavras = palavras[k:]
                    break
            if not palavras:
                continue
            texto_final = " ".join(palavras)
            markers = ">> " * (i > 0)
            cues.append((ini_seg, markers + texto_final))
            buffer = (buffer + _tok(texto_final))[-16:]
    return cues


def montar_sentencas(frags: list, max_tokens: int = 90) -> list:
    """Monta sentenças ancoradas no instante em que a PRIMEIRA palavra foi falada.

    Cada fragmento do VTT entra com suas palavras novas (a sobreposição já foi cortada)
    e o tempo do próprio fragmento. Ao concatenar e resegmentar por pontuação, a
    sentença herda o tempo do seu primeiro token — o que é estritamente mais
    preciso do que estampar um bloco inteiro pelo tempo do primeiro cue do bloco.
    A quebra também é forçada no marcador `>>` (troca de locutor).
    """
    timeline = []  # (palavra, tempo, virada_de_locutor)
    for t, texto in frags:
        partes = texto.split(">>")
        for j, p in enumerate(partes):
            palavras = p.split()
            for k, w in enumerate(palavras):
                timeline.append((w, t, j > 0 and k == 0))
        # um fragmento que termina em marcador não deve deixar palavras órfãs

    sentencas = []
    atual, ini_atual, tam = [], None, 0

    def fechar():
        nonlocal atual, ini_atual
        if atual and ini_atual is not None:
            texto = " ".join(atual)
            texto = re.sub(r"\s+", " ", texto).strip()
            if texto:
                sentencas.append((ini_atual, texto))
        atual, ini_atual = [], None

    for palavra, t, virada in timeline:
        if virada and atual:
            fechar()
        if not atual:
            ini_atual = t
        atual.append(palavra)
        if palavra.rstrip().endswith((".", "?", "!", "…")) and len(atual) >= 2:
            fechar()
        elif len(atual) >= max_tokens:
            fechar()
    fechar()
    return sentencas


def hhmmss(seg: int) -> str:
    return f"{seg // 3600:02d}:{(seg % 3600) // 60:02d}:{seg % 60:02d}"


def gravar_transcricao(video_id: str, frags: list, verbose: bool = True) -> str:
    """Grava o trio de artefatos de transcrição a partir de fragmentos com tempo.

    transcript_<id>.txt      → texto corrido (compatibilidade com tudo que já lê isto)
    transcript_ts_<id>.txt   → um bloco de fala por linha: [hh:mm:ss] texto
    segments_ts_<id>.json    → fragmentos brutos do VTT, com o tempo de cada um
    """
    plain_path = os.path.join(TRANSCRIPTS_DIR, f"transcript_{video_id}.txt")
    ts_path = os.path.join(TRANSCRIPTS_DIR, f"transcript_ts_{video_id}.txt")
    seg_path = os.path.join(TRANSCRIPTS_DIR, f"segments_ts_{video_id}.json")

    blocos = montar_sentencas(frags)
    texto = " ".join(t for _, t in blocos)

    with open(plain_path, "w", encoding="utf-8") as f:
        f.write(texto)
    with open(ts_path, "w", encoding="utf-8") as f:
        f.write("\n".join(f"[{hhmmss(ini)}] {t}" for ini, t in blocos))
    with open(seg_path, "w", encoding="utf-8") as f:
        json.dump([{"start": ini, "timestamp": hhmmss(ini), "text": t} for ini, t in frags],
                  f, ensure_ascii=False, indent=1)

    if verbose:
        print(f"  [+] Transcrição: {len(frags):,} fragmentos → {len(blocos):,} blocos "
              f"de fala ancorados ({hhmmss(frags[-1][0]) if frags else '00:00:00'}) → {ts_path}")
    return texto


def reconstruir_de_vtt_local(video_id: str, verbose: bool = True) -> str:
    """Regera as variantes com timestamps a partir do VTT já em dados/subs/."""
    for ext in (f"{video_id}.pt.vtt", f"{video_id}.pt-orig.vtt",
                f"{video_id}.pt-BR.vtt", f"subs_{video_id}.pt.vtt"):
        p = os.path.join(DADOS_DIR, "subs", ext)
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                cues = parsear_vtt(f.read())
            if cues:
                if verbose:
                    print(f"  [+] Reconstruindo cues a partir de {os.path.basename(p)}")
                return gravar_transcricao(video_id, cues, verbose)
    return ""


def coletar_transcricao(video_id: str, force: bool = False, verbose: bool = True) -> str:
    """Coleta transcrição/legenda preservando SEMPRE os timestamps dos cues."""
    transcript_path = os.path.join(TRANSCRIPTS_DIR, f"transcript_{video_id}.txt")
    ts_path = os.path.join(TRANSCRIPTS_DIR, f"transcript_ts_{video_id}.txt")

    if not force and os.path.exists(transcript_path) and os.path.getsize(transcript_path) > 500:
        if verbose:
            print(f"  [+] Transcrição em cache: {transcript_path}")
        if not os.path.exists(ts_path):
            recuperado = reconstruir_de_vtt_local(video_id, verbose)
            if recuperado:
                with open(transcript_path, encoding="utf-8") as f:
                    return f.read()
            if verbose:
                print("  [!] Sem cues e sem VTT local: esta transcrição NÃO é "
                      "ancorável por timestamp. Rode com --force para rebaixar.")
        with open(transcript_path, encoding="utf-8") as f:
            return f.read()

    # Tentar youtube-transcript-api primeiro (o objeto traz .start/.duration)
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
        api = YouTubeTranscriptApi()
        transcript = api.fetch(video_id, languages=["pt", "pt-BR", "pt-br", "en"])
        cues = [(int(t.start), " ".join(str(t.text).split())) for t in transcript if t.text]
        if cues:
            return gravar_transcricao(video_id, cues, verbose)
    except Exception as e:
        if verbose:
            print(f"  [!] youtube-transcript-api falhou: {e}")

    # Fallback: yt-dlp subtitles
    try:
        import yt_dlp
        subs_dir = os.path.join(DADOS_DIR, "subs")
        os.makedirs(subs_dir, exist_ok=True)
        subs_path = os.path.join(subs_dir, video_id)
        ydl_opts = {
            "skip_download": True,
            "writeautomaticsub": True,
            "writesubtitles": True,
            "subtitleslangs": ["pt", "pt-BR", "en"],
            "subtitlesformat": "vtt",
            "outtmpl": subs_path,
            "quiet": True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.extract_info(f"https://www.youtube.com/watch?v={video_id}", download=True)
        for ext in [".pt.vtt", ".pt-BR.vtt", ".en.vtt"]:
            vtt_path = f"{subs_path}{ext}"
            if os.path.exists(vtt_path):
                with open(vtt_path, encoding="utf-8") as f:
                    cues = parsear_vtt(f.read())
                if cues:
                    if verbose:
                        print(f"  [+] VTT salvo: {os.path.basename(vtt_path)}")
                    return gravar_transcricao(video_id, cues, verbose)
                if verbose:
                    print(f"  [!] VTT sem cues parseáveis: {os.path.basename(vtt_path)}")
    except Exception as e2:
        if verbose:
            print(f"  [!] yt-dlp fallback para legenda falhou: {e2}")

    return ""


# ══════════════════════════════════════════════════════════════════════════════
# PIPELINE PRINCIPAL DE AQUISIÇÃO
# ══════════════════════════════════════════════════════════════════════════════

def processar_video(
    url_ou_id: str,
    force: bool = False,
    cookies_path: str | None = None,
    capturar_livechat: bool = False,
    capturar_transcricao: bool = True,
    verbose: bool = True,
    snapshot: bool = False,
) -> dict:
    """
    Pipeline completo de aquisição de dados para um vídeo.
    Retorna dict com metadados e caminhos dos arquivos gerados.

    `snapshot=True` re-coleta mesmo havendo cache suficiente e MESCLA: é assim
    que a resolução temporal melhora com o tempo (interseção de brackets) em vez
    de piorar, e é a única forma de refinar um vídeo já encerrado.
    """
    video_id = extrair_video_id(url_ou_id)

    print(f"\n{'='*70}")
    print(f"  📡 AQUISITOR V2 — Video: {video_id}")
    print(f"{'='*70}\n")

    result = {
        "video_id": video_id,
        "timestamp_aquisicao": datetime.now(tz=BRT).strftime("%Y-%m-%d %H:%M:%S BRT"),
        "comentarios_path": None,
        "livechat_path": None,
        "transcricao_path": None,
        "meta_path": None,
        "comentarios_coletados": 0,
        "completude_pct": None,
        "sucesso": False,
    }

    # ── Verificar cache ────────────────────────────────────────────────────
    cache_path = encontrar_cache(video_id)
    cache_count = contar_comentarios_cache(video_id)

    if cache_path and not force and not snapshot:
        print(f"  [+] Cache encontrado: {cache_path} ({cache_count:,} comentários)")
        result["comentarios_path"] = cache_path
        result["comentarios_coletados"] = cache_count
        if cache_count >= 100:
            print(f"  [✓] Cache suficiente. Use --force para forçar re-download.")
            result["sucesso"] = True
            # Ainda coletar live chat e transcrição se pedido
            if capturar_livechat:
                live = coletar_live_chat(video_id, cookies_path, verbose=verbose)
                if live:
                    result["livechat_path"] = os.path.join(LIVE_DIR, f"live_chat_{video_id}_stream.jsonl")
            if capturar_transcricao:
                coletar_transcricao(video_id, force=force, verbose=verbose)
                tr_path = os.path.join(TRANSCRIPTS_DIR, f"transcript_{video_id}.txt")
                if os.path.exists(tr_path):
                    result["transcricao_path"] = tr_path
            return result
    elif force:
        print(f"  [!] Modo FORCE: ignorando cache existente.")

    # ── Coletar via yt-dlp ────────────────────────────────────────────────
    print(f"  [*] Coletando dados via yt-dlp...")
    info = coletar_com_ytdlp(video_id, cookies_path=cookies_path, verbose=verbose)

    if info is None:
        print(f"  [✗] Falha total na aquisição. Verifique conectividade.")
        return result

    # ── Extrair metadados ─────────────────────────────────────────────────
    title = info.get("title", "Sem Título")
    channel = info.get("uploader", info.get("channel", "Desconhecido"))
    channel_id = info.get("uploader_id", info.get("channel_id", ""))
    views = info.get("view_count", 0) or 0
    likes = info.get("like_count", 0) or 0
    comment_count_declared = info.get("comment_count", 0) or 0
    duration = info.get("duration", 0) or 0
    upload_date = info.get("upload_date", "")
    description = (info.get("description", "") or "")[:500]
    subscribers = info.get("channel_follower_count", 0) or 0
    is_live = info.get("was_live", False) or info.get("is_live", False)

    # Engagement rate
    engagement_rate = 0.0
    if views > 0:
        engagement_rate = round(((likes + comment_count_declared) / views) * 100, 3)

    meta = {
        "video_id": video_id,
        "title": title,
        "channel": channel,
        "channel_id": channel_id,
        "views": views,
        "likes": likes,
        "comment_count_declared": comment_count_declared,
        "duration_seconds": duration,
        "upload_date": upload_date,
        "subscribers": subscribers,
        "engagement_rate_pct": engagement_rate,
        "is_live_or_premiere": is_live,
        "description_excerpt": description,
        "aquisicao_ts": result["timestamp_aquisicao"],
    }

    # Salvar metadados
    meta_path = os.path.join(META_DIR, f"meta_{video_id}.json")
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    result["meta_path"] = meta_path

    print(f"\n  📺 Título: {title}")
    print(f"  📡 Canal: {channel} ({subscribers:,} inscritos)")
    print(f"  👁️  Visualizações: {views:,} | 👍 {likes:,} | 💬 {comment_count_declared:,}")
    print(f"  📊 Engagement rate: {engagement_rate}%")
    print(f"  🕐 Duração: {duration // 60}min {duration % 60}s")
    print(f"  📅 Upload: {upload_date}")

    # ── Processar comentários ─────────────────────────────────────────────
    raw_comments = info.get("comments", []) or []
    print(f"\n  [+] Comentários brutos recebidos: {len(raw_comments):,}")

    # Um único instante de referência por coleta: é ele que ancora os brackets
    # [ts_min, ts_max] derivados do texto relativo do YouTube.
    capturado_em = int(time.time())
    normalized = [normalizar_comentario(c, capturado_em) for c in raw_comments]

    res_com_coleta = sum(1 for c in normalized if c.get("tempo_relativo"))
    if normalized:
        resolucoes = Counter(c.get("resolucao_seg") for c in normalized if c.get("resolucao_seg"))
        melhor = min(resolucoes) if resolucoes else None
        print(f"  ⏱  Tempo relativo captado: {res_com_coleta:,}/{len(normalized):,} comentários"
              f" | melhor resolução disponível: "
              f"{melhor if melhor else 'desconhecida'}s"
              f" | instante de referência: "
              f"{datetime.fromtimestamp(capturado_em, tz=BRT).strftime('%Y-%m-%d %H:%M:%S')} BRT")

    # Mesclar com cache se existir (interseção de brackets = ganho de resolução)
    if cache_path and not force:
        try:
            with open(cache_path, encoding="utf-8") as f:
                old_data = json.load(f)
            if isinstance(old_data, list) and old_data:
                old_normalized = [normalizar_comentario(c, c.get("capturado_em") or capturado_em)
                                  for c in old_data]
                merged, st = mesclar_snapshots(old_normalized, normalized)
                normalized = merged
                print(f"  [+] Snapshot mesclado: {st['atualizados']:,} refinados, "
                      f"{st['novos']:,} novos, {len(merged):,} totais")
        except Exception:
            pass

    deduped = deduplicar_comentarios(normalized)
    print(f"  [+] Após deduplicação: {len(deduped):,} comentários únicos")

    # Verificação de completude
    if comment_count_declared > 0:
        completude = (len(deduped) / comment_count_declared) * 100
        result["completude_pct"] = round(completude, 1)
        icon = "✅" if completude >= 80 else ("⚠️" if completude >= 40 else "❌")
        print(f"  {icon} Completude: {len(deduped):,} / {comment_count_declared:,} = {completude:.1f}%")
        if completude < 40:
            print(f"  [!] Cobertura baixa. Verifique se o vídeo tem comentários restritos.")

    # Salvar comentários normalizados
    out_path = os.path.join(COMMENTS_DIR, f"comments_{video_id}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(deduped, f, ensure_ascii=False, indent=2)
    print(f"  [+] Salvo em: {out_path}")

    result["comentarios_path"] = out_path
    result["comentarios_coletados"] = len(deduped)

    # Top 5 comentários mais curtidos
    top5 = sorted(deduped, key=lambda x: x.get("likes", 0), reverse=True)[:5]
    print(f"\n  🔥 TOP 5 COMENTÁRIOS MAIS CURTIDOS:")
    for i, c in enumerate(top5, 1):
        author = c.get("author", "Anônimo")
        text = (c.get("text") or "").replace("\n", " ")[:120]
        lk = c.get("likes", 0)
        print(f"  [{i}] ({lk:,} 👍) {author}: {text}...")

    # Estatísticas rápidas
    authors = Counter(c.get("author", "") for c in deduped if c.get("author"))
    top_authors = authors.most_common(5)
    print(f"\n  📊 Top 5 autores por volume de comentários:")
    for a, cnt in top_authors:
        print(f"     • {a}: {cnt} comentários")

    # ── Live Chat (se solicitado) ──────────────────────────────────────────
    if capturar_livechat:
        print(f"\n  [*] Coletando live chat...")
        live = coletar_live_chat(video_id, cookies_path, verbose=verbose)
        if live:
            lc_path = os.path.join(LIVE_DIR, f"live_chat_{video_id}_stream.jsonl")
            result["livechat_path"] = lc_path
            print(f"  [+] {len(live):,} mensagens de live chat coletadas.")

    # ── Transcrição ────────────────────────────────────────────────────────
    if capturar_transcricao:
        print(f"\n  [*] Buscando transcrição...")
        text = coletar_transcricao(video_id, force=force, verbose=verbose)
        if text:
            tr_path = os.path.join(TRANSCRIPTS_DIR, f"transcript_{video_id}.txt")
            result["transcricao_path"] = tr_path
            ts_p = os.path.join(TRANSCRIPTS_DIR, f"transcript_ts_{video_id}.txt")
            result["transcricao_ts_path"] = ts_p if os.path.exists(ts_p) else None
            if result["transcricao_ts_path"] is None:
                print("  [!] Transcrição obtida SEM cues de tempo: nenhum número "
                      "deste dossiê pode ser ancorado por timestamp.")

    # ── Ingestão Incremental no Banco de Perfis e Audiência ────────────────
    try:
        from scripts.construir_banco_perfis_audiencia import atualizar_video_incremental
        atualizar_video_incremental(video_id, comments_path=out_path)
    except Exception as e:
        print(f"  [!] Aviso: Ingestão incremental de perfis ignorada: {e}")

    result["sucesso"] = True

    print(f"\n  {'='*70}")
    print(f"  ✅ Aquisição concluída: {len(deduped):,} comentários | {result['completude_pct']}% de cobertura")
    print(f"  {'='*70}\n")

    return result


# ══════════════════════════════════════════════════════════════════════════════
# ENTRYPOINT CLI
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Aquisitor V2 — Pipeline robusto de coleta de dados YouTube"
    )
    parser.add_argument("url", help="URL ou ID do vídeo YouTube")
    parser.add_argument("--force", action="store_true", help="Forçar re-download mesmo com cache")
    parser.add_argument("--cookies", help="Caminho para arquivo de cookies (Netscape format)")
    parser.add_argument("--live-chat", action="store_true", help="Coletar replay do live chat")
    parser.add_argument("--no-transcript", action="store_true", help="Não coletar transcrição")
    parser.add_argument("--snapshot", action="store_true",
                        help="Re-coletar mesmo com cache suficiente e MESCLAR, apertando "
                             "os intervalos de tempo dos comentários já arquivados")
    parser.add_argument("--analisar", action="store_true",
                        help="Após coleta, executar análise forense (motor_forense_v2)")
    parser.add_argument("--regerar-cues", action="store_true",
                        help="SOBRESCREVE o trio de transcrição a partir do VTT local "
                             "(sem rede). Atenção: muda os carimbos do dossiê e, portanto, "
                             "o SHA-256 registrado na cadeia de custódia.")
    args = parser.parse_args()

    if args.regerar_cues:
        vid = extrair_video_id(args.url)
        texto = reconstruir_de_vtt_local(vid)
        if not texto:
            print(f"  [✗] Nenhum VTT local para {vid}. Rode: python scripts/aquisitor_v2.py "
                  f"<URL> --force --no-transcript e depois rebaixe as legendas.")
            sys.exit(1)
        ts_p = os.path.join(TRANSCRIPTS_DIR, f"transcript_ts_{vid}.txt")
        blocos = [l for l in open(ts_p, encoding="utf-8") if l.startswith("[")]
        tempos = {l[1:9] for l in blocos}
        print(f"  [✓] {len(blocos):,} blocos / {len(tempos):,} carimbos distintos "
              f"({len(_tok(texto)):,} palavras) → {ts_p}")
        sys.exit(0)

    result = processar_video(
        url_ou_id=args.url,
        force=args.force,
        cookies_path=args.cookies,
        capturar_livechat=args.live_chat,
        capturar_transcricao=not args.no_transcript,
        snapshot=args.snapshot,
    )

    if args.analisar and result.get("sucesso"):
        print("\n  [*] Iniciando análise forense automática...")
        try:
            import importlib.util
            motor_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "motor_forense_v2.py")
            spec = importlib.util.spec_from_file_location("motor_forense_v2", motor_path)
            motor = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(motor)
            motor.executar_motor(
                video_id=result["video_id"],
                comments_path=result.get("comentarios_path"),
                livechat_path=result.get("livechat_path"),
            )
        except Exception as e:
            print(f"  [!] Erro ao executar motor forense: {e}")
