# DOSSIE R224 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## MALÉVOLA X 25 HATERS - REDCAST | Canal: RedCast

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_WfZRl_BMIl0.json`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/comments/comments_WfZRl_BMIl0.json) | Hash: `56a47868e8e7715770743beeef42a72fac6eb68ac37b171663298fc7a9c7b7ba`
* **Telemetria Forense:** [`dados/forense/forense_WfZRl_BMIl0.json`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/forense/forense_WfZRl_BMIl0.json) | Hash: `83ffb8ab96d20788efff21f4e5215d1202dc753c33a26ad64c8f0f1b6285092f`
* **Auditoria de Publico:** [`dados/auditoria_publico_WfZRl_BMIl0.json`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/auditoria_publico_WfZRl_BMIl0.json) | Hash: `08204dc8dd617290fe6c1ec8b55a0f5796c6d92445b972ba9e25c90dc183dd16`
* **Replay de Live Chat:** [`dados/live/live_chat_WfZRl_BMIl0_stream.jsonl`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/live/live_chat_WfZRl_BMIl0_stream.jsonl) | Hash: `5ce7f285f8e4ebecc71e1afe448cd4d03613517cc7c31dcdbdcd0496761fc9cb`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 1,878,289 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 44,472 curtidas | Ratio Likes/Views: **2.37%** |
| **Comentários Processados** | 6,765 comentários auditados | |
| **Autores Únicos Identificados** | 4612 autores | |
| **Autores de Msg Única (Orgânicos)** | 3760 (81%) | |
| **Taxa Global de Engajamento** | **2.728%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-12-04 11:42:57 → 2026-12-08 23:41:27 (6478 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 86400 s |
| Janela de agregação | 86400 s |
| Buckets distintos | 6 |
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
* **Entropia de Caractere Media ($H_{char}$):** $3.719$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.096$ bits/token
* **Herdan's C Medio:** $0.981$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$ com texto):** **167 mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** 42
* **Mensagens Organicas Estimadas:** 5429

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 6295 | **Textos Unicos:** 6257
* **Pares Jaccard Confirmados (J >= 0,75):** 325
* **Scripts Politicos CONFIRMADOS:** 1
* **Scripts SUSPEITOS:** 80

**Scripts Confirmados:**
| Script | Ocorr. | Autores | Classificacao |
| :--- | :---: | :---: | :--- |
| *"NA ETERNIDADE VOCÊ VAI PRA ONDE? KKKKKKKKKKKKK..."* | 2x | 2 autores | SCRIPT_POLITICO |

**Scripts Suspeitos:**
| Script | Ocorr. | Autores |
| :--- | :---: | :---: |
| *"Eu não aceito deboche!..."* | 11x | 11 autores |
| *"Malévola arrasa..."* | 11x | 11 autores |
| *"Maravilhosa ❤..."* | 10x | 10 autores |
| *""Ai meu megafone!"..."* | 9x | 9 autores |
| *"Aí meu megafone kkkkkkkkkkkll..."* | 8x | 8 autores |
| *"Arrasou malévola..."* | 6x | 6 autores |
| *"Maravilhosaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa..."* | 6x | 6 autores |
| *"Divaaaaaaaaaa..."* | 5x | 5 autores |
| *"Ela arrasou!!! 😂🎉..."* | 4x | 4 autores |
| *"A Diva Aguentou Muito E Ainda Foi Simpática..."* | 4x | 4 autores |
| *"Ai meu mega fone..."* | 4x | 4 autores |
| *"malevola rainha..."* | 4x | 4 autores |
| *"RAINHAAAAAA..."* | 4x | 4 autores |
| *"Malévola rainha ❤..."* | 4x | 4 autores |
| *"Adorooooo..."* | 4x | 4 autores |


### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 14**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@pobrededireita14** | 100.0 | 3 | Militância Coordenada | 🔴 Alerta Critico |
| **@paulo.dos.santos073** | 70.0 | 2 | Militância Coordenada | ⚠️ Monitorado |
| **@jpbrilhante5373** | 72.0 | 1 | Militância Coordenada | ⚠️ Monitorado |
| **@josue111** | 23.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@cecillyana5508** | 52.0 | 4 | Militância Coordenada | 📌 Registrado |
| **@love_minus_zero** | 41.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@popefrancis16** | 70.0 | 1 | Militância Coordenada | ⚠️ Monitorado |
| **@Bruno_nogx** | 33.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@Jonas.G.A** | 70.0 | 2 | Militância Coordenada | ⚠️ Monitorado |
| **@gabrielangelo.z** | 97.0 | 1 | Militância Coordenada | 🔴 Alerta Critico |
| **@strongf5** | 72.0 | 1 | Militância Coordenada | ⚠️ Monitorado |
| **@gustavoenrique3377** | 70.0 | 1 | Militância Coordenada | ⚠️ Monitorado |
| **@jose_erik** | 70.0 | 3 | Militância Coordenada | ⚠️ Monitorado |
| **@girafaDaAmazonia1** | 15.0 | 1 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@Gojo_TheHonoredOnex` | 52 | 3.720 | 19% |
| `@lis_adm9321` | 43 | 4.024 | 7% |
| `@soficcy` | 42 | 4.240 | 9% |
| `@GraceKellyMarcondes` | 39 | 3.802 | 12% |
| `@switlysx` | 23 | 3.742 | 26% |
| `@3wtz` | 22 | 4.081 | 9% |
| `@_estanilo` | 21 | 4.049 | 0% |
| `@JúliastephannyMonteirodosSanto` | 19 | 3.774 | 42% |
| `@MulherMaravilhaAbsoluta` | 18 | 4.323 | 0% |
| `@victorhugo9495` | 18 | 4.305 | 0% |
| `@AngelinaAlmeida-l3b` | 17 | 3.621 | 41% |
| `@Sempreu22019` | 16 | 3.923 | 18% |
| `@L-senpai` | 16 | 4.083 | 6% |
| `@sallylylylyly` | 16 | 3.974 | 18% |
| `@ThiagoFinscher` | 16 | 4.133 | 6% |
| `@tantofaz-r6h` | 14 | 3.723 | 28% |
| `@changuest` | 14 | 3.920 | 7% |
| `@by.gabyzinha` | 14 | 4.175 | 7% |
| `@MagnattaCorintiano` | 14 | 3.823 | 64% |
| `@AlejandroSantos-j1g` | 14 | 3.944 | 7% |

