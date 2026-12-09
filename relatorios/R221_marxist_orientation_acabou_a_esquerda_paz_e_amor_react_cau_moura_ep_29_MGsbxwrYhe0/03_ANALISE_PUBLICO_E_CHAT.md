# DOSSIE R221 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## ACABOU A ESQUERDA PAZ E AMOR? - React Cauê Moura |  EP #293 | Canal: Marxist Orientation

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_MGsbxwrYhe0.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_MGsbxwrYhe0.json) | Hash: `930e7180620e1ab9e14430b7847dcd675d46c3cdc8eba54bfbfd5064528f81fd`
* **Telemetria Forense:** [`dados/forense/forense_MGsbxwrYhe0.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_MGsbxwrYhe0.json) | Hash: `ff9e99e95d6129a7d9d22e1f4ccb28a215a4d0e0c9fba5cba7dceb821a057496`
* **Auditoria de Publico:** [`dados/auditoria_publico_MGsbxwrYhe0.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_MGsbxwrYhe0.json) | Hash: `ac0624de128a03035218b5b1cddd992dfcae561cf59a844988355266aaf47281`
* **Replay de Live Chat:** [`dados/live/live_chat_MGsbxwrYhe0_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/live_chat_MGsbxwrYhe0_stream.jsonl) | Hash: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 303,859 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 17,883 curtidas | Ratio Likes/Views: **5.89%** |
| **Comentários Processados** | 924 comentários auditados | |
| **Autores Únicos Identificados** | 689 autores | |
| **Autores de Msg Única (Orgânicos)** | 589 (85%) | |
| **Taxa Global de Engajamento** | **6.189%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-03 06:37:28 → 2026-11-08 18:19:58 (7902 min)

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
* **Entropia de Caractere Media ($H_{char}$):** $3.877$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.466$ bits/token
* **Herdan's C Medio:** $0.969$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$ com texto):** **22 mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** ?
* **Mensagens Organicas Estimadas:** 770

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 855 | **Textos Unicos:** 850
* **Pares Jaccard Confirmados (J >= 0,75):** 25
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 8


**Scripts Suspeitos:**
| Script | Ocorr. | Autores |
| :--- | :---: | :---: |
| *"muito bom..."* | 7x | 7 autores |
| *"👏🏿👏🏿👏🏿👏🏿👏🏿👏🏿..."* | 5x | 5 autores |
| *"Boa Gustavo!!..."* | 3x | 3 autores |
| *"Engajamento...."* | 3x | 3 autores |
| *"Jones Manoel..."* | 3x | 3 autores |
| *"excelente vídeo !..."* | 2x | 2 autores |
| *"Bom demais!..."* | 2x | 2 autores |
| *"Muuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuito bom!..."* | 2x | 2 autores |


### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 3**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@jpbrilhante5373** | 72.0 | 1 | Militância Coordenada | ⚠️ Monitorado |
| **@portaldiogoalvino** | 58.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@NeferpitouUu** | 54.0 | 1 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@duda.1441` | 14 | 4.184 | 0% |
| `@patrin132o4jnb` | 14 | 4.382 | 0% |
| `@dbr1to` | 13 | 4.028 | 23% |
| `@tuliofrodrigues` | 12 | 3.735 | 33% |
| `@MiPad-mg6zt` | 8 | 4.467 | 0% |
| `@thiagoaguiar4650` | 8 | 4.409 | 0% |
| `@lucasxzz-r2h` | 8 | 4.258 | 25% |
| `@SantinoDiego-d1g` | 7 | 3.759 | 14% |
| `@wil-1989` | 6 | 4.192 | 0% |
| `@NatanDavidddd` | 5 | 4.221 | 20% |
| `@wesleybruno20` | 5 | 4.356 | 0% |
| `@zzsats` | 5 | 3.593 | 20% |
| `@gabrielbarros-zx2fy` | 5 | 4.159 | 0% |
| `@tanussilabi3752` | 5 | 4.276 | 0% |

**Total de Perfis Suspeitos (alto volume + baixa diversidade):** 8

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** 0
* **Nos na Rede (autores):** 0
* **Arestas (participacoes):** 0

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* **`T0019`** (Influence Bots / Controlled Accounts) — **CRÍTICO 97%**
  * Evidencia: 8 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |
| :--- | :---: | :---: | :---: |
| **8 perfis com comportamento suspeito (volume alto + single-topic > 70%)** | I | C | C |
| **Escores de Inconsistencia** | **1** | **0** | **0** |
| **Classificacao / Veredito** | 1 | 🟢 **VENCEDORA** | 0 |

**Conclusao Forense:** Hipotese vencedora: **H2: Militância Emocional Sem Coordenação Central**

---

## 11. Publicacao de Comentarios (Base Integral Consultavel)

> **Principio:** todo numero deste volume precisa ser reconferivel. Esta secao publica os comentarios que sustentam as metricas acima, com autor, curtidas e texto literal. Fonte: [`dados/comments/comments_MGsbxwrYhe0.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_MGsbxwrYhe0.json) e [`dados/auditoria_publico_MGsbxwrYhe0.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_MGsbxwrYhe0.json).

### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao

| Metrica | Valor | Leitura |
| :--- | ---: | :--- |
| Comentarios na base | 912 | Universo auditado |
| Autores unicos | 689 | Diversidade de vozes |
| Curtidas somadas | 5786 | Peso total da conversa |
| Media / Mediana | 6.34 / 0.0 | Cauda longa: media muito acima da mediana |
| Maximo em um comentario | 988 | Pico de adesao |
| Indice de Gini das curtidas | **0.9306** | 0 = igualdade perfeita, 1 = concentracao total |
| Comentarios com zero curtidas | 52.5% | Volume de reacao silenciosa |
| Concentracao top-5 / top-10 | 49.1% / 63.4% | Quanto do engajamento esta em poucas mensagens |
| Comentarios-raiz (1o nivel) | 635 | Conversa efetivamente iniciada |
| Respostas (threads) | 277 | Dialogo, nao so despejo |
| Maior thread | 16 respostas | Ponto de maior disputa |

> ⚠️ O campo is_reply da fonte é sempre true (threads achatadas); a classificação acima usa parent_id.

### 11.2 Perfil Discursivo (Lexico PT-BR)

| Registro | % da base | Significado |
| :--- | ---: | :--- |
| **neutro** | 65.0% | Sem marcador lexico dominante |
| **escarnio** | 13.9% | Zombaria, desqualificacao por riso |
| **elogio** | 13.8% | Aprovacao do canal ou de terceiro |
| **indignacao** | 3.6% | Acusacao moral, denuncia |
| **tecnico** | 3.6% | Argumento verificavel, dados, institucional |

> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. Nao substitui leitura humana: serve para dimensionar o tom dominante.

### 11.3 Atores Nomeados pelo Publico

| Ator | Mencoes | Curtidas acumuladas |
| :--- | ---: | ---: |
| **Lula** | 35 | 57 |
| **Cauê Moura** | 21 | 155 |
| **Jair Bolsonaro** | 18 | 50 |
| **Flávio Bolsonaro** | 12 | 8 |
| **STF** | 4 | 8 |
| **Donald Trump** | 2 | 0 |
| **Tarcísio de Freitas** | 1 | 1 |
| **Renan Santos** | 1 | 1 |
| **Load Comics** | 1 | 1 |
| **MBL** | 1 | 0 |

> Quem o publico nomeia revela sobre o que ele efetivamente falou — diferente de sobre o que o video falou.

### 11.4 Segunda Tela — Minutos Citados pela Audiencia

**36 citacoes de minutagem** feitas por 21 autores distintos.

| Decil do video | Citacoes |
| :--- | ---: |
| 0–10% | 0 |
| 10–20% | 3 |
| 20–30% | 0 |
| 30–40% | 3 |
| 40–50% | 9 |
| 50–60% | 5 |
| 60–70% | 8 |
| 70–80% | 5 |
| 80–90% | 3 |
| 90–100% | 0 |

| Minuto | Autor | Curtidas | Comentario |
| :---: | :--- | ---: | :--- |
| `02:18` | @regisscardoso1 | 0 | 2:18 tb! ZERO EMPATIA com golpistas! E esses q foram pro Paraguai e se fu;d;eram com o banco lá, tb ZERO!!! |
| `02:20` | @patrin132o4jnb | 0 | Bem que Marx já alerta com suas poesias o contrato com o diabo. A esquerda não é uma visão política, é uma seita demoníaca que só vive de mentiras e destruição. São zombadores, escarnecedores e idólatras. Riem das própri |
| `02:40` | @jpmedras | 0 | 2:40 Achei muito bom você se imitando, Gustavo hahahahahahaha deve ter visto esse corte tanto quanto eu |
| `05:32` | @alexlumatau | 0 | 5:32 eu tbm , com a direita , extrema direita e fascistas o negócio é descer a lenha, porrada mesmo, porra de paz e amor com quem quer nos foder, vtnc |
| `06:29` | @lucastomaz9140 | 0 | 6:29 a 7:02 tem potencial pra ser um dos maiores cortes do ano |
| `06:30` | @patrin132o4jnb | 0 | A esquerda que sempre foi e sempre será a violência e a mentira, mas é aquele ditado: "Chame-os do que você é, acuse-os do que você faz." 6:30 |
| `06:35` | @AntonioPinelli-r6s | 1 | 6:35 porra!!!!!!!!!!!!!!!!!!!!!!!! perfeito!!!!!!!!!!!!!!!!!!!!!!!!!!!! |
| `06:42` | @betoh6931 | 7 | 6:42 cortes do machado tá muito bom. |
| `06:45` | @imniautyaldabaot | 0 | Kkkkkkkkkkkk " o fim " Gustavo, são as velhinhas de cabelo roxo. Fala assim: chora baixinho.  6:45 ate um pouco depois descer o porrete.  Carai gustavo, o braço da direita da esquerda levantou sozinho aqui. |
| `06:56` | @lorz2385 | 0 | "6:56"  GM agressivo. Kkkkk! |
| `06:58` | @ViralSora-p3u | 0 | 6:58 isso é música para os meus ouvidos |
| `06:58` | @franciscodeh | 2 | 6:58 É isso, porra |
| `06:58` | @ricardo-l7c4q | 2 | aqui luide 6:58 o seu novo áudio pra live |
| `06:59` | @soto7603 | 0 | 6:59 kkkkkkkk eita porra |
| `07:02` | @lucastomaz9140 | 0 | 6:29 a 7:02 tem potencial pra ser um dos maiores cortes do ano |
| `08:15` | @Alan_do_Brasil | 1 | 8:15 tem dois tipos de Bolsonarista, o "desinformado" e o "desinformador". |
| `09:30` | @patrin132o4jnb | 0 | Antigamente eu ficava me mordendo me perguntando se todo esquerdista realmente acredita nas mentiras que espalham ou se todos sabem que estão mentindo e descaradamente são pessoas malignas. Hoje em dia eu só penso que só |
| `09:30` | @mrthiagohenrique_ | 1 | 9:30 - Exatamente por isso eu  assisto seu canal ! |
| `09:42` | @kfwxzln5yeznwwxdve7e12 | 0 | 9:42 - Mas a maioria dos bolsonaristas são assim. Se desistir de disputar essas pessoas, melhor desistir de qualquer processo de mudança estrutural da sociedade. |
| `09:43` | @patrin132o4jnb | 0 | Já começou a usar as "buzz words", a mesma estratégia dos esquerdistas dos EUA. Já começa a mentir e desumanizar as pessoas que votam na direita pra depois vir com retórica terrorista. "Ah, eles são nazistas, sabe como s |
| `10:00` | @MrAndreisousa | 0 | 10:00 também não respeito e nem desculpo esse segundo tipo |
| `10:00` | @patrin132o4jnb | 0 | É claro que o filhote de marxista em algum momento ia ter que falar da 'burguesinha', dos 'burgueses malvados' grrr Todos os empresários que conheci foram pessoas super humildes, eles dão conselhos incríveis de como muda |
| `10:30` | @andrepessoa608 | 0 | 10:30 concordo! Cheguei a mesma conclusão. Não sou obrigado a tolerar fascista e naz1. Quero que se f0d a |
| `10:31` | @patrin132o4jnb | 0 | Glória a Deus por romper! Aproveita e pede para todo esquerdista com patrão de direita se demitir voluntariamente. Assim pelo menos é menos hipócrita, já que Marx odeia a burguesinha então melhor não trabalhar com esses |
| `10:38` | @freak.leo0 | 0 | 10:38 CUIDADO GUSTAVO, SE O ADRILES VER ESSE VÍDEO, ELE VAI DIZER QUE VOCÊ É UM TERRORISTA QUE QUER SAIR MATANDO OS OUTROS KKKKKKKKKKK |

### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)

| # | Autor | Curtidas | Comentario |
| ---: | :--- | ---: | :--- |
| 1 | @ramondias3037 | 988 | Tiago Santineli foi fundamental pro fim dessa besteira de superioridade moral da esquerda |
| 2 | @LucasSouza-px4db | 661 | Gustavão, fiquei impressionado com a sua agressividade perante ao alimento naquele vídeo do boteco do spectrum. Foi dentro dos comes com extremo vigor. Parabéns |
| 3 | @DiogoGambardella | 593 | Machado, cê tem que ir lá no Desce a Letra Show! Ia ser da hora! |
| 4 | @pedrobrazil1222 | 310 | Que bom que você tá voltando aqui, Gustavão. Tamo junto 🪓 |
| 5 | @fabrizioaraujo819 | 287 | Lembrando que uma bancada do PL foi eleita uma bancada reacionária, temos que fazer a vida deles um inferno. |
| 6 | @Fpires92 | 211 | Gustavo Machado pra senador! |
| 7 | @MarcioEustaquio-x3t | 204 | Passou da hora de dar a esquerda que eles tanto pediram! |
| 8 | @TheRafik.1 | 147 | Santineli, João Pimenta e outros sempre bateram bastante na direita. Realmente já passou da hora dessa frescura acabar. |
| 9 | @davilaercio4363 | 139 | O mau desse vídeo é que ele acaba rápido. |
| 10 | @nullnilnihil | 126 | Queremos versão estendida |
| 11 | @beca-1986 | 100 | Adorando essa nova fase da esquerda |
| 12 | @renatacringe | 83 | Digo mais, a esquerda precisa parar com essa coisa de ser anti-armamentista e se armar também. Eles estão armados e querem nos matar. |
| 13 | @bobdamaconha1874 | 81 | "Zombo mesmo, dou risada, fico feliz" |
| 14 | @joaopaulocruz3001 | 68 | Grande Cauê Moura! |
| 15 | @levimerenciano | 66 | Como diz Luide: tá aí meu macho |
| 16 | @ojtta_8213 | 66 | Nao tenho duvida que o socialismo seja uma alternativa cada vez mais inevitável, haja fome nesse capitalismo |
| 17 | @Joaopauloggarcia | 44 | Gustavo, considere fazer um vídeo sobre a proposta do André Lara Resende de reduzir a taxa selic e o debate que surge em torno do tema (o José Luis Oreiro escreveu sobre). |
| 18 | @theviniso | 39 | Imagino que muita gente aqui torça o nariz pro Jones mas eu acho maravilhoso ter um cara da esquerda radical mais combativo dentro da câmara. |
| 19 | @zebuscape7491 | 38 | Eu tô achando fantástico vendo o machado reagindo , mesmo que possível mente só essa vez , ao Cauê . |
| 20 | @rasczak959 | 35 | Eu sempre fui dessa esquerda da porradaria, mas sofria muito preconceito dos demais esquerdistas. Que bom que estamos nos tornando maioria. |
| 21 | @thiagoaguiar4650 | 34 | @djalmaneto3285  Santineli fez a Redetv botar gente ao vivo, dizendo que existia limite no humor, depois de todos terem passado a mão em "humorista" que só sobe no palco para falar coisas racistas, homofóbicas... Já pautou o próprio Bolsonaro, a grande mídia... Fazendo eles serem obrigados a entrarem em clara contradição! Sem contar que faz um trabalho de base, nas ruas, muito mais importante do que a grande maioria dos que se acham de esquerda e nunca foram nem em uma ocupação! |
| 22 | @gilvanmartins5372 | 33 | É isso mesmo. Esquerda paz e amor é o caralh... |
| 23 | @RENATASOLE | 31 | Também não sinto 1 pinguinho de pena. Essa gente queria ver a gente se phodendo. |
| 24 | @ladislau. | 31 | Agora é a esquerda do antigo testamento. Pocas idéia com bolsomínion. |
| 25 | @CasterLZ | 31 | Problema da esquerda (e da direita tb) é achar que todo mundo que se identifica com a pauta vem pra agregar... |

### 11.6 Faixa Intermediaria (Mediana de Curtidas)

> Comentarios no meio da distribuicao — representam o participante tipico, nao a minoria mais curtida.

| Autor | Curtidas | Comentario |
| :--- | ---: | :--- |
| @lucasxzz-r2h | 0 | @milhouse777  Exatamente, por isso que os vídeos dele sobre política são lotados de desinformação. |
| @lucasxzz-r2h | 0 | @The_atlazin Isso não é debate sério. |
| @RenanBandeira-f6o | 0 | ​@The_atlazinnum é. Essa esquerda metida a intelectual é lixo puro |
| @daBunky | 0 | ​ @Diego_Curcino  ainda bem que falar bosta é de graça, bróder. dá pra ver que foi criado pra se sensibilizar só com o próprio umbigo, hein, machão? pqp já vi "hot take" pior, mas esse tá nos meus top 10. argumento dos cara contra o voto feminino em 1920 e pensa que não é asneira. |
| @Gatinha_Comunista_sz | 0 | 💟💟💟💟 |
| @theviniso | 0 | O foda é que os candidatos com menos intenção de voto nunca são chamados pra esses debates. Se for só pra ganhar exposição isso não vale a pena não. |
| @lucasangelo9096 | 0 | ​ @prosafutebolistica9707-b6z  apoiava e ainda ia junto |
| @marcosdonate7477 | 0 | ​ @prosafutebolistica9707-b6z na boa? Nem precisou disso! Bastou fazer um boicote e parar de comprar ou consumir nesses lugares que eles sentiram o pesos das contas e voltaram atrás! |
| @Krusty-uj8ld | 0 | A que atira em pescoço de peão no meio de universidade?! 😅 |
| @deuvaldirporfilholiberober9998 | 0 | Chora lula tetra kkkkkkk |
| @deuvaldirporfilholiberober9998 | 0 | ​ @wil-1989 eu não  acredito  nisto não |
| @wil-1989 | 0 | @deuvaldirporfilholiberober9998  como assim não acredita?! Tô falando de uma medida anunciada pelo governo, é um informação publica |

### 11.7 Comentarios sem Nenhuma Curtida

| Autor | Comentario |
| :--- | :--- |
| @regisscardoso1 | 2:18 tb! ZERO EMPATIA com golpistas! E esses q foram pro Paraguai e se fu;d;eram com o banco lá, tb ZERO!!! |
| @caraminholasdaminhacabeça | Voce e outros influenciadores fazem um trabalho de utilidade pública desmascarando e humilhando esses escroques de direita. Burros, mentirosos  e perversos |
| @inteligenciacritica | A revolução socialista começa no plano nacional, desenvolve-se no plano internacional e culmina no plano mundial. — Leon Trotsky, A Revolução Permanente (1930) |
| @TIOGIL2978 | TUDO BEM ENGR0SSAR O TOM DOS DEBATES MAS TENHAM SEMPRE COM0 4LV0 PRINCIPAL OS POLITICOS.👉O FOCO É RESOLVER NOSSO PROBLEMA👉👈👈 NÃO SÓ OS POLITICOS DA DIREITA, É IMPORTANTE A GENTE CHAQUALHAR OS POLITICOS DA ESQUERDA TAMBÉM |
| @EduardoSantosdaSilva-k8t | UP |
| @cristoferconde7703 | Acabou faz muito tempo, essa imagem que pregou foi a direita amigão |
| @YuriDantasdaSilva | Brabo |
| @bardaollin | asdf |
| @ANDREBATISTABORGE | #jones2030 |
| @caiobayer9422 | Você precisa desesperadamente de Jesus, e enquanto não tiver um coração contrito, só causará o mal achando que é o bem - e o mesmo ocorre dentro do bolsonariamo. Cegos guiando cegos... arrependa-se enquanto há tempo |
| @ArthurSimone | Essa esquerda PT/PSOL cirandeira era bastante influenciada pelo Partido Democrata norte-americano. O mesmo partido que agora tbm acordou depois de 2 mandatos do Trump na cabeça. |
| @raquelmello3126 | Gustavo está confuso com o conceito de bolsonarista. Ser liberal não é ser bolsonarista. Bolsonaristas são fascistas. Então, os caras com quem ele conversa são liberais por não entenderem a realidade. Já bolsonaristas sabem o que os bolsonaros são, compreendem o que representam e endossam. Para bolsonaristas, tiro, por… |

### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)

| Autor | $H_{char}$ | Curtidas | Comentario |
| :--- | ---: | ---: | :--- |
| @eduardokok | 4.98 | 1 | Cara, na boa, em 2018 ok ter sido enganado por esse bando de malditos dessa famílicia. Hj não tem mais essa desculpa né? Se votam neles, eles são IGUAIS! ELES PENSAM DO MESMO JEITO, ELES NAO SE IMPORTAM! |
| @BeltranoDaSilva | 4.93 | 0 | Um ponto e talvez o maior ponto efetivo sobre dark woke  Que eu vi comentários contra isso que é zombar de POBRE DE DIREITA  Pq vc fazer esse humor, tocar nesse meme vc bem abre conversa, diálogo e na verdade é melhor explicar a questão da luta de classes  Sim, eu concordo, no caso é necessário APROFUNDAR o debate mais, sim, a questão é, que novamente aqui quem fala isso, a esquerda É A SANTA NO M… |
| @dani_molinha | 4.88 | 1 | 12:42 não é fazer piada com minorias... É DEVOLVER O CONSTRANGIMENTO, kkkkkkkkk |
| @regisscardoso1 | 4.83 | 0 | 2:18 tb! ZERO EMPATIA com golpistas! E esses q foram pro Paraguai e se fu;d;eram com o banco lá, tb ZERO!!! |
| @revouirgaming144 | 4.81 | 0 | O Cauê distorceu! ... E isso é ruim. O verbo é "WAKE" : Acordar ! ... ( Awaken > Acordado! ... estava dormindo > Acordou! ... E Acordou, é a o verbo no inglês para WOKE. )  Lembra o " Gigante Acordou ? " Seria traduzido para o Inglês como: " The Giant Woke ! " ... O Gigante está acordado: " The Giant has Awaken! "  ... Quando alguém falar um termo na internet, que é novo: PESQUISE. Porque aqui vir… |
| @KiLE847 | 4.77 | 0 | https://youtu.be/deEXaVt3EgE?is=u053qGdE8B4xfuK0  História da China pelo canal Nostalgia.  Esse canal é bom porque fornece informações como se fosse um filme, sendo assim fazendo com que até a pessoa preguiçosa tenha acesso a conhecimentos. |
| @oidenilsonrj | 4.76 | 1 | FECHADO COM GUSTAVO MACHADO: METE O PÉ NO PROTO FASCISTA antes que ele comece a marchar de camisa preta! |
| @eudessilva8337 | 4.76 | 0 | o despertar pós virada contra os fascistas: youtube.com/watch?v=pqp0xqzRQOs / youtube.com/watch?v=3BAbkgLqao4 molotovs sensoriais atingindo os 2 lados. se posicione. |
| @FilipeMarcon | 4.69 | 0 | Esquerda NÃO PACIFISTA mas que não tem culhões pra chamar Lula de criminoso pq sabe que vai perder o público e, logo, a receita no youtube? Essa é boa! Radicalismo de esquerda playboy nunca produziu NADA nesse país, malandro. Vcs insistem nessa poha de evangelho marxista que não tem capacidade nenhum de unir a população,. Pelo amor, até quando isso? |
| @daBunky | 4.66 | 0 | ​ @Diego_Curcino  ainda bem que falar bosta é de graça, bróder. dá pra ver que foi criado pra se sensibilizar só com o próprio umbigo, hein, machão? pqp já vi "hot take" pior, mas esse tá nos meus top 10. argumento dos cara contra o voto feminino em 1920 e pensa que não é asneira. |

### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)

> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente para nao transformar emoji em prova de automacao.

| Autor | $H_{char}$ | Texto literal | Classificacao |
| :--- | ---: | :--- | :--- |
| @marcelopaes22 | 0.0 | `👏👏👏👏` | Reacao afetiva |
| @marcussodre5662 | 0.0 | `💪👍🏿👍👏🏿` | Reacao afetiva |
| @aposthorovaldemijosaidiab8054 | 0.0 | `👍👍👍` | Reacao afetiva |
| @allancorr | 0.0 | `👍` | Reacao afetiva |
| @luciosteles | 0.0 | `👏🏿👏🏿👏🏿👏🏿👏🏿👏🏿` | Reacao afetiva |
| @adilsoncostta3237 | 0.0 | `😮😮😮😮😮😮😮 ❤❤❤❤❤❤❤` | Reacao afetiva |
| @luizclaudiovieiradonascime1103 | 0.0 | `❤❤❤❤❤` | Reacao afetiva |
| @leo-dower.at.github.go.c | 0.0 | `😮` | Reacao afetiva |
| @gaetanoesposito2952 | 0.0 | `🪓` | Reacao afetiva |
| @ricardochristofaro561 | 0.0 | `👏🏻👏🏻👏🏻👏🏻👏🏻` | Reacao afetiva |

### 11.10 Contraditorio Interno — Criticas ao Proprio Canal

> Publicar a critica a si mesmo e o que separa auditoria de propaganda. Estes comentarios atacam a conducao do programa, nao o alvo politico do video.

| Autor | Curtidas | Critica |
| :--- | ---: | :--- |
| @AlexandreGuimaraes-r7g | 0 | Às vezes eu acho que o povo que entra na da esquerda paz e amor são aqueles acovardados e que por isso acham que tudo se resolve no diálogo, só que esses mesmos esquecem que a parte mais poderosa dos nossos inimigos quer nos matar e, se eles querem nos matar nunca irão dar atenção ao nosso ponto de vista ao contrário, pois já foram para o tudo ou nada. Então, eu só acho que as pessoas mais "física… |
| @tuliofrodrigues | 0 | ​​ @MiPad-mg6zt nao posso concordar com você. A incoerência da sua argumentacao reside no fato de que voce considera apenas os aspectos formais. O que você chama de fazer terror psicológico nada mais é do que esclarecer pra população o plano de governo do candidato da oposição. Basta vce procurar os planos de governo do bolsonaro pai e verá que ele chegou a planejar cortes de mais de 60% do orçame… |
| @MiPad-mg6zt | 0 | ​ @tuliofrodrigues  Túlio, para de meter espantalho pra passar pano kkkk. Ninguém falou que é proibido debater proposta ou corte de orçamento.   O problema é que o Wesley não fez "debate de propostas". Ele disse na cara de um conhecido diabético que ia achar ótimo cobrar mil reais no remédio dele pra ganhar comissão e ver ele se ferrar.   O próprio Wesley já admitiu aí em cima que o método foi pur… |
| @tuliofrodrigues | 0 | ​ @MiPad-mg6zt  Não há espantalho, apenas levei seu raciocínio às últimas consequências.  Quanto ao "problema do Wesley", que você moraliza ao ponto de classificar como "terrorismo psicológico", trata-se tão somente de um recurso retórico, que, ainda que questionável, se ancora na realidade: o projeto do Flávio é um projeto de cortes em programas sociais, aí incluído o Farmácia Popular (criado por… |
| @MiPad-mg6zt | 0 | ​ @tuliofrodrigues  Ok, você mesmo escreveu que mentir não vale, mas fez um malabarismo gigante pra passar pano pro Wesley, que literalmente inventou história de remédio a mil reais e comissão pra apavorar gente doente kkkk.  Mas o que chama atenção nisso tudo nem é a sua passada de pano, é a loucura de onde vocês foram parar. Vocês acham que tão numa guerra santa contra o "demônio", tocam o terro… |
| @tuliofrodrigues | 0 | ​ @MiPad-mg6zt    "Vocês acham que tão numa guerra santa contra o "demônio", tocam o terror psicológico em quem tá do lado, e pra quê? Pro político de estimação continuar rindo à toa com fundão bilionário enquanto o trabalhador comum — o mesmo que vocês aterrorizam — continua tomando fumo com imposto no consumo e violência na rua. (...) viraram só bucha de canhão de uma histeria que não melhora em… |
| @dbr1to | 0 | ​ @Bobi.Mauley420 nunca vi bolsonaro ou nikolas promovendo pauta libertaria. MBL nos primórdios sim, Monark e Kogos tbm desde sempre, mas eles são minoria. A direita majoritária é conservadora e gosta de presenca estatal. Quem defende justiça privada, polícia privada, direito de portar fuzil e liberdade de expressão irrestrita não enche nem uma kombi.  Percebe-se q vc se informou sobre o kirk por… |
| @lucasxzz-r2h | 0 | @RFL22  Não serve mesmo não. Nem é o maior foco de captura de seguidor que os políticos de hoje em dia tem, como Jones Manoel, que explodiu após debater com o Ex-leão, e justamente, mostrar pra todo mundo como ele não sabe defender o que ele mesmo acredita. Melhor continuar assim mesmo, com certeza a esquerda radical já tem gente o suficiente pra conquistar qualquer coisa. |

### 11.11 Mensagens de Perfis Monitorados e Contas da Watchlist

> Rastreamento forense direto: exibe o teor literal das mensagens postadas por contas previamente identificadas no Dossie de Astroturfing / Militancia Coordenada.

| Autor | IMC Score | Grau Certeza | Curtidas | Comentario Literal |
| :--- | :---: | :--- | :---: | :--- |
| **@jpbrilhante5373** | `72.0` | Militância Coordenada | 0 | Seu corte maravilhoso com aquele seboso do Adriles, se tornou exemplo do fim da tendência a passar a mal na cabeça de bolsonarista escroto. |
| **@portaldiogoalvino** | `58.0` | Militância Coordenada | 0 | A questão não é se o Elon Musk é bom ou ruim, mas como o dinheiro do mundo funciona. Quando sai a notícia de que ele vai investir trilhões em inteligência artificial, em um momento onde o mundo precisa de comida e moradia, a gente percebe o tamanho do problema. Para entender isso, pensa em como funciona uma mangueira d… |
| **@NeferpitouUu** | `54.0` | Militância Coordenada | 0 | Tantos videos e conteudos sobre política e você não viu nenhum  Parabéns por ser um analfabeto funcional, que palpita antes de aprender sobre o que está funcionando |

### 11.12 Teste de Brigada Temporal

| Parametro | Valor |
| :--- | :--- |
| Aplicavel | NAO |
| Resolucao mediana dos timestamps | 86400.0 s |
| Minutos distintos observados | 23 |
| Media de mensagens por minuto | 39.65 |
| Picos com Z > 3,0 | 1 |
| Fundamento | resolução de 86400s impede leitura por minuto |

> **Limite declarado:** sem resolucao de segundos nao existe teste de coordenacao temporal. A ausencia de picos nesta base mede a granularidade da fonte, nao a inexistencia de coordenacao.

---

*Base auditada: 912 comentarios. Gerado por `scripts/auditar_publico.py` em 2026-11-09 03:34:17 BRT.*


---

### 11.13 Atores e temas que organizaram a conversa

| Ator / Tema | Menções no auditor | Curtidas acumuladas | Leitura |
| :--- | ---: | ---: | :--- |
| **Lula** | 35 | 57 | Nomeado em disputas sobre governo, voto e programas sociais |
| **Cauê Moura** | 21 | 155 | Fonte reagida e possível convidado |
| **Jair Bolsonaro** | 18 | 50 | Aparece por condenação, golpe e pandemia |
| **Flávio Bolsonaro** | 12 | 8 | Associado à eleição e ao Master |
| **STF** | 4 | 8 | Contexto judicial |
| **Donald Trump** | 2 | 0 | Referência lateral |
| **Tarcísio de Freitas** | 1 | 1 | Menção isolada |
| **Renan Santos** | 1 | 1 | Menção isolada |
| **Load Comics** | 1 | 1 | Referência cultural |
| **MBL** | 1 | 0 | Menção isolada |

A audiência nomeia Lula com mais frequência do que qualquer outro ator, mas isso não significa apoio majoritário. O contexto varia entre defesa do governo, crítica ao PT e acusações sobre programas sociais. Cauê é o segundo nome mais presente, quase sempre como fonte admirada ou como destino desejado para uma entrevista.

Fora do ranking automático, Tiago Santineli, Adrilles, Janones, Pavanato, Nicolas e Jones Manoel aparecem como referências de comunidade. O comentário mais curtido do vídeo é justamente sobre Santineli, o que mostra a importância de figuras anteriores na formação da identidade do público.

### Perfis que mais participaram

| Autor | Mensagens | Respostas | Leitura |
| :--- | ---: | ---: | :--- |
| `@duda.1441` | 14 | 14 | Participante de thread, não spammer |
| `@patrin132o4jnb` | 14 | 0 | Revisor sistemático com timestamps e críticas longas |
| `@dbr1to` | 13 | 13 | Responder recorrente |
| `@tuliofrodrigues` | 12 | 11 | Argumentação em respostas |
| `@MiPad-mg6zt` | 8 | 7 | Crítico do canal com thread extensa |
| `@thiagoaguiar4650` | 8 | 8 | Defensor de Santineli e do dark woke |
| `@lucasxzz-r2h` | 8 | 7 | Crítico da generalização |

A distinção entre volume e coordenação é essencial. Ter 14 mensagens não é, por si, comportamento de bot. `@duda.1441` escreve relatos pessoais e participa de threads. `@patrin132o4jnb` publica comentários longos, com entropia de caractere média de 4,382, e cita minutos distintos do vídeo. O padrão é de **revisão sistemática**, não de cópia.

### Watchlist: alerta sem confirmação local

Três contas cadastradas aparecem uma única vez: `@jpbrilhante5373` (IMC 72), `@portaldiogoalvino` (IMC 58) e `@NeferpitouUu` (IMC 54). O campo de polo está vazio nas três. O status automático “Militância Coordenada” não pode ser elevado a fato a partir de uma mensagem isolada e sem vínculo observável com scripts, rede ou rajada temporal.

---

### 11.14 Inclinação do público e leitura humana dos comentários

**Universo:** 912 comentários, 689 autores, 5.786 curtidas. A mediana de curtidas é zero; 52,5% dos comentários não têm curtida. O Gini de 0,9306 e a concentração de 63,4% no top-10 mostram que a conversa é uma cauda longa com poucos comentários muito visíveis. Isso não mede a distribuição de opiniões: mede a distribuição de aprovação visível.

**Estrutura:** o JSON oficial registra 635 raízes e 277 respostas, taxa de 30,4%. O campo `is_reply` é sempre `true` na fonte; a classificação correta usa `parent_id`. A maior thread tem 16 respostas. Uma mineração exploratória havia encontrado 629 raízes; para a narrativa final, prevalece o JSON oficial, que é a fonte usada pelo motor.

**Tom:** 65,0% neutro, 13,9% escárnio, 13,8% elogio, 3,6% indignação e 3,6% técnico. O léxico é determinístico e não captura ironia ou contexto. A leitura humana confirma um público altamente polarizado, mas não permite converter essas categorias em porcentagem de apoio político.

### O que o público aprovou

Os comentários mais curtidos aprovam a disposição de confronto. `@ramondias3037`, com 988 curtidas, afirma: “Tiago Santineli foi fundamental pro fim dessa besteira de superioridade moral da esquerda”. `@fabrizioaraujo819`, com 287, diz que a bancada do PL foi reacionária e que é preciso “fazer a vida deles um inferno”. `@zzsats` relata ter migrado da direita para a esquerda acompanhando canais comunistas e agradece ao react.

Há também uma dimensão de comunidade e entretenimento. O elogio à agressividade de Gustavo ao comer no Spectrum recebeu 661 curtidas. O pedido para ir ao Desce a Letra Show recebeu 593. Isso mostra que parte do engajamento não é avaliação do argumento, mas reforço de vínculo com o apresentador.

### O que o público criticou

As críticas mais substantivas têm três alvos.

**1. Generalização.** `@lucasxzz-r2h`: “Inacreditável alguém com tantos vídeos e conteúdos sobre política, ter um pensamento tão raso assim quando se trata de pessoas com opiniões políticas. Acha que as pessoas são preto no branco.”

**2. Abandono do eleitor iludido.** `@kfwxzln5yeznwwxdve7e12`: “9:42 - Mas a maioria dos bolsonaristas são assim. Se desistir de disputar essas pessoas, melhor desistir de qualquer processo de mudança estrutural da sociedade.”

**3. Retórica do ódio e autodescrição.** `@MiPad-mg6zt`: “Quando você diz que desejar o pior pra alguém na cadeia é só ‘estratégia retórica’, e que a saída agora é ‘descer o porrete’ e abraçar o ódio, você não tá sendo revolucionário. Você só tá confessando exaustão.”

Essas falas são publicadas também na §11 automática. Elas impedem que o relatório seja lido como propaganda pró-canal.

### Segunda tela: onde o público voltou

Foram extraídas 36 citações de minutagem feitas por 21 autores. A maior concentração está no decil de 40–50% do vídeo, com nove citações. O trecho `00:06:29–00:07:02`, que contém “descer o porrete”, é repetidamente apontado como potencial corte.

Outros pontos citados são `00:02:18`, `00:02:40`, `00:05:32`, `00:06:45`, `00:08:15`, `00:09:42`, `00:10:31`, `00:12:42`, `00:13:33` e `00:14:19`. Essas âncoras mostram percepção de momentos retoricamente fortes, mas não são telemetria de publicação. O auditor registra 23 minutos distintos e um pico diário com Z 4,6; como a resolução é de 86.400 segundos, esse pico não pode ser sincronizado a uma fala.

### Reação afetiva, suspeitos e bots

O motor estimou 22 mensagens sintéticas e 770 orgânicas. O auditor, com método distinto, registrou 58 comentários abaixo do limiar de entropia, dos quais 34 eram reação afetiva sem conteúdo. Emojis, `<3` e risadas **não são bots**.

Os oito perfis marcados como suspeitos escreveram apenas duas ou três mensagens curtas. Entre elas estão `@ManuGama-x4d` (“Top❤”, “Top”), `@PFaust1155` (“Cirúrgico”, “Up”), `@leo-dower.at.github.go.c` (“😮”, “🎉”) e `@tiagoleite3387` (“❤️”, “❤”). A evidência não sustenta a frase do DISARM “alto volume”. O alerta T0019, com 97% CRÍTICO, é um **falso positivo de classificação**.

### Near-duplicates e coordenação

Foram analisados 855 textos, com 850 únicos, 25 pares Jaccard confirmados e nove grupos. Nenhum script político foi confirmado. Os oito suspeitos são “muito bom”, palmas, “Boa Gustavo!!”, “Engajamento”, “Jones Manoel”, “excelente vídeo!”, “Bom demais!” e alongamentos de “muito bom”. A rede bipartida autor↔frase está vazia: zero frases coordenadas, zero autores e zero arestas.

Isso não prova ausência de qualquer coordenação fora da amostra. Prova que a base disponível não contém evidência suficiente para sustentar H3.

### Reconciliação da matriz ACH

O motor escolheu **H2: Militância Emocional Sem Coordenação Central**, com zero inconsistencias, contra uma de H1 e zero de H3. A escolha repousa na evidência E3, que rotula oito perfis de duas ou três mensagens como “alto volume”. Essa premissa é incorreta.

A leitura pericial é:

* **H1, orgânica:** compatível com a diversidade, entropia alta, autores únicos e ausência de scripts.
* **H2, militância emocional:** compatível com o tom, a comunidade de referências e a participação engajada, mas não demonstrada como fenômeno distinto de H1.
* **H3, coordenada/CIB:** não sustentada pela base.

O veredito automático H2 permanece registrado no README por fidelidade ao JSON. Ele não recebe percentual de confiança e não deve ser apresentado como conclusão pericial robusta. A reconciliação é explícita: H1 e H2 são empiricamente indistinguíveis neste acervo; H3 é a hipótese com menor suporte.

### Conclusão de público

O público é majoritariamente **adesivo e comunitário**, com uma minoria crítica vocal e tecnicamente elaborada. A conversa é heterogênea o bastante para não sustentar acusação de automação ou astroturfing. O dado mais forte é a concentração de aprovação em poucas mensagens, não a presença de comportamento coordenado.
