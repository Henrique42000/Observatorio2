import sqlite3
import json
import sys
import glob
import os

sys.stdout.reconfigure(encoding='utf-8')

# 1. Carregar contas suspeitas da base_contas_inorganicas_bots.json
with open('dados/base_contas_inorganicas_bots.json', 'r', encoding='utf-8') as f:
    base_bots = json.load(f)

contas_suspeitas = base_bots.get('contas_inorganicas', [])
print(f"Total de contas na base_contas_inorganicas_bots.json: {len(contas_suspeitas)}")

# Mapear nomes e metadados
suspect_dict = {}
for c in contas_suspeitas:
    name = c.get('author_name', '')
    if name:
        suspect_dict[name.lower()] = c
        suspect_dict[name.lower().lstrip('@')] = c

print(f"Dicionario de busca criado com {len(suspect_dict)} chaves.")

# 2. Conectar ao SQLite banco_perfis_audiencia.db
conn = sqlite3.connect('dados/banco_perfis_audiencia.db')
conn.row_factory = sqlite3.Row
cur = conn.cursor()

cur.execute('''
    SELECT author_name, canal_predominante, polo_politico, top_comentario_texto, top_comentario_likes, total_comentarios, imc_score
    FROM perfis_autores
    WHERE na_watchlist = 1
    ORDER BY top_comentario_likes DESC
    LIMIT 40;
''')
sqlite_suspects = cur.fetchall()
print(f"\n=== TOP 40 COMENTÁRIOS DE SUSPEITOS NO SQLITE ===")
for r in sqlite_suspects:
    txt = r['top_comentario_texto'].replace('\n', ' ')
    print(f"[{r['canal_predominante']} | {r['polo_politico']} | {r['top_comentario_likes']} 👍] @{r['author_name']}: {txt[:140]}")

# 3. Varrer arquivos de comentários recentes em busca de comentários desses suspeitos
print("\n=== MINERANDO MENSAGENS ESPECÍFICAS DE SUSPEITOS EM ARQUIVOS RECENTES ===")
comment_files = glob.glob('dados/comments/*.json')
print(f"Encontrados {len(comment_files)} arquivos de comentários.")

encontrados = []
for cf in comment_files:
    try:
        with open(cf, 'r', encoding='utf-8', errors='ignore') as f:
            data = json.load(f)
            comms = data if isinstance(data, list) else data.get('comments', [])
            for cm in comms:
                auth = cm.get('author', cm.get('author_name', ''))
                auth_clean = auth.lower().lstrip('@')
                if auth_clean in suspect_dict:
                    encontrados.append({
                        'arquivo': os.path.basename(cf),
                        'author': auth,
                        'text': cm.get('text', cm.get('content', '')),
                        'likes': cm.get('likes', cm.get('like_count', 0)),
                        'meta': suspect_dict[auth_clean]
                    })
    except Exception as e:
        pass

print(f"Total de comentários de suspeitos minerados em dados/comments/: {len(encontrados)}")
for item in encontrados[:25]:
    txt = item['text'].replace('\n', ' ')
    print(f"[{item['arquivo']} | {item['author']} | {item['likes']} 👍]: {txt[:150]}")

conn.close()
