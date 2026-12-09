import json
import re
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

with open("dados/comments/comments_daMlcCXzDGI.json", "r", encoding="utf-8") as f:
    comments = json.load(f)

# Tweets from nikolas_hipot
# T1: "FlowPodCast, 3 irmãos e Petry atacando diretamente o MBL por 25 minutos e 10 segundos."
# T2: "A partir de hoje a tolerância é ZERO pra narrativa dessa gente. Sendo o igor do flow ou o zezinho da esquina a tolerância é ZERO, aqui a coisa ultrapassou muito o limite do debate ou qualquer tipo de jogo político."

keywords = [
    "tolerância", "tolerancia", "zero", "narrativa dessa gente", "zezinho", "esquina",
    "25 minutos", "10 segundos", "atacando diretamente", "limite do debate", "jogo político",
    "jogo politico", "igor do flow", "três irmãos", "3 irmãos", "hipotetico", "hipotético",
    "nikolas", "nicolas"
]

candidates = []

for c in comments:
    text = c.get("text", "")
    text_lower = text.lower()
    author = c.get("author", "")
    author_lower = author.lower()
    ts = c.get("timestamp", 0)
    dt = datetime.fromtimestamp(ts)
    
    # Check author name matches
    author_hit = any(k in author_lower for k in ["nikolas", "nicolas", "hipot"])
    
    # Check text matches
    matched_kws = [k for k in keywords if k in text_lower]
    
    if author_hit or len(matched_kws) >= 2 or any(k in text_lower for k in ["zezinho", "25 minutos", "tolerância é zero", "tolerancia e zero", "tolerância zero", "tolerancia zero", "limite do debate"]):
        candidates.append({
            "author": author,
            "author_id": c.get("author_id"),
            "time": dt.strftime("%Y-%m-%d %H:%M:%S"),
            "author_hit": author_hit,
            "matched_kws": matched_kws,
            "text": text,
            "likes": c.get("likes", 0)
        })

print(f"Total candidate comments matching criteria: {len(candidates)}")
for i, cand in enumerate(candidates, 1):
    print(f"\n#{i} | [{cand['time']}] {cand['author']} (ID: {cand['author_id']})")
    print(f"   Keywords: {cand['matched_kws']} | Author Hit: {cand['author_hit']}")
    print(f"   Text: \"{cand['text']}\"")
