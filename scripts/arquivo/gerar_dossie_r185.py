# -*- coding: utf-8 -*-
"""
Gerador Completo do Dossiê Tríptico R185
Vídeo: R_rks4_zRhk — A CONEXÃO BIZARRA DO MBL COM A NOVA DIREITA
Canal: História Cabeluda | Gustavo Gaiofato (@gustavogaiofato)
"""

import os
import sys
import json
import hashlib

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA_DOSSIE = os.path.join(BASE_DIR, 'relatorios', 'R185_historia_cabeluda_gaiofato_conexao_mbl_nova_direita_R_rks4_zRhk')
os.makedirs(PASTA_DOSSIE, exist_ok=True)

vid = 'R_rks4_zRhk'

def get_hash(rel_path):
    p = os.path.join(BASE_DIR, rel_path)
    if os.path.exists(p):
        with open(p, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    return "N/A"

h_comments = get_hash(f'dados/comments/comments_{vid}.json')
h_forense = get_hash(f'dados/forense/forense_{vid}.json')
h_meta = get_hash(f'dados/meta/meta_{vid}.json')
h_transcript = get_hash(f'dados/transcripts/transcript_{vid}.txt')

print(f"Cadeia de Custódia Hashes:")
print(f"Comments: {h_comments}")
print(f"Forense:  {h_forense}")
print(f"Meta:     {h_meta}")
print(f"Transcript: {h_transcript}")
