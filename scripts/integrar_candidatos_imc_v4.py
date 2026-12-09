#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  🔬 INTEGRADOR DE CANDIDATOS IMC V4 -> base_contas_inorganicas_bots.json      ║
║  Observatório 2026 — Integração de Perfis com D1-D8 (Bivalência e Evasão)    ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""
import json
import os
import sys
import shutil
import argparse
from datetime import datetime

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
DB_PATH = os.path.join(DADOS_DIR, "base_contas_inorganicas_bots.json")
CANDIDATOS_PATH = os.path.join(DADOS_DIR, "candidatos_novos_suspeitos_v4.json")


def imc_to_categoria(imc: float, polo: str, cat_especial: str = None) -> str:
    if cat_especial:
        return cat_especial
    polo_l = polo.lower()
    is_pro = "pró-mbl" in polo_l or "missao" in polo_l or "missão" in polo_l
    is_anti = "anti-mbl" in polo_l or "nando" in polo_l

    if imc >= 90:
        return "🚨 Militante Cyborg de Alto Impacto" if is_anti or is_pro else "🔴 Nó Central de Coordenação CIB"
    elif imc >= 70:
        if is_pro: return "🚨 Militante Pró-MBL de Alto Impacto"
        elif is_anti: return "🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto"
        else: return "🚨 Operador de Alto Impacto"
    elif imc >= 50:
        if is_pro: return "⚠️ Operador Pró-MBL / Gabinete Missão"
        elif is_anti: return "⚠️ Operador Anti-MBL / Pró-Nando"
        else: return "⚠️ Operador Coordenado"
    else:
        return "⚠️ Militante Coordenado / Rede de Disparo"


def imc_to_nivel_certeza(imc: float) -> str:
    if imc >= 80: return "ALTA CERTEZA (Inorgânico / Cyborg Comprovado)"
    elif imc >= 55: return "ALTA CERTEZA (Militância Coordenada Confirmada)"
    elif imc >= 40: return "MÉDIA CERTEZA (Militância Coordenada Provável)"
    else: return "BAIXA CERTEZA (Suspeita Inicial)"


def imc_to_confianca(imc: float) -> float:
    return min(100.0, round(35.0 + (imc - 25.0) * (65.0 / 75.0), 1))


