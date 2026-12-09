import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/comments/comments_tX4G6MFsAVE.json', 'r', encoding='utf-8') as f:
    comments = json.load(f)

targets = ['freidenker2', 'avozdopensar', 'sendocontra', 'ivancarlossl', 'inceptionize1', 'fredbarradas4606']

print("=== COMENTARIOS DOS SUSPEITOS EM tX4G6MFsAVE ===")
for c in comments:
    author = c.get('author') or c.get('author_name') or ''
    for t in targets:
        if t in author.lower():
            txt = c.get('text', '').replace('\n', ' ')
            likes = c.get('like_count', 0)
            print(f"[{author}] ({likes} likes): {txt[:160]}")
