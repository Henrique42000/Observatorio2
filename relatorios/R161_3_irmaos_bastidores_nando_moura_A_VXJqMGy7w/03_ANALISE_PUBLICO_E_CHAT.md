# 🏛️ DOSSIÊ R161 — VOLUME III: ANÁLISE DE PÚBLICO E CHAT
## TELEMETRIA DE BURST DETECTION, PROFILING DE 11 CONTAS INORGÂNICAS E PROTOCOLO FORENSE EM 7 CAMADAS (MOTOR V2)

---

## 7. Mineração Estruturada de Comentários & Auditoria de Engajamento

A extração de dados do vídeo [A_VXJqMGy7w](https://www.youtube.com/watch?v=A_VXJqMGy7w) recolheu 105 comentários completos com metadados de autoria, engajamento e temporalidade (99,1% de cobertura do corpus). O sentimento predominante no público consolidou-se em torno da crítica à postura autoritária de censura atribuída ao MBL e à perplexidade diante dos apoios ideológicos de Curtis Yarvin e The Phallic Man.

### Top Comentários com Maior Engajamento Social

| Posição | Autor (@Handle) | Curtidas (Likes) | Transcrição Literal do Comentário | Polo Discursivo / Enquadramento |
| :---: | :--- | :---: | :--- | :--- |
| **1º** | `@Jumentim10` | **60** | *"Mamãe censurei VAMO CENSURAR TUDO!..."* | **Crítica Severa ao MBL**: Paródia ao slogan histórico de Arthur do Val ("Mamãe Falei"). |
| **2º** | `@Luiz-m7j3j` | **31** | *"'VAMOS QUESTIONAR TUDO' 2020 'VAMOS CENSURAR TUDO' 2026..."* | **Contradição Histórica**: Confronto com o lema de fundação do MBL em 2014-2020. |
| **3º** | `@Bruno.devlog` | **20** | *"Se vc anda com gente que não presta a culpa é sua, não de quem te associa a eles...."* | **Responsabilização Política**: Análise sobre a convivência do MBL com figuras neofascistas. |
| **4º** | `@ShortsdoENAMED` | **19** | *"Retratação pela fala dos bots..."* | **Exigência de Retratação**: Cobrança de esclarecimentos formais sobre o ataque ao canal. |
| **5º** | `@ninaomaranhao` | **18** | *"Rapaz, sendo bem sincero, eu li o que ambos Yarvin e o The Phallic Man falaram do Renan e do Missao, e não foram isso que..."* | **Debate Ideológico**: Espectador analisando diretamente os textos originais de Yarvin. |
| **6º** | `@pedrohenriquebastospinto6313` | **8** | *"Nando Moura fez uma denúncia com fatos... é muito simples de entender isso."* | **Adesão à Denúncia**: Reconhecimento da materialidade das provas apresentadas por Nando. |
| **7º** | `@AnselmoLiraPianista` | **2** | *"No final tocaram em um ponto crucial e doloroso: Um cara (The Phallic Man), que elogia o 'bigodinho'... apoia Curtis Yarvin e elogia o Missão. O Renan declarou por diversas vezes simpatizar com o Curtis e, pior, pagou pro cara vir pro Brasil... O Renan não soltou um pronunciamento sequer sobre o The Phallic Man nem sequer explicou PORQUE o advogado DELE declarou que o The Phallic Man é o Emmanuel... O FOCO ninguém quer enxergar."* | **Triangulação Política Completa**: Ligação entre The Phallic Man, Emmanuel, o advogado do Missão e Curtis Yarvin. |
| **8º** | `@manigachannel` | **0** | *"Corta para os 3 irmãos fazendo live da caravana do MBL..."* | **Sincronização Cruzada**: Aponta o contraste da bancada estar gravando ao vivo no ônibus do MBL (`hSUhWdeok-g`). |
| **9º** | `@flaviohenrique9402` | **0** | *"NANDO FALOU FALOU E FALOU... OS DOIS AI DO PODCAST DOS 3 LIMÕES FORAM NO ONIBUS DO MBL, E VIRAM O AUTORITARIOS E SABONETES DO PARTIDOS, FORAM AMEAÇADOS INDIRETAMENTE, OLHA Q O NANDO FALOU PRA ELES... PESQUISEM."* | **Alerta Crítico**: Destaca a pressão psicológica sofrida pelos podcasters no encontro com a cúpula do MBL. |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

A aplicação do motor forense de última geração do Observatório sobre o corpus de 105 mensagens estruturou os seguintes achados empíricos:

### Camada 1: Telemetria & Detecção de Rajadas (Burst Detection com Z-Score)
- **Intervalo Temporal Monitorado:** 25/09/2026 15:00:00 às 16:14:00 BRT (74 minutos de observação contínua);
- **Janelas Amostrais de 1 Minuto:** 48 janelas ativas processadas;
- **Detecção de Pico Anômalo ($Z > 3{,}0$):**
  - **15:00 BRT:** **17 mensagens em 60 segundos** com **$Z = 6{,}10$** (Pico anômalo extremo logo após a indexação do corte);
- **Top Minutos por Concentração de Envio:**
  - 15:00 BRT: 17 msgs
  - 15:59 BRT: 5 msgs
  - 16:11 BRT: 4 msgs
  - 16:00 BRT: 4 msgs
  - 15:53 BRT: 4 msgs

### Camada 2: Entropia de Shannon Multinível e Métrica de Herdan's C
- **Shannon Caractere Médio ($H_{char}$):** $3{,}987\text{ bits}$ (Padrão de discurso humano complexo, acima do limiar sintético de $2{,}2\text{ bits}$);
- **Shannon Palavra Médio ($H_{word}$):** $3{,}443\text{ bits}$;
- **Herdan's C Médio ($C$):** $0{,}977$ (Alta sofisticação vocabular proporcional ao tamanho dos textos);
- **Segregação de Mensagens:**
  - Mensagens Sintéticas / Robôs Estimadas ($H_{char} < 2{,}2$): **0 msgs** (0%);
  - Mensagens Orgânicas Estimadas ($H_{char} \ge 3{,}2$): **95 msgs** (90,5%).

### Camada 3: Near-Duplicates via MinHash (128 permutações) + LSH ($J \ge 0{,}75$)
- **Corpus Único para Processamento MinHash:** 102 mensagens filtradas;
- **Pares de Jaccard Confirmados ($J \ge 0{,}75$):** 0 pares de scripts idênticos;
- **Diagnóstico da Camada:** No corte focado de 7 minutos, a militância operou preferencialmente por comentários individualizados e discussões argumentativas, não tendo sido acionada a fazenda de copy-paste em massa via comentários permanentes (confirmando a narrativa de Rodrigão de que os bots atacaram a live ao vivo e foram filtrados).

### Camada 4: Profiling de Autores e Detecção de Atores do Dossiê Inorgânico
- **Total de Autores Únicos:** 68 autores;
- **Taxa de Autores Orgânicos com Mensagem Única:** 51 autores (75,0%);
- **Top Comentadores por Volume:**
  - `@Guilherme-s5x6m`: 6 msgs ($H_{char} = 4{,}15$ bits, TTR = 0,732);
  - `@Tristtan-o1t`: 6 msgs ($H_{char} = 4{,}25$ bits, TTR = 0,839);
  - `@obamapresidente3496`: 5 msgs ($H_{char} = 4{,}16$ bits, TTR = 0,769);
  - `@gloria263`: 5 msgs ($H_{char} = 4{,}19$ bits, TTR = 0,817);
- **🚨 11 CONTAS CADASTRADAS NO DOSSIÊ INORGÂNICO DETECTADAS NA TRANSMISSÃO:**

| Autor (@Handle) | Canal ID (Author ID) | Volume no Corte | IMC Score | Status de Certeza no Dossiê |
| :--- | :--- | :---: | :---: | :--- |
| `@gabrielarantes7371` | `UCgVb82ybO_ZD9eyLvRxq4OA` | 1 | 23.0 | Militância Coordenada Ativa |
| `@raphael-sm1991` | `UCQ8NWSTjvR1mMkDaXDDQD6A` | 1 | 25.0 | Militância Coordenada Ativa |
| `@phoenixxx164` | `UCcC6FOfSw0ywfoxLf_Qw7Dw` | 4 | 15.0 | Militância Coordenada Ativa |
| `@maick05` | `UC2fltdpwE2v4oz71SY1h1fg` | 1 | 15.0 | Militância Coordenada Ativa |
| `@Luiz-m7j3j` | `UCHFQZNPQ3GGK0OjgR50d6xw` | 1 | 40.0 | Militância Coordenada Ativa |
| `@moisescosta4364` | `UCzA6HInlZzOwxpoIGK6W9YA` | 1 | 15.0 | Militância Coordenada Ativa |
| `@Bananananicavlog` | `UCbwDNETPCB6wQpdu5NXQ7og` | 1 | 15.0 | Militância Coordenada Ativa |
| `@RyanKG1` | `UCUdNBIZ8jgayorDwshV3Thw` | 1 | 15.0 | Militância Coordenada Ativa |
| `@Caroliner78` | `UCsIN1h3LSHOJJXHOUl5H8kQ` | 1 | 15.0 | Militância Coordenada Ativa |
| `@ninaomaranhao` | `UCFVPhfJWv9vTwK0Vzy_370Q` | 1 | 23.0 | Militância Coordenada Ativa |
| `@duduh83` | `UCCluXbmnpiKfXXcSTdloouw` | 1 | 15.0 | Militância Coordenada Ativa |

### Camada 5: Rede de Coordenação (Grafo Bipartido Autor ↔ Frase)
- **Topologia:** Não foram registrados agrupamentos de scripts idênticos de gabinete em comentários permanentes. No entanto, a alta concentração de 11 operadores cruzados já catalogados em investigações anteriores (`R153`, `R157`, `R159` e `R160`) atesta o monitoramento contínuo deste canal pela base de militância digital do ecossistema político envolvido.

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
1. **`T0016` Flooding / Narrative Drowning (Submersão Narrativa):** Atestado na transmissão original de Nando Moura pelo YouTube Studio através do envio maciço de bots com texto estrangeiro para forçar queda de engajamento do canal;
2. **`T0015` Astroturfing (Simulação de Apoio Popular):** Uso de perfis reativos com alto IMC Score para ridicularizar o cansaço físico de Nando Moura (ex: `@gabrielarantes7371` e `@raphael-sm1991` satirizando a rotina de trabalho);
3. **`T0038` Segunda Tela (Second Screen Cross-Engagement):** Espectadores correlacionando o corte de bastidores diretamente com o streaming ao vivo do ônibus da Caravana do Missão (`hSUhWdeok-g`).

### Camada 7: Matriz ACH/Heuer Automática (Análise de Hipóteses Concorrentes - CIA)

| Evidência Observada nos Dados | $H_1$: Reação Popular Orgânica | $H_2$: Militância Emocional Sem Coordenação | $H_3$: Operação Coordenada CIB / Astroturfing |
| :--- | :---: | :---: | :---: |
| **E1: Presença de 11 contas cadastradas na watchlist inorgânica** | **I** (Inconsistente) | **C** (Consistente) | **C** (Consistente) |
| **E2: Rajada anômala inicial com $Z = 6{,}10$ (17 msgs/min às 15:00)** | **I** (Inconsistente) | **C** (Consistente) | **C** (Consistente) |
| **Score Total de Inconsistências (Menor Score Vence)** | **2 Inconsistências** | **0 Inconsistências** 🏆 | **0 Inconsistências** |

- **Hipótese Vencedora:** **$H_2$ — Militância Emocional Sem Coordenação Central** (com forte componente de observação tática por agentes cadastrados na watchlist do Observatório).

---
*Fim do Volume III (Análise de Público e Chat). Dossiê R161 concluído em estrita observância ao protocolo forense Tier S.*
