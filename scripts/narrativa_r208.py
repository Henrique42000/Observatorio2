# -*- coding: utf-8 -*-
"""Narrativa qualitativa do dossiê R208 — xEzcY5yQVnM (Podcast 3 Irmãos, 31/10/2026).

Convidado: Alessandro Santana ("Canal do Negão"). Asa A escrita a partir dos três
mapas primários do transcript (tmp_probe/r208_mapa_bloco1..3.md, 100% lidos, sem
amostragem) e das verificações externas com fonte nomeada
(tmp_probe/r208_verificacao_externa.md, rodadas 1 e 2).
Convenção de citação: âncora `[HH:MM:SS]` imediatamente antes da aspas verbatim,
com os ruídos do ASR preservados (stutters, `[ __ ]`, `[risadas]`).
"""

NARRATIVA = dict()

NARRATIVA["SINTESE_EXECUTIVA"] = """### Painel bruto do objeto

| Campo | Valor apurado | Fonte |
| :--- | :--- | :--- |
| Vídeo | `xEzcY5yQVnM` — "Alessandro Santana - Podcast 3 Irmãos" | ficha técnica do Volume 01 |
| Canal | Podcast 3 Irmãos (@podcast3irmaos) — 740.000 inscritos | [`meta_xEzcY5yQVnM.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/meta/meta_xEzcY5yQVnM.json) |
| Duração | 13.392 s = 3 h 43 min 12 s | idem |
| Publicação | 31/10/2026 (transmissão ao vivo; `is_live_or_premiere = true`) | idem |
| Alcance na coleta | 81.538 visualizações · 2.052 curtidas · 291 comentários | idem |
| Taxa de engajamento | 2,874 % ((likes + comentários) / views) | idem |
| Posição temporal | **D+6** do 2º turno (25/10/2026) e D+3 da carta de Flávio Bolsonaro nos EUA (28/10/2026) | TSE / imprensa (Vol. 02 §4) |
| Base de fala | 4.358 cues com timestamp `[HH:MM:SS]` no transcript ASR, lidas integralmente em três passes | [`transcript_ts_xEzcY5yQVnM.txt`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/transcripts/transcript_ts_xEzcY5yQVnM.txt) |
| Base de audiência | 291 comentários, 180 autores, resolução temporal **diária** (mediana 86.400 s) | [`comments_xEzcY5yQVnM.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/comments/comments_xEzcY5yQVnM.json) |
| Base de chat ao vivo | **0 mensagens** — replay inexistente nas duas sondagens feitas em 02/11/2026 | [`live_chat_xEzcY5yQVnM_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/live/live_chat_xEzcY5yQVnM_stream.jsonl) |
| Evidência primária mapeada | 82 blocos temáticos · 383 citações verbatim · 192 cifras alegadas · 80 pontos de atrito · 47 registros de não-resposta · 233 nomes e instituições | mapa de blocos 1, 2 e 3 (Volume 02 §3) |

### Síntese

Este dossiê não trata de um evento de crise de narrativa, nem de uma operação de influência. Trata de um artefato raro e mais útil do que um comitê: **três horas e quarenta e três minutos de raciocínio em voz alta de um formador de opinião da periferia conservadora, gravados seis dias depois da derrota de seu campo na eleição presidencial.** Alessandro Santana — "Canal do Negão", `[01:16:59]` "Eu eu tenho 23 anos de sucata.", `[02:41:52]` "para eu tenho 46 anos, eu sou gente grande" — não fala como analista contratado: fala como o público que a cobertura profissional costuma descrever sem escutar. Não foi localizado mandato, candidatura, inquérito ou ação judicial em seu nome (homônimos descartados). O valor probatório do objeto está quase todo na **Asa A** (o que ele diz, como organiza, do que recua) e quase nenhum na **Asa B** (291 comentários com resolução de dia; gate temporal **NÃO**; chat ao vivo indisponível — ver Volume 03, Camada 1).

Seis achados sustentam a leitura:

1. **Ele recusa a tese de fraude e nomeia o responsável pelo "zico" — com a cifra certa e o órgão errado.** `[00:15:42]` "Não pode falar que teve fraude nas urnas." e `[00:16:10]` "eu acho que o que zicou, mano, o que zicou na verdade foi a decisão do do Zanin, mano." A grandeza que ele escolhe para dimensionar o problema está **correta dentro do arredondamento**: `[00:17:04]` "Teve 35.000 votos depois das 5 horas da tarde." contra **34.393 votos após as 17 h** registrados no balanço oficial do TSE — 0,026 % dos 128.236.074 depositados. Ele erra, porém, ao atribuir a decisão ao TSE: `[00:19:39]` "E até a ordem, isso assim, quem tá quem o até a ordem chegar do STF, ele passou por cima do TSE, entendeu?" — Zanin é ministro do **STF**, e a prorrogação nacional de duas horas saiu às 17 h 03 em uma reclamação da campanha de Lula (Rcl 101.673). É o erro mais repetido do episódio, porque a estrutura que ele descreveu (um ministro decidindo fora da sua competência) é exatamente o que a imprensa documentou; só o nome do órgão trocado.
2. **Ele fabrica uma cifra baixa e a usa como prova — subdimensionando o próprio caso.** `[00:17:52]` "Em Salvador, se eu não me engano, foram 20 ônibus que que não saíram." Os números documentados são **muito maiores**: 544 ônibus retidos em 5 garagens segundo o Procon-BA, ao menos 75 impedidos de sair segundo o G1, e ordem do TRE-BA de restabelecer 100 % da frota sob multa de R$ 1 milhão/hora, com prisão do secretário municipal Pablo Souza. Ao errar por excesso de modéstia, ele enfraquece a denúncia que estava certa — e um comentário de espectadora, com 24 curtidas, corrige a cena a partir do próprio território: "Em São Paulo teve sim! … o ônibus que costuma passar a cada 15 minutos demorou cerca de uma hora e meia" (`@azarath_raven`).
3. **Ele sustenta teses estruturais corretas com credenciais nominais erradas.** `[01:31:26]` "O Lula, a maior doação dele é R$ 500.000, que o mesmo cara que doou pro Lula, doou pro Fláio Bolsonaro." está **confirmado** (Erasmo Carlos Battistella, CEO da Be8, R$ 500 mil para cada campanha). Mas `[01:31:57]` "O cara da união química, velho." como maior doador de Flávio é **parcialmente falso** (R$ 500 mil; a liderança individual era de Eloi Vitorio Marchett, R$ 2 milhões), e `[01:32:11]` "Doou 3 milhões, 2 milhões." sobre o cunhado de Vorcaro é **correto em valores e errado em ano**: os R$ 5 milhões de Fabiano Zettel a Jair Bolsonaro e Tarcísio são de **2022**. No mesmo feixe, sua leitura institucional do bloqueio a Messias — `[00:24:57]` "Não conseguiu indicar o Messias pro STF." e `[00:26:11]` "Se juntou, barrou o Messias, o Alcol Columb sentou na investigação do Banco Master e não seguiu." — colapsa em parte: Lula **indicou** (MSF 7/2026), a CCJ **aprovou** por 16×11, e quem barrou foi o **Plenário** (42 × 34, voto secreto, 29/04/2026 — primeira rejeição em 132 anos). A parte provada é a mais grave: a CPI do Banco Master **nunca foi instalada**, Alcolumbre recusou-se a ler o requerimento, e em 23/09/2026 o próprio Zanin negou liminar para obrigá-lo (MS 41.085). O nexo causal "barrou Messias **para** travar Master" permanece hipótese reportada por colunistas e pelo governo — não fato provado.
4. **A audiência pagante foi mais precisa que o convidado.** As quatro afirmativas externas de maior alcance fático do episódio não saíram da boca de Santana: foram **superchats lidos em voz alta pelo host** — `[03:17:42]` "Se o rombo for de 60 a 80 bi, qual a qual a comparação com a baixa de 6.2 bi da Petrobras por corrupção em 2014?", `[03:19:03]` "cerca de 400.000 por habitante em patrimônio coletivo" e `[03:36:53]` "apenas 8% da população brasileira e utiliza Twitter". **Todos os três conferem**: rombo real do Master = R$ 83,2 bilhões (FGC pagou R$ 40,03 bi); fundo norueguês ≈ US$ 390–400 mil por habitante; X = 17,1 milhões de usuários no Brasil = 8,0 % da população (DataReportal). A resposta do convidado ao primeiro foi `[03:17:53]` "Eu não acho que tem que ter campeonato de quem é o mais corrupto ou de qual corrupção foi mais legal." — recusa de comparação, não refutação. O público pagante trouxe o dado; o convidado devolveu o princípio.
5. **As 47 não-respostas formam um padrão, e uma delas é autocontraditória em 90 segundos.** No bloco Cariani: `[03:09:20]` "Não, eu só vi só ele explicando lá." (à pergunta se tinha lido a denúncia) e, no mesmo fôlego, `[03:10:43]` "Eu tava lendo a denúncia hoje do Ministério Público, tem são cinco pessoas citadas, né?" As quatro recusas mais caras são a nominal com custo explícito `[01:10:49]` "Eu não eu não quero falar o nome dessa empresa porque eu sei que se eu falar vai est muito na cara quem são os o o os personagens.", a do influenciador antiabortista `[02:41:22]` "Eu não vou falar quem é e não vou falar qual o projeto social dele, porque eu não quero que ninguém vá zoar ele.", a fiscal `[02:14:36]` "eu não sei nem quanta a gente paga de imposto e nem quero saber" e a **recusa final** do episódio, sobre o boicote à Jovem Pan: `[03:36:51]` "Não posso." / "Eu sei, mas não posso." — ele afirma ter a informação e nega a entrega, sem invocar restrição jurídica, e nenhum dos hosts insiste no ponto.
6. **A audiência não o absolve — e o insulto dominante é epistêmico, não político.** "Rei do senso comum" (28 curtidas), "O convidado é a expressão maior do senso comum" (21), "Que agonia é ouvir alguém nos primeiros estágios do Dunning-Kruger" (16), "esse cara desvia de todos os argumentos do rodrigão entrando em assuntos diferentes" (29). O comentário mais curtido do objeto (72) informa que o autor **desistiu de ouvir**.

### Painel estratégico

| Eixo | Leitura pericial | Risco |
| :--- | :--- | :--- |
| Natureza do objeto | Formação de opinião em bolha de periferia; não é operação coordenada | 🔵 BAIXO |
| Valor probatório da Asa A | Alto: 4.358 falas lidas, 82 blocos, 47 não-respostas, 3 recusas nominais com custo declarado | 🟢 ALTO (positivo) |
| Valor probatório da Asa B | Nulo para cadência: gate **NÃO**; chat ao vivo inexistente; 0 pares Jaccard; 0 TTPs DISARM | 🔴 INAPLICÁVEL |
| Circulação de cifra falsa como conhecimento | Média-alta: "8 a 15 anos" para tráfico, "20 ônibus", "União Química = maior doador", "quem barrou Messias" | 🟡 MÉDIO |
| Disciplina de verificação do próprio canal | Baixa: 1 não-resposta sobre leitura da denúncia e reversão em 90 s; 8 evasivas nomeadas no terço final | 🟡 MÉDIO |
| Exposição legal do convidado | Nenhuma demanda, candidatura ou inquérito localizado (homônimos descartados) | 🔵 BAIXO |
| Instrumento do Observatório | Duas falhas de coleta expostas: `live_chat` replay = 0 mensagens; `parent_id = "root"` em 171/291 comentários | 🟡 MÉDIO |

### Veredito em uma frase

O episódio R208 é a melhor fotografia disponível do **mecanismo pelo qual a derrota eleitoral de 2026 está sendo metabolizada fora das redações**: sem negacionismo de urna, sem teoria de golpe, mas com um aparato de cifras aproximadas, órgãos trocados (STF × TSE, CCJ × Plenário), uma recusa final explícita de informação que ele afirma ter (`[03:36:51]` "Não posso.") e uma ética de "jogo limpo" (`[00:27:33]` "Eu jogo limpo com os meus seguidor, eu não inflamo biruta, eu jogo limpo com os meus seguidores.") que convive com 47 não-respostas — diante de uma audiência que recompensa exatamente a crítica a esse método, e que, quando paga, traz números melhores do que os do convidado.
"""

NARRATIVA["AUDITORIA_CENA"] = """### 2.1 Composição da mesa e o que a transmissão prova

A cena é um estúdio de podcast com três vozes humanas identificáveis e uma quarta voz não rotulada. Os próprios apresentadores se nomeiam na abertura: `[00:00:05]` "Do meu lado, meu brother, meu irmão Roberto Andrade, Filho Borracha, na mesa operando nosso diretor Pedro Henrique." O convidado é chamado pelo apelido ("negão"), e ele mesmo entrega seu rastro comercial: `[01:37:14]` "Eu falei: "Mano, vai lá no YouTube, digita Alessandro Santana oficial."

| Elemento de cena | Evidência no transcript | Leitura pericial |
| :--- | :--- | :--- |
| Formato ao vivo com contador público | `[00:15:20]` "Estamos com 1000 pessoas ao vivo aí." e `[01:39:10]` "Inclusive, a gente tá com quase 2000 pessoas aqui." | A audiometria **dobra dentro da própria gravação**; por isso o replay de chat deveria existir — e não existe (item 2.4) |
| Monetização ativa na transmissão | `[00:27:43]` "Ele manda super chat de 30 conos para dizer que eu tô errado, tá [risadas] ligado?" e `[02:23:30]` "A gente já vai ler o super chat de vocês." | O canal tem fluxo pago de audiência dentro da live; os superchats lidos **não são falas do convidado** (ver Vol. 02 §3, tabela de atribuição) |
| Quarto elemento humano fora de microfone | voz feminina entre `[01:01:46]` "Respeita a mulher, amor." e `[01:02:12]` | Há presença física adicional no estúdio; o ASR não a rotula, portanto **nenhuma atribuição nominal é permitida** |
| Reprodução de vídeo alheio dentro do estúdio | a partir de `[01:01:37]` o ASR passa a transcrever o áudio do vídeo exibido (assédio em transporte público, briga de casal no estúdio) | O transcript **mez duas origens de áudio**; linhas desse trecho não podem ser imputadas a nenhum participante sem revisão audiovisual |
| Leitura de conteúdo escrito do convidado | `[01:00:20]` "Vamos ver o que que o negão escreveu." → `[01:00:54]` "Tenho quase certeza que eu escrevi omissão errada." | O texto é autenticado em voz alta pelo próprio autor, com autocrítica ortográfica — prova de autoria direta |
| Hostilidade vinda do chat, lida em voz alta | `[01:48:21]` "Vai tomar no cu, hein?" / "Me perguntou de mandar você tomar no cu aqui no seu programa." → `[01:48:25]` "Mas essa tu mereceu, velho." | O apresentador devolve agressividade do público ao convidado; o convidado recua: `[01:48:28]` "Lá não vou entrar na briga não" |
| Pane técnica visível | `[02:23:20]`–`[02:23:40]`: "deu um pane", pedido de like e anúncio de leitura de superchats | A transmissão tem quebra técnica no 3º terço; imediatamente depois, a pauta migra para o bloco de tributação — a recuperação é editorial, não técnica |
| Esgotamento físico no fechamento | `[03:39:48]` "Eu vou te falar dando uma desmaiada aqui." e `[03:40:01]` "eu tava tomando energético, eu parei que eu tava passando mal de fome mesmo." | A última hora é conduzida em desconforto declarado; nenhum dos assuntos ali recebidos teve tempo de verificação |
| Publicidade embutida como marca de formato | plug da Ner `[02:58:23]` e plug da Insider `[03:40:13]`, com cupom "três irmãos" e faixas `[03:40:38]`–`[03:40:52]` (R$ 399 / 599 / 799) | O episódio é comercialmente operacional até o último minuto; a entrevista termina **dentro** de um bloco publicitário |
| Coalizão afetiva de encerramento | `[03:41:35]` "Você é meu comunista preferido." | Fechamento do host ao convidado: a relação com a mesa é de aliança pessoal, não de contraditório |
| Censura automática do ASR | `[ __ ]` em centenas de linhas; `[risadas]`, `[limpando a garganta]` como eventos não-verbais | O registro não é literal: termos bloqueados impedem contar **frequência de palavra** como indicador de tensão |

### 2.2 Audit de anti-alucinação: o que NÃO podemos afirmar sobre a cena

Não há no acervo frames do vídeo, áudio separado por locutor, ou planta do estúdio. Portanto este dossiê **não descreve** roupas, expressões faciais, contato visual, ordem de assentos, gestos ou temperatura de estúdio. Tudo o que se afirma sobre presença e dinâmica provém de (i) falas que nomeiam a si mesmas, (ii) vírgulas do ASR (vocativos, `[risadas]`), e (iii) lacunas documentadas. Onde o ASR colide — há linhas com o mesmo segundo (ex.: `[00:15:43]` duas vezes, `[00:58:02]` duas vezes) — a correlação fala↔audiência exige janela de ±2 s e não é usada como prova.

Duas auto-localizações geográficas do convidado convivem sem reconciliação no arquivo: `[00:57:12]` "Cara, o dono da universidade aqui em Araguari, ele tem cinco deputado federal, velho." e `[03:31:58]` "Eu não sou o cara das privatizações, até porque eu tô em São Paulo." Este dossiê **não elege uma das duas** como cidade do convidado; registra a tensão e trata "Araguari" como topônimo dito, não como domicílio provado.

### 2.3 Dinâmica de poder na mesa

A mesa não é simétrica e o transcript registra o motivo: os apresentadores **preparam contraditório** e o convidado **cede o marco**. `[00:57:58]` "Se eu caçar Twitch seu, eu vou achar." → `[00:58:02]` "Posso olhar?" — a checagem é oferecida em voz alta e **nunca executada** dentro da faixa lida. `[02:16:40]` "Ambos estão ganhando cinco, né?" — o host corrige a aritmética do exemplo do convidado. `[01:49:35]` "Fala isso não, mano." — reprovação direta à generalização. `[03:09:46]` "Não, nós estamos em 26." — o host corrige o ano que o convidado usara para situar o caso Cariani. `[02:49:02]`–`[02:49:10]` "Você literalmente tá fazendo o que eu acabei de falar." / "Você está sendo popular agora." — o host devolve a crítica do convidado ao próprio convidado. `[02:37:26]` "Você você inflama quando você faz esse esse esse confronto" — acusação de coautoria da escalada.

A assimetria atinge o máximo em dois momentos opostos: (a) quando a mesa usa a audiência como **testemunha de acusação** (leitura da mensagem hostil do chat seguida de "essa tu mereceu", `[01:48:21]`–`[01:48:25]`); e (b) quando a mesma mesa **desiste de cobrar** o ponto mais caro do episódio — após a recusa de `[03:36:51]`, nenhum host insiste e a pauta migra, no segundo seguinte, para outro superchat. O convidado também recebe proteção conjugal em off: `[03:23:09]` "Falei: "Então demorou, vou ficar mais dois meses"." e, antes, `[01:29:59]` "minha mina fica [ __ ] quando eu falo isso, porque ela fala que isso daí é a morte da democracia" — a única vez no episódio em que uma proposta dele é rebatida dentro de casa e ele relata o rebate sem defendê-la.

### 2.4 Falha de instrumento: o chat ao vivo não existe no acervo

Duas sondagens independentes foram feitas em 02/11/2026: (i) `aquisitor_v2.py --live-chat --analisar` gravou `dados/live/live_chat_xEzcY5yQVnM_stream.jsonl` com **0 bytes**; (ii) extração direta com `extractor_args={"youtube": {"live_chat": ["all"]}}` retornou **0 mensagens** sem erro. Não é falha de parser: é ausência de replay público na data da coleta. A audiência existiu e está medida no arquivo, não no chat: `[00:15:20]` "Estamos com 1000 pessoas ao vivo aí." e, na segunda hora, `[01:39:10]` "Inclusive, a gente tá com quase 2000 pessoas aqui.", além de mensagens pagas lidas e respondidas ao vivo, como em `[03:36:42]` "Zé Figueira, Alessandro, por que a Jovem Pan foi boicotada?".

Consequência metodológica: a sincronização segundo-a-segundo entre fala e chat (Regra 4 do Tier S) é **inaplicável** neste objeto, e a Camada 1 fica descritiva — resultado publicado no Volume 03 como gate `cadencia_valida = false`, não como ausência de rajada. Segunda falha de instrumento, esta do lado dos comentários: o campo `is_reply` está `True` nos 291 registros porque o coletor gravou o sentinela `parent_id = "root"` em 171 deles, o que torna nula a distinção entre comentário raiz e resposta nesta base. As duas falhas são registradas aqui como **achado sobre o nosso método**, e não como característica do objeto.
"""

NARRATIVA["TRIADE_DISCURSO"] = """### (a) O Dito — o que ele afirmou, em suas próprias palavras

O repertório explícito do episódio organiza-se em seis feixes, todos com âncora de timestamp:

| Feixe | Conteúdo afirmado | Âncoras |
| :--- | :--- | :--- |
| **Eleições 2026** | Não houve fraude; houve um "zico" atribuível à decisão de Zanin; PT e PL pediram o adiamento "ambos"; prefeitos do PL devem ser punidos; Nunes "boicotou"; o 1º turno foi limpo | `[00:15:42]`, `[00:16:05]`, `[00:16:10]`, `[00:16:22]`, `[00:17:04]`, `[00:17:52]`, `[00:18:03]`, `[00:18:16]`, `[00:19:39]` |
| **Dinheiro e política** | "o dinheiro manda na política"; doação é investimento "no sapatinho"; teto de R$ 100 de dinheiro público e limite de 10 % da renda para doação privada; "você vê algum trabalhador doando para centrão?" | `[00:23:14]`, `[01:13:22]`, `[01:14:40]`, `[01:30:49]`, `[01:31:26]`, `[01:32:03]`, `[01:34:21]`, `[01:34:32]` |
| **Reforma eleitoral imaginária** | Candidatar-se só acima de 30 anos, com 5 anos de carteira assinada e formação em administração ou direito; votar acima de 22 anos; mudança por cláusula pétrea | `[01:28:43]`, `[01:28:56]`, `[01:29:47]`, `[01:29:53]` |
| **Boicotes** | Contra boicote a anunciantes, por coerência e não por concordância com o alvo; o custo recai sobre o pequeno comerciante; autocrítica do próprio passado | `[00:57:47]`, `[00:58:06]`, `[00:58:22]`, `[01:16:30]`, `[01:52:49]` |
| **Trabalho e imposto** | "Nenhum empresário nesse país paga imposto"; defensor da flexibilização, não da CLT; contra a escala 6×1, mas com o sexto dia pago em dobro e não em banco de horas; CLT virou subemprego; o filho com emprego CLT aos 16 orgulha-o | `[02:10:50]`, `[02:11:35]`, `[02:11:38]`, `[02:11:45]`, `[02:09:48]`, `[02:15:56]`, `[03:38:23]`, `[03:38:51]` |
| **Estado e serviço público** | Estatal tem que dar "lucrão"; Correios como prova prática; "quando a estatal dá prejuízo, você paga e paga calado"; escola pública sabotada e R$ 3.000/mês para dois filhos na particular; privatização como troca de Estado | `[00:49:33]`, `[00:51:03]`, `[00:54:42]`, `[00:54:44]`, `[00:55:01]`, `[03:27:28]`, `[03:32:09]` |

Três asserções merecem registro nominal por serem **testáveis e testadas**: `[01:15:30]` "Não é à toa que aumentaram as denúncias do Ministério do Trabalho, cara." — **confirmado com folga**: o MTE abriu canal em 28/10/2026 e registrou **4.300 denúncias nos 3 primeiros dias** (Folha 01/11/2026); o MPT contabilizou **1.143 em 3 dias = 37 % de todo o ano de 2026** (ConJur 28/10) e **3.396 no ano, +75 %** (Agência Brasil 29/10). `[02:02:05]` "eu vi o Lula dizer assim: "Quem não gosta de política é comandado por quem gosta"." — a formulação é **paráfrase de Platão** (República 347c–d), sem registro de Lula em 2002; ele próprio atenua dois segundos depois, `[02:02:13]` "E essa frase diz que nem é dele, mas ele falou, então [ __ ] tá ligado?" `[03:11:48]` "Só o trraft de drogas ali é 15 de 8 a 15 anos." — **errado**: a Lei 11.343/2006 art. 33 fixa **5 a 15 anos**; "8" é o limiar de regime fechado, não piso de tráfico.

### (b) O Oculto e o Tabu — seis perguntas que ficaram sem resposta

1. **"Por que a Jovem Pan foi boicotada?"** — lida em voz alta de superchat: `[03:36:42]` "Zé Figueira, Alessandro, por que a Jovem Pan foi boicotada?" / "Pode contextualizar essa história?" / "Tentei encontrar, mas não consegui." Resposta: `[03:36:51]` "Não posso." / "Eu sei, mas não posso." É a recusa mais cara do episódio por três razões encadeadas: ele **afirma ter a informação**, **não invoca nenhuma restrição** (jurídica, contratual ou de segurança) e **nenhum host insiste**. O mesmo assunto já havia sido citado por ele como prova, `[00:57:47]` "quando o Sleeping Giants fodeu a Jovem Pan e eu vi gente ser mandado embora." A resposta que ele dá em substituição é um deslocamento de pauta, `[03:37:03]` "As tretas do Twitter para mim hoje em dia elas criam os vídeos fantasiosos do do TikTok e para mim esses vídeos são piores."
2. **Qual empresa demitiu por motivo político** — `[01:10:49]` "Eu não eu não quero falar o nome dessa empresa porque eu sei que se eu falar vai est muito na cara quem são os o o os personagens." Ele alega o fato, recusa a verificação e ainda desqualifica a prova alheia: `[01:08:51]` "Você acha mesmo que o dono de empresa tá gravando vídeo dizendo".
3. **Quem financiou a pressão internacional sobre Flávio Bolsonaro** — `[01:44:46]` "Igual o Marco Rúbio favorece ali pro Flávio ir pros Estados Unidos." é rebatido pelo próprio convidado: `[01:45:53]` "Marco Rúbio não, mano." / `[01:45:55]` "Eu vi um outro nome, não foi o Marco Rúbio," / `[01:45:58]` "foi uma uma influencer lá, uma cantora, não sei pelo que". O nome nunca vem. Verificação externa: **Marco Rubio negou** qualquer ajuda ("Não facilitamos nada", 31/10/2026) e **Milei apoiou** explicitamente Flávio (`[01:45:53]` "e o Milei também favoreceu." está correto).
4. **Quanto ele paga de imposto** — `[02:14:36]` "eu não sei nem quanta a gente paga de imposto e nem quero saber", um minuto depois de sustentar `[02:11:45]` "Quem paga imposto é o pobre que trabalha." A tese é a mais citável do episódio; a autoisenção de conhecimento é o tabu interno, e ele o formula como princípio: `[00:56:20]` "Quero saber nem as contas."
5. **Se as denúncias de demissão eram verdadeiras** — em vez de responder ao fato, desloca para a mecânica: `[01:06:32]` "Assim como viraliza também um monte de gente fingindo que foi mandado embora, tá ligado?" e, na cobrança direta, `[01:07:15]` "Não, que tenha. Eu sou a favor [risadas] de que tenha." Quando o host apresenta o caso concreto (`[01:09:54]` "Ele foi mandado embora do Magalu porque ele fez o L."), ele não discute o caso: discute a cadeia de testemunho, `[01:09:59]` "Isso falaram para ele." / `[01:10:00]` "Hã, não, ele conhece o cara, é amigo do cara." Verificação externa: **nenhum caso Magazine Luiza localizado** na imprensa de 26/10–02/11; e os processos reais existentes são **contra quem incitou a demissão** (Índia Armelau, ACP do MPT-RJ em 27/10 com multa de R$ 5.000/dia; 77ª VT-SP mandando a Meta remover posts em 24 h).
6. **Se tinha lido a denúncia do MP contra Cariani** — `[03:09:18]` "Você chegou a ver a denúncia do Ministério Público?" → `[03:09:20]` "Não, eu só vi só ele explicando lá." E no mesmo bloco, `[03:10:43]` "Eu tava lendo a denúncia hoje do Ministério Público, tem são cinco pessoas citadas, né?" Não é hesitação: é uma negação seguida de afirmação com detalhe. A partir daí ele constrói uma inferência de inocência em cima de dois insumos errados: `[03:10:50]` "E o Ministério Público falou para tirar a sócia da denúncia, que a sócia é inocente." (o MP pediu **absolvição** de Roseli Dorth por insuficiência de provas — não retirada da denúncia) e `[03:11:29]` "O BO o BO dele é um BO de 15 anos começando oito no fechado, assim, no mínimo do mínimo." (faixa legal do tráfico é 5 a 15). Conclusão dele: `[03:12:35]` "é, é isso que para mim faz com que eu ache que ele é inocente."

**Pergunta driblada por terceiros:** ao ser cobrado sobre seu histórico de ataques a feministas, a resposta não vem dele — o host assume a defesa e lê o texto em voz alta (`[01:00:20]` "Vamos ver o que que o negão escreveu."). O texto lido contém `[01:00:53]` "Transformar os homens em representantes da tropa da omissão de soc." e `[01:01:07]` "Cada cachorro que lamba sua caceta, tá ligado?", que ele confirma como autoria própria. Verificação externa: **nenhuma cobertura da controvérsia foi localizada** — as falas sobre "feminismo mainstream" são auto-relato, lastreadas apenas na transcrição local.

### (c) Semiótica e linguagem — só o que o áudio permite ver

Sem frames, a semiótica se restringe ao que a fala denuncia:

* **Registro de classe como credencial.** Ele não argumenta por autoridade técnica e sim por corpo: `[01:04:37]` "porque eu já vi, gordão, pego o transporte público desde que nasci, mano, tá ligado?", `[02:07:07]` "Para eu deixar o jamal 7 horas da manhã na moca, eu tinha que sair de casa 4:30, 15 para 5, velho.", `[01:58:43]` "Eu passei uns 13 anos sem comprar roupa,", `[02:04:15]` "Minhas primeiras lives depois que eu terminei a pista foram dentro da minha perua." O dispositivo é converter trajeto em competência.
* **Vocativo como regulagem de conflito.** "gordão" (ao apresentador) aparece nos momentos de maior atrito: `[01:07:33]` "Twitter paga, paga e paga bem, gordão." e `[02:56:22]` "Tô pensando, tô pensando, Robertinho." — este último na hora final, quando o convidado já está fisicamente esgotado. O vocativo antecede a tese, não a acompanha: assinatura de quem precisa desarmar a mesa antes de divergir dela.
* **Honestidade performática como blindagem.** `[00:27:33]` "Eu jogo limpo com os meus seguidor, eu não inflamo biruta, eu jogo limpo com os meus seguidores."; `[00:27:53]` "eu só vou acreditar quando eu fizer a live da apuração e der que ele ganhou."; `[00:21:03]` "Aposto que ele fica puto de cobrar e os caras não fazer, tá ligado?"; `[01:47:41]` "Ó, se eu falar, se eu falar uma, se eu falar uma merda aqui, a galera do chat aí me ajuda". A cada confissão de limite corresponde uma antecipação de cobrança — o formato vacinado.
* **Gesto comercial como gesto político.** Ao descrever o advogado que distribuía cartão para processar a empresa (`[01:16:07]` "Toma meu cartão aqui, ó.") e o próprio seguro pago na Itália (`[00:37:49]` "É tanto que o que o James me zoou porque eu paguei o seguro lá, paguei dois contos lá no seguro meu e da família lá."), ele troca de vocabulário: o argumento não é estatístico, é orçamento doméstico. É a marca registrada do episódio — e também o ponto onde a checagem profissional mais falha, porque ninguém consegue refutar uma conta de mercado.
* **O corpo como tese antirracista.** `[03:06:48]` "Eu falo: "Mano, você quer, você quer vencer 50% do racismo que possa um dia acontecer com você?" Entra numa academia." — a solução prescrita é estética e individual, e vem imediatamente antes do bloco Cariani, onde ele aplica o mesmo método (aparência/tranquilidade) como prova de inocência alheia: `[03:11:16]` "Eu acho que assim, mano, quem quem tá devendo não fica com a tranquilidade".
* **Metalinguagem do algoritmo.** `[03:17:16]` "fica uma coisa do tipo xadrez de pombo, tá ligado?" e `[03:16:45]` "Eu vou lá não, não curto no ex tem que bloquear, mano." Ele descreve a própria prática de curadoria de bolha com o vocabulário de quem a opera — não de quem a sofre. É o único ponto do episódio em que a mecânica de plataforma é admitida sem apologia.
* **Silêncio como gesto.** A recusa final de `[03:36:51]` é o único momento do episódio em que o convidado encerra um assunto sem oferecer substituto de conteúdo — apenas de pauta. Toda outra não-resposta veio embalada em piada, devolução ao chat ou mudança de tema; esta não. O último gesto disponível na mesa é afetivo e vem do host, dois minutos depois: `[03:41:35]` "Você é meu comunista preferido."
"""

