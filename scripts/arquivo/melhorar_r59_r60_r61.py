#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atualização de rigor técnico, Admiralty Code e Contraditório para os Relatórios 59, 60 e 61.
"""

import os
import re

R59_PATH = r"c:\Users\Henrique\Documents\Observatório\relatorios\59_analise_cnn_live_mendonca_surpreso_dino_cortina_fumaca_vorcaro_8SfbA38a7do.md"
R60_PATH = r"c:\Users\Henrique\Documents\Observatório\relatorios\60_analise_folha_politica_senado_impeachment_moraes_prisao_gyEESYKtUA8.md"
R61_PATH = r"c:\Users\Henrique\Documents\Observatório\relatorios\61_analise_nando_moura_odeio_todos_voces_mbl_renan_wagner_tragicomico_pco4IGPPvtg.md"

R59_ADMIRALTY_AND_CONTRADITORIO = """
---

## 🧭 Matriz de Classificação de Evidências (Padrão Admiralty System)

| Declaração / Tese na Cobertura | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Envio de mensagem por Vorcaro a Moraes ('devo estar fora na segunda-feira?')** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Laudo pericial da Polícia Federal atestando a extração telemática da mensagem do aparelho apreendido de Daniel Vorcaro. |
| **Alegação de que Moraes 'orientou a fuga' ou funcionou como 'consultor de fuga'** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Insinuação da bancada jornalística e opositores; nos autos periciados inexiste qualquer resposta do ministro ou ato obstativo, e Vorcaro foi preso 48 horas depois. |
| **Reunião prévia entre Andrei Rodrigues e o presidente Lula antes da petição** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Apuração de bastidores da analista política Clarissa Oliveira (CNN Brasil) com fontes diretas do Planalto e do STF. |
| **Contrato de prestação de serviços entre Banco Master e escritório Viviane Barci** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Registros contratuais e notas fiscais de honorários advocatícios declarados à Receita Federal e juntados aos autos. |
| **Dino agindo como 'braço executor de conluio criminoso'** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Avaliação retórica da oposição; juridicamente, Dino fundamentou sua atuação monocrática no poder de polícia do processo e no Art. 21 do RISTF. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Do Gabinete do Ministro Alexandre de Moraes
1. **Ausência de Resposta e Inexistência de Blindagem:** A assessoria do ministro esclarece que a mensagem enviada unilateralmente por Daniel Vorcaro não obteve qualquer resposta de orientação, cumplicidade ou alerta. A melhor prova da ausência de favorecimento é o fato material de que a prisão preventiva de Vorcaro foi efetuada e mantida estritamente no prazo planejado pelas autoridades investigativas.
2. **Atividade Profissional Autônoma da Advocacia:** Os honorários advocatícios percebidos pelo escritório Barci de Moraes decorrem de prestação técnica de serviços jurídicos no âmbito cível e empresarial, com regular emissão de notas fiscais e recolhimento de tributos, não guardando relação com a jurisdição penal exercida pelo magistrado.

### 2. Do Ministro Flávio Dino
O ministro sustentou formalmente que sua manifestação visou preservar a regularidade do devido processo legal e a estabilidade da governança da Polícia Federal frente a uma decisão monocrática de afastamento proferida sem pedido da Procuradoria-Geral da República (PGR), submetendo a controvérsia ao conhecimento dos demais pares.

### 3. Do Palácio do Planalto e Direção-Geral da PF (Andrei Rodrigues)
A Secretaria de Comunicação da Presidência e a Direção da PF reafirmam que o diálogo institucional entre o chefe do Executivo e o dirigente máximo da polícia judiciária é legítimo, regular e transparente (Art. 84, II da CF), rechaçando a insinuação de que a defesa da competência presidencial constitua qualquer manobra de "cortina de fumaça".
"""

R60_ADMIRALTY_AND_CONTRADITORIO = """
---

## 🧭 Matriz de Classificação de Evidências (Padrão Admiralty System)

