# DOSSIE R208 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## Alessandro Santana - Podcast 3 Irmãos | Canal: Podcast 3 irmãos

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_xEzcY5yQVnM.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_xEzcY5yQVnM.json) | Hash: `d7e21bbc67196c968855557bede8082654aac7007a29db744261cfb415e8ee2d`
* **Telemetria Forense:** [`dados/forense/forense_xEzcY5yQVnM.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_xEzcY5yQVnM.json) | Hash: `aca0091320589f773a282458c848ca000dcb30694fae90f77a16dc5d0c76f99a`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 81,538 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 2,052 curtidas | Ratio Likes/Views: **2.52%** |
| **Comentários Processados** | 291 comentários auditados | |
| **Autores Únicos Identificados** | 180 autores | |
| **Autores de Msg Única (Orgânicos)** | 133 (73%) | |
| **Taxa Global de Engajamento** | **2.874%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-10-30 12:35:13 → 2026-11-02 00:19:43 (3584 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 86400 s |
| Janela de agregação | 86400 s |
| Buckets distintos | 4 |
| Cadência apta a evidenciar rajada | **NÃO** |
| Fundamento | resolução temporal de 86400s → janelas de 24 h; cadência por minuto é inexistente |

`cadencia_valida = false`

> ⚠️ **Picos Anomalos (Z > 3,0): Não aplicável.**
>
> Os timestamps não distinguem minutos; nenhum pico Z nesta seção mede tráfego. A Regra 4 do Tier S é inaplicável e nenhuma inferência de coordenação pode apoiar-se em ritmo de envio.

**Conclusões não autorizadas por esta base:**
* Não é possível afirmar ausência de coordenação — a base não mede rajada.
* Não é possível afirmar presença de picos coordenados.
* Não é possível sincronizar fala do vídeo e chat segundo a segundo (Regra 4 do Tier S).
* Não é possível calcular ritmo de envio por minuto.

### Camada 2: Entropia de Shannon Multinivel + Herdan's C
* **Entropia de Caractere Media ($H_{char}$):** $4.003$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.754$ bits/token
* **Herdan's C Medio:** $0.972$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$):** **2 mensagens**
* **Mensagens Organicas Estimadas:** 280

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 287 | **Textos Unicos:** 287
* **Pares Jaccard Confirmados (J >= 0,75):** 0
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 0


* Nenhum script suspeito detectado.

### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 2**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@pedroamaral5139** | 52.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@daniloemrisco3641** | 50.0 | 1 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@afmg4559` | 16 | 4.183 | 0% |
| `@Synyco65465` | 14 | 4.170 | 14% |
| `@FeuerimRinnstein` | 9 | 4.333 | 11% |
| `@Jabacomfarinha` | 8 | 3.722 | 12% |
| `@bauvillesequilhos9857` | 5 | 3.856 | 20% |
| `@FilipeSouto-u9f` | 5 | 3.113 | 60% |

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

## 9. Mineracao integral dos comentarios permanentes (base apurada por script)

Esta secao e a Asa B do Volume 03 lida na fonte: todos os numeros abaixo foram produzidos por
`tmp_probe/publico_r208_relatorio.py` a partir de
[`dados/comments/comments_xEzcY5yQVnM.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/comments/comments_xEzcY5yQVnM.json)
e de [`dados/forense/forense_xEzcY5yQVnM.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/forense/forense_xEzcY5yQVnM.json),
sem reescrita manual. Nao houve chat ao vivo recuperavel neste acervo (arquivo de live chat com 0 bytes),
de modo que o protocolo de rajadas da Regra 4 do Tier S e **inaplicavel** aqui e a analise de publico
recai inteiramente sobre os comentarios permanentes -- com a resolucao temporal documentada na Secao 10.2.

### 9.0 Ficha numerica da base

- comentários carregados: **291** · autores distintos: **180** · média de 1.62 comentários por autor
- distribuição de mensagens por autor: 1 msg → 133 autores, 2 msg → 27 autores, 3 msg → 9 autores, 4 msg → 5 autores, 5+ msg → 6 autores
- comentários com ≥1 curtida: **122** · soma de curtidas: **827** · mediana: **0** · máximo: **72** · p90: **6**
- `is_reply = true` em **291/291**; `parent_id = "root"` (sentinela do coletor) em **171/291**; os outros **120** trazem id de pai real. Os dois campos se contradizem e a árvore de respostas não é recuperavel neste acervo
- do canal: 3 · editados: 20 · fixado: 0


### 9.1 Top 14 autores por volume de comentários

| Autor | Comentários | Curtidas somadas | Melhor texto do autor |
| :--- | :--- | :--- | :--- |
| `@afmg4559` | 16 | 24 | Essa é a democracia de vcs, só caras de esquerda podem ir no 3 irmãos? kkkk

Público desse podcast está mto ideológico, não era assim há anos atrás... |
| `@Synyco65465` | 14 | 97 | Só terminei esse episódio porque gosto muito de vocês, Rodrigão e Robertinho |
| `@FeuerimRinnstein` | 9 | 8 | Também discordo do cara, mas essa esquerda é muito arrogante. Pior que o burro sabichão é o inteligentão que não entrega porra nenhuma. Verdade seja dita. O que essa esqu |
| `@Jabacomfarinha` | 8 | 4 | REALIDADE DO TRABALHADOR QUE NAO PODE SE COMPROMOMETER,MAS FALA O QUE ACHA DE FORMA AMIGAVEL. |
| `@bauvillesequilhos9857` | 5 | 9 | Nunca vi um discurso  tão  equilibrado!! O cara é  muito sensato. |
| `@FilipeSouto-u9f` | 5 | 6 | Ainnnnn qnt vc é fresco |
| `@Neon_xxxxx` | 4 | 2 | Rodrigão é literalmente só cara mais burro do YouTube atualmente. |
| `@brenomelopb` | 4 | 5 | O lastro historico é que o comunismo não deu certo em lugar nenhum , venha falar de china não que china sempre explorou mai de obra e é muito capitalista |
| `@Geovane_Dias` | 4 | 25 | Olha o que o maluco fala sobre os Correios, os Correios são obrigados por lei a levar encomendas até no cú do Brasil, mesmo dando prejuízo, a Shopee e Mercado Livre usam  |
| `@DiarioDUP` | 4 | 0 | Hahaha chamar o negão de extrema direita é fod@ .. por isso vocês nunca serão nada neste país, vamo ficar sempre na sua bolha arrogante.. |
| `@vitormoura2719` | 4 | 0 | Acho difícil considerar como "esquerda intelectual"  comentários de um podcast que atinge muitos públicos. |
| `@podcast3irmaos` | 3 | 1 | Vc acha ? Acha q fui mal educado com convidado ? |
| `@katiabarcellos739` | 3 | 0 | Eu concordo o “rico brasileiro “ não sai do Brasil pra morar ! Quem é rico tem vida de marajá no Brasil que para ter esta mesma vida na Europa por ex tem que ser bilionár |
| `@antoniocarlosmoreiramoreir1708` | 3 | 0 | A dona da magalu apoia o presidente lula conversa furada |

### 9.2 Top 16 comentários por curtida

| Curtidas | Autor | Comentário |
| :--- | :--- | :--- |
| 72 | `@EstevanLucas.7` | Parabéns pela paciência Rodrigão... convidado dolorido de ouvir.... infelizmente eu desisti e não aguentei terminar o episódio... |
| 60 | `@E.d.s.o.n_S.i.l.v.a` | Este é o primeiro convidado que consegue defender tudo e também nada ao mesmo tempo 😅 |
| 52 | `@Synyco65465` | Só terminei esse episódio porque gosto muito de vocês, Rodrigão e Robertinho |
| 40 | `@DennisBNL` | so da exemplo hipotético baseado em um amigo meu falou ou eu vi... fala fala e não sai nada |
| 38 | `@E.d.s.o.n_S.i.l.v.a` | O "problema" do Podcast 3 Irmãos é que eles subiram muito o nível do debate com Breno, Machado, Jones, Michele, Farinazzo, Humberto, Elias etc Nada contra o Negão, parece ser gente boa, ocorre que ficamos muito |
| 29 | `@arthurasobrab9093` | esse cara desvia de todos os argumentos do rodrigão entrando em assuntos diferentes |
| 28 | `@Synyco65465` | Rei do senso comum. Incrível como não tem um mísero cidadão intelectual de direita |
| 24 | `@azarath_raven` | 28:55 Em São Paulo teve sim! A minha mãe mora na zona leste, trabalhou nas eleições e o ônibus que costuma passar a cada 15 minutos demorou cerca de uma hora e meia pra passar. |
| 22 | `@tiaguleet` | e eu gastei 15min da minha vida ouvindo esse doidim de bairro kkl |
| 21 | `@allanoliveira1980` | O convidado é a expressão maior do senso comum. |
| 18 | `@Geovane_Dias` | Olha o que o maluco fala sobre os Correios, os Correios são obrigados por lei a levar encomendas até no cú do Brasil, mesmo dando prejuízo, a Shopee e Mercado Livre usam a estrutura dos Correios quando não cons |
| 16 | `@leandrooliveira6623` | Que agonia é ouvir alguém nos primeiros estágios do dunning-kruger. Tem a profundidade de um pires. |
| 16 | `@HipsterTv-xo7co` | Desculpa 3 irmaos... conseguir chegar bem longe aos 35 min. O kra dizer que nao teve problemas em SP quando o propria camara de SP tao caçando a cabeça do prefeito é complicado, esse cara nao quer aceitar um fa |
| 14 | `@butcher_USP45` | Um pseudo especialista em senso comum. Merece um prêmio quem conseguiu ouvir esse cara falando por 4h |
| 14 | `@guilhermegerhardt16` | Programa excelente, bom ter ideias diferentes na mesa, Alessandro sempre é um ótimo convidado onde for. |
| 13 | `@andrepierrot89` | Quase 4 horas de senso comum e pura falta de argumento... raso DEMAIS, só vomita preconceito e parcialidade.

Parabéns por aguentarem, Rodrigão e Robertinho. |

### 9.3 Autores com 3+ comentários: repetição ou conversa nova?
- `@afmg4559` — 16 comentários, 16 textos distintos, repetição máxima 1×, curtidas [8, 6, 4, 4, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]; tokens únicos por texto: [94, 68, 29, 27, 24, 20, 16, 15, 15, 14, 12, 11, 9, 8, 6, 5]
- `@Synyco65465` — 14 comentários, 14 textos distintos, repetição máxima 1×, curtidas [52, 28, 5, 4, 3, 2, 2, 1, 0, 0, 0, 0, 0, 0]; tokens únicos por texto: [28, 25, 24, 22, 22, 16, 16, 14, 12, 12, 8, 7, 5, 4]
- `@FeuerimRinnstein` — 9 comentários, 9 textos distintos, repetição máxima 1×, curtidas [3, 3, 1, 1, 0, 0, 0, 0, 0]; tokens únicos por texto: [51, 49, 48, 33, 29, 22, 13, 11, 3]
- `@Jabacomfarinha` — 8 comentários, 8 textos distintos, repetição máxima 1×, curtidas [3, 1, 0, 0, 0, 0, 0, 0]; tokens únicos por texto: [41, 26, 15, 10, 8, 7, 7, 2]
- `@bauvillesequilhos9857` — 5 comentários, 5 textos distintos, repetição máxima 1×, curtidas [6, 3, 0, 0, 0]; tokens únicos por texto: [23, 11, 7, 6, 4]
- `@FilipeSouto-u9f` — 5 comentários, 5 textos distintos, repetição máxima 1×, curtidas [3, 2, 1, 0, 0]; tokens únicos por texto: [8, 5, 4, 4, 3]
- `@Neon_xxxxx` — 4 comentários, 4 textos distintos, repetição máxima 1×, curtidas [2, 0, 0, 0]; tokens únicos por texto: [12, 11, 10, 9]
- `@brenomelopb` — 4 comentários, 4 textos distintos, repetição máxima 1×, curtidas [4, 1, 0, 0]; tokens únicos por texto: [29, 25, 22, 20]
- `@Geovane_Dias` — 4 comentários, 4 textos distintos, repetição máxima 1×, curtidas [18, 6, 1, 0]; tokens únicos por texto: [67, 37, 16, 13]
- `@DiarioDUP` — 4 comentários, 4 textos distintos, repetição máxima 1×, curtidas [0, 0, 0, 0]; tokens únicos por texto: [24, 19, 14, 14]
- `@vitormoura2719` — 4 comentários, 4 textos distintos, repetição máxima 1×, curtidas [0, 0, 0, 0]; tokens únicos por texto: [17, 15, 14, 8]
- `@podcast3irmaos` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [1, 0, 0]; tokens únicos por texto: [107, 8, 2]
- `@katiabarcellos739` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [0, 0, 0]; tokens únicos por texto: [40, 13, 0]
- `@antoniocarlosmoreiramoreir1708` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [0, 0, 0]; tokens únicos por texto: [11, 10, 8]
- `@patriciaejlersjensen3889` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [3, 2, 0]; tokens únicos por texto: [11, 7, 7]
- `@Togashi-f1t` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [0, 0, 0]; tokens únicos por texto: [10, 5, 4]
- `@E.d.s.o.n_S.i.l.v.a` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [60, 38, 2]; tokens únicos por texto: [50, 26, 14]
- `@christoffersantos3419` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [2, 2, 0]; tokens únicos por texto: [50, 33, 12]
- `@TizilGarras` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [0, 0, 0]; tokens únicos por texto: [31, 18, 2]
- `@Matheus-JW999` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [0, 0, 0]; tokens únicos por texto: [28, 25, 14]

### 9.4 Vocabulário dominante (tokens > 3 caracteres, com > 6 ocorrências)
negao (49), cara (46), comum (33), rodrigao (31), direita (30), esquerda (30), senso (26), aqui (20), todo (19), brasil (19), quem (18), eles (17), sempre (17), lula (17), convidado (16), alessandro (15), quer (15), ouvir (15), dele (15), kkkk (15), pelo (13), realidade (13), podcast (13), comentarios (12), pais (12), igual (12), tudo (11), voces (11), parabens (11), entao (10), vida (10), consegue (10), exemplo (10), falou (10), nunca (10), dizer (10), pela (10), paciencia (10), problema (10), transporte (10), hoje (9), alguem (9), falando (9), povo (9), robertinho (9), publico (9), irmaos (9), debate (9), passar (8), episodio (8), anos (8), pessoal (8), lucro (8), acha (8), intelectual (8), bolha (7), esquerdista (7), renda (7), pode (7), bolsonarismo (7), mano (7), porra (7), comunista (7), china (7), bolsonaro (7)

### 9.5 Menções nominais no público (quem eles nomeiam)
- alessandro : 14
- negao : 45
- rodrigo : 2
- robertinho : 8
- pedro : 1
- lula : 13
- flavio : 3
- bolsonaro : 4
- petista : 2
- pt : 5
- pl : 2
- zanin : 2
- magalu : 1
- dona : 1
- rico : 5
- pobre : 3
- dunning : 1
- senso comum : 18


### 9.6 Top spammers e watchlist conforme as chaves reais do JSON

O arquivo `dados/forense/forense_xEzcY5yQVnM.json` nao devolve a chave `profiling` (por isso a leitura preliminar registrou `{}`): os perfis estao em `profiling_autores` e a rede em `rede_coordenacao`. Abaixo, o conteudo integral dessas chaves.

| Autor | Mensagens | Entropia char | Entropia palavra | TTR | Razao monotema | Suspeito | Cadastrado no dosse |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `@afmg4559` | 16 | 4.183 | 4.019 | 0.573 | 0 % | nao | nao |
| `@Synyco65465` | 14 | 4.170 | 3.662 | 0.680 | 14 % | nao | nao |
| `@FeuerimRinnstein` | 9 | 4.333 | 4.359 | 0.609 | 11 % | nao | nao |
| `@Jabacomfarinha` | 8 | 3.722 | 3.323 | 0.713 | 12 % | nao | nao |
| `@bauvillesequilhos9857` | 5 | 3.856 | 3.056 | 0.764 | 20 % | nao | nao |
| `@FilipeSouto-u9f` | 5 | 3.113 | 2.181 | 0.833 | 60 % | nao | nao |


**Watchlist do Observatorio detectada neste acervo** (2 contas, 1 mensagem cada)

| Autor | IMC score | Mensagens aqui | Polo | Status cadastrado | Tratamento pericial |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `@pedroamaral5139` | 52 | 1 | None | Militância Coordenada | abaixo do limiar de monitoramento (70); sem efeito probatorio |
| `@daniloemrisco3641` | 50 | 1 | None | Militância Coordenada | abaixo do limiar de monitoramento (70); sem efeito probatorio |

**Rede de coordenacao (grafo bipartido autor-frase):** 0 frases coordenadas, 0 autores na rede, 0 arestas, 0 atores em multiplas frases. O grafo esta vazio, o que e consistente com os 287 textos unicos da Camada 3.

**Leitura pericial da Secao 9.6:** as duas menores entropias de caractere entre os seis autores de maior volume sao `@FilipeSouto-u9f` (3,113, monotema 60 %) e `@Jabacomfarinha` (3,722), e ambas seguem dentro da faixa humana do gabarito (H_char acima de 2,2); `total_perfis_suspeitos` e 0. Nenhum dos 6 autores de maior volume esta cadastrado em dossie anterior, e os 2 cadastros detectados tem IMC 50 e 52 com uma mensagem cada, polo `None` -- o polo do cadastro nao e confiavel nesta base e nao sustenta classificacao de campo.

---

## 10. Inclinacao do publico, resolucao temporal e confronto com o Motor V2

A classificação de inclinacao desta secao e **por marcador lexical de primeira coincidencia, com polos
exclusivos**: cada comentario recebe no maximo um rotulo, o do primeiro padrao que casa no texto. Isso quer
dizer que os rotulos medem apenas a fala que nomeia polo ou metodo, e que a maioria silenciosa (68,7 % sem
marcador) nao e redistribuida por inferencia. Os vereditos de fato das alegacoes estao no Volume 02 (Secoes 4
e 5) e nao se repetem aqui; o que se registra e o que o publico fez com elas.

**Normalizacao aplicada as celulas de exemplo:** as quebras de linha do comentario viram ⏎, barras verticais
viram /, e sequencias de duas ou mais interrogacoes finais sao reduzidas a uma unica (o texto integral esta
no JSON da fonte, cujo SHA-256 abre este volume). Nenhuma outra alteracao foi feita; o vocabulario, a ortografia e a
pontuacao restantes sao os do coletor.

### 10.1 Contagem e exemplos por marcador lexical

| Marcador lexical | Comentarios | % da base (291) |
| :--- | :--- | :--- |
| sem marcador / neutro | 200 | 68.7 % |
| critica ao metodo do convidado | 30 | 10.3 % |
| metodo do podcast | 16 | 5.5 % |
| apoio ao convidado | 15 | 5.2 % |
| politica: campo Lula/PT | 15 | 5.2 % |
| politica: campo Flávio/PL | 9 | 3.1 % |
| trabalho e CLT | 6 | 2.1 % |
| **Total da base** | **291** | **100,0 %** |

#### 10.1.1 Critica ao metodo do convidado (30 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 29 | `@arthurasobrab9093` | esse cara desvia de todos os argumentos do rodrigão entrando em assuntos diferentes |
| 21 | `@allanoliveira1980` | O convidado é a expressão maior do senso comum. |
| 16 | `@leandrooliveira6623` | Que agonia é ouvir alguém nos primeiros estágios do dunning-kruger. Tem a profundidade de um pires. |
| 14 | `@butcher_USP45` | Um pseudo especialista em senso comum. Merece um prêmio quem conseguiu ouvir esse cara falando por 4h |
| 13 | `@andrepierrot89` | Quase 4 horas de senso comum e pura falta de argumento... raso DEMAIS, só vomita preconceito e parcialidade. ⏎ Parabéns por aguentarem, Rodrigão e Robertinho. |
| 11 | `@jhonilucas5721` | O cara é uma metralhadora de senso comum |
| 6 | `@troll315` | Mais um doidinho de bairro arrotando senso comum, parabéns pela paciência, eu não aguentei chegar nos primeiros 30 minutos ⏎ Chamem alguém inteligente de direita, pelo menos ⏎ Esse é mais um que |

#### 10.1.2 Metodo do podcast (16 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 38 | `@E.d.s.o.n_S.i.l.v.a` | O "problema" do Podcast 3 Irmãos é que eles subiram muito o nível do debate com Breno, Machado, Jones, Michele, Farinazzo, Humberto, Elias etc Nada contra o Negão, parece ser gente boa, ocor |
| 8 | `@afmg4559` | Essa é a democracia de vcs, só caras de esquerda podem ir no 3 irmãos? kkkk ⏎ Público desse podcast está mto ideológico, não era assim há anos atrás... |
| 3 | `@Sergioramos-zd9wn` | É importante o podcast trazer também convidados de direita, pra gente lembrar quão limitados eles são. |
| 3 | `@jfjuniorr` | Esse tonto falando do correio! Pergunta de o correio americano tem lucro! |
| 3 | `@Lauriiii123` | So queria dizer que ontem vi o vosso chat pela primeira vez,e com todo respeito é muita gente mal educada, de verdade nunca tinha visto nada igual, que porcaria, sou angolana, acompanho algu |

#### 10.1.3 Apoio ao convidado (15 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 72 | `@EstevanLucas.7` | Parabéns pela paciência Rodrigão... convidado dolorido de ouvir.... infelizmente eu desisti e não aguentei terminar o episódio... |
| 14 | `@guilhermegerhardt16` | Programa excelente, bom ter ideias diferentes na mesa, Alessandro sempre é um ótimo convidado onde for. |
| 6 | `@bauvillesequilhos9857` | Nunca vi um discurso tão equilibrado!! O cara é muito sensato. |
| 4 | `@eltoncerqueira898` | Esse pod cast é muito bom quando aborda outras questões.. ⏎ Mais politicamente são inviezado.. ⏎ Desonestos com a audiência... ⏎ Potencializando a polarização no Brasil ⏎ Parabéns pelo sucesso do ca |
| 3 | `@patriciaejlersjensen3889` | Rodrigão como sempre a sensato e paciência. |

#### 10.1.4 Politica: campo Lula/PT (15 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 5 | `@coolrosinhadacidinha` | VER O ALESSANDRO PASSAR PANO É MUITO TRISTE ... PREFEITOS DO PL OU COLIGADO AO FLÁVIO IMPEDIRAM SIM ÔNIBUS DE SAÍREM DA GARAGEM O PT PEDIU PRA PRORROGAR NESSAS CIDADES .. FLÁVIO TAMBÉM PEDIU |

#### 10.1.5 Politica: campo Flávio/PL (9 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 16 | `@HipsterTv-xo7co` | Desculpa 3 irmaos... conseguir chegar bem longe aos 35 min. O kra dizer que nao teve problemas em SP quando o propria camara de SP tao caçando a cabeça do prefeito é complicado, esse cara na |
| 7 | `@gknaparada` | @brenomelopb Vamos aplicar o capitalismo chinês aqui então, terras 100% públicas, bancos quase 100% públicos, 350.000 estatais, controle do mercado financeiro, e partido único comunista? |
| 4 | `@hanaprates2390` | Exemplo de lucro de uma estatal foi, durante o Governo Bolsonaro, a Itaipu Binacional deu lucro e, com o dinheiro, foi construída a pinte entre Brasil e Paraguai que, há anos, não saia do p |
| 3 | `@Wesker-k9f` | ​​ @gknaparada Vamos, mas substitua o Partido Comunista por um partido local, inserido na realidade política brasileira, que persiga qualquer tentativa de conduzir essa sociedade ao ideal ma |

#### 10.1.6 Trabalho e CLT (6 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 12 | `@PhilipJoseph-o2t` | Sou nacionalista, normalmente converso com a esquerda, muito mais com a esquerda do que a direita, mas pelos comentários arrogantes e repugnante que presenciei hoje pela galera da esquerda p |
| 3 | `@Jabacomfarinha` | REALIDADE DO TRABALHADOR QUE NAO PODE SE COMPROMOMETER,MAS FALA O QUE ACHA DE FORMA AMIGAVEL. |

#### 10.1.7 Leitura pericial da inclinacao

* **A critica ao metodo do convidado supera o apoio ao convidado por 2 para 1** (30 contra 15 comentarios; 10,3 % contra 5,2 % da base) e, sobretudo, supera em curtidas: quatro das cinco primeiras posicoes do ranking de engajamento (72, 60, 40 e 38) sao desqualificacao de metodo, nao de campo politico. A posicao restante (52, `Só terminei esse episódio porque gosto muito de vocês`) é fidelidade à casa — que coexiste com a crítica ao convidado.
* **O vocabulario e o veredito.** `negao` aparece 49 vezes e `cara` 46, mas o par decisivo e `senso` (26) com `comum` (33), colado em 18 comentarios. A base nao discutiu as alegacoes: discutiu a ausencia de metodo ao formula-las.
* **Campo politico:** 15 comentarios no campo Lula/PT contra 9 no campo Flavio/PL. Somado aos 16 comentarios de `metodo do podcast` (que cobram tanto o convidado quanto a propria casa), o perfil e de audiencia que se posiciona majoritariamente contra o convidado, mas que nao o trata como adversario eleitoral externo: trata como hospede decepcionante.
* **Nao ha sinal de coordenacao na opiniao, e isso tambem e um achado:** os 200 comentarios sem marcador indicam que a reacao nao foi reduzida a um script de campo. A unanidade tematica (o mesmo termo `senso comum` em autores distintos, sem sobreposicao textual) e convergencia, nao coordenacao.

### 10.2 Resolução temporal real do acervo
- `resolucao_seg` devolvido pelo coletor: 86400 s → 224 comentários, 3600 s → 64 comentários, 60 s → 3 comentários
- padroes de tempo_relativo: N day ago -> 197, N hours ago -> 58, N day ago (edited) -> 18, N days ago -> 9, N hour ago -> 4, N minutes ago -> 3, N hours ago (edited) -> 2
- carimbos derivados (`timestamp`): 30/10/2026 15:35 a 02/11/2026 03:19 UTC (janela de 59.7 h); `origem_timestampo` = [('bracket_tempo_relativo', 291)]
- capturado em: [('1793590513', 291)]
- 197 de 291 comentários declaram apenas "1 day ago": a resolução mediana de 86.400 s publicada na Camada 1 decorre disso, e não de estimativa do analista.

### 10.3 Telemetria do Motor V2 (confronto) — forense_xEzcY5yQVnM.json
- cadencia_valida: **False** · resolução mediana: 86400 s · bucket: 86400 s
- chaves de telemetria: total_com_timestamp=291, total_sem_timestamp=0, cadencia_valida=False, bucket_seg=86400, aviso=resolução temporal de 86400s → janelas de 24 h; cadência por minuto é inexistente, mensagens_fora_do_zscore=0
- entropia: {"global": {"media_shannon_char": 4.003, "media_shannon_palavra": 3.754, "media_herdans_c": 0.972, "sinteticos_estimados": 2, "organicos_estimados": 280}, "clusters": {}}
- near-duplicates: {"total_textos_analisados": 287, "textos_unicos": 287, "pares_jaccard_confirmados": 0, "grupos_near_dup": 0, "total_scripts_confirmados": 0, "total_scripts_suspeitos": 0, "total_ruido_filtrado": 0, "total_exact_scripts": 0, "scripts_coordenados_multi_autor": [], "scripts_suspeitos": [], "ruido_filtr
- DISARM: {"ttps": [], "total_ttps_detectados": 0}
- ACH: {"hipoteses": {"H1": "Reação Popular Orgânica e Espontânea", "H2": "Militância Emocional Sem Coordenação Central", "H3": "Operação de Influência Coordenada (CIB / Astroturfing)"}, "evidencias": [], "inconsistencias": {"H1": 0, "H2": 0, "H3": 0}, "hipotese_vencedora": "H1: Reação Popular Orgânica e Espontânea", "confianca_pct": null}
- watchlist: []
- profiling: {}
- chaves de topo do JSON: total_messages, video_id, telemetria, entropia, near_duplicates, profiling_autores, rede_coordenacao, clusters, disarm_ttps, ach_heuer
