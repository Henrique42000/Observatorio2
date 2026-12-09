import json

path = 'dados/live_chat_v4BU8t1KbZI_stream.jsonl'
with open(path, 'r', encoding='utf-8') as f:
    lines = [json.loads(line) for line in f if line.strip()]

print(f"Total de mensagens: {len(lines)}")
emmanuel_queries = []
for m in lines:
    msg = m.get('message', '').lower()
    if ('emanuel' in msg or 'emmanuel' in msg) and ('quem' in msg or 'oq' in msg or 'o que' in msg or 'quem é' in msg):
        emmanuel_queries.append(m)

print(f"\nMensagens de dúvida genuína sobre 'Quem é Emmanuel' ({len(emmanuel_queries)} encontradas):")
for eq in emmanuel_queries:
    print(f"  [{eq.get('timestamp')}] {eq.get('author')}: '{eq.get('message')}'")
