# ⚖️ Scorecard de Integridade e Probidade Política: Eleições 2026

* **Documento:** Sistema Objetivo de Pontuação e Ranqueamento Ético-Jurídico dos Presidenciáveis
* **Critério Central:** **Crimes comprovados/investigados e atos amorais/fisiológicos diminuem pontos.**
* **Base Metodológica:** Art. 37 da CF/88 (*Princípio da Moralidade e Impessoalidade*), Código Penal, Lei das Eleições (Lei 9.504/97), Lei da Improbidade (Lei 8.429/92) e evidências dos Relatórios 01 a 42 do Observatório.
* **Pontuação Inicial Padrão:** **100 Pontos** para todos os postulantes.
* **Status:** 🟢 **SISTEMA ATUALIZADO & AUDITADO**

---

> [!TIP]
> **Navegação Interativa no Markdown Preview Enhanced (MPE):**
> * 📑 **Sidebar TOC:** Pressione **`Esc`** dentro da visualização para abrir a árvore de navegação e pular direto ao candidato desejado.
> * 🔍 **Busca Local:** Pressione **`Ctrl + F`** no preview para pesquisar pontuações, leis (CP, CF/88) e nomes de réus.
> * 🖨️ **Exportação PDF/HTML:** Clique com o botão direito no preview para exportar o scorecard oficial.

<!-- TOC depthFrom:2 depthTo:3 -->

[TOC]

<!-- /TOC -->

---

## 📐 1. Modelagem Matemática & Critérios de Penalização (KaTeX)

O cálculo do Índice de Probidade Política ($S_i$) de cada agente público $i$ é regido pelo modelo aditivo de penalidades e bonificações:

$$S_i = S_0 - \sum_{k=1}^{m} P_{i,k} + \sum_{j=1}^{n} B_{i,j}$$

$$\text{Onde: } \begin{cases}
S_0 = 100 & \text{(Escore base universal de presunção de probidade)} \\
P_{i,k} \in [5, 30] & \text{(Penalidades por infrações penais, caixa 2 ou atos amorais)} \\
B_{i,j} \in [10, 20] & \text{(Bonificações por ficha limpa, governança fiscal e transparência)}
\end{cases}$$

$$\text{Classificação Estrutural: } \mathcal{C}(S_i) = \begin{cases}
\text{🟢 Elevada Probidade}, & \text{se } S_i \ge 85 \\
\text{🟡 Regular / Atenção}, & \text{se } 60 \le S_i < 85 \\
\text{🟠 Alerta / Comprometido}, & \text{se } 40 \le S_i < 60 \\
\text{🔴 Risco Crítico / Colapso}, & \text{se } S_i < 40
\end{cases}$$

| Gravidade | Categoria da Ocorrência | Critério / Enquadramento Legal | Impacto na Pontuação |
| :---: | :--- | :--- | :---: |
| 🔴 **GRAVÍSSIMA** | **Crimes Contra a Administração & Corrupção** | Condenação ou inquérito robusto por Corrupção Passiva/Ativa (Arts. 317/333 CP), Peculato (Art. 312 CP) ou Lavagem de Dinheiro (Lei 9.613/98). | **-20 a -30 pts** |
| 🔴 **GRAVÍSSIMA** | **Caixa Dois Eleitoral & Ocultação de Gastos** | Doações não declaradas em dinheiro vivo, uso de "laranjas" (interpostas pessoas) ou voos/jatinhos ocultos (Art. 350 Código Eleitoral / Arts. 23 e 30-A da Lei 9.504/97). | **-15 a -25 pts** |
| 🟠 **GRAVE** | **Tráfico de Influência & Promiscuidade Financeira** | Intermediação privada com banqueiros ou empresários investigados, contratos familiares opacos ou recebimento de jatinhos/viagens de luxo (Art. 332 CP / Art. 55 CF/88). | **-10 a -20 pts** |
| 🟡 **MÉDIA** | **Fisiologismo Extremo & Loteamento do Estado** | Entrega de ministérios, estatais e verbas a caciques condenados ou réus do Centrão em troca de sustentação parlamentar. | **-10 a -15 pts** |
| 🟡 **MÉDIA** | **Atos Amorais & Nepotismo / Quebra de Decoro** | Nomeação de parentes diretos ou cruzados (Súmula Vinculante 13 do STF) e contradição flagrante entre discurso público e prática de bastidor. | **-5 a -15 pts** |
| 🟢 **POSITIVA** | **Ficha Limpa & Histórico Técnico Executivo** | Ausência total de condenações, contas de governo aprovadas sem ressalvas pelo TCE/TCU e índices consolidados de segurança/gestão. | **+10 a +20 pts** |
| 🟢 **POSITIVA** | **Rejeição ao Balcão do Centrão & Transparência** | Autofinanciamento, recusa formal a fundões partidários bilionários e compromisso documental com a moralidade administrativa (Art. 37 CF/88). | **+10 a +15 pts** |

