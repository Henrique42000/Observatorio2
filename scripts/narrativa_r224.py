#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]
VIDEO_ID = "WfZRl_BMIl0"
NUM_DOSSIE = "224"


def seg(ts):
    h, m, s = map(int, ts.split(":"))
    return h * 3600 + m * 60 + s


def celula(texto):
    return str(texto).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def arquivo(rel):
    return (BASE / rel).resolve().as_uri()


BLOCOS = [
    ("00:00:00", "00:01:46", "B01", "Teaser de abertura: montagem dos clímaxes e acusações"),
    ("00:01:46", "00:06:03", "B02", "Tese 1 (Egito/Transfobia) e embate inicial de alta hostilidade"),
    ("00:06:03", "00:07:39", "B03", "Intervenção do professor: separação entre crítica pessoal e respeito trans"),
    ("00:07:39", "00:10:53", "B04", "Daniel e o caso Egito: entrevista Léo Dias, assédio mútuo e deportações"),
    ("00:10:53", "00:11:44", "B05", "Acusação de prisão forjada e resposta sobre página da polícia de Alexandria"),
    ("00:11:44", "00:14:03", "B06", "Patrimônio, Tigrinho, oportunidade trans e o confronto 'na eternidade'"),
    ("00:14:03", "00:15:56", "B07", "Atentado ao pudor no Egito vs. revista corporal na delegacia"),
    ("00:15:56", "00:18:01", "B08", "Primeiro rompimento físico: piada do bigode, tapa e expulsão do participante"),
    ("00:18:01", "00:19:35", "B09", "Lei egípcia 175/2018 (art. 25), Alcorão e crime cibernético"),
    ("00:19:35", "00:22:06", "B10", "Participante de 17 anos, Lula, violência contra trans e 'freio' familiar"),
    ("00:22:06", "00:23:43", "B11", "Pergunta sobre 'construção social', acusação de deboche e revide estético"),
    ("00:23:43", "00:28:39", "B12", "Tese 2 ('Não devo desculpas') e disputa pela representatividade trans"),
    ("00:28:39", "00:32:27", "B13", "Gabriel e Clebinhas: dívidas em bets, Mega-Sena, álcool e pedido de desculpas"),
    ("00:32:27", "00:35:59", "B14", "Inventário de ocorrências (2020–2026): racismo, Páscoa, Jojo Todynho e MC Mirella"),
    ("00:35:59", "00:38:59", "B15", "Crítica de seguidor (R$ 50 no Tigrinho), 4 milhões e debate sobre prostituição"),
    ("00:38:59", "00:41:05", "B16", "Entrada de Engenheiro Léo: crise diplomática, Uber e imputação de transfobia"),
    ("00:41:05", "00:43:33", "B17", "Escalada verbal, corte musical e rescaldo da agressão com megafone"),
    ("00:43:33", "00:44:38", "B18", "Encerramento unilateral, justificativa legal de gênero e saída do estúdio"),
]

RESUMO_BLOCO = {
    "B01": "Montagem inicial que antecipa trechos fora de ordem cronológica para reter atenção do espectador.",
    "B02": "Malévola formula a primeira tese sobre a prisão no Egito e enfrenta ataques pessoais e insultos transfóbicos diretos.",
    "B03": "Um participante que se apresenta como professor condena a transfobia dos colegas e tenta restringir o debate à conduta pessoal no Egito.",
    "B04": "Daniel confronta Malévola citando entrevista ao Léo Dias; o diálogo opõe acusação de assédio em vídeo ao relato de assédio sofrido e revista policial.",
    "B05": "Novo debatedor acusa Malévola de ter forjado a prisão e comprado mídia; ela ironiza citando publicação da polícia de Alexandria.",
    "B06": "O debate migra da ostentação financeira e divulgação de bets para confronto religioso ('na eternidade você vai para onde?').",
    "B07": "Debatedora compara gesto obsceno no Egito à prisão de médico e político locais; Malévola distingue o delito da revista íntima na delegacia.",
    "B08": "Após comentário atribuído sobre 'secando bigode', Malévola exige expulsão de participante, afirma ter dado um tapa e chama segurança.",
    "B09": "Novo participante invoca a Lei egípcia 175/2018 (art. 25) sobre crime cibernético e atentado ao pudor, além de normas religiosas islâmicas.",
    "B10": "Jovem que declara ter 17 anos associa violência contra pessoas trans ao governo Lula e defende que o Egito aplicou o 'freio' ausente na família.",
    "B11": "Debatedora pergunta se a revista corporal contradiz gênero como construção social; Malévola interrompe acusando deboche e ataca a aparência.",
    "B12": "Malévola lança a segunda afirmação e entra em choque de representatividade e volume de voz com debatedora cis e outra mulher trans.",
    "B13": "Gabriel e Clebinhas questionam publicidade de apostas (citando 92% de perdas) e cobram retratação pública em nome do debate democrático.",
    "B14": "Debatedor lê lista cronológica de controvérsias (2020, 2024, inquérito RJ 2026 com Jojo Todynho e caso MC Mirella); Malévola contesta parte delas.",
    "B15": "Espectador que diz ter perdido R$ 50 cobra coerência; Malévola cita ajuda a amiga trans e generaliza trabalho sexual, gerando contestação imediata.",
    "B16": "Engenheiro Léo confronta Malévola sobre vídeo no Uber, fiança no Egito, suposta crise diplomática e proíbe que ela o chame de transfóbico.",
    "B17": "Conflito escala com troca de desafios ('você quer sair?'), declaração de 'homem biologicamente', corte de áudio com música e reação pós-megafone.",
    "B18": "Malévola encerra a gravação alegando ter avisado sobre o limite à transfobia, reafirma registro feminino em certidão e deixa o estúdio.",
}

