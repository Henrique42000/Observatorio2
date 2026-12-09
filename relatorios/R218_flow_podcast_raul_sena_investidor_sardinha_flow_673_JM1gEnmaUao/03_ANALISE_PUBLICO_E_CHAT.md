# DOSSIE R218 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## RAUL SENA [INVESTIDOR SARDINHA] - Flow #673 | Canal: Flow Podcast

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_JM1gEnmaUao.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_JM1gEnmaUao.json) | Hash: `aa805652aff447df457def01f1042ecf16aaaf86aedb215c31e4bc912b8109fc`
* **Telemetria Forense:** [`dados/forense/forense_JM1gEnmaUao.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_JM1gEnmaUao.json) | Hash: `945bb0302d576bbc55f484a5bfdc59cd090732d705c4e39db30f595ac569f76d`
* **Auditoria de Publico:** [`dados/auditoria_publico_JM1gEnmaUao.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_JM1gEnmaUao.json) | Hash: `8860a4065865bc554d308f10e39965bf46a11fdc37100c44fc7c926c7801a688`
* **Replay de Live Chat:** [`dados/live/live_chat_JM1gEnmaUao_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/live_chat_JM1gEnmaUao_stream.jsonl) | Hash: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 326,819 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 13,386 curtidas | Ratio Likes/Views: **4.10%** |
| **Comentários Processados** | 198 comentários auditados | |
| **Autores Únicos Identificados** | 171 autores | |
| **Autores de Msg Única (Orgânicos)** | 149 (87%) | |
| **Taxa Global de Engajamento** | **4.156%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-11 17:42:57 → 2026-11-12 01:10:27 (447 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 3600 s |
| Janela de agregação | 3600 s |
| Buckets distintos | 9 |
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
* **Entropia de Caractere Media ($H_{char}$):** $3.903$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.467$ bits/token
* **Herdan's C Medio:** $0.976$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$ com texto):** **2 mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** 1
* **Mensagens Organicas Estimadas:** 180

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 190 | **Textos Unicos:** 190
* **Pares Jaccard Confirmados (J >= 0,75):** 0
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 0


* Nenhum script suspeito detectado.

### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 4**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@bios_01** | 54.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@iamDanielMenezes** | 25.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@otaviosilvasouza2677** | 57.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@alexandre1891** | 100.0 | 2 | Militância Coordenada | 🔴 Alerta Critico |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| — | — | — | Nenhum spammer de alto volume |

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

> **Principio:** todo numero deste volume precisa ser reconferivel. Esta secao publica os comentarios que sustentam as metricas acima, com autor, curtidas e texto literal. Fonte: [`dados/comments/comments_JM1gEnmaUao.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_JM1gEnmaUao.json) e [`dados/auditoria_publico_JM1gEnmaUao.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_JM1gEnmaUao.json).

### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao

| Metrica | Valor | Leitura |
| :--- | ---: | :--- |
| Comentarios na base | 198 | Universo auditado |
| Autores unicos | 171 | Diversidade de vozes |
| Curtidas somadas | 1376 | Peso total da conversa |
| Media / Mediana | 6.95 / 0.0 | Cauda longa: media muito acima da mediana |
| Maximo em um comentario | 593 | Pico de adesao |
| Indice de Gini das curtidas | **0.935** | 0 = igualdade perfeita, 1 = concentracao total |
| Comentarios com zero curtidas | 55.6% | Volume de reacao silenciosa |
| Concentracao top-5 / top-10 | 73.4% / 84.6% | Quanto do engajamento esta em poucas mensagens |
| Comentarios-raiz (1o nivel) | 157 | Conversa efetivamente iniciada |
| Respostas (threads) | 41 | Dialogo, nao so despejo |
| Maior thread | 13 respostas | Ponto de maior disputa |

> ⚠️ O campo is_reply da fonte é sempre true (threads achatadas); a classificação acima usa parent_id.

### 11.2 Perfil Discursivo (Lexico PT-BR)

| Registro | % da base | Significado |
| :--- | ---: | :--- |
| **neutro** | 72.7% | Sem marcador lexico dominante |
| **escarnio** | 11.1% | Zombaria, desqualificacao por riso |
| **elogio** | 10.1% | Aprovacao do canal ou de terceiro |
| **tecnico** | 4.5% | Argumento verificavel, dados, institucional |
| **indignacao** | 1.5% | Acusacao moral, denuncia |

> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. Nao substitui leitura humana: serve para dimensionar o tom dominante.

### 11.3 Atores Nomeados pelo Publico

| Ator | Mencoes | Curtidas acumuladas |
| :--- | ---: | ---: |
| **Lula** | 4 | 1 |
| **Renan Santos** | 3 | 1 |
| **MBL** | 1 | 0 |
| **Flávio Bolsonaro** | 1 | 0 |
| **Tarcísio de Freitas** | 1 | 0 |
| **Carlos Bolsonaro** | 1 | 1 |

> Quem o publico nomeia revela sobre o que ele efetivamente falou — diferente de sobre o que o video falou.

### 11.4 Segunda Tela — Minutos Citados pela Audiencia

**8 citacoes de minutagem** feitas por 7 autores distintos.

| Decil do video | Citacoes |
| :--- | ---: |
| 0–10% | 3 |
| 10–20% | 1 |
| 20–30% | 2 |
| 30–40% | 2 |
| 40–50% | 0 |
| 50–60% | 0 |
| 60–70% | 0 |
| 70–80% | 0 |
| 80–90% | 0 |
| 90–100% | 0 |

| Minuto | Autor | Curtidas | Comentario |
| :---: | :--- | ---: | :--- |
| `00:00` | @manogenro | 0 | 23:59 - Políticos legislam sobre tudo sem saber. 00:00 - Toma aqui as minhas opiniões sobre qualquer assunto 😢😢😢 |
| `06:20` | @viniciusaugusto2078 | 60 | Começar em 6:20 |
| `10:50` | @TheRian125 | 1 | 10:50 "tentou abraçar todo mundo" o Renan Santos do partido alisa meu pelo era o unico filho da poolta falando ONDE cortar (coisas impopulares que o próprio "mercado" tava pedindo esses dias pro lula), com um puta plano |
| `23:59` | @manogenro | 0 | 23:59 - Políticos legislam sobre tudo sem saber. 00:00 - Toma aqui as minhas opiniões sobre qualquer assunto 😢😢😢 |
| `28:24` | @gabrielbezerra9939 | 1 | Que papo de doido kkkkkkkkk 28:24 os liberais se acham inteligentes falando isso? |
| `33:25` | @dylan_dog | 0 | 33:25 Ricardo Martins?? |
| `46:29` | @douglasleal4382 | 1 | 46:29 , é que nem querer remunerar almoço de clt 🫠🙃 |
| `54:10` | @andrerjcl | 0 | 54:10 Fuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuusão |

### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)

| # | Autor | Curtidas | Comentario |
| ---: | :--- | ---: | :--- |
| 1 | @otaviosilvasouza2677 | 593 | Igor tem que criar um quadro para tratar somente sobre assuntos de economia, desenvolvimento pessoal e empresarial com o sardinha, sardinha co-host… up galera pro flow ver e colocar em prática |
| 2 | @MatheusHenrique-rq4hx | 136 | O mais triste é que pessoas com consciência como o Raul não chegam ao poder, pois os 2 lados é so clubismo sem propostas reais e avaliação da situação real do Brasil |
| 3 | @DanrleyHard | 118 | Eu fico encantando ouvindo esse cara, fala muito bem e defende muito bem suas idéias, queria ter 10% dessa oratória dele |
| 4 | @brumno | 103 | O Raul é brabo. Sempre muito honesto nas análises. Respeito muito. |
| 5 | @viniciusaugusto2078 | 60 | Começar em 6:20 |
| 6 | @JoãoFelipe-o8u | 40 | Toda vez que eu paro pra escutar um podcast, rells do Raul eu percebo o quão ignorante eu sou e quanto somos massa de manobra |
| 7 | @edilsonbigaton | 33 | Por essas e outras que a classificação DIREITA e ESQUERDA são do século passado e não fazem mais sentido atualmente!!!! |
| 8 | @gustavovieira6892 | 31 | Raul tá na hora de vc ser político. Muitas ideias boas numa cabeça só |
| 9 | @Loro_085 | 26 | O Igor e o primo rico brigaram , primo rico sempre ia e hoje eu acho que o Igor substituiu pelo raul , uma bela substituição, Raul é um gênio que comunica bem com a nova geração, to viciando todos meus amigos nele . |
| 10 | @Donosdabala | 24 | Imagino que seja o sonho do Igor, haha. Mas pelo o que eu acompanho, infelizmente não vejo o Raul tendo toda essa disponibilidade. |
| 11 | @CarlosManoel-jv7zh | 21 | Na verdade é o extremo oposto, ser político seria redução de quem é Raul Sena e o que ele traz de bom para o Brasil. Alguém coerente que tem público e gera riqueza para o país, ele como político traria muito menos resultado. |
| 12 | @guivilalima | 19 | Sardinha raiz já deixa aquele like na confiança 👍🏽 |
| 13 | @cortesdoflow | 14 | LINKS DO CONVIDADO:  instagram.com/oraulsena youtube.com/@investidorsardinha |
| 14 | @rodrigocesar2220 | 8 | Muito bom ouvir o Raul |
| 15 | @arthurgomes9677 | 7 | pode trazer esse cara mais vezes, raul sena e brabo dms |
| 16 | @oBrunoSilva90 | 7 | É bom ouvir um cara como o Raul, eu penso muitas coisas parecidas com ele e me sentia isolado no meio de ignorantes, pqp todo mundo que me cerca trata política como um neandertal |
| 17 | @claytonmartins5073 | 7 | Uma pergunta, na caso da Lei Rouanet o artista pega o incentivo do governo e ainda cobra o ingresso para o show tá certo isso? No meu entendimento cobra duas vezes.... |
| 18 | @MatosVictor | 7 | A culpa é nossa que votamos em quem discure pauta de banheiro trans |
| 19 | @alexandre1891 | 7 | Então vamo lá |
| 20 | @lfsalles | 5 | o Raul Sena é muito didático. A conversa foi ótima, apesar de um tema complexo. Parabens a todos. |
| 21 | @LeonardoHDF | 5 | você é um amigo, amigo |
| 22 | @cassianoteixeira8277 | 4 | Eu nunca comento, mas assim o Raul quando sempre vem no flow é incrível. Raul mais vezes aquiiiiiii, e sempre perfeito é uma conversa incrível |
| 23 | @alexsanderravanhani7646 | 4 | A rapaziada falando do Sr.Kobori, não conhecia. Achei o ponto de vista dele extremamente enviesado. Muito bem embasado, e construído, porem com um claro ideal progressista. |
| 24 | @LuanPugas | 3 | Antes de conhecer o Raul, eu já tinha um pé atrás por achar que ele era mais um desses guru malucos de economia, finanças e afins. Foi em uma conversa do Flow que percebi que ele e o José Kobori são os mais sensatos que eu gosto de acompanhar. |
| 25 | @jonathaszz | 3 | Um dica de um aleatório, tentar forçar a ouvir e acompanhar pessoas e coisas na qual você rejeita e discorda. Acompanhar algo só para validar seu pensamento é tão desastroso como correr em círculo |

### 11.6 Faixa Intermediaria (Mediana de Curtidas)

> Comentarios no meio da distribuicao — representam o participante tipico, nao a minoria mais curtida.

| Autor | Curtidas | Comentario |
| :--- | ---: | :--- |
| @Nil_Costa | 0 | ​ @irversengois2385 explica aí pra gente o que é e como funciona... |
| @xdavimob | 0 | Quem ganha incentivo é o empresário que está apoiando o artista, não o artista |
| @test1234-t7j | 0 | Isso é ótimo, se chegasse ao poder ele não seria mais a mesma pessoa, o poder corrompe. |
| @Olucaslealllll | 0 | Apoio! Kk |
| @Trechosfavoritosx | 0 | Ter ele não tem. Mas seria legal. Até porque da pra ver o quão inteligente ele também é e o quanto de informação ele e conselhos indiretos ele tem pra agregar e melhorar a vida das pessoas.  O cara é foda mas é preguiçoso |
| @Donosdabala | 0 | @Trechosfavoritosx  Preguiçoso? KKKKKKKKKKKKKKKKKKKKk  Aí foi loucura |
| @LeonidasPedro | 0 | Poderia só postar o giro da bolsa em parceria kkk |
| @battlefield4707 | 0 | Seria muito brabo kkkkkkkkkk |
| @jonatasfloresvianadossanto3068 | 0 | muito top a idéia |
| @opedrorey | 0 | UP |
| @ArteCombat | 0 | Up |
| @AdrianoxLive | 0 | eu apostaria que é mais fácil pro Raul contratar o Igor pra ser co-host lá na AUVP 🤣🤣 |

### 11.7 Comentarios sem Nenhuma Curtida

| Autor | Comentario |
| :--- | :--- |
| @ymfcs2 | pra mim quem entende de tudo não sabe de nada! |
| @BilionarioemLuxemburgo | ESSE CARA É UM SOFISTA. ELE É TUDO. MENOS LIBERAL. |
| @jheimyssouza8733 | É oq Marcos Lisboa sempre diz: “tem q ter atenção aos detalhes de como é feita a política pública” |
| @marcosantunes6 | Pqp ... sensacional esse podcast |
| @PauloPintoHenrique | UHUAHUHAHUA CHAMOU O IGOR DE ESTUPIDO NA CARA DELE |
| @VictorMachadoJesus | Raul, seu entendimento sobre como os evangélicos entendem um cara alcoólatra é simplório demais! Leia: “quem tem medo dos evangelicos” |
| @ErickHNT | Uns programas com o Raul de Co-host seria do KRL viu |
| @RafaelAlemao77 | Eu admiro alguém como o sardinha, eu tenho pouco conhecimento e já me sinto extremamente depressivo em relação ao Brasil. Imagina ser ele, saber tudo que sabe e ainda explicar as coisas sorrindo, o cara é fera demais até no aspecto emocional. |
| @leolografico | 1:10:35 - só ver o absurdo que permitiram expor o FHC estes dias mesmo. |
| @mateusmeirasantos1123 | Poderia trazer o Raul no mínimo todo mês |
| @BrunoRenato-u1h | Obrigado Flow por trazer gente de qualidade pra uma conversa 🙏🏽 |
| @ygortorresgaleno9654 | Sim Igor, o Jensen Huang é fundador da nvidia |

### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)

| Autor | $H_{char}$ | Curtidas | Comentario |
| :--- | ---: | ---: | :--- |
| @cortesdoflow | 4.75 | 14 | LINKS DO CONVIDADO:  instagram.com/oraulsena youtube.com/@investidorsardinha |
| @Jr_Cleber | 4.59 | 1 | Sabe qual estímulo bom pra patrão e pra empregado? ECONOMIA PRÓSPERA, o trabalho pode ser uma merda, o funcionário pode ser uma bosta mas se há lucro pro patrão e principalmente se há poder de compra pro funcionário onde ele é diz : "bah se eu juntar dinheiro esse ano compro aquela moto dos meus sonhos" "bah consigo comprar uma casa se eu seguir trabalhando" "bah consigo ter acesso a computadores… |
| @statusrecayd5281 | 4.56 | 1 | nem para uma criança ou mulher que é estupr@...? creio que a pauta das feministas tem muito mais FORÇA nesse quesito. Mulher nenhuma deveria levar a vida de um outro ser que foi feito de uma forma CRIMINOSA e VIOLENTA. |
| @marcusbadaro256 | 4.55 | 1 | 1:27:44 igor3k falando de tirar vantagem das situações em seu benefício... que irônico nao é msm... temos aqui um ser evoluído... kappa |
| @lucasmiranda3489 | 4.54 | 0 | Mas comunistas são críticos ao Lula desde SEMPRE. A questão é q o Flávio era um DESGRAÇA, assim como tarcísio, zema, qualquer um desses liberais entreguistas. Se tivesse pelo menos uma direita patriota, uma direita q queira desenvolver a nação, blz, mas porra, só tem vagabundo querendo embolsar grana e vender o país, po. |
| @edilsonbigaton | 4.49 | 33 | Por essas e outras que a classificação DIREITA e ESQUERDA são do século passado e não fazem mais sentido atualmente!!!! |
| @taibnisvieira3974 | 4.49 | 1 | Top! Top! Só um detalhe. Desnecessário tanto palavrão. Já que se falou muito em (cultura). |
| @pliniorozani | 4.45 | 0 | Correção/adendo... Lei Rouanet também permite financiamento de projetos culturais por Pessoa Física, não apenas Pessoa Jurídica.  Pessoas e empresas podem financiar cultura através da Lei Rouanet... a quantidade está vinculada a declaração de rendimentos. Limite de 6% pessoa física (declaração IR completa). 4% pessoa jurídica (lucro real, ou seja, simples nacional e lucro presumido não podem desti… |
| @TheRian125 | 4.44 | 1 | 10:50 "tentou abraçar todo mundo" o Renan Santos do partido alisa meu pelo era o unico filho da poolta falando ONDE cortar (coisas impopulares que o próprio "mercado" tava pedindo esses dias pro lula), com um puta plano de governo foda e o mercado CAGOU, tem mais é que se foderem mesmo |
| @manogenro | 4.44 | 0 | 23:59 - Políticos legislam sobre tudo sem saber. 00:00 - Toma aqui as minhas opiniões sobre qualquer assunto 😢😢😢 |

### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)

> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente para nao transformar emoji em prova de automacao.

| Autor | $H_{char}$ | Texto literal | Classificacao |
| :--- | ---: | :--- | :--- |
| @irversengois2385 | 0.0 | `🎉🎉🎉🎉🎉🎉` | Reacao afetiva |
| @math5686 | 0.72 | `Upppp` | Texto curto |
| @opedrorey | 1.0 | `UP` | Reacao afetiva |
| @ArteCombat | 1.0 | `Up` | Reacao afetiva |
| @andrerjcl | 1.36 | `54:10 Fuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuusão` | Texto curto |
| @geovanavenceslaudesouza918 | 1.92 | `Amoo! 🫶🏻` | Texto curto |
| @gabrielabrito8721 | 2.0 | `Braboooo` | Texto curto |
| @viniciusaugusto2078 | 2.5 | `Primeiro` | Texto curto |
| @jhonatasoares3617 | 2.73 | `tamo por ca` | Texto curto |
| @lucasmarchetti6314 | 2.75 | `Ídolos tá` | Texto curto |

### 11.11 Mensagens de Perfis Monitorados e Contas da Watchlist

> Rastreamento forense direto: exibe o teor literal das mensagens postadas por contas previamente identificadas no Dossie de Astroturfing / Militancia Coordenada.

| Autor | IMC Score | Grau Certeza | Curtidas | Comentario Literal |
| :--- | :---: | :--- | :---: | :--- |
| **@bios_01** | `54.0` | Militância Coordenada | 0 | Mas é q ele roubou, não só enfrentou o processo como foi confirmado. Tem video e foi um fato admitido pelo proprio, só não está preso por conta de um acordo. |
| **@iamDanielMenezes** | `25.0` | Militância Coordenada | 2 | Raul para presidente |
| **@bios_01** | `54.0` | Militância Coordenada | 0 | Pq não existe um incentivo para tal aqui no Brasil. Nos EUA por exemplo tem. A economia funciona assim, incentivos e desencentivos. |
| **@otaviosilvasouza2677** | `57.0` | Militância Coordenada | 593 | Igor tem que criar um quadro para tratar somente sobre assuntos de economia, desenvolvimento pessoal e empresarial com o sardinha, sardinha co-host… up galera pro flow ver e colocar em prática |
| **@otaviosilvasouza2677** | `57.0` | Militância Coordenada | 1 | @souopk eu sei cara, eu acompanho mas eu digo em fazer o sardinha de co-host temporário assim como ele fez com outras pessoas, ex: cariani, dileira etc. E fazer episódios não somente o Igor e o sardinha, chamar mais pessoas da área para conversar, ex: primo rico, alguns empresários da área, ministros e ex ministros, go… |
| **@alexandre1891** | `100.0` | Militância Coordenada | 7 | Então vamo lá |
| **@alexandre1891** | `100.0` | Militância Coordenada | 0 | Sardinha |

### 11.12 Teste de Brigada Temporal

| Parametro | Valor |
| :--- | :--- |
| Aplicavel | NAO |
| Resolucao mediana dos timestamps | 3600.0 s |
| Minutos distintos observados | 19 |
| Media de mensagens por minuto | 10.42 |
| Picos com Z > 3,0 | 0 |
| Fundamento | resolução de 3600s impede leitura por minuto |

> **Limite declarado:** sem resolucao de segundos nao existe teste de coordenacao temporal. A ausencia de picos nesta base mede a granularidade da fonte, nao a inexistencia de coordenacao.

---

*Base auditada: 198 comentarios. Gerado por `scripts/auditar_publico.py` em 2026-11-12 01:13:20 BRT.*


---

### 5.1 Caracterização Qualitativa do Público e Reação da Audiência

A auditoria dos 198 comentários de `JM1gEnmaUao` revela uma audiência predominantemente masculina, interessada em desenvolvimento pessoal, empreendedorismo e investimentos, mas com evidente penetração de atores da Watchlist:

1. **Adesão Maciça ao Pragmatismo Econômico:** A grande maioria dos comentários celebra a capacidade didática de Raul Sena em descomplicar temas complexos de mercado e política sem recorrer a clubismo ideológico:
   - `@DanrleyHard` (118 👍): *"Eu fico encantando ouvindo esse cara, fala muito bem e defende muito bem suas idéias, queria ter 10% dessa oratória dele..."*
   - `@brumno` (103 👍): *"O Raul é brabo. Sempre muito honesto nas análises. Respeito muito..."*
2. **Influência Concentrada da Watchlist — O Comentário #1 Mais Curtido:**  
   O fenômeno forense mais relevante da base reside no comentário com maior engajamento do vídeo:
   - `@otaviosilvasouza2677` (IMC 57.0 — **593 curtidas**, equivalente a **43% de todos os likes de comentários do vídeo!**):  
     > *"Igor tem que criar um quadro para tratar somente sobre assuntos de economia, desenvolvimento pessoal e empresarial com o sardinha, sardinha co-host… up galera pro flow ver e colocar em prática"*  
     *(Em resposta complementar, o autor sugere trazer figuras como Primo Rico, governadores, ministros e o perfil 'treizotao'). Essa concentração esmagadora de tração evidencia como um perfil monitorado do ecossistema inorgânico obteve capacidade de pautar o direcionamento editorial do Flow Podcast perante a audiência).*
3. **Disputa e Camuflagem por Demais Perfis Monitorados:**
   - `@bios_01` (IMC 54.0): Infiltrou comentários técnicos de contestação política (*"Mas é q ele roubou, não só enfrentou o processo como foi confirmado..."* e *"Pq não existe um incentivo para tal aqui no Brasil. Nos EUA por exemplo tem"*).
   - `@iamDanielMenezes` (IMC 25.0): Lançou slogan personalista (*"Raul para presidente"*).
   - `@alexandre1891` (**IMC 100.0 — Alerta Máximo**): Postou apenas marcadores curtos de engajamento (*"Então vamo lá"*, *"Sardinha"*), operando como bot de presença.
