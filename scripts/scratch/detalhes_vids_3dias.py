import os
import glob
import datetime
import json
import re
import sys

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

now = datetime.datetime.now()
cutoff = now - datetime.timedelta(days=3)

# Buscar todos os arquivos de comentários dos últimos 3 dias
comment_files = glob.glob('dados/comments/comments_*.json') + glob.glob('dados/comments/comentarios_*.json') + \
                glob.glob('dados/comments_*.json') + glob.glob('dados/comentarios_*.json')

vids = {}
for f in comment_files:
    mtime = datetime.datetime.fromtimestamp(os.path.getmtime(f))
    ctime = datetime.datetime.fromtimestamp(os.path.getctime(f))
    dt = max(mtime, ctime)
    if dt >= cutoff:
        m = re.search(r'(?:comments_|comentarios_)([A-Za-z0-9_-]{11})\.json', f)
        if m:
            vid = m.group(1)
            try:
                with open(f, 'r', encoding='utf-8') as fh:
                    d = json.load(fh)
                    cnt = len(d) if isinstance(d, list) else len(d.get('comments', []))
            except Exception:
                cnt = 0
            if vid not in vids or dt > vids[vid]['dt']:
                vids[vid] = {'file': f, 'dt': dt, 'cnt': cnt}

print(f"Total de vídeos encontrados com comentários nos últimos 3 dias: {len(vids)}")

# Obter metadados
results = []
for vid, info in vids.items():
    meta_path = f"dados/meta/meta_{vid}.json"
    if not os.path.exists(meta_path):
        meta_path = f"dados/meta/{vid}.json"
    title = "Sem Título"
    channel = "Desconhecido"
    upload_date = "N/D"
    declared_comments = "N/D"
    if os.path.exists(meta_path):
        try:
            with open(meta_path, 'r', encoding='utf-8') as fh:
                mdata = json.load(fh)
                title = mdata.get('title', title)
                channel = mdata.get('channel', mdata.get('uploader', channel))
                upload_date = mdata.get('upload_date', upload_date)
                declared_comments = mdata.get('comment_count_declared', mdata.get('comment_count', declared_comments))
        except Exception:
            pass
    results.append({
        'vid': vid,
        'dt': info['dt'],
        'cnt': info['cnt'],
        'declared': declared_comments,
        'title': title,
        'channel': channel,
        'file': info['file']
    })

# Ordenar por data mais recente
results.sort(key=lambda x: x['dt'], reverse=True)

for r in results:
    dt_str = r['dt'].strftime('%Y-%m-%d %H:%M')
    print(f"[{r['vid']}] ({dt_str}) | Atual: {r['cnt']} coms (Decl: {r['declared']}) | {r['channel'][:20]} | {r['title'][:40]}")
