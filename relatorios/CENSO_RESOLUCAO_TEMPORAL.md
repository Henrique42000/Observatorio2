# 📊 CENSO DE RESOLUÇÃO TEMPORAL — OBSERVATÓRIO 2026

Este censo responde à pendência **R-7**: quantos laudos do projeto alegaram cadência de rajada sobre bases cuja resolução temporal não permite tal alegação? A métrica é exatamente a do gate agora embutido no Motor V2 (`auditar_granularidade`), aplicada às bases já arquivadas.

## 1. Síntese

| Grandeza | Valor |
| :--- | :---: |
| Bases de comentários/chat inventariadas | **263** |
| Bases aptas a evidenciar cadência (janela de 1 min + ≥30 janelas) | **33** (12.5%) |
| Relatórios varridos | **518** |
| Relatórios com alegação de cadência | **240** |
| 🔴 REAUDITAR (R-7, resolução grossa) | **132** |
| 🔺 REAUDITAR (janelas insuficientes) | **14** |
| 🟣 já registrou a limitação no próprio texto | **3** |
| 🟠 base mista (grossa e fina no mesmo vídeo) | **23** |
| 🟡 cadência alegada sem base localizável | **3** |

### Distribuição da resolução temporal das bases

| Resolução (s) | Equivale a | Bases |
| :--- | :--- | :---: |
| 60 | minuto | 79 |
| 3600 | hora | 119 |
| 86400 | dia | 51 |
| sem timestamp | — | 14 |

## 2. 🔴 Fila de reauditoria (R-7)

🔴 = alegou ritmo de rajada sobre base com resolução maior que um minuto (o Z-score mede o instante da coleta, não o tráfego). 🔺 = resolução de minuto ok, mas janelas demais/demais poucas para um Z estável. 🟠 = o vídeo tem base grossa E base fina, e o laudo não diz qual alimentou a Camada 1. 🟣 = o texto já declara a granularidade, então a alegação não é cega — sai da fila.

