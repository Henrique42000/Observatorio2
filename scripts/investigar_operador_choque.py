import sqlite3
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

conn = sqlite3.connect('dados/banco_perfis_audiencia.db')
cur = conn.cursor()

cur.execute("SELECT * FROM perfis_autores WHERE arqueotipo_comportamental LIKE '%Operador de Choque%'")
rows = cur.fetchall()
col_names = [d[0] for d in cur.description]

print(f"Total encontrados: {len(rows)}")
for r in rows:
    data = dict(zip(col_names, r))
    print(json.dumps(data, indent=2, ensure_ascii=False))

author_name = rows[0][col_names.index('author_name')]
print(f"\n--- Investigando autor: {author_name} ---")

cur.execute("SELECT * FROM perfil_canal_detalhe WHERE author_name = ?", (author_name,))
canal_rows = cur.fetchall()
cd_cols = [d[0] for d in cur.description]
print("\nDetalhe por canal:")
for cr in canal_rows:
    print(json.dumps(dict(zip(cd_cols, cr)), indent=2, ensure_ascii=False))

# Check in base_contas_inorganicas_bots.json
with open('dados/base_contas_inorganicas_bots.json', encoding='utf-8') as f:
    base_bots = json.load(f)

perfis = base_bots.get('perfis', [])
for p in perfis:
    if p.get('author') == author_name or p.get('author_id') == rows[0][col_names.index('author_id')]:
        print("\n--- Registro na base_contas_inorganicas_bots.json ---")
        print(json.dumps(p, indent=2, ensure_ascii=False))
        break

# Check comments in dados/comments/*.json where this author appears
print("\n--- Buscando comentários reais do autor nos arquivos brutos ---")
comments_found = []
for root, dirs, files in os.walk('dados/comments'):
    for f in files:
        if f.endswith('.json'):
            path = os.path.join(root, f)
            try:
                with open(path, encoding='utf-8') as jf:
                    comms = json.load(jf)
                    for c in comms:
                        if c.get('author') == author_name or c.get('author_id') == rows[0][col_names.index('author_id')]:
                            comments_found.append({
                                'file': f,
                                'time': c.get('time'),
                                'likes': c.get('likes'),
                                'text': c.get('text')
                            })
            except Exception:
                pass

print(f"Total de comentários encontrados nos arquivos: {len(comments_found)}")
for cf in comments_found:
    print(f"  [{cf['file']}] [Likes: {cf['likes']}] [Time: {cf['time']}]: {cf['text']}")
