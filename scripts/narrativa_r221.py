#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]
VIDEO_ID = "MGsbxwrYhe0"
NUM_DOSSIE = "221"


def seg(ts):
    h, m, s = map(int, ts.split(":"))
    return h * 3600 + m * 60 + s


def celula(texto):
    return str(texto).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def arquivo(rel):
    return (BASE / rel).resolve().as_uri()


BLOCOS = [
    ("00:00:00", "00:00:52", "B01", "Abertura e promessa de react inédito"),
    ("00:00:52", "00:01:48", "B02", "Desafio, like e play"),
    ("00:01:48", "00:02:05", "B03", "Adrilles confronta Gustavo no clipe do debate"),
    ("00:02:05", "00:02:26", "B04", "Gustavo distingue ditadura e 8 de janeiro"),
    ("00:02:26", "00:02:46", "B05", "Quatrocentas zombagens, duzentas e cinquenta com velhinhas"),
    ("00:02:46", "00:03:26", "B06", "Cauê nomeia o dark woke; a fala é cortada"),
    ("00:03:26", "00:04:57", "B07", "Gustavo explica a estratégia defensiva no debate"),
    ("00:04:57", "00:05:26", "B08", "Cauê propõe virar o tabuleiro"),
    ("00:05:26", "00:07:02", "B09", "Santineli, forma, conteúdo e descer o porrete"),
    ("00:07:02", "00:07:15", "B10", "Tolerância e anúncio publicitário"),
    ("00:07:15", "00:07:46", "B11", "O bolsonarismo matou o amor e a carcaça de osso"),
    ("00:07:46", "00:11:37", "B12", "Dois tipos de bolsonaristas, privilégio e rompimento"),
    ("00:11:37", "00:12:00", "B13", "Dark woke, primeiro turno e Perderam"),
    ("00:12:00", "00:12:41", "B14", "Bolsominion, estudo e feminicídio"),
    ("00:12:41", "00:13:13", "B15", "Limite entre piada opressiva e estratégia retórica"),
    ("00:13:13", "00:14:06", "B16", "Crítica à propaganda do PT e defesa de Janones"),
    ("00:14:06", "00:14:44", "B17", "Autocrítica das velhinhas morrem"),
    ("00:14:44", "00:16:10", "B18", "Ironia, catálogo de palavras e segundo turno"),
    ("00:16:10", "00:16:27", "B19", "Encerramento e promessa de novos reacts")
]

RESUMO_BLOCO = {
    "B01": "Enquadra o formato como primeira reação gravada sem assistência prévia; não é transmissão ao vivo.",
    "B02": "Promove o canal e anuncia o tema; o vídeo fonte já havia sido publicado em 14/10/2026.",
    "B03": "O clipe é do debate com Adrilles, não de Cauê; a resposta de Gustavo vem em seguida.",
    "B04": "Contrapõe perseguição política da ditadura à conduta atribuída aos presos de 8/1; generaliza o conjunto.",
    "B05": "Autoatribui volume de zombarias e antecipa a fala que a autocrítica posterior tenta qualificar.",
    "B06": "Introduz o conceito de dark woke, mas o corte interrompe a passagem eleitoral da fonte.",
    "B07": "Explica a escolha de não aceitar o enquadramento defensivo imposto por Adrilles.",
    "B08": "Reproduz a acusação de reciprocidade humoral contra a direita; não há contexto da fala anterior.",
    "B09": "Defende aprender a forma sem copiar mentiras e usa a metáfora do porrete.",
    "B10": "O anúncio da fonte é deliberadamente pulado; a tolerância é usada como ironia.",
    "B11": "Cauê encadeia luto, ódio e humor negro; o trecho termina antes da pergunta alternativa.",
    "B12": "Distingue o eleitor enganado do eleitor preconceituoso e desloca a crítica das pessoas para as posições.",
    "B13": "A fala de Cauê sobre vantagem no primeiro turno é respondida após o resultado do segundo.",
    "B14": "O exemplo de feminicídio é confrontado; a generalização sobre estudo é afirmação retórica sem base exibida.",
    "B15": "Formula a distinção central entre atacar grupos oprimidos e levar o interlocutor ao limite.",
    "B16": "Critica a propaganda petista e atribui à abertura a Janones; a expressão sova é juízo político.",
    "B17": "Requalifica a fala anterior como hipérbole, sem apagar o registro literal.",
    "B18": "Rejeita um catálogo formal de palavras, mas não resolve todos os limites éticos do exemplo.",
    "B19": "Encerra o formato e oferece continuidade; não há previsão factual de novo conteúdo."
}

NOTAS = {
    "00:02:05": "O ASR registra Claro, né? sem isolamento suficiente do locutor.",
    "00:02:14": "A dupla negação é ambígua; o contexto e a sequência seguinte indicam empatia zero.",
    "00:02:41": "O ASR perdeu morram. O debate original registra Espero que todos eles morram na cadeia.",
    "00:02:46": "A fonte é identificada por alinhamento monotônico, não por diarização isolada.",
    "00:03:23": "O trecho eleitoral fica incompleto porque o react o interrompe.",
    "00:04:30": "O ASR grava Quadrilhos; o nome correto do debatedor é Adrilles Jorge.",
    "00:05:39": "O ASR grafa Santinelli; a grafia usada pelo próprio comentário é Tiago Santineli.",
    "00:06:55": "Metáfora de confronto político; não identifica vítima, meio ou ato físico concreto.",
    "00:07:18": "A atribuição automática marca Gustavo, mas o trecho também corresponde à fala de Cauê na fonte.",
    "00:09:30": "A alegação de perfil da audiência não acompanha dados demográficos do canal.",
    "00:10:35": "O próprio locutor limita destruir a posições e influência, não à vida da pessoa.",
    "00:11:58": "Resposta retrospectiva ao segundo turno de 25/10/2026, não previsão.",
    "00:12:21": "Generalização absoluta sem evidência apresentada; não deve ser convertida em fato.",
    "00:12:41": "Mudança imediata de voz: Cauê termina o clipe e Gustavo começa o comentário.",
    "00:13:18": "Sova é metáfora de desempenho; o PT cresceu de 68 para 70 deputados.",
    "00:14:06": "Citação da própria fala polêmica, agora apresentada como argumento retórico.",
    "00:14:14": "Há tensão entre o literal anterior e a autodescrição de intenção.",
    "00:15:55": "Crítica formal à moderação do discurso; não demonstra ausência de limites jurídicos.",
    "00:16:02": "O segundo turno já havia ocorrido quando o react foi gravado.",
    "00:16:10": "Atribuição corrigida manualmente contra falso positivo genérico do alinhamento.",
}


def bloco_atual(ts):
    s = seg(ts)
    for inicio, fim, codigo, titulo in BLOCOS:
        if seg(inicio) <= s < seg(fim):
            return codigo, titulo
    return BLOCOS[-1][2], BLOCOS[-1][3]


def locutor(ts, rotulo, texto, fonte_ts):
    s = seg(ts)
    if texto == "[música]":
        return "Trilha / edição"
    if ts == "00:01:48":
        return "Adrilles Jorge (clipe do debate)"
    if rotulo == "FONTE":
        if s < seg("00:02:26"):
            return "Gustavo Machado (debate original)"
        return "Cauê Moura (fonte reproduzida)"
    if rotulo == "GUSTAVO":
        return "Gustavo Machado (comentário do react)"
    if rotulo == "CURTO":
        if ts in {"00:02:37"}:
            return "Gustavo Machado (debate original)"
        if ts in {"00:02:05"}:
            return "Voz do clipe, não isolada pelo ASR"
        if texto == "[risadas]":
            return "Risada registrada pelo ASR / edição"
        return "Gustavo Machado (comentário do react)"
    return rotulo


