import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/dossie_comentarios_alex_d1f5e.json', 'r', encoding='utf-8') as f:
    d = json.load(f)

comms = d['comentarios']

# Separar por tipo
fixos = [c for c in comms if c['tipo'] == 'Comentário de Vídeo']
chat = [c for c in comms if c['tipo'] == 'Live Chat']

print(f"=== COMENTÁRIOS FIXOS EM VÍDEOS ({len(fixos)}) ===")
for i, c in enumerate(fixos, 1):
    print(f"[{i:02d}] Fonte: {c['fonte']} | Curtidas: {c['curtidas']} | Timestamp: {c['timestamp']}")
    print(f"     Texto: {c['texto']}\n")

print(f"\n=== MENSAGENS EM LIVE CHAT ({len(chat)}) ===")
# Agrupar repetidas no chat
freq = {}
for c in chat:
    txt = c['texto'].strip()
    freq[txt] = freq.get(txt, 0) + 1

print(f"Total de mensagens no live chat: {len(chat)}")
print(f"Mensagens únicas no chat: {len(freq)}")
print("\n--- Frases mais repetidas no Live Chat (Flooding/Spam) ---")
for txt, count in sorted(freq.items(), key=lambda x: -x[1]):
    print(f"[{count:02d}x] {txt}")