NOTAS = {
    "00:00:01": "Frase de abertura do teaser extraída de trecho posterior (00:16:19), usada como gancho editorial.",
    "00:01:46": "Início efetivo da apresentação de Malévola; cita '30 desocupados', embora o título do RedCast fale em 25.",
    "00:01:58": "Formulação literal da primeira tese do debate sobre a prisão no Egito.",
    "00:04:00": "Malévola declara ter retificado o nome (Mariana) e realizado cirurgia de redesignação genital.",
    "00:05:24": "Ataque direto com expressão 'vagina de plástico, não é mulher' marca o primeiro pico de hostilidade transfóbica explícita.",
    "00:06:06": "Interlocutor pede desculpas pelos ataques transfóbicos e tenta separar crítica à pessoa de ataques à identidade de gênero.",
    "00:07:45": "Daniel cita entrevista atribuída a Léo Dias como referência externa de viagens anteriores sem incidentes.",
    "00:09:45": "Referência a jornal local egípcio ('lanchédia' no ASR) que teria atribuído a prisão a exposição de terceiros em vídeo.",
    "00:11:17": "Acusação de prisão forjada e 'mídia comprada' sem apresentação de evidência documental.",
    "00:12:08": "Malévola admite ter divulgado plataformas de apostas ('toda a fazenda') e alega tentar recuperar conta mediante pagamento.",
    "00:13:08": "Pergunta repetitiva ('na eternidade você vai para onde?') que virou meme e aparece como script nos comentários.",
    "00:14:35": "Debatedora cita precedentes no Egito (médico e político) e separa a causa da prisão da revista abusiva posterior.",
    "00:15:30": "Momento de aplausos e interrupção percebido pela audiência como vitória argumentativa da debatedora.",
    "00:16:08": "Início da primeira crise física: participante faz comentário sobre 'bigode' e Malévola ameaça abandonar a gravação.",
    "00:17:36": "Malévola verbaliza no microfone ('Eu dei na cara dele'), e terceiros criticam o uso de xingamento em resposta.",
    "00:18:14": "Menção específica à Lei egípcia nº 175/2018, art. 25 (crimes cibernéticos e violação de valores familiares).",
    "00:19:38": "Participante declara ter 17 anos; dado conflita com afirmação posterior do RedCast em uPgY1wl8TUM de que não leva menores.",
    "00:21:59": "Malévola encerra a troca com o jovem reforçando a idade declarada ('Você tem 17 anos').",
    "00:23:17": "Malévola interrompe a pergunta sobre construção social acusando risadinhas e responde atacando a dentição da interlocutora.",
    "00:23:43": "Formulação literal da segunda tese do debate: ausência de dever de desculpas na internet.",
    "00:26:46": "Debatedora protesta contra acusação implícita de preconceito por mencionar o tom de voz mais alto.",
    "00:28:58": "Gabriel cita estatística de '92% das pessoas que entraram em bets' sem especificar fonte da pesquisa.",
    "00:32:38": "Início do inventário cronológico lido em papel: postagem de 2020 e retratação de 2021 admitidas como erro de menoridade.",
    "00:33:29": "Menção ao episódio dos chocolates (2024); Malévola afirma existir processo em segredo de justiça e nega recusa.",
    "00:34:31": "Menção a suposto indiciamento pela Polícia Civil do RJ (2026) no caso Jojo Todynho; Malévola afirma que foi pedido não aprovado.",
    "00:35:49": "Acusação de divulgação de endereço de MC Mirella em outubro de 2026; Malévola interrompe sem responder ao mérito.",
    "00:37:47": "Malévola afirma que a maioria das pessoas trans trabalha com prostituição; interlocutora contesta citando profissionais de saúde e arquitetura.",
    "00:38:59": "Entrada de Engenheiro Léo na cadeira de debate (identificado nos metadados, comentários e pronunciamento oficial).",
    "00:40:57": "Léo afirma que imputar-lhe transfobia configura crime ('não diga que eu sou transfóbico').",
    "00:41:27": "Léo afirma que Malévola é 'homem biologicamente', após desafio mútuo para sair do estúdio.",
    "00:42:07": "Trilha musical substitui/cobre o áudio durante a transição física até o retorno em 00:42:19.",
    "00:42:31": "Vozes no estúdio reagem ao impacto pós-megafone pedindo chamada imediata da polícia e testemunhas.",
    "00:43:36": "Pronunciamento final de Malévola antes de sair: reivindica defesa da comunidade trans e certidão com sexo feminino.",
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
        return "Montagem de abertura (falas editadas de blocos posteriores)"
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
    if seg("00:38:59") <= s < seg("00:42:07"):
        return "Engenheiro Léo, Malévola Alves e terceiros no estúdio"
    if seg("00:42:07") <= s < seg("00:43:33"):
        return "Engenheiro Léo, produção RedCast e participantes (pós-impacto)"
    if s >= seg("00:43:33"):
        return "Malévola Alves (fala final) e vozes ao fundo"
    return "Malévola Alves e debatedor da rodada"


def gerar_cronologia():
    transcript_path = BASE / "dados" / "transcripts" / "transcript_ts_WfZRl_BMIl0.txt"
    blocos = []
    for linha in transcript_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\[(\d{1,2}:\d{2}:\d{2})\]\s*(.+)$", linha)
        if m:
            blocos.append((m.group(1), m.group(2).strip()))
    if len(blocos) != 986:
        raise RuntimeError(f"Contagem inesperada da transcrição: {len(blocos)}")
    linhas = [
        "### 3.1 Escopo, fidelidade e cadeia de fontes",
        "",
        "A tabela seguinte reproduz **os 986 blocos** da transcrição timestampada do vídeo oficial publicado pelo RedCast, preservando hesitações, cortes de edição, censuras sonoras e falhas de reconhecimento automático (ASR). A duração declarada nos metadados é de **2.685 segundos (44min45s)** e o último bloco começa em `00:44:37`.",
        "",
        "**Distinção de arquivos:** o cabeçalho automático registra `transcript_WfZRl_BMIl0.txt`; esta cronologia integral e o gate C10 utilizam a versão ancorada por segundo `transcript_ts_WfZRl_BMIl0.txt`. Nenhum erro de ASR é corrigido dentro das aspas literais; eventuais esclarecimentos nominais aparecem apenas na coluna analítica.",
        "",
        f"* Transcrição simples: [transcript_WfZRl_BMIl0.txt]({arquivo('dados/transcripts/transcript_WfZRl_BMIl0.txt')}) | SHA-256: `7e8c9a0dd1165ef823a7de0f509fd041910180861d4142caa22682c0b3081764`",
        f"* Transcrição timestampada: [transcript_ts_WfZRl_BMIl0.txt]({arquivo('dados/transcripts/transcript_ts_WfZRl_BMIl0.txt')}) | SHA-256: `8be08ab5cf75569f624bb674fc4de8fc8467c1f482739a21c8145dbfac893616`",
        f"* Versão paralela (canal Malévola Alves): [transcript_ts_AvVuOqtYUHo.txt]({arquivo('dados/transcripts/transcript_ts_AvVuOqtYUHo.txt')}) | SHA-256: `a7a751ea8ac88188f478f45d41cac5a993bd636dc9e6793613b9650794a0ae5a`",
        f"* Pronunciamento prévio do RedCast (23/11/2026): [transcript_ts_uPgY1wl8TUM.txt]({arquivo('dados/transcripts/transcript_ts_uPgY1wl8TUM.txt')}) | SHA-256: `4de279c5f22c6ab4ae691d33757991c21543e21493ee8d5dacd1716bcdcf5bb8`",
        f"* Lead jornalístico arquivado (Folha / F5): [f5_malevola_20261123.txt]({arquivo('dados/misc/f5_malevola_20261123.txt')}) | SHA-256: `80b103c357b1e1e6b83ca0363813e7b9e00d056a1899b08dd192809832353305`",
        f"* Extrato jurídico oficial: [base_legal_r222_20261124.txt]({arquivo('dados/misc/base_legal_r222_20261124.txt')}) | SHA-256: `1c8f1cca89160c76b79445b9344ef794eb41098d1b91fac40e4888537ede0632`",
        "",
        "**Limites de atribuição:** o vídeo é um debate editado em formato 1x25 (embora a abertura mencione '30 desocupados' e o espelho de Malévola cite '20 haters'). Sem pista de vídeo quadro a quadro ou diarização separada por microfone, apenas participantes que se identificam nominalmente (Daniel, Gabriel, Clebinhas, segurança Ricardo e Engenheiro Léo por contexto externo/comentários) recebem atribuição nominal; os demais permanecem rotulados por função na rodada.",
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
        "**B01 (`00:00:00`–`00:01:46`) — Montagem de retenção antecipa conflitos.** A edição abre com um mosaico de trechos retirados dos minutos `00:16:19`, `00:12:50`, `00:07:59`, `00:04:42`, `00:19:50` e `00:16:08`. O efeito editorial é apresentar o encontro antes como colisão de agressões verbais, bets e acusações criminais do que como debate estruturado por teses.",
        "",
        "**B02–B05 (`00:01:46`–`00:11:44`) — O caso Egito oscila entre moralidade pública e transfobia.** Malévola abre com a tese de que sua prisão decorreu de ser mulher trans em país muçulmano, mencionando passaporte retificado e cirurgia. Parte dos debatedores responde com insultos diretos (`00:05:24`: *vagina de plástico*) e acusações sem prova de prisão forjada (`00:11:23`), enquanto o professor (`00:06:06`) e Daniel (`00:07:45`) tentam deslocar o debate para a conduta nos vídeos gravados em via pública.",
        "",
        "**B06–B07 (`00:11:44`–`00:15:56`) — Ostentação, Tigrinho, religião e contraste argumentativo.** Quando confrontada sobre humilhar adversários e divulgar apostas, Malévola admite a publicidade (`00:12:08`), justifica pela falta de emprego formal para pessoas trans e reage ao questionamento metafísico repetitivo (`00:13:08`: *na eternidade você vai para onde?*). Aos `00:14:35`, uma debatedora introduz o argumento mais estruturado até então ao distinguir o motivo legal da detenção (gesto obsceno, comparável a casos locais no Egito) de eventuais abusos na abordagem policial posterior — momento aplaudido no estúdio (`00:15:30`).",
        "",
        "**B08–B11 (`00:15:56`–`00:23:43`) — Primeiro rompimento físico e presença de menor de idade.** Aos `00:16:08`, o debate sofre sua primeira interrupção física após provocação envolvendo *bigode*; Malévola exige a saída do participante, verbaliza ter desferido um tapa (`00:17:36`) e aciona o segurança Ricardo (`00:17:56`). Na retomada, um participante cita a Lei egípcia nº 175/2018 (art. 25), e em `00:19:38` um novo debatedor declara ter **17 anos** — dado fático crucial porque contradiz a afirmação peremptória do próprio RedCast em `uPgY1wl8TUM` (`00:25:44`) de que não leva menores ao programa (embora o menor de `00:19:38` seja outro participante, não o expulso de `00:16:19`).",
        "",
        "**B12–B15 (`00:23:43`–`00:38:59`) — Segunda tese, representatividade LGBTQIAPN+ e inventário judicial.** A segunda afirmação (*não devo desculpas*) desloca o embate para a legitimidade de Malévola como representante da comunidade trans (`00:24:05` e `00:38:10`), para o impacto financeiro das bets (Gabriel cita índice de 92% sem fonte) e para uma lista lida em papel de episódios de 2020 a 2026: fala racista de 2020 (admitida com pedido de desculpas), entrega de chocolates na Páscoa de 2024 (negada sob menção a segredo de justiça), suposto indiciamento no caso Jojo Todynho em 2026 (contestado como pedido não aprovado) e suposta divulgação de endereço de MC Mirella (interrompida sem resposta).",
        "",
        "**B16–B18 (`00:38:59`–`00:44:38`) — Confronto com Engenheiro Léo, corte musical no megafone e saída.** Engenheiro Léo entra aos `00:38:59` retomando o caso do Egito (Uber, fiança e suposta crise diplomática) e exige não ser chamado de transfóbico (`00:40:57`). Na sequência (`00:41:15`–`00:41:54`), após desafio mútuo para sair e a declaração de Léo (`00:41:27`: *você é homem biologicamente*), a faixa de áudio é coberta por música em `00:42:07`, retornando em `00:42:31` com gritos de *criminosa* e pedido de polícia. Malévola encerra unilateralmente aos `00:43:36`, atribuindo a reação ao descumprimento do limite pactuado contra transfobia e invocando o registro feminino em sua certidão de nascimento.",
    ])
    return "\n".join(linhas)


