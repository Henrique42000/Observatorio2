# 🏛️ CONTEXTO DO PROJETO: Observatório do Cenário Político Brasileiro (Antigravity IDE)

> **Documento Central de Memória, Arquitetura e Continuidade do Projeto**  
> **Objetivo:** Fornecer a qualquer sessão ou agente da IA no Antigravity IDE o histórico integral de evolução, estrutura de diretórios, pipelines de inteligência multimodal (áudio Whisper + chat em tempo real), dashboard web, catálogo de dados e metodologia analítica.

---

## 📍 1. Configurações de Workspace e Diretórios

* **Diretório Raiz do Projeto:**  
  `C:\Users\Henrique\Documents\Observatório`

### 📁 Estrutura Completa de Pastas e Arquivos:
```
Observatório/
├── README.md                                   # Painel central, eixos temáticos, catálogo completo R01-R138 e métricas
├── CONTEXTO_PROJETO_ANTIGRAVITY.md             # Este documento com a memória e histórico de desenvolvimento
├── CONTEXTO_GERAL_PARA_PROXIMA_IA.md           # Resumo executivo de contexto para transição de agentes
│
├── dashboard/                                  # Observatório Web Interativo Local
│   ├── index.html                              # Interface Dark Glassmorphism com auto-refresh suave (Vanilla HTML/CSS/JS)
│   └── server.py                               # Servidor Python HTTP (porta 8080) com endpoints /api/state e /api/overview
│
├── relatorios/                                 # Relatórios aprofundados (1 Número = 1 Vídeo com ID) — 138 Relatórios Centrais
│   ├── consolidados/                           # 🌐 19 Dossiês Transversais, Sínteses Gerais, Grafos e Scorecards
│   │   ├── 00_RELATORIO_GERAL_CONSOLIDADO_CENARIO_BRASIL_2026.md
│   │   ├── CATALOGO_GERAL_E_ORGANIZACAO_DE_FONTES_OBSERVATORIO.md
│   │   ├── RANKING_PONTUACAO_CANDIDATOS_INTEGRIDADE_2026.md
│   │   └── ... (Demais dossiês transversais e de conluio)
│   │
│   ├── mega_relatorios/                        # 🏛️ 4 Mega Relatórios Prospectivos & Históricos (MR01 a MR04)
│   ├── personas/                               # 👤 4 Relatórios de Personas & Psicologia Política (RP01 a RP04)
│   ├── dinamicos/                              # ⚡ 1 Relatório Dinâmico de Plantão (RD01 - Julgamento Moraes STF)
│   ├── estudos_demandados/                     # 📑 Estudos Temáticos Demandados (01 - Inconsistências Retóricas)
│   │
│   ├── 01_analise_augusto_cury_Vxz0bjj1UWM.md
│   ├── ... (Relatórios R02 a R133)
│   ├── 134_analise_galas_feios_oscar_filho_demissao_jovem_pan_fake_news_ana_estela_haddad_UppCIubku_c.md
│   ├── 135_analise_mathiastv_glenda_varotto_vs_renan_santos_manifestacoes_pos_audios_metropoles_dlxlD4Lpkeg.md
│   ├── 136_analise_flow_651_raul_sena_choque_realidade_china_democracia_desenvolvimento_NMbahTBDsok_DBc68IpXt5U.md
│   ├── 137_analise_nando_moura_bomba_mbl_neonazismo_phallic_man_emanuel_curtis_yarvin_leU5higAQbc.md
│   ├── 138_analise_metropoles_influenciador_neonazista_the_phallic_man_mbl_missao_estados_unidos_demetrio_vecchioli.md
│   │
│   └── especiais_fofoca_entretenimento/        # 🎭 27 Relatórios Especiais (Segregação Estrita de Cultura Pop/Streamers)
│       ├── 01_especial_fofoca_entretenimento_youtubers_reputacao_francisco_WDlpNgXd34Q.md
│       └── ... (Esp02 a Esp27)
│
├── dados/                                      # Bases de dados estruturadas, transcrições e logs
│   ├── comments/                               # 167 bases com mais de 48.040 comentários minerados (JSON)
│   ├── transcripts/                            # 166 transcrições integrais em texto (Whisper / Legendas)
│   ├── subs/                                   # 99 arquivos de legendas sanitizados (.clean.txt e .vtt)
│   ├── meta/                                   # 165 arquivos de metadados de vídeos do YouTube (JSON)
│   ├── live/                                   # Capturas de chats ao vivo e streamings
│   ├── misc/                                   # Chunks e gravações intermediárias de áudio/vídeo
│   └── videos_descobertos.json                 # Catálogo geral de vídeos monitorados
│
├── scratch/                                    # Área de trabalho e testes
│   ├── historico/                              # Arquivamento de 200+ scripts pontuais, logs e testes passados
│   └── phalic_man_imgs/                        # 4 evidências visuais periciadas do influenciador The Phallic Man
│
└── scripts/                                    # Automações em Python (UTF-8 / Windows)
    ├── observatorio.py                         # 🌟 CLI Unificado: --status, --buscar, --analisar <URL>, --auditar-midia
    ├── monitor_live_continuo.py                # Robô de monitoramento flexível (Speech-to-Text Whisper + Chat + JSON Sync)
    ├── analisar_novo_video.py                  # Pipeline para processar e gerar relatório de qualquer URL
    ├── buscar_videos.py                        # Varredura ampla (STF, Congresso, Presidência, Economia, Canais Digitais)
    ├── auditar_rigor_e_factchecking.py         # Auditoria empírica de fontes e canais
    └── arquivo/                                # 49 scripts históricos e de migração arquivados
```

