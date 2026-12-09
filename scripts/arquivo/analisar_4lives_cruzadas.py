import json
import sqlite3
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')

# Connect to database of accounts
conn = sqlite3.connect("dados/banco_perfis_audiencia.db")
cur = conn.cursor()
watchlist = {}
for r in cur.execute("SELECT author_name, imc_score, arqueotipo_comportamental FROM perfis_autores WHERE na_watchlist = 1 OR imc_score > 30"):
    if r[0]:
        watchlist[r[0].lower().strip()] = {"imc": r[1], "arquetipo": r[2]}
conn.close()

lives = [
    {
        "id": "CkWK3xYDI4Y",
        "nome": "Flow #653 (Nando Moura)",
        "data": "2026-09-22",
        "file": "dados/comments/comments_CkWK3xYDI4Y.json"
    },
    {
        "id": "ZzSDfwQ6nio",
        "nome": "3 Irmãos (Nando Moura)",
        "data": "2026-09-24",
        "file": "dados/comments/comments_ZzSDfwQ6nio.json"
    },
    {
        "id": "caMwq9bsL0o",
        "nome": "Flow #655 (3 Irmãos + Petry SEM Nando)",
        "data": "2026-09-25",
        "file": "dados/comments/comments_caMwq9bsL0o.json"
    },
    {
        "id": "daMlcCXzDGI",
        "nome": "Arthur Petry (Nando Moura)",
        "data": "2026-09-27",
        "file": "dados/comments/comments_daMlcCXzDGI.json"
    }
]

author_presence = defaultdict(set)
author_comments = defaultdict(list)
live_stats = []

for l in lives:
    with open(l["file"], "r", encoding="utf-8") as f:
        comms = json.load(f)
        
    unique_authors = set()
    wl_hits = 0
    mbl_mentions = 0
    
    for c in comms:
        a = c.get("author", "")
        a_low = a.lower().strip()
        unique_authors.add(a_low)
        author_presence[a_low].add(l["id"])
        author_comments[a_low].append({"live": l["id"], "text": c.get("text", "")})
        
        if a_low in watchlist:
            wl_hits += 1
            
        txt_low = c.get("text", "").lower()
        if any(k in txt_low for k in ["mbl", "missão", "missao", "renan", "arthur do val", "mamaefalei"]):
            mbl_mentions += 1
            
    live_stats.append({
        "id": l["id"],
        "nome": l["nome"],
        "data": l["data"],
        "total_msgs": len(comms),
        "total_autores": len(unique_authors),
        "wl_msgs": wl_hits,
        "mbl_msgs": mbl_mentions
    })

print("="*90)
print("QUADRO COMPARATIVO DAS 4 LIVES NA ESCALADA DA GUERRA DE INFORMAÇÃO")
print("="*90)
print(f"{'Live / Evento':<38} | {'Data':<10} | {'Comentários':<11} | {'Autores':<8} | {'Watchlist':<9} | {'Menções MBL':<11}")
print("-"*90)
for s in live_stats:
    print(f"{s['nome']:<38} | {s['data']:<10} | {s['total_msgs']:<11} | {s['total_autores']:<8} | {s['wl_msgs']:<9} | {s['mbl_msgs']:<11}")

# Cross-over militants (present in 3 or 4 of these lives!)
multi_live_operators = {a: lives_set for a, lives_set in author_presence.items() if len(lives_set) >= 3 and a in watchlist}
print(f"\nOperadores da Watchlist presentes em 3 ou 4 das transmissões: {len(multi_live_operators)}")
for a, lset in sorted(multi_live_operators.items(), key=lambda x: watchlist[x[0]]["imc"], reverse=True)[:15]:
    imc = watchlist[a]["imc"]
    arq = watchlist[a]["arquetipo"]
    print(f"  • {a} (IMC {imc} - {arq}) -> Presente em {len(lset)} lives: {list(lset)}")