def gerar_cronologia():
    transcript_path = BASE / "dados" / "transcripts" / "transcript_ts_MGsbxwrYhe0.txt"
    atrib_path = BASE / "tmp_probe" / "r214_atribuicao.md"
    blocos = []
    for linha in transcript_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\[(\d{1,2}:\d{2}:\d{2})\]\s*(.+)$", linha)
        if m:
            blocos.append((m.group(1), m.group(2).strip()))
    atribuicoes = []
    for linha in atrib_path.read_text(encoding="utf-8").splitlines():
        if not linha.startswith("| 00:"):
            continue
        partes = [p.strip() for p in linha.strip().strip("|").split("|")]
        if len(partes) >= 7:
            atribuicoes.append((partes[0], partes[1], partes[5], partes[6]))
    if len(blocos) != 219 or len(atribuicoes) != 219:
        raise RuntimeError(f"Contagem inesperada: transcrição={len(blocos)}, atribuição={len(atribuicoes)}")
    linhas = [
        "### 3.1 Escopo, método e cadeia de fontes",
        "",
        "A tabela abaixo reproduz **os 219 blocos** da transcrição local do react, sem supressão de passagens. A atribuição de vozes usa alinhamento global monotônico entre o react e a fonte de Cauê, com limiar de contenção/Jaccard de 0,55, duas correções manuais de locutor e supressão de falsos vínculos com a fonte no encerramento. O resultado foi 143 blocos atribuídos a Gustavo, 58 à fonte reproduzida e 18 a blocos curtos ou de edição. A voz de Adrilles aparece no clipe inicial do debate; a voz de Gustavo também aparece dentro desse clipe; Cauê aparece nos trechos da fonte reproduzida.",
        "",
        "**Fontes primárias locais:**",
        "",
        f"* [Transcrição integral do react]({arquivo('dados/transcripts/transcript_ts_MGsbxwrYhe0.txt')}) | SHA-256: `34d650b23f1230fcbd983ad4d36015b5e378dc63972bc349234a4526affee24b`",
        f"* [Transcrição da fonte de Cauê Moura]({arquivo('dados/transcripts/transcript_ts_QlS3SnzwC34.txt')}) | SHA-256: `1086684ebc8994fc28c5acc59e8f350869b1b83324be9101d8a14c1270faa6c3`",
        f"* [Transcrição do debate original com Adrilles]({arquivo('dados/transcripts/transcript_ts_FGwNN-zUbUI.txt')}) | SHA-256: `5bc128bf48e2cbc8aa84f96d00c512edba1f5e6f4cba35ac3e2da1d62fa8e0ac`",
        f"* [Metadados da fonte de Cauê]({arquivo('dados/meta/meta_QlS3SnzwC34.json')}) | SHA-256: `f998779ef202ccb9864c57e6a3ad08b7f492a721ad048fb4e079016221ff2cad`",
        f"* [Metadados do debate original]({arquivo('dados/meta/meta_FGwNN-zUbUI.json')}) | SHA-256: `db4c4150406ae9fd3ea0845b8ea2815a49cbc96009f15792bf6fb860171e4366`",
        f"* [Comentários da fonte de Cauê]({arquivo('dados/comments/comments_QlS3SnzwC34.json')}) | SHA-256: `25272fa74444a604a415f522d9db95c71d4885530f1dc1a8e720352fe548845c`",
        f"* [Comentários do debate original]({arquivo('dados/comments/comments_FGwNN-zUbUI.json')}) | SHA-256: `5536f63d6d70d0527424b5844e8a3f2a35a9130dba4246af9490944a9714cec2`",
        f"* [Tabela pericial de atribuição]({arquivo('tmp_probe/r214_atribuicao.md')}) | SHA-256: `abc27b28656f78d7a9348d4d9a31a984daea996a7d90d25bf88b12e19eebd1e8`",
        "",
        "**Advertência de fidelidade:** a coluna literal preserva o ASR, inclusive hesitações, erros de reconhecimento e trechos censurados. Não se corrige silenciosamente a fala. A perda mais relevante ocorre em `00:02:41`: o ASR do react e o da fonte registram Espero que todos eles na cadeia, enquanto o debate original registra, em `1h46m31s`, Espero que todos eles morram na cadeia. A reconstrução se apoia no registro mais próximo da fala original, não na versão truncada. O ASR também grafa Adriles/Quadrilhos e Santinelli; a narrativa usa os nomes corretos sem alterar a tabela literal.",
        "",
        "### 3.2 Mapa de blocos analíticos",
        "",
        "| Bloco | Intervalo no react | Conteúdo |",
        "| :--- | :--- | :--- |",
    ]
    for inicio, fim, codigo, titulo in BLOCOS:
        linhas.append(f"| **{codigo}** | `{inicio}`–`{fim}` | {titulo} |")
    linhas.extend([
        "",
        "### 3.3 Tabela integral de falas",
        "",
        "| Timestamp | Marcador fático | Transcrição literal do ASR | Voz e análise pericial |",
        "| :---: | :--- | :--- | :--- |",
    ])
    for (ts, texto), (ts_attr, rotulo, fonte_ts, _) in zip(blocos, atribuicoes):
        if ts != ts_attr:
            raise RuntimeError(f"Timestamp divergente: {ts} x {ts_attr}")
        codigo, titulo = bloco_atual(ts)
        voz = locutor(ts, rotulo, texto, fonte_ts)
        nota = NOTAS.get(ts, RESUMO_BLOCO[codigo])
        marcador = f"**{codigo}** — {titulo}"
        if fonte_ts != "-" and seg(ts) < seg("00:16:10"):
            marcador += f"; fonte `{fonte_ts}`"
        literal = f"“{celula(texto)}”"
        linhas.append(f"| `{ts}` | {celula(marcador)} | {literal} | **{celula(voz)}** — {celula(nota)} |")
    linhas.extend([
        "",
        "### 3.4 Leitura contínua por blocos",
        "",
    ])
    analises = {
        "B01": """Gustavo abre identificando o canal e promete um formato inédito: um react gravado sem ter assistido antes ao vídeo de Cauê. A promessa é procedural, não uma prova de ausência de conhecimento prévio do tema. Ele já sabe que é mencionado no início e já participou do debate com Adrilles que fornece o primeiro clipe. O que pode ser tomado como inédito é o primeiro contato com a montagem específica de Cauê, não o desconhecimento do assunto ou das falas de Adrilles. A abertura também posiciona o canal como agente político com papel a desempenhar, o que antecipa o caráter intervencionista da análise.""",
        "B02": """O bloco contém a chamada comercial recorrente: curtir, divulgar e seguir o canal. Em seguida, ele dá play na fonte. O vídeo de Cauê havia sido publicado em 14/10/2026, antes do segundo turno; o react foi publicado em 02/11/2026, um dia após a eleição. Essa diferença temporal é decisiva: uma fala de Cauê sobre a vantagem de Flávio no primeiro turno não é uma previsão sobre o segundo, e a resposta Perderam de Gustavo é retrospectiva.""",
        "B03": """As primeiras falas reproduzidas não são de Cauê. São do debate publicado em 05/06/2026: Adrilles diz Tenha vergonha na cara, rapaz e Tenha caráter, e Gustavo responde que zomba das velhinhas. O react preserva o confronto, mas reenquadra a cena. A fonte de Cauê também havia inserido esse clipe; portanto, há duas camadas de citação: Cauê comenta um corte do debate e Gustavo comenta Cauê comentando o corte. A atribuição correta evita transformar Adrilles em participante do react e evita confundir a fala original de Gustavo com um novo comentário gravado em novembro.""",
        "B04": """Gustavo contrapõe duas categorias: pessoas torturadas por combaterem a ditadura e pessoas presas em razão dos atos de 8 de janeiro. A distinção histórica é pertinente e não equipara os dois grupos. O problema é a generalização: a fórmula todos que estão presos pelo 8 não discrimina estágio processual, gravidade individual ou situação de cada réu. A dupla negação eu não tenho realmente empatia zero é ambígua, mas a ênfase e a continuação incluindo as velhinhas deixam claro o sentido de empatia zero. O bloco não apresenta documentos ou autos; a asserção é argumentativa.""",
        "B05": """Gustavo autoatribui cerca de quatrocentas zombagens ao grupo e estima que duzentas e cinquenta teriam como alvo as velhinhas. São números autorreferenciais aproximados, sem catálogo exibido. A sequência Faço piada, acho graça, Fico feliz e a frase sobre a cadeia constitui o ponto de maior atrito ético do vídeo. A versão original do debate registra morram, palavra omitida pelos dois ASR menores. Mais tarde, no react, Gustavo tentará separar a intenção individual da hipérbole retórica. A tentativa é relevante para contraditório, mas não apaga o conteúdo literal pronunciado.""",
        "B06": """Cauê nomeia dark woke e o define como reação de uma esquerda cansada. A equivalência proposta entre woke, lacração e lib é simplificadora: mistura termos de contextos políticos distintos e não é demonstrada. O react exibe a definição e parte da metáfora da flor na ponta do fuzil, mas interrompe a passagem sobre as eleições brasileiras. O corte importa porque elimina a explicação mais longa de Cauê e faz a transição direta para a autodefesa de Gustavo. A omissão não prova manipulação deliberada, mas altera o contexto recebido pelo espectador.""",
        "B07": """Gustavo explica por que não aceitou o enquadramento defensivo de Adrilles. Sua tese é que responder com piedade às velhinhas transformaria o restante do debate em uma martelação sobre esse ponto. Ele apresenta a escolha como cálculo estratégico, não como descontrole emocional. O relato inclui exemplos anteriores com Pavanato e Adrilles, mas não traz a íntegra desses debates. A expressão filho da mãe é registrada pelo ASR e deve ser lida no contexto de confronto, não como ameaça. O bloco revela uma concepção de debate como disputa de enquadramento, na qual a defensiva é evitada para preservar a pauta.""",
        "B08": """Cauê usa a metáfora do xadrez com pombo e a imagem de virar o tabuleiro. A sequência enumera supostas práticas da direita e uma suposta reação da esquerda: piada com morte, perda de emprego, exposição de orientação sexual e traição conjugal. Esses exemplos funcionam como acusação genérica, sem identificação de autores ou casos. A pergunta cadê o amor é retórica e pressupõe que a direita teria abandonado primeiro a civilidade. O react reproduz o trecho sem os parágrafos anteriores da fonte que explicam a família e a pandemia, reduzindo o contexto do luto.""",
        "B09": """Este é o bloco programático. Gustavo elogia Tiago Santineli por romper com a esquerda paz e amor e distingue forma de conteúdo: é possível aprender linguagem de redes sem fabricar fatos. A distinção é metodologicamente útil. Em seguida, porém, a linguagem escalada para ódio, descer o porrete e xingamentos. A metáfora do porrete pode significar confronto retórico, mas é ambígua e o vídeo não estabelece um limite operacional. A defesa posterior de que o objetivo é destruir posições, não pessoas, ajuda a interpretar a intenção declarada, porém não elimina o risco de incitação afetiva.""",
        "B10": """Cauê pergunta se o público teria tolerância para ouvir um informe publicitário de um minuto. Gustavo ri, identifica o anúncio e o pula. O episódio é transparente quanto à edição, mas também demonstra seletividade: 221 segundos de patrocínio são removidos por serem alheios ao tema. Isso não é, por si, manipulação política. O que importa para a análise é que outras omissões, especialmente a justificativa final de Cauê, não são igualmente sinalizadas ao espectador.""",
        "B11": """A fonte retorna com a tese de que o bolsonarismo matou o amor. Cauê liga o luto da pandemia, a divisão familiar e a radicalização da esquerda. O exemplo da carcaça de osso é humor negro sobre a morte de um familiar e não é acompanhado, no react, da alternativa educada que Cauê apresenta minutos depois. A truncagem produz um efeito de choque maior. Gustavo não endossa literalmente a piada; usa o trecho para discutir a perda de confiança no diálogo. A leitura responsável deve separar a citação de Cauê da posição de Gustavo.""",
        "B12": """Gustavo constrói uma tipologia em dois polos. O primeiro é o bolsonarista iludido por promessas econômicas simplificadas, como a substituição do INSS por uma poupança individual; ele diz procurar conversar e respeitar. O segundo é o eleitor cuja posição repousa em preconceito, autoritarismo e defesa de privilégios; esse recebe tolerância zero e rompimento pessoal. A passagem contém a autocrítica mais importante do react: ele reconhece ter tido condições melhores que a média, mas critica a transformação desse privilégio em princípio de organização social. A alegação de que muitos eleitores mudaram de posição não é acompanhada de dados. O limite ético aparece na fórmula quero que se exploda, que deve ser lida junto à frase seguinte: destruir posições e influência, não a vida da pessoa.""",
        "B13": """Cauê afirma que a direita ganhou o primeiro turno e tinha grande chance de vencer o segundo. Os números confirmam a primeira parte: Flávio obteve 56.104.503 votos válidos, 47,03%, contra 53.879.538 de Lula, 45,16%. O resultado final, porém, foi vitória de Lula por 64.256.232 a 59.826.041, diferença de 4.392.907 votos. A fala de Gustavo, Perderam, é portanto correta como retrospectiva, embora não signifique que a direita tenha desaparecido: o PL ampliou a bancada de 99 para 121 deputados e o PT de 68 para 70. O bloco mostra a diferença entre disputa majoritária e força parlamentar.""",
        "B14": """Cauê critica a bolsominion por questionar o nível de estudo da autora da mensagem e reproduz uma resposta sexualmente vulgar que nega a existência de feminicídio. O exemplo é usado para argumentar que a direita tolera humor de baixo nível quando dirigido à esquerda. A generalização Quem estuda não é bolsonarista é retoricamente forte, mas empiricamente insustentável como regra universal e não tem suporte documental no vídeo. A resposta também não é uma análise técnica do conceito de feminicídio. O bloco deve ser citado como demonstração de escalada retórica, não como prova científica.""",
        "B15": """Gustavo formula a distinção central entre piada contra grupos explorados e oprimidos e estratégia de levar uma situação ao limite para constranger o interlocutor. Ele rejeita explicitamente a primeira e defende a segunda. A distinção é normativa: o mesmo ato de fala pode ser interpretado de maneiras diferentes conforme alvo, poder e objetivo. O vídeo, contudo, não oferece um teste objetivo para resolver casos-limite. O exemplo da carcaça de osso e a própria fala sobre as velhinhas mostram que a aplicação da regra é disputável. A conclusão correta é que existe um princípio declarado, não uma fronteita automática.""",
        "B16": """Gustavo critica a direção do PT por uma propaganda televisiva, formal e pouco autêntica, e afirma que o partido teria acordado tarde, abrindo espaço para Guilherme Janones. A expressão tomar uma sova é juízo político. Numericamente, o PT não perdeu deputados: passou de 68 para 70. O que houve foi crescimento muito maior do PL e perda relativa de centralidade. A defesa de Janones é uma interpretação da campanha, não um fato comprovado pelo vídeo. O bloco também antecipa um tema recorrente na audiência: a disputa entre comunicação institucional e comunicação combativa.""",
        "B17": """Gustavo cita a própria frase Eu quero que essas velhinhas morram e a classifica como argumento retórico. Ele acrescenta que não chegou a tanto, não deseja individualmente a morte e não comemoraria a morte de alguém. A sequência é uma tentativa explícita de autocrítica e delimitação de intenção. Ela deve ser registrada, não omitida. Por outro lado, a frase original Espero que todos eles morram na cadeia permanece documentada. A análise pode concluir que há contradição entre literal e autointerpretação, sem converter essa contradição em prova de intenção homicida.""",
        "B18": """O debate sobre palavras é apresentado como resistência a um catálogo formal de termos proibidos. Gustavo defende que qualquer palavra pode ter uso irônico e que a consciência das convicções deve orientar a fala. O argumento tem força contra a censura lexical automática, mas é incompleto: contexto, poder, alvo e consequência também importam. Ele critica a esquerda que transforma aspectos formais em pauta e diz que esses comportamentos foram passados por cima no segundo turno. A afirmação é política; não há pesquisa exibida para demonstrar causa e efeito eleitoral.""",
        "B19": """O encerramento é breve. Gustavo diz que já é suficiente, que achou legal, que não tinha visto o vídeo e que pode repetir o formato. Não há conclusão normativa, pedido de desculpas ou resposta aos comentários. A promessa de continuidade indica que o react funciona como teste de formato. O bloco fecha sem enfrentar a pergunta final de Cauê, justamente a que questiona se é preciso pagar de paz e amor para ganhar voto. Essa pergunta ausente é uma das principais lacunas contextuais do produto analisado.""",
    }
    for inicio, fim, codigo, titulo in BLOCOS:
        linhas.extend([f"#### {codigo} — {titulo} (`{inicio}`–`{fim}`)", "", analises[codigo], ""])
    return "\n".join(linhas)