NARRATIVA["PROGNOSTICO"] = """### D+7 (até 07/11/2026) — curto prazo: a cifra se separa do fato

O episódio circula num momento em que a apuração já está homologada, então a única coisa que se disputa é o **folclore do "zico"**. A aposta é que `[00:17:04]` "Teve 35.000 votos depois das 5 horas da tarde." se separe do arredondamento correto (34.393 oficiais do TSE) e passe a operar como número-redondo de bolha, sem fonte, enquanto a atribuição errada (`[00:19:39]` "passou por cima do TSE") se estabilize como narrativa de *ruptura institucional de competência*. Indicadores a monitorar em D+7: (i) recorrência da cifra em comentários e nos cortes do próprio canal; (ii) se algum dos canais de corte do Podcast 3 Irmãos republica o bloco eleitoral isolado, sem o trecho em que ele nega fraude; (iii) se a imprensa reproduz "20 ônibus" como número do caso (as fontes oficiais dão 544 e 75); (iv) se a recusa sobre a Jovem Pan é cobrada em outro programa — o silêncio sobre `[03:36:51]` "Não posso." é o ativo mais volátil deste objeto. No campo jurídico, o cenário provável é **nulo**: nenhum dos participantes tem medida judicial pendente localizada, e não foi achada ação de anulação do 2º turno protocolada ou julgada — ministros do TSE e do STF avaliaram a tese como inviável (G1 26/10, ConJur 26/10, O Globo 26/10).

### D+30 (até 30/11/2026) — médio prazo: a onda trabalhista que ele antecipou e já se confirmou

`[01:15:30]` "Não é à toa que aumentaram as denúncias do Ministério do Trabalho, cara." já saiu do estatuto de previsão para o de **fato verificado**: canal do MTE criado em 28/10 com 4.300 denúncias em 3 dias; MPT com 1.143 em 3 dias (37 % de todo 2026) e +75 % no ano. Três frentes a verificar até 30/11: (a) a **qualidade** dessas denúncias — quantos casos individuais viram ação, e se alguma demissão por "fiz o L" é provada em juízo, o que inverteria o ceticismo dele (`[01:09:28]` "Você acha mesmo que essas empresas vão mandar alguém embora por causa que a pessoa fez o L?") de 🔴 para 🟢; (b) o desdobramento do **impeachment administrativo do prefeito de São Paulo** anunciado por vereadores do Psol em 29/10 — ele tratou Nunes como culpado por boicote (`[00:18:16]` "Eles tentaram, o Ricardo Nunes também boicotou as eleições ali no começo, cara.") sem qualquer decisão judicial que o sustentasse; (c) a **reestruturação da Jovem Pan** (demissões em massa admitidas em 30/10/2026), sobre a qual ele se recusou a falar — se vier explicação de outra fonte, a recusa dele vira indício; se não vier, vira apenas estilo. Se (a) e (c) avançarem, o episódio ganha status de **documento antecipatório**; se não, permanece retrato.

### Horizonte estratégico (pós-pleito 2026 / ciclo até 2028) — o que este objeto ensina

Este não é um dossiê sobre Alessandro Santana; é um dossiê sobre **como o campo conservador de periferia está fechando a eleição sem fechar a conta com as instituições**. Quatro deslocamentos observáveis no transcript e que devem ser rastreados no próximo ciclo:

1. **Negacionismo de urna não pegou; o que pegou é a denúncia de "conduta" (ônibus, fila, frota, prorrogação).** Ele aceita o resultado e procura culpados administrativos: `[00:18:03]` "Esses prefeitos do PL nessas cidades do Brasil, eles têm que ser punidos, cara." É um pós-2022 mais perigoso para a legitimidade eleitoral do que o negacionismo de 2022, porque é **verificável em partes** (houve de fato retenção de frota na Bahia, com ordem do TRE-BA e multa de R$ 1 milhão/hora) e portanto não se desfaz com um desmentido total.
2. **A rejeição ao boicote está sendo formulada pela direita, e não pela esquerda.** `[00:58:22]` "Hoje eu e o Robertinho falando disso aqui, a gente não pode justificar um erro com outro.", `[01:16:30]` "O problema é o pequeno comerciante, é o cara que tem uma padaria e do nada a galera pegou ranço." e a autocrítica `[00:58:06]` "até porque na época eu também pensava diferente" são, hoje, consenso interno do canal dele. Se a onda de demissões por "fiz o L" se provar, esse consenso vira argumento de defesa permanente ("eu avisei") e não de dúvida.
3. **O espaço para uma candidatura de influenciador de periferia está aberto e ele sabe — e recusa por cálculo explícito.** À pressão da audiência (`[02:35:38]` "Por que que você não se candidata?"), a resposta é triplicada e operacional, `[02:35:43]`–`[02:35:50]` "eu não me candidato porque eu faço a [ __ ] do podcast com um monte de político."; mas o padrinho político declarado é o próprio oposto ideológico: `[01:59:17]` "Ele foi o cara que mais me incentivou a eu me candidatar e ele é o cara mais esquerda que eu conheço, tá ligado?" e `[02:00:10]` "Mano, você é o cara de direita mais legal que eu conheço." No encerramento, a mesa consolida a ponte: `[03:41:35]` "Você é meu comunista preferido." A candidatura não está descartada — está **adiada com preço**.
4. **O repertório "gerencial" está sendo importado sem qualquer verificação constitucional.** Sua reforma eleitoral imaginária é o dado mais diagnóstico do episódio: `[01:28:56]` "Só pode se candidatar, tá ligado, quem tem mais de 30 anos, pelo menos 5 anos de carteira assinada, formado em administração ou direito, tá ligado?" e `[01:29:47]` "Já ter para votar, para votar então, filho, acima de 22 anos, entendeu?" — com a reforma feita "como cláusula pétria que fala" (`[01:28:43]`). Isso é **restrição de sufrágio e de elegibilidade**, que no direito brasileiro esbarra no art. 14, § 3º e § 1º, I da CF e nas cláusulas pétreas do art. 60, § 4º, IV. Ninguém na mesa corrige — e a correção de aritmética (`[02:16:40]`) e de ano (`[03:09:46]`) veio, ou seja: a mesa checa números, não direitos.

### Painel de monitoramento

| Item | Onde olhar | Gatilho que muda o veredito |
| :--- | :--- | :--- |
| Difusão da cifra "35.000" | comentários, cortes, outros canais | Se aparecer com o valor oficial (34.393) em material dele, subir para 🟢 |
| Denúncias MTE/MPT pós-eleição | boletins MTE/MPT, TST e imprensa | Conversão de denúncias em ações individuais rebaixa seu ceticismo de 🔴 para 🟡 |
| Caso Magalu / demissões por "fiz o L" | imprensa + justiça do trabalho | Confirmação de 1 caso real inverte a descrença dele de 🔴 para 🟢 |
| Explicação da recusa sobre a Jovem Pan | outros programas, cortes, processos trabalhistas da JP | Qualquer versão pública dele reclassifica `[03:36:51]` como estratégia, não como estilo |
| Ação sobre o 2º turno | pauta do TSE e do STF | Qualquer protocolo muda o D+7 |
| Recuperação do chat ao vivo | YouTube (pode aparecer dias depois) | Se `live_chat` voltar, reabrir Camada 1 e Regra 4 |
| Candidatura 2028 do convidado | TSE/divulgaCand e registros de convenção | Candidatura real eleva o objeto de "retrato" a "ator" |
| Desfecho Cariani (R207) | Band, TJ-SP, alegações finais defensivas | Reavaliar §6/V10 do dossiê R207 e a inferência de inocência dele (`[03:12:35]`) |
"""

