#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]
VIDEO_ID = "AvVuOqtYUHo"
NUM_DOSSIE = "225"


def seg(ts):
    h, m, s = map(int, ts.split(":"))
    return h * 3600 + m * 60 + s


def celula(texto):
    return str(texto).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def arquivo(rel):
    return (BASE / rel).resolve().as_uri()


BLOCOS = [
    ("00:00:00", "00:01:46", "B01", "Teaser de abertura: recorte de conflitos e acusações"),
    ("00:01:46", "00:06:03", "B02", "Tese 1 (Egito/Transfobia) e embate inicial de alta hostilidade"),
    ("00:06:03", "00:07:39", "B03", "Intervenção do professor: distinção entre personalidade e transfobia"),
    ("00:07:39", "00:10:53", "B04", "Daniel e o caso Egito: entrevista Léo Dias, assédio mútuo e deportações"),
    ("00:10:53", "00:11:44", "B05", "Acusação de prisão forjada e menção à polícia de Alexandria"),
    ("00:11:44", "00:14:03", "B06", "Patrimônio, Tigrinho, inclusão laboral e confronto 'na eternidade'"),
    ("00:14:03", "00:15:56", "B07", "Atentado ao pudor no Egito vs. revista íntima na delegacia"),
    ("00:15:56", "00:18:01", "B08", "Primeiro rompimento físico: provocação do bigode, tapa e expulsão"),
    ("00:18:01", "00:19:35", "B09", "Lei egípcia nº 175/2018 (art. 25), Alcorão e crime cibernético"),
    ("00:19:35", "00:22:06", "B10", "Debatedor de 17 anos, governo Lula e defesa parental"),
    ("00:22:06", "00:23:43", "B11", "Pergunta sobre 'construção social', acusação de deboche e revide"),
    ("00:23:43", "00:28:39", "B12", "Tese 2 ('Não devo desculpas') e disputa sobre representatividade trans"),
    ("00:28:39", "00:32:27", "B13", "Gabriel e Clebinhas: apostas, 92% de perdas, Mega-Sena e retratação"),
    ("00:32:27", "00:35:59", "B14", "Inventário cronológico (2020–2026): racismo, Páscoa, Jojo Todynho e MC Mirella"),
    ("00:35:59", "00:38:59", "B15", "Cobrança de seguidor (R$ 50 no Tigrinho), 4M de seguidores e prostituição"),
    ("00:38:59", "00:41:05", "B16", "Entrada de Engenheiro Léo: Uber, fiança e disputa sobre imputação de transfobia"),
    ("00:41:05", "00:43:33", "B17", "Escalada verbal, corte musical em 00:42:03 e reação pós-megafone"),
    ("00:43:33", "00:44:39", "B18", "Encerramento unilateral, justificativa documental e saída"),
]

RESUMO_BLOCO = {
    "B01": "Teaser inicial idêntico em estrutura ao vídeo matriz do RedCast, montado com falas fora de ordem.",
    "B02": "Malévola apresenta a tese de prisão por transfobia no Egito e enfrenta insultos diretos sobre corpo e identidade.",
    "B03": "Debatedor que se declara professor pede desculpas pelos ataques transfóbicos e tenta focar na conduta no Egito.",
    "B04": "Daniel cita entrevista ao Léo Dias e questiona vídeos no Egito; Malévola relata assédio sofrido e revista em van.",
    "B05": "Participante acusa prisão forjada e mídia comprada; Malévola ironiza citando página policial de Alexandria.",
    "B06": "Troca sai de publicidade de apostas e patrimônio para confronto religioso ('na eternidade você vai para onde?').",
    "B07": "Debatedora compara gesto obsceno a prisões de cidadãos egípcios; Malévola distingue o motivo da revista íntima.",
    "B08": "Após comentário sobre 'bigode', Malévola exige retirada de participante, afirma ter dado um tapa e chama segurança.",
    "B09": "Debatedor invoca Lei egípcia 175/2018 (art. 25) e regras islâmicas contra atos homoafetivos.",
    "B10": "Participante que declara ter 17 anos vincula violência a governo Lula e elogia a detenção no Egito.",
    "B11": "Pergunta sobre 'construção social' é interrompida por acusação de risadinha e deboche, seguida de ataque à aparência.",
    "B12": "Segunda tese ('não devo desculpas') desencadeia embate acirrado de representatividade e volume de voz.",
    "B13": "Gabriel cobra pedido de desculpas pelas dívidas em bets e Clebinhas pergunta sobre ética democrática da retratação.",
    "B14": "Lista lida em papel elenca episódios de 2020, 2024, inquérito do RJ (Jojo Todynho) e suposto endereço de MC Mirella.",
    "B15": "Espectador relata prejuízo de R$ 50; Malévola defende ações sociais privadas e generaliza trabalho sexual trans.",
    "B16": "Engenheiro Léo acusa Malévola de gerar crise diplomática/imagem negativa e contesta imputação de transfobia.",
    "B17": "Confronto escala com 'homem biologicamente', cobertura musical em 00:42:03 e gritos pedindo polícia pós-golpe.",
    "B18": "Malévola encerra a participação invocando limite pactuado e registro feminino na certidão de nascimento.",
}

