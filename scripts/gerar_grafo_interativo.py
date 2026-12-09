# -*- coding: utf-8 -*-
"""
Script gerador do Grafo Interativo de Conexões e Conluio Político-Institucional (Eleições 2026)
Gera uma aplicação HTML5 autônoma, rica e interativa com Vis.js para navegação e auditoria visual.
"""

import json
import os

nodes = [
    # STF & Judiciário (Crimson Red)
    {"id": "moraes", "label": "Alexandre de Moraes", "group": "stf", "role": "Ministro do STF / Relator Inq. Fake News", "size": 38, "reports": ["R09", "R10", "R11", "R14", "R16", "R17", "R18", "R39", "R47", "R58"]},
    {"id": "barci", "label": "Viviane Barci de Moraes", "group": "stf", "role": "Advogada / Banca Barci de Moraes (Esposa)", "size": 28, "reports": ["R09", "R11", "R14", "R39"]},
    {"id": "mendonca", "label": "André Mendonça", "group": "stf", "role": "Ministro do STF / Envio Master ao Plenário", "size": 36, "reports": ["R16", "R17", "R18", "R22", "R26", "R39", "R40", "R54", "R57", "R58", "R59"]},
    {"id": "dino", "label": "Flávio Dino", "group": "stf", "role": "Ministro do STF / Canetada Monocrática em Socorro a Andrei", "size": 32, "reports": ["R59"]},
    {"id": "fachin", "label": "Edson Fachin", "group": "stf", "role": "Presidente do STF / Prazo Fatal Plenário", "size": 30, "reports": ["R25", "R39", "R49", "R58", "R59"]},
    {"id": "toffoli", "label": "Dias Toffoli", "group": "stf", "role": "Ministro do STF / Anulações de Leniências", "size": 24, "reports": ["R09", "R14", "R25"]},

    # Banco Master & Finanças (Amber Gold)
    {"id": "vorcaro", "label": "Daniel Vorcaro", "group": "master", "role": "Banqueiro / Dono do Banco Master", "size": 42, "reports": ["R09", "R11", "R13", "R14", "R20", "R31", "R32", "R38", "R39", "R40", "R55"]},
    {"id": "master_inst", "label": "Banco Master / BRB", "group": "master", "role": "Instituição Financeira / Rombo no FGC", "size": 34, "reports": ["R11", "R26", "R31", "R32", "R38"]},
    {"id": "zettel", "label": "Fabiano Zettel", "group": "master", "role": "Pastor Lagoinha / Cunhado de Vorcaro (Preso PF)", "size": 30, "reports": ["R14", "R20", "R27", "R31"]},
    {"id": "fgc", "label": "Fundo Garantidor de Créditos (FGC)", "group": "master", "role": "Fundo Garantidor / Passivo Bilionário", "size": 22, "reports": ["R11", "R32"]},

    # Bolsonarismo & PL (Electric Blue)
    {"id": "flavio", "label": "Flávio Bolsonaro", "group": "bolsonaro", "role": "Senador PL-RJ / Candidato Presidencial", "size": 38, "reports": ["R02", "R09", "R14", "R24", "R29", "R55"]},
    {"id": "jair_bolsonaro", "label": "Jair Bolsonaro", "group": "bolsonaro", "role": "Ex-Presidente / Inelegível / Condenação 27a", "size": 32, "reports": ["R02", "R14", "R24", "R29", "R55"]},
    {"id": "nikolas", "label": "Nikolas Ferreira", "group": "bolsonaro", "role": "Deputado Federal PL-MG / 'Dani Lindão'", "size": 32, "reports": ["R13", "R20", "R24", "R27"]},
    {"id": "valdemar", "label": "Valdemar Costa Neto", "group": "bolsonaro", "role": "Presidente Nacional do PL", "size": 24, "reports": ["R02", "R14", "R55"]},

    # MBL & Partido Missão (Purple Cyan)
    {"id": "renan_santos", "label": "Renan Santos", "group": "mbl", "role": "Líder MBL / Pré-candidato Missão", "size": 34, "reports": ["R04", "R06", "R07", "R12", "R19", "R23", "R30", "R42", "R56"]},
    {"id": "mamaefalei", "label": "Arthur do Val (MamãeFalei)", "group": "mbl", "role": "MBL / Crise Terminal / Desabafo Cury", "size": 28, "reports": ["R04", "R06", "R30", "R56"]},
    {"id": "kim", "label": "Kim Kataguiri", "group": "mbl", "role": "Deputado União-SP / MBL", "size": 24, "reports": ["R04", "R07", "R56"]},
    {"id": "eng_leo", "label": "Eng. Leo / Brigadeiro", "group": "mbl", "role": "Partido Missão / Discurso 'Prendeu, Matou'", "size": 24, "reports": ["R07", "R30"]},

    # Governo Federal & Centrão (Emerald Green)
    {"id": "lula", "label": "Luiz Inácio Lula da Silva", "group": "governo", "role": "Presidente da República / PT / Recandidatura", "size": 40, "reports": ["R05", "R08", "R34", "R38", "R54", "R58", "R59"]},
    {"id": "kassab", "label": "Gilberto Kassab", "group": "centrao", "role": "Presidente do PSD / Articulador do Centrão", "size": 32, "reports": ["R08", "R14", "R54"]},
    {"id": "hugo_alcolumbre", "label": "Hugo Motta & Davi Alcolumbre", "group": "centrao", "role": "Cúpula da Câmara e Senado / Orçamento", "size": 28, "reports": ["R08", "R10", "R54"]},
    {"id": "congresso_senado", "label": "Congresso Nacional & Senado", "group": "centrao", "role": "Senadores e Deputados / Pedidos de Impeachment e Prisão de Moraes", "size": 36, "reports": ["R60"]},
    {"id": "lewandowski", "label": "Ricardo Lewandowski", "group": "governo", "role": "Ministro da Justiça / MJSP (Silêncio na PF)", "size": 26, "reports": ["R57", "R58"]},

    # Polícia Federal & Segurança Pública (Safety Orange)
    {"id": "andrei_pf", "label": "Andrei Rodrigues (Dir-Geral PF)", "group": "pf", "role": "Diretor-Geral da PF / Afastado por Mendonça", "size": 34, "reports": ["R18", "R21", "R26", "R49", "R54", "R57", "R58", "R59"]},
    {"id": "apcf", "label": "APCF (Peritos Federais)", "group": "pf", "role": "Assoc. Nacional dos Peritos Criminais Federais", "size": 30, "reports": ["R49", "R57", "R58"]},
    {"id": "cupula_pf", "label": "Cúpula da PF (11 Diretores)", "group": "pf", "role": "Diretores que entregaram cargos em motim", "size": 32, "reports": ["R57", "R58"]},

    # Terceira Via & Outros Presidenciáveis (Teal Cyan)
    {"id": "cury", "label": "Augusto Cury (Avante 70)", "group": "terceira_via", "role": "Médico / 3ª Via / Salto 2% para 11%-19%", "size": 34, "reports": ["R01", "R05", "R28", "R56"]},
    {"id": "caiado", "label": "Ronaldo Caiado (União)", "group": "terceira_via", "role": "Governador de GO / Linha Dura / Sulpol", "size": 30, "reports": ["R03", "R05"]},
    {"id": "tarcisio", "label": "Tarcísio de Freitas (Rep.)", "group": "terceira_via", "role": "Governador de SP / Donatário Zettel R$ 2M", "size": 32, "reports": ["R14", "R20", "R55"]},
    {"id": "marcal", "label": "Pablo Marçal (PRTB)", "group": "terceira_via", "role": "Influenciador / Candidatura Insurgente", "size": 28, "reports": ["R02", "R13", "R48"]},
    {"id": "zema", "label": "Romeu Zema (Novo)", "group": "terceira_via", "role": "Governador de MG / Linha Faria Lima", "size": 22, "reports": ["R02", "R03"]},

    # Conflitos Bélicos, Drones & Narcoterrorismo (Blood Red)
    {"id": "cv_drones", "label": "Comando Vermelho (Drones RJ)", "group": "crime", "role": "Narcoterrorismo / Drones FPV Fibra Óptica", "size": 34, "reports": ["R43", "R44", "R46"]},
    {"id": "rocco_farinazzo", "label": "Fábio Rocco & Robinson Farinazzo", "group": "geopolitica", "role": "Veterano Ucrânia / Comandante Militar", "size": 28, "reports": ["R43", "R45", "R46"]},
    {"id": "paviotti", "label": "Joel Paviotti (Iconografia)", "group": "geopolitica", "role": "Pesquisador / Alerta de Drones Penha e CV", "size": 26, "reports": ["R44"]},

    # Cultura Digital / Extremismos (Dark Violet)
    {"id": "monark", "label": "Monark (Bruno Aiub)", "group": "extrema_direita", "role": "Podcaster / Censura STF / Mártir da Direita", "size": 22, "reports": ["R47"]},
    {"id": "pavanatto", "label": "Lucas Pavanatto (PL/MBL)", "group": "extrema_direita", "role": "Vereador SP / Pânico Moral / Masculinidade", "size": 22, "reports": ["R48"]},
    # Imprensa, Cobertura Investigativa & Liberdade de Expressão (Sky Blue)
    {"id": "nando_moura", "label": "Nando Moura", "group": "imprensa", "role": "Crítico Cultural / Ruptura com MBL & Bolsonarismo", "size": 32, "reports": ["R24", "R55", "R61"]},
    {"id": "cnn_clarissa", "label": "Clarissa Oliveira (CNN)", "group": "imprensa", "role": "Jornalista / Denúncia de 'Cortinaço de Fumaça' no STF", "size": 28, "reports": ["R49", "R59"]},
    {"id": "folha_politica", "label": "Folha Política (Mídia Independente)", "group": "imprensa", "role": "Canal Independente / >2.49M Views / Renda Bloqueada TSE >20m", "size": 28, "reports": ["R60"]}
]