SINTESE_EXECUTIVA = """
| Indicador Estratégico | Métrica / Status | Avaliação Metodológica |
| :--- | :--- | :--- |
| **Identificador canônico** | `R224` | Publicação oficial do debate integral editado (05/12/2026) |
| **Canal / alcance** | RedCast (`@RedCastOficial`) | 1,17M inscritos; 1.878.289 views; 44.472 likes (taxa 2,728%) |
| **Base de comentários** | 6.728 coletados / 6.765 declarados (99,5%) | 4.670 autores únicos; 71.999 curtidas; Gini 0,9632 |
| **Gate temporal** | Resolução mediana de 86.400 s | `cadencia_valida = false` — Regra 4 (burst por minuto) inaplicável |
| **Watchlist & perfis** | 14 contas da Watchlist; 21 perfis suspeitos | Inclui `@jose_erik` (4.200 likes) e `@pobrededireita14` (IMC 100) |
| **Veredito ACH (JSON)** | **H3: Operação de Influência Coordenada (81%)** | Requer reconciliação pericial: sinais refletem meme + fandom + watchlist |
| **Descoberta fática (Asa A)** | Participante declara **17 anos** (`00:19:38`) | Contradiz garantia genérica dada pelo RedCast em `uPgY1wl8TUM` |
| **Lacuna central do clímax** | Corte musical em `00:42:07` no ASR | Confirma conflito físico pós-debate, mas não substitui perícia/BO/laudo |

### Resumo operacional

O vídeo `WfZRl_BMIl0` (`MALÉVOLA X 25 HATERS - REDCAST`), publicado em 05/12/2026 no canal oficial RedCast (`44min45s`, `986` blocos ASR), encerra a lacuna `E5` registrada anteriormente no Dossiê R222 (quando apenas o pronunciamento pós-incidente `uPgY1wl8TUM` e o corte do MBL `zDYLnB8lB6g` estavam disponíveis). Trata-se da gravação editada do debate que originou o episódio de agressão com megafone envolvendo Mariana Alves (Malévola) e Leonardo Calicchio (Engenheiro Léo), gravado em São Paulo em 21/11/2026 e divulgado apenas duas semanas depois.

A dissecação integral das duas asas revela quatro achados objetivos que alteram o quadro probatório conhecido até R222/R223. Primeiro, a edição do RedCast abre com um teaser fora de ordem (`00:00:01`–`00:01:46`) e mantém dois clímaxes físicos distintos: o tapa admitido verbalmente por Malévola após provocação envolvendo *bigode* (`00:16:08`–`00:17:44`, culminando na expulsão do participante) e a escalada com Engenheiro Léo (`00:38:59`–`00:43:33`), cujo ápice de contato físico é parcialmente coberto por música na trilha (`00:42:07`) antes dos gritos pedindo polícia (`00:42:31`).

Segundo, o cruzamento direto com o pronunciamento oficial do RedCast (`uPgY1wl8TUM`) expõe uma divergência relevante sobre menores de idade. Em 23/11/2026, o apresentador Júnior afirmou que o participante expulso não era menor e acrescentou categoricamente: *"a gente não leva menor de idade num programa desse"*. Contudo, aos `00:19:38` do vídeo publicado pelo próprio RedCast, outro debatedor declara expressamente ter **17 anos** (confirmado por Malévola aos `00:21:59`), fato notado também por centenas de espectadores nos comentários (`@johvannylourencomendonca8277`, 461 curtidas).

Terceiro, a comparação com a versão publicada no dia seguinte pelo canal de Malévola (`AvVuOqtYUHo`, objeto do Dossiê R225) confirma que ambas têm exatamente `2.685` segundos e a mesma sequência de blocos, funcionando como espelhos editoriais com públicos radicalmente assimétricos (`1,87M` vs. `479k` visualizações; `6.728` vs. `569` comentários).

Quarto, na Asa B, o motor forense detectou **14 contas da Watchlist** do Observatório e pontuou `H3` (`81%`) por força de um grupo de near-duplicate (*"NA ETERNIDADE VOCÊ VAI PRA ONDE?"*) e `21` perfis de baixa entropia/alta monotopia. A auditoria humana demonstra, porém, que a frase repetida é citação de meme do minuto `00:13:13` e que parte relevante dos perfis de baixa entropia consiste em reações curtas de torcida (*"Juroooo"*, emojis, risadas), enquanto a resolução temporal de `86.400 s` impede testar rajadas coordenados. O resultado técnico de `H3` é preservado em conformidade com o JSON, acompanhado de reconciliação metodológica no Volume 03.

### Perguntas que a base responde — e as que permanecem abertas

| Pergunta investigativa | Resposta documentada na base | Limite probatório |
| :--- | :--- | :--- |
| O debate confirma hostilidade transfóbica na roda? | Sim, há falas explícitas gravadas (`00:05:24`, `00:16:16`, `00:41:27`) | Não substitui tipificação penal ou decisão judicial sobre dolo |
| Malévola admite agressões verbais ou físicas no áudio? | Verbaliza tapa (`00:17:36`), ataca aparência (`00:23:32`) e admite megafone em `F5`/`uPgY1wl8TUM` | O momento exato do impacto com megafone tem corte/música em `00:42:07` |
| Havia participante menor de 18 anos no debate? | Sim: participante declara 17 anos em `00:19:38` | Não prova se era o mesmo expulso aos `00:16:19` (não era) |
| A frase "tentativa de assassinato" é comprovada pelo vídeo? | Não: no vídeo Léo pede polícia por agressão (`00:42:58`), sem laudo | Laudo, BO e imagens brutas sem edição não integram a base |
| Os 14 perfis da Watchlist formam um ataque coordenado único? | Não há evidência de script único nem cadência por minuto (`86.400s`) | Perfis atuam com mensagens heterogêneas em debate polarizado |
"""