---

## 🏆 2. Ranking Geral de Integridade dos Candidatos (2026)

```mermaid
graph TD
    subgraph G1["🟢 TIER 1: ELEVADA PROBIDADE (85 a 100 pts)"]
        Caiado["Ronaldo Caiado (95 pts)"]
        Cury["Augusto Cury (95 pts)"]
    end
    subgraph G2["🟡 TIER 2: REGULAR / ATENÇÃO (60 a 84 pts)"]
        Leite["Eduardo Leite (75 pts)"]
        Tebet["Simone Tebet (75 pts)"]
        Ratinho["Ratinho Júnior (75 pts)"]
        Zema["Romeu Zema (70 pts)"]
        Ciro["Ciro Gomes (70 pts)"]
        Renan["Renan Santos (65 pts)"]
    end
    subgraph G3["🟠 TIER 3: ALERTA / COMPROMETIDO (40 a 59 pts)"]
        Tarcisio["Tarcísio de Freitas (50 pts)"]
    end
    subgraph G4["🔴 TIER 4: RISCO CRÍTICO / COLAPSO (< 40 pts)"]
        Lula["Lula da Silva (25 pts)"]
        Marcal["Pablo Marçal (20 pts)"]
        Flavio["Flávio Bolsonaro (15 pts)"]
    end
```

| Posição | Candidato | Partido / Aliança | Pontuação | Classificação de Risco | Status Legal Predominante |
| :---: | :--- | :--- | :---: | :---: | :--- |
| 🥇 **1º** | **Ronaldo Caiado** | União Brasil (Centro-Direita) | **95 Pontos** | 🟢 **Elevada Probidade** | Ficha limpa irretocável; foco em segurança Sulpol |
| 🥇 **2º** | **Augusto Cury** | Cury 70 (Despolarizado) | **95 Pontos** | 🟢 **Elevada Probidade** | Sem processos penais; inexperiência orçamentária |
| 🥉 **3º** | **Eduardo Leite** | PSDB (Social-Democracia) | **75 Pontos** | 🟡 **Regular / Atenção** | Responsabilidade fiscal; passivo de enchentes no RS |
| **4º** | **Simone Tebet** | MDB (Centro Democrático) | **75 Pontos** | 🟡 **Regular / Atenção** | Gestão no Planejamento; aliança com caciques regionais |
| **5º** | **Ratinho Júnior** | PSD (Conservador Moderado) | **75 Pontos** | 🟡 **Regular / Atenção** | Boa gestão no PR; alinhamento pragmático com Kassab |
| **6º** | **Romeu Zema** | Novo (Liberal / Centro-Dir.) | **70 Pontos** | 🟡 **Regular / Atenção** | Auto-aumento de 298% e preconceito regional (R41) |
| **7º** | **Ciro Gomes** | PDT (Trabalhista / Opositor) | **70 Pontos** | 🟡 **Regular / Atenção** | Isolamento partidário; litígios judiciais por calúnia |
| **8º** | **Renan Santos** | Partido Missão (Anti-Centrão) | **65 Pontos** | 🟡 **Regular / Atenção** | Dívida de R$ 400 mi, passivo trabalhista e elo Refit (R42) |
| **9º** | **Tarcísio de Freitas** | Republicanos (Direita Moderada)| **50 Pontos** | 🟠 **Alerta / Comprometido** | Doação Zettel/Vorcaro e loteamento com Kassab (R14, R20) |
| **10º** | **Lula da Silva** | PT (Federação Brasil da Esperança)| **25 Pontos** | 🔴 **Risco Crítico Extremo** | Fisiologismo com Centrão, blindagem do STF e pactos |
| **11º** | **Pablo Marçal** | PRTB (Insurgente Digital) | **20 Pontos** | 🔴 **Altíssimo Risco** | Condenação pregressa e laudos falsificados em 2024 |
| **12º** | **Flávio Bolsonaro** | PL (Direita Bolsonarista) | **15 Pontos** | 🔴 **Colapso Ético-Legal** | Rachadinhas, Banco Master/Dark Horse e 58% rejeição |

