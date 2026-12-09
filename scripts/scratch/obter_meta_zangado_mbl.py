#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

ids = [
    "mPJqbN3V2BQ",
    "Rkh7LE4Jpyo",
    "dHrwqe5wFI4",
    "RUQKge2htBU",
    "3tV7zPaH-Ks"
]

results = []
for vid in ids:
    try:
        url = f"https://www.youtube.com/watch?v={vid}"
        res = subprocess.run(['python', '-m', 'yt_dlp', '-j', '--skip-download', url], capture_output=True, text=True, encoding='utf-8')
        d = json.loads(res.stdout)
        info = {
            'id': vid,
            'title': d.get('title'),
            'channel': d.get('uploader'),
            'views': d.get('view_count'),
            'likes': d.get('like_count'),
            'comments': d.get('comment_count'),
            'duration': d.get('duration'),
            'date': d.get('upload_date'),
            'description': d.get('description', '')[:300],
            'url': url
        }
        results.append(info)
        print(f"[OK] {vid}: {info['title']} ({info['channel']} | {info['views']:,} views)")
    except Exception as e:
        print(f"[ERR] {vid}: {e}")

with open('dados/busca_zangado.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print("\nConcluído e salvo em dados/busca_zangado.json!")
