#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script utilitário para checar se um autor ou lista de comentários pertence à base de contas inorgânicas/bots.
Uso:
    python scripts/verificar_autor_suspeito.py @handle
    python scripts/verificar_autor_suspeito.py --arquivo dados/comments/comments_X.json
"""
import sys
import os
import json
import argparse

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "dados", "base_contas_inorganicas_bots.json")

def load_db():
    if not os.path.exists(DB_PATH):
        print(f"[!] Erro: Base de dados não encontrada em {DB_PATH}")
        sys.exit(1)
    with open(DB_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def check_single_author(target):
    db = load_db()
    target_clean = target.lower().strip()
    handle_idx = db["indices"]["por_handle"]
    id_idx = db["indices"]["por_author_id"]
    
    score = handle_idx.get(target_clean) or id_idx.get(target)
    
    if score is not None:
        # Encontrar perfil completo
        profile = next((p for p in db["perfis"] if p["author"].lower() == target_clean or p["author_id"] == target), None)
        conf = profile.get('confianca_certeza', profile.get('score', 0))
        nivel = profile.get('nivel_certeza', 'Sob Avaliação')
        cat = profile.get('categoria_adequada', profile.get('categoria', 'Suspeito'))
        ev_pos = profile.get('evidencias_inorganicas', [])
        ev_neg = profile.get('evidencias_humanidade', [])

        print("="*75)
        print(f"🔬 LAUDO DE ADEQUAÇÃO FORENSE: {nivel.upper()}")
        print("="*75)
        print(f"Autor: {profile.get('author')} (ID: {profile.get('author_id')})")
        print(f"Grau de Confiança Analítica: {conf}%")
        print(f"Classificação Calibrada: {cat}")
        print(f"Data de Registro no YouTube: {profile.get('joined_date')}")
        print(f"Total de Msgs Auditadas: {profile.get('comment_count')}")
        print(f"Canais Onde Atuou: {', '.join(profile.get('channels', []))}")
        if ev_pos:
            print(f"Evidências de Não-Organicidade (+): {'; '.join(ev_pos)}")
        if ev_neg:
            print(f"Fatores Atenuantes de Humanidade (-): {'; '.join(ev_neg)}")
        comms = profile.get("comentarios_auditados", [])
        if comms:
            print("\nCOMENTÁRIOS DOCUMENTADOS:")
            for idx, c in enumerate(comms, 1):
                print(f"  [{idx}] [{c.get('canal')}] ({c.get('curtidas')} likes) - Motivo: {c.get('motivo_suspeicao')}")
                print(f"      \"{c.get('texto')}\"")
        else:
            print(f'Amostra de Comentário: "{profile.get("sample_comment")}"')
        print("="*75)
    else:
        print(f"[✓] O perfil '{target}' NÃO consta na base de contas suspeitas catalogadas.")

def check_file(filepath):
    db = load_db()
    handle_idx = db["indices"]["por_handle"]
    id_idx = db["indices"]["por_author_id"]
    
    if not os.path.exists(filepath):
        print(f"[!] Arquivo não encontrado: {filepath}")
        return
        
    with open(filepath, "r", encoding="utf-8") as f:
        comments = json.load(f)
        
    suspects_found = []
    for c in comments:
        auth = c.get('author', '')
        auth_id = c.get('author_id', '')
        score = handle_idx.get(auth.lower()) or id_idx.get(auth_id)
        if score is not None:
            suspects_found.append({
                "author": auth,
                "score": score,
                "text": c.get('text', '')[:70]
            })
            
    print("="*75)
    print(f"AUDITORIA DE ARQUIVO: {filepath}")
    print(f"Total de Comentários: {len(comments):,} | Suspeitos Reincidentes: {len(suspects_found)}")
    print("="*75)
    if suspects_found:
        print(f"{'AUTOR':<25} | {'SCORE':<8} | {'MENSAGEM'}")
        print("-"*75)
        for s in suspects_found[:20]:
            print(f"{s['author']:<25} | {s['score']:<8} | '{s['text']}...'")
    else:
        print("[✓] Nenhum autor reincidente da base foi detectado neste arquivo.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python scripts/verificar_autor_suspeito.py @handle ou --arquivo <caminho.json>")
        sys.exit(0)
        
    if sys.argv[1] == "--arquivo" and len(sys.argv) > 2:
        check_file(sys.argv[2])
    else:
        check_single_author(sys.argv[1])
