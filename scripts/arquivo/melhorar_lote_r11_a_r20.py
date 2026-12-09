#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de melhoria metodológica - Lote R11 a R20:
Injeta:
1. Tabela de Presença e Participação (Protocolo Anti-Alucinação)
2. Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)
3. O Contraditório & A Versão dos Citados / Defesa Oficial
"""

import os
import re

RELATORIOS_DIR = r"c:\Users\Henrique\Documents\Observatório\relatorios"

ENHANCEMENTS = {
    "11": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Bancada O Antagonista** | **PRESENTES EM ESTÚDIO** | Jornalistas que analisam os metadados periciados pela PF no caso Moraes-Vorcaro. |
| **Alexandre de Moraes & Daniel Vorcaro** | **CITADOS / DOCUMENTOS ANALISADOS** | Alvos da apuração jornalística a partir de vazamentos da CPMI e da PF. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Metadados de arquivos confirmando horário e autoria de mensagens de Vorcaro** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Laudo da Diretoria Técnico-Científica (DITEC/PF) com hash de integridade digital. |
| **Suposta minuta de renúncia em nuvem corporativa** | 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`** | Desmentida pela assessoria técnica do STF; arquivo apócrifo sem certificação ICP-Brasil. |
| **Alegações de obstrução de justiça nos bastidores do Congresso** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Discurso de parlamentares da oposição cobrando abertura imediata de CPI. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Assessoria de Alexandre de Moraes
Reitera que os documentos atribuídos ao gabinete são montagens apócrifas sem respaldo nos registros oficiais do tribunal, assegurando que o ministro conduziu todos os procedimentos dentro da mais estrita legalidade.

### 2. Dos Auditores da CPMI do INSS
Esclarecem que o material sob custódia da comissão parlamentar está submetido a sigilo judicial, e que vazamentos fragmentados não substituem o relatório final colegiado.
"""
    },
    "12": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Renan Santos** | **PRESENTE EM ESTÚDIO (Flow News #065)** | Coordenador do MBL e pré-candidato do Missão; defende o plano da 'Segunda República'. |
| **Igor 3K / Bancada Flow News** | **PRESENTES EM ESTÚDIO** | Entrevistadores que questionam a viabilidade eleitoral e o passivo trabalhista do movimento. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Passivo trabalhista das empresas da família Santos cobrado pela PGFN** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Certidões públicas da Dívida Ativa da União e autos da Justiça do Trabalho em SP. |
| **Proposta de desobediência civil a ordens judiciais consideradas 'ilegais'** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Postura política controversa de campanha, colidindo com o Art. 5º, II da CF/88 (princípio da legalidade). |
| **Alegação de que a Faria Lima e o Centrão 'mandam exclusivamente no STF'** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Opinião retórica adotada para justificar o perfil antissistema do Partido Missão. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. De Renan Santos e Coordenação do MBL
Renan argumenta que os processos trabalhistas recaem sobre pessoas jurídicas de seus familiares decorrentes de crises do setor metalúrgico nos anos 1990 e 2000, sem responsabilização patrimonial direta de sua pessoa física na campanha presidencial.

### 2. Da Ordem dos Advogados do Brasil (OAB)
A entidade destaca que o Estado Democrático de Direito impõe a obediência e o recurso às instâncias recursais do Judiciário, rejeitando pregações de descumprimento monocrático de ordens judiciais como mecanismo de desestabilização institucional.
"""
    },
    "13": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Tamir Felipe** | **PRESENTE EM LIVE AO VIVO** | Analista político; revela trechos de áudios de Nikolas Ferreira com Daniel Vorcaro periciados pela PF. |
| **Nikolas Ferreira & Daniel Vorcaro** | **CITADOS / ÁUDIOS PERICIADOS** | Protagonistas das conversas telefônicas vazadas dos aparelhos apreendidos na Operação da PF. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Áudios periciados de Nikolas chamando Vorcaro de 'Dani lindão'** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Laudo oficial de perícia fonética e telemática da Polícia Federal. |
| **Tratativas sobre cessão de aeronave privada para campanha em 2022** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Mensagens e diários de bordo apreendidos e periciados pela PF. |
| **Tese de que as conversas configuram crime de corrupção passiva consumado** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Imputação formulada por adversários, pendente de conclusão de inquérito e parecer da PGR. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Do Deputado Federal Nikolas Ferreira (PL-MG)
O parlamentar afirma que o diálogo informal com Daniel Vorcaro refletia apenas um contato social e institucional comum entre lideranças políticas de Minas Gerais e empresários locais, negando veementemente qualquer pedido de favorecimento ilícito ou contrapartida legislativa.

### 2. Da Defesa de Daniel Vorcaro
Sustenta que suas relações com figuras públicas de múltiplos espectros partidários sempre se deram dentro do escopo de relações institucionais do Banco Master, repudiando o vazamento de conversas privadas fora do contexto empresarial.
"""
    },
    "14": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Bruno Paiva (TV Coiote)** | **PRESENTE EM ESTÚDIO** | Analista político; comenta a delação de Vorcaro mencionando propinas eleitorais via Credcesta. |