NARRATIVA["CRONOLOGIA_VERBATIM"] = """
### 3.1 Nota de metodo desta cronologia

Esta secao nao e um resumo: e o registro integral das falas mapeadas, na ordem em que aparecem no arquivo ASR, com o segundo de cada uma. Tres regras foram aplicadas:

* **Coleta mecanica.** Cada linha abaixo foi colhida dos mapas primarios do transcript por parser, nao por reescrita. O texto entre aspas e o texto do arquivo, com gagueiras, truncamentos e os bloqueios automaticos do ASR preservados.
* **Reancoragem temporal.** Todo trecho foi recasado contra o transcript antes de entrar: o segundo exibido e aquele em que a cobertura do texto e maxima na janela do verificador de citacoes do linter (limiar 0,90). **8 linhas foram descartadas** por nao atingirem o limiar na vizinhanca do timestamp do mapa; a lista integral esta em tmp_probe/r208_descartadas.txt.
* **Aspas.** Aspas internas do ASR foram convertidas para aspa simples tipografica para que cada celula seja lida como uma citacao unica; nenhum outro caractere foi alterado.

Volume colhido: **420 falas verbatim**, **189 cifras alegadas**, **204 pontos de atrito**, **109 nao-respostas e evasivas**, **143 trechos de narrativa em primeira pessoa** -- 1065 registros com timestamp conferido, cobrindo **76 blocos tematicos**.


### 3.2 Mapa de blocos tematicos (82 blocos, por tempo de arquivo)

| Bloco | Início | Fim | Tema declarado no mapa | Falas colhidas |
| :--- | :--- | :--- | :--- | :--- |
| `B01` | 00:00:00 | 00:01:00 | Abertura da mesa (Rodrigo, Roberto/Borracha, diretor Pedro Henrique) e a provocação virou nesse podcast comuni | 2 |
| `B02` | 00:01:01 | 00:03:22 | Quem pode ser conversado: comunistas aceitáveis, o professor de história Humberto Matos e a feminista de verda | 4 |
| `B03` | 00:03:23 | 00:05:23 | Pauta humana acima de esquerda/direita; comunistas que se dizem humanistas (Sheinbaum/Shambell, Flávio Dino, J | 4 |
| `B04` | 00:05:24 | 00:09:34 | Assimetria patrão × empregado, corrupção do sindicato por dentro, o judeu Faria rabino da sucata e o playboy c | 7 |
| `B05` | 00:09:35 | 00:11:34 | Lucro como raiz da escravidão; poder que vinha de Deus vs. poder que vem do dinheiro; o centrão como parasita  | 4 |
| `B06` | 00:11:35 | 00:14:44 | O Brasil nunca vai virar Venezuela: latrina do mundo + centrão + o Brasil usado como exemplo/experimento lá fo | 7 |
| `B07` | 00:14:45 | 00:15:30 | Peditório de like/inscrição, explicação do algoritmo do YouTube e a marca de 1000 pessoas ao vivo | 2 |
| `B08` | 00:15:31 | 00:19:18 | Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, | 8 |
| `B09` | 00:19:19 | 00:21:38 | Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  | 5 |
| `B10` | 00:21:39 | 00:24:04 | Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  | 5 |
| `B11` | 00:24:05 | 00:27:25 | Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master | 8 |
| `B12` | 00:27:26 | 00:30:24 | Autoexposição na apuração (só acredito quando acabar) e o roteiro que o convidado cobrava de Flávio: ir ao STF | 5 |
| `B13` | 00:30:25 | 00:33:40 | Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl | 10 |
| `B14` | 00:33:41 | 00:36:06 | Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp | 4 |
| `B15` | 00:36:07 | 00:39:30 | A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 | 6 |
| `B16` | 00:39:31 | 00:42:50 | Protestos na Europa: confusão Roma/Madrid; a primeira geração que não sai da casa dos pais antes dos 30; imigr | 4 |
| `B17` | 00:42:51 | 00:46:46 | A Itália é dos italianos: subemprego nativo, estrangeiros só como donos de negócio, paralelo com a 25 de Março | 5 |
| `B18` | 00:46:47 | 00:49:32 | Parêntese pessoal: o técnico venezuelano do ar-condicionado do estúdio, Chaves era bom / Maduro ficou ruim, sa | 6 |
| `B19` | 00:49:33 | 00:51:09 | Tese empresa estatal tem que dar lucrão: divergência com Tamir, renda universal, transporte chinês que dá prej | 4 |
| `B20` | 00:51:10 | 00:53:45 | Correios vividos na prática (shape, sucata, frete que vira de R$ 10 para R$ 30), nomeação política, corrupção  | 6 |
| `B21` | 00:53:46 | 00:55:04 | Sabesp e a privada hidra que vaza: quando a estatal dá prejuízo, você paga e paga calado | 3 |
| `B22` | 00:55:05 | 00:57:34 | R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto | 8 |
| `B23` | 00:57:35 | 01:00:21 | Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U | 9 |
| `B24` | 01:00:22 | 01:01:36 | Leitura em voz alta do próprio post do convidado sobre feminismo mainstream, omissão de socorro e cada cachorr | 5 |
| `B25` | 01:01:37 | 01:03:36 | Reprodução do vídeo do transporte coletivo: assédio negado, briga do casal no estúdio, chama o guardinha, aume | 1 |
| `B26` | 01:03:37 | 01:06:31 | Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  | 9 |
| `B27` | 01:06:32 | 01:09:01 | Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa | 7 |
| `B28` | 01:09:02 | 01:09:59 | Demissão por fazer o L: 40% de multa como custo, ceticismo do convidado e o caso concreto trazido pelos hosts  | 4 |
| `B29` | 01:10:00 | 01:12:36 | Demissão é cara no Brasil: o gerente decide quem sai e a meritocracia morre | 2 |
| `B30` | 01:12:38 | 01:15:29 | Doação de empresário a político é investimento feito no sapatinho, não filantropia | 3 |
| `B31` | 01:15:30 | 01:16:28 | Denúncias no Ministério do Trabalho vão explodir: advogado distribuindo cartão para processar a empresa | 2 |
| `B32` | 01:16:30 | 01:19:20 | Contra os boicotes: o pequeno comerciante, o pedinte profissional, o ateu de internet e a doação prometida no  | 1 |
| `B33` | 01:19:21 | 01:21:21 | Rede social como teatro/GTA; regra do canal não se fala de política e a seletividade da justiça sobre perfis f | 2 |
| `B34` | 01:21:25 | 01:24:26 | acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood: aposta no modelo  | 2 |
| `B35` | 01:24:28 | 01:27:50 | A pergunta-recorrente do canal: país onde tudo é uma joia (celular, PS5, tênis), moradia digna e custo de saúd | 3 |
| `B36` | 01:27:51 | 01:30:10 | Eu voltei amando muito mais o meu país + reforma eleitoral estilo ditador do Brasil por um dia | 1 |
| `B37` | 01:30:13 | 01:35:07 | o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação | 5 |
| `B38` | 01:35:07 | 01:36:22 | Analogia do condomínio: dinheiro público pagando o material de campanha dos candidatos a síndico | 1 |
| `B39` | 01:36:23 | 01:39:53 | Máquina de audiência nas lives: TikTok/Instagram/YouTube, o feirante sem YouTube e o robô do TikTok | 2 |
| `B40` | 01:39:57 | 01:43:54 | Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata | 2 |
| `B41` | 01:43:55 | 01:48:20 | Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente | 4 |
| `B42` | 01:48:21 | 01:48:49 | Mensagem agressiva do chat lida em voz alta no estúdio e a reação (essa tu mereceu) | 0 |
| `B43` | 01:48:53 | 01:50:54 | Venezuela: atas da eleição, êxodo venezuelano × êxodo brasileiro e as intervenções dos EUA no mundo | 2 |
| `B44` | 01:51:05 | 01:52:57 | Brasil como paraíso (série na Netflix cujo nome ninguém lembra): sem furacão, sem terremoto | 1 |
| `B45` | 01:52:49 | 02:01:05 | Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho | 3 |
| `B46` | 02:01:09 | 02:04:37 | Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  | 2 |
| `B47` | 02:04:38 | 02:07:32 | eu só vim descobrir que eu era de direita com Caio Coopolo + o custo físico da rotina na sucata | 2 |
| `B48` | 02:07:37 | 02:10:48 | Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas | 2 |
| `B49` | 02:10:50 | 02:13:12 | CLT × flexibilização e imposto: Nenhum empresário nesse país paga imposto / Eles repassam imposto; pobre e cla | 2 |
| `B50` | 02:13:20 | 02:14:59 | Empreender sem reserva (não tinha R$ 1 guardado) e a gestão financeira da Cleide via pro-labore | 0 |
| `B51` | 02:15:02 | 02:19:56 | CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio | 1 |
| `B52` | 02:20:07 | 02:21:15 | Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus | 10 |
| `B53` | 02:21:15 | 02:23:20 | Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto | 8 |
| `B54` | 02:23:20 | 02:23:40 | Intervalo técnico: pane no PC (deu um pane), pedido de like e anúncio de leitura de superchats | 0 |
| `B55` | 02:23:40 | 02:25:16 | Tarifa zero / passe livre: você paga dobrado e ataque à pauta da esquerda | 5 |
| `B56` | 02:25:16 | 02:28:13 | Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia | 4 |
| `B57` | 02:28:13 | 02:30:13 | Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano | 7 |
| `B58` | 02:30:13 | 02:32:03 | Cansaço físico do povo (Sé, da Luz) e o país partido em metades que se acusam de fascismo/elite/PT | 7 |
| `B59` | 02:32:03 | 02:33:36 | Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | 5 |
| `B60` | 02:33:36 | 02:35:43 | Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | 10 |
| `B61` | 02:35:43 | 02:37:00 | Por que não se candidata + mandamento individualize a sua raiva (o coxinha na padaria) | 4 |
| `B62` | 02:37:00 | 02:39:50 | Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | 4 |
| `B63` | 02:39:50 | 02:44:29 | Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | 6 |
| `B64` | 02:44:29 | 02:46:25 | Alegoria da senzala × casa grande: judiciário, funcionalismo, políticos e o cantinho que pinga menos | 5 |
| `B65` | 02:46:25 | 02:52:43 | Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | 14 |
| `B66` | 02:52:43 | 02:57:45 | Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | 17 |
| `B67` | 02:57:45 | 02:59:09 | Break cômico (depilação) + bloco publicitário lido pelo host (Ner) + pelo depois dos 40 | 0 |
| `B68` | 02:59:09 | 03:01:27 | Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL | 7 |
| `B69` | 03:01:27 | 03:04:20 | A televisão é culpada: telepolicial, racismo mediático, prisma presídio × terminal Parque Dom Pedro | 6 |
| `B70` | 03:04:20 | 03:08:13 | Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão | 8 |
| `B71` | 03:08:13 | 03:13:07 | CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | 25 |
| `B72` | 03:13:07 | 03:14:50 | Superchat Zé Figueira sobre cortar relações; doutrina do eu viro a página e acabou e a bolha do meteoro | 4 |
| `B73` | 03:14:50 | 03:17:24 | Algoritmo: estudo de inglês, racismo nos EUA, bloqueio de perfis no X, xadrez de pombo e a tese de que o brasi | 7 |
| `B74` | 03:17:24 | 03:20:29 | Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | 10 |
| `B75` | 03:20:29 | 03:23:53 | Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide | 10 |
| `B76` | 03:23:53 | 03:26:16 | Live do debate da Globo no domingo, superchat do Negro João, exemplo do carro batizado e novos membros do cana | 4 |
| `B77` | 03:26:16 | 03:30:06 | Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | 6 |
| `B78` | 03:30:06 | 03:36:11 | Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | 23 |
| `B79` | 03:36:11 | 03:37:03 | Intervalo de fome (me bateu uma broca) + RECUSA: por que a Jovem Pan foi boicotada? → Não posso | 0 |
| `B80` | 03:37:03 | 03:39:43 | TikTok fantasioso, pedido de Alexandre Frota, MPT caçando borboletas/retaliação por voto e o CLT do filho Caik | 6 |
| `B81` | 03:39:43 | 03:41:26 | Água × fome, Pedrão e bloco publicitário lido pelo host (Insider Black Friday, cupom 3 Irmãos, faixas R$ 399/5 | 1 |
| `B82` | 03:41:26 | 03:43:06 | ENCERRAMENTO: convite para voltar amanhã, treino de Jiu-Jitsu (Gil/Carlão), você é meu comunista preferido e t | 0 |


### 3.3 Cronologia verbatim -- primeiro terco [00:00:00] a [01:09:59]

152 falas, em ordem de arquivo.

| Timestamp | Contexto no arquivo | Fala verbatim (ASR) |
| :--- | :--- | :--- |
| 00:00:05 | `B01` Abertura da mesa (Rodrigo, Roberto/Borracha, diretor Pedro Henrique) e a provocação virou nesse podcast comuni | “Do meu lado, meu brother, meu irmão Roberto Andrade, Filho Borracha, na mesa operando nosso diretor Pedro Henrique” |
| 00:00:56 | `B01` Abertura da mesa (Rodrigo, Roberto/Borracha, diretor Pedro Henrique) e a provocação virou nesse podcast comuni | “Virou. nesse podcast comunista aqui” |
| 00:01:19 | `B02` Quem pode ser conversado: comunistas aceitáveis, o professor de história Humberto Matos e a feminista de verda | “Não é um termo que te livra de ser louco ou não” |
| 00:02:17 | `B02` Quem pode ser conversado: comunistas aceitáveis, o professor de história Humberto Matos e a feminista de verda | “Eu sempre falo pra galera assim, falo: ‘Mano, não adianta tu ficar só do seu lado, do rio” |
| 00:03:06 | `B02` Quem pode ser conversado: comunistas aceitáveis, o professor de história Humberto Matos e a feminista de verda | “Daquela que faz e eh passeata, daquela que Eu não quero aquela que faz comercial de shampoo” |
| 00:03:23 | `B02` Quem pode ser conversado: comunistas aceitáveis, o professor de história Humberto Matos e a feminista de verda | “A maioria das coisas que a Carol falava, eu falava assim: ‘Mas Carol, isso daí não é pauta humana?” |
| 00:03:53 | `B03` Pauta humana acima de esquerda/direita; comunistas que se dizem humanistas (Sheinbaum/Shambell, Flávio Dino, J | “Sabia que tem muito comunista hoje que se define como humanista?” |
| 00:03:58 | `B03` Pauta humana acima de esquerda/direita; comunistas que se dizem humanistas (Sheinbaum/Shambell, Flávio Dino, J | “Ah, a Shambell, que é a presidente do do México, né?” |
| 00:04:38 | `B03` Pauta humana acima de esquerda/direita; comunistas que se dizem humanistas (Sheinbaum/Shambell, Flávio Dino, J | “Como é que você é um cara de direito e você é defensor de sindicato?” |
| 00:05:03 | `B03` Pauta humana acima de esquerda/direita; comunistas que se dizem humanistas (Sheinbaum/Shambell, Flávio Dino, J | “Tudo é muito extremo, mas o cara tem mais poder porque ele tem o poder de te mandar embora, velho” |
| 00:06:09 | `B04` Assimetria patrão × empregado, corrupção do sindicato por dentro, o judeu Faria rabino da sucata e o playboy c | “Ou será que é porque o patrão que não quer que aquela galera se junte, ele vai fazer de tudo para que implante filhas da [ __ ] ali dentro para aquela galera não conseguir nunca se unir” |
| 00:06:38 | `B04` Assimetria patrão × empregado, corrupção do sindicato por dentro, o judeu Faria rabino da sucata e o playboy c | “Não tá errado você ter lucro” |
| 00:06:38 | `B04` Assimetria patrão × empregado, corrupção do sindicato por dentro, o judeu Faria rabino da sucata e o playboy c | “Isso eu aprendi que o judeu faria” |
| 00:07:09 | `B04` Assimetria patrão × empregado, corrupção do sindicato por dentro, o judeu Faria rabino da sucata e o playboy c | “Ele era da sucata e ele ensinou, ele me ensinou a fazer negócio” |
| 00:07:59 | `B04` Assimetria patrão × empregado, corrupção do sindicato por dentro, o judeu Faria rabino da sucata e o playboy c | “Eu corrompo o sindicato” |
| 00:08:15 | `B04` Assimetria patrão × empregado, corrupção do sindicato por dentro, o judeu Faria rabino da sucata e o playboy c | “Tá cheio de playboy lá no lá no centro de São Paulo que usa o boné novinho do do MST, mas nunca entrou numa invasão, não faz ideia de como é uma invasão” |
| 00:08:32 | `B04` Assimetria patrão × empregado, corrupção do sindicato por dentro, o judeu Faria rabino da sucata e o playboy c | “O sindicato tem que convencer as pessoas a fazer parte dele” |
| 00:09:58 | `B05` Lucro como raiz da escravidão; poder que vinha de Deus vs. poder que vem do dinheiro; o centrão como parasita  | “A escravidão nasce disso” |
| 00:11:12 | `B05` Lucro como raiz da escravidão; poder que vinha de Deus vs. poder que vem do dinheiro; o centrão como parasita  | “Quem tem o dom da palavra é o senhor da razão” |
| 00:11:21 | `B05` Lucro como raiz da escravidão; poder que vinha de Deus vs. poder que vem do dinheiro; o centrão como parasita  | “Sim. E a gente sabe, e aqui no Brasil, mais do que tudo, que você tem a esquerda, você tem a direita, você tem quem realmente manda no processo, que é o centrão” |
| 00:11:33 | `B05` Lucro como raiz da escravidão; poder que vinha de Deus vs. poder que vem do dinheiro; o centrão como parasita  | “O centrão ele é o parasita que não deixa o hospedeiro morrer, tá ligado?” |
| 00:11:44 | `B06` O Brasil nunca vai virar Venezuela: latrina do mundo + centrão + o Brasil usado como exemplo/experimento lá fo | “Eu tô na internet desde 2006, acho que desde 2006, vamos dizer assim, que é quando a comunicação começa a aumentar” |
| 00:12:02 | `B06` O Brasil nunca vai virar Venezuela: latrina do mundo + centrão + o Brasil usado como exemplo/experimento lá fo | “O Brasil nunca vai virar Venezuela” |
| 00:12:06 | `B06` O Brasil nunca vai virar Venezuela: latrina do mundo + centrão + o Brasil usado como exemplo/experimento lá fo | “O planeta vem cagar aqui, os Estados Unidos cagam aqui, a China caga aqui, a Europa caga aqui, todo mundo caga aqui, a Rússia caga aqui” |
| 00:12:19 | `B06` O Brasil nunca vai virar Venezuela: latrina do mundo + centrão + o Brasil usado como exemplo/experimento lá fo | “O centrão ele é o hospedeiro que não vai deixar a gente morrer, mano” |
| 00:13:17 | `B06` O Brasil nunca vai virar Venezuela: latrina do mundo + centrão + o Brasil usado como exemplo/experimento lá fo | “Alexandre Moraes, ele fez uma coisa que aí se todo mundo fala que ah, os juristas aqui estão falando que ele passou do cam baá em outro país podia ser que aquilo seria tipo um absurdo dos absurdos, correto?” |
| 00:13:54 | `B06` O Brasil nunca vai virar Venezuela: latrina do mundo + centrão + o Brasil usado como exemplo/experimento lá fo | “Bras democracia, ele é conhecido como defensor da democracia” |
| 00:14:31 | `B06` O Brasil nunca vai virar Venezuela: latrina do mundo + centrão + o Brasil usado como exemplo/experimento lá fo | “Eles precisam buscar mantimentos aqui” |
| 00:15:20 | `B07` Peditório de like/inscrição, explicação do algoritmo do YouTube e a marca de 1000 pessoas ao vivo | “Estamos com 1000 pessoas ao vivo aí” |
| 00:15:31 | `B07` Peditório de like/inscrição, explicação do algoritmo do YouTube e a marca de 1000 pessoas ao vivo | “Mas para dar continuidade, [risadas] para dar continuidade na conversa, tu acha que foi foi golpe que aconteceu nas eleições 2026?” |
| 00:15:42 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, | “Não pode falar que teve fraude nas urnas” |
| 00:15:49 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, | “O Brasil é uma democracia puljante e as nossas união de dar inveja em qualquer país do mundo” |
| 00:16:10 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, | “eu acho que o que zicou, mano, o que zicou na verdade foi a decisão do do Zanin, mano” |
| 00:17:04 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, | “Teve 35.000 votos depois das 5 horas da tarde” |
| 00:17:52 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, | “Em Salvador, se eu não me engano, foram 20 ônibus que que não saíram” |
| 00:18:03 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, | “Esses prefeitos do PL nessas cidades do Brasil, eles têm que ser punidos, cara” |
| 00:18:10 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, | “O, ó, o aconteceu em Salvador, a gente tem imagem, cara, de carro fechando rua para ônibus não sair, pra galera ir votar” |
| 00:19:19 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, | “Na minha opinião, o erro foi o ministro Zanin ter colocado essas 2 horas para todo o Brasil e ter colocado isso depois das 5, porque, mano, você você sabe, você vai votar, mano, o cara tá ali, ó, 5 4 3 2 1, Acabou, acabou, acabou” |
| 00:19:39 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  | “E até a ordem, isso assim, quem tá quem o até a ordem chegar do STF, ele passou por cima do TSE, entendeu?” |
| 00:19:55 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  | “Isso é um argumento de pânico moral, porque o Zanin foi indicado pelo Lula, foi advogado do Lula” |
| 00:20:06 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  | “Na minha opinião, na minha opinião, mano, o ministro que ele entra no STF, mano, ele esquece quem colocou ele lá, mano” |
| 00:20:26 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  | “Tem uns ali que deve, tem uns ali que deve paga” |
| 00:21:26 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  | “Tipo assim, você tá literalmente e eh indicando o cara que pode te tirar, mano” |
| 00:21:47 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  | “Os caras passaram 8 anos falando mal do STF, 8 anos prometendo impeachman” |
| 00:22:29 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  | “Muito pelo contrário, no nosso no nosso regime, o presidente ele não apita muito se os caras não quiser” |
| 00:23:14 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  | “Você vê algum trabalhador doando para centrão?” |
| 00:23:43 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  | “Lula fez tudo que ele queria fazer” |
| 00:23:43 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  | “Tudo que Lula pensou em fazer, Lula conseguiu” |
| 00:24:44 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master | “Quando você conversa com um cara de esquerda, ele quase pinta o Lula como de direita” |
| 00:24:57 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master | “Não conseguiu indicar o Messias pro STF” |
| 00:25:02 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master | “Mas essa indicação do Messias pro STF, uma senadora veio aqui, explicou pra gente que isso aí foi o Senado mostrando força pro STF, que se eles quiserem eles têm força tanto para barrar como se fosse preciso” |
| 00:25:56 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master | “Ó, a gente não quer que as investigações do Banco Master avancem” |
| 00:26:11 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master | “Se juntou, barrou o Messias, o Alcol Columb sentou na investigação do Banco Master e não seguiu” |
| 00:26:29 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master | “Até cara de esquerda torceu o nariz pro fato dele indicar o advogado que ele prometeu que não faria” |
| 00:26:58 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master | “Gustavo Ger falou isso aqui nessa mesa” |
| 00:27:12 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master | “Flávio. Din Flávio Dini e qualquer um outro desses que fica aí falando, eu sou isso aqui é aquele comunista da chopei também, né?” |
| 00:27:33 | `B12` Autoexposição na apuração (só acredito quando acabar) e o roteiro que o convidado cobrava de Flávio: ir ao STF | “Eu jogo limpo com os meus seguidor, eu não inflamo biruta, eu jogo limpo com os meus seguidores” |
| 00:27:43 | `B12` Autoexposição na apuração (só acredito quando acabar) e o roteiro que o convidado cobrava de Flávio: ir ao STF | “Ele manda super chat de 30 conos para dizer que eu tô errado, tá [risadas] ligado?” |
| 00:28:29 | `B12` Autoexposição na apuração (só acredito quando acabar) e o roteiro que o convidado cobrava de Flávio: ir ao STF | “Ele terminou as eleições, o TSE disse que ele levou que ele pegue o carro dele e vá direto no STF e apazigue com quem faltou apaziguar” |
| 00:29:27 | `B12` Autoexposição na apuração (só acredito quando acabar) e o roteiro que o convidado cobrava de Flávio: ir ao STF | “A meritocracia que eu não acredito que ela aconteceria seria o Tarcísio, que eu sempre falei que o Tarcísio ele era tudo que o sistema sempre quis” |
| 00:29:42 | `B12` Autoexposição na apuração (só acredito quando acabar) e o roteiro que o convidado cobrava de Flávio: ir ao STF | “Ele é o o bonitinho que vai na Globo, que vai na Record, que se a CNN chamar, ele vai” |
| 00:30:58 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl | “Ele perderia, ele perderia mais feio porque o Jair tem um ranço, ele, ele tem uma, uma base de de gente que gosta dele muito grande, mas a de ranço é muito maior” |
| 00:31:10 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl | “o Flávio deu uma deu uma volta nisso porque o Sou Jair moderado, eu sou Jair vacinado, entendeu?” |
| 00:31:50 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl | “A Globo só falava do Lula” |
| 00:31:53 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl | “A Globo não falava do Lula em 2022” |
| 00:32:06 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl | “Eu até brincava que eu falava assim, mano, no PT não tem tanto, não tem tanto assessor como tem na Globo, velho” |
| 00:32:33 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl | “Para mim ele tirou o voto do Renan, do Caiado e do Zema, né?” |
| 00:32:46 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl | “Ah, não, o Zema já era, vou de Bolsonaro mesmo” |
| 00:33:06 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl | “Mas eu acho, eu sempre falava isso, ainda falava assim, ó, que no outro dia ele tinha que ir na Globo, 8 horas da manhã bater na porta da Globo, perguntar quanto custa essa bunda” |
| 00:33:30 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl | “tem conversas do do Vorcaro com o pessoal da Globo” |
| 00:33:34 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl | “mas ali é a série B” |
| 00:34:07 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp | “Eu eu sozinho, eu sozinho consumo R$ 70 de feira toda semana” |
| 00:34:29 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp | “Não tá vendo o filho o dia inteiro, porque o moleque das duas uma, ou tem que ficar sozinho em casa, que aí a receita para dar merda, ou ele tem que ficar numa escola lá de tempo integral, que nada mais é do que um um depósito de criança, porque a escola de tempo integral não é do jeito que deveria ser, entendeu?” |
| 00:35:08 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp | “A periferia da Itália é a Vila Mariana” |
| 00:35:49 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp | “Eu queria, eu, eu sempre falo que a gente vive como os chineses, mas sem as benesses de ser chinês” |
| 00:36:26 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 | “Você ia comprar hoje por R$ 8 uma cartela de ovo com 30 ovos lá” |
| 00:36:41 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 | “Lá os caras tá ganhando R$ 5.000 de salário mínimo” |
| 00:37:49 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 | “É tanto que o que o James me zoou porque eu paguei o seguro lá, paguei dois contos lá no seguro meu e da família lá” |
| 00:38:27 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 | “É isso que é o louco, porque é isso que você, tipo assim, tem a frase, né, que o James me falou logo que eu cheguei na Itália, se quem converte não se diverte” |
| 00:38:59 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 | “Como assim mercado de turista?” |
| 00:38:59 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 | “É, mano, no centro de Roma tem os mercado de turista” |
| 00:40:47 | `B16` Protestos na Europa: confusão Roma/Madrid; a primeira geração que não sai da casa dos pais antes dos 30; imigr | “O é a primeira geração que parece que não vai conseguir sair da casa dos pais antes do do antes dos 30” |
| 00:41:41 | `B16` Protestos na Europa: confusão Roma/Madrid; a primeira geração que não sai da casa dos pais antes dos 30; imigr | “O problema é os benefícios social que a gente dá pros políticos e pro para e pro os Bolsa Família de Milionário” |
| 00:42:00 | `B16` Protestos na Europa: confusão Roma/Madrid; a primeira geração que não sai da casa dos pais antes dos 30; imigr | “A galera que tá fugindo com a miséria, eles são a representação daquele barco que tem lá no Vaticano, que eu fiz até o vídeo sobre o um barco de bronze enorme, uma que um que um refugiado fez, tá ligado?” |
| 00:42:15 | `B16` Protestos na Europa: confusão Roma/Madrid; a primeira geração que não sai da casa dos pais antes dos 30; imigr | “Quando você vê o retrato, por exemplo, da galera que que entra pela Itália ou que entrou esses dias pela Espanha, dá dá a impressão que é uma espécie de invasão, porque é tudo é tudo jovem, tá ligado?” |
| 00:43:19 | `B17` A Itália é dos italianos: subemprego nativo, estrangeiros só como donos de negócio, paralelo com a 25 de Março | “Mano, vou, você acha que é da hora viajar pra Itália, tal, morar na Itália?” |
| 00:43:36 | `B17` A Itália é dos italianos: subemprego nativo, estrangeiros só como donos de negócio, paralelo com a 25 de Março | “O cara que tava buscando coisa dentro do do do lixo era italiano” |
| 00:44:31 | `B17` A Itália é dos italianos: subemprego nativo, estrangeiros só como donos de negócio, paralelo com a 25 de Março | “Eu te falo o seguinte, é é igual você vai lá na 25 lá em São Paulo” |
| 00:45:20 | `B17` A Itália é dos italianos: subemprego nativo, estrangeiros só como donos de negócio, paralelo com a 25 de Março | “Cara, a gente tava com um cara lá no Paraguai lá e falou: ‘Mano, já bombardearam meu meu apartamento lá na Jordânia quatro vezes” |
| 00:46:06 | `B17` A Itália é dos italianos: subemprego nativo, estrangeiros só como donos de negócio, paralelo com a 25 de Março | “Eu lembro que deu deu um [ __ ] bo lá na na na Venezuela com com Maduro lá que, mano, todo mundo fez um êxodo de lá para cá” |
| 00:47:12 | `B18` Parêntese pessoal: o técnico venezuelano do ar-condicionado do estúdio, Chaves era bom / Maduro ficou ruim, sa | “falou: ‘Cara, não é bom, mas quando tava bom lá na Venezuela, esse trampo que eu faço aqui hoje no Brasil, eu comprava uma casa todo ano na Venezuela” |
| 00:47:35 | `B18` Parêntese pessoal: o técnico venezuelano do ar-condicionado do estúdio, Chaves era bom / Maduro ficou ruim, sa | “Ele falou: ‘Cara, Chaves era bom” |
| 00:47:44 | `B18` Parêntese pessoal: o técnico venezuelano do ar-condicionado do estúdio, Chaves era bom / Maduro ficou ruim, sa | “Só que aí você vai ver, tipo, ele não vê ele, esse venezuelano que saiu de lá, ele não consegue enxergar a interferência norte-americana no país dele” |
| 00:47:58 | `B18` Parêntese pessoal: o técnico venezuelano do ar-condicionado do estúdio, Chaves era bom / Maduro ficou ruim, sa | “Os Estados Unidos proibiu a Venezuela de negociar os barris de petróleo dela, que era a única coisa que a Venezuela tinha” |
| 00:48:50 | `B18` Parêntese pessoal: o técnico venezuelano do ar-condicionado do estúdio, Chaves era bom / Maduro ficou ruim, sa | “Eles falam que é igual a doença holandesa, os caras não diversificaram, porque o certo era diversificar” |
| 00:49:33 | `B18` Parêntese pessoal: o técnico venezuelano do ar-condicionado do estúdio, Chaves era bom / Maduro ficou ruim, sa | “Por exemplo, vamos supor que a uma coisa que eu sempre que eu sempre falei até quando eu fiz o podcast com o Tamir, ele não concorda comigo, que eu sempre falei assim, ó, empresa estatal, ela tem que dar lucro e não é lucrinho, é lucrão” |
| 00:50:01 | `B19` Tese empresa estatal tem que dar lucrão: divergência com Tamir, renda universal, transporte chinês que dá prej | “Eu sou a favor, eu sou a favor da renda universal” |
| 00:50:05 | `B19` Tese empresa estatal tem que dar lucrão: divergência com Tamir, renda universal, transporte chinês que dá prej | “O transporte público da China é um dos mais eficientes do mundo, dá prejuízo, [ __ ]” |
| 00:50:36 | `B19` Tese empresa estatal tem que dar lucrão: divergência com Tamir, renda universal, transporte chinês que dá prej | “Me explica essa [ __ ] que eu não consigo entender” |
| 00:51:03 | `B19` Tese empresa estatal tem que dar lucrão: divergência com Tamir, renda universal, transporte chinês que dá prej | “O Mercado Livre ganhou na cagada que são os correios” |
| 00:51:15 | `B20` Correios vividos na prática (shape, sucata, frete que vira de R$ 10 para R$ 30), nomeação política, corrupção  | “Eu vendi a shape do dia pra noite começou do nada” |
| 00:51:28 | `B20` Correios vividos na prática (shape, sucata, frete que vira de R$ 10 para R$ 30), nomeação política, corrupção  | “E eu também sei o que é fazer uma um uma venda e sei lá, dar R$ 10 daqui no no mesmo estado que eu e do dia paraa noite vira 30” |
| 00:51:49 | `B20` Correios vividos na prática (shape, sucata, frete que vira de R$ 10 para R$ 30), nomeação política, corrupção  | “Bota, fica aquela [ __ ] que é aqui no Brasil que aí você colocar alguém para para comandar os correios o cara é um [ __ ] de um idiota, mas ele é amigo de alguém do partido porque o partido vai compor com não sei quem e vai fazer não sei o que lá” |
| 00:52:14 | `B20` Correios vividos na prática (shape, sucata, frete que vira de R$ 10 para R$ 30), nomeação política, corrupção  | “Ele ele é muito pior do que o cara que te bota uma arma e rouba o teu celular, porque ele não tá roubando um, ele tá roubando uma nação inteira” |
| 00:52:24 | `B20` Correios vividos na prática (shape, sucata, frete que vira de R$ 10 para R$ 30), nomeação política, corrupção  . Q100 | “Aqui o apartamento dele aparece com uma porrada de dinheiro e daqui a pouco o cara vira ministro” |
| 00:53:02 | `B20` Correios vividos na prática (shape, sucata, frete que vira de R$ 10 para R$ 30), nomeação política, corrupção  . Q101 | “Você é estorquido, pagando duas vezes” |
| 00:54:42 | `B21` Sabesp e a privada hidra que vaza: quando a estatal dá prejuízo, você paga e paga calado . Q102 | “Porque quando a [ __ ] de uma estatal dá prejuízo, você paga” |
| 00:54:44 | `B21` Sabesp e a privada hidra que vaza: quando a estatal dá prejuízo, você paga e paga calado . Q102 | “Você paga e paga calado” |
| 00:55:01 | `B21` Sabesp e a privada hidra que vaza: quando a estatal dá prejuízo, você paga e paga calado . Q103 | “Porque você eu eu os meus dois filhos hoje estudam em escola particular, mas eu queria que eles estivessem estudando no público, porque eu pago hoje R$ 3.000 para que meus dois filhos tenham a educação que eu tive no público” |
| 00:55:16 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . Q104 | “[ __ ] mano, eu estudei nos anos 80” |
| 00:55:31 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . Q105 | “Eu não fiz faculdade porque eu não quis” |
| 00:55:40 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . Q106 | “E hoje eu tenho que pagar os R$ 3.000 pro R 1.500 pro Jamal, R” |
| 00:55:42 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . Q106 | “para Alana e o dinheiro que eu pago de imposto nas escolas que os meus filhos não tão” |
| 00:56:00 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . Q107 | “Aí eu já não posso falar nada porque quem cuida do dinheiro é a Cleid” |
| 00:56:46 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . Q108 | “cara. Sabotaram, sabotaram a educação brasileira, sabotaram a saúde brasileira” |
| 00:57:12 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . Q109 | “Cara, o dono da universidade aqui em Araguari, ele tem cinco deputado federal, velho” |
| 00:57:26 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . Q110 | “Esses caras faz lei para ele, para favorecer a educação dele, para ele prestar serviço pro estado, para ele ganhar dinheiro de prú e a outra vai sucateando, car” |
| 00:57:47 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Q111 | “Porque a [ __ ] do petista tava achando lindo quando os caras tava tentando boicotar meu canal, quando o Sleeping Giants fodeu a Jovem Pan e eu vi gente ser mandado embora” |
| 00:58:06 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Q112 | “cois. CR, eu tenho crítica do Sleeping Giants aqui, ó, no podcast, inclusive, até porque na época eu também pensava diferente, mas eu eu já falei, eu já [ __ ] não concordo” |
| 00:58:22 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Q113 | “Hoje eu e o Robertinho falando disso aqui, a gente não pode justificar um erro com outro” |
| 00:58:37 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Q114 | “Eu, olha o Twitter dele antes, olha falando das feministas” |
| 00:59:09 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Q115 | “Inclusive eu faço questão de ficar sentando cara de direita e cara de esquerda para conversar e às vezes a gente apanha para [ __ ] nisso daí” |
| 00:59:33 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Q116 | “Hoje é sexta, foi domingo” |
| 00:59:35 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Q117 | “A galera tava tava tava coagindo o Uber falando que ia dar pouca estrela” |
| 01:00:05 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Q118 | “A minha tava na minha casa, minha tia bolsonarista que faz unha, não sei o quê, tentando [ __ ] o negócio da própria família” |
| 01:00:22 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Q119 | “Essa foi a maior vitória do do feminismo mainstream, aquele estilo Kfra” |
| 01:00:45 | `B24` Leitura em voz alta do próprio post do convidado sobre feminismo mainstream, omissão de socorro e cada cachorr . Q120 | “Você já viu Carolin Sardar fazendo comercial de shampoo, como fazendo comercial de sabonete Lux” |
| 01:00:53 | `B24` Leitura em voz alta do próprio post do convidado sobre feminismo mainstream, omissão de socorro e cada cachorr . Q121 | “Transformar os homens em representantes da tropa da omissão de soc” |
| 01:00:54 | `B24` Leitura em voz alta do próprio post do convidado sobre feminismo mainstream, omissão de socorro e cada cachorr . Q121 | “Tenho quase certeza que eu escrevi omissão errada” |
| 01:01:07 | `B24` Leitura em voz alta do próprio post do convidado sobre feminismo mainstream, omissão de socorro e cada cachorr . Q122 | “Cada cachorro que lamba sua caceta, tá ligado?” |
| 01:01:11 | `B24` Leitura em voz alta do próprio post do convidado sobre feminismo mainstream, omissão de socorro e cada cachorr . Q123 | “Por causa dessas [ __ ] de de gente que fica assim, homens não prestam para nada, a gente precisa homens tem que extinguir os homens da humanidade” |
| 01:02:27 | `B25` Reprodução do vídeo do transporte coletivo: assédio negado, briga do casal no estúdio, chama o guardinha, aume . Q124 | “A gente é mulher, a gente tem que catar e se reunir para isso acabar, mano.` *” |
| 01:03:46 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Q125 | “tá ligado, que esse cara aí, mano, ele teria tomado um pau aí dentro” |
| 01:04:01 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Q126 | “Na hora que ele levantou a voz, mano, um já tinha picado o rodo e três que nem sabia o que tava acontecendo, ia bater junto” |
| 01:04:11 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Q127 | “E tá mudando por causa de gente chata” |
| 01:04:20 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Q128 | “Porque birutice nessa [ __ ] de internet dá dinheiro, principalmente no Twitter” |
| 01:04:37 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Q129 | “Mas a questão para mim é porque os outros homens não fizeram nada, porque eu já vi, gordão, pego o transporte público desde que nasci, mano, tá ligado?” |
| 01:05:37 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Q130 | “eu sou uma voz única” |
| 01:05:47 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Q131 | “Aí é o rodo de um soco e pronto” |
| 01:06:00 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Q132 | “Se [ __ ] aí, se [ __ ] aí, porque daqui a pouco eu vou abrir a [ __ ] de um vídeo com uma feminista mainstream entrevistando um monte de mulheres e fazendo a seguinte pergunta: para que que os homens prestam?” |
| 01:06:32 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Q133 | “Assim como viraliza também um monte de gente fingindo que foi mandado embora, tá ligado?” |
| 01:06:53 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Q134 | “Então tá lá a pessoa, olha gente, o meu marido, ele foi mandado embora porque ele fez o L e agora ele tá aí tomando Novalgina e água para ver se passa dor de cabeça dele” |
| 01:07:12 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Q135 | “Acho que nessa semana teve várias denúncias no Ministério do Trabalho” |
| 01:07:33 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Q136 | “Twitter paga, paga e paga bem, gordão” |
| 01:08:08 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Q137 | “Mano, ó, seguinte, você não, o Paulo Bins falou assim, ó:” |
| 01:08:25 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Q138 | “Faça igual eu, [ __ ] Eu não compro baianas” |
| 01:08:32 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Q139 | “Ou seja, faça calado, mas faça” |
| 01:08:51 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Q140 | “Você acha mesmo que o dono de empresa tá gravando vídeo dizendo: ‘Eu mandei fulano belrano embora criando prova contra si mesmo, conhecendo a a legislação brasileira do jeito que ela é” |
| 01:09:07 | `B28` Demissão por fazer o L: 40% de multa como custo, ceticismo do convidado e o caso concreto trazido pelos hosts  . Q141 | “Quanto custa para você mandar embora alguém sem ser por justa causa?” |
| 01:09:10 | `B28` Demissão por fazer o L: 40% de multa como custo, ceticismo do convidado e o caso concreto trazido pelos hosts  . Q141 | “40% de multa” |
| 01:09:32 | `B28` Demissão por fazer o L: 40% de multa como custo, ceticismo do convidado e o caso concreto trazido pelos hosts  . Q142 | “Não, quer dizer, eu conversei, na verdade, na verdade, essa semana a gente conversou com um cara, o o Milo tava aqui, [ __ ] um amigo dele do físico turismo foi mandado embora do Magalu por conta disso” |
| 01:09:54 | `B28` Demissão por fazer o L: 40% de multa como custo, ceticismo do convidado e o caso concreto trazido pelos hosts  . Q143 | “Ele foi mandado embora do Magalu porque ele fez o L” |

### 3.4 Cronologia verbatim -- segundo terco [01:10:00] a [02:19:56]

45 falas, em ordem de arquivo.

| Timestamp | Contexto no arquivo | Fala verbatim (ASR) |
| :--- | :--- | :--- |
| 01:11:31 | `B29` Demissão é cara no Brasil: o gerente decide quem sai e a meritocracia morre | “Porque a empresa ela não tá vendo se você é petista, você é bolsonarista, ela tá vendo o seu número” |
| 01:12:07 | `B29` Demissão é cara no Brasil: o gerente decide quem sai e a meritocracia morre | “porque o cara, porque a meritocracia morre no momento em que você entra numa empresa onde o patrão não conhece mais os funcionários, porque ele contratou um gerente” |
| 01:13:22 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia | “Se tu entrar num num supermercado, você e o pacote de arroz são iguais” |
| 01:14:40 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia | “Mas um cara que agora com as suas palavras, um cara que investe 300.000 na campanha de um Nicolas, que investe 1 milhão na campanha de um Tarcísio, ele tá cagando pros 40% da rescisão do funcionário” |
| 01:15:30 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia | “Não é à toa que aumentaram as denúncias do Ministério do Trabalho, cara” |
| 01:16:12 | `B31` Denúncias no Ministério do Trabalho vão explodir: advogado distribuindo cartão para processar a empresa | “Que o que não vai faltar é gente criando prova contra si mesmo” |
| 01:16:30 | `B31` Denúncias no Ministério do Trabalho vão explodir: advogado distribuindo cartão para processar a empresa | “O problema é o pequeno comerciante, é o cara que tem uma padaria e do nada a galera pegou ranço” |
| 01:18:49 | `B32` Contra os boicotes: o pequeno comerciante, o pedinte profissional, o ateu de internet e a doação prometida no  | “E daqui a pouco vai tá lá, que nem o outro fez lá no no no Rio Grande do Sul falando que vai doar 1 milhão e quando foi ver, cadê” |
| 01:19:39 | `B33` Rede social como teatro/GTA; regra do canal não se fala de política e a seletividade da justiça sobre perfis f | “A regra é: não se fala de política lá” |
| 01:21:13 | `B33` Rede social como teatro/GTA; regra do canal não se fala de política e a seletividade da justiça sobre perfis f | “O problema é que a justiça normalmente quando cata a desgraça do perfil que tá fazendo um monte de coisa errada, ela só faz quando é conveniente para ela” |
| 01:21:50 | `B34` acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood: aposta no modelo  | “Super a favor da gente acabar com essa [ __ ] de YouTube, Instagram, acabar com essa merda, acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood, acaba com essas merdas tudo” |
| 01:24:00 | `B34` acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood: aposta no modelo  | “Algumas coisas que vocês hoje chamam de liberdade de expressão, nós vamos cortar, tá ligado?” |
| 01:24:43 | `B35` A pergunta-recorrente do canal: país onde tudo é uma joia (celular, PS5, tênis), moradia digna e custo de saúd | “E o celular fosse só a [ __ ] de um celular, porque eu fui pra Itália e vi isso lá o no Brasil, o celular é uma joia” |
| 01:26:17 | `B35` A pergunta-recorrente do canal: país onde tudo é uma joia (celular, PS5, tênis), moradia digna e custo de saúd | “Se você tivesse, se você tivesse saúde, [ __ ] eu fiquei doente, não preciso pagar R$ 100 do do do médico no doutor, consulta, não preciso pagar R$ 300 do meu dos exames de sangue que ele pediu, 400 pau foi embora só aí, ó” |
| 01:27:51 | `B35` A pergunta-recorrente do canal: país onde tudo é uma joia (celular, PS5, tênis), moradia digna e custo de saúd | “Muita gente fala assim: ‘Ah, eu fui para, eu, eu eu fui pra Europa e voltei com raiva do Brasil, porque lá é assim, assim, assado.’ Eu voltei amando muito mais o meu país, velho” |
| 01:28:56 | `B36` Eu voltei amando muito mais o meu país + reforma eleitoral estilo ditador do Brasil por um dia | “Só pode se candidatar, tá ligado, quem tem mais de 30 anos, pelo menos 5 anos de carteira assinada, formado em administração ou direito, tá ligado?” |
| 01:30:49 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação | “Quem tá ferrando o Brasil não é o o deputado tal, não é o senador tal, é o dinheiro que ele tá prestando o serviço, [ __ ]” |
| 01:31:26 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação | “O Lula, a maior doação dele é R$ 500.000, que o mesmo cara que doou pro Lula, doou pro Fláio Bolsonaro” |
| 01:32:03 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação | “Se você pegar as doação, as doação do do Jair, as doação do Tarcísio, maior doador dos cara foi o cunhado do Vorcaro, velho” |
| 01:32:57 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação | “E para mim o cara deveria pagar o negócio do bolso dele, velho” |
| 01:34:32 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação | “Agora você pode doar até 10, você pode doar até 10% do que você ganha” |
| 01:35:52 | `B38` Analogia do condomínio: dinheiro público pagando o material de campanha dos candidatos a síndico | “E aí parte desse dinheiro do condomínio vai ser pro cara fazer material de campanha para ele pedir a eh voto em você” |
| 01:37:14 | `B39` Máquina de audiência nas lives: TikTok/Instagram/YouTube, o feirante sem YouTube e o robô do TikTok | “Eu falei: ‘Mano, vai lá no YouTube, digita Alessandro Santana oficial” |
| 01:39:21 | `B39` Máquina de audiência nas lives: TikTok/Instagram/YouTube, o feirante sem YouTube e o robô do TikTok | “Se falar YouTube, ele derruba” |
| 01:40:10 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata | “Aí teve umas denúncias aí de Rock Breed mandando grana pelo cara do G4” |
| 01:42:01 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata | “Eu só sei que qualquer coisinha que acontecia com a China, a o preço descia, porque é o maior comprador” |
| 01:44:59 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente | “Ele publicou e depois apagou” |
| 01:46:37 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente | “O Trump vai reconhecer o Lula como presidente para ele fazer negócio com Lula” |
| 01:47:21 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente | “Você tem uma CIA acompanhando tudo que tá acontecendo, serviço de inteligência, então não precisa, não precisa ser o Trump, é só alguém de lá de dentro ter olhado alguém influente, falado assim: ‘Mano, você é louco” |
| 01:48:21 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente | “Me perguntou de mandar você tomar no cu aqui no seu programa” |
| 01:49:06 | `B43` Venezuela: atas da eleição, êxodo venezuelano × êxodo brasileiro e as intervenções dos EUA no mundo | “Então assim, eu entrei acreditar num cara que viu e um cara que não viu nada, que não foi lá, que só tá falando: ‘Ah, roubou, roubou, não sei o quê, foi golpe do Maduro, eu prefiro acreditar no no cara que foi lá e viu, porra” |
| 01:50:54 | `B43` Venezuela: atas da eleição, êxodo venezuelano × êxodo brasileiro e as intervenções dos EUA no mundo | “Tá fazendo na América, em vários países da América, [ __ ] E aqui na América é muito mais barato você infiltrar num país, você interferir nas eleições do país do que você fazer guerra” |
| 01:51:41 | `B44` Brasil como paraíso (série na Netflix cujo nome ninguém lembra): sem furacão, sem terremoto | “[ __ ] tem uma série na Netflix que, tipo assim, as pessoas estão no paraíso, mas o paraíso é comandado por demônios, tá ligado?” |
| 01:53:01 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho | “Coisa número um, quando eu trabalhava na sucata e ninguém sabia quem eu era, tinha lá há 15 anos atrás, eu tinha lá meus 1000 e tantos inscritos e eles eram um grupo fechado ali do pessoal de skate, tá ligado?” |
| 01:57:25 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho | “Leva. Mano, ele me deu cinco sacolas de roupa” |
| 01:58:16 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho | “O, aí um dia eu falei: ‘Puta, eu vou fazer um mini ramp de concreto do nada assim, fazer um mini ramp de concreto.’ Foi a virada de chave porque minhas lives começam com o meu mini ramp” |
| 02:01:46 | `B46` Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  | “A Cle não aparecia, mas a Cle era uma espécie de lombarde meu” |
| 02:02:05 | `B46` Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  | “Porque uma vez eu vi um em 2000, um pouco antes de 2002, não lembro se em 2002 ou um pouco antes, eu vi o Lula dizer assim: ‘Quem não gosta de política é comandado por quem gosta” |
| 02:04:40 | `B47` eu só vim descobrir que eu era de direita com Caio Coopolo + o custo físico da rotina na sucata | “Na moral, mano, eu só vim descobrir que eu era de direita, mano, no dia que eu conversei com o Caio Coopolo uma vez, velho” |
| 02:05:22 | `B47` eu só vim descobrir que eu era de direita com Caio Coopolo + o custo físico da rotina na sucata | “não casa com com, por exemplo, eu eu defendi muito o fim da escala 6 por um, tá ligado?” |
| 02:08:16 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas | “Só que no McDonald's eu nunca folguei de sábado” |
| 02:09:48 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas | “Não, eu falei: ‘Não, pode trabalhar, mas paga a [ __ ] do sexto dia dobrado.” |
| 02:11:35 | `B49` CLT × flexibilização e imposto: Nenhum empresário nesse país paga imposto / Eles repassam imposto; pobre e cla | “Nenhum empresário nesse país paga imposto” |
| 02:11:45 | `B49` CLT × flexibilização e imposto: Nenhum empresário nesse país paga imposto / Eles repassam imposto; pobre e cla | “Quem paga imposto é o pobre que trabalha” |
| 02:15:56 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio | “O que eu percebo é o seguinte, o problema não é tanto a CLT, o problema é que hoje ter CLT virou quase uma coisa de subemprego, porque a maioria das pessoas hoje não querem trabalhar ali o o com aquele negócio fechadinho, com pouca grana, porque a grana não tá valendo nada” |

### 3.5 Cronologia verbatim -- terceiro terco [02:20:07] a [03:43:06]

223 falas, em ordem de arquivo.

| Timestamp | Contexto no arquivo | Fala verbatim (ASR) |
| :--- | :--- | :--- |
| 02:20:13 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus | “Na vila que você demora 2 horas para chegar, você ainda paga um pouco mais barato” |
| 02:20:17 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus | “Você vai pagar uns 1000 conto, mas is” |
| 02:20:19 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus | “mais uns 300 de condomínio” |
| 02:20:23 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus | “4 horas perdida de dia” |
| 02:20:28 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus | “Hoje eu trabalho a 100 m do meu estúdio, mano” |
| 02:20:34 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus | “A minha filha não sabe direito o que é pegar ônibus” |
| 02:20:36 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus | “O Jamal sabe o que é sair de casa 4:30 da manhã” |
| 02:20:44 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus | “A Lana não faz ideia do que que é pegar um trem lotado, do que é ela ir sentada no chão e eu tá segurando 20 pessoas para não espremer ela” |
| 02:20:56 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus | “A gente até zoa que eu falo que a escola da Alana é uma escola bilíngua e sem ser bilínguo, né?” |
| 02:21:16 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus | “O imposto sobre consumo, mano” |
| 02:21:19 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto | “Imposto sobre consumo, velho, é a lei assinada lápis, velho” |
| 02:21:45 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto | “Vamos acabar com o imposto da comida” |
| 02:21:47 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto | “Comida não tem que ter imposto” |
| 02:21:50 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto | “Eu aprendi isso na Itália, velho” |
| 02:22:37 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto | “Não, mas tipo assim, ó, só para contribuir mais, por exemplo, eu acho o MEI maravilhoso, maravilhoso” |
| 02:22:40 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto | “A gente tinha que aumentar o teto do MEI” |
| 02:22:47 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto | “O cara do meio ali, que pode agora ter dois funcionários, que paga R$ 50, R$ 60 por mês, é um imposto, cara” |
| 02:22:59 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto | “Eu acho que qualquer um que tira 10 conos já não devia pagar imposto, velho” |
| 02:23:49 | `B55` Tarifa zero / passe livre: você paga dobrado e ataque à pauta da esquerda | “não, não existe tarifa zero” |
| 02:23:49 | `B55` Tarifa zero / passe livre: você paga dobrado e ataque à pauta da esquerda | “Esse é o problema do pessoal de esquerda” |
| 02:23:54 | `B55` Tarifa zero / passe livre: você paga dobrado e ataque à pauta da esquerda | “O que a população tem que entender é que ela paga dobrado, porque teve” |
| 02:24:31 | `B55` Tarifa zero / passe livre: você paga dobrado e ataque à pauta da esquerda | “Quando você entra na caralha do buzão e passa o seu bilhete único, você está pagando novamente” |
| 02:24:53 | `B55` Tarifa zero / passe livre: você paga dobrado e ataque à pauta da esquerda | “É isso que acontece hoje” |
| 02:25:54 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia | “Negão, bem pr [ __ ] No Brasil eles criaram agora um siteonde você assina o site para receber a canetinha em casa” |
| 02:26:30 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia | “Então assim, o mundo inteiro consumindo essa [ __ ] da semaglutida, da teepatida, pagando royalty para um país que descobriu essa merda” |
| 02:27:06 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia | “Patente do país” |
| 02:27:11 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia | “Tem certeza?” |
| 02:28:18 | `B57` Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano | “Porque aqui nós somos a latrina do mundo, filho” |
| 02:28:25 | `B57` Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano | “aqui pra gente virar o que virou a Venezuela ali, porque a Venezuela trilionária com o petróleo dela” |
| 02:28:41 | `B57` Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano | “A terceira maior do mundo em aviação executiva maior” |
| 02:29:15 | `B57` Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano | “O problema é que nós tá entregando as riqueza” |
| 02:29:16 | `B57` Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano | “Não é questão de imposto que tem que movimentar não, [ __ ] A gente já tem petróleo para [ __ ] A gente já tem terras raras para [ __ ] A gente já tem minério de ferro para [ __ ] A gente já tem terra boa para [ __ ] A gente tem tudo aqui, bicho” |
| 02:29:34 | `B57` Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano | “A gente tem 500 e tantos parasitas” |
| 02:29:41 | `B57` Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano | “A gente tem que começar a ser dono das nossas coisas” |
| 02:30:23 | `B58` Cansaço físico do povo (Sé, da Luz) e o país partido em metades que se acusam de fascismo/elite/PT | “Eu sei o que é olhar para as pessoas numa numa numa numa estação da sé lotada” |
| 02:30:39 | `B58` Cansaço físico do povo (Sé, da Luz) e o país partido em metades que se acusam de fascismo/elite/PT | “Porque metade do país olha e fala assim: ‘O problema do país é o PT” |
| 02:31:02 | `B58` Cansaço físico do povo (Sé, da Luz) e o país partido em metades que se acusam de fascismo/elite/PT | “A outra metade do país tá dizendo: ‘O problema são os fascistas” |
| 02:31:10 | `B58` Cansaço físico do povo (Sé, da Luz) e o país partido em metades que se acusam de fascismo/elite/PT | “Aqui no conforto do ar condicionado com a foto do Capitão América de bigode ali do outro lado, entendeu?” |
| 02:31:34 | `B58` Cansaço físico do povo (Sé, da Luz) e o país partido em metades que se acusam de fascismo/elite/PT | “Aí daqui a pouco vem um outro e fala assim: ‘Não, vamos.’ Ó, vem um cara que daqui a pouco virou ministro dizendo assim que já foi prefeito da maior cidade do Brasil e ele diz assim, ó: ‘Não, porque eu acho que é certo boicotar as empresas aí eu acho que é certo.” |
| 02:31:51 | `B58` Cansaço físico do povo (Sé, da Luz) e o país partido em metades que se acusam de fascismo/elite/PT | “Aí agora você tem deputado do lado de cá falando: ‘Não, é isso aí não, não tem que contratar petista não” |
| 02:32:01 | `B58` Cansaço físico do povo (Sé, da Luz) e o país partido em metades que se acusam de fascismo/elite/PT | “O militante nem vota” |
| 02:32:13 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “Eu pego o comprovando da votação ali no carro, meu” |
| 02:32:22 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “rapaz. As as abstenções caíram para [ __ ] Geral foi votada” |
| 02:32:46 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “Vocês de esquerda puxaram a capivara dos caras de esquerda que não for votar” |
| 02:33:06 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “Mas esse pessoal tá tudo com o comercial do Itaú garantido, né?” |
| 02:33:36 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “eu não chamo bolsonarista de fascista, apesar que tem bolsonarista que é fascista mesmo, que tem ideias fascistas mesmo” |
| 02:33:55 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “Ô, só tem um problema” |
| 02:33:59 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “todas, todos os estados estão azul e vermelho” |
| 02:34:09 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “2018 eu falei isso” |
| 02:34:09 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “2022 eu falei isso e falei agora em 2026” |
| 02:34:26 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “O mapa está todo azul e vermelho” |
| 02:34:30 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “Dalmata é como se fosse um dalmata azul e vermelho” |
| 02:34:58 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “Sabe, eu acho que o cara que vai lá na Paulista e leva um míssil, fala assim: ‘Trump, bombardeia o Brasil” |
| 02:35:10 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “Teve cara que hoje é é político eleito de de esquerda que falou que o Flávio Bolsonaro tá ia sair um vídeo dele com duas menor” |
| 02:35:36 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “E esse vídeo não existe” |
| 02:35:43 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “eu não me candidato porque eu faço a [ __ ] do podcast com um monte de político” |
| 02:35:46 | `B61` Por que não se candidata + mandamento individualize a sua raiva (o coxinha na padaria) | “Eu não me candidato porque eu sei as pessoas com que eu vou trombar lá” |
| 02:36:11 | `B61` Por que não se candidata + mandamento individualize a sua raiva (o coxinha na padaria) | “Eu falo: ‘Indualize a sua raiva.” |
| 02:36:44 | `B61` Por que não se candidata + mandamento individualize a sua raiva (o coxinha na padaria) | “Porque amanhã a única coisa que eu quero é entrar no seu restaurante e ser bem recebido” |
| 02:37:00 | `B61` Por que não se candidata + mandamento individualize a sua raiva (o coxinha na padaria) | “Foi a desgraça do militante que ficou ensuflando todo mundo a ficar chamando o outro disso, o outro daquilo” |
| 02:37:35 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | “Mas é o que eu tava falando, o Biruto às vezes para ele fazer uma merda, ele só precisa de um empurrãozinho, tá ligado?” |
| 02:37:52 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | “virou no caminhão e falou assim: ‘Tem que petralhar, tem que metralhar essa petralhada” |
| 02:38:27 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | “Se uma pessoa deixou de falar com você por causa de coisa política e tal, sem você ter ido lá fazer nenhuma merda para ela, isso é um livramento” |
| 02:39:50 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | “Eu não quero, eu eu não gosto de falar o nome das pessoas que tão que tem projeto social” |
| 02:41:22 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “Eu não vou falar quem é e não vou falar qual o projeto social dele, porque eu não quero que ninguém vá zoar ele” |
| 02:41:26 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “Mas os meus seguidores vão saber de quem eu tô falando, porque eles me ajudaram” |
| 02:42:51 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “O cara é antihorário, mas ele tem um projeto [ __ ] que nada tem a ver com a antihorarice dele, nada tem a ver com o espectro político dele” |
| 02:43:40 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “Ele tá tentando comprar a casa” |
| 02:44:03 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “Eu, Alessandro, respeito muito ele” |
| 02:44:29 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “Porque nós todos somos escravos da mesma cenzala” |
| 02:44:39 | `B64` Alegoria da senzala × casa grande: judiciário, funcionalismo, políticos e o cantinho que pinga menos | “É que alguns tm um cantinho melhor da cenzala para dormir que pinga menos quando chove, tá ligado?” |
| 02:44:48 | `B64` Alegoria da senzala × casa grande: judiciário, funcionalismo, políticos e o cantinho que pinga menos | “Quem mora na Casa Grande são pessoal do judiciário, pessoal do funcionalismo público” |
| 02:45:26 | `B64` Alegoria da senzala × casa grande: judiciário, funcionalismo, políticos e o cantinho que pinga menos | “Quem tá lá em cima, quem tá vivendo na casa grande, os políticos e o judiciário” |
| 02:46:02 | `B64` Alegoria da senzala × casa grande: judiciário, funcionalismo, políticos e o cantinho que pinga menos | “Ele acha que faz parte porque o filho dele tá brincando com o filho do do do senhor de engenho” |
| 02:46:25 | `B64` Alegoria da senzala × casa grande: judiciário, funcionalismo, políticos e o cantinho que pinga menos | “Eu sempre falo também, mano, que não se elege mais no Brasil quem é populista” |
| 02:46:32 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Se elege quem é popular” |
| 02:46:32 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Você tem que ser bom em falar bem de você e ser melhor ainda em falar mal do outro, sem dar uma proposta” |
| 02:47:38 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Leonardo Grandini” |
| 02:47:42 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Acabou de se eleger na na nas mesmas no na pauta, no mesmo estilo do Pavanato” |
| 02:48:12 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “As propostas do Pavanato é acabar com banheiro, é é tirar a mulher trânsito do esporte” |
| 02:48:21 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “essas propostas elas são populares” |
| 02:49:02 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Você tá fazendo isso agora.)” |
| 02:49:20 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Esse é o problema das pessoas. (após” |
| 02:50:26 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Eu aposto com você que vai ser o podcast com menos audiência” |
| 02:50:57 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Não, o debate tem audiência porque o povo gosta do ob” |
| 02:51:01 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “O povo gosta do obaoba” |
| 02:51:34 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Tem o episódio do, tem o episódio do Elias que tem view para [ __ ] e tem o episódio do senador Jordi do Rio de Janeiro que ninguém quis ver” |
| 02:52:14 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Cláudio Dantas veio aqui e não é minha bolha” |
| 02:52:23 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “O Cláudio Dantas veio aqui falou: ‘Ó, o Lula é ladrão, eu tenho comprovante aqui da da cozinha do Lula, eu tive isso aqui” |
| 02:53:16 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “A maioria das pessoas desse país sobrevive com R$ 3.000 e muitas vezes esses 3.000 é renda familiar, o que é mais difícil ainda” |
| 02:54:05 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “E R$ 3.000 é literalmente dois salários mínimos” |
| 02:54:32 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “mas olha, olha o Brasil dos últimos 100 anos” |
| 02:54:33 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “O Brasil melhorou” |
| 02:54:38 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “quem ganha mais de R$ 20.000 hoje no Brasil quer que se [ __ ] quem é o presidente da República” |
| 02:55:01 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “É por essas e outras que não é rico que sai daqui, tá ligado?” |
| 02:55:10 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “Ele se fodeu trabalhando um, 2, 3 anos para juntar o dinheiro do coyote ou para ir paraa Europa ter algum dinheiro para passar uns se meses” |
| 02:56:10 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “Porque o cara que ganha até cinco e desistiu do Brasil, ele, ó, ele pagou o coiote, se fodeu e entrou ali, ó” |
| 02:56:17 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “Ele tá fugindo agora do Ice, ó” |
| 02:56:26 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “Não sei porque eu consigo ir, eu consigo pagar o meu aluguel da minha casa de R$ 5.000, eu consigo pagar o meu carrinho de R$ 200.000, porque o cara que ganha 30 conos, nada é dele, você tá ligado, né?” |
| 02:56:39 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “No Brasil é tudo do banco” |
| 02:56:47 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “Até o seu liquidificador você alugou, tá ligado?” |
| 02:57:04 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “Pegava o buzão para ir até Guianas” |
| 02:57:22 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “2 horas de rolê, ida e volta” |
| 02:57:25 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “A Cleid demorava quase três, porque eu e o Jamal é o seguinte, filho” |
| 02:57:36 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “Foi minha vida melhorar só um pouquinho para eu morar a 100 m do meu estúdio” |
| 02:57:40 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  | “Bum, eu já tô vivendo outro Brasil” |
| 03:00:04 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL | “Eu já fiz debate onde os dois não estavam tretando e eu tava olhando ali, tinha 100 pessoas” |
| 03:00:09 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL | “Os caras começou a tretar, deu 500, entendeu?” |
| 03:00:23 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL | “Elias Jabur e Christian Lobauer” |
| 03:00:26 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL | “liberalzaço da direita do Partido Novo” |
| 03:00:30 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL | “Não tem uma treta no debate” |
| 03:01:04 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL | “Assim, esses dias a gente fez um também com a pessoa do PSOL, um cara do PL, foi chato para [ __ ] ninguém deu moral assim e era e era tipo um esfregando carteira de trabalho na cara do outro” |
| 03:01:27 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL | “Mas sabe o que eu acho, eu acho que a televisão tem uma boa culpa nisso daí, sabia?” |
| 03:01:33 | `B69` A televisão é culpada: telepolicial, racismo mediático, prisma presídio × terminal Parque Dom Pedro | “A televisão é culpada para [ __ ] velho” |
| 03:01:37 | `B69` A televisão é culpada: telepolicial, racismo mediático, prisma presídio × terminal Parque Dom Pedro | “Boa parte do racismo que eu acho que tem no Brasil, mano, eu boto total na conta do desses programas de de crime, morte, o [ __ ] aí, mano” |
| 03:02:17 | `B69` A televisão é culpada: telepolicial, racismo mediático, prisma presídio × terminal Parque Dom Pedro | “entendeu? Mas nós somos um país missigenados com maioria negra e de quem se declara negro” |
| 03:02:33 | `B69` A televisão é culpada: telepolicial, racismo mediático, prisma presídio × terminal Parque Dom Pedro | “Ela olhou pra Cleid e disse assim: ‘Não, mãe, a senhora não é negra” |
| 03:02:59 | `B69` A televisão é culpada: telepolicial, racismo mediático, prisma presídio × terminal Parque Dom Pedro | “Falei: ‘Mano, eu eu eu não procuro não olhar para aquele prisma do presídio, porque eu prefiro olhar pro Parque Dom Pedro, eu prefiro olhar pro terminal Parque Dom Pedro, o ônibus, né?” |
| 03:03:57 | `B69` A televisão é culpada: telepolicial, racismo mediático, prisma presídio × terminal Parque Dom Pedro | “Ele é tratado diferente também” |
| 03:04:38 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão | “O nosso é velado, o nosso é nas entrelinhas, entendeu?” |
| 03:06:15 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão | “Falei: ‘Não é porque você é negro” |
| 03:06:16 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão | “Falei: ‘Simples assim, porque você é negro” |
| 03:06:30 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão | “E tem alguém doido para fazer a justiça” |
| 03:06:48 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão | “Eu falo: ‘Mano, você quer, você quer vencer 50% do racismo que possa um dia acontecer com você?’ Entra numa academia” |
| 03:07:44 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão | “De repente ele é o maior bandido de São Paulo e resolveu disfarçar pegando o buzão” |
| 03:08:03 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão | “O cara, nego manda super chat, fala: ‘Caralho, negão, aquele bagulho que você falou do shape é firme, exaço tipo o jeito que as pessoas te olham é diferente, o jeito que você é tratado é diferente.” |
| 03:08:13 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão | “E o Rei Cariri, tu acha que ele é?” |
| 03:08:28 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Por causa de 1 milhão, velho” |
| 03:08:29 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Parece que eu tenho 1 milhão sobrando, né, [ __ ] Por causa de um” |
| 03:08:34 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Não, mas no caso do do de um Cariani, mano, 1 milhão, o canal dele faz mais que isso, velho” |
| 03:08:50 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Eu calculo baixo que o Carian faz 1 milhão de monetização, de monetização, velho, de adense” |
| 03:09:02 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Você põe na conta todas as empresas que só as empresas de patrocínio, a própria empresa dele de química” |
| 03:09:18 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Você chegou a ver a denúncia do Ministério Público? →” |
| 03:09:20 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Não, eu só vi só ele explicando lá” |
| 03:09:23 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Mas tem uma coisa também, né?” |
| 03:09:23 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Eh, tá com Gaeco, tá ligado?” |
| 03:09:35 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Teve uma época que o Capez apresentava o Eolinha de frente” |
| 03:09:59 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Eu perguntei para ele, falei: ‘Pô, Capi, você acha mesmo que o cara fez tal coisa, tal?’ Ele falou assim: ‘Se ele fez, eu não sei, negão, mas quando o Gaeco entra, ele falou” |
| 03:10:10 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Ele falou: ‘Gaeco, Gaeco é cabreiro, velho” |
| 03:10:41 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Já topei com o Julião, acho o Julião [ __ ] demais também” |
| 03:10:43 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Eu tava lendo a denúncia hoje do Ministério Público, tem são cinco pessoas citadas, né?” |
| 03:10:50 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Uma delas é a sócia do Cariani, né?” |
| 03:10:50 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “E o Ministério Público falou para tirar a sócia da denúncia, que a sócia é inocente” |
| 03:10:58 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Por isso o nome dela não aparece nas reportagens” |
| 03:11:16 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Eu acho que assim, mano, quem quem tá devendo não fica com a tranquilidade” |
| 03:11:29 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “O BO o BO dele é um BO de 15 anos começando oito no fechado, assim, no mínimo do mínimo” |
| 03:11:48 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Só o trraft de drogas ali é 15 de 8 a 15 anos” |
| 03:11:50 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Tem lavagem de dinheiro, tem também tem venda de insumo” |
| 03:12:35 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “é, é isso que para mim faz com que eu ache que ele é inocente” |
| 03:12:40 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Já começou em 2014” |
| 03:12:48 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “A denúncia começa 2014 assim já tinha grana para [ __ ] Acho que não é 2014 não” |
| 03:12:53 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “2014 até 2020 até antes da pandemia” |
| 03:13:29 | `B72` Superchat Zé Figueira sobre cortar relações; doutrina do eu viro a página e acabou e a bolha do meteoro | “Eu sempre digo o seguinte, falo: ‘Mano, tem certeza que você não foi o cara que ficou apontando o dedo e xingando o cara de tudo quanto é nome?’ Porque tem muita gente que acha que só ela tá certa” |
| 03:13:52 | `B72` Superchat Zé Figueira sobre cortar relações; doutrina do eu viro a página e acabou e a bolha do meteoro | “É que eu eu dou muito valor para quem tá dentro da minha casa, mano” |
| 03:14:13 | `B72` Superchat Zé Figueira sobre cortar relações; doutrina do eu viro a página e acabou e a bolha do meteoro | “Eu, eu viro a página e acabou, mano” |
| 03:14:37 | `B72` Superchat Zé Figueira sobre cortar relações; doutrina do eu viro a página e acabou e a bolha do meteoro | “Você era por que você era chato para [ __ ] Porque você tá numa sua bolha de internet e quando você sai pro mundo, você fica pensando: ‘Meu Deus, vocês não estão vendo o meteoro que a minha bolha falava que tinha?” |
| 03:15:38 | `B73` Algoritmo: estudo de inglês, racismo nos EUA, bloqueio de perfis no X, xadrez de pombo e a tese de que o brasi | “O problema é que às vezes lá nos Estados Unidos não é como no Brasil” |
| 03:16:13 | `B73` Algoritmo: estudo de inglês, racismo nos EUA, bloqueio de perfis no X, xadrez de pombo e a tese de que o brasi | “Você gosta daquilo ali e manda mais para você” |
| 03:16:16 | `B73` Algoritmo: estudo de inglês, racismo nos EUA, bloqueio de perfis no X, xadrez de pombo e a tese de que o brasi | “Você acredita que chegou ao ponto de de não aparecer quase nada em português para mim?” |
| 03:16:45 | `B73` Algoritmo: estudo de inglês, racismo nos EUA, bloqueio de perfis no X, xadrez de pombo e a tese de que o brasi | “Eu vou lá não, não curto no ex tem que bloquear, mano” |
| 03:17:05 | `B73` Algoritmo: estudo de inglês, racismo nos EUA, bloqueio de perfis no X, xadrez de pombo e a tese de que o brasi | “Brasileiro dá de 10 a 0 em em” |
| 03:17:07 | `B73` Algoritmo: estudo de inglês, racismo nos EUA, bloqueio de perfis no X, xadrez de pombo e a tese de que o brasi | “em argumentação” |
| 03:17:16 | `B73` Algoritmo: estudo de inglês, racismo nos EUA, bloqueio de perfis no X, xadrez de pombo e a tese de que o brasi | “fica uma coisa do tipo xadrez de pombo, tá ligado?” |
| 03:17:31 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola . superchat l | “Alessandro, você quer elitizar a democracia para quem pode estudar?” |
| 03:17:36 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola . superchat l | “Achei desonesto chamar o Banco Master de só um petrolão” |
| 03:17:42 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola . superchat l | “Se o rombo for de 60 a 80 bi, qual a qual a comparação com a baixa de 6.2 bi da Petrobras por corrupção em 2014?” |
| 03:17:53 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Eu não acho que tem que ter campeonato de quem é o mais corrupto ou de qual corrupção foi mais legal” |
| 03:18:08 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Eu sempre fui contra a pena de morte, sou a favor da prisão perpétua” |
| 03:18:24 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Eu acho um absurdo eu pagar colégio particular, de verdade” |
| 03:18:48 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Ah, [ __ ] Eu ia defender, eu ia falar bem de professor e não sei o quê, mas na primeira greve do professor ia tomar borrachada” |
| 03:19:03 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola . superchat l | “Ó, o Neck Rel mandou também R$ 50 de novo aqui, comentou que o norueguês, que nasce hoje já conta com um fundo criado pelo governo com o petróleo, cerca de 400.000 por habitante em patrimônio coletivo” |
| 03:19:36 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Mas, ó, uma vez eu falei no meu canal que eu sou a favor da renda universal, que eu falo que no dia que esse país rodar direito” |
| 03:19:57 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Se a renda universal é universal, [ __ ] [risadas] Se o velho da van quiser, ele que limpe a bunda com esses 400, com esse, com esse dinheiro” |
| 03:21:11 | `B75` Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide | “Meu, eu falo no meu canal, eu falo, eu falo no meu canal que o meu sonho, mano, é a Cley de terminar a faculdade de psicologia” |
| 03:21:18 | `B75` Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide | “eu fazer um [ __ ] de um consultório para ela e eu virar o o marido, o esposo troféu” |
| 03:21:25 | `B75` Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide | “[ __ ] Acho uma merda trabalhar” |
| 03:21:36 | `B75` Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide | “Você falou aqui que foi mal da hora o cara falar: ‘Ô, negão, por causa do seu não entrei no crime” |
| 03:22:10 | `B75` Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide | “Tanto que eu sempre digo que o pior trampo, sabe qual que é o pior trampo de todos?” |
| 03:22:16 | `B75` Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide | “É aquele que você odeia, mas ele te paga bem” |
| 03:23:06 | `B75` Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide | “A gente po, eu posso sair agora?‘ Ela falou: ’Pô, Alessandro, você sair agora vai ser embaçado” |
| 03:23:09 | `B75` Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide | “Falei: ‘Então demorou, vou ficar mais dois meses” |
| 03:23:34 | `B75` Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide | “O o resenha de pai e filho, eu falo que a minha folga remunerada” |
| 03:23:53 | `B75` Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide | “O dia que eu eu trabalhei na no no na live do debate, eu fiz a live sobre o debate da Globo” |
| 03:24:02 | `B76` Live do debate da Globo no domingo, superchat do Negro João, exemplo do carro batizado e novos membros do cana | “e fiquei no domingo, né?” |
| 03:24:45 | `B76` Live do debate da Globo no domingo, superchat do Negro João, exemplo do carro batizado e novos membros do cana | “Aquele dinheiro ali que você fez, aquele é o seu lucro” |
| 03:24:50 | `B76` Live do debate da Globo no domingo, superchat do Negro João, exemplo do carro batizado e novos membros do cana | “Esse é o no no O lucro não é só o do patrão, o lucro é o seu também” |
| 03:24:52 | `B76` Live do debate da Globo no domingo, superchat do Negro João, exemplo do carro batizado e novos membros do cana | “Só que o seu é ridículo perto do cara, né?” |
| 03:27:18 | `B77` Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | “Quando uma estatal faz merda no Brasil, ninguém toma uma comida de rabo, ninguém é mandado embora, não acontece nada com ninguém” |
| 03:27:26 | `B77` Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | “Se duvidar, o cara é premiado com um novo cargo, certo?” |
| 03:27:28 | `B77` Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | “E como se tampa o buraco de uma estatal quando ela tá, quando ela dá um prejuízo grande, aumentando o imposto” |
| 03:28:26 | `B77` Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | “A burocracia estatal ela é tão grande que ela ela ela é ruim até quando a gente vai consertar uma pista de skate” |
| 03:29:40 | `B77` Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | “Tem um hospital, tinha um hospital público que o cara recebeu equipamento de última geração e tudo, não tinha como pôr o equipamento operado dentro do hospital” |
| 03:29:53 | `B77` Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | “Assim, eu tô deixando de lado a corrupção, eu tô deixando de lado certas coisas, tá ligado?” |
| 03:30:19 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Não, exatamente o contrário” |
| 03:30:56 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Certo? Hoje mesmo o Lula tá fazendo isso daí” |
| 03:31:01 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Só que ele tá fazendo isso daí mais com medida eleitoreira, porque a gente não roda nesse Brasil que eu queria que a gente rodasse” |
| 03:31:57 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Eu só quero que o negócio seja bem gerido” |
| 03:31:58 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Eu não sou o cara das privatizações, até porque eu tô em São Paulo” |
| 03:32:03 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “A energia de São Paulo tá uma merda” |
| 03:32:03 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Ela também não era boa quando era a a Eletropaulo, só que hoje parece que ficou pior” |
| 03:32:09 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “E no Brasil e eh privatizar é meio sinônimo de, ó, eu só troquei esse estado por outro” |
| 03:32:16 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Tá uma merda o parque do Ibirapuera” |
| 03:32:49 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “É, eu acho que isso daí é assim, ó, para você ter uma noção, o tem um amigo nosso aqui de Araguari que ele trabalhou na Venezuela na época do Chaves, que é o Bruno, né?” |
| 03:33:07 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Uhum. É 0,05 o litro da gasolina” |
| 03:33:10 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Aqui brasileiros atravessam uma fronteira para para abastecer o carro na Venezuela de tão barato que é o combustível lá, né?” |
| 03:33:41 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Então você imagina, você imagina hoje uma gasolina custando R$ 2 o litro” |
| 03:33:45 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Eu não sei quanto tá aqui, mas lá lá em São Paulo tá R$ 6” |
| 03:34:02 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “A Dilma tá subsidiando aqui” |
| 03:34:24 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “quando eu comecei a dirigir, a gasolina custava 50 centavos” |
| 03:34:35 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “só que aí o mercado financeiro começou forçar forçar e privatiza aqui, privatiza ali, né?” |
| 03:34:38 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Teve que privatizar uma parte, teve que colocar na bolsa, teve que isso, teve que aquilo, começou a ter acionista ali, teve que começar a dar lucro, né?” |
| 03:34:47 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Se não tivesse nada disso, cara, a gente poderia est igual foi na PDESA na Venezuela com a gasolina a um a 50 centavos até hoje” |
| 03:35:15 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . superchat l | “Minha escola, professor de matemática e física só chegava em julho” |
| 03:35:22 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . superchat l | “[ __ ] Minha mãe professora era forçada a dar nota para não reprovar, porque a escola perdia verba” |
| 03:35:42 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Tipo assim, moleque com 13, 14 anos abandonava a escola” |
| 03:36:06 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  | “Tinha um tinha um monte de coisa, mas assim, o ensino era bem melhor” |
| 03:37:49 | `B80` TikTok fantasioso, pedido de Alexandre Frota, MPT caçando borboletas/retaliação por voto e o CLT do filho Caik | “Eu já acho que é o que enfraquece a CLT é o poder de compra” |
| 03:38:14 | `B80` TikTok fantasioso, pedido de Alexandre Frota, MPT caçando borboletas/retaliação por voto e o CLT do filho Caik | “Aí ele falou: ‘Não, pai, arrumei um emprego de verdade, CLT registrado e tudo” |
| 03:38:23 | `B80` TikTok fantasioso, pedido de Alexandre Frota, MPT caçando borboletas/retaliação por voto e o CLT do filho Caik | “Por mais que eu fosse contra a CLT, eu fiquei super feliz, de verdade, tá ligado?” |
| 03:38:51 | `B80` TikTok fantasioso, pedido de Alexandre Frota, MPT caçando borboletas/retaliação por voto e o CLT do filho Caik | “Eu senti um orgulho violento dele, velho” |
| 03:39:04 | `B80` TikTok fantasioso, pedido de Alexandre Frota, MPT caçando borboletas/retaliação por voto e o CLT do filho Caik | “Ele f, eu fiquei tão feliz quando eu fiquei feliz e ao mesmo tempo eu briguei com ele quando ele comprou o carro da mãe dele” |
| 03:39:28 | `B80` TikTok fantasioso, pedido de Alexandre Frota, MPT caçando borboletas/retaliação por voto e o CLT do filho Caik | “Ele ainda zoa no resenha de vez em quando que ele fala assim: ‘Cara, mano, você vê que doideira o meu, eu arrumei um trampo com 16 anos registrado e meu pai continuou pagando pensão até os 18 e eu não vi R 1 dessa pensão até hoje” |
| 03:40:06 | `B81` Água × fome, Pedrão e bloco publicitário lido pelo host (Insider Black Friday, cupom 3 Irmãos, faixas R$ 399/5 | “Tá ligado? preceded by” |

### 3.6 Cifras alegadas pelo convidado, em ordem de arquivo

O quadro abaixo registra apenas o que foi afirmado; o juizo de exatidao de cada cifra esta na matriz probatoria da secao 4.

| Timestamp | Contexto no arquivo | Fala verbatim (ASR) |
| :--- | :--- | :--- |
| 00:11:44 | `B06` O Brasil nunca vai virar Venezuela: latrina do mundo + centrão + o Brasil usado como exemplo/experimento lá fo . Tempo de pr | “Eu tô na internet desde 2006” |
| 00:15:20 | `B07` Peditório de like/inscrição, explicação do algoritmo do YouTube e a marca de 1000 pessoas ao vivo . 1.000 pessoas | “Estamos com 1000 pessoas ao vivo aí” |
| 00:15:31 | `B07` Peditório de like/inscrição, explicação do algoritmo do YouTube e a marca de 1000 pessoas ao vivo . Marco temporal da conver | “tu acha que foi foi golpe que aconteceu nas eleições 2026?” |
| 00:16:08 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . 2 turnos (1 | “No o zicou foi no segundo turno” |
| 00:17:04 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . 35.000 voto | “Teve 35.000 votos depois das 5 horas da tarde” |
| 00:17:06 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Minimização | “35.000 votos só” |
| 00:17:41 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Escopo da m | “Tinha feito primeiro três cidades, que eram três cidades lá da Bahia” |
| 00:17:52 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Número de ô | “foram 20 ônibus que que não saíram” |
| 00:17:58 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Contestação | “Você olha o estacionamento ali, tem muito mais” |
| 00:19:11 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . 300 pessoas | “o aeronave você coloca 300 pessoas ali” |
| 00:19:19 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . 2 horas | “o ministro Zanin ter colocado essas 2 horas para todo o Brasil” |
| 00:19:19 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Momento em  | “ter colocado isso depois das 5” |
| 00:21:14 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  . 15 andares | “é um poder que você sobe 15 andares, velho” |
| 00:21:47 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  . 8 anos | “8 anos falando mal do STF, 8 anos prometendo impeachman” |
| 00:24:19 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master . Mandato ava | “Lula é nadador de braçada nesses últimos 4 anos” |
| 00:27:43 | `B12` Autoexposição na apuração (só acredito quando acabar) e o roteiro que o convidado cobrava de Flávio: ir ao STF . Valor de su | “Ele manda super chat de 30 conos para dizer que eu tô errado” |
| 00:29:02 | `B12` Autoexposição na apuração (só acredito quando acabar) e o roteiro que o convidado cobrava de Flávio: ir ao STF . 2022 | “Ela seria tão desigual quanto a de 2022 foi com o Bolsonaro” |
| 00:30:21 | `B12` Autoexposição na apuração (só acredito quando acabar) e o roteiro que o convidado cobrava de Flávio: ir ao STF . 2018 | “é igual o Lula em 2018, todo mundo queria o Hadad?” |
| 00:32:36 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl . Desempenho  | “A toa que Zema ficou com 0 V alguma coisa” |
| 00:33:06 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl . 8 horas da  | “no outro dia ele tinha que ir na Globo, 8 horas da manhã” |
| 00:34:02 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp . 12 horas | “Nego tá fazendo aí 12 horas de trampo” |
| 00:34:07 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp . R$ 70 | “eu sozinho consumo R$ 70 de feira toda semana” |
| 00:34:23 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp . Rendas do c | “para fazer três contas, a patrota se matando para fazer dois contos” |
| 00:36:07 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp . 30% mais ba | “supermercado da China que é 30% mais barato” |
| 00:36:26 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 . 30 ovos por | “por R$ 8 uma cartela de ovo com 30 ovos lá” |
| 00:36:28 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 . Coca-Cola 2 | “você ia pagar R$ 8 numa Coca-Cola 2 L lá” |
| 00:36:33 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 . Salário mín | “um salário mínimo dos caras é três vezes o nosso” |
| 00:36:38 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 . R$ 800 | “Aqui a gente ganha R$800 de salário mínimo” |
| 00:36:41 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 . R$ 5.000 | “Lá os caras tá ganhando R$ 5.000 de salário mínimo” |
| 00:37:13 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 . 50 € | “acho que deu acho que 50€ tá ligado?” |
| 00:37:20 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 . R$ 300 e ta | “R 300 e tantos reais” |
| 00:37:49 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 . Valor pago  | “paguei dois contos lá no seguro meu e da família lá” |
| 00:38:18 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 . Custo de vi | “eu poderia viver lá pagando seis vezes mais” |
| 00:39:26 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 . 35% a menos | “você teria pago aí brincando aí uns 35% a menos” |
| 00:40:40 | `B16` Protestos na Europa: confusão Roma/Madrid; a primeira geração que não sai da casa dos pais antes dos 30; imigr . desde 1500 | “A gente tá aqui desde 1500 ainda não pistolou” |
| 00:40:47 | `B16` Protestos na Europa: confusão Roma/Madrid; a primeira geração que não sai da casa dos pais antes dos 30; imigr . antes dos 3 | “não vai conseguir sair da casa dos pais antes do do antes dos 30” |
| 00:45:20 | `B17` A Itália é dos italianos: subemprego nativo, estrangeiros só como donos de negócio, paralelo com a 25 de Março . Bombardeios | “já bombardearam meu meu apartamento lá na Jordânia quatro vezes” |
| 00:47:12 | `B18` Parêntese pessoal: o técnico venezuelano do ar-condicionado do estúdio, Chaves era bom / Maduro ficou ruim, sa . 1 casa por  | “eu comprava uma casa todo ano na Venezuela” |
| 00:47:32 | `B18` Parêntese pessoal: o técnico venezuelano do ar-condicionado do estúdio, Chaves era bom / Maduro ficou ruim, sa . 16 anos | “Ele era muito novo quando ele tinha 16 anos na época do Chaves” |
| 00:51:28 | `B20` Correios vividos na prática (shape, sucata, frete que vira de R$ 10 para R$ 30), nomeação política, corrupção  . R$ 10 → R$  | “dar R$ 10 daqui... vira 30” |
| 00:53:55 | `B21` Sabesp e a privada hidra que vaza: quando a estatal dá prejuízo, você paga e paga calado . R$ 500 / R$ 250 | “você gasta eh R$ 500 de água, certo?” |
| 00:54:01 | `B21` Sabesp e a privada hidra que vaza: quando a estatal dá prejuízo, você paga e paga calado . R$ 500 / R$ 250 | “250 conto de água” |
| 00:55:01 | `B21` Sabesp e a privada hidra que vaza: quando a estatal dá prejuízo, você paga e paga calado . R$ 3.000 | “eu pago hoje R$ 3.000 para que meus dois filhos tenham a educação que eu tive no público” |
| 00:55:16 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . anos 80 | “eu estudei nos anos 80” |
| 00:55:26 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . 1 ano de cu | “O mais burro fez um ano de cursinho” |
| 00:55:40 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . R$ 1.500 (p | “os R$ 3.000 pro R 1.500 pro Jamal” |
| 00:56:38 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . Redução de  | “era para ter cinco aulas, tem duas” |
| 00:57:12 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . 5 deputados | “ele tem cinco deputado federal, velho” |
| 00:59:33 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Encurtament | “Hoje é sexta, foi domingo” |
| 00:59:52 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Nota puniti | “A galera da esquerda tava falando que ia dar zero estrela pro bolsonar” |
| 01:00:58 | `B24` Leitura em voz alta do próprio post do convidado sobre feminismo mainstream, omissão de socorro e cada cachorr . Quantidade  | “já vi cara tomar porrada de uns cinco” |
| 01:05:27 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Sinal tácit | “É duas olhada” |
| 01:09:10 | `B28` Demissão por fazer o L: 40% de multa como custo, ceticismo do convidado e o caso concreto trazido pelos hosts  . 40% de mult | “40% de multa” |
| 01:10:12 | `B29` Demissão é cara no Brasil: o gerente decide quem sai e a meritocracia morre . multa/rescisão que o demitido recebe | “você vai ter os seus 40%” |
| 01:10:37 | `B29` Demissão é cara no Brasil: o gerente decide quem sai e a meritocracia morre . 10 vezes | “pensa 10 vezes antes de mandar embora” |
| 01:11:05 | `B29` Demissão é cara no Brasil: o gerente decide quem sai e a meritocracia morre . 2 (dois moleques) | “vejo dois moleques fumando maconha” |
| 01:11:22 | `B29` Demissão é cara no Brasil: o gerente decide quem sai e a meritocracia morre . 2 funcionários | “preciso que você mande dois funcionários embora” |
| 01:13:47 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia . R$ 100.000 | “Um cara que doa R$ 100.000 R para um político” |
| 01:13:47 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia . meio milhão | “meio milhão deais para um político” |
| 01:13:47 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia . R$ 1 milhão | “1 milhão deais para um político” |
| 01:14:40 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia . R$ 300.000 | “investe 300.000 na campanha de um Nicolas” |
| 01:14:40 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia . R$ 1 milhão | “investe 1 milhão na campanha de um Tarcísio” |
| 01:14:40 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia . rescisão citada como irrelevante para o | “tá cagando pros 40% da rescisão” |
| 01:15:30 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia . aumento (sem número) | “Não é à toa que aumentaram as denúncias” |
| 01:16:36 | `B32` Contra os boicotes: o pequeno comerciante, o pedinte profissional, o ateu de internet e a doação prometida no  . 2022 | “Eu falei isso em 2022” |
| 01:16:59 | `B32` Contra os boicotes: o pequeno comerciante, o pedinte profissional, o ateu de internet e a doação prometida no  . 23 anos | “Eu eu tenho 23 anos de sucata” |
| 01:18:49 | `B32` Contra os boicotes: o pequeno comerciante, o pedinte profissional, o ateu de internet e a doação prometida no  . R$ 1 milhão | “falando que vai doar 1 milhão e quando foi ver, cadê” |
| 01:19:42 | `B33` Rede social como teatro/GTA; regra do canal não se fala de política e a seletividade da justiça sobre perfis f . 15 dias | “nesses últimos 15 dias” |
| 01:25:17 | `B35` A pergunta-recorrente do canal: país onde tudo é uma joia (celular, PS5, tênis), moradia digna e custo de saúd . 2 horas | “eu demoro 2 horas para chegar na minha casa” |
| 01:25:20 | `B35` A pergunta-recorrente do canal: país onde tudo é uma joia (celular, PS5, tênis), moradia digna e custo de saúd . 2 das 4 hor | “passo 2 horas da 4 horas da minha vida dentro de um transporte público” |
| 01:26:17 | `B35` A pergunta-recorrente do canal: país onde tudo é uma joia (celular, PS5, tênis), moradia digna e custo de saúd . R$ 100 | “não preciso pagar R$ 100 do do do médico” |
| 01:26:17 | `B35` A pergunta-recorrente do canal: país onde tudo é uma joia (celular, PS5, tênis), moradia digna e custo de saúd . R$ 300 | “não preciso pagar R$ 300 do meu dos exames” |
| 01:26:17 | `B35` A pergunta-recorrente do canal: país onde tudo é uma joia (celular, PS5, tênis), moradia digna e custo de saúd . 400 pau | “400 pau foi embora só aí” |
| 01:26:37 | `B35` A pergunta-recorrente do canal: país onde tudo é uma joia (celular, PS5, tênis), moradia digna e custo de saúd . R$ 5.000 | “Eu gastei 5.000 para não usar óculos” |
| 01:26:41 | `B35` A pergunta-recorrente do canal: país onde tudo é uma joia (celular, PS5, tênis), moradia digna e custo de saúd . R$ 1.000/an | “R$ 1.000 por por ano” |
| 01:28:56 | `B36` Eu voltei amando muito mais o meu país + reforma eleitoral estilo ditador do Brasil por um dia . mais de 30 anos | “quem tem mais de 30 anos” |
| 01:28:56 | `B36` Eu voltei amando muito mais o meu país + reforma eleitoral estilo ditador do Brasil por um dia . 5 anos | “pelo menos 5 anos de carteira assinada” |
| 01:29:47 | `B36` Eu voltei amando muito mais o meu país + reforma eleitoral estilo ditador do Brasil por um dia . acima de 22 anos | “para votar então, filho, acima de 22 anos” |
| 01:31:26 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . R$ 500.000 | “a maior doação dele é R$ 500.000” |
| 01:31:42 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . R$ 25 milhões | “tem doação de 25 milhões” |
| 01:31:46 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . R$ 1 milhão / R$ 500 mil | “Tem uma pancada de doação de 1 milhão, tem doação de R$ 500.000” |
| 01:32:11 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . R$ 3 milhões e R$ 2 milhões | “Doou 3 milhões, 2 milhões” |
| 01:33:41 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . 2018 | “2018 foi mais forte” |
| 01:33:57 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . 2016 | “em 2016 já tinha gente já se elegendo assim” |
| 01:34:21 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . R$ 100 | “O teto é R$ 100, velho” |
| 01:34:32 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . 10% da renda | “você pode doar até 10% do que você ganha” |
| 01:37:40 | `B39` Máquina de audiência nas lives: TikTok/Instagram/YouTube, o feirante sem YouTube e o robô do TikTok . meia hora | “no Instagram eu deixo só meia hora” |
| 01:38:07 | `B39` Máquina de audiência nas lives: TikTok/Instagram/YouTube, o feirante sem YouTube e o robô do TikTok . +500/600 pessoas | “aumenta brincando aí uns 500, 600 pessoas” |
| 01:38:58 | `B39` Máquina de audiência nas lives: TikTok/Instagram/YouTube, o feirante sem YouTube e o robô do TikTok . 3.000 pessoas | “eu já cheguei a botar 3.000 pessoas lá” |
| 01:39:04 | `B39` Máquina de audiência nas lives: TikTok/Instagram/YouTube, o feirante sem YouTube e o robô do TikTok . 1.600–2.000 | “no YouTube eu faço com 1600, 2000” |
| 01:39:10 | `B39` Máquina de audiência nas lives: TikTok/Instagram/YouTube, o feirante sem YouTube e o robô do TikTok . quase 2.000 | “a gente tá com quase 2000 pessoas aqui” |
| 01:39:25 | `B39` Máquina de audiência nas lives: TikTok/Instagram/YouTube, o feirante sem YouTube e o robô do TikTok . 3.000 → 50 | “num dia eu fiz live com 3.000 pessoas, no outro dia eu fiz com 50” |
| 01:40:04 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . 2022 | “botou influência em 2022” |
| 01:42:35 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . 70 centavos | “Sucata tava vendendo a 70 centavos” |
| 01:43:04 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . 20 centavos | “a sucata desceu 20 centavos” |
| 01:43:04 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . 1 semana | “foi coisa de uma semana” |
| 01:53:01 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho . público inicial do canal | “tinha lá meus 1000 e tantos inscritos” |
| 01:53:17 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho . 1.000 / 2.000 inscritos | “subindo 1000 inscritos, 2000 inscritos” |
| 01:53:25 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho . 7 campeonatos | “fiz sete campeonatos” |
| 01:54:21 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho . 30 contos | “você vai cobrar uns 30 conos” |
| 01:56:56 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho . até os 5 | “acho que até os cinco” |
| 01:57:25 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho . 5 sacolas de roupa | “ele me deu cinco sacolas de roupa” |
| 01:58:43 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho . 13 anos | “passei uns 13 anos sem comprar roupa” |
| 02:01:01 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho . 3 camisetas | “Te dá três camisetas” |
| 02:01:21 | `B46` Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  . 8, 9 anos | “pequenininho, 8, 9 anos” |
| 02:02:05 | `B46` Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  . 2000 / 2002 | “não lembro se em 2002 ou um pouco antes” |
| 02:03:30 | `B46` Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  . 3 meses | “demorei acho que três meses” |
| 02:03:36 | `B46` Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  . das 2h às 4 | “o meu horário é das 2as às a às 4” |
| 02:03:52 | `B46` Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  . 4h30 / 5h | “4:30 tinha que sair do trampo” |
| 02:05:22 | `B47` eu só vim descobrir que eu era de direita com Caio Coopolo + o custo físico da rotina na sucata . 6 por 1 | “defendi muito o fim da escala 6 por um” |
| 02:07:07 | `B47` eu só vim descobrir que eu era de direita com Caio Coopolo + o custo físico da rotina na sucata . 7 horas / saída 4:30 | “sair de casa 4:30, 15 para 5” |
| 02:07:20 | `B47` eu só vim descobrir que eu era de direita com Caio Coopolo + o custo físico da rotina na sucata . 10h / 6 horas | “Dormia 6 horas” |
| 02:07:41 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas . 3 meses | “trabalhei na Drogaria São Paulo por três meses” |
| 02:07:50 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas . 1h às 9h / 2h de  | “era 1 hora, saía 9 horas” |
| 02:07:59 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas . 5 anos | “No McDonald's eu passei 5 anos” |
| 02:08:11 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas . 11:30 / meio-dia  | “trabalhava da meio-dia às 4” |
| 02:08:27 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas . 4 horas por dia / | “Trabalhei 5 anos nessa [ __ ] só 4 horas por dia” |
| 02:09:04 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas . 1 domingo por mês | “você tinha que ter um domingo por mês” |
| 02:09:48 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas . dobro em dinheiro | “paga a [ __ ] do sexto dia dobrado” |
| 02:13:26 | `B50` Empreender sem reserva (não tinha R$ 1 guardado) e a gestão financeira da Cleide via pro-labore . R$ 1 | “Eu não tinha R$ 1 guardado” |
| 02:16:18 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . R$ 3.000 × R$ 1.500 alug | “tá ganhando 3.000 conto” |
| 02:16:35 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . dois ganhando cinco | “ele tem um amigo que tá ganhando cinco” |
| 02:17:18 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . 3 funcionários | “pro cara que tem um mercadinho, três funcionários” |
| 02:17:32 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . R$ 1.000 (salário mínimo | “no salário mínimo tava 1000 cono” |
| 02:17:41 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . R$ 3.000 × 3 meninos | “Seu Adão pagava R$ 3.000 pro menino” |
| 02:18:08 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . R$ 1.500 (um salário e m | “um salário e meio, 1500 conos” |
| 02:18:43 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . R$ 2.000 | “ganhando seus R$ 2.000” |
| 02:18:51 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . 2 sacos de latinha | “vender seus dois sacos de latinha” |
| 02:19:56 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . 30 m², R$ 1.500 + R$ 500 | “um cativeiro aí de 30 m², 1500 conto, mas 500 conto” |
| 02:20:13 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus . 2 horas | “Na vila que você demora 2 horas para chegar” |
| 02:20:17 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus . R$ 1.000 + R$ 3 | “Você vai pagar uns 1000 conto” |
| 02:20:23 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus . 4 horas | “4 horas perdida de dia” |
| 02:20:28 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus . 100 m | “Hoje eu trabalho a 100 m do meu estúdio” |
| 02:20:36 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus . 4:30 | “O Jamal sabe o que é sair de casa 4:30” |
| 02:20:44 | `B52` Moradia periférica × proximidade do trabalho: custo de vida, 4 h perdidas e a filha que não conhece ônibus . 20 pessoas | “eu tá segurando 20 pessoas” |
| 02:22:47 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto . R$ 50 / R$ 60 | “que paga R$ 50, R$ 60 por mês” |
| 02:22:47 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto . 2 funcionários | “que pode agora ter dois funcionários” |
| 02:22:57 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto . teto de faturamento mensal do MEI (ASR tr | “E pode faturar até R0.000 por mês” |
| 02:22:59 | `B53` Reforma tributária popular: imposto sobre consumo, imposto da comida, MEI e teto . renda a partir da qual ninguém deveria pa | “qualquer um que tira 10 conos já não devia pagar imposto” |
| 02:24:44 | `B55` Tarifa zero / passe livre: você paga dobrado e ataque à pauta da esquerda . R$ 2 | “faltou R$ 2 aqui” |
| 02:27:27 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia . 10.000 habitan | “tem uma cidade de 10.000 habitantes” |
| 02:27:46 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia . desprezo à com | “país que é do tamanho de Campinas” |
| 02:28:41 | `B57` Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano . 3ª maior do mundo | “A terceira maior do mundo em aviação executiva” |
| 02:28:56 | `B57` Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano . custo do deslocamen | “tu gastou 1200 conos para eu tá aqui agora” |
| 02:29:34 | `B57` Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano . número alegado de p | “A gente tem 500 e tantos parasitas” |
| 02:29:55 | `B57` Latrina do mundo: Embraer, Venezuela, petróleo/terras raras, 500 e tantos parasitas e o povo sem plano . 15 dias | “tá passando seus 15 dias de carnaval” |
| 02:34:09 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro . 2018 / 2022 / 2026 | “2018 eu falei isso” |
| 02:41:52 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix . 46 anos | “para eu tenho 46 anos” |
| 02:53:16 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . R$ 3.000 | “sobrevive com R$ 3.000” |
| 02:54:05 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . 2 salários  | “R$ 3.000 é literalmente dois salários mínimos” |
| 02:54:32 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . 100 anos | “olha o Brasil dos últimos 100 anos” |
| 02:54:38 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . R$ 20.000 | “quem ganha mais de R$ 20.000 hoje no Brasil” |
| 02:55:07 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . R$ 5.000 /  | “não tava conseguindo fazer nem 5.000” |
| 02:55:10 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . 1 / 2 / 3 a | “trabalhando um, 2, 3 anos para juntar o dinheiro do coyote” |
| 02:55:24 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . renda que a | “ganha 30 conos aqui no Brasil tá bonecaço” |
| 02:56:01 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . R$ 30–40 mi | “O cara começou a ganhar 30, 40.000” |
| 02:56:26 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . R$ 5.000 /  | “pagar o meu aluguel da minha casa de R$ 5.000” |
| 02:57:12 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . 2 km / 500  | “ia andando quase 2 km, 500 m” |
| 02:57:25 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . 2 h / quase | “A Cleid demorava quase três” |
| 03:00:04 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL . 100 → 500 pess | “tinha 100 pessoas” |
| 03:05:14 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão . 2h às 4h / 7 horas | “O horário da minha live é das 2 às 4” |
| 03:05:32 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão . 10 minutos | “quem chega no horário chega 10 minutos antes” |
| 03:05:36 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão . 15 / 5 minutos | “eu cheguei faltando 15” |
| 03:06:48 | `B70` Racismo velado: a rua escura e o porque você é negro; o conselho de meter o shape e o negão no busão | “vencer 50% do racismo” |
| 03:08:28 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co . 1 milhão | “Por causa de 1 milhão, velho” |
| 03:08:50 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co . R$ 1 milhão | “Eu calculo baixo que o Carian faz 1 milhão de monetização” |
| 03:10:43 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co . 5 pessoas | “são cinco pessoas citadas, né?” |
| 03:11:29 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co . 15 anos / 8 | “BO de 15 anos começando oito no fechado” |
| 03:11:48 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co . 8 a 15 anos | “Só o trraft de drogas ali é 15 de 8 a 15 anos” |
| 03:12:53 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co . 2014 → 2020 | “2014 até 2020 até antes da pandemia” |
| 03:17:05 | `B73` Algoritmo: estudo de inglês, racismo nos EUA, bloqueio de perfis no X, xadrez de pombo e a tese de que o brasi . 10 a 0 | “Brasileiro dá de 10 a 0” |
| 03:17:24 | `B73` Algoritmo: estudo de inglês, racismo nos EUA, bloqueio de perfis no X, xadrez de pombo e a tese de que o brasi . R$ 50 | “mandou R$ 50, é membro aqui do canal” |
| 03:17:42 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola . 60 a 80 bil | “Se o rombo for de 60 a 80 bi” |
| 03:17:42 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola . 6,2 bilhões | “baixa de 6.2 bi da Petrobras” |
| 03:19:03 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola . R$ 50 | “mandou também R$ 50 de novo aqui” |
| 03:19:03 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola . 400.000 | “cerca de 400.000 por habitante” |
| 03:19:57 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola . valor da re | “ele que limpe a bunda com esses 400” |
| 03:20:52 | `B75` Empregado e lucro; CLT × hora extra; o pior trampo bem pago e a decisão de sair com aval da Cleide . R$ 5 | “O José Figueira mandou R$ 5 aqui” |
| 03:24:12 | `B76` Live do debate da Globo no domingo, superchat do Negro João, exemplo do carro batizado e novos membros do cana . R$ 5.000 →  | “por 5.000, de pena e vende tudo separado por 15” |
| 03:33:07 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . R$ 2 / R$ 0 | “É 0,05 o litro da gasolina” |
| 03:34:24 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . R$ 2 / R$ 0 | “a gasolina custava 50 centavos” |
| 03:34:29 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . R$ 5 | “a minha rota de de reciclagem com R$ 5” |
| 03:35:04 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . R$ 7 | “a gente fala 7, 7, dependendo do fim de mundo” |
| 03:35:42 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . 13, 14 anos | “moleque com 13, 14 anos abandonava a escola” |
| 03:36:53 | `B79` Intervalo de fome (me bateu uma broca) + RECUSA: por que a Jovem Pan foi boicotada? → Não posso | “apenas 8% da população brasileira e utiliza Twitter” |
| 03:39:28 | `B80` TikTok fantasioso, pedido de Alexandre Frota, MPT caçando borboletas/retaliação por voto e o CLT do filho Caik . 16 / 18 ano | “arrumei um trampo com 16 anos registrado” |
| 03:40:10 | `B81` Água × fome, Pedrão e bloco publicitário lido pelo host (Insider Black Friday, cupom 3 Irmãos, faixas R$ 399/5 . 4 horas | “eu aguento mais 4 horas aqui” |
| 03:40:23 | `B81` Água × fome, Pedrão e bloco publicitário lido pelo host (Insider Black Friday, cupom 3 Irmãos, faixas R$ 399/5 . 50% / R$ 39 | “50% de desconto em todos os produtos” |
| 03:42:43 | `B82` ENCERRAMENTO: convite para voltar amanhã, treino de Jiu-Jitsu (Gil/Carlão), você é meu comunista preferido e t . 10 horas /  | “Amanhã 10 horas” |

### 3.7 Pontos de atrito na mesa, em ordem de arquivo

| Timestamp | Contexto no arquivo | Fala verbatim (ASR) |
| :--- | :--- | :--- |
| 00:15:42 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Convidado × | “tem gente falando” |
| 00:15:42 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Convidado × | “Não pode falar que teve fraude nas urnas” |
| 00:15:43 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Convidado × | “Acho que pode, [ __ ] Tem um tanto de gente falando aí” |
| 00:15:49 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Convidado × | “democracia puljante” |
| 00:16:01 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Convidado × | “Estados Unidos, Estados Unidos é uma criança perto de nós, filho” |
| 00:16:46 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Host × host | “São Paulo teve também” |
| 00:16:48 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Host × host | “Não teve porque você tem provas de que não teve” |
| 00:16:51 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Host × host | “Salvador teve mesmo, porque também tem prova de por teve” |
| 00:18:50 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Convidado × | “O buzão te boi agora ali, ali, claramente com a quantidade de aeronaves que foram atrasadas” |
| 00:19:08 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Convidado × | “O aeronave é muito mais gente do que um buzão” |
| 00:19:55 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  . Host × conv | “Isso é um argumento de pânico moral” |
| 00:19:55 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  . Host × conv | “Eu não vejo desse jeito não... ele esquece quem colocou ele lá, mano” |
| 00:20:15 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  . Host × conv | “Também acho não” |
| 00:20:26 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  . Host × conv | “Tem uns ali que deve, tem uns ali que deve paga” |
| 00:20:33 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  . Host × conv | “aí você escolhe só de um lado. Então quer dizer então que o Zanin não deve” |
| 00:23:02 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  . Convidado × | “Quem controla, quem controla o país é o centrão” |
| 00:23:05 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  . Convidado × | “centrão é direita, negão” |
| 00:23:08 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  . Convidado × | “O centrão não tem lado” |
| 00:23:14 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  . Convidado × | “Você vê algum trabalhador doando para centrão?” |
| 00:24:19 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master . Convidado × | “Lula nadador de braçada / tudo que ele quis ele fez” |
| 00:24:22 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master . Convidado × | “Que isso, Nenão?” |
| 00:24:35 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master . Convidado × | “Essa bateu no saco de muita gente” |
| 00:25:19 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master . Convidado × | “mostrando força” |
| 00:25:38 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master . Convidado × | “essa foi uma das narrativas que a gente discutou, mas eu não acredito” |
| 00:26:20 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master . Convidado × | “Sabe por que isso não faz sentido? Que isso, negão?” |
| 00:30:33 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl . Host × conv | “É, o Jair perderia mais feio ainda, eu acho, né?” |
| 00:30:42 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl . Host × conv | “eu acredito que o Jair perderia mais feio aí do peria” |
| 00:30:58 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl . Host × conv | “ele perderia mais feio porque o Jair tem um ranço” |
| 00:32:29 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl . Convidado × | “Para mim, ele não tirou voto do Lula” |
| 00:32:33 | `B13` Analogia 2018 (Lula/Haddad), por que Jair perderia mais feio, Flávio como sou Jair vacinado, a cobertura da Gl . Convidado × | “Para mim ele tirou o voto do Renan, do Caiado e do Zema, né?” |
| 00:35:27 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp . Host × conv | “A infelicidade está em todo lugar” |
| 00:35:30 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp . Host × conv | “Não, em todo lugar não” |
| 00:35:37 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp . Host × conv | “Tu vai lá na China, lá tá reinando” |
| 00:35:49 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp . Convidado × | “vivemos como chineses sem as benesses” |
| 00:35:49 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp . Convidado × | “a gente vive como os chineses, mas sem as benesses de ser chinês” |
| 00:35:56 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp . Convidado × | “Tá longe de viver igual chinês” |
| 00:35:58 | `B14` Custo de vida (feira de R$ 70, 12h de trampo, escola depósito de criança) e a tese da infelicidade global comp . Convidado × | “A parte boa não” |
| 00:41:48 | `B16` Protestos na Europa: confusão Roma/Madrid; a primeira geração que não sai da casa dos pais antes dos 30; imigr . Host × conv | “Acha você acha que eles estavam indo atrás de benefícios ou eles estavam fugindo de uma guerra e fugindo da miséria?” |
| 00:42:33 | `B16` Protestos na Europa: confusão Roma/Madrid; a primeira geração que não sai da casa dos pais antes dos 30; imigr . Host × conv | “E eu acho que tem os e eu acho que esses são a maioria” |
| 00:49:33 | `B18` Parêntese pessoal: o técnico venezuelano do ar-condicionado do estúdio, Chaves era bom / Maduro ficou ruim, sa . Host × conv | “empresa estatal, ela tem que dar lucro e não é lucrinho, é lucrão” |
| 00:49:45 | `B19` Tese empresa estatal tem que dar lucrão: divergência com Tamir, renda universal, transporte chinês que dá prej . Host × conv | “Lógico que não, cara” |
| 00:50:14 | `B19` Tese empresa estatal tem que dar lucrão: divergência com Tamir, renda universal, transporte chinês que dá prej . Host × conv | “Então, mas o transporte é diferente” |
| 00:51:03 | `B19` Tese empresa estatal tem que dar lucrão: divergência com Tamir, renda universal, transporte chinês que dá prej . Convidado × | “O Mercado Livre ganhou na cagada que são os correios” |
| 00:51:10 | `B19` Tese empresa estatal tem que dar lucrão: divergência com Tamir, renda universal, transporte chinês que dá prej . Convidado × | “Livre, o Mercado Livre jogou, fez dumping para [ __ ] com os correios” |
| 00:53:06 | `B20` Correios vividos na prática (shape, sucata, frete que vira de R$ 10 para R$ 30), nomeação política, corrupção  . Convidado × | “Toda estatal tem que dar lucro” |
| 00:53:30 | `B20` Correios vividos na prática (shape, sucata, frete que vira de R$ 10 para R$ 30), nomeação política, corrupção  . Convidado × | “Mas isso daí a gente tem um outro problema também que é a má administração” |
| 00:57:56 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Host × conv | “Tu não concorda agora, gordão? Tu não concordava na época também. Se eu caçar Twitch seu, eu vou achar” |
| 00:58:31 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Host × comu | “Hoje mesmo, ontem, uma galera virou e falou assim:” |
| 01:01:33 | `B24` Leitura em voz alta do próprio post do convidado sobre feminismo mainstream, omissão de socorro e cada cachorr . Voz feminin | “passar a mão” |
| 01:01:33 | `B24` Leitura em voz alta do próprio post do convidado sobre feminismo mainstream, omissão de socorro e cada cachorr . Voz feminin | “Tu não concorda porque tu é homem” |
| 01:01:46 | `B25` Reprodução do vídeo do transporte coletivo: assédio negado, briga do casal no estúdio, chama o guardinha, aume . Voz feminin | “Respeita a mulher, amor” |
| 01:01:58 | `B25` Reprodução do vídeo do transporte coletivo: assédio negado, briga do casal no estúdio, chama o guardinha, aume . Voz feminin | “Você passou a mão na Você passou a mão na bati em cima da mulher que eu vi, mano” |
| 01:04:06 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Convidado × | “Mas e deu sorte porque é os caras que estavam lá” |
| 01:04:37 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Convidado × | “Mas a questão para mim é porque os outros homens não fizeram nada” |
| 01:05:37 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Convidado × | “eu sou uma voz única” |
| 01:05:39 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Convidado × | “Tá vendo o que você acabou de falar? Se fosse a tua filha, se fosse a tua mulher, se fosse a tua irmã” |
| 01:07:51 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Host × conv | “a maioria dos vídeos é fake” |
| 01:07:51 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Host × conv | “Mas tu acha que é a maioria assim desses vídeos denunciando aí?” |
| 01:07:54 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Host × conv | “Claro, porque você tem que ser muito estúpido” |
| 01:09:32 | `B28` Demissão por fazer o L: 40% de multa como custo, ceticismo do convidado e o caso concreto trazido pelos hosts  . Host × conv | “um amigo dele do físico turismo foi mandado embora do Magalu por conta disso” |
| 01:09:59 | `B28` Demissão por fazer o L: 40% de multa como custo, ceticismo do convidado e o caso concreto trazido pelos hosts  . Host × conv | “Isso falaram para ele” |
| 01:12:38 | `B29` Demissão é cara no Brasil: o gerente decide quem sai e a meritocracia morre . Host pergunta sobre manipulação de parlamentar | “Você não acha que a manipulação desses parlamentares nas redes sociais, esses caras não?” |
| 01:12:47 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia . Host pergunta sobre manipulação de parl | “da empresa pro funcionário, vai ser do consumidor pra empresa” |
| 01:14:59 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia . Disputa sobre **quem** é o manipulado:  | “Esse cara é manipulado, velho” |
| 01:15:10 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia . Disputa sobre **quem** é o manipulado:  | “Ideologia funça na cabeça do cara” |
| 01:15:12 | `B30` Doação de empresário a político é investimento feito no sapatinho, não filantropia . Disputa sobre **quem** é o manipulado:  | “Não é não. Quem é manipulado sabe quem é? Quem é manipulado é o pessoal que tá olhando aqui de fora” |
| 01:16:39 | `B32` Contra os boicotes: o pequeno comerciante, o pedinte profissional, o ateu de internet e a doação prometida no  . Convidado c | “Gente, vocês não podem fazer essas coisas, mano” |
| 01:17:19 | `B32` Contra os boicotes: o pequeno comerciante, o pedinte profissional, o ateu de internet e a doação prometida no  . Convidado c | “por causa do filha da [ __ ] que é que é que é pedinte profissional, você deixa de doar?” |
| 01:17:49 | `B32` Contra os boicotes: o pequeno comerciante, o pedinte profissional, o ateu de internet e a doação prometida no  . Embate mora | “Ai, eu vivi para ver os cristãos não do cadê você, ô filha da [ __ ] que não tava doando” |
| 01:21:27 | `B34` acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood: aposta no modelo  . Host alerta | “se fosse a direita puxando a mesma regulamentação sem mudar uma vírgula, você seria contra” |
| 01:21:50 | `B34` acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood: aposta no modelo  . Host alerta | “Super a favor da gente acabar com essa [ __ ] de YouTube” |
| 01:22:28 | `B34` acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood: aposta no modelo  | “mas eu fui aonde fez isso e lá resolveu” |
| 01:22:38 | `B34` acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood: aposta no modelo  | “Nós temos que ter as nossas opiná não tinha um problema” |
| 01:22:46 | `B34` acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood: aposta no modelo  | “Não vem com essa não” |
| 01:22:47 | `B34` acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood: aposta no modelo  | “Opa. Lógico que tinha, [ __ ] Lógico que tinha, pô” |
| 01:28:21 | `B36` Eu voltei amando muito mais o meu país + reforma eleitoral estilo ditador do Brasil por um dia . Host tenta reposicionar o d | “Talvez is ten que um passo além assim, sabe? Porque sim, o político é um problema, mas será que o problema não é o político não é um problema” |
| 01:28:27 | `B36` Eu voltei amando muito mais o meu país + reforma eleitoral estilo ditador do Brasil por um dia . Host tenta reposicionar o d | “Os políticos corruptos são um problema” |
| 01:29:59 | `B36` Eu voltei amando muito mais o meu país + reforma eleitoral estilo ditador do Brasil por um dia | “minha mina fica [ __ ] quando eu falo isso, porque ela fala que isso daí é a morte da democracia” |
| 01:30:13 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação | “Todos os problemas desse que você falou, é porque o dinheiro manda na política, cara” |
| 01:30:13 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . Choque central de tese: Chin | “Não manda não, cara. Se tu tem um país que consegue separar o poder econômico do poder político, você resolve todas essas paradas” |
| 01:30:44 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . Choque central de tese: Chin | “Aqui no Brasil o dinheiro manda na política” |
| 01:33:17 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação | “é que só o cara da grana que entrar” |
| 01:33:20 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação | “Nos anos 80 eu concordava com você. Antes da internet eu concordaria com você. Hoje não” |
| 01:33:33 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . Discordância factual sobre h | “Mas isso foi só nessa última eleição” |
| 01:33:36 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . Discordância factual sobre h | “não. Pen tem duas eleição” |
| 01:33:36 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . Discordância factual sobre h | “No máximo negão” |
| 01:33:41 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . Discordância factual sobre h | “eu acho que até antes de 2018 já tinha gente se elegendo, mas 2018 foi mais forte” |
| 01:34:59 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . Convidado propõe teto de R$  | “Podia ser R$ 100, os mesmos R$ 100 que ele falou” |
| 01:34:59 | `B37` o dinheiro manda na política: Banco Master, doações no TSE, fundão eleitoral e teto de doação . Convidado propõe teto de R$  | “Estaria errado, mano. Estaria errado porque é um o dinheiro público ele não é pro político” |
| 01:35:13 | `B38` Analogia do condomínio: dinheiro público pagando o material de campanha dos candidatos a síndico . Ironia sobre o ponto de c | “Os cara falou finalmente um ponto que isso concordar” |
| 01:35:17 | `B38` Analogia do condomínio: dinheiro público pagando o material de campanha dos candidatos a síndico . Ironia sobre o ponto de c | “Não, mas eu concordou em outros aqui” |
| 01:39:57 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . Divergência sobre di | “Tu acha que os Estados Unidos pôs grana na campanha do Flávio?” |
| 01:40:01 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . Divergência sobre di | “Grana não, mas pôs a influência” |
| 01:40:09 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . Divergência sobre di | “Por fora, você acha que eles não mandaram uma grana?” |
| 01:40:50 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . Ceticismo sobre apur | “Ah, mas denunciar e fazer e hoje em dia com STF do jeito que tá” |
| 01:45:36 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Duas hipóteses rivais para a ed | “O Trump mandou ele apagar” |
| 01:45:36 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Duas hipóteses rivais para a ed | “Não, a minha opinião. Apaga porque se o Lula achar ruim, eu vou mandar você vazar” |
| 01:45:39 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Duas hipóteses rivais para a ed | “Não, nada a ver. O problema não é o Lula” |
| 01:45:51 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Conflito factual sobre o nome d | “do Marco Rúbio. Isso é certo e o Milei também favoreceu” |
| 01:45:53 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Conflito factual sobre o nome d | “Marco Rúbio não, mano. Eu vi um outro nome, não foi o Marco Rúbio” |
| 01:47:54 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Triple overlap: quem Trump reco | “ele reconhece ela ou é o Guaidó como presidente?” |
| 01:48:11 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Triple overlap: quem Trump reco | “Com muitas aspas ele perde” |
| 01:48:11 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Triple overlap: quem Trump reco | “Não, perdeu mesmo. Perdeu mesmo” |
| 01:48:21 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Host devolve agressividade vind | “Me perguntou de mandar você tomar no cu aqui no seu programa” |
| 01:48:25 | `B42` Mensagem agressiva do chat lida em voz alta no estúdio e a reação (essa tu mereceu) . Host devolve agressividade vinda do ch | “Mas essa tu mereceu, velho” |
| 01:48:28 | `B42` Mensagem agressiva do chat lida em voz alta no estúdio e a reação (essa tu mereceu) . Host devolve agressividade vinda do ch | “Lá não vou entrar na briga não, que ela tá legal demais, viu?” |
| 01:49:26 | `B43` Venezuela: atas da eleição, êxodo venezuelano × êxodo brasileiro e as intervenções dos EUA no mundo | “Você tem uma grande parte da população de vocês de esquerda é isso, viu, mano?” |
| 01:49:35 | `B43` Venezuela: atas da eleição, êxodo venezuelano × êxodo brasileiro e as intervenções dos EUA no mundo | “Fala isso não, mano” |
| 01:49:44 | `B43` Venezuela: atas da eleição, êxodo venezuelano × êxodo brasileiro e as intervenções dos EUA no mundo . Comparação de êxodos é | “aqui também no Brasil teve um êxodo brasileiro” |
| 01:49:49 | `B43` Venezuela: atas da eleição, êxodo venezuelano × êxodo brasileiro e as intervenções dos EUA no mundo . Comparação de êxodos é | “Não compara” |
| 02:01:09 | `B46` Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  . Host cobra  | “Ô, e parou, negão, esse projeto aí, o que que aconteceu?” |
| 02:09:42 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas . Embate frontal so | “Ah, então a ninguém mais vai poder trabalhar seis dias seguidos” |
| 02:09:48 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas . Embate frontal so | “Não, eu falei:” |
| 02:10:48 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas . Host testa o alin | “tu é defensor da CLT também” |
| 02:10:50 | `B48` Currículo CLT (Drogaria São Paulo, McDonald's) e o argumento contra a escala 6x1 e contra banco de horas . Host testa o alin | “Eu sou defensor do do da flexibilização, não dela” |
| 02:11:22 | `B49` CLT × flexibilização e imposto: Nenhum empresário nesse país paga imposto / Eles repassam imposto; pobre e cla . Choque sobr | “Por lei quem está pagando é o empregador” |
| 02:11:35 | `B49` CLT × flexibilização e imposto: Nenhum empresário nesse país paga imposto / Eles repassam imposto; pobre e cla . Choque sobr | “Ninguém paga. Nenhum empresário nesse país paga imposto. Eles repassam imposto” |
| 02:16:40 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . Host corrige a aritmétic | “Ambos estão ganhando cinco, né?” |
| 02:16:42 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . Host corrige a aritmétic | “Ambos estão ganhando cinco. Mas quem, entre aspas, tá ligado? Tá prosperando mais” |
| 02:17:04 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio | “E isso é um discurso muito de esquerda” |
| 02:17:07 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio | “Ah, então paga melhor pro funcionário” |
| 02:17:13 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio | “É fácil você falar, paga mais, velho” |
| 02:27:27 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia . Host challenge | “se não me engano” |
| 02:32:03 | `B58` Cansaço físico do povo (Sé, da Luz) e o país partido em metades que se acusam de fascismo/elite/PT . Host cobra sinceridade  | “Seja sincero, gordão, com o que eu vou perguntar aqui” |
| 02:32:08 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú . Host cobra sinceridade sobre votou ou n | “Tu foi votar?` →” |
| 02:32:09 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú . Host cobra sinceridade sobre votou ou n | “Claro que eu fui, [ __ ]” |
| 02:32:13 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú . Host cobra sinceridade sobre votou ou n | “Eu pego o comprovando da votação ali no carro, meu” |
| 02:32:29 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “puxar a capivara” |
| 02:32:46 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “Vocês de esquerda puxaram a capivara dos caras de esquerda que não for votar.` →” |
| 02:32:48 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “Eu não vi isso não” |
| 02:33:06 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “Mas esse pessoal tá tudo com o comercial do Itaú garantido, né?` →” |
| 02:33:23 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “Talvez você não faça comercial do Itaú porque tu foi.` →” |
| 02:33:31 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “talvez esse é o seu erro” |
| 02:33:45 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “O cara a hora que chega e fala assim: ‘Ó, mano, ó esse mapa aqui, vamos ver onde tá azul é nós, onde tá vermelho tem que separar mesmo.` →” |
| 02:33:55 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “O mapa não tá mais azul e vermelho.` e” |
| 02:34:42 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “Ninguém fala ninguém, nenhum de esquerda fala que tem que separar o não” |
| 02:35:38 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro . Pressão da audiência pa | “Por que que você não se candidata?` → triplo `Eu não me candidato porque…” |
| 02:37:26 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | “Você não pro meu lado não” |
| 02:37:26 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | “Você você inflama quando você faz esse esse esse confronto” |
| 02:37:46 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | “Mas você não defendeu a hora que o Biruta maior, o Biruta mor, o Biruta líder” |
| 02:37:52 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | “virou no caminhão e falou assim: ‘Tem que petralhar, tem que metralhar essa petralhada.` →” |
| 02:37:56 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | “A gente viu quando essa conversa começou, [ __ ] A gente viu quem começou com essa conversa” |
| 02:38:05 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament . Quem perdeu | “Eu não briguei com nenhum parente meu, [ __ ] Eu não Mas um punhado de bolsonarista brigou comigo, mano.` →” |
| 02:38:26 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | “a culpa é do militante” |
| 02:39:31 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament . Host devolv | “Tu não vê nada também,` →” |
| 02:39:33 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament . Host devolv | “não. Não vi, [ __ ] Da bolha dele” |
| 02:39:36 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament . Host devolv | “não. Eles me manda essas paradas aí” |
| 02:47:25 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Me fala um popular de esquerda antes,` →” |
| 02:47:36 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “não, sem ser Lula e Bolsonaro.` →” |
| 02:47:38 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom | “Leonardo Grandini” |
| 02:47:45 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Disputa sob | “Sem proposta” |
| 02:47:49 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Disputa sob | “Ele pode ter proposta” |
| 02:48:06 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Disputa sob | “Se eu chamar o Pavanato, eu aposto que ele tem um monte de proposta, mas isso não elege.` → host” |
| 02:48:12 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Disputa sob | “umas propostas de merda, velho” |
| 02:48:12 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Disputa sob | “As propostas do Pavanato é acabar com banheiro, é é tirar a mulher trânsito do esporte” |
| 02:49:02 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Espelhament | “Você tá fazendo isso agora” |
| 02:49:04 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Espelhament | “Você literalmente tá fazendo o que eu acabei de falar” |
| 02:49:08 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Espelhament | “Você está sendo popular agora” |
| 02:50:26 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Choque sobr | “Eu aposto com você que vai ser o podcast com menos audiência.` vs” |
| 02:50:54 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Choque sobr | “Não, o debate ele tem muita audiência porque você traz os dois lá.` e” |
| 02:51:14 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Choque sobr | “O povo d sua bolha, meu” |
| 02:51:48 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Convidado c | “Seu podcast hoje ele é tipo um podcast de esquerda.` →” |
| 02:51:51 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Convidado c | “Não, tá dos dois lados.` →” |
| 02:51:53 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Convidado c | “Eu sei que você tá dos dois lados, Rodrigão, mas você é um pou tem proposta.` →” |
| 02:51:58 | `B65` Popular vs. populista: políticos de internet (Pavanato, Grandini, Nicolas, Cleitinho, Cláudio Dantas) e econom . Convidado c | “O cara não tem proposta nenhuma” |
| 02:54:13 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . Divergência | “Cara, se a gente olhar de ontem para hoje, o Brasil tá piorando` →” |
| 02:54:23 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . Divergência | “mas eu acho que não é essa a análise que a gente tem que fazer,` → host” |
| 02:54:25 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . Divergência | “não. Mas essa é a análise que a maioria dos brasileiros vivem” |
| 02:55:53 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . Quem quer m | “Gente querendo morar na Flórida.` →” |
| 02:56:01 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . Quem quer m | “O cara começou a ganhar 30, 40.000 e ele já tá pensando como é que faz para ir comprar uma casa na Flória` →” |
| 02:56:08 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . Quem quer m | “Não, não mudou.` →” |
| 02:56:22 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . Quem quer m | “Tô pensando, tô pensando, Robertinho” |
| 02:57:45 | `B66` Brasil melhora ou piora?: R$ 3.000, quem emigra é pobre, 30 conto nada é seu e o commuting Guianes→Brás→Pedro  . Provocação  | “Hoje que você tá vivendo um outro Brasil, você depila o saco.` →” |
| 02:57:49 | `B67` Break cômico (depilação) + bloco publicitário lido pelo host (Ner) + pelo depois dos 40 . Provocação física/higiene como que | “Não, tá doido?” |
| 02:59:19 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL . Defesa do conv | “Hoje não, Zé” |
| 02:59:21 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL . Defesa do conv | “Eu vou ler só o super chat que tiver de boa, viu?” |
| 02:59:23 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL . Defesa do conv | “Tem que respeitar o convidado, [ __ ]” |
| 03:00:38 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL | “adorou, deu audiência para [ __ ] Deu audiência para [ __ ]` vs” |
| 03:01:04 | `B68` Superchats e a métrica da treta: Michael Douglas, debate Elias Jabur × Christian Lohbauer (Novo), PSOL × PL | “esses dias a gente fez um também com a pessoa do PSOL, um cara do PL, foi chato para [ __ ]” |
| 03:04:13 | `B69` A televisão é culpada: telepolicial, racismo mediático, prisma presídio × terminal Parque Dom Pedro | “a TV é culpada” |
| 03:04:13 | `B69` A televisão é culpada: telepolicial, racismo mediático, prisma presídio × terminal Parque Dom Pedro | “É, eu entendo assim o que você fala, mas antes da TV já tinha racismo para [ __ ] já.` →” |
| 03:04:17 | `B69` A televisão é culpada: telepolicial, racismo mediático, prisma presídio × terminal Parque Dom Pedro | “Lógico, o racismo vai ter desde que o mundo é mundo” |
| 03:08:19 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co . Ceticismo s | “Não, não é pegando no pé dele não, mano” |
| 03:08:20 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co . Ceticismo s | “Que tem coisa errada ali.` vs” |
| 03:08:26 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co . Ceticismo s | “[ __ ] teria que ser uma imbecilidade gigantesca, né?” |
| 03:12:48 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co . Choque de d | “A denúncia começa 2014 assim já tinha grana para [ __ ] Acho que não é 2014 não.` →” |
| 03:12:53 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co . Choque de d | “2014 até 2020 até antes da pandemia.` →” |
| 03:17:31 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “elitizar a democracia” |
| 03:17:36 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Como assim?” |
| 03:17:36 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Onde isso deu certo?” |
| 03:17:36 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Achei desonesto chamar o Banco Master de só um petrolão” |
| 03:26:46 | `B77` Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | “[ __ ] Ficou mesmo parecendo que eu chamei os caras de pilantra.` →” |
| 03:26:47 | `B77` Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | “Eu não entendi assim não” |
| 03:32:24 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . Divergência | “Não, essa até que tá mais ou menos, não tá tão da hora, tá ligado?` →” |
| 03:32:31 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . Divergência | “Mas podia ser mais bonita do que aquilo ali” |
| 03:34:47 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . Host corrig | “Se não tivesse nada disso, cara, a gente poderia est igual foi na PDESA na Venezuela` →” |
| 03:34:59 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . Host corrig | “A gente não chegaria a isso” |
| 03:35:00 | `B78` Petrobras, bomba e subsídio: Lula medida eleitoreira, Eletropaulo/privatização, Ibirapuera, Venezuela de R$ 2  . Host corrig | “mas a gente também não estaria no no seis conto” |
| 03:36:27 | `B79` Intervalo de fome (me bateu uma broca) + RECUSA: por que a Jovem Pan foi boicotada? → Não posso | “Ô, os caras que vem de direita, eles não vem aqui para isso não” |
| 03:36:29 | `B79` Intervalo de fome (me bateu uma broca) + RECUSA: por que a Jovem Pan foi boicotada? → Não posso | “Os que vem aqui para comer é a galera de lá, pô” |
| 03:41:54 | `B82` ENCERRAMENTO: convite para voltar amanhã, treino de Jiu-Jitsu (Gil/Carlão), você é meu comunista preferido e t . Negociação  | “Não, vou levar você lá” |
| 03:41:54 | `B82` ENCERRAMENTO: convite para voltar amanhã, treino de Jiu-Jitsu (Gil/Carlão), você é meu comunista preferido e t . Negociação  | “Não vou treinar não, mas eu vou levar você lá.` →” |
| 03:41:59 | `B82` ENCERRAMENTO: convite para voltar amanhã, treino de Jiu-Jitsu (Gil/Carlão), você é meu comunista preferido e t . Negociação  | “Para de ser fresco, cara.` →” |
| 03:42:15 | `B82` ENCERRAMENTO: convite para voltar amanhã, treino de Jiu-Jitsu (Gil/Carlão), você é meu comunista preferido e t . Negociação  | “eu odeio faixa branca” |

### 3.8 Nao-respostas, recusas e evasivas, em ordem de arquivo

| Timestamp | Contexto no arquivo | Fala verbatim (ASR) |
| :--- | :--- | :--- |
| 00:13:00 | `B06` O Brasil nunca vai virar Venezuela: latrina do mundo + centrão + o Brasil usado como exemplo/experimento lá fo . Escolha do  | “alguma coisa que você fale assim, ah, sei lá, não gosto de falar dele, mas ele é o melhor exemplo aqui” |
| 00:15:42 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, | “Não pode falar que teve fraude nas urnas” |
| 00:15:49 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Golpe em 20 | “O Brasil é uma democracia puljante e as nossas união de dar inveja em qualquer país do mundo” |
| 00:16:00 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Golpe em 20 | “golpe sim/não” |
| 00:16:17 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Resposta pe | “Mas quem sabe sabe por decisão quando o sabe que a decisão solicitou, velho?” |
| 00:16:17 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Resposta pe | “Não, o PL solicitou e o PT solicitou, ambos solicitaram o adiamento do do resultado das eleições” |
| 00:17:06 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Números dos | “35.000 votos só” |
| 00:18:22 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Punição dos | “eles v investigar isso aí agora é o papel da Polícia Federal investigar, mas denúncia é o que não falta” |
| 00:18:50 | `B08` Pergunta frontal: foi golpe nas eleições 2026? teve fraude nas urnas?; guerra dos atrasos (ônibus em Salvador, . Comparação  | “não, negão, não, não” |
| 00:21:03 | `B09` Zanin, as 2 horas para todo o Brasil depois das 5, passou por cima do TSE, a desculpa criada e o debate sobre  | “Aposto que ele fica puto de cobrar e os caras não fazer, tá ligado?” |
| 00:22:45 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  . Posição ced | “Por mim, por mim, na minha opinião, o o PL ainda continua controlando o paísmo” |
| 00:22:49 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  . Posição ced | “Mas mas esse é Não, não é assim também” |
| 00:23:02 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  | “Quem cobra quem dentro do STF?” |
| 00:23:02 | `B10` Senado/PL e o impeachment prometido por 8 anos que não veio; presidente que não apita; doações de campanha ao  . Posição ced | “Quem controla o país?” |
| 00:27:12 | `B11` Lula nadador de braçada, o barramento da indicação de Messias ao STF e a narrativa concorrente do Banco Master . Identidade  | “Flávio. Din Flávio Dini e qualquer um outro desses que fica aí falando, eu sou isso aqui é aquele comunista da chopei também, né?” |
| 00:39:31 | `B15` A Itália em números: supermercado chinês 30% mais barato, cartela de 30 ovos, Coca 2 L, salário mínimo R$ 5.00 . Confirmação | “A população tá saindo na rua na Itália também?” |
| 00:39:49 | `B16` Protestos na Europa: confusão Roma/Madrid; a primeira geração que não sai da casa dos pais antes dos 30; imigr . Confirmação | “Madrid era na Espanha” |
| 00:39:49 | `B16` Protestos na Europa: confusão Roma/Madrid; a primeira geração que não sai da casa dos pais antes dos 30; imigr . Confirmação | “É, é uma outra lá que eu esqueci o nome agora, velho. Me fugiu o nome da outra cidade” |
| 00:45:54 | `B17` A Itália é dos italianos: subemprego nativo, estrangeiros só como donos de negócio, paralelo com a 25 de Março . Qual cidade | “Acho que é Roraãima, que é divisa com a Venezuela” |
| 00:46:01 | `B17` A Itália é dos italianos: subemprego nativo, estrangeiros só como donos de negócio, paralelo com a 25 de Março . Qual cidade | “Tem uma cidade” |
| 00:46:01 | `B17` A Itália é dos italianos: subemprego nativo, estrangeiros só como donos de negócio, paralelo com a 25 de Março . Qual cidade | “Roraima é o estado” |
| 00:50:36 | `B19` Tese empresa estatal tem que dar lucrão: divergência com Tamir, renda universal, transporte chinês que dá prej . Pergunta re | “Como é que uma transportadora vende mais barato que o correio?” |
| 00:50:36 | `B19` Tese empresa estatal tem que dar lucrão: divergência com Tamir, renda universal, transporte chinês que dá prej . Pergunta re | “Me explica essa [ __ ] que eu não consigo entender” |
| 00:56:00 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . Dedução de  | “Aí eu já não posso falar nada porque quem cuida do dinheiro é a Cleid” |
| 00:56:17 | `B22` R$ 3.000 de escola particular para dois filhos (Jamal e Alana), escola pública dos anos 80, dedução no imposto . Dedução de  | “Quero saber nem as contas” |
| 00:57:58 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Oferta de v | “Se eu caçar Twitch seu, eu vou achar” |
| 00:58:02 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Oferta de v | “Posso olhar?” |
| 00:58:17 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Coerência h | “Hoje me mandaram uma par de vídeo do Hadad também falando tal, não concordo” |
| 00:58:29 | `B23` Boicotes pós-eleição: autocrítica sobre Sleeping Giants e Jovem Pan, vídeo do Haddad, coação de motorista de U . Coerência h | “Não concordo com essa de não trazer a galera” |
| 01:06:32 | `B26` Debate sobre o vídeo: ele teria tomado um pau, o mundo mudando por causa de gente chata, birutice dá dinheiro  . Denúncias d | “Assim como viraliza também um monte de gente fingindo que foi mandado embora, tá ligado?” |
| 01:07:12 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Mesma pergu | “Não, que tenha. Eu sou a favor [risadas] de que tenha” |
| 01:07:15 | `B27` Fábricas de viral: página de humor, marca do TikTok/Instagram, denúncias no Ministério do Trabalho, Twitter pa . Mesma pergu | “sou a favor de que tenha” |
| 01:09:59 | `B28` Demissão por fazer o L: 40% de multa como custo, ceticismo do convidado e o caso concreto trazido pelos hosts  . Caso Magalu | “isso falaram para ele” |
| 01:10:00 | `B28` Demissão por fazer o L: 40% de multa como custo, ceticismo do convidado e o caso concreto trazido pelos hosts  . Caso Magalu | “Hã, não, ele conhece o cara, é amigo do cara” |
| 01:10:08 | `B29` Demissão é cara no Brasil: o gerente decide quem sai e a meritocracia morre . Pergunta do chat abandonada no meio (frase tru | “Não, ele perguntou se tem empresas grandes que estão demitindo porque o cara fez o” |
| 01:10:49 | `B29` Demissão é cara no Brasil: o gerente decide quem sai e a meritocracia morre . Recusa nominal explícita | “Eu não eu não quero falar o nome dessa empresa porque eu sei que se eu falar vai est muito na cara quem são os o o os personagens” |
| 01:12:38 | `B29` Demissão é cara no Brasil: o gerente decide quem sai e a meritocracia morre . Resposta tangencial: pergunta sobre parlamenta | “Eu acho que ela vai ser forte, não dentro das empresas, eu acho que ela vai ser forte dentro do do ao contrário” |
| 01:20:26 | `B33` Rede social como teatro/GTA; regra do canal não se fala de política e a seletividade da justiça sobre perfis f . Recusa de r | “Brasileiro não quer ouvir o que o Robertinho falou aqui mais cedo” |
| 01:20:29 | `B33` Rede social como teatro/GTA; regra do canal não se fala de política e a seletividade da justiça sobre perfis f . Recusa de r | “Brasileiro não quer isso” |
| 01:22:38 | `B34` acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood: aposta no modelo  | “Nós temos que ter as nossas opiná não tinha um problema” |
| 01:22:49 | `B34` acaba com YouTube, acaba com Instagram, acaba com Facebook, acaba com Uber, acaba com iFood: aposta no modelo  | “Lógico que tinha. Eu sempre falei, eu sempre falei, falava muito isso na pandemia” |
| 01:42:01 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . Desconhecimento punt | “Ah, não, da empresa eu não sei” |
| 01:42:22 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . Autocorreção sem res | “Não sei se ela chega derretida” |
| 01:42:25 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . Autocorreção sem res | “Sei que nos cata vai para lá” |
| 01:42:26 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . Autocorreção sem res | “Eu não vou lembrar, mano, quem foi o foi na época do do governo Bolsonaro, velho” |
| 01:42:43 | `B40` Interferência internacional na eleição (EUA/Trump, grana × influência) e a China compradora de sucata . Negação sem substitu | “mano, não foi o Ventraub, velho” |
| 01:45:53 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Nome que não vem | “Eu vi um outro nome, não foi o Marco Rúbio, foi uma uma influencer lá, uma cantora, não sei pelo que” |
| 01:46:01 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Nome que não vem | “agora eu não vou lembrar, tá ligado?” |
| 01:46:45 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Pergunta do host devolvida sem  | “Você acha que o Trump leu? Você deixa eu parar tudo que eu tô fazendo aqui, tá ligado?” |
| 01:47:41 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Apelo ao chat em vez de afirmar | “Ó, se eu falar, se eu falar uma, se eu falar uma merda aqui, a galera do chat aí me ajuda, mas se eu não me engano” |
| 01:47:50 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Autodúvida sobre nome (Corina / | “Maria Maria Contio, não, né?” |
| 01:47:59 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Autodúvida sobre nome (Corina / | “Então acho que a Maria que foi a última que concorreu, Guardol” |
| 01:48:03 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Autodúvida sobre nome (Corina / | “Ah, é isso mesmo” |
| 01:48:05 | `B41` Xi, Putin, Marco Rúbio, Milei e a carta de Flávio: quem mandou apagar a palavra presidente . Autodúvida sobre nome (Corina / | “Quando o Juan concorreu” |
| 01:51:31 | `B44` Brasil como paraíso (série na Netflix cujo nome ninguém lembra): sem furacão, sem terremoto . Nome da série não lembrado; au | “como é o nome daquela série?” |
| 01:51:36 | `B44` Brasil como paraíso (série na Netflix cujo nome ninguém lembra): sem furacão, sem terremoto . Nome da série não lembrado; au | “É nosso lar, não é?” |
| 01:51:39 | `B44` Brasil como paraíso (série na Netflix cujo nome ninguém lembra): sem furacão, sem terremoto . Nome da série não lembrado; au | “[ __ ] como é que é o nome?” |
| 01:51:54 | `B44` Brasil como paraíso (série na Netflix cujo nome ninguém lembra): sem furacão, sem terremoto . Nome da série não lembrado; au | “comenta aí, galera” |
| 01:51:56 | `B44` Brasil como paraíso (série na Netflix cujo nome ninguém lembra): sem furacão, sem terremoto . Nome da série não lembrado; au | “Esqueci o nome agora” |
| 01:59:40 | `B45` Antídoto ao boicote contado pelo skate: campeonatos gratuitos no C.E.U. e o patrocínio do Medonho . Data eleitoral não confi | “isso 2016, 2015 acho que teve prefeito, 2016, não lembro agora” |
| 02:02:05 | `B46` Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  . Atribuição  | “não lembro se em 2002 ou um pouco antes” |
| 02:02:13 | `B46` Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  . Atribuição  | “E essa frase diz que nem é dele, mas ele falou, então [ __ ] tá ligado?” |
| 02:04:38 | `B46` Do skate às lives: a pista construída, Cleide como uma espécie de lombarde meu off-estúdio, a frase de Lula e  . Pergunta so | “E você sempre teve esse posicionamento mais à direita na nas redes sociais?” |
| 02:04:40 | `B47` eu só vim descobrir que eu era de direita com Caio Coopolo + o custo físico da rotina na sucata . Pergunta sobre histórico i | “Na moral, mano, eu só vim descobrir que eu era de direita, mano, no dia que eu conversei com o Caio Coopolo” |
| 02:14:30 | `B50` Empreender sem reserva (não tinha R$ 1 guardado) e a gestão financeira da Cleide via pro-labore | “Tudo que você ganha, você passa para ela” |
| 02:14:32 | `B50` Empreender sem reserva (não tinha R$ 1 guardado) e a gestão financeira da Cleide via pro-labore | “Mano, eu não sei” |
| 02:14:36 | `B50` Empreender sem reserva (não tinha R$ 1 guardado) e a gestão financeira da Cleide via pro-labore . Recusa de saber o próprio  | “eu não sei nem quanta a gente paga de imposto e nem quero saber” |
| 02:15:15 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio . Reenquadro para não resp | “Mas acho que essa, eu acho que essa não é a discussão certa. Essa foi a discussão que o sistema colocou” |
| 02:16:12 | `B51` CLT virou subemprego: R$ 3.000 × aluguel/compra, o paga mais fácil de falar e o cenário do prédio | “Você tá vendo alguém que ganha, alguém que ganha bem, que é SLT reclamando, você não vai ver esse cara reclamando” |
| 02:25:18 | `B55` Tarifa zero / passe livre: você paga dobrado e ataque à pauta da esquerda | “Acho a Oosenique Oosenpique, se não me engano, me corrijam aí, ela foi produzida na Noruega ou na Finlândia” |
| 02:27:11 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia | “Tem certeza?, recuo” |
| 02:27:17 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia | “Se até onde eu sei, essa empresa se tornou e é da farmac →” |
| 02:27:21 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia | “bilionária. Não é bilionária assim, ó” |
| 02:27:23 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia | “É da farmacêutica” |
| 02:27:27 | `B56` Canetinha (semaglutida/tirzepatida): Paraguai, assinatura de caneta, patente e royalty da Noruega/Finlândia | “se não me engano, ou é Noruega ou é Finlândia, o negócio assim” |
| 02:31:34 | `B58` Cansaço físico do povo (Sé, da Luz) e o país partido em metades que se acusam de fascismo/elite/PT | “Ó, vem um cara que daqui a pouco virou ministro dizendo assim que já foi prefeito da maior cidade do Brasil e ele diz assim, ó: ‘Não, porque eu acho que é certo boicotar as empresas aí eu acho que é certo.” |
| 02:31:51 | `B58` Cansaço físico do povo (Sé, da Luz) e o país partido em metades que se acusam de fascismo/elite/PT | “Aí agora você tem deputado do lado de cá falando: ‘Não, é isso aí não, não tem que contratar petista não” |
| 02:33:36 | `B59` Embate eleitoral: Tu foi votar?, abstenção, puxar a capivara e o comercial do Itaú | “eu não chamo bolsonarista de fascista (recusa do rótulo) mas” |
| 02:33:43 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “Óbvio que tem” |
| 02:33:43 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “Você sabe que tem” |
| 02:35:43 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “Não, eu acho” |
| 02:35:43 | `B60` Mapa azul/vermelho e separatismo; Trump bombardeia o Brasil; vídeo inexistente de Flávio Bolsonaro | “Eu não me candidato” |
| 02:39:50 | `B62` Confronto com Rodrigão sobre quem começou a escalada (tem que metralhar essa petralhada) e a tese do livrament | “Eu não quero, eu eu não gosto de falar o nome das pessoas que tão que tem projeto social” |
| 02:39:58 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “Que tu acha do Pavanato?)” |
| 02:40:00 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “Pera aí, eu não quero falar das pessoas que t projeto social. (interrompendo a pergunta” |
| 02:40:09 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “Como é que você que tem um projeto social e aí você percebe o momento de birutice das pessoas, tá ligado?” |
| 02:41:22 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “Eu não vou falar quem é e não vou falar qual o projeto social dele, porque eu não quero que ninguém vá zoar ele” |
| 02:41:26 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “Mas os meus seguidores vão saber de quem eu tô falando, porque eles me ajudaram” |
| 02:42:33 | `B63` Evasiva longa: recusa nominal do influenciador antiabortista com projeto social que ele ajudou via Pix | “Teve uns outros lá que eu não não lembro o nome de todo mundo lá que nem todo mundo eu sigo, não sei o nome, tá ligado?” |
| 03:09:18 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Você chegou a ver a denúncia do Ministério Público? →” |
| 03:09:20 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Não, eu só vi só ele explicando lá. → e só depois” |
| 03:09:46 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “É, eu não lembro se faz dois anos que eu saí da PAN” |
| 03:09:46 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Agora eu não lembro se foi com a Deolane ou se foi com o próprio Carian em 2024, porque eu acho que em 2024 eu ainda tava na Pan, mano. → correção do host” |
| 03:09:46 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Não, nós estamos em 26” |
| 03:10:43 | `B71` CASO CARIANI: monetização/1 milhão, empresa de química, denúncia do MP + Gaeco, sócia retirada, pena 8/15 e co | “Eu tava lendo a denúncia hoje do Ministério Público, tem são cinco pessoas citadas, né?” |
| 03:13:19 | `B72` Superchat Zé Figueira sobre cortar relações; doutrina do eu viro a página e acabou e a bolha do meteoro | “Não tô falando cortar relações assim, ó” |
| 03:17:31 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “elitizar a democracia” |
| 03:17:36 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Como assim?” |
| 03:17:53 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Eu não acho que tem que ter campeonato de quem é o mais corrupto” |
| 03:18:18 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “E o que que ele falou da educação?” |
| 03:18:18 | `B74` Superchats pagos (R$ 50): elitizar democracia?, Banco Master × petrolão, pena de morte/prisão perpétua, escola | “Eu não entendi” |
| 03:29:24 | `B77` Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | “com isso até entrar um um não é diretor, a gente chamava de outro nome” |
| 03:29:28 | `B77` Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | “o administrador” |
| 03:29:28 | `B77` Mal-entendido dos pilantras europeus + estatal que dá lucro: cano que vaza, burocracia, pista de skate e hospi | “É, mas tinha um nome específico que a gente chamava, tinha uma que era maior legal, petista até umas horas, ela esqueci o nome dela” |
| 03:36:42 | `B79` Intervalo de fome (me bateu uma broca) + RECUSA: por que a Jovem Pan foi boicotada? → Não posso . superchat lido ao vivo, de | “Zé Figueira, Alessandro, por que a Jovem Pan foi boicotada?” |
| 03:36:45 | `B79` Intervalo de fome (me bateu uma broca) + RECUSA: por que a Jovem Pan foi boicotada? → Não posso . superchat lido ao vivo, de | “Pode contextualizar essa história?” |
| 03:36:49 | `B79` Intervalo de fome (me bateu uma broca) + RECUSA: por que a Jovem Pan foi boicotada? → Não posso . superchat lido ao vivo, de | “Tentei encontrar, mas não consegui” |
| 03:36:51 | `B79` Intervalo de fome (me bateu uma broca) + RECUSA: por que a Jovem Pan foi boicotada? → Não posso | “Eu sei, mas não posso” |
| 03:36:53 | `B79` Intervalo de fome (me bateu uma broca) + RECUSA: por que a Jovem Pan foi boicotada? → Não posso | “O Zé também e fun fact, apenas 8% da população brasileira e utiliza Twitter.)” |

### 3.9 Narrativa em primeira pessoa (autobiografia declarada ao vivo)

| Timestamp | Contexto no arquivo | Fala verbatim (ASR) |
| :--- | :--- | :--- |
| 00:01:44 | Episódio próprio com professor de história | “Dia que eu, dia que eu fiz o podcast com ele, eu abri o podcast falando assim, falei:” |
| 00:02:09 | Episódio próprio com feminista | “Uma vez eu fiz um podcast com a Caroline Sardá” |
| 00:02:13 | Histórico editorial | “Sempre quis fazer um podcast com uma F” |
| 00:02:15 | Histórico editorial | “Eu sempre falei isso no meu canal” |
| 00:02:17 |  | “dois lados do rio” |
| 00:02:17 |  | “Eu sempre falo pra galera assim, falo:” |
| 00:02:35 | Metas de plataforma não alcançadas | “eu quero fazer um podcast com a feminista, com um com uma transa não consegui, velho” |
| 00:04:23 | Posição política própria testada por convidado | “eu falei para ele que eu era que eu era um defensor de sindicato” |
| 00:06:42 | Origem do seu método comercial | “Foi. Deus botou ele no meu caminho” |
| 00:07:09 | Origem do seu método comercial | “Ele era da sucata e ele ensinou, ele me ensinou a fazer negócio” |
| 00:07:15 | Origem do seu método comercial | “Ele foi muito legal comigo” |
| 00:11:44 | Antiguidade digital | “Eu tô na internet desde 2006, acho que desde 2006, vamos dizer assim” |
| 00:12:26 | Atrito com a própria audiência de direita | “A gente e o pessoal de direita fica bravo comigo quando eu falo isso” |
| 00:15:45 | Exposição a mensagens de fraude | “Hoje eu recebi várias mensagens no WhatsApp falando que foi golpeas” |
| 00:27:33 | Marca pessoal de conduta | “Eu jogo limpo com os meus seguidor, eu não inflamo biruta, eu jogo limpo com os meus seguidores” |
| 00:27:40 | Monetização/relação com inscritos | “Eu até eu até zoo, né, que eu falo:” |
| 00:27:43 | Monetização/relação com inscritos | “Ele manda super chat de 30 conos para dizer que eu tô errado, tá [risadas] ligado?” |
| 00:27:53 | Postura na live da apuração | “eu só vou acreditar quando eu fizer a live da apuração e der que ele ganhou” |
| 00:28:14 | Postura na live da apuração | “Você segurou isso aí, o segundo turno ali” |
| 00:28:26 | Custo de narrar contra a bolha | “Isso deixou muita gente [ __ ] quando eu falei isso” |
| 00:28:29 | Recomendação pública feita ao candidato adversário | “que ele pegue o carro dele e vá direto no STF e apazigue com quem faltou apaziguar” |
| 00:31:18 | Atuação cívica (vacina) e atrito familiar | “E eu sou o cara que não só se vacinou como fez campanha” |
| 00:31:22 | Atuação cívica (vacina) e atrito familiar | “Tá vendo como eu vou às vezes contra meu filho?” |
| 00:31:31 | Atuação cívica (vacina) e atrito familiar | “Eu fiz campanha, tá ligado?” |
| 00:31:32 | Atuação cívica (vacina) e atrito familiar | “Na na na na época da vacinação” |
| 00:31:45 | Rotina de reação à mídia | “Mas quando eu vi o jeito que a campanha foi, quando eu, ô, eu, eu reajo a Globo quase todo dia” |
| 00:32:06 | Diagnóstico sobre assessoria | “no PT não tem tanto, não tem tanto assessor como tem na Globo, velho” |
| 00:32:53 | Previsões públicas sobre o resultado | “para ele ter essa corrida mais tranquila, lá no STF, ele já tinha apaziguado com alguém” |
| 00:33:06 | Previsões públicas sobre o resultado | “bater na porta da Globo, perguntar quanto custa essa bunda” |
| 00:33:41 | Público que o assiste e se irrita | “A o pessoal que me assiste ficava puto porque eles tinham essa visão que você falou” |
| 00:34:07 | Custo de vida pessoal | “Eu eu sozinho, eu sozinho consumo R$ 70 de feira toda semana” |
| 00:34:14 | Custo de vida pessoal | “Sabe o que que é R$ 70 de feira numa semana?” |
| 00:36:45 | Viagem à Itália como prova de tese | “É, na Itália eu fiquei puto num dia que eu fui no mercado e foi o dia que me deu o maior BAC assim, né?” |
| 00:36:51 | Autoimagem linguística | “Porque eu [ __ ] mano, eu sou doidão, tá ligado?” |
| 00:37:00 | Autoimagem linguística | “Pelo menos o inglês meia boca que é o meu, dois meia boca falando” |
| 00:38:37 | Viagem à Itália como prova de tese | “Eu me diverti convertendo porque eu somei com o Brasil e vi que eu tava pagando mais barato” |
| 00:40:13 | Método de aprendizagem e produção de conteúdo | “E aí eu fui pela política, tá ligado?” |
| 00:40:35 | Método de aprendizagem e produção de conteúdo | “Que eu até fiz um tweet brincando com isso” |
| 00:42:00 | Autoria de vídeo próprio sobre refugiados | “que eu fiz até o vídeo sobre o um barco de bronze enorme, uma que um que um refugiado fez, tá ligado?” |
| 00:43:11 | Detalhe da viagem | “Fiquei no centrão de Roma e só fui pra periferia para andar de skate” |
| 00:49:33 | Divergência pública com outro criador | “até quando eu fiz o podcast com o Tamir, ele não concorda comigo” |
| 00:51:15 | Currículo comercial (e-commerce/sucata) | “Eu vendi a shape” |
| 00:51:17 | Currículo comercial (e-commerce/sucata) | “Eu sei o que é ir vender shape, entregar shape nos correios” |
| 00:51:24 | Currículo comercial (e-commerce/sucata) | “Eu sei o que é entregar eh coisa que eu vendia na sucata nos correios” |
| 00:55:01 | Situação escolar da família e origem de classe | “os meus dois filhos hoje estudam em escola particular” |
| 00:55:01 | Situação escolar da família e origem de classe | “eu pago hoje R$ 3.000” |
| 00:55:16 | Situação escolar da família e origem de classe | “[ __ ] mano, eu estudei nos anos 80” |
| 00:55:31 | Situação escolar da família e origem de classe | “Eu não fiz faculdade porque eu não quis” |
| 00:56:00 | Organização financeira do casal | “quem cuida do dinheiro é a Cleid” |
| 00:56:11 | Organização financeira do casal | “A melhor coisa que eu fiz minha vida foi foi ter deixado a Cleade a parte do dinheiro” |
| 00:56:17 | Organização financeira do casal | “Pode perguntar para ela” |
| 00:57:47 | Boicote sofrido pelo próprio canal | “Porque a [ __ ] do petista tava achando lindo quando os caras tava tentando boicotar meu canal, quando o Sleeping Giants fodeu a Jovem Pan e eu vi gente ser mandado embora” |
| 00:58:37 | Tentativa de cancelamento prévio à vinda ao podcast | “Eu, olha o Twitter dele antes, olha falando das feministas” |
| 00:58:48 | Tentativa de cancelamento prévio à vinda ao podcast | “Vamos debater sobre ele, que eu duvido se você não vai concordar comigo” |
| 00:58:55 | Papel de agenciador de pautas alheias | “O próprio próprio o próprio Breno também” |
| 00:58:57 | Papel de agenciador de pautas alheias | “Eu falei para ele levar o Monarque lá” |
| 01:00:20 | Autoria de texto lido ao vivo (com autocrítica de ortografia) | “Vamos ver o que que o negão escreveu” |
| 01:00:54 | Autoria de texto lido ao vivo (com autocrítica de ortografia) | “Tenho quase certeza que eu escrevi omissão errada” |
| 01:01:46 |  | “Respeita a mulher, amor” |
| 01:04:11 |  | “Tu não concorda porque tu é homem” |
| 01:04:37 | Legitimidade por experiência de classe | “porque eu já vi, gordão, pego o transporte público desde que nasci, mano, tá ligado?” |
| 01:05:34 | Autodefinição de dissidência | “Eu sou uma fosse” |
| 01:05:37 | Autodefinição de dissidência | “eu sou uma voz única” |
| 01:07:33 | Monetização de conteúdo alheio no Twitter | “Twitter paga, paga e paga bem, gordão” |
| 01:07:40 | Monetização de conteúdo alheio no Twitter | “Você só precisa pegar o vídeo de outro lugar, fazer um texto e eh do tipo assim, ó” |
| 01:08:43 | Prática de caça a conteúdo | “Eu peguei um vereador lá de Mogi fazendo isso, cara” |
| 01:09:02 | Exposição legal/empregatícia própria | “Você já teve você já assinou a carteira de alguém?” |
| 01:09:07 | Exposição legal/empregatícia própria | “Quanto custa para você mandar embora alguém sem ser por justa causa?” |
| 01:09:10 | Exposição legal/empregatícia própria | “40% de multa” |
| 01:09:59 |  | “Isso falaram para ele” |
| 01:13:16 |  | “Eu falo isso pros meus seguidores, eu falo pros moleques, eu falo: ‘Ó, tu entrou numa empresa, você deixou de ser gente” |
| 01:15:54 |  | “Quando ela ficou grávida da Alana, mais de uma vez foi eu e Jamal lá para dar alguma coisa que ela tinha pedido para levar ou quando ela faltava para levar um atestado, qualer coisa do tipo” |
| 01:16:00 |  | “Nego achava que eu trabalhava lá dentro, ficava os advogados lá em frente, ó” |
| 01:16:06 |  | “Quer quer processar empresa?” |
| 01:16:07 |  | “Toma meu cartão aqui, ó” |
| 01:16:11 |  | “Se eu fosse advogado, eu estaria distribuindo panfleto, tá ligado?” |
| 01:16:19 |  | “Então vai explodir sim de denúncias” |
| 01:16:59 |  | “Eu eu tenho 23 anos de sucata” |
| 01:17:41 |  | “Por isso eu acho errado, por isso eu sou contra” |
| 01:19:33 |  | “Você no canal Eu sou seu pai tem uma regra” |
| 01:19:35 |  | “Eu criei essa regra por causa dos meus seguidores” |
| 01:19:42 |  | “Mesmo agora nesses últimos 15 dias que Nego só queria falar sobre isso, eu falava, eu trazia qualquer pauta de política e falava assim, ó, aqui nós vamos falar só da parte comportamental” |
| 01:21:13 |  | “O problema é que a justiça normalmente quando cata a desgraça do perfil que tá fazendo um monte de coisa errada, ela só faz quando é conveniente para ela” |
| 01:24:43 |  | “E o celular fosse só a [ __ ] de um celular, porque eu fui pra Itália e vi isso lá o no Brasil, o celular é uma joia” |
| 01:26:37 |  | “pô. Não seria [ __ ] Eu gastei 5.000 para não usar óculos, ó” |
| 01:27:00 |  | “Eu consegui ela pela metade para ser, mano” |
| 01:28:04 |  | “Eu voltei com ódio de político, velho” |
| 01:28:10 |  | “Voltei com ódio de gente, mano, que que ganha dinheiro em cima da raiva das outras pessoas, velho” |
| 01:36:26 |  | “De semana de terça-feira da semana da da semana passada para cá, eu comecei a fazer ela no TikTok” |
| 01:36:37 |  | “A feira, a feira minha é de terça-feira, tá ligado?” |
| 01:37:03 |  | “Passou um inscrito, aí falou assim: ‘Pô, mano, pô, que da hora ver você aqui, não sei o que, posso tirar uma foto?’ Tirei a foto com o cara” |
| 01:37:23 |  | “E ele me achou no TikTok, porque eu tenho um TikTok que eu nem trabalhava” |
| 01:37:40 |  | “Aí naquele dia, mano, naquele dia eu abri uma live no TikTok ao mesmo tempo que eu já fazia no Instagram, mas no Instagram eu deixo só meia hora que é pra galera vir” |
| 01:37:53 |  | “Peguei essa ideia do Monarque” |
| 01:38:01 |  | “Só que no meu caso, o Twitter não deu muito certo, aí eu fiz com Instagram” |
| 01:38:58 |  | “E aí, tipo, mas mano, eu já cheguei a botar 3.000 pessoas lá, velho” |
| 01:39:04 |  | “E no YouTube eu faço com 1600, 2000” |
| 01:39:25 |  | “Mas amanhã, ó, num dia eu fiz live com 3.000 pessoas, no outro dia eu fiz com 50” |
| 01:39:36 |  | “É, ele faz tudo para você não jogar a galera fora do aplicativo” |
| 01:42:58 |  | “É por isso que eu usou que o TikTok pega ran por causa da China, tá ligado?” |
| 01:52:49 |  | “O problema nosso, mano, o problema nosso, eu eu falei muito essa semana sobre esse negócio dos boicote que eu sempre achei errado, tá ligado?” |
| 01:53:17 |  | “Eu para comemorar, né, que eu tava subindo 1000 inscritos, 2000 inscritos, eu comecei a fazer uns campeonatos de skate lá no Cear Candu, onde eu onde eu andava” |
| 01:53:29 |  | “Era literalmente ali o meu jeito de fazer alguma coisa beneficiente” |
| 01:57:35 |  | “Eu não tenho como pagar isso aqui, velho” |
| 01:57:47 |  | “Falou: ‘Não, [ __ ] eu tô te dando essa merda desse jeito” |
| 01:57:56 |  | “Não, nunca cobrei” |
| 01:57:58 |  | “Nunca cobrei inscrição” |
| 01:58:43 |  | “Eu passei uns 13 anos sem comprar roupa” |
| 01:58:47 |  | “só por conta do medo” |
| 01:58:48 |  | “Se você assiste vídeo antigo meu, hoje você assiste vídeo meu, tô com camiseta da da Grove” |
| 01:59:04 |  | “O Medonho é que sempre, o Medonho sempre me chamou de ativista” |
| 01:59:10 |  | “Eu sempre, eu nunca gostei dessa palavra porque eu acho que a internet queimou essa palavra, tá ligado?” |
| 01:59:17 |  | “E ele sempre falou: ‘Você é ativista para [ __ ] Ele foi o cara que mais me incentivou a eu me candidatar e ele é o cara mais esquerda que eu conheço, tá ligado?” |
| 02:00:10 |  | “Porque gostava ideia que ele falava assim: ‘Mano, você é o cara de direita mais legal que eu conheço” |
| 02:01:17 |  | “eh quando eu começo mesmo, eu começo a fazer lives porque eu não conseguia mais fazer vídeo” |
| 02:03:36 |  | “Algumas e como eu sempre tive essa coisa meio televisão, ó, o meu horário é das 2as às a às 4, tá ligado?” |
| 02:04:09 |  | “E a Cle fala assim: ‘Mano, isso daqui é o nosso ganhapão” |
| 02:04:15 |  | “Minhas primeiras lives depois que eu terminei a pista foram dentro da minha perua” |
| 02:04:28 |  | “Triplicou o meu o meu a o meu material triplicou, mas eu não tinha para quem vender” |
| 02:05:58 |  | “Eu quando trabalhei na sucata, houve um tempo da minha vida em que eu não tinha Natal, eu não tinha Ano Novo, eu não tinha feriado, às vezes eu não tinha domingo” |
| 02:07:07 |  | “Para eu deixar o jamal 7 horas da manhã na moca, eu tinha que sair de casa 4:30, 15 para 5, velho” |
| 02:07:20 |  | “Dormia 6 horas” |
| 02:07:41 |  | “Eu tava falando pro pro Rodrigo, eu trabalhei na Drogaria São Paulo por três meses, foi meu primeiro emprego” |
| 02:07:50 |  | “5 por do Eu entrava, se eu não me engano, era 1 hora, saía 9 horas” |
| 02:07:59 |  | “No McDonald's eu passei 5 anos, eu entrava às 11:30 da manhã, eu tipo assim, eu entrava e já almoçava, porque eu ficava essa primeira meia hora, era o brecava, né?” |
| 02:13:26 |  | “Eu não tinha R$ 1 guardado” |
| 02:14:05 |  | “Quando a, quando a Cleid vem trabalhar comigo, porque como a Cleade vem do privado, Cleade fez e curso de administração, contabilidade e tal, a cabeça dela funciona diferente da minha” |
| 02:14:19 |  | “é. A minha cabeça é de artista, tá ligado?” |
| 02:14:47 |  | “Não, ela fala assim, ó, você, esse aqui é seu prolabore” |
| 02:14:59 |  | “Ela tem, ela tem o prolabore dela, eu tenho o meu prolabore” |
| 02:15:39 |  | “De lá eu saí pro Ferro Velho” |
| 02:15:43 |  | “Eu tive um ódio da CLT porque eu comecei a ganhar muito mais em menos tempo” |
| 02:16:52 |  | “Porque eu tô falando entre aspas, porque o um, se der uma merda, ele tá guardando dinheiro, né?” |
| 02:16:55 |  | “Um um tem a eu tenho a minha Cleade, então hoje eu sou, entre aspas, também CLT” |
| 02:20:33 | Conquistas recentes | “Qualidade de vida mudou” |
| 02:41:40 | Fã confesso de adversário | “Mas eu sou super fã dele porque eu gosto das ideias dele, só que eu sei separar as coisas” |
| 02:44:05 | Autoridade nominal | “Assim como um dia um antihorário me ajudou para [ __ ] sabendo das minhas posições políticas” |
| 03:05:53 | Pai ensinando sobre racismo | “Ó, nunca mais faça isso, porque a rua que ele subiu, a rua é meio escura` / `Falei:” |
| 03:06:48 |  | “Mano, você quer, você quer vencer 50% do racismo que possa um dia acontecer com você?” |
| 03:21:27 | Autodepreciação | “Canal do negão” |
| 03:21:27 | Autodepreciação | “Eu sou seu pai.`” |
| 03:23:09 | Negociação com a esposa | “Então demorou, vou ficar mais dois meses” |
| 03:23:42 | Rotina de estúdio | “Eu quero trabalhar menos, vocês querem que eu trabalho mais, mano?” |
"""