SINTESE_EXECUTIVA = r'''
| Indicador Estratégico | Métrica / Status | Avaliação Metodológica |
| :--- | :--- | :--- |
| **Identificador Canônico** | `R221` | Dossiê tríptico do react de Gustavo Machado |
| **Alvo / Canal Primário** | Marxist Orientation / Orientação Marxista (`@orientacaomarxista`) | 146.000 inscritos na aquisição |
| **Objeto** | `MGsbxwrYhe0` — 987 segundos | Publicado em 02/11/2026; não é live |
| **Alcance Capturado** | 303.859 views; 17.883 likes; 924 comentários declarados | Aquisição em 08/11/2026 |
| **Base Auditada** | 912 comentários; 689 autores | 98,7% do total declarado |
| **Eixo Narrativo** | Reação à tese do dark woke e defesa de uma comunicação de esquerda mais combativa | Pós-segundo turno de 2026 |
| **Fonte Reagida** | Cauê Moura, `QlS3SnzwC34`, 1.132 s | Publicada em 14/10/2026 |
| **Clipe Original** | Debate com Adrilles, `FGwNN-zUbUI`, 8.660 s | Publicado em 05/06/2026 |
| **Gate Temporal** | `cadencia_valida=false`; resolução mediana 86.400 s | Não há telemetria por minuto |
| **Entropia Global** | H_char 3,877; H_palavra 3,466; Herdan 0,969 | Compatível com discurso predominantemente humano |
| **Near-duplicates** | 25 pares; 0 scripts políticos confirmados | Oito suspeitos são fórmulas genéricas |
| **ACH Automático** | **H2: Militância Emocional Sem Coordenação Central** | Sem percentual de confiança |
| **Leitura Pericial** | H1 e H2 indistinguíveis; H3 não sustentada | Resultado automático preservado e reconciliado |

### Resumo operacional

O vídeo é um **react pós-eleitoral**, não um debate ao vivo e não uma análise integral da fonte. Gustavo Machado reage ao vídeo de Cauê Moura “É O FIM DA ESQUERDA PAZ E AMOR?”, publicado em 14/10/2026, e retoma um clipe do debate que travou com Adrilles Jorge em junho. O react foi publicado em 02/11/2026, um dia após a vitória de Lula no segundo turno. Essa cronologia explica a resposta “Perderam.” ao trecho em que Cauê dizia que a direita havia vencido o primeiro turno e tinha grande chance de vencer o segundo.

A tese central é que parte da esquerda deixou de aceitar a assimetria entre o humor da direita e as restrições morais impostas à esquerda. Gustavo defende aprender a **forma** da comunicação digital sem copiar a falsificação, e usa expressões como “descer o porrete”, “destruir as posições” e “tolerância zero”. Ao mesmo tempo, distingue o bolsonarista enganado, com quem diz conversar, do bolsonarista movido por preconceito e privilégio, com quem rompe relações. O vídeo contém, assim, uma defesa da firmeza retórica e uma autocrítica parcial da própria frase sobre a morte das velhinhas.

O ponto de maior fragilidade probatória é a diferença entre o que o react mostra e o que a fonte contém. O react reproduz 58 blocos da fonte, em 13 trechos, e para de exibir Cauê no minuto `00:08:59` de uma fonte de 18 minutos e 46 segundos. Ficam de fora 585 segundos finais, incluindo a justificativa de Cauê sobre feminicídio, a comparação entre piada e sobrevivência, exemplos de recusa de ajuda a crianças e a pergunta final sobre abandonar o “paz e amor”. A seleção não é prova de má-fé, mas produz um enquadramento mais confrontacional do que a integralidade da fonte.

### Achados que alteram a leitura inicial

**1. A fala mais grave foi mais forte do que o ASR do react registra.** Em `00:02:41`, o ASR diz “Espero que todos eles na cadeia”. O debate original registra “Espero que todos eles morram na cadeia”. A omissão de “morram” é falha de reconhecimento, não uma versão alternativa da fala. A narrativa usa o registro original e preserva o ASR na cronologia.

**2. A autocrítica existe, mas não elimina o literal.** A partir de `00:14:06`, Gustavo diz que usou a frase como argumento retórico, que não deseja individualmente a morte e que não comemoraria uma morte. Isso é relevante para avaliar intenção. Não apaga a frase proferida nem resolve a objeção ética de espectadores que a consideram inaceitável.

**3. “Perderam.” é verdadeiro no plano majoritário, mas não encerra a força da direita.** Lula obteve 64.256.232 votos válidos, 51,79%; Flávio, 59.826.041, 48,21%; diferença de 4.392.907. O PL, porém, ampliou a bancada de 99 para 121 deputados. O PT passou de 68 para 70. A expressão “o PT tomou uma sova” deve ser lida como juízo de influência, não como derrota numérica de cadeiras.

**4. A fonte reagida é mais nuançada do que o recorte.** Cauê diz não apoiar a piada com o pai morto, apresenta uma formulação alternativa mais educada e pergunta se é necessário endurecer sem perder a ternura. Esses trechos não aparecem no react. A análise não os atribui a Gustavo, mas registra que sua ausência muda o contexto.

**5. O motor não prova automação.** A entropia é alta, há 850 textos únicos entre 855 analisados e não há script político confirmado. O alerta DISARM T0019, com 97%, repousa em oito perfis de duas a três mensagens curtas. A evidência rotulada como “alto volume” não corresponde ao volume observado. H3 não encontra suporte; H2 automática deve ser lida como compatível com o tom emocional, não como diagnóstico de militância.

**6. A sincronização fala↔público não é possível nesta base.** Os comentários têm apenas tempo relativo de dia ou hora. Os 36 minutos citados no texto dos comentários funcionam como âncora alternativa de segunda tela, não como telemetria. Não há live chat. O gate da Regra 4 permanece suprimido.

### Direção de inteligência

O dossiê trata o vídeo como **evidência de uma estratégia discursiva**, não como prova de crime nem como amostra representativa da esquerda brasileira. O valor principal está na tensão entre comunicação institucional e comunicação combativa, na disputa pelos limites do humor e na forma como a edição seleciona a fonte. A recomendação é manter monitoramento dos cortes, das respostas de Cauê e de Adrilles e da evolução dos comentários, sem transformar afinidade retórica em prova de coordenação.
'''

