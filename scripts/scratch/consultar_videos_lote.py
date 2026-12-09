# -*- coding: utf-8 -*-
import subprocess
import json
import os
import sys

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

urls = [
    'https://www.youtube.com/watch?v=BDNg6OPRDdw',
    'https://www.youtube.com/watch?v=2w3ow8x7q_s',
    'https://www.youtube.com/watch?v=HTwsyd7j-vM',
    'https://www.youtube.com/watch?v=BkSdumwP3Xc',
    'https://www.youtube.com/watch?v=GD75FsA0Lvc',
    'https://www.youtube.com/watch?v=WZnyg53Y9XA'
]

os.makedirs('dados/meta', exist_ok=True)

for idx, u in enumerate(urls, 1):
    try:
        cmd = ['python', '-m', 'yt_dlp', '--dump-json', '--skip-download', u]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
        if res.returncode == 0 and res.stdout.strip():
            d = json.loads(res.stdout)
            vid = d.get('id')
            title = d.get('title')
            channel = d.get('channel') or d.get('uploader')
            duration = d.get('duration')
            is_live = d.get('is_live')
            views = d.get('view_count')
            likes = d.get('like_count')
            meta_path = f'dados/meta/meta_{vid}.json'
            with open(meta_path, 'w', encoding='utf-8') as f:
                json.dump(d, f, ensure_ascii=False, indent=2)
            print(f"{idx}. [{vid}] {title}")
            print(f"   Canal: {channel} | Duração: {duration}s | Ao Vivo: {is_live} | Views: {views} | Likes: {likes}\n")
        else:
            print(f"{idx}. [ERRO] {u} -> {res.stderr[:120]}\n")
    except Exception as e:
        print(f"{idx}. [EXCEÇÃO] {u} -> {e}\n")