---

## 🎖️ 2.1 Scorecard de Atores-Chave & Operadores Parlamentares / Religiosos

Avaliação complementar dos principais protagonistas de bastidor investigados nos Relatórios 01 a 40:

| Posição | Agente / Operador | Função / Identificação | Pontuação | Classificação | Fator Determinante da Penalidade |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **1º** | **Andrei Rodrigues** | Diretor-Geral da Polícia Federal | **70 Pontos** | 🟡 **Autonomia sob Risco** | Condução técnica; pressão de relatórios e vazamentos |
| **2º** | **Paulo Gonet** | Procurador-Geral da República | **65 Pontos** | 🟡 **Manobra de Nulidade** | Parecer questionando Mendonça; inércia funcional seletiva |
| **3º** | **Nikolas Ferreira** | Deputado Federal (PL-MG) | **35 Pontos** | 🔴 **Severo Desgaste** | Áudios com Vorcaro ('Dani lindão'), jatinhos e mineradoras |
| **4º** | **Gilberto Kassab** | Presidente do PSD / Secretário SP | **30 Pontos** | 🔴 **Fisiologismo Puro** | Controle de 1.000+ prefeituras e elo com Credcesta/Master |
| **5º** | **André Mendonça** | Ministro do Supremo Tribunal Federal | **30 Pontos** | 🔴 **Coragem vs Custódia** | Envio ao plenário (R39); retenção de HDs fora da cadeia |
| **6º** | **Ciro Nogueira** | Senador (PP-PI) / Centrão | **25 Pontos** | 🔴 **Manobra FGC Master** | Articulação legislativa para inflar garantia do FGC a R$ 1 mi |
| **7º** | **Alexandre de Moraes**| Ministro do Supremo Tribunal Federal | **15 Pontos** | 🔴 **Conflito / Retaliação** | Contratos de R$ 131 mi de Viviane Barci e uso do Inq. 4781 |
| **8º** | **Fábio Faria** | Ex-Ministro / Lobista do Master | **15 Pontos** | 🔴 **Tráfico de Influência** | Homem de ligação de Vorcaro com Moraes contaminando SBT |
| **9º** | **Fabiano Zettel** | Pastor da Lagoinha / Cunhado Vorcaro | **05 Pontos** | 🔴 **Fuga / Caixa Dois** | Maior doador de Bolsonaro/Tarcísio; tentativa de fuga p/ Dubai |
| **10º** | **Felipe Mourão** | 'O Sicário' / Operador Master | **00 Pontos** | 🔴 **Milícia / Óbito PF** | Ordem de agressão física a Lauro Jardim; óbito em cela PF |
| **11º** | **Daniel Vorcaro** | Banqueiro (Banco Master) | **00 Pontos** | 🔴 **Réu / Delação** | Presidiário em Brasília; gestão fraudulenta, BRB e CDB Ponzi |

