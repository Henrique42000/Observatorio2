import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/dossie_comentarios_alex_d1f5e.json', 'r', encoding='utf-8') as f:
    d = json.load(f)

fixos = [c for c in d['comentarios'] if c['tipo'] == 'Comentário de Vídeo']
print(f"Total de comentários fixos: {len(fixos)}\n")

for i, c in enumerate(fixos[:3], 1):
    print(f"[{i:02d}] Vídeo/Arquivo: {c['fonte']}")
    print(f"     Curtidas: {c['curtidas']} | Timestamp: {c['timestamp']}")
    print(f"     Texto: {c['texto']}")
    print("-" * 60)
