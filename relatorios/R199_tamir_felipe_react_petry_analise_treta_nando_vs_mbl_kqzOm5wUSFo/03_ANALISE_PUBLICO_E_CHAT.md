# DOSSIE R193 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## CASO: TAMIR FELIPE REAGE AO DEBATE PETRY vs. MBL/MISSAO

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentários Minerados:** [`dados/comments/comments_kqzOm5wUSFo.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_kqzOm5wUSFo.json) | Hash: `066b296e585cc999e92cb7c2363323a1974d5e4c075f50a13e43b6c9ff212be9`
* **Telemetria Forense:** [`dados/forense/forense_kqzOm5wUSFo.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_kqzOm5wUSFo.json) | Hash: `7d1fcf79fa5f942431a0a28b0b996f8229562e9e7e08488561afb48c59c6478e`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 19.389 visualizações | Canal de nicho político de médio porte |
| **Likes Confirmados** | 671 curtidas | Ratio Likes/Views: **3,46%** — base fiel e engajada |
| **Comentários Processados** | 93 comentários auditados | Volume pequeno, típico de canal especializado sem viralização |
| **Autores Únicos Identificados** | 65 autores | Comunidade coesa e recorrente |
| **Autores de Msg Única (Orgânicos)** | 49 (75%) | Predominância orgânica clara |
| **Taxa Global de Engajamento** | **3,94%** | Engajamento saudável para formato react político de nicho |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-10-02 21:00 a 2026-10-03 19:07 (1.327 minutos).
* **Pico Anomalo Detectado:** Janela das 21:00 BRT — **43 msgs/min**, $Z = 4{,}03$.
* **Interpretacao:** O pico corresponde ao horário de publicação do vídeo. Spike orgânico típico: audiência fiel do canal notificada e comentando imediatamente no lançamento. Não há padrão de rajada sustentada — decaimento imediato nas horas seguintes.

### Camada 2: Entropia de Shannon Multinível ($H_{char}$ + $H_{palavra}$) e Herdan's C
* **Entropia de Caractere Média ($H_{char}$):** $3{,}989$ bits/char (acima do limiar orgânico $3{,}20$).
* **Entropia de Palavra Média ($H_{palavra}$):** $3{,}545$ bits/token.
* **Herdan's C Médio:** $0{,}977$ (riqueza lexical alta — argumentação elaborada).
* **Mensagens Sintéticas Estimadas ($H_{char} < 2{,}2$):** **1 mensagem** (ruído pontual).
* **Mensagens Orgânicas:** 87 das 93 (93,5%).

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 91 | **Candidatos LSH Avaliados:** 0.
* **Scripts Confirmados:** 0 | **Scripts Suspeitos:** 0.
* **Conclusao:** Base de comentários altamente idiossincrática. Sem nenhuma frase repetida entre autores distintos. Audiência de opinião individual genuína.

### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

| Autor (@handle) | IMC Score | Msgs | Polo | Perfil Forense |
| :--- | :---: | :---: | :--- | :--- |
| **@marcos1910f** | 98.0 | 1 | — | Alerta Crítico. Historicamente ativo em conteúdo de extrema-direita anti-Nando. |
| **@Felipe_f** | 80.0 | 3 | — | Alto IMC; detectado em múltiplos vídeos do ciclo atual. |
| **@vicoturo2** | 75.0 | 7 | — | Maior volume no vídeo; catalogado como operador recorrente. |
| **@antonioon3157** | 75.0 | 2 | — | Presente também nos R191 e R192; atividade multi-vídeo confirmada. |
| **@micaelmello8886** | 64.0 | 1 | — | Recorrente em múltiplos dossiês do ciclo (R191, R192, R193). |

**Total de contas da Watchlist detectadas:** 6 perfis.

> ⚠️ **Nota:** `@vicoturo2` (7 msgs, IMC 75.0) é o maior spammer do vídeo e conta cadastrada — comportamento de engajamento intensivo em canal pequeno indica possível ação de "aquecimento de comentários" para alavancar métricas de engajamento do vídeo.

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas:** 0 | **Nos na Rede:** 0 | **Arestas:** 0.
* **Conclusao:** Nenhuma rede de coordenação detectada. Todos os comentários são individuais e não correlacionados.

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* **`T0019` (Influence Bots / Controlled Accounts) — ALTO 77%:**
  * Evidência: 3 perfis com alto volume + baixa diversidade léxica (Single-Topic Ratio > 70%) — padrão computacionalmente consistente com contas semi-automatizadas ou teleoperadas de engajamento crônico.

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

| Evidência Observada | $H_1$: Orgânica | $H_2$: Militância Emocional | $H_3$: Astroturfing CIB |
| :--- | :---: | :---: | :---: |
| **Spike Z=4,03 às 21h (horário de publicação)** | C | C | I |
| **0 scripts coordenados detectados** | C | C | I |
| **6 contas Watchlist / 86 perfis suspeitos ausentes** | C | C | I |
| **Alta diversidade léxica ($H_{char}$ = 3,989)** | C | C | I |
| **1 msg sintética apenas** | C | C | I |
| **Escores de Inconsistência** | **2** | **0** | **5** |
| **Classificação / Veredito** | Alternativa Plausível | 🟢 **VENCEDORA** | Rejeitada |

**Conclusao Forense:** O dossiê R193 apresenta o perfil oposto ao R192 — enquanto o vídeo do debate Petry no podcast do Mamãe Falei exibiu astroturfing CIB com 99% de confiança, o react de Tamir Felipe opera em ambiente **quase completamente orgânico**, com apenas 6 contas da Watchlist presentes e sem nenhum script coordenado. A hipótese vencedora é **H2: Militância Emocional Sem Coordenação Central** — engajamento autêntico de uma comunidade política coesa.
