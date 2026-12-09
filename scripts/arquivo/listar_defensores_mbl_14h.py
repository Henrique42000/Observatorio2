import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("dados/comments/comments_daMlcCXzDGI.json", "r", encoding="utf-8") as f:
    comments = json.load(f)

# Look for accounts that strongly defended MBL / attacked Nando or Petry around 14:00
defenders = []

for c in comments:
    txt = c.get("text", "")
    txt_lower = txt.lower()
    ts = c.get("timestamp", 0)
    # Check if around 14:00
    if 1790528400 <= ts <= 1790530200: # 14:00 to 14:30
        # Aggressive MBL defense markers:
        # e.g., defending Renan, saying Nando lies, accusing of distortion, talking about liminar, etc.
        mbl_def = [
            "ego do nando", "nando mente", "nando tá mentindo", "nando ta mentindo",
            "sem prova", "nenhuma prova", "farsa", "criminosas", "ilações", "ilação",
            "mussolini", "petry nojento", "tendencioso", "monólogo", "renan", "dito isso 14",
            "narrativa", "liminar", "acusando de nazismo", "esquizofrênico", "esquizofrenico"
        ]
        hits = [m for m in mbl_def if m in txt_lower]
        if len(hits) >= 1 and ("mbl" in txt_lower or "renan" in txt_lower or "nando" in txt_lower or "petry" in txt_lower):
            defenders.append({
                "author": c.get("author"),
                "author_id": c.get("author_id"),
                "time": c.get("_time_text", ""),
                "ts": ts,
                "likes": c.get("likes", 0),
                "hits": hits,
                "text": txt
            })

print(f"Total strong pro-MBL defenders in 14h window: {len(defenders)}")
for i, d in enumerate(defenders, 1):
    print(f"\n#{i} Autor: {d['author']} (ID: {d['author_id']}) | Hits: {d['hits']}")
    print(f"    Texto: \"{d['text']}\"")