NARRATIVA["MATRIZ_ADMIRALTY"] = """### 4.1 Gabarito de classificação usado nesta matriz

* **A1** — fato provado por 3 vértices (testemunhal + documental + contexto) e por, no mínimo, duas fontes documentais independentes nomeadas.
* **B2** — provado no essencial, com lacuna de grau, de recorte temporal ou de atribuição que não chega a infirmar a alegação.
* **C3** — parcialmente verdadeiro: o núcleo fático existe, mas a cifra, o órgão, o ano ou o nexo causal alegados estão errados.
* **D4** — alegação verossímil cuja prova documental não foi localizada nesta investigação (nem confirmada, nem refutada).
* **E5** — alegação de autoria, de vínculo ou de fato pretérito sem registro público correspondente localizado.
* **F6** — afirmativa refutada por fonte documental primária (lei, autos, balanço oficial).
* Tags de veredito: 🟢 provado · 🟡 parcial · 🔴 refutado · ⚪ não localizado · 🔵 contexto/atribuição.
* **Coluna V1** é sempre o arquivo local (transcript ASR), com o segundo exato em que a fala ocorre; **V2** é a fonte documental nomeada; **V3** é o contexto histórico-institucional, que nas linhas A1 traz no mínimo duas fontes distintas.

### 4.2 Matriz probatória das alegações (33 linhas, ordem de arquivo)

| # | Alegação e âncora | V1 — Testemunhal (arquivo ASR) | V2 — Documental (fonte nomeada) | V3 — Contexto histórico-institucional | Classe | Veredito |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| 01 | Não houve fraude nas urnas em 2026 | `[00:15:42]` "Não pode falar que teve fraude nas urnas." | TSE (29/10/2026) | Balanço oficial do TSE; ConJur 26/10/2026; PF (balanço Eleições 2026) | A1 | 🟢 |
| 02 | O "zico" foi a decisão de Zanin | `[00:16:10]` "o que zicou na verdade foi a decisão do do Zanin" | G1 (25/10/2026) | Rcl 101.673 do STF; Agência Brasil 25/10/2026; DW 25/10/2026 | B2 | 🟡 |
| 03 | Zanin "passou por cima do TSE" | `[00:19:39]` "ele passou por cima do TSE, entendeu?" | Nunes Marques (decisão 18h, 25/10/2026) | CF art. 102 e art. 121; ConJur 26/10/2026; Poder360 25/10/2026 | C3 | 🟡 órgão trocado: Zanin é ministro do STF |
| 04 | 35.000 votos após as 17 h | `[00:17:04]` "Teve 35.000 votos depois das 5 horas da tarde." | TSE (balanço 29/10/2026) | ConJur 26/10/2026; Agência Brasil 26/10/2026 | A1 | 🟢 34.393 oficiais = 0,026% dos votos |
| 05 | 20 ônibus não saíram em Salvador | `[00:17:52]` "foram 20 ônibus que que não saíram." | Procon-BA (25/10/2026) | G1 BA 25/10/2026; Folha 25/10/2026; Tribunona Norte 25/10/2026 | C3 | 🟡 o fato existe; a cifra é 27x menor que a apurada (544) |
| 06 | Ricardo Nunes boicotou a eleição | `[00:18:16]` "o Ricardo Nunes também boicotou as eleições ali no começo" | CNN Brasil (27/10/2026) | Folha 25/10/2026; ConJur 25/10/2026; Câmara Municipal de SP | D4 | ⚪ há denúncia e impeachment protocolado, não boicoto julgado |
| 07 | PL e PT pediram o mesmo (adiamento) | `[00:16:17]` "o PL solicitou e o PT solicitou, ambos solicitaram o adiamento" | Exame (27/10/2026) | G1 25/10/2026; Agência Brasil 25/10/2026; TSE (nota 29/10/2026) | A1 | 🟢 ambos pediram, com escopos e objetos distintos |
| 08 | No 1º turno "foi tudo certinho" | `[00:16:08]` "No o zicou foi no segundo turno." | TSE (08/10/2026) | MPF/PGR 08/10/2026; TSE Fato ou Boato 06/10/2026; PF (balanço) | B2 | 🟡 sem fraude sistêmica, mas houve travamento do painel e anulação de 274.411 votos |
| 09 | Resultado: Lula reeleito, Flávio derrotado | `[02:32:03]` bloco de fechamento do 2º turno | TSE (resultados 25/10/2026) | Câmara Notícias 25/10/2026; G1 25/10/2026; Rádio Senado 25/10/2026 | A1 | 🟢 64.256.232 (51,79%) x 59.826.041 (48,21%); abstenção 19,22% |
| 10 | Teve vínculo empregatício com a Jovem Pan | `[03:09:38]` "eu acho que em 2024 eu ainda tava na Pan" | Revista Oeste (19/02/2022) | Jovem Pan (grade de programação); EG News 29/10/2026 | E5 | ⚪ sem contrato, entrada ou saída localizados; aparece como convidado recorrente |
| 11 | O boicote à Jovem Pan gerou demissões | `[00:57:47]` "quando o Sleeping Giants fodeu a Jovem Pan e eu vi gente ser mandado embora" | Intercept (13/02/2023) | Nexo 11/01/2024; R7 31/10/2026 | A1 | 🟡 prejuízo de R$ 838 mil, condenação da Sleeping Giants e cortes anunciados em 30/10/2026 |
| 12 | Houve demitidos por motivo político em empresa não nomeada | `[01:10:49]` "Eu não quero falar o nome dessa empresa" | (sem fonte documental) | O Globo 29/10/2026; Nexo 30/10/2026; ConJur 28/10/2026 | D4 | ⚪ alegação irrefutável por construção: o próprio falante bloqueia a verificação |
| 13 | Demitido do Magalu por ter feito o L | `[01:09:54]` "Ele foi mandado embora do Magalu porque ele fez o L." | (sem fonte documental) | Nexo 30/10/2026; Folha 01/11/2026; O Globo 29/10/2026 | E5 | ⚪ não localizado; cadeia de prova é de ouvir-dizer (`[01:09:59]`) |
| 14 | Houve encenação de demissões para viralizar | `[01:06:32]` "viraliza também um monte de gente fingindo que foi mandado embora" | (sem desmentido localizado) | Aos Fatos; Comprova; TSE Fato ou Boato; Estadão Verifica | D4 | ⚪ hipótese não comprovada e também não refutada no período |
| 15 | As denúncias ao Ministério do Trabalho aumentaram | `[01:15:30]` "aumentaram as denuncias do Ministerio do Trabalho" | gov.br/MTE (29/10/2026) | Folha 01/11/2026; ConJur 28/10/2026; Agência Brasil 29/10/2026; Nexo 30/10/2026 | A1 | 🟢 4.300 denúncias em 3 dias no MTE; 1.143 no MPT = 37% de todo 2026 |
| 16 | A União Química é a maior doadora de Flávio | `[01:30:49]` bloco de doações | DivulgaCand/TSE (22/10/2026) | Metrópoles 01/10/2026; Poder360 23/10/2026; Estadão 18/03/2021 | C3 | 🟡 doou R$ 500 mil; a liderança individual era de Eloi Vitorio Marchett (R$ 2 mi) |
| 17 | O cunhado de Vorcaro doou 3 mi e 2 mi | `[01:32:11]` "Doou 3 milhões, 2 milhões." | CNN Brasil (14/01/2026) | Pública 14/01/2026; DivulgaCand/TSE | C3 | 🟡 valores corretos (R$ 5 mi de Fabiano Zettel), ano errado: são de 2022 |
| 18 | O maior doador de Lula é o mesmo de Flávio | `[01:31:26]` "a maior doação e R$ 500.000, que o mesmo cara que doou pro Lula doou pro Flávio Bolsonaro" | Folha (09/09/2026) | Estadão 08/09/2026; G1/RS 09/09/2026; DivulgaCand/TSE | A1 | 🟢 Erasmo Carlos Battistella (Be8) doou R$ 500 mil a cada campanha |
| 19 | "O dinheiro manda na política" | `[01:30:49]` feixe completo de doações | TSE (prestação de contas) | Lei 9.504/1997 art. 24; Estadão 08/09/2026; Poder360 02/10/2026 | B2 | 🟡 tese explicativa com suporte parcial: R$ 61,7 mi em doações de pessoas físicas |
| 20 | Rubio e Milei favoreceram Flávio | `[01:45:51]` bloco internacional | Folha (01/10/2026) | Folha 31/10/2026; EG News 29/10/2026; Congresso em Foco 30/10/2026 | C3 | 🟡 Milei endossou nominalmente; Rubio declarou "não facilitamos nada" |
| 21 | "Apagaram" a palavra presidente na carta nos EUA | `[01:44:46]` bloco da carta | Poder360 (29/10/2026) | Folha 28/10/2026; O Globo 28/10/2026; UOL/Hugo Gloss 29/10/2026 | A1 | 🟢 três versões em uma hora; "presidente eleito" virou "líder do Brasil" |
| 22 | Rombo do Master entre 60 e 80 bi | `[03:17:42]` valor lido de superchat, não fala do convidado | piauí (30/01/2026) | Agência Brasil 14/07/2026; BBC 25/11/2025; G1 18/11/2025 | C3 | 🟡 rombo apurado é R$ 83,2 bi; a faixa alegada fica abaixo e é de origem não local |
| 23 | Petrobras perdeu 6,2 bi por corrupção | `[03:17:36]` comparação lida e comentada na mesa | Agência Brasil (22/04/2015) | O Globo 22/04/2015; InfoMoney 22/04/2015 | A1 | 🟢 R$ 6,19 bi de perda por corrupção no balanço de 2014; as baixas totais foram R$ 50,8 bi |
| 24 | "Não conseguiu indicar o Messias pro STF" | `[00:24:57]` "Não conseguiu indicar o Messias pro STF." | Senado Federal (29/04/2026) | G1 01/04/2026; ConJur 29/04/2026; Folha 29/04/2026; Migalhas 29/04/2026 | C3 | 🟡 houve indicação e aprovação na CCJ (16x11); a rejeição foi no Plenário, 42x34, voto secreto |
| 25 | O centrão barrou Messias para travar o Master | `[00:26:11]` "a gente nao quer que as investigacoes do Banco Master avancem" | Folha (29/04/2026) | Valor 21/05/2026; CartaCapital 21/05/2026; Congresso em Foco 23/09/2026 | B2 | 🟡 provado que a CPI do Master nunca foi instalada (MS 41.085); o nexo causal é hipótese reportada |
| 26 | A Embraer é a terceira maior do mundo | `[02:28:13]` bloco "latrina do mundo" | GAMA (18/02/2026) | AOPA 19/02/2026; Globalair | C3 | 🟡 vale para aviação civil em geral; na executiva, 155 de 854 jatos em 2025 |
| 27 | "500 e tantos parasitas" no Judiciário | `[02:28:13]` cifra do bloco institucional | (sem métrica nomeada) | CNJ; Transparência do Judiciário | E5 | ⚪ não há categoria pública correspondente à cifra |
| 28 | Fundo norueguês: 400 mil por habitante | `[03:19:03]` cifra lida de superchat | NBIM (30/09/2026) | Wikipedia (fundo soberano per capita); Norges Bank | A1 | 🟢 NOK 22.014 bi ≈ US$ 390-400 mil/habitante; é cota contábil, não dividendo pago |
| 29 | Só 8% da população usa X/Twitter | `[03:36:53]` cifra lida de superchat | DataReportal (2026) | X Corp.; IBGE (população) | A1 | 🟢 17,1 milhões de usuários = 8,0% da população total |
| 30 | Tráfico dá pena de 8 a 15 anos | `[03:11:29]` bloco Cariani | Lei 11.343/2006 art. 33 | Código Penal art. 33 (regime fechado); R207 §5 (Band) | F6 | 🔴 a pena é de 5 a 15 anos; "8 anos" é o limiar de regime fechado |
| 31 | O MP pediu para "tirar a sócia" da denúncia | `[03:10:43]` bloco Cariani | R207 Vol. 03 (Band, denúncia) | dossiê R207 §3; TJ-SP (autos) | D4 | ⚪ o MP pediu absolvição de Roseli Dorth por falta de provas, não retirada da denúncia |
| 32 | "Quem não gosta de política é comandado por quem gosta" é do Lula | `[02:02:05]` atribuição | Catraca Livre (12/07/2026) | Platão, República 347c-d; Sententiae Antiquae 18/10/2018 | C3 | 🟡 paráfrase de Platão; o próprio falante se corrige dois segundos depois (`[02:02:13]`) |
| 33 | Identidade e trayectoria do convidado | `[01:37:14]` "digita Alessandro Santana oficial" | Revista Oeste (19/02/2022) | Jovem Pan (grade); busca de feitos em TJ-SP, TRT-2, TRE-SP e PGR | A1 | 🟢 identidade confirmada; nenhum mandato, ação judicial ou inquérito localizado (homonímios excluídos) |

### 4.3 Conversão da matriz (contagem por classe)

| Classe | Linhas | Peso relativo | Leitura pericial |
| :--- | :--- | :--- | :--- |
| A1 (provado com 2+ fontes) | 11 | 33 % | O convidado acerta, com folga, o que é verificável em balanço público: resultado, abstenção, cifras de doação, volume de denúncias trabalhistas, dados internacionais lidos em superchat. |
| B2 (provado no essencial) | 4 | 12 % | A colcha de erros está no grau, não no núcleo: houve prorrogação, houve pedido dos dois campos, houve aumento de denúncias, houve escândalo Master. |
| C3 (parcial: cifra/órgão/ano errados) | 10 | 30 % | É a faixa mais perigosa do objeto: a forma está certa e o conteúdo numérico ou institucional está trocado (STF x TSE, 20 x 544 ônibus, 2026 x 2022, 60-80 x 83,2 bi, CCJ x Plenário). |
| D4 (não localizado) | 6 | 18 % | Alegações de fato sem prova documental, incluindo a que ele mesmo torna overificável ao recusar o nome da empresa. |
| E5 (sem registro público) | 3 | 9 % | Vínculo empregatício com a Jovem Pan, cifra de "parasitas" e o caso Magalu narrado de segunda mão. |
| F6 (refutado por fonte primária) | 1 | 3 % | A única refutação seca de toda a matriz é a faixa de pena do art. 33 da Lei 11.343/2006, citada num bloco sobre terceiro (Cariani). |

### 4.4 Vértice testemunhal: por que a linha 15 pesa mais que a linha 12

Todas as 33 linhas acima compartilham o mesmo V1 (o arquivo de 4.358 cues), mas a força probatória diverge pelo V2. Na linha 15 ("aumentaram as denuncias do Ministerio do Trabalho", `[01:15:30]`), o testemunho de quem opera o próprio negócio converge com três fontes independentes do mesmo mês (MTE, MPT e duas coberturas), o que permite carimbar A1. Na linha 12, o mesmo falante **retira o único vértice disponível**: ele afirma o fato, recusa o nome e ainda desqualifica a prova esperada ( `[01:08:51]` "Você acha mesmo que o dono de empresa ta gravando video dizendo... criando prova contra si mesmo?"). O resultado metodológico é um tipo de prova que o gabarito não alcança: **asserção autoimune**, nem confirmável nem refutável pela conduta do próprio declarante — razão pela qual ela entra como D4 e não como F6.

### 4.5 Triangulação mínima e o que falta para subir de classe

* **Faltou prova documental primária** nas linhas 6, 12, 13, 14 e 27: sem autos, sem BO, sem notificação extrajudicial e sem registro de imprensa, nenhuma delas pode ser promovida acima de D4/E5, ainda que o analista as julgue plausíveis.
* **A subpromocao mais relevante** é a linha 25: o fato duro (CPI não instalada, liminar negada por Zanin no MS 41.085) é A1, mas a motivação imputada ao centrão é hipótese reportada por colunistas e por interlocutor do próprio governo. Esta matriz separa os dois planos e não os soma.
* **Nenhuma linha recebeu tag 🔴 por posicionamento político.** A única F6 do objeto é de ordem técnica (dosimetria penal), o que distingue este dossiê de um contraditório de campo: aqui a refutação não incide sobre a preferência eleitoral do falante, e sim sobre a métrica que ele escolheu para falar de terceiro.
"""

