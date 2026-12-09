import json
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('dados/forense_bsa5kxoWFn4.json', encoding='utf-8') as f:
    forense = json.load(f)

with open('dados/comments/comments_bsa5kxoWFn4.json', encoding='utf-8') as f:
    comments = json.load(f)

comm_by_author = {}
for c in comments:
    a = c.get('author', '')
    if a not in comm_by_author:
        comm_by_author[a] = []
    comm_by_author[a].append(c)

watchlist = forense['profiling_autores']['contas_cadastradas_detectadas']
watchlist.sort(key=lambda x: (x.get('imc_score', 0), x.get('total_msgs_aqui', 0)), reverse=True)

print("=== 1. CONTAS INORGÂNICAS COM MAIOR IMC E SUAS MENSAGENS ===")
for acc in watchlist[:15]:
    author = acc['autor']
    imc = acc['imc_score']
    msgs = comm_by_author.get(author, [])
    print(f"\n🚨 AUTOR: {author} | IMC: {imc} | TOTAL MENSAGENS: {len(msgs)}")
    for m in msgs:
        t = m.get('text', '').replace('\n', ' ')
        likes = m.get('likes', 0)
        print(f"   [👍 {likes}] {t}")

print("\n=== 2. MENSAGENS DO CANAL SATÉLITE (@cortesdamissão014 - 33 MENSAGENS) ===")
for m in comm_by_author.get('@cortesdamissão014', []):
    t = m.get('text', '').replace('\n', ' ')
    likes = m.get('likes', 0)
    print(f"   [👍 {likes}] {t}")

print("\n=== 3. TOP MENSAGENS COM BAIXA ENTROPIA (SINTÉTICAS / ROBÔS H < 2.2) ===")
low_entropy = []
for c in comments:
    txt = c.get('text', '').strip()
    # Simple check for very short/repetitive or weird characters
    if len(txt) > 0 and (len(set(txt)) / len(txt) < 0.25 or any(ord(ch) > 2000 for ch in txt)):
        low_entropy.append(c)

for c in low_entropy[:15]:
    t = c.get('text', '').replace('\n', ' ')
    a = c.get('author', '')
    print(f"   [{a}]: {t}")

print("\n=== 4. MENSAGENS SUSPEITAS DO RECORTE FLOW 655 (caMwq9bsL0o) ===")
with open('dados/forense_caMwq9bsL0o.json', encoding='utf-8') as f:
    forense_flow = json.load(f)

for acc in forense_flow['profiling_autores']['contas_cadastradas_detectadas']:
    print(f"   {acc['autor']} (IMC {acc['imc_score']}) -> {acc['total_msgs_aqui']} msgs")
