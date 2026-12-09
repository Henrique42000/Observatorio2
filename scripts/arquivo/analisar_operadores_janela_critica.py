import json
import sqlite3
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

with open("dados/comments/comments_daMlcCXzDGI.json", "r", encoding="utf-8") as f:
    comments = json.load(f)

# Connect to DB to check watchlist / IMC
conn = sqlite3.connect("dados/banco_perfis_audiencia.db")
cur = conn.cursor()

db_profiles = {}
for row in cur.execute("SELECT author_name, author_id, imc_score, arqueotipo_comportamental, total_comentarios, canal_predominante FROM perfis_autores"):
    if row[0]:
        db_profiles[row[0].lower().strip()] = {
            "author_id": row[1],
            "imc": row[2],
            "arquetipo": row[3],
            "total_comentarios": row[4],
            "canal_predom": row[5]
        }
conn.close()

# Filter comments between 13:40 and 14:15 BRT
target_window = []
for c in comments:
    ts = c.get("timestamp", 0)
    dt = datetime.fromtimestamp(ts)
    if (dt.hour == 13 and dt.minute >= 40) or (dt.hour == 14 and dt.minute <= 15):
        target_window.append(c)

print(f"Total comments in target window (13:40 - 14:15): {len(target_window)}")

# Analyze behaviors in target window:
# Looking for pro-MBL militant profiles, aggressive tone, narrative framing, legalistic defense
militant_candidates = []

for c in target_window:
    txt = c.get("text", "")
    txt_lower = txt.lower()
    author = c.get("author", "")
    author_lower = author.lower().strip()
    ts = c.get("timestamp", 0)
    dt = datetime.fromtimestamp(ts)
    
    # Check pro-MBL or anti-Petry/Nando stance
    is_pro_mbl = any(k in txt_lower for k in [
        "nando ment", "nando farsa", "ego do nando", "nando moura mente", "narrativa", 
        "liminar", "crime", "ilações", "sem prova", "nenhuma prova", "garganta", "farsa",
        "petry nojento", "tendencioso", "mussolini", "renan santos", "dito isso 14",
        "cadê as provas", "cade as provas", "inquérito", "inquerito", "processo"
    ])
    
    db_info = db_profiles.get(author_lower)
    imc = db_info["imc"] if db_info else 0.0
    
    if is_pro_mbl or imc >= 50.0:
        militant_candidates.append({
            "author": author,
            "author_id": c.get("author_id"),
            "time": dt.strftime("%H:%M:%S"),
            "text": txt,
            "likes": c.get("likes", 0),
            "db_info": db_info
        })

print(f"Militant / defensive candidates in window: {len(militant_candidates)}")
# Group by author to see persistent operators
authors_count = {}
for mc in militant_candidates:
    a = mc["author"]
    if a not in authors_count:
        authors_count[a] = {"count": 0, "texts": [], "db_info": mc["db_info"], "times": []}
    authors_count[a]["count"] += 1
    authors_count[a]["texts"].append(mc["text"])
    authors_count[a]["times"].append(mc["time"])

sorted_authors = sorted(authors_count.items(), key=lambda x: (x[1]["db_info"]["imc"] if x[1]["db_info"] else 0, x[1]["count"]), reverse=True)

print("\n" + "="*80)
print("TOP OPERADORES PRO-MBL / RADICAIS NA JANELA CRÍTICA (13:40 - 14:15)")
print("="*80)
for a, data in sorted_authors[:15]:
    db = data["db_info"]
    imc_str = f"IMC: {db['imc']} ({db['arquetipo']})" if db else "IMC: 0.0 (Novo/Não Indexado)"
    print(f"\nAutor: {a} | Mensagens na janela: {data['count']} | {imc_str} | Horários: {data['times']}")
    for t in data["texts"][:2]:
        print(f"   💬 \"{t.strip().replace(chr(10), ' ')[:150]}...\"")
