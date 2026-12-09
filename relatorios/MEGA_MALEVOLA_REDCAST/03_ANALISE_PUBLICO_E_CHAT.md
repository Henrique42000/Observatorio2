# VOLUME 03 — ANÁLISE DE PÚBLICO, LIVE CHAT & PROTOCOLO FORENSE EM 7 CAMADAS

> **Código:** `MEGA-MR-2026-03` | **Data de consolidação:** 08/12/2026 | **Regras:** `AGENTS.md` §1 (7 Camadas) + §8 (R1–R7, §11 obrigatória)  
> **Corpus:** **24.089 comentários permanentes** (**98,0%** de 24.584) + **1.840 msgs de live chat replay** (**2 Superchats**) + **35/35 `.pt.vtt` sincronizados**  
> **Comentários literais publicados na §11:** **126** (mínimo R1: 25)  
> **Status:** 🟢 **COMPLETO, SINCRONIZADO (ASA A + ASA B) E AUDITÁVEL**

---

## §1. Camada 1 — Telemetria Temporal, Burst Detection (Z-Score > 3,0) & Sincronização com Fala

Nos **comentários permanentes** coletados após a publicação, o YouTube expõe apenas *timestamps relativos* (`"há X dias"`, `"há 2 semanas"` — resolução mediana ≥ 86.400s), o que impede cientificamente o cálculo de rajadas por minuto sobre comentários permanentes (`cadencia_valida: false` nos JSONs individuais).

Entretanto, **6 transmissões mantinham o Live Chat Replay ativo**, permitindo aplicar **Burst Detection genuíno em janelas de 1 minuto** (`video_offset_ms`) sobre **1.840 mensagens em tempo real**, agora integralmente sincronizadas com a transcrição literal (`.pt.vtt`):

| Vídeo | Canal | Msgs Chat | Autores | Minutos | Média/min | Desvio (σ) | Picos Z > 3,0 | Maior Pico (Offset HH:MM · Z) | Superchats |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| `p-uxM4gDqSk` | RedCast | **864** | 177 | 140 | 6,17 | 3,74 | **2** | `00:03` (24 msgs · **Z=4,77**) | 2 |
| `oz4uhomQdqo` | Cortes RedCast [OFICIAL] | **53** | 16 | 13 | 4,08 | 1,82 | **0** | Nenhum | 0 |
| `glJ5X4ZkzAo` | Jennifer Prioli | **408** | 76 | 64 | 6,38 | 3,94 | **1** | `01:01` (19 msgs · **Z=3,21**) | 0 |
| `HLzdOiQ_ztc` | Jennifer Prioli | **62** | 25 | 29 | 2,14 | 3,21 | **1** | `00:00` (18 msgs · **Z=4,94**) | 0 |
| `6CCI571-ljM` | Don't Lie to Me | **399** | 65 | 137 | 2,91 | 1,70 | **1** | `02:11` (9 msgs · **Z=3,59**) | 0 |
| `NycV7du3p5Y` | Gabriel Pacheco - Advog… | **54** | 19 | 38 | 1,42 | 0,67 | **0** | Nenhum | 0 |

### Detalhamento e Sincronização Cruzada Fala ↔ Chat dos 5 Picos Anômalos (Z > 3,0)

#### • `p-uxM4gDqSk` (RedCast) — Minuto `00:03` (`00:03:00–00:03:59`) · **24 msgs/min** (**Z = 4,77**, média = 6,17)
- `@taismoraesc`: "sem som"
- `@Amandalima-l7s`: "estamos ao vivo kkkkk"
- `@PFioti`: "Ta sem som!!!"
- `@weyde33`: "oque teremos pra hj:face-purple-wide-eyes:?"
- **Sincronização com a fala (`.pt.vtt` `00:03:08–00:03:20`):** Abertura efetiva do áudio com Adrilles Jorge relatando o episódio: *"Estamos aqui com Adrilles. >> Jorge. >> Tô mal, dormi mal. A amiga de vocês lá, a travessa psicopata falou que... >> Vai começar. Toma, Adrilles."*

#### • `p-uxM4gDqSk` (RedCast) — Minuto `02:03` (`02:03:00–02:03:59`) · **20 msgs/min** (**Z = 3,70**, média = 6,17)
- `@limapereira9892`: "inveja"
- `@cleitinsgs`: "kkkkkkkkkk"
- `@luis.takatsu`: "caracaaaaaaaaaaaaa F"
- `@Ixyzdb`: ":face-blue-smiling::face-blue-smiling::face-blue-smiling::face-blue-smiling:"
- **Sincronização com a fala (`.pt.vtt` `02:02:45–02:03:09`):** Troca de acusações pessoais no estúdio imediatamente após comentário sobre vídeo de agressão (*"vídeo apanhando como se fosse uma coisa engraçada..."*), escalando para: *">> Porque você fica dando em cima da Eduarda com ela namorando. >> Você é um tarado. É isso que você é."*

#### • `glJ5X4ZkzAo` (Jennifer Prioli) — Minuto `01:01` (`01:01:00–01:01:59`) · **19 msgs/min** (**Z = 3,21**, média = 6,38)
- `@erikvinicius2872`: "eitaa"
- `@aLiliCarabina`: "gurl"
- `@giovannaborelli`: "AIN"
- `@KawanySilva-ni8ht`: "A vida me fez aplaudir a Malévola"
- **Sincronização com a fala (`.pt.vtt` `01:01:06–01:01:23`):** Momento exato do replay narrado do arremesso: *"Gente, tinha alguém na frente. Ela jogou numa forma de parábola para não acertar o outro e acertar apenas o alvo dela. >> Gente, repara o headshot."*

#### • `HLzdOiQ_ztc` (Jennifer Prioli) — Minuto `00:00` (`00:00:00–00:00:59`) · **18 msgs/min** (**Z = 4,94**, média = 2,14)
- `@Pod_Rosa`: "Hoje? Estava demorando"
- `@Pod_Rosa`: "Vou aguardar, espero a diva para eu copiar a opiniao"
- `@a.alanisr`: "q horas mds"
- `@Fabio__666-9`: "Cheguei"
- **Sincronização com a fala (`.pt.vtt` `00:00:12–00:00:35`):** Abertura da live e chegada da apresentadora recebendo o chat de estreia: *"Uma boa noite... daqui a pouco temos ainda assuntos a tratar. >> YouTube, ó quem tá aqui..."* (comportamento típico de pico orgânico de entrada).

#### • `6CCI571-ljM` (Don't Lie to Me) — Minuto `02:11` (`02:11:00–02:11:59`) · **9 msgs/min** (**Z = 3,59**, média = 2,91)
- `@liv1815`: "Apareça Jonas:face-blue-smiling:"
- `@mariana.rubira`: "To na academia e te assistindo"
- `@naianaribeiro4060`: "ela não tem conteúdo perde no diálogo vai pra via de fato"
- `@fabiefabicunha`: "Lavou as mãos?"
- **Sincronização com a fala (`.pt.vtt` `02:10:45–02:11:15`):** Ricardo Ventura pede metas de likes/Live Pix (*"360 likes, dá para chegar em 400... Karina Cookerman"*) e lê participações sobre o tema da live.

---

## §2. Camada 2 — Entropia de Shannon Multinível & Herdan's C (Regra R4)

Aplicando estritamente a **Regra R4** (*reação afetiva — emojis, `<3`, risadas `kkk/rsrs/haha` — NÃO é classificada como bot/sintético*) sobre todos os **24.089 comentários**:

| Métrica Global Ponderada (35 vídeos) | Valor | Faixa de Referência (`AGENTS.md`) | Interpretação |
| :--- | :---: | :---: | :--- |
| **Entropia de Shannon — Caractere ($H_{char}$)** | **3,764** | Orgânico `> 3,2` · Sintético `< 2,2` | **Discurso humano amplamente orgânico** |
| **Entropia de Shannon — Palavra ($H_{palavra}$)** | **3,238** | — | Alta riqueza lexical média |
| **Herdan's C (TTR escalonado)** | **0,978** | `0,0–1,0` | Baixa redundância intratexto |
| **Mensagens orgânicas ($H_{char} > 3,2$)** | **20.576** (85,4%) | — | Maioria esmagadora |
| **Reações afetivas isoladas (R4)** | **314** (1,3%) | Excluídas de acusação de bot | Emojis, risadas e interjeições puras |
| **Baixa entropia linguística ($H_{char} < 2,2$)** | **473** (2,0%) | Alerta se `> 5%` | Volume residual, abaixo de limiar de botnet |

---

## §3. Camada 3 — Near-Duplicates (MinHash 128 perm. + LSH, $J \ge 0,75$) & Propagação Cross-Video (32 casos)

Após o complemento de `+735` comentários, o detector cross-vídeo identificou **32 scripts/frases propagadas** entre vídeos distintos: **12 multi-autor** (todos memes e citações curtas) e **20 de auto-repetição** pelo mesmo autor.

### 3.1 Scripts Multi-Autor Propagados Entre Vídeos Distintos (12 casos)

| # | Autores Distintos | Vídeos | Ocorrências | IDs dos Vídeos | Texto Literal | Leitura Forense |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **4** | 4 | 4 | `8CvzVNSNmV8`, `Hube2y-4k1M`, `7B2vRu406-U`, `1fytcJJ9Xs8` | Tentativa de assassinato kkkkkkk | Meme / expressão viral orgânica (não script de gabinete) |
| 2 | **4** | 2 | 4 | `8CvzVNSNmV8`, `7B2vRu406-U` | Tentativa de assassinato. Kkk | Meme / expressão viral orgânica (não script de gabinete) |
| 3 | **4** | 2 | 4 | `Hube2y-4k1M`, `tqcLu2rKCo4` | "não confunda a reação do oprimido com a violência do opressor" | Meme / expressão viral orgânica (não script de gabinete) |
| 4 | **2** | 2 | 2 | `8CvzVNSNmV8`, `mXpcbqTUNQY` | TENTATIVA DE ASSASSINATO KKKKKKKKKK | Meme / expressão viral orgânica (não script de gabinete) |
| 5 | **2** | 2 | 2 | `8CvzVNSNmV8`, `mXpcbqTUNQY` | Nunca imaginei ficar do lado da malévola🤡 🤡 | Meme / expressão viral orgânica (não script de gabinete) |
| 6 | **2** | 2 | 2 | `998HLbPIcxE`, `tqcLu2rKCo4` | Malévola vingou o Nando Moura. | Meme / expressão viral orgânica (não script de gabinete) |
| 7 | **2** | 2 | 2 | `998HLbPIcxE`, `mXpcbqTUNQY` | tentativa de assassinato kkkkkkkkkkkkkkkkkk | Meme / expressão viral orgânica (não script de gabinete) |
| 8 | **2** | 2 | 2 | `GcKITLwU1Pk`, `1fytcJJ9Xs8` | Entre esses dois eu torço pela briga. | Meme / expressão viral orgânica (não script de gabinete) |
| 9 | **2** | 2 | 2 | `Hube2y-4k1M`, `7B2vRu406-U` | “Tentativa de assassinato” foi foda 😂😂😂😂😂😂😂 | Meme / expressão viral orgânica (não script de gabinete) |
| 10 | **2** | 2 | 2 | `Hube2y-4k1M`, `mXpcbqTUNQY` | Objetivo: criticar a malévola ⏎ Obstáculo: A malévola 😂 | Meme / expressão viral orgânica (não script de gabinete) |
| 11 | **2** | 2 | 2 | `Hube2y-4k1M`, `7B2vRu406-U` | tentativa de assassinato kkkkkkkkkkkkkkkkkkkkk | Meme / expressão viral orgânica (não script de gabinete) |
| 12 | **2** | 2 | 2 | `Hube2y-4k1M`, `tqcLu2rKCo4` | ​ @ArinOliveira violência não é a resposta, é a pergunta e a resposta é SIM | Meme / expressão viral orgânica (não script de gabinete) |

