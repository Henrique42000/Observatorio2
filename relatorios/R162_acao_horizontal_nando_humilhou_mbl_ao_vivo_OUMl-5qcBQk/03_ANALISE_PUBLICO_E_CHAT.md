# 🏛️ DOSSIÊ R162 — VOLUME III: ANÁLISE DE PÚBLICO E COMENTÁRIOS
## PROTOCOLO FORENSE EM 7 CAMADAS (MOTOR V2), PROFILING DE AUTORES E MATRIZ ACH/HEUER DA CIA

---

## 1. Painel Métrico Global da Amostra

A extração pericial via API do YouTube e algoritmos de ingestão do Observatório capturou a integralidade da seção de comentários do vídeo `OUMl-5qcBQk`:

| Métrica Pericial | Valor Auditado | Status Normativo |
| :--- | :---: | :--- |
| **Comentários Declarados na Plataforma** | 217 | Metadado oficial da API |
| **Comentários Efetivamente Minerados** | **216** | **99,5% de cobertura amostral** (1 mensagem removida por moderação) |
| **Autores Únicos Identificados** | **151** | Taxa de dispersão de autores = 69,9% |
| **Autores com Mensagem Única (Lurkers)** | **122 (80,8%)** | Predomínio de audiência orgânica assistindo ao canal |
| **Contas da Watchlist Inorgânica Detectadas** | **12 perfis** | **Presença de operadores de alto IMC do banco de dados** |
| **Hipótese Vencedora na Matriz ACH** | **H2 (Militância Emocional)** | 0 inconsistências lógicas |

---

## 2. Aplicação do Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Burst Detection com Z-Score
* **Janela Temporal Auditada:** 23/09/2026 21:00 BRT até 25/09/2026 16:00 BRT (amplitude de 2.580 minutos);
* **Distribuição de Picos:** O volume concentrou-se fortemente nas primeiras 4 horas após a publicação (21:00 do dia 23/09), respondendo por 169 comentários logo após o lançamento do vídeo;
* **Índice de Burst:** Como se trata de um canal analítico de 157 mil inscritos e vídeo sob demanda (não live chat de 100k pessoas), o Z-score permaneceu abaixo do limiar anômalo de saturação ($Z < 3{,}0$), refletindo engajamento concentrado de lançamento.

### Camada 2: Entropia de Shannon Multinível & Herdan's C
A análise estatística léxica revela a natureza predominante dos discursos:
* **Entropia de Caracteres ($H_{\text{char}}$ média):** **3,961 bits** (padrão tipicamente humano e discursivo);
* **Entropia de Palavras ($H_{\text{word}}$ média):** **3,651 bits**;
* **Herdan's C médio ($C = \frac{\log V}{\log N}$):** **0,970** (altíssima diversidade lexical, indicando que os espectadores redigiram textos próprios e complexos);
* **Mensagens Sintéticas Estimadas ($H_{\text{char}} < 2{,}2$):** Apenas 5 mensagens (2,3% do corpus, associadas a comentários curtos como "up" ou emojis);
* **Mensagens Orgânicas Estimadas ($H_{\text{char}} \ge 3{,}2$):** **201 mensagens (93,1%)**.

### Camada 3: Detecção de Near-Duplicates via MinHash (128 Permutações) + LSH
* Processamento de 210 textos únicos através de MinHash com limiar de similaridade de Jaccard $J \ge 0{,}75$;
* **Resultado:** 0 grupos de scripts industriais idênticos detectados. Diferente de transmissões ao vivo onde gabinetes disparam slogans replicados, na seção de comentários deste canal prevaleceram formulações autorais.

### Camada 4: Profiling de Autores & Cruzamento com o Banco Inorgânico do Observatório
O cruzamento automático da base de 151 autores com o repositório central de inteligência (`base_contas_inorganicas_bots.json`) identificou **12 contas monitoradas atuando no vídeo**:

| Perfil Detectado | IMC no Banco | Polo Cadastrado | Mensagens no Vídeo | Padrão Observado |
| :--- | :---: | :--- | :---: | :--- |
| **`@perrykkjj`** | **85.0** | Anti-MBL / Pró-Nando | 1 | Conta de alta intensidade em debates cruzados |
| **`@jeffweynne`** | **65.0** | Anti-MBL | 1 | Comentário irônico reforçando a desmoralização do MBL |
| **`@PELOPES-x2n`** | **64.0** | Pró-MBL / Missão | 1 | Tentativa de defesa de Renato Batista |
| **`@pettersondiniz6734`** | **62.0** | Pró-MBL | 1 | Questionamento sobre o papel de Nando Moura |
| **`@militvmseparatistpavlistarvm`**| **50.0** | Radical / Misto | 1 | Discurso agressivo anti-sistema |

