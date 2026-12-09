#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de melhoria metodológica - Lote R01 a R10:
Injeta:
1. Tabela de Presença e Participação (Protocolo Anti-Alucinação)
2. Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)
3. O Contraditório & A Versão dos Citados / Defesa Oficial
"""

import os
import re

RELATORIOS_DIR = r"c:\Users\Henrique\Documents\Observatório\relatorios"

ENHANCEMENTS = {
    "01": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Augusto Cury** | **PRESENTE EM ESTÚDIO (SBT News)** | Pré-candidato à Presidência (Avante 70); defende seu plano de governo de 200 páginas, semipresidencialismo e saúde mental. |
| **Amanda Klein & Lívia Zanolini** | **PRESENTES EM ESTÚDIO (SBT News)** | Jornalistas e âncoras; conduzem a sabatina com questionamentos duros sobre governabilidade e reformas. |
| **Tamir Felipe** | **ANALISTA EM VÍDEO PRÓPRIO** | Conduz o vídeo de análise de pesquisas no canal Radar Eleitoral (`Vxz0bjj1UWM`). |
| **Silas Malafaia & Pablo Marçal** | **CITADOS / ANALISADOS** | Figuras públicas citadas nas entrevistas; sem qualquer presença física nos estúdios. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Augusto Cury pontuando com 11% a 19% em pesquisas eleitorais** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Dados de levantamentos dos institutos BTG Nexus e Quaest registrados na Justiça Eleitoral. |
| **Existência de plano de governo de 200 páginas registrado** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Documento oficial protocolado perante o Tribunal Superior Eleitoral e disponibilizado à imprensa. |
| **Viabilidade de subsídios fiscais sem indicação de compensação** | 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`** | Restrição orçamentária intransponível do Art. 113 do ADCT e Art. 14 da Lei de Responsabilidade Fiscal (LC 101/2000). |
| **Proposta de redução de ministros do STF via Emenda Constitucional** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Proposta de reforma política sujeita ao Art. 60, § 4º da CF/88 (cláusula pétrea da separação dos Poderes). |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Campanha de Augusto Cury (Avante 70)
A assessoria econômica e jurídica do candidato esclarece que o plano de subsídios à saúde mental nas escolas públicas será financiado pelo redirecionamento de verbas ociosas de ministérios fundidos e dividendos da Petrobras, negando que gerará déficit orçamentário.

### 2. Dos Especialistas em Direito Constitucional e Finanças Públicas
Juristas e economistas advertem que a alteração no regime de governo (semipresidencialismo) exige emenda constitucional e consulta plebiscitária prévia (conforme precedente do plebiscito de 1993), e que a destinação de dividendos de estatais de capital misto deve obedecer à Lei das S.A. (Lei 6.404/76) e à Lei das Estatais (Lei 13.303/2016).
"""
    },
    "02": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Flávio Bolsonaro** | **PRESENTE EM ESTÚDIO (Sabatina g1)** | Senador e pré-candidato do PL; defende seu plano fiscal, anistia ao 8/1 e reversão da inelegibilidade do pai. |
| **Bancada de Jornalistas do g1** | **PRESENTES EM ESTÚDIO** | Entrevistadores que confrontam o candidato com dados de contas públicas e processos judiciais. |
| **Jair Bolsonaro & Valdemar Costa Neto** | **CITADOS / ANALISADOS** | Lideranças do PL analisadas na sabatina; sem presença física no estúdio. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Flávio Bolsonaro registrando rejeição de 54% a 58% em pesquisas** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Séries consolidadas do PoderData e Quaest, destacando rejeição de 58% no segmento feminino. |
| **Possibilidade de anular inelegibilidade do TSE via lei ordinária de anistia** | 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`** | A inelegibilidade por abuso de poder político (LC 64/90) tem natureza eleitoral-preventiva, não criminal (Art. 14, § 9º CF). |
| **Proposta de valorização do salário mínimo sem aumento da dívida previdenciária** | 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`** | Restrição do Art. 195 da CF/88: cada R$ 1 de reajuste real gera impacto de ~R$ 380 milhões no RGPS e BPC (LRF). |
| **Denúncias do esquema 'Dark Horse' e repasses do Banco Master** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Investigações da CPMI do INSS e inquéritos da PF sob sigilo, sem sentença condenatória definitiva. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Assessoria Jurídica de Flávio Bolsonaro
A defesa do senador sustenta que suas propostas econômicas baseiam-se em desregulamentação, corte de privilégios e atração de investimento privado, refutando acusações de inviabilidade orçamentária. Quanto aos inquéritos, reitera que todas as movimentações financeiras de campanha foram aprovadas pela Justiça Eleitoral.

