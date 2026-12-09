# DOSSIE R225 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## Malévola Alves- VS 20 HATERS - (RedCast ) #debate #viral #viralvideo  | Canal: Malévola Alves 

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_AvVuOqtYUHo.json`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/comments/comments_AvVuOqtYUHo.json) | Hash: `cf66ca69bd76b0b81fc0576c51694c1f8228ec56c5196944631a12123e49f428`
* **Telemetria Forense:** [`dados/forense/forense_AvVuOqtYUHo.json`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/forense/forense_AvVuOqtYUHo.json) | Hash: `e3bcfb106edf09809b458a7e8c195420431b52865ac17a3f82edcbaa1b4a8b53`
* **Auditoria de Publico:** [`dados/auditoria_publico_AvVuOqtYUHo.json`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/auditoria_publico_AvVuOqtYUHo.json) | Hash: `d8f1e9f39b3ada4d473741a74c71590a4082763521a74fde09777748ef6e0f3e`
* **Replay de Live Chat:** [`dados/live/live_chat_AvVuOqtYUHo_stream.jsonl`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/live/live_chat_AvVuOqtYUHo_stream.jsonl) | Hash: `5ce7f285f8e4ebecc71e1afe448cd4d03613517cc7c31dcdbdcd0496761fc9cb`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 479,950 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 6,259 curtidas | Ratio Likes/Views: **1.30%** |
| **Comentários Processados** | 569 comentários auditados | |
| **Autores Únicos Identificados** | 462 autores | |
| **Autores de Msg Única (Orgânicos)** | 398 (86%) | |
| **Taxa Global de Engajamento** | **1.423%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-12-05 11:41:12 → 2026-12-08 23:31:42 (5030 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 86400 s |
| Janela de agregação | 86400 s |
| Buckets distintos | 5 |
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
* **Entropia de Caractere Media ($H_{char}$):** $3.689$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.164$ bits/token
* **Herdan's C Medio:** $0.98$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$ com texto):** **14 mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** 6
* **Mensagens Organicas Estimadas:** 456

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 533 | **Textos Unicos:** 532
* **Pares Jaccard Confirmados (J >= 0,75):** 1
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 2


**Scripts Suspeitos:**
| Script | Ocorr. | Autores |
| :--- | :---: | :---: |
| *"AI MEU MEGAFONE!!!!!!!!!!!!!!!!!!!!!!!!!!!!!..."* | 2x | 2 autores |
| *"Malevola arrasou..."* | 2x | 2 autores |


### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 0**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| — | — | — | — | Nenhuma conta da Watchlist detectada |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@leilacristinadasilva2185` | 5 | 4.098 | 0% |
| `@SaraSilva-s1z` | 5 | 4.306 | 0% |
| `@fox305-t8t` | 5 | 4.109 | 20% |
| `@TudodemimRpIp` | 5 | 4.229 | 0% |
| `@lis_adm9321` | 5 | 4.006 | 20% |
| `@leobrasilianer` | 5 | 3.737 | 20% |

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

> **Principio:** todo numero deste volume precisa ser reconferivel. Esta secao publica os comentarios que sustentam as metricas acima, com autor, curtidas e texto literal. Fonte: [`dados/comments/comments_AvVuOqtYUHo.json`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/comments/comments_AvVuOqtYUHo.json) e [`dados/auditoria_publico_AvVuOqtYUHo.json`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/auditoria_publico_AvVuOqtYUHo.json).

### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao

| Metrica | Valor | Leitura |
| :--- | ---: | :--- |
| Comentarios na base | 569 | Universo auditado |
| Autores unicos | 463 | Diversidade de vozes |
| Curtidas somadas | 4243 | Peso total da conversa |
| Media / Mediana | 7.46 / 0 | Cauda longa: media muito acima da mediana |
| Maximo em um comentario | 538 | Pico de adesao |
| Indice de Gini das curtidas | **0.9397** | 0 = igualdade perfeita, 1 = concentracao total |
| Comentarios com zero curtidas | 64.1% | Volume de reacao silenciosa |
| Concentracao top-5 / top-10 | 41.7% / 59.6% | Quanto do engajamento esta em poucas mensagens |
| Comentarios-raiz (1o nivel) | 473 | Conversa efetivamente iniciada |
| Respostas (threads) | 96 | Dialogo, nao so despejo |
| Maior thread | 9 respostas | Ponto de maior disputa |

