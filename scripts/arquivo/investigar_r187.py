import json
import sqlite3
import sys

sys.stdout.reconfigure(encoding='utf-8')

vid = 'pxmIgiXxiHs'

with open(f'dados/comments/comments_{vid}.json', encoding='utf-8') as f:
    comments = json.load(f)

with open(f'dados/forense/forense_{vid}.json', encoding='utf-8') as f:
    forense = json.load(f)

with open(f'dados/transcripts/transcript_{vid}.txt', encoding='utf-8') as f:
    text = f.read()

total_chars = len(text)
total_seconds = 1460  # 24m 20s
chunks = [c.strip() for c in text.split('>>') if c.strip()]

print(f"Total chunks: {len(chunks)} | Total chars: {total_chars}")

curr = 0
for i, c in enumerate(chunks):
    sec = int((curr / total_chars) * total_seconds)
    curr += len(c)
    m, s = divmod(sec, 60)
    if i in [0, 1, 3, 5, 8, 12, 16, 20, 25, 30, 35, 40] or 'Glenda' in c or 'Renan' in c or 'Metrópoles' in c:
        print(f"[{m:02d}:{s:02d}] Bloco {i+1}: {c[:160]}...\n")

# Top comments by likes
sorted_c = sorted(comments, key=lambda x: int(x.get('likes') or 0), reverse=True)
print("\n=== TOP 10 COMENTÁRIOS POR LIKES ===")
for i, c in enumerate(sorted_c[:10], 1):
    print(f"{i}. [{c.get('likes')} likes] {c.get('author')}: {c.get('text')[:150]}...")

# DB Watchlist / Cross channel lookup
conn = sqlite3.connect('dados/banco_perfis_audiencia.db')
cur = conn.cursor()

authors = list(set(c.get('author') for c in comments if c.get('author')))
cur.execute("""
    SELECT author_name, total_comentarios, total_canais_frequentados, canal_predominante, 
           arqueotipo_comportamental, na_watchlist, imc_score, polo_politico
    FROM perfis_autores
    WHERE author_name IN ({seq})
    ORDER BY total_comentarios DESC
""".format(seq=','.join(['?']*len(authors))), authors)

matched = cur.fetchall()
print(f"\nTotal autores únicos no vídeo: {len(authors)}")
print(f"Autores no banco histórico: {len(matched)}")

wl = [p for p in matched if p[5] or (p[6] and p[6] >= 50)]
print(f"Contas na Watchlist / Alto IMC: {len(wl)}")
for p in wl[:10]:
    print(f"  🚨 {p[0]} | IMC: {p[6]} | Polo: {p[7]} | Arqueotipo: {p[4]} | Total msgs: {p[1]} | Predominante: {p[3]}")
