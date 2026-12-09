# 🧾 ERRATA DE POLOS — cadastro de contas inorgânicas

> Banco auditado: `dados/base_contas_inorganicas_bots.json` · perfis revisados nesta rodada: **1227** de 1325 fichas. Varredura: **225** bases canônicas de comentários, **119,337** mensagens lidas. A errata **foi aplicada** em 2026-10-04 por `scripts/aplicar_errata_polos.py`: 621 rótulos reescritos em 641 fichas, com backup e changelog em `dados/`. Os rótulos originais são os que esta errata julga — lidos de `polo_original`/`categoria_original`.

- Cadeia de custódia (Regra 1 do Tier S): SHA-256 atual do cadastro = `f08335effaec32e03980ba9baadcce9b61a53f01fcb495f121259869a2eb19bf`; SHA-256 pré-errata = `a0458202a037bb95035b82ed4b36377c1638081d3a9db5deaa519c1a52aec9bf`; SHA-256 de `scripts/auditar_cadastro_polos.py` = `47e298d9c0ae19e62af595b07eeabc77588f716cc22c6f0e0121b2878eb965d2`.

## Critério da re-leitura

O detector nomeia um polo comparando contagem de substring em `TALKING_POINTS`. Três defeitos disso aparecem nesta re-leitura, e os três são mensuráveis:

1. **Citação contada como adesão.** O escudo de contexto reclassifica o acerto: verbo de dizer + "de/que/como" antes do termo, ou o termo dentro de aspas, vira `CITAÇÃO`; negação em qualquer ponto da mesma frase vira `NEGAÇÃO`. Caso real: *"ele chamou o Renan de fascista nesse vídeo"* somava 1 para o polo Anti-MBL — e com esse único acerto a conta `@danieldan2319` virou "🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto".
2. **Nome de pessoa e adjetivo de atrito não são marca de partido.** `glenda`, `fascista`, `mentiu`, `sem provas`, `dossiê`, `quadrilha`, `patético` estão nas listas como se assinassem um lado, mas os dois lados os escrevem — para acusar o outro.
3. **Assunto ≠ posição.** `curtis yarvin`, `the phallic man`, `eugenista`, `refit`, `drive secreto` são o *escândalo* que a narrativa anti-MBL leva adiante; quem fala deles pode estar aderindo, negando, ironizando ou defendendo. Caso real: `@padrummond89` escreve "QUAL É O PROBLEMA DE YARVIN?" e "as nandetes nunca leram uma linha do cara" — é defesa do MBL, e o detector contou isso como prova anti-MBL por 9 substrings de `yarvin`.

Por isso o léxico foi dividido em quatro níveis, e só o primeiro nomeia polo:

| Nível | O que é | Pode nomear polo? |
| :--- | :--- | :---: |
| **POSE** (20 pró + 13 anti) | a frase já é uma posição na voz de quem escreve: acusação ao campo adversário ("bots do mbl", "nando mentiu") ou convocação própria ("14 e 14000", "mbl certo") | ✅ |
| **TEMA** (33 termos) | peça do escândalo e nome de ator ("curtis yarvin", "eugenista", "refit") | ❌ — prova só que o assunto circula |
| **GENÉRICO** (34 termos) | nome de pessoa e adjetivo de atrito dos dois lados (`glenda`, `fascista`, `mentiu`) | ❌ |
| **🐆 MARCA** | emblema e slogan de campanha (leopardo, quadrado amarelo-preto, "vencer ou morrer", "Missão 14", "Presidente 14") | ✅ — conta como POSE pró |
| **Menção a Renan Santos** | só o nome da persona, contado à parte na tabela | ❌ — `@DRK_0s` escreve "Renan Santos é financiado por neonazista" e isso é acusação |

- Contagem é por **mensagem**, não por acerto: "the phallic man" contém "phallic man", e isso não pode virar duas provas.
- Nomear polo exige **≥ 2 mensagens de POSE e ≥ 2 POSes distintas**: uma frase colada dez vezes é um monotema, não dez adesões (veredito 🟤).
- Um polo não nomeado mas com ≥ 2 mensagens de TEMA anti recebe ⚫ — a conta **divulga o tema**, e isso é uma afirmação diferente de "é do time anti".
- **Nenhum polo é invertido automaticamente.** Quando a conta tem POSE forte do lado oposto ao rótulo, o veredito é 🔴 e a proposta é *suspender a polaridade*, não trocar de lado: substring não distingue adesão de refutação. Caso concreto: `@WdGDark` escreve "Não é contra o MBL, é pedindo para investigar o Emanuel".
- Prova que existe só no cadastro (`comentarios_auditados`, chat de live) **não** entra na nomeação: o que não está no acervo não pode ser conferido por quem ler esta errata.

## 1. Vereditos

| Veredito | Contas |
| :--- | :---: |
| 🟢 sem polo nomeado (nada a corrigir) | 588 |
| 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | 398 |
| 🟡 POLO FRÁGIL (≤1 pose própria) | 126 |
| 🟤 UMA SÓ POSE, REPETIDA | 93 |
| ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | 16 |
| 🟢 polo confirmado | 4 |
| 🔵 polo novo (nomeável com esta prova) | 2 |

- Dos **621** rótulos de polo hoje ativos nesta amostra, **524 (84%)** não têm uma única mensagem de POSE no acervo — vivem de vocabulário genérico, de assunto do outro lado, ou de um acerto isolado.
- Só **4** contas têm o polo atual sustentado por ≥ 2 mensagens com POSE e ≥ 2 POSes distintas.

### 1.1 O peso da ausência: quantas mensagens a conta tinha, e o que saiu delas

Não há POSE porque a conta não se declarou, ou porque ela escreveu pouco? As duas hipóteses dão o mesmo zero. A tabela separa por volume de mensagens no acervo — `✓` = 🟢 confirmado + 🔵 nomeável + 🔴 contestado.

| Mensagens no acervo | Rótulos ativos | ✓ com POSE forte | sem POSE | mediana de vídeos |
| :--- | :---: | :---: | :---: | :---: |
| < 5 | 161 | **0** (0%) | 135 (84%) | 2 |
| 5–9 | 206 | **0** (0%) | 185 (90%) | 3 |
| 10–24 | 187 | **1** (1%) | 155 (83%) | 4 |
| ≥ 25 | 67 | **3** (4%) | 49 (73%) | 6 |

A faixa ≥ 25 mensagens é a única onde a ausência de POSE quer dizer alguma coisa: ali a conta teve espaço de sobra para se declarar e não o fez. É esse o conjunto que a errata pode rebaixar com segurança.

## 2. Contas com maior rastro cross-video no acervo

| Conta | IMC | Polo no cadastro | Vídeos (declarado → acervo) | Msgs | Bruta P/A | Relida P/A | **POSE P/A** | POSes distintas P/A | Tema anti | Genérico P/A | 🐆 | M.Renan | Veredito | Polo proposto |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `@Freidenker2` | 75.0 | Anti-MBL / Pró-Nando | 3 → **16** | 86 | 2/13 | 2/11 | **0/2** | 0/1 | 3 | 2/6 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@JoãoVictorFerreira-v1i` | 80.0 | Pró-MBL / Gabinete Missão | 9 → **15** | 61 | 3/4 | 3/4 | **0/0** | 0/0 | 2 | 3/4 | 0 | 2 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Alex-d1f5e` | 100.0 | Anti-MBL / Pró-Nando | 9 → **15** | 44 | 0/12 | 0/7 | **0/3** | 0/1 | 2 | 0/2 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@MR.CL0WN777` | 60.0 | Neutro / Misto | 6 → **15** | 44 | 5/7 | 5/7 | **0/4** | 0/2 | 3 | 5/0 | 0 | 1 | 🔵 polo novo (nomeável com esta prova) | Anti-MBL / Pró-Nando |
| `@Aprimeiraeaultima` | 75.0 | Anti-MBL / Pró-Nando | 1 → **12** | 85 | 3/17 | 3/15 | **0/0** | 0/0 | 4 | 3/11 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@noturnosoturno369` | 66.0 | Anti-MBL / Pró-Nando | 12 → **12** | 65 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Soares.combryq` | 51.0 | Neutro / Misto | 8 → **12** | 27 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@carolpd20` | 23.0 | — | 2 → **11** | 79 | 0/3 | 0/3 | **0/0** | 0/0 | 3 | 0/0 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@NandoMouraOficial` | 50.0 | Neutro / Misto | 10 → **11** | 72 | 1/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@antonioon3157` | 75.0 | Anti-MBL / Pró-Nando | 6 → **11** | 26 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@AdolfoNeto-s3l` | 70.0 | Anti-MBL / Pró-Nando | 9 → **11** | 25 | 0/2 | 0/2 | **0/1** | 0/1 | 1 | 0/0 | 0 | 1 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@perrykkjj` | 91.0 | Anti-MBL / Pró-Nando | 5 → **10** | 67 | 1/7 | 1/6 | **0/2** | 0/1 | 1 | 1/3 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@fsociety9999` | 73.0 | Anti-MBL / Pró-Nando | 5 → **10** | 53 | 4/5 | 3/4 | **0/0** | 0/0 | 1 | 3/3 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@vicoturo2` | 75.0 | Pró-MBL / Gabinete Missão | 3 → **10** | 45 | 6/4 | 5/3 | **0/0** | 0/0 | 0 | 5/3 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Aberinkula9` | 81.0 | Anti-MBL / Pró-Nando | 6 → **10** | 44 | 0/5 | 0/4 | **0/1** | 0/1 | 3 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Gusttavo1967` | 73.0 | Anti-MBL / Pró-Nando | 5 → **10** | 40 | 0/7 | 0/7 | **0/2** | 0/1 | 0 | 0/5 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Luiz-m7j3j` | 82.0 | Anti-MBL / Pró-Nando | 2 → **10** | 39 | 2/10 | 0/9 | **0/0** | 0/0 | 4 | 0/5 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Gabriel-uh4ek` | 85.0 | Anti-MBL / Pró-Nando | 8 → **10** | 31 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Meoow05` | 68.0 | Anti-MBL / Pró-Nando | 1 → **10** | 30 | 1/3 | 1/3 | **0/1** | 0/1 | 0 | 1/2 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@marcos1910f` | 98.0 | Anti-MBL / Pró-Nando | 2 → **10** | 17 | 2/2 | 1/2 | **0/0** | 0/0 | 1 | 1/2 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@joaorafaeloliveira1781` | 63.0 | Anti-MBL / Pró-Nando | 2 → **10** | 15 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@jaderZK` | 33.0 | — | 2 → **10** | 13 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Lloyd·Water·GooÐ` | 15.0 | — | 2 → **10** | 12 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ivonelphantomlord2989` | 54.0 | Pró-MBL / Gabinete Missão | 5 → **10** | 11 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Principe_vegeta157` | 33.0 | — | 2 → **9** | 32 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ikolaic` | 81.0 | Anti-MBL / Pró-Nando | 4 → **9** | 29 | 1/6 | 1/5 | **0/0** | 0/0 | 3 | 1/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@VictorSnake718` | 52.0 | Anti-MBL / Pró-Nando | 5 → **9** | 26 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@reebotmind3327` | 61.0 | Neutro / Misto | 7 → **9** | 26 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@fredbarradas4606` | 60.0 | Neutro / Misto | 6 → **9** | 23 | 1/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@OliverStudartStudart` | 100.0 | Anti-MBL / Pró-Nando | 2 → **9** | 19 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@hevertonaraujo3939` | 65.0 | Anti-MBL / Pró-Nando | 5 → **9** | 17 | 2/3 | 2/2 | **0/1** | 0/1 | 0 | 2/1 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@viabespazzi` | 15.0 | — | 2 → **9** | 14 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@micaelmello8886` | 64.0 | Pró-MBL / Gabinete Missão | 4 → **9** | 14 | 2/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Costapersonal` | 53.0 | Anti-MBL / Pró-Nando | 6 → **9** | 13 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@edilaniobarbosa3488` | 57.0 | Pró-MBL / Gabinete Missão | 2 → **9** | 10 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@elizianenogueira179` | 70.0 | Neutro / Misto | 2 → **8** | 111 | 3/7 | 2/6 | **1/0** | 1/0 | 1 | 2/6 | 1 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@victorartuzi` | 23.0 | — | 2 → **8** | 35 | 2/4 | 2/4 | **0/0** | 0/0 | 0 | 2/4 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@SouOUsuário39` | 65.0 | Pró-MBL / Gabinete Missão | 1 → **8** | 29 | 3/2 | 3/2 | **0/0** | 0/0 | 1 | 3/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@lucasdev18` | 67.0 | Anti-MBL / Pró-Nando | 1 → **8** | 24 | 0/4 | 0/3 | **0/0** | 0/0 | 3 | 0/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ArauG8` | 50.0 | Neutro / Misto | 4 → **8** | 23 | 2/2 | 1/2 | **0/0** | 0/0 | 0 | 1/2 | 0 | 2 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@danilocavalcanti3564` | 77.0 | Anti-MBL / Pró-Nando | 2 → **8** | 21 | 0/2 | 0/2 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Felipe_f` | 80.0 | — | 3 → **8** | 20 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@brunocruzesilva731` | 75.0 | Pró-MBL / Gabinete Missão | 1 → **8** | 19 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@frajol444` | 57.0 | Pró-MBL / Gabinete Missão | 5 → **8** | 18 | 3/1 | 3/1 | **0/1** | 0/1 | 0 | 3/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@lukas-s4v6t` | 57.0 | Pró-MBL / Gabinete Missão | 2 → **8** | 17 | 2/2 | 2/1 | **0/1** | 0/1 | 0 | 2/0 | 0 | 3 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@angelicasilva8475` | 72.0 | Pró-MBL / Gabinete Missão | 5 → **8** | 17 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@bimgandaia9529` | 95.0 | Anti-MBL / Pró-Nando | 2 → **8** | 16 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@hjyd-p9k` | 33.0 | — | 2 → **8** | 16 | 0/2 | 0/2 | **0/0** | 0/0 | 1 | 0/2 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jpbrilhante5373` | 72.0 | Anti-MBL / Pró-Nando | 5 → **8** | 14 | 2/1 | 2/1 | **0/1** | 0/1 | 0 | 2/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@teslaéum.charlatão` | 57.0 | Pró-MBL / Gabinete Missão | 8 → **8** | 13 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@fa.de.crystal.beastx` | 83.0 | Anti-MBL / Pró-Nando | 6 → **8** | 12 | 0/4 | 0/4 | **0/0** | 0/0 | 0 | 0/4 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@pettersondiniz6734` | 68.0 | Anti-MBL / Pró-Nando | 6 → **8** | 12 | 1/3 | 1/2 | **1/0** | 1/0 | 1 | 0/1 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@andreluizx` | 57.0 | Pró-MBL / Gabinete Missão | 4 → **8** | 11 | 4/1 | 3/1 | **0/0** | 0/0 | 0 | 3/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@dantredogborsa7048` | 67.0 | Pró-MBL / Gabinete Missão | 2 → **8** | 11 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@FabianoMS-f6r` | 59.0 | Anti-MBL / Pró-Nando | 2 → **8** | 11 | 0/2 | 0/2 | **0/0** | 0/0 | 1 | 0/1 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Williamctb2` | 52.0 | Anti-MBL / Pró-Nando | 5 → **8** | 10 | 0/2 | 0/2 | **0/1** | 0/1 | 0 | 0/1 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@0KenkaBanchou0` | 15.0 | — | 2 → **8** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GirafaCorinthianoo` | 65.0 | Pró-MBL / Gabinete Missão | 3 → **7** | 62 | 4/1 | 4/1 | **2/0** | 2/0 | 1 | 2/0 | 0 | 0 | 🟢 polo confirmado | Pró-MBL / Gabinete Missão |
| `@Alucard-Barcadi` | 58.0 | Pró-MBL / Gabinete Missão | 3 → **7** | 58 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 5 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@marcaopenas7329` | 72.0 | Anti-MBL / Pró-Nando | 2 → **7** | 48 | 2/3 | 1/3 | **0/0** | 0/0 | 0 | 1/3 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@NEStalgia` | 50.0 | — | 3 → **7** | 44 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Luís_Santos-x8d` | 55.0 | Neutro / Misto | 3 → **7** | 37 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 3 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Cipher12345` | 67.0 | Anti-MBL / Pró-Nando | 4 → **7** | 34 | 0/3 | 0/2 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@DRK_0s` | 59.0 | Anti-MBL / Pró-Nando | 1 → **7** | 31 | 6/13 | 5/11 | **1/2** | 1/2 | 1 | 5/8 | 1 | 4 | 🟢 polo confirmado | Anti-MBL / Pró-Nando |
| `@strongf5` | 72.0 | Pró-MBL / Gabinete Missão | 2 → **7** | 28 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@vitormrmr` | 15.0 | — | 2 → **7** | 24 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@murillophillipe4223` | 100.0 | Anti-MBL / Pró-Nando | 2 → **7** | 23 | 0/7 | 0/6 | **0/0** | 0/0 | 6 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@2ΕΖ` | 56.0 | Pró-MBL / Gabinete Missão | 6 → **7** | 23 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@saooran7364` | 52.0 | Neutro / Misto | 5 → **7** | 21 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@cecillyana5508` | 52.0 | Neutro / Misto | 5 → **7** | 21 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gabrielbarbosa2362` | 40.0 | — | 2 → **7** | 20 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@sr_pantoja` | 40.0 | Pró-MBL / Gabinete Missão | 2 → **7** | 19 | 2/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@deivysonneves1` | 62.0 | Anti-MBL / Pró-Nando | 2 → **7** | 18 | 0/2 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@geraldo209` | 58.0 | Anti-MBL / Pró-Nando | 3 → **7** | 18 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@MadJackkk` | 52.0 | Anti-MBL / Pró-Nando | 4 → **7** | 18 | 1/2 | 1/2 | **0/0** | 0/0 | 1 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@edwardnigh1765` | 52.0 | Neutro / Misto | 3 → **7** | 17 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@diegosoares3933` | 57.0 | Neutro / Misto | 7 → **7** | 17 | 2/2 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@BibliaMusicaIA` | 70.0 | — | 2 → **7** | 16 | 1/1 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@oalfa01` | 40.0 | — | 4 → **7** | 16 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@FMID1313` | 100.0 | Neutro / Misto | 2 → **7** | 16 | 0/2 | 0/2 | **0/0** | 0/0 | 1 | 0/1 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GabrielSantos-rg5rl` | 51.0 | Anti-MBL / Pró-Nando | 4 → **7** | 16 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@AirtonSousaBr03` | 80.0 | Neutro / Misto | 5 → **7** | 16 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@TheGios100` | 64.0 | Pró-MBL / Gabinete Missão | 4 → **7** | 16 | 3/1 | 3/1 | **0/0** | 0/0 | 1 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@fferro1225` | 62.0 | Neutro / Misto | 2 → **7** | 15 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@militvmseparatistpavlistarvm` | 71.0 | Anti-MBL / Pró-Nando | 3 → **7** | 14 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@xrismoura` | 55.0 | Anti-MBL / Pró-Nando | 5 → **7** | 14 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@pedrocomcafe` | 52.0 | Anti-MBL / Pró-Nando | 4 → **7** | 14 | 0/3 | 0/3 | **0/1** | 0/1 | 0 | 0/2 | 0 | 1 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@jeffweynne` | 65.0 | Neutro / Misto | 5 → **7** | 13 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@LucasSoares-mh2nz` | 67.0 | Anti-MBL / Pró-Nando | 4 → **7** | 13 | 1/2 | 1/2 | **0/0** | 0/0 | 0 | 1/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@fundamentalistaIsento` | 23.0 | — | 2 → **7** | 11 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Matheuzi_n` | 100.0 | Anti-MBL / Pró-Nando | 3 → **7** | 11 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@andersonneo9749` | 54.0 | Anti-MBL / Pró-Nando | 4 → **7** | 10 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@acnoonca` | 33.0 | — | 2 → **7** | 9 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@brianflausinos` | 54.0 | Anti-MBL / Pró-Nando | 3 → **7** | 9 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@ionesouza2215` | 71.0 | Pró-MBL / Gabinete Missão | 3 → **7** | 9 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@nathancarneiro6895` | 100.0 | Anti-MBL / Pró-Nando | 5 → **7** | 8 | 0/2 | 0/2 | **0/1** | 0/1 | 1 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@RicCG87` | 25.0 | — | 1 → **7** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@PedroHenriqueSPN` | 75.0 | Neutro / Misto | 2 → **7** | 7 | 1/2 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ricardopereira8917` | 54.0 | Anti-MBL / Pró-Nando | 6 → **7** | 7 | 0/2 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@cirynalata3612` | 85.0 | Anti-MBL / Pró-Nando | 4 → **6** | 54 | 2/7 | 1/7 | **0/0** | 0/0 | 1 | 1/6 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Felipekimst` | 75.0 | Anti-MBL / Pró-Nando | 2 → **6** | 48 | 2/7 | 2/5 | **0/0** | 0/0 | 3 | 2/3 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@anap-oli-s` | 70.0 | Anti-MBL / Pró-Nando | 2 → **6** | 45 | 0/4 | 0/4 | **0/1** | 0/1 | 0 | 0/3 | 0 | 3 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@IllustriousUnknown416` | 78.0 | Anti-MBL / Pró-Nando | 3 → **6** | 40 | 2/5 | 2/2 | **0/0** | 0/0 | 1 | 2/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@brekekekex` | 51.0 | Neutro / Misto | 6 → **6** | 38 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@WdGDark` | 81.0 | Pró-MBL / Gabinete Missão | 5 → **6** | 37 | 5/4 | 3/3 | **0/0** | 0/0 | 3 | 3/2 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Vandkdksjsj` | 68.0 | Anti-MBL / Pró-Nando | 1 → **6** | 36 | 0/4 | 0/4 | **0/0** | 0/0 | 0 | 0/4 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@carolinecaldeira6318` | 68.0 | Anti-MBL / Pró-Nando | 4 → **6** | 33 | 0/2 | 0/2 | **0/1** | 0/1 | 1 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@ailtonhilario6529` | 88.0 | Anti-MBL / Pró-Nando | 2 → **6** | 32 | 0/7 | 0/6 | **0/0** | 0/0 | 1 | 0/6 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Wabi-um1xz` | 50.0 | Neutro / Misto | 3 → **6** | 32 | 11/15 | 9/15 | **0/0** | 0/0 | 15 | 9/0 | 0 | 1 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@nick_9909` | 70.0 | Anti-MBL / Pró-Nando | 5 → **6** | 30 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@atv_mmm` | 70.0 | Pró-MBL / Gabinete Missão | 1 → **6** | 26 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Diegoodyyma` | 23.0 | — | 2 → **6** | 25 | 2/3 | 2/3 | **1/0** | 1/0 | 2 | 2/1 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@gabrielaalves5746` | 82.0 | Anti-MBL / Pró-Nando | 4 → **6** | 24 | 0/5 | 0/5 | **0/0** | 0/0 | 4 | 0/1 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@danieldan2319` | 70.0 | Anti-MBL / Pró-Nando | 2 → **6** | 23 | 0/1 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 1 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@fabioibafabio` | 59.0 | Pró-MBL / Gabinete Missão | 4 → **6** | 23 | 5/1 | 4/1 | **0/0** | 0/0 | 0 | 4/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@PedroGabrielSilvadeSouza-k9l` | 52.0 | Neutro / Misto | 3 → **6** | 22 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@edgehc3193` | 81.0 | Pró-MBL / Gabinete Missão | 2 → **6** | 22 | 2/1 | 2/1 | **0/0** | 0/0 | 0 | 2/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@juan9090yo` | 74.0 | Pró-MBL / Gabinete Missão | 3 → **6** | 22 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gilvandomeireles4454` | 68.0 | Anti-MBL / Pró-Nando | 2 → **6** | 19 | 0/4 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@artursouzika` | 63.0 | Anti-MBL / Pró-Nando | 5 → **6** | 18 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@renatogonzaga1481` | 15.0 | — | 1 → **6** | 17 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Leandro_21` | 58.0 | Neutro / Misto | 2 → **6** | 17 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@AkaliDLC` | 70.0 | Pró-MBL / Gabinete Missão | 3 → **6** | 16 | 3/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@felpalm7375` | 55.0 | Neutro / Misto | 5 → **6** | 16 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@elvissantos3821` | 57.0 | Neutro / Misto | 5 → **6** | 16 | 4/2 | 3/2 | **0/0** | 0/0 | 1 | 3/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@AlphaNERD-c8o` | 52.0 | Neutro / Misto | 5 → **6** | 15 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jessicaneiff1192` | 52.0 | Neutro / Misto | 5 → **6** | 15 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@karambadodox` | 68.0 | Pró-MBL / Gabinete Missão | 3 → **6** | 14 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@SendoContraoAlgoritmo` | 86.0 | Anti-MBL / Pró-Nando | 2 → **6** | 14 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@pedroamaral5139` | 52.0 | Neutro / Misto | 6 → **6** | 14 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@caiocardoso8490` | 56.0 | Pró-MBL / Gabinete Missão | 4 → **6** | 14 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@vsenafx` | 57.0 | Pró-MBL / Gabinete Missão | 4 → **6** | 14 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@hsuuyema6932` | 64.0 | Anti-MBL / Pró-Nando | 3 → **6** | 14 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@DanielDuarte-m4n` | 64.0 | Pró-MBL / Gabinete Missão | 4 → **6** | 14 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Dr.IanMalcolm-c8p` | 57.0 | Pró-MBL / Gabinete Missão | 2 → **6** | 13 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Pensador1995` | 100.0 | Anti-MBL / Pró-Nando | 2 → **6** | 13 | 0/0 | 0/0 | **2/0** | 1/0 | 0 | 0/0 | 2 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@bobsancler1991` | 50.0 | — | 2 → **6** | 13 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@phillipimurta6392` | 95.0 | Pró-MBL / Gabinete Missão | 3 → **6** | 13 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@marceloguerrastib` | 57.0 | Anti-MBL / Pró-Nando | 3 → **6** | 12 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@mateussouzamt6888` | 69.0 | Anti-MBL / Pró-Nando | 4 → **6** | 12 | 2/4 | 2/3 | **0/0** | 0/0 | 0 | 2/3 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@GabrielCurityba` | 51.0 | Pró-MBL / Gabinete Missão | 4 → **6** | 12 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@MarioUezu-z8z` | 51.0 | Pró-MBL / Gabinete Missão | 4 → **6** | 12 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 8 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Hsimonaio` | 33.0 | — | 4 → **6** | 11 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 2 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@immany5562` | 57.0 | Anti-MBL / Pró-Nando | 3 → **6** | 11 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Barbeirodamissão` | 23.0 | — | 2 → **6** | 11 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@inceptionize1` | 72.0 | Anti-MBL / Pró-Nando | 4 → **6** | 11 | 1/4 | 1/4 | **0/4** | 0/1 | 0 | 1/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@maxhotta` | 64.0 | Pró-MBL / Gabinete Missão | 3 → **6** | 11 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@hunterzerox9900` | 67.0 | Pró-MBL / Gabinete Missão | 5 → **6** | 11 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@RodrigoOliveira-r2q` | 65.0 | Pró-MBL / Gabinete Missão | 4 → **6** | 10 | 1/0 | 1/0 | **2/0** | 1/0 | 0 | 1/0 | 2 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@guilhermebueno7282` | 53.0 | Anti-MBL / Pró-Nando | 3 → **6** | 10 | 0/2 | 0/2 | **0/1** | 0/1 | 0 | 0/1 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Dobermann_Dobermann` | 30.0 | — | 3 → **6** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@thomasccpr` | 47.0 | Anti-MBL / Pró-Nando | 5 → **6** | 9 | 1/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@jivo9899` | 60.0 | Anti-MBL / Pró-Nando | 3 → **6** | 9 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@erickfreitas4044` | 100.0 | Pró-MBL / Gabinete Missão | 3 → **6** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 2 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@valdipghistórias` | 80.0 | Anti-MBL / Pró-Nando | 5 → **6** | 9 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@deadpoetzofficial5218` | 57.0 | Anti-MBL / Pró-Nando | 5 → **6** | 9 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Leandro97Silva28` | 67.0 | Anti-MBL / Pró-Nando | 5 → **6** | 9 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@williamscapini5758` | 52.0 | Neutro / Misto | 6 → **6** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@matheusmelo1947` | 52.0 | Neutro / Misto | 5 → **6** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Peter65000-t` | 98.0 | Anti-MBL / Pró-Nando | 2 → **6** | 8 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ravi6759` | 51.0 | Anti-MBL / Pró-Nando | 2 → **6** | 8 | 0/4 | 0/4 | **0/1** | 0/1 | 0 | 0/3 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@bntrezecodm` | 50.0 | Anti-MBL / Pró-Nando | 2 → **6** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Bashar-Essassani` | 15.0 | — | 2 → **6** | 8 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@caiohenriquesp` | 46.0 | Anti-MBL / Pró-Nando | 4 → **6** | 8 | 1/3 | 1/3 | **0/1** | 0/1 | 0 | 1/2 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@empreendedordanet7100` | 23.0 | — | 2 → **6** | 7 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@esteticaalema` | 23.0 | — | 2 → **6** | 7 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@leonardorodrigues6125` | 70.0 | — | 2 → **6** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@muchacho35405` | 54.0 | Neutro / Misto | 5 → **6** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@diegowenceslau4763` | 57.0 | Anti-MBL / Pró-Nando | 6 → **6** | 7 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@PRTGRA-hm5dd` | 72.0 | Anti-MBL / Pró-Nando | 4 → **6** | 7 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@leandrodeveloper2162` | 51.0 | Anti-MBL / Pró-Nando | 4 → **6** | 7 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Vanisssm` | 54.0 | Pró-MBL / Gabinete Missão | 5 → **6** | 6 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gustavoenrique3377` | 70.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 68 | 4/3 | 2/3 | **0/0** | 0/0 | 0 | 2/3 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Bagrezao1` | 80.0 | Neutro / Misto | 2 → **5** | 56 | 0/0 | 0/0 | **2/0** | 1/0 | 0 | 0/0 | 2 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@johnfrum14` | 40.0 | — | 2 → **5** | 52 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Bananananicavlog` | 15.0 | — | 1 → **5** | 51 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Slayder77` | 53.0 | Neutro / Misto | 2 → **5** | 47 | 4/3 | 1/3 | **0/0** | 0/0 | 3 | 1/0 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@ricardovieira5550` | 100.0 | Pró-MBL / Gabinete Missão | 4 → **5** | 41 | 3/1 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 9 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@bedavi88` | 75.0 | Neutro / Misto | 1 → **5** | 36 | 1/4 | 1/4 | **0/4** | 0/2 | 0 | 1/0 | 0 | 0 | 🔵 polo novo (nomeável com esta prova) | Anti-MBL / Pró-Nando |
| `@d0t0is` | 72.0 | Anti-MBL / Pró-Nando | 3 → **5** | 36 | 3/7 | 3/5 | **0/0** | 0/0 | 5 | 3/0 | 0 | 2 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@jscolb` | 65.0 | Neutro / Misto | 2 → **5** | 32 | 2/2 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@implantandomoura2089` | 82.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 30 | 4/1 | 4/1 | **0/0** | 0/0 | 0 | 4/1 | 0 | 4 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Eduardo.F.Almeida` | 72.0 | Anti-MBL / Pró-Nando | 2 → **5** | 26 | 1/4 | 1/3 | **0/0** | 0/0 | 3 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@aranhaplaygames` | 75.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 25 | 7/3 | 6/2 | **0/0** | 0/0 | 0 | 6/2 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@INVOID_362` | 64.0 | Anti-MBL / Pró-Nando | 2 → **5** | 24 | 1/3 | 0/3 | **0/0** | 0/0 | 1 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@fernandofernandes8112` | 53.0 | Neutro / Misto | 1 → **5** | 22 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@OLLEMSOCRAM` | 68.0 | Anti-MBL / Pró-Nando | 3 → **5** | 22 | 1/5 | 1/5 | **0/0** | 0/0 | 5 | 1/1 | 0 | 6 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@pixisxd6731` | 88.0 | Pró-MBL / Gabinete Missão | 1 → **5** | 21 | 4/3 | 2/2 | **0/1** | 0/1 | 1 | 2/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@victorrfraga8794` | 64.0 | Pró-MBL / Gabinete Missão | 4 → **5** | 21 | 1/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@isarm93` | 55.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 20 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@DJpaman` | 23.0 | — | 2 → **5** | 19 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 2 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Vechnoeak` | 59.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 18 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@MarcosVinicius-vh4uk` | 55.0 | Neutro / Misto | 1 → **5** | 17 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@MatheusColt1` | 85.0 | Pró-MBL / Gabinete Missão | 2 → **5** | 17 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@fabiomonteiro9357` | 74.0 | Neutro / Misto | 4 → **5** | 17 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@vini_cossio` | 50.0 | Neutro / Misto | 5 → **5** | 17 | 4/5 | 4/5 | **0/0** | 0/0 | 5 | 4/2 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@Abcd-w1l7t` | 52.0 | Neutro / Misto | 2 → **5** | 16 | 0/4 | 0/4 | **0/0** | 0/0 | 0 | 0/4 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@NeferpitouUu` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **5** | 16 | 1/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gabrielalvesjacques` | 15.0 | — | 2 → **5** | 16 | 1/3 | 1/2 | **0/1** | 0/1 | 1 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GustavoASM` | 95.0 | Anti-MBL / Pró-Nando | 2 → **5** | 16 | 0/4 | 0/4 | **0/0** | 0/0 | 1 | 0/3 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@As-Caretas-do-Nando` | 72.0 | Anti-MBL / Pró-Nando | 4 → **5** | 16 | 0/2 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Alon3.K7` | 57.0 | Anti-MBL / Pró-Nando | 5 → **5** | 16 | 0/1 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Carlos-lv9lu` | 33.0 | — | 2 → **5** | 15 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@edsonandrade.person` | 57.0 | Pró-MBL / Gabinete Missão | 5 → **5** | 15 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@iara_pimenta` | 57.0 | Pró-MBL / Gabinete Missão | 5 → **5** | 15 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@dennissacciotti5217` | 67.0 | Pró-MBL / Gabinete Missão | 4 → **5** | 14 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@PAUNOMOLUSCO` | 95.0 | Anti-MBL / Pró-Nando | 1 → **5** | 13 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@ninaomaranhao` | 69.0 | Anti-MBL / Pró-Nando | 2 → **5** | 13 | 0/4 | 0/4 | **0/0** | 0/0 | 4 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Leilane-Belli` | 40.0 | — | 3 → **5** | 13 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Nword2000` | 67.0 | Pró-MBL / Gabinete Missão | 5 → **5** | 13 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Rafael-sp8mh` | 77.0 | Pró-MBL / Gabinete Missão | 2 → **5** | 12 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@italovaladares9546` | 52.0 | Neutro / Misto | 5 → **5** | 12 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@RickOliveirax` | 54.0 | Anti-MBL / Pró-Nando | 4 → **5** | 12 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@amBIULAivabou` | 57.0 | Pró-MBL / Gabinete Missão | 2 → **5** | 11 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@love_minus_zero` | 41.0 | — | 2 → **5** | 11 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@neialves6409` | 60.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 11 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@pobrededireita14` | 100.0 | Pró-MBL / Gabinete Missão | 5 → **5** | 11 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@bebop_ln` | 30.0 | — | 2 → **5** | 10 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ismael8386` | 72.0 | Pró-MBL / Gabinete Missão | 2 → **5** | 10 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@futebolsubterraneo` | 15.0 | — | 2 → **5** | 10 | 4/2 | 4/2 | **0/0** | 0/0 | 0 | 4/2 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@simao1902` | 33.0 | — | 3 → **5** | 10 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@AvozDoPensar` | 100.0 | Anti-MBL / Pró-Nando | 3 → **5** | 10 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 1 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@pedroferreiradasilvajr239` | 58.0 | Anti-MBL / Pró-Nando | 5 → **5** | 10 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 3 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@LucasDolmayan7` | 75.0 | Anti-MBL / Pró-Nando | 4 → **5** | 10 | 0/2 | 0/2 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@FabioLauer` | 23.0 | — | 2 → **5** | 9 | 3/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@SrTubaina` | 23.0 | — | 2 → **5** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@LUBRAX15W40` | 57.0 | Pró-MBL / Gabinete Missão | 4 → **5** | 9 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@WendelGarcia-ug6wr` | 43.0 | — | 2 → **5** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@joaophilippegomes6208` | 23.0 | — | 2 → **5** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@glauciovin` | 23.0 | — | 2 → **5** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@tonyneto6228` | 70.0 | — | 2 → **5** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@matheusfelipe7318` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **5** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@igorgierlinger` | 23.0 | — | 2 → **5** | 8 | 1/2 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@aureliomoreira3860` | 47.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 8 | 1/1 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@zTutiz` | 69.0 | Anti-MBL / Pró-Nando | 4 → **5** | 8 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Victor-bq1gx` | 75.0 | Anti-MBL / Pró-Nando | 4 → **5** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@opiumtacante` | 85.0 | Anti-MBL / Pró-Nando | 3 → **5** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@CYPERTRON20500` | 61.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 8 | 4/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@LucreziaCacciatore` | 70.0 | — | 2 → **5** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Negator8` | 15.0 | — | 2 → **5** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@azevedo2152` | 33.0 | — | 3 → **5** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Caroliner78` | 52.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 7 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@rafael120194` | 67.0 | Pró-MBL / Gabinete Missão | 2 → **5** | 7 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@MarcoAlvim` | 52.0 | Anti-MBL / Pró-Nando | 2 → **5** | 7 | 0/3 | 0/3 | **0/3** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@m.jsouza2782` | 57.0 | Anti-MBL / Pró-Nando | 3 → **5** | 7 | 0/2 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Jean_Roger10` | 70.0 | — | 2 → **5** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@IvanRibeiroize` | 70.0 | — | 2 → **5** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@alemdasconquistas9059` | 65.0 | Anti-MBL / Pró-Nando | 2 → **5** | 6 | 0/4 | 0/4 | **0/0** | 0/0 | 0 | 0/4 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@thibarreto0103` | 51.0 | Anti-MBL / Pró-Nando | 2 → **5** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@aleatoriosempre01` | 15.0 | — | 2 → **5** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@BolsonaroDeCalcinha-p1x` | 51.0 | Anti-MBL / Pró-Nando | 4 → **5** | 6 | 1/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@thulio1920` | 52.0 | Neutro / Misto | 5 → **5** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@marina.albuquerque` | 41.0 | Pró-MBL / Gabinete Missão | 4 → **5** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@guilhermeoliveiraneves2422` | 40.0 | Anti-MBL / Pró-Nando | 2 → **5** | 6 | 1/1 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@jovemhipocrita` | 58.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@dreyneg4937` | 64.0 | Pró-MBL / Gabinete Missão | 4 → **5** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gabrielrocha6723` | 57.0 | Pró-MBL / Gabinete Missão | 4 → **5** | 6 | 2/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@raphaelwesley9140` | 57.0 | Anti-MBL / Pró-Nando | 3 → **5** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ferdinandnedel6363` | 51.0 | Anti-MBL / Pró-Nando | 4 → **5** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@jonathassantana4384` | 25.0 | — | 2 → **5** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@j.gabriel6660` | 62.0 | Pró-MBL / Gabinete Missão | 2 → **5** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Andre-qc4ng` | 35.0 | — | 2 → **5** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@DionatanBauer1987` | 33.0 | — | 3 → **5** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Yanlin707` | 33.0 | — | 3 → **5** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@denysoliveira2498` | 53.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 5 | 4/0 | 4/0 | **0/0** | 0/0 | 0 | 4/0 | 0 | 3 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ODeposito-je1cr` | 54.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Ronan_8684` | 43.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@jato_do_trap` | 43.0 | Pró-MBL / Gabinete Missão | 3 → **5** | 5 | 2/1 | 2/1 | **0/0** | 0/0 | 1 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@alysson7231` | 84.0 | Anti-MBL / Pró-Nando | 5 → **5** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@ALEXANDRECORREIADEOLIVEI-xy1zn` | 54.0 | Anti-MBL / Pró-Nando | 5 → **5** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@bansheedg7990` | 57.0 | Anti-MBL / Pró-Nando | 4 → **5** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@gabrielsimoes6245` | 63.0 | Anti-MBL / Pró-Nando | 2 → **4** | 100 | 6/15 | 6/14 | **0/1** | 0/1 | 12 | 6/1 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@cortesdamissão014` | 65.0 | Pró-MBL / Gabinete Missão | 4 → **4** | 61 | 2/1 | 2/0 | **1/0** | 1/0 | 0 | 2/0 | 1 | 1 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@phoenixxx164` | 75.0 | Anti-MBL / Pró-Nando | 2 → **4** | 40 | 5/9 | 2/6 | **0/2** | 0/1 | 4 | 2/2 | 0 | 1 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@RenanMendes-zd8hj` | 92.0 | Anti-MBL / Pró-Nando | 3 → **4** | 40 | 1/11 | 1/9 | **0/0** | 0/0 | 6 | 1/4 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@zeno1172` | 68.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 38 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Rafael-zz1zn` | 78.0 | Pró-MBL / Gabinete Missão | 3 → **4** | 34 | 5/0 | 5/0 | **0/0** | 0/0 | 0 | 5/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@vnc428` | 66.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 32 | 7/1 | 6/1 | **0/1** | 0/1 | 0 | 6/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@RomuloTelles-o7n` | 52.0 | Neutro / Misto | 4 → **4** | 28 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rafaelx742` | 100.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 27 | 6/0 | 6/0 | **0/0** | 0/0 | 0 | 6/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@GuilhermeGoncalves-dj9rd` | 52.0 | Neutro / Misto | 4 → **4** | 26 | 0/0 | 0/0 | **3/0** | 1/0 | 0 | 0/0 | 3 | 15 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@drewruiz2003` | 60.0 | Neutro / Misto | 4 → **4** | 25 | 2/3 | 2/3 | **0/1** | 0/1 | 0 | 2/2 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@RedSoulful` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 25 | 6/2 | 5/2 | **0/0** | 0/0 | 1 | 5/1 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Rafael_santos3` | 50.0 | Anti-MBL / Pró-Nando | 3 → **4** | 24 | 2/1 | 2/1 | **0/0** | 0/0 | 1 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ArtistaIndependente-r6u` | 63.0 | Anti-MBL / Pró-Nando | 3 → **4** | 23 | 0/1 | 0/1 | **3/0** | 1/0 | 0 | 0/1 | 3 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@darkvin3032` | 30.0 | — | 2 → **4** | 21 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@mthzzslv` | 60.0 | Anti-MBL / Pró-Nando | 1 → **4** | 21 | 4/7 | 4/5 | **0/0** | 0/0 | 5 | 4/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@BRUNOROCHA7` | 23.0 | — | 2 → **4** | 21 | 1/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@joaovitorvaladao8` | 50.0 | Neutro / Misto | 3 → **4** | 21 | 5/5 | 5/5 | **0/1** | 0/1 | 1 | 5/3 | 0 | 5 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@tortuguita8870` | 78.0 | Anti-MBL / Pró-Nando | 2 → **4** | 21 | 1/2 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Daan_Plague` | 55.0 | Anti-MBL / Pró-Nando | 2 → **4** | 20 | 7/5 | 5/3 | **0/0** | 0/0 | 1 | 5/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Qetuo1000` | 25.0 | — | 1 → **4** | 19 | 1/2 | 1/2 | **0/2** | 0/1 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@dan_alighieri` | 56.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 19 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@juliaverissimo55597` | 65.0 | Pró-MBL / Gabinete Missão | 3 → **4** | 19 | 2/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@lmsf7258` | 60.0 | Anti-MBL / Pró-Nando | 3 → **4** | 18 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@FARIASGARAGEG2` | 31.0 | — | 2 → **4** | 17 | 2/3 | 2/3 | **0/0** | 0/0 | 0 | 2/3 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jejdbishsusnsbns` | 54.0 | Pró-MBL / Gabinete Missão | 1 → **4** | 16 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Terpsichora` | 59.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 16 | 3/1 | 2/1 | **0/0** | 0/0 | 0 | 2/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@elfoamigo` | 57.0 | Neutro / Misto | 4 → **4** | 16 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rodrigojesus9118` | 52.0 | Neutro / Misto | 5 → **4** | 16 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@BrunnO6LS` | 50.0 | Anti-MBL / Pró-Nando | 3 → **4** | 15 | 1/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 2 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@deividluz` | 71.0 | Anti-MBL / Pró-Nando | 2 → **4** | 14 | 0/5 | 0/5 | **0/0** | 0/0 | 1 | 0/4 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@felcaedileracortes` | 15.0 | — | 2 → **4** | 14 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Thiagoventura12` | 65.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 14 | 5/1 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@cla40788` | 52.0 | Pró-MBL / Gabinete Missão | 3 → **4** | 14 | 1/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@waychelb9439` | 63.0 | Neutro / Misto | 3 → **4** | 14 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gabrielniimi6476` | 65.0 | Pró-MBL / Gabinete Missão | 3 → **4** | 14 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@popefrancis16` | 70.0 | — | 2 → **4** | 13 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ahwjeu38` | 70.0 | — | 2 → **4** | 13 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@HomersNew` | 23.0 | — | 2 → **4** | 13 | 2/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Cpaladin82` | 59.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 13 | 7/0 | 7/0 | **0/0** | 0/0 | 0 | 7/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gloria263` | 67.0 | Anti-MBL / Pró-Nando | 4 → **4** | 13 | 0/3 | 0/3 | **0/0** | 0/0 | 3 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@leoLL324` | 30.0 | — | 2 → **4** | 12 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@popcornenglishonline9548` | 15.0 | — | 2 → **4** | 12 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@maick05` | 15.0 | — | 1 → **4** | 12 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@joaorodolfoneves` | 44.0 | Pró-MBL / Gabinete Missão | 4 → **4** | 12 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gabrielcorrea8825` | 30.0 | — | 2 → **4** | 11 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@annacarolinazanin` | 70.0 | — | 2 → **4** | 11 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@lucas.menezes` | 40.0 | — | 3 → **4** | 11 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GauchoGaucho-ed5mr` | 63.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 11 | 3/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Gabrielhov` | 59.0 | Anti-MBL / Pró-Nando | 4 → **4** | 11 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@jackmatheus` | 70.0 | — | 2 → **4** | 10 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@raphaelt.8998` | 57.0 | Neutro / Misto | 4 → **4** | 10 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ABN-xx5to` | 40.0 | — | 2 → **4** | 10 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@josue111` | 23.0 | — | 2 → **4** | 10 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@tavernadogarry4348` | 67.0 | Anti-MBL / Pró-Nando | 4 → **4** | 10 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@clebinhominecraft6151` | 57.0 | Anti-MBL / Pró-Nando | 4 → **4** | 10 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@rafaelcarvalho8603` | 65.0 | Anti-MBL / Pró-Nando | 2 → **4** | 10 | 1/2 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@igorbarbosa7008` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 10 | 2/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@inglesdobrabo` | 33.0 | — | 2 → **4** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Charlesbirgoline` | 33.0 | — | 2 → **4** | 9 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@joaopedroalexandre8873` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 9 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@rmshulk` | 15.0 | — | 2 → **4** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@PELOPES-x2n` | 75.0 | Pró-MBL / Gabinete Missão | 1 → **4** | 9 | 2/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@mais_1_Luis` | 52.0 | Anti-MBL / Pró-Nando | 2 → **4** | 9 | 1/4 | 1/4 | **0/0** | 0/0 | 0 | 1/4 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@erikgaspar1802` | 63.0 | Anti-MBL / Pró-Nando | 3 → **4** | 9 | 0/2 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@juniorjunior1337` | 61.0 | Anti-MBL / Pró-Nando | 3 → **4** | 9 | 0/3 | 0/3 | **0/0** | 0/0 | 3 | 0/0 | 0 | 2 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@stephaniematos404` | 52.0 | Neutro / Misto | 5 → **4** | 9 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@samuell-z1p` | 52.0 | Pró-MBL / Gabinete Missão | 3 → **4** | 9 | 2/1 | 2/1 | **0/0** | 0/0 | 1 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@PelizaroTattoo` | 33.0 | — | 2 → **4** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@BillyWest-dp2sl` | 62.0 | Pró-MBL / Gabinete Missão | 3 → **4** | 8 | 5/0 | 5/0 | **0/0** | 0/0 | 0 | 5/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@brunozicka8163` | 50.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 8 | 1/0 | 1/0 | **1/0** | 1/0 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@historiasdabibliagod` | 63.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Johnny_peter_lime` | 70.0 | — | 2 → **4** | 8 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jacareganancioso7728` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@katianomoraes2362` | 23.0 | — | 2 → **4** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@CanalCoruja` | 23.0 | — | 2 → **4** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gabrielbohrer8826` | 75.0 | Pró-MBL / Gabinete Missão | 5 → **4** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Vinicioss11` | 62.0 | Anti-MBL / Pró-Nando | 4 → **4** | 8 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@eriksouza9912` | 62.0 | Anti-MBL / Pró-Nando | 3 → **4** | 8 | 0/4 | 0/3 | **0/0** | 0/0 | 3 | 0/0 | 0 | 4 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@LUTTIERO-3` | 59.0 | Pró-MBL / Gabinete Missão | 4 → **4** | 8 | 2/1 | 2/1 | **0/0** | 0/0 | 0 | 2/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@KeillaBispo` | 54.0 | Anti-MBL / Pró-Nando | 4 → **4** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@alisonrodriguesmusico6156` | 53.0 | Neutro / Misto | 2 → **4** | 7 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@erikstellet` | 30.0 | — | 2 → **4** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Jayonofc` | 23.0 | — | 2 → **4** | 7 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@iagomoronitv` | 52.0 | Anti-MBL / Pró-Nando | 2 → **4** | 7 | 0/2 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@andreygrosbelli7635` | 15.0 | — | 2 → **4** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@kevinribas6516` | 50.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 7 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@luanfreitas2303` | 62.0 | Anti-MBL / Pró-Nando | 2 → **4** | 7 | 1/5 | 1/3 | **0/1** | 0/1 | 1 | 1/2 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@smkbhz` | 51.0 | Anti-MBL / Pró-Nando | 4 → **4** | 7 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@PABLOCARRIELPEDROSO2004` | 57.0 | Anti-MBL / Pró-Nando | 3 → **4** | 7 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@BrunoNeves-s6l` | 55.0 | Neutro / Misto | 3 → **4** | 7 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Entertainment-ci2hu` | 52.0 | Anti-MBL / Pró-Nando | 3 → **4** | 7 | 0/2 | 0/2 | **0/2** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@lucasrdj2710` | 57.0 | Anti-MBL / Pró-Nando | 3 → **4** | 7 | 0/3 | 0/3 | **0/0** | 0/0 | 1 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Gaxinin` | 40.0 | — | 3 → **4** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@INTENSEBEDROOMMUSIC` | 40.0 | — | 3 → **4** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Biotrilheiro` | 30.0 | — | 2 → **4** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@barbosaandrade3007` | 54.0 | Anti-MBL / Pró-Nando | 2 → **4** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@mauricioschalch8080` | 23.0 | — | 2 → **4** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Vynicius.Theodor` | 23.0 | — | 2 → **4** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@dennissantos8219` | 59.0 | Pró-MBL / Gabinete Missão | 4 → **4** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Abraham-i7i8e` | 33.0 | — | 2 → **4** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ShinBR` | 25.0 | — | 2 → **4** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@mainling2` | 15.0 | — | 2 → **4** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@eduardoezequiel8147` | 52.0 | Pró-MBL / Gabinete Missão | 3 → **4** | 6 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@fabricio__a.s46` | 54.0 | Anti-MBL / Pró-Nando | 4 → **4** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@dilmatemanzaga7207` | 51.0 | Anti-MBL / Pró-Nando | 4 → **4** | 6 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@renansantos8141` | 47.0 | Pró-MBL / Gabinete Missão | 3 → **4** | 6 | 1/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@alfredneuman1` | 41.0 | Pró-MBL / Gabinete Missão | 4 → **4** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@otavio77777` | 100.0 | Anti-MBL / Pró-Nando | 3 → **4** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@barrovermelho8319` | 78.0 | Neutro / Misto | 4 → **4** | 6 | 1/1 | 1/1 | **1/0** | 1/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@matheusricardo6671` | 59.0 | Anti-MBL / Pró-Nando | 4 → **4** | 6 | 1/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@pwworld5222` | 57.0 | Anti-MBL / Pró-Nando | 5 → **4** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@vitorvill7296` | 60.0 | Pró-MBL / Gabinete Missão | 5 → **4** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@fabiana-n` | 57.0 | Pró-MBL / Gabinete Missão | 4 → **4** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Ninhull` | 93.0 | Anti-MBL / Pró-Nando | 4 → **4** | 6 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@rubensantuerpiomariano3263` | 62.0 | Anti-MBL / Pró-Nando | 3 → **4** | 6 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@marcusmendes7498` | 51.0 | Anti-MBL / Pró-Nando | 4 → **4** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@jamesstewanydasilvasantos9137` | 77.0 | Anti-MBL / Pró-Nando | 2 → **4** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Dr.RicardoCarniel` | 33.0 | — | 3 → **4** | 5 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@leonardodelimacortesbarbos2994` | 33.0 | — | 2 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@andrethunderstudiosbr3783` | 25.0 | — | 2 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@mauriciojsantana` | 23.0 | — | 2 → **4** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 2 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rodrigostein1669` | 23.0 | — | 2 → **4** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@BigoBigoBigo03` | 70.0 | — | 2 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@alvaromelquiades268` | 70.0 | — | 2 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ibraanco01` | 60.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@marceloo3000` | 15.0 | — | 2 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@helderoliveira1021` | 15.0 | — | 2 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@AlbertoMacielDF` | 15.0 | — | 2 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Eduardo-p8x9s` | 33.0 | — | 2 → **4** | 5 | 2/1 | 2/1 | **0/0** | 0/0 | 0 | 2/1 | 0 | 2 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@TiagoMafraPIRULITO` | 33.0 | — | 3 → **4** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@vanessamartinsdesouza1718` | 51.0 | Pró-MBL / Gabinete Missão | 3 → **4** | 5 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Tsts-w1s` | 33.0 | — | 2 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@fullthrottlemotorsport` | 23.0 | — | 2 → **4** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@HanrryMG42` | 23.0 | — | 2 → **4** | 5 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@juniorjesus5416` | 15.0 | — | 2 → **4** | 5 | 0/3 | 0/3 | **0/0** | 0/0 | 3 | 0/0 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@babiloniaNaosk8bb` | 54.0 | Anti-MBL / Pró-Nando | 3 → **4** | 5 | 0/3 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@modafoca9021` | 51.0 | Pró-MBL / Gabinete Missão | 4 → **4** | 5 | 1/0 | 1/0 | **1/0** | 1/0 | 0 | 1/0 | 1 | 2 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Joseph.Gomes63` | 76.0 | Pró-MBL / Gabinete Missão | 4 → **4** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@felipeguedes7515` | 56.0 | Anti-MBL / Pró-Nando | 3 → **4** | 5 | 0/2 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@geovanalemos5822` | 100.0 | Anti-MBL / Pró-Nando | 5 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@AnônimoBotafoguense` | 65.0 | Neutro / Misto | 2 → **4** | 5 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@OGLDUDU` | 72.0 | Anti-MBL / Pró-Nando | 4 → **4** | 5 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/1 | 0 | 1 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@junio1313` | 62.0 | Pró-MBL / Gabinete Missão | 3 → **4** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@LanPereira1914` | 57.0 | Anti-MBL / Pró-Nando | 4 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@infravermelho9168` | 57.0 | Anti-MBL / Pró-Nando | 4 → **4** | 5 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@cinnamonsoolr` | 53.0 | Anti-MBL / Pró-Nando | 3 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Thoughtspotslz` | 53.0 | Anti-MBL / Pró-Nando | 5 → **4** | 5 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@RaelSantos-n2i` | 54.0 | Anti-MBL / Pró-Nando | 3 → **4** | 5 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@RafaelSalvador-e8u` | 53.0 | Anti-MBL / Pró-Nando | 3 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@TROLLprofissional` | 53.0 | Anti-MBL / Pró-Nando | 5 → **4** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@diegoolimpio7756` | 61.0 | Anti-MBL / Pró-Nando | 4 → **4** | 5 | 1/1 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@julianaaguiar16` | 56.0 | Neutro / Misto | 3 → **4** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@vish5465` | 25.0 | — | 1 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@sheilasilva5005` | 15.0 | — | 2 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@TripanossauroUngido2` | 15.0 | — | 2 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@0xRenan` | 15.0 | — | 2 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@igorlemod6786` | 15.0 | — | 2 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@LuizMaceddo-p6z` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **4** | 4 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@nowhereallow` | 15.0 | — | 2 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@fontedevida1180` | 15.0 | — | 2 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@moisescosta4364` | 15.0 | — | 2 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@noobzinhobr2880` | 43.0 | — | 3 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ArthurOliveira-ti7jj` | 70.0 | — | 2 → **4** | 4 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@RyanKG1` | 15.0 | — | 2 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@EfsunDoVelhoTestamento` | 50.0 | Anti-MBL / Pró-Nando | 2 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Soldier2025z` | 54.0 | Anti-MBL / Pró-Nando | 2 → **4** | 4 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@zec4rol` | 38.0 | Anti-MBL / Pró-Nando | 3 → **4** | 4 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@MaxLimaGamer` | 100.0 | Anti-MBL / Pró-Nando | 5 → **4** | 4 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@oquendo1315` | 76.0 | Anti-MBL / Pró-Nando | 5 → **4** | 4 | 0/3 | 0/3 | **0/3** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Amber2077Music` | 70.0 | Anti-MBL / Pró-Nando | 4 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@bolinha12-q5t` | 84.0 | Anti-MBL / Pró-Nando | 3 → **4** | 4 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@GABRIELMEDEIROS7562` | 68.0 | Anti-MBL / Pró-Nando | 3 → **4** | 4 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ivancarlossl` | 65.0 | Anti-MBL / Pró-Nando | 3 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@gabrielteixeira5874` | 54.0 | Anti-MBL / Pró-Nando | 4 → **4** | 4 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@ovictorpontel` | 60.0 | Neutro / Misto | 3 → **4** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@baron_2001` | 51.0 | Anti-MBL / Pró-Nando | 4 → **4** | 4 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@VictorGuterres-kl9im` | 64.0 | Anti-MBL / Pró-Nando | 4 → **4** | 4 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@adeilsondias-e9g` | 56.0 | Anti-MBL / Pró-Nando | 4 → **4** | 4 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@ZK009` | 51.0 | Anti-MBL / Pró-Nando | 4 → **4** | 4 | 0/3 | 0/3 | **0/3** | 0/1 | 0 | 0/1 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@wagnerschiavon5155` | 51.0 | Anti-MBL / Pró-Nando | 4 → **4** | 4 | 0/2 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Ayon-p1l` | 56.0 | Neutro / Misto | 3 → **3** | 56 | 3/5 | 3/5 | **0/0** | 0/0 | 2 | 3/3 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@kraftmorrison` | 55.0 | Anti-MBL / Pró-Nando | 2 → **3** | 52 | 0/6 | 0/6 | **0/0** | 0/0 | 5 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Vitor0101F` | 70.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 48 | 6/6 | 6/6 | **0/4** | 0/1 | 2 | 6/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@lilkayne8609` | 39.0 | Pró-MBL / Gabinete Missão | 1 → **3** | 46 | 1/2 | 1/2 | **0/0** | 0/0 | 2 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@douglascastellobranco` | 23.0 | — | 2 → **3** | 44 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@cleberfreitas23` | 40.0 | — | 2 → **3** | 41 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ChristosVogel` | 56.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 40 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ChrisGoldfield` | 57.0 | Anti-MBL / Pró-Nando | 1 → **3** | 34 | 0/15 | 0/12 | **0/1** | 0/1 | 9 | 0/2 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@shin2164` | 57.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 30 | 4/0 | 4/0 | **0/0** | 0/0 | 0 | 4/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gabrielfigueiredo9786` | 57.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 29 | 4/2 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 3 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Xurumela` | 30.0 | — | 2 → **3** | 26 | 0/4 | 0/4 | **0/1** | 0/1 | 3 | 0/0 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@vnhitman` | 100.0 | Anti-MBL / Pró-Nando | 2 → **3** | 26 | 3/8 | 3/7 | **0/0** | 0/0 | 2 | 3/5 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@felipegomes2030` | 58.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 25 | 3/3 | 3/3 | **3/0** | 2/0 | 0 | 1/3 | 1 | 1 | 🟢 polo confirmado | Pró-MBL / Gabinete Missão |
| `@CesarDanziger` | 57.0 | Neutro / Misto | 2 → **3** | 25 | 4/4 | 4/3 | **0/0** | 0/0 | 3 | 4/0 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@kbs6025` | 70.0 | Anti-MBL / Pró-Nando | 2 → **3** | 23 | 2/6 | 2/6 | **0/0** | 0/0 | 5 | 2/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Mao1949s` | 53.0 | Anti-MBL / Pró-Nando | 3 → **3** | 23 | 0/1 | 0/1 | **9/0** | 1/0 | 1 | 0/0 | 9 | 12 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@artursouto8525` | 76.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 22 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Questts` | 25.0 | — | 1 → **3** | 22 | 2/3 | 1/3 | **0/0** | 0/0 | 0 | 1/3 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@LukeMustDie` | 50.0 | Anti-MBL / Pró-Nando | 2 → **3** | 22 | 1/2 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@IzzyT.N` | 57.0 | Neutro / Misto | 2 → **3** | 21 | 2/3 | 1/2 | **0/0** | 0/0 | 0 | 1/2 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@MatheusSouzavieir` | 75.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 19 | 3/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@brunotsuboi367` | 65.0 | Anti-MBL / Pró-Nando | 1 → **3** | 18 | 2/4 | 0/4 | **0/0** | 0/0 | 4 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@mosiahbrito` | 72.0 | Anti-MBL / Pró-Nando | 3 → **3** | 18 | 2/2 | 2/1 | **0/0** | 0/0 | 0 | 2/1 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@julee_11` | 25.0 | — | 1 → **3** | 17 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@TorcedorSãopaulino` | 60.0 | Pró-MBL / Gabinete Missão | 1 → **3** | 17 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 3 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@takecerto.oficial` | 52.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 16 | 3/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@CircuitoAlternativo763` | 58.0 | Neutro / Misto | 3 → **3** | 16 | 6/4 | 3/3 | **0/0** | 0/0 | 3 | 3/0 | 0 | 1 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@Magno-u7i` | 50.0 | Neutro / Misto | 1 → **3** | 15 | 1/1 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Nagi-g6e2h` | 75.0 | Anti-MBL / Pró-Nando | 3 → **3** | 15 | 0/10 | 0/10 | **0/1** | 0/1 | 0 | 0/9 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@xaviernasc` | 52.0 | Anti-MBL / Pró-Nando | 2 → **3** | 15 | 0/4 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@pandinha312` | 62.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 14 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@pedrolima8499` | 79.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 13 | 7/1 | 6/1 | **0/0** | 0/0 | 0 | 6/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Rodinho37` | 57.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 13 | 4/0 | 4/0 | **0/0** | 0/0 | 0 | 4/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@puppertheyeen` | 50.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 13 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ribamarbarbosa8789` | 30.0 | — | 2 → **3** | 12 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@luismendes2000-pg` | 55.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 12 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@caiomarastoni1031` | 15.0 | — | 2 → **3** | 12 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@wndesigner4995` | 50.0 | Neutro / Misto | 1 → **3** | 12 | 2/1 | 2/1 | **0/0** | 0/0 | 0 | 2/1 | 0 | 2 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@AuritaniaRufino` | 48.0 | Anti-MBL / Pró-Nando | 3 → **3** | 12 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@pegetox1` | 45.0 | Anti-MBL / Pró-Nando | 1 → **3** | 12 | 3/2 | 3/2 | **0/0** | 0/0 | 1 | 3/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@vidaderei-c2w` | 60.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 12 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@bruno601` | 72.0 | Anti-MBL / Pró-Nando | 3 → **3** | 12 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@aninhaXibiu-h9o` | 70.0 | Neutro / Misto | 3 → **3** | 12 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@edimarip` | 65.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 12 | 6/0 | 6/0 | **0/0** | 0/0 | 0 | 6/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ElizeuKorreia_14` | 43.0 | — | 1 → **3** | 11 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ernanigiovanihoffmannboeir9948` | 59.0 | Neutro / Misto | 2 → **3** | 11 | 2/1 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@matheusmonsores` | 54.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 11 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@TechIgor` | 45.0 | Anti-MBL / Pró-Nando | 2 → **3** | 11 | 1/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@FOUR_K2` | 65.0 | Anti-MBL / Pró-Nando | 5 → **3** | 11 | 1/2 | 1/2 | **0/0** | 0/0 | 0 | 1/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@GabrielDaSilvaSantos-j8q` | 15.0 | — | 1 → **3** | 10 | 2/2 | 2/1 | **0/1** | 0/1 | 0 | 2/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Stranger-j5h` | 15.0 | — | 1 → **3** | 10 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@renanbertolini2446` | 50.0 | Neutro / Misto | 2 → **3** | 10 | 1/2 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@SaltyHoldy` | 50.0 | Anti-MBL / Pró-Nando | 3 → **3** | 10 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@GIUSEPPE_KHADURA` | 100.0 | Anti-MBL / Pró-Nando | 3 → **3** | 10 | 0/10 | 0/10 | **0/10** | 0/2 | 0 | 0/10 | 0 | 0 | 🟢 polo confirmado | Anti-MBL / Pró-Nando |
| `@MariluZica-s2u` | 78.0 | Anti-MBL / Pró-Nando | 4 → **3** | 10 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Gabriela-ds3ki` | 57.0 | Neutro / Misto | 4 → **3** | 10 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Margiskov` | 61.0 | Anti-MBL / Pró-Nando | 3 → **3** | 10 | 0/2 | 0/2 | **1/1** | 1/1 | 0 | 0/1 | 1 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@luizneto1888` | 54.0 | Pró-MBL / Gabinete Missão | 4 → **3** | 10 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@balvesml5123` | 62.0 | Anti-MBL / Pró-Nando | 2 → **3** | 10 | 0/3 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Chris.123-m7l` | 65.0 | Anti-MBL / Pró-Nando | 2 → **3** | 10 | 1/2 | 1/2 | **0/0** | 0/0 | 2 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@henryslashinglosers` | 52.0 | Pró-MBL / Gabinete Missão | 4 → **3** | 10 | 2/5 | 2/2 | **1/0** | 1/0 | 0 | 1/2 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@QuaseQuasimodo` | 65.0 | Anti-MBL / Pró-Nando | 3 → **3** | 10 | 1/7 | 1/5 | **0/0** | 0/0 | 5 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@brendonblack9150` | 63.0 | Anti-MBL / Pró-Nando | 2 → **3** | 10 | 1/4 | 0/2 | **0/1** | 0/1 | 1 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@gabrielcamargo4004` | 58.0 | Anti-MBL / Pró-Nando | 2 → **3** | 10 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@flur9430` | 30.0 | — | 2 → **3** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Dnns-R1` | 15.0 | — | 2 → **3** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@felipemelo8707` | 33.0 | — | 3 → **3** | 9 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Giovani2354` | 70.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 9 | 3/0 | 1/0 | **1/0** | 1/0 | 0 | 1/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@robertfonseca08` | 30.0 | — | 2 → **3** | 8 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@nikcholasvasconcelos1238` | 30.0 | — | 2 → **3** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@luanmendes7135` | 52.0 | Pró-MBL / Gabinete Missão | 1 → **3** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@hudson3586` | 70.0 | — | 2 → **3** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@futebolarte9403` | 15.0 | — | 3 → **3** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@and-spike` | 50.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 8 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@canalevandrotech` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 8 | 4/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@amadeusk525` | 57.0 | Anti-MBL / Pró-Nando | 2 → **3** | 8 | 2/3 | 2/3 | **0/0** | 0/0 | 3 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Zehzaum1203` | 39.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@umnome9397` | 79.0 | Anti-MBL / Pró-Nando | 3 → **3** | 8 | 1/2 | 1/2 | **0/0** | 0/0 | 0 | 1/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@alexandregarcia6308` | 61.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 8 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@mk_trippin` | 88.0 | Pró-MBL / Gabinete Missão | 1 → **3** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@erickdeoliveira2176` | 50.0 | Anti-MBL / Pró-Nando | 3 → **3** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@SocratesAurelio` | 57.0 | Neutro / Misto | 5 → **3** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Wesley-uk1dx` | 57.0 | Pró-MBL / Gabinete Missão | 1 → **3** | 7 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@RenataDommarco_Arquitetura` | 15.0 | — | 2 → **3** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gustavonunes8038` | 40.0 | — | 3 → **3** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@lucasggp` | 50.0 | Anti-MBL / Pró-Nando | 2 → **3** | 7 | 0/2 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@wallacecaixeta3504` | 51.0 | — | 2 → **3** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@mauriciobruno9959` | 15.0 | — | 2 → **3** | 7 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jonathaoliveira6577` | 15.0 | — | 2 → **3** | 7 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@vnascimento3207` | 44.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 7 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@marllonabreu7759` | 75.0 | Anti-MBL / Pró-Nando | 3 → **3** | 7 | 1/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@mtbg4324` | 60.0 | Anti-MBL / Pró-Nando | 3 → **3** | 7 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@PedroGomes-mp1my` | 64.0 | Pró-MBL / Gabinete Missão | 4 → **3** | 7 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@santiagolima2663` | 53.0 | Anti-MBL / Pró-Nando | 3 → **3** | 7 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@CorretorAlecbauer` | 23.0 | — | 2 → **3** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@douglaswilliansa` | 23.0 | — | 2 → **3** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Qporradnomedisponive` | 70.0 | — | 2 → **3** | 6 | 2/2 | 2/2 | **0/0** | 0/0 | 0 | 2/2 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@luky21` | 15.0 | — | 2 → **3** | 6 | 2/1 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@MRoss1-14` | 30.0 | — | 2 → **3** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@croezinha` | 42.0 | Anti-MBL / Pró-Nando | 3 → **3** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Fabriciooberon` | 69.0 | Pró-MBL / Gabinete Missão | 4 → **3** | 6 | 1/0 | 1/0 | **2/0** | 1/0 | 0 | 1/0 | 2 | 1 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@ceci-machado` | 63.0 | Anti-MBL / Pró-Nando | 3 → **3** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@miltonscire1978` | 100.0 | Anti-MBL / Pró-Nando | 1 → **3** | 6 | 0/3 | 0/3 | **0/3** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@guilhermeveigadeandrade7428` | 64.0 | Anti-MBL / Pró-Nando | 4 → **3** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@williambaek6701` | 65.0 | Neutro / Misto | 1 → **3** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@NeverChanges-c9i` | 57.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@scroogemcduck18` | 52.0 | Anti-MBL / Pró-Nando | 3 → **3** | 6 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@submissiongrappler.3846` | 50.0 | Anti-MBL / Pró-Nando | 2 → **3** | 6 | 0/2 | 0/2 | **0/2** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@liedson6677` | 52.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 6 | 2/1 | 2/1 | **0/0** | 0/0 | 0 | 2/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@user-no5hl7zg8w` | 52.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 6 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@raiox4383` | 50.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Ritmundo123` | 33.0 | — | 2 → **3** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@bohme626` | 23.0 | — | 2 → **3** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@DunklerKaiser` | 23.0 | — | 2 → **3** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@eduardotorres8399` | 23.0 | — | 2 → **3** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@HenriqueDihh` | 70.0 | — | 2 → **3** | 5 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@AmauriMS` | 15.0 | — | 2 → **3** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Herrscher_dos_Debates` | 15.0 | — | 2 → **3** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@TheJorgereis2011` | 52.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 5 | 2/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gabrielarantes7371` | 23.0 | — | 2 → **3** | 5 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@matheusroberto2076` | 57.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@yanvictorsteinhaus5257` | 15.0 | — | 2 → **3** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@blark6582` | 52.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 5 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Jackson_Mendes` | 52.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 5 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@uilliam8617` | 47.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Matheuspalma` | 44.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 5 | 3/1 | 3/1 | **0/0** | 0/0 | 1 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@edsonramos9997` | 54.0 | Anti-MBL / Pró-Nando | 3 → **3** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@legadoceu2953` | 47.0 | Anti-MBL / Pró-Nando | 3 → **3** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@paulocesar1042` | 47.0 | Anti-MBL / Pró-Nando | 3 → **3** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@luizdca` | 93.0 | Anti-MBL / Pró-Nando | 2 → **3** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@gustavobaufleur3815` | 72.0 | Anti-MBL / Pró-Nando | 3 → **3** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Gutzsx` | 68.0 | Anti-MBL / Pró-Nando | 4 → **3** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@felipelira3186` | 66.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 5 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@DRacional_14` | 64.0 | Anti-MBL / Pró-Nando | 4 → **3** | 5 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Riber_o` | 63.0 | Anti-MBL / Pró-Nando | 3 → **3** | 5 | 1/2 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@azrail2198` | 58.0 | Neutro / Misto | 3 → **3** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@valeriarodrigues344` | 52.0 | Pró-MBL / Gabinete Missão | 5 → **3** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@pfoxir` | 50.0 | Anti-MBL / Pró-Nando | 3 → **3** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@mateusluan961` | 40.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@paulocosta9613` | 33.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@hugotrunks` | 52.0 | Anti-MBL / Pró-Nando | 2 → **3** | 4 | 0/2 | 0/2 | **0/2** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@CORTESAVENTUREIROS` | 33.0 | — | 3 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@guilherme_pato` | 70.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Deeeh87` | 23.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rafaelthesir` | 23.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@luanestofados` | 23.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@bananaefeijoada` | 70.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@SkinnyPeteBadd` | 70.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ansmirsagrifield2488` | 15.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jeffersonbastos2060` | 15.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@flavioaveraldo2280` | 51.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 4 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@girafaDaAmazonia1` | 15.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@shlomo_` | 15.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@mepsal` | 15.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rauan5294` | 15.0 | — | 3 → **3** | 4 | 1/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@raphael-sm1991` | 25.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@joao-ys4go` | 70.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@iamDanielMenezes` | 25.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@DlDA_GA` | 23.0 | — | 2 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rafanunes2310` | 23.0 | — | 2 → **3** | 4 | 1/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@JohnnWiller` | 23.0 | — | 2 → **3** | 4 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Olivercord` | 50.0 | Anti-MBL / Pró-Nando | 2 → **3** | 4 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@thiagocunha1340` | 51.0 | Pró-MBL / Gabinete Missão | 4 → **3** | 4 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@designerdaingenuidade` | 50.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 4 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@adilsonmatheus8436` | 71.0 | Anti-MBL / Pró-Nando | 2 → **3** | 4 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@celes8858` | 40.0 | Anti-MBL / Pró-Nando | 2 → **3** | 4 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@kleber6541` | 82.0 | Anti-MBL / Pró-Nando | 1 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@John_Silence` | 83.0 | Neutro / Misto | 4 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GGtechsolucoes` | 65.0 | Anti-MBL / Pró-Nando | 3 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Bernardo-m1v` | 57.0 | Anti-MBL / Pró-Nando | 3 → **3** | 4 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@natamisantiago6008` | 63.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 4 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gabrielschimendes7385` | 55.0 | Anti-MBL / Pró-Nando | 3 → **3** | 4 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@jorgera12345` | 56.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 4 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Gabriel-lv9ms` | 57.0 | Anti-MBL / Pró-Nando | 3 → **3** | 4 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/1 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@gabrieleforcell` | 54.0 | Anti-MBL / Pró-Nando | 3 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@GabrielSouza-yh4rs` | 54.0 | Anti-MBL / Pró-Nando | 4 → **3** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@ronaldoc.correa4037` | 54.0 | Anti-MBL / Pró-Nando | 2 → **3** | 4 | 0/3 | 0/3 | **0/1** | 0/1 | 0 | 0/3 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@MusicaAleatoria-n7g` | 43.0 | — | 2 → **3** | 3 | 1/1 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@MatheusSilva-qh7sr` | 25.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GustavoSilva-xz2rf` | 25.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rafaelnunes6657` | 59.0 | Anti-MBL / Pró-Nando | 1 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@ellazulis` | 40.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@terapiacentro` | 33.0 | — | 3 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@eduardosoderi6572` | 53.0 | Pró-MBL / Gabinete Missão | 3 → **3** | 3 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Brabhamdfv` | 70.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@paulo.dos.santos073` | 70.0 | — | 2 → **3** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Jonas.G.A` | 70.0 | — | 2 → **3** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@KAITEL1000` | 52.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Vindemusica` | 70.0 | — | 2 → **3** | 3 | 1/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@decristony2529` | 23.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@PietroKalebgame` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gustavorodriguesdaloco9875` | 52.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@VictorPrimo` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@lileverblack6693` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gabrielmonteiro3991` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jackson31294` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@tiagoandraderibeiro5898` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rafaelfranca3879` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@paulabernardes7426` | 15.0 | — | 2 → **3** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@julianorcosta7308` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@fblima4634` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@dan.r777` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@deadshot12312` | 15.0 | — | 2 → **3** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@lazarohenrrike` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@wellinton3599` | 33.0 | — | 3 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@karinacarvalho5541` | 40.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **2/0** | 1/0 | 0 | 0/0 | 2 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@fsoociety` | 40.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@dneves80` | 52.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 3 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@duduh83` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@chokdee365` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gleisondeandrade` | 15.0 | — | 2 → **3** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@brunotigre` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@kaizoudankan` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@semnome0409` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@duplaface-lojadeservicosem669` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@SurikatoW` | 15.0 | — | 2 → **3** | 3 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jorgedasilva4613` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@donnie_909` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@luizvarella3563` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@fagnerlago9395` | 15.0 | — | 2 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@crislanelyra9460` | 40.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 3 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@lucasgabriel-h7r1m` | 57.0 | Anti-MBL / Pró-Nando | 3 → **3** | 3 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@ppnt-o1q` | 43.0 | Anti-MBL / Pró-Nando | 3 → **3** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@juniniorlp5` | 78.0 | Anti-MBL / Pró-Nando | 3 → **3** | 3 | 0/2 | 0/2 | **0/1** | 0/1 | 0 | 0/1 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@gabrielangelo.z` | 97.0 | Pró-MBL / Gabinete Missão | 4 → **3** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@brunos5236` | 90.0 | Neutro / Misto | 5 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Ilvanete47` | 87.0 | Anti-MBL / Pró-Nando | 3 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@alexandre1891` | 100.0 | Anti-MBL / Pró-Nando | 1 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@paufurioso6692` | 79.0 | Anti-MBL / Pró-Nando | 2 → **3** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@insanityhere1062` | 62.0 | Anti-MBL / Pró-Nando | 4 → **3** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@junimsouza2369` | 89.0 | Anti-MBL / Pró-Nando | 2 → **3** | 3 | 0/2 | 0/2 | **0/1** | 0/1 | 1 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@leandrotavares8195` | 62.0 | Anti-MBL / Pró-Nando | 2 → **3** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ncsphilosopher7240` | 67.0 | Pró-MBL / Gabinete Missão | 2 → **3** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@jansenrogers2125` | 65.0 | Anti-MBL / Pró-Nando | 2 → **3** | 3 | 0/2 | 0/2 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@renedossantos8548` | 54.0 | Neutro / Misto | 4 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@guidias5697` | 50.0 | Anti-MBL / Pró-Nando | 3 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@MatheusCruz-e1s` | 57.0 | Anti-MBL / Pró-Nando | 2 → **3** | 3 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@edufreitas6530` | 50.0 | Neutro / Misto | 3 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rasek388` | 57.0 | Anti-MBL / Pró-Nando | 4 → **3** | 3 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@crissoares1423` | 57.0 | Anti-MBL / Pró-Nando | 3 → **3** | 3 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@sant6322` | 57.0 | Anti-MBL / Pró-Nando | 3 → **3** | 3 | 0/2 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@brunofelipebarros` | 53.0 | Anti-MBL / Pró-Nando | 3 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Jowie10` | 51.0 | Anti-MBL / Pró-Nando | 3 → **3** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Rossjorge117` | 51.0 | Anti-MBL / Pró-Nando | 3 → **3** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@felipepinto4779` | 51.0 | Anti-MBL / Pró-Nando | 4 → **3** | 3 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@LucasFernandes-c4m` | 50.0 | Anti-MBL / Pró-Nando | 3 → **3** | 3 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Cabessudo` | 60.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 43 | 7/2 | 6/1 | **0/0** | 0/0 | 0 | 6/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@cangalha` | 73.0 | Pró-MBL / Gabinete Missão | 1 → **2** | 36 | 4/1 | 4/1 | **0/0** | 0/0 | 1 | 4/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@covinhas137` | 70.0 | Anti-MBL / Pró-Nando | 1 → **2** | 35 | 0/2 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@franklenoencarnacao` | 55.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 33 | 3/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@aísabeondeacobramora` | 25.0 | — | 1 → **2** | 30 | 1/2 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@assanosun` | 55.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 29 | 3/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@l.b.9505` | 70.0 | Anti-MBL / Pró-Nando | 2 → **2** | 28 | 3/6 | 2/5 | **0/0** | 0/0 | 3 | 2/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Cybele_Maria` | 33.0 | — | 2 → **2** | 27 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@diegogamer2661` | 70.0 | Anti-MBL / Pró-Nando | 1 → **2** | 27 | 2/10 | 2/9 | **0/0** | 0/0 | 4 | 2/6 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@falaveve9465` | 15.0 | — | 1 → **2** | 25 | 0/0 | 0/0 | **11/0** | 1/0 | 0 | 0/0 | 11 | 11 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@nilrac777xp` | 57.0 | Anti-MBL / Pró-Nando | 2 → **2** | 22 | 0/3 | 0/3 | **0/1** | 0/1 | 2 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Boryss23` | 50.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 21 | 2/0 | 2/0 | **1/0** | 1/0 | 0 | 2/0 | 1 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@donniedarko4281` | 15.0 | — | 1 → **2** | 20 | 2/1 | 2/1 | **0/0** | 0/0 | 1 | 2/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@juniorortiz8602` | 55.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 20 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@franciscomoraes8464` | 52.0 | Pró-MBL / Gabinete Missão | 1 → **2** | 19 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gooningFatal` | 30.0 | — | 2 → **2** | 19 | 2/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@FellowRoach` | 58.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 19 | 2/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@lol55_00` | 57.0 | Neutro / Misto | 1 → **2** | 18 | 2/2 | 2/1 | **0/0** | 0/0 | 1 | 2/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GabrielRodrigues-o6n` | 57.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 18 | 2/1 | 1/1 | **0/1** | 0/1 | 0 | 1/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@viniciusalves3351` | 30.0 | — | 2 → **2** | 17 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@psicólogofeliperippel` | 60.0 | Anti-MBL / Pró-Nando | 1 → **2** | 17 | 2/4 | 1/2 | **0/0** | 0/0 | 2 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@bobo_bobao` | 57.0 | Anti-MBL / Pró-Nando | 2 → **2** | 17 | 0/8 | 0/7 | **0/0** | 0/0 | 7 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@guilhermefratin9532` | 15.0 | — | 1 → **2** | 16 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@kauaaraujo9026` | 45.0 | Anti-MBL / Pró-Nando | 1 → **2** | 16 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Thiago_Murasaki` | 53.0 | Pró-MBL / Gabinete Missão | 1 → **2** | 15 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@egydiojunior7441` | 45.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 15 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Tristtan-o1t` | 52.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 15 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@MatheusOliveira-sp8dm` | 68.0 | Anti-MBL / Pró-Nando | 1 → **2** | 14 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@CreepingDeath7` | 25.0 | — | 1 → **2** | 14 | 1/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@997RDS` | 15.0 | — | 1 → **2** | 14 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@MNiimai` | 40.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 14 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@matheusgamer35` | 62.0 | Anti-MBL / Pró-Nando | 4 → **2** | 14 | 1/3 | 1/2 | **0/0** | 0/0 | 0 | 1/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@amorosodasilvabr` | 70.0 | — | 2 → **2** | 13 | 5/7 | 5/7 | **0/0** | 0/0 | 7 | 5/0 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@LuizSMatos-dr9tz` | 25.0 | — | 1 → **2** | 13 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@TheMota07` | 30.0 | — | 2 → **2** | 13 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@boltzik` | 90.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 13 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@TalkWave_e` | 53.0 | Neutro / Misto | 3 → **2** | 13 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@hotlinejacket414` | 52.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 13 | 3/1 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@sóexisteeu153` | 40.0 | — | 2 → **2** | 12 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gabriel.19992` | 25.0 | — | 1 → **2** | 12 | 0/2 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 1 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@Tarádikievi` | 40.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 12 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ESTAPEANDO_O_MOURA` | 25.0 | — | 1 → **2** | 11 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@alexalmeida6893` | 57.0 | Pró-MBL / Gabinete Missão | 1 → **2** | 11 | 4/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@GabrielRibeiro-if3en` | 60.0 | Anti-MBL / Pró-Nando | 1 → **2** | 11 | 0/2 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@antonymota-w6b` | 52.0 | Anti-MBL / Pró-Nando | 2 → **2** | 11 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@hauenderson.santos` | 15.0 | — | 1 → **2** | 10 | 2/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Gabiruhbr` | 15.0 | — | 1 → **2** | 10 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@exkvll` | 60.0 | Anti-MBL / Pró-Nando | 3 → **2** | 10 | 0/2 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@paulohenriquesantos6505` | 70.0 | Pró-MBL / Gabinete Missão | 1 → **2** | 9 | 3/0 | 3/0 | **1/0** | 1/0 | 0 | 3/0 | 1 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@rianmoraes2330` | 57.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 9 | 2/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@pedrobellato` | 15.0 | — | 1 → **2** | 9 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@alerasolo` | 15.0 | — | 1 → **2** | 9 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@darko3409` | 67.0 | Anti-MBL / Pró-Nando | 2 → **2** | 9 | 0/4 | 0/3 | **0/0** | 0/0 | 3 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@otaviosilvasouza2677` | 57.0 | Anti-MBL / Pró-Nando | 1 → **2** | 9 | 1/4 | 1/3 | **0/0** | 0/0 | 3 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@guilhermekfwst` | 83.0 | Anti-MBL / Pró-Nando | 3 → **2** | 9 | 2/1 | 2/1 | **0/0** | 0/0 | 0 | 2/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@RenaN-ot6qb` | 62.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 9 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@misaemaria` | 70.0 | — | 2 → **2** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@marcelogoncruz` | 58.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@dribeiro13` | 33.0 | — | 2 → **2** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@1AleatorioQualquerAI` | 52.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 8 | 3/1 | 3/1 | **0/0** | 0/0 | 1 | 3/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@lordlion2821` | 25.0 | — | 1 → **2** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@italobr4327` | 49.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 8 | 2/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@luiskly` | 60.0 | Pró-MBL / Gabinete Missão | 1 → **2** | 8 | 3/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@usuarioastro6176` | 52.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 8 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@luccabattaglin2001` | 49.0 | Anti-MBL / Pró-Nando | 2 → **2** | 8 | 1/1 | 1/1 | **0/0** | 0/0 | 0 | 1/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gabrielz1nbr` | 39.0 | Anti-MBL / Pró-Nando | 1 → **2** | 8 | 0/3 | 0/3 | **0/0** | 0/0 | 0 | 0/3 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ppzuda` | 59.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@marionaldojunior8376` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 8 | 2/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@eduardovinicius7436` | 52.0 | Anti-MBL / Pró-Nando | 2 → **2** | 8 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@apolloica7009` | 50.0 | Neutro / Misto | 2 → **2** | 7 | 4/3 | 4/0 | **0/0** | 0/0 | 0 | 4/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@蘇銘-p5m` | 40.0 | — | 2 → **2** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@nefasto_666` | 15.0 | — | 1 → **2** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@likefatherandson` | 25.0 | — | 1 → **2** | 7 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Blackmiro_TV` | 15.0 | — | 1 → **2** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gabrielmoura4063` | 33.0 | — | 2 → **2** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@okcvxrg` | 15.0 | — | 2 → **2** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@pedrocamargo6136` | 50.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 7 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@MouraOliveira-ol7ek` | 44.0 | Anti-MBL / Pró-Nando | 2 → **2** | 7 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@MarcosBarbosa-zd2fw` | 66.0 | Anti-MBL / Pró-Nando | 2 → **2** | 7 | 0/3 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@madeira-x1r` | 75.0 | Neutro / Misto | 2 → **2** | 7 | 0/2 | 0/2 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Matheus-h2s1h` | 53.0 | Anti-MBL / Pró-Nando | 3 → **2** | 7 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@murilofortuna8150` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 7 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@lucasrafael1088` | 52.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 7 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@jlcb-j6r` | 70.0 | — | 2 → **2** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@osvaldocaruso2510` | 63.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 6 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@PauloRicardoBobsin-f4o` | 30.0 | — | 2 → **2** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@SergioEmanuelSilva` | 76.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@brunoichbinfdp` | 70.0 | — | 2 → **2** | 6 | 0/2 | 0/2 | **0/0** | 0/0 | 1 | 0/2 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@DoutorBarganha` | 15.0 | — | 1 → **2** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GabrielVoltolini-bj8pu` | 25.0 | — | 1 → **2** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@joaomarcos-ri7jc` | 33.0 | — | 2 → **2** | 6 | 3/0 | 3/0 | **0/0** | 0/0 | 0 | 3/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@OriginalKarasu` | 40.0 | — | 2 → **2** | 6 | 0/3 | 0/3 | **0/0** | 0/0 | 3 | 0/0 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@FelipeGomes-gu3fj` | 40.0 | — | 2 → **2** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Morsa1212` | 30.0 | — | 2 → **2** | 6 | 1/1 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Seginvale` | 73.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 6 | 2/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@paulodre07` | 23.0 | — | 2 → **2** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jamzttt` | 23.0 | — | 2 → **2** | 6 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@geovanasouza4027` | 49.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Aliceaparecida1` | 55.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 6 | 3/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 3 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@rodrigolippi4656` | 100.0 | Anti-MBL / Pró-Nando | 2 → **2** | 6 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@LuisGustavo-2380` | 50.0 | Anti-MBL / Pró-Nando | 3 → **2** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@lucasalves-u4p` | 50.0 | Anti-MBL / Pró-Nando | 3 → **2** | 6 | 1/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@denisestumpf3674` | 57.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 6 | 4/0 | 3/0 | **1/0** | 1/0 | 0 | 2/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@gabrielsoares1344` | 55.0 | Anti-MBL / Pró-Nando | 2 → **2** | 6 | 0/3 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gandalf1130` | 52.0 | Neutro / Misto | 3 → **2** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@opniaoco` | 25.0 | — | 1 → **2** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Yuri-hb5hj` | 70.0 | — | 2 → **2** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Bigode-q2j` | 70.0 | — | 2 → **2** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@TeoFernandesOficial` | 38.0 | — | 2 → **2** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@lhuskamikathoria` | 30.0 | — | 2 → **2** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@michaelstabele3112` | 70.0 | — | 2 → **2** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@blackcat-u1d` | 23.0 | — | 2 → **2** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@The_Cricket_is_Back` | 33.0 | — | 2 → **2** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Augusto-HS` | 30.0 | — | 2 → **2** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gabriel44479` | 54.0 | Anti-MBL / Pró-Nando | 2 → **2** | 5 | 0/2 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@cleberrodrigues2048` | 39.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@hudsoncalisto9572` | 88.0 | Neutro / Misto | 2 → **2** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gatopreto-c2n` | 78.0 | Anti-MBL / Pró-Nando | 3 → **2** | 5 | 0/4 | 0/4 | **0/0** | 0/0 | 1 | 0/3 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ruanc.3256` | 76.0 | Anti-MBL / Pró-Nando | 3 → **2** | 5 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@evertonjovito` | 71.0 | Anti-MBL / Pró-Nando | 3 → **2** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@explosionsgamertm5640` | 63.0 | Neutro / Misto | 3 → **2** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Samanosuke97D` | 61.0 | Anti-MBL / Pró-Nando | 3 → **2** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@oadmindavida` | 68.0 | Anti-MBL / Pró-Nando | 3 → **2** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Sr_Oliveira.7` | 71.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 5 | 2/1 | 2/1 | **0/0** | 0/0 | 1 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@bucetinha_suja8833` | 60.0 | Pró-MBL / Gabinete Missão | 1 → **2** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@IgorNascimento-m1k` | 50.0 | Anti-MBL / Pró-Nando | 3 → **2** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@user-jj6tw8mc3q` | 50.0 | Anti-MBL / Pró-Nando | 3 → **2** | 5 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Daniveloxx` | 25.0 | — | 1 → **2** | 4 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 2 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@mrcs99` | 70.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@JulianoKM10` | 70.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rogerioalvesdasilva7465` | 70.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Thetrader-r4e` | 70.0 | — | 2 → **2** | 4 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@whertzAmos` | 23.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@djalmanetto3226` | 60.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@jogadorn13301` | 23.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Jones___` | 23.0 | — | 2 → **2** | 4 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@logn8194` | 70.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@meatxudjvinilbh29` | 15.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@harveydb8675` | 41.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ganheidocoringa7987` | 56.0 | Pró-MBL / Gabinete Missão | 1 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@JoliotFronsac` | 35.0 | — | 1 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@youtub-fj8mu` | 33.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@henriquelima7852` | 41.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gabriel.batista` | 52.0 | Anti-MBL / Pró-Nando | 1 → **2** | 4 | 1/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@AndriwsDin` | 23.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@pedrosccp17` | 23.0 | — | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@JoaoAlmeida-nv6qe` | 39.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 4 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@felipepontes9919` | 39.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 4 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@carlos-sf2je` | 39.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 4 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@brendobr978` | 44.0 | Anti-MBL / Pró-Nando | 2 → **2** | 4 | 0/3 | 0/3 | **0/0** | 0/0 | 3 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@EliasFerreira-13iuL` | 39.0 | Anti-MBL / Pró-Nando | 2 → **2** | 4 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Tablete-c7b` | 39.0 | Anti-MBL / Pró-Nando | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@noctrabot` | 63.0 | Neutro / Misto | 4 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@UnderD.` | 53.0 | Anti-MBL / Pró-Nando | 3 → **2** | 4 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@doc_br0s2` | 79.0 | Neutro / Misto | 2 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@bios_01` | 54.0 | Anti-MBL / Pró-Nando | 2 → **2** | 4 | 0/2 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@davioliveira2772` | 52.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 4 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@vSixel` | 50.0 | Anti-MBL / Pró-Nando | 2 → **2** | 4 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@alanferreira6770` | 50.0 | Neutro / Misto | 3 → **2** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@JoaoCarlos-ov9ug` | 25.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@giovannemendes9926` | 25.0 | — | 1 → **2** | 3 | 0/2 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@klyzer5622` | 33.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@haufenofc` | 33.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Bruno_nogx` | 33.0 | — | 2 → **2** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@simaocesar167` | 33.0 | — | 2 → **2** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@LUKASZ11Nnn` | 70.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@kuloambrs4608` | 70.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 3 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@pedrovictor9138` | 70.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@CandyPoison5554` | 70.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ericmetal` | 70.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@RuanSilva` | 70.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rafaelmarques6648` | 70.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@MarilizaBf` | 23.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@leonardoandrade507` | 23.0 | — | 2 → **2** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@eltonfelipeamorim8340` | 23.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@R3N4RO` | 23.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@canaldowill5417` | 23.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@IsaqueOliveira-z7j` | 23.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@patrickcarvalho2081` | 23.0 | — | 2 → **2** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@NekoArcChaos` | 23.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@RonM-r3f` | 23.0 | — | 2 → **2** | 3 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@AndréFelipe-v7i` | 23.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@viniciusrli` | 23.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@oblivionbw815` | 15.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ohigãofnaf` | 15.0 | — | 2 → **2** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rubenssousaoliveira5766` | 15.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@TCODESERTSTORM` | 15.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ElaineFranco-rm5bk` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 3 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Felipe-gs7ds` | 25.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@healthfitness260` | 25.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@carlosvianna3239` | 41.0 | — | 2 → **2** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Nacgt` | 41.0 | — | 2 → **2** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@MárioRoberto-w8o` | 23.0 | — | 2 → **2** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Васили-ш8ф` | 23.0 | — | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jack25811` | 50.0 | Anti-MBL / Pró-Nando | 2 → **2** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@dank7481` | 47.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@MatheusSantos-ot9hq` | 40.0 | Anti-MBL / Pró-Nando | 2 → **2** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@sabinhod4309` | 40.0 | Anti-MBL / Pró-Nando | 2 → **2** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@vaivendo7000` | 100.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@davilemos9087` | 83.0 | Neutro / Misto | 3 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GabrielSantos-dw5xk` | 69.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@johnbr2446` | 73.0 | Neutro / Misto | 2 → **2** | 3 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@user-pz6jh` | 66.0 | Anti-MBL / Pró-Nando | 3 → **2** | 3 | 0/2 | 0/2 | **0/1** | 0/1 | 0 | 0/1 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@GabrieldeOliveira-p7n` | 53.0 | Neutro / Misto | 3 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@lanacarolinelimadesouza6669` | 50.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 3 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@bestbuild-b7z` | 57.0 | Anti-MBL / Pró-Nando | 3 → **2** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ANCOprime` | 55.0 | Anti-MBL / Pró-Nando | 3 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@periclesmagro4009` | 50.0 | Anti-MBL / Pró-Nando | 3 → **2** | 3 | 0/2 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@marciorodriguesfisioterapi7289` | 54.0 | Anti-MBL / Pró-Nando | 4 → **2** | 3 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@fernandobraz9821` | 53.0 | Anti-MBL / Pró-Nando | 2 → **2** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@samuelrodrigues5620` | 52.0 | Anti-MBL / Pró-Nando | 3 → **2** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@lucascosta-i6l9d` | 25.0 | — | 2 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@PauloFilho-j6w9o` | 25.0 | — | 2 → **2** | 2 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@JoaoVitor-fh5wq` | 25.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@alexsandro-if3gl` | 25.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@BieIzao` | 40.0 | — | 1 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@seitijp1` | 33.0 | — | 1 → **2** | 2 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ANDREOLIVEIRA-s3c` | 33.0 | — | 1 → **2** | 2 | 0/2 | 0/2 | **0/1** | 0/1 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@sommelier_de_pipoca` | 25.0 | — | 1 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@alienquizbr` | 25.0 | — | 1 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gabryelregys3597` | 25.0 | — | 1 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@tentandoTancarOBostil` | 25.0 | — | 1 → **2** | 2 | 0/0 | 0/0 | **2/0** | 1/0 | 0 | 0/0 | 2 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ILoveBoobs_ofc` | 65.0 | — | 2 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Felipesantarosa88` | 33.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@pedrohenriquetemistoclessi3273` | 33.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@mixstercortes` | 25.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@joaovitor12full` | 25.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@VSMM99` | 25.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GeovanVenâncio` | 25.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@isaachenrique7881` | 25.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GabrielSilva-wm1mq` | 70.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@venancionobreganobrega3235` | 64.0 | Anti-MBL / Pró-Nando | 2 → **2** | 2 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Luizpinho-b2w` | 70.0 | — | 2 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@entendendoautismocompsicologia` | 70.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Exxcelsi` | 70.0 | — | 2 → **2** | 2 | 1/1 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gabrielbatista5854` | 70.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jose_erik` | 70.0 | — | 2 → **2** | 2 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jefersonhyan` | 70.0 | — | 2 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@HannanZikan` | 70.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@robsonrbj2907` | 75.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@AgtonBruno` | 70.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rr9229` | 70.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jeffersonc8973` | 70.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@elvisribeiro8638` | 70.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@luishenriquegalhego` | 70.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@heriberglimadossantos2272` | 70.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@dogdeolho2338` | 53.0 | Anti-MBL / Pró-Nando | 2 → **2** | 2 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@Indrapiece` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@BichoPaulistano` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@adolphcervati6658` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@SlaSla-x7o` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@pedroharinelli` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@AiltonLeite-s1r` | 54.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 2 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@rubemlima8083` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GFP90` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@EGenehr` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@k-veira01` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Claive34` | 15.0 | — | 2 → **2** | 2 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@andreotsuka2466` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@samuelguilherme5150` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Lucas1991` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@dgl1160` | 15.0 | — | 2 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@bacchi_ad0` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@teto6c` | 15.0 | — | 2 → **2** | 2 | 1/0 | 1/0 | **1/0** | 1/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Jhemeezpsd` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@surubim-2` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@HeyKayman` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Sr.Marvinho0` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Eujazeved0` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@mannu8879` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@CortesdoPeregrinooficial` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Jvliano-h7p` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rodrigoribeiro936` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@carlosbrito3557` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@fernandosindarin7902` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jonatas2363` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@alamaim1563591263131` | 15.0 | — | 2 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@DcCoO` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ARCAOCULTA0` | 15.0 | — | 2 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@megasalesshopping` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Dholanda2010` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@D_Evertrex` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@zecagadoo-t1m` | 15.0 | — | 2 → **2** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Gustavo.Santos95` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ALuz-gr7jp` | 25.0 | — | 2 → **2** | 2 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@lj-ay8848` | 70.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@augustoandrade630` | 40.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ThiagoSilva-ho5no` | 25.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ricardo37557` | 48.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gladstonedelfino` | 41.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@AlberTrampo` | 15.0 | — | 2 → **2** | 2 | 0/1 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@MrEndersoOnN` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Johndeniel2` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@redk2374` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Srsky0` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@luanwitcher` | 15.0 | — | 2 → **2** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ydutraxd_9988` | 15.0 | — | 2 → **2** | 2 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@danielnitzsche973` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@O_mentiroso_` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@XTORM-TATTOO` | 15.0 | — | 2 → **2** | 2 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@LuisHenrique054` | 15.0 | — | 2 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GuustavoPetry` | 15.0 | — | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@elinaldo.ribeiro` | 15.0 | — | 2 → **2** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@torres_hesk3y` | 15.0 | — | 2 → **2** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@PauloFreitas-b3c` | 45.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@GustavoSilva-Lima` | 50.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@thiagoduarte2085` | 40.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 2 | 2/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@JohnatanKauaLeonelSilva` | 54.0 | Anti-MBL / Pró-Nando | 2 → **2** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@mateusoliveira9500` | 97.0 | Anti-MBL / Pró-Nando | 4 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Symbyose` | 84.0 | Neutro / Misto | 3 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@diegosilva3990` | 75.0 | Pró-MBL / Gabinete Missão | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@almeida1430` | 70.0 | Anti-MBL / Pró-Nando | 3 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@marcosgrillo2630` | 65.0 | Anti-MBL / Pró-Nando | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@LucasVinicius-dp5gd` | 64.0 | Anti-MBL / Pró-Nando | 4 → **2** | 2 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@luanvictor7673` | 63.0 | Anti-MBL / Pró-Nando | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@saladmilk` | 61.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@josillenecerina7288` | 83.0 | Anti-MBL / Pró-Nando | 2 → **2** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@antoniomendonca8352` | 83.0 | Neutro / Misto | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@victorthiago3717` | 86.0 | Neutro / Misto | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@FernandoNeris86` | 58.0 | Anti-MBL / Pró-Nando | 3 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@jonaslima1669` | 58.0 | Anti-MBL / Pró-Nando | 3 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@O_fantasma_Camarada` | 58.0 | Anti-MBL / Pró-Nando | 3 → **2** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@portaldiogoalvino` | 58.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@umjogadorqualquer5055` | 58.0 | Anti-MBL / Pró-Nando | 3 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@lucasmatos7550` | 57.0 | Anti-MBL / Pró-Nando | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@newt0504_` | 57.0 | Anti-MBL / Pró-Nando | 3 → **2** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@marllomcouto3763` | 56.0 | Neutro / Misto | 3 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rafaelbritotube` | 65.0 | Neutro / Misto | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ryanzeeera` | 55.0 | Anti-MBL / Pró-Nando | 3 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@animesonsupreme` | 54.0 | Pró-MBL / Gabinete Missão | 4 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@renansantanalopes8241` | 54.0 | Neutro / Misto | 4 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@marcosviniciusgomes6474` | 52.0 | Anti-MBL / Pró-Nando | 3 → **2** | 2 | 0/2 | 0/2 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Alexx_MM` | 50.0 | Neutro / Misto | 2 → **2** | 2 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@LeonardoOliveira0210` | 50.0 | Anti-MBL / Pró-Nando | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@NicholasMartins-i5q` | 50.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@daniloemrisco3641` | 50.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 2 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@daniloalves4918` | 62.0 | Pró-MBL / Gabinete Missão | 3 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@zonacinzentacortes` | 55.0 | Neutro / Misto | 4 → **2** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@natanaraujo4369` | 51.0 | Neutro / Misto | 3 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Taco-777c` | 51.0 | Anti-MBL / Pró-Nando | 4 → **2** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/1 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@EliteForexBR` | 51.0 | Anti-MBL / Pró-Nando | 3 → **2** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@winnicyusfernandes1759` | 51.0 | Pró-MBL / Gabinete Missão | 4 → **2** | 2 | 1/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Gorillaverde` | 50.0 | Neutro / Misto | 2 → **2** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@padrummond89` | 50.0 | Anti-MBL / Pró-Nando | 1 → **1** | 42 | 4/10 | 4/7 | **0/0** | 0/0 | 5 | 4/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@QueresMasUna` | 65.0 | Neutro / Misto | 2 → **1** | 33 | 0/0 | 0/0 | **2/0** | 1/0 | 0 | 0/0 | 2 | 1 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@carloscampos7327` | 54.0 | Anti-MBL / Pró-Nando | 2 → **1** | 27 | 6/4 | 3/2 | **0/0** | 0/0 | 1 | 3/1 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@npcopinião` | 53.0 | — | 1 → **1** | 25 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@tiago-brandao` | 72.0 | Anti-MBL / Pró-Nando | 4 → **1** | 22 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Leacim-z9b` | 55.0 | Anti-MBL / Pró-Nando | 1 → **1** | 20 | 3/3 | 2/2 | **0/0** | 0/0 | 1 | 2/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Thiago-1F28I` | 50.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 20 | 6/0 | 5/0 | **0/0** | 0/0 | 0 | 5/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@ryantyago4797` | 60.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 19 | 4/1 | 4/1 | **0/0** | 0/0 | 1 | 4/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@aikadxuk7303` | 60.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 17 | 6/0 | 6/0 | **0/0** | 0/0 | 0 | 6/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@R__86-SM` | 25.0 | — | 1 → **1** | 16 | 1/1 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rf_cip3111` | 45.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 16 | 2/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@GuilhermeSantos-hq6vk` | 35.0 | — | 1 → **1** | 14 | 0/2 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@graffitibombing9152` | 57.0 | Anti-MBL / Pró-Nando | 1 → **1** | 14 | 0/5 | 0/5 | **0/0** | 0/0 | 3 | 0/4 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@mserrano9644` | 40.0 | Anti-MBL / Pró-Nando | 1 → **1** | 14 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Kelvinmelolucas` | 40.0 | Anti-MBL / Pró-Nando | 1 → **1** | 14 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/1 | 0 | 1 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@rubinhofalkon8158` | 25.0 | — | 1 → **1** | 13 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@FutpediaMusic` | 25.0 | — | 1 → **1** | 13 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@mateusraulino7136` | 50.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 13 | 3/3 | 3/2 | **0/0** | 0/0 | 1 | 3/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@diegoalves8792` | 15.0 | — | 1 → **1** | 12 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@drielisantana1186` | 25.0 | — | 1 → **1** | 12 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@leonardosimeone1207` | 40.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 12 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@luiscoelho6022` | 52.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 12 | 3/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@marioluteroo` | 25.0 | — | 1 → **1** | 11 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@aameira2008` | 57.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 11 | 4/0 | 4/0 | **0/0** | 0/0 | 0 | 4/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@algoz1609` | 52.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 11 | 3/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 2 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@brayanmarcelo7739` | 45.0 | Anti-MBL / Pró-Nando | 1 → **1** | 11 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@zeias` | 15.0 | — | 1 → **1** | 10 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@cesarfeltrin5389` | 15.0 | — | 1 → **1** | 10 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@operadorsensato8043` | 25.0 | — | 1 → **1** | 10 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@giovanisilver2146` | 70.0 | Anti-MBL / Pró-Nando | 2 → **1** | 10 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Daniel_Mach` | 25.0 | — | 1 → **1** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@ranierea4650` | 15.0 | — | 1 → **1** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@eu.pauloneto` | 23.0 | — | 2 → **1** | 9 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@reinaldoneto4262` | 57.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 9 | 7/0 | 6/0 | **0/0** | 0/0 | 0 | 6/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@JoaoPedro-lg9kj` | 47.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 9 | 7/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 8 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Neves_G` | 15.0 | — | 1 → **1** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@idlesia` | 15.0 | — | 1 → **1** | 8 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@hederlessa7598` | 70.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@ronaldo3199` | 65.0 | Neutro / Misto | 2 → **1** | 8 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@HumbertoJunior55` | 52.0 | Pró-MBL / Gabinete Missão | 2 → **1** | 8 | 3/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@helencruz9371` | 60.0 | Anti-MBL / Pró-Nando | 2 → **1** | 8 | 2/5 | 1/5 | **0/0** | 0/0 | 5 | 1/0 | 0 | 2 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Jeff-jw7cd` | 52.0 | Anti-MBL / Pró-Nando | 1 → **1** | 8 | 1/3 | 1/1 | **0/0** | 0/0 | 1 | 1/0 | 0 | 2 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@lidsonoliveira8439` | 50.0 | Anti-MBL / Pró-Nando | 1 → **1** | 8 | 0/2 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@felipesales-ex9ld` | 25.0 | — | 1 → **1** | 7 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@deception3340` | 15.0 | — | 1 → **1** | 7 | 1/1 | 1/1 | **1/0** | 1/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Yago1984` | 25.0 | — | 1 → **1** | 7 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@nmm9064-v8q` | 15.0 | — | 1 → **1** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@PEIXERAN` | 15.0 | — | 1 → **1** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rodrigosantana9199` | 15.0 | — | 1 → **1** | 7 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@VitorSilva-pj2nl` | 39.0 | Anti-MBL / Pró-Nando | 1 → **1** | 7 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@jd825` | 25.0 | — | 1 → **1** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Mar.ksetup` | 15.0 | — | 1 → **1** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@howjones4739` | 15.0 | — | 1 → **1** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@luisabertolucci` | 15.0 | — | 1 → **1** | 6 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@CaixadeSkinner` | 15.0 | — | 1 → **1** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@antemarmendespacheco703` | 15.0 | — | 1 → **1** | 6 | 1/5 | 0/4 | **0/0** | 0/0 | 4 | 0/1 | 0 | 0 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@Ruiv-zf2zy` | 52.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 6 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@danielDsN` | 44.0 | Anti-MBL / Pró-Nando | 1 → **1** | 6 | 2/2 | 2/2 | **0/1** | 0/1 | 0 | 2/1 | 0 | 1 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@rogeriosvs3678` | 39.0 | Anti-MBL / Pró-Nando | 1 → **1** | 6 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@li-tz_yeager6051` | 35.0 | — | 1 → **1** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@robertselddon` | 15.0 | — | 1 → **1** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@hevickorion7950` | 15.0 | — | 1 → **1** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Ppaskovitch.777` | 15.0 | — | 1 → **1** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@matheussampaio1529` | 15.0 | — | 1 → **1** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@osmomentoshistoricos` | 33.0 | — | 1 → **1** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@happyghost3` | 25.0 | — | 1 → **1** | 5 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@arthurgodoy1108` | 15.0 | — | 1 → **1** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@brunorosaaleatorio3176` | 15.0 | — | 1 → **1** | 5 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Luisquerdo` | 15.0 | — | 1 → **1** | 5 | 1/2 | 1/2 | **0/0** | 0/0 | 2 | 1/1 | 0 | 1 | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) | — |
| `@PlumeriaObtusa` | 15.0 | — | 1 → **1** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@pedroaug113` | 15.0 | — | 1 → **1** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@guy-nt8xt` | 55.0 | Anti-MBL / Pró-Nando | 1 → **1** | 5 | 0/2 | 0/2 | **0/0** | 0/0 | 2 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@hawkecoustley4439` | 49.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 5 | 2/2 | 2/1 | **0/0** | 0/0 | 0 | 2/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@sandraregina-f3y` | 44.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 5 | 2/0 | 2/0 | **0/0** | 0/0 | 0 | 2/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@paulowatanabe5259` | 39.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 5 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@euaex4380` | 100.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 5 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@kovaks-is-1st` | 54.0 | Anti-MBL / Pró-Nando | 1 → **1** | 4 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@meneguelli7763` | 39.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 4 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@flaviohavanno4240` | 44.0 | Anti-MBL / Pró-Nando | 1 → **1** | 4 | 0/3 | 0/2 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@lucasbioeu5919` | 39.0 | Anti-MBL / Pró-Nando | 1 → **1** | 4 | 0/2 | 0/2 | **0/0** | 0/0 | 0 | 0/2 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@corneliahale7871` | 39.0 | Anti-MBL / Pró-Nando | 1 → **1** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@lucasdaniel3528` | 53.0 | Anti-MBL / Pró-Nando | 3 → **1** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@murilomarcal4434` | 52.0 | Neutro / Misto | 2 → **1** | 4 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@leonardosife` | 25.0 | — | 1 → **1** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@hetieversilva8060` | 70.0 | — | 2 → **1** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@carloshenrique-ov5nk` | 38.0 | — | 1 → **1** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Psycho-e6p` | 35.0 | — | 1 → **1** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@joaopedrorubin5051` | 25.0 | — | 1 → **1** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@viniciuscavalcante9366` | 33.0 | — | 1 → **1** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jefersonmauricio4735` | 100.0 | Anti-MBL / Pró-Nando | 2 → **1** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@gabriels0005` | 58.0 | Neutro / Misto | 3 → **1** | 3 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@spacecowboy-ttst` | 57.0 | Anti-MBL / Pró-Nando | 2 → **1** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@dalmodavid4619` | 65.0 | Anti-MBL / Pró-Nando | 2 → **1** | 3 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@vitorhugosantos152` | 64.0 | Anti-MBL / Pró-Nando | 4 → **1** | 3 | 0/3 | 0/3 | **0/0** | 0/0 | 3 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@bisk3la` | 56.0 | Pró-MBL / Gabinete Missão | 2 → **1** | 3 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Camarada1917` | 35.0 | — | 1 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@EduardoRoolim` | 25.0 | — | 1 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@diegooal8682` | 25.0 | — | 1 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@romariojoi` | 25.0 | — | 1 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Xy9d` | 25.0 | — | 1 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@josivanjo1390` | 35.0 | — | 1 → **1** | 2 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@slartibartfast...` | 35.0 | — | 1 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Luiseosaturno` | 25.0 | — | 1 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@VemSenhorJesus` | 65.0 | — | 2 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@TheRodrj` | 23.0 | — | 2 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@alfoetr00teimoso` | 35.0 | — | 1 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@dedemafra` | 43.0 | — | 1 → **1** | 2 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@OTaldoBeco` | 43.0 | — | 2 → **1** | 2 | 0/0 | 0/0 | **1/0** | 1/0 | 0 | 0/0 | 1 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@CarlosHenrique-tm2ko` | 40.0 | Anti-MBL / Pró-Nando | 1 → **1** | 2 | 0/2 | 0/2 | **0/0** | 0/0 | 2 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@edsonpadilha6077` | 70.0 | Neutro / Misto | 3 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@victoroliveira3704` | 60.0 | Neutro / Misto | 3 → **1** | 2 | 0/0 | 0/0 | **2/0** | 1/0 | 0 | 0/0 | 2 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@elizeugarcia2176` | 56.0 | Anti-MBL / Pró-Nando | 3 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@EuLuandeLima` | 55.0 | Neutro / Misto | 2 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Giiharaujooo` | 55.0 | Anti-MBL / Pró-Nando | 3 → **1** | 2 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@gleidson7281` | 53.0 | Neutro / Misto | 3 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@questionar-j1g` | 60.0 | Anti-MBL / Pró-Nando | 2 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@cyberlelek` | 54.0 | Anti-MBL / Pró-Nando | 4 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@mateusmakrov` | 70.0 | Pró-MBL / Gabinete Missão | 2 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@WalterMelo-f9j` | 50.0 | Pró-MBL / Gabinete Missão | 3 → **1** | 2 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@LucasAlves-rq3vr` | 35.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@vitor-hs6fi` | 25.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@lukebasso85` | 40.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@anonymus-i1n` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@williambatista1979` | 25.0 | — | 1 → **1** | 1 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@andersonsoufer9308` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Escalade766` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rafael9823` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@douglasmorais5861` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@celocf170` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@celovieira` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@IagoPinheiroB` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@canaldacici3330` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Gabriel_Borgmann` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@marcioribeiro4528` | 25.0 | — | 1 → **1** | 1 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gabrielbecker3640` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@dereckweyner` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@viniciustavolaro` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@pedrozelinski` | 25.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@profetacaxa` | 25.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Natan2702` | 55.0 | Anti-MBL / Pró-Nando | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@estudobiblico` | 15.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@lucassagrado` | 23.0 | — | 2 → **1** | 1 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@O_Rei` | 70.0 | — | 2 → **1** | 1 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rodrigoporto1210` | 70.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jeanricardo8066` | 15.0 | — | 2 → **1** | 1 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@guilhermealmeida8255` | 15.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@zezinbacana` | 15.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@jackenantes2380` | 15.0 | — | 2 → **1** | 1 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@davialexandre8242` | 15.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@gui_marcelino_pãoevinho` | 43.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@JoaoVictor-xx1gz` | 43.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@JoseRomero-hf6fo` | 25.0 | — | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@XDanRJ` | 41.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@welingtonalvares` | 15.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@nahthyy` | 15.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@joaopedroleite8998` | 15.0 | — | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@giovanni12494` | 40.0 | Anti-MBL / Pró-Nando | 1 → **1** | 1 | 0/1 | 0/1 | **0/0** | 0/0 | 1 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@adsonlima7450` | 100.0 | Anti-MBL / Pró-Nando | 4 → **1** | 1 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@deluca7547` | 68.0 | Anti-MBL / Pró-Nando | 3 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@MateusGomes-c9w` | 65.0 | Neutro / Misto | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@WilliamArantes91` | 65.0 | Pró-MBL / Gabinete Missão | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@sung-z9q` | 65.0 | Neutro / Misto | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@henriquemontebello953` | 73.0 | Anti-MBL / Pró-Nando | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@farofeiro2311` | 62.0 | Anti-MBL / Pró-Nando | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@gleyzer10` | 61.0 | Neutro / Misto | 3 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rcampos7857` | 67.0 | Anti-MBL / Pró-Nando | 3 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@Argos.0408` | 61.0 | Anti-MBL / Pró-Nando | 3 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@AntonioJose-sr4ni` | 70.0 | Neutro / Misto | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@realkoh9832` | 60.0 | Neutro / Misto | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@RaulRodrigues-w7e` | 68.0 | Pró-MBL / Gabinete Missão | 2 → **1** | 1 | 1/0 | 1/0 | **1/0** | 1/0 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@manifesto38` | 58.0 | Neutro / Misto | 3 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@Underratedv1` | 58.0 | Neutro / Misto | 3 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@rodriguesrodrigues6278` | 57.0 | Pró-MBL / Gabinete Missão | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@diogomarchetti6295` | 65.0 | Anti-MBL / Pró-Nando | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@RobsonSaturado` | 75.0 | Anti-MBL / Pró-Nando | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@olucas_cordeiro` | 54.0 | Neutro / Misto | 3 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@luismateus3845` | 54.0 | Anti-MBL / Pró-Nando | 2 → **1** | 1 | 0/1 | 0/1 | **0/0** | 0/0 | 0 | 0/1 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@muscle1017` | 56.0 | Anti-MBL / Pró-Nando | 3 → **1** | 1 | 0/1 | 0/1 | **0/1** | 0/1 | 0 | 0/0 | 0 | 0 | 🟤 UMA SÓ POSE, REPETIDA | — |
| `@thiagosantossantos3726` | 52.0 | Pró-MBL / Gabinete Missão | 1 → **1** | 1 | 1/0 | 1/0 | **0/0** | 0/0 | 0 | 1/0 | 0 | 0 | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) | — |
| `@Andradeubt` | 51.0 | Neutro / Misto | 3 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@kyateky9883` | 50.0 | Anti-MBL / Pró-Nando | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@flamengo81ggmax` | 53.0 | Anti-MBL / Pró-Nando | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@TheTruthGamePlayToday` | 60.0 | Anti-MBL / Pró-Nando | 1 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@paulogerminari2793` | 50.0 | Neutro / Misto | 3 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟢 sem polo nomeado (nada a corrigir) | — |
| `@GUIBALISTA` | 50.0 | Anti-MBL / Pró-Nando | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |
| `@plinioferozz` | 53.0 | Anti-MBL / Pró-Nando | 2 → **1** | 1 | 0/0 | 0/0 | **0/0** | 0/0 | 0 | 0/0 | 0 | 0 | 🟡 POLO FRÁGIL (≤1 pose própria) | — |

*Bruta* = contagem do detector (substring, qualquer lado da lista). *Relida* = com o escudo de citação/negação. *POSE* = mensagens que já são posição (acusação ou convocação). *Tema anti* = mensagens que levam o escândalo do lado anti sem declarar posição. *Genérico* = mensagens que batem em vocabulário dos dois lados. A coluna que nomeia polo é **POSE**, satisfeita a exigência de marcas distintas.

## 3. Rastro declarado × rastro verificável no acervo

`videos_count` do cadastro é contagem de **canais** vista pelo detector (com chats de live no cômputo). Quando o acervo não tem os comentários daquela coleta, o rastro não é conferível aqui — e o polo, nesse caso, fica sem segunda fonte.

Medindo o rastro no acervo, o `videos_count` do cadastro **subestima** a maioria: 589 contas aparecem em MAIS vídeos do que declaram, 160 em menos e 478 bateram exato. A mediana de mensagens por conta no acervo é 6. Fora desta amostra ficaram 96 das 1323 contas distintas do cadastro: não têm uma linha no acervo, e o rótulo de polo delas não tem nenhuma conferência externa.

Rastro cross-video medido × prova de polo — volume de presença não é adesão:

| Vídeos no acervo | Contas | sem POSE | polo nomeável (🟢/🔵) |
| :--- | :---: | :---: | :---: |
| ≥ 15 | 4 | 1 (25%) | 1 |
| 10–14 | 20 | 14 (70%) | 0 |
| 5–9 | 247 | 209 (85%) | 3 |
| 2–4 | 770 | 686 (89%) | 2 |
| 1 | 186 | 175 (94%) | 0 |

Nas 24 contas com rastro medido ≥ 10 vídeos, **1** tem polo nomeável com a prova do acervo (`@MR.CL0WN777`). As demais escrevem muito e não se declararam: são suspeitas de **volume**, e assim o cadastro deve tratá-las — não como militantes de um lado.

| Conta | declarados → acervo | Msgs | Polo no rótulo auditado | Veredito |
| :--- | :---: | :---: | :--- | :--- |
| `@Freidenker2` | 3 → **16** | 86 | Anti-MBL / Pró-Nando | 🟤 UMA SÓ POSE, REPETIDA |
| `@Aprimeiraeaultima` | 1 → **12** | 85 | Anti-MBL / Pró-Nando | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) |
| `@MR.CL0WN777` | 6 → **15** | 44 | Neutro / Misto | 🔵 polo novo (nomeável com esta prova) |
| `@carolpd20` | 2 → **11** | 79 | — | ⚫ ASSUNTO ANTI SEM POSE (leva o tema, não declara lado) |
| `@Meoow05` | 1 → **10** | 30 | Anti-MBL / Pró-Nando | 🟤 UMA SÓ POSE, REPETIDA |
| `@jaderZK` | 2 → **10** | 13 | — | 🟢 sem polo nomeado (nada a corrigir) |
| `@joaorafaeloliveira1781` | 2 → **10** | 15 | Anti-MBL / Pró-Nando | 🟡 POLO FRÁGIL (≤1 pose própria) |
| `@Lloyd·Water·GooÐ` | 2 → **10** | 12 | — | 🟢 sem polo nomeado (nada a corrigir) |
| `@Luiz-m7j3j` | 2 → **10** | 39 | Anti-MBL / Pró-Nando | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) |
| `@marcos1910f` | 2 → **10** | 17 | Anti-MBL / Pró-Nando | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) |
| `@vicoturo2` | 3 → **10** | 45 | Pró-MBL / Gabinete Missão | 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto) |
| `@OliverStudartStudart` | 2 → **9** | 19 | Anti-MBL / Pró-Nando | 🟡 POLO FRÁGIL (≤1 pose própria) |

| Conta | IMC | Canais declarados | Vídeos no acervo | Msgs no acervo | Situação |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `@noturnosoturno369` | 66.0 | 12 | 12 | 65 | ✅ conferível |
| `@NandoMouraOficial` | 50.0 | 10 | 11 | 72 | ✅ conferível |
| `@AdolfoNeto-s3l` | 70.0 | 9 | 11 | 25 | ✅ conferível |
| `@Alex-d1f5e` | 100.0 | 9 | 15 | 44 | ✅ conferível |
| `@JoãoVictorFerreira-v1i` | 80.0 | 9 | 15 | 61 | ✅ conferível |
| `@teslaéum.charlatão` | 57.0 | 8 | 8 | 13 | ✅ conferível |
| `@Gabriel-uh4ek` | 85.0 | 8 | 10 | 31 | ✅ conferível |
| `@Soares.combryq` | 51.0 | 8 | 12 | 27 | ✅ conferível |
| `@diegosoares3933` | 57.0 | 7 | 7 | 17 | ✅ conferível |
| `@reebotmind3327` | 61.0 | 7 | 9 | 26 | ✅ conferível |
| `@pedroamaral5139` | 52.0 | 6 | 6 | 14 | ✅ conferível |
| `@diegowenceslau4763` | 57.0 | 6 | 6 | 7 | ✅ conferível |
| `@williamscapini5758` | 52.0 | 6 | 6 | 9 | ✅ conferível |
| `@brekekekex` | 51.0 | 6 | 6 | 38 | ✅ conferível |
| `@ricardopereira8917` | 54.0 | 6 | 7 | 7 | ✅ conferível |
| `@2ΕΖ` | 56.0 | 6 | 7 | 23 | ✅ conferível |
| `@fa.de.crystal.beastx` | 83.0 | 6 | 8 | 12 | ✅ conferível |
| `@pettersondiniz6734` | 68.0 | 6 | 8 | 12 | ✅ conferível |
| `@fredbarradas4606` | 60.0 | 6 | 9 | 23 | ✅ conferível |
| `@Costapersonal` | 53.0 | 6 | 9 | 13 | ✅ conferível |
| `@Aberinkula9` | 81.0 | 6 | 10 | 44 | ✅ conferível |
| `@antonioon3157` | 75.0 | 6 | 11 | 26 | ✅ conferível |
| `@MR.CL0WN777` | 60.0 | 6 | 15 | 44 | ✅ conferível |
| `@brunos5236` | 90.0 | 5 | 3 | 3 | ✅ conferível |
| `@FOUR_K2` | 65.0 | 5 | 3 | 11 | ✅ conferível |
| `@SocratesAurelio` | 57.0 | 5 | 3 | 8 | ✅ conferível |
| `@valeriarodrigues344` | 52.0 | 5 | 3 | 5 | ✅ conferível |
| `@geovanalemos5822` | 100.0 | 5 | 4 | 5 | ✅ conferível |
| `@MaxLimaGamer` | 100.0 | 5 | 4 | 4 | ✅ conferível |
| `@oquendo1315` | 76.0 | 5 | 4 | 4 | ✅ conferível |
| `@gabrielbohrer8826` | 75.0 | 5 | 4 | 8 | ✅ conferível |
| `@pwworld5222` | 57.0 | 5 | 4 | 6 | ✅ conferível |
| `@vitorvill7296` | 60.0 | 5 | 4 | 6 | ✅ conferível |
| `@Thoughtspotslz` | 53.0 | 5 | 4 | 5 | ✅ conferível |
| `@TROLLprofissional` | 53.0 | 5 | 4 | 5 | ✅ conferível |
| `@stephaniematos404` | 52.0 | 5 | 4 | 9 | ✅ conferível |
| `@rodrigojesus9118` | 52.0 | 5 | 4 | 16 | ✅ conferível |
| `@italovaladares9546` | 52.0 | 5 | 5 | 12 | ✅ conferível |
| `@thulio1920` | 52.0 | 5 | 5 | 6 | ✅ conferível |
| `@pobrededireita14` | 100.0 | 5 | 5 | 11 | ✅ conferível |
| `@alysson7231` | 84.0 | 5 | 5 | 5 | ✅ conferível |
| `@edsonandrade.person` | 57.0 | 5 | 5 | 15 | ✅ conferível |
| `@iara_pimenta` | 57.0 | 5 | 5 | 15 | ✅ conferível |
| `@ALEXANDRECORREIADEOLIVEI-xy1zn` | 54.0 | 5 | 5 | 5 | ✅ conferível |
| `@pedroferreiradasilvajr239` | 58.0 | 5 | 5 | 10 | ✅ conferível |
| `@Nword2000` | 67.0 | 5 | 5 | 13 | ✅ conferível |
| `@Alon3.K7` | 57.0 | 5 | 5 | 16 | ✅ conferível |
| `@vini_cossio` | 50.0 | 5 | 5 | 17 | ✅ conferível |
| `@nick_9909` | 70.0 | 5 | 6 | 30 | ✅ conferível |
| `@Vanisssm` | 54.0 | 5 | 6 | 6 | ✅ conferível |
| `@muchacho35405` | 54.0 | 5 | 6 | 7 | ✅ conferível |
| `@thomasccpr` | 47.0 | 5 | 6 | 9 | ✅ conferível |
| `@valdipghistórias` | 80.0 | 5 | 6 | 9 | ✅ conferível |
| `@deadpoetzofficial5218` | 57.0 | 5 | 6 | 9 | ✅ conferível |
| `@Leandro97Silva28` | 67.0 | 5 | 6 | 9 | ✅ conferível |
| `@felpalm7375` | 55.0 | 5 | 6 | 16 | ✅ conferível |
| `@WdGDark` | 81.0 | 5 | 6 | 37 | ✅ conferível |
| `@hunterzerox9900` | 67.0 | 5 | 6 | 11 | ✅ conferível |
| `@artursouzika` | 63.0 | 5 | 6 | 18 | ✅ conferível |
| `@elvissantos3821` | 57.0 | 5 | 6 | 16 | ✅ conferível |
| `@AlphaNERD-c8o` | 52.0 | 5 | 6 | 15 | ✅ conferível |
| `@jessicaneiff1192` | 52.0 | 5 | 6 | 15 | ✅ conferível |
| `@matheusmelo1947` | 52.0 | 5 | 6 | 9 | ✅ conferível |
| `@jeffweynne` | 65.0 | 5 | 7 | 13 | ✅ conferível |
| `@saooran7364` | 52.0 | 5 | 7 | 21 | ✅ conferível |
| `@nathancarneiro6895` | 100.0 | 5 | 7 | 8 | ✅ conferível |
| `@AirtonSousaBr03` | 80.0 | 5 | 7 | 16 | ✅ conferível |
| `@cecillyana5508` | 52.0 | 5 | 7 | 21 | ✅ conferível |
| `@xrismoura` | 55.0 | 5 | 7 | 14 | ✅ conferível |
| `@angelicasilva8475` | 72.0 | 5 | 8 | 17 | ✅ conferível |
| `@jpbrilhante5373` | 72.0 | 5 | 8 | 14 | ✅ conferível |
| `@frajol444` | 57.0 | 5 | 8 | 18 | ✅ conferível |
| `@Williamctb2` | 52.0 | 5 | 8 | 10 | ✅ conferível |
| `@hevertonaraujo3939` | 65.0 | 5 | 9 | 17 | ✅ conferível |
| `@VictorSnake718` | 52.0 | 5 | 9 | 26 | ✅ conferível |
| `@perrykkjj` | 91.0 | 5 | 10 | 67 | ✅ conferível |
| `@ivonelphantomlord2989` | 54.0 | 5 | 10 | 11 | ✅ conferível |
| `@fsociety9999` | 73.0 | 5 | 10 | 53 | ✅ conferível |
| `@Gusttavo1967` | 73.0 | 5 | 10 | 40 | ✅ conferível |
| `@adsonlima7450` | 100.0 | 4 | 1 | 1 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@tiago-brandao` | 72.0 | 4 | 1 | 22 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@vitorhugosantos152` | 64.0 | 4 | 1 | 3 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@cyberlelek` | 54.0 | 4 | 1 | 2 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@mateusoliveira9500` | 97.0 | 4 | 2 | 2 | ✅ conferível |
| `@LucasVinicius-dp5gd` | 64.0 | 4 | 2 | 2 | ✅ conferível |
| `@noctrabot` | 63.0 | 4 | 2 | 4 | ✅ conferível |
| `@animesonsupreme` | 54.0 | 4 | 2 | 2 | ✅ conferível |
| `@renansantanalopes8241` | 54.0 | 4 | 2 | 2 | ✅ conferível |
| `@zonacinzentacortes` | 55.0 | 4 | 2 | 2 | ✅ conferível |
| `@Taco-777c` | 51.0 | 4 | 2 | 2 | ✅ conferível |
| `@matheusgamer35` | 62.0 | 4 | 2 | 14 | ✅ conferível |
| `@marciorodriguesfisioterapi7289` | 54.0 | 4 | 2 | 3 | ✅ conferível |
| `@winnicyusfernandes1759` | 51.0 | 4 | 2 | 2 | ✅ conferível |
| `@thiagocunha1340` | 51.0 | 4 | 3 | 4 | ✅ conferível |
| `@gabrielangelo.z` | 97.0 | 4 | 3 | 3 | ✅ conferível |
| `@John_Silence` | 83.0 | 4 | 3 | 4 | ✅ conferível |
| `@MariluZica-s2u` | 78.0 | 4 | 3 | 10 | ✅ conferível |
| `@Fabriciooberon` | 69.0 | 4 | 3 | 6 | ✅ conferível |
| `@Gutzsx` | 68.0 | 4 | 3 | 5 | ✅ conferível |
| `@insanityhere1062` | 62.0 | 4 | 3 | 3 | ✅ conferível |
| `@Gabriela-ds3ki` | 57.0 | 4 | 3 | 10 | ✅ conferível |
| `@renedossantos8548` | 54.0 | 4 | 3 | 3 | ✅ conferível |
| `@luizneto1888` | 54.0 | 4 | 3 | 10 | ✅ conferível |
| `@guilhermeveigadeandrade7428` | 64.0 | 4 | 3 | 6 | ✅ conferível |
| `@henryslashinglosers` | 52.0 | 4 | 3 | 10 | ✅ conferível |
| `@PedroGomes-mp1my` | 64.0 | 4 | 3 | 7 | ✅ conferível |
| `@DRacional_14` | 64.0 | 4 | 3 | 5 | ✅ conferível |
| `@rasek388` | 57.0 | 4 | 3 | 3 | ✅ conferível |
| `@GabrielSouza-yh4rs` | 54.0 | 4 | 3 | 4 | ✅ conferível |
| `@felipepinto4779` | 51.0 | 4 | 3 | 3 | ✅ conferível |
| `@dennissantos8219` | 59.0 | 4 | 4 | 6 | ✅ conferível |
| `@raphaelt.8998` | 57.0 | 4 | 4 | 10 | ✅ conferível |
| `@gloria263` | 67.0 | 4 | 4 | 13 | ✅ conferível |
| `@tavernadogarry4348` | 67.0 | 4 | 4 | 10 | ✅ conferível |
| `@cortesdamissão014` | 65.0 | 4 | 4 | 61 | ✅ conferível |
| `@fabricio__a.s46` | 54.0 | 4 | 4 | 6 | ✅ conferível |
| `@dilmatemanzaga7207` | 51.0 | 4 | 4 | 6 | ✅ conferível |
| `@smkbhz` | 51.0 | 4 | 4 | 7 | ✅ conferível |
| `@modafoca9021` | 51.0 | 4 | 4 | 5 | ✅ conferível |
| `@joaorodolfoneves` | 44.0 | 4 | 4 | 12 | ✅ conferível |
| `@alfredneuman1` | 41.0 | 4 | 4 | 6 | ✅ conferível |
| `@Joseph.Gomes63` | 76.0 | 4 | 4 | 5 | ✅ conferível |
| `@Amber2077Music` | 70.0 | 4 | 4 | 4 | ✅ conferível |
| `@OGLDUDU` | 72.0 | 4 | 4 | 5 | ✅ conferível |
| `@barrovermelho8319` | 78.0 | 4 | 4 | 6 | ✅ conferível |
| `@Gabrielhov` | 59.0 | 4 | 4 | 11 | ✅ conferível |
| `@LanPereira1914` | 57.0 | 4 | 4 | 5 | ✅ conferível |
| `@matheusricardo6671` | 59.0 | 4 | 4 | 6 | ✅ conferível |
| `@infravermelho9168` | 57.0 | 4 | 4 | 5 | ✅ conferível |
| `@clebinhominecraft6151` | 57.0 | 4 | 4 | 10 | ✅ conferível |
| `@gabrielteixeira5874` | 54.0 | 4 | 4 | 4 | ✅ conferível |
| `@RomuloTelles-o7n` | 52.0 | 4 | 4 | 28 | ✅ conferível |
| `@baron_2001` | 51.0 | 4 | 4 | 4 | ✅ conferível |
| `@elfoamigo` | 57.0 | 4 | 4 | 16 | ✅ conferível |
| `@fabiana-n` | 57.0 | 4 | 4 | 6 | ✅ conferível |
| `@Ninhull` | 93.0 | 4 | 4 | 6 | ✅ conferível |
| `@VictorGuterres-kl9im` | 64.0 | 4 | 4 | 4 | ✅ conferível |
| `@Vinicioss11` | 62.0 | 4 | 4 | 8 | ✅ conferível |
| `@diegoolimpio7756` | 61.0 | 4 | 4 | 5 | ✅ conferível |
| `@drewruiz2003` | 60.0 | 4 | 4 | 25 | ✅ conferível |
| `@LUTTIERO-3` | 59.0 | 4 | 4 | 8 | ✅ conferível |
| `@adeilsondias-e9g` | 56.0 | 4 | 4 | 4 | ✅ conferível |
| `@KeillaBispo` | 54.0 | 4 | 4 | 8 | ✅ conferível |
| `@GuilhermeGoncalves-dj9rd` | 52.0 | 4 | 4 | 26 | ✅ conferível |
| `@marcusmendes7498` | 51.0 | 4 | 4 | 6 | ✅ conferível |
| `@ZK009` | 51.0 | 4 | 4 | 4 | ✅ conferível |
| `@wagnerschiavon5155` | 51.0 | 4 | 4 | 4 | ✅ conferível |
| `@LUBRAX15W40` | 57.0 | 4 | 5 | 9 | ✅ conferível |
| `@ricardovieira5550` | 100.0 | 4 | 5 | 41 | ✅ conferível |
| `@BolsonaroDeCalcinha-p1x` | 51.0 | 4 | 5 | 6 | ✅ conferível |
| `@marina.albuquerque` | 41.0 | 4 | 5 | 6 | ✅ conferível |
| `@zTutiz` | 69.0 | 4 | 5 | 8 | ✅ conferível |
| `@Victor-bq1gx` | 75.0 | 4 | 5 | 8 | ✅ conferível |
| `@fabiomonteiro9357` | 74.0 | 4 | 5 | 17 | ✅ conferível |
| `@As-Caretas-do-Nando` | 72.0 | 4 | 5 | 16 | ✅ conferível |
| `@bansheedg7990` | 57.0 | 4 | 5 | 5 | ✅ conferível |
| `@LucasDolmayan7` | 75.0 | 4 | 5 | 10 | ✅ conferível |
| `@dreyneg4937` | 64.0 | 4 | 5 | 6 | ✅ conferível |
| `@gabrielrocha6723` | 57.0 | 4 | 5 | 6 | ✅ conferível |
| `@dennissacciotti5217` | 67.0 | 4 | 5 | 14 | ✅ conferível |
| `@victorrfraga8794` | 64.0 | 4 | 5 | 21 | ✅ conferível |
| `@RickOliveirax` | 54.0 | 4 | 5 | 12 | ✅ conferível |
| `@ferdinandnedel6363` | 51.0 | 4 | 5 | 6 | ✅ conferível |
| `@RodrigoOliveira-r2q` | 65.0 | 4 | 6 | 10 | ✅ conferível |
| `@Hsimonaio` | 33.0 | 4 | 6 | 11 | ✅ conferível |
| `@inceptionize1` | 72.0 | 4 | 6 | 11 | ✅ conferível |
| `@caiohenriquesp` | 46.0 | 4 | 6 | 8 | ✅ conferível |
| `@carolinecaldeira6318` | 68.0 | 4 | 6 | 33 | ✅ conferível |
| `@gabrielaalves5746` | 82.0 | 4 | 6 | 24 | ✅ conferível |
| `@caiocardoso8490` | 56.0 | 4 | 6 | 14 | ✅ conferível |
| `@vsenafx` | 57.0 | 4 | 6 | 14 | ✅ conferível |
| `@PRTGRA-hm5dd` | 72.0 | 4 | 6 | 7 | ✅ conferível |
| `@cirynalata3612` | 85.0 | 4 | 6 | 54 | ✅ conferível |
| `@mateussouzamt6888` | 69.0 | 4 | 6 | 12 | ✅ conferível |
| `@DanielDuarte-m4n` | 64.0 | 4 | 6 | 14 | ✅ conferível |
| `@fabioibafabio` | 59.0 | 4 | 6 | 23 | ✅ conferível |
| `@GabrielCurityba` | 51.0 | 4 | 6 | 12 | ✅ conferível |
| `@MarioUezu-z8z` | 51.0 | 4 | 6 | 12 | ✅ conferível |
| `@leandrodeveloper2162` | 51.0 | 4 | 6 | 7 | ✅ conferível |
| `@oalfa01` | 40.0 | 4 | 7 | 16 | ✅ conferível |
| `@MadJackkk` | 52.0 | 4 | 7 | 18 | ✅ conferível |
| `@GabrielSantos-rg5rl` | 51.0 | 4 | 7 | 16 | ✅ conferível |
| `@Cipher12345` | 67.0 | 4 | 7 | 34 | ✅ conferível |
| `@TheGios100` | 64.0 | 4 | 7 | 16 | ✅ conferível |
| `@LucasSoares-mh2nz` | 67.0 | 4 | 7 | 13 | ✅ conferível |
| `@andersonneo9749` | 54.0 | 4 | 7 | 10 | ✅ conferível |
| `@pedrocomcafe` | 52.0 | 4 | 7 | 14 | ✅ conferível |
| `@andreluizx` | 57.0 | 4 | 8 | 11 | ✅ conferível |
| `@ArauG8` | 50.0 | 4 | 8 | 23 | ✅ conferível |
| `@ikolaic` | 81.0 | 4 | 9 | 29 | ✅ conferível |
| `@micaelmello8886` | 64.0 | 4 | 9 | 14 | ✅ conferível |
| `@edsonpadilha6077` | 70.0 | 3 | 1 | 2 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@deluca7547` | 68.0 | 3 | 1 | 1 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@gleyzer10` | 61.0 | 3 | 1 | 1 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@rcampos7857` | 67.0 | 3 | 1 | 1 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@Argos.0408` | 61.0 | 3 | 1 | 1 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@victoroliveira3704` | 60.0 | 3 | 1 | 2 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@manifesto38` | 58.0 | 3 | 1 | 1 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@Underratedv1` | 58.0 | 3 | 1 | 1 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@gabriels0005` | 58.0 | 3 | 1 | 3 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@elizeugarcia2176` | 56.0 | 3 | 1 | 2 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@Giiharaujooo` | 55.0 | 3 | 1 | 2 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@olucas_cordeiro` | 54.0 | 3 | 1 | 1 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@muscle1017` | 56.0 | 3 | 1 | 1 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@gleidson7281` | 53.0 | 3 | 1 | 2 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@lucasdaniel3528` | 53.0 | 3 | 1 | 4 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@Andradeubt` | 51.0 | 3 | 1 | 1 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@paulogerminari2793` | 50.0 | 3 | 1 | 1 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@WalterMelo-f9j` | 50.0 | 3 | 1 | 2 | 🟠 só no acervo via cadastro (comentários não coletados) |
| `@dank7481` | 47.0 | 3 | 2 | 3 | ✅ conferível |
| `@davilemos9087` | 83.0 | 3 | 2 | 3 | ✅ conferível |
| `@Symbyose` | 84.0 | 3 | 2 | 2 | ✅ conferível |
| `@gatopreto-c2n` | 78.0 | 3 | 2 | 5 | ✅ conferível |
| `@ruanc.3256` | 76.0 | 3 | 2 | 5 | ✅ conferível |
| `@guilhermekfwst` | 83.0 | 3 | 2 | 9 | ✅ conferível |
| `@evertonjovito` | 71.0 | 3 | 2 | 5 | ✅ conferível |
| `@GabrielSantos-dw5xk` | 69.0 | 3 | 2 | 3 | ✅ conferível |
| `@almeida1430` | 70.0 | 3 | 2 | 2 | ✅ conferível |
| `@explosionsgamertm5640` | 63.0 | 3 | 2 | 5 | ✅ conferível |
| `@Samanosuke97D` | 61.0 | 3 | 2 | 5 | ✅ conferível |
| `@saladmilk` | 61.0 | 3 | 2 | 2 | ✅ conferível |
| `@exkvll` | 60.0 | 3 | 2 | 10 | ✅ conferível |
| `@user-pz6jh` | 66.0 | 3 | 2 | 3 | ✅ conferível |
| `@ppzuda` | 59.0 | 3 | 2 | 8 | ✅ conferível |
| `@FernandoNeris86` | 58.0 | 3 | 2 | 2 | ✅ conferível |
| `@oadmindavida` | 68.0 | 3 | 2 | 5 | ✅ conferível |
| `@jonaslima1669` | 58.0 | 3 | 2 | 2 | ✅ conferível |
| `@O_fantasma_Camarada` | 58.0 | 3 | 2 | 2 | ✅ conferível |
| `@portaldiogoalvino` | 58.0 | 3 | 2 | 2 | ✅ conferível |
| `@umjogadorqualquer5055` | 58.0 | 3 | 2 | 2 | ✅ conferível |
| `@newt0504_` | 57.0 | 3 | 2 | 2 | ✅ conferível |
| `@Sr_Oliveira.7` | 71.0 | 3 | 2 | 5 | ✅ conferível |
| `@marllomcouto3763` | 56.0 | 3 | 2 | 2 | ✅ conferível |
| `@ryanzeeera` | 55.0 | 3 | 2 | 2 | ✅ conferível |
| `@Matheus-h2s1h` | 53.0 | 3 | 2 | 7 | ✅ conferível |
| `@UnderD.` | 53.0 | 3 | 2 | 4 | ✅ conferível |
| `@marcosviniciusgomes6474` | 52.0 | 3 | 2 | 2 | ✅ conferível |
| `@GabrieldeOliveira-p7n` | 53.0 | 3 | 2 | 3 | ✅ conferível |
| `@LuisGustavo-2380` | 50.0 | 3 | 2 | 6 | ✅ conferível |
| `@lanacarolinelimadesouza6669` | 50.0 | 3 | 2 | 3 | ✅ conferível |
| `@NicholasMartins-i5q` | 50.0 | 3 | 2 | 2 | ✅ conferível |
| `@daniloemrisco3641` | 50.0 | 3 | 2 | 2 | ✅ conferível |
| `@daniloalves4918` | 62.0 | 3 | 2 | 2 | ✅ conferível |
| `@bestbuild-b7z` | 57.0 | 3 | 2 | 3 | ✅ conferível |
| `@ANCOprime` | 55.0 | 3 | 2 | 3 | ✅ conferível |
| `@natanaraujo4369` | 51.0 | 3 | 2 | 2 | ✅ conferível |
| `@lucasalves-u4p` | 50.0 | 3 | 2 | 6 | ✅ conferível |
| `@IgorNascimento-m1k` | 50.0 | 3 | 2 | 5 | ✅ conferível |
| `@periclesmagro4009` | 50.0 | 3 | 2 | 3 | ✅ conferível |
| `@FellowRoach` | 58.0 | 3 | 2 | 19 | ✅ conferível |
| `@denisestumpf3674` | 57.0 | 3 | 2 | 6 | ✅ conferível |
| `@TalkWave_e` | 53.0 | 3 | 2 | 13 | ✅ conferível |
| `@gandalf1130` | 52.0 | 3 | 2 | 6 | ✅ conferível |
| `@samuelrodrigues5620` | 52.0 | 3 | 2 | 3 | ✅ conferível |
| `@EliteForexBR` | 51.0 | 3 | 2 | 2 | ✅ conferível |
| `@alanferreira6770` | 50.0 | 3 | 2 | 4 | ✅ conferível |
| `@user-jj6tw8mc3q` | 50.0 | 3 | 2 | 5 | ✅ conferível |
| `@CORTESAVENTUREIROS` | 33.0 | 3 | 3 | 4 | ✅ conferível |
| `@terapiacentro` | 33.0 | 3 | 3 | 3 | ✅ conferível |
| `@eduardosoderi6572` | 53.0 | 3 | 3 | 3 | ✅ conferível |
| `@TheJorgereis2011` | 52.0 | 3 | 3 | 5 | ✅ conferível |
| `@futebolarte9403` | 15.0 | 3 | 3 | 8 | ✅ conferível |
| `@rauan5294` | 15.0 | 3 | 3 | 4 | ✅ conferível |
| `@wellinton3599` | 33.0 | 3 | 3 | 3 | ✅ conferível |
| `@gustavonunes8038` | 40.0 | 3 | 3 | 7 | ✅ conferível |
| `@felipemelo8707` | 33.0 | 3 | 3 | 9 | ✅ conferível |
| `@artursouto8525` | 76.0 | 3 | 3 | 22 | ✅ conferível |
| `@Nagi-g6e2h` | 75.0 | 3 | 3 | 15 | ✅ conferível |
| `@Mao1949s` | 53.0 | 3 | 3 | 23 | ✅ conferível |
| `@blark6582` | 52.0 | 3 | 3 | 5 | ✅ conferível |
| `@Jackson_Mendes` | 52.0 | 3 | 3 | 5 | ✅ conferível |
| `@designerdaingenuidade` | 50.0 | 3 | 3 | 4 | ✅ conferível |
| `@matheusmonsores` | 54.0 | 3 | 3 | 11 | ✅ conferível |
| `@uilliam8617` | 47.0 | 3 | 3 | 5 | ✅ conferível |
| `@AuritaniaRufino` | 48.0 | 3 | 3 | 12 | ✅ conferível |
| `@SaltyHoldy` | 50.0 | 3 | 3 | 10 | ✅ conferível |
| `@edsonramos9997` | 54.0 | 3 | 3 | 5 | ✅ conferível |
| `@marllonabreu7759` | 75.0 | 3 | 3 | 7 | ✅ conferível |
| `@legadoceu2953` | 47.0 | 3 | 3 | 5 | ✅ conferível |
| `@paulocesar1042` | 47.0 | 3 | 3 | 5 | ✅ conferível |
| `@lucasgabriel-h7r1m` | 57.0 | 3 | 3 | 3 | ✅ conferível |
| `@ppnt-o1q` | 43.0 | 3 | 3 | 3 | ✅ conferível |
| `@croezinha` | 42.0 | 3 | 3 | 6 | ✅ conferível |
| `@juniniorlp5` | 78.0 | 3 | 3 | 3 | ✅ conferível |
| `@GIUSEPPE_KHADURA` | 100.0 | 3 | 3 | 10 | ✅ conferível |
| `@Ilvanete47` | 87.0 | 3 | 3 | 3 | ✅ conferível |
| `@umnome9397` | 79.0 | 3 | 3 | 8 | ✅ conferível |
| `@mosiahbrito` | 72.0 | 3 | 3 | 18 | ✅ conferível |
| `@gustavobaufleur3815` | 72.0 | 3 | 3 | 5 | ✅ conferível |
| `@ceci-machado` | 63.0 | 3 | 3 | 6 | ✅ conferível |
| `@vidaderei-c2w` | 60.0 | 3 | 3 | 12 | ✅ conferível |
| `@mtbg4324` | 60.0 | 3 | 3 | 7 | ✅ conferível |
| `@GGtechsolucoes` | 65.0 | 3 | 3 | 4 | ✅ conferível |
| `@Bernardo-m1v` | 57.0 | 3 | 3 | 4 | ✅ conferível |
| `@natamisantiago6008` | 63.0 | 3 | 3 | 4 | ✅ conferível |
| `@bruno601` | 72.0 | 3 | 3 | 12 | ✅ conferível |
| `@alexandregarcia6308` | 61.0 | 3 | 3 | 8 | ✅ conferível |
| `@Margiskov` | 61.0 | 3 | 3 | 10 | ✅ conferível |
| `@gabrielschimendes7385` | 55.0 | 3 | 3 | 4 | ✅ conferível |
| `@aninhaXibiu-h9o` | 70.0 | 3 | 3 | 12 | ✅ conferível |
| `@jorgera12345` | 56.0 | 3 | 3 | 4 | ✅ conferível |
| `@felipelira3186` | 66.0 | 3 | 3 | 5 | ✅ conferível |
| `@erickdeoliveira2176` | 50.0 | 3 | 3 | 8 | ✅ conferível |
| `@guidias5697` | 50.0 | 3 | 3 | 3 | ✅ conferível |
| `@edimarip` | 65.0 | 3 | 3 | 12 | ✅ conferível |
| `@CircuitoAlternativo763` | 58.0 | 3 | 3 | 16 | ✅ conferível |
| `@Gabriel-lv9ms` | 57.0 | 3 | 3 | 4 | ✅ conferível |
| `@gabrieleforcell` | 54.0 | 3 | 3 | 4 | ✅ conferível |
| `@NeverChanges-c9i` | 57.0 | 3 | 3 | 6 | ✅ conferível |
| `@scroogemcduck18` | 52.0 | 3 | 3 | 6 | ✅ conferível |
| `@edufreitas6530` | 50.0 | 3 | 3 | 3 | ✅ conferível |
| `@QuaseQuasimodo` | 65.0 | 3 | 3 | 10 | ✅ conferível |
| `@Riber_o` | 63.0 | 3 | 3 | 5 | ✅ conferível |
| `@azrail2198` | 58.0 | 3 | 3 | 5 | ✅ conferível |
| `@shin2164` | 57.0 | 3 | 3 | 30 | ✅ conferível |
| `@crissoares1423` | 57.0 | 3 | 3 | 3 | ✅ conferível |
| `@sant6322` | 57.0 | 3 | 3 | 3 | ✅ conferível |
| `@Ayon-p1l` | 56.0 | 3 | 3 | 56 | ✅ conferível |
| `@brunofelipebarros` | 53.0 | 3 | 3 | 3 | ✅ conferível |
| `@santiagolima2663` | 53.0 | 3 | 3 | 7 | ✅ conferível |
| `@liedson6677` | 52.0 | 3 | 3 | 6 | ✅ conferível |
| `@user-no5hl7zg8w` | 52.0 | 3 | 3 | 6 | ✅ conferível |
| `@Jowie10` | 51.0 | 3 | 3 | 3 | ✅ conferível |
| `@Rossjorge117` | 51.0 | 3 | 3 | 3 | ✅ conferível |
| `@puppertheyeen` | 50.0 | 3 | 3 | 13 | ✅ conferível |
| `@pfoxir` | 50.0 | 3 | 3 | 5 | ✅ conferível |
| `@raiox4383` | 50.0 | 3 | 3 | 6 | ✅ conferível |
| `@LucasFernandes-c4m` | 50.0 | 3 | 3 | 3 | ✅ conferível |
| `@Gaxinin` | 40.0 | 3 | 4 | 6 | ✅ conferível |
| `@INTENSEBEDROOMMUSIC` | 40.0 | 3 | 4 | 6 | ✅ conferível |
| `@Dr.RicardoCarniel` | 33.0 | 3 | 4 | 5 | ✅ conferível |
| `@BillyWest-dp2sl` | 62.0 | 3 | 4 | 8 | ✅ conferível |
| `@noobzinhobr2880` | 43.0 | 3 | 4 | 4 | ✅ conferível |
| `@lucas.menezes` | 40.0 | 3 | 4 | 11 | ✅ conferível |
| `@TiagoMafraPIRULITO` | 33.0 | 3 | 4 | 5 | ✅ conferível |
| `@vanessamartinsdesouza1718` | 51.0 | 3 | 4 | 5 | ✅ conferível |
| `@ArtistaIndependente-r6u` | 63.0 | 3 | 4 | 23 | ✅ conferível |
| `@babiloniaNaosk8bb` | 54.0 | 3 | 4 | 5 | ✅ conferível |
| `@eduardoezequiel8147` | 52.0 | 3 | 4 | 6 | ✅ conferível |
| `@joaovitorvaladao8` | 50.0 | 3 | 4 | 21 | ✅ conferível |
| `@renansantos8141` | 47.0 | 3 | 4 | 6 | ✅ conferível |
| `@cla40788` | 52.0 | 3 | 4 | 14 | ✅ conferível |
| `@felipeguedes7515` | 56.0 | 3 | 4 | 5 | ✅ conferível |
| `@zec4rol` | 38.0 | 3 | 4 | 4 | ✅ conferível |
| `@otavio77777` | 100.0 | 3 | 4 | 6 | ✅ conferível |
| `@Rafael-zz1zn` | 78.0 | 3 | 4 | 34 | ✅ conferível |
| `@bolinha12-q5t` | 84.0 | 3 | 4 | 4 | ✅ conferível |
| `@GABRIELMEDEIROS7562` | 68.0 | 3 | 4 | 4 | ✅ conferível |
| `@waychelb9439` | 63.0 | 3 | 4 | 14 | ✅ conferível |
| `@erikgaspar1802` | 63.0 | 3 | 4 | 9 | ✅ conferível |
| `@junio1313` | 62.0 | 3 | 4 | 5 | ✅ conferível |
| `@PABLOCARRIELPEDROSO2004` | 57.0 | 3 | 4 | 7 | ✅ conferível |
| `@ivancarlossl` | 65.0 | 3 | 4 | 4 | ✅ conferível |
| `@BrunoNeves-s6l` | 55.0 | 3 | 4 | 7 | ✅ conferível |
| `@juniorjunior1337` | 61.0 | 3 | 4 | 9 | ✅ conferível |
| `@cinnamonsoolr` | 53.0 | 3 | 4 | 5 | ✅ conferível |
| `@ovictorpontel` | 60.0 | 3 | 4 | 4 | ✅ conferível |
| `@Entertainment-ci2hu` | 52.0 | 3 | 4 | 7 | ✅ conferível |
| `@RaelSantos-n2i` | 54.0 | 3 | 4 | 5 | ✅ conferível |
| `@RenanMendes-zd8hj` | 92.0 | 3 | 4 | 40 | ✅ conferível |
| `@RafaelSalvador-e8u` | 53.0 | 3 | 4 | 5 | ✅ conferível |
| `@samuell-z1p` | 52.0 | 3 | 4 | 9 | ✅ conferível |
| `@Rafael_santos3` | 50.0 | 3 | 4 | 24 | ✅ conferível |
| `@BrunnO6LS` | 50.0 | 3 | 4 | 15 | ✅ conferível |
| `@juliaverissimo55597` | 65.0 | 3 | 4 | 19 | ✅ conferível |
| `@gabrielniimi6476` | 65.0 | 3 | 4 | 14 | ✅ conferível |
| `@eriksouza9912` | 62.0 | 3 | 4 | 8 | ✅ conferível |
| `@rubensantuerpiomariano3263` | 62.0 | 3 | 4 | 6 | ✅ conferível |
| `@lmsf7258` | 60.0 | 3 | 4 | 18 | ✅ conferível |
| `@lucasrdj2710` | 57.0 | 3 | 4 | 7 | ✅ conferível |
| `@julianaaguiar16` | 56.0 | 3 | 4 | 5 | ✅ conferível |
| `@aranhaplaygames` | 75.0 | 3 | 5 | 25 | ✅ conferível |
| `@Leilane-Belli` | 40.0 | 3 | 5 | 13 | ✅ conferível |
| `@DionatanBauer1987` | 33.0 | 3 | 5 | 5 | ✅ conferível |
| `@simao1902` | 33.0 | 3 | 5 | 10 | ✅ conferível |
| `@azevedo2152` | 33.0 | 3 | 5 | 7 | ✅ conferível |
| `@Yanlin707` | 33.0 | 3 | 5 | 5 | ✅ conferível |
| `@Caroliner78` | 52.0 | 3 | 5 | 7 | ✅ conferível |
| `@gustavoenrique3377` | 70.0 | 3 | 5 | 68 | ✅ conferível |
| `@OLLEMSOCRAM` | 68.0 | 3 | 5 | 22 | ✅ conferível |
| `@neialves6409` | 60.0 | 3 | 5 | 11 | ✅ conferível |
| `@denysoliveira2498` | 53.0 | 3 | 5 | 5 | ✅ conferível |
| `@aureliomoreira3860` | 47.0 | 3 | 5 | 8 | ✅ conferível |
| `@ODeposito-je1cr` | 54.0 | 3 | 5 | 5 | ✅ conferível |
| `@Ronan_8684` | 43.0 | 3 | 5 | 5 | ✅ conferível |
| `@jato_do_trap` | 43.0 | 3 | 5 | 5 | ✅ conferível |
| `@AvozDoPensar` | 100.0 | 3 | 5 | 10 | ✅ conferível |
| `@opiumtacante` | 85.0 | 3 | 5 | 8 | ✅ conferível |
| `@implantandomoura2089` | 82.0 | 3 | 5 | 30 | ✅ conferível |
| `@jovemhipocrita` | 58.0 | 3 | 5 | 6 | ✅ conferível |
| `@d0t0is` | 72.0 | 3 | 5 | 36 | ✅ conferível |
| `@CYPERTRON20500` | 61.0 | 3 | 5 | 8 | ✅ conferível |
| `@Vechnoeak` | 59.0 | 3 | 5 | 18 | ✅ conferível |
| `@raphaelwesley9140` | 57.0 | 3 | 5 | 6 | ✅ conferível |
| `@m.jsouza2782` | 57.0 | 3 | 5 | 7 | ✅ conferível |
| `@isarm93` | 55.0 | 3 | 5 | 20 | ✅ conferível |
| `@PedroGabrielSilvadeSouza-k9l` | 52.0 | 3 | 6 | 22 | ✅ conferível |
| `@immany5562` | 57.0 | 3 | 6 | 11 | ✅ conferível |
| `@IllustriousUnknown416` | 78.0 | 3 | 6 | 40 | ✅ conferível |
| `@Dobermann_Dobermann` | 30.0 | 3 | 6 | 9 | ✅ conferível |
| `@karambadodox` | 68.0 | 3 | 6 | 14 | ✅ conferível |
| `@AkaliDLC` | 70.0 | 3 | 6 | 16 | ✅ conferível |
| `@juan9090yo` | 74.0 | 3 | 6 | 22 | ✅ conferível |
| `@phillipimurta6392` | 95.0 | 3 | 6 | 13 | ✅ conferível |
| `@maxhotta` | 64.0 | 3 | 6 | 11 | ✅ conferível |
| `@jivo9899` | 60.0 | 3 | 6 | 9 | ✅ conferível |
| `@marceloguerrastib` | 57.0 | 3 | 6 | 12 | ✅ conferível |
| `@erickfreitas4044` | 100.0 | 3 | 6 | 9 | ✅ conferível |
| `@hsuuyema6932` | 64.0 | 3 | 6 | 14 | ✅ conferível |
| `@guilhermebueno7282` | 53.0 | 3 | 6 | 10 | ✅ conferível |
| `@Wabi-um1xz` | 50.0 | 3 | 6 | 32 | ✅ conferível |
| `@GirafaCorinthianoo` | 65.0 | 3 | 7 | 62 | ✅ conferível |
| `@Luís_Santos-x8d` | 55.0 | 3 | 7 | 37 | ✅ conferível |
| `@brianflausinos` | 54.0 | 3 | 7 | 9 | ✅ conferível |
| `@NEStalgia` | 50.0 | 3 | 7 | 44 | ✅ conferível |
| `@geraldo209` | 58.0 | 3 | 7 | 18 | ✅ conferível |
| `@edwardnigh1765` | 52.0 | 3 | 7 | 17 | ✅ conferível |
| `@Alucard-Barcadi` | 58.0 | 3 | 7 | 58 | ✅ conferível |
| `@Matheuzi_n` | 100.0 | 3 | 7 | 11 | ✅ conferível |
| `@ionesouza2215` | 71.0 | 3 | 7 | 9 | ✅ conferível |
| `@militvmseparatistpavlistarvm` | 71.0 | 3 | 7 | 14 | ✅ conferível |
| `@Felipe_f` | 80.0 | 3 | 8 | 20 | ✅ conferível |
| `@vicoturo2` | 75.0 | 3 | 10 | 45 | ✅ conferível |
| `@Freidenker2` | 75.0 | 3 | 16 | 86 | ✅ conferível |

## 4. Ficha de cada conta cujo rótulo muda ou não tem prova

### `@Freidenker2` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 75.0 · `videos_count` declarado 3, **16 vídeos no acervo** (86 mensagens, +5 só no cadastro).
- **Canais onde aparece:** Arthur Petry, CHIEF ™️, Irmãos Dias Podcast, Nando Moura, Talk Flow, ZEZO - O Anti-Herói, —.
- **Prova:** bruta 2 pró / 13 anti → relida 2/11 → **POSE 0/2** (0/1 distintas) · tema anti 3 · genérico 2/6. 0 mensagens eram citação e 2 eram negação.
- **POSEs usadas pela conta:** `bots do mbl`×2.
- **O que a conta escreveu:**
  - “Sim, cheio de bots do mbl”
  - “Vamos ter que se acostumar com os bots do mbl.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “unca acusou de naz, seu mentiroso, é o mbl junto com o Eugenista e o Renan que acusava o Chief de nazi”
  - “não, Omissão não tem nem messes de criação e já tem a Refit e Beraldo, PT existe desde 1980 por exemplo. Em qual m”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Alex-d1f5e` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 9, **15 vídeos no acervo** (44 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, ZEZO - O Anti-Herói, —.
- **Prova:** bruta 0 pró / 12 anti → relida 0/7 → **POSE 0/3** (0/1 distintas) · tema anti 2 · genérico 0/2. 4 mensagens eram citação e 3 eram negação.
- **POSEs usadas pela conta:** `mamato`×4.
- **O que a conta escreveu:**
  - “Kumeru o mamato 😢 tudo dentu do mamato e nada fora do mamato”
  - “Kumeru o mamato 😢 tudo dentu do mamato e nada fora do mamato”
  - “pérola nos podcasts. Soltar lá a música do Gutão e do Mamato”
- **O que foi descontado (era citação/negação, não adesão):**
  - “"Comeram o Mamato. Você não ria." – Nando Moura Deveriamos fazer Daru”
  - “"Quem é o Emanuel?" é a pergunta que precisa ser feita pra todos os feli”
  - “21:56 "Eu não sei quem é thephallicman. Mas pode ser o Emanuel, eu não sei, então eu fui ver com o Emanuel lá e ele d”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@JoãoVictorFerreira-v1i` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 80.0 · `videos_count` declarado 9, **15 vídeos no acervo** (61 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, Irmãos Dias Podcast, Nando Moura, Talk Flow, Tá Gravando, luideverso, —.
- **Prova:** bruta 3 pró / 4 anti → relida 3/4 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 3/4. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Esquece o TSE , pensa em uma PADARIA.”
  - “guém aí não. (Contexto da porrada no Nando, isso é uma quadrilha) 8:52”
  - “c... Foda-se, ele não é candidato a nada. Os caras são pateticos.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MR.CL0WN777` — 🔵 polo novo (nomeável com esta prova)

- **No cadastro:** polo “Neutro / Misto” · categoria “⚠️ Operador Coordenado” · IMC 60.0 · `videos_count` declarado 6, **15 vídeos no acervo** (44 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, Podcast 3 irmãos, Sobreviva ao Brasil, ZEZO - O Anti-Herói, —.
- **Prova:** bruta 5 pró / 7 anti → relida 5/7 → **POSE 0/4** (0/2 distintas) · tema anti 3 · genérico 5/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bot do mbl`×3, `mamato`×1.
- **O que a conta escreveu:**
  - “o merd4s jajá ele mama o fundão eleitoral assim como o mamato que mamou 2x e não se elegeu e vem dizer que ele não”
  - “@Boryss23 kkkkkkkkkkk O BOT DO MBL NEM DISFARÇA 🤣🤣🤣🤣”
  - “PRA DEFENDER PARTIDO POLÍTICO QUE MERDA É ESSA SÓ TEM BOT DO MBL AQUI NOS COMENTÁRIOS OLHA O NÍVEL”
- **Proposta:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando”.

### `@Aprimeiraeaultima` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 75.0 · `videos_count` declarado 1, **12 vídeos no acervo** (85 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], História Cabeluda ¦ Gustavo Gaiofato, Irmãos Dias Podcast, NORMOSE, Nando Moura, Talk Flow, —.
- **Prova:** bruta 3 pró / 17 anti → relida 3/15 → **POSE 0/0** (0/0 distintas) · tema anti 4 · genérico 3/11. 0 mensagens eram citação e 3 eram negação.
- **O que a conta escreveu:**
  - “gado e assinado pelos membros do missão falando que o eugenista esta junto com eles, não significa nada? O próprio Re”
  - “O documento assinado por eles mesmos do partido missão falando que o eugenista estava junto com eles (sendo q”
  - “sinado por eles mesmos do partido missão falando que o eugenista estava junto com eles (sendo q o Renan disse q nem con”
- **O que foi descontado (era citação/negação, não adesão):**
  - “formação, sendo q o próprio Renan diz q não conhece o eugenista, absurdo!”
  - “junto com eles (sendo q o Renan disse q nem conhecia o eugenista) não significada nada? Ta bom!”
  - “​ @pedroassis7972 não mentiu em nada, eles não conseguem desmentir algo que está gr”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@noturnosoturno369` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 66.0 · `videos_count` declarado 12, **12 vídeos no acervo** (65 mensagens, +3 só no cadastro).
- **Canais onde aparece:** TV Coiote, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “cenário de um exército cujo comandante tem uma foto do Bigodinho-alemão na parede... e vc sendo um mestiço latino-ameri”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@antonioon3157` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 75.0 · `videos_count` declarado 6, **11 vídeos no acervo** (26 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, Tamir Felipe, croezinha, luideverso, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “em tirar a vida dessa pessoa são coisas diferentes. A Glenda tem que avaliar processar o metrópole”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@AdolfoNeto-s3l` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 70.0 · `videos_count` declarado 9, **11 vídeos no acervo** (25 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Podcast 3 irmãos, ZEZO - O Anti-Herói, luideverso, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/1** (0/1 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `nando moura tem razao`×1.
- **O que a conta escreveu:**
  - “Nando Moura tem razão, esses caras do mbl se revelaram ser a escória da huma”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Meoow05` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 68.0 · `videos_count` declarado 1, **10 vídeos no acervo** (30 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, Talk Flow, —.
- **Prova:** bruta 1 pró / 3 anti → relida 1/3 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 1/2. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bot do mbl`×1.
- **O que a conta escreveu:**
  - “A quantidade de BOT do MBL no Podcast é assustadora. Os caras estão desesperados.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@joaorafaeloliveira1781` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 63.0 · `videos_count` declarado 2, **10 vídeos no acervo** (15 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Cortes do Flow [OFICIAL], Irmãos Dias Podcast, Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “E as outras 94 acusações? Kkkkkkkkk”
  - “Os áudios do Renato Batista sobre raças não tem edição....”
  - “As oncinhas entraram em crise nos comentários kkkkkkkkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Luiz-m7j3j` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 82.0 · `videos_count` declarado 2, **10 vídeos no acervo** (39 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Ação Horizontal, Cortes do Flow [OFICIAL], NORMOSE, Nando Moura, —.
- **Prova:** bruta 2 pró / 10 anti → relida 0/9 → **POSE 0/0** (0/0 distintas) · tema anti 4 · genérico 0/5. 2 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “​ @mrnononono3 e o Renan aplaudindo o artigo de Kurtis Yarvin dizendo que era divertido ser n@z!?”
  - “entando o teor de etanol na gasolina? É mentira o Theo phallic Man? É mentira os aplausos do Renan ao artigo que o Kurtis”
  - “É mentira os aplausos do Renan ao artigo que o Kurtis Yarvin exalta o grupo dizendo que era divertido ser n@z!?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “"VAMOS QUESTIONAR TUDO" 2020 "VAMOS CENSURAR TUDO" 2026”
  - “"VAMOS QUESTIONAR TUDO" 2020 "VAMOS CENSURAR TUDO" 2026”
  - “"VAMOS QUESTIONAR TUDO" 2020 "VAMOS CENSURAR TUDO" 2026”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@marcos1910f` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto” · IMC 98.0 · `videos_count` declarado 2, **10 vídeos no acervo** (17 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, História Cabeluda ¦ Gustavo Gaiofato, Nando Moura, Podcast 3 irmãos, Tamir Felipe, —.
- **Prova:** bruta 2 pró / 2 anti → relida 1/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/2. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vamos questionar tudo menos o mbl”
  - “O phallic man é o Emanuel telles chaves, é o herdeiro do grupo telle”
  - “O phallic man é o Emanuel telles chaves, é o herdeiro do grupo telles, dono da c”
- **O que foi descontado (era citação/negação, não adesão):**
  - “"vamos questionar tudo"(menos o mbl)”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@perrykkjj` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto” · IMC 91.0 · `videos_count` declarado 5, **10 vídeos no acervo** (67 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Ação Horizontal, Nando Moura, Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 1 pró / 7 anti → relida 1/6 → **POSE 0/2** (0/1 distintas) · tema anti 1 · genérico 1/3. 1 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×2.
- **O que a conta escreveu:**
  - “Na hora que ele falou do mamato cool de areia, nem o Igor segurou a risada kkkkkkkkkkk”
  - “Comeram o mamato 😢😢😢”
- **O que foi descontado (era citação/negação, não adesão):**
  - “kkk foi feito pelo advogado do próprio MBL dizendo que Emanuel e IAN estão juntos com o MBL. Mas tá bom, o caso está”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Gabriel-uh4ek` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 85.0 · `videos_count` declarado 8, **10 vídeos no acervo** (31 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Petry esquece o mérito e pensa numa padaria”
  - “Esquece o mérito e pensa numa padaria 🍩”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@vicoturo2` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 75.0 · `videos_count` declarado 3, **10 vídeos no acervo** (45 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Ação Horizontal, Cortes do Flow [OFICIAL], História Cabeluda ¦ Gustavo Gaiofato, NORMOSE, Talk Flow, Tamir Felipe, —.
- **Prova:** bruta 6 pró / 4 anti → relida 5/3 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 5/3. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Você tá falando de uma coisa e eu falando de outra. A Glenda falou de mentir, mas quem sugeriu arranjar alguém para”
  - “anhou por causa deles. É tão irrelevante que existe um dossiê do Kim da época da Dilma. Tão irrelevante que o Flávio”
  - “@DRK_0s Você sabe que Emanuel não é um bilionário dos EUA e sim um apoiador Brasilei”
- **O que foi descontado (era citação/negação, não adesão):**
  - “nde nada de ficarem combinando cargo para o pessoal da quadrilha dele em pleno 2026. Ele realmente não mentiu. Nando nu”
  - “oal da quadrilha dele em pleno 2026. Ele realmente não mentiu. Nando nunca mudou uma vírgula do que é. Continua pedi”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Aberinkula9` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 81.0 · `videos_count` declarado 6, **10 vídeos no acervo** (44 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 5 anti → relida 0/4 → **POSE 0/1** (0/1 distintas) · tema anti 3 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Será que foi na própria live do Mamato? 😮”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Nada fora da padaria.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ivonelphantomlord2989` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 54.0 · `videos_count` declarado 5, **10 vídeos no acervo** (11 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Irmãos Dias Podcast, Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Quero que este partido missão suma, tão rápido quanto surgiu... Vergonha de um dia t”
  - “o MBL consegue enganar a gadaiada, vocês são canalhas, Partido missão não merece nem voto de síndico de apartamento.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@fsociety9999` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 73.0 · `videos_count` declarado 5, **10 vídeos no acervo** (53 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, História Cabeluda ¦ Gustavo Gaiofato, Nando Moura, Talk Flow, luideverso, —.
- **Prova:** bruta 4 pró / 5 anti → relida 3/4 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 3/3. 1 mensagens eram citação e 4 eram negação.
- **O que a conta escreveu:**
  - “extorsão, se ele não tinha nada a esconder? Pq o Renan mentiu sobre esse cara até hoje? Pq não simplesmente abriu o”
  - “u acredite no cara que é candidato e já tá provado que mentiu pra mim, se nem você é capaz de explicar isso? Eu já v”
  - “sculpa, o documento completo já tá na internet e já desmentiu ele. Eu ia votar no Renan, mas se tem uma coisa que”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ação do Arthur falando que o Nando Moura é o chefe da "quadrilha" por falar com ex MBLs. Ninguém comprou essa narrati”
  - “nderam por mais de um ano Ben Pontes, The Phalic Man e Curtis Yarvin kkkkkkkkkkkkk Pq diabos colam junto de vermes como Or”
  - “por mais de um ano Ben Pontes, The Phalic Man e Curtis Yarvin kkkkkkkkkkkkk Pq diabos colam junto de vermes como Or”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Gusttavo1967` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 73.0 · `videos_count` declarado 5, **10 vídeos no acervo** (40 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Irmãos Dias Podcast, Nando Moura, Talk Flow, —.
- **Prova:** bruta 0 pró / 7 anti → relida 0/7 → **POSE 0/2** (0/1 distintas) · tema anti 0 · genérico 0/5. 1 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×4.
- **O que a conta escreveu:**
  - “Só faltou ele falar do cara que chamou o mamato de mamato na laive do mamato procesar o nando por cham”
  - “alar do cara que chamou o mamato de mamato na laive do mamato procesar o nando por chamar o mamato de mamato”
  - “amato na laive do mamato procesar o nando por chamar o mamato de mamato”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Só faltou ele falar do cara que chamou o mamato de mamato na laive do mamato procesar o nando por chamar o mamat”
  - “aive do mamato procesar o nando por chamar o mamato de mamato”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@OliverStudartStudart` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 2, **9 vídeos no acervo** (19 mensagens, +6 só no cadastro).
- **Canais onde aparece:** História Cabeluda ¦ Gustavo Gaiofato, Irmãos Dias Podcast, Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O Nando Moura foi oÚNICO que não se vendeu, exatamente porisso a ESCÓRIA o detesta e faz de tudo pra o desmor”
  - “O bigodim alemão quendo começou seus discursos, era completamente irrelevante. ESTE TERRÍVEL MAU, TEM QUE SE”
  - “Super xandão, ouvir um vídeo seríssimo desse e dar risadinhas de deboche, pqp! DENOTA APENAS teu ínfimo QI.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ikolaic` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 81.0 · `videos_count` declarado 4, **9 vídeos no acervo** (29 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, Talk Flow, —.
- **Prova:** bruta 1 pró / 6 anti → relida 1/5 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 1/2. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “O dossie sobre o nando moura: "ele não trabalha sozinho". A vai”
  - “petry, ele diz pra esquecer o universo e imaginar uma padaria para ele sair como certo dali”
  - “​ @viniciusavila4044 melhor votar em supremacistas autoritarios né”
- **O que foi descontado (era citação/negação, não adesão):**
  - “a parecerem "piedosas" mesmo não passando de parasitas supremacistas.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@edilaniobarbosa3488` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 2, **9 vídeos no acervo** (10 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, Meteoro Brasil, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Põe ridículo nisso!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@micaelmello8886` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 64.0 · `videos_count` declarado 4, **9 vídeos no acervo** (14 mensagens, +3 só no cadastro).
- **Canais onde aparece:** ALTOS CORTÊS, Arthur Petry, Talk Flow, Tamir Felipe, —.
- **Prova:** bruta 2 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Errata: dossiê contra a Glenda”
  - “Errata: dossiê contra a Glenda”
  - “o de fora, tira a política, tira o mérito… imagina uma padaria.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “A intenção principal deles não era desmoralizar a Espectro, mas sim associar o Nando a ela”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Costapersonal` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 6, **9 vídeos no acervo** (13 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bots do mbl`×1.
- **O que a conta escreveu:**
  - “Os bots do MBL no podcast: "Aqui o Vini não pode apagar os comentário”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@hevertonaraujo3939` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 5, **9 vídeos no acervo** (17 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, Talk Flow, —.
- **Prova:** bruta 2 pró / 3 anti → relida 2/2 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 2/1. 1 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Cumeram o mamato 😢😢😢”
- **O que foi descontado (era citação/negação, não adesão):**
  - “m pra negar as coisas. "Ah mas não tem prova cabal que Emanuel é ThePhallicMan", Cara o próprio Renan divulgava o The”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@VictorSnake718` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 5, **9 vídeos no acervo** (26 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, História Cabeluda ¦ Gustavo Gaiofato, Nando Moura, luideverso, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Renan ta soltando ate o estado do Emanuel. Kkk canabrava logo ta dando com a lingua com os dente”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@bimgandaia9529` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 95.0 · `videos_count` declarado 2, **8 vídeos no acervo** (16 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Cortes do Flow [OFICIAL], História Cabeluda ¦ Gustavo Gaiofato, Irmãos Dias Podcast, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @rafanunes2310 sim Curtis Yarvin esse é o nazi que nando tava abraçado né num evento do”
  - “​ @rafanunes2310 sim Curtis Yarvin esse é o nazi que nando tava abraçado né num evento do”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lucasdev18` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 67.0 · `videos_count` declarado 1, **8 vídeos no acervo** (24 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Cortes do Flow [OFICIAL], Podcast 3 irmãos, luideverso, —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/3 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “amar cara nazista pro congresso deles, aquele bosta do curtis yarvin”
  - “ra nazista pro congresso deles, aquele bosta do curtis yarvin”
  - “lguem obrigou vocês a se unirem com o homem falico e o curtis Yarvin? Se você não quer ser chamado de nazista, não copie e”
- **O que foi descontado (era citação/negação, não adesão):**
  - “criar um partido nazista no Brasil pra ser chamado de eugenista?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@danilocavalcanti3564` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 77.0 · `videos_count` declarado 2, **8 vídeos no acervo** (21 mensagens, +4 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ma ai a bosta de resposta que queriam sobre o bosta do Emanuel, que comeu seu anel. Agr acho que perceberam o suspens”
  - “Tem que desmentir né cara? N é pq e um CPF que tem q sair impune”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@andreluizx` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 4, **8 vídeos no acervo** (11 mensagens, +5 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 4 pró / 1 anti → relida 3/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/1. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Desespero batendo no bafo hahahah será que vai cagar numa cela?”
  - “Já viram aquele filme? A colheita do mal e Formação de quadrilha? Aqui o Vini não consegue apagar certo? NM servo do s”
  - “O NM será indiciado por formação de quadrilha hahahah”
- **O que foi descontado (era citação/negação, não adesão):**
  - “A colheita se chama : Formação de quadrilha! Hahah Aqui o Vini não consegue apagar certo? NM serv”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lukas-s4v6t` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 2, **8 vídeos no acervo** (17 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Arthur Petry, NORMOSE, ZEZO - O Anti-Herói, —.
- **Prova:** bruta 2 pró / 2 anti → relida 2/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 2/0. 1 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “m candidato, engraçado é que se fosse do PT ou do PL o Mamato estaria fazendo live mostrando o quanto eles são extre”
- **O que foi descontado (era citação/negação, não adesão):**
  - “essoa. Já os fãs tentam usar desculpas estúpidas como "Yarvin é judeu, logo não é extremista" ou seja, ignoram toda”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@SouOUsuário39` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 65.0 · `videos_count` declarado 1, **8 vídeos no acervo** (29 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Arthur Petry, CHIEF ™️, Cortes do Flow [OFICIAL], Sobreviva ao Brasil, ZEZO - O Anti-Herói, —.
- **Prova:** bruta 3 pró / 2 anti → relida 3/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 3/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ksl O modus operante agora é dizer que o Nando tem uma Quadrilha e financia tudo nos bastidores, realmente uma parte de”
  - “ó assim vc vira cúmplice, se fosse de outro modo seria ridículo, qualquer pessoa ao seu redor, amigo e etc pode virar”
  - “a de errado tendeu? Algo completamente oposto ao que o Partido Missão fez em todo 2025, e eles fizeram ainda pior, por isso”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@brunocruzesilva731` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 75.0 · `videos_count` declarado 1, **8 vídeos no acervo** (19 mensagens, +5 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Irmãos Dias Podcast, Nando Moura, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vamos questionar tudo menos o mbl”
  - “Era isso ? Francamente vocês se mostram patéticos a cada dia que passa 😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@dantredogborsa7048` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 67.0 · `videos_count` declarado 2, **8 vídeos no acervo** (11 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, croezinha, —.
- **Prova:** bruta 3 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Passar pano pra Glenda depois do vídeo de ontem é meio tenso hein”
  - “O cara confia na glenda 😂”
  - “IRA-s3c isso tbm já foi explicado 500x. O mbl recebeu dossiês sobre a identidade dos perfis q estavam falando da Mi”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Não foi o mbl ou o advogado afirmando isso, foi um dos dossiês anexados e entregues para a POLÍCIA fazer uma INVESTI”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@angelicasilva8475` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 72.0 · `videos_count` declarado 5, **8 vídeos no acervo** (17 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Legião das Ideias, Lives do Francisco, New York Treta, Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “oura gosta de atacar todo mundo, atacou mais o MBL por birra, por ser contrariado.”
  - “condenar! ainda por não ter feito nada de mais. Mas a Glenda já não dá pra dizer o mesmo.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@FabianoMS-f6r` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 59.0 · `videos_count` declarado 2, **8 vídeos no acervo** (11 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, CHIEF ™️, Talk Flow, luideverso, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Preço do pão da padaria subiu 2% e passou Renan Santos nas pesquisas.”
  - “​ @Guilherme_Rodriguez Ele tava do lado do Curtis Yarvin que defende coisa pior e tu ainda pergunta oq ele quer”
  - “​ @Guilherme_Rodriguez Ele tava do lado do Curtis Yarvin que defende coisa pior e tu ainda pergunta oq ele quer”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@fa.de.crystal.beastx` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 83.0 · `videos_count` declarado 6, **8 vídeos no acervo** (12 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, luideverso, —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/4 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/4. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Ataquem o mensageiro. Ignorem a mensagem. Quem é o Emanuel Talles ?”
  - “EMANUEL TELLES”
  - “EMANUEL TELLES”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jpbrilhante5373` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 72.0 · `videos_count` declarado 5, **8 vídeos no acervo** (14 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, NORMOSE, Rods - Nexo Algum, —.
- **Prova:** bruta 2 pró / 1 anti → relida 2/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “O Mamato (sujeitinho asqueroso e ensaboado), já estava quase ra”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@pettersondiniz6734` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 68.0 · `videos_count` declarado 6, **8 vídeos no acervo** (12 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Ação Horizontal, Nando Moura, ZEZO - O Anti-Herói, —.
- **Prova:** bruta 1 pró / 3 anti → relida 1/2 → **POSE 1/0** (1/0 distintas) · tema anti 1 · genérico 0/1. 1 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `tse vai derrubar`×1.
- **O que a conta escreveu:**
  - “Os caras disseram que o TSE vai derrubar os podcasts que o Nando for 😂😂😂 E tem gente que ainda”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Nando: "Quem é Emanuel? Quem é o the phalic man?" Felina: "Que vergonha, ele”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@teslaéum.charlatão` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 8, **8 vídeos no acervo** (13 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @Bruno-v5g-j6z me parece ridículo ficar atrás de polêmica, seja relevante por outro moti”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@frajol444` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 5, **8 vídeos no acervo** (18 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, História Cabeluda ¦ Gustavo Gaiofato, Meteoro Brasil, Podcast 3 irmãos, luideverso, —.
- **Prova:** bruta 3 pró / 1 anti → relida 3/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “ensavel que o mamae fala que o leo errou. nessa hora o mamato se assusta e muda a conversa pra ir a reboque do grand”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Williamctb2` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 5, **8 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “vcs não! Inadmissível toda essa esquiva do Arthur, do Mamato, do Renan.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@deivysonneves1` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 62.0 · `videos_count` declarado 2, **7 vídeos no acervo** (18 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, História Cabeluda ¦ Gustavo Gaiofato, Talk Flow, croezinha, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “The Phallic Man, defende isso?”
  - “The Phallic Man, defende isso?”
  - “OLITICO POLITICO SIM!! Ain gado do Nando! Esse merda é um cpf qualquer 😂😂😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@brianflausinos` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 3, **7 vídeos no acervo** (9 mensagens, +3 só no cadastro).
- **Canais onde aparece:** New York Treta, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “@rogerioalvesdasilva7465 queimou nada, o que o Danilo falou é a maior verdade, ninguém que existe na rua conh”
  - “Ninguem acha isso, a briga do Renan é pra fzr o maior número de votos e deputados possíveis, só 1ue se ele fal”
  - “@luizvarella3563 tem que ser muito besta pra acreditar nesse tipo de ataque, que já é feito pela esquerda tem”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ara se acha muito importante mas nn conseguiu eleger o mamato golpista quando apoiou.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@geraldo209` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 58.0 · `videos_count` declarado 3, **7 vídeos no acervo** (18 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Lotado de felinas nos comentarios pra defender mamato e gnomo!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@murillophillipe4223` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 2, **7 vídeos no acervo** (23 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 7 anti → relida 0/6 → **POSE 0/0** (0/0 distintas) · tema anti 6 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “e com metade dos seus membros negros e pardos, mas são supremacistas 😂😂😂😂. Tá bom viu 👍🏻”
  - “sigaonegro, o Paulo Cruz, a Nicolly e o Ben Mendes são supremacistas 😂😂😂😂😂. Será que o senhor Nando Moura pode me explicar”
  - “egeram o deputado negro mais votado de São Paulo e são supremacistas kkkkkkkkkkkkkk”
- **O que foi descontado (era citação/negação, não adesão):**
  - “o Guto, a Quécia, o Paulo Cruz, o Jota e a Nikolly são supremacistas kkkkkkkkkkkk. Para acreditar nesse verme tem que ser”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Alucard-Barcadi` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 58.0 · `videos_count` declarado 3, **7 vídeos no acervo** (58 mensagens, +3 só no cadastro).
- **Canais onde aparece:** História Cabeluda ¦ Gustavo Gaiofato, Legião das Ideias, NORMOSE, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “yx na verdade o MBL tá muito mudado depois que virou a partido missão”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MadJackkk` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 4, **7 vídeos no acervo** (18 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Legião das Ideias, Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 1 pró / 2 anti → relida 1/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ganizada de comentarios pra defende-los, completamente patético.”
  - “nentes. Esses fatos ligando o MBL a ideias eugenistas, supremacistas e autoritárias, dão margens pra traçar paralelos sim.”
  - “os são pertinentes. Esses fatos ligando o MBL a ideias eugenistas, supremacistas e autoritárias, dão margens pra traçar”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@marcaopenas7329` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 72.0 · `videos_count` declarado 2, **7 vídeos no acervo** (48 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Ação Horizontal, Talk Flow, ZEZO - O Anti-Herói, —.
- **Prova:** bruta 2 pró / 3 anti → relida 1/3 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/3. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Glenda nao adiquiriu o pack de maluca aos 30 kkkkkk os 20s de”
  - “a e pergunta pro seu candidato margem de erro quem é o emanuel.”
  - “A associaçao do MBL com figuras fascistas, n4zistas e extremistas no geral é explícita e públic”
- **O que foi descontado (era citação/negação, não adesão):**
  - “E quanto a acusaçao de quadrilha, discordo profundamente, ja que o nando apenas torna m”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ricardopereira8917` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 54.0 · `videos_count` declarado 6, **7 vídeos no acervo** (7 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “mentou lá nos comentários, e eu perguntei a ele quem é Emanuel. Ele simplesmente foi lá e apagou o próprio comentário”
- **O que foi descontado (era citação/negação, não adesão):**
  - “"Tira o Curtis Yarvin, tira o ThePhallicMan e imagina uma padaria." — Gnomo”
  - “"Tira o Curtis Yarvin, tira o ThePhallicMan e imagina uma padaria." — Gnomo”
  - “ra o Curtis Yarvin, tira o ThePhallicMan e imagina uma padaria." — Gnomo de Kiev”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GabrielSantos-rg5rl` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 4, **7 vídeos no acervo** (16 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Edson Castro [Oficial], Nando Moura, Talk Flow, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @victorgalleto3771 foi do vamos questionar tudo pro vamos questionar quase tudo”
  - “​ @victorgalleto3771 foi do vamos questionar tudo pro vamos questionar quase tudo”
  - “@vnhitman -mas gente, e essa parte aí do nazismo, do phallic man e tal -imagina a gente como uma padaria”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@strongf5` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 72.0 · `videos_count` declarado 2, **7 vídeos no acervo** (28 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, Talk Flow, luideverso, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “é mano, que infantilidade negar isso......chega a ser ridículo a situação que vocês se colocam, eles fizeram o infern”
  - “@Adrian-wg8iy da Glenda ?...Tú conhece mulher, mano ?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@sr_pantoja` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 2, **7 vídeos no acervo** (19 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 2 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 1 eram negação.
- **POSEs usadas pela conta:** `bots do mbl`×1.
- **O que a conta escreveu:**
  - “desses caras! Acusam dele de usar bot na live, mas os bots do MBL que estavam spamando mensagem indiana para o YouTube d”
- **O que foi descontado (era citação/negação, não adesão):**
  - “simplesmente Curtis Yavin para o absoluto PESADELO do patetico do Nando Moura"”
  - “gr3ssive_.0verload Eles vão apoiar. Porque é que nem a espectro disse, eles sabem que são isso, então não tem como ati”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@nathancarneiro6895` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto” · IMC 100.0 · `videos_count` declarado 5, **7 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Ação Horizontal, Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/1** (0/1 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “CUMERU, CUMERU O MAMATO”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Matheuzi_n` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 3, **7 vídeos no acervo** (11 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O sestaro levantou questionamentos tão ignorantes, e quando não tinha argumentos "há mas acredito que ele vai”
  - “Infelizmente, depois dos áudios vazados dela, ela perdeu toda credibilidade, não dá pra levar essa mulher a sé”
  - “​ @assisjunior2976 Sinceramente não cheguei a ouvir todos, mas o pouco oq eu fiquei sabendo, é que na há just”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ionesouza2215` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 71.0 · `videos_count` declarado 3, **7 vídeos no acervo** (9 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “s cara fez uma live pra flopar um professor de música. Patético. 70✅”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Cipher12345` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 67.0 · `videos_count` declarado 4, **7 vídeos no acervo** (34 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Fechar a padaria”
  - “izer que NM contra o MBL ele está certo! Influenciador um CPF e etc, certo ele está! E está usando seu canal pra dar”
- **O que foi descontado (era citação/negação, não adesão):**
  - “e! Uma briga de discussões! Sem agressão, apesar que o mamato golpista estava meio a fim de agredir”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@2ΕΖ` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 56.0 · `videos_count` declarado 6, **7 vídeos no acervo** (23 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ios na live no flow tá lotado de bot felino kkkkkkkk é patético”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@militvmseparatistpavlistarvm` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 71.0 · `videos_count` declarado 3, **7 vídeos no acervo** (14 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Ação Horizontal, Flow Podcast, Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “2:50:50 o Curti Yarvin e o Phallic Man elogiado o MBLixo é igual a Chiquinha defendendo o Seu”
  - “2:50:50 o Curti Yarvin e o Phallic Man elogiado o MBLixo é igual a Chiquinha”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@TheGios100` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 64.0 · `videos_count` declarado 4, **7 vídeos no acervo** (16 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Edson Castro [Oficial], Metrópoles, Nando Moura, Sobreviva ao Brasil, croezinha, —.
- **Prova:** bruta 3 pró / 1 anti → relida 3/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 3/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “s (pesadas tá?) do Nando Moura, o MBL prefere atacar a Glenda que só tava no periodo fértil. Mais uma vez mostrando”
  - “ter criminalizado ao nazismo" e que recebeu o neo-nazi Curtis Yarvin para palestrar pro próprio partido... Ah não mano, se”
  - “minalizado ao nazismo" e que recebeu o neo-nazi Curtis Yarvin para palestrar pro próprio partido... Ah não mano, se”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@xrismoura` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 55.0 · `videos_count` declarado 5, **7 vídeos no acervo** (14 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Ação Horizontal, Flow Podcast, Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “o 5) o Kim votou para aumentar o álcool, e o movimento mentiu sobre isso 6) o Arthur defendeu tortura televisionada”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@LucasSoares-mh2nz` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 67.0 · `videos_count` declarado 4, **7 vídeos no acervo** (13 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, História Cabeluda ¦ Gustavo Gaiofato, Irmãos Dias Podcast, Meteoro Brasil, Talk Flow, —.
- **Prova:** bruta 1 pró / 2 anti → relida 1/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “VAMOS QUESTIONAR A PADARIA”
  - “VAMOS QUESTIONAR A PADARIA”
  - “​ @gustavosantiago1543 Imagina uma padaria”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@andersonneo9749` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 4, **7 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, Irmãos Dias Podcast, Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “caraca essa ilustração do Arthur do Petri atacando uma padaria extremamente semelhante ao Mbl atacando uma mulher que”
  - “mesmo tempo iria ilustrar como se o Petry atacasse uma padaria. 😂😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@pedrocomcafe` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 4, **7 vídeos no acervo** (14 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Edson Castro [Oficial], Flow Podcast, Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “CUMERO O MAMATO”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@RodrigoOliveira-r2q` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 65.0 · `videos_count` declarado 4, **6 vídeos no acervo** (10 mensagens, +4 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 2/0** (1/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Nando Moura se provou se um ser deprimente patético e ridículo totalmente doido insano espero que”
  - “Nando Moura se provou se um ser deprimente patético e ridículo totalmente doido insano espero que ele sua”
  - “Nando Moura se provou se um ser deprimente patético e ridículo totalmente doido insano espero que ele sua turma vai p”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Vandkdksjsj` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 68.0 · `videos_count` declarado 1, **6 vídeos no acervo** (36 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Irmãos Dias Podcast, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/4 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/4. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Quem é Emanuel?”
  - “Quem é o emanuel?”
  - “Quem é Emanuel ?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@anap-oli-s` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 70.0 · `videos_count` declarado 2, **6 vídeos no acervo** (45 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/4 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/3. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bots do mbl`×1.
- **O que a conta escreveu:**
  - “AGRADEÇO AOS BOTS DO MBL, APRENDI HINDU HOJE GRAÇAS A VOCÊS! 🤣🤣🤣🤣🤣”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@atv_mmm` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 70.0 · `videos_count` declarado 1, **6 vídeos no acervo** (26 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 3 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “lesmente por ego e motivação pessoal dele. Esse cara é patético e infantil”
  - “Bafo Moura é patético, velho caducou cada vez mais com o tempo”
  - “​ @DaniloFontes-t8f Nando é patético”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Dr.IanMalcolm-c8p` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 2, **6 vídeos no acervo** (13 mensagens, +5 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Eu avisei desde o início do problema dos dois, espectro cinza e Nando Moura. Não queriam ouvir.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@danieldan2319` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 70.0 · `videos_count` declarado 2, **6 vídeos no acervo** (23 mensagens, +4 só no cadastro).
- **Canais onde aparece:** NORMOSE, Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O dia que o Jones escrever um livro de 500 páginas sobre um plano de governo nacional a gente começa a conside”
  - “Engraçado que esse sabichão demorou colocar o próprio canal do YouTube no site do TSE e só fez dias depois que”
  - “😂😂 Jones passou mal com o Kim.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “e vai ter que pagar 😂, coisa que ele chamou o Renan de fascista nesse vídeo fazendo uma força com medo de levar mais o”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@immany5562` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **6 vídeos no acervo** (11 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, ZEZO - O Anti-Herói, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “io ver brasileiros simpatizando com o nazismo. Para os supremacistas brancos americanos e europeus, a população brasileira”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@edgehc3193` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 81.0 · `videos_count` declarado 2, **6 vídeos no acervo** (22 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Podcast 3 irmãos, —.
- **Prova:** bruta 2 pró / 1 anti → relida 2/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “PT,bolsonarismo e MBL sao uma quadrilha”
  - “Primeiramente,Pensa em uma PADARIA”
  - “ucinação que um militante político chega é assustador, patético no mínimo.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Peter65000-t` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto” · IMC 98.0 · `videos_count` declarado 2, **6 vídeos no acervo** (8 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Ação Horizontal, Nando Moura, Talk Flow, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “quem é o Emanuel? Só eu q to por fora?”
  - “​ @umnome9397 isso tudo eu já sabia, e sim, esse Emanuel é o Phalic Man, eu queria saber se as pessoas sabem o”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ravi6759` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 2, **6 vídeos no acervo** (8 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/4 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/3. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Mamãe Mamei e Mamato! Que dupla de picaretas!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Pensador1995` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 2, **6 vídeos no acervo** (13 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Sobreviva ao Brasil, ZEZO - O Anti-Herói, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 2/0** (1/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Partido Mijão e os 3% O Futuro é Glorioso 😂😂”
  - “Colheita do partido Mijão”
  - “E isso anula o que o MBL está defendendo ?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@IllustriousUnknown416` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 78.0 · `videos_count` declarado 3, **6 vídeos no acervo** (40 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 2 pró / 5 anti → relida 2/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 2/1. 3 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “l: "apenas um músico" "um cidadão comum" 🤣 que bagulho patético”
  - “abilidades, Homem Aranha 1, é básico... Acusou? prove. Mentiu e imputou crime? Sustente a marra e responda na justiç”
  - “ente) acesso aos áudios e vídeos vazados do celular da Glenda Espectro Cinza era o elo que faltava para provar que o”
- **O que foi descontado (era citação/negação, não adesão):**
  - “hões)? Quando o rojão aperta vcs metem a cartada o "só um CPF", "só um cidadão", "apenas um professor de de música"?”
  - “o deve se defender de acusações de naz1sm0 oriundas de um CPF? Vai pedir arrego?”
  - “o deve se defender de acusações de naz1sm0 oriundas de um CPF?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@karambadodox` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 68.0 · `videos_count` declarado 3, **6 vídeos no acervo** (14 mensagens, +4 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Músico milionário, parente de políticos e formador de quadrilha. Mas ao menos ele tem um gado fiel não é?”
  - “Um milionário que montou quadrilha, tá comprovado que espalhavam fake news, e planejavam”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@AkaliDLC` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 70.0 · `videos_count` declarado 3, **6 vídeos no acervo** (16 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 3 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “essa atenção toda principalmente agora, nesse momento. Ridículo o posicionamento do MBL/Missão. Uma coisa é você bat”
  - “o Nando, outra é fazer essa caça as bruxas e esse show ridículo por conta de um assunto que na minha opinião, merecia”
  - “r um maluco despirocado. Inclusive, isso é o que até a Glenda falou do Nando, que ele sempre tem uma "bomba" e por e”
- **O que foi descontado (era citação/negação, não adesão):**
  - “e queimou feio quando se envolveu com gente do tipo da Glenda. Se você já tem provas, já tem processo correndo na j”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ailtonhilario6529` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 88.0 · `videos_count` declarado 2, **6 vídeos no acervo** (32 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Talk Flow, —.
- **Prova:** bruta 0 pró / 7 anti → relida 0/6 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/6. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Pergunta pro MBL quem é o Emanuel”
  - “illwender7323 vou contar, segundo o advogado do MBL o Emanuel é o dono do perfil the Fallic man, esse perfil fazia p”
  - “adorando o bigodinho, segundo o advogado do MBL hoje o Emanuel faz parte do partido, ou seja, segundo o advogado do M”
- **O que foi descontado (era citação/negação, não adesão):**
  - “não sabia das postagens feitas pelo perfil adorando o bigodinho?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@SendoContraoAlgoritmo` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 86.0 · `videos_count` declarado 2, **6 vídeos no acervo** (14 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Arthur Petry, CHIEF ™️, Irmãos Dias Podcast, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “stenaro, Pavanato, Ben Pontes, Nando Moura, o Renan, a Espectro, a quadrilha, o Ph4lic M4n, Curt1s Yarvin, MBL, o Arth”
  - “anato, Ben Pontes, Nando Moura, o Renan, a Espectro, a quadrilha, o Ph4lic M4n, Curt1s Yarvin, MBL, o Arthur do Pau, ag”
  - “o Renan, a Espectro, a quadrilha, o Ph4lic M4n, Curt1s Yarvin, MBL, o Arthur do Pau, agora: IMAGINE UMA PADARIA”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@bntrezecodm` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 2, **6 vídeos no acervo** (8 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O que eles dois mostraram foi o quanto tem medo do que o Nando Moura fala pelo tanto de audiência que ele tem.”
  - “Nando Moura é político foi foda KKKKKKKKKK”
  - “Pega seu lanche que eu pego meu lanche cussao”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@nick_9909` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 70.0 · `videos_count` declarado 5, **6 vídeos no acervo** (30 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, luideverso, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @mateusborges1343 a origem do meu ódio vem de um bigodinho alemão e não das vítimas dele”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Vanisssm` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 5, **6 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Petry, reage a matéria do Metrópoles sobre a Espectro Cinza… Estão dizendo que vem mais bomba 😬”
  - “Gostava da Glenda, ela sempre disse tanto sobre honestidade intelectual…”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@juan9090yo` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 74.0 · `videos_count` declarado 3, **6 vídeos no acervo** (22 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @taspannn a glenda, e o Nando? Onde entra nisso?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@inceptionize1` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 72.0 · `videos_count` declarado 4, **6 vídeos no acervo** (11 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, CHIEF ™️, Flow Podcast, Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 1 pró / 4 anti → relida 1/4 → **POSE 0/4** (0/1 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×4.
- **O que a conta escreveu:**
  - “Sim, afinal cumêro o Mamato 😢”
  - “​ @vnhitman cumêro o Mamato 😢”
  - “Cumêro o Mamato 😢”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@phillipimurta6392` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto” · IMC 95.0 · `videos_count` declarado 3, **6 vídeos no acervo** (13 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 3 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “decidir, se o MBL é neonazista, ou se o Nando SA é uma quadrilha q quer ver um desafeto político ser morto por um maluc”
  - “r, se um grupo é neonazista, ou se o outro grupo é uma quadrilha q quer ver um desafeto político ser morto por um louco”
  - “Quem é Espectro Cinza pra querer roubar o cônjuge do Mamãe Falei”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@maxhotta` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 64.0 · `videos_count` declarado 3, **6 vídeos no acervo** (11 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “jeto, quando faz um vídeo expondo crimes somente de um espectro, esquecendo seu rabo preso.”
  - “Sempre com explicações ,mas sem provas alguma. São uns mamadores, hipócritas e não conseguem”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@thomasccpr` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 47.0 · `videos_count` declarado 5, **6 vídeos no acervo** (9 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “que essas ideias circulem livremente. Eu espero que o dossiê do Nando Moura saia do campo de "treta de internet" e”
  - “ossa classe dominante da mídia, em última instância, é fascista tbm. Globo apoiou a Ditadura Empresarial Militar de 64”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jivo9899` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 60.0 · `videos_count` declarado 3, **6 vídeos no acervo** (9 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Cortes do Flow [OFICIAL], Nando Moura, Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bots do mbl`×1.
- **O que a conta escreveu:**
  - “Os bots do mbl ja estao aqui de novo”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@caiohenriquesp` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 46.0 · `videos_count` declarado 4, **6 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 1 pró / 3 anti → relida 1/3 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 1/2. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bots do mbl`×1.
- **O que a conta escreveu:**
  - “Os comentários no flow lotado de bots do MBL kkkkk. E eles acusam que você que está com bot kkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Felipekimst` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 75.0 · `videos_count` declarado 2, **6 vídeos no acervo** (48 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Podcast 3 irmãos, —.
- **Prova:** bruta 2 pró / 7 anti → relida 2/5 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 2/3. 1 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “r utilizado contra eles. Então, o Nando se aliar com a espectro automaticamente todo o ônus dela deve ser compartilhad”
  - “omo que eles estão no mesmo grupo e o Ben confessa que mentiu sobre o brigadeiro trair a esposa (fato que nem tem re”
  - “e, chegaram diversas denúncias uma delas dizendo que o the phallic man é o Emanuel (pessoa que estava com o Renan nos EUA e a”
- **O que foi descontado (era citação/negação, não adesão):**
  - “você consegue ratificar que o texto "@ThePhallicMan é Emanuel, Que hj está junto com o MBL" foi escrito pelo advogad”
  - “amigo tecnicamente ele não é naz mas tecnocrata e meio eugenista Mas e se eu achar que ele não devia ter feito isso m”
  - “meiraeaultima O Advogado do MBL não confessou que o the phallic man era do MBL O que aconteceu foi que, chegaram diversas”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@marceloguerrastib` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **6 vídeos no acervo** (12 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Flow Podcast, NORMOSE, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ação sempre buscou ouvir pensadores de todos os tipos, curtis yarvin é apenas mais um que participou de um congresso porque”
  - “mpre buscou ouvir pensadores de todos os tipos, curtis yarvin é apenas mais um que participou de um congresso porque”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@erickfreitas4044` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 3, **6 vídeos no acervo** (9 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “para mudar isso renan santos 14”
  - “UP”
  - “Renan Santos 14”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@valdipghistórias` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 80.0 · `videos_count` declarado 5, **6 vídeos no acervo** (9 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O bucholine disse que o Nando está mexendo com a família dele, com sobrinha dele sei lá, fazendo a irmã dele p”
  - “​@Veronica.Oliveiracoisa coisa que o MBL sempre fez quando recebem críticas, mandam até caçar sapo 🐸😂”
  - “Ontem eu vi inteiro o podcast”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@carolinecaldeira6318` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 68.0 · `videos_count` declarado 4, **6 vídeos no acervo** (33 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/1** (0/1 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “O mamato deve ficar puto de raiva toda hora que o Nando toca ne”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gilvandomeireles4454` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 68.0 · `videos_count` declarado 2, **6 vídeos no acervo** (19 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Irmãos Dias Podcast, Talk Flow, —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 2 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “​ @lilkayne8609 tem que ver com as padarias lá.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “que ele falou", " isso já foi amplamente respondido", "gutinho seja um bom pai" - membros do MBL.”
  - “"Não sei quem é curtis yarvin" - membros do MBL”
  - “"Não sei quem é curtis yarvin" - membros do MBL”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@deadpoetzofficial5218` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 5, **6 vídeos no acervo** (9 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Esfolaram o mamato 😢”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@diegowenceslau4763` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 6, **6 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Nossa, chega ser ridículo esse pessoal do MBL. São imaturos demais. Ganhou um in”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielaalves5746` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 82.0 · `videos_count` declarado 4, **6 vídeos no acervo** (24 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, New York Treta, Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 5 anti → relida 0/5 → **POSE 0/0** (0/0 distintas) · tema anti 4 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ninguém poder ler as opinioes REAIS sobre o mbl.. que desespero em, mas eu entendo, o Nando humilhou demais mesmo...”
  - “PCS do mbl estão falando que eles mesmos denunciaram o Phallic Man ? tem que ser muito idiota para acreditar nesses caras”
  - “Curtis Yarvin, Teorias raciais, pesquisa no google, e para dmamar pa”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@caiocardoso8490` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 56.0 · `videos_count` declarado 4, **6 vídeos no acervo** (14 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “o flodada q os militantes deram aqui, po extremamente ridículo, se n incomodasse msm nem estavam aqui”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Leandro97Silva28` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 67.0 · `videos_count` declarado 5, **6 vídeos no acervo** (9 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Renan Santos aplaudiu curtis yarvin, não tem como defender, ele sabe o que esse sujeito de”
  - “Renan Santos aplaudiu curtis yarvin, não tem como defender, ele sabe o que esse sujeito de”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@vsenafx` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 4, **6 vídeos no acervo** (14 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “sim, parecem um bando de adolescentes e conta fake... e convenhamos, muito fácil aplicar bot pra live e depois”
  - “não faz sentido, então pq assiste? é um fã enrustido?”
  - “@LukeMustDie falou tudo!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@hsuuyema6932` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 64.0 · `videos_count` declarado 3, **6 vídeos no acervo** (14 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, História Cabeluda ¦ Gustavo Gaiofato, Nando Moura, Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Tem vários vídeos do Mamato falando q se ele fosse em podcast eles iam atrás pra d”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@PRTGRA-hm5dd` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 72.0 · `videos_count` declarado 4, **6 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** História Cabeluda ¦ Gustavo Gaiofato, Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@gabrielzanoni3474 Herdeiro do grupo Telles”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@cirynalata3612` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 85.0 · `videos_count` declarado 4, **6 vídeos no acervo** (54 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Cortes do Flow [OFICIAL], Nando Moura, Podcast 3 irmãos, Talk Flow.
- **Prova:** bruta 2 pró / 7 anti → relida 1/7 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/6. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “foi por isso que acabou. O MBL é apito de cachorro pra fascista e nazista SIM, eu vi isso de perto.”
  - “E a padaria? Já imaginou?”
  - “provou contra o MBL. Chora mais enquanto imagina uma padaria.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “"Não vamos questionar nada" Arthur Duval”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@WdGDark` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 81.0 · `videos_count` declarado 5, **6 vídeos no acervo** (37 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Cortes do Flow [OFICIAL], Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 5 pró / 4 anti → relida 3/3 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 3/2. 1 mensagens eram citação e 5 eram negação.
- **O que a conta escreveu:**
  - “enúncias da galera q assiste o Nando pq eram denúncias sem provas. Então desde que n seja provado, é mentira. É diferent”
  - “ra o Renan Ativistas protocolaram uma representação no Ministério Público pedindo que esse apoiador chamado Emanuel seja investi”
  - “o Paulo*. Nesse inquérito, a defesa do Renan juntou um dossiê identificando o perfil "The Phallic Man" como um membr”
- **O que foi descontado (era citação/negação, não adesão):**
  - “fesa do Renan juntou um dossiê identificando o perfil "The Phallic Man" como um membro/voluntário do MBL chamado "Emanuel". 5”
  - “do Renan juntou um dossiê identificando o perfil "The Phallic Man" como um membro/voluntário do MBL chamado "Emanuel". 5”
  - “Phallic Man" como um membro/voluntário do MBL chamado "Emanuel". 53a4 A investigação apura se o Renan foi vítima de”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@mateussouzamt6888` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 69.0 · `videos_count` declarado 4, **6 vídeos no acervo** (12 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, Talk Flow, —.
- **Prova:** bruta 2 pró / 4 anti → relida 2/3 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/3. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “cência ou canalhice sua? Pelo amor de Deus MBL partido patético eles mesmos se entregam nao basta pra você todas as me”
  - “ário você deve ser desses que acreditam na história da padaria!”
  - “Mais é uma padaria! Porque você desconfia de algo?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “vocês não deveriam saber, agora que sabem “imagine uma padaria”😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@hunterzerox9900` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 67.0 · `videos_count` declarado 5, **6 vídeos no acervo** (11 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Nando Moura, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vamos censurar tudo”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@DanielDuarte-m4n` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 64.0 · `videos_count` declarado 4, **6 vídeos no acervo** (14 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vamos questionar tudo MENOS NÓS ...😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@artursouzika` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 63.0 · `videos_count` declarado 5, **6 vídeos no acervo** (18 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Chora oncinha da padaria”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@fabioibafabio` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 59.0 · `videos_count` declarado 4, **6 vídeos no acervo** (23 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Nando Moura, Talk Flow, —.
- **Prova:** bruta 5 pró / 1 anti → relida 4/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 4/1. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “nda o Nando Moura pegar essas "provas" e apresentar ao Ministério Público. Pq até agora não apresentou tais provas? Mas sua cap”
  - “deficiente auditivo. Vou transcrever um dos audios da Glenda ao professor de inglês. "Eu tenho coragem de matar o”
  - “rave. Nando Moura precisa urgentemente levar todo esse dossiê para as autoridades, como a PF e o MP. Até o próprio A”
- **O que foi descontado (era citação/negação, não adesão):**
  - “do Moura só não imaginava que o professor de inglês da Glenda estivesse gravando as coisas que ela falava por mais d”
  - “k Não ouviu as lives, não ouviu as 2 horas de audio da Glenda. Pqp. Você deve ser deficiente auditivo. Vou transcrev”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@guilhermebueno7282` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 3, **6 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, Irmãos Dias Podcast, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×2.
- **O que a conta escreveu:**
  - “Mamato??? MAMATO??? esbugalhado???”
  - “Mamato??? MAMATO??? esbugalhado???”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GabrielCurityba` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 51.0 · `videos_count` declarado 4, **6 vídeos no acervo** (12 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Cortes do Flow [OFICIAL], Nando Moura, —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Que loirinha gata, mas ao mesmo tempo como é chata! Eu naquela reunião colocaria o meu fone com supressor e bo”
  - “@BosiAndreia Naah, antes os caras não metiam louco assim não. Inclusive se você lembrar de anos atrás eles de”
  - “@BosiAndreia Não sei qual seu espectro político e não importa. Fato é que a esquerda inteira não é a mesma co”
- **O que foi descontado (era citação/negação, não adesão):**
  - “@BosiAndreia Não sei qual seu espectro político e não importa. Fato é que a esquerda inteira”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MarioUezu-z8z` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 51.0 · `videos_count` declarado 4, **6 vídeos no acervo** (12 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Meteoro Brasil, NORMOSE, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “sso há mais de 2 anos e até hoje o desconectado mental não provou nada de nada. RENAN SANTOS PRESIDENTE KIM KATAGIRE FEDERAL”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@leandrodeveloper2162` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 4, **6 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], luideverso, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “culpa é do Nando Moura que fica associando os cara ao bigodinho? se lascar esses doidos varridos, esse partido duvidos”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@bedavi88` — 🔵 polo novo (nomeável com esta prova)

- **No cadastro:** polo “Neutro / Misto” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 75.0 · `videos_count` declarado 1, **5 vídeos no acervo** (36 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Irmãos Dias Podcast, —.
- **Prova:** bruta 1 pró / 4 anti → relida 1/4 → **POSE 0/4** (0/2 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bot do mbl`×3, `bots do mbl`×1.
- **O que a conta escreveu:**
  - “OBRIGADA POR AVISAR BOT DO MBL PARA TENTAR DERRUBAR A LIVE!!! 👍🏻👍🏻👍🏻”
  - “​​ @SrPinheiro129 BOTS DO MBL PARA TENTAR DERRUBAR A LIVE!!”
  - “OBRIGADA POR AVISAR BOT DO MBL PARA TENTAR DERRUBAR A LIVE!!👍🏻👍🏻”
- **Proposta:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto”.

### `@MatheusColt1` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 85.0 · `videos_count` declarado 2, **5 vídeos no acervo** (17 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Ele se juntar a Glenda, Costenaro, Bem Pontes e Pavanato! Em um grupo querend”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ismael8386` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 72.0 · `videos_count` declarado 2, **5 vídeos no acervo** (10 mensagens, +5 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 3 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vamos censurar tudo - Arthur do PaL”
  - “ente. o proprio professor de ingles ficou instigando a glenda a "querer matar" o Renan só p ele ter essa informação”
  - “do Nando foi maior do q a de voces. o video é sobre a glenda ou sobre o Nando?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@PAUNOMOLUSCO` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 95.0 · `videos_count` declarado 1, **5 vídeos no acervo** (13 mensagens, +5 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Felinas no cio…”
  - “Felinas andam juntas!”
  - “14 seja 1 que vote de 4.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ninaomaranhao` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 69.0 · `videos_count` declarado 2, **5 vídeos no acervo** (13 mensagens, +4 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Cortes do Flow [OFICIAL], —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/4 → **POSE 0/0** (0/0 distintas) · tema anti 4 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Rapaz, sendo bem sincero, eu li o que ambos Yarvin e o The Phalic Man falaram do Renan e do Missao, e não”
  - “KZN sério, o que é que tem de tao assustador no que o Yarvin ou o artigo da revista sobre o MBL/Missao?”
  - “@JoaoGabriel-rk9fm o Yarvin: -fez um artigo falando da importancia de conquistar”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@amBIULAivabou` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 2, **5 vídeos no acervo** (11 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Tem falas do OL, da bolha do Impera, tem outros ecoando sim, se faça de doido não.”
  - “Vou skippar esse, n aguentei”
  - “​ @nozkivoa7346 imagina como seria isso, né? Tem que ficar olhando o número de inscritos, o tema do youtube, q”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@alemdasconquistas9059` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 2, **5 vídeos no acervo** (6 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/4 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/4. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “E o Emanuel cara de pastel?”
  - “Sabe me dizer se o dono da padaria se chama Emanuel?”
  - “Sabe me dizer se o dono da padaria se chama Emanuel?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@j.gabriel6660` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 62.0 · `videos_count` declarado 2, **5 vídeos no acervo** (5 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “1 cara VS um Partido inteiro O quão patético o MBL é kkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@thibarreto0103` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 2, **5 vídeos no acervo** (6 mensagens, +2 só no cadastro).
- **Canais onde aparece:** NORMOSE, Talk Flow, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Parace estar cavando um mandado de prisão”
  - “Nando Moura tá cavando ser preso”
  - “"a chave que eles operam é o cinismo" acabou de definir a esquerda”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@LUBRAX15W40` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 4, **5 vídeos no acervo** (9 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Legião das Ideias, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@gotardo.1 Ta bom Glenda kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@aranhaplaygames` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 75.0 · `videos_count` declarado 3, **5 vídeos no acervo** (25 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 7 pró / 3 anti → relida 6/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 6/2. 1 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “r seguir por essa lógica então o Nando foi citado pela Glenda assim como vários outros ex MBL, então pela lógica o N”
  - “o pela lógica o Nando e os outros devem responder pela Glenda já que ela citou eles kkkkkk”
  - “da valete postava em suas redes sociais kkkkkk isso é ridículo Mas se for seguir por essa lógica então o Nando foi”
- **O que foi descontado (era citação/negação, não adesão):**
  - “comprove ou afirme que o influenciador conhecido como "The Phallic Man" (ou "The Felic Man") faça parte formalmente dos quadr”
  - “rove ou afirme que o influenciador conhecido como "The Phallic Man" (ou "The Felic Man") faça parte formalmente dos quadr”
  - “Nando também mentiu em relação a não ter contato com a Glenda, a Glenda disse que faria de tudo e mentiria pra preju”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Rafael-sp8mh` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 77.0 · `videos_count` declarado 2, **5 vídeos no acervo** (12 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Legião das Ideias, New York Treta, Sobreviva ao Brasil, —.
- **Prova:** bruta 3 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “gado burro reclamando do vídeo do Arthur ter focado na Glenda, é tão simples de entender que parece só mau-caratismo”
  - “atiçar doido através de mentiras para cometer atentado Glenda = doido .”
  - “ando = atiçar doido com mentiras para cometer atentado Glenda = doido Não é muito difícil de entender vai liga as si”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Caroliner78` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 3, **5 vídeos no acervo** (7 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], New York Treta, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Esse cara tá mais biruta que a espectro cinza 😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rafael120194` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 67.0 · `videos_count` declarado 2, **5 vídeos no acervo** (7 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “o completamente oposto. E agora ficou óbvio que é tudo birra, basta ver o exposed que o Arthur postou. O cara artic”
  - “o completamente oposto. E agora ficou óbvio que é tudo birra, basta ver o exposed que o Arthur postou. O cara artic”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@pixisxd6731` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 88.0 · `videos_count` declarado 1, **5 vídeos no acervo** (21 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, —.
- **Prova:** bruta 4 pró / 3 anti → relida 2/2 → **POSE 0/1** (0/1 distintas) · tema anti 1 · genérico 2/0. 0 mensagens eram citação e 4 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Cara o Mamato acusando o acessor do Nando de pedo Slc que pesado nam”
- **O que foi descontado (era citação/negação, não adesão):**
  - “da e falando que achava que o Petry era amigo deles eo Mamato vai falar que o Petry é “leva e trás (sei lá que porra”
  - “não deu certo o plano deles do professor de inglês da Glenda passar as tais “escutas” que ali eles teriam ferrado e”
  - “rime sobe o Nando e outra cara o Arthur sempre falava “Vamos questionar tudo” daí alguém questiona eles nas lives do MBL e ele”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MarcoAlvim` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 2, **5 vídeos no acervo** (7 mensagens, +4 só no cadastro).
- **Canais onde aparece:** Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/3** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×4.
- **O que a conta escreveu:**
  - “Comeram o Mamato😢. Que coisa triste😢”
  - “Comeram o Mamato😢”
  - “Cumero o Mamato 😢 Que coisa triste 😢 Cumeru o probre cú do coitado do”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@matheusfelipe7318` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **5 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “relação com ex MBL que ele mesmo xingava, inclusive a glenda, armando as mesmas mentiras sobre o MBL sobre nazism0”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@NeferpitouUu` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **5 vídeos no acervo** (16 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Talk Flow, —.
- **Prova:** bruta 1 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “uência a vida de todo mundo, envolvido em polêmicas) = Padaria Você é burro não entendeu a analogia? 🤬🤬🤬”
- **O que foi descontado (era citação/negação, não adesão):**
  - “e doendo pelos seus mestres, ja parou de pensar o quão patético isso é? É uma relação parasocial meio doentia, você n”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gustavoenrique3377` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 70.0 · `videos_count` declarado 3, **5 vídeos no acervo** (68 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Flow Podcast, —.
- **Prova:** bruta 4 pró / 3 anti → relida 2/3 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/3. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “oes6245 o filho ta vivo imbecil kkkkkk, o cara so se desesperou e fez meda mas voltou atras, nao é obvio ? para vc ve”
  - “ha dele nasceu e tem uma boa relação com a mãe, ele se desesperou e fez merda, mas óbvio que voltou atrás, não quer vot”
  - “Se o Nando foi ameaçado porque nao denunciou? Ué cada o BO ? Pelo amor de deus”
- **O que foi descontado (era citação/negação, não adesão):**
  - “or, se tem algum crime porque o nando nao denunciou no ministério publico ? Vc indiretamente colocou minha familia em risco e os”
  - “do partido, mas o nando em si nao fez uma denúncia pro ministério publico, porque se fizer vai ter que provar, ai fica difícil.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@OLLEMSOCRAM` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 68.0 · `videos_count` declarado 3, **5 vídeos no acervo** (22 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, NORMOSE, Nando Moura, Talk Flow, —.
- **Prova:** bruta 1 pró / 5 anti → relida 1/5 → **POSE 0/0** (0/0 distintas) · tema anti 5 · genérico 1/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “A evolução do MBL para o Partido Missão ilustra a conversão de radicais de internet em projeto”
  - “tis Yarvin e pela comunicação de choque de perfis como Phallic Man para engajar a base. Ao normalizar a rejeição antissis”
  - “vimento trocou o liberalismo pelo dirigismo estatal de Curtis Yarvin e pela comunicação de choque de perfis como Phallic Ma”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ricardovieira5550` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto” · IMC 100.0 · `videos_count` declarado 4, **5 vídeos no acervo** (41 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, —.
- **Prova:** bruta 3 pró / 1 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “você dando palco pro maluco do Nando Moura? A própria Glenda Varotto que queria matar o Renan por não ter ficado co”
  - “cara falou bonito, mas não apresentou proposta alguma. Ridículo! E mais ridículo ainda é esse hype em cima desse cara.”
  - “, mas não apresentou proposta alguma. Ridículo! E mais ridículo ainda é esse hype em cima desse cara.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “dedicar totalmente a função e não ter ninguém pra ser ameaçado pelo crime organizado, por exemplo.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@neialves6409` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 60.0 · `videos_count` declarado 3, **5 vídeos no acervo** (11 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ele colocou. Chamar de doido não é contra argumentar. Vamos questionar tudo e parar de ser bot de político, rapaziada.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@INVOID_362` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 64.0 · `videos_count` declarado 2, **5 vídeos no acervo** (24 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, New York Treta, Podcast 3 irmãos, Talk Flow, ZEZO - O Anti-Herói.
- **Prova:** bruta 1 pró / 3 anti → relida 0/3 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/2. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “itado pelo advogado do MBL como sendo o perfil nazista The Phallic Man. Tem que responder por que ele disse que não conhece o”
  - “o pelo advogado do MBL como sendo o perfil nazista The Phallic Man. Tem que responder por que ele disse que não conhece o”
  - “Então só me responde uma coisa; quem é o Emanuel Telles 1 que o Renan segue no Instagran? Sabe me dizer”
- **O que foi descontado (era citação/negação, não adesão):**
  - “chegarem ao MP, como já chegou, não duvido nada que o Partido Missão seja cassado.”
  - “Tem que responder por que ele disse que não conhece o The Phallic Man, sendo que o Eumenes disse que ele e o Renan ficaram u”
  - “ele e o Renan ficaram uma semana nos EUA com o próprio The Phallic Man conversando sobre diversos assuntos. O Rodrigão do 3 I”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@denysoliveira2498` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 53.0 · `videos_count` declarado 3, **5 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, New York Treta, —.
- **Prova:** bruta 4 pró / 0 anti → relida 4/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 4/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “E o partido missão com pessoas nazista lá nos estado unidos . E pelo disc”
  - “E o mbl e o partido missão pode ser pior do que bolsonarismo . E porque o mbl ant”
  - “bl era contra usar e gastar dinheiro público . E hoje partido missão está mamando muito dinheiro do governo .”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@BolsonaroDeCalcinha-p1x` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 51.0 · `videos_count` declarado 4, **5 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Metrópoles, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “A bucha fascista ficou louca. Hoje vai ficar de 4 numa fila de machos p”
  - “Sério? Que surpresa, um verme patético como esse fachin assumir que apoa um marginal evangéli”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@aureliomoreira3860` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 47.0 · `videos_count` declarado 3, **5 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Legião das Ideias, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Esperando ansiosamento por um video sobre a treta da Espectro Cinza e o Renão Çantus”
- **O que foi descontado (era citação/negação, não adesão):**
  - “CLT eu lembro quando ele começou com esse negocio de "curtis yarvin é naz.." cara eu revirei a internet inteira, procurei”
  - “lembro quando ele começou com esse negocio de "curtis yarvin é naz.." cara eu revirei a internet inteira, procurei”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ODeposito-je1cr` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 3, **5 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @Calvin-c9h9u sai do fake espectro”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Ronan_8684` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 43.0 · `videos_count` declarado 3, **5 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Legião das Ideias, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Bot da Glenda aí 😅”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jato_do_trap` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 43.0 · `videos_count` declarado 3, **5 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 2 pró / 1 anti → relida 2/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Salve nando, fala sobre a glenda vazando as coisas do mbl, e sobre o poatan acabando co”
  - “1d0 do mundo....oq isso anula as relações do renan com the phallic man, kurtz yarvin, audios do guto, eugenismo, falas do bri”
  - “do mundo....oq isso anula as relações do renan com the phallic man, kurtz yarvin, audios do guto, eugenismo, falas do bri”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@marina.albuquerque` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 41.0 · `videos_count` declarado 4, **5 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, TV Coiote, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Alô Ministério Público do Trabalho⚠️”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GustavoASM` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto” · IMC 95.0 · `videos_count` declarado 2, **5 vídeos no acervo** (16 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, New York Treta, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/4 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/3. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “quem é emanoel? quem é the phallic man?”
  - “quem é emanoel? quem é the phallic man?”
  - “Precisamente. Onde existe desespero ou ressentimento social, esse tipo de populismo encont”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@zTutiz` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 69.0 · `videos_count` declarado 4, **5 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@Cleyton_lima97 fica vc sendo ameaçado de morte durante 2 anos pra ve se vc não enlouquece tm”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@guilhermeoliveiraneves2422` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 2, **5 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, NORMOSE, Nando Moura, Talk Flow, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “99% Glenda e 1% Nando com algo que ele msm já tinha mostrado”
- **O que foi descontado (era citação/negação, não adesão):**
  - “"senhor Curtis Yarvin" clap clap clap clap clap clap clap*”
  - “"senhor Curtis Yarvin" clap clap clap clap clap clap clap*”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@pobrededireita14` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 5, **5 vídeos no acervo** (11 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta, Talk Flow, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “a, o cara canta de galo sendo vegetal de pesquisa 😂😂😂😂😂patetico o cara ta protegendo as pesquisas q manipulam o result”
  - “s pesquisas q manipulam o resultado para o lula isso é patetico”
  - “a tinha tanto potencial mano, agora olha os imbecis😢😢😢😢patetico😢😢😢”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@AvozDoPensar` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 3, **5 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, CHIEF ™️, História Cabeluda ¦ Gustavo Gaiofato, Nando Moura, Talk Flow.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “a o mesmo nivel de inscritos que voce kkkk na mente do mamato e assim, pode ser um canal de 10 inscritos se der uma”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@alysson7231` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 84.0 · `videos_count` declarado 5, **5 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Malabarismo mental e gritaria HAHAHAHA”
  - “0:58 o CU DE AREIA está muito ofendido com esse apelido pessoal favor não chamar ele de CU DE AREIA coitado fo”
  - “Tinha que ser do mbl, lá só tem loco”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Victor-bq1gx` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 75.0 · `videos_count` declarado 4, **5 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “É tão explícito e patético que seja a ser cringe”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@opiumtacante` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 85.0 · `videos_count` declarado 3, **5 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, História Cabeluda ¦ Gustavo Gaiofato, NORMOSE, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Saber ele sabe, só tá se fazendo”
  - “super panão”
  - “​ @gabrielraps531 e ainda quer chamar os outros de burro kkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@implantandomoura2089` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 82.0 · `videos_count` declarado 3, **5 vídeos no acervo** (30 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Irmãos Dias Podcast, New York Treta, Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 4 pró / 1 anti → relida 4/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 4/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ino de batalha.. já tem áudio mostrando que o Aronson, Glenda, e Nando FORJAVAM provas pra imputar os crimes mais ab”
  - “Nando CLARAMENTE comprou bots... KKKKKKKK! CARA PATÉTICO E IRRELEVANTE...”
  - “RESUMINDO A TRETA TODA: GLENDA E NANDO = NÃO NOS COMERAM? VAMOS DESTRUIR SUAS VIDAS”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@As-Caretas-do-Nando` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 72.0 · `videos_count` declarado 4, **5 vídeos no acervo** (16 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “E o bigodinho Bucholini? Já saudou ele hoje?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “1:46:47 "CUmero o Mamato" 🤣🤣🤣🤣”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jovemhipocrita` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 58.0 · `videos_count` declarado 3, **5 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, NORMOSE, Nando Moura, luideverso, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “tira o the phallic man, imagina uma padaria”
  - “tira o the phallic man, imagina uma padaria”
  - “tira o the phallic man, imagina uma padaria”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@edsonandrade.person` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 5, **5 vídeos no acervo** (15 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ALA com o Careca!!!! Isso mostra como o bolsonarismo é patético em um nível caricatural!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@iara_pimenta` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 5, **5 vídeos no acervo** (15 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Pois é! Ridículo!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ALEXANDRECORREIADEOLIVEI-xy1zn` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 5, **5 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “olsonaristas dos comentários desmunhecando a mil tal o desespero”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@pedroferreiradasilvajr239` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 58.0 · `videos_count` declarado 5, **5 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “de eleger um deputado. É o Kim Katetanol. É o mesmo desespero que o Renan Santos teve. Quando ele viu que não conseg”
  - “ão forjar. Se for para derrubar canal. Vão derrubar. É desespero.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@bansheedg7990` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 4, **5 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, NORMOSE, Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Puro chorume”
  - “9:51 o "feministo" deve ter mais totesterona que o pavanato e adriles juntos kkkk”
  - “​ @marcospereira0602 UP kkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@d0t0is` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 72.0 · `videos_count` declarado 3, **5 vídeos no acervo** (36 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 3 pró / 7 anti → relida 3/5 → **POSE 0/0** (0/0 distintas) · tema anti 5 · genérico 3/0. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “o e vídeos estão aí. Emmanuel e Ian eram dois zé-mané supremacistas que o MBL denunciou pra polícia quando eles entraram”
  - “possível mesmo, depois de ver que ele se juntou com a Espectro e os outros ex-MBL para "f" o movimento. Inclusive, se”
  - “" o movimento. Inclusive, segundo os áudios vazados da Espectro, ele é tão doidinho quanto ela.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Ele não passava o tempo todo fazendo sinalização para supremacistas. " e aí eles admitiram que as acusações eram verdad”
  - “a era só um "ex-satanista". Ele não tinha essa fama de supremacista na época. " Ben Pontes saiu confirmaram a narrativa d”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@LucasDolmayan7` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 75.0 · `videos_count` declarado 4, **5 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “direito de resposta de alguém te chamando de NAZISTA é desespero. Porra olha a gravidade disso”
  - “adJackkk fatos? O cara distorceu todo o sentido do que Curtis Yarvin falou, o cara não sabe diferenciar uma análise de uma”
  - “k fatos? O cara distorceu todo o sentido do que Curtis Yarvin falou, o cara não sabe diferenciar uma análise de uma”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@dreyneg4937` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 64.0 · `videos_count` declarado 4, **5 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** NORMOSE, Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Os prints q o Nando mostra são literalmente de dossiês pra atacar o MBL q tão dentro do inquérito, q o própr”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Eduardo.F.Almeida` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 72.0 · `videos_count` declarado 2, **5 vídeos no acervo** (26 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 1 pró / 4 anti → relida 1/3 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “se abertamente que passou uma semana conversando com o Phallic man, que é assumidamente neo nazista (Não foi expulso) Re”
  - “ardalhaço (Duvido vc acertar) Ben Pontes curtia posts supremacistas, o MBL deu varias desculpas ridiculas para acobertar”
  - “se abertamente que passou uma semana conversando com o Phallic man, que é assumidamente neo nazista (Não foi expulso) Re”
- **O que foi descontado (era citação/negação, não adesão):**
  - “braao6128 Vc que não pesquisou sobre ele, tenho ctz, o Yarvin tem ideias de desigualdade Racial bem brabas”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@CYPERTRON20500` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 61.0 · `videos_count` declarado 3, **5 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Sobreviva ao Brasil, —.
- **Prova:** bruta 4 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “e eles usam para ''descredibilizar'' o Nando é ''mas a Glenda disse que vai mentir'' ou ''pq tem áudio de fulana diz”
  - “u que ele queria tirar o Renan do mapa? com o áudio da glenda? onde manipula tudo? Então vamos ver se você tem o mí”
  - “eus amigos, vemos que CLARAMENTE, quem apoia o MBL e o partido missão, não é só alienado, é cumplice”
- **O que foi descontado (era citação/negação, não adesão):**
  - “mais de 3 VEZES, SEM CONTAR OS OUTROS, apoiar o MBL é ridículo e é a prova mais viva do quão manipulável é um monte d”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielrocha6723` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 4, **5 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, CHIEF ™️, Sobreviva ao Brasil, —.
- **Prova:** bruta 2 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “O MBL é patético demais,o que vcs viraram,o futuro é pavoroso pra vocês”
- **O que foi descontado (era citação/negação, não adesão):**
  - “felinas acham que estão certas,não importa o que falem,pateticos demais,Canabrava não fará nem 1%,e eu vou rir demais”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Vechnoeak` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 59.0 · `videos_count` declarado 3, **5 vídeos no acervo** (18 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta, Podcast 3 irmãos, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Renan tem ganhar as eleições, tem mt quadrilha digital e facção criminosa por ai 😅”
  - “omarem as providências. Já chega de vagabundo acusando sem provas”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@dennissacciotti5217` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 67.0 · `videos_count` declarado 4, **5 vídeos no acervo** (14 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta, Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “paralela do Bolsonaro! Os gados de batalha são muito patéticos. É inacreditável ter gente que defende isso.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@raphaelwesley9140` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **5 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Fazendo sucção”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Nword2000` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 67.0 · `videos_count` declarado 5, **5 vídeos no acervo** (13 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Flow Podcast, Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “e ele é irrelevante, considerando que ele organiza uma quadrilha com o intuito de matar o pessoal do MBL”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@victorrfraga8794` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 64.0 · `videos_count` declarado 4, **5 vídeos no acervo** (21 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Cortes do Flow [OFICIAL], New York Treta, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “achou do Gustavo Aronso, que tá juntinho com o Ben e a Glenda, assessor do Nando Moura, armando com o ex-marido agre”
  - “ar. Porém, claro! Agora que ele saiu do MBL ele tá na quadrilha do Nando. Me fala você agora, o que achou do Gustavo”
  - “por causa disso. E o próprio documento falando desse Emanuel FOI O MBL QUEM LEVOU A POLÍCIA. Não viaja, irmão”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ão ouviu ele dizendo que já "sabia de tudo" sobre esse Emanuel desde janeiro? E 98% dessa baboseira que ele disse ve”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Alon3.K7` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 5, **5 vídeos no acervo** (16 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta, Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Essa sim e uma crítica válida. Deveria expulsar o guto também inclusive, ele faz um bom trabalho mas fala cois”
  - “​ @girayalendario627 nem eu, la eu gosto bastante do renan, kim kataguiri, Arthur mais ou menos porem acredit”
  - “Por isso não vote cegamente, veja as coisas e vote em quem você mais ve coerência, por exemplo, renan tem meu”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Onde tem esse "imagina uma padaria" na porra do podcast? Me diga a minutagem exata”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@m.jsouza2782` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **5 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** CHIEF ™️, História Cabeluda ¦ Gustavo Gaiofato, Talk Flow, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “pagar o que? Tu defende um partido seguidor do cara do bigodinho, nada pode ser mais baixo que isso.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “a e mae. Não sabia que eles eram seguidores do cara do bigodinho, cabuloso.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@isarm93` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 55.0 · `videos_count` declarado 3, **5 vídeos no acervo** (20 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow, —.
- **Prova:** bruta 3 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “sempre diziam que sabia de tudo. Ate dos ataques que a Glenda faria ao MBL. Que isso. Claramente o cara esta assusta”
  - “O que eles fizeram com a Espectro Cinza, foi a coisa mais bizarra que eu já vi na minha”
  - “os olhos de muita gente. Inclusive o meu. A matéria da Glenda foi claramente cortina de fumaça para este tema, tão S”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@RickOliveirax` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 4, **5 vídeos no acervo** (12 mensagens, +1 só no cadastro).
- **Canais onde aparece:** História Cabeluda ¦ Gustavo Gaiofato, Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @IzzyT.N O advogado estava denunciando o perfil do phallic Man e outros perfis. Como o phallic Man era amigo dos cara”
  - “ciando o perfil do phallic Man e outros perfis. Como o phallic Man era amigo dos caras se eles estavam denunciando na pol”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ferdinandnedel6363` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 4, **5 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** História Cabeluda ¦ Gustavo Gaiofato, Lives do Francisco, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O que você me fala do Curtis Yarvin? O Serjão já falou isso. O que você leu dele que é naz”
  - “O que você me fala do Curtis Yarvin? O Serjão já falou isso. O que você leu dele que é naz”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jamesstewanydasilvasantos9137` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 77.0 · `videos_count` declarado 2, **4 vídeos no acervo** (5 mensagens, +5 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Cortes do Flow [OFICIAL], —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @fernandomagalhaes3043 pesquisa aí: Emanuel Talles, do grupo Talles e MBL”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@BillyWest-dp2sl` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 62.0 · `videos_count` declarado 3, **4 vídeos no acervo** (8 mensagens, +5 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 5 pró / 0 anti → relida 5/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 5/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Nando seu bobão. O MBL acabou de perder um processo no Ministério Público.”
  - “s do MBL são falsas, pois eles perderam um processo no Ministério Público com essas acusações. Ou seja, esse exposed da Glenda n”
  - “Público com essas acusações. Ou seja, esse exposed da Glenda não prova nada criminoso contra o Nando Moura. Link.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@deividluz` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 71.0 · `videos_count` declarado 2, **4 vídeos no acervo** (14 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 0 pró / 5 anti → relida 0/5 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/4. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@Thiagoventura12 CLARO QUE NÃO JUMENTO. The Phallic Man é o EMMANUEL, UM CARA QUE É BRASILEIRO E MORA NOS EUA.”
  - “NOS EUA. O PRÓPRIO ADV DO MBL DISSE QUE ESSE CARA É O The Phallic Man.”
  - “@Thiagoventura12 CLARO QUE NÃO JUMENTO. The Phallic Man é o EMMANUEL, UM CARA QUE É BRASILEIRO E MORA NOS EUA.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “primeira oportunidade incentivou a sua ex a fazer uma "sucção" 4 - Que o Ben pontes curtia postagens do assumidament”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jejdbishsusnsbns` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 1, **4 vídeos no acervo** (16 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “almente falaram que o partido é nazista, e esse ngc da Glenda n tem nada a ver, a parte do video do Nando q nao fez”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@brunozicka8163` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 2, **4 vídeos no acervo** (8 mensagens, +4 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `denuncie no mp`×1.
- **O que a conta escreveu:**
  - “KKKKKKKKKKKA ele que denuncie no MP”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@historiasdabibliagod` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 63.0 · `videos_count` declarado 2, **4 vídeos no acervo** (8 mensagens, +4 só no cadastro).
- **Canais onde aparece:** CHIEF ™️, Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Kkkkkkkkkkkkkkkkk real”
  - “Esqueça tudo, imagine um leão na pradaria”
  - “" a gente perguntou pra ele, ele disse que não era" -canabrava 2026”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rafaelx742` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 2, **4 vídeos no acervo** (27 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 6 pró / 0 anti → relida 6/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 6/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Quem apoia internação ou prisão do Nando Moura e da Glenda 👇”
  - “os bots na live e os nandentes fingindo que o áudio da Glenda e Nando nunca existiu kkkkkk”
  - “Rachei de rir 😂😂😂😂 Nando Moura e Glenda já era kkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@barbosaandrade3007` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 2, **4 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @controlequebrado_tv qual é a da padaria?? Só lembro do Kogos falando do Misael nuclear”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jacareganancioso7728` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **4 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Essa birra do NM e desde de 2014 não e de hoje kkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ibraanco01` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 60.0 · `videos_count` declarado 2, **4 vídeos no acervo** (5 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “chora felinas kkkkkkkkkkkkkkkkkkkkk MIAAAU M,IAAUUUUU”
  - “E o cara que foi pedir pra auditar os gastos da caixa d'agua preta? kkkkkkkkkkkkkkkkk Na certa ele comeram par”
  - “Menos os pequenos erros privados”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@joaopedroalexandre8873` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **4 vídeos no acervo** (9 mensagens, +2 só no cadastro).
- **Canais onde aparece:** New York Treta, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “"Estou disposta a mentir pra atacar o Renan". Espectro 50 tons de cinza.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@LuizMaceddo-p6z` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **4 vídeos no acervo** (4 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “As felinas vão dizer que é mentira kkkk”
  - “Na minha opinião não há direita de fato no país ou apenas pequenos grupos inexpressivos. O que percebo são mal”
  - “Mano, não gosto do Nando mas esse vídeo foi patético kkkkkkk”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Mano, não gosto do Nando mas esse vídeo foi patético kkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@iagomoronitv` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 2, **4 vídeos no acervo** (7 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “ha que faz sentido alguma coisa. Até mesmo a parada do Curtis Yarvin aonde ele tira de contexto o que ele escreveu sendo qu”
  - “faz sentido alguma coisa. Até mesmo a parada do Curtis Yarvin aonde ele tira de contexto o que ele escreveu sendo qu”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ao partido ou o grupo. E tu nao precisa acredsitar se Yarvin é judeu ou não. Nando Moura tira de contexto a fala do”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@dennissantos8219` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 59.0 · `videos_count` declarado 4, **4 vídeos no acervo** (6 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Glenda Moura”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@vanessamartinsdesouza1718` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 51.0 · `videos_count` declarado 3, **4 vídeos no acervo** (5 mensagens, +4 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “O Nando é o cristão mais hipocrita que já vi.”
  - “Boca-suja.”
  - “Vocês têm de falar bem do Nando,mesmo, né? Senão,ele já faz vídeo difamando vcs.rsrsrs”
- **O que foi descontado (era citação/negação, não adesão):**
  - “o. Mas achava que não passasse de um doido histérico e paranoico...”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@zeno1172` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 68.0 · `videos_count` declarado 2, **4 vídeos no acervo** (38 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ravinho gado, fica com raiva mesmo, isso mostra o quão patético é”
  - “​ @aranhaplaygames Exato, o mais patético é ele negando que o ídolo dele perdeu todos os process”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@dan_alighieri` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 56.0 · `videos_count` declarado 2, **4 vídeos no acervo** (19 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@NYCK_CG Vamos questionar TUDO!!! (menos o MBL...)”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielsimoes6245` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 63.0 · `videos_count` declarado 2, **4 vídeos no acervo** (100 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 6 pró / 15 anti → relida 6/14 → **POSE 0/1** (0/1 distintas) · tema anti 12 · genérico 6/1. 0 mensagens eram citação e 1 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “@contafacebookcr4431 COMERAM O MAMATO”
- **O que foi descontado (era citação/negação, não adesão):**
  - “nao tem como refutar o audio do gutinhooooo. NEM RESPONDER QUEM É O HOMEM FALICO.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@phoenixxx164` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 75.0 · `videos_count` declarado 2, **4 vídeos no acervo** (40 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Talk Flow, —.
- **Prova:** bruta 5 pró / 9 anti → relida 2/6 → **POSE 0/2** (0/1 distintas) · tema anti 4 · genérico 2/2. 3 mensagens eram citação e 4 eram negação.
- **POSEs usadas pela conta:** `advogado incompetente`×2.
- **O que a conta escreveu:**
  - “expôs, quanto daquilo que o outro lado trouxe.. Que advogado incompetente é esse que cometeria um erro de estagiário de copiar e”
  - “ao copiar e colar e que não reflete na realidade" Que advogado incompetente cometeria um erro desse de estagiário, e por que ningu”
- **O que foi descontado (era citação/negação, não adesão):**
  - “"Vamos questionar tudo" -> "Vamos censurar tudo" MBL tá parecendo o PT e PSOL nesse momento, imp”
  - “"Vamos questionar tudo" -> "Vamos censurar tudo" MBL tá parecendo o PT”
  - “são. Na época do Bolsonaro a esquerda chamava tanto de fascista e nazista que virou algo banal, ninguém liga hoje em d”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@mthzzslv` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 60.0 · `videos_count` declarado 1, **4 vídeos no acervo** (21 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Irmãos Dias Podcast, Legião das Ideias, Podcast 3 irmãos, —.
- **Prova:** bruta 4 pró / 7 anti → relida 4/5 → **POSE 0/0** (0/0 distintas) · tema anti 5 · genérico 4/0. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “mente existir um nazista e ser relativizado. a própria glenda falou isso nos áudios vazados, falando tbm q o nando f”
  - “etirado de contexto do advogado do mbl era parte de um dossiê que o advogado mandou a policia investigar... nesse do”
  - “iê que o advogado mandou a policia investigar... nesse dossiê tinha essa fala sobre esse maluco e o emmanuel. o mbl”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ulano X, e que esse X era do mbl, mas esse X não era o the phallic man e na vdd nem do movimento era... mas tinha q ser inves”
  - “o X, e que esse X era do mbl, mas esse X não era o the phallic man e na vdd nem do movimento era... mas tinha q ser inves”
  - “pior q nem era p mamato na história kkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Thiagoventura12` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 65.0 · `videos_count` declarado 2, **4 vídeos no acervo** (14 mensagens, +6 só no cadastro).
- **Canais onde aparece:** New York Treta, —.
- **Prova:** bruta 5 pró / 1 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 1 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “ido, naquele vídeo que ele mostrou tendo reunião com a Glenda e sua turma, ele cortou logo a fala dele e usou como d”
  - “Resumo do vídeo da Glenda: Não rebateu nenhuma acusação, usou como desculpa que”
  - “Vai ter live da Glenda ?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ue comprove a presença do influenciador internacional "The Phallic Man" (ou a tradução incorreta "Felix Men") em congressos o”
  - “omprove a presença do influenciador internacional "The Phallic Man" (ou a tradução incorreta "Felix Men") em congressos o”
  - “en") em congressos ou eventos presenciais do MBL ou do Partido Missão””
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@kevinribas6516` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 2, **4 vídeos no acervo** (7 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “icar marcado na história ele se prestando a esse papel ridículo de apoiar esse partido CLARAMENTE ligado a neonazismo.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Cpaladin82` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 59.0 · `videos_count` declarado 2, **4 vídeos no acervo** (13 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 7 pró / 0 anti → relida 7/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 7/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “alsas contra o MBL. Está provado que ele comandava uma quadrilha com os Ex-MBLS e lacaios próprios para fazer o serviço”
  - “simas contra o MBL. Está provado que ele comandava uma quadrilha com alguns Ex-MBLS e lacaios próprios para fazer o ser”
  - “O maluco aí é formador de quadrilha criminoso, tem todas as provas possíveis no canal do A”
- **O que foi descontado (era citação/negação, não adesão):**
  - “no canal do Arthur com todas as provas da formação de Quadrilha Igor? Não viu o vídeo no Villela?? Se informa melhor i”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@luanfreitas2303` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 62.0 · `videos_count` declarado 2, **4 vídeos no acervo** (7 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 1 pró / 5 anti → relida 1/3 → **POSE 0/1** (0/1 distintas) · tema anti 1 · genérico 1/2. 0 mensagens eram citação e 3 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “há diversos registros deles juntos? Por qual motivo o Mamato apagou as fotos com o Emanuel? Por qual motivo o própr”
- **O que foi descontado (era citação/negação, não adesão):**
  - “nimal. Não da pra afirmar que são Nazistas, mas ideias eugenistas como controle de DNA, seletividade por QI e genética”
  - “anos e coisas do tipo, mas sim por mimetizar discursos eugenistas e de extermínio de uma casta, além de adotar uma cond”
  - “Por qual motivo ele diz não saber quem é o Emanuel direito se há diversos registros deles juntos? Por qua”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Terpsichora` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 59.0 · `videos_count` declarado 2, **4 vídeos no acervo** (16 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 3 pró / 1 anti → relida 2/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “que se rebaixa ao nível de se juntar com alguem como a Espectro Cinza e outros canalhas, acabou que ele olhou pro abis”
  - “foi tão normalizado chamar de nazista e fascista q hj n dá nem pra levar a sério essas acusações contra”
  - “abarismo e cherry picking pra associar eles, lembra da Glenda dizendo que iria mentir que eles são nazi? o pessoal s”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Pra quem não sabe, o mbl recebeu um dossiê vinculando o mbl ao nazismo em forma de chantagem de a”
  - “gem de algum anônimo, o advogado dos caras anexou esse dossiê em um BO pra polícia civil investigar, o nando moura d”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@EfsunDoVelhoTestamento` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 2, **4 vídeos no acervo** (4 mensagens, +2 só no cadastro).
- **Canais onde aparece:** NORMOSE, Nando Moura, New York Treta, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vivi pra ver o Anão se aliando com feminista kkkkkkkkkk”
  - “Youtube virou leilão de like.”
  - “Melhor vídeo da esquerda. Melhor que ficarem reagindo a Nando Moura, a esquerda ganharia muito mais se fizesse”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gloria263` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 67.0 · `videos_count` declarado 4, **4 vídeos no acervo** (13 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Talk Flow, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “7:19 Ou seja,O Curtis Yarvin quer o próprio AntiCristo kkkkk”
  - “7:19 Ou seja,O Curtis Yarvin quer o próprio AntiCristo kkkkk”
  - “associando a pessoas deste perfil?Me diz ai pq o N@z1 The Phallic Man esta com o MBL?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@tavernadogarry4348` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 67.0 · `videos_count` declarado 4, **4 vídeos no acervo** (10 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “voce acredita nisso ai? KKKKK quem teria um quadro do bigodinho KKKK, MBL é um movimento pro comunidade judaica e semp”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ArtistaIndependente-r6u` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 63.0 · `videos_count` declarado 3, **4 vídeos no acervo** (23 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 3/0** (1/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “da conta do lixo que é! Eles mentem se associam, fazem apologia aberta ao Naz trouxeram o Courtis Yarwin pra ca o MBL”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@cortesdamissão014` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 65.0 · `videos_count` declarado 4, **4 vídeos no acervo** (61 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 2 pró / 1 anti → relida 2/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 2/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​​ @ha5anos678 Glenda nazi? Vc só tá piorando Obs: entao vc reconhece o pla”
  - “c reconhece o plano de morte articulado pelo o Nando e Glenda? 😂😂😂 te peguei”
  - “​ @andersoncleiton6629 Ja esta acontecendo... E essa birra não faz efeito. Nem o bosta do Bolsonaro, na presidênc”
- **O que foi descontado (era citação/negação, não adesão):**
  - “​ @rubensfelix6406 Comp assim ele "mentiu" se o próprio namdo usou a fala dele pra ele dizer que”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Daan_Plague` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 55.0 · `videos_count` declarado 2, **4 vídeos no acervo** (20 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 7 pró / 5 anti → relida 5/3 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 5/2. 0 mensagens eram citação e 6 eram negação.
- **O que a conta escreveu:**
  - “udo que foi dito e documentado, tem ZERO influência da Glenda Kkkkkk”
  - “nem tentativa nenhuma. O exposed do Arthur era sobre a Glenda e não sobre o Nando. Nada do que ele falou é mentira,”
  - “po. Manter liminar não quer dizer absolutamente nada. Glenda não está em grupo nenhum. TODOS os áudios que o Arthur”
- **O que foi descontado (era citação/negação, não adesão):**
  - “iderança fez nada. E isso é fato né não? Imputou nada, mentiu em nada. Sobre isso da fala dele é real, o Nando falo”
  - “enhuma eles falaram em inventar nada, quem falou foi a Glenda, que nem mesmo fazia parte do grupo, os áudios dela sã”
  - “​​ @Cabessudo não, a Glenda não faz parte. É só ouvir os áudios cara, o próprio ví”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@babiloniaNaosk8bb` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 3, **4 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** New York Treta, Podcast 3 irmãos, luideverso, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “es contra. Seit4 di4bolic4 mbl e seu amor por naz como CURTIS YARVIN 😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶”
  - “ra. Seit4 di4bolic4 mbl e seu amor por naz como CURTIS YARVIN 😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶‍🌫️😶”
  - “m jogador n3gro de mac4c0 hj mbl? Mbl idolatra um naz CURTIS YARVIN que defende volta d escravidão superioridade Branca fi”
- **O que foi descontado (era citação/negação, não adesão):**
  - “m mbl nao passa de um paga pau de nazistas por exemplo CURTIS YARVIN”
  - “ao passa de um paga pau de nazistas por exemplo CURTIS YARVIN”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GauchoGaucho-ed5mr` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 63.0 · `videos_count` declarado 2, **4 vídeos no acervo** (11 mensagens, +3 só no cadastro).
- **Canais onde aparece:** New York Treta, Sobreviva ao Brasil, —.
- **Prova:** bruta 3 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “do um barulho para no fim ser uma hora de aúdios dessa Glenda que ninguém conhecia antes do vazamento. Vídeo ficou c”
  - “bre o Nando. Eles ficaram uma hora colocando áudios da Glenda que são chatos. Eu nem conhecia ele antes dessa briga”
- **O que foi descontado (era citação/negação, não adesão):**
  - “e ódio. To assistindo o vídeo e nao aguento mais, essa Glenda é irrelevante, e os caras colocam uma hora de audio de”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@eduardoezequiel8147` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 3, **4 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Tamir Felipe, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “De fato, Glenda é gatinha demais.”
  - “O mais impressionante dessa porra é a Glenda querer dar pro Renan Santos kkkkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@fabricio__a.s46` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 4, **4 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “TS Se o nando moura, diz que o thephalicman é o tal do emanuel e sabe qual é a identidade dele pq ele nao denuncia po”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@dilmatemanzaga7207` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 4, **4 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Genial o que você disse. Como sempre A campanha para Presidente já começou na eleição para prefeito. Marsal”
  - “​ @bagalao77 Quem merece ranço é esses orcrim que mataram o Sicário só pra ele não revelar quais são as fonte”
  - “Em vez de Deus dar o dinheiro para quem frequenta a igreja e a ovelha ofertar Deus deveria dar o dinheiro dire”
- **O que foi descontado (era citação/negação, não adesão):**
  - “nada, quis evitar uma consolidação do pensamento anti fascista nas cabecinhas do povo das bordas de São Paulo. Power”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@smkbhz` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 4, **4 vídeos no acervo** (7 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “, como ele vai conseguir provar? o cara tá preso sendo ameaçado segundo ele. Isso é complicado”
  - “da e centrão juntos. Moraes está descontrolado, isso é desespero que de quem foi exposto. Se TODOS não se ajudarem a co”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@modafoca9021` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 51.0 · `videos_count` declarado 4, **4 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “🤣🤣🤣🤣🤣🤣🤣🤣🤣🤣....se a Glenda tivesse se atentado a isso e PINTADO o cabelo de loiro”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@renansantos8141` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 47.0 · `videos_count` declarado 3, **4 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** New York Treta, —.
- **Prova:** bruta 1 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “zismo, tanto que ele foi perguntado pelo SBT sobre ser supremacista!!!! Ele deveria ficar olhando e dar um sorriso amarelo”
- **O que foi descontado (era citação/negação, não adesão):**
  - “BL falaram não tem nada a ver com o que foi exposto da Glenda. A equivalência seria verdadeira se tivessem encontrad”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@cla40788` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 3, **4 vídeos no acervo** (14 mensagens, +3 só no cadastro).
- **Canais onde aparece:** NORMOSE, —.
- **Prova:** bruta 1 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “nho Toma vergonha nessa tua cara! Como o MBL pode ser supremacista se tem NEGROS na equipe? 11% na Palver e as entrevista”
- **O que foi descontado (era citação/negação, não adesão):**
  - “O Nando só não contava com os áudios da Glenda PROVANDO que o Renan e o MBL NÃO são nem nazistas nem”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@PELOPES-x2n` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 75.0 · `videos_count` declarado 1, **4 vídeos no acervo** (9 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Ação Horizontal, História Cabeluda ¦ Gustavo Gaiofato, luideverso, —.
- **Prova:** bruta 2 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “io mas aí eu vi o vídeo no canal dele em reunião com a Glenda onde ele mesmo desmente essa formação de quadrilha ant”
  - “com a Glenda onde ele mesmo desmente essa formação de quadrilha antes mesmo de ser acusado 😂, o cara falou com a guria”
- **O que foi descontado (era citação/negação, não adesão):**
  - “6:00 daquele vídeo e não tem nada lá 😂, 90% do tempo é Glenda e o que tem sobre o Nando Moura é tentando atrelar ele”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@joaorodolfoneves` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 44.0 · `videos_count` declarado 4, **4 vídeos no acervo** (12 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “o Monark um foi no podcast do outro Breno já chamou a espectro cinza no podcast”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@alfredneuman1` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 41.0 · `videos_count` declarado 4, **4 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** New York Treta, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Delação premiada da Glenda jogando Nando na fogueira urgente 😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Joseph.Gomes63` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 76.0 · `videos_count` declarado 4, **4 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** New York Treta, Sobreviva ao Brasil, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “"Estou disposta a mentir pra atacar o Renan". Cinza espectro!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@mais_1_Luis` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 2, **4 vídeos no acervo** (9 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Talk Flow, —.
- **Prova:** bruta 1 pró / 4 anti → relida 1/4 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/4. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “do de matar os opositores políticos (até os do próprio espectro), e no confronto não assumem nem que erraram nem que é”
  - “fazendo". Óbvio que eles sabem, é um monte de bandido fascista que quer tomar o poder na forçar e exterminar uma gale”
  - “ele é um dos responsáveis pela existência desse grupo fascista no Brasil, infelizmente ele ajudou a fudr o país junto”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@felipeguedes7515` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 56.0 · `videos_count` declarado 3, **4 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Começou o imagina uma padaria, quem anda com porcos, farelo come, já dizia minha mãe”
- **O que foi descontado (era citação/negação, não adesão):**
  - “onseguirá nem 3%, e até agora não responderam quem é o Emanuel, e a bomba que só mostrou a feminista débil mental e n”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Soldier2025z` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 2, **4 vídeos no acervo** (4 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bot do mbl`×1.
- **O que a conta escreveu:**
  - “Nando, o que é de BOT do MBL comentando no seu debate no Flow não tá escrito... os”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@zec4rol` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 38.0 · `videos_count` declarado 3, **4 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, NORMOSE, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Eu venho corrigindo o nome dele há meses: renan curtis yarvin santos. E o slogan tb: o futuro é glory hole.”
  - “Eu venho corrigindo o nome dele há meses: renan curtis yarvin santos. E o slogan tb: o futuro é glory hole.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@geovanalemos5822` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 5, **4 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Não desejo um emprego numa empresa dessa nem pro meu pior inimigo”
  - “Parafraseando o ditado "se tem placa, tem história": Se tem regra, é porque algum esquerdista WOKE quis lacrar”
  - “Não tanko o MONARK, sentadinho no ar-condicionado, falando que segurança de trabalho é wokismo KKKKKKKKKK”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MaxLimaGamer` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 5, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Mamato✌”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@otavio77777` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 3, **4 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, História Cabeluda ¦ Gustavo Gaiofato, Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “se tu aguentar 10 minutos de debate com o ze padaria a gnt conversa”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Rafael-zz1zn` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 78.0 · `videos_count` declarado 3, **4 vídeos no acervo** (34 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 5 pró / 0 anti → relida 5/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 5/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “só repetem frases feitas dele como papagaio, é muito patético 😂”
  - “sas mesmas mentiras o ano inteiro e foi desmentido, a quadrilha dele foi exposta e ele será preso”
  - “ras requentadas do ano todo que já foram desmentidas, patético”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@tortuguita8870` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 78.0 · `videos_count` declarado 2, **4 vídeos no acervo** (21 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, —.
- **Prova:** bruta 1 pró / 2 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 1 eram negação.
- **POSEs usadas pela conta:** `mamato`×2.
- **O que a conta escreveu:**
  - “o que não os convém. Vamos usar um exemplo do próprio Mamato. O Mamato acusou o Nando Moura de usar dinheiro públic”
  - “os convém. Vamos usar um exemplo do próprio Mamato. O Mamato acusou o Nando Moura de usar dinheiro público com o se”
- **O que foi descontado (era citação/negação, não adesão):**
  - “a somente o contexto que nos convém. Agora imagina uma padaria."”
  - “omente faz as questões, e o outro lado só debocha, faz birra, grita, e sim, Nando Moura não tem o controle emociona”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@oquendo1315` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 76.0 · `videos_count` declarado 5, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/3** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×3.
- **O que a conta escreveu:**
  - “COMERAM O MAMATO”
  - “COMERAM O MAMATO”
  - “COMERAM O MAMATO”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielbohrer8826` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 75.0 · `videos_count` declarado 5, **4 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Eu sei como ganhar os 200tão do Bolsonaro”
  - “O senador do MT José Medeiros se enquadra nessa tb do Adriles e pavanato gayzao demais todo mal diagramado”
  - “PAVANATO é um lixo, não sei pq a galera tá dando tanto espaço pra um lixo desse”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Amber2077Music` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 70.0 · `videos_count` declarado 4, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “É por isso que o Sestaro se destaca: ele bate onde tem que bater sem precisar virar torcedor ou inimigo figada”
  - “TSE= Proíbe Nando Moura de vincular MBL com movimentos Neonazi porque já foi julgado e Nando Moura perdeu tend”
  - “Dica pro canal limpar esse chat: usem as palavras bloqueadas do YouTube. Peçam pro GPT termos pesados. Tive qu”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@bolinha12-q5t` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 84.0 · `videos_count` declarado 3, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Quem e o emanuel?”
  - “Imagine uma padaria”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GABRIELMEDEIROS7562` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 68.0 · `videos_count` declarado 3, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “quem é o phallic man ?!?!?!?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@erikgaspar1802` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 63.0 · `videos_count` declarado 3, **4 vídeos no acervo** (9 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ho, vc entendeu errado, Nando! Tipo assim: Imagine uma padaria...”
- **O que foi descontado (era citação/negação, não adesão):**
  - “caso do Guto kkkkk. O próprio dizendo que era "só uma sucção", "a clínica fica nos jardins"... o MP fez alguma cois”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@OGLDUDU` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 72.0 · `videos_count` declarado 4, **4 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “ê uma situação dessas. Aí vem um mau caráter como esse Mamato Golpista que foi pra dentro da casa do Nando pedir vot”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Gabrielhov` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 59.0 · `videos_count` declarado 4, **4 vídeos no acervo** (11 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, luideverso, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Imagine que você foi comprar uma rosca grossa na padaria”
  - “ítico político através de uma metáfora onde um dono de padaria teria justificativa ao agredir um repórter que prejudi”
- **O que foi descontado (era citação/negação, não adesão):**
  - “uece o engenheiro leo, esquece o mérito... Imagine uma padaria"”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@junio1313` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 62.0 · `videos_count` declarado 3, **4 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Legião das Ideias, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “calma Glenda, ja entendemos os seus objetivos. "Se for preciso eu v”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@LanPereira1914` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 4, **4 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Essa história do ku de areia é intankavel kkk Só podia sair do MBL mesmo.”
  - “👏🏻👏🏻”
  - “Teve o lance do Kim votando para batizar gasolina também. Primeiro o Arthur disse que não sabia Depois disse”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@PABLOCARRIELPEDROSO2004` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **4 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, ZEZO - O Anti-Herói, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Um CPF alugou um triplex na cabeça de um partido inteiro.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@matheusricardo6671` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 59.0 · `videos_count` declarado 4, **4 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Sobreviva ao Brasil, —.
- **Prova:** bruta 1 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “você concorda com as ideias do engenheiro leo ? Quem é Emanuel ?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ativa, eles não tem prova nenhuma que o nando mandou a glenda ser louca do jeito que é e falar as merdas que fala. T”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ivancarlossl` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 3, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** CHIEF ™️, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “❤❤❤❤”
  - “Rubão eh foda d+ 🎉🎉🎉”
  - “Brigadeiro, larga esse MBL, esses caras vão te levar para a vala ... Vão destruir vc ... Acorda enquanto há te”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@infravermelho9168` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 4, **4 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O Nando trás literalmente um dossiê de um antro demoniaco e o povo fica"ah mas veja bem".”
  - “es de dinheiro público pregando práticas ditatoriais, heugenistas e racistas, bostileiro médio: Gritou tchu tchu tá d”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@clebinhominecraft6151` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 4, **4 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@gabrielrachide ´´agora imagine uma padaria``”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielteixeira5874` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 4, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “1:14 "Nando, pare de tomar esse remédios". Era o que eu gostaria de dizer 😢”
  - “STF virou um estilo de jogo tabuleiro e eu não tô sabendo?”
  - “O Renan vai lhe processar por dentofobia de tanto vc usar essa imagem das dentitas dele 😅”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Nando, eles não imaginaram uma padaria... O que fazer”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@pwworld5222` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 5, **4 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Mal caratismo dos 4”
  - “@IanVasconcelos1994 Mano, n é pq um cara é político que nós vamos normalizar ficar chamando o cara de estuprad”
  - “O cara peitou o STF kkkkk. Tem meu voto”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@vitorvill7296` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 60.0 · `videos_count` declarado 5, **4 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@NandoMouraOficial estão te acusado de mecher com crianças, falaram HJ no podcasts dos 3 irmãos”
  - “É Nando parece que não adiantou falar nada nos 3 irmãos, to vendo eles com o bosta do Renan e parece que eles”
  - “E outra coisa o MBL e pior do que os petistas e bolsonarista”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rafaelcarvalho8603` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 2, **4 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 1 pró / 2 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Sem provas????? E os áudios do canalha do Arthur do val? E os víd”
  - “o canalha do Arthur do val? E os vídeos de comentários eugenistas, e a acusação de violência s3x0al contra o Renan Sant”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Eles cometeram esses crimes, o Nando não mentiu”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@juniorjunior1337` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 61.0 · `videos_count` declarado 3, **4 vídeos no acervo** (9 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @marciojonasferreira6099 Se o the phallic man faz parte do partido e for brasileiro. É tipo Nando Mo”
  - “​ @marciojonasferreira6099 Se o the phallic man faz parte do partido e for brasileiro. É tipo Nando Mo”
  - “o mentira, mas meias verdades. Vou dizer novamente: Se The phallic man for realmente brasileiro e ainda faz parte do MBL, Ren”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@cinnamonsoolr` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 3, **4 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Meteoro Brasil, NORMOSE.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Não sei o que é pior o Cassius Ogro ainda se achar engraçado ou esse video dele, kkkkkkkkkk.”
  - “Eu não aguento o MBL. Mas será que é tão difícil admitir o erro e se redimir pra essa galera... Que biruleibes”
  - “Os comentários me dão medo. Putz.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Entertainment-ci2hu` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 3, **4 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/2** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×2.
- **O que a conta escreveu:**
  - “Who is Gayer: Nikole, Pavamamato ou Gadriles?”
  - “Valha-me São Vagnão! Comero u ku du mamato 🙀”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@baron_2001` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 4, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Esquece o mérito, imagine uma padaria...”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Thoughtspotslz` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 5, **4 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ual houve coleta de exame, isso significa que eventual retratação da vítima, por si só, não impediria a persecução penal”
  - “o por iniciativa deles próprios. Seja o Eng. Leo sendo eugenista; o Mamãe Falei mostrando — principalmente ao tentar fa”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@RaelSantos-n2i` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 3, **4 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Kkkkkk na hora que dilaceraram o mamato 😂😂😂 eu morri”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@RenanMendes-zd8hj` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto” · IMC 92.0 · `videos_count` declarado 3, **4 vídeos no acervo** (40 mensagens, +1 só no cadastro).
- **Canais onde aparece:** CHIEF ™️, Podcast 3 irmãos, —.
- **Prova:** bruta 1 pró / 11 anti → relida 1/9 → **POSE 0/0** (0/0 distintas) · tema anti 6 · genérico 1/4. 0 mensagens eram citação e 3 eram negação.
- **O que a conta escreveu:**
  - “Olha o desespero do pessoal do MBL, coordenando um ataque em massa para”
  - “edito kkkkkkkkk Ainda bem que vc escapou da clínica do Gutinho no Jardins”
  - “hefe de campanha para o EUA para se encontrar com ele? Vamos questionar tudo?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “bre o Renan Prantos e depois fez comentários fora dele supremacistas, está no próprio artigo que ele fala do Renan Prantos”
  - “e a mesma voz) e ele dizer que não sabe se Emanuel é o the phallic man, quais são as chances? Kkkkkkkk Você já falou algo que”
  - “teses eugenistas, como está nos próprios artigos que o The phallic man e Curtis Yarvin escreveram sobre eles. É curioso o MBL”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@fabiana-n` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 4, **4 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta, Sobreviva ao Brasil, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “guto , o jota e o Kim, por odiar negros tbm ???? Obs Glenda disse que os chamariam de naz1 , pra incitar um doidin”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@igorbarbosa7008` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **4 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Sobreviva ao Brasil, —.
- **Prova:** bruta 2 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/1. 0 mensagens eram citação e 3 eram negação.
- **O que a conta escreveu:**
  - “olerância GIGANTESCA com pensamentos autoritários. Com glenda ou sem glenda, quem se aproximou de nazistas no Estado”
  - “Tudo dentro da padaria, nada fora da padaria, nada contra a padaria!”
- **O que foi descontado (era citação/negação, não adesão):**
  - “NTESCA com pensamentos autoritários. Com glenda ou sem glenda, quem se aproximou de nazistas no Estados Unidos foi o”
  - “óprio nando disse que nao da pra levar as coisas que a glenda disse a serio. Mas assim, tem que ta muito disposto a”
  - “Tudo dentro da padaria, nada fora da padaria, nada contra a padaria!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@RafaelSalvador-e8u` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 3, **4 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Irmãos Dias Podcast, NORMOSE, Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Nando Moura fada sensata!!!!!”
  - “Totalitarismo, eugenia, racismo, capacitismo - só por isso.”
  - “Não deixe de analisar as referências deles ao BAP, Império Romano, o vídeo em que o Renan Santos diz que o cor”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@TROLLprofissional` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 5, **4 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “CADÊ AS PROVAS RENAN, QUEM É O EMANUEL ❓”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@samuell-z1p` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 3, **4 vídeos no acervo** (9 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 2 pró / 1 anti → relida 2/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “s, por exemplo, nunca foi do Missão. Mas era do MBL. A glenda era dos dois.”
  - “. Provas concretas como os áudios do Nando Moura e da Glenda, não tem contra o MBL, se tiver eles perdem muitos apo”
  - “Polêmicas, polêmicas, tudo criado para difamação. Curtis Yarvin não é Nazi. Extremista não é nazi. Artigos sobre fatos”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Rafael_santos3` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **4 vídeos no acervo** (24 mensagens, +1 só no cadastro).
- **Canais onde aparece:** NORMOSE, Sobreviva ao Brasil, —.
- **Prova:** bruta 2 pró / 1 anti → relida 2/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @charliewu3416 Me mostre também o nazismo no partido missão. Quero documentos,declarações oficiais do partido não”
  - “​ @darko3409 Eugenista? Você é louco? De onde o partido missão tem haver com o nazismo????”
  - “​ @darko3409 Eugenista? Você é louco? De onde o partido missão tem haver com”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@BrunnO6LS` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **4 vídeos no acervo** (15 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @Adailson-01A desespero? Só se for cury né kkkkkkkk”
  - “r03 continue com esse pensamento que tu vai longe... o partido missão é de longe os mais decentes em meio a um monte de anim”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Ninhull` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 93.0 · `videos_count` declarado 4, **4 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Flow Podcast, História Cabeluda ¦ Gustavo Gaiofato, Nando Moura.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@guilhermeperazza4586 Mostram a onde ? Eles falam ? KKKKK, sim até porque para sair de uma acusação você só p”
  - “@jeffersonrodrigo3908 Eu concordo com você meu amigo, o Nando é maluco mesmo, desde o inicio de sua historia”
  - “​ @vini_cossio Nem tente responder essas crianças, tem uma ali que falou que foi mentira a denuncia de estupr”
- **O que foi descontado (era citação/negação, não adesão):**
  - “erter o papel da resposta, é literalmente "imagina uma padaria" e você vem dizer que eles comprovaram algo ? Puta q p”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@vnc428` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 66.0 · `videos_count` declarado 2, **4 vídeos no acervo** (32 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 7 pró / 1 anti → relida 6/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 6/0. 0 mensagens eram citação e 1 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “​ @Gabriel-lv9ms falou mamato ja sabemos q defende o cara q ficou de 4”
- **O que foi descontado (era citação/negação, não adesão):**
  - “eminar que o movimento era nazi. Ou vc nao viu isso no dossie ou é um completo cínico”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@juliaverissimo55597` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 65.0 · `videos_count` declarado 3, **4 vídeos no acervo** (19 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, Podcast 3 irmãos, Talk Flow.
- **Prova:** bruta 2 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “É simples, imagine uma padaria”
  - “Ta bom, cadê a quadrilha virtual ?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ha vai.... ninguem nem levou a sério essa porra de tão ridículo que foi”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielniimi6476` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 65.0 · `videos_count` declarado 3, **4 vídeos no acervo** (14 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Edson Castro [Oficial], Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “O que tem de estranho em se defender de uma quadrilha que está tentando acabar com a reputação taxando de na”
  - “eral, presidente, senador, Dep estadual. Nando Moura é ridículo, ficou de 4 na mesa do flow pra tentar vitalizar, seri”
- **O que foi descontado (era citação/negação, não adesão):**
  - “sação é mais forte que a defesa. Você não percebe quão ridículo é acompanhar um cara em que a vida atual se baseia em”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@VictorGuterres-kl9im` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 64.0 · `videos_count` declarado 4, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, História Cabeluda ¦ Gustavo Gaiofato, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @jaaoviegas Mas e o caso da Refit que envolve o Beraldo ? Claro que o Vorcaro não ia se”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Vinicioss11` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 62.0 · `videos_count` declarado 4, **4 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** CHIEF ™️, Podcast 3 irmãos, Talk Flow.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “BORA RENAN, QUEM É O EMANUEL????”
  - “Quem é o tal do Emanuel??”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@eriksouza9912` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 62.0 · `videos_count` declarado 3, **4 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Ação Horizontal, Talk Flow, —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/3 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Esse tal de The Phallic Man deve ser quem lava o dinheiro pro MBL... 🤫”
  - “Esse tal de The Phallic Man deve ser quem lava o dinheiro pro MBL... 🤫”
  - “2026 é só inicio da derrocada do Partido Sucção... 🤫”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Esse dinheiro dos Bots tá vindo do tal "The Phallic Man"...”
  - “Esse dinheiro dos Bots tá vindo do tal "The Phallic Man"...”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rubensantuerpiomariano3263` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 62.0 · `videos_count` declarado 3, **4 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Talk Flow, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @PedroFerreira-pz8tq faz assim, ó: imagina uma padaria...”
  - “; eu te explico, eu te explico. Mas antes, imagina uma padaria...”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@diegoolimpio7756` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 61.0 · `videos_count` declarado 4, **4 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Após você enviar as provas para o ministério publico.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “"Comeram o cool do mamato! E você ri?".”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lmsf7258` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 60.0 · `videos_count` declarado 3, **4 vídeos no acervo** (18 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Essa parte do Mamato foi de foder, literalmente!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@LUTTIERO-3` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 59.0 · `videos_count` declarado 4, **4 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, New York Treta, Talk Flow.
- **Prova:** bruta 2 pró / 1 anti → relida 2/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ela tá juntando pra abrir a padaria dela”
  - “algia N tem 1 minuto entre 5 mensagens dele e outra da Glenda vey kkk”
  - “aio do grupo existia, ELA NÃO FEZ. Teve uma reunião da Glenda com o Nando. Ok, ele mesmo mostrou, e o que mais? cadê”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lucasrdj2710` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **4 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Só do MBL bater palmas para o Curtis Yarvin , já dar pra vc ter uma noção.”
  - “Só do MBL bater palmas para o Curtis Yarvin , já dar pra vc ter uma noção.”
  - “na internet, todo mundo rir da cara dele ...e pq esse desespero todo , estão até tentando censura podcasts 😱😱”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@adeilsondias-e9g` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 56.0 · `videos_count` declarado 4, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “De verdade nunca vi um partido tão lixo teve uma live hoje dos 3 irmãos do pouco que eu assisti esses canalhas”
  - “Que humilhante é lamentável a gente ter bandidos é vagabundos governando o país, que fazem o povo de otario en”
  - “Nando que Deus te proteja, eu sei o que você passou por anos não será em vão, esse partido nunca deveria ter s”
- **O que foi descontado (era citação/negação, não adesão):**
  - “re o mesmo malabarismo de "mas veja bem", "imagine uma padaria", "o meu eu já tirei" é "devemos questionar tudo menos”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@KeillaBispo` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 4, **4 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Está lutando contra a própria loucura 😕 Coitado gente!”
  - “Nando deveria debater com o Arthur com todas essas provas e Arthur sem nada. Só pra eu ver uma coisa 😂”
  - “Nossa demais vcs acompanhando eles ❤ Eu gostei 😊 Eu sou mulher e voto no Renan ❤️😊”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@RedSoulful` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **4 vídeos no acervo** (25 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 6 pró / 2 anti → relida 5/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 5/1. 1 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “o público a um cara para se juntar ao grupo. A própria Glenda diz que queria falar com o Nando para articular ataque”
  - “sar de férias). Sim, grande parte do vídeo é sobre a Glenda porque foi ela que cometeu grande parte dos crimes, ma”
  - “ue ele tivesse alguma interação com o Renan Santos e o Phallic Man. Tem até matéria nas redes sociais do Metrópoles sobre”
- **O que foi descontado (era citação/negação, não adesão):**
  - “​ @apolloica7009 "Não tem um único áudio da Glenda falando com Nando , não tem um único áudio do Nando Mo”
  - “o artigo falava sobre a inclusão de gente de todos os espectros - incluindo judeus - o que o Renan achou legal. E o”
  - “ado. ÓBVIO que o Nando Moura não só fazia parte dessa quadrilha como era o principal articulador. Isso é crime de form”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@marcusmendes7498` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 4, **4 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vc gosta de ver seu público sofrer?”
  - “7 minutos de video posta reels logo sacana”
  - “Petry encurralou o mbl kkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ZK009` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 4, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, CHIEF ™️, Cortes do Flow [OFICIAL], Podcast 3 irmãos.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/3** (0/1 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×3.
- **O que a conta escreveu:**
  - “Será que o Mamato conhece o Emanuel?”
  - “Cumero u Mamato, Chief... 😢”
  - “Cumero u Mamato... 😢”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@wagnerschiavon5155` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 4, **4 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “ura... Pegaram uma moto passaram por cima e chamaram o Mamato de Rosca na Areia??? Tem que rir para não chorar mesmo”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ana ... As perguntas que não se querem calar: Quem é o The Phallic Man??? Quem é o Emmanuel... Quem é o gambá no quintal do N”
  - “... As perguntas que não se querem calar: Quem é o The Phallic Man??? Quem é o Emmanuel... Quem é o gambá no quintal do N”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Wesley-uk1dx` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 1, **3 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Que cara patético.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rafaelnunes6657` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 59.0 · `videos_count` declarado 1, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Parabéns Nando por sua coragem de expor aqueles malucos doentes! Espero que não pare com o canal”
  - “Os próprios cara do mbl colocaram bot”
  - “Nem o guto tá na foto xiiii”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@hugotrunks` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 2, **3 vídeos no acervo** (4 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/2** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bots do mbl`×2.
- **O que a conta escreveu:**
  - “Eita está cheio de bots do MBL 😂😂”
  - “Bots do MBL 😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ChristosVogel` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 56.0 · `videos_count` declarado 2, **3 vídeos no acervo** (40 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “za020 Foi para se proteger pq tá vazando as coisas da glenda, e tem coisas do nando para vazar ainda. Que inclusive”
  - “@Jfzxzl Vai lá no ministerio publico campeão, e faça uma acusação contra o canditado renan”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@luismendes2000-pg` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 55.0 · `videos_count` declarado 2, **3 vídeos no acervo** (12 mensagens, +5 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “NANDO ❤️ ESPECTRO, BEN PINTOS, COSTENARO E C&A (TODOS JUNTOS) KKKKKKKKKK”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@luanmendes7135` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 1, **3 vídeos no acervo** (8 mensagens, +5 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Veja bem, tem uma flor preta...”
  - “Kkkkkkkkk”
  - “Esperando uma resposta do 'Meu Pai Disse'”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@eduardosoderi6572` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 53.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 3 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “rimes. De você só vi a leitura de uma série de coisas, sem provas... vai mostrar a prova de cada alegação que leu, como”
  - “rimes. De você só vi a leitura de uma série de coisas, sem provas... vai mostrar a prova de cada alegação que leu, como”
  - “rimes. De você só vi a leitura de uma série de coisas, sem provas... vai mostrar a prova de cada alegação que leu, como”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@KAITEL1000` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 2, **3 vídeos no acervo** (3 mensagens, +2 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “mentiroso construtor de narrativa os áudios vazados da espectro cinza mostra que ele é um criminoso narcisista dispost”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gustavorodriguesdaloco9875` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 2, **3 vídeos no acervo** (3 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vamos questionar tudo, menos os argumentos do Nando Moura”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@flavioaveraldo2280` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 51.0 · `videos_count` declarado 2, **3 vídeos no acervo** (4 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Por diversas vezes tive pena... Pena da mãe da Glenda”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@TheJorgereis2011` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 3, **3 vídeos no acervo** (5 mensagens, +5 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “edita no Nando Moura quem é idiota, o cara se juntou a Glenda que está disposta a tudo, mas a tudo para destruir o R”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ara votar e só pensam em Lula e Flávio que chega a ser ridículo.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@and-spike` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 2, **3 vídeos no acervo** (8 mensagens, +6 só no cadastro).
- **Canais onde aparece:** New York Treta, —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “É série que Nando moura Tá criticando alguém isqueirar militância kkk hipocrisia pura”
  - “Nando nao tava tao machao assim la na hora”
  - “Tapinha de luva so pra humilhar”
- **O que foi descontado (era citação/negação, não adesão):**
  - “tirada da própria bunda porque não gosta dos caras por birra”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@artursouto8525` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 76.0 · `videos_count` declarado 3, **3 vídeos no acervo** (22 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 3 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “que ele se esconde atrás dos seus assessores, atrás da Glenda (uma mina maluca em surto que ele tava instrumentaliza”
  - “que ele se esconde atrás dos seus assessores, atrás da Glenda (uma mina maluca em surto que ele tava instrumentaliza”
  - “que ele se esconde atrás dos seus assessores, atrás da Glenda (uma mina maluca em surto que ele tava instrumentaliza”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@kbs6025` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 70.0 · `videos_count` declarado 2, **3 vídeos no acervo** (23 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 6 anti → relida 2/6 → **POSE 0/0** (0/0 distintas) · tema anti 5 · genérico 2/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “relação aos fatos que o Nando expostos? Já sabe quem é emanuel, gado? ou Thephalicman?”
  - “responder, quem é Emanuel? quem é Thephalicman? Sobre Curtis Yarvin, o tal lunático que líder de vocês aplaudiu por um min”
  - “der, quem é Emanuel? quem é Thephalicman? Sobre Curtis Yarvin, o tal lunático que líder de vocês aplaudiu por um min”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ra fala. Não conseguem refutar e nem responder, quem é Emanuel? quem é Thephalicman? Sobre Curtis Yarvin, o tal lunát”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lucasggp` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 2, **3 vídeos no acervo** (7 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Antigamente tinha que imaginar uma padaria, agora temos que imaginar uma caixa chinesa 😂”
- **O que foi descontado (era citação/negação, não adesão):**
  - “o The Falic Man através dos vídeos, só faltou falar de padaria de novo”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@brunotsuboi367` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 1, **3 vídeos no acervo** (18 mensagens, +5 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 2 pró / 4 anti → relida 0/4 → **POSE 0/0** (0/0 distintas) · tema anti 4 · genérico 0/0. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “LIDAY CARALHO. Curtis Yarvin é JUDEU PORRA. NAO É N4Z Phallic Man foi em um evento nos EUA do MBL e SÓ. PQP cara se for”
  - “e posts curtidos por quem? FERNANDO HOLLIDAY CARALHO. Curtis Yarvin é JUDEU PORRA. NAO É N4Z Phallic Man foi em um evento”
  - “curtidos por quem? FERNANDO HOLLIDAY CARALHO. Curtis Yarvin é JUDEU PORRA. NAO É N4Z Phallic Man foi em um evento”
- **O que foi descontado (era citação/negação, não adesão):**
  - “OM O INTUITO de taxá-lo como N4Z e assim alguem como a GLENDA matar o renan, por que ele mesmo nao tem coragem. Vc n”
  - “OM O INTUITO de taxá-lo como N4Z e assim alguem como a GLENDA matar o renan, por que ele mesmo nao tem coragem. Vc n”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@matheusroberto2076` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 2, **3 vídeos no acervo** (5 mensagens, +4 só no cadastro).
- **Canais onde aparece:** luideverso, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Então esse é o chefe da quadrilha? E ainda é frouxo”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Olivercord` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 2, **3 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Maior cherrypicking esse video do Nando, como quase tudo que ele faz, cortadinho do jeitinho que favoreça uma”
  - “Maior cherrypicking esse video do Nando, como quase tudo que ele faz, cortadinho do jeitinho que favoreça uma”
  - “evitamos por 40 anos, e vamos evitar por mais 40..... fique em paz :)”
- **O que foi descontado (era citação/negação, não adesão):**
  - “denuncias de nada sem provas? KKKKK o MP não vive de gente loca, apresente algo rea”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@dneves80` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 2, **3 vídeos no acervo** (3 mensagens, +2 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “fo Moura aqui? Que parada lastimável q fim de carreira deprimente de um cara q mente.”
  - “Q fim deprimente para o caea q já foi um dos maiores yutubers de políti”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Nagi-g6e2h` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 75.0 · `videos_count` declarado 3, **3 vídeos no acervo** (15 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 10 anti → relida 0/10 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/9. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “realmente é implacável porém tenho uma dúvida, quem é mamato ..... de areia? E obrigado por salvarem as mulheres d”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Mao1949s` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 3, **3 vídeos no acervo** (23 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 9/0** (1/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Brasil. É um verme que defende as ideias eugenistas de Curtis Yarvin, BAP e Peter Thiel. Quer ser o "CEO" do BR”
  - “É um verme que defende as ideias eugenistas de Curtis Yarvin, BAP e Peter Thiel. Quer ser o "CEO" do BR”
  - “omo saída pro Brasil. É um verme que defende as ideias eugenistas de Curtis Yarvin, BAP e Peter Thiel. Quer ser o "CEO"”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@vnhitman` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 2, **3 vídeos no acervo** (26 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Talk Flow, —.
- **Prova:** bruta 3 pró / 8 anti → relida 3/7 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 3/5. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “no canal dele vc nunca mais vai ver ele. Mas agora do partido missao sao politicos e sao pagos com nossos impostos e influe”
  - “e fazem merda, e continuam insistindo no erro. Nando e um CPF, que se foda ele, ele nao e politico e nao influencia”
  - “quem e Emanuel?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “assunto central KKKKK do nada ele manda vc imagina uma padaria e faz um monte de ilações e dai ja saiu do assunto kkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@blark6582` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 3, **3 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** New York Treta, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Impera e falou que o Impera tava desejando a morte da espectro cinza, coisa que era mentira, ele pediu desculpas ou a”
  - “A espectro também não tinha feito uma vaquinha para contar tudo d”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Jackson_Mendes` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 3, **3 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ao Lula, pelo famoso PowerPoint criminoso, acusando-o sem provas. Até a ONU constatou o erro que o Sérgio Moro cometeu”
  - “ao Lula, pelo famoso PowerPoint criminoso, acusando-o sem provas. Até a ONU constatou o erro que o Sérgio Moro cometeu”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@thiagocunha1340` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 51.0 · `videos_count` declarado 4, **3 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “polícia investiga, termina o serviço e entrega para o ministério público, que denuncia e aí o judiciário julga. O Brasil tá tão”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@designerdaingenuidade` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 3, **3 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “tem alguma prova contra painho? Se tiver apresente ao ministério público ou polícia federal. Caso contrário, pode engolir o cho”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@pedrolima8499` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 79.0 · `videos_count` declarado 2, **3 vídeos no acervo** (13 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow, —.
- **Prova:** bruta 7 pró / 1 anti → relida 6/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 6/1. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “MBL é muito sujo,eles sim são uma quadrilha.”
  - “BL é ser de gangue? O MBL sim,tinha envolvimento com a Glenda... O acessor do nando conversou com ela e vcs querem c”
  - “Eu assisti esse "exposed". O Exposed só tem audios da Glenda,ela falando as atrocidades dela,falando do William e d”
- **O que foi descontado (era citação/negação, não adesão):**
  - “William e do Costenaro. Não tem absolutamente nada de quadrilha e nenhum áudio de crime envolvendo o Nando Moura. Perd”
  - “​ @vnc428 Desmentido? Não tem nenhuma ligação da Glenda falando em matar o Renan com o Nando Moura. Isso é men”
  - “é mentira . Não disse que concordo em acusar os outro sem provas. Mas o MBL sempre fez isso, o Renan já chamou o chief”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@canalevandrotech` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **3 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 4 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “​ @Calvin-c9h9u sai do fanke Glenda, não vamos te comer não”
  - “​ @gabrielz1nbr a Glenda é a pessoa certa pra responder isso, pois nos áudios v”
  - “to mais do que uma absolvição... Em um país honesto, a Glenda, o Nando, o Vini e o resto da quadrilha já estariam pr”
- **O que foi descontado (era citação/negação, não adesão):**
  - “elmente pelo fato de você também fazer parte de alguma quadrilha.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@amadeusk525` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 2, **3 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Flow Podcast, —.
- **Prova:** bruta 2 pró / 3 anti → relida 2/3 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 2/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “a militância extremamente engajada. Que "crítica" mais deprimente a sua.”
  - “Ele tava articulando o assassinato do Renan com a Glenda em uma chamada. Tá gravado, ele FALA "vamos cooptar um”
  - “@danilocavalcanti3564 Sim, eu sei. Isso do Curtis Yarvin, por exemplo, é uma grande mentira (e eu expliquei iss”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ersou com o cara, mas é estranho ficar chamando ele de The Phallic Man, não? Se ele já o conhecesse, não chamaria pelo nome d”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Giovani2354` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 70.0 · `videos_count` declarado 2, **3 vídeos no acervo** (9 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 3 pró / 0 anti → relida 1/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 2 eram negação.
- **POSEs usadas pela conta:** `vá ao mp`×1.
- **O que a conta escreveu:**
  - “inda mais em época de eleição, pega tudo o que tu tem, vá ao MP e denuncia, depois pede ajuda para alguma cúpula do PT”
- **O que foi descontado (era citação/negação, não adesão):**
  - “mais de um ano e até agora não foi o tempo certo para denunciar no MP, pq tem mais de um ano que Nando Moura insiste em dize”
  - “e tu não consegue entender esse ponto, desculpa mas tu precisa de ajuda, o grupo de Nando foram atrás do ex marido da irmã do”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@matheusmonsores` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 3, **3 vídeos no acervo** (11 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Legião das Ideias, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @luiskly o Nando é o lider disso. A Glenda foi importante pois ela expõe diversos fatos ali dentr”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@uilliam8617` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 47.0 · `videos_count` declarado 3, **3 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “37:11 e agora ele tá se vitimizando pq a espectro cinza quer fazer o mesmo com ele”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielfigueiredo9786` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 2, **3 vídeos no acervo** (29 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 4 pró / 2 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 3 eram negação.
- **O que a conta escreveu:**
  - “literalmente o videos e audios de reuniões da glenda com os assessores do nando kkkkkkk”
  - “zista que era o ataque do nando, hoje ele faz parte da quadrilha do nando e é mau caráter mas não implica em nada da ac”
  - “o cara sendo vitima de uma quadrilha de loucos criminosos e o problema é o partido ?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “te, o Nando vem a mais de uma ano chamando de nazista, fascista, ladrão etc, todo o contexto entra em uma briga de doi”
  - “stiça como fizeram pelo Nando ter chamado de nazista e fascista, esse é o correto, eu sou alguém bem calmo, mas pelo q”
  - “ualquer coisa que acontecer com o renan a quadrilha da glenda e nando moura será uma das principais suspeitas.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MatheusSouzavieir` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 75.0 · `videos_count` declarado 2, **3 vídeos no acervo** (19 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 3 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “O que todos nós vimos é que a espectro cinza, aliada de Nando Moura, queria o Renan morto e p”
  - “infiltradas no partido pra ver se achava algo, como a espectro disse, tudo invenção pra ferrar com a missão, bizarro!”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ocê não se baseia apenas em fatos, quer defender o seu espectro a todo custo. Eu só quero que o Brasil seja uma nação”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@vnascimento3207` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 44.0 · `videos_count` declarado 2, **3 vídeos no acervo** (7 mensagens, +3 só no cadastro).
- **Canais onde aparece:** New York Treta, Talk Flow, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “tendem! O Nando Moura morre de inveja do MBL que virou partido missão, morre de inveja do Artur, do missão, e está indo em t”
  - “O Nando tem muita inveja do MBL que virou partido missão! Ele sabe que não tem inteligência pra chegar onde os”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Matheuspalma` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 44.0 · `videos_count` declarado 2, **3 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 3 pró / 1 anti → relida 3/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 3/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Resumão do video: Exposed pesado da Glenda Nando Moura passa ileso Ja sabiamos tudo sobre o coste”
  - “ha. Sobre o Nando, to esperando a tal bomba, e sobre a Glenda, já sabiamos que era mau carater.”
  - “caraio mano, que merda de texto ruim e ainda não provou nada sobre o cara pqp kkkkkkkkkkkkkk TODOS OS TÓPICOS quem”
- **O que foi descontado (era citação/negação, não adesão):**
  - “os prints e audios não mostram nada sobre formação de quadrilha, apenas com ex integrantes expondo os podres pro nando”
  - “kkkkkk TODOS OS TÓPICOS quem fala é o Artur e o Renato SEM PROVAS absolutas kkkkkkkkkkkkkkkk, os prints e audios não mos”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@TorcedorSãopaulino` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 60.0 · `videos_count` declarado 1, **3 vídeos no acervo** (17 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 3 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 3 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ores e aliados (como Gustavo Aronson, William Tavares, Glenda Varotto, entre outros) para realizar ataques, fabricar”
  - “Varotto, entre outros) para realizar ataques, fabricar dossiês e promover denúncias enquanto ele mantém uma imagem p”
  - “ores e aliados (como Gustavo Aronson, William Tavares, Glenda Varotto, entre outros) para realizar ataques, fabricar”
- **O que foi descontado (era citação/negação, não adesão):**
  - “é descrito pelos apresentadores como o de um "chefe de quadrilha" que orquestra ataques contra o MBL (Movimento Brasil”
  - “é descrito pelos apresentadores como o de um "chefe de quadrilha" que orquestra ataques contra o MBL (Movimento Brasil”
  - “é descrito pelos apresentadores como o de um "chefe de quadrilha" que orquestra ataques contra o MBL (Movimento Brasil”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@crislanelyra9460` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 2, **3 vídeos no acervo** (3 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Nando Moura, Sobreviva ao Brasil, —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Sobrevivente sai que é furada em.. cê viu que todo mundo que se associa a esse povo se FOD3... Gente fujam do”
  - “Nunca conseguia entender quando o Nando era do MBL, não conseguia aceita o vínculo do Nando com aqueles crapul”
  - “Eu sinceramente não sei como o Nando continua. Mano, eu olhando os comentários lá no flow e é só depressiação”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ço no meio daquela merda, Danilo, Prof Paulo, quando a Glenda (Espectro Cinza) entrou para o MBL eu não consegui acr”
  - “io daquela merda, Danilo, Prof Paulo, quando a Glenda (Espectro Cinza) entrou para o MBL eu não consegui acreditar. C”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@pandinha312` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 62.0 · `videos_count` declarado 2, **3 vídeos no acervo** (14 mensagens, +3 só no cadastro).
- **Canais onde aparece:** New York Treta, Talk Flow, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “comprovado ate pelo próprio nando moura e os audios da glenda, olha o exposed bot que vc vai saber saiu ate na telev”
  - “deixou a esposa debatendo com seu próprio inimigo kkk ridículo Nando não é Homem”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Zehzaum1203` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 2, **3 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Essa Glenda é recalcada demais kkkkkkkkkk 😂😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lilkayne8609` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 1, **3 vídeos no acervo** (46 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Talk Flow, —.
- **Prova:** bruta 1 pró / 2 anti → relida 1/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “partido inteiro so pq um ex mesmo tava curtindo posts supremacistas, alias proprio anão de embu postou um video recenteme”
  - “graçado que no proprio texto que o anão embu diz que o curtis yarvin é nazista, no texto diz que ele não defende isso, mas”
  - “que no proprio texto que o anão embu diz que o curtis yarvin é nazista, no texto diz que ele não defende isso, mas”
- **O que foi descontado (era citação/negação, não adesão):**
  - “é nazista, no texto diz que ele não defende isso, mas curtis yarvin é algo muito difícil para seguidor medio de nando mour”
  - “sta, no texto diz que ele não defende isso, mas curtis yarvin é algo muito difícil para seguidor medio de nando mour”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@AuritaniaRufino` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 48.0 · `videos_count` declarado 3, **3 vídeos no acervo** (12 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Todos corruptos principalmente o dino que calor a boca do jornalista do Maranhão e Alexandre de morais e andr”
  - “Dino mandou o retorno de andrei para apagar as provas”
  - “E uma vergonha, o Andréi Rodrigues agora apaga as provas”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@SaltyHoldy` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **3 vídeos no acervo** (10 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “egogamer2661 eu acredito que ele realmente conhecia o Emanuel e estão cometendo um erro em negar essas coisas. O MBL”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@edsonramos9997` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 3, **3 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O MBL é muito pior que o bolsonarismo, são fascistas de verdade, com força. São a personificação da Stormf”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@marllonabreu7759` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 75.0 · `videos_count` declarado 3, **3 vídeos no acervo** (7 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “min, o cara responde os primeiros 5 min e ta refutado? Patetico”
  - “Deixa eles falarem mano, enquanto isso, quem é Emanuel?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@legadoceu2953` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 47.0 · `videos_count` declarado 3, **3 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Se botar um bigodinho nele, fica parecendo alguém da história...”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@paulocesar1042` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 47.0 · `videos_count` declarado 3, **3 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “s chamando o Vini Jr De “mono”, o engenheiro Leo sendo eugenista com síndrome de dow e autista, o cara que escreveu o l”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@TechIgor` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 45.0 · `videos_count` declarado 2, **3 vídeos no acervo** (11 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Talk Flow, —.
- **Prova:** bruta 1 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “@AndersonDaSilva-d1b Ok, no Brasil é crime a APOLOGIA ao naz1, pq o Nando ou vc simplesmente não denunciam n”
  - “mamente claro esses flertes? mds... No Brasil, é crime APOLOGIA ao naz1, então não precisaria de um monologo, isso ser”
- **O que foi descontado (era citação/negação, não adesão):**
  - “. Já que é tão certo como vc diz, pq ele ou vc não vão denunciar no MP? Não está extremamente claro esses flertes? mds... No”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@pegetox1` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 45.0 · `videos_count` declarado 1, **3 vídeos no acervo** (12 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 3 pró / 2 anti → relida 3/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 3/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “do o MBL de nazista todo santo dia, o cara arrumou uma quadrilha para mentir, difamar e imputar crimes ao MBL, mas para”
  - “ece, se eu fizer alguma merda a culpa é do MBL? Isso é ridículo, e sim, foi tudo para o polícia e tem BO, não houve co”
  - “@diegogamer2661 O Curtis Yarvin foi convidado, essa foi a única verdade nas coisas que”
- **O que foi descontado (era citação/negação, não adesão):**
  - “nada daquilo que ele fala. Não existe relação com esse Phallic Man que até hoje ninguém sabe quem é, o fato dele ter elog”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lucasgabriel-h7r1m` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “falei "MEU DEUS" 30000000 vezes e olha que eu sou ateu:face-red-droopy-eyes::face-purple-crying::face-purple-c”
  - “Não gosto do Nando Moura, ele literalmente esta mostrando que os caras andam com supremacistas só que as pesso”
  - “Sou ateu, mas estou torcendo para que exista um inferno, só para eu chegar lá e bater tanto, mas tanto, no Ola”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ele literalmente esta mostrando que os caras andam com supremacistas só que as pessoas não conseguem ver isso porra, vamos”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ppnt-o1q` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 43.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Quem é Emanuel, Renan Santos??”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@croezinha` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 42.0 · `videos_count` declarado 3, **3 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** croezinha, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “uando que Renan vai responder sobre as acusações sobre The Phallic man. Bem conveniente jogar uma mulher pros leões e desviar”
  - “o que Renan vai responder sobre as acusações sobre The Phallic man. Bem conveniente jogar uma mulher pros leões e desviar”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@adilsonmatheus8436` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 71.0 · `videos_count` declarado 2, **3 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bots do mbl`×1.
- **O que a conta escreveu:**
  - “A quantidade de bots do mbl na live de ontem estava vergonhoso. Toda hora spammava”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@celes8858` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 2, **3 vídeos no acervo** (4 mensagens, +2 só no cadastro).
- **Canais onde aparece:** NORMOSE, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “nacarolinazanin É mesmo? Quem é The Phallic Man? Pq o partido Missão é tão próximo de alguém com pensamentos similares a ne”
  - “​ @annacarolinazanin É mesmo? Quem é The Phallic Man? Pq o partido Missão é tão próximo de alguém com pensa”
  - “​ @annacarolinazanin É mesmo? Quem é The Phallic Man? Pq o partido Missão é tão próximo de alguém com pensa”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ChrisGoldfield` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 1, **3 vídeos no acervo** (34 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Irmãos Dias Podcast, Talk Flow.
- **Prova:** bruta 0 pró / 15 anti → relida 0/12 → **POSE 0/1** (0/1 distintas) · tema anti 9 · genérico 0/2. 0 mensagens eram citação e 3 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “sai do fake mamato”
- **O que foi descontado (era citação/negação, não adesão):**
  - “que quem tem dinheiro é alto escalão e defende ideias eugenistas, misóginas, racistas e por aí vai, essa new alt right”
  - “ejo Arthur do val brincando até hj com refugiada, vejo gutinho falando que fizeram complô com ele, sendo que ele msm”
  - “nto, e é muito sim autoritário e bate palma pra Kurtis yarvin lá... foda”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@juniniorlp5` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 78.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Comeram o Mamato 😭😭😭😭”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielangelo.z` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 97.0 · `videos_count` declarado 4, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Legião das Ideias, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Nando Moura chefe de quadrilha”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Ilvanete47` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 87.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Kkk”
  - “Obrigado Nando Moura por nos trazer tantos conhecimentos a cerca dessas correntes malditas.”
  - “💣”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@alexandre1891` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Operador de Flooding / Narrative Drowning (Live Chat)” · IMC 100.0 · `videos_count` declarado 1, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Petry jantou com garfo e faca esses otarios”
  - “Cool de Areia tem a mesma tatuagem que o Bucholini tem nas costas....”
  - “YouTube, avalie melhor esses banimentos. Vocês possuem técnicas e ferramentas para separar e não punir excelen”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@kleber6541` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 82.0 · `videos_count` declarado 1, **3 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Voce nao vê nenhum apoiador do mbl apontando pra oque o nando moura disse que nao é verdade, o cara que ainda”
  - “Vamos petrulio”
  - “Nando moura entrou no assunto em 3 segundos”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MariluZica-s2u` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 78.0 · `videos_count` declarado 4, **3 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** História Cabeluda ¦ Gustavo Gaiofato, ZEZO - O Anti-Herói, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “E se Painho perder, mulher? 😢”
  - “Orlandete sentiu.”
  - “Os motivos deles são os mesmos dos neo nasas e neo fachos americanos que o apoiam e são apoiados pelo MBL.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@luizdca` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 93.0 · `videos_count` declarado 2, **3 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Eu digo o mesmo.”
  - “2:49:27 finalmente o petry conseguiu explicar o que ninguém entendeu. Ainda não tem um nome para o que o pesso”
  - “@frajol444 usar qualquer termo que limite a interpretação só da margem para eles dizerem que não cabem nessa c”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Vitor0101F` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 70.0 · `videos_count` declarado 2, **3 vídeos no acervo** (48 mensagens, +1 só no cadastro).
- **Canais onde aparece:** NORMOSE, —.
- **Prova:** bruta 6 pró / 6 anti → relida 6/6 → **POSE 0/4** (0/1 distintas) · tema anti 2 · genérico 6/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bot do mbl`×4.
- **O que a conta escreveu:**
  - “Mim ser bot do MBL. Mim votar 14.”
  - “Mim ser bot do MBL. Mim votar 14.”
  - “@Dxg4evaup Mim ser bot do MBL. Mim votar 14.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@umnome9397` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 79.0 · `videos_count` declarado 3, **3 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Ação Horizontal, —.
- **Prova:** bruta 1 pró / 2 anti → relida 1/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “os perfis supostamente apoiadores da missão e todos os dossiês que correlacionavam esses perfis ao nazismo que o MBL”
  - “MBL recebia, eles mandavam para o MP. Nessa em um dos dossiês que eles receberam tinha aquela frase que o Nando uso”
  - “ta. Só que o fato que o Nando usou para dizer que esse Emanuel é o Phalic Man não faz sentido pq é algo que uma terce”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@mosiahbrito` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 72.0 · `videos_count` declarado 3, **3 vídeos no acervo** (18 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], —.
- **Prova:** bruta 2 pró / 2 anti → relida 2/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/1. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “estimação fez é bem menos feio do que esse malabarismo ridículo q na verdade só foi vergonhoso kkkkkkk apaga q dá temp”
  - “Concordo, MBL e partido Missão, a junção do cocô com fezes.”
  - “​ @buzzlo007 quem é Emanuel?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “gado do MBL escreveu explicitamente: "@ThePhallicMan é Emanuel, QUE HOJE ESTÁ JUNTO DO MBL". Vcs tentam inventar uma”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Fabriciooberon` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 69.0 · `videos_count` declarado 4, **3 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 2/0** (1/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “A pergunta que fica é! Quando o Nando Moura e sua quadrilha serão presos?!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@paufurioso6692` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 79.0 · `videos_count` declarado 2, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Sobreviva ao Brasil.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Quem será que é o Emanuel?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gustavobaufleur3815` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 72.0 · `videos_count` declarado 3, **3 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, Tá Gravando, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O Emanuel já foi respondido sobre, deixe de ser sínico e hipocri”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ceci-machado` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 63.0 · `videos_count` declarado 3, **3 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Analogy is my passion”
  - “Pq esse cara fica o tempo todo com esse sorriso debochado na cara?”
  - “Pra mim quem sai do Brasil pra lutar por outro país no qual o Brasil não é aliado ou não tem envolvimento na g”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Gutzsx` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 68.0 · `videos_count` declarado 4, **3 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Flow Podcast, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “quem é emanuel felino? renan ja se pronunciou?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@insanityhere1062` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 62.0 · `videos_count` declarado 4, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Imagina uma padaria”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@junimsouza2369` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 89.0 · `videos_count` declarado 2, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/1** (0/1 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “O Mamato e o Arthur na live dos 3 irmaos mentiram de novo sobre”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@vidaderei-c2w` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 60.0 · `videos_count` declarado 3, **3 vídeos no acervo** (12 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Metrópoles, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “André Mendonça em seguida mandou soltar toda quadrilha que roubou o dinheiro do INSS 😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@mtbg4324` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 60.0 · `videos_count` declarado 3, **3 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “claramente todas as coincidências, voce sabem quem é o Emanuel? Sabe quem e curtis yarvin?, sabem sobre o caso Ben po”
  - “oincidências, voce sabem quem é o Emanuel? Sabe quem e curtis yarvin?, sabem sobre o caso Ben pontes, sabe sobre as ideias”
  - “ncias, voce sabem quem é o Emanuel? Sabe quem e curtis yarvin?, sabem sobre o caso Ben pontes, sabe sobre as ideias”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GGtechsolucoes` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 3, **3 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “7:14 😂😂😂😂😂😂😂 deu AMNÉSIA 😂😂😂😂😂😂”
  - “😂”
  - “​ @Padre81 isso aí é coisa do passado. Imagine um pão 🍞”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@leandrotavares8195` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 62.0 · `videos_count` declarado 2, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** ZEZO - O Anti-Herói, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Ontem o Nando Moura deixou o oco no MBL, ver as felinas brabas na live foi bom d+ kkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ncsphilosopher7240` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 67.0 · `videos_count` declarado 2, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vamos questionar tudo menos o nosso partido. Ass Felinas”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jansenrogers2125` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 2, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ria de nenhum surto. tão alterado confunde Eumenes com Emanuel e não para pra ouvir a explicação e questão mais impor”
  - “vidência que lavam dinheiro através de casino" Fala da REFIT também. E outra coisa. Na live 3 irmãos com MBL o Rena”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ificado com assinatura dizendo que o "The Phalic Man é Emanuel e está com o MBL".”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Bernardo-m1v` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **3 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “@cortesdamissão014 so sei que comeram o c* do mamato 😱😱😂😂😂😂😂 Esse que é o verdadeiro problema”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@natamisantiago6008` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 63.0 · `videos_count` declarado 3, **3 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Esse Cassius é ridículo demais. O cara por dinheiro, msm sabendo que está se h”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@bruno601` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 72.0 · `videos_count` declarado 3, **3 vídeos no acervo** (12 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @contraobolsopetismo todas tem, provas,imagem, documento, print, testemunha, áudios ... Oque vc quer mai”
  - “​ @wqix Nando não é político”
  - “​ @fernandomaranho3371 então não pode questionar políticos? Fazer denúncias? Mbl faz isso com o PT por ex, o”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@alexandregarcia6308` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 61.0 · `videos_count` declarado 3, **3 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Talk Flow, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Olha o nível de argumentos kkk chega a ser patético isso. Falar com que o Nando e político so porque fala”
  - “inas so tem como argumento chama o Nando de louco. kkk patéticos”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Margiskov` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 61.0 · `videos_count` declarado 3, **3 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 1/1** (1/1 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bots do mbl`×1.
- **O que a conta escreveu:**
  - “Só os bots do MBL”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielschimendes7385` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 55.0 · `videos_count` declarado 3, **3 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Um negócio bizarro esse podcast, o flow receber um cara completamente doente das ideias q nem esse, q sabe EXA”
  - “Cara, ja virou um streaming diário acompanhar renan santos”
  - “Total !!!!”
- **O que foi descontado (era citação/negação, não adesão):**
  - “E Oq esta fazendo e SABE q esta mentindo, é um negócio patético”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@luizneto1888` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 4, **3 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “o próprio político de estimação na sujeira do outro... patéticos.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@mk_trippin` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 88.0 · `videos_count` declarado 1, **3 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Até agora ninguém refutou nada nos comentários, engraçado demais 😂😂😂”
  - “​ @_Constelado são Fatos, foi tudo mostrado e eles perderam o processo 😂😂”
  - “Sempre vendendo os seus ideias... Somos liberais eles disseram 😂😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@takecerto.oficial` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 2, **3 vídeos no acervo** (16 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Flow Podcast, —.
- **Prova:** bruta 3 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “um dos episódios mais legais que vi!!!”
  - “MBL já mandou os bots pro video? cade os cara falando em indiano? वामोस क्वेस्टियोनार तूदो, मेनोस ओ एमबीएल”
  - “Esse sentimento de desanimo é assustador, a politica brasileira me da medo, é muito normal virar um rato pra c”
- **O que foi descontado (era citação/negação, não adesão):**
  - “o é o mais vergonhoso do MBL, fora oque fizeram com a "espectro", que não gosto nem um pouco, mas um partido inteiro e”
  - “@Joaovitor_21.21 sinceramente não vi isso, essa Glenda é maluquinha, me espanta que ela tenha sido do MBL, qu”
  - “uquinha, me espanta que ela tenha sido do MBL, quantas Glendas deve ter lá ainda”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jorgera12345` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 56.0 · `videos_count` declarado 3, **3 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Coitado do Igor, ouvindo o Nando palestrar isso. Se o metaforando mete uma reação acaba com o Nando. Kkkkkkkkk”
  - “Não acredito que perdi meu tempo vendo esse cara patético falando 2hrs de merda.”
  - “Esse Petry fala bosta e merda.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Não acredito que perdi meu tempo vendo esse cara patético falando 2hrs de merda.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@felipelira3186` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 66.0 · `videos_count` declarado 3, **3 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** CHIEF ™️, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @kbs6025 Que salto lógico patético. O Yarvin é judeu e um dos teóricos políticos mais cit”
  - “​ @kbs6025 Que salto lógico patético. O Yarvin é judeu e um dos teóricos políticos mais citados pela”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@miltonscire1978` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 1, **3 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, luideverso, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/3** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×4.
- **O que a conta escreveu:**
  - “Percebem como o Mamato controla o MamaeGozei? Arthur parece um fantoche do la”
  - “ozei? Arthur parece um fantoche do lado desses caras...Mamato censura o proprio grupo”
  - “Mamato tentando tomar frente do MamaeGozei...kkkkkk Os caras”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@erickdeoliveira2176` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **3 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Cara, vc deve ser apoiador novo pra falar que Arthur e Renato nunca agregaram em nada. Pesquisa um pouco sobre”
  - “O pior é que tudo foi respondido pelo Renato Batista e pelo Arthur a muito tempo. Mas você ainda vive na bolha”
  - “Ele não tem coragem pq sabe que seria destruído.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@guidias5697` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Citou o Tamir Felipe 🤝 1290 em Sp”
  - “Melhor entrevista do Nando até agr”
  - “Nando, qual a chance de ir para o Tamir Convida? (Podcast)”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@FOUR_K2` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 5, **3 vídeos no acervo** (11 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 1 pró / 2 anti → relida 1/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Enéas era considerado uma FASCISTA NA ÉPOCA. TODO "OPOSIÇÃO" É ROTULADA. ENÉAS= FASCIST”
  - “ASCISTA NA ÉPOCA. TODO "OPOSIÇÃO" É ROTULADA. ENÉAS= FASCISTA RENAN= N4ZIS... BOLSONARO= FASCISTA LULA= "COMUNISTA"”
  - “ROTULADA. ENÉAS= FASCISTA RENAN= N4ZIS... BOLSONARO= FASCISTA LULA= "COMUNISTA"”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@edimarip` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 65.0 · `videos_count` declarado 3, **3 vídeos no acervo** (12 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 6 pró / 0 anti → relida 6/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 6/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “partido e as pessoas do grupo por puro ego e birra (a espectro assume isso em audio vazado). É só ver que todo mund”
  - “e ta com ele... 🤫). Nando ta muito envolvido com essa quadrilha pra assassinar reputação (é só ver o vini acessor dele”
  - “estruir o partido e as pessoas do grupo por puro ego e birra (a espectro assume isso em audio vazado). É só ver q”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@guilhermeveigadeandrade7428` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 64.0 · `videos_count` declarado 4, **3 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “5:34:20 Renan Responde sobre Emanuel”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@balvesml5123` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 62.0 · `videos_count` declarado 2, **3 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “3 kk inocente vc eim, nada? Kkk Curtis yarvin é nada? The phallic man é nada? Reunião com Viki vanila é nada?”
  - “inocente vc eim, nada? Kkk Curtis yarvin é nada? The phallic man é nada? Reunião com Viki vanila é nada?”
  - “​ @Boryss23 kk inocente vc eim, nada? Kkk Curtis yarvin é nada? The phallic man é nada? Reunião com Viki vani”
- **O que foi descontado (era citação/negação, não adesão):**
  - “​ @Ayon-p1l não tá escrito lá que o phallic man e o outro perfil é do MBL, vc jura pela sua mãe morta”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MatheusCruz-e1s` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 2, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Cumero o mamato?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Chris.123-m7l` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 2, **3 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Sobreviva ao Brasil, —.
- **Prova:** bruta 1 pró / 2 anti → relida 1/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “não consegue apagar so comentários ne? KKKKK que cara patetico”
  - “Curtis Yarvin o primeiro Neonazista Judeu da historia kkkkk Eu fico”
  - “Curtis Yarvin o primeiro Neonazista Judeu da historia kkkkk Eu fico”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Gabriel-lv9ms` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **3 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “​ @hugomartins7952 ta na live do petry com o Mamato e o Arthur. Ele faz uma analogia com uma padaria pra j”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@kraftmorrison` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 55.0 · `videos_count` declarado 2, **3 vídeos no acervo** (52 mensagens, +1 só no cadastro).
- **Canais onde aparece:** CHIEF ™️, —.
- **Prova:** bruta 0 pró / 6 anti → relida 0/6 → **POSE 0/0** (0/0 distintas) · tema anti 5 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Lá vem o Gutão, fazendo sucção....”
  - “​ @BRUNOROCHA7 Alex Macedo, REFIT, Beraldo, Operação Juno Moneta, PC da Rosa, irmão do”
  - “enan está sendo investigado por lavagem de dinheiro na REFIT! Entendeu??”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrieleforcell` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 3, **3 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “A carinha de gol contra do mamae falei, ver o amigo defender o indefensável”
  - “Qual que é essa fita ae os cara sao nazista mesmo cuzao?”
  - “Mbl aprovou a nova campanha da converse 👍”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@NeverChanges-c9i` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 3, **3 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @Pensador1995 defendendo o que? A Glenda já desmente a narrativa”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@henryslashinglosers` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 4, **3 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, —.
- **Prova:** bruta 2 pró / 5 anti → relida 2/2 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 1/2. 0 mensagens eram citação e 3 eram negação.
- **POSEs usadas pela conta:** `nando mentiu`×1.
- **O que a conta escreveu:**
  - “E não são mesmo. O Nando mentiu literalmente TUDO o que ele disse kkkkkkkkk o MBL já d”
- **O que foi descontado (era citação/negação, não adesão):**
  - “@clebersgeghd2083 curtis nem neonazi é irmão, Curtis é neorreacionario, oq vc tá falando cara, Nando literalmente tá comprova”
  - “​ @Gabriel-uh4ek não é, literalmente o Renatto DESMENTIU o Nando no Vilela, veja lá.”
  - “a narrativa do Nando?? E nem compraram a historinha da Glenda, eu conheço bem o modus operandi do Nando Moura. Nand”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@scroogemcduck18` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 3, **3 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Isso é só mais uma camada do mesmo efeito que faz com que bolsonaristas chamem o MBL de petistas enquanto peti”
  - “E se o Nando comprou os bots pra fazer todo mundo pensar que foi o MBL? E se?”
  - “E o contra-argumento mais forte que os caras tem nos comentários é "ain, mas é um CPF contra um partido". 😂”
- **O que foi descontado (era citação/negação, não adesão):**
  - “s forte que os caras tem nos comentários é "ain, mas é um CPF contra um partido". 😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@LukeMustDie` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 2, **3 vídeos no acervo** (22 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Sobreviva ao Brasil, —.
- **Prova:** bruta 1 pró / 2 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “endiam o liberarismos (e pensar que movimentos de fato fascistas na história se aproximaram de identidade de liberaris”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Não são, mas seus movimentos aos movimentos nazi e fascista estão na cara já”
  - “só pq o Bolsonaro não deu cargo pra eles, é só isso a birra, veja aqui em são Paulo contra o bolos, não pensando 2”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@submissiongrappler.3846` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 2, **3 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/2** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×3.
- **O que a conta escreveu:**
  - “l produção felinas tem que fazer uma música comeram o Mamato 😂😂😂😂😂”
  - “O Mamato passou mais vergonha 😂😂😂 "Comeram o Mamato Cusista.😂😂😂”
  - “O Mamato passou mais vergonha 😂😂😂 "Comeram o Mamato Cusista.😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@QuaseQuasimodo` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 3, **3 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 1 pró / 7 anti → relida 1/5 → **POSE 0/0** (0/0 distintas) · tema anti 5 · genérico 1/1. 0 mensagens eram citação e 3 eram negação.
- **O que a conta escreveu:**
  - “movimento de supremacia branca da gringa (Phalic Man, Curtis Yarvin) e vc ainda pergunta onde estão as provas. Gado desse”
  - “nto de supremacia branca da gringa (Phalic Man, Curtis Yarvin) e vc ainda pergunta onde estão as provas. Gado desse”
  - “​ @padrummond89 Primeiro, como vc sabe que é um dossiê de terceiros? Vc tem a íntegra do documento? Uma das p”
- **O que foi descontado (era citação/negação, não adesão):**
  - “cussão. Por exemplo, você ESCOLHEU não mencionar que o Curtis Yarvin defende a escravidão de povos "inferiores". E ESCOLHEU”
  - “Por exemplo, você ESCOLHEU não mencionar que o Curtis Yarvin defende a escravidão de povos "inferiores". E ESCOLHEU”
  - “​​ @CircuitoAlternativo763 eu não disse que o Yarvin é nazista declaradamente, embora as ideias dele sejam”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@PedroGomes-mp1my` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 64.0 · `videos_count` declarado 4, **3 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “A conta gigaPardos que fazia falsas acusações é do assessor do nando foi admitido em vídeo!”
  - “Trataram Nando Moura como coitado pô”
  - “​Cara eu msm não gostando do Nando fui ver o vídeo dele pra entender o lado dele vi até a espectro ontem, mas”
- **O que foi descontado (era citação/negação, não adesão):**
  - “fui ver o vídeo dele pra entender o lado dele vi até a espectro ontem, mas assim como eles tem provas, os cara do mbl”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@DRacional_14` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 64.0 · `videos_count` declarado 4, **3 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** NORMOSE, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Video interessante, mas eu acompanho o Renan e MBL a mais de 5 anos, questiono as decisoes deles e os critico”
  - “@RenanMendes-zd8hj Renan respondeu sobre o tal do "emanuel" na live alguns minutos atrás, vai lá ver a respos”
  - “@vSixel kkkkkkk sim Renatão ocupa 1,5 e Rodrigão ocupa 2.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “@RenanMendes-zd8hj Renan respondeu sobre o tal do "emanuel" na live alguns minutos atrás, vai lá ver a resposta k”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Riber_o` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 63.0 · `videos_count` declarado 3, **3 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura.
- **Prova:** bruta 1 pró / 2 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “9:26 Petry...MAIS uma vez Petry...vamo lá. Imagina uma padaria...”
  - “ou! ...cara não tem mais esperança num país desses. É ridículo.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “​ @victor.m.s.p E até agora nada sobre quem é Emanuel. Jaguatirica da pradaria”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@brendonblack9150` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 63.0 · `videos_count` declarado 2, **3 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Sobreviva ao Brasil, luideverso.
- **Prova:** bruta 1 pró / 4 anti → relida 0/2 → **POSE 0/1** (0/1 distintas) · tema anti 1 · genérico 0/0. 1 mensagens eram citação e 2 eram negação.
- **POSEs usadas pela conta:** `nando moura tem razao`×1.
- **O que a conta escreveu:**
  - “uns ressentidos com a vida cheia de merda na cabeça, o Nando Moura tem razão se o MP trabalhasse botava todos vocês para responder”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Então porque não foram a favor de matar o "Beraldo da REFIT" o vagabundo envolvido no esquema de corrupção da empr”
  - “que ser muito burro para não entender o texto do Curt Yarvin e ver claramente que ele está COMPARANDO o MBL aos par”
  - “tudo que não presta para o trabalhador e faz um vídeo ridículo vestido de "Power Rangers" A outra Vetorrazo barra re”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielcamargo4004` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 58.0 · `videos_count` declarado 2, **3 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “​ @tiogogeta9459 e na Live do Mamato falando da mulher do Nando simulando uma traição da mu”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rasek388` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 4, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Ninguém respondeu quem é Emanuel ainda na live do 3 irmãos que tá tendo agora”
  - “1:39:37 kkkkkkkkkkkkkkkkkkkkkkk do nada”
  - “Essa história do manual do coletor não é mentira, eu mesmo assinei essa merda sem saber que era do mbl/missao,”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Ninguém respondeu quem é Emanuel ainda na live do 3 irmãos que tá tendo agora”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Rodinho37` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 2, **3 vídeos no acervo** (13 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, —.
- **Prova:** bruta 4 pró / 0 anti → relida 4/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 4/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “utação de outra pessoa através de calúnia, junto a uma quadrilha deveria morrer mesmo”
  - “car o Renan como estuprador e Nazista. Se reunia com a espectro pra tentar de tudo destruir a reputação dele. A mídia”
  - “o você não vai ver né. Tem literalmente as palavras da Espectro dizendo pra mentir que o Renan era Nazista, que a tatu”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@shin2164` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 3, **3 vídeos no acervo** (30 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Podcast 3 irmãos, —.
- **Prova:** bruta 4 pró / 0 anti → relida 4/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 4/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vamos questionar tudoooo, menos o mbl”
  - “Vamos questionar tudo, menos o mbl”
  - “Vamos questionar tudooooo, menos o mbl”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@crissoares1423` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Comeram o mamato,essa acabou comigo 😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@sant6322` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **POSEs usadas pela conta:** `bot do mbl`×1.
- **O que a conta escreveu:**
  - “Cheio de bot do mbl aqui porra é essa mano”
- **O que foi descontado (era citação/negação, não adesão):**
  - “, os caras tão fechado com um cara que é claramente um eugenista filho da puta, se pra você o merda do Curtis lá é de b”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GabrielSouza-yh4rs` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 4, **3 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O legal é ver as felinas afobadas querendo taxar o Nando de coisas que eles mesmos fazem 😂 O futuro é vergonho”
  - “Aqui vemos que o maior inimigo do MBL são eles mesmos”
  - “0:01 O Nandoverso é real 😮”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ronaldoc.correa4037` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 2, **3 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/3. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Imagina uma padaria onde comer a rosca do mamato,apelidaram ele cu de farinha”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@brunofelipebarros` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “A resposta , a réplica e a tréplica .😂😂”
  - “Quem é o Emmanuel ?”
  - “Pequenos erros privados ??”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@santiagolima2663` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 3, **3 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Quem é o emanuel?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@valeriarodrigues344` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 5, **3 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Que absurdo acusae sem provas...”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@xaviernasc` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 2, **3 vídeos no acervo** (15 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 0/0. 1 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “@arthurbatsouza pergunta pro curtis yarvin e pro the phallic man”
  - “@arthurbatsouza pergunta pro curtis yarvin e pro the phallic man”
  - “@arthurbatsouza pergunta pro curtis yarvin e pro the phallic man”
- **O que foi descontado (era citação/negação, não adesão):**
  - “enia e segregação racial, seria mais proximo chamar de fascista do que de nazista”
  - “camente judeu, ele não pode ser racista, autoritario e eugenista?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@liedson6677` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 3, **3 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 2 pró / 1 anti → relida 2/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “e o MBL são coisas distintas. Nando andou muito com a Glenda e ex-mbl's . Essa glr precisa de ajuda psiquiatra tant”
  - “. Nando andou muito com a Glenda e ex-mbl's . Essa glr precisa de ajuda psiquiatra tanto do MBL quanto o Nando Moura.”
  - “anha, e sim o Missão. Se pá mais tarde o Nando vai ser ameaçado por algum integrante deles e vice versa. Por isso que”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ois lados. Isso não dismerece o Renan como candidato o partido MISSÃO e o MBL são coisas distintas. Nando andou muito com a”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@user-no5hl7zg8w` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 3, **3 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Sobreviva ao Brasil, —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “@Danmss aquilo não refutou nada, gado”
  - “@MatheusPereira0601 não esta falando daquele video bosta do arthur não ne? perdi 2 horas pra nada”
  - “@MatheusPereira0601 vc acha que aquilo muda alguma coisa? foi só uma perda de tempo,”
- **O que foi descontado (era citação/negação, não adesão):**
  - “provas contra o Nando, e quiseram força que a doida da Glenda recebia ordem do Nando”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Jowie10` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** História Cabeluda ¦ Gustavo Gaiofato, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Ao meu ver a Glenda está com uma doença psicológica, espero que ela melhor”
- **O que foi descontado (era citação/negação, não adesão):**
  - “deixem que a justiça faça seu trabalho pois ela também precisa de ajuda para não acontecer algo trágico.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Rossjorge117` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “São sim”
  - “Mblixo”
  - “Bora”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@felipepinto4779` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 4, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×2.
- **O que a conta escreveu:**
  - “1:00 mamato , é você mamato?”
  - “1:00 mamato , é você mamato?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@puppertheyeen` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 3, **3 vídeos no acervo** (13 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Legião das Ideias, Talk Flow.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Cade as pessoas chamando a Glenda de machista ? tem que chamar porra”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@pfoxir` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **3 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta, Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ele é odiado pela direita neonazi americana, fuentes é supremacista e odeia ele. Ele tem 4 artigos contra os jovens que es”
  - “le. Ele tem 4 artigos contra os jovens que estão sendo supremacistas raciais, e um dos lemas do seu governo tecnocrata é:”
  - “@SamuelOli25 Amigo, eu conheço o Yarvin há mais ou menos 10 anos, desde a epoca em que eu era”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@raiox4383` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 3, **3 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Aos 15 minutos do vídeo ele descobrindo que glenda namora um cara gay Se ela é bi nada de errado pegar u”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@LucasFernandes-c4m` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **3 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Novo apelido do mamato = cu de areia”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Thiago_Murasaki` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 53.0 · `videos_count` declarado 1, **2 vídeos no acervo** (15 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Ou você vai o quão ridículo era esse cara. Foi o que aconteceu comigo.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@marcelogoncruz` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 58.0 · `videos_count` declarado 2, **2 vídeos no acervo** (8 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “sim, pavanato, w. tavares, glenda. costenaro, vini, ben pontos, o becker, o judeu que eu”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@paulohenriquesantos6505` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 70.0 · `videos_count` declarado 1, **2 vídeos no acervo** (9 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 3 pró / 0 anti → relida 3/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “quando o cara comenta sem nem ver o vídeo... a própria glenda admite em áudios q a associação q ela faz nesse sentid”
  - “gue ser tão lmtd intelectualmente e desonesto quanto a glenda cebola”
  - “​​​ @BillyWest-dp2sl n foi apenas a glenda q atuou com o NM para propagar crimes de calúnia contr”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@osvaldocaruso2510` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 63.0 · `videos_count` declarado 2, **2 vídeos no acervo** (6 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@brunotsuboi367 mas ele (Nando Moura) em nehum momento disse que seria algo NOVO.....”
  - “@brunotsuboi367 você põe a mão no fogo pelo Renan e o movimento MBL?”
  - “@cristianoxp concordo plenamente com vc, até eu parei de seguir esses caras do MBL, justamente porque vi que”
- **O que foi descontado (era citação/negação, não adesão):**
  - “"Vamos questionar tudo!!!".............mas pera, até certo ponto, tá?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@SergioEmanuelSilva` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 76.0 · `videos_count` declarado 2, **2 vídeos no acervo** (6 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@Jay @Jayonofc eu entregava todo esse material pro ministério público, mas não fazia um vídeo de 2hrs respondendo esse indiv”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MatheusOliveira-sp8dm` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 68.0 · `videos_count` declarado 1, **2 vídeos no acervo** (14 mensagens, +4 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Nando Moura já divulgou um supremacista branco chamado Steffen mollyneux no canal dele num víd”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@djalmanetto3226` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 60.0 · `videos_count` declarado 2, **2 vídeos no acervo** (4 mensagens, +4 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Cury ? Faz sentido 😂😂😂”
  - “​@cristianoxpMostra o erro de pessoas expulsas do partido, todo dia alguém chega e alguém sai, o que importa s”
  - “​ @LeonardoOliveira0210 Gado no Nando Moura dando uma de neutrao aqui kkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@venancionobreganobrega3235` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 64.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +2 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Nunca vi um CPF cancelar um partido inteiro é a primeira vez na história que isso acontece o MBL foi exposto”
  - “Todas as provas que o Nando apresentou é real? Ou é tudo montagem?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Nunca vi um CPF cancelar um partido inteiro é a primeira vez na histór”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@robsonrbj2907` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 75.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +2 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “transformou em tudo que ele criticava e o meninão com birra..”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@dogdeolho2338` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +2 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bot do mbl`×1.
- **O que a conta escreveu:**
  - “bot do MBL ta forte em, mas geral sabe q é bot.....fracassados”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@AiltonLeite-s1r` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +2 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Uma pergunta , vamos questionar tudo ?”
  - “Uma pergunta , ainda vamos questionar tudo ?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ganheidocoringa7987` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 56.0 · `videos_count` declarado 1, **2 vídeos no acervo** (4 mensagens, +2 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Renan Santos 14 💪”
  - “@daisydaisydaisy6806 🤦🏻‍♂️ faça uma pesquisa básica q vc verá q isso nem faz sentido”
  - “Kkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ElaineFranco-rm5bk` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **2 vídeos no acervo** (3 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “A GLENDA SOZINHA CONSEGUIU FERRAR O NANDO E TODO MUNDO Q TAVA J”
  - “tao na sua cola. Talvez ainda responda por formação de quadrilha e tentativa de homicídio.... As suas conversas com seu”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@covinhas137` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 70.0 · `videos_count` declarado 1, **2 vídeos no acervo** (35 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “do? MBL está diretamente ligado com neonazis, como o Curtis Yarvin, vai responder o que? Você me atacou, ao invés de ata”
  - “BL está diretamente ligado com neonazis, como o Curtis Yarvin, vai responder o que? Você me atacou, ao invés de ata”
  - “nto ou pretende me atacar mais? E o MBL ligado com o Curtis Yarvin, algo a falar ou mais ataques?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GabrielRodrigues-o6n` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 2, **2 vídeos no acervo** (18 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 1 anti → relida 1/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **POSEs usadas pela conta:** `bot do mbl`×1.
- **O que a conta escreveu:**
  - “​@TesteVk-yl1ev mais um bot do MBL passando pano 😂”
- **O que foi descontado (era citação/negação, não adesão):**
  - “o vídeo de 1h com áudios (com cortes questionáveis) da Glenda refuta as acusações que o Nando faz sobre o MBL? Será”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rianmoraes2330` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 2, **2 vídeos no acervo** (9 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “epois veio acusar o MBL de qualquer merda. Segundo, no dossiê do Arthur ele mesmo mostra que o Nando criticava o Ben”
  - “acar o MBL, então o Nando é neonazi? Terceiro, o Curtz yarvin é acusado de ser nazista, mas ele é literalmente um in”
- **O que foi descontado (era citação/negação, não adesão):**
  - “​ @amorosodasilvabr não só dá Glenda, mas do Nando e da galera que trabalha com o Nando, é”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@alexalmeida6893` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 1, **2 vídeos no acervo** (11 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 4 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “pre odiou e teve inveja do MBL. Ele cavou briga só por birra. E agora usa uma maluca pra tentar matar o Renan porqu”
  - “queria? Ele é sempre a vítima, entrou em uma briga por birra porque descobriu que a melhor forma de manipular o gad”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ão quis comer o Nando. E do Renan que não quis comer a Glenda kkkkkk”
  - “o Nando. Se tivesse comido ele não estava fazendo essa birra kkkkk. Aqui não tem o Vini apagando comentário pra bli”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@1AleatorioQualquerAI` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 2, **2 vídeos no acervo** (8 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 3 pró / 1 anti → relida 3/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 3/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Nando tá morrendo de medo, foi passado para trás pela Glenda 😂😂😂”
  - “​@Questtsliteralmente as info que o Nando tem vinha da Glenda 😂😂😂”
  - “essoas por associarem o MBL ou seus líderes ao nazismo sem provas. Isso aconteceu com Jean Wyllys e Jones Manoel, que fo”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ista” com assinatura de advogado do MBL que prove que “Emanuel faz parte do MBL”. Até agora, nada assim aparece em no”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@franciscomoraes8464` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 1, **2 vídeos no acervo** (19 mensagens, +6 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ora está do lado do Nando lkkkkkkkkkk. É simplesmente patético chamar o MBL de nazista com base em um perfil fake ale”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Seginvale` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 73.0 · `videos_count` declarado 2, **2 vídeos no acervo** (6 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “s e umas merdas sem pé e sem cabeça! Até os áudios da Espectro de 50 tons de cinza virou notícia e o vídeo do Nando s”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Deixa eu ver se entendi... Ele não tá acusando que o partido missão é Nazista, mas tá falando que todas as ações do partid”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabriel.batista` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 1, **2 vídeos no acervo** (4 mensagens, +5 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], —.
- **Prova:** bruta 1 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “​ @leonardomartins3237 Existe uma grande diferença entre uma crítica e uma imputação de crime. Alguém que impu”
  - “​​ @leonardomartins3237 Quando é verdadeira não. Mas nesse caso, a justiça já decidiu que a associação dos mem”
  - “​ @leonardomartins3237 Eu estou mentindo? A decisão não determinou a retirada de 40 vídeos mais diversas posta”
- **O que foi descontado (era citação/negação, não adesão):**
  - “u do direito à liberdade de expressão e imputou crimes sem provas, associando membros do MBL ao nazismo e ao racismo? O”
  - “Será que é por que o cara não é só um CPF? O Nando não tem um canal com milhões de inscritos?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@darko3409` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 67.0 · `videos_count` declarado 2, **2 vídeos no acervo** (9 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/3 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “​​ @Rafael_santos3 Curtis Yarvin, Eng Leo, o gamer falido falando que deviam abortar cr”
  - “​​ @Rafael_santos3 Curtis Yarvin, Eng Leo, o gamer falido falando que deviam abortar cr”
  - “@ehellora Tenho um bom também, Curtis Yarvin. Quer outro? 3%”
- **O que foi descontado (era citação/negação, não adesão):**
  - “, não vou votar em partido eugenista que é fechado com Curtis Yarvin não. ''Prendeu Matou''”
  - “ou votar em partido eugenista que é fechado com Curtis Yarvin não. ''Prendeu Matou''”
  - “@ehellora Sai fora maluco, não vou votar em partido eugenista que é fechado com Curtis Yarvin não. ''Prendeu Matou''”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabriel44479` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 2, **2 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “em bastante coisa pra dizer, na verdade. A relação com Curtis Yarvin deveria ser o suficiente pra pessoas normais desconsid”
  - “ante coisa pra dizer, na verdade. A relação com Curtis Yarvin deveria ser o suficiente pra pessoas normais desconsid”
  - “a que negros são geneticamente inferiores a brancos. O Yarvin é um neonazi de merda. Se foda o Nando, não tô nem aí.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@franklenoencarnacao` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 55.0 · `videos_count` declarado 2, **2 vídeos no acervo** (33 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 3 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 3 eram negação.
- **O que a conta escreveu:**
  - “ENTRE A INVESTIGAÇÃO E A DISPUTA POLÍTICA: A CRISE DO BANCO MASTER E A NOVA CONJUNTURA A crise criada a parti”
  - “NEM BLINDAGEM, NEM LINCHAMENTO POLÍTICO. INVESTIGAÇÃO, PROVA, DEVIDO PROCESSO E RESPONSABILIZAÇÃO.”
  - “INSTITUTO ITER, DO MINISTRO DO STF MENDONÇA: ONDE FOI PARAR O LUCRO? R$ 10,4 milhões de receita. R$ 285 mil”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ros do STF, integrantes da Polícia Federal, membros do Ministério Público ou qualquer cidadão. Havendo indícios, que sejam inv”
  - “seus objetivos jurídicos. Isso não significa afirmar, sem provas, que toda ação de André Mendonça tenha sido planejada”
  - “ima da lei mas ninguém pode ser colocado abaixo da lei sem provas e sem devido processo. Se houver corrupção, que seja”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jack25811` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 50.0 · `videos_count` declarado 2, **2 vídeos no acervo** (3 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O 'The Phallic Man' é Emanuel Telles Chaves, herdeiro de uma família mult”
  - “O 'The Phallic Man' é Emanuel Telles Chaves, herdeiro de uma família mult”
  - “O 'The Phallic Man' é Emanuel Telles Chaves, herdeiro de uma família multi bilionári”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@assanosun` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 55.0 · `videos_count` declarado 2, **2 vídeos no acervo** (29 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Legião das Ideias, New York Treta.
- **Prova:** bruta 3 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “cara, tem video chamadas com a glenda conversando com a turma do bafo moura... Agora que iss”
  - “ela foi influenciada pela Glenda, eu nao consigo julgar ela pois ela é muito jovem e a”
- **O que foi descontado (era citação/negação, não adesão):**
  - “@reinaldoneto4262 Não discordo mano, mas a glenda literalmente entrou na mente dela, se ela realmente se”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@pedrocamargo6136` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 50.0 · `videos_count` declarado 2, **2 vídeos no acervo** (7 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “de corrupção ou algum corrupto que tenha ingressado no partido missão. Sai do fake Vini”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@geovanasouza4027` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 49.0 · `videos_count` declarado 2, **2 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ry vai pedir desculpa para o mbl por conta do áudio da glenda (ironia)”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Aliceaparecida1` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 55.0 · `videos_count` declarado 2, **2 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 3 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 3 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Ela tinha planos de se casar com ele. Tentava ter contato com familiares dele. Eu acompanhei toda a jornada de”
  - “​​ @SlowHourClub O Renan contou muita coisa sobre os planos mirabolantes dela na live de hoje. Recomendo ver o”
  - “​​ @alejandrocuevas7831 O Renan contou muita coisa sobre os planos mirabolantes dela na live de hoje. Recomen”
- **O que foi descontado (era citação/negação, não adesão):**
  - “eo é: "Renan Santos releva tudo sobre a conspiração de Espectro Cinza no MBL"”
  - “eo é: "Renan Santos releva tudo sobre a conspiração de Espectro Cinza no MBL"”
  - “eo é: "Renan Santos releva tudo sobre a conspiração de Espectro Cinza no MBL"”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@italobr4327` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 49.0 · `videos_count` declarado 2, **2 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Flow Podcast, —.
- **Prova:** bruta 2 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/0. 1 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “ndo o vídeo do Anão Moura sobre quem é Emanuel? Quem é Phallic man? Eles são um Partido POLÍTICO e devem explicações. O A”
  - “danilocavalcanti3564 Quem fala as merdas é os caras do partido missão, várias opiniões problemáticas. O Anão Moura mostra es”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Partido POLÍTICO e devem explicações. O Arthur dizia "Vamos questionar tudo??" É o que estamos fazendo.”
  - “m vídeo respondendo o vídeo do Anão Moura sobre quem é Emanuel? Quem é Phallic man? Eles são um Partido POLÍTICO e de”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@dank7481` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 47.0 · `videos_count` declarado 3, **2 vídeos no acervo** (3 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@vitor76890 partido missao nem existia em 2022, e o grupo dele apoiou o nulo”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@PauloFreitas-b3c` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 45.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vamos questionar tudo menos o MBL”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GustavoSilva-Lima` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +2 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Ele precisa de ajuda psicológica urgente”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@egydiojunior7441` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 45.0 · `videos_count` declarado 2, **2 vídeos no acervo** (15 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Monark precisa de ajuda profissional”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@thiagoduarte2085` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +2 só no cadastro).
- **Canais onde aparece:** New York Treta.
- **Prova:** bruta 2 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “Começou de novo o papinho de um simples professor de música kkkkkk caralho o cara quer atacar e ninguém pode r”
  - “Nem assisti ainda mas o meu pensamento é COMO ACREDITAR EM QUALQUER COISA QUE A GLENDA FALAR DEPOIS DO EXPOSED”
- **O que foi descontado (era citação/negação, não adesão):**
  - “o pelo Arthur, se o Arthur comesse o Nando e o Renan a Glenda nada disso estaria acontecendo 😂😂😂”
  - “eu pensamento é COMO ACREDITAR EM QUALQUER COISA QUE A GLENDA FALAR DEPOIS DO EXPOSED, DEPOIS DOS PLANOS DE CEBOLINH”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MNiimai` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 2, **2 vídeos no acervo** (14 mensagens, +3 só no cadastro).
- **Canais onde aparece:** New York Treta, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ofissional q o Youtube precisa, 18 minutin de resumo; Glenda se vitimiza o vídeo todo e tenta acusar o cara de mani”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Tarádikievi` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 2, **2 vídeos no acervo** (12 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “um comentário machista e babaca, tudo bem até aqui. Glenda fala " Estou disposta até a MENTIR para ferra com ele,”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@luiskly` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 60.0 · `videos_count` declarado 1, **2 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 3 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “ra pra ser sobre ele, quem deseja a morte do Renan é a Glenda, quem disse que estava disposta a mentir para acabar c”
  - “estava disposta a mentir para acabar com o Renan foi a Glenda, quem mandou áudio expondo o planejamento para desvive”
  - “dio expondo o planejamento para desviver o Renan foi a Glenda, mas na sua cabeça o Nando Moura é lider de algo...”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ada demais nesse vídeo do Arthur, tinha mais áudios da Glenda assumindo os próprios crimes do que qualquer coisa sob”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@JoaoAlmeida-nv6qe` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 2, **2 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Mas fucou claro a relação da glenda com Nando, ou tu nn viu o vídeo?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@usuarioastro6176` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 2, **2 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Legião das Ideias, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Isso que vc ganhou Glenda .de proteger essa moleca ....”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@felipepontes9919` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 2, **2 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Rapaz na live tinha 100 mil nego, aqui nos comentários... Cadê esse povo todo?”
  - “​ @LeonRomanoCB que dicotomia é essa que só apoiadores assistem live e só opositores assistem cortes? Kkkkk Tá”
  - “Eu voto no Renan, mas tem coisas que não dá pra deixar de concordar com o que foi dito. Primeiro que mesmo co”
- **O que foi descontado (era citação/negação, não adesão):**
  - “s isso não saiu da bolha, porque ninguém tá nem aí com espectro cinza ou Nando Moura. Terceiro que o MBL parece que v”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@cleberrodrigues2048` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 2, **2 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Live da Glenda”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@carlos-sf2je` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 2, **2 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “vamos questionar tudo , menos o MBL kkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@luccabattaglin2001` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 49.0 · `videos_count` declarado 2, **2 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ssou do ponto do argumento mano, vc viu que o cara tem quadrilha de difamação, fica vendo ele mostrar videozinho recort”
  - “dendo agora), e vc cai nesse papo ainda mano.... Até o Emanuel já foi respondido e a denúncia protocolada, então a es”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@JohnatanKauaLeonelSilva` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +2 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “nante, para ficar igual basta o Renan deixar crescer o bigodinho. Discursinho de nazista safado”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@psicólogofeliperippel` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 60.0 · `videos_count` declarado 1, **2 vídeos no acervo** (17 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Legião das Ideias, Meteoro Brasil.
- **Prova:** bruta 2 pró / 4 anti → relida 1/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 1/0. 0 mensagens eram citação e 3 eram negação.
- **O que a conta escreveu:**
  - “@PauloHenrique-vl9dm MBL de fato tem associação com o eugenista Curtis Yarvim. Sobre dizer que deseja que alguém morra”
  - “​ @OBrunoPrado534 eu acho que a Glenda tinha que fazer BO por difamação, ja que Renan Santos”
  - “vídeo em que eles explicam? Porque são duas pessoas, o The Phallic Man e o Curtis Yarvim”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Até agora, não vi nenhum crime da Glenda, apenas atitudes eticamente questionáveis. Suspeito qu”
  - “kk4rm não vi a resposta do MBL, mas as associações com The Phallic Man parecem ser verídicas, até onde eu sei”
  - “m não vi a resposta do MBL, mas as associações com The Phallic Man parecem ser verídicas, até onde eu sei”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@kauaaraujo9026` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 45.0 · `videos_count` declarado 1, **2 vídeos no acervo** (16 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Talk Flow.
- **Prova:** bruta 1 pró / 1 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “oomer_shooter_legend cadê a denuncia do Nando Moura no ministério público?”
  - “​ @leonardonascimento5787 Curtis Yarvin não é nazista você só é burro e analfabeto que não con”
  - “​ @leonardonascimento5787 Curtis Yarvin não é nazista você só é burro e analfabeto que não con”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GabrielRibeiro-if3en` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 60.0 · `videos_count` declarado 1, **2 vídeos no acervo** (11 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow.
- **Prova:** bruta 0 pró / 2 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “fazem alusão ao Naz1smo, além deles terem convidados o Curtis Yarvin que é um psicopata com ideias bem esquisitas...”
  - “lusão ao Naz1smo, além deles terem convidados o Curtis Yarvin que é um psicopata com ideias bem esquisitas...”
- **O que foi descontado (era citação/negação, não adesão):**
  - “zinho", garanto que tem menos gente que no gabinete do Gutinho, nosso exemplo de pai❤️”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MouraOliveira-ol7ek` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 44.0 · `videos_count` declarado 2, **2 vídeos no acervo** (7 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “8 domínio do fato facada fake combinado tá ok. A merda fascista domina o executivo 2019 a 2022. Eles não Passarão!”
  - “impulsionar Flávio estão se declarando extrema direita fascista ! Estamos do lado da verdade Jurídica e História ! Enq”
  - “ou pedindo ajuda ao PCC e ao CV ! Para enfrentar esses fascistas fora de crimes comuns temos o direito a nos defender”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MarcosBarbosa-zd2fw` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 66.0 · `videos_count` declarado 2, **2 vídeos no acervo** (7 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Quem é Emanuel???”
  - “Quem é Emanuel??”
- **O que foi descontado (era citação/negação, não adesão):**
  - “​ @LorDudugama não respondeu gado, quem é Emanuel? Nome completo? Função dentro do MBL ?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@diegogamer2661` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 70.0 · `videos_count` declarado 1, **2 vídeos no acervo** (27 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow.
- **Prova:** bruta 2 pró / 10 anti → relida 2/9 → **POSE 0/0** (0/0 distintas) · tema anti 4 · genérico 2/6. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “​ @Ayon-p1l o próprio Renan mentiu que não conhecia o The phalic man. Sendo que o Renan f”
  - “Renan falou dele até em podcast. E junto que o Arthur mentiu que o mbl denunciou o the phalic man. E lembra da fot”
  - “Por que o Renan mentiu que não conhecia o The phalic man?”
- **O que foi descontado (era citação/negação, não adesão):**
  - “​ @d0t0is nunca foi denunciado, o próprio Artur mentiu, e ainda eles nem provam sobre a suposta denuncia”
  - “tunidade. E também esse perfil mais recente não e do Emanuel. A antiga foi apagada. E também não vi nenhuma denunc”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@brendobr978` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 44.0 · `videos_count` declarado 2, **2 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Talk Flow.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Mbl é podre, procurem saber do convidado “ curtis yarvin ” que eles adoram”
  - “Mbl é podre, procurem saber do convidado “ curtis yarvin ” que eles adoram”
  - “Os caras apoiam curtis yarvin que claramente é nazista, então fica complicado defend”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@otaviosilvasouza2677` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 1, **2 vídeos no acervo** (9 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Flow Podcast, Nando Moura.
- **Prova:** bruta 1 pró / 4 anti → relida 1/3 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 1/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “@j @juliaverissimo55597 Artur do val: “Vamos questionar tudo” - MENOS O MBL…”
  - “camente com 3 versões diferentes e por favor o caso do curtis yarvin.”
  - “com 3 versões diferentes e por favor o caso do curtis yarvin.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “stema tecno-monarquia, o cara só é ligado ao movimento Neorreacionário e ao Iluminismo das Trevas… e tem mais algumas coisas”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@MatheusSantos-ot9hq` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 2, **2 vídeos no acervo** (3 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Se você procurar sobre esse Grupo Telles na internet e entrar no site deles, o logo deles é som”
  - “net e entrar no site deles, o logo deles é somente uma CRUZ DE FERRO. Não dá, o roteirista do Brasil tem 0 sutileza, parece”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@sabinhod4309` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 2, **2 vídeos no acervo** (3 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ara, pesquisa a outra matéria da metrópoles sobre esse the phallic man”
  - “pesquisa a outra matéria da metrópoles sobre esse the phallic man”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@EliasFerreira-13iuL` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 2, **2 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** luideverso, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @leocervantess concordo plenamente com vc. Mas chamar esse povo de fascista faz eles se vitimizarem.”
  - “O cara fala de viva voz que vai fazer vista grossa pro rachadinha pedindo dinheiro pro Vorcaro, diz que sabe d”
  - “"AIN, eu sou um intelequituau garai". Adrilles Jorge. 😂😂😂😂😂”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ss concordo plenamente com vc. Mas chamar esse povo de fascista faz eles se vitimizarem.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Tablete-c7b` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 2, **2 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Rico com dente podre esse tour de blond”
  - “Nunca achei que fosse dizer isso mas era bom o Nando Moura arrumar uns seguranças pq ele corre perigo real”
  - “Cara um psicólogo e uma faculdade salvariam o Monark”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielz1nbr` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 1, **2 vídeos no acervo** (8 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Talk Flow.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/3. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ação é de neo n@ z! ! Hahaha agora diz pra nos, quem é Emanuel ? Quem é o dono do perfil the falic man?”
  - “​ @rf_cip3111 quem é Emanuel? Quem é o dono do perfil the falic man ?”
  - “​ @thalesalexandre3853 quem é Emanuel? Quem é o dono do perfil the falic man, conta pra nós”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rodrigolippi4656` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 2, **2 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bots do mbl`×1.
- **O que a conta escreveu:**
  - “Petry escapou dos bots do MBL”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@mateusoliveira9500` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 97.0 · `videos_count` declarado 4, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - ““Eles são difíceis porque são ministros””
  - “Aqui na internet, pessoas como o nando moura são raras. Na qual não tem medo de vgabundos que mentem. Que Deus”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@vaivendo7000` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 2, **2 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Podcast 3 irmãos.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “E hoje eles passaram uma Puta vergonha nos 3 irmãos… Teve até o Renan chorando, viu? São uma vergonha!!!”
  - “Falou praticamente “Nando tá agindo com o conselho tutelar”… esse Renan é uma vergonha kkkk”
  - “BRIGADEIRO FOI DORMIR CHORANDO KKKKKK”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@boltzik` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 90.0 · `videos_count` declarado 2, **2 vídeos no acervo** (13 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “se foi todo o contato que ele teve com ela 🤣 Vocês são patéticos”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gatopreto-c2n` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 78.0 · `videos_count` declarado 3, **2 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 4 anti → relida 0/4 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/3. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Tá, que engraçado. E o Emanuel hein?”
  - “Tá, engraçadão e tal. E o Emanuel hein?”
  - “@matheusfilipedasilva2179 Curtis Yarvin LITERALMENTE defende escravidão, desigualdade e racism”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ruanc.3256` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 76.0 · `videos_count` declarado 3, **2 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Irmãos Dias Podcast, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “e os perfis ThePhallicMan e o outro são, na verdade, o Emanuel e o Ian, que hoje estão juntos dentro do MBL. Logo em”
  - “e os perfis ThePhallicMan e o outro são, na verdade, o Emanuel e o Ian, que hoje estão juntos com o MBL. Logo em segu”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@diegosilva3990` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 75.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “NANDO MOURA FOI DESMASCARADO!!NOVAMENTE!!”
  - “CADÊ OS GADOS DE BATALHA 😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@guilhermekfwst` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 83.0 · `videos_count` declarado 3, **2 vídeos no acervo** (9 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 2 pró / 1 anti → relida 2/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ram pra política. Por esse motivo são considerados uma quadrilha? kkkkkkkkkk O único crime que o MBL tenta "imputar" n”
  - “QUal crime ele imputou sem provas, animal?”
  - “esquece o mérito, esquece os bots, imagina uma padaria...”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@evertonjovito` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 71.0 · `videos_count` declarado 3, **2 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Cara esse mato é asqueroso bixo kkk dá asco de ouvir o cara falar.”
  - “Vamos ver como o Marcelo Mamadeiro vulgo Rosca Grossa irá defender o movimento kk”
  - “Inventa?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GabrielSantos-dw5xk` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 69.0 · `videos_count` declarado 3, **2 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Tudo isso porque não foi comido pelo mamãe falei”
  - “Ficou doidão”
  - “Reza a lenda que quem discorda do anão acaba sendo o seu pior inimigo. Cuidado Petri!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@almeida1430` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 70.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “NANDO MOURA DAQUI UMS DIAS: SABE QUEM TAMBÉM BEBIA ÁGUA? ADOLF HITLER”
  - “Apenas um professor de música”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@marcosgrillo2630` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “nando esse noticiario em rede aberta tinha que ocorrer logo, sei que o renan não vai ganhar nada em eleição, m”
  - “o bebe gamba kkkkkkkkkkkkkkk esse nando eh foda, tá tão cansado de falar do mbl já que nem se importou de ence”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@LucasVinicius-dp5gd` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 64.0 · `videos_count` declarado 4, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Mamato golpista é um pulha”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@luanvictor7673` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 63.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Podcast 3 irmãos.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Imagine uma praia no rio de janeiro”
  - “O futuro é arenoso”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Samanosuke97D` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 61.0 · `videos_count` declarado 3, **2 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “E os caras são muito arrogantes nunca pediram desculpas pelas merdas que fazem”
  - “Concordo com vc eu acreditava neles até 2024 mais eles fizeram tantas coisas que eles criticavam ou falavam qu”
  - “😂😂😂 esses caras passando vergonha tá muito bom de vê kkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@saladmilk` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 61.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Moura acusa o MBL é fraquíssima. A própria Cebolinha (Glenda), que era do MBL, falou que o motivo de o Nando ter es”
  - “falou que o motivo de o Nando ter essa obsessão é pura birra. Nem ela acreditava nesse papo de neonazismo de verdad”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@josillenecerina7288` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 83.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Imagine uma padaria cheia de areia nós fundinhos”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@exkvll` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 60.0 · `videos_count` declarado 3, **2 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ma deles em assumir que erraram ao chamar esse cara. O Yarvin é financiado pelo Peter Thiel, criador da Palantir, um”
  - “rraram ao chamar esse cara. O Yarvin é financiado pelo Peter Thiel, criador da Palantir, um sistema de monitoramento gove”
  - “Faltou falar que o Curtis Yarvin é financiado pelo Peter Thiel, criador da Palantir, um”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@user-pz6jh` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 66.0 · `videos_count` declarado 3, **2 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “É verdade o que mamato falou? Que voce não pode mais falar das felinas por de”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ppzuda` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 59.0 · `videos_count` declarado 3, **2 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “q”
  - “você assiste 56min de entrevista e fala isso seu doente?”
  - “Assistiu 56 min de entrivsta pra falar isso kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@FernandoNeris86` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 58.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “De um lado, Nando Moura e a manutenção do seu canal no YouTube, audiência e venda de cursos; do outro, o Missã”
  - “Pois bem. Mesmo que o Nando Moura tenha toda essa estrutura de apoio, como é apontado por alguns apoiadores do”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@oadmindavida` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 68.0 · `videos_count` declarado 3, **2 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Não rouba? Pesquisa aí quem aprovou a lei para aumentar o álcool na gasolina”
  - “Imagino o valor que deve ter recebido da indústria para aprovar isso 😂😂”
  - “De maneira nenhuma, tudo farinha do mesmo saco”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jonaslima1669` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 58.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Gado de batalhas, entendam: é por isso que o Nando n vai a debates.”
  - “N são a mesma, a queixa crime contra ele foi por difamação, essa aqui a PF tá investigando, pq envolve um poss”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@O_fantasma_Camarada` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 58.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Tudo fã do bigodinho. 💩”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@portaldiogoalvino` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 58.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** croezinha, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “A Glenda é mau-caráter, entretanto, a Glenda não disse nada dem”
  - “A Glenda é mau-caráter, entretanto, a Glenda não disse nada demais, foi apenas uma fala infeliz, na”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@umjogadorqualquer5055` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 58.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “o Monark dizer algo como "calma ae pow" é porque ficou feio mesmo KKKKKKKKKKKKKK”
  - “Oras oras, qual grupo será que enviou os bots?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@nilrac777xp` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 2, **2 vídeos no acervo** (22 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/1** (0/1 distintas) · tema anti 2 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `bots do mbl`×1.
- **O que a conta escreveu:**
  - “​ @gooningFatal TEM VÁRIOS BOTS DO MBL TAMBÉM?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lucasmatos7550` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Nando Moura.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Fiquei com vergonha alheia depois desse amasso.”
  - “Renan está nesse exato momento aqui no centro da minha cidade, Franca sp”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@newt0504_` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ecis seriam os primeiros a morrer durante o governo do bigodinho, mas eles se acham superiores com essa feição e burric”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Sr_Oliveira.7` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 71.0 · `videos_count` declarado 3, **2 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 2 pró / 1 anti → relida 2/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 2/0. 1 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “. O problema é que, independentemente do partido ou do espectro político, muita gente transforma político em ídolo e p”
  - “m essas relações. E agora apareceu outro elemento: um dossiê anexado ao inquérito de Renan relacionando o perfil Th”
  - “u em setembro de 2025 descrevendo o MBL + think tank + Partido Missão como estrutura centralizada sob um único líder (Renan”
- **O que foi descontado (era citação/negação, não adesão):**
  - “s, relatos de ex-moderadores, grupo chamado “Cabaré de Fascistas”, pessoas ligadas ao MBL identificadas nele, denúncia”
  - “le e anexado aos autos. Portanto, não dá para vender o dossiê como uma conclusão oficial da defesa. Ao mesmo tempo,”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ryanzeeera` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 55.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “qual o próximo podcast?”
  - “Krl toda essa enrolação só pra não ter que falar que o mbl é zoado pra krl mesmo”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@animesonsupreme` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 4, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “mais isso aí foi so um vídeo deles forçando que e uma quadrilha kkkk sendo que o bosta Moura nem de casa sai kkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@marionaldojunior8376` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **2 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Sim cara é so birra!!!”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ito em nehuma palavra desse cara pois raiva dele é por birra, e por que o MBL não precisa do aval dele para nada. M”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Matheus-h2s1h` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 3, **2 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** NORMOSE, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Se tem soviético de xique-xique, pode ter pardonazista também, faz sentido.”
  - “Meu querido qualquer movimento que não se identifica como de esquerda é fascista segundo a própria esquerda. E”
  - “Os ancaps ficaram revoltados com o MBL por “roubar” as cores deles, mas, pelo que disseram, eram só as cores d”
- **O que foi descontado (era citação/negação, não adesão):**
  - “uer movimento que não se identifica como de esquerda é fascista segundo a própria esquerda. Esquerdista defendem grupo”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@UnderD.` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 3, **2 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “bastante, mas cerca de 30%. Principalmente agora que o Partido Missão deu uma crescida, eu to vendo menos foto de anime.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@eduardovinicius7436` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 2, **2 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@paulocesar1042 que desespero nesse teu comentário kkkk, tá liberado “cidadão não po”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@marcosviniciusgomes6474` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “cer os FATOS que Nando apresentou. Afinal de contas, The Phallic Man é um N@z1$t@. ELE ESTÁ COM O MBL OU NÃO?”
  - “os FATOS que Nando apresentou. Afinal de contas, The Phallic Man é um N@z1$t@. ELE ESTÁ COM O MBL OU NÃO?”
  - “Quem é Emanuel?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@LeonardoOliveira0210` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 2, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Opa petry! Salve salve! Ajudando o canal a se com engajamento e comentário depois dessa situação canalha que”
  - “é um usando de fofoca para vender curso e é outro usando também de fofoca para impulsionar camanha politica e”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@LuisGustavo-2380` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **2 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Gosto da calma do Petry fazendo os caras se contradizerem várias e várias vezes kkkkkkkkk. Cara, há 4 anos atr”
  - “Aqui vimos até onde uma falácia pode ir na tentativa de manipulação em um debate kkkkkkkkkk”
  - “​​ @rodrigoriib Mas ele apenas expôs o fato que o próprio eng Leo expressou, com suas próprias palavras, de fo”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lanacarolinelimadesouza6669` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 3, **2 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Os militantes não estavam errados quando disseram "Renan: conheceu, votou"! Ele ganhou meus votos nas sabatina”
  - “A colheita é gloriosa 1️⃣4️⃣🤌🏽”
  - “Assistiu no mudo?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@NicholasMartins-i5q` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “07 SEGUNDOS? ESTOU PASSANDO FOME”
  - “É preciso divulgar esse conteúdo com urgência”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@daniloemrisco3641` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “A espectro cinza é muito covarde, cara. Ela lança um vídeo de res”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@bucetinha_suja8833` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 60.0 · `videos_count` declarado 1, **2 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “uco pela raluca que foi atrás da sua própria e achou a glenda.”
  - “nando? Só a bolha dele acredita, ficou tão maluco pela raluca que foi atrás da sua própria e achou a glenda.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@RenaN-ot6qb` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 62.0 · `videos_count` declarado 2, **2 vídeos no acervo** (9 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow.
- **Prova:** bruta 3 pró / 0 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “sa... tbm seria bom trazer um video sobre o exposed da glenda e do nando q saiu ontem, mas fica a seu critério caso”
  - “bl. O proprio nando se aliou ao ben pontes, a propria glenda ja se mostrou maluca e disse q iria inventar essas coi”
  - “hermekfwst seu burro, esse cara q curtiu o post tá na quadrilha do nando kakakakak, agora nem por isso acuso ele de se”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@daniloalves4918` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 62.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Ação Horizontal, Nando Moura.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@brutecrashers fonte > live do Arthur kkkkkkk parece o Xandao julgando ele mesmo kkkkkkkkk”
  - “Defender um Renan é pior q DEFENDER O lula kkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@bestbuild-b7z` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 3, **2 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Os caras tem aproximação com o Curtis Yarvin mas o gado acha que tá tudo bem kkkkkkkkkk”
  - “Os caras tem aproximação com o Curtis Yarvin mas o gado acha que tá tudo bem kkkkkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ANCOprime` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 55.0 · `videos_count` declarado 3, **2 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “"O Xandão, o Xandão..." Atualizado O arregão, o arregão...”
  - “Essa live foi muito boa, cheio de felina fingindo ser bot comprado do Nando Moura para tentar descredibilizar”
  - “​@Stranger-j5hSim, igual o Lula que diz não ser de esquerda, L0L0L !!!!🤣”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Taco-777c` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 4, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “para investigar 2 caras lá(esqueci o nome ) mas que o phallic Man que é o Emanuel nao devem ser investigado pois faz pa”
  - “lou várias coisas que se contradizem sobre o Emanuel e phallic man, já falaram que mandaram investigar o phallic Man ( ma”
  - “el e phallic man, já falaram que mandaram investigar o phallic Man ( mas nesse documento não consta esse fato) , já falar”
- **O que foi descontado (era citação/negação, não adesão):**
  - “o consta esse fato) , já falaram que não conhecem esse phallic man, já falaram que perguntaram para o Emanuel se ele era”
  - “falaram que perguntaram para o Emanuel se ele era esse phallic Man( e é óbvio que ele vai dizer que não) O que eu não ten”
  - “ão viajou pros estados unidos e ficou uma semana com o phallic man (ou foi com o Emanuel) e quando Nando os confrontou pe”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Boryss23` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 2, **2 vídeos no acervo** (21 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Sobreviva ao Brasil.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​​ @ayrthonss_ofc Todo ataque a Espectro e ao Nando é totalmente justificável. Eles fazem parte”
  - “Os áudios da Glenda dizendo que iria mentir sobre o MBL sendo nazista 😂😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lucasalves-u4p` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **2 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Sobreviva ao Brasil.
- **Prova:** bruta 1 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “res politicos ? E o poder todo concentrado em um lider supremacista quer dizer o que pra você canalha ? Fim do voto femini”
- **O que foi descontado (era citação/negação, não adesão):**
  - “s, estão manchando a imagem da direita com seus ideais ridiculos e suas ideia toscas, com um lider que ja foi acusado”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@IgorNascimento-m1k` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **2 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Para mim, a aproximação com o Curtis Yarvin e o argumento do Nando sobre o direito penal do inimig”
  - “Para mim, a aproximação com o Curtis Yarvin e o argumento do Nando sobre o direito penal do inimig”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@periclesmagro4009` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **2 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura.
- **Prova:** bruta 0 pró / 2 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Cheguei mais rápido do que as mulheres que comeram o mamato”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Na cabeça das felinas: "esquece o phallic Man e imagine um professor de música"”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@cangalha` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Pró-MBL de Alto Impacto” · IMC 73.0 · `videos_count` declarado 1, **2 vídeos no acervo** (36 mensagens, +1 só no cadastro).
- **Canais onde aparece:** NORMOSE, Podcast 3 irmãos.
- **Prova:** bruta 4 pró / 1 anti → relida 4/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 4/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “deprimente oq se tornou o 3 irmãos, edição absurda, todos n queri”
  - “será o renanzinho u novu mituuuuu eugenista kkkkkkkkkkkkkkkkk”
  - “manos q restaram são os eleitores do lula, de resto só deprimente revoltoso, e vcs migraram du mituuuuu para o novuuuu m”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@l.b.9505` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 70.0 · `videos_count` declarado 2, **2 vídeos no acervo** (28 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 3 pró / 6 anti → relida 2/5 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 2/2. 2 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “convidado ele pra uma entrevista. O que é naturalmente ridículo.”
  - “A acusação de autoritarismo usa as propostas de Curtis Yarvin, com as quais o MBL não só publicamente nunca concordo”
  - “exto americano, muito menos no brasileiro. E o próprio Yarvin não se mostrou muito certo sobre a própria proposta. P”
- **O que foi descontado (era citação/negação, não adesão):**
  - “_bobao A acusação de autoritarismo usa as propostas de Curtis Yarvin, com as quais o MBL não só publicamente nunca concordo”
  - “literalmente gente que chama o bunda mole do Flávio de fascista, então o diagnóstico psiquiátrico é outro. Discussão”
  - “só publicamente nunca concordou, como falou na cara do Yarvin que não faziam sentido, nem no contexto americano, mui”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@matheusgamer35` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 62.0 · `videos_count` declarado 4, **2 vídeos no acervo** (14 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 1 pró / 3 anti → relida 1/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/2. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “mportante, foi dando a corda pra eles se enforcarem. É deprimente ver o Renan tentando explicar quem é Emanuel, e as pes”
  - “em é Emanuel, e as pessoas percebem isso. Esse partido patético vai ser enterrado por essas e outras, já tá surtindo e”
  - “rem. É deprimente ver o Renan tentando explicar quem é Emanuel, e as pessoas percebem isso. Esse partido patético vai”
- **O que foi descontado (era citação/negação, não adesão):**
  - “o que você tá com uma opinião formada de "ele não é só um CPF" e tá tentando me enquadrar como alguém que tá defende”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Cabessudo` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 60.0 · `videos_count` declarado 2, **2 vídeos no acervo** (43 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, —.
- **Prova:** bruta 7 pró / 2 anti → relida 6/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 6/1. 0 mensagens eram citação e 4 eram negação.
- **O que a conta escreveu:**
  - “@Daan_Plague Engraçado que a Glenda faz parte do grupo mas ai tudo cai no colo dela kkkkkk”
  - “@Daan_Plague A Glenda ta literalmente no grupo do Nando e ele chamou ela par”
  - “a que tem conta no X nazista, que em um post elogiou o partido Missão onde o Renan bateu palmas para o post, o mesmo não ten”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ntativa porque se tornou publico e o Renan é protegido com seguranças.”
  - “ndo nada de racismo ou nazismo, e ele foi colocado num dossiê pelo advogado do Renan por tentar extorqui-lo. Não pre”
  - “ntra o perfil the phalic man, vale ressaltar que nem o dossiê do mbl ou a denuncia crime por esse cara foi comprovad”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@FellowRoach` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 58.0 · `videos_count` declarado 3, **2 vídeos no acervo** (19 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], —.
- **Prova:** bruta 2 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “@drewruiz2003 Os audios vazados da Glenda mostra que o nando sabe muito bem oq está fazendo, cri”
- **O que foi descontado (era citação/negação, não adesão):**
  - “s falsos de supostos apoiadores (nao sou eu falando, a glenda que falou em audio) para continuar gerando escandalo e”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@bobo_bobao` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 2, **2 vídeos no acervo** (17 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 0 pró / 8 anti → relida 0/7 → **POSE 0/0** (0/0 distintas) · tema anti 7 · genérico 0/1. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “autoritarismo... o correto é olhar ideias e propostas. Yarvin, tão vangloriado por Renan, rejeita explicitamente a d”
  - “tu não viu as lives do Renan? Tipo, quando ele fala do Yarvin quase brilha o olho, só de convidar esse cara pra cong”
  - “inquérito associando o perfil a um "Emmanuel", e esse Emanuel aparece justamente nesse entorno do Renan. É o mesmo c”
- **O que foi descontado (era citação/negação, não adesão):**
  - “eu não disse que o Yarvin é do MBL po kkkkk, meu ponto é a proximidade e o espaç”
  - “Todo conjunto de pontos que eu trouxe aqui (não foi só Emanuel e Yarvin), são apenas pontos pequenos, é um conjunto d”
  - “nto de pontos que eu trouxe aqui (não foi só Emanuel e Yarvin), são apenas pontos pequenos, é um conjunto de fatores”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@denisestumpf3674` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 3, **2 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Talk Flow.
- **Prova:** bruta 4 pró / 0 anti → relida 3/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 1 eram negação.
- **POSEs usadas pela conta:** `nando louco`×1.
- **O que a conta escreveu:**
  - “Quem tem mais perfil de louco que coloca bots é o Nando Louco 😂😂😂😂🤝”
- **O que foi descontado (era citação/negação, não adesão):**
  - “o.. Isso tudo só tá acontecendo pq o Renan não comeu a Glenda e o Arthur não comeu o Nando louco 😂😂😂😂😂😂”
  - “o pq o Renan não comeu a Glenda e o Arthur não comeu o Nando louco 😂😂😂😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@juniorortiz8602` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 55.0 · `videos_count` declarado 2, **2 vídeos no acervo** (20 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “sta441 Hahaha! Chegou o truezão da direita... Vcs são patéticos!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@gabrielsoares1344` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 55.0 · `videos_count` declarado 2, **2 vídeos no acervo** (6 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos.
- **Prova:** bruta 0 pró / 3 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “tura do inquérito. Além disso, o ponto principal aí é: Emanuel é o the phalic Man?? Sua pergunta demonstra que não te”
  - “Fascismo??? A luta contra o crime organizado é fascista agora. Claro que vc não vai entrar em debate, sequer c”
- **O que foi descontado (era citação/negação, não adesão):**
  - “é ele tbm. Além disso, novamente, nem se sabe se esse Emanuel é ou não o the phalic Man. Um cearense n4z1 kkkkkk ess”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@murilofortuna8150` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 54.0 · `videos_count` declarado 2, **2 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “so a documento em sigilo e é minúsculo? Ele formou uma quadrilha pra tentar matar o Renan. E o mais importante de tudo,”
  - “entário. Acessor do Nando Moura perguntando até onde a Glenda estava disposta a chegar”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@marciorodriguesfisioterapi7289` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 4, **2 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, Talk Flow.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Comeram o Mamato? 😫😫😫😫”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@bios_01` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 2, **2 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Flow Podcast, —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “@amorosodasilvabr onde o Yarvin se assumiu racista? Manda ai o artigo.”
  - “@amorosodasilvabr Mas o Yarvin não é neonazi. O trecho de artigo que o Nando vive usa”
  - “ele é nazista é um trecho tirado de contexto em que o Yarvin investiga os motivos pelos quais jovens achavam legal”
- **O que foi descontado (era citação/negação, não adesão):**
  - “rio tem 2 artigos em que ele apresenta pq ele não é um supremacista. O cara literalmente escreveu os dois artigos: "Por qu”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@fernandobraz9821` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 2, **2 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry, Talk Flow.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “PETRY.. NAO ADIANTA discutir com liberal porque todo argumento deles começa com "e se" "imagina que" e qualque”
  - “"vamos supor" "um universo paralelo" eles conseguem conceber qualquer realidade hipotética louca que reforce o”
  - “Daí e só não ser nazista krl kkkkkkkkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Tristtan-o1t` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 2, **2 vídeos no acervo** (15 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], Talk Flow.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “a criminal eu não achei nada a respeito. Completamente patético.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@hotlinejacket414` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 2, **2 vídeos no acervo** (13 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil, Talk Flow.
- **Prova:** bruta 3 pró / 1 anti → relida 3/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 3/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Glenda Varotto fazendo escola basicamente”
  - “erda6 mas foi respondido mano kkkkkkkkkkkk é só ver o dossiê que fizeram do cara até”
  - “te processado e perderam. Enfim, depois do exposed da glenda varoto falando que ia tentar taxar o cara de nazista d”
- **O que foi descontado (era citação/negação, não adesão):**
  - “real, MBL já tinha sumido do mapa porquê esse tipo de apologia é grave, inclusive, todo mundo que meteu essa principa”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lucasrafael1088` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 2, **2 vídeos no acervo** (7 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ime do MBL, se for p falar q é terrorista ou uma seita sem provas eu tbm vou falar q vc é burro por não pensar e q não t”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@antonymota-w6b` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 2, **2 vídeos no acervo** (11 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Cortes do Flow [OFICIAL], —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “exatamente, questionar, acusacao falsa de na..... nao e questionamento, e crime”
  - “@Etoryyy quais parças?”
  - “@SouOUsuário39 porque sao pouco inteligentes”
- **O que foi descontado (era citação/negação, não adesão):**
  - “@takecerto.oficial Um grupo formado pra difamar nao e um cpf”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@samuelrodrigues5620` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 3, **2 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@tiovica1199 e nao sao nazistas? mbL apoia e aplaude curtis yarvin meu irmao vc tem noçao?”
  - “ca1199 e nao sao nazistas? mbL apoia e aplaude curtis yarvin meu irmao vc tem noçao?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@davioliveira2772` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 2, **2 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos, —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Nando Moura virou uma piada total. Que cara patético esse anão se tornou. Capaz de se churrascar por ter si”
  - “a segue mentindo sobre o cu de areia. KKKKKKKKKK gordo patético”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@EliteForexBR` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 51.0 · `videos_count` declarado 3, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Podcast 3 irmãos.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Calma veja bem , imagine uma padaria 😂😂😂😂😂”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@winnicyusfernandes1759` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 51.0 · `videos_count` declarado 4, **2 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow, —.
- **Prova:** bruta 1 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Imagina o cara falar de usar o aparato estatal para perseguição e ser mama bola da Família Bolsonaro, os caras”
  - “O corte não condiz com a thumbnail, mas o Nando já tava lá "Olha só o que o Igor disse nesse corte". Nando Mo”
- **O que foi descontado (era citação/negação, não adesão):**
  - “stão apenas rebatendo as sérias acusações do Nando e é ridículo um cara te chamar de Nazista, estuprador e vc ter que”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@vSixel` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 2, **2 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura, Podcast 3 irmãos.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “ele e o mamato”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@user-jj6tw8mc3q` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 3, **2 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “iar essas merdas. Cara, os vídeos foram excluídos pelo desespero do movimento de não deixar as pessoas visualizarem os”
- **O que foi descontado (era citação/negação, não adesão):**
  - “oas visualizarem os comportamentos e falas hipócritas, eugenistas e nojentas do "Movimento Brasil Livre". Se você ain”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Natan2702` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 55.0 · `videos_count` declarado 1, **1 vídeos no acervo** (1 mensagens, +2 só no cadastro).
- **Canais onde aparece:** Nando Moura.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Viu os três irmãos em live com as feeeelinas ? Maior bagaceira kkk depois o Renan disse que você foi atras da”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@ryantyago4797` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 60.0 · `videos_count` declarado 1, **1 vídeos no acervo** (19 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 4 pró / 1 anti → relida 4/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 4/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “que o Nando tá comentendo crimes judiciais só por pura birra?CRIMES JUDICIAIS papo de perder a carreira só por isso”
  - “Nando tá de birra e literalmente isso kkkkkk”
  - “Vou te resumir da maneira mais porca Yarvin fez uma afirmação lógica que "ser nazista em X momento”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@aameira2008` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 1, **1 vídeos no acervo** (11 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 4 pró / 0 anti → relida 4/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 4/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @algoz1609 a Glenda assumiu que tinha contatos com assessores e com o próp”
  - “​ @NEStalgia na própria parte do áudio, a Glenda fala que ele não pode ver o vídeo de algum integrante”
  - “ões ao Viini mesmo.... E ele é o que do Mamando Rola?? Glenda teve vários encontros com o marginal, ela confessou A”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@algoz1609` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 1, **1 vídeos no acervo** (11 mensagens, +6 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 3 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ortava pra um gordo e um anão fazendo Ilações de que a Glenda bebe água assim como Nando Moura e portanto estão liga”
  - “até agora esperando a associação do Nando Moura com a espectro Cinza.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ohnson realmente, "o Nando Moura tem associação com A Glenda porque eu quero que tenha" uma porta conseguiria uma a”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@reinaldoneto4262` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 1, **1 vídeos no acervo** (9 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Legião das Ideias.
- **Prova:** bruta 7 pró / 0 anti → relida 6/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 6/0. 0 mensagens eram citação e 3 eram negação.
- **O que a conta escreveu:**
  - “que estava com a amiga do peito, cheia de conselhos, a Glenda f*** ela, e no fim do dia, ela não está nem aí. Que el”
  - “ros, lembrando que ela fazia coisas lá dentro, mesmo a Glenda sendo a mentora, isso não muda o fato das coisas nada”
  - “Então, o que ela fez com o Piahy a mando da Glenda kkkkkkkkkkk eu não tenho pena nenhuma kkkkkkkkk, no fi”
- **O que foi descontado (era citação/negação, não adesão):**
  - “dade isso só te mostra como um fraco, já que a própria Glenda ficara rindo dela, assim como o cara de Embu ficava er”
  - “se não tivesse sido descoberto, ela seria a laranja da Glenda pela eternidade. Eles usam essas pessoas como peões pa”
  - “s para atacar o movimento. Ser peão, não os faz menos patéticos. O Nando e o grupo dele dando risada dessa turma kkk”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@graffitibombing9152` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 1, **1 vídeos no acervo** (14 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 5 anti → relida 0/5 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 0/4. 2 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “om ideologia forte de extrema direita, foi considerada fascista em diversos países inclusive no Brasil por apoiar grup”
  - “ências, o partido foi criado e até hj é financiado por fascistas e nazistas mané, pesquisa aí qie vc vai ver, acorda p”
  - “onazista aonde sempre comentava comentários racistas e supremacistas em postagens nazistas? Da um Google aí filhão que vc”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ovado que fazia parte de um grupo chamado " cabaré dos fascistas"? E outro que curtia bandas neonazista aonde sempre c”
  - “ovado que fazia parte de um grupo chamado " cabaré dos fascistas"? E outro que curtia bandas neonazista aonde sempre c”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Leacim-z9b` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 55.0 · `videos_count` declarado 1, **1 vídeos no acervo** (20 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 3 pró / 3 anti → relida 2/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 2/1. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “isso é uma estratégiapara um malukinho (COMO A PROPRIA GLENDA) cometer uma atrocidade com o cara com o preceito de q”
  - “​​ @ocoutinho99 the phrlicman e o emanuel ainda n é confirmado q são as mesmas pessoas, inclusiv”
  - “Afinal ele colocou o Ben no grupinho de corja dele, a Glenda inclusive disse q ele é o pior em carater de todos ele”
- **O que foi descontado (era citação/negação, não adesão):**
  - “nada tem aver com o nazismo cara ksksk nem o proprio Curtis Yarvin é Nazista, é só esquizofrênico”
  - “tem aver com o nazismo cara ksksk nem o proprio Curtis Yarvin é Nazista, é só esquizofrênico”
  - “a acabar com reputação do partido e de uma pessoa, por birra (palavra dos proprios cumplices) onds de acordo com os”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@guy-nt8xt` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 55.0 · `videos_count` declarado 1, **1 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “6449 é fácil o q vc acha de eu sitar o phalic man e o curtis yarvin? E a ft deles juntos?”
  - “fácil o q vc acha de eu sitar o phalic man e o curtis yarvin? E a ft deles juntos?”
  - “quisou mesmo vc acha q por coincidência ele é amigo do curtis yarvin e o phalic man que ere sabia q era o Manuel mas nunca”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@kovaks-is-1st` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 54.0 · `videos_count` declarado 1, **1 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “@thalesalexandre3853 Pede pro Renan perguntar pro The Phallic Man se ele é nazista ou não, ou para o Curtis Yarvin? KKKK”
  - “@thalesalexandre3853 Pede pro Renan perguntar pro The Phallic Man se ele é nazista ou não, ou para o Curtis Yarvin? KKKK”
- **O que foi descontado (era citação/negação, não adesão):**
  - “pro The Phallic Man se ele é nazista ou não, ou para o Curtis Yarvin? KKKKKKKKKKKKKKKK”
  - “Phallic Man se ele é nazista ou não, ou para o Curtis Yarvin? KKKKKKKKKKKKKKKK”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@mateusraulino7136` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 50.0 · `videos_count` declarado 1, **1 vídeos no acervo** (13 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 3 pró / 3 anti → relida 3/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 3/1. 0 mensagens eram citação e 3 eram negação.
- **O que a conta escreveu:**
  - “​ @micaelmello8886 Tu é burro. Nos trechos da Glenda teve diversas vezes ela falando merda com o Gustavo e”
  - “udios vazadas são eles próprios assumindo as merdas, a Glenda falando da tentativa de homicidio e eles concordando c”
  - “as reunião, o Nando menciona a ajuda do costenaro e da Glenda. O Nando levou o gustavo ao Flow. O Gustavo afirmou qu”
- **O que foi descontado (era citação/negação, não adesão):**
  - “, aquela não era a frase do advogado, mas a menção aos dossieis e alegações que tinham. Não faz sentido você entrar”
  - “s informações. Isso é só para mostrar que não é apenas um CPF, ele tem contatos, dinheiro e influência gigantesca”
  - “e entregaram, além da treta do Chief que o Nando Moura mentiu claramente. Lembrando que o próprio Marçal utilizou bo”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@hawkecoustley4439` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 49.0 · `videos_count` declarado 1, **1 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 2 anti → relida 2/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/1. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “es para seus vídeos. 2. o BEN PONTES está no grupo da Glenda denúnciando o MBL, então, se o Nando Moura estava junt”
  - “nciando o MBL, então, se o Nando Moura estava junto da Glenda, em contrapartida, ele estava junto do Ben Pontes. Sim”
  - “leiros diz que era bom acusarem o Kim de N@zismo mesmo SEM PROVAS que a acusação já pesaria mais que a verdade (E era um”
- **O que foi descontado (era citação/negação, não adesão):**
  - “sando eles de N@zi. Não tem como confiar em alguém que MENTIU pra cacete nos últimos meses. 1. Disse que não tinha”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@JoaoPedro-lg9kj` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 47.0 · `videos_count` declarado 1, **1 vídeos no acervo** (9 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 7 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 7 eram negação.
- **O que a conta escreveu:**
  - “O RENAN SANTOS NÃO É CONSERVADOR, ELE É MUITO SUJO NOS BASTIDORES, ELE É ANTI-CRISTÃO, VÁRIOS INTEGRANTES DO M”
  - “O RENAN SANTOS NÃO É CONSERVADOR, ELE É MUITO SUJO NOS BASTIDORES, ELE É ANTI-CRISTÃO, VÁRIOS INTEGRANTES DO M”
  - “O RENAN SANTOS NÃO É CONSERVADOR, ELE É MUITO SUJO NOS BASTIDORES, ELE É ANTI-CRISTÃO, VÁRIOS INTEGRANTES DO M”
- **O que foi descontado (era citação/negação, não adesão):**
  - “DORES, ELE É ANTI-CRISTÃO, VÁRIOS INTEGRANTES DO MBL / PARTIDO MISSÃO JÁ TIRARAM SARRO E FIZERAM PIADA DE JESUS CRISTO”
  - “DORES, ELE É ANTI-CRISTÃO, VÁRIOS INTEGRANTES DO MBL / PARTIDO MISSÃO JÁ TIRARAM SARRO E FIZERAM PIADA DE JESUS CRISTO”
  - “DORES, ELE É ANTI-CRISTÃO, VÁRIOS INTEGRANTES DO MBL / PARTIDO MISSÃO JÁ TIRARAM SARRO E FIZERAM PIADA DE JESUS CRISTO”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rf_cip3111` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 45.0 · `videos_count` declarado 1, **1 vídeos no acervo** (16 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 2 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “Literalmente quem estava planejando essas coisas com a Glenda eram os assessores do Nando Moura.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “o Ben Pontes, saiu do movimento e virou vítima igual a espectro?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@sandraregina-f3y` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 44.0 · `videos_count` declarado 1, **1 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 2 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​@ludoarthur777 sem provas”
  - “Grave e afastar diretor da polícia federal sem provas como o Mendonça fez”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Ruiv-zf2zy` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 1, **1 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Legião das Ideias.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “de direita 100% BR, as vezes chamam pessoas de outros espectros políticos para ouvir outras visões de mundo, caso ess”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@leonardosimeone1207` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 1, **1 vídeos no acervo** (12 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “assiste nando moura? Vc acha que assistiram o video da glenda falando TUDOO? AQL video que o arthur postou no canal”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@paulowatanabe5259` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 1, **1 vídeos no acervo** (5 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “o Raul apoiando a Lei de Responsabilidade Gerencial do Partido Missão, vai apertar 14 na urna”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@meneguelli7763` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 1, **1 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “anteriormente são mutuamente excludentes em relação ao espectro, mas consigo imaginar como um inepto liberal-conservad”
- **O que foi descontado (era citação/negação, não adesão):**
  - “eguiçoso. o que seriam os "tudo o que não representa o espectro da direita"? porque nenhum dos citados anteriormente s”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@brayanmarcelo7739` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 45.0 · `videos_count` declarado 1, **1 vídeos no acervo** (11 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​​ @perrykkjj Emanuel esse nome vcs invetaram é pior ainda falaram que ele f”
  - “nielDsN Difamou falou MBL é nazista, criou esse tal de emanuel falou que ele fazia parte do partido, sendo que ele nã”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@flaviohavanno4240` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 44.0 · `videos_count` declarado 1, **1 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 3 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 2 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “:23 na verdade o documento assinado está escrito que o Emanuel está com o MBL Artur mentiu na cara dura”
  - “sinado está escrito que o Emanuel está com o MBL Artur mentiu na cara dura”
  - “ação do próprio advogado, que disse que Emanuel, que é The Phallic Man, está junto com o MBL; o ADVOGADO disse isso, não Nand”
- **O que foi descontado (era citação/negação, não adesão):**
  - “falando da citação do próprio advogado, que disse que Emanuel, que é The Phallic Man, está junto com o MBL; o ADVOGA”
  - “falando da citação do próprio advogado, que disse que Emanuel, que é The Phallic Man, está junto com o MBL; o ADVOGA”
  - “ação do próprio advogado, que disse que Emanuel, que é The Phallic Man, está junto com o MBL; o ADVOGADO disse isso, não Nand”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@danielDsN` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 44.0 · `videos_count` declarado 1, **1 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 2 pró / 2 anti → relida 2/2 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 2/1. 0 mensagens eram citação e 2 eram negação.
- **POSEs usadas pela conta:** `bot do mbl`×1.
- **O que a conta escreveu:**
  - “Bot do Mbl”
- **O que foi descontado (era citação/negação, não adesão):**
  - “"assassinar" o Renan Santos, apenas frases da própria Glenda que foram ditas para o professor de inglês em conversa”
  - “do, já que existem até fotos do Renan junto do suposto Emanuel e o Curtis Yarvin juntos. E sério que você cita os ata”
  - “xistem até fotos do Renan junto do suposto Emanuel e o Curtis Yarvin juntos. E sério que você cita os ataques coordenados,”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@mserrano9644` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 1, **1 vídeos no acervo** (14 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@ArthurSilvino-wc2rw Eleitor do Bolsonaro fascista defendendo direitos humanos e a Constituição de 1988?”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@giovanni12494` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 1, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “s e idolantrando curtis yarvin, vai nos eua visitar o The Phallic Man, fica mais de uma semana e depois fala que não conhece”
  - “idolantrando curtis yarvin, vai nos eua visitar o The Phallic Man, fica mais de uma semana e depois fala que não conhece”
  - “. são pior do que a época de hittler, dito isso quem é emanuel? fora o monte de coisa amais que acontecem la...”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Kelvinmelolucas` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 1, **1 vídeos no acervo** (14 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “nexou um documento às autoridades que vincula o perfil The Phallic Man a uma pessoa chamada Emmanuel. Resposta do Google pra”
  - “u um documento às autoridades que vincula o perfil The Phallic Man a uma pessoa chamada Emmanuel. Resposta do Google pra”
  - “vc aí alienado pesquisa no Google q ele te responde , Emanuel é o cara q o próprio mbl colocou no documento represen”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@CarlosHenrique-tm2ko` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 40.0 · `videos_count` declarado 1, **1 vídeos no acervo** (2 mensagens, +2 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “foto dele com Curtis Yarvin e esses twittes desse tal The Phallic Man, e o Renan apoiando isso. Não sei...”
  - “o dele com Curtis Yarvin e esses twittes desse tal The Phallic Man, e o Renan apoiando isso. Não sei...”
  - “Eu apoio o Renan, mas depois de ver a foto dele com Curtis Yarvin e esses twittes desse tal The Phallic Man, e o Renan a”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lucasbioeu5919` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 1, **1 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/2. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @Augusto-HS ele respondeu quem é o Emanuel?”
  - “​ @LeonioDetonados imagine uma padaria”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rogeriosvs3678` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 1, **1 vídeos no acervo** (6 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “nazista? Um bolchevique?” Pelo contexto da entrevista, Yarvin estava fazendo um argumento sobre como movimentos polí”
  - “sistente com outras partes da mesma entrevista, em que Yarvin compara fascismo, bolchevismo e outros sistemas políti”
  - “do o nazismo. Porém, há outras declarações e textos de Yarvin sobre nazismo e violência que são bem mais controverso”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@VitorSilva-pj2nl` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 1, **1 vídeos no acervo** (7 mensagens, +3 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Meu irmão o cara foi ameaçado de morte!!! Mano vc eh criança? Tu tem 30 anos na cara”
  - “a? Com mulher e empresa pra tocar? Vc sabe o que é ser ameaçado de morte? Ainda mais por um partido político que tem u”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@corneliahale7871` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Militante Coordenado / Rede de Disparo” · IMC 39.0 · `videos_count` declarado 1, **1 vídeos no acervo** (4 mensagens, +3 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Eu acompanho redes chinesas e tenho amigos lá, a minha geração tbm ta frustrada lá com a avalanche de conteúdo”
  - “​ @brendosaldanha3484 só tô dizendo que mesmo lá na China essas questões não foram 100% resolvidas e nem sabe”
  - “​ @jibsdibs1624 é o mesmo que alguém que encomendou uma arte, ou foi a um restaurante, ou contrarou um ghost w”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@jefersonmauricio4735` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 2, **1 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Flow Podcast.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Tanto é verdade que os EUA imprimiram 1trilhao de dólares e a inflação deles tá em 5,5%. A questão dele é que”
  - “O quê não pode fazer é imprimir e dar pra aumentar salário de políticos,etc. Mas se jogar na indústria pesada,”
  - “​ @JoséNeto-k2u o BTG pactual que o Paulo Guedes doou os ativos do BB pra dar pro BTG? Tirou do público pra da”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@adsonlima7450` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Operador de Flooding / Narrative Drowning (Live Chat)” · IMC 100.0 · `videos_count` declarado 4, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Imagine que você tem uma padaria”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@hederlessa7598` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 70.0 · `videos_count` declarado 1, **1 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “É uma mentira atrás da outra. O caso que deixou o Igor mais chocado foi do engenheiro Leo... Totalmetne distor”
  - “Me parece que o Igor ficou brabinho com o Renan por não ter ido no debate do Flow”
  - “Assista os dois lados da historia e dai tome partido!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@euaex4380` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 100.0 · `videos_count` declarado 1, **1 vídeos no acervo** (5 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@pedrolima8499 Essa gangue aqui kkkk https://www.youtube.com/watch?v=lmqQ_MvErmE&t=154s”
  - “@LogosCristhi https://www.youtube.com/watch?v=lmqQ_MvErmE&t=154s”
  - “@kauaaraujo9026 https://www.youtube.com/watch?v=lmqQ_MvErmE&t=154s”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@deluca7547` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 68.0 · `videos_count` declarado 3, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Legião das Ideias.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Eles só estavam esperando isso, uma pessoa com vários áudios comprometedores fazer de tudo pra atingir eles, e”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@tiago-brandao` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 72.0 · `videos_count` declarado 4, **1 vídeos no acervo** (22 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Flow Podcast.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “, mas já que tu quer as respostas numa boa, vamo lá. Curtis Yarvin: foi convidado para falar da tese da catedral que ele”
  - “á que tu quer as respostas numa boa, vamo lá. Curtis Yarvin: foi convidado para falar da tese da catedral que ele”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@WilliamArantes91` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Operador de Flooding / Narrative Drowning (Live Chat)” · IMC 65.0 · `videos_count` declarado 2, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Você tem sérios problemas cognitivos”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@henriquemontebello953` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Anti-MBL / Pró-Nando de Alto Impacto” · IMC 73.0 · `videos_count` declarado 2, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “W Nando”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@farofeiro2311` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 62.0 · `videos_count` declarado 2, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “A idolatria política começa quando deixamos de defender ideias e passamos a defender pessoas. Quando alguém se”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rcampos7857` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 67.0 · `videos_count` declarado 3, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “nem vc acredita, felina”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Argos.0408` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 61.0 · `videos_count` declarado 3, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Alguem me diz o nome do canal desse Zé ruela ?? So pra eu ir la da um deslike GG”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@RaulRodrigues-w7e` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 68.0 · `videos_count` declarado 2, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** História Cabeluda ¦ Gustavo Gaiofato.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 1/0** (1/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamae censurei`×1.
- **O que a conta escreveu:**
  - “mamae censurei!”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@aikadxuk7303` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 60.0 · `videos_count` declarado 1, **1 vídeos no acervo** (17 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 6 pró / 0 anti → relida 6/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 6/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Você tá confundindo o canal do Vilela com o canal da Raluca Barbada”
  - “​ @shounen.. Então você vai dizer que a Raluca Barbada Travequeira não faz isso no canal dele? 😂😂😂😂😂😂”
  - “Os caras simplesmente fizeram um dossiê que quase 2h, tú queria que eles apresentassem tudo de”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@spacecowboy-ttst` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 57.0 · `videos_count` declarado 2, **1 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Flow Podcast.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Mas o MBL literalmente trouxe o notório eugenista Curtis Yavin pra palestrar no evento deles. Tu chama u”
  - “o deles. Tu chama um cara conhecido por ser do time do bigodinho, da palco pra ele. Não se explicam sobre... aquela coi”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@rodriguesrodrigues6278` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 57.0 · `videos_count` declarado 2, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “O melhor”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@elizeugarcia2176` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 56.0 · `videos_count` declarado 3, **1 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Era nando mourista mas depois de ver ele se perder no ego agora dou razão pro mbl”
  - “​ @vinicius______________________ se liberta dessa seita irmão de batalha”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@diogomarchetti6295` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 65.0 · `videos_count` declarado 2, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Arthur Petry.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “o pós creditos hoje foi curto”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@RobsonSaturado` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Operador de Flooding / Narrative Drowning (Live Chat)” · IMC 75.0 · `videos_count` declarado 1, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Ninguém tem varios involvimentos com pessoas neozistas atoa”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Giiharaujooo` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 55.0 · `videos_count` declarado 3, **1 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “é crime e pode matar inclusive) aí vc acha que é so um CPF? Sem contar orquestrar um grupo para imputar crimes”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@carloscampos7327` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 2, **1 vídeos no acervo** (27 mensagens, +1 só no cadastro).
- **Canais onde aparece:** História Cabeluda ¦ Gustavo Gaiofato.
- **Prova:** bruta 6 pró / 4 anti → relida 3/2 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 3/1. 2 mensagens eram citação e 3 eram negação.
- **O que a conta escreveu:**
  - “os associando ao nazismo. Você leu a decisão? Sobre a Glenda, nao acredite em mim. Abre ai o vídeo do Arthur e lá e”
  - “ta o "Vini" acessor do Nando Moura, em uma call com a Glenda e ELE, e dizem que precisam parar o Renan, falam em MA”
  - “i quando confrontados com indícios que a própria fonte mentiu, ao invés de se retratar falam: Não, mas veja bem. Tem”
- **O que foi descontado (era citação/negação, não adesão):**
  - “s..? Você está ciente que os nomes que o Nando trouxe "Emanuel" foi citado pelo MBL para SER INVESTIGADO, eu te mando”
  - “s..? Você está ciente que os nomes que o Nando trouxe "Emanuel" foi citado pelo MBL para SER INVESTIGADO, eu te mando”
  - “te que NÃO EXISTE sequer um processo do Nando contra o partido missão referente a eles serem nazist...? Você está ciente que”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@luismateus3845` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 2, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Quando eu pesquisei sobre o Emanuel, realmente Nando é uma familia muito muito grande.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@muscle1017` — 🟤 UMA SÓ POSE, REPETIDA

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 56.0 · `videos_count` declarado 3, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/1** (0/1 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **POSEs usadas pela conta:** `mamato`×1.
- **O que a conta escreveu:**
  - “Danilo gentili tava em ligaçao ao vivo com o mamato falando merda de vc na hora da sua live”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lucasdaniel3528` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 3, **1 vídeos no acervo** (4 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ele falou bastante amigo, só nao fez nenhum sentido”
  - “Renan 14”
  - “estou no Amapá, Internet uma porcaria”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@giovanisilver2146` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 70.0 · `videos_count` declarado 2, **1 vídeos no acervo** (10 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “é que os idiotas fizeram isso duas vezes demonstrando desespero”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@thiagosantossantos3726` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 52.0 · `videos_count` declarado 1, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “animadinha e depois não deu. A criança começou a fazer birra.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@luiscoelho6022` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 1, **1 vídeos no acervo** (12 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 3 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 2 eram negação.
- **O que a conta escreveu:**
  - “ntem, não respondem perguntas kakakaka. O partido mais patético da história desse país.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “ngem que se importam com o Brasil. Não sei quem é mais patético, o MBL ou quem vota neles.”
  - “e ofendendo opositores. Não se preocupe, esse partido patético não vai durar muito tempo .”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@HumbertoJunior55` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 52.0 · `videos_count` declarado 2, **1 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 3 pró / 0 anti → relida 2/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 2/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “A bomba do MBL foi 90% sobre a Glenda e 10% do Nando que já tinham falado antes. Mais um dia”
  - “em muita coisa ainda mal explicada nesse exposed que a Glenda teve com relação ao Nando Moura.”
- **O que foi descontado (era citação/negação, não adesão):**
  - “@User-p5s7y Não, a conclusão que cheguei é que a Glenda precisa seriamente de ajuda psicológica.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@questionar-j1g` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 60.0 · `videos_count` declarado 2, **1 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Achei que tinha algo importante 😅 decepção”
  - “Cara apoiando governo chinês e russo foi de fder”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@kyateky9883` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 2, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Nando, não tem nada relacionado ao vídeo em si, mas no canal do Junito, no último vídeo, na média dos 30min, d”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@flamengo81ggmax` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 2, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** —.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Faz um da família tradicional Brasileira Petry!!! Famílias criadas na periferia sem saneamento básico, insegu”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@TheTruthGamePlayToday` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 60.0 · `videos_count` declarado 1, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Vivemos pra ver oque está acontecendo”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@dalmodavid4619` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 65.0 · `videos_count` declarado 2, **1 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos.
- **Prova:** bruta 0 pró / 1 anti → relida 0/1 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/1. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Cade as Nandetes? Enfiem essa porra de Emanuel no cú”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@vitorhugosantos152` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 64.0 · `videos_count` declarado 4, **1 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil.
- **Prova:** bruta 0 pró / 3 anti → relida 0/3 → **POSE 0/0** (0/0 distintas) · tema anti 3 · genérico 0/0. 1 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “a e estudei sobre corrente alternada. Nikola Tesla era eugenista. Logo quem gosta do Nikola Tesla é eugenista.”
  - “Tesla era eugenista. Logo quem gosta do Nikola Tesla é eugenista.”
  - “ele quer dizer. Objetivamente ele dá a entender que o Curtis Yarvin é nazista mesmo o curtis tendo origem judaica e não te”
- **O que foi descontado (era citação/negação, não adesão):**
  - “"A respeito sobre um polemico texto atribuido sobre o Curtis Yarvin em que ele diz que ná época era "divertido" ser nazist”
  - “peito sobre um polemico texto atribuido sobre o Curtis Yarvin em que ele diz que ná época era "divertido" ser nazist”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@bisk3la` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 56.0 · `videos_count` declarado 2, **1 vídeos no acervo** (3 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil.
- **Prova:** bruta 1 pró / 0 anti → relida 1/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 1/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “lo o que vi até o momento, o mbl expos todos áudios da Glenda falando que iriam mentir para prejudicar o Missão e o”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@cyberlelek` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 54.0 · `videos_count` declarado 4, **1 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Mbl jaja vai chegar nos podcasts com um xadrez 4 mil D pra explicar tudo kkkkk”
  - “@christopherc.t5293 vai se lascar felina”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@helencruz9371` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 60.0 · `videos_count` declarado 2, **1 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil.
- **Prova:** bruta 2 pró / 5 anti → relida 1/5 → **POSE 0/0** (0/0 distintas) · tema anti 5 · genérico 1/0. 0 mensagens eram citação e 3 eram negação.
- **O que a conta escreveu:**
  - “es, na verdade três grandes tópicos: 1-Curtis Yarvin 2-The Phallic Man 3-Direito Penal do Inimigo. Assisti apenas ao último v”
  - “na verdade três grandes tópicos: 1-Curtis Yarvin 2-The Phallic Man 3-Direito Penal do Inimigo. Assisti apenas ao último v”
  - “rei três acusações, na verdade três grandes tópicos: 1-Curtis Yarvin 2-The Phallic Man 3-Direito Penal do Inimigo. Assisti”
- **O que foi descontado (era citação/negação, não adesão):**
  - “fora da polarização, mas estamos falando de algo muito ridículo e baixo. Agora estou enviesada, mas vou pesquisar e de”
  - “o por boa parte ou todas as ideias/análises/teorias de Curtis Yarvin, isso é algo discutível.”
  - “oa parte ou todas as ideias/análises/teorias de Curtis Yarvin, isso é algo discutível.”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Jeff-jw7cd` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 52.0 · `videos_count` declarado 1, **1 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil.
- **Prova:** bruta 1 pró / 3 anti → relida 1/1 → **POSE 0/0** (0/0 distintas) · tema anti 1 · genérico 1/0. 2 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “ês são burros ou canalhas mesmo. MBL consegue ser mais patético do que Bolsonarismo. Não é a toa que tá perdendo para”
  - “​ @Ayon-p1l e o Curtis Yarvin que o Renan bate palma? Ou vocês são burros ou canalha”
  - “​ @Ayon-p1l e o Curtis Yarvin que o Renan bate palma? Ou vocês são burros ou canalha”
- **O que foi descontado (era citação/negação, não adesão):**
  - “so já foi rebatido em live anteriormente" "Imagina uma padaria" "E o Lula? E o Flávio? E o Nando Moura?"”
  - “r, não venha com "tenho amigos judeus" ou "imagina uma padaria"”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@GUIBALISTA` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 2, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** New York Treta.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Que brincadeira heim, esse canal é chapa branca”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@lidsonoliveira8439` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 1, **1 vídeos no acervo** (8 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Sobreviva ao Brasil.
- **Prova:** bruta 0 pró / 2 anti → relida 0/2 → **POSE 0/0** (0/0 distintas) · tema anti 2 · genérico 0/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “saiu depois de um ano recebendo 12k/mês no gabinete do Gutinho?”
  - “PedroSouzaAlmeidaVital pois é, são pró aborto ele e o Gutinho”
- **O que foi descontado (era citação/negação, não adesão):**
  - “es expulsariam quem não seguisse o livro, então como o Gutinho e o Eng Leo não foram expulsos? Como o Ben Pontes só s”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@mateusmakrov` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “🚨 Militante Cyborg de Alto Impacto (Humano + Automação de Chat)” · IMC 70.0 · `videos_count` declarado 2, **1 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “​ @taysans se n pudesse já tava preso”
  - “@l.b.9505 respondeu oq”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@plinioferozz` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 53.0 · `videos_count` declarado 2, **1 vídeos no acervo** (1 mensagens, +1 só no cadastro).
- **Canais onde aparece:** História Cabeluda ¦ Gustavo Gaiofato.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “Robertinho é na dele, é mineirice mesmo”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@padrummond89` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Anti-MBL / Pró-Nando” · categoria “⚠️ Operador Anti-MBL / Pró-Nando” · IMC 50.0 · `videos_count` declarado 1, **1 vídeos no acervo** (42 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Podcast 3 irmãos.
- **Prova:** bruta 4 pró / 10 anti → relida 4/7 → **POSE 0/0** (0/0 distintas) · tema anti 5 · genérico 4/2. 0 mensagens eram citação e 4 eram negação.
- **O que a conta escreveu:**
  - “Sim, mandou benzão quando mentiu sobre um suposto pedido do Renato para não receberem o”
  - “​ @bobo_bobao qual é o problema do yarvin?”
  - “is bem, essa é a ilação do NM. Qual é a base disso? Um dossiê tirado de um inquérito sigiloso, o qual ele só mostra”
- **O que foi descontado (era citação/negação, não adesão):**
  - “Ninguém sabe quem é esse Emanuel, só o NM mesmo kkk cada uma das nandetes kkk”
  - “@bobo_bobao perfeito. Não concordo com a conclusão do Yarvin assim como você. Dito isso, parte da crítica dele, em”
  - “overno da missão não chega nem perto das conclusões de Yarvin. Dito isso, abrir diálogo com alguém influente e intel”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@Thiago-1F28I` — 🟠 POLO SEM POSE PRÓPRIA (só genérico ou assunto)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 1, **1 vídeos no acervo** (20 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Talk Flow.
- **Prova:** bruta 6 pró / 0 anti → relida 5/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 5/0. 0 mensagens eram citação e 1 eram negação.
- **O que a conta escreveu:**
  - “@gustavohlim4 Se tem tantas provas assim faz um dossiê e denuncia, ou só juntou frases aleatórias, e sem prov”
  - “m dossiê e denuncia, ou só juntou frases aleatórias, e sem provas reais?”
  - “@Aprimeiraeaultima A explicação é um dossiê de mais de uma hora com provas, acusações e investigaç”
- **O que foi descontado (era citação/negação, não adesão):**
  - “que todo bandido fala que é inocente, mas o MBL fez um DOSSIE, UM VIDEO COM MAIS DE UMA HORA, mostrando o envolvimen”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

### `@WalterMelo-f9j` — 🟡 POLO FRÁGIL (≤1 pose própria)

- **No cadastro:** polo “Pró-MBL / Gabinete Missão” · categoria “⚠️ Operador Pró-MBL / Gabinete Missão” · IMC 50.0 · `videos_count` declarado 3, **1 vídeos no acervo** (2 mensagens, +1 só no cadastro).
- **Canais onde aparece:** Nando Moura.
- **Prova:** bruta 0 pró / 0 anti → relida 0/0 → **POSE 0/0** (0/0 distintas) · tema anti 0 · genérico 0/0. 0 mensagens eram citação e 0 eram negação.
- **O que a conta escreveu:**
  - “@Matheuzi_n o "professor de ingles" colocou ela em varios cenários hipotéticos que ficava incentivando ela a”
  - “@Matheuzi_n se gravar audios de uma pessoa fingindo ser amiga por um ano, levando ela e o Elan pra almoçar e”
- **Proposta:** não nomear polo (prova insuficiente); manter IMC e histórico, retirar a string de polaridade da categoria.

## 5. O léxico, inteiro, para conferência

A classificação é minha e é revisável — por isso está aqui, termo por termo, com a lista de origem do detector. Um termo mal classificado muda veredito.

**POSE — Pró-MBL / Gabinete Missão (nomeia polo)** (20): `nando mentiu`×5, `denunciar no mp`×3, `va ao mp`×2, `nando louco`×2, `tse vai derrubar`×2, `denuncie no mp`×1, `advogado copiou`×1, `pedir retratacao`×1, `mamae censurei`×1, `14 e 14000`(0), `dia 4 e 14`(0), `nando doido`(0), `nando insano`(0), `falso nazi`(0), `perdeu o personagem`(0), `nando sumiu`(0), `fake news nando`(0), `renan santos merece`(0), `liberdade mbl`(0), `mbl certo`(0)

**POSE — Anti-MBL / Pró-Nando (nomeia polo)** (13): `mamato`×113, `bots do mbl`×18, `bot do mbl`×18, `mbl submissao`×10, `seita de marginais`×10, `advogado incompetente`×3, `nando moura tem razao`×2, `nando tem razao`×1, `coacao de podcasts`(0), `mbl autoritario`(0), `partido unico`(0), `investigue o missao`(0), `investiguem o missao`(0)

**TEMA do escândalo anti (não nomeia)** (32): `yarvin`×263, `curtis yarvin`×175, `phallic man`×146, `the phallic man`×88, `eugenista`×59, `supremacista`×49, `um cpf`×34, `gutinho`×28, `bigodinho`×19, `succao`×16, `refit`×13, `ypioca`×8, `peter thiel`×4, `mencius moldbug`×3, `cruz de ferro`×2, `neorreacionario`×2, `chief of staff`×1, `com segurancas`×1, `147-b`×1, `cpf contra partido`(0), `apagou a foto`(0), `ficman`(0), `tecnomonarquia`(0), `tecnofascista`(0), `apoio ao nazismo`(0), `drive secreto`(0), `postagens apagadas`(0), `tuites apagados`(0), `nicolelis`(0), `miguel nicolelis`(0), `reformas inescrupulosas`(0), `succao nos jardins`(0)

**Vocabulário genérico (não nomeia)** (34): `glenda`×375, `emanuel`×244, `padaria`×125, `patetico`×107, `espectro`×85, `dossie`×85, `quadrilha`×81, `partido missao`×71, `fascista`×58, `mentiu`×46, `birra`×45, `ridiculo`×43, `sem provas`×41, `vamos questionar`×40, `telles`×33, `desespero`×29, `ministerio publico`×26, `ameacado`×14, `raluca`×13, `deprimente`×12, `submissao`×10, `precisa de ajuda`×9, `nao provou nada`×7, `apologia`×7, `vamos censurar`×6, `retratacao`×3, `paranoico`×2, `missao brasil`×1, `jantado`×1, `deixou o oco`×1, `crime de difamacao`(0), `sem evidencias`(0), `censura mbl`(0), `coacionar`(0)

`×n` é o número de vezes que o termo apareceu nas mensagens do acervo nesta rodada; `(0)` quer dizer que o termo nunca ocorre no acervo — a classificação dele não muda nada hoje.

## 6. O que esta errata não toca

- Score/IMC, `comment_count` e `shared_scripts`: continuam os do cálculo original.
- `videos_count` declarado: **não** foi corrigido, embora o acervo mostre rastro maior na maioria dos casos (§3). Corrigir contagem de vídeos é outra errata, com outra prova.
- Os vereditos 🔴 estão zerados nesta rodada porque, com a disciplina de POSE, nenhuma conta teve marca forte do lado oposto ao rótulo — o que não quer dizer que não existam: quer dizer que substring forte do outro lado não apareceu. A leitura humana continua necessária para 🟡.

**Aplicação.** `scripts/aplicar_errata_polos.py` reescreveu 621 rótulos (641 fichas carimbadas com o bloco `errata`), por veredito: ⚫ 16, 🔵 2, 🟠 400, 🟡 126, 🟢 4, 🟤 93. Reversão: `dados/base_contas_inorganicas_bots.json.bak-errata-*` (backup anterior à escrita) e `dados/errata_polos_changelog.json` (valor antigo e novo de cada ficha). Atenção: `detector_militancia_coordenada.py` e `integrar_candidatos_imc_v4.py` seguem nomeando polo por substring — rodá-los de novo reescreve os rótulos que esta errata suspendeu. Enquanto o detector não for corrigido, a errata é a fonte.

