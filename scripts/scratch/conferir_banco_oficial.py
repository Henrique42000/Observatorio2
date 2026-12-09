import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/base_contas_inorganicas_bots.json', 'r', encoding='utf-8') as f:
    d = json.load(f)

perfis = d.get('perfis', [])
print(f"Total de perfis no banco oficial: {len(perfis)}")
for auth in ['@Alex-d1f5e', '@Menezesjulio121', '@GIUSEPPE_KHADURA', '@jefersonmauricio4735']:
    found = [p for p in perfis if p.get('author', '').lower() == auth.lower()]
    if found:
        p = found[0]
        print(f"{p['author']} -> Score: {p['score']} | Polo: {p['polo']} | Categoria: {p['categoria']}")
        print(f"   Evidências: {p['evidencias_inorganicas'][:2]}")
    else:
        print(f"{auth} -> NÃO ENCONTRADO")