---

## 📜 2. Histórico de Demandas e Evolução da Sessão

### 🔹 1. Expansão do Escopo Político-Institucional:
* **Demanda:** O usuário expandiu o foco do projeto: de uma análise puramente eleitoral presidencial para um **Observatório Amplo do Cenário Político do Brasil** (Presidência, Congresso Nacional, STF/TSE, Governos Estaduais, debates na mídia digital e opinião pública).
* **Solução:** Reestruturação do `README.md`, `scripts/buscar_videos.py` e divisão dos relatórios em 5 eixos estratégicos.

### 🔹 2. Monitoramento Multimodal em Tempo Real (Live Stream `HUdHilEgtec`):
* **Demanda:** Monitorar a live do canal *Tamir Felipe* em tempo real com captura de chat, identificação do que é falado no áudio e atualização contínua de relatórios.
* **Solução:** 
  * Integração de `pytchat` para captura do chat ao vivo em `dados/live_chat_tamir_HUdHilEgtec.csv`.
  * Integração de `faster-whisper` (`tiny`, `int8`, CPU) + `ffmpeg` para capturar e transcrever o fluxo de áudio ao vivo diretamente em `dados/live_transcript_tamir_HUdHilEgtec.csv`.
  * Salvamento exclusivo dos dados em tempo real: a transmissão foi encerrada e colocada em modo *Members-Only* pelo criador, comprovando o valor da captura ao vivo dos **968 comentários** e **57 blocos de áudio**.

### 🔹 3. Resolução de Concorrência e Conflito de Versões:
* **Problema Identificado:** Processos antigos em segundo plano no Windows escreviam simultaneamente no mesmo arquivo Markdown, causando oscilação e diffs no editor.
* **Solução Definitiva:**
  * Implementação de **PID Lockfile** (`dados/monitor.lock`) que impede a execução de múltiplas instâncias.
  * Implementação de **Escrita Atômica** (`tempfile` + `os.replace`), garantindo que o arquivo nunca seja lido de forma parcial ou corrompida pelo editor.

### 🔹 4. Criação do Dashboard Web Interativo Local:
* **Demanda:** Acompanhar métricas, transcrições e discussões de forma fluida sem recarregar arquivos de texto.
* **Solução:** 
  * Construção de `dashboard/index.html` com design moderno *Dark Glassmorphism* (Vanilla CSS/JS, tipografia Google Fonts *Plus Jakarta Sans* e *JetBrains Mono*).
  * Criação de `dashboard/server.py` servindo em `http://localhost:8080` com endpoint `/api/state` alimentado pelo arquivo `dados/live_state_HUdHilEgtec.json`.
  * Inclusão de todas as seções: Linha do Tempo, Player de Transcrição Whisper, Termômetro de Polarização, Debates entre Espectadores, Matriz 2026 e Fact-Checking.

### 🔹 5. Otimização de Processos do Sistema:
* **Demanda:** Fechar processos desnecessários em segundo plano para liberar recursos de hardware (RAM/CPU) para jogos (Valorant).
* **Solução:** Rotina de verificação de processos com PowerShell (`Get-Process`), encerramento de processos em segundo plano (`msedge`, `CrossDeviceService`, processos Python e servidores), preservando o estado e deixando o sistema leve.

### 🔹 6. Monitoramento da Live "Zap do Vorcaro / Nikolas" (`qdDmw1VyobA`):
* **Demanda:** Processar a nova transmissão ao vivo do canal *Tamir Felipe* iniciada em 03/09/2026 às 17:30, tratando do vazamento de áudios entre Daniel Vorcaro (Banco Master) e Nikolas Ferreira, acusação de financiamento de voos em 2022 e pedidos de intermediação minerária.
* **Solução:**
  * Generalização do pipeline de monitoramento para suportar qualquer transmissão ao vivo (`scripts/monitor_live_qdDmw1VyobA.py` e `scripts/monitor_live_continuo.py`).
  * Captura do chat ao vivo em `dados/live_chat_tamir_qdDmw1VyobA.csv` e transcrição contínua via Whisper em `dados/live_transcript_tamir_qdDmw1VyobA.csv`.
  * Criação do **Relatório 13** com análise do impacto no PL, STF, governo Lula e Terceira Via, incluindo fact-checking penal (Art. 332 CP) e eleitoral (Lei 9.504/97).
  * Atualização do servidor do Dashboard Web para detectar e exibir dinamicamente a live mais recente.

