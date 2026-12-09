# DOSSIE R219 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## MISES É TERRA PLANA? KOBORI DETONA A ESCOLA AUSTRÍACA | Canal: Corte Vermelho

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_-xlhbhqU89s.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_-xlhbhqU89s.json) | Hash: `0122ab2e926f04313aaaf190060dd310d5c46b3900225e8d63f241795229d782`
* **Telemetria Forense:** [`dados/forense/forense_-xlhbhqU89s.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_-xlhbhqU89s.json) | Hash: `b184c8e2afdb72b1e46acd75245024fc803e2cbc0a2cb3f558fafd5cbf9abb95`
* **Auditoria de Publico:** [`dados/auditoria_publico_-xlhbhqU89s.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_-xlhbhqU89s.json) | Hash: `122e28590f411c220d71a6be6bfaef0273628c636ac8fe68f84fc34b55c310c9`
* **Replay de Live Chat:** [`dados/live/live_chat_-xlhbhqU89s_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/live_chat_-xlhbhqU89s_stream.jsonl) | Hash: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 122,892 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 2,145 curtidas | Ratio Likes/Views: **1.75%** |
| **Comentários Processados** | 287 comentários auditados | |
| **Autores Únicos Identificados** | 128 autores | |
| **Autores de Msg Única (Orgânicos)** | 84 (65%) | |
| **Taxa Global de Engajamento** | **1.979%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-11 17:00:24 → 2026-11-13 04:42:54 (2142 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 3600 s |
| Janela de agregação | 3600 s |
| Buckets distintos | 23 |
| Cadência apta a evidenciar rajada | **NÃO** |
| Fundamento | resolução temporal de 3600s → janelas de 1 h; cadência por minuto é inexistente |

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
* **Entropia de Caractere Media ($H_{char}$):** $4.076$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.839$ bits/token
* **Herdan's C Medio:** $0.969$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$ com texto):** **1 mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** 4
* **Mensagens Organicas Estimadas:** 276

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 283 | **Textos Unicos:** 283
* **Pares Jaccard Confirmados (J >= 0,75):** 0
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 0


* Nenhum script suspeito detectado.

### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 2**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@aureliomoreira3860** | 47.0 | 5 | Militância Coordenada | 📌 Registrado |
| **@luizvarella3563** | 15.0 | 5 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@EndersupremE` | 28 | 4.105 | 7% |
| `@FelipeCohen_bhz` | 16 | 4.190 | 12% |
| `@mafagafosuspeito275` | 9 | 3.827 | 22% |
| `@Eduardo-e7i6x` | 8 | 4.187 | 12% |
| `@LuizFernandes-j7` | 8 | 4.411 | 0% |
| `@Daniel-hf2er` | 8 | 4.137 | 25% |
| `@lucaspereira4949` | 7 | 3.659 | 14% |
| `@Pedrogog` | 7 | 4.355 | 0% |
| `@charleskuramoto` | 6 | 4.480 | 0% |
| `@Linchy-h3r` | 6 | 4.398 | 0% |
| `@renananjos8064` | 5 | 4.257 | 0% |
| `@ricardo_sanmo` | 5 | 3.610 | 20% |
| 🚨 `@aureliomoreira3860` | 5 | 4.088 | 0% |
| 🚨 `@luizvarella3563` | 5 | 4.321 | 0% |
| `@rafaelrramos` | 5 | 4.286 | 0% |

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
| **3 perfis com comportamento suspeito (volume alto + single-topic > 70%)** | I | C | C |
| **Escores de Inconsistencia** | **1** | **0** | **0** |
| **Classificacao / Veredito** | 1 | 🟢 **VENCEDORA** | 0 |

**Conclusao Forense:** Hipotese vencedora: **H2: Militância Emocional Sem Coordenação Central**

---

## 11. Publicacao de Comentarios (Base Integral Consultavel)

> **Principio:** todo numero deste volume precisa ser reconferivel. Esta secao publica os comentarios que sustentam as metricas acima, com autor, curtidas e texto literal. Fonte: [`dados/comments/comments_-xlhbhqU89s.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_-xlhbhqU89s.json) e [`dados/auditoria_publico_-xlhbhqU89s.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_-xlhbhqU89s.json).

### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao

| Metrica | Valor | Leitura |
| :--- | ---: | :--- |
| Comentarios na base | 287 | Universo auditado |
| Autores unicos | 128 | Diversidade de vozes |
| Curtidas somadas | 833 | Peso total da conversa |
| Media / Mediana | 2.9 / 0 | Cauda longa: media muito acima da mediana |
| Maximo em um comentario | 128 | Pico de adesao |
| Indice de Gini das curtidas | **0.8652** | 0 = igualdade perfeita, 1 = concentracao total |
| Comentarios com zero curtidas | 57.1% | Volume de reacao silenciosa |
| Concentracao top-5 / top-10 | 46.0% / 56.9% | Quanto do engajamento esta em poucas mensagens |
| Comentarios-raiz (1o nivel) | 76 | Conversa efetivamente iniciada |
| Respostas (threads) | 211 | Dialogo, nao so despejo |
| Maior thread | 24 respostas | Ponto de maior disputa |

> ⚠️ O campo is_reply da fonte é sempre true (threads achatadas); a classificação acima usa parent_id.

### 11.2 Perfil Discursivo (Lexico PT-BR)

| Registro | % da base | Significado |
| :--- | ---: | :--- |
| **neutro** | 59.2% | Sem marcador lexico dominante |
| **escarnio** | 19.5% | Zombaria, desqualificacao por riso |
| **elogio** | 10.1% | Aprovacao do canal ou de terceiro |
| **tecnico** | 10.1% | Argumento verificavel, dados, institucional |
| **indignacao** | 1.0% | Acusacao moral, denuncia |

> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. Nao substitui leitura humana: serve para dimensionar o tom dominante.

### 11.3 Atores Nomeados pelo Publico

| Ator | Mencoes | Curtidas acumuladas |
| :--- | ---: | ---: |
| **Eduardo Bolsonaro** | 7 | 0 |
| **Lula** | 3 | 5 |
| **STF** | 1 | 2 |

> Quem o publico nomeia revela sobre o que ele efetivamente falou — diferente de sobre o que o video falou.

### 11.4 Segunda Tela — Minutos Citados pela Audiencia

**3 citacoes de minutagem** feitas por 2 autores distintos.

| Decil do video | Citacoes |
| :--- | ---: |
| 0–10% | 0 |
| 10–20% | 2 |
| 20–30% | 0 |
| 30–40% | 0 |
| 40–50% | 0 |
| 50–60% | 0 |
| 60–70% | 1 |
| 70–80% | 0 |
| 80–90% | 0 |
| 90–100% | 0 |

| Minuto | Autor | Curtidas | Comentario |
| :---: | :--- | ---: | :--- |
| `02:40` | @EndersupremE | 1 | 2:40  Kobori é tão burro e desonesto, que se tu ler 100 páginas da Ação Humana (que tem mil páginas), o Mises fala do comportamentalismo e concorda que as decisões são de certa maneira, irracional. |
| `02:40` | @EndersupremE | 0 | ​ @Eduardo-e7i6x 2:40, ele fala que o Mises defende o Homo Economicus, sendo que nas primeiras 100 páginas do livro Ação Humana do Mises ele se diz claramente contra essa ideia kkkkkk. Mas continua acreditando nesse enga |
| `09:50` | @economiapolitica7046 | 0 | 9:50 Mas o Hayek é Nobel de economia também ué, e o kobori tira ele pra merda |

### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)

| # | Autor | Curtidas | Comentario |
| ---: | :--- | ---: | :--- |
| 1 | @DrHRomeuPinto | 128 | Cuidado, o Ideias Radicais vai fazer um video resposta muito chateado! Assim que o Paraguai liberar o dinheiro dele do banco Ueno…. |
| 2 | @samueldeandrade7901 | 103 | Kobori é muito lúcido e honesto intelectualmente. |
| 3 | @jonassimas2502 | 72 | Escola Austríaca é o terraplanismo da economia. |
| 4 | @jonassimas2502 | 53 | O Efeito Dunning-Kruger é um viés cognitivo em que pessoas com baixa competência ou conhecimento em uma área específica superestimam excessivamente suas próprias habilidades. |
| 5 | @peixeserra9116 | 27 | ​ @Daniel-hf2er  Falou o cara que acredita na "Praxeologia" do Mises.  O que é Eufemismo pra: "Não preciso estudar, não preciso de conhecimento científico, não preciso de Matemática, se minha intuição de empresário dizer que dá certo, vai dar certo."  Pode agora começar a mandar o ChatGPT escrever um texto enfeitado pra tentar dizer que não é isso. |
| 6 | @aagston2 | 26 | Se um Ancap lê o A Riqueza das Nações vai chamar o Adam Smith de marxista... mesmo tendo nascido 100 anos antes! 😉 |
| 7 | @felipe_eu5162 | 18 | segundo qualquer um que não seja burro, na realidade. |
| 8 | @matheusferreiradasilva2347 | 17 | @bluebird2604  O cara foi preso injustamente e já provou sua inocência, inclusive está processando o Estado por danos morais. Procure ler o processo dele antes de sair falando merda na internet. |
| 9 | @evertondemossoró | 15 | Anarcocapitalismo é a ideologia oficial dos idiotas. Recomendo a todos que façam o teste: mostre as ideias ancaps para qualquer idiota e veja se ele não ficará deslumbrado.  Uso o termo "idiota" não de forma pejorativa, como sinônimo de burro ou estúpido, mas de maneira clássica e precisa. O idiota é aquele indivíduo isolado que está apartado da vida social. O famoso sujeito despolitizado que vive falando coisas como "político só rouba", "política é só ladroagem", "nenhum político presta", etc.… |
| 10 | @italoaraujo1027 | 15 | Pensei em ler só pra ver como funciona a cabeça de um liberal, mas esse corte me desanimou agora kkkkkk |
| 11 | @guilhermedossantos5425 | 15 | Do trabalho, coisa que vocês pouco conhecem e pouco valorizam. |
| 12 | @cancoesdocaos | 14 | MANO! Esse video aparecer justo hoje que fui pesquisar sobre a Escola Austríaca e os Anarco-capitalista. Pra contextualizar, ando pesquisando e estudando economia politica, principalmente aqui do Brasil do Desenvolvimentismo e Social Desenvolvimentista...Já conhecia Marx, Keynes, Kalecki... Mas pra mim, que sou de esquerda radical, Hayek já era difícil engolir, mas MISES FOI INTRAGAVEL. Ele, Nozick, Aryn Hand... Eu preciso QUEBRAR meu preconceito pra ler DE FATO essa galera que me oponho. Mas eu… |
| 13 | @thiagovicente845 | 14 | Seis lições de mises não é um livro, é uma palestra que foi escrita |
| 14 | @Davous_PsVs | 13 | A história recente prova cada vez mais que o keynesianismo é a uma solução razoavel, não essa insanidade cínica liberal |
| 15 | @glaucolied340 | 12 | Os constantinos da vida ... Só falam em Misses... Patetico |
| 16 | @jonassimas2502 | 11 | Enquanto liberais e Socialistas debatiam democracia e bem-estar os facistas voltaram, como negação a ambas. |
| 17 | @alvarosouza5321 | 11 | @lucaspereira4949  Não venha comparar Marx com uma encomenda do mercado financeiro por uma justificativa econômica teológica kkk |
| 18 | @jonassimas2502 | 10 | Eu pensava que a escola austríaca era de hipismo. |
| 19 | @jghamann | 8 | ​ @mafagafosuspeito275  Karina Milei. |
| 20 | @Pedrogog | 8 | Todo economista minimamente sério, seja de direita ou esquerda, não leva Mises a sério. Ele não é utilizado como literatura confiável em nenhum lugar no mundo inteiro, é até ridicularizado. |
| 21 | @glins178 | 8 | A riqueza vem do trabalho ué, falar que o estado não produz riqueza é igual falar que uma empresa não produz riqueza, a frase em si está correta, mas o que acontece é que os trabalhadores dessa empresa, ou os trabalhadores do estado, produzem riqueza |
| 22 | @bluebird2604 | 7 | Esse senhor foi preso por corrupção e você acha que ele está certo?.E óbvio  que,esta mudança  de pensamento é  por motivos estatais. |
| 23 | @otucanal-wv2rt | 6 | Se um lutador de mma é a referência de economia da turma... |
| 24 | @kupopo.ff6 | 6 | ​ @mafagafosuspeito275 Não houve nenhuma comprovação contra o Kobori. Qual a razão de você falar sobre corrupção, então, neste vídeo? |
| 25 | @matheusleal5318 | 6 | ​ @mafagafosuspeito275 ancaps nem na politica estão, ninguem vai colocar os terra planistas no governo jkkkkk |

### 11.6 Faixa Intermediaria (Mediana de Curtidas)

> Comentarios no meio da distribuicao — representam o participante tipico, nao a minoria mais curtida.

| Autor | Curtidas | Comentario |
| :--- | ---: | :--- |
| @luizvarella3563 | 0 | @charleskuramoto  Aplicando parcialmente na Suiça, teve balanço positivo. Na Islandia, muito negativo. Em Botsuana, a miseria extrema foi reduzida e na Somalia foi tragico. O ponto não é esse. |
| @EndersupremE | 0 | ​ @charleskuramoto KKKKKKKKK por que antes do Milei a Argentina era uma Suíça né? Animal |
| @charleskuramoto | 0 | ​ @lucaspereira4949 amigo, a Argentina de hoje está pior do que qdo Milei assumiu. Inflação maquiada com financiamento de recursos do FMI; aumento de +2x do gastos público com programas de auxílio de renda e alimentação; desemprego maior; pobreza maior; dívida explodindo a passos largos. Total desastre! E ainda vem a g… |
| @charleskuramoto | 0 | ​ @luizvarella3563 isso foi lá na década de 70. Suíça quando abandou esse modelo descolou para o estado de bem-estar social a partir da década de 80. 🤷🏻🤷🏻🤷🏻 |
| @luizvarella3563 | 0 | @charleskuramoto  vc só leu a primeira frase né hahaha. Deixa pra lá, nem compensa perder tempo |
| @lucaspereira4949 | 0 | ​ @charleskuramoto  exatamente todos esses dados que vc falou estao melhores. Desonestidade intelectual absurda heim... |
| @charleskuramoto | 0 | ​ @lucaspereira4949 onde você não entendeu que estão maquiados? Fica fácil governar um país por uma planilha como Milei faz 🤷🏻🤷🏻🤷🏻🤷🏻 |
| @charleskuramoto | 0 | ​ @luizvarella3563 Escola austríaca é fairy tale, amigo. Folclore. Historinha pra gado dormir 🤷🏻🤷🏻🤷🏻 |
| @lucaspereira4949 | 0 | ​ @alvarosouza5321  falácia por falácia e ad hominem barato... |
| @alvarosouza5321 | 0 | @lucaspereira4949  Ad hominem? kkk o próprio mises diz que a logica una da ação humana é alicerçada no deísmo, uma teoria teológica kkkk se você tivesse lido você saberia disso kkkk no próprio ação humana ele elucida o que deísmo, inclusive. |
| @veppy67 | 0 | ​ @lucaspereira4949 maluco aplicou falacia no YouTube 🥶🥶🥶 |
| @TommEngelsLatinoamericano | 0 | ​ @lucaspereira4949  marx ñ inventou o comunismo, so comprovando o ponto do kobori 😂 |

### 11.7 Comentarios sem Nenhuma Curtida

| Autor | Comentario |
| :--- | :--- |
| @ivyjmarinho | 😂😂😂😂😂 então moicano e aquele cara...Ulrich..são os últimos "expoentes" da escola austríaca, porque nem os austríacos acreditam mais nesse lero-lero 😂😂😂😂 |
| @renatocoimbra5137 | O prêmio Nobel de 2002 foi dividido com Vernon Smith que testou e comprovou ideias de  F Hayek, da Escola Austríaca, premio Nobel em 1974.  E o Nobel laureou alguns outros economistas que trabalharam com ideias de Friedrich Hayek. Está havendo uma visão que contradiz a Academia de Ciências da Suécia e seu alcance histó… |
| @DiegoAlbuquerque97 | Falou o financista que confunde monetário com fiscal |
| @cariocaemfuria3946 | Terra Plana é mais provável porque o número amostral é 1. Eu só conheço uma terra, mas se existirem outras, pode ser que alguma seja plana. Mas o Mundo tem vários países e eu não conheço nenhum que se desenvolveu sem pesado investimento estatal. |
| @gilbertosouza5884 | Professor Kobori sempre  nota 10 !!! |
| @JoaoPedro-rl5rv | Eu tenho CERTEZA  que o Kobori nao leu ação humana. |
| @joaopaulooliveira7458 | sem propriedade privada dos meios de produção e sem preços livres formados pela oferta e demanda, como o planejador estatal sabe o que produzir, em qual quantidade e qual o custo real de oportunidade dos recursos? Foi exatamente a incapacidade de resolver o cálculo econômico de Mises que levou ao colapso da União Sovié… |
| @gustavobmsouza | Mises pelo menos era economista, esse dai so é marketeiro. |
| @Srcabulozo | Ja é "provado" que é tudo plano, nao so a terra. Pergunta ai para a sua ia "porque o universo é 2d sabor 3d?" |
| @LaoTse-t4f | Kobori já saiu da cadeia?.... |
| @cesardarienzo1080 | Mises é nota de rodapé na HPE. |
| @rbartolamei | Pqp Marx é autor sério?  Kkkkkk |

### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)

| Autor | $H_{char}$ | Curtidas | Comentario |
| :--- | ---: | ---: | :--- |
| @Daniel-hf2er | 4.96 | 0 | ​ @LEARNENGLISHWITHQUIZ-mu1sw  vou contar a piada da "revolução comunista brasileira" |
| @cancoesdocaos | 4.87 | 14 | MANO! Esse video aparecer justo hoje que fui pesquisar sobre a Escola Austríaca e os Anarco-capitalista. Pra contextualizar, ando pesquisando e estudando economia politica, principalmente aqui do Brasil do Desenvolvimentismo e Social Desenvolvimentista...Já conhecia Marx, Keynes, Kalecki... Mas pra mim, que sou de esquerda radical, Hayek já era difícil engolir, mas MISES FOI INTRAGAVEL. Ele, Nozic… |
| @THUNDERVOXX | 4.82 | 0 | @matheusferreiradasilva2347  MULA DA SILVA TAMBÉM É INOCENTE  VCS COMEM BOSTA |
| @EndersupremE | 4.76 | 0 | ​ @TheHalliday123456789 tu não leu 2 parágrafo de Mises. Calado gado |
| @Dualtrônico_001_bitshell_org | 4.67 | 0 | BITSHELL  Uma unidade de referência de valor baseada em produção real    1. Resumo  O BitShell é uma proposta de unidade de referência de valor, supranacional e digital, para ser usada em análises econômicas, balanços empresariais e comparações internacionais.  Não é uma criptomoeda. Não pode ser comprada, vendida ou especulada. Não substitui, nesta fase, nenhuma moeda nacional.  Sua definição é s… |
| @renatocoimbra5137 | 4.66 | 0 | O prêmio Nobel de 2002 foi dividido com Vernon Smith que testou e comprovou ideias de  F Hayek, da Escola Austríaca, premio Nobel em 1974.  E o Nobel laureou alguns outros economistas que trabalharam com ideias de Friedrich Hayek. Está havendo uma visão que contradiz a Academia de Ciências da Suécia e seu alcance histórico e mundial. Verifiquem. |
| @EndersupremE | 4.62 | 0 | ​ @FelipeCohen_bhz li a Ação Humana, e olha que é um livro de 1000 paginas, as 100 primeiras ja desmentem o Kobori |
| @luizvarella3563 | 4.6 | 2 | @charleskuramoto Suíça e Cingapura no estrutural. Reino Unido nos anos 80. EUA início anos 20. Chile em 70/80. Alemanha ocidental no final da década de 40. Não é a solução pra tudo, mas tem coisas que dá pra aproveitar. Só ser honesto consigo mesmo e saber reconhecer o que tem de bom no campo de ideias que vc não acredita |
| @LuizFernandes-j7 | 4.59 | 1 | "A gente"​ não acha isso. No meu caso, o que acho é que esse Kobori quer passar a imagem de uma autoridade que, de fato, ele não tem. O cara fez a afirmação de ter lido todos os livros de Mises, após dizer que esse autor é simplesmente "terra plana" (da Economia); só aí, já é percebível a alta pretensão e a jactância do sujeito, o que justifica tratar tudo o que ele falar a respeito da Escola Aust… |
| @peixeserra9116 | 4.57 | 27 | ​ @Daniel-hf2er  Falou o cara que acredita na "Praxeologia" do Mises.  O que é Eufemismo pra: "Não preciso estudar, não preciso de conhecimento científico, não preciso de Matemática, se minha intuição de empresário dizer que dá certo, vai dar certo."  Pode agora começar a mandar o ChatGPT escrever um texto enfeitado pra tentar dizer que não é isso. |

### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)

> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente para nao transformar emoji em prova de automacao.

| Autor | $H_{char}$ | Texto literal | Classificacao |
| :--- | ---: | :--- | :--- |
| @matheuswesllen5148 | 0.0 | `😂😂😂😂😂😂` | Reacao afetiva |
| @jotazr127 | -0.0 | `kkkkkkkk` | Texto curto |
| @lucaspereira4949 | 0.53 | `Kkkkkkkkķkkkkkkkkkkkkk` | Texto curto |
| @tiagocrbraga | 1.24 | `Moooonnnnnnnn` | Texto curto |
| @RenatoSouza-x1x | 1.46 | `Hahaha` | Texto curto |
| @ricardo_sanmo | 2.38 | `@renananjos8064  kkkkkkkkkkkkkkkkkkkkkk` | Texto curto |
| @matheuswesllen5148 | 2.5 | `Ele n fala😂` | Texto curto |
| @mafagafosuspeito275 | 3.0 | `Obrigado` | Texto curto |
| @EndersupremE | 3.0 | `Você leu?` | Texto curto |
| @diogomaiadesouza | 3.16 | `Pensei a mesma coisa…` | Texto curto |

### 11.10 Contraditorio Interno — Criticas ao Proprio Canal

> Publicar a critica a si mesmo e o que separa auditoria de propaganda. Estes comentarios atacam a conducao do programa, nao o alvo politico do video.

| Autor | Curtidas | Critica |
| :--- | ---: | :--- |
| @nicollasbarbosa6115 | 1 | Entao o comunista tambem é um idiota pq acredita que o governo vai dar tudo de graça ne.  Quem acredita na utopia do comunismo esta no mesma nivel de quem acredita em anarcocapitalismo.  Karl marx errou feio em varias previsões economicas que ele fez, tanto que alguns marxistas como gramnsci e a escola de frankfurt reconheceram isso e decidiram que o comunismo iria vim através da dominação da cult… |
| @LuizFernandes-j7 | 0 | Vamos qualificar esse mini-debate aqui. Primeiramente, o Kobori não precisa aceitar as premissas miseanas, mas também não precisa querer rebaixar tanto a ponto de igualar a elas coisas como terra plana. Em segundo lugar, se ele quer discutir em termos de demarcação do científico, ele precisa ter a sutileza e o senso de proporção devidos, caso contrário ele não saberá a diferença entre ciência, pse… |
| @dani_f_toledo | 0 | Respeito o pensamento de vocês mas não acho o ​Estado o salvador da pátria ainda mais de esquerda e brasileiro. Nosso Estado sufoca o empresário, não é parceiro e facilitador mais atraoalha. Cobra impostos absurdos teremos uma das maiores cargas tributária do mundo e a contrapartida é horrível, segurança horrível, somos ruins na educação basta ver os testes internacionais e o número de analfabetos… |

### 11.11 Mensagens de Perfis Monitorados e Contas da Watchlist

> Rastreamento forense direto: exibe o teor literal das mensagens postadas por contas previamente identificadas no Dossie de Astroturfing / Militancia Coordenada.

| Autor | IMC Score | Grau Certeza | Curtidas | Comentario Literal |
| :--- | :---: | :--- | :---: | :--- |
| **@aureliomoreira3860** | `47.0` | Militância Coordenada | 3 | Será que ele leu mesmo? somente 1 livro do Mises tem 1.000 páginas explicando sobre a praxeologia  eu aposto 1.000 reais com qualquer um aqui que ele não leu porra nenhuma  e mesmo sabendo que o Kobori é um terraplanista hater de Escola Austríaca, tenho certeza que vou ganhar        (Mises no 6 lições explica a importâ… |
| **@aureliomoreira3860** | `47.0` | Militância Coordenada | 0 | @Eduardo-e7i6x  kkkkkk mais um bobo enganado pelos webcomunistas terraplanistas da economia  não faz nem sentido ser hater dos liberais. eles tem uns 30 nobéis de economia  os keynesianos tem algum nobel? |
| **@aureliomoreira3860** | `47.0` | Militância Coordenada | 0 | @Eduardo-e7i6x  ce ta muito perdido, rapaz  sim, Kobori é praticamente um comunista hoje em dia   ele chegou ao ponto de dizer em alguns videos que "a China é uma democracia mais livre do que as democracias ocidentais"   🤣🤣🤣 |
| **@aureliomoreira3860** | `47.0` | Militância Coordenada | 0 | @HelionSaturn vou mandar meu pix pra voce me transferir a grana da aposta |
| **@aureliomoreira3860** | `47.0` | Militância Coordenada | 2 | Isso serve bem pro Kobori |
| **@luizvarella3563** | `15.0` | Militância Coordenada | 6 | Cara eu nem sou fã da escola austríaca , mas teve ganhador de Nobel hehe. Vc fica repetindo as coisas que nem papagaio, só deve se comunicar com sua bolha né ? |
| **@luizvarella3563** | `15.0` | Militância Coordenada | 2 | @charleskuramoto Suíça e Cingapura no estrutural. Reino Unido nos anos 80. EUA início anos 20. Chile em 70/80. Alemanha ocidental no final da década de 40. Não é a solução pra tudo, mas tem coisas que dá pra aproveitar. Só ser honesto consigo mesmo e saber reconhecer o que tem de bom no campo de ideias que vc não acred… |
| **@luizvarella3563** | `15.0` | Militância Coordenada | 0 | @charleskuramoto  Aplicando parcialmente na Suiça, teve balanço positivo. Na Islandia, muito negativo. Em Botsuana, a miseria extrema foi reduzida e na Somalia foi tragico. O ponto não é esse. |
| **@luizvarella3563** | `15.0` | Militância Coordenada | 0 | @charleskuramoto  vc só leu a primeira frase né hahaha. Deixa pra lá, nem compensa perder tempo |
| **@luizvarella3563** | `15.0` | Militância Coordenada | 1 | Lúcido ele pode até ser. Acompanho e gosto dele, mas é completamente vendido. |

### 11.12 Teste de Brigada Temporal

| Parametro | Valor |
| :--- | :--- |
| Aplicavel | NAO |
| Resolucao mediana dos timestamps | 3600 s |
| Minutos distintos observados | 24 |
| Media de mensagens por minuto | 11.96 |
| Picos com Z > 3,0 | 1 |
| Fundamento | resolução de 3600s impede leitura por minuto |

> **Limite declarado:** sem resolucao de segundos nao existe teste de coordenacao temporal. A ausencia de picos nesta base mede a granularidade da fonte, nao a inexistencia de coordenacao.

---

*Base auditada: 287 comentarios. Gerado por `scripts/auditar_publico.py` em 2026-11-13 05:00:58 BRT.*


---

## 9. Catálogo Estruturado de Atores da Audiência

**Base:** 287 comentários · 128 autores únicos · 833 curtidas · **76 raízes e 211 respostas** (taxa de resposta de 73,5%) · janela de 11 a 13/11/2026 (BRT).

| Perfil de Ator | Autor(es) Representativo(s) | Likes | Padrão Discursivo | Leitura de Inteligência |
| :--- | :--- | ---: | :--- | :--- |
| **Exegeta de Mises (núcleo técnico)** | @EndersupremE (28 msgs), @Pedrogog (8), @alvarosouza5321 (11), @renatocoimbra5137 | 1 / 8 / 11 / 0 | *"2:40 Kobori é tão burro e desonesto, que se tu ler 100 páginas da Ação Humana (que tem mil páginas), o Mises fala do comportamentalismo e concorda que as decisões são de certa maneira, irracional."* | **Fenômeno central desta base:** a audiência responde com **exegese textual e timestamp**. @EndersupremE sozinho escreve 28 comentários (9,8% da base) sustentando uma tese verificável sobre o texto de Mises. É contraditório técnico espontâneo, não militância cega |
| **Escarnecedor anti-EA** | @jonassimas2502 (72, 53, 11, 10), @peixeserra9116 (27), @aagston2 (26), @evertondemossoró (15), @otucanal-wv2rt (6) | 72 / 27 / 26 / 15 | *"Escola Austríaca é o terraplanismo da economia."*; *"Falou o cara que acredita na 'Praxeologia' do Mises. O que é Eufemismo pra: 'Não preciso estudar...'"*; *"Se um lutador de mma é a referência de economia da turma..."* | **Núcleo de engajamento**: os 3 comentários mais curtidos deste perfil (72, 53, 27) somam 152 likes. @jonassimas2502 aparece **4 vezes** no top-25 — é o autor mais curtido da base |
| **Ironia política de conjuntura** | @DrHRomeuPinto (128), @jghamann (8) | 128 / 8 | *"Cuidado, o Ideias Radicais vai fazer um video resposta muito chateado! Assim que o Paraguai liberar o dinheiro dele do banco Ueno…."* | **O comentário mais curtido da base (128 = 15,4% dos likes) é uma dupla ironia:** prevê a reação dos canais austríacos **e** amarra o tema ao colapso do Ueno Bank (R215). A base conecta os dois dossiês sozinha |
| **Defensor de Kobori** | @samueldeandrade7901 (103), @matheusferreiradasilva2347 (17), @kupopo.ff6 (6), @gilbertosouza5884 (0) | 103 / 17 / 6 | *"Kobori é muito lúcido e honesto intelectualmente."*; *"O cara foi preso injustamente e já provou sua inocência, inclusive está processando o Estado por danos morais."* | **Segundo comentário mais curtido (103)** é elogio direto. A defesa aciona o **episódio prisional** de Kobori — fato externo ao vídeo, ausente da transcrição |
| **Debatedor do caso argentino** | @charleskuramoto (6 msgs), @lucaspereira4949 (7), @luizvarella3563 (5), @veppy67 (0), @TommEngelsLatinoamericano (0) | 0 | *"a Argentina de hoje está pior do que qdo Milei assumiu. Inflação maquiada com financiamento de recursos do FMI"*; *"nenhuma das melhores economias do mundo adotam essas falácias"* | **A maior thread da base tem 24 respostas** e é sobre o caso argentino — tema **ausente do vídeo**. A audiência desloca o debate para o único teste empírico contemporâneo da EA |
| **Crítico do próprio canal/entrevistado** | @LuizFernandes-j7 (0), @dani_f_toledo (0), @nicollasbarbosa6115 (1) | 0 / 0 / 1 | *"o Kobori não precisa aceitar as premissas miseanas, mas também não precisa querer rebaixar tanto a ponto de igualar a elas coisas como terra plana"*; *"Quem acredita na utopia do comunismo esta no mesmo nivel de quem acredita em anarcocapitalismo"* | **3 comentários críticos detectados** — todos com **zero ou uma curtida**. O contraditório existe, mas **não é recompensado pela audiência**: quem pede qualificação do debate não recebe likes |
| **Reação afetiva pura** | @matheuswesllen5148 (5), @jotazr127 (3), @lucaspereira4949 (3), @ivyjmarinho (0) | 5 / 3 / 3 | *"😂😂😂😂😂😂"*, *"kkkkkkkk"*, *"Kkkkkkkkķkkkkkkkkkkkkk"* | 1 comentário com emoji puro e 4 de reação afetiva. **Não são bots** — são risadas |
| **Ancapi defensivo** | @Daniel-hf2er (8 msgs), @mafagafosuspeito275 (9), @FelipeCohen_bhz (16) | 0 | Defesa da EA e ataque a Kobori: *"Quando você mente, é fácil falar mesmo"*; *"Qual livro vc leu a EA?"* | Os três perfis de maior volume depois de @EndersupremE. **Nenhum deles está no top-25 de curtidas** — o volume não se converteu em adesão |

### 9.1 Leituras transversais

| Indicador | Valor | Interpretação |
| :--- | ---: | :--- |
| Gini das curtidas | **0,8652** | Segunda maior concentração do acervo recente (R214: 0,861; R215: 0,815) |
| Top-5 / Top-10 / Top-10% | 46,0% / 56,9% / **76,7%** | O topo da distribuição captura três quartos do engajamento — base com **poucos vencedores e muitos comentários sem retorno** |
| Comentários com zero curtida | **57,1%** | **A maior proporção do acervo recente.** Mais da metade dos 287 comentários não recebeu um único like |
| Taxa de resposta | **73,5%** (211 respostas / 287) | **A maior do acervo.** O dobro do R215 (31%): esta base **conversa entre si**, não apenas comenta o vídeo |
| Maior thread | **24 respostas** (@EndersupremE × @FelipeCohen_bhz) | A thread mais longa é uma **disputa sobre se Kobori mentiu** — e a raiz é *"não precisa concordar com Mises, só você ler e vai ver que Kobori está mentindo"* |
| Comentários com timestamp | **3 por 2 autores** | Segunda tela **técnica**: os timestamps são usados para **apontar erro na fala** (02:40 duas vezes; 09:50 uma). Uso instrumental, não afetivo |
| Contas da watchlist | **2** (@aureliomoreira3860, @luizvarella3563) | Ambas com **5 mensagens**, single-topic ratio 0,0 e entropia acima de 4,0 — **não apresentam padrão automatizado**. Presença registrada, sem indício de operação |
| Reviravoltas irônicas detectadas | **3** | @raphavieira123 (4 likes) cita a EA e a subverte; @STG113 lembra que Hayek contradisse Mises. Ironia **argumentativa**, não zombaria |
| Views por inscrito | **121,7×** | O canal tem 1.010 inscritos e o vídeo tem 122.892 views: **distribuição algorítmica**, não base própria |

---

## 10. Inclinação Política do Público — Leitura Quali-Quantitativa

| Eixo de Inclinação | Evidência Quantitativa | Interpretação |
| :--- | :--- | :--- |
| **Maioria crítica à Escola Austríaca, mas não monolítica** | Os 3 comentários mais curtidos (128, 103, 72): o 1º é ironia política, o 2º é **elogio a Kobori** e o 3º é a tese "terraplanismo da economia" | **Base dividida:** 103 likes defendem o entrevistado, 72 endossam a desqualificação da EA. Não há consenso — há **disputa real**, o que é raro no acervo |
| **Perfil discursivo** | Neutro 59,2% · **Escárnio 19,5%** · Elogio 10,1% · Técnico 10,1% · Indignação 1,0% | Escárnio alto (19,5%), mas **indignação quase nula (1,0%)**: ninguém está furioso — as pessoas estão **argumentando e rindo** |
| **Densidade técnica real** | 10,1% técnico + **28 mensagens de um único exegeta** + 3 timestamps apontando erro na fala | O percentual de "técnico" subestima o fenômeno: a base tem **um debatedor profissional de fato** sustentando a contradita sobre Mises |
| **Deslocamento para o caso argentino** | Maior thread (24 respostas) sobre Milei; **4 autores** debatendo dados argentinos; tema **ausente do vídeo** | A audiência testa a EA **no único governo que a reivindica**. O corte vira proxy de uma disputa que não está nele |
| **Ancoragem no episódio prisional de Kobori** | 7 menções a Eduardo Bolsonaro; @bluebird2604: *"Esse senhor foi preso por corrupção"*; @matheusferreiradasilva2347 responde que ele *"foi preso injustamente e já provou sua inocência"* | **Fato externo ao vídeo** contamina a recepção nos dois sentidos. A audiência não discute a tese, discute a **autoridade de quem a enuncia** |
| **Contraditório desvalorizado** | 3 comentários que pedem qualificação do debate: **0, 0 e 1 curtida** | **Achado relevante:** o esforço de mediação é o menos recompensado da base. A audiência premia a trincheira, não a ponderação |
| **Zero coordenação detectada** | 0 scripts (283 textos, 0 pares Jaccard ≥ 0,75) · 1 TTP DISARM (`T0019`, 77%) · 2 contas de watchlist sem padrão automatizado | **H3 (CIB) não encontra indício material.** O TTP isolado deriva de 3 perfis com volume alto e entropia normal — indicador fraco, registrado como tal |
| **Veredito de inclinação** | **Audiência de debate ideológico de alta densidade: dividida entre críticos e defensores da EA, com um núcleo técnico que contradita o vídeo na fonte, e um bloco que desloca a disputa para o governo Milei — tudo isso sem coordenação detectável** | Compatível com **disputa orgânica entre campos**. Não extrapolável ao eleitorado: 287 comentários de um corte não medem opinião pública |

> **Limite metodológico declarado:** 287 comentários e 833 curtidas descrevem **esta base**, não a audiência total (122.892 visualizações) nem o eleitorado. A taxa de 57,1% de comentários sem curtida e o Gini de 0,8652 indicam que **poucos comentários concentram a visibilidade** — os percentuais refletem a distribuição de likes, não a de opiniões.