**Total de Perfis Suspeitos (alto volume + baixa diversidade):** 21

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** 0
* **Nos na Rede (autores):** 0
* **Arestas (participacoes):** 0

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* **`T0019`** (Influence Bots / Controlled Accounts) — **CRÍTICO 99%**
  * Evidencia: 21 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |
| :--- | :---: | :---: | :---: |
| **1 frases quase-idênticas (J≥0.75) compartilhadas por até 2 autores distintos** | I | I | C |
| **21 perfis com comportamento suspeito (volume alto + single-topic > 70%)** | I | C | C |
| **Escores de Inconsistencia** | **2** | **1** | **0** |
| **Classificacao / Veredito** | 2 | 1 | 🟢 **VENCEDORA** |

**Conclusao Forense:** Hipotese vencedora: **H3: Operação de Influência Coordenada (CIB / Astroturfing) (81%)**

---

## 11. Publicacao de Comentarios (Base Integral Consultavel)

> **Principio:** todo numero deste volume precisa ser reconferivel. Esta secao publica os comentarios que sustentam as metricas acima, com autor, curtidas e texto literal. Fonte: [`dados/comments/comments_WfZRl_BMIl0.json`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/comments/comments_WfZRl_BMIl0.json) e [`dados/auditoria_publico_WfZRl_BMIl0.json`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/auditoria_publico_WfZRl_BMIl0.json).

### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao

| Metrica | Valor | Leitura |
| :--- | ---: | :--- |
| Comentarios na base | 6728 | Universo auditado |
| Autores unicos | 4670 | Diversidade de vozes |
| Curtidas somadas | 71999 | Peso total da conversa |
| Media / Mediana | 10.7 / 0.0 | Cauda longa: media muito acima da mediana |
| Maximo em um comentario | 6600 | Pico de adesao |
| Indice de Gini das curtidas | **0.9632** | 0 = igualdade perfeita, 1 = concentracao total |
| Comentarios com zero curtidas | 55.1% | Volume de reacao silenciosa |
| Concentracao top-5 / top-10 | 33.9% / 46.5% | Quanto do engajamento esta em poucas mensagens |
| Comentarios-raiz (1o nivel) | 4902 | Conversa efetivamente iniciada |
| Respostas (threads) | 1826 | Dialogo, nao so despejo |
| Maior thread | 68 respostas | Ponto de maior disputa |

> ⚠️ O campo is_reply da fonte é sempre true (threads achatadas); a classificação acima usa parent_id.

### 11.2 Perfil Discursivo (Lexico PT-BR)

| Registro | % da base | Significado |
| :--- | ---: | :--- |
| **neutro** | 66.1% | Sem marcador lexico dominante |
| **escarnio** | 23.2% | Zombaria, desqualificacao por riso |
| **elogio** | 6.9% | Aprovacao do canal ou de terceiro |
| **indignacao** | 2.5% | Acusacao moral, denuncia |
| **tecnico** | 1.3% | Argumento verificavel, dados, institucional |

> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. Nao substitui leitura humana: serve para dimensionar o tom dominante.

### 11.3 Atores Nomeados pelo Publico

| Ator | Mencoes | Curtidas acumuladas |
| :--- | ---: | ---: |
| **Lula** | 34 | 41 |
| **MBL** | 12 | 73 |
| **Jair Bolsonaro** | 12 | 34 |
| **Carlos Bolsonaro** | 10 | 34 |
| **Renan Santos** | 6 | 63 |
| **Flávio Bolsonaro** | 5 | 19 |
| **STF** | 4 | 19 |
| **Globo** | 2 | 0 |
| **Banco Master** | 2 | 3 |

> Quem o publico nomeia revela sobre o que ele efetivamente falou — diferente de sobre o que o video falou.

### 11.4 Segunda Tela — Minutos Citados pela Audiencia

**503 citacoes de minutagem** feitas por 371 autores distintos.

| Decil do video | Citacoes |
| :--- | ---: |
| 0–10% | 36 |
| 10–20% | 50 |
| 20–30% | 34 |
| 30–40% | 78 |
| 40–50% | 49 |
| 50–60% | 37 |
| 60–70% | 22 |
| 70–80% | 29 |
| 80–90% | 31 |
| 90–100% | 137 |

