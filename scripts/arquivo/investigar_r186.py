import json
import sqlite3
import sys

sys.stdout.reconfigure(encoding='utf-8')

vid = 'TYTm0PVr3TQ'

with open(f'dados/comments/comments_{vid}.json', encoding='utf-8') as f:
    comments = json.load(f)

with open(f'dados/forense/forense_{vid}.json', encoding='utf-8') as f:
    forense = json.load(f)

print(f"Total de comentários: {len(comments)}")

# Top comments by likes
sorted_c = sorted(comments, key=lambda x: int(x.get('likes') or 0), reverse=True)
print("\n=== TOP 10 COMENTÁRIOS POR LIKES ===")
for i, c in enumerate(sorted_c[:10], 1):
    print(f"{i}. [{c.get('likes')} likes] {c.get('author')}: {c.get('text')[:150]}...")

# Check cross-channel and watchlist in banco_perfis_audiencia.db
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

# Watchlist / High IMC
wl = [p for p in matched if p[5] or (p[6] and p[6] >= 50)]
print(f"Contas na Watchlist / Alto IMC: {len(wl)}")
for p in wl[:10]:
    print(f"  🚨 {p[0]} | IMC: {p[6]} | Polo: {p[7]} | Arqueotipo: {p[4]} | Total msgs: {p[1]} | Predominante: {p[3]}")

# Cross channel
multi = [p for p in matched if p[2] > 1]
print(f"\nAutores multi-canal (>1 canal): {len(multi)}")
for m in multi[:5]:
    cur.execute("SELECT canal_nome, qtd_comentarios FROM perfil_canal_detalhe WHERE author_name = ?", (m[0],))
    cans = cur.fetchall()
    cans_str = ", ".join([f"{c[0]} ({c[1]}x)" for c in cans])
    print(f"  - {m[0]} ({m[1]} canais, {m[3]} msgs): {cans_str}")

# Thematic words
print("\n=== ANÁLISE TEMÁTICA ===")
words = {'nando': 0, 'mbl': 0, 'arthur': 0, 'petry': 0, 'renato': 0, 'renan': 0, 'exposed': 0, 'costenaro': 0, 'nazis': 0, 'glenda': 0, 'spectro': 0}
for c in comments:
    t = c.get('text', '').lower()
    for w in words:
        if w in t:
            words[w] += 1
for w, cnt in sorted(words.items(), key=lambda x: x[1], reverse=True):
    print(f"  '{w}': {cnt} ({cnt/len(comments)*100:.1f}%)")
