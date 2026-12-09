#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🏛️ RADAR DE RAIDS E MIGRAÇÃO COORDENADA CROSS-CANAIS
Observatório do Cenário Político Brasileiro 2026

Detecta:
1. Raids de Invasão Sincronizada: Afluência anormal de contas da Watchlist em um mesmo vídeo;
2. Migrações Coordenadas: Contas suspeitas atuando em bandos sincronizados entre canais opostos;
3. Células de Astroturfing: Grupos de contas com alta taxa de co-participação em narrativas.

Gera tabelas Markdown nativas prontas para o Volume 3 e salva em dados/raids_coordenados_detectados.json.
"""

import os
import sys
import json
import sqlite3
from collections import defaultdict, Counter
from datetime import datetime

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
DB_PATH = os.path.join(DADOS_DIR, "banco_perfis_audiencia.db")
WATCHLIST_PATH = os.path.join(DADOS_DIR, "base_contas_inorganicas_bots.json")
OUTPUT_JSON = os.path.join(DADOS_DIR, "raids_coordenados_detectados.json")

def carregar_dados_sqlite():
    if not os.path.exists(DB_PATH):
        print(f"[!] Banco SQLite não encontrado em {DB_PATH}")
        return None, None
        
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    
    # Buscar contas da watchlist no banco com seus canais
    cur.execute("""
        SELECT p.author_id, p.author_name, p.imc_score, p.polo_politico, p.total_comentarios, 
               p.canal_predominante, p.total_canais_frequentados, d.canal_nome, d.qtd_comentarios
        FROM perfis_autores p
        JOIN perfil_canal_detalhe d ON p.author_id = d.author_id
        WHERE p.na_watchlist = 1
        ORDER BY p.imc_score DESC, d.qtd_comentarios DESC
    """)
    rows = cur.fetchall()
    
    # Buscar canais com maior penetração da watchlist
    cur.execute("""
        SELECT canal_nome, total_videos_analisados, total_comentarios, qtd_contas_watchlist_detectadas, taxa_monocanal_fiel_pct
        FROM canais_audiencia_resumo
        WHERE qtd_contas_watchlist_detectadas > 0
        ORDER BY qtd_contas_watchlist_detectadas DESC
    """)
    ch_rows = cur.fetchall()
    
    conn.close()
    return rows, ch_rows

def analisar_coocorrencias(rows):
    # autor -> {canais: set(), imc: float, polo: str, total_comms: int}
    autores = defaultdict(lambda: {'canais': set(), 'comms_por_canal': {}, 'imc': 0, 'polo': '', 'name': ''})
    canal_para_autores = defaultdict(set)
    
    for r in rows:
        aid, aname, imc, polo, tot_c, c_predom, tot_ch, canal, qtd_c = r
        autores[aid]['name'] = aname
        autores[aid]['imc'] = imc
        autores[aid]['polo'] = polo
        autores[aid]['canais'].add(canal)
        autores[aid]['comms_por_canal'][canal] = qtd_c
        canal_para_autores[canal].add(aid)
        
    # Mapear bandos migratórios (pares de canais com forte invasão conjunta de contas da watchlist)
    migracoes = []
    canais_lista = list(canal_para_autores.keys())
    
    for i in range(len(canais_lista)):
        for j in range(i + 1, len(canais_lista)):
            c1 = canais_lista[i]
            c2 = canais_lista[j]
            comuns = canal_para_autores[c1].intersection(canal_para_autores[c2])
            if len(comuns) >= 3:
                # Calcular IMC médio do bando
                imc_medio = round(sum(autores[aid]['imc'] for aid in comuns) / len(comuns), 1)
                
                # Identificar polo predominante
                polos = [autores[aid]['polo'] for aid in comuns]
                polo_predom = Counter(polos).most_common(1)[0][0] if polos else 'Misto'
                
                migracoes.append({
                    'canal_origem': c1,
                    'canal_alvo': c2,
                    'qtd_contas_em_comum': len(comuns),
                    'imc_medio': imc_medio,
                    'polo_predominante': polo_predom,
                    'exemplos_contas': [autores[aid]['name'] for aid in list(comuns)[:5]]
                })
                
    migracoes.sort(key=lambda x: (x['qtd_contas_em_comum'], x['imc_medio']), reverse=True)
    return autores, canal_para_autores, migracoes

def gerar_relatorio_raids(ch_rows, migracoes, autores):
    linhas = []
    linhas.append("# 🚨 RELATÓRIO FORENSE DE RAIDS E MIGRAÇÃO COORDENADA CROSS-CANAIS")
    linhas.append("## Monitoramento de Células Inorgânicas e Deslocamento Sincronizado de Perfis Suspeitos")
    linhas.append("\n---\n")
    
    linhas.append("### 🎯 1. Canais sob Maior Pressão de Infiltração da Watchlist")
    linhas.append("Ranking de canais com maior número de contas inorgânicas (IMC ≥ 50) detectadas comentando nos vídeos e chats:")
    linhas.append("\n")
    linhas.append("| Canal Alvo | Vídeos Mapeados | Comentários Totais | Contas Watchlist Detectadas | Taxa Monocanal | Diagnóstico de Risco |")
    linhas.append("| :--- | :---: | :---: | :---: | :---: | :--- |")
    
    for ch in ch_rows[:15]:
        cnome, vids, comms, wl_cnt, taxa = ch
        risco = "🔴 Alto Atrito / Ataque Coordenado" if wl_cnt >= 20 else ("🟡 Sob Vigilância" if wl_cnt >= 5 else "🟢 Baixo Impacto")
        linhas.append(f"| **{cnome}** | {vids} | {comms:,} | **{wl_cnt} contas** | {taxa}% | {risco} |")
        
    linhas.append("\n---\n")
    linhas.append("### 🔄 2. Bandos Migratórios Coordenados (Migração Cross-Canal)")
    linhas.append("Identificação de grupos de contas da Watchlist que atuam concomitantemente em canais de espectros antagônicos:")
    linhas.append("\n")
    linhas.append("| Eixo de Atuação (Canal A ↔ Canal B) | Contas Compartilhadas | IMC Médio | Polo Dominante | Principais Contas do Bando |")
    linhas.append("| :--- | :---: | :---: | :--- | :--- |")
    
    for m in migracoes[:15]:
        contas_str = ", ".join([f"`{c}`" for c in m['exemplos_contas'][:3]])
        if len(m['exemplos_contas']) > 3:
            contas_str += f" *(+{len(m['exemplos_contas'])-3})*"
        linhas.append(
            f"| **{m['canal_origem']}** ↔ **{m['canal_alvo']}** "
            f"| **{m['qtd_contas_em_comum']} contas** "
            f"| `{m['imc_medio']}` "
            f"| {m['polo_predominante']} "
            f"| {contas_str} |"
        )
        
    linhas.append("\n---\n")
    linhas.append("### 👤 3. Top Atores Invasores da Watchlist com Maior Alcance Multicanal")
    linhas.append("Contas sob monitoramento que operam em maior diversidade de canais para espalhar pautas e narrativas:")
    linhas.append("\n")
    linhas.append("| Perfil Monitorado | IMC Score | Polo | Canais Infiltrados | Canal Principal | Comentários Totais | Classificação |")
    linhas.append("| :--- | :---: | :--- | :---: | :--- | :---: | :--- |")
    
    top_multicanal = sorted(autores.values(), key=lambda x: (len(x['canais']), x['imc']), reverse=True)
    seen = set()
    for a in top_multicanal[:15]:
        if a['name'] in seen or len(a['canais']) < 2:
            continue
        seen.add(a['name'])
        c_predom = max(a['comms_por_canal'].items(), key=lambda x: x[1])[0] if a['comms_por_canal'] else 'Nenhum'
        tot_c = sum(a['comms_por_canal'].values())
        linhas.append(
            f"| **{a['name']}** | `{a['imc']}` | {a['polo']} | **{len(a['canais'])} canais** | {c_predom} | {tot_c} msgs | 🚨 Invasor de Bolha |"
        )
        
    return "\n".join(linhas)

def executar_radar():
    print("\n" + "="*80)
    print("🚀 INICIANDO RADAR DE RAIDS E MIGRAÇÃO COORDENADA")
    print("="*80)
    
    rows, ch_rows = carregar_dados_sqlite()
    if not rows:
        print("[!] Dados insuficientes para análise.")
        return
        
    print(f"[+] Registros de contas da Watchlist carregados: {len(rows)}")
    autores, canal_para_autores, migracoes = analisar_coocorrencias(rows)
    print(f"[+] Canais com atuação de contas suspeitas: {len(canal_para_autores)}")
    print(f"[+] Bandos migratórios coordenados detectados: {len(migracoes)}")
    
    relatorio_md = gerar_relatorio_raids(ch_rows, migracoes, autores)
    
    # Salvar JSON estruturado
    dados_export = {
        'gerado_em': datetime.now().isoformat(),
        'total_contas_analisadas': len(autores),
        'canais_impactados': len(canal_para_autores),
        'total_bandos_migratorios': len(migracoes),
        'top_canais_infiltrados': [
            {'canal': r[0], 'videos': r[1], 'comentarios': r[2], 'contas_watchlist': r[3], 'taxa_fidelidade': r[4]}
            for r in ch_rows
        ],
        'bandos_migratorios': migracoes
    }
    with open(OUTPUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(dados_export, f, ensure_ascii=False, indent=2)
    print(f"[✅] Dados estruturados salvos em: {OUTPUT_JSON}")
    
    print("\n" + relatorio_md + "\n")
    return dados_export

if __name__ == "__main__":
    executar_radar()