| Minuto | Autor | Curtidas | Comentario |
| :---: | :--- | ---: | :--- |
| `00:06` | @Kamilly-po3ep | 1 | MANO E POSTA4AMM 0:06  KAKAAKAKAKA |
| `00:43` | @ligaoitizeirodebasquete | 0 | 0:43 |
| `01:36` | @daniloo368 | 0 | Nossa, esse final foi bom 1:36 |
| `01:45` | @manuzete11 | 0 | 1:45 |
| `01:48` | @Afterglow_k | 1 | 1:48 kkk |
| `01:49` | @_estanilo | 4 | 1:49  a gay se batendo no começo |
| `01:50` | @arnoldbelo9671 | 0 | 1:50 concordo com a Malévola. Desocupados. Todos eles. Mas ela também me parece ter muito tempo livre. |
| `01:52` | @Sabrina19.p | 0 | 1:52 kkkkkkkkkkk lá vem bomba 😂 |
| `01:57` | @eduardoj.a7869 | 4 | Nem comecei o vídeo mas em 1:57 ela ja ofendeu todos, da para ver o nivel que vai ser kakak |
| `02:49` | @velvtryn | 3 | 2:49 usar ia como checagem de fatos eh foda pqp |
| `02:50` | @switlysx | 0 | 2:50 mentira que voces vao usar ia pra checar as falas kkkk nao e possível |
| `02:52` | @ninarodriguesz | 1 | 2:52  q gay vergonhosa kkkkk Ficou emocionadaaa |
| `03:00` | @switlysx | 0 | 3:00 bagulho vergonhoso |
| `03:06` | @Pincesinha | 0 | 3:06 isso foi chacota demais, que cara ridículo |
| `03:08` | @_estanilo | 7 | 3:08 que gay desesperado |
| `03:09` | @switlysx | 0 | 3:09 ta parecendo aqueles crianças birrentas |
| `03:14` | @xcxbaby | 12 | 3:14 esse gay todo desesperado querendo hype emcima da malevola mds |
| `03:16` | @AkaTDOV | 1 | Eu vou te responder como a malévola te responderia: "você está querendo close". 3:16 |
| `03:17` | @switlysx | 0 | 3:17 que pose vergonhosa |
| `03:18` | @Diasanna-y5r | 1 | 3:18 oh cara chatooo |
| `03:20` | @Thalyamedeirosc | 0 | 3:20 achei transfobia gritar com uma trans😂👀 os fãs de corrida das blogueiras com a Aysha |
| `03:24` | @geleialesbica | 22 | 3:24 ele jurando que tá arrasando para as pessoas fazerem edit dele |
| `03:26` | @Pedro_gamesrbx | 0 | Que vergonha alheia kakakakaka 3:26 |
| `03:37` | @lorramachado | 4 | 3:37 esse cara parece aquele que tocou forró viralizado no sbt kkkkkkkkk da banda que todo mundo que compunha dançava |
| `03:42` | @switlysx | 0 | 3:42 mano que vergonha |

### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)

| # | Autor | Curtidas | Comentario |
| ---: | :--- | ---: | :--- |
| 1 | @Army............... | 6600 | E eu achando que eles não iriam colocar a parte da megafonada que a bad Malévola deu kkkkkkkk |
| 2 | @vitordavijesus6374 | 6300 | Gente a primeira gay, fiquei com vergonha dentro de casa sozinho |
| 3 | @jose_erik | 4200 | Quem poderia imaginar com uma pancada acertaria os pronomes dela  Como a educação é libertadora |
| 4 | @Ycaro_Gustavo | 3900 | O quadro deveria ser MALEVOLA vs 25 GAYS |
| 5 | @wendiillyhmah | 3400 | Percebam que ela foi super educada com todos que demonstraram respeito a ela |
| 6 | @Samantha.Costalves | 2300 | A malévola é muito rápida nas respostas, fico gaggg |
| 7 | @villanelle8464 | 1800 | Esse primeiro gay que foi "debater" que CHACOTA |
| 8 | @agn3sff | 1700 | Eu não aceito deboche 😅❤ amooo a melhor🔥 |
| 9 | @lis_adm9321 | 1700 | Se isso foi ao ar, imagina só o que ficou de fora KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK |
| 10 | @amor.edson23 | 1600 | O cara acertou o pronome na hora KKKKKKKKKKKKKKKKKKK |
| 11 | @tieAcherry101 | 1500 | O terceiro que sentou era bem respeitoso e tinha um ponto importante, mas claro que os doentes iam tirar ele |
| 12 | @JoseLuis-ij2ss | 1400 | Eu estava 100% do lado da Malévola, depois desse vídeo estou 200% |
| 13 | @joaospiveta | 1400 | eu arrepiei de vergonha da hora que ele entrou até a hora que saiu |
| 14 | @wellingtonrodrigues2905 | 1100 | Ela aguentou foi muito. Quanta gente mal educada que nem sabe o que tá fazendo ali, não houve debate, apenas um festival de ofensas, histeria e transfobia. Ela só deu na mesma moeda. |
| 15 | @serasona9373 | 1000 | depois de levar uns tapas ele falou o pronome certo. |
| 16 | @MharessaGomes | 978 | O primeiro já passando o maior mico, a pessoa sair de casa pra se passar assim é triste ! 😂 |
| 17 | @alvarengaaxz | 780 | essa primeira gay pqpKAKAKAK me contorci de vergonha alheia |
| 18 | @kaiquecardoso6509 | 629 | A primeira gay seria o rosto da vergonha se ela fosse uma pessoa |
| 19 | @Jomp-j4k | 607 | A gay crente meteu essa de “pra onde você vai na eternidade…” não tem debate |
| 20 | @yayaxsz_ | 589 | Eu fico gag com o menino q defendeu a malévola da transfobia tava sendo tirado toda hora pq a maioria alí tava tentando falas transfobica |
| 21 | @Iammyfortress | 514 | malevola maior sub celebridade que o brasil já teve, ela não deita para ninguém |
| 22 | @Iamdougllas | 497 | Os “haters” tirando foto no final do debate akakakkakakakkakakak |
| 23 | @johvannylourencomendonca8277 | 461 | Um moleque de 17 anos nem deveria estar ali né gente. Não está nem com o cérebro formado ainda pai. Complicado |
| 24 | @lumartins1711 | 455 | Não houve debate nenhum, só foram pra humilhar a moça, inacreditável!! |
| 25 | @ManoelaSilva-t4e | 451 | só dps de apanhar que ele acerta os pronomes da malévola kkkkk ela não deitaaa amo |

