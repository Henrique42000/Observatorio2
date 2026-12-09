#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  🔬 MÉTODO MIF-POL V4: IDENTIFICAÇÃO FORENSE DE MILITÂNCIA POLÍTICA COORDENADA ║
║  Observatório 2026 — Rastreamento de Guerrilha Digital e Astroturfing        ║
║  Atualizado: IMC V4 com Bivalência, Evasão Lexical e Mineração de Live Chat   ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""
import json
import os
import sys
import re
import math
import glob
from collections import Counter, defaultdict
import argparse

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMENTS_DIR = os.path.join(BASE_DIR, "dados", "comments")
DADOS_DIR = os.path.join(BASE_DIR, "dados")

# ─── TALKING POINTS V4 ────────────────────────────────────────────────────────
TALKING_POINTS = {
    "GABINETE_MBL": [
        "denuncie no mp", "denunciar no mp", "vá ao mp", "ministério público",
        "glenda", "espectro", "raluca", "dossiê", "14 e 14000", "dia 4 é 14",
        "quadrilha", "nando doido", "nando louco", "nando insano", "birra",
        "falso nazi", "perdeu o personagem", "sem provas", "não provou nada",
        "advogado copiou", "crime de difamação", "tse vai derrubar",
        "retratação", "pedir retratacao", "nando sumiu", "nando mentiu",
        "fake news nando", "sem evidencias", "paranoico",
        "precisa de ajuda", "deprimente", "patético", "ridículo",
        "mamae censurei", "vamos censurar", "censura mbl",
        "partido missao", "missao brasil", "renan santos merece",
        "liberdade mbl", "mbl certo", "vamos questionar",
    ],
    "NARRATIVA_ANTI_MBL": [
        "the phallic man", "phallic man", "emanuel", "telles", "ypioca", "ypióca",
        "chief of staff", "curtis yarvin", "supremacista", "cruz de ferro",
        "cpf contra partido", "um cpf", "mamato", "jantado", "deixou o oco",
        "desespero", "apagou a foto", "mentiu", "advogado incompetente",
        "ficman", "yarvin", "mencius moldbug", "neorreacionario",
        "tecnomonarquia", "tecnofascista", "eugenista", "peter thiel",
        "bigodinho", "apoio ao nazismo", "apologia", "fascista",
        "drive secreto", "postagens apagadas", "tuites apagados",
        "nicolelis", "miguel nicolelis", "bots do mbl", "bot do mbl",
        "coacao de podcasts", "coacionar", "ameacado", "com seguranças",
        "mbl autoritario", "partido unico", "reformas inescrupulosas",
        "sucção nos jardins", "sucção", "refit", "padaria", "gutinho", "147-b",
        "nando moura tem razao", "nando tem razao", "investigue o missao",
        "investiguem o missao", "mbl submissao", "submissao", "seita de marginais"
    ],
    "BOT_TRIGGERS": [
        "up", "like", "bump", "salve", "boa", "isso",
        "verdade", "exato", "certissimo", "perfeito",
        "apoio", "concordo", "isso ai", "so isso",
    ]
}

# Carregar Dicionário Forense de Evasão Lexical
DICIONARIO_PATH = os.path.join(DADOS_DIR, "dicionario_evasao_lexical.json")
LEET_EVASION_TERMS = []
if os.path.exists(DICIONARIO_PATH):
    try:
        with open(DICIONARIO_PATH, "r", encoding="utf-8") as f:
            dic = json.load(f)
            for cat, data in dic.get("categorias", {}).items():
                for item in data.get("termos", []):
                    LEET_EVASION_TERMS.append(item["regex"])
    except Exception:
        pass

if not LEET_EVASION_TERMS:
    LEET_EVASION_TERMS = [
        r'ab0rt\w*', r'c0a[çc]\w*', r'p4rtid\w*', r'ne0n4z\w*', r'n4z1\w*',
        r'b4ndid\w*', r'vi0la\w*', r'cr1m\w*', r'hip0cr\w*', r'f\s*0\s*d\s*a',
        r'pikka', r's0nsa', r'ame4[çc]\w*', r'lix0', r'mblix\w*'
    ]


