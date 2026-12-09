import os
import json
import glob
import sys

sys.stdout.reconfigure(encoding='utf-8')

comment_files = glob.glob("dados/comments/*.json") + glob.glob("dados/comments_*.json")
print(f"Total comment files found: {len(comment_files)}")

search_terms = ["nikolas_hipot", "hipotetico", "hipotético", "nikolas", "nicolas"]

results = []

for cf in comment_files:
    try:
        with open(cf, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        if not isinstance(data, list):
            continue
            
        for c in data:
            author = str(c.get("author", ""))
            author_lower = author.lower()
            text = str(c.get("text", ""))
            text_lower = text.lower()
            
            # Check if author has hipotético or similar
            if "hipot" in author_lower:
                results.append({
                    "file": cf,
                    "type": "AUTHOR_MATCH_HIPOT",
                    "author": author,
                    "author_id": c.get("author_id"),
                    "text": text,
                    "timestamp": c.get("timestamp"),
                    "likes": c.get("likes")
                })
            elif "nikolas" in author_lower and any(k in author_lower for k in ["mbl", "oficial", "raio", "14", "missao", "missão"]):
                results.append({
                    "file": cf,
                    "type": "AUTHOR_MATCH_NIKOLAS_POLITICAL",
                    "author": author,
                    "author_id": c.get("author_id"),
                    "text": text,
                    "timestamp": c.get("timestamp"),
                    "likes": c.get("likes")
                })
            # Also check if text mentions nikolas hipotetico
            if "nikolas hipot" in text_lower or "nicolas hipot" in text_lower:
                results.append({
                    "file": cf,
                    "type": "TEXT_MENTION",
                    "author": author,
                    "author_id": c.get("author_id"),
                    "text": text,
                    "timestamp": c.get("timestamp"),
                    "likes": c.get("likes")
                })
    except Exception as e:
        continue

print(f"Total matches found across all comment archives: {len(results)}")
for r in results:
    print(f"\n[{r['type']}] in {r['file']}")
    print(f"Author: {r['author']} (ID: {r['author_id']}) | Likes: {r['likes']} | Timestamp: {r['timestamp']}")
    print(f"Text: \"{r['text'][:200]}\"")
