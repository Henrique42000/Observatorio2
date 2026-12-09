# -*- coding: utf-8 -*-
import json
import os
import sys

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

comentarios = []
seen = set()

p1 = 'dados/comments/comments_2w3ow8x7q_s.json'
if os.path.exists(p1):
    with open(p1, 'r', encoding='utf-8') as f:
        for c in json.load(f):
            k = (c.get('author', ''), c.get('text', ''))
            if k not in seen:
                seen.add(k)
                comentarios.append({'author': c.get('author'), 'text': c.get('text'), 'source': 'comments'})

p2 = 'dados/live_chat_2w3ow8x7q_s_stream.jsonl'
if os.path.exists(p2):
    with open(p2, 'r', encoding='utf-8') as f:
        for line in f:
            if not line.strip(): continue
            try:
                c = json.loads(line)
                k = (c.get('author', ''), c.get('message', ''))
                if k not in seen:
                    seen.add(k)
                    comentarios.append({'author': c.get('author'), 'text': c.get('message'), 'source': 'stream_live'})
            except Exception:
                pass

print(f"Total de mensagens unicas combinadas: {len(comentarios)}")

suspeitos = []
for c in comentarios:
    txt = (c['text'] or '').lower()
    autor = c['author'] or ''
    razoes = []
    
    if 'http' in txt or 'chat.whatsapp' in txt or '.com' in txt or '.me' in txt:
        razoes.append('Link Externo / Spam WhatsApp')
    if 'renan' in txt or 'mbl' in txt:
        razoes.append('Derailment Político (Provocação Externa)')
    if 'bolsonaro' in txt or 'lula' in txt or 'pica' in txt:
        razoes.append('Militância Política Inadequada / Slogan Vulgar')
    if autor in ['@NickHeller', '@YungLil-j3g', '@luanoliveira2453', '@yapoatan', '@max.alvino']:
        razoes.append(f'Perfil Suspeito Telemetrizado (STR > 70%)')
    if any(w in txt for w in ['pqp', 'bosta', 'vagabundo', 'ladrao', 'cadeia', 'canalha', 'merda']):
        razoes.append('Hostilidade / Ofensa')
        
    if razoes:
        suspeitos.append({
            'author': autor,
            'text': c['text'],
            'razoes': razoes,
            'source': c['source']
        })

print(f"Total identificados como suspeitos: {len(suspeitos)}\n")
for idx, s in enumerate(suspeitos, 1):
    rz = " | ".join(s['razoes'])
    print(f"{idx}. [{s['author']}] -> {rz}")
    print(f"   Mensagem: \"{s['text']}\"\n")