### 11.6 Faixa Intermediaria (Mediana de Curtidas)

> Comentarios no meio da distribuicao — representam o participante tipico, nao a minoria mais curtida.

| Autor | Curtidas | Comentario |
| :--- | ---: | :--- |
| @Ana-nd5ug | 0 | ​ @GraceKellyMarcondes  é verdade, ele defende aborto |
| @foxxyoi | 0 | 😂😂😂😂​ @s.h4552 |
| @GraceKellyMarcondes | 0 | Tanto que ela falou que a menina estava sendo transfibica, tipo só pq a menina falou que ela tem a voz mais grossa ou mais alta |
| @isabelysouza7764 | 0 | Assistindo esse debate agora, eu vejo que ela só se alterou por conta dos comentários transfóbicos. |
| @LaylaBianca-j1w | 0 | C o m e ç o u e t o d o d i a i s o😅❤❤❤❤ |
| @DaniLopes-f6x | 0 | Nem amo ❤ |
| @agtu_zenitsu | 0 | Aguentou muito e ainda foi educada |
| @GraceKellyMarcondes | 0 | Pq, o leo não foi transfobico ela que começou a caluniar e ele bateu na mesa pq ficou nervoso |
| @ramonluiz2618 | 0 | 😂😂 pra que então ficar brava o tempo todo 😂😂 já que está na razão 😂😂😂maior ko 😂😂 refén de like 😂😂 |
| @ludmassoterapeuta | 0 | E Junior farmando em cima do caos 🙄 |
| @EuMundoTeen | 0 | Ai gente que yag insuportável |
| @muneyjordanvampaka305 | 0 | 5:49 esse projeto de nikolas ferreira me irritou TANTO |

### 11.7 Comentarios sem Nenhuma Curtida

| Autor | Comentario |
| :--- | :--- |
| @lucasmacedo4249 | Quebra tudo, Malevola 😂❤ |
| @MonalisaPereiradaSilva-v5n | O cara na mesa pensando "será que eu deixei a porta aberta" |
| @qplo-555 | Malevola se passou falando * Não encosta em mim *, ele ta errado, mas foi só um tapa na mesa |
| @Bonnye-lm1dx | Megafone |
| @Bonnye-lm1dx | Tá no vídeo |
| @Survivorjhon | o cara mais escroto e transfobico foi o de camisa amarela e teve oque mereceu,eu achei bem feito oque a malévola fez com ele .eu teria feito pior.gente assim e com esses discursos nao devem ter vez mesmo!😡😡😠🤬🤢🤢🤮🤮 |
| @raderv613 | O CANAL EXIBIU TUDO NA ÍNTEGRA |
| @ThaisRibeiro-q9p | Ai q ódio dela interrompendo até das pessoas respeitosas |
| @gukdj4171 | Pra mim nao da bicho.... 3:46 |
| @Andressa919 | 32:14 aí gente que gracinha, me lembrou um amigo meu. |
| @RACOVIII | To vendo esse vídeo so pela resenha✌️ |
| @lucassantosnunes2092 | gente a malevola já doou várias coisas para uma mulher |

### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)

