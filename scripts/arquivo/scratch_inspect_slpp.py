import json
import sys

# Forçar stdout utf-8
sys.stdout.reconfigure(encoding='utf-8')

with open('dados/comments/comments_SLppGkp-SN4.json', 'r', encoding='utf-8') as f:
    comments = json.load(f)

wl_authors = ['@joaorafaeloliveira1781', '@lucasdev18', '@Wesley-uk1dx', '@lordlion2821']
for c in comments:
    if c.get('author') in wl_authors:
        print(f"AUTOR: {c.get('author')} | LIKES: {c.get('like_count')}")
        print(f"TEXTO: {c.get('text')}\n")