NOTAS = {
    "00:00:01": "Frase de abertura do teaser extraída do incidente de 00:16:19; mesma matriz de edição de R224.",
    "00:01:46": "Malévola abre falando em '30 desocupados', enquanto seu próprio título anuncia 'VS 20 HATERS' e o RedCast anuncia '25'.",
    "00:02:02": "Formulação literal da primeira tese sobre a prisão no Egito.",
    "00:04:00": "Declaração de retificação civil do nome (Mariana) e realização de cirurgia.",
    "00:05:24": "Ataque explícito ('vagina de plástico, não é mulher') que deflagra discussão sobre transfobia na roda.",
    "00:06:06": "Professor pede desculpas pelos comentários transfóbicos e tenta separar crítica à pessoa de ataque ao grupo.",
    "00:07:45": "Daniel cita entrevista ao Léo Dias para contrastar viagens anteriores sem prisão.",
    "00:09:45": "Referência a matéria em jornal local egípcio atribuindo prisão à exposição de terceiros.",
    "00:11:17": "Alegação não documentada de prisão forjada e compra de mídia.",
    "00:12:08": "Admissão de divulgação de apostas ('toda a fazenda') e tentativa de recuperação de conta.",
    "00:13:13": "Pergunta repetitiva ('na eternidade você vai para onde?') destacada também por espectadores de R225 em 12:57.",
    "00:14:35": "Debatedora distingue crime local de gesto obsceno (citando médico e político egípcios) da abordagem posterior.",
    "00:15:30": "Momento destacado por comentadores do canal de Malévola (`@DanielBroonks`, `@Açuk-f1t`) como revés discursivo.",
    "00:16:08": "Início do primeiro incidente físico após piada atribuída sobre 'secando bigode'.",
    "00:17:35": "Malévola verbaliza no áudio ('Eu dei na cara dele'), seguido de protestos sobre xingamentos recíprocos.",
    "00:18:14": "Menção oral à Lei egípcia nº 175/2018, art. 25 (crimes cibernéticos e atentado aos valores familiares).",
    "00:19:38": "Participante declara ter 17 anos; confirma presença de menor apesar do desmentido posterior do RedCast em uPgY1wl8TUM.",
    "00:21:59": "Malévola encerra o bloco reforçando a idade do interlocutor ('Você tem 17 anos').",
    "00:23:17": "Interrupção da pergunta sobre construção social com ataque físico-estético ('dentes até separado').",
    "00:23:43": "Formulação da segunda tese ('eu não devo desculpas a ninguém da internet').",
    "00:26:45": "Debatedora contesta leitura de preconceito sobre sua observação quanto ao tom de voz.",
    "00:28:58": "Gabriel menciona dado de '92%' de endividamento/prejuízo em bets sem indicar fonte primária.",
    "00:32:38": "Início da leitura de controvérsias: episódio racial de 2020 reconhecido como erro cometido quando menor de idade.",
    "00:33:29": "Episódio de Páscoa (2024): Malévola nega ter recusado chocolate e invoca segredo de justiça.",
    "00:34:31": "Citação ao caso Jojo Todynho (2026); Malévola alega que solicitação da delegada não foi aprovada.",
    "00:35:50": "Menção ao endereço de MC Mirella (outubro de 2026); Malévola interrompe antes do fim da leitura.",
    "00:37:47": "Afirmação de que a maioria das pessoas trans trabalha em prostituição, rebatida por participante que cita enfermeira e arquiteta.",
    "00:38:59": "Entrada de Engenheiro Léo na cadeira final.",
    "00:40:56": "Léo contesta acusação de transfobia ('não diga que eu sou transfóbico').",
    "00:41:28": "Léo afirma 'você é homem biologicamente' após desafio mútuo de saída.",
    "00:42:03": "Áudio coberto por trilha musical durante a ação física até 00:42:19 ('Adoro. Para, para.').",
    "00:42:31": "Reação pós-megafone com gritos de 'criminosa', 'bandida' e exigência de polícia e testemunhas.",
    "00:43:36": "Encerramento unilateral de Malévola reivindicando o limite contra transfobia e registro civil feminino.",
}


def bloco_atual(ts):
    s = seg(ts)
    for inicio, fim, codigo, titulo in BLOCOS:
        if seg(inicio) <= s < seg(fim):
            return codigo, titulo
    return BLOCOS[-1][2], BLOCOS[-1][3]


def locutor(ts):
    s = seg(ts)
    if s < seg("00:01:46"):
        return "Montagem de abertura (espelho editorial do RedCast)"
    if seg("00:06:03") <= s < seg("00:07:39"):
        return "Malévola Alves e debatedor (professor)"
    if seg("00:07:39") <= s < seg("00:10:53"):
        return "Malévola Alves e Daniel (debatedor)"
    if seg("00:11:44") <= s < seg("00:14:03"):
        return "Malévola Alves e debatedores (tema patrimônio / religião)"
    if seg("00:15:56") <= s < seg("00:18:01"):
        return "Malévola Alves, debatedor e produção/terceiros (crise do bigode)"
    if seg("00:19:35") <= s < seg("00:22:06"):
        return "Malévola Alves e debatedor de 17 anos"
    if seg("00:28:39") <= s < seg("00:32:27"):
        return "Malévola Alves, Gabriel e Clebinhas"
    if seg("00:38:59") <= s < seg("00:42:03"):
        return "Engenheiro Léo, Malévola Alves e terceiros no estúdio"
    if seg("00:42:03") <= s < seg("00:43:33"):
        return "Engenheiro Léo, produção RedCast e participantes (pós-impacto)"
    if s >= seg("00:43:33"):
        return "Malévola Alves (fala final) e vozes ao fundo"
    return "Malévola Alves e debatedor da rodada"


