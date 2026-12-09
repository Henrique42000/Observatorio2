# DOSSIE R216 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## O preconceito contra o Nordeste revela algo muito mais perigoso | Canal: José Kobori

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_BSwY48dzcCY.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_BSwY48dzcCY.json) | Hash: `2f470d46d158281d472ec96405e5b819bbd7aed49b2237fb0969b5ca58e7b21d`
* **Telemetria Forense:** [`dados/forense/forense_BSwY48dzcCY.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_BSwY48dzcCY.json) | Hash: `5a17c711d3b77124b199ac1694aac220e95bde1de331490b85e5f1face8239ec`
* **Auditoria de Publico:** [`dados/auditoria_publico_BSwY48dzcCY.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_BSwY48dzcCY.json) | Hash: `87ab58e04248a50b709df3cd37bc98615698ca7ef7945cbbd1c1c6b2c2bb573f`
* **Replay de Live Chat:** [`dados/live/live_chat_BSwY48dzcCY_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/live_chat_BSwY48dzcCY_stream.jsonl) | Hash: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 215,715 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 9,738 curtidas | Ratio Likes/Views: **4.51%** |
| **Comentários Processados** | 951 comentários auditados | |
| **Autores Únicos Identificados** | 670 autores | |
| **Autores de Msg Única (Orgânicos)** | 550 (82%) | |
| **Taxa Global de Engajamento** | **4.955%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-08 08:25:21 → 2026-11-11 18:55:21 (4950 min)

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
* **Entropia de Caractere Media ($H_{char}$):** $4.029$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.722$ bits/token
* **Herdan's C Medio:** $0.966$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$ com texto):** **2 mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** 6
* **Mensagens Organicas Estimadas:** 875

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 915 | **Textos Unicos:** 914
* **Pares Jaccard Confirmados (J >= 0,75):** 12
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 10


**Scripts Suspeitos:**
| Script | Ocorr. | Autores |
| :--- | :---: | :---: |
| *"Parabéns, Kobori...."* | 3x | 3 autores |
| *"Ótimo vídeo!..."* | 2x | 2 autores |
| *"Bom dia 🌷😚😚🌷😚🌷😚🌷😚😚😚😚😚😚😚..."* | 2x | 2 autores |
| *"Obrigado Kobori!..."* | 2x | 2 autores |
| *"Exatamente..."* | 2x | 2 autores |
| *"👏🏻👏🏻👏🏻👏🏻👏🏻👏🏻👏🏻🙌🙌🙌🙌..."* | 2x | 2 autores |
| *"​ @JOSEEDERDOSSANTOSFERREIRA ❤..."* | 2x | 1 autores |
| *"Muito obrigado pelo reconhecimento, Paula. Forte abraço!..."* | 2x | 1 autores |
| *"Ele paga o salário do empregado com o dinheiro ganho pela pr..."* | 2x | 1 autores |
| *"Fico feliz em ser útil, Flavio!! Forte abraço!..."* | 2x | 1 autores |


### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 0**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| — | — | — | — | Nenhuma conta da Watchlist detectada |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@rosao6997` | 22 | 4.435 | 4% |
| `@alemao1352` | 14 | 4.357 | 7% |
| `@polimenithiago` | 13 | 4.379 | 15% |
| `@Aizen98876` | 12 | 3.958 | 8% |
| `@mateusIto-z3r` | 12 | 4.227 | 8% |
| `@PH_Felix` | 11 | 4.113 | 18% |
| `@Nalvo9` | 8 | 3.967 | 12% |
| `@vivimendes8882` | 8 | 3.740 | 37% |
| `@roger-l6e9v` | 8 | 4.237 | 25% |
| `@henriquesantos5746` | 8 | 3.989 | 12% |
| `@josekoborioficial` | 7 | 3.958 | 14% |
| `@tiagosousa5127` | 7 | 4.118 | 0% |
| `@Jailtonpds` | 6 | 4.371 | 16% |
| `@AlissonOcampo-z3d` | 5 | 4.266 | 0% |
| `@luishenriquealmeidarocha7007` | 5 | 4.074 | 40% |
| `@DilmoAmorim75` | 5 | 3.562 | 40% |
| `@aeterna5000` | 5 | 3.933 | 0% |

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

> **Principio:** todo numero deste volume precisa ser reconferivel. Esta secao publica os comentarios que sustentam as metricas acima, com autor, curtidas e texto literal. Fonte: [`dados/comments/comments_BSwY48dzcCY.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_BSwY48dzcCY.json) e [`dados/auditoria_publico_BSwY48dzcCY.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_BSwY48dzcCY.json).

### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao

| Metrica | Valor | Leitura |
| :--- | ---: | :--- |
| Comentarios na base | 943 | Universo auditado |
| Autores unicos | 670 | Diversidade de vozes |
| Curtidas somadas | 4567 | Peso total da conversa |
| Media / Mediana | 4.84 / 0 | Cauda longa: media muito acima da mediana |
| Maximo em um comentario | 510 | Pico de adesao |
| Indice de Gini das curtidas | **0.9277** | 0 = igualdade perfeita, 1 = concentracao total |
| Comentarios com zero curtidas | 59.8% | Volume de reacao silenciosa |
| Concentracao top-5 / top-10 | 37.6% / 53.3% | Quanto do engajamento esta em poucas mensagens |
| Comentarios-raiz (1o nivel) | 603 | Conversa efetivamente iniciada |
| Respostas (threads) | 340 | Dialogo, nao so despejo |
| Maior thread | 18 respostas | Ponto de maior disputa |

> ⚠️ O campo is_reply da fonte é sempre true (threads achatadas); a classificação acima usa parent_id.

### 11.2 Perfil Discursivo (Lexico PT-BR)

| Registro | % da base | Significado |
| :--- | ---: | :--- |
| **neutro** | 67.6% | Sem marcador lexico dominante |
| **elogio** | 14.0% | Aprovacao do canal ou de terceiro |
| **escarnio** | 8.4% | Zombaria, desqualificacao por riso |
| **tecnico** | 6.6% | Argumento verificavel, dados, institucional |
| **indignacao** | 3.5% | Acusacao moral, denuncia |

> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. Nao substitui leitura humana: serve para dimensionar o tom dominante.

### 11.3 Atores Nomeados pelo Publico

| Ator | Mencoes | Curtidas acumuladas |
| :--- | ---: | ---: |
| **Lula** | 98 | 115 |
| **Jair Bolsonaro** | 24 | 34 |
| **Flávio Bolsonaro** | 14 | 37 |
| **Globo** | 4 | 2 |
| **Renan Santos** | 4 | 7 |
| **STF** | 3 | 2 |
| **Tarcísio de Freitas** | 1 | 0 |
| **Donald Trump** | 1 | 0 |
| **Eduardo Bolsonaro** | 1 | 0 |
| **Banco Master** | 1 | 0 |
| **MBL** | 1 | 1 |

> Quem o publico nomeia revela sobre o que ele efetivamente falou — diferente de sobre o que o video falou.

### 11.4 Segunda Tela — Minutos Citados pela Audiencia

**5 citacoes de minutagem** feitas por 5 autores distintos.

| Decil do video | Citacoes |
| :--- | ---: |
| 0–10% | 0 |
| 10–20% | 1 |
| 20–30% | 1 |
| 30–40% | 0 |
| 40–50% | 1 |
| 50–60% | 0 |
| 60–70% | 2 |
| 70–80% | 0 |
| 80–90% | 0 |
| 90–100% | 0 |

| Minuto | Autor | Curtidas | Comentario |
| :---: | :--- | ---: | :--- |
| `01:00` | @Peter_Pan_2000 | 2 | 1:00 Em São Paulo Capital, o PT sempre vence 🤷🏻‍♂️🤷🏻‍♂️🤷🏻‍♂️ |
| `01:10` | @votonikem | 0 | 1:10 PERFEITO! SERIA O CERTO, QUE FICASSEM POR LÁ! ACHO SUPER JUSTO! |
| `02:24` | @Conde_Igor_Bittencourt | 1 | 2:24 E no Japãozinho, querido? |
| `03:30` | @keka4321 | 0 | Aos 3:30s ele falando o óbvio q ainda assim PRECISA ser dito! 👏🏻👏🏻👏🏻👏🏻👏🏻 |
| `03:50` | @juanneves769 | 0 | 3:50 aqui ele viajou legal  Tive 5 empregos nos ultimos 5 anos  Nos 5 empregos nunca vi um funcionário  fazer mais pelo patrão  Ou pela empresa vamos ser sinceros tbm  Hoje relaçao de funcionário x patrao no brasil nao e |

### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)

| # | Autor | Curtidas | Comentario |
| ---: | :--- | ---: | :--- |
| 1 | @iuri4636 | 510 | Se um país fica divido é porque ele provavelmente foi visitado pelos EUA. |
| 2 | @rozanarochamarques3341 | 377 | Todo preconceituoso é ignorante. |
| 3 | @nilteixeira3222 | 335 | Eu respeito o nordeste, vários e vários nordestinos tem minha admiração!!! Gratidão! |
| 4 | @neidequeiroz00 | 292 | O povo nordestino merecem respeito, é vergonhoso esse tipo de preconceito com essa região do Brasil, que para mim, é um povo honesto, trabalhador que tem todo meu respeito. |
| 5 | @alexandrerogerio6471 | 201 | Como é triste o preconceito e o fascismo! |
| 6 | @mauriciotadeudonascimento3674 | 178 | Obrigado nordeste por ter nos salvado. |
| 7 | @freedom-p4p | 166 | Como nordestina fico impressionada com a maneira condescendente que falam sobre nordestinos. Será que sabem que há boas escolas e universidades nos estados do Nordeste? Será que sabem que há bons restaurantes, hoteis, empresas, shopping centers e muitas outras coisas muito boas? Quando vou ao Sul, Sudeste e outras regiões não vejo grandes diferenças. Fui a São Paulo e fiquei chocada com a falta de infraestrutura para comportar a água de chuvas torrenciais, vi enchentes, muitas pessoas sem teto,… |
| 8 | @gabrielkarv9466 | 129 | Muito orgulho  de ser nordesino  e politizado |
| 9 | @euoleandroblinkal | 122 | o nordeste salvou o brasil mais uma vez isso sim |
| 10 | @cleantopereirasantos | 122 | Kobori Obrigado por conscientizar essas pessoas |
| 11 | @caiocesarRF | 119 | Quem fala que não vai pro Nordeste não ia de qualquer jeito |
| 12 | @geancarlos3874 | 98 | O Nordeste é gigante.  Que continuem assim. Grande abraço. |
| 13 | @roger-l6e9v | 94 | Parabéns para todo o Nordeste, Minas Gerais, Niterói/RJ, Rio de Janeiro/RJ, São Paulo/SP, Porto Alegre/RS e demais brasileiros👏👏🇧🇷É 13🇧🇷👏👏 |
| 14 | @VitoriaL.S.S | 92 | Tô tão cansada dos EUA, Argentina, Israel e cansada dessas interferências externas, cansada do mercado financeiro e rentistas, cansada de um país sem projeto de industrialização, cansada de pautas morais idiotas, cansada dos conservadores, cansada do fantasma do comunismo que ouço desde que eu era criança, mds... Não aguento mais Kobori |
| 15 | @nosorientandocomnossosfilh5097 | 91 | Muito importante esse apelo para que as pessoas mantenham o senso de responsabilidade e humanidade, alertando que o caminho da intolerância leva apenas à violência |
| 16 | @nubiadelazeri | 84 | Sou gaúcha e, em toda eleição presidencial, agradeço ao nosso amado e lindo nordeste. Obrigada por segurarem, através dos seus votos, a extrema direita no Brasil. Amo vocês demais 😍 |
| 17 | @guilhermian | 78 | Nós vamos sorrir. Sorriam! Não importa se o bozocinismo está triste, nós estaremos feLizes!✊🏼 |
| 18 | @flaviodearaujoaraujo3345 | 76 | José Kobori , gosto muito de assistir seus vídeos, estou aprendendo muito com seus vídeos. Deus abençoe vc. |
| 19 | @Ivan-f7 | 47 | A cultura nordestina tem um peso enorme na identidade do Brasil, povo guerreiro e trabalhador. Abraços de Santos SP |
| 20 | @anaclaudiaoliveira3509 | 40 | É triste é nojento de ver é escutar essas coisas contra o nordeste, com um povo trabalhador, honestos e lindos ❤❤❤. |
| 21 | @PANIAGO2011 | 39 | Imaginemos se o derrotado em cada eleição passasse a adotar esse mesmo comportamento em relação ao vencedor. Onde isso iria nos levar? “Não fazer aos outros aquilo que não gostaríamos que fizessem conosco.” Essa é a máxima que deveria orientar nossas atitudes. |
| 22 | @tropixx8143 | 32 | via de regra kkkkk |
| 23 | @marciatrajano8463 | 29 | É comportamento de quem não sabe perder |
| 24 | @yetnohave | 28 | A proposta de divisão é a melhor para os Abestados Unidos (dividir para foder, digo, governar), mas o Brasil é maior do que essa doutrina. |
| 25 | @skmiecik697 | 25 | Professor Kobori esclarecedor como sempre |

### 11.6 Faixa Intermediaria (Mediana de Curtidas)

> Comentarios no meio da distribuicao — representam o participante tipico, nao a minoria mais curtida.

| Autor | Curtidas | Comentario |
| :--- | ---: | :--- |
| @henriquesantos5746 | 0 | Haddad defendeu o boicote a empresas onde seus donos se declararam de direita, isso você nao fala né?🤨 |
| @henriquesantos5746 | 0 | @Jullyana-g5t Sem passar pano, Haddad fascista? |
| @JVMMauro | 0 | Haddad não tem poder nenhum onde vc trabalha, seu chefe sim. |
| @PH_Felix | 0 | ​@mariaeduardasousabraga9939 Com certeza, quero distância, o meu já tá muito bem cuidado, recomendo fazer o mesmo aí. |
| @PH_Felix | 0 | ​ @Jailtonpds  Apenas trabalho com fatos, recomendo que faça o mesmo ao invés de acusar dessas coisas. Lamento se isso incomoda vc e seus semelhantes. |
| @mariaeduardasousabraga9939 | 0 | @PH_Felix  chegou o assunto... |
| @PH_Felix | 0 | ​ @charlesmarques71  Nunca, infelizmente oq mais tem aqui é migração em massa, principalmente de nordestinos que vivem nas cidades das facções. |
| @jazielalmeida3752 | 0 | ​ @danielasantos2160  Boa tarde, como não ? Só em Sp tem mais de 4 milhões de nordestinos e no nordeste apenas 1 milhão somando todos que virem do sudeste. |
| @freedom-p4p | 0 | ​ @caiospaziosi4586 Por quê tantos sulistas vão para o Nordeste? |
| @lakyshimi | 0 | ​ @caiospaziosi4586 assim como vcs vão para o Nordeste passear pq suas praias não prestam? Ou pra São Paulo pq aqui e mais rico que essa roça? Pq QUEREM!! |
| @thiagofelipe1863 | 0 | ​ @caiospaziosi4586 saia do buraco do século passado e saiba que isso já acabou faz décadas |
| @petite-bunny | 0 | Aqui em Minas ta cheio de sulistas ,se o sul è tao bom   o que estao fazendo aqui? |

### 11.7 Comentarios sem Nenhuma Curtida

| Autor | Comentario |
| :--- | :--- |
| @sergioamarantesjunior4790 | *É muito simples professor Koburi:É só o nordeste,cobrar por torres,redes de transmissao que passam por nosso território,ou Diminuir para São Paulo,a venda e entrega de energia elétrica,que São Paulo NÃO produzirá um prego sequer!! |
| @JavaAoki | E pior que aqui na Bahia estão despedindo mesmo as pessoas por terem votado no Lula. No dia seguinte das eleições, show de horrores!!! |
| @lucineidesouza-jt8if | BRASIL ❤❤❤❤❤ |
| @paulogarcia8718 | Nasci em sp, sou de esquerda e filho de cearence. não curto preconceito. Só que não dá pra romantizar. No bairro e na cidade em que vivo há uma enorme quantidade de boso entre nordestinos\filhos de nordestinos. Fico triste com isso, mas é verdade. Não romantizem nem generalizem. Sejamos realistas. |
| @lanefreiree | Com todo respeito, inclusive admito que pode ser muita arrogância minha: mas onde que uma pessoa que defende essa segregação e separatismo se importa em ser chamada de fascista? Talvez se importe com questões ligadas à estética e reputação ruim do termo, mas caso ainda não saibam (e muitos sabem sim) se explicamos nos… |
| @joseivanildodasilva474 | Essa extrema direita maldita vai passar e o nordeste vai continuar afinal foi no nordeste que o Brasil nasceu |
| @marisayuliyoshigava | 🎉🎉🎉❤ |
| @adrianajones8004 | Isto e a globo formentando perseguicao a certo grupos de pessoas: Nordestinos e negros. |
| @canal_da_estrela | A galera fascistóide sempre tenta engrossar com quem eles acreditam que são mais vulneráveis. Eles acham que o NE precisa deles ( ou os trabalhadores), por isso escolhem o NE para destilar o seu fascismo. Como a relação com SP, na cabeça deles, os vulneráveis são eles ( já que vão perder negócios importantes) eles fing… |
| @charlesrmday | Mas cedo ou mais tarde, todos mostram as reais "cores" do seu coração. |
| @iwaipedro001 | Celso Furtado ❤ |
| @arthurguilherme7896 | Isso é tão ridículo, que nos EUA, nas eleições de meio de mandato, vários Estados optaram pelo seu candidato e não foi unânime. Mas ninguém quer devolver o Texas pros Mexicanos, Entregar o Alasca pra Rússia ou separar Estados dentro do próprio país. Essa atitude do brasileiro reflete muito do "patriotismo" tupiniquin.… |

### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)

| Autor | $H_{char}$ | Curtidas | Comentario |
| :--- | ---: | ---: | :--- |
| @lucianocarvalho8790 | 5.57 | 0 | A comparação ENTRE SP SP E NORDESTE não cabe! EXPLICO: • Luiz Inácio Lula da Silva (PT): 55,50% (3.864.354 votos) • Flávio Bolsonaro (PL): 44,50% (3.097.923 votos).  JÁ NO NORDESTE VOU LEMBRAR O SENHOR DA MAIOR DIFERENÇA LULA FLÁVIO E DA MENOR... Piauí (Maior vantagem de Lula): O presidente atingiu 75,82% dos votos válidos, enquanto Flávio Bolsonaro obteve 24,18% (uma diferença de 51,64 pontos per… |
| @polimenithiago | 5.1 | 0 | ​ @mateusIto-z3r Aqui, tá na mão: ---  1. LGBTQIA+  "Qualquer casal em que a mulher está grávida, ninguém diz: 'Tomara que venha um viadinho que eu vou morrer de orgulho'. Vou te falar, você está no restaurante com suas filhas almoçando, e chega um casal de barbudos e começa a se beijar a ponto de soltar faísca no beijo e você se incomoda com aquilo, se retira do lugar"  ---  2. MULHERES - Lei Mar… |
| @VianaPiast | 5.08 | 1 | 🙏Amo o nosso nordeste, "Nordeste Sim Senhores" ☝️ ORGULHO-ME, e também paixão pelo sul, sudeste, centros, norte (tenho grandes amigos no sul que me orgulham dos humanos que são) 🫠 Graças a Deus O Brasil é terra de gente maravilhosa variada e todos deveriam entender que a mistura de povos resultou nesse mundo que é a nossa Nação e que se completa. Deveríamos compartilhar e somar o que for possível… |
| @lucianocarvalho8790 | 5.07 | 0 | XENOFOBIA, PRECONCEITO E IGNORÂNCIA NÃO NECESSARIAMENTE! EXPLICO: Por que a BAHIA tem mais de VINTE ANOS DE GOVERNO PT e têm cinco das DEZ CIDADES MAIS VIOLENTAS DO PAÍS? Por que o nordeste é a região com baixíssimo saneamento básico? Cadê o EXEMPLO DE GESTÃO DO PT NO NORDESTE MESTRE? Sua fala está correta, MAS PARCIALMENTE CORRETA! |
| @alan-wp9tp | 5.0 | 0 | O Haddad também falou sobre boicote aquela vez , ele também é facista senhor IGNORANTE OU VOCÊ SÓ SABE BABAR OVO DO TEU EX PARTIDO |
| @clovisirigoyen3715 | 4.95 | 0 | O NORDESTE bem administrado em breve seria um país invejável: a) uma estupenda indústria do TURISMO; b) maior produtor mundial de energia eólica; c) fora das Leis ambientalistas REPRESSORAS do Brasil, seria rápido exportador de petróleo. ... Ainda de quebra teria suas fronteiras LONGE DOS PAÍSES do narcotráfico, PRECISANDO VIGIAR APENAS A SUA FRONTEIRA COM O BRASIL....  OU SEJA... O nordestino só… |
| @alemao1352 | 4.91 | 0 | ​ @polimenithiago https://youtube.com/shorts/Iu2Yn8F2cgM?is=MBvyaG0rLasf9EoL toma aí tua fonte |
| @keliasousa_ | 4.88 | 9 | @henriquesantos5746   Cara, um google te liberta dessa escuridão da ignorância... Acabei de fazer isso e a resposta do Google foi: "Em janeiro de 2023, durante o Fórum Econômico Mundial em Davos, na Suíça, Fernando Haddad defendeu que os consumidores usem o poder de compra para pressionar empresas com base em posicionamentos ideológicos e sociais. A frase emblemática: O então ministro declarou: "E… |
| @santsuma | 4.85 | 0 | Por acaso me apareceu no smartphone um vídeo do Kobori cujo título começa com: "SE EU FOSSE PRESIDENTE... de fev.2025... Vou comentar aqui, por ser um vídeo antigo que pouca gente vai ver, mas que é  muito interessante e relevante...   O vídeo que citei é relevante por causa de uma pergunta dirigida ao Kobori sobre o que ele faria SE FOSSE PRESIDENTE".  Ele respondeu, fazendo umas ressalvas sobre… |
| @novop4ís | 4.83 | 0 | Quando a esquerda estava PERSEGUINDO ARTISTA NÃO ERA FASCISMO NÉ? BANDO DE HIPÓCRITA DO KRL. |

### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)

> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente para nao transformar emoji em prova de automacao.

| Autor | $H_{char}$ | Texto literal | Classificacao |
| :--- | ---: | :--- | :--- |
| @marisayuliyoshigava | 0.0 | `🎉🎉🎉❤` | Reacao afetiva |
| @niedjakaspary | 0.0 | `😮` | Reacao afetiva |
| @jennifersilva2626 | 0.0 | `👏👏` | Reacao afetiva |
| @WarnerAleixo-y7b | 0.0 | `👏👏👏👏` | Reacao afetiva |
| @mariamiranda7002 | 0.0 | `🙌` | Reacao afetiva |
| @RicardoMelo-jq5tu | 0.0 | `👏👏👏` | Reacao afetiva |
| @luanaalitolip9017 | 0.0 | `👏👏👏👏👏👏` | Reacao afetiva |
| @MariaGomes1303-n9e | 0.0 | `❤` | Reacao afetiva |
| @joaoedsondesouza8904 | 0.0 | `😂` | Reacao afetiva |
| @Linda-d4e9v | 0.0 | `❤` | Reacao afetiva |

### 11.10 Contraditorio Interno — Criticas ao Proprio Canal

> Publicar a critica a si mesmo e o que separa auditoria de propaganda. Estes comentarios atacam a conducao do programa, nao o alvo politico do video.