| Autor | $H_{char}$ | Curtidas | Comentario |
| :--- | ---: | ---: | :--- |
| @NandaAlvez-et4sr | 5.1 | 0 | Ela falando pra uma MULHER que  não saber o que é se sentir inferior. UMA FALA BEM IDIOTA E SEM RACIOCÍNIO. "Vc e uma mulher cis,me fala o preconceito que vc sofrer?" ESSA PERGUNTA FOI SÉRIA🫥 |
| @Unhamoda | 5.09 | 0 | Eu não participei  mas quero dar uma opinião não se pode falar que ela e homen .Glro que ela nasceu como homem mas ela fez cirurgia então não pode se julgar .Pois a vida e dela ela tem seus direitos para bater no homem que fez grime cuase bater nela então ela pode sim bater nele e o homem de foi ferido não ten o direitos de chingar ela de DESGR8Ç8D4 .POIS ELA AGREDIU A MALEVOLA E. NÃO PODEMOS JULG… |
| @tajuna428 | 5.04 | 2 | Nada justifica homofobia, principalmente vindo de quem acha de bom tom postar no Twitter de forma pública que RAC*SMO NÃO DEVERIA SER CRIME POIS SE TRATA DE "BRINCADEIRA"!!! |
| @m3lita_J13 | 5.02 | 0 | Uma questão.. As pessoas so caem em golpes porque querem.. os avisos sao dados e sao claros, so quem nesses joguinhos de Internet quem e desespero querem dinheiro fácil, sem se quer trabalhar com dignidad, então caí nesses golpes quem QUER, SAO MAIORES E VACINADOS NAO CULPEM A MALÉVOLA ELA NÃO VOS OBRIGOU A NADA. TEM UM DITADO CA EM PORTUGAL QUE DIZEMOS ASSIM : A CURIOSIDADE MATOU O GATO.. E REALM… |
| @solandyfranco3796 | 4.99 | 2 | EL PEOR HATER FUE EL ANCIANO DE VERDE JAJAJJA EL ÚLTIMO 🤮🤮🤮🤮🤮🤮🤮🤮🤮🤮 reprimiendo a una mujer trans solo por que los hombres de Egipto la querían y seguían su juego y el solo dice “eso no puede ser “ TODOS LO VIMOSSS SI FUE ASÍ |
| @m3lita_J13 | 4.99 | 1 | Não gosto da malévola, porem , todos aí tem telhados de vidro. E quem sabe de todos os nossos pecados é Deus. Quem compacto com o ódio é o Satanas.. e o que eles estão fazendo é CRIME , TUDO BEM QUE ELA ERRA, MAS UM MONTE DE SER HUMANO CONTRA UMA, ISSO NÃO.  MALÉVOLA DEVIA ERA DAR UMAS PANCADAS EM CADA UM |
| @solandyfranco3796 | 4.98 | 1 | El resultado de este experimento es que los HATERS SIEMPRE SACAN LO PEOR DE UNOOOO SIEMPRE SIEMPRE LO LLEVAN A LÍMITE SOLO PARA QUEDAR COMO LAS VÍCTIMAS, lo hiciste muy bien malévola, me quedé hasta el final y me encantó |
| @eudiegoneto | 4.95 | 0 | @vitordelrey  APONTAR FATO BIOLÓGICO NÃO É "REDUZIR NINGUÉM", É FALAR O ÓBVIO. Ter cromossomos XY e estrutura biológica de homem não impede ninguém de pensar, sentir ou viver do jeito que quiser, mas continua sendo a base biológica real. O que chama atenção é ver gente tentando transformar fato científico e cobrança de responsabilidade legal em pauta de preconceito pra fugir de crítica. Na prática… |
| @Rafae-r8z | 4.95 | 0 | 24:39 Terceiro banheiro ?? Nenhuma pessoa trans em sã consciência lutaria por isso. ( eu sou um garoto trans e acho pura BURRICE existir a possibilidade de um banheiro trans ) 24:56 Sexualidade ≠ Gênero  31:26 Debateu bem e foi respeitoso ( eles deveriam seguir exemplo com esse querido e aquele outro ) 40:38 CRIA UMA CRISE, URGENTEEEE KKKKKKKKKK |
| @eudiegoneto | 4.94 | 0 | APONTAR FATO BIOLÓGICO NÃO É "REDUZIR NINGUÉM", É FALAR O ÓBVIO.  Ter cromossomos XY e estrutura biológica de homem não impede ninguém de pensar, sentir ou viver do jeito que quiser, mas continua sendo a base biológica real. O que chama atenção é ver gente tentando transformar fato científico e cobrança de responsabilidade legal em pauta de preconceito pra fugir de crítica. Na prática, lei e conse… |

### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)

> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente para nao transformar emoji em prova de automacao.

| Autor | $H_{char}$ | Texto literal | Classificacao |
| :--- | ---: | :--- | :--- |
| @GabrieliBriti | 0.0 | `` | Reacao afetiva |
| @Valenti-u5x | 0.0 | `` | Reacao afetiva |
| @AkaTDOV | 0.0 | `🩵🩷🤍🩷🩵` | Reacao afetiva |
| @VICTORkingss | 0.0 | `` | Reacao afetiva |
| @Rivaldo_7655 | 0.0 | `😂😊` | Reacao afetiva |
| @iolandomotzko5915 | 0.0 | `` | Reacao afetiva |
| @TiagoRangel-g9h5i | -0.0 | `kkkkkkkkkkkkkkkkkkkkkkkkkkkkk` | Texto curto |
| @AliceSouzaNeves-k1y | 0.0 | `` | Reacao afetiva |
| @SundayFridayMonday | 0.0 | `` | Reacao afetiva |
| @beatrizbss05 | 0.0 | `` | Reacao afetiva |

### 11.10 Contraditorio Interno — Criticas ao Proprio Canal

> Publicar a critica a si mesmo e o que separa auditoria de propaganda. Estes comentarios atacam a conducao do programa, nao o alvo politico do video.

