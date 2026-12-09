import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/base_contas_inorganicas_bots.json', 'r', encoding='utf-8') as f:
    d = json.load(f)

perfis = d['perfis']
print(f"Total de perfis: {len(perfis)}")

amostras = []
for p in perfis:
    auth = p.get('author')
    sc = p.get('sample_comment')
    ca = p.get('comentarios_auditados') or []
    polo = p.get('polo', 'Desconhecido')
    cat = p.get('categoria', 'Desconhecida')
    score = p.get('score', p.get('imc', 0))

    comments_list = []
    if sc:
        comments_list.append(sc)
    if isinstance(ca, list):
        for c in ca:
            if isinstance(c, str):
                comments_list.append(c)
            elif isinstance(c, dict):
                comments_list.append(c.get('text', ''))

    for comm in comments_list:
        if comm and len(comm.strip()) > 3:
            amostras.append({
                'author': auth,
                'comment': comm.strip(),
                'polo': polo,
                'categoria': cat,
                'score': score
            })

print(f"Total de falas coletadas de perfis suspeitos: {len(amostras)}")

# Ordenar por score de suspeita
amostras_ordenadas = sorted(amostras, key=lambda x: (x['score'] if isinstance(x['score'], (int, float)) else 0), reverse=True)

print("\n=== TOP 40 FALAS DE PERFIS COM MAIOR SCORE DE SUSPEITA ===")
vistos = set()
for a in amostras_ordenadas:
    txt = a['comment'].replace('\n', ' ')
    if txt not in vistos:
        vistos.add(txt)
        print(f"[{a['categoria']} | Polo: {a['polo']} | Score: {a['score']}] @{a['author']}: {txt[:140]}")
        if len(vistos) >= 40:
            break