edges = [
    # Vorcaro & STF / Família Moraes
    {"from": "vorcaro", "to": "moraes", "label": "Gratidão de vida / R$ 136M Barci", "type": "tipo_4", "severity": 5, "proof": "Mensagens periciadas pela PF reveladas pelo Estadão. Vorcaro: 'gratidão da minha vida a você... dívida de vida contigo e com sua família'."},
    {"from": "vorcaro", "to": "barci", "label": "Contrato prioritário / Sem nota", "type": "tipo_4", "severity": 5, "proof": "Ordens expressas de Vorcaro a tesoureiros: 'Barci de Moraes, pagamento mais importante que temos. Pode pagar sempre sem nota'."},
    {"from": "moraes", "to": "barci", "label": "Vínculo Conjugal / Conflito", "type": "tipo_4", "severity": 5, "proof": "Esposa do ministro atuando com banca advocatícia milionária contratada por partes sob relatoria no STF."},
    {"from": "vorcaro", "to": "master_inst", "label": "Controle Acionário", "type": "tipo_1", "severity": 4, "proof": "Proprietário e controlador do Banco Master, investigado por fraudes contábeis e quebra."},
    {"from": "master_inst", "to": "fgc", "label": "Rombo Bilionário", "type": "tipo_1", "severity": 5, "proof": "Exposição do FGC a passivos bilionários após intervenção e contratos simulados."},

    # Vorcaro & Bolsonarismo
    {"from": "vorcaro", "to": "flavio", "label": "Irmão, estou contigo sempre", "type": "tipo_1", "severity": 5, "proof": "Mensagens íntimas de Flávio Bolsonaro periciadas pela PF. Defesa mútua de interesses bancários no Senado."},
    {"from": "flavio", "to": "jair_bolsonaro", "label": "Linha Sucessória Familiar", "type": "tipo_3", "severity": 3, "proof": "Filho '01' herdando o espólio político com a inelegibilidade de Jair Bolsonaro."},
    {"from": "vorcaro", "to": "nikolas", "label": "Dani lindão / Jatinho e Mineração", "type": "tipo_1", "severity": 5, "proof": "Diálogos periciados pela PF com intimidade explícita ('Dani lindão'), carona em jatinho e negócios em MG."},
    {"from": "vorcaro", "to": "zettel", "label": "Cunhado & Operador Financeiro", "type": "tipo_1", "severity": 5, "proof": "Zettel preso pela PF ao tentar fugir para Dubai; pastor da Lagoinha e cunhado de Vorcaro."},
    {"from": "zettel", "to": "jair_bolsonaro", "label": "Doação R$ 3 Milhões (2022)", "type": "tipo_1", "severity": 4, "proof": "Maior doador individual de campanha de Bolsonaro registrado no TSE."},
    {"from": "zettel", "to": "tarcisio", "label": "Doação R$ 2 Milhões (2022)", "type": "tipo_1", "severity": 4, "proof": "Maior doador individual de campanha de Tarcísio de Freitas em São Paulo."},
    {"from": "flavio", "to": "valdemar", "label": "Controle Partidário PL", "type": "tipo_3", "severity": 3, "proof": "Pacto interno para hegemonia do fundo eleitoral do PL de R$ 1 bilhão."},

    # STF Crisis: Mendonça vs Moraes vs PF
    {"from": "mendonca", "to": "moraes", "label": "Racha no STF / Envio ao Plenário", "type": "tipo_4", "severity": 5, "proof": "Mendonça liberou apuração do Banco Master ao Plenário do STF, expondo as mensagens de Moraes e Barci."},
    {"from": "mendonca", "to": "andrei_pf", "label": "Afastamento Monocrático", "type": "tipo_4", "severity": 5, "proof": "Decisão de Mendonça afastando o diretor-geral da PF por suposto direcionamento na apuração do Master."},
    {"from": "andrei_pf", "to": "cupula_pf", "label": "Motim dos 11 Diretores", "type": "tipo_4", "severity": 5, "proof": "Entrega coletiva de cargos de 11 diretores da PF em protesto contra a intervenção de Mendonça."},
    {"from": "apcf", "to": "andrei_pf", "label": "Nota Oficial em Defesa da Perícia", "type": "tipo_4", "severity": 4, "proof": "Peritos Criminais Federais atestam a higidez técnica das provas e exigem julgamento no Plenário."},
    {"from": "fachin", "to": "mendonca", "label": "Prazo Fatal de 11 a 14/09", "type": "tipo_4", "severity": 4, "proof": "Fachin convocou julgamento urgente no plenário e estipulou prazo para manifestações."},
    {"from": "fachin", "to": "moraes", "label": "Mediação Institucional", "type": "tipo_4", "severity": 3, "proof": "Tentativa de evitar a fratura exposta irreversível entre os ministros do Supremo."},
    {"from": "toffoli", "to": "master_inst", "label": "Blindagem de Acordos", "type": "tipo_4", "severity": 4, "proof": "Decisões monocráticas suspendendo multas de leniência e favorecendo operadores financeiros."},

    # Governo Federal & Fisiologismo
    {"from": "lula", "to": "kassab", "label": "Aliança Tácita de Sobrevivência", "type": "tipo_3", "severity": 4, "proof": "Centrão do PSD alinhado com o Planalto em troca de ministérios e controle da Margem Equatorial."},
    {"from": "lula", "to": "hugo_alcolumbre", "label": "Distribuição de Emendas", "type": "tipo_3", "severity": 4, "proof": "Governo Lula refém das pautas orçamentárias de Alcolumbre no Senado e Motta na Câmara."},
    {"from": "lula", "to": "moraes", "label": "Pacto de Não-Agressão STF", "type": "tipo_4", "severity": 4, "proof": "Apoio governista à manutenção do Inquérito 4.781 em troca de contenção da oposição extremista."},
    {"from": "lula", "to": "lewandowski", "label": "Inação no Ministério da Justiça", "type": "tipo_3", "severity": 3, "proof": "Lewandowski criticado pelo silêncio institucional durante o motim da cúpula da PF."},

    # MBL / Partido Missão & Incongruências
    {"from": "renan_santos", "to": "mamaefalei", "label": "Sociedade Política MBL", "type": "tipo_2", "severity": 4, "proof": "Operação Juno Moneta (Superchats não declarados), dívida de R$ 400M e racha ideológico."},
    {"from": "renan_santos", "to": "kim", "label": "Bancada Federal MBL", "type": "tipo_3", "severity": 3, "proof": "Uso da estrutura do União Brasil enquanto atacam publicamente o sistema partidário."},
    {"from": "renan_santos", "to": "eng_leo", "label": "Discurso Bukelista / 'Prendeu, Matou'", "type": "tipo_2", "severity": 4, "proof": "Falas reveladoras do Partido Missão defendendo execução sumária e autoritarismo punitivista."},
    {"from": "mamaefalei", "to": "cury", "label": "Esvaziamento Eleitoral", "type": "tipo_2", "severity": 3, "proof": "Desabafo de Arthur do Val admitindo migração maciça do eleitor do MBL para Augusto Cury."},

    # Racha da Direita & Terceira Via
    {"from": "marcal", "to": "flavio", "label": "Guerra Fratricida pelo Voto Bolsonarista", "type": "tipo_2", "severity": 4, "proof": "Disputa predatória por seguidores e sabotagem mútua nos bastidores conservadores."},
    {"from": "tarcisio", "to": "flavio", "label": "Recusa de Vice / Distanciamento", "type": "tipo_3", "severity": 3, "proof": "Tarcísio recusa compor chapa com Flávio para blindar sua reeleição em SP e evitar o Caso Master."},
    {"from": "caiado", "to": "flavio", "label": "Disputa Regional Centro-Oeste vs Rio", "type": "tipo_3", "severity": 3, "proof": "Caiado desafia a liderança bolsonarista com discurso de tolerância zero e proposta da Sulpol."},
    {"from": "zema", "to": "flavio", "label": "Paulistocentrismo & Isolamento", "type": "tipo_3", "severity": 2, "proof": "Zema isolado após declarações regionalistas contra o Nordeste/Norte."},

    # Narcoterrorismo, Drones & Segurança
    {"from": "cv_drones", "to": "rocco_farinazzo", "label": "Importação de Táticas de Drones da Ucrânia", "type": "tipo_1", "severity": 5, "proof": "Mercenários brasileiros treinados em guerra assimétrica na Ucrânia operando drones FPV de fibra óptica no RJ."},
    {"from": "cv_drones", "to": "paviotti", "label": "Alerta Forense / Complexo da Penha", "type": "tipo_1", "severity": 5, "proof": "Joel Paviotti documenta o treinamento aéreo de ataque contra blindados da PMERJ."},

    # Extremismo Digital
    {"from": "monark", "to": "moraes", "label": "Censura Judicial & Martírio", "type": "tipo_2", "severity": 4, "proof": "Bloqueios sucessivos de canais pelo STF transformando Monark em ícone do radicalismo internacional."},
    {"from": "pavanatto", "to": "renan_santos", "label": "Dissidência MBL / Pânico Moral PL", "type": "tipo_2", "severity": 3, "proof": "Pavanatto migrou do MBL para o PL, convertendo o pânico moral paulistano em votação recorde."},

    # Crise Institucional R59 e R60: Flávio Dino, Cortinaço de Fumaça e Congresso
    {"from": "dino", "to": "mendonca", "label": "Canetada Monocrática / Estarrecimento", "type": "tipo_4", "severity": 5, "proof": "Flávio Dino cassou/suspendeu monocraticamente a ordem de Mendonça contra Andrei Rodrigues, gerando choque no gabinete e quebra de rito no STF (R59)."},
    {"from": "andrei_pf", "to": "lula", "label": "Despacho no Planalto / 'Dobrar a Aposta'", "type": "tipo_4", "severity": 5, "proof": "CNN Brasil revela que Andrei Rodrigues reuniu-se diretamente com Lula antes de acionar Dino, recebendo ordem para dobrar a aposta (R59)."},
    {"from": "cnn_clarissa", "to": "moraes", "label": "Denúncia de Cortinaço / Fuga Vorcaro", "type": "tipo_4", "severity": 5, "proof": "Clarissa Oliveira expõe na CNN que a guerra de liminares acoberta mensagem de Vorcaro a Moraes: 'devo estar fora na segunda-feira?' (R59)."},
    {"from": "congresso_senado", "to": "moraes", "label": "Clamor por Impeachment e Prisão (Art. 52, II CF)", "type": "tipo_4", "severity": 5, "proof": "Senadores e deputados unidos em plenário exigem afastamento e prisão imediata de Moraes por conluio com o Banco Master (R60)."},
    {"from": "folha_politica", "to": "congresso_senado", "label": "Transmissão Contínua (>2.49M Views) / Asfixia TSE", "type": "tipo_3", "severity": 4, "proof": "Canal independente transmitiu levante parlamentar com renda bloqueada pelo TSE há mais de 20 meses (R60)."},
    {"from": "nando_moura", "to": "renan_santos", "label": "Denúncia de Seita / Refit / Tragicômico", "type": "tipo_2", "severity": 4, "proof": "Nando Moura resgata bandana em 'ODEIO TODOS VOCÊS' (R61) e denuncia culto a Renan Santos, financiamento do Partido Missão via Refit e linchamento de Wagner."},
    {"from": "nando_moura", "to": "flavio", "label": "Crítica à 'Bancada do Chocolate' e STF", "type": "tipo_3", "severity": 3, "proof": "Crítica ferrenha à vassalagem do bolsonarismo ao STF e ao envolvimento no escândalo Master (R55)."}
]

