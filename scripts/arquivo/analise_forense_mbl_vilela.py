#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scripts/analise_forense_mbl_vilela.py
Auditoria Forense Avançada dos Comentários de:
AS MENTIRAS SOBRE O MISSÃO: RENAN, RENATO E ARTHUR DO VAL - Inteligência Ltda. Podcast #1939 (wMEXIkViOVY)
Transmitido em simultâneo com NANDO MOURA - Flow #653 (CkWK3xYDI4Y).
"""

import os
import sys
import json
import math
import re
from collections import Counter, defaultdict
from datetime import datetime

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

BASE_DIR = r"c:\Users\Henrique\Documents\Observatório"
COMMENTS_FILE = os.path.join(BASE_DIR, "dados", "comments_wMEXIkViOVY.json")
OUTPUT_STATS = os.path.join(BASE_DIR, "dados", "analise_forense_mbl_vilela_stats.json")

def shannon_entropy(text):
    if not text:
        return 0.0
    text_clean = re.sub(r'\s+', '', text)
    if not text_clean:
        return 0.0
    counts = Counter(text_clean)
    total = len(text_clean)
    return -sum((c / total) * math.log2(c / total) for c in counts.values())

def type_token_ratio(text):
    tokens = re.findall(r'\b\w+\b', text.lower())
    if not tokens:
        return 0.0
    return len(set(tokens)) / len(tokens)

def main():
    print("=" * 80)
    print("🔬 AUDITORIA FORENSE: INTELIGÊNCIA LTDA #1939 (MBL - RENAN, RENATO, ARTHUR DO VAL)")
    print("=" * 80)

    if not os.path.exists(COMMENTS_FILE):
        print(f"[!] Arquivo não encontrado: {COMMENTS_FILE}")
        return

    with open(COMMENTS_FILE, "r", encoding="utf-8") as f:
        comments = json.load(f)

    print(f"[+] Total de comentários carregados: {len(comments)}")

    # 1. Top Comentários por Curtidas
    top_liked = sorted(comments, key=lambda x: x.get('like_count', 0) or 0, reverse=True)[:10]
    print("\n🔥 TOP 10 COMENTÁRIOS MAIS ENGAJADOS:")
    for i, c in enumerate(top_liked, 1):
        likes = c.get('like_count', 0)
        author = c.get('author', 'Anônimo')
        txt = (c.get('text') or '').replace('\n', ' ')[:130]
        print(f"  [{i}] ({likes} 👍) {author}: {txt}...")

    # 2. Near-Duplicates e Scripts Repetidos
    print("\n[*] 1. DETECÇÃO DE SCRIPTS E REPETIÇÕES IDÊNTICAS...")
    exact_messages = Counter()
    author_by_msg = defaultdict(set)
    for c in comments:
        txt = (c.get('text') or '').strip().lower()
        norm_txt = re.sub(r'\s+', ' ', txt)
        author = c.get('author', '')
        if len(norm_txt) > 5:
            exact_messages[norm_txt] += 1
            author_by_msg[norm_txt].add(author)

    scripts_repetidos = []
    for txt, count in exact_messages.most_common(30):
        distinct = len(author_by_msg[txt])
        if count >= 3:
            scripts_repetidos.append({
                "texto": txt,
                "ocorrencias": count,
                "autores": distinct
            })
            print(f"  • [{count}x / {distinct} autores]: \"{txt[:80]}\"")

    # 3. Entropia de Shannon e Clusters Temáticos
    print("\n[*] 2. ENTROPIA DE SHANNON & RIQUEZA LÉXICA POR CLUSTER...")
    clusters_def = {
        "Cluster A: Apoio ao MBL / Missão ('Renan Presidente / Missão / Voto')": [
            r'\bmissão\b', r'\bmissao\b', r'\brenan\b', r'\bpartido missão\b', r'\bvoto\b'
        ],
        "Cluster B: Defesa de Nando Moura ('Nando / Nando Moura / Certo / Verdade')": [
            r'\bnando\b', r'\bmoura\b', r'\bcorreto\b', r'\bverdade\b', r'\brazão\b', r'\brazao\b'
        ],
        "Cluster C: Acusações / Treta / Descrédito de ambos ('Circo / Mentira / Vergonha / Sujo')": [
            r'\bcirco\b', r'\bmentira\b', r'\bvergonha\b', r'\bsujo\b', r'\bambos\b', r'\bpreso\b'
        ],
        "Cluster D: Caso Espectro Cinza / Glenda ('Glenda / Espectro / Yarvin / Dossiê')": [
            r'\bglenda\b', r'\bespectro\b', r'\byarvin\b', r'\bdossiê\b', r'\bdossie\b'
        ]
    }

    cluster_stats = {}
    for c_name, patterns in clusters_def.items():
        matched = []
        for c in comments:
            txt = c.get('text', '')
            for p in patterns:
                if re.search(p, txt, re.IGNORECASE):
                    matched.append(txt)
                    break
        
        if matched:
            entropies = [shannon_entropy(t) for t in matched]
            ttrs = [type_token_ratio(t) for t in matched]
            mean_ent = sum(entropies) / len(entropies)
            mean_ttr = sum(ttrs) / len(ttrs)
            cluster_stats[c_name] = {
                "total": len(matched),
                "entropia_shannon": round(mean_ent, 3),
                "ttr_lexico": round(mean_ttr, 3)
            }
            print(f"  • {c_name}: {len(matched)} msgs | H = {mean_ent:.3f} bits | TTR = {mean_ttr:.3f}")
        else:
            cluster_stats[c_name] = {"total": 0, "entropia_shannon": 0.0, "ttr_lexico": 0.0}

    # 4. Distribuição Temporal dos Comentários (Telemetria)
    timestamps = [c.get('timestamp') for c in comments if c.get('timestamp')]
    timestamps.sort()
    if timestamps:
        t_min = datetime.fromtimestamp(timestamps[0]).strftime("%Y-%m-%d %H:%M:%S")
        t_max = datetime.fromtimestamp(timestamps[-1]).strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n[*] 3. TELEMETRIA: Intervalo de comentários de {t_min} até {t_max}")

    # Salvar estatísticas
    output_data = {
        "video_id": "wMEXIkViOVY",
        "total_comentarios": len(comments),
        "top_comentarios": [
            {"autor": c.get("author"), "likes": c.get("like_count"), "texto": c.get("text")}
            for c in top_liked
        ],
        "scripts_repetidos": scripts_repetidos,
        "clusters": cluster_stats,
        "tempo": {
            "primeiro": t_min if timestamps else None,
            "ultimo": t_max if timestamps else None
        }
    }

    with open(OUTPUT_STATS, "w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)
    print(f"\n[+] Análise forense salva em: {OUTPUT_STATS}")

if __name__ == "__main__":
    main()
