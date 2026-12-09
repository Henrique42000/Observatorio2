import sys
import json
import yt_dlp

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

vids = ['B5IoVzKGc4w', 'en6Zor-1050', 'xW2jI0Pa-rM']

for v in vids:
    url = f'https://www.youtube.com/watch?v={v}'
    ydl_opts = {
        'skip_download': True,
        'getcomments': True,
        'extractor_args': {'youtube': {'max_comments': ['30']}},
        'quiet': True
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            comments = []
            if 'comments' in info and info['comments']:
                for c in info['comments'][:30]:
                    comments.append({
                        'author': c.get('author'),
                        'text': c.get('text'),
                        'like_count': c.get('like_count', 0)
                    })
            with open(f'dados/comments_{v}.json', 'w', encoding='utf-8') as f:
                json.dump(comments, f, ensure_ascii=False, indent=2)
            print(f"✅ Comentários de {v}: {len(comments)} salvos.")
            
            with open(f'dados/description_{v}.txt', 'w', encoding='utf-8') as f:
                f.write(info.get('description', ''))
    except Exception as e:
        print(f"❌ Erro em comentários {v}: {e}")
