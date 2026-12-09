import json
import re
import sys
import glob

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/base_contas_inorganicas_bots.json', 'r', encoding='utf-8') as f:
    base_bots = json.load(f)

suspect_map = {p.get('author', '').lower().lstrip('@'): p for p in base_bots.get('perfis', []) if p.get('author')}

XINGAMENTOS = {
    'pejorativo_coletivo': [r'\bfelina[s]?\b', r'\bseita\b', r'\bgabinete\b', r'\bnandete[s]?\b'],
    'saude_mental': [r'\bmaluco[s]?\b', r'\bsurtado[s]?\b', r'\bdoente[s]?\b', r'\besquizofr[eê]nico[s]?\b', r'\bmanic[oô]mio\b'],
    'ofensa_pessoal_chula': [r'\blixo\b', r'\bburro[s]?\b', r'\bimbecil\b', r'\bidiota[s]?\b', r'\bpat[eé]tico[s]?\b', r'\bmerda\b', r'\bbosta\b', r'\bcadela[s]?\b', r'\ban[aã]o\b', r'\bar bafo\b'],
    'escarneo_politico': [r'\b3%\b', r'\btr[eê]s porcento\b', r'\bpartido mij[aã]o\b', r'\btraidor[es]?\b', r'\bcovarde[s]?\b', r'\bgolpista[s]?\b']
}

DIFAMACAO = {
    'eugenia_nazismo': [r'eugeni[a|sta]', r'supremacis[ta|mo]', r'nazis[ta|mo]'],
    'crimes_sexuais_menores': [r'pedofil[ia|o|as]', r'estupr[o|ador]', r'jack'],
    'coacao_aborto_assedio': [r'abort[o|ar]', r'ass[eé]dio', r'coag[ir|indo|ao]', r'casar[aã]o'],
    'corrupcao_financeira': [r'lavagem de dinheiro', r'corrupt[o|os|ao]', r'ladrao', r'roub[o|ar]', r'banco master', r'rachadinha'],
    'ameaca_prisao_processo': [r'pres[o|os|ao]', r'cadeia', r'quadrilha', r'interna[cç][aã]o', r'processo que vai perder']
}

live_files = glob.glob('dados/live_chat_*.jsonl')

stats_por_polo = {}

for lf in live_files:
    with open(lf, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            if not line.strip():
                continue
            try:
                msg = json.loads(line)
                author = msg.get('author_name', msg.get('author', ''))
                clean_auth = author.lower().lstrip('@')
                if clean_auth in suspect_map:
                    polo = suspect_map[clean_auth].get('polo', 'Desconhecido')
                    if polo not in stats_por_polo:
                        stats_por_polo[polo] = {
                            'total': 0,
                            'xingamentos': 0,
                            'difamacao': 0,
                            'slogans': 0,
                            'cat_xing': {},
                            'cat_dif': {}
                        }
                    stats_por_polo[polo]['total'] += 1
                    txt = msg.get('message', msg.get('text', '')).lower()
                    
                    tem_x = False
                    for cat, pats in XINGAMENTOS.items():
                        if any(re.search(p, txt) for p in pats):
                            stats_por_polo[polo]['cat_xing'][cat] = stats_por_polo[polo]['cat_xing'].get(cat, 0) + 1
                            tem_x = True
                    
                    tem_d = False
                    for cat, pats in DIFAMACAO.items():
                        if any(re.search(p, txt) for p in pats):
                            stats_por_polo[polo]['cat_dif'][cat] = stats_por_polo[polo]['cat_dif'].get(cat, 0) + 1
                            tem_d = True
                    
                    if tem_x:
                        stats_por_polo[polo]['xingamentos'] += 1
                    if tem_d:
                        stats_por_polo[polo]['difamacao'] += 1
                    if not tem_x and not tem_d:
                        stats_por_polo[polo]['slogans'] += 1
            except Exception:
                pass

print("=== DISTRIBUIÇÃO DE MENSAGENS POR POLO POLÍTICO ===")
for polo, data in stats_por_polo.items():
    tot = data['total']
    pct_x = data['xingamentos'] / tot * 100 if tot else 0
    pct_d = data['difamacao'] / tot * 100 if tot else 0
    pct_s = data['slogans'] / tot * 100 if tot else 0
    print(f"\nPOLO: {polo} (Total Msgs: {tot})")
    print(f"  • Xingamentos / Ofensas: {data['xingamentos']} ({pct_x:.1f}%) -> {data['cat_xing']}")
    print(f"  • Difamação / Crimes: {data['difamacao']} ({pct_d:.1f}%) -> {data['cat_dif']}")
    print(f"  • Slogans / Flooding / Campanha: {data['slogans']} ({pct_s:.1f}%)")