AUDITORIA_CENA = """
| Atributo Cênico | Constatação Pericial | Implicação Investigativa |
| :--- | :--- | :--- |
| **Natureza do objeto** | Vídeo gravado e editado (VOD), publicado em 05/12/2026 | Live chat possui apenas 1 entrada residual; análise temporal via VOD |
| **Duração e densidade** | 2.685 s (`44min45s`) e 986 blocos ASR | Permite mapeamento integral segundo a segundo das duas teses |
| **Estrutura espacial (1x25)** | Convidada central frente a semicírculo/roda rotativa de debatedores | Formato favorece sobreposição de vozes, aplausos coletivos e cortes de ritmo |
| **Edição de abertura** | Teaser (`00:00:01`–`00:01:46`) antecipa frases fora de ordem | Impede tratar os primeiros 106 segundos como sequência cronológica real |
| **Edição do clímax (`00:42:07`)** | Trilha musical e salto temporal entre o desafio e a reação pós-impacto | O áudio não registra o som direto do golpe, exigindo triangulação |
| **Presença de segurança** | Malévola chama o segurança Ricardo (`00:17:56`); RedCast alega policial armado | Presença de contenção confirmada após o 1º incidente, falha na prevenção do 2º |
| **Censura lexical (ASR)** | Marcações `[ __ ]` em palavrões (`00:01:25`, `00:05:51`, `00:09:53`, `00:16:29`, `00:17:42`) | Edição aplicou bipes sonoros; texto não deve preencher palavras omitidas |
| **Identificação de vozes** | Apenas Léo, Daniel, Gabriel, Clebinhas e Ricardo têm nomeação contextual segura | Os demais debatedores são identificados por posição/tema para evitar falsa autoria |

### Dinâmica de estúdio e protocolo anti-alucinação

A auditoria cênica do vídeo `WfZRl_BMIl0` distingue rigorosamente o que o registro textual-temporal comprova daquilo que só poderia ser inferido visualmente. A dinâmica do quadro *RedCast 1x25* coloca uma única convidada no centro do fogo cruzado contra cerca de 20 a 30 debatedores (a convidada menciona *30 desocupados*, a descrição do RedCast anuncia *25 haters*, e o canal espelho da convidada anuncia *20 haters*), com incentivo financeiro de R$ 100 por participação declarado pelo próprio canal em `uPgY1wl8TUM` (`00:05:52`).

O estúdio opera sem mediação contínua de microfone: quando há discordância aguda, múltiplos participantes falam simultaneamente, aplaudem como torcida (`00:02:10`, `00:15:30`, `00:29:24`) ou exigem troca de cadeira levantando a mão (`00:27:20`, `00:28:25`). Esse desenho cênico explica por que o debate desaba em duas crises físicas: primeiro quando não há filtro imediato contra insultos sobre aparência/gênero (`00:05:24`, `00:16:16`), levando Malévola a reagir fisicamente (`00:17:36`), e depois quando o participante da última rodada (Engenheiro Léo) abandona a moderação que terceiros elogiaram nos comentários (`@jennylimao` aponta sua atuação em `16:09`) e escala o confronto verbal aos `00:41:27`.

### Limites da inferência visual por ASR

Como a base primária analisada é a transcrição timestampada e os metadados textuais, este dossiê **não inventa** expressões faciais, distância em centímetros entre cadeiras, ângulo de arremesso do megafone ou extensão visível de eventual sangramento. As referências visuais citadas pelos próprios participantes — como *"tá secando o bigode"* (`00:17:17`), *"passam bem na frente dela aqui na câmera"* (`00:38:00`) ou *"olha o que essa criminosa fez aqui, ó"* (`00:42:33`) — são tratadas estritamente como declarações registradas em áudio, corroboradas parcialmente pelos comentários de segunda tela (`42:22`–`42:23`).
"""