* **Nikolas Ferreira (35 pts):** Perdeu 65 pontos por promiscuidade comprovada com Daniel Vorcaro ("Dani lindão" - R13, R24, R27), custeio de viagens em jatinhos privados em 2022 não declarados ao TSE e intermediação de interesses minerários privados em MG.
* **Fábio Faria (15 pts):** Ex-ministro bolsonarista identificado como o "homem de ligação" de Vorcaro com Alexandre de Moraes, articulando amortecimento de ações contra o Master e contaminando o SBT e a família Abravanel (R38).
* **Felipe Mourão (00 pts):** Integrante do grupo 'A Turma' que recebia R$ 1 milhão/mês de Vorcaro para violência física contra desafetos (ordem para quebrar os dentes de Lauro Jardim), encontrado morto por enforcamento na cela da PF após 9-12h de prisão (R31).
* **Ciro Nogueira (25 pts):** Articulador da tentativa de inflar a garantia do FGC para R$ 1 milhão para resgatar investidores VIPs do Master às custas do spread bancário popular (R32).
* **Alexandre de Moraes (15 pts) & André Mendonça (30 pts):** Moraes despencou pelo contrato de R$ 131 mi de Viviane Barci, uso do Inq. 4781 para retaliar Mendonça (barrado por Fachin) e intimidação judicial. Mendonça recuperou 5 pontos pela coragem de remeter o caso ao Plenário soberano (R39, R40), mas mantém penalidade pela retenção de dados digitais fora da cadeia de custódia (R26).
* **Paulo Gonet (65 pts):** Penalizado pela tentativa processual de anular as investigações de Moraes alegando falta de provocação prévia, em evidente contradição com a jurisprudência que validou o Inq. 4781 (R40).

## 📋 3. Fichamento Detalhado por Candidato & Dedução de Pontos

### 🥇 1º Lugar (Empatado): Ronaldo Caiado (União Brasil) — **95 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🟡 **-15 Pontos:** *Aliança Política com Gilberto Kassab (Centrão).* Escolha de Kassab como pré-candidato a vice na chapa presidencial. O desgaste das delações de Daniel Vorcaro sobre o esquema do Credcesta e propinas em SP (Relatório 14) contamina o discurso de pureza administrativa de Caiado.
  * 🟡 **-5 Pontos:** *Controvérsias de Letalidade na Segurança Pública.* Questionamentos judiciais e de ONGs sobre operações policiais rigorosas no modelo Sulpol.
* **Bonificações por Integridade:**
  * 🟢 **+15 Pontos:** *Histórico Executivo Ficha Limpa.* 40 anos de vida pública sem nenhuma condenação por corrupção ou desvio de verbas públicas. 88% de aprovação popular em Goiás e contas estaduais saneadas.
* **Saldo Final:** `100 - 20 + 15 =` **95 Pontos**.

---

### 🥇 1º Lugar (Empatado): Augusto Cury (Cury 70) — **95 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🟡 **-10 Pontos:** *Alianças com Dirigentes Fisiológicos do Avante/Solidariedade.* Vinculação a partidos controlados por caciques que operam fundos eleitorais bilionários.
  * 🟡 **-10 Pontos:** *Inconsistência Técnica de Gestão.* Apresentação de propostas inexequíveis em sabatinas (substituição em massa de servidores por drones e inteligência artificial), beirando o estelionato eleitoral retórico.
* **Bonificações por Integridade:**
  * 🟢 **+15 Pontos:** *Ausência Absoluta de Processos Judiciais.* Ficha limpa irretocável, carreira médica/literária sem qualquer vínculo com esquemas de desvio de dinheiro público.
* **Saldo Final:** `100 - 20 + 15 =` **95 Pontos**.

---

### ⚠️ 8º Lugar: Renan Santos (Partido Missão) — **65 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🟠 **-15 Pontos:** *Elo Orgânico com o Grupo Refit & Conexão PCC (Relatório 42).* Vinculação estreita com Cristiano Beraldo (ex-integrante do MBL e ex-vice-presidente da Refit de Ricardo Magro), empresa denunciada pelo GAECO/SP e MPF por sonegação bilionária, adulteração de combustíveis e lavagem de capitais associada a facções criminosas.
  * 🟠 **-10 Pontos:** *Passivo Trabalhista Familiar Oculto & Execuções Fiscais (Relatório 42).* Acúmulo de mais de 90 ações trabalhistas movidas por operários de suas antigas fábricas (sem pagamento de salários, verbas rescisórias e FGTS) e passivo de mais de R$ 400 milhões perante a Fazenda Nacional.
  * 🟠 **-10 Pontos:** *Inquéritos de Desinformação e Litígio no STF/TSE.* Investigação sobre 16 perfis não declarados de disparos digitais e decisões monocráticas no TSE (Dias Toffoli - Relatórios 07 e 12).
  * 🟡 **-10 Pontos:** *Histórico de Guerrilha Retórica e Cancelamento Virtual.* Atuação pregressa no MBL marcada por táticas agressivas de desqualificação de adversários e polêmicas públicas.
  * 🟡 **-5 Pontos:** *Opacidade de Financiamento Cívico Inicial.* Questionamentos jurídicos de opositores quanto à gestão de vaquinhas coletivas antes da fundação oficial da legenda.