> ⚠️ O campo is_reply da fonte é sempre true (threads achatadas); a classificação acima usa parent_id.

### 11.2 Perfil Discursivo (Lexico PT-BR)

| Registro | % da base | Significado |
| :--- | ---: | :--- |
| **neutro** | 65.4% | Sem marcador lexico dominante |
| **escarnio** | 21.6% | Zombaria, desqualificacao por riso |
| **elogio** | 8.6% | Aprovacao do canal ou de terceiro |
| **indignacao** | 3.5% | Acusacao moral, denuncia |
| **tecnico** | 0.9% | Argumento verificavel, dados, institucional |

> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. Nao substitui leitura humana: serve para dimensionar o tom dominante.

### 11.3 Atores Nomeados pelo Publico

| Ator | Mencoes | Curtidas acumuladas |
| :--- | ---: | ---: |
| **Lula** | 4 | 122 |
| **Jair Bolsonaro** | 1 | 7 |

> Quem o publico nomeia revela sobre o que ele efetivamente falou — diferente de sobre o que o video falou.

### 11.4 Segunda Tela — Minutos Citados pela Audiencia

**43 citacoes de minutagem** feitas por 30 autores distintos.

| Decil do video | Citacoes |
| :--- | ---: |
| 0–10% | 4 |
| 10–20% | 4 |
| 20–30% | 6 |
| 30–40% | 7 |
| 40–50% | 4 |
| 50–60% | 3 |
| 60–70% | 4 |
| 70–80% | 2 |
| 80–90% | 0 |
| 90–100% | 9 |