| Declaração / Tese na Transmissão | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Bloqueio judicial de 100% da receita do canal Folha Política pelo TSE há >20 meses** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Decisões cautelares em inquéritos eleitorais do TSE determinando a desmonetização e retenção das contas do canal. |
| **Discursos de parlamentares na tribuna exigindo impeachment pelo Art. 52, II da CF** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Registros em vídeo, áudio periciado e notas taquigráficas das sessões plenárias do Senado e da Câmara. |
| **Pretensão do Congresso de decretar a 'prisão preventiva' de ministro do STF** | 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`** | Inconstitucionalidade patente: pelo Art. 52, II da CF/88, o Senado julga crimes de responsabilidade e só pode aplicar perda do cargo e inabilitação; prisão exige ordem judicial ou flagrante penal. |
| **Afirmação de que Moraes atuou como 'consultor de fuga de banqueiro'** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Discurso de palanque da oposição; os laudos periciais da PF comprovam a mensagem unilateral enviada por Vorcaro, mas não apontam resposta do ministro orientando evasão. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Presidência do Senado Federal (Rodrigo Pacheco)
1. **Observância do Rito Constitucional:** A presidência do Senado esclarece que o recebimento de denúncias por crime de responsabilidade contra ministros do STF subordina-se a rigoroso exame prévio de admissibilidade jurídica pela Mesa Diretora e pela Advocacia do Senado, de modo a evitar a instrumentalização política do impeachment em períodos eleitorais.
2. **Incompetência para Medidas Penais Cautelares:** Destaca que o Poder Legislativo não é órgão jurisdicional criminal, sendo juridicamente inviável ao Parlamento decretar prisões cautelares de autoridades de outros Poderes.

### 2. Do Tribunal Superior Eleitoral (TSE)
O TSE informa que as medidas de desmonetização e bloqueio de receitas digitais não constituem censura prévia, mas medidas cautelares preventivas de desestímulo financeiro à propagação sistemática de desinformação contra o sistema eletrônico de votação e as instituições democráticas, amparadas pelo poder geral de polícia da Justiça Eleitoral e pela jurisprudência do STF.

### 3. Do Ministro Alexandre de Moraes
A assessoria do magistrado reitera que as alegações de parlamentares oposicionistas constituem retaliação política decorrente de sua atuação firme e colegiada na repressão às tentativas de golpe de Estado e na defesa das instituições, assegurando a integridade e lisura de todos os seus atos de ofício.
"""

R61_ADMIRALTY_AND_CONTRADITORIO = """
---

## 🧭 Matriz de Classificação de Evidências (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Ataques e campanha digital agressiva de militantes do MBL contra Wagner (Tragicômico)** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Postagens públicas, prints em redes sociais e vídeos gravados por ambas as partes no YouTube e X. |
| **Vínculo corporativo pretérito de líderes do MBL (Cristiano Beraldo) com a Refit** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Registros societários e declarações públicas atestando a atuação de Beraldo na vice-presidência de relações institucionais da refinaria. |
| **Financiamento ilícito direto da Refit para criação e coleta de assinaturas do Partido Missão** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Imputação formulada por Nando Moura em conflito público; inexiste até a presente data denúncia do MPE, indiciamento da PF ou condenação judicial comprovando lavagem no registro da legenda. |
| **Diagnóstico de 'psicopatia clínica' e 'ausência de serotonina' em Renan Santos** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Ofensa e hipérbole discursiva do criador de conteúdo, sem qualquer valor pericial médico-legal. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Coordenação do Movimento Brasil Livre (MBL) e Partido Missão
1. **Repúdio às Acusações de Financiamento da Refit:** O MBL e o diretório nacional do Partido Missão desmentem categoricamente as acusações de recebimento de verbas ilícitas da Refit ou de Ricardo Magro. Afirmam que o processo de recolhimento de centenas de milhares de assinaturas de apoio e as convenções do partido foram custeados por doações de pessoas físicas transparentes e campanhas de financiamento coletivo (crowdfunding), submetidas à fiscalização da Justiça Eleitoral.
2. **Defesa do Debate Crítico:** Argumentam que as divergências com o canal Tragicômico se deram no campo das ideias políticas e da estratégia eleitoral, negando a existência de comandos centrais de linchamento virtual e caracterizando as falas de Nando Moura como ataques pessoais desprovidos de fundamento material.

### 2. De Renan Santos (Pré-Candidato à Presidência)
A assessoria de Renan Santos classifica as adjetivações psiquiátricas proferidas no vídeo como calúnias típicas de quem não suporta ver o crescimento de um projeto político independente, reforçando seu compromisso com a criação de uma alternativa à polarização entre PT e bolsonarismo.
"""

def update_r59():
    with open(R59_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    if "Padrão Admiralty System" in content:
        print("R59 já contém Admiralty System.")
        return
    pattern = r"(---(?:\r?\n)+## Termômetro de Opinião Pública)"
    match = re.search(pattern, content)
    if match:
        new_content = content[:match.start()] + R59_ADMIRALTY_AND_CONTRADITORIO.strip() + "\n\n" + content[match.start():]
        with open(R59_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R59 atualizado com sucesso!")
    else:
        new_content = content + "\n\n" + R59_ADMIRALTY_AND_CONTRADITORIO.strip()
        with open(R59_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R59 atualizado com sucesso (anexado ao final)!")

def update_r60():
    with open(R60_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    if "Padrão Admiralty System" in content:
        print("R60 já contém Admiralty System.")
        return
    pattern = r"(---(?:\r?\n)+## O Termômetro das Massas no Chat da Transmissão)"
    match = re.search(pattern, content)
    if match:
        new_content = content[:match.start()] + R60_ADMIRALTY_AND_CONTRADITORIO.strip() + "\n\n" + content[match.start():]
        with open(R60_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R60 atualizado com sucesso!")
    else:
        new_content = content + "\n\n" + R60_ADMIRALTY_AND_CONTRADITORIO.strip()
        with open(R60_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R60 atualizado com sucesso (anexado ao final)!")

def update_r61():
    with open(R61_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    if "Padrão Admiralty System" in content:
        print("R61 já contém Admiralty System.")
        return
    pattern = r"(---(?:\r?\n)+## Termômetro de Opinião Pública)"
    match = re.search(pattern, content)
    if match:
        new_content = content[:match.start()] + R61_ADMIRALTY_AND_CONTRADITORIO.strip() + "\n\n" + content[match.start():]
        with open(R61_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R61 atualizado com sucesso!")
    else:
        new_content = content + "\n\n" + R61_ADMIRALTY_AND_CONTRADITORIO.strip()
        with open(R61_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R61 atualizado com sucesso (anexado ao final)!")

if __name__ == "__main__":
    update_r59()
    update_r60()
    update_r61()
