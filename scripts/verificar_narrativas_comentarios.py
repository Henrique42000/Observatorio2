#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🏛️ SISTEMA DE VERIFICAÇÃO AUTOMÁTICA DE NARRATIVAS E AUTOS PROCESSUAIS
Observatório do Cenário Político Brasileiro 2026

Cruza bases de comentários, chats ao vivo ou transcrições com o
Repositório Central de Fatos Verificados (dados/banco_fatos_e_autos.json).

Identifica tentativas de astroturfing, mentiras deliberadas, difamação coordenada
e gera tabelas Markdown nativas formatadas para incorporação imediata no Volume 2.
"""

import os
import sys
import json
import re
import argparse
import unicodedata
from datetime import datetime

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
COMMENTS_DIR = os.path.join(DADOS_DIR, "comments")
BANCO_FATOS_PATH = os.path.join(DADOS_DIR, "banco_fatos_e_autos.json")
WATCHLIST_PATH = os.path.join(DADOS_DIR, "base_contas_inorganicas_bots.json")

def normalizar_texto(t):
    if not t:
        return ""
    t = unicodedata.normalize('NFKD', t).encode('ASCII', 'ignore').decode('ASCII')
    return t.lower()

def carregar_banco_fatos():
    if not os.path.exists(BANCO_FATOS_PATH):
        print(f"[!] Banco de fatos não encontrado em {BANCO_FATOS_PATH}")
        return []
    with open(BANCO_FATOS_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)
        return data.get('narrativas', [])

def carregar_watchlist():
    wl = {}
    if os.path.exists(WATCHLIST_PATH):
        try:
            with open(WATCHLIST_PATH, 'r', encoding='utf-8') as f:
                d = json.load(f)
                perfis = d.get('perfis', []) if isinstance(d, dict) else d
                for p in perfis:
                    a = p.get('author') or p.get('author_id') or ''
                    if a:
                        wl[a.strip().lower()] = p
        except Exception:
            pass
    return wl

def checar_comentarios(comentarios, narrativas, watchlist):
    ocorrencias = []
    
    # Preparar gatilhos normalizados
    narrativas_prep = []
    for n in narrativas:
        gatilhos_norm = [normalizar_texto(g) for g in n['gatilhos_lexicos']]
        narrativas_prep.append({
            'meta': n,
            'gatilhos': gatilhos_norm
        })
        
    for c in comentarios:
        texto = c.get('text') or c.get('message') or ''
        if not texto or len(texto.strip()) < 8:
            continue
            
        texto_norm = normalizar_texto(texto)
        autor = c.get('author') or c.get('author_name') or c.get('author_id') or 'Anônimo'
        autor_id = c.get('author_id') or ''
        likes = c.get('likes') or c.get('like_count') or 0
        
        # Verificar se autor está na watchlist
        auth_clean = autor.strip().lower()
        w_entry = watchlist.get(auth_clean) or watchlist.get(autor_id.strip().lower())
        
        for n_item in narrativas_prep:
            n = n_item['meta']
            gatilhos = n_item['gatilhos']
            
            # Conta quantos gatilhos bateram
            matches = [g for g in gatilhos if g in texto_norm]
            if len(matches) >= 1:
                # Requisito de especificidade: se for termo muito curto (ex: "leon", "1 hora"), exigir 2 termos ou termo longo
                termo_forte = any(len(m) >= 7 for m in matches)
                if termo_forte or len(matches) >= 2:
                    ocorrencias.append({
                        'narrativa_id': n['id'],
                        'tema': n['tema'],
                        'autor': autor,
                        'na_watchlist': bool(w_entry),
                        'imc': w_entry.get('imc', 0) if w_entry else 0,
                        'polo': w_entry.get('polo', 'Comunidade Geral') if w_entry else 'Comunidade Geral',
                        'texto': texto.replace('\n', ' ')[:160],
                        'likes': likes,
                        'veredito': n['veredito_pericial'],
                        'autos': n['autos_processuais'],
                        'sintese_contraditorio': n['sintese_contraditorio'],
                        'provas': n['provas_materiais']
                    })
                    break  # Evita duplicar mesma mensagem em várias regras a menos que necessário
                    
    return ocorrencias

def gerar_tabela_markdown(ocorrencias):
    if not ocorrencias:
        return "\n*Nenhuma ocorrência de narrativa desinformativa catalogada identificada nesta base.*\n"
        
    linhas = []
    linhas.append("### ⚖️ Auditoria de Narrativas & Verificação Factual nos Autos")
    linhas.append("| Narrativa / Tema | Autor (Status) | Alegação Disseminada | Veredito Factual | Autos & Provas Materiais |")
    linhas.append("| :--- | :--- | :--- | :---: | :--- |")
    
    for oc in ocorrencias[:30]:
        status_tag = f"🚨 `@watchlist` (IMC {oc['imc']})" if oc['na_watchlist'] else "👤 `Orgânico`"
        veredito_tag = f"🔴 **{oc['veredito']}**" if "MENTIRA" in oc['veredito'] else f"🟡 **{oc['veredito']}**"
        prova_resumo = oc['provas'][0] if oc['provas'] else oc['autos']
        
        linhas.append(
            f"| **{oc['tema']}**<br>`{oc['narrativa_id']}` "
            f"| **{oc['autor']}**<br>{status_tag} "
            f"| *\"{oc['texto']}\"* ({oc['likes']} 👍) "
            f"| {veredito_tag} "
            f"| **{oc['autos']}**<br>• {prova_resumo} |"
        )
        
    return "\n".join(linhas)

def analisar_video(video_id):
    print(f"\n[*] Analisando narrativas para o vídeo: {video_id}")
    narrativas = carregar_banco_fatos()
    watchlist = carregar_watchlist()
    
    candidatos = [
        os.path.join(COMMENTS_DIR, f"comments_{video_id}.json"),
        os.path.join(COMMENTS_DIR, f"comentarios_{video_id}.json"),
        os.path.join(DADOS_DIR, f"comments_{video_id}.json"),
        os.path.join(DADOS_DIR, f"live_chat_{video_id}_stream.jsonl")
    ]
    
    cfile = None
    for c in candidatos:
        if os.path.exists(c):
            cfile = c
            break
            
    if not cfile:
        print(f"[!] Base de comentários não localizada para {video_id}")
        return []
        
    comentarios = []
    if cfile.endswith('.jsonl'):
        with open(cfile, 'r', encoding='utf-8') as f:
            for l in f:
                if l.strip():
                    try:
                        comentarios.append(json.loads(l))
                    except Exception:
                        pass
    else:
        with open(cfile, 'r', encoding='utf-8') as f:
            d = json.load(f)
            comentarios = d if isinstance(d, list) else d.get('comments', d.get('comentarios', []))
            
    print(f"[+] Total de comentários carregados: {len(comentarios)}")
    ocorrencias = checar_comentarios(comentarios, narrativas, watchlist)
    print(f"[✅] Ocorrências de narrativas mapeadas: {len(ocorrencias)}")
    
    tabela = gerar_tabela_markdown(ocorrencias)
    print("\n" + tabela + "\n")
    return ocorrencias

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verificador de Narrativas e Fatos Verificados")
    parser.add_argument("video_id", help="ID do vídeo ou arquivo de comentários para analisar")
    args = parser.parse_args()
    
    analisar_video(args.video_id)