### 3.2 Auto-Repetição (Copy-Paste do Mesmo Autor em Vídeos Diferentes — 20 casos)

| # | Autor | Vídeos | Ocorrências | IDs dos Vídeos | Texto Literal Replicado |
| :---: | :--- | :---: | :---: | :--- | :--- |
| 1 | `@priscilaoliveira9635` | **7** | 7 | `AvVuOqtYUHo`, `8CvzVNSNmV8`, `oz4uhomQdqo`, `Hube2y-4k1M`, `mXpcbqTUNQY`, `Ro4nnNqespE`, `tqcLu2rKCo4` | Eu Indo em todos os videos deixando meu engajamento para que o ministerio da cura chegue em todas as pess… |
| 2 | `@CR15T0F3R` | **4** | 4 | `8CvzVNSNmV8`, `LL06xePN5k0`, `mXpcbqTUNQY`, `1fytcJJ9Xs8` | Travesti não é bagunça literalmente kkkkkkkkkkkkkkk |
| 3 | `@totydely-br5014` | **4** | 4 | `998HLbPIcxE`, `Hube2y-4k1M`, `mXpcbqTUNQY`, `HLzdOiQ_ztc` | MALEVOLA FOI GRANDONA E PRECISA, 👏👏👏👏👏👏❤ESSE TRANSFOBICO IMBECIL MERECEU ISTO E MUITO MAIS, MEXEU C… |
| 4 | `@marcomoraesofc` | **3** | 3 | `WfZRl_BMIl0`, `AvVuOqtYUHo`, `8CvzVNSNmV8` | Malévola, apresentar sua prisão como se tivesse acontecido simplesmente por você ser trans é uma evidente… |
| 5 | `@SandroSuzoRobert` | **3** | 3 | `998HLbPIcxE`, `7B2vRu406-U`, `1fytcJJ9Xs8` | Malévola tem que ser presa. Não pode continuar convivendo em sociedade, comportamentos violentos, pratica… |
| 6 | `@momentoeurekaeura` | **2** | 3 | `8CvzVNSNmV8`, `LL06xePN5k0` | TODO CASTIGO PRO ENGELÉIA LEO É POUCO 😂 |
| 7 | `@BrunoHenrique-hp6lo` | **2** | 2 | `WfZRl_BMIl0`, `AvVuOqtYUHo` | Isso ai que representa as mulheres ? é serio mesmo |
| 8 | `@lis_adm9321` | **2** | 2 | `AvVuOqtYUHo`, `Ro4nnNqespE` | Chegamos onde chegamos graças a mulheres transexuais como ela, que lutaram, gritaram e enfrentaram uma so… |
| 9 | `@Beautyandlove666` | **2** | 2 | `AvVuOqtYUHo`, `Ro4nnNqespE` | A idade mínima para participar desse quadro deveria ser 20 ou 21 anos. |
| 10 | `@Flavia75235` | **2** | 2 | `8CvzVNSNmV8`, `HLzdOiQ_ztc` | EU ESTOU DO LADO DA MALEVOLA 😂😂😂😂❤❤❤❤ |
| 11 | `@mdyoly6360` | **2** | 2 | `8CvzVNSNmV8`, `Hube2y-4k1M` | 👉🏻🤨🙏🏻ZOOSADISMO TEM QUE SER CRIME!!! TORTURAR NÃO É ENTRETENIMENTO! ISSO PRECISA ACABAR! ⏎ Gente vam… |
| 12 | `@ASG-d5u` | **2** | 2 | `998HLbPIcxE`, `1fytcJJ9Xs8` | Engenheiro Leo FORA DO MBL!! ⏎ ⏎ Critiquei o Engenheiro Leo quando atacou o Nando Moura. MBL não pode def… |
| 13 | `@bortokoo` | **2** | 2 | `998HLbPIcxE`, `7B2vRu406-U` | 23;59 ⏎ "Você é homem biológico" "Ele tentou me agredir" ⏎ ⏎ 00;00 ⏎ "Você é uma criminosa" "Você é bandi… |
| 14 | `@leonardocorretor3019` | **2** | 2 | `998HLbPIcxE`, `7B2vRu406-U` | O engenheiro Leo foi agressivo e violento primeiro, mereceu o megafone na testa, bem feito! |
| 15 | `@AmandaOliveirakl` | **2** | 2 | `Hube2y-4k1M`, `mXpcbqTUNQY` | Eu não gosto de violência, mas existem casos em que ela é necessária. Não existe mais desculpa para ser r… |
| 16 | `@MarianaRodrigues85` | **2** | 2 | `Hube2y-4k1M`, `mXpcbqTUNQY` | "Nós somos fortes iguais" ⏎ * Bonk* ⏎ 🎵now the world don't move, to the beat of just one drum🎵 |
| 17 | `@rodrigocardosol` | **2** | 2 | `Hube2y-4k1M`, `mXpcbqTUNQY` | Isso é genuinamente algo que não sei como pensar… ⏎ Existe debate com pessoas já declaradamente opostas a… |
| 18 | `@JeffWeynne` | **2** | 2 | `7B2vRu406-U`, `1fytcJJ9Xs8` | Tentativa de assassinato com um megafone 😂 |
| 19 | `@kamoreno1952` | **2** | 2 | `7B2vRu406-U`, `EOmOsbkSYAw` | Supostamente, ele é um homossexual opressor encubado que tem atitude de muita inveja e raiva de mulher tr… |
| 20 | `@mbrg8555` | **2** | 2 | `HLzdOiQ_ztc`, `ZuJYd46JjbI` | personalidade do ano: ⏎ malévola alves |

> **Nota Pericial:** O caso de maior alcance de copy-paste no cluster inteiro segue sendo **`@priscilaoliveira9635`**, que replicou a mesma frase religiosa/engajamento em **7 vídeos de 4 eixos distintos**. Com a entrada de `LL06xePN5k0` e dos top-ups, `@CR15T0F3R` e `@totydely-br5014` subiram para **4 vídeos cada**, confirmando **militância individual hiperativa**, não rede multi-conta coordenada.

---

## §4. Camada 4 — Profiling de Autores Cross-Video (887 contas)

Dos **16.606 autores únicos** consolidados no cluster:
- **15.719** (94,7%) comentaram em **apenas 1 vídeo** (audiência dispersa/orgânica).
- **887** (5,3%) comentaram em **2 ou mais vídeos**.
- **114** comentaram em **3 ou mais vídeos** e **7** em **5 ou mais vídeos**.
- **670** (4,0%) atuaram em **2 ou mais eixos ideológicos distintos**.

### Top 25 Autores Multi-Vídeo do Cluster

| # | Handle | Vídeos | Eixos | Total Cmts | Likes | Watchlist? | Vídeos Comentados | Amostra Literal |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| 1 | `@priscilaoliveira9635` | **7** | 4 | 8 | 68 | Não | `AvVuOqtYUHo`, `8CvzVNSNmV8`, `oz4uhomQdqo`, `Hube2y-4k1M`, `mXpcbqTUNQY`, `Ro4nnNqespE`, `tqcLu2rKCo4` | Eu Indo em todos os videos deixando meu engajamento para que o ministerio da cura chegue e… |
| 2 | `@josue111` | **5** | 2 | 14 | 24 | ⚠️ **Sim (23)** | `WfZRl_BMIl0`, `GcKITLwU1Pk`, `0wDomFw3IBU`, `kMBW0GNq6Ks`, `1fytcJJ9Xs8` | SE DAQUI 1000 ANOS ACHAREM O ESQUELETO DA MALUQUEVOLA E UM LEGISTA FALAR QUE A MALUQUEVOLA… |
| 3 | `@JoãoBrito-i8c` | **5** | 4 | 12 | 93 | Não | `WfZRl_BMIl0`, `AvVuOqtYUHo`, `mXpcbqTUNQY`, `Ro4nnNqespE`, `HLzdOiQ_ztc` | Meus Deus essa primeira yag é insuportável |
| 4 | `@SlkBiel11` | **5** | 4 | 11 | 51 | Não | `WfZRl_BMIl0`, `998HLbPIcxE`, `GcKITLwU1Pk`, `MSyI-XWEyTI`, `M36w-rG8d2Q` | Da muita agonia a Maria mexendo no celular ao invés de prestar a atenção, parece que não t… |
| 5 | `@Madruga1601` | **5** | 3 | 8 | 18 | Não | `uPgY1wl8TUM`, `_IKkXZCghZM`, `0wDomFw3IBU`, `oz4uhomQdqo`, `H2gQ63iyJw4` | A culpa do Engenheiro apanhar e do Pavanatto e Nikolas. Pelo amor de Deus. |
| 6 | `@totydely-br5014` | **5** | 2 | 7 | 2 | Não | `8CvzVNSNmV8`, `998HLbPIcxE`, `Hube2y-4k1M`, `mXpcbqTUNQY`, `HLzdOiQ_ztc` | ESSE TRANSFOBICO IMBECIL SÓ QUERIA BISCOIT, RECEBEU KKKKKKK, MERECEU ISTO E MUITO MAIS, ME… |
| 7 | `@natalyviana6954` | **5** | 2 | 6 | 11 | Não | `Hube2y-4k1M`, `mXpcbqTUNQY`, `Ro4nnNqespE`, `glJ5X4ZkzAo`, `HLzdOiQ_ztc` | ​ @elysiiaaaa Agora um sonho ⏎ Malévola e Fabão no joguei |
| 8 | `@lis_adm9321` | **4** | 4 | 57 | 2.787 | Não | `WfZRl_BMIl0`, `AvVuOqtYUHo`, `Ro4nnNqespE`, `1fytcJJ9Xs8` | Se isso foi ao ar, imagina só o que ficou de fora KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK |
| 9 | `@EduardoSilvaHP` | **4** | 3 | 22 | 34 | Não | `WfZRl_BMIl0`, `8CvzVNSNmV8`, `998HLbPIcxE`, `glJ5X4ZkzAo` | É muito fácil falar isso escondidinho atrás de um perfil falso… quero ver falar isso na ca… |
| 10 | `@maiconbraga-j8l` | **4** | 3 | 14 | 1 | Não | `WfZRl_BMIl0`, `CKDQItjxT2Y`, `Ro4nnNqespE`, `HLzdOiQ_ztc` | É um cosplay do eng. Leo, amg. |
| 11 | `@marcelojusto1981` | **4** | 3 | 12 | 18 | Não | `WfZRl_BMIl0`, `998HLbPIcxE`, `GcKITLwU1Pk`, `kGu9MzOIQjs` | Mulher, desculpa minha fraqueza... Se fosse qualquer outra trans, eu bateria no Eng Leo ju… |
| 12 | `@DamarisCustodioo` | **4** | 3 | 11 | 14 | Não | `WfZRl_BMIl0`, `8CvzVNSNmV8`, `Hube2y-4k1M`, `1fytcJJ9Xs8` | 42:09 O cara vigiando a mesa |
| 13 | `@julianabizerra8047` | **4** | 3 | 11 | 1 | Não | `8CvzVNSNmV8`, `7B2vRu406-U`, `1fytcJJ9Xs8`, `HLzdOiQ_ztc` | Rapaz, eu fui hater de Malévola, mas agora sou o quê? Fã kkkkkkk amei |
| 14 | `@anamolinari45` | **4** | 2 | 8 | 151 | Não | `GcKITLwU1Pk`, `0wDomFw3IBU`, `1fytcJJ9Xs8`, `EOmOsbkSYAw` | A pessoa que sai de casa pra ‘debater’ com um ser desse já morreu por dentro 🤐🤐🤐🤐🤐🤐�… |
| 15 | `@juliananascimentoprofa` | **4** | 2 | 6 | 17 | Não | `Hube2y-4k1M`, `mXpcbqTUNQY`, `Ro4nnNqespE`, `glJ5X4ZkzAo` | Carelli chorando pelas decisões que tomou |
| 16 | `@macastro96` | **4** | 2 | 6 | 5 | Não | `WfZRl_BMIl0`, `Hube2y-4k1M`, `Ro4nnNqespE`, `glJ5X4ZkzAo` | Nossa esse caso é foda vlh |
| 17 | `@detrasdemari` | **4** | 3 | 6 | 1 | Não | `WfZRl_BMIl0`, `8CvzVNSNmV8`, `mXpcbqTUNQY`, `HLzdOiQ_ztc` | porque ele fala supostamente se ele estava la?? se fosse verdade ele afirmaria.😅 |
| 18 | `@MaiaraMuniz-q5b` | **4** | 2 | 6 | 0 | Não | `998HLbPIcxE`, `Hube2y-4k1M`, `mXpcbqTUNQY`, `tqcLu2rKCo4` | Foi só levar na testa que lembrou dos pronomes corretos |
| 19 | `@thomaslima-b9b` | **4** | 3 | 5 | 57 | Não | `WfZRl_BMIl0`, `1fytcJJ9Xs8`, `EOmOsbkSYAw`, `JiM9rhFW990` | e o carma né. um dia desse estava sendo valentão, deu tapa no nando, bateu e levou né. ele… |
| 20 | `@BrunaAbbondanza` | **4** | 2 | 5 | 18 | Não | `WfZRl_BMIl0`, `Hube2y-4k1M`, `Ro4nnNqespE`, `glJ5X4ZkzAo` | Nossa, eu odiei esse cara, olha o jeito que ele olha pra ela tentando intimidar, nojento |
| 21 | `@Guarchaper` | **4** | 2 | 5 | 3 | Não | `998HLbPIcxE`, `Hube2y-4k1M`, `mXpcbqTUNQY`, `Ro4nnNqespE` | Dos mesmos criadores de ⏎ Datena, não! 🪑 tooinght ⏎ veio aí: ⏎ Malévola, não! 📢 poingh |
| 22 | `@o_mateuscampos` | **4** | 2 | 5 | 2 | Não | `7B2vRu406-U`, `1fytcJJ9Xs8`, `ZuJYd46JjbI`, `MSyI-XWEyTI` | @crescebrasil7111 Esse aí não foi criado pelo Nando; dá pra perceber isso porque não é um … |
| 23 | `@Artemis_L1n` | **4** | 3 | 4 | 20 | Não | `8CvzVNSNmV8`, `Hube2y-4k1M`, `mXpcbqTUNQY`, `MSyI-XWEyTI` | A vdd é que a maioria dessas pessoas só queriam ser transfóbicas de um modo passivo agress… |
| 24 | `@pensandoaaltura` | **4** | 2 | 4 | 15 | Não | `WfZRl_BMIl0`, `8CvzVNSNmV8`, `Hube2y-4k1M`, `glJ5X4ZkzAo` | 😂😂😂😂😂😂😂😂😂😂né?! |
| 25 | `@leonardocorretor3019` | **4** | 4 | 4 | 9 | Não | `WfZRl_BMIl0`, `8CvzVNSNmV8`, `998HLbPIcxE`, `7B2vRu406-U` | Malévola fez reparação histórica! Chega de explicar as coisas na maciota: porrada na cara … |

