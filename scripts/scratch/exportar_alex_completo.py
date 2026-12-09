import os
import json
import sys
import glob

sys.stdout.reconfigure(encoding='utf-8')

author_id = 'UCg-8LQQaSUADLNlXE47YLFQ'
handle = 'alex-d1f5e'

all_files = glob.glob('dados/**', recursive=True)
comments_found = []
mentions_found = []

for fp in all_files:
    if not os.path.isfile(fp):
        continue
    if not (fp.endswith('.json') or fp.endswith('.jsonl')):
        continue
    if 'base_contas' in fp or 'candidatos' in fp or 'forense' in fp:
        continue

    fname = os.path.basename(fp)
    
    if fp.endswith('.jsonl'):
        try:
            with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    line = line.strip()
                    if not line: continue
                    if author_id in line or handle in line.lower():
                        obj = json.loads(line)
                        a_id = obj.get('author_id') or obj.get('channel_id') or obj.get('authorExternalChannelId') or ''
                        a_name = obj.get('author_name') or obj.get('author') or obj.get('authorName') or ''
                        msg = obj.get('message') or obj.get('text') or ''
                        likes = obj.get('likes', 0)
                        t = obj.get('timestamp') or obj.get('time') or ''
                        
                        entry = {
                            'arquivo': fp,
                            'fonte': fname,
                            'tipo': 'Live Chat',
                            'autor': a_name,
                            'autor_id': a_id,
                            'texto': msg,
                            'curtidas': likes,
                            'timestamp': str(t)
                        }
                        if a_id == author_id or handle in str(a_name).lower():
                            comments_found.append(entry)
                        else:
                            mentions_found.append(entry)
        except Exception:
            pass

    elif fp.endswith('.json'):
        try:
            with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                if author_id not in content and handle not in content.lower():
                    continue
                f.seek(0)
                data = json.load(f)
                items = []
                if isinstance(data, list):
                    items = data
                elif isinstance(data, dict):
                    if 'comments' in data and isinstance(data['comments'], list):
                        items = data['comments']
                    elif 'items' in data and isinstance(data['items'], list):
                        items = data['items']
                    else:
                        items = [data]
                
                for it in items:
                    txt_it = json.dumps(it, ensure_ascii=False)
                    if author_id in txt_it or handle in txt_it.lower():
                        a_id = it.get('author_id') or it.get('channel_id') or it.get('cid') or it.get('authorChannelId', {}).get('value', '') if isinstance(it.get('authorChannelId'), dict) else it.get('authorChannelId', '')
                        a_name = it.get('author') or it.get('author_name') or it.get('authorDisplayName', '')
                        text = it.get('text') or it.get('content') or it.get('comment') or it.get('textDisplay', '')
                        likes = it.get('votes') or it.get('likes') or it.get('like_count') or it.get('likeCount', 0)
                        t = it.get('time') or it.get('published_at') or it.get('timestamp') or it.get('publishedAt', '')
                        
                        entry = {
                            'arquivo': fp,
                            'fonte': fname,
                            'tipo': 'Comentário de Vídeo',
                            'autor': a_name,
                            'autor_id': a_id,
                            'texto': text,
                            'curtidas': likes,
                            'timestamp': str(t)
                        }
                        if a_id == author_id or handle in str(a_name).lower():
                            comments_found.append(entry)
                        else:
                            mentions_found.append(entry)
        except Exception:
            pass

# Deduplicar mantendo todas as fontes distintas
dedup = []
seen = set()
for c in comments_found:
    key = (c['fonte'], c['texto'], c['timestamp'])
    if key not in seen:
        seen.add(key)
        dedup.append(c)

output_data = {
    'perfil': '@Alex-d1f5e',
    'author_id': author_id,
    'total_comentarios_encontrados': len(dedup),
    'fontes_distintas': list(set(c['fonte'] for c in dedup)),
    'comentarios': dedup,
    'mencoes_terceiros': mentions_found
}

with open('dados/dossie_comentarios_alex_d1f5e.json', 'w', encoding='utf-8') as f:
    json.dump(output_data, f, ensure_ascii=False, indent=2)

print(f"Salvo em dados/dossie_comentarios_alex_d1f5e.json com {len(dedup)} comentários únicos!")

# Mostrar agrupado por fonte
fontes = {}
for c in dedup:
    fontes.setdefault(c['fonte'], []).append(c)

for f, coms in fontes.items():
    print(f"\n=======================================================")
    print(f"FONTE: {f} ({len(coms)} comentários)")
    print(f"=======================================================")
    for idx, c in enumerate(coms, 1):
        print(f"[{idx}] Likes: {c['curtidas']} | Data: {c['timestamp']}")
        print(f"    {c['texto']}")
