# 💸 Dossiê Consolidado: Diagrama do Fluxo Global de Capitais — O Caso Banco Master, a Operação Make Up e a Rede Dark Horse (2026)

---

## 🏛️ Metadados Oficiais & Código Admiralty de Inteligência

| Parâmetro Técnico | Especificação Documental |
| :--- | :--- |
| **Identificador do Dossiê** | `DOSSIE-FLUXO-FINANCEIRO-GLOBAL-MASTER-DARK-HORSE-2026` |
| **Operações Judiciais Mapeadas** | • *Operação Compliance Zero* (STF / André Mendonça — Banco Master)<br/>• *Operação Make Up* (STF / Flávio Dino — Emendas & Dark Horse)<br/>• Delação Homologada de Antônio Carlos Freixo Jr. ("Mineiro") |
| **Autoridades Relatoras** | Ministro André Mendonça (STF) e Ministro Flávio Dino (STF) |
| **Volume Total Rastreado** | Mais de **R$ 2,68 Bilhões** em ativos públicos, emendas, contratos e movimentações offshore |
| **Classificação Admiralty** | **A1** (Fonte: *Completamente Autêntica / Decisões do STF de Flávio Dino e André Mendonça, Laudos da CGU e Rastreamentos do COAF*; Informação: *Fato Provado nos Autos / Quebras de Sigilo Bancário e Registros de Câmbio*) |
| **Natureza Metodológica** | Rastreamento Financeiro Forense (*Follow the Money*), Engenharia Reversa de Lavagem de Capitais (*Smurfing* & Triangulação Clandestina), Direito Financeiro e Constitucional |

---

## 🧭 1. Resumo Estrutural das 4 Rotas do Dinheiro

A integração das apurações do **Escândalo Banco Master** com a **Operação Make Up** (deflagrada pela Polícia Federal em 10 de setembro de 2026) demonstra que o financiamento da cinebiografia *Dark Horse* e a sustentação do ecossistema de poder em Brasília operavam mediante **quatro grandes circuitos financeiros articulados**:

1. **Circuito I: A Pilhagem das Previdências Públicas (R$ 2,4 Bilhões):**  
   Alocação fraudulenta de reservas previdenciárias de servidores públicos no Banco Master — destacando-se **R$ 2 Bilhões do RioPrevidência** (governo Cláudio Castro/PL) e **R$ 400 Milhões do Amapá Previdência** (indicado de Davi Alcolumbre) —, cujo capital circulou para sustentar as fraudes de Daniel Vorcaro e lesar mais de 1,6 milhão de correntistas e investidores acima do teto de R$ 250 mil do FGC.
2. **Circuito II: A Rota Internacional Texas / Delaware (US$ 12 Milhões a US$ 25 Milhões):**  
   Remessa ilegal de divisas operacionalizada pelo doleiro Antônio Carlos Freixo Júnior ("Mineiro") para o fundo offshore **Ravengate** (Texas, EUA), gerido pelo sócio do escritório de Eduardo Bolsonaro, custeando despesas no exterior, lobby político internacional e a produção cinematográfica negociada por Flávio Bolsonaro.
3. **Circuito III: A Triangulação de Emendas e Contratos de Karina Gama (R$ 131 Milhões):**  
   Captação de **R$ 2 Milhões em emendas individuais de Mário Frias** (projetos fantasmas em Piraçununga/SP atestados pela CGU), **R$ 2,6 Milhões em emendas PIX do PL**, **R$ 108 Milhões de contrato de Wi-Fi da Prefeitura de SP** (Ricardo Nunes) e **R$ 5 Milhões do DF** (Ibaneis Rocha). O dinheiro transitava pelo Instituto Conhecer Brasil (ICB) e empresas de Eric Dias (Dinâmica Editora / NTT Brasil) até desaguar na **GoUp Entertainment** (que movimentou R$ 19 milhões em apenas 30 dias durante as filmagens).
4. **Circuito IV: A Blindagem e os Honorários da Família Moraes (R$ 80,2 Milhões):**  
   Transferência de **R$ 80,2 Milhões** da conta do Banco Master para a sociedade *Barci de Moraes* (Viviane Barci de Moraes e filhos), sob o manto de contrato de prestação de serviços de R$ 131 Milhões (R$ 3,67 milhões mensais), coincidindo com pedidos de blindagem institucional e consultas de fuga dirigidas ao ministro Alexandre de Moraes via mensagens autodestrutivas no WhatsApp.

---

## 📊 2. Diagrama Mestre do Fluxo Financeiro (Mermaid Flowchart)

