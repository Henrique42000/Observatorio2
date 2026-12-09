import sys
import json
import os
from youtube_transcript_api import YouTubeTranscriptApi
import yt_dlp

sys.stdout.reconfigure(encoding='utf-8')

api = YouTubeTranscriptApi()

targets = [
    {"id": "o7q-_Kz9qts", "title": "Marcelo Brigadeiro - Nando Moura do Flow React"},
    {"id": "eQxBSOgG91Y", "title": "Arthur do Val - Reage e Responde Nando Moura e Super Xandao"},
    {"id": "P8lshTiMVx4", "title": "Super Xandao - Nando Moura Exposed Renan e MBL"},
    {"id": "ND-f7T-Qfx4", "title": "Gustavo Gaiofato - Nando Moura Expoe MBL no Flow"},
    {"id": "WHFYp63azEA", "title": "Meteoro Brasil - Nando Moura Destrincha Extremista do MBL"},
    {"id": "liS-SUSreGw", "title": "Debate Presidencial Flow 2026 - Cury Caiado Zema"}
]

for t in targets:
    vid = t["id"]
    print(f"\n[*] Processando [{vid}]: {t['title']}...")
    # 1. Transcricao
    txt_path = f"dados/transcript_{vid}.txt"
    json_path = f"dados/transcript_{vid}.json"
    if not os.path.exists(txt_path):
        try:
            transcripts = api.fetch(vid, languages=['pt', 'pt-BR'])
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump([{'start': tr.start, 'duration': tr.duration, 'text': tr.text} for tr in transcripts], f, ensure_ascii=False, indent=2)
            with open(txt_path, 'w', encoding='utf-8') as f:
                for tr in transcripts:
                    m = int(tr.start // 60)
                    s = int(tr.start % 60)
                    f.write(f"[{m:02d}:{s:02d}] {tr.text}\n")
            print(f"    [+] Transcrição salva ({len(transcripts)} segmentos)")
        except Exception as e:
            print(f"    [!] Erro na transcrição: {e}")
    else:
        print(f"    [=] Transcrição já existia.")

    # 2. Comentarios dos reacts para medir a reacao do publico
    comm_path = f"dados/comments_{vid}.json"
    if not os.path.exists(comm_path) and vid != "liS-SUSreGw":
        try:
            ydl_opts = {
                'getcomments': True,
                'skip_download': True,
                'quiet': True,
                'playlist_items': '1',
                'extractor_args': {'youtube': {'max_comments': ['100','all','100','0']}}
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(f"https://www.youtube.com/watch?v={vid}", download=False)
                comments = info.get("comments", [])
                with open(comm_path, "w", encoding="utf-8") as f:
                    json.dump(comments, f, ensure_ascii=False, indent=2)
                print(f"    [+] {len(comments)} comentários coletados.")
        except Exception as e:
            print(f"    [!] Erro ao coletar comentários: {e}")

print("\n[+] Coleta concluída com sucesso!")