### 🔹 7. Processamento Paralelo de TV Coiote & Dossiê de Temas Convergentes:
* **Demanda:** Processar em paralelo a nova publicação da *TV Coiote* (`N2MMEbh8aq8`) e elaborar um documento transversal dedicado sobre os **Temas Convergentes entre os Vídeos Analisados**, integrando a teia de relações entre os relatórios.
* **Solução:**
  * Execução paralela sem interrupção do monitor da live ativa (`qdDmw1VyobA`).
  * Ingestão completa do vídeo da TV Coiote: extração de metadados, comentários em `dados/comments_N2MMEbh8aq8.json` e transcrição integral de 16.427 caracteres em `dados/transcript_N2MMEbh8aq8.txt`.
  * Criação do **Relatório 14** dissecando a proposta de delação de Daniel Vorcaro sobre R$ 5 mi de propina para campanhas de Bolsonaro e Tarcísio de Freitas e R$ 10 mi para o PSD via Gilberto Kassab (caso Credcesta / PKL ON).
  * Criação do **Relatório 15 / Dossiê Transversal** (`15_temas_convergentes_matriz_transversal_eleicoes_2026.md` e `TEMAS_CONVERGENTES_ENTRE_VIDEOS_ANALISADOS.md`), articulando os 6 eixos unificados de poder (Banco Master, Centrão/Lula, Guerra STF/PF/PGR, Oposição/Flávio, Terceira Via/Missão e Matriz Jurídica Comparada).

### 🔹 8. Scorecard de Integridade e Probidade Política 2026:
* **Demanda:** Criar um sistema e documento de pontuação para os candidatos presidenciais onde **crimes e atos amorais diminuem pontos** de forma objetiva e transparente.
* **Solução:**
  * Criação do **Relatório 16** (`16_ranking_pontuacao_candidatos_integridade_moral_2026.md` e `RANKING_PONTUACAO_CANDIDATOS_2026.md`).
  * Definição de critérios legais rígidos baseados no Art. 37 da CF/88, Código Penal, Lei das Eleições e Lei de Organizações Criminosas.
  * Base inicial de 100 pontos com deduções graduadas para crimes graves (-20 a -30 pts), caixa 2 (-15 a -25 pts), tráfico de influência/promiscuidade (-10 a -20 pts) e fisiologismo/atos amorais (-5 a -15 pts).
  * Auditoria individual dos postulantes: Caiado (95 pts), Cury (95 pts), Renan Santos (90 pts), Tarcísio de Freitas (65 pts), Lula (45 pts) e Flávio Bolsonaro (30 pts).

### 🔹 9. Reorganização Estrutural dos Relatórios (1 Número = 1 Vídeo):
* **Demanda:** Padronizar a numeração dos relatórios para que cada número corresponda estritamente a 1 vídeo individual com ID do YouTube, e separar relatórios transversais e de síntese não vinculados a um vídeo específico em pasta dedicada.
* **Solução:**
  * Criação da subpasta `relatorios/consolidados/` para abrigar todos os estudos transversais e sínteses gerais:
    * `00_RELATORIO_GERAL_CONSOLIDADO_CENARIO_BRASIL_2026.md`
    * `TEMAS_CONVERGENTES_ENTRE_VIDEOS_ANALISADOS.md`
    * `RANKING_PONTUACAO_CANDIDATOS_INTEGRIDADE_2026.md`
  * A raiz de `relatorios/` passa a conter exclusivamente relatórios de vídeos individuais numerados sequencialmente (01 a 14) contendo o ID do YouTube em cada arquivo.
  * Atualização dos links relativos no `README.md` e nos arquivos de síntese.

### 🔹 10. Dossiê de Ligações Tóxicas & Conexões Comprometedoras:
* **Demanda:** Criar um documento dedicado mapeando as "ligações erradas" de cada liderança política (ex: Renan Santos/Missão e acusações de flerte extremista/nazismo/Monark, Flávio Bolsonaro e Nikolas Ferreira com Daniel Vorcaro/Banco Master, Lula e Centrão/Juscelino/Maduro, Tarcísio com Kassab/Credcesta).
* **Solução:**
  * Criação do arquivo `relatorios/consolidados/MAPA_LIGACOES_ERRADAS_E_CONEXOES_COMPROMETEDORAS_2026.md`.
  * Classificação em 4 tipos de riscos: Conexões Criminais/Banqueiros Fraudadores (Tipo I), Extremismo/Radicais (Tipo II), Fisiologismo Degenerado/Centrão (Tipo III) e Conflito de Interesses no Judiciário (Tipo IV).
  * Matriz comparativa de toxicidade (escala de 1 a 5 caveiras) e cálculo de potencial destrutivo nos debates eleitorais de 2026.