* **Bonificações por Integridade:**
  * 🟢 **+15 Pontos:** *Rompimento Categórico com o Centrão e Fisiologismo.* Compromisso explícito de extinção de ministérios de loteamento, corte de 30 mil cargos de confiança e defesa da moralidade administrativa (Tese da "Segunda República").
* **Saldo Final:** `100 - 50 + 15 =` **65 Pontos**.

---

### ⚠️ 9º Lugar: Tarcísio de Freitas (Republicanos) — **50 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🔴 **-25 Pontos:** *Delação do Banco Master & Doação Clandestina de Fabiano Zettel (Relatórios 14 e 20).* Proposta de colaboração premiada de Daniel Vorcaro confirmando que a doação oficial de **R$ 2 milhões** em 2022 realizada pelo pastor Fabiano Zettel (cunhado de Vorcaro, preso pela PF ao tentar fugir para Dubai) foi contrapartida ilícita para assegurar o monopólio da PKL ON / Credcesta sobre a folha de pagamento dos servidores de SP.
  * 🟠 **-15 Pontos:** *Loteamento Estratégico do Governo de SP com Gilberto Kassab.* Entrega da Secretaria de Governo ao articulador do PSD para barganhar apoio com prefeituras e com a bancada da ALESP.
  * 🟡 **-15 Pontos:** *Demora na Descentralização do Consignado Paulista.* Manutenção da exclusividade da PKL ON Participações por mais de um ano de mandato, revogada apenas após o início do escândalo do Master em 2024/2025.
  * 🟡 **-10 Pontos:** *Fisiologismo com a Bancada Evangélica e Interesses Minerários.* Nomeações e facilitação institucional de pleitos de grupos investigados pela PF.
* **Bonificações por Integridade:**
  * 🟢 **+15 Pontos:** *Histórico Técnico Ficha Limpa no Ministério da Infraestrutura.* Grande capacidade de entrega de obras sem condenação judicial transitada em julgado.
* **Saldo Final:** `100 - 65 + 15 =` **50 Pontos**.

---

### 🚨 10º Lugar: Luiz Inácio Lula da Silva (PT) — **25 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🔴 **-25 Pontos:** *Passivo de Corrupção Sistêmica Pretérita (Mensalão e Petrolão).* Embora as condenações do Triplex e Sítio tenham sido anuladas pelo STF por incompetência territorial de Curitiba e suspeição do juiz, os esquemas de cooptação na Petrobras e fundos de pensão são fatos históricos materiais incontroversos.
  * 🟠 **-20 Pontos:** *Loteamento Explícito de Ministérios Estratégicos com o Centrão.* Entrega de pastas como Comunicações (Juscelino Filho/União Brasil - indiciado pela PF), Turismo e Minas e Energia para garantir blindagem e votos no Congresso Nacional.
  * 🟠 **-15 Pontos:** *Conivência com a Farra das Emendas Parlamentares e Blindagem do STF.* Articulação de bastidor com Davi Alcolumbre e ministros do Supremo para evitar CPIs incômodas e assegurar impunidade mútua no caso Master.
  * 🟠 **-10 Pontos:** *Pacto Secreto de Blindagem no Alvorada & Conluio no Senado (Relatório 38).* Reunião clandestina no Palácio da Alvorada com Gilmar Mendes garantindo apoio irrestrito a Alexandre de Moraes, enquanto orientava senadores petistas a atacarem André Mendonça para blindar o tribunal.
  * 🟡 **-10 Pontos:** *Quebra de Soberania Tecnológica e Cessão de Dados à Palantir/CIA (Relatórios 34 e 36).* Entrega de bancos de dados sensíveis do FUNDEB e da Defesa a corporações de inteligência militar dos EUA sem contrapartida soberana.
  * 🟡 **-5 Pontos:** *Relativização Ética Internacional.* Defesa e financiamento diplomático de regimes autoritários na América Latina (Venezuela e Nicarágua).
