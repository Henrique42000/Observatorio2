import os
import glob
import datetime
import json
import re

now = datetime.datetime.now()
cutoff = now - datetime.timedelta(days=3)

print(f"Data atual: {now.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Cutoff (3 dias atrás): {cutoff.strftime('%Y-%m-%d %H:%M:%S')}")

# 1. Checar relatorios criados/modificados nos ultimos 3 dias
rels = glob.glob('relatorios/**/*.md', recursive=True) + glob.glob('relatorios/*.md')
print("\n=== RELATORIOS MODIFICADOS/CRIADOS NOS ÚLTIMOS 3 DIAS ===")
vids_from_reports = set()
for r in rels:
    mtime = datetime.datetime.fromtimestamp(os.path.getmtime(r))
    if mtime >= cutoff:
        # extrair ID do video se existir
        m = re.search(r'([A-Za-z0-9_-]{11})', os.path.basename(r))
        if m:
            vids_from_reports.add(m.group(1))
        print(f"{mtime.strftime('%Y-%m-%d %H:%M')} | {r}")

# 2. Checar arquivos de comentarios criados ou modificados nos ultimos 3 dias
comment_files = glob.glob('dados/comments_*.json') + glob.glob('dados/comentarios_*.json') + \
                glob.glob('dados/comments/comments_*.json') + glob.glob('dados/comments/comentarios_*.json')

vids_from_comments = set()
vids_comment_info = {}
for f in comment_files:
    mtime = datetime.datetime.fromtimestamp(os.path.getmtime(f))
    ctime = datetime.datetime.fromtimestamp(os.path.getctime(f))
    dt = max(mtime, ctime)
    if dt >= cutoff:
        m = re.search(r'(?:comments_|comentarios_)([A-Za-z0-9_-]{11})\.json', f)
        if m:
            vid = m.group(1)
            vids_from_comments.add(vid)
            try:
                with open(f, 'r', encoding='utf-8') as fh:
                    d = json.load(fh)
                    cnt = len(d) if isinstance(d, list) else len(d.get('comments', []))
            except Exception:
                cnt = 0
            if vid not in vids_comment_info or dt > vids_comment_info[vid]['dt']:
                vids_comment_info[vid] = {'dt': dt, 'cnt': cnt, 'file': f}

# 3. Checar metadados em dados/meta/ e dados/comments/*.info.json
meta_files = glob.glob('dados/meta/*.json') + glob.glob('dados/comments/*.info.json')
vids_from_meta = set()
for mf in meta_files:
    mtime = datetime.datetime.fromtimestamp(os.path.getmtime(mf))
    ctime = datetime.datetime.fromtimestamp(os.path.getctime(mf))
    dt = max(mtime, ctime)
    if dt >= cutoff:
        m = re.search(r'(?:meta_|comments_)?([A-Za-z0-9_-]{11})(?:\.info)?\.json', os.path.basename(mf))
        if m:
            vids_from_meta.add(m.group(1))

# 4. Checar transcricoes em dados/transcript_*.txt
transcripts = glob.glob('dados/transcript_*.txt')
vids_from_transcripts = set()
for t in transcripts:
    mtime = datetime.datetime.fromtimestamp(os.path.getmtime(t))
    ctime = datetime.datetime.fromtimestamp(os.path.getctime(t))
    dt = max(mtime, ctime)
    if dt >= cutoff:
        m = re.search(r'transcript_([A-Za-z0-9_-]{11})\.txt', os.path.basename(t))
        if m:
            vids_from_transcripts.add(m.group(1))

# 5. Checar forense em dados/forense_*.json
forenses = glob.glob('dados/forense_*.json')
vids_from_forense = set()
for fo in forenses:
    mtime = datetime.datetime.fromtimestamp(os.path.getmtime(fo))
    ctime = datetime.datetime.fromtimestamp(os.path.getctime(fo))
    dt = max(mtime, ctime)
    if dt >= cutoff:
        m = re.search(r'forense_([A-Za-z0-9_-]{11})\.json', os.path.basename(fo))
        if m:
            vids_from_forense.add(m.group(1))

# Unir todos os vídeos coletados / analisados nos últimos 3 dias
all_vids_3dias = sorted(vids_from_comments | vids_from_reports | vids_from_meta | vids_from_transcripts | vids_from_forense)

print(f"\n==========================================")
print(f"TOTAL DE VÍDEOS IDENTIFICADOS NOS ÚLTIMOS 3 DIAS: {len(all_vids_3dias)}")
print(f" - Em arquivos de comentários: {len(vids_from_comments)}")
print(f" - Em relatórios: {len(vids_from_reports)}")
print(f" - Em metadados: {len(vids_from_meta)}")
print(f" - Em transcrições: {len(vids_from_transcripts)}")
print(f" - Em análises forenses: {len(vids_from_forense)}")
print(f"==========================================")

# Detalhes dos vídeos
for vid in all_vids_3dias:
    info = vids_comment_info.get(vid, {})
    cnt = info.get('cnt', 'N/D')
    dt_str = info.get('dt', datetime.datetime.min).strftime('%Y-%m-%d %H:%M') if 'dt' in info else 'sem comment recente'
    print(f"ID: {vid} | Comments: {cnt} | Ultima Modif: {dt_str}")