### 🔹 11. Dossiê Investigativo Aprofundado do MBL / Partido Missão:
* **Demanda:** Realizar uma análise aprofundada específica sobre o MBL / Partido Missão e suas incongruências estruturais em arquivo separado, buscando evidências em vídeos, notícias e investigações policiais.
* **Solução:**
  * Criação de `relatorios/consolidados/ANALISE_APROFUNDADA_MBL_MISSAO_E_SUAS_INCONGRUENCIAS.md`.
  * Investigação da Operação Juno Moneta (MP-SP/Receita Federal) sobre empresas de fachada (MRL), suspeita de lavagem em Google Pagamentos/Superchats e dívida fiscal familiar de R$ 400 milhões com a União.
  * Genealogia das metamorfoses ideológicas: de anarcocapitalistas puros (2014) ao apoio a Eduardo Cunha/Temer (2016), "BolsoMBL" (2018), frente com esquerda e voto nulo (2021-2022), até o nacionalismo punitivista do "Partido Missão" com Bukelismo, defesa de bomba atômica e declarações extralegais de militantes ("prendeu matou" - Eng. Leo).
  * Documentação dos desastres morais: turismo de guerra de Arthur do Val na Ucrânia, caso Monark/nazismo no Flow, racha de Fernando Holiday e suspensão de contas apócrifas pelo TSE/Toffoli.

### 🔹 12. Guia de Decisão do Eleitor & Matriz de Voto por Perfil:
* **Demanda:** Criar um documento indicando e ranqueando em quem votar e por quê, correlacionando forças, fraquezas e trade-offs de cada postulante.
* **Solução:**
  * Criação de `relatorios/consolidados/GUIA_DECISAO_DO_ELEITOR_MATRIZ_E_CRITERIOS_DE_VOTO_2026.md`.
  * Estruturação de matriz multicritério neutra e analítica correlacionando "Por que votar" (forças) vs. "Por que não votar" (riscos) para todos os postulantes (Caiado, Lula, Tarcísio, Zema, Renan Santos, Ciro, Cury, Flávio e Marçal).
  * Mapeamento de 7 perfis de eleitores (Segurança Pública, Proteção Social, Eficiência de Obras, Austeridade Fiscal, Ruptura com o Centrão, Soberania Industrial e Pacificação/Saúde Mental).
  * Análise do comportamento do voto útil no 2º turno e da opção pelo voto nulo/protesto.

### 🔹 13. Modelagem em Teoria dos Conjuntos & Diagramas de Venn/Euler:
* **Demanda:** Construir grafigramas formais com Teoria dos Conjuntos para temas em vídeo, espectro dos candidatos e teia de conluio institucional.
* **Solução:**
  * Criação de `relatorios/consolidados/DIAGRAMAS_TEORIA_CONJUNTOS_TEMAS_CANDIDATOS_CONLUIO.md`.
  * **Parte I (Temas dos Vídeos):** Interseção máxima $A \cap B \cap C$ (Banco Master, Eleições 2026, STF) e pautas exclusivas/ocultadas da grande mídia ($(A \cap B) \setminus C$).
  * **Parte II (Candidatos):** Modelagem algébrica dos subconjuntos $D$ (Direita), $E$ (Esquerda), $K$ (Centrão/Kassabismo) e $TV$ (Terceira Via), demonstrando que 45,5% dos viáveis pertencem a $K$.
  * **Parte III (O Hiper-Conluio):** Diagrama de Venn do pacto $B_{Master} \cap J_{STF} \cap C_{Centrão} \cap P_{PL} \cap G_{PT}$ no abafamento coletivo da CPI do Banco Master no Senado.

### 🔹 14. Análise Tamir Felipe / Frederico Krep — Renúncia de Alexandre de Moraes (`seXipZNpjbg`):
* **Demanda:** Processar e analisar o vídeo sobre a viabilidade moral e política da renúncia de Alexandre de Moraes após revelações periciais da PF no caso Banco Master.
* **Solução:**
  * Execução do pipeline de extração de metadados, comentários em `dados/comments_seXipZNpjbg.json` e transcrição integral de 41.215 caracteres em `dados/transcript_seXipZNpjbg.txt`.
  * Criação do **Relatório 15** (`15_analise_tamir_frederico_krep_renuncia_moraes_seXipZNpjbg.md`), detalhando a distinção entre responsabilização penal e legitimidade ética, mensagens de fuga de Vorcaro, metadados do Office 365, silêncio de Lula e a perda do discurso antissistema pela esquerda.
  * Fact-checking constitucional e penal sobre LOMAN (Art. 36), Código Penal (Art. 319 e 325) e competência do Senado para impeachment (Art. 52, II da CF/88).

