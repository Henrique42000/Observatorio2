#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ingestão do vídeo: WAGNER DÁ EXPOSED NO MBL (x5-ch_U42BI)
"""
import sys, os, json
sys.stdout.reconfigure(encoding='utf-8')

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi

vid = 'x5-ch_U42BI'
dados_dir = 'dados'

ydl_opts = {
    'skip_download': True,
    'quiet': True,
    'getcomments': True,
    'extractor_args': {'youtube': {'max_comments': ['50', 'all', '10', '0']}}
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(f'https://www.youtube.com/watch?v={vid}', download=False)
    clean_info = {
        'id': info.get('id'),
        'title': info.get('title'),
        'uploader': info.get('uploader'),
        'uploader_id': info.get('uploader_id'),
        'channel_url': info.get('channel_url'),
        'view_count': info.get('view_count'),
        'like_count': info.get('like_count'),
        'comment_count': info.get('comment_count'),
        'duration': info.get('duration'),
        'upload_date': info.get('upload_date'),
        'description': info.get('description')
    }
    with open(f'{dados_dir}/info_{vid}.json', 'w', encoding='utf-8') as f:
        json.dump(clean_info, f, ensure_ascii=False, indent=2)
    print("Metadados salvos:", clean_info['title'], f"({clean_info['duration']}s)", "Canal:", clean_info['uploader'])

    comments = [{'author': c.get('author'), 'text': c.get('text'), 'like_count': c.get('like_count')} for c in info.get('comments', [])[:50]]
    with open(f'{dados_dir}/comments_{vid}.json', 'w', encoding='utf-8') as f:
        json.dump(comments, f, ensure_ascii=False, indent=2)
    print(f"{len(comments)} comentários salvos.")

api = YouTubeTranscriptApi()
try:
    ts = api.fetch(vid, languages=['pt', 'pt-BR', 'en'])
    detailed = [{'text': t.text, 'start': t.start, 'duration': t.duration} for t in ts]
    with open(f'{dados_dir}/transcript_detailed_{vid}.json', 'w', encoding='utf-8') as f:
        json.dump(detailed, f, ensure_ascii=False, indent=2)
    full_text = ' '.join([t.text for t in ts])
    with open(f'{dados_dir}/transcript_{vid}.txt', 'w', encoding='utf-8') as f:
        f.write(full_text)
    print(f"Transcrição salva: {len(detailed)} trechos, {len(full_text):,} caracteres.")
except Exception as ex:
    print(f"Erro na transcrição: {ex}")