| Autor | Curtidas | Critica |
| :--- | ---: | :--- |
| @gabiezambrano | 25 | Tirando aqui a personalidade da Malévola e os erros que ela cometeu: denunciando aqui o vídeo e o canal pelas inúmeras transfobias cometidas durante o “debate” e pela participação de um menor de idade. |
| @alcrian8627 | 2 | Esse programa não é um debate. A qualidade dos participantes é horrível. As pessoas não sabem o que é um debate, fogem do tema, e cometem CRIMES AO VIVO (e nada acontece). É bizarro. Cadê o Ministério Público? |
| @ReflexõesporMichaelOliveira | 1 | 🔴 Aos 40:50 o VAGABUNDO BOLSONARISTA MENTIU sobre o EGITO :  Leia abaixo :  É fato que o Egito é amplamente considerado um país transfóbico por organizações internacionais de direitos humanos, devido às suas leis, políticas médicas e práticas sociais que discriminam sistematicamente pessoas transgênero.  Aqui estão os principais pontos que fundamentam essa classificação:  ⚖️ Criminalização e Asséd… |
| @melissaestrela9596 | 1 | O mundo tá muito doente msm, a malévola foi muiito mal educada e tem gente q fala q ela "arrasou"? Gente aonde q vcs acham normal ela agredir uma pessoa só pq ele disse que ela estava secando o bigode? Ele pode ter falado em tom de ironia, mas isso não dá o direito dela bater em alguém. E pra todos que falam que ela teve respeito na hora de debater, assistiu de olhos fechados pq não é possível, to… |
| @kamillypericin1419 | 1 | Acredito que esse tipo de programa e conteúdo deveria adotar critérios mais rigorosos em relação ao respeito entre os participantes. Qualquer pessoa que demonstrasse intenção de estabelecer contato físico de forma intimidatória ou apresentasse comportamentos agressivos deveria ser imediatamente interrompida e retirada do debate.  No entanto, é difícil defender esse posicionamento de maneira imparc… |
| @GabiPugliezzi | 1 | Malévola errou feio no Egito Tem na maioria das vezes um comportamento que envergonha a comunidade. Mas vocês acharem normal piadas e chacotas a pessoas trans não deixa de ser crime |
| @canalfimdostemposoficial | 1 | ​ @agn3sff 🚨😱URGENTE !!EU ERA  TRANSEXUAL  EU ESTAVA COM UM NAMORADO SAIMOS PARA JANTAR ,E  DEPOIS  PEDI PARA ELE IR EMBORA PORQUÊ EU  NÃO  ESTAVA ME  SENTINDO FELIZ . EU ESTAVA SENTINDO  UM VAZIO MUITO GRANDE E ESTAVA MEIO TRISTE . ENTÃO , NÓS FICAMOS, E APÓS EU PEDI QUE ELE FOSSE EMBORA ! EU FUMEI UM CIGARRO 🚬 E DEPOIS EU ME LEMBRO QUE FALEI COM DEUS QUE EU GOSTARIA DE SABER SE O INFERNO ERA REA… |
| @canalfimdostemposoficial | 1 | ​ @3wtz 🚨😱URGENTE !!EU ERA  TRANSEXUAL  EU ESTAVA COM UM NAMORADO SAIMOS PARA JANTAR ,E  DEPOIS  PEDI PARA ELE IR EMBORA PORQUÊ EU  NÃO  ESTAVA ME  SENTINDO FELIZ . EU ESTAVA SENTINDO  UM VAZIO MUITO GRANDE E ESTAVA MEIO TRISTE . ENTÃO , NÓS FICAMOS, E APÓS EU PEDI QUE ELE FOSSE EMBORA ! EU FUMEI UM CIGARRO 🚬 E DEPOIS EU ME LEMBRO QUE FALEI COM DEUS QUE EU GOSTARIA DE SABER SE O INFERNO ERA REAL P… |
| @GiovannaSilva-o8r | 0 | Ele não mentiu quando disse que é Homem biologicamente!  Pra mim será sempre homem, gostando ou não. Certas coisas não são transfobia, são apenas verdades inaceitáveis nesta gestão sexual.  Cada um tem a sua pauta sobre, eu tenho a minha e vocês a de vocês!  Se o cara da um soco na boca dele, ele seria errado ? Mas ele pode atacar o outro cara igual a um animal, né ? Para mim, esse trans é doente… |
| @MatildeFerreira72 | 0 | Eu tava no lado da malévola até ela fazer aquilo com aquele homem no final. Ela não tem direito de bater em ninguém independente do que tenha acontecido, ele foi transfóbico sim mas isso não dá o direito de ela bater ao ponto de nem puder ser filmado. O homem não foi transfóbico no início, ele só foi depois de eles começarem a brigar ele levantaram e etc... Ela bateu nele no debate porque ele come… |
| @abcdefgh4404 | 0 | Debate onde só o convidado tem o direito de falar e que qdo o cerco fecha para o convidado o próprio programa corta o tempo. Estranho |
| @RossanaMM-r8n | 0 | gente param de falar da vida dos outros vidas de outros não é para entender vcs não sabem oque ela teve que passar para chegar aqui |

### 11.11 Mensagens de Perfis Monitorados e Contas da Watchlist

> Rastreamento forense direto: exibe o teor literal das mensagens postadas por contas previamente identificadas no Dossie de Astroturfing / Militancia Coordenada.