| Minuto | Autor | Curtidas | Comentario |
| :---: | :--- | ---: | :--- |
| `03:02` | @lauramouracl | 0 | 3:02 quando essas bi vão entender que ser gay não te dá direito de gritar e desrespeitar uma mulher, independente dos erros dela? |
| `03:28` | @Hevi_jin | 3 | 3:28 ele se passando |
| `03:58` | @s4ntana_sz | 0 | 3:58 pq esses bandos parvo tá fazer o L oque  tem haver com o Egito |
| `04:15` | @EsthereDavi-e1r | 3 | MDS SIM na parte 4:15 me deu dor física |
| `05:28` | @fox305-t8t | 2 | 5:28 PQP mano os caras não conseguem falar com ela sem ser transfobicos, o cara estava até indo bem, mais aqui perdeu o argumento.Critiquem o caráter/personalidade dela, mas NÃO SEJAM TRANSFOBICOS |
| `05:33` | @EsthereDavi-e1r | 0 | 5:33 ele foi transfóbico |
| `05:52` | @icic5831 | 0 | 5:52 a poc se passando |
| `06:44` | @edilsompedro7391 | 0 | gente em 6:44 quando o menino pede desculpa pra ela e faz esse discurso de respeito os outros levantam logo a mão pra expulsar ele pq só foram ai pra tentar humilhar ela,  e esse muleque de 17 anos capacho da Nicole Ferr |
| `11:10` | @Hevi_jin | 5 | 11:10 Todos os argumentos são referidos do acontecimento no Egito |
| `11:38` | @Terry-ht17 | 0 | 11:38 aquele cara que humilhou o bruxo 19:37 e o Kayque |
| `12:52` | @gabrielgoncalves5051 | 0 | Não suporto a malevola, mas a maioria desses participantes foram argumentar sem argumentos  NENHUM, quem tava sendo respeitoso e não tava caindo na pilha dela, eles tiravam, aí quem fala bosta como aquele magrinho eles d |
| `12:57` | @DanielBroonks | 0 | 12:57 o cara acabou com ela 😂😂 Ele perguntando oq ela tem e ela saindo do assunto |
| `12:57` | @Michael-l9l5t | 0 | 12:57 esse cara só tá ai pra fazer corte, todo debate que ele participa ele faz a mesma pergunta "No final vc vai pra onde?" |
| `13:23` | @kenzfj | 0 | 13:23 um homem incapaz de respeitar o próprio debate |
| `13:30` | @segueodom | 0 | A gay dos 13:30 eu to morto de vergonha alheia |
| `15:30` | @Açuk-f1t | 0 | 15:30  KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK |
| `15:30` | @DanielBroonks | 0 | 15:30 a mulher fez ela calar a boca 😂😂 |
| `15:37` | @kenzfj | 7 | 15:37 , achei bem coerente a fala dela e ela ainda manteve o respeito |
| `16:06` | @fox305-t8t | 0 | 16:06  Dois idiotas 🙄 |
| `16:16` | @gabrielgoncalves5051 | 0 | No minuto 16:16 o cara falou “olha o Paulão” que cara asqueroso 🤮 🤢 |
| `16:33` | @Rafahgmsxaaa | 0 | 16:33 o cara que pediu respeito depois chamou ela de homem e levou na testa kkkkkkkkk |
| `19:37` | @Terry-ht17 | 0 | 11:38 aquele cara que humilhou o bruxo 19:37 e o Kayque |
| `19:45` | @lobosolitario33444 | 2 | 19:45 e porque a sociedade e misandrica odeia homens não importa se e gay heterossexual trans negro o tratamento e o mesmo . 80% dos swicidios são de homens a maioria de quem perde a vida em situações de violência ou tra |
| `19:56` | @fox305-t8t | 0 | 19:56 MDS NÃO E POSSÍVEL, olha o argumento da LENDA, o vídeo e sobre que a Malévola, o tema é os acontecimentos do Egito, e olha o que o cara mete no meio |
| `21:27` | @s4ntana_sz | 0 | 21:27 menino tem 17 anos lóbulo pré frontal nem tá completo ainda faz sentido |

### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)

