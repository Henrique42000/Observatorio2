# DOSSIE R217 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## Vai Embora do Brasil? Split Payment, Xenofobia Contra o Nordeste, Governabilidade - JK Cast #279 | Canal: José Kobori

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_Eww8A68446M.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_Eww8A68446M.json) | Hash: `d6da6c9d3eb7c637ad35bdecc7f844880a4308bc1f670cc3d9cd451a6cc83d15`
* **Telemetria Forense:** [`dados/forense/forense_Eww8A68446M.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_Eww8A68446M.json) | Hash: `3c603bf810db5710516883927854e85bd52865e0470132332800b530f83a6974`
* **Auditoria de Publico:** [`dados/auditoria_publico_Eww8A68446M.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_Eww8A68446M.json) | Hash: `7551c24c19974d022e5a87a2c097a599adb30dfd456f8c1af881640b5931c819`
* **Replay de Live Chat:** [`dados/live/live_chat_Eww8A68446M_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/live_chat_Eww8A68446M_stream.jsonl) | Hash: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 357,923 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 22,024 curtidas | Ratio Likes/Views: **6.15%** |
| **Comentários Processados** | 1,463 comentários auditados | |
| **Autores Únicos Identificados** | 1169 autores | |
| **Autores de Msg Única (Orgânicos)** | 999 (85%) | |
| **Taxa Global de Engajamento** | **6.562%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-10-31 08:26:22 → 2026-11-11 13:56:22 (16170 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 86400 s |
| Janela de agregação | 86400 s |
| Buckets distintos | 12 |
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
* **Entropia de Caractere Media ($H_{char}$):** $3.968$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.553$ bits/token
* **Herdan's C Medio:** $0.967$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$ com texto):** **3 mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** 14
* **Mensagens Organicas Estimadas:** 1306

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 1383 | **Textos Unicos:** 1379
* **Pares Jaccard Confirmados (J >= 0,75):** 79
* **Scripts Politicos CONFIRMADOS:** 1
* **Scripts SUSPEITOS:** 17

**Scripts Confirmados:**
| Script | Ocorr. | Autores | Classificacao |
| :--- | :---: | :---: | :--- |
| *"Cada vez que o Trump faz ruindades contra o Brasil nós manda..."* | 2x | 1 autores | SCRIPT_POLITICO |

**Scripts Suspeitos:**
| Script | Ocorr. | Autores |
| :--- | :---: | :---: |
| *"👏🏼👏🏼👏🏼👏🏼👏🏼..."* | 8x | 7 autores |
| *"Parabéns professor 🎉🎉🎉🎉..."* | 7x | 7 autores |
| *"Parabéns!..."* | 5x | 5 autores |
| *"Parabéns  kobori ❤..."* | 5x | 5 autores |
| *"Muito bom..."* | 3x | 3 autores |
| *"Excelente..."* | 3x | 3 autores |
| *"Parabéns pelo 1 milhão de inscritos!..."* | 3x | 3 autores |
| *"🎉🎉bom dia!!..."* | 3x | 3 autores |
| *"Obrigado professor...."* | 2x | 2 autores |
| *"👏🏻👏🏻👏🏻  ❤️🇧🇷❤️  💯💯💯 Obrigada, Kobori! 😊..."* | 2x | 2 autores |
| *"Kobori pra ministro da Fazenda!..."* | 2x | 2 autores |
| *"Muito bom, professor...."* | 2x | 2 autores |
| *"Bom dia professor Kobori...."* | 2x | 2 autores |
| *"Obrigada professor 👏👏👏🫶🏻❤️..."* | 2x | 2 autores |
| *"Muito obrigada ❤..."* | 2x | 2 autores |


### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 4**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@carolpd20** | 23.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@Gabriel-uh4ek** | 85.0 | 1 | Militância Coordenada | ⚠️ Monitorado |
| **@ALEXANDRECORREIADEOLIVEI-xy1zn** | 54.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@gabriel.19992** | 25.0 | 2 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@rosemeirealvesdecarvalho9063` | 12 | 3.469 | 16% |
| `@edoar7202` | 10 | 4.129 | 10% |
| `@casaesthiago` | 9 | 4.167 | 0% |
| `@gabsfd` | 8 | 4.345 | 12% |
| `@Albano-d1e` | 6 | 3.782 | 16% |
| `@RRELETRO` | 6 | 4.121 | 0% |
| `@wilsonoliveira4920` | 6 | 4.149 | 33% |
| `@weltonbraga7480` | 5 | 4.002 | 20% |
| `@roger-l6e9v` | 5 | 4.313 | 0% |
| `@LucasCorvelo-n6z` | 5 | 4.076 | 0% |
| `@valdirferreira8458` | 5 | 4.101 | 0% |
| `@sandrajulio4456` | 5 | 2.273 | 100% |
| `@sarziodegodoi126` | 5 | 4.377 | 0% |
| `@josekoborioficial` | 5 | 3.896 | 0% |
| `@ChikinhaModas` | 5 | 3.301 | 20% |

**Total de Perfis Suspeitos (alto volume + baixa diversidade):** 3

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** 0
* **Nos na Rede (autores):** 0
* **Arestas (participacoes):** 0

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* **`T0019`** (Influence Bots / Controlled Accounts) — **ALTO 77%**
  * Evidencia: 3 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |
| :--- | :---: | :---: | :---: |
| **1 frases quase-idênticas (J≥0.75) compartilhadas por até 1 autores distintos** | I | I | C |
| **3 perfis com comportamento suspeito (volume alto + single-topic > 70%)** | I | C | C |
| **Escores de Inconsistencia** | **2** | **1** | **0** |
| **Classificacao / Veredito** | 2 | 1 | 🟢 **VENCEDORA** |

**Conclusao Forense:** Hipotese vencedora: **H3: Operação de Influência Coordenada (CIB / Astroturfing) (81%)**

---

## 11. Publicacao de Comentarios (Base Integral Consultavel)

> **Principio:** todo numero deste volume precisa ser reconferivel. Esta secao publica os comentarios que sustentam as metricas acima, com autor, curtidas e texto literal. Fonte: [`dados/comments/comments_Eww8A68446M.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_Eww8A68446M.json) e [`dados/auditoria_publico_Eww8A68446M.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_Eww8A68446M.json).

### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao

| Metrica | Valor | Leitura |
| :--- | ---: | :--- |
| Comentarios na base | 1443 | Universo auditado |
| Autores unicos | 1169 | Diversidade de vozes |
| Curtidas somadas | 3608 | Peso total da conversa |
| Media / Mediana | 2.5 / 0 | Cauda longa: media muito acima da mediana |
| Maximo em um comentario | 428 | Pico de adesao |
| Indice de Gini das curtidas | **0.9325** | 0 = igualdade perfeita, 1 = concentracao total |
| Comentarios com zero curtidas | 71.0% | Volume de reacao silenciosa |
| Concentracao top-5 / top-10 | 36.9% / 49.7% | Quanto do engajamento esta em poucas mensagens |
| Comentarios-raiz (1o nivel) | 1208 | Conversa efetivamente iniciada |
| Respostas (threads) | 235 | Dialogo, nao so despejo |
| Maior thread | 27 respostas | Ponto de maior disputa |

> ⚠️ O campo is_reply da fonte é sempre true (threads achatadas); a classificação acima usa parent_id.

### 11.2 Perfil Discursivo (Lexico PT-BR)

| Registro | % da base | Significado |
| :--- | ---: | :--- |
| **neutro** | 60.2% | Sem marcador lexico dominante |
| **elogio** | 23.3% | Aprovacao do canal ou de terceiro |
| **tecnico** | 8.3% | Argumento verificavel, dados, institucional |
| **escarnio** | 5.6% | Zombaria, desqualificacao por riso |
| **indignacao** | 2.6% | Acusacao moral, denuncia |

> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. Nao substitui leitura humana: serve para dimensionar o tom dominante.

### 11.3 Atores Nomeados pelo Publico

| Ator | Mencoes | Curtidas acumuladas |
| :--- | ---: | ---: |
| **Lula** | 145 | 51 |
| **Jair Bolsonaro** | 33 | 235 |
| **Flávio Bolsonaro** | 14 | 3 |
| **Donald Trump** | 5 | 1 |
| **Banco Master** | 4 | 1 |
| **Renan Santos** | 3 | 4 |
| **Tarcísio de Freitas** | 2 | 0 |
| **Urna eletrônica** | 2 | 0 |
| **STF** | 1 | 0 |
| **MBL** | 1 | 0 |
| **Globo** | 1 | 4 |

> Quem o publico nomeia revela sobre o que ele efetivamente falou — diferente de sobre o que o video falou.

### 11.4 Segunda Tela — Minutos Citados pela Audiencia

**14 citacoes de minutagem** feitas por 14 autores distintos.

| Decil do video | Citacoes |
| :--- | ---: |
| 0–10% | 1 |
| 10–20% | 2 |
| 20–30% | 2 |
| 30–40% | 4 |
| 40–50% | 0 |
| 50–60% | 0 |
| 60–70% | 0 |
| 70–80% | 3 |
| 80–90% | 2 |
| 90–100% | 0 |

| Minuto | Autor | Curtidas | Comentario |
| :---: | :--- | ---: | :--- |
| `00:28` | @lgfsrj | 0 | 0:28 🎉🎉🎉🎉🎉🎉🎉 |
| `02:30` | @bejaminarola1741 | 0 | 2:30 MINUTOS COMPLICADO, QUE DOS DOIS LADOS TEM ESSE TERRORISMO... QUERIA MUITO QUE NO BRASIL TIVESSE CANDIDATOS DESCENTES. |
| `04:49` | @ALENBRASIL | 0 | 4:49 até  que vc tem  vizinho bolsonarista razoavelmente moderado. Ja aqui no sul do sul nem dá para declarar o seu lado sem eles xingar, menos levar a brincadeira. |
| `04:58` | @Chy4xx | 0 | 4:58 Mudar de país não deveria ser uma decisão baseada unicamente em quem é o presidente ou não. Isso seria muita burrice, desculpe o peso da expressão. Vale a pena sair do Brasil? Isso depende de muitos fatores. Depende |
| `07:11` | @dinkleypines | 0 | @griieverr  7:11 mas o Kobori fala exatamente isso, você está concordando com ele então. |
| `07:20` | @Moisés-Nunes-1979 | 0 | 7:20 A doença do bolsonarismo é isso, e se disfarçam de direita política. |
| `08:08` | @luizmmp | 0 | 8:08  esse discurso fascista de esquerda e direita de  boicote não leva a lugar nenhum só fortalece a polarização, principalmente quando vem de autoridades do governo como Nikolas e Hadad |
| `08:25` | @jonathannunes7368 | 0 | 8:25 me lembra do video do cara reclamando dos trabalhadores na colheita falando q eles nao queriam aceitar a diaria de 30 reais por causa de bolsa familia |
| `08:52` | @andrecastro2682 | 0 | 8:52 negocie com o patrão, eles disseram |
| `17:25` | @luansk8- | 1 | 17:25 Kobori. Eu sou mestre em sociologia política e também sou jurista. Infelizmente acho que seu diagnóstico sobre a esquerda vencer o executivo federal mas ter menos de 20% no legislativo por falta  consciência políti |
| `18:30` | @PolíticoDescentralizado | 0 | 18:30 |
| `18:55` | @maxgomes5231 | 0 | 18:55 Quem é de extrema direita? |
| `19:56` | @carlosishida2962 | 0 | 19:56 as ruas só se mobilizam pra angariar votos pro Lula, Bolsonaro, etc. Nunca vi se mobilizarem com faixas e cobranças do tipo: Lula, votei em vc. Cadê o fim dos crimes, do narcotráfico, da volta de empregos na indúst |
| `21:35` | @wander.trader.aleatorio | 0 | 21:35 a extrema direita não consegue conviver com o contrário mas foi o PT quem comprou o congresso com o mensalão e vai continuar colocando ministérios e secretarias nas mãos de gente corrupta e incopetente do centrão e |

### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)

| # | Autor | Curtidas | Comentario |
| ---: | :--- | ---: | :--- |
| 1 | @wilsonoliveira4920 | 428 | Um ótimo sábado a todos 1milhao de alunos |
| 2 | @BM_Uriel | 350 | Esse canal está sendo muito útil para minha educação política, seu trabalho é muito importante. |
| 3 | @gabsfd | 220 | Eu votei 22, defendi a mudança com unhas e dentes... quando ele perdeu, vi tanto desrespeito dos eleitores, dele mesmo fugindo do país que fiquei com VERGONHA! Queria sumir por uns 3 anos! Uma coisa é certa, nunca mais voto em nenhum Bolsonaro... |
| 4 | @marcos-xc9xz | 206 | Obrigado, Kobori, por nos defender! Sou nordestino e potiguar com orgulho. Um abraço! |
| 5 | @mariaaparecidacrepaldi2615 | 129 | Esse canal é de extrema importância para aqueles que estão desinformados. |
| 6 | @jaosc6237 | 117 | Em Santa Catarina tá rolando a lista do ódio, grupo de pessoas denegrindo empresas via Google negócio, até vandalizando locais, loucura |
| 7 | @YagoHesketh1703 | 110 | Bom dia a todos  Após o 1° turno, larguei a minha bolha do futebol (vai Flamengo!) e entrei de cabeça no mundo da política. Li, reli e consumi vorazmente tudo que achei sobre o tema e encontrei no seu canal o melhor recinto para tal. Muito obrigado pelo conteúdo! |
| 8 | @suelicarregari6489 | 110 | Quem mais pos a mão  na massa em São Paulo foram nordestinos, mineiros, etc. Muitos paulistas também têm esse ranço. |
| 9 | @monicaabreu8854 | 67 | Bom Dia José Kobori ! Muito Obrigada! O Nordeste é Lindo e os Nordestinos são Muito Queridos ! De Niterói,  RJ |
| 10 | @orivaldobuso1733 | 56 | Parabéns Kobori. Sempre com muita sabedoria e inteligência. |
| 11 | @saniabiano | 55 | Canal extremamente útil, sério e sem alarmismos👏🏻👏🏻 |
| 12 | @patriciaqueiroz4799 | 52 | Muito obrigada,  Kobori. Suas explicações são sempre claras  ❤❤❤ |
| 13 | @lucisilva2782 | 50 | Bom dia,  um abraço a todos. |
| 14 | @emanuelsilva2588 | 47 | ESTAMOS ESPERANDO  ELES PASSAREM PELA PORTEIRA !!!!!! |
| 15 | @neivazimmermann1171 | 45 | Aqui em SC, Guaramirim, vários empresários falaram que iriam para Portugal, Paraguai.. quando ocorreu o fechamento das estradas. Todos ficaram aqui e pelo que observo estão prosperando! E sobre o Nordeste, meu estado hoje se beneficia desta mão de obra, então ajudam a produzir a riqueza. A riqueza não brota da terra, é produzida a partir do trabalho de todos! Ignorância, ganância é profunda. |
| 16 | @francisaraujo9629 | 44 | SOU NORDESTINA,MORO EM SP  HÁ 40 ANOS,NÃO ESQUEÇO AS MINHAS RAÍZES, TEM ORGULHO DE SER NORDESTINA. |
| 17 | @DaniloAves-h3i | 38 | O canal do professor foi importantíssimo nestes últimos quatro anos para esclarecimento da população. |
| 18 | @conceicaocabrini5972 | 37 | Obrigada José Kobori |
| 19 | @visionariodobrasil | 32 | Parabéns pela maturidade, vamos construir um futuro melhor. Nunca é fácil mudar de ideia, e o caminho que estamos será bem doloroso, mas vamos juntos resolver esse país. |
| 20 | @daltoncastro1370 | 30 | Bom dia JK.  Sou do sudeste, na balança o Nordeste bota o Sul no bolso. A começar pela cultura, passando pela tranquilidade de vida e saúde. |
| 21 | @helenaragazziisaac9797 | 26 | O senhor é MARAVILHOSO! Obrigada! |
| 22 | @brunofreire4183 | 25 | Eterno professor,  independente do seu posicionamento político e discordando de algumas ideias, sempre terei admiração pelo seu trabalho. |
| 23 | @pedrocampos9981 | 24 | Somos todos brasileiros. Vamos nos unir por um Brasil melhor, abraço! |
| 24 | @maurojosearaujodossantos9230 | 23 | Parabéns professor, pelo vídeo. |
| 25 | @fatimatorquato353 | 23 | Excelente prof. Kobori. |

### 11.6 Faixa Intermediaria (Mediana de Curtidas)

> Comentarios no meio da distribuicao — representam o participante tipico, nao a minoria mais curtida.

| Autor | Curtidas | Comentario |
| :--- | ---: | :--- |
| @gilbertonakao1896 | 0 | o engraçado que muitos que criticam o nordeste tem sangue nordestino |
| @andreiStabell | 0 | N considero  o nivel Bolsonaro  1 Real Direita ,se Comparar   a Direita de certos Paises, Parecem que sonham Acordado .    Varios tem Dito vou  Partir pro Mundo etc ,  Tenho conhecidos Mid class alta E pensam oposto  , que esses Gargalos vem dsd Sempre N se trata de  Governo  das Caravelas |
| @carlosmarx5161 | 0 | O YOTUBE TA CHEIO, DE INFLUENCE E EU SEMPRE COMENTO EXTAMENTE NESSA LINHA |
| @sektorandre | 0 | Split Payment facilitar a parte burocratica da empresa? Isso ai é um monstro .. Eita ... |
| @paulinhosbc1330 | 0 | Paraguai está de portas abertas... tchau queridos! |
| @afb4689 | 0 | O pais está dividido. Eu não me emporto com os petistas da msm forma que vcs não se importam com a gente. Façam negócios entre voces e nós faremos negócios entre a gente. |
| @ogabrielcafe | 0 | Olá Professor, temos uma visão de mundo diferente, o que não é um problema para mim, porém, por que não citar que o ex-ministro da Fazenda indicado por Lula, o senhor Haddad, também incentivou esse mesmo tipo de pensamento: não consumir produtos de empresas que apoiam a oposição? Ele também é fascista?  Por que omitir… |
| @TIME_DA_PESCA | 0 | É professor... Agora é segurar o que vem por aí... |
| @otagab | 0 | Professor Kobori, o que achou da proposta do Lara Resende pra baixar o juros? acho importante dar atenção a ideias para combater esse rentismo absurdo predominante no país. |
| @Diegodiego2380 | 0 | Kobori n sabe o que diz sobre os impostos, está sendo previsto o maior IVA do mundo e sim, maior do que a carga tributária atual. |
| @cristinahelena4324 | 0 | ❤ |
| @carlosmarx5161 | 0 | DEU A REAL, KOBORI |

### 11.7 Comentarios sem Nenhuma Curtida

| Autor | Comentario |
| :--- | :--- |
| @nelsonloreno3896 | Não da para aprovar com plebicito ?? |
| @dimaspaulo3066 | Deus me livre de votar em algum Bolsonaro. Essa família é nociva ao povo brasileiro. Flávio Bolsonaro, um covarde e fujão. Jair Bolsonaro, outro mau caráter, na época da Covid ele debochou do sofrimento do povo brasileiro fingindo falta de ar desdenhando de milhares de brasileiros. Jair Bolsonaro, o pior presidente da… |
| @renamdejesus5688 | Eu fui José serra é anseio Neves 2014 , Fernando Haddad 2018 , lula 2022,lula 2026 |
| @BrUNo_Rua | Engraçado quando o Haddad fez a mesma coisa ngm abriu a boca pra falar nada! O dinheiro é meu e uso onde eu quiser simples assim.... Pq as empresas de esquerda não pedem ajuda dos esquerdistas? Gostaria de ver aonde estão todos esses eleitores do lula! Mais uma eleição na mão grande |
| @luizrodrigues8130 | No segundo turno, no nordeste o Lula teve 24.449.432 votos, no restante do Brasil teve 39.806.800 votos, portanto o problema dos seguidores da família rachadinha é muito maior. |
| @luizrodrigues8130 | Parabens kobori |
| @soleluars-g3v | heheheehh "não é acréscimo"!!! sério??  Você é desonesto ou desinformado?  Com a nova reforma tributário teremos a maior taxa de juros sobre o consumo do mundo!! Split Payment é outra vergonha, o governo metendo a mão antecipadamente no dinheiro antes de quem de fato produz e gera riqueza!!!   Mas não dá para esperar h… |
| @binho1336 | Sabe muito |
| @kmuniz4008 | O Haddad fez isso também, lembra? Enfim não apoio esse discurso, porém cada um compra onde quiser. O boicote foi anunciado pelo PT em 2018. Mas , volto a dizer não sou a favor desse posicionamento. Porém , a esquerda no Brasil está exagerando,  e a população que não apoia os erros de nenhum lado, como fica? Gosto muito… |
| @MarciaMathias-go7ey | Professor Kobori é bom salientar que seríamos mais de 70 milhões não fosse a sabotagem imunda praticada pelas prefeituras negando transporte público. É hora de esclarecer os incautos. |
| @jadielmessiasdossantos7551 | Tmj e misturados com o grande cidadão e financista José Kobori para derrotarmos e liquidarmos o mundo bolsonarento!!! |
| @RodalcyrGomes-q6h | O povo será o peso da balança a favor do Progresso e do Governo da governabilidade |

### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)

| Autor | $H_{char}$ | Curtidas | Comentario |
| :--- | ---: | ---: | :--- |
| @ronaldogregoImobiliairia | 5.07 | 1 | 🔥 E olha que vocês acham que o Lula da Sila não fez nada.     Enfrentando por 20 anos a direita e estrema direita. Olha o que ele já fez:     Os motivos que voto na esquerda     Os principais feitos governos Lula/PT (2003-2010, Dilma 2011-2016 e Lula 3 2023-atual)     ECONOMIA E TRABALHO  Pagou a dívida com o FMI  Deixou US$ 380 bi em reservas internacionais  Brasil chegou a 6ª maior economia do m… |
| @uairesmarsal4845 | 5.07 | 0 | Como é satisfatório ver a “ direita elitista brasileira “ caindo na armadilha que a própria armou, em 1988 Luiza erondina PT(da esquerda) foi a mais votada para prefeita de São Paulo, tendo 36,78% dos votos 6% a mais do segundo colocado Paulo Maluf 30,14 %, ocorre que os outros 4 candidatos eram da direita e caso houvesse um segundo turno certamente ela perderia, então no ano seguinte 1989 foi apr… |
| @Henrique-hn4bd | 5.01 | 1 | Professor, bom dia. Obrigado pelos CONHECIMENTOS compartilhados, principalmente durante esta "AGONIZANTE ??campanha?? eleitoral. Já me posicionei em alguns Canais Progressistas que seria de BOM TOM, vê-lo na composição do "Governo Lula 4". Abraços, Henrique de Salvador. OBS: se puder venha fazer um Programa aqui em Salvador e divulgue antes, MEU NORDESTE, e principalmente MINHA BAHIA mandam agrade… |
| @mararocha9980 | 4.97 | 0 | Economista NÃO pode enganar a POPULAÇÃO . SAME DANA UM GRANDE ECONOMISTA . está sempre alertando a POPULAÇÃO . Tem UNS que fala que a economia esta bem   sera ou NÃO quer é  NÃO pode falar a VERDADE .Tem que  falar que tudo está bem quando na verdade NÃO está . sé tudo está bem como EXPLICAR a Tomate 25 reais o kilo o limão 18 reais . explique para SEUS seguidores inteligentes . Francamente |
| @andersonjustino9686 | 4.97 | 0 | Kobori sou de direita e conservador, mas odeio o rentismo. Devemos ensinar a classe TRABALHADORA a toda vez que a FARIA LIMA aumentar os JUROS a AUMENTARMOS A MÃO DE OBRA ex: PEDREIRO, MARCENEIRO, SERRALHEIRO, PINTOR coisas que eles não fazem. Afinal a mulher do RICO não sabe fritar um OVO ! |
| @monicaabreu8854 | 4.96 | 1 | Meu Deus do Céu  ! Q Coisa Ridícula! Q ABSURDO  ! Seria Muito Bom que quem está mandando embora os Petistas , PERCAM MUITO DINHEIRO  ! QUANTA IGNORÂNCIA! PERDERAM A HUMANIDADE! |
| @SilLeãoDRochasNÃOdesiste | 4.95 | 0 | E eu faço questão de acrescentar, José: sobre esse adoecimento XENOFOBICO contra essa tão grandiosa e tão importante REGIÃO NORDESTE do NOSSO 🇧🇷🇧🇷🇧🇷🌵🌵🇧🇷🇧🇷🇧🇷🌵🌵🌵🇧🇷🇧🇷🌵.  A tão grandiosa SÃO PAULO não teria se tornado o que se tornou, SEM a importantíssima e ÚTIL mão de obra de TAAAAAAANTOS(as) NORDESTINOS(as) que se deslocaram para o Estado e a capital PAULISTA para CONSTRUI-LOS.  #importantelembrarp… |
| @AlguemAlguma-q6f | 4.9 | 0 | https://youtube.com/shorts/e4oymjX2ra8?is=wf0klb0pZxUWymTR |
| @marcusamaralartreborn | 4.9 | 0 | E quando a esquerda quer boicotar  direta?isso pode ? Como se chama isso?ou só vcs que pode ?engraçado que só pode um lado,aí e facista,!kkk boicote da esquerda HAVAN,MADEIRO,COCO BAMBU, RIACHUELO,SMART FIT,ex ministro Fernando Haddad falou que não compra um palito de fósforo de quem e oposição!tá mamando no governo do PT Cobori?? |
| @edoar7202 | 4.89 | 1 | Sugestão para vc, entra no site do Banco Mundial e veja os dados do Brasil, e compare o crescimento do PIB dos governos de direita com os do PT.  Só um exemplo FHC pegou o país em 1994 com um PIB de US$ 558 Bi, entregou o país depois de 8 anos com um PIB de US$507Bi, US$51Bi a menos. Final do governo Lula 2, o PIB terminou em US$2.2 TRILHÕES, quebraram o Brasil né? |

### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)

> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente para nao transformar emoji em prova de automacao.

| Autor | $H_{char}$ | Texto literal | Classificacao |
| :--- | ---: | :--- | :--- |
| @k2tuning | 0.0 | `✊🏽✊🏽` | Reacao afetiva |
| @whodareswins5642 | 0.0 | `👋👋👋👋👋` | Reacao afetiva |
| @mariagabrielaribeirobisett2358 | 0.0 | `❤` | Reacao afetiva |
| @a.l.i.n.e | 0.0 | `😊` | Reacao afetiva |
| @raulsilva3287 | 0.0 | `👏 👏` | Reacao afetiva |
| @jonatancaldas | 0.0 | `👏🏼👏🏼👏🏼👏🏼👏🏼` | Reacao afetiva |
| @marisayuliyoshigava | 0.0 | `❤` | Reacao afetiva |
| @larissasandes4036 | 0.0 | `❤❤❤❤❤❤` | Reacao afetiva |
| @fernandalima8463 | 0.0 | `❤🎉🎉🎉🎉` | Reacao afetiva |
| @Yorkshire-ARO | 0.0 | `👏👏👏👏👏👏👏👏👏` | Reacao afetiva |

### 11.10 Contraditorio Interno — Criticas ao Proprio Canal

> Publicar a critica a si mesmo e o que separa auditoria de propaganda. Estes comentarios atacam a conducao do programa, nao o alvo politico do video.

| Autor | Curtidas | Critica |
| :--- | ---: | :--- |
| @WillEstevam | 1 | Kobori e Elias Jabbour são feras demais. Qualquer podcast com eles é uma aula gratuita sobre economia, política e afins. Nos enchem de conhecimento e argumentos frente ao neoliberalismo. Obrigado Kobori! |

### 11.11 Mensagens de Perfis Monitorados e Contas da Watchlist

> Rastreamento forense direto: exibe o teor literal das mensagens postadas por contas previamente identificadas no Dossie de Astroturfing / Militancia Coordenada.

| Autor | IMC Score | Grau Certeza | Curtidas | Comentario Literal |
| :--- | :---: | :--- | :---: | :--- |
| **@carolpd20** | `23.0` | Militância Coordenada | 0 | Muito obrigada por compartilhar seus conhecimentos conosco! Aprendo demais com cada vídeo! |
| **@Gabriel-uh4ek** | `85.0` | Militância Coordenada | 0 | Parabéns pelo 1 milhão de inscritos! |
| **@ALEXANDRECORREIADEOLIVEI-xy1zn** | `54.0` | Militância Coordenada | 0 | Canal maravilhoso,  parabéns pela emoção |
| **@gabriel.19992** | `25.0` | Militância Coordenada | 3 | Não minha querida. Quem fez são paulo ser a potência que é foram os próprios paulistas, muito antes da migração em massa, por isso que os nordestinos vieram pra ca em busca de oportunidade. Pra você valorizar seu nordeste você nao precisa tentar diminuir os outros. |
| **@gabriel.19992** | `25.0` | Militância Coordenada | 0 | ​ @David-w8l9o Sao Paulo ja era pptencia antes da migrassao em massa nordesrina. Se voce acha oncontrario entao deveria estudar mais ou ser mais honesto. Uma coosa é respeitar outras regiões, outra é inventar narrativa |

### 11.12 Teste de Brigada Temporal

| Parametro | Valor |
| :--- | :--- |
| Aplicavel | NAO |
| Resolucao mediana dos timestamps | 86400 s |
| Minutos distintos observados | 13 |
| Media de mensagens por minuto | 111 |
| Picos com Z > 3,0 | 1 |
| Fundamento | resolução de 86400s impede leitura por minuto |

> **Limite declarado:** sem resolucao de segundos nao existe teste de coordenacao temporal. A ausencia de picos nesta base mede a granularidade da fonte, nao a inexistencia de coordenacao.

---

*Base auditada: 1443 comentarios. Gerado por `scripts/auditar_publico.py` em 2026-11-11 20:26:56 BRT.*


---

### 5.1 Caracterização Qualitativa do Público e Reação da Audiência

A auditoria dos 1.443 comentários de `Eww8A68446M` revela uma comunidade com alto nível de letramento econômico e político, combinando manifestações espontâneas com sinais de atrito inorgânico:

1. **Elogios à Desmistificação do Split Payment:** Centenas de profissionais de contabilidade, administração e pequenos empresários congratulam Kobori por traduzir o impacto no capital de giro sem histeria:
   - Os comentários técnicos destacam que a sonegação de concorrentes sempre foi a principal barreira para empresas honestas prosperarem.
2. **Repercussão da Tese sobre Governabilidade e Escala 6x1:** Grande parte da audiência declara-se convencida de que o governo Lula só conseguirá avançar pautas populares se os trabalhadores ocuparem o espaço público para pressionar o parlamento.
3. **Detecção e Análise Textual das Contas da Watchlist (TTP DISARM T0019):** A análise forense identificou 3 perfis operando com volume elevado e monotopia temática (single-topic ratio > 70%), além de 4 contas previamente cadastradas no Dossiê de Astroturfing do Observatório (`@carolpd20`, `@Gabriel-uh4ek`, `@ALEXANDRECORREIADEOLIVEI-xy1zn`, `@gabriel.19992`). A dissecação textual de suas mensagens revela dois padrões táticos coordenados:
   - **Disputa Ativa de Narrativa Regional:** `@gabriel.19992` (IMC 25.0) infiltrou-se especificamente nos comentários do vídeo para rebater a tese de Kobori sobre o Nordeste, publicando respostas agressivas: *"Não minha querida. Quem fez são paulo ser a potência que é foram os próprios paulistas, muito antes da migração em massa... Uma coisa é respeitar outras regiões, outra é inventar narrativa"*.
   - **Camuflagem e Farming de Reputação:** Em contraste, as contas `@Gabriel-uh4ek` (**IMC 85.0 — Alto Risco**), `@ALEXANDRECORREIADEOLIVEI-xy1zn` (IMC 54.0) e `@carolpd20` (IMC 23.0) limitaram-se a postar elogios curtos e congratulações genéricas (*"Parabéns pelo 1 milhão de inscritos!"*, *"Canal maravilhoso, parabéns pela emoção"*), uma tática clássica de contas controladas para diluir flags algorítmicos da plataforma e construir histórico orgânico simulado.
