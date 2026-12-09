# DOSSIE R215 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## REPORTAGEM MOSTRA COMO O UENOBANK QUEBROU | Canal: História Cabeluda | Gustavo Gaiofato

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_e2M2pT4M2bM.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_e2M2pT4M2bM.json) | Hash: `111681e81af5f1fbb4a6e6190fafabd7ed8f655a2985e5f925f771c0d8849c30`
* **Telemetria Forense:** [`dados/forense/forense_e2M2pT4M2bM.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_e2M2pT4M2bM.json) | Hash: `e69ff87c6e1b61a0db523ef50c82bc6377b692b3b52bc34a9e25843941b71e5c`
* **Auditoria de Publico:** [`dados/auditoria_publico_e2M2pT4M2bM.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_e2M2pT4M2bM.json) | Hash: `3aab79d30a0f45cd82b91f164a4b80932311b7818860ccbe19bafde6efe7e526`
* **Replay de Live Chat:** [`dados/live/live_chat_e2M2pT4M2bM_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/live_chat_e2M2pT4M2bM_stream.jsonl) | Hash: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 111,396 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 3,276 curtidas | Ratio Likes/Views: **2.94%** |
| **Comentários Processados** | 117 comentários auditados | |
| **Autores Únicos Identificados** | 95 autores | |
| **Autores de Msg Única (Orgânicos)** | 79 (83%) | |
| **Taxa Global de Engajamento** | **3.046%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-07 11:52:14 → 2026-11-09 19:22:14 (3330 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 86400 s |
| Janela de agregação | 86400 s |
| Buckets distintos | 3 |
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
* **Entropia de Caractere Media ($H_{char}$):** $3.887$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.479$ bits/token
* **Herdan's C Medio:** $0.967$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$ com texto):** **2 mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** 2
* **Mensagens Organicas Estimadas:** 106

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 114 | **Textos Unicos:** 114
* **Pares Jaccard Confirmados (J >= 0,75):** 1
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 1


**Scripts Suspeitos:**
| Script | Ocorr. | Autores |
| :--- | :---: | :---: |
| *"Se fosse Lueno ao invés de ueno, não teria quebrado...."* | 2x | 2 autores |


### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 2**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@Tablete-c7b** | 39.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@franklenoencarnacao** | 55.0 | 2 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| — | — | — | Nenhum spammer de alto volume |

**Total de Perfis Suspeitos (alto volume + baixa diversidade):** 2

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** 0
* **Nos na Rede (autores):** 0
* **Arestas (participacoes):** 0

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* Nenhum TTP com limiar de confiança atingido detectado.

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |
| :--- | :---: | :---: | :---: |
| **2 perfis com comportamento suspeito (volume alto + single-topic > 70%)** | I | C | C |
| **Escores de Inconsistencia** | **1** | **0** | **0** |
| **Classificacao / Veredito** | 1 | 🟢 **VENCEDORA** | 0 |

**Conclusao Forense:** Hipotese vencedora: **H2: Militância Emocional Sem Coordenação Central**

---

## 11. Publicacao de Comentarios (Base Integral Consultavel)

> **Principio:** todo numero deste volume precisa ser reconferivel. Esta secao publica os comentarios que sustentam as metricas acima, com autor, curtidas e texto literal. Fonte: [`dados/comments/comments_e2M2pT4M2bM.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_e2M2pT4M2bM.json) e [`dados/auditoria_publico_e2M2pT4M2bM.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_e2M2pT4M2bM.json).

### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao

| Metrica | Valor | Leitura |
| :--- | ---: | :--- |
| Comentarios na base | 116 | Universo auditado |
| Autores unicos | 95 | Diversidade de vozes |
| Curtidas somadas | 807 | Peso total da conversa |
| Media / Mediana | 6.96 / 1.0 | Cauda longa: media muito acima da mediana |
| Maximo em um comentario | 136 | Pico de adesao |
| Indice de Gini das curtidas | **0.815** | 0 = igualdade perfeita, 1 = concentracao total |
| Comentarios com zero curtidas | 38.8% | Volume de reacao silenciosa |
| Concentracao top-5 / top-10 | 51.1% / 66.8% | Quanto do engajamento esta em poucas mensagens |
| Comentarios-raiz (1o nivel) | 80 | Conversa efetivamente iniciada |
| Respostas (threads) | 36 | Dialogo, nao so despejo |
| Maior thread | 7 respostas | Ponto de maior disputa |

> ⚠️ O campo is_reply da fonte é sempre true (threads achatadas); a classificação acima usa parent_id.

### 11.2 Perfil Discursivo (Lexico PT-BR)

| Registro | % da base | Significado |
| :--- | ---: | :--- |
| **neutro** | 72.4% | Sem marcador lexico dominante |
| **escarnio** | 10.3% | Zombaria, desqualificacao por riso |
| **tecnico** | 9.5% | Argumento verificavel, dados, institucional |
| **indignacao** | 4.3% | Acusacao moral, denuncia |
| **elogio** | 3.4% | Aprovacao do canal ou de terceiro |

> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. Nao substitui leitura humana: serve para dimensionar o tom dominante.

### 11.3 Atores Nomeados pelo Publico

| Ator | Mencoes | Curtidas acumuladas |
| :--- | ---: | ---: |
| **Banco Master** | 4 | 10 |
| **Lula** | 3 | 11 |
| **Jair Bolsonaro** | 2 | 25 |
| **Eduardo Bolsonaro** | 1 | 13 |
| **Donald Trump** | 1 | 6 |

> Quem o publico nomeia revela sobre o que ele efetivamente falou — diferente de sobre o que o video falou.

### 11.4 Segunda Tela — Minutos Citados pela Audiencia

**1 citacoes de minutagem** feitas por 1 autores distintos.

| Decil do video | Citacoes |
| :--- | ---: |
| 0–10% | 0 |
| 10–20% | 0 |
| 20–30% | 0 |
| 30–40% | 0 |
| 40–50% | 0 |
| 50–60% | 0 |
| 60–70% | 0 |
| 70–80% | 0 |
| 80–90% | 1 |
| 90–100% | 0 |

| Minuto | Autor | Curtidas | Comentario |
| :---: | :--- | ---: | :--- |
| `14:30` | @CasanovaLucas | 1 | 14:30 o primeiro passo é o impeachment para que ele perca diteitos políticos, Gustavo. Depois disso é que ele pode ser réu do caso |

### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)

| # | Autor | Curtidas | Comentario |
| ---: | :--- | ---: | :--- |
| 1 | @lucasmatos4115 | 136 | Continuem assistindo e seguindo os conselhos da Brasil Paralelo. |
| 2 | @gcr_0825 | 105 | não tem como não pensar que era um esquema q colapsou logo após o tariflavio perder a eleição kkkk |
| 3 | @staalocom | 80 | Se fosse bueno ao invés de ueno, não teria quebrado. |
| 4 | @Dudes24 | 47 | Agora só falta a Argentina quebrar com Milei tbm |
| 5 | @allanjones15 | 44 | Lembrando que o dinheiro não "evapora". Ele vai pra outro lugar. E não é pro bolso do povo... |
| 6 | @giulia5699 | 29 | Cara, teve um MOVIMENTO COORDENADO da extrema direita pra promover o Paraguai a "futura Suíça", incentivar imigração de brasileiros. Com influenciadores, etc. Alguém precisa olhar pra isso! |
| 7 | @marianapacificoo | 28 | Acho q já tá quebrada, viu |
| 8 | @kassiazoldyck | 24 | Pessoal que foi embora para o Paraguai, PODEM FICAR AÍ. |
| 9 | @geovanagalvao5250 | 24 | E os influencers comprados vendendo super essa ideia de morar lá kkkkkkkk inclusive vi um vídeo de mais de 1 milhão de visualizações postados uns dias atrás |
| 10 | @cbdiniz1338 | 22 | Já quebrou, Milei se sustenta pq tá puxando empréstimo do FMI mais doq bezerro puxa leite da teta da vaca |
| 11 | @GustavoBizoni | 19 | -Vamos para o Paraguai para prosperarmos financeiramente e virarmos ricos! -Vamos para o quê? -Paraguai   😂😂😂😂😂 |
| 12 | @luisvileladireto | 16 | Onde fica uma agência do ueno? Passa o endereço Kkkkk C liga meu Abre conta em um banco que existe |
| 13 | @vendopalavras | 15 | O plano era os brasileiros levarem dinheiro pra esse banco e dar o golpe |
| 14 | @thiagoaguiar4650 | 14 | Moeda deles valendo menos do que palavra de Bolsonaro... Já quebrou há muito tempo. |
| 15 | @JoelhoDePorcão | 13 | Já se especula q influenciadores do mundo político e econômico estão envolvidos em algum grau com o UENO bank, muita propaganda em favor do banco, e propaganda em massa em prol de uma migração ao Paraguai..... |
| 16 | @FrancieliFernandes-v7q | 13 | Verdade parece que esse banco patrocinou um evento que o Eduardo bananinha divulgou |
| 17 | @augustosampaio8579 | 11 | ​ @jorgecarvalho3517  aconteceu, e quem causou isso é amiguinho do Bolsonaro. |
| 18 | @lucianarodrigues3868 | 10 | Quando a esmola for demais, sempre desconfie. O banco oferecia até 50% de desconto em compras no cartao de crédito!!!! |
| 19 | @Bruno_Felipe | 9 | Amigo, você ultrapassou o limite do humor por hoje 😂😂 |
| 20 | @michaelalbuquerque4044 | 7 | Ué, a Liberalolândia não era perfeita, sem impostos e o futuro da economia? |
| 21 | @coelhoazul | 7 | 🐻🍒🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈🏳️‍🌈 Eu e meu marido votamos no Presidente Lula. Viva o Brasil. |
| 22 | @dimitri6662 | 7 | Collor com cararacteristicas paraguaias |
| 23 | @marcoscarra6828 | 7 | Estava pensando nisso ontem e pra mim sim: era um esquema Um esquema montado pra tirar dinheiro de paraguaios, que aumentou quando viram que podiam tirar dinheiro de bolsoasnos. Pena eu não tenho. Só se enganou quem quis. |
| 24 | @harizia | 6 | E o Trump perdendo o legislativo nos EUA. |
| 25 | @Luiz-j7o8o | 5 | Ueno e Banco Master. O segundo só não virou o primeiro porque Bozo não foi reeleito em 22. A estrutura é a mesma. |

### 11.6 Faixa Intermediaria (Mediana de Curtidas)

> Comentarios no meio da distribuicao — representam o participante tipico, nao a minoria mais curtida.

| Autor | Curtidas | Comentario |
| :--- | ---: | :--- |
| @gdoorbackup | 1 | O fundo garantidor do Paraguai, devolverá mas vai descontar qualquer dívida que a pessoa tiver, isto é, se houver qualquer parcelamento em nome do cliente será descontado |
| @jayusher2 | 1 | parece q é um modus operandi que estao copiando, na Bolívia faz 2 anos igual criaram um banco novo, Banco Fasil, outro esquema de golpe, quebrou e robou o dinheiro das pessoas |
| @Verdinandomartins | 1 | O UENO foi de ENO e se dissolveu... |
| @sergioyoshinaga2449 | 1 | Quem tá com a roela do Eno? |
| @JoiceAmandaLM | 1 | Teve o processo de impeachment, o ex presidente está inelegível e em prisão domiciliar. Ouvi ontem em uma notícia. |
| @lianj.2902 | 1 | Collor(ado) Não resisti ao trocadilho 😅 |
| @RivokillMTG | 1 | QUEM TÁ COM A RUELA DO UENO 🎶 🎵 |
| @juunenoir | 1 | E vamos guardar dnv o dinheiro de baixo da cama |
| @esgn.design | 1 | ainda bem que pegaram varios otarios e botaram eles pra fora de casa, estou tranquilo agora |
| @CasanovaLucas | 1 | 14:30 o primeiro passo é o impeachment para que ele perca diteitos políticos, Gustavo. Depois disso é que ele pode ser réu do caso |
| @Tablete-c7b | 1 | Ueno é giria pra bueno |
| @ChristianSchafer-mp4sk | 1 | vi o que voce fez, hahahah. me faz lembrar do lugar mais merda que trampei, o cartão de alimentação era swile, e a brincadeira era de que até o "smile" era ao contrário |

### 11.7 Comentarios sem Nenhuma Curtida

| Autor | Comentario |
| :--- | :--- |
| @anonimo-k4j1j | El Tigre Guarani perdió sus dentes 😂😂😂😂 |
| @rosanenobrega5038 | Mas eu falo, paredão para esse desgraçado! |
| @KaijuChe | https://youtu.be/bUgFnbL0WiQ Patriotas, quem tá com a ruela do Eno?? |
| @Niqueniqunho | Falta ódio no povo. Como é possível alguém faz isso com o próprio povo e sair ileso? Tinha quer pegar pra exemplo do que não se deve fazer! Esses políticos cagam na nossa cabeça o tempo todo e saem tranquilos, "con la suya". |
| @InformaçãoVegana | Mas a direita defende governo zero, vai aceitar receber dinheiro do governo? |
| @InformaçãoVegana | E se não tivesse o Governo ? |
| @InformaçãoVegana | Se fosse Lueno ao invés de ueno, não teria quebrado. |
| @rayom3748 | ouvi dizer que alem disso também perderam a ruela |
| @nelsoneduardochagas3542 | Ueno perdeu o anel. Alguém achou o anel do Ueno?! |
| @marinamoreno408 | O banco era o chaves vendendo churros pra ele mesmo.... |
| @caikealves5054 | Imagina se fosse HUE bank |
| @gabrieloliveira744 | Fernando collor 2.0 |

### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)

| Autor | $H_{char}$ | Curtidas | Comentario |
| :--- | ---: | ---: | :--- |
| @giulia5699 | 4.75 | 29 | Cara, teve um MOVIMENTO COORDENADO da extrema direita pra promover o Paraguai a "futura Suíça", incentivar imigração de brasileiros. Com influenciadores, etc. Alguém precisa olhar pra isso! |
| @KaijuChe | 4.75 | 0 | https://youtu.be/bUgFnbL0WiQ Patriotas, quem tá com a ruela do Eno?? |
| @franklenoencarnacao | 4.64 | 0 | LUCIANO HANG: O PATRIOTISMO QUE RECEBEU AJUDA DO ESTADO BRASILEIRO  O dono da Havan agora olha para o Paraguai e apresenta o país como exemplo de desenvolvimento, convidando empresários a conhecer as oportunidades de negócios por lá. Ao mesmo tempo, utiliza o ambiente político para atacar o Brasil e o governo Lula.  Mas existe uma história que não pode ser esquecida.  A Havan cresceu também com fi… |
| @lianj.2902 | 4.53 | 5 | Sou a favor do Brasil montar uma forte polícia de imigração - igual o ICE - para devolver para o Paraguai todos os brasileiros que inventarem de voltar para cá. Já tenho até um nome para esta polícia: VaICE  (VaICE e não volte mais!) 🤣🤣 |
| @luisvileladireto | 4.52 | 3 | @NinjaGaiden-z7tse você não sabe o que é um meme, pesquisa no Google. Ninguém aqui tem que te explicar o básico |
| @augustosampaio8579 | 4.47 | 2 | ​ @jorgecarvalho3517  onde eu fui baba ovo de político no meu comentário? Você sabe ler e interpretar um texto simples? |
| @luisvileladireto | 4.46 | 3 | @NinjaGaiden-z7t quem devia pesquisar é você, porque é um meme. In on 🫏 |
| @Niqueniqunho | 4.46 | 0 | Falta ódio no povo. Como é possível alguém faz isso com o próprio povo e sair ileso? Tinha quer pegar pra exemplo do que não se deve fazer! Esses políticos cagam na nossa cabeça o tempo todo e saem tranquilos, "con la suya". |
| @kassiazoldyck | 4.44 | 24 | Pessoal que foi embora para o Paraguai, PODEM FICAR AÍ. |
| @NinjaGaiden-z7t | 4.43 | 0 | Há várias agências pelo país todo, inclusive com atendimento 24 horas. Qie tal pesquisar antes de escrever? Kkkk |

### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)

> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente para nao transformar emoji em prova de automacao.

| Autor | $H_{char}$ | Texto literal | Classificacao |
| :--- | ---: | :--- | :--- |
| @JoãoGuilhermeBeltrão | 0.0 | `🔥` | Reacao afetiva |
| @RodrigoPollefrone | 0.0 | `❤❤❤❤❤❤❤` | Reacao afetiva |
| @left_cuts | 0.37 | `Kkkkkkkkkkkkkk` | Texto curto |
| @HAROI737 | 1.34 | `kkkkkkkkkkkkkkkkkkkkkk coe cara` | Texto curto |
| @catarinayikake4820 | 1.63 | `kkkkkkkkk piada` | Texto curto |
| @renatoalmeida9148 | 2.4 | `Clássico ksksksksksk` | Texto curto |
| @liananara2897 | 2.58 | `Bom dia 💐` | Texto curto |
| @ghostyishS2 | 2.95 | `Já quebrou` | Texto curto |
| @Tablete-c7b | 3.12 | `Pirâmide né` | Texto curto |
| @naysc_ | 3.16 | `Brasil paralerdos` | Texto curto |

### 11.11 Teste de Brigada Temporal

| Parametro | Valor |
| :--- | :--- |
| Aplicavel | NAO |
| Resolucao mediana dos timestamps | 86400.0 s |
| Minutos distintos observados | 15 |
| Media de mensagens por minuto | 7.73 |
| Picos com Z > 3,0 | 1 |
| Fundamento | resolução de 86400s impede leitura por minuto |

> **Limite declarado:** sem resolucao de segundos nao existe teste de coordenacao temporal. A ausencia de picos nesta base mede a granularidade da fonte, nao a inexistencia de coordenacao.

---

*Base auditada: 116 comentarios. Gerado por `scripts/auditar_publico.py` em 2026-11-09 23:52:38 BRT.*


---

## 9. Catálogo Estruturado de Atores da Audiência

**Base:** 116 comentários · 95 autores únicos · 807 curtidas · 80 raízes e 36 respostas · janela de 07 a 09/11/2026 (BRT).

| Perfil de Ator | Autor(es) Representativo(s) | Likes | Padrão Discursivo | Leitura de Inteligência |
| :--- | :--- | ---: | :--- | :--- |
| **Ironia anticanal-bolsonarista (núcleo)** | @lucasmatos4115 (136), @gcr_0825 (105), @marianapacificoo (28), @naysc_ (4) | 136 / 105 / 28 / 4 | *"Continuem assistindo e seguindo os conselhos da Brasil Paralelo."*; *"não tem como não pensar que era um esquema q colapsou logo após o tariflavio perder a eleição"*; *"Brasil paralerdos"* | O comentário mais curtido (136 = **16,8% dos likes da base**) é uma ironia que **não menciona o Ueno**: aponta para a fonte da ilusão (Brasil Paralelo). A audiência processa o vídeo econômico como **capítulo do mesmo enredo** dos dossiês R212/R213 |
| **Analista econômico espontâneo** | @allanjones15 (44), @cbdiniz1338 (22), @PerspectivaPopular (2), @Fhormax (1), @beneditohenriques1131 (2) | 44 / 22 / 2 / 1 | *"Lembrando que o dinheiro não 'evapora'. Ele vai pra outro lugar. E não é pro bolso do povo"*; *"Milei se sustenta pq tá puxando empréstimo do FMI"*; *"Banco central é independente do estado, mas totalmente dependente do rentismo"* | **Fenômeno central desta base:** o 4º e o 6º comentários mais curtidos são **tese econômica autônoma**, não reação ao vídeo. A audiência do Gaiofato **acrescenta argumento**, não apenas concorda |
| **Denunciante de coordenação** | @giulia5699 (29), @JoelhoDePorcão (13), @geovanagalvao5250 (24), @vendopalavras (15), @elsonguilherme4883 (1) | 29 / 13 / 24 / 15 | *"teve um MOVIMENTO COORDENADO da extrema direita pra promover o Paraguai a 'futura Suíça'... Alguém precisa olhar pra isso!"*; *"Já se especula q influenciadores do mundo político e econômico estão envolvidos em algum grau com o UENO bank"* | **Achado mais relevante:** a audiência formula, **sem indução do vídeo** (que não menciona a Brasil Paralelo), a hipótese de coordenação da promoção do Paraguai. É a convergência espontânea entre a Asa B do R215 e o Relatório Especial da Brasil Paralelo |
| **Trocadilhista / memetizador** | @staalocom (80), @GustavoBizoni (19), @luisvileladireto (16), @RivokillMTG (1), @jogador.triste.hipotético (0), @nelsoneduardochagas3542 (0) | 80 / 19 / 16 | *"Se fosse bueno ao invés de ueno, não teria quebrado"*; *"Vou para o Paraguai para virarmos ricos! ...Paraguai"*; *"QUEM TÁ COM A RUELA DO UENO"* | O 3º comentário mais curtido é um **trocadilho**. O bordão "quem tá com a ruela do Ueno" virou corrente (6 variações). Humor como forma de digestão do trauma econômico coletivo |
| **Expatriado / crítico da emigração** | @laugonzalezcerrado (2), @kassiazoldyck (24), @thiagoaguiar4650 (14), @lianj.2902 (5, 2, 1) | 24 / 14 / 2 | *"A gente chama de Malo Bank 😂 só rimos pra não chorar. Paraguaia por aqui"*; *"Pessoal que foi embora para o Paraguai, PODEM FICAR AÍ."*; *"Moeda deles valendo menos do que palavra de Bolsonaro"* | Presença de **voz paraguaia nativa** na audiência (1 caso) e de hostilidade explícita ao retorno dos emigrantes — indicador de que a migração deixou de ser pauta econômica e virou pauta identitária |
| **Antipetista / pró-Bolsonaro** | @NinjaGaiden-z7t (0), @jorgecarvalho3517 (0) | 0 / 0 | Defesa do banco e ataque a quem ironiza: *"Há várias agências pelo país todo, inclusive com atendimento 24 horas. Qie tal pesquisar antes de escrever?"*; *"chegou o baba ovo de politico"* | **Zero curtidas nos dois polos.** A defesa do Ueno é feita por um usuário que **não entendeu o meme** e é corrigido pela própria audiência (`00:03` de @luisvileladireto: *"é um meme... pesquisa no Google"*) |
| **Crítico do próprio canal** | — (nenhum detectado) | — | O filtro alvo + verbo crítico **não encontrou nenhuma crítica dirigida a Gaiofato** nesta base | Ausência relevante: em 116 comentários, **ninguém critica o apresentador**. Base de alta fidelidade, o que reduz o contraditório interno e deve ser lido como limite da amostra |
| **Reação afetiva pura** | @RodrigoPollefrone, @liananara2897, @JoãoGuilhermeBeltrão, @left_cuts | 0 | *"❤❤❤❤❤❤❤"*, *"Bom dia 💐"*, *"🔥"*, *"Kkkkkkkkkkkkkk"* | 2 comentários com conteúdo não-linguístico. **Não são bots** — são saudações e risadas |

### 9.1 Leituras transversais

| Indicador | Valor | Interpretação |
| :--- | ---: | :--- |
| Gini das curtidas | **0,815** | Concentração alta, mas **menor que no R214 (0,861)**: nesta base há mais comentários médios com tração |
| Top-5 / Top-10 | 51,1% / 66,8% | Metade do engajamento em cinco mensagens — cauda longa típica de audiência de nicho |
| Comentários com zero curtida | 38,8% | Quase 4 em 10 não repercutiram |
| Maior thread | **7 respostas** (@Dudes24) | Discussão real: a thread de maior engajamento é sobre a **Argentina de Milei**, não sobre o Paraguai — a audiência projeta o caso para o continente |
| Comentários com timestamp | **1** (14:30, @CasanovaLucas, corrigindo o rito do impeachment) | **Segunda tela quase inexistente** nesta base: a audiência comenta tese, não minutagem — comportamento oposto ao do R214 (26 timestamps) |
| Contas da watchlist | 2 (@Tablete-c7b IMC 39; @franklenoencarnacao IMC 55) | Ambas **abaixo do limiar de alerta (≥70)** e com 2 mensagens cada. **Não constituem indício de operação** |
| Reviravoltas irônicas detectadas | 0 | Nenhum comentário com padrão "cita e subverte" — a ironia desta base é direta, não invertida |

---

## 10. Inclinação Política do Público — Leitura Quali-Quantitativa

| Eixo de Inclinação | Evidência Quantitativa | Interpretação |
| :--- | :--- | :--- |
| **Dominância crítica à direita e ao "paraíso paraguaio"** | Os três comentários mais curtidos (136, 105, 80) atacam a Brasil Paralelo, o "esquema" pós-derrota de Flávio e o próprio nome do banco | A base é **majoritariamente de esquerda ou antipetismo crítico**, com foco no **agente da ilusão** (mídia e influenciadores), não apenas no banco |
| **Perfil discursivo** | Neutro 72,4% · Escárnio 10,3% · Técnico 9,5% · Indignação 4,3% · Elogio 3,4% | **Registro predominantemente analítico**: a maior fatia de comentários "técnicos" (9,5%) é quase o triplo da do R214 proporcionalmente, e o escárnio cai para menos da metade (10,3% contra 21%) |
| **Autonomia argumentativa** | 4º e 6º mais curtidos (44 e 22 likes) são teses econômicas próprias: *"o dinheiro não evapora, vai pra outro lugar"* e *"Milei se sustenta puxando empréstimo do FMI"* | A audiência **não depende do vídeo para argumentar** — indicador de capital cultural econômico acima da média do YouTube político brasileiro |
| **Convergência espontânea com a tese do Observatório** | 5 comentários sobre "movimento coordenado" e "influenciadores comprados" somando **82 likes (10,2% da base)**, sem que o vídeo mencione a Brasil Paralelo | **Achado de inteligência:** a audiência chegou sozinha à hipótese que o Relatório Especial da Brasil Paralelo desenvolveu com base documental. Convergência independente reforça a robustez da tese |
| **Heterogeneidade de registro** | Trocadilho (80 likes), análise (44), denúncia (29), ironia política (105), voz paraguaia nativa (2) | Base **diversificada em forma, convergente em direção**: cinco registros distintos apontando para a mesma conclusão |
| **Contraditório interno ausente** | 0 comentários críticos ao canal | Limite da amostra: a ausência de crítica pode indicar fidelidade da base **ou** moderação eficaz. O dossiê registra a ambiguidade em vez de escolher a leitura lisonjeira |
| **Ausência de coordenação** | 0 scripts (Jaccard ≥ 0,75 em 111 textos) · 0 TTPs DISARM · 2 contas de watchlist com IMC 39 e 55 | A hipótese H3 (CIB) **não encontra indício material**. O motor elege H2 por exclusão de H1 (2 perfis suspeitos), mas **sem evidência positiva de coordenação** — ver Volume 03, Camada 7 |
| **Veredito de inclinação** | **Audiência orgânica, tecnicamente letrada, crítica à promoção do Paraguai e com forte autonomia argumentativa; núcleo ativo pequeno e sem contraditório interno detectável** | Compatível com reação orgânica de nicho educacional. **Não extrapolável** para o eleitorado: 116 comentários de um canal de história não medem opinião pública |

> **Limite metodológico declarado:** 116 comentários e 807 curtidas são base pequena. Os percentuais descrevem **esta base**, não a audiência total (111.396 visualizações) nem o eleitorado brasileiro. Nenhuma extrapolação eleitoral é feita a partir destes números.