* **Bonificações por Integridade:**
  * 🟢 **+10 Pontos:** *Sobrevivência Institucional e Garantia de Programas Sociais.* Aprovação de contas e sustentação do piso constitucional de saúde e educação.
* **Saldo Final:** `100 - 85 + 10 =` **25 Pontos**.

---

### 🚨 12º Lugar: Flávio Bolsonaro (PL) — **15 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🔴 **-25 Pontos:** *Escândalo das "Rachadinhas" na ALERJ (Operação Furnas da Onça).* Apropriação indébita de salários de servidores do gabinete via Fabrício Queiroz, com movimentações atípicas de R$ 1,2 milhão em espécie e depósitos em dinheiro vivo.
  * 🔴 **-20 Pontos:** *Lavagem de Capitais Imobiliária e Comercial.* Compra de mansão de R$ 6 milhões em Brasília e operações de lavagem de dinheiro atestadas pelo MP-RJ na franquia da Kopenhagen no Rio.
  * 🔴 **-20 Pontos:** *Conexão Direta com Daniel Vorcaro / Filme "Dark Horse" e Jatinhos (Relatórios 13, 14 e 20).* Recebimento de **R$ 131 milhões** do Banco Master para financiar sua promoção política através de produção cinematográfica nos EUA e uso de aeronaves privadas custeadas pelo esquema Master/Zettel em 2022.
  * 🟠 **-15 Pontos:** *Trabalho de Bastidor para Abafar a CPI do Banco Master no Senado.* Atuação direta com Davi Alcolumbre e ministros do STF para impedir a convocação de diretores do Master e blindar sua rede de interesses.
  * 🟠 **-10 Pontos:** *Contaminação do Caso Fábio Faria e Rombo do BRB (Relatórios 32 e 38).* Envolvimento direto de seu ex-ministro e aliado como lobista de Vorcaro e Alexandre de Moraes, além da operação de absorção de carteiras podres de devedores fantasmas no banco estatal de Brasília.
  * 🟡 **-10 Pontos:** *Intermediação Minerária e Tráfico de Influência (Relatório 13).* Envolvimento nos diálogos gravados de Nikolas Ferreira com Daniel Vorcaro buscando favorecer mineradoras em MG.
* **Bonificações por Integridade:**
  * 🟢 **+15 Pontos:** *Oposição Fiscal e Defesa de Pautas Econômicas Liberais.* Atuação parlamentar contrária ao aumento de impostos e à regulação estatal no Senado.
* **Saldo Final:** `100 - 100 + 15 =` **15 Pontos**.

---

### ⚠️ 3º Lugar (Empatado): Eduardo Leite (PSDB) — **75 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🔴 **-20 Pontos:** *Desmonte do Código Ambiental do RS e Negligência Climática.* Desregulamentação de 480 normas ambientais e corte de verbas na manutenção dos diques e bombas antes das enchentes históricas de 2024.
  * 🟡 **-10 Pontos:** *Quebra de Promessa da Não-Reeleição e Oportunismo Eleitoral.* Renúncia em 2022 para tentar a Presidência e retorno ao governo do RS, quebrando compromisso solene de campanha.
  * 🟡 **-5 Pontos:** *Convivência com a Cúpula do PSDB Histórico.* Aliança com o espólio político de Aécio Neves.
* **Bonificações por Integridade:**
  * 🟢 **+10 Pontos:** *Ficha Limpa Criminal e Gestão Fiscal.* Ausência total de processos por corrupção e reformas administrativas aprovadas no estado.
* **Saldo Final:** `100 - 35 + 10 =` **75 Pontos**.

---

### ⚠️ 3º Lugar (Empatado): Simone Tebet (MDB) — **75 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🟡 **-15 Pontos:** *Traição do Discurso de Independência da Terceira Via.* Adesão imediata ao governo Lula no 2º turno de 2022 em troca do Ministério do Planejamento, desmobilizando a oposição ética ao PT.
  * 🟡 **-10 Pontos:** *Passivo Anti-Indígena no Senado.* Histórico de votações contrárias à demarcação de terras indígenas e defesa intransigente do Marco Temporal ruralista.
  * 🟡 **-10 Pontos:** *Submissão aos Caciques do MDB.* Convivência harmônica com Renan Calheiros e Jader Barbalho na base aliada.
