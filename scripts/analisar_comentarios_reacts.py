import sys
import json
import re
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

comment_files = {
    'Marcelo Brigadeiro (o7q-_Kz9qts)': 'dados/comments_o7q-_Kz9qts.json',
    'Arthur do Val (eQxBSOgG91Y)': 'dados/comments_eQxBSOgG91Y.json',
    'Super Xandao (P8lshTiMVx4)': 'dados/comments_P8lshTiMVx4.json',
    'Gustavo Gaiofato (ND-f7T-Qfx4)': 'dados/comments_ND-f7T-Qfx4.json',
    'Meteoro Brasil (WHFYp63azEA)': 'dados/comments_WHFYp63azEA.json'
}

summary_stats = {}

for name, path in comment_files.items():
    print(f"\n========================================================")
    print(f"=== {name} ===")
    print(f"========================================================")
    with open(path, 'r', encoding='utf-8') as f:
        comms = json.load(f)
    print(f"Total de comentarios: {len(comms)}")
    
    sorted_comms = sorted(comms, key=lambda x: x.get('like_count', 0), reverse=True)
    print("\nTop comentarios por curtidas:")
    for i, c in enumerate(sorted_comms[:5]):
        text = c.get('text', '').replace('\n', ' ')
        author = c.get('author', 'Anonimo')
        likes = c.get('like_count', 0)
        print(f"  [{likes} likes] {author}: \"{text[:140]}...\"")
    
    # Classificacao de Sentimento e Temas
    pro_nando = 0
    pro_mbl = 0
    critica_mbl = 0
    cobrando_brigadeiro = 0
    eugenia_mencoes = 0
    
    for c in comms:
        t = c.get('text', '')
        if re.search(r'nando.*(certo|raz[aã]o|parab[eé]ns|corajoso|verdade|avisou|gigante|mito)', t, re.I) or re.search(r'(parab[eé]ns|obrigado).*nando', t, re.I):
            pro_nando += 1
        if re.search(r'(mbl|arthur|renan|miss[aã]o).*(certo|raz[aã]o|venceu|destruiu|refutou)', t, re.I):
            pro_mbl += 1
        if re.search(r'(mbl|arthur|renan|miss[aã]o).*(vergonha|lixo|seita|acabou|derreteu|farsa|canalha|covarde|nazista|eugenia)', t, re.I) or re.search(r'(seita|farsa).*miss[aã]o', t, re.I):
            critica_mbl += 1
        if re.search(r'brigadeiro.*(sai|acorda|larga|amigo|foge|cuidado|vergonha|decep[cç][aã]o)', t, re.I):
            cobrando_brigadeiro += 1
        if re.search(r'eugenia|nazis|yarvin|racis|phallic', t, re.I):
            eugenia_mencoes += 1
            
    summary_stats[name] = {
        'total': len(comms),
        'pro_nando': pro_nando,
        'pro_mbl': pro_mbl,
        'critica_mbl': critica_mbl,
        'cobrando_brigadeiro': cobrando_brigadeiro,
        'eugenia_mencoes': eugenia_mencoes
    }
    print(f"\nMétricas Léxicas:")
    print(f"  -> Pró-Nando Moura: {pro_nando} ({pro_nando/len(comms)*100:.1f}%)")
    print(f"  -> Pró-MBL / Arthur / Renan: {pro_mbl} ({pro_mbl/len(comms)*100:.1f}%)")
    print(f"  -> Crítica Severa ao MBL: {critica_mbl} ({critica_mbl/len(comms)*100:.1f}%)")
    if 'Brigadeiro' in name:
        print(f"  -> Apelos/Cobranças a Marcelo Brigadeiro: {cobrando_brigadeiro} ({cobrando_brigadeiro/len(comms)*100:.1f}%)")
    print(f"  -> Menções a Eugenia / Nazismo / Yarvin: {eugenia_mencoes}")

with open('dados/estatisticas_comentarios_reacts.json', 'w', encoding='utf-8') as f:
    json.dump(summary_stats, f, ensure_ascii=False, indent=2)

print("\n[+] Análise de comentários salva em dados/estatisticas_comentarios_reacts.json")
