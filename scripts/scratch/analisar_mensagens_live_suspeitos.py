import json
import re
import sys
import glob
import os

sys.stdout.reconfigure(encoding='utf-8')

# 1. Carregar lista de suspeitos
with open('dados/base_contas_inorganicas_bots.json', 'r', encoding='utf-8') as f:
    base_bots = json.load(f)

perfis_bots = base_bots.get('perfis', [])
print(f"Perfis carregados da watchlist: {len(perfis_bots)}")

suspect_map = {}
for p in perfis_bots:
    auth = p.get('author', '')
    if auth:
        suspect_map[auth.lower().lstrip('@')] = p

print(f"Total de identificadores no mapa de busca: {len(suspect_map)}")

# Dicionários léxicos
XINGAMENTOS = [
    r'\bfelina[s]?\b', r'\bmaluco[s]?\b', r'\bsurtado[s]?\b', r'\bimbecil\b', r'\bimbecis\b',
    r'\blixo\b', r'\ban[aã]o\b', r'\bdoente[s]?\b', r'\bpalha[cç]o[s]?\b', r'\bburro[s]?\b',
    r'\bidiota[s]?\b', r'\bvagabundo[s]?\b', r'\bcadela[s]?\b', r'\bjack\b', r'\bpat[eé]tico[s]?\b',
    r'\bmerda\b', r'\bfoder\b', r'\bbosta\b', r'\bot[aá]rio[s]?\b', r'\bverme\b', r'\bcovarde[s]?\b',
    r'\bchupeta\b', r'\bcorno\b', r'\bgolpista[s]?\b', r'\btraidor[es]?\b', r'\bmercen[aá]rio[s]?\b',
    r'\bpaspalho\b', r'\bcus[s]?[aã]o\b', r'\bautista\b', r'\besquizofr[eê]nico\b'
]

DIFAMACAO = [
    r'pedofil[ia|o|as]', r'eugeni[a|sta]', r'supremacis[ta|mo]', r'nazis[ta|mo]', r'abort[o|ar]',
    r'ass[eé]dio', r'coag[ir|indo|ao]', r'lavagem de dinheiro', r'estupr[o|ador]', r'corrupt[o|os|ao]',
    r'casar[aã]o', r'prostitu[icao|ta]', r'ladrao', r'roub[o|ar|aram]', r'banco master',
    r'cadeia', r'pres[o|os|ao]', r'interna[cç][aã]o', r'manic[oô]mio', r'golpista', r'quadrilha',
    r'seita de marginais', r'rachadinha', r'crime'
]

def verificar(txt):
    tl = txt.lower()
    tem_xing = [p for p in XINGAMENTOS if re.search(p, tl)]
    tem_difam = [p for p in DIFAMACAO if re.search(p, tl)]
    return tem_xing, tem_difam

# Varrer live chat do Flow 653 e outros chats
live_files = glob.glob('dados/live_chat_*.jsonl')
print(f"Arquivos live chat encontrados: {len(live_files)}")

mensagens_suspeitas = []

for lf in live_files:
    print(f"Processando {lf}...")
    with open(lf, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                msg = json.loads(line)
                author = msg.get('author_name', msg.get('author', ''))
                clean_auth = author.lower().lstrip('@')
                texto = msg.get('message', msg.get('text', ''))
                if clean_auth in suspect_map:
                    meta = suspect_map[clean_auth]
                    xing, dif = verificar(texto)
                    mensagens_suspeitas.append({
                        'origem': os.path.basename(lf),
                        'author': author,
                        'texto': texto,
                        'polo': meta.get('polo', 'Desconhecido'),
                        'categoria': meta.get('categoria', 'Suspeito'),
                        'score': meta.get('score', meta.get('imc', 0)),
                        'xingamentos': xing,
                        'difamacao': dif
                    })
            except Exception:
                pass

print(f"\nTotal de mensagens mineradas de contas suspeitas no live chat: {len(mensagens_suspeitas)}")

# Estatísticas
total = len(mensagens_suspeitas)
if total > 0:
    com_x = [m for m in mensagens_suspeitas if m['xingamentos']]
    com_d = [m for m in mensagens_suspeitas if m['difamacao']]
    com_ambos = [m for m in mensagens_suspeitas if m['xingamentos'] and m['difamacao']]
    slogans = [m for m in mensagens_suspeitas if not m['xingamentos'] and not m['difamacao']]

    print(f"• Com Xingamento/Ofensa: {len(com_x)} ({len(com_x)/total*100:.1f}%)")
    print(f"• Com Difamação/Imputação de Crimes: {len(com_d)} ({len(com_d)/total*100:.1f}%)")
    print(f"• Com AMBOS (Ofensa + Difamação): {len(com_ambos)} ({len(com_ambos)/total*100:.1f}%)")
    print(f"• Slogans / Flooding / Campanha Política: {len(slogans)} ({len(slogans)/total*100:.1f}%)")

    print("\n=== TOP 15 MENSAGENS COM XINGAMENTOS ===")
    for m in com_x[:15]:
        print(f"[{m['polo']}] @{m['author']}: {m['texto']}")

    print("\n=== TOP 15 MENSAGENS COM DIFAMAÇÃO ===")
    for m in com_d[:15]:
        print(f"[{m['polo']}] @{m['author']}: {m['texto']}")

    print("\n=== TOP 10 MENSAGENS COM AMBOS ===")
    for m in com_ambos[:10]:
        print(f"[{m['polo']}] @{m['author']}: {m['texto']}")
