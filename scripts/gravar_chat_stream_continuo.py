#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gravador Contínuo de Chat ao Vivo do YouTube em Tempo Real (Zero Perdas & Auto-Reconexão)
Utiliza pytchat para escutar o stream contínuo e salvar cada mensagem em JSON Lines (.jsonl).
Mantém desduplicação por timestamp e reconecta automaticamente em caso de instabilidade.
"""

import sys
import os
import json
import time
import pytchat

try:
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
except Exception:
    pass

def iniciar_gravacao_continua(video_id, max_mensagens=None):
    os.makedirs("dados", exist_ok=True)
    out_jsonl = f"dados/live_chat_{video_id}_stream.jsonl"
    out_summary_json = f"dados/live_chat_{video_id}.json"
    
    print(f"📡 [INICIANDO GRAVAÇÃO CONTÍNUA] Conectando ao chat da live: {video_id}")
    print(f"💾 Destino: {out_jsonl}")
    sys.stdout.flush()
    
    # Carregar mensagens pré-existentes para evitar duplicações
    seen_keys = set()
    total_coletado = 0
    buffer_mensagens = []
    
    if os.path.exists(out_jsonl):
        try:
            with open(out_jsonl, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        obj = json.loads(line)
                        k = (obj.get("author_channel_id", ""), obj.get("timestamp_usec", 0), obj.get("message", ""))
                        seen_keys.add(k)
                        total_coletado += 1
                    except Exception:
                        pass
            print(f"ℹ️ Arquivo pré-existente com {total_coletado} mensagens únicas indexadas.")
            sys.stdout.flush()
        except Exception as e:
            print(f"⚠️ Erro ao indexar pré-existentes: {e}")
            sys.stdout.flush()

    tentativas_reconexao = 0
    max_recorrencias_vazias = 30  # se a live realmente acabou

    while True:
        try:
            print(f"🔄 Estabelecendo conexão pytchat com a live {video_id}...")
            sys.stdout.flush()
            chat = pytchat.create(video_id=video_id)
        except Exception as e:
            print(f"❌ Erro ao conectar pytchat: {e}. Aguardando 3s...")
            sys.stdout.flush()
            time.sleep(3)
            tentativas_reconexao += 1
            if tentativas_reconexao > 10:
                print("❌ Limite de tentativas de conexão atingido.")
                break
            continue

        tentativas_reconexao = 0
        with open(out_jsonl, "a", encoding="utf-8") as f_out:
            while chat.is_alive():
                try:
                    items = chat.get().sync_items()
                    for c in items:
                        key = (c.author.channelId, c.timestamp, c.message)
                        if key in seen_keys:
                            continue
                        seen_keys.add(key)
                        
                        msg_obj = {
                            "timestamp": c.datetime,
                            "timestamp_usec": c.timestamp,
                            "author": c.author.name,
                            "author_channel_id": c.author.channelId,
                            "message": c.message,
                            "amount_value": getattr(c, "amountValue", 0.0),
                            "amount_string": getattr(c, "amountString", "")
                        }
                        f_out.write(json.dumps(msg_obj, ensure_ascii=False) + "\n")
                        f_out.flush()
                        total_coletado += 1
                        buffer_mensagens.append(msg_obj)
                        
                        if total_coletado % 20 == 0:
                            print(f"📥 [{total_coletado} msgs] {c.datetime} | [{c.author.name}]: {c.message[:65]}")
                            sys.stdout.flush()
                            
                        if max_mensagens and total_coletado >= max_mensagens:
                            print(f"🏁 Limite especificado de {max_mensagens} mensagens atingido.")
                            sys.stdout.flush()
                            break
                            
                except Exception as err:
                    print(f"⚠️ Alerta durante processamento de itens: {err}")
                    sys.stdout.flush()
                    time.sleep(1)
                    
                if max_mensagens and total_coletado >= max_mensagens:
                    break
                    
                time.sleep(0.3)
                
        if max_mensagens and total_coletado >= max_mensagens:
            break
            
        print("⚠️ Conexão de chat encerrada ou oscilou. Verificando se a live continua ativa...")
        sys.stdout.flush()
        time.sleep(3)

    print(f"\n✅ Sessão finalizada. Total registrado: {total_coletado} mensagens.")
    sys.stdout.flush()
    
    if buffer_mensagens:
        try:
            with open(out_summary_json, "w", encoding="utf-8") as f_sum:
                json.dump(buffer_mensagens[-200:], f_sum, ensure_ascii=False, indent=2)
        except Exception:
            pass

if __name__ == "__main__":
    vid = sys.argv[1] if len(sys.argv) > 1 else "v4BU8t1KbZI"
    lim = int(sys.argv[2]) if len(sys.argv) > 2 else None
    iniciar_gravacao_continua(vid, lim)
