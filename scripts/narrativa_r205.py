#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Narrativa qualitativa — Dossiê R205 | Arthur Petry, cobertura do 2º turno (Bpt4dgL5748)."""

VIDEO_ID   = "Bpt4dgL5748"
NUM_DOSSIE = "205"

NARRATIVA = dict(

    SINTESE_EXECUTIVA=r"""
| Indicador Estratégico | Métrica / Status | Avaliação Metodológica |
| :--- | :--- | :--- |
| **Identificador Canônico** | `R205` | Protocolo Canônico Observatório 2026 |
| **Alvo / Canal Primário** | `Arthur Petry` (`@arthurpetry77`) | 211.000 inscritos; 294.689 views; 9.274 likes; 401 comentários declarados (399 únicos minerados) |
| **Vídeo Analisado** | *"COBERTURA ELEIÇÕES AO VIVO!"* | ID `Bpt4dgL5748`; 4h04m29s; live na noite de 25/10/2026; publicação em 26/10/2026 |
| **Eixo Narrativo Central** | Cobertura solo do 2º turno de 2026: apuração, prorrogação para 19h, vitória de Lula (51,76% a 48,24%), reação ao colapso da direita e balanço do MBL/Renan | O apresentador combina leitura de tela, superchats, clipes externos e memes; não há convidados presenciais nem documento oficial exibido |
| **Achado Forense Principal** | 5 picos Z > 3,0; o maior (Z = 5,38; 157 msgs/min às 19:05 BRT, `00:31:34` de vídeo) é a **recuperação técnica** após reinício de modem, não um ataque coordenado | 27 scripts confirmados pelo motor, mas 19 dos 20 exibidos são memes, perguntas ou cânticos orgânicos; um cluster tem um único autor |
| **Veredito ACH (triagem automática)** | **H3: Operação de Influência Coordenada — 99%** | Saída da Camada 7 do Motor V2; mede convergência textual, não coordenação |
| **Veredito ACH (revisão humana)** | **H1: Orgânica — 0 inconsistências; H2: Militância — 3; H3: Coordenada — 5** | A contextualização dos picos e clusters reverte a triagem; ver tabela de reconciliação abaixo |
| **Regra 4 (fala ↔ chat)** | **5/5 picos sincronizados**; 5/5 são técnicos, emocionais ou piada reativa | Nenhum pico coincide com uma operação política coordenada |
| **Público e Monetização** | 3.250 autores únicos no corpus; 9.330 msgs de chat; 62 superchats = **R$ 436,47**; 41 contas da watchlist; 280 perfis de alto volume | Maioria do chat pró-Lula; alto volume não é prova de automação |

### Resumo Operacional

O R205 documenta a live de **4h04m29s** em que Arthur Petry, sozinho na bancada, acompanha o segundo turno da eleição de 2026. A transmissão começa com a alegação de que o TSE teria paralisado a apuração com menos de 1% das urnas e Lula em 57%; passa pela denúncia de que Thales Gomes teria inventado uma história de mesários em Santa Catarina colhendo digitais aleatórias; atravessa a prorrogação para as 19h; e termina com a vitória de Lula (99,87% apurados, 51,76% a 48,24%) e uma sequência de deboche da reação da direita.

O achado forense mais importante é contraintuitivo: **os cinco picos de Z-score não são operações de militância**. O maior (19:05 BRT, 157 msgs/min, Z = 5,38) ocorre 31min34s após o início, quando Petry reinicia o modem, abre uma segunda live por acidente e o chat reage com "voltou", "ta normal" e "F5". O segundo (18:39, 138 msgs, Z = 4,54) é a abertura com a transmissão a 2 FPS, que o chat chama de "PowerPoint". O terceiro (19:08, 132 msgs, Z = 4,28) é a piada com o chat em inglês. O quarto (19:02, 111 msgs, Z = 3,36) é o anúncio do reinício. O quinto (20:44, 109 msgs, Z = 3,27) é a leitura de um superchat emocionado. Nenhum deles é um pico de propaganda política.

A Camada 3 confirma 27 scripts, mas a leitura contextual mostra que os clusters são memes e cânticos: **"QUE SITE É ESSE?"** (46 msgs/42 autores) é uma pergunta coletiva sobre o site `seuimposto.com` que Petry mostra às `00:46:16`; **"Volta BIAAAAAAA"** (32/32) é o meme pedindo a volta de Bianca, que recusa aparecer; **"Bora Lula"** (23/22) e os demais clusters pró-Lula são cânticos de vitória de uma audiência majoritariamente pró-Lula; o único cluster de autor único ("Petry você acha que vão cagar na gaveta do STF...", 3 msgs/1 autor) não é coordenação. O motor trata convergência textual como coordenação; a revisão humana mostra que o gatilho contextual explica os clusters.

A composição do público corrobora a leitura orgânica: **594 mensagens mencionam Lula contra 437 menções a Bolsonaro/Flávio**; os comentários mais curtidos são pró-Lula ("Quase que o Brasil foi pra casa do caralho", 458 likes; "Tem que respeitar o maior estadista da América Latina", 164; "Os caras mesmo roubando perderam", 162). O maior spammer, `@joaolobo.brazil` (321 msgs), enviou um superchat contextual de R$ 10,90 ("Segue o jogo e vai narrando, o audio tá clean tmj") — comportamento de hiperfã, não de bot. As 41 contas da watchlist são registros administrativos; a errata de 2026-10-04 já mostrou que o rótulo de polo do cadastro não é confiável.

A hipótese H3 **não é sustentada**; a H1 orgânica explica os picos e clusters; a H2 militante é plausível como componente secundário (há contas organizadas e um público politizado), mas não há prova de operação CIB. O Volume 03 mantém a saída automática H3 99%; a divergência é metodologicamente esperada e está reconciliada nas duas tabelas abaixo.

No plano político-jurídico, a peça registra duas alegações graves: (a) a de que o TSE teria paralisado a apuração; (b) a de que mesários em Santa Catarina estariam colhendo digitais e votando em Lula, atribuída a Thales Gomes. **A verificação em fontes abertas confirma (a)**: o TSE interrompeu a totalização às 17h06, com 0,25% das urnas apuradas, e retomou às 19h, após decisão de Zanin. **Confirma também o pedido das duas equipes**: a campanha de Lula protocolou às 13h22 e ampliou para todo o país às 15h42; a de Flávio pediu às 15h50, por chuvas e falta de energia. A alegação (b) permanece sem registro público localizável; Petry a atribui a Thales Gomes e a chama de invenção. A frase "eu quero um segundo 8 de janeiro" é uma provocação retórica cujo contexto imediato é "quero ver esses merd tudo preso"; lida isoladamente, é susceptível de clipping. Não há, nos autos, subsunção penal forte contra Petry; o risco maior recai sobre o autor da alegação dos mesários.

Cautelas: a transcrição é automática (`pt-orig`), sujeita a erros de ASR; não houve auditoria frame-a-frame, logo a análise de linguagem corporal é limitada; os 399 comentários permanentes foram coletados entre 25 e 29/10 e não permitem sincronização de segundo nível (apenas o replay do chat, com offsets nativos, permite); o resultado final oficial (51,78% x 48,22%, concluído às 22h33) confere com o snapshot declarado na live (99,87% apurados: 51,76% x 48,24%); os citados não foram ouvidos.

Em comparação com o **R200** (mesmo apresentador, 1º turno, 04/10/2026), o R205 tem menos monetização (R$ 436,47 contra R$ 2.477,93), menos scripts (27 contra 56) e um público diferente (pró-Lula). A comparação sugere que a Camada 7 do R200 também merece uma revisão pontual antes de ser citada como precedente — sem reabrir o acervo em massa.

### Reconciliação da Regra 4 (fala ↔ chat)

| Pico BRT | Tempo de vídeo | Z | Fala / evento no vídeo | Conteúdo do chat | Classificação |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **18:39** | `00:05:34` | 4,54 | Abertura e transmissão a 2 FPS; chat diagnostica "PowerPoint", "144p 2fps", "5 frames por seculo" | Reação à falha de transmissão | **Técnica** |
| **19:02** | `00:28:34` | 3,36 | `00:28:20` "vou desligar modem"; `00:29:32` "Tá uma bosta" | "F5", "voltou", "tá pior" | **Técnica** |
| **19:05** | `00:31:34` | 5,38 | `00:32:15` "Começou uma live"; `00:33:12` "Agora tá funcionando" | "voltou", "ta normal", "agora foi", "dei f5 e saiu o delay" | **Técnica (recuperação)** |
| **19:08** | `00:34:34` | 4,28 | `00:33:38` "meu chat tá todo em inglês... governo do Flávio" | "the book is on the table", "ITS ALRIGHT MAN", "BASED" | **Piada / técnica** |
| **20:44** | `02:10:34` | 3,27 | `02:10:32` "É, desculpa, eu tô emocionado" (leitura de superchat) | "chorando por político", "oxi", "kkkk" | **Emocional** |

**Nota de leitura da Camada 1:** o JSON de telemetria ([`dados/forense/forense_Bpt4dgL5748.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_Bpt4dgL5748.json)) registra um bucket de **2026-10-26 07:39 com 344 mensagens (3,54%)**. Esse bucket é composto por comentários permanentes com resolução de 1 dia, ancorados no minuto da coleta; o motor os exclui do Z-score (`397 msgs fora do Z-score`), mas a lista de distribuição horária do JSON não os filtra. **Não é um pico real**; os cinco picos válidos são os da tabela acima e do Volume 03.

### Reconciliação da Camada 7 (ACH humana)

`C` = consistente com a hipótese; `I` = inconsistente.

| Evidência Observada | H1 Orgânica | H2 Militância | H3 Coordenada |
| :--- | :---: | :---: | :---: |
| 5 picos Z > 3,0 (todos técnicos ou emocionais) | C | I | I |
| 27 "scripts" = memes, perguntas e cânticos com gatilho no vídeo | C | C | I |
| "QUE SITE É ESSE?" 46x/42 autores (pergunta sobre `seuimposto.com`) | C | I | I |
| "Volta BIA" 32x/32 autores (meme afetivo) | C | I | I |
| "Bora Lula" 23x/22 autores (cântico de vitória) | C | C | I |
| 280 perfis de alto volume (hiperfãs em chat de 4h) | C | C | I |
| 41 contas da watchlist (registro administrativo, não prova) | I | C | I |
| Superchat contextual do maior spammer (`@joaolobo.brazil`, R$ 10,90) | C | I | I |
| **Escores de inconsistência** | **0** | **3** | **5** |
| **Veredito** | 🟢 **H1 VENCEDORA** | 🟡 **H2 SECUNDÁRIA** | 🔴 **H3 NÃO SUSTENTADA** |

**Por que a triagem automática diverge:** a Camada 7 do motor pontua a convergência textual (Jaccard ≥ 0,75, volume, entropia) sem ler o gatilho de cada cluster. Em um chat de 9.330 mensagens sobre uma eleição, cânticos e perguntas convergem por natureza. A revisão humana restitui o contexto — horário, fala, tela e composição do público — e é ela que deve prevalecer no veredito analítico; a saída automática permanece registrada como triagem, não como conclusão.
""",

    AUDITORIA_CENA=r"""
| Atributo Cênico | Constatação Pericial | Implicação Investigativa |
| :--- | :--- | :--- |
| **Formato** | Live solo, 4h04m29s, bancada com duas telas e câmera fixa; sem plateia e sem convidados presenciais | O formato é de comentário em tempo real, não de debate ou entrevista; a autoridade vem da leitura de tela e da reação, não de testemunhas |
| **Natureza do Vídeo** | Cobertura comentada do 2º turno, com leitura de apuração, superchats, dois clipes externos e memes | Não é comício nem propaganda eleitoral; é uma transmissão de entretenimento político, com alto grau de improviso |
| **Cenário e Presença** | Petry em casa/apartamento (fala em desligar modem, máquina de lavar, micro-ondas e termostato); Bianca circula fora de quadro e recusa aparecer entre `00:41` e `01:33` | A ausência de Bianca gera o meme "Volta Bia" (32 msgs/32 autores); a intimidade doméstica é parte do contrato de autenticidade com a audiência |
| **Produção Técnica** | Slides tipo PowerPoint, transmissão a 2 FPS, atraso de áudio, reinício de modem, segunda live acidental (`00:32:15`) e chat em inglês (`00:33:38`) | As falhas produzem 3 dos 5 picos de Z-score; o chat diagnostica o problema ("OBS bugando", "F5") e a recuperação vira celebração |
| **Documentos Exibidos** | Sites (`seuimposto.com` às `00:46:16`, Polymarket às `02:09:40`, Instagram e notícias); nenhum documento oficial do TSE; nenhuma prova de fraude | O "documento" é a tela compartilhada; a alegação de fraude não é acompanhada de prova documental |
| **Dinâmica** | Monólogo + leitura de superchats + apuração + reação a clipes; sem blocos roteirizados; momento emocional às `02:10:32` | A pauta é conduzida pelo chat e pela tela; o apresentador reage em tempo real, o que explica a dispersão temática |
| **Anti-Alucinação** | Não houve auditoria frame-a-frame do vídeo; a linguagem corporal não foi avaliada; as conclusões se limitam a áudio, transcrição e chat | A análise semiótica é áudio-verbal e textual; qualquer afirmação sobre postura ou expressão facial seria inferência não auditada |
| **Cadeia de Custódia** | VTT `pt-orig` de 1,87 MB; transcrição com 6.091 cues e 4.728 blocos; replay de 14,39 MB e 10.450 linhas; chat de 9.330 msgs; comentários de 399 entradas | Os hashes SHA-256 estão no cabeçalho automático dos três volumes; a conversão do replay está documentada em `tmp_probe/converter_replay_r205.py` |

### Nota de correção do catálogo de superchats

O catálogo bruto do replay tinha **102 entradas e R$ 802,27**. O mesmo superchat aparece duas vezes no payload (mensagem paga e ticker), com `id` idêntico; sem deduplicação, o valor arrecadado dobra. Após deduplicação global por `id`, restam **62 superchats e R$ 436,47**. O R200 foi conferido e não apresentava duplicatas (159 entradas únicas / R$ 2.477,93). A correção está registrada em `tmp_probe/converter_replay_r205.py` e no JSONL final [`dados/live/live_chat_Bpt4dgL5748_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/live_chat_Bpt4dgL5748_stream.jsonl).

### Fontes primárias da cena

- Legenda automática: [`dados/subs/Bpt4dgL5748.pt-orig.vtt`](file:///c:/Users/Henrique/Documents/Observatório/dados/subs/Bpt4dgL5748.pt-orig.vtt)
- Transcrição com timestamps: [`dados/transcripts/transcript_ts_Bpt4dgL5748.txt`](file:///c:/Users/Henrique/Documents/Observatório/dados/transcripts/transcript_ts_Bpt4dgL5748.txt)
- Replay bruto do chat: [`dados/live/replay_Bpt4dgL5748.live_chat.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/replay_Bpt4dgL5748.live_chat.json)
- Chat normalizado: [`dados/live/live_chat_Bpt4dgL5748_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observatório/dados/live/live_chat_Bpt4dgL5748_stream.jsonl)
- Comentários permanentes: [`dados/comments/comments_Bpt4dgL5748.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_Bpt4dgL5748.json)
""",

    TRIADE_DISCURSO=r"""
| Dimensão | Análise |
| :--- | :--- |
| **(a) O Dito** | Petry enquadra a eleição como disputa entre "bem e mal"; afirma que o TSE paralisou a apuração com menos de 1% das urnas e Lula em 57%; relata que Thales Gomes "inventou" a história dos mesários de Santa Catarina; defende a prorrogação para 19h por causa de aeroportos e rodoviárias; diz que as duas equipes pediram o adiamento; declara a vitória de Lula com 99,87% e 51,76% a 48,24%; provoca os "bolsonaristas do chat"; assiste ao choro de um comentarista de direita; relembra o cavalo Drácula do 8 de Janeiro; afirma que quer "um segundo 8 de janeiro" para ver "esses merd tudo preso"; responde que o MBL "não fez o L", mas que as críticas de Renan "deram uma fortalecida"; e conclui que "o Flávio é fraco, fraco, fraco das ideias". |
| **(b) O Oculto / Tabu** | O que não é dito nem demonstrado: (1) não há prova da fraude eleitoral nem da alegada coleta de digitais por mesários; a acusação é atribuída a Thales Gomes e chamada de invenção, mas permanece no ar por vários minutos; (2) não há documento oficial do TSE na tela — os números são lidos de sites e do Polymarket; (3) o enquadramento inicial de "TSE paralisou" é abandonado sem explicação quando o apresentador defende a prorrogação; (4) a frase "segundo 8 de janeiro" é ambígua e só se esclarece no parágrafo seguinte; (5) o apresentador não declara sua própria posição política e não analisa a homogeneidade pró-Lula do seu público; (6) a segurança dos mesários e o risco de violência política não são discutidos; (7) a referência a Nando Moura é de um espectador, não do apresentador. |
| **(c) Semiótica & Linguagem Corporal** | A semiótica é a de uma **catarse coletiva**: risadas, gritos, "chupa", "based", "F", "F5", "voltou", "é tetra". O chat funciona como coro: a pergunta "que site é esse?" transforma a tela em fonte; o "volta Bia" transforma a ausência em afeto; o "cavalo Drácula" atualiza a memória do 8 de Janeiro; o clipe do choro inimigo opera como ritual de reversão. A produção precária (PowerPoint, 2 FPS, modem) vira piada e aproxima o público. **Limitação:** sem auditoria frame-a-frame, não se avalia postura, olhar ou expressão facial; a leitura é áudio-verbal e textual, não corporal. |

### Desdobramento analítico

- **O dito é performático, não probatório.** Petry não apresenta documentos; ele lê telas e reage. A força do discurso está na entonação e na cumplicidade do chat, não na demonstração.
- **O tabu central é a prova.** A alegação mais grave (mesários colhendo digitais) é atribuída a terceiro e chamada de invenção, mas não é desmentida com dados; o público fica com a dúvida plantada.
- **A semiótica da vitória** combina deboche e alívio: o choro do adversário é exibido como prova de derrota; o "é tetra" e o "chupa" celebram a reeleição; o "segundo 8 de janeiro" é a única frase que rompe o tom de festa e introduz uma fantasia punitiva.
- **A dimensão afetiva** é decisiva: o "volta Bia", o superchat emocionado e o cavalo Drácula mostram que a live é menos um programa de análise e mais uma comunidade de afeto e memória compartilhada.
""",

    PROGNOSTICO=r"""
| Horizonte | Janela Temporal | Vetor Estratégico & Desdobramentos Fáticos |
| :--- | :--- | :--- |
| **D+7 (Tático)** | 26/10 a 01/11/2026 | **Contencioso e clipping.** O primeiro item é a confirmação oficial do resultado e a resposta do TSE às alegações de fraude; o segundo é a circulação de cortes da live, sobretudo o "segundo 8 de janeiro" e o clipe do choro, que podem ser descontextualizados. Monitorar: (a) ações e representações eleitorais; (b) pronunciamentos de Thales Gomes e da campanha de Flávio; (c) strikes, bloqueios ou remoções de trechos; (d) crescimento do canal de Petry e do meme "volta Bia". |
| **D+30 (Operacional)** | 26/10 a 24/11/2026 | **Assentamento do resultado e reorganização da oposição.** Com a vitória de Lula consolidada, o campo derrotado disputa a narrativa: fraude, "anistia", papel do MBL/Renan e futuro de Flávio. A live de Petry se consolida como produto de comentário político e como arquivo de memes; a monetização (R$ 436,47 em 62 superchats) é modesta, mas a audiência (294.689 views) é relevante. Monitorar: (a) transição de governo; (b) movimentos de Flávio e do MBL; (c) reação de Thales Gomes; (d) eventuais pedidos de moderação contra o canal. |
| **Pleito 2026 (Estratégico)** | Pós-pleito 2026 → 2030 | **Realinhamento do campo derrotado.** O resultado de 2026 reorganiza a direita: Flávio é descrito como "fraco das ideias"; o MBL/Renan é avaliado como fator que "fortaleceu" o adversário; a estética "bagaceira" de Thales Gomes, Pablo Marçal e Paulo Figueiredo é criticada pelo próprio apresentador. A narrativa de fraude pode se tornar o frame de mobilização de 2027-2030, com risco de novos episódios de violência política. Monitorar: (a) sobrevivência política de Flávio; (b) reorganização do MBL e da direita não-bolsonarista; (c) judicialização da narrativa de fraude; (d) reincidência de discursos de "8 de janeiro". |

### Indicadores de monitoramento

| Indicador | O que observar | Sinal de alerta |
| :--- | :--- | :--- |
| **Oficialização do resultado** | Totalização do TSE e eventuais recursos | Divergência entre a live e a fonte oficial |
| **Clipping do "segundo 8 de janeiro"** | Cortes sem o parágrafo seguinte ("quero ver esses merd tudo preso") | Uso do trecho para convocar atos |
| **Alegação dos mesários** | Posts de Thales Gomes e resposta do TSE | Repetição da acusação sem prova |
| **Moderação e monetização** | Strikes, remoções, demonetização | Sanção que empurra o canal para plataformas alternativas |
| **Reorganização da direita** | Movimentos de Flávio, MBL, Renan e Nando Moura | Fusão de narrativas de fraude com projeto eleitoral 2030 |
""",

    CRONOLOGIA_VERBATIM=r"""
| Timestamp | Marcador Fático | Transcrição Literal (*Verbatim*) | Análise Pericial |
| :---: | :--- | :--- | :--- |
| `00:05:38` | Abertura | *"muito bom fim de tarde para todos que estão acompanhando o Artur Petri Rádio Show desse dia 25 de outubro de 2026."* | Data e programa confirmados; a live começa com música e saudação. |
| `00:06:06` | Enquadramento | *"Hoje, enfim, saberemos se continuaremos nas mãos de Luís Inácio Lula da Silva,"* | O apresentador enquadra a noite como decisão sobre a continuidade de Lula. |
| `00:07:53` | Deslocamento | *"Peguei a estrada e acabei de sentar nessa cadeira para abrir a cobertura do segundo turno da eleição."* | Chegada recente; formato improvisado, sem estúdio. |
| `00:10:52` | Alegação sobre o TSE | *"O o TSE paralisou a apuração, né?"* | **Verificado:** a totalização foi interrompida às 17h06, com 0,25% das urnas, e retomada às 19h (Exame/G1). A paralisação existiu; ver V1 e V5 na matriz. |
| `00:11:07` | Números iniciais | *"Na verdade, as coisas pausaram com menos de 1% de urnas apuradas e o Lula estava na frente com 57%."* | A pausa abaixo de 1% confere com o registro público (0,25%); o percentual de 57% é snapshot declarado, sem fonte aberta localizada. |
| `00:11:26` | Incerteza | *"O pessoal tá dizendo também que pode ser que nem termine hoje esse negócio."* | Rumor reproduzido sem atribuição verificável. |
| `00:18:12` | Thales Gomes | *"Eu vi o nosso, o nosso, eu vi o nosso incrível amigo Thales Gomes simplesmente inventando um negócio no Instagram dele de que os mesários em Santa Catarina, eles estão pegando digitais aleatórias e estão votando no Lula."* | Acusação grave atribuída a terceiro; Petry a chama de invenção, mas a amplifica por vários minutos. |
| `00:28:20` | Reinício técnico | *"Vou lá na sala, vou desligar modem, vou desligar tudo que existe."* | Início da falha que produz o pico das 19:02. |
| `00:29:32` | Frustração | *"Tá uma bosta."* | Marca o ponto mais baixo da transmissão. |
| `00:32:15` | Live acidental | *"Ô merda, Começou uma live."* | O apresentador abre uma segunda live sem querer; parte do chat migra. |
| `00:33:12` | Recuperação | *"Agora apareceu as coisas para mim aqui. Que loucura. [...] Agora tá funcionando."* | Base do pico das 19:05 (157 msgs/min), o maior do corpus. |
| `00:33:38` | Chat em inglês | *"Inclusive meu chat aqui, ele tá e todo inglês. Tá todo mundo falando inglês para mim aqui. Tô me acostumando já com o governo do Flávio, tá?"* | Piada que produz o pico das 19:08. |
| `00:41:59` | Bianca e o "golpe" | *"Ela tá com medo de ter um golpe de estado, então por isso que ela vai ficar na sala para combater o golpe de estado lá"* | Bianca recusa aparecer; o chat cria o meme "volta Bia". |
| `00:46:16` | Site exibido | *"Seuimposto.com. É maneirinho também."* | Origem da onda "que site é esse?" (46 msgs/42 autores). |
| `01:10:53` | Clipe de Thales | *"o que tá acontecendo pela esquerda é a tentativa na mão dura de frudar essas eleições."* `[sic]` | Áudio do clipe, não fala de Petry; a tese de fraude é do terceiro. |
| `01:11:03` | Clipe de Thales | *"A única forma que a gente tem de prevenir essa fraude, a única coisa que tem ao nosso controle, é cada um de nós que votamos voltar agora pra nossa zona eleitoral e ficar ali na porta da zona olhando o que os mesários estão fazendo."* | Convocação para observação de zona eleitoral; não é incitação a crime, mas alimenta a desconfiança. |
| `01:21:47` | Prognóstico precoce | *"acho que já era, porque o esses estados aí eles não vai ter uma virada e só tá faltando aqui do Nordeste a a Bahia, né, para completar."* | Antecipação da vitória antes dos 90%. |
| `01:27:47` | Defesa da prorrogação | *"Ué, gente, vocês não viram o que estava acontecendo nos aeroportos, nos terminais de ônibus, nas rodoviárias?"* | Não é contradição: a extensão para as 19h foi decidida pelo ministro Zanin às 17h03, após a interrupção da totalização às 17h06; o argumento logístico é o motivo público do pedido. |
| `02:09:40` | Polymarket | *"Ixe, Maria, o Polymarket tá dando Lula 96%."* | Mercado de previsão usado como termômetro, não como resultado oficial. |
| `02:10:32` | Emoção | *"É, desculpa, eu tô emocionado,"* | Leitura de superchat; base do pico das 20:44. |
| `02:25:51` | Abstenção | *"Abstenção. Agora nós temos 19."* | Compara 21% (1º turno) a 19% (2º turno). |
| `02:28:53` | 90% apurados | *"nós temos 90% das urnas apuradas."* | A apuração já havia sido retomada às 19h; segue normalmente após a extensão. |
| `02:29:01` | Lula 51,56 | *"E nós temos aqui Lula 51,56."* | Parcial favorável a Lula. |
| `02:29:59` | Provocação | *"Ué, cadê os bolsonaristas do chat que estavam aqui chorando antes da virada?"* | O apresentador reconhece a presença de bolsonaristas e provoca. |
| `02:31:41` | Pedido de Flávio | *"Foi o que eu falei antes, a equipe do Flávio pediu a a o adiamento também para 19."* | **Corroborado:** a campanha de Flávio pediu às 15h50 a extensão do horário até as 19h, citando 19 cidades de SP, PR e SC afetadas por chuvas e falta de energia (G1). |
| `02:32:09` | Duas equipes | *"Então a as duas equipes pediram, não dá não dá para entender agora."* | **Confirmado:** Lula pediu às 13h22 e às 15h42; Flávio às 15h50; Zanin decidiu às 17h03 (Exame/G1). |
| `02:32:48` | Reiteração | *"Gente, as duas equipes pediram o odiamento da eleição até às 19 horas."* `[sic]` | Repetição consistente com o registro público; "odiamento" é ASR para "adiamento". |
| `02:36:21` | Clipe do choro | *"Vamos ver o trage cômico chorando, por favor."* `[sic]` | Exibição do adversário em colapso; catarse da audiência. |
| `02:37:27` | Resultado declarado | *"Acabou. Lula é eleito, presidente."* | Declaração eufórica antes dos 99,87%. |
| `02:56:40` | 99,87% | *"Calma. 99,87% das urnas apuradas."* | Quase totalização. |
| `02:56:46` | Lula 51,76 | *"Lula, 51,76."* | Número final declarado na live. |
| `02:56:49` | Flávio 48,24 | *"Flávio 48,24."* | Número final declarado na live. |
| `02:57:45` | Derrota | *"Perdeu. Perdeu gente, perdeu."* | Reação à confirmação. |
| `03:10:28` | Cavalo Drácula | *"Os bolsonaristas espancaram o cavalo Drácula quando tentaram invadir o Palácio da Alvorada, né?"* | Memória do 8 de Janeiro usada como argumento moral. |
| `03:18:39` | Superchat sobre Nando | *"Acompanho sempre o Nando Moura e ele cobrava pronunciamento de todos."* | Fala de espectador (superchat de R$ 15), não de Petry. |
| `03:35:47` | "Segundo 8 de janeiro" | *"Mas eu quero um segundo 8 de janeiro. Calma. Eu quero que eles entrem lá, quero que quebre a [ __ ] toda e que eles vão presos de novo. [...] Eu quero ver esses merd tudo preso."* | Provocação punitiva; o contexto imediato esclarece que ele quer a reincidência para prender os golpistas. |
| `03:55:28` | MBL/Renan | *"Acho que eles não fizeram, né? Mas eu acho que as as críticas do Renan acabaram dando uma fortalecida."* | Resposta a superchat; tese ambígua, sem dado. |
| `03:58:35` | Flávio | *"Porque o Flávio é fraco, fraco, fraco das ideias."* | Opinião sobre a fraqueza do candidato derrotado. |
| `04:01:50` | Encerramento | *"Obrigado a todos que nos acompanharam aqui nessa eleição, nesse segundo turno."* | Fechamento da transmissão. |
| `04:04:03` | Fim | *"Fomos."* | Última fala registrada. |

**Nota sobre a transcrição:** os trechos acima vêm da legenda automática `pt-orig`; erros de ASR foram preservados com `[sic]` quando relevantes ("frudar", "odiamento", "trage"). A ASR mascara palavrões com `[ __ ]`; a análise não reconstruiu o termo. As falas de superchat e de clipes externos estão identificadas no marcador para não serem atribuídas ao apresentador.
""",

    MATRIZ_ADMIRALTY=r"""
| Vértice Probatório | Fato Analisado | Evidência Documental / Testemunhal | Classificação Admiralty | Veredito Técnico |
| :---: | :--- | :--- | :--- | :---: |
| **V1** | Petry afirmou que o TSE paralisou a apuração com menos de 1% das urnas e Lula em 57% | Transcrição `[00:10:52]` e `[00:11:07]`; VTT `pt-orig`; e cronologia oficial: totalização interrompida às **17h06 com 0,25% das urnas**, retomada às 19h | `A1` (fala registrada + interrupção corroborada em fonte jornalística) | 🟢 **[FATO PROVADO NOS AUTOS]** (a paralisação existiu; os 57% são snapshot não auditado) |
| **V2** | A transmissão teve falhas técnicas, reinício de modem e segunda live acidental, com picos de chat sincronizados | Transcrição `[00:28:20]`, `[00:32:15]`, `[00:33:12]`; chat de 19:02, 19:05 e 19:08; JSONL | `A1` (duas fontes primárias independentes) | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V3** | Os cinco picos de Z-score são técnicos ou emocionais, não operações políticas | Cruzamento da Camada 1 com a transcrição e o conteúdo do chat; tabela de reconciliação da Regra 4 | `B1` (dados quantitativos + contexto qualitativo) | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V4** | Os 27 "scripts" são memes, perguntas e cânticos com gatilho no vídeo, não astroturfing | Camada 3; clusters "QUE SITE É ESSE?" (46/42), "Volta BIA" (32/32), "Bora Lula" (23/22); contexto da tela e da vitória | `B2` (corpus primário + interpretação contextual) | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V5** | As duas equipes pediram a prorrogação da votação até as 19h | Fala de Petry em `[02:31:41]`, `[02:32:09]` e `[02:32:48]` + cronologia jornalística: campanha de Lula/PT protocola às **13h22** e amplia para todo o país às **15h42**; campanha de Flávio/PL pede às **15h50** (19 cidades em SP, PR e SC; G1 registra também MG e RS) por chuvas e falta de energia; Zanin decide às **17h03** | `A1` (fala + duas fontes jornalísticas independentes + decisão judicial) | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V6** | O resultado declarado na live foi 99,87% apurados, Lula 51,76% e Flávio 48,24% | Transcrição `[02:56:40]`, `[02:56:46]` e `[02:56:49]`; resultado final oficial: Lula **51,78%** (64,2 mi) x Flávio **48,22%** (59,8 mi), concluído às **22h33** | `A1` (fala + totalização oficial) | 🟢 **[FATO PROVADO NOS AUTOS]** (snapshot da live compatível com o final) |
| **V7** | O público do chat é majoritariamente pró-Lula | 594 mensagens com "Lula" contra 437 com "Bolsonaro/Flávio"; top comentários pró-Lula; cânticos de vitória | `B2` (contagem lexical + amostra qualitativa) | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V8** | A frase "segundo 8 de janeiro" foi uma provocação para prender reincidentes, não uma convocação de golpe | Transcrição `[03:35:47]` a `[03:36:03]`, com o esclarecimento imediato "quero ver esses merd tudo preso" | `B2` (fala completa; interpretação contextual) | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V9** | Thales Gomes alegou que mesários em Santa Catarina colhiam digitais e votavam em Lula | Fala de Petry em `[00:18:12]`, que atribui a alegação a Thales e a chama de invenção; nenhuma prova exibida | `C3` (relato de terceiro, sem documento) | 🔴 **[HIPÓTESE PLAUSÍVEL NÃO COMPROVADA]** |

**Critério:** `A1` = fonte primária, alta confiabilidade, corroborada; `B2` = fonte primária com interpretação ou confirmação pendente; `C3` = fonte única ou não corroborada. O veredito 🟢 recai sobre o **fato registrado**, não sobre a veracidade material da alegação eleitoral.

**Verificação em fontes abertas (29/10/2026):**

| Fonte | O que confirma | Link |
| :--- | :--- | :--- |
| **Exame** — cronologia dos pedidos | Lula/PT às 13h22 e 15h42; Flávio/PL às 15h50; Zanin às 17h03; TSE interrompe às 17h06 com 0,25%; votação encerrada e apuração retomada às 19h | [exame.com](https://exame.com/brasil/veja-a-cronologia-dos-pedidos-de-lula-e-flavio-para-prorrogar-a-votacao-no-2o-turno/) |
| **UOL** — quem pediu a prorrogação | Solicitações das duas campanhas ao TSE e ao STF | [noticias.uol.com.br](https://noticias.uol.com.br/eleicoes/2026/10/25/quem-pediu-a-prorrogacao-da-votacao-entenda-solicitacoes-ao-tse-e-ao-stf.ghtm) |
| **G1** — decisão | Zanin prorroga a votação em todo o país até as 19h | [g1.globo.com](https://g1.globo.com/politica/eleicoes/2026/noticia/2026/10/25/zanin-prorroga-votacao.ghtml) |
| **G1** — pedido de Flávio | Extensão solicitada para MG, RS, PR, SP e SC por chuvas | [g1.globo.com](https://g1.globo.com/politica/eleicoes/2026/noticia/2026/10/25/campanha-de-flavio-bolsonaro-pede-pede-ao-tse-extensao-do-horario-de-votacao-em-mg-e-rs-por-chuvas.ghtml) |
| **Senado** — resultado final | Lula 51,78% (64,2 mi) x Flávio 48,22% (59,8 mi), concluído às 22h33 | [senado.leg.br](https://www12.senado.leg.br/noticias/materias/2026/10/25/lula-e-reeleito-para-quarto-mandato-de-presidente) |
| **TSE** — nota oficial | Esclarecimento sobre a prorrogação da votação | [tse.jus.br](https://www.tse.jus.br/comunicacao/noticias/2026/Outubro/esclarecimento-sobre-prorrogacao-da-votacao) |

**Ressalva terminológica:** Petry fala em "adiamento da eleição"; o ato foi **extensão do horário** para as urnas ainda abertas, não adiamento do pleito. A alegação sobre mesários em Santa Catarina (V9) segue sem registro público localizável em busca aberta em 29/10/2026.
""",

    FUNDAMENTACAO_JURIDICA=r"""
| Dispositivo Legal | Tipificação | Conduta Concreta Documentada | Subsunção |
| :--- | :--- | :--- | :---: |
| **Código Eleitoral (Lei 4.737/1965), Art. 323** | Divulgar, na propaganda, fato que sabe inverídico, capaz de influenciar o eleitorado | Alegações de fraude e de coleta de digitais por mesários; não há prova nos autos e o próprio Petry chama a história de "invenção" | **Fraca** — a live é comentário/entretenimento, não propaganda eleitoral; falta demonstração de dolo específico |
| **Código Eleitoral, Art. 326** | Difamação na propaganda eleitoral | Críticas a Flávio ("fraco das ideias") e a Thales/Marçal ("estética bagaceira") | **Fraca** — crítica política e humor; não há imputação de fato criminoso determinado |
| **Código Penal, Art. 286** | Incitação pública ao crime | Clipe de Thales convoca eleitores a "ficar na porta da zona eleitoral" | **Fraca** — observação de zona eleitoral é lícita; não há convocação de violência |
| **Código Penal, Art. 359-L (Lei 14.197/2021)** | Abolição violenta do Estado Democrático de Direito | Frase "eu quero um segundo 8 de janeiro", seguida de "quero ver esses merd tudo preso" | **Fraca** — o contexto é punitivo, não de ataque violento; falta ato concreto |
| **Código Penal, Art. 359-M (Lei 14.197/2021)** | Golpe de Estado | Mesma frase, lida isoladamente | **Fraca** — ausência de ato de depor governo legitimamente constituído |
| **Código Civil, Art. 186 e 927** | Ato ilícito e dever de indenizar | Alegações graves contra o sistema eleitoral e contra pessoas nomeadas | **Média** — depende de prova de dano e de nexo; a via cível é mais plausível que a penal |
| **Resolução TSE nº 23.714/2022** | Poder de polícia contra desinformação | Conteúdo que atribui fraude ao sistema sem prova | **Média** — medida administrativa possível, sujeita a contraditório e proporcionalidade |

### Nota deontológica

Esta tabela é um **gabarito de hipóteses de enquadramento**, não uma acusação. O Observatório não substitui o Ministério Público, a Justiça Eleitoral ou a defesa dos citados. A subsunção "fraca" não significa inexistência de ilícito; significa que os elementos do tipo não estão demonstrados no corpus desta peça. A alegação dos mesários é a mais grave e a menos documentada: ela é atribuída a Thales Gomes, não a Petry, e não foi acompanhada de prova. A via mais consistente é a **preservação de provas e a notificação dos citados**, não a tipificação penal imediata.
""",

    CONTRADITORIO=r"""
| Ator Citado | Posição Oficial / Argumento de Defesa | Confronto com Dados e Fatos Apurados |
| :--- | :--- | :--- |
| **Arthur Petry** | Não localizada até o fechamento (2026-10-29). | (1) Diz que o TSE "paralisou" (`00:10:52`) — a interrupção existiu (17h06, 0,25%, retomada às 19h) — e defende a prorrogação por logística (`01:27:47`), o que é coerente com o registro público; (2) afirma que "as duas equipes pediram" (`02:32:09`), corroborado por Exame/G1 (Lula 13h22/15h42; Flávio 15h50); (3) a provocação "quero um segundo 8 de janeiro" é esclarecida no contexto imediato ("quero ver esses merd tudo preso", `03:35:47`-`03:36:03`); (4) o ponto frágil remanescente é chamar a história dos mesários de invenção e ainda assim mantê-la no ar por vários minutos. |
| **Thales Gomes** | Não localizada até o fechamento (2026-10-29). | A alegação de que mesários em Santa Catarina colhiam digitais e votavam em Lula é atribuída a ele por Petry (`00:18:12`); nenhum documento, áudio ou print é exibido na live. O clipe em `01:10:53` reforça a tese de fraude sem prova. A acusação é grave e não foi submetida ao contraditório. |
| **Flávio (candidato)** | Não localizada até o fechamento (2026-10-29). | A equipe de Flávio pediu a extensão até as 19h às 15h50, conforme G1; o pedido é corroborado, embora Petry não exiba o documento. Petry também o desqualifica ("fraco, fraco, fraco das ideias", `03:58:35`). |
| **Renan Santos / MBL** | Não localizada até o fechamento (2026-10-29). | Petry responde a um superchat que o MBL "não fez o L", mas que "as críticas do Renan acabaram dando uma fortalecida" (`03:55:28`); a tese é ambígua e não é sustentada por dados na live. |
| **Bianca** | Não localizada até o fechamento (2026-10-29). | Aparece apenas fora de quadro; recusa-se a entrar na live (`00:41`-`01:33`), o que gera o meme "volta Bia" (32 msgs/32 autores). Não há fala política atribuível a ela no corpus. |
| **TSE (instituição citada)** | Não se manifestou na live. A cronologia oficial registra interrupção da totalização às 17h06, com 0,25% das urnas, e retomada às 19h; a decisão de extensão foi do ministro Zanin, às 17h03. | A apuração prossegue na própria transmissão: 90% às `02:28:53`, 99,87% às `02:56:40`. O intervalo entre a pausa e a retomada é de menos de duas horas, compatível com o registro público. |
| **Nando Moura** | Não localizado até o fechamento (2026-10-29). | Citado por um espectador em superchat (`03:18:39`), não por Petry; não há declaração do apresentador sobre ele no corpus. |

**Nota:** o contraditório é **documental e interno**. Nenhum dos citados foi ouvido; as posições oficiais devem ser buscadas antes de qualquer conclusão definitiva. A ausência de resposta não é indício de culpa.
""",
)