---

## §5. Cruzamento com a Watchlist ICD-203 (71 contas detectadas)

Cruzamento direto por `author_id` / `@handle` contra `dados/base_contas_inorganicas_bots.json` (1.325 contas previamente monitoradas pelo Observatório em outros eventos políticos de 2025–2026).

### Top 30 Contas Watchlist Ativas no Cluster (ordenadas por IMC Score)

| # | Handle | IMC Score | Vídeos no Cluster | Total Cmts | Likes | IDs dos Vídeos | Amostra Literal |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| 1 | `@pobrededireita14` | **100** | 1 | 3 | 0 | `WfZRl_BMIl0` | Essa porra queria passar q o Léo foi transfobico até colocou textinho essa porra de redcas… |
| 2 | `@gabrielangelo.z` | **97** | 1 | 1 | 0 | `WfZRl_BMIl0` | O formato desse programa é uma merda |
| 3 | `@alysson7231` | **84** | 1 | 1 | 1 | `GcKITLwU1Pk` | 😂😂😂😂😂Achei foi pouco pro Leo, tem que se f0der mais ⏎ Ri muito, sorri de verdade, gar… |
| 4 | `@fa.de.crystal.beastx` | **83** | 1 | 1 | 0 | `1fytcJJ9Xs8` | Agora ele chama polícia kkkkkk |
| 5 | `@pedrolima8499` | **79** | 1 | 1 | 0 | `1fytcJJ9Xs8` | 2 pessoas cancerígenas pra sociedade. ⏎ O Engeléia vai ser expulso do MBL,já que agora ele… |
| 6 | `@Nagi-g6e2h` | **75** | 1 | 2 | 0 | `GcKITLwU1Pk` | 1- O Richard deu projeção à vcs e não o contrário. É cada uma 😂😂😂 ⏎ 2- Se tinha polícia… |
| 7 | `@plaguet` | **75** | 1 | 43 | 29 | `kMBW0GNq6Ks` | @Rafael_Yamim Eng eugen quem icitou isso: "Agora é tapa na cara, depois é prendeu ma.." - … |
| 8 | `@johnbr2446` | **73** | 2 | 3 | 7 | `GcKITLwU1Pk`, `1fytcJJ9Xs8` | Sai da gado de batalha |
| 9 | `@jpbrilhante5373` | **72** | 3 | 6 | 5 | `WfZRl_BMIl0`, `GcKITLwU1Pk`, `MSyI-XWEyTI` | Assistido, curtido, comentado e hypado, Rods. ❤ ⏎ ⏎ Porra, 22 anos. Muito nova. As pessoas… |
| 10 | `@inceptionize1` | **72** | 2 | 3 | 13 | `998HLbPIcxE`, `1fytcJJ9Xs8` | Primeiro é tapa na cara, depois é... ⏎ ⏎ iiihh, deu ruim 😂😂😂😂 |
| 11 | `@strongf5` | **72** | 1 | 1 | 0 | `WfZRl_BMIl0` | Se Brasil é o que mais mat@ Trans imagina Países islâmicos hein ? ah espere !..........ele… |
| 12 | `@Jonas.G.A` | **70** | 3 | 5 | 606 | `WfZRl_BMIl0`, `oz4uhomQdqo`, `Ro4nnNqespE` | Malévola inocentada. ✅ ⏎ Os caras fizeram ela parecer uma pessoa extremamente sensata, e o… |
| 13 | `@paulo.dos.santos073` | **70** | 1 | 2 | 5 | `WfZRl_BMIl0` | 33:17 Percebam que em momento NENHUM ele nega que tenha cometido crime kkkkkkkkkkkkkkk |
| 14 | `@popefrancis16` | **70** | 1 | 1 | 1 | `WfZRl_BMIl0` | Kkkkkkkk Gabriel Piauy arregou! 😅 |
| 15 | `@gustavoenrique3377` | **70** | 1 | 1 | 0 | `WfZRl_BMIl0` | KKKKKK VCS SAO MUITO LOUCO, ADORAM ESSA HISTERIA |
| 16 | `@jose_erik` | **70** | 1 | 3 | 4.204 | `WfZRl_BMIl0` | Quem poderia imaginar com uma pancada acertaria os pronomes dela ⏎ ⏎ Como a educação é lib… |
| 17 | `@O_Rei` | **70** | 1 | 3 | 4 | `uPgY1wl8TUM` | @marluciarodriques465 Ele*. |
| 18 | `@misaemaria` | **70** | 1 | 4 | 5 | `M36w-rG8d2Q` | O que tem a ver dente separado com racismo? A gente falou isso e não tem a ver o cu com as… |
| 19 | `@l.b.9505` | **70** | 1 | 1 | 0 | `-gb6Y5ix18c` | Infelizmente, boa intenção não basta. Eng. Leo tem que se adaptar e mudar a forma do traba… |
| 20 | `@zeno1172` | **68** | 1 | 1 | 1 | `H2gQ63iyJw4` | ​ @joaosnoww KKKKKKKKKKK para gadão, nem vc acredita nisso. ⏎ Até o KIM apoiou |
| 21 | `@juliaverissimo55597` | **65** | 2 | 13 | 8 | `998HLbPIcxE`, `1fytcJJ9Xs8` | ​ @henriquehoi6742 ajuda, voce não viu ele usando os pronomes certos depois da cacetada na… |
| 22 | `@JeffWeynne` | **65** | 2 | 5 | 188 | `7B2vRu406-U`, `1fytcJJ9Xs8` | Tentativa de assassinato com um megafone 😂 |
| 23 | `@GirafaCorinthianoo` | **65** | 1 | 1 | 0 | `GcKITLwU1Pk` | Quem garante que ele apanharia?​ @cortesepenteados |
| 24 | `@TheGios100` | **64** | 1 | 1 | 0 | `998HLbPIcxE` | "Eu quero ela presa" Só eu tenho medo do Eng. Leo conseguir qualquer caixinha de fósforo d… |
| 25 | `@waychelb9439` | **63** | 2 | 2 | 2 | `mXpcbqTUNQY`, `MSyI-XWEyTI` | Beta, na questão da placa você tá errada, pois carreta que acopla numa caminhonete por exe… |
| 26 | `@ernanigiovanihoffmannboeir9948` | **59** | 1 | 1 | 0 | `8CvzVNSNmV8` | 32:30 |
| 27 | `@DRKS_DDD` | **59** | 1 | 1 | 0 | `GcKITLwU1Pk` | Chora mais galinha verde |
| 28 | `@dennissantos8219` | **59** | 1 | 1 | 4 | `kMBW0GNq6Ks` | O Nando levou um tapa e não fez nada kkk |
| 29 | `@amBIULAivabou` | **57** | 1 | 2 | 3 | `mXpcbqTUNQY` | Olha, nesse caso do eng. Leo eu acho que a malevola foi agente karmico. Ela nem precisa es… |
| 30 | `@elfoamigo` | **57** | 1 | 1 | 1 | `kMBW0GNq6Ks` | Na minha época ensinavam que violência só gera violência. Uma máxima que continua verdadei… |