| Autor | Curtidas | Critica |
| :--- | ---: | :--- |
| @MariaDasgraças-n4f7g | 6 | ​ @AlissonOcampo-z3d pra mostrar a vcs que eles não são preguiçoso como vcs diz e nem vagabundo,como vcs enche a boca pra chamar,e não e porque aque não têm emprego? E porque a ária da construção aí paga muitos mais, e quêm viajam e sempre os filhos os solteiros não e as famílias não, e outra vcs não sabem o que o povo já viveu antes do lula não? E diferente de vcs o povo que já passou o que vcs n… |
| @raiffneto | 1 | Caros sulinos e sudestinos,  Com o devido respeito, mas vocês acham que nós, do Nordeste brasileiro, não conhecemos as mazelas, carências e exclusões sociais que, infelizmente, também assolam as cidades sulinas e sudestinas?  Vocês acham que nós, do Nordeste brasileiro, acreditamos nessa história da carochinha de que o eldorado existe e que pertence somente a vocês?  Vocês acham que nós, do Nordes… |
| @NosDizemosQueSim | 1 | @tropixx8143 me fala da época da Coco Bambu, Do Veio da Havan, dos cancelamentos e tantos outros. Até o Haddad já falou na época sobre boicotar. Mas certamente você tem uma memória curta pra isso. Ou você acha isso fascista e crítica tudo ou você aceita que boicote é legítimo. Agora não fica pegando casos isolados dizendo que o país todo está assim. O idiota do vídeo fala uma coisa dessa como se a… |
| @MariaAndreiaRaimundoDeSouza | 1 | Sigmund Freud, o criador da psicanálise, a dificuldade ou a recusa em aceitar uma derrota não é apenas uma questão de "orgulho", mas sim um complexo mecanismo de defesa do aparelho psíquico. Freud explica o não aceite da derrota principalmente através do conceito de ferida narcísica e da atuação do Ego para se proteger da frustração. |