* **Bonificações por Integridade:**
  * 🟢 **+10 Pontos:** *Ficha Limpa Criminal Absoluta.* Inexistência de inquéritos por desvio de verbas ou corrupção pessoal.
* **Saldo Final:** `100 - 35 + 10 =` **75 Pontos**.

---

### ⚠️ 3º Lugar (Empatado): Ratinho Júnior (PSD) — **75 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🟠 **-15 Pontos:** *Submissão e Dependência de Gilberto Kassab.* Vinculação umbilical ao projeto do PSD que joga no governo Lula em Brasília e nas concessões regionais.
  * 🟡 **-10 Pontos:** *Cartel do Novo Pedágio do Paraná.* Modelo de concessões rodoviárias com tarifas abusivas mantidas em prejuízo ao setor produtivo.
  * 🟡 **-10 Pontos:** *Aparelhamento Midiático da Família (Rede Massa/SBT).* Promiscuidade entre a máquina de comunicação pública do estado e os canais de TV do pai.
* **Bonificações por Integridade:**
  * 🟢 **+10 Pontos:** *Ficha Limpa Pessoal e Índices Econômicos do Paraná.* Ausência de processos de improbidade contra a sua pessoa física e atração de investimentos.
* **Saldo Final:** `100 - 35 + 10 =` **75 Pontos**.

---

### ⚠️ 6º Lugar (Empatado): Romeu Zema (Novo) — **70 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🔴 **-15 Pontos:** *Mega-Aumento Salarial Próprio de 298%.* Sancionou reajuste astronômico para o próprio contracheque e secretários enquanto congelava salários de professores e policiais sob pretexto de falência de MG.
  * 🟠 **-10 Pontos:** *Promiscuidade com Grandes Mineradoras.* Flexibilização de licenças ambientais e acordo de R$ 37 bilhões de Brumadinho sem participação efetiva das vítimas.
  * 🟡 **-10 Pontos:** *Discurso Preconceituoso e Separatista Contra o Nordeste.* Declarações afirmando que o Sul/Sudeste é a "vaquinha que produz leite" e que o Norte/Nordeste só "mama nas tetas da federação".
  * 🟡 **-10 Pontos:** *Fuga Coordenada de Debates ("Amarelada Solidária" - Relatório 41).* Esvaziamento tático de sabatinas e debates em linha com o PL para não expor a ausência de Jair Bolsonaro, comprometendo a autonomia do Partido Novo.
* **Bonificações por Integridade:**
  * 🟢 **+15 Pontos:** *Ficha Limpa Criminal e Não Uso do Fundo Partidário Bilionário.* Manutenção da legenda sem fundão público tradicional e equilíbrio fiscal do estado de Minas Gerais.
* **Saldo Final:** `100 - 45 + 15 =` **70 Pontos**.

---

### ⚠️ 6º Lugar (Empatado): Ciro Gomes (PDT) — **70 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🟡 **-15 Pontos:** *A Histórica Fuga para Paris em 2018.* Deserção política no 2º turno da eleição mais crítica do país para não apoiar a frente democrática, por ressentimento pessoal.
  * 🟡 **-15 Pontos:** *Coronelismo e Fratricídio Político no Ceará.* Disputa familiar bélica com o irmão Cid Gomes e Camilo Santana pelo controle de diretórios, terminando no esfacelamento do PDT.
  * 🟡 **-10 Pontos:** *Descontrole Retórico e Falas Agressivas/Machistas.* Histórico reiterado de ofensas públicas a mulheres, jornalistas e adversários.
* **Bonificações por Integridade:**
  * 🟢 **+10 Pontos:** *Ausência de Condenações por Corrupção Passiva.* Quarenta anos de vida pública sem envolvimento com o Mensalão, Petrolão ou malas de dinheiro.
* **Saldo Final:** `100 - 40 + 10 =` **70 Pontos**.

---

