# R184 — VOL. 03: ANALISE DO PUBLICO E CHAT
## Motor Forense V2 — 7 Camadas | IYR_0k6PFMk

> SHA-256 comments_IYR_0k6PFMk.json: 06da4a2a855102428408ee9ab7a8a9e70a183da928f4b914442133e1d6bb1989
> Total comentarios: 86 | Autores unicos: 49 | Cobertura: 100%
> Crosscheck Watchlist: 0 perfis da Watchlist detectados

---

## 1. METADADOS DE COLETA

| Campo | Valor |
| :--- | :--- |
| Video ID | IYR_0k6PFMk |
| Canal | Lives do Francisco (@LivesdoFrancisco) |
| Total declarado pelo YT | 89 comentarios |
| Total coletado | 86 (96,6%) |
| Autores unicos | 49 |
| Data de coleta | 28/09/2026 05:43 BRT |
| Engagement rate | 5,01% |
| Crosscheck Watchlist | 0 hits em 2.555 perfis monitorados |
| IMC > 60 (suspeitos) | 0 autores |

---

## 2. CAMADA 1 — TELEMETRIA E BURST DETECTION (Z-SCORE)

| Metrica | Valor |
| :--- | :--- |
| Periodo analisado | 27/09 12h00 a 28/09 03h00 BRT (900 min) |
| Janelas de 1 minuto analisadas | 14 janelas com atividade |
| Picos anomalos (Z > 3,0) | 1 pico detectado |
| Pico principal | 13h00 BRT — 32 msgs/min — Z = 3,15 |

Distribuicao dos top 5 minutos:

| Horario (BRT) | Msgs/min |
| :--- | :---: |
| 13h00 | 32 |
| 12h00 | 14 |
| 14h00 | 12 |
| 20h00 | 6 |
| 19h00 | 6 |

INTERPRETACAO: O pico de Z=3,15 as 13h00 coincide com o momento de publicacao do video (27/09 por volta das 12h-13h). Isso indica um pico de engajamento organico imediato apos a publicacao — tipico de audiencias fieis que recebem notificacao de novo conteudo. Nao ha evidencia de injecao artificial coordenada. O padrao de decrescimo gradual (32 -> 14 -> 12 -> 6) e o fingerprint classico de audiencia organica.

---

## 3. CAMADA 2 — ENTROPIA SHANNON + HERDAN'S C

| Metrica | Valor | Classificacao |
| :--- | :---: | :--- |
| Shannon char medio | 4,074 bits | Organico (> 3,2) |
| Shannon palavra medio | 3,887 bits | Organico |
| Herdan's C medio | 0,976 | Alta diversidade lexical |
| Msgs sinteticas (H_char < 2,2) | 0 | Nenhuma |
| Msgs organicas (H_char >= 3,2) | 83 | 96,5% do corpus |

INTERPRETACAO: Corpus altamente organico. Shannon char de 4,074 e muito acima do limiar de deteccao de bots (2,2) e dos textos sinteticos. O Herdan's C de 0,976 indica vocabulario extraordinariamente diverso — cada autor escreve de forma diferente e pessoal. Nao ha assinatura de templates de bot ou mensagens clonadas.

---

## 4. CAMADA 3 — NEAR-DUPLICATES MINHASH (128 permutacoes) + LSH (J >= 0,75)

| Metrica | Valor |
| :--- | :--- |
| Mensagens agregadas para MinHash | 84 textos unicos |
| Candidatos LSH avaliados | 1 |
| Pares Jaccard confirmados (J >= 0,75) | 1 |
| Scripts coordenados CONFIRMADOS | 0 |
| Scripts SUSPEITOS (verificar) | 1 |

Script suspeito detectado:
- [2x / 2 autores] Texto: "Chico e petista" (emoji choro)
  - AVALIACAO: Frase curta, alta similaridade, mas 2 autores distintos usando a mesma provocacao coloquial. Nao configura script coordenado — e reacao espontanea de trolling organico. DESCARTADO como astroturfing.

---