AUDITORIA_CENA = r'''
| Atributo Cênico | Constatação Pericial | Implicação Investigativa |
| :--- | :--- | :--- |
| **Formato** | React gravado, com voz de Gustavo e reprodução de trechos de outras peças | Não há plateia, sabatina ou chat ao vivo |
| **Natureza** | Comentário político editado pós-eleição | Não é cobertura neutra nem transmissão factual |
| **Locutor principal** | Gustavo Machado, identificado na abertura | Único apresentador confirmado pelo áudio |
| **Primeira voz reproduzida** | Adrilles Jorge, no clipe do debate original | Não confundir com Cauê Moura |
| **Segunda voz reproduzida** | Gustavo no debate original | A fala é arquivo, não nova declaração |
| **Fonte principal reproduzida** | Cauê Moura | Aparece em trechos selecionados |
| **Duração do react** | 987 segundos, 16 minutos e 27 segundos | Limite de todos os timestamps da cronologia |
| **Duração da fonte** | 1.132 segundos, 18 minutos e 46 segundos | O react não cobre a integralidade |
| **Duração do debate original** | 8.660 segundos, 2 horas, 24 minutos e 20 segundos | Os trechos são cortes de uma obra muito maior |
| **Edição** | 13 runs de reprodução; anúncio publicitário pulado | Seletividade deve ser descrita, não presumida como fraude |
| **Último bloco da fonte exibido** | `00:08:59` da fonte | 585 segundos finais não são mostrados |
| **Recursos identificáveis no ASR** | Música, risadas, marcadores `[ __ ]` | Sem análise quadro a quadro de gestos ou expressões |

### Quem fala, quando e em que camada

A estrutura tem três camadas. Na primeira, Gustavo fala diretamente ao espectador e conduz o react. Na segunda, o vídeo insere o debate com Adrilles, no qual aparecem Adrilles e o próprio Gustavo. Na terceira, insere a fonte de Cauê. Essa arquitetura explica falsos atribuições: uma frase de Cauê pode soar como se fosse uma nova opinião de Gustavo, e uma frase de Gustavo no arquivo pode parecer uma confissão atual.

O clipe inicial começa em `00:01:48` com “Tenha vergonha na cara, rapaz” e “Tenha caráter”, de Adrilles. A resposta “Eu zombo mesmo, incluindo as velhinhas” é de Gustavo no debate original. O react retorna à voz de Cauê em `00:02:46`, quando o tema dark woke é nomeado. A atribuição usada no Volume 02 deriva de alinhamento global monotônico, com 143 blocos de Gustavo, 58 da fonte e 18 blocos curtos ou de edição.

### O que a edição mantém e o que remove

A fonte é reproduzida em 13 trechos. O react preserva a definição de dark woke, a metáfora de virar o tabuleiro, a acusação de que o bolsonarismo matou o amor, o exemplo da carcaça de osso, a crítica à bolsominion e a resposta sobre feminicídio. Também preserva a passagem em que Cauê diz que a direita havia ganhado o primeiro turno.

O react remove ou não exibe:

* O trecho sobre Elon Musk, suástica e depredação de Tesla, entre `00:01:08` e `00:01:14` da fonte.
* A aceleração de 221 segundos de patrocínio do aplicativo Tok, entre `00:02:47` e `00:06:28`.
* A justificativa de Cauê para o exemplo da carcaça de osso, entre `00:07:14` e `00:07:44`.
* A alternativa educada que Cauê diz que a autora da mensagem poderia ter usado, em `00:08:40`.
* Os 585 segundos finais, de `00:09:01` a `00:18:46`, com 134 blocos de quatro ou mais tokens.

A remoção do anúncio é uma escolha editorial normal. A remoção da justificativa final é mais consequente: o espectador vê o choque, mas não a pergunta de Cauê sobre se é preciso “pagar de paz e amor” para ganhar voto, nem sua formulação “Endurecer sem perder a ternura?”.

### Semiótica e limites da observação

O material disponível permite analisar **estrutura de edição**, hierarquia das vozes, repetições, escolhas lexicais e marcadores de risada. Não permite afirmar gestos, expressões faciais, roupa, enquadramento de câmera ou reação corporal de Gustavo. Não foi realizada análise visual quadro a quadro. Qualquer descrição nesse terreno seria especulação.

A semiótica textual é clara: a metáfora do tabuleiro inverte a posição de poder; “descer o porrete” traduz confronto em imagem física; “cadê o amor” transforma a acusação de agressividade em contra-acusação; “destruir as posições” tenta circunscrever o alvo da hostilidade. Os marcadores `[ __ ]` mostram que o ASR não recuperou palavrões, mas não permitem reconstruir o texto exato.

### Regra de confronto com personas

O acervo `relatorios/personas/` contém RP01–RP04, dedicados a Madeleine Lacsko, Bruno Aiub/Monark, Nando Moura e Felipe Moura Brasil. Não há persona direta de Gustavo Machado, Adrilles Jorge ou Cauê Moura. A [matriz comparativa de personas](file:///c:/Users/Henrique/Documents/Observatório/relatorios/personas/00_MATRIZ_COMPARATIVA_PERSONAS.md) pode orientar comparações temáticas, mas não autoriza importar biografias ou conclusões de terceiros. A Regra 5 do Tier S fica registrada como **lacuna de cobertura**, não como análise histórica cumprida por analogia.
'''