### 🔹 15. A Escalada Máxima da Crise no STF: Retaliação de Moraes, CNN WW (`L0GZYgfUBTc`) e Jornal Nacional (`1vtLtgWD0AM`):
* **Demanda:** Processar e analisar em profundidade a ofensiva aberta de Alexandre de Moraes contra André Mendonça no STF noticiada pela CNN Brasil e pela TV Globo (Jornal Nacional).
* **Solução:**
  * Ingestão completa de transcrições e comentários de ambos os vídeos (`dados/transcript_L0GZYgfUBTc.txt`, `dados/comments_L0GZYgfUBTc.json`, `dados/transcript_1vtLtgWD0AM.txt`, `dados/comments_1vtLtgWD0AM.json`).
  * Criação do **Relatório 16** (`16_analise_cnn_ww_moraes_encurrala_stf_mendonca_L0GZYgfUBTc.md`), dissecando a anomalia do uso monocrático do Inq. 4781 (Fake News) como instrumento de coerção interna, o placar "4 a 1" do establishment (Moraes + PF Andrei + PGR Gonet + Senado Alcolumbre vs. Mendonça), a pressão sobre Fachin para encerrar o inquérito e a batalha de nulidades no caso Master.
  * Criação do **Relatório 17** (`17_analise_jn_globo_moraes_investigacao_mendonca_1vtLtgWD0AM.md`), abordando a cobertura em horário nobre da TV Globo classificando o pedido de Moraes formalmente como *"ato de retaliação"*, a articulação de Gilmar Mendes para expulsar delegados da PF dos gabinetes, o silêncio quebrado por Lula reconhecendo a necessidade de "reformas profundas no Judiciário" e a repercussão viral de mais de 2.600 comentários populares no g1.
  * Atualização de `dados/videos_descobertos.json`, `README.md` e sincronização do contexto operacional.

### 🔹 16. Análise TV Coiote — O Relatório da PF, Ilegalidades Cruzadas e Ruptura na Esquerda (`OYY7x2MjvBg`):
* **Demanda:** Processar e analisar a perspectiva do jornalismo independente progressista (TV Coiote) sobre o relatório de inteligência da PF citado por Moraes e os limites legais da disputa entre ministros.
* **Solução:**
  * Ingestão de comentários (`dados/comments_OYY7x2MjvBg.json`) e transcrição completa de 13.496 caracteres (`dados/transcript_OYY7x2MjvBg.txt`).
  * Criação do **Relatório 18** (`18_analise_tv_coiote_moraes_relatorio_pf_mendonca_OYY7x2MjvBg.md`), detalhando as 3 acusações de Moraes contra Mendonça (usurpação da PF e quebra da cadeia de custódia, intervenção indevida em delações premiadas e seletividade de alvos políticos).
  * Desconstrução da tese defensiva do Art. 256 do CPP (a provocação dolosa de suspeição não se confunde com recebimento de R$ 131 milhões e consultas sobre fuga de banqueiro investigado).
  * Registro da ruptura moral no campo progressista ("Moraes está achincalhando a República e não pode tudo"), desmistificando a blindagem do STF pela esquerda e mapeando o reflexo na disputa pelo TSE e Senado em 2026.
  * Atualização dos catálogos de dados e documentação sistêmica.

### 🔹 17. Análise Fabio Chocolate — Renan Santos vs. Toffoli, Caso Vorcaro e o Debate Educacional (`Tm4wl1w0ub0`):
* **Demanda:** Processar e analisar o react crítico de Fabio Chocolate sobre a sabatina de Renan Santos (Missão) no Flow News #065, abordando o confronto com Dias Toffoli (TSE), o Resort Taiayá e a fratura de propostas para a educação pública.
* **Solução:**
  * Ingestão de comentários (`dados/comments_Tm4wl1w0ub0.json`) e transcrição integral de 50.484 caracteres (`dados/transcript_Tm4wl1w0ub0.txt`).
  * Criação do **Relatório 19** (`19_analise_fabio_chocolate_renan_santos_stf_educacao_Tm4wl1w0ub0.md`), destrinchando o recuo de Toffoli após a desobediência civil de Renan e a conexão do caso Master ao Resort Taiayá, confrontado com a exposição dos áudios de Nikolas Ferreira com Daniel Vorcaro.
  * Mapeamento do choque doutrinário sobre educação: proposta de Renan (método fônico, prêmios em dinheiro, fim das cotas e segregação de neurodivergentes) vs. crítica de Fabio Chocolate ("educação espartana", precarização do magistério e desumanização da inclusão).
  * Análise da repercussão nos comentários com destaque para a réplica analítica de `@leonardomarcelino87` validando os dados do INAF e complexificando a legislação de cotas.
  * Sincronização dos arquivos `dados/videos_descobertos.json`, `README.md` e contexto geral.

### 🔹 18. Análise Tamir Felipe — Fabiano Zettel, O Cunhado de Vorcaro e Doações Eleitorais (`P_La52hPKus`):
* **Demanda:** Processar a live de Tamir Felipe (Radar Eleitoral) investigando as conexões de Daniel Vorcaro com doadores de campanha.
* **Solução:**
  * Descoberta de que **Fabiano Zettel** (pastor da Igreja Batista da Lagoinha e cunhado de Daniel Vorcaro) foi o maior doador individual da eleição de 2022 (R$ 3 mi para Bolsonaro e R$ 2 mi para Tarcísio de Freitas).
  * Investigação do repasse de R$ 41 milhões a uma unidade da Lagoinha fechada pela PF e o fechamento do arco com os áudios vazados de Nikolas Ferreira.
  * Criação do **Relatório 20** (`20_analise_tamir_felipe_zetel_cunhado_vorcaro_lagoinha_P_La52hPKus.md`).