TRIADE_DISCURSO = """
| Dimensão | Análise |
| :--- | :--- |
| **(a) O Dito** | Defesa baseada em retificação civil, cirurgia, discriminação estrutural contra pessoas trans e denúncia de seletividade moral sobre bets e álcool |
| **(b) O Oculto / Tabu** | Omissão sobre mérito do caso MC Mirella, ambiguidade na contradição sobre a idade de 17 anos e ausência das imagens brutas sem corte musical do megafone |
| **(c) Semiótica & Linguagem Corporal** | Uso performático de ironia afetiva (*"amor"*, *"adoro"*, *"best"*), inversão de hierarquia econômica (*"minha vida tá feita"*) e ruptura unilateral como fechamento cênico |

### (a) O Dito

O discurso de Malévola Alves estrutura-se em torno de duas teses explícitas que funcionam como escudos retóricos. Na primeira rodada (`00:01:58`–`00:23:42`), ao sustentar que sua prisão no Egito decorreu de transfobia, ela desloca o debate da conduta objetiva em espaço público (dançar seminuamente ou colocar parte do corpo fora do veículo) para a experiência subjetiva e vulnerável relatada na delegacia (revista íntima forçada e perguntas sobre identidade de gênero). Quando confrontada com o argumento jurídico de que cidadãos egípcios cisgêneros também respondem por atentado ao pudor (`00:14:35`, `00:18:14`), ela recusa a separação analítica e afirma que apenas pessoas trans têm vivência para julgar o episódio (`00:09:36`, `00:26:41`).

Na segunda rodada (`00:23:43`–`00:44:37`), ao afirmar que não deve desculpas à internet, Malévola adota três linhas defensivas: (1) relativização legal e concorrencial no caso das apostas (*"quando eu divulgava era permitido"*, comparando o Tigrinho à Mega-Sena, álcool e cigarro em `00:30:02`–`00:31:22`); (2) justificativa socioeconômica baseada na exclusão laboral de pessoas trans (`00:12:35`, `00:29:37`, `00:37:54`); e (3) desqualificação moral dos acusadores mediante inversão (*"quem nunca errou atira a primeira pedra"* em `00:33:15`). Do lado oposto, o bloco de debatedores combina críticas factuais consistentes (cronologia de processos e legislação egípcia) com ataques personalistas, moralismo religioso (`00:13:13`) e hostilidade transfóbica explícita (`00:05:24`, `00:17:17`, `00:41:27`).

### (b) O Oculto / Tabu

Quatro pontos críticos permanecem driblados ou silenciados no discurso oficial de ambos os lados. Primeiro, Malévola evita responder ao mérito da acusação de divulgação do endereço de MC Mirella em outubro de 2026 (`00:35:49`–`00:35:58`), encerrando a troca antes que o interlocutor conclua a pergunta. Segundo, ao afirmar em `00:37:54` que a maioria das pessoas trans trabalha com prostituição para justificar a promoção de apostas, silencia sobre a própria condição de influenciadora com mais de 4 milhões de seguidores e patrimônio declarado (`00:12:51`: *dois apartamentos, carro*).

Terceiro, do lado do RedCast, a publicação do vídeo mantendo o participante de **17 anos** (`00:19:38`) oculta uma falha de triagem que o próprio canal negou publicamente em `uPgY1wl8TUM` (`00:25:44`). Quarto, a inserção de corte musical exatamente no instante da agressão final (`00:42:07`) preserva o suspense viral e protege o canal de desmonetização ou remoção automática por violência explícita, mas retira do público a sequência física imediata entre a fala de Léo (`00:41:27`) e o impacto com o megafone.

### (c) Semiótica e Linguagem Corporal

Mesmo limitada ao texto ASR e marcadores sonoros (`[aplausos]`, `[risadas]`, `[música]`), a semiótica do encontro é altamente legível. Malévola utiliza vocativos afetivos irônicos (*"meu amor"*, *"amiga"*, *"best"*, *"maravilhoso"*, *"adoro"*) para desarmar adversários que falam em tom solene ou agressivo, criando assimetria performática que gerou forte identificação em comentários de fãs (`@yyygo`, 105 likes). Quando pressionada em seu ponto mais frágil — seja na contradição sobre cirurgia vs. construção social (`00:23:17`) ou na imputação de racismo/crimes (`00:33:25`) —, alterna rapidamente entre deboche estético (*"dentes separados"*, *"cara de chacota"*), exibição de status financeiro (*"minha vida tá feita"*) e ameaça de abandono do estúdio (`00:16:19`, `00:43:36`).

Os debatedores, por sua vez, operam sob lógica de corte curto para redes sociais: muitos entram com perguntas pré-roteirizadas em papel (`00:32:29`) ou bordões de efeito (`00:13:13`), enquanto a roda reage como arquibancada por aplausos (`00:15:30`) e pedidos de substituição (`00:27:20`). O resultado semiótico não é um diálogo deliberativo, mas uma arena de produção de *clips* de atrito máximo.
"""


PROGNOSTICO = """
| Horizonte | Janela Temporal | Vetor Estratégico & Desdobramentos Fáticos |
| :--- | :--- | :--- |
| **D+7 (Tático)** | 05/12/2026 – 12/12/2026 | Onda de cortes duplos (`RedCast` + espelho `Malévola Alves`), guerra de narrativas no YouTube e debate sobre falha de triagem (menor de 17 anos) |
| **D+30 (Operacional)** | Dez/2026 – Jan/2027 | Eventuais desdobramentos em inquérito policial (lesão corporal vs. injúria transfóbica), pressão sobre monetização/diretrizes do YouTube e desgaste no MBL/Missão |
| **Pleito 2026 (Estratégico)** | Pós-ciclo eleitoral 2026–2027 | Uso do episódio como estudo de caso contra "política do espetáculo" por lideranças como Renan Santos (R222) e consolidação de pautas de responsabilização digital |

### D+7 (Tático)

A publicação simultânea do debate completo no RedCast (05/12) e no canal de Malévola Alves (06/12), duas semanas após a gravação e o pronunciamento `uPgY1wl8TUM`, reativa o ciclo de cortes e *reacts* que havia esfriado desde o episódio de 21–24/11. No curto prazo, o vídeo tende a favorecer a imagem performática de Malévola entre públicos de entretenimento (refletido nos comentários mais curtidos de `WfZRl_BMIl0`), enquanto expõe o RedCast a críticas por ter exibido ofensas transfóbicas explícitas e admitido participante de 17 anos apesar do desmentido anterior.

### D+30 (Operacional)

Na janela de 30 dias, o vetor decisivo desloca-se das visualizações para a esfera jurídico-administrativa e de governança de plataformas. Caso o material bruto sem cortes seja efetivamente entregue às autoridades policiais de São Paulo (conforme prometido pelo RedCast em `uPgY1wl8TUM`), a apuração confrontará a eventual queixa-crime ou representação por lesão corporal/vias de fato (CP, art. 129 / art. 140, §2º) com eventual notícia-crime de injúria transfóbica (Lei 7.716/1989 sob interpretação do STF na ADO 26 / MI 4733). Para o YouTube, denúncias em massa citadas nos comentários críticos (`@gabiezambrano`) podem resultar em restrição de idade ou desmonetização do corte.

### Pleito 2026 (Estratégico)

Embora posterior às eleições gerais de outubro de 2026, o episódio produz efeito direto no reposicionamento político do campo ligado ao MBL/Missão, conforme já antecipado por Renan Santos em `R222` (`zDYLnB8lB6g`). A exposição de Engenheiro Léo em ambiente hostil e não mediado reforça a tendência de lideranças partidárias vetarem participações em formatos *1x25* sem regra de moderação escrita, aprofundando a cisão entre influenciadores que dependem de conflito viral de curto alcance e quadros que buscam legitimidade institucional para disputas futuras.
"""