> **Alerta de Hiperatividade Individual:** A conta **`@plaguet`** (score ICD-203 = **75**) concentrou **43 comentários** em um único vídeo (`kMBW0GNq6Ks`, Maikon Totti). Já **`@jpbrilhante5373`** (score **72**) atuou em **3 vídeos** (`WfZRl_BMIl0`, `GcKITLwU1Pk`, `MSyI-XWEyTI`), e **`@josue111`** esteve presente em **5 vídeos** do cluster (`14` comentários).

---

## §6. Camada 5 — Rede de Coordenação & Evasão Lexical

### 6.1 Grafo Bipartido (Autor ↔ Script Coordenado)
- **Atores multi-script (atuando em ≥ 2 frases coordenadas distintas dentro do mesmo vídeo):** **0** nos 29 vídeos novos.
- **Vídeos com scripts internos confirmados ($J \ge 0,75$, $\ge 2$ autores):** `WfZRl_BMIl0` (1), `8CvzVNSNmV8` (2), `7B2vRu406-U` (1), `kMBW0GNq6Ks` (1), `tqcLu2rKCo4` (1). Em todos os vídeos recentes, a checagem qualitativa mostra memes curtos/citações culturais sem estrutura de "malha" multi-frase típica de astroturfing industrial.

### 6.2 Dicionário de Evasão Lexical (`dicionario_evasao_lexical.json`)

| Categoria | Padrão Detectado | Ocorrências | Vídeos Distintos | Amostra (ofuscada/literal) |
| :--- | :--- | :---: | :---: | :--- |
| pejorativos_politicos_e_partidarios | `felin\w*` | **7** | 4 | Pra mim a Malévola parece um grande felino (tipo uma tigresa) 😹 |
| ofensas_e_palavroes_camuflados | `m3rd\w*` | **6** | 4 | E ainda só falou m3rda ! Só foi pra render seu corte sensacionalista e raso. O pior é que funci… |
| crimes_e_violencia | `cr1m\w*` | **2** | 2 | É inacreditável. Depois de ver uma pessoa cometendo agressão contra duas pessoas eu tenho que l… |
| crimes_e_violencia | `m0rt\w*` | **2** | 2 | Se um que diz que gente com down e autismo tem que ser m0rt4 no útero pra sociedade ser mais ef… |
| crimes_e_violencia | `m4t4r\w*` | **1** | 1 | @CedricMantovani sempre esse discursinho pronto de que "qualquer erro ou confusão falam que é t… |
| extremismo_e_ideologia | `n4z1\w*` | **1** | 1 | Que pena que foi só Tentativa. N4z1 tem quer tratado assim mesmo. Tem um grupo rolando de ex al… |
| crimes_e_violencia | `ab0rt\w*` | **1** | 1 | ​ @DesenhosAnimados-o6o Logo após agredir o Nando Moura ele diz isso "primeiro é tapa na cara e… |
| pejorativos_politicos_e_partidarios | `mblix\w*` | **1** | 1 | Só um Detalhe que ninguém está falando,esse cara que tomou a cacetada não é Santo tbm não!Perte… |

*(Obs.: títulos de vários canais também usam leetspeak preventivo contra desmonetização do YouTube, ex.: `AGR1D3`, `AGRESSÃ0`, `HUMILH4NDO`, `AGR3SS@0`.)*

---

## §7. Camada 6 — Mapeamento Dinâmico de TTPs (Framework DISARM / MITRE IO)

| TTP | Nome | Vídeos Acionados | Leitura Consolidada do Cluster |
| :---: | :--- | :---: | :--- |
| **T0015** | Astroturfing / Coordinated Messaging | **3** novos (`7B2vRu406-U`, `kMBW0GNq6Ks`, `tqcLu2rKCo4`) | ⚠️ **Sinal fraco / falso positivo parcial:** disparado por citação/meme multi-autor isolado; sem evidência de rede coordenada paga. |
| **T0016** | Flooding / Burst | **8** vídeos (`p-uxM4gDqSk`, `LL06xePN5k0`, `Hube2y-4k1M`, `mXpcbqTUNQY`, `1fytcJJ9Xs8`, `glJ5X4ZkzAo`, `HLzdOiQ_ztc`, `6CCI571-ljM`) | 🟡 **5 picos reais em live chat replay ($Z > 3,0$)** sincronizados com falas de impacto/abertura + concentração temporal aguda nos cortes virais. |
| **T0019** | Influence Bots / Contas Monotópicas | **10** vídeos (`WfZRl_BMIl0`, `8CvzVNSNmV8`, `998HLbPIcxE`, `uPgY1wl8TUM`, `mXpcbqTUNQY`, `kMBW0GNq6Ks`, `1fytcJJ9Xs8`, `EOmOsbkSYAw`, `H2gQ63iyJw4`, `JiM9rhFW990`) | 🟡 **Sinal moderado:** perfis com alto volume e monotopia léxica (> 70%) compatíveis com militância hiperativa em brigas de *thread* (ex.: `@plaguet`, 43 msgs em `kMBW0GNq6Ks`). |
| **T0038** | Segunda Tela / Ancoragem de Timestamps | **7** vídeos (`Hube2y-4k1M`, `mXpcbqTUNQY`, `Ro4nnNqespE`, `1fytcJJ9Xs8`, `glJ5X4ZkzAo`, `HLzdOiQ_ztc`, `tqcLu2rKCo4`) | 🟢 **Informativo:** forte hábito da audiência de *react* de ancorar minutagens exatas do impacto e da resposta verbal. |

---

## §8. Camada 7 — Matriz ACH Consolidada (CIA / Heuer)

