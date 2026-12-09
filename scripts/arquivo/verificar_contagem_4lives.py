import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

for vid in ['CkWK3xYDI4Y', 'ZzSDfwQ6nio', 'caMwq9bsL0o', 'daMlcCXzDGI']:
    path = f"dados/comments/comments_{vid}.json"
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"[{vid}] Total comments: {len(data)} in {path}")
    except Exception as e:
        print(f"[{vid}] Error: {e}")
