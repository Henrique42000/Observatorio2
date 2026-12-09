import os
import json
import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi

video_id = "SpezLU7MyhU"
url = f"https://www.youtube.com/watch?v={video_id}"
dados_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "dados")
os.makedirs(dados_dir, exist_ok=True)

# 1. Fetch info and comments
ydl_opts = {
    'skip_download': True,
    'quiet': True,
    'getcomments': True,
}

print("[*] Extraindo dados via yt-dlp...")
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=False)

info_filtered = {
    "id": info.get("id"),
    "title": info.get("title"),
    "channel": info.get("uploader"),
    "channel_id": info.get("uploader_id"),
    "channel_url": info.get("uploader_url"),
    "duration": info.get("duration"),
    "view_count": info.get("view_count"),
    "like_count": info.get("like_count"),
    "upload_date": info.get("upload_date"),
    "description": info.get("description"),
    "tags": info.get("tags"),
}

with open(os.path.join(dados_dir, f"info_{video_id}.json"), "w", encoding="utf-8") as f:
    json.dump(info_filtered, f, ensure_ascii=False, indent=2)

comments = info.get("comments", [])
print(f"[+] Comentários extraídos: {len(comments)}")
with open(os.path.join(dados_dir, f"comments_{video_id}.json"), "w", encoding="utf-8") as f:
    json.dump(comments, f, ensure_ascii=False, indent=2)

# 2. Fetch transcript
print("[*] Extraindo transcrição...")
transcript_data = []
try:
    transcript_data = YouTubeTranscriptApi.get_transcript(video_id, languages=['pt', 'pt-BR', 'en'])
    print(f"[+] Transcrição obtida via YouTubeTranscriptApi: {len(transcript_data)} segmentos")
except Exception as e:
    print(f"[!] Erro no YouTubeTranscriptApi: {e}")

if not transcript_data:
    # Try yt-dlp subtitles
    try:
        sub_opts = {
            'skip_download': True,
            'writeautomaticsub': True,
            'subtitleslangs': ['pt'],
            'outtmpl': os.path.join(dados_dir, f'{video_id}.%(ext)s'),
        }
        with yt_dlp.YoutubeDL(sub_opts) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"[!] Erro ao baixar legendas com yt-dlp: {e}")

# Save formatted transcript
lines = []
for seg in transcript_data:
    start_sec = int(seg['start'])
    m, s = divmod(start_sec, 60)
    h, m = divmod(m, 60)
    if h > 0:
        ts = f"{h:02d}:{m:02d}:{s:02d}"
    else:
        ts = f"{m:02d}:{s:02d}"
    text = seg['text'].replace('\n', ' ')
    lines.append(f"[{ts}] {text}")

transcript_text = "\n".join(lines)
with open(os.path.join(dados_dir, f"transcript_{video_id}.txt"), "w", encoding="utf-8") as f:
    f.write(transcript_text)

print(f"[+] Transcrição salva ({len(lines)} linhas).")
print("[+] Sucesso na ingestão!")