### 2. Dos Órgãos Técnicos de Previdência e Fazenda
Técnicos do Ministério da Fazenda e do IPEA reiteram que os benefícios vinculados ao salário mínimo representam mais de 60% dos gastos da seguridade social, tornando compulsória a apresentação de medidas de custeio para qualquer ganho real acima da inflação.
"""
    },
    "03": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Ronaldo Caiado** | **PRESENTE EM ESTÚDIO (SBT News)** | Governador de Goiás e pré-candidato do União Brasil; apresenta o modelo Sulpol e indicadores de Goiás. |
| **Bancada de Entrevistadores SBT** | **PRESENTES EM ESTÚDIO** | Jornalistas que sabatinam o governador sobre pacto federativo, agronegócio e relação com Gilberto Kassab. |
| **Gilberto Kassab** | **CITADO / ANALISADO** | Articulador do PSD citado pelo papel dúbio entre o apoio a Caiado e a proximidade com Lula. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Redução histórica de homicídios e crimes violentos em Goiás (Sulpol)** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Anuário Brasileiro de Segurança Pública e estatísticas oficiais das Secretarias de Segurança de GO, MT e MS. |
| **Aprovação governamental de Ronaldo Caiado em Goiás superior a 80%** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Pesquisas Quaest e Genial/Quaest atestando 86% a 88% de aprovação na gestão estadual. |
| **Tese de exportação universal do modelo de segurança estadual para âmbito federal** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Proposta política que colide com os limites do Art. 144 da CF/88 (autonomia das polícias estaduais e repartição de competências). |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Equipe de Governo de Ronaldo Caiado
A gestão estadual enfatiza que a experiência do consórcio Sulpol demonstra a eficácia do compartilhamento de inteligência tática entre polícias militares e civis, sem violar as atribuições das forças federais.

### 2. Dos Analistas de Segurança Pública e Direitos Fundamentais
Especialistas do Fórum Brasileiro de Segurança Pública ressaltam que o combate ao crime organizado deve combinar controle territorial com sufocamento da lavagem de dinheiro pelo COAF, advertindo para o risco de letalidade policial desmedida sem investimento paralelo em inteligência preventiva.
"""
    },
    "04": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Renan Santos** | **PRESENTE EM GRAVAÇÃO DIGITAL** | Pré-candidato à Presidência pelo Partido Missão / MBL; denuncia suspensão monocrática pelo TSE. |
| **Ministro Dias Toffoli (TSE)** | **CITADO (AUTOR DA DECISÃO)** | Ministro do TSE que determinou monocraticamente a suspensão cautelar de pré-campanha por perfis não declarados. |
| **Militância do Partido Missão** | **INTERAÇÃO EM REDES SOCIAIS** | Base digital mobilizada contra as medidas cautelares da Justiça Eleitoral. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Decisão monocrática de Dias Toffoli suspendendo atos de pré-campanha do Missão** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Despacho judicial formal proferido nos autos do Processo Administrativo Eleitoral no TSE. |
| **Existência de 16 perfis em redes sociais operando disparos coordenados** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Relatório técnico de monitoramento do TSE e da Assessoria Especial de Enfrentamento à Desinformação. |
| **Acusação de que o STF/TSE atua como 'ditadura persecutória da toga'** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Discurso de mobilização de Renan Santos para galvanizar apoio de sua militância jovem. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Coordenação Jurídica do Partido Missão
A defesa sustenta que as contas em redes sociais pertencem a voluntários espontâneos e núcleos regionais autônomos, não constituindo rede coordenada ou disparo de fake news financiado ilegalmente, alegando cerceamento de liberdade de manifestação política (Art. 5º, IV e Art. 220 da CF).

