# DOSSIE R197 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## PEDIU DESCULPAS? Renan Santos é CONFRONTADO sobre IMPUTAÇÃO DE CRlME ao Chief | Canal: CHIEF ™️

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_qgoBccCVrGQ.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_qgoBccCVrGQ.json) | Hash: `364e1ecd84655ecfd11c17969755574154eb6bf3131c3ba4f4469ee72a514dce`
* **Telemetria Forense:** [`dados/forense/forense_qgoBccCVrGQ.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_qgoBccCVrGQ.json) | Hash: `123e12a190fcc53f33882781a46a8ed98ef16a330659274ed8ef7e3e70ec440a`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 4,485 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 477 curtidas | Ratio Likes/Views: **10.64%** |
| **Comentários Processados** | 113 comentários auditados | |
| **Autores Únicos Identificados** | 93 autores | |
| **Autores de Msg Única (Orgânicos)** | 79 (84%) | |
| **Taxa Global de Engajamento** | **13.155%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-10-04 11:46:05 → 2026-10-04 16:14:35 (268 min)
* **Picos Anomalos (Z > 3,0):**
     * Nenhum pico com Z > 3,0 detectado.

### Camada 2: Entropia de Shannon Multinivel + Herdan's C
* **Entropia de Caractere Media ($H_{char}$):** $4.029$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.701$ bits/token
* **Herdan's C Medio:** $0.97$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$):** **0 mensagens**
* **Mensagens Organicas Estimadas:** 111

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 111 | **Textos Unicos:** 111
* **Pares Jaccard Confirmados (J >= 0,75):** 0
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 0


* Nenhum script suspeito detectado.

### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 6**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@ernanigiovanihoffmannboeir9948** | 59.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@leonardodelimacortesbarbos2994** | 33.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@jansenrogers2125** | 65.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@Principe_vegeta157** | 33.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@ZK009** | 51.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@Gustavo.Santos95** | 15.0 | 1 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@zedneles991` | 5 | 4.070 | 0% |
| `@RisingForce_DMA` | 5 | 4.298 | 0% |

**Total de Perfis Suspeitos (alto volume + baixa diversidade):** 0

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** 0
* **Nos na Rede (autores):** 0
* **Arestas (participacoes):** 0

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* Nenhum TTP com limiar de confiança atingido detectado.

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |
| :--- | :---: | :---: | :---: |
| (dados insuficientes para matriz) | — | — | — |
| **Escores de Inconsistencia** | **0** | **0** | **0** |
| **Classificacao / Veredito** | 0 | 0 | 0 |

**Conclusao Forense:** Hipotese vencedora: **H1: Reação Popular Orgânica e Espontânea**

---

## 9. Catálogo de Atores Relevantes da Audiência — Priorização Forense

> **Por que esta seção existe.** As Camadas 1–7 acima terminam com zero rajadas, zero
> quase-duplicatas, zero TTPs e veredito ACH sem confiança. Esse resultado **não** é a
> resposta sobre a audiência — é a resposta sobre *cadência*, e ele foi obtido num objeto
> (113 comentários, resolução mista de 1 h / 1 min) que não permite medir cadência. Para
> a pergunta *quem estava aqui, e o que esses sujeitos fazem fora deste vídeo*, os dados
> existem e estavam sendo ignorados: os 93 autores deste arquivo têm pegada própria no
> banco de audiências local (93/93 encontrados, 100% de cobertura por `@handle`) e 6 deles
> têm ficha aberta no cadastro IMC V4. Esta seção gasta esse material.

### 9.0 Régua declarada, fontes e limites

**Índice de Relevância Forense (IRF)** — dispositivo de *ordenamento*, não de veredito.
Fórmula exatamente como executada em [`tmp_probe/audiencia_r197.py`](file:///c:/Users/Henrique/Documents/Observatório/tmp_probe/audiencia_r197.py):

```
IRF = 30·[tem ficha no cadastro IMC] + 0,5·IMC + 4·min(vídeos_no_DB, 8)
      + 3·min(canais_no_DB, 8) + 0,8·likes_aqui
      + 25·[posição dissonante ou relativizadora] + 6·[mensagem de ≤3 tokens]
```

| Fonte | Objeto | Campo usado | Cobertura |
| :--- | :--- | :--- | :--- |
| [`comments_qgoBccCVrGQ.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_qgoBccCVrGQ.json) | 113 comentários deste vídeo | texto, `likes`, `parent_id`, `is_pinned`, `author_is_uploader`, `editado`, `resolucao_seg` | 113/113 |
| [`banco_perfis_audiencia.db`](file:///c:/Users/Henrique/Documents/Observatório/dados/banco_perfis_audiencia.db) → `perfis_autores` (70.829 linhas) | pegada do autor em todo o acervo | `total_comentarios`, `total_curtidas`, `total_videos_interagidos`, `total_canais_frequentados`, `canal_predominante`, `taxa_fidelidade_pct`, `arqueotipo_comportamental`, `na_watchlist`, `imc_score`, `polo_politico`, `status_certeza` | **93/93 autores** |
| [`banco_perfis_audiencia.db`](file:///c:/Users/Henrique/Documents/Observatório/dados/banco_perfis_audiencia.db) → `perfil_canal_detalhe` (84.105 linhas) | em **qual** canal cada autor falou e quanto | `canal_nome`, `qtd_comentarios`, `max_curtidas`, `porcentagem_do_autor`, `comentario_mais_curtido` | 93/93 |
| [`base_contas_inorganicas_bots.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/base_contas_inorganicas_bots.json) (1.325 perfis) | ficha de suspeita | `score`, `imc`, `imc_breakdown`, `nivel_certeza`, `categoria_original`, `polo`, `errata`, `evidencias_inorganicas`, `comentarios_auditados` | **6/93** |

**Quatro advertências obrigatórias antes de qualquer leitura desta seção:**

1. **O campo `is_reply` deste arquivo é inutilizável.** Está `True` em **113/113** comentários
   porque o aquisitor calcula a flag como `bool(parent_id)` e `parent_id` vale a sentinela
   `"root"` quando não há pai (é o patch lógico **D-6** ainda não autorizado na lista de
   pendências). Toda a topologia de threads abaixo foi reconstruída a partir de
   `parent_id != "root"`, que dá **25 respostas reais** sobre **15 comentários-raiz** — não 113.
2. **Rótulos de polo estão sub judice.** A errata de 2026-10-04 suspendeu a nomeação de polo de
   621 fichas por POSE insuficiente. Quando esta seção cita “Anti-MBL / Pró-Nando”, está citando
   `categoria_original` / `status_certeza` **pré-errata**, e o campo `polo` correspondente já vem
   escrito `“Sem polo demonstrado (errata 2026-10-04)”`. A pose é tratada como **atribuição
   rejeitada**, não como fato.
3. **Pegada medida ≠ pegada declarada.** O cadastro declara `videos_count` por conta; o banco de
   audiências mede. Para `@ernanigiovanihoffmannboeir9948` o cadastro declara **2** vídeos
   (`channels: ZEZO (Cortes), ZEZO (Live)`) enquanto o banco mede **4 vídeos / 4 canais**,
   incluindo **9 mensagens no canal oficial do próprio MBL**. Onde divergir, esta seção mostra
   os dois números e usa o medido.
4. **Nada aqui prova coordenação.** Praticamente todas as tabelas abaixo descrevem *indivíduos com
   histórico*; a Camada 3 (MinHash) continua em 0 pares com J ≥ 0,75 e a Camada 5 em 0 arestas.
   Altíssimo IRF é motivo de monitoria, não de acusação.

### 9.1 Grupo A — as 6 contas com ficha aberta no cadastro IMC

| Rank | Autor | O que postou **neste** vídeo | Likes | IMC | Veredito do cadastro | Pegada medida no acervo (msgs / vídeos / canais) | Canal predominante (fidelidade) | IRF |
| :---: | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :---: |
| 1 | `@ernanigiovanihoffmannboeir9948` | “24:40” | 0 | **59,0** | ⚠️ Operador Coordenado — *ALTA CERTEZA (Militância Coordenada Confirmada)* | 22 / 4 / 4 | 3 Irmãos Podcast (45,5%) | **93,5** |
| 2 | `@ZK009` | “Como o Sestaro consegue ser tão otário. Ele tá conversando com o cara mais psicopata do MBL. 😂😂😂” | 2 | **51,0** | *MÉDIA CERTEZA (Militância Coordenada Provável)* | 6 / 4 / 5 | CHIEF ™️ (33,3%) | **88,1** |
| 3 | `@jansenrogers2125` | “Vamos pegar o fundão para acabar com fundão” | 0 | **65,0** | ⚠️ Operador *(pré-errata: “Anti-MBL / Pró-Nando”)* — *ALTA CERTEZA* | 10 / 3 / 3 | 3 Irmãos Podcast (70,0%) | **83,5** |
| 4 | `@Principe_vegeta157` | “SURTADO” | 1 | 33,0 | 👤 **DESCARTADO** (Espectador Orgânico Comum — falso positivo rejeitado) | 34 / 3 / 6 | Flow Podcast (58,8%) | 83,3 |
| 5 | `@leonardodelimacortesbarbos2994` | “Sestaro claramente manso. Por que será? 🤑” | 1 | 33,0 | 👤 **DESCARTADO** (falso positivo rejeitado) | 10 / 4 / 5 | 3 Irmãos Podcast (50,0%) | 78,3 |
| 6 | `@Gustavo.Santos95` | “Engraçado que todos os lideres de partidos tem um pastor do lado apoiando” | 1 | 15,0 | 👤 **DESCARTADO** (falso positivo rejeitado) | 3 / 2 / 3 | CHIEF ™️ (33,3%) | 55,3 |

> **Nota de campo (leia antes de citar esta tabela).** A coluna *IMC* imprime `score` quando
> o campo `imc` da ficha é `null`: isto ocorre exatamente nas três fichas **DESCARTADAS**
> (33,0 · 33,0 · 15,0). Nas três fichas vivas, `imc` e `score` coincidem (59,0 · 51,0 · 65,0),
> então nenhum valor desta coluna é inventado — mas o *nome* do campo só é tecnicamente
> correto para as três primeiras linhas. A coluna *Pegada medida* é `total_comentarios /
> total_videos_interagidos / total_canais_frequentados` do `perfis_autores`, **não** o
> `comment_count`/`videos_count` declarado no cadastro (as duas cifras divergem nos **6**
> casos, sempre com o banco medindo mais: 22↔21, 6↔4, 10↔9, 34↔4, 10↔3, 3↔2).

**Leitura individual.**

* **`@ernanigiovanihoffmannboeir9948` — o suspeito mais interessante deste dossiê, e ele não
  disse nada.** Uma conta com veredito de **alta certeza** de militância coordenada, IMC 59
  com `D4_intensidade = 20` e `D2_cross_deploy = 18`, 22 mensagens espalhadas por 4 vídeos em
  4 canais, **9 delas (40,9% de toda a sua pegada) no canal oficial do MBL**
  (`“Não prenderam esses criminosos do mbl, tu acha que vão prender cidadãos comum.”`, máxima
  2 curtidas) — comparece ao vídeo que é o episódio-âncora deste dossiê e produz **um
  timestamp nu**: `24:40`. Não há verbo, não há tese, não há marcador de pessoa. É o mesmo
  formato da sua própria ficha de cadastro, cujo `sample_comment` registrado em ZEZO (Live)
  é `2:54:00`. Somando as duas fontes, o padrão observable é **leitura com protocolo de
  posicionamento**, não participação argumentativa. A evidência de humanidade no cadastro é
  uma lista **vazia** (`evidencias_humanidade: []`), e a única evidência não-numérica que ele
  carrega é evasão léxica (`D7 = 6`, “2 palavras com leet-speak para burlar moderação”).
  O que `24:40` marca, na cronologia do Vol. 02, não é o deboche nem a conclusão: é o
  **segundo exato da revelação de prova** — `[00:24:35] “O cara fez um vídeo me ameaçando de
  processo”` → `[00:24:40] “Ô, velho, os cara mente”` → `[00:24:42] “O cara tá literalmente me
  chamando de nazista, mano”` → `[00:24:46] “Não, eu vou mostrar pr vocês”` →
  `[00:24:49] “Tem outro clipe dele aqui, ó”`. Uma conta com veredito de alta certeza aponta,
  sem escrever mais nada, o minuto em que a imputação deixa de ser alegação e vira exibição.
* **`@ZK009` — a conta que mora na bolha do adversário.** IMC 51, `D1_narrativa = 25` e
  `D2_cross_deploy = 22`: o score não vem de volume (6 mensagens no acervo inteiro), vem de
  **deploy transversal** — 4 vídeos em 5 canais, com o canal *predominante* sendo o próprio
  CHIEF ™️ a apenas 33,3% de fidelidade. Uma das 9 mensagens do banco no canal oficial do MBL
  é dele (`“Cumero u Mamato... 😢”`). No vídeo deste dossiê ele entrega a linha mais
  agressiva da seção contra o entrevistador, e recebe 2 curtidas.
* **`@jansenrogers2125` — IMC mais alto da seção (65,0) e a frase mais economizada.**
  `D1_narrativa = 30`, `D5_handle = 10` (handle com sufixo alfanumérico), 10 mensagens no
  acervo, 70% de fidelidade a 3 Irmãos Podcast. Sua única mensagem aqui é a fórmula
  `“Vamos pegar o fundão para acabar com fundão”` — 8 palavras que reproduzem, em primeira
  pessoa do plural, exatamente a tese que o vídeo desmonta. A errata de 2026-10-04
  suspendeu o polo dessa ficha (`🟠 POLO SEM POSE PRÓPRIA`, `pose_pro: 0`, `pose_anti: 0`,
  `msgs_no_acervo: 3`), então **não** se pode dizer a quem esse “nós” serve; pode-se dizer
  que é a única ocorrência, em 113 comentários, de um “nós” posicionado do lado de dentro
  da tese do MBL sem ser ironizado por quem escreveu.
* **Os três falsos positivos rejeitados.** `@Principe_vegeta157`, `@leonardodelimacortesbarbos2994`
  e `@Gustavo.Santos95` aparecem aqui apenas porque o IRF herda o bônus de ficha aberta
  (`+30`) e de footprint multi-canal. A classificação ICD deles é **👤 Espectador Orgânico
  Comum**, e o caso de `@Principe_vegeta157` é instrutivo contra a própria métrica: é o autor
  de **34 mensagens em 3 canais** com 264 curtidas acumuladas no acervo — volume alto o
  bastante para ter sido sinalizado como “Bot de Flooding / Repetição” na varredura original
  de 2026-09-23, e rejeitado como humano. Uma seção que rankeasse por volume puro colocaria
  o mais claramente humano dos seis no topo. **É por isso que o IRF é ordem de trabalho e
  não conclusão.**

### 9.2 Grupo B — multipresença neste vídeo (14 autores, 34 mensagens)

**79 dos 93 autores (84,9%) escreveram exatamente uma vez.** A população de repetição é, por
construção, pequena — e é justamente por isso que cada um dos 14 que repetiram é legível
individualmente. Juntos eles respondem por **34 das 113 mensagens (30,1%)**.

| Autor | Msgs | Likes | Pegada no acervo (vídeos / canais) | Canal predominante (fidelidade) | Arquétipo do banco | Função observável neste vídeo |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `@zedneles991` | **5** | 13 | 2 / 4 | Sobreviva ao Brasil (61,1%) | 🌐 Espectador Transversal | **Agitador de tema** — republica a mesma acusação em 4 variações, sempre em caixa alta |
| `@RisingForce_DMA` | **5** | 5 | 2 / 2 | CHIEF ™️ (85,7%) | 🛡️ Fã Devoto / Monobolha | **Relativizador** — 42% das 12 mensagens dissonantes adjudicadas nesta seção (ver §9.5) |
| `@Poderdocapital` | 2 | 0 | 1 / 2 | Arthur Petry (50,0%) | ⚔️ Invasor de Bolha | Ataque pessoal ao entrevistador, sem engajamento |
| `@marcosmartines-f6i` | 2 | 0 | 1 / 2 | Flow Podcast (60,0%) | ⚔️ Invasor de Bolha | Apelação de aparência (`“Olha o cabelo desse espantalho”`) + resposta a `@RisingForce_DMA` |
| `@LUksCC` | 2 | 0 | 1 / 2 | CHIEF ™️ (66,7%) | 💬 Espectador Esporádico | Duplo movimento: adesão a Chief + sarcasmo sobre a conveniência do fundão |
| `@vitorstraliottopimentel3459` | 2 | 11 | 1 / 1 | CHIEF ™️ (100,0%) | 🛡️ Fã Devoto | Zombaria convertida em mérito eleitoral (`“MBL já é 0.005% dos votos no Japão”`, `“MBL é linha auxiliar do PT”`) |
| `@Pimpopim1999` | 2 | 5 | 1 / 1 | CHIEF ™️ (100,0%) | 🛡️ Fã Devoto | Repórter de trecho: isola e recorta uma fala do convidado |
| `@abouthesound` | 2 | 5 | 1 / 1 | CHIEF ™️ (100,0%) | 🛡️ Fã Devoto | Duas sentenças de rótulo sobre o entrevistador, uma delas em resposta |
| `@lucasp.o7865` | 2 | 5 | 3 / 5 | CHIEF ™️ (33,3%) | 🌐 Espectador Transversal | Aforismo + pedido de judicialização |
| `@tretagospel6292` | 2 | 10 | 1 / 1 | CHIEF ™️ (100,0%) | 🛡️ Fã Devoto | Analogia histórica (`“O Benito Mussolini … O Bucholini é uma piada”`) |
| `@DinartRincon` | 2 | 7 | 1 / 2 | Arthur Petry (50,0%) | ⚔️ Invasor de Bolha | Único contraditório substantivo travado dentro do vídeo, em par mútuo |
| `@fininhojoao` | 2 | 0 | 2 / 3 | CHIEF ™️ (50,0%) | 🌐 Espectador Transversal | Reforço de consenso em thread alheia |
| `@thiagogarc4` | 2 | 2 | 1 / 1 | CHIEF ™️ (100,0%) | 🛡️ Fã Devoto | Defesa técnica da tese “todos pegam” |
| `@VigilanteDoFim` | 2 | 1 | 1 / 1 | CHIEF ™️ (100,0%) | 🛡️ Fã Devoto | Negação de tipicidade (`“não é proibido e nem crime”`) |

**O par que define a seção.** Os dois únicos autores com 5 mensagens cada fazem trabalho
oposto, e a diferença não está no volume nem na lealdade aparente — os dois são
*canal-predominante* CHIEF ™️ ou de um canal da mesma bolha:

* `@zedneles991` (13 likes, 2 vídeos / 4 canais no acervo, 11 mensagens só em
  *Sobreviva ao Brasil*) escreve em caixa alta e repete a mesma carga quatro vezes:
  `“ANTES EU ACHAVA QUE O MBL ESTAVA FAZENDO O CAMINHO, HOJE EU VEJO QUE O CHIEF SEMPRE
  ESTEVE CERTO, MBL SUJO E ASQUEROSO,”` (8 curtidas) e, noutra variação,
  `“EU FIQUEI INCRÉDULO VENDO O ARTHUR DO VAL DO MBL, RIDICULARIZANDO O YOUTUBE DE GAMES
  ZANGADO”` — comentário **editado** (`“2 hours ago (edited)”`). É conversão declarada
  operando como amplificação.
* `@RisingForce_DMA` (5 mensagens, **5 likes somados — uma curtida por mensagem**, 2 vídeos /
  2 canais, 85,7% de fidelidade a CHIEF ™️) passa o vídeo inteiro administrando o custo da
  tese vencedora: `“Sem querer passar pano pros MBL, mas esse negócio do fundão todo mundo
  seguiu o mesmo padrão”`, `“Bolsonaro também era contra, dizia que era uso inadequado da
  verba, mas passou a usar na segunda campanha”`, `“O que mais tem é foto dos Bolsonaro com
  juízes”`, `“Na verdade ele é calmo com quem não fica tentando bater boca com ele”`. **Nenhuma
  dessas cinco frases foi respondida pelo público com mais de uma curtida**, mas três das
  cinco threads de resposta *deste vídeo* partem dele. É o perfil de um trabalho de
  modulação de dano, não de convencimento.

### 9.3 Grupo C — autoridades de engajamento e suas árvores

Nove mensagens (de 113) acumulam **224 das 361 curtidas = 62,0%**; com o empate em 9, as
11 mensagens de topo chegam a 242 (67,0%). As quatro primeiras somam 160 (44,3%) e as cinco
primeiras, 175 (48,5%). Ou seja: a seção tem uma oligarquia de validação estreita.

| Likes | Autor | Mensagem (verbatim) | Curtidas agregadas nas respostas | Quem respondeu |
| :---: | :--- | :--- | :---: | :--- |
| **45** | `@EduwartZ` | “Com todo mundo o Sestaro é uma onça, mas com Renan, ele vira um jaguatirica😂” | 6 | `@thaty7` (3), `@abouthesound` (3) |
| **45** | `@MahaneXD` | “a cabeça simplista do Sestaro e um bagulho cabuloso kkkkkkkkkkkk” | 0 | — |
| **35** | `@dinizdinizferreira7773` | “O sestaro é calminho com os caras do MBL mano......” | 1 | `@RisingForce_DMA` |
| **35** | `@rodrigosilva2939` | “Mudar por convicção é uma coisa, mudar por conveniência é outra e no caso do MBL eles eram contra fundão até conseguir criar o partido.” | 3 | `@Yarley_dc`, `@RisingForce_DMA`, `@VigilanteDoFim`, `@LUksCC` |
| **15** | `@Arielsantondesign` | “Sendo bem sincero, agora que eu parei pra te ouvir sem julgamentos eu gostei muito do seu posicionamento. Eu errei em nao te dar ouvidos antes.” | 0 | — |
| **14** | `@irlArgile` | “Imagina ter mais de 20 anos e votar no MBL” | 0 | — |
| **12** | `@renancastro1827` | “O MBL não tem moral nenhuma, são um bando de hipócritas.” | 0 | `@fininhojoao` |
| **12** | `@eduardohenriquedossantos8729` | “O Sestaro é só bola fora, já o MBL só encanta moleque não precisava nem do Chief porque eles são burros.” | 0 | — |
| **11** | `@moisescarvalhogoncalves106` | “E o Renan já perdeu com 1% lá no Japão 😂🤣” | 0 | — |

Duas leituras periciais:

1. **A mensagem mais curtida do arquivo é uma proposição comparativa sobre o entrevistador,
   não sobre o convidado.** Os dois primeiros lugares (45 + 45 = 24,9% de todas as curtidas)
   são sentenças sobre a conduta do Sestaro. O objeto eleitoral do vídeo (Renan / imputação /
   fundão) só entra no topo na quarta posição, com `@rodrigosilva2939`. Isso ancora
   quantitativamente a conclusão do Vol. 01 de que o episódio desloca o litígio para o
   *mediador*.
2. **Árvore de endosso vs. árvore de contestação.** `@EduwartZ` (45) recebe 2 respostas e
   6 curtidas agregadas em apoio. `@rodrigosilva2939` (35) recebe 4 respostas — a maior
   contestação agregada do arquivo — mas apenas **3** curtidas agregadas entre elas, majoritariamente de reforço
   (`@Yarley_dc`: `“Exato. Qual o problema?”`). A seção não penaliza a tese mais forte: ela a
   reforça em público e a rebate em thread.

### 9.4 Grupo D — ponte com a bolha adversa (interseção de audiências medida)

Somando o `perfil_canal_detalhe` dos 93 autores deste vídeo, obtém-se a **assinatura de
audiência cruzada** do CHIEF ™️ no acervo inteiro:

| Canal do acervo | Mensagens desses 93 autores | Leitura |
| :--- | :---: | :--- |
| CHIEF ™️ | 124 | base própria (49 autores com 100% de fidelidade a este canal) |
| 3 Irmãos Podcast | 53 | segunda praça — maior ponto de contato externo |
| Flow Podcast | 45 | terceira praça |
| Arthur Petry | 40 | quarta praça |
| Nando Moura | 14 | praça do litígio relacionado (ver dossiês do ciclo set/2026) |
| Sobreviva ao Brasil | 11 | praça de `@zedneles991` |
| **MBL — Movimento Brasil Livre** | **10** | **canal oficial do próprio adversário** |
| Ação Horizontal | 5 | — |
| luideverso | 5 | — |
| Marcelo Brigadeiro | 4 | — |
| Livre Circulação | 3 | — |
| New York Treta | 3 | — |

**Quem pisa nos dois lados.** Dos 93, apenas **10 (10,8%)** frequentam ≥4 canais no acervo —
`@Arielsantondesign`, `@FreeGil10`, `@Principe_vegeta157`, `@ZK009`,
`@ernanigiovanihoffmannboeir9948`, `@ixlunee`, `@jullyanycruz5080`,
`@leonardodelimacortesbarbos2994`, `@lucasp.o7865`, `@zedneles991` — e **33 (35,5%)** têm
canal predominante *distinto* de CHIEF ™️. Desses dez, **dois** são os únicos autores deste
vídeo com mensagens registradas no canal oficial do MBL (`@ernanigiovanihoffmannboeir9948`,
9 mensagens; `@ZK009`, 1). Nenhum outro dos 91 aparece ali. A sobreposição entre a audiência
de Chief e a militância que frequenta o canal do MBL é, nos dados, **de 2 contas em 93
(2,2%)** — número pequeno o bastante para dever ser tratado como hipótese individual de
monitoria, e não como coluna de astroturfing.

Os demais casos de travessia não são hostis: `@ixlunee` também está no canal de Nando Moura
com pedido de preservação de prova (`“salvem todas as provas que puderem desses caras no
wayback machine”`), `@LUksCC` em Ação Horizontal com rejeição declarada de alinhamento
(`“Se o Nando Moura esta de um lado eu automaticamente estou do outro”`), `@RisingForce_DMA`
em Marcelo Brigadeiro, e `@Principe_vegeta157` em luideverso (`“O cara queria ir no mesmo
dia pra intimidar o Nando”`). O padrão de travessia dominante é **audiência da mesma
constelação temática circulando entre praças afins**, não infiltração.

### 9.5 Grupo E — a dissonância é endógena, e não vem de fora

A régua léxica da §10 abaixo classifica **5 mensagens** como dissonantes/relativizadoras
explícitas, mas o inventário manual de todas as 113 (necessário porque o léxico conta
*menções a topic* e uma frase pode citar “MBL” para absolvê-lo) eleva o conjunto para
**12 mensagens de 6 autores = 10,6% do volume e 11 das 361 curtidas = 3,0%**.

| Autor | Msgs | Likes | Canal predominante | Fidelidade | O que diz (verbatim) |
| :--- | :---: | :---: | :--- | :---: | :--- |
| `@RisingForce_DMA` | **5** | 5 | CHIEF ™️ | 85,7% | “Sem querer passar pano pros MBL, mas esse negócio do fundão todo mundo seguiu o mesmo padrão” |
| `@thiagogarc4` | 2 | 2 | CHIEF ™️ | 100,0% | “Sobre o fundo eleitoral, eu lembro do arthur falando que eles cansaram de ficar batendo sobre isso” |
| `@VigilanteDoFim` | 2 | 1 | CHIEF ™️ | 100,0% | “Esse papo de fundo eleitoral pelo que eu saiba não é proibido e nem crime. Crime é o que Bolsonaro fazia.” |
| `@lenhadorORei` | 1 | 2 | CHIEF ™️ | 100,0% | “11:51 é que vc fala dele todo dia o tempo inteiro, isso não é normal, eu odeio o lula, mas eu não fico o dia inteiro falando de lula” |
| `@willianmedeiros7758` | 1 | 1 | 3 Irmãos Podcast | 70,0% | “Aí você tá chapando sobre o partido realmente mudou a forma de como funciona o cadastro” |
| `@omeghaweapon` | 1 | 0 | CHIEF ™️ | 100,0% | “vai tomar no seu cu Chief, tu ta igual ao Nando Moura, fica desconfiando e batendo em espantalho” |

**Veredito comportamental desta seção — e é o achado mais útil do Vol. 03.** Em cinco dos
seis dissonantes, o canal predominante no acervo inteiro é **o próprio CHIEF ™️**, com
fidelidade de 100,0% em quatro casos. A contra-narrativa deste episódio **não entrou** na
seção: ela foi produzida por espectadores de casa. Isso inverte a hipótese de leitura
padrão do protocolo (H3 *infiltração coordenada*) para este objeto: nenhum dos 6 dissonantes
tem ficha no cadastro IMC, e as 3 fichas com veredito de militância (Grupo A) produziram
texto *conforme* à tese do vídeo. O único vetor de atrito que os dados sustentam é
**guerra de posição interna**, de baixíssimo alcance (3,0% das curtidas).

Prova complementar de autopoliciamento: o comentário que critica o anfitrião — `@lenhadorORei`,
2 curtidas — é o único alvo de um **enxame de 4 respostas** na seção
(`@lucasp.o7865`, `@HmmRocombóle`, `@jacsonsilva7478`, `@CanalPontodeVista-f8`), todas
defendendo Chief, nenhuma dele recebendo réplica posterior. A dissidência pessoal ao
anfitrião é respondida em bloco; a dissidência temática (`@RisingForce_DMA`) é apenas
ignorada em engajamento.

### 9.6 Priorização operacional

| Prioridade | Alvo | Ação cabível | Gatilho que a resolve |
| :---: | :--- | :--- | :--- |
| **P1** | `@ernanigiovanihoffmannboeir9948` | Rastrear *todos* os comentários-puro-timestamp desta conta no acervo e confrontar com os minutos de revelação de prova dos dossiês do ciclo | Nova coleta com `--snapshot` dos vídeos ZEZO/3 Irmãos/MBL + mapa de cue→minuto |
| **P2** | `@RisingForce_DMA` | Monitorar a fórmula *todos fazem o mesmo* em outros objetos: é a única linha de modulação de dano reaparecida neste arquivo, e quem a opera é freguês de 85,7% | Presença da mesma construção em ≥2 dossiês distintos |
| **P3** | `@ZK009` | Confirmar se o `D2_cross_deploy = 22` (22 de 51 pontos) se sustenta com a pegada medida de 4 vídeos / 5 canais, incluindo o canal do MBL | Extração de handle do canal e data de criação (hoje `joined_date: ""`) |
| **P4** | `@jansenrogers2125` | Manter IMC 65 sob revisão: a errata suspendeu o polo e a auditoria de polo dispunha de só **3 mensagens** lidas (o banco mede 10 no acervo) — insuficiente para sustentar *alta certeza* | Volume de acervo ≥10 mensagens |
| **P5** | `@ChiefTM` (upload) | Registrar o **comentário fixado** do próprio canal como infraestrutura de amplificação: 1 comentário fixado, 3 links de episódios-reato (`C25A09OZ5fk`, `UGaD-dzLVGo`, `JGvlkiEAjB0`) — o gatilho **G1/G2** deste dossiê mora ali | Coleta dos três episódios |

---

## 10. Inclinação Política e Comportamento do Público

Responder *para onde a audiência pende* não é contar curtidas: é medir **de que lado a
seção se organiza, com que intensidade, quem valida quem, e quanto do dissenso sobrevive
ao crivo do engajamento.** Esta seção usa três instrumentos automáticos sobre as 113
mensagens e um quarto manual, e fecha com o único artefato de plateia em tempo real que
existe neste objeto: os superchats lidos no ar.

### 10.0 Régua declarada dos instrumentos

| # | Instrumento | Base | O que mede | Limite conhecido |
| :---: | :--- | :--- | :--- | :--- |
| **I1** | Léxico-temático | 113 mensagens normalizadas (NFKD, sem acento, minúsculas) | Quantas mensagens **citam** cada tema e quantas curtidas o tema acumula | Conta *menção*, não *posição*: uma frase pode escrever "MBL" para absolvê-lo |
| **I2** | Eixos de posicionamento | 7 eixos declarados, multirrótulo | Presença simultânea de até 7 posições na mesma mensagem | Por construção a soma das linhas **excede** 113 — não é partição |
| **I3** | Classificador primário | Partição exclusiva: `CONFORME` / `DISSIDENTE` / `RELATIVIZADOR` / `NÃO CLASSIFICADO` | Domínio retórico majoritário de cada mensagem | O rótulo só vale se o eixo tem força ≥3; caso contrário cai em `NÃO CLASSIFICADO` |
| **I4** | Adjudicação manual | 100% do corpus lido (113 mensagens, 93 autores) | Recupera o que I1/I2 perdem: ironia, absolvição vocabulizada, ataque ao anfitrião | É leitura de analista, não métrica — por isso **cada mensagem adjudicada está transcrita** |

> ⚠️ **Por que I4 é obrigatória aqui:** o instrumento I3, sozinho, classifica apenas **5
> mensagens** como dissonantes ou relativizadoras. A adjudicação manual eleva o conjunto a
> **12 mensagens de 6 autores**. A diferença não é ruído de contagem — é o formato pelo
> qual a dissonância aparece neste acervo. Ela vem embutida em elogio ao anfitrião
> ("o Nando mente e fica insistindo") e em equivalência moral
> ("todo mundo seguiu o mesmo padrão") — nunca em negação da tese do vídeo.

---

### 10.1 Mapa temático da seção (I1)

| Tema (léxico integral em `tmp_probe/fechamento_r197.py`) | Mensagens | % das 113 | Curtidas | % das 361 | Curtidas/msg |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Renan / MBL** | **46** | **40,7%** | **232** | **64,3%** | 5,04 |
| **Sestaro (incluindo apelidos)** | **32** | **28,3%** | **175** | **48,5%** | 5,47 |
| Chief (autoridade do vídeo) | 19 | 16,8% | 44 | 12,2% | 2,32 |
| nazista / imputação de crime | 15 | 13,3% | 18 | 5,0% | 1,20 |
| **dois pesos / mansidão do entrevistador** | **10** | **8,8%** | **48** | **13,3%** | **4,80** |
| Nando Moura | 9 | 8,0% | 14 | 3,9% | 1,56 |
| fundão / fundo eleitoral | 7 | 6,2% | 38 | 10,5% | 5,43 |
| **conversão explícita ("antes eu achava…")** | **7** | **6,2%** | **25** | **6,9%** | 3,57 |
| injúria física / aparência | 17 | 15,0% | 9 | 2,5% | **0,53** |
| desculpa / pedir desculpas | 6 | 5,3% | 7 | 1,9% | 1,17 |
| voto nulo / "22" / 2º turno / pesquisa | 5 | 4,4% | 4 | 1,1% | 0,80 |
| ameaça / violência verbal | 5 | 4,4% | 2 | 0,6% | **0,40** |

**Três leituras deste painel, todas contra-intuitivas:**

1. **O vencedor do arquivo não é o visado, é o entrevistador.** O tema "Renan/MBL" domina
   em volume (40,7%), mas a maior densidade de curtida por mensagem do arquivo inteiro
   pertence a **Sestaro (5,47 curtidas/msg)** e ao eixo **"dois pesos" (4,80)**. A seção
   não veio conferir a acusação contra o MBL — veio **julgar o mediador por não tê-la
   sustentado**. O visado é pretexto; o réu da seção é o anfitrião.
2. **A imputação de crime — que é o título do vídeo — é periférica.** 13,3% das mensagens
   e **5,0% das curtidas**. O gancho jornalístico ("PEDIU DESCULPAS?") quase não é
   trabalhado pela plateia: apenas 6 mensagens citam desculpa (1,9% das curtidas).
3. **O insulto não rende.** Camada injuriosa + violência verbal somam **21 mensagens
   (18,6%)** e entregam **11 curtidas (3,0%)**. A média delas (0,52/msg) é **seis vezes
   menor** que a média da seção (3,19/msg). A grosseria existe, é alta em volume e baixa
   em alcance: ela não organiza a seção — apenas a suja.

---

### 10.2 Posicionamento por eixo (I2 — multirrótulo, linhas não somam 113)

| Eixo declarado | Mensagens | % do corpus | Curtidas | % das curtidas |
| :--- | ---: | ---: | ---: | ---: |
| **ANTI_MBL** | **57** | **50,4%** | **233** | **64,5%** |
| **ANTI_SESTARO_DoisPesos** | **32** | **28,3%** | **184** | **51,0%** |
| JUDICIALIZACAO ("processa", "crime", "queixa") | 18 | 15,9% | 26 | 7,2% |
| PRO_CHIEF | 20 | 17,7% | 59 | 16,3% |
| RELATIVIZACAO_FUNDAO_TODOS_FAZEM | 10 | 8,8% | 54 | 15,0% |
| CONVERSAO_DE_POLO | 10 | 8,8% | 26 | 7,2% |
| **DISSIDENCIA_PRO_MBL_ANTI_CHIEF** | **7** | **6,2%** | **6** | **1,7%** |

Dois eixos sustentam a carga do arquivo e são **numericamente independentes**: contra o
partido (50,4% das mensagens) e contra o mediador (28,3%). O eixo pró-Chief corre
**por fora e abaixo** dos dois (17,7% / 16,3%) — ou seja, a seção não está "unida em
torno do canal"; está unida em torno de uma **crise de confiança no entrevistador**, e o
canal é o fiador dessa denúncia, não o objeto dela.

A linha que importa para o protocolo é a última: **a dissonância pró-MBL/anti-Chief está
em 6,2% das mensagens e detém 1,7% das curtidas.** É a menor densidade de validação de
todo o painel — 6,7 vezes abaixo do eixo anti-Sestaro em curtidas por mensagem
(0,86 contra 5,75).

---

### 10.3 Domínio retórico (I3 — partição exclusiva) e o tamanho real do dissenso

| Classe primária | Mensagens | % | Curtidas | % |
| :--- | ---: | ---: | ---: | ---: |
| **CONFORME (anti-MBL / anti-Sestaro)** | **70** | **61,9%** | **290** | **80,3%** |
| NÃO CLASSIFICADO (sem força de eixo) | 38 | 33,6% | 69 | 19,1% |
| DISSIDENTE | 3 | 2,7% | 1 | 0,3% |
| RELATIVIZADOR | 2 | 1,8% | 1 | 0,3% |

**Veredito de inclinação — §10.3.** A seção é **condenatória por margem ampla e
autopolicada**: 4 de cada 5 curtidas do arquivo estão em mensagens que endossam a tese do
vídeo. Somando I3 e I4, o teto organizável da discordância neste objeto é
**12 mensagens de 6 autores = 10,6% do volume e 11 das 361 curtidas = 3,0%**.

As **5** mensagens que I3 rotula como dissonantes/relativizadoras (`DISSIDENTE` 3 +
`RELATIVIZADOR` 2) dividem-se, na leitura manual integral das 113, em **3 dissidências
autênticas e 2 que não são dissidência nenhuma**:

| Autor | Likes | Classe I3 | Adjudicação (I4) | Verbatim |
| :--- | ---: | :--- | :--- | :--- |
| `@RisingForce_DMA` | 1 | RELATIVIZADOR | 🟠 **Dissidência autêntica** — equivalência universal em defesa do visado (*não é só do MBL*) | "Bolsonaro também era contra, dizia que era uso inadequado da verba, mas passou a usar na segunda campanha. Nikolas Ferreira ainda não usa, mas faz repasse a aliados. Ou seja, esse mal é um mal de todos." |
| `@thiagogarc4` | 1 | DISSIDENTE | 🟠 **Dissidência autêntica por método** — direito de não tomar partido | "@phelipebarbosa8347 Concordo com esse seu ponto de vista... Porem gosto de ver por outros olhos e não ficar apenas atrelado ao um ponto de vista." |
| `@omeghaweapon` | 0 | DISSIDENTE | 🟠 **Dissidência autêntica, mas pessoal** — o alvo é o anfitrião, não a tese | "vai tomar no seu cu Chief, tu ta igual ao Nando Moura, fica desconfiando e batendo em espantalho" |
| `@LUksCC` | 0 | RELATIVIZADOR | 🔵 **FALSO POSITIVO** — reafirma a tese do vídeo (conveniência, não convicção) | "no caso e por que agora e conveniente ne" |
| `@brancolt_` | 0 | DISSIDENTE | 🔵 **FALSO POSITIVO** — ataque frontal ao álibi usado para absolver o MBL | ""pessoas mudam". Foda-se kkkkkkk indivíduos mudam sim, mas funções não. […] tomar no cu, é muita força feita pra passar pano" |

Dois achados metodológicos desta tabela, e nenhum deles é decorativo:

* **40% do dissenso que a régua léxica enxerga não é dissenso.** As duas linhas azuis leem
  "mudam", "conveniente" e "passar pano" como vocabulário de absolvição, quando no texto
  são vocabulário de acusação. É por isso que o conjunto de §9.5 — **12 mensagens de 6
  autores** — foi fechado por leitura integral, e não por régua: a régua perde dissidência
  (não viu `@lenhadorORei`, `@VigilanteDoFim`, `@willianmedeiros7758`) e inventa
  dissidência (as duas linhas azuis).
* **A régua não distingue discordar do MBL de discordar do canal.** As duas formas existem
  neste arquivo, e têm signos opostos (a primeira é debatida, a segunda é cercada) e são
  justamente o que §10.6 mede.

---

### 10.4 Quem valida quem: a oligarquia de curtidas e o custo do insulto

| Concentração | Valor | % das 361 curtidas |
| :--- | ---: | ---: |
| Top 1 mensagem | 45 | 12,5% |
| **Top 2 mensagens** | **90** | **24,9%** |
| Top 4 mensagens | 160 | 44,3% |
| Top 5 mensagens | 175 | 48,5% |
| Top 10 mensagens | 233 | 64,5% |
| Mensagens com **≥11** curtidas (9 msgs = 8,0% do corpus) | 224 | 62,0% |
| Mensagens com **0** curtida | 43 (38,1% do corpus) | 0,0% |
| Índice de concentração (Σℓ² / (Σℓ)²) | 0,0603 | — |

As **duas** mensagens que sozinhas respondem por um quarto de todo o engajamento do
arquivo são ambas sentenças sobre o **comportamento do entrevistador**, e não sobre o MBL:

| Likes | Autor | Fidelidade DB | Verbatim |
| ---: | :--- | :--- | :--- |
| **45** | `@EduwartZ` | CHIEF ™️ 100,0% · 1 canal · 1 msg no acervo | "Com todo mundo o Sestaro é uma onça, mas com Renan, ele vira um jaguatirica😂" |
| **45** | `@MahaneXD` | 3 Irmãos Podcast 50,0% · 2 canais | "a cabeça simplista do Sestaro e um bagulho cabuloso kkkkkkkkkkkk" |
| 35 | `@dinizdinizferreira7773` | Arthur Petry 83,3% · 2 canais · 6 msgs | "O sestaro é calminho com os caras do MBL mano......" |
| 35 | `@rodrigosilva2939` | CHIEF ™️ 100,0% · 1 canal · 1 msg | "Mudar por convicção é uma coisa, mudar por conveniência é outra e no caso do MBL eles eram contra fundão até conseguir criar o partido." |

**Achado §10.4 — a validação é uma oligarquia mista, e nenhum dos seus membros é ficha
de cadastro.** Os quatro maiores footprints de curtida (160 = 44,3% do arquivo) pertencem
a **2 monobolha do próprio CHIEF ™️** (fidelidade 100,0%, um canal cada, **1 mensagem cada
no acervo inteiro**) e **2 visitantes de praças vizinhas** (3 Irmãos Podcast 50,0% e
Arthur Petry 83,3%). **Nenhum dos quatro tem ficha no cadastro IMC.** Não são influxo
externo organizado nem núcleo militante: são a casa e a vizinhança imediata cobrando o dono
da casa — e é essa mistura que faz do arquivo uma peça de **fronteira** (§10.5), e não de
mobilização.

Duas consequências operacionais:

* **Nenhuma mensagem injuriosa entra no top-5.** Das 17 mensagens da camada de aparência,
  a mais curtida alcança **6** — e o corte de entrada no top-5 do arquivo é **15**. Elas
  somam 9 curtidas no total, menos que `@EduwartZ` sozinho (45).
* **A moeda forte é a fórmula, não a fúria.** As duas mensagens de topo compartilham uma
  estrutura: **comparação de tratamento** ("com todo mundo… com Renan…") ou
  **diagnóstico de capacidade** ("cabeça simplista"). É uma tese sobre o jornalismo do
  anfitrião, formulada em uma linha. Isso explica por que a seção não produziu rajada
  (§10.7): o bem disputado aqui é *status de argumentador*, e status se disputa em pé de
  igualdade léxica, não em volume.

---

### 10.5 Sinais eleitorais e conversões declaradas

O eixo de conversão (I2) marca 10 mensagens / 26 curtidas, e o tema de conversão (I1)
marca 7 / 25. Lidas uma a uma, **4 autores** afirmam migração documentável de posição, em 5
mensagens que somam **24 curtidas (6,6% do arquivo)**:

| Autor | Likes | Pegada DB (canal predominante · fidelidade · canais) | Declaração de movimento |
| :--- | ---: | :--- | :--- |
| `@Arielsantondesign` | **15** | Arthur Petry · **28,6%** · 5 canais | "Sendo bem sincero, agora que eu parei pra te ouvir sem julgamentos eu gostei muito do seu posicionamento. Eu errei em nao te dar ouvidos antes." |
| `@zedneles991` | 8 + 1 | Sobreviva ao Brasil · **61,1%** · 4 canais | "ANTES EU ACHAVA QUE O MBL ESTAVA FAZENDO O CAMINHO, HOJE EU VEJO QUE O CHIEF SEMPRE ESTEVE CERTO, MBL SUJO E ASQUEROSO," · "ANTES QUEM TINHA DÚVIDAS DO MBL SE 1 PARTIDO BORA LULA, HOJE ESTÁ ESCANCARADO COM AS FOTOS E SUAS POSIÇÕES SOBRE O VOTO NULO," |
| `@ixlunee` | 0 | Arthur Petry · **28,6%** · 5 canais | "sou de esquerda, e o mbl conseguiu me fazer ter mais ódio deles ainda dps de ver esse video, pqp que trabalho do krl vc fez em desmascarar esses vagabundos chief!" |
| `@hksjungls` | 0 | CHIEF ™️ · **100,0%** · 1 canal | "Acompanhava o MBL no início por causa da postura firme contra o uso do fundão e pelas críticas aos políticos tradicionais. Infelizmente, o dinheiro acabou corrompendo o movimento, e hoje eles praticam aquilo que antes combatiam" |

**A assimetria das conversões é o dado político deste arquivo.** Três dos quatro conversos
**não são monobolha** — e são exatamente eles que aparecem: `@Arielsantondesign` e
`@ixlunee` partilham a mesma pegada (Arthur Petry, fidelidade **28,6%**, 5 canais, 7
mensagens no acervo inteiro) e `@zedneles991` vem de Sobreviva ao Brasil (**61,1%**, 4
canais, 18 mensagens). O único converso declarado de casa — `@hksjungls`, CHIEF ™️ com
fidelidade **100,0%** e **1** mensagem no acervo — tem **zero curtidas**. A seção premia a
vinda de fora e ignora a confirmação de dentro: este vídeo opera como **peça de fronteira**
(converte vizinhos), não como peça de coesão (reforça fileiras).

Sinal eleitoral explícito, em volume marginal: **5 mensagens (4,4%) e 4 curtidas (1,1%)**
tocam em voto/turno/pesquisa — `@rafaelpereira-se3rf` (0), `@lucasdaimon2965` "Votei tudo
nulo" (0), `@zedneles991` (1), `@fenixikki2344` (2), `@RisingForce_DMA` (1). Nenhum autor
da seção converte a crise do MBL em intenção de voto declarada contra o partido; o
vocabulário eleitoral aparece como **zombaria de performance** ("MBL já é 0.005% dos votos
no Japão", 2 curtidas; "E o Renan já perdeu com 1% lá no Japão", 11 curtidas), não como
projeção.

#### Os quatro superchats lidos no ar — única plateia em tempo real deste objeto

| Timestamp exato | Doador | Valor | Conteúdo lido (verbatim da transcrição) |
| :--- | :--- | :--- | :--- |
| `00:05:09` → `00:05:20` | Jo Pedro Peix | R$ 5 | "Chif, quais seus planos pós eleição?" · "Algum projeto com games?" · "Podcast? Gostaria muito de ver algo positivo nisso tudo." · "Recém criei uma página de charge sobre o MBL." |
| `00:08:54` → `00:09:02` | Nadilson | R$ 5 | "Chief Kim Kataguri postou que se tirarem 3% ele renuncia ao mandado." · "Bora comprar" — e o anfitrião responde, no ar, `00:09:04`: "com certeza." |
| `00:50:21` → `00:50:34` | Oigno | R$ 5 | "TIF. Hoje eu convenci um amigo que ia votar no Renan a votar nulo." · "Ele estava fazendo vídeos de apoio nas redes sociais." · "O vídeo do Renan envolvido com intraísmo dando aula foi crucial." · "Meu amigo é evangélico e mudou o voto na hora." |
| `00:58:25` → `00:58:32` | O indigno | R$ 5 | "Eu realmente tentei desfazer as narrativas do MBL para ele votar no 22, mas em cima da hora não está dando." · "Quem sabe consigo para ele virar homem pro segundo turno." |

Três leituras daqui:

1. **O único voto convertido *relatado* no arquivo não está nos comentários, está num
   superchat de R$ 5** (`00:50:21`), e vem com prova de mecanismo: o doador nomeia o
   vídeo-gatilho ("o vídeo do Renan envolvido com intraísmo") e o perfil do conversor
   ("meu amigo é evangélico"). É o vértice mais alto de cadeia causal de conversão
   disponível em todo o dossiê.
2. **O anfitrião usa o dinheiro ao vivo como equipamento probatório.** Em `00:50:43` ele
   lê o nick, e em `00:50:46` o expõe: "Cão indigno." / "Ó o nick do cara." / "Cão
   indigno, um cara que ia votar no Renan, a votar nulo." A doação vira **peça de
   argumento** — a prova social é fabricada em cena, ao vivo, com R$ 5.
3. **Fluxo monetário em direção à tese.** Os quatro pagamentos lidos somam **R$ 20** —
   irrisório em valor, decisivo em sinal: em `00:05:09` a plateia já pede
   pós-eleição ("planos pós eleição?", "página de charge sobre o MBL") e em `00:08:54`
   compra a aposta contra o visado ("se tirarem 3% ele renuncia ao mandado" → "Bora
   comprar"). Identidade entre os doadores `Oigno` (`00:50:21`) e `O indigno`
   (`00:58:25`) é **🟡 provável** (mesmo tema, mesma tese, grafias variantes no ASR), não
   provada.

---

### 10.6 Formato de participação: como esta audiência escreve

| Marcador comportamental | Medição | Interpretação |
| :--- | :--- | :--- |
| Mensagens de **1 só autor** | **79 de 93 autores (84,9%)** | Seção de cauda longa, sem núcleo de repetidores |
| **Texto-ESTAMPIDO** (≤3 tokens; 5 dos 6 sem verbo finito) | **6 mensagens**: `@ernanigiovanihoffmannboeir9948` "24:40" · `@Principe_vegeta157` "SURTADO" · `@PedrohenriqueSD71` "7:20 xvideos" · `@arthurbarbosa5595` "@thaty7 verdade" · `@juandiegoloboads` "Muito bom Chief" · `@itamarmedeirosjunior6509` "Maçaranduba tupiniquim #voudarporrada" | Baixa exigência de custo; **4 dos 6 não somaram nenhuma curtida** (os outros dois têm 1 cada) |
| **Comentário-citação de minuto** | **5** (2:00 · 7:20 · 11:51 · 24:40 · 44:21) | Leitura de **procurem no vídeo**, não de opinião. É o formato que sobra quando a plateia assume que o próprio texto não basta |
| Curtida média das 5 citações-de-minuto | **0,4 curtidas** | A prática não é recompensada, e mesmo assim persiste — marca de conduta deliberada, não de moda |
| Mensagens marcadas `editado = True` | **6**: `@CanalPontodeVista-f8`, `@zedneles991`, `@elieltonlima8120`, `@RisingForce_DMA`, `@angelofantoni8880`, `@gilbmp` | Reescrita pós-publicação concentrada em **quem escreve mais** (`@zedneles991` e `@RisingForce_DMA` são os 2 maiores autores da seção) |
| Comentário **fixado** | **1**, do próprio uploader (`@ChiefTM`, 3 curtidas), com 3 links: `C25A09OZ5fk`, `UGaD-dzLVGo`, `JGvlkiEAjB0` | Infraestrutura de amplificação controlada pelo canal: a primeira coisa que o visitante lê é um roteiro de *react* |
| Curtida mediana por mensagem | **1** (média 3,19) | Distribuição severamente assimétrica: **64,6% das mensagens (73) têm ≤1 curtida** e 77,9% (88) têm ≤2 |

**Topologia da discussão (grafo de `parent_id`, 25 arestas reais sobre 15 raízes):**

| Parâmetro | Medido |
| :--- | :--- |
| Respostas reais (`parent_id != "root"`) | **25** (22,1% do corpus) |
| Comentários-raiz com réplica | **15** |
| Máximo de respostas sobre uma mesma raiz | **4** |
| Pares com troca **mútua** (a→b **e** b→a) | **3**: `@DinartRincon`↔`@RisingForce_DMA`, `@VigilanteDoFim`↔`@fininhojoao`, `@phelipebarbosa8347`↔`@thiagogarc4` |
| Densidade | 25 arestas / 93 autores = **0,27** resposta por autor |

Os dois polos de fan-out (4 respostas cada) revelam **dois mecanismos sociais distintos
e opostos**, e é aqui que o comportamento da seção fica legível:

* **`@lenhadorORei` (2 curtidas) → enxame.** Quatro autores diferentes o atacaram ao
  mesmo tempo por dizer que o anfitrião fala do MBL "o dia inteiro"
  (`@lucasp.o7865`, `@HmmRocombóle`, `@jacsonsilva7478`, `@CanalPontodeVista-f8`). **Nenhum
  dele recebeu réplica posterior.** A dissidência *pessoal* ao anfitrião é respondida em
  bloco e silenciada.
* **`@rodrigosilva2939` (35 curtidas) → corte.** Quatro autores distintos o procuraram
  (`@Yarley_dc`, `@RisingForce_DMA`, `@VigilanteDoFim`, `@LUksCC`) para **contestar o
  argumento** "Mudar por convicção é uma coisa, mudar por conveniência é outra". Aqui a seção debate: a
  mensagem mais premiada de conteúdo recebe contraditório formal, com três das quatro
  respostas em posição pró-MBL.

**Síntese comportamental (§10.6): a seção pune a ofensa ao anfitrião com cerco e pune o
argumento contra a tese com réplica.** É uma audiência discursivamente madura e
institucionalmente leal — exatamente o inverso do perfil que o Protocolo em 7 Camadas
espera de uma coluna de astroturfing (que não debate, só repete).

---

### 10.7 Cadência, resolução temporal e a Regra 4 **não aplicável**

Este é o item que impede a leitura mais perigosa deste arquivo. **Não há live chat, não
há chat ao vivo sincronizável com a fala.**

| Parâmetro | Medido | Consequência |
| :--- | :--- | :--- |
| `is_live_or_premiere` | **False** | Nunca existiu chat de transmissão para este objeto |
| Duração do vídeo | 3.521 s (58:41) · upload `20261004` | — |
| Janela de coleta dos comentários | `2026-10-04 11:46:05 → 16:14:35 BRT` (**268 min**) | Toda a seção é **posterior** à publicação |
| Resolução temporal declarada pela fonte | **88 mensagens @3600 s · 25 mensagens @60 s** (origem `bracket_tempo_relativo` em 113/113) | Mistura de granularidades impede janela unificada |
| Subconjunto de 1 minuto (25 msgs) | span de **58 min**, **21/59** buckets ocupados, **máx. 2 por bucket** | **Zero rajadas** — nenhuma janela de 1 min passa de 2 mensagens |
| Distribuição horária (6 janelas) | 13:00 = **37 (32,74%)** · 12:00 = 23 (20,35%) · 14:00 = 22 (19,47%) · 15:00 = 21 (18,58%) · 11:00 = 6 (5,31%) · 16:00 = 4 (3,54%) | Curva de **consumo diurno normal**, pico único e suave |
| `cadencia_valida` / `picos_anomalos` | **false** / **[]** | Camada 1 (Z-score) **bloqueada por construção**, não por falha |
| **Decaimento de status no rabo da coleta** | subset de 1 min: **25 msgs = 5 curtidas (0,20/msg)** · resto: 88 msgs = 356 curtidas **(4,05/msg)** | **20 vezes menos** validação por mensagem |

**Veredito §10.7 — Regra 4 (Sincronização Cruzada Fala ↔ Chat) é INAPLICÁVEL neste
dossiê, e isto é um resultado, não uma lacuna.** Não existe o segundo exato do vídeo em
que uma fala disparou um pico: os comentários são consumo diferido, com 78% da massa
registrada em resolução de **uma hora**. O único artefato de plateia simultânea são os
**4 superchats lidos no ar** (§10.5), cujos timestamps de fala são exatos e verificados
(`00:05:09`, `00:08:54`, `00:50:21`, `00:58:25`). Onde a metodologia exigir sincronia, a
resposta deste arquivo é: *não há o que sincronizar; há apenas o que ler no ar.*

O decaimento de status (0,20 → 4,05 curtidas/msg) mede outra coisa, também útil: a
**assinatura esperada do rabo de coleta**. As mensagens de menor granularidade são as mais
recentes antes da captura — ou seja, ainda não tinham tido tempo de ser vistas. Isso
**anula** qualquer leitura de *baixo engajamento real* sobre essa cauda e, no mesmo
movimento, impede tratá-la como evidência de flooding tardio.

---

### 10.8 Leitura ACH da inclinação (com os limites do próprio escore)

O Motor V2 devolveu, para Camadas 2–7, **zero evidências** (`sinteticos_estimados: 0`,
`organicos_estimados: 111`, `near_duplicates: 0` Jaccard, `rede_coordenacao 0/0/0`,
`disarm_ttps: []`, `ach_heuer.evidencias: []`, `confianca_pct: null`). Isso não é
abstenção: é **evidência negativa forte**, e as três hipóteses de leitura ficam assim:

| Hipótese | Suporte | Contra | Veredito |
| :--- | :--- | :--- | :--- |
| **H1 — reação orgânica de base fiel + vizinhança** | 79/93 autores com 1 mensagem (84,9%); H_char 4,029; Herdan's C 0,97; 0 near-duplicate; 0 rajada; validação concentrada em 4 autores **sem ficha no cadastro** (2 monobolha CHIEF 100,0% e 2 de praças vizinhas) | Camada injuriosa (21 msgs) e 6 stampidos mostram consumo raso em parte da cauda | **🟢 PREDOMINANTE** |
| **H2 — militância difusa infiltrada** | 10/93 (10,8%) com ≥4 canais; 33/93 (35,5%) com canal predominante ≠ CHIEF | Os cross-canal mais relevantes são **conversos** (`@Arielsantondesign` 15 curtidas, fid 28,6%) — o oposto de infiltração hostil | 🟡 Fraca, e explicada por H1 |
| **H3 — operação coordenada / CIB** | 6 contas com ficha no cadastro IMC; interseção de 10 mensagens no canal oficial do MBL; 1 texto-puro-timestamp de conta ALTA CERTEZA | **0** prova de coordenação: sem script comum, sem rede, sem cadência; e o cadastro produziu texto **conforme** à tese do vídeo (2 das 3 fichas de maior IMC produziram texto mínimo: "Vamos pegar o fundão para acabar com fundão", "24:40") | 🔴 **REJEITADA para este objeto** (ver §9.5) |

**Confiança declarada:** como `confianca_pct` é `null` no Motor, nenhum percentual de
confiança é publicado aqui. Os vereditos acima repousam sobre **estatísticas descritivas
verificáveis** (contagens, médias, fidelidades), não sobre o escore ACH automatizado.

---

### 10.9 O que a inclinação muda na leitura do dossiê

| Gatilho | Ligação com esta seção |
| :--- | :--- |
| **G1/G2** (coleta dos episódios do roteiro fixado) | O comentário fixado do canal (`@ChiefTM`, 3 curtidas) com `C25A09OZ5fk`, `UGaD-dzLVGo`, `JGvlkiEAjB0` é a **peça de origem da demanda desta seção**: 32 mensagens (28,3%) atacam o entrevistador por conduta vista *nesses* objetos, não neste |
| **G3** (material de arquivo não capturado) | `@Pimpopim1999` transcreve em comentário uma fala não presente no VTT — plateia funcionando como arquivo paralelo, **🟡 não confirmável** |
| **G4** (extrato de prestação de contas) | 7 mensagens / 38 curtidas (10,5%) discutem fundão como fato; **nenhuma** pede documento. A demanda probatória é do canal, não da audiência |
| **G5** (extração de handle/data de criação) | A dissonância adjudicada (12 msgs / 3,0%) é composta por contas comuns sem ficha — sem `joined_date` não há como separar *dissidente de casa* de *observador externo* |

**Frase de fechamento do Vol. 03.** Este arquivo não mede a força do MBL nem a fraqueza
de Renan Santos: mede uma audiência **de casa julgando o próprio anfitrião** — 80,3% das
curtidas em mensagens conformes, 44,3% em apenas quatro mensagens de espectadores **sem
ficha no cadastro** (duas delas de fiéis de fidelidade 100,0%), e **3,0%** no conjunto
inteiro de discordância, produzido ele mesmo por espectadores leais. A contra-narrativa não
invadiu a seção; ela nasceu dentro dela, e foi respondida — quando a ofensa era ao método,
com debate; quando a ofensa era à pessoa do canal, com cerco de quatro respostas e nenhuma
curtida.

---