def _calcular_entropia_char(text: str) -> float:
    t = re.sub(r"\s+", "", text)
    if not t:
        return 0.0
    cnt = Counter(t)
    total = len(t)
    return -sum((c / total) * math.log2(c / total) for c in cnt.values())


def _calcular_entropia_palavra(text: str) -> float:
    words = re.findall(r'\b\w+\b', text.lower())
    if not words:
        return 0.0
    cnt = Counter(words)
    total = len(words)
    return -sum((c / total) * math.log2(c / total) for c in cnt.values())


def normalize(text):
    t = text.lower()
    t = re.sub(r'[^\w\s]', '', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t


def detectar_evasao_lexical(text: str) -> int:
    """Calcula ocorrências de palavras com ofuscação (Leet-speak/evasão de moderação)."""
    t = text.lower()
    matches = 0
    for pat in LEET_EVASION_TERMS:
        matches += len(re.findall(pat, t))
    return matches


def run_mifpol(min_imc=35.0, incluir_livechat=True, salvar_candidatos=True):
    print("=" * 80)
    print("🔬 EXECUTANDO MÉTODO MIF-POL V4 — DETECTOR FORENSE DE MILITÂNCIA & CYBORGS")
    print("   Observatório 2026 | Dimensões D1-D8 (com Bivalência e Evasão Lexical)")
    print("=" * 80)

    author_data = defaultdict(lambda: {
        "author": "",
        "author_id": "",
        "video_comments": [],
        "chat_comments": [],
        "channels": set(),
        "talking_points_mbl": 0,
        "talking_points_anti": 0,
        "total_likes": 0,
        "replies_count": 0,
        "evasion_hits": 0,
        "bot_triggers": 0
    })

    global_phrases = defaultdict(set)

    # 1. Carregar comentários de vídeos estáticos
    comment_files = glob.glob(os.path.join(COMMENTS_DIR, "comments_*.json")) + glob.glob(os.path.join(COMMENTS_DIR, "comentarios_*.json"))
    print(f"[*] Processando {len(comment_files)} arquivos de comentários estáticos...")

    for fpath in comment_files:
        vid = os.path.basename(fpath).replace("comments_", "").replace("comentarios_", "").replace(".json", "").replace(".info", "")
        try:
            with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                data = json.load(f)
                comms = data if isinstance(data, list) else data.get("comments", data.get("items", []))
        except Exception:
            continue

        for c in comms:
            if not isinstance(c, dict): continue
            author = c.get("author") or c.get("author_name") or c.get("authorDisplayName")
            if not author: continue
            text = c.get("text") or c.get("content") or c.get("comment") or ""
            norm = normalize(text)
            likes = c.get("like_count") or c.get("votes") or c.get("likes") or 0
            try: likes = int(likes)
            except: likes = 0

            ad = author_data[author]
            ad["author"] = author
            a_id = c.get("author_id") or c.get("channel_id")
            if a_id: ad["author_id"] = a_id

            ad["video_comments"].append({"text": text, "vid": vid, "norm": norm, "likes": likes})
            ad["channels"].add(vid)
            ad["total_likes"] += likes

            if re.search(r'@[\w\.-]+', text):
                ad["replies_count"] += 1

            ad["evasion_hits"] += detectar_evasao_lexical(text)

            for tp in TALKING_POINTS["GABINETE_MBL"]:
                if tp in norm:
                    ad["talking_points_mbl"] += 1
                    break
            for tp in TALKING_POINTS["NARRATIVA_ANTI_MBL"]:
                if tp in norm:
                    ad["talking_points_anti"] += 1
                    break
            if norm.strip() in TALKING_POINTS["BOT_TRIGGERS"]:
                ad["bot_triggers"] += 1
            if len(norm) > 25:
                global_phrases[norm].add(author)

    # 2. Carregar Live Chats (Streams em tempo real / JSONL)
    if incluir_livechat:
        livechat_files = glob.glob(os.path.join(DADOS_DIR, "live_chat_*.jsonl")) + glob.glob(os.path.join(DADOS_DIR, "live_chat_*.json"))
        print(f"[*] Processando {len(livechat_files)} bases de Live Chat...")
        for lf in livechat_files:
            vid = os.path.basename(lf).replace("live_chat_", "").replace("_stream.jsonl", "").replace(".json", "")
            if lf.endswith(".jsonl"):
                try:
                    with open(lf, "r", encoding="utf-8", errors="ignore") as f:
                        for line in f:
                            if not line.strip(): continue
                            c = json.loads(line)
                            author = c.get("author_name") or c.get("author")
                            if not author: continue
                            text = c.get("message") or c.get("text") or ""
                            norm = normalize(text)
                            ad = author_data[author]
                            ad["author"] = author
                            a_id = c.get("author_id") or c.get("channel_id")
                            if a_id: ad["author_id"] = a_id

                            ad["chat_comments"].append({"text": text, "vid": vid, "norm": norm})
                            ad["channels"].add(vid)

                            ad["evasion_hits"] += detectar_evasao_lexical(text)

                            for tp in TALKING_POINTS["GABINETE_MBL"]:
                                if tp in norm:
                                    ad["talking_points_mbl"] += 1
                                    break
                            for tp in TALKING_POINTS["NARRATIVA_ANTI_MBL"]:
                                if tp in norm:
                                    ad["talking_points_anti"] += 1
                                    break
                            if len(norm) > 25:
                                global_phrases[norm].add(author)
                except Exception:
                    pass

    shared_phrases = {k: v for k, v in global_phrases.items() if len(v) >= 2}

    militantes = []
    for author, ad in author_data.items():
        v_comms = ad["video_comments"]
        c_comms = ad["chat_comments"]
        total_msgs = len(v_comms) + len(c_comms)
        n_channels = len(ad["channels"])
        tp_mbl = ad["talking_points_mbl"]
        tp_anti = ad["talking_points_anti"]
        replies = ad["replies_count"]
        evasion = ad["evasion_hits"]

        # D1: Alinhamento Narrativo (NAS) (0 a 30)
        total_tp = tp_mbl + tp_anti
        nas_score = 0.0
        polo = "Neutro / Misto"
        if total_tp > 0:
            if tp_mbl > tp_anti * 1.5:
                polo = "Pró-MBL / Gabinete Missão"
                nas_score = min(30.0, 10.0 + (tp_mbl * 5.0))
            elif tp_anti > tp_mbl * 1.5:
                polo = "Anti-MBL / Pró-Nando"
                nas_score = min(30.0, 10.0 + (tp_anti * 5.0))
            else:
                nas_score = 5.0

        # D2: Desdobramento Cruzado (Cross-Deployment) (0 a 25)
        cross_score = 0.0
        if n_channels >= 5: cross_score = 25.0
        elif n_channels >= 4: cross_score = 22.0
        elif n_channels == 3: cross_score = 18.0
        elif n_channels == 2: cross_score = 10.0

        # D3: Scripts Compartilhados / Copy-Paste (0 a 20)
        all_norms = [c["norm"] for c in v_comms] + [c["norm"] for c in c_comms]
        shared_hits = sum(1 for norm in all_norms if norm in shared_phrases)
        script_score = min(20.0, shared_hits * 10.0)

        # D4: Intensidade & Proselitismo Ativo (0 a 20)
        intensity_score = 0.0
        if replies >= 3: intensity_score += 10.0
        if total_msgs >= 20: intensity_score += 10.0
        elif total_msgs >= 8: intensity_score += 7.0
        elif total_msgs >= 4: intensity_score += 4.0

        # D5: Handle Suspeito / Alfanumérico (0 a 10)
        h_score = 0.0
        if re.search(r'_\d{2}$', author) or re.search(r'-[a-z0-9]{3,7}$', author) or re.search(r'\d{4,}', author):
            h_score = 10.0

        # D6: Entropia Baixa Sintética (0 a 10)
        all_texts = [c["text"] for c in v_comms] + [c["text"] for c in c_comms]
        entropias = [_calcular_entropia_char(t) for t in all_texts if len(t.strip()) > 5]
        ent_media = sum(entropias) / len(entropias) if entropias else 4.0
        ent_score = 0.0
        if ent_media < 2.2: ent_score = 10.0
        elif ent_media < 2.8: ent_score = 6.0
        elif ent_media < 3.2: ent_score = 3.0

        # D7: Evasão Lexical / Leet-Speak (NOVO V4: 0 a 10)
        evasion_score = 0.0
        if evasion >= 5: evasion_score = 10.0
        elif evasion >= 2: evasion_score = 6.0
        elif evasion >= 1: evasion_score = 3.0

        # D8: Bivalência Chat/Vídeo (NOVO V4: 0 a 15)
        bivalencia_score = 0.0
        categoria_especial = None
        if len(v_comms) >= 2 and len(c_comms) >= 5:
            # Medir repetição no chat vs diversidade nos vídeos
            chat_phrases = Counter(c["norm"] for c in c_comms if len(c["norm"]) > 10)
            max_chat_rep = max(chat_phrases.values()) if chat_phrases else 0
            if max_chat_rep >= 3:
                bivalencia_score = 15.0
                categoria_especial = "🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)"

        # Flooding massivo puro de live chat (ex: Menezesjulio121, Giuseppe)
        if len(c_comms) >= 25:
            chat_phrases = Counter(c["norm"] for c in c_comms if len(c["norm"]) > 10)
            max_rep = max(chat_phrases.values()) if chat_phrases else 0
            if max_rep >= 10:
                script_score = max(script_score, 20.0)
                intensity_score = max(intensity_score, 20.0)
                if not categoria_especial:
                    categoria_especial = "🚨 Operador de Flooding / Narrative Drowning (Live Chat)"

        imc = nas_score + cross_score + script_score + intensity_score + h_score + ent_score + evasion_score + bivalencia_score
        imc = min(100.0, imc)

        if imc >= min_imc and (n_channels >= 2 or shared_hits >= 1 or total_tp >= 2 or replies >= 3 or total_msgs >= 10):
            sample = all_texts[0][:140].replace('\n', ' ') if all_texts else ""
            militantes.append({
                "author": author,
                "author_id": ad["author_id"],
                "imc": round(imc, 1),
                "imc_breakdown": {
                    "versao": "V4",
                    "D1_narrativa": nas_score,
                    "D2_cross_deploy": cross_score,
                    "D3_scripts": script_score,
                    "D4_intensidade": intensity_score,
                    "D5_handle": h_score,
                    "D6_entropia_baixa": ent_score,
                    "D7_evasao_lexical": evasion_score,
                    "D8_bivalencia_chat_video": bivalencia_score
                },
                "polo": polo,
                "categoria_especial": categoria_especial,
                "tp_mbl": tp_mbl,
                "tp_anti": tp_anti,
                "mensagens": total_msgs,
                "video_msgs": len(v_comms),
                "chat_msgs": len(c_comms),
                "canais": n_channels,
                "evasao_hits": evasion,
                "proselitismo_replies": replies,
                "scripts": shared_hits,
                "amostra": sample
            })

    militantes.sort(key=lambda x: (x["imc"], x["mensagens"]), reverse=True)

    print(f"\n[+] Total de perfis identificados com IMC V4 >= {min_imc}: {len(militantes)}")
    print("=" * 110)
    print(f"{'AUTOR':<25} | {'IMC V4':<7} | {'POLO':<28} | {'VÍD':<4} | {'CHAT':<5} | {'EVASÃO':<7} | {'CATEGORIA'}")
    print("=" * 110)
    for m in militantes[:30]:
        cat = m["categoria_especial"] or ("Militante Coordenado" if m["imc"] >= 50 else "Suspeito Provável")
        print(f"{m['author']:<25} | {m['imc']:<7} | {m['polo']:<28} | {m['video_msgs']:<4} | {m['chat_msgs']:<5} | {m['evasao_hits']:<7} | {cat[:30]}")

    if salvar_candidatos:
        out_file = os.path.join(DADOS_DIR, "candidatos_novos_suspeitos_v4.json")
        with open(out_file, "w", encoding="utf-8") as f:
            json.dump(militantes, f, ensure_ascii=False, indent=2)
        print(f"\n[✔] {len(militantes)} candidatos exportados para: {out_file}")

    return militantes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Detector Forense de Militância Coordenada (MIF-POL V4)")
    parser.add_argument("--min-imc", type=float, default=35.0, help="Score mínimo de IMC (default: 35.0)")
    parser.add_argument("--no-livechat", action="store_true", help="Ignorar bases de Live Chat")
    args = parser.parse_args()
    run_mifpol(args.min_imc, incluir_livechat=not args.no_livechat)
