import json
import sqlite3
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

# 1. Carregar perfis da watchlist
with open('dados/base_contas_inorganicas_bots.json', 'r', encoding='utf-8') as f:
    data_bots = json.load(f)

perfis_bots = data_bots.get('perfis', [])
print(f"Total de perfis na base: {len(perfis_bots)}")

# Dicionários léxicos de detecção
XINGAMENTOS_PATTERNS = [
    r'\bfelina[s]?\b', r'\bmaluco[s]?\b', r'\bsurtado[s]?\b', r'\bimbecil\b', r'\bimbecis\b',
    r'\blixo\b', r'\ban[aã]o\b', r'\bdoente[s]?\b', r'\bpalha[cç]o[s]?\b', r'\bburro[s]?\b',
    r'\bidiota[s]?\b', r'\bvagabundo[s]?\b', r'\bcadela[s]?\b', r'\bjack\b', r'\bpat[eé]tico[s]?\b',
    r'\bmerda\b', r'\bfoder\b', r'\bbosta\b', r'\bot[aá]rio[s]?\b', r'\bverme\b', r'\bcovarde[s]?\b',
    r'\bchupeta\b', r'\bcorno\b', r'\bgolpista[s]?\b', r'\btraidor[es]?\b'
]

DIFAMACAO_PATTERNS = [
    r'pedofil[ia|o|as]', r'eugeni[a|sta]', r'supremacis[ta|mo]', r'nazis[ta|mo]', r'abort[o|ar]',
    r'ass[eé]dio', r'coag[ir|indo|ao]', r'lavagem de dinheiro', r'estupr[o|ador]', r'corrupt[o|os|ao]',
    r'casar[aã]o', r'prostitu[icao|ta]', r'ladrao', r'roub[o|ar|aram]', r'banco master', r'crime',
    r'cadeia', r'pres[o|os|ao]', r'interna[cç][aã]o', r'manic[oô]mio'
]

def classificar_texto(texto):
    t_lower = texto.lower()
    tem_xingamento = any(re.search(p, t_lower) for p in XINGAMENTOS_PATTERNS)
    tem_difamacao = any(re.search(p, t_lower) for p in DIFAMACAO_PATTERNS)
    return tem_xingamento, tem_difamacao

# Conectar ao SQLite para minerar mensagens registradas
conn = sqlite3.connect('dados/banco_perfis_audiencia.db')
conn.row_factory = sqlite3.Row
cur = conn.cursor()

cur.execute("SELECT author_name, top_comentario_texto, top_comentario_likes, polo_politico, canal_predominante FROM perfis_autores WHERE na_watchlist = 1;")
rows = cur.fetchall()

total_auditados = 0
com_xingamento = []
com_difamacao = []
com_ambos = []
neutros_ou_slogans = []

for r in rows:
    txt = r['top_comentario_texto']
    if not txt or len(txt.strip()) < 3:
        continue
    total_auditados += 1
    x, d = classificar_texto(txt)
    item = {
        'autor': r['author_name'],
        'texto': txt.replace('\n', ' '),
        'likes': r['top_comentario_likes'],
        'polo': r['polo_politico'],
        'canal': r['canal_predominante']
    }
    if x and d:
        com_ambos.append(item)
    elif x:
        com_xingamento.append(item)
    elif d:
        com_difamacao.append(item)
    else:
        neutros_ou_slogans.append(item)

print(f"\nTotal de comentários de suspeitos analisados no SQLite: {total_auditados}")
print(f"Com Xingamentos/Ofensas: {len(com_xingamento)} ({len(com_xingamento)/total_auditados*100:.1f}%)")
print(f"Com Difamação/Imputações Graves: {len(com_difamacao)} ({len(com_difamacao)/total_auditados*100:.1f}%)")
print(f"Com AMBOS (Difamação + Xingamento): {len(com_ambos)} ({len(com_ambos)/total_auditados*100:.1f}%)")
print(f"Slogans / Astroturfing / Campanha / Outros: {len(neutros_ou_slogans)} ({len(neutros_ou_slogans)/total_auditados*100:.1f}%)")

print("\n=== EXEMPLOS DE XINGAMENTOS PUROS (INJÚRIA) ===")
for it in com_xingamento[:10]:
    print(f"[{it['polo']} | {it['canal']}] @{it['autor']}: {it['texto'][:120]}")

print("\n=== EXEMPLOS DE DIFAMAÇÃO / IMPUTAÇÃO DE CRIMES ===")
for it in com_difamacao[:10]:
    print(f"[{it['polo']} | {it['canal']}] @{it['autor']}: {it['texto'][:120]}")

print("\n=== EXEMPLOS DE COMBO (XINGAMENTO + DIFAMAÇÃO) ===")
for it in com_ambos[:10]:
    print(f"[{it['polo']} | {it['canal']}] @{it['autor']}: {it['texto'][:120]}")

conn.close()
