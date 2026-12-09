# -*- coding: utf-8 -*-
"""
Script de consolidação e atualização em tempo real para o Dossiê R169.
Mescla as mensagens do stream contínuo com a base inicial, desduplica,
atualiza o banco SQLite e reprocessa o motor forense V2.
"""

import json
import os
import sys
import sqlite3
import subprocess

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

video_id = "2w3ow8x7q_s"

# 1. Carregar mensagens existentes e novas
seen_keys = set()
all_comments = []

# Base inicial
comments_file = f"dados/comments/comments_{video_id}.json"
if os.path.exists(comments_file):
    try:
        with open(comments_file, "r", encoding="utf-8") as f:
            for item in json.load(f):
                k = (item.get("author_id", "") or item.get("author", ""), str(item.get("timestamp", "")), item.get("text", ""))
                if k not in seen_keys:
                    seen_keys.add(k)
                    all_comments.append(item)
    except Exception as e:
        print(f"Erro lendo comments_{video_id}.json: {e}")

# Base do stream contínuo
stream_file = f"dados/live_chat_{video_id}_stream.jsonl"
if os.path.exists(stream_file):
    try:
        with open(stream_file, "r", encoding="utf-8", errors="ignore") as f:
            for idx, line in enumerate(f):
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                    k = (obj.get("author_channel_id", "") or obj.get("author", ""), str(obj.get("timestamp_usec", obj.get("timestamp", ""))), obj.get("message", ""))
                    if k not in seen_keys:
                        seen_keys.add(k)
                        all_comments.append({
                            "id": f"live_stream_{idx}",
                            "author": obj.get("author", ""),
                            "author_id": obj.get("author_channel_id", obj.get("author", "")),
                            "text": obj.get("message", ""),
                            "likes": 0,
                            "timestamp": obj.get("timestamp_usec", 0),
                            "datetime": obj.get("timestamp", ""),
                            "amount_value": obj.get("amount_value", 0.0),
                            "amount_string": obj.get("amount_string", "")
                        })
                except Exception:
                    pass
    except Exception as e:
        print(f"Erro lendo stream: {e}")

print(f"✅ Total consolidado de mensagens desduplicadas: {len(all_comments)}")

# Salvar JSON consolidado
with open(comments_file, "w", encoding="utf-8") as f:
    json.dump(all_comments, f, ensure_ascii=False, indent=2)
print(f"💾 Salvo em: {comments_file}")

live_chat_summary = f"dados/live_chat_{video_id}.json"
with open(live_chat_summary, "w", encoding="utf-8") as f:
    json.dump(all_comments, f, ensure_ascii=False, indent=2)
print(f"💾 Salvo em: {live_chat_summary}")

# Inserir incrementalmente no banco_perfis_audiencia.db
db_path = "dados/banco_perfis_audiencia.db"
conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Atualizar perfil_canal_detalhe e perfis_autores
autores_map = {}
for c in all_comments:
    aid = c.get("author_id") or c.get("author")
    aname = c.get("author") or aid
    if aid not in autores_map:
        autores_map[aid] = {"name": aname, "count": 0}
    autores_map[aid]["count"] += 1

canal_nome = "Lives do Francisco"
for aid, info in autores_map.items():
    # perfis_autores
    cur.execute("""
        INSERT INTO perfis_autores (author_id, author_name, total_comentarios_observatorio, total_curtidas, data_primeiro_registro, data_ultimo_registro)
        VALUES (?, ?, ?, 0, datetime('now'), datetime('now'))
        ON CONFLICT(author_id) DO UPDATE SET
            total_comentarios_observatorio = total_comentarios_observatorio + ?,
            data_ultimo_registro = datetime('now')
    """, (aid, info["name"], info["count"], info["count"]))
    
    # perfil_canal_detalhe
    cur.execute("""
        INSERT INTO perfil_canal_detalhe (author_id, author_name, canal_nome, qtd_comentarios, qtd_curtidas, comentario_mais_curtido, max_curtidas, porcentagem_do_autor)
        VALUES (?, ?, ?, ?, 0, '', 0, 100.0)
        ON CONFLICT(author_id, canal_nome) DO UPDATE SET
            qtd_comentarios = qtd_comentarios + ?
    """, (aid, info["name"], canal_nome, info["count"], info["count"]))

conn.commit()
conn.close()
print("💾 Banco SQLite atualizado com sucesso!")