| # | Autor | Curtidas | Comentario |
| ---: | :--- | ---: | :--- |
| 1 | @DouglasMoura-k6n | 538 | Eu não gosto dela, mas esses participantes aí tudo sem argumentos um pior que o outro, o ser humano sabe das suas atitudes e suas escolhas.. deixa elas com as coisinhas delah. |
| 2 | @regiscampos344 | 449 | Essa primeira gay  insurportável, não sabe conversar. E queria dar close pra cima da malevola e ela ainda teve paciência pra conversar com esse gay insuportável |
| 3 | @Pablo_miguel717 | 295 | Depois ele foi falar que foi tentativa de assassinato KKKKKKK, te amo malevola |
| 4 | @EvertonSouza-f6s | 268 | Mano, vivo numa vida de odiar e amar a malevola kkkkkkkk |
| 5 | @jairfilho5764 | 220 | Velho, A Malévola arrasou com eles |
| 6 | @Black-niiiiiiiiii | 216 | Ninguém seguiu o tema, só queriam encontrar uma brecha pra ofender a malevola, e claramente da pra ver a intenção da menina falando da altura da voz dela! |
| 7 | @JPGRogers | 164 | olha, a Malévola ainda aguentou muito e foi simpática. |
| 8 | @AliceOln-x1e | 142 | Ismeiow corre aqui rapidinho |
| 9 | @euweslei | 125 | Não sou fã da Malévola, porém, convenhamos: a maioria tiveram atitudes transfóbicas. Não estavam interessados em promover um debate ou trocar ideias, mas sim em ofender, desrespeitar e cometer crimes. |
| 10 | @juh-t6y2p | 113 | Esse menino n aceita até hj q o Lula ganho pelo amor |
| 11 | @yyygo | 105 | ela chamando eles de best KKKKKKKKKKKKKKKK |
| 12 | @Yuri_Stay_minnie | 102 | Eu não apoio agressão, mas dessa vez... achei bem feito - ''Olha oque essa criminosa fez'' - Diz ele cometendo literalmente um crime, engraçado, que só foi ele apanhar que logo ele chamou ela do jeito certo, né |
| 13 | @YuriySla | 93 | MDS, SIM. Se não fosse os erros da malévola, ela seria tãoooo queen |
| 14 | @AnaSky-oi | 90 | depois que a diva bateu nele ele aprendeu a falar o pronome dela certinho |
| 15 | @erickjens7378 | 82 | A primeira gay é insuportável 😅 |
| 16 | @JoãoBrito-i8c | 80 | Meus Deus essa primeira yag é insuportável |
| 17 | @ninazrs | 68 | isso não é debate nenhum! tudo com argumentos preconceitosos e criminosos. um absurdo |
| 18 | @madstarlive | 53 | Um monte de yag pão com ovo desempregado, que saiu de casa em troca de um lanche de pão com mortadela kkkkk, tem que levar tapa na cara mesmo, megafone etc |
| 19 | @DanRodriguesDJ | 48 | o barraco rolando e todo mundo pegando os celulares para fazerem seus conteúdos 😂 |
| 20 | @lelismarcus | 46 | A Malévola é um péssimo exemplo de comportamento, mas a maioria desses debatedores se mostrou ainda pior. |
| 21 | @Lebelledejour | 40 | A moça veio tao preparada pro debate que falou que malevola devia desculpas aos homossexuais sendo as duas falando sobre transexualidade kk gente que mico. |
| 22 | @eueueue5555 | 34 | Ela bateu ne um homem, imagine o q  ela nao faria no banheiro feminino com uma mulher q se sentisse incomoda com a presença dela. |
| 23 | @salim_bebê | 31 | Gente A Malévola Arrasou, Parabéns diva! 🙏🙏 😅 |
| 24 | @sandyfarrell2124 | 31 | A Malévola deu o nome e o sobrenome arrasou do começo ao fim... |
| 25 | @limeiraleonardo | 30 | o cara com uma camiseta de barbearia, sem saber falar certo, questionando o que a Ma tem KAKAKAKAK |

### 11.6 Faixa Intermediaria (Mediana de Curtidas)

> Comentarios no meio da distribuicao — representam o participante tipico, nao a minoria mais curtida.

| Autor | Curtidas | Comentario |
| :--- | ---: | :--- |
| @GiovanaNobrepadella | 0 | Mn aquele homem que começou a falar de para onde que ela ia aquele de camiseta preta sabe, toda vez que ele participa de um desse ele fala sobre céu e inferno ea  Malévola lacrou muito divou muito por que toda pauta ele fala a mesma coisa. |
| @icic5831 | 0 | 5:52 a poc se passando |
| @naoki5532 | 0 | Por mais que a Malévola seja péssima na maior parte do tempo, esses participantes são energúmenos o suficiente para não conseguirem dialogar sem ser transfobicos |
| @gabriegrande | 0 | Eu gosto da malévola |
| @infinitycastle2275 | 0 | Nem respeitar as regras do "jogo" eles respeitam. As pessoas levantavam as mãos e eles continuavam falando. Malévola foi paciente ainda. |
| @BeaSnicket | 0 | DIVA FOI GRANDONAAA CARALHOOO |
| @elia28sss | 0 | Genteeee |
| @Payradefatima | 0 | que bom que n teve corte com esse careca alto que eu n sei o nome. o do final do video |
| @CaultomAlves-m8m | 0 | essa gay no comeco? Kkkkkkkkk |
| @sizukuloves | 0 | Bom, ela só falou coisas consideradas homofobicas pq foram transfobicos primeiro, e se fala oque quer, ouve oque não quer. ​ @SaraSilva-s1z |
| @Liieell | 0 | Como eu amo a malevola cara kkkkkkkk |
| @obe.oberdan | 0 | Benévola |