MATRIZ_ADMIRALTY = """
### 4.1 Critérios de classificação

A matriz separa fato documental verificado em múltiplas fontes independentes (`A1`), relato convergente ou parcialmente corroborado (`B2`), hipótese plausível sem comprovação processual (`C3`) e lacuna declarada (`E5`). Nenhum rótulo de crime consumado é atribuído sem laudo, boletim de ocorrência ou decisão judicial na base.

| Vértice Probatório | Fato / Alegação Analisada | Evidência na Base | Classificação | Veredito |
| :---: | :--- | :--- | :---: | :---: |
| **V1** | O vídeo `WfZRl_BMIl0` foi publicado pelo RedCast em 05/12/2026 com 2.685s e 986 blocos ASR | `meta_WfZRl_BMIl0.json`; `transcript_ts_WfZRl_BMIl0.txt` | `A1` | 🟢 **Fato documental confirmado** |
| **V2** | O mesmo debate foi publicado em 06/12/2026 no canal de Malévola Alves (`AvVuOqtYUHo`) com 2.685s | `meta_AvVuOqtYUHo.json`; `transcript_ts_AvVuOqtYUHo.txt` | `A1` | 🟢 **Espelhamento editorial confirmado** |
| **V3** | Participante do debate declarou ter **17 anos** (`00:19:38`), divergindo da garantia geral do RedCast em `uPgY1wl8TUM` | `transcript_ts_WfZRl_BMIl0.txt`; `transcript_ts_AvVuOqtYUHo.txt`; `transcript_ts_uPgY1wl8TUM.txt` | `A1` | 🟢 **Divergência fática comprovada na base** |
| **V4** | Houve ofensa transfóbica explícita contra Malévola durante a gravação (`00:05:24`, `00:17:17`, `00:41:27`) | `transcript_ts_WfZRl_BMIl0.txt`; `transcript_ts_AvVuOqtYUHo.txt` | `A1` | 🟢 **Falas literais comprovadas em áudio** |
| **V5** | Malévola verbalizou ter agredido participante no 1º incidente (`00:17:36`: *"Eu dei na cara dele"*) | `transcript_ts_WfZRl_BMIl0.txt`; `transcript_ts_AvVuOqtYUHo.txt` | `A1` | 🟢 **Declaração literal confirmada** |
| **V6** | Houve contato físico com megafone envolvendo Engenheiro Léo no desfecho do debate | `f5_malevola_20261123.txt`; `transcript_ts_uPgY1wl8TUM.txt`; `transcript_ts_WfZRl_BMIl0.txt` | `B2` | 🟡 **Episódio físico sustentado; instante exato editado em `00:42:07`** |
| **V7** | Malévola admitiu ter divulgado plataformas de apostas/Tigrinho anteriormente (`00:12:08`, `00:30:02`) | `transcript_ts_WfZRl_BMIl0.txt`; `transcript_ts_AvVuOqtYUHo.txt` | `A1` | 🟢 **Admissão registrada em áudio** |
| **V8** | Malévola foi presa no Egito exclusivamente por transfobia (vs. atentado ao pudor por vídeos) | `transcript_ts_WfZRl_BMIl0.txt`; relatos não acompanhados de autos egípcios | `C3` | 🔴 **Versões concorrentes sem autos judiciais do Egito** |
| **V9** | Acusações de "tentativa de assassinato" (Léo), crime de Páscoa (2024), indiciamento RJ (2026) e endereço de MC Mirella | `transcript_ts_WfZRl_BMIl0.txt`; `transcript_ts_uPgY1wl8TUM.txt` | `C3` | 🔴 **Alegações sem laudo, BO ou certidão processual na base** |
| **V10** | Base de comentários soma 6.728 mensagens, 4.670 autores, Gini 0,9632 e 14 perfis da Watchlist | `comments_WfZRl_BMIl0.json`; `auditoria_publico_WfZRl_BMIl0.json`; `forense_WfZRl_BMIl0.json` | `A1` | 🟢 **Telemetria reproduzida integralmente** |
| **V11** | Ausência de cadência por minuto (`86.400s`) impede validar ou refutar rajada coordenada | `forense_WfZRl_BMIl0.json`; `auditoria_publico_WfZRl_BMIl0.json` | `A1` | 🟢 **Gate temporal confirmado** |
| **V12** | Imagens brutas sem edição (`00:42:07`), laudo médico de Léo e Boletim de Ocorrência não integram o acervo | `meta_WfZRl_BMIl0.json`; `base_legal_r222_20261124.txt` | `E5` | ⚪ **Lacuna probatória declarada** |

### 4.2 Triangulação 3V dos episódios críticos

1. **Incidente físico final (megafone):** *Vértice Testemunhal* composto pelas falas pós-golpe no vídeo (`00:42:31`–`00:43:16`), pela admissão de Malévola reportada no lead da Folha/F5 e pela versão de Léo em `uPgY1wl8TUM`; *Vértice Documental* representado pela matéria do F5 (`21/11/2026`) e pelo arquivo bruto da transcrição `WfZRl_BMIl0`; *Vértice Contextual* dado pela escalada gravada imediatamente antes do corte musical (`00:41:15`–`00:41:54`). O triângulo confirma a ocorrência do conflito físico, mas a ausência de laudo e vídeo sem corte em `00:42:07` impede qualificar a gravidade da lesão.
2. **Contradição sobre menoridade no estúdio:** *Vértice 1* na fala do debatedor aos `00:19:38` (*"17"*), reforçada por Malévola em `00:21:59` (*"Você tem 17 anos"*); *Vértice 2* na transcrição de `uPgY1wl8TUM` (`00:25:44`), em que o RedCast garante não levar menores; *Vértice 3* na recepção do público que identifica espontaneamente a idade do jovem (`@johvannylourencomendonca8277`). Fato plenamente demonstrado na base.
"""


