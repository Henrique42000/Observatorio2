import json
import sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

print("=== 1. ANALISANDO SUPERCHATS COM MENSAGEM ===")
with open('dados/live_chat_parsed_ZzSDfwQ6nio.json', 'r', encoding='utf-8') as f:
    parsed = json.load(f)

scs = [s for s in parsed.get('superchats', []) if s.get('message')]
print(f"Total Superchats com mensagem de texto: {len(scs)}")
for idx, s in enumerate(scs[:25], 1):
    author = s.get('author', 'Anônimo')
    amt = s.get('amount', '')
    msg = s.get('message', '').replace('\n', ' ')
    print(f"{idx}. [{amt}] @{author}: {msg}")

print("\n=== 2. ANALISANDO LIVE CHAT FULL (JSONL) ===")
import re
hindi_pattern = re.compile(r'[\u0900-\u097F]')
hindi_msgs = []
authors = Counter()
texts = Counter()
superchats_full = []
total_lines = 0

with open('dados/live_chat_full_ZzSDfwQ6nio.live_chat.json', 'r', encoding='utf-8') as f:
    for line in f:
        total_lines += 1
        try:
            item = json.loads(line)
            action = item.get('replayChatItemAction', {}).get('actions', [{}])[0]
            item_action = action.get('addChatItemAction', {}).get('item', {})
            
            renderer = item_action.get('liveChatTextMessageRenderer')
            if renderer:
                author = renderer.get('authorName', {}).get('simpleText', '')
                runs = renderer.get('message', {}).get('runs', [])
                text = ''.join([r.get('text', '') for r in runs])
                time_str = renderer.get('timestampText', {}).get('simpleText', '')
                
                authors[author] += 1
                texts[text] += 1
                if hindi_pattern.search(text):
                    hindi_msgs.append((author, text, time_str))

            sc_renderer = item_action.get('liveChatPaidMessageRenderer')
            if sc_renderer:
                author = sc_renderer.get('authorName', {}).get('simpleText', '')
                amount = sc_renderer.get('purchaseAmountText', {}).get('simpleText', '')
                runs = sc_renderer.get('message', {}).get('runs', [])
                msg = ''.join([r.get('text', '') for r in runs])
                time_str = sc_renderer.get('timestampText', {}).get('simpleText', '')
                superchats_full.append({
                    'author': author,
                    'amount': amount,
                    'message': msg,
                    'time': time_str
                })
        except Exception:
            pass

print(f"Total de linhas/ações no live chat: {total_lines}")
print(f"Total de autores distintos no live chat: {len(authors)}")
print(f"Total de Super Chats capturados no JSONL: {len(superchats_full)}")
sc_with_msg = [s for s in superchats_full if s['message']]
print(f"Super Chats com mensagem de texto: {len(sc_with_msg)}")
for idx, s in enumerate(sc_with_msg[:25], 1):
    print(f"  {idx}. [{s['amount']} | {s['time']}] @{s['author']}: {s['message']}")

print(f"\nMensagens em Hindi / Indianas detectadas no live chat: {len(hindi_msgs)}")
for a, t, tm in hindi_msgs[:15]:
    print(f"  [HINDI BOT | {tm}] @{a}: {t}")

print("\nTop 15 Autores mais frequentes no Live Chat (Spammers/Flooders):")
for a, c in authors.most_common(15):
    print(f"  @{a}: {c} mensagens")

print("\nTop 15 Frases mais repetidas no Live Chat (Copy-Paste / Chants):")
for t, c in texts.most_common(15):
    if len(t.strip()) > 3:
        print(f"  [{c}x] {t[:80]}")

print("\n=== 3. DETALHES FORENSES MOTOR V2 ===")
with open('dados/forense_ZzSDfwQ6nio.json', 'r', encoding='utf-8') as f:
    forense = json.load(f)

print("Contas cadastradas detectadas:", len(forense['profiling_autores']['contas_cadastradas_detectadas']))
for c in forense['profiling_autores']['contas_cadastradas_detectadas']:
    print(f"  @{c.get('author')}: {c.get('total_msgs')} msgs | IMC: {c.get('imc_score')} | Grau: {c.get('grau_certeza')} | Polo: {c.get('polo_militancia')}")

print("\nPerfis suspeitos (Single-Topic / Alto Volume):", len(forense['profiling_autores']['perfis_suspeitos']))
for p in forense['profiling_autores']['perfis_suspeitos']:
    print(f"  @{p.get('author')}: {p.get('total_msgs')} msgs | H_char: {p.get('shannon_char')} | Single-Topic: {p.get('single_topic_ratio')}%")

print("\nTTPs DISARM Detectadas:")
for ttp in forense['disarm_ttps']['ttps']:
    print(f"  [{ttp.get('id')}] {ttp.get('nome')} | Severidade: {ttp.get('severidade')} | Confiança: {ttp.get('confianca')}% | Desc: {ttp.get('descricao')}")

print("\nMatriz ACH - Evidências:")
for ev in forense['ach_heuer']['evidencias']:
    print(f"  {ev.get('id')}: {ev.get('descricao')} -> H1: {ev.get('h1')}, H2: {ev.get('h2')}, H3: {ev.get('h3')}")
