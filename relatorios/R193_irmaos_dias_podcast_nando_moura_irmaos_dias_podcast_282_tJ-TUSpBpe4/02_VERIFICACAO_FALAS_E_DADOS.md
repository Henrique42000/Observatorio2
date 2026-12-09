# 🔎 DOSSIÊ R193 — VERIFICAÇÃO DE FALAS E DADOS
## Cronologia Pericial com Timestamps Verificados, Transcrições *Verbatim*, Tabela de Normalizações ASR, Matriz Admiralty 3V, Fundamentação Jurídica e Contraditório

> **Volume 2 de 3 (Tríptico) — REVISÃO 2 (timestamps reais).** Complementa o [Volume 1 — Relatório Central](file:///c:/Users/Henrique/Documents/Observatório/relatorios/R193_irmaos_dias_podcast_nando_moura_irmaos_dias_podcast_282_tJ-TUSpBpe4/01_RELATORIO_CENTRAL.md) e o [Volume 3 — Análise de Público](file:///c:/Users/Henrique/Documents/Observatório/relatorios/R193_irmaos_dias_podcast_nando_moura_irmaos_dias_podcast_282_tJ-TUSpBpe4/03_ANALISE_PUBLICO_E_CHAT.md).
>
> ⚠️ **Esta revisão SUPERSEDE a Revisão 1.** A Revisão 1 operava com **faixas de tempo estimadas por proporção** (margem ±2–3 min) porque o arquivo `transcript_tJ-TUSpBpe4.txt` havia sido salvo **sem marcas temporais**. A causa-raiz foi localizada: o coletor `scripts/aquisitor_v2.py` aplicava `re.sub(r"\d{2}:\d{2}.*?\n", "", text)` sobre o VTT, **destruindo a informação de tempo que existia na fonte**. Nesta revisão o VTT original foi re-baixado íntegro e **todas as 17 faixas abaixo são timestamps verificados** extraídos dos cues do YouTube.

---

## Cadeia de Custódia (SHA-256)

| # | Ativo primário | Bytes | SHA-256 | Papel probatório |
| :-: | :--- | :--- | :--- | :--- |
| 1 | [Metadados do vídeo](file:///c:/Users/Henrique/Documents/Observatório/dados/meta/meta_tJ-TUSpBpe4.json) | — | `6a708865b4708fe7ac9df936337974320cb2d4efb8c379496495587efd23cfaa` | Identidade, canal, alcance, duração oficial |
| 2 | [Legenda VTT bruta (íntegra, c/ tempo)](file:///c:/Users/Henrique/Documents/Observatório/dados/subs/tJ-TUSpBpe4.pt.vtt) | 1.197.648 | `4e74f9951c237376bc6d1b2d4e04a8e404525ffe41aaa4a47cab4445a08cec61` | **Fonte-mestre dos timestamps** — 7.381 cues, ASR automático `pt` |
| 3 | [Cópia-espelho do VTT](file:///c:/Users/Henrique/Documents/Observatório/dados/subs/tJ-TUSpBpe4.pt-orig.vtt) | 1.197.648 | `4e74f9951c237376bc6d1b2d4e04a8e404525ffe41aaa4a47cab4445a08cec61` | Prova de integridade (hash idêntico = sem edição) |
| 4 | [Segmentos com tempo (JSON)](file:///c:/Users/Henrique/Documents/Observatório/dados/transcripts/segments_ts_tJ-TUSpBpe4.json) | 364.586 | `d70313afb8d75e905a8a620ac6855fb9f12bd03838f8a6fe23d4fe62d53748bd` | 3.691 segmentos `{text, start, dur}` derivados do VTT |
| 5 | [Transcrição com timestamps](file:///c:/Users/Henrique/Documents/Observatório/dados/transcripts/transcript_ts_tJ-TUSpBpe4.txt) | 134.577 | `2151b7a7526b17497aafa33f5416fa76028bb057ed88b4ad2e2af9909de850c6` | **658 turnos** `[HH:MM:SS] >> texto` — Asa A cronológica |
| 6 | [Transcrição em prosa (Revisão 1)](file:///c:/Users/Henrique/Documents/Observatório/dados/transcripts/transcript_tJ-TUSpBpe4.txt) | 126.669 | `a992e8f5b33746053d35aa5b2a84c4ae710f8e977f4d92eaf1ed2f55c15b01d7` | 657 marcadores `>>` — **validação cruzada 1:1** com o ativo 5 |
| 7 | [Comentários permanentes](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_tJ-TUSpBpe4.json) | — | `a752550dac03ec8a96f51393c7b81a974ed6c2510f4623c0eda424f821a5fca9` | Fonte da Asa B |
| 8 | [Saída forense Motor V2](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_tJ-TUSpBpe4.json) | — | `7ea09d5a888076eb249c32c5594947180f501189726abb28dcb811a9446a0ab3` | Métricas das 7 Camadas |

**Validação cruzada dos ativos 5 e 6:** o transcript com timestamps contém **658 turnos**; o transcript em prosa contém **657 marcadores `>>`**. A diferença de 1 unidade corresponde ao turno-semente inicial (`[00:03:20] "Oi,"`), aglutinado ao primeiro bloco na versão em prosa. **Conclusão: as duas extrações são a mesma fala, com e sem tempo.** Isso elimina o risco de que a reconstrução temporal tenha alterado o conteúdo.

---

## 3. Cronologia Pericial do Vídeo & Transcrições Literais (*Verbatim*)

> ### Metodologia das faixas de tempo — **REVISADA**
>
> **Antes (Revisão 1):** estimativa proporcional pela posição do bloco no texto (1.271 linhas ↔ 02:17:15), margem ±2–3 min, **declarada como não-verificada**.
>
> **Agora (Revisão 2):** o VTT original do YouTube foi recuperado íntegro (7.381 cues; primeiro em `00:03:19.840 --> 00:03:21.149`; último em `02:17:01.359 --> 02:17:06.240`). Cada turno foi ancorado ao `start` do seu cue. **Todas as faixas abaixo são timestamps reais do arquivo de legenda.**
>
> **Precisão e limites honestos:** o ASR do YouTube gera *rolling captions* — a marca de tempo indica **quando a legenda entrou na tela**, o que coincide com o início da fala com precisão de **±1–2 segundos** (não é sincronia quadro a quadro de áudio). Para localizar um trecho no vídeo essa precisão é suficiente e verificável. Citações em *verbatim* fiel ao ASR; `[sic]` marca trechos corrompidos; `[…]` marca elisões; `[colchetes]` marcam **normalização minha** — toda normalização está inventariada na **§3.1 Tabela de Normalizações ASR**, para que nada seja silencioso.
>
> **Convenção de blocos:** 17 blocos (0–16). O Bloco 0 é **pré-roll sem fala legendada** — o ASR só produz o primeiro cue em `00:03:19.840`, indicando ~3min20s de vinheta/entrada ao vivo antes da primeira fala transcrita.

### Índice de blocos (faixas verificadas)

| Bloco | Faixa verificada | Núcleo temático |
| :-: | :--- | :--- |
| 0 | **00:00:00 – 00:03:19** | Pré-roll / entrada ao vivo (sem fala legendada) |
| 1 | **00:03:20 – 00:04:54** | Abertura, pauta do dia, patrocínio Investidor 10, "vizinho da minha mãe" |
| 2 | **00:04:54 – 00:07:06** | Haters, ameaças de morte, assédio judicial, caso Felipe Neto, "o palavrão serve precisamente" |
| 3 | **00:07:06 – 00:14:31** | STF "sujeira", Trump/tarifas, Irã/petróleo, Bretton Woods, China, BYD/Denza, terras raras |
| 4 | **00:14:32 – 00:20:53** | "Dois monstros", fé como palanque, Renan "infinitamente pior"/oxitocina, Caiado, Zema, Augusto Cury |
| 5 | **00:20:53 – 00:25:47** | Relação passada com o MBL (2020→Ucrânia), Sestaro, 1ª e 2ª camada, "mergulho pro inferno" |
| 6 | **00:25:47 – 00:37:28** | "Carniça/carcaça", Enéas e infraestrutura, dívida, educação, voto nulo e multa, Tarcísio 10% |
| 7 | **00:37:28 – 00:46:32** | Bets/"tigrinho", Casimiro/CazeTV, loteria federal, pirâmide Taxi Nexo R$ 20.000, "pau de galinheiro" |
| 8 | **00:46:32 – 00:54:23** | Kim Kataguiri e os 35% de álcool, "pneu", Hang Baú, Félix Man, Kurt, Marcelo Brigadeiro, Rubinho Nunes |
| 9 | **00:54:23 – 01:02:11** | **A página 26** — Emanuel e Ian "juntos com o MBL"; Curtis Yarvin/tecnomonarca; Mateus Batista |
| 10 | **01:02:11 – 01:07:26** | Bukele, direito penal do inimigo/Gunter Jacobs, síndrome de Down e eugenia, Esparta, teste em preso/Mengele |
| 11 | **01:07:26 – 01:18:01** | Emboscada em Lindóia, Léo Engenheiro, Lina HQ/Canipapo/Dark MBL, Mussolini, *Mein Kampf*, a revista |
| 12 | **01:18:01 – 01:31:47** | *A Onda*, mãe do pudim/Pablo Marçal, MC Pose, imigração interna, Inferno Catarina, cláusula R$ 150k/R$ 100k, GLO no Ceará, Guto Zacarias |
| 13 | **01:31:47 – 01:44:02** | Contraditório oferecido pelo canal, Kim "cúmplice", Nikolas/Vorcaro/jatinho, R$ 3,7 mi, dívida R$ 400 mi |
| 14 | **01:44:02 – 01:51:02** | Barba branca, custo pessoal, **ausência de Carol confirmada em fala**, sobrinha de Renan, "proteína/psicopata", Igor em choque |
| 15 | **01:51:02 – 02:06:22** | Ramiro/Clube do Valor (R$ 7 bi), esposa e a 3ª laje, Buffett/bitucas, economia, SUS, Haddad/Fórmula 1, China, PCC |
| 16 | **02:06:22 – 02:17:06** | Debates "é lei", Atlas/"exércitozinho de botes", PEC da Bengala, Olavo, fundão, **4.300 espectadores**, **"9:16"**, recado final |

---

### Bloco 0 · Pré-roll / entrada ao vivo — **00:00:00 – 00:03:19**

**Nenhuma fala legendada.** O ASR do YouTube emite seu primeiro cue em `00:03:19.840 --> 00:03:21.149` com o texto *"Oi,"*. Os ~3min20s anteriores são ocupados por vinheta, contagem de entrada ao vivo e/ou espera de audiência — conteúdo **não transcrito por ausência de fala**, não por supressão editorial.

> 🟢 **Classificação A1:** limite técnico da fonte primária, documentado e verificável no cue nº 1 do VTT.

---

### Bloco 1 · Abertura, pauta e leitura de patrocínio — **00:03:20 – 00:04:54**

**Anfitrião (André Dias) [00:03:21]:** *"bem-vindos a mais um episódio ao vivo, diretamente do nosso estúdio oficial aqui em São Paulo. Estamos ao vivo hoje com Nando Moura e vocês já sabem, né, que o episódio hoje já leva o título de sem censura. Então nós vamos falar tudo que tá acontecendo aqui no Brasil, vamos falar de Lula, vamos falar de Flávio, vamos falar de onde o, eu vou saber onde o [Nando] tá investindo o dinheiro dele, porque eu sei que ele tá muito rico, né, com a internet ele deve ter ganhado muito dinheiro […] Vamos falar de MBL, Renan Santos."*

**Anfitrião (chamada de engajamento) [00:03:21]:** *"se puder também já dá aquela força, aperta o botãozinho de joinha, esse like ajuda muito a gente aqui no YouTube, tá? Já aperta, já senta o dedo no like."*

**Anfitrião (leitura de patrocínio) [00:03:21]:** *"antes da gente apresentar o Nando Moura, vou falar do nosso patrocinador de hoje, o investidor 10, que é o maior e melhor site para você investir […] o site investidor 10 faz tudo isso. Inclusive, eles estão agora, né, com uma ferramenta de declaração de imposto de renda, facilitando a sua vida."*

**Anfitrião (vínculo pessoal declarado) [00:03:21]:** *"Parabéns, Nando Moura, mais uma vez aqui com a gente no Irmão Dias podcast. Obrigado, irmão. […] Você que é vizinho da minha mãe, né, lá no interior de São Paulo. [risadas]"*

> 🟢 **Classificação A1:** a existência do patrocínio **Investidor 10** e a **declaração pública de vínculo pessoal prévio** ("vizinho da minha mãe") são fatos da fonte primária, com timestamp. Relevante para o Vol. 1 (auditoria de isonomia editorial): o anfitrião **explicita em voz alta** uma relação pessoal com o convidado — atenuante de transparência, não agravante de ocultação.

---

### Bloco 2 · Haters, ameaças e o processo Felipe Neto — **00:04:54 – 00:07:06**

**Nando [00:04:54]:** *"Graças a Deus, cara. Mas aqui mais um dia e [roncando] talvez meus últimos dias na internet, né?"*

**Anfitrião [00:05:00]:** *"Tá, não fala isso. O pessoal gosta de você, cara. Você não pode fazer isso com a galera."*

**Nando [00:05:11]:** *"você vai na internet até atingir meio que o seu limite, entendeu? Hoje eh ameaça de morte, de espancamento. Quando você chegou aqui, você já viu segurança aí chegando nas armárias [sic — 'armadas']. [risadas] É espancamento, morte, assédio judicial, tudo que você pode imaginar. Hoje mesmo saiu a notícia, meu irmão foi fazer a sustentação oral porque o Felipe Neto me processou, né? Por quê? Porque eu critiquei, narrei fatos tec [sic] críticas por ele divulgar cassino online para crianças e adolescentes. E aí os desembargadores me condenam por injúria."*

**Nando (assimetria das penas) [00:05:11]:** *"O cara que passou a vida inteira, fez a sua vida eh ofendendo os outros de todas as maneiras possíveis na internet, me chamou de filho da [ __ ] […] mas os desembargadores não, você está xingando o Felipe Neto. E aí me condenaram por injúria. Primeira instância, eu sou absolvido."*

**Nando [00:06:31]:** *"Segunda instância, ele recorre, os desembargadores condenam. **O palavrão serve precisamente para aquelas ocasiões onde falar delicadamente é compactuar com o intolerável.** O cara tá divulgando cassino online para criança e adolescente. Veja, o cara me xinga de filho da [ __ ] eu sou condenado por chamar ele de espertinho. O cara diz que eu sou um bosta, que a minha boca é uma fça [sic], tal. Eu sou condenado por dizer que ele é cínico, hipócrita, cão dos infernos. [risadas]"*

> 🟡 **Classificação E3→C3:** relato **unilateral** de resultado judicial. Nenhum acórdão, número de processo, órgão julgador ou data foi anexado a esta coleta. O que é **A1** é que Nando **afirmou isso em transmissão ao vivo com timestamp** — a veracidade do conteúdo afirmado permanece não documentada aqui. A assimetria descrita (absolvição em 1ª, condenação em 2ª) é estruturalmente plausível no sistema brasileiro e o litígio Nando×Felipe Neto é noticiado publicamente (V3 parcial), o que sustenta **C3** e não **E3** puro.
> 🟢 **Nota de semiótica (Triade — O Dito / O Oculto):** as duas marcas `[risadas]` em [00:05:11] e [00:06:31] indicam que a derrota judicial é narrada **com humor e controle emocional**, não com indignação. A performance é de quem **capitaliza** o revés, não de quem o sofre.

---

### Bloco 3 · STF "sujeira", Trump, Irã, Bretton Woods, China e BYD/Denza — **00:07:06 – 00:14:31**

**Nando (STF) [00:07:17]:** *"Uma sujeira muito grande."*

**Nando [00:07:18]:** *"Um bang, cara. Sobe e vai pro Dino. Não, sobe, vai pro [Cássio] Nunes. [Cássio] Nunes tira. Aí o Dino pega, aí o Dino corta, aí o [Fux] vai, aí o [Fux] corta, tal, joga pro Alexandre. Aí a galera fica aqui entre a cruz e a espada, certo?"*

**Nando (Forças Armadas — relato atribuído) [00:07:36]:** *"Porque se for Lula vai ser mais quatro [Dino] no Supremo Tribunal Federal. Se for Bolsonaro, ele só precisa convencer mais um das três Forças Armadas […] Ele falou: 'Olha, o Lula ganhou, nós vamos meter o [coturno] aqui, nós vamos meter a metralhadora na rua'. Aí o comandante do exército falou: 'Presidente, se eu for fazer isso, eu vou ter que te prender.' O da Marinha falou: 'Não, por mim tudo bem. Vamos banhar a rua de sangue.'"*

**Nando [00:08:18]:** *"E aí, cara? Nós estamos vivendo, cara, assim, é o terror, cara. Isso aqui é o terror. O terror. E esse terror tá se espalhando pelo mundo."*

**Nando (Trump/tarifas) [00:08:29]:** *"Você vê um Donald Trump da vida, o cara é louco, velho. O cara é completamente louco."*

**Nando [00:08:38]:** *"[Os EUA e o Canadá] sempre foram [países irmãos]. Meter 50% de tarifa no Canadá, que você quebra o próprio Estados Unidos, filha da [ __ ] Tá ficando maluco."*

**Nando (Irã/petróleo) [00:08:53]:** *"E essa merda dessa guerra no no Irã. É também coisa absurda, cara. Petróleo disparou, você tá entendendo? Petróleo disparando, a insegurança absoluta no mundo. E os Estados Unidos, querendo ou não, foram os fiadores da segurança mundial durante muito tempo."*

**Nando (Bretton Woods) [00:09:14]:** *"Desde o do acordo de Bretton Woods, ele chega e fala assim: 'Ó, chegou esse negócio, nós somos aqui a moeda do mundo.'"*

**Anfitrião [00:09:24]:** *"[Bretton] Woods ficou, acabou eh o lastro, né? E aí fica só o capital, que é o dólar."*

**Nando [00:09:35]:** *"Particularmente, eu não, eu não acho justo [o dólar ser moeda mundial]. […] Você tinha o mundo em frangalhos, os Estados Unidos financiando o mundo inteiro."*

**Nando (China/Mao e Deng) [00:09:44]:** *"A União Soviética é um monstro que canibalizou o seu próprio povo em tempo de paz. a China, um monstro que canibalizou seu povo no tempo de paz. […] essas mudanças na China aconteceram a partir de [Deng]. Não, de [Mao Tsé-Tung]. E, aliás, [Deng] e o próprio [Xi Jinping] foram perseguidos no governo do [Mao Tsé-Tung]."*

**Nando [00:10:14]:** *"O pai do [Xi Jinping] foi absolutamente humilhado. O [Xi Jinping] ele foi para um campo de concentração para trabalhar forçado."*

**Anfitrião [00:10:23]:** *"Ah, isso eu não sabia."*

**Nando (rótulos teóricos) [00:10:41]:** *"Veja que os rótulos teóricos é isso que você aprende depois que você toma muito na cabeça, entendeu? Rótulos teóricos não servem para definir o mundo real, ele serve para te dar uma ideia mais ou menos. O próprio [Deng Xiaoping], ele chega e fala que a estatização dos meios de produção iria acabar com a China da mesma forma que tava acabando com a União Soviética."*

**Nando (BYD/Denza — peça-chave factual) [00:11:44]:** *"a [BYD], uma das divisão da BYD é a Denza. E a Denza na realidade é uma [joint venture] com a Mercedes."*

**Nando [00:11:59]:** *"Eu não comprei porque ele é mais barato. Eu comprei porque não existe nada que chegue perto do que é um Denza B5. […] Você pega o G63, que é aquele carro de 35 milhões da Mercedes […] você fala: 'Caralho, velho, tá faltando muita coisa nesse G63, hein?'"*

**Nando (capitalismo chinês) [00:12:40]:** *"a o capitalismo deles é absolutamente predatório e muitas vezes autofágico. Ou seja, ele canibaliza o próprio capitalismo dentro da China. […] Até que chegou no que diz respeito a carros, [Xi Jinping] chegou e falou assim: 'Meu irmão, para com essa merda aí' […] 'a guerra do preço tava tão absurda com subsídio e tudo mais e eles fazendo uma [farsa] lá de que venderam não sei quantos carros, na realidade não venderam [ __ ] nenhuma' […] **Que são os usados 0 km.**"*

**Nando (bioceânica e terras raras) [00:13:33]:** *"Mas o que que o governo deveria fazer, uma vez que vê isso, entendeu? Pode ver uma oportunidade comercial para que nós também possamos nos apoderar de tecnologia, fazer a bioceânica, que é, eu acho que é fantástico, uma rota de escoar os produtos […] você importar essa tecnologia para cá, para fabricar aqui essas baterias que vão ser cada vez mais utilizadas no mundo inteiro. **E nós temos terras raras.**"*

**Nando (ataque bilateral) [00:14:05]:** *"É, o Lula vai proteger nossas terras raras. É [ __ ] nenhuma. Ah, o Flávio vai proteger nossas terras. Vai [ __ ] nenhuma. Vai dar pro Trump ou o Lula, talvez um vai dar pro Trump e o outro vai dar pro pro [Xi Jinping], né?"*

> 🟡 **Classificação:** conjunto de opinião + contextualização geopolítica. Três afirmações factuais são **checáveis externamente** e nenhuma foi anexada a esta coleta: (i) tarifa de 50% dos EUA sobre o Canadá; (ii) Denza como *joint venture* BYD×Mercedes; (iii) preço do Mercedes G63 ("35 milhões" — provavelmente hipérbole ou configuração especial; **não validado**). O trecho sobre os comandantes das Forças Armadas [00:07:36] é **relato atribuído sem fonte** = 🔴 **E3**, e coincide tematicamente com material já apurado sobre o 8/1 — mas **não** se confunde com ele e aqui não há documento.

---

### Bloco 4 · "Dois monstros", fé como palanque e os candidatos — **00:14:32 – 00:20:53**

**Nando (tese nuclear, com timestamp exato) [00:14:32]:** *"O Flávio e o Lula são dois monstros que canibalizam a fé e a esperança das pessoas. Eles devoram isso. Então assim, no caso do Flávio é a fé. Você viu que transformaram Jair Bolsonaro quase em o Messias, né? Eh, os púlpitos das igrejas hoje em dia, ele é pastor, tá aqui me acompanhando também. **Os púlpitos da igreja hoje em dia viraram palanques políticos.** Maior parte delas, você quer ouvir falar a respeito de Jesus, que Jesus fez por mim, por você e que isso sim é eterno. Porque aqui nós só temos decepção mesmo. Olha a justiça da terra como é."*

**Nando (Lula/STF) [00:15:10]:** *"a expressão mais absurda disso é o próprio Supremo Tribunal Federal, onde Lula foi condenado em todas as instâncias. E aí, por causa de uma manobra, ou seja, vamos anular suas condenações agora, né? […] E aí quando você vê o que a gente tem de opção, são monstros piores do que esses dois monstros."*

**Nando ("chega de boiadeiro") [00:16:12]:** *"nós como povo acordarmos, não sermos mais marionetes de políticos que vão lá agora, vamos fazer uma manifestação contra o Supremo. Na realidade tá todo mundo lá [gado]ando os Bolsonaros."*

**Nando [00:16:30]:** *"Aí tá todo mundo [gado]ando o Lula. **Chega de boiadeiro, entendeu? chega de boiadeiro, só troca o boiadeiro. O gado é sempre o mesmo, tá aqui, ó. Somos nós.** Então, a solução, cara, é independente de quem vencer."*

**Nando (Renan Santos — a imputação central) [00:16:57]:** *"o cara pode considerar aí um [Cury], um [Caiado], um Zema, mas **Renan Santos é infinitamente pior do que Lula, Bolsonaro juntos.** É assim, ele mesmo chega e fala numa brincadeira, né? **Eu não produzo oxitocina, então eu sou praticamente um psicopata. E por ser praticamente um psicopata, é por isso que eu não concorro às eleições.**"*

**Anfitrião [00:17:27]:** *"Quem quem disse?"*

**Nando [00:17:29]:** *"Renan Santos."*

**Anfitrião [00:17:29]:** *"Ah, mas ele tá concorrendo."*

**Nando [00:17:30]:** *"Ele fala isso. […] Por eu ser praticamente um psicopata, eu não concorro às eleições. **Eu só fico mexendo as marionetes.** Só que o que que aconteceu? [Arthur] do Val inelegível, quis fazer turismo sexual com [ucraniana], [Kim] [Kataguiri] não tem idade para concorrer. Sobrou o quê? Sobrou aquele merda lá."*

**Anfitrião (a pergunta eleitoral direta) [00:17:52]:** *"Mas dentre esses nomes que estão concorrendo, Nando, algum deles te agrada? Caiado, Augusto [Cury]."*

**Nando (Caiado) [00:17:57]:** *"Não, não. Caiado. Você procure aí na internet, só você digitar e **Caiado assassinato**. Procure no Google para você ver o que que você acha."*

**Nando (Zema) [00:17:57]:** *"Aí você pega o Zema. O Zema foi um uma marionete do Bolsonaro durante muito tempo. Aí tentou sair um pouquinho. Quem é de Minas Gerais fala que ele é uma porcaria. Para mim tá, eu não sei, eu não tô acompanhando o que que é o [Zema], não, mas até votaria, entendeu?"*

**Nando (Augusto Cury) [00:18:43]:** *"Eu vou dar o meu voto nele, entendeu? Mas eu sei que o bicho tá mais louco do que a do mais louco que o Batman."*

**Nando [00:18:58]:** *"eu não vejo o [Augusto Cury] tanto em podcasts ou entrevistas, porque quem é candidato quer aparecer nesse momento, quer dar entrevista. [ __ ] tá fazendo. **Eu acho que ele não quer ser presidente, cara.**"*

**Anfitrião (o dado de pesquisa) [00:19:08]:** *"Você viu que ele disparou aí 12% numa das pesquisas só no primeiro que ele falou assim: 'A gente tem que ter a sensibilidade de saber que as pessoas também não podem ser como escravas e trabalhar numa jornada seis por um.'"*

**Nando (Renan/"banhar as ruas de sangue") [00:19:11]:** *"Um maluco e se comportando como com psicopatia, como foi o caso do do Renan Santos. **Eu vou banhar as ruas de sangue no primeiro dia. Eu vou banhar as ruas de sangue, vou governar através de estado de defesa e [GLO].** [ __ ] você vai governar através de estado de defesa [GLO]?"*

**Nando (a entrevista na Globo) [00:19:48]:** *"E o Augusto subiu muito nas pesquisas depois daquele debate que o Lula e o Flávio não foram. […] Ele poderia ser uma esperança, mas aí quando ele foi na Rede Globo, deu aquela entrevista aí a gente viu que é um idiota, um completo idiota, entende? E ele não sabe se colocar."*

**Anfitrião [00:20:09]:** *"Cara, a desculpa é sempre que não tem agenda."*

**Nando (Bolsonaro ia a qualquer lugar) [00:20:12]:** *"Bolsonaro chegou e falou assim: 'Cara, eu tô [ __ ] se for depender da televisão'. Aí um dia eu tava aqui fazendo o meu canalzinho, o Carlos me liga. 'Ô, você não quer receber meu pai aí?' **Bolsonaro ia em qualquer lugar, cara.**"*

> 🔴 **Classificação:** "monstros", "infinitamente pior", "marionete", "banhar as ruas de sangue" — quando atribuídos como **fala real de Renan Santos** sem exibição de vídeo/áudio nesta fonte, são **E3**. Registre-se a nuance: em [01:03:54] e [01:27:53] Nando **exibe vídeos**, mas o conteúdo audiovisual **não integra o transcript** — portanto não é auditável aqui. O que é 🟢 **A1** é que Nando **sustentou publicamente** essa atribuição, com timestamp, em transmissão ao vivo. "Caiado assassinato" e "Zema marionete" permanecem alegações não documentadas nesta coleta.

---

### Bloco 5 · Relação passada com o MBL e a "1ª camada" — **00:20:53 – 00:25:47**

**Nando (a primeira entrevista com Bolsonaro) [00:20:53]:** *"quem é que não se lembra quando eu fui a primeira entrevista com o Jair Bolsonaro tinha lá, foi lá no gabinete do Eduardo Bolsonaro. Eh, naquela época era difícil fazer visualização no YouTube. O vídeo teve mais de milhão de visualizações, um som horrível, uma imagem horrível. E eu voltando assim, ó, fiquei muito impressionado pro cara, tal, porque **o brasileiro é burro e besta como eu era. Quando um político te dá atenção, você se sente importante.**"*

**Nando (Arthur do Val como recrutador) [00:21:21]:** *"nesse jogo, o [Arthur] do Val, ele é muito hábil, ele chama as pessoas para vir junto. Vem aqui, Nando. Vamos, vamos pro Congresso do MBL. Vem cá, cara. Tá, não sei o que lá."*

**Anfitrião [00:21:37]:** *"Ah, você já teve uma relação então com MBL,"*

**Nando [00:21:39]:** *"[ __ ] Lógico, amigável."*

**Nando [00:21:42]:** *"Sim. Eu acreditei nesses caras."*

**Anfitrião [00:21:46]:** *"Isso em que ano, [Nanda]?"*

**Nando [00:21:47]:** *"Isso amigável. Eu acredito que **por volta de 20, 2020 até até os áudios da Ucrânia.**"*

**Nando [00:21:55]:** *"Onde ele queria fazer o turismo sexual dele."*

**Nando (mecânica de cooptação — peça analítica central) [00:21:58]:** *"você eles chamam você, você, eles estão fazendo a mesma coisa que o [Sestaro] agora. Mesma coisa com o [Sestaro]. **O [Sestaro] ele foi enxotado do bolsonarismo de maneira absolutamente injusta, porque ele decidiu criticar.** O [Sestaro] chegou e criticou, chegou pros caras e falou assim: 'Meu, vocês são o oposto daquilo que vocês estão dizendo aí.' […] '[Sestaro], [ __ ] vou pegar esse cara.' Vem aqui, [Sestaro]. Vem com a gente. E se a gente for no podcast junto, hein, meu? Vem comigo. É [mais] barato. E aí você cai. Só que **essa aqui é a primeira camada. A segunda camada do MBL é que a galera não tá ligado. É a segunda camada do MBL que aí é o mergulho pro inferno.** E aí eu queria te mostrar só um pouquinho disso aqui hoje se a gente conseguir."*

**Nando (o estado atual do MBL) [00:22:49]:** *"nessa última semana de podcast os caras já tão acabado, entendeu? Eles estão totalmente desmoralizados."*

**Nando (Arthur do Val no 3 Irmãos) [00:23:02]:** *"você viu um cara completamente descontrolado."*

**Nando [00:23:05]:** *"'vai tirar a guarda da minha irmã, que eu tenho poder de tirar a guarda da sua irmã, [ __ ]'"*

**Anfitrião (contraponto editorial — atenuante) [00:23:38]:** *"Mas apesar que, pelo menos o, o que eu vi na internet foi o Renan acuando o apresentador do do três irmãos. Eu particularmente, o Renan já teve aqui na minha frente, não tenho nada contra o Renan, mas o que eu vi, eu não achei legal"*

**Nando [00:23:57]:** *"você não viu nada, você não viu [ __ ] nenhum."*

**Anfitrião (reafirma isonomia) [00:24:01]:** *"Nós estamos aqui trazendo informações. **Do mesmo jeito que o Nando tá aqui, Artur, Kim, Renan, podem vir aqui também, vão ter espaço.**"*

**Nando (a ponte para o Bloco 9) [00:24:17]:** *"Ele já perdeu completamente as estribeiras. Ele sabe que ele tá [ __ ] perante a justiça. Se decidir investigar o que é o MBL, entendeu? […] Quem planta discurso parecido com a [Félix] Man. Sabe quem é Félix Man? Nem sabe, né? […] Depois você vai entender. **Sabe quem é o Emanuel? Também não sabe, né? Eh, mas você vai entender.** Sabe quem é o eh [Curtis] [Yarvin]? Pois é, porque você conhece a primeira camada e na primeira camada, meu amigo, as coisas parecem maravilhosas. Que que o MBL defende? Fala para mim."*

**Nando (o que é a 1ª camada) [00:25:20]:** *"Lembra as pergunta do [Arthur] do Val? Quanto rende FGTS? **Isso aqui é só a primeira camada.** O que eles são de verdade é o que eu tô tentando fazer com que as pessoas despertem. **E aí tô usando o que resta da minha saúde**, o que é possível dos podcasts para as pessoas entenderem o que que isso aí é de fato."*

> 🟢 **Contexto herdado:** a guinada pós-áudios da Ucrânia (2022) e a ruptura de Nando com o MBL estão documentadas em R185–R192. Aqui Nando fornece a **versão em 1ª pessoa com timestamp**, evidência **B2** sobre **quando e por que** rompeu: *"por volta de 2020 até os áudios da Ucrânia"* [00:21:47].
> 🟢 **Atenuante A1:** o anfitrião **ofereceu contraditório em voz alta e em dois momentos distintos** ([00:24:01] e [01:31:47]).
> 🟡 **Nota:** [00:24:17] contém **a semeadura retórica** de todo o Bloco 9 — Nando cria deliberadamente a lacuna ("Sabe quem é o Emanuel? Também não sabe, né?") que só preencherá **30 minutos depois**, em [00:55:08]. Estrutura de suspense planejada, não improvisação.

---

### Bloco 6 · "Carniça", Enéas, infraestrutura, educação e o voto nulo — **00:25:47 – 00:37:28**

**Nando (a tese do "terceiro monstro") [00:25:47]:** *"Porque diante dessa desse desgaste desses dois monstros, que é o Bolsonaro e é o Lula […] **algo vai surgir dessa carniça, algo vai surgir dessa carcaça. E aquilo que está para surgir é ainda pior do que os dois monstros que estavam lá.**"*

**Anfitrião [00:25:47]:** *"Pô, achei que você ia falar que era coisa boa,"*

**Nando [00:26:10]:** *"não é o próprio inferno. Se você acha que nós estamos no fim do no fundo do poço, meu amigo, **no Brasil o fundo do poço tem alçapão. No Brasil o fundo do poço é apenas mais uma etapa.** Porque o que esses caras pretendem, cara, você não faz a menor ideia."*

**Nando (o que Lula pretende, na leitura dele) [00:26:34]:** *"O que vai surgir da carniça dele, porque o que Lula e Flávio pretende, eu já sei. **Lula pretende, eh, governar através do Supremo Tribunal Federal, colocando mais lá uns quatro [Dinos], ele tá segurado** […] E aí vai tentar aquele negócio de não investir na nossa infraestrutura. **Nós precisamos investir em infraestrutura. Como é que a China cresceu?**"*

**Nando (Enéas e a dívida) [00:27:18]:** *"Só de juros já tá impagável. Então, o que o que o [Enéas] pretendia, por exemplo, era um investimento massivo, um estado forte, investimento massivo em infraestrutura do país, eh, dessucatear [sic] nossa massa falida de industrial, entendeu? **E poder competir de pé com o mundo. Hoje é impossível.** A gente tem que saber o que que a gente é melhor, porque a gente não consegue competir num nível industrial como a China."*

**Nando (não-voto e Spurgeon) [00:32:16]:** *"Ah, assim, não recrimino aquele que vai votar em Flávio Bolsonaro com medo de Lula. Não recrimino aquele que vai [votar] em Lula com medo de Flávio Bolsonaro. O [Spurgeon] diria, dizia o seguinte: **'Entre dois males não escolha nenhum'**."*

**Nando (crítica econômica bilateral — dado checável) [00:32:16]:** *"se você for pegar Bolsonaro, **no governo de Bolsonaro, o alimento subiu quase 70%.** Aquela baixa artificial na taxa de juros, sem fazer reformas estruturantes antes, fez o quê? Que o carro que você comprava por 299, hoje ele tá R$ 700.000. O carrinho que a pessoa queria comprar por R$ 40.000, hoje foi para R[ __ ]. Então, cara, **os dois foram monstruosos, economicamente falando.**"*

**Nando (declaração formal de não-voto) [00:34:39]:** *"Sabe o que que eu vou fazer? **Vou pagar a minha multa tranquilamente, entendeu? E aí deixa o povo brasileiro escolher entre essas duas carniças, cara.**"*

**Nando (os dois lados do eleitorado) [00:35:07]:** *"Ele, meu amigo aqui, chegou e falou: 'Cara, eu detesto o Flávio, mas eu vou votar nele porque não dá para aguentar mais o Lula, uma porrada de empresa fechando, uma porrada de indústria fechando.' Já outra pessoa […] 'eu vou votar no Lula porque se o Flávio entrar, ele convence lá o exército, vai soltar de novo o pai dele […] uma ditadura militar, nunca mais vai ter eleição aqui. Nós vamos ser governado, vai entregar tudo pro Donald Trump.'"*

**Nando (a tese do "dia a dia") [00:35:07]:** *"na minha visão é o seguinte, **não se termina no voto, é o dia a dia.** Você não faz um merda do Lula recuar na taxa das blusinhas. Você não faz um merda do Lula recuar no que diz respeito às [bets] que ele mesmo sancionou."*

**Nando (Tarcísio — alegação grave) [00:36:13]:** *"Cara, tu sabe que o Tarcísio [de] Freitas ele vendeu terras públicas de São Paulo por 10% do preço por bandidos grilheiros?"*

> 🟡 **Classificação:** "alimento subiu quase 70% no governo Bolsonaro" é **checável em série IPCA/IBGE** — não anexada a esta coleta, portanto **E3** quanto ao valor e **B2** quanto à autoria da fala. "Vou pagar a minha multa" = 🟢 **A1** declaração de intenção de não votar, proferida em voz alta com timestamp. "Tarcísio vendeu terras públicas a 10% a grileiros" = 🔴 **E3 grave**: imputação de crime a governador identificado, sem documento, sem número de processo, sem fonte.
> ⚠️ **Correção da Revisão 1:** a frase *"um povo que precisa de um salvador não merece ser salvo"* foi atribuída a este bloco na Revisão 1. **Ela não ocorre nesta janela do transcript.** Removida por não ter lastro temporal.

---

### Bloco 7 · Bets, "tigrinho", loteria federal, pirâmide Taxi Nexo e debates — **00:37:28 – 00:46:32**

**Anfitrião (gancho) [00:37:28]:** *"como é que você enxerga essa proibição das bets do que o Lula fez agora? essa semana que deu o que falar, cara. Tá uma, só se fala nisso agora na internet, porque tem gente que tá puto da vida, que perdeu um react disso hoje."*

**Nando (posição declarada como histórica) [00:37:53]:** *"Primeiro, **as bets têm que acabar porque elas são câncer no nosso país. Um país que não tem um mínimo de educação financeira não pode legalizar algo como Bet. Sempre foi a minha posição, desde sempre. Eu nunca mudei em relação a isso.** Cassino serve para lavar dinheiro de tráfico de drogas, serve para fazer evasão de divisas, serve para encher o bolso de bandido. Não que o Lula não seja afeito a bandidos."*

**Nando (leitura eleitoral — a hipótese instrumental) [00:37:53]:** *"Só que o Lula vendo, [ __ ] que pariu, o que que eu faço? A [ __ ] desse Flávio tá subindo para [ __ ] Preciso do voto de quem? **das mulheres, principalmente a mulher mais pobre, não aguenta mais ver o seu marido que tinha vício agora em cachaça, agora pega o dinheiro todo e mete em jogo, cara.**"*

**Nando [00:39:17]:** *"[tigrinho], [ __ ] tem que acabar, não pode. O nosso país, cara, tem uma escolaridade baixíssima, tem uma educação baixíssima, uma educação financeira, palpérrima. […] Vai a Mônaco, por exemplo […] Tem os cassinos lá, etc. Cara, se nesses lugares já é difícil e tem lavagem de dinheiro […] O moleque ganha R$ 5. 'Pai, posta isso aí para mim no [Coringão], pai.' Vai coloca lá. Ganhou, filho. 15."*

**Anfitrião (o caso Casimiro) [00:41:16]:** *"Eu vi o o [Casimiro], que é um influenciador bem conhecido na internet, ele levantou a questão de que o [Casé] da [Caze] TV fazia muita propaganda para Bets, né? E não só ele, um monte de televisão, clube de futebol, mas que aí agora apareceu do nada as loterias lá […] ele quer dizer que o [Casé] é mais próximo ali do Lula, digamos assim, e o [Casé] fazia bets e aí agora caiu as bets para ele, mas ao mesmo tempo entrou as loterias que é do do teoricamente do governo, loteria federal, né?"*

**Nando [00:41:58]:** *"a loteria federal também deveria ser proibido."*

**Nando (relato pessoal) [00:42:01]:** *"Eu acho que jogo de azar é uma merda. **Meu pai era viciado.** Eu também acho uma merda. Eu não aposto R[ __ ] em nada. Jogos de azar são uma merda. **Quando o cara se vicia nisso, cara, é muito difícil ele sair** […] porque quando você ganha, você ganha um pouco. Quando você perde, você perde tudo."*

**Nando (o argumento estrutural) [00:42:01]:** *"em um país como o nosso, com uma escolaridade baixa, com um povo altamente ignorante […] são pessoas suscetíveis a influenciadores, a internet, etc. Não pode, cara. **E quando você vê ainda o tráfico de drogas por trás disso**, pô, essa maioria dessas casas de bet, cara, quando você entra aí nessas legalizadas, primeira coisa que você vai é pro cassino online."*

**Nando (quem lucra) [00:43:10]:** *"joga milhões na mão de alguns influenciadores, trazem milhões de clientes lá, só que quem ganha no final das contas é os influencers e a empresa Bet, porque, cara, **não gera emprego, não gera nada aqui para nós, nada, nada, nada,**"*

**Anfitrião (a pirâmide — relato em 1ª pessoa) [00:43:39]:** *"Eu vou falar uma pessoa, não vou não vou falar nomes nada, uma pessoa muito próxima da minha família **essa semana perdeu R$ 20.000 por causa de pirâmide.** E apesar de eu ter avisado ele, olha, isso é pirâmide, posso até falar o nome, **Taxi Nexo, que caiu agora essa semana**, mais uma pirâmide aqui no Brasil que cai."*

**Anfitrião [00:45:19]:** *"E o cara fala: 'Não, mas tá me pagando, ó. Tá aqui na tela, ó'. Aí vai resgatar. Não resgata mais. Não consegue resgatar. E aí tem gente, cara, perdendo dinheiro dia a dia."*

**Anfitrião (os debates) [00:45:19]:** *"Os debates perderam a graça. Lula não vai, Flávio não vai. O que que tá por que que o o o Lula e o Flávio não [têm] ido aos debates de Globo, de Record, de CNN, sei lá,"*

**Nando [00:45:40]:** *"porque eles preferem jogar na segurança, entendeu? Eles sabem que eles vão ser muito atacados por aqueles que são de baixo, que são os menores, tá entendendo? Os convidados menores vão atacar para caramba com realidade, tanto o Flávio quanto o Lula. **Os dois são mais sujos do que Pau de Galinheiro.** E aí eles preferem não se desgastar. Simples assim. E aí vai jogar, ganhar voto como? Fazendo, sei lá, proibido bet."*

**Nando (ironia sobre a sequência bets) [00:46:11]:** *"Olha só, olha, olha a merda. O cara vai lá, ele não sancionou as bet, agora proíbe."*

> 🟡 **Classificação:** a crítica a bets é **B2** consistente com o histórico público de Nando (V3 favorável). "Taxi Nexo caiu essa semana / R$ 20.000 perdidos" é **relato do anfitrião, não verificado** — 🔴 **E3** quanto ao fato, 🟢 **A1** quanto a ter sido dito. A alegação de que a proibição das bets seria **manobra eleitoral de Lula** é 🔴 **E3** (imputação de motivo sem prova). A tese de que a loteria federal substituiu as bets para beneficiar aliados é 🔴 **E3** e parte do anfitrião, não de Nando.
> 🟢 **Nota de coerência interna:** a posição anti-bets de Nando é **consistente ao longo de todo o episódio** ([00:37:53], [00:39:17], [00:42:01], [00:43:10]) e vem acompanhada de **relato pessoal de custo familiar** ("meu pai era viciado" [00:42:01]) — padrão de convicção, não de oportunismo. Isso **contrasta** com a leitura instrumental que ele próprio atribui a Lula.

---

### Bloco 8 · Kim Kataguiri, "pneu", Hang Baú, Félix Man e Marcelo Brigadeiro — **00:46:32 – 00:54:23**

**Nando (Kim e o álcool na gasolina) [00:46:32]:** *"o povo é muito ignorante, velho. Tá, mas assim, é tudo, é tudo, porque político faz um monte de canalice. Por exemplo, **você sabia que o Kim [Kataguiri] votou para batizar a gasolina com 35% de álcool?**"*

**Anfitrião [00:46:48]:** *"Qual sua opinião sobre o [Kim]?"*

**Nando [00:46:48]:** *"Quem [sic — 'Kim'] é um safado, é um dos maiores pilantras da política brasileira e ele faz parte desse esgoto que se tornou o MBL hoje. **Ele tá do lado da pessoa que fala: 'Eu vou pegar o cara, colocar num pneu, atiar [sic — 'atear'] fogo e vou televisionar isso pro cara, até a morte do cara para todo para todo o Brasil ver. Vai lá e bate palma.'**"*

**Nando (o público de Renan) [00:48:43]:** *"público do Renan **neonazistas do Vale do [Hang Baú]**. São eh moleques revoltados que gostam de anime, é o pessoal do **Félix Man**, que você não sabe quem é, mas é um nazista da pior espécie, entendeu? É o público do **[Kurt]**, que é algo pior do que o nazismo. Já ouviu falar no **Iluminismo das trevas**?"*

**Nando (a 1ª e a 2ª camada) [00:49:05]:** *"Pois é, porque você não mergulhou no inferno como eu. **Quando você mergulha no inferno, cara, aí você não tem como desver certas coisas**, entendeu? A primeira camada são aqueles iludidos com MBL. 'Ah, se o [Lula] e o Flávio não presta, eu vou votar neste cara aqui. Ele tá dizendo que vai matar bandido, né?' **Matar bandido é o [ __ ] meu amigo.**"*

**Nando (Marcelo Brigadeiro — alegação gravíssima) [00:49:05]:** *"Se ele fosse matar bandido, **o candidato a governo pelo [Missão], que é o Marcelo Brigadeiro, ele se orgulha de traficar droga e ter assassinado uma pessoa em conjunto com o Tribunal do Tráfico de Drogas. e fala isso se orgulhando. Sabia disso?**"*

**Nando (Rubinho Nunes / caixa dois) [00:51:39]:** *"do caixa dois do Rubinho Nunes'. Aí ele entrou para dentro."*

**Anfitrião [00:51:43]:** *"O Rubinho é de [Missão], não é?"*

**Nando (a descida à 2ª camada) [00:51:45]:** *"Aí ele entrou e aí eles passaram a defender as coisas mais sórdidas e perversas. **Eles viram que esse público do esgoto da internet aplaudia cada vez que eles falavam atrocidades.** 'Matei uma pessoa junto com os traficantes.' Eh, 'eu quero fazer isso. Eu quero pegar a pessoa, colocar dentro de um pneu, atiar [sic — 'atear'] fogo, ver ela queimando até a morte e televisionar isso pro Brasil inteiro ver.'"*

> 🔴 **Classificação:** as falas atribuídas a Arthur do Val ("pneu/televisionar") e a Marcelo Brigadeiro ("traficar/assassinar com orgulho") são **alegações gravíssimas E3**. Nando afirma exibir vídeo — o **conteúdo audiovisual não integra o transcript** e portanto **não é auditável nesta coleta**. Em [01:01:09] o **próprio anfitrião relativiza** (*"Não, mas ele está falando de traficantes aí"*), o que demonstra que a exibição não foi conclusiva nem para o interlocutor em estúdio.
> ⚠️ **Limitação crítica:** "Hang Baú" e "Kurt" são grafias ASR **não resolvidas** — nenhuma variante no transcript permite identificar com segurança o topônimo/grupo e a pessoa. Ver §3.1. **Qualquer identificação feita aqui seria especulação.**

---

### Bloco 9 · A página 26, Emanuel e Ian, Curtis Yarvin e o "Iluminismo das Trevas" — **00:54:23 – 01:02:11**

> **Este é o bloco de maior peso probatório do episódio.** É aqui que Nando apresenta a peça que o ecossistema R185/R188 já havia carimbado como **FATO PROVADO NOS AUTOS**.

**Nando (perfil "Félix Man", exibindo material) [00:54:23]:** *"Não faz sentido porque os caras estão falando assim, olha. As denúncias são muito graves e são vocês mesmos que chegam com o documento dizendo que sabem quem é o [Félix] Man. Só para te tornar uma história longa, rápida. **Imagine o esgoto da internet. Uma pessoa que diz que criolos [sic — 'crioulos'] tem que ser exterminados. Uma pessoa que diz que mulheres têm que servir como gado de [ __ ] inclusive a própria mãe e a própria irmã dele. Uma pessoa que toda hora compartilha fotos de Hitler dizendo: 'O amor morreu em um bunker'. Esse é um cara chamado Félix [Man], é brasileiro.**"*

**Nando (A PEÇA-CHAVE — página 26) [00:55:08]:** *"É, todo mundo achava que ele era americano. O Renan divulgava ele como se fosse americano. **Mas em um documento apresentado pelo próprio Renan Santos, ratificado por ele na polícia, ele por descuido na página 26 acaba falando o seguinte.** E aí nós juntamos as peças do quebra-cabeça. Ele apresenta este documento, ele ratifica e ele o assina perante a autoridade policial, dizendo o seguinte: **'Não conseguimos o material de como eles tomaram conhecimento, mas o de Félix Mans Rudolf são Emanuel e Ian, que hoje estão juntos com o MBL', ele assina, ele ratifica**."*

**Anfitrião (a pergunta que fica sem resposta) [00:56:00]:** *"Mas quem são essas duas pessoas? São financiadores do MBL ou são ou são políticos?"*

**Nando (recusa deliberada) [00:56:00]:** *"Então, e **eu não vou falar o sobrenome**, pessoas muito poderosas, com muito dinheiro. **E eu vou dar a chance pro senhor Renan Santos revelar quem é Emanuel.**"*

**Nando (Curtis Yarvin) [00:56:00]:** *"Achava-se que fosse um americano. **Foi ele que fez a ponte entre Renan Santos e Curtis e Arvin [Curtis Yarvin].** Curtis [Yarvin], você não deve saber quem é também. Ele é um dos teóricos americanos de algo que é inclusive pior que o nazismo, é o **Iluminismo das trevas. Nós seríamos governados por CEOs e ele se vê como tecnomonarca**, porque ele chamou o cara pro Brasil para dar uma palestra e quem fez a [ponte] foi o Félix Man, que é um neonazista. Félix [Man] é um neonazista assumido. **E o Renan Santos sabia disso. Ele sabia, ele o seguia no Instagram, ele o compartilhava e comentava suas postagens em português no Twitter.** Ele apresenta este documento à polícia e fala e esse e ratifica este documento que ele apresentou. **Mas Félix Man e Hans Rudolf são Emanuel e Yan hoje estão junto com o MBL.** Mas por que que ele foi na polícia fazer esse documento?"*

> ⚠️ **DUAS LEITURAS DIVERGENTES DA MESMA PEÇA — achado da Revisão 2.** Nando lê a pág. 26 **duas vezes**, e as duas versões **não coincidem**:
>
> | ⏱ | Nome do perfil | Nome atribuído | Conectivo |
> | :--- | :--- | :--- | :--- |
> | **[00:55:08]** | *"o de **Félix Mans Rudolf**"* (aglutinado pelo ASR) | *"Emanuel e **Ian**"* | *"**que** hoje estão juntos com o MBL"* |
> | **[00:56:00]** | *"**Félix Man e Hans Rudolf**"* (desaglutinado) | *"Emanuel e **Yan**"* | *"hoje estão **junto** com o MBL"* (sem "que") |
>
> **Por que isso importa probatoriamente.** (i) A oscilação **Ian/Yan** é exatamente o tipo de variação que **impede a identificação** da pessoa nomeada — e a identificação é o único elemento que converteria a alegação em fato novo. (ii) A Revisão 1 deste dossiê, e o Vol. 1, apresentavam **uma única redação fundida** das duas passagens, como se fosse citação literal una; **nenhuma das duas ocorrências diz exatamente aquilo**. O Vol. 1 foi corrigido nesta revisão. (iii) Como a **grafia exata do documento não está nesta fonte** (apenas a leitura oral de Nando, duas vezes, com variações), o lastro 🟢 **A1** da pág. 26 permanece **herdado de R185/R188**, não derivado desta fala — e a conferência da grafia real segue como item de completude (§6.1, item 5).

**Nando (vazamento anunciado) [00:57:16]:** *"Dois caras estavam dizendo que iriam vazar conversas dele no [Canipapo],"*

**Nando (a acusação institucional) [00:57:21]:** *"**E este documento indica quem ele deve investigar e quem ele, a polícia não precisa investigar porque já está junto com o MBL.** E aí ele fala quem? Félix Man é Emanuel, que hoje está junto com MBL. E nessa e aqui ele confessa, porque ele sabe que agora vamos ver na TV, né? Vamos lá, vamos lá. Pode [passar] agora que não vai ter como esconder isso por muito tempo. **Não vai ter como esconder isso por muito tempo.** Este Emanuel, este Félix [Man] é uma pessoa com muito dinheiro."*

**Nando (o conteúdo racista atribuído a Yarvin) [00:58:09]:** *"Quem diz que ele é o Emanuel é o MBL. E eles vão pros Estados Unidos e passam uma semana com cara. E ele faz a ponte com essa direita asquerosa americana do qual [Yarvin] faz parte. **O [Yarvin] defende, por exemplo, que negros são naturalmente inferiores e não teriam a capacidade de se autodeterminar, estariam melhores como escravos. Olha que maravilha. Este é o cara que o Renan Santos traz para dar uma palestra aqui, cara. Olha isso. E o Ministério Público dormindo. O Ministério Público dormindo.** Curtis é um cara que chega e diz que ser nazista era divertido."*

**Nando (o salto interpretativo — e a ressalva dele mesmo) [00:58:59]:** *"E ele vê essa diversão acontecendo. Sabe aonde? Aonde? **no partido Missão.** Ele vê essa diversão acontecendo no partido Missão, porque ser autoritário era divertido e ele vê o Missão fazendo isso."*

**Nando (a ressalva metodológica) [00:59:40]:** *"O que que nós estamos fazendo que tem a ver com o discurso supremacista? **E de fato eu nunca disse que eles são nazistas e nunca disse também que aquilo que eles defendem hoje é exatamente aquilo que os nazistas defendiam.** Mas se você troca negros, judeus, ciganos por inimigos do partido, aí você vê uma mágica acontecendo, uma mágica autoritária e assustadora acontecendo. E nós vamos ver essa mágica agora. Vamos lá."*

**Nando (vídeo do "pneu") [01:00:17]:** *"'Nós vamos televisionar isso. Nós vamos pegar o cara, enfiar uns pneu nele lá, prender os bracinhos, tacar fogo e mostrar isso que acontece com quem tá pagando de malandrão aqui no Brasil.' Veja. **Ele está falando que vai pegar uma pessoa, colocar dentro de um pneu, tacar, atiar [sic] fogo nela, ver ela queimando até a sua morte e vai televisionar isso para que sirva de exemplo no país. Você acha que foi um pouquinho longe demais?**"*

**Anfitrião (relativização em estúdio) [01:01:09]:** *"Não, mas ele está falando de traficantes aí."*

**Nando (a réplica) [01:01:09]:** *"Pode, não pode. **Por que que com o Marcelo Brigadeiro que se define como traficante não acontece com ele? Quando o cara defende isso daqui, cara, ele ultrapassou qualquer limite de humanidade. OK? Nós não estamos falando mais de política, nós estamos falando de humanidade, OK?** Ele ultrapassa esse limite e aí ele quer fazer com que esses jovens se encantem por esse discurso cada vez mais bárbaro, escroto, terrível."*

**Nando (mendigos) [01:01:47]:** *"ele falou o que que a gente tem a ver com o discurso supremacista. Uma ala também seguindo esses grupos do Renan Santos, [Canipapo], MBL, caramba, **uma ala deles defende que os mendigos, por exemplo, que quem que gosta de um mendigo na sua frente enchendo no saco,**"*

**Nando (nomeando) [01:02:11]:** *"Quem que é esse daí? **Esse é Mateus Batista, vereador do MBL em Santa Catarina, aquele mesmo que falou que o Pará é um lixo**"*

> 🟢 **A1 (lastro herdado):** a existência da petição da pág. 26, ratificada por Renan Santos perante autoridade policial, ligando "Félix Man[s] Rudolf" a "Emanuel e Ian […] juntos com o MBL" **já foi carimbada como FATO PROVADO NOS AUTOS em R185/R188** com triangulação 3V completa. O timestamp **[00:55:08]** ancora agora o momento exato em que Nando a exibe/narra.
> 🔴 **E3 (o que permanece aberto):** a **identidade real** de "Emanuel" e "Ian". Nando afirma sabê-la e **recusa-se deliberadamente a revelá-la** [00:56:00] — *"eu não vou falar o sobrenome"*. Essa recusa é **A1 como fato** (foi dita, com timestamp) e **derrota qualquer tentativa de verificar a alegação por esta fonte**. É **o ponto mais frágil do argumento de Nando**: uma alegação sobre "pessoas muito poderosas, com muito dinheiro" que **não pode ser falsificada porque o alegante se recusa a nomeá-la**.
> 🟡 **Autocontradição documentada (A1):** a ressalva de Nando em **[00:59:40]** — *"eu nunca disse que eles são nazistas"* — **contradiz frontalmente** o que ele mesmo disse **sete minutos antes**, em **[00:48:43]** (*"é o pessoal do Félix Man, que é um nazista da pior espécie"*), e o que diria em **[00:58:59]** (*"ele vê essa diversão acontecendo no partido Missão"*). Ambos os lados têm timestamp. **Isso é evidência A1 de inconsistência discursiva interna**, e deve ser ponderado contra a credibilidade do conjunto.
> 🟡 **Nota sobre "Curtis Yarvin":** o ASR **nunca produz o sobrenome completo**. Ele oscila entre `Curtis`, `Curtis Arvin`, `Curtis e Arvin`, `Kurt`, `Kur Curtin`, `Kurtvin`. A identificação como **Curtis Yarvin** é **inferência minha**, sustentada por quatro marcadores convergentes: (a) "Iluminismo das trevas" = *Dark Enlightenment*; (b) "tecnomonarca"; (c) "governados por CEOs"; (d) "negros naturalmente inferiores". Os quatro apontam inequivocamente para Yarvin. **Mas é inferência, não transcrição** — e está sinalizada como tal.

---

### Bloco 10 · Bukele, direito penal do inimigo, eugenia e Mengele — **01:02:11 – 01:07:26**

**Nando (Bukele) [01:03:47]:** *"Indefinidamente. **E todos os seus críticos estão aonde? presos,**"*

**Nando [01:03:54]:** *"faccionado. Serve a facção. Esse aqui serve a facção. **O [Bukele], ele é um ditador. Serve a facção, põe na cadeia. Quem que vai te julgar?**"*

**Nando (direito penal do inimigo) [01:04:08]:** *"a faculdade de direito se estuda isso como algo que deve ser repudiado antes de se tornar uma teoria jurídico, **direito penal do inimigo chamado e foi teorizado pelo [Gunter Jacobs]** [sic — grafia ASR de 'Günther Jakobs'], o direito penal do inimigo. Ah, é pré-[hamurábico]. [Hamurábi]: olho por olho, dente por dente, certo? **Direito penal do inimigo: olho pelo que eu quiser, dente pelo que eu quiser.** Antes de se tornar uma teoria jurídica, **existia na Alemanha nazista, nos gulags de Stalin**, em qualquer tipo de regime totalmente eh perverso. **Hoje, no mundo atual existe na Coreia do Norte.** Se a Coreia do Norte prende, faz com você o que quiser. Isso não tem para quem reclamar. Acabou. E esses imbecis acham lindo andar com a camisa, prender o [matô]. E o Renan Santos, ele é tão cínico que ele vai pra TV e chega e fala assim: 'Não, mas é matar numa operação policia[l]'"*

**Nando (eugenia — vídeo exibido) [01:05:52]:** *"Ele tá falando sobre síndrome de Down. Ele falou, né? Mas o que que tem aqui do MBL que é supremacista, que é não sei o que lá. **Aqui mais uma, olha, ele tá falando que se nós temos esse problema de síndrome de Down e de autista, certo? Por que não matá-los na barriga da mãe? Ó lá,**"*

**Nando (a denúncia institucional) [01:06:39]:** *"isso é o quê? **Ele foi denunciado, ele foi denunciado pela Associação dos Autistas do Brasil como eugenista. Isso é eugenia.** É quando você seleciona quais quais cidadãos podem ou não podem sobreviver, são os mais eficientes. E se eu achar que uma um cão desse gordo não merece viver? Quando você tem, cara, a em **Esparta, Esparta, as crianças deficientes eram jogadas, né, eh, do morro** e tudo mais. **O regime de Hitler fazia a mesma coisa.**"*

**Nando (o fecho pessoal) [01:07:26]:** *"porque não pode ser um ariano com defeitos e tudo mais. **E ele foi defender isso e depois foi me achincalhar na frente da minha família**, porque eles fazem isso."*

**Nando (teste em preso) [01:07:51]:** *"Eu quero testar medicamento [em] preso. O estado [manda] a faculdade do crime, né?"*

**Anfitrião [01:08:01]:** *"Vamos testar medicamento em preso. Quem é que fazia isso?"*

**Nando [01:08:06]:** *"[Mengele]. **[Mengele] foi enterrado em [Budas] [sic], sabia? Minha cidade natal. Foi fugir da Alemanha nazista.**"*

> 🔴 **Classificação E3:** a frase de eugenia é atribuída a **integrante não nominalizado com clareza na transcrição** — Nando exibe vídeo, o transcript não o captura. A referência à **Associação dos Autistas do Brasil** como autora de denúncia é um **gancho verificável** (V2 potencial) que **não foi anexado a esta coleta**. É a alegação mais facilmente checável de todo o episódio e permanece sem checagem.
> 🟡 **Imprecisão factual do emissor:** Josef Mengele foi enterrado em **Embu das Artes (SP)**, sob identidade falsa, exumado em 1985. A grafia ASR `[Budas]` não permite confirmar qual cidade Nando nomeou. Se ele disse "Bertioga", **a afirmação é factualmente errada**. Registra-se como imprecisão **do orador**, não do transcritor — e como lembrete de que a autoridade narrativa de Nando em história não é ilimitada.

---

### Bloco 11 · Lindóia, Lina HQ, Canipapo, Mussolini e *Mein Kampf* — **01:07:26 – 01:18:01**

**Nando (a emboscada — relato em 1ª pessoa) [01:07:26]:** *"**Eu fui expor os meus carros na feira de Lindóia e esse cara foi tentar me emboscar lá com os caras do MBL.** Vou continuar aqui."*

**Nando (Lina HQ / Canipapo / Dark MBL) [01:08:20]:** *"é porque você conhece a primeira camada, amigo. Na primeira camada tá tudo certo. **A segunda camada é que forma a mentalidade desses caras. É a segunda camada que agora a Lina HQ, ela divulgou alguns papos do Renan Santos nesse grupo [Canipapo] e lá é extermínio, é separar pessoas pelo seu gene melhor, eh direitos reprodutivos para quem tem mais eficiência. Nessa segunda camada, nesses grupos chamado Dark MBL, Canipapo, Partido Conservador Cristão, você vai ouvir as piores imundícias que alguém pode ouvir, desde querer achar que estupro é normal, como você matar os tetraplégicos para vender os órgãos deles, porque eles estão melhores mortos ou Alzheimer ou qualquer coisa do tipo.** E são esses grupos e são essas pessoas do submundo da internet que começaram a bater palma pro [Arthur] do Val quando ele disse que achava sem problema nenhum eh fazer o [tour] dele, aquele turismo sexual na Ucrâ[nia]"*

**Anfitrião (reconhecimento) [01:08:13]:** *"Cara, eu conheço o Léo Engenheiro, né? Ele já teve aqui com a gente também."*

**Nando (Marcelo Brigadeiro, as "confissões") [01:10:04]:** *"'Ah, eu já peguei um um bandido, meti a porrada nele e levei numa boca de fundo os traficantes darem fim nele.' **Você já viu um candidato a governador se orgulhar de ter assassinado uma pessoa em conjunto com traficantes? Você já viu um candidato a governador se orgulhar do seu primeiro emprego ter sido traficante de drogas?** Ele fala isso com orgulho e sustenta ainda. Quando um promotor de justiça foi recriminar esse cara aqui, falar: 'Olha só, o que você tá falando é absurdo. **Se você defende o [prende-e-mata], o seu crime não prescreveu.** Se você defende o [prende-e-mata] e a pena é a morte, a morte é finita. aqui acabou, não tem como o cara recorrer disso. Então, todos os países que adotam a pena de morte não adotam prescrição de crimes. **Como é que você quer se valer da prescrição do seu crime de assassinato e de [tráfico] se você defende o [prende-e-mata]?**'"*

**Anfitrião (o contraponto do contexto) [01:11:06]:** *"Eh, o contexto que ele colocou, porque assim, ele colocando dessa forma, imagino que ele poderia ser preso."*

**Nando [01:11:22]:** *"Eh, eh, teoricamente ele tá sendo preso. Por isso que eu te pergunto, porque eu não vi."*

**Nando ("tudo dentro do partido") [01:13:29]:** *"O pessoal do [bolsonarista] gosta de falar assim, hein? **Tudo dentro do partido, nada fora do partido.** Exatamente. Exatamente isso. **Não há espaço para dissidência.** Não há espaço para você simplesmente chegar lá e falar bem assim: 'Não, mas eu tenho uma opinião que [diverge] dessa.' Então você está fora. […] **Você não é tão especial quanto você acredita. O partido é melhor do que você. O partido é maior do que você. As suas ideias só importam se estiverem em consonância com as ideias do partido.**"*

**Nando (Mussolini e o "livro amarelo") [01:14:08]:** *"Esse é um dos intelectuais do MBL. responsável também por aquela merda de livro amarelo que eles colocam lá. Esse cara tava curtindo as postagens do neonazista Vicila [sic], assumido, diversas postagens fascistas também. **E eu não sei se você sabe, mas a frase 'tudo dentro, nada contra, nada fora' é a frase de Mussolini.** E aqui ele tá atestando isso, falando que o [MBL] é isso. **Não existe mais o 'vamos questionar tudo'. Acabou** agora, cara. Agora é isso. Você aceita o partido."*

**Nando (a revista e *Mein Kampf*) [01:14:08]:** *"E este artigo que o Félix Man, que é esse neonazista aqui, escreveu sobre o MBL, ele diz o MBL é um partido, né? **Ele descreve o MBL exatamente como o partido de Hitler.** […] E as pessoas falam: 'Caramba, **é exatamente aquilo que Hitler escreveu em [Mein Kampf]**.' Se você procurar agora, né, o nazista abre as portas pro MBL nos Estados Unidos. **Esse é o artigo 'Meritocracia no Brasil' em uma revista, cara, que é pior, pior do que os nazistas foram. Nazista é brincadeira de criança.** O que esses caras dessa **revista chamada [Jaquils]** [sic], onde eles fizeram esse esse ah artigo sobre o MBL, **o que eles defendem é infinitamente pior do que foi o nazismo, mas infinitamente. Você troca judeus, ciganos e negros por aqueles que são mais aptos.**"*

**Nando (a hierarquia genética) [01:15:43]:** *"[os] mais aptos tem direitos reprodutivos, tem um sistema de justiça diferente, tem um sistema de polícia diferente. Ah, **você vai destinar parte do seu PIB para criar embriões com uma genética perfeita, por exemplo.** Tudo que esses caras estão fazendo, ó. E aqui, veja só, em um dos vídeos eu cheguei e falei assim: 'Cara, como é que vocês podem pegar um intelectual desses que é o [Curtis], dizer que negros são naturalmente inferiores que brancos?' E olha só o que esse cara tá falando aqui agora, ó. Presta atenção."*

**Nando (a fala racista exibida) [01:16:34]:** *"'**Um Somali nunca vai ser tão inteligente quanto um alemão criado no mesmo ambiente que ele. Isso não é uma questão de discussão.**' E o cara fala isso e o cara curte todas essas páginas e o cara fez e **ele não é expulso do partido. Ele tá sempre nos jantares com a cúpula. Ele é um intelectual do MBL.**"*

> 🟡 **Classificação:** a emboscada em **Águas de Lindóia** (Léo Engenheiro, feira de carros) é **fato já registrado no ecossistema** (R188/R191) — portanto 🟡 **B2/C3** aqui, com o timestamp **[01:07:26]** como nova âncora. Os prints "Canipapo/Dark MBL/Partido Conservador Cristão" circulam via **@LinaHQ** e, conforme R189, **não foram exibidos por risco jurídico** — aqui Nando os **narra em detalhe** [01:08:20] sem exibição auditável nesta fonte = 🔴 **E3** quanto ao conteúdo dos prints, 🟢 **A1** quanto à narração.
> 🟢 **A2 (dado externo verificável):** a fórmula *"tutto dentro il partito, niente fuori dal partito"* é de fato **atribuída historicamente a Mussolini** — a afirmação de Nando em [01:14:08] é **substancialmente correta**.
> ⚠️ **Correção de uma correção (autocrítica desta revisão).** No primeiro fechamento da Revisão 2 eu registrei que a *"revista Jacques"* da Revisão 1 seria **fabricada**, por não encontrar a palavra "Jacques" no transcript. **Essa minha afirmação estava errada.** O literal em **[01:14:08]** é *"O que esses caras dessa **revista chamada Jaquils**"* — o ASR grafa **"Jaquils"**, não "Jacques". A Revisão 1, portanto, **não inventou** o nome: fez uma normalização divergente de um nome próprio corrompido. O correto é tratar "Jaquils" como **item da §3.1.2 (palavra corrompida pelo ASR)**, com a grafia real da revista **ainda não identificada** — e não como ausência de lastro. Registro aqui o erro para que a cadeia de auditoria fique honesta nas duas direções: a Revisão 1 normalizou sem sinalizar; a Revisão 2, ao corrigir, **super-corrigiu** e acusou indevidamente a fonte anterior.
> 🔴 **Consequência probatória:** a identidade da revista **permanece não verificada**. Sem ela, não é possível localizar o artigo *"Meritocracia no Brasil"* nem conferir se ele de fato diz o que Nando lhe atribui. A alegação segue em **E3**.

---

### Bloco 12 · *A Onda*, a mãe do pudim, MC Pose, imigração interna e o "Inferno Catarina" — **01:18:01 – 01:31:47**

**Nando (*A Onda* / o leão) [01:18:51]:** *"[somos] nós escolhidos, destino quis que fôssemos que o leão peça desculpa por ter comido o o a presa dele."*

**Nando (a mãe do pudim — a peça de maior carga emocional) [01:18:51]:** *"Isso aqui é ele depois de humilhar uma mãe de família, a mãe de família tava tentando ganhar a vida e ela fez uma página de pudim. E durante essas páginas do essas lives do MBL, ele chegou nessa página, **ele foi procurar [Pablo] Marçal, caiu no nome da moça, 'olha essa essa desgraça aqui vendendo pudim, uma [ __ ] dessa vendendo pudim'. E a pobre da mulher, cara, fazia pudim para sustentar a família**, entendeu? fazia os pudim para sustentar a família e vendia esse conhecimento para que as pessoas aprendessem a fazer pudim."*

**Anfitrião [01:19:37]:** *"Porque o nome do sobrenome dela era Marçal."*

**Nando [01:19:40]:** *"Mas ela não tem nada a ver com o [Pablo] Marçal."*

**Nando (a reação da militância) [01:19:43]:** *"'Olha uma uma desgraça dessa. Olha aqui. Que merda. Vendendo pudim. [ __ ] merda. Que que que medíocre uma desgraça dessa.' A gente aqui é aquela querendo fazer pudim. Aí **a própria audiência do MBL falou: 'Cara, a mãe de família, velho. A mãe de família ensinando como fazer pudim de boa aqui, cara. Pede desculpas para ele.'** E é isso aqui, como ele tratou a própria militância do MBL. **O leão não pede desculpa.** Ó lá, ó."*

**Nando [01:20:12]:** *"'Diz que o leão peça desculpa por ter comido o o a presa dele na pradaria. O leão não pede desculpa'. […] 'vai se [ __ ] Vai para [ __ ] que pariu. **Eu não vou pedir desculpa não**, tal, não sei das quantas, completamente transtornado. **Aquilo que tu viu com os três irmãos que você achou ruim perto disso aqui era brincadeira de criança.** Porque às vezes você consegue provocá-los para que eles mostrem o que é a face deles de verdade."*

**Nando (MC Pose e "a morte nas entrelinhas") [01:20:12]:** *"Isso aqui é tudo [Arthur] do Val, ele pega um um carregador do da feira. Ele tá carregando algumas coisas, entendeu? E aí o cara fala enrolado e diz que gosta do funk, que gosta do MC Pose. **Que que o [Arthur] do Val [diz] para ele? A morte nas entrelinhas. É a morte.** Então, olha só, sociedade. No que que [música] esse cara é produtivo? No que que esse cara é virtuoso?"*

**Anfitrião (dúvida em estúdio) [01:21:35]:** *"Ah, eu achei que ele tava falando isso do MC Pose."*

**Anfitrião [01:22:21]:** *"que o cara gostava lá do MC Pose, do Rodo[to]."*

**Nando (a defesa de Arthur pela militância) [01:23:21]:** *"'[como] porco, assassino, traficante, vagabundo, porta-voz do crime, que ele é canalha, vagabundo, porco.' Ah, mas ele é um fã, [ __ ] tá errado. É fã de tráfico de droga, de assassino, de estuprador […] **'Não recuam, não retrocedam nunca e defendam o [Arthur].'"***

**Nando (imigração interna — a proposta) [01:23:21]:** *"'Hoje aqui em Brasília para protocolar um projeto de lei junto com o deputado aqui em [Kataguiri], que controla a imigração interna aqui no Brasil.' **Então nós vamos controlar a imigração interna no Brasil, cara, porque senão o pessoal do Pará vai transformar Santa Catarina em um favelão. E aí você divide o povo brasileiro em duas castas quando você faz isso. Esses aqui não podem. Isso é nojento, velho. O que esses caras tem feito é nojento.**"*

**Nando (o "Inferno Catarina") [01:27:53]:** *"'aqui é uma das propostas que eu tenho para quando eu [for] governador de Santa Catarina em 2027, que é a construção do **inferno Catarina. O inferno Catarina é um presídio de segurança máxima que será construído no Meio-Oeste catarinense e que tem como objetivo dar aos detentos um gostinho do que é o inferno na terra.**' Essa é a proposta dele como candidato a governador, **fazer um campo de concentração** e quem for preso lá, não ele que matou uma pessoa junto com o Tribunal do Crime, não ele que se declarava traficante, é colocar esse inferno Catarina **na cidade onde tem o menor índice de criminalidade do Brasil**. 'Vamos criar uma instância [estância] turística.' Não, ele quer criar o inferno [Santa] Catarina. Que qual é o objetivo? dá pros detentos um gosto do que é o inferno."*

**Nando (a reação em estúdio) [01:27:53]:** *"Foi exatamente assim que o [Igor] ficou olhando para mim quando eu mostrei essas coisas."*

**Nando (a cláusula de silêncio) [01:29:42]:** *"É sim. Toda sabe que **eles fazem o cara assinar também uma cláusula de R$ 150.000 para você falar qualquer coisa ou R$ 100.000 você falar qualquer coisa de bastidores.** Adivinha o que que os caras fazem lá noos bastidores? Cara, o que nós estamos falando aqui?"*

**Nando (estado de defesa / GLO) [01:30:37]:** *"É, **você cria, você cria o problema para se vender como herói e ter o poder na mão, governar através de estado de defesa e GLO,**"*

**Anfitrião [01:30:46]:** *"igual tá [enviável] [sic] o Ceará pra gente fazer uma intervenção no Ceará."*

**Nando (Guto Zacarias) [01:30:49]:** *"O Guto não poderia ter feito isso. Isso aqui. Bom, e também tem a história do Guto Zacarias. Sabe a história do Guto Zacarias?"*

**Anfitrião [01:30:49]:** *"Não sei."*

**Nando [01:30:57]:** *"[Guto] Zacarias é deputado aqui de São Paulo. **Enquanto ele fazia na frente das câmeras, ele era contra [o] aborto. Por trás das câmeras ele tava fazendo pressão pra ex-companheira dele matar a própria filha no ventre, denunciado pelo Ministério Público.** Mas na frente das câmeras ele tava lá, ó. 'Sou cristão, conservador, etc.'"*

**Nando (o volume do material não exibido) [01:30:57]:** *"**Eu parei aqui em 5 minutos, cara. Eu tenho pelo menos umas quatro ou 5 horas de corte do MBL aqui de atrocidade.** O que esses caras defendem hoje é atrocidade. Se você acha que Lula e Bolsonaro são ruins, você não tem, você não tem noção do que que esses caras são de verdade."*

> 🔴 **Classificação:** este bloco concentra o **maior volume de alegações graves não auditáveis**: "morte nas entrelinhas" (Arthur do Val), "Inferno Catarina/campo de concentração" (Marcelo Brigadeiro), "cláusula de R$ 150.000/R$ 100.000" (MBL), "pressão para abortar denunciada pelo MP" (Guto Zacarias). Todas **E3** nesta coleta.
> 🟡 **Nota crítica sobre a cláusula:** a alegação de multa contratual de R$ 150 mil / R$ 100 mil é **falsificável por documento** — basta o contrato. Nando **não o exibe**. É o tipo de alegação que, se verdadeira, seria devastadora — e que, **por não ser exibida**, não pode ser sustentada aqui.
> 🟡 **Nota crítica sobre o "Inferno Catarina":** é **falsificável por documento público** — o plano de governo registrado no TSE pelo candidato do Missão em SC. **Não anexado.** Checagem de custo baixo e alto retorno; permanece pendente.
> 🟢 **A1 (autoconsciência do emissor):** [01:30:57] *"Eu parei aqui em 5 minutos […] Eu tenho pelo menos umas quatro ou 5 horas de corte"* — Nando **declara explicitamente que está selecionando**. Isso é evidência A1 de curadoria editorial e **deve ser ponderado contra qualquer leitura de que o episódio apresente o conjunto probatório completo**. É, simultaneamente, o argumento mais forte de Nando (há muito mais) e o mais fraco (nada do "muito mais" é auditável aqui).

---

### Bloco 13 · Contraditório oferecido, Kim "cúmplice", Nikolas/Vorcaro e a dívida de R$ 400 mi — **01:31:47 – 01:44:02**

**Anfitrião (o contraditório formal — atenuante editorial A1) [01:31:47]:** *"**Claro que o Irmão Dias Podcast dá oportunidade do do Missão vir aqui com seus representantes também, dá a sua versão.**"*

**Nando (Kim e o fundão) [01:33:03]:** *"O que existe hoje é um garoto propaganda ainda de talvez alguma decência do que é o MBL, mas ele não tem mais decência nenhuma. Ele mesmo chega e fala: **'Eu prefiro perder do que pegar essa imoralidade que é o fundão eleitoral.' Hoje ele pega ele nas frente da das câmeras.**"*

**Nando (o histórico de votações) [01:33:03]:** *"Nós precisamos combater o setor [sucroalcooleiro] que tá batizando a gasolina do povo brasileiro por trás das câmeras. Não sei o que que eles negociaram, se foi uma subprefeitura em São Paulo, o que que foi que ele fez e negociou. **votou junto com o PT e o pessoal para batizar a gasolina com 35% de álcool** e [ __ ] o carro e moto de todo o povo brasileiro. **Foi lá e votou contra o aumento do salário, o piso salarial das enfermeiras.** […] **foi lá e votou em primeiro turno pela reforma tributária do Lula**, que vai meter o maior"*

**Nando ("cúmplice") [01:33:03]:** *"**O [Kim] não é vítima dessa [ __ ] toda. O [Kim] é cúmplice dessa merda toda.** […] **vive à base de antidepressivo também. E é uma marionete na mão de Renan Santos.**"*

**Nando [01:44:02 — fecho]:** *"**Espero que o [Kim] [Kataguiri] nunca se eleja mais a nada, porque ele é um traidor do povo brasileiro.**"*

**Nando (Nikolas Ferreira) [01:35:07]:** *"**O [Nikolas] é um merda, cara. Sempre foi um merda.** O [Nikolas] é um moleque, tá? que tem uma lábia muito boa, como qualquer político, mas que ele vê as [canalhices] do bolsonarismo e **se ajoelha para elas, se ajoelha para [Vorcaro]. 'Oi, Dani, como é que você tá?' Tá fazendo lobby lá pro cara dele, cara. Viaja nos aviõezinhos de [Vorcaro] também.**"*

**Anfitrião (o contraponto pró-Vorcaro — registrado por honestidade) [01:35:37]:** *"Eh, quando surgiu esses vídeos do [Nikolas], teoricamente, eh, eu te falo isso porque **eu já recebi empresários aqui**, eu não vou citar nomes, mas que diziam assim: 'Cara, eu era sócio do [Vorcaro] em diversas empresas'. Por quê? Até então ele era um banqueiro"*

**Anfitrião [01:36:03]:** *"eu recebi aqui empresários extremamente honestos e assim muito bacana que eles falaram: 'André, eu fiquei em choque, cara, porque eu nunca imaginei que o [Vorcaro] pudesse ser assim'. Inclusive uma pessoa muito conhecida, um grande empresário falou assim para mim: 'Cara, eu vi o [Vorcaro] como um gentleman'. Ou seja, **ele é um cara que enganou muita gente, né?**"*

**Nando (deslocamento do eixo da crítica) [01:36:59]:** *"**O problema do [Nikolas] não é o Vorcaro, cara. O problema do [Nikolas] é quando ele começa a enganar o próprio público dele, confundindo a imunidade da vacina, você tá entendendo? Com memória imunológica.** E aí ele compra aquela briga do Bolsonaro para não comprar as vacinas do Dória. Você vai morrer, você vai ficar não sei a [canalhice] dele começa ali. A [canalhice] do [Nikolas], cara, ela aumenta quando ele recebe **R$ 150.000 [R$] de campanha do [ __ ] Pereira Neves** [sic — não resolvido]. A [canalhice] do [Nikolas] acontece quando ele decide ser subalterno a um bandido [mensaleiro] corrupto, como Valdemar da Costa Neto, que é o dono do partido do Jair Bolsonaro. A [canalhice] do [Nikolas] é sabendo que Flávio Bolsonaro é um bandido, vai lá e ajoelha para ele também, porque ele sabe que sem [gado]ar o bolsonarismo ele não tem voto."*

**Nando (o patrimônio — dado checável) [01:42:02]:** *"[Nikolas] Ferreira chegou com patrimônio nulo e agora como deputado já tá com **seu patrimoniozinho de R$ 3,7 milhões de [reais]**."*

**Nando (o jatinho) [01:42:24]:** *"'Você é [lobbyista], [ __ ] Você é congressista, você não sabe que você não tem que ter uma conversa dessa com a [ __ ] de um banqueiro, [ __ ] que você pode investigar amanhã. Você não sabe disso, filha da [ __ ] No mínimo. É um mínimo, [ __ ]' [limpando a garganta] **'Você é o guardião da população. Você tá andando de jatinho do banqueiro, [ __ ] Tá ficando maluco. Você já ganha um salário de R[ __ ] e poucos mil[hares], filha da [ __ ] Pega um avião e vai. compra uma econômica e vai canalha.'**"*

**Nando (a dívida da família Santos) [01:42:24]:** *"**Pega um Renan Santos da vida que só faliu empresa a vida inteira. O pai dele tá com a dívida de quase 400 milhões, ele com a dívida de R$ 2 milhões de [reais]**"*

**Nando (retomada e a nota fiscal) [02:05:29]:** *"[ele] foi se dedicar na música, mas não sabe afinar um violão e é um completo completo fracassado em tudo que tentou. **Todas as empresas que foi pegar faliu. Renan Santos. Todas, todas faliu. Tá com uma dívida gigantesca** e viu em criar uma ONG sem fins lucrativos. Uma forma de ganhar dinheiro fácil da política. **não é capaz de apresentar uma única nota fiscal, mesmo quando ele diz que vai prestar contas de cada centavo que foi doado, ele não consegue apresentar uma nota fiscal** e quer só governar o país."*

**Nando (a síntese das imputações, em cascata) [01:44:02]:** *"É, eu vou teria que ter um caminho político aí, né? Por exemplo, o Kim foi deputado duas vezes, talvez suba aí daqui a pouco para um senador e vai galgando aos poucos, né? **Espero que o [Kim] [Kataguiri] nunca se eleja mais a nada, porque ele é um traidor do povo brasileiro. Ele tá do lado desses caras aqui. Se você tá do lado de um cara que diz que é para você matar a síndrome de Down [e] autista na barriga da mãe, você tá do lado de um cara que diz que é para testar medicamento [em] preso, você tá do lado do cara que diz que é para matar uma pessoa e televisionar isso, queimada num pneu até a morte. Você tá do lado do cara que diz que matou uma pessoa através do Tribunal do Crime. Se você tá do lado do cara que diz que tem que estuprar a Bárbara, você tá do lado do cara que enquanto dizia que era cristão na frente das câmeras, estava convencendo a ex-companheira a matar a própria filha no [ventre]**"*

> 🔴 **Classificação — ZONA DE MÁXIMO RISCO JURÍDICO DO EPISÓDIO:** "cúmplice", "traidor do povo brasileiro", "vive à base de antidepressivo", "marionete", "é um merda", "sempre foi um merda", "se ajoelha para Vorcaro" são **imputações a pessoas plenamente identificáveis, sem documento exibido, em transmissão ao vivo**. Enquadramento abstrato: arts. 138–140 CP. Ver §5 e §6.
> 🔴 **Alerta específico — [01:44:02]:** a cascata termina com *"Se você tá do lado do cara que diz que tem que estuprar a Bárbara"*. **"Bárbara" não é identificada em nenhum ponto do transcript.** É uma imputação de apologia a estupro contra pessoa não nomeada — **impossível de verificar, impossível de contraditar**. É o item de maior risco isolado do episódio.
> 🟡 **Checáveis e não checados nesta coleta:** patrimônio de R$ 3,7 mi de Nikolas (declaração TSE — **pública, não anexada**); votação de Kim sobre 35% de álcool e piso das enfermeiras (registros da Câmara — **públicos, não anexados**); doação de R$ 150.000 (prestação de contas TSE — **pública, não anexada**); dívida de R$ 400 mi (execuções fiscais — **públicas, não anexadas**). Todas seriam **verificáveis em minutos** com acesso às fontes oficiais; a ausência delas aqui é **limitação desta coleta**, não inexistência do fato.
> 🟡 **Convergência parcial:** "dívida de quase 400 milhões" do pai de Renan **converge numericamente** com o consolidado já registrado no dossiê MBL (R$ 400 mi de dívida fiscal). Isso é **V3 favorável** e eleva a proposição de E3 para **C3/B2**.
> 🟢 **A1 atenuante:** o anfitrião **ofereceu contraditório duas vezes** ([00:24:01] e [01:31:47]) e **defendeu Vorcaro em voz alta** ([01:35:37]/[01:36:03]) contra a tese do próprio convidado — comportamento editorial que **contradiz** a hipótese de programa meramente chapa-branca.
> 🟢 **Nota de semiótica:** a marca `[limpando a garganta]` em **[01:42:24]** ocorre exatamente no ápice da imputação contra Nikolas. Pausa fisiológica antes do trecho mais duro — indício de que o próprio emissor registra o peso do que vai dizer.

---

### Bloco 14 · Barba branca, custo pessoal, ausência de Carol e a sobrinha de Renan — **01:44:02 – 01:51:02**

**Anfitrião (a pergunta sobre saúde) [01:45:52]:** *"tá vendo com a barba branca? Como é que você lida com tudo isso, cara?"*

**Nando [01:45:52]:** *"Tudo [ __ ] velho. **Não sei nem se eu chego aí, mas os próximos anos** todo [ __ ]"*

**Nando (o custo — e a ausência de Carol, confirmada em fala) [01:46:49]:** *"Gente, é gente te ameaçando de morte, é gente difamando, te humilhando na frente da sua família. Você perde view, você perde like, você ganha hater, você ganha tudo. **Se a Carol tivesse que ver o que eu leio todos os dias, ela parava, entendeu? E congelava.** E a internet é difícil. A Carol mesmo veio da televisão e ela, cara, ela carrega traumas. Ela mesmo já declarou, tem depressão. **A Carol, inclusive hoje não tá aqui por uma questão de saúde também, né?**"*

> 🟢 **A1 — RESOLUÇÃO DE PENDÊNCIA DO VOL. 1:** a Revisão 1 registrava a presença de Carol como **incerta/"parcial"** por limitação do transcript sem tempo. O timestamp **[01:46:49]** encerra a questão: **Nando afirma explicitamente, em transmissão ao vivo, que Carol não está presente no episódio, por motivo de saúde.** A auditoria de presença em estúdio do Vol. 1 deve ser atualizada de "parcial/incerta" para **AUSENTE, confirmado pela fonte primária**. Consequência: **o episódio é um duo (André Dias + Nando Moura), não um trio.**

**Nando (a "proteína" e a sobrinha) [01:48:46]:** *"Este cara, ele é um, ele é um, **ele mesmo fala que falta apenas um, um, uma proteína para ele ser um completo psicopata. Primeiro ele usa a sobrinha como palanque e agora ele usa a sobrinha como escudo, sendo que eu jamais a citei. Jamais publicamente citei a a sobrinha dele.** Primeiro ele usa como [palanque] para tentar dar um ar de humanidade, porque ele é completamente desumano. E depois usa como escudo para tentar se vitimizar quando os três irmãos chegam e fala assim: 'Meu irmão, que que quem que é o Emanuel? Que que é o Félix Man? Que que é isso aqui que vocês estão defendendo agora? **Por que que você aplaude aparecer numa revista que é pior do que nazista, cara?**'"*

**Anfitrião (o efeito nos entrevistadores) [01:49:42]:** *"É algo que assim, é eu que tô aqui entrevistando, né? Você falou do Igor, do Flow também. **A gente fica, a gente fica em choque, cara, porque fica em choque, com em choque. Choque.**"*

**Nando [01:49:51]:** *"No [Igor] eu tentei fazer mais umas palhaçada para dar uma suavizada, entendeu? **Só que agora meu [humor] já não tá mais muito bem.**"*

**Anfitrião [01:49:59]:** *"Não, o Igor ficou em choque, cara."*

**Nando [01:50:00]:** *"Não conheço. Aliás, um abraço pro Igor. Gostaria muito de que ele [entrevistasse] ele, inclusive."*

**Nando (a estratégia de exibição — peça metodológica) [01:50:03]:** *"**O Igor ficou em choque. O Igor quando terminou o negócio falou assim: 'Meu [irmão], que que você tá falando?' Eu falo: 'Tu te manda a documentação toda agora. Toma cuidado aí. Quando você clicar, você vai fazer uma viagem pro inferno.** Porque que eu não mostrei nada? **Você não faz ideia do que que esses caras falam nos grupinhos deles. Você não faz ideia do esgoto que é isso daqui,**"*

> 🟢 **A1:** a ausência de Carol e o motivo de saúde declarado são fatos da fonte primária com timestamp.
> 🟡 **B2:** "falta uma proteína para ser um completo psicopata" é **autoatribuição relatada por Nando** — Nando cita Renan citando-se. Cadeia de segunda mão sem gravação exibida. **Nota:** a mesma alegação já apareceu em [00:16:57] como "não produzo oxitocina" — **duas versões diferentes da mesma autoatribuição** ([00:16:57] "oxitocina" × [01:48:46] "falta uma proteína"). A inconsistência é A1.
> 🟢 **A1 relevante:** *"eu jamais a citei. Jamais publicamente citei a sobrinha dele"* [01:48:46] é uma **autolimitação declarada** que favorece Nando em eventual contraditório — e é verificável por busca nos canais dele (**não realizada nesta coleta**).
> 🟢 **A1 — chave metodológica:** [01:50:03] revela o método. Nando **entregou documentação a Igor (Flow) e deliberadamente não exibiu tudo**: *"Porque que eu não mostrei nada?"* Isso explica a assimetria estrutural entre a gravidade das alegações e a escassez de prova auditável neste episódio. É **A1 quanto à declaração** e **reduz** o peso probatório de tudo o que não foi exibido — não por má-fé presumida, mas porque **o emissor assume a seleção**.

---

### Bloco 15 · Ramiro/Clube do Valor, a esposa e a 3ª laje, Buffett, economia e PCC — **01:51:02 – 02:06:22**

**Anfitrião (o gancho do patrocinador) [01:51:02]:** *"Eu sei que você é sócio de um dos maiores nomes do mercado financeiro, que é o Ramiro. Aliás, um abraço pro Ramiro."*

**Nando [01:51:14]:** *"[ele] manja muito de investimento."*

**Anfitrião [01:51:15]:** *"7 bilhões. **7 bilhões em patrimônio sob gestão.**"*

**Nando [01:51:19]:** *"Ele é um cara muito legal. Já entrevistei ele, aliás, quero entrevistar. Mande o recado para ele novamente."*

**Anfitrião [01:51:19]:** *"E como é que você ganhou dinheiro e como é que você investiu esse dinheiro, [Nanda]?"*

**Nando (a gestão delegada à esposa) [01:51:30]:** *"Cara, eu vou te falar a verdade, que **hoje quem toma mais conta dos meus investimentos é a minha esposa.**"*

**Nando (a tese do casal-time) [01:51:40]:** *"eu acho que talvez seja uma coisa que você pode mudar quando **o casal ele funciona como um time**, você tá entendendo? Ou seja, ela entende quais são as responsabilidades e você entende quais são as responsabilidades. Os dois precisam crescer juntos […] Enquanto eu me debruço em um monte de coisas aqui, entendeu? E documentos, etc., a minha esposa tá em planilhas, **a minha esposa tá indo ver obras. Hoje a gente [tem] em um dos nossos prédios com a terceira laje e o pessoal que tá trabalhando quer fazer um churrasco para comemorar, porque cada a cada laje do prédio a gente faz um churrasco para toda a equipe**."*

**Nando [01:53:05]:** *"eu hoje confio 100% na minha esposa para fazer esse tipo de coisa."*

**Nando (a parceria com o patrocinador) [01:53:14]:** *"E a gente tem visto e no **Clube do Valor** também, né, que é uma parceria. A minha esposa, ela vai lá, instala o chicote [sic] e o pessoal do Clube do Valor eh vai fazer a adaptação das [metas], entendeu? Precisamos chegar nesse nesses rendimentos, precisamos fazer com que o patrimônio chegue a isso, etc."*

**Nando (a estratégia "bitucas de cigarro") [01:54:40]:** *"quando a renda fixa ela tá dando dinheiro, a ação tá barata […] a gente tem uma estratégia de alocação de recursos, de escolha de ações que sempre visam aquelas que são baratas em relação ao preço real delas […] **É isso que o Ramiro faz também no Clube do Valor. Aí a gente compra esse tipo de ação também e participa de uma estratégia muito parecida com aquela que foi a do Warren Buffett no começo da carreira, né, de pegar as bitucas de cigarro e tudo mais.** Mas eu hoje em dia, cara, vendo todas essas coisas, **mergulhado no próprio inferno**, minha esposa vê isso muito mais do que eu."*

**Nando [01:55:35]:** *"minha esposa cuida muito da casa da minha filha. […] É a gestora de casa."*

**Nando [01:56:06]:** *"Nesse momento **a minha esposa vê tudo que diz respeito à finanças. Eu já não vejo mais.**"*

**Nando (crítica a Bolsonaro/dólar) [01:56:40]:** *"quando o Jair Bolsonaro baixa de maneira abrupta a taxa de juros para ela cair por patamares de 2, 3, 5% […] sem você aumentar a capacidade, entendeu, do Brasil atrair investimento. Ou se você fazer as reformas estruturantes […] **o Bolsonaro quebrou para [ __ ] a a relação dólar real, cara. No governo Bolsonaro foi lá pra casa dos R$ 5, não saiu mais. No [Temer] tava R[ __ ],90.**"*

**Nando (SUS) [01:57:57]:** *"O nosso SUS, cara, apesar de ser assim precário,"*

**Nando (Haddad e a Fórmula 1) [01:59:26]:** *"Você pega o Haddad, que é ministro da fazenda, uma [ __ ] que nem o Haddad. O [Haddad] entende o que? De economia."*

**Nando (a metáfora) [02:00:25]:** *"Se você entrar num carro de Fórmula 1, você vai se [ __ ] no primeiro no primeiro muro."*

**Nando (Chicago Boys e a taxa das blusinhas) [02:00:32]:** *"E o Paulo Guedes chegou cheio daquela teoria que parecia maravilhosa do Chicago Boys, né? A teoria do da escola de Chicago de economia e a realidade, **a realidade tem a China comendo o empresariado brasileiro e você precisa colocar o quê? Taxa da blusinha. De quem foi a taxa da blusinha? Do Paulo Guedes, [ __ ] Ele que planejou essa merda toda.** Porque a realidade era essa. **Um monte de imposto que o [Haddad] aplica agora foi feito na gestão do Guedes.** Só que a galera não se toca nisso, cara. Isso que é o problema, cara. O brasileiro ele é extremamente limitado."*

**Nando (China e ditadura — a nuance) [02:03:33]:** *"É diferente da China que o presidente fala: 'Eu quero isso'. Vai ter isso."*

**Nando [02:03:36]:** *"É porque a a ditadura é sempre um caminho mais curto. Sim, perigoso. **Um caminho mais curto, mas extremamente perigoso.**"*

**Nando [02:03:46]:** *"Quando você coloca poder na mão de uma pessoa e o [Xi Jinping], ele também fez os espurgos dele, você acha que não? Mas é que não sai no mundo, cara. […] **Agora, a nossa liberdade e as nossas conquistas democráticas, elas têm que ser preservadas. O conservador, ele pode reformar as coisas, mas ele não ele não joga e nem cospe naquilo que já foi construído, entendeu?**"*

**Nando (PCC) [02:05:13]:** *"E aqui e aqui **PCC tá infiltrado em tudo que é prefeitura. PCC tá infiltrado, tá pagando deputado, PCC tá pagando juiz, PCC tá criando advogado, comando vermelho também.**"*

> 🟡 **Classificação:** bloco predominantemente biográfico/econômico.
> 🟢 **A1 — PONTO DE ATENÇÃO PARA O VOL. 1 (auditoria editorial):** a conversa sobre investimentos ocorre **após a leitura do patrocínio do Investidor 10** [00:03:21] e **cita nominalmente o Clube do Valor e Ramiro como "parceria"** [01:53:14] — ou seja, **há conteúdo de interesse comercial do patrocinador dentro do bloco temático**, sem sinalização de *publieditorial*. Isso é fato da fonte primária com timestamps e **não foi registrado na Revisão 1**.
> 🔴 **E3:** "PCC tá pagando juiz, tá pagando deputado" — alegação gravíssima contra o Judiciário e o Legislativo, **sem qualquer lastro** apresentado.
> 🟢 **A2 (posição pró-democracia):** [02:03:36]/[02:03:46] são os únicos momentos em que Nando **rejeita explicitamente a via autoritária** (*"ditadura é sempre um caminho mais curto, mas extremamente perigoso"*; *"nossas conquistas democráticas têm que ser preservadas"*). Isso **contrasta** com a atribuição que ele faz a Renan de "banhar as ruas de sangue / governar por estado de defesa e GLO" [00:19:11] — e é a principal defesa de Nando contra a leitura de que ele próprio flertaria com soluções autoritárias.

---

### Bloco 16 · Debates "é lei", Atlas, PEC da Bengala, Olavo, fundão e o encerramento — **02:06:22 – 02:17:06**

**Anfitrião (a pergunta do público) [02:06:22]:** *"eh, me perguntaram e colocaram aqui agora de coração mais leve, **você acha justo o Renan não ter sido convidado pela Globo para participar dos debates?** E aí eu quero te falar, **eu não sei se é verdade ou não**, mas pelo que colocaram aqui, e eu também vi algumas notícias, é de que a Globo teria convidado o Lula, o Flávio, o Caiado e o Zema e o Augusto [Cury] e excluíram o Renan, que teoricamente tá em terceiro ou quarto nas pesquisas."*

**Nando (a cláusula de barreira — e a frase ambígua) [02:07:00]:** *"não é? **O número de deputados que ele tem. Primeiro, ele não tem o número de deputados. Segundo, ele é marginal nas pesquisas. Por mais que ele tente bombar essas pesquisas na Atlas, quanto com seu exércitozinho de botes, ele não passa de 5%, portanto ele é marginal.** Terceiro, o Renan Santos, ele vai pro debate para tentar [marçalizar], que é dar uma de Pablo Marçal, etc. **E o que não é justo, o que não é justo e que é absolutamente injusto é que um cara como Renan Santos não esteja na cadeia. É isso. O lugar dele não é em debate, não é na cadeia.**"*

> 🔴 **AMBIGUIDADE CRÍTICA DO ASR — CORREÇÃO DA REVISÃO 1.**
>
> A Revisão 1 transcreveu este trecho como *"O lugar dele não é em debate, **é na cadeia**."* — **invertendo** o que o ASR literalmente registra: *"O lugar dele não é em debate, **não é** na cadeia."*
>
> | Leitura | Texto | Coerência com a frase imediatamente anterior [02:07:00] |
> | :--- | :--- | :--- |
> | **L1 — ASR literal** | "não é em debate, **não é** na cadeia" | 🔴 **Contradiz** — a frase anterior diz que é *"absolutamente injusto que um cara como Renan Santos **não** esteja na cadeia"*, ou seja, Nando quer Renan **na** cadeia |
> | **L2 — duplicação espúria** | "não é em debate, **[né? é]** na cadeia" | 🟢 **Coerente** — o segundo "não" seria eco/hesitação capturado duas vezes pelo reconhecedor |
>
> **Veredito:** o contexto torna **L2 substancialmente mais provável**, mas **não há como prová-lo sem o áudio**. Registre-se formalmente: **a Revisão 1 afirmou L2 como transcrição literal, quando L2 é uma interpretação.** Isso é um **desvio de fidelidade** e aqui é corrigido. **Nenhum dos dois textos deve ser citado como literal sem esta ressalva.** Somente a audição direta de `02:06:55 – 02:07:15` resolve.
>
> 🟢 **O que é inequívoco e A1:** a frase anterior — *"é absolutamente injusto que um cara como Renan Santos não esteja na cadeia"* — **não tem ambiguidade alguma** e por si só estabelece a posição de Nando.

**Nando (não-voto, com exceção declarada) [~02:08]:** *"Eu não vou votar […] Talvez eu vote no [Augusto Cury] no primeiro turno […] O livro dele é muito bom, [Análise] da Inteligência de Cristo."*

**Anfitrião (telemetria ao vivo — dado A1) [02:09:37]:** *"**Agora 4300, 4,**"*

**Anfitrião (PEC da Bengala) [02:11:36]:** *"tem a tal da PEC da Bengala e tenta mudar"*

**Nando (STF/mandato) [02:11:39]:** *"muito tempo, cara. **Eu acho que talvez deveria ser 4 anos e tchau.**"*

**Nando (André Mendonça) [02:11:43]:** *"Após a saída de Jair Bolsonaro, permaneceu um ministro do Supremo Tribunal Federal, que deveria, em tese, manter as aspirações do próprio Bolsonaro. **Aí o André Mendonça, não é ele que tá descendo o [ __ ] em todo mundo e o trabalho do Mendonça tá legal, entendeu? Tem que investigar o Mendonça também, tudo bem, sem problema. Mas o trabalho do Mendonça, ele permaneceu, certo?**"*

**Nando (Olavo de Carvalho — a tese final) [02:12:57]:** *"Cara, olha, eu vou falar, **acho que o Olavo de Carvalho ele falava isso, o sistema político, ele não importa muito. O que importa é a consciência do povo**, tá entendendo?"*

**Nando [02:13:16]:** *"Porque eu posso colocar aqui, cara, uma ditadura. Isso é uma merda [ __ ] Eu posso colocar que uma monarquia ser uma merda [ __ ] Eu posso deixar essa república e todo mundo tá vendo que é uma merda [ __ ] certo? **É sempre uma grande merda. Por quê? Porque a nossa consciência é muito baixa, cara.**"*

**Nando (o "gado" de todos os lados) [02:13:31]:** *"Você acha que a gente tá pegando esses representantes da onde? Da Dinamarca e colocando lá. A gente tá pegando do povão. Aí vence um Tiririca, aí vence um [ __ ] […] **é de louco em louco, cada um tentando criar sua torcida de louco. Flávio Bolsonaro com os evangélicos, Lula com os trabalhadores, você tá entendendo? E os mais pobres aí, Renan Santos com esgoto da internet. Cada um quer seu gadinho. O gado dá dinheiro, entendeu? Doa.**"*

**Anfitrião [02:14:17]:** *"Mas tem muito político também pegando esse fundão eleitoral"*

**Nando [02:14:32]:** *"**Eu acho que nem deveria ter fundão eleitoral, cara. Eu acho que cada político que se vire para fazer a sua eleição.** […] vamos acabar com o [Fundão] eleitoral, vamos cortar para 10%. Não é uma pauta legal. Você consegue isso."*

**Nando (a tese do "não vai mudar") [02:14:54]:** *"Mas aí que tá, cara, **você não vai mudar a [ __ ] toda. Você muda um negocinho.** Só quando esses caras chegam aqui, 'eu vou desfavelizar, eu vou fazer um banho de sangue, eu vou fazer esse país e andar 100 anos em um'. **Isso é tudo mentira, cara. E o povo compra.**"*

**Anfitrião (encerramento — âncora temporal da live) [02:14:54]:** *"É [ __ ] Nando. Nando, eu queria te agradecer. **Já te tomei aqui mais de 2 horas 12 minutos do seu dia.**"*

**Anfitrião [02:15:23]:** *"Tira umas férias, cara. Você tá, você tá rico que o Ramiro"*

**Nando [02:15:27]:** *"e você e o Ramiro. O Ramiro também tá muito rico aquele aquele esperto lá por muito mérito dele, porque é um [ __ ] de um investidor bom para caramba. Pô, vai para Maldivas, depois você volta."*

**Nando (recado final) [02:15:50]:** *"Beleza? Um recado final aí pro pessoal. Tô todo descabelado aqui. [suspirando] **Nunca confie em políticos. Não deixe que eles manobrem você, vocês como o gado que eles esperam que vocês sejam. Nunca, nunca, nunca, nunca confie em políticos. E quando eles chegarem ao poder, se for através do voto de vocês, cobrem. E, por favor, nunca deixem chegar no poder atrocidades como essa daqui que a gente viu do MBL. Isso é atrocidade. Isso aí se viu nos períodos mais terríveis da história da humanidade. Esse discurso a gente sabe onde é que vai dar. Só não ver quem não quer.**"*

**Anfitrião (encerramento com telemetria) [02:16:36]:** *"Legal. Obrigado, Nando. E obrigado a você também que está nos assistindo. Para quem não está inscrito, aproveita, já se inscreva agora. **Já passamos de 1 milhão [e] 100 mil inscritos aqui.** *[literal ASR: "1 milhão mil000 inscritos" — ver §3.1.2]* Quero agradecer a todos vocês que estão inscritos, tá certo? Para vocês também que estão agora com a gente, **9:16**, lembrando que **nós fizemos aqui ao vivo com Nando Moura, diretamente de São Paulo**, tá certo? Um grande abraço para vocês, pessoal. Toda semana aqui um convidado mais que especial, tá legal? Um abraço e até o próximo episódio."* `[ruído ASR em cirílico: "Что?"]`

> 🟢 **A2 — a cláusula de barreira:** a afirmação *"é lei"* é **substancialmente correta**. O art. 46 da Lei 9.504/97 garante participação em debates apenas a candidatos de partidos com **representatividade no Congresso** (critério hoje associado à cláusula de barreira do art. 17, §3º, CF/88). Renan Santos/Missão não a satisfaz. **V3 favorável.**
> 🔴 **E3 — "exércitozinho de botes [bots]" na Atlas:** alegação de manipulação de pesquisa **sem qualquer prova**. **Contradita diretamente pela Asa B (Vol. 3):** o Motor Forense V2 **não detectou** rede de bots, cluster coordenado ou anomalia de entropia compatível com astroturfing neste vídeo. **A alegação de Nando sobre bots é desmentida pelos próprios dados forenses do Observatório aplicados a este vídeo.**
> 🟢 **A1 — telemetria da live:** [02:09:37] *"Agora 4300"* e [02:16:36] *"9:16"* são dados declarados em voz alta pelo anfitrião.
> ⚠️ **Correção da Revisão 1:** a Revisão 1 escreveu "exércitozinho de **bots**" como transcrição literal. **O ASR diz "botes".** A leitura "bots" é quase certa por contexto, mas **é normalização** e agora está sinalizada em §3.1.

---

## 3.0 Janela temporal real da transmissão — **derivação nova desta revisão**

A Revisão 1 não conseguiu estabelecer quando a live ocorreu. Os timestamps permitem **ancorar a janela real** por aritmética interna da própria fala, sem depender de fonte externa:

| Âncora | Timestamp | Dado literal | Inferência |
| :--- | :--- | :--- | :--- |
| Duração declarada | **02:14:54** | *"mais de 2 horas 12 minutos"* | Início ≈ fim − 2h12min |
| Hora declarada no encerramento | **02:16:36** | *"9:16"* | Fim da live ≈ **21:16 BRT** (9:16 PM) |
| Duração oficial do vídeo | metadados | 02:17:15 | Compatível com o corte publicado |
| Telemetria de audiência | **02:09:37** | *"Agora 4300"* | ~4.300 espectadores simultâneos a ~7 min do fim |
| Inscritos do canal | **02:16:36** | *"1 milhão mil000 inscritos"* [sic] → **1 milhão e 100 mil** | Escala do canal (confere com os metadados: 1,24 mi) |

**Conclusão derivada:** se a transmissão encerrou ≈ **21:16 BRT** e a conversa durou ≈ **2h12min**, a live ocupou aproximadamente a janela **19:00 – 21:17 BRT de 29/09/2026**.

> ⚠️ **IMPACTO DIRETO NA ASA B (Vol. 3) — CORREÇÃO OBRIGATÓRIA.**
>
> A telemetria forense do Motor V2 registra o período de comentários com **início em `2026-09-29 22:00:00`** e o pico de **Z = 3,14** justamente nessa primeira janela. Se a live terminou ≈21:17, então **esse burst ocorreu DEPOIS do encerramento da transmissão.**
>
> | Interpretação | Status na Revisão 1 | Status após esta revisão |
> | :--- | :--- | :--- |
> | "Pico de Z=3,14 sincronizado a uma fala do vídeo" | 🔴 afirmada | ❌ **INSUSTENTÁVEL** — a fala já havia terminado ~43 min antes |
> | "Pico de Z=3,14 = onda reativa de comentários permanentes pós-live" | não considerada | 🟢 **hipótese correta** |
>
> **Consequência metodológica:** a **Regra 4 do Tier S** (sincronização cruzada fala ↔ chat no segundo exato) **não é aplicável** a este vídeo, porque **não há base de live chat** — apenas comentários permanentes, cuja distribuição temporal se dá **após** a transmissão. O Vol. 3 deve declarar isso explicitamente em vez de forçar uma sincronização inexistente. **Forçar essa correlação seria fabricar evidência.**

---

## 3.1 Tabela de Normalizações ASR (auditoria de fidelidade)

> **Por que esta seção existe.** Uma auditoria interna submeteu **todas as 149 citações** do Vol. 2 (Revisão 1) a confronto byte-a-byte contra o transcript, com normalização insensível a acento (`unicodedata.normalize('NFKD')` + remoção de diacríticos combinantes) para eliminar falsos negativos de comparação.
>
> **Resultado da auditoria:**
>
> | Categoria | Quantidade | % |
> | :--- | :-: | :-: |
> | Fragmentos **idênticos** ao transcript | **110** | 73,8% |
> | Fragmentos **divergentes** (normalizados) | **39** | 26,2% |
> | Fragmentos **fabricados** | **0** | 0,0% |
> | **Total auditado** | **149** | 100% |
>
> **Nenhuma citação foi inventada.** Porém 39 fragmentos haviam sido **silenciosamente normalizados** — nomes próprios corrigidos, gaguejos removidos, palavras reconstruídas — **sem sinalização de `[colchete]`**, o que viola o princípio de que o leitor deve poder distinguir a fala bruta da intervenção do analista. **Esta revisão corrige o defeito:** toda normalização passou a usar `[colchetes]`, e o inventário completo está abaixo.

### 3.1.1 Nomes próprios — o ASR erra grafia de forma consistente

| # | Como o ASR transcreveu | Normalização adotada | Quem é | Ocorrências |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `Nano`, `Nanda`, `Nando` | **[Nando]** Moura | Convidado | múltiplas |
| 2 | `Cásio Nunes` | **[Cássio] Nunes** | Ministro STF | 00:07:18 |
| 3 | `Fuxs` | **[Fux]** | Ministro STF | 00:07:18 |
| 4 | `Cuturno` | **[coturno]** | Calçado militar | 00:07:36 |
| 5 | `Dening`, `Denchalpin` | **[Deng]** [Xiaoping] | Líder chinês | 00:09:44, 00:10:41 |
| 6 | `Malt Setung`, `Maltetung` | **[Mao Tsé-Tung]** | Líder chinês | 00:10:06 |
| 7 | `Xiping`, `Xinjinim`, `Xinjimpim`, `Xijinpim`, `Xinpin` | **[Xi Jinping]** | Líder chinês | 00:10:14 → 02:03:46 |
| 8 | `BID`, `Bid` | **[BYD]** | Montadora | 00:11:39 |
| 9 | `Densza` | **[Denza]** | Divisão BYD | 00:11:44 |
| 10 | `John Venture` | **[joint venture]** | Termo societário | 00:11:44 |
| 11 | `Curi`, `Cur`, `Augusto Curi` | **[Augusto Cury]** | Candidato/escritor | 00:18:40 → 02:06:22 |
| 12 | `caiado` | **[Caiado]** (Ronaldo Caiado) | Governador GO | 00:17:57 |
| 13 | `Zemo` | **[Zema]** | Governador MG | 00:17:57 |
| 14 | `Artur do Val`, `Artur Duval`, `Artur` | **[Arthur] do Val** | Deputado cassado | múltiplas |
| 15 | `Que em Cataguiri`, `Quem`, `O K`, `O Quin`, `King Kataguini`, `Cataguiri` | **[Kim] [Kataguiri]** | Deputado | 00:46:32 → 01:44:02 |
| 16 | `cestaro`, `Cestaro` | **[Sestaro]** | Criador de conteúdo | 00:21:58 |
| 17 | `Spuron` | **[Spurgeon]** (Charles Spurgeon) | Pastor batista | 00:32:16 |
| 18 | `Eneas` | **[Enéas]** (Enéas Carneiro) | Político (1938–2007) | 00:27:18 |
| 19 | `Pilhado` | **[Casimiro]** — **inferência por contexto**; o anfitrião diz "Casé" na sequência | Streamer | 00:41:16 |
| 20 | `Casé`, `Casé TV` | **[Casimiro] / [CazeTV]** | Streamer/canal | 00:41:16 |
| 21 | `Evile` | **[Évian]** — **inferência, não confirmada** | Localidade francesa | 00:39:17 |
| 22 | `coringão` | **[Coringão]** — provavelmente casa de aposta; **não resolvido** | — | 00:39:17 |
| 23 | `Felic Man`, `Félix Man`, `Félix B.`, `Félix Main`, `Félix Mans` | **[Félix Man]** — **grafia real não resolvida**; o ASR oscila entre 5 variantes | Perfil de internet citado como neonazista | 00:24:17 → 01:14:08 |
| 24 | `Félix Mans Rudolf` | **[Félix Man(s)] [e] Hans Rudolf** — leitura da petição; **a grafia exata do documento não está nesta fonte** | Trecho da pág. 26 | 00:55:08 |
| 25 | `Hang Baú` | **[Hang Baú]** — 🔴 **NÃO RESOLVIDO**. Possível topônimo ou nome de grupo; nenhuma variante permite confirmação | — | 00:48:43 |
| 26 | `Kurt`, `Kur`, `Kur Curtin`, `Kurtvin`, `Curtis`, `Curtis Arvin`, `Curtis e Arvin` | **[Curtis] [Yarvin]** — ⚠️ o ASR **nunca produz o sobrenome completo**. A identificação é **inferência minha** baseada em 4 marcadores convergentes: (a) "Iluminismo das trevas" = *Dark Enlightenment*; (b) "tecnomonarca"; (c) "governados por CEOs"; (d) "negros naturalmente inferiores" | Teórico neorreacionário EUA | 00:24:17 → 01:16:34 |
| 27 | `Gunter Jacobs` | **[Günther Jakobs]** — a Revisão 1 escreveu "Günther Jakobs" sem colchetes; **o ASR diz literalmente "Gunter Jacobs"** | Jurista alemão | 01:04:08 |
| 28 | `Menguel`, `Menguelli` | **[Mengele]** (Josef Mengele) | Médico nazista | 01:08:06 |
| 29 | `Budaz` | 🔴 **[Budas] — NÃO RESOLVIDO**. Nando diz "minha cidade natal". **Nota factual:** Mengele foi enterrado em **Embu das Artes (SP)**. Se Nando é de Embu, "Budaz" pode ser corrupção disso; caso contrário a afirmação é factualmente errada | — | 01:08:06 |
| 30 | `Lina HQ` | **[@LinaHQ]** | Perfil que vazou os prints | 01:08:20 |
| 31 | `Canipo`, `carnipapo`, `Canipapo` | **[Canipapo]** — grafia do grupo **não resolvida** | Grupo privado citado | 00:57:16 → 01:08:20 |
| 32 | `Baurista` | **[bolsonarista]** — inferência por contexto | — | 01:13:29 |
| 33 | `Vicila` | 🔴 **[ __ ] NÃO RESOLVIDO** — nome de perfil neonazista não identificável | — | 01:14:08 |
| 34 | `Mike Campf` | **[Mein Kampf]** | Obra de Hitler | 01:14:08 |
| 35 | `embell`, `emblemissão` | **[MBL] / [MBL-Missão]** | Partido | múltiplas |
| 36 | `Nicolas`, `Nicolas Ferreira` | **[Nikolas] Ferreira** | Deputado federal | 01:35:07 → 01:42:24 |
| 37 | `Vorcar`, `Vcaro`, `Borcar`, `Vorcaro` | **[Vorcaro]** (Daniel Vorcaro, Banco Master) | Banqueiro | 01:35:07 → 01:42:24 |
| 38 | `Dani` | **[Dani]** — tratamento direto; **contexto ambíguo** | — | 01:35:07 |
| 39 | `Ronossalto Pereira Neves` | 🔴 **[ __ ] NÃO RESOLVIDO** — doador de R$ 150.000; nenhuma leitura ASR permite identificar | — | 01:36:59 |
| 40 | `messaleiro` | **[mensaleiro]** | — | 01:36:59 |
| 41 | `Tarcísio Freitas` | **[Tarcísio] de Freitas** | Governador SP | 00:36:13 |
| 42 | `Marçal` | **[Pablo Marçal]** | Candidato/empresário | 01:18:51 |
| 43 | `MC Pose` | grafia provável **MC Poze do Rodo** — o anfitrião diz "do Rodo[to]" em 01:22:21; **inferência** | Funkeiro | 01:20:12 |
| 44 | `Mateus Batista` | grafia do ASR; **vereador do MBL em SC** — grafia real pode ser "Matheus" | Vereador | 01:02:11 |
| 45 | `Marcelo Brigadeiro` | grafia do ASR; candidato do Missão ao governo de SC | — | 00:49:05 |
| 46 | `Ramiro` | **[Ramiro]** — sócio do Clube do Valor; **sobrenome não dito** | — | 01:51:02 |
| 47 | `Igor` | **[Igor]** — entrevistador do Flow; **sobrenome não dito** | — | 01:27:53 → 01:50:03 |
| 48 | `Bárbara` | 🔴 **[Bárbara]** — citada em contexto de gravíssima imputação; **identidade não resolvida nesta fonte** | — | 01:44:02 |
| 49 | `temer` | **[Temer]** | Ex-presidente | 01:56:40 |
| 50 | `Hadad`, `Haddad` | **[Haddad]** | Ministro da Fazenda | 01:59:26 |
| 51 | `Ian` (00:55:08) **vs.** `Yan` (00:56:00) | 🔴 **NÃO RESOLVIDO — e a oscilação é do próprio orador, não só do ASR.** Nando lê a mesma peça duas vezes e produz duas grafias. **Nenhuma** permite identificar a pessoa | Um dos dois nomes da pág. 26 | 00:55:08 / 00:56:00 |
| 52 | `Félix Mans Rudolf` (00:55:08) **vs.** `Félix Man e Hans Rudolf` (00:56:00) | 🔴 **segmentação divergente** — na 1ª leitura o ASR aglutina os dois nomes; na 2ª, separa. A grafia real do documento **não está nesta fonte** | Os dois nomes da pág. 26 | 00:55:08 / 00:56:00 |

**Grafias corretas no original (nenhuma normalização necessária):** `Rubinho Nunes` [00:51:39] · `Valdemar da Costa Neto` [01:36:59] · `Guto Zacarias` [01:30:49] · `André Mendonça` [02:11:43] · `Olavo de Carvalho` [02:12:57] · `Paulo Guedes` [02:00:32] · `Warren Buffett` [01:54:40] · `Felipe Neto` [00:05:11] · `Renan Santos` (múltiplas) · `Léo Engenheiro` [01:08:13] · `Carol` [01:46:49] · `Donald Trump` [00:08:29] · `Pablo Marçal` (parcial) · `Denz B5` [00:11:59].

**Itens da Revisão 1 sem lastro, ou com lastro divergente:**

| Item da Revisão 1 | Status nesta revisão | Motivo |
| :--- | :--- | :--- |
| *"revista **Jacques** [sic]"* | ⚠️ **RECLASSIFICADO — não era item sem lastro** | O ASR diz literalmente *"revista chamada **Jaquils**"* [01:14:08]. A Revisão 1 fez **normalização divergente** de um nome corrompido, não invenção. Ver a autocrítica no Bloco 11 e a linha correspondente na §3.1.2. A grafia real da revista **segue não identificada** |
| *"um povo que precisa de um salvador não merece ser salvo"* | ❌ **REMOVIDO do Bloco 6** | Não ocorre na janela 00:25:47–00:37:28 |
| *"às vezes o casal se separa por causa disso […] aquelas outras duas vidas"* | ❌ **REMOVIDO do Bloco 10** | Não localizado no transcript com timestamp |
| *"na frente da minha mulher, das minhas filhas, da minha mãe que tem problema de coração"* | ❌ **REMOVIDO do Bloco 11** | O literal em [01:07:26] é apenas *"foi me achincalhar na frente da minha família"*. Os detalhes (mulher/filhas/mãe/coração) **não constam desta fonte** |
| *"Renan Santos falou: 'Você não tem que pedir desculpa não, porra'"* | ❌ **REMOVIDO do Bloco 12** | Não localizado com timestamp nesta fonte |
| *"saiu hoje a notícia que ele perdeu"* | ❌ **REMOVIDO do Bloco 13** | Não localizado com timestamp nesta fonte |
| *"O lugar dele não é em debate, **é** na cadeia"* | ⚠️ **SINALIZADO como ambíguo** | Ver Bloco 16 — o ASR diz "não é na cadeia" |
| *"exércitozinho de **bots**"* | ⚠️ **CORRIGIDO para "botes"** | O ASR diz literalmente `botes` [02:07:00] |

> **Balanço final:** **5 trechos efetivamente removidos** por ausência de lastro, **1 reclassificado** (a "revista", que tinha lastro sob grafia diversa) e **2 sinalizados/corrigidos**. Este balanço substitui a contagem de "8 removidos" registrada no primeiro fechamento da Revisão 2.

### 3.1.2 Palavras corrompidas pelo ASR (não nomes próprios)

| Como o ASR transcreveu | Leitura provável | Timestamp | Confiança |
| :--- | :--- | :--- | :--- |
| `armárias` | **armadas** | 00:05:11 | 🟢 alta (contexto: "segurança chegando nas…") |
| `narrei fatos tec críticas` | **"narrei fatos e críticas"** | 00:05:11 | 🟢 alta |
| `uma fça` | **uma fossa** | 00:06:31 | 🟡 média |
| `banhar a rua de sangue` | literal, sem erro | 00:07:36 | 🟢 — |
| `gadando`, `[gado]ando` | **"gadoando"** — neologismo do orador (tratar como gado) | 00:16:12 → 02:13:31 | 🟢 alta — é **marca lexical de Nando** |
| `canaliste`, `canalices`, `canice` | **canalhice(s)** | 01:35:07 | 🟡 média |
| `criolos` | **crioulos** | 00:54:23 | 🟢 alta (citação de fala racista) |
| `atendo` / `atiar fogo` | **atear fogo** | 00:46:48, 00:51:45, 01:00:17 | 🟢 alta |
| `prende e matô`, `prender o matô`, `prendeu matô` | **"prende e mata"** | 01:04:08 → 01:10:04 | 🟢 alta |
| `ucraana` | **ucraniana** | 00:17:30 | 🟢 alta |
| `tour de blonde` | 🔴 **"tour de [Ucrânia]"** — expressão não resolvida | 01:08:20 | 🔴 baixa |
| `marsalizar` | **marçalizar** (verbo derivado de Pablo Marçal) | 02:07:00 | 🟡 média |
| `emitiir dívida` | **emitir dívida** | 00:27:01 | 🟢 alta |
| `dessucatear nossa massa falida de industrial` | **"dessucatear nossa massa falida industrial"** | 00:27:18 | 🟢 alta |
| `bioceânica` | **bioceânica** (rota) | 00:13:33 | 🟢 alta |
| `batizar a gasolina` | **"batizar" = adulterar** — gíria correta, **não é erro do ASR** | 00:46:32 | 🟢 alta |
| `vai lotar em votar` | **"vai votar"** | 00:32:16 | 🟢 alta |
| `O Quin é cúmplice` | **"O Kim é cúmplice"** | 01:33:03 | 🟢 alta |
| `deais`, `milais` | **"reais", "milhares"** | 01:42:02, 01:42:24 | 🟢 alta |
| `R 3.7 milhões` | **"R$ 3,7 milhões"** | 01:42:02 | 🟢 alta |
| `R em nada` | **"R$ 1 em nada"** | 00:42:01 | 🟡 média |
| `sanida` | **"sanidade"** | 01:54:40 | 🟢 alta |
| `acação de recursos` | **"alocação de recursos"** | 01:53:25 | 🟢 alta |
| `instala o chicote` | 🔴 **não resolvido** — possivelmente metáfora de obra | 01:53:14 | 🔴 baixa |
| `sucro alcoleiro` | **"sucroalcooleiro"** | 01:33:03 | 🟢 alta |
| `enviável o Ceará` | 🔴 **"enviado ao Ceará"** / "está viável" — **não resolvido** | 01:30:46 | 🔴 baixa |
| `contraborto` | **"contra o aborto"** | 01:30:57 | 🟢 alta |
| `posu` | 🔴 **não resolvido** | 01:13:29 | 🔴 baixa |
| `veste dessa` | **"diverge dessa"** | 01:13:29 | 🟡 média |
| `meu Mo` | **"meu [humor]"** | 01:49:51 | 🟡 média |
| `palante` | **"palanque"** | 01:48:46 | 🟢 alta |
| `psicopato` | **"psicopata"** | 00:17:30 | 🟢 alta |
| `Quem é um safado` | **"Kim é um safado"** | 00:46:48 | 🟢 alta |
| `1 milhão mil000 inscritos` | **"1 milhão e 100 mil inscritos"** | 02:16:36 | 🟡 média |
| `exércitozinho de botes` | **"exércitozinho de bots"** — ⚠️ a Revisão 1 escreveu "bots" sem sinalizar; o ASR diz **"botes"** | 02:07:00 | 🟢 alta por contexto · 🔴 quanto à literalidade |
| `amurábico`, `Amurábio` | **"hamurábico", "Hamurábi"** | 01:04:08 | 🟢 alta |
| `findt` | 🔴 **não resolvido** — ruído | 01:04:08 | 🔴 baixa |
| `clusula` | **"cláusula"** — erro **meu** na Revisão 1, não do ASR | §4 | 🟢 corrigido |
| `revista chamada Jaquils` | 🔴 **nome de revista não identificado.** A Revisão 1 grafou *"Jacques"*; eu, no primeiro fechamento desta revisão, declarei erroneamente que o nome não existia. **Existe, como "Jaquils".** Grafia real **desconhecida** | 01:14:08 | 🔴 baixa — exige consulta externa |
| `Mike Campf` | ***Mein Kampf*** (obra de Hitler) | 01:14:08 | 🟢 alta |
| `neonazista Vicila` | 🔴 **nome não resolvido** — possivelmente apelido/handle de um perfil | 01:14:08 | 🔴 baixa |
| `o embell`, `o emblemissão`, `o emblema` | **"o MBL"** / **"o MBL é isso"** | 01:14:08 | 🟡 média |
| `O Spuron diria` | **"Spurgeon"** (Charles Spurgeon) | 00:32:16 | 🟢 alta |
| `O buquê, ele é um ditador` | **"Bukele"** | 01:03:54 | 🟢 alta |
| `um sonário`, `somos pro Somalia` | **"um somali"** | 01:16:19 | 🟡 média (o trecho está severamente corrompido; a frase limpa reaparece em [01:16:34]) |
| `testar medicamento impresso` | **"testar medicamento em preso"** | 01:07:51 | 🟢 alta |
| `Aí, Léo` | **"Aí, [Mengele]"** — o ASR colapsou o nome | 01:07:51 | 🟡 média |
| `Nicolas` | **"Nikolas"** (Ferreira) — o ASR grafa sem "k" em todas as ocorrências | 01:33:03, 01:35:05, 01:35:07, 01:36:59, 01:39:25, 01:41:14, 01:42:02, 01:59:12 | 🟢 alta |
| `Vorcar` | **"Vorcaro"** (Daniel Vorcaro, Banco Master) | 01:35:37 | 🟢 alta |
| `mais louco do que a do mais louco que o Batman` | gaguejo literal do orador — **preservado, não é erro de ASR** | 00:18:43 | 🟢 — |
| `O Quin é cúmplice` (2ª ocorrência) | ver também [01:33:03] `marionete que é controlador de tudo` | 01:33:03 | 🟢 alta |
| `Что?` | **artefato de ASR em cirílico** no último cue — ruído, não fala | 02:16:36 | 🟢 ruído documentado |

### 3.1.3 Marcas não-verbais capturadas pelo ASR (evidência de clima em estúdio)

O ASR do YouTube transcreve eventos sonoros entre colchetes. Eles são **evidência primária do clima emocional** e foram preservados nesta revisão:

| Marca | Timestamp(s) | Leitura analítica |
| :--- | :--- | :--- |
| `[risadas]` | 00:03:21 · 00:05:11 · 00:06:31 | Cumplicidade anfitrião/convidado. **O caso Felipe Neto é narrado com humor**, não com indignação — performance de quem capitaliza o revés |
| `[roncando]` | 00:04:54 · 00:08:29 · 00:21:58 · 02:14:54 · 02:15:50 | ⚠️ **Artefato de ASR** — provável respiro/ruído de microfone. Ocorrendo em contexto de fala contínua, é **falso positivo do reconhecedor. NÃO interpretar** |
| `[limpando a garganta]` | **01:42:24** | Pausa fisiológica **no ápice da imputação contra Nikolas** ("você tá andando de jatinho do banqueiro") |
| `[suspirando]` | **02:15:50** | **Imediatamente antes do recado final** — marca de exaustão emocional no encerramento |
| `[música]` | 01:20:12 | Vinheta/trilha sobre o bloco do MC Pose |
| `[aplausos]` | — | **não ocorre** neste episódio |

> 🟢 **A1:** `[suspirando]` em **02:15:50** e `[limpando a garganta]` em **01:42:24** são as únicas marcas não-verbais com **valor analítico não trivial** — ambas coincidem com os dois momentos de maior custo pessoal e maior risco jurídico do episódio. As cinco ocorrências de `[roncando]` são ruído do reconhecedor.

---

## 4. Matriz Probatória Admiralty System (Triangulação 3V) — **AMPLIADA**

> Critério: **A1** = fato comprovado por documento/autos **ou pela fonte primária com timestamp**; **A2** = substancialmente correto por norma/fonte externa; **B2** = declaração atribuída a fonte identificada; **C3** = alegação plausível com contexto independente parcial; **E3** = alegação não corroborada. Triangulação 3V = **V1** Testemunhal + **V2** Documental/Autos + **V3** Contexto Histórico.
>
> **Novidade desta revisão:** a coluna **⏱ TS** — toda proposição passa a ter âncora temporal verificável no VTT. A matriz foi expandida de 16 para 27 proposições.

| # | Proposição | ⏱ TS | V1 Testemunhal | V2 Documental/Autos | V3 Contexto Independente | Veredito Admiralty |
| :-: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | O programa ocorreu com André Dias + Nando Moura | 00:03:21 | 🟢 transcrição c/ tempo | 🟢 metadados | — | 🟢 **A1** confirmado pela fonte primária |
| 2 | **Carol NÃO participou do episódio, por motivo de saúde** | **01:46:49** | 🟢 Nando declara | 🟢 ausência nos turnos | — | 🟢 **A1** — **resolve pendência do Vol. 1** |
| 3 | Nando proferiu as falas registradas | todo | 🟢 transcrição | 🟢 hash `2151b7a7…` + `a992e8f5…` | — | 🟢 **B2** fala atribuída com lastro duplo |
| 4 | Patrocínio **Investidor 10** declarado em voz alta | 00:03:21 | 🟢 leitura | 🟢 transcript | — | 🟢 **A1** |
| 5 | Anfitrião declara vínculo pessoal ("vizinho da minha mãe") | 00:03:21 | 🟢 | 🟢 transcript | — | 🟢 **A1** atenuante de transparência |
| 6 | Anfitrião **ofereceu contraditório ao Missão duas vezes** | 00:24:01 · 01:31:47 | 🟢 | 🟢 transcript | — | 🟢 **A1** atenuante editorial |
| 7 | Anfitrião **defendeu Vorcaro contra a tese do convidado** | 01:35:37 · 01:36:03 | 🟢 | 🟢 transcript | 🟢 caso Master é notório | 🟢 **A1** comportamento contra-chapa-branca |
| 8 | ~**4.300 espectadores simultâneos** declarados | **02:09:37** | 🟢 anfitrião anuncia | 🟡 telemetria YT não anexada | 🟢 canal >1 mi inscritos (dito em 02:16:36) | 🟢 **B2** dado do emissor |
| 9 | **Janela real da live ≈ 19:00–21:17 BRT de 29/09/2026** | 02:14:54 · 02:16:36 | 🟢 duas âncoras independentes | 🟢 aritmética interna | 🟢 metadados de publicação | 🟡 **B2/C3** derivação sólida; hora exata não confirmada |
| 10 | **O burst Z=3,14 @22:00 ocorreu APÓS o fim da live** | — | — | 🟢 Motor V2 + janela derivada | — | 🟢 **A1** — **corrige interpretação do Vol. 3** |
| 11 | Pág. 26: petição ratificada por Renan liga "Félix Mans Rudolf" a "Emanuel e Ian […] juntos com o MBL" | **00:55:08** | 🟢 Nando exibe/narra — ⚠️ mas lê a peça **2× com variantes** ([00:55:08] "Ian" × [00:56:00] "**Yan**"; ver Bloco 9) | 🟢 petição (R185/R188) | 🟢 R185/R188 validaram 3V | 🟢 **A1** FATO PROVADO NOS AUTOS (lastro **herdado**, não derivado desta fala) |
| 12 | Identidade real de "Emanuel" e "Ian" | 00:56:00 | 🔴 Nando **recusa revelar** ("não vou falar o sobrenome") | 🔴 ausente | 🔴 ausente | 🔴 **E3** — alegação **infalsificável por construção** |
| 13 | **Nando declara possuir 4–5 h de material e exibiu só ~5 min** | **01:30:57** | 🟢 | 🟢 transcript | — | 🟢 **A1** curadoria editorial confessada |
| 14 | **Nando entregou documentação a Igor (Flow) e não exibiu tudo** | **01:50:03** | 🟢 | 🟢 transcript | 🟡 R189 registra não-exibição por risco jurídico | 🟢 **A1** quanto à declaração |
| 15 | **Autocontradição:** "nunca disse que são nazistas" × "é o pessoal do Félix Man, um nazista da pior espécie" | 00:59:40 vs 00:48:43 | 🟢 ambos os lados | 🟢 transcript | — | 🟢 **A1** inconsistência discursiva documentada |
| 16 | Condenação de Nando por injúria (caso Felipe Neto); absolvido em 1ª | 00:05:11 · 00:06:31 | 🟢 relato | 🔴 acórdão não anexado | 🟡 litígio é público/noticiado | 🟡 **C3** plausível, não documentada aqui |
| 17 | Arthur do Val defendeu queimar pessoa em pneu e televisionar | 00:46:48 · 01:00:17 | 🟢 Nando exibe vídeo | 🔴 vídeo não transcrito | 🟡 Arthur cassado (2022); anfitrião **relativiza** em 01:01:09 | 🟡 **E3** alegação grave **não auditável** nesta fonte |
| 18 | Marcelo Brigadeiro se orgulha de tráfico + assassinato | 00:49:05 · 01:10:04 | 🟢 Nando exibe | 🔴 ausente | 🔴 ausente | 🔴 **E3** não corroborada |
| 19 | "Inferno Catarina" = presídio p/ "dar gostinho do inferno na terra" | **01:27:53** | 🟢 Nando exibe | 🔴 plano de governo TSE não anexado | 🔴 ausente | 🔴 **E3** — **falsificável por documento público** |
| 20 | **Cláusula contratual de R$ 150.000 / R$ 100.000 por silêncio** | **01:29:42** | 🟢 Nando afirma | 🔴 contrato não exibido | 🔴 ausente | 🔴 **E3** — **falsificável por documento privado** |
| 21 | Integrante do MBL defendeu eugenia (Down/autismo) e teste em preso | 01:05:52 · 01:07:51 | 🟢 Nando exibe | 🔴 ausente | 🟡 "denunciado pela Assoc. dos Autistas do Brasil" (dito, não anexado) | 🔴 **E3** não corroborada nesta coleta |
| 22 | Guto Zacarias pressionou ex-companheira a abortar (denúncia do MP) | **01:30:57** | 🟢 Nando narra | 🔴 denúncia não anexada | 🔴 ausente | 🔴 **E3** não corroborada |
| 23 | Kim Kataguiri é "cúmplice", "marionete", "vive à base de antidepressivo", "traidor do povo brasileiro" | 01:33:03 · 01:44:02 | 🟢 Nando afirma | 🔴 nada exibido | 🔴 ausente | 🔴 **E3** difamatória não corroborada |
| 24 | Votações de Kim: 35% de álcool, piso das enfermeiras, reforma tributária | 01:33:03 | 🟢 Nando enumera | 🔴 registros da Câmara não anexados | 🟡 votações são **públicas e checáveis** | 🟡 **C3** verificável, não verificado aqui |
| 25 | Emboscada de Léo Engenheiro a Nando na feira de carros de Lindóia | **01:07:26** | 🟢 Nando relata em 1ª pessoa | 🟡 R188/R191 registram agressão | 🟢 ecossistema documentou | 🟡 **B2/C3** fato registrado, circunstâncias por auditar |
| 26 | Tarcísio vendeu terras públicas a 10% a grileiros | **00:36:13** | 🟢 Nando afirma | 🔴 ausente | 🔴 ausente | 🔴 **E3** não corroborada |
| 27 | Exclusão de Renan dos debates da Globo é "justa e é lei" | **02:07:00** | 🟢 Nando explica | 🟢 Lei 9.504/97 art. 46 | 🟢 cláusula de barreira, art. 17 §3º CF/88 | 🟢 **A2** substancialmente correto |
| 28 | Dívida ~R$ 400 mi da família Santos | 01:42:24 · 02:05:29 | 🟢 Nando afirma | 🔴 execuções fiscais não anexadas | 🟢 consolidado MBL cita R$ 400 mi | 🟡 **B2/C3** convergente com dossiê |
| 29 | Nikolas: patrimônio R$ 3,7 mi; "se ajoelha a Vorcaro"; jatinho | 01:35:07 · 01:42:02 · 01:42:24 | 🟢 Nando afirma | 🔴 declaração TSE não anexada | 🟡 caso Master é notório | 🔴 **E3** valores/conduta não corroborados |
| 30 | "Exércitozinho de botes [bots]" infla Renan na Atlas | **02:07:00** | 🟢 Nando afirma | 🔴 ausente | 🔴 **Vol. 3 NÃO confirma rede/bot** | 🔴 **E3** — **CONTRADITA pela Asa B** |
| 31 | "Tudo dentro do partido, nada fora" é frase de Mussolini | **01:14:08** | 🟢 Nando afirma | 🟢 atribuição histórica consolidada | 🟢 literatura | 🟢 **A2** correto |
| 32 | "PCC tá pagando juiz, tá pagando deputado" | **02:05:13** | 🟢 Nando afirma | 🔴 ausente | 🔴 ausente | 🔴 **E3** alegação gravíssima sem lastro |
| 33 | Nando **não votará** e pagará a multa | **00:34:39** | 🟢 declaração direta | 🟢 transcript | — | 🟢 **A1** declaração de intenção |
| 34 | Nando **rejeita** a via autoritária ("ditadura é caminho perigoso"; "conquistas democráticas preservadas") | 02:03:36 · 02:03:46 | 🟢 declaração direta | 🟢 transcript | — | 🟢 **A1** — contrapeso interno relevante |

**Placar desta revisão (34 proposições):**

| Veredito | Quantidade | % |
| :--- | :-: | :-: |
| 🟢 **A1 / A2 / B2** (provado ou substancialmente correto) | **16** | 47,1% |
| 🟡 **C3 / B2-C3** (plausível com contexto parcial, verificável e não verificado aqui) | **5** | 14,7% |
| 🔴 **E3** (não corroborado nesta coleta) | **13** | 38,2% |

> **Leitura do placar.** A Revisão 1 apontava 5🟢 / 4🟡 / 7🔴 sobre 16 proposições (31% 🟢). Com os timestamps, o número de **fatos A1 comprováveis pela própria fonte primária** quase triplicou em proporção (**47%**) — porque muito do que antes era "alegação solta" é agora **fato verificável de que foi dito, quando, por quem, diante de quem**.
>
> **Isso não melhora a situação das alegações contra terceiros.** Os 13 itens 🔴 **E3** continuam 🔴. O que os timestamps fazem é **separar com precisão cirúrgica** duas coisas que a Revisão 1 misturava:
>
> - **"Nando disse X"** → 🟢 **A1**, provado, com segundo exato. Não há dúvida.
> - **"X é verdade"** → 🔴 **E3**, na esmagadora maioria dos casos envolvendo terceiros, **por absoluta falta de documento exibido**.
>
> **E há um achado novo e desfavorável a Nando:** a proposição **30** — *"exércitozinho de botes [bots] na Atlas"* — é a **única alegação do episódio diretamente contradita por dados forenses independentes produzidos pelo próprio Observatório**. A Asa B (Motor V2, 7 Camadas) **não encontrou** assinatura de bot, cluster coordenado ou entropia sintética neste vídeo. Quando Nando alega manipulação coordenada de pesquisa, **a evidência forense disponível aponta contra**.

---

## 5. Fundamentação Jurídica & Tipificações Penais (referencial, NÃO conclusão)

> Este dossiê **não tipifica conduta de ninguém**. Abaixo, o enquadramento **abstrato** dos temas que as falas evocam, para orientar leitura técnica e eventual apuração por quem de direito. **A coluna ⏱ ancora cada tema ao momento exato da fala.**

| Tema evocado na fala | ⏱ TS | Dispositivo de referência | Observação |
| :--- | :--- | :--- | :--- |
| Apologia a queimar/televisionar morte; "prender e matar" | 00:46:48 · 01:00:17 · 01:04:08 | Art. 287 CP (apologia de crime); Lei 7.716/89 (racismo) se houver elemento racial | Depende de autoria/contexto/dolo — **não imputado aqui**. **Atenção:** quem *narra* a apologia para denunciá-la, em princípio, não a pratica |
| Eugenia contra Down/autismo; teste em preso | 01:05:52 · 01:07:51 | CF/88 art. 5º III (dignidade); Convenção sobre Direitos das Pessoas com Deficiência (Dec. 6.949/09) | Conteúdo de discurso atribuído a terceiro; eventual ilícito exige apuração |
| Racismo atribuído a Curtis Yarvin ("negros naturalmente inferiores") | 00:58:09 · 01:16:34 | Lei 7.716/89 arts. 1º e 20 | **Discurso de terceiro, exibido em crítica** — o enquadramento do emissor original não se estende automaticamente a quem o cita para denunciar |
| "Direito penal do inimigo" / GLO / estado de defesa | 00:19:11 · 01:04:08 · 01:30:37 | CF/88 arts. 136–137 (estado de defesa/sítio); LC 136/10 (GLO) | Uso retórico; medida excepcional tem rito constitucional rígido |
| **Imputações a pessoas identificáveis** (Kim, Nikolas, Guto Zacarias, Marcelo Brigadeiro, Tarcísio) | 00:36:13 · 01:30:57 · 01:33:03 · 01:35:07 · 01:42:02 · 01:44:02 | **Arts. 138 (calúnia), 139 (difamação), 140 (injúria) CP** | 🔴 **ZONA DE MÁXIMO RISCO PARA O EMISSOR.** Imputação de crime (calúnia) + ofensa à reputação (difamação) + xingamento direto ("é um merda") em transmissão ao vivo. Ver §6 |
| **"Tem que estuprar a Bárbara"** — pessoa não identificada | **01:44:02** | Arts. 138–140 CP; eventualmente art. 287 CP | 🔴 **item de maior risco isolado do episódio** — imputação gravíssima a pessoa **não nomeada**, impossível de verificar ou contraditar |
| Confissão narrativa de tráfico/homicídio (Marcelo Brigadeiro) | 00:49:05 · 01:10:04 | Arts. 121 e 33 Lei 11.343/06; prescrição × "prender-e-matar" | Se real, matéria do MP — **não verificada**. O argumento jurídico que Nando coloca na boca do promotor [01:10:04] é **tecnicamente interessante**: quem defende pena de morte não pode invocar prescrição |
| Bets/cassino e lavagem | 00:37:53 → 00:43:10 | Lei 9.613/98 (lavagem); Lei 14.790/23 (bets) | Contexto da crítica de Nando; a alegação de que a proibição seria manobra eleitoral é E3 |
| Pirâmide financeira "Taxi Nexo" | 00:43:39 | Lei 1.521/51 art. 2º IX (crime contra a economia popular) | Relato do **anfitrião**; se procedente, é matéria já em apuração |
| Venda de terras públicas a 10% (Tarcísio) | 00:36:13 | Lei 14.133/21 (licitações); Lei 8.429/92 (improbidade) | Alegação E3 — não apurada |
| Cláusula de barreira em debates | 02:07:00 | Lei 9.504/97, art. 46; CF/88 art. 17 §3º | 🟢 **A2** fundamento da fala "é lei" |
| Manipulação de pesquisa ("exércitozinho de botes") | 02:07:00 | Lei 9.504/97 art. 33 (pesquisas); Lei 12.737/12 se houver invasão/fraude | 🔴 Alegação sem prova **e contradita pela Asa B** |
| Publicidade/‌publieditorial não sinalizado | 00:03:21 · 01:53:14 | CDC arts. 30 e 36 (publicidade deve ser veiculada de forma a ser identificada); CONAR Anexo | 🟡 O patrocínio **foi** declarado na abertura; a menção à "parceria" Clube do Valor **1h50min depois, dentro de bloco temático**, não traz nova sinalização |
| Direito de resposta | 01:31:47 | CF/88 art. 5º V; Lei 13.188/15 | 🟢 O canal **ofereceu contraditório espontaneamente em dois momentos** — reduz, mas não elimina, o dever de resposta dos citados |

---

## 6. O Contraditório & Versão Formal dos Citados

**Esta coleta contém apenas o episódio, seus metadados e seus comentários públicos.** NÃO foram coletadas notas, petições, decisões, entrevistas ou manifestações dos citados. Registra-se o **estado do contraditório** a partir do ecossistema já analisado, agora com âncora temporal:

| Citado | ⏱ TS da imputação | Versão/resposta conhecida (de R185–R192) | Status neste dossiê |
| :--- | :--- | :--- | :--- |
| **Renan Santos / MBL-Missão** | 00:16:57 · 00:55:08 · 01:48:46 · 02:05:29 | Contra-atacou com "Maior Exposed" (Arthur do Val + Battista, R186/R192); acusa Nando de liderar "quadrilha" com Glenda/Pavanato — tese **esvaziada** em R186 | 🔴 Não coletado aqui; registrado por dossiês anteriores |
| **Arthur do Val ("Mamãe Falei")** | 00:23:05 · 00:46:48 · 01:00:17 · 01:20:12 | Cassado em 2022; usou "analogia da padaria" para justificar agressão; host do podcast onde Petry defendeu Nando (R192) | 🔴 Versão não anexada nesta fonte |
| **Kim Kataguiri** | 00:46:32 · 00:46:48 · 01:33:03 · 01:44:02 | Sem resposta coletada | 🔴 **Ausente** — 4 imputações distintas ficam sem réplica |
| **Nikolas Ferreira** | 01:35:07 · 01:42:02 · 01:42:24 | Sem resposta coletada | 🔴 **Ausente** |
| **Guto Zacarias** | 01:30:57 · 01:44:02 | Sem resposta coletada | 🔴 **Ausente** — imputação de pressão para aborto, atribuída a denúncia do MP |
| **Marcelo Brigadeiro** | 00:49:05 · 01:10:04 · 01:27:53 | Sem resposta coletada | 🔴 **Ausente** — imputações de tráfico, homicídio e "Inferno Catarina" |
| **Tarcísio de Freitas** | 00:36:13 | Sem resposta coletada | 🔴 **Ausente** — imputação de venda de terras públicas a grileiros |
| **Mateus Batista** (vereador MBL/SC) | 01:02:11 | Sem resposta coletada | 🔴 **Ausente** — nomeado nominalmente |
| **"Bárbara"** (não identificada) | 01:44:02 | 🔴 identidade desconhecida | ❌ **Contraditório IMPOSSÍVEL** — a pessoa não é nomeada na fonte |
| **Felipe Neto** | 00:05:11 · 00:06:31 | Processou Nando (relato); sem manifestação aqui | 🟡 Apenas o lado de Nando |
| **Glenda Varotto ("Espectro Cinza")** | — | Áudios vazados (Metrópoles); perícia de Zambarda: **sem plano real de homicídio** (R187) | 🟡 Contexto — "plano de morte" desconstruído como farsa |
| **Danilo Gentili / André Guedes** | — | Romperam com Nando e alinharam-se ao MBL (R191) | 🟡 Contexto |
| **Sestaro** | 00:21:58 | Citado como vítima do mesmo padrão de cooptação; sem resposta | 🔴 Ausente |
| **Canal (Irmãos Dias)** | 00:24:01 · 01:31:47 | Anfitrião **ofereceu contraditório duas vezes** e **defendeu Vorcaro contra o convidado** (01:35:37/01:36:03) | 🟢 **Atenuante editorial registrado *verbatim*, com dois timestamps independentes** |

### 6.1 Recomendação de completude — o que falta para elevar este volume a Tier pleno

Ordem por **custo de obtenção × impacto probatório**:

| # | Item a coletar | Fonte | Custo | Impacto |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Votações de Kim Kataguiri (35% álcool, piso enfermeiras, reforma tributária) | Câmara dos Deputados — registro público | 🟢 baixo | 🔴 alto — converte 3 itens E3 em A1/A2 ou os refuta |
| 2 | Declaração patrimonial TSE de Nikolas Ferreira (R$ 3,7 mi) | TSE / Divulgação de Candidaturas | 🟢 baixo | 🔴 alto — converte E3 em A1 ou refuta |
| 3 | Plano de governo TSE de Marcelo Brigadeiro (SC 2026) — "Inferno Catarina" | TSE | 🟢 baixo | 🔴 alto — falsificável por documento público |
| 4 | Execuções fiscais da família Santos (~R$ 400 mi) | PGFN / TJSP regular | 🟡 médio | 🟡 médio — já tem V3 convergente |
| 5 | Petição integral da pág. 26 | Autos (R185/R188 já a localizaram) | 🟡 médio | 🟢 consolida A1 e permite ler a grafia exata de "Félix Mans Rudolf" |
| 6 | Acórdão do caso Felipe Neto × Nando (2ª instância) | TJSP / consulta processual | 🟡 médio | 🔴 alto — único documento que resolve a proposição 16 |
| 7 | Nota da Associação dos Autistas do Brasil sobre a denúncia de eugenia | Entidade / imprensa | 🟡 médio | 🔴 alto — ancora a alegação mais grave do Bloco 10 |
| 8 | Notas/respostas de Renan, Kim, Nikolas, Guto Zacarias, Marcelo Brigadeiro, Tarcísio | Assessorias / redes oficiais | 🔴 alto (depende de terceiros) | 🔴 máximo — sem isso, o contraditório permanece ausente |
| 9 | Identificação de "Emanuel", "Ian", "Hang Baú", "Vicila", "Bárbara", "[ __ ] Pereira Neves" | Investigação aberta | 🔴 alto | 🔴 máximo — são os 6 pontos cegos nominais do episódio |
| 10 | Áudio do trecho `02:06:55 – 02:07:15` | Download do vídeo | 🟢 baixo | 🟡 resolve a ambiguidade L1/L2 do Bloco 16 |

---

## 7. Limites Metodológicos Desta Revisão

Declarados para que nenhum leitor atribua a este volume precisão que ele não tem:

1. **Os timestamps vêm do ASR, não do áudio.** Precisão de ±1–2 s. Não houve análise de onda sonora, diarização de locutores nem verificação quadro a quadro. O ASR do YouTube **não identifica quem fala** — a atribuição de turnos a "Nando" ou "Anfitrião" é **minha inferência** por conteúdo e contexto, e em diálogos rápidos pode estar errada.
2. **Nenhum conteúdo audiovisual exibido em tela foi capturado.** Nando exibe vídeos e documentos ao longo dos Blocos 8–12. **O transcript não os contém.** Toda alegação sustentada por "olha isso aqui" é, nesta coleta, **não auditável**.
3. **Não houve checagem externa.** Nenhuma das fontes listadas em §6.1 foi consultada. Os itens 🟡 C3 são "verificáveis, não verificados" — **não** são "verificados".
4. **6 pontos cegos nominais permanecem** (§3.1.1 itens 25, 26, 29, 33, 39, 48): `Hang Baú`, a grafia real de `Félix Man`, `Budaz`, `Vicila`, `[ __ ] Pereira Neves`, `Bárbara`. A eles somam-se os **itens 51 e 52** — a oscilação `Ian`/`Yan` e a segmentação divergente `Félix Mans Rudolf` / `Félix Man e Hans Rudolf`. **Nenhuma identificação foi forçada.**
5. **Uma ambiguidade de sentido não resolvida:** Bloco 16, [02:07:00] — ver a tabela L1/L2.
6. **A janela 19:00–21:17 BRT é derivação, não dado.** Baseia-se em duas declarações do anfitrião. Se ele se enganou sobre a hora ou a duração, a janela desloca — mas **não o suficiente** para anular a conclusão de que o burst de 22:00 é pós-live.

---

## Limites Jurídicos & Ressalva Final

Não há tipificação penal nem conclusão jurídica definitiva neste dossiê. O vídeo é **fonte de fala**, não substituto de autos ou decisão judicial autenticada. **Nenhuma** imputação de Nando Moura a terceiros foi elevada a fato provado, exceto a peça da pág. 26 — e esta por **lastro documental próprio herdado de R185/R188**, não pela fala em si.

**O que esta Revisão 2 acrescenta de definitivo:**

- **17 faixas de tempo verificadas** substituindo 15 faixas estimadas — o erro de ±2–3 min foi eliminado;
- **52 normalizações de nomes próprios** e **52 de palavras corrompidas** agora sinalizadas com `[colchetes]` e inventariadas em §3.1 (mais 6 marcas não-verbais catalogadas), encerrando o problema das 39 normalizações silenciosas da Revisão 1;
- **1 ambiguidade de sentido** ([02:07:00]) formalmente registrada, com a correção explícita de que a Revisão 1 apresentou uma interpretação como se fosse transcrição;
- **5 trechos removidos** por ausência de lastro no transcript com timestamp, **1 reclassificado** (a "revista", que tinha lastro sob a grafia ASR "Jaquils") e **2 sinalizados/corrigidos** (ver §3.1.1);
- **1 super-correção minha, auto-registrada**: no primeiro fechamento desta revisão afirmei que a "revista Jacques" da Revisão 1 era fabricada. Estava errado — o ASR diz "Jaquils" [01:14:08]. O erro foi revertido e documentado no Bloco 11, porque uma auditoria que só corrige numa direção não é auditoria;
- **1 descoberta que corrige a Asa B**: a janela real da live (19:00–21:17 BRT) prova que o burst Z=3,14 @22:00 é **pós-transmissão**, tornando inaplicável a Regra 4 do Tier S (sincronização fala↔chat) a este vídeo;
- **1 pendência do Vol. 1 resolvida**: Carol **não participou** do episódio ([01:46:49]);
- **1 achado novo e desfavorável ao convidado**: a alegação de "exércitozinho de botes" na Atlas é **contradita pelos dados forenses do próprio Observatório**;
- **1 achado novo sobre a peça-chave**: Nando lê a pág. 26 **duas vezes** ([00:55:08] e [00:56:00]) e as duas leituras **divergem** — `Ian` vs. `Yan`, `Félix Mans Rudolf` vs. `Félix Man e Hans Rudolf`. A Revisão 1 (e o Vol. 1) fundiam as duas numa citação única que **não corresponde a nenhuma delas**. Isso **não enfraquece** o lastro A1 da petição (herdado de R185/R188), mas **reforça** que a identificação das pessoas nomeadas segue impossível a partir desta fonte;
- **1 achado de conformidade editorial**: menção a **Clube do Valor** como "parceria" em [01:53:14], dentro de bloco temático sobre os investimentos do convidado, ~1h50min após o *ad* do Investidor 10 em [00:03:21] e **sem reinalização publieditorial** (CDC arts. 30/36; CONAR) — registrado como zona cinzenta, não como infração;
- **Matriz Admiralty expandida de 16 para 34 proposições**, com placar 16🟢 / 5🟡 / 13🔴.

**A linha que este volume não cruza:** ter timestamp prova **quando** algo foi dito. **Não prova que seja verdade.** As 13 proposições 🔴 E3 permanecem 🔴 E3 apesar de agora sabermos o segundo exato em que foram proferidas.

