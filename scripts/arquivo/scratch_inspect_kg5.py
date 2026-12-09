import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/comments/comments_KG5ShYYrEus.json', 'r', encoding='utf-8') as f:
    comments = json.load(f)

wl_authors = ['@Meoow05', '@Luiz-m7j3j', '@brunocruzesilva731', '@0KenkaBanchou0', '@Natan2702']
for c in comments:
    if c.get('author') in wl_authors:
        print(f"AUTOR: {c.get('author')} | LIKES: {c.get('like_count')}")
        print(f"TEXTO: {c.get('text')}\n")