### 🔹 19. Análise TV Coiote — Relatório da PF Mira Jorge Messias e Sucessão no STF (`Ojt8CYFQPAA`):
* **Demanda:** Processar o furo de reportagem da TV Coiote (3h30 da manhã) sobre o relatório de inteligência da PF citado por Moraes.
* **Solução:**
  * Mapeamento das 4 hipóteses da PF (A1–A4) imputando omissão consciente à AGU chefiada por Jorge Messias frente a irregularidades de Mendonça.
  * Revelação de bastidores: Lula abandona a indicação de Messias ao STF e avalia indicar Ricardo Couto (governador em exercício do RJ) como trunfo eleitoral.
  * Criação do **Relatório 21** (`21_analise_tv_coiote_relatorio_pf_messias_stf_couto_Ojt8CYFQPAA.md`).

### 🔹 20. Varredura Estratégica & Análise CNN WW — Mendonça Leva Relatório ao Plenário (`ghSt5WdCW70`):
* **Demanda:** Realizar busca abrangente de novos vídeos e processar a melhor oportunidade para o observatório.
* **Solução:**
  * Varredura automatizada com `yt-dlp` catalogando 17 novos vídeos prioritários em `dados/videos_descobertos.json`.
  * Ingestão completa de `ghSt5WdCW70` da CNN Brasil (634k visualizações, 1.107 comentários em `dados/comments_ghSt5WdCW70.json` e 16.977 caracteres de transcrição em `dados/transcript_ghSt5WdCW70.txt`).
  * Criação do **Relatório 22** (`22_analise_cnn_ww_mendonca_plenario_moraes_vorcaro_ghSt5WdCW70.md`), destrinchando o choque formal no STF: Mendonça ignorando a PGR de Paulo Gonet, pedindo a Fachin sessão pública do plenário para investigar Moraes por prevaricação e advocacia administrativa, os diálogos de Vorcaro sobre fugas e a perícia do Office 365 na minuta de Viviane Barci, coroado pela análise do jurista Conrado Hübner Mendes (USP).

### 🔹 21. Auditoria e Quantificação da Imprensa e Canais Jornalísticos 2026:
* **Demanda:** Listar todos os canais jornalísticos e quantificar sua capacidade, qualidade técnica e confiabilidade a partir dos comentários minerados e fontes de bastidores.
* **Solução:**
  * Processamento de mais de 18.000 comentários coletados em 35 vídeos em `dados/`.
  * Criação do modelo multicritério de 4 pilares (Capacidade Operacional 0–25, Rigor Técnico 0–25, Confiabilidade/Independência 0–25 e Termômetro Popular 0–25).
  * Elaboração do dossiê consolidado `relatorios/consolidados/AUDITORIA_CANAIS_JORNALISTICOS_QUALIDADE_E_CONFIABILIDADE_2026.md` com ranking de 18 veículos e produtores jornalísticos (CNN Brasil em 1º com 88 pts, Flow News/Felipe Moura Brasil em 2º com 87 pts, Poder360 em 3º com 86 pts, TV Coiote em 4º com 84 pts e SBT News em 5º com 83 pts).

### 🔹 22. Ranking Reverso das Fontes Menos Confiáveis e Mecanismos de Viés:
* **Demanda:** Criar um ranking reverso das fontes menos confiáveis, dissecando os motivos de baixa credibilidade e comprovando com os comentários reais do público.
* **Solução:**
  * Identificação das 5 patologias midiáticas (Omissão Seletiva, Militância Disfarçada, Dois Pesos e Medidas, Clickbait Predatório e Blindagem de Poder).
  * Criação do dossiê consolidado `relatorios/consolidados/RANKING_REVERSO_FONTES_MENOS_CONFIAVEIS_E_VIES_2026.md`, ranqueando da pior à menos pior:
    1. Canais Clickbaits/Predatórios (*Cortes Eleitorais*, *MathiasTV*, *AfiadaMente* — 96% toxicidade);
    2. DCM TV (militância partidária cega pró-governo e omissão de escândalos — 82% toxicidade);
    3. Revista Oeste (panfletagem bolsonarista e negação de provas materiais — 79% toxicidade);
    4. Jovem Pan News (*Os Pingos nos Is* — torcida explícita e silêncio sobre áudios de Nikolas/Vorcaro — 75% toxicidade);
    5. Grupo Globo (*Jornal Nacional/g1/GloboNews* — o crime do timing atrasado e blindagem seletiva — 72% toxicidade);
    6. Brasil Paralelo (revisionismo documental sem contraditório — 65% toxicidade);
    7. Canal Meio (paternalismo institucionalista de gabinete — 55% toxicidade);
    8. UOL Notícias (dissonância entre repórteres de fato e colunistas de opinião — 52% toxicidade).
  * Documentação com dezenas de comentários reais minerados das bases do projeto comprovando a repulsa popular.

