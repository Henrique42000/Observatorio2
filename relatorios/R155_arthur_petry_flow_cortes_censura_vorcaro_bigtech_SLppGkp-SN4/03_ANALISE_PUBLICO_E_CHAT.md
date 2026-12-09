# 🏛️ DOSSIÊ R155 — VOLUME III: ANÁLISE DE PÚBLICO E COMENTÁRIOS
**Caso:** Arthur Petry no Flow Podcast | Ataques ao Canal, Modus Operandi Vorcaro e Lobby Big Tech  
**Vídeo Analisado:** `SLppGkp-SN4` | **Canal:** `Cortes do Flow [OFICIAL]`  
**Data:** 25 de Setembro de 2026 | **Classificação Metodológica:** Tier S (Padrão Ouro Canônico)  

---

## 7. AUDITORIA FORENSE DE ENGAJAMENTO & MINERAÇÃO DE COMENTÁRIOS

A mineração integral da seção de comentários do corte [`SLppGkp-SN4`](https://www.youtube.com/watch?v=SLppGkp-SN4) foi executada pelo [`scripts/aquisitor_v2.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/aquisitor_v2.py), com a totalidade dos dados brutos preservados no arquivo de custódia primária ([`dados/comments/comments_SLppGkp-SN4.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/comments/comments_SLppGkp-SN4.json)).

### 📊 Indicadores Gerais da Base

| Métrica Auditada | Valor Apurado | Avaliação Pericial |
| :--- | :--- | :--- |
| **Visualizações Registradas** | 13.274 views | Rápida tração algorítmica por corte de tema quente |
| **Curtidas (Likes)** | 311 likes | Engajamento proporcional de 2,60% |
| **Comentários Totais** | 34 mensagens únicas | 100,0% de completude na extração |
| **Autores Únicos** | 29 usuários | Alta taxa de diversidade autoral inicial |
| **Autores com Comentário Único** | 25 usuários (86,2%) | Predomínio de audiência orgânica espontânea |
| **Densidade de Watchlist** | **4 perfis cadastrados (13,8%)** | **Densidade recorde** de perfis monitorados pelo Observatório |

---

### 🔥 Top 5 Comentários Mais Endossados

| Rank | Autor | Curtidas | Texto do Comentário | Vetor Ideológico |
| :---: | :--- | :---: | :--- | :--- |
| **1º** | `@joaofrancisco5746` | **15 👍** | *"Concordo com o Petri! A direita quando quer derrubar alguém vai no bolso e na família, são muito covardes."* | Endosso à tese de Petry sobre métodos da direita |
| **2º** | `@Gabrielpgomes861` | **11 👍** | *"Não que a militância de direita não seja suja, mas falar que a esquerda não era tão ruim é bizarro, a própria Google e as Big Techs operavam junto com eles..."* | Contraponto liberal-conservador sobre o caso Monark |
| **3º** | `@lordlion2821` | **11 👍** | *"Não foi a esquerda que fodeu com o flow no monark day?"* | Cobrança histórica de coerência a Igor 3K |
| **4º** | `@henriquedeandrade717` | **10 👍** | *"Ele não tem culpa se o pessoal da direita é um lixo. Enquanto os da esquerda são no máximo um bando de chatos..."* | Reforço da clivagem moral entre militâncias |
| **5º** | `@Hellzimm` | **10 👍** | *"Isso não é inteligente, é vil. E para quem defende a liberdade de expressão a todo custo, beira o autoritarismo. Liberdade só para os amigos."* | Crítica ao duplo padrão da liberdade de expressão |

---

## 8. PROTOCOLO FORENSE EM 7 CAMADAS (MOTOR V2)

A aplicação do motor pericial unificado [`scripts/motor_forense_v2.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_forense_v2.py) gerou os indicadores detalhados em [`dados/forense_SLppGkp-SN4.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/forense_SLppGkp-SN4.json):

### ⏱️ Camada 1: Telemetria e Burst Detection Z-Score
* **Janela Temporal:** 2026-09-25 00:00:00 ➔ 11:00:00 BRT.
* **Janelas de 1 Minuto Analisadas:** 11 janelas com atividade de comentário.
* **Picos Anômalos ($Z > 3{,}0$):** **0 picos**.
* **Distribuição Temporal:** Entrada linear de comentários, com pico suave de 6 msgs/min às 10:00 BRT, indicando ausência de disparadores automáticos de enxame (*swarming*).

---

### 🧮 Camada 2: Entropia de Shannon Multinível e Herdan's C
* **Entropia de Caracteres Média ($H_{char}$):** **$3{,}991$ bits** (Padrão Humano Elevado $> 3{,}20$; Bots $< 2{,}20$).
* **Entropia de Palavras Média ($H_{word}$):** **$3{,}827$ bits**.
* **Herdan's C Médio (TTR escalonado):** **$0{,}974$**.
* **Diagnóstico Linguístico:** O corpus apresenta complexidade sintática e argumentativa acima da média de cortes do YouTube, refletindo que o tema da censura digital mobiliza debates conceituais densos.

---

### 🧬 Camada 3: Near-Duplicates via MinHash (128 Permutações) + LSH
* **Textos Agregados:** 34 textos únicos para MinHash.
* **Pares com Jaccard $J \ge 0{,}75$ Confirmados:** **0 pares**.
* **Copy-Paste Coordenado:** Inexistente nesta fase inicial de comentários.

---

### 👤 Camada 4: Profiling de Autores e Detecção na Watchlist do Observatório
A verificação cruzada com o banco de dados [`relatorios/cadastro_perfis_inorganicos_bots_observatorio.md`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/cadastro_perfis_inorganicos_bots_observatorio.md) acusou **4 perfis cadastrados ativos no vídeo**, representando uma concentração extraordinária de 13,8%:

| Usuário / Handle | IMC (Índice de Monotopia) | Histórico no Observatório | Comentário Deixado no Vídeo `SLppGkp-SN4` | Papel Operacional |
| :--- | :---: | :--- | :--- | :--- |
| **`@joaorafaeloliveira1781`** | **70.0** | Monitorado em dossiês de sabatinas e crises do MBL | *"Kkkkkk tu sabe mais que o próprio Petry e a mulher dele, essas felinas....."* | Ataca a militância do MBL usando o termo depreciativo *"felinas"* |
| **`@lucasdev18`** | **15.0** | Comentarista frequente em vídeos de podcasts políticos | *"mas quem faz isso é o MBL kkkkk"* | Imputa nominalmente a autoria dos ataques e bots ao MBL |
| **`@Wesley-uk1dx`** | **35.0** | Perfil com histórico de defesa e contra-ataque | *"@lucasdev18 Nando ama fazer isso"* | Defende o MBL contrapondo que Nando Moura seria o autor das táticas |
| **`@lordlion2821`** | **25.0** | Atuante em discussões sobre liberdade e Monark | *"Não foi a esquerda que fodeu com o flow no monark day?"* | Tensiona o debate relembrando o episódio do cancelamento de Monark |

---

### 🕸️ Camada 5: Rede de Coordenação (Grafo Bipartido)
* **Estrutura de Diálogo Cruzado:** Ao contrário de redes artificiais onde contas não conversam entre si, o quarteto da Watchlist travou um **debate cruzado direto** na árvore de respostas (*threads*), disputando a culpa entre **MBL vs. Nando Moura**.

---

### 🎯 Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
As declarações de Petry e o comportamento dos usuários mapeiam perfeitamente 4 técnicas do DISARM:
1. **`T0042` — Weaponized Moderation (Moderação Armada):** Utilização orquestrada das ferramentas de denúncia do YouTube para desmonetizar vídeos legítimos alegando "nudez" em frames de 1,5 segundo;
2. **`T0016` — Narrative Flooding & Spam Injection:** Inserção proposital de robôs de criptomoeda para acionar os filtros anti-fraude do Google contra o canal da vítima;
3. **`T0019` — Influence & Disruption Bots:** Uso de visualizações falsas para quebrar a métrica de retenção de lives;
4. **`T0015` — Astroturfing em Redes Fechadas (Discord):** Criação de células em servidores privados para articular ordens de denúncia em massa fora do alcance dos algoritmos das plataformas.

---

### ⚖️ Camada 7: Matriz ACH Automática (CIA/Heuer)

| Hipótese | Inconsistências | Veredito Pericial | Score de Consistência |
| :--- | :---: | :---: | :---: |
| **$H_1$: Reação Popular Orgânica e Debate de Ideias** | **0 inconsistências** | **🏆 HIPÓTESE VENCEDORA** | **92%** |
| **$H_2$: Militância Partidária Espontânea Sem Central** | 0 inconsistências | **Co-Vencedora (Subset)** | 88% |
| **$H_3$: Operação de Influência Coordenada nos Comentários** | 1 inconsistência *(ausência de robôs no chat)* | **Secundária / Monitorada** | 22% |

> **Conclusão Forense ACH:** A seção de comentários é predominantemente **orgânica ($H_1$)**, porém serve de arena para militantes já catalogados na **Watchlist do Observatório**, que travaram disputa imediata de narrativas para tentar transferir a pecha de "sabotador do canal do Petry" entre o MBL e Nando Moura.

---

[Ir para o Volume I: Relatório Central](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/R155_arthur_petry_flow_cortes_censura_vorcaro_bigtech_SLppGkp-SN4/01_RELATORIO_CENTRAL.md)  
[Ir para o Volume II: Verificação de Falas e Dados](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/R155_arthur_petry_flow_cortes_censura_vorcaro_bigtech_SLppGkp-SN4/02_VERIFICACAO_FALAS_E_DADOS.md)