### 11.7 Comentarios sem Nenhuma Curtida

| Autor | Comentario |
| :--- | :--- |
| @CeciliaAlves-s5u6k | ❤ malévola lacrou. |
| @RuteMedeiros-p5z | kkkkkkkkk,esses comentários são uma vergonha igual essa malevola ai 😂 |
| @susulealll | Malevola tem que ser presa no minímo. |
| @Kauaris2.0 | O tanto de m3rda que ela fez e ainda passam a mão na cabeça dela ;-; |
| @LyedsonMonteiro | ela é o cão KKKKKKKKKK |
| @susulealll | Possível agressão? Brincadeira né?! |
| @nacifyfaria | Malévola maravilhosa ❤ |
| @claudiasousa365 | Se agredir vai tomar |
| @suelensilva8169 | Amei o video |
| @claudiabasto189 | 😂😂 |
| @naomisadick7020 | A primeira gay além de micosa,foi misógino,baixo ofendendo ela de Cachorra, além de insuportável |
| @zayracaja7514 | Preciso do Ismael para fazer a pauta |

### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)

| Autor | $H_{char}$ | Curtidas | Comentario |
| :--- | ---: | ---: | :--- |
| @LuiseMerlino | 5.09 | 0 | SOLICITO POR MEIO DESTE QUE O PROXIMO DEBATE SEJA MALEVOLA X 20 TRANS HATERS. Esse negocio dela de "voce não tem lugar de fala" é RIDICULO tendo em vista que isso é um DEBATE e todos tem o direito de expressar suas opiniões. Obrigada! |
| @fox305-t8t | 4.78 | 2 | 5:28 PQP mano os caras não conseguem falar com ela sem ser transfobicos, o cara estava até indo bem, mais aqui perdeu o argumento.Critiquem o caráter/personalidade dela, mas NÃO SEJAM TRANSFOBICOS |
| @fox305-t8t | 4.69 | 0 | 19:56 MDS NÃO E POSSÍVEL, olha o argumento da LENDA, o vídeo e sobre que a Malévola, o tema é os acontecimentos do Egito, e olha o que o cara mete no meio |
| @Suaristic_boy | 4.65 | 0 | VOCÊ FOI INCRÍVEL!!!! TE AMO MALÉVOLAAAAAA!! Não abaixa cabeça pra transfóbico não |
| @icic5831 | 4.62 | 0 | 26:45 transfobica: "é que sua voz é mais alta"- a gente, sabe, gata...o que voce quis dizer ;-) |
| @Mallu_Jolie | 4.6 | 0 | A formulação juridicamente mais correta e contundente é afirmar que a identidade de  *SER UMA MULHER TRANS NO EGITO NÃO É, POR SI SÓ, UM CRIME!*  Sou uma mulher trans e afirmo aquilo que está fundamentado na realidade jurídica: a legislação egípcia não criminaliza expressamente a identidade de gênero trans.  Quem está dizendo isso não sou eu. São os próprios estudos jurídicos e organizações intern… |
| @SaraSilva-s1z | 4.56 | 0 | Coisa que a própria malevola faz né , CRIMES atrás de CRIMES , incluindo desrespeitar a cultura RÍGIDA que se tem no Egito, claramente acho que não tem nada a ver com ser trans ou não até pq se eu que sou mulher chegar no Egito e meter as mamas de fora também seria presa, pra ela dizer que é transfobia é tudo mais fácil né ? Engraçado que a própria ama cometer crimes, ridícula 😂 |
| @Valdinei_ | 4.52 | 0 | ​ @mwg_snts_2011 Amigo?, dês de o primeiro participante ouve agressão kkkkk |
| @gabrielgoncalves5051 | 4.52 | 0 | Não suporto a malevola, mas a maioria desses participantes foram argumentar sem argumentos  NENHUM, quem tava sendo respeitoso e não tava caindo na pilha dela, eles tiravam, aí quem fala bosta como aquele magrinho eles deixavam?… ou seja foram só pra tacar o pau nela mesmo não foram pra defender nada… e outra o cara que falou com ela no minuto 12:52 FUGIU TOTALMENTE DO TEMA, e absolutamente ningué… |
| @niraaraujo7437 | 4.51 | 0 | Toda ação,tem uma reação, em vários momentos foram homofóbicos com ela…o cara é agressivo bate na mesa e espera o quê de alguém que vive o tempo todo INFELIZMENTE,se defendendo,tendo que se defender de tanto preconceito? Ela fez pouco 👏👏👏👏👏👏👏👏 |

### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)

> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente para nao transformar emoji em prova de automacao.

| Autor | $H_{char}$ | Texto literal | Classificacao |
| :--- | ---: | :--- | :--- |
| @claudiabasto189 | 0.0 | `😂😂` | Reacao afetiva |
| @MaysaSayonara | 0.0 | `😂😂😂😂😂😂😂😂😂😂😂` | Reacao afetiva |
| @Dailydadudaedalulu | 0.0 | `` | Reacao afetiva |
| @nambyaa | 0.0 | `😂😂` | Reacao afetiva |
| @GustavoAndrade-l3r | -0.0 | `KKKKKK` | Texto curto |
| @WesleyStallone-m1t | 0.0 | `😂😂😂😂😂` | Reacao afetiva |
| @CeciliaAlves-s5u6k | 0.0 | `😊` | Reacao afetiva |
| @GustavoRonfini | 0.37 | `Kkkkkkkkkkkkkk` | Texto curto |
| @AnaBeatriz-c6g1e | 0.65 | `Oiiiii` | Texto curto |
| @Açuk-f1t | 0.69 | `15:30  KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK` | Texto curto |

### 11.10 Contraditorio Interno — Criticas ao Proprio Canal

> Publicar a critica a si mesmo e o que separa auditoria de propaganda. Estes comentarios atacam a conducao do programa, nao o alvo politico do video.

| Autor | Curtidas | Critica |
| :--- | ---: | :--- |
| @gabrielgoncalves5051 | 0 | Não suporto a malevola, mas a maioria desses participantes foram argumentar sem argumentos  NENHUM, quem tava sendo respeitoso e não tava caindo na pilha dela, eles tiravam, aí quem fala bosta como aquele magrinho eles deixavam?… ou seja foram só pra tacar o pau nela mesmo não foram pra defender nada… e outra o cara que falou com ela no minuto 12:52 FUGIU TOTALMENTE DO TEMA, e absolutamente ningué… |

### 11.11 Teste de Brigada Temporal

| Parametro | Valor |
| :--- | :--- |
| Aplicavel | NAO |
| Resolucao mediana dos timestamps | 86400 s |
| Minutos distintos observados | 26 |
| Media de mensagens por minuto | 21.88 |
| Picos com Z > 3,0 | 2 |
| Fundamento | resolução de 86400s impede leitura por minuto |

> **Limite declarado:** sem resolucao de segundos nao existe teste de coordenacao temporal. A ausencia de picos nesta base mede a granularidade da fonte, nao a inexistencia de coordenacao.

---

*Base auditada: 569 comentarios. Gerado por `scripts/auditar_publico.py` em 2026-12-08 23:41:27 BRT.*


---

### 12. Atores, Threads e Circulação da Conversa

Os `569` comentários do canal de Malévola (`463` autores únicos; `4.243` curtidas; Gini `0,9397`) exibem estrutura mais enxuta e afetiva que a matriz do RedCast (`R224`), com concentração de `41,7%` das curtidas nos 5 primeiros comentários e `59,6%` nos 10 primeiros, além de **zero perfis cadastrados na Watchlist**.

