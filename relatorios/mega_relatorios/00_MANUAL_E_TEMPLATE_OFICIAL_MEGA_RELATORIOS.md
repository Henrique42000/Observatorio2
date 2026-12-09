# 📜 PROTOCOLO METODOLÓGICO & ESTRUTURA DO MEGA RELATÓRIO (MR)
**Observatório de Inteligência Política, Geopolítica & Prospectiva Histórica 2026**
**Classificação:** Diretriz de Governança e Arquitetura Analítica
**Versão:** 1.0 (Setembro/2026)

---

## 🎯 1. DEFINIÇÃO E PROPÓSITO DO MEGA RELATÓRIO

O **Mega Relatório (MR)** é a camada analítica mais avançada do Observatório. Diferentemente dos relatórios padrão (que operam auditando vídeos ou matérias jornalísticas individuais), o Mega Relatório é **estritamente temático, holístico e prospectivo**.

Ele funciona como um **Centro de Fusão de Inteligência (*Fusion Center*)**, integrando:
1. Múltiplos relatórios pré-existentes do Observatório como nós de uma rede causal;
2. Fontes documentais, legislativas, diplomáticas e históricas primárias;
3. Fontes secundárias e terciárias desdobradas em **efeito em cadeia (efeito dominó / cascata)**;
4. Mineração aprofundada da reação popular (comentários, réplicas, sentimentos e psicologia coletiva);
5. **Axioma da Memória Histórica e Prospectiva:** *"A história se repete quando esquecemos o passado. Resgatam-se precedentes históricos idênticos ou análogos para prever trajetórias de crise e antecipar consequências futuras baseadas no que já aconteceu."*

---

## 🏗️ 2. AS 8 DIMENSÕES OBRIGATÓRIAS DO MEGA RELATÓRIO

Todo Mega Relatório deve cobrir rigorosamente as seguintes oito seções estruturais:

### 1. EIXO TEMÁTICO E MATRIZ DE HIPÓTESES
- Delimitação clara do macro-problema (ex: colapso de soberania energética, ascensão de extremismos, quebra do pacto federativo, colapso de confiança judicial).
- Pergunta norteadora e tese central de inteligência.

### 2. GRAFO DE FONTES EM CADEIA (*CHAIN OF CUSTODY & EVIDENCE GRAPH*)
- **Fontes Internas:** Mapeamento de quais relatórios do Observatório alimentam a análise (ex: R106, R108, R109, R110).
- **Fontes Externas e Primárias:** Tratados, laudos, dados demoscópicos, registros judiciais e arquivos históricos.
- **Fontes em Efeito Cascata:** O efeito de segundo e terceiro nível (como uma decisão de política externa gera sanção, que gera inflação energética, que gera desindustrialização, que gera revolta tributária, que gera voto de protesto em extremistas).

### 3. FUSÃO DE INTELIGÊNCIA & DIAGNÓSTICO ESTRUTURAL
- Análise factual aprofundada integrando dados econômicos, políticos, sociológicos e jurídicos.
- Desmistificação de narrativas superficiais de propaganda e identificação dos motores reais da crise.

### 4. AUDITORIA DA VOZ PÚBLICA, PSICOLOGIA DAS MASSAS & GUERRA RETÓRICA
- Análise de comentários do público, réplicas e contra-argumentos de diferentes ecossistemas digitais.
- Identificação de linhas de tensão psicológica: o ressentimento, a percepção de injustiça fiscal, o medo existencial, a busca por bodes expiatórios e a perda de confiança nas instituições.

### 5. O ESPELHO HISTÓRICO: PRECEDENTES & PARALELOS FORENSES
- **Resgate Documental do Passado:** Seleção de momentos históricos com características estruturais homólogas (ex: República de Weimar de 1928-1933; colapso do Império Romano do Ocidente; República Velha de 1930; Crise de Suez de 1956).
- **Tabela de Correspondências Estruturais:** Confronto sistemático entre o que ocorreu no passado e o que ocorre no presente (variáveis econômicas, institucionais, retóricas e sociais).
- **A Lição do que Deu Errado:** O que foi tentado pelas lideranças do passado para conter a crise e por que falhou catastróficamente.

### 6. CADEIA DE CONSEQUÊNCIAS & IMPACTOS DE SEGUNDA E TERCEIRA ORDEM
- O que acontece se a trajetória atual for mantida sem correção de rumo.
- Impactos setoriais: economia real, estabilidade civil, integridade do Judiciário, relações internacionais e segurança pública.

### 7. MATRIZ PROSPECTIVA: CENÁRIOS FUTUROS BASEADOS NO PASSADO
- **Cenário Tendencial (Inercial):** O que ocorre se a dinâmica atual prosseguir em linha reta.
- **Cenário de Ruptura / Agravamento:** Acontecimentos de cisne negro ou escaladas precipitadas por erros das elites.
- **Cenário de Contenção / Reformulação:** Condições estritas necessárias para que uma catástrofe histórica semelhante seja evitada.

### 8. RECOMENDAÇÕES DE ALERTA ANTECIPADO (*EARLY WARNING SIGNALS*)
- Indicadores objetivos para monitorar a transição entre os cenários previstos.

---

## 📐 3. NOMENCLATURA, ARMAZENAMENTO & ARQUITETURA EM 3 VOLUMES

- **Diretório Canônico Obrigatório:** `relatorios/mega_relatorios/`
- **Formato A — Arquivo Único Monolítico:**  
  `MR[Número]_[tema_resumido_com_precedente_historico].md`  
  *(Exemplo: `MR01_mega_relatorio_ascensao_afd_alemanha_espelho_weimar_crise_energetica_efeito_cascata.md`)*
- **Formato B — Dossiê Tríptico em Subpasta Dedicada (Maratonas e Grandes Bases):**  
  `MR[Número]_[tema_resumido]/`  
  * `README.md` (Painel executivo, links de navegação `file:///` e tabela de hashes SHA-256)
  * `01_RELATORIO_CENTRAL.md` (Síntese Executiva, dinamica cênica, tríade do discurso e prognóstico nos três horizontes)
  * `02_VERIFICACAO_FALAS_E_DADOS.md` (Cronologia segundo a segundo, matriz Admiralty 3V, fundamentação jurídica e contraditório)
  * `03_ANALISE_PUBLICO_E_CHAT.md` (Comentários VOD, telemetria de Live Chat, e Protocolo Forense em 7 Camadas do Motor V2)
- **Salvaguardas Mandatórias Tier S:**  
  1. Uso exclusivo de **Tabelas Markdown Nativas Formatadas** (`| ... |`); proibição de blocos monoespaçados box-drawing (`┌─┐`) e de diagramas Mermaid no chat;
  2. Validação pré-voo com nota máxima (100/100 pts) via `scripts/validar_relatorio.py`;
  3. Codificação UTF-8 estrita sem BOM.