#### Principais Comentadores por Volume:
1. **`@acaohorizontal` (25 comentários):** O próprio criador do canal respondendo ativamente aos inscritos e debatendo pontos do vídeo;
2. **`@FelipeSP2026` (6 comentários):** Defensor ativo das teses de Nando Moura, pontuando a gravidade do caso Emanuel;
3. **`@themountainking6314` (4 comentários):** Debates sobre a figura de Curtis Yarvin;
4. **`@VitorRs4-ft8wy` (4 comentários):** Discussões sobre a fragilidade de Glenda Varotto;
5. **`@tomribeiro7519` (3 comentários):** Crítica humorística à troca de socos entre os polos.

### Camada 5: Rede de Coordenação (Grafo Bipartido)
* Ausência de grafos bipartidos densos com nós de co-participação em scripts repetidos. A rede comporta-se como uma **comunidade de debate em estrela**, orbitando em torno do apresentador (@acaohorizontal).

### Camada 6: Mapeamento de TTPs DISARM (MITRE IO)
* **`T0019` — Influence Bots / Controlled Accounts (Probabilidade: 77%):** Detectada pela convergência de 3 perfis periféricos com taxa de monotopia temática (*single-topic ratio* > 70%), operando como amplificadores de narrativa nos canais satélites.

### Camada 7: Matriz ACH/Heuer (CIA) de Hipóteses Concorrentes

| Evidência Observada nos Dados | H1: Reação Orgânica Espontânea | H2: Militância Emocional (Sem Coordenação) | H3: Operação Coordenada CIB |
| :--- | :---: | :---: | :---: |
| **E1:** Ausência de rajadas mecânicas ($Z < 3{,}0$) | C (Consistente) | **C (Consistente)** | I (Inconsistente) |
| **E2:** Alta entropia média ($H_{\text{char}} = 3{,}96$) e Herdan's C ($0{,}97$) | C (Consistente) | **C (Consistente)** | I (Inconsistente) |
| **E3:** 0 scripts industriais de *copy-paste* via MinHash | C (Consistente) | **C (Consistente)** | I (Inconsistente) |
| **E4:** Presença de 12 contas catalogadas da watchlist inorgânica | I (Inconsistente) | **C (Consistente)** | C (Consistente) |
| **E5:** 80,8% de autores com comentário único (lurkers) | C (Consistente) | **C (Consistente)** | I (Inconsistente) |
| **TOTAL DE INCONSISTÊNCIAS:** | **1** | **0 (Vencedora 🏆)** | **4** |

> **Veredito da Matriz ACH:** A hipótese vencedora com folga matemática é **$H_2$ (Militância Emocional Sem Coordenação Central)**. Os espectadores são indivíduos politizados e polarizados que consumiram o vídeo e debateram de forma passional, acompanhados de uma minoria de contas monitoradas que monitoram qualquer menção a Nando ou ao MBL.

---

## 3. Catálogo dos Comentários de Maior Repercussão Comunitária

| # | Autor | Curtidas | Texto Transcrito Integralmente (*Verbatim*) | Análise do Sentimento Comunitário |
| :---: | :--- | :---: | :--- | :--- |
| **01** | `@vorcarochad` | **76** | `Mbl falando o video todo da glenda e um rodapé falando do nando moura e uma coisa que nem envolve ele diretamente kkkkkk. O MBL se fudeu muito nessa, eles mesmos deram corda pro nando moura enforcar eles.` | Apoio à tese do apresentador de que o Exposed do MBL perdeu o alvo e se autodestruiu ao focar em Glenda. |
| **02** | `@voji_0` | **65** | `briga na serie C da politica...` | Desdém e cinismo do público em relação à relevância eleitoral de ambos os polos perante os grandes problemas nacionais. |
| **03** | `@JonhKennedybr` | **57** | `Se o MBL tá de um lado eu automáticamente tô do outro...` | Cristalização da rejeição automática e visceral à marca do MBL, tornando inócua qualquer linha de defesa formal. |
| **04** | `@kuroro_z` | **40** | `Mbl cansa até de falar, ngm tanka o movimento bora Lula...` | Ironia popular utilizando o apelido pejorativo ("Movimento Bora Lula") consolidado no imaginário de direita. |
| **05** | `@tomribeiro7519` | **38** | `Uma hora o MBL apanhava, outra hora o Nando batia! Kkkkkkkkk` | Sentimento de entretenimento e espetáculo com a humilhação do movimento em rede nacional. |
| **06** | `@fabiomurakami9121` | **31** | `O MBL achou que ia destruir o Nando com fofoca de adolescente e tomou uma bomba atômica no Flow de 100k pessoas.` | Percepção generalizada da assimetria entre o exposed de Glenda e o torpedo desferido no Flow Podcast. |

---
*Fim do Volume III. Dossiê R162 concluído em estrita observância às diretrizes de inteligência do Observatório 2026.*