def integrar(min_imc=50.0, dry_run=False):
    hoje = datetime.now().strftime("%Y-%m-%d")
    print(f"[*] Carregando base principal: {DB_PATH}")
    with open(DB_PATH, "r", encoding="utf-8") as f:
        db = json.load(f)

    perfis = db.get("perfis", [])
    perfis_map = {p.get("author", "").lower(): p for p in perfis}
    print(f"[*] Perfis atuais no banco: {len(perfis)}")

    print(f"[*] Carregando candidatos V4: {CANDIDATOS_PATH}")
    with open(CANDIDATOS_PATH, "r", encoding="utf-8") as f:
        candidatos = json.load(f)

    novos = 0
    atualizados = 0

    for c in candidatos:
        imc = c["imc"]
        if imc < min_imc:
            continue

        author = c["author"]
        auth_key = author.lower()
        polo = c.get("polo", "Neutro / Misto")
        cat = imc_to_categoria(imc, polo, c.get("categoria_especial"))
        conf = imc_to_confianca(imc)
        certeza = imc_to_nivel_certeza(imc)

        evidencias = []
        bd = c.get("imc_breakdown", {})
        if bd.get("D8_bivalencia_chat_video", 0) > 0:
            evidencias.append("Comportamento Bivalente detectado (Flooding no Live Chat + Textos Articulados em Vídeos)")
        if bd.get("D7_evasao_lexical", 0) > 0:
            evidencias.append(f"Tática de Evasão Lexical ativa ({c.get('evasao_hits', 0)} palavras com leet-speak para burlar moderação)")
        if bd.get("D2_cross_deploy", 0) >= 18:
            evidencias.append(f"Atuação cross-video em {c.get('canais', 0)} canais distintos")
        if bd.get("D3_scripts", 0) >= 20:
            evidencias.append("Uso de scripts compartilhados de disparo em massa / flooding")
        if bd.get("D1_narrativa", 0) >= 20:
            evidencias.append(f"Forte alinhamento narrativo com o polo {polo}")
        if bd.get("D5_handle", 0) > 0:
            evidencias.append("Handle com sufixo alfanumérico suspeito (padrão de conta gerada automaticamente)")
        if not evidencias:
            evidencias.append(f"Padrão inorgânico detectado via IMC V4 ({imc} pts)")

        if auth_key in perfis_map:
            # Atualizar perfil existente para V4
            p = perfis_map[auth_key]
            p["imc"] = imc
            p["score"] = imc
            p["imc_breakdown"] = bd
            p["polo"] = polo
            p["categoria"] = cat
            p["categoria_adequada"] = cat
            p["confianca_certeza"] = conf
            p["nivel_certeza"] = certeza
            p["evidencias_inorganicas"] = evidencias
            p["comment_count"] = max(p.get("comment_count", 0), c.get("mensagens", 0))
            if c.get("author_id") and not p.get("author_id"):
                p["author_id"] = c.get("author_id")
            atualizados += 1
        else:
            # Inserir novo perfil
            novo_p = {
                "author": author,
                "author_id": c.get("author_id", ""),
                "score": imc,
                "imc": imc,
                "imc_breakdown": bd,
                "polo": polo,
                "comment_count": c.get("mensagens", 0),
                "videos_count": c.get("canais", 0),
                "channels": [],
                "avg_entropy": 4.0,
                "repetition_ratio": 0.0,
                "shared_scripts": c.get("scripts", 0),
                "suspicious_handle": bd.get("D5_handle", 0) > 0,
                "sample_comment": c.get("amostra", ""),
                "categoria": cat,
                "data_registro_banco": hoje,
                "evento_origem": "Ciclo Nando Moura vs MBL (set/2026) — Auditoria IMC V4",
                "comentarios_auditados": [{
                    "canal": "Multiplos",
                    "texto": c.get("amostra", ""),
                    "curtidas": 0,
                    "motivo_suspeicao": f"IMC V4 ({imc} pts) | {cat}"
                }],
                "confianca_certeza": conf,
                "nivel_certeza": certeza,
                "categoria_adequada": cat,
                "evidencias_inorganicas": evidencias,
                "evidencias_humanidade": [],
                "joined_date": "",
                "subscribers": ""
            }
            perfis.append(novo_p)
            perfis_map[auth_key] = novo_p
            novos += 1

    print(f"\n[+] Perfis atualizados para V4: {atualizados}")
    print(f"[+] Novos perfis integrados: {novos}")
    print(f"[+] Novo total de perfis no banco: {len(perfis)}")

    if not dry_run:
        # Fazer backup preventivo
        backup_path = os.path.join(DADOS_DIR, f"base_contas_inorganicas_bots_backup_v4_{hoje}.json")
        shutil.copy2(DB_PATH, backup_path)
        print(f"[✔] Backup criado: {backup_path}")

        # Salvar banco atualizado
        db["perfis"] = perfis
        db["metadata"]["total_contas"] = len(perfis)
        db["metadata"]["ultima_atualizacao"] = hoje
        db["metadata"]["versao_algoritmo"] = "IMC V4 (Bivalência + Evasão + LiveChat)"
        with open(DB_PATH, "w", encoding="utf-8") as f:
            json.dump(db, f, ensure_ascii=False, indent=2)
        print(f"[✔] Banco atualizado com sucesso em: {DB_PATH}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Integrador de Candidatos IMC V4")
    parser.add_argument("--min-imc", type=float, default=50.0, help="Score mínimo de IMC para integrar (default: 50.0)")
    parser.add_argument("--dry-run", action="store_true", help="Apenas simular sem alterar o banco")
    args = parser.parse_args()
    integrar(args.min_imc, args.dry_run)