| ID | Evidência Empírica Consolidada (35 vídeos · 24.089 cmts) | $H_1$ Orgânica | $H_2$ Militância | $H_3$ Coordenada (CIB) |
| :---: | :--- | :---: | :---: | :---: |
| **E1** | Entropia global elevada ($H_{char}$ = **3,764**, Herdan's C = **0,978**) e **85,4%** orgânicos | **C** | **C** | **I** |
| **E2** | **94,7%** dos autores comentaram em apenas 1 vídeo | **C** | **N** | **I** |
| **E3** | Ausência de scripts políticos multi-autor exclusivos cross-video (os 12 casos multi-autor são memes/citações) | **C** | **C** | **I** |
| **E4** | **71 contas únicas** da Watchlist ICD-203 ativas no cluster (destaque: 18 hits em `1fytcJJ9Xs8`, 14 em `WfZRl_BMIl0`) | **I** | **C** | **C** |
| **E5** | **20 casos de auto-copy-paste** entre vídeos diferentes (até **7 vídeos** pela mesma conta) | **I** | **C** | **N** |
| **E6** | **670 autores** cruzando eixos ideológicos distintos com alto engajamento em *threads* de confronto | **I** | **C** | **C** |
| **E7** | **0 atores multi-script** na rede bipartida dos 29 vídeos novos | **C** | **C** | **I** |
| | **TOTAL DE INCONSISTÊNCIAS (`I`)** | **3** | **0** | **4** |

> **Veredicto Consolidado do Cluster:** **🏆 H2 — Militância Emocional Sem Coordenação Central (0 inconsistências; distribuição: H2: 21 · H1: 3 · H3: 2 · Inconclusivo: 9)**.  
> *Ressalva metodológica:* Os dois alertas individuais **H3 (81%)** em `WfZRl_BMIl0` (R224) e `8CvzVNSNmV8` refletem a regra automática conservadora do Motor V2 em bases muito grandes (> 4.800 comentários), onde surgem inevitavelmente dezenas de militantes repetitivos em *threads* e 1–2 frases quase-idênticas. No exame consolidado de 35 vídeos, **não há prova de botnet centralizada**, mas há **militância hiperativa e 71 contas reincidentes da Watchlist ICD-203**.

---

## §9. Métricas de Engajamento, Curtidas (Gini) e Threads (Regra R2)

- **Total de comentários raiz (`parent_id == "root"`):** **17.976** (74,6%)
- **Total de respostas (`parent_id != "root"`):** **6.113** (25,4%)
- **Total de curtidas em comentários:** **323.094**

### Tabela Reprodutível por Vídeo (35 vídeos — pós-complemento `Observatorio2`)

| ID | Canal | Cmts | Autores | Raízes | Respostas | % Resp. | Likes (cmts) | Gini | % Zero Like | Top 5% | Top 10% |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `WfZRl_BMIl0` | RedCast | 6.728 | 4.670 | 4.902 | 1.826 | 27,1% | 71.999 | 0,963 | 55,1% | 33,9% | 46,5% |
| `AvVuOqtYUHo` | Malévola Alves | 569 | 463 | 473 | 96 | 16,9% | 4.243 | 0,940 | 64,1% | 41,7% | 59,6% |
| `8CvzVNSNmV8` | Ismael | 4.829 | 3.762 | 3.853 | 976 | 20,2% | 140.183 | 0,977 | 61,9% | 34,2% | 49,1% |
| `998HLbPIcxE` | Felipe Durante | 1.043 | 778 | 778 | 265 | 25,4% | 4.907 | 0,944 | 69,0% | 37,6% | 52,5% |
| `uPgY1wl8TUM` | RedCast | 94 | 69 | 63 | 31 | 33,0% | 297 | 0,780 | 41,5% | 51,2% | 67,7% |
| `zDYLnB8lB6g` | Cortes do MBL | 60 | 41 | 34 | 26 | 43,3% | 196 | 0,809 | 48,3% | 64,8% | 81,1% |
| `CKDQItjxT2Y` | RedeTV | 43 | 38 | 35 | 8 | 18,6% | 129 | 0,744 | 37,2% | 64,3% | 81,4% |
| `_IKkXZCghZM` | Don't Lie to Me | 33 | 21 | 29 | 4 | 12,1% | 56 | 0,601 | 36,4% | 51,8% | 73,2% |
| `p-uxM4gDqSk` | RedCast | 35 | 29 | 27 | 8 | 22,9% | 40 | 0,724 | 60,0% | 57,5% | 87,5% |
| `GcKITLwU1Pk` | Cortes RedCast [OFICIAL] | 609 | 492 | 480 | 129 | 21,2% | 2.269 | 0,929 | 66,2% | 41,1% | 56,0% |
| `0wDomFw3IBU` | Cortes RedCast [OFICIAL] | 18 | 17 | 16 | 2 | 11,1% | 33 | 0,759 | 61,1% | 87,9% | 100,0% |
| `oz4uhomQdqo` | Cortes RedCast [OFICIAL] | 64 | 57 | 52 | 12 | 18,8% | 161 | 0,718 | 43,8% | 46,0% | 65,8% |
| `LL06xePN5k0` | TMC News Br | 177 | 116 | 90 | 87 | 49,2% | 489 | 0,840 | 57,6% | 37,8% | 54,4% |
| `nBKunn08vF4` | Malevola Alves | 1 | 1 | 1 | 0 | 0,0% | 0 | 0,000 | 100,0% | 0,0% | 0,0% |
| `Hube2y-4k1M` | Cortes O Jean Luca | 2.741 | 2.036 | 2.212 | 529 | 19,3% | 37.357 | 0,969 | 64,9% | 33,5% | 48,3% |
| `mXpcbqTUNQY` | Beta Boechat | 2.211 | 1.570 | 1.834 | 377 | 17,1% | 25.768 | 0,967 | 70,6% | 27,6% | 45,4% |
| `7B2vRu406-U` | Achologia | 440 | 338 | 293 | 147 | 33,4% | 1.597 | 0,909 | 61,4% | 44,6% | 60,6% |
| `Ro4nnNqespE` | Cortes da Wanessa Wolf | 348 | 274 | 265 | 83 | 23,9% | 5.462 | 0,916 | 49,4% | 47,8% | 65,6% |
| `kMBW0GNq6Ks` | Maikon Totti | 561 | 322 | 263 | 298 | 53,1% | 1.861 | 0,864 | 54,2% | 28,7% | 44,1% |
| `1fytcJJ9Xs8` | Gustavo Lazaro | 1.091 | 661 | 619 | 472 | 43,3% | 3.304 | 0,914 | 64,0% | 37,5% | 47,5% |
| `glJ5X4ZkzAo` | Jennifer Prioli | 310 | 252 | 253 | 57 | 18,4% | 4.165 | 0,902 | 50,6% | 42,8% | 59,6% |
| `HLzdOiQ_ztc` | Jennifer Prioli | 210 | 177 | 178 | 32 | 15,2% | 2.947 | 0,908 | 51,9% | 52,7% | 69,9% |
| `6CCI571-ljM` | Don't Lie to Me | 24 | 21 | 19 | 5 | 20,8% | 70 | 0,524 | 20,8% | 54,3% | 80,0% |
| `NycV7du3p5Y` | Gabriel Pacheco - Advogado | 10 | 5 | 3 | 7 | 70,0% | 8 | 0,725 | 60,0% | 100,0% | 100,0% |
| `7gQpMFTc-CI` | Gabriel Pacheco - Advogado | 65 | 31 | 25 | 40 | 61,5% | 71 | 0,751 | 56,9% | 46,5% | 67,6% |
| `EOmOsbkSYAw` | ANCAPSU | 793 | 647 | 536 | 257 | 32,4% | 9.939 | 0,917 | 45,8% | 35,9% | 52,3% |
| `tqcLu2rKCo4` | DESCE A LETRA SHOW - CUTS | 241 | 184 | 173 | 68 | 28,2% | 2.454 | 0,875 | 36,9% | 46,9% | 64,1% |
| `uO1TeH-Rf3A` | RESENHA DO LUIDE CORTES | 0 | 0 | 0 | 0 | 0,0% | 0 | 0,000 | 0,0% | 0,0% | 0,0% |
| `ZuJYd46JjbI` | Rods - Nexo Algum | 112 | 98 | 83 | 29 | 25,9% | 945 | 0,813 | 33,9% | 52,8% | 68,1% |
| `MSyI-XWEyTI` | Rods - Nexo Algum | 45 | 38 | 33 | 12 | 26,7% | 146 | 0,773 | 44,4% | 67,8% | 84,2% |
| `M36w-rG8d2Q` | Misa e Maria | 56 | 32 | 19 | 37 | 66,1% | 124 | 0,764 | 51,8% | 56,5% | 73,4% |
| `kGu9MzOIQjs` | TRANS-missão | 108 | 78 | 79 | 29 | 26,9% | 367 | 0,731 | 37,0% | 34,9% | 52,0% |
| `-gb6Y5ix18c` | MathiasTV | 25 | 17 | 10 | 15 | 60,0% | 32 | 0,748 | 52,0% | 78,1% | 93,8% |
| `H2gQ63iyJw4` | Missão Avança | 281 | 224 | 181 | 100 | 35,6% | 1.011 | 0,870 | 54,1% | 45,1% | 61,6% |
| `JiM9rhFW990` | Missão Brasil | 114 | 86 | 65 | 49 | 43,0% | 464 | 0,731 | 38,6% | 36,4% | 53,2% |

---

## §10. Top 20 Atores e Temas Mais Citados na Audiência

| # | Ator / Tema | Menções | Vídeos | Likes Acumulados |
| :---: | :--- | :---: | :---: | :---: |
| 1 | **Malévola Alves** | 1.613 | 26 | 22.452 |
| 2 | **Megafone / Agressão Física** | 550 | 19 | 0 |
| 3 | **Polícia / Justiça / Lei** | 534 | 25 | 2.041 |
| 4 | **Engenheiro Léo** | 379 | 18 | 0 |
| 5 | **Engenheiro Léo / MBL** | 330 | 7 | 3.761 |
| 6 | **Transfobia / Pauta Trans** | 227 | 18 | 0 |
| 7 | **Nando Moura** | 126 | 10 | 0 |
| 8 | **Bolsonaro / Lula / Política** | 95 | 7 | 617 |
| 9 | **Felca / Nando / Ben Mendes** | 76 | 6 | 303 |
| 10 | **Redpill / Conservadores** | 70 | 10 | 0 |
| 11 | **RedCast / Júnior Masters** | 68 | 13 | 0 |
| 12 | **3vê / Convidados / Haters** | 66 | 7 | 640 |
| 13 | **MBL / Missão** | 57 | 10 | 0 |
| 14 | **Renan Santos** | 53 | 7 | 0 |
| 15 | **MBL** | 52 | 4 | 0 |
| 16 | **Esquerda / Progressistas** | 51 | 9 | 0 |
| 17 | **Lula** | 45 | 4 | 0 |
| 18 | **Jair Bolsonaro** | 40 | 4 | 0 |
| 19 | **RedCast / Red Pill** | 37 | 5 | 21 |
| 20 | **Carlos Bolsonaro** | 24 | 3 | 0 |

---

## §11. Publicação de Comentários (Base Consultável — Regra Pétrea R1–R7)

> Em cumprimento estrito à **§8 do `AGENTS.md`**, esta seção publica **126 comentários literais auditáveis** (com autor, canal, ID do vídeo, curtidas e texto *verbatim*), distribuídos em 6 recortes: **Top 35 por curtidas**, **Recorte por eixo ideológico**, **Segunda tela (timestamps)**, **Críticos ao próprio canal (R5)**, **Faixa mediana** e **Sem curtidas**.

### 11.1 Top 35 Comentários por Curtidas (Cluster Global)

| # | Vídeo | Canal | Eixo | Autor | Likes | Texto Literal (*verbatim*) |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| 1 | `8CvzVNSNmV8` | Ismael | LGBT / Cultura Pop | `@LucaZ_YT` | **15.000** | Pelo menos a Malévola ABRIU BEM a mente dele depois desse debate 🤡 |
| 2 | `8CvzVNSNmV8` | Ismael | LGBT / Cultura Pop | `@SarahGuimaraes-jw6s` | **11.000** | A malévola sozinha carregou o ano INTEIRO só de entretenimento |
| 3 | `8CvzVNSNmV8` | Ismael | LGBT / Cultura Pop | `@donna-k5j` | **9.500** | engraçado que, depois da testa começar a sangrar, ele começou a falar os pronomes dela certinho |
| 4 | `WfZRl_BMIl0` | RedCast | RedCast / Oficial | `@Army...............` | **6.600** | E eu achando que eles não iriam colocar a parte da megafonada que a bad Malévola deu kkkkkkkk |
| 5 | `WfZRl_BMIl0` | RedCast | RedCast / Oficial | `@vitordavijesus6374` | **6.300** | Gente a primeira gay, fiquei com vergonha dentro de casa sozinho |
| 6 | `8CvzVNSNmV8` | Ismael | LGBT / Cultura Pop | `@loryny5278` | **6.300** | O cara: Foi tentativa de homicídio com um curativo de 5 cm kkkkkk |
| 7 | `8CvzVNSNmV8` | Ismael | LGBT / Cultura Pop | `@Trx_Mayara` | **6.200** | Malévola foi a sub-celebridade que vai rendeu entretenimento esse anoKKKKKKK |
| 8 | `8CvzVNSNmV8` | Ismael | LGBT / Cultura Pop | `@Alicyforfriends` | **5.200** | "Nós temos a mesma força biologicamente" até levar um megafone na cabeça e ser o "fraco" da história |
| 9 | `8CvzVNSNmV8` | Ismael | LGBT / Cultura Pop | `@keliasousa_` | **4.500** | realmente... pq logo em seguida ele aprendeu direitinho a chamá-la no feminino... efeito instantâneo hahahahahaha |
| 10 | `WfZRl_BMIl0` | RedCast | RedCast / Oficial | `@jose_erik` | **4.200** | Quem poderia imaginar com uma pancada acertaria os pronomes dela ⏎ Como a educação é libertadora |
| 11 | `8CvzVNSNmV8` | Ismael | LGBT / Cultura Pop | `@GiSally.` | **4.100** | Se um cara toca em mim e dá um murro na mesa automaticamente eu parto pra cima mesmo, a mira da gata tava em dia kkkkkkk |
| 12 | `WfZRl_BMIl0` | RedCast | RedCast / Oficial | `@Ycaro_Gustavo` | **3.900** | O quadro deveria ser MALEVOLA vs 25 GAYS |
| 13 | `Hube2y-4k1M` | Cortes O Jean Luca | LGBT / Cultura Pop | `@doardita` | **3.900** | A mira impecável |
| 14 | `WfZRl_BMIl0` | RedCast | RedCast / Oficial | `@wendiillyhmah` | **3.400** | Percebam que ela foi super educada com todos que demonstraram respeito a ela |
| 15 | `Hube2y-4k1M` | Cortes O Jean Luca | LGBT / Cultura Pop | `@Whatislove_Sana` | **2.800** | Chamar Malévola pra esses negocios é ja pensar maliciosamente nos cliques que virão kkkkkkk |
| 16 | `WfZRl_BMIl0` | RedCast | RedCast / Oficial | `@Samantha.Costalves` | **2.300** | A malévola é muito rápida nas respostas, fico gaggg |
| 17 | `Hube2y-4k1M` | Cortes O Jean Luca | LGBT / Cultura Pop | `@aryanegouvea` | **2.200** | tentativa de assassinado e corta pro homi com um band-aid na testa HAHAHAH |
| 18 | `Hube2y-4k1M` | Cortes O Jean Luca | LGBT / Cultura Pop | `@Lah_santos` | **2.000** | A violência ensina sim, tá ai a prova, em segundos acertou o pronome. ( no caso, ensina preconceituoso) |
| 19 | `WfZRl_BMIl0` | RedCast | RedCast / Oficial | `@villanelle8464` | **1.800** | Esse primeiro gay que foi "debater" que CHACOTA |
| 20 | `mXpcbqTUNQY` | Beta Boechat | Esquerda / Progre… | `@LuanLessa-p6n` | **1.800** | Depois que apanhou passou a chamar ela CORRETAMENTE no feminino... tem coisa q a vida só ensina na dor mesmo |
| 21 | `mXpcbqTUNQY` | Beta Boechat | Esquerda / Progre… | `@GiovannaRyss` | **1.800** | A violência nunca é a resposta. A violência é a pergunta, e a resposta é sim 😊 ⏎ Vejam como ele passou a chamar a Malévola de "A" após o ocorrido. |
| 22 | `WfZRl_BMIl0` | RedCast | RedCast / Oficial | `@agn3sff` | **1.700** | Eu não aceito deboche 😅❤ amooo a melhor🔥 |
| 23 | `Hube2y-4k1M` | Cortes O Jean Luca | LGBT / Cultura Pop | `@andreixcx4523` | **1.600** | Remédio pra maluco é 1 um maluco e meio |
| 24 | `Hube2y-4k1M` | Cortes O Jean Luca | LGBT / Cultura Pop | `@Deborahbianc` | **1.500** | Incrível que quando ela acertou o Megafone, ele chamou ela no feminino. Amei a Queen, só assim pra respeitar |
| 25 | `mXpcbqTUNQY` | Beta Boechat | Esquerda / Progre… | `@jvitorpley` | **1.400** | Espero que o megafone esteja bem após esse acidente de trabalho |
| 26 | `Hube2y-4k1M` | Cortes O Jean Luca | LGBT / Cultura Pop | `@moonlightmnd` | **1.200** | Engenheiro Leo vive latindo pros outros, finalmente achou alguém que morde |
| 27 | `mXpcbqTUNQY` | Beta Boechat | Esquerda / Progre… | `@caioedb6971` | **1.100** | 23:59 - nós somos fortes iguais ⏎ 00:00 - não sei como ela tem tanta força |
| 28 | `Hube2y-4k1M` | Cortes O Jean Luca | LGBT / Cultura Pop | `@duds_exe` | **1.000** | Engraçado que foi só levar uma pancada na cabeça que os neurônios voltaram ao normal e ele acertou os pronomes dela 👀 |
| 29 | `mXpcbqTUNQY` | Beta Boechat | Esquerda / Progre… | `@nadiacristine1749` | **1.000** | Fico revoltada por ter que ficar do lado da Malévola mais uma vez. |
| 30 | `mXpcbqTUNQY` | Beta Boechat | Esquerda / Progre… | `@Isabela153ful` | **1.000** | Objetivo: criticar a Malévola ⏎ Obstáculo: a Malévola |
| 31 | `mXpcbqTUNQY` | Beta Boechat | Esquerda / Progre… | `@Lah_santos` | **983** | Derrepente ele parou de chamar ela no pronome masculino quando apanhou né, do nada acertou o pronome e chamou de ela, engraçado, esses caras são patéticos. |
| 32 | `EOmOsbkSYAw` | ANCAPSU | Direita / Libertá… | `@sonianunes134` | **982** | Culpa das autoridades do Egito que devolveram essa pessoa de volta para o Brasil... 🙄 |
| 33 | `Ro4nnNqespE` | Cortes da Wanessa… | LGBT / Cultura Pop | `@kemyS_` | **917** | Gente, esse canal claramente é bolsonarista, é só ver os temas dos vídeos deles. Não fiquem dando views e nem comentando nada lá plmds. |
| 34 | `mXpcbqTUNQY` | Beta Boechat | Esquerda / Progre… | `@_ayana` | **897** | a mulher foi presa no Egito, voltou viva e o cara achou que ela ia ter medo dele batendo na mesa KKKKKKKKKKKKKKKKKK |
| 35 | `EOmOsbkSYAw` | ANCAPSU | Direita / Libertá… | `@derpinajusticeira` | **799** | No Brasil você só está errado dependendo de quem é e não do que de fato fez. |

### 11.2 Amostras de Alto Engajamento por Eixo Ideológico (21 comentários adicionais)

| # | Eixo | Vídeo | Canal | Autor | Likes | Texto Literal (*verbatim*) |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| 1 | LGBT / Cultura Pop | `Ro4nnNqespE` | Cortes da Wanessa… | `@Jonas.G.A` | **600** | Malévola inocentada. ✅ ⏎ Os caras fizeram ela parecer uma pessoa extremamente sensata, e o que surpreende é que apesar da treta com o Eng Léo ter tido o pior fim, não foi nem o pior no começo. ⏎ Tira… |
| 2 | LGBT / Cultura Pop | `HLzdOiQ_ztc` | Jennifer Prioli | `@malumcosta` | **593** | hoje quero dedicar esse comentário ao advogado da malévola: que o sr Dr. viva uma vida longa e sempre proteja essa pérola, essa menina de ouro e de coração puro |
| 3 | LGBT / Cultura Pop | `HLzdOiQ_ztc` | Jennifer Prioli | `@danielferreirapsi` | **435** | Depois de anos de estudo, chegamos à conclusão de que a cura pra transfobia é uma megafonada na testa |
| 4 | RedCast / Oficial | `GcKITLwU1Pk` | Cortes RedCast [O… | `@9skal` | **424** | Desculpa, mas culpa sua tb Jr. Eu mesmo nao vou assistir, que conteúdo ou informação "malévola" teria para agregar algo a alguém. Leve convidados que prestem. |
| 5 | RedCast / Oficial | `GcKITLwU1Pk` | Cortes RedCast [O… | `@william_mauss` | **228** | Imagina que o Jr não pensa só em like e hype. Ele sabia que ia dar encrenca. Basta ver o histórico dela, foi até presa no Egito |
| 6 | RedCast / Oficial | `GcKITLwU1Pk` | Cortes RedCast [O… | `@amuchg` | **109** | Se vcs proporcionam o evento devem garantir a segurança de todos os envolvidos. |
| 7 | Esquerda / Progressis… | `998HLbPIcxE` | Felipe Durante | `@bru3raya666` | **582** | E dizem que debate nao abre a cabeça 😂😂😂😂😂 |
| 8 | Esquerda / Progressis… | `998HLbPIcxE` | Felipe Durante | `@Renatotatoeumesmo` | **377** | Eng leo foi lá pra conseguir um corte e conseguiu 😂😂😂 |
| 9 | Esquerda / Progressis… | `tqcLu2rKCo4` | DESCE A LETRA SHOW… | `@bondedomao` | **337** | Violência não é a resposta. É a pergunta, e a resposta é sim. |
| 10 | Direita / Libertário … | `EOmOsbkSYAw` | ANCAPSU | `@Gabriel_AguiarT1` | **776** | A agressão verbal é pior que agressão física agora 😂😂😂😂 |
| 11 | Direita / Libertário … | `EOmOsbkSYAw` | ANCAPSU | `@brunoslompo13` | **591** | 30 russetes versus Peter. Com participação do Rubão e o Comandante Paçoquinha |
| 12 | Direita / Libertário … | `1fytcJJ9Xs8` | Gustavo Lazaro | `@deividcorinthiano1910` | **519** | Só tinha um cidadão Feliz |
| 13 | Malévola / TV | `AvVuOqtYUHo` | Malévola Alves | `@DouglasMoura-k6n` | **538** | Eu não gosto dela, mas esses participantes aí tudo sem argumentos um pior que o outro, o ser humano sabe das suas atitudes e suas escolhas.. deixa elas com as coisinhas delah. |
| 14 | Malévola / TV | `AvVuOqtYUHo` | Malévola Alves | `@regiscampos344` | **449** | Essa primeira gay insurportável, não sabe conversar. E queria dar close pra cima da malevola e ela ainda teve paciência pra conversar com esse gay insuportável |
| 15 | Malévola / TV | `AvVuOqtYUHo` | Malévola Alves | `@Pablo_miguel717` | **295** | Depois ele foi falar que foi tentativa de assassinato KKKKKKK, te amo malevola |
| 16 | Jurídico / Comportame… | `7B2vRu406-U` | Achologia | `@andreaaparecida1779` | **248** | Ele chamou ela pra briga e se ferrou amei . |
| 17 | Jurídico / Comportame… | `7B2vRu406-U` | Achologia | `@JeffWeynne` | **167** | Tentativa de assassinato com um megafone 😂 |
| 18 | Jurídico / Comportame… | `7B2vRu406-U` | Achologia | `@vaniadesouza4631` | **122** | Gente abusada tem que levar na cara mesmo. |
| 19 | MBL / Missão | `H2gQ63iyJw4` | Missão Avança | `@beviol` | **149** | Cara, eu ainda acho que é um ERRO manter o Engenheiro léo no Missão... |
| 20 | MBL / Missão | `H2gQ63iyJw4` | Missão Avança | `@dionmlm` | **103** | O engenheiro Léo foi a pior aquisição do missão |
| 21 | MBL / Missão | `H2gQ63iyJw4` | Missão Avança | `@brunocarvalho550` | **90** | O engenheiro Léo vai ferrar esses caras ainda |

### 11.3 Comentários com Ancoragem de Minutagem / Segunda Tela (20 comentários)

| # | Vídeo | Canal | Autor | Likes | Texto Literal (*verbatim*) |
| :---: | :--- | :--- | :--- | :---: | :--- |
| 1 | `8CvzVNSNmV8` | Ismael | `@Tanj3lina` | 747 | 24:10 "Tentativa de homicídio" E ele com um band aid na testa como curativo |
| 2 | `8CvzVNSNmV8` | Ismael | `@ILaryssa` | 550 | 26:28 Morreu de que? ⏎ Megafone... 📣📢🕊️🕊️ |
| 3 | `8CvzVNSNmV8` | Ismael | `@annapaullapaulinha8912` | 362 | 30:27 "Banheiro não tem que se lutar, banheiro tem que se MIJAR" KKKKKKKKKKKKKKKKKKKK EU RACHO |
| 4 | `8CvzVNSNmV8` | Ismael | `@muzan-m5t` | 349 | 5:30 só lembro de "a cadeira! Usa a cadeira!" |
| 5 | `WfZRl_BMIl0` | RedCast | `@MikeO_.estranho` | 91 | acho que apartir do 28:40, esse de óculos pra mim foi o ÚNICO respeitoso com a malévola, não ofendeu ela, debateu certinho e não partiu pra transfobia e nem xingou ela, foi inteligente, e debateu corretamente … |
| 6 | `WfZRl_BMIl0` | RedCast | `@K-btheo` | 84 | 41:04 "Não diga que eu sou transfóbico porque eu não sou transfóbico." ⏎ 41:28 "Você é homem biologicamente" |
| 7 | `mXpcbqTUNQY` | Beta Boechat | `@Artemyss_` | 61 | 8:00 "Ele foi lá fazer corte" ⏎ e saiu com um corte na cabeça kkkkkk |
| 8 | `WfZRl_BMIl0` | RedCast | `@mikalbuq` | 59 | 6:21 o cara falou "se for pra xingar a Malévola, xingue por ela ser a Malévola, e não por ela ser trans" ⏎ E automaticamente todo mundo quis o cara fora kkkkkkkkkkkkkkkkkkk |
| 9 | `mXpcbqTUNQY` | Beta Boechat | `@vitoriazanon8297` | 57 | 00:01: ESSA MULHER ME AGREDIU, ABRIU MINHA CABEÇA ele com um bandaid na testa |
| 10 | `HLzdOiQ_ztc` | Jennifer Prioli | `@Thalyamedeirosc` | 57 | 14:04 Bem Pablo Marçal quando tomou a cadeirada kkkkkkk num chororo danado |
| 11 | `glJ5X4ZkzAo` | Jennifer Prioli | `@vivizokka` | 53 | 40:01 o irmao dessa dai era da minha escola e minha amiga conhece ela de anos, o conhecimento politico dela provém da faculdade de direito que ela começou e trancou e da candidatura de deputada que ela perdeu … |
| 12 | `WfZRl_BMIl0` | RedCast | `@WellingtonMartinns` | 41 | 41:21 O mais fod4 é que, ao invés das pessoas tentarem separar a briga, ficam mais preocupados em filmar com seus celulares. |
| 13 | `Hube2y-4k1M` | Cortes O Jean Luca | `@ArinOliveira` | 38 | 10:17 agora estão chamando ela no feminino? |
| 14 | `Hube2y-4k1M` | Cortes O Jean Luca | `@gwookkiss` | 36 | 12:35 o cara cutucando a malévola, batendo na mesa, gritando, mas quem é incoerente e não sabe debater é ela? |
| 15 | `Hube2y-4k1M` | Cortes O Jean Luca | `@cabfm` | 33 | 1:45 discordo Jean, ela foi pq quis. ela sabia exatamente aonde estava se metendo, se foi é pq também ama um hype e uma polêmica. ela vive disso. |
| 16 | `Hube2y-4k1M` | Cortes O Jean Luca | `@rraviolli` | 27 | 8:55 pra vcs verem em loop essa cena maravilhosa |
| 17 | `MSyI-XWEyTI` | Rods - Nexo Algum | `@angelolemon` | 25 | 15:20 "quero pedir respeito as pessoas trans" ⏎ todo mundo instantaneamente levantando a mão |
| 18 | `Ro4nnNqespE` | Cortes da Wanessa W… | `@Wll.Ribeiro` | 21 | 33:22 É horrível ter sentimentos negativos sobre as pessoas, mas odiei esse menino num nível que tive que avançar o vídeo pra não olhar pra cara dele. |
| 19 | `mXpcbqTUNQY` | Beta Boechat | `@mindblogXRL8` | 19 | 24:17 todo preconceito é violência. Ele fazendo tudo bem?? Ela está certíssima, só respondeu violência com violência. Igual para igual. E transfobia mata sim! Todo preconceito mata e fere. ⏎ Só que a equipe ta… |
| 20 | `Ro4nnNqespE` | Cortes da Wanessa W… | `@kerollaynemoreira7536` | 19 | 28:24 Verdade 😮 |

### 11.4 Contraditório Interno — Críticos ao Próprio Canal / Formato (Regra R5 · 20 comentários)

| # | Vídeo | Canal | Autor | Likes | Texto Literal (*verbatim*) |
| :---: | :--- | :--- | :--- | :---: | :--- |
| 1 | `WfZRl_BMIl0` | RedCast | `@gabiezambrano` | 25 | Tirando aqui a personalidade da Malévola e os erros que ela cometeu: denunciando aqui o vídeo e o canal pelas inúmeras transfobias cometidas durante o “debate” e pela participação de um menor de idade. |
| 2 | `8CvzVNSNmV8` | Ismael | `@Naeunxss` | 23 | Para quem não sabe, o redcast era canal de red pill no passado, só após todas as polêmicas com o Campari sendo preso, é que eles mudaram o foco do canal para esses debates. Esse é o motivo de eles ficarem dand… |
| 3 | `glJ5X4ZkzAo` | Jennifer Prioli | `@rusivanlima8138` | 17 | 57:33 o Engenheiro Leo falando que a imagem das mulheres brasileiras que a Malevola levou para o Egito foi pessima, mas pq ele não faz essa critica logo com um dos membros do MBL mais conhecido com mamãe falei? |
| 4 | `JiM9rhFW990` | Missão Brasil | `@leonardorosa572` | 15 | Forçou legal ai Renan,tu nao percebe o quanto de gente nao curti ele |
| 5 | `8CvzVNSNmV8` | Ismael | `@debbylost` | 10 | @Agua-1406 Vc sabe que QUALQUER CORTE NA TESTA SANGRA MUITO NÉ? Se não sabe nunca foi criança ou teve criança por perto que já bateu a testa e sangrou horrores. Aquilo nem foi um corte nem de 2 cm, pq se fosse… |
| 6 | `-gb6Y5ix18c` | MathiasTV | `@KarenKover` | 8 | Ahhhh para , vai! Bom coração tenho eu ! Esse cara é péssimo, vi 3 videos dele antes das eleições e vocês perderam um voto meu por conta dele. Nao combina com vocês, destoa muito ! Bom coração nao garante voto… |
| 7 | `8CvzVNSNmV8` | Ismael | `@anashuhua` | 5 | 18:06 pra mim deveria ser só maiores de idade participando,o programa já errou nisso |
| 8 | `H2gQ63iyJw4` | Missão Avança | `@RitaJoplin-t7d` | 5 | Engenheiro Leo é bagaceiro e fofoqueiro se eu fosse da cúpula do MBL eu teria vergonha de te-lo como parte do movimento. |
| 9 | `8CvzVNSNmV8` | Ismael | `@lishwmb` | 3 | ​@FredericoLorenzinNão se resolve crime com crime . PONTO, ela poderia não ficar calada denunciando ele , já que foi algo gravado. Ela errou partir do momento que foi pra agressão. Em nenhum momento eu disse q… |
| 10 | `H2gQ63iyJw4` | Missão Avança | `@arthasproudmoore` | 3 | Quando vazou o áudio do Arthur, a primeira reação do Renan foi dizer que passa pano, porque tem problemas maiores pra se preocupar. Mas esse argumento serve pra tudo, não? Qualquer e todo erro do grupo, ele po… |
| 11 | `WfZRl_BMIl0` | RedCast | `@alcrian8627` | 2 | Esse programa não é um debate. A qualidade dos participantes é horrível. As pessoas não sabem o que é um debate, fogem do tema, e cometem CRIMES AO VIVO (e nada acontece). É bizarro. Cadê o Ministério Público? |
| 12 | `Ro4nnNqespE` | Cortes da Wanessa W… | `@GabrielDanttas` | 2 | Wanessa te amo eu te adoro demais porém a Malévola foi mentirosa e eu posso provar para você, o que ela fez? Nos vídeos que ela falou em redes sociais ela disse que os guardas trataram ela como mulher depois d… |
| 13 | `WfZRl_BMIl0` | RedCast | `@ReflexõesporMichaelOli…` | 1 | 🔴 Aos 40:50 o VAGABUNDO BOLSONARISTA MENTIU sobre o EGITO : ⏎ Leia abaixo : ⏎ É fato que o Egito é amplamente considerado um país transfóbico por organizações internacionais de direitos humanos, devido às sua… |
| 14 | `WfZRl_BMIl0` | RedCast | `@melissaestrela9596` | 1 | O mundo tá muito doente msm, a malévola foi muiito mal educada e tem gente q fala q ela "arrasou"? Gente aonde q vcs acham normal ela agredir uma pessoa só pq ele disse que ela estava secando o bigode? Ele pod… |
| 15 | `Hube2y-4k1M` | Cortes O Jean Luca | `@GatoDeXapeu` | 1 | Jean vc perdeu a oportunidade de colocar um dos varios clipes onde O ENGENHEIRO LEO DIZ QUE A SOLUÇÃO DO BRASIL É MATAR PESSOAS AUTISTAS E COM SINDROME DE DOWN. ---- As pessoas da nossa bolha tinham que saber … |
| 16 | `1fytcJJ9Xs8` | Gustavo Lazaro | `@IFRAJ0oOLA` | 1 | esse maluco sem vergonha que se finge de mulher e nasceu com benga mijando pra cima ja fez isso com outros zé ruela , mas um dia vai cair do cavalo e vai levar um cambau que vai ficar mancinho mancinho, ANOTEM… |
| 17 | `7gQpMFTc-CI` | Gabriel Pacheco - A… | `@FabioSteamGermano` | 1 | O advogado do MBL não cansa de passar vergonha |
| 18 | `H2gQ63iyJw4` | Missão Avança | `@engpedrosilva` | 1 | De todas as pessoas que conheço pessoalmente, que são fãs do partido, votaram no Renan, e acompanham o MBL desde 2015/2016, absolutamente ninguém gosta do Eng. Leo, e me incluo nisso. Entendo que a amizade pod… |
| 19 | `AvVuOqtYUHo` | Malévola Alves | `@gabrielgoncalves5051` | 0 | Não suporto a malevola, mas a maioria desses participantes foram argumentar sem argumentos NENHUM, quem tava sendo respeitoso e não tava caindo na pilha dela, eles tiravam, aí quem fala bosta como aquele magri… |
| 20 | `998HLbPIcxE` | Felipe Durante | `@carnagedoom` | 0 | O negócio pra esse Eng Léo é aparecer. Pra ele isso ai foi um presente. O cara não tem conteúdo nenhum, começaram a chama-lo em podcasts provavelmente pela quantidade de inscritos no canal dele, q com certeza … |

### 11.5 Amostra de Faixa Mediana (15 comentários)

| # | Vídeo | Canal | Autor | Likes | Texto Literal (*verbatim*) |
| :---: | :--- | :--- | :--- | :---: | :--- |
| 1 | `WfZRl_BMIl0` | RedCast | `@Ana-nd5ug` | 0 | ​ @GraceKellyMarcondes é verdade, ele defende aborto |
| 2 | `AvVuOqtYUHo` | Malévola Alves | `@GiovanaNobrepadella` | 0 | Mn aquele homem que começou a falar de para onde que ela ia aquele de camiseta preta sabe, toda vez que ele participa de um desse ele fala sobre céu e inferno ea Malévola lacrou muito divou muito por… |
| 3 | `8CvzVNSNmV8` | Ismael | `@Alodiye` | 0 | malévolas,doces da tay e soso careca competindo para quem aparece mais no canal |
| 4 | `8CvzVNSNmV8` | Ismael | `@darkXwoIf_17x` | 0 | 24:23 TENTATIVA DE HOMICÍDIO 😵😵, SEM ATO TRANSFÓBICO? |
| 5 | `998HLbPIcxE` | Felipe Durante | `@CaioPortellaMotionDesi…` | 0 | Que pena que foi só Tentativa. N4z1 tem quer tratado assim mesmo. Tem um grupo rolando de ex alunas... de um ex obeso ai... cada história de stalker, perturbação no meio da noite... monte de coisinha… |
| 6 | `998HLbPIcxE` | Felipe Durante | `@joseantoniosouza303` | 0 | Esse Leo que diz que é engenheiro ja disse um monte de asneiras sobre conceitos básicos de Fisica numa entrevista! Deve ter feito engenharia numa uniesquina! |
| 7 | `uPgY1wl8TUM` | RedCast | `@emersonmachado5156` | 1 | Comentários da Gabi, é os melhores alemão de gratíssima ❤ |
| 8 | `uPgY1wl8TUM` | RedCast | `@kaiqueteodoro9271` | 1 | Nosso Chad bolivariano virou Ju agora. 😂😂😂 |
| 9 | `zDYLnB8lB6g` | Cortes do MBL | `@jorgek3181` | 0 | @Wk1_08 O cara falando em bom caráter no MBL. Parece piada. ⏎ O MBL é o maior ajuntamento de mal caráter da história. ⏎ Um bando de idiotas sedentos pelo poder com um bando de gado que acredita nas b… |
| 10 | `zDYLnB8lB6g` | Cortes do MBL | `@deividscosta6161` | 0 | ​ @EduSlashbr PhD não serve pra nada quando ele desce tão baixo a ponto de debater temas irrelevantes quanto isso |
| 11 | `_IKkXZCghZM` | Don't Lie to Me | `@Madruga1601` | 2 | Uma pena que não deu certo a tentativa. |
| 12 | `_IKkXZCghZM` | Don't Lie to Me | `@anabeatriz8603` | 1 | Cara PATETICO, bem feito... mereceu |
| 13 | `p-uxM4gDqSk` | RedCast | `@Giroturbo` | 0 | Adrilles não tem medo de processo kkk |
| 14 | `GcKITLwU1Pk` | Cortes RedCast [OFI… | `@Homenzinho_torto` | 0 | Por enquanto é tapa na cara, depois é prendeu... |
| 15 | `GcKITLwU1Pk` | Cortes RedCast [OFI… | `@Rian__2kk` | 0 | Que ideia de idiota ter chamado o eng Léo para participar do debate |

### 11.6 Amostra Sem Curtidas (0 likes · 15 comentários)

| # | Vídeo | Canal | Autor | Likes | Texto Literal (*verbatim*) |
| :---: | :--- | :--- | :--- | :---: | :--- |
| 1 | `WfZRl_BMIl0` | RedCast | `@MonalisaPereiradaSilva…` | 0 | O cara na mesa pensando "será que eu deixei a porta aberta" |
| 2 | `AvVuOqtYUHo` | Malévola Alves | `@RuteMedeiros-p5z` | 0 | kkkkkkkkk,esses comentários são uma vergonha igual essa malevola ai 😂 |
| 3 | `8CvzVNSNmV8` | Ismael | `@Lvcsa` | 0 | A produção gritando: AI MEU MEGAFONE |
| 4 | `8CvzVNSNmV8` | Ismael | `@Manuela-1M1` | 0 | 7:46 ele dizendo não me "AGRADE" foi o melhor kkkkkkkkkkkkk |
| 5 | `998HLbPIcxE` | Felipe Durante | `@paulomanetti2694` | 0 | ​Todo dia, toda hora 🤣🤣 @lucasclim1982 |
| 6 | `998HLbPIcxE` | Felipe Durante | `@Osmotocas-g3l` | 0 | ​ @SlC7RL7 respeito não é obrigação é educação |
| 7 | `uPgY1wl8TUM` | RedCast | `@cure300` | 0 | Sorte que pegou na guampa em Léo kkkkk |
| 8 | `uPgY1wl8TUM` | RedCast | `@Madruga1601` | 0 | Mas cara, vc então não conhece o Leo, ele veio pra isso, pra humilhar a o Malevalo. |
| 9 | `zDYLnB8lB6g` | Cortes do MBL | `@1Lnascimento` | 0 | Tira esse engenheiro do partido. Abortista tem que passar longe da Missão! |
| 10 | `CKDQItjxT2Y` | RedeTV | `@fabioribeiro9030` | 0 | Top ! amo esse programa e a Cariucha maravilhosa, programa moderno, gente da gente. ⏎ beijos, sucessoo 😘😘😘 |
| 11 | `_IKkXZCghZM` | Don't Lie to Me | `@ritacparise` | 0 | Humanos são dotados de informações assim como a INTELGENCIA ARTIFICIAL. nós temos o poder de desição através das nossas informações o que nos diferencia são as emoções. |
| 12 | `GcKITLwU1Pk` | Cortes RedCast [OFI… | `@ricdelarocha` | 0 | Eu sou grato pela participação que fiz no sábado no debate com Thiago Lima e estava com o Junior momentos antes da confusão, toda minha soledariedade à toda equipe do REDCAST. |
| 13 | `GcKITLwU1Pk` | Cortes RedCast [OFI… | `@Renan_Suarez_Oficial` | 0 | Chega um momento que o momento chega! |
| 14 | `0wDomFw3IBU` | Cortes RedCast [OFI… | `@PauloJunior-hm5yx` | 0 | Nem importa quem está errado,acho todos os dois fezes.Fico preocupado é que se fosse ao contrário o cara seria preso.Isso e preocupante,alguns grupos tem mais direitos que os outros? |
| 15 | `0wDomFw3IBU` | Cortes RedCast [OFI… | `@RenatoViland` | 0 | Pow Junior, ai você arrebentou a maligna, ela faz um video colocando a panca de rico, dizendo que esta de saco cheio e tá indo pegar um voo pra mansao e tal.... ai você entrega o jogo dizendo que deu… |

---

## §12. Cadeia de Custódia Individual (Regra R6 — Hashes SHA-256) & Top-Up (`+735` Comentários)

### 12.1 Complemento de Comentários nos 7 Vídeos Atualizados via `Observatorio2`

| ID | Canal | Antes | Depois | Delta | Total Reportado |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `LL06xePN5k0` | TMC News Br | 0 | **177** | **+177** | 177 |
| `Hube2y-4k1M` | Cortes O Jean Luca | 2.523 | **2.741** | **+218** | 2.741 |
| `mXpcbqTUNQY` | Beta Boechat | 2.133 | **2.211** | **+78** | 2.211 |
| `1fytcJJ9Xs8` | Gustavo Lazaro | 943 | **1.091** | **+148** | 1.093 |
| `HLzdOiQ_ztc` | Jennifer Prioli | 163 | **210** | **+47** | 210 |
| `tqcLu2rKCo4` | DESCE A LETRA SHOW - CUTS | 207 | **241** | **+34** | 241 |
| `H2gQ63iyJw4` | Missão Avança | 248 | **281** | **+33** | 281 |

### 12.2 Hashes SHA-256 Individuais (35 Vídeos · Asa A + Asa B)

| ID | `comments_<ID>.json` | `auditoria_publico_<ID>.json` | `forense_<ID>.json` | `live_chat_<ID>_stream.jsonl` | `transcricoes/<ID>.pt.vtt` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `WfZRl_BMIl0` | `b1c1457a886e…` | `e6168d0dcce8…` | `41670f092bf4…` | `9f7b3b3d2614…` | `e10aab2dc5d9…` |
| `AvVuOqtYUHo` | `9f00abe458be…` | `8830b0456cdb…` | `97a49940f563…` | `9f7b3b3d2614…` | `eac6f33ef94b…` |
| `8CvzVNSNmV8` | `332ae1de4cf3…` | `84b823094575…` | `3bc0c938dc53…` | *(inexistente)* | `8b2aced3590c…` |
| `998HLbPIcxE` | `9bfc551ebe87…` | `10b43ccfccea…` | `73a316c173f2…` | *(inexistente)* | `63fb414390aa…` |
| `uPgY1wl8TUM` | `cea638ebfe70…` | `b6613074d5b5…` | `bdf6437b57de…` | *(inexistente)* | `6a2e333f1283…` |
| `zDYLnB8lB6g` | `0b018afc7191…` | `6732ca08c874…` | `cbefdb480501…` | *(inexistente)* | `227c32d4c3d4…` |
| `CKDQItjxT2Y` | `e6f8e9369fb2…` | `3b9fe4d37b94…` | `220b18f53042…` | *(inexistente)* | `cd1b12e4c5c9…` |
| `_IKkXZCghZM` | `a75a00087307…` | `6d6e11e2e124…` | `d3725686a3f0…` | *(inexistente)* | `a1405caf0052…` |
| `p-uxM4gDqSk` | `c1e322f80ee1…` | `237ee8101c04…` | `fdbb4be6a9fb…` | `a1f30526744a…` | `775c76413fec…` |
| `GcKITLwU1Pk` | `ccc36d9b6d77…` | `19b6224b4639…` | `2057e1eaa99f…` | *(inexistente)* | `34cdc7c086b8…` |
| `0wDomFw3IBU` | `fac1cf15d3db…` | `58face9034dd…` | `00676ed1efb1…` | *(inexistente)* | `4e84206eb094…` |
| `oz4uhomQdqo` | `dc63d3ab043f…` | `3786c5c42bdf…` | `e095f806bb1c…` | `7a41113b27f4…` | `6a26e79cfdd9…` |
| `LL06xePN5k0` | `4e20707bf8bf…` | `4e9cfb3e1039…` | `a353c592257c…` | *(inexistente)* | `dc1348629458…` |
| `nBKunn08vF4` | `c57a1e3f5413…` | `05f67bdcb20c…` | `efa835d0a941…` | *(inexistente)* | `e72800fec765…` |
| `Hube2y-4k1M` | `f395cffc1db7…` | `aeb4ba3c5f04…` | `8bcaf9745554…` | *(inexistente)* | `1fc4cf908bf9…` |
| `mXpcbqTUNQY` | `2fea247964d6…` | `8a705732b9b1…` | `6c2d7652bdcc…` | *(inexistente)* | `6a62ccfb3009…` |
| `7B2vRu406-U` | `fbaa2b45f4a7…` | `c0b8703d6d0b…` | `f95348f07b42…` | *(inexistente)* | `0ff48d1340a3…` |
| `Ro4nnNqespE` | `d25b86ed3563…` | `0feacbf4f86b…` | `2c9f547e4416…` | *(inexistente)* | `9f4cf66cc89f…` |
| `kMBW0GNq6Ks` | `8442c598213c…` | `08dfe0aed563…` | `5be56aa000b3…` | *(inexistente)* | `1120d4d3d6c1…` |
| `1fytcJJ9Xs8` | `4ec7bc8444df…` | `e3e65d27784b…` | `7145f910e020…` | *(inexistente)* | `639f7a131def…` |
| `glJ5X4ZkzAo` | `8331b82a4c56…` | `e31f8d949da6…` | `e7716e1fefd4…` | `bbee9f17614c…` | `849bf9419a3f…` |
| `HLzdOiQ_ztc` | `52e404d1d2b4…` | `cb024edc5b43…` | `5b27f3e966dc…` | `59735ee24b2d…` | `0dbb5c257f2f…` |
| `6CCI571-ljM` | `9516728b5109…` | `5a6fd611a9ff…` | `8c17326586fc…` | `4c97f4588696…` | `68dfae85ff5e…` |
| `NycV7du3p5Y` | `2518b99ad902…` | `7ed8b85437eb…` | `ffcec9781301…` | `543caac072f8…` | `3686a6abdd69…` |
| `7gQpMFTc-CI` | `f8af588684c2…` | `041983427922…` | `bdd392ef08a2…` | *(inexistente)* | `6572e4f5d28f…` |
| `EOmOsbkSYAw` | `49244639cdc7…` | `08c41ccd4313…` | `d39d14c1127d…` | *(inexistente)* | `3fd32a4749d7…` |
| `tqcLu2rKCo4` | `f1ec6a5b8e03…` | `7eb33179674d…` | `8d943c2736e6…` | *(inexistente)* | `0834b5e37685…` |
| `uO1TeH-Rf3A` | `4f53cda18c2b…` | `7d5af1552c6a…` | `699994f64cb7…` | *(inexistente)* | `6f7587842cbb…` |
| `ZuJYd46JjbI` | `14db04695082…` | `5c3bec3bcaeb…` | `49a6b3de50c8…` | *(inexistente)* | `06c7e4fce784…` |
| `MSyI-XWEyTI` | `52b87674c0c3…` | `25b3b5336ca2…` | `7a56dcd20ba4…` | *(inexistente)* | `37bafc825638…` |
| `M36w-rG8d2Q` | `8dc280442c28…` | `44a0d54ffb1c…` | `272aba028ca3…` | *(inexistente)* | `a51d44e07a40…` |
| `kGu9MzOIQjs` | `ff8f3c5163e5…` | `8daa841f7edd…` | `2031057a1b10…` | *(inexistente)* | `ecba43275f46…` |
| `-gb6Y5ix18c` | `f105432087b0…` | `9beb81f925a9…` | `006a3709dc1b…` | *(inexistente)* | `d306ed997e1e…` |
| `H2gQ63iyJw4` | `d8b656012f73…` | `2102e3751106…` | `74bc98ee8672…` | *(inexistente)* | `05886839d868…` |
| `JiM9rhFW990` | `152806584599…` | `f4afe11ce8d9…` | `eca54f93a8a6…` | *(inexistente)* | `2d77d9647ecf…` |

*(Hashes SHA-256 completos de 64 caracteres armazenados em `dados/cluster_malevola_redcast_consolidado.json`.)*
