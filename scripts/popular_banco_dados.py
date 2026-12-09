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

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
os.makedirs(DADOS_DIR, exist_ok=True)

TARGET_VIDEOS = [
    {"candidate": "Augusto Cury", "id": "qYdHHkZ54go", "title": "G1 Sabatina - Augusto Cury e combate ao feminicidio"},
    {"candidate": "Augusto Cury", "id": "l9OvedoJ_Qk", "title": "SBT Sabatina - Augusto Cury na Integra"},
    {"candidate": "Flávio Bolsonaro", "id": "r74wo0isTLE", "title": "G1 Sabatina - Flávio Bolsonaro Salario Minimo e Economia"},
    {"candidate": "Flávio Bolsonaro", "id": "PuETSRCWSS8", "title": "G1 Sabatina - Flávio Bolsonaro e Atos de 2022"},
    {"candidate": "Ronaldo Caiado", "id": "9lfTI1DVPqA", "title": "G1 Sabatina - Ronaldo Caiado e Seguranca Publica"},
    {"candidate": "Ronaldo Caiado", "id": "AwAh53iYe30", "title": "SBT Sabatina - Ronaldo Caiado na Integra"},
    {"candidate": "Renan Santos", "id": "IipV1zTG84Y", "title": "CNN Brasil - Renan Santos Reage a Suspensao da Campanha por Toffoli"},
    {"candidate": "Pesquisas (Lula x Flávio)", "id": "7UbuEMe9MWY", "title": "CNN Brasil - Pesquisa BTG Nexus Lula e Flavio Bolsonaro"}
]

ydl_opts = {
    'getcomments': True,
    'skip_download': True,
    'quiet': True
}

api = YouTubeTranscriptApi()

for v in TARGET_VIDEOS:
    vid_id = v["id"]
    cand = v["candidate"]
    print(f"\n[*] Processando [{cand}]: {v['title']} (ID: {vid_id})...")
    
    # 1. Coletar Comentários e Metadados
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"https://www.youtube.com/watch?v={vid_id}", download=False)
            comments = info.get("comments", [])
            comments_file = os.path.join(DADOS_DIR, f"comments_{vid_id}.json")
            with open(comments_file, "w", encoding="utf-8") as f:
                json.dump(comments, f, ensure_ascii=False, indent=2)
            print(f"    [+] {len(comments)} comentários salvos em comments_{vid_id}.json")
    except Exception as e:
        print(f"    [!] Erro nos comentários: {e}")

    # 2. Coletar Transcrição
    try:
        transcripts = api.fetch(vid_id, languages=['pt', 'pt-BR', 'en'])
        text = " ".join([t.text for t in transcripts])
        txt_file = os.path.join(DADOS_DIR, f"transcript_{vid_id}.txt")
        with open(txt_file, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"    [+] Transcrição salva em transcript_{vid_id}.txt ({len(text)} caracteres)")
    except Exception as e:
        print(f"    [!] Transcrição indisponível diretamente via API ({e})")

print("\n" + "=" * 65)
print("🎯 BANCO DE DADOS ATUALIZADO COM SUCESSO!")
print("=" * 65)