def gerar_cronologia():
    transcript_path = BASE / "dados" / "transcripts" / "transcript_ts_AvVuOqtYUHo.txt"
    blocos = []
    for linha in transcript_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\[(\d{1,2}:\d{2}:\d{2})\]\s*(.+)$", linha)
        if m:
            blocos.append((m.group(1), m.group(2).strip()))
    if len(blocos) != 1004:
        raise RuntimeError(f"Contagem inesperada da transcrição: {len(blocos)}")
    linhas = [
        "### 3.1 Escopo, fidelidade e cadeia de fontes",
        "",
        "A tabela seguinte reproduz **os 1.004 blocos** da transcrição timestampada do vídeo publicado no canal oficial de Malévola Alves (`@malévolaalvesofc`) em 06/12/2026 — um dia após a publicação da matriz no canal RedCast (`WfZRl_BMIl0`, Dossiê R224). Embora a duração total seja idêntica (**2.685 segundos / 44min45s**), o segmentador ASR produziu `1.004` cues (ante `986` em `WfZRl_BMIl0`), preservados aqui na íntegra sem alteração dentro das citações.",
        "",
        f"* Transcrição simples: [transcript_AvVuOqtYUHo.txt]({arquivo('dados/transcripts/transcript_AvVuOqtYUHo.txt')}) | SHA-256: `393ae20d08fde46d1026245a65108e678859681f95c44a5946fe1d0d8b2d696f`",
        f"* Transcrição timestampada: [transcript_ts_AvVuOqtYUHo.txt]({arquivo('dados/transcripts/transcript_ts_AvVuOqtYUHo.txt')}) | SHA-256: `a7a751ea8ac88188f478f45d41cac5a993bd636dc9e6793613b9650794a0ae5a`",
        f"* Matriz oficial no canal RedCast (R224): [transcript_ts_WfZRl_BMIl0.txt]({arquivo('dados/transcripts/transcript_ts_WfZRl_BMIl0.txt')}) | SHA-256: `8be08ab5cf75569f624bb674fc4de8fc8467c1f482739a21c8145dbfac893616`",
        f"* Pronunciamento prévio do RedCast (23/11/2026): [transcript_ts_uPgY1wl8TUM.txt]({arquivo('dados/transcripts/transcript_ts_uPgY1wl8TUM.txt')}) | SHA-256: `4de279c5f22c6ab4ae691d33757991c21543e21493ee8d5dacd1716bcdcf5bb8`",
        f"* Lead jornalístico arquivado (Folha / F5): [f5_malevola_20261123.txt]({arquivo('dados/misc/f5_malevola_20261123.txt')}) | SHA-256: `80b103c357b1e1e6b83ca0363813e7b9e00d056a1899b08dd192809832353305`",
        f"* Extrato jurídico oficial: [base_legal_r222_20261124.txt]({arquivo('dados/misc/base_legal_r222_20261124.txt')}) | SHA-256: `1c8f1cca89160c76b79445b9344ef794eb41098d1b91fac40e4888537ede0632`",
        "",
        "**Nota sobre espelhamento e título:** o canal de Malévola Alves nomeia o episódio como *\"VS 20 HATERS\"*, divergindo do título do RedCast (*\"X 25 HATERS\"*) e da fala inicial da própria anfitriã no segundo `00:01:46` (*\"30 desocupados\"*). Trata-se de re-publicação integral do mesmo corte de `2.685` segundos, com recepção de público própria.",
        "",
        "### 3.2 Mapa de blocos analíticos",
        "",
        "| Bloco | Intervalo no vídeo | Eixo temático |",
        "| :--- | :---: | :--- |",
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
        "**B01–B05 (`00:00:00`–`00:11:44`) — Abertura espelhada e disputa inicial sobre o Egito.** O vídeo publicado por Malévola reproduz a mesma montagem de abertura do RedCast e entra na primeira tese aos `00:02:02`. A disputa concentra-se na causa da prisão no Egito: transfobia após verificação em delegacia (versão de Malévola) versus atentado ao pudor por vídeos públicos (versão dos debatedores), atravessada por insultos transfóbicos diretos (`00:05:24`) e acusações sem prova de prisão forjada (`00:11:28`).",
        "",
        "**B06–B11 (`00:11:44`–`00:23:43`) — Bets, o primeiro rompimento físico e a presença do jovem de 17 anos.** Os blocos intermediários registram a admissão da publicidade de apostas (`00:12:08`), a pergunta religiosa repetitiva que virou bordão (`00:13:13`), o contra-argumento jurídico da debatedora aplaudida aos `00:15:30`, o tapa verbalizado após a piada do bigode (`00:17:35`) e a participação de um jovem que declara ter **17 anos** (`00:19:38`), contrariando a garantia de ausência de menores dada pelo RedCast em `uPgY1wl8TUM`.",
        "",
        "**B12–B15 (`00:23:43`–`00:38:59`) — Segunda tese, representatividade e inventário de controvérsias.** A recusa em pedir desculpas amplia a cisão interna entre a convidada e debatedores cis/trans sobre quem prejudica ou representa a comunidade LGBTQIAPN+, seguida pelo confronto de Gabriel sobre os alegados `92%` de perdas em bets e pela leitura da ficha cronológica (2020, Páscoa 2024, inquérito do RJ em 2026 com Jojo Todynho e suposta exposição de endereço de MC Mirella).",
        "",
        "**B16–B18 (`00:38:59`–`00:44:39`) — Confronto com Engenheiro Léo, corte musical e encerramento.** Léo entra aos `00:38:59` e a discussão sobre o Uber e suposta crise diplomática rapidamente degenera para a troca de acusações sobre transfobia (`00:40:56`) e sexo biológico (`00:41:28`), culminando no corte com trilha musical em `00:42:03` e nos gritos pós-megafone de `00:42:31`–`00:43:16`. Malévola encerra a participação em `00:43:36` reivindicando coerência com o aviso prévio contra transfobia.",
    ])
    return "\n".join(linhas)


