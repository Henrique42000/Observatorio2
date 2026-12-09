import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/comments/comments_DeXz10Vo_jk.json', 'r', encoding='utf-8') as f:
    comments = json.load(f)

wl_authors = ['@fundamentalistaIsento', '@HanrryMG42', '@EfsunDoVelhoTestamento', '@MarcosVinicius-vh4uk', '@Thiagoventura12']
for c in comments:
    if c.get('author') in wl_authors:
        print(f"AUTOR: {c.get('author')} | LIKES: {c.get('like_count')}")
        print(f"TEXTO: {c.get('text')}\n")