TRIADE_DISCURSO = r'''
| Dimensão | Análise |
| :--- | :--- |
| **(a) O Dito** | A esquerda deve aprender a forma da comunicação digital sem fabricar fatos; o dark woke expressa cansaço e reciprocidade; é preciso confrontar posições autoritárias; o eleitor enganado merece diálogo; o eleitor preconceituoso recebe tolerância zero; a autocrítica deve separar hipérbole de intenção. |
| **(b) O Oculto / Tabu** | O react não mostra a justificativa final de Cauê; não define critério verificável para distinguir sátira de incitação; não enfrenta plenamente a ética da frase sobre a morte; transforma generalizações sobre a audiência e o eleitorado em certezas; usa “sova” e “perderam” sem distinguir voto majoritário de força parlamentar. |
| **(c) Semiótica & Linguagem Corporal** | A edição hierarquiza vozes e produz duas camadas de citação. Metáforas físicas e xingamentos elevam a temperatura. Não há base visual para inferir expressões ou gestos. |

### (a) O dito: arquitetura argumentativa

O vídeo se organiza em cinco movimentos. Primeiro, estabelece o formato e o tema. Segundo, usa o confronto com Adrilles para mostrar por que Gustavo se recusou a ficar na defensiva. Terceiro, incorpora a crítica de Cauê ao “paz e amor” e a transforma em defesa de uma esquerda mais agressiva. Quarto, apresenta uma tipologia do bolsonarismo e um critério de tolerância. Quinto, responde à objeção moral com a distinção entre piada opressiva e estratégia retórica.

A afirmação mais robusta é a separação entre **forma e conteúdo**: aprender a linguagem das redes não exige mentir. A afirmação mais frágil é a equivalência entre dark woke, lacração e liberal, pois reduz categorias distintas a uma única chave cultural. A passagem sobre INSS é mais concreta: Gustavo critica a promessa de que a contribuição individual se transformaria em uma poupança suficiente e menciona a perda de poder aquisitivo pela inflação. Mesmo ali, os números são ilustrativos e não acompanham simulação ou fonte.

A tipologia do eleitor merece atenção. Ela impede que “bolsonarista” seja tratado como bloco homogêneo, mas ainda generaliza. O eleitor iludido é descrito como bem-intencionado e aberto ao diálogo; o segundo tipo é associado a preconceito e defesa de desigualdade. O critério não é uma pesquisa de atitudes, mas um julgamento político sobre a natureza das posições.

### (b) O oculto: perguntas dribladas e tabus não resolvidos

**A intenção por trás da frase.** O vídeo não consegue demonstrar se “espero que morram” era apenas hipérbole. Ele oferece a autointerpretação do autor, que é evidência relevante, mas não uma medida objetiva da intenção. O literal permanece.

**O limite do humor.** A distinção entre piada contra oprimidos e constrangimento do interlocutor é apresentada como princípio, mas não há procedimento para casos-limite. O exemplo da carcaça de osso envolve morte, luto e uma pessoa vulnerável; a explicação de que a autora era mulher e estava respondendo a uma ameaça política não elimina a dimensão humoral. A fonte original era mais explícita sobre a alternativa não agressiva.

**A representatividade.** Gustavo afirma que seu canal atrai muitos ex-direitistas e que isso é um trunfo. Não há métricas de conversão no vídeo. A audiência do react mostra adesão, críticas e pedidos de convidados, mas não permite inferir a taxa de mudança de posição.

**A causalidade eleitoral.** A tese de que a “esquerda inútil” foi passada por cima no segundo turno é uma interpretação. Os dados disponíveis mostram vitória de Lula, ampliação do PL e crescimento pequeno do PT. Não isolam o efeito da linguagem, do economia, dos nomes ou das instituições.

**A fonte omitida.** O react não discute a conclusão de Cauê. A pergunta sobre endurecer sem perder a ternura é justamente uma alternativa à escolha binária entre passividade e agressão. Sua ausência não torna a leitura de Gustavo falsa, mas a torna incompleta.

### (c) Semiótica: o que a edição faz com as falas

O react opera por **justaposição**. A fala de Cauê é exibida, e a resposta de Gustavo vem imediatamente, criando efeito de diálogo entre dois vídeos gravados em datas diferentes. O espectador pode confundir arquivo e comentário atual. A clareza da atribuição é, por isso, um requisito analítico.

As metáforas têm função de enquadramento. “Virar o tabuleiro” nega a regra do jogo imposta pela direita. “Descer o porrete” promete resposta na mesma intensidade. “Destruir as posições” desloca o alvo da pessoa para a ideia. “Cadê o amor” devolve a acusação de agressividade. Esses elementos não são detalhes estilísticos: organizam a identificação emocional do público.

O uso de risadas e palavrões funciona como marcador de comunidade. Quem reconhece as referências a Santineli, Pavanato, Janones e Nicolas sente-se incluído; quem não reconhece pode ler o vídeo como hostilidade sem contexto. A audiência capturada confirma ambos os efeitos: há forte adesão afetiva e críticas explícitas à conduta do canal.

### Síntese da tríade

O vídeo é uma **defesa da comunicação combativa com uma tentativa parcial de autolimitação**. Sua força está em reconhecer assimetrias e recusar a passividade. Sua fraqueza está em não transformar o princípio “destruir posições, não pessoas” em regra clara para todos os exemplos. A leitura pericial não deve escolher entre celebrar ou condenar o conjunto; deve registrar as diferentes camadas e os limites de cada afirmação.
'''

PROGNOSTICO = r'''
| Horizonte | Janela Temporal | Vetor Estratégico & Desdobramentos Fáticos |
| :--- | :--- | :--- |
| **D+7 (Tático)** | 02–09/11/2026 | A base capturada em 08/11 já continha 912 comentários. O pico de adesão estava no elogio a Santineli e o trecho 6:29–7:02 era apontado como potencial corte. Não há dados para atribuir causalidade entre vídeo e comportamento eleitoral. |
| **D+30 (Operacional)** | Até 02/12/2026 | Monitorar novos cortes, respostas de Cauê e Adrilles, alterações no vídeo e evolução da base de comentários. A captura atual não permite afirmar desativação, exclusão ou crescimento futuro. |
| **Pleito 2026 (Estratégico)** | Pleito encerrado; legado para 2030 | O react é peça de posicionamento pós-vitória de Lula e diante da ampliação do PL. O embate comunicação institucional×combativa tende a permanecer, mas não há base para prever resultados eleitorais. |

### D+7 — leitura retrospectiva

O vídeo foi publicado um dia após o segundo turno. A captura de comentários termina em 08/11/2026 e registra 656 mensagens no dia 02/11, 71,93% da base. Essa concentração diária é compatível com lançamento, mas não demonstra rajada coordenada: a resolução é de um dia, não de um minuto.

Os comentários mais curtidos não giram apenas em torno da tese política. O primeiro, com 988 curtidas, afirma que Tiago Santineli foi fundamental para encerrar a superioridade moral da esquerda. O segundo elogia a agressividade de Gustavo ao comer no Spectrum; o terceiro pede que ele vá ao Desce a Letra Show. Isso mostra que o público já mobiliza uma comunidade de referências e afetos que ultrapassa o conteúdo específico do react.

O trecho entre `00:06:29` e `00:07:02`, que contém “descer o porrete”, é citado por espectadores como potencial corte. A âncora é textual, não telemetria. Ela indica onde o público percebeu maior valor de compartilhamento, mas não permite medir o segundo exato de publicação.

### D+30 — riscos e indicadores a observar

Até 02/12/2026, os indicadores relevantes são:

* Novos cortes oficiais ou não oficiais do trecho “descer o porrete”.
* Resposta pública de Cauê Moura ao recorte ou ao argumento de Gustavo.
* Resposta de Adrilles Jorge à reutilização do debate.
* Mudanças na descrição, na miniatura ou na disponibilidade do vídeo.
* Novos comentários de contas anteriormente ativas, especialmente as que participaram das threads mais longas.
* Recaptura de telemetria com resolução temporal melhor, se disponível.

Não há fundamento para prever que o canal desativará comentários, que o vídeo será removido ou que ocorrerá escalada judicial. Essas hipóteses devem permanecer como cenários, não como prognóstios.

### Pleito 2026 — o que já está decidido

O pleito terminou com vitória de Lula por 51,79% dos votos válidos. Flávio obteve 48,21%. O PL conquistou 121 cadeiras na Câmara, a maior bancada de um partido desde 1988, e o PT ampliou de 68 para 70. Portanto, o “Perderam.” de Gustavo descreve o resultado majoritário, mas não a totalidade da correlação de forças.

Para o ciclo seguinte, o vídeo funciona como registro de uma disputa interna sobre estratégia: uma esquerda que enfatiza propaganda institucional e outra que prioriza confronto, identidade e velocidade nas redes. O caso não permite concluir qual estratégia causou a vitória. Permite acompanhar como essa disputa será usada para interpretar o resultado e organizar a comunicação futura.

### Condições de atualização

O prognóstico deve ser reaberto se houver nova captura de comentários, decisão judicial envolvendo os citados, resposta documentada de Cauê ou Adrilles, ou alteração na transcrição/fonte primária. Até lá, a conclusão mais segura é que o react é **um artefato de posicionamento**, não um fator causal isolado.
'''

