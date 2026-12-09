import sys
import json
import yt_dlp

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

vids = ['B5IoVzKGc4w', 'en6Zor-1050', 'xW2jI0Pa-rM']
ydl_opts = {'skip_download': True, 'quiet': True}

for v in vids:
    url = f'https://www.youtube.com/watch?v={v}'
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            data = {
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
                'description': info.get('description', '')[:500]
            }
            with open(f'dados/info_{v}.json', 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"✅ {v}: {data['title']} | Canal: {data['uploader']} | Duracao: {data['duration']}s | Views: {data['view_count']}")
    except Exception as e:
        print(f"❌ Erro em {v}: {e}")