```mermaid
flowchart TD
    %% ESTILOS VISUAIS
    classDef publico fill:#1e3a8a,stroke:#3b82f6,stroke-width:2px,color:#ffffff;
    classDef banco fill:#b45309,stroke:#f59e0b,stroke-width:2px,color:#ffffff;
    classDef ong fill:#065f46,stroke:#10b981,stroke-width:2px,color:#ffffff;
    classDef exterior fill:#581c87,stroke:#a855f7,stroke-width:2px,color:#ffffff;
    classDef politico fill:#831843,stroke:#ec4899,stroke-width:2px,color:#ffffff;
    classDef luxo fill:#374151,stroke:#9ca3af,stroke-width:2px,color:#ffffff;

    %% 1. FONTES PÚBLICAS & ENTRADA DE RECURSOS
    subgraph ORIGEM["🏛️ 1. ORIGEM DOS RECURSOS (PÚBLICOS & PREVIDÊNCIA)"]
        RPPS_RJ["🏛️ RioPrevidência (Gov. Cláudio Castro - PL)<br/><b>R$ 2.000.000.000,00</b>"]:::publico
        RPPS_AP["🏛️ Amapá Previdência (Indicação Davi Alcolumbre)<br/><b>R$ 400.000.000,00</b>"]:::publico
        PMSP_WIFI["🏙️ Prefeitura de SP (Ricardo Nunes - MDB)<br/>Contrato Wi-Fi sem Concorrência: <b>R$ 108.000.000,00</b>"]:::publico
        GDF_CONV["🏛️ Governo do DF (Ibaneis Rocha - MDB)<br/>Convênio ICB: <b>R$ 5.000.000,00</b>"]:::publico
        EMENDAS_FRIAS["📜 Emendas Mário Frias (PL-SP)<br/>Projetos 'Jovem Empreendedor' & 'Lutando pela Vida':<br/><b>R$ 2.000.000,00</b> (Fantasmas / CGU)"]:::publico
        EMENDAS_PL["📜 Emendas PIX do PL (Bancada Federal)<br/>Repasses Diretos: <b>R$ 2.600.000,00</b>"]:::publico
        EMENDAS_FED["📜 Emendas Fora de Vínculo Federativo<br/>Marcos Pollon (MS - R$ 1M) & Bia Kicis (DF - R$ 150k)<br/>Projeto 'Heróis Nacionais' em SP"]:::publico
        POVO_FGC["👥 1,6 Milhão de Investidores / Correntistas<br/>Perdas acima do teto de R$ 250k do FGC"]:::publico
    end

    %% 2. OPERADORES CENTRAIS & BANCO MASTER
    subgraph OPERADORES["🏦 2. HUBS DE OPERAÇÃO, CÂMBIO & INTERPOSTAS PESSOAS"]
        MASTER["🏦 BANCO MASTER<br/><b>Daniel Vorcaro</b> (Controlador)<br/>Gestão de Caixa & Fraude Bilionária"]:::banco
        DOLEIRO["💼 Antônio Carlos Freixo Jr. ('Mineiro')<br/>Doleiro Operador de Câmbio Paralelo<br/>(Delação Homologada por Mendonça)"]:::banco
        ZETTEL["⛪ Pastor Fabiano Zettel (Cunhado de Vorcaro)<br/>Maior Doador PF de Bolsonaro & Tarcísio (2022)"]:::banco
        ICB["🏢 Instituto Conhecer Brasil (ICB)<br/>& Academia Nacional de Cultura<br/><b>Karina Ferreira da Gama</b>"]:::ong
        ERIC_DIAS["🔄 Empresas do Grupo Eric Dias:<br/>Dinâmica Editora (~R$ 700k) & Instituto Super Poder"]:::ong
        NTT_BRASIL["🚚 NTT Brasil (Eric Dias)<br/>Veículo de Repasse Final"]:::ong
    end

    %% 3. ENTIDADE PRODUTORA & NÚCLEO EXECUTIVO
    subgraph PRODUTORA["🎬 3. CAIXA DA PRODUÇÃO CINEMATOGRÁFICA"]
        GOUP["🎥 GoUp Entertainment Ltda.<br/>(Karina Ferreira da Gama)<br/><b>Movimentou R$ 19 Milhões em 30 Dias</b><br/>(Novembro a Dezembro de 2025)"]:::ong
        FRIAS_DIRETO["👤 Mário Frias (Aporte Pessoal Direto)<br/><b>R$ 645.000,00</b>"]:::politico
    end

    %% 4. DESTINOS & BENEFICIÁRIOS DOS RECURSOS
    subgraph DESTINOS["🎯 4. DESTINATÁRIOS, BLINDAGEM & APLICAÇÕES FINAIS"]
        BARCI_MORAES["⚖️ Barci de Moraes Sociedade de Advogados<br/>(Viviane Barci de Moraes e Filhos)<br/>Contrato: R$ 131 Mi | <b>R$ 80.200.000,00 Recebidos</b>"]:::politico
        
        RAVENGATE["🇺🇸 Fundo Ravengate (Texas, EUA)<br/>Gerido por Sócio de Eduardo Bolsonaro<br/><b>US$ 12.000.000,00 a US$ 25.000.000,00</b><br/>(Custeio no Exterior & Lobby Internacional)"]:::exterior
        
        HOTEL_UNIQUE["🏨 Hotel Unique (São Paulo)<br/>Diárias de Luxo (Jim Caviezel & Equipe):<br/><b>R$ 906.000,00</b>"]:::luxo
        
        FOODFIX["🍽️ Foodfix Alimentação Ltda.<br/>Serviços de Catering Suntuoso:<br/><b>R$ 653.000,00</b>"]:::luxo
        
        LFP_LAW["👨‍⚖️ LFP Consulting (Advogado de Mário Frias)<br/>Honorários da Defesa Pessoal:<br/><b>R$ 450.000,00</b>"]:::luxo
        
        AUDIOVISUAL["🎞️ Produtoras Técnicas Terceirizadas<br/>JD Silva Produções & Mazal"]:::luxo
        
        MIMOS_POLITICOS["✈️ Jatinhos Executivos & Mimos<br/>Voos de Nikolas Ferreira e Líderes do PL<br/>Caixas de Whisky Macallan & Charutos"]:::politico
    end

    %% CONEXÕES DE FLUXO (FOLLOW THE MONEY)
    %% Conexões do Circuito Previdenciário para o Master
    RPPS_RJ -- "Aportes em Fundos do Master" --> MASTER
    RPPS_AP -- "Aportes Previdenciários" --> MASTER
    POVO_FGC -- "Depósitos e CDBs Fraudados" --> MASTER

    %% Conexões do Master para Blindagem Judiciária
    MASTER -- "Honorários Mensais (R$ 3,67 Mi/mês)" --> BARCI_MORAES

    %% Conexões do Master para a Rota Internacional (Doleiro)
    MASTER -- "Remessas Ilegais de Divisas" --> DOLEIRO
    DOLEIRO -- "Contratos de Câmbio / Delaware & Texas" --> RAVENGATE

    %% Conexões de Emendas e Contratos para o Instituto Conhecer Brasil
    EMENDAS_FRIAS -- "Emendas Impositivas (Piraçununga)" --> ICB
    EMENDAS_PL -- "Emendas PIX Federais" --> ICB
    EMENDAS_FED -- "Termo de Fomento 'Heróis Nacionais'" --> ICB
    PMSP_WIFI -- "Contrato 108 Mi (Wi-Fi Periférico)" --> ICB
    GDF_CONV -- "Convênio 5 Mi (Cultura/DF)" --> ICB

    %% A Ciranda Interna de Karina Gama e Eric Dias
    ICB -- "Subcontratações Fraudulentas (~R$ 700k)" --> ERIC_DIAS
    ERIC_DIAS -- "Transferência entre Contas Irmãs" --> NTT_BRASIL
    NTT_BRASIL -- "Aporte Triangulado: R$ 750.000,00" --> GOUP
    ICB -- "Pagamento de Advocacia Pessoal" --> LFP_LAW

    %% Abastecimento da GoUp Entertainment
    FRIAS_DIRETO -- "Aporte de Capital Próprio" --> GOUP
    RAVENGATE -.-> |"Custeio de Atores & Roteiro Americano"| GOUP
    ZETTEL -.-> |"Articulação de Doações & Proteção Política"| MASTER

    %% Gastos da GoUp no Filme Dark Horse
    GOUP -- "Hospedagem de Alto Padrão" --> HOTEL_UNIQUE
    GOUP -- "Alimentação de Elenco" --> FOODFIX
    GOUP -- "Serviços Técnicos Audiovisuais" --> AUDIOVISUAL
    MASTER -- "Disponibilização de Aeronaves & Luxo" --> MIMOS_POLITICOS

    %% Link de Retorno: O Produto Final
    GOUP ==> FILME["🎬 FILME 'DARK HORSE'<br/>(Cinebiografia de Jair Bolsonaro)<br/>Roteiro & Produção: Mário Frias | Ator: Jim Caviezel"]
```

