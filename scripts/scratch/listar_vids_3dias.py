import glob, os, datetime, re, json

now = datetime.datetime.now()
cutoff = now - datetime.timedelta(days=3)

# 1. Comentários
vids = {}
for pattern in ['dados/comments/comments_*.json', 'dados/comments/comentarios_*.json', 'dados/comments_*.json', 'dados/comentarios_*.json']:
    for f in glob.glob(pattern):
        mtime = datetime.datetime.fromtimestamp(os.path.getmtime(f))
        ctime = datetime.datetime.fromtimestamp(os.path.getctime(f))
        dt = max(mtime, ctime)
        if dt >= cutoff:
            m = re.search(r'(?:comments_|comentarios_)([A-Za-z0-9_-]{11})\.json', f)
            if m:
                vid = m.group(1)
                # contar comentários dentro do arquivo
                try:
                    with open(f, 'r', encoding='utf-8') as fh:
                        data = json.load(fh)
                        count = len(data) if isinstance(data, list) else len(data.get('comments', []))
                except Exception:
                    count = 0
                if vid not in vids or dt > vids[vid]['dt']:
                    vids[vid] = {'file': f, 'dt': dt, 'size': os.path.getsize(f), 'count': count}

print(f"Total de vídeos com comentários coletados/modificados nos últimos 3 dias: {len(vids)}")
for vid, info in sorted(vids.items(), key=lambda x: x[1]['dt'], reverse=True):
    print(f"{info['dt'].strftime('%Y-%m-%d %H:%M')} | {vid} | {info['count']} comments | {info['file']}")