SINTESE_EXECUTIVA = """
| Indicador Estratégico | Métrica / Status | Avaliação Metodológica |
| :--- | :--- | :--- |
| **Identificador canônico** | `R225` | Republicação espelhada no canal da protagonista (06/12/2026) |
| **Canal / alcance** | Malévola Alves (`@malévolaalvesofc`) | 14,6 mil inscritos; 479.950 views; 6.259 likes (taxa 1,423%) |
| **Base de comentários** | 569 coletados / 569 declarados (100,0%) | 463 autores únicos; 4.243 curtidas; Gini 0,9397 |
| **Gate temporal** | Resolução mediana de 86.400 s | `cadencia_valida = false` — Regra 4 inaplicável |
| **Watchlist & perfis** | **0 contas da Watchlist**; 2 perfis sinalizados | `@davifalleiro5870` e `@CeciliaAlves-s5u6k` são reações curtas orgânicas |
| **Veredito ACH (JSON)** | **H2: Militância Emocional Sem Coordenação Central** | Alinhado com fandom/polarização sem evidência de rede automatizada |
| **Relação com R224** | Mesmo corte de 2.685 s (`WfZRl_BMIl0`) | 27 autores comentaram ambos os vídeos; público 11,8x menor que o RedCast |
| **Descoberta fática (Asa A)** | Participante de 17 anos (`00:19:38`) + corte `00:42:03` | Preserva integralmente os eventos da matriz sem edição atenuante própria |

### Resumo operacional

O vídeo `AvVuOqtYUHo` (`Malévola Alves- VS 20 HATERS - (RedCast )`), publicado em 06/12/2026 no canal de Mariana Alves (`44min45s`, `1.004` blocos ASR), constitui o espelho autoral da gravação divulgada na véspera pelo canal RedCast (`WfZRl_BMIl0`, Dossiê R224). Embora apresente contagem numérica distinta no título (*"VS 20 HATERS"* contra *"X 25 HATERS"* no RedCast e *"30 desocupados"* na própria fala de abertura aos `00:01:46`), a auditoria temporal e lexical comprova tratar-se do **mesmo artefato audiovisual editado de 2.685 segundos**, mantendo inclusive o corte musical de `00:42:03` no clímax com Engenheiro Léo e os diálogos do jovem de `17` anos aos `00:19:38`.

Do ponto de vista de inteligência de rede, o valor estratégico de `R225` reside no **contraste comparativo de audiência (Asa B)** frente ao vídeo matriz (`R224`). Enquanto a publicação do RedCast atingiu `1.878.289` visualizações, `6.728` comentários e atraiu **14 contas da Watchlist** de monitoramento político-inorgânico do Observatório (com forte contaminação eleitoral sobre Lula, Bolsonaro e MBL), o espelho no canal de Malévola Alves registrou `479.950` visualizações (`~33x` a base de inscritos de `14,6k`, indicando altíssima tração algorítmica de busca/sugestão), `569` comentários de `463` autores únicos e **zero contas da Watchlist**.

Na leitura do público, a inclinação observada em `AvVuOqtYUHo` combina crítica dura ao despreparo dos debatedores (`@DouglasMoura-k6n`, `538` likes; `@regiscampos344`, `449` likes; `@euweslei`, `125` likes) com ironia dirigida à tese posterior de Léo (`@Pablo_miguel717`, `295` likes: *"Depois ele foi falar que foi tentativa de assassinato KKKKKKK"*), mas também registra rejeição explícita à condução do programa no único comentário crítico ao canal (`@gabrielgoncalves5051`), que denuncia simultaneamente a retirada de participantes respeitosos e a exibição de falas transfóbicas. Os dois perfis sinalizados automaticamente pelo motor forense (`@davifalleiro5870` e `@CeciliaAlves-s5u6k`) revelaram-se, após leitura literal, mensagens curtas de reação afetiva (*"Juro"*, *"❤ malévola lacrou."*, *"😊"*), confirmando o veredito **H2 (Militância Emocional Sem Coordenação Central)** sem evidência de botnet.

### Comparação direta com a matriz (`R224` × `R225`)

| Dimensão Comparada | R224 (`RedCast` — `WfZRl_BMIl0`) | R225 (`Malévola Alves` — `AvVuOqtYUHo`) |
| :--- | :--- | :--- |
| **Data / Duração** | 05/12/2026 / 2.685 s (`44min45s`) | 06/12/2026 / 2.685 s (`44min45s`) |
| **Alcance / Engajamento** | 1.878.289 views / 44.472 likes (`2,728%`) | 479.950 views / 6.259 likes (`1,423%`) |
| **Comentários / Autores** | 6.728 msgs / 4.670 autores (Gini `0,9632`) | 569 msgs / 463 autores (Gini `0,9397`) |
| **Contas da Watchlist** | **14 contas detectadas** (IMC até `100,0`) | **0 contas detectadas** |
| **Sentimento (`escarnio` / `elogio`)** | `23,2%` / `6,9%` | `21,6%` / `8,6%` |
| **Veredito ACH** | `H3` automático (reconciliado em sede pericial) | `H2` (Militância Emocional Sem Coordenação Central) |
"""