NARRATIVA["FUNDAMENTACAO_JURIDICA"] = """### 5.1 Enquadramento prévio: o que pode e o que não pode ser julgado aqui

O objeto periciado é uma conversa de 3 h 43 min 12 s gravada em D+6 do segundo turno. Antes de classificar qualquer alegação, três distinções têm de ficar explícitas, porque delas depende o resultado da matriz do Volume 02 (Secao 4):

| # | Distinção | Conteúdo normativo | Consequência metodológica |
| :--- | :--- | :--- | :--- |
| D-1 | Asserção de fato x asserção de valor | CF, art. 5º, IV e IX; art. 220 (vedada censura de natureza política) e art. 5º, V e X (responsabilidade posterior) | A matriz §4 só classifica proposições verificáveis. Opinião não recebe veredito 🔴, ainda que o analista a julgue equivocada. |
| D-2 | Tempus delictae eleitoral | CE, art. 326-B (divulgar fato inverídico em relação a partidos ou candidatos **na propaganda eleitoral ou durante período de campanha**); CF, art. 14, §10 (impugnação de mandato eletivo em 15 dias da diplomação) | A fala é de pós-eleição. Os tipos que exigem período de campanha não se aplicam; o campo que resta é o civil, o trabalhista e o disciplinar. |
| D-3 | Erro de medida x erro de imputação | CP, arts. 138 a 140 (contra a honra), com a *exceptio veritatis* do art. 138, §1º | Uma cifra errada sobre política pública não gera litígio; uma cifra errada sobre terceira pessoa nomeada gera responsabilidade. Este dossiê separa os dois registos. |

**Risco jurídico próprio do objeto:** nenhum. Não localizamos, em TJ-SP, TRT-2, TRE-SP, STF e PGR, processo, inquérito, ação de improbidade ou boletim de ocorrência em nome de Alessandro Santana (homonímios excluídos por recorte de CPF/filiação nas consultas públicas disponíveis). Ele não é titular de mandato. A consequência é que o contraditório com ele não se resolve em autos, e sim na transcrição: a versão formal do convidado é exatamente o que ele disse no arquivo, e é ela que a Secao 6 registra.

### 5.2 Bloco eleitoral: a prorrogação de 2 horas e o que ela significa em direito

* **Natureza do ato impugnado pelo convidado.** A decisão de 25/10/2026 às 17h03 é **cautelar monocrática de relator no STF** (Rcl 101.673, distribuída a Zanin por Fachin), veiculada por reclamação, cujo fundamento de competência é o CF, art. 102, I, "l" (garantir a autoridade das decisões do tribunal), e não qualquer norma de organização da votação. A alegação de que "ele passou por cima do TSE" ( `[00:19:39]` "ele passou por cima do TSE, entendeu?") é **erro de órgão**: o TSE não foi o destinatário hierárquico da decisão; a limitação posterior veio do próprio corregedor, Nunes Marques, às 18h, restringindo a ordem às seções ainda abertas, com o DF e o MS fora da prorrogação.
* **Materialidade da ruptura.** A totalização foi suspensa às 17h06 com **0,25% das urnas apuradas** (1.225 de 499.248 seções; 335.743 votos). Votos depositados após as 17h: **34.393** (32.399 entre 17h e 18h; 1.981 entre 18h e 19h; **13 após as 19h**), ou **0,026%** dos 128.236.074 votos. Vantagem final do eleito: cerca de 4,4 milhões de votos. A conta pericial é direta: **o contingente prorrogado equivale a aproximadamente 1/128 da diferença apurada**.
* **Consequência jurídica.** Para haver nulidade, a LC 64/1990, art. 22 exige abuso de poder econômico ou político **com gravidade suficiente para comprometer a legitimidade do pleito**, e a CF, art. 14, §10, exige nexo com a candidatura vencedora. Com 0,026% de votos em risco e nenhuma ação de anulação protocolada ou julgada (ConJur 26/10/2026 reporta que ministros do TSE e do STF avaliaram a hipótese como inviável), **a tese da anulação é juridicamente insustentável**, mesmo sendo factualmente verdade que houve ruptura da apuração. É por isso que a linha 02 da matriz é B2 (o fato existe) e a linha 03 é C3 (o órgão está trocado).
* **Ônibus retidos.** O bloco `[00:17:52]` tem suporte documental robusto e cifra errada. Provado: o Procon-BA encontrou **544 ônibus parados em 5 garagens** de Salvador; o G1 registrou "ao menos **75** ônibus impedidos de sair"; o TRE-BA (des. Maurício Kertzman) mandou restabelecer 100% da frota sob **multa de R$ 1 milhão/hora** e determinou prisão em flagrante do secretário Pablo Souza. A cadeia normativa aplicável a condutas de autoridade que retêm transporte no dia da eleição está nos tipos do Código Eleitoral voltados a constranger ou impedir o exercício do voto (CE, arts. 297 e seguintes), combinados com a exigência de repercussão sobre a legitimidade do resultado. **A "gravidade suficiente" não está demonstrada**: a prorrogação e a recomposição da frota neutralizaram o efeito, e o número alegado ("foram 20 ônibus que que não saíram.") é cerca de 27 vezes menor que o apurado pelo próprio órgão de defesa do consumidor.
* **Simetria de pedidos.** Confirmado que PT e PL pediram coisas diferentes ( `[00:16:17]` "o PL solicitou e o PT solicitou, ambos solicitaram o adiamento"): o PT escalou de 3 cidades baianas (13h32) para ~10 estados (15h42) e para o âmbito nacional no STF (16h30), com pedido de passagem para quem estava na fila e de frota gratuita; o PL e a campanha de Flávio pediram, no TSE, prorrogação em **17 a 19 municípios** de SP/PR/SC por chuvas e alagamentos, mais o **adiamento da divulgação do resultado**. Zanin deferiu; Nunes Marques chamou a pretensão de "inusitada" e negou alteração do resultado. Juridicamente, são objetos distintos: reabertura de seção *versus* postergação de publicação de resultado.
* **"No primeiro turno foi tudo certinho".** Parcialmente verdadeiro. Não houve fraude sistêmica, mas houve: travamento da aba "Brasil" do painel entre **19h14 e 20h04** de 04/10 (50 minutos), classificado pela Justiça Eleitoral como falha de **divulgação**, não do sistema de votação; anulação, em 08/10, de **274.411 votos (3,17%)** de Garotinho ao governo do RJ com retotalização ordenada pelo TSE; e balanço da PF de **49 inquéritos, 100 termos de comparação e 204 conduzidos** ao fim do primeiro turno. A alegação é exata no todo (não houve fraude) e inexata na parte (houve incidentes e impugnações relevantes).

### 5.3 Bloco trabalhista: demissão por motivo de voto e a inversão probatória real

* **Norma central.** A Lei 9.029/1995, art. 1º, proíbe prática discriminatória para fins de admissão, exercício de funções ou **permanência** no emprego, e o regime sancionador dos arts. 4º a 6º prevê reintegração ou indenização agravada. A "opinião política" não está taxativamente enumerada no caput, mas está nas Convenções 111 e 135 da OIT, que no Brasil têm status supralegal (CF, art. 5º, §2º), e a presunção de discriminação está consolidada na **Súmula 443 do TST**. Consequência: o caso Magalu narrado pelo host (`[01:09:54]` "Ele foi mandado embora do Magalu porque ele fez o L.") **não é juridicamente irrelevante se fosse provado** — é tipicamente o ato que a lei veda. O que o derruba aqui é a prova, não a norma.
* **Inversão que a mesa não registrou.** Nenhum processo real por "demissão por voto" foi localizado **contra** o trabalhador supostamente dispensado; os contenciosos existentes são **contra quem incitou a dispensa**: ACP do MPT-RJ contra India Armelau (PL-RJ) em 27/10/2026, com ordem de remoção de conteúdo e **multa de R$ 5.000/dia** (juiz Leonardo Saggese Fonseca, 3ª VT-RJ); caso análogo envolvendo Jessicao (PL-PR); e a 77ª VT-SP (juiz Bruno Josi Perusso) mandando a **Meta** remover posts em 24 h, com pedido de **R$ 50 milhões** do MPT (JOTA 30/10/2026). Fundamentos: CF, art. 129, III e Lei 7.347/1985 (ação civil pública e tutela provisória), art. 5º, V, X (honra, imagem e dignidade) e Lei 12.965/2014, art. 19, §1º e art. 21 (responsabilidade da plataforma por conteúdo de terceiro e remoção). O desfecho jurídico do tema, portanto, corre na direção oposta à que a conversa pressupõe.
* **O dado numérico que sustenta a alegação do convidado.** `[01:15:30]` "aumentaram as denuncias do Ministerio do Trabalho" é a asserção mais bem documentada de todo o bloco: o canal de denúncia do MTE foi criado em 28/10/2026 e recebeu **4.300 denúncias nos 3 primeiros dias** (Sudeste 2.087: SP 1.325, RJ 354, MG 345; PR 268; SC 259); o MPT abriu **1.143** novas em 3 dias, **37% das 3.080 de todo 2026** e o dobro de novembro/2022 (ConJur 28/10/2026), com 3.396 acumulados no ano (**+75%**) (Agência Brasil 29/10/2026) e 1.140 entre 25 e 28/10 contra 782 no período 05-23/10 (Nexo 30/10/2026). Leitura pericial: volume de denúncia **não prova** que as demissões ocorreram — prova que o tema migrou da rede social para o contencioso trabalhista, e que a instituição que o convidado invocou como parte da narrativa é, na verdade, a que recebeu as queixas.
* **Hipótese de encenação.** A alegação `[01:06:32]` "viraliza também um monte de gente fingindo que foi mandado embora" não foi confirmada nem refutada por Aos Fatos, Estadão Verifica, Comprova, Fato ou Fake, Senado Verifica ou TSE Fato ou Boato no período. Regra de tratamento: **não comprovada não é refutada** — ela entra como D4 na matriz, e sua manutenção no contraditório exige que qualquer futuro desmentido seja anexado como revisão de classe.

### 5.4 Bloco penal (Cariani): onde exatamente o convidado errou a dosimetria

* **Texto legal.** Lei 11.343/2006, art. 33, caput: reclusão de **5 a 15 anos** e 500 a 1.333 dias-multa; §4º permite redução de 1/6 a 2/3 para a primária de bons antecedentes que não integre organização criminosa; art. 28 trata do usuário. O "8 anos" dito por ele vem de outra norma: CP, art. 33, §2º, "b", que fixa o **regime fechado** quando a pena, para réu não reincidente, é **superior a 8 anos** — critério de execução, não de cominação, obtido depois da trifásica do art. 68 do CP.
* **Erro classificado.** F6 (refutada por fonte primaria): “[03:11:29] “O BO o BO dele é um BO de 15 anos começando oito no fechado”. O que a lei e os autos dizem e outra coisa: a cominacao do art. 33 da Lei 11.343/2006 e de 5 a 15 anos, e os 8 anos sao o limiar do regime fechado (CP, art. 33, §2º, b). E a unica refutacao seca da matriz, e incide sobre materia tecnica a respeito de **terceiro**, nao sobre preferencia eleitoral.
* **Agravante de contexto.** No dossiê R207 (Vol. 03, §3 e §5) está registrado que a denúncia alcançava **cinco pessoas (3 denunciados + 2 pedidos de absolvição)** e que o MP pediu a **absolvição de Roseli Dorth por falta de provas** — não a retirada da sócia da denúncia, como ele narrou no trecho de `[03:10:43]` a `[03:11:02]`. O ponto jurídico é o mesmo: o convidado reproduziu, com segurança retórica, um detalhe processual que os autos desmentem, e a dosimetria errada está no mesmo fôlego. Como as alegações finais da defesa ainda não estão encerradas no R207, qualquer afirmação sobre culpa aqui é prematura, e o dossiê a trata como pendência (Regra 5 do Tier S: confronto com dossiê de persona, não antecipação de sentença).
* **Cifra de monetizacao.** “[03:08:50] “Eu calculo baixo que o Carian faz 1 milhão de monetização, de monetização, velho, de adense” — calculo proprio do host sobre receita de terceiro, sem dado publico correspondente. Classe E5, sem culpa formada; o ASR ainda grafou o termo como adense/Adicense, e a palavra procurada pelo falante e AdSense.

### 5.5 Bloco financeiro e doações: a métrica que cada cifra pressupõe

* **Teto legal das doações.** Lei 9.504/1997, art. 24: a pessoa física pode doar até **10% dos rendimentos brutos do ano anterior** à eleição. A ilação de que o dinheiro manda na política, no feixe de falas de `[01:30:49]`, é, portanto, uma tese **moldada** pelo teto: não descreve irregularidade, descreve o espaço legal de doação. Suporte parcial medido: **R$ 61,7 milhões** em doações de pessoas físicas (Poder360 02/10/2026).
* **Quem doou.** DivulgaCand/TSE às 16h30 de 22/10/2026 dava liderança individual a **Eloi Vitorio Marchett (R$ 2,0 mi)**, seguido de Wilson Francisco Rotta (R$ 1,8 mi), Nelson José Vigolo (R$ 1,1 mi) e Alexandre Grendene Bartelle (R$ 1,0 mi). **Fernando de Castro Marques** (União Química) doou **R$ 500 mil a Flávio** (Metrópoles 01/10/2026) e **R$ 500 mil a Tarcísio** (Poder360 31/08/2026), e fizera lobby pela Sputnik V em 2021 (Estadão 18/03/2021) — logo, a linha 16 é C3: o doador existe, a superlativação não. **Erasmo Carlos Battistella** (CEO da Be8, biodiesel, Passo Fundo/RS) doou **R$ 500 mil para cada campanha** (Folha 09/09/2026; Estadão 08/09/2026) — a linha 18 é A1 e é a única que confirma integralmente a estrutura da frase do convidado.
* **Fábrica de "2026" com dinheiro de 2022.** **Fabiano Zettel**, cunhado de Vorcaro, doou **R$ 5 milhões** (R$ 3 mi a Jair Bolsonaro, R$ 2 mi a Tarcísio), na 2ª fase da **Compliance Zero** (CNN 14/01/2026; Pública). Os valores citados em `[01:32:11]` estão certos; o ciclo eleitoral não é o de 2026. Erro de ano é a patologia mais frequente desta matriz, e a mais barata de corrigir.
* **Master x Petrobras: bases incomensuráveis.** Liquidação extrajudicial decretada pelo Banco Central em 18/11/2025 sob o regime especial da Lei 6.024/1974, com competência normativa do CMN na Lei 4.595/1964; Vorcaro preso em 17/11/2025; rombo apurado de **R$ 83,2 bilhões**, dos quais o FGC desembolsou **R$ 40,03 bi (98,54%)** a 718 mil credores do bloco, mais R$ 4,5 bi (Pleno/Voiter) e R$ 5,75 bi (Will Bank) (Agência Brasil 14/07/2026); a PF apontara fraude de **R$ 12,2 bi** (BBC 25/11/2025). Do lado da Petrobras: **R$ 6,19 bi** de perda **especificamente por corrupção** no balanço de 2014 (divulgado em 22/04/2015), prejuízo líquido de **R$ 21,6 bi** e **baixas totais de R$ 50,8 bi** (destas, R$ 44,6 bi de impairment). A comparação feita na mesa só existe com base escolhida: contra a perda-por-corrupção, Master ≈ **13x**; contra as baixas totais, ≈ **1,6x**. Registre-se ainda o achado de atribuição: a cifra de 60-80 bilhões foi **lida em superchat** (`[03:17:36]` a `[03:17:42]`), não afirmada pelo convidado.
* **Cifras internacionais lidas em superchat.** “[03:36:53] “apenas 8% da população brasileira e utiliza Twitter” — confere: o boletim DataReportal Digital 2026 Brazil registra 17,1 milhoes de usuarios do X no pais = 8,0 % da populacao total (10,0 % dos adultos 18+). No fundo norueguês, a cifra de 400.000 por habitante lida em `[03:19:03]` tambem confere em dolar: o NBIM estava a NOK 22.014 bilhoes em 30/09/2026 (~US$ 2,3 tri) sobre ~5,6 milhoes de habitantes = US$ 390-400 mil por habitante, com a ressalva de ser **cota contabil** — o rendimento financia o orcamento e o saque e limitado a ~3 % ao ano (primeiro saque em 2016); o cidadao nao recebe o pagamento. Nenhum dos dois numero e fala do convidado, e atribui-los a ele seria erro de Asa A.

### 5.6 Gabarito de consequência jurídica, por bloco

| Bloco | Norma aplicável em tese | Efeito jurídico real em 02/11/2026 | Nível de exposição |
| :--- | :--- | :--- | :--- |
| Eleitoral | LC 64/1990, art. 22; CF, art. 14, §10; CF, art. 102, I, "l" | Nenhuma ação de anulação protocolada ou julgada; 0,026% dos votos em risco | E-NULO |
| Transporte/autoridades | CE, arts. 297 e seguintes; decisões do TRE-BA e da 1ª ZE/SP | Multas e ordens de recomposição; nenhum boicoto doloso julgado; impeachment de Nunes em comissão | E-MÉDIO (contra terceiros, não contra ele) |
| Trabalhista | Lei 9.029/1995; Súmula 443 TST; Lei 7.347/1985; Lei 12.965/2014, arts. 19 e 21 | ACPs em curso contra quem incitou dispensas; 4.300 denúncias no MTE em 3 dias | E-ALTO (tema), E-NULO (para ele) |
| Penal (Cariani) | Lei 11.343/2006, art. 33 e §4º; CP, art. 33, §2º "b"; CP, art. 68 | Alegações finais em curso no R207; erro de dosimetria é factual, não litigioso | E-BAIXO |
| Doações | Lei 9.504/1997, art. 24; DivulgaCand | Dados corretos de estrutura, errados de superlativo; sem representação noticiada | E-BAIXO |
| Financeiro (Master) | Lei 6.024/1974; Lei 4.595/1964 | Liquidação em curso, desembolso do FGC concluído em 98,54% | E-NULO (para ele) |
| Honra de terceiros | CP, arts. 138 a 140; CF, art. 5º, V e X | Nenhuma queixa ou representação localizada envolvendo o convidado | E-BAIXO |
"""

