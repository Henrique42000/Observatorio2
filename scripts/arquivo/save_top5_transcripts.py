#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Salva as transcrições completas e detalhadas dos 5 vídeos estratégicos.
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

from youtube_transcript_api import YouTubeTranscriptApi

VIDEOS = ['ZdBa8cIS_B8', 'fZBeaKhCko0', '6JVUdElABQg', 'igrmHlPcp88', 'BejkLke260M']
DADOS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dados")

def main():
    api = YouTubeTranscriptApi()
    for vid in VIDEOS:
        print(f"[*] Extraindo transcrição de {vid}...")
        try:
            ts = api.fetch(vid, languages=['pt', 'pt-BR', 'en'])
            
            # Formato detalhado
            detailed = []
            for t in ts:
                detailed.append({
                    "text": t.text,
                    "start": t.start,
                    "duration": t.duration
                })
            
            det_file = os.path.join(DADOS_DIR, f"transcript_detailed_{vid}.json")
            with open(det_file, "w", encoding="utf-8") as fp:
                json.dump(detailed, fp, ensure_ascii=False, indent=2)
                
            # Texto corrido
            full_text = " ".join([t.text for t in ts])
            txt_file = os.path.join(DADOS_DIR, f"transcript_{vid}.txt")
            with open(txt_file, "w", encoding="utf-8") as fp:
                fp.write(full_text)
                
            print(f"  ✅ Salvo: {len(detailed)} trechos, {len(full_text):,} caracteres.")
        except Exception as ex:
            print(f"  [!] Erro em {vid}: {ex}")

if __name__ == "__main__":
    main()
