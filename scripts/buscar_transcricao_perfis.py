import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/transcript_daMlcCXzDGI.txt', 'r', encoding='utf-8') as f:
    text = f.read()

keywords = ['twitter', 'tweet', 'perfil', 'hipotético', 'hipotetico', 'phallic', 'phalic', 'emmanuel', 'emanuel', 'print', 'postou']
for kw in keywords:
    matches = [m.start() for m in re.finditer(kw, text, re.IGNORECASE)]
    print(f"\nKeyword '{kw}': {len(matches)} occurrences")
    for idx in matches[:5]:
        snippet = text[max(0, idx-100):min(len(text), idx+150)].replace('\n', ' ')
        print(f"   -> \"...{snippet}...\"")
