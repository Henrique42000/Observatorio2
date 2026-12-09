import json
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('dados/forense_bsa5kxoWFn4.json', encoding='utf-8') as f:
    d = json.load(f)

print("Picos anômalos:", d['telemetria']['picos_anomalos'])
print("Total contas cadastradas detectadas:", len(d['profiling_autores']['contas_cadastradas_detectadas']))
top_accs = sorted(d['profiling_autores']['contas_cadastradas_detectadas'], key=lambda x: (x.get('total_msgs_aqui', 0), x.get('imc_score', 0)), reverse=True)
for a in top_accs[:20]:
    print(f"  {a['autor']} ({a['total_msgs_aqui']} msgs, IMC {a['imc_score']}, ID: {a['author_id']})")

print("\n--- ACH HEUER ---")
print("Inconsistências:", d['ach_heuer']['inconsistencias'])
print("Vencedora:", d['ach_heuer']['hipotese_vencedora'])
print("Confiança:", d['ach_heuer']['confianca_pct'])

print("\n--- DISARM TTPS ---")
for ttp in d['disarm_ttps']['ttps']:
    print(f"  [{ttp['ttp_id']}] {ttp['nome']}: {ttp['grau_certeza']} ({ttp['classificacao']}) - {ttp['evidencia'][:100]}...")

with open('dados/comments/comments_bsa5kxoWFn4.json', encoding='utf-8') as f:
    comms = json.load(f)

comms.sort(key=lambda x: x.get('likes', 0), reverse=True)
print("\n--- TOP 25 COMENTÁRIOS MAIS CURTIDOS ---")
for c in comms[:25]:
    likes = c.get('likes', 0)
    author = c.get('author', '')
    text = c.get('text', '').replace('\n', ' ')[:150]
    print(f"[{likes} likes] {author}: {text}")
