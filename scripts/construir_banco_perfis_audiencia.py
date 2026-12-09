#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🏛️ SISTEMA DE INTELIGÊNCIA DE AUDIÊNCIA E PERFIS DE COMENTARISTAS
Observatório do Cenário Político Brasileiro 2026

Processa mais de 80.000 comentários de 190+ vídeos e live chats para:
1. Mapear comentaristas por canal (Nando Moura, MBL, Desce a Letra, Chief, Flow, etc.);
2. Traçar perfis comportamentais (Fãs Leais/Monobolha, Invasores de Bolha/Raid, Espectadores Transversais, Super-Comentaristas);
3. Cruzar com a base inorgânica (Watchlist de Bots e Militância Coordenada com IMC);
4. Salvar tudo em banco de dados SQLite local robusto (dados/banco_perfis_audiencia.db);
5. Exportar JSON de inteligência (dados/banco_perfis_engajados.json);
6. Gerar relatório executivo canônico em Markdown (relatorios/MAPA_AUDIENCIA_E_PERFIS_POR_CANAL.md).
"""

import os
import sys
import glob
import json
import re
import sqlite3
from collections import defaultdict, Counter
from datetime import datetime

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
COMMENTS_DIR = os.path.join(DADOS_DIR, "comments")
META_DIR = os.path.join(DADOS_DIR, "meta")
RELATORIOS_DIR = os.path.join(BASE_DIR, "relatorios")

DB_PATH = os.path.join(DADOS_DIR, "banco_perfis_audiencia.db")
JSON_PATH = os.path.join(DADOS_DIR, "banco_perfis_engajados.json")
REPORT_PATH = os.path.join(RELATORIOS_DIR, "MAPA_AUDIENCIA_E_PERFIS_POR_CANAL.md")
WATCHLIST_PATH = os.path.join(DADOS_DIR, "base_contas_inorganicas_bots.json")
VIDEO_MAP_PATH = os.path.join(DADOS_DIR, "mapa_video_canal.json")

# Normalização de nomes de canais para unificar variações
NORMALIZACAO_CANAIS = {
    'mbl': 'MBL - Movimento Brasil Livre',
    'mbl - movimento brasil livre': 'MBL - Movimento Brasil Livre',
    'movimento brasil livre': 'MBL - Movimento Brasil Livre',
    'renan santos': 'MBL - Movimento Brasil Livre',
    'nando moura': 'Nando Moura',
    'nandomouranoticias': 'Nando Moura',
    'arthur do val': 'Arthur do Val - Mamaefalei',
    'arthur do val - mamaefalei': 'Arthur do Val - Mamaefalei',
    'mamaefalei': 'Arthur do Val - Mamaefalei',
    'kim kataguiri': 'Kim Kataguiri',
    'desce a letra show': 'Desce a Letra Show',
    'desce a letra show - cuts': 'Desce a Letra Show',
    'cauê moura': 'Desce a Letra Show',
    'caue moura': 'Desce a Letra Show',
    'flow podcast': 'Flow Podcast',
    'cortes do flow': 'Flow Podcast',
    'cortes do flow [oficial]': 'Flow Podcast',
    'talk flow': 'Flow Podcast',
    'chief': 'CHIEF ™️',
    'chief ™️': 'CHIEF ™️',
    '3 irmãos podcast': '3 Irmãos Podcast',
    '3 irmãos': '3 Irmãos Podcast',
    'tres irmaos podcast': '3 Irmãos Podcast',
    'desculpa qualquer coisa': 'Desculpa Qualquer Coisa',
    'meteoro brasil': 'Meteoro Brasil',
    'arthur petry': 'Arthur Petry',
    'marcelo brigadeiro': 'Marcelo Brigadeiro',
    'super xandao': 'Super Xandao',
    'super xandão': 'Super Xandao',
    'tv coiote': 'TV Coiote',
    'zezo - o anti-herói': 'ZEZO - O Anti-Herói',
    'história cabeluda | gustavo gaiofato': 'História Cabeluda (Gaiofato)',
    'rubão geopolítica': 'Rubão Geopolítica',
    'humberto matos': 'Humberto Matos'
}

def normalizar_canal(canal_bruto):
    if not canal_bruto:
        return 'Outros / Desconhecido'
    norm = canal_bruto.strip().lower()
    for k, v in NORMALIZACAO_CANAIS.items():
        if k in norm:
            return v
    return canal_bruto.strip()

def carregar_watchlist():
    watchlist = {}
    if os.path.exists(WATCHLIST_PATH):
        try:
            with open(WATCHLIST_PATH, 'r', encoding='utf-8') as f:
                data = json.load(f)
                perfis_list = data.get('perfis') if isinstance(data, dict) else data
                if not isinstance(perfis_list, list):
                    perfis_list = []
                for item in perfis_list:
                    author = item.get('author') or item.get('autor') or item.get('author_id') or ''
                    author_id = item.get('author_id') or ''
                    info = {
                        'author_orig': author or author_id,
                        'imc': item.get('imc') or item.get('score', 0),
                        'polo': item.get('polo', 'Desconhecido'),
                        'status_certeza': item.get('categoria_adequada') or item.get('nivel_certeza') or item.get('status_certeza', 'Desconhecido'),
                        'padrao_suspeito': item.get('padrao_suspeito', '')
                    }
                    if author:
                        watchlist[author.strip().lower()] = info
                    if author_id:
                        watchlist[author_id.strip().lower()] = info
        except Exception as e:
            print(f"[!] Erro ao carregar watchlist: {e}")
    print(f"[+] Watchlist carregada: {len(watchlist)} chaves indexadas de contas monitoradas.")
    return watchlist

def carregar_mapa_videos():
    mapa = {}
    if os.path.exists(VIDEO_MAP_PATH):
        try:
            with open(VIDEO_MAP_PATH, 'r', encoding='utf-8') as f:
                mapa = json.load(f)
        except Exception:
            pass

    # Complementa com dados/meta/*.json
    for p in glob.glob(os.path.join(META_DIR, "*.json")):
        bname = os.path.splitext(os.path.basename(p))[0]
        vid = bname[5:] if bname.startswith('meta_') else bname
        if vid.endswith('_full'):
            vid = vid[:-5]
        try:
            with open(p, 'r', encoding='utf-8') as f:
                d = json.load(f)
                real_vid = d.get('video_id') or vid
                ch = d.get('uploader') or d.get('channel') or 'Outros'
                tit = d.get('title') or real_vid
                if real_vid not in mapa or mapa[real_vid].get('canal') in ['Desconhecido', None, 'Outros']:
                    mapa[real_vid] = {'canal': normalizar_canal(ch), 'title': tit}
        except Exception:
            pass

    print(f"[+] Mapa de vídeos carregado: {len(mapa)} vídeos vinculados a canais.")
    return mapa

def inicializar_banco(db_path):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    
    cur.execute("""
    CREATE TABLE IF NOT EXISTS perfis_autores (
        author_id TEXT PRIMARY KEY,
        author_name TEXT,
        total_comentarios INTEGER,
        total_curtidas INTEGER,
        media_curtidas REAL,
        max_curtidas INTEGER,
        total_videos_interagidos INTEGER,
        total_canais_frequentados INTEGER,
        canal_predominante TEXT,
        comentarios_canal_predominante INTEGER,
        taxa_fidelidade_pct REAL,
        arqueotipo_comportamental TEXT,
        na_watchlist INTEGER,
        imc_score REAL,
        polo_politico TEXT,
        status_certeza TEXT,
        top_comentario_texto TEXT,
        top_comentario_likes INTEGER,
        top_comentario_canal TEXT,
        atualizado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    cur.execute("""
    CREATE TABLE IF NOT EXISTS perfil_canal_detalhe (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        author_id TEXT,
        author_name TEXT,
        canal_nome TEXT,
        qtd_comentarios INTEGER,
        qtd_curtidas INTEGER,
        comentario_mais_curtido TEXT,
        max_curtidas INTEGER,
        porcentagem_do_autor REAL,
        UNIQUE(author_id, canal_nome)
    )
    """)
    
    cur.execute("""
    CREATE TABLE IF NOT EXISTS canais_audiencia_resumo (
        canal_nome TEXT PRIMARY KEY,
        total_videos_analisados INTEGER,
        total_comentarios INTEGER,
        total_curtidas INTEGER,
        total_autores_unicos INTEGER,
        taxa_monocanal_fiel_pct REAL,
        qtd_contas_watchlist_detectadas INTEGER,
        top_fas_leais_json TEXT,
        top_invasores_json TEXT,
        top_influenciadores_comunitarios_json TEXT
    )
    """)
    
    cur.execute("""
    CREATE TABLE IF NOT EXISTS interseccao_audiencia_canais (
        canal_a TEXT,
        canal_b TEXT,
        autores_em_comum INTEGER,
        pct_sobre_canal_a REAL,
        pct_sobre_canal_b REAL,
        PRIMARY KEY (canal_a, canal_b)
    )
    """)

    # Índices para consultas instantâneas
    cur.execute("CREATE INDEX IF NOT EXISTS idx_perfis_canal ON perfis_autores(canal_predominante)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_perfis_arqueotipo ON perfis_autores(arqueotipo_comportamental)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_perfis_watchlist ON perfis_autores(na_watchlist)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_perfis_curtidas ON perfis_autores(total_curtidas DESC)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_perfis_comentarios ON perfis_autores(total_comentarios DESC)")
    
    conn.commit()
    return conn

def processar_dados_audiencia():
    print("\n" + "="*80)
    print("🚀 INICIANDO PROCESSAMENTO DO BANCO DE DADOS DE PERFIS E AUDIÊNCIA")
    print("="*80)
    
    watchlist = carregar_watchlist()
    video_map = carregar_mapa_videos()
    conn = inicializar_banco(DB_PATH)
    
    # Estruturas em memória para agregação
    # author_key -> dict de métricas
    autores = defaultdict(lambda: {
        'author_name': '',
        'author_id': '',
        'total_comentarios': 0,
        'total_curtidas': 0,
        'max_curtidas': 0,
        'top_comentario': {'text': '', 'likes': 0, 'canal': '', 'video_id': ''},
        'videos': set(),
        'canais': defaultdict(lambda: {
            'comentarios': 0,
            'curtidas': 0,
            'max_curtidas': 0,
            'top_comentario': ''
        })
    })
    
    # Estatísticas por canal
    canais_stats = defaultdict(lambda: {
        'videos': set(),
        'total_comentarios': 0,
        'total_curtidas': 0,
        'autores': set(),
        'watchlist_autores': set(),
        'autores_comentarios': defaultdict(int),
        'autores_curtidas': defaultdict(int),
        'autores_top_comentario': {}
    })
    
    # 1. Processar todos os arquivos comments_*.json e comentarios_*.json
    raw_files = (
        glob.glob(os.path.join(COMMENTS_DIR, "comments_*.json")) +
        glob.glob(os.path.join(COMMENTS_DIR, "comentarios_*.json")) +
        glob.glob(os.path.join(DADOS_DIR, "comments_*.json")) +
        glob.glob(os.path.join(DADOS_DIR, "comentarios_*.json"))
    )
    # Deduplica caminhos
    comment_files = sorted(list(set(raw_files)))
    vid_regex = re.compile(r'(?:comments_|comentarios_)([A-Za-z0-9_-]{11})\.json')
    
    print(f"\n[+] Extraindo comentários de {len(comment_files)} arquivos...")
    total_comentarios_lidos = 0
    
    for cfile in comment_files:
        m = vid_regex.search(cfile)
        if not m:
            continue
        vid = m.group(1)
        vinfo = video_map.get(vid, {})
        canal = normalizar_canal(vinfo.get('canal', 'Outros'))
        
        try:
            with open(cfile, 'r', encoding='utf-8') as f:
                raw_data = json.load(f)
                if isinstance(raw_data, list):
                    comments_data = raw_data
                elif isinstance(raw_data, dict):
                    comments_data = raw_data.get('comments', raw_data.get('comentarios', []))
                else:
                    continue
                
                canais_stats[canal]['videos'].add(vid)
                
                for c in comments_data:
                    author = c.get('author') or c.get('author_name') or ''
                    author_id = c.get('author_id') or ''
                    if not author and not author_id:
                        continue
                    if not author:
                        author = author_id
                    
                    text = c.get('text') or ''
                    likes = c.get('like_count') or c.get('likes') or 0
                    try:
                        likes = int(likes)
                    except:
                        likes = 0
                        
                    total_comentarios_lidos += 1
                    key = author.strip() if author.startswith('@') else (author_id.strip() if author_id else author.strip())
                    
                    # Atualiza autor
                    a = autores[key]
                    if not a['author_name'] or len(author) > len(a['author_name']):
                        a['author_name'] = author
                    if author_id and author_id.startswith('UC') and not a['author_id']:
                        a['author_id'] = author_id
                    a['total_comentarios'] += 1
                    a['total_curtidas'] += likes
                    a['videos'].add(vid)
                    
                    if likes > a['max_curtidas']:
                        a['max_curtidas'] = likes
                        a['top_comentario'] = {
                            'text': text[:280],
                            'likes': likes,
                            'canal': canal,
                            'video_id': vid
                        }
                        
                    # Detalhe por canal
                    c_det = a['canais'][canal]
                    c_det['comentarios'] += 1
                    c_det['curtidas'] += likes
                    if likes >= c_det['max_curtidas']:
                        c_det['max_curtidas'] = likes
                        c_det['top_comentario'] = text[:280]
                        
                    # Atualiza canal
                    canais_stats[canal]['total_comentarios'] += 1
                    canais_stats[canal]['total_curtidas'] += likes
                    canais_stats[canal]['autores'].add(key)
                    canais_stats[canal]['autores_comentarios'][key] += 1
                    canais_stats[canal]['autores_curtidas'][key] += likes
                    if key not in canais_stats[canal]['autores_top_comentario'] or likes > canais_stats[canal]['autores_top_comentario'][key]['likes']:
                        canais_stats[canal]['autores_top_comentario'][key] = {
                            'author_name': author,
                            'text': text[:280],
                            'likes': likes
                        }
                    
                    # Verifica Watchlist
                    auth_lower = author.strip().lower()
                    if auth_lower in watchlist or key.lower() in watchlist:
                        canais_stats[canal]['watchlist_autores'].add(key)
                        
        except Exception as e:
            print(f"[!] ERRO em {cfile}: {e}")

    # 2. Processar Live Chats em streaming JSONL e JSON
    live_chat_files = (
        glob.glob(os.path.join(DADOS_DIR, "live_chat_*_stream.jsonl")) +
        glob.glob(os.path.join(DADOS_DIR, "live_chat_*.json")) +
        glob.glob(os.path.join(DADOS_DIR, "*.live_chat.json")) +
        glob.glob(os.path.join(DADOS_DIR, "live", "*.json"))
    )
    live_chat_files = sorted(list(set(live_chat_files)))
    print(f"[+] Extraindo mensagens de {len(live_chat_files)} bases de Live Chat...")
    
    for lc_file in live_chat_files:
        # Detecta video_id no nome
        m = re.search(r'([A-Za-z0-9_-]{11})', os.path.basename(lc_file))
        vid = m.group(1) if m else 'custom_live'
        vinfo = video_map.get(vid, {})
        canal = normalizar_canal(vinfo.get('canal', 'Podcast 3 Irmãos'))
        
        canais_stats[canal]['videos'].add(vid)
        
        try:
            if lc_file.endswith('.jsonl'):
                with open(lc_file, 'r', encoding='utf-8') as f:
                    for line in f:
                        if not line.strip():
                            continue
                        try:
                            msg = json.loads(line)
                            author = msg.get('author_name') or msg.get('author') or ''
                            author_id = msg.get('author_channel_id') or msg.get('author_id') or ''
                            if not author and not author_id:
                                continue
                            if not author:
                                author = author_id
                            
                            text = msg.get('message') or msg.get('text') or ''
                            likes = 0
                            
                            total_comentarios_lidos += 1
                            key = author.strip() if author.startswith('@') else (author_id.strip() if author_id else author.strip())
                            
                            a = autores[key]
                            if not a['author_name'] or len(author) > len(a['author_name']):
                                a['author_name'] = author
                            if author_id and author_id.startswith('UC') and not a['author_id']:
                                a['author_id'] = author_id
                            a['total_comentarios'] += 1
                            a['videos'].add(vid)
                            
                            c_det = a['canais'][canal]
                            c_det['comentarios'] += 1
                            
                            canais_stats[canal]['total_comentarios'] += 1
                            canais_stats[canal]['autores'].add(key)
                            canais_stats[canal]['autores_comentarios'][key] += 1
                            
                            auth_lower = author.strip().lower()
                            if auth_lower in watchlist or key.lower() in watchlist:
                                canais_stats[canal]['watchlist_autores'].add(key)
                        except Exception:
                            pass
            else:
                with open(lc_file, 'r', encoding='utf-8') as f:
                    lc_data = json.load(f)
                    if isinstance(lc_data, dict):
                        msgs = lc_data.get('messages', lc_data.get('chat', lc_data.get('live_chat', [])))
                    elif isinstance(lc_data, list):
                        msgs = lc_data
                    else:
                        msgs = []
                    
                    for msg in msgs:
                        author = msg.get('author_name') or msg.get('author') or ''
                        author_id = msg.get('author_channel_id') or msg.get('author_id') or ''
                        if not author and not author_id:
                            continue
                        if not author:
                            author = author_id
                        
                        text = msg.get('message') or msg.get('text') or ''
                        likes = 0
                        
                        total_comentarios_lidos += 1
                        key = author.strip() if author.startswith('@') else (author_id.strip() if author_id else author.strip())
                        
                        a = autores[key]
                        if not a['author_name'] or len(author) > len(a['author_name']):
                            a['author_name'] = author
                        if author_id and author_id.startswith('UC') and not a['author_id']:
                            a['author_id'] = author_id
                        a['total_comentarios'] += 1
                        a['videos'].add(vid)
                        
                        c_det = a['canais'][canal]
                        c_det['comentarios'] += 1
                        
                        canais_stats[canal]['total_comentarios'] += 1
                        canais_stats[canal]['autores'].add(key)
                        canais_stats[canal]['autores_comentarios'][key] += 1
                        
                        auth_lower = author.strip().lower()
                        if auth_lower in watchlist or key.lower() in watchlist:
                            canais_stats[canal]['watchlist_autores'].add(key)
        except Exception:
            pass

    print(f"\n[✅] Leitura concluída: {total_comentarios_lidos} comentários/mensagens de {len(autores)} autores únicos!")
    
    # 3. Classificação Arquetípica e Inserção no SQLite
    print(f"[+] Classificando perfis e gravando dados no SQLite ({DB_PATH})...")
    
    cur = conn.cursor()
    # Limpa tabelas para recarga limpa
    cur.execute("DELETE FROM perfis_autores")
    cur.execute("DELETE FROM perfil_canal_detalhe")
    cur.execute("DELETE FROM canais_audiencia_resumo")
    
    perfis_export = []
    
    for author_id, a in autores.items():
        author_name = a['author_name']
        total_comms = a['total_comentarios']
        total_curtidas = a['total_curtidas']
        media_curtidas = round(total_curtidas / total_comms, 2) if total_comms > 0 else 0.0
        max_curtidas = a['max_curtidas']
        tot_vids = len(a['videos'])
        tot_canais = len(a['canais'])
        
        # Canal predominante
        canal_predom = 'Nenhum'
        comms_predom = 0
        for ch, ch_data in a['canais'].items():
            if ch_data['comentarios'] > comms_predom:
                comms_predom = ch_data['comentarios']
                canal_predom = ch
                
        taxa_fidelidade = round((comms_predom / total_comms) * 100, 1) if total_comms > 0 else 0.0
        
        # Watchlist check
        auth_lower = author_name.strip().lower()
        id_lower = author_id.strip().lower()
        w_item = watchlist.get(auth_lower) or watchlist.get(id_lower)
        
        na_watchlist = 1 if w_item else 0
        imc_score = float(w_item['imc']) if w_item else 0.0
        polo_politico = w_item['polo'] if w_item else 'Comunidade Geral'
        status_certeza = w_item['status_certeza'] if w_item else 'N/A'
        
        # Regras de Arqueótipo Comportamental
        if na_watchlist and imc_score >= 50:
            arqueotipo = '🤖 Militante Coordenado / Watchlist'
        elif tot_canais >= 3 and taxa_fidelidade < 65:
            arqueotipo = '🌐 Espectador Transversal / Debate Público'
        elif taxa_fidelidade >= 85 and total_comms >= 2:
            arqueotipo = '🛡️ Fã Devoto / Monobolha'
        elif total_comms >= 8 or total_curtidas >= 40:
            arqueotipo = '📢 Super-Comentarista Comunitário'
        elif taxa_fidelidade < 65 and total_comms >= 3:
            arqueotipo = '⚔️ Invasor de Bolha / Crítico Cross-Canal'
        else:
            arqueotipo = '💬 Espectador Esporádico / Casual'
            
        top_com = a['top_comentario']
        
        # Inserção no banco de dados SQLite
        cur.execute("""
        INSERT INTO perfis_autores (
            author_id, author_name, total_comentarios, total_curtidas, media_curtidas, max_curtidas,
            total_videos_interagidos, total_canais_frequentados, canal_predominante,
            comentarios_canal_predominante, taxa_fidelidade_pct, arqueotipo_comportamental,
            na_watchlist, imc_score, polo_politico, status_certeza,
            top_comentario_texto, top_comentario_likes, top_comentario_canal
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            author_id, author_name, total_comms, total_curtidas, media_curtidas, max_curtidas,
            tot_vids, tot_canais, canal_predom, comms_predom, taxa_fidelidade, arqueotipo,
            na_watchlist, imc_score, polo_politico, status_certeza,
            top_com['text'], top_com['likes'], top_com['canal']
        ))
        
        # Detalhe por canal
        for ch, ch_data in a['canais'].items():
            pct_autor = round((ch_data['comentarios'] / total_comms) * 100, 1)
            cur.execute("""
            INSERT INTO perfil_canal_detalhe (
                author_id, author_name, canal_nome, qtd_comentarios, qtd_curtidas,
                comentario_mais_curtido, max_curtidas, porcentagem_do_autor
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                author_id, author_name, ch, ch_data['comentarios'], ch_data['curtidas'],
                ch_data['top_comentario'], ch_data['max_curtidas'], pct_autor
            ))
            
        if total_comms >= 2 or total_curtidas >= 10 or na_watchlist:
            perfis_export.append({
                'author_id': author_id,
                'author_name': author_name,
                'total_comentarios': total_comms,
                'total_curtidas': total_curtidas,
                'media_curtidas': media_curtidas,
                'total_canais': tot_canais,
                'canal_predominante': canal_predom,
                'fidelidade_pct': taxa_fidelidade,
                'arqueotipo': arqueotipo,
                'na_watchlist': bool(na_watchlist),
                'imc': imc_score,
                'polo': polo_politico,
                'top_comentario': top_com
            })

    # 4. Resumo de Audiência por Canal
    canais_export = {}
    for canal, cdata in canais_stats.items():
        if cdata['total_comentarios'] == 0:
            continue
            
        tot_autores = len(cdata['autores'])
        tot_comms = cdata['total_comentarios']
        tot_likes = cdata['total_curtidas']
        
        # Calcula quantos autores são 100% monocanal
        monocanal_count = 0
        for auth_key in cdata['autores']:
            if len(autores[auth_key]['canais']) == 1:
                monocanal_count += 1
                
        taxa_monocanal = round((monocanal_count / tot_autores) * 100, 1) if tot_autores > 0 else 0.0
        
        # Top 10 Fãs Leais (alto volume e fidelidade máxima)
        candidatos_leais = []
        for auth_key in cdata['autores']:
            a = autores[auth_key]
            # fidelidade >= 80%
            predom = a['canal_predominante'] if 'canal_predominante' in a else canal
            if a['canais'][canal]['comentarios'] >= 2:
                pct = (a['canais'][canal]['comentarios'] / a['total_comentarios']) * 100
                if pct >= 75:
                    candidatos_leais.append({
                        'author_name': a['author_name'],
                        'comentarios_no_canal': a['canais'][canal]['comentarios'],
                        'curtidas_no_canal': a['canais'][canal]['curtidas'],
                        'fidelidade_pct': round(pct, 1)
                    })
        candidatos_leais.sort(key=lambda x: (x['comentarios_no_canal'], x['curtidas_no_canal']), reverse=True)
        top_leais = candidatos_leais[:10]
        
        # Top 10 Influenciadores Comunitários (mais curtidos no canal)
        candidatos_influentes = []
        for auth_key, top_dict in cdata['autores_top_comentario'].items():
            likes = cdata['autores_curtidas'][auth_key]
            if likes > 0:
                candidatos_influentes.append({
                    'author_name': top_dict['author_name'],
                    'total_likes': likes,
                    'top_comentario': top_dict['text'],
                    'top_likes': top_dict['likes']
                })
        candidatos_influentes.sort(key=lambda x: x['total_likes'], reverse=True)
        top_influentes = candidatos_influentes[:10]
        
        # Top Invasores / Críticos Cross-Canal
        candidatos_invasores = []
        for auth_key in cdata['autores']:
            a = autores[auth_key]
            # se o canal predominante do autor NÃO é este canal
            if len(a['canais']) > 1:
                predom_ch = max(a['canais'].items(), key=lambda x: x[1]['comentarios'])[0]
                if predom_ch != canal:
                    candidatos_invasores.append({
                        'author_name': a['author_name'],
                        'canal_origem': predom_ch,
                        'comentarios_aqui': a['canais'][canal]['comentarios'],
                        'comentarios_origem': a['canais'][predom_ch]['comentarios'],
                        'top_comentario': a['canais'][canal]['top_comentario']
                    })
        candidatos_invasores.sort(key=lambda x: x['comentarios_aqui'], reverse=True)
        top_invasores = candidatos_invasores[:10]
        
        cur.execute("""
        INSERT INTO canais_audiencia_resumo (
            canal_nome, total_videos_analisados, total_comentarios, total_curtidas,
            total_autores_unicos, taxa_monocanal_fiel_pct, qtd_contas_watchlist_detectadas,
            top_fas_leais_json, top_invasores_json, top_influenciadores_comunitarios_json
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            canal, len(cdata['videos']), tot_comms, tot_likes, tot_autores, taxa_monocanal,
            len(cdata['watchlist_autores']),
            json.dumps(top_leais, ensure_ascii=False),
            json.dumps(top_invasores, ensure_ascii=False),
            json.dumps(top_influentes, ensure_ascii=False)
        ))
        
        canais_export[canal] = {
            'total_videos': len(cdata['videos']),
            'total_comentarios': tot_comms,
            'total_curtidas': tot_likes,
            'total_autores': tot_autores,
            'taxa_monocanal_pct': taxa_monocanal,
            'contas_watchlist_count': len(cdata['watchlist_autores']),
            'top_fas_leais': top_leais,
            'top_influenciadores': top_influentes,
            'top_invasores': top_invasores
        }

    # 4.1 Interseção de Audiência entre Canais (Overlap)
    top_canais_lista = sorted([c for c in canais_stats.keys() if len(canais_stats[c]['autores']) >= 50], 
                              key=lambda c: len(canais_stats[c]['autores']), reverse=True)[:8]
    
    interseccao_matrix = {}
    for c1 in top_canais_lista:
        set1 = canais_stats[c1]['autores']
        interseccao_matrix[c1] = {}
        for c2 in top_canais_lista:
            if c1 == c2:
                interseccao_matrix[c1][c2] = {
                    'autores_comum': len(set1),
                    'pct_c1': 100.0,
                    'pct_c2': 100.0
                }
                continue
            set2 = canais_stats[c2]['autores']
            comum = set1.intersection(set2)
            qtd_comum = len(comum)
            pct_c1 = round((qtd_comum / len(set1)) * 100, 2) if len(set1) > 0 else 0
            pct_c2 = round((qtd_comum / len(set2)) * 100, 2) if len(set2) > 0 else 0
            
            interseccao_matrix[c1][c2] = {
                'autores_comum': qtd_comum,
                'pct_c1': pct_c1,
                'pct_c2': pct_c2
            }
            
            cur.execute("""
            INSERT OR REPLACE INTO interseccao_audiencia_canais
            (canal_a, canal_b, autores_em_comum, pct_sobre_canal_a, pct_sobre_canal_b)
            VALUES (?, ?, ?, ?, ?)
            """, (c1, c2, qtd_comum, pct_c1, pct_c2))

    conn.commit()
    conn.close()
    
    # 5. Exportar JSON de Inteligência
    banco_export = {
        'metadados': {
            'gerado_em': datetime.now().isoformat(),
            'total_comentarios_processados': total_comentarios_lidos,
            'total_autores_unicos': len(autores),
            'total_canais_mapeados': len(canais_stats),
            'total_perfis_destaque': len(perfis_export)
        },
        'canais': canais_export,
        'interseccao': interseccao_matrix,
        'perfis_destaque': sorted(perfis_export, key=lambda x: (x['total_comentarios'], x['total_curtidas']), reverse=True)[:500]
    }
    
    with open(JSON_PATH, 'w', encoding='utf-8') as f:
        json.dump(banco_export, f, ensure_ascii=False, indent=2)
    print(f"[✅] Banco JSON exportado em {JSON_PATH} ({os.path.getsize(JSON_PATH)/1024:.1f} KB)")
    
    # 6. Gerar Relatório Executivo em Markdown
    gerar_relatorio_markdown(banco_export)
    print("\n[🎯] PROCESSAMENTO CONCLUÍDO COM SUCESSO ABSOLUTO!")

def gerar_relatorio_markdown(dados):
    meta = dados['metadados']
    canais = dados['canais']
    
    linhas = []
    linhas.append("# 🏛️ BANCO DE DADOS DE AUDIÊNCIA E PERFIS DE COMENTARISTAS POR CANAL")
    linhas.append("## Mapeamento de Fãs, Inscritos Leais, Invasores de Bolha e Contas Coordenadas nos Canais da Disputa 2026")
    linhas.append("\n---\n")
    
    linhas.append("### 📋 1. Panorama Geral do Ecossistema de Audiência")
    linhas.append("| Métrica Global | Total Apurado | Diagnóstico Pericial |")
    linhas.append("| :--- | :---: | :--- |")
    linhas.append(f"| **Comentários e Mensagens Processadas** | **{meta['total_comentarios_processados']:,}** | Varredura de 190+ vídeos e superlives |")
    linhas.append(f"| **Autores Únicos Catalogados** | **{meta['total_autores_unicos']:,}** | População de comentaristas no SQLite |")
    linhas.append(f"| **Canais do YouTube Monitorados** | **{meta['total_canais_mapeados']} canais** | Cobertura integral das vertentes políticas |")
    linhas.append(f"| **Perfis com Alta Relevância Salvos** | **{meta['total_perfis_destaque']} perfis** | Fãs devotos, líderes comunitários e watchlist |")
    linhas.append(f"| **Banco SQLite Local** | [`banco_perfis_audiencia.db`](file:///c:/Users/Henrique/Documents/Observatório/dados/banco_perfis_audiencia.db) | Estrutura relacional indexada |")
    linhas.append(f"| **Arquivo de Inteligência JSON** | [`banco_perfis_engajados.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/banco_perfis_engajados.json) | Dados prontos para exploração local e IA |")
    linhas.append("\n---\n")
    
    linhas.append("### 📊 2. Comparativo de Audiência e Fidelidade por Canal")
    linhas.append("| Canal | Vídeos | Comentários | Autores | Taxa Monocanal (Fidelidade) | Infiltração Watchlist | Perfil da Comunidade |")
    linhas.append("| :--- | :---: | :---: | :---: | :---: | :---: | :--- |")
    
    # Ordena canais por total de comentários
    sorted_canais = sorted(canais.items(), key=lambda x: x[1]['total_comentarios'], reverse=True)
    for c_nome, c in sorted_canais[:20]:
        taxa = f"{c['taxa_monocanal_pct']}%"
        w_cnt = f"🚨 {c['contas_watchlist_count']}" if c['contas_watchlist_count'] > 0 else "0"
        
        perfil = "Equilibrada"
        if c['taxa_monocanal_pct'] >= 85:
            perfil = "🛡️ Bolha Estrita / Alta Devoção"
        elif c['taxa_monocanal_pct'] <= 55:
            perfil = "⚔️ Campo Aberto / Alto Atrito"
        elif c['contas_watchlist_count'] >= 5:
            perfil = "🤖 Alvo de Militância Coordenada"
            
        linhas.append(f"| **{c_nome}** | {c['total_videos']} | {c['total_comentarios']:,} | {c['total_autores']:,} | {taxa} | {w_cnt} | {perfil} |")
        
    linhas.append("\n---\n")
    
    # 3. Matriz de Interseção Cross-Canal
    if 'interseccao' in dados and dados['interseccao']:
        linhas.append("### 🔄 3. Matriz de Interseção e Coabitação de Audiência (Overlap Cross-Canal)")
        linhas.append("Esta matriz quantifica o volume de **autores únicos em comum** que comentaram em ambos os canais, revelando a permeabilidade entre bolhas ou seitas digitais:")
        linhas.append("\n")
        
        top_c = list(dados['interseccao'].keys())
        # Header da tabela com nomes curtos
        header_cols = ["Canal A \ Canal B"] + [c[:15] for c in top_c]
        linhas.append("| " + " | ".join(header_cols) + " |")
        linhas.append("| :--- | " + " | ".join([":---:" for _ in top_c]) + " |")
        
        for c1 in top_c:
            row = [f"**{c1[:15]}**"]
            for c2 in top_c:
                cell_data = dados['interseccao'][c1].get(c2, {})
                if c1 == c2:
                    row.append(f"**{cell_data.get('autores_comum', 0):,}** (100%)")
                else:
                    comum = cell_data.get('autores_comum', 0)
                    pct = cell_data.get('pct_c1', 0.0)
                    row.append(f"{comum} ({pct}%)")
            linhas.append("| " + " | ".join(row) + " |")
            
        linhas.append("\n> **Nota de Inteligência:** A porcentagem entre parênteses indica a fração da audiência do Canal A (linha) que também participou dos comentários do Canal B (coluna).\n")
        linhas.append("\n---\n")

    linhas.append("### 🛡️ 4. Raio-X dos Canais Principais e seus Fãs Mais Engajados")
    
    principais = ['Nando Moura', 'MBL - Movimento Brasil Livre', 'CHIEF ™️', 'Desce a Letra Show', 'Flow Podcast', 'Arthur Petry', 'Marcelo Brigadeiro']
    for p in principais:
        if p not in canais:
            continue
        c = canais[p]
        linhas.append(f"#### 📺 Canal: {p}")
        linhas.append(f"* **Total de Comentários:** {c['total_comentarios']:,} | **Autores Únicos:** {c['total_autores']:,} | **Taxa de Monobolha:** {c['taxa_monocanal_pct']}%")
        linhas.append(f"* **Infiltração de Contas Suspeitas/Watchlist:** {c['contas_watchlist_count']} contas detectadas.")
        
        if c['top_fas_leais']:
            linhas.append("\n**Top 5 Fãs Mais Leais / Inscritos Devotos:**")
            linhas.append("| Autor | Comentários no Canal | Curtidas Recebidas | Taxa de Fidelidade |")
            linhas.append("| :--- | :---: | :---: | :---: |")
            for fan in c['top_fas_leais'][:5]:
                linhas.append(f"| **{fan['author_name']}** | {fan['comentarios_no_canal']} msgs | {fan['curtidas_no_canal']} 👍 | {fan['fidelidade_pct']}% |")
                
        if c['top_influenciadores']:
            linhas.append("\n**Top Comentários de Maior Impacto Comunitário:**")
            linhas.append("| Autor | Curtidas | Comentário Mais Repercutido |")
            linhas.append("| :--- | :---: | :--- |")
            for inf in c['top_influenciadores'][:3]:
                texto_limpo = inf['top_comentario'].replace('\n', ' ')[:140]
                linhas.append(f"| **{inf['author_name']}** | {inf['top_likes']} 👍 | *\"{texto_limpo}\"* |")
                
        if c['top_invasores']:
            linhas.append("\n**Top Atores Invasores / Críticos Cross-Canal:**")
            linhas.append("| Autor Invasor | Canal Predominante de Origem | Comentários Aqui | Comentário Deixado |")
            linhas.append("| :--- | :--- | :---: | :--- |")
            for inv in c['top_invasores'][:3]:
                txt = inv['top_comentario'].replace('\n', ' ')[:120]
                linhas.append(f"| **{inv['author_name']}** | {inv['canal_origem']} ({inv['comentarios_origem']} msgs) | {inv['comentarios_aqui']} msgs | *\"{txt}\"* |")
                
        linhas.append("\n")
        
    linhas.append("\n---\n")
    linhas.append("### 🏆 5. Top 15 Super-Comentaristas Mais Influentes de Toda a Rede")
    linhas.append("| Autor | Total Comentários | Total Curtidas | Média 👍/Msg | Canal Principal | Fidelidade | Arqueótipo Comportamental |")
    linhas.append("| :--- | :---: | :---: | :---: | :--- | :---: | :--- |")
    
    top_geral = dados['perfis_destaque'][:15]
    for p in top_geral:
        linhas.append(f"| **{p['author_name']}** | {p['total_comentarios']} | {p['total_curtidas']:,} 👍 | {p['media_curtidas']} | {p['canal_predominante']} | {p['fidelidade_pct']}% | {p['arqueotipo']} |")
        
    linhas.append("\n---\n")
    linhas.append("### 🚨 6. Contas da Watchlist Inorgânica com Maior Penetração Cross-Canal")
    linhas.append("| Perfil Monitorado | IMC Score | Polo Político | Canais Atuados | Canal Mais Frequente | Comentários Totais | Status Pericial |")
    linhas.append("| :--- | :---: | :--- | :---: | :--- | :---: | :--- |")
    
    watchlist_perfis = [p for p in dados['perfis_destaque'] if p['na_watchlist']]
    seen_w = set()
    dedup_w = []
    for w in watchlist_perfis:
        auth_norm = w['author_name'].lower().strip()
        if auth_norm not in seen_w:
            seen_w.add(auth_norm)
            dedup_w.append(w)
            
    dedup_w.sort(key=lambda x: (x['imc'], x['total_comentarios']), reverse=True)
    
    for wp in dedup_w[:20]:
        linhas.append(f"| **{wp['author_name']}** | {wp['imc']} | {wp['polo']} | {wp['total_canais']} canais | {wp['canal_predominante']} | {wp['total_comentarios']} msgs | 🚨 Ator Monitorado |")
        
    with open(REPORT_PATH, 'w', encoding='utf-8') as f:
        f.write('\n'.join(linhas))
        
    print(f"[✅] Relatório canônico gerado com sucesso em {REPORT_PATH} ({os.path.getsize(REPORT_PATH)/1024:.1f} KB)")

def atualizar_video_incremental(video_id, comments_path=None, meta_path=None):
    """
    Ingestão incremental de um novo vídeo no banco SQLite em sub-segundo,
    sem necessidade de reprocessar todos os 200+ arquivos da base.
    Atualiza perfis_autores, perfil_canal_detalhe e canais_audiencia_resumo.
    """
    start_time = datetime.now()
    if not comments_path:
        comments_path = os.path.join(COMMENTS_DIR, f"comments_{video_id}.json")
        if not os.path.exists(comments_path):
            comments_path = os.path.join(DADOS_DIR, f"comments_{video_id}.json")
            
    if not os.path.exists(comments_path):
        print(f"[!] Arquivo de comentários não encontrado para {video_id}: {comments_path}")
        return False
        
    # Carregar metadados do vídeo para identificar o canal
    canal_nome = "Outros"
    if not meta_path:
        meta_candidatos = [
            os.path.join(META_DIR, f"meta_{video_id}.json"),
            os.path.join(META_DIR, f"{video_id}.json"),
            os.path.join(DADOS_DIR, f"meta_{video_id}.json")
        ]
        for mc in meta_candidatos:
            if os.path.exists(mc):
                meta_path = mc
                break
                
    if meta_path and os.path.exists(meta_path):
        try:
            with open(meta_path, 'r', encoding='utf-8') as f:
                d = json.load(f)
                ch = d.get('uploader') or d.get('channel') or 'Outros'
                canal_nome = normalizar_canal(ch)
        except Exception:
            pass
            
    # Carregar comentários
    try:
        with open(comments_path, 'r', encoding='utf-8') as f:
            raw = json.load(f)
            comments_data = raw if isinstance(raw, list) else raw.get('comments', raw.get('comentarios', []))
    except Exception as e:
        print(f"[!] Erro ao abrir {comments_path}: {e}")
        return False
        
    watchlist = carregar_watchlist()
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    
    # Processar comentários do vídeo
    autores_afetados = set()
    comms_count = 0
    likes_count = 0
    
    for c in comments_data:
        author = c.get('author') or c.get('author_name') or ''
        author_id = c.get('author_id') or ''
        if not author and not author_id:
            continue
        if not author:
            author = author_id
        text = c.get('text') or ''
        likes = c.get('like_count') or c.get('likes') or 0
        try:
            likes = int(likes)
        except Exception:
            likes = 0
            
        key = author.strip() if author.startswith('@') else (author_id.strip() if author_id else author.strip())
        autores_afetados.add(key)
        comms_count += 1
        likes_count += likes
        
        # Upsert em perfil_canal_detalhe
        cur.execute("""
            INSERT INTO perfil_canal_detalhe (
                author_id, author_name, canal_nome, qtd_comentarios, qtd_curtidas,
                comentario_mais_curtido, max_curtidas, porcentagem_do_autor
            ) VALUES (?, ?, ?, 1, ?, ?, ?, 100.0)
            ON CONFLICT(author_id, canal_nome) DO UPDATE SET
                qtd_comentarios = qtd_comentarios + 1,
                qtd_curtidas = qtd_curtidas + excluded.qtd_curtidas,
                comentario_mais_curtido = CASE 
                    WHEN excluded.max_curtidas >= perfil_canal_detalhe.max_curtidas THEN excluded.comentario_mais_curtido
                    ELSE perfil_canal_detalhe.comentario_mais_curtido
                END,
                max_curtidas = MAX(perfil_canal_detalhe.max_curtidas, excluded.max_curtidas),
                author_name = excluded.author_name
        """, (key, author, canal_nome, likes, text[:280], likes))

    # Recalcular métricas consolidadas apenas dos autores afetados
    for key in autores_afetados:
        cur.execute("""
            SELECT canal_nome, qtd_comentarios, qtd_curtidas, max_curtidas, comentario_mais_curtido, author_name
            FROM perfil_canal_detalhe WHERE author_id = ?
        """, (key,))
        rows = cur.fetchall()
        if not rows:
            continue
            
        tot_comms = sum(r[1] for r in rows)
        tot_likes = sum(r[2] for r in rows)
        media_likes = round(tot_likes / tot_comms, 2) if tot_comms > 0 else 0.0
        tot_canais = len(rows)
        author_name = rows[0][5] or key
        
        # Canal predominante
        row_predom = max(rows, key=lambda x: x[1])
        canal_predom = row_predom[0]
        comms_predom = row_predom[1]
        taxa_fidelidade = round((comms_predom / tot_comms) * 100, 1) if tot_comms > 0 else 0.0
        
        # Top comentário global
        row_top_like = max(rows, key=lambda x: x[3])
        top_txt = row_top_like[4]
        top_like_cnt = row_top_like[3]
        top_canal = row_top_like[0]
        
        # Atualizar porcentagem do autor em cada canal
        for r in rows:
            pct = round((r[1] / tot_comms) * 100, 1)
            cur.execute("""
                UPDATE perfil_canal_detalhe SET porcentagem_do_autor = ?
                WHERE author_id = ? AND canal_nome = ?
            """, (pct, key, r[0]))
            
        # Watchlist check
        auth_lower = author_name.strip().lower()
        key_lower = key.strip().lower()
        w_item = watchlist.get(auth_lower) or watchlist.get(key_lower)
        na_watchlist = 1 if w_item else 0
        imc_score = float(w_item['imc']) if w_item else 0.0
        polo_politico = w_item['polo'] if w_item else 'Comunidade Geral'
        status_certeza = w_item['status_certeza'] if w_item else 'N/A'
        
        # Regras de Arqueótipo Comportamental
        if na_watchlist and imc_score >= 50:
            arqueotipo = '🤖 Militante Coordenado / Watchlist'
        elif tot_canais >= 3 and taxa_fidelidade < 65:
            arqueotipo = '🌐 Espectador Transversal / Debate Público'
        elif taxa_fidelidade >= 85 and tot_comms >= 2:
            arqueotipo = '🛡️ Fã Devoto / Monobolha'
        elif tot_comms >= 8 or tot_likes >= 40:
            arqueotipo = '📢 Super-Comentarista Comunitário'
        elif taxa_fidelidade < 65 and tot_comms >= 3:
            arqueotipo = '⚔️ Invasor de Bolha / Crítico Cross-Canal'
        else:
            arqueotipo = '💬 Espectador Esporádico / Casual'
            
        cur.execute("""
            INSERT INTO perfis_autores (
                author_id, author_name, total_comentarios, total_curtidas, media_curtidas, max_curtidas,
                total_videos_interagidos, total_canais_frequentados, canal_predominante,
                comentarios_canal_predominante, taxa_fidelidade_pct, arqueotipo_comportamental,
                na_watchlist, imc_score, polo_politico, status_certeza,
                top_comentario_texto, top_comentario_likes, top_comentario_canal,
                atualizado_em
            ) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(author_id) DO UPDATE SET
                author_name = excluded.author_name,
                total_comentarios = excluded.total_comentarios,
                total_curtidas = excluded.total_curtidas,
                media_curtidas = excluded.media_curtidas,
                max_curtidas = MAX(perfis_autores.max_curtidas, excluded.max_curtidas),
                total_canais_frequentados = excluded.total_canais_frequentados,
                canal_predominante = excluded.canal_predominante,
                comentarios_canal_predominante = excluded.comentarios_canal_predominante,
                taxa_fidelidade_pct = excluded.taxa_fidelidade_pct,
                arqueotipo_comportamental = excluded.arqueotipo_comportamental,
                na_watchlist = excluded.na_watchlist,
                imc_score = excluded.imc_score,
                polo_politico = excluded.polo_politico,
                status_certeza = excluded.status_certeza,
                top_comentario_texto = CASE WHEN excluded.top_comentario_likes >= perfis_autores.top_comentario_likes THEN excluded.top_comentario_texto ELSE perfis_autores.top_comentario_texto END,
                top_comentario_likes = MAX(perfis_autores.top_comentario_likes, excluded.top_comentario_likes),
                top_comentario_canal = CASE WHEN excluded.top_comentario_likes >= perfis_autores.top_comentario_likes THEN excluded.top_comentario_canal ELSE perfis_autores.top_comentario_canal END,
                atualizado_em = CURRENT_TIMESTAMP
        """, (
            key, author_name, tot_comms, tot_likes, media_likes, row_top_like[3],
            tot_canais, canal_predom, comms_predom, taxa_fidelidade, arqueotipo,
            na_watchlist, imc_score, polo_politico, status_certeza,
            top_txt, top_like_cnt, top_canal
        ))

    # Atualizar resumo do canal no SQLite
    cur.execute("""
        SELECT COUNT(DISTINCT author_id), SUM(qtd_comentarios), SUM(qtd_curtidas)
        FROM perfil_canal_detalhe WHERE canal_nome = ?
    """, (canal_nome,))
    ch_stats = cur.fetchone()
    tot_autores_ch = ch_stats[0] or 0
    tot_comms_ch = ch_stats[1] or 0
    tot_likes_ch = ch_stats[2] or 0
    
    # Taxa monocanal
    cur.execute("""
        SELECT COUNT(*) FROM perfis_autores
        WHERE canal_predominante = ? AND total_canais_frequentados = 1
    """, (canal_nome,))
    monocanal_ch = cur.fetchone()[0] or 0
    taxa_mono_pct = round((monocanal_ch / tot_autores_ch) * 100, 1) if tot_autores_ch > 0 else 0.0
    
    # Watchlist count
    cur.execute("""
        SELECT COUNT(*) FROM perfil_canal_detalhe d
        JOIN perfis_autores p ON d.author_id = p.author_id
        WHERE d.canal_nome = ? AND p.na_watchlist = 1
    """, (canal_nome,))
    wl_ch = cur.fetchone()[0] or 0

    cur.execute("""
        INSERT INTO canais_audiencia_resumo (
            canal_nome, total_videos_analisados, total_comentarios, total_curtidas,
            total_autores_unicos, taxa_monocanal_fiel_pct, qtd_contas_watchlist_detectadas,
            top_fas_leais_json, top_invasores_json, top_influenciadores_comunitarios_json
        ) VALUES (?, 1, ?, ?, ?, ?, ?, '[]', '[]', '[]')
        ON CONFLICT(canal_nome) DO UPDATE SET
            total_videos_analisados = total_videos_analisados + 1,
            total_comentarios = excluded.total_comentarios,
            total_curtidas = excluded.total_curtidas,
            total_autores_unicos = excluded.total_autores_unicos,
            taxa_monocanal_fiel_pct = excluded.taxa_monocanal_fiel_pct,
            qtd_contas_watchlist_detectadas = excluded.qtd_contas_watchlist_detectadas
    """, (canal_nome, tot_comms_ch, tot_likes_ch, tot_autores_ch, taxa_mono_pct, wl_ch))

    conn.commit()
    conn.close()
    
    duracao_ms = (datetime.now() - start_time).total_seconds() * 1000
    print(f"[⚡ Ingestão Incremental] Vídeo {video_id} ({canal_nome}): {comms_count} comentários, {len(autores_afetados)} autores processados em {duracao_ms:.1f}ms!")
    return True

if __name__ == "__main__":
    processar_dados_audiencia()
