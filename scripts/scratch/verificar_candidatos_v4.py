import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/candidatos_novos_suspeitos_v4.json', 'r', encoding='utf-8') as f:
    cands = json.load(f)

targets = ['menezesjulio121', 'giuseppe', 'alex-d1f5e']

print(f"Total de candidatos no banco V4: {len(cands)}")
for t in targets:
    found = False
    for c in cands:
        if t in c['author'].lower():
            found = True
            print(f"-> {c['author']} | IMC V4: {c['imc']} | Polo: {c['polo']} | Categoria: {c.get('categoria_especial')} | Msgs: {c['mensagens']}")
            print(f"   Breakdown: {c['imc_breakdown']}")
    if not found:
        print(f"-> {t} não encontrado!")
