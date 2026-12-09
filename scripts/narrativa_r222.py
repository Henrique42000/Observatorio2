#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]
VIDEO_ID = "zDYLnB8lB6g"
NUM_DOSSIE = "222"


def seg(ts):
    h, m, s = map(int, ts.split(":"))
    return h * 3600 + m * 60 + s


def celula(texto):
    return str(texto).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def arquivo(rel):
    return (BASE / rel).resolve().as_uri()


BLOCOS = [
    ("00:00:00", "00:02:17", "B01", "Léo, igualdade de condições e crítica ao ambiente do debate"),
    ("00:02:17", "00:03:57", "B02", "Ataques à participante e suposta ausência de contraditório conservador"),
    ("00:03:57", "00:05:29", "B03", "Clipe de Lorena e apresentação de candidatos do Missão"),
    ("00:05:29", "00:07:02", "B04", "Regra de consulta prévia e crítica à política do espetáculo"),
    ("00:07:02", "00:08:41", "B05", "Defesa de Léo, autocrítica e transição"),
    ("00:08:41", "00:11:20", "B06", "Festival, terapia de grupo e quadros do partido"),
    ("00:11:20", "00:14:20", "B07", "Resposta de Bonome e limite dos debates"),
    ("00:14:20", "00:15:41", "B08", "Rótulos de idiotia e recuperação de Cleitinho"),
    ("00:15:41", "00:17:23", "B09", "Vexame da marca, Gabriel Piauí e relato do incidente físico"),
    ("00:17:23", "00:19:25", "B10", "Superchat, mundo real e abandono do X"),
    ("00:19:25", "00:21:31", "B11", "Alteridade e exclusão de Pavanato"),
    ("00:21:31", "00:23:31", "B12", "Crítica espiritual e estética da direita"),
    ("00:23:31", "00:25:35", "B13", "Cestaro como profeta e continuidade do velho Renan"),
    ("00:25:35", "00:27:54", "B14", "Agregação do Missão, felicidade e Valet Plus"),
    ("00:27:54", "00:31:37", "B15", "Estética de campanha, sensibilidade e festival"),
    ("00:31:37", "00:32:49", "B16", "Metáfora da casa, arquitetura, harmonia e jazz"),
    ("00:32:49", "00:33:47", "B17", "Retorno final a Léo e recusa em gastar a fala"),
]

RESUMO_BLOCO = {
    "B01": "Renan atribui a Léo uma posição de possível convergência e critica a dinâmica que transforma o debate em ambiente de atrito.",
    "B02": "O corte dirige críticas à participante e questiona a presença de um contraditório conservador; a conclusão é política, não um censo do evento.",
    "B03": "Há mudança de fonte: o áudio reproduz clipe de outro evento com Lorena, que não é Malévola, e apresenta nomes ligados ao Missão.",
    "B04": "Renan propõe consulta prévia antes de debates e resume sua objeção ao formato como política do espetáculo.",
    "B05": "Ele defende a participação de Léo sem transformá-lo em personagem permanente e faz autocrítica sobre a própria conduta.",
    "B06": "O festival é apresentado como alternativa de convivência; a terapia de grupo é metáfora de autoconhecimento, não diagnóstico clínico.",
    "B07": "Bonome admite que não era a melhor presença no debate; Renan usa a fala para defender limites de participação.",
    "B08": "Renan critica rótulos e recupera Cleitinho como exemplo de alguém que pode errar e aprender; a avaliação permanece subjetiva.",
    "B09": "O vexame da marca e o relato do megafone articulam reputação, conflito físico e responsabilidade do grupo, sem decidir a controvérsia jurídica.",
    "B10": "Um superchat pede maturidade; Renan contrapõe o mundo real ao X e atribui a Yan uma melhora pessoal após deixar a plataforma.",
    "B11": "A alteridade é defendida como abertura a sensibilidades diversas, mas Pavanato é excluído desse campo em linguagem maniqueísta.",
    "B12": "Renan desloca a crítica da direita para um problema espiritual que se expressaria em escolhas estéticas; é juízo normativo, não evidência mensurável.",
    "B13": "Cestaro é louvado como profeta e Renan nega ter abandonado sua identidade, afirmando que amadureceu sem deixar de ser ele mesmo.",
    "B14": "O Missão é defendido como espaço de agregação; a migração para o Valet Plus é convocação comercial e organizacional.",
    "B15": "A estética da militância é elogiada, mas a sensibilidade deve ser temperada por experiências de vida, inclusive noturnas e imperfeitas.",
    "B16": "A reforma da casa funciona metáfora de arquitetura política: harmonia não significa uniformidade e o jazz é exemplo de convivência.",
    "B17": "Renan encerra recusando expor mais o caso e chama Léo de pessoa ótima, mantendo a distinção entre apreço pessoal e crítica política.",
}

NOTAS = {
    "00:00:08": "A fórmula de espaço ecumênico é proposta de Renan, não reconhecimento de neutralidade do debate.",
    "00:04:21": "Lorena é identificada no clipe; não confundir com Mariana Alves, conhecida como Malévola.",
    "00:04:38": "A piada sobre axila é preservada literalmente; sua análise não autoriza atribuir intenção não demonstrada.",
    "00:05:22": "A consulta prévia é regra proposta pelo falante, não norma já comprovada do partido.",
    "00:05:29": "A expressão política do espetáculo resume a objeção ao formato, não um fato judicial.",
    "00:07:30": "A defesa de Léo reconhece sua utilidade sem lhe atribuir papel de participante permanente.",
    "00:07:39": "A comparação com reality show é metáfora de exposição contínua.",
    "00:08:36": "O nome aparece com variação no ASR; a narrativa usa Pavanato sem alterar o literal.",
    "00:11:20": "A proposta de parar debates é circunscrita pelo próprio falante; não equivale a rejeitar qualquer contraditório.",
    "00:12:04": "Bonome admite erro de cálculo sobre o ambiente do debate.",
    "00:13:45": "Interlocutor não identificado defende a autoidentificação de Lorena contra novos rótulos.",
    "00:15:41": "Vexame é avaliação reputacional de Renan, não métrica de audiência.",
    "00:16:30": "O megafone é relato secundário dentro do corte; não substitui imagens integrais, laudo ou classificação oficial.",
    "00:17:23": "O conteúdo seguinte é superchat lido por Renan, não fala própria.",
    "00:17:56": "A afirmação sobre o Twitter é juízo retórico; o vídeo integra um ecossistema digital real.",
    "00:18:05": "Renan relata uma observação de Yan; a base não contém declaração direta de Yan.",
    "00:18:24": "A grafia ASR Vet Plus corresponde ao nome comercial Valet Plus usado na descrição.",
    "00:20:22": "A exclusão de Pavanato da alteridade é uma escolha política explícita, não um dado neutro.",
    "00:22:31": "Espiritualidade é categoria de interpretação do falante, sem instrumento de medição.",
    "00:23:31": "Profeta é elogio retórico a Cestaro, não qualidade verificável.",
    "00:24:53": "Renan sustenta continuidade identitária e melhora pessoal; a alegação é autorreferencial.",
    "00:25:17": "A frase é reconstruída pelo ASR com hesitações; a ideia atribuída é a de pouca agregação do Missão.",
    "00:27:24": "Pergunta de espectador seguida por resposta de Renan no mesmo corte.",
    "00:27:40": "Renan erra o endereço do aplicativo e promete correção no chat; a descrição oficial usa Valete+.",
    "00:29:03": "Bando sagrado é metáfora de unidade política, não organização paramilitar.",
    "00:29:34": "Temperar a sensibilidade é conselho normativo; não há base para inferir psicologia dos destinatários.",
    "00:31:37": "Casa e arquitetura organizam a metáfora final; não descrevem imóvel literal.",
    "00:32:49": "Renan recusa gastar a fala com o tema, encerrando a exposição detalhada.",
    "00:33:31": "A recusa de gravar explicação é decisão editorial do falante.",
    "00:33:41": "O elogio final a Léo coexiste com as críticas anteriores; não há contradição lógica automática.",
}


