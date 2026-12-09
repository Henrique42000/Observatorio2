import json
import sys
from datetime import datetime
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

with open("dados/comments/comments_daMlcCXzDGI.json", "r", encoding="utf-8") as f:
    comments = json.load(f)

print(f"Total comments: {len(comments)}")
samples = comments[:10]
for i, s in enumerate(samples, 1):
    ts = s.get("timestamp")
    dt = datetime.fromtimestamp(ts) if ts else None
    print(f"#{i} ts={ts} | dt={dt} | _time_text={s.get('_time_text')} | author={s.get('author')}")

# Check unique timestamps
unique_ts = set(c.get("timestamp") for c in comments)
print(f"\nUnique timestamps count: {len(unique_ts)}")

# Distribution of seconds
sec_counter = Counter(datetime.fromtimestamp(c["timestamp"]).second for c in comments if c.get("timestamp"))
min_counter = Counter(datetime.fromtimestamp(c["timestamp"]).minute for c in comments if c.get("timestamp"))
print("Seconds distribution sample (first 10):", list(sec_counter.items())[:10])
print("Minutes distribution sample (first 10):", list(min_counter.items())[:10])