### 🔹 16. Execução Total do Plano Estratégico ("Faça Todos"):
* **Demanda:** O usuário aprovou a execução de todos os eixos de melhoria propostos no plano de implementação.
* **Soluções Entregues:**
  1. **Scorecards & Penalizações Atualizadas:** Aplicação rigorosa dos critérios do Art. 37 CF/88 no [RANKING_PONTUACAO_CANDIDATOS_INTEGRIDADE_2026.md](relatorios/consolidados/RANKING_PONTUACAO_CANDIDATOS_INTEGRIDADE_2026.md) (Tarcísio cai para 50 pts por Zettel/Kassab; Lula cai para 40 pts por blindagem CPI Master/Couto; Flávio cai para 20 pts por chats Vorcaro/jatinhos/mansão).
  2. **CLI Unificado (`scripts/observatorio.py`):** Interface profissional de linha de comando consolidando status do banco de dados, busca de novos vídeos estratégicos, ingestão/transcrição Whisper/NLP de comentários e auditoria automatizada de canais da imprensa.
  3. **Dashboard Web Interativo Multitab (`dashboard/`):** Servidor HTTP (`server.py`) com rotas `/api/overview` e `/api/report`, integrado a uma interface de ponta em *Dark Glassmorphism* com 4 abas completas (Live Streaming Whisper, Scorecard Presidencial, Auditoria de Mídia com alternância direta/reversa e Biblioteca com leitor modal de relatórios Markdown).
### 🔹 23. Análise Nando Moura — Prisão de Mendonça e Conexões do Banco Master (`wuLXlTFGJVo`):
* **Demanda:** Processar o vídeo de Nando Moura sobre Alexandre de Moraes pedindo a prisão / investigação de André Mendonça no Inquérito das Fake News.
* **Solução:**
  * Ingestão completa com verificação estrita de duração exata (44m 54s total, com bloco político de 00:00 a 18:24).
  * Criação do **Relatório 24** (`24_analise_nando_moura_moraes_prisao_mendonca_vorcaro_wuLXlTFGJVo.md`), destrinchando a impossibilidade constitucional de Moraes pedir a prisão de um ministro do STF monocraticamente, o conflito de interesses com contratos de R$ 131M do Banco Master, a hipocrisia de Nikolas Ferreira (*"mamacote"*) e a menção a fontes jornalísticas como Daniela Lima e Reinaldo Azevedo.

### 🔹 24. Análise Metrópoles — Fachin Trava Moraes e Retira Mendonça do Inq. 4781 (`I1ln6oNkE-4`):
* **Demanda:** Processar a edição do Metrópoles (Neila Medeiros e Mano Ferreira) sobre a intervenção do presidente do STF, Edson Fachin.
* **Solução:**
  * Ingestão completa de 16m 02s e mineração de comentários populares.
  * Criação do **Relatório 25** (`25_analise_metropoles_fachin_trava_moraes_inquerito_fake_news_I1ln6oNkE-4.md`), detalhando a cisão processual imposta por Fachin, que retirou as imputações de Moraes contra Mendonça do Inq. 4781 das Fake News, abriu procedimento autônomo e concedeu prazo de 5 dias para manifestação de Moraes, Mendonça, Gonet (PGR) e Andrei Rodrigues (PF), abordando a tese do STF como instituição extrativista.

### 🔹 25. Análise UOL News — Relatórios da PF contra André Mendonça nos Casos Master e INSS (`8BUTQazHVZg`):
* **Demanda:** Processar o vídeo do UOL com cobertura de Daniela Lima e analistas sobre vazamentos da PF acusando Mendonça de direcionar investigações.
* **Solução:**
  * Ingestão de duração exata de 52m 50s (3.170s), transcrição completa de 48.855 caracteres e mineração de 587 comentários reais.
  * Criação do **Relatório 26** (`26_analise_uol_pf_mendonca_direcionou_apuracoes_master_inss_8BUTQazHVZg.md`), confrontando as teses de quebra de cadeia de custódia e tratativas com advogados com a anomalia jurídica de Moraes usar o Inq. 4781 contra pares, destacando a intervenção crítica do debatedor Charlo no estúdio do UOL e catalogando as métricas políticas para 2026.

---

## 🎯 3. Eixos Temáticos de Análise e Matriz Política

1. **🏛️ Presidência da República & Candidaturas 2026:**
   * *Lula (PT):* Piso consolidado (39%), alta rejeição (51%), teto de 2º turno em 46%.
   * *Flávio Bolsonaro (PL):* Base conservadora leal (33%), desgaste eleitoral feminino e espólio de 2022.
   * *Ronaldo Caiado (União Brasil):* Destaque em segurança pública (Sulpol), alta aprovação em Goiás (88%), busca nacionalização de imagem.
   * *Augusto Cury (Cury 70):* Discurso de pacificação e saúde mental, apelo no eleitorado despolarizado (19%), fragilidade técnica em sabatinas.
   * *Renan Santos (Missão):* Mobilização digital jovem, discurso anti-establishment, litígio jurídico no TSE.

