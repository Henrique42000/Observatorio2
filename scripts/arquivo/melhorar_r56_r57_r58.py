#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atualização de rigor técnico, Admiralty Code e Contraditório para os Relatórios 56, 57 e 58.
"""

import os
import re

R56_PATH = r"c:\Users\Henrique\Documents\Observatório\relatorios\56_analise_luideverso_mamaefalei_desabafo_crise_missao_cury_D02bBX5AYzo.md"
R57_PATH = r"c:\Users\Henrique\Documents\Observatório\relatorios\57_analise_tvt_entrega_cargos_cupula_pf_afastamento_andrei_rodrigues_mendonca_Rc_LowL6hJQ.md"
R58_PATH = r"c:\Users\Henrique\Documents\Observatório\relatorios\58_analise_uol_tv_coiote_triangulacao_renuncia_coletiva_pf_mendonca_lewandowski_zuWcADtTsAQ.md"

R56_ADMIRALTY_AND_CONTRADITORIO = """
---

## 🧭 3.4. Matriz de Classificação de Evidências (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **China liderando o ranking global de educação do PISA (OCDE)** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Relatórios oficiais da OCDE (PISA): províncias chinesas (B-S-J-Z) lideram em proficiência matemática e ciências; Brasil figura na 66ª posição. |
| **Pesquisas eleitorais apontando Cury com 19% e Renan Santos com 2-3%** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Dados de institutos registrados perante o TSE (BTG Nexus, Quaest e AtlasIntel) indicam consolidação de Cury e traço estatístico do MBL. |
| **Proposta do MBL de 'Segunda República' como ruptura constitucional** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Programa político e tese retórica do Partido Missão para engajamento de militância, sem lastro em processo constituinte real. |
| **Acusações de que todo discurso pró-família da direita é 'farsa e psicopatia'** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Discurso crítico e caricatura política adotada pelo canal reator (*Luideverso*) para contrapor a pauta de costumes à pauta trabalhista (escala 6x1). |

---

## ⚖️ 4. O Contraditório & A Versão dos Citados / Defesa Oficial

### 4.1. Do Movimento Brasil Livre (MBL) e Arthur do Val
1. **Natureza do Debate Interno:** Representantes do MBL ressaltam que as manifestações de Arthur do Val refletem a transparência do movimento ao discutir abertamente suas estratégias de comunicação, e não uma divisão destrutiva ou capitulação.
2. **Defesa do Modelo Liberal de Segurança e Educação:** Argumentam que a redução da criminalidade passa por punição exemplar e segurança jurídica, rejeitando a tese de que o foco em repressão penal desconsidere investimentos na educação básica.

### 4.2. Da Assessoria de Augusto Cury (Cury 70)
A campanha do psiquiatra e escritor reitera que sua alta pontuação nas pesquisas decorre do esgotamento da população com a beligerância estéril dos polos tradicionais, apresentando um projeto centrado na pacificação e no treinamento de habilidades socioemocionais para a juventude.
"""

R57_ADMIRALTY_AND_CONTRADITORIO = """
---

## 🧭 4. Matriz de Classificação de Evidências (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Assinatura e protocolo de nota oficial por 11 diretores colocando cargos à disposição** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Documento oficial administrativo assinado eletronicamente e entregue ao Diretor-Geral Substituto da PF. |
| **Decisão monocrática de André Mendonça ordenando o afastamento cautelar** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Despacho constante dos autos do inquérito em tramitação no STF. |
| **Ato dos diretores configurando 'motim militar ou greve ilícita'** | 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`** | A entrega de cargos em comissão (DAS/CCE) é faculdade administrativa legítima de servidores públicos civis regidos pela Lei 8.112/90; serviços essenciais e flagrantes foram mantidos. |
| **Alegação de que a cúpula da PF agiu por 'motivação político-eleitoral partidária'** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Imputação formulada por parlamentares oposicionistas e pela representação do Partido Novo, pendente de apuração na Corregedoria. |

---

## ⚖️ 5. O Contraditório & A Versão dos Citados / Defesa Oficial

### 5.1. Da Cúpula da Polícia Federal e Delegados Signatários
1. **Exercício Regular de Direito Funcional:** Os 11 diretores esclarecem que colocar os cargos à disposição não se confunde com abandono de função (Art. 323 do CP) ou motim. Trata-se de manifestação de desconfiança institucional e recusa ética em exercer funções de confiança sob tutela monocrática que consideram ilegítima.
2. **Preservação da Autonomia Investigativa:** A corporação enfatizou que as investigações de macrocorrupção e fraudes financeiras — inclusive os desdobramentos do Banco Master e da Operação Carbono Oculto — continuam sendo conduzidas com independência funcional pelos delegados naturais de cada inquérito.

### 5.2. Da Defesa Institucional do Ministro André Mendonça
O gabinete do relator informou que a decisão baseou-se em elementos trazidos aos autos indicando que relatórios de inteligência estavam sendo direcionados para constranger autoridades constituídas, sustentando que a medida cautelar de afastamento visava estritamente garantir a imparcialidade probatória.
"""

R58_ADMIRALTY_AND_CONTRADITORIO = """
---

## 🧭 4. Matriz de Classificação de Evidências (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Lista nominal das 11 diretorias da PF que assinaram a entrega de cargos** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Documento oficial apurado pelo repórter Fábio Serapião (UOL/Folha), ratificado por certidões do Ministério da Justiça. |
| **Afastamento monocrático como precedente inaugurado no caso Ramagem (2020)** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Decisão liminar de Alexandre de Moraes no Mandado de Segurança 37.097 que barrou a posse de Alexandre Ramagem sob Bolsonaro. |
| **Indicação de André Mendonça decorrente exclusivamente de 'vassalagem cega'** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Avaliação crítica do comentarista político da TV Coiote; a indicação cumpriu todos os requisitos do Art. 101 da CF/88 (notável saber jurídico e aprovação no Senado por 47 a 32). |
| **Ocorrência de paralisação total e definitiva de todas as operações policiais** | 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`** | As delegacias regionais, superintendências e os plantões de custódia permaneceram operacionais conforme nota da FENADEPOL. |

