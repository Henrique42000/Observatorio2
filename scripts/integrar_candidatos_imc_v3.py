#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Integrador de Candidatos IMC V3 -> base_contas_inorganicas_bots.json
Observatório 2026

USO:
    python scripts/integrar_candidatos_imc_v3.py --min-imc 50
    python scripts/integrar_candidatos_imc_v3.py --min-imc 30 --dry-run
    python scripts/integrar_candidatos_imc_v3.py --min-imc 60 --polo pro-mbl
"""

import json
import os
import re
import sys
import hashlib
import argparse
from datetime import datetime

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
DB_PATH = os.path.join(DADOS_DIR, "base_contas_inorganicas_bots.json")
CANDIDATOS_PATH = os.path.join(DADOS_DIR, "candidatos_novos_suspeitos.json")


# ── Mapeamento IMC V3 → campos padronizados do banco ──────────────────────────

def imc_to_categoria(imc: float, polo: str) -> str:
    """Converte IMC V3 + polo para categoria legível."""
    polo_l = polo.lower()
    is_pro_mbl = ("mbl" in polo_l and "anti" not in polo_l) or "missao" in polo_l or "missão" in polo_l or "pro-mbl" in polo_l
    is_anti_mbl = "anti" in polo_l or ("nando" in polo_l and "anti" in polo_l) or polo_l.startswith("anti")

    if imc >= 90:
        return "🔴 Nó Central de Coordenação CIB"
    elif imc >= 70:
        if is_pro_mbl:
            return "🚨 Militante Pró-MBL de Alto Impacto"
        elif is_anti_mbl or "nando" in polo_l:
            return "🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto"
        else:
            return "🚨 Operador de Alto Impacto (Polo Indefinido)"
    elif imc >= 55:
        if is_pro_mbl:
            return "⚠️ Operador Pró-MBL / Gabinete Missão"
        elif is_anti_mbl or "nando" in polo_l:
            return "⚠️ Operador Anti-MBL / Pró-Nando"
        else:
            return "⚠️ Amplificador Neutro / Bot de Engajamento"
    elif imc >= 35:
        return "⚠️ Militante Coordenado / Rede de Disparo"
    else:
        return "🟡 Perfil com Padrão Inorgânico Suspeito"


def imc_to_nivel_certeza(imc: float) -> str:
    if imc >= 80:
        return "ALTA CERTEZA (Inorgânico Comprovado)"
    elif imc >= 55:
        return "ALTA CERTEZA (Militância Coordenada Confirmada)"
    elif imc >= 40:
        return "MÉDIA CERTEZA (Militância Coordenada Provável)"
    else:
        return "BAIXA CERTEZA (Suspeita Inicial)"


def imc_to_confianca(imc: float) -> float:
    """Converte IMC V3 para percentual de confiança (0-100)."""
    # IMC 110 = 100% | IMC 25 = 35%
    return min(100.0, round(35.0 + (imc - 25.0) * (65.0 / 85.0), 1))


def normalizar_polo(polo: str) -> str:
    """Normaliza o nome do polo para forma canônica."""
    p = polo.lower()
    if "pro-mbl" in p or "pró-mbl" in p or "gabinete" in p or "missao" in p or "missão" in p:
        return "Pró-MBL / Gabinete Missão"
    elif "anti-mbl" in p or "nando" in p:
        return "Anti-MBL / Pró-Nando"
    else:
        return "Neutro / Misto"


def candidato_to_perfil(c: dict, hoje: str) -> dict:
    """Converte um candidato do JSON de auditoria para o formato do banco."""
    det = c.get("detalhes", {})
    polo_raw = c.get("polo", "Neutro / Misto")
    polo_norm = normalizar_polo(polo_raw)
    imc = c["imc_v3"]
    author = c["author"]
    aid = c.get("author_id", "")

    categoria = imc_to_categoria(imc, polo_raw)
    nivel_certeza = imc_to_nivel_certeza(imc)
    confianca = imc_to_confianca(imc)

    # Monta comentários auditados (amostra)
    comentarios_auditados = []
    for s in c.get("sample", []):
        motivo = []
        if det.get("n_canais", 1) >= 2:
            motivo.append(f"Atuação Cross-Video ({det['n_canais']} canais)")
        if det.get("tp_mbl", 0) > 0:
            motivo.append("Talking Point Pró-MBL")
        if det.get("tp_anti", 0) > 0:
            motivo.append("Talking Point Anti-MBL")
        if det.get("tp_bot", 0) > 0:
            motivo.append("Gatilho de Bot detectado")
        comentarios_auditados.append({
            "canal": s.get("vid", "N/A"),
            "texto": s.get("text", "")[:200],
            "curtidas": s.get("likes", 0),
            "motivo_suspeicao": " | ".join(motivo) if motivo else "Padrão coordenado detectado"
        })

    # Monta evidências inorgânicas com base nas dimensões ativas
    evidencias = []
    if det.get("D2_cross_deploy", 0) >= 18:
        evidencias.append(f"Atuação cross-video em {det['n_canais']} canais distintos")
    if det.get("D1_narrativa", 0) >= 20:
        if "mbl" in polo_raw.lower():
            evidencias.append(f"Uso de {det.get('tp_mbl', 0)} talking points do Gabinete MBL/Missão")
        else:
            evidencias.append(f"Uso de {det.get('tp_anti', 0)} talking points Anti-MBL coordenados")
    if det.get("D3_scripts", 0) > 0:
        evidencias.append("Frases compartilhadas com outros operadores (script de gabinete)")
    if det.get("D5_handle", 0) > 0:
        evidencias.append("Handle com sufixo alfanumérico (padrão de conta gerada automaticamente)")
    if det.get("D6_entropia_baixa", 0) >= 6:
        evidencias.append(f"Entropia média de mensagens abaixo do limiar orgânico (H_char = {det.get('entropia_media', '?'):.3f} < 2.8)")
    if det.get("tp_bot", 0) >= 2:
        evidencias.append(f"Múltiplos gatilhos de bot detectados ({det['tp_bot']} ocorrências)")
    if det.get("D4_intensidade", 0) >= 12:
        evidencias.append(f"Alta intensidade de engajamento ({det['n_comms']} mensagens rastreadas)")
    if not evidencias:
        evidencias.append("Padrão estatístico de comportamento inorgânico (IMC V3)")

    # Dimensões IMC V3 em formato de breakdown
    imc_breakdown = {
        "versao": "V3",
        "total": imc,
        "D1_narrativa": det.get("D1_narrativa", 0),
        "D2_cross_deploy": det.get("D2_cross_deploy", 0),
        "D3_scripts": det.get("D3_scripts", 0),
        "D4_intensidade": det.get("D4_intensidade", 0),
        "D5_handle": det.get("D5_handle", 0),
        "D6_entropia_baixa": det.get("D6_entropia_baixa", 0),
        "entropia_media": det.get("entropia_media", 0),
        "tp_mbl": det.get("tp_mbl", 0),
        "tp_anti": det.get("tp_anti", 0),
        "tp_bot": det.get("tp_bot", 0),
    }

    perfil = {
        "author": author,
        "author_id": aid,
        "score": imc,            # compatibilidade com campo score original
        "imc": imc,              # campo imc V3 explícito
        "imc_breakdown": imc_breakdown,
        "polo": polo_norm,
        "comment_count": det.get("n_comms", c.get("comment_count", 0)),
        "videos_count": det.get("n_canais", c.get("videos_count", 0)),
        "channels": list(c.get("comentarios_por_video", {}).keys()) if "comentarios_por_video" in c else [],
        "avg_entropy": det.get("entropia_media", 0),
        "repetition_ratio": 0.0,
        "shared_scripts": int(det.get("D3_scripts", 0) / 10),
        "suspicious_handle": det.get("D5_handle", 0) > 0,
        "sample_comment": c.get("sample", [{}])[0].get("text", "")[:150] if c.get("sample") else "",
        "categoria": categoria,
        "data_registro_banco": hoje,
        "evento_origem": "Ciclo Nando Moura vs MBL (set/2026) — Auditoria IMC V3",
        "comentarios_auditados": comentarios_auditados,
        "confianca_certeza": confianca,
        "nivel_certeza": nivel_certeza,
        "categoria_adequada": categoria,
        "evidencias_inorganicas": evidencias,
        "evidencias_humanidade": [],
        "joined_date": "",   # será preenchido por coleta adicional
        "subscribers": "",   # será preenchido por coleta adicional
    }
    return perfil


def main():
    parser = argparse.ArgumentParser(description="Integra candidatos IMC V3 na base principal.")
    parser.add_argument("--min-imc", type=float, default=50.0, help="IMC mínimo para integrar (padrão: 50)")
    parser.add_argument("--max-perfis", type=int, default=999, help="Máximo de perfis a integrar (padrão: todos)")
    parser.add_argument("--polo", type=str, default="", help="Filtrar por polo: pro-mbl, anti-mbl, neutro")
    parser.add_argument("--dry-run", action="store_true", help="Simulação — não salva nada")
    args = parser.parse_args()

    hoje = datetime.now().strftime("%Y-%m-%d")

    print("=" * 70)
    print("INTEGRADOR IMC V3 -> BASE DE CONTAS INORGANICAS")
    print("=" * 70)
    print(f"  Arquivo candidatos : {CANDIDATOS_PATH}")
    print(f"  Banco de destino   : {DB_PATH}")
    print(f"  IMC mínimo         : {args.min_imc}")
    print(f"  Filtro polo        : {args.polo or 'Todos'}")
    print(f"  Modo dry-run       : {'SIM' if args.dry_run else 'NÃO'}")
    print()

    # Carrega banco existente
    with open(DB_PATH, "r", encoding="utf-8") as f:
        db = json.load(f)

    perfis_existentes = db["perfis"]
    handles_existentes = {p["author"] for p in perfis_existentes}
    ids_existentes = {p.get("author_id", "") for p in perfis_existentes if p.get("author_id")}

    print(f"Banco atual: {len(perfis_existentes)} perfis cadastrados")

    # Carrega candidatos
    with open(CANDIDATOS_PATH, "r", encoding="utf-8") as f:
        candidatos_data = json.load(f)

    candidatos = candidatos_data["candidatos"]
    print(f"Candidatos disponíveis: {len(candidatos)}")

    # Filtra
    filtrados = []
    for c in candidatos:
        if c["imc_v3"] < args.min_imc:
            continue
        if args.polo:
            polo_norm = normalizar_polo(c.get("polo", ""))
            if args.polo.lower() == "pro-mbl" and "Pró-MBL" not in polo_norm:
                continue
            elif args.polo.lower() == "anti-mbl" and "Anti-MBL" not in polo_norm:
                continue
            elif args.polo.lower() == "neutro" and "Neutro" not in polo_norm:
                continue
        # Pula duplicatas
        if c["author"] in handles_existentes:
            continue
        aid = c.get("author_id", "")
        if aid and aid in ids_existentes:
            continue
        filtrados.append(c)

    filtrados = filtrados[:args.max_perfis]
    print(f"Candidatos que atendem aos critérios (novos): {len(filtrados)}")

    if not filtrados:
        print("[!] Nenhum candidato novo para integrar. Encerrando.")
        return

    # Distribuição por polo e faixa IMC
    from collections import Counter
    polos_dist = Counter(normalizar_polo(c.get("polo", "")) for c in filtrados)
    print()
    print("Distribuição por polo:")
    for k, v in polos_dist.most_common():
        print(f"  {k}: {v}")

    faixas = Counter()
    for c in filtrados:
        s = c["imc_v3"]
        if s >= 90: faixas["90+"] += 1
        elif s >= 70: faixas["70-89"] += 1
        elif s >= 55: faixas["55-69"] += 1
        elif s >= 40: faixas["40-54"] += 1
        else: faixas["25-39"] += 1
    print("Distribuição por faixa IMC V3:")
    for k in ["90+", "70-89", "55-69", "40-54", "25-39"]:
        if faixas[k]: print(f"  {k}: {faixas[k]}")

    # Converte e integra
    novos_perfis = []
    erros = 0
    for c in filtrados:
        try:
            p = candidato_to_perfil(c, hoje)
            novos_perfis.append(p)
        except Exception as e:
            erros += 1
            print(f"  [ERRO] {c['author']}: {e}")

    print()
    print(f"Perfis convertidos com sucesso: {len(novos_perfis)}")
    if erros:
        print(f"Erros de conversão: {erros}")

    if args.dry_run:
        print()
        print("[DRY-RUN] Preview dos primeiros 5 perfis que seriam integrados:")
        for p in novos_perfis[:5]:
            print(f"  IMC={p['imc']:.0f} | polo={p['polo'][:30]} | {p['author']} | {p['categoria'][:50]}")
        print("[DRY-RUN] Nenhuma alteração salva.")
        return

    # Adiciona ao banco
    db["perfis"].extend(novos_perfis)

    # Atualiza metadata
    total_novo = len(db["perfis"])
    alta_suspeita = sum(1 for p in db["perfis"] if p.get("score", 0) > 50)
    cross_video = sum(1 for p in db["perfis"] if p.get("videos_count", 0) >= 2)
    scripts = sum(1 for p in db["perfis"] if p.get("shared_scripts", 0) >= 1)

    db["metadata"]["total_perfis_catalogados"] = total_novo
    db["metadata"]["data_atualizacao"] = datetime.now().isoformat()
    db["metadata"]["ultima_integracao_imc_v3"] = hoje
    db["metadata"]["candidatos_integrados_v3"] = len(novos_perfis)

    db["estatisticas"]["alta_suspeita_score_gt_50"] = alta_suspeita
    db["estatisticas"]["cross_video_actors"] = cross_video
    db["estatisticas"]["disseminadores_script"] = scripts
    db["estatisticas"]["total_imc_v3_integrados"] = (
        db["estatisticas"].get("total_imc_v3_integrados", 0) + len(novos_perfis)
    )

    # Backup antes de salvar
    backup_path = DB_PATH.replace(".json", f"_backup_{hoje}.json")
    with open(backup_path, "w", encoding="utf-8") as f:
        original = open(DB_PATH, "r", encoding="utf-8").read()
        f.write(original)
    print(f"[✓] Backup salvo em: {backup_path}")

    # Salva banco atualizado
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)

    print(f"[✓] Banco atualizado: {total_novo} perfis totais")
    print()
    print("=" * 70)
    print("RESUMO DA INTEGRAÇÃO")
    print("=" * 70)
    print(f"  Perfis antes       : {total_novo - len(novos_perfis)}")
    print(f"  Novos integrados   : {len(novos_perfis)}")
    print(f"  Total final        : {total_novo}")
    print(f"  Alta suspeita >50  : {alta_suspeita}")
    print(f"  Cross-video actors : {cross_video}")
    print()

    # Preview dos integrados por categoria
    cats = Counter(p["categoria"] for p in novos_perfis)
    print("Novos perfis por categoria:")
    for k, v in cats.most_common():
        print(f"  {k}: {v}")

    print()
    print("Top 10 integrados por IMC V3:")
    top10 = sorted(novos_perfis, key=lambda x: x["imc"], reverse=True)[:10]
    for i, p in enumerate(top10, 1):
        print(f"  {i:>2}. IMC={p['imc']:>5.0f} | {p['polo'][:30]:<30} | {p['author']:<35} | {p['nivel_certeza'][:40]}")

    print()
    print("[✓] Integração concluída com sucesso!")


if __name__ == "__main__":
    main()