---

## 📑 3. Matriz Analítica do Rastreamento Financeiro

| Fluxo / Circuito | Entidade de Origem | Operador / Intermediário | Destinatário Final | Valor Rastreado | Status Probatório |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **Pilhagem Previdenciária** | *RioPrevidência* (RJ) e *AmapáPrevi* (AP) | Daniel Vorcaro / Banco Master | Caixa Central do Banco Master | **R$ 2.400.000.000,00** | 🟢 **Fato Provado nos Autos** |
| **Honorários Advocatícios** | Banco Master (Daniel Vorcaro) | Transferências Bancárias Diretas | *Barci de Moraes Sociedade de Advogados* | **R$ 80.200.000,00** (de R$ 131 Mi) | 🟢 **Fato Provado nos Autos** |
| **Remessa Offshore (EUA)** | Banco Master / Daniel Vorcaro | Doleiro Antônio Carlos Freixo Jr. ("Mineiro") | Fundo *Ravengate* (Texas/Delaware) | **US$ 12.000.000,00** (~R$ 69 Mi) | 🟢 **Delação Homologada** |
| **Contrato Wi-Fi Municipal** | Prefeitura de São Paulo (Ricardo Nunes) | Chamamento Público sem Concorrentes | *Instituto Conhecer Brasil (ICB)* | **R$ 108.000.000,00** | 🟢 **Documento Oficial PMSP** |
| **Emendas de Piraçununga** | Orçamento Federal (Mário Frias) | ICB $\rightarrow$ Dinâmica Editora $\rightarrow$ NTT Brasil | *GoUp Entertainment Ltda.* | **R$ 2.000.000,00** (R$ 750k na GoUp) | 🟢 **Laudo Pericial CGU / PF** |
| **Pico de Filmagem GoUp** | Múltiplos Remetentes Triangulados | Karina Ferreira da Gama | Hotel Unique, Foodfix e LFP Consulting | **R$ 19.000.000,00** (em 30 dias) | 🟢 **Quebra de Sigilo COAF** |
| **Hospedagem Jim Caviezel** | GoUp Entertainment | Cartões e Transferências Corporativas | *Hotel Unique* (São Paulo/SP) | **R$ 906.000,00** | 🟢 **Nota Fiscal nos Autos** |
| **Alimentação da Produção** | GoUp Entertainment | Pagamentos a Fornecedores | *Foodfix Alimentação Ltda.* | **R$ 653.000,00** | 🟢 **Nota Fiscal nos Autos** |
| **Advocacia Pessoal Frias** | Instituto Conhecer Brasil (ICB) | Subcontratação Jurídica Clandestina | *LFP Consulting* (Banca de Mário Frias) | **R$ 450.000,00** | 🟢 **Extrato Bancário na PF** |
| **Aporte Pessoal de Frias** | Conta Corrente Pessoal de Mário Frias | TED Direta | *GoUp Entertainment Ltda.* | **R$ 645.000,00** | 🟢 **Quebra de Sigilo Fiscal** |

