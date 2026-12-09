# DOSSIE R222 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## RENAN SE PRONUNCIA SOBRE O "DEBATE" DO ENG. LÉO COM A MALÉVOLA | Cortes do @TVdoMBL | Canal: Cortes do MBL

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_zDYLnB8lB6g.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_zDYLnB8lB6g.json) | Hash: `c7f89467c3abc7e719a9ac880794f712111c5fd8b057b1337e268bf2c580c638`
* **Telemetria Forense:** [`dados/forense/forense_zDYLnB8lB6g.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_zDYLnB8lB6g.json) | Hash: `be2b10959df9059afbe9ed61601a37b0f0347f4c71d3d67c2730ee7b489d986d`
* **Auditoria de Publico:** [`dados/auditoria_publico_zDYLnB8lB6g.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_zDYLnB8lB6g.json) | Hash: `7182f152bec267395714f2572d7aa1637bd32d6799cbbdfb362ab01d2b7d365c`
* **Replay de Live Chat:** [`dados/live/live_chat_zDYLnB8lB6g_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/live_chat_zDYLnB8lB6g_stream.jsonl) | Hash: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 7,420 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 293 curtidas | Ratio Likes/Views: **3.95%** |
| **Comentários Processados** | 60 comentários auditados | |
| **Autores Únicos Identificados** | 41 autores | |
| **Autores de Msg Única (Orgânicos)** | 34 (82%) | |
| **Taxa Global de Engajamento** | **4.757%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-23 19:20:37 → 2026-11-23 23:39:07 (258 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 3600 s |
| Janela de agregação | 3600 s |
| Buckets distintos | 5 |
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
* **Entropia de Caractere Media ($H_{char}$):** $4.037$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.681$ bits/token
* **Herdan's C Medio:** $0.982$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$ com texto):** **0 mensagens**
* **Reacoes Afetivas (emoji/risada, NAO bot):** 0
* **Mensagens Organicas Estimadas:** 56

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 60 | **Textos Unicos:** 60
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
| `@EduSlashbr` | 8 | 4.114 | 12% |
| `@Wk1_08` | 5 | 4.298 | 0% |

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

> **Principio:** todo numero deste volume precisa ser reconferivel. Esta secao publica os comentarios que sustentam as metricas acima, com autor, curtidas e texto literal. Fonte: [`dados/comments/comments_zDYLnB8lB6g.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_zDYLnB8lB6g.json) e [`dados/auditoria_publico_zDYLnB8lB6g.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/auditoria_publico_zDYLnB8lB6g.json).

### 11.1 Distribuicao de Curtidas e Estrutura de Conversacao

| Metrica | Valor | Leitura |
| :--- | ---: | :--- |
| Comentarios na base | 60 | Universo auditado |
| Autores unicos | 41 | Diversidade de vozes |
| Curtidas somadas | 196 | Peso total da conversa |
| Media / Mediana | 3.27 / 1.0 | Cauda longa: media muito acima da mediana |
| Maximo em um comentario | 40 | Pico de adesao |
| Indice de Gini das curtidas | **0.809** | 0 = igualdade perfeita, 1 = concentracao total |
| Comentarios com zero curtidas | 48.3% | Volume de reacao silenciosa |
| Concentracao top-5 / top-10 | 64.8% / 81.1% | Quanto do engajamento esta em poucas mensagens |
| Comentarios-raiz (1o nivel) | 34 | Conversa efetivamente iniciada |
| Respostas (threads) | 26 | Dialogo, nao so despejo |
| Maior thread | 6 respostas | Ponto de maior disputa |

> ⚠️ O campo is_reply da fonte é sempre true (threads achatadas); a classificação acima usa parent_id.

### 11.2 Perfil Discursivo (Lexico PT-BR)

| Registro | % da base | Significado |
| :--- | ---: | :--- |
| **neutro** | 70.0% | Sem marcador lexico dominante |
| **escarnio** | 20.0% | Zombaria, desqualificacao por riso |
| **tecnico** | 5.0% | Argumento verificavel, dados, institucional |
| **elogio** | 5.0% | Aprovacao do canal ou de terceiro |

> O lexico e deterministico e auditavel em `scripts/auditar_publico.py`. Nao substitui leitura humana: serve para dimensionar o tom dominante.

### 11.3 Atores Nomeados pelo Publico

| Ator | Mencoes | Curtidas acumuladas |
| :--- | ---: | ---: |
| **Renan Santos** | 14 | 84 |
| **MBL** | 9 | 55 |
| **Valdemar Costa Neto** | 1 | 0 |

> Quem o publico nomeia revela sobre o que ele efetivamente falou — diferente de sobre o que o video falou.

### 11.4 Segunda Tela — Minutos Citados pela Audiencia

**2 citacoes de minutagem** feitas por 2 autores distintos.

| Decil do video | Citacoes |
| :--- | ---: |
| 0–10% | 2 |
| 10–20% | 0 |
| 20–30% | 0 |
| 30–40% | 0 |
| 40–50% | 0 |
| 50–60% | 0 |
| 60–70% | 0 |
| 70–80% | 0 |
| 80–90% | 0 |
| 90–100% | 0 |

| Minuto | Autor | Curtidas | Comentario |
| :---: | :--- | ---: | :--- |
| `01:24` | @samuelfarias9816 | 0 | 1:24 Ué. Vocês não sabiam que eles tinham ido? |
| `01:30` | @KaiqueSchitz | 0 | não sou eu nao ein kkkk 1:30 |

### 11.5 Top 25 Comentarios por Curtidas (Texto Integral)

| # | Autor | Curtidas | Comentario |
| ---: | :--- | ---: | :--- |
| 1 | @kbeca9488 | 40 | Esse Eng. Leo já deveria ter sido expulso há muito tempo! O cara é um desserviço! |
| 2 | @Wk1_08 | 35 | Engenheiro Léo é o Pavanato do Partido Missão. |
| 3 | @LucasOliveira-dc9ph | 27 | Eng Léo precisa de um puxão de orelha,  para seguir nessa linha nova do Renan. |
| 4 | @JoaoPaulo-ci9md | 14 | Tenho uma certa nostalgia do Léo por crescer vendo alguns vídeos de gameplay dele na época, mas o cara é muito abobado, ele tem o perfil Bolsonarista de ficar gritando e apontando a "hipocrisia da esquerda " enquanto a missão está indo pro caminho das ideias, ele ficar indo nesses debates idiotas só vai manchar a imagem do partido, ainda mais se metendo em treta fútil. |
| 5 | @deividscosta6161 | 11 | O pior nem foi o debate... O pior foi a Pablo Marçalização da lesão... Para tentativa de homicídio... Se eu fosse o Léo teria vergonha do teatro. E quem curtiu e deu like ta tornando o Léo num pavanato sim |
| 6 | @Wk1_08 | 11 | E desde quando ter PHD te torna uma pessoa de bom caráter e capaz politicamente? De onde você tirou essa informação e embasado em que você tirou essa conclusão?​  @EduSlashbr |
| 7 | @rricardoinf | 6 | Prendeu, matou...  Perdeu (a eleição), mudou... |
| 8 | @deividscosta6161 | 6 | Fico muito feliz em ver a auto crítica de que a "mamãe falei zação" da política fez muito mais mal do que bem. Chega disso tem que ser traçado uma linha já |
| 9 | @SkytaleArthemis | 5 | Ele tá acenando pra outros públicos, mas vocês tem que descer desse salto porra, precisa ajudar a esses caras a brilharem |
| 10 | @lucascesar7050 | 4 | sentir vergonha alheia pelo partido missão por causa desse engenheiro leo |
| 11 | @ThiagoAmorim-b7r9g | 4 | Não foi isso que ele falou ze. Caraca, interpretação não tá em dia. Ele disse "esses tipos de debate" do tipo 1x20 que ficam debatendo assuntos sem o mínimo de importância. Qualquer pessoa minimamente preocupada com a própria imagem não se rebaixaria a debater com a malévola. |
| 12 | @alefeferreira8974 | 3 | Um dia o Eng Leo vai sair e esse dia estarei em paz k |
| 13 | @luaalbuquerque3037 | 3 | Para o cara que é radical, tudo é motivo de chute ou expulsão. Cuidado, cara, pessoas radicais quase sempre são muito burras. |
| 14 | @EduSlashbr | 3 | Pavanato é PhD? Não fala bosta, rapaz. |
| 15 | @isaiasc7742 | 2 | Vejo muito o pessoal falando que o cara tem um grande coração, pra que serve esse coração, bater em mesa e fazer escândalo? |
| 16 | @umtangamandapiano9729 | 2 | caneta azul tem mais respeito que o engenheiro leo kkkk |
| 17 | @luaalbuquerque3037 | 2 | As vezes parece que falta certa segmentação no partido Missão, no que diz respeito aos seus membros vitrine. Como eu disse num vídeo do Arthur, se a ideia é fugir desse clichê de direita farofeira, no sentido de trazer uma imagem mais sóbria e institucional ao Missão, talvez seja válido fazer uma reunião geral com os membros e dar certos objetivos para eles, incentivando-os a mudar a postura.   Um cara com a bagagem do Eng. Léo, era pra tá falando de indústria, tecnologia e tudo que diz respeito… |
| 18 | @doppo. | 2 | kkkk esse cara falando de passar vergonha kkkkkk |
| 19 | @tiagodeandradebock2791 | 2 | Enquanto isso o dólar explode e ficamos mais pobres. |
| 20 | @jpedrostan | 2 | Comeh q dao espaco pra esse eng. Leo... vcs nao se ajudam tb ne... fd |
| 21 | @robson.aguiar | 2 | Eng Leo é insuportável também rs. Pega os debates que ele participou. Agora... é hora de uma séria conversa com a figura e proibir todos de irem em podcasts sem o aval do grupo. É uma forma. |
| 22 | @Zidan_10x | 1 | Arthur tava em redcast discutindo com gabi levinnt e vc não falou nada |
| 23 | @eutrepocemia69 | 1 | Esse Renan é um bobalhão |
| 24 | @miguelverdan1228 | 1 | FORA ENGENHEIRO LÉO |
| 25 | @лаззарини | 1 | Kkkkk esse engenheiro Léo é o elefante com purpurina na sala. Tem que ser muito, mas muito sonso, pra votar fé nesse maluco esquizo. |

### 11.6 Faixa Intermediaria (Mediana de Curtidas)

> Comentarios no meio da distribuicao — representam o participante tipico, nao a minoria mais curtida.

| Autor | Curtidas | Comentario |
| :--- | ---: | :--- |
| @jorgek3181 | 0 | @Wk1_08  O cara falando em bom caráter no MBL. Parece piada. O MBL é o maior ajuntamento de mal caráter da história. Um bando de idiotas sedentos pelo poder com um bando de gado que acredita nas bostas que eles falam. |
| @deividscosta6161 | 0 | ​ @EduSlashbr    PhD não serve pra nada quando ele desce tão baixo a ponto de debater temas irrelevantes quanto isso |
| @EduSlashbr | 0 | @deividscosta6161  ele comparou um homem bem sucedido que vai mal na política com um gay cristão que emprega o namorado com dinheiro público. Vocês são burros ou o que? |
| @EduSlashbr | 0 | Comentei o PhD pra te mostrar que vc não sabe sequer o que faz o Léo ou de onde ele veio. Apaga que dá tempo, emocionadinho 😉 |
| @EduSlashbr | 0 | @deividscosta6161  ninguém passou pano pro léo, você é outro QI 83. |
| @Zidan_10x | 1 | Arthur tava em redcast discutindo com gabi levinnt e vc não falou nada |
| @eutrepocemia69 | 1 | Esse Renan é um bobalhão |
| @miguelverdan1228 | 1 | FORA ENGENHEIRO LÉO |
| @лаззарини | 1 | Kkkkk esse engenheiro Léo é o elefante com purpurina na sala. Tem que ser muito, mas muito sonso, pra votar fé nesse maluco esquizo. |
| @derekao | 1 | @luaalbuquerque3037  realmente ser a favor de abortar autista é radical, tb conhecido como eugenia. |
| @luaalbuquerque3037 | 1 | Nisso concordo, até mesmo pq, Léo discutindo gênero com uma trans, ou qualquer tipo de assunto polêmico, é um grande desperdício de capital humano. |
| @Wk1_08 | 1 | ​ @EduSlashbr  me prove que ter o PHD é um atestado de bom caráter e capaz politicamente... Se você argumentar e provar que sim, ter um PHD é atestado de bom caráter e de capacidade política, baseado em dados, eu prometo pra você que eu tatuo o nome do Engenheiro Léo na minha testa. |

### 11.7 Comentarios sem Nenhuma Curtida

| Autor | Comentario |
| :--- | :--- |
| @KaiqueSchitz | não sou eu nao ein kkkk 1:30 |
| @1Lnascimento | Tira esse engenheiro do partido. Abortista tem que passar longe da Missão! |
| @fusguete | o tapa na cara nando moura |
| @rodrigovbdrumond | Renan tá magro |
| @chrismagna5933 | ah pára Renan. MBL é mico total na internet. tem vários idiotas que só sabem cirar polêmico. sai daí vc, rapaz. ou renova o seu povo. não dá. |
| @joaobatistanogueira7474 | Tá de brincadeira, esse cara é um imbecil. Não tem como comparar com essas personalidades da internet |
| @matheusleal2000 | Fora Renan Santos |
| @diogogalego573 | Léo deveria repensar o caminho político q está tomando, gosto dele , ms como político hj eu não votaria nele. |
| @HuehueQ.I83 | O nanam só percebe a idiotice de certas pessoas a hora que a coisa explode, não tem jeito mesmo. |
| @AlexandreAssuncao-d2h | Se dar mal? Eu só tenho uma vida e aqui no Ceará tá foda, olhou torto é bala.😂 |
| @samuelfarias9816 | 1:24 Ué. Vocês não sabiam que eles tinham ido? |
| @samuel16917 | O Renan ta incentivando a glr a para de ir em debates... ele so tem de combinar com o Artur, pq ele chama qualquer um pra debater! |

### 11.8 Comentarios Mais Elaborados (Maior Entropia de Caractere)

| Autor | $H_{char}$ | Curtidas | Comentario |
| :--- | ---: | ---: | :--- |
| @dann0g | 4.76 | 0 | "Quero seus lábios, pai. Tô todo arrepiado" (ENGENHEIRO, Leo 2026) |
| @samuelfarias9816 | 4.52 | 0 | 1:24 Ué. Vocês não sabiam que eles tinham ido? |
| @EduSlashbr | 4.48 | 0 | @deividscosta6161  ninguém passou pano pro léo, você é outro QI 83. |
| @jorgek3181 | 4.47 | 0 | @Wk1_08  O cara falando em bom caráter no MBL. Parece piada. O MBL é o maior ajuntamento de mal caráter da história. Um bando de idiotas sedentos pelo poder com um bando de gado que acredita nas bostas que eles falam. |
| @chrismagna5933 | 4.44 | 0 | ah pára Renan. MBL é mico total na internet. tem vários idiotas que só sabem cirar polêmico. sai daí vc, rapaz. ou renova o seu povo. não dá. |
| @Wk1_08 | 4.41 | 1 | ​ @EduSlashbr  me prove que ter o PHD é um atestado de bom caráter e capaz politicamente... Se você argumentar e provar que sim, ter um PHD é atestado de bom caráter e de capacidade política, baseado em dados, eu prometo pra você que eu tatuo o nome do Engenheiro Léo na minha testa. |
| @EduSlashbr | 4.41 | 0 | Quem falou bosta foi vc, explica aí como um engenheiro PhD bem sucedido que tem uma metalurgia é igual ao gay cristão do Valdemar? |
| @Wk1_08 | 4.41 | 11 | E desde quando ter PHD te torna uma pessoa de bom caráter e capaz politicamente? De onde você tirou essa informação e embasado em que você tirou essa conclusão?​  @EduSlashbr |
| @ThiagoAmorim-b7r9g | 4.4 | 4 | Não foi isso que ele falou ze. Caraca, interpretação não tá em dia. Ele disse "esses tipos de debate" do tipo 1x20 que ficam debatendo assuntos sem o mínimo de importância. Qualquer pessoa minimamente preocupada com a própria imagem não se rebaixaria a debater com a malévola. |
| @deividscosta6161 | 4.4 | 11 | O pior nem foi o debate... O pior foi a Pablo Marçalização da lesão... Para tentativa de homicídio... Se eu fosse o Léo teria vergonha do teatro. E quem curtiu e deu like ta tornando o Léo num pavanato sim |

### 11.9 Comentarios de Menor Entropia (Reacao Afetiva)

> ⚠️ **Nao sao bots.** Sao reacoes afetivas legitimas de baixo custo cognitivo. O motor separa `reacao_afetiva` de `sintetico` exatamente para nao transformar emoji em prova de automacao.

| Autor | $H_{char}$ | Texto literal | Classificacao |
| :--- | ---: | :--- | :--- |
| @raul4033 | 2.75 | `☝️dois esquisitos` | Texto curto |
| @fusguete | 2.91 | `o tapa na cara nando moura` | Texto curto |
| @EduSlashbr | 2.97 | `Qualquer um quem?` | Texto curto |
| @matheusleal2000 | 3.14 | `Fora Renan Santos` | Texto curto |
| @rodrigovbdrumond | 3.25 | `Renan tá magro` | Texto curto |
| @miguelverdan1228 | 3.29 | `FORA ENGENHEIRO LÉO` | Texto curto |
| @doppo. | 3.42 | `kkkk esse cara falando de passar vergonha kkkkkk` | Texto curto |
| @KaiqueSchitz | 3.48 | `não sou eu nao ein kkkk 1:30` | Texto curto |
| @gatobruto564 | 3.5 | `Ele falou do Arthur` | Texto curto |
| @matheusleal2000 | 3.68 | `Nunca mais voto no MBL` | Texto curto |

### 11.11 Teste de Brigada Temporal

| Parametro | Valor |
| :--- | :--- |
| Aplicavel | NAO |
| Resolucao mediana dos timestamps | 3600.0 s |
| Minutos distintos observados | 12 |
| Media de mensagens por minuto | 5 |
| Picos com Z > 3,0 | 0 |
| Fundamento | resolução de 3600s impede leitura por minuto |

> **Limite declarado:** sem resolucao de segundos nao existe teste de coordenacao temporal. A ausencia de picos nesta base mede a granularidade da fonte, nao a inexistencia de coordenacao.

---

*Base auditada: 60 comentarios. Gerado por `scripts/auditar_publico.py` em 2026-11-24 01:30:05 BRT.*


---

### 12. Atores, threads e circulação da conversa

A seção anterior publica a base integral. Esta leitura qualitativa identifica os atores que organizam a conversa e os temas que recebem curtidas. O rótulo automático **Autores de Msg Única (Orgânicos)** exige correção de interpretação: mensagem única descreve frequência observada, não prova de autonomia. O mesmo vale para escárnio, risadas e emoção.

| Ator | Participação observada | Papel na conversa |
| :--- | :--- | :--- |
| `@kbeca9488` | 1 comentário, 40 curtidas | Defende expulsão de Léo e o trata como desserviço |
| `@Wk1_08` | 5 comentários, incluindo 35 e 11 curtidas | Compara Léo a Pavanato e questiona a relação entre título e capacidade política |
| `@LucasOliveira-dc9ph` | Comentário com 27 curtidas | Pede correção proporcional para alinhar Léo à nova linha de Renan |
| `@deividscosta6161` | 4 comentários | Critica teatralização da lesão e aprova autocrítica à mamãe falei |
| `@JoaoPaulo-ci9md` | Comentário com 14 curtidas | Manifesta nostalgia e critica o risco de manchar a imagem do partido |
| `@luaalbuquerque3037` | 3 comentários | Rejeita expulsão como solução universal e defende contribuição técnica de Léo |
| `@ThiagoAmorim-b7r9g` | Comentário com 4 curtidas | Esclarece que a crítica de Renan mira debates do formato 1x20 |
| `@samuel16917` | Comentário sem curtida registrada | Cobra alinhamento da regra com o caso Artur |
| `@Zidan_10x` | Comentário com 1 curtida | Pergunta por que Artur não recebeu a mesma crítica |
| `@rricardoinf` | Comentário com 6 curtidas | Resume a narrativa de prender, matar, perder e mudar |

A maior thread tem raiz em `@Wk1_08`, com 11 curtidas, e seis respostas. O tema é se possuir doutorado torna alguém capaz e de bom caráter. A discussão é relevante porque opõe formação técnica, caráter e habilidade política. A conclusão do dossiê não é que título irrelevante ou suficiente; é que a base mostra uma disputa de critérios.

Os dois comentários mais curtidos totalizam 75 das 196 curtidas. O Gini de 0,809 e a concentração top-5 de 64,8% mostram que a conversa é desigual. O peso das mensagens não deve ser convertido em proporção de eleitores ou de filiados.

As críticas externas aparecem, mas com baixa tração. Comentários como MBL é mico total na internet, Fora Renan Santos e Nunca mais voto no MBL estão na base. Eles registram rejeição externa, mas não explicam a maioria das interações. O padrão dominante é debate interno sobre reputação e coerência.

A classificação de raízes e respostas usa `parent_id`. O campo `is_reply` da fonte é sempre verdadeiro e não serve para medir conversa. Foram identificadas 34 raízes, 26 respostas, 14 raízes com resposta e taxa de resposta de 43,3%. Esses números descrevem estrutura, não coordenação.

---

### 13. Inclinação do público e reconciliação com o ACH

| Inclinação | Evidência qualitativa | Leitura limitada |
| :--- | :--- | :--- |
| **Correção sem expulsão automática** | Puxão de orelha, defesa da contribuição técnica e crítica à ideia de que tudo termina em expulsão | Tendência visível, sem percentual representativo |
| **Responsabilização reputacional** | Preocupação com a imagem do Missão e com o estilo bolsonarista | O grupo é tratado como marca em disputa |
| **Cobrança de coerência** | Perguntas sobre Artur e aplicação da regra | Lacuna política, não prova de favoritamento |
| **Autocrítica** | Aprovação à crítica da mamãe falei e da teatralização | Reconhecimento seletivo da mudança |
| **Rejeição externa** | Comentários anti-MBL e anti-Renan | Presente, porém com baixo peso de curtidas |

O sentimento classificado é 42 neutros, 12 escárnios, 3 técnicos e 3 elogios. O escárnio não é automação. A entropia média de 4,03 e a mediana de 4,15 indicam textos linguisticamente variados. Os 60 textos são únicos e não há pares Jaccard confirmados. Esses achados afastam copy-paste, mas não identificam coordenação nem espontaneidade.

H1, reação orgânica, e H2, militância emocional sem coordenação central, continuam indistinguíveis. Os comentários são tematicamente coesos e polemizam o grupo, o que é compatível com as duas hipóteses. H3, operação coordenada, não possui suporte material: não há scripts, perfis suspeitos, rede ou TTP. A cadência inválida também impede excluir coordenação pelo ritmo. O veredito permanece **INCONCLUSIVO — base sem evidência discriminante**.

As duas citações de minutagem estão no primeiro decil do vídeo. Uma pergunta em `01:24` e outra em `01:30` mostram atenção ao início do corte, mas a resolução de 3.600 segundos impede alinhar comentários a falas específicas. A Regra 4 não é aplicável.

A inclinação dominante é uma disputa interna entre endurecimento e correção. Isso é compatível com a narrativa de Renan, mas não pode ser apresentado como validação científica do pronunciamento. A base é pequena, coletada em uma janela de 258 minutos e sem amostragem representativa. O relatório descreve o que foi dito e como foi recebido, sem estimar a opinião pública.