AUDITORIA_CENA = """
| Atributo Cênico | Constatação Pericial | Implicação Investigativa |
| :--- | :--- | :--- |
| **Natureza do objeto** | Republicação em VOD (06/12/2026) do corte do RedCast | Live chat residual com apenas 1 registro; análise baseada em VOD |
| **Duração e segmentação** | 2.685 s (`44min45s`) e 1.004 blocos ASR | Mesmo arco temporal da matriz `WfZRl_BMIl0`, sem remoção dos incidentes |
| **Discrepância de título** | Canal anuncia *"VS 20 HATERS"*; abertura fala em *"30"*; matriz fala em *"25"* | Imprecisão promocional de título; não altera o conteúdo gravado |
| **Presença física e segurança** | Roda `1x25` com acionamento do segurança Ricardo (`00:17:56`) | Confirma falha de contenção preventiva antes do contato com Léo |
| **Corte do desfecho (`00:42:03`)** | Trilha musical encobre a transição física entre desafio e gritos pós-golpe | Malévola não publicou versão alternativa sem corte; lacuna visual persiste |
| **Presença de menor** | Participante declara ter **17 anos** (`00:19:38`) | Fato mantido na íntegra também no espelho publicado pela convidada |
| **Censura sonora (ASR)** | Marcações `[ __ ]` em palavrões (`00:01:25`, `00:02:57`, `00:09:53`, `00:16:29`) | Bipes herdados da edição matriz do estúdio |
| **Limites de diarização** | Nomeação segura restrita a Malévola, Daniel, Gabriel, Clebinhas, Ricardo e Léo | Demais participantes tratados por função na rodada |

### Dinâmica de republicação e controle editorial

Ao republicar integralmente o vídeo de `2.685` segundos em seu próprio canal sem suprimir os momentos de maior atrito — inclusive as críticas contundentes sobre o Egito (`00:14:35`–`00:15:30`), a lista de processos e controvérsias (`00:32:29`–`00:35:58`) e a própria frase em que verbaliza o tapa (`00:17:35`) —, Malévola Alves adota estratégia de capitalização integral da controvérsia. Em vez de editar um corte puramente favorável, o canal absorve o artefato completo do RedCast para capturar tráfego orgânico de busca (*#debate #viral*) em uma base própria de apenas `14,6` mil inscritos, multiplicando em mais de `30x` sua audiência habitual.

Do ponto de vista anti-alucinação, aplicam-se as mesmas restrições observadas em `R224`: a transcrição automática não mede gestos faciais, distância física ou gravidade clínica de lesões. O fato de o vídeo espelhado manter idêntico corte sonoro com música (`00:42:03`–`00:42:19`) confirma que nenhuma das duas partes disponibilizou publicamente a gravação bruta contínua do impacto com o megafone.
"""


TRIADE_DISCURSO = """
| Dimensão | Análise |
| :--- | :--- |
| **(a) O Dito** | Enquadramento do episódio como reação legítima a transfobia e reivindicação de autonomia financeira diante da exclusão laboral de pessoas trans |
| **(b) O Oculto / Tabu** | Omissão de resposta sobre caso MC Mirella, ausência de provas documentais egípcias e dependência editorial do próprio corte do RedCast |
| **(c) Semiótica & Linguagem Corporal** | Título reduzido (*"20 HATERS"*), ironia afetiva (*"best"*, *"adoro"*), ostentação defensiva e ruptura performática no clímax |

### (a) O Dito

A fala central de Malévola Alves mantém duas linhas de força complementares: no caso do Egito (`00:02:02`), sustenta que a abordagem policial decorreu de transfobia descoberta em redes sociais e verificada por revista abusiva; no caso das polêmicas digitais (`00:23:43`), recusa pedido de desculpas alegando que as apostas eram permitidas à época (`00:30:02`), que o acesso ao mercado formal é fechado para mulheres trans (`00:12:35`, `00:29:37`) e que críticas ao seu passado ignoram o auxílio financeiro privado que presta a outras pessoas trans (`00:37:14`).

### (b) O Oculto / Tabu

Mesmo publicando o vídeo em canal próprio, Malévola não anexa na descrição (`description_excerpt` vazio em `meta_AvVuOqtYUHo.json`) notas de esclarecimento, documentos do Egito, decisão do processo da Páscoa em segredo de justiça ou resposta à imputação sobre o endereço de MC Mirella (`00:35:50`). O silêncio sobre o mérito desse último episódio e a generalização sobre prostituição trans (`00:37:47`) permanecem como pontos vulneráveis não sanados na republicação.

### (c) Semiótica e Linguagem Corporal

Semiótica textual e de embalagem editorial: a escolha de republicar no próprio canal com tags `#debate #viral #viralvideo` e título simplificado (`VS 20 HATERS`) busca transformar um episódio de crise reputacional (tratado na imprensa policial/celebridades em 21/11) em vitrine de resiliência e enfrentamento. Na interação verbal, a alternância entre afeto irônico (*"amores"*, *"best"*, *"obrigada, beijo"*) e revide estético direto (`00:23:32`) sustenta o apelo de entretenimento percebido nos comentários de fãs (`@YuriySla`, `@yyygo`).
"""


