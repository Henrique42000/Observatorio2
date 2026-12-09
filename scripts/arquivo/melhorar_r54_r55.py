#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atualização de rigor técnico, Admiralty Code e Contraditório para os Relatórios 54 e 55.
"""

import os
import re

R54_PATH = r"c:\Users\Henrique\Documents\Observatório\relatorios\54_analise_tv_coiote_mendonca_governo_crise_master_stf_ia7oMu6ltsc.md"
R55_PATH = r"c:\Users\Henrique\Documents\Observatório\relatorios\55_analise_nando_moura_bolsonaro_vai_vencer_stf_vorcaro_japao_yrpXdKSxnks.md"

R54_ADMIRALTY_AND_CONTRADITORIO = """
---

## 🧭 3.5. Matriz de Classificação de Evidências (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Afastamento monocrático de Andrei Rodrigues e Leandro Almada por Mendonça** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Despacho cautelar formal assinado pelo relator no STF, protocolado e notificado à Direção-Geral da PF. |
| **Petição do Partido Novo sobre suposto encontro social no exterior** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Noticiada pela imprensa e formalizada em petição nos autos, pendente de dilação probatória e laudo pericial definitivo. |
| **Menção a Jorge Messias (AGU) em relatório de inteligência da PF** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Trecho periciado constante dos autos, embora o conteúdo sobre "afinidade evangélica" configure ilação subjetiva do agente relator. |
| **Existência de "conluio" ou "crime de motim" pela cúpula da PF** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Discurso político da oposição; a entrega de cargos comissionados constitui ato administrativo ordinário da Lei 8.112/90. |
| **Competência de ministro monocrático para destituir chefe da PF** | 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`** | Inconstitucionalidade frente ao Art. 84, II da CF/88 (competência privativa da Presidência da República) e Art. 3º-A do CPP. |

---

## ⚖️ 4. O Contraditório & A Versão dos Citados / Defesa Oficial

### 4.1. Da Advocacia-Geral da União (AGU) e Presidência da República
A AGU e o Palácio do Planalto sustentam, em manifestação preliminar, que:
1. **Usurpação de Competência do Poder Executivo (Art. 84, II da CF/88):** A nomeação e exoneração do Diretor-Geral da Polícia Federal é prerrogativa privativa e discricionária do Presidente da República. A determinação monocrática de afastamento de titular de órgão policial pelo Judiciário sem prévia instauração de ação penal pública fere a separação dos Poderes (Art. 2º da CF/88).
2. **Violação do Sistema Acusatório (Art. 3º-A do CPP):** A Procuradoria-Geral da República (PGR) é a titular exclusiva da ação penal e das medidas cautelares penais contra autoridades policiais no STF. A atuação de ofício por membro da Corte viola o modelo acusatório consagrado pelo Pacote Anticrime (Lei 13.964/2019).

### 4.2. Da Direção-Geral da Polícia Federal (Andrei Rodrigues e Leandro Almada)
Em nota oficial e manifestação funcional:
1. **Estrita Legalidade Operacional:** A Direção-Geral e a Diretoria de Inteligência Policial (DIP) afirmam que nenhuma autoridade pública foi objeto de monitoramento clandestino ou espionagem ilegal; todos os relatórios produzidos decorreram de extrações periciais autorizadas judicialmente nos autos do Inquérito do Banco Master e da CPMI do INSS.
2. **Defesa da Cadeia de Custódia:** Os relatórios contestados foram chancelados por peritos criminais e delegados de carreira, observando a cadeia de custódia formal (Arts. 158-A a 158-F do CPP).

### 4.3. Do Gabinete do Ministro André Mendonça
O ministro sustenta que sua decisão teve caráter estritamente preventivo e cautelar, fundamentada no poder geral de cautela do magistrado para resguardar a lisura e a imparcialidade das investigações sobre fraudes bilionárias, visando evitar interferências hierárquicas na apuração das mensagens apreendidas.
"""

def update_r54():
    with open(R54_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Check if already added
    if "Padrão Admiralty System" in content:
        print("R54 já contém Admiralty System.")
        return
    
    # Insert before Section 4 (Termômetro Popular)
    pattern = r"(---(?:\r?\n)+## 💬 4\. Termômetro Popular)"
    match = re.search(pattern, content)
    if match:
        new_content = content[:match.start()] + R54_ADMIRALTY_AND_CONTRADITORIO.strip() + "\n\n" + content[match.start():]
        # Adjust numbering of subsequent sections
        new_content = re.sub(r"## 💬 4\. Termômetro Popular", "## 💬 5. Termômetro Popular: Mineração e Análise de Sentimento", new_content)
        new_content = re.sub(r"## 🔬 5\. Matriz de Triangulação Forense Multimodal", "## 🔬 6. Matriz de Triangulação Forense Multimodal", new_content)
        new_content = re.sub(r"## 📌 6\. Impacto Eleitoral e Desdobramentos para 2026", "## 📌 7. Impacto Eleitoral e Desdobramentos para 2026", new_content)
        
        with open(R54_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R54 atualizado com sucesso!")
    else:
        print("Não encontrou o ponto de inserção em R54.")

R55_ADMIRALTY_AND_CONTRADITORIO = """
---

## 🧭 3.6. Matriz de Classificação de Evidências (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Planejamento de golpe de Estado no 8 de janeiro por cúpula política/militar** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Relatório de indiciamento da PF no Inq. 4874, depoimentos dos ex-comandantes do Exército e da FAB e minutas apreendidas. |
| **Contato financeiro e pedidos de apoio de Flávio Bolsonaro a Daniel Vorcaro** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Apurações da grande imprensa e dados da CPMI do INSS comprovando repasses a aliados e produtoras, pendente de julgamento final. |
| **Flávio Bolsonaro liderando cenários de 1º e 2º turno contra Lula** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Amparada em levantamentos de institutos registrados no TSE (ex.: Paraná Pesquisas e PoderData em recortes específicos), embora Quaest e Datafolha apontem liderança de Lula. |
| **Existência de um "pacto institucional de conluio" entre Lula e Moraes** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Opinião e ilação política de Nando Moura; a convergência de interesses em torno da estabilidade institucional não comprova consórcio criminoso. |
| **Partido Missão como "seita messiânica autoritária" ('Bucholini')** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Hipérbole e caricatura satírica do comunicador para ridicularizar a pré-candidatura de Renan Santos e seu baixo desempenho em pesquisas (2% a 3%). |

---

## ⚖️ 4. O Contraditório & A Versão dos Citados / Defesa Oficial

### 4.1. Da Defesa do Senador Flávio Bolsonaro (PL)
1. **Regularidade de Relações e Doações Eleitorais:** A assessoria jurídica do senador reitera que todas as doações recebidas na campanha de 2022 — inclusive as doações efetuadas pelo pastor Fabiano Zettel — foram integralmente declaradas, auditadas e aprovadas pelo Tribunal Superior Eleitoral (TSE).
2. **Inexistência de Tráfico de Influência:** Nega qualquer intermediação ilícita para projetos audiovisuais ou favorecimento regulatório em prol do Banco Master, afirmando que as insinuações de opositores visam desgastar sua pré-candidatura consolidada em 2026.

### 4.2. Do Supremo Tribunal Federal e Ministro Alexandre de Moraes
1. **Regularidade da Condução do Inquérito 4781 e Inq. 4874:** As decisões proferidas no âmbito das investigações do 8 de janeiro e milícias digitais foram referendadas reiteradas vezes pelo Plenário do STF, com fundamentação na preservação da ordem constitucional e da soberania democrática.
2. **Imparcialidade e Autonomia do Ministério Público:** Os processos obedecem a manifestações formais da PGR, afastando teses de perseguição casuística.

### 4.3. Do Movimento Brasil Livre (MBL) e Partido Missão
A coordenação nacional do MBL e o pré-candidato Renan Santos afirmam que:
1. **Críticas Fundamentadas em Ideias:** A mobilização do Partido Missão pauta-se na renovação geracional da direita e na apresentação do projeto da "Segunda República", rechaçando adjetivações caricaturais de adversários magoados.
2. **Pesquisas Eleitorais e Momento Político:** Argumentam que as pesquisas de largada não captam o engajamento orgânico das bases digitais e o teto de crescimento que a legenda experimentará no início oficial do período eleitoral.
"""

def update_r55():
    with open(R55_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    
    if "Padrão Admiralty System" in content:
        print("R55 já contém Admiralty System.")
        return
        
    pattern = r"(---(?:\r?\n)+## 💬 4\. Termômetro Popular)"
    match = re.search(pattern, content)
    if match:
        new_content = content[:match.start()] + R55_ADMIRALTY_AND_CONTRADITORIO.strip() + "\n\n" + content[match.start():]
        new_content = re.sub(r"## 💬 4\. Termômetro Popular", "## 💬 5. Termômetro Popular: Mineração dos Comentários", new_content)
        new_content = re.sub(r"## 🔬 5\. Matriz de Triangulação Forense Multimodal", "## 🔬 6. Matriz de Triangulação Forense Multimodal", new_content)
        new_content = re.sub(r"## 📌 6\. Impacto Eleitoral e Desdobramentos para 2026", "## 📌 7. Impacto Eleitoral e Desdobramentos para 2026", new_content)
        
        with open(R55_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R55 atualizado com sucesso!")
    else:
        print("Não encontrou o ponto de inserção em R55.")

if __name__ == "__main__":
    update_r54()
    update_r55()