| Relatório | KB | Alegações | Base (resolução/janelas) | IDs |
| :--- | :---: | :--- | :--- | :--- |
| [143_analise_comentarios_todos_videos_reacao_nando_moura_flow_653.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/143_analise_comentarios_todos_videos_reacao_nando_moura_flow_653.md) | 69.4 | Z-score, rajada/burst, CIB | 3600s/11b, 3600s/24b, 60s/9b, 60s/10b | WHFYp63azEA, 0g1GmDmGuiA, 35EvzgjYu3g, vSiwXVfJSHs |
| [FILA_ANALISE_FUTURA_BETS.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FILA_ANALISE_FUTURA_BETS.md) | 8.4 | msgs/min, rajada/burst, CIB | 3600s/13b, 3600s/11b, 3600s/12b, 86400s/3b | nH9Cv10k7uU, HTwsyd7j-vM, BsScgufODiU, WZnyg53Y9XA |
| [FORENSE_6kndYHBjSuI.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_6kndYHBjSuI.md) | 4.3 | Z>3, rajada/burst, CIB | 3600s/19b | 6kndYHBjSuI |
| [FORENSE_A_VXJqMGy7w.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_A_VXJqMGy7w.md) | 3.5 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/19b | A_VXJqMGy7w |
| [FORENSE_BDNg6OPRDdw.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_BDNg6OPRDdw.md) | 2.0 | Z>3, rajada/burst, CIB | 3600s/9b | BDNg6OPRDdw |
| [FORENSE_BkSdumwP3Xc.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_BkSdumwP3Xc.md) | 2.9 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/11b | BkSdumwP3Xc |
| [FORENSE_BsScgufODiU.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_BsScgufODiU.md) | 2.0 | Z>3, rajada/burst, CIB | 3600s/12b | BsScgufODiU |
| [FORENSE_CDGKw9JK5EA.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_CDGKw9JK5EA.md) | 2.2 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/34b | CDGKw9JK5EA |
| [FORENSE_DBc68IpXt5U.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_DBc68IpXt5U.md) | 1.9 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/24b | DBc68IpXt5U |
| [FORENSE_DeXz10Vo_jk.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_DeXz10Vo_jk.md) | 3.1 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/16b | DeXz10Vo_jk |
| [FORENSE_GD75FsA0Lvc.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_GD75FsA0Lvc.md) | 2.1 | Z>3, rajada/burst, CIB | 3600s/12b | GD75FsA0Lvc |
| [FORENSE_HTwsyd7j-vM.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_HTwsyd7j-vM.md) | 4.2 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/11b | HTwsyd7j-vM |
| [FORENSE_IYR_0k6PFMk.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_IYR_0k6PFMk.md) | 2.2 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/14b | IYR_0k6PFMk |
| [FORENSE_K0tCM9067o0.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_K0tCM9067o0.md) | 4.2 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/19b | K0tCM9067o0 |
| [FORENSE_KG5ShYYrEus.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_KG5ShYYrEus.md) | 2.5 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/22b | KG5ShYYrEus |
| [FORENSE_SLppGkp-SN4.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_SLppGkp-SN4.md) | 2.0 | Z>3, rajada/burst, CIB | 3600s/11b | SLppGkp-SN4 |
| [FORENSE_TYTm0PVr3TQ.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_TYTm0PVr3TQ.md) | 4.0 | Z>3, rajada/burst, CIB | 3600s/11b | TYTm0PVr3TQ |
| [FORENSE_Ubom7CDwQbw.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_Ubom7CDwQbw.md) | 3.7 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/5b | Ubom7CDwQbw |
| [FORENSE_VV0FHkwzvBE.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_VV0FHkwzvBE.md) | 2.2 | Z>3, rajada/burst, CIB | 3600s/8b | VV0FHkwzvBE |
| [FORENSE_WHFYp63azEA.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_WHFYp63azEA.md) | 1.1 | Z>3, rajada/burst | 3600s/11b | WHFYp63azEA |
| [FORENSE_Zunc_Wufn4Q.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_Zunc_Wufn4Q.md) | 2.5 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/6b | Zunc_Wufn4Q |
| [FORENSE_bU27Bw6bYE8.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_bU27Bw6bYE8.md) | 2.3 | Z>3, rajada/burst, CIB | 3600s/11b | bU27Bw6bYE8 |
| [FORENSE_bsa5kxoWFn4.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_bsa5kxoWFn4.md) | 5.2 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/22b | bsa5kxoWFn4 |
| [FORENSE_caMwq9bsL0o.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_caMwq9bsL0o.md) | 4.1 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/23b | caMwq9bsL0o |
| [FORENSE_daMlcCXzDGI.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_daMlcCXzDGI.md) | 4.8 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/16b | daMlcCXzDGI |
| [FORENSE_fOV6NkXm_5c.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_fOV6NkXm_5c.md) | 1.7 | Z>3, rajada/burst, CIB | 3600s/5b | fOV6NkXm_5c |
| [FORENSE_g8Dhid1t3CM.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_g8Dhid1t3CM.md) | 2.8 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/19b | g8Dhid1t3CM |
| [FORENSE_ghSt5WdCW70.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_ghSt5WdCW70.md) | 1.9 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/23b | ghSt5WdCW70 |
| [FORENSE_izabRWPVhPs.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_izabRWPVhPs.md) | 1.5 | Z>3, rajada/burst, CIB | 3600s/1b | izabRWPVhPs |
| [FORENSE_jrASkbBOn2o.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_jrASkbBOn2o.md) | 1.8 | Z>3, rajada/burst, CIB | 3600s/4b | jrASkbBOn2o |
| [FORENSE_kqzOm5wUSFo.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_kqzOm5wUSFo.md) | 3.1 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/17b | kqzOm5wUSFo |
| [FORENSE_leU5higAQbc.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_leU5higAQbc.md) | 2.4 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/6b | leU5higAQbc |
| [FORENSE_nH9Cv10k7uU.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_nH9Cv10k7uU.md) | 2.9 | Z>3, rajada/burst, CIB | 3600s/13b | nH9Cv10k7uU |
| [FORENSE_o_FYJokqtrg.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_o_FYJokqtrg.md) | 1.6 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/4b | o_FYJokqtrg |
| [FORENSE_pf0AmfacBQg.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_pf0AmfacBQg.md) | 4.1 | Z>3, rajada/burst, CIB | 3600s/16b | pf0AmfacBQg |
| [FORENSE_pxmIgiXxiHs.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_pxmIgiXxiHs.md) | 2.3 | Z>3, rajada/burst, CIB | 3600s/17b | pxmIgiXxiHs |
| [FORENSE_qXe_wPcpkg8.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_qXe_wPcpkg8.md) | 4.5 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/24b | qXe_wPcpkg8 |
| [FORENSE_qYdHHkZ54go.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_qYdHHkZ54go.md) | 2.3 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/19b | qYdHHkZ54go |
| [FORENSE_rtn3C-UVnR0.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_rtn3C-UVnR0.md) | 2.2 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/15b | rtn3C-UVnR0 |
| [FORENSE_snjkrNF-aIU.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_snjkrNF-aIU.md) | 3.1 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/15b | snjkrNF-aIU |
| [FORENSE_tJ-TUSpBpe4.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_tJ-TUSpBpe4.md) | 4.3 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/17b | tJ-TUSpBpe4 |
| [FORENSE_tX4G6MFsAVE.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_tX4G6MFsAVE.md) | 3.7 | Z>3, rajada/burst, CIB | 3600s/19b | tX4G6MFsAVE |
| [FORENSE_vLF4QTuvrGo.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_vLF4QTuvrGo.md) | 3.4 | Z>3, rajada/burst, CIB | 3600s/21b | vLF4QTuvrGo |
| [FORENSE_wMEXIkViOVY.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_wMEXIkViOVY.md) | 2.8 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/8b, 3600s/8b | wMEXIkViOVY |
| [FORENSE_zuWcADtTsAQ.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_zuWcADtTsAQ.md) | 2.5 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/12b | zuWcADtTsAQ |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R147_nando_moura_revela_golpe_mbl_podcasts_6kndYHBjSuI/03_ANALISE_PUBLICO_E_CHAT.md) | 8.1 | Z>3, Z-score, rajada/burst, CIB | 3600s/19b | 6kndYHBjSuI |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R148_nando_moura_passou_vergonha_olhar_humano_izabRWPVhPs/03_ANALISE_PUBLICO_E_CHAT.md) | 6.5 | Z>3, Z-score, rajada/burst, CIB | 3600s/1b | izabRWPVhPs |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R149_arthur_petry_denuncias_massa_censura_youtube_meteoro_bU27Bw6bYE8/03_ANALISE_PUBLICO_E_CHAT.md) | 7.9 | Z>3, Z-score, rajada/burst, CIB | 3600s/11b | bU27Bw6bYE8 |
| [01_RELATORIO_CENTRAL.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R151_flow_655_3_irmaos_petry_rescaldo_mbl_nando_moura_caMwq9bsL0o/01_RELATORIO_CENTRAL.md) | 10.3 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/23b | caMwq9bsL0o |
| [02_VERIFICACAO_FALAS_E_DADOS.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R151_flow_655_3_irmaos_petry_rescaldo_mbl_nando_moura_caMwq9bsL0o/02_VERIFICACAO_FALAS_E_DADOS.md) | 8.3 | msgs/min, Z>3, Z-score | 3600s/23b | caMwq9bsL0o |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R151_flow_655_3_irmaos_petry_rescaldo_mbl_nando_moura_caMwq9bsL0o/03_ANALISE_PUBLICO_E_CHAT.md) | 17.9 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/23b | caMwq9bsL0o |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R151_flow_655_3_irmaos_petry_rescaldo_mbl_nando_moura_caMwq9bsL0o/README.md) | 5.0 | Z>3, rajada/burst | 3600s/23b | caMwq9bsL0o |
| [01_RELATORIO_CENTRAL.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R152_igor_expoe_bastidores_treta_mbl_nando_moura_bsa5kxoWFn4/01_RELATORIO_CENTRAL.md) | 11.4 | msgs/min, Z-score, rajada/burst, CIB | 3600s/22b | bsa5kxoWFn4 |
| [02_VERIFICACAO_FALAS_E_DADOS.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R152_igor_expoe_bastidores_treta_mbl_nando_moura_bsa5kxoWFn4/02_VERIFICACAO_FALAS_E_DADOS.md) | 11.7 | msgs/min, CIB | 3600s/22b | bsa5kxoWFn4 |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R152_igor_expoe_bastidores_treta_mbl_nando_moura_bsa5kxoWFn4/03_ANALISE_PUBLICO_E_CHAT.md) | 16.4 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/22b | bsa5kxoWFn4 |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R152_igor_expoe_bastidores_treta_mbl_nando_moura_bsa5kxoWFn4/README.md) | 5.8 | msgs/min, Z-score, rajada/burst, CIB | 3600s/22b | bsa5kxoWFn4 |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R155_arthur_petry_flow_cortes_censura_vorcaro_bigtech_SLppGkp-SN4/03_ANALISE_PUBLICO_E_CHAT.md) | 8.3 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/11b | SLppGkp-SN4 |
| [01_RELATORIO_CENTRAL.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R157_nando_moura_censura_coagindo_podcasts_mbl_flow_KG5ShYYrEus/01_RELATORIO_CENTRAL.md) | 11.4 | msgs/min, Z>3, rajada/burst, CIB | 3600s/22b | KG5ShYYrEus |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R157_nando_moura_censura_coagindo_podcasts_mbl_flow_KG5ShYYrEus/03_ANALISE_PUBLICO_E_CHAT.md) | 8.5 | msgs/min, Z>3, Z-score, rajada/burst | 3600s/22b | KG5ShYYrEus |
| [01_RELATORIO_CENTRAL.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R158_espectro_cinza_glenda_exposed_orlando_lima_gotica_mbl_DeXz10Vo_jk/01_RELATORIO_CENTRAL.md) | 12.4 | msgs/min, Z>3, rajada/burst, CIB | 3600s/16b | DeXz10Vo_jk |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R158_espectro_cinza_glenda_exposed_orlando_lima_gotica_mbl_DeXz10Vo_jk/03_ANALISE_PUBLICO_E_CHAT.md) | 8.3 | Z>3, Z-score, rajada/burst, CIB | 3600s/16b | DeXz10Vo_jk |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R158_espectro_cinza_glenda_exposed_orlando_lima_gotica_mbl_DeXz10Vo_jk/README.md) | 3.2 | Z-score, rajada/burst | 3600s/16b | DeXz10Vo_jk |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R159_gaiofato_podcasters_analisam_treta_nando_moura_mbl_g8Dhid1t3CM/03_ANALISE_PUBLICO_E_CHAT.md) | 10.2 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/19b | g8Dhid1t3CM |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R159_gaiofato_podcasters_analisam_treta_nando_moura_mbl_g8Dhid1t3CM/README.md) | 3.6 | rajada/burst, CIB | 3600s/19b | g8Dhid1t3CM |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R160_gotica_mabel_reage_exposed_glenda_varotto_legiao_ideias_K0tCM9067o0/03_ANALISE_PUBLICO_E_CHAT.md) | 12.1 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/19b | K0tCM9067o0 |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R160_gotica_mabel_reage_exposed_glenda_varotto_legiao_ideias_K0tCM9067o0/README.md) | 3.5 | msgs/min, Z-score, rajada/burst | 3600s/19b | K0tCM9067o0 |
| [01_RELATORIO_CENTRAL.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R161_3_irmaos_bastidores_nando_moura_A_VXJqMGy7w/01_RELATORIO_CENTRAL.md) | 9.9 | Z-score, rajada/burst | 3600s/19b | A_VXJqMGy7w |
| [02_VERIFICACAO_FALAS_E_DADOS.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R161_3_irmaos_bastidores_nando_moura_A_VXJqMGy7w/02_VERIFICACAO_FALAS_E_DADOS.md) | 14.0 | rajada/burst | 3600s/19b | A_VXJqMGy7w |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R161_3_irmaos_bastidores_nando_moura_A_VXJqMGy7w/03_ANALISE_PUBLICO_E_CHAT.md) | 9.1 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/19b | A_VXJqMGy7w |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R161_3_irmaos_bastidores_nando_moura_A_VXJqMGy7w/README.md) | 5.8 | rajada/burst | 3600s/19b | A_VXJqMGy7w |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R167_chief_responde_nando_moura_3_irmaos_tX4G6MFsAVE/03_ANALISE_PUBLICO_E_CHAT.md) | 9.1 | Z>3, Z-score, rajada/burst, CIB | 3600s/19b | tX4G6MFsAVE |
| [02_VERIFICACAO_FALAS_E_DADOS.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R168_zezo_anti_heroi_renan_santos_surta_censura_nando_moura_Ubom7CDwQbw/02_VERIFICACAO_FALAS_E_DADOS.md) | 15.2 | Z>3, CIB | 3600s/5b | Ubom7CDwQbw |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R168_zezo_anti_heroi_renan_santos_surta_censura_nando_moura_Ubom7CDwQbw/03_ANALISE_PUBLICO_E_CHAT.md) | 9.2 | Z>3, Z-score, rajada/burst, CIB | 3600s/5b | Ubom7CDwQbw |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R170_rods_nexo_algum_professor_de_ingles_que_vazou_as_convers_BDNg6OPRDdw/03_ANALISE_PUBLICO_E_CHAT.md) | 8.2 | Z>3, Z-score, rajada/burst, CIB | 3600s/9b | BDNg6OPRDdw |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R170_rods_nexo_algum_professor_de_ingles_que_vazou_as_convers_BDNg6OPRDdw/README.md) | 3.2 | Z-score, rajada/burst | 3600s/9b | BDNg6OPRDdw |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R171_news_adivinho_humilhou_bistecone_mas_descobriu_que_ele_VV0FHkwzvBE/03_ANALISE_PUBLICO_E_CHAT.md) | 8.3 | Z>3, Z-score, CIB | 3600s/8b | VV0FHkwzvBE |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R174_tv_coiote_novela_da_proibicao_das_bets_esta_longe__GD75FsA0Lvc/03_ANALISE_PUBLICO_E_CHAT.md) | 8.1 | Z>3, Z-score, rajada/burst, CIB | 3600s/12b | GD75FsA0Lvc |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R174_tv_coiote_novela_da_proibicao_das_bets_esta_longe__GD75FsA0Lvc/README.md) | 3.1 | Z-score, rajada/burst | 3600s/12b | GD75FsA0Lvc |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R175_edson_castro_oficial_a_verdade_sobre_o_fim_das_bets_no_brasil_nH9Cv10k7uU/03_ANALISE_PUBLICO_E_CHAT.md) | 7.8 | Z>3, Z-score, rajada/burst, CIB | 3600s/13b | nH9Cv10k7uU |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R175_edson_castro_oficial_a_verdade_sobre_o_fim_das_bets_no_brasil_nH9Cv10k7uU/README.md) | 3.1 | Z-score, rajada/burst | 3600s/13b | nH9Cv10k7uU |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R176_metropoles_apos_proibicao_das_bets_globo_se_movimen_HTwsyd7j-vM/03_ANALISE_PUBLICO_E_CHAT.md) | 8.0 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/11b | HTwsyd7j-vM |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R176_metropoles_apos_proibicao_das_bets_globo_se_movimen_HTwsyd7j-vM/README.md) | 3.2 | Z-score, rajada/burst | 3600s/11b | HTwsyd7j-vM |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R177_professor_dark_varios_influencers_estao_chorando_por_ca_BsScgufODiU/03_ANALISE_PUBLICO_E_CHAT.md) | 7.2 | Z>3, Z-score, rajada/burst, CIB | 3600s/12b | BsScgufODiU |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R177_professor_dark_varios_influencers_estao_chorando_por_ca_BsScgufODiU/README.md) | 3.2 | Z-score, rajada/burst | 3600s/12b | BsScgufODiU |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R179_o_povo_rico_melquiades_ouvido_na_cpi_das_bets_a_BkSdumwP3Xc/03_ANALISE_PUBLICO_E_CHAT.md) | 8.3 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/11b | BkSdumwP3Xc |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R179_o_povo_rico_melquiades_ouvido_na_cpi_das_bets_a_BkSdumwP3Xc/README.md) | 3.2 | Z-score, rajada/burst | 3600s/11b | BkSdumwP3Xc |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R180_talk_flow_novos_vazamentos_do_vorcaro_e_ainda_mais_rtn3C-UVnR0/03_ANALISE_PUBLICO_E_CHAT.md) | 6.9 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/15b | rtn3C-UVnR0 |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R180_talk_flow_novos_vazamentos_do_vorcaro_e_ainda_mais_rtn3C-UVnR0/README.md) | 3.1 | Z-score, rajada/burst | 3600s/15b | rtn3C-UVnR0 |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R181_codigos_da_prosperidade_zeze_quebra_o_silencio_e_expoe_a_verdade_CDGKw9JK5EA/03_ANALISE_PUBLICO_E_CHAT.md) | 7.0 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/34b | CDGKw9JK5EA |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R181_codigos_da_prosperidade_zeze_quebra_o_silencio_e_expoe_a_verdade_CDGKw9JK5EA/README.md) | 3.2 | Z-score, rajada/burst | 3600s/34b | CDGKw9JK5EA |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R183_arthur_petry_entrevistei_o_nando_moura_daMlcCXzDGI/03_ANALISE_PUBLICO_E_CHAT.md) | 12.3 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/16b | daMlcCXzDGI |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R183_arthur_petry_entrevistei_o_nando_moura_daMlcCXzDGI/README.md) | 3.1 | Z-score, rajada/burst | 3600s/16b | daMlcCXzDGI |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R184_lives_francisco_lula_proibiu_bets_marketing_IYR_0k6PFMk/03_ANALISE_PUBLICO_E_CHAT.md) | 9.2 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 3600s/14b | IYR_0k6PFMk |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R186_arthur_petry_nando_responde_exposed_mbl_TYTm0PVr3TQ/03_ANALISE_PUBLICO_E_CHAT.md) | 8.0 | Z>3, Z-score, rajada/burst, CIB | 3600s/11b | TYTm0PVr3TQ |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R187_meteoro_brasil_espectro_cinza_exposed_mbl_pxmIgiXxiHs/03_ANALISE_PUBLICO_E_CHAT.md) | 7.0 | Z>3, Z-score, rajada/burst, CIB | 3600s/17b | pxmIgiXxiHs |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R188_nando_moura_bomba_neonazista_financia_mbl_qXe_wPcpkg8/03_ANALISE_PUBLICO_E_CHAT.md) | 6.2 | Z-score, rajada/burst, CIB | 3600s/24b | qXe_wPcpkg8 |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R190_zezo_anti_heroi_live_trend_topic_nando_chief_destroem_mbl_jrASkbBOn2o/03_ANALISE_PUBLICO_E_CHAT.md) | 5.5 | Z>3, rajada/burst, CIB | 3600s/4b | jrASkbBOn2o |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R191_arthur_petry_nando_moura_explica_briga_danilo_gentili_vLF4QTuvrGo/03_ANALISE_PUBLICO_E_CHAT.md) | 5.5 | Z>3, rajada/burst, CIB | 3600s/21b | vLF4QTuvrGo |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R193_AUTO_tamir_felipe_arthur_petry_faz_a_melhor_an_lise_sobre_a_treta_en_kqzOm5wUSFo/03_ANALISE_PUBLICO_E_CHAT.md) | 3.9 | msgs/min, Z>3, Z-score, rajada/burst | 3600s/17b | kqzOm5wUSFo |
| [02_VERIFICACAO_FALAS_E_DADOS.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R193_irmaos_dias_podcast_nando_moura_irmaos_dias_podcast_282_tJ-TUSpBpe4/02_VERIFICACAO_FALAS_E_DADOS.md) | 138.5 | rajada/burst, CIB | 3600s/17b | tJ-TUSpBpe4 |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R193_irmaos_dias_podcast_nando_moura_irmaos_dias_podcast_282_tJ-TUSpBpe4/03_ANALISE_PUBLICO_E_CHAT.md) | 19.5 | Z>3, Z-score, rajada/burst, CIB | 3600s/17b | tJ-TUSpBpe4 |
| [01_RELATORIO_CENTRAL.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R193_tamir_felipe_react_petry_analise_treta_nando_vs_mbl_kqzOm5wUSFo/01_RELATORIO_CENTRAL.md) | 14.9 | msgs/min, Z-score | 3600s/17b | kqzOm5wUSFo |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R193_tamir_felipe_react_petry_analise_treta_nando_vs_mbl_kqzOm5wUSFo/03_ANALISE_PUBLICO_E_CHAT.md) | 5.5 | msgs/min, rajada/burst, CIB | 3600s/17b | kqzOm5wUSFo |
| [FORENSE_1qqsh4tamss.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_1qqsh4tamss.md) | 3.1 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 86400s/17b | 1qqsh4tamss |
| [FORENSE_6yO9iFj4M6A.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_6yO9iFj4M6A.md) | 3.0 | Z>3, rajada/burst, CIB | 86400s/7b | 6yO9iFj4M6A |
| [FORENSE_AwAh53iYe30.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_AwAh53iYe30.md) | 1.6 | Z>3, rajada/burst, CIB | 86400s/11b | AwAh53iYe30 |
| [FORENSE_BIrASod49XY.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_BIrASod49XY.md) | 4.0 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 86400s/6b | BIrASod49XY |
| [FORENSE_DVWu8dzKxnc.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_DVWu8dzKxnc.md) | 5.2 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 86400s/14b | DVWu8dzKxnc |
| [FORENSE_EPMZfAfcQQI.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_EPMZfAfcQQI.md) | 2.7 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 86400s/2b | EPMZfAfcQQI |
| [FORENSE_GMmzc7TklTE.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_GMmzc7TklTE.md) | 1.8 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 86400s/14b | GMmzc7TklTE |
| [FORENSE_LazhSGkq0do.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_LazhSGkq0do.md) | 1.4 | Z>3, rajada/burst, CIB | 86400s/9b | LazhSGkq0do |
| [FORENSE_OUMl-5qcBQk.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_OUMl-5qcBQk.md) | 3.3 | Z>3, rajada/burst, CIB | 86400s/2b | OUMl-5qcBQk |
| [FORENSE_PuETSRCWSS8.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_PuETSRCWSS8.md) | 2.8 | Z>3, rajada/burst, CIB | 86400s/6b | PuETSRCWSS8 |
| [FORENSE_R_rks4_zRhk.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_R_rks4_zRhk.md) | 4.2 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 86400s/4b | R_rks4_zRhk |
| [FORENSE_VJ6MP8FTcmY.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_VJ6MP8FTcmY.md) | 4.7 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 86400s/3b | VJ6MP8FTcmY |
| [FORENSE_VJAEdd40mW0.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_VJAEdd40mW0.md) | 4.6 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 86400s/5b, 86400s/5b | VJAEdd40mW0 |
| [FORENSE_WZnyg53Y9XA.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_WZnyg53Y9XA.md) | 2.7 | Z>3, rajada/burst, CIB | 86400s/3b | WZnyg53Y9XA |
| [FORENSE_dHrwqe5wFI4.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_dHrwqe5wFI4.md) | 3.5 | Z>3, rajada/burst, CIB | 86400s/4b | dHrwqe5wFI4 |
| [FORENSE_l9OvedoJ_Qk.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_l9OvedoJ_Qk.md) | 2.3 | Z>3, rajada/burst, CIB | 86400s/14b | l9OvedoJ_Qk |
| [FORENSE_r74wo0isTLE.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_r74wo0isTLE.md) | 2.9 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 86400s/3b | r74wo0isTLE |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R162_acao_horizontal_nando_humilhou_mbl_ao_vivo_OUMl-5qcBQk/03_ANALISE_PUBLICO_E_CHAT.md) | 8.0 | Z-score, rajada/burst, CIB | 86400s/2b | OUMl-5qcBQk |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R162_acao_horizontal_nando_humilhou_mbl_ao_vivo_OUMl-5qcBQk/README.md) | 5.9 | rajada/burst | 86400s/2b | OUMl-5qcBQk |
| [01_RELATORIO_CENTRAL.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R163_sobreviva_ao_brasil_missao_mbl_partido_nazista_VJ6MP8FTcmY/01_RELATORIO_CENTRAL.md) | 13.2 | rajada/burst, CIB | 86400s/3b | VJ6MP8FTcmY |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R163_sobreviva_ao_brasil_missao_mbl_partido_nazista_VJ6MP8FTcmY/03_ANALISE_PUBLICO_E_CHAT.md) | 9.0 | msgs/min, Z-score, rajada/burst, CIB | 86400s/3b | VJ6MP8FTcmY |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R163_sobreviva_ao_brasil_missao_mbl_partido_nazista_VJ6MP8FTcmY/README.md) | 5.9 | rajada/burst, CIB | 86400s/3b | VJ6MP8FTcmY |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R166_desculpa_qualquer_coisa_072_meritocracia_jaccuse_mbl_EPMZfAfcQQI/03_ANALISE_PUBLICO_E_CHAT.md) | 7.1 | Z>3, Z-score, rajada/burst, CIB | 86400s/2b | EPMZfAfcQQI |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R173_zezo_o_anti_heroi_zangado_responde_arthur_do_val_apos_ataq_dHrwqe5wFI4/03_ANALISE_PUBLICO_E_CHAT.md) | 9.3 | Z-score, rajada/burst, CIB | 86400s/4b | dHrwqe5wFI4 |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R178_tv_coiote_lula_pode_proibir_as_bets_essa_semana_WZnyg53Y9XA/README.md) | 3.1 | Z-score, rajada/burst | 86400s/3b | WZnyg53Y9XA |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R182_ta_gravando_pegadinha_da_pesquisa_eleitoral_quase_ap_BIrASod49XY/03_ANALISE_PUBLICO_E_CHAT.md) | 8.1 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 86400s/6b | BIrASod49XY |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R182_ta_gravando_pegadinha_da_pesquisa_eleitoral_quase_ap_BIrASod49XY/README.md) | 3.2 | Z-score, rajada/burst | 86400s/6b | BIrASod49XY |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R185_historia_cabeluda_gaiofato_conexao_mbl_nova_direita_R_rks4_zRhk/03_ANALISE_PUBLICO_E_CHAT.md) | 13.8 | Z>3, Z-score, rajada/burst, CIB | 86400s/4b | R_rks4_zRhk |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R192_arthur_petry_podcast_mamae_falei_defende_nando_moura_DVWu8dzKxnc/03_ANALISE_PUBLICO_E_CHAT.md) | 8.6 | Z-score, rajada/burst, CIB | 86400s/14b | DVWu8dzKxnc |
| [144_analise_podcast_3_irmaos_nando_moura_maior_inimigo_da_missao_revelacoes_ao_vivo_ZzSDfwQ6nio.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/144_analise_podcast_3_irmaos_nando_moura_maior_inimigo_da_missao_revelacoes_ao_vivo_ZzSDfwQ6nio.md) | 39.1 | Z>3, Z-score, rajada/burst, CIB | 60s/15b, 60s/1b | ZzSDfwQ6nio |
| [FORENSE_ZzSDfwQ6nio.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_ZzSDfwQ6nio.md) | 4.2 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 60s/15b, 60s/1b | ZzSDfwQ6nio |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R144_podcast_3_irmaos_nando_moura_ZzSDfwQ6nio/03_ANALISE_PUBLICO_E_CHAT.md) | 26.7 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 60s/15b, 60s/1b | ZzSDfwQ6nio |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R165_desce_a_letra_ameaca_morte_clube_leitura_cruzeiro_-wYzwjaERlI/03_ANALISE_PUBLICO_E_CHAT.md) | 5.8 | Z-score, rajada/burst, CIB | 60s/19b | -wYzwjaERlI |
| [FORENSE_Pe5vcVZNEr8.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_Pe5vcVZNEr8.md) | 1.9 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 60s/20b | Pe5vcVZNEr8 |
| [FORENSE_e4L2JZ2IiJ8.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_e4L2JZ2IiJ8.md) | 2.3 | Z>3, rajada/burst, CIB | 60s/20b | e4L2JZ2IiJ8 |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R156_iza_lourenca_psol_atentado_bomba_bh_meteoro_Pe5vcVZNEr8/03_ANALISE_PUBLICO_E_CHAT.md) | 6.9 | Z>3, Z-score, rajada/burst, CIB | 60s/20b | Pe5vcVZNEr8 |
| [README.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R156_iza_lourenca_psol_atentado_bomba_bh_meteoro_Pe5vcVZNEr8/README.md) | 3.2 | Z-score, rajada/burst | 60s/20b | Pe5vcVZNEr8 |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R189_zezo_anti_heroi_wagner_tragicomico_bigodismo_mbl_e4L2JZ2IiJ8/03_ANALISE_PUBLICO_E_CHAT.md) | 5.9 | Z>3, rajada/burst, CIB | 60s/20b | e4L2JZ2IiJ8 |
| [FORENSE_06d1PIH8sHo.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_06d1PIH8sHo.md) | 2.5 | msgs/min, Z>3, Z-score, rajada/burst, CIB | 60s/21b | 06d1PIH8sHo |
| [FORENSE__zaKGYHfn5Y.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE__zaKGYHfn5Y.md) | 1.7 | Z>3, rajada/burst, CIB | 60s/25b | _zaKGYHfn5Y |
| [FORENSE_oGK5E24zTbI.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_oGK5E24zTbI.md) | 2.5 | Z>3, rajada/burst, CIB | 60s/29b | oGK5E24zTbI |
| [FORENSE_NbAQp0tEBLI.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/FORENSE_NbAQp0tEBLI.md) | 1.8 | Z>3, rajada/burst, CIB | 60s/8b | NbAQp0tEBLI |
| [03_ANALISE_PUBLICO_E_CHAT.md](file:///C:/Users/Henrique/Documents/Observatório/relatorios/R172_altos_cortes_madeleine_lacksko_da_apavoro_no_eng_leo_NbAQp0tEBLI/03_ANALISE_PUBLICO_E_CHAT.md) | 8.3 | Z>3, CIB | 60s/8b | NbAQp0tEBLI |

## 3. Bases inventariadas

| Base | Itens | c/ ts | Resolução | Buckets | %hora | %dia | Cadência |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| dados/comments/comentarios_EdB-F7fRTPk.json | 217 | 217 | 60s | 30 | 79.7% | 0.0% | ✅ |
| dados/comments/comentarios_xLMeg_zyWnY.json | 103 | 103 | 60s | 41 | 24.3% | 0.0% | ✅ |
| dados/comments/comments_0c2ksHw1gzI.json | 285 | 285 | 60s | 33 | 86.0% | 0.0% | ✅ |
| dados/comments/comments_0xT0V6RxCMM.json | 268 | 268 | 60s | 45 | 80.2% | 0.0% | ✅ |
| dados/comments/comments_1vtLtgWD0AM.json | 2,607 | 2,607 | 60s | 60 | 67.9% | 0.0% | ✅ |
| dados/comments/comments_3MIJfZ9HlxI.json | 338 | 338 | 60s | 36 | 89.9% | 0.0% | ✅ |
| dados/comments/comments_5ly8A2GWtEQ.json | 89 | 89 | 60s | 45 | 2.2% | 0.0% | ✅ |
| dados/comments/comments_8BUTQazHVZg.json | 587 | 587 | 60s | 59 | 6.6% | 0.0% | ✅ |
| dados/comments/comments_8aHr3I91XVU.json | 2,000 | 2,000 | 60s | 65 | 81.6% | 0.0% | ✅ |
| dados/comments/comments_CfpvZHqWZRg.json | 600 | 600 | 60s | 57 | 73.0% | 0.0% | ✅ |
| dados/comments/comments_ClZuwhtZn30.json | 97 | 97 | 60s | 39 | 45.4% | 0.0% | ✅ |
| dados/comments/comments_HaEuxQ9Pc9Q.json | 86 | 86 | 60s | 34 | 2.3% | 0.0% | ✅ |
| dados/comments/comments_I1ln6oNkE-4.json | 614 | 614 | 60s | 59 | 54.6% | 0.0% | ✅ |
| dados/comments/comments_JgR_yyFlbWk.json | 65 | 65 | 60s | 31 | 35.4% | 0.0% | ✅ |
| dados/comments/comments_LIQAdN4d8cA.json | 322 | 322 | 60s | 54 | 0.0% | 0.0% | ✅ |
| dados/comments/comments_Ou2__2hbW5I.json | 85 | 85 | 60s | 42 | 18.8% | 0.0% | ✅ |
| dados/comments/comments_SLnkstps8gI.json | 444 | 444 | 60s | 45 | 79.7% | 0.0% | ✅ |
| dados/comments/comments_SpezLU7MyhU.json | 958 | 958 | 60s | 60 | 54.4% | 0.0% | ✅ |
| dados/comments/comments_b8n_QVhHrRE.json | 131 | 131 | 60s | 40 | 51.1% | 0.0% | ✅ |
| dados/comments/comments_bPG2lqqjRnk.json | 643 | 643 | 60s | 56 | 85.8% | 0.0% | ✅ |
| dados/comments/comments_d-ASFde0J8Q.json | 243 | 243 | 60s | 37 | 81.9% | 0.0% | ✅ |
| dados/comments/comments_knDGap66K0U.json | 77 | 77 | 60s | 36 | 0.0% | 0.0% | ✅ |
| dados/comments/comments_xeCOf3kehA8.json | 848 | 848 | 60s | 59 | 71.3% | 0.0% | ✅ |
| dados/comments/comments_yrpXdKSxnks.json | 100 | 100 | 60s | 35 | 62.0% | 0.0% | ✅ |
| dados/comments/comments_zBK3_c-uye4.json | 167 | 167 | 60s | 34 | 70.7% | 0.0% | ✅ |
| dados/live/live_chat_2w3ow8x7q_s.json | 581 | 581 | 60s | 33 | 0.0% | 0.0% | ✅ |
| dados/live/live_chat_2w3ow8x7q_s_stream.jsonl | 939 | 939 | 60s | 51 | 0.0% | 0.0% | ✅ |
| dados/live/live_chat_7y65rmyamkc.json | 265 | 265 | 60s | 37 | 0.0% | 0.0% | ✅ |
| dados/live/live_chat_CkWK3xYDI4Y_stream.jsonl | 28,664 | 28,664 | 60s | 117 | 0.0% | 0.0% | ✅ |
| dados/live/live_chat_OeASZqFjr5w.json | 83 | 83 | 60s | 40 | 1.2% | 0.0% | ✅ |
| dados/live/live_chat_gyEESYKtUA8.json | 68 | 68 | 60s | 45 | 0.0% | 0.0% | ✅ |
| dados/live/live_chat_hSUhWdeok-g_stream.jsonl | 1,840 | 1,840 | 60s | 63 | 0.0% | 0.0% | ✅ |
| dados/live/live_chat_v4BU8t1KbZI_stream.jsonl | 15,733 | 15,733 | 60s | 139 | 0.0% | 0.0% | ✅ |
| dados/comments/Z4G2iIN_aCo.info.json | 100 | 100 | 86400s | 6 | 98.0% | 90.0% | 🟥 |
| dados/comments/comments_1qqsh4tamss.json | 1,260 | 1,260 | 86400s | 17 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_6yO9iFj4M6A.json | 662 | 662 | 86400s | 7 | 99.8% | 98.0% | 🟥 |
| dados/comments/comments_8Df7YH6ySl8.json | 464 | 464 | 86400s | 2 | 100.0% | 98.9% | 🟥 |
| dados/comments/comments_9lfTI1DVPqA.json | 376 | 376 | 86400s | 5 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_9wfZbG2kEa4.json | 89 | 89 | 86400s | 3 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_AVRQqdOb6xs.json | 100 | 100 | 86400s | 9 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_AwAh53iYe30.json | 636 | 636 | 86400s | 11 | 100.0% | 99.5% | 🟥 |
| dados/comments/comments_BIrASod49XY.json | 1,690 | 1,690 | 86400s | 6 | 99.9% | 96.0% | 🟥 |
| dados/comments/comments_CJE5P5m5alI.json | 370 | 370 | 86400s | 12 | 100.0% | 97.6% | 🟥 |
| dados/comments/comments_D-nW5QPgRwo.info.json | 80 | 80 | 86400s | 11 | 100.0% | 92.5% | 🟥 |
| dados/comments/comments_DVWu8dzKxnc.json | 10,438 | 10,438 | 86400s | 14 | 100.0% | 99.3% | 🟥 |
| dados/comments/comments_EPMZfAfcQQI.json | 285 | 285 | 86400s | 2 | 99.3% | 95.4% | 🟥 |
| dados/comments/comments_GMmzc7TklTE.json | 1,225 | 1,225 | 86400s | 14 | 100.0% | 99.3% | 🟥 |
| dados/comments/comments_H_--DBSAfsc.json | 245 | 245 | 86400s | 1 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_HcrpKp9QBaU.json | 78 | 78 | 86400s | 4 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_Hv2TY27C-H0.json | 1,000 | 1,000 | 86400s | 2 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_L9d-mTy-hGY.json | 12 | 12 | 86400s | 4 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_LazhSGkq0do.json | 1,280 | 1,280 | 86400s | 9 | 100.0% | 91.3% | 🟥 |
| dados/comments/comments_NpnuKy78ZxM.json | 300 | 300 | 86400s | 15 | 100.0% | 99.0% | 🟥 |
| dados/comments/comments_OUMl-5qcBQk.json | 224 | 224 | 86400s | 2 | 100.0% | 95.5% | 🟥 |
| dados/comments/comments_PuETSRCWSS8.json | 1,581 | 1,581 | 86400s | 6 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_R_rks4_zRhk.json | 414 | 414 | 86400s | 4 | 100.0% | 94.9% | 🟥 |
| dados/comments/comments_SSsMS7cVZAQ.json | 83 | 83 | 86400s | 1 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_VJ6MP8FTcmY.json | 2,300 | 2,300 | 86400s | 3 | 99.9% | 96.0% | 🟥 |
| dados/comments/comments_VJAEdd40mW0.json | 1,046 | 1,046 | 86400s | 5 | 100.0% | 99.0% | 🟥 |
| dados/comments/comments_VJAEdd40mW0.snapshot-20261004.json | 1,047 | 1,047 | 86400s | 5 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_WQ00VhT5P3k.json | 500 | 500 | 86400s | 11 | 99.8% | 91.4% | 🟥 |
| dados/comments/comments_WZnyg53Y9XA.json | 277 | 277 | 86400s | 3 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_X9sgw1N7HOM.json | 354 | 354 | 86400s | 7 | 100.0% | 97.2% | 🟥 |
| dados/comments/comments_YvrH6AMoNh8.json | 273 | 273 | 86400s | 12 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments__4YykST2LXE.json | 136 | 136 | 86400s | 2 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_bwMZ4oyO4l0.info.json | 12 | 12 | 86400s | 1 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_dEQNAqrVTWw.json | 1 | 1 | 86400s | 1 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_dHrwqe5wFI4.json | 223 | 223 | 86400s | 4 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_dsYEtOfOxcQ.json | 300 | 300 | 86400s | 10 | 100.0% | 98.0% | 🟥 |
| dados/comments/comments_eQxBSOgG91Y.json | 92 | 92 | 86400s | 1 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_f9Y8bV9on2Y.json | 344 | 344 | 86400s | 3 | 99.7% | 90.4% | 🟥 |
| dados/comments/comments_fCayZzsMCTo.info.json | 80 | 80 | 86400s | 3 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_hovWtgy0v8U.json | 100 | 100 | 86400s | 10 | 100.0% | 96.0% | 🟥 |
| dados/comments/comments_l9OvedoJ_Qk.json | 3,131 | 3,131 | 86400s | 14 | 100.0% | 99.3% | 🟥 |
| dados/comments/comments_lkUBJspfHIk.info.json | 80 | 80 | 86400s | 9 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_m38V4JKK2J0.json | 334 | 334 | 86400s | 8 | 99.7% | 97.3% | 🟥 |
| dados/comments/comments_oBKXoVrgvbQ.json | 169 | 169 | 86400s | 7 | 100.0% | 97.6% | 🟥 |
| dados/comments/comments_p6iyHe-Xsy0.json | 43 | 43 | 86400s | 1 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_pNr9KiVBl0U.json | 116 | 116 | 86400s | 3 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_qwJr0Mw0a4g.json | 108 | 108 | 86400s | 2 | 100.0% | 97.2% | 🟥 |
| dados/comments/comments_r74wo0isTLE.json | 4,101 | 4,101 | 86400s | 3 | 99.9% | 98.2% | 🟥 |
| dados/comments/comments_s5jDj7QrDPM.json | 132 | 132 | 86400s | 2 | 100.0% | 100.0% | 🟥 |
| dados/comments/comments_yqgRnYoWj4k.json | 300 | 300 | 86400s | 10 | 99.7% | 96.0% | 🟥 |
| dados/comments/nRN-qWWjLVA.info.json | 100 | 100 | 86400s | 4 | 100.0% | 100.0% | 🟥 |
| dados/comments/comentarios_AAneN5P-RiQ.json | 46 | 46 | 3600s | 12 | 97.8% | 6.5% | 🟥 |
| dados/comments/comentarios_CkWK3xYDI4Y.json | 2,469 | 2,469 | 3600s | 6 | 94.7% | 0.0% | 🟥 |
| dados/comments/comentarios_wMEXIkViOVY.json | 2,117 | 2,117 | 3600s | 8 | 96.1% | 0.0% | 🟥 |
| dados/comments/comments_-zR5rsgTLxc.json | 341 | 341 | 3600s | 17 | 99.1% | 7.0% | 🟥 |
| dados/comments/comments_0g1GmDmGuiA.json | 676 | 676 | 3600s | 24 | 97.0% | 2.8% | 🟥 |
| dados/comments/comments_2KaHBPuV-8o.json | 160 | 160 | 3600s | 13 | 100.0% | 83.8% | 🟥 |
| dados/comments/comments_3-4z1aH-APg.json | 346 | 346 | 3600s | 21 | 99.4% | 2.3% | 🟥 |
| dados/comments/comments_4XmfGM6tg-E.json | 77 | 77 | 3600s | 9 | 93.5% | 0.0% | 🟥 |
| dados/comments/comments_4yI5MJ3wYvc.json | 297 | 297 | 3600s | 22 | 99.7% | 78.1% | 🟥 |
| dados/comments/comments_5USulAKYgoE.info.json | 69 | 69 | 3600s | 10 | 97.1% | 75.4% | 🟥 |
| dados/comments/comments_5fVkVOm9F04.json | 55 | 55 | 3600s | 8 | 100.0% | 80.0% | 🟥 |
| dados/comments/comments_5npst7krWjg.json | 44 | 44 | 3600s | 11 | 97.7% | 2.3% | 🟥 |
| dados/comments/comments_6kndYHBjSuI.json | 348 | 348 | 3600s | 19 | 100.0% | 14.7% | 🟥 |
| dados/comments/comments_7UbuEMe9MWY.json | 130 | 130 | 3600s | 20 | 100.0% | 36.9% | 🟥 |
| dados/comments/comments_7eJmRAMBkUA.json | 300 | 300 | 3600s | 17 | 97.3% | 7.0% | 🟥 |
| dados/comments/comments_87mJ2oP_vjY.json | 143 | 143 | 3600s | 6 | 99.3% | 25.9% | 🟥 |
| dados/comments/comments_8Zue--AUJx8.info.json | 80 | 80 | 3600s | 16 | 100.0% | 70.0% | 🟥 |
| dados/comments/comments_A-d-eJA_tIw.json | 1,000 | 1,000 | 3600s | 11 | 92.5% | 0.0% | 🟥 |
| dados/comments/comments_A_VXJqMGy7w.json | 750 | 750 | 3600s | 19 | 96.3% | 8.5% | 🟥 |
| dados/comments/comments_AgS4uta9mNk.info.json | 4 | 4 | 3600s | 3 | 100.0% | 75.0% | 🟥 |
| dados/comments/comments_BDNg6OPRDdw.json | 106 | 106 | 3600s | 9 | 90.6% | 0.0% | 🟥 |
| dados/comments/comments_BZ6XkX5JPgQ.json | 571 | 571 | 3600s | 19 | 100.0% | 89.8% | 🟥 |
| dados/comments/comments_BkSdumwP3Xc.json | 609 | 609 | 3600s | 11 | 100.0% | 4.8% | 🟥 |
| dados/comments/comments_BsScgufODiU.json | 187 | 187 | 3600s | 12 | 99.5% | 8.6% | 🟥 |
| dados/comments/comments_CDGKw9JK5EA.json | 381 | 381 | 3600s | 34 | 100.0% | 85.0% | 🟥 |
| dados/comments/comments_CkWK3xYDI4Y.json | 6,325 | 6,325 | 3600s | 7 | 95.4% | 0.0% | 🟥 |
| dados/comments/comments_DBc68IpXt5U.json | 1,075 | 1,075 | 3600s | 24 | 99.3% | 81.8% | 🟥 |
| dados/comments/comments_DeXz10Vo_jk.json | 257 | 257 | 3600s | 16 | 98.8% | 2.7% | 🟥 |
| dados/comments/comments_DsiaJDZp7-0.json | 17 | 17 | 3600s | 5 | 100.0% | 11.8% | 🟥 |
| dados/comments/comments_EV7Dv5KQxXc.json | 45 | 45 | 3600s | 15 | 100.0% | 6.7% | 🟥 |
| dados/comments/comments_EYgivaCOA3U.json | 2 | 2 | 3600s | 1 | 100.0% | 0.0% | 🟥 |
| dados/comments/comments_F6_iyxdrXp8.json | 200 | 200 | 3600s | 15 | 99.5% | 4.0% | 🟥 |
| dados/comments/comments_FeYzVWwvuH8.json | 214 | 214 | 3600s | 16 | 99.5% | 88.3% | 🟥 |
| dados/comments/comments_Fo9gNo2Rw1E.json | 78 | 78 | 3600s | 6 | 97.4% | 0.0% | 🟥 |
| dados/comments/comments_GD75FsA0Lvc.json | 155 | 155 | 3600s | 12 | 100.0% | 6.5% | 🟥 |
| dados/comments/comments_HN24_Nh2drU.json | 100 | 100 | 3600s | 9 | 99.0% | 32.0% | 🟥 |
| dados/comments/comments_HTwsyd7j-vM.json | 1,441 | 1,441 | 3600s | 11 | 99.7% | 2.6% | 🟥 |
| dados/comments/comments_HZNYkvYmZsM.json | 1 | 1 | 3600s | 1 | 100.0% | 0.0% | 🟥 |
| dados/comments/comments_IYR_0k6PFMk.json | 86 | 86 | 3600s | 14 | 100.0% | 1.2% | 🟥 |
| dados/comments/comments_IipV1zTG84Y.json | 74 | 74 | 3600s | 13 | 93.2% | 0.0% | 🟥 |
| dados/comments/comments_K0tCM9067o0.json | 452 | 452 | 3600s | 19 | 99.8% | 80.8% | 🟥 |
| dados/comments/comments_KG5ShYYrEus.json | 1,317 | 1,317 | 3600s | 22 | 99.6% | 2.1% | 🟥 |
| dados/comments/comments_KZCTkfB5Hfo.json | 134 | 134 | 3600s | 14 | 100.0% | 1.5% | 🟥 |
| dados/comments/comments_LFw1ImzQ7iQ.json | 30 | 30 | 3600s | 7 | 93.3% | 10.0% | 🟥 |
| dados/comments/comments_MIXBfjerL7M.json | 311 | 311 | 3600s | 15 | 99.4% | 7.4% | 🟥 |
| dados/comments/comments_ND-f7T-Qfx4.json | 100 | 100 | 3600s | 16 | 96.0% | 8.0% | 🟥 |
| dados/comments/comments_NMbahTBDsok.json | 628 | 628 | 3600s | 22 | 94.1% | 6.1% | 🟥 |
| dados/comments/comments_NWMlhu70Emc.json | 25 | 25 | 3600s | 6 | 100.0% | 0.0% | 🟥 |
| dados/comments/comments_O8uJlw0FalM.info.json | 80 | 80 | 3600s | 13 | 98.8% | 81.2% | 🟥 |
| dados/comments/comments_P8GsBgAqUpo.json | 50 | 50 | 3600s | 8 | 96.0% | 6.0% | 🟥 |
| dados/comments/comments_P8lshTiMVx4.json | 444 | 444 | 3600s | 16 | 100.0% | 89.0% | 🟥 |
| dados/comments/comments_P_La52hPKus.json | 49 | 49 | 3600s | 9 | 95.9% | 0.0% | 🟥 |
| dados/comments/comments_Q1tGpiFd1L0.info.json | 51 | 51 | 3600s | 11 | 98.0% | 2.0% | 🟥 |
| dados/comments/comments_QG5xInzrf30.json | 285 | 285 | 3600s | 23 | 100.0% | 76.5% | 🟥 |
| dados/comments/comments_R3rsLa1MSCU.json | 242 | 242 | 3600s | 13 | 96.7% | 0.0% | 🟥 |
| dados/comments/comments_Rc_LowL6hJQ.json | 168 | 168 | 3600s | 12 | 100.0% | 6.5% | 🟥 |
| dados/comments/comments_SHFgfg-jPyE.json | 34 | 34 | 3600s | 5 | 100.0% | 0.0% | 🟥 |
| dados/comments/comments_SLppGkp-SN4.json | 34 | 34 | 3600s | 11 | 100.0% | 0.0% | 🟥 |
| dados/comments/comments_SP0ukFrml5Q.json | 246 | 246 | 3600s | 7 | 99.2% | 23.2% | 🟥 |
| dados/comments/comments_SZoH23A1Etg.info.json | 68 | 68 | 3600s | 9 | 100.0% | 79.4% | 🟥 |
| dados/comments/comments_TYTm0PVr3TQ.json | 233 | 233 | 3600s | 11 | 96.6% | 21.0% | 🟥 |
| dados/comments/comments_Tm4wl1w0ub0.json | 38 | 38 | 3600s | 14 | 100.0% | 15.8% | 🟥 |
| dados/comments/comments_Ubom7CDwQbw.json | 125 | 125 | 3600s | 5 | 92.0% | 0.0% | 🟥 |
| dados/comments/comments_UppCIubku_c.json | 300 | 300 | 3600s | 15 | 100.0% | 88.7% | 🟥 |
| dados/comments/comments_VPm4tntyrvE.json | 89 | 89 | 3600s | 5 | 91.0% | 0.0% | 🟥 |
| dados/comments/comments_VV0FHkwzvBE.json | 405 | 405 | 3600s | 8 | 94.3% | 17.3% | 🟥 |
| dados/comments/comments_VjQd56HOuLA.json | 98 | 98 | 3600s | 9 | 100.0% | 82.7% | 🟥 |
| dados/comments/comments_WDlpNgXd34Q.json | 18 | 18 | 3600s | 7 | 100.0% | 5.6% | 🟥 |
| dados/comments/comments_WHFYp63azEA.json | 80 | 80 | 3600s | 11 | 98.8% | 70.0% | 🟥 |
| dados/comments/comments_YKnQkpdemfE.json | 100 | 100 | 3600s | 12 | 98.0% | 4.0% | 🟥 |
| dados/comments/comments_YbAfT7-pc4w.json | 18 | 18 | 3600s | 7 | 100.0% | 0.0% | 🟥 |
| dados/comments/comments_Yd79Z_jIE7c.json | 41 | 41 | 3600s | 5 | 95.1% | 0.0% | 🟥 |
| dados/comments/comments_YyiAjxpGIew.info.json | 80 | 80 | 3600s | 10 | 97.5% | 15.0% | 🟥 |
| dados/comments/comments_Zunc_Wufn4Q.json | 908 | 908 | 3600s | 6 | 92.0% | 12.6% | 🟥 |
| dados/comments/comments__aBPb26GIoY.json | 116 | 116 | 3600s | 19 | 99.1% | 57.8% | 🟥 |
| dados/comments/comments__hqQtO8w9Gw.info.json | 49 | 49 | 3600s | 12 | 100.0% | 77.6% | 🟥 |
| dados/comments/comments_bLREO0ZE4Y4.json | 44 | 44 | 3600s | 9 | 100.0% | 4.5% | 🟥 |
| dados/comments/comments_bNmq1cKiZKY.json | 100 | 100 | 3600s | 7 | 99.0% | 23.0% | 🟥 |
| dados/comments/comments_bU27Bw6bYE8.json | 94 | 94 | 3600s | 11 | 100.0% | 87.2% | 🟥 |
| dados/comments/comments_bsa5kxoWFn4.json | 5,152 | 5,152 | 3600s | 22 | 99.9% | 77.6% | 🟥 |
| dados/comments/comments_caMwq9bsL0o.json | 882 | 882 | 3600s | 23 | 99.3% | 59.3% | 🟥 |
| dados/comments/comments_daMlcCXzDGI.json | 5,767 | 5,767 | 3600s | 16 | 99.1% | 5.3% | 🟥 |
| dados/comments/comments_dk09WAn0JMw.json | 9 | 9 | 3600s | 6 | 100.0% | 0.0% | 🟥 |
| dados/comments/comments_dlxlD4Lpkeg.json | 377 | 377 | 3600s | 12 | 98.7% | 12.2% | 🟥 |
| dados/comments/comments_eqSDzDfQbX0.json | 202 | 202 | 3600s | 15 | 100.0% | 84.2% | 🟥 |
| dados/comments/comments_fOV6NkXm_5c.json | 773 | 773 | 3600s | 5 | 99.4% | 0.0% | 🟥 |
| dados/comments/comments_fusqZHLhudE.json | 259 | 259 | 3600s | 11 | 98.5% | 13.5% | 🟥 |
| dados/comments/comments_g8Dhid1t3CM.json | 289 | 289 | 3600s | 19 | 99.7% | 5.2% | 🟥 |
| dados/comments/comments_ghSt5WdCW70.json | 1,107 | 1,107 | 3600s | 23 | 99.9% | 82.5% | 🟥 |
| dados/comments/comments_h3HXPMa4ZHQ.json | 200 | 200 | 3600s | 20 | 99.5% | 77.5% | 🟥 |
| dados/comments/comments_hSUhWdeok-g.json | 388 | 388 | 3600s | 15 | 96.1% | 33.2% | 🟥 |
| dados/comments/comments_izabRWPVhPs.json | 1 | 1 | 3600s | 1 | 100.0% | 0.0% | 🟥 |
| dados/comments/comments_jrASkbBOn2o.json | 6 | 6 | 3600s | 4 | 100.0% | 0.0% | 🟥 |
| dados/comments/comments_kqzOm5wUSFo.json | 93 | 93 | 3600s | 17 | 98.9% | 46.2% | 🟥 |
| dados/comments/comments_l7SVyEUr3Pc.json | 188 | 188 | 3600s | 15 | 100.0% | 4.3% | 🟥 |
| dados/comments/comments_leU5higAQbc.json | 2,273 | 2,273 | 3600s | 6 | 92.5% | 0.0% | 🟥 |
| dados/comments/comments_lmqQ_MvErmE.json | 1,000 | 1,000 | 3600s | 23 | 94.1% | 0.2% | 🟥 |
| dados/comments/comments_nH9Cv10k7uU.json | 850 | 850 | 3600s | 13 | 99.5% | 6.0% | 🟥 |
| dados/comments/comments_o7q-_Kz9qts.json | 67 | 67 | 3600s | 16 | 100.0% | 6.0% | 🟥 |
| dados/comments/comments_o_FYJokqtrg.json | 648 | 648 | 3600s | 4 | 95.2% | 0.0% | 🟥 |
| dados/comments/comments_pJ0w-A75XUA.info.json | 80 | 80 | 3600s | 15 | 100.0% | 57.5% | 🟥 |
| dados/comments/comments_pbdSJ0hPDKs.json | 49 | 49 | 3600s | 10 | 98.0% | 38.8% | 🟥 |
| dados/comments/comments_pf0AmfacBQg.json | 315 | 315 | 3600s | 16 | 99.4% | 4.8% | 🟥 |
| dados/comments/comments_pxmIgiXxiHs.json | 138 | 138 | 3600s | 17 | 100.0% | 10.9% | 🟥 |
| dados/comments/comments_qXe_wPcpkg8.json | 2,111 | 2,111 | 3600s | 24 | 99.9% | 79.6% | 🟥 |
| dados/comments/comments_qYdHHkZ54go.json | 670 | 670 | 3600s | 19 | 99.6% | 86.9% | 🟥 |
| dados/comments/comments_rtn3C-UVnR0.json | 84 | 84 | 3600s | 15 | 100.0% | 66.7% | 🟥 |
| dados/comments/comments_sRPwLxU0mug.json | 159 | 159 | 3600s | 24 | 98.7% | 28.3% | 🟥 |
| dados/comments/comments_seXipZNpjbg.json | 35 | 35 | 3600s | 20 | 94.3% | 14.3% | 🟥 |
| dados/comments/comments_snjkrNF-aIU.json | 3,462 | 3,462 | 3600s | 15 | 95.4% | 0.0% | 🟥 |
| dados/comments/comments_tJ-TUSpBpe4.json | 646 | 646 | 3600s | 17 | 96.6% | 0.0% | 🟥 |
| dados/comments/comments_tX4G6MFsAVE.json | 377 | 377 | 3600s | 19 | 96.8% | 4.0% | 🟥 |
| dados/comments/comments_v4BU8t1KbZI.json | 1,990 | 1,990 | 3600s | 22 | 98.7% | 3.9% | 🟥 |
| dados/comments/comments_vLF4QTuvrGo.json | 235 | 235 | 3600s | 21 | 98.7% | 13.2% | 🟥 |
| dados/comments/comments_vObAqKYUqDs.json | 100 | 100 | 3600s | 19 | 100.0% | 36.0% | 🟥 |
| dados/comments/comments_wMEXIkViOVY.json | 2,117 | 2,117 | 3600s | 8 | 96.1% | 0.0% | 🟥 |
| dados/comments/comments_wbzUL2EkgOU.json | 7 | 7 | 3600s | 6 | 100.0% | 0.0% | 🟥 |
| dados/comments/comments_zdyGHpePJ4E.json | 42 | 42 | 3600s | 14 | 95.2% | 7.1% | 🟥 |
| dados/comments/comments_zuWcADtTsAQ.json | 2,229 | 2,229 | 3600s | 12 | 99.9% | 2.1% | 🟥 |
| dados/comments/_ub1PxpZuYE.info.json | 86 | 86 | 60s | 16 | 82.6% | 0.0% | 🟥 |
| dados/comments/comentarios_Sc3AK5LDjbw.json | 25 | 25 | 60s | 10 | 60.0% | 0.0% | 🟥 |
| dados/comments/comments_-wYzwjaERlI.json | 66 | 66 | 60s | 19 | 87.9% | 12.1% | 🟥 |
| dados/comments/comments_06d1PIH8sHo.json | 51 | 51 | 60s | 21 | 47.1% | 0.0% | 🟥 |
| dados/comments/comments_2pPdiK7Cu0E.json | 100 | 100 | 60s | 14 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_2w3ow8x7q_s.json | 3,666 | 16 | 60s | 8 | 81.2% | 6.2% | 🟥 |
| dados/comments/comments_35EvzgjYu3g.json | 35 | 35 | 60s | 9 | 74.3% | 0.0% | 🟥 |
| dados/comments/comments_4VkZhvQUUtE.json | 14 | 14 | 60s | 13 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_4eqsxyETojw.json | 51 | 51 | 60s | 25 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_8SfbA38a7do.json | 30 | 30 | 60s | 3 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_D02bBX5AYzo.json | 100 | 100 | 60s | 22 | 76.0% | 0.0% | 🟥 |
| dados/comments/comments_KK0T6xX0duA.json | 28 | 28 | 60s | 13 | 50.0% | 0.0% | 🟥 |
| dados/comments/comments_L0GZYgfUBTc.json | 131 | 131 | 60s | 20 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_N2MMEbh8aq8.json | 76 | 76 | 60s | 15 | 82.9% | 35.5% | 🟥 |
| dados/comments/comments_NbAQp0tEBLI.json | 28 | 28 | 60s | 8 | 78.6% | 0.0% | 🟥 |
| dados/comments/comments_OYY7x2MjvBg.json | 57 | 57 | 60s | 20 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_Ojt8CYFQPAA.json | 105 | 105 | 60s | 17 | 87.6% | 0.0% | 🟥 |
| dados/comments/comments_Pe5vcVZNEr8.json | 25 | 25 | 60s | 20 | 28.0% | 0.0% | 🟥 |
| dados/comments/comments_Vxz0bjj1UWM.json | 45 | 45 | 60s | 15 | 68.9% | 0.0% | 🟥 |
| dados/comments/comments_X8xgU370b8s.json | 254 | 254 | 60s | 29 | 87.0% | 0.0% | 🟥 |
| dados/comments/comments_XfkN7apbBR8.info.json | 22 | 22 | 60s | 6 | 81.8% | 0.0% | 🟥 |
| dados/comments/comments_ZzSDfwQ6nio.json | 322 | 322 | 60s | 15 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments__zaKGYHfn5Y.json | 49 | 49 | 60s | 25 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_c2_tVPyb_Uw.json | 3 | 3 | 60s | 3 | 33.3% | 0.0% | 🟥 |
| dados/comments/comments_cUDhkKMc4CQ.info.json | 80 | 80 | 60s | 23 | 82.5% | 5.0% | 🟥 |
| dados/comments/comments_dNeli8JQklU.info.json | 23 | 23 | 60s | 15 | 21.7% | 0.0% | 🟥 |
| dados/comments/comments_e4L2JZ2IiJ8.json | 35 | 35 | 60s | 20 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_ia7oMu6ltsc.json | 100 | 100 | 60s | 19 | 80.0% | 0.0% | 🟥 |
| dados/comments/comments_j37pcsqeCdI.json | 5 | 5 | 60s | 5 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_ljTcTyfob6E.info.json | 5 | 5 | 60s | 5 | 20.0% | 0.0% | 🟥 |
| dados/comments/comments_nbi721mbgL4.json | 100 | 100 | 60s | 17 | 89.0% | 0.0% | 🟥 |
| dados/comments/comments_oGK5E24zTbI.json | 665 | 665 | 60s | 29 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_ojqjLqd9E80.json | 110 | 110 | 60s | 21 | 87.3% | 0.0% | 🟥 |
| dados/comments/comments_pco4IGPPvtg.json | 40 | 40 | 60s | 23 | 2.5% | 0.0% | 🟥 |
| dados/comments/comments_scGduZI8Psk.json | 11 | 11 | 60s | 10 | 9.1% | 0.0% | 🟥 |
| dados/comments/comments_vRg9rX8ps1I.info.json | 4 | 4 | 60s | 2 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_vSiwXVfJSHs.json | 30 | 30 | 60s | 10 | 86.7% | 0.0% | 🟥 |
| dados/comments/comments_vWWxLJtNAvM.json | 27 | 27 | 60s | 21 | 3.7% | 0.0% | 🟥 |
| dados/comments/comments_wuLXlTFGJVo.json | 126 | 126 | 60s | 22 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_yXOLahbI_K0.json | 93 | 93 | 60s | 24 | 63.4% | 7.5% | 🟥 |
| dados/comments/comments_zyXHJQp8YOE.json | 94 | 94 | 60s | 18 | 85.1% | 0.0% | 🟥 |
| dados/comments/i6uGSmvDG54.info.json | 29 | 29 | 60s | 7 | 86.2% | 0.0% | 🟥 |
| dados/comments/ka9_y87DvUs.info.json | 100 | 100 | 60s | 29 | 66.0% | 0.0% | 🟥 |
| dados/live/live_chat_CkWK3xYDI4Y.json | 200 | 200 | 60s | 5 | 0.0% | 0.0% | 🟥 |
| dados/live/live_chat_ZzSDfwQ6nio.json | 59 | 59 | 60s | 1 | 0.0% | 0.0% | 🟥 |
| dados/live/live_chat_v4BU8t1KbZI.json | 200 | 200 | 60s | 3 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_-XaELNqnnfU.json | 30 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_-owfqNoJk4A.json | 568 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_6JVUdElABQg.json | 50 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_BejkLke260M.json | 50 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_IWkLGvRLBLE.json | 88 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_M3TOCue2ZnA.json | 30 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_MgQ1BgCLbnE.json | 150 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_PKTTL81NQxo.json | 30 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_ZdBa8cIS_B8.json | 50 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_fZBeaKhCko0.json | 50 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_igrmHlPcp88.json | 50 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_x5-ch_U42BI.json | 28 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_z3uc9ndLWJA.json | 189 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |
| dados/comments/comments_zGA1YanWpqU.json | 120 | 0 | Nones | 0 | 0.0% | 0.0% | 🟥 |

## 4. Como reproduzir

```
python scripts/censo_resolucao_temporal.py
```

Saídas: este arquivo e `dados/censo_resolucao_temporal.json` (máquina-legível, para triagem automática dos dossiês).