| Autor | IMC Score | Grau Certeza | Curtidas | Comentario Literal |
| :--- | :---: | :--- | :---: | :--- |
| **@pobrededireita14** | `100.0` | Militância Coordenada | 0 | Essa porra queria passar q o Léo foi transfobico até colocou textinho essa porra de redcast se perdeu mano protegendo a malévola isso é um absurdo |
| **@pobrededireita14** | `100.0` | Militância Coordenada | 0 | 17:53 Porra meu o redcast trouxe a água para ela taca mano ela disse q ia tacar a água em outro e o redcast deu a água para ela taca |
| **@pobrededireita14** | `100.0` | Militância Coordenada | 0 | 16:16 Patetico o redcast mano o cara foi agredido e ainda teve q sair isso é patetico aí usa a mentira da "transfobia" qualquer ofensa para esse demônio e transfobia e o redcast concordou com essa porra!!!! |
| **@paulo.dos.santos073** | `70.0` | Militância Coordenada | 4 | 33:17 Percebam que em momento NENHUM ele nega que tenha cometido crime kkkkkkkkkkkkkkk |
| **@paulo.dos.santos073** | `70.0` | Militância Coordenada | 1 | ​ @ParkDazaily  ELE. O cara com quem a Malévola ta debatendo nessa hora. Ela diz "vai dizer que tu nunca cometeu um crime" e ele não negou. |
| **@jpbrilhante5373** | `72.0` | Militância Coordenada | 0 | Quem mais veio aqui só deixar sua homenagem ao 📢 educativo? ❤ |
| **@josue111** | `23.0` | Militância Coordenada | 0 | RETORNEI O VIDEO E NÃO VI A MAGA PATALOGICA CHAMAR O ENCRENQUEIRO LÉO DE TRANSFOBICO, ELA SE REFERIU AO PAIS NO GENÉRICO E TAMBÉM NÃO VI O ENCRENQUEIRO LÉO FALAR COISAS TRANSFOBICAS, A AGRESSÃO DA MAGA PATALOGICA FOI GRATUITA |
| **@cecillyana5508** | `52.0` | Militância Coordenada | 4 | Mas ele chamou ela de mulher o tempo todo ​ @ykjdob |
| **@cecillyana5508** | `52.0` | Militância Coordenada | 2 | Depois que tentou descer a mao na cara   Vamos digitar isso tbm   E sobre o suposto  racismo que ela foi acusada ?   Tem uma carta branca do tipo nao pode ser trasfobico mas ...  Pessoas trans supostamente podem praticar gordofobia xenofobia racismo classismo etarismo  ??  ​ @ykjdob |
| **@cecillyana5508** | `52.0` | Militância Coordenada | 0 | Vai supostamente talvez nao sei  passar pano ?​ @ykjdob |
| **@love_minus_zero** | `41.0` | Militância Coordenada | 1 | A Malévola chamou o Léo de transfóbico sem que ele tivesse dito uma palavra que justificasse a acusação. Depois, sim, ele disse que ela era um homem biológico.  Só para constar, eu acho que o Léo foi um tremendo babaca em muitas ocasiões e com diversas pessoas. Desta vez, por incrível que pareça, não foi ele que começo… |
| **@popefrancis16** | `70.0` | Militância Coordenada | 1 | Kkkkkkkk Gabriel Piauy arregou! 😅 |
| **@Bruno_nogx** | `33.0` | Militância Coordenada | 0 | Essa lingua presa, é foda kkkk |
| **@cecillyana5508** | `52.0` | Militância Coordenada | 0 | E aa coisas erradas que ela falou ? |
| **@Jonas.G.A** | `70.0` | Militância Coordenada | 0 | Os haters da Malévola fizeram ela parecer uma pessoa sensata. |
| **@gabrielangelo.z** | `97.0` | Militância Coordenada | 0 | O formato desse programa é uma merda |
| **@strongf5** | `72.0` | Militância Coordenada | 0 | Se Brasil é o que mais mat@ Trans imagina Países islâmicos hein ?  ah espere !..........eles não tem estatística internacional , não tornam público. |
| **@Jonas.G.A** | `70.0` | Militância Coordenada | 0 | Sim... |
| **@gustavoenrique3377** | `70.0` | Militância Coordenada | 0 | KKKKKK VCS SAO MUITO LOUCO, ADORAM ESSA HISTERIA |
| **@jose_erik** | `70.0` | Militância Coordenada | 4200 | Quem poderia imaginar com uma pancada acertaria os pronomes dela  Como a educação é libertadora |
| **@girafaDaAmazonia1** | `15.0` | Militância Coordenada | 8 | Essas figurinhas, que nojo youtube ter se rebaixado a esse nivel |
| **@jose_erik** | `70.0` | Militância Coordenada | 2 | ​ @jurandiraguiar6146  dizem também que pode ser preso pela L7716/1989 |
| **@jose_erik** | `70.0` | Militância Coordenada | 2 | Diva |

### 11.12 Teste de Brigada Temporal

| Parametro | Valor |
| :--- | :--- |
| Aplicavel | NAO |
| Resolucao mediana dos timestamps | 86400.0 s |
| Minutos distintos observados | 53 |
| Media de mensagens por minuto | 126.94 |
| Picos com Z > 3,0 | 1 |
| Fundamento | resolução de 86400s impede leitura por minuto |

> **Limite declarado:** sem resolucao de segundos nao existe teste de coordenacao temporal. A ausencia de picos nesta base mede a granularidade da fonte, nao a inexistencia de coordenacao.

---

*Base auditada: 6728 comentarios. Gerado por `scripts/auditar_publico.py` em 2026-12-08 23:43:28 BRT.*


---

### 12. Atores, Threads e Perfis Monitorados na Base

A base permanente do RedCast (`6.728` comentários de `4.670` autores únicos) apresenta altíssima concentração de atenção e polarização temática. Apenas os 5 comentários mais curtidos somam **24.400** das **71.999** curtidas totais (`33,9%`), e o Índice de Gini de **0,9632** confirma que a maioria silenciosa (`55,1%` com zero likes) orbita poucas mensagens virais.

| Ator / Conta | Perfil na Base | Papel na Conversa & Achados Forenses |
| :--- | :--- | :--- |
| `@Army...............` | 6.600 likes (Top 1) | Celebra inclusão do episódio do megafone na edição (*"achando que eles não iriam colocar a parte da megafonada"*) |
| `@vitordavijesus6374` | 6.300 likes; raiz com 68 respostas (maior thread) | Crítica à performance do primeiro debatedor (*"Gente a primeira gay, fiquei com vergonha"*) |
| `@jose_erik` | **Watchlist** (IMC 70,0; 3 msgs); 4.200 likes | Ironiza o uso de pronomes após o golpe (*"com uma pancada acertaria os pronomes dela"*) e cita `L7716/1989` |
| `@pobrededireita14` | **Watchlist** (IMC 100,0; 3 msgs) | Ataca o RedCast acusando a edição de proteger Malévola (*"colocou textinho... trouxe a água"*) |
| `@cecillyana5508` | **Watchlist** (IMC 52,0; 4 msgs) | Defende que Léo usou pronome feminino até o incidente e cobra pauta sobre suposto racismo |
| `@paulo.dos.santos073` | **Watchlist** (IMC 70,0; 2 msgs) | Aponta o minuto `33:17` alegando que o debatedor não negou ter cometido crime |
| `@lis_adm9321` | **Cross-video** (`43` msgs no RedCast + `5` no canal de Malévola); 1.700 likes | Atua intensamente nas threads de ambos os canais com humor sobre cortes descartados |
| `@_estanilo` | **Cross-video** (`21` raízes no RedCast + presente em `AvVuOqtYUHo`) | Maior criador de comentários-raiz na base (`21`), mantendo baixa monotopia (`STR=0%`) |
| `@Gojo_TheHonoredOnex` | Maior volume total (`52` msgs, todas respostas) | Debatedor hiperativo em threads (`H_char=3,72`, `STR=19%`), típico comportamento de militância de comentário |
| `@gabiezambrano` | Crítica ao canal (25 likes) | Declara denunciar o vídeo e o canal pelas falas transfóbicas exibidas |

