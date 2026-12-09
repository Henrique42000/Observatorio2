import sqlite3
import sys

sys.stdout.reconfigure(encoding='utf-8')
conn = sqlite3.connect('dados/banco_perfis_audiencia.db')
conn.row_factory = sqlite3.Row
c = conn.cursor()

print("=== COMENTÁRIOS MAIS CURTIDOS POR CANAL ===")
c.execute('''
    SELECT canal_nome, author_name, comentario_mais_curtido, max_curtidas 
    FROM perfil_canal_detalhe 
    WHERE max_curtidas > 10 
    ORDER BY max_curtidas DESC 
    LIMIT 25;
''')
for r in c.fetchall():
    txt = r["comentario_mais_curtido"].replace('\n', ' ')
    print(f"[{r['canal_nome']}] @{r['author_name']} ({r['max_curtidas']} 👍): {txt}")

print("\n=== EXEMPLOS DE COMENTÁRIOS DA WATCHLIST ===")
c.execute('''
    SELECT p.canal_predominante, p.author_name, p.top_comentario_texto, p.top_comentario_likes, p.polo_politico
    FROM perfis_autores p
    WHERE p.na_watchlist = 1 AND p.top_comentario_texto != ''
    ORDER BY p.top_comentario_likes DESC
    LIMIT 15;
''')
for r in c.fetchall():
    txt = r["top_comentario_texto"].replace('\n', ' ')
    print(f"[{r['canal_predominante']} | {r['polo_politico']}] @{r['author_name']} ({r['top_comentario_likes']} 👍): {txt}")