MATRIZ_ADMIRALTY = r'''
| Vértice Probatório | Fato | Evidência | Classificação | Veredito |
| :---: | :--- | :--- | :---: | :---: |
| **V1** | O react foi publicado em 02/11/2026, dura 987 s e não é live | Metadados `MGsbxwrYhe0`; transcrição integral do react | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V2** | A fonte de Cauê foi publicada em 14/10/2026 e dura 1.132 s | Metadados `QlS3SnzwC34`; transcrição da fonte | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V3** | O clipe inicial pertence ao debate com Adrilles publicado em 05/06/2026 | Metadados `FGwNN-zUbUI`; transcrição do debate; alinhamento de falas | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V4** | O debate original contém a frase “Espero que todos eles morram na cadeia” | Transcrição do debate em 1h46m31s; comparação com os ASR do react e da fonte | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V5** | O react omite os 585 segundos finais da fonte | Tabela de atribuição; transcrições do react e da fonte | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V6** | Lula venceu o segundo turno com 64.256.232 votos válidos, 51,79% | G1; BBC News Brasil | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V7** | Flávio obteve 59.826.041 votos válidos, 48,21%; diferença de 4.392.907 | G1; BBC News Brasil | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V8** | No primeiro turno, Flávio teve 56.104.503 (47,03%) e Lula 53.879.538 (45,16%) | G1; BBC News Brasil | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V9** | O PL passou de 99 para 121 deputados; o PT de 68 para 70 | G1, 05/10/2026 | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V10** | A denúncia do Punhal Verde Amarelo foi apresentada em 18/02/2025, com 34 denunciados | Agência Brasil; BBC News Brasil | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V11** | A denúncia nomeia Lula, Geraldo Alckmin e Alexandre de Moraes como alvos | Agência Brasil; BBC News Brasil | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V12** | Jair Bolsonaro foi condenado pela Primeira Turma do STF em 11/09/2025 | G1, 11/09/2025 | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V13** | A pena foi de 27 anos e 3 meses, com regime fechado inicial | G1, 11/09/2025 | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V14** | A PGR pediu arquivamento do inquérito das joias em 05/03/2026 | Agência Brasil, 05/03/2026 | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V15** | O pedido de arquivamento não é, por si, prova de arquivamento efetivo | Texto da notícia da Agência Brasil; ausência de decisão no material apurado | `C3` | 🔴 **[HIPÓTESE PLAUSÍVEL NÃO COMPROVADA]** |
| **V16** | Flávio admitiu negociar pagamentos com Daniel Vorcaro para filme sobre o pai | BBC News Brasil; G1/DW | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V17** | A negociação não prova vantagem ilícita ou corrupção | BBC News Brasil; negativa de Flávio registrada na reportagem | `C3` | 🔴 **[HIPÓTESE PLAUSÍVEL NÃO COMPROVADA]** |
| **V18** | O Master teve prejuízo noticiado de R$ 76 bilhões em novembro/2026 | G1/DW, 18/11/2026 | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V19** | O FGC desembolsou R$ 54,8 bilhões; R$ 28,8 bilhões foram para cerca de 570,5 mil credores do Master | G1/DW, 18/11/2026 | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V20** | A Rioprevidência investiu R$ 970 milhões e beneficia mais de 240 mil pessoas | BBC News Brasil | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V21** | Há relações documentadas entre o clã Bolsonaro e pessoas acusadas de milícia | Folha de S.Paulo, maio/2026 | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |
| **V22** | Relação documentada não equivale a condenação por milícia | Folha; registro de negativas e da anulação das provas da rachadinha em 2021 | `C3` | 🔴 **[HIPÓTESE PLAUSÍVEL NÃO COMPROVADA]** |
| **V23** | A base de comentários não permite detecção de rajadas por minuto | JSON forense; auditoria de público; resolução de 86.400 s | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V24** | Não há script político multi-autor confirmado | JSON forense; catálogo de comentários | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V25** | O alerta T0019 com 97% é falso positivo de volume | JSON forense; oito perfis com duas ou três mensagens | `A1` | 🟢 **[FATO PROVADO NOS AUTOS]** |
| **V26** | H3, operação coordenada, não encontra suporte suficiente | Ausência de scripts confirmados; rede vazia; entropia alta | `B2` | 🟡 **[VEROSSIMILHANÇA ALTA]** |

### Leitura da triangulação 3V

A matriz separa três tipos de prova. **Documental** são os metadados, transcrições, JSONs e reportagens. **Testemunhal** são as falas atribuídas no vídeo e as posições registradas em entrevistas. **Contextual** é a cronologia eleitoral, a diferença entre denúncia e condenação e a comparação entre a fonte integral e o recorte.

O registro literal de uma fala prova que ela foi transcrita; não prova sozinho a intenção do autor. Por isso, a frase sobre a morte é classificada `B2`, e não `A1`: o debate original é a melhor fonte, mas a comparação entre ASRs não substitui uma conferência audiovisual quadro a quadro. Da mesma forma, a relação com milicianos ou banqueiro pode ser documentada sem que o vínculo seja condenação.

### Referências externas

* [G1 — resultado do segundo turno de 2026](https://g1.globo.com/politica/eleicoes/2026/noticia/2026/10/25/lula-flavio-bolsonaro-resultado-segundo-primeiro-turno-2026.ghtml)
* [BBC — vitória de Lula explicada matematicamente](https://www.bbc.com/portuguese/articles/cxvgdjneg9g5o)
* [G1 — PL elege 121 deputados](https://g1.globo.com/politica/eleicoes/2026/noticia/2026/10/05/pl-elege-121-deputados-e-tem-maior-bancada-de-um-partido-desde-a-constituinte.ghtml)
* [Agência Brasil — denúncia do Punhal Verde Amarelo](https://agenciabrasil.ebc.com.br/politica/noticia/2025-02/bolsonaro-sabia-e-concordou-com-plano-de-matar-lula-alckmin-e-moraes)
* [BBC — general confirma autoria do plano](https://www.bbc.com/portuguese/articles/cwygynvgqv9o)
* [G1 — condenação de Bolsonaro no STF](https://g1.globo.com/politica/noticia/2025/09/11/primeira-turma-do-stf-condena-jair-bolsonaro-e-outros-sete-reus-por-golpe-de-estado.ghtml)
* [Agência Brasil — PGR pede arquivamento das joias](https://agenciabrasil.ebc.com.br/justica/noticia/2026-03/pgr-pede-arquivamento-de-inquerito-sobre-desvio-de-joias-por-bolsonaro)
* [BBC — relação de Flávio com Daniel Vorcaro](https://www.bbc.com/portuguese/articles/ce9p3p824geo)
* [G1/DW — prejuízo do Banco Master](https://g1.globo.com/economia/noticia/2026/11/18/um-ano-depois-fraude-do-banco-master-deixou-prejuizo-de-r-76-bilhoes.ghtml)
* [BBC — impacto do Master em aposentados](https://www.bbc.com/portuguese/articles/cqxdrwyl7leo)
* [Folha — relações do clã Bolsonaro com acusados de milícia](https://www1.folha.uol.com.br/poder/2026/05/cla-bolsonaro-teve-relacao-com-suspeitos-de-envolvimento-no-crime-organizado-relembre-casos.shtml)
* [Ministério da Saúde — marco de 700 mil mortes por Covid-19](https://www.gov.br/saude/pt-br/assuntos/noticias/2023/marco/brasil-chega-a-marca-de-700-mil-mortes-por-covid-19)
'''

