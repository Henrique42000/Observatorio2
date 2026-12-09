#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Enriquece metadados de vídeos em paralelo (ThreadPoolExecutor) para garantir que
100% dos arquivos de comentários estejam vinculados ao seu canal de origem no YouTube.
"""

import os
import sys
import glob
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

import yt_dlp

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
META_DIR = os.path.join(DADOS_DIR, "meta")
COMMENTS_DIR = os.path.join(DADOS_DIR, "comments")
os.makedirs(META_DIR, exist_ok=True)

MANUAL_MAP = {
    'tX4G6MFsAVE': {'uploader': 'CHIEF ™️', 'channel': 'CHIEF ™️', 'title': 'CHIEF RESPONDE NANDO MOURA NO 3 IRMÃOS'},
    'hSUhWdeok-g': {'uploader': 'MBL - Movimento Brasil Livre', 'channel': 'MBL - Movimento Brasil Livre', 'title': 'A EXTINÇÃO DE NANDO MOURA'},
    'CkWK3xYDI4Y': {'uploader': 'MBL - Movimento Brasil Livre', 'channel': 'MBL - Movimento Brasil Livre', 'title': 'LIVE CONGRESSO MBL 2024'},
    'v4BU8t1KbZI': {'uploader': 'MBL - Movimento Brasil Livre', 'channel': 'MBL - Movimento Brasil Livre', 'title': 'SUPERLIVE MBL'},
    'ZzSDfwQ6nio': {'uploader': 'Nando Moura', 'channel': 'Nando Moura', 'title': 'A TRAIÇÃO DO MBL'},
    'o7q-_Kz9qts': {'uploader': 'Marcelo Brigadeiro', 'channel': 'Marcelo Brigadeiro', 'title': 'REACT NANDO MOURA 3 IRMAOS'},
    'eQxBSOgG91Y': {'uploader': 'Arthur do Val - Mamaefalei', 'channel': 'Arthur do Val - Mamaefalei', 'title': 'A VERDADE SOBRE O NANDO MOURA'},
    'P8lshTiMVx4': {'uploader': 'Super Xandao', 'channel': 'Super Xandao', 'title': 'XANDAO RESPONDE NANDO MOURA'},
    'WHFYp63azEA': {'uploader': '3 Irmãos Podcast', 'channel': '3 Irmãos Podcast', 'title': 'NANDO MOURA - 3 IRMÃOS PODCAST #164'},
    'wMEXIkViOVY': {'uploader': 'Desce a Letra Show', 'channel': 'Desce a Letra Show', 'title': 'CAUÊ MOURA RESPONDE NANDO MOURA'},
    'X8xgU370b8s': {'uploader': 'Desculpa Qualquer Coisa', 'channel': 'Desculpa Qualquer Coisa', 'title': 'MIGUEL E CESCON - DESFORRA'},
    '5fVkVOm9F04': {'uploader': 'Nando Moura', 'channel': 'Nando Moura', 'title': 'O FIM DO MBL'},
    'ND-f7T-Qfx4': {'uploader': 'Kim Kataguiri', 'channel': 'Kim Kataguiri', 'title': 'RESPOSTA AO NANDO MOURA'}
}

def obter_todos_video_ids():
    pattern = re.compile(r'comments_([A-Za-z0-9_-]{11})\.json')
    vids = set()
    files = glob.glob(os.path.join(COMMENTS_DIR, "comments_*.json")) + glob.glob(os.path.join(DADOS_DIR, "comments_*.json"))
    for f in files:
        m = pattern.search(f)
        if m:
            vids.add(m.group(1))
    return sorted(list(vids))

def resolver_video(vid):
    meta_file = os.path.join(META_DIR, f"{vid}.json")
    if os.path.exists(meta_file):
        try:
            with open(meta_file, 'r', encoding='utf-8') as f:
                d = json.load(f)
                canal = d.get('uploader') or d.get('channel') or 'Desconhecido'
                titulo = d.get('title', 'Sem Título')
                if canal != 'Desconhecido':
                    return vid, {'canal': canal, 'title': titulo}
        except:
            pass

    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'skip_download': True,
        'extract_flat': True,
        'ignoreerrors': True
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            url = f"https://www.youtube.com/watch?v={vid}"
            info = ydl.extract_info(url, download=False)
            if info:
                canal = info.get('uploader') or info.get('channel') or 'Desconhecido'
                titulo = info.get('title') or 'Sem Título'
                dados_salvar = {
                    "id": vid,
                    "title": titulo,
                    "uploader": canal,
                    "channel": canal,
                    "channel_id": info.get('channel_id', ''),
                    "upload_date": info.get('upload_date', ''),
                    "duration": info.get('duration', 0),
                    "view_count": info.get('view_count', 0),
                    "like_count": info.get('like_count', 0)
                }
                with open(meta_file, 'w', encoding='utf-8') as mf:
                    json.dump(dados_salvar, mf, ensure_ascii=False, indent=2)
                return vid, {'canal': canal, 'title': titulo}
    except Exception:
        pass
    return vid, {'canal': 'Desconhecido', 'title': vid}

def main():
    vids = obter_todos_video_ids()
    print(f"[+] Total de Video IDs identificados com comentários: {len(vids)}")
    
    # 1. Aplicar mapeamento manual
    for vid, meta in MANUAL_MAP.items():
        meta_file = os.path.join(META_DIR, f"{vid}.json")
        if not os.path.exists(meta_file):
            with open(meta_file, 'w', encoding='utf-8') as f:
                json.dump({"id": vid, **meta}, f, ensure_ascii=False, indent=2)

    # 2. Resolução paralela
    mapa_final = {}
    print(f"[+] Iniciando resolução com 8 threads concorrentes...")
    
    with ThreadPoolExecutor(max_workers=8) as executor:
        futures = {executor.submit(resolver_video, vid): vid for vid in vids}
        for future in as_completed(futures):
            vid, res = future.result()
            mapa_final[vid] = res

    # 3. Salva mapa consolidado
    mapa_path = os.path.join(DADOS_DIR, "mapa_video_canal.json")
    with open(mapa_path, 'w', encoding='utf-8') as f:
        json.dump(mapa_final, f, ensure_ascii=False, indent=2)
        
    resolvidos = sum(1 for v, r in mapa_final.items() if r['canal'] not in ['Desconhecido', 'Indisponível / Deletado'])
    print(f"\n[✅] Mapa consolidado salvo em {mapa_path}:")
    print(f"    - Total de vídeos: {len(mapa_final)}")
    print(f"    - Canais identificados com sucesso: {resolvidos} ({resolvidos/len(mapa_final)*100:.1f}%)")

if __name__ == "__main__":
    main()