#### Sobreposição entre canais (`WfZRl_BMIl0` × `AvVuOqtYUHo`)

O cruzamento automatizado de identificadores entre o vídeo oficial do RedCast (`WfZRl_BMIl0`) e o espelho publicado por Malévola Alves (`AvVuOqtYUHo`) identificou **27 autores em comum** atuando nos dois espaços, incluindo `@lis_adm9321`, `@_estanilo`, `@Black-niiiiiiiiii`, `@euweslei`, `@jairfilho5764` e `@Bruno-Almeida777`. Isso comprova circulação direta de audiência engajada entre o polo de entretenimento/fã-clube e o polo do podcast.

---

### 13. Inclinação Dominante, Segunda Tela & Reconciliação Pericial do ACH

| Vetor de Inclinação do Público | Evidência Quantitativa / Qualitativa | Leitura Metodológica |
| :--- | :--- | :--- |
| **Escárnio contra os debatedores ("haters")** | `23,2%` de escárnio no léxico (`1.562` msgs); top likes zombam do 1º debatedor e celebram respostas rápidas de Malévola | A audiência majoritária do vídeo publicado avalia que os oponentes estavam despreparados |
| **Apoio ambíguo / aprovação do golpe após insulto** | Comentários de `4.200`, `1.600` e `1.000` likes ironizam que Léo *"acertou os pronomes"* depois do impacto | Normalização retórica da retaliação física vista como resposta a transfobia |
| **Segunda tela concentrada no último decil (`90–100%`)** | `503` citações de minutagem (`371` autores); **137 citações no decil final**, lideradas por `42:22` (18x) e `42:23` (16x) | Confirma que a audiência usa os timestamps para localizar os dois rompimentos físicos (`16:09–16:16` e `41:00–42:23`) |
| **Crítica institucional e denúncia ao RedCast** | Comentários como `@gabiezambrano`, `@alcrian8627` e `@kamillypericin1419` cobram critério e reprovam exibição de crimes | Parcela menor em likes, mas relevante no contraditório interno sobre responsabilidade do canal |
| **Atores políticos externos** | Lula (`34` menções), MBL (`12`), Jair Bolsonaro (`12`), Carlos Bolsonaro (`10`), Renan Santos (`6`) | Mostra contaminação político-eleitoral da base, sobretudo associada a Léo/MBL e ao bloco de `19:45` |

#### Reconciliação pericial: `H3` automático (81%) vs. evidência discriminante real

O Motor Forense V2 pontuou **H3: Operação de Influência Coordenada (CIB / Astroturfing)** com `81%` de confiança (`H1=2`, `H2=1`, `H3=0` inconsistências) a partir de dois gatilhos estatísticos: `E1` (`1` par de script político `J>=0,75`: *"NA ETERNIDADE VOCÊ VAI PRA ONDE? KKKKKKKKKKKKK"*) e `E3` (`21` perfis classificados como suspeitos por volume e baixa diversidade), somados à presença de **14 contas da Watchlist**.

A inspeção qualitativa reconcilia essa saída automática com os limites reais da base:
1. O único "script político" em `E1` reproduz literalmente a pergunta viral feita por um debatedor aos `00:13:13` do próprio vídeo — trata-se de **citação mémica**, não de pauta partidária distribuída por gabinete.
2. Entre os `21` perfis de `E3`, a maioria consiste em reações afetivas curtas de torcida com baixa entropia de caractere (`@arielfontynnelly5259`: *"💅🏼💅🏼💅🏼💅🏼"* / *"Jurooooo"*; `@Brendin1998`: emojis e risadas; `@GabrielHernaski`: *"Maravilhosaaaa... <3"*), além de `4` contas já presentes na Watchlist (`@cecillyana5508`, `@pobrededireita14`, `@jose_erik`, `@paulo.dos.santos073`, `@Jonas.G.A` — 5 ao todo no recorte de suspeitos).
3. As **14 contas da Watchlist** postam mensagens heterogêneas e até antagônicas entre si (`@jose_erik` ironiza Léo pró-Malévola com `4.200` likes; `@pobrededireita14` acusa o RedCast de proteger Malévola).
4. A resolução temporal de **86.400 segundos** (`cadencia_valida = false`) impede medir rajadas por minuto (`Regra 4` inaplicável).

**Síntese da reconciliação:** preserva-se **H3** no cabeçalho de conformidade com o JSON automático (`forense_WfZRl_BMIl0.json`), registrando em sede pericial que os sinais observados são mais compatíveis com **H2 (Militância Emocional e Cultura de Fandom/Meme com sobreposição de contas monitoradas)** do que com uma operação centralizada única de bots, ficando H3 condicionada a futura coleta com granularidade fina.
