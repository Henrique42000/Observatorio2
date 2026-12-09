import json
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open("dados/comments/comments_caMwq9bsL0o.json", "r", encoding="utf-8") as f:
    comms = json.load(f)

print("Total comments:", len(comms))
comms.sort(key=lambda x: x.get("likes", 0), reverse=True)

print("\n--- TOP 30 COMENTÁRIOS MAIS CURTIDOS ---")
for c in comms[:30]:
    likes = c.get("likes", 0)
    author = c.get("author", "")
    text = c.get("text", "").replace("\n", " ")[:160]
    print(f"[{likes} likes] {author}: {text}")

print("\n--- COMENTÁRIOS CITANDO PETRY / NANDO MOURA / MBL / BRIGADEIRO ---")
keywords = ["petry", "nando", "mbl", "brigadeiro", "strike", "censura", "bot", "banco", "master"]
matches = []
for c in comms:
    t = c.get("text", "").lower()
    if any(k in t for k in keywords):
        matches.append(c)

print(f"Total citando temas quentes: {len(matches)}")
for c in matches[:25]:
    likes = c.get("likes", 0)
    author = c.get("author", "")
    text = c.get("text", "").replace("\n", " ")[:160]
    print(f"[{likes} likes] {author}: {text}")
