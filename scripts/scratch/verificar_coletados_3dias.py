import os
import glob
import datetime
import json
import re

now = datetime.datetime.now()
cutoff = now - datetime.timedelta(days=3)

# 1. Checar todos os arquivos de comentários
comment_files = glob.glob('dados/comments_*.json') + glob.glob('dados/comentarios_*.json') + \
                glob.glob('dados/comments/comments_*.json') + glob.glob('dados/comments/comentarios_*.json')

recent_files = []
for f in comment_files:
    mtime = datetime.datetime.fromtimestamp(os.path.getmtime(f))
    ctime = datetime.datetime.fromtimestamp(os.path.getctime(f))
    vid_id = re.search(r'(?:comments_|comentarios_)([A-Za-z0-9_-]{11})\.json', f)
    vid = vid_id.group(1) if vid_id else None
    
    if mtime >= cutoff or ctime >= cutoff:
        recent_files.append({
            'video_id': vid,
            'file': f,
            'mtime': mtime,
            'ctime': ctime,
            'size': os.path.getsize(f)
        })

print(f"Total de arquivos de comentários: {len(comment_files)}")
print(f"Arquivos nos últimos 3 dias (desde {cutoff.strftime('%Y-%m-%d %H:%M')}): {len(recent_files)}")
for r in sorted(recent_files, key=lambda x: max(x['mtime'], x['ctime']), reverse=True):
    print(f"[{r['video_id']}] mtime: {r['mtime'].strftime('%Y-%m-%d %H:%M')} | ctime: {r['ctime'].strftime('%Y-%m-%d %H:%M')} | {r['file']} ({r['size']} bytes)")

# 2. Checar vídeos com upload_date ou coletados nos últimos 3 dias em meta ou mapa
print("\n--- Checando vídeos com upload recente ou metadados recentes ---")
meta_files = glob.glob('dados/meta/*.json') + glob.glob('dados/comments/*.info.json')
meta_recent = []
for mf in meta_files:
    try:
        with open(mf, 'r', encoding='utf-8') as fh:
            data = json.load(fh)
            # data pode ser info_dict do yt-dlp
            vid = data.get('id')
            up_date = data.get('upload_date') # YYYYMMDD
            mtime = datetime.datetime.fromtimestamp(os.path.getmtime(mf))
            ctime = datetime.datetime.fromtimestamp(os.path.getctime(mf))
            if mtime >= cutoff or ctime >= cutoff:
                meta_recent.append({
                    'video_id': vid,
                    'file': mf,
                    'upload_date': up_date,
                    'title': data.get('title'),
                    'mtime': mtime
                })
    except Exception:
        pass

print(f"Metadados modificados nos últimos 3 dias: {len(meta_recent)}")
for mr in meta_recent[:20]:
    print(f"[{mr['video_id']}] Upload: {mr['upload_date']} | Title: {mr['title'][:40]} | File: {mr['file']}")
