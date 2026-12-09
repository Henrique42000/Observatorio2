#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
  TEMPLATE DE NARRATIVA — OBSERVATORIO 2026
  Copie este arquivo para scripts/narrativa_rXXX.py e preencha as secoes.
  O motor_dossie_universal.py le este dicionario NARRATIVA automaticamente.
================================================================================
FLUXO COMPLETO:
  1. python scripts/aquisitor_v2.py URL --analisar
  2. python scripts/motor_dossie_universal.py VIDEO_ID NUM
        (gera os 4 volumes com [PENDENTE] nas secoes narrativas)
  3. Preencha as chaves abaixo com a analise qualitativa do video
  4. python scripts/motor_dossie_universal.py VIDEO_ID NUM --narrativa scripts/narrativa_rXXX.py
        (substitui os [PENDENTE] pela narrativa e gera versao final)
  5. python scripts/validar_relatorio.py relatorios/RXXX_...
================================================================================
"""

# Metadata do dossie
VIDEO_ID   = "VIDEO_ID_AQUI"
NUM_DOSSIE = "XXX"

# =============================================================================
# NARRATIVA — Preencha cada secao abaixo.
# Use markdown nativo (tabelas | ... |, **negrito**, *italico*).
# PROIBIDO: blocos mermaid, box-drawing ASCII, blocos de codigo para tabelas.
# =============================================================================

NARRATIVA = dict(

    # --------------------------------------------------------------------------
    # SINTESE_EXECUTIVA: Painel de status + resumo operacional
    # Inclua: tabela de indicadores estrategicos, resumo dos pontos centrais
    # --------------------------------------------------------------------------
    SINTESE_EXECUTIVA="""
| Indicador Estratégico | Métrica / Status | Avaliação Metodológica |
| :--- | :--- | :--- |
| **Identificador Canônico** | `RXXX` | Protocolo Canônico Observatório 2026 |
| **Alvo / Canal Primário** | `Canal` (@handle) | Inscritos: 000.000 |
| **Eixo Narrativo Central** | Descreva em 1 linha | |
| **Achado Forense Principal** | Z-Score X,XX na janela das HH:MM | |
| **Veredito ACH (CIA Heuer)** | **HX: Descricao** | |

### Resumo Operacional
Preencha aqui o resumo analítico do conteúdo do vídeo.
""",

    # --------------------------------------------------------------------------
    # AUDITORIA_CENA: Presença em estúdio, formato, dinâmica cênica
    # --------------------------------------------------------------------------
    AUDITORIA_CENA="""
| Atributo Cênico | Constatação Pericial | Implicação Investigativa |
| :--- | :--- | :--- |
| **Formato** | | |
| **Natureza do Vídeo** | | |
""",

    # --------------------------------------------------------------------------
    # TRIADE_DISCURSO: (a) O Dito, (b) O Ocultado/Tabu, (c) Semiotica
    # --------------------------------------------------------------------------
    TRIADE_DISCURSO="""
| Dimensão | Análise |
| :--- | :--- |
| **(a) O Dito** | |
| **(b) O Oculto / Tabu** | |
| **(c) Semiótica & Linguagem Corporal** | |
""",

    # --------------------------------------------------------------------------
    # PROGNOSTICO: Tres horizontes temporais
    # --------------------------------------------------------------------------
    PROGNOSTICO="""
| Horizonte | Janela Temporal | Vetor Estratégico & Desdobramentos Fáticos |
| :--- | :--- | :--- |
| **D+7 (Tático)** | Curto Prazo | |
| **D+30 (Operacional)** | Médio Prazo | |
| **Pleito 2026 (Estratégico)** | Longo Prazo | |
""",

    # --------------------------------------------------------------------------
    # CRONOLOGIA_VERBATIM: Tabela de timestamps com citacoes literais
    # --------------------------------------------------------------------------
    CRONOLOGIA_VERBATIM="""
| Timestamp | Marcador Fático | Transcrição Literal (*Verbatim*) | Análise Pericial |
| :---: | :--- | :--- | :--- |
| `00:00` | | *\"\"* | |
""",

    # --------------------------------------------------------------------------
    # MATRIZ_ADMIRALTY: Triangulacao probatoria 3V (min 3 vertices)
    # --------------------------------------------------------------------------
    MATRIZ_ADMIRALTY="""
| Vértice Probatório | Fato | Evidência | Classificação | Veredito |
| :---: | :--- | :--- | :--- | :---: |
| **V1** | | | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V2** | | | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V3** | | | `C3` | 🔴 **[HIPOTESE PLAUSIVEL NAO COMPROVADA]** |
""",

    # --------------------------------------------------------------------------
    # FUNDAMENTACAO_JURIDICA: Tipificacoes penais/eleitorais
    # --------------------------------------------------------------------------
    FUNDAMENTACAO_JURIDICA="""
| Dispositivo Legal | Tipificação | Conduta Concreta |
| :--- | :--- | :--- |
| **Codigo Penal, Art. XXX** | | |
""",

    # --------------------------------------------------------------------------
    # CONTRADITORIO: Posicao oficial dos citados e confronto com os dados
    # --------------------------------------------------------------------------
    CONTRADITORIO="""
| Ator Citado | Posição Oficial / Argumento de Defesa | Confronto com Dados Apurados |
| :--- | :--- | :--- |
| **Nome** | | |
""",
)
