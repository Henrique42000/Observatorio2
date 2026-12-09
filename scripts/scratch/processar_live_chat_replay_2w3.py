#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Processador e Normalizador do Live Chat Completo pós-live (2w3ow8x7q_s)
Observatório 2026
"""

import json
import os
import re
import sys
from datetime import datetime, timezone, timedelta
from collections import Counter

# Forçar UTF-8
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

replay_path = 'dados/live_chat_replay_2w3ow8x7q_s.live_chat.json'
comments_json_path = 'dados/comments/comments_2w3ow8x7q_s.json'
db_path = 'dados/banco_perfis_audiencia.db'

messages = []
superchats = []
memberships = []
stickers = []
author_counts = Counter()

if not os.path.exists(replay_path):
    print(f"ERRO: Arquivo {replay_path} não encontrado!")
    sys.exit(1)

total_lines = 0
with open(replay_path, 'r', encoding='utf-8', errors='ignore') as f:
    for line in f:
        total_lines += 1
        line = line.strip()
        if not line:
            continue
        try:
            item = json.loads(line)
        except Exception:
            continue

        replay_action = item.get('replayChatItemAction', {})
        offset_msec = replay_action.get('videoOffsetTimeMsec', '0')
        try:
            offset_sec = int(offset_msec) / 1000.0
        except Exception:
            offset_sec = 0.0

        offset_hh = int(offset_sec // 3600)
        offset_mm = int((offset_sec % 3600) // 60)
        offset_ss = int(offset_sec % 60)
        offset_str = f"{offset_hh:02d}:{offset_mm:02d}:{offset_ss:02d}"

        actions = replay_action.get('actions', [])
        for action in actions:
            item_action = action.get('addChatItemAction', {}).get('item', {})
            
            # Texto normal
            renderer = item_action.get('liveChatTextMessageRenderer')
            if renderer:
                author_name = renderer.get('authorName', {}).get('simpleText', 'Anônimo')
                author_id = renderer.get('authorExternalChannelId', '')
                runs = renderer.get('message', {}).get('runs', [])
                text = ''.join([r.get('text', '') for r in runs if 'text' in r]).strip()
                timestamp_usec = renderer.get('timestampUsec', '0')
                timestamp_text = renderer.get('timestampText', {}).get('simpleText', offset_str)
                badges = [b.get('liveChatAuthorBadgeRenderer', {}).get('tooltip', '') for b in renderer.get('authorBadges', [])]
                
                # Check for member or mod
                is_member = any('Membro' in b or 'Member' in b for b in badges)
                is_mod = any('Moderador' in b or 'Moderator' in b for b in badges)

                if text:
                    msg_obj = {
                        'id': renderer.get('id', f"live_{total_lines}"),
                        'text': text,
                        'author': author_name,
                        'author_id': author_id,
                        'timestamp': timestamp_text,
                        'video_offset_sec': offset_sec,
                        'video_offset_str': offset_str,
                        'timestamp_usec': timestamp_usec,
                        'is_member': is_member,
                        'is_mod': is_mod,
                        'type': 'chat'
                    }
                    messages.append(msg_obj)
                    author_counts[author_name] += 1

            # Superchat pago
            sc_renderer = item_action.get('liveChatPaidMessageRenderer')
            if sc_renderer:
                author_name = sc_renderer.get('authorName', {}).get('simpleText', 'Anônimo')
                author_id = sc_renderer.get('authorExternalChannelId', '')
                amount = sc_renderer.get('purchaseAmountText', {}).get('simpleText', '')
                runs = sc_renderer.get('message', {}).get('runs', [])
                msg = ''.join([r.get('text', '') for r in runs if 'text' in r]).strip()
                timestamp_text = sc_renderer.get('timestampText', {}).get('simpleText', offset_str)

                sc_obj = {
                    'author': author_name,
                    'author_id': author_id,
                    'amount': amount,
                    'message': msg,
                    'timestamp': timestamp_text,
                    'video_offset_sec': offset_sec,
                    'video_offset_str': offset_str,
                    'type': 'superchat'
                }
                superchats.append(sc_obj)
                messages.append({
                    'id': sc_renderer.get('id', f"sc_{total_lines}"),
                    'text': f"[SUPERCHAT {amount}] {msg}" if msg else f"[SUPERCHAT {amount}]",
                    'author': author_name,
                    'author_id': author_id,
                    'timestamp': timestamp_text,
                    'video_offset_sec': offset_sec,
                    'video_offset_str': offset_str,
                    'is_superchat': True,
                    'amount': amount,
                    'type': 'superchat'
                })
                author_counts[author_name] += 1

            # Membership
            mem_renderer = item_action.get('liveChatMembershipItemRenderer')
            if mem_renderer:
                author_name = mem_renderer.get('authorName', {}).get('simpleText', 'Anônimo')
                memberships.append({
                    'author': author_name,
                    'timestamp': offset_str
                })

print(f"Total lines in replay file: {total_lines}")
print(f"Total live chat text messages: {len(messages)}")
print(f"Total Superchats: {len(superchats)}")
print(f"Total Memberships: {len(memberships)}")
print(f"Total Unique Authors in Live Chat: {len(author_counts)}")

# Salvar JSON do live chat parsed
parsed_out = {
    'video_id': '2w3ow8x7q_s',
    'total_messages': len(messages),
    'unique_authors': len(author_counts),
    'total_superchats': len(superchats),
    'superchats': superchats,
    'top_authors': author_counts.most_common(20),
    'messages': messages
}

with open('dados/live_chat_parsed_2w3ow8x7q_s.json', 'w', encoding='utf-8') as f:
    json.dump(parsed_out, f, ensure_ascii=False, indent=2)

print("Salvo em dados/live_chat_parsed_2w3ow8x7q_s.json")

# Agora integrar com os comentários permanentes existentes
# Lendo comentários permanentes de comments_2w3ow8x7q_s.json
perm_comments = []
if os.path.exists(comments_json_path):
    with open(comments_json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        if isinstance(data, list):
            perm_comments = data
        elif isinstance(data, dict) and 'comments' in data:
            perm_comments = data['comments']

print(f"Comentários permanentes existentes: {len(perm_comments)}")

# Normalizar formato unificado para motor forense
consolidated = []
# Primeiro os comentários permanentes (garantindo campos padronizados)
for c in perm_comments:
    # Se já é do live chat que tínhamos colocado antes, evitamos duplicar com o replay completo
    if c.get('id', '').startswith('live_') or c.get('source') == 'live_chat':
        continue
    c_norm = {
        'id': c.get('id', ''),
        'text': c.get('text', ''),
        'author': c.get('author', ''),
        'author_id': c.get('author_id', ''),
        'like_count': c.get('like_count', 0),
        'timestamp': c.get('timestamp', ''),
        'published_at': c.get('published_at', ''),
        'source': 'permanent_comment'
    }
    consolidated.append(c_norm)

# Adicionar mensagens do live chat replay completo
for m in messages:
    m_norm = {
        'id': m.get('id', ''),
        'text': m.get('text', ''),
        'author': m.get('author', ''),
        'author_id': m.get('author_id', ''),
        'like_count': 0,
        'timestamp': m.get('video_offset_str', ''),
        'published_at': m.get('timestamp', ''),
        'video_offset_sec': m.get('video_offset_sec', 0),
        'is_superchat': m.get('is_superchat', False),
        'amount': m.get('amount', ''),
        'source': 'live_chat_replay'
    }
    consolidated.append(m_norm)

print(f"Total Consolidado pós-live: {len(consolidated)} mensagens ({len(perm_comments)} permanentes + {len(messages)} live chat replay)")

with open(comments_json_path, 'w', encoding='utf-8') as f:
    json.dump(consolidated, f, ensure_ascii=False, indent=2)

print(f"Base consolidada salva com sucesso em {comments_json_path}!")
