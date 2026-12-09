import json
import sqlite3
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

with open("dados/comments/comments_caMwq9bsL0o.json", "r", encoding="utf-8") as f:
    comments = json.load(f)

# Connect to database of accounts
conn = sqlite3.connect("dados/banco_perfis_audiencia.db")
cur = conn.cursor()
watchlist = {}
for r in cur.execute("SELECT author_name, imc_score, arqueotipo_comportamental FROM perfis_autores WHERE na_watchlist = 1 OR imc_score > 30"):
    if r[0]:
        watchlist[r[0].lower().strip()] = {"imc": r[1], "arquetipo": r[2]}
conn.close()

print(f"Total comments in Flow #655 (caMwq9bsL0o): {len(comments)}")

# Analyze themes and attacks
mbl_mentions = 0
petry_attacks = []
igor_attacks = []
mbl_defenders = []
watchlist_hits = []

for c in comments:
    txt = c.get("text", "")
    txt_lower = txt.lower()
    author = c.get("author", "")
    author_lower = author.lower().strip()
    
    if "mbl" in txt_lower or "renan" in txt_lower or "missão" in txt_lower or "missao" in txt_lower:
        mbl_mentions += 1
        
    if author_lower in watchlist:
        watchlist_hits.append((author, watchlist[author_lower], txt[:120]))
        
    # Attacks on Petry
    if any(k in txt_lower for k in ["petry lixo", "petry covarde", "petry arregou", "petry se matar", "suicídio", "suicidio", "sem graça", "petry esquerdista", "petry petista", "petry vendido"]):
        petry_attacks.append((author, txt))
        
    # Attacks on Igor / Flow
    if any(k in txt_lower for k in ["igor isentão", "igor frouxo", "igor vendido", "igor medroso", "flow acabou", "flow lixo", "parcial"]):
        igor_attacks.append((author, txt))
        
    # Direct defense of MBL
    if any(k in txt_lower for k in ["mbl gigante", "renan tem razão", "dito isso 14", "partido missão 14", "nando mentiu", "difamação contra o mbl", "processo neles"]):
        mbl_defenders.append((author, txt))

print(f"Menções ao MBL: {mbl_mentions} ({mbl_mentions/len(comments)*100:.1f}%)")
print(f"Contas da Watchlist presentes: {len(watchlist_hits)}")
print(f"Ataques diretos a Arthur Petry: {len(petry_attacks)}")
print(f"Ataques a Igor 3K / Flow: {len(igor_attacks)}")
print(f"Defesas convictas do MBL: {len(mbl_defenders)}")

print("\n--- AMOSTRA DE ATAQUES A ARTHUR PETRY NO FLOW #655 ---")
for a, t in petry_attacks[:5]:
    print(f"[{a}]: \"{t.strip().replace(chr(10), ' ')}\"")

print("\n--- AMOSTRA DE DEFESAS DO MBL NO FLOW #655 ---")
for a, t in mbl_defenders[:5]:
    print(f"[{a}]: \"{t.strip().replace(chr(10), ' ')}\"")
