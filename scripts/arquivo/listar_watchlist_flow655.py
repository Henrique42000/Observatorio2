import json
import sqlite3
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("dados/comments/comments_caMwq9bsL0o.json", "r", encoding="utf-8") as f:
    comments = json.load(f)

conn = sqlite3.connect("dados/banco_perfis_audiencia.db")
cur = conn.cursor()
watchlist = {}
for r in cur.execute("SELECT author_name, imc_score, arqueotipo_comportamental FROM perfis_autores WHERE na_watchlist = 1 OR imc_score > 30"):
    if r[0]:
        watchlist[r[0].lower().strip()] = {"imc": r[1], "arquetipo": r[2]}
conn.close()

wl_comments = []
for c in comments:
    a = c.get("author", "").lower().strip()
    if a in watchlist:
        wl_comments.append({
            "author": c.get("author"),
            "imc": watchlist[a]["imc"],
            "arquetipo": watchlist[a]["arquetipo"],
            "text": c.get("text", "")
        })

wl_comments.sort(key=lambda x: x["imc"], reverse=True)
print(f"Total Watchlist comments in Flow #655: {len(wl_comments)}")
for i, w in enumerate(wl_comments[:25], 1):
    print(f"\n#{i} [{w['author']}] IMC: {w['imc']} ({w['arquetipo']})")
    print(f"    Texto: \"{w['text'].strip().replace(chr(10), ' ')[:160]}\"")