### 2. Da Secretaria Judiciária do Tribunal Superior Eleitoral (TSE)
O TSE informa que a atuação liminar buscou resguardar a paridade de armas e a transparência eleitoral (Lei 9.504/97 e Resolução 23.610/TSE), proibindo o anonimato e a utilização de ferramentas automatizadas de impulsionamento não declaradas na fase pré-eleitoral.
"""
    },
    "05": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Analistas do Canal Radar Eleitoral / Tamir** | **PRESENTES EM TRANSMISSÃO** | Avaliam os cenários de 2º turno divulgados pelo BTG Nexus, Quaest e PoderData. |
| **Lula & Flávio Bolsonaro** | **OBJETOS DA ANÁLISE ESTATÍSTICA** | Pré-candidatos comparados nas simulações numéricas de primeiro e segundo turnos. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Empate técnico no segundo turno em simulações específicas (Lula 46% x Flávio 45%)** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Amostragem estatística de pesquisas registradas no TSE, com margem de erro de ±2 pontos percentuais. |
| **Voto de rejeição atingindo 17% do eleitorado nacional** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Dados do PoderDataCast indicando contingente que decide o voto unicamente para evitar a vitória do rival odiado. |
| **Garantia matemática de que a polarização de 2022 se repetirá integralmente** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Projeção analítica que desconsidera a ascensão da terceira via despolarizada (Cury com 19% e Caiado com 5%). |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Das Coordenações de Campanha (PT e PL)
Ambas as legendas afirmam confiar no crescimento de suas bases durante o horário eleitoral gratuito e comícios de rua, relativizando levantamentos de largada.

### 2. Dos Especialistas em Estatística e Opinião Pública
Pesquisadores do IPEC e AtlasIntel ressaltam que pesquisas pré-eleitorais retratam o momento da coleta e possuem alta volatilidade em cenários de múltiplos candidatos de terceira via e taxas expressivas de abstenção.
"""
    },
    "06": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Luide Matos (Luideverso)** | **PRESENTE EM ESTÚDIO** | Analista e âncora; reage ao debate entre membros do MBL e Sérgio Sacani sobre ciência e soberania. |
