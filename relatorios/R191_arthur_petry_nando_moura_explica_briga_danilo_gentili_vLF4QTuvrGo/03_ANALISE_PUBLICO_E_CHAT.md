# 🏛️ DOSSIÊ R191 | VOLUME 03: TELEMETRIA FORENSE DE PÚBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## CASO: O ROMPIMENTO ENTRE NANDO MOURA, DANILO GENTILI E ANDRÉ GUEDES SOBRE A BLINDAGEM AO MBL

---

### CADEIA DE CUSTÓDIA E INTEGRIDADE PROBATÓRIA (SHA-256)
* **Comentários Minerados:** [`dados/comments/comments_vLF4QTuvrGo.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_vLF4QTuvrGo.json) | Hash: `236a1cb9abe7d66db6209120c58c201d522045bb6394f5ef248b0c4f4f3cbca3`
* **Telemetria Forense:** [`dados/forense/forense_vLF4QTuvrGo.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_vLF4QTuvrGo.json) | Hash: `ccb24e0e0163a04c1fbc8b09b1b1799cc0e30a70b0654cf55cb6561317b4ea14`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 68.807 visualizações | Tração fortíssima para um corte de menos de 7 minutos |
| **Likes Confirmados** | 1.620 curtidas | Ratio Likes/Views: **2,35%** (Taxa robusta para recortes do Petry) |
| **Comentários Processados** | 235 comentários auditados | Carga opinativa significativa com participação de 142 autores únicos |
| **Densidade Analítica** | 101 autores de msg única (71%) | Audiência pulverizada, comprovando real interesse da base inscrita |
| **Taxa Global de Engajamento** | **2,70%** | Fiel espelho do ecossistema de debate independente da internet |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Detecção de Rajadas (Burst Detection)
* **Distribuição Temporal:** Avaliado em 24 janelas de 1 minuto em horizonte extenso de 1.311 minutos.
* **Picos Anômalos:** Sem picos com $Z > 3{,}0$. Os maiores blocos se deram nos picos convencionais (21:00, 22:00, 23:00), atingindo no máximo 33 mensagens por minuto, curva perfeitamente orgânica para o YouTube.

### Camada 2: Entropia de Shannon Multinível ($H_{char}$ + $H_{palavra}$) e Herdan's C
* **Entropia de Caractere Média ($H_{char}$):** $4{,}026$ bits/char (Padrão Orgânico: $> 3{,}20$).
* **Entropia de Palavra Média ($H_{palavra}$):** $3{,}964$ bits/token.
* **Herdan's C Médio:** $0{,}967$ (Riqueza lexical consistente com argumentação elaborada).
* **Estimativa de Discurso Orgânico:** **99% das mensagens validadas como orgânicas** (221 orgânicas vs 2 possivelmente sintéticas).

### Camada 3: Detecção de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 230 agregados | **Textos Únicos:** 230.
* **Pares de Similaridade de Jaccard ($J \ge 0{,}75$):** 2 pares.
* **Scripts Suspeitos Identificados:**
  * 1. *"Danilo é o exemplo da frase: 'Ou vc morre herói, ou vive o s...'"* (Duplicado por falha no envio).
  * 2. *"Sobre a história de que chamaram o Nando de canibal..."* (Discussão de contexto lateral).
* **Conclusão Técnica:** Nenhuma injeção de scripts coordenados (astroturfing) de cunho partidário, apenas reações individuais.

### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatório
A varredura da audiência flagrou **10 perfis já vigiados pela Watchlist do Observatório**, evidenciando incursão tática nas áreas de comentários de canais neutros.

| Autor (@handle) | Msgs | IMC Score | Histórico Forense |
| :--- | :---: | :---: | :--- |
| **@PAUNOMOLUSCO** | 2 | 95.0 | **Alerta Crítico.** Atuante em múltiplas invasões de chat; defesa partidária aguda. |
| **@ninaomaranhao** | 1 | 69.0 | Monitorado por comportamento reativo de contenção. |
| **@Meoow05** | 1 | 68.0 | Monitorado em frentes de apaziguamento cruzado. |
| **@caiocardoso8490** | 4 | 56.0 | Envio múltiplo na mesma sessão, foco em descrédito de denunciantes. |
| **@jessicaneiff1192** | 1 | 52.0 | Presença constante nas pautas ligadas ao ecossistema paulista. |

**Top Spammers da Seção:**
* `@Tesoura1`: 16 msgs ($H_{char} = 3{,}735$).
* `@nadominhoca`: 11 msgs ($H_{char} = 3{,}877$).
* `@MarrionMunhoz`: 7 msgs ($H_{char} = 4{,}175$).

### Camada 5: Rede de Coordenação
Inexistência de grafo bipartido estruturado ou comunidades interligadas em ação sintática conjunta. Os autores operam por espalhamento disperso.

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* `T0019` (Influence Bots / Controlled Accounts - Nível ALTO / 77% de Probabilidade): Detecção algorítmica de perfis com elevado volume de respostas e baixa diversidade temática ("Single-Topic Ratio" elevado, defensores e ofensores persistentes atuando no desgaste contínuo das caixas de respostas da plataforma).

### Camada 7: Matriz ACH Automática (CIA / Heuer)

| Evidência Observada | $H_1$: Orgânica | $H_2$: Militância Emocional | $H_3$: Astroturfing CIB |
| :--- | :---: | :---: | :---: |
| **Distribuição Temporal Normalizada** | C | C | I |
| **Alta Diversidade Léxica ($H_{char} = 4{,}026$)** | C | C | I |
| **Presença de 10 Perfis Cadastrados e 3 Spammers (T0019)** | I | C | C |
| **Escores de Inconsistência** | **1** | **0** | **2** |
| **Classificação / Veredito** | Alternativa Plausível | 🟢 **VENCEDORA (Maior Probabilidade)** | Improvável |

**Conclusão Forense:** O evento atende à **Hipótese $H_2$ (Militância Emocional Sem Coordenação Central)**. Trata-se de engajamento primariamente orgânico (fãs do podcast reagindo ao desabafo de Nando), porém acompanhado de perto pela incursão descentralizada de operadores partidários (os 10 perfis da Watchlist) encarregados da contenção de danos individual, sem emissão de rajadas ou scripts colados.