## 5. CAMADA 4 — PROFILING DE AUTORES

| Metrica | Valor |
| :--- | :--- |
| Total autores unicos | 49 |
| Lurkers / comentario unico | 33 (67,3%) |
| Autores com 2+ comentarios | 16 (32,7%) |
| Perfis na Watchlist | 0 |
| Perfis IMC > 60 | 0 |

Top spammers (volume):

| Autor | Msgs | H_char | Single-Topic Ratio | Classificacao |
| :--- | :---: | :---: | :---: | :--- |
| @brenocastro5435 | 11 | 4,097 | 9% | ORGANICO — alta diversidade, multiplos topicos |
| @ALuiza94 | 8 | 4,385 | 0% | ORGANICO — defensora do Lula, factchecking ativo |
| @matheusoliveira1854 | 4 | n/a | n/a | Normal |
| @lucymei22 | 4 | n/a | n/a | Normal |

NOTA @brenocastro5435: Alto volume (11 de 86 comentarios = 12,8% do corpus), mas H_char de 4,097 e Single-Topic Ratio de apenas 9% indicam um usuario extremamente engajado e organico — nao um bot. Discute multiplos subtopicos (Temer, Bolsonaro, Lula, influencers, VPN). Provavel superfan ou usuario que chegou cedo e interagiu com varias respostas.

NOTA @ALuiza94: 8 comentarios com H_char alto. Funciona como factchecker espontaneo da audiencia — corrige Francisco quando ele confunde a historico da regulamentacao, defendendo que Bolsonaro nao fez nada. Comportamento de militancia organica, sem script.

---

## 6. CAMADA 5 — REDE DE COORDENACAO (GRAFO BIPARTIDO)

| Metrica | Valor |
| :--- | :--- |
| Frases coordenadas mapeadas | 0 |
| Nos na rede (autores) | 0 |
| Arestas (participacoes) | 0 |
| Atores multi-frase | 0 |

INTERPRETACAO: Grafo vazio. Nenhuma rede de coordenacao detectada. Cada autor escreve de forma independente.

---

## 7. CAMADA 6 — MAPEAMENTO DISARM TTPs (INFERENCIA DINAMICA)

| TTP DISARM | Detectado | Evidencia |
| :--- | :---: | :--- |
| T0015 Astroturfing | NAO | Sem scripts coordenados, sem Watchlist hits |
| T0016 Flooding/Narrative Drowning | NAO | Volume baixo, distribuicao organica |
| T0019 Influence Bots | NAO | H_char e Herdan's C excluem bots |
| T0020 Gaslighting | NAO CONFIRMADO | Presente como narrativa organica: "foi so marketing" — mas e opiniao legitima, nao operacao |
| T0038 Segunda Tela | NAO | Sem coordenacao entre videos |
| T0042 Weaponized Moderation | NAO | Sem evidencia |

CONCLUSAO DISARM: Nenhum TTP confirmado. A narrativa de "marketing eleitoral" presente nos comentarios e uma critica politica organica, nao uma operacao de influencia coordenada.

---

## 8. CAMADA 7 — MATRIZ ACH/HEUER (CIA)

Evidencias geradas automaticamente dos dados:
1. Zero perfis da Watchlist (2.555 monitorados) detectados
2. Shannon char medio 4,074 — acima do limiar de organicidade 3,2
3. Herdan's C de 0,976 — diversidade lexical maxima
4. Zero scripts coordenados confirmados pelo MinHash/LSH
5. Unico script suspeito descartado como trolling coloquial organico

| Hipotese | Inconsistencias | Placar |
| :--- | :---: | :--- |
| H1 — Reacao popular organica e espontanea | 1 | Z=3,15 no primeiro minuto (pico natural de publicacao) |
| H2 — Militancia emocional sem coordenacao central | 0 inconsistencias | HIPOTESE VENCEDORA |
| H3 — Operacao de influencia coordenada (CIB/Astroturfing) | 0 inconsistencias | Refutada pelos dados |

