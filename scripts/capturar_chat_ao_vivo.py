#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Captura de Chat ao Vivo do YouTube em Tempo Real (Headless / Zero Scraper Visual)
Conecta diretamente à API InnerTube do YouTube via HTTP POST e extrai mensagens instantâneas.
"""

import sys
import re
import json
import urllib.request
import os

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

def capturar_chat_ao_vivo(video_id_or_url, limite=30, salvar_json=True):
    # Extract clean video id
    m = re.search(r'([a-zA-Z0-9_-]{11})', video_id_or_url)
    video_id = m.group(1) if m else video_id_or_url
    
    url = f"https://www.youtube.com/watch?v={video_id}"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    )
    html = urllib.request.urlopen(req, timeout=10).read().decode("utf-8", errors="ignore")
    
    api_key_match = re.search(r'"INNERTUBE_API_KEY":"([^"]+)"', html)
    api_key = api_key_match.group(1) if api_key_match else None
    
    continuation_match = re.search(r'"continuation":"([^"]+)"', html)
    continuation = continuation_match.group(1) if continuation_match else None
    
    client_version_match = re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"', html)
    client_version = client_version_match.group(1) if client_version_match else "2.20240101.00.00"
    
    if not (api_key and continuation):
        print("❌ Não foi possível obter credenciais do chat ao vivo (a live pode estar sem chat ativo).")
        return []
        
    api_url = f"https://www.youtube.com/youtubei/v1/live_chat/get_live_chat?key={api_key}"
    payload = {
        "context": {
            "client": {
                "clientName": "WEB",
                "clientVersion": client_version
            }
        },
        "continuation": continuation
    }
    
    req_api = urllib.request.Request(
        api_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
    )
    
    res = urllib.request.urlopen(req_api, timeout=10).read().decode("utf-8", errors="ignore")
    data = json.loads(res)
    
    actions = data.get("continuationContents", {}).get("liveChatContinuation", {}).get("actions", [])
    messages = []
    for act in actions:
        item = act.get("addChatItemAction", {}).get("item", {})
        msg_renderer = item.get("liveChatTextMessageRenderer")
        if msg_renderer:
            author = msg_renderer.get("authorName", {}).get("simpleText", "Anônimo")
            runs = msg_renderer.get("message", {}).get("runs", [])
            text = "".join([r.get("text", "") for r in runs])
            ts = msg_renderer.get("timestampUsec", "")
            messages.append({"author": author, "text": text, "timestamp": ts})
            
    print(f"💬 [LIVE CHAT] {len(messages)} mensagens capturadas em tempo real (exibindo até {limite}):\n" + "="*80)
    for m in messages[:limite]:
        print(f"[{m['author']}]: {m['text']}")
    print("="*80)
    
    if salvar_json and messages:
        out_path = f"dados/live_chat_{video_id}.json"
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(messages, f, ensure_ascii=False, indent=2)
        print(f"💾 Mensagens salvas com sucesso em: {out_path}")
        
    return messages

if __name__ == "__main__":
    vid = sys.argv[1] if len(sys.argv) > 1 else "gyEESYKtUA8"
    capturar_chat_ao_vivo(vid)
