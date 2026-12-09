import json

path = 'dados/live_chat_v4BU8t1KbZI_stream.jsonl'
with open(path, 'r', encoding='utf-8') as f:
    lines = [json.loads(line) for line in f if line.strip()]

print(f"Total de mensagens no arquivo agora: {len(lines)}")

# Buscar por autor ou mensagem com 'kotal'
matches = []
for idx, m in enumerate(lines):
    author = str(m.get("author", "")).lower()
    msg = str(m.get("message", "")).lower()
    ch_id = str(m.get("author_channel_id", "")).lower()
    
    if "kotal" in author or "kotal" in msg or "kotal" in ch_id:
        matches.append((idx, m))

print(f"Total de ocorrências de 'kotal': {len(matches)}")
for idx, m in matches:
    print(f"Linha {idx} | [{m.get('timestamp')}] Autor: '{m.get('author')}' (ID: {m.get('author_channel_id')}) | Msg: '{m.get('message')}'")

# Se não achou exato 'kotal', vamos listar mensagens dos últimos 15 minutos (a partir das 11:13 até 11:27)
if not matches:
    print("\nNenhuma ocorrência exata de 'kotal'. Listando autores que enviaram mensagens entre 11:15 e 11:28:")
    recent_authors = set()
    for m in lines[-300:]:
        recent_authors.add(f"{m.get('author')} (última msg: {m.get('message')[:30]})")
    for ra in list(recent_authors)[:25]:
        print(f"  - {ra}")