HIPOTESE VENCEDORA: H2 — Militancia Emocional Sem Coordenacao Central
CONFIANCA: ALTA (evidencias multiplas convergentes)
RESSALVA: A diferenca entre H1 e H2 e sutil. H2 (militancia emocional) e preferida porque @ALuiza94 e @brenocastro5435 mostram engajamento persistente e motivado ideologicamente — nao apenas reacao espontanea. Ha militancia genuina, mas sem estrutura coordenada externa.

---

## 9. TOP 10 COMENTARIOS POR LIKES

| # | Autor | Likes | Texto (primeiros 300 chars) |
| :---: | :--- | :---: | :--- |
| 1 | @@feline3224 | 0 | Se o lula se preocupasse com alguma coisa teria proibido desde o início, viu como foi fácil proibir??????? |
| 2 | @@leobatata03 | 0 | Flávio Bolsonaro MENTE demais!!! |
| 3 | @@everton7514 | 0 | Só um detalhe, o Lula não assinou uma lei provisória que tem validade de 4 meses e provavelmente vencendo a eleição as bets vão voltar.  Pq do jeito que ele torra o nosso dinheiro dos impostos ele precisa desse dinheiro que as bets pagam pro governo.  É só dar um Google pra ver que essa lei tem vali |
| 4 | @@Merlim_cst | 0 | A questão do cartão é só transformar o limite em Pix que vem na fatura normal |
| 5 | @@SelvageriaXT | 0 | Será se vão acabar com aulas da caixa tbm? kkkkk duvido |
| 6 | @@alesoisso5977 | 0 | Esse rapaz começou a fazer os vídeos e era legal, mas agora tá uma bosta, só fala merda, deixando de ser inscrito |
| 7 | @@leilaaraujo9180 | 0 | Francisco você é coerente😊 |
| 8 | @@MiguelllMatoso | 0 | Não foi o Lula que regulamentou essa merda  Foi bolsonaro vey |
| 9 | @@T0RRES_17 | 0 | Maior canalha, igual as taxas de importação |
| 10 | @@leoneves2007 | 0 | Agora os patrocínios de prostituição online vão reinar |


---

## 10. NARRATIVAS DOMINANTES NA AUDIENCIA

| Narrativa | Ocorrencias | Polo |
| :--- | :---: | :--- |
| Temer/Bolsonaro legalizaram primeiro — defesa historica do Lula | 15 | Pro-governo |
| Lula fez marketing eleitoral, vai reverter apos eleicao | 9 | Anti-governo / cetico |
| Aprovam a proibicao sem ressalvas | 4 | Neutro positivo |
| CazeTV / influencers de bets vao sofrer | 2 | Observacional |
| Mercado ilegal vai crescer (VPN, casas chinesas) | 1 | Critico pragmatico |

PADRAO: A narrativa dominante (15x) e a que defende o Lula historicamente — "foi Temer e Bolsonaro que criaram esse monstro". Isso e esperado para a audiencia de Francisco, que e majoritariamente progressista. A narrativa cética (9x — "e marketing eleitoral") tambem e robusta, mostrando que a audiencia do Francisco e critica e nao faz defesa cega.

---

## 11. CONCLUSAO FORENSE

O corpus de 86 comentarios do video IYR_0k6PFMk apresenta ASSINATURA DE AUDIENCIA ORGANICA com caracteristicas de MILITANCIA IDEOLOGICA ESPONTANEA. Nenhuma operacao de influencia coordenada (CIB, astroturfing, flood de bots) foi detectada. A audiencia e ideologicamente coerente com o perfil do canal (cetica, progressista, critica de ambos os lados) e reflete o debate publico real sobre a proibicao das bets no Brasil.

| Indicador Final | Status |
| :--- | :--- |
| Astroturfing detectado | NAO |
| Bots detectados | NAO |
| Coordenacao externa | NAO |
| Watchlist hits | 0 de 2.555 |
| Classificacao geral | ORGANICO / MILITANCIA ESPONTANEA |
| ACH Hipotese Vencedora | H2 — Militancia Emocional Sem Coordenacao |