---

## ⚖️ 4. Conexões Jurídicas & Tipificações Penais da Teia

```
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│ QUADRO DEMONSTRATIVO DAS CONDUTAS TÍPICAS IDENTIFICADAS                                  │
├──────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. Smurfing & Dissimulação Clandestina (Lei nº 9.613/1998, Art. 1º):                     │
│    Fracionamento do repasse de emendas públicas entre ICB, Dinâmica Editora e NTT Brasil │
│    antes de ingressar na GoUp Entertainment para custear hotelaria de atores de cinema. │
│                                                                                          │
│ 2. Peculato-Desvio (Código Penal, Art. 312):                                            │
│    Desvio de verbas parlamentares carimbadas para inclusão social de jovens para bancar  │
│    cinebiografia partidária e honorários da banca advocatícia do próprio parlamentar.   │
│                                                                                          │
│ 3. Evasão de Divisas & Lavagem Transnacional (Lei nº 7.492/1986, Art. 22):              │
│    Envio de mais de US$ 12 milhões ao Fundo Ravengate no Texas via doleiro não autorizado│
│    pelo Banco Central, sob coordenação da cúpula do Banco Master.                        │
│                                                                                          │
│ 4. Advocacia Administrativa & Corrupção Passiva (CP, Arts. 321 e 317):                  │
│    Pagamento continuado de R$ 3,67 milhões mensais a escritório de parente de magistrado │
│    em troca de blindagem procedimental perante órgãos de fiscalização e controle.        │
└──────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 🎯 5. Síntese de Inteligência para o Observatório

O diagrama financeiro consolida de forma definitiva que o caso *Dark Horse* não é um escândalo isolado de prestação de contas culturais, mas o **subproduto audiovisual de uma megaestrutura de captura de recursos públicos**. O mesmo banqueiro que fraudou previdências estaduais abasteceu o fundo norte-americano que mantinha conexões com a família Bolsonaro, enquanto parlamentares do PL irrigavam as empresas de fachada da produtora Karina Gama com emendas públicas e contratos municipais para fechar a conta da superprodução.
