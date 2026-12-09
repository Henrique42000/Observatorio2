#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Auditor de Rigor Metodológico, Fact-Checking e Contraditório do Observatório 2026.
Varre todos os relatórios analíticos (relatorios/*.md e relatorios/consolidados/*.md)
e emite um scorecard de conformidade probatória e jornalística.
"""

import os
import glob
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

RELATORIOS_DIR = r"c:\Users\Henrique\Documents\Observatório\relatorios"
CONSOLIDADOS_DIR = r"c:\Users\Henrique\Documents\Observatório\relatorios\consolidados"
DEMANDADOS_DIR = r"c:\Users\Henrique\Documents\Observatório\relatorios\estudos_demandados"
ESPECIAIS_DIR = r"c:\Users\Henrique\Documents\Observatório\relatorios\especiais_fofoca_entretenimento"
PERSONAS_DIR = r"c:\Users\Henrique\Documents\Observatório\relatorios\personas"

def audit_corpus():
    report_files = sorted(glob.glob(os.path.join(RELATORIOS_DIR, "*.md")))
    consolidated_files = sorted(glob.glob(os.path.join(CONSOLIDADOS_DIR, "*.md")))
    demandados_files = sorted(glob.glob(os.path.join(DEMANDADOS_DIR, "*.md")))
    especiais_files = sorted(glob.glob(os.path.join(ESPECIAIS_DIR, "*.md")))
    personas_files = sorted(glob.glob(os.path.join(PERSONAS_DIR, "*.md")))
    
    print("=" * 80)
    print("📊 AUDITORIA DE RIGOR METODOLÓGICO, FACT-CHECKING E CONTRADITÓRIO")
    print("=" * 80)
    print(f"Total de Relatórios Centrais de Vídeos (R01 a R{len(report_files):02d}): {len(report_files)}")
    print(f"Total de Relatórios Especiais (Cultura Pop/Entretenimento): {len(especiais_files)}")
    print(f"Total de Relatórios de Persona (Dossiês Comportamentais RP): {len(personas_files)}")
    print(f"Total de Estudos Temáticos Demandados: {len(demandados_files)}")
    print(f"Total de Dossiês Consolidados Encontrados: {len(consolidated_files)}")
    print("-" * 80)

    stats = {
        "total": len(report_files),
        "with_admiralty_or_triangulation": 0,
        "with_contraditorio": 0,
        "with_fact_checking_table": 0,
        "with_zero_hallucination": 0,
    }

    report_results = []

    for fpath in report_files:
        fname = os.path.basename(fpath)
        with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        has_admiralty = bool(re.search(r"Admiralty|FATO PROVADO|APURAÇÃO JORNALÍSTICA|Triangulação Forense", content, re.I))
        has_contraditorio = bool(re.search(r"Contraditório|Versão dos Citados|Defesa Oficial|Versão Oficial|Contraponto", content, re.I))
        has_fact_checking = bool(re.search(r"Fact-Checking|Gabarito Oficial|Matriz de Triangulação|Fundamentação Jurídica", content, re.I))
        has_studio_audit = bool(re.search(r"Auditoria de Presença|Protocolo Anti-Alucinação|Zero Alucinação", content, re.I))

        if has_admiralty:
            stats["with_admiralty_or_triangulation"] += 1
        if has_contraditorio:
            stats["with_contraditorio"] += 1
        if has_fact_checking:
            stats["with_fact_checking_table"] += 1
        if has_studio_audit:
            stats["with_zero_hallucination"] += 1

        score = sum([has_admiralty, has_contraditorio, has_fact_checking, has_studio_audit])
        status = "🟢 EXCELENTE" if score >= 4 else "🔵 CONFORME" if score >= 3 else "🟡 REGULAR"
        
        report_results.append({
            "file": fname,
            "score": score,
            "status": status,
            "has_admiralty": has_admiralty,
            "has_contraditorio": has_contraditorio,
            "has_fact_checking": has_fact_checking,
            "has_studio_audit": has_studio_audit
        })

    # Summary table for recent reports (R50 to R61)
    print("\n📋 SCORECARD DOS RELATÓRIOS RECENTES (R50 a R61):")
    print(f"{'Arquivo':<45} | {'Score':<5} | {'Status':<12} | {'Admiralty':<9} | {'Contraditório':<13}")
    print("-" * 95)
    for r in report_results[-12:]:
        adm = "✅ Sim" if r["has_admiralty"] else "❌ Não"
        con = "✅ Sim" if r["has_contraditorio"] else "❌ Não"
        print(f"{r['file'][:45]:<45} | {r['score']}/4   | {r['status']:<12} | {adm:<9} | {con:<13}")

    print("-" * 80)
    print(f"📈 ESTATÍSTICAS GERAIS DE CONFORMIDADE (VÍDEOS R01 a R{stats['total']:02d}):")
    print(f"• Relatórios com Matriz Probatória / Admiralty: {stats['with_admiralty_or_triangulation']} / {stats['total']} ({stats['with_admiralty_or_triangulation']/stats['total']*100:.1f}%)")
    print(f"• Relatórios com Seção de Contraditório / Defesa: {stats['with_contraditorio']} / {stats['total']} ({stats['with_contraditorio']/stats['total']*100:.1f}%)")
    print(f"• Relatórios com Fact-Checking / Fundamentação: {stats['with_fact_checking_table']} / {stats['total']} ({stats['with_fact_checking_table']/stats['total']*100:.1f}%)")
    print(f"• Relatórios com Auditoria Anti-Alucinação de Estúdio: {stats['with_zero_hallucination']} / {stats['total']} ({stats['with_zero_hallucination']/stats['total']*100:.1f}%)")

    # Auditoria de Estudos Demandados pelo Usuário
    if demandados_files:
        print("-" * 80)
        print("📑 AUDITORIA DE ESTUDOS TEMÁTICOS DEMANDADOS PELO USUÁRIO:")
        for df in demandados_files:
            df_name = os.path.basename(df)
            with open(df, "r", encoding="utf-8", errors="ignore") as f:
                d_content = f.read()
            d_adm = bool(re.search(r"Admiralty|FATO PROVADO|APURAÇÃO JORNALÍSTICA|Triangulação Forense", d_content, re.I))
            d_con = bool(re.search(r"Contraditório|Versão dos Citados|Defesa Oficial|Versão Oficial|Contraponto", d_content, re.I))
            d_fc = bool(re.search(r"Fact-Checking|Gabarito Oficial|Matriz de Triangulação|Fundamentação Jurídica|Fundamentação Teórico", d_content, re.I))
            d_ha = bool(re.search(r"Auditoria de Presença|Protocolo Anti-Alucinação|Zero Alucinação", d_content, re.I))
            d_score = sum([d_adm, d_con, d_fc, d_ha])
            d_status = "🟢 EXCELENTE" if d_score >= 4 else "🔵 CONFORME" if d_score >= 3 else "🟡 REGULAR"
            print(f"• {df_name[:50]:<50} | {d_score}/4 | {d_status}")

    # Auditoria de Relatórios Especiais (Cultura Pop / Entretenimento)
    if especiais_files:
        print("-" * 80)
        print("🎭 AUDITORIA DE RELATÓRIOS ESPECIAIS RECENTES:")
        for ef in especiais_files[-5:]:
            ef_name = os.path.basename(ef)
            with open(ef, "r", encoding="utf-8", errors="ignore") as f:
                e_content = f.read()
            e_adm = bool(re.search(r"Admiralty|FATO PROVADO|APURAÇÃO JORNALÍSTICA|Triangulação Forense", e_content, re.I))
            e_con = bool(re.search(r"Contraditório|Versão dos Citados|Defesa Oficial|Versão Oficial|Contraponto", e_content, re.I))
            e_fc = bool(re.search(r"Fact-Checking|Gabarito Oficial|Matriz de Triangulação|Fundamentação Jurídica|Fundamentação Teórico", e_content, re.I))
            e_ha = bool(re.search(r"Auditoria de Presença|Protocolo Anti-Alucinação|Zero Alucinação", e_content, re.I))
            e_score = sum([e_adm, e_con, e_fc, e_ha])
            e_status = "🟢 EXCELENTE" if e_score >= 4 else "🔵 CONFORME" if e_score >= 3 else "🟡 REGULAR"
            print(f"• {ef_name[:50]:<50} | {e_score}/4 | {e_status}")

    # Auditoria de Relatórios de Persona (Dossiês Comportamentais RP)
    if personas_files:
        print("-" * 80)
        print("👤 AUDITORIA DE RELATÓRIOS DE PERSONA (RP):")
        for pf in personas_files:
            pf_name = os.path.basename(pf)
            with open(pf, "r", encoding="utf-8", errors="ignore") as f:
                p_content = f.read()
            p_adm = bool(re.search(r"Admiralty|FATO PROVADO|APURAÇÃO JORNALÍSTICA|Triangulação Forense", p_content, re.I))
            p_con = bool(re.search(r"Contraditório|Versão dos Citados|Defesa Oficial|Versão Oficial|Contraponto", p_content, re.I))
            p_fc = bool(re.search(r"Fact-Checking|Gabarito Oficial|Matriz de Triangulação|Fundamentação Jurídica|Fundamentação Teórico", p_content, re.I))
            p_ha = bool(re.search(r"Auditoria de Presença|Protocolo Anti-Alucinação|Zero Alucinação", p_content, re.I))
            p_score = sum([p_adm, p_con, p_fc, p_ha])
            p_status = "🟢 EXCELENTE" if p_score >= 4 else "🔵 CONFORME" if p_score >= 3 else "🟡 REGULAR"
            print(f"• {pf_name[:50]:<50} | {p_score}/4 | {p_status}")

    # Check Consolidated Report 00 Section 7
    r00_path = os.path.join(CONSOLIDADOS_DIR, "00_RELATORIO_GERAL_CONSOLIDADO_CENARIO_BRASIL_2026.md")
    with open(r00_path, "r", encoding="utf-8", errors="ignore") as f:
        r00_content = f.read()

    has_mega_matrix = "Mega Fact-Checking Geral & Avaliação Jurídica Constitucional (Padrão Admiralty System)" in r00_content
    total_controversias = len(re.findall(r"\|\s*\*\*\d{2}\*\*\s*\|", r00_content))
    print("-" * 80)
    print("🏛️ AUDITORIA DO RELATÓRIO 00 CONSOLIDADO:")
    print(f"• Seção 7 Admiralty System Presente: {'✅ SIM' if has_mega_matrix else '❌ NÃO'}")
    print(f"• Total de Controvérsias Centrais Mapeadas: {total_controversias} (Meta: 20)")
    print("=" * 80)

if __name__ == "__main__":
    audit_corpus()
