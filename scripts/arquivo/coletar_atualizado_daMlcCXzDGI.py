import yt_dlp
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

video_id = "daMlcCXzDGI"
url = f"https://www.youtube.com/watch?v={video_id}"

print(f"[*] Iniciando coleta atualizada de metadados e comentários para {video_id}...")

ydl_opts = {
    'getcomments': True,
    'skip_download': True,
    'quiet': False,
    'extract_flat': False
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=False)

meta = {
    "id": info.get("id"),
    "title": info.get("title"),
    "uploader": info.get("uploader"),
    "uploader_id": info.get("uploader_id"),
    "uploader_url": info.get("uploader_url"),
    "upload_date": info.get("upload_date"),
    "duration": info.get("duration"),
    "view_count": info.get("view_count"),
    "like_count": info.get("like_count"),
    "comment_count": info.get("comment_count"),
    "description": info.get("description"),
    "tags": info.get("tags")
}

comments = info.get("comments", [])
print(f"[+] Metadados obtidos:")
print(f"    Título: {meta['title']}")
print(f"    Visualizações: {meta['view_count']}")
print(f"    Likes: {meta['like_count']}")
print(f"    Comentários informados: {meta['comment_count']}")
print(f"    Comentários brutos baixados: {len(comments)}")

# Format comments to match standard structure
formatted_comments = []
for c in comments:
    formatted_comments.append({
        "id": c.get("id"),
        "author": c.get("author"),
        "author_id": c.get("author_id"),
        "text": c.get("text"),
        "likes": c.get("like_count", 0),
        "timestamp": c.get("timestamp"),
        "parent_id": c.get("parent"),
        "is_reply": c.get("parent") != "root" and c.get("parent") is not None
    })

# Save metadata
with open("dados/meta_daMlcCXzDGI.json", "w", encoding="utf-8") as f:
    json.dump(meta, f, indent=2, ensure_ascii=False)

with open("dados/meta/meta_daMlcCXzDGI.json", "w", encoding="utf-8") as f:
    json.dump(meta, f, indent=2, ensure_ascii=False)

# Save comments
with open("dados/comments/comments_daMlcCXzDGI.json", "w", encoding="utf-8") as f:
    json.dump(formatted_comments, f, indent=2, ensure_ascii=False)

print(f"✅ Arquivos atualizados com sucesso!")
print(f"    - dados/meta_daMlcCXzDGI.json")
print(f"    - dados/comments/comments_daMlcCXzDGI.json ({len(formatted_comments)} comentários salvos)")
