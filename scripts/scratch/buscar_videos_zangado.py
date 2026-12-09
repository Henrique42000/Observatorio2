#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

queries = [
    "ytsearch10:zangado mbl",
    "ytsearch10:zangado arthur do val",
    "ytsearch5:zangado responde arthur do val",
    "ytsearch5:zangado flow games mascara",
    "ytsearch5:canal zangado jogos"
]

seen_ids = set()
results = []

for q in queries:
    print(f"\n--- Buscando: {q} ---")
    res = subprocess.run(['python', '-m', 'yt_dlp', q, '--dump-json', '--no-playlist'], capture_output=True, text=True, encoding='utf-8')
    for line in res.stdout.strip().split('\n'):
        if not line.strip():
            continue
        try:
            d = json.loads(line)
            vid = d.get('id')
            if vid and vid not in seen_ids:
                seen_ids.add(vid)
                title = d.get('title')
                channel = d.get('uploader')
                views = d.get('view_count', 0)
                dur = d.get('duration', 0)
                date = d.get('upload_date', '')
                results.append({
                    'id': vid,
                    'title': title,
                    'channel': channel,
                    'views': views,
                    'duration': dur,
                    'date': date,
                    'url': f"https://www.youtube.com/watch?v={vid}"
                })
                dur_str = f"{dur//60}m {dur%60}s" if dur else "N/A"
                print(f"[{vid}] {title} | {channel} | {views:,} views | {dur_str} | {date}")
        except Exception as e:
            pass

with open('dados/busca_zangado.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"\nTotal único de vídeos encontrados: {len(results)}")
