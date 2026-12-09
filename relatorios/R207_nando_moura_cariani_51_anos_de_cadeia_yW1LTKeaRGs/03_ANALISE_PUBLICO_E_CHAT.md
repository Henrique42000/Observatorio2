# DOSSIE R207 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## CARIANI - 51 ANOS DE CADEIA | Canal: Nando Moura

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_yW1LTKeaRGs.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_yW1LTKeaRGs.json) | Hash: `1ba3a7a7e0716d9326816ad199071fba5605e19092d5fe1e5bd6bd65ea9aad8b`
* **Telemetria Forense:** [`dados/forense/forense_yW1LTKeaRGs.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_yW1LTKeaRGs.json) | Hash: `e02cbaf4563852e33b94a6581da3e537ff052f67e9d253225461874fcf2c6e5f`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 198,869 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 20,978 curtidas | Ratio Likes/Views: **10.55%** |
| **Comentários Processados** | 1,220 comentários auditados | |
| **Autores Únicos Identificados** | 1063 autores | |
| **Autores de Msg Única (Orgânicos)** | 959 (90%) | |
| **Taxa Global de Engajamento** | **11.162%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-10-30 11:56:16 → 2026-10-30 16:24:46 (268 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 3600 s |
| Janela de agregação | 3600 s |
| Buckets distintos | 6 |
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
* **Entropia de Caractere Media ($H_{char}$):** $3.732$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.01$ bits/token
* **Herdan's C Medio:** $0.976$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$):** **47 mensagens**
* **Mensagens Organicas Estimadas:** 1046

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 1156 | **Textos Unicos:** 1155
* **Pares Jaccard Confirmados (J >= 0,75):** 99
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 8


**Scripts Suspeitos:**
| Script | Ocorr. | Autores |
| :--- | :---: | :---: |
| *""Mas quem poderia imaginar..."...."* | 8x | 8 autores |
| *"Eu quero, eu posso!..."* | 3x | 3 autores |
| *"Pequenos erros privados..."* | 3x | 3 autores |
| *"Mas veja bem......."* | 2x | 2 autores |
| *""say my name"..."* | 2x | 2 autores |
| *"Heisenberg..."* | 2x | 2 autores |
| *"Whey Protein de cocainaaaaaaaaaaaa..."* | 2x | 2 autores |
| *"😂😂😂😂😂😂😂👏👏👏👏👏👏👏👏👏👏..."* | 2x | 1 autores |


### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 23**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@NandoMouraOficial** | 50.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@wagnerschiavon5155** | 51.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@zonacinzentacortes** | 55.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@Gorillaverde** | 50.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@MR.CL0WN777** | 60.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@GabrielSouza-yh4rs** | 54.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@user-pz6jh** | 66.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@reebotmind3327** | 61.0 | 3 | Militância Coordenada | 📌 Registrado |
| **@As-Caretas-do-Nando** | 72.0 | 2 | Militância Coordenada | ⚠️ Monitorado |
| **@erikgaspar1802** | 63.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@RicCG87** | 25.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@adeilsondias-e9g** | 56.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@ArthurOliveira-ti7jj** | 70.0 | 1 | Militância Coordenada | ⚠️ Monitorado |
| **@igorbarbosa7008** | 54.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@ivonelphantomlord2989** | 54.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@Costapersonal** | 53.0 | 4 | Militância Coordenada | 📌 Registrado |
| **@lmsf7258** | 60.0 | 2 | Militância Coordenada | 📌 Registrado |
| **@carolpd20** | 23.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@opiumtacante** | 85.0 | 1 | Militância Coordenada | ⚠️ Monitorado |
| **@NeferpitouUu** | 54.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@GabrielSantos-rg5rl** | 51.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@Meoow05** | 68.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@Lloyd·Water·GooÐ** | 15.0 | 1 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@RuthGonçalves-w6q` | 9 | 3.801 | 11% |
| `@Comentaristadecomentarios` | 9 | 4.088 | 11% |
| `@Lucas_Melero` | 5 | 3.682 | 0% |
| `@agropesca-jacare-c3f` | 5 | 3.443 | 40% |
| `@emanoel4497` | 5 | 3.565 | 20% |

**Total de Perfis Suspeitos (alto volume + baixa diversidade):** 16

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** 0
* **Nos na Rede (autores):** 0
* **Arestas (participacoes):** 0

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* **`T0019`** (Influence Bots / Controlled Accounts) — **CRÍTICO 99%**
  * Evidencia: 16 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |
| :--- | :---: | :---: | :---: |
| **16 perfis com comportamento suspeito (volume alto + single-topic > 70%)** | I | C | C |
| **47 mensagens com entropia char < 2.2 bits (4.1% do corpus)** | I | I | C |
| **Escores de Inconsistencia** | **2** | **1** | **0** |
| **Classificacao / Veredito** | 2 | 1 | 🟢 **VENCEDORA** |

**Conclusao Forense:** Hipotese vencedora: **H3: Operação de Influência Coordenada (CIB / Astroturfing) (81%)**

> ⚠️ **Veredito reconciliado na §10.8.** A matriz acima usa apenas duas evidências (E3 e E5) e é vencida por H3 por *ausência* de inconsistências, não por força probatória. A auditoria da base bruta mostra que: (a) as 47 "mensagens sintéticas" são risadas, emojis e interjeições curtas — a de menor entropia é "Sim", do próprio Nando Moura; (b) 13 dos 16 "perfis suspeitos" publicaram ≤ 2 mensagens e apenas 4 têm single-topic > 70%; (c) não há scripts coordenados confirmados, arestas de rede ou frases coordenadas. **Veredito pericial: H1 — Reação Popular Orgânica e Espontânea**, com a ressalva de que "orgânica" significa ausência de aparato de coordenação, não ausência de enquadramento. Ver §9.5 e §10.8.


---

## 9. Catálogo de Atores Relevantes da Audiência — Priorização Forense

Esta seção responde a quatro perguntas separadas, que o número agregado de "1.214 comentários" esconde: **quem fala, quem é recompensado, quem está organizado e quem não está.** A ordem importa. O catálogo começa pelas contas que o Observatório já monitora, passa pelos autores de maior volume, pelas autoridades de engajamento, pela origem da audiência e termina na auditoria dos 16 perfis que o Motor V2 classificou como suspeitos — porque essa é a única parte do dossiê em que o instrumento automático erra de forma demonstrável.

### 9.0 Régua declarada, fontes e limites

| Fonte | Arquivo | O que fornece | Limite conhecido |
| :--- | :--- | :--- | :--- |
| **Corpus de comentários** | [`dados/comments/comments_yW1LTKeaRGs.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_yW1LTKeaRGs.json) | 1.214 mensagens de 1.063 autores (o vídeo declara 1.220) | Sem live chat (o vídeo não é live nem estreia); resolução temporal relativa; 21 mensagens com texto vazio |
| **Telemetria forense** | [`dados/forense/forense_yW1LTKeaRGs.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_yW1LTKeaRGs.json) | Entropia, near-duplicates, profiling, grafo, DISARM, ACH | Herda os filtros e limiares do motor; auditado em §9.5 |
| **Cadastro de audiência** | `dados/banco_perfis_audiencia.db` (83.918 perfis, atualizado em 30/10/2026 19:26) | Arquétipo, canais frequentados, histórico agregado por autor | Agregado por autor, não por vídeo; o campo `polo_politico` foi declarado não confiável pela errata de 04/10/2026 |
| **Vídeo de comparação** | [`dados/comments/comments_Gqc1rQtzWUk.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_Gqc1rQtzWUk.json) | 12.734 mensagens de 6.918 autores (debate Band, R206) | Universo diferente: live de 6h, audiência nacional, não a base de um canal |

**Três avisos de leitura, antes de qualquer número:**

1. **O campo `is_reply` está saturado.** As 1.214 mensagens vêm marcadas como resposta (`is_reply = true`) no arquivo de coleta, inclusive as que claramente iniciam conversa. A árvore de respostas é, portanto, inutilizável neste objeto — nenhuma conclusão desta seção depende dela. É a mesma limitação já registrada no dossiê R197 e não foi corrigida porque a correção exigiria mudar o coletor (fora do escopo autorizado).
2. **O tempo é relativo, não absoluto.** 1.098 mensagens têm resolução de 3.600 s e 116 têm resolução de 60 s, todas derivadas de rótulos do tipo "4 hours ago" ancorados no instante da captura (30/10/2026 16:25:51 BRT). Nenhuma delas pode ser sincronizada ao segundo com a fala — ver §10.7.
3. **"Curtida" aqui é curtida no comentário, não no vídeo.** O vídeo tem 20.978 likes; os 1.214 comentários somam 11.831 curtidas recebidas. São métricas distintas e não devem ser somadas.

---

### 9.1 Grupo A — as 23 contas da watchlist presentes no vídeo

O cruzamento entre os autores do vídeo e a base de contas monitoradas do Observatório retornou **23 contas**, que publicaram **35 mensagens (2,9% do corpus)** e receberam **355 curtidas (3,0% do total)**. O IMC médio do grupo é 54,3.

| # | Autor | IMC | Msgs aqui | Curtidas | Rótulo legado |
| :---: | :--- | ---: | ---: | ---: | :--- |
| 1 | `@NandoMouraOficial` | 50,0 | 2 | 138 | Militância Coordenada |
| 2 | `@Costapersonal` | 53,0 | 4 | 169 | Militância Coordenada |
| 3 | `@reebotmind3327` | 61,0 | 3 | 2 | Militância Coordenada |
| 4 | `@As-Caretas-do-Nando` | 72,0 | 2 | 0 | Militância Coordenada |
| 5 | `@zonacinzentacortes` | 55,0 | 2 | 0 | Militância Coordenada |
| 6 | `@Gorillaverde` | 50,0 | 2 | 1 | Militância Coordenada |
| 7 | `@GabrielSouza-yh4rs` | 54,0 | 2 | 0 | Militância Coordenada |
| 8 | `@user-pz6jh` | 66,0 | 2 | 0 | Militância Coordenada |
| 9 | `@lmsf7258` | 60,0 | 2 | 0 | Militância Coordenada |
| 10 | `@RicCG87` | 25,0 | 1 | 0 | Militância Coordenada |
| — | *demais 13 contas* | 15,0–85,0 | 1 cada | 45 | Militância Coordenada |
| — | **Total** | **54,3 (média)** | **35** | **355** | — |

**O que esse grupo faz, e o que ele não faz.** As 23 contas não operam como um bloco: publicam entre uma e quatro mensagens, em registro temático e não promocional, e a conta de maior alcance é o próprio dono do canal. `@Costapersonal` é o caso mais expressivo — quatro mensagens, 169 curtidas, incluindo *"Crackiani Heisenberg"* (10 curtidas) e *"Aquele whey de gesso ralado me deixou doidão"* (122 curtidas). `@reebotmind3327` argumenta, não replica: *"Isso é mais normal do que você pensa cara. Você pode pensar de maneira lógica, mas criminosos são cegos por poder, dinheiro, seja o que for"*. `@As-Caretas-do-Nando` responde a uma crítica ao canal com *"Sempre esteve normal: descendo o pau em político como deve ser."*

**Duas ressalvas que impedem tratar o rótulo como prova:**

* **O rótulo "Militância Coordenada" é legado e uniforme.** Todas as 23 contas carregam exatamente o mesmo status, com `polo` vazio. A errata de 04/10/2026 já estabeleceu que o campo de polo da base era derivado de uma única substring e foi corrigido em 621 contas; o status de certeza herdado não foi revalidado. Neste dossiê, ele é tratado como **procedência cadastral**, não como diagnóstico.
* **O dono do canal está na lista.** `@NandoMouraOficial` figura como conta monitorada e é, no vídeo, o autor do comentário fixado (o convite ao grupo de WhatsApp, com 103 curtidas) e de uma única resposta de uma palavra: *"Sim"* (35 curtidas). Uma watchlist que inclui o próprio anfitrião não pode ser lida como lista de adversários — ela é, antes, um cadastro de atores relevantes.

---

### 9.2 Grupo B — volume: quem mais escreve não é quem mais spammeia

O motor chama de "Top Spammers" os cinco autores de maior volume. A inspeção integral das mensagens mostra que o nome é impróprio: nenhum deles divulga produto, link ou campanha, e todos têm entropia alta (3,44–4,09 bits/char), ou seja, escrevem texto variado.

| Autor | Msgs | Curtidas | Entropia char | Single-topic | O que realmente faz |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `@RuthGonçalves-w6q` | 9 | 0 | 3,801 | 11% | Indignação moral em série ("drogas destrói famílias", "tem que pegar o dinheiro e dar pra tratamento") |
| `@Comentaristadecomentarios` | 9 | 10 | 4,088 | 11% | Discussão política com outros comentaristas, tom de réplica |
| `@Lucas_Melero` | 5 | 74 | 3,682 | 0% | Piadas sobre Breaking Bad ("Ele parece a Lídia de Breaking Bad") |
| `@agropesca-jacare-c3f` | 5 | 106 | 3,443 | 40% | Ironia política ("Não se pode mais traficar, diz o pai conservador e do bem") |
| `@emanoel4497` | 5 | 21 | 3,565 | 20% | Especulação sobre a briga antiga de Cariani e piadas |

Os oito maiores volumes somam **45 mensagens (3,7% do corpus)**. Não há, portanto, flooding por volume: a curva é plana e o teto é de nove mensagens por autor em um universo de 1.063. A concentração real deste arquivo não está no volume — está nas curtidas recebidas (§10.4).

---

### 9.3 Grupo C — autoridades de engajamento: a audiência premeia o one-liner

| # | Autor | Msgs | Curtidas recebidas | Natureza da mensagem mais curtida |
| :---: | :--- | ---: | ---: | :--- |
| 1 | `@gabrielgoncalvesmoreira4431` | 1 | 2.100 | Piada sobre suplemento |
| 2 | `@fut5262` | 1 | 1.100 | Elogio meta ao canal ("voltou ao normal") |
| 3 | `@nityachannel` | 1 | 804 | Ironia sobre a tese de perseguição |
| 4 | `@lucianocardoso1335` | 1 | 685 | Meme ("Whey Protein de Cocaína") |
| 5 | `@Hades-zIiy` | 2 | 641 | Piada sobre academia |
| 6 | `@Boss67gt` | 1 | 597 | Piada sobre café da manhã na cadeia |
| 7 | `@Tsso-A` | 1 | 423 | Piada ("não sabia que ele era personal trainer") |
| 8 | `@regisonrabelo` | 1 | 404 | Piada política ("candidato perfeito") |
| 9 | `@lucianoferreira6766` | 1 | 346 | Condenação moral genérica ("quando um picareta diz...") |
| 10 | `@Mark0wiscz` | 3 | 227 | Crítica ao canal ("vc mudou muito") |

**Nove dos dez escreveram uma única mensagem.** Não existe, neste arquivo, líder de opinião da audiência: existe uma loteria de uma frase. O comentário mais curtido (2.100) é uma piada sobre o negócio de suplementos; o segundo (1.100) é um elogio ao canal; o terceiro (804) é a ironia que melhor resume o veredito da seção. A autoridade de engajamento não é argumentativa — é cômica.

---

### 9.4 Grupo D — origem, fidelidade e a ponte que não existe

O cadastro de audiência permite situar os 1.063 autores deste vídeo no histórico agregado do Observatório.

| Arquétipo (modelo do Observatório) | Autores | % |
| :--- | ---: | ---: |
| 💬 Espectador Esporádico / Casual | 723 | 68,0% |
| 🛡️ Fã Devoto / Monobolha | 222 | 20,9% |
| 📢 Super-Comentarista Comunitário | 43 | 4,0% |
| 🌐 Espectador Transversal / Debate Público | 43 | 4,0% |
| 🤖 Militante Coordenado / Watchlist | 20 | 1,9% |
| ⚔️ Invasor de Bolha / Crítico Cross-Canal | 12 | 1,1% |
| **Total** | **1.063** | **100%** |

| Canal predominante do autor | Autores | % |
| :--- | ---: | ---: |
| **Nando Moura** | **931** | **87,6%** |
| Arthur Petry | 49 | 4,6% |
| 3 Irmãos Podcast | 36 | 3,4% |
| Flow Podcast | 19 | 1,8% |
| Inteligência Ltda | 7 | 0,7% |
| Band Jornalismo | 4 | 0,4% |
| luideverso | 3 | 0,3% |
| MBL — Movimento Brasil Livre | 2 | 0,2% |

**Fidelidade:** 833 autores (78,4%) comentam em um único canal; 71 (6,7%) frequentam três ou mais. A mediana é de **1 vídeo** e **1 canal** por autor; o máximo é 13 vídeos e 8 canais. A audiência do R207 é, portanto, uma **monobolha com franja transversal**, não uma amostra do debate público.

**A ponte com o debate da Band não existe.** Dos 1.063 autores do R207, apenas **6** também comentaram no debate presidencial do 2º turno (R206) — 0,56% desta audiência e 0,09% dos 6.918 autores daquele arquivo. São eles:

| Autor | No R207 | No R206 |
| :--- | :--- | :--- |
| `@lucascarniel7439` | "Anidrol ❌ Madrigal ✅", "Cariani Pinkman" | "Lula criticando o Einstein onde salvou a vida dele", "A plateia a favor do petista" |
| `@imerato3053` | "Lembra de alguém...? Nah, só coincidência" | "A plateia do Lula ficou gritando 'mito mito'?", "Renan é outro com público esquisito" |
| `@thalezz` | "Só me lembro da substância puríssima: Cloreto de Sódio" | "Band Comprada" |
| `@gabriellima5236` | "Quando o cara mete um: 'Quem me conhece sabe'... Desconfie" | "Isso foi armado, nesse áudio aí o Vorcaro já tava preso" |
| `@cleberigor-uh1ep` | "O mais engraçado de tudo é o Nando não dizer que isso é perseguição política" | "Sua vida melhorou em que com Lula?" |
| `@Luukzmithv` | "Isso que dá declarar voto no mito" | "O Lula disse que se tiver um quarto mandato o Brasil vai acabar" |

Os seis são eleitores de direita que circulam entre um canal de oposição e a transmissão de um debate nacional. Não são "invasores de bolha" no sentido de militância adversária: são a mesma família ideológica em dois palcos. **Não há evidência, nos dados, de que a audiência do debate tenha migrado para este vídeo** — e essa ausência é um achado, não um vazio: o vídeo não foi um evento de alcance nacional, foi um evento interno de base.

---

### 9.5 Grupo E — auditoria dos 16 "perfis suspeitos" do Motor V2

O Volume 03 automático afirma que há **16 perfis com alto volume e baixa diversidade léxica** e usa essa contagem para acionar a tática `T0019` (Influence Bots) com **99% de certeza**. A auditoria da base bruta não sustenta a descrição. A tabela abaixo é a lista completa, com os campos originais do motor:

| Autor | Msgs | H_char | Single-topic | Cadastrado? |
| :--- | ---: | ---: | ---: | :---: |
| `@Gorillaverde` | 2 | 2,229 | 1,00 | Sim |
| `@RafaelSantosmusic850` | 2 | 0,000 | 1,00 | Não |
| `@PercursoemDireito` | 2 | 1,680 | 1,00 | Não |
| `@RICK8307` | 2 | 0,974 | 1,00 | Não |
| `@lucasrosabatista2190` | 3 | 1,938 | 0,67 | Não |
| `@NandoMouraOficial` | 2 | 3,307 | 0,50 | Sim |
| `@fernandoharo5634` | 2 | 1,947 | 0,50 | Não |
| `@As-Caretas-do-Nando` | 2 | 3,329 | 0,50 | Sim |
| `@NewtonEduardo-z6d` | 2 | 1,686 | 0,50 | Não |
| `@lmsf7258` | 2 | 3,600 | 0,50 | Sim |
| `@orlandosbfz` | 2 | 1,861 | 0,50 | Não |
| `@reebotmind3327` | 3 | 4,017 | 0,33 | Sim |
| `@Costapersonal` | 4 | 3,800 | 0,25 | Sim |
| `@zonacinzentacortes` | 2 | 3,859 | 0,00 | Sim |
| `@GabrielSouza-yh4rs` | 2 | 4,202 | 0,00 | Sim |
| `@user-pz6jh` | 2 | 4,278 | 0,00 | Sim |

**Três números desmontam a descrição do motor:**

* **13 dos 16 autores publicaram duas mensagens ou menos.** Não há "alto volume" em lugar nenhum: o teto do grupo é quatro mensagens (`@Costapersonal`), em um vídeo com 1.214 comentários.
* **Apenas 4 dos 16 têm single-topic acima de 70%.** A frase "single-topic ratio > 70%" do Volume 03 descreve 4 casos, não 16.
* **Nenhum dos 16 satisfaz a regra que o próprio motor declara.** Em `scripts/motor_forense_v2.py:865`, a condição de suspeita é `(msgs >= 5 e single_topic > 0.7) ou H_char < 2.0 ou autor na base de contas`. Neste corpus, **12 dos 16 foram marcados exclusivamente por pertencerem à watchlist ou por entropia baixa** — e os dois critérios são circulares ou artefatuais (ver abaixo).

**A circularidade.** A base de contas monitoradas entra como *input* da suspeita e volta como *confirmação* da tática `T0019`. Como o grau de certeza é aritmético — `min(99, 65 + 4 × N)` em `scripts/motor_forense_v2.py:1032`, que com N = 16 resulta em 99% —, o "CRÍTICO 99%" mede o tamanho da lista, não a força da evidência. O mesmo vale para o `T0016` (Flooding): o motor só o emite quando as mensagens sintéticas passam de 5% do corpus; aqui são 3,9%, e ele corretamente não foi emitido.

**O artefato da entropia.** O limiar `H_char < 2,2 bits` é aplicado a textos com mais de 5 caracteres (o motor descarta os menores). Recálculo independente sobre os 1.185 textos elegíveis reproduz exatamente as **47 mensagens** apontadas — e a inspeção integral dessas 47 revela o que elas são:

| Tipo de mensagem com H_char < 2,2 | Quantidade |
| :--- | ---: |
| Sequências de risada (`kkkk...`, `HAHAHA...`) | 12 |
| Emojis repetidos (`😂😂😂`) | 9 |
| Mensagens curtas de até 10 caracteres (`Sim`, `up`, `top`) | 14 |
| Mistos de risada, emoji e marcação de tempo (`8:18 😂😂😂`) | 12 |
| **Textos argumentativos** | **0** |

A mensagem de menor entropia do corpus é **"Sim"**, publicada pelo próprio Nando Moura (35 curtidas). A segunda é **"KKKKKKKKKKKKKKKKKKK"**. Nenhuma é bot: entropia por caractere é matematicamente limitada pelo comprimento da string e pelo tamanho do alfabeto efetivamente usado — uma sequência de 19 "K" tem entropia zero por construção. O indicador mede *repetição de caractere*, e repetição de caractere é o que uma risada é.

**Os 8 "scripts suspeitos" são bordões do próprio vídeo.** O motor reporta 8 grupos com Jaccard ≥ 0,75 e **zero** scripts confirmados. Todos os oito são citações de falas do narrador ou piadas de cultura pop, e em todos a razão autores/ocorrências é 1,0 — isto é, **cada autor disse a frase uma única vez**, assinatura de contágio de meme, não de coordenação (coordenação exige repetição pelo mesmo conjunto de contas):

| "Script" detectado | Ocorr. | Autores | Razão | Origem |
| :--- | ---: | ---: | ---: | :--- |
| "Mas quem poderia imaginar..." | 8 | 8 | 1,00 | Bordão do vídeo |
| "Eu quero, eu posso!" | 3 | 3 | 1,00 | Fala de Cariani reproduzida por Nando |
| "Pequenos erros privados" | 3 | 3 | 1,00 | Fala de Cariani |
| "Mas veja bem......." | 2 | 2 | 1,00 | Bordão do narrador |
| "say my name" | 2 | 2 | 1,00 | Referência a Breaking Bad |
| "Heisenberg" | 2 | 2 | 1,00 | Referência a Breaking Bad |
| "Whey Protein de cocainaaaaaaaaaaaa" | 2 | 2 | 1,00 | Meme de Dilera |
| "😂😂😂😂😂😂😂👏👏👏..." | 2 | 1 | 0,50 | Emoji |

A contagem total de bordões é ainda maior do que a dos grupos detectados: "quem poderia imaginar" aparece em **13** mensagens, "Heisenberg" em **15**, "whey" em **26**, "eu quero, eu posso" em **9**, "pequenos erros" em **6** e "veja bem" em **7**. A audiência não está coordenando palavras de ordem — está repetindo os tiques verbais de quem narra. É a definição operacional de meme, não de astroturfing.

---

### 9.6 Priorização operacional

| Prioridade | Ator | Por que importa | Status |
| :---: | :--- | :--- | :--- |
| **P1** | `@NandoMouraOficial` | Único ator com autoridade real na seção: comentário fixado comercial, resposta de uma palavra, 138 curtidas em duas mensagens | 📌 Registrar como voz do canal, não como "militância" |
| **P2** | `@nityachannel` | Comentário de 804 curtidas que resume o veredito da audiência por ironia ("doce homem inocente que tá sendo perseguido") | 📌 Manter no radar de humor político |
| **P3** | `@ZoroEspadachim-f1k` | Defesa autêntica mais curtida do corpus (18 curtidas), ainda assim hesitante | 📌 Único defensor com alcance |
| **P4** | `@ruubronegro2010`, `@mandipaiva.2`, `@thiagofreitas7142`, `@williannaugusto` | As quatro únicas mensagens que discutem o mérito jurídico com algum rigor; somam 12 curtidas | 📌 Amostra do debate possível, não do debate real |
| **P5** | 6 autores com presença no R206 | Ponte real (e estreita) entre a base de Nando e o debate nacional | 📌 Monitorar em eleições |
| **P6** | 16 perfis marcados pelo motor | Falsos positivos demonstrados em §9.5 | ⚠️ Rebaixar; não usar como prova de T0019 |

**Conclusão da seção 9.** A audiência do R207 não tem aparato de coordenação, não tem líder de opinião e não tem exército de repetição. Tem **um canal, um bordão e uma piada** — e é isso que a watchlist, lida sem auditoria, transforma em "16 bots".

---

## 10. Inclinação Política e Comportamento do Público

Responder *para onde a audiência pende* não é contar quem xingou Cariani: é medir **que posição a seção organiza, com que intensidade, o que ela recompensa e o que ela ignora.** Esta seção usa três instrumentos automáticos sobre as 1.214 mensagens, um quarto manual de adjudicação e fecha com a reconciliação do veredito ACH do motor. O resultado contraria a leitura superficial: a audiência é **majoritariamente contrária a Cariani, mas o que ela mais premia não é a condenação — é a piada.** E a tese central do vídeo, a de que o público de Cariani não lê o processo, aplica-se com precisão incômoda a este público.

### 10.0 Régua declarada dos instrumentos

| # | Instrumento | Base | O que mede | Limite conhecido |
| :---: | :--- | :--- | :--- | :--- |
| **I1** | Léxico-temático | 1.214 mensagens normalizadas (NFKD, sem acento, minúsculas) | Quantas mensagens **citam** cada tema e quantas curtidas o tema acumula | Conta *menção*, não *posição*: uma frase pode citar "inocente" para zombar da inocência |
| **I2** | Eixos direcionais | 6 eixos declarados, multirrótulo | Presença simultânea de posições na mesma mensagem | Por construção as linhas **excedem** 1.214 — não é partição |
| **I3** | Classificador primário | Partição exclusiva: `IRONIA_MEME` / `PRO_CONDENAÇÃO` / `DEFESA_VÍTIMA` / `ANTISSISTEMA` / `CRÍTICA_CANAL` / `ELOGIO_CANAL` / `AMBÍGUO` / `NÃO CLASSIFICADO` | Registro dominante de cada mensagem | Empata quando dois eixos têm a mesma contagem e cai em `AMBÍGUO`; ironia e defesa compartilham o mesmo vocabulário |
| **I4** | Adjudicação manual | Leitura integral do balde lexical de defesa (47 mensagens) | Recupera o que I1–I3 perdem: sarcasmo, uso colateral do termo, pedido fora de assunto | É leitura de analista, não métrica — por isso **as mensagens adjudicadas estão transcritas** |

> ⚠️ **Por que I4 é obrigatória aqui:** o léxico de "inocência/perseguição" tem 47 mensagens e 866 curtidas. Lido ao pé da letra, sugeriria uma audiência dividida. A leitura integral mostra que **23 dessas 47 mensagens (818 das 866 curtidas) são ironia** — incluindo a terceira mais curtida do vídeo. A régua não distingue quem defende de quem zomba; o analista, sim.

---

### 10.1 Mapa temático da seção (I1)

| Tema (léxico no probe `tmp_probe/analise_publico_r207.py`) | Mensagens | % das 1.214 | Curtidas | % das 11.831 | Curtidas/msg |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Meme / suplemento / persona** | **128** | **10,5%** | **5.332** | **45,1%** | **41,66** |
| **Culpa / "sabia" / quadrilha** | **104** | **8,6%** | **3.989** | **33,7%** | **38,36** |
| Inocência / perseguição | 47 | 3,9% | 866 | 7,3% | 18,43 |
| Meta-canal / Nando | 166 | 13,7% | 1.808 | 15,3% | 10,89 |
| Anti-sistema / STF / política | 103 | 8,5% | 747 | 6,3% | 7,25 |
| **Substância do processo** | **75** | **6,2%** | **265** | **2,2%** | **3,53** |
| Felipe Neto (piada recorrente) | 6 | 0,5% | 5 | 0,0% | 0,83 |

**Três leituras deste painel, e as três são contra-intuitivas:**

1. **A moeda da seção é a piada, não a condenação.** O eixo meme/suplemento/persona ocupa 10,5% das mensagens e captura **45,1% de todas as curtidas**, com densidade de 41,7 curtidas por mensagem. É a maior densidade do painel entre os temas com massa relevante.
2. **O núcleo factual do vídeo é o tema mais ignorado.** As 75 mensagens que mencionam MP, processo, AstraZeneca, fenacetina ou as 12 toneladas somam **2,2% das curtidas** — densidade de 3,53, quase **12 vezes menor** que a do meme. O assunto do vídeo não é o assunto da audiência.
3. **"Inocência/perseguição" é vocabulário, não posição.** As 47 mensagens do tema incluem a ironia de 804 curtidas; a adjudicação de §10.3 mostra que apenas 10 são defesa autêntica.

---

### 10.2 Posicionamento por eixo (I2 — multirrótulo)

| Eixo declarado | Mensagens | % do corpus | Curtidas | % das curtidas | Densidade |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **IRONIA_MEME** | **233** | **19,2%** | **5.305** | **44,8%** | 22,77 |
| **PRO_CONDENAÇÃO** | **102** | **8,4%** | **3.517** | **29,7%** | 34,48 |
| DEFESA_VÍTIMA | 40 | 3,3% | 862 | 7,3% | 21,55 |
| ANTISSISTEMA | 103 | 8,5% | 747 | 6,3% | 7,25 |
| CRÍTICA_CANAL | 4 | 0,3% | 221 | 1,9% | 55,25 |
| ELOGIO_CANAL | 2 | 0,2% | 1.100 | 9,3% | 550,00 |

**Como ler esta tabela.** Ironia e condenação são os dois eixos que carregam o arquivo, e eles não são mutuamente exclusivos: a maior parte das piadas **também** condena Cariani. O eixo antissistema (STF, governo, "ditadura") existe, mas é periférico em engajamento: 8,5% das mensagens e 6,3% das curtidas. E o eixo de elogio ao canal tem densidade de 550 curtidas por mensagem — número que só existe porque são **duas** mensagens, uma delas com 1.100 curtidas; densidade com n = 2 não deve ser lida como tendência.

Dois alertas de medição, ambos verificados:

* **A densidade de PRO_CONDENAÇÃO está inflada por uma piada.** O comentário mais curtido do vídeo (2.100) — *"Bizarro, 04 anos comprando da loja do cara, e ate hoje não sabia que ele é envolvido com suplementos"* — contém a palavra "sabia" e entra no eixo como condenação, quando é humor. O eixo mede vocabulário, não intenção.
* **A ironia contamina a defesa.** "Perseguição política" é expressão usada por defensores sinceros e por zombadores; só a leitura manual separa os dois campos (§10.3).

---

### 10.3 Domínio retórico (I3) e o tamanho real da defesa (I4)

| Classe primária (I3) | Mensagens | % | Curtidas | % |
| :--- | ---: | ---: | ---: | ---: |
| NÃO CLASSIFICADO (frases curtas sem eixo) | 805 | 66,3% | 2.633 | 22,3% |
| **IRONIA_MEME** | **218** | **18,0%** | **3.005** | **25,4%** |
| PRO_CONDENAÇÃO | 62 | 5,1% | 1.012 | 8,6% |
| ANTISSISTEMA | 61 | 5,0% | 693 | 5,9% |
| AMBÍGUO (empate entre eixos) | 41 | 3,4% | 2.330 | 19,7% |
| DEFESA_VÍTIMA | 21 | 1,7% | 837 | 7,1% |
| CRÍTICA_CANAL | 4 | 0,3% | 221 | 1,9% |
| ELOGIO_CANAL | 2 | 0,2% | 1.100 | 9,3% |

**A partição exclusiva não resolve o problema da ironia** — as 21 mensagens classificadas como defesa ainda misturam defensores e zombadores. A adjudicação manual das 47 mensagens do balde lexical fecha a conta:

| Categoria (I4) | Mensagens | Curtidas | Exemplo |
| :--- | ---: | ---: | :--- |
| **Defesa autêntica** (afirma inocência ou injustiça sem sarcasmo) | **10** | **23** | "Acredito que ele seja inocente pq quem deve sempre sai correndo." |
| **Ironia / zombaria da tese de perseguição** | **23** | **818** | "O brasileiro já elegeu ele como um doce homem inocente que tá sendo perseguido..." |
| Uso do termo em outro assunto (boicote, Álvaro Borba, Jair, Felipe Neto) | 6 | 23 | "Nando, fale sobre o boicote aos eleitores de esquerda." |
| Dúvida, garantismo ou crítica dirigida ao Nando | 6 | 1 | "Cuidado nando, todo mundo é inocente até que se prove ao contrário." |
| Especulação processual neutra | 1 | 0 | "A impressão que dá é que a sócia dele entregou tudo pra ser absolvida..." |
| Tese processual defensiva | 1 | 1 | "Em direito, quando se pede a absolvição de um se extende ao outro!" |
| **Total** | **47** | **866** | — |

**A defesa autêntica é 0,82% do corpus e 0,19% das curtidas.** São dez mensagens, 23 curtidas somadas, e nenhuma delas passa de 18 curtidas. A lista completa:

| Autor | Curtidas | Verbatim |
| :--- | ---: | :--- |
| `@ZoroEspadachim-f1k` | 18 | "Nunca gostei do Cariani, mas não sei dizer se é cortina de fumaça. Acredito que ele seja inocente pq quem deve sempre sai correndo." |
| `@marcodemarco-abc` | 2 | "Ele é inocente." |
| `@alexandrehodgson6326` | 1 | "Eu acho que ele é inocente e mesmo que seja culpado eu sou a favor da legalização de todas as drogas." |
| `@IgorFalchettiOficial` | 1 | "É da mesma acusação que já teve no passado, ele disse que foi vítima e tem várias provas. Todos sabemos que nada vai acontecer!" |
| `@MundoArtificialAi` | 1 | "Renato Cariani é inocente até que provem ao contrario. Não adianta vir com essa Nando. Depois reclama de Justiça" |
| `@VASCO-LOGICO` | 0 | "até que se prove e confirme o caso eu não vou julgar o cara" |
| `@JalimRabeiDaSilva` | 0 | "Cariani não é culpado de nada" |
| `@umnovodia767` | 0 | "se ele for condenado acredito que vai ser uma grande injustiça. E é Pfizer não Astrazeneca." |
| `@ezequiel4342` | 0 | "Cariani é inocente" |
| `@RiviaCS` | 0 | "realmente espero e acho que ele foi vitima, mas to pensando aqui..." |

**Veredito de inclinação — §10.3.** A seção é **condenatória por margem ampla e humorística na forma**: 29,7% das curtidas estão em mensagens de condenação e 44,8% em mensagens de registro irônico, contra 0,19% em defesa autêntica. A audiência não está dividida; está **convencida e entretida**. E a piada que mais se espalhou (804 curtidas) é justamente a que zomba da tese de perseguição — o argumento que Cariani e seus aliados usam fora do vídeo.

---

### 10.4 A oligarquia de curtidas e o custo de argumentar

| Concentração | Curtidas | % das 11.831 |
| :--- | ---: | ---: |
| Top 1 mensagem | 2.100 | 17,7% |
| Top 5 mensagens | 5.321 | 45,0% |
| Top 10 mensagens | 7.312 | 61,8% |
| Top 21 mensagens (as que têm ≥ 100 curtidas) | 8.863 | 74,9% |
| Top 50 mensagens | 10.195 | 86,2% |

**21 mensagens — 1,7% do corpus — concentram três quartos de todas as curtidas.** E 680 mensagens (56,0%) não receberam nenhuma. O arquivo tem uma cauda longa de silêncio e uma cabeça curta de consenso cômico:

| # | Curtidas | Autor | Verbatim (trecho) | Adjudicação |
| :---: | ---: | :--- | :--- | :--- |
| 1 | 2.100 | `@gabrielgoncalvesmoreira4431` | "Bizarro, 04 anos comprando da loja do cara, e ate hoje não sabia que ele é envolvido com suplementos" | Piada sobre suplemento |
| 2 | 1.100 | `@fut5262` | "Graças a Deus que esse canal voltou ao normal." | Elogio meta ao canal |
| 3 | 804 | `@nityachannel` | "O brasileiro já elegeu ele como um doce homem inocente que tá sendo perseguido..." | Ironia sobre perseguição |
| 4 | 685 | `@lucianocardoso1335` | "WHEY PROTEIN DE COCAINAAAAAAAAAAAAAAAAAA" - Dilera | Meme |
| 5 | 632 | `@Hades-zIiy` | "Já treinei na academia do Cariani e só agora entendi..." | Piada sobre academia |
| 6 | 597 | `@Boss67gt` | "Na cadeia, pedindo o café-da-manhã..." | Piada carcerária |
| 7 | 423 | `@Tsso-A` | "Eu já fui cliente do Cariani, mas não sabia que ele era personal trainer." | Piada |
| 8 | 404 | `@regisonrabelo` | "Temos agora o candidato perfeito para as próximas eleições..." | Piada política |
| 9 | 346 | `@lucianoferreira6766` | "Quando um picareta diz. 'pra quem me conhece sabe que eu não sou assim'. Desconfie." | Condenação moral |
| 10 | 221 | `@Mark0wiscz` | "Eu te acompanha desde a queda do império Otomano Nando, e digo que vc mudou muito." | Crítica meta ao canal |

**Nove das dez mensagens mais curtidas são piadas ou comentários sobre o canal. Só uma (a nona) é condenação moral direta.** O argumento mais bem posicionado do corpus — *"O certo é aguardar a sentença e o trânsito em julgado. O ministério público pedir a condenação de alguém é algo corriqueiro"* (`@ruubronegro2010`) — tem **6 curtidas**, 350 vezes menos que a piada do suplemento.

---

### 10.5 O núcleo factual ignorado — e a profecia do próprio narrador

Aos 05:56 do vídeo, Nando diz que o público de Cariani *"não vai pesquisar processo, não vai ler alegações finais, não vai ver o conjunto probatório, só vai ver a versão dele"*. A seção de comentários do próprio vídeo de Nando confirma o mecanismo, com outra vítima:

* **75 mensagens (6,2%)** mencionam qualquer termo do processo — MP, promotor, juiz, justiça, processo, alegações, AstraZeneca, 51 anos, 12 toneladas, fenacetina, Anidrol, ácido bórico ou R$ 2,4 milhões.
* Dessas, a maioria é piada com o vocabulário jurídico ("ministério público: 'eu quero, eu posso'", 160 curtidas).
* **Apenas quatro** discutem o mérito com algum rigor, e somam 12 curtidas:

| Autor | Curtidas | Verbatim |
| :--- | ---: | :--- |
| `@ruubronegro2010` | 6 | "O certo é aguardar a sentença e o trânsito em julgado. O ministério público pedir a condenação de alguém é algo corriqueiro." |
| `@mandipaiva.2` | 4 | "A função do MP não é acusar, é buscar a verdade e defender a ordem jurídica." |
| `@thiagofreitas7142` | 1 | "Lembrando que nesse processo o Mp afirma que o Cariani indicava para polícia concorrentes a serem fiscalizados, ou seja, ratazana 2.0?" |
| `@williannaugusto` | 1 | "Sò acredito em Voce Nanda pq vc disse que leu o processo, pq 98% da nossa população nao le nada alem do titulos e vai tirando suas conclusões." |

**Nenhuma das 1.214 mensagens menciona o limite de 40 anos de cumprimento de pena (art. 75 do Código Penal)** — o dado que relativiza a manchete dos "51 anos" e que o vídeo também omite. Nenhuma menciona "tráfico equiparado", "regime fechado" ou "presunção de inocência"; "trânsito em julgado" aparece uma vez, na mensagem acima.

O ponto não é condenar a audiência por não ser um tribunal. É registrar o **desencontro estrutural**: o vídeo produz 24 minutos de exegese documental e recebe 45% de suas curtidas em piadas sobre whey protein. O esforço probatório do narrador não encontra plateia para a prova — encontra plateia para o deboche. Isso não invalida o vídeo; define a função dele, que é **confirmar e fornecer repertório cômico**, não persuadir pelo argumento.

---

### 10.6 Formato de participação

| Indicador de formato | Valor | % do corpus |
| :--- | ---: | ---: |
| Extensão média | 70,3 caracteres | — |
| Mensagens com até 40 caracteres | 480 | 39,5% |
| Mensagens com emoji | 195 | 16,1% |
| Mensagens com risada (`kkk`, `rs`, `haha`) | 138 | 11,4% |
| Mensagens com texto vazio (remoção ou falha) | 21 | 1,7% |
| Mensagens com ≥ 100 curtidas | 21 | 1,7% |

**O bordão é o formato.** A audiência não escreve parágrafos: cola o tique do narrador. Contagens verificadas no corpus: "quem poderia imaginar" em 13 mensagens, "Heisenberg" em 15, "whey" em 26, "eu quero, eu posso" em 9, "pequenos erros" em 6, "veja bem" em 7. Os textos exatos mais repetidos, excluindo vazios, são "up" (3), "?" (2), "pequenos erros privados" (2) e "heisenberg" (2).

Esse formato tem consequência analítica: **a seção não é um fórum, é um coro.** Nela, a adesão se expressa por repetição de bordão, e a discordância séria — como a de `@al_guh_rhythm`, que pergunta por que Nando se dedica a um particular sem pretensão de poder — fica com 2 curtidas.

---

### 10.7 Cadência e a Regra 4 (não aplicável a este objeto)

| Faixa de tempo relativo (ancorada na captura de 16:25:51 BRT) | Mensagens | % |
| :--- | ---: | ---: |
| 11:56 (≈ 4 h antes da captura) | 236 | 19,4% |
| 12:56 (≈ 3 h antes) | 449 | 37,0% |
| 13:56 (≈ 2 h antes) | 264 | 21,7% |
| 14:56 (≈ 1 h antes) | 149 | 12,3% |
| 15:26–16:24 (resolução de 1 min) | 116 | 9,6% |
| **Total** | **1.214** | **100%** |

**O pico das 12:56 não é um pico.** Cada linha da tabela é uma **faixa de rótulo com 3.600 s de largura**, não um instante: a linha "12:56" agrega todas as mensagens rotuladas "3 horas atrás" e assim por diante. O máximo de 449 mensagens (37%) é, portanto, a faixa seguinte ao lançamento — a onda de lançamento vista através de uma lente de uma hora. Não há como extrair dela um segundo de sincronia, e a leitura correta é a de distribuição esperada para um vídeo recém-publicado, não a de anomalia coordenada.

Por isso a **Regra 4 do Tier S (sincronização fala ↔ chat segundo a segundo) não é aplicável a este dossiê**, e o próprio motor registra a razão no JSON: `resolucao_mediana_seg = 3600`, `cadencia_valida = false`, motivo "resolução temporal de 3600s → janelas de 1 h; cadência por minuto é inexistente". Não há live chat (o vídeo não é live nem estreia) e não há um único comentário com timestamp absoluto. Qualquer afirmação do tipo "o chat explodiu no segundo X" seria fabricação. O dossiê, portanto, **não a faz** — e registra a ausência como limitação, não como resultado.

---

### 10.8 Leitura ACH da inclinação — e a reconciliação do veredito automático

O motor aplicou a Matriz ACH de Heuer com duas evidências (E3, perfis suspeitos; E5, mensagens de baixa entropia) e chegou a **H1 = 2 inconsistências, H2 = 1, H3 = 0**, declarando **H3 (Operação de Influência Coordenada) vencedora com 81%**. A reconciliação humana, com as cinco evidências disponíveis, inverte o resultado:

| Evidência | H1 Orgânica | H2 Militância emocional | H3 Coordenação | Leitura pericial |
| :--- | :---: | :---: | :---: | :--- |
| **0 scripts confirmados; 8 "suspeitos" com razão autores/ocorrências = 1,0** | C | I | I | Cada autor repetiu o bordão uma vez: contágio de meme, não script |
| **Grafo de coordenação: 0 nós, 0 arestas, 0 frases** | C | C | I | Não há aparato de coordenação a mapear |
| **959 de 1.063 autores (90,2%) com mensagem única** | C | I | I | Astroturfing exige repetição; aqui não há |
| **H_char 3,732; 47 "sintéticas" são risadas e emojis** | C | C | I | O indicador mede repetição de caractere, não automação |
| **16 perfis "suspeitos": 13 com ≤ 2 mensagens; 12 marcados só por watchlist/entropia** | N | N | N | Evidência não discrimina: o mesmo cadastro que gera a suspeita a confirma |
| **23 contas da watchlist: 35 mensagens (2,9%) e 355 curtidas (3,0%)** | C | C | N | Massa insuficiente para operar uma seção de 1.214 mensagens |

**Por que o motor errou.** A lógica da ACH é escolher a hipótese com **menos inconsistências**. Com apenas duas evidências, e ambas construídas a partir de um cadastro que já pressupõe coordenação, a hipótese que "não explica nada" acumula zero inconsistências e vence por default. O método funciona quando há evidência diversificada; com duas evidências circulares, ele produz certeza onde só há ausência de dados. É o mesmo tipo de falso positivo que o R197 já havia registrado, e a auditoria de §9.5 mostra que, neste corpus, nem a descrição da tática (`T0019`, "alto volume + single-topic > 70%") corresponde aos dados.

**Veredito reconciliado: H1 — Reação Popular Orgânica e Espontânea**, com uma ressalva de vocabulário. "Orgânica" aqui significa **sem aparato de coordenação**, e não "sem enquadramento": a audiência é uma base fidelizada (87,6% têm Nando como canal predominante) e chega ao vídeo já convencida. A hipótese H2 (militância emocional sem coordenação central) permanece plausível para o subconjunto de 20 contas cadastradas e 23 contas da watchlist — 3% do corpus —, mas não descreve o arquivo.

---

### 10.9 O que a inclinação muda na leitura do dossiê

1. **O vídeo não persuade: confirma.** 45,1% das curtidas vão para o eixo meme, 29,7% para condenação e 0,19% para defesa. Quem chega à seção já concorda; a seção celebra a concordância. Isso é coerente com a estrutura do canal (87,6% de monobolha) e explica por que o vídeo pode se permitir 24 minutos de exegese processual sem perder a plateia: a plateia não está ali pela exegese.
2. **A tese do narrador sobre o público alheio vale para o próprio.** Aos 05:56, Nando critica o público de Cariani por não ler o processo. Em 1.214 comentários, 75 (6,2%) tocam o processo e quatro discutem o mérito; **nenhum** menciona o limite de 40 anos que o próprio vídeo omite e que reduz materialmente o alcance da manchete dos 51 anos. A assimetria não é hipocrisia do narrador — é uma propriedade do formato: comentário de vídeo não é instância de verificação.
3. **O risco do dossiê não é a coordenação: é a convicção prévia.** A audiência já trata Cariani como culpado ("Heisenberg", "Crackiani", "51 anos está de boa") antes de qualquer sentença. O vídeo reforça essa convicção com documentos reais, mas também com uma projeção de pena apresentada como pedido do MP (V6 do Volume 02). O efeito combinado é uma condenação pública que caminha mais rápido que o processo — e que, se houver absolvição, terá sido formada com apoio de uma imprecisão verificável.
4. **O achado forense é de ausência, e ausência também se documenta.** Zero scripts confirmados, zero arestas de coordenação, zero contas operando em bloco, 90,2% de autores de mensagem única. Em um ambiente onde a suspeita de bot é moeda corrente, este dossiê entrega o contrário: **a seção mais barulhenta do vídeo é inteiramente humana** — e é justamente por ser humana que ela ri do processo em vez de discuti-lo.
