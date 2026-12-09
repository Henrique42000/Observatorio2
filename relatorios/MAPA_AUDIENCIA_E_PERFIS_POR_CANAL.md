# 🏛️ BANCO DE DADOS DE AUDIÊNCIA E PERFIS DE COMENTARISTAS POR CANAL
## Mapeamento de Fãs, Inscritos Leais, Invasores de Bolha e Contas Coordenadas nos Canais da Disputa 2026

---

### 📋 1. Panorama Geral do Ecossistema de Audiência
| Métrica Global | Total Apurado | Diagnóstico Pericial |
| :--- | :---: | :--- |
| **Comentários e Mensagens Processadas** | **147,647** | Varredura de 190+ vídeos e superlives |
| **Autores Únicos Catalogados** | **57,092** | População de comentaristas no SQLite |
| **Canais do YouTube Monitorados** | **85 canais** | Cobertura integral das vertentes políticas |
| **Perfis com Alta Relevância Salvos** | **22605 perfis** | Fãs devotos, líderes comunitários e watchlist |
| **Banco SQLite Local** | [`banco_perfis_audiencia.db`](file:///c:/Users/Henrique/Documents/Observatório/dados/banco_perfis_audiencia.db) | Estrutura relacional indexada |
| **Arquivo de Inteligência JSON** | [`banco_perfis_engajados.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/banco_perfis_engajados.json) | Dados prontos para dashboards e IA |

---

### 📊 2. Comparativo de Audiência e Fidelidade por Canal
| Canal | Vídeos | Comentários | Autores | Taxa Monocanal (Fidelidade) | Infiltração Watchlist | Perfil da Comunidade |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **3 Irmãos Podcast** | 16 | 54,165 | 12,268 | 74.2% | 🚨 604 | 🤖 Alvo de Militância Coordenada |
| **Flow Podcast** | 16 | 22,963 | 9,619 | 70.2% | 🚨 783 | 🤖 Alvo de Militância Coordenada |
| **g1** | 7 | 10,393 | 7,213 | 92.4% | 🚨 37 | 🛡️ Bolha Estrita / Alta Devoção |
| **Nando Moura** | 12 | 7,550 | 5,295 | 76.2% | 🚨 279 | 🤖 Alvo de Militância Coordenada |
| **CNN Brasil** | 11 | 5,943 | 4,314 | 82.0% | 🚨 75 | 🤖 Alvo de Militância Coordenada |
| **Inteligência Ltda** | 1 | 5,234 | 1,396 | 42.3% | 🚨 306 | ⚔️ Campo Aberto / Alto Atrito |
| **SBT News** | 2 | 3,767 | 2,631 | 94.5% | 🚨 7 | 🛡️ Bolha Estrita / Alta Devoção |
| **Lives do Francisco** | 3 | 3,714 | 503 | 7.4% | 🚨 3 | ⚔️ Campo Aberto / Alto Atrito |
| **UOL** | 4 | 3,443 | 2,225 | 88.4% | 🚨 9 | 🛡️ Bolha Estrita / Alta Devoção |
| **Arthur Petry** | 3 | 3,147 | 2,444 | 75.9% | 🚨 79 | 🤖 Alvo de Militância Coordenada |
| **MBL - Movimento Brasil Livre** | 2 | 2,378 | 1,100 | 45.6% | 🚨 154 | ⚔️ Campo Aberto / Alto Atrito |
| **Sobreviva ao Brasil** | 1 | 2,300 | 1,108 | 66.3% | 🚨 94 | 🤖 Alvo de Militância Coordenada |
| **TV Coiote** | 15 | 1,500 | 787 | 83.2% | 🚨 20 | 🤖 Alvo de Militância Coordenada |
| **Maicon Küster** | 2 | 1,139 | 996 | 90.9% | 🚨 4 | 🛡️ Bolha Estrita / Alta Devoção |
| **Arthur do Val - Mamaefalei** | 2 | 1,092 | 832 | 66.9% | 🚨 130 | 🤖 Alvo de Militância Coordenada |
| **Desculpa Qualquer Coisa** | 3 | 1,078 | 640 | 87.2% | 🚨 6 | 🛡️ Bolha Estrita / Alta Devoção |
| **História Cabeluda (Gaiofato)** | 4 | 1,012 | 707 | 74.7% | 🚨 27 | 🤖 Alvo de Militância Coordenada |
| **Maicon Küster News [OFICIAL]** | 1 | 908 | 617 | 63.9% | 🚨 39 | 🤖 Alvo de Militância Coordenada |
| **Livre Circulação** | 2 | 890 | 344 | 49.4% | 🚨 101 | ⚔️ Campo Aberto / Alto Atrito |
| **New York Treta** | 4 | 890 | 572 | 47.7% | 🚨 111 | ⚔️ Campo Aberto / Alto Atrito |

---

### 🔄 3. Matriz de Interseção e Coabitação de Audiência (Overlap Cross-Canal)
Esta matriz quantifica o volume de **autores únicos em comum** que comentaram em ambos os canais, revelando a permeabilidade entre bolhas ou seitas digitais:


| Canal A \ Canal B | 3 Irmãos Podcas | Flow Podcast | g1 | Nando Moura | CNN Brasil | SBT News | Arthur Petry | UOL |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **3 Irmãos Podcas** | **12,268** (100%) | 1202 (9.8%) | 83 (0.68%) | 590 (4.81%) | 169 (1.38%) | 22 (0.18%) | 198 (1.61%) | 24 (0.2%) |
| **Flow Podcast** | 1202 (12.5%) | **9,619** (100%) | 101 (1.05%) | 495 (5.15%) | 309 (3.21%) | 34 (0.35%) | 135 (1.4%) | 14 (0.15%) |
| **g1** | 83 (1.15%) | 101 (1.4%) | **7,213** (100%) | 34 (0.47%) | 149 (2.07%) | 45 (0.62%) | 7 (0.1%) | 94 (1.3%) |
| **Nando Moura** | 590 (11.14%) | 495 (9.35%) | 34 (0.64%) | **5,295** (100%) | 27 (0.51%) | 15 (0.28%) | 80 (1.51%) | 3 (0.06%) |
| **CNN Brasil** | 169 (3.92%) | 309 (7.16%) | 149 (3.45%) | 27 (0.63%) | **4,314** (100%) | 33 (0.76%) | 8 (0.19%) | 52 (1.21%) |
| **SBT News** | 22 (0.84%) | 34 (1.29%) | 45 (1.71%) | 15 (0.57%) | 33 (1.25%) | **2,631** (100%) | 4 (0.15%) | 1 (0.04%) |
| **Arthur Petry** | 198 (8.1%) | 135 (5.52%) | 7 (0.29%) | 80 (3.27%) | 8 (0.33%) | 4 (0.16%) | **2,444** (100%) | 10 (0.41%) |
| **UOL** | 24 (1.08%) | 14 (0.63%) | 94 (4.22%) | 3 (0.13%) | 52 (2.34%) | 1 (0.04%) | 10 (0.45%) | **2,225** (100%) |

> **Nota de Inteligência:** A porcentagem entre parênteses indica a fração da audiência do Canal A (linha) que também participou dos comentários do Canal B (coluna).


---

### 🛡️ 4. Raio-X dos Canais Principais e seus Fãs Mais Engajados
#### 📺 Canal: Nando Moura
* **Total de Comentários:** 7,550 | **Autores Únicos:** 5,295 | **Taxa de Monobolha:** 76.2%
* **Infiltração de Contas Suspeitas/Watchlist:** 279 contas detectadas.

**Top 5 Fãs Mais Leais / Inscritos Devotos:**
| Autor | Comentários no Canal | Curtidas Recebidas | Taxa de Fidelidade |
| :--- | :---: | :---: | :---: |
| **@NandoMouraOficial** | 64 msgs | 2060 👍 | 100.0% |
| **@alexpatek8268** | 20 msgs | 216 👍 | 100.0% |
| **@JoãoVictorFerreira-v1i** | 20 msgs | 129 👍 | 76.9% |
| **@reebotmind3327** | 19 msgs | 26 👍 | 76.0% |
| **@ALinnaOff** | 18 msgs | 29 👍 | 78.3% |

**Top Comentários de Maior Impacto Comunitário:**
| Autor | Curtidas | Comentário Mais Repercutido |
| :--- | :---: | :--- |
| **@DiegoRoxOficial** | 3100 👍 | *"A saída do Brasil é o aeroporto. Por falar nisso, minha esposa fez o curso de Italiano e está falando italiano tranquilamente. Preciso fazer"* |
| **@VictorAraújo-t2i** | 2500 👍 | *"Rapazes... Chegou o grande momento 🍷 🗿"* |
| **@Luiz-m7j3j** | 2500 👍 | *""VAMOS QUESTIONAR TUDO" 2020  "VAMOS CENSURAR TUDO" 2026"* |

**Top Atores Invasores / Críticos Cross-Canal:**
| Autor Invasor | Canal Predominante de Origem | Comentários Aqui | Comentário Deixado |
| :--- | :--- | :---: | :--- |
| **@perrykkjj** | 3 Irmãos Podcast (36 msgs) | 28 msgs | *"​ @Riber_o  tinha mlk fazendo Raid de pokémon Go no meio do discurso do leão da pradaria. Kkkkkkkkkkkkkkkkk"* |
| **@Alex-d1f5e** | 3 Irmãos Podcast (112 msgs) | 23 msgs | *"0:15 Nando Moura foi num evento de OTAKUS??? Será que ele encontrou o Bucholini vestido de Akatsuki por lá? 😂😂😂"* |
| **@cortesdamissão014** | Flow Podcast (33 msgs) | 22 msgs | *"Não vir diferença sobre o que ele mesmo já havia falado antes.. apenas fez um novo vídeo da mesma forma que o outro. Des"* |


#### 📺 Canal: MBL - Movimento Brasil Livre
* **Total de Comentários:** 2,378 | **Autores Únicos:** 1,100 | **Taxa de Monobolha:** 45.6%
* **Infiltração de Contas Suspeitas/Watchlist:** 154 contas detectadas.

**Top 5 Fãs Mais Leais / Inscritos Devotos:**
| Autor | Comentários no Canal | Curtidas Recebidas | Taxa de Fidelidade |
| :--- | :---: | :---: | :---: |
| **@padrummond89** | 42 msgs | 83 👍 | 100.0% |
| **@cangalha** | 35 msgs | 27 👍 | 100.0% |
| **@Pastor_da_rebelião** | 23 msgs | 9 👍 | 85.2% |
| **@r0ckambole** | 16 msgs | 16 👍 | 88.9% |
| **@umcanaldeopiniãofp** | 15 msgs | 48 👍 | 100.0% |

**Top Comentários de Maior Impacto Comunitário:**
| Autor | Curtidas | Comentário Mais Repercutido |
| :--- | :---: | :--- |
| **@leonardoBmt** | 726 👍 | *"Na moral, o Renan lavou a alma aí"* |
| **@l.b.9505** | 336 👍 | *"Essa é a postura correta em campanha. Ir atrás de responder, não ficar fugindo de acusações."* |
| **@eitamulesta01** | 365 👍 | *"só faltou arrumar um banquinho pro robertinho pow, o rodrigão ocupou dois bancos porra kkkk"* |

**Top Atores Invasores / Críticos Cross-Canal:**
| Autor Invasor | Canal Predominante de Origem | Comentários Aqui | Comentário Deixado |
| :--- | :--- | :---: | :--- |
| **@Slayder77** | Inteligência Ltda (34 msgs) | 27 msgs | *"​ @elizianenogueira179  a ameaça era que ele ia estar onde ele iria, o Nando foi onde estava previsto...  Como é que ele"* |
| **@l.b.9505** | 3 Irmãos Podcast (32 msgs) | 27 msgs | *"Essa é a postura correta em campanha. Ir atrás de responder, não ficar fugindo de acusações."* |
| **@elizianenogueira179** | 3 Irmãos Podcast (57 msgs) | 27 msgs | *"5:34:25 <----- Nando sendo desmascarado pelo Renan(vlw)"* |


#### 📺 Canal: CHIEF ™️
* **Total de Comentários:** 377 | **Autores Únicos:** 266 | **Taxa de Monobolha:** 60.2%
* **Infiltração de Contas Suspeitas/Watchlist:** 20 contas detectadas.

**Top 5 Fãs Mais Leais / Inscritos Devotos:**
| Autor | Comentários no Canal | Curtidas Recebidas | Taxa de Fidelidade |
| :--- | :---: | :---: | :---: |
| **@rafaelmoises4984** | 7 msgs | 6 👍 | 87.5% |
| **@janebarbosacardosi6693** | 7 msgs | 2 👍 | 100.0% |
| **@Wolfgam** | 6 msgs | 3 👍 | 100.0% |
| **@Gabriel14931** | 4 msgs | 42 👍 | 100.0% |
| **@Honorio-nz4ts** | 4 msgs | 6 👍 | 100.0% |

**Top Comentários de Maior Impacto Comunitário:**
| Autor | Curtidas | Comentário Mais Repercutido |
| :--- | :---: | :--- |
| **@capnsop** | 122 👍 | *"Ele te alimentou 😢"* |
| **@RenanMendes-zd8hj** | 92 👍 | *"MAS EU TE AMAMANTEI CHIFRE! SEU INGRATO!"* |
| **@m.jsouza2782** | 68 👍 | *"Esse video foi para a história do youtube quem conhece essa treta sabe."* |

**Top Atores Invasores / Críticos Cross-Canal:**
| Autor Invasor | Canal Predominante de Origem | Comentários Aqui | Comentário Deixado |
| :--- | :--- | :---: | :--- |
| **@Freidenker2** | Flow Podcast (16 msgs) | 14 msgs | *"Que de fato tenha uma trégua!"* |
| **@Felipe_Silvah** | 3 Irmãos Podcast (9 msgs) | 6 msgs | *"​​ @Gabriel14931  Mudou a partir do momento que não defendeu e passou pano pras atrocidades que saiu da boca do chief e "* |
| **@JUCACOO** | Flow Podcast (3 msgs) | 3 msgs | *"Xiu ae cbço"* |


#### 📺 Canal: Desce a Letra Show
* **Total de Comentários:** 273 | **Autores Únicos:** 207 | **Taxa de Monobolha:** 85.5%
* **Infiltração de Contas Suspeitas/Watchlist:** 1 contas detectadas.

**Top 5 Fãs Mais Leais / Inscritos Devotos:**
| Autor | Comentários no Canal | Curtidas Recebidas | Taxa de Fidelidade |
| :--- | :---: | :---: | :---: |
| **@moniqueoff** | 6 msgs | 96 👍 | 100.0% |
| **@ewdini** | 6 msgs | 77 👍 | 100.0% |
| **@jmo98cam** | 6 msgs | 0 👍 | 100.0% |
| **@lucianarodrigues3868** | 5 msgs | 15 👍 | 100.0% |
| **@lxfts8308** | 5 msgs | 1 👍 | 100.0% |

**Top Comentários de Maior Impacto Comunitário:**
| Autor | Curtidas | Comentário Mais Repercutido |
| :--- | :---: | :--- |
| **@moniqueoff** | 79 👍 | *"Legal abordarem esse assunto… Mas pô galera, bora entender a pauta de vocês. Primeiro que misturaram os assuntos, as mina que gostam disso é"* |
| **@kzkamiya** | 85 👍 | *"E pensar que lá atrás uma menina queria falar sobre vampiros que brilham e lobinhos, aí a gente tá assim hoje."* |
| **@ewdini** | 64 👍 | *"O cara tava lá pra assediar mulheres si fazendo de staff do lugar e deram brecha por acharem que o cara tava trampando  Gostar de dark roman"* |

**Top Atores Invasores / Críticos Cross-Canal:**
| Autor Invasor | Canal Predominante de Origem | Comentários Aqui | Comentário Deixado |
| :--- | :--- | :---: | :--- |
| **@NeferpitouUu** | Flow Podcast (13 msgs) | 3 msgs | *"Dino ta dando muita vibe de defender o Alexandre, e defender o Alexandre é coisa de bolsopetista Deus me livre  ta certo"* |
| **@LoL87495** | luideverso (2 msgs) | 1 msgs | *"Esse mendonça tem mto vibe de homelander"* |
| **@mah77776** | Desculpa Qualquer Coisa (2 msgs) | 1 msgs | *"Amo futebol, mas a comunidade ao redor desse esporte é extremamente tóxica, em diversos níveis. É doentio a forma com qu"* |


#### 📺 Canal: Flow Podcast
* **Total de Comentários:** 22,963 | **Autores Únicos:** 9,619 | **Taxa de Monobolha:** 70.2%
* **Infiltração de Contas Suspeitas/Watchlist:** 783 contas detectadas.

**Top 5 Fãs Mais Leais / Inscritos Devotos:**
| Autor | Comentários no Canal | Curtidas Recebidas | Taxa de Fidelidade |
| :--- | :---: | :---: | :---: |
| **@Aprimeiraeaultima** | 62 msgs | 139 👍 | 80.5% |
| **@cleberfreitas23** | 56 msgs | 145 👍 | 82.4% |
| **@vitor76890** | 49 msgs | 49 👍 | 98.0% |
| **@mrnononono3** | 47 msgs | 92 👍 | 100.0% |
| **@douglascastellobranco** | 42 msgs | 24 👍 | 77.8% |

**Top Comentários de Maior Impacto Comunitário:**
| Autor | Curtidas | Comentário Mais Repercutido |
| :--- | :---: | :--- |
| **@guilhermeveigadeandrade7428** | 2400 👍 | *"Aqui em Bangladesh estamos todos com Nando Moura"* |
| **@Abraxasxa** | 2300 👍 | *"Aqui o Nando não consegue mandar o assessor apagar os comentários"* |
| **@nick035-x5l** | 2100 👍 | *"Tão satisfatório pode comentar sem o Vini apagar kkkk"* |

**Top Atores Invasores / Críticos Cross-Canal:**
| Autor Invasor | Canal Predominante de Origem | Comentários Aqui | Comentário Deixado |
| :--- | :--- | :---: | :--- |
| **@bedavi88** | 3 Irmãos Podcast (206 msgs) | 44 msgs | *"PARABÉNS IGOR!!! 👏🏻👏🏻👏🏻👏🏻 OBRIGADO NANDO!!!✨️"* |
| **@elizianenogueira179** | 3 Irmãos Podcast (57 msgs) | 42 msgs | *"Mas eai, já viram as mentiras dele sendo refutadas ou são apenas gados de batalha?"* |
| **@Vitor0101F** | Inteligência Ltda (38 msgs) | 29 msgs | *" @kauanbr9957  Se ele ficar com menos de 5% vc me da o seu uc, pode ser? Tem tanta certeza assim dos 3%?"* |


#### 📺 Canal: Arthur Petry
* **Total de Comentários:** 3,147 | **Autores Únicos:** 2,444 | **Taxa de Monobolha:** 75.9%
* **Infiltração de Contas Suspeitas/Watchlist:** 79 contas detectadas.

**Top 5 Fãs Mais Leais / Inscritos Devotos:**
| Autor | Comentários no Canal | Curtidas Recebidas | Taxa de Fidelidade |
| :--- | :---: | :---: | :---: |
| **@Striker543-j3s** | 35 msgs | 16 👍 | 100.0% |
| **@7DHEWA1QK** | 15 msgs | 6 👍 | 100.0% |
| **@cosmofranzine** | 9 msgs | 34 👍 | 100.0% |
| **@tiquinhodefodergrilo** | 9 msgs | 4 👍 | 81.8% |
| **@Sr.Bobdasilva** | 8 msgs | 21 👍 | 100.0% |

**Top Comentários de Maior Impacto Comunitário:**
| Autor | Curtidas | Comentário Mais Repercutido |
| :--- | :---: | :--- |
| **@akalashoproprio** | 2000 👍 | *"A Bianca ainda não aprendeu como investir? Pqp já é o 25° vídeo e ela pergunta"* |
| **@juniorrwtf** | 1600 👍 | *"esse cara ter sido o vereador mais votado de são paulo já diz muito sobre como está o país KKKKKKKKKKKKKK"* |
| **@showoff9527** | 976 👍 | *"Pavanato e as super piadas que em 2012 já tinham perdido a graça mas ainda funcionam para gente extremamente burra"* |

**Top Atores Invasores / Críticos Cross-Canal:**
| Autor Invasor | Canal Predominante de Origem | Comentários Aqui | Comentário Deixado |
| :--- | :--- | :---: | :--- |
| **@antonioon3157** | Flow Podcast (10 msgs) | 8 msgs | *"Pior que tropa de elite 2 é um dos melhores filmes sobre a sociedade brasileira que Deus já permitiu ser feito"* |
| **@cortesdamissão014** | Flow Podcast (33 msgs) | 6 msgs | *"​ @CaioHenrique-hz8jw Errado!! Nao existe direita, pois desde a queda do imperio que a(s)foram formadas para serem mais "* |
| **@Alex-d1f5e** | 3 Irmãos Podcast (112 msgs) | 6 msgs | *"Esquece o investimento, foca na padaria"* |


#### 📺 Canal: Marcelo Brigadeiro
* **Total de Comentários:** 382 | **Autores Únicos:** 220 | **Taxa de Monobolha:** 42.3%
* **Infiltração de Contas Suspeitas/Watchlist:** 76 contas detectadas.

**Top 5 Fãs Mais Leais / Inscritos Devotos:**
| Autor | Comentários no Canal | Curtidas Recebidas | Taxa de Fidelidade |
| :--- | :---: | :---: | :---: |
| **@FutpediaMusic** | 13 msgs | 41 👍 | 92.9% |
| **@aameira2008** | 11 msgs | 12 👍 | 100.0% |
| **@algoz1609** | 11 msgs | 2 👍 | 100.0% |
| **@Mar.ksetup** | 6 msgs | 6 👍 | 100.0% |
| **@supercortejohnson** | 4 msgs | 4 👍 | 100.0% |

**Top Comentários de Maior Impacto Comunitário:**
| Autor | Curtidas | Comentário Mais Repercutido |
| :--- | :---: | :--- |
| **@veiodorio4871** | 97 👍 | *"CARA TO ASSUSTADO COM O CONTEÚDO DESSE VÍDEO,EU GOSTO DO NANDO MAIS DEPOIS DO QUE EU VI TO ABISMADO E PENSANDO O QUE NANDO SE TORNOU POR CON"* |
| **@henriquefreestyler6862** | 44 👍 | *"Grupo de 1° linha do Nando planejando imputar crimes falsos e mat4r o Renan, mas ele não sabia de nada, confia."* |
| **@DuduDias** | 77 👍 | *"Ele NUNCA, NUNCA mostrou um único print das ameças que ele "recebe." Há 10 anos ele fala isso."* |

**Top Atores Invasores / Críticos Cross-Canal:**
| Autor Invasor | Canal Predominante de Origem | Comentários Aqui | Comentário Deixado |
| :--- | :--- | :---: | :--- |
| **@maick05** | 3 Irmãos Podcast (10 msgs) | 7 msgs | *"​ @kbs6025  Tu acha okay o cara que ele colocou em 2 grupos o Tavares que foge da justiça na favela e conversa sobre a m"* |
| **@bimgandaia9529** | 3 Irmãos Podcast (9 msgs) | 6 msgs | *"Nada haver só falacia. Nando nunca escondeu que ex mbl passa pra ele coisas que aconteceu lá."* |
| **@brunocruzesilva731** | Flow Podcast (5 msgs) | 5 msgs | *"Era isso ? Francamente vocês se mostram patéticos a cada dia que passa 😂"* |



---

### 🏆 5. Top 15 Super-Comentaristas Mais Influentes de Toda a Rede
| Autor | Total Comentários | Total Curtidas | Média 👍/Msg | Canal Principal | Fidelidade | Arqueótipo Comportamental |
| :--- | :---: | :---: | :---: | :--- | :---: | :--- |
| **@Keyous** | 844 | 0 👍 | 0.0 | 3 Irmãos Podcast | 57.3% | 📢 Super-Comentarista Comunitário |
| **@zombie6130** | 439 | 0 👍 | 0.0 | 3 Irmãos Podcast | 53.1% | 📢 Super-Comentarista Comunitário |
| **@YungLil-j3g** | 363 | 0 👍 | 0.0 | 3 Irmãos Podcast | 60.9% | 📢 Super-Comentarista Comunitário |
| **@aanalisboaa** | 347 | 0 👍 | 0.0 | 3 Irmãos Podcast | 58.8% | 🌐 Espectador Transversal / Debate Público |
| **@Marcio_Alves_s** | 316 | 0 👍 | 0.0 | 3 Irmãos Podcast | 57.9% | 📢 Super-Comentarista Comunitário |
| **@RaulSPX** | 299 | 0 👍 | 0.0 | 3 Irmãos Podcast | 61.2% | 📢 Super-Comentarista Comunitário |
| **@bedavi88** | 254 | 263 👍 | 1.04 | 3 Irmãos Podcast | 81.1% | 🤖 Militante Coordenado / Watchlist |
| **@barbaraborges8097** | 252 | 0 👍 | 0.0 | 3 Irmãos Podcast | 58.7% | 🌐 Espectador Transversal / Debate Público |
| **@freedom_Mr** | 231 | 0 👍 | 0.0 | 3 Irmãos Podcast | 55.0% | 📢 Super-Comentarista Comunitário |
| **@saitymoon** | 219 | 0 👍 | 0.0 | 3 Irmãos Podcast | 68.0% | 📢 Super-Comentarista Comunitário |
| **@vahloveslu** | 199 | 0 👍 | 0.0 | 3 Irmãos Podcast | 68.3% | 📢 Super-Comentarista Comunitário |
| **@jefersonmauricio4735** | 177 | 4 👍 | 0.02 | 3 Irmãos Podcast | 97.2% | 🤖 Militante Coordenado / Watchlist |
| **@erickfreitas4044** | 175 | 8 👍 | 0.05 | 3 Irmãos Podcast | 93.7% | 🤖 Militante Coordenado / Watchlist |
| **@OPupiilo** | 169 | 0 👍 | 0.0 | 3 Irmãos Podcast | 100.0% | 🛡️ Fã Devoto / Monobolha |
| **@saksMikuszka666** | 166 | 3 👍 | 0.02 | 3 Irmãos Podcast | 62.0% | 🌐 Espectador Transversal / Debate Público |

---

### 🚨 6. Contas da Watchlist Inorgânica com Maior Penetração Cross-Canal
| Perfil Monitorado | IMC Score | Polo Político | Canais Atuados | Canal Mais Frequente | Comentários Totais | Status Pericial |
| :--- | :---: | :--- | :---: | :--- | :---: | :--- |
| **@jefersonmauricio4735** | 100.0 | Anti-MBL / Pró-Nando | 3 canais | 3 Irmãos Podcast | 177 msgs | 🚨 Ator Monitorado |
| **@erickfreitas4044** | 100.0 | Pró-MBL / Gabinete Missão | 5 canais | 3 Irmãos Podcast | 175 msgs | 🚨 Ator Monitorado |
| **@Alex-d1f5e** | 100.0 | Anti-MBL / Pró-Nando | 5 canais | 3 Irmãos Podcast | 146 msgs | 🚨 Ator Monitorado |
| **@adsonlima7450** | 100.0 | Anti-MBL / Pró-Nando | 2 canais | 3 Irmãos Podcast | 129 msgs | 🚨 Ator Monitorado |
| **@geovanalemos5822** | 100.0 | Anti-MBL / Pró-Nando | 5 canais | 3 Irmãos Podcast | 126 msgs | 🚨 Ator Monitorado |
| **@otavio77777** | 100.0 | Anti-MBL / Pró-Nando | 4 canais | 3 Irmãos Podcast | 102 msgs | 🚨 Ator Monitorado |
| **@MaxLimaGamer** | 100.0 | Anti-MBL / Pró-Nando | 5 canais | 3 Irmãos Podcast | 94 msgs | 🚨 Ator Monitorado |
| **@FMID1313** | 100.0 | Neutro / Misto | 6 canais | 3 Irmãos Podcast | 90 msgs | 🚨 Ator Monitorado |
| **@pobrededireita14** | 100.0 | Pró-MBL / Gabinete Missão | 4 canais | 3 Irmãos Podcast | 89 msgs | 🚨 Ator Monitorado |
| **@AvozDoPensar** | 100.0 | Anti-MBL / Pró-Nando | 4 canais | 3 Irmãos Podcast | 83 msgs | 🚨 Ator Monitorado |
| **@murillophillipe4223** | 100.0 | Anti-MBL / Pró-Nando | 6 canais | 3 Irmãos Podcast | 80 msgs | 🚨 Ator Monitorado |
| **@GIUSEPPE_KHADURA** | 100.0 | Anti-MBL / Pró-Nando | 4 canais | 3 Irmãos Podcast | 75 msgs | 🚨 Ator Monitorado |
| **@miltonscire1978** | 100.0 | Anti-MBL / Pró-Nando | 2 canais | 3 Irmãos Podcast | 74 msgs | 🚨 Ator Monitorado |
| **@rafaelx742** | 100.0 | Pró-MBL / Gabinete Missão | 3 canais | 3 Irmãos Podcast | 70 msgs | 🚨 Ator Monitorado |
| **@cidio5510** | 100.0 | Anti-MBL / Pró-Nando | 2 canais | 3 Irmãos Podcast | 70 msgs | 🚨 Ator Monitorado |
| **@Matheuzi_n** | 100.0 | Anti-MBL / Pró-Nando | 4 canais | 3 Irmãos Podcast | 69 msgs | 🚨 Ator Monitorado |
| **@OliverStudartStudart** | 100.0 | Anti-MBL / Pró-Nando | 4 canais | 3 Irmãos Podcast | 69 msgs | 🚨 Ator Monitorado |
| **@nathancarneiro6895** | 100.0 | Anti-MBL / Pró-Nando | 3 canais | 3 Irmãos Podcast | 62 msgs | 🚨 Ator Monitorado |
| **@alexandre1891** | 100.0 | Anti-MBL / Pró-Nando | 2 canais | 3 Irmãos Podcast | 61 msgs | 🚨 Ator Monitorado |
| **@vaivendo7000** | 100.0 | Pró-MBL / Gabinete Missão | 2 canais | 3 Irmãos Podcast | 48 msgs | 🚨 Ator Monitorado |