### 11.11 Teste de Brigada Temporal

| Parametro | Valor |
| :--- | :--- |
| Aplicavel | NAO |
| Resolucao mediana dos timestamps | 86400 s |
| Minutos distintos observados | 23 |
| Media de mensagens por minuto | 41 |
| Picos com Z > 3,0 | 1 |
| Fundamento | resolução de 86400s impede leitura por minuto |

> **Limite declarado:** sem resolucao de segundos nao existe teste de coordenacao temporal. A ausencia de picos nesta base mede a granularidade da fonte, nao a inexistencia de coordenacao.

---

*Base auditada: 943 comentarios. Gerado por `scripts/auditar_publico.py` em 2026-11-11 20:25:53 BRT.*


---

### 5.1 Caracterização Qualitativa do Público e Reação da Audiência

A auditoria dos 943 comentários coletados pelo motor forense revela uma comunidade extremamente engajada, majoritariamente solidária à denúncia de José Kobori e fortemente crítica às manifestações de xenofobia:

1. **Adesão Contundente à Desmistificação da Xenofobia:** A esmagadora maioria dos comentários mais curtidos expressa gratidão pela lucidez do autor ao rebater o preconceito com dados objetivos sobre São Paulo:
   - Os comentários ressaltam que o Nordeste produz inteligência, mão de obra qualificada e riqueza cultural que sustentam todo o país.
2. **Relatos Diretos de Cidadãos Nordestinos e Migrantes:** Dezenas de depoimentos de internautas residentes no Sudeste relatam experiências concretas de discriminação velada no ambiente de trabalho e celebram o fato de um analista financeiro de renome conferir visibilidade a essa pauta.
3. **Repúdio ao Assédio Patronal:** O público assinala que a atitude de patrões que ameaçam funcionários reflete a herança da Casa-Grande e do coronelismo, concordando que a resposta jurídica deve ser implacável para salvaguardar a cidadania dos trabalhadores.
