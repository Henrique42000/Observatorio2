# DOSSIE R223 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## ENGENHEIRO LÉO PAGA DE MACHO E APANHA DE MALÉVOLA | Canal: Felipe Durante

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_998HLbPIcxE.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_998HLbPIcxE.json) | Hash: `74abe5cde8d6caa062123cd0a3cb028d1575a3861114ca7ca0b74ce51f2f8d07`
* **Telemetria Forense:** [`dados/forense/forense_998HLbPIcxE.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_998HLbPIcxE.json) | Hash: `48908a9e12340f25e01143f362313b1ac7372ef84e123c7fe85de900cee67646`
* **Auditoria de Publico:** [`dados/auditoria_publico_998HLbPIcxE.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_998HLbPIcxE.json) | Hash: `d30103fd7bc9a58b03cd9d92c7ee5b8549841b23d9cf7fe0dbf7e93e99f6f1c3`
* **Replay de Live Chat:** [`dados/live/live_chat_998HLbPIcxE_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/live_chat_998HLbPIcxE_stream.jsonl) | Hash: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 130,023 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 5,682 curtidas | Ratio Likes/Views: **4.37%** |
| **Comentários Processados** | 1,048 comentários auditados | |
| **Autores Únicos Identificados** | 778 autores | |
| **Autores de Msg Única (Orgânicos)** | 639 (82%) | |
| **Taxa Global de Engajamento** | **5.176%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-22 14:32:39 → 2026-11-24 01:48:09 (2115 min)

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
* **Entropia de Caractere Media ($H_{char}$):** $3.836$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.297$ bits/token
* **Herdan's C Medio:** $0.974$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$ com texto):** **4 mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** 13
* **Mensagens Organicas Estimadas:** 923

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 1006 | **Textos Unicos:** 1002
* **Pares Jaccard Confirmados (J >= 0,75):** 18
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 7


**Scripts Suspeitos:**
| Script | Ocorr. | Autores |
| :--- | :---: | :---: |
| *"Alerta de Fofura 😂😂😂..."* | 5x | 5 autores |
| *"Apanhou foi pouco!..."* | 3x | 3 autores |
| *"Tem que apanhar..."* | 2x | 2 autores |
| *"Head Shot 😂😂😂😂..."* | 2x | 2 autores |
| *"Pediu o contato e o contato veio..."* | 2x | 2 autores |
| *"olho no lance..."* | 2x | 2 autores |
| *""Chapéu de fascista é marreta"..."* | 2x | 2 autores |


### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 5**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@Blackmiro_TV** | 15.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@TCODESERTSTORM** | 15.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@TheGios100** | 64.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@inceptionize1** | 72.0 | 2 | Militância Coordenada | ⚠️ Monitorado |
| **@juliaverissimo55597** | 65.0 | 3 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@fenix.cosmos` | 21 | 4.142 | 4% |
| `@desaparecido-nn6` | 15 | 3.869 | 26% |
| `@AkaTDOV` | 7 | 3.184 | 42% |
| `@aarcanj0` | 7 | 4.413 | 14% |
| `@nandohenriques2975` | 7 | 4.388 | 0% |
| `@wellingtonmartinsdasilva3485` | 7 | 4.226 | 0% |
| `@SlC7RL7` | 6 | 4.199 | 0% |
| `@ljdallacosta` | 6 | 3.553 | 66% |
| `@NilsonOliveiraJr.` | 6 | 4.177 | 0% |
| `@Osmotocas-g3l` | 5 | 3.840 | 20% |
| `@jefgir1097` | 5 | 4.006 | 20% |
| `@nativaindocil` | 5 | 1.988 | 80% |
| `@luckyman5958` | 5 | 3.482 | 60% |
| `@antoniocarlosnascimentoram7003` | 5 | 4.461 | 0% |

**Total de Perfis Suspeitos (alto volume + baixa diversidade):** 5

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** 0
* **Nos na Rede (autores):** 0
* **Arestas (participacoes):** 0

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* **`T0019`** (Influence Bots / Controlled Accounts) — **ALTO 85%**
  * Evidencia: 5 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |
| :--- | :---: | :---: | :---: |
| **5 perfis com comportamento suspeito (volume alto + single-topic > 70%)** | I | C | C |
| **Escores de Inconsistencia** | **1** | **0** | **0** |
| **Classificacao / Veredito** | 1 | 🟢 **VENCEDORA** | 0 |

**Conclusao Forense:** Hipotese vencedora: **H2: Militância Emocional Sem Coordenação Central**

---

## 11. Publicacao de Comentarios (Base Integral Consultavel)

> **Principio:** todo numero deste volume precisa ser reconferivel. Esta secao publica os comentarios que sustentam as metricas acima, com autor, curtidas e texto literal. Fonte: [`dados/comments/comments_998HLbPIcxE.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_998HLbPIcxE.json) e [`dados/auditoria_publico_998HLbPIcxE.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_998HLbPIcxE.json).

### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao

| Metrica | Valor | Leitura |
| :--- | ---: | :--- |
| Comentarios na base | 1043 | Universo auditado |
| Autores unicos | 778 | Diversidade de vozes |
| Curtidas somadas | 4907 | Peso total da conversa |
| Media / Mediana | 4.7 / 0 | Cauda longa: media muito acima da mediana |
| Maximo em um comentario | 582 | Pico de adesao |
| Indice de Gini das curtidas | **0.944** | 0 = igualdade perfeita, 1 = concentracao total |
| Comentarios com zero curtidas | 69.0% | Volume de reacao silenciosa |
| Concentracao top-5 / top-10 | 37.6% / 52.5% | Quanto do engajamento esta em poucas mensagens |
| Comentarios-raiz (1o nivel) | 778 | Conversa efetivamente iniciada |
| Respostas (threads) | 265 | Dialogo, nao so despejo |
| Maior thread | 39 respostas | Ponto de maior disputa |

> ⚠️ O campo is_reply da fonte é sempre true (threads achatadas); a classificação acima usa parent_id.

### 11.2 Perfil Discursivo (Lexico PT-BR)

| Registro | % da base | Significado |
| :--- | ---: | :--- |
| **neutro** | 69.0% | Sem marcador lexico dominante |
| **escarnio** | 20.6% | Zombaria, desqualificacao por riso |
| **elogio** | 6.2% | Aprovacao do canal ou de terceiro |
| **indignacao** | 2.4% | Acusacao moral, denuncia |
| **tecnico** | 1.7% | Argumento verificavel, dados, institucional |

> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. Nao substitui leitura humana: serve para dimensionar o tom dominante.

### 11.3 Atores Nomeados pelo Publico

| Ator | Mencoes | Curtidas acumuladas |
| :--- | ---: | ---: |
| **MBL** | 9 | 1 |
| **Renan Santos** | 4 | 0 |
| **Jair Bolsonaro** | 2 | 1 |
| **Lula** | 1 | 0 |
| **Carlos Bolsonaro** | 1 | 0 |
| **Donald Trump** | 1 | 1 |
| **Michelle Bolsonaro** | 1 | 1 |
| **Globo** | 1 | 1 |

> Quem o publico nomeia revela sobre o que ele efetivamente falou — diferente de sobre o que o video falou.

### 11.4 Segunda Tela — Minutos Citados pela Audiencia

**22 citacoes de minutagem** feitas por 21 autores distintos.

| Decil do video | Citacoes |
| :--- | ---: |
| 0–10% | 3 |
| 10–20% | 4 |
| 20–30% | 8 |
| 30–40% | 5 |
| 40–50% | 1 |
| 50–60% | 0 |
| 60–70% | 1 |
| 70–80% | 0 |
| 80–90% | 0 |
| 90–100% | 0 |

| Minuto | Autor | Curtidas | Comentario |
| :---: | :--- | ---: | :--- |
| `00:00` | @marcelosoares4679 | 1 | 23:59 Você é homem biológico 00:00 Essa mulher abriu minha cabeça |
| `00:58` | @thiagoaguiar4650 | 0 | 0:58 ela fala "não me defende" querendo dizer "não, me solta que eu vou ali resolver uma parada!" huahauhauaha |
| `01:15` | @mthsg1311 | 0 | 1:15 Sugiro ele mudar o nome de guerra pra Encrenqueiro Léo! 😂😂😂 |
| `02:48` | @adrianojosedasilva7675 | 0 | 2:48 é o mesmo cara que foi até o estande do Nando Moura numa exposição de carros e deu dois tapas na cara dele. O cara foi até o local de trabalho do Nando Moura agredir ele. Por mais errado que seja o Nando Moura, esta |
| `03:33` | @MaokiDLuffy | 0 | 3:33 nao precisa de gordofobia. Ele nao é babaca pq é gordo, ne? |
| `03:35` | @exerciciospeleodontologia7539 | 0 | 3:35 Especifique, Durante, porque foram muitas as vítimas em debates do camarada Jones. |
| `04:03` | @mayzepam | 0 | 4:03 ela é muito close errado, mas nesse caso específico aí ela tá corretíssima |
| `04:30` | @RaulXavier-c6f | 0 | 4:30 7:15 |
| `04:40` | @mjaex85 | 0 | 4:40 O famoso headshot do CS. 😂 |
| `04:41` | @FelipeSousa-k2t | 0 | 4:41 ô lapada seca 😂😂😂😂 |
| `04:41` | @Mauricio.csouza1 | 7 | Sujeito tem o reflexo de um jabuti, nem tentou sair ou colocar a mão 4:41 |
| `05:15` | @Istoeumapemba | 1 | 5:15 "Duuuung!!! (In nomine Patri, Filli, Espiritu Santi...)" |
| `05:27` | @fernandamendes9056 | 0 | 5:27 tomara que seja uma cirurgia pra implantar cérebro |
| `05:42` | @luizdossantos6205 | 1 | 05:42 desenterrou um dos eventos mais constrangedores da nossa sociedade 😂😂 |
| `05:52` | @Errante9296 | 0 | 5:52 É o protocolo Antoni Garotinho 😅 |
| `06:14` | @paulagfsoares | 0 | 6:14? "Que macho é esse?" É MACHOcado.  Desculpa, não resisti. |
| `06:45` | @mikaelsza | 0 | 6:45 Pessoalmente, acho que a Malevola seria até mais forte! Eng. Leo tem uma cara de molengão! Mesmo sendo mulher trans, foi "mais homem" que o Eng. Leo! 😂😂😂😂 |
| `06:59` | @yaralcantara | 0 | 6:59 né 😂 |
| `07:00` | @ThiagoSDSousa | 1 | 7:00 com uma mira boa dessas ele deve até tá com medo de falar merda de novo e tomar mais uma kkkk |
| `07:15` | @RaulXavier-c6f | 0 | 4:30 7:15 |
| `09:31` | @Tallespk | 0 | 9:31 Anão de Embu. De embu das artes |
| `13:55` | @gabrielburkle | 1 | 13:55 - Foi atrás do corte. Achou o corte. Segue o baile! |

### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)

| # | Autor | Curtidas | Comentario |
| ---: | :--- | ---: | :--- |
| 1 | @bru3raya666 | 582 | E dizem que debate nao abre a cabeça 😂😂😂😂😂 |
| 2 | @Renatotatoeumesmo | 377 | Eng leo foi lá pra conseguir um corte e conseguiu 😂😂😂 |
| 3 | @AlcoolEmGel-q9i | 326 | O megafone foi tão preciso, que ele deixou de virar transfobico na hora. Quero ELA presa, essa mulher não pode ficar solta. kkkkkkkkkkkkk |
| 4 | @Yoiti_Ojisan | 281 | É triste como é naturalizado o crime e desrespeito com pessoas trans. |
| 5 | @FelipeDurante | 277 | O que o transfobico tem mais que eu, vc e todo mundo?😂 |
| 6 | @bonsai.mineiro | 197 | Pediu contato e o contato veio |
| 7 | @rikae06.10 | 159 | Nunca achei que veria a MALÉVOLA no seu canal KKKKKKK |
| 8 | @joaocunha1343 | 136 | Chapéu de fascista é megafone. |
| 9 | @Tiago90fps | 122 | "Eu quero ela presa agora" kkkkkkkk |
| 10 | @DarcioVieira | 119 | Resetou o sistema. O cara aprendeu a usar os pronomes corretos em relação à Malévola |
| 11 | @IsraelMartins1984OFC | 104 | Minha preocupação é com o estado de saúde do megafone depois de entrar em contato com essa substância tóxica |
| 12 | @toyoale | 104 | Barulhão que a testa do tetola fez quando o microfone bateu 🤣 |
| 13 | @gleidsonduarte2817 | 96 | Depois da megafonada na testa, consertou parte dos neurônios, aprendeu a tratar da forma correta!😂😂😂😂😂 |
| 14 | @renelfcr | 80 | heaaaddd shooooottttt kkkkkkk |
| 15 | @lucasclim1982 | 69 | Tem mais é que apanhar kkk |
| 16 | @iliciojr | 68 | Infelizmente eu aprendi cedo que a violência é o único remédio pra alguns tipos de preconceitos. Acreditem, na grande maioria das vezes, esse tipo de gente criminosa só para quando a força física se impõem. |
| 17 | @xordep2 | 64 | Alerta de fofura, família kkkkkkkk A gente precisa de um edit com aquele efeito sonoro de TUNC no vídeo dele tomando na cabeça |
| 18 | @ramon5375 | 62 | "primeiro é tapa na cara,depois é prendeu matou" enge, leo |
| 19 | @thiagodesouzacosta | 57 | "Chapéu de Fascista é Marreta... ou Megafone." 😅 Ditado atualizado com sucesso. |
| 20 | @celaro | 55 | kkkkkkkkkkkkkk hipótese: paulada na cabeça cura transfobia |
| 21 | @4tni | 49 | Tem o método de ensino do Paulo Freire e tem o método de ensino da Malévola. 😅😅😅😅 |
| 22 | @DaviVieira-gh4gv | 44 | Precisam tratar todos os preconceituosos assim!!!! |
| 23 | @UmNickFodA | 44 | antes era tudo no masculino, rapidinho ele aprendeu a respeitar os outros kkkk |
| 24 | @rottenzerodoze | 40 | a mira dela é melhor que a mira do Datena dando cadeirada |
| 25 | @EveMarcarini | 38 | NAO CONSIGO PARAR DE RIR 😂 |

### 11.6 Faixa Intermediaria (Mediana de Curtidas)

> Comentarios no meio da distribuicao — representam o participante tipico, nao a minoria mais curtida.

| Autor | Curtidas | Comentario |
| :--- | ---: | :--- |
| @CaioPortellaMotionDesigner | 0 | Que pena que foi só Tentativa. N4z1 tem quer tratado assim mesmo. Tem um grupo rolando de ex alunas... de um ex obeso ai... cada história de stalker, perturbação no meio da noite... monte de coisinhas... |
| @joseantoniosouza303 | 0 | Esse Leo que diz que é engenheiro ja disse um monte de asneiras sobre conceitos básicos de Fisica numa entrevista! Deve ter feito engenharia numa uniesquina! |
| @edmoreira38 | 0 | Por que não procuraram o médico Léo na plateia |
| @zeliobraga8068 | 0 | A vingança do Nando contra o engenheiro Leo |
| @horizontesoberano | 0 | se fosse possível gerar 0,1 volt a cada piscada de cool do Engenheiro Leo, a crise mundial energética estaria solucionada. Imagina o Sacani tendo que fazer uma live sobre este tipo de loucura |
| @bosondehiggs2153 | 0 | E ele é engenheiro de que (se é que é mesmo)? Engenharia não é uma coisa só. |
| @IsmarPanigas | 0 | Excelente, como sempre!! |
| @flaviodejesusmoraesdasilva7306 | 0 | o RedCast e os redpills são uma incubadora de fascistas. |
| @WellingtonRodrigues-kv9xv | 0 | Tem que avisar "momento de fofura antes". |
| @velhometalgamer | 0 | lapada doida, mest kkkkkkkk |
| @marciamartins8328 | 0 | Malévola é homem biológico sim. Que loucura é essa de inverteram a verdade? Não a conhecia até o incidente no Egito. Que vergonha desta pessoa. |
| @FernandoAugusto-jz8bf | 0 | vai falar que a malevola tentou cometer um homicídio |

### 11.7 Comentarios sem Nenhuma Curtida

| Autor | Comentario |
| :--- | :--- |
| @paulomanetti2694 | ​Todo dia,  toda hora 🤣🤣 @lucasclim1982 |
| @Osmotocas-g3l | ​ @SlC7RL7  respeito não é obrigação é educação |
| @SlC7RL7 | ​ @Osmotocas-g3l  Desde quando mentir é ser educado? |
| @Osmotocas-g3l | ​ @SlC7RL7 foi muito pra sua cabecinha minha resposta kkkkk |
| @SlC7RL7 | ​ @Osmotocas-g3l  E respeitar a gramática brasileira é pedir muito para seus neurônios. |
| @Osmotocas-g3l | ​ @SlC7RL7 eh |
| @epifisica | Tem mais é que f****! |
| @stupidmuffin3719 | SALCI FUFU |
| @abaixocapitalismoeseusdemo5707 | A violência não é o último recurso do incompetente. A violência é o único recurso dos pobres, se um dia quiserem se libertar da exploração capitalista. |
| @AnythingContent-e3w | ​ @abaixocapitalismoeseusdemo5707 Se a oposição utilizasse o mesmo argumento que você tá defendendo, nesse momento eles estariam sendo chamados de extremistas e que deveriam ser presos por discurso de ódio e incitação a violência. |
| @abaixocapitalismoeseusdemo5707 | ​​ @AnythingContent-e3w   A esquerda identitária é fascista igual a extrema direita. E trabalha em conjunto com a extrema direita, ambas a serviço do capitalismo.  Inclusive eles usam a Ideologia de gênero para dar munição à extrema direita.  São dois demônios do sistema que dependem um do outro para existir.  E ambos… |
| @alinexavier8123 | Tem mais é que se lascar |

### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)

| Autor | $H_{char}$ | Curtidas | Comentario |
| :--- | ---: | ---: | :--- |
| @aarcanj0 | 5.11 | 1 | @antoniocarlosnascimentoram7003  "você quer que a construção social tenha o poder de reescrever a realidade biológica". NÃO! EU LITERALMENTE ESTOU FAZENDO A DIFERENCIAÇÃO DE SEXO E GÊNERO DESDE O INÍCIO.    Identidade de gênero não altera o sexo biológico. MAS A TECNOLOGIA PODE ALTERAR AS CARACTERÍSTICAS BIOLOGICAS! Não a nível celular mas a nível fisiológico. (Não me venha com a falsa equivalênci… |
| @TheChamps2001 | 4.98 | 0 | A CIENCIA É TRANSFOBICA? Pois a CIENCIA define que XX é MULHER e XY é HOMEM e ponto final. ​ @GenWagen |
| @kmanrevolution2638 | 4.92 | 1 | Padrão esquerdista, não ganha no argumento, parte pra violência.  1+ pra lista de atentados violentos da esquerda:    - Bolsonaro Alvo de um ataque a faca durante ato de campanha em Juiz de Fora (MG). - Donald Trump (Estados Unidos, 2024): Ferido na orelha durante um comício em Butler - Charlie Kirk (Estados Unidos, 2025): Morto a tiros em Utah em setembro de 2025 - Miguel Uribe Turbay (Colômbia,… |
| @fenix.cosmos | 4.86 | 0 | Seu comentário está totalmente errado. Primeiro que é UMA trans e não um trans, segundo que homem e mulher NÃO SÃO CONCEITOS BIOLÓGICOS. Homem e mulher são categorias SOCIAIS, Malévola é uma MULHER TRANS, que é uma MULHER do sexo masculino. Opção sexual não existe, é orientação sexual, e não tem nada a ver com identidade de gênero que é o assunto em questão. |
| @fredericonobrega6007 | 4.83 | 0 | A MALÉVOLA TEM MAIS TESTO QUE O NANDO MOURA. :face-purple-crying::face-blue-smiling: |
| @paulagfsoares | 4.79 | 0 | 6:14? "Que macho é esse?" É MACHOcado.  Desculpa, não resisti. |
| @feliperocky8370 | 4.79 | 0 | @fenix.cosmos  Tá... eu vi sim! Mas o que estou tentando te falar é: Não existe Agressão ""verbal"" q te dê Permissão para para agredir ""FISICAMENTE"". Não tem! vc pode dizer q com vc é assim, e tem q fazer e etc... Mas não é correto. Não deve ser incentivado. È crime! (ponto) |
| @matheustrocolokobr | 4.64 | 3 | Acho muito intrigante que temos liberdade de dispormos de quase qualquer parte do nosso corpo em prol da estética: tirar costela, colocar peito, fazer bariátrica, lipoaspiração, piling, uma miríade de procedimentos estéticos que vai deixar a cara da pessoa igual a de um boneco do roblox, mas quando o assunto é a pessoa trans realizar cirurgias que diminuem a disforia, pah, de repente é tudo comple… |
| @bortokoo | 4.61 | 0 | 23;59 "Você é homem biológico"  "Ele tentou me agredir"  00;00 "Você é uma criminosa" "Você é bandida" "Ou segura ela ou vai ...." "Eu quero ela presa agora"  Malévola descobriu a cura pra transfobia |
| @fenix.cosmos | 4.6 | 0 | Está valendo agressão não, está valendo REVIDAR agressão SIM! Eng Leo agrediu ela verbalmente e tomou um megafone na cabeça: MERECIDO! |

### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)

> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente para nao transformar emoji em prova de automacao.

| Autor | $H_{char}$ | Texto literal | Classificacao |
| :--- | ---: | :--- | :--- |
| @erickfernandes8286 | 0.0 | `😂😂😂😂😂` | Reacao afetiva |
| @adrianacamargo6953 | 0.0 | `😂😂😂😂😂` | Reacao afetiva |
| @cablocoloco7780 | 0.0 | `😂🤣😂🤣😂🤣` | Reacao afetiva |
| @Felipe-e2g | 0.0 | `😂😂` | Reacao afetiva |
| @nicebatel1720 | 0.0 | `😅😅😅😅` | Reacao afetiva |
| @lennonm9110 | -0.0 | `kkkkkkkkkkkkkkkkkkkkkkkkkkkk` | Texto curto |
| @marcosviniciusdiaslana799 | 0.0 | `😂😂😂😂😂` | Reacao afetiva |
| @nativaindocil | 0.0 | `😂😂😂😂😂` | Reacao afetiva |
| @wevertonpablo5229 | -0.0 | `kkkkkkkkkkkkkkkkkk` | Texto curto |
| @oarti6538 | -0.0 | `kkkkkkkkkkkkkkkkkkkkkk` | Texto curto |

### 11.10 Contraditorio Interno — Criticas ao Proprio Canal

> Publicar a critica a si mesmo e o que separa auditoria de propaganda. Estes comentarios atacam a conducao do programa, nao o alvo politico do video.

| Autor | Curtidas | Critica |
| :--- | ---: | :--- |
| @carnagedoom | 0 | O negócio pra esse Eng Léo é aparecer. Pra ele isso ai foi um presente. O cara não tem conteúdo nenhum, começaram a chama-lo em podcasts provavelmente pela quantidade de inscritos no canal dele, q com certeza são bots ou algo do tipo, pq com mais de 2 milhões de inscritos os videos dele tem 2 mil ou 3 mil visualizações, com raras excessões. O cara é um nada mas a galera vive dando espaço pra ele.… |

### 11.11 Mensagens de Perfis Monitorados e Contas da Watchlist

> Rastreamento forense direto: exibe o teor literal das mensagens postadas por contas previamente identificadas no Dossie de Astroturfing / Militancia Coordenada.

| Autor | IMC Score | Grau Certeza | Curtidas | Comentario Literal |
| :--- | :---: | :--- | :---: | :--- |
| **@Blackmiro_TV** | `15.0` | Militância Coordenada | 0 | RESOLVEU.. CHAMOU DE MULHER.. ERA ISSO QUE TAVA FALTANDO. |
| **@TCODESERTSTORM** | `15.0` | Militância Coordenada | 0 | Ah é por isso que Neymar é bolsonarista. Galera que gosta de valorizar o próprio tombo! |
| **@TheGios100** | `64.0` | Militância Coordenada | 0 | "Eu quero ela presa" Só eu tenho medo do Eng. Leo conseguir qualquer caixinha de fósforo de poder? |
| **@inceptionize1** | `72.0` | Militância Coordenada | 1 | Primeiro é tapa na cara, depois é...   iiihh, deu ruim 😂😂😂😂 |
| **@juliaverissimo55597** | `65.0` | Militância Coordenada | 0 | Seu argumento é burro   Não é como voce se sente, é como voce se identifica e se apresenta socialmente   Gênero é mutável porque não existe nenhum atributo imutável atrelado a ele   Oque faz uma pessoa ser homem ou mulher não é oque tem no meio das pernas, e sim como a pessoa se identifica e se apresenta socialmente… |
| **@juliaverissimo55597** | `65.0` | Militância Coordenada | 0 | Dependendo da situação não só acho certo como acho louvável |
| **@juliaverissimo55597** | `65.0` | Militância Coordenada | 3 | Sim, é justificável |
| **@inceptionize1** | `72.0` | Militância Coordenada | 9 | Primeiro é tapa na cara, depois é prendeu matou.  Pediram tanto que o tapa veio 😂😂😂😂 |

### 11.12 Teste de Brigada Temporal

| Parametro | Valor |
| :--- | :--- |
| Aplicavel | NAO |
| Resolucao mediana dos timestamps | 86400 s |
| Minutos distintos observados | 24 |
| Media de mensagens por minuto | 43.46 |
| Picos com Z > 3,0 | 1 |
| Fundamento | resolução de 86400s impede leitura por minuto |

> **Limite declarado:** sem resolucao de segundos nao existe teste de coordenacao temporal. A ausencia de picos nesta base mede a granularidade da fonte, nao a inexistencia de coordenacao.

---

*Base auditada: 1043 comentarios. Gerado por `scripts/auditar_publico.py` em 2026-11-24 02:32:57 BRT.*

