import sys
import json
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

urls = [
    'https://www.youtube.com/watch?v=qXe_wPcpkg8',
    'https://www.youtube.com/watch?v=e4L2JZ2IiJ8',
    'https://www.youtube.com/watch?v=jrASkbBOn2o'
]

for u in urls:
    res = subprocess.run(['python', '-m', 'yt_dlp', '--dump-json', '--skip-download', '--no-playlist', u], capture_output=True, text=True, encoding='utf-8', errors='ignore')
    if res.returncode == 0:
        d = json.loads(res.stdout)
        vid = d.get('id')
        uploader = d.get('uploader')
        title = d.get('title')
        duration = d.get('duration')
        views = d.get('view_count')
        comments = d.get('comment_count')
        print(f"ID: {vid} | Canal: {uploader} | Views: {views} | Comms: {comments} | Dur: {duration}s | Titulo: {title}")
    else:
        print(f"Erro ao obter {u}: {res.stderr[:200]}")