| Ator / Conta | Participação Observada | Papel na Conversa |
| :--- | :--- | :--- |
| `@DouglasMoura-k6n` | 538 likes (Top 1); raiz com 7 respostas | Declara não gostar da influenciadora, mas critica o despreparo dos debatedores |
| `@regiscampos344` | 449 likes (Top 2); maior thread (9 respostas) | Ataca o primeiro debatedor (*"queria dar close pra cima da malevola"*) |
| `@Pablo_miguel717` | 295 likes (Top 3) | Ironiza a versão posterior de Léo (*"Depois ele foi falar que foi tentativa de assassinato"*) |
| `@EvertonSouza-f6s` | 268 likes (Top 4) | Resume ambivalência do público (*"vida de odiar e amar a malevola"*) |
| `@jairfilho5764` | 220 likes (Top 5); **Cross-video** com R224 | Celebra desempenho da anfitriã (*"Malévola arrasou com eles"*) |
| `@Black-niiiiiiiiii` | 216 likes; **Cross-video** com R224 | Critica desvio de tema e insinuação sobre voz no bloco `00:26:45` |
| `@euweslei` | 125 likes; **Cross-video** com R224 | Declara não ser fã, mas condena atitudes transfóbicas da maioria |
| `@lis_adm9321` | 5 msgs (4 respostas); **Cross-video** com R224 | Mesma conta hiperativa observada com 43 msgs no RedCast (`STR=20%`) |
| `@gabrielgoncalves5051` | 3 msgs (crítico ao canal) | Critica simultaneamente Malévola, a triagem do programa e falas transfóbicas |
| `@davifalleiro5870` & `@CeciliaAlves-s5u6k` | Sinalizados no profiling (3 e 2 msgs) | Inspeção literal confirma reações curtas legítimas (*"Juro"*, *"❤ malévola lacrou."*, *"😊"*), não automação |

---

### 13. Inclinação do Público e Reconciliação com o ACH (`H2`)

| Vetor de Inclinação | Evidência Observada na Base | Leitura Metodológica |
| :--- | :--- | :--- |
| **Crítica ao despreparo dos debatedores** | Top likes (`538`, `449`, `216`, `164`, `125`) convergem em que os oponentes buscaram "close" ou atacaram sem argumentos | Mesmo espectadores não fãs reconhecem vantagem retórica de Malévola na roda |
| **Normalização irônica da reação com megafone** | Comentários de `295`, `102`, `90` likes minimizam a agressão usando o argumento de defesa contra transfobia | Tensão normativa entre reprovação à violência (`@MatildeFerreira72` em R224) e aprovação por retaliação |
| **Baixa politização partidária** | Apenas `Lula` (`4` menções) e `Jair Bolsonaro` (`1` menção) no NER, sem menções a MBL/Renan Santos | Confirma que a base de `AvVuOqtYUHo` consome o vídeo como entretenimento/cultura pop, não disputa político-partidária |
| **Segunda tela focada no clímax e nos cortes** | `43` citações de minutagem (`30` autores); pico no decil final (`9` citações em `90–100%`, lideradas por `42:22`–`42:23`) e `15:30` | Audiência reproduz exatamente os mesmos pontos de interesse da matriz, em escala proporcional menor |

#### Validação qualitativa do veredito `H2`

O Motor Forense V2 classificou a base em **H2: Militância Emocional Sem Coordenação Central** (`H1=1`, `H2=0`, `H3=0` inconsistências), destacando `0` contas da Watchlist, `0` scripts políticos confirmados, entropia média saudável (`H_char=3,689`; `Herdan's C=0,98`) e apenas `2` perfis sinalizados (`@davifalleiro5870` e `@CeciliaAlves-s5u6k`). Como verificado manualmente, ambos os perfis publicaram apenas reações afetivas breves (`"Juro"`, `"Ju"`, `"Eu também amiga"`, `"❤ malévola lacrou."`, `"😊"`), afastando qualquer hipótese de operação coordenada automatizada (`H3`) e preservando **H2** em plena consonância com os dados e com a impossibilidade de teste temporal por minuto (`resolucao_mediana_seg = 86.400 s`).