### 🚨 11º Lugar: Pablo Marçal (PRTB) — **20 Pontos**
* **Pontuação Inicial:** 100 Pontos.
* **Deduções por Crimes / Atos Amorais:**
  * 🔴 **-30 Pontos:** *Condenação na Justiça Federal por Furto Qualificado Cibernético (Operação Pegasus).* Ficha criminal real por participação em quadrilha de desvio de dinheiro de contas bancárias (prescrita pelo tempo de tramitação).
  * 🔴 **-25 Pontos:** *Falsificação Grosseira de Laudo Médico em Eleição (Crime Eleitoral).* Divulgação de prontuário forjado com assinatura de médico falecido para imputar crime a adversário a 48h da votação.
  * 🔴 **-20 Pontos:** *Vínculos Partidários com o PCC no PRTB.* Gravações e inquéritos policiais envolvendo o presidente de seu partido (Leonardo Avalanche) com a maior facção criminosa do país.
  * 🟠 **-15 Pontos:** *Megalomania e Colocação de Vidas em Risco.* Expedição sob tempestade ao Pico dos Marins (32 resgatados pelos bombeiros) e óbito de funcionário em corrida de rua improvisada.
* **Bonificações por Integridade:**
  * 🟢 **+10 Pontos:** *Capacidade de Mobilização Orgânica e Autofinanciamento Digital.* Campanha financiada sem uso de fundo eleitoral público bilionário.
* **Saldo Final:** `100 - 90 + 10 =` **20 Pontos**.

---

## 🔍 4. Quadro Comparativo e Matriz de Riscos de Cassação / Inelegibilidade

```
┌──────────────────────┬──────────────────────┬──────────────────────┬──────────────────────┐
│ CANDIDATO            │ MAIOR VULNERABILIDADE│ CONDENAÇÃO JUDICIAL? │ RISCO DE CASSAÇÃO    │
├──────────────────────┼──────────────────────┼──────────────────────┼──────────────────────┤
│ Ronaldo Caiado       │ Gilberto Kassab      │ Não                  │ Nulo                 │
│ Augusto Cury         │ Inexperiência        │ Não                  │ Nulo                 │
│ Eduardo Leite        │ Desmonte Ambiental   │ Não                  │ Baixo                │
│ Simone Tebet         │ Traição de Discurso  │ Não                  │ Nulo                 │
│ Ratinho Júnior       │ Kassab / Pedágios    │ Não                  │ Baixo                │
│ Romeu Zema           │ Aumento 298% / Fuga  │ Não                  │ Baixo                │
│ Ciro Gomes           │ Isolamento / Paris   │ Não                  │ Nulo                 │
│ Renan Santos         │ Refit/PCC & Trab.    │ Não                  │ Médio (Toffoli/STF)  │
│ Tarcísio de Freitas  │ Delação Credcesta    │ Não                  │ Médio (Inquérito PF) │
│ Lula                 │ Centrão / Petrobras  │ Anuladas no STF      │ Baixo (Blindagem)    │
│ Pablo Marçal         │ Laudo Falso / Pegasus│ Sim (Penal Federal)  │ Iminente / Altíssimo │
│ Flávio Bolsonaro     │ Rachadinhas / Master │ Trancadas no STJ/STF │ Alto (Novas perícias)│
└──────────────────────┴──────────────────────┴──────────────────────┴──────────────────────┘
```

---

## 📌 5. Conclusão da Auditoria do Observatório

1. **A Linha de Fratura Moral:** O sistema político brasileiro de 2026 encontra-se cindido entre os **candidatos capturados pelo consórcio financeiro do Banco Master / Centrão / PCC** (Pablo Marçal com 20 pts, Flávio Bolsonaro com 15 pts e Lula com 25 pts) e as **candidaturas com integridade preservada ou regular** (Caiado com 95 pts, Cury com 95 pts, Leite/Tebet/Ratinho com 75 pts, Zema/Ciro com 70 pts e Renan Santos recalibrado para 65 pts após revelação de seu vínculo com o Grupo Refit e passivo trabalhista de 90 processos).
2. **O Peso da Amoralidade Fisiológica:** Fatos como a fuga coordenada de debates ("amarelada solidária" de Zema em subserviência ao bolsonarismo), o mega-aumento de salário de Zema (298%), a tragédia climática de Eduardo Leite, o custeio de jatinhos particulares (Nikolas/Vorcaro) e o uso de doações intermediadas via parentes (Zettel) penalizam severamente a pontuação de figuras com forte apelo eleitoral, demonstrando que a popularidade digital não coincide com a lisura institucional exigida pelo **Art. 37 da Constituição Federal**.