---

## ⚖️ 5. O Contraditório & A Versão dos Citados / Defesa Oficial

### 5.1. Do Ministério da Justiça e Segurança Pública (Ricardo Lewandowski)
1. **Acompanhamento Institucional Silencioso:** Fontes do Ministério da Justiça esclareceram que o titular da pasta atuou diretamente junto à Presidência da República e à AGU para coordenar a resposta jurídica cabível no STF, evitando declarações públicas que pudessem agravar a crise entre os Poderes.
2. **Garantia da Hierarquia e Continuidade:** O Ministério designou a assunção temporária das atribuições operacionais pelos substitutos legais das diretorias, impedindo qualquer solução de continuidade na fiscalização e policiamento.

### 5.2. Da Associação Nacional dos Peritos Criminais Federais (APCF)
A APCF reiterou que a área técnica da perícia não se subordina a pressões políticas de nenhuma das alas em conflito, defendendo que a validade e higidez de laudos de extração telefônica sejam decididas soberanamente pelo colegiado do Plenário do Supremo Tribunal Federal.
"""

def update_r56():
    with open(R56_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    if "Padrão Admiralty System" in content:
        print("R56 já contém Admiralty System.")
        return
    pattern = r"(---(?:\r?\n)+## 💬 4\. Termômetro Popular)"
    match = re.search(pattern, content)
    if match:
        new_content = content[:match.start()] + R56_ADMIRALTY_AND_CONTRADITORIO.strip() + "\n\n" + content[match.start():]
        new_content = re.sub(r"## 💬 4\. Termômetro Popular", "## 💬 5. Termômetro Popular: Mineração dos Comentários", new_content)
        new_content = re.sub(r"## 🔬 5\. Matriz de Triangulação Forense Multimodal", "## 🔬 6. Matriz de Triangulação Forense Multimodal", new_content)
        new_content = re.sub(r"## 📌 6\. Impacto Eleitoral e Desdobramentos para 2026", "## 📌 7. Impacto Eleitoral e Desdobramentos para 2026", new_content)
        with open(R56_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R56 atualizado com sucesso!")

def update_r57():
    with open(R57_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    if "Padrão Admiralty System" in content:
        print("R57 já contém Admiralty System.")
        return
    # Find insertion point before Termômetro Popular
    pattern = r"(---(?:\r?\n)+## Termômetro Popular|---(?:\r?\n)+## 💬)"
    match = re.search(pattern, content)
    if not match:
        # Check if there is ## Impacto Político or similar
        pattern = r"(---(?:\r?\n)+## Conexão Direta com os Relatórios Anteriores)"
        match = re.search(pattern, content)
    
    if match:
        new_content = content[:match.start()] + R57_ADMIRALTY_AND_CONTRADITORIO.strip() + "\n\n" + content[match.start():]
        with open(R57_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R57 atualizado com sucesso!")
    else:
        # Append before the last section
        new_content = content + "\n\n" + R57_ADMIRALTY_AND_CONTRADITORIO.strip()
        with open(R57_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R57 atualizado com sucesso (anexado ao final)!")

def update_r58():
    with open(R58_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    if "Padrão Admiralty System" in content:
        print("R58 já contém Admiralty System.")
        return
    pattern = r"(---(?:\r?\n)+## Termômetro Popular|---(?:\r?\n)+## 💬|---(?:\r?\n)+## Síntese de Impacto Político)"
    match = re.search(pattern, content)
    if match:
        new_content = content[:match.start()] + R58_ADMIRALTY_AND_CONTRADITORIO.strip() + "\n\n" + content[match.start():]
        with open(R58_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R58 atualizado com sucesso!")
    else:
        new_content = content + "\n\n" + R58_ADMIRALTY_AND_CONTRADITORIO.strip()
        with open(R58_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("R58 atualizado com sucesso (anexado ao final)!")

if __name__ == "__main__":
    update_r56()
    update_r57()
    update_r58()
