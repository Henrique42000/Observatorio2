import os
import json
import re
import yt_dlp

video_id = "b8n_QVhHrRE"
url = f"https://www.youtube.com/watch?v={video_id}"
dados_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "dados")
os.makedirs(dados_dir, exist_ok=True)

# 1. Ingest b8n_QVhHrRE
ydl_opts = {
    'skip_download': True,
    'quiet': True,
    'getcomments': True,
    'writeautomaticsub': True,
    'subtitleslangs': ['pt', 'pt-BR'],
    'outtmpl': os.path.join(dados_dir, f'{video_id}.%(ext)s'),
}

print(f"[*] Ingesting video {video_id}...")
info = {}
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    try:
        info = ydl.extract_info(url, download=True)
    except Exception as e:
        print(f"[!] Warning on download/extract: {e}")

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
print(f"[+] Comments collected: {len(comments)}")
with open(os.path.join(dados_dir, f"comments_{video_id}.json"), "w", encoding="utf-8") as f:
    json.dump(comments, f, ensure_ascii=False, indent=2)

print(f"[+] Title: {info.get('title')}")
print(f"[+] Channel: {info.get('uploader')}")
print(f"[+] Duration: {info.get('duration')}s")

# Parse subtitle VTT if available
vtt_file = os.path.join(dados_dir, f"{video_id}.pt.vtt")
if not os.path.exists(vtt_file):
    vtt_file = os.path.join(dados_dir, f"{video_id}.pt-BR.vtt")

txt_path = os.path.join(dados_dir, f"transcript_{video_id}.txt")

if os.path.exists(vtt_file):
    with open(vtt_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    ts_pattern = re.compile(r'(\d{2}:\d{2}:\d{2})\.\d{3} -->')
    seen_texts = set()
    formatted_lines = []
    current_ts = "00:00:00"

    for line in lines:
        line_clean = line.strip()
        if not line_clean or line_clean.startswith('WEBVTT') or line_clean.startswith('Kind:') or line_clean.startswith('Language:'):
            continue
        match = ts_pattern.search(line_clean)
        if match:
            current_ts = match.group(1)
        else:
            cleaned = re.sub(r'<[^>]+>', '', line_clean).strip()
            if cleaned and cleaned not in seen_texts:
                seen_texts.add(cleaned)
                formatted_lines.append(f"[{current_ts}] {cleaned}")

    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(formatted_lines))
    print(f"[+] Transcript formatted: {len(formatted_lines)} lines in {txt_path}")
else:
    print(f"[!] VTT file not found at {vtt_file}")

# 2. Search for videos criticizing Engenheiro Leo
print("\n[*] Searching for videos criticizing 'Engenheiro Leo'...")
search_queries = [
    "critica engenheiro leo",
    "engenheiro leo exposed",
    "monark engenheiro leo",
    "treta engenheiro leo",
]

found_videos = []
search_opts = {
    'skip_download': True,
    'quiet': True,
    'extract_flat': True,
}

for q in search_queries:
    print(f"[*] Query: {q}")
    with yt_dlp.YoutubeDL(search_opts) as ydl:
        try:
            res = ydl.extract_info(f"ytsearch5:{q}", download=False)
            for entry in res.get('entries', []):
                v_data = {
                    "id": entry.get("id"),
                    "title": entry.get("title"),
                    "uploader": entry.get("uploader"),
                    "url": f"https://www.youtube.com/watch?v={entry.get('id')}",
                    "duration": entry.get("duration"),
                    "view_count": entry.get("view_count"),
                }
                if v_data not in found_videos and entry.get("id"):
                    found_videos.append(v_data)
        except Exception as e:
            print(f"[!] Erro na busca '{q}': {e}")

search_out_path = os.path.join(dados_dir, "busca_engenheiro_leo.json")
with open(search_out_path, "w", encoding="utf-8") as f:
    json.dump(found_videos, f, ensure_ascii=False, indent=2)

print(f"[+] Total videos found about 'Engenheiro Leo': {len(found_videos)}")
for i, v in enumerate(found_videos[:10], 1):
    print(f"{i}. [{v['id']}] {v['title']} ({v['uploader']})")