NARRATIVA["CONTRADITORIO"] = """### 6.1 Princípio do contraditório aplicado a este dossiê

Este registro não é apêndice de cortesia. Pelo Tier S do Observatório (Regra 3, triangulação 3V, e Regra 6, horizonte prognóstico), nenhum veredito 🔴 ou ⚪ entra como encerramento de questão sem que conste, no mesmo volume, (i) a versão integral de quem falou, (ii) a versão de quem foi citado, e (iii) o que ainda não foi julgado. Registramos, por isso, o que cada um deles diz, com a data em que disse, e marcamos expressamente o que **não** é refutação mas ausência de prova.

### 6.2 A versão do próprio convidado, na boca dele

Alessandro Santana não dispôs de contraditório em outro meio no período 26/10 a 02/11/2026: não localizamos nota, vídeo de resposta ou desmentido seu sobre este episódio. Sua versão é a que está no arquivo, e ela contém quatro movimentos de autodefesa que a matriz leva a sério:

* **Recusa expressa da tese de fraude.** `[00:15:42]` "Não pode falar que teve fraude nas urnas." — num episódio em que parte do público esperava o oposto. Este gesto é o que separa o objeto da persona RP02, cujo painel de teses trata a "fraude generalizada das urnas" como afirmação ❌ FALSO (ver [RP02](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/personas/RP02_persona_bruno_aiub_monark_libertarianismo_censura_exilio_factchecking.md), §5).
* **Blindagem da própria prova.** `[01:10:49]` "Eu não quero falar o nome dessa empresa", precedida de `[01:08:51]` "Você acha mesmo que o dono de empresa ta gravando video dizendo... criando prova contra si mesmo?". Ele não apenas se reserva o direito de não nomear: **antecipa o critério de prova que tornaria a alegação inverificável**. É a "asserção autoimune" descrita no §4.4 — e por ela a linha 12 fica em D4, não em F6.
* **Ceticismo antes da repetição.** Na cadeia do caso Magalu, o próprio convidado duvida do relato antes de reproduzi-lo (`[01:09:28]`), e a origem ouvida é de terceira mão (`[01:09:32]` a `[01:10:00]`). O registro é favorável a ele: não fabricou o caso do nada, repassou um relato de outrem com reserva. Não é suficiente para torná-lo verdadeiro.
* **Autocorreção de autoria.** Dois segundos depois de atribuir a frase a Lula, corrige-se: `[02:02:13]` "essa frase diz que nem e dele", e passa a enunciá-la sem autor. A linha 32 é C3 por erro de atribuição **atual**, com atenuante de retratação **imediata** — o que não se pede, por exemplo, da cifra de pena no bloco Cariani, mantida sem revisão.
* **Tese de legitimidade do próprio método.** O convite que ele aceita e sustenta é o de representar o que chama de visão de senso comum do trabalhador. Sua autodefesa não é técnica, é sociológica: o argumento de que um não especialista tem direito de falar de economia existe e é legítimo como posição política. O que este dossiê registra é que essa legitimidade não converte cifra em prova: a frase mais curtida de todo o acervo, com 60 👍, descreve exatamente esse efeito (defender tudo e também nada ao mesmo tempo, @E.d.s.o.n_S.i.l.v.a).

### 6.3 Versão formal dos citados e das instituições

| Citado | O que ele/pessoa jurídica afirmou, e quando | Onde está o registro | Status no dossiê |
| :--- | :--- | :--- | :--- |
| Ricardo Nunes (prefeito SP) | Nega boicote; afirma que operou com **71% da frota** (8.814 de 12 mil ônibus) contra os **60%** alegados pelo PT | CNN Brasil 27/10/2026 | ⚪ denúncia e impeachment em comissão da Câmara (29/10), sem decisão judicial por boicote doloso |
| Câmara Municipal de SP | Vereadores do Psol protocolaram pedido de impeachment; comissão instalada em 29/10/2026 | Câmara de SP | 🔵 processo em curso |
| TSE / Justiça Eleitoral | Classificou como **falsa** a narrativa de fraude no 1º turno; registrou falha apenas na divulgação; balanço de votos após as 17h publicado | TSE "Esclarecimento sobre prorrogação da votacao"; TSE Fato ou Boato 06/10/2026 | 🟢 base das linhas 01, 04 e 08 |
| STF (Nunes Marques, corregedor) | Chamou a pretensão de "inusitada", limitou a ordem às seções abertas e negou alteração do resultado | Agência Brasil 25/10 e 26/10/2026 | 🟢 linha 03 |
| Davi Alcolumbre (Senado) | Recusou-se a ler o requerimento da CPI do Master; nega que tenha "sentado" sobre a investigação | Folha 29/04/2026; Valor e CartaCapital 21/05/2026 | 🟡 linha 25: fato provado, motivação disputada |
| Jorge Messias | Não se pronunciou sobre o episódio neste período; o registro relevante é a tramitação | Senado 01/04 e 29/04/2026; ConJur 29/04/2026 | 🔵 linha 24 |
| Alexandre de Moraes | Negou atuação contra a indicação de Messias | CNN/Caio Junqueira 30/04/2026 | 🟡 linha 25 |
| Magalu (Magazine Luiza) | Não se manifestou; a empresa não aparece nas reportagens que tabulam os casos | Nexo 30/10/2026; O Globo 29/10/2026 (mais de 1.000 empresas denunciadas, nenhuma nominada) | ⚪ linha 13 |
| Jovem Pan | Sem registro de contrato ou desligamento do convidado; anunciou demissões em massa em 30/10/2026 ("arrumação de rota", Roberto Araújo) | R7 31/10/2026 | ⚪ linha 10 |
| União Química / Fernando de Castro Marques | Não respondeu neste período; os fatos são de registro público de doação e de lobby pela Sputnik V | Metrópoles 01/10/2026; Estadão 18/03/2021 | 🟡 linha 16 |
| Erasmo Carlos Battistella (Be8) | Não respondeu; doação a ambas as campanhas é declarada e publicada | Folha 09/09/2026; Estadão 08/09/2026 | 🟢 linha 18 |
| Milei / Rubio / Trump | Milei endossou nominalmente Flávio (Folha 01/10/2026); Rubio declarou em 31/10/2026 "não facilitamos nada" e "não estávamos envolvidos nos arranjos para ele sair do país"; Trump chamou a eleição de "muito estranha" mas recusou endosso ("não vou me envolver", "gosto do Lula") | Folha 31/10/2026; EG News 29/10/2026 | 🟡 linha 20 |
| Assessoria de Flávio Bolsonaro | **Não publicou nota** sobre a carta de 28/10; aliados, em reserva, chamaram de "apenas um ajuste no texto" | Poder360 29/10/2026; UOL/Valdo Cruz 29/10/2026 | 🟢 linha 21 |
| Banco Central / FGC | Liquidação em 18/11/2025 e desembolso de R$ 40,03 bi a 718 mil credores | Agência Brasil 14/07/2026; G1 18/11/2025 | 🟡 linha 22 |
| Cariani, Roseli Dorth e demais citados | Defesa de Cariani em curso (alegações finais pendentes); o MP pediu **absolvição de Roseli Dorth** por falta de provas | dossiê R207, Vol. 03 §3 e §5 | 🔵 linhas 30 e 31: nenhum trânsito julgado |

### 6.4 Confronto com o acervo de personas do Observatório (Regra 5)

| Persona | Tese correspondente no dossiê de persona | Código na matriz comparativa | Confronto com este objeto |
| :--- | :--- | :--- | :--- |
| RP02 Bruno Aiub/Monark | "As urnas eletrônicas foram [manipuladas]" confrontada com auditorias TCU/OEA/Forças Armadas | F-6 (❌ FALSO) | **Divergência relevante**: o convidado recusou a mesma tese em `[00:15:42]`. A recusa é achado de perfil, não de mérito — ele opera dentro do limite negacionista que a persona RP02 ultrapassou. |
| RP03 Nando Moura | "Capitulação ao Centrão": governo entregue ao centrão e Lava Jato enterrada | A-1 (✅ FATO PROVADO / apuração política exata) | **Convergência de moldura argumentativa**: a linha 25 deste dossiê ("o centrão dentro do Senado falou: a gente nao quer que as investigacoes do Banco Master avancem") repete a estrutura argumentativa da persona RP03, com o mesmo núcleo provado (CPI não instalada) e o mesmo extrapolação não provada (motivação imputada). |
| RP03 Nando Moura | "Contratos Master com [família de ministro]" | A-1 (✅ FATO PROVADO) | Convergência documental: a matéria-prima do bloco `[03:17:36]` existe nos dossiês do Observatório, mas aqui chega **lida em superchat**, não pesquisada pelo convidado. |
| RP04 Felipe Moura Brasil | Cobertura da Operação Master e da perícia da PF no inquérito | A-1 no acervo [R09](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/09_analise_felipe_moura_brasil_moraes_vorcaro_qwJr0Mw0a4g.md) | **Divergência de método**: a mesma matéria, no nosso acervo, vem com laudo e autos (Inquérito Compliance Zero, relatoria André Mendonça, cf. [R112](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/112_analise_uol_depoimento_daniel_vorcaro_pf_papuda_banco_central_galipolo_master_YyiAjxpGIew.md)); neste episódio, vem com faixa aproximada (60-80 bi) lida por terceiro em superchat. |
| RP01 Madeleine Lacsko | Padrão retórico de fact-checking ao vivo | E-5 | **Sem paralelo**: no episódio analisado ninguém confronta o convidado com dados durante a fala; o host que discorda discorda por argumento, não por planilha. |
| 00_MATRIZ_COMPARATIVA | Nenhum registro de Alessandro Santana | — | **Lacuna de acervo**: as personas cobrindo a direita youtuber não alcançam este canal. Recomendação de **RP05** (Alessandro Santana) para que a Regra 5 possa ser aplicada por comparação em futuros convites ao mesmo podcast. |

### 6.5 O que o acervo de público devolve ao contraditório

A base de comentários apurada no Volume 03 (§9 e §10) **não confirma a leitura de operação coordenada**, e isso também é versão: 287 textos analisados, 287 únicos, zero pares confirmados por Jaccard, zero scripts coordenados, entropia média de caracteres 4,003 (faixa humana), 180 autores distintos para 291 comentários, e 133 deles com mensagem única. A vencedora da matriz ACH automática é **H1 (reação popular orgânica)**, ainda que com confiança não quantificada pelo motor. Em contrapartida, o veredicto do público sobre o conteúdo é severo e maioritário: 30 comentários (10,3%) criticam o **método do convidado**, contra 15 (5,2%) que o apoiam, e a expressão "senso comum" aparece 18 vezes. Ou seja: a audiência exerceu contraditório à sua maneira, e o fez sem instrumentação — o que, para este dossiê, é evidência **a favor** da seriedade do público e **contra** a defensabilidade do convidado no plano discursivo.

### 6.6 Pendências de contraditório (o que este volume não fechou)

* Não localizamos pedido de resposta, notificação extrajudicial ou representação do convidado contra qualquer veículo do período: **não há versão formal dele fora do arquivo**.
* As alegações finais da defesa de Cariani estão pendentes no dossiê R207; as linhas 30 e 31 devem ser reavaliadas quando houver sentença.
* A hipótese de encenação de demissões (linha 14) permanece **não comprovada e não refutada**: exige revalidação se Aos Fatos, Comprova, Estadão Verifica, Fato ou Fake, Senado Verifica ou TSE Fato ou Boato publicarem desmentido.
* O vínculo com a Jovem Pan (linha 10) só fecha com documento: contrato, comunicado de desligamento ou auto de rescisão. Sem ele, a classe fica E5 independentemente de quantas vezes a fala for repetida.
"""

