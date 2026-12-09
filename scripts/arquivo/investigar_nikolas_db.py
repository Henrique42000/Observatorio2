import sqlite3
import sys

sys.stdout.reconfigure(encoding='utf-8')

conn = sqlite3.connect('dados/banco_perfis_audiencia.db')
cur = conn.cursor()

query = '''
SELECT author_id, author_name, total_comentarios, total_canais_frequentados, canal_predominante, imc_score, arqueotipo_comportamental, na_watchlist
FROM perfis_autores
WHERE lower(author_name) LIKE '%nikolas%'
   OR lower(author_name) LIKE '%nicolas%'
   OR lower(author_name) LIKE '%hipot%'
ORDER BY imc_score DESC, total_comentarios DESC
'''

rows = cur.execute(query).fetchall()
print(f"Total matches in DB: {len(rows)}")
for r in rows:
    print(f"ID: {r[0]} | Nome: {r[1]} | Comentários: {r[2]} | Canais: {r[3]} | Canal Predom: {r[4]} | IMC: {r[5]} | Arquétipo: {r[6]} | Watchlist: {r[7]}")

conn.close()
