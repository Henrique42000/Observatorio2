# DOSSIE R206 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## Flávio Bolsonaro x Lula: debate presidencial do 2º turno na Band - 18/10/2026 | Canal: Band Jornalismo

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_Gqc1rQtzWUk.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_Gqc1rQtzWUk.json) | Hash: `04a474a1fab79dc9f9b9a63e95abdb83dc80788fc388643b79cfd51c5a7e9b2d`
* **Telemetria Forense:** [`dados/forense/forense_Gqc1rQtzWUk.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_Gqc1rQtzWUk.json) | Hash: `eb0d3d343ecb257dfca2dbde6c1f1f37151e65181c1ee8ad6acddc9b208bb7e6`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 33,011,999 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 721,807 curtidas | Ratio Likes/Views: **2.19%** |
| **Comentários Processados** | 13,213 comentários auditados | |
| **Autores Únicos Identificados** | 95271 autores | |
| **Autores de Msg Única (Orgânicos)** | 61071 (64%) | |
| **Taxa Global de Engajamento** | **2.227%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-10-18 15:54:50 → 2026-10-29 19:26:30 (16051 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 1 s |
| Janela de agregação | 60 s |
| Buckets distintos | 394 |
| Cadência apta a evidenciar rajada | **SIM** |
| Fundamento | timestamps de segundos reais (live chat / coleta fina) |

`cadencia_valida = true`

* **Picos Anomalos (Z > 3,0):**
     * Nenhum pico com Z > 3,0 detectado.


### Camada 2: Entropia de Shannon Multinivel + Herdan's C
* **Entropia de Caractere Media ($H_{char}$):** $3.405$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $2.028$ bits/token
* **Herdan's C Medio:** $0.978$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$):** **6226 mensagens**
* **Mensagens Organicas Estimadas:** 102086

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 135277 | **Textos Unicos:** 93133
* **Pares Jaccard Confirmados (J >= 0,75):** 55948
* **Scripts Politicos CONFIRMADOS:** 2055
* **Scripts SUSPEITOS:** 3139

**Scripts Confirmados:**
| Script | Ocorr. | Autores | Classificacao |
| :--- | :---: | :---: | :--- |
| *"Bora Lula..."* | 4799x | 4170 autores | SCRIPT_POLITICO |
| *"#lulavaivencer..."* | 3259x | 2027 autores | SCRIPT_POLITICO |
| *"Flávio Bolsonaro 22..."* | 1839x | 1256 autores | SCRIPT_POLITICO |
| *"#ExplicaOCasoAnaElisaFlavio..."* | 1389x | 1124 autores | SCRIPT_POLITICO |
| *"Flávio 22 🇧🇷✅..."* | 1313x | 1036 autores | SCRIPT_POLITICO |
| *"#ExplicaAMansaoFlavio..."* | 1309x | 986 autores | SCRIPT_POLITICO |
| *"#ProsperidadeSoComLula..."* | 1005x | 780 autores | SCRIPT_POLITICO |
| *"@abreosigiloflavio..."* | 947x | 761 autores | SCRIPT_POLITICO |
| *"Flávio Bolsonaro22 presidente 🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷..."* | 960x | 724 autores | SCRIPT_POLITICO |
| *"13 13 13 bora Lula 13 13 13..."* | 920x | 719 autores | SCRIPT_POLITICO |
| *"E lula presidente ❤..."* | 786x | 665 autores | SCRIPT_POLITICO |
| *"Lula vai vencer..."* | 627x | 467 autores | SCRIPT_POLITICO |
| *"Flavio 22..."* | 545x | 460 autores | SCRIPT_POLITICO |
| *"#BoraLula!..."* | 555x | 439 autores | SCRIPT_POLITICO |
| *"#LulaDandoShowNaBand..."* | 525x | 424 autores | SCRIPT_POLITICO |
| *"#RespondeOLulaFlavio..."* | 447x | 376 autores | SCRIPT_POLITICO |
| *"Bolsonaro 22🇧🇷..."* | 434x | 367 autores | SCRIPT_POLITICO |
| *"Lulaaaaa 🎉🎉🎉 ❤❤❤❤❤..."* | 384x | 354 autores | SCRIPT_POLITICO |
| *"2 mentirosos..."* | 338x | 336 autores | SCRIPT_POLITICO |
| *"FLÁVIO MENTIROSO..."* | 352x | 332 autores | SCRIPT_POLITICO |

**Scripts Suspeitos:**
| Script | Ocorr. | Autores |
| :--- | :---: | :---: |
| *"Bora meu presidente 22..."* | 25x | 24 autores |
| *"Explica a mansão Flávio..."* | 24x | 24 autores |
| *"#explicamansaoflavio..."* | 26x | 24 autores |
| *"22 vamos Flávio!..."* | 26x | 23 autores |
| *"CHEGA DE PT..."* | 25x | 23 autores |
| *"#BoraFlavio..."* | 23x | 23 autores |
| *"🫵🇧🇷2️⃣2️⃣..."* | 25x | 22 autores |
| *"Bolsonarismo nunca mais...."* | 22x | 22 autores |
| *"Vai lulaaaaaaaa..."* | 22x | 22 autores |
| *"O Brasil é dos brasileiros..."* | 25x | 22 autores |
| *"#ExercitoDoLulaNaBand..."* | 35x | 22 autores |
| *"VAMOS LULAAAAAa..."* | 22x | 22 autores |
| *"Lulaaaaaa13..."* | 28x | 22 autores |
| *"FORA RACHADINHA..."* | 23x | 22 autores |
| *"Cadê a picanha..."* | 21x | 21 autores |


### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 47**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@Rafael_santos3** | 50.0 | 26 | Militância Coordenada | 📌 Registrado |
| **@juan9090yo** | 74.0 | 4 | Militância Coordenada | ⚠️ Monitorado |
| **@Jowie10** | 51.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@FellowRoach** | 58.0 | 3 | Militância Coordenada | 📌 Registrado |
| **@diegoalves8792** | 15.0 | 6 | Militância Coordenada | 📌 Registrado |
| **@UnderD.** | 53.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@noobzinhobr2880** | 43.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@DlDA_GA** | 23.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@danielDsN** | 44.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@Jonas.G.A** | 70.0 | 1 | Militância Coordenada | ⚠️ Monitorado |
| **@cla40788** | 52.0 | 4 | Militância Coordenada | 📌 Registrado |
| **@Carlos-lv9lu** | 33.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@Xurumela** | 30.0 | 3 | Militância Coordenada | 📌 Registrado |
| **@Cpaladin82** | 59.0 | 13 | Militância Coordenada | 📌 Registrado |
| **@diegooal8682** | 25.0 | 3 | Militância Coordenada | 📌 Registrado |
| **@Cybele_Maria** | 33.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@CarlosHenrique-tm2ko** | 40.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@portaldiogoalvino** | 58.0 | 36 | Militância Coordenada | 📌 Registrado |
| **@Andradeubt** | 51.0 | 3 | Militância Coordenada | 📌 Registrado |
| **@ronaldo3199** | 65.0 | 6 | Militância Coordenada | 📌 Registrado |
| **@giovanni12494** | 40.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@Biotrilheiro** | 30.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@Dr.IanMalcolm-c8p** | 57.0 | 3 | Militância Coordenada | 📌 Registrado |
| **@Ilvanete47** | 87.0 | 2 | Militância Coordenada | ⚠️ Monitorado |
| **@Nagi-g6e2h** | 75.0 | 3 | Militância Coordenada | ⚠️ Monitorado |
| **@ppzuda** | 59.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@VitorSilva-pj2nl** | 39.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@cyberlelek** | 54.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@fabioibafabio** | 59.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@sh4dow.mp444** | 50.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@Ferreira-y7i** | 55.0 | 4 | Militância Coordenada | 📌 Registrado |
| **@vidaderei-c2w** | 60.0 | 6 | Militância Coordenada | 📌 Registrado |
| **@RaulRodrigues-w7e** | 68.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@gladstonedelfino** | 41.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@sheilasilva5005** | 15.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@Bashar-Essassani** | 15.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@PlumeriaObtusa** | 15.0 | 3 | Militância Coordenada | 📌 Registrado |
| **@Nacgt** | 41.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@leonardoandrade507** | 23.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@dantredogborsa7048** | 67.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@questionar-j1g** | 60.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@alexandre1891** | 100.0 | 4 | Militância Coordenada | 🔴 Alerta Critico |
| **@ruanc.3256** | 76.0 | 2 | Militância Coordenada | ⚠️ Monitorado |
| **@Elizeu__alves** | 25.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@Natan2702** | 55.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@strongf5** | 72.0 | 2 | Militância Coordenada | ⚠️ Monitorado |
| **@GustavoSilva-xz2rf** | 25.0 | 1 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@robertosim` | 166 | 4.528 | 1% |
| `@marcinacurvo3707` | 99 | 3.673 | 26% |
| `@ederlima7308` | 78 | 2.285 | 87% |
| `@alexandreaguiar6123` | 77 | 2.760 | 71% |
| `@alailsoncorreia7265` | 75 | 3.820 | 12% |
| `@karenprisciladossantosmade3255` | 73 | 4.064 | 5% |
| `@hermesmiranda0176` | 66 | 2.937 | 68% |
| `@CristinaAragão-l5z` | 65 | 3.810 | 29% |
| `@grazielesouza8796` | 62 | 2.802 | 79% |
| `@JulianoAzevedo-b7z` | 59 | 4.422 | 15% |
| `@sabrinagenu1234` | 59 | 3.217 | 40% |
| `@elainesementille1208` | 53 | 4.216 | 7% |
| `@arthursilva6957` | 52 | 4.194 | 3% |
| `@esseidentificadornaoestadisp` | 51 | 3.279 | 39% |
| `@AnselmoDeoliveira-qd6cd` | 50 | 3.731 | 6% |
| `@JCP1972` | 49 | 4.092 | 0% |
| `@DK-ET-milhão` | 48 | 3.726 | 25% |
| `@henrique3458` | 48 | 3.170 | 100% |
| `@ClaudineiSilva-m1r` | 47 | 3.244 | 78% |
| `@rosimeireferreirarodrigues233` | 46 | 3.941 | 13% |

**Total de Perfis Suspeitos (alto volume + baixa diversidade):** 8538

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** 4
* **Nos na Rede (autores):** 2794
* **Arestas (participacoes):** 2934

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* **`T0015`** (Astroturfing (Consenso Artificial)) — **CRÍTICO 99%**
  * Evidencia: 2055 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 916 scripts de cópia exata multi-autor
* **`T0019`** (Influence Bots / Controlled Accounts) — **CRÍTICO 99%**
  * Evidencia: 8538 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada
* **`T0038`** (Second Screen / Narrative Distraction) — **MÉDIO 80%**
  * Evidencia: 140 atores aparecem em ≥2 scripts coordenados simultaneamente, sugerindo operação de segunda tela ou dispersão de pauta

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |
| :--- | :---: | :---: | :---: |
| **2055 frases quase-idênticas (J≥0.75) compartilhadas por até 4170 autores distintos** | I | I | C |
| **916 scripts de cópia exata por múltiplos autores diferentes** | I | I | C |
| **8538 perfis com comportamento suspeito (volume alto + single-topic > 70%)** | I | C | C |
| **6226 mensagens com entropia char < 2.2 bits (4.6% do corpus)** | I | I | C |
| **140 autores participam de ≥2 scripts coordenados — grafo de coordenação detectado** | I | I | C |
| **Escores de Inconsistencia** | **5** | **4** | **0** |
| **Classificacao / Veredito** | 5 | 4 | 🟢 **VENCEDORA** |

**Conclusao Forense:** Hipotese vencedora: **H3: Operação de Influência Coordenada (CIB / Astroturfing) (99%)**

> ⚠️ **Veredito reconciliado na §10.8.** A matriz acima soma cinco evidências e trata todas como consistentes com H3, sem nenhuma inconsistência — daí o 99%. A recontagem independente, com a cadência do chat e a escala dos scripts, encontra **H1 = 3 inconsistências, H2 = 0, H3 = 2**: os slogans têm 1,15 a 1,61 ocorrência por autor, 63,8% dos autores do chat enviam uma única mensagem, nenhum minuto passa de Z = 2,0 e apenas 0,16% dos autores aparece em dois ou mais scripts. **Veredito pericial: H2 — Militância Partidária Massiva e Simétrica** (a coordenação de mensagem está provada; a coordenação de contas, não), com H3 como hipótese residual. Ver §10.8.

---

## 9. Catálogo de Atores Relevantes da Audiência — Priorização Forense

### 9.0 Bases, volumes e a reconciliação do número de autores

O Volume 03 do Motor V2 soma duas bases de naturezas diferentes e, ao somá-las, produz três números que precisam ser lidos com cuidado: **181.591 mensagens**, **95.271 autores** e **61.071 autores de mensagem única**. Nenhum dos três é o retrato de uma base só. A tabela separa tudo antes de qualquer interpretação.

| Base | Mensagens | Autores | Msg/auto | Resolução temporal | Uso probatório neste dossiê |
| :--- | ---: | ---: | ---: | :--- | :--- |
| Comentários permanentes | 12.734 | 6.918 | 1,84 | relativa em dias (`10 days ago` em 90,3%) | temas, curtidas, top-100 |
| Chat ao vivo (replay) | 168.857 | 89.642 | 1,88 | segundos (`video_offset_sec`) | cadência, Regra 4, superchats |
| União — Camadas 3 a 7 | 181.591 | 95.271 | 1,91 | mista | near-duplicates, grafo, ACH |
| Superchats únicos | 4.892 | — | — | segundos | R$ 40.410,92 |
| Recorte do debate | 111.409 | 65.627 | 1,70 | segundos | janela 04:16:30–06:10:38 |

**A reconciliação do 95.271.** Comentários e chat têm **1.289 autores em comum**. A união é, portanto, 6.918 + 89.642 − 1.289 = **95.271**. O dado interessante não é a soma, e sim a interseção pequena: apenas **18,6% dos 6.918 comentaristas** aparecem também no chat. São duas audiências parcialmente distintas, não uma só medida duas vezes — quem comenta depois tende a não ser quem digita durante.

**A reconciliação do 61.071.** O motor conta mensagem única **após a união**, e por isso o número é menor que a soma das duas bases (4.812 + 57.199 = 62.011): 940 autores que enviaram uma única mensagem em uma base enviaram outra na outra e passaram a contar como multi-mensagem. Separadamente, os percentuais são **69,6%** nos comentários e **63,8%** no chat. A base é de cauda longa, não de exército de repetidores: a média é de 1,7 a 1,9 mensagem por autor em todas as combinações.

**Os 479 comentários que faltam.** O metadado declara **13.213** comentários; a mineração recuperou **12.734** (96,4%). A diferença de 479 (3,6%) é compatível com remoção pelo autor, filtro de spam e comentários retidos por moderação entre a publicação e o corte de coleta — **hipótese de coleta, não fato apurado**. Não há como distinguir as três causas no arquivo atual.

**Um artefato do coletor que precisa ser declarado.** Todos os 12.734 comentários vêm com `is_reply=true` e `parent_id=root`. Isso não significa que todos sejam respostas: é artefato de captura, e impede qualquer análise de árvore de respostas neste dossiê. A limitação está registrada e não foi "corrigida" por estimativa.

**Densidade.** O debate durou 6.848 segundos e concentrou **111.409 mensagens** — cerca de **976 msg/min**, contra **222 msg/min** nos 15.497 segundos restantes (4,4 vezes menos). O chat não foi um pano de fundo constante: ele foi um evento dentro do evento.

### 9.1 Os 47 registros da watchlist

A watchlist do Observatório aparece com **47 contas** neste dossiê. Elas respondem por **171 mensagens** — **57 comentários + 114 mensagens de chat** —, o equivalente a **0,094%** das 181.591 mensagens e a **0,049%** dos 95.271 autores. Em dinheiro, **R$ 10,00** de um único superchat, ou **0,025%** dos R$ 40.410,92. A coluna "Msgs" da tabela automática do Volume 03 soma exatamente 171, o que confirma que ela mede **este dossiê** (comentários + chat), e não o histórico da base.

| Conta | IMC (base) | Msgs no dossiê | Composição verificada | Leitura pericial |
| :--- | ---: | ---: | :--- | :--- |
| `@alexandre1891` | 100,0 | 4 | 4 chat | Score máximo da base histórica; volume irrelevante neste vídeo |
| `@Ilvanete47` | 87,0 | 2 | 2 chat | Score alto, presença residual |
| `@Rafael_santos3` | 50,0 | 26 | 23 comentários + 3 chat | Maior volume entre os 47, e ainda assim 0,014% do corpus |
| `@portaldiogoalvino` | 58,0 | 36 | 36 chat | Maior volume de chat do grupo; não comentou |
| `@Cpaladin82` | 59,0 | 13 | 12 chat + 1 comentário | Presença difusa, sem pico |
| `@juan9090yo` | 74,0 | 4 | 4 comentários | Ausente do chat |
| `@diegoalves8792` | 15,0 | 6 | 6 comentários | Ausente do chat |
| `@fabioibafabio` | 59,0 | 1 | 1 superchat de R$ 10,00 | Único gasto monetário do grupo |

Duas leituras precisam ser separadas. Primeiro: **estar na watchlist não é conduta neste vídeo**. O rótulo "Militância Coordenada" da tabela automática é o status do cadastro, não um achado desta apuração — e o caso de `@alexandre1891` mostra o descompasso: IMC 100 e quatro mensagens. Segundo: o volume agregado é tão baixo que os 47 não podem ser tratados como vetor de condução do chat. O uso correto do registro aqui é **flag para auditoria futura**, não inferência de operação.

### 9.2 Volume: quem mais escreve não é quem mais mobiliza

| Base | Top 10 por volume | Mensagens | % da base |
| :--- | :--- | ---: | ---: |
| Comentários | `@arthursilva6957` (52), `@rosimeireferreirarodrigues233` (44), `@clarax9800` (39), `@dilsamaria8496` (38), `@JulianoAzevedo-b7z` (35), `@RafaelaMiclos` (29), `@valdineia682` (27), `@Duzinhobox` (26), `@reginaoliveira3784` (25), `@millatorres6680` (24) | 339 | 2,66% |
| Chat | `@robertosim` (166), `@marcinacurvo3707` (99), `@ederlima7308` (78), `@alexandreaguiar6123` (77), `@alailsoncorreia7265` (75), `@karenprisciladossantosmade3255` (73), `@hermesmiranda0176` (66), `@CristinaAragão-l5z` (65), `@grazielesouza8796` (62), `@sabrinagenu1234` (59) | 820 | 0,49% |
| Debate (chat) | `@anniarnaud8716` (44), `@camera1831` (42), `@rafaelbc672` (23), `@nomoredeppatier` (21), `@deborahsantos2827` (20), `@agnysdrielly9373` (20) | 170 | 0,15% |

A concentração é baixa em qualquer régua. O maior comentarista escreveu 52 mensagens — 0,41% dos comentários; o maior participante do chat, 166 — 0,098% do chat. Mesmo a soma dos dez maiores do chat não chega a meio por cento. **Não existe "conta-âncora" capaz de explicar o volume por si só.**

Há também uma assimetria de regime entre as duas bases: apenas `@JulianoAzevedo-b7z` aparece com destaque em ambas (35 comentários e 59 mensagens de chat). O comentarista típico não é o chat-ativista típico — o que reforça a leitura de duas audiências sobrepostas apenas na margem.

### 9.3 Superchats: quem paga, quanto e com que sinal

| Métrica | Global | Recorte do debate | Leitura |
| :--- | ---: | ---: | :--- |
| Superchats únicos | 4.892 | 4.159 | 85,0% de tudo foi pago durante o debate |
| Valor total | R$ 40.410,92 | R$ 34.676,35 | 85,8% do dinheiro |
| Pagantes únicos | — | 2.641 | Ticket médio de R$ 8,34 |
| Top 10 pagantes | — | R$ 6.003,34 em 36 msgs | 17,3% do total |
| Pagantes ≥ R$ 50 | — | 109 (R$ 18.116,44) | 52,2% do dinheiro |
| Pagantes ≥ R$ 100 | — | 62 (R$ 15.178,54) | 43,8% do dinheiro |

Os superchats são **menos concentrados que as curtidas**: dez pessoas respondem por 17,3% do dinheiro, e são necessários 109 pagantes para passar da metade. A monetização é de classe média de chat, não de um mecenas.

| Pagante | Total | Nº | Horário e teor verificado |
| :--- | ---: | ---: | :--- |
| `@Buracodogalo` | R$ 1.920,00 | 3 | Dois de R$ 800 às `05:56:32` e `06:01:27`, ambos anti-Flávio, mais um de R$ 320 |
| `@edusz` | R$ 700,00 | 2 | R$ 500 às `04:37:18` — "FORA LULA" |
| `@raiphypoubel7313` | R$ 500,00 | 2 | R$ 400 às `04:29:58` — provocação anti-petista |
| `@gloria58santos` | R$ 500,00 | 2 | R$ 500 às `05:07:28` — "FLAVIO BOLSONARO" |
| `@oi_tenta` | R$ 454,60 | 14 | Gotejamento: 14 envios pequenos |
| `@ralphypoubelegofracocomplexado` | R$ 444,44 | 1 | `04:42:29` — comentário meta sobre o público |
| `@PedroCorino` | R$ 417,70 | 3 | Sem teor eleitoral explícito |
| `@valoiscireno` | R$ 400,00 | 4 | Distribuído |
| `@lucasrotterdan5100` | R$ 346,60 | 4 | Distribuído |
| `@lilnando175` | R$ 320,00 | 1 | Envio único |

A leitura de sinal é **mista, não monolítica**: o maior gasto é anti-Flávio (R$ 1.920,00), o segundo é anti-Lula (R$ 700,00) e os dois seguintes são pró-Flávio (R$ 500,00 cada). O dinheiro do chat não elegeu um lado — pagou para aparecer.

*Nota de base:* o arquivo `_superchats.json` tem **5.093 registros**, mas 211 são `adesivo_pago` (figurinha paga), não superchat. Somados, eles acrescentam R$ 768,47 (172 no debate, R$ 673,89). Todos os números desta seção usam apenas `tipo=superchat`, para não inflar a métrica.

### 9.4 Cruzamento cross-video: a audiência que a base não conhecia

O banco [`dados/banco_perfis_audiencia.db`](file:///c:/Users/Henrique/Documents/Observatório/dados/banco_perfis_audiencia.db) tem **83.918 perfis** em `perfis_autores` (83.916 nomes únicos normalizados). Cruzando os 89.642 autores do chat com esse histórico, o resultado é **1.625 correspondências (1,81%)**, responsáveis por **4.135 mensagens (2,45% do chat)**.

| Arquétipo na base histórica | Contas | % das 1.625 |
| :--- | ---: | ---: |
| Espectador Esporádico / Casual | 1.022 | 62,9% |
| Fã Devoto / Monobolha | 471 | 29,0% |
| Super-Comentarista Comunitário | 59 | 3,6% |
| Espectador Transversal / Debate Público | 43 | 2,6% |
| Militante Coordenado / Watchlist | 21 | 1,3% |
| Invasor de Bolha / Crítico Cross-Canal | 9 | 0,6% |

Dos 1.625, apenas **7** têm histórico em 5 ou mais vídeos e **nenhum** chega a 20; **21** têm IMC ≥ 50 e **2** têm IMC ≥ 80. O canal predominante é a própria Band (451), seguida de g1 (214), 3 Irmãos (189) e Flow (177). A conclusão é desconfortável para quem trata chat como "bolha": **98,2% dos autores deste chat não estavam no histórico de 83,9 mil perfis**. O debate trouxe gente nova, não o núcleo já mapeado. Isso limita qualquer inferência sobre a "audiência habitual" da Band e obriga a tratar esta base como amostra nova.

### 9.5 Auditoria do rótulo "8.538 perfis suspeitos"

O motor classifica **8.538 perfis (9,5% dos 89.642)** como suspeitos por alto volume combinado a single-topic ratio acima de 70%. O número é um **triagem**, não um veredito, e três medidas o relativizam:

| Medida | Valor | Efeito sobre o rótulo |
| :--- | ---: | :--- |
| Autores com uma única mensagem | 57.199 (63,8%) | Não há volume a ser "alto" para a maioria |
| Média de mensagens por autor do slogan "Bora Lula" | 1,15 | O slogan é replicado por muitos, não por poucos |
| Autores em ≥ 2 scripts coordenados | 140 (0,16%) | A rede é larga e rasa, não concentrada |
| Pares near-duplicate (J ≥ 0,75) | 55.948 | Inflado por slogans curtos |
| Grupos near-duplicate | 3.736 | Idem |
| Scripts confirmados / suspeitos | 2.055 / 3.139 | Confirmado = variante replicada, não autoria |
| Scripts de cópia exata | 916 | O núcleo duro é menor |
| Ruído filtrado | 6 | Irrelevante |

O problema metodológico é o tamanho do texto. "Bora Lula" tem nove caracteres; com Jaccard ≥ 0,75, duas variações triviais viram "quase-duplicata". Isso é ótimo para detectar **slogan**, e fraco para detectar **operação**. O próprio grafo entrega a escala real: **4 frases coordenadas, 2.794 nós e 2.934 arestas**, com 140 atores multi-frase. Numa operação centralizada de astroturfing, o cruzamento entre scripts seria a regra, não a exceção de 0,16%.

### 9.6 Priorização operacional

| Prioridade | Grupo | n | Por que monitorar |
| :---: | :--- | ---: | :--- |
| **P1** | 47 contas da watchlist | 47 | Já cadastradas; 171 msgs e R$ 10 neste vídeo; checar reincidência cross-video |
| **P1** | 140 autores multi-script | 140 | Único grupo com evidência de repertório repetido em mais de um script |
| **P2** | Top 10 pagantes | 10 | R$ 6.003,34; alto poder de pauta e de exposição |
| **P2** | 21 perfis com IMC ≥ 50 no cross-match | 21 | Histórico + presença aqui; amostra pequena, mas rastreável |
| **P3** | Top 100 comentários por curtida | 100 | Define a agenda percebida (formato e checagem) |
| **P3** | 8.538 "suspeitos" | 8.538 | Triagem em massa; sem valor probatório individual |

O erro a evitar é inverter a ordem: priorizar os 8.538 porque o número é grande, e ignorar os 140 porque o número é pequeno. Em coordenação, o que importa não é a massa — é a **repetição de repertório entre scripts diferentes**, e ela está em 0,16% dos autores.

---

## 10. Inclinação Política e Comportamento do Público

### 10.0 Régua declarada dos instrumentos

| Instrumento | Base | Método | Limite declarado |
| :--- | :--- | :--- | :--- |
| **I1 — Temas** | 12.734 comentários | léxico multirrótulo | não lê ironia nem negação |
| **I2 — Polos** | 12.734 comentários | classificador lexical de candidato | "neutro" inclui o que o léxico não classificou |
| **I3 — Curtidas** | 88.093 curtidas | peso por mensagem | curtida não é voto nem concordância |
| **I4 — Top-100** | 100 comentários | leitura manual integral | amostra enviesada para o topo |
| **I5 — Superchats** | 4.159 pagos / R$ 34.676,35 | valor declarado | dinheiro não representa a audiência |

Nenhum instrumento foi aplicado aos 12.734 comentários por leitura manual integral. O que é manual é o **top-100 por curtidas**; o resto é léxico e precisa ser lido como aproximação. A distinção importa: as conclusões fortes deste capítulo vêm do top-100 e dos superchats, não do classificador.

### 10.1 Mapa temático (I1)

| Tema | Mensagens | Curtidas | Curtidas/msg | Leitura |
| :--- | ---: | ---: | ---: | :--- |
| Flávio | 4.152 | 40.686 | 9,80 | Menos mensagens, muito mais curtidas |
| Lula | 4.275 | 21.295 | 4,98 | Mais mensagens, metade da tração por mensagem |
| Formato do debate | 1.505 | 13.222 | 8,79 | Tema com tração alta e não eleitoral |
| Corrupção | 903 | 4.232 | 4,69 | Pauta clássica, tração média |
| Mentira / checagem | 637 | 2.695 | 4,23 | Tração média, mas altíssima no topo |
| Pesquisa / voto | 597 | 2.232 | 3,74 | Convocação de voto, não argumento |
| Ambos os candidatos | 457 | 836 | 1,83 | Rejeição simétrica |
| Segurança | 408 | 945 | 2,32 | Pauta citada, pouco elaborada |
| Economia | 267 | 329 | 1,23 | Quase invisível no comentário |
| Saúde | 241 | 404 | 1,68 | Idem |

Temas são multirrótulo: a soma passa de 12.734. Duas coisas chamam atenção. Primeiro, **economia e saúde — os dois eixos em que os candidatos passaram mais tempo — são os temas menos comentados**. Segundo, o **formato do debate** tem mais mensagens que corrupção e cerca de **sete vezes** as curtidas por mensagem de economia (8,79 contra 1,23). O público comentou o programa, não só os personagens.

### 10.2 Posicionamento lexical (I2)

| Polo declarado | Mensagens | % | Curtidas | % das curtidas | Curtidas/msg |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Neutro / não classificado | 5.757 | 45,2% | 40.027 | 45,4% | 6,95 |
| Pró-Lula | 2.825 | 22,2% | 7.380 | 8,4% | 2,61 |
| Pró-Flávio | 2.702 | 21,2% | 26.771 | 30,4% | 9,91 |
| Ambos / rejeição dupla | 1.450 | 11,4% | 13.915 | 15,8% | 9,60 |

O ponto não é o volume — pró-Lula e pró-Flávio estão empatados em mensagens (2.825 contra 2.702, diferença de 4,6%). O ponto é a **tração**: um comentário pró-Flávio recebe, em média, **3,8 vezes** mais curtidas que um pró-Lula. A audiência que comenta é numericamente equilibrada; a que **curte** é desproporcionalmente pró-Flávio. Como curtida é gesto público de baixo custo, o dado mede intensidade de engajamento do núcleo, não intenção de voto.

### 10.3 Top-100 por curtidas (I4): o formato vence os candidatos

| Categoria (leitura manual) | Mensagens | Curtidas | Curtidas/msg | % das curtidas do top-100 |
| :--- | ---: | ---: | ---: | ---: |
| Formato / plateia / regras | 33 | 17.731 | 537 | 37,7% |
| Voto / candidato | 49 | 15.995 | 326 | 34,0% |
| Checagem / mentira | 8 | 10.562 | 1.320 | 22,5% |
| Outro | 10 | 2.727 | 273 | 5,8% |
| **Formato + checagem** | **41** | **28.293** | **690** | **60,2%** |

Quarenta e uma mensagens sobre **como o debate foi conduzido ou deveria ser checado** somam 60,2% de todas as curtidas do top-100. As oito mensagens de checagem, sozinhas, têm a maior média por mensagem de toda a amostra: **1.320 curtidas cada**. O público não elegeu um vencedor — ele **pautou o formato**.

Os textos exatos confirmam:

| Curtidas | Autor | Texto literal |
| ---: | :--- | :--- |
| 5.600 | `@teteu4026` | *"EM QUE VC VAI VOTAR? / FLÁVIO - Curte / LULA - Comenta"* |
| 4.400 | `@anagabrielagy` | *"Deveria ter uma checagem ao vivo de fake news"* |
| 3.800 | `@ElektraMorgan` | *"Debates necessitam urgentemente de checagem de fatos ao vivo! O formato atual está muito ruim!!!"* |
| 3.500 | `@claricespindulamarcal4835` | *"Não deveria ter platéia. Falta de respeito"* |
| 1.700 | `@James-vw3md` | *"A presença da plateia prejudicou. Virou bagunça."* |
| 1.600 | `@KettyyyKc` | *"Pra que plateia? Pra que esse circo todo? Pq não só os candidatos e os intermediadores? Que circo total!"* |
| 1.200 | `@lucianossmartins` | *"A parceria com o google deveria ter sido para checagem de fake news..... nao pra ver trend topics"* |

O primeiro lugar é uma **convocação de voto** disfarçada de enquete — e o formato "Curte / Comenta" é justamente o que fabrica engajamento. Do segundo ao sétimo, todos os destaques são **crítica de formato**. É a inversão mais importante do dossiê: o comentário mais curtido pede voto; os seis seguintes pedem regra, plateia e checagem.

### 10.4 A oligarquia de curtidas

| Métrica | Valor | Leitura |
| :--- | ---: | :--- |
| Curtidas totais | 88.093 | Base de 12.734 comentários |
| Top 10 comentários | 25.061 (28,4%) | 0,08% dos comentários concentra quase um terço das curtidas |
| Top 21 comentários | 30.564 (34,7%) | A curva não desce |
| Comentários com zero curtida | 55,3% | Metade da base não recebeu nenhum gesto |
| Comentário mais curtido | 5.600 | 6,4% de todas as curtidas em uma única mensagem |

A distribuição é de cauda longa extrema. Isso tem uma consequência prática para qualquer leitura de "audiência": **contar comentários mede participação; contar curtidas mede amplificação**. As duas réguas dão vencedores diferentes — e nenhuma delas é voto.

### 10.5 Formato contra substância

O público foi explícito sobre o que queria e o que rejeitou. A ordem das curtidas do top-100 mostra três demandas, nesta sequência: **checagem ao vivo**, **menos plateia** e **regras claras**. Todas as três são demandas de **formato**, não de programa de governo.

O debate respondeu mal às três. A plateia permaneceu e foi citada por ambos os candidatos como fator de pressão. A checagem não existiu: a emissora fez parceria com o Google para tendências, não para verificação — exatamente a crítica de 1.200 curtidas. E as regras foram lembradas apenas às `05:42:17`, quando o mediador precisou explicitar que "os candidatos podem circular livremente pelo palco, mas queria pedir que não atrapalhassem a resposta um candidato do outro, ou seja, circulem, não há proibição nenhuma nesse sentido". A regra existia; a aplicação, não.

O contraste com a audiência é o achado: enquanto o palco discutia dívida, INSS e segurança, o chat pedia **verificação**. As 8 mensagens de checagem do top-100 (10.562 curtidas) valem mais, em engajamento, do que as 49 de voto (15.995) por uma margem de quatro vezes na média.

### 10.6 Cadência do chat e a Regra 4 (sincronização fala ↔ chat)

O recorte do debate tem **6.848 segundos**, divididos em **115 baldes de 1 minuto** a partir de `04:16:30`. A estatística:

**Gate temporal da Camada 1:** `resolucao_mediana_seg = 1` · `cadencia_valida = true` · janela de 60 s. Fundamento: timestamps de segundos reais (`video_offset_sec`).

| Métrica | Valor |
| :--- | ---: |
| Média por minuto | 968,8 mensagens |
| Desvio-padrão | 93,6 mensagens |
| Máximo | 1.139 mensagens (balde `04:40:30–04:41:29`) |
| Z-score do máximo | **1,82** |
| Minutos com Z > 2,0 | **0** |
| Minutos com Z > 3,0 | **0** |

**Não houve rajada coordenada.** Um chat sob ataque orquestrado produz picos com Z > 3; este produziu um máximo de 1,82 — a 1,8 desvio-padrão da média. A densidade foi alta e **uniforme** — típica de audiência grande e engajada, atípica de enxame sincronizado.

O pico por segundo, porém, é localizável: **`04:40:54`, com 46 mensagens de 46 autores distintos**. O instante coincide com a troca mais agressiva do bloco: aos `04:40:31` a transcrição registra "Corrupto tem Partido dos Trabalhadores, PT." e aos `04:40:47`, "Ele deve ter deve ter se preparado para mentir pior do que o pai." O chat reagiu ao **ataque pessoal**, não a um chamado de campanha — e reagiu de forma distribuída (46 autores para 46 mensagens, sem repetidor dominante).

É a aplicação possível da Regra 4 neste objeto: a sincronização existe no **segundo**, mas o que ela mostra é reação orgânica a um evento de fala, não coordenação de mensagem.

### 10.7 Inclinação do dinheiro (I5)

| Polo declarado do pagante | Superchats | % | Valor | % do valor | Ticket médio |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Neutro / não classificado | 2.011 | 48,4% | R$ 13.070,50 | 37,7% | R$ 6,50 |
| Pró-Flávio | 1.049 | 25,2% | R$ 9.877,07 | 28,5% | R$ 9,42 |
| Pró-Lula | 789 | 19,0% | R$ 7.122,45 | 20,5% | R$ 9,03 |
| Ambos / rejeição dupla | 310 | 7,5% | R$ 4.606,33 | 13,3% | R$ 14,86 |
| **Total** | **4.159** | **100%** | **R$ 34.676,35** | **100%** | **R$ 8,34** |

O dinheiro confirma a assimetria das curtidas, com sinal invertido em relação ao volume: o polo pró-Flávio é **menor em mensagens, maior em dinheiro** (R$ 9.877 contra R$ 7.122) e tem ticket médio quase idêntico ao pró-Lula (R$ 9,42 contra R$ 9,03). A diferença não é de generosidade individual — é de **tamanho do núcleo disposto a pagar**. O maior ticket médio, porém, é do polo "ambos" (R$ 14,86), o que sugere que a rejeição dupla é mais rentável por pessoa que a militância.

### 10.8 O duelo de slogans e a reconciliação do ACH

Os slogans dominantes, medidos por ocorrência e por autores distintos:

| Slogan / núcleo | Ocorrências | Autores | Occ/auto | Campo |
| :--- | ---: | ---: | ---: | :--- |
| "Bora Lula" | 4.799 | 4.170 | 1,15 | Pró-Lula |
| "#lulavaivencer" (variantes) | 3.259 | 2.027 | 1,61 | Pró-Lula |
| "Flávio Bolsonaro 22" | 1.839 | 1.256 | 1,46 | Pró-Flávio |
| "#ExplicaOCasoAnaElisaFlavio" | 1.389 | 1.124 | 1,24 | Anti-Flávio |
| "Flávio 22" | 1.313 | 1.036 | 1,27 | Pró-Flávio |
| "#ExplicaAMansaoFlavio" | 1.309 | 986 | 1,33 | Anti-Flávio |
| "#ProsperidadeSoComLula" | 1.005 | 780 | 1,29 | Pró-Lula |
| "@abreosigiloflavio" | 947 | 761 | 1,24 | Anti-Flávio |

A razão ocorrências/autores entre **1,15 e 1,61** é a medida mais importante do capítulo: cada slogan é enviado, em média, por **uma pessoa uma vez**. Um exército de contas controladas produziria razões muito mais altas — a mesma conta repetindo o mesmo texto dezenas de vezes. E os dois campos usam o mesmo método: o "Bora Lula" (4.170 autores) tem o espelho funcional no "Flávio Bolsonaro 22" (1.256) e no "Flávio 22" (1.036). **A militância é simétrica**, não uma operação de um lado só.

Recontagem independente da matriz ACH do Motor V2:

| Evidência | H1 Orgânica | H2 Militância | H3 Coordenação | Fundamento da recontagem |
| :--- | :---: | :---: | :---: | :--- |
| 2.055 frases quase-idênticas (J ≥ 0,75) | C | C | C | Slogan curto converge por si; não separa as três |
| 916 scripts de cópia exata multi-autor | I | C | C | Cópia exata em escala é difícil de explicar sem repertório compartilhado |
| 8.538 perfis de alto volume e monotopia | I | C | I | Sem rajadas (Z máx. 1,82) e com 63,8% de autores de uma mensagem, o padrão é militância massiva, não conta controlada |
| 6.226 mensagens com entropia < 2,2 bits | C | C | C | Palavra de ordem curta tem baixa entropia por construção |
| 140 autores em ≥ 2 scripts (0,16%) | C | C | I | Coordenação central produziria cruzamento muito maior |
| **Inconsistências** | **3** | **0** | **2** | **H2 vence; H3 fica como residual** |

O motor automático atribui **99% a H3** porque trata as cinco evidências como consistentes com coordenação e nenhuma como inconsistente. A recontagem não encontra essa robustez: **H2 (militância partidária massiva e simétrica) tem zero inconsistências**, H1 cai em três e H3 cai em duas. H3 **não está excluída** — está rebaixada a hipótese residual, porque o corpus não permite descartar um núcleo pequeno de contas coordenadas dentro de uma multidão orgânica. O que o corpus permite dizer é que **a coordenação de mensagem está provada e a coordenação de contas não**.

### 10.9 O que a inclinação muda na leitura do dossiê

1. **A audiência julgou o formato, não os candidatos.** 60,2% das curtidas do top-100 foram para críticas de condução e checagem. Qualquer leitura de "vencedor do debate" a partir do chat ignora o principal sinal.
2. **O engajamento é assimétrico, mas o volume é paritário.** Pró-Lula comenta mais; pró-Flávio é mais curtido e paga mais. As duas réguas medem coisas diferentes e não devem ser somadas.
3. **Não há evidência de ataque coordenado no chat.** Zero minutos com Z > 2, média de 1,15 a 1,61 mensagem por autor de slogan e apenas 0,16% de autores multi-script apontam para militância massiva simétrica.
4. **O pico emocional é orgânico.** `04:40:54`, 46 mensagens de 46 autores, alinhado ao ataque pessoal de `04:40:31` e `04:40:47` — reação distribuída, não convocação.
5. **A base de 83,9 mil perfis não explica este chat.** 98,2% dos autores são novos. O Observatório precisa coletar este canal de forma contínua se quiser medir reincidência.
6. **O que o público pediu — checagem ao vivo — é exatamente o que o formato não entregou.** É a ponte entre este volume e o Volume 02: a demanda da audiência coincide com a falha probatória do debate.
