#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Ingestão em Lote dos 5 Vídeos Prioritários do Observatório.
Baixa metadados JSON, transcrições completas (ou com timestamps) e comentários.
"""

import sys
import os
import json

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi

VIDEOS = [
    {"id": "ZdBa8cIS_B8", "nicho": "STF & Poder", "canal": "revista piauí (Foro de Teresina)"},
    {"id": "fZBeaKhCko0", "nicho": "Economia & Macro", "canal": "Fernando Ulrich"},
    {"id": "6JVUdElABQg", "nicho": "Geopolítica & Defesa", "canal": "Hoje no Mundo Militar"},
    {"id": "igrmHlPcp88", "nicho": "Ensaísmo & Redes (Especial)", "canal": "NORMOSE"},
    {"id": "BejkLke260M", "nicho": "Bastidores / Direita", "canal": "Claudio Dantas"}
]

DADOS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dados")

def fetch_transcript(vid_id):
    try:
        transcript_list = YouTubeTranscriptApi.list_transcripts(vid_id)
        transcript = None
        # Tenta português ou manual
        try:
            transcript = transcript_list.find_transcript(['pt', 'pt-BR', 'en'])
        except Exception:
            transcript = transcript_list.find_generated_transcript(['pt', 'pt-BR', 'en'])
        
        if transcript:
            data = transcript.fetch()
            return data
    except Exception as e:
        print(f"  [!] Transcript API falhou para {vid_id}: {e}")
    return None

def main():
    ydl_opts = {
        'skip_download': True,
        'quiet': True,
        'no_warnings': True,
        'extract_flat': False
    }

    print("=" * 80)
    print("🚀 INICIANDO INGESTÃO DOS 5 VÍDEOS ESTRATÉGICOS")
    print("=" * 80)

    for v in VIDEOS:
        vid = v["id"]
        canal = v["canal"]
        print(f"\n[*] Processando [{canal}] (ID: {vid})...")

        info_path = os.path.join(DADOS_DIR, f"info_{vid}.json")
        txt_path = os.path.join(DADOS_DIR, f"transcript_{vid}.txt")
        json_path = os.path.join(DADOS_DIR, f"transcript_detailed_{vid}.json")
        comments_path = os.path.join(DADOS_DIR, f"comments_{vid}.json")

        # 1. Metadados e Comentários via yt-dlp
        meta_ydl_opts = {
            'skip_download': True,
            'quiet': True,
            'no_warnings': True,
            'getcomments': True,
            'extractor_args': {'youtube': {'max_comments': ['50', 'all', '10', '0']}}
        }

        with yt_dlp.YoutubeDL(meta_ydl_opts) as ydl:
            try:
                info = ydl.extract_info(f"https://www.youtube.com/watch?v={vid}", download=False)
                
                # Salvar info simplificado
                clean_info = {
                    "id": info.get("id"),
                    "title": info.get("title"),
                    "uploader": info.get("uploader"),
                    "uploader_id": info.get("uploader_id"),
                    "channel_url": info.get("channel_url"),
                    "view_count": info.get("view_count"),
                    "like_count": info.get("like_count"),
                    "comment_count": info.get("comment_count"),
                    "duration": info.get("duration"),
                    "upload_date": info.get("upload_date"),
                    "description": info.get("description")
                }
                with open(info_path, "w", encoding="utf-8") as f:
                    json.dump(clean_info, f, ensure_ascii=False, indent=2)
                print(f"  ✅ Metadados salvos: {clean_info['title'][:55]} ({clean_info['duration']}s)")

                # Comentários
                raw_comments = info.get("comments", [])
                clean_comments = []
                for c in raw_comments[:50]:
                    clean_comments.append({
                        "author": c.get("author"),
                        "text": c.get("text"),
                        "like_count": c.get("like_count")
                    })
                with open(comments_path, "w", encoding="utf-8") as f:
                    json.dump(clean_comments, f, ensure_ascii=False, indent=2)
                print(f"  ✅ {len(clean_comments)} comentários salvos.")
            except Exception as ex:
                print(f"  [!] Erro ao obter metadados de {vid}: {ex}")

        # 2. Transcrição
        t_data = fetch_transcript(vid)
        if t_data:
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(t_data, f, ensure_ascii=False, indent=2)
            
            full_text = " ".join([t['text'] for t in t_data])
            with open(txt_path, "w", encoding="utf-8") as f:
                f.write(full_text)
            print(f"  ✅ Transcrição salva: {len(full_text):,} caracteres.")
        else:
            print(f"  ⚠️ Transcrição não encontrada via API para {vid}.")

    print("\n" + "=" * 80)
    print("🎯 INGESTÃO EM LOTE CONCLUÍDA COM SUCESSO!")
    print("=" * 80)

if __name__ == "__main__":
    main()
