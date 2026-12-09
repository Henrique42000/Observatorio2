# 📦 Arquivo de Scripts One-Off — Observatório 2026

Scripts **descartáveis / de campanha específica** movidos para cá após auditoria (2026-09-30).
Eles têm IDs de vídeo, números de relatório ou atores **harcodeados** e não são reutilizáveis.
**Não referenciar nem reativar** — para novas análises use o motor unificado
[`motor_forense_v2.py`](file:///c:/Users/Henrique/Documents/Observatório/scripts/motor_forense_v2.py)
e o [`aquisitor_v2.py`](file:///c:/Users/Henrique/Documents/Observatório/scripts/aquisitor_v2.py).

Nenhum destes arquivos é importado por outros scripts (verificado na auditoria), então o
arquivamento não quebra dependências.

## Critérios de arquivamento

| Categoria | Motivo | Exemplos |
| :--- | :--- | :--- |
| `scratch_*` | Rascunhos exploratórios descartáveis | `scratch_inspect_dex.py`, `scratch_status_chat.py` |
| Geradores de relatório específico (R184–R192) | Dossiês já concluídos, harcodeados por número | `gerar_dossie_r185.py`, `escrever_r184.py`, `gerar_vol0X_r185.py` |
| Investigação por relatório | Apuração pontual de um R### | `investigar_r185.py`, `mapear_marcos_r185.py`, `segmentar_transcricao_r185.py` |
| ID de vídeo harcodeado | Coleta/extração de um único vídeo | `coletar_atualizado_daMlcCXzDGI.py`, `extrair_detalhes_forenses_ZzSDfwQ6nio.py` |
| Campanha/ator específico | Nando Moura, Nikolas, Flow655, MBL-Vilela, 4lives | `buscar_candidatos_nikolas_petry.py`, `listar_watchlist_flow655.py`, `verificar_contagem_4lives.py`, `analise_forense_mbl_vilela.py` |
| Inspeção ad-hoc | Caminhos/URLs fixos, saída única | `imprimir_hits.py`, `inspecionar_3_links.py`, `analisar_operadores_janela_critica.py` |

## Mantidos ativos em `scripts/` (reutilizáveis)

Ferramental genérico e referenciado pelos docs normativos continua em
[`scripts/`](file:///c:/Users/Henrique/Documents/Observatório/scripts): `motor_forense_v2`,
`aquisitor_v2`, `validar_relatorio`, `observatorio`, `analisar_novo_video`, `buscar_videos`,
`gerar_esqueleto_triptico`, `verificar_autor_suspeito`, `rankear_relatorios`,
`construir_banco_perfis_audiencia`, `gerenciador_twitter_c2`, entre outros (55 ativos).

> Observação: `monitor_live_qdDmw1VyobA.py` tem ID harcodeado, mas foi **mantido ativo**
> por ser referenciado em `CONTEXTO_PROJETO_ANTIGRAVITY.md`.
