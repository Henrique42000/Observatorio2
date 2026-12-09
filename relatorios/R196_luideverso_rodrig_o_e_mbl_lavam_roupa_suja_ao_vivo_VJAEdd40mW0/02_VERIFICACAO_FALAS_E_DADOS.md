# DOSSIE R196 | VOLUME 02: VERIFICACAO PERICIAL DE FALAS, DOCUMENTOS E PROVAS
## RODRIGÃO E MBL LAVAM ROUPA SUJA AO VIVO | Canal: luideverso

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Metadados:** [`dados/meta/meta_VJAEdd40mW0.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/meta/meta_VJAEdd40mW0.json) | Hash: `9c08f8718cbc6effa33e6c87cf78e5ab46594f46dc3817eec66a8548621b839f`
* **Transcricao Pericial:** [`dados/transcripts/transcript_VJAEdd40mW0.txt`](file:///c:/Users/Henrique/Documents/Observatório/dados/transcripts/transcript_VJAEdd40mW0.txt) | Hash: `4e4103a1a94a13f19c99bd5793c051776b0ab5755fa76cf9965643801d614f76`
* **Comentarios Minerados:** [`dados/comments/comments_VJAEdd40mW0.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_VJAEdd40mW0.json) | Hash: `6c1ddeba3ad496766d8ccd098f6944878002cbe095227f9865cbe2ba296c4477`
* **Telemetria Forense:** [`dados/forense/forense_VJAEdd40mW0.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_VJAEdd40mW0.json) | Hash: `ae3323ea0af84cfea08c63e98ec299d6b526909d7a5fd13cff61451974f81d7f`

---

### FICHA TECNICA DO VIDEO
| Campo | Valor |
| :--- | :--- |
| **Canal** | luideverso (`@luideverso`) | Inscritos: 439,000 |
| **Titulo** | RODRIGÃO E MBL LAVAM ROUPA SUJA AO VIVO |
| **ID** | `VJAEdd40mW0` | Duracao: 22m14s |
| **Views / Likes / Comentarios** | 229,981 / 4,897 / 1,050 |
| **Taxa de Engajamento** | 2.586% |
| **Data de Publicacao** | 20260929 |

---


## 3. Cronologia do Video & Falas Verbatim (Transcricoes Literais)


### 3.1 Metodologia de Ancoragem Temporal (Revisão Canônica)

Esta cronologia **não usa estimativa proporcional**. A transcrição fornecida pelo aquisitor ([`dados/transcripts/transcript_VJAEdd40mW0.txt`](file:///c:/Users/Henrique/Documents/Observatório/dados/transcripts/transcript_VJAEdd40mW0.txt)) chegou **sem marcas de tempo**, porque o passo de limpeza de legendas do pipeline remove expressivamente padrões `\d{2}:\d{2}` antes da gravação em disco — defeito já documentado no Dossiê R193.

Para restaurar a cadeia temporal:

| Etapa | Operação | Resultado Verificável |
| :---: | :--- | :--- |
| 1 | Download direto do VTT de legendas automáticas em português (com `truststore` injetado na cadeia SSL; **nenhuma verificação de certificado foi desativada**) | [`dados/subs/VJAEdd40mW0.pt.vtt`](file:///c:/Users/Henrique/Documents/Observatório/dados/subs/VJAEdd40mW0.pt.vtt) — 219.288 bytes, **1.315 cues**, primeira cue `00:00:00.040 --> 00:00:02.389` |
| 2 | Espelho de integridade do arquivo baixado | `dados/subs/VJAEdd40mW0.pt-orig.vtt` — hash SHA-256 **idêntico** ao do VTT principal (`f3f8acb2…924cc9`), provando ausência de edição |
| 3 | Parse de cues: remoção de tags `<...>`, desescape HTML (`&gt;&gt;` → `>>`), junção de cues rolantes, colapso de espaços | 1.315 cues limpas com `start`/`end` em `HH:MM:SS.mmm` |
| 4 | Segmentação por marcadores de turno `>>` e ancoragem de cada turno pela **maior prefixração comum** em janela monotônica (sondas decrescentes de 10→1 tokens, cursor não-decrescente para evitar deriva) | [`dados/transcripts/segments_ts_VJAEdd40mW0.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/transcripts/segments_ts_VJAEdd40mW0.json) — 162 segmentos, campo `match` por turno |
| 5 | Transcrição pericial final | [`dados/transcripts/transcript_ts_VJAEdd40mW0.txt`](file:///c:/Users/Henrique/Documents/Observatório/dados/transcripts/transcript_ts_VJAEdd40mW0.txt) — **162/162 turnos ancorados (100%)** |
| 6 | Porta de integridade mecânica: toda marca `HH:MM:SS` citada neste dossiê precisa existir como turno ancorado | ✅ Gate executado; nenhuma marca inventada |

> **Granularidade real:** as cues rolantes do ASR do YouTube sobrepõem texto, então o timestamp de um turno é o **início da primeira cue que contém o turno**, não o instante exato da palavra. Tolerância operacional desta cronologia: **±2 segundos**. Dois turnos podem compartilhar o mesmo segundo de início (marcadores curtos intercalados); nesses casos a ordem é a do arquivo.

### 3.2 Teste de Correspondência com o Evento Primário (Triangulação R164)

A descrição do vídeo aponta o material base: `https://youtu.be/hSUhWdeok-g`. Este projeto **já possui** esse evento, dossiêado como **R164** — `Renan Santos Renato Battista e Arthur do Val - Caravana do Missão - Podcast 3 Irmãos`, 20.868 s (5h47m48s), premiere, 308.763 visualizações, 693.000 inscritos ([`dados/meta/meta_hSUhWdeok-g.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/meta/meta_hSUhWdeok-g.json)).

Executou-se busca mecânica de 21 sondas de frase (normalizadas, insensíveis a acento) do recorte de 22 min contra a transcrição local de 281.658 caracteres do evento primário:

| Camada de Sonda | Termos Testados | Correspondências |
| :--- | :--- | :--- |
| **Léxico central do embate** | *"canais de terceiros"*, *"derrubar"*, *"fofoqueiro"*, *"sem cinto"*, *"código de trânsito"*, *"assédio jurídico"*, *"decisão do ministro"*, *"pão de queijo"*, *"chegou tua bandeira"*, *"cúmplices"*, *"ex MBL"*, *"parava no grau"* | **0 / 12** |
| **Ontologias periféricas do mesmo evento** | *"rodrigao"* (19×), *"cabele"* (32×), *"missao"* (33×), *"minas"* (24×), *"gustavo arons"* (1×), *"vilela"* (1×), *"renat"* (34×), *"Robertinho"* (20×), *"nando moura"* (7×) | **9 / 9 presentes** |

**Leitura pericial:** as ontologias comprovam que o recorte pertence **ao mesmo universo/evento** já periciado no R164 (mesmo elenco, mesmo veículo, mesmo corredor de nomes). Contudo, **o trecho específico do embate não é localizado na transcrição local do evento primário**, o que impede afirmar identidade verbatim entre os dois arquivos. Consequências: (i) é proibido, neste dossiê, atribuir ao recorte a autoridade documental da transmissão integral; (ii) a hipótese de que a transcrição local de `hSUhWdeok-g` seja **parcial ou de outra faixa horária** é a mais provável, mas não testada aqui; (iii) há divergência interna de metadados sobre o mesmo ID: [`dados/meta/hSUhWdeok-g.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/meta/hSUhWdeok-g.json) registra canal *"MBL - Movimento Brasil Livre"* e título *"A EXTINÇÃO DE NANDO MOURA"*, enquanto `meta_hSUhWdeok-g.json` registra *"Podcast 3 irmãos"* e o título da caravana — achado de qualidade de dado, registrado no Vol. 3.

### 3.3 Quadro de Nomes e Reconstruções de ASR

| Grafia no ASR (com timestamp) | Reconstrução Adotada | Grau | Base da Reconstrução |
| :--- | :--- | :--- | :--- |
| *"Rodrigão"* / *"Rodrigo"* [00:00:02], [00:12:27] | **Rodrigo — Podcast 3 Irmãos** | 🟢 | Vocativo explícito em cena + elenco verificado no R164 |
| *"Robertinho"* [00:06:34], [00:15:08] | **Roberto — Podcast 3 Irmãos** | 🟡 | Vocativo + elenco R164; alcunha reduzida |
| *"Artur"* [00:09:29], [00:12:37], [00:18:36] | **Arthur do Val (Mamãe Falei)** | 🟡 | Autodeclaração *"Eu, Artur"* + elenco R164 + menção a *"envolvendo também o mãe falei em 2022"* [00:04:09] |
| *"Renato"* / *"Renatão"* [00:00:06], [00:01:10] | **Renato Battista (Missão)** | 🟡 | Vocativo em cena + elenco R164; a base de comentários nomeia *"esse Renato Batista é um adolescente de 40 anos"* (1.200 curtidas) |
| *"ministro CO Nunes"* / *"Cásio Nunes"* / *"Csio Nunes"* / *"Castro Nunes"* [00:02:17]–[00:03:22] | **Kassio Nunes Marques, presidente do TSE** | 🟡 (cargo: 🟢) | Quatro variantes fonéticas do mesmo nome + a afirmação *"Ministro presidente do TSE"* [00:02:28]; o cargo em 2026 foi verificado independentemente (posse em maio/2026) |
| *"Gustavo Aronson"* [00:02:35] | **Gustavo Aronso** | 🟢 (grafia) | Grafia *"Gustavo Aronso"* recorrente no acervo **fora deste dossiê**: 36 menções em 10 relatórios e 25 em 10 transcrições — sempre como integrante da equipe de Nando Moura |
| *"João Decens"* / *"João Decense"* [00:03:55], [00:05:32] | **Não identificado** | 🔴 | Sem sobrenome verificável; nenhuma ocorrência no acervo do Observatório |
| *"Cabeleira"* / *"cabeleira"* [00:16:16], [00:16:52], [00:17:35] | **Produção/equipe 3 Irmãos** | 🟡 | 32 ocorrências da raiz *"cabele"* na transcrição do evento primário |
| *"Monarque"* [00:11:21], [00:11:52] | **Monark (Bruno Aiub)** | 🟡 | Grafia fonética + presença no mesmo circuito (Flow) já registrada no acervo; ver dossiê de personas RP02 |
| *"igor 3K"* [00:09:25] | **Igor 3K** | 🟢 | Acervo fora deste dossiê: 222 menções em 57 relatórios e 15 em 9 transcrições |
| *"Pavanato"* [00:14:49], [00:17:41] | **Pavanato** | 🟢 | Acervo fora deste dossiê: 54 menções em 14 relatórios e 37 em 14 transcrições |
| *"engenheiro Léo"* / *"Léo"* [00:14:39], [00:17:23] | **Léo (engenheiro)** | 🟡 | Acervo fora deste dossiê: 151 menções de *"engenheiro"* em 40 relatórios (padrão *"engenheiro L…"* = 130) |
| *"Costenado"* [00:20:11] | **Costenaro** | 🟡 | 45 ocorrências da grafia *"Costenaro"* em 16 transcrições do acervo, das quais 41 fora deste dossiê (ex-MBL) |
| *"Glenda"* [00:20:11] | **Glenda Varotto** | 🟢 | Acervo fora deste dossiê: 683 menções em 86 relatórios e 281 em 26 transcrições |
| *"Faustinho"* [00:20:11] | **Não identificado** | 🔴 | 1 única ocorrência de padrão vizinho no acervo (*"Faustino"*, `transcript_K0tCM9067o0.txt`), sem relação estabelecida com o vocativo em cena |
| *"Júnior Shed"* / *"Júnior Ched"* [00:13:00], [00:21:47] | **Não identificado** | 🔴 | **Zero** ocorrências de padrão compatível fora das transcrições deste próprio vídeo (6 ocorrências, todas em `VJAEdd40mW0`) |
| *"Tamir"* [00:11:16] | **Não identificado** | 🔴 | Prenome frequente no acervo (397 menções em 12 transcrições, entre elas a do R193, e 308 em relatórios), **mas** o vocativo deste vídeo é único (1 ocorrência) e não há base para vincular à mesma pessoa; mantido como não identificado |
| *"Alê"* [00:19:18] | **Não identificado** | 🔴 | Vocativo isolado |
| *"Moro"* [00:05:12] | **Não identificado (possível referência a Sérgio Moro)** | 🔴 | Fragmento de frase em digressão; não há base para afirmação |
| *"Vilela"* / *"Vilelo"* [00:06:47], [00:08:47] | **Pessoa/local da caravana** | 🟡 | 1 ocorrência de *"vilela"* na transcrição primária; papel exato indeterminado |
| *"Rancho Bom"* [00:07:01] | **Destino da viagem** | 🔴 | Menção única, não verificável nesta base |
| *"Nando Moura"* [00:00:30] e passim | **Nando Moura** | 🟢 | Nome próprio integral pronunciado; dossiê de personas RP03 |
| *"Renan Santos"* [00:02:17] | **Renan Santos** | 🟢 | Nome próprio integral pronunciado; acervo fora deste dossiê: 936 menções em 188 relatórios e 704 em 74 transcrições |
| `Flow` [00:05:39], `Redcast` [00:05:58], `Cestaro` [00:05:58], `sextário` [00:05:39], `três irmãos` [00:08:47] — grafias ASR [00:05:39]–[00:05:58] | **Programas/canais citados** | 🟡 | Grafias de ASR; *"Flow"* e *"3 irmãos"* são os únicos estáveis |

### 3.4 Cronologia Pericial por Blocos

| Timestamp | Marcador Fático | Transcrição Literal (*Verbatim*) | Análise Pericial |
| :---: | :--- | :--- | :--- |
| `00:00:02` | **Abertura do curador** | *"Estão tomando uma lavada aí, tomando um sabão dos caras do missão. Rodrigão."* | O enquadramento é dado antes do conteúdo: "lavada/sabão" + destino nominal ("Rodrigão") + agente ("os caras do missão"). É tese declarada, não descrição neutra — fixa o viés editorial do recorte (ver L-1/2.1) |
| `00:00:06` | **Primeira acusação: "leva e traz"** | *"Mas você quer o quê, Renato? Senora muito feia. Muito feia. Você foi um belo de um leve trás. Mas você quer o quê, Renato? Você quer que ele não receba o Nando Moura? Você quer que não tenha o programa? Eu falei não. Então o que você falou para ele não condiz com a verdade."* | Turno fundante e sintático-impossível: **fala de terceiros condensada** (a pergunta dirigida a Renato reproduz o advogado) + acusação + pergunta retórica + autoabsolvição + veredito ("não condiz com a verdade"). O ASR colapsou dois locutores em um turno — atribuição nominal aqui é **proibida**, ver L-2 |
| `00:00:06` | **Negativa imediata** | *"Mas não, não, pera aí. Condiz sim."* | Réplica no mesmo segundo de início: sobreposição de fala, indício de ambiente sem moderação |
| `00:00:23` | **Ameaça de autofagia probatória** | *"Não condiz. Tá fazendo corte contra você mesma?"* — *"Não, não tô não, cara. Só a pessoa cortar o que o Rodrigão entendeu e cortar o que eu falei."* | Aparece o conceito operacional de todo o caso: **o corte seletivo como arma**. O interlocutor pede que se separe "o que Rodrigão entendeu" de "o que eu falei" — a disputa é de interpretação, não de fato |
| `00:00:30` | **Acusação de conduta recorrente em bastidores** | *"E eu acho, Rodrigão, que isso te prejudica, cara, porque não é a primeira pessoa na internet que fala que você é nos bastidores, você atua dessa forma de leva e traz mensagem do outro. Não tem leve trás não."* | Núcleo da ofensa: conduta atribuída a **bastidores** (não documentável no ar) + argumento de multidão ("não é a primeira pessoa"). A réplica na mesma linha nega o fato, não o método |
| `00:00:30` | **Escárnio + narrativa de agenda** | *"E Rodrigão ficou feio, hein? Tomando uns freg dos caras do missão. [...] Quando o Nando Moura fala: "Ó, eu vou no três irmãos". Ele falou isso há uns dois, três meses atrás. E quando falou isso, você virou para mim e falou assim: "Eu quero ir no mesmo dia". Eu falei: "Não, não dá para ir no mesmo dia, Renatão."* | Transição do ataque para a **reconstituição de cronologia interna**: quem pediu o quê, quando. Revela que a visita do litigante externo estava sendo disputada entre os próprios blocos — mercado de tempo de antena, não acidente |
| `00:01:07` | **Direito de réplica como condição** | *"Não, então eu tenho que ir no dia seguinte."* | Primeira formulação da lógica de paridade por data: a compensação do ataque é o espaço espejado |
| `00:01:10` | **Acordo explícito de agenda** | *"Eu tenho que eu tenho que ter o meu espaço no dia, tava na agenda. Eu tenho que ter o meu espaço no dia seguinte. E até assim, [ __ ] mano, vocês vão receber esse cara mesmo [...] concorda comigo que você não queria que a gente recebesse o Nando Moura?"* | O pedido de "mesmo espaço" não é exigência futura: é relato de **acordo já firmado**. A pergunta final tenta extrair admissão de má-fé — técnica de coerção conversacional |
| `00:01:29` | **Contra-ataque e exibição de prova** | *"Vamos lá, vou te responder sobre isso. Primeiro que você fez uma coisa muito feia, muito feia. Você foi um belo de um leve trás."* — *"mandi uma mensagem que eu te mostro a mensagem aqui. Mostro pro seu público a mensagem."* | Espelhamento literal da acusação (mesma fórmula, mesma ordem) + anúncio de **prova exibida em tela**. O litígio migra da palavra para o artefato |
| `00:01:51` | **Ônus da prova pedido** | *"Não, tá bem. Eu quero ver o processo."* | Pedido mínimo de contraditório: ver o processo. Nunca é atendido em voz alta em todo o recorte (ver (b) da Tríade) |
| `00:01:59` | **Chantagem de saída / ultimato** | *"Ah, eu pedia para parar no grau e desci do ônibus e ir embora. Paro no grau. Aí, não admito. Me chamando de leve trás. Eu ia, eu parava no grau."* — *"A minha mensagem é essa aqui, ó."* | Duas vozes colapsadas: uma ameaça de abandono do veículo (poder de saída como barganha) e a exibição do print. O corpo e a tela são as duas provas postas em cena |
| `00:02:12` | **Confirmação visual** | *"Aí, ó. Olha. Tá, tá, tá. Realmente"* | Momento decisivo: **a parte acusada confirma o conteúdo do artefato**. Não há controvérsia sobre a existência da mensagem — só sobre sua qualificação |
| `00:02:17` | **Objeto processual alegado** | *"eu mandei uma decisão do ministro CO Nunes que a gente processou o Nando Moura por ele ter feito associações do Missão e do Renan Santos com Adolf Hitler e com nazismo."* | A fala fixa: (i) órgão (ministro), (ii) réu (Nando Moura), (iii) conduta imputada (associação com Hitler/nazismo), (iv) requerente ("a gente"). É a proposição mais verificável do recorte — e a mais relevante eleitoralmente |
| `00:02:28` | **Resultado alegado** | *"Ministro presidente do TSE, olhou, leu as nossas e deu razão pra gente."* | Alegação de êxito jurisdicional + claim de anterioridade argumentativa ("as nossas"). A **qualidade de presidente do TSE é verificável** e correta para 2026; a decisão em si não está nos autos desta base |
| `00:02:35` | **Reconstituição do teor e do vazamento** | *"e falou: "Olha, este cara não pode fazer mais isso nem no canal dele, nem no canal de terceiros. Eu, por achar que era amigo de você, te mandei mensagem com essa decisão para falar o seguinte: "Rodrigão, [...] fala pro seu jurídico olhar essa decisão do ministro Castro Nunes num processo nosso contra o Nando Moura. Foi isso que eu te mandei." Aí você manda essa mensagem pro cara, pro cara aqui, ó, pro Gustavo Aronson. "Não deixem uma criança perto desse cara". Eu não deixaria. Aí você manda, os caras me mandaram uma decisão do TSE tentando impedir vocês de participar do Csio Nunes. Em momento algum pensamos retroceder, amanhã estaremos juntos."* | Turno mais denso do arquivo: contém a **tese do alcance a terceiros** em formulação direta, a justificativa afetiva ("amigo"), a acusação de repasse a Gustavo Aronso e a **leitura adversa atribuída ao destinatário** ("tentando impedir vocês de participar"). Aqui nasce o caso: a mesma frase é lida como alerta por um lado e como tentativa de interdição por outro |
| `00:03:17` | **Anuência parcial** | *"Exato."* | Reconhecimento de que a leitura adversa circulou — a escalada passa a ser sobre autoria interpretativa |
| `00:03:19` | **Defesa de transparência** | *"Não, mas não é um leve tra. Eu inclusive falei isso ao vivo."* | Argumento de defesa: a conduta foi pública, logo não é bastidor. **Relevante pericialmente**: se confirmada a fala ao vivo em outro canal, a acusação de "leva e traz" perde base |
| `00:03:22` | **Negação em plenária + motif declarado** | *"Eu falei isso ao vivo no flow que vocês mandaram uma mensagem do Cásio Nunes, um um um processo falando que não era para participar. Eu fiquei pistola com isso, cara. Mentira. Mentira. Mentira. Eu eu fiz isso para preservar vocês."* | Tríplice negação + novo motivo: **preservar** (não constranger). O verbete "flow" ancora a defesa em canal third-party verificável — e é o ponto exato onde o Dossiê R193 ancora sua tese de coerção |
| `00:03:38` | **Testemunha da parte adversa** | *"E sabe quem sabe quem é a minha testemunha? Um cara que inclusive eu nem sei se ele gosta da gente. Eu acho até que ele é de esquerda, que é o advogado de vocês."* | Estratégia probatória sofisticada: convocar advogado do adversário como testemunha neutra. Se confirmado, é a peça mais forte da defesa — mas o nome vem corrompido no ASR |
| `00:03:46` | **Lamento performático** | *"Ah, que que é isso, hein? [...] Rodrigão tomou uns fregas."* | Retorno ao léxico de humilhação; o curador/plateia interna confirma o enquadramento de derrota |
| `00:03:55` | **Identificação da testemunha** | *"O João Decens, porque ele me ligou"* — [00:03:57] *"e ele perguntou o seguinte para mim. E ele pode ser testemunha disso. [...] "Mas você quer o quê, Renato? Você quer que ele não receba o Nando Moura?""* | A testemunha é apresentada como **autor da pergunta** que abre o recorte [00:00:06]: o turno inicial era, na verdade, fala alheia reproduzida. Redefine a leitura de todo o Bloco 1 |
| `00:04:09` | **Digressão de segurança viária** | *"Ah, agora que eu percebi uma coisa, hein? Esse ônibus do MBL, crime gravíssimo, crime gravíssimo, está sendo acometido, cometido nesse nesse ônibus. Vocês já perceberam, gente? Ninguém, ninguém de de ensino de segurança. Me lembrou um trágico, me lembrou um trágico incidente envolvendo também o mãe falei em 2022. [...] Que que você tem contra o código de trânsito brasileiro, hein?"* | Mudança de terreno: acusa no plano moral/regulatório (trânsito) quando perde no plano documental. Invoca incidente de 2022 contra o cognome do visitante — **alegação não verificada nesta base** (ver Proposição P-9) |
| `00:04:50` | **Admissão de intenção litigiosa** | *"Você quer que não tenha o programa? Eu falei não, de maneira cabal. [...] Não, eu estou mandando isso para vocês porque se ele cometer crimes"* — [00:05:01] *"eu vou processá-lo."* | Formulação condicional que reabre a tese de risco: processar **o autor**, não o hospedeiro. Distingue, em voz própria, os dois alvos — diferencial analítico central |
| `00:05:06` | **Consulta sobre terceiros** | *"E pode ser que a decisão, como tá escrito,"* [00:05:01] — *"ela fale de canais de terceiros. Eu quero saber se isso é um problema para vocês."* | O aviso é reformulado como **pergunta de conformidade**: pedido de anuência, não ordem. Leitura favorável ao visitante; o bloco seguinte mostra que o destinatário não a aceitou |
| `00:05:12` | **Versão do destinatário sobre o aviso** | *"Falei que frase, né? sem competência, sem caráter e agora sem cinto. Eu gostei. E eles ficam 3 minutos e meio, 2 minutos e meio analisando essa notícia, cara. [...] Não, porque o Moro sem cinto, mamãe"* | Metalinguagem sobre **tempo de análise de notícia**: acusa o bloco visitante de expended 3 minutos examinando matéria contra ele. Revela disputa por agenda editorial dentro do veículo |
| `00:05:34` | **Pergunta de fechamento** | *"Então não é um problema os canais receberem o Nando Moura hoje."* | Tentativa de obter admissão limpa e utilizável — técnica de inquérito conversacional |
| `00:05:39` | **Reafirmação de autonomia editorial** | *"Se eu quiser levar, eu posso levar. Se eu quiser levar de novo, eu posso levar. Canal é seu. Canal é seu. Se o Flow quiser levar, pode levar. Se o sextário quiser levar, pode levar. O canal é seu. A única coisa que eu pedi para todos os podcast, me dê o mesmo espaço, porque o cara, ele vai usar a tua audiência"* | Doutrina declarada: **soberania do hospedeiro** + pedido único de paridade. É o antídoto retórico perfeito à acusação de censura — e deve ser confrontado com a fala de [00:12:58] |
| `00:05:58` | **Mapa de resposta multi-canal** | *"Eu quero ter o mesmo espaço para rebater uma a uma. [...] O o Flow nos convidou dia 30. estaremos lá. O Cestaro a gente vai lá assim que ele for. Se ele for no Redcast que ele já marcou, eu vou também e vou aqui em vocês e vou rebater tudo que ele falou."* | **Calendário operacional exposto**: Flow (dia 30), Cestari, Redcast e o próprio 3 Irmãos. Dado de valor preditivo: permite verificar D+7/D+30 se as agendas ocorreram |
| `00:06:26` | **Reformulação da divergência** | *"Mas não, não, pera aí. Condiz sim. Porque ó, eu vou te falar um negócio. Uma coisa é você me manda um processo."* | Distinção crucial: receber um documento ≠ receber uma ameaça. A briga é sobre o **ato de fala** acompanhatório |
| `00:06:34` | **Inserto cênico (corpos e banco)** | *"Coitado, Robertinho, não tá cabendo no banco, coitado. Sai daí, Robertinho. Deixa o Rodrigão aí, pô. O cara tá tomando quanto banco, pô? O cara tem 3 m de altura, né?"* | Prova indiciária de espaço confinado em movimento (ver 2.0). Revela hierarquia de assento → quem é o centro do conflito |
| `00:06:47` | **Rito de escalonamento do aviso** | *"Fala assim: encaminha pro seu jurídio para ele dar uma olhada. Encaminha pro seu jurídico e aí depois no dia seguinte o Artur vai lá no, o Artur e você vai lá no Vilela e lá no Vilela vocês subiram"* | Reconstrução da cadeia de repasse em 24 h: print → jurídico → terceiros. É a **coreografia do vazamento** descrita pelo próprio autor |
| `00:07:01` | **Local e precariedade** | *"nossa, mas que estradinha ruim que eles estão, hein? Aonde que eles estão? Tá louco? tão indo pro pro rancho bom que é estrada de terra balanceira"* | Confirma deslocamento em curso durante o embate; nada foi editado para isolar o conflito |
| `00:07:11` | **Ameaça institucionalizada como previsão** | *"inclusive podcasts inclusive podcasts tomem cuidado. Tomem cuidado quem for nando, porque vai derrubar e não é o MBL que vai derrubar não. Não é o MBL que vai derrubar, é o TSE que vai derrubar."* | Terceira pessoa deslocada: o visitante **atribui a interdição ao órgão**, não a si. Movimento retórico de terceirização da coerção — o texto mais citável contra o bloco |
| `00:07:41` | **Dramatização da fragilidade** | *"vai chorar. Vai, vai fazer o Rodrigão chorar."* | Ironia de proteção: inversão vítima/carrasco sem tocar o objeto |
| `00:07:45` | **Qualificação jurídica da conduta** | *"Na minha opinião, o que aconteceu foi um assédio jurídico. Tipo assim, não faz isso porque ou tu vai tomar uma multa ou tu vai ter seu canal [ __ ]"* | O rótulo central do caso é cunhado em cena: **assédio jurídico**, com a consequência temida nomeada (multa; canal). É a tese adversária completa em uma frase |
| `00:07:54` | **Refinamento da tese de respingo** | *"uma assédio jurídico que não conteve nenhuma ação jurídica. [...] O que eu falei foi existe uma decisão do TSE contra o Nando Moura, não tem nada a ver com podcast, em que se ele usar canais de terceiros para cometer crimes, isso pode respingar em todo mundo. E eu ainda falo, isso independe da minha vontade"* | Duplo movimento: (i) define o assédio como **ausência de ação** — argumento forte, pois a peça seria só aviso; (ii) admite responsabilidade solidária de terceiros, dissociando-a da própria vontade |
| `00:08:31` | **Doutrina de responsabilização em cadeia** | *"Opa, vocês não tem que acionar o TSE para derrubar o vídeo, não. Para processar ele. [...] Eu não quero que canais, eu não quero que você ninguém sofra qualquer tipo de punição."* | Nega intenção de interdição e reafirma intenção de litígio pessoal. Consistente com [00:05:01] |
| `00:08:47` | **Teoria da vigilância antecipada** | *"Você tem que acionar o TS para falar que eu tô falando, eu tô falando antes. Olha, este fulano de tal está cometendo crime contra mim. [...] Se ele sair do ambiente dele e cometer este mesmo crime no ambiente de terceiros, este crime não pode ser permitido, ainda que seja em ambiente de terceiros. Portanto, você que é um terceiro, seja você três irmãos, o Vilelo, quem quer que seja, estou avisando antes."* | Formulação mais explícita de **notificação prévia de terceiros nominalmente identificados** ("três irmãos"). Se praticada, converte avisos em base de futuro pleito de responsabilidade — o núcleo estratégico deste dossiê |
| `00:09:25` | **Precedente invocado: recusa de hospedeiro** | *"O Igor 3K cagou para esse negócio, né? O Igor 3K cagou."* | Usa a conduta de outro canal como prova de que o aviso não vincula — argumento simétrico ao da soberania de [00:05:39] |
| `00:09:29` | **Negação de cumplicidade + autodeclaração** | *"Carem vocês, isso não tem nada a ver. Tipo assim, ó, quem levar o Nando Moura aí, agora nós vamos moer na justiça porque vocês são cúmplices de jeito nenhum, cara. [...] E eu estou falando ainda no podcast. Eu, Artur, desejo que isso não aconteça, mas isso independe da minha vontade. Eu deixo claro."* | O visitante reproduz — para negar — a frase que caracteriza a acusação ("vocês são cúmplices") e **autodeclara o nome "Artur"**, base da atribuição usada no quadro 3.3 |
| `00:09:57` | **Teste hipotético de soberania** | *"Tá, vamos lá. O Nando vem no três irmãos. Aí o Nando fala uma [ __ ] mentira sobre vocês. [...] Vocês têm o poder de acionar o TSE."* | O anfitrião constrói o caso inverso para expor a assimetria: se o direito é deles, também é seu |
| `00:10:12` | **Resposta elíptica** | *"Depende."* — *"Mostrar ou tem a decisão tá lá. Ui. A decisão tá lá. você poder acionar o TSE, entregar o link para eles e falar assim, ó, eu quero."* | "Depende" é a única concessão de indeterminação; o restante assume a existência da decisão como instrumento acionável |
| `00:10:22` | **Terceiro participante entra no litígio** | *"Será que o Artur Pretri recebeu também o negocinho? Mandaram pro Artur Petri também ou não?"* | Revela que o mesmo material foi distribuído a mais de um destinatário — **padrão de campanha de aviso**, não gesto isolado. "Artur Petri" deve ser lido como **Arthur Petry** (jornalista, dossiês R183/R186/R191/R192), **não** como o visitante "Artur" |
| `00:10:32` | **Escalar ao extremo: derrubar canal** | *"Que esse vídeo seja derrubado e o CSE pode tanto derrubar o vídeo quanto também derrubar o canal. Derrubar o canal, isso é possível. Você vocês fariam isso mesmo se fosse prejudicar o canal, três irmãos, o cestaram o flow. Vocês fariam isso?"* | Pergunta-força do recorte: admite a possibilidade de interdição total e pergunta se o adversário a usaria. Força o oponente a declarar sua própria doutrina |
| `00:10:51` | **Autoimputação de danos máximos** | *"Se um cara vai no meu canal e fala assim: "O Rodrigão é um nazista PD"."* — [00:10:58] *"te acusa dos dois piores crimes"* | Hierarquia axiológica explícita: nazismo e pedofilia como acusações absolutas, usadas para legitimar resposta judicial em qualquer ambiente |
| `00:11:03` | **Confirmação de disposição litigiosa** | *"Vou processar o cara."* | Admissão clara — e simétrica à de [00:05:01]. Neutraliza a narrativa de que apenas um lado judicializa |
| `00:11:16` | **Inserto de objeto (bandeira)** | *"Opa, chegou tua bandeira, Tamir."* — [00:11:18] *"Vou atrás, vou atrás. Vou hoje no correio"* | Quebra de registro por item remetido por espectador: prova de economia material do formato (correio → símbolo → exibição) |
| `00:11:21` | **Doutrina final: vídeo, não canal** | *"com seu canal eu não faria. Deixaria. [...] Então, me chame de autoritário porque eu vou te falar. Se uma pessoa for cometer crimes em canal de terceiro e eu tiver a possibilidade de derrubar, impedir o crime, eu vou derrubar não o canal, eu vou derrubar o vídeo. E aí eu vou trazer uma outra analogia que as pessoas não entendem. Eu estava um dia na frente do Monarque."* | **A proposição mais citável do arquivo**: autodenomina-se autoritário e separa conteúdo de veículo. É a doutrina de censura seletiva em primeira pessoa, e o teste empírico para GA-3/GA-5 |
| `00:11:52` | **Analogia do canal suspenso** | *"Hã,"* [00:11:48] — *"cai o canal do Monarque. Sim,"* [00:11:49] — *"cai."* [00:11:49] — *"Monarque, por que caiu o seu canal? Porque eu compartilhei a live da Argentina his."* [00:11:52] | Caso-modelo de responsabilização do compartilhador. Não verificável nesta base (alegação de terceira mão) — usado retoricamente para normalizar o respingo |
| `00:11:56` | **A nuance doutrinária** | *"Aí eu falei, eu falei, sou contra o seu canal cair. Sou a favor da live do argentino não ser permitida. Existe uma nuance. [...] Eu não quero que o Monarque perca o canal, mas eu não quero que o argentino esteja livre para cometer um crime."* | Distinção conteúdo/veículo formulada como "nuance" — a chave conceitual de toda a disputa e a mais explorável em edição por terceiros |
| `00:12:27` | **Fechamento do argumento** | *"Me acusando de nazista, de PD, do que quer que seja, usando um canal de terceiro, que o crime seja impedido de cometer. Não vai com cara, isso é uma coisa fácil de entender, Rodrigo."* | Reivindicação de evidência ("fácil de entender") como encerramento de debate — move de argumento para senso comum |
| `00:12:37` | **Recusa da evidência** | *"Não é fácil de entender, Artur. E e eu só quero que você entenda essa questão de ferrar o canal. Eu Ah, é só para derrubar o vídeo. [...] Agora na decisão lá fala que isso pode"* | A discordância é explicitamente sobre **interpretabilidade**: nega a transparência alegada e exige considerar o dano ao canal |
| `00:12:55` | **Leitura do dispositivo** | *"também punir o canal e derrubar o canal."* | Alegação sobre o **conteúdo da decisão** (punição de canais). É a frase cuja veracidade depende inteiramente do documento não exibido — ver P-2 |
| `00:12:58` | **Poder de escolha do alvo** | *"Mas quem escolhe a decisão sou eu."* — [00:13:00] *"Não. Não."* | Pico do litígio: afirmação de agência unilateral sobre a aplicação de ordem judicial, refutada em cena em 2 segundos |
| `00:13:00` | **Reenquadramento + ameaça de publicação** | *"Então o que que eu posso fazer? Aí eu te mando lá para te avisar como amigo. Como amigo. [ __ ] velho. Para te avisar. Mostra mensagem. [...] Eu vou publicar lá no meu x a mensagem para vocês verem o que eu falei e o que o Rodrigão falou. [...] Falou que você é fofoqueiro. Júnior Shed 2. Não é possível."* | Conversão do embate em litígio de **publicidade**: quem controla o arquivo controla a versão. GA-1 nasce aqui — a promessa é verificável e ainda pendente nesta data |
| `00:14:07` | **Acusação de distorção** | *"Eu que te mandei. Só que aí você distorce, você distor, você distorce absolutamente o que eu te falei para dizer algo que eu não disse. Não disse."* | Redução ao absurdo simétrico: cada lado imputa ao outro o mesmo vício (distorção), tornando o print indefensável sem o documento |
| `00:14:23` | **Ataque-em-pastel** | *"Você é um cara muito gente boa. Você trata todo mundo muito bem. Mas"* — [00:14:25] *"mas é fofoqueiro."* | Estrutura retórica de elogio-que-antecede-acusação; a alcunha passa de conduta a identidade |
| `00:14:27` → `00:14:49` | **Catálogo de agravos não provados** | *"Caral, você já fez isso comigo? quiser pode falar. Já fez, você foi falar pro Jones que eu queria desistir do debate,"* [00:14:27] — [00:14:49] *"O Léo é mentiroso."* / *"o Pavanato saiu falando coisa que você fez."* | Contra-ofensiva por **reputação agregada**: enumera atores (Jones, Léo, Pavanato) sem nenhum artefato. Exemplifica empiricamente a "mentira a partir de várias verdades" |
| `00:15:08` | **Exposição de quem abandona o aliado** | *"O Robertinho afinou, ficou com medo. Ô, Robertinho, largando o teu irmão aí, a a pras oncinha. Largou o irmão aí pras onça. [...] Que tamanho de sova."* | Uso de terceiro silente como prova de covardia: mecanismo de coerção interna do grupo anfitrião |
| `00:15:26` | **Argumento de multidão formalizado** | *"Um monte de gente que eu saí, cara. É um monte de gente, um monte de gente falando que o Rodrigão teve atitudes ruins nos bastidores de abrir conversas e de fazer leve trás."* | A acusação passa a ser defendida pela **contagem de vozes**, não por evidência — o que a Asa B deste projeto mediria se houvesse chat ao vivo |
| `00:15:44` | **Dramatização da postura corporal** | *"Tadinha lá. Ele ficou ó lá. [ __ ] que isso, Rodrigão? Os caras foram para cima de você. Chamou de fofoqueira. [...] Lá ele tá todo acanhado agora ali. Quero um pão de queijo. Eu quero, quero voltar para Minas. [...] Solidariedade é o Rodrigão, hein."* | Leitura de estado corporal alheio (**acanhado**) feita verbalmente — única pista de kinésis disponível, e por isso registrada como indício, não observação (L-1/L-2) |
| `00:16:12` | **Oferta de defesa sistemática** | *"Eu vou explicar cada um também. 15 minutos."* — [00:16:16] *"Vai abrir outra live depois. Isso aqui não acaba não. Léo, por exemplo, teve a discussão, começa a discussão por causa do machado."* | O anfitrião tenta converter escárnio em **exposição argumentada** (15 min) — e invoca um objeto ("machado") cuja história não é contada no recorte |
| `00:16:16` | **Defesa por reciprocidade** | *"Cabeleira foi lá e deu exposit nele. Eu também não acho que tá certo, mas foi o jeito que a gente tinha de mostrar como você mostrou que hoje o seu"* | Admite o erro alheio e o justifica por simetria de método — precedente para a tese de que "todos fazem" |
| `00:16:52` | **Espelho do celular** | *"Não, mas você mostrou seu celular aqui também mostrando conversa. Você acabou de fazer isso"* | O anfitrião usa o próprio gesto do adversário como refutação: o print exibido é conduta recorrente nos dois lados |
| `00:17:20` | **Duplo padrão** | *"Quando você faz tá certo, quando ele fez tá errado. Não, não é assim."* | Formulação explícita da acusação de assimetria normativa — argumento de legitimidade, não de fato |
| `00:17:23` | **Versão do debate cancelado** | *"O ele o que o engenheiro Léo me falou é que marcaram debate, ele cancelou. Vocês não falaram que cancelou?"* — [00:17:31] *"Eu não sei, eu não sei."* | Testemunho de hearsay (Léo) e recusa imediata de confirmação pelo anfitrião: nenhuma das versões é provada |
| `00:17:41` | **Desqualificação de fonte** | *"Do pavanato. Pavan do Pavanato. É o Pavanato é a coisa mais ridícula que eu já vi até hoje. Talvez na internet."* — [00:17:52] *"Que falar que a gente armou, que ele tava com medo da gente sequestrar ele lá dentro."* | Ataque à credibilidade de quem denuncia bastidores; a alegação de "sequestro" é citada apenas para ser ridicularizada |
| `00:18:01` | **Recuo estratégico** | *"Só para dizer, eu eu acho, eu não tô achando que ele tá certo. Eu só tô dizendo que tem várias pessoas falando."* | Distanciamento de responsabilidade pelo conteúdo reproduzido — fórmula de negação de autoria em difusão de acusação |
| `00:18:12` | **Confissão de reiteração** | *"Ah, Rodrigão, que isso, hein? Ah, não. Tô falando que o Rodrigão é fofoqueiro. Estou dizendo que tem várias pessoas chamando você de fofoqueiro, Rodrigão."* | Retificação metalinguística: o falante admite usar a voz dos outros como prova. Núcleo da disputa epistêmica do arquivo |
| `00:18:36` | **Histórico de defesa mútua** | *"mas do Artur eu do Artur eu já defendi o Artur. Falei nunca."* — [00:18:40] *"Artur peidou pro Jones. Peidou pro Jones."* | Capital relacional como atenuante: a relação prévia é invocada para requalificar o ato |
| `00:18:52` | **Quid pro quo da recusa** | *"Não, mas você não quer mais. Você não quer mais, pô. [...] Quando ele queria, você não quis. Aí quando você quis não quer. Ui."* | Revela histórico de convites recíprocos recusados: o litígio atual tem raiz em **assimetria de agenda pretérita** |
| `00:19:10` | **Proposta de pacto** | *"Acho que a falta vocês falarem que a gente jamais vai mandar nada de ofício para derrubar podcast de ninguém. Isso tem que ficar claro."* — [00:19:17] *"É verdade."* | Cláusula de não-interdição solicitada e anuída: o momento de maior valor institucional do recorte |
| `00:19:26` | **Encerramento prematuro do pacto** | *"não vai fazer isso. Então pronto, então."* — [00:19:29] *"Ah, então então é isso. Então é isso. Se não for fazer, é isso."* | Fecho social do acordo (2 turnos): tudo indicava resolução |
| `00:19:33` | **Retirada imediata da cláusula** | *"Pera, pera. Não não é bem assim. Se o Nando Moura for em outro lugar chamar a gente de nazista, a gente não vai acionar."* | O pacto é reaberto em 4 segundos: a anuência vale apenas para "derrubar", não para "processar" |
| `00:19:39` | **Precisão da distinção** | *"Se ele for lá e dizer o Artur é um PD, [ __ ] velho, ele vai ser processado. É óbvio. Processado, mas derrubar, tipo, tirar, mas vou falar um negócio, ó. Nossa galera, nossa galera vai me ferrar com isso daí. Mas eu, eu nunca fui filha da [ __ ] com vocês. [...] Eu falei: "Mano, eu nunca vou trazer um ex MBL aqui no Três Irmãos para falar mal de vocês"."* | Diferenciação técnica **processar ≠ interditar**, feita em resposta a objeção de plateia interna ("nossa galera vai me ferrar"). O compromisso de não-importar dissidentes nasce aqui |
| `00:20:11` | **Inventário de contenção editorial** | *"Eu não trouxe o Costenado, eu não trouxe a Glenda depois. Eu não trouxe uma pai de gente mesmo geral pedindo. O Faustinho nunca veio, nenhum ex MBL nunca veio aqui para falar mal de vocês, porque eu acho que tudo tem que ser questionado para vocês. [...] O caso do Nando bem porque não é MBL."* | **Exceção declarada**: o litigante externo foi aceito *porque não é MBL*. Prova de que a política de contenção tem fronteira partária — essencial para prever GA-4 |
| `00:20:53` | **Reciprocidade como moeda** | *"não, não vai. E se viesse ia dar grana para [ __ ] pra gente. Mesmo assim eu não fiz porque eu falei com ele, velho, tu tá sendo injusto para [ __ ] de me chamar de filha da [ __ ]"* — *"não, não. Vamos ser justo aqui. Ele falou que você é fofoqueiro. Ele não falou que você é filho da mãe, ele falou que você é fofoqueiro. É diferente."* | Terceira voz arbitra a gradação do insulto: **fofoqueiro ≠ filho da mãe**. É o único momento de mediação efetiva e a base para avaliar quem modera o embate |
| `00:21:20` | **Retorno ao problema hermenêutico** | *"Pessoa fala uma coisa, você entende outra, velho. Mas ó, posso falar uma coisa?"* | Reancoragem: o conflito é sobre a possibilidade de compreensão compartilhada |
| `00:21:23` | **Concessão parcial** | *"Será que você é fofoqueiro, né? Isso é verdade."* — [00:21:25] *"Coisa que nós vamos concordar, então. É possível, é possível ou contar uma mentira a partir de várias"* + *"contar uma mentira a partir de várias verdades."* (o ASR duplicou a cláusula por sobreposição de cues rolantes; transcrição integral em custódia) | Admissão de veracidade parcial + formulação da **teoria da mentira agregada**. O ponto mais alto de produção de conhecimento do arquivo |
| `00:21:35` | **Teoria da construção de narrativa** | *"eu posso vir aqui juntar um monte de pessoa que fala mal de vocês e chegar numa conclusão que vocês são isso que eu quis dizer."* — [00:21:41] *"Não que essas pessoas têm todas razão e talvez não tenham. Talvez vocês tenham razão em todas."* | Método de validação de boato descrito pela própria vítima potencial. É o alerta operativo para toda a Asa B do Observatório |
| `00:21:47` | **Veredito e fiança do curador** | *"Eh, Rodrigão, que sabão, hein? Tomou um sabão aí do Partido Missão, hein? Tá aí, chat. Que que vocês acharam? Vocês acham que o Rodrigão é santo? Você acha que ele é ele é o fofoqueiro que pintam? Aí já não basta o Júnior Ched com essa fama agora. [...] Eu ponho a mão no fogo pro Rodrigão, tá? Eu ponho a mão no fogo pelo Rodrigão e você. M."* | Encerramento: o curador solicita veredito popular e oferece fiança pessoal. Converte arquivo em julgamento — e define o viés residual do recorte |

### 3.5 Densidade Temporal do Embate

| Métrica | Valor | Método |
| :--- | :--- | :--- |
| Turnos transcritos ancorados | **162 / 162** | Parse de VTT + ancoragem por prefixração em janela monotônica |
| Turnos por minuto | 7,31 | 162 ÷ 22,23 min |
| Cues brutas do VTT | 1.315 | Contagem direta no arquivo `f3f8acb2…924cc9` |
| Turnos contendo a raiz "leve/leva" | 8 | Busca insensível a acento na transcrição ancorada |
| Turnos contendo "fofoqueiro" | 6 | Idem |
| Turnos mencionando "Nando" | 12 | Idem |
| Intervalo entre primeiro e último turno | [00:00:02] → [00:21:47] | Extremos da transcrição ancorada |


---

## 4. Matriz Probatoria Admiralty System (Triangulacao 3V)


### 4.0 Escala Adotada

| Código | Significado |
| :--- | :--- |
| `A1` | Confissão/admissão direta em áudio primário da própria parte, ou documento exibido e conferível |
| `A2` | Declaração pessoal não contraditada, em áudio primário |
| `B2` | Corroboração por fonte secundária independente (dossiê de terceiro, base de comentários, outro canal) |
| `C3` | Alegação de hearsay, analogia ou memória não documentada |
| `E3` | Impossível verificação com os artefatos em poder do Observatório |

**Regra dos 3 vértices:** `🟢 [FATO PROVADO NOS AUTOS]` exige Testemunhal (T) + Documental/Autos (D) + Contexto Histórico (C). Ausente qualquer vértice, o máximo atingível é `🟡 [VEROSSIMILHANÇA ALTA]`.

### 4.1 Matriz Probatória — 18 Proposições

| Nº | Proposição | Vértices (T/D/C) | Evidência | Class. | Veredito |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **P-1** | O visitante enviou ao anfitrião, por mensagem, material de decisão judicial envolvendo litígio contra Nando Moura | **T+T** (admissões cruzadas) | *"te mandei mensagem com essa decisão"* [00:02:35] × *"Você me mandou um processo. Você mandou um processo, falou assim: "Compartilha com seu jurídico""* [00:13:00] × confirmação visual *"Tá, tá, tá. Realmente"* [00:02:12] | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** — o *envio* é admitido por ambos os polos adversos |
| **P-2** | Existe decisão do TSE, proferida por seu presidente, em processo do bloco MBL/Missão contra Nando Moura por associação de Renan Santos/Missão a Hitler e nazismo | T (declarante interessado) | *"eu mandei uma decisão do ministro CO Nunes que a gente processou o Nando Moura"* [00:02:17]; *"Ministro presidente do TSE, olhou, leu as nossas e deu razão pra gente"* [00:02:28] | `A2`+`C3` | 🟡 **[VEROSSIMILHANÇA ALTA]** — o cargo é verificável e correto em 2026; o número/teor da decisão não está nesta base. Corroboração indireta: R193 já descrevia *"decisão do TSE derrubando vídeo de Nando ao Rodrigão"* |
| **P-3** | A decisão alegada alcançaria também **canais de terceiros** (responsabilização do hospedeiro) | T (só a parte que a cita) | *"este cara não pode fazer mais isso nem no canal dele, nem no canal de terceiros"* [00:02:35]; *"se ele usar canais de terceiros para cometer crimes, isso pode respingar em todo mundo"* [00:07:54]; *"Agora na decisão lá fala que isso pode [...] também punir o canal e derrubar o canal"* [00:12:37]/[00:12:55] [00:12:55] | `C3` | 🔴 **[HIPÓTESE PLAUSÍVEL NÃO COMPROVADA]** — depende integralmente do dispositivo não exibido; jamais lido em voz alta |
| **P-4** | O anfitrião repassou o material a integrantes da equipe do litigante externo | T (acusação) × T (não negação) | *"Aí você manda essa mensagem pro cara, pro cara aqui, ó, pro Gustavo Aronson"* [00:02:35] × *"Eu compartilhei com o jurídico, compartilhei com o cara e compartilhei até com outros podcast"* [00:13:00] | `A2`+`B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** — a admissão de compartilhamento é ampla; a identidade do destinatário permanece grafada por ASR |
| **P-5** | O mesmo material foi distribuído a outros veículos/alvos além do anfitrião | T (pergunta em cena) | *"Será que o Artur Pretri recebeu também o negocinho? Mandaram pro Artur Petri também ou não?"* [00:10:22] | `C3` | 🔴 **[HIPÓTESE PLAUSÍVEL NÃO COMPROVADA]** — padrão de campanha não demonstrado; exige GA-1 |
| **P-6** | O anfitrião qualifica o envio como tentativa de coerção ("assédio jurídico") sem ação jurídica correspondente | T (autoria própria) | *"Na minha opinião, o que aconteceu foi um assédio jurídico"* [00:07:45]; *"uma assédio jurídico que não conteve nenhuma ação jurídica"* [00:07:54] | `A2` | 🟢 **[FATO PROVADO NOS AUTOS]** quanto **à existência da acusação** (não quanto à sua procedência) |
| **P-7** | O visitante formula doutrina de interdição seletiva: derrubar o vídeo, não o canal | T (autodeclaração) | *"eu vou derrubar não o canal, eu vou derrubar o vídeo"* [00:11:21]; *"Sou a favor da live do argentino não ser permitida. Existe uma nuance"* [00:11:56] | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** — declaração doutrinária em primeira pessoa, citável |
| **P-8** | O visitante alega poder de escolha sobre o alcance da decisão | T (autodeclaração) × T (refutada) | *"Mas quem escolhe a decisão sou eu"* [00:12:58] × *"Não. Não."* [00:13:00] | `A2` | 🟡 **[VEROSSIMILHANÇA ALTA]** — a fala é factual; a competência alegada é juridicamente insustentável sem autos |
| **P-9** | O ônibus da caravana operava em infração de trânsito (cinto) e o bloco tem precedente de incidente viário em 2022 | T (observação jocosa) | *"crime gravíssimo [...] cometido nesse nesse ônibus"* [00:04:09]; *"Me lembrou um trágico [...] incidente envolvendo também o mãe falei em 2022"* [00:04:09]; *"sem competência, sem caráter e agora sem cinto"* [00:05:12] | `C3`+`E3` | 🔴 **[HIPÓTESE PLAUSÍVEL NÃO COMPROVADA]** — sem imagem, sem auto de infração, sem identificação do incidente |
| **P-10** | Houve acordo prévio de "mesmo espaço" entre hospedeiros para responder ao litigante externo | T (narrativa unilateral) × T (parcial confirmação) | *"me dê o mesmo espaço"* [00:05:39]; *"todos fizeram isso comigo [...] O o Flow nos convidou dia 30. estaremos lá"* [00:05:58] × *"Eu não sei, eu não sei"* [00:17:31] | `A2`+`C3` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **P-11** | A testemunha do aviso seria o advogado do próprio anfitrião | T (alegação nominal corrompida) | *"que é o advogado de vocês"* [00:03:38]; *"O João Decens, porque ele me ligou"* [00:03:55] | `C3` | 🔴 **[HIPÓTESE PLAUSÍVEL NÃO COMPROVADA]** — identidade não recuperável no ASR nem no acervo |
| **P-12** | O anfitrião compromete-se a não convidar ex-membros do bloco visitante para atacá-lo | T (autodeclaração) | *"eu nunca vou trazer um ex MBL aqui no Três Irmãos para falar mal de vocês"* [00:19:39]; *"Eu não trouxe o Costenado, eu não trouxe a Glenda depois [...] nenhum ex MBL nunca veio aqui"* [00:20:11] | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** quanto ao compromisso; a exceção *"O caso do Nando bem porque não é MBL"* [00:20:11] está igualmente registrada |
| **P-13** | Pacto de não-interdição foi proposto, anuído e revogado na mesma conversa | T (sequência completa) | [00:19:10] proposta → *"É verdade"* [00:19:17] anuência → [00:19:33] revogação parcial → *"ele vai ser processado. É óbvio"* [00:19:39] | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** — sequência auditável e datada |
| **P-14** | O anfitrião admite disposição de processar quem o acusar em canal de terceiros | T (autodeclaração) | *"Vou processar o cara"* [00:11:03]; *"Se um cara vai no meu canal e fala assim: "O Rodrigão é um nazista PD""* [00:10:51] | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **P-15** | O litígio de bastidores sobre "leva e traz" é praticado por terceiros nomeados (Léo, Pavanato, Jones) | T ( hearsay agregado) | *"o engenheiro Léo já me falou de algo que você fez"* [00:14:39]; *"O Léo é mentiroso"* [00:14:49]; *"um monte de gente falando que o Rodrigão teve atitudes ruins nos bastidores"* [00:15:26] | `C3` | 🔴 **[HIPÓTESE PLAUSÍVEL NÃO COMPROVADA]** — nenhum artefato; é exatamente o mecanismo criticado em [00:21:35] |
| **P-16** | O recorte de 22 min pertence ao mesmo evento da Caravana do Missão periciada no R164 | T (ontologias) + D (descrição com link) + C (dossiê R164) | Descrição do vídeo com `hSUhWdeok-g` + 9/9 nomes periféricos presentes na transcrição primária | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** — 0/12 sondas do léxico central do embate, logo o **segmento exato** não é localizado localmente |
| **P-17** | A recepção do público foi majoritariamente crítica ao bloco visitante | D (base de 1.046 comentários) | Top-10 por curtidas concentra-se em críticas a Renato/MBL (1.200, 789, 669, 556, 556, 535, 523, 458) | `A1`(dados) | 🟡 **[VEROSSIMILHANÇA ALTA]** — viés de seleção: comentários de um canal de reação anti-MBL não representam audiência geral |
| **P-18** | Houve operação coordenada de astroturfing nesta base de comentários | Contestação interna: Camada 5 = 0 nós/0 arestas; $H_{char}$ = 3,991; repetição máxima 3× com 1 autor; 7 estimados sintéticos | [`dados/forense/forense_VJAEdd40mW0.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_VJAEdd40mW0.json) | `E3` | 🔴 **[REJEITADA]** — a saída automática (H3, 89%) é insustentável frente às próprias camadas 2, 3 e 5; ver §8.1–§8.3 do Vol. 3 |

### 4.2 Placar Probatório Consolidado

| Veredito | Nº de Proposições | Percentual |
| :--- | :---: | :---: |
| 🟢 **[FATO PROVADO NOS AUTOS]** | 6 (P-1, P-6, P-7, P-12, P-13, P-14) | 33,3% |
| 🟡 **[VEROSSIMILHANÇA ALTA]** | 6 (P-2, P-4, P-8, P-10, P-16, P-17) | 33,3% |
| 🔴 **[NÃO COMPROVADA / REJEITADA]** | 6 (P-3, P-5, P-9, P-11, P-15, P-18) | 33,3% |

**Leitura estrutural do placar:** o arquivo prova **condutas de fala** (quem disse o quê, quem admitiu o envio, qual doutrina foi formulada) e não prova **nenhuma das premissas institucionais** alegadas (existência e alcance da decisão, identidade da testemunha, ocorrências de bastidor). Essa é a assinatura de um litígio de reputação: altíssima densidade de admissões verbais e zero densidade documental. É, também, a razão pela qual a Proposição P-2 e a P-3 permanecem a fronteira a ser resolvida por GA-1/GA-2.

### 4.3 Documentos e Artefatos Evocados em Cena (Nunca Produzidos)

| Artefato | Momento da Evocação | Status Custodial |
| :--- | :--- | :--- |
| Captura de tela da mensagem enviada | [00:01:39], [00:01:59], [00:02:12] | Exibida fisicamente no veículo; **não está na cadeia de custódia** do Observatório |
| Decisão judicial (ministro presidente do TSE) | [00:02:17], [00:02:35], [00:12:55] | Inexistente nesta base; número/autuação nunca lidos |
| Conversa com "Léo"/"Cabeleira"/"Pavanato" | [00:16:52], [00:17:23], [00:17:41] | Referidas como prints mostrados em outros episódios; não produzidos |
| Publicação prometida no X | [00:13:00] | **Pendente** — gatilho GA-1; monitorar |
| Agenda de respostas (Flow dia 30, Cestari, Redcast) | [00:05:58] | Verificável publicamente; gatilho D+7 |


---

## 5. Fundamentacao Juridica & Gabarito Penal


> **Enquadramento metodológico obrigatório:** as tipificações abaixo são **gabaritos de verificação**, não acusações. Nenhuma conduta narrada em cena foi julgada, e este dossiê não imputa crime a pessoa alguma. Cada dispositivo é apresentado com a conduta concreta a que se conectaria **caso** a premissa fática (ainda não provada) se confirmasse.

### 5.1 Núcleo Constitucional — Liberdade de Expressão vs. Vedação de Censura

| Dispositivo | Tipificação | Conduta Concreta em Cena |
| :--- | :--- | :--- |
| **CF/88, art. 5º, IV e IX; art. 220, §§ 1º e 2º** | Liberdade de manifestação de pensamento; vedação expressa a qualquer censura de natureza política, ideológica e artística | A doutrina formulada em [00:11:21] (*"eu vou derrubar não o canal, eu vou derrubar o vídeo"*) e a tese de respingo a hospedeiros [00:08:47] colocam-se no limiar entre **exigir cumprimento de decisão judicial** (lícito) e **exercer pressão para não veicular** (potencialmente censura privada). A vedação do art. 220 dirige-se ao Estado; entre particulares, o debate transita para abuso de direito e concorrência |
| **CF/88, art. 5º, XLI e XLIV** | Toda manifestação de pensamento é constitucional; racismo é inafiançável e imprescritível | O objeto do litígio citado — associação de dirigentes a *"Adolf Hitler e com nazismo"* [00:02:17] — situa-se exatamente na interseção dessas normas: a conduta imputada ao réu é expressão, e a conduta alegada como ofensa é discurso de ódio |

### 5.2 Esfera Eleitoral — O Ponto Crítico do Dossiê

| Dispositivo | Tipificação | Conduta Concreta em Cena |
| :--- | :--- | :--- |
| **Lei 9.504/1997, art. 22 (abuso de poder)** e **art. 24-A** | Sanção por uso abusivo de poder político/econômico; ilícito de propaganda | Se a decisão invocada [00:02:17] for **eleitoral**, o uso dela como aviso a veículos que ainda não veicularam o criticado [00:08:47] pode ser analisado como instrumentalização de tutela jurisdicional em ano de pleito — sem prejuízo de sua legitimidade. **A competência eleitoral é a razão de ser deste dossiê** |
| **Lei 9.504/1997, art. 26 c/c Res. TSE (direito de resposta)** | Resposta em caso de ofensa em propaganda eleitoral | A exigência de *"mesmo espaço para rebater uma a uma"* [00:05:58] é uma formulação **extrajudicial** de direito de resposta: o bloco pede paridade onde a lei só garante resposta em contexto eleitoral/veicular |
| **CPC, art. 139, IV (meios indutivos)** — analogia | Poder geral de instrumentação para efetividade de decisões | A frase *"Derrubar o canal, isso é possível"* [00:10:32] sugere alcance coercitivo sobre terceiros não partes. A extensão de ordens a hospedeiros exige fundamentação específica; sem autos, é alegação vazia (ver P-3) |

### 5.3 Esfera Cível e de Responsabilidade de Intermediários

| Dispositivo | Tipificação | Conduta Concreta em Cena |
| :--- | :--- | :--- |
| **Lei 12.965/2014 (Marco Civil da Internet), arts. 18 a 21** | Não responsabilização do hospedeiro por conteúdo de terceiros, senão após ordem judicial específica e descumprimento | A tese *"se ele usar canais de terceiros para cometer crimes, isso pode respingar em todo mundo"* [00:07:54] colide com a lógica do art. 19: responsabilidade do hospedeiro pressupõe **ordem específica e inexecução**, não prévio conhecimento genérico. O aviso descrito em cena funcionaria, se confirmado, como tentativa de antecipar essa obrigação por via negocial |
| **CPC, art. 187 (abuso da forma legal) e art. 229-A c.s.** | Ato abusivo decorrente de desvio de finalidade do direito | A qualificação de *"assédio jurídico que não conteve nenhuma ação jurídica"* [00:07:54] é a tese adversária, e encontra eco na noção de **processo de intimidação estratégica (SLAPP)** debatida pela doutrina processual brasileira |
| **Lei 14.879/2024 (altera o CPC para reprimir demandas temerárias e litigância predatória)** | Repressão ao uso repetitivo/temerário do Judiciário | Não há demanda temerária demonstrada nos autos desta base; registro apenas para assinalar que o ordenamento **já dispõe** de instrumento contra o abuso alegado em [00:07:45] |
| **CPC, art. 80 (litigância de má-fé)** | Alterar verdade, deduzir defesa/pretensão insustentável | Aplicável **a qualquer** dos polos, se comprovada distorção do teor da decisão alegada — a matriz é bilateral por construção |

### 5.4 Esfera Penal (Crimes contra a Honra e Nazismo)

| Dispositivo | Tipificação | Conduta Concreta em Cena |
| :--- | :--- | :--- |
| **CP, art. 138 (calúnia)** | Imputar fato definido como crime | Atribuição, no litígio citado, de associação a Hitler/nazismo [00:02:17] e as imputações de conduta em bastidores [00:15:26] são os dois únicos vetores potencialmente caluniosos do material — ambos sem prova produzida |
| **CP, art. 139 (difamação)** | Imputar fato ofensivo à reputação | *"fofoqueiro"*, *"leva e traz"*, *"atitudes ruins nos bastidores"* [00:13:00]/[00:15:26]: no direito penal, a via é **queixa-crime** (ação privada), não interdição de canal |
| **CP, art. 140 (injúria)** | Ofensa à dignidade/decoro | Termos de humilhação em cena (variação de *"sem caráter"* [00:05:12]) |
| **CP, art. 141, III (agravante)** | Crime contra candidato, funcionário público ou autoridade | Relevante porque os envolvidos são pré-candidato e dirigentes partidários em ano eleitoral |
| **Lei 7.716/1989, art. 20 e § 2º** | Praticar/incitar discriminação; **fabricar, vender, distribuir ou exibir símbolo contendo esvástica** (crime de ação pública) | Este é o dispositivo que **autoriza** a imputação de nazismo como crime (não mera ofensa) e, portanto, o único que daria lastro penal à conduta narrada em [00:02:17]. A existência de qualquer conduta enquadrável **não é provada** neste dossiê |
| **CP, art. 344 (coação no curso do processo)** | Empregar violência ou grave ameaça para influir em processo | **Não há** elemento de ameaça violenta no material; registrado expressamente para afastar a tipificação, que a leitura rasa do "aviso" poderia sugerir indevidamente |

### 5.5 Esfera Administrativa de Trânsito (Digressão Cênica)

| Dispositivo | Tipificação | Conduta Concreta em Cena |
| :--- | :--- | :--- |
| **CTB, art. 65** | Uso obrigatório de cinto de segurança por condutor e passageiros em todas as vias | Invocação em cena: *"crime gravíssimo [...] cometido nesse nesse ônibus"* [00:04:09] e *"sem cinto"* [00:05:12] |
| **CTB, art. 167** | Infração de natureza média (não uso do cinto), com sanção pecuniária | A alegação **não** é verificável: sem fotograma, sem placa, sem auto (ver P-9). Nota técnica: o vocabulário "crime" usado em cena está juridicamente errado — trata-se de infração administrativa |

### 5.6 Lacunas Documentais que Impedem Elevação de Tipificação

| Lacuna | Efeito Processual |
| :--- | :--- |
| Ausência da decisão judicial alegada (número, autuação, data, alcance) | Impossível verificar se existe obrigação que vincule terceiros — P-3 não sai de hipótese |
| Ausência da captura de tela original da mensagem | Impossível distinguir aviso de ameaça — o coração do litígio fica não provado |
| Ausência de representação criminal/notícia de ação judicial por qualquer dos polos | Não há "assédio" nem "coação" instaurados; tudo é retórica de bastidor |
| Ausência de análise fílmica (sem `ffmpeg`, sem download) | Tipificações de trânsito e qualquer prova semiótica visual são inviáveis |
| ASR sem diagonalização nominal | Autoria de enunciado é inferida; **qualquer** imputação penal exigiria laudo pericial de voz ou vídeo original |


---

## 6. O Contraditorio & Versao Formal dos Citados


### 6.0 Princípio Aplicado

Nenhuma das pessoas nomeadas no recorte teve oportunidade de contraditar esta análise em tempo real. O quadro abaixo, portanto, **não é conclusão**: é registro do estado da arte de cada versão, com a marcação explícita de onde a prova não existe. Toda afirmação atribuída a terceiro está grafada como alegação.

### 6.1 Posições Declaradas × Confronto com os Dados Apurados

| Ator Citado | Posição Oficial / Argumento de Defesa (conforme o próprio material) | Confronto com Dados Apurados |
| :--- | :--- | :--- |
| **Arthur do Val ("Artur", visitante/MBL-Missão)** | (i) O envio foi cortesia entre amigos: *"Eu, por achar que era amigo de você, te mandei mensagem com essa decisão"* [00:02:35]; (ii) foi público, não de bastidor: *"Eu inclusive falei isso ao vivo"* [00:03:19]; (iii) o motivo era protetivo: *"Eu fiz isso para preservar vocês"* [00:03:22]; (iv) a interdição não era seu ato: *"não é o MBL que vai derrubar, é o TSE que vai derrubar"* [00:07:11]; (v) a ação cabível é processar, não derrubar [00:19:39] | O arquivo confirma (i) — admissão cruzada com [00:13:00] (P-1 🟢). (ii) **verificável** em canal terceiro e não verificado nesta base. (iii) e (iv) são **qualificações**, não fatos: a fala de [00:08:47] ("*estou avisando antes*") e de [00:12:58] ("*quem escolhe a decisão sou eu*") documentam ato de comunicação deliberado com efeito inibidor, o que tensiona a defesa de mera cortesia. (v) é consistente com [00:05:01] e [00:08:31] |
| **Rodrigo "Rodrigão" (anfitrião/3 Irmãos)** | (i) A mensagem é tentativa de impedimento: *"os caras me mandaram uma decisão do TSE tentando impedir vocês de participar"* [00:02:35]; (ii) não houve quebra de sigilo: compartilhou só com jurídico e outros podcasts [00:13:00]; (iii) a acusação de "leva e traz" é calúnia recorrente: *"Não tem leve trás não"* [00:00:30]; (iv) adota política ativa de não-importar dissidentes [00:20:11] | (i) é **leitura legítima**, mas depende do teor não exibido (P-3 🔴). (ii) a própria fala de [00:13:00] confirma multiplicidade de destinatários, o que reforça a acusação adversa de repasse (P-4 🟡). (iii) o material não contém nenhuma prova de bastidor, mas também **nenhuma prova de que ele não falou**; e a admissão parcial em [00:21:23] ("*Isso é verdade*") exige leitura de contexto antes de qualquer uso |
| **Renato Battista ("Renato/Renatão")** | Não profere enunciado identificável como seu no recorte; é interpelado em [00:00:06] e [00:01:10] | **Silêncio documental.** A base de comentários, porém, o expõe nominalmente com alta adesão: *"esse Renato Batista é um adolescente de 40 anos, o cara n sabe conversar igual homem sem ficar de sorrisinho"* (1.200 curtidas). Reação de plateia ≠ prova, mas é sinal de enquadramento dominante no público do recorte |
| **Renan Santos (pré-candidato citado)** | Ausente do recorte; é nomeado como beneficiário do litígio em [00:02:17] | **Omissão relevante**: a peça processual é invocada em nome dele ("*a gente processou*") sem que ele assuma o ato em cena. O Dossiê R164 registra que, na transmissão integral, Renan admitiu encontro e doação de "Emanuel" — contexto que **não se confunde** com este recorte |
| **Nando Moura (litigante externo, objeto do litígio)** | Nenhuma palavra no material; acusado por terceiros de associação a nazismo e de uso de audiência alheia | Acusação sem contraditório. A identidade das condutas que teriam gerado a decisão **não é descrita** em voz alta: só se sabe o resultado alegado [00:02:28]. Este dossiê trata todo o bloco como **não provado** |
| **Gustavo "Aronson" (grafia ASR) → Gustavo Aronso** | Nomeado como receptor do repasse [00:02:35]; sem defesa | Acervo do Observatório registra *"Gustavo Aronso"* como integrante da equipe de Nando Moura em 13 ocorrências (dossiês R16x–R19x) — a reconstrução nominal é sólida; **a alegação de repasse não é** |
| **"João Decens" (testemunha invocada)** | Apresentado como advogado do anfitrião que teria ligado ao visitante [00:03:55] | Identidade não recuperável no ASR nem no acervo; se existir, é a única testemunha potencialmente neutra do aviso e **deve** ser priorizada em verificação |
| **Podcasts terceiros (Flow, Cestari, Redcast, "sextário", Vilela)** | Mencionados como espaços de resposta e como destinatários do aviso [00:05:58], [00:08:47] | Nenhum se pronunciou no material. O caso-modelo do canal suspenso [00:11:52] é alegação de terceira mão, **não verificada** |
| **Monark ("Monarque") / Igor 3K** | Invocados como precedentes: um canal suspenso por compartilhamento; outro que *"cagou para esse negócio"* [00:09:25] | Igor 3K está sólido no acervo (21 ocorrências); o episódio da suspensão **não** tem corroboração documental nesta base |
| **Léo ("engenheiro Léo"), Pavanato, Jones, "Júnior Shed/Ched", Faustinho, Tamir** | Citados como fonte ou tema de condutas de bastidor [00:14:39]–[00:21:47] | Nenhum artefato produzido em cena. Léo e Pavanato existem no acervo; "Júnior Shed/Ched" e "Faustinho" têm **zero** ocorrências — proibido afirmar identidade |
| **Kassio Nunes Marques (ministro presidente do TSE)** | Nomeado (em quatro grafias corrompidas) como autor da decisão invocada [00:02:17]/[00:02:35] | O **cargo** alegado ("*presidente do TSE*") confere com a realidade institucional de 2026, o que torna a reconstrução fonética plausível. Nada disso prova a existência da decisão específica — e o magistrado não foi ouvido nem tem como se defender |
| **luideverso (emissor do recorte)** | Abre com tese (*"Estão tomando uma lavada aí"* [00:00:02]) e fecha com fiança pessoal (*"Eu ponho a mão no fogo pro Rodrigão"* [00:21:47]) | Enquadramento declarado e não oculto — o que, metodologicamente, **favorece** a utilização do material: o viés é explícito, mensurável (162 turnos, 3 deles do curador) e a transcrição integral está em custódia |

### 6.2 Contraditório Pendente (Ações de Averiguação Recomendadas)

| Nº | Diligência | Prioridade | Efeito Esperado |
| :---: | :--- | :---: | :--- |
| **D-1** | Localizar a decisão eleitoral invocada em [00:02:17] (consulta pública ao jurisconsulto/TSE, por parte e classe) | **Crítica** | Converte P-2/P-3 em fato ou as desmente — destrava metade do placar |
| **D-2** | Recuperar o segmento exato dentro dos 20.868 s da transmissão do R164 (com VTT completo da fonte primária) | **Alta** | Restaura o contexto anterior e posterior ao recorte, hoje ausente |
| **D-3** | Conferir se houve publicação no X da conversa prometida em [00:13:00] | **Alta** | Gatilho GA-1; produz o documento original do litígio |
| **D-4** | Verificar fala ao vivo em outro canal alegada em [00:03:19] | **Média** | Confirma ou infirma a defesa de publicidade |
| **D-5** | Confirmar identidade da testemunha [00:03:55] e de "Artur Petry" citado em [00:10:22] | **Média** | Elimina risco de colisão homonímica entre dois "Artur" no mesmo relato |
| **D-6** | Solicitar/obter imagem dos 22 min para auditoria cênica real (instalar `ffmpeg` ou baixar apenas faixas curtas) | **Média** | Transforma a auditoria indiciária da Seção 2 em auditoria observacional |
| **D-7** | Ouvir Glenda Varotto, Costenaro, Pavanato e engenheiro Léo quanto às alegações de bastidor de [00:14:39]–[00:20:11] | **Baixa** | Evita que este dossiê reproduza acusações não contraditadas como se fossem acervo |