2. **⚖️ Judiciário & STF/TSE:**
   * Repercussão de decisões monocráticas (Dias Toffoli e suspensão/modulação da campanha do Missão).
   * Tensões em torno de investigações (Banco Master, Daniel Vorcaro, Fábio Faria e escritório de advocacia familiar de Alexandre de Moraes).
   * Articulação do Senado Federal (Davi Alcolumbre) e prerrogativas constitucionais de pedidos de impeachment (Art. 52, II da CF/88).

3. **🌐 Batalha Cultural & Canais Digitais:**
   * Papel de canais de react e comentaristas independentes (*Tamir Felipe*, *Luideverso*, *Arthur do Val*, *Sérgio Sacani*, *Reinaldo Azevedo*).
   * Dinâmica do chat em tempo real como termômetro da opinião pública e engajamento orgânico vs. inorgânico.

---

## 🛠️ 4. Comandos e Procedimentos Operacionais

### Para Rodar o Monitor Multimodal em Tempo Real:
```powershell
python "C:\Users\Henrique\Documents\Observatório\scripts\monitor_live_continuo.py"
```

### Para Abrir o Servidor do Dashboard Web:
```powershell
python "C:\Users\Henrique\Documents\Observatório\dashboard\server.py"
# Acessar via navegador em: http://localhost:8080
```

### Para Processar Qualquer Novo Vídeo ou Live Gravada:
```powershell
python "C:\Users\Henrique\Documents\Observatório\scripts\analisar_novo_video.py" "<URL_DO_YOUTUBE>"
```

### Para Atualizar a Varredura do Catálogo Político:
```powershell
python "C:\Users\Henrique\Documents\Observatório\scripts\buscar_videos.py"
```

---

## ⚖️ 5. Padrão Exigido para Fact-Checking

Toda tabela de fact-checking produzida no projeto deve conter 3 colunas:
1. **Origem / Fato Gerador:** Citação literal entre aspas do candidato/apresentador ou `@usuario` do comentário/chat.
2. **Alegação / Tese Levantada:** Síntese fática ou jurídica sob escrutínio.
3. **Avaliação Técnica & Fundamentação:** Veredito com badge (*Procedente*, *Improcedente*, *Controverso*, *Elemento Subjetivo*) e fundamentação no artigo da CF/88, Lei das Eleições (Lei 9.504/97), Código Penal ou dados econômicos oficiais.


---

## 🏛️ 11. Regra Metodológica Obrigatória: A Tríade Forense Multimodal (Relatórios Anteriores e Futuros)

A partir da expansão metodológica aprovada em 08/09/2026, **todos os relatórios analíticos (tanto os marcos consolidados quanto os novos relatórios R47 em diante)** devem obrigatoriamente adotar a **Tríade de Inteligência Forense**:

```mermaid
graph TD
    V["🎥 1. VÍDEO PRIMÁRIO & OPINIÃO PÚBLICA<br>Transcrição longa, contradições orais e termômetro minerado de comentários"]
    E["📰 2. MÍDIA ESCRITA & COLUNAS DE BASTIDORES<br>Lauro Jardim, Malu Gaspar, Guilherme Amado, Painel Folha, Radar Veja"]
    O["📑 3. GABARITO OFICIAL / GROUND TRUTH<br>Laudos da PF, autos judiciais desclassificados, CPMI e legislação (CF/88, CP, LRF)"]

    V & E & O --> Hub["⚖️ MATRIZ DE TRIANGULAÇÃO FORENSE<br>Diagnóstico de Omissão Seletiva, Suavização de Narrativas e Fato Material"]
```

### 📋 Estrutura da Seção Obrigatória de Triangulação:
```markdown
## 📑 Triangulação Forense Multimodal: Colunas de Bastidores, Autos Oficiais e Vídeo

| Camada de Inteligência | Fonte Específica | Fato Apurado / Registro | Avaliação Crítica |
| :--- | :--- | :--- | :--- |
| **📰 1. Mídia Escrita de Bastidor** | *Colunas (O Globo, Folha, Metrópoles, Veja)* | Como a grande imprensa noticiou ou omitiu o episódio. | Identificação de eufemismos, blindagens ou plantações. |
| **📑 2. Gabarito Oficial (Ground Truth)** | *Autos da PF, STF/TSE ou CPMI* | A prova material, dados periciais e enquadramento penal/constitucional. | A materialidade factual e jurídica inegociável. |
| **🎥 3. Vídeo Primário & Opinião Pública** | *Canal em Vídeo + Comentários minerados* | A denúncia em áudio/vídeo e a reação do eleitor comum. | O impacto político, eleitoral e o termômetro de indignação. |
```