FUNDAMENTACAO_JURIDICA = r'''
| Dispositivo Legal | Tipificação / Princípio | Conduta Concreta e Limite |
| :--- | :--- | :--- |
| **CF, art. 5º, IV e XL** | Liberdade de manifestação e de expressão | As afirmações políticas de Gustavo e Cauê estão protegidas em princípio. A proteção não elimina responsabilidade por abusos concretos. |
| **CF, art. 5º, V e X** | Direito de resposta e indenização por dano moral | Comentários que atribuam falsamente crime ou ofendam a honra podem gerar responsabilidade, mediante prova do elemento subjetivo e do dano. |
| **CF, art. 220, § 2º** | Vedação a restrição prévia ao debate político | O conteúdo não pode ser tratado como censurável apenas por ser ofensivo ou antipático. |
| **CP, art. 138** | Calúnia | Exige imputação falsa de fato definido como crime. O vídeo contém generalizações, mas não identifica sempre pessoa e fato determinado. |
| **CP, art. 139** | Difamação | Exige imputação de fato ofensivo à reputação. A análise depende do contexto, do alvo e da verdade do fato. |
| **CP, art. 147** | Ameaça | Exige promessa de mal injusto e grave. “Descer o porrete” e “destruir as posições” são ambíguas; o vídeo não identifica vítima, meio iminente ou promessa direta. |
| **CP, art. 286** | Incitação ao crime | Só se configura diante de induzimento concreto e apto a provocar crime. Discurso agressivo não é incitação automática. |
| **CP, art. 337** | Induzimento a erro essencial | Pode alcançar quem engana terceiro para obter vantagem ilícita; não se aplica sem demonstração de dolo e vantagem. |
| **Lei 14.197/2021, art. 2º** | Organização criminosa | A mera coincidência de retórica ou o compartilhamento de um vídeo não configura associação estável e ordenada ao crime. |
| **Lei 12.965/2014, art. 19** | Responsabilidade civil de provedores | Plataformas só respondem por conteúdo de terceiro após ordem judicial específica, nas hipóteses legais. O vídeo não demonstra descumprimento de ordem. |
| **Lei 13.188/2015** | Violência política contra a mulher | A lei exige contexto de gênero e finalidade de impedir ou restringir direitos políticos. O exemplo misógino precisa ser avaliado caso a caso; não há processo identificado no material. |
| **Lei 7.716/1989** | Racismo | Não há no react insulto racial direto que autorize tipificação automática. A referência a preconceito é crítica, não prática de racismo. |

### 8 de janeiro, ditadura e equivalência

Gustavo sustenta que as pessoas torturadas pela ditadura foram torturadas porque combatiam o regime, enquanto as pessoas presas em razão de 8/1 teriam participado de tentativa de golpe. A distinção evita uma equivalência moral direta. Ela não prova, porém, a situação processual individual de todos os presos nem autoriza generalizar “tentativa de golpe” sem referência a autos.

A fala “espero que todos morram na cadeia” não é, isoladamente, uma ameaça penal. Ela é uma expressão de hostilidade dirigida a uma categoria. A responsabilidade penal exigiria elementos adicionais, como promessa de mal concreto, incitação apta a produzir um crime ou identificação de vítima. A crítica ética e política é mais direta: a frase deseja a morte de um grupo e foi pronunciada em debate público.

### Dark woke, humor e liberdade de expressão

O conceito não tem, no vídeo, definição jurídica. Ele funciona como rótulo político para uma mudança de tom. A pergunta legal não é se o humor é educado, mas se há conduta tipificável: ameaça, calúnia, difamação, incitação ou discriminação.

O exemplo da carcaça de osso é chocante, mas envolve uma fala atribuída a uma terceira pessoa e reproduzida como crítica. A fala de Gustavo contra grupos oprimidos não aparece como endosso; ele a rejeita expressamente. Ainda assim, o contexto não elimina a necessidade de analisar o efeito discriminatório de cada enunciado.

### Denúncia, condenação e pedido de arquivamento

A denúncia do Punhal Verde Amarelo, apresentada em 18/02/2025, atribui a Jair Bolsonaro ciência e concordância com plano que teria como alvos Lula, Geraldo Alckmin e Alexandre de Moraes. É acusação formal, não sentença.

A Primeira Turma do STF condenou Jair Bolsonaro em 11/09/2025 a 27 anos e 3 meses, sendo 24 anos e 9 meses de reclusão e 2 anos e 6 meses de detenção, com início em regime fechado. Essa condenação é um marco distinto da denúncia anterior.

O caso das joias segue outra trilha. Em 05/03/2026, a PGR pediu o arquivamento do inquérito sobre o suposto desvio de joias sauditas. O material apurado confirma o pedido, não o arquivamento efetivo. A frase de Cauê sobre “desviar joia saudita” deve, portanto, ser apresentada como alegação, não como fato condenado.

### Banco Master e filme

Flávio Bolsonaro admitiu ter negociado pagamentos com Daniel Vorcaro para custear um filme sobre o pai. A admissão da negociação não comprova vantagem ilícita, corrupção ou uso de dinheiro fraudulento. O Banco Master teve liquidação extrajudicial decretada em 18/11/2025, após a prisão de Vorcaro na noite anterior. Em novembro/2026, o prejuízo noticiado era de R$ 76 bilhões.

A expressão de Cauê sobre dinheiro de aposentado “para gastar com puto” não foi confirmada nos documentos usados neste dossiê. Relações sociais e patrimoniais de um banqueiro podem ser relevantes, mas não substituem prova de origem, destino e participação nos pagamentos.

### Milícias e rachadinha

A Folha registra relações entre o clã Bolsonaro e pessoas acusadas de envolvimento com milícia, incluindo a Medalha Tiradentes concedida a Adriano da Nóbrega em 2005 e o emprego de mãe e esposa dele no gabinete de Flávio. Também registra a aliança com Rodrigo Bacellar, investigado em outro contexto. Flávio nega as acusações, e as investigações da rachadinha foram encerradas após anulação das provas em 2021.

O quadro permite afirmar **relação documentada com pessoas acusadas**, não condenação do clã por milícia. A distinção é indispensável para evitar transformar reportagem em sentença.

### Conclusão jurídica

Não há, no conteúdo analisado, elementos suficientes para imputar crime a Gustavo Machado, Cauê Moura ou ao canal apenas pelas expressões políticas. O material é relevante para monitorar escalada retórica, eventual incitação e responsabilização por declarações falsas, mas cada hipótese exige fato, autoria, dolo e contexto próprios.
'''

CONTRADITORIO = r'''
| Ator Citado | Posição Oficial / Argumento de Defesa | Confronto com Dados Apurados |
| :--- | :--- | :--- |
| **Gustavo Machado** | A fala sobre as velhinhas teria sido argumento retórico; não deseja individualmente a morte e não comemoraria uma morte | O debate original registra “Espero que todos eles morram na cadeia”. A autocrítica é relevante, mas o literal permanece. |
| **Gustavo Machado** | O objetivo é destruir posições e influência, não a vida da pessoa | A metáfora do porrete e “quero que se exploda” são ambíguas. A delimitação declarada reduz o risco de leitura literal, sem eliminar a crítica ética. |
| **Cauê Moura** | Diz não apoiar a piada com o pai morto; apresenta alternativa educada e pergunta sobre endurecer sem perder a ternura | O react não exibe esses trechos. A seleção amplia o efeito de choque, mas não prova que Cauê defendesse literalmente a piada. |
| **Cauê Moura** | Sustenta que quem estuda não é bolsonarista | Generalização absoluta, sem evidência no vídeo. Deve ser tratada como retórica, não como fato. |
| **Adrilles Jorge** | No debate, acusa Gustavo de zombar de senhoras e de preconizar tortura e morte | A fala existe no debate original. A acusação é interpretação política; não é decisão judicial. |
| **Eleitor bolsonarista iludido** | Gustavo o descreve como enganado por promessas econômicas e aberto ao diálogo | A tipologia é uma construção argumentativa. Não há pesquisa ou caso individual documentado. |
| **Eleitor bolsonarista preconceituoso** | Gustavo o trata como autoritário, elitista e merecedor de tolerância zero | O julgamento recai sobre posições declaradas, mas a categoria é ampla e pode produzir generalização. |
| **Jair Bolsonaro** | Condenado pela Primeira Turma do STF por trama golpista; responde a processos e recursos | A condenação de 11/09/2025 é fato distinto da denúncia de 18/02/2025. O dossiê não presume o resultado de recursos. |
| **Flávio Bolsonaro** | Admitiu negociar pagamentos com Vorcaro; negou vantagem, intermediação ou recebimento ilícito | A admissão confirma a negociação. O material não comprova corrupção nem liga os valores, por si, ao dinheiro fraudulento do Master. |
| **PGR — caso das joias** | Pediu arquivamento em 05/03/2026 | O pedido foi confirmado. Não há confirmação de arquivamento efetivo no material consultado. |
| **Daniel Vorcaro** | Banco Master liquidado; prisão em novembro/2025; esquema fraudulento noticiado | A escala do prejuízo é documentada pela reportagem. A frase de Cauê sobre destino do dinheiro não foi confirmada. |
| **Defesa de Flávio — milícias/rachadinha** | Nega cobrança de salários e afirma que as acusações são ataque orquestrado | A Folha documenta relações, mas também registra a anulação das provas em 2021. Relação não é condenação. |

### Contraditório interno do público

A audiência não se divide apenas entre apoio e oposição. Há três eixos:

* **Apoio afetivo:** elogios a Gustavo, a Santineli e à disposição de confrontar a direita.
* **Crítica ética:** reprovação à frase sobre a morte e à ideia de abraçar o ódio.
* **Crítica estratégica:** alertas de que abandonar os bolsonaristas iludidos pode inviabilizar mudança estrutural.

O comentário de `@kfwxzln5yeznwwxdve7e12` resume a objeção estratégica: “Mas a maioria dos bolsonaristas são assim. Se desistir de disputar essas pessoas, melhor desistir de qualquer processo de mudança estrutural da sociedade.” O de `@lucasxzz-r2h` critica a simplificação: “Acha que as pessoas são preto no branco.” O de `@MiPad-mg6zt` questiona a autodescrição: “Você só tá confessando exaustão.”

Essas objeções não são tratadas no vídeo. Elas mostram que o público percebeu tanto o valor da firmeza quanto o custo da generalização.

### Limites do contraditório

Não foi localizada uma resposta formal de Gustavo ao conjunto dessas críticas, nem uma resposta de Cauê ao recorte específico. O dossiê não atribui silêncio posterior como admissão. As posições registradas são as disponíveis nas fontes consultadas até 23/11/2026.
'''

