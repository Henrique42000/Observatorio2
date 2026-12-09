#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import json
import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi

sys.stdout.reconfigure(encoding='utf-8')

vid_id = 'c2_tVPyb_Uw'
print(f'Baixando metadados e comentários de {vid_id}...')

ydl_opts = {
    'getcomments': True,
    'skip_download': True,
    'quiet': True,
    'no_warnings': True
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(f'https://www.youtube.com/watch?v={vid_id}', download=False)

info_clean = {
    'id': info.get('id'),
    'title': info.get('title'),
    'uploader': info.get('uploader'),
    'uploader_id': info.get('uploader_id'),
    'uploader_url': info.get('uploader_url'),
    'upload_date': info.get('upload_date'),
    'duration': info.get('duration'),
    'view_count': info.get('view_count'),
    'like_count': info.get('like_count'),
    'description': info.get('description')
}

with open(f'dados/info_{vid_id}.json', 'w', encoding='utf-8') as fp:
    json.dump(info_clean, fp, ensure_ascii=False, indent=2)

print("Título:", info_clean.get("title"))
print("Canal:", info_clean.get("uploader"))
print("Duração:", info_clean.get("duration"), "s | Views:", info_clean.get("view_count"), "| Likes:", info_clean.get("like_count"))

comments = info.get('comments', [])
print(f'Total de comentários extraídos: {len(comments)}')
with open(f'dados/comments_{vid_id}.json', 'w', encoding='utf-8') as fp:
    json.dump(comments, fp, ensure_ascii=False, indent=2)

print('Baixando transcrição...')
api = YouTubeTranscriptApi()
transcript = None
try:
    transcript_list = api.list(vid_id)
    for t in transcript_list:
        try:
            transcript = t.fetch()
            break
        except Exception:
            continue
except Exception as e:
    print("List transcript error:", e)

if not transcript:
    try:
        transcript = api.fetch(vid_id, languages=['pt', 'pt-BR', 'en'])
    except Exception as e:
        print("Fetch transcript error:", e)

if transcript:
    raw_data = transcript.to_raw_data() if hasattr(transcript, 'to_raw_data') else transcript
    with open(f'dados/transcript_detailed_{vid_id}.json', 'w', encoding='utf-8') as fp:
        json.dump(raw_data, fp, ensure_ascii=False, indent=2)
    
    full_text = ' '.join([item.get('text', '') for item in raw_data])
    with open(f'dados/transcript_{vid_id}.txt', 'w', encoding='utf-8') as fp:
        fp.write(full_text)
    print(f'Transcrição salva com sucesso! Tamanho do texto: {len(full_text)} caracteres.')
else:
    print('Aviso: nenhuma transcrição encontrada.')
