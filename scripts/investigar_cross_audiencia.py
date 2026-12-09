import sqlite3
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

conn = sqlite3.connect('dados/banco_perfis_audiencia.db')
cur = conn.cursor()

with open('dados/comments/comments_R_rks4_zRhk.json', encoding='utf-8') as f:
    comments = json.load(f)

authors = set(c.get('author') for c in comments if c.get('author'))
print(f"Total autores únicos no vídeo: {len(authors)}")

# Check against perfis_autores
cur.execute("""
    SELECT author_name, total_comentarios, total_canais_frequentados, canal_predominante, 
           arqueotipo_comportamental, na_watchlist, imc_score, polo_politico
    FROM perfis_autores
    WHERE author_name IN ({seq})
    ORDER BY total_comentarios DESC
""".format(seq=','.join(['?']*len(authors))), list(authors))

matched_profiles = cur.fetchall()
print(f"Autores presentes no banco histórico: {len(matched_profiles)}")

# Breakdown of arqueotipos
arq_count = {}
watchlist_hits = []
for p in matched_profiles:
    aname, tot_comm, tot_can, can_pred, arq, in_watch, imc, polo = p
    arq_count[arq] = arq_count.get(arq, 0) + 1
    if in_watch or (imc and imc > 50):
        watchlist_hits.append(p)

print("\nArqueótipos comportamentais dos autores deste vídeo:")
for arq, cnt in sorted(arq_count.items(), key=lambda x: x[1], reverse=True):
    print(f"  - {arq}: {cnt}")

print(f"\nContas na Watchlist / Alto IMC detectadas no banco: {len(watchlist_hits)}")
for p in watchlist_hits[:15]:
    print(f"  🚨 {p[0]} | IMC: {p[6]} | Polo: {p[7]} | Arqueotipo: {p[4]} | Total coms no banco: {p[1]} | Predominante: {p[3]}")

# Top multi-canal authors
cur.execute("""
    SELECT author_name, total_canais_frequentados, canal_predominante, total_comentarios, arqueotipo_comportamental
    FROM perfis_autores
    WHERE author_name IN ({seq}) AND total_canais_frequentados > 1
    ORDER BY total_canais_frequentados DESC, total_comentarios DESC
""".format(seq=','.join(['?']*len(authors))), list(authors))

multi_channel = cur.fetchall()
print(f"\nAutores multi-canal (>1 canal no histórico): {len(multi_channel)}")
for m in multi_channel[:10]:
    # find which channels they frequent
    cur.execute("SELECT canal_nome, qtd_comentarios FROM perfil_canal_detalhe WHERE author_name = ?", (m[0],))
    cans = cur.fetchall()
    cans_str = ", ".join([f"{c[0]} ({c[1]}x)" for c in cans])
    print(f"  - {m[0]} ({m[1]} canais, {m[3]} msgs): {cans_str}")
