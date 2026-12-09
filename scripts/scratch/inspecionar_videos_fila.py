#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import glob
import os

video_ids = [
    "nH9Cv10k7uU",
    "BsScgufODiU",
    "WZnyg53Y9XA",
    "HTwsyd7j-vM",
    "GD75FsA0Lvc",
    "BkSdumwP3Xc"
]

print("=== LEITURA DE METADADOS DOS VÍDEOS PENDENTES ===")
for vid in video_ids:
    meta_path = f"dados/meta/meta_{vid}.json"
    if os.path.exists(meta_path):
        with open(meta_path, 'r', encoding='utf-8') as f:
            m = json.load(f)
        title = m.get('title', 'Sem título')
        uploader = m.get('uploader', m.get('channel', 'Canal desconhecido'))
        views = m.get('view_count', 0)
        likes = m.get('like_count', 0)
        comments = m.get('comment_count', 0)
        duration = m.get('duration', 0)
        dur_str = f"{duration//60}m {duration%60}s" if duration else "N/A"
        date = m.get('upload_date', '')
        print(f"[{vid}] {title}")
        print(f"   Canal: {uploader} | Views: {views:,} | Likes: {likes:,} | Comments: {comments:,} | Duração: {dur_str} | Data: {date}")
    else:
        print(f"[{vid}] Metadados NÃO encontrados em {meta_path}")