group_meta = {
    "stf": {"name": "STF & Judiciário", "color": "#ef4444", "border": "#f87171", "shape": "dot"},
    "master": {"name": "Caso Banco Master & Finanças", "color": "#f59e0b", "border": "#fbbf24", "shape": "diamond"},
    "bolsonaro": {"name": "Bolsonarismo & PL", "color": "#3b82f6", "border": "#60a5fa", "shape": "dot"},
    "mbl": {"name": "MBL & Partido Missão", "color": "#a855f7", "border": "#c084fc", "shape": "square"},
    "governo": {"name": "Governo Federal & Planalto", "color": "#10b981", "border": "#34d399", "shape": "dot"},
    "centrao": {"name": "Centrão & Fisiologismo", "color": "#059669", "border": "#10b981", "shape": "square"},
    "terceira_via": {"name": "Terceira Via & Governadores", "color": "#06b6d4", "border": "#22d3ee", "shape": "triangle"},
    "pf": {"name": "Polícia Federal & Perícia", "color": "#f97316", "border": "#fb923c", "shape": "triangleDown"},
    "crime": {"name": "Crime Organizado & Drones", "color": "#dc2626", "border": "#f87171", "shape": "star"},
    "geopolitica": {"name": "Geopolítica & Defesa", "color": "#8b5cf6", "border": "#a78bfa", "shape": "dot"},
    "extrema_direita": {"name": "Pânico Moral & Extremismo", "color": "#ec4899", "border": "#f472b6", "shape": "square"},
    "imprensa": {"name": "Imprensa & Liberdade de Expressão", "color": "#38bdf8", "border": "#7dd3fc", "shape": "hexagon"}
}

