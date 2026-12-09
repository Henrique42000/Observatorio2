import sys
import json
import os

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/base_contas_inorganicas_bots.json', encoding='utf-8') as f:
    db_contas = json.load(f)

with open('dados/comments/comments_R_rks4_zRhk.json', encoding='utf-8') as f:
    comments = json.load(f)

print(f"Total na base inorgânica: {len(db_contas)}")

hits = {}
for c in comments:
    author = c.get('author')
    if author in db_contas:
        if author not in hits:
            hits[author] = {'info': db_contas[author], 'comments': []}
        hits[author]['comments'].append(c)

print(f"Total de perfis únicos da watchlist detectados: {len(hits)}")
for author, data in hits.items():
    print(f"\n--- AUTOR: {author} (Msgs: {len(data['comments'])}) ---")
    print(f"Dados cadastrados: {data['info']}")
    for cm in data['comments']:
        print(f"  [{cm.get('time')}] [Likes: {cm.get('likes')}] {cm.get('text')}")
