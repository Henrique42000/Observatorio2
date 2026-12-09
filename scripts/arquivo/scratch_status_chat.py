import json

path = 'dados/live_chat_v4BU8t1KbZI_stream.jsonl'
with open(path, 'r', encoding='utf-8') as f:
    lines = [json.loads(line) for line in f if line.strip()]

total = len(lines)
print(f"TOTAL_MSGS={total}")

if lines:
    t_first = lines[0].get("timestamp")
    t_last = lines[-1].get("timestamp")
    print(f"T_FIRST={t_first}")
    print(f"T_LAST={t_last}")
    
    superchats = [m for m in lines if m.get("amount_value", 0) > 0 or m.get("amount_string")]
    print(f"TOTAL_SUPERCHATS={len(superchats)}")
    for sc in superchats:
        print(f"  SC: [{sc.get('timestamp')}] {sc.get('author')}: {sc.get('amount_string')} - {sc.get('message')}")
        
    authors = set(m.get("author_channel_id") or m.get("author") for m in lines)
    print(f"TOTAL_AUTORES_UNICOS={len(authors)}")
    
    # Taxa recente (últimos 60s)
    # se houver timestamps
    print("\nULTIMAS 5 MENSAGENS:")
    for m in lines[-5:]:
        print(f"  [{m.get('timestamp')}] {m.get('author')}: {m.get('message')}")