type_meta = {
    "tipo_1": {"name": "Tipo I — Crime Organizado & Fraudes Financeiras", "color": "#ef4444", "dashes": False, "width": 3.5},
    "tipo_2": {"name": "Tipo II — Flertes com Extremismo & Radicais", "color": "#a855f7", "dashes": False, "width": 2.5},
    "tipo_3": {"name": "Tipo III — Fisiologismo Degenerado & Centrão", "color": "#10b981", "dashes": True, "width": 2.0},
    "tipo_4": {"name": "Tipo IV — Conflitos de Interesse no Judiciário", "color": "#f59e0b", "dashes": False, "width": 3.0}
}

# Enrich nodes with styling
formatted_nodes = []
for n in nodes:
    grp = group_meta.get(n["group"], {"color": "#64748b", "border": "#94a3b8", "shape": "dot"})
    formatted_nodes.append({
        "id": n["id"],
        "label": n["label"],
        "group": n["group"],
        "groupName": grp["name"],
        "role": n["role"],
        "reports": n.get("reports", []),
        "value": n["size"],
        "color": {
            "background": grp["color"],
            "border": grp["border"],
            "highlight": {"background": "#ffffff", "border": grp["color"]}
        },
        "shape": grp["shape"],
        "font": {"color": "#f1f5f9", "size": 13, "face": "Inter, sans-serif"}
    })