PROGNOSTICO = """
| Horizonte | Janela Temporal | Vetor Estratégico & Desdobramentos Fáticos |
| :--- | :--- | :--- |
| **D+7 (Tático)** | 06/12/2026 – 13/12/2026 | Captura de cauda longa algorítmica a partir do vídeo matriz do RedCast (`1,87M` views) e crescimento acelerado do canal secundário (`14,6k` inscritos) |
| **D+30 (Operacional)** | Dez/2026 – Jan/2027 | Eventual resposta jurídica/administrativa caso Léo ou terceiros aleguem uso não autorizado ou caso o inquérito policial avance em São Paulo |
| **Pleito 2026 (Estratégico)** | Pós-eleitoral 2026–2027 | Consolidação do modelo de "economia da controvérsia" onde ambos os polos monetizam o mesmo conflito enquanto lideranças políticas recuam do formato |

### D+7 (Tático)

A publicação em 06/12/2026 funciona como estratégia clássica de redirecionamento de tráfego: espectadores que assistem ao debate no RedCast (`R224`) ou buscam pelo nome *"Malévola Alves"* migram para o canal próprio (`R225`), gerando uma razão de `32,8` visualizações por inscrito (`479.950 / 14.600`). O engajamento proporcional em comentários (`569`), porém, permanece contido (`1,423%` contra `2,728%` na matriz), indicando consumo passivo de busca e curiosidade viral.

### D+30 (Operacional)

Na janela de 30 dias, a manutenção do vídeo espelhado no ar depende tanto da moderação do YouTube quanto de eventual disputa de direitos autorais/conteúdo com o RedCast ou avanço de procedimentos policiais em São Paulo. Como a publicação preserva a admissão verbal do tapa no primeiro incidente (`00:17:35`) e a confirmação do jovem de `17` anos (`00:19:38`), o próprio espelho passa a servir de peça pública de arquivo em eventuais apurações.

### Pleito 2026 (Estratégico)

Em escala mais ampla, a duplicação do mesmo confronto em canais antagônicos ilustra a assimetria de incentivos do ecossistema digital pós-2026: enquanto atores partidários ligados ao MBL/Missão (`R222`) tratam o episódio como custo reputacional a ser contido por regras de consulta prévia, influenciadores de entretenimento e conflito convertem o desgaste em audiência e reposicionamento de marca pessoal.
"""


MATRIZ_ADMIRALTY = """
### 4.1 Critérios de classificação

Aplicam-se os mesmos critérios de rigor do Dossiê R224 (`A1` exigindo duas ou mais fontes independentes verificáveis; `B2` relato convergente; `C3` hipótese sem autos; `E5` lacuna declarada).

| Vértice Probatório | Fato / Alegação Analisada | Evidência na Base | Classificação | Veredito |
| :---: | :--- | :--- | :---: | :---: |
| **V1** | O vídeo `AvVuOqtYUHo` foi publicado em 06/12/2026 no canal Malévola Alves com 2.685s e 1.004 blocos ASR | `meta_AvVuOqtYUHo.json`; `transcript_ts_AvVuOqtYUHo.txt` | `A1` | 🟢 **Fato documental confirmado** |
| **V2** | O vídeo é espelho do corte publicado na véspera pelo RedCast (`WfZRl_BMIl0`), com duração idêntica (2.685s) | `meta_AvVuOqtYUHo.json`; `meta_WfZRl_BMIl0.json`; `transcript_ts_WfZRl_BMIl0.txt` | `A1` | 🟢 **Espelhamento confirmado em duas bases** |
| **V3** | Participante declara ter **17 anos** em `00:19:38`, divergindo do desmentido geral em `uPgY1wl8TUM` | `transcript_ts_AvVuOqtYUHo.txt`; `transcript_ts_uPgY1wl8TUM.txt` | `A1` | 🟢 **Divergência fática comprovada** |
| **V4** | Ocorreram ataques transfóbicos explícitos na roda (`00:05:24`, `00:17:17`, `00:41:28`) e verbalização de tapa (`00:17:35`) | `transcript_ts_AvVuOqtYUHo.txt`; `transcript_ts_WfZRl_BMIl0.txt` | `A1` | 🟢 **Falas literais comprovadas em áudio** |
| **V5** | Houve contato físico com megafone envolvendo Engenheiro Léo no desfecho, com música em `00:42:03` | `f5_malevola_20261123.txt`; `transcript_ts_uPgY1wl8TUM.txt`; `transcript_ts_AvVuOqtYUHo.txt` | `B2` | 🟡 **Episódio físico sustentado; instante sem áudio direto** |
| **V6** | Malévola admitiu divulgação passada de apostas/Tigrinho (`00:12:08`, `00:30:02`) e fala de 2020 (`00:32:47`) | `transcript_ts_AvVuOqtYUHo.txt`; `transcript_ts_WfZRl_BMIl0.txt` | `A1` | 🟢 **Admissões registradas em áudio** |
| **V7** | Versões sobre causa única da prisão no Egito, "tentativa de assassinato" e inquérito RJ/MC Mirella | `transcript_ts_AvVuOqtYUHo.txt`; `transcript_ts_uPgY1wl8TUM.txt` | `C3` | 🔴 **Alegações sem autos processuais ou laudo na base** |
| **V8** | Base de comentários soma 569 registros, 463 autores, Gini 0,9397, 0 contas da Watchlist e 27 autores em comum com R224 | `comments_AvVuOqtYUHo.json`; `auditoria_publico_AvVuOqtYUHo.json`; `comments_WfZRl_BMIl0.json` | `A1` | 🟢 **Telemetria auditada e cruzada** |
| **V9** | Os 2 perfis sinalizados pelo motor (`@davifalleiro5870`, `@CeciliaAlves-s5u6k`) são reações afetivas curtas, não bots | `forense_AvVuOqtYUHo.json`; `comments_AvVuOqtYUHo.json` | `A1` | 🟢 **Inspeção literal confirma organicidade emocional (H2)** |
| **V10** | Laudo médico, Boletim de Ocorrência e gravação bruta contínua de `00:41:54`–`00:42:31` estão ausentes | `meta_AvVuOqtYUHo.json`; `base_legal_r222_20261124.txt` | `E5` | ⚪ **Lacuna probatória declarada** |

### 4.2 Triangulação 3V específica do espelho (`R225`)

Além dos vértices sobre o conflito físico (compartilhados com `R224`: vídeo + F5 + pronunciamento `uPgY1wl8TUM`), a triangulação específica deste dossiê valida a natureza do canal e da audiência por três eixos independentes: (1) metadados oficiais de publicação posterior (`20261206` vs. `20261205`), (2) identidade estrutural de `2.685` segundos e marcos temporais idênticos (`00:16:08`, `00:19:38`, `00:38:59`, `00:42:31`) entre as duas transcrições, e (3) sobreposição exata de **27 identificadores de autores** comentando nos dois uploads (`@lis_adm9321`, `@_estanilo`, `@euweslei`, `@Black-niiiiiiiiii`, entre outros).
"""