NARRATIVA["PUBLICO_ATORES"] = """## 9. Mineracao integral dos comentarios permanentes (base apurada por script)

Esta secao e a Asa B do Volume 03 lida na fonte: todos os numeros abaixo foram produzidos por
`tmp_probe/publico_r208_relatorio.py` a partir de
[`dados/comments/comments_xEzcY5yQVnM.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/comments/comments_xEzcY5yQVnM.json)
e de [`dados/forense/forense_xEzcY5yQVnM.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/forense/forense_xEzcY5yQVnM.json),
sem reescrita manual. Nao houve chat ao vivo recuperavel neste acervo (arquivo de live chat com 0 bytes),
de modo que o protocolo de rajadas da Regra 4 do Tier S e **inaplicavel** aqui e a analise de publico
recai inteiramente sobre os comentarios permanentes -- com a resolucao temporal documentada na Secao 10.2.

### 9.0 Ficha numerica da base

- comentários carregados: **291** · autores distintos: **180** · média de 1.62 comentários por autor
- distribuição de mensagens por autor: 1 msg → 133 autores, 2 msg → 27 autores, 3 msg → 9 autores, 4 msg → 5 autores, 5+ msg → 6 autores
- comentários com ≥1 curtida: **122** · soma de curtidas: **827** · mediana: **0** · máximo: **72** · p90: **6**
- `is_reply = true` em **291/291**; `parent_id = "root"` (sentinela do coletor) em **171/291**; os outros **120** trazem id de pai real. Os dois campos se contradizem e a árvore de respostas não é recuperavel neste acervo
- do canal: 3 · editados: 20 · fixado: 0


### 9.1 Top 14 autores por volume de comentários

| Autor | Comentários | Curtidas somadas | Melhor texto do autor |
| :--- | :--- | :--- | :--- |
| `@afmg4559` | 16 | 24 | Essa é a democracia de vcs, só caras de esquerda podem ir no 3 irmãos? kkkk

Público desse podcast está mto ideológico, não era assim há anos atrás... |
| `@Synyco65465` | 14 | 97 | Só terminei esse episódio porque gosto muito de vocês, Rodrigão e Robertinho |
| `@FeuerimRinnstein` | 9 | 8 | Também discordo do cara, mas essa esquerda é muito arrogante. Pior que o burro sabichão é o inteligentão que não entrega porra nenhuma. Verdade seja dita. O que essa esqu |
| `@Jabacomfarinha` | 8 | 4 | REALIDADE DO TRABALHADOR QUE NAO PODE SE COMPROMOMETER,MAS FALA O QUE ACHA DE FORMA AMIGAVEL. |
| `@bauvillesequilhos9857` | 5 | 9 | Nunca vi um discurso  tão  equilibrado!! O cara é  muito sensato. |
| `@FilipeSouto-u9f` | 5 | 6 | Ainnnnn qnt vc é fresco |
| `@Neon_xxxxx` | 4 | 2 | Rodrigão é literalmente só cara mais burro do YouTube atualmente. |
| `@brenomelopb` | 4 | 5 | O lastro historico é que o comunismo não deu certo em lugar nenhum , venha falar de china não que china sempre explorou mai de obra e é muito capitalista |
| `@Geovane_Dias` | 4 | 25 | Olha o que o maluco fala sobre os Correios, os Correios são obrigados por lei a levar encomendas até no cú do Brasil, mesmo dando prejuízo, a Shopee e Mercado Livre usam  |
| `@DiarioDUP` | 4 | 0 | Hahaha chamar o negão de extrema direita é fod@ .. por isso vocês nunca serão nada neste país, vamo ficar sempre na sua bolha arrogante.. |
| `@vitormoura2719` | 4 | 0 | Acho difícil considerar como "esquerda intelectual"  comentários de um podcast que atinge muitos públicos. |
| `@podcast3irmaos` | 3 | 1 | Vc acha ? Acha q fui mal educado com convidado ? |
| `@katiabarcellos739` | 3 | 0 | Eu concordo o “rico brasileiro “ não sai do Brasil pra morar ! Quem é rico tem vida de marajá no Brasil que para ter esta mesma vida na Europa por ex tem que ser bilionár |
| `@antoniocarlosmoreiramoreir1708` | 3 | 0 | A dona da magalu apoia o presidente lula conversa furada |

### 9.2 Top 16 comentários por curtida

| Curtidas | Autor | Comentário |
| :--- | :--- | :--- |
| 72 | `@EstevanLucas.7` | Parabéns pela paciência Rodrigão... convidado dolorido de ouvir.... infelizmente eu desisti e não aguentei terminar o episódio... |
| 60 | `@E.d.s.o.n_S.i.l.v.a` | Este é o primeiro convidado que consegue defender tudo e também nada ao mesmo tempo 😅 |
| 52 | `@Synyco65465` | Só terminei esse episódio porque gosto muito de vocês, Rodrigão e Robertinho |
| 40 | `@DennisBNL` | so da exemplo hipotético baseado em um amigo meu falou ou eu vi... fala fala e não sai nada |
| 38 | `@E.d.s.o.n_S.i.l.v.a` | O "problema" do Podcast 3 Irmãos é que eles subiram muito o nível do debate com Breno, Machado, Jones, Michele, Farinazzo, Humberto, Elias etc Nada contra o Negão, parece ser gente boa, ocorre que ficamos muito |
| 29 | `@arthurasobrab9093` | esse cara desvia de todos os argumentos do rodrigão entrando em assuntos diferentes |
| 28 | `@Synyco65465` | Rei do senso comum. Incrível como não tem um mísero cidadão intelectual de direita |
| 24 | `@azarath_raven` | 28:55 Em São Paulo teve sim! A minha mãe mora na zona leste, trabalhou nas eleições e o ônibus que costuma passar a cada 15 minutos demorou cerca de uma hora e meia pra passar. |
| 22 | `@tiaguleet` | e eu gastei 15min da minha vida ouvindo esse doidim de bairro kkl |
| 21 | `@allanoliveira1980` | O convidado é a expressão maior do senso comum. |
| 18 | `@Geovane_Dias` | Olha o que o maluco fala sobre os Correios, os Correios são obrigados por lei a levar encomendas até no cú do Brasil, mesmo dando prejuízo, a Shopee e Mercado Livre usam a estrutura dos Correios quando não cons |
| 16 | `@leandrooliveira6623` | Que agonia é ouvir alguém nos primeiros estágios do dunning-kruger. Tem a profundidade de um pires. |
| 16 | `@HipsterTv-xo7co` | Desculpa 3 irmaos... conseguir chegar bem longe aos 35 min. O kra dizer que nao teve problemas em SP quando o propria camara de SP tao caçando a cabeça do prefeito é complicado, esse cara nao quer aceitar um fa |
| 14 | `@butcher_USP45` | Um pseudo especialista em senso comum. Merece um prêmio quem conseguiu ouvir esse cara falando por 4h |
| 14 | `@guilhermegerhardt16` | Programa excelente, bom ter ideias diferentes na mesa, Alessandro sempre é um ótimo convidado onde for. |
| 13 | `@andrepierrot89` | Quase 4 horas de senso comum e pura falta de argumento... raso DEMAIS, só vomita preconceito e parcialidade.

Parabéns por aguentarem, Rodrigão e Robertinho. |

### 9.3 Autores com 3+ comentários: repetição ou conversa nova?
- `@afmg4559` — 16 comentários, 16 textos distintos, repetição máxima 1×, curtidas [8, 6, 4, 4, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]; tokens únicos por texto: [94, 68, 29, 27, 24, 20, 16, 15, 15, 14, 12, 11, 9, 8, 6, 5]
- `@Synyco65465` — 14 comentários, 14 textos distintos, repetição máxima 1×, curtidas [52, 28, 5, 4, 3, 2, 2, 1, 0, 0, 0, 0, 0, 0]; tokens únicos por texto: [28, 25, 24, 22, 22, 16, 16, 14, 12, 12, 8, 7, 5, 4]
- `@FeuerimRinnstein` — 9 comentários, 9 textos distintos, repetição máxima 1×, curtidas [3, 3, 1, 1, 0, 0, 0, 0, 0]; tokens únicos por texto: [51, 49, 48, 33, 29, 22, 13, 11, 3]
- `@Jabacomfarinha` — 8 comentários, 8 textos distintos, repetição máxima 1×, curtidas [3, 1, 0, 0, 0, 0, 0, 0]; tokens únicos por texto: [41, 26, 15, 10, 8, 7, 7, 2]
- `@bauvillesequilhos9857` — 5 comentários, 5 textos distintos, repetição máxima 1×, curtidas [6, 3, 0, 0, 0]; tokens únicos por texto: [23, 11, 7, 6, 4]
- `@FilipeSouto-u9f` — 5 comentários, 5 textos distintos, repetição máxima 1×, curtidas [3, 2, 1, 0, 0]; tokens únicos por texto: [8, 5, 4, 4, 3]
- `@Neon_xxxxx` — 4 comentários, 4 textos distintos, repetição máxima 1×, curtidas [2, 0, 0, 0]; tokens únicos por texto: [12, 11, 10, 9]
- `@brenomelopb` — 4 comentários, 4 textos distintos, repetição máxima 1×, curtidas [4, 1, 0, 0]; tokens únicos por texto: [29, 25, 22, 20]
- `@Geovane_Dias` — 4 comentários, 4 textos distintos, repetição máxima 1×, curtidas [18, 6, 1, 0]; tokens únicos por texto: [67, 37, 16, 13]
- `@DiarioDUP` — 4 comentários, 4 textos distintos, repetição máxima 1×, curtidas [0, 0, 0, 0]; tokens únicos por texto: [24, 19, 14, 14]
- `@vitormoura2719` — 4 comentários, 4 textos distintos, repetição máxima 1×, curtidas [0, 0, 0, 0]; tokens únicos por texto: [17, 15, 14, 8]
- `@podcast3irmaos` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [1, 0, 0]; tokens únicos por texto: [107, 8, 2]
- `@katiabarcellos739` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [0, 0, 0]; tokens únicos por texto: [40, 13, 0]
- `@antoniocarlosmoreiramoreir1708` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [0, 0, 0]; tokens únicos por texto: [11, 10, 8]
- `@patriciaejlersjensen3889` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [3, 2, 0]; tokens únicos por texto: [11, 7, 7]
- `@Togashi-f1t` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [0, 0, 0]; tokens únicos por texto: [10, 5, 4]
- `@E.d.s.o.n_S.i.l.v.a` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [60, 38, 2]; tokens únicos por texto: [50, 26, 14]
- `@christoffersantos3419` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [2, 2, 0]; tokens únicos por texto: [50, 33, 12]
- `@TizilGarras` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [0, 0, 0]; tokens únicos por texto: [31, 18, 2]
- `@Matheus-JW999` — 3 comentários, 3 textos distintos, repetição máxima 1×, curtidas [0, 0, 0]; tokens únicos por texto: [28, 25, 14]

### 9.4 Vocabulário dominante (tokens > 3 caracteres, com > 6 ocorrências)
negao (49), cara (46), comum (33), rodrigao (31), direita (30), esquerda (30), senso (26), aqui (20), todo (19), brasil (19), quem (18), eles (17), sempre (17), lula (17), convidado (16), alessandro (15), quer (15), ouvir (15), dele (15), kkkk (15), pelo (13), realidade (13), podcast (13), comentarios (12), pais (12), igual (12), tudo (11), voces (11), parabens (11), entao (10), vida (10), consegue (10), exemplo (10), falou (10), nunca (10), dizer (10), pela (10), paciencia (10), problema (10), transporte (10), hoje (9), alguem (9), falando (9), povo (9), robertinho (9), publico (9), irmaos (9), debate (9), passar (8), episodio (8), anos (8), pessoal (8), lucro (8), acha (8), intelectual (8), bolha (7), esquerdista (7), renda (7), pode (7), bolsonarismo (7), mano (7), porra (7), comunista (7), china (7), bolsonaro (7)

### 9.5 Menções nominais no público (quem eles nomeiam)
- alessandro : 14
- negao : 45
- rodrigo : 2
- robertinho : 8
- pedro : 1
- lula : 13
- flavio : 3
- bolsonaro : 4
- petista : 2
- pt : 5
- pl : 2
- zanin : 2
- magalu : 1
- dona : 1
- rico : 5
- pobre : 3
- dunning : 1
- senso comum : 18


### 9.6 Top spammers e watchlist conforme as chaves reais do JSON

O arquivo `dados/forense/forense_xEzcY5yQVnM.json` nao devolve a chave `profiling` (por isso a leitura preliminar registrou `{}`): os perfis estao em `profiling_autores` e a rede em `rede_coordenacao`. Abaixo, o conteudo integral dessas chaves.

| Autor | Mensagens | Entropia char | Entropia palavra | TTR | Razao monotema | Suspeito | Cadastrado no dosse |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `@afmg4559` | 16 | 4.183 | 4.019 | 0.573 | 0 % | nao | nao |
| `@Synyco65465` | 14 | 4.170 | 3.662 | 0.680 | 14 % | nao | nao |
| `@FeuerimRinnstein` | 9 | 4.333 | 4.359 | 0.609 | 11 % | nao | nao |
| `@Jabacomfarinha` | 8 | 3.722 | 3.323 | 0.713 | 12 % | nao | nao |
| `@bauvillesequilhos9857` | 5 | 3.856 | 3.056 | 0.764 | 20 % | nao | nao |
| `@FilipeSouto-u9f` | 5 | 3.113 | 2.181 | 0.833 | 60 % | nao | nao |


**Watchlist do Observatorio detectada neste acervo** (2 contas, 1 mensagem cada)

| Autor | IMC score | Mensagens aqui | Polo | Status cadastrado | Tratamento pericial |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `@pedroamaral5139` | 52 | 1 | None | Militância Coordenada | abaixo do limiar de monitoramento (70); sem efeito probatorio |
| `@daniloemrisco3641` | 50 | 1 | None | Militância Coordenada | abaixo do limiar de monitoramento (70); sem efeito probatorio |

**Rede de coordenacao (grafo bipartido autor-frase):** 0 frases coordenadas, 0 autores na rede, 0 arestas, 0 atores em multiplas frases. O grafo esta vazio, o que e consistente com os 287 textos unicos da Camada 3.

**Leitura pericial da Secao 9.6:** as duas menores entropias de caractere entre os seis autores de maior volume sao `@FilipeSouto-u9f` (3,113, monotema 60 %) e `@Jabacomfarinha` (3,722), e ambas seguem dentro da faixa humana do gabarito (H_char acima de 2,2); `total_perfis_suspeitos` e 0. Nenhum dos 6 autores de maior volume esta cadastrado em dossie anterior, e os 2 cadastros detectados tem IMC 50 e 52 com uma mensagem cada, polo `None` -- o polo do cadastro nao e confiavel nesta base e nao sustenta classificacao de campo.
"""

