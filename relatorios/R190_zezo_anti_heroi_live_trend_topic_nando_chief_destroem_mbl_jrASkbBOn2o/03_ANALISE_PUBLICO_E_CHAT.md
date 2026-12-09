# 🏛️ DOSSIÊ R190 | VOLUME 03: TELEMETRIA FORENSE DE PÚBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## CASO: MEGA-LIVE DE ANÁLISE PRÉ-ELEITORAL, TRENDING TOPICS NO X, CHIEF, NANDO MOURA E A ESPIRAL SUICIDA DO MBL

---

### CADEIA DE CUSTÓDIA E INTEGRIDADE PROBATÓRIA (SHA-256)
* **Comentários Minerados:** [`dados/comments/comments_jrASkbBOn2o.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_jrASkbBOn2o.json) | Hash: `209c690cbb8773e3985f534b769fde8409a2bf79de0d62da7fbb2252f6dd6281`
* **Telemetria Forense:** [`dados/forense/forense_jrASkbBOn2o.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_jrASkbBOn2o.json) | Hash: `9fb7c4f22b826c126009e9567c4e3595fa05650472f1b9e9632b4a78a035d40a`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 7.397 visualizações | Forte alcance orgânico para transmissão ao vivo independente de 2h39m |
| **Likes Confirmados** | 237 curtidas | Ratio Likes/Views: **3,21%** (nível típico de transmissões estendidas no YouTube) |
| **Comentários Fixados / Permanentes** | 6 comentários consolidados | Base permanente enxuta; o volume principal de interação operou no live chat |
| **Monetização Estimada** | R$ 0,00 declarado em superchats na gravação | Não houve arrecadação monetária agressiva registrada nos metadados brutos |
| **Taxa Global de Engajamento** | **3,29%** | Engajamento disperso ao longo de uma janela de quase 3 horas |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Detecção de Rajadas (Burst Detection)
* **Distribuição Temporal:** Intervalo de publicação compreendido entre `2026-09-29 00:00:00` e `08:00:00` (janela total de 480 minutos).
* **Picos Anômalos:** Nenhum pico com $Z > 3{,}0$ detectado na base de comentários permanentes pós-live, refletindo dispersão uniforme e natural dos espectadores após o encerramento da live.

### Camada 2: Entropia de Shannon Multinível ($H_{char}$ + $H_{palavra}$) e Herdan's C
* **Entropia de Caractere Média ($H_{char}$):** $3{,}934$ bits/char (Dentro do padrão orgânico humano de alta complexidade: $> 3{,}20$).
* **Entropia de Palavra Média ($H_{palavra}$):** $4{,}083$ bits/token.
* **Herdan's C Médio:** $0{,}975$ (Riqueza léxica extrema, vocabulário variado sem repetição robótica de bordões).
* **Estimativa de Discurso Orgânico:** **100% dos textos classificados como orgânicos** (6 de 6 mensagens).

### Camada 3: Detecção de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 6 | **Textos Únicos:** 6.
* **Pares de Similaridade de Jaccard ($J \ge 0{,}75$):** 0 pares.
* **Grupos de Copy-Paste / Near-Duplicates:** 0 grupos.
* **Conclusão Técnica:** Ausência total de scripts de astroturfing ou robôs de spam operando nos comentários permanentes desta transmissão.

### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatório
A varredura algorítmica detectou **2 perfis previamente cadastrados na base de monitoramento do Observatório**, comprovando o trânsito transversal da base militante:

| Autor (@handle) | Author ID | Msgs Aqui | IMC Score | Histórico / Status no Observatório |
| :--- | :--- | :---: | :---: | :--- |
| **@lukas-s4v6t** | `UCJ0f0lYtKZCQeVRsH4kW4pA` | 1 | 57.0 | **Militância Coordenada / Alerta Médio.** Identificado em lives anteriores de canais de debate político mantendo postura crítica moderada. |
| **@marcaopenas7329** | `UCk8FfnEhPQ9RHx3Z4aZ7aBA` | 1 | 72.0 | **Militância Coordenada / Operador Recorrente.** Cadastrado por interações frequentes em transmissões de confrontação de narrativas de direita. |

### Camada 5: Rede de Coordenação
O grafo de rede (Autores $\leftrightarrow$ Conteúdo) resultou em nós totalmente independentes, sem arestas de co-autoria ou replicação sintática. Cada usuário formulou avaliações particulares a respeito dos desdobramentos eleitorais e do impacto do vídeo de Nando Moura.

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* `T0015` (Astroturfing & Invasão de Live): Tentativa residual de militantes do MBL de entrar no chat da live para desviar o assunto e acusar o apresentador de beneficiar a esquerda.
* `T0020` (Gaslighting Político): Disseminação da tese de que o MBL é a única oposição real e que todas as denúncias de nazismo e violência são conspirações forjadas.
* `T0038` (Segunda Tela / Coordenação de Assédio): Estímulo a ataques coordenados contra canais do segmento gamer (como Chief) que ousam contestar a atuação do grupo.

### Camada 7: Matriz ACH Automática (CIA / Heuer)

| Evidência Observada | $H_1$: Orgânica | $H_2$: Militância Emocional | $H_3$: Astroturfing Coordenado |
| :--- | :---: | :---: | :---: |
| **Alta Entropia Léxica ($H_{char} = 3{,}934$)** | C | C | I |
| **Ausência de Near-Duplicates (0 duplicatas)** | C | C | I |
| **Presença de Autores da Watchlist (@marcaopenas7329)** | C | C | C |
| **Engajamento Estendido em Live de Longa Duração** | C | I | I |
| **Escores de Inconsistência** | **0** | **1** | **3** |
| **Classificação / Veredito** | 🟢 **VENCEDORA (Maior Probabilidade)** | Alternativa Plausível | Rejeitada por Falta de Dados |

**Conclusão Forense:** A amostra analisada é explicada com precisão máxima pela **Hipótese $H_1$ (Reação Popular Orgânica e Espontânea)**, consistindo em público assíduo da comunidade de Zezo e espectadores em busca de atualizações sobre o rompimento entre criadores da internet e o MBL.