FUNDAMENTACAO_JURIDICA = """
### 5.1 Gabarito jurídico aplicável em tese ao material republicado

Com base no extrato normativo oficial [`base_legal_r222_20261124.txt`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/misc/base_legal_r222_20261124.txt), a republicação do debate no canal de Malévola Alves reproduz os mesmos fatos relevantes em tese já analisados em `R224`, acrescidos do aspecto da republicação em plataforma digital:

| Dispositivo Legal | Regra Verificada | Incidência Hipotética & Limite Probatório |
| :--- | :--- | :--- |
| **CP, art. 129, caput e §§1º–4º** | Lesão corporal (detenção 3m–1a) e redução por violenta emoção após injusta provocação (§4º) | Incide em tese sobre agressões relatadas (`00:17:35` e pós-`00:42:03`); sem laudo de corpo de delito (CPP, art. 158) não há prova de lesão grave nem de tentativa de homicídio |
| **CP, art. 140, §2º e art. 141, §2º** | Injúria real por vias de fato aviltantes e aumento em triplo pela divulgação em redes sociais | A dupla publicação em YouTube (`R224` e `R225`) amplia objetivamente o alcance das ofensas mútuas caso venham a ser judicializadas mediante queixa |
| **Lei 7.716/1989, arts. 2º-A e 20; STF ADO 26 / MI 4733** | Equiparação jurisprudencial de ofensas transfóbicas ao regime da Lei do Racismo até edição de lei específica | Falas como *"vagina de plástico"* (`00:05:24`), *"secando bigode"* (`00:17:19`) e *"homem biologicamente"* (`00:41:28`) integram o conjunto que Malévola afirma estar processando (`00:35:23`); exige apuração judicial de dolo |
| **ECA (Lei 8.069/1990)** | Proteção de adolescentes menores de 18 anos | A exibição contínua da participação de jovem que declara ter `17` anos (`00:19:38`) permanece visível também na cópia publicada pelo canal da convidada |
| **Direitos Autorais (Lei 9.610/1998)** | Uso e republicação de obra audiovisual produzida por terceiro (RedCast) | Eventual licitude da republicação depende de autorização ou acordo prévio entre o canal produtor (`RedCast`) e a convidada (`Malévola Alves`), documento não constante na base |
"""


CONTRADITORIO = """
### 6.1 Versões formalmente confrontadas na base do espelho

| Ator Citado | Posição Oficial / Argumento de Defesa | Confronto com os Dados Apurados em R225 |
| :--- | :--- | :--- |
| **Mariana Alves (Malévola)** | Publica o vídeo completo no próprio canal como resposta direta aos ataques, mantendo a tese de que sofreu transfobia no Egito e no estúdio e de que avisou sobre seu limite antes do desfecho | Preserva sem cortes as críticas sobre bets (`00:28:58`), o argumento da debatedora de `00:14:35` e sua própria fala sobre o tapa (`00:17:35`), mas não adiciona provas documentais na descrição do vídeo |
| **RedCast (Júnior / Gabi Levin)** | Em `uPgY1wl8TUM`, declarou que não leva menores de idade e prometeu entregar material bruto às autoridades | O espelho confirma a presença do participante de `17` anos (`00:19:38`) e reproduz o mesmo corte musical de `00:42:03` |
| **Leonardo Calicchio (Engenheiro Léo)** | Acusa tentativa de assassinato em `uPgY1wl8TUM` e rejeita rótulo de transfóbico aos `00:40:56` | Áudio confirma sua fala *"você é homem biologicamente"* em `00:41:28` antes da edição musical; sem laudo ou BO na base, não há comprovação de tentativa de homicídio |
| **Audiência crítica ao programa (`@gabrielgoncalves5051`)** | Acusa o formato de retirar participantes respeitosos enquanto manteve provocadores e fugiu do tema em `12:52`, reprovando transfobia e a postura da convidada | Reforça a percepção de falha de mediação editorial apontada também por críticos de `R224` (`@alcrian8627`, `@kamillypericin1419`) |
"""


