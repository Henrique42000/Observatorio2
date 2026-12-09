#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import os
import glob
import json
import re

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")

# 1. Comentários permanentes (VOD)
comment_files = glob.glob(os.path.join(DADOS_DIR, "comments", "*.json")) + glob.glob(os.path.join(DADOS_DIR, "comments_*.json"))
comment_files = sorted(list(set(comment_files)))

total_vod_comments = 0
vod_authors = set()

for f in comment_files:
    try:
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            data = json.load(fp)
            items = data if isinstance(data, list) else data.get("comments", [])
            total_vod_comments += len(items)
            for c in items:
                aid = c.get("author_id") or c.get("author")
                if aid:
                    vod_authors.add(aid)
    except Exception:
        pass

# 2. Live Chat
live_chat_files = glob.glob(os.path.join(DADOS_DIR, "*.live_chat.json")) + glob.glob(os.path.join(DADOS_DIR, "live_chat_*.json"))
total_live_messages = 0
live_authors = set()

for lf in live_chat_files:
    try:
        with open(lf, "r", encoding="utf-8", errors="ignore") as fp:
            for line in fp:
                if "authorExternalChannelId" in line:
                    total_live_messages += 1
                    m = re.search(r'"authorExternalChannelId":\s*"([^"]+)"', line)
                    if m:
                        live_authors.add(m.group(1))
    except Exception:
        pass

# 3. Base de Contas Inorgânicas / Watchlist
db_inorganicos = os.path.join(DADOS_DIR, "base_contas_inorganicas_bots.json")
total_watchlist = 0
if os.path.exists(db_inorganicos):
    with open(db_inorganicos, "r", encoding="utf-8") as fp:
        db_data = json.load(fp)
        total_watchlist = len(db_data.get("perfis", []))

all_unique_authors = vod_authors.union(live_authors)

print(f"Total de Arquivos de Comentários VOD: {len(comment_files)}")
print(f"Total de Comentários VOD Minerados: {total_vod_comments:,}")
print(f"Total de Autores Únicos em VOD: {len(vod_authors):,}")
print(f"Total de Mensagens de Live Chat: {total_live_messages:,}")
print(f"Total de Autores Únicos em Live Chat: {len(live_authors):,}")
print(f"CENSO TOTAL DE AUTORES ÚNICOS (VOD + Chat): {len(all_unique_authors):,}")
print(f"Funil de Alta Suspeição / Watchlist Filtrada: {total_watchlist:,}")
