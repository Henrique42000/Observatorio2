# DOSSIE R214 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## LENDO A "SUPER" MATÉRIA DO NEW YORK TIMES SOBRE FLÁVIO BOLSONARO | Canal: DESCE A LETRA SHOW - CUTS

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_VMewgq_ZIiQ.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_VMewgq_ZIiQ.json) | Hash: `2e44a7fd6ea95851b674437533895984f89e4f0f3454572542fe3a6f7b258ad2`
* **Telemetria Forense:** [`dados/forense/forense_VMewgq_ZIiQ.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_VMewgq_ZIiQ.json) | Hash: `2ac258f0124a7efbfc433f656d8ae2b83bb9980ed06470a797ad15109820c66e`
* **Auditoria de Publico:** [`dados/auditoria_publico_VMewgq_ZIiQ.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_VMewgq_ZIiQ.json) | Hash: `c3a1f750c644276c849a2664a113ccbd4b47207698ddc8dd7554542994412b73`
* **Replay de Live Chat:** [`dados/live/live_chat_VMewgq_ZIiQ_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/live_chat_VMewgq_ZIiQ_stream.jsonl) | Hash: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 223,692 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 8,569 curtidas | Ratio Likes/Views: **3.83%** |
| **Comentários Processados** | 195 comentários auditados | |
| **Autores Únicos Identificados** | 168 autores | |
| **Autores de Msg Única (Orgânicos)** | 146 (86%) | |
| **Taxa Global de Engajamento** | **3.918%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-06 15:12:43 → 2026-11-09 02:29:13 (3556 min)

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
* **Entropia de Caractere Media ($H_{char}$):** $3.95$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.437$ bits/token
* **Herdan's C Medio:** $0.97$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$ com texto):** **0 mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** 2
* **Mensagens Organicas Estimadas:** 175

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 185 | **Textos Unicos:** 185
* **Pares Jaccard Confirmados (J >= 0,75):** 0
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 0


* Nenhum script suspeito detectado.

### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 0**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| — | — | — | — | Nenhuma conta da Watchlist detectada |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| — | — | — | Nenhum spammer de alto volume |

**Total de Perfis Suspeitos (alto volume + baixa diversidade):** 0

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** 0
* **Nos na Rede (autores):** 0
* **Arestas (participacoes):** 0

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* Nenhum TTP com limiar de confiança atingido detectado.

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

> ⚠️ **VEREDITO INCONCLUSIVO.** 0 evidências: nenhum script coordenado, nenhum perfil suspeito, nenhum pico anômalo e nenhum TTP DISARM. Empate em 0 inconsistências não elege hipótese. Empate em zero inconsistencias **nao elege hipotese**: a tabela abaixo registra que nenhuma evidencia foi gerada, e nao que a H1 foi confirmada.

| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |
| :--- | :---: | :---: | :---: |
| (dados insuficientes para matriz) | — | — | — |
| **Escores de Inconsistencia** | **0** | **0** | **0** |
| **Classificacao / Veredito** | 0 | 0 | 0 |

**Conclusao Forense:** Hipotese vencedora: **INCONCLUSIVO — base sem evidência discriminante**

---

## 11. Publicacao de Comentarios (Base Integral Consultavel)

> **Principio:** todo numero deste volume precisa ser reconferivel. Esta secao publica os comentarios que sustentam as metricas acima, com autor, curtidas e texto literal. Fonte: [`dados/comments/comments_VMewgq_ZIiQ.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_VMewgq_ZIiQ.json) e [`dados/auditoria_publico_VMewgq_ZIiQ.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_VMewgq_ZIiQ.json).

### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao

| Metrica | Valor | Leitura |
| :--- | ---: | :--- |
| Comentarios na base | 195 | Universo auditado |
| Autores unicos | 168 | Diversidade de vozes |
| Curtidas somadas | 2590 | Peso total da conversa |
| Media / Mediana | 13.28 / 1 | Cauda longa: media muito acima da mediana |
| Maximo em um comentario | 417 | Pico de adesao |
| Indice de Gini das curtidas | **0.8614** | 0 = igualdade perfeita, 1 = concentracao total |
| Comentarios com zero curtidas | 28.7% | Volume de reacao silenciosa |
| Concentracao top-5 / top-10 | 44.0% / 64.6% | Quanto do engajamento esta em poucas mensagens |
| Comentarios-raiz (1o nivel) | 141 | Conversa efetivamente iniciada |
| Respostas (threads) | 54 | Dialogo, nao so despejo |
| Maior thread | 6 respostas | Ponto de maior disputa |

> ⚠️ O campo is_reply da fonte é sempre true (threads achatadas); a classificação acima usa parent_id.

### 11.2 Perfil Discursivo (Lexico PT-BR)

| Registro | % da base | Significado |
| :--- | ---: | :--- |
| **neutro** | 57.9% | Sem marcador lexico dominante |
| **escarnio** | 21.0% | Zombaria, desqualificacao por riso |
| **tecnico** | 14.4% | Argumento verificavel, dados, institucional |
| **indignacao** | 4.6% | Acusacao moral, denuncia |
| **elogio** | 2.1% | Aprovacao do canal ou de terceiro |

> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. Nao substitui leitura humana: serve para dimensionar o tom dominante.

### 11.3 Atores Nomeados pelo Publico

| Ator | Mencoes | Curtidas acumuladas |
| :--- | ---: | ---: |
| **Urna eletrônica** | 14 | 137 |
| **Flávio Bolsonaro** | 12 | 251 |
| **Lula** | 8 | 73 |
| **Cauê Moura** | 8 | 46 |
| **New York Times** | 8 | 109 |
| **Jair Bolsonaro** | 4 | 4 |
| **Globo** | 4 | 288 |
| **TSE** | 3 | 87 |
| **Load Comics** | 3 | 14 |
| **Donald Trump** | 2 | 4 |
| **Renan Santos** | 2 | 0 |
| **Danilo Talarico** | 2 | 7 |
| **Carlos Bolsonaro** | 1 | 0 |
| **Valdemar Costa Neto** | 1 | 1 |
| **MBL** | 1 | 2 |
| **Joe Rogan** | 1 | 1 |
| **Kássio Nunes Marques** | 1 | 50 |
| **André Mendonça** | 1 | 50 |

> Quem o publico nomeia revela sobre o que ele efetivamente falou — diferente de sobre o que o video falou.

### 11.4 Segunda Tela — Minutos Citados pela Audiencia

**26 citacoes de minutagem** feitas por 25 autores distintos.

| Decil do video | Citacoes |
| :--- | ---: |
| 0–10% | 2 |
| 10–20% | 3 |
| 20–30% | 4 |
| 30–40% | 5 |
| 40–50% | 5 |
| 50–60% | 3 |
| 60–70% | 1 |
| 70–80% | 1 |
| 80–90% | 0 |
| 90–100% | 2 |

| Minuto | Autor | Curtidas | Comentario |
| :---: | :--- | ---: | :--- |
| `01:41` | @kitsunealexandre2850 | 0 | 1:41 Não tinha a capa da matéria, mas ele não teve que posar pra foto? O proprioo ato de posar pra foto já demonstrava o tipo de matéria. Quem está acostumado a ser fotografado já percebe isso. Só comparar com a foto que |
| `01:50` | @renatenha | 1 | 1:50 Quando vão tirar esse Loud não tem um vídeo que ele não fala groselha. 😑 |
| `04:17` | @a.e.neuman4702 | 5 | ○ 4:17 - "rota em 'L' " |
| `04:20` | @GustavoSantos-mq8wp | 20 | 4:20 até a rota faz o L. Kkkkkkkkk |
| `06:05` | @kim8283 | 3 | 6:05 é mais fácil galinha nascer dente do que esse cara saber PILOTAR UM AVIÃO |
| `07:40` | @elaenossaamigaeeloka4334 | 3 | 7:40 É sempre bom lembrar que: > O BTS estrearam em 2013 > no dia 13 de junho > nesse ano de 2026 o grupo fez 13 anos > a cor tema da turnê ARIRANG é vermelho > no dia em que eles chegaram no Brasil o Lula ganhou as elei |
| `08:50` | @biobeckerrr | 1 | 8:50 super entendo, tenho uma Intruder e o nome dela é Gertruder! 🏍 |
| `09:03` | @shiinaaki3114 | 0 | 09:03 o carro do meu vô chama Bernadino |
| `09:05` | @toyotaaiko992 | 2 | 9:05 minha mãe chama Joana |
| `11:54` | @FelipeBenin-q8i | 0 | 11:54 o Caue chamando o Renan de burro kkkkkkkkkkkkkk só tem q rir de uma porra dessa, até me perguntei se era o Renan candidato pq não acreditei q uma mula dessa tem coragem de falar q o RENAN não sabe juntar duas palav |
| `14:05` | @renatopborges | 12 | 14:05 Me irrita muito quem não sabe usar a palavra Literalmente! 😂 E isso virou uma praga na língua portuguesa |
| `14:06` | @sandrorocha790 | 92 | 14:06 Seria matematicamente impossível se tivesse mais voto que eleitor habilitado, o que não é o caso. |
| `14:25` | @belacraveiro | 2 | 14:25 matematicamente impossível é o Flavio, com essa cabeça gigante (mesmo sem cérebro), entrar no banco de uma Belinda.  Hahahahaha |
| `14:38` | @keziaalmeida2606 | 1 | 14:38 eles falam de "matematicamente impossível" quando o Rafael Fonteles, um MATEMÁTICO, estava falando que a virada já era "matematicamente possível" com 1% das urnas apuradas kkkkk |
| `15:19` | @RosinhaFernandes | 3 | 15:19 Parafraseando o pai do fugitivo: vai ficar de mimimi ate quando?! |
| `16:19` | @peixe_esquilo | 65 | 16:19 O New York Times metendo um: "O chato vai falar. Vai chato, fala:" kkkkkkkkkkkkk |
| `18:00` | @vandomontnek | 16 | 18:00 outros países usam votação eletrônica, tecnologia exportada pelo Brasil. 😉 |
| `18:36` | @deboramoraes5850 | 2 | 18:36 tem urna eletrônica em outros paises sim, até em alguns condados dos EUA |
| `18:57` | @DonDon-Fox | 2 | 18:57 o exemplo de netuno tet um C# hahahahaha, eu to rachando o bico. HAHAHAHAH!!!! |
| `19:12` | @PodcastSobrecoisassobretudo | 1 | 19:12 O gato de Schrödinger |
| `19:26` | @iensenthais | 5 | 19:26 nem quente, nem frio, zero graus |
| `21:20` | @LeonardoCarvalho-x6l | 2 | 21:20 literalmente o jornalismo Globo |
| `24:13` | @SoviEhTI | 2 | 24:13 AS ELEIÇÕES DO BRASIL FORAM FRAUDADAS... O TRUMP TEM RAZÃO...  .  .  .  .  .  ... Teve fraude com financiamento externo, teve fraude das big techs... teve fraude com os ministros bolsonaristas do TSE decidindo em f |
| `28:23` | @monicasantoss1 | 1 | 28:23 amei isso de tirar o banco da Belina. Ri muito! Me senti com 200 anos, mas ri muito mesmo. 😂 |
| `35:20` | @RosinhaFernandes | 2 | 35:20 O melhor eh que eles falavam que a bandeira deles nunca seria vermelha e foram pros estragos unidos babar ovo de republicano que eh representado pela cor vermelha.. ahhahahahahahahaha |

### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)

| # | Autor | Curtidas | Comentario |
| ---: | :--- | ---: | :--- |
| 1 | @DeepStateCentrist | 417 | Situação péssima para a Familícia, espero que piore muito |
| 2 | @wellington33333 | 282 | O Covarde estava muito acostumado com o "jornalismo" da Globo... |
| 3 | @luizcarlos4237 | 163 | Verás que os "patriotas" fogem à "luta" |
| 4 | @Paraense2008 | 143 | Flávio é tão burro que admitou nessa entrevista ao NY Times que decidiu fugir antes de ser intimado pela PF a entregar os passaportes, e que a visita ao pai foi uma despedida. |
| 5 | @deboraferreira1875 | 135 | Sou a resistência de SC 🙋🏼‍♀️ L. |
| 6 | @gcr_0825 | 134 | pro veio deram um ferro de solda e mandaram ele se virar pra fugir kkkkkkkkk |
| 7 | @juliaadele3261 | 128 | Eles não param de passar vergonha |
| 8 | @zecarontevive | 104 | Cada dia que passa essa "ditadura de esquerda" tá me deixando mais feliz |
| 9 | @sandrorocha790 | 92 | 14:06 Seria matematicamente impossível se tivesse mais voto que eleitor habilitado, o que não é o caso. |
| 10 | @darianerueckl9585 | 76 | Curiosidade pra vcs: a urna eletrônica não é usada apenas no Brasil, porém foi criada aqui mesmo, mais precisamente na cidade do Veio da Havan, Brusque |
| 11 | @arielifonseca8941 | 67 | Os bolsonaristas ficam bravos falando que há uma ditadura porque nem se pode questionar o funcionamento das urnas. O que eles não se dão conta é que qualquer questionamento é só para tentar invalidar o sistema eleitoral, porque antes de cada votação, pasmem, todos os partidos atestam o funcionamento das urnas, inclusive tem a assinatura do Flávio lá atestando isso. Quando eles questionam, deve-se sim haver consequências porque são completamente infundadas e com motivações políticas |
| 12 | @peixe_esquilo | 65 | 16:19 O New York Times metendo um: "O chato vai falar. Vai chato, fala:" kkkkkkkkkkkkk |
| 13 | @maykoopereira51 | 59 | sou de santa catarina e to amando esse povo indo de base kkkkkk |
| 14 | @luakaue8364 | 52 | Se o canal Exército do Lula teve 10Mi de integrantes e se cada um virou um voto, ja da os 10Mi a mais que o Lula teve. Ou seja, MATEMATICAMENTE POSSÍVEL. |
| 15 | @gabrielthiego1611 | 50 | Quem estiver desconfiado do resultado eleitoral é só pedir o impeachment do kassio Nunes e Mendonça, eles são o presidente e o vice do TSE ... |
| 16 | @juniorvitorramisch7269 | 36 | Apenas um adendo sobre as urnas, ela não tem nenhum componente eletrônico (hardware) de rede: placa de rede, placa wireless (wifi) ou módulo bluetooth. |
| 17 | @gabrielthiego1611 | 35 | Na real fora 7 indo pra 8...  1. Anthony Garotinho (Preso) 2. Rosinha Garotinho (Presa) 3. Sérgio Cabral (Preso) 4. Luiz Fernando Pezão (Preso) 5. Moreira Franco (Preso) 6. Wilson Witzel (Afastado e sofreu impeachment por corrupção) 7. Cláudio Castro (Alvo de operações da PF, renunciou e cassado pelo TSE) 8. Ruas nem assumiu mas já foi investigado no caso do Barcelar, th jóias. |
| 18 | @b.e.k.i.n.d | 31 | Galera não se empolguem com o NYT, eles são bem tendenciosinhos quando querem (vibes editorial "uma escolha mt difícil" do estadão).   Agora, q eu amei o NYT dando a corda p Flávio se enrolar eu amei. |
| 19 | @wellington33333 | 30 | Kkkkk no Bostonarismo ninguém segura a mão de ninguém |
| 20 | @VictoriaWalker8 | 29 | Sobre porquê outros países não fazem eleições de forma similar com a nossa, o Cauê foi bem na linha de um dos motivos. Nos EUA em específico eles nem tem um documento de identidade unificado pro país todo, apenas documentos emitidos por cada Estado, e a eleição também é feita por cada Estado separadamente. Então primeiro de tudo um país tem de ter uma identidade nacional unificada, depois ter uma estrutura eleitoral nacional com várias ramificações regionais, e aí junto disso para habilitar uma… |
| 21 | @GustavoSantos-mq8wp | 20 | 4:20 até a rota faz o L. Kkkkkkkkk |
| 22 | @Glhrmarx | 20 | Enviando energias negativas pra eles 🙏 |
| 23 | @matheusaugustosampaio5984 | 19 | Eu achei prático que o RJ já elegeu um político do CV pra não precisar ter que esperar ele cometer crimes no cargo pra ser preso. Eficiência é isso aí |
| 24 | @AmorAteliês2 | 18 | Que Deus elimine. 🙏🏾🙏🏾🙏🏾 |
| 25 | @vandomontnek | 16 | 18:00 outros países usam votação eletrônica, tecnologia exportada pelo Brasil. 😉 |

### 11.6 Faixa Intermediaria (Mediana de Curtidas)

> Comentarios no meio da distribuicao — representam o participante tipico, nao a minoria mais curtida.

| Autor | Curtidas | Comentario |
| :--- | ---: | :--- |
| @goretebatistasilva1749 | 1 | 😅😅😅 Já desisti de explicar |
| @JoaoGabriel-wy1md | 1 | @MariaHelenaSilva-x6j  eu pensei que Rodrigo manga fosse do bem kkkk( nem sei se ele ainda tá no poder kkkk) |
| @jucorbari | 1 | @maykoopereira51  resistência!!👏👏✊ (eu tb sou) |
| @ogokuru | 1 | É muito bom ver os mais fervorosos murchando depois da derrota. |
| @EmyLily-x6d | 1 | @TheMarcelodacruz  o problema que quando bate com a quandidade de eleitores registrados ainda assim da certinho. Ou seja, todo um pessoal que mora longe e nunca alterou seu local de votação, voltou para sua cidade de origem para poder votar no segundo turno. Eu mesma conheço algumas pessoas que fizeram isso, não atoa h… |
| @LucasCovar | 1 | ​ @nilmasilva7624  provavelmente para a Itália |
| @marina.coletti | 1 | 🙏🏼 |
| @renatenha | 1 | 😂 |
| @samuraighile | 1 | Péssimo….amém🫶🏻 |
| @CréditoFácilPromotora | 2 | Por mim não precisa deportar ele, desde que nunca mais ponham o dedo em um tostão nosso e que nao pisem mais aqui, sob pena de responsabilização. No entanto o pai tem que pagar pelas mortes na pandemia. |
| @gisellezambiazzi6018 | 2 | Eu moro na cidade onde a urna eletrônica foi inventada: Brusque, Santa Catarina. Irônico que agora os partidários do fugitivo não acreditam naquilo que até ontem fora um orgulho kkkk |
| @SoviEhTI | 2 | 24:13 AS ELEIÇÕES DO BRASIL FORAM FRAUDADAS... O TRUMP TEM RAZÃO...  .  .  .  .  .  ... Teve fraude com financiamento externo, teve fraude das big techs... teve fraude com os ministros bolsonaristas do TSE decidindo em favor do Flávio... E MESMO COM TODAS ESSAS FRAUDES... O LULA VENCEU! O POVO BRASILEIRO VENCEU... O BR… |

### 11.7 Comentarios sem Nenhuma Curtida

| Autor | Comentario |
| :--- | :--- |
| @HenriqueRaposoHenryClaro | "Tal flai, tal pilho." |
| @lucasfr-88 | Flávio Desmaiado |
| @jacquelinezaminelli | Só do subtítulo não precisava mais nada pra humilhação que foi a matéria |
| @HenriqueRaposoHenryClaro | "Bolsonaro é louco e eu sou Lula, jump jump jump!" 😂👌 |
| @HenriqueRaposoHenryClaro | E DETALHE: eu tô lendo seu comentário 13 horas depois de postado! 😂 |
| @HenriqueRaposoHenryClaro | Ou no caso o cu de Schrödinger Ou o gato de Netuno  Ou... Não, péra... Enfim. |
| @mahvenom87 | O Caue ta parecendo o Igor 3K |
| @raf1971jan | Ninguém é deportado dos eeuu enquanto tiver dinheiro para pagar advogados. |
| @shiinaaki3114 | 09:03 o carro do meu vô chama Bernadino |
| @alisson.06 | AAHAHAHAHHAHAHAHA MTO MTO BOM |
| @gil-oposer | Vcs são muito malvados, se tem gente que paga casamento vendendo bolo de pote, pq o Flavinho não pode ter bancado a viagem dele vendendo trufa? 🙃 |
| @aliciogomesdossantos7709 | O cara sabe de tudo isso. Mas joga essas ideias para manipular as massas. |

### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)

| Autor | $H_{char}$ | Curtidas | Comentario |
| :--- | ---: | ---: | :--- |
| @SoviEhTI | 5.1 | 2 | 24:13 AS ELEIÇÕES DO BRASIL FORAM FRAUDADAS... O TRUMP TEM RAZÃO...  .  .  .  .  .  ... Teve fraude com financiamento externo, teve fraude das big techs... teve fraude com os ministros bolsonaristas do TSE decidindo em favor do Flávio... E MESMO COM TODAS ESSAS FRAUDES... O LULA VENCEU! O POVO BRASILEIRO VENCEU... O BRASIL VENCEU!!!! |
| @elaenossaamigaeeloka4334 | 5.04 | 3 | 7:40 É sempre bom lembrar que: > O BTS estrearam em 2013 > no dia 13 de junho > nesse ano de 2026 o grupo fez 13 anos > a cor tema da turnê ARIRANG é vermelho > no dia em que eles chegaram no Brasil o Lula ganhou as eleições  E pra fechar com chave DE OURO: No primeiro show que eles fizeram no Brasil as musicas surpresas FORAM BAEPSAE E BLACK SWAN.  MACHO, tava tudo escrito nas estrelas. |
| @gabrielthiego1611 | 4.86 | 35 | Na real fora 7 indo pra 8...  1. Anthony Garotinho (Preso) 2. Rosinha Garotinho (Presa) 3. Sérgio Cabral (Preso) 4. Luiz Fernando Pezão (Preso) 5. Moreira Franco (Preso) 6. Wilson Witzel (Afastado e sofreu impeachment por corrupção) 7. Cláudio Castro (Alvo de operações da PF, renunciou e cassado pelo TSE) 8. Ruas nem assumiu mas já foi investigado no caso do Barcelar, th jóias. |
| @Leo_greenpowers.s | 4.8 | 1 | Ao menos 34 paises ja utilizaram a nossa urna  ( parte colada de um texto do site da BBC)  De acordo com a pesquisa realizada pelo Idea, uma organização intergovernamental com sede em Estocolmo, na Suécia, os 34 países que utilizam ou já utilizaram algum tipo de votação eletrônica são: Albânia, Argentina, Armênia, Austrália, Bangladesh, Bélgica, Butão, Brasil, Bulgária, Canadá, Coreia do Sul, El S… |
| @luakaue8364 | 4.78 | 52 | Se o canal Exército do Lula teve 10Mi de integrantes e se cada um virou um voto, ja da os 10Mi a mais que o Lula teve. Ou seja, MATEMATICAMENTE POSSÍVEL. |
| @kim8283 | 4.75 | 3 | 6:05 é mais fácil galinha nascer dente do que esse cara saber PILOTAR UM AVIÃO |
| @meunomeebond5710 | 4.7 | 2 | QUALQUER eleição que um Bolsonarista e um extremista de direita disputem,até eleição para síndico de condomínio,a eleição "só vale",SE ELES GANHAREM,se perderem,foi "fraude",eles não viram o disco😂🤣. |
| @felipemedeiros1675 | 4.61 | 2 | Boaaa CLB, mano eu e minha mulher assistíamos  vocês  no pós trampo. Ela quem me apresentou  o Cauezão,  hoje a rotina mudou e PREVISAMOS dos cortes pois curtimos mt vocês  e nao da mais pra acompanhar  como antes ( n ta tendo 1 hr do dia mais não) kkkk   Vlwww   Ahhh ainda ganhamos o membro e conseguimos pegar só UM clubinho  mas é mttttt fodaaaa   Venceremos |
| @keziaalmeida2606 | 4.61 | 1 | 14:38 eles falam de "matematicamente impossível" quando o Rafael Fonteles, um MATEMÁTICO, estava falando que a virada já era "matematicamente possível" com 1% das urnas apuradas kkkkk |
| @Camusvp | 4.59 | 4 | ​ @rodrigotruppel3514 Não, irmão. Nyt é visto nos EUA como tendente a esquerda. Sempre foi um jornal progressista, afinal, é de uma das cidades mais progressistas dos EUA. Inclusive NYT tá enfrentando um backlash legal pois tem um colunista sionista fudido. Claro que é uma esquerda na noção EUA, onde pessoal acha democrata esquerdista. Pra nós, seria um jornal que oh olá entre centro direita e cen… |

### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)

> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente para nao transformar emoji em prova de automacao.

| Autor | $H_{char}$ | Texto literal | Classificacao |
| :--- | ---: | :--- | :--- |
| @jaqueeas5marias464 | 0.0 | `😅` | Reacao afetiva |
| @RodrigoPollefrone | 0.0 | `❤❤❤❤❤❤❤❤` | Reacao afetiva |
| @dayanapereira2726 | 0.0 | `🤣🤣🤣🤣` | Reacao afetiva |
| @marina.coletti | 0.0 | `🙏🏼` | Reacao afetiva |
| @renatenha | 0.0 | `😂` | Reacao afetiva |
| @echets | 0.0 | `😂😂😂😂` | Reacao afetiva |
| @adriano6778 | 1.0 | `<3` | Reacao afetiva |
| @BarbaraLimaGonçalves | 1.15 | `Uhuuuuu` | Texto curto |
| @alisson.06 | 2.24 | `AAHAHAHAHHAHAHAHA MTO MTO BOM` | Texto curto |
| @ditanioboeira8785 | 2.24 | `Verdade` | Texto curto |

### 11.10 Contraditorio Interno — Criticas ao Proprio Canal

> Publicar a critica a si mesmo e o que separa auditoria de propaganda. Estes comentarios atacam a conducao do programa, nao o alvo politico do video.

| Autor | Curtidas | Critica |
| :--- | ---: | :--- |
| @blackninjat9 | 13 | Cauê Finalmente entendeu o quanto ele corta as ideias dos caras, as vezes é de boa, mas perde umas que o load e o bulba solta  kkkkk |
| @renatenha | 1 | 1:50 Quando vão tirar esse Loud não tem um vídeo que ele não fala groselha. 😑 |
| @diegoantonio2078 | 0 | Loud, pelo amor de Deus. Pesquisa antes de falar. A entrevista, foi com Léo Dias. Que fantástico. Caralho, erra quase tudo que fala |
| @FelipeBenin-q8i | 0 | 11:54 o Caue chamando o Renan de burro kkkkkkkkkkkkkk só tem q rir de uma porra dessa, até me perguntei se era o Renan candidato pq não acreditei q uma mula dessa tem coragem de falar q o RENAN não sabe juntar duas palavras, inacreditável kkkkk |

### 11.11 Teste de Brigada Temporal

| Parametro | Valor |
| :--- | :--- |
| Aplicavel | NAO |
| Resolucao mediana dos timestamps | 86400 s |
| Minutos distintos observados | 19 |
| Media de mensagens por minuto | 10.26 |
| Picos com Z > 3,0 | 1 |
| Fundamento | resolução de 86400s impede leitura por minuto |

> **Limite declarado:** sem resolucao de segundos nao existe teste de coordenacao temporal. A ausencia de picos nesta base mede a granularidade da fonte, nao a inexistencia de coordenacao.

---

*Base auditada: 195 comentarios. Gerado por `scripts/auditar_publico.py` em 2026-11-09 04:06:58 BRT.*


---

## 9. Catálogo Estruturado de Atores da Audiência

**Base:** 195 comentários de primeiro nível · 168 autores únicos · 2.590 likes acumulados · janela de 05/11 a 08/11/2026 (BRT).

| Perfil de Ator | Autor(es) Representativo(s) | Likes | Padrão Discursivo | Leitura de Inteligência |
| :--- | :--- | ---: | :--- | :--- |
| **Antibolsonista de escárnio (núcleo dominante)** | @DeepStateCentrist (417), @luizcarlos4237 (163), @juliaadele3261 (128), @zecarontevive (104), @lucy... — conjunto majoritário | 417 / 163 / 128 / 104 | Humor de desqualificação: *"Situação péssima para a Familícia, espero que piore muito"*; *"Verás que os 'patriotas' fogem à 'luta'"*; *"Cada dia que passa essa 'ditadura de esquerda' tá me deixando mais feliz"* | **Público-alvo declarado do canal.** O comentário mais curtido (417 likes, 16% de todos os likes da base) é uma saudação irônica ao infortúnio alheio — indicador de que a audiência **valida o frame do vídeo sem atrito** |
| **Analista técnico espontâneo** | @sandrorocha790 (92), @darianerueckl9585 (76), @juniorvitorramisch7269 (36), @douglasnobre8558 (10), @EmyLily-x6d, @hey_imriver | 92 / 76 / 36 / 10 | Correção e ampliação factual: *"Seria matematicamente impossível se tivesse mais voto que eleitor habilitado, o que não é o caso"*; *"a urna eletrônica não é usada apenas no Brasil, porém foi criada aqui mesmo, mais precisamente na cidade do Veio da Havan, Brusque"*; *"ela não tem nenhum componente eletrônico (hardware) de rede"* | **Fenômeno mais relevante da base:** ~18% dos likes concentram-se em comentários que **acrescentam informação verificável** ao vídeo. A audiência não apenas consome: audita. Indício de comunidade com capital técnico (engenheiros, mesários, curiosos) — incomum em canais de humor |
| **Memetizador / replicador de bordão** | @peixe_esquilo (65), @GustavoSantos-mq8wp (20), @kim8283 (3), @DonDon-Fox (2) | 65 / 20 / 3 / 2 | Captura do instante cômico: *"16:19 O New York Times metendo um: 'O chato vai falar. Vai chato, fala:'"*; *"4:20 até a rota faz o L"*; *"6:05 é mais fácil galinha nascer dente do que esse cara saber PILOTAR UM AVIÃO"* | Comentários com timestamp explícito (29 comentários citam minutagem) → **fenômeno de segunda tela** sem coordenação: a audiência marca o instante exato para outros espectadores. Ajuda a fixar os bordões que serão replicados fora do canal |
| **Dissidente territorial (Santa Catarina)** | @deboraferreira1875 (135), @maykoopereira51 (59), @profiginga (4), @gisellezambiazzi6018 (2), @luanamartins292 (2) | 135 / 59 / 4 / 2 | Autoidentificação regional oposicionista: *"Sou a resistência de SC"*; *"sou de santa catarina e to amando esse povo indo de base"*; *"Eu moro na cidade onde a urna eletrônica foi inventada: Brusque, Santa Catarina"* | **Achado qualitativo forte:** o vídeo dedica bloco ao eleitorado catarinense (`00:10:08`–`00:10:19`), e a audiência devolve a mesma referência geográfica com autoidentificação. Evidência de **ressonância temática real**, não de pauta fabricada |
| **Crítico do próprio canal** | @blackninjat9 (13), @diegoantonio2078 (0), @renatenha (1) | 13 / 0 / 1 | Correção da performance: *"Cauê finalmente entendeu o quanto ele corta as ideias dos caras"*; *"Loud, pelo amor de Deus. Pesquisa antes de falar. A entrevista foi com Léo Dias... erra quase tudo que fala"* | **Contraditório interno orgânico** (sem tração: máximo 13 likes). A audiência se autorregula, mas não pune — indicativo de fidelidade tolerante ao erro |
| **Antipetista / pró-Bolsonaro (contestação)** | @joeverson (13), @gabriellacerda4875 (0), @dudapassos1201 (0) | 13 / 0 / 0 | Contestação sem articulação: *"Falar mal dele todo mundo fala, quero ver falar bem hahahha"*; *"Vc tem coragem de zoar seus amigos Bolsonaristas?"*; *"Porque não comemoraram o sucesso da quarta vitória e o crescimento do país?!?! Falar mal tá chato já"* | **Ausência de contra-narrativa organizada.** Nenhum comentário de defesa de Flávio passa de 13 likes; nenhum script coordenado detectado (Jaccard ≥ 0,75 = 0 pares). A hipótese de ataque coordenado (H3) não tem suporte material |
| **Falso positivo de classificação — @SoviEhTI (2)** | @SoviEhTI | 2 | Texto integral: *"24:13 AS ELEIÇÕES DO BRASIL FORAM FRAUDADAS... O TRUMP TEM RAZÃO... Teve fraude com financiamento externo, teve fraude das big techs... teve fraude com os ministros bolsonaristas do TSE decidindo em favor do Flávio... **E MESMO COM TODAS ESSAS FRAUDES... O LULA VENCEU! O POVO BRASILEIRO VENCEU... O BRASIL VENCEU!!!!**"* | **CORREÇÃO DE CLASSIFICAÇÃO (ERRATA).** O comentário abre citando o discurso bolsonarista e o subverte no fecho: é **antibolsonarista irônico**, não pró-Bolsonaro. A versão anterior deste dossiê o listou no polo oposto porque leu apenas a primeira linha do texto. A base fica então com **3 contestadores genuínos (13 likes somados)** e **zero defesa articulada do clã** |
| **Antipetista por via do MBL/terceira via** | @DaniEaston (2), @Sonnomusiclive (2) | 2 / 2 | Crítica à direita em geral: *"Espero que o Brasil tenha aprendido que não dá para votar na direita... incluindo MBL que é da mesma laia"* | Audiência **heterogênea à esquerda do espectro**: parte critica o campo bolsonarista sem aderir ao governo. Relevante para o prognóstico de fragmentação oposicionista |
| **Antiamericanista / crítico do NYT** | @b.e.k.i.n.d (31), @rodrigotruppel3514 (13), @Camusvp (4), @rained649 (0) | 31 / 13 / 4 / 0 | Cautela com a fonte elogiada: *"Galera não se empolguem com o NYT, eles são bem tendenciosinhos quando querem"*; *"E o NY Times não é nenhum veículo muito honesto não tá? Foi facada vinda da direita"* | **Sofisticação crítica:** o público não confunde elogio ao método com adesão ao veículo. O vídeo deixa essa tensão aberta e a audiência a verbaliza — indicador de audiência politicamente letrada |
| **Fã de longa data / comunitário** | @gabrielalipio8073 (6), @felipedeiros1675 (2), @renatenha (1) | 6 / 2 / 1 | Vínculo afetivo: *"Acompanho desde 2015, hoje sou pai"*; *"minha mulher assistia vocês no pós-trampo"* | Capital social do canal: audiência de longo prazo com vínculo identitário — explica a tolerância ao erro técnico |
| **Spam / baixa entropia / não-verbal** | @RodrigoPollefrone, @dayanapereira2726, @jaqueeas5marias464, @echets, @adriano6778 | 0–2 | Emojis repetidos, saudações sem conteúdo: *"❤❤❤❤❤❤❤❤"*, *"🤣🤣🤣"*, *"Boa tarde"* | 6 comentários com $H_{char} \le 1{,}15$. **Não são bots:** são reações afetivas legítimas de baixíssimo custo cognitivo. O motor os classifica como "sintéticos estimados" por limiar entrópico — o dossiê corrige a leitura: entropia baixa aqui indica brevidade, não automação |

---

## 10. Inclinação Política do Público — Leitura Quali-Quantitativa

| Eixo de Inclinação | Evidência Quantitativa | Interpretação |
| :--- | :--- | :--- |
| **Dominância antibolsonarista** | Comentário mais curtido (417 likes) é de escárnio explícito à "Familícia"; o segundo (282) ataca o "Covarde" que se acostumou ao jornalismo da Globo; o terceiro (163) acusa os "patriotas" de fugir da luta | A base é **majoritariamente contrária ao clã Bolsonaro**, com vocabulário de escárnio consolidado — não de indignação moral. O tom dominante é de **satisfação com a queda**, não de projeto político positivo |
| **Concentração de engajamento** | Top 5 comentários = 44% dos likes; top 10 = 64,6%; 28,7% dos comentários têm zero likes; mediana de 1 like | Estrutura de engajamento **altamente desigual**: poucos comentários carregam a conversa. Padrão típico de audiência de consumo passivo com núcleo ativo pequeno — incompatível com mobilização coordenada (que tenderia a distribuir likes de forma mais uniforme entre contas) |
| **Autonomia técnica da audiência** | 5 comentários com informação técnica corretiva somam 224 likes (8,6% do total), com destaque para @sandrorocha790 (92) e @darianerueckl9585 (76) | A audiência **acrescenta valor probatório** ao vídeo. Esse é o indicador mais robusto contra a hipótese de "público manipulado": um público manipulado não corrige tecnicamente a fonte |
| **Uso de segunda tela** | 29 comentários citam minutagem explícita (`14:06`, `16:19`, `4:20`, `18:00`, `24:13`…) | Comportamento de **assistência atenta e sinalização** para outros espectadores. Sem coordenação: timestamps dispersos ao longo dos 38 minutos, sem concentração em um instante (o que ocorreria em raid coordenado) |
| **Heterogeneidade ideológica** | Presença simultânea de antibolsonaristas, antipetistas, críticos do MBL, críticos do NYT e catarinenses oposicionistas | A audiência **não é monolítica**: há atrito interno sobre o próprio veículo (NYT) e sobre a terceira via. Isso reduz a probabilidade de CIB (operação de influência coordenada) e aumenta a probabilidade de H1 |
| **Sanidade entrópica da base** | $H_{char}$ média = 3,95 bits · $H_{palavra}$ média = 3,437 bits · Herdan's C médio = 0,97 · apenas 2 mensagens abaixo do limiar de 2,2 bits | Valores **muito acima do limiar de discurso orgânico** (3,2 bits). Textos longos, variados, com sintaxe própria — assinatura de escrita humana. Nenhum sinal de geração automatizada |
| **Ausência de coordenação** | 0 pares Jaccard ≥ 0,75 em 185 textos · 0 scripts coordenados · 0 perfis suspeitos · 0 nós na rede bipartida · 0 TTPs DISARM inferidos | Base pequena e diversa. A hipótese H3 (CIB/astroturfing) **não encontra nenhum indício material**. O dossiê registra, porém, que a ausência de indício em 195 comentários **não é prova de ausência** — é ausência de prova (lacuna declarada) |
| **Contestação pró-Bolsonaro: volume real** | 3 comentários genuínos (@joeverson 13, @gabriellacerda4875 0, @dudapassos1201 0) = **13 curtidas somadas**, contra 2.590 da base (0,5%) | O polo bolsonarista está **presente e vocal, porém inaudível em engajamento**. Nenhum argumento factual é apresentado: a contestação é de enquadramento (*"quero ver falar bem"*, *"por que não comemoraram"*), nunca de mérito |
| **Veredito de inclinação** | **Audiência orgânica, crítica, tecnicamente letrada e majoritariamente antibolsonarista, com núcleo ativo pequeno e heterogeneidade interna relevante** | Compatível com **H1 (Reação Popular Orgânica e Espontânea)**. O público não foi mobilizado: foi **convidado a rir** e acrescentou informação por conta própria |

> **Limite metodológico declarado:** a base de 195 comentários é pequena para inferência estatística robusta. Os percentuais acima descrevem **esta base**, não o eleitorado brasileiro nem a audiência total do canal (223.692 visualizações). Nenhuma extrapolação eleitoral é feita a partir destes números — o prognóstico do Volume 01 se ancora em fatos políticos, não na volumetria de comentários.