FUNDAMENTACAO_JURIDICA = """
### 5.1 Natureza e limite do gabarito legal

O levantamento normativo abaixo tem caráter estritamente técnico-descritivo, apoiado no extrato oficial local [`base_legal_r222_20261124.txt`](file:///C:/Users/Henrique/Documents/2-Projetos%20e%20Trabalhos/Observat%C3%B3rio/dados/misc/base_legal_r222_20261124.txt) (Código Penal, Lei nº 7.716/1989, Lei nº 14.532/2023 e jurisprudência do STF na ADO 26 e MI 4733). A tipificação em tese não substitui inquérito policial, laudo pericial de corpo de delito (CPP, art. 158) ou sentença judicial.

| Dispositivo Legal | Conteúdo Verificado em Fonte Oficial | Conduta Concreta Relatada & Limite Probatório |
| :--- | :--- | :--- |
| **CP, art. 129, caput e §§1º–3º** | Ofender integridade corporal ou saúde (detenção 3 meses a 1 ano); formas graves exigem resultado específico (incapacidade >30 dias, deformidade etc.) | Aplicável em tese tanto ao tapa verbalizado em `00:17:36` quanto ao contato com megafone após `00:42:07`; faltam exame de corpo de delito e gravação integral sem corte para afastar ou confirmar lesão grave |
| **CP, art. 129, §4º** | Redução de pena (1/6 a 1/3) se o agente age sob domínio de violenta emoção logo após injusta provocação da vítima | Tese defensiva potencial caso eventual processo reconheça provocação prévia por ofensas transfóbicas imediatas (`00:16:16`, `00:41:27`) |
| **CP, art. 140, caput e §2º** | Injúria simples ou real (violência ou vias de fato aviltantes: detenção 3 meses a 1 ano + pena da violência) | Pode incidir em tese sobre agressão física com caráter humilhante ou ofensas pessoais recíprocas (`00:05:51`, `00:23:32`); exige queixa ou lesão resultante (art. 145) |
| **CP, art. 141, III e §2º** | Aumento de 1/3 na presença de várias pessoas e pena em triplo quando divulgado em redes sociais | Estúdio com ~25 pessoas e publicação posterior em YouTube para milhões de visualizações preenchem o contexto objetivo de divulgação caso haja condenação por crime contra a honra |
| **CP, art. 147** | Ameaça de mal injusto e grave (mediante representação) | Frases de desafio mútuo (*"eu ia na sua cara"*, *"vamos sair na porrada"*) precisam de análise contextual sobre seriedade e idoneidade intimidatória |
| **Lei 7.716/1989, arts. 2º-A e 20; STF ADO 26 / MI 4733** | Equiparação jurisprudencial da homofobia e transfobia aos crimes da Lei do Racismo até lei específica do Congresso (reclusão 2 a 5 anos em meios digitais/redes) | Expressões como *"vagina de plástico, não é mulher"* (`00:05:24`), *"secando bigode"* (`00:17:17`) e *"você é homem biologicamente"* (`00:41:27`) são objeto de disputa: parte da base alega crime de transfobia, enquanto autores alegam manifestação de opinião ou resposta. Exige aferição de dolo |
| **ECA (Lei 8.069/1990), art. 247 / responsabilidade civil de imagem** | Proteção integral de adolescentes (<18 anos) e necessidade de autorização/cuidado na exposição midiática de conflitos | A participação e exposição de debatedor que declara ter **17 anos** (`00:19:38`) em quadro de alta hostilidade conflita com a cautela declarada pelo próprio canal em `uPgY1wl8TUM` |
| **Lei egípcia nº 175/2018 (art. 25)** | Citada por participante (`00:18:14`) como norma contra crimes cibernéticos e violação de valores familiares | Referência oral sem texto oficial egípcio anexado aos autos do dossiê; impossível validar redação exata apenas pelo áudio |

### 5.2 Por que "tentativa de assassinato" não se sustenta nos autos disponíveis

A qualificação de *"tentativa de assassinato"*, formulada por Engenheiro Léo no pronunciamento `uPgY1wl8TUM` e repercutida por Renan Santos em `R222`, exigiria demonstração inequívoca de *animus necandi* (dolo de matar, direto ou eventual) e idoneidade letal do meio empregado (CP, art. 121 c/c art. 14, II). Nos insumos atuais — vídeo editado `WfZRl_BMIl0`, espelho `AvVuOqtYUHo`, relato do F5 e transcrição de `uPgY1wl8TUM` — o que se observa é pedido imediato de polícia por agressão (`00:42:58`), relato de sangramento sem laudo médico e admissão de contato com megafone. Na ausência de laudo pericial e imagens integrais, o enquadramento técnico permanece circunscrito, em tese, aos tipos de lesão corporal leve ou injúria real.
"""


CONTRADITORIO = """
### 6.1 Versões formalmente registradas e confronto com os dados

| Ator Citado | Posição Oficial / Argumento de Defesa | Confronto com os Dados Apurados |
| :--- | :--- | :--- |
| **Mariana Alves (Malévola)** | Afirma ter sido presa no Egito por transfobia, justifica divulgação passada de bets por falta de oportunidades a pessoas trans, nega crimes na Páscoa/Jojo Todynho e declara ter avisado previamente que não toleraria transfobia | Áudio comprova suas falas literais, a admissão de divulgação de apostas (`00:12:08`) e o tapa verbalizado em `00:17:36`; F5 confirma admissão do megafone. Faltam autos para confirmar ou refutar versão sobre o Egito e o inquérito do RJ |
| **RedCast (Júnior / Gabi Levin)** | Em `uPgY1wl8TUM`, afirma prezar por debate saudável, ter segurança armada no local, entregar material bruto às autoridades, não publicar pelo hype imediato e não levar menores de idade | Publicação do vídeo duas semanas depois confirma espera editorial inicial, mas o áudio aos `00:19:38` registra participante declarando **17 anos**, contradizendo a regra declarada de ausência de menores |
| **Leonardo Calicchio (Engenheiro Léo)** | No vídeo, diz estar sendo acusado injustamente de transfobia (`00:40:57`) e chama a oponente de *"homem biologicamente"* (`00:41:27`); em `uPgY1wl8TUM`, qualifica o golpe de megafone como *"tentativa de assassinato"* e alega risco a menor | Áudio confirma que a frase *"homem biologicamente"* antecede o corte musical de `00:42:07`, e que comentadores notam sua atuação anterior pacífica em `16:09`. A tese de tentativa de assassinato não tem suporte em laudo nesta base |
| **Debatedores do grupo (Daniel, Gabriel, Clebinhas, professor e outros)** | Defendem estar exercendo direito de crítica a polêmicas públicas (Egito, bets, processos) e se queixam de interrupções e agressões | Base mostra divisão interna real: há participantes respeitosos (professor em `00:06:06`, debatedora em `00:14:35`, Gabriel em `00:28:40`) e participantes que recorreram a insultos explícitos (`00:05:24`, `00:17:17`) |
| **Renan Santos / MBL (contexto externo R222)** | Critica o formato `1x25` como *"política do espetáculo"* e defende a pessoa de Léo sem chancelar o modelo de exposição | Vídeo integral `WfZRl_BMIl0` confirma a dinâmica de estúdio sem mediação descrita por Renan, mas mostra que Léo também participou do embate verbal antes do corte |

### 6.2 Síntese do contraditório pendente

Permanece em aberto a incorporação do Boletim de Ocorrência de São Paulo, eventual exame de corpo de delito no IML, a íntegra não editada do trecho `00:41:54`–`00:42:31` e eventuais peças do inquérito fluminense citado aos `00:34:31`. O dossiê não declara culpabilidade penal definitiva de nenhum dos envolvidos.
"""


