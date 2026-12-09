import sys
import os
import re
import json
from collections import Counter

# Garantir UTF-8 no Windows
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
RELATORIOS_DIR = os.path.join(BASE_DIR, "relatorios")

os.makedirs(DADOS_DIR, exist_ok=True)
os.makedirs(RELATORIOS_DIR, exist_ok=True)

def extrair_video_id(url_ou_id):
    if "youtu.be/" in url_ou_id:
        return url_ou_id.split("youtu.be/")[1].split("?")[0]
    elif "watch?v=" in url_ou_id:
        return url_ou_id.split("watch?v=")[1].split("&")[0]
    return url_ou_id

def processar_video(url):
    video_id = extrair_video_id(url)
    print("=" * 65)
    print(f"[*] Processando Vídeo Eleitoral: {url}")
    print(f"[*] ID: {video_id}")
    print("=" * 65)

    # 1. Metadados e Comentários com yt-dlp
    ydl_opts = {
        'getcomments': True,
        'skip_download': True,
        'quiet': True,
    }
    
    print("[*] Baixando metadados e comentários...")
    info = {}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(f"https://www.youtube.com/watch?v={video_id}", download=False)
        except Exception as e:
            print(f"[!] Erro ao extrair info do vídeo: {e}")

    title = info.get("title", "Sem Título")
    uploader = info.get("uploader", "Desconhecido")
    duration = info.get("duration", 0)
    view_count = info.get("view_count", 0)
    like_count = info.get("like_count", 0)
    comments = info.get("comments", [])

    print(f"[+] Título: {title}")
    print(f"[+] Canal: {uploader}")
    print(f"[+] Visualizações: {view_count:,} | Likes: {like_count:,} | Comentários coletados: {len(comments)}")

    # Salvar comentários em JSON
    comments_file = os.path.join(DADOS_DIR, f"comments_{video_id}.json")
    with open(comments_file, "w", encoding="utf-8") as f:
        json.dump(comments, f, ensure_ascii=False, indent=2)
    print(f"[+] Comentários salvos em: {comments_file}")

    # 2. Transcrição / Legendas
    print("[*] Buscando transcrição de áudio...")
    transcript_text = ""
    api = YouTubeTranscriptApi()
    try:
        transcripts = api.fetch(video_id, languages=['pt', 'pt-BR', 'en'])
        transcript_text = " ".join([t.text for t in transcripts])
        transcript_file = os.path.join(DADOS_DIR, f"transcript_{video_id}.txt")
        with open(transcript_file, "w", encoding="utf-8") as f:
            f.write(transcript_text)
        print(f"[+] Transcrição salva em: {transcript_file} ({len(transcript_text)} caracteres)")
    except Exception as e:
        print(f"[!] Transcrição automática não disponível diretamente: {e}")

    # 3. Estatísticas dos Comentários
    authors = Counter()
    top_liked = sorted(comments, key=lambda x: x.get('like_count', 0) or 0, reverse=True)[:10]

    print("\n" + "=" * 65)
    print("🔥 TOP 5 COMENTÁRIOS MAIS CURTIDOS DO PÚBLICO:")
    print("=" * 65)
    for i, c in enumerate(top_liked[:5], 1):
        likes = c.get('like_count', 0)
        author = c.get('author', 'Anônimo')
        text = (c.get('text') or '').replace('\n', ' ')
        print(f"[{i}] ({likes} 👍) {author}: {text[:150]}...")

    print("\n[+] Concluído! Arquivos preparados para a análise comparativa.")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        processar_video(sys.argv[1])
    else:
        print("Uso: python analisar_novo_video.py <URL_DO_YOUTUBE>")
