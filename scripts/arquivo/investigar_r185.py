import sys
import json
import sqlite3
import os

sys.stdout.reconfigure(encoding='utf-8')

vid = 'R_rks4_zRhk'
comments_file = f'dados/comments/comments_{vid}.json'
meta_file = f'dados/meta/meta_{vid}.json'
forense_file = f'dados/forense/forense_{vid}.json'
db_file = 'dados/observatorio_central.db'

with open(comments_file, encoding='utf-8') as f:
    comments = json.load(f)

with open(meta_file, encoding='utf-8') as f:
    meta = json.load(f)

with open(forense_file, encoding='utf-8') as f:
    forense = json.load(f)

print(f"Vídeo: {meta['title']}")
print(f"Canal: {meta['channel']} ({meta['channel_id']})")
print(f"Total comentários: {len(comments)}")

# DB watchlist lookup
conn = sqlite3.connect(db_file)
cur = conn.cursor()

# Get all tables
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [r[0] for r in cur.fetchall()]
print(f"Tabelas DB: {tables}")

# Check comments against database if table exists
if 'perfis_monitorados' in tables:
    cur.execute("SELECT author_id, author_name, imc, polo, rotulo, notas FROM perfis_monitorados")
    monitored = {r[0]: r for r in cur.fetchall()}
    print(f"Total perfis na base monitorada: {len(monitored)}")
    
    hits = []
    for c in comments:
        aid = c.get('author_id')
        aname = c.get('author')
        if aid in monitored or aname in monitored:
            pinfo = monitored.get(aid) or monitored.get(aname)
            hits.append((c, pinfo))
    print(f"Hits na base monitorada: {len(hits)}")
    for c, p in hits[:10]:
        print(f"  - Autor: {c.get('author')} | IMC: {p[2]} | Polo: {p[3]} | Rotulo: {p[4]} | Texto: {c.get('text')[:100]}...")

# Top comments by likes
print("\n=== TOP 10 COMENTÁRIOS POR LIKES ===")
sorted_by_likes = sorted(comments, key=lambda x: int(x.get('likes') or 0), reverse=True)
for i, c in enumerate(sorted_by_likes[:10], 1):
    print(f"{i}. [{c.get('likes')} likes] {c.get('author')}: {c.get('text')[:150]}...")

# Check themes in comments
print("\n=== ANÁLISE TEMÁTICA RÁPIDA DOS COMENTÁRIOS ===")
words = {'nando': 0, 'mbl': 0, 'renan': 0, 'direita': 0, 'nazis': 0, 'fascis': 0, 'kim': 0, 'arthur': 0, 'chupa': 0, 'comunista': 0, 'bolsonaro': 0}
for c in comments:
    t = c.get('text', '').lower()
    for w in words:
        if w in t:
            words[w] += 1
for w, count in sorted(words.items(), key=lambda x: x[1], reverse=True):
    print(f"  Palavra '{w}': {count} ocorrências ({count/len(comments)*100:.1f}%)")