# Enrich edges with styling
formatted_edges = []
for i, e in enumerate(edges):
    t_info = type_meta.get(e["type"], {"color": "#64748b", "dashes": False, "width": 1.5, "name": "Conexão Geral"})
    formatted_edges.append({
        "id": f"edge_{i}",
        "from": e["from"],
        "to": e["to"],
        "label": e["label"],
        "type": e["type"],
        "typeName": t_info["name"],
        "severity": e["severity"],
        "proof": e["proof"],
        "color": {"color": t_info["color"], "highlight": "#ffffff", "hover": "#f8fafc"},
        "dashes": t_info["dashes"],
        "width": t_info["width"],
        "font": {"color": "#94a3b8", "size": 10, "align": "middle", "background": "#0b0f19"}
    })

html_template = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Observatório 2026 — Grafo Interativo de Ligações Tóxicas e Conexões Comprometedoras</title>
  <script src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg-main: #07090e;
      --bg-card: rgba(15, 23, 42, 0.85);
      --border-card: rgba(255, 255, 255, 0.08);
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
      --accent: #38bdf8;
      --accent-danger: #ef4444;
      --accent-warn: #f59e0b;
      --accent-success: #10b981;
      --accent-purple: #a855f7;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      background-color: var(--bg-main);
      color: var(--text-main);
      overflow: hidden;
      height: 100vh;
      width: 100vw;
      display: flex;
      flex-direction: column;
    }

    /* HEADER */
    header {
      background: linear-gradient(180deg, rgba(15, 23, 42, 0.95) 0%, rgba(15, 23, 42, 0.75) 100%);
      backdrop-filter: blur(16px);
      border-bottom: 1px solid var(--border-card);
      padding: 12px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      z-index: 20;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .brand-badge {
      background: linear-gradient(135deg, #ef4444, #b91c1c);
      color: #fff;
      font-size: 10px;
      font-weight: 800;
      letter-spacing: 1px;
      padding: 4px 8px;
      border-radius: 6px;
      text-transform: uppercase;
      box-shadow: 0 0 12px rgba(239, 68, 68, 0.4);
    }

    h1 {
      font-size: 16px;
      font-weight: 700;
      color: #ffffff;
      letter-spacing: -0.3px;
    }

    .subtitle {
      font-size: 11px;
      color: var(--text-muted);
    }

    .metrics-bar {
      display: flex;
      align-items: center;
      gap: 20px;
    }

    .metric-pill {
      display: flex;
      flex-direction: column;
      align-items: flex-end;
    }

    .metric-pill .val {
      font-size: 15px;
      font-weight: 800;
      color: var(--accent);
    }

    .metric-pill .lbl {
      font-size: 10px;
      color: var(--text-muted);
      text-transform: uppercase;
    }

    /* TOOLBAR */
    .toolbar {
      background: rgba(11, 15, 25, 0.9);
      border-bottom: 1px solid var(--border-card);
      padding: 10px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      z-index: 10;
      flex-wrap: wrap;
    }

    .search-box {
      position: relative;
      width: 280px;
    }

    .search-box input {
      width: 100%;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 8px;
      padding: 8px 12px 8px 32px;
      font-size: 12px;
      color: #fff;
      outline: none;
      transition: all 0.2s ease;
    }

    .search-box input:focus {
      border-color: var(--accent);
      background: rgba(255, 255, 255, 0.08);
      box-shadow: 0 0 10px rgba(56, 189, 248, 0.2);
    }

    .search-box svg {
      position: absolute;
      left: 10px;
      top: 50%;
      transform: translateY(-50%);
      width: 14px;
      height: 14px;
      fill: var(--text-muted);
    }

    .filters-scroll {
      display: flex;
      align-items: center;
      gap: 8px;
      overflow-x: auto;
      max-width: calc(100vw - 650px);
      padding-bottom: 2px;
    }

    .filter-btn {
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.08);
      color: var(--text-muted);
      font-size: 11px;
      font-weight: 500;
      padding: 5px 10px;
      border-radius: 20px;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.2s ease;
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .filter-btn:hover, .filter-btn.active {
      background: rgba(56, 189, 248, 0.15);
      border-color: var(--accent);
      color: #fff;
    }

    .filter-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
    }

    .btn-actions {
      display: flex;
      gap: 8px;
    }

    .btn-ctrl {
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(255, 255, 255, 0.1);
      color: var(--text-main);
      font-size: 11px;
      font-weight: 600;
      padding: 6px 12px;
      border-radius: 6px;
      cursor: pointer;
      transition: all 0.2s;
    }

    .btn-ctrl:hover {
      background: rgba(255, 255, 255, 0.12);
      border-color: rgba(255, 255, 255, 0.2);
    }

    /* MAIN CONTAINER */
    .app-container {
      position: relative;
      flex: 1;
      width: 100%;
      height: calc(100vh - 110px);
      overflow: hidden;
    }

    #network-canvas {
      width: 100%;
      height: 100%;
      background: radial-gradient(circle at center, #0f172a 0%, #07090e 100%);
    }

    /* INSPECTOR DRAWER */
    .inspector-drawer {
      position: absolute;
      top: 16px;
      right: 16px;
      width: 380px;
      max-height: calc(100% - 32px);
      background: var(--bg-card);
      backdrop-filter: blur(24px);
      border: 1px solid var(--border-card);
      border-radius: 12px;
      box-shadow: 0 20px 40px rgba(0, 0, 0, 0.6);
      padding: 20px;
      overflow-y: auto;
      transform: translateX(420px);
      transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1);
      z-index: 30;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .inspector-drawer.open {
      transform: translateX(0);
    }

    .drawer-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      border-bottom: 1px solid var(--border-card);
      padding-bottom: 12px;
    }

    .drawer-badge {
      font-size: 10px;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 4px;
      text-transform: uppercase;
      margin-bottom: 6px;
      display: inline-block;
    }

    .drawer-title {
      font-size: 18px;
      font-weight: 800;
      color: #fff;
    }

    .drawer-role {
      font-size: 12px;
      color: var(--text-muted);
      margin-top: 2px;
    }

    .close-btn {
      background: transparent;
      border: none;
      color: var(--text-muted);
      font-size: 20px;
      cursor: pointer;
      padding: 2px 6px;
      border-radius: 4px;
    }

    .close-btn:hover { color: #fff; background: rgba(255,255,255,0.1); }

    .inspector-section {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .section-title {
      font-size: 11px;
      font-weight: 700;
      color: var(--accent);
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    .connection-card {
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid rgba(255, 255, 255, 0.06);
      border-left: 3px solid var(--accent-danger);
      border-radius: 6px;
      padding: 10px 12px;
      font-size: 12px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .conn-actor {
      font-weight: 700;
      color: #fff;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .conn-label {
      color: var(--text-muted);
      font-size: 11px;
    }

    .conn-proof {
      background: rgba(0, 0, 0, 0.3);
      padding: 6px 8px;
      border-radius: 4px;
      font-size: 11px;
      color: #cbd5e1;
      font-style: italic;
    }

    .reports-list {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }

    .report-badge {
      background: rgba(56, 189, 248, 0.15);
      border: 1px solid rgba(56, 189, 248, 0.3);
      color: var(--accent);
      font-size: 11px;
      font-weight: 600;
      padding: 3px 8px;
      border-radius: 4px;
      text-decoration: none;
    }

    .btn-isolate {
      background: linear-gradient(135deg, #0284c7, #0369a1);
      color: #fff;
      font-size: 12px;
      font-weight: 600;
      border: none;
      padding: 10px;
      border-radius: 8px;
      cursor: pointer;
      transition: all 0.2s;
      width: 100%;
      text-align: center;
    }

    .btn-isolate:hover {
      background: linear-gradient(135deg, #38bdf8, #0284c7);
      box-shadow: 0 0 15px rgba(56, 189, 248, 0.4);
    }

    /* LEGEND FOOTER */
    .legend-bar {
      position: absolute;
      bottom: 16px;
      left: 16px;
      background: var(--bg-card);
      backdrop-filter: blur(16px);
      border: 1px solid var(--border-card);
      border-radius: 8px;
      padding: 8px 14px;
      display: flex;
      align-items: center;
      gap: 16px;
      z-index: 10;
      font-size: 11px;
      color: var(--text-muted);
    }

    .legend-item {
      display: flex;
      align-items: center;
      gap: 6px;
    }

    .legend-line {
      width: 16px;
      height: 3px;
      border-radius: 2px;
    }
  </style>
</head>
<body>

  <!-- HEADER -->
  <header>
    <div class="brand">
      <span class="brand-badge">OSINT FORENSE</span>
      <div>
        <h1>Rede de Ligações Tóxicas & Conexões Comprometedoras</h1>
        <div class="subtitle">Auditoria Sistêmica do Conluio Político, Financeiro e Institucional • Eleições 2026</div>
      </div>
    </div>
    <div class="metrics-bar">
      <div class="metric-pill">
        <span class="val" id="metric-nodes">0</span>
        <span class="lbl">Atores Centrais</span>
      </div>
      <div class="metric-pill">
        <span class="val" id="metric-edges">0</span>
        <span class="lbl">Conexões Mapeadas</span>
      </div>
      <div class="metric-pill">
        <span class="val" style="color: #ef4444;">CRÍTICO</span>
        <span class="lbl">Risco Institucional</span>
      </div>
    </div>
  </header>

  <!-- TOOLBAR -->
  <div class="toolbar">
    <div class="search-box">
      <svg viewBox="0 0 24 24"><path d="M21.71 20.29l-5.01-5.01C17.54 13.93 18 12.06 18 10c0-4.41-3.59-8-8-8S2 5.59 2 10s3.59 8 8 8c2.06 0 3.93-.46 5.28-1.3l5.01 5.01c.39.39 1.02.39 1.41 0 .39-.39.39-1.02.01-1.42zM4 10c0-3.31 2.69-6 6-6s6 2.69 6 6-2.69 6-6 6-6-2.69-6-6z"/></svg>
      <input type="text" id="input-search" placeholder="Buscar ator, juiz, banco ou facção..." oninput="searchActor(this.value)">
    </div>

    <div class="filters-scroll" id="filters-container">
      <button class="filter-btn active" onclick="filterGroup('all', this)">Todos</button>
    </div>

    <div class="btn-actions">
      <button class="btn-ctrl" onclick="resetView()">Centralizar</button>
      <button class="btn-ctrl" id="btn-physics" onclick="togglePhysics()">Pausar Física</button>
      <button class="btn-ctrl" onclick="toggleInspector()">Painel</button>
    </div>
  </div>

  <!-- MAIN CANVAS -->
  <div class="app-container">
    <div id="network-canvas"></div>

    <!-- INSPECTOR DRAWER -->
    <div class="inspector-drawer" id="inspector">
      <div class="drawer-header">
        <div>
          <span class="drawer-badge" id="drawer-badge" style="background: #38bdf8; color: #000;">STF</span>
          <div class="drawer-title" id="drawer-title">Selecione um Ator</div>
          <div class="drawer-role" id="drawer-role">Clique em qualquer nó ou linha para auditar os fatos</div>
        </div>
        <button class="close-btn" onclick="closeInspector()">&times;</button>
      </div>

      <div class="inspector-section" id="section-connections">
        <div class="section-title">Vínculos e Provas Documentais</div>
        <div id="drawer-connections">
          <div style="font-size: 12px; color: var(--text-muted);">Nenhum elemento selecionado no momento.</div>
        </div>
      </div>

      <div class="inspector-section" id="section-reports">
        <div class="section-title">Relatórios do Observatório Correlatos</div>
        <div class="reports-list" id="drawer-reports"></div>
      </div>

      <button class="btn-isolate" id="btn-isolate-actor" onclick="isolateSelected()">Focar Apenas Neste Ator</button>
    </div>

    <!-- LEGEND FOOTER -->
    <div class="legend-bar">
      <div class="legend-item">
        <div class="legend-line" style="background: #ef4444;"></div>
        <span>Tipo I: Crime / Fraude Bancária</span>
      </div>
      <div class="legend-item">
        <div class="legend-line" style="background: #a855f7;"></div>
        <span>Tipo II: Extremismo / Ruptura</span>
      </div>
      <div class="legend-item">
        <div class="legend-line" style="background: #10b981; border-top: 1px dashed #10b981;"></div>
        <span>Tipo III: Fisiologismo / Centrão</span>
      </div>
      <div class="legend-item">
        <div class="legend-line" style="background: #f59e0b;"></div>
        <span>Tipo IV: Conflito no Judiciário</span>
      </div>
    </div>
  </div>

  <script>
    const rawNodes = """ + json.dumps(formatted_nodes, ensure_ascii=False) + """;
    const rawEdges = """ + json.dumps(formatted_edges, ensure_ascii=False) + """;
    const groupMeta = """ + json.dumps(group_meta, ensure_ascii=False) + """;

    let network = null;
    let nodesDataSet = new vis.DataSet(rawNodes);
    let edgesDataSet = new vis.DataSet(rawEdges);
    let currentSelectedId = null;
    let physicsActive = true;

    document.getElementById('metric-nodes').innerText = rawNodes.length;
    document.getElementById('metric-edges').innerText = rawEdges.length;

    // Populate Filters
    const filterContainer = document.getElementById('filters-container');
    for (const [key, meta] of Object.entries(groupMeta)) {
      const btn = document.createElement('button');
      btn.className = 'filter-btn';
      btn.innerHTML = `<span class="filter-dot" style="background: ${meta.color}"></span> ${meta.name}`;
      btn.onclick = () => filterGroup(key, btn);
      filterContainer.appendChild(btn);
    }

    // Init Network
    function initNetwork() {
      const container = document.getElementById('network-canvas');
      const data = { nodes: nodesDataSet, edges: edgesDataSet };
      const options = {
        nodes: {
          borderWidth: 2,
          shadow: { enabled: true, color: 'rgba(0,0,0,0.7)', size: 8, x: 2, y: 2 }
        },
        edges: {
          smooth: { type: 'continuous', roundness: 0.15 },
          arrows: { to: { enabled: false } },
          shadow: { enabled: true, color: 'rgba(0,0,0,0.5)', size: 4 }
        },
        physics: {
          solver: 'forceAtlas2Based',
          forceAtlas2Based: {
            gravitationalConstant: -70,
            centralGravity: 0.015,
            springLength: 130,
            springConstant: 0.08,
            damping: 0.4
          },
          stabilization: { iterations: 150 }
        },
        interaction: {
          hover: true,
          tooltipDelay: 150,
          hideEdgesOnDrag: false,
          zoomView: true
        }
      };

      network = new vis.Network(container, data, options);

      network.on('click', function(params) {
        if (params.nodes.length > 0) {
          selectNode(params.nodes[0]);
        } else if (params.edges.length > 0) {
          selectEdge(params.edges[0]);
        } else {
          closeInspector();
          resetHighlights();
        }
      });
    }

    function selectNode(nodeId) {
      currentSelectedId = nodeId;
      const node = rawNodes.find(n => n.id === nodeId);
      if (!node) return;

      // Highlight in graph
      highlightConnections(nodeId);

      // Open drawer
      const drawer = document.getElementById('inspector');
      drawer.classList.add('open');

      const grp = groupMeta[node.group] || { name: node.group, color: '#38bdf8' };
      const badge = document.getElementById('drawer-badge');
      badge.innerText = grp.name;
      badge.style.background = grp.color;
      badge.style.color = '#fff';

      document.getElementById('drawer-title').innerText = node.label;
      document.getElementById('drawer-role').innerText = node.role;

      // Find connections
      const connContainer = document.getElementById('drawer-connections');
      connContainer.innerHTML = '';

      const connectedEdges = rawEdges.filter(e => e.from === nodeId || e.to === nodeId);
      if (connectedEdges.length === 0) {
        connContainer.innerHTML = '<div style="font-size:12px; color:#94a3b8;">Nenhum vínculo direto mapeado.</div>';
      } else {
        connectedEdges.forEach(e => {
          const targetId = e.from === nodeId ? e.to : e.from;
          const targetNode = rawNodes.find(n => n.id === targetId) || { label: targetId };

          const card = document.createElement('div');
          card.className = 'connection-card';
          card.style.borderLeftColor = e.color.color;
          card.innerHTML = `
            <div class="conn-actor">
              <span>${targetNode.label}</span>
              <span style="font-size: 10px; opacity: 0.8; color: ${e.color.color}">${e.typeName}</span>
            </div>
            <div class="conn-label"><strong>Pauta:</strong> ${e.label}</div>
            <div class="conn-proof"><strong>Prova/Autos:</strong> ${e.proof}</div>
          `;
          connContainer.appendChild(card);
        });
      }

      // Reports
      const repContainer = document.getElementById('drawer-reports');
      repContainer.innerHTML = '';
      if (node.reports && node.reports.length > 0) {
        node.reports.forEach(r => {
          const badge = document.createElement('span');
          badge.className = 'report-badge';
          badge.innerText = r;
          repContainer.appendChild(badge);
        });
      } else {
        repContainer.innerHTML = '<div style="font-size:11px; color:#94a3b8;">Consta no dossiê de ligações consolidadas.</div>';
      }

      document.getElementById('btn-isolate-actor').style.display = 'block';
    }

    function selectEdge(edgeId) {
      const edge = rawEdges.find(e => e.id === edgeId);
      if (!edge) return;

      const nodeA = rawNodes.find(n => n.id === edge.from);
      const nodeB = rawNodes.find(n => n.id === edge.to);

      const drawer = document.getElementById('inspector');
      drawer.classList.add('open');

      const badge = document.getElementById('drawer-badge');
      badge.innerText = edge.typeName;
      badge.style.background = edge.color.color;
      badge.style.color = '#fff';

      document.getElementById('drawer-title').innerText = `${nodeA.label} ⮂ ${nodeB.label}`;
      document.getElementById('drawer-role').innerText = `Severidade: ${'💀'.repeat(edge.severity)} (${edge.severity}/5)`;

      const connContainer = document.getElementById('drawer-connections');
      connContainer.innerHTML = `
        <div class="connection-card" style="border-left-color: ${edge.color.color}">
          <div class="conn-actor"><strong>Objeto da Conexão:</strong> ${edge.label}</div>
          <div class="conn-proof" style="margin-top: 6px;"><strong>Materialidade / Provas:</strong> ${edge.proof}</div>
        </div>
      `;

      document.getElementById('drawer-reports').innerHTML = '<div style="font-size:11px; color:#94a3b8;">Ver relatórios nos nós de origem e destino.</div>';
      document.getElementById('btn-isolate-actor').style.display = 'none';
    }

    function highlightConnections(nodeId) {
      const allNodes = rawNodes.map(n => {
        const isConnected = rawEdges.some(e => (e.from === nodeId && e.to === n.id) || (e.to === nodeId && e.from === n.id)) || n.id === nodeId;
        return {
          id: n.id,
          opacity: isConnected ? 1.0 : 0.15,
          font: { color: isConnected ? '#f1f5f9' : '#475569' }
        };
      });

      const allEdges = rawEdges.map(e => {
        const isConnected = e.from === nodeId || e.to === nodeId;
        return {
          id: e.id,
          opacity: isConnected ? 1.0 : 0.08,
          width: isConnected ? e.width * 1.5 : e.width
        };
      });

      nodesDataSet.update(allNodes);
      edgesDataSet.update(allEdges);
    }

    function resetHighlights() {
      const resetNodes = rawNodes.map(n => ({
        id: n.id,
        opacity: 1.0,
        font: { color: '#f1f5f9' }
      }));
      const resetEdges = rawEdges.map(e => ({
        id: e.id,
        opacity: 1.0,
        width: e.width
      }));
      nodesDataSet.update(resetNodes);
      edgesDataSet.update(resetEdges);
    }

    function isolateSelected() {
      if (!currentSelectedId) return;
      const connectedNodeIds = new Set([currentSelectedId]);
      rawEdges.forEach(e => {
        if (e.from === currentSelectedId) connectedNodeIds.add(e.to);
        if (e.to === currentSelectedId) connectedNodeIds.add(e.from);
      });

      const filteredNodes = rawNodes.filter(n => connectedNodeIds.has(n.id));
      const filteredEdges = rawEdges.filter(e => connectedNodeIds.has(e.from) && connectedNodeIds.has(e.to));

      nodesDataSet.clear();
      edgesDataSet.clear();
      nodesDataSet.add(filteredNodes);
      edgesDataSet.add(filteredEdges);

      network.fit({ animation: { duration: 600 } });
    }

    function filterGroup(groupKey, btn) {
      document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      if (groupKey === 'all') {
        nodesDataSet.clear();
        edgesDataSet.clear();
        nodesDataSet.add(rawNodes);
        edgesDataSet.add(rawEdges);
      } else {
        const filteredNodes = rawNodes.filter(n => n.group === groupKey);
        const nodeIds = new Set(filteredNodes.map(n => n.id));
        const filteredEdges = rawEdges.filter(e => nodeIds.has(e.from) || nodeIds.has(e.to));

        nodesDataSet.clear();
        edgesDataSet.clear();
        nodesDataSet.add(filteredNodes);
        edgesDataSet.add(filteredEdges);
      }
      network.fit({ animation: { duration: 500 } });
    }

    function searchActor(query) {
      if (!query || query.trim() === '') {
        resetHighlights();
        return;
      }
      const q = query.toLowerCase();
      const match = rawNodes.find(n => n.label.toLowerCase().includes(q) || n.role.toLowerCase().includes(q));
      if (match) {
        selectNode(match.id);
        network.focus(match.id, { scale: 1.2, animation: { duration: 500 } });
      }
    }

    function resetView() {
      nodesDataSet.clear();
      edgesDataSet.clear();
      nodesDataSet.add(rawNodes);
      edgesDataSet.add(rawEdges);
      resetHighlights();
      closeInspector();
      network.fit({ animation: { duration: 600 } });
    }

    function togglePhysics() {
      physicsActive = !physicsActive;
      network.setOptions({ physics: { enabled: physicsActive } });
      const btn = document.getElementById('btn-physics');
      btn.innerText = physicsActive ? 'Pausar Física' : 'Ativar Física';
    }

    function closeInspector() {
      document.getElementById('inspector').classList.remove('open');
      currentSelectedId = null;
    }

    function toggleInspector() {
      const drawer = document.getElementById('inspector');
      drawer.classList.toggle('open');
    }

    window.onload = initNetwork;
  </script>
</body>
</html>
"""

target_html = "relatorios/consolidados/grafo_interativo_conexoes_2026.html"
with open(target_html, "w", encoding="utf-8") as f:
    f.write(html_template)

print(f"Generated {target_html} successfully with {len(formatted_nodes)} nodes and {len(formatted_edges)} edges!")
obs_target = r"c:\Users\Henrique\Documents\Observatório\relatorios\consolidados\grafo_interativo_conexoes_2026.html"
if os.path.exists(os.path.dirname(obs_target)):
    with open(obs_target, "w", encoding="utf-8") as f:
        f.write(html_template)
    print(f"Mirrored to {obs_target} successfully!")