PUBLICO_ATORES = """
### 12. Atores, Threads e Circulação da Conversa

Os `569` comentários do canal de Malévola (`463` autores únicos; `4.243` curtidas; Gini `0,9397`) exibem estrutura mais enxuta e afetiva que a matriz do RedCast (`R224`), com concentração de `41,7%` das curtidas nos 5 primeiros comentários e `59,6%` nos 10 primeiros, além de **zero perfis cadastrados na Watchlist**.

| Ator / Conta | Participação Observada | Papel na Conversa |
| :--- | :--- | :--- |
| `@DouglasMoura-k6n` | 538 likes (Top 1); raiz com 7 respostas | Declara não gostar da influenciadora, mas critica o despreparo dos debatedores |
| `@regiscampos344` | 449 likes (Top 2); maior thread (9 respostas) | Ataca o primeiro debatedor (*"queria dar close pra cima da malevola"*) |
| `@Pablo_miguel717` | 295 likes (Top 3) | Ironiza a versão posterior de Léo (*"Depois ele foi falar que foi tentativa de assassinato"*) |
| `@EvertonSouza-f6s` | 268 likes (Top 4) | Resume ambivalência do público (*"vida de odiar e amar a malevola"*) |
| `@jairfilho5764` | 220 likes (Top 5); **Cross-video** com R224 | Celebra desempenho da anfitriã (*"Malévola arrasou com eles"*) |
| `@Black-niiiiiiiiii` | 216 likes; **Cross-video** com R224 | Critica desvio de tema e insinuação sobre voz no bloco `00:26:45` |
| `@euweslei` | 125 likes; **Cross-video** com R224 | Declara não ser fã, mas condena atitudes transfóbicas da maioria |
| `@lis_adm9321` | 5 msgs (4 respostas); **Cross-video** com R224 | Mesma conta hiperativa observada com 43 msgs no RedCast (`STR=20%`) |
| `@gabrielgoncalves5051` | 3 msgs (crítico ao canal) | Critica simultaneamente Malévola, a triagem do programa e falas transfóbicas |
| `@davifalleiro5870` & `@CeciliaAlves-s5u6k` | Sinalizados no profiling (3 e 2 msgs) | Inspeção literal confirma reações curtas legítimas (*"Juro"*, *"❤ malévola lacrou."*, *"😊"*), não automação |
"""


PUBLICO_INCLINACAO = """
### 13. Inclinação do Público e Reconciliação com o ACH (`H2`)

| Vetor de Inclinação | Evidência Observada na Base | Leitura Metodológica |
| :--- | :--- | :--- |
| **Crítica ao despreparo dos debatedores** | Top likes (`538`, `449`, `216`, `164`, `125`) convergem em que os oponentes buscaram "close" ou atacaram sem argumentos | Mesmo espectadores não fãs reconhecem vantagem retórica de Malévola na roda |
| **Normalização irônica da reação com megafone** | Comentários de `295`, `102`, `90` likes minimizam a agressão usando o argumento de defesa contra transfobia | Tensão normativa entre reprovação à violência (`@MatildeFerreira72` em R224) e aprovação por retaliação |
| **Baixa politização partidária** | Apenas `Lula` (`4` menções) e `Jair Bolsonaro` (`1` menção) no NER, sem menções a MBL/Renan Santos | Confirma que a base de `AvVuOqtYUHo` consome o vídeo como entretenimento/cultura pop, não disputa político-partidária |
| **Segunda tela focada no clímax e nos cortes** | `43` citações de minutagem (`30` autores); pico no decil final (`9` citações em `90–100%`, lideradas por `42:22`–`42:23`) e `15:30` | Audiência reproduz exatamente os mesmos pontos de interesse da matriz, em escala proporcional menor |

#### Validação qualitativa do veredito `H2`

O Motor Forense V2 classificou a base em **H2: Militância Emocional Sem Coordenação Central** (`H1=1`, `H2=0`, `H3=0` inconsistências), destacando `0` contas da Watchlist, `0` scripts políticos confirmados, entropia média saudável (`H_char=3,689`; `Herdan's C=0,98`) e apenas `2` perfis sinalizados (`@davifalleiro5870` e `@CeciliaAlves-s5u6k`). Como verificado manualmente, ambos os perfis publicaram apenas reações afetivas breves (`"Juro"`, `"Ju"`, `"Eu também amiga"`, `"❤ malévola lacrou."`, `"😊"`), afastando qualquer hipótese de operação coordenada automatizada (`H3`) e preservando **H2** em plena consonância com os dados e com a impossibilidade de teste temporal por minuto (`resolucao_mediana_seg = 86.400 s`).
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