PUBLICO_ATORES = r'''
### 11.13 Atores e temas que organizaram a conversa

| Ator / Tema | Menções no auditor | Curtidas acumuladas | Leitura |
| :--- | ---: | ---: | :--- |
| **Lula** | 35 | 57 | Nomeado em disputas sobre governo, voto e programas sociais |
| **Cauê Moura** | 21 | 155 | Fonte reagida e possível convidado |
| **Jair Bolsonaro** | 18 | 50 | Aparece por condenação, golpe e pandemia |
| **Flávio Bolsonaro** | 12 | 8 | Associado à eleição e ao Master |
| **STF** | 4 | 8 | Contexto judicial |
| **Donald Trump** | 2 | 0 | Referência lateral |
| **Tarcísio de Freitas** | 1 | 1 | Menção isolada |
| **Renan Santos** | 1 | 1 | Menção isolada |
| **Load Comics** | 1 | 1 | Referência cultural |
| **MBL** | 1 | 0 | Menção isolada |

A audiência nomeia Lula com mais frequência do que qualquer outro ator, mas isso não significa apoio majoritário. O contexto varia entre defesa do governo, crítica ao PT e acusações sobre programas sociais. Cauê é o segundo nome mais presente, quase sempre como fonte admirada ou como destino desejado para uma entrevista.

Fora do ranking automático, Tiago Santineli, Adrilles, Janones, Pavanato, Nicolas e Jones Manoel aparecem como referências de comunidade. O comentário mais curtido do vídeo é justamente sobre Santineli, o que mostra a importância de figuras anteriores na formação da identidade do público.

### Perfis que mais participaram

| Autor | Mensagens | Respostas | Leitura |
| :--- | ---: | ---: | :--- |
| `@duda.1441` | 14 | 14 | Participante de thread, não spammer |
| `@patrin132o4jnb` | 14 | 0 | Revisor sistemático com timestamps e críticas longas |
| `@dbr1to` | 13 | 13 | Responder recorrente |
| `@tuliofrodrigues` | 12 | 11 | Argumentação em respostas |
| `@MiPad-mg6zt` | 8 | 7 | Crítico do canal com thread extensa |
| `@thiagoaguiar4650` | 8 | 8 | Defensor de Santineli e do dark woke |
| `@lucasxzz-r2h` | 8 | 7 | Crítico da generalização |

A distinção entre volume e coordenação é essencial. Ter 14 mensagens não é, por si, comportamento de bot. `@duda.1441` escreve relatos pessoais e participa de threads. `@patrin132o4jnb` publica comentários longos, com entropia de caractere média de 4,382, e cita minutos distintos do vídeo. O padrão é de **revisão sistemática**, não de cópia.

### Watchlist: alerta sem confirmação local

Três contas cadastradas aparecem uma única vez: `@jpbrilhante5373` (IMC 72), `@portaldiogoalvino` (IMC 58) e `@NeferpitouUu` (IMC 54). O campo de polo está vazio nas três. O status automático “Militância Coordenada” não pode ser elevado a fato a partir de uma mensagem isolada e sem vínculo observável com scripts, rede ou rajada temporal.
'''

PUBLICO_INCLINACAO = r'''
### 11.14 Inclinação do público e leitura humana dos comentários

**Universo:** 912 comentários, 689 autores, 5.786 curtidas. A mediana de curtidas é zero; 52,5% dos comentários não têm curtida. O Gini de 0,9306 e a concentração de 63,4% no top-10 mostram que a conversa é uma cauda longa com poucos comentários muito visíveis. Isso não mede a distribuição de opiniões: mede a distribuição de aprovação visível.

**Estrutura:** o JSON oficial registra 635 raízes e 277 respostas, taxa de 30,4%. O campo `is_reply` é sempre `true` na fonte; a classificação correta usa `parent_id`. A maior thread tem 16 respostas. Uma mineração exploratória havia encontrado 629 raízes; para a narrativa final, prevalece o JSON oficial, que é a fonte usada pelo motor.

**Tom:** 65,0% neutro, 13,9% escárnio, 13,8% elogio, 3,6% indignação e 3,6% técnico. O léxico é determinístico e não captura ironia ou contexto. A leitura humana confirma um público altamente polarizado, mas não permite converter essas categorias em porcentagem de apoio político.

### O que o público aprovou

Os comentários mais curtidos aprovam a disposição de confronto. `@ramondias3037`, com 988 curtidas, afirma: “Tiago Santineli foi fundamental pro fim dessa besteira de superioridade moral da esquerda”. `@fabrizioaraujo819`, com 287, diz que a bancada do PL foi reacionária e que é preciso “fazer a vida deles um inferno”. `@zzsats` relata ter migrado da direita para a esquerda acompanhando canais comunistas e agradece ao react.

Há também uma dimensão de comunidade e entretenimento. O elogio à agressividade de Gustavo ao comer no Spectrum recebeu 661 curtidas. O pedido para ir ao Desce a Letra Show recebeu 593. Isso mostra que parte do engajamento não é avaliação do argumento, mas reforço de vínculo com o apresentador.

### O que o público criticou

As críticas mais substantivas têm três alvos.

**1. Generalização.** `@lucasxzz-r2h`: “Inacreditável alguém com tantos vídeos e conteúdos sobre política, ter um pensamento tão raso assim quando se trata de pessoas com opiniões políticas. Acha que as pessoas são preto no branco.”

**2. Abandono do eleitor iludido.** `@kfwxzln5yeznwwxdve7e12`: “9:42 - Mas a maioria dos bolsonaristas são assim. Se desistir de disputar essas pessoas, melhor desistir de qualquer processo de mudança estrutural da sociedade.”

**3. Retórica do ódio e autodescrição.** `@MiPad-mg6zt`: “Quando você diz que desejar o pior pra alguém na cadeia é só ‘estratégia retórica’, e que a saída agora é ‘descer o porrete’ e abraçar o ódio, você não tá sendo revolucionário. Você só tá confessando exaustão.”

Essas falas são publicadas também na §11 automática. Elas impedem que o relatório seja lido como propaganda pró-canal.

### Segunda tela: onde o público voltou

Foram extraídas 36 citações de minutagem feitas por 21 autores. A maior concentração está no decil de 40–50% do vídeo, com nove citações. O trecho `00:06:29–00:07:02`, que contém “descer o porrete”, é repetidamente apontado como potencial corte.

Outros pontos citados são `00:02:18`, `00:02:40`, `00:05:32`, `00:06:45`, `00:08:15`, `00:09:42`, `00:10:31`, `00:12:42`, `00:13:33` e `00:14:19`. Essas âncoras mostram percepção de momentos retoricamente fortes, mas não são telemetria de publicação. O auditor registra 23 minutos distintos e um pico diário com Z 4,6; como a resolução é de 86.400 segundos, esse pico não pode ser sincronizado a uma fala.

### Reação afetiva, suspeitos e bots

O motor estimou 22 mensagens sintéticas e 770 orgânicas. O auditor, com método distinto, registrou 58 comentários abaixo do limiar de entropia, dos quais 34 eram reação afetiva sem conteúdo. Emojis, `<3` e risadas **não são bots**.

Os oito perfis marcados como suspeitos escreveram apenas duas ou três mensagens curtas. Entre elas estão `@ManuGama-x4d` (“Top❤”, “Top”), `@PFaust1155` (“Cirúrgico”, “Up”), `@leo-dower.at.github.go.c` (“😮”, “🎉”) e `@tiagoleite3387` (“❤️”, “❤”). A evidência não sustenta a frase do DISARM “alto volume”. O alerta T0019, com 97% CRÍTICO, é um **falso positivo de classificação**.

### Near-duplicates e coordenação

Foram analisados 855 textos, com 850 únicos, 25 pares Jaccard confirmados e nove grupos. Nenhum script político foi confirmado. Os oito suspeitos são “muito bom”, palmas, “Boa Gustavo!!”, “Engajamento”, “Jones Manoel”, “excelente vídeo!”, “Bom demais!” e alongamentos de “muito bom”. A rede bipartida autor↔frase está vazia: zero frases coordenadas, zero autores e zero arestas.

Isso não prova ausência de qualquer coordenação fora da amostra. Prova que a base disponível não contém evidência suficiente para sustentar H3.

### Reconciliação da matriz ACH

O motor escolheu **H2: Militância Emocional Sem Coordenação Central**, com zero inconsistencias, contra uma de H1 e zero de H3. A escolha repousa na evidência E3, que rotula oito perfis de duas ou três mensagens como “alto volume”. Essa premissa é incorreta.

A leitura pericial é:

* **H1, orgânica:** compatível com a diversidade, entropia alta, autores únicos e ausência de scripts.
* **H2, militância emocional:** compatível com o tom, a comunidade de referências e a participação engajada, mas não demonstrada como fenômeno distinto de H1.
* **H3, coordenada/CIB:** não sustentada pela base.

O veredito automático H2 permanece registrado no README por fidelidade ao JSON. Ele não recebe percentual de confiança e não deve ser apresentado como conclusão pericial robusta. A reconciliação é explícita: H1 e H2 são empiricamente indistinguíveis neste acervo; H3 é a hipótese com menor suporte.

### Conclusão de público

O público é majoritariamente **adesivo e comunitário**, com uma minoria crítica vocal e tecnicamente elaborada. A conversa é heterogênea o bastante para não sustentar acusação de automação ou astroturfing. O dado mais forte é a concentração de aprovação em poucas mensagens, não a presença de comportamento coordenado.
'''


NARRATIVA = dict(
    SINTESE_EXECUTIVA=SINTESE_EXECUTIVA.strip(),
    AUDITORIA_CENA=AUDITORIA_CENA.strip(),
    TRIADE_DISCURSO=TRIADE_DISCURSO.strip(),
    PROGNOSTICO=PROGNOSTICO.strip(),
    CRONOLOGIA_VERBATIM=gerar_cronologia(),
    MATRIZ_ADMIRALTY=MATRIZ_ADMIRALTY.strip(),
    FUNDAMENTACAO_JURIDICA=FUNDAMENTACAO_JURIDICA.strip(),
    CONTRADITORIO=CONTRADITORIO.strip(),
    PUBLICO_ATORES=PUBLICO_ATORES.strip(),
    PUBLICO_INCLINACAO=PUBLICO_INCLINACAO.strip(),
)