def bloco_atual(ts):
    s = seg(ts)
    for inicio, fim, codigo, titulo in BLOCOS:
        if seg(inicio) <= s < seg(fim):
            return codigo, titulo
    return BLOCOS[-1][2], BLOCOS[-1][3]


def locutor(ts):
    s = seg(ts)
    if seg("00:04:14") <= s <= seg("00:04:45"):
        return "Clipe do debate original — vozes não diarizadas"
    if seg("00:11:57") <= s <= seg("00:12:04"):
        return "Bonome — clipe reproduzido"
    if seg("00:13:39") <= s <= seg("00:13:59"):
        return "Interlocutor não identificado"
    if seg("00:17:23") <= s <= seg("00:17:35"):
        return "Renan Santos — leitura de superchat"
    if ts == "00:18:05":
        return "Yan — relatado por Renan Santos"
    if seg("00:27:24") <= s <= seg("00:27:28"):
        return "Espectador e Renan Santos — troca no corte"
    return "Renan Santos"


def gerar_cronologia():
    transcript_path = BASE / "dados" / "transcripts" / "transcript_ts_zDYLnB8lB6g.txt"
    blocos = []
    for linha in transcript_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\[(\d{1,2}:\d{2}:\d{2})\]\s*(.+)$", linha)
        if m:
            blocos.append((m.group(1), m.group(2).strip()))
    if len(blocos) != 444:
        raise RuntimeError(f"Contagem inesperada da transcrição: {len(blocos)}")
    linhas = [
        "### 3.1 Escopo, fidelidade e cadeia de fontes",
        "",
        "A tabela seguinte reproduz **os 444 blocos** da transcrição timestampada do corte, sem supressão de hesitações, erros de reconhecimento ou mudanças de voz. A coluna literal preserva o ASR; nomes e palavras são esclarecidos somente na coluna analítica. A duração registrada é de 2.027 segundos e o último bloco começa em `00:33:41`.",
        "",
        "**Distinção de arquivos:** o cabeçalho automático dos volumes usa a transcrição simples `transcript_zDYLnB8lB6g.txt`; esta cronologia e o gate C10 usam a versão timestampada `transcript_ts_zDYLnB8lB6g.txt`. A diferença é de apresentação temporal, não de autorização para corrigir silenciosamente o ASR.",
        "",
        f"* Transcrição simples: [{transcript_path.name.replace('_ts_', '_')}]({arquivo('dados/transcripts/transcript_zDYLnB8lB6g.txt')}) | SHA-256: `6abbe1b92f727f95a615ef389d4463e4716d1d8a02700e0b5a0455e7c36be8d1`",
        f"* Transcrição timestampada: [{transcript_path.name}]({arquivo('dados/transcripts/transcript_ts_zDYLnB8lB6g.txt')}) | SHA-256: `1b2f0afee0bc4a0f6ccf0789b0df6d43bc99ea9db30ccc906e3ac4376d29ae5e`",
        f"* Pronunciamento oficial do RedCast: [transcript_ts_uPgY1wl8TUM.txt]({arquivo('dados/transcripts/transcript_ts_uPgY1wl8TUM.txt')}) | SHA-256: `4de279c5f22c6ab4ae691d33757991c21543e21493ee8d5dacd1716bcdcf5bb8`",
        f"* Metadados do pronunciamento: [meta_uPgY1wl8TUM.json]({arquivo('dados/meta/meta_uPgY1wl8TUM.json')}) | SHA-256: `a20d2d224a0c6b58f30fce07cad3eb2e9a4520610a9a966a300c95b37f027193`",
        f"* Lead arquivado da F5: [f5_malevola_20261123.txt]({arquivo('dados/misc/f5_malevola_20261123.txt')}) | SHA-256: `80b103c357b1e1e6b83ca0363813e7b9e00d056a1899b08dd192809832353305`",
        f"* Extrato jurídico oficial: [base_legal_r222_20261124.txt]({arquivo('dados/misc/base_legal_r222_20261124.txt')}) | SHA-256: `1c8f1cca89160c76b79445b9344ef794eb41098d1b91fac40e4888537ede0632`",
        "",
        "**Limites de atribuição:** o bloco de Lorena pertence a clipe de outro evento; Bonome também aparece em trecho reproduzido; há um interlocutor não identificado; o superchat é lido por Renan; e a observação atribuída a Yan não é uma declaração direta dele nesta base. Fora dessas exceções, o falante principal é Renan Santos. A diarização não permite medir gestos, expressões faciais ou entonação.",
        "",
        "### 3.2 Mapa de blocos analíticos",
        "",
        "| Bloco | Intervalo no corte | Conteúdo |",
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
    for ts, texto in blocos:
        codigo, titulo = bloco_atual(ts)
        voz = locutor(ts)
        nota = NOTAS.get(ts, RESUMO_BLOCO[codigo])
        marcador = f"**{codigo}** — {titulo}"
        literal = f"“{celula(texto)}”"
        linhas.append(f"| `{ts}` | {celula(marcador)} | {literal} | **{celula(voz)}** — {celula(nota)} |")
    linhas.extend([
        "",
        "### 3.4 Leitura contínua dos blocos",
        "",
        "**B01 — O ponto de partida é a condição de participação.** Renan não apresenta o caso como um acidente isolado, mas como o resultado de um ambiente em que personalidades da internet são colocadas em um mesmo espaço sem mediação suficiente. A afirmação de que Léo poderia ocupar uma posição ecumênica é uma tese de Renan. Ela convive com a crítica ao formato e antecipa a defesa posterior de que o engenheiro não precisa se tornar um personagem de exposição contínua. O corte, portanto, começa distinguindo a pessoa do papel que o evento lhe atribui.",
        "",
        "**B02 — A crítica ao debate ganha um alvo coletivo.** O falante ataca a participante e o suposto equilíbrio conservador do encontro, mas a base não contém a íntegra do evento. Não é possível verificar a representatividade dos participantes, a ordem das falas ou o contexto de cada interrupção. A conclusão deve permanecer no plano do diagnóstico político de Renan. Tratar a descrição do corte como inventário completo dos 25 participantes seria uma extrapolação.",
        "",
        "**B03 — A fonte muda dentro do próprio corte.** O bloco de Lorena não é uma fala de Malévola. Essa distinção é decisiva porque o incidente posterior envolve Mariana Alves, conhecida como Malévola, e o clipe apresenta outra participante. O ASR registra expressões e nomes de modo imperfeito, preservados na tabela. A análise usa a grafia Lorena e o nome comercial do Missão sem alterar o literal. A mistura de eventos é transparente no áudio, mas exige atenção para não colocar na boca de Malévola uma fala que não é sua.",
        "",
        "**B04 — A regra proposta é organizacional.** Renan formula uma consulta prévia antes da participação em debates e critica a política do espetáculo. Isso não demonstra que já exista um regulamento escrito, nem que todos os integrantes estejam sujeitos à mesma prática. A proposta deve ser lida como exercício de liderança e resposta reputacional. O valor analítico está na tentativa de substituir exposição improvisada por escolha deliberada de participação.",
        "",
        "**B05 — A defesa de Léo não é uma absolvição integral.** Renan reconhece que o engenheiro pode ser útil sem estar cronicamente online. A formulação preserva a pessoa e critica o personagem. A autocrítica aparece como contrapeso: se o grupo também erra na forma de disputar, não pode exigir pureza unilateral. Isso não resolve a responsabilidade pelo episódio, mas impede que a crítica se transforme em afastamento pessoal automático.",
        "",
        "**B06 — O festival funciona como alternativa de convivência.** Renan apresenta encontros presenciais e a vida do partido como espaço de formação e pertencimento. A expressão terapia de grupo é metáfora, não diagnóstico. O bloco desloca o foco do conflito digital para a construção de vínculos e quadros políticos. É uma proposta de cultura organizacional cujo êxito não pode ser medido por este único vídeo.",
        "",
        "**B07 — O reconhecimento de Bonome delimita a autocrítica.** Bonome admite que não era a melhor situação estar naquele debate e que participou por interesse em temas. Renan aproveita a admissão para sustentar que encontros sem critério produzem arrependimento. A fala tem valor de depoimento sobre a percepção de um participante, mas não esclarece sozinha o que ocorreu com Léo ou Malévola.",
        "",
        "**B08 — O aprendizado é apresentado como possibilidade.** Renan critica a redução das pessoas a rótulos de idiotice e usa Cleitinho como exemplo de quem pode errar e melhorar. O juízo sobre Cleitinho é subjetivo e não vem acompanhado de série temporal de condutas. A função retórica é manter aberta a correção sem normalizar toda ofensa. O bloco também prepara a distinção entre crítica política e desumanização que aparecerá mais adiante.",
        "",
        "**B09 — Reputação e violência são conectadas, mas não confundidas.** Renan declara que a marca passou por um vexame e relata que Malévola atingiu Léo com megafone. O contato físico também é admitido por Malévola no pronunciamento oficial e descrito no lead jornalístico arquivado. Isso sustenta a existência de um episódio físico, não a classificação de tentativa de homicídio. O relato de Gabriel Piauí e a linguagem sobre a marca pertencem ao campo da gestão de crise. Sem imagens integrais, laudo e Boletim de Ocorrência, a narrativa não pode decidir dolo, lesão ou autoria penal.",
        "",
        "**B10 — O superchat funciona como voz externa internalizada.** O espectador pede maturidade e o fim do palco para figuras desconhecidas. Renan lê a mensagem e depois desenvolve sua própria tese sobre o mundo real e o abandono do X. A observação de que Yan o considerou melhor após deixar a plataforma é relato de Renan, não declaração colhida diretamente de Yan. A migração para o Valet Plus é uma escolha de plataforma, não prova de que o problema da exposição tenha sido eliminado.",
        "",
        "**B11 — A alteridade possui um limite explícito.** Renan defende abertura a sensibilidades diversas e, no mesmo movimento, exclui Pavanato por meio das categorias demônio e mal. A tensão é o principal problema normativo do bloco: o princípio da convivência não é aplicado universalmente. Isso não autoriza inferir intenção oculta do falante, porque o limite é dito. A análise deve registrar a fronteira tal como formulada e suas consequências para a coerência do discurso.",
        "",
        "**B12 — A espiritualização do conflito substitui evidência por interpretação.** Renan atribui à direita um problema espiritual que se expressaria na estética. A categoria não é operacionalizada e não há instrumento para verificar o diagnóstico. O bloco revela uma moralização da política: a aparência deixa de ser preferência estética e passa a ser indício de caráter. Essa é uma leitura possível do discurso, não uma medida da direita como conjunto.",
        "",
        "**B13 — Continuidade pessoal e amadurecimento são afirmados juntos.** Cestaro é descrito como profeta e Renan nega a morte do velho Renan. A fórmula busca preservar identidade e reconhecer mudança. A alegação de que o Renando prendeu, matou e agregou pouco é apresentada em ASR hesitante; a interpretação se limita à autocrítica de pouca agregação do Missão. Não há série de dados que quantifique essa agregação.",
        "",
        "**B14 — O partido é vendido como espaço de acolhimento.** Renan associa a correção de rota à possibilidade de tornar as pessoas mais felizes e convoca o público para o Valet Plus. O bloco tem dimensão comercial e organizacional. O erro no endereço do aplicativo é corrigido em voz alta, o que demonstra espontaneidade, mas não altera a direção da mensagem. A promessa de participação em espaços do aplicativo é prospectiva e não pode ser tratada como entrega já realizada.",
        "",
        "**B15 — A sensibilidade é elogiada e, ao mesmo tempo, limitada.** Renan valoriza a estética produzida pela militância e a figura dos jovens sensíveis. Em seguida, propõe que essa sensibilidade seja temperada por experiências de vida, vida noturna e imperfeição. A recomendação é normativa. Ela não demonstra que jovens sensíveis sejam politicamente ingênuos, nem que a experiência noturna produza automaticamente maturidade. O bloco mostra uma tentativa de conciliar acolhimento e endurecimento.",
        "",
        "**B16 — A casa é a metáfora de organização política.** Reformar, arquitetar e buscar harmonia descrevem a construção de um espaço comum. O jazz aparece como exemplo de convivência sem eliminar diferenças. A metáfora é coerente com a defesa da alteridade, mas não resolve a exclusão anterior de Pavanato. O valor está em apresentar unidade como composição, e não como uniformidade.",
        "",
        "**B17 — O encerramento preserva a pessoa e encerra a exposição.** Renan diz que não gastará um centavo da fala sobre o assunto, recusa gravar explicação e chama Léo de pessoa ótima. A sequência não absolve o episódio nem revoga as críticas ao formato. Ela estabelece um limite: a defesa pública de Léo não precisa se converter em retratação integral. O dossiê encerra sem inventar uma decisão institucional que o vídeo não contém.",
    ])
    return "\n".join(linhas)


SINTESE_EXECUTIVA = """
| Indicador Estratégico | Métrica / Status | Avaliação Metodológica |
| :--- | :--- | :--- |
| **Identificador canônico** | `R222` | Corte de 33m47s, publicado em 23/11/2026 |
| **Canal / alcance** | Cortes do MBL (`@CortesdoMBL`) | 522 mil inscritos; 7.420 views; 293 likes |
| **Base de comentários** | 60 mensagens / 41 autores / 196 curtidas | Universo pequeno, porém integralmente auditado |
| **Gate temporal** | Resolução mediana de 3.600 s | Cadência por minuto e Regra 4 inaplicáveis |
| **Protocolo forense** | 0 scripts; 0 perfis suspeitos; 0 TTPs | Ausência de sinal não equivale a prova de organicidade |
| **ACH** | **INCONCLUSIVO — base sem evidência discriminante** | H1 e H2 não separadas; H3 sem suporte material |
| **Núcleo qualitativo** | Renan critica o formato, defende a participação de Léo e relata o incidente | Separar fala própria, clipes e superchat |
| **Controvérsia externa** | Léo e Malévola apresentam versões divergentes no RedCast | Não há classificação criminal comprovada |

### Resumo operacional

O vídeo é um corte de pronunciamento de Renan Santos sobre o episódio envolvendo Engenheiro Léo e Mariana Alves, conhecida como Malévola. O objeto primário analisado, contudo, não é o debate integral. É uma edição de 2.027 segundos publicada pelo canal Cortes do MBL, com 444 blocos de ASR. Essa delimitação importa: o corte permite verificar o que Renan disse, mas não reconstruir sozinho a totalidade do encontro, a ordem completa das falas ou as imagens do contato físico.

O argumento central passa por três movimentos. Primeiro, Renan critica o ambiente do debate e a política do espetáculo, propondo consulta prévia antes da participação de integrantes do grupo. Segundo, defende Léo como pessoa útil e afirma que ele não precisa se tornar um personagem de exposição contínua. Terceiro, diante da repercussão do episódio, relata o contato com megafone e trata a marca do grupo como atingida por um vexame. A defesa da pessoa convive com a cobrança de responsabilidade política.

O pronunciamento oficial do RedCast acrescenta o contraditório. Malévola afirma ter sofrido transfobia e admite o uso do megafone; Léo classifica o episódio como tentativa de assassinato e alega risco a um menor; o próprio RedCast corrige a alegação de que o participante retirado era menor. O lead arquivado da F5 confirma a identificação dos envolvidos e relata a admissão do megafone, mas o corpo da matéria é paywalled. Não entram na base laudo médico, Boletim de Ocorrência, imagens integrais ou classificação oficial. O dossiê, por isso, não imputa homicídio, lesão grave, transfobia dolosa ou racismo.

A análise de discurso identifica uma tensão entre alteridade e exclusão. Renan defende abertura a diferentes sensibilidades, mas retira Pavanato desse campo ao associá-lo ao demônio e ao mal. Da mesma forma, critica a redução das pessoas a rótulos enquanto também usa categorias morais fortes para interpretar a direita. Não se trata de contradição lógica automática, mas de um limite na aplicação do princípio de convivência. O texto registra o limite porque ele é explícito, sem atribuir intenção oculta ao falante.

A camada semiótica é deliberadamente limitada. O ASR não permite afirmar expressão facial, gesto, distância entre participantes ou entonação. O que se pode verificar é a seleção editorial do corte: clipe de Lorena, fala de Bonome, interlocutor não identificado, leitura de superchat e relato de Yan aparecem como camadas distintas. Confundir essas vozes produziria falsa atribuição, especialmente se a participante do clipe fosse tratada como Malévola.

O público é majoritariamente interno e crítico à forma de condução do caso. Há apoio à saída ou ao puxão de orelha em Léo, defesa de sua contribuição técnica, cobrança de coerência em relação a Artur, elogio à autocrítica e crítica à teatralização da lesão. As duas mensagens mais curtidas somam 75 das 196 curtidas, e o Gini de 0,809 mostra concentração. Isso descreve a base coletada, não o eleitorado, não o partido inteiro e não a opinião pública nacional.

O Protocolo Forense em 7 Camadas não encontra evidência discriminante. A entropia média de 4,037 bits por caractere e os 60 textos únicos afastam a hipótese simples de copy-paste, mas não demonstam autonomidade. O campo `is_reply` da fonte é sempre verdadeiro; a classificação de 34 raízes e 26 respostas usa `parent_id`. Mensagem única não prova organicidade, escárnio não é bot e volume de comentários não prova coordenação. O veredito correto é a inconclusividade do ACH.

O valor estratégico do caso está na fronteira entre correção interna e espetacularização. A cura reputacional dependeria de critério consistente para participação, contraditório proporcionado aos envolvidos e separação entre relato, prova e classificação jurídica. O dossiê não recomenda expulsão nem absolvição: recomenda que qualquer decisão institucional futura seja apoiada em elementos que esta base ainda não contém.

### Perguntas que o corte responde — e as que não responde

| Pergunta | Resposta sustentada | Limite |
| :--- | :--- | :--- |
| Renan critica o formato do debate? | Sim, expressamente, e propõe consulta prévia | Não demonstra regulamento escrito |
| Renan defende a presença de Léo? | Defende a pessoa e rejeita exposição permanente | Não absolve toda conduta do episódio |
| Houve relato de megafone? | Sim, no corte e no pronunciamento oficial | Faltam imagens integrais e laudo |
| Há fala isolada de Malévola no corte? | Não | O clipe de Lorena é outra participante |
| A base prova tentativa de homicídio? | Não | A classificação é retórica de Léo |
| O comentário foi coordenado? | Não há evidência suficiente | A cadência temporal é inaplicável |
| A audiência apoia ou rejeita o grupo? | Há ambos, com predomínio de debate interno | A base não é representativa da população |
"""


AUDITORIA_CENA = """
| Atributo cênico | Constatação pericial | Implicação investigativa |
| :--- | :--- | :--- |
| **Natureza do objeto** | Corte de pronunciamento, não transmissão ao vivo | Não há chat ao vivo sincronizado |
| **Duração** | 2.027 segundos; 444 blocos ASR | Cronologia integral possível no corte |
| **Falante principal** | Renan Santos | Atribuição padrão, com exceções explícitas |
| **Clipe de Lorena** | Outro evento, inserido no corte | Não é fala de Malévola |
| **Fala de Bonome** | Trecho reproduzido | Depoimento sobre a experiência no debate |
| **Interlocutor sem identificação** | Questiona rotulagem de Lorena | Voz mantida como não identificada |
| **Superchat** | Lido por Renan | Conteúdo de terceiro, não fala própria |
| **Yan** | Observação relatada por Renan | Não é declaração direta de Yan |
| **Malévola e Léo** | Não têm fala isolada neste corte | Contraditório vem do pronunciamento oficial |
| **Imagens e corpo** | Não avaliados por ASR | Nenhuma inferência facial ou gestual |
| **Edição** | Alterna comentário, clipe e leitura de mensagem | Exige rastreabilidade de fonte por bloco |

### Presença em estúdio e limites da cena

O corte não permite montar uma lista confiável de quem estava fisicamente no estúdio de Renan. O que aparece é a voz principal dele, trechos de áudio de outros contextos e a leitura de uma mensagem. Por isso, a auditoria de presença se limita à atribuição de vozes. Não se afirma que Lorena, Bonome, Malévola, Léo, Pavanato ou Yan estivessem no mesmo ambiente de gravação do pronunciamento.

A mudança para o clipe de Lorena é particularmente sensível. O vídeo trata de um episódio com Malévola, mas a participante citada no trecho é Lorena. A semelhança temática não autoriza fundir identidades. A tabela cronológica preserva o ASR e a coluna de voz marca o bloco como clipe de debate original. Essa separação é uma defesa contra falso testemunho documental.

Bonome aparece em fala reproduzida e admite que não era a melhor situação participar do debate. O conteúdo é relevante para a tese de Renan sobre escolha de participantes, mas continua sendo um extrato. Sem a íntegra, não é possível verificar se a admissão foi editada, quais perguntas antecederam a resposta ou como o restante do grupo reagiu.

O trecho entre 13m39s e 13m59s contém um interlocutor cuja identidade não é isolada. A fala defende a autoidentificação de Lorena e critica novos rótulos. O dossiê não atribui a voz a Renan por conveniência, embora o contexto possa sugerir continuidade. A prudência metodológica é manter a incerteza.

A leitura do superchat é reconhecida pela própria introdução de Renan. A mensagem pede maturidade e critica o palco dado a pessoas desconhecidas. O comentário serve ao argumento do falante, mas não é prova de consenso. Trata-se de uma mensagem selecionada no vídeo, não de uma enquete. A seção de público do Volume 03 examina a base separadamente.

A observação atribuída a Yan também é indireta. Renan conta que Yan o viu melhor depois de abandonar o X. O dossiê registra a autopercepção de Renan e o relato de terceiro, sem apresentar Yan como fonte entrevistada. Não há áudio ou texto direto de Yan nos insumos.

A semiótica disponível é textual. O ASR registra hesitações, repetições e erros de reconhecimento, mas não permite medir ironia, agressividade, constrangimento ou dominância pela entonação. A análise de linguagem se apoia no conteúdo lexical e na organização argumentativa. Qualquer descrição de expressão facial ou linguagem corporal seria inventada nesta base.

### Dinâmica de edição e efeito de enquadramento

O corte começa pela crítica ao ambiente e termina pelo elogio a Léo. Es percurso produz um arco de defesa da pessoa com responsabilização do formato. A ordem não é neutra: o espectador recebe primeiro o diagnóstico do conflito e só depois o relato do incidente físico. Isso não prova manipulação intencional, mas delimita o enquadramento.

A inserção de Lorena no meio da narrativa amplia o exemplo para além do episódio específico. O bloco critica piadas sobre aparência e, ao mesmo tempo, reproduz a piada. O efeito é ambíguo: o corte condena o rótulo enquanto o reencena. A análise deve registrar os dois movimentos, sem converter ambiguidade em intenção oculta.

O superchat funciona como validação externa dentro do próprio vídeo. Ao ler uma mensagem que pede maturidade, Renan mostra que parte da audiência compartilha sua crítica. A mensagem, porém, não representa os 60 comentários minerados nem o público total. A distinção entre superchat e comentários permanentes é mantida.

O bloco final reduz a exposição. Renan anuncia que não gastará a fala no assunto e recusa gravar uma explicação adicional. A decisão é compatível com a intenção de encerrar o ciclo de atenção. O dossiê não especula sobre os motivos psicológicos desse limite.

### O que a cena comprova e o que ela apenas sugere

A cena comprova que o corte contém crítica ao formato, defesa de Léo, relato do megafone, leitura de superchat e proposta de migração para o Valet Plus. Ela sugere uma estratégia de reposicionamento do Missão em torno de correção de rota e convivência. Não comprova que o debate inteiro tenha ocorrido como descrito, que todas as pessoas citadas tenham assumido a mesma posição ou que o incidente físico possua a classificação penal alegada.

A auditoria, portanto, trata o corte como evidência do discurso de Renan e como seleção editorial de um conflito maior. O pronunciamento oficial do RedCast é usado para confrontar esse discurso, não para preencher automaticamente lacunas com a versão de qualquer participante.
"""


TRIADE_DISCURSO = """
| Dimensão | Análise |
| :--- | :--- |
| **(a) O Dito** | Crítica ao formato, defesa de Léo, consulta prévia, autocrítica, alteridade com exclusão de Pavanato e relato do incidente |
| **(b) O Oculto / Tabu** | Critério real de expulsão, responsabilidade individual, versão integral do debate, classificação do contato físico e relação com Artur |
| **(c) Semiótica e Linguagem Corporal** | ASR permite léxico, hesitação e ordem da fala; não permite gesto, expressão facial ou entonação |

### (a) O Dito

Renan constrói uma defesa de Léo que não depende de negar o conflito. Ele reconhece a utilidade do engenheiro, afirma que a pessoa é ótima e critica a obrigação de estar cronicamente online. O alvo é o formato que transforma participantes em personagens de reality show. A fórmula desloca a discussão de uma suposta essência de Léo para as condições de exposição.

A resposta organizacional é a consulta prévia. Antes de participar de debates, os integrantes deveriam conversar com o grupo. A proposta aparece como solução para evitar participações improvisadas e proteger a marca. O corte não demonstra que essa consulta já seja uma regra formal, nem como seria aplicada em casos de conflito de interesse.

A autocrítica é seletiva. Renan admite que o grupo também pode errar e usa Bonome como exemplo de arrependimento. Isso cria uma abertura ao aprendizado, mas não produz um procedimento de correção. A linguagem sobre idiotia e rótulos revela a intenção de não reduzir pessoas a categorias fixas.

O relato do megafone é direto no corte, mas permanece secundário. Renan conta o que ocorreu e apresenta a marca como atingida por um vexame. Ele não apresenta laudo, Boletim de Ocorrência ou decisão judicial. A narrativa deve separar o reconhecimento do contato físico da classificação penal que Léo fará no pronunciamento oficial.

A alteridade é o princípio mais amplo. Renan defende conviver com diferentes sensibilidades e valoriza a estética da militância. Em seguida, exclui Pavanato ao associá-lo ao mal. A fronteira é explícita e altera a aplicação do princípio: a alteridade não é universal. Essa é uma tensão normativa verificável no texto.

A metáfora final da casa organiza o projeto político. Harmonia, arquitetura e jazz representam convivência sem uniformidade. A metáfora é coerente com o elogio à diversidade, mas não elimina a exclusão anterior. O fechamento também preserva Léo e encerra a exposição detalhada.

### (b) O Oculto / Tabu

A primeira pergunta não respondida é o critério de decisão. Renan critica debates e propõe consulta, mas não estabelece quem decide participação, quais infrações justificam suspensão ou como o contraditório é assegurado. Sem isso, a regra pode funcionar como discricionariedade de liderança.

A segunda é a responsabilidade pelo episódio. O corte reconhece o contato físico, mas não examina a sequência completa de provocações, a resposta de cada participante ou a atuação da segurança. O pronunciamento oficial apresenta relatos conflitantes. A ausência de imagens integrais impede reconstrução independente.

A terceira é a coerência em relação a Artur. Comentários da base perguntam por que a participação de Artur no RedCast não recebeu a mesma crítica. O corte não contém resposta a essa pergunta. O dossiê registra a lacuna sem presumir que as situações sejam idênticas ou que exista favorecimento.

A quarta é a classificação da violência. A tentativa de assassinato é expressão de Léo no pronunciamento oficial, não conclusão pericial. A base não contém dolo de matar, laudo ou enquadramento oficial. O tema é tratado no gabarito jurídico apenas como limite probatório.

A quinta é a relação entre vida digital e vida real. Renan afirma que o Twitter não existe no mundo real e promove o Valet Plus. A frase é retórica: o corte foi distribuído no YouTube e as interações digitais têm efeitos reais. O tabu está em reconhecer que migrar de plataforma não elimina exposição, reputação ou responsabilidade.

A sexta é a representatividade do público. O superchat e os comentários internos podem reforçar a narrativa do grupo, mas não medem o eleitorado. O dossiê evita transformar 60 mensagens em "opinião pública".

### (c) Semiótica e linguagem corporal

O ASR preserva repetições como a abertura gaguejada e termos com reconhecimento imperfeito. Esses elementos mostram espontaneidade, mas não permitem classificar o falante como nervoso, agressivo ou arrependido. A análise não usa hesitação como indicador psicológico.

A seleção de palavras espiritual, demônio, mal, profeta e bando sagrado cria uma moldura moral. A política deixa de ser apenas disputa institucional e passa a ser campo de caráter. Essa moldura é textual e verificável. A corporalidade, não.

A metáfora do reality show descreve exposição contínua. A metáfora da casa descreve organização. O jazz descreve convivência. As três imagens não são aleatórias: formam uma passagem do espetáculo individual para a composição coletiva.

A tabela cronológica separa vozes para evitar que a força retórica do corte seja atribuída ao locutor errado. Essa é a principal garantia semiótica disponível. Nenhum gesto é inventado e nenhuma entonação é declarada.
"""


PROGNOSTICO = """
| Horizonte | Janela temporal | Vetor estratégico e desdobramentos fáticos |
| :--- | :--- | :--- |
| **D+7 (Tático)** | Primeira semana após a publicação | Consolidação da regra de consulta, esclarecimento do caso e resposta a questionamentos sobre coerência |
| **D+30 (Operacional)** | Primeiro mês | Teste da participação no Valet Plus, disciplina de exposição e consistência das decisões internas |
| **Pleito 2026 (Estratégico)** | Ciclo pós-eleitoral de 2026 | Efeito sobre reputação do Missão, capacidade de agregação e relação entre imagem de renovação e prática de liderança |

### D+7 — tático

O risco imediato é a narrativa se fechar antes da apresentação de elementos adicionais. Se laudo, Boletim de Ocorrência ou imagens integrais vierem a público, o dossiê deverá ser reavaliado. Até lá, a formulação segura é que houve relato convergente de contato com megafone, mas não classificação criminal comprovada.

A proposta de consulta prévia tende a ser cobrada por consistência. Comentários já questionam o tratamento de Artur e a participação de Léo. Uma explicação que diferencie contexto, formato e conduta será mais útil do que uma defesa genérica do grupo.

O encerramento do caso dependerá de comunicação proporcional. Expor detalhes sem provas pode ampliar o vexame reputacional; silenciar completamente pode reforçar a acusação de proteção interna. O horizonte tático é, portanto, de gestão de informação, não de antecipação de resultado judicial.

### D+30 — operacional

O Valet Plus pode funcionar como teste da promessa de menor exposição e maior convivência. A métrica relevante não será apenas adesão, mas participação qualificada, moderação e continuidade. O corte não permite medir esses resultados.

A regra de consulta precisa adquirir forma verificável: registro de decisão, critérios e tratamento de exceções. Sem isso, a narrativa de renovação pode ser percebida como decisão pessoal do líder. O horizonte operacional testa se o discurso da alteridade produz procedimentos inclusivos ou apenas retórica.

A coerência em relação a Pavanato e Artur também tende a permanecer como teste. Se o grupo aplicar a mesma régua a situações semelhantes, a crítica de favoritismo perde força. Se diferenciar sem explicar, a exclusão de Pavanato ficará como evidência de fronteira seletiva.

### Pleito 2026 — estratégico

Como o vídeo já é pós-eleitoral, o horizonte se refere à consolidação do ciclo de 2026, não a uma nova votação presidencial iminente. O efeito possível é a transformação do Missão de movimento de confronto em projeto de agregação. A retórica da felicidade, da casa e do jazz aponta nessa direção.

O principal vetor reputacional é a distância entre discurso e prática. Uma direção que critica a idiotização, mas usa demônio e mal para excluir adversários, pode preservar a polarização. Uma prática de alteridade, ao contrário, precisaria manter diálogo com dissidentes e admitir erro sem transformar toda divergência em defeito moral.

O caso de Léo pode servir como teste de maturidade organizacional. A defesa da pessoa é compatível com responsabilização proporcional. O resultado estratégico não depende de uma absolvição pública nem de uma expulsão exemplar, mas de um critério claro e reprodutível.

### Indicadores de acompanhamento

| Indicador | Sinal de avanço | Sinal de deterioração |
| :--- | :--- | :--- |
| **Regra de participação** | Critério escrito e aplicado a casos comparáveis | Decisões sem explicação ou exceções seletivas |
| **Contraditório** | Espaço para versões dos envolvidos | Relato único apresentado como conclusão |
| **Provas do incidente** | Divulgação documental ou posicionamento institucional verificável | Classificações penais sem elementos |
| **Valet Plus** | Participação e moderação consistentes | Migração sem mudança de práticas |
| **Imagem do Missão** | Autocrítica reconhecida e correção observável | Repetição do espetáculo com novo rótulo |

### Registro metodológico

Os horizontes são cenários condicionais, não previsões. O vídeo não contém decisão judicial, resultado de inquérito ou acordo institucional. O acompanhamento deve atualizar o dossiê quando novas fontes primárias aparecerem, preservando as versões anteriores e registrando a data de cada incorporação.
"""


MATRIZ_ADMIRALTY = """
### 4.1 Critérios de classificação

A matriz separa fato documental, relato, inferência e lacuna. `A1` exige pelo menos duas fontes independentes e verificáveis na base. `B2` indica relato convergente ou evidência parcial. `C3` indica hipótese plausível sem comprovação. `E5` registra informação indisponível. A triangulação 3V usa testemunhal, documental e contexto histórico, mas não transforma três repetições da mesma declaração em três fontes independentes.

| Vértice probatório | Fato | Evidência | Classificação | Veredito |
| :---: | :--- | :--- | :---: | :---: |
| **V1** | O objeto é um corte do canal Cortes do MBL, com 2.027 segundos e 444 blocos ASR | `transcript_ts_zDYLnB8lB6g.txt`; `meta_zDYLnB8lB6g.json` | `A1` | 🟢 **Fato documental confirmado** |
| **V2** | Renan é o falante principal e critica o formato do debate | `transcript_ts_zDYLnB8lB6g.txt`; `meta_zDYLnB8lB6g.json` | `A1` | 🟢 **Fala e contexto documentados** |
| **V3** | Renan propõe consulta prévia antes da participação em debates | `transcript_ts_zDYLnB8lB6g.txt`; `meta_zDYLnB8lB6g.json` | `A1` | 🟢 **Proposta documentada; não prova regra vigente** |
| **V4** | O clipe de Lorena pertence a outro evento e não é fala de Malévola | `transcript_ts_zDYLnB8lB6g.txt`; `meta_uPgY1wl8TUM.json` | `B2` | 🟡 **Identidade contextual preservada** |
| **V5** | Houve relato convergente de contato de megafone com Léo | `transcript_ts_zDYLnB8lB6g.txt`; `transcript_ts_uPgY1wl8TUM.txt`; `f5_malevola_20261123.txt` | `B2` | 🟡 **Existência do episódio bem sustentada; contexto incompleto** |
| **V6** | Léo classificou o episódio como tentativa de assassinato | `transcript_ts_uPgY1wl8TUM.txt`; `meta_uPgY1wl8TUM.json` | `B2` | 🟡 **Classificação atribuída a Léo, não aceita como fato** |
| **V7** | Léo alegou risco a menor e o RedCast corrigiu essa informação | `transcript_ts_uPgY1wl8TUM.txt`; `meta_uPgY1wl8TUM.json` | `B2` | 🟡 **Divergência documentada no próprio pronunciamento** |
| **V8** | O debate integral não integra a base e não foi localizado publicamente | `meta_zDYLnB8lB6g.json`; `transcript_ts_zDYLnB8lB6g.txt` | `E5` | ⚪ **Lacuna probatória declarada** |
| **V9** | A base permanente tem 60 comentários, 41 autores e 196 curtidas | `comments_zDYLnB8lB6g.json`; `auditoria_publico_zDYLnB8lB6g.json` | `A1` | 🟢 **Contagem reproduzida por duas rotinas** |
| **V10** | A base não possui cadência por minuto e não permite aplicar a Regra 4 | `forense_zDYLnB8lB6g.json`; `auditoria_publico_zDYLnB8lB6g.json` | `A1` | 🟢 **Gate temporal confirmado** |
| **V11** | Renan promove migração para o Valet Plus | `transcript_ts_zDYLnB8lB6g.txt`; `meta_zDYLnB8lB6g.json` | `A1` | 🟢 **Convocação e descrição comercial documentadas** |
| **V12** | Não há elementos para afirmar homicídio tentado, lesão grave ou autoria de crime de racismo | `base_legal_r222_20261124.txt`; `f5_malevola_20261123.txt` | `C3` | 🔴 **Enquadramento depende de prova não integrada** |

### 4.2 Triangulação 3V do episódio

**Testemunhal:** Renan relata o contato físico no corte. No pronunciamento oficial, Malévola admite o uso do megafone e Léo descreve o impacto e o sangramento. São declarações de interessados, úteis para localizar o conflito, mas não suficientes para reconstruir a sequência integral.

**Documental:** o lead da F5 identifica os envolvidos, data e local do episódio, e relata a admissão do megafone. A transcrição do pronunciamento oficial registra as versões e a correção do RedCast sobre a presença de menor. O extrato jurídico registra as normas consultadas e o limite probatório.

**Contexto histórico:** a cobertura trata de um episódio ocorrido em gravação de quadro do RedCast, em São Paulo, após eleição. O corte é publicado no dia seguinte. O contexto explica a pressão reputacional, mas não prova a materialidade delitiva.

### 4.3 O que não foi elevado a fato

A tentativa de homicídio permanece como classificação retórica de Léo. A lesão corporal grave permanece sem laudo. A transfobia permanece como alegação de Malévola, sem decisão ou conjunto probatório que permita afirmar dolo específico. O crime de racismo não é imputado porque a equiparação jurisprudencial não substitui a prova dos elementos do tipo.

A ausência de scripts coordenados também não é elevada a fato de organicidade. O ACH permanece inconclusivo. A matriz diferencia evidência ausente de evidência contrária.

### 4.4 Atualização probatória

Qualquer incorporação futura deve registrar a origem, a data e o hash do novo documento. Laudo, Boletim de Ocorrência, imagens ou decisão judicial poderão alterar V5, V6, V7 e V12. Até lá, o dossiê mantém o episódio físico como relato convergente e a classificação penal como questão aberta.
"""


FUNDAMENTACAO_JURIDICA = """
### 5.1 Natureza e limite do gabarito

O quadro abaixo relaciona normas oficialmente consultadas às condutas relatadas. Ele não é parecer, acusação ou decisão. A fonte documental é o extrato local `base_legal_r222_20261124.txt`, que registra os textos do Planalto e as sínteses oficiais do STF consultadas em 24/11/2026. A existência de uma norma em tese não demonstra a presença de seus elementos no caso concreto.

### 5.2 Lesão corporal e injúria

| Dispositivo | Conteúdo verificado | Aplicação hipotética e limite |
| :--- | :--- | :--- |
| **CP, art. 129, caput** | Ofender integridade corporal ou saúde de outrem; detenção de 3 meses a 1 ano | O megafone poderia ser examinado como contato físico; faltam laudo e circunstâncias integrais |
| **CP, art. 129, §1º** | Reclusão de 1 a 5 anos nos resultados ali previstos | Exige resultado como incapacidade habitual superior a 30 dias ou perigo de vida |
| **CP, art. 129, §2º** | Reclusão de 2 a 8 anos nos resultados graves ali previstos | Não há elemento para afirmar incapacidade permanente, enfermidade incurável ou deformidade |
| **CP, art. 129, §3º** | Reclusão de 4 a 12 anos quando resulta morte nas circunstâncias descritas | Não há morte nesta base; não se confunde lesão com tentativa de homicídio |
| **CP, art. 129, §9º** | Reclusão de 2 a 5 anos nas relações domésticas, familiares, de trabalho doméstico, coabitação ou hospitalidade | Não contém identidade de gênero ou orientação sexual |
| **CP, art. 140, caput** | Injúria; detenção de 6 meses ou multa | Exige ofensa concreta à dignidade ou decoro e contexto verificável |
| **CP, art. 140, §2º** | Injúria com violência ou vias de fato aviltantes; detenção de 3 meses a 1 ano e multa, além da violência | Depende da natureza e do meio, não apenas da existência de contato |
| **CP, art. 140, §3º** | Reclusão de 1 a 3 anos e multa para religião ou condição de pessoa idosa/com deficiência | A redação vigente não inclui raça nem identidade de gênero |
| **CP, art. 141, III e §2º** | Aumentos por presença de várias pessoas, facilitação de divulgação e redes sociais | São causas de aumento, não tipos autônomos |
| **CP, art. 145** | Regra de procedência mediante queixa, ressalvada a hipótese do art. 140, §2º, com lesão | A procedência não resolve a existência do crime |
| **CP, art. 147** | Ameaça de mal injusto e grave; detenção de 6 meses ou multa | A retórica de confronto não é automaticamente ameaça penal |

### 5.3 Racismo, injúria racial e interpretação do STF

| Fonte | Regra verificada | Consequência para o caso |
| :--- | :--- | :--- |
| **Lei 7.716/1989, art. 1º** | Discriminação ou preconceito de raça, cor, etnia, religião ou procedência nacional | O texto legal não menciona identidade de gênero |
| **Lei 7.716/1989, art. 2º-A** | Injúria por raça, cor, etnia ou procedência nacional; reclusão de 2 a 5 anos e multa | É o tipo expresso de injúria racial incluído pela Lei 14.532/2023 |
| **Lei 7.716/1989, art. 20** | Praticar, induzir ou incitar discriminação; reclusão de 1 a 3 anos e multa | Exige conduta e elemento subjetivo próprios |
| **Lei 7.716/1989, art. 20, §2º** | Reclusão de 2 a 5 anos e multa quando praticado por meios de comunicação ou redes | O ambiente digital pode ser considerado após a configuração do tipo |
| **Lei 7.716/1989, art. 20-A** | Aumento de 1/3 até metade em contexto de descontração, diversão ou recreação | A piada não elimina a análise; pode agravar se o crime estiver configurado |
| **STF, ADO 26 e MI 4733, 2019** | Homofobia e transfobia enquadradas na Lei do Racismo até lei específica | Equiparação jurisprudencial não prova dolo transfóbico no caso |
| **STF, embargos no MI 4733, 2023** | Atos ofensivos contra LGBTQIAPN+ podem ser injúria racial | Aplicação exige prova da ofensa e da motivação |

A Lei 14.532/2023 alterou a Lei do Racismo e o Código Penal, mas a ementa e os dispositivos transcritos não incluem identidade de gênero ou orientação sexual. A cobertura dessas condutas decorre da interpretação do STF. Confundir a lei com a jurisprudência seria erro material.

### 5.4 Da alegação de assassinato à classificação possível

A expressão tentativa de assassinato é atribuída a Léo no pronunciamento oficial. O corte de Renan não a adota como conclusão. Para além do art. 129, a afirmação envolveria discussão sobre dolo e outros elementos de um crime contra a vida, que não estão demonstrados nesta base. O relato de sangramento, por si só, não estabelece a gravidade legal da lesão.

A alegação de envolvimento de menor merece registro separado. O RedCast corrigiu a informação no mesmo pronunciamento. A correção não absolve ninguém, mas impede que a versão inicial seja tratada como fato consumado.

### 5.5 Procedimento e atualização

Não há Boletim de Ocorrência, laudo, inquérito ou decisão judicial nos insumos. Por isso, o dossiê não indica autor, não calcula pena e não afirma consumação. Se documentos oficiais forem incorporados, a classificação deverá ser revista com base neles, e não em novas repetições dos relatos.

A avaliação jurídica deve preservar três níveis: norma aplicável em tese, elementos necessários e prova disponível. O primeiro nível está documentado. O segundo está parcialmente descrito. O terceiro é insuficiente para imputação.
"""


CONTRADITORIO = """
### 6.1 Versões formalmente registradas

O contraditório não é uniforme. O corte contém a posição de Renan; o pronunciamento oficial contém relatos de Malévola, de Léo e uma correção do RedCast. Os demais citados não têm versão formal integrada nesta base. A tabela não transforma ausência de resposta em confissão.

| Ator citado | Posição oficial / argumento de defesa | Confronto com os dados apurados |
| :--- | :--- | :--- |
| **Renan Santos** | Critica o formato, propõe consulta prévia, defende Léo e relata o megafone | O corte sustenta a fala, mas não contém o debate integral nem prova da classificação penal |
| **Leonardo Calicchio, Engenheiro Léo** | No pronunciamento oficial, classifica o episódio como tentativa de assassinato e relata contato e sangramento | A classificação é retórica; faltam laudo e imagens integrais. O RedCast corrige sua alegação sobre menor |
| **Mariana Alves, Malévola** | Afirma transfobia, relata provocações e admite ter atingido Léo com megafone | A admissão sustenta o contato físico; a base não permite concluir dolo específico ou gravidade da lesão |
| **RedCast** | Diz que o material seria entregue às autoridades, que havia segurança e que está em contato com autoridades | A promessa não comprova entrega efetiva; a correção sobre menor está documentada |
| **Bonome** | Admite que não era a melhor situação estar no debate e que participou por temas interessantes | Depoimento parcial, reproduzido no corte; não esclarece o episódio Léo–Malévola |
| **Lorena** | O clipe mostra sua apresentação e uma autoidentificação associada à axila | Não é Malévola. Não há versão adicional sobre o incidente nesta base |
| **Pavanato** | Não há versão formal no corte | Renan o exclui da alteridade em termos morais; o dossiê não presume sua resposta |
| **Artur** | Não há versão formal no corte | Comentários cobram coerência por sua participação no RedCast; contexto não foi comparado |
| **Yan** | Não há declaração direta | Renan relata que Yan o viu melhor após deixar o X; a atribuição permanece indireta |

### 6.2 Renan Santos

A versão de Renan tem três eixos. O primeiro é a crítica ao formato e à exposição de participantes. O segundo é a defesa da pessoa de Léo. O terceiro é a responsabilidade reputacional do grupo. Esses eixos podem coexistir sem que Renan esteja absolvendo o episódio.

O ponto frágil é a régua. A consulta prévia é apresentada como solução, mas não há critério escrito para suspensão ou expulsão. A exclusão de Pavanato da alteridade também revela que o princípio de convivência possui limite. O contraditório deveria perguntar como esse limite é definido e se situações como a de Artur recebem tratamento equivalente.

O ponto forte é a recusa de transformar a pessoa em personagem. Renan não reduz Léo ao erro e termina chamando-o de pessoa ótima. Isso preserva espaço para correção. A crítica ao formato não depende de desumanização, embora partes da linguagem posterior usem categorias morais fortes.

### 6.3 Leonardo Calicchio, Engenheiro Léo

Léo apresenta o episódio como ataque grave e usa a expressão tentativa de assassinato. Relata contato de megafone e sangramento. A transcrição oficial sustenta que ele fez essas afirmações, mas não que a classificação seja juridicamente correta.

Ele também alega tentativa de agressão a menor. O RedCast corrige a informação no mesmo pronunciamento, afirmando que o participante retirado não era menor. Essa correção é um elemento objetivo do contraditório e deve permanecer visível.

O relato de Léo é compatível com a existência de contato físico. Não é compatível, sem provas adicionais, com a conclusão de tentativa de homicídio. O dossiê não minimiza a violência; apenas separa o relato da classificação.

### 6.4 Mariana Alves, Malévola

Malévola afirma ter sido vítima de transfobia, relata gestos e provocações e admite o uso do megafone. O lead da F5 confirma a identidade e a admissão do megafone. Isso sustenta um episódio físico e uma controvérsia sobre identidade.

A base não contém a íntegra do debate, imagens ou decisão sobre dolo. Portanto, a alegação de transfobia permanece como alegação. Isso não significa descrença; significa que o dossiê não possui elementos para converter a narrativa em fato judicial.

### 6.5 RedCast

O canal anuncia entrega de material às autoridades e diz haver segurança profissional no evento. A transcrição registra essas afirmações. Elas são relevantes porque situam o episódio e o compromisso de apuração, mas não comprovam que a entrega tenha ocorrido.

A correção sobre o menor é especialmente importante. Ela mostra que o pronunciamento continha informação imprecisa e foi corrigido publicamente. O dossiê utiliza a correção como parte do registro, sem apagar a alegação inicial.

### 6.6 Ausência de versão não é prova

Bonome, Lorena, Pavanato, Artur e Yan não apresentam versão formal completa nesta base. A ausência pode resultar do recorte, da escolha editorial ou da falta de documento. O dossiê não interpreta silêncio como culpa, inocência ou acordo.

A pergunta sobre Artur é mantida como questão de coerência, não como acusação de favoritismo. Sem comparar os dois contextos, não é possível concluir que as condutas sejam equivalentes.

### 6.7 Contraditório pendente

Os elementos que permitiriam avançar são imagens integrais, laudo, Boletim de Ocorrência, eventual decisão sobre participação no partido e respostas formais dos citados. Até lá, o dossiê preserva as versões e evita escolher uma como verdade processual.
"""


PUBLICO_ATORES = """
### 12. Atores, threads e circulação da conversa

A seção anterior publica a base integral. Esta leitura qualitativa identifica os atores que organizam a conversa e os temas que recebem curtidas. O rótulo automático **Autores de Msg Única (Orgânicos)** exige correção de interpretação: mensagem única descreve frequência observada, não prova de autonomia. O mesmo vale para escárnio, risadas e emoção.

| Ator | Participação observada | Papel na conversa |
| :--- | :--- | :--- |
| `@kbeca9488` | 1 comentário, 40 curtidas | Defende expulsão de Léo e o trata como desserviço |
| `@Wk1_08` | 5 comentários, incluindo 35 e 11 curtidas | Compara Léo a Pavanato e questiona a relação entre título e capacidade política |
| `@LucasOliveira-dc9ph` | Comentário com 27 curtidas | Pede correção proporcional para alinhar Léo à nova linha de Renan |
| `@deividscosta6161` | 4 comentários | Critica teatralização da lesão e aprova autocrítica à mamãe falei |
| `@JoaoPaulo-ci9md` | Comentário com 14 curtidas | Manifesta nostalgia e critica o risco de manchar a imagem do partido |
| `@luaalbuquerque3037` | 3 comentários | Rejeita expulsão como solução universal e defende contribuição técnica de Léo |
| `@ThiagoAmorim-b7r9g` | Comentário com 4 curtidas | Esclarece que a crítica de Renan mira debates do formato 1x20 |
| `@samuel16917` | Comentário sem curtida registrada | Cobra alinhamento da regra com o caso Artur |
| `@Zidan_10x` | Comentário com 1 curtida | Pergunta por que Artur não recebeu a mesma crítica |
| `@rricardoinf` | Comentário com 6 curtidas | Resume a narrativa de prender, matar, perder e mudar |

A maior thread tem raiz em `@Wk1_08`, com 11 curtidas, e seis respostas. O tema é se possuir doutorado torna alguém capaz e de bom caráter. A discussão é relevante porque opõe formação técnica, caráter e habilidade política. A conclusão do dossiê não é que título irrelevante ou suficiente; é que a base mostra uma disputa de critérios.

Os dois comentários mais curtidos totalizam 75 das 196 curtidas. O Gini de 0,809 e a concentração top-5 de 64,8% mostram que a conversa é desigual. O peso das mensagens não deve ser convertido em proporção de eleitores ou de filiados.

As críticas externas aparecem, mas com baixa tração. Comentários como MBL é mico total na internet, Fora Renan Santos e Nunca mais voto no MBL estão na base. Eles registram rejeição externa, mas não explicam a maioria das interações. O padrão dominante é debate interno sobre reputação e coerência.

A classificação de raízes e respostas usa `parent_id`. O campo `is_reply` da fonte é sempre verdadeiro e não serve para medir conversa. Foram identificadas 34 raízes, 26 respostas, 14 raízes com resposta e taxa de resposta de 43,3%. Esses números descrevem estrutura, não coordenação.
"""


PUBLICO_INCLINACAO = """
### 13. Inclinação do público e reconciliação com o ACH

| Inclinação | Evidência qualitativa | Leitura limitada |
| :--- | :--- | :--- |
| **Correção sem expulsão automática** | Puxão de orelha, defesa da contribuição técnica e crítica à ideia de que tudo termina em expulsão | Tendência visível, sem percentual representativo |
| **Responsabilização reputacional** | Preocupação com a imagem do Missão e com o estilo bolsonarista | O grupo é tratado como marca em disputa |
| **Cobrança de coerência** | Perguntas sobre Artur e aplicação da regra | Lacuna política, não prova de favoritamento |
| **Autocrítica** | Aprovação à crítica da mamãe falei e da teatralização | Reconhecimento seletivo da mudança |
| **Rejeição externa** | Comentários anti-MBL e anti-Renan | Presente, porém com baixo peso de curtidas |

O sentimento classificado é 42 neutros, 12 escárnios, 3 técnicos e 3 elogios. O escárnio não é automação. A entropia média de 4,03 e a mediana de 4,15 indicam textos linguisticamente variados. Os 60 textos são únicos e não há pares Jaccard confirmados. Esses achados afastam copy-paste, mas não identificam coordenação nem espontaneidade.

H1, reação orgânica, e H2, militância emocional sem coordenação central, continuam indistinguíveis. Os comentários são tematicamente coesos e polemizam o grupo, o que é compatível com as duas hipóteses. H3, operação coordenada, não possui suporte material: não há scripts, perfis suspeitos, rede ou TTP. A cadência inválida também impede excluir coordenação pelo ritmo. O veredito permanece **INCONCLUSIVO — base sem evidência discriminante**.

As duas citações de minutagem estão no primeiro decil do vídeo. Uma pergunta em `01:24` e outra em `01:30` mostram atenção ao início do corte, mas a resolução de 3.600 segundos impede alinhar comentários a falas específicas. A Regra 4 não é aplicável.

A inclinação dominante é uma disputa interna entre endurecimento e correção. Isso é compatível com a narrativa de Renan, mas não pode ser apresentado como validação científica do pronunciamento. A base é pequena, coletada em uma janela de 258 minutos e sem amostragem representativa. O relatório descreve o que foi dito e como foi recebido, sem estimar a opinião pública.
"""


CRONOLOGIA_VERBATIM = gerar_cronologia()

NARRATIVA = dict(
    SINTESE_EXECUTIVA=SINTESE_EXECUTIVA,
    AUDITORIA_CENA=AUDITORIA_CENA,
    TRIADE_DISCURSO=TRIADE_DISCURSO,
    PROGNOSTICO=PROGNOSTICO,
    CRONOLOGIA_VERBATIM=CRONOLOGIA_VERBATIM,
    MATRIZ_ADMIRALTY=MATRIZ_ADMIRALTY,
    FUNDAMENTACAO_JURIDICA=FUNDAMENTACAO_JURIDICA,
    CONTRADITORIO=CONTRADITORIO,
    PUBLICO_ATORES=PUBLICO_ATORES,
    PUBLICO_INCLINACAO=PUBLICO_INCLINACAO,
)