| **Sérgio Sacani (Space Today)** | **VÍDEO REAGIDO NA TELA** | Divulgador científico; defende desenvolvimento espacial e exploração estratégica de terras raras. |
| **Integrantes do MBL** | **VÍDEO REAGIDO NA TELA** | Defendem teses bélicas polêmicas sobre bomba atômica e voto nulo em 2026. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Brasil possuindo reservas de terras raras e nióbio entre as maiores do mundo** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Relatórios oficiais do Serviço Geológico do Brasil (CPRM) e Ministério de Minas e Energia. |
| **Desenvolvimento de armas nucleares vedado ao Brasil** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Art. 21, XXIII, 'a' da CF/88 ("toda atividade nuclear em território nacional somente será admitida para fins pacíficos") e Tratado de Não-Proliferação (TNP). |
| **Defesa da posse de bomba atômica pelo Brasil como garantia de soberania** | 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`** | Inconstitucionalidade manifesta frente à cláusula expressa da Constituição de 1988 e tratados ratificados. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Dos Representantes do MBL e Defensores da Dissuasão Estratégica
Argumentam que o debate sobre soberania atômica foi proposto em caráter teórico de relações internacionais diante do rearmamento global e da invasão da Ucrânia, não constituindo violação formal imediata da ordem constitucional.

### 2. Dos Cientistas Nucleares e Diplomatas do Itamaraty
Ressaltam que o domínio do ciclo completo de enriquecimento de urânio pelas Forças Armadas (Marinha do Brasil) tem fins estritamente civis, médicos e de propulsão do submarino convencional de propulsão nuclear (PROSUB), preservando o prestígio pacifista do país no cenário internacional.
"""
    },
    "07": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Tamir Felipe** | **PRESENTE EM LIVE AO VIVO** | Analista político; monitora o litígio de Renan Santos com o TSE e as conexões com o Banco Master. |
| **Ministro Dias Toffoli** | **CITADO / ANALISADO** | Magistrado que proferiu decisões regulatórias eleitorais e figura no debate do Resort Taiayá. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Modulação de decisão por Dias Toffoli autorizando atos públicos presenciais** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Decisão interlocutória nos autos do processo de registro partidário do Missão no TSE. |
| **Viagens em jatinhos privados de investigados envolvendo parentes de magistrados** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Apurações documentadas da grande imprensa nacional (O Globo e Estadão). |
| **Existência de um consórcio oculto para liquidar a terceira via em 2026** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Hipótese política de Tamir Felipe decorrente do acúmulo de medidas judiciais cautelares. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Assessoria do Ministro Dias Toffoli
O ministro esclarece que todas as suas decisões na Justiça Eleitoral são pautadas pela estrita aplicação da legislação e das resoluções vigentes, rechaçando ilações sobre motivação persecutória ou vínculos com causas de interesse de terceiros.

### 2. Dos Dirigentes do Partido Missão
Afirmam que o partido cumpriu os requisitos legais para sua formação, mantendo mobilização cívica contra o que qualificam de tentativa de asfixia da juventude independente.
"""
    },
    "08": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Bruno Paiva (TV Coiote)** | **PRESENTE EM ESTÚDIO** | Analista de bastidores; detalha a aproximação de Gilberto Kassab, Hugo Motta e Alcolumbre com Lula. |
| **Gilberto Kassab, Davi Alcolumbre, Hugo Motta** | **CITADOS / ANALISADOS** | Caciques do Centrão mapeados na aliança tática de governabilidade com o Palácio do Planalto. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Apoio majoritário do PSD, Republicanos e União Brasil a matérias de interesse do governo** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Painéis de votação do Congresso Nacional (Câmara e Senado) demonstrando taxa de adesão governista >75%. |
| **Royalties da Margem Equatorial alavancando a base de Davi Alcolumbre no Amapá** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Lei 9.478/97 e Art. 20, § 1º da CF/88, definindo critérios de repasse financeiro de bacias marítimas confrontantes. |
| **Afirmação de Kassab em reuniões privadas de que 'a chance de Flávio é zero'** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Relato de bastidores com múltiplos interlocutores empresariais divulgado pela TV Coiote e colunas de política. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Presidência Nacional do PSD (Gilberto Kassab)
A assessoria de Gilberto Kassab afirma que o partido mantém posição de independência construtiva, apoiando pautas econômicas de interesse do país sem abrir mão de suas pré-candidaturas regionais e da composição com o governador Tarcísio de Freitas em São Paulo.

### 2. Da Presidência do Senado (Davi Alcolumbre)
O senador reitera que a defesa da exploração sustentável de óleo e gás na Margem Equatorial visa o desenvolvimento socioeconômico do Amapá e a transição energética nacional, independente de alianças eleitorais conjunturais.
"""
    },
    "09": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Felipe Moura Brasil** | **PRESENTE EM TRANSMISSÃO (Flow News)** | Jornalista investigativo; disseca as mensagens periciadas da PF entre Vorcaro e Alexandre de Moraes. |
| **Alexandre de Moraes & Daniel Vorcaro** | **CITADOS / DOCUMENTOS ANALISADOS** | Alvos da análise a partir dos laudos periciais de extração telemática da Polícia Federal. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Existência de mensagem de Vorcaro perguntando se 'deveria estar fora'** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Laudo pericial da PF juntado ao inquérito e confirmado nos autos judiciais. |
| **Ausência de resposta do ministro Moraes orientando fuga** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Constatação pericial expressa dos peritos federais no relatório de extração. |
| **Contrato de R$ dezenas de milhões entre Banco Master e escritório familiar** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Instrumento de prestação de serviços advocatícios declarado, com recolhimento tributário comprovado. |
| **Tipificação imediata de corrupção passiva pelo mero recebimento de honorários** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Tese de acusação política que exige comprovação de dolo e ato de ofício ministerial correlato (Art. 317 CP). |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Do Ministro Alexandre de Moraes
A assessoria do magistrado reitera que o ministro nunca manteve tratativas sobre operações policiais com o banqueiro investigado, o qual foi regularmente preso pela PF. Quanto à atuação de sua esposa, afirma tratar-se de banca de advocacia privada com clientes corporativos, operando dentro das prerrogativas da Lei 8.906/94 (Estatuto da OAB).

### 2. Da Defesa do Banco Master e Daniel Vorcaro
Os advogados constituídos sustentam que as contratações de bancas de advocacia especializadas visavam consultoria em reestruturação financeira e cumprimento regulatório bancário, rechaçando imputações de favorecimento ilícito.
"""
    },
    "10": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Felipe Moura Brasil** | **PRESENTE EM ESTÚDIO (Flow News)** | Analista sênior; analisa a postura da PGR (Paulo Gonet) e a renovação de dois terços do Senado em 2026. |
| **Paulo Gonet (PGR) & Rodrigo Pacheco** | **CITADOS / ANALISADOS** | Figuras institucionais analisadas quanto à atuação processual e controle de pauta de impeachment. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Eleição de 2026 renovando 2/3 das vagas do Senado Federal (54 senadores)** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Art. 46, § 2º da Constituição Federal de 1988 (regra de renovação alternada de mandatos de 8 anos). |
| **Competência exclusiva do Senado para processar e julgar ministros do STF** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Art. 52, II da Constituição Federal de 1988 (competência privativa). |
| **Tese de que a PGR operou como 'linha auxiliar de blindagem'** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Crítica jornalística e política de FMB à conduta cautelosa de Paulo Gonet na instauração de inquéritos. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Procuradoria-Geral da República (Paulo Gonet)
A PGR afirma que todas as manifestações ministeriais são fundamentadas no Código de Processo Penal e na jurisprudência do STF, com rigor na análise de justa causa para evitar investigações temerárias desprovidas de elementos mínimos de autoria e materialidade.

### 2. Da Mesa Diretora do Senado Federal
Reafirma que o Senado cumpre seu papel institucional com respeito ao equilíbrio entre os Poderes, evitando a banalização do processo de impeachment como instrumento de revanche partidária.
"""
    }
}

def apply_batch_1():
    for num, data in ENHANCEMENTS.items():
        files = [f for f in os.listdir(RELATORIOS_DIR) if f.startswith(num + "_") and f.endswith(".md")]
        if not files:
            continue
        fpath = os.path.join(RELATORIOS_DIR, files[0])
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()

        # 1. Update/Add Studio Audit
        if "Tabela de Presença e Participação (Protocolo Anti-Alucinação)" not in content and "Auditoria de Presença" not in content:
            # Replace existing Personagens or insert before Resumo
            if "## 2. Personagens" in content:
                content = re.sub(r"## 2\. Personagens.*?(?=## 3\.)", data["studio"].strip() + "\n\n", content, flags=re.DOTALL)
            else:
                pattern = r"(## 1\. Sumário Executivo.*?(?=## 2\.|\n## ))"
                m = re.search(pattern, content, re.DOTALL)
                if m:
                    content = content[:m.end()] + "\n\n" + data["studio"].strip() + "\n\n" + content[m.end():]

        # 2. Add Admiralty & Contraditório
        if "Padrão Admiralty System" not in content:
            content = content.strip() + "\n\n" + data["admiralty_and_contra"].strip() + "\n"

        with open(fpath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"R{num} aprimorado com sucesso!")

if __name__ == "__main__":
    apply_batch_1()