PUBLICO_ATORES = """
### 12. Atores, Threads e Perfis Monitorados na Base

A base permanente do RedCast (`6.728` comentários de `4.670` autores únicos) apresenta altíssima concentração de atenção e polarização temática. Apenas os 5 comentários mais curtidos somam **24.400** das **71.999** curtidas totais (`33,9%`), e o Índice de Gini de **0,9632** confirma que a maioria silenciosa (`55,1%` com zero likes) orbita poucas mensagens virais.

| Ator / Conta | Perfil na Base | Papel na Conversa & Achados Forenses |
| :--- | :--- | :--- |
| `@Army...............` | 6.600 likes (Top 1) | Celebra inclusão do episódio do megafone na edição (*"achando que eles não iriam colocar a parte da megafonada"*) |
| `@vitordavijesus6374` | 6.300 likes; raiz com 68 respostas (maior thread) | Crítica à performance do primeiro debatedor (*"Gente a primeira gay, fiquei com vergonha"*) |
| `@jose_erik` | **Watchlist** (IMC 70,0; 3 msgs); 4.200 likes | Ironiza o uso de pronomes após o golpe (*"com uma pancada acertaria os pronomes dela"*) e cita `L7716/1989` |
| `@pobrededireita14` | **Watchlist** (IMC 100,0; 3 msgs) | Ataca o RedCast acusando a edição de proteger Malévola (*"colocou textinho... trouxe a água"*) |
| `@cecillyana5508` | **Watchlist** (IMC 52,0; 4 msgs) | Defende que Léo usou pronome feminino até o incidente e cobra pauta sobre suposto racismo |
| `@paulo.dos.santos073` | **Watchlist** (IMC 70,0; 2 msgs) | Aponta o minuto `33:17` alegando que o debatedor não negou ter cometido crime |
| `@lis_adm9321` | **Cross-video** (`43` msgs no RedCast + `5` no canal de Malévola); 1.700 likes | Atua intensamente nas threads de ambos os canais com humor sobre cortes descartados |
| `@_estanilo` | **Cross-video** (`21` raízes no RedCast + presente em `AvVuOqtYUHo`) | Maior criador de comentários-raiz na base (`21`), mantendo baixa monotopia (`STR=0%`) |
| `@Gojo_TheHonoredOnex` | Maior volume total (`52` msgs, todas respostas) | Debatedor hiperativo em threads (`H_char=3,72`, `STR=19%`), típico comportamento de militância de comentário |
| `@gabiezambrano` | Crítica ao canal (25 likes) | Declara denunciar o vídeo e o canal pelas falas transfóbicas exibidas |

#### Sobreposição entre canais (`WfZRl_BMIl0` × `AvVuOqtYUHo`)

O cruzamento automatizado de identificadores entre o vídeo oficial do RedCast (`WfZRl_BMIl0`) e o espelho publicado por Malévola Alves (`AvVuOqtYUHo`) identificou **27 autores em comum** atuando nos dois espaços, incluindo `@lis_adm9321`, `@_estanilo`, `@Black-niiiiiiiiii`, `@euweslei`, `@jairfilho5764` e `@Bruno-Almeida777`. Isso comprova circulação direta de audiência engajada entre o polo de entretenimento/fã-clube e o polo do podcast.
"""


PUBLICO_INCLINACAO = """
### 13. Inclinação Dominante, Segunda Tela & Reconciliação Pericial do ACH

| Vetor de Inclinação do Público | Evidência Quantitativa / Qualitativa | Leitura Metodológica |
| :--- | :--- | :--- |
| **Escárnio contra os debatedores ("haters")** | `23,2%` de escárnio no léxico (`1.562` msgs); top likes zombam do 1º debatedor e celebram respostas rápidas de Malévola | A audiência majoritária do vídeo publicado avalia que os oponentes estavam despreparados |
| **Apoio ambíguo / aprovação do golpe após insulto** | Comentários de `4.200`, `1.600` e `1.000` likes ironizam que Léo *"acertou os pronomes"* depois do impacto | Normalização retórica da retaliação física vista como resposta a transfobia |
| **Segunda tela concentrada no último decil (`90–100%`)** | `503` citações de minutagem (`371` autores); **137 citações no decil final**, lideradas por `42:22` (18x) e `42:23` (16x) | Confirma que a audiência usa os timestamps para localizar os dois rompimentos físicos (`16:09–16:16` e `41:00–42:23`) |
| **Crítica institucional e denúncia ao RedCast** | Comentários como `@gabiezambrano`, `@alcrian8627` e `@kamillypericin1419` cobram critério e reprovam exibição de crimes | Parcela menor em likes, mas relevante no contraditório interno sobre responsabilidade do canal |
| **Atores políticos externos** | Lula (`34` menções), MBL (`12`), Jair Bolsonaro (`12`), Carlos Bolsonaro (`10`), Renan Santos (`6`) | Mostra contaminação político-eleitoral da base, sobretudo associada a Léo/MBL e ao bloco de `19:45` |

#### Reconciliação pericial: `H3` automático (81%) vs. evidência discriminante real

O Motor Forense V2 pontuou **H3: Operação de Influência Coordenada (CIB / Astroturfing)** com `81%` de confiança (`H1=2`, `H2=1`, `H3=0` inconsistências) a partir de dois gatilhos estatísticos: `E1` (`1` par de script político `J>=0,75`: *"NA ETERNIDADE VOCÊ VAI PRA ONDE? KKKKKKKKKKKKK"*) e `E3` (`21` perfis classificados como suspeitos por volume e baixa diversidade), somados à presença de **14 contas da Watchlist**.

A inspeção qualitativa reconcilia essa saída automática com os limites reais da base:
1. O único "script político" em `E1` reproduz literalmente a pergunta viral feita por um debatedor aos `00:13:13` do próprio vídeo — trata-se de **citação mémica**, não de pauta partidária distribuída por gabinete.
2. Entre os `21` perfis de `E3`, a maioria consiste em reações afetivas curtas de torcida com baixa entropia de caractere (`@arielfontynnelly5259`: *"💅🏼💅🏼💅🏼💅🏼"* / *"Jurooooo"*; `@Brendin1998`: emojis e risadas; `@GabrielHernaski`: *"Maravilhosaaaa... <3"*), além de `4` contas já presentes na Watchlist (`@cecillyana5508`, `@pobrededireita14`, `@jose_erik`, `@paulo.dos.santos073`, `@Jonas.G.A` — 5 ao todo no recorte de suspeitos).
3. As **14 contas da Watchlist** postam mensagens heterogêneas e até antagônicas entre si (`@jose_erik` ironiza Léo pró-Malévola com `4.200` likes; `@pobrededireita14` acusa o RedCast de proteger Malévola).
4. A resolução temporal de **86.400 segundos** (`cadencia_valida = false`) impede medir rajadas por minuto (`Regra 4` inaplicável).

**Síntese da reconciliação:** preserva-se **H3** no cabeçalho de conformidade com o JSON automático (`forense_WfZRl_BMIl0.json`), registrando em sede pericial que os sinais observados são mais compatíveis com **H2 (Militância Emocional e Cultura de Fandom/Meme com sobreposição de contas monitoradas)** do que com uma operação centralizada única de bots, ficando H3 condicionada a futura coleta com granularidade fina.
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