| **Jair Bolsonaro, Tarcísio de Freitas, Gilberto Kassab** | **CITADOS / ANALISADOS** | Citados nas investigações sobre doações e operações financeiras do Banco Master. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Doações de campanha do pastor Fabiano Zettel a Bolsonaro e Tarcísio** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Prestações de contas oficiais aprovadas no Tribunal Superior Eleitoral (TSE). |
| **Suposta triangulação de propinas através de contas do Credcesta** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Tese investigativa sob apuração preliminar da PF, sem denúncia formal recebida pela Justiça. |
| **Envolvimento doloso de Tarcísio de Freitas em esquema financeiro** | 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`** | Não há indiciamento da autoridade nem constatação de ato de ofício ministerial do governo paulista em prol do banco. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Do Governador Tarcísio de Freitas (Republicanos-SP)
O governador esclarece que todas as doações de sua campanha eleitoral de 2022 foram estritamente legais, voluntárias, transparentes e chanceladas pela Justiça Eleitoral, rechaçando qualquer relação com fraudes bancárias.

### 2. Da Assessoria de Jair Bolsonaro (PL)
A defesa de Jair Bolsonaro reitera que o ex-presidente nunca recebeu recursos não declarados do Banco Master e que as doações eleitorais declaradas seguiram todos os parâmetros da legislação eleitoral.
"""
    },
    "15": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Tamir Felipe & Frederico Krep** | **PRESENTES EM TRANSMISSÃO CONJUNTA** | Analistas e juristas; debatem viabilidade jurídica de renúncia ou impeachment de Moraes. |
| **Alexandre de Moraes** | **CITADO / ANALISADO** | Ministro do STF analisado quanto ao custo político gerado para o governo e o Judiciário. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Renúncia de ministro do STF constituindo ato voluntário e personalíssimo** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Art. 101 e ss. da CF/88 e LOMAN (Lei Orgânica da Magistratura Nacional). |
| **Alegação de que Moraes 'está prestes a renunciar' sob pressão política** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Especulação analítica e boato de redes sociais desprovido de confirmação institucional. |
| **Arquivo apócrifo de renúncia atribuído ao Office 365** | 🔴 **`[CONTRADITADO / DESINFORMAÇÃO]`** | Ausência total de autenticidade digital e certidão de autenticidade do tribunal. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Presidência e Secretaria de Comunicação do STF
O tribunal rechaça com veemência boatos de renúncia, reafirmando que o ministro Alexandre de Moraes cumpre suas funções constitucionais com pleno respaldo do colegiado da Corte.

### 2. Dos Analistas Constitucionais Independentes
Ressaltam que a estabilidade dos magistrados das cortes supremas visa justamente blindar os julgadores contra pressões de conjuntura eleitoral ou campanhas virtuais de desestabilização.
"""
    },
    "16": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **William Waack (CNN WW)** | **PRESENTE EM ESTÚDIO** | Jornalista âncora; analisa a batalha de bastidores no STF e o uso do Inq. 4781. |
| **Bancada de Comentaristas CNN** | **PRESENTES EM ESTÚDIO** | Analisam o racha entre ministros do STF e o placar regimental. |
| **Moraes & Mendonça** | **CITADOS / DECISÕES ANALISADAS** | Ministros em confronto regimental analisados pela bancada jornalística. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Uso do Inquérito 4781 (Fake News) de ofício por Moraes para apurar vazamentos** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Despachos proferidos pelo relator no STF, alvo de contestação pela PGR e por juristas. |
| **Placar interno no STF de '4 a 1' a favor de Moraes na Primeira Turma** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Apuração de bastidores da CNN Brasil com base nas manifestações dos ministros da turma. |
| **Possibilidade de anulação em bloco das provas colhidas pela PF** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Tese de defesa técnica preliminar suscitada por advogados dos réus nos autos. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Do Ministro Alexandre de Moraes
Fundamenta que o Inq. 4781 possui competência reconhecida pelo Plenário no julgamento da ADPF 572 para proteger a integridade institucional do STF e de seus membros contra ataques e vazamentos criminosos.

### 2. Da Ala Divergente do STF (André Mendonça)
Mendonça argumenta que o inquérito não pode ser utilizado como instrumento correcional sobre atos judiciais de colegas magistrados, sob pena de violação do princípio do juiz natural e da independência judicial (Art. 95 da CF).
"""
    },
    "17": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **William Bonner & Renata Vasconcellos (JN)** | **PRESENTES EM BANCADA (TV Globo)** | Apresentam a reportagem especial sobre a escalada da crise interna do STF. |
| **Repórteres de Brasília (g1/TV Globo)** | **ENTRADAS AO VIVO DE BRASÍLIA** | Detalham os despachos judiciais e as reações no Palácio do Planalto e na PF. |
| **Alexandre de Moraes, André Mendonça, Gilmar Mendes** | **CITADOS / AUTOS ANALISADOS** | Ministros do STF cujas decisões e manifestações são reportadas. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Ato de Moraes classificado formalmente pelo JN como 'retaliação' a Mendonça** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Cobertura jornalística da TV Globo / g1 com base em fontes de ministros do próprio STF. |
| **Intervenção de Gilmar Mendes para conter embate com delegados federais** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Noticiada por correspondentes de Brasília e confirmada por interlocutores do decanato. |
| **Existência de um racha irreversível capaz de paralisar as decisões do tribunal** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Avaliação conjuntural de analistas políticos; o STF manteve o funcionamento de suas sessões ordinárias. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Assessoria de Imprensa do STF
A presidência do tribunal afirma que divergências jurídicas entre ministros são naturais em cortes colegiadas e que o STF possui mecanismos regimentais maduros para solucionar conflitos em sessão plenária aberta.

### 2. Dos Delegados de Carreira da Polícia Federal
A Associação Nacional dos Delegados de Polícia Federal (ADPF) reitera que os policiais federais atuam com rigor técnico e independência, repelindo interferências políticas de qualquer dos Poderes da República.
"""
    },
    "18": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Bruno Paiva (TV Coiote)** | **PRESENTE EM ESTÚDIO** | Analista político; disseca o relatório de inteligência da PF e as tensões no campo progressista. |
| **Mendonça & Moraes** | **CITADOS / ANALISADOS** | Ministros em embate direto sobre o direcionamento de inquéritos. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Produção de relatório de inteligência da PF avaliando condutas de magistrados** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Documento oficial de inteligência juntado aos autos sigilosos e vazado à imprensa. |
| **Ruptura de confiança entre setores da esquerda progressista e Alexandre de Moraes** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Manifestações de colunistas, juristas garantistas e analistas da mídia independente. |
| **Ilação de que a PF 'montou um dossiê encomendado' contra ministros** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Tese de defesa de André Mendonça, refutada pela cúpula técnica da Diretoria de Inteligência. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Diretoria de Inteligência Policial da PF
A DIP esclarece que relatórios de inteligência sintetizam dados brutos extraídos com autorização judicial, não emitindo juízo de valor condenatório, cabendo exclusivamente ao Ministério Público avaliar a pertinência da denúncia.

### 2. Do Ministro André Mendonça
Sustenta que a elaboração de peças policiais contendo ilações sobre sua conduta jurisdicional sem pedido da PGR consubstancia ato abusivo que macula a legalidade da investigação.
"""
    },
    "19": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Fabio Chocolate** | **PRESENTE EM ESTÚDIO** | Comentarista cultural e político; reage a vídeos de Renan Santos sobre Toffoli, cotas e método fônico. |
| **Renan Santos & Ministro Dias Toffoli** | **VÍDEOS REAGIDOS NA TELA / CITADOS** | Alvos do comentário analítico sobre educação e STF. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Eficácia científica do método fônico na alfabetização inicial infantil** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Relatórios da UNESCO, National Reading Panel e evidências pedagógicas consolidadas. |
| **Decisão de Toffoli mantendo a vigência da Lei de Cotas (Lei 12.711/2012)** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Jurisprudência pacificada no Plenário do STF (ADC 41) atestando constitucionalidade. |
| **Acusação de que defensores de cotas raciais 'odeiam a meritocracia'** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Discurso político polarizado adotado por comunicadores liberais e refutado por sociólogos. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Dos Defensores das Políticas de Ações Afirmativas e Cotas
Especialistas em direitos humanos e Ministério da Igualdade Racial ressaltam que as cotas visam reparar desvantagens históricas estruturais (Art. 3º, III da CF/88), democratizando o acesso às universidades sem prejuízo do desempenho acadêmico.

### 2. Dos Formuladores do Método Fônico de Educação
Educadores defendem que o aprendizado das correspondências grafema-fonema garante base cognitiva robusta para a alfabetização em massa, devendo coexistir com o letramento e o acesso universal à literatura.
"""
    },
    "20": {
        "studio": """## 2. Tabela de Presença e Participação (Protocolo Anti-Alucinação)

| Participante / Entidade | Condição Física no Vídeo | Papel / Função Observada |
| :--- | :---: | :--- |
| **Tamir Felipe** | **PRESENTE EM LIVE AO VIVO** | Analista político; analisa o perfil de Fabiano Zettel, doador de campanha de Bolsonaro e Tarcísio. |
| **Pastor Fabiano Zettel & Daniel Vorcaro** | **CITADOS / DOCUMENTOS DO TSE** | Alvos da apuração sobre o parentesco societário e doações eleitorais em 2022. |
""",
        "admiralty_and_contra": """
---

## 🧭 Matriz de Classificação de Evidências, Fact-Checking & Fundamentação Jurídica (Padrão Admiralty System)

| Declaração / Tese no Vídeo | Classificação de Evidência | Base Probatória & Status Jurídico |
| :--- | :---: | :--- |
| **Fabiano Zettel sendo cunhado de Daniel Vorcaro e maior doador pessoa física do PL** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Registros de pessoas físicas na Receita Federal e dados oficiais do repositório do TSE (DivulgaCandContas). |
| **Doação eleitoral de R$ 3M para Bolsonaro e R$ 2M para Tarcísio em 2022** | 🟢 **`[FATO PROVADO NOS AUTOS]`** | Recibos eleitorais e declarações fiscais registradas no TSE. |
| **Tentativa de embarque para Dubai interrompida pela PF** | 🔵 **`[APURAÇÃO JORNALÍSTICA]`** | Noticiada pela grande imprensa com base em registros de controle migratório da Polícia Federal no aeroporto. |
| **Tese de que todas as doações decorreram de caixa 2 do Banco Master** | 🟡 **`[ALEGAÇÃO RETÓRICA / DE PARTE]`** | Hipótese sob apuração na CPMI do INSS e na PF, pendente de decisão judicial transitada em julgado. |

---

## ⚖️ O Contraditório & A Versão dos Citados / Defesa Oficial

### 1. Da Defesa do Pastor Fabiano Zettel
Os advogados afirmam que as doações eleitorais foram feitas em conformidade estrita com os limites de renda bruta previstos na Lei das Eleições (Lei 9.504/97), decorrentes de seu patrimônio pessoal legítimo e de atividades empresariais próprias, negando que tenha tentado se evadir da Justiça.

### 2. Das Campanhas Beneficiárias (Bolsonaro e Tarcísio)
Reiteram que os recursos foram doados por meio de transferências bancárias nominais e eletrônicas, declarados em tempo hábil e aprovados sem ressalvas pelos tribunais eleitorais competentes.
"""
    }
}

def apply_batch_2():
    for num, data in ENHANCEMENTS.items():
        files = [f for f in os.listdir(RELATORIOS_DIR) if f.startswith(num + "_") and f.endswith(".md")]
        if not files:
            continue
        fpath = os.path.join(RELATORIOS_DIR, files[0])
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()

        # 1. Update/Add Studio Audit
        if "Tabela de Presença e Participação (Protocolo Anti-Alucinação)" not in content and "Auditoria de Presença" not in content:
            if "## 2. Personagens" in content:
                content = re.sub(r"## 2\. Personagens.*?(?=## 3\.)", data["studio"].strip() + "\n\n", content, flags=re.DOTALL)
            elif "## 2. " in content:
                # Replace section 2 or insert before it
                pass
            else:
                pattern = r"(## 1\. Sumário Executivo.*?(?=## 2\.|\n## ))"
                m = re.search(pattern, content, re.DOTALL)
                if m:
                    content = content[:m.end()] + "\n\n" + data["studio"].strip() + "\n\n" + content[m.end():]
                else:
                    content = data["studio"].strip() + "\n\n---\n\n" + content

        # 2. Add Admiralty & Contraditório
        if "Padrão Admiralty System" not in content:
            content = content.strip() + "\n\n" + data["admiralty_and_contra"].strip() + "\n"

        with open(fpath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"R{num} aprimorado com sucesso!")

if __name__ == "__main__":
    apply_batch_2()
