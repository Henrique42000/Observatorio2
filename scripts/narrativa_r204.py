#!/usr/bin/env python3
# -*- coding: utf-8 -*-
VIDEO_ID   = "AL1BulTW7To"
NUM_DOSSIE = "204"
NARRATIVA = dict(
    SINTESE_EXECUTIVA=r"""
| Indicador | Metrica | Avaliacao |
| :--- | :--- | :--- |
| **Identificador Canonico** | `R204` | Protocolo Observatorio 2026 |
| **Canal** | UOL / Josias de Souza | Jornalismo institucional |
| **Eixo Narrativo** | Flavio Bolsonaro em exilio em Miami: autoproclamou-se presidente eleito e depois lider do Brasil — abandono pelos aliados | Alto impacto eleitoral pos-2026 |
| **Achado Forense** | Pico Z=6,89 as 12h BRT — maior Z em video UOL no acervo | Engajamento excepcional para jornalismo institucional |
| **Veredito ACH** | H2: Militancia Emocional Sem Coordenacao Central | |

### Resumo Operacional

Josias de Souza analisa o colapso politico de Flavio Bolsonaro pos-eleicao 2026. Um dia antes de deixar o pais, Flavio afirmou que "nunca pensou em sair do Brasil" — contradição flagrante. Nos EUA autoproclamou-se "verdadeiro presidente eleito", depois recuou para "lider do Brasil". Aliados recusaram endossar a narrativa. A coluna conclui: Flavio "errou o alvo" e virou o proprio alvo.

32.517 views com taxa de engajamento de 9,78% — excepcional para um canal jornalistico. O pico Z=6,89 supera o Z=5,89 da Operacao Tolerancia Zero (R183), indicando alcance organico alem do ecossistema politizado habitual.
""",

    AUDITORIA_CENA=r"""
| Atributo | Constatacao | Implicacao |
| :--- | :--- | :--- |
| **Formato** | Coluna de opiniao video (20m 35s) | Analise editorial — sem entrevistados ao vivo |
| **Ancora** | Fabiola Cidral (UOL News) apresenta a coluna | Fabiola usa "teor golpista" — debatida nos comentarios |
| **Colunista** | Josias de Souza — veterano da imprensa politica nacional | Alta credibilidade no ecossistema jornalistico institucional |
| **Ausentes** | Flavio Bolsonaro e aliados nao estao presentes | Todas as citacoes a Flavio derivam de declaracoes publicas externas |
| **Documento Central** | Carta de Flavio com conteudo golpista | Debate semantico "teor" vs. "GOLPISTA" acirrado na audiencia |

> Nota Anti-Alucinacao: Flavio Bolsonaro NAO esta presente no video. Falas a ele atribuidas derivam de declaracoes publicas externas.
""",

    TRIADE_DISCURSO=r"""
| Dimensao | Analise |
| :--- | :--- |
| **(a) O Dito** | Josias demonstra dois erros encadeados de Flavio: (1) contradição cronologica "nunca pensei em sair" + saida no dia seguinte; (2) degressive retorica "presidente eleito" > "lider do Brasil" — cada passo expoe mais o delírio. A tese central e que ao tentar mobilizar aliados com narrativa golpista Flavio os expoe politicamente, tornando-se o alvo. |
| **(b) O Oculto** | Josias nao nomeia os aliados que se recusaram a endossar Flavio — omissao que protege fontes mas reduz verificabilidade. Nao cita Tarcisio, Caiado, Nikolas. A autocensura juridica do UOL ao dizer "teor golpista" em vez de "carta golpista" e reconhecida e questionada pela propria audiencia. |
| **(c) Semiotica** | O titulo "erra o alvo e vira o alvo" inverte Flavio de agressor para alvo — reencadramento estratégico. O uso de "hospicio" (manchete UOL) e reproduzido pela audiencia: "precisa de internamento urgente", "usa camisa de forca". O meme "sindico de Miami" (115L) codensa a ridicularizacao em uma imagem permanente. |
""",

    PROGNOSTICO=r"""
| Horizonte | Janela | Vetor Estrategico |
| :--- | :--- | :--- |
| **D+7 (Tatico)** | ate 05/11/2026 | Flavio reagira publicamente ao isolamento — nova declaracao de Miami ou silencio calculado. Aliados (Tarcisio, Caiado, Nikolas) consolidam distanciamento ou sao pressionados pela base. Alta probabilidade de nova escalada retorica de Flavio. |
| **D+30 (Operacional)** | ate 28/11/2026 | Definicao: exilio temporario (retorno para articulacao juridica) ou permanente. A label "presidente eleito" pode ser usada juridicamente contra Flavio. Campo conservador democratico acelera dissociacao da marca Bolsonaro. |
| **Pleito 2026 (Estrategico)** | Contexto pos-eleitoral | Episodio Miami consolida derrota narrativa do bolsonarismo. Direita institucional usa distanciamento de Flavio como capital simbolico para proximas disputas. Flavio: retorno com enfrentamento juridico ou exilio com perda progressiva de influencia. |
""",

    CRONOLOGIA_VERBATIM=r"""
| Timestamp | Marcador | Verbatim Reconstruido | Analise |
| :---: | :--- | :--- | :--- |
| `00:00-02:00` | Abertura Fabiola | Apresentacao da coluna sobre Flavio em Miami — uso de "teor golpista" | Audiencia questiona eufemismo: @marcelo63153 (184L) |
| `~02:00-05:00` | Contradicao cronologica | Josias: *"um dia antes de fugir, Flavio disse que nunca pensou em deixar o pais"* | Confirmado por @NAOBEBAYPE (272L) — 2o mais curtido |
| `~05:00-10:00` | Autoproclamacao | Josias cita Flavio: *"verdadeiro presidente eleito"* > recuo para *"lider do Brasil"* | @DiogoJaques (115L): "daqui a pouco vira sindico de Miami" |
| `~10:00-15:00` | Abandono aliados | Josias descreve aliados recusando endossar narrativa golpista | @mcordéliaetati (139L): "A Direita virou refem do Bolsonarismo" |
| `~15:00-20:35` | Conclusao | Josias: Flavio *"errou o alvo e virou o alvo"* | @kathleenvidal_ (120L): "Eu fico pensando o que aconteceria se esse cara fosse eleito" |
""",

    MATRIZ_ADMIRALTY=r"""
| Vertice | Fato | Evidencia | Classif. | Veredito |
| :---: | :--- | :--- | :--- | :---: |
| **V1** | Flavio disse "nunca pensei em sair" e saiu no dia seguinte | Citacao publica multiplas fontes; 272L (@NAOBEBAYPE) | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V2** | Flavio autoproclamou-se "presidente eleito" em Miami | Declaracao publica citada por Josias; 115L (@DiogoJaques) | `A2` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V3** | Aliados recusaram endossar a narrativa golpista | Comportamento de afastamento observado — Josias nao nomeia | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V4** | Carta tem conteudo golpista | Debate semantico: audiencia exige o termo sem qualificadores | `B3` | 🟡 **[ALTAMENTE PROVAVEL — SEMANTICA CONTESTADA]** |
""",

    FUNDAMENTACAO_JURIDICA=r"""
| Dispositivo Legal | Tipificacao | Conduta Concreta |
| :--- | :--- | :--- |
| **CP, Art. 359-L (Lei 14.197/2021)** | Abolição do Estado Democratico de Direito | Carta com conteudo golpista pode configurar mobilizacao anticonstitucional — verificacao dependente do texto integral |
| **CF/88, Art. 14** | Soberania Popular | Autoproclamacao como presidente eleito contradiz resultado certificado pelo TSE |
| **Lei 9.504/97, Art. 36** | Propaganda eleitoral irregular | Declaracoes politicas pos-resultado em plataformas digitais podem configurar infraccao eleitoral |
""",

    CONTRADITORIO=r"""
| Ator | Posicao Oficial | Confronto |
| :--- | :--- | :--- |
| **Flavio Bolsonaro** | "Nunca pensei em sair" + "sou o presidente eleito" | Ambas contraditas pelos fatos: saida no dia seguinte; resultado TSE certificado. V1 e V2 classificados A1. |
| **Aliados conservadores** | Silencio tatico / afastamento discreto | @EditorRicardo (6L): "Se recusam, agora. Eu acredito em Papai Noel antes de acreditar nessa mitica direita democratica." |
| **Fabiola Cidral (UOL)** | Usa "teor golpista" como descricao | @marcelo63153 (184L) contesta como eufemismo juridico — @telmamaria2355 (11L) defende que "teor = conteudo" |
| **Direita institucional** | Distanciamento tatico nao declarado | @tatupeludo (20L): "Os politicos ja perceberam, mas o povo vai demorar pra perceber." |
""",
)