NARRATIVA["PUBLICO_INCLINACAO"] = """## 10. Inclinacao do publico, resolucao temporal e confronto com o Motor V2

A classificação de inclinacao desta secao e **por marcador lexical de primeira coincidencia, com polos
exclusivos**: cada comentario recebe no maximo um rotulo, o do primeiro padrao que casa no texto. Isso quer
dizer que os rotulos medem apenas a fala que nomeia polo ou metodo, e que a maioria silenciosa (68,7 % sem
marcador) nao e redistribuida por inferencia. Os vereditos de fato das alegacoes estao no Volume 02 (Secoes 4
e 5) e nao se repetem aqui; o que se registra e o que o publico fez com elas.

**Normalizacao aplicada as celulas de exemplo:** as quebras de linha do comentario viram ⏎, barras verticais
viram /, e sequencias de duas ou mais interrogacoes finais sao reduzidas a uma unica (o texto integral esta
no JSON da fonte, cujo SHA-256 abre este volume). Nenhuma outra alteracao foi feita; o vocabulario, a ortografia e a
pontuacao restantes sao os do coletor.

### 10.1 Contagem e exemplos por marcador lexical

| Marcador lexical | Comentarios | % da base (291) |
| :--- | :--- | :--- |
| sem marcador / neutro | 200 | 68.7 % |
| critica ao metodo do convidado | 30 | 10.3 % |
| metodo do podcast | 16 | 5.5 % |
| apoio ao convidado | 15 | 5.2 % |
| politica: campo Lula/PT | 15 | 5.2 % |
| politica: campo Flávio/PL | 9 | 3.1 % |
| trabalho e CLT | 6 | 2.1 % |
| **Total da base** | **291** | **100,0 %** |

#### 10.1.1 Critica ao metodo do convidado (30 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 29 | `@arthurasobrab9093` | esse cara desvia de todos os argumentos do rodrigão entrando em assuntos diferentes |
| 21 | `@allanoliveira1980` | O convidado é a expressão maior do senso comum. |
| 16 | `@leandrooliveira6623` | Que agonia é ouvir alguém nos primeiros estágios do dunning-kruger. Tem a profundidade de um pires. |
| 14 | `@butcher_USP45` | Um pseudo especialista em senso comum. Merece um prêmio quem conseguiu ouvir esse cara falando por 4h |
| 13 | `@andrepierrot89` | Quase 4 horas de senso comum e pura falta de argumento... raso DEMAIS, só vomita preconceito e parcialidade. ⏎ Parabéns por aguentarem, Rodrigão e Robertinho. |
| 11 | `@jhonilucas5721` | O cara é uma metralhadora de senso comum |
| 6 | `@troll315` | Mais um doidinho de bairro arrotando senso comum, parabéns pela paciência, eu não aguentei chegar nos primeiros 30 minutos ⏎ Chamem alguém inteligente de direita, pelo menos ⏎ Esse é mais um que |

#### 10.1.2 Metodo do podcast (16 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 38 | `@E.d.s.o.n_S.i.l.v.a` | O "problema" do Podcast 3 Irmãos é que eles subiram muito o nível do debate com Breno, Machado, Jones, Michele, Farinazzo, Humberto, Elias etc Nada contra o Negão, parece ser gente boa, ocor |
| 8 | `@afmg4559` | Essa é a democracia de vcs, só caras de esquerda podem ir no 3 irmãos? kkkk ⏎ Público desse podcast está mto ideológico, não era assim há anos atrás... |
| 3 | `@Sergioramos-zd9wn` | É importante o podcast trazer também convidados de direita, pra gente lembrar quão limitados eles são. |
| 3 | `@jfjuniorr` | Esse tonto falando do correio! Pergunta de o correio americano tem lucro! |
| 3 | `@Lauriiii123` | So queria dizer que ontem vi o vosso chat pela primeira vez,e com todo respeito é muita gente mal educada, de verdade nunca tinha visto nada igual, que porcaria, sou angolana, acompanho algu |

#### 10.1.3 Apoio ao convidado (15 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 72 | `@EstevanLucas.7` | Parabéns pela paciência Rodrigão... convidado dolorido de ouvir.... infelizmente eu desisti e não aguentei terminar o episódio... |
| 14 | `@guilhermegerhardt16` | Programa excelente, bom ter ideias diferentes na mesa, Alessandro sempre é um ótimo convidado onde for. |
| 6 | `@bauvillesequilhos9857` | Nunca vi um discurso tão equilibrado!! O cara é muito sensato. |
| 4 | `@eltoncerqueira898` | Esse pod cast é muito bom quando aborda outras questões.. ⏎ Mais politicamente são inviezado.. ⏎ Desonestos com a audiência... ⏎ Potencializando a polarização no Brasil ⏎ Parabéns pelo sucesso do ca |
| 3 | `@patriciaejlersjensen3889` | Rodrigão como sempre a sensato e paciência. |

#### 10.1.4 Politica: campo Lula/PT (15 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 5 | `@coolrosinhadacidinha` | VER O ALESSANDRO PASSAR PANO É MUITO TRISTE ... PREFEITOS DO PL OU COLIGADO AO FLÁVIO IMPEDIRAM SIM ÔNIBUS DE SAÍREM DA GARAGEM O PT PEDIU PRA PRORROGAR NESSAS CIDADES .. FLÁVIO TAMBÉM PEDIU |

#### 10.1.5 Politica: campo Flávio/PL (9 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 16 | `@HipsterTv-xo7co` | Desculpa 3 irmaos... conseguir chegar bem longe aos 35 min. O kra dizer que nao teve problemas em SP quando o propria camara de SP tao caçando a cabeça do prefeito é complicado, esse cara na |
| 7 | `@gknaparada` | @brenomelopb Vamos aplicar o capitalismo chinês aqui então, terras 100% públicas, bancos quase 100% públicos, 350.000 estatais, controle do mercado financeiro, e partido único comunista? |
| 4 | `@hanaprates2390` | Exemplo de lucro de uma estatal foi, durante o Governo Bolsonaro, a Itaipu Binacional deu lucro e, com o dinheiro, foi construída a pinte entre Brasil e Paraguai que, há anos, não saia do p |
| 3 | `@Wesker-k9f` | ​​ @gknaparada Vamos, mas substitua o Partido Comunista por um partido local, inserido na realidade política brasileira, que persiga qualquer tentativa de conduzir essa sociedade ao ideal ma |

#### 10.1.6 Trabalho e CLT (6 comentarios)

| Curtidas | Autor | Texto publicado (verbatim do coletor) |
| :--- | :--- | :--- |
| 12 | `@PhilipJoseph-o2t` | Sou nacionalista, normalmente converso com a esquerda, muito mais com a esquerda do que a direita, mas pelos comentários arrogantes e repugnante que presenciei hoje pela galera da esquerda p |
| 3 | `@Jabacomfarinha` | REALIDADE DO TRABALHADOR QUE NAO PODE SE COMPROMOMETER,MAS FALA O QUE ACHA DE FORMA AMIGAVEL. |

#### 10.1.7 Leitura pericial da inclinacao

* **A critica ao metodo do convidado supera o apoio ao convidado por 2 para 1** (30 contra 15 comentarios; 10,3 % contra 5,2 % da base) e, sobretudo, supera em curtidas: quatro das cinco primeiras posicoes do ranking de engajamento (72, 60, 40 e 38) sao desqualificacao de metodo, nao de campo politico. A posicao restante (52, `Só terminei esse episódio porque gosto muito de vocês`) é fidelidade à casa — que coexiste com a crítica ao convidado.
* **O vocabulario e o veredito.** `negao` aparece 49 vezes e `cara` 46, mas o par decisivo e `senso` (26) com `comum` (33), colado em 18 comentarios. A base nao discutiu as alegacoes: discutiu a ausencia de metodo ao formula-las.
* **Campo politico:** 15 comentarios no campo Lula/PT contra 9 no campo Flavio/PL. Somado aos 16 comentarios de `metodo do podcast` (que cobram tanto o convidado quanto a propria casa), o perfil e de audiencia que se posiciona majoritariamente contra o convidado, mas que nao o trata como adversario eleitoral externo: trata como hospede decepcionante.
* **Nao ha sinal de coordenacao na opiniao, e isso tambem e um achado:** os 200 comentarios sem marcador indicam que a reacao nao foi reduzida a um script de campo. A unanidade tematica (o mesmo termo `senso comum` em autores distintos, sem sobreposicao textual) e convergencia, nao coordenacao.

### 10.2 Resolução temporal real do acervo
- `resolucao_seg` devolvido pelo coletor: 86400 s → 224 comentários, 3600 s → 64 comentários, 60 s → 3 comentários
- padroes de tempo_relativo: N day ago -> 197, N hours ago -> 58, N day ago (edited) -> 18, N days ago -> 9, N hour ago -> 4, N minutes ago -> 3, N hours ago (edited) -> 2
- carimbos derivados (`timestamp`): 30/10/2026 15:35 a 02/11/2026 03:19 UTC (janela de 59.7 h); `origem_timestampo` = [('bracket_tempo_relativo', 291)]
- capturado em: [('1793590513', 291)]
- 197 de 291 comentários declaram apenas "1 day ago": a resolução mediana de 86.400 s publicada na Camada 1 decorre disso, e não de estimativa do analista.

### 10.3 Telemetria do Motor V2 (confronto) — forense_xEzcY5yQVnM.json
- cadencia_valida: **False** · resolução mediana: 86400 s · bucket: 86400 s
- chaves de telemetria: total_com_timestamp=291, total_sem_timestamp=0, cadencia_valida=False, bucket_seg=86400, aviso=resolução temporal de 86400s → janelas de 24 h; cadência por minuto é inexistente, mensagens_fora_do_zscore=0
- entropia: {"global": {"media_shannon_char": 4.003, "media_shannon_palavra": 3.754, "media_herdans_c": 0.972, "sinteticos_estimados": 2, "organicos_estimados": 280}, "clusters": {}}
- near-duplicates: {"total_textos_analisados": 287, "textos_unicos": 287, "pares_jaccard_confirmados": 0, "grupos_near_dup": 0, "total_scripts_confirmados": 0, "total_scripts_suspeitos": 0, "total_ruido_filtrado": 0, "total_exact_scripts": 0, "scripts_coordenados_multi_autor": [], "scripts_suspeitos": [], "ruido_filtr
- DISARM: {"ttps": [], "total_ttps_detectados": 0}
- ACH: {"hipoteses": {"H1": "Reação Popular Orgânica e Espontânea", "H2": "Militância Emocional Sem Coordenação Central", "H3": "Operação de Influência Coordenada (CIB / Astroturfing)"}, "evidencias": [], "inconsistencias": {"H1": 0, "H2": 0, "H3": 0}, "hipotese_vencedora": "H1: Reação Popular Orgânica e Espontânea", "confianca_pct": null}
- watchlist: []
- profiling: {}
- chaves de topo do JSON: total_messages, video_id, telemetria, entropia, near_duplicates, profiling_autores, rede_coordenacao, clusters, disarm_ttps, ach_heuer
"""

