# 🏛️ REGRAS E DIRETRIZES PERMANENTES DO OBSERVATÓRIO 2026 (AGENTS.md)

Este documento define as diretrizes comportamentais, metodológicas e técnicas mandatórias para qualquer agente ou IA operando no ecossistema do Observatório.

---

## 🔬 1. REGRA PÉTREA: PROTOCOLO FORENSE AVANÇADO DE COMENTÁRIOS EM MASSA
> **Determinação do Usuário:** *"esse tipo de analise deve ter em todo relatorio, ou pelo menos nos que é pertinente e possivel ter"*

Em **todos os relatórios de inteligência onde houver base de comentários ou chat ao vivo disponível** (especialmente vídeos de alto atrito político, sabatinas, debates, exposições e crises de narrativa), o analista DEVE obrigatoriamente aplicar o **Protocolo Forense em 7 Camadas** fundamentado em:

1. **Telemetria e Detecção de Rajadas (Burst Detection com Z-score):** Mapear distribuição temporal em janelas de 1 minuto; detectar picos anômalos com $Z > 3{,}0$ para localizar momentos de atrito coordenado;
2. **Entropia de Shannon Multinível ($H_{char}$ + $H_{palavra}$) e Herdan's C:** Calcular entropia em dois níveis (caractere + palavra) e Herdan's C (TTR escalonado) para segregar mensagens sintéticas/robôs ($H_{char} < 2{,}2$) de discurso humano orgânico ($H_{char} > 3{,}2$);
3. **Near-Duplicates via MinHash (128 permutações) + LSH:** Detectar frases quase-idênticas em escala $O(n)$ com limiar de Jaccard $J \ge 0{,}75$, identificando scripts de gabinete e copy-paste coordenado;
4. **Profiling de Autores (Spammers, Single-Topic, Atores Cross-Video):** Identificar perfis suspeitos por volume de envio, monotopia léxica (single-topic ratio > 70%) e baixa diversidade de tokens;
5. **Rede de Coordenação (Grafo Bipartido Autor ↔ Frase):** Construir grafo de co-participação em scripts coordenados para detectar comunidades de astroturfing e atores que atuam em múltiplos scripts simultaneamente;
6. **Mapeamento de TTPs pelo Framework DISARM (MITRE IO) — Inferência Dinâmica:** Categorizar táticas de guerra de informação com base nos dados observados (não hardcoded): `T0015` Astroturfing, `T0016` Flooding/Narrative Drowning, `T0019` Influence Bots, `T0020` Gaslighting, `T0038` Segunda Tela, `T0042` Weaponized Moderation;
7. **Matriz ACH Automática (CIA/Heuer):** Gerar evidências automaticamente dos dados e estruturar matriz de hipóteses concorrentes ($H_1$ Orgânica vs. $H_2$ Militância vs. $H_3$ Coordenada/CIB) com score quantitativo de inconsistências.

> 🛠️ **Ferramental Operacional Integrado (Motor V2):**  
> Utilize o motor unificado [`scripts/motor_forense_v2.py`](file:///c:/Users/Henrique/Documents/Observatório/scripts/motor_forense_v2.py) e o aquisitor robusto [`scripts/aquisitor_v2.py`](file:///c:/Users/Henrique/Documents/Observatório/scripts/aquisitor_v2.py).  
> Comando padrão: `python scripts/motor_forense_v2.py --video <VIDEO_ID>`  
> Comando com coleta: `python scripts/aquisitor_v2.py <URL> --analisar`  
> O motor gera automaticamente JSON de dados em `dados/forense/forense_<ID>.json` e relatório Markdown em `relatorios/FORENSE_<ID>.md`.  
> Complemento obrigatório: [`scripts/auditar_publico.py`](file:///c:/Users/Henrique/Documents/Observatório/scripts/auditar_publico.py) — `python scripts/auditar_publico.py <VIDEO_ID>` gera `dados/auditoria_publico_<ID>.json` com curtidas (Gini), threads, sentimento, atores citados, segunda tela e catálogo de comentários. **Sem esse JSON o Volume 03 não publica a §11.**

---

## 🚫 2. RESTRIÇÃO VISUAL MANDATÓRIA: TABELAS MARKDOWN NATIVAS (PROIBIDO BLOCO MERMAID E BLOCOS DE TEXTO/BOX-DRAWING)
* **É expressamente PROIBIDO gerar blocos de código Mermaid (` ```mermaid `) no chat com o usuário.**
* **PROIBIÇÃO DE BLOCOS DE TEXTO/CÓDIGO SIMULANDO TABELAS:** Nunca use blocos de código monoespaçados (` ``` `) com caracteres de Box-Drawing (`┌───┐`) para tentar desenhar tabelas como texto puro. Isso regride a visualização no Markdown Preview Enhanced (MPE) para caixas de texto primitivas e desconfiguradas.
* **Padrão Visual Mandatório:** Utilizar exclusivamente **TABELAS MARKDOWN NATIVAS FORMATADAS** (`| Coluna 1 | Coluna 2 |` com divisórias `| :--- | :--- |`), que renderizam com layout moderno, responsivo, tipografia limpa, bordas estilizadas e suporte a links, negrito e tags coloridas.
* Diagramas Mermaid são permitidos única e exclusivamente dentro de relatórios salvos em arquivos `.md` caso necessário, mas nunca no diálogo direto com o usuário.

---

## 🔗 3. FORMATAÇÃO ESTRITA DE LINKS LOCAIS
* Todos os links para arquivos do repositório devem obrigatoriamente utilizar o formato markdown clicável com esquema `file:///`:
  * Formato correto: `[Nome do Arquivo](file:///c:/Users/Henrique/Documents/Observatório/relatorios/...)`
  * Nunca usar caminhos relativos soltos sem formatação markdown.

---

## 💻 4. POLÍTICA DE INFRAESTRUTURA: 100% LOCAL E GRATUITA
* **NÃO usar Google Cloud, BigQuery, AWS, APIs pagas ou serviços em nuvem.**
* Toda a computação, banco de dados (SQLite/JSON/JSONL) e inteligência devem rodar estritamente na máquina local do usuário.

---

## 📑 5. ESTRUTURA MANDATÓRIA DE RELATÓRIOS & DIRETRIZ ANTI-ALUCINAÇÃO
> **Norma Permanente:** Consulte e siga estritamente o manual [`METODOLOGIA_RELATORIOS_OBSERVATORIO.md`](file:///c:/Users/Henrique/Documents/Observatório/METODOLOGIA_RELATORIOS_OBSERVATORIO.md).

* Todo relatório oficial do Observatório DEVE obrigatoriamente operar com **duas asas inseparáveis**:
  1. **Asa A (Qualitativa / Discursiva):** Análise aprofundada de **tudo o que foi falado no vídeo**, cronologia por blocos, timestamps exatos, citações literais (*verbatim*), identificação nominal completa de atores e documentos probatórios exibidos;
  2. **Asa B (Quantitativa / Forense):** Aplicação do Protocolo Forense em 7 Camadas sobre a base de comentários e chat ao vivo minerada (Motor V2).
* **Proibição de Amputação e Compressão:** É expressamente PROIBIDO gerar apenas a Asa B (métricas isoladas de comentários) sem dissecar o conteúdo falado da transmissão, assim como é proibido gerar resumos vagos sem ancoragem em transcrição e metadados reais.
* **PROIBIÇÃO DE TETO DE TAMANHO:** **NÃO EXISTE LIMITE MÁXIMO DE TAMANHO.** Qualquer tentativa de comprimir seções para economizar espaço é proibida. O relatório deve se expandir livremente pelo tamanho que for necessário (50 KB, 80 KB, 120 KB, 200 KB+) para cobrir cada detalhe fático com exaustividade absoluta.

---

## 🛡️ 6. AS 7 REGRAS ESTRATÉGICAS DE RIGOR MÁXIMO (TIER S MANDATÓRIO)
1. **Cadeia de Custódia & Hashes SHA-256:** Registrar no cabeçalho o hash SHA-256 de todas as fontes primárias (`.json`, `.txt`, `.wav`);
2. **Tríade da Análise de Discurso:** Analisar obrigatoriamente: (a) O Dito, (b) O Oculto/Tabu (perguntas dribladas), e (c) A Semiótica e Linguagem Corporal;
3. **Triangulação Probatória Mínima (3V):** Exigir 3 vértices (Testemunhal + Documental/Autos + Contexto Histórico) para carimbar `🟢 [FATO PROVADO NOS AUTOS]`;
4. **Sincronização Cruzada Fala ↔ Chat:** Mapear o segundo exato do vídeo em que a fala disparou o pico de Z-score ($Z > 3{,}0$) no chat;
5. **Confronto Histórico com Dossiês de Personas:** Confrontar declarações com os dossiês biográficos de personas (`relatorios/personas/`);
6. **Prognóstico em Três Horizontes:** Dividir o desfecho em D+7 (Curto Prazo), D+30 (Médio Prazo) e Pleito 2026 (Estratégico);
7. **Validação Pré-Voo Automatizada:** Todo relatório deve passar no linter local com nota Tier S (≥ 90 pts):  
   `python scripts/validar_relatorio.py relatorios/...`.

---

## 📁 7. ARQUITETURA MANDATÓRIA DE DOSSIÊ TRÍPTICO EM PASTA DEDICADA
> **Determinação do Usuário:** *"quero que crie e separe 1 pasta para cada relatorio, devido ao enfraquecimento da qualidade do relatorio devido a adição de novas seções, quero que separe o relatorio em 3 , relatorio central, relatorio de verificação de dados afirmaçoes falas, e relatorio de analise de publico comentarios, permanentes live chat"*

Para erradicar definitivamente o efeito sanfona (onde a adição contínua de novas seções forçava resumos rasos para caber num único arquivo), **cada grande evento analisado DEVE ser alocado em uma pasta própria contendo 3 relatórios especializados independentes e complementares**:

1. **`01_RELATORIO_CENTRAL.md`:** Síntese Executiva, Contexto Político-Institucional, Auditoria de Presença em Estúdio & Dinâmica Cênica (Anti-Alucinação), Tríade do Discurso e Prognóstico Estratégico nos Três Horizontes (D+7, D+30, Pleito 2026);
2. **`02_VERIFICACAO_FALAS_E_DADOS.md`:** Cronologia Pericial Completa do Vídeo, Transcrições Literais Extensivas (*verbatim*) segundo a segundo, Decisões Judiciais e Inquéritos, Matriz Probatória Admiralty System com Triangulação 3V, Fundamentação Jurídica Constitucional/Penal/Eleitoral e Contraditório dos Citados;
3. **`03_ANALISE_PUBLICO_E_CHAT.md`:** Mineração Integral do Live Chat com Burst Detection (Z-Score > 3,0 sincronizado segundo a segundo com a fala), Catálogo Estruturado de Superchats Monetizados, Mineração de Comentários Permanentes, e Protocolo Forense em 7 Camadas (Motor V2: Shannon, Herdan's C, MinHash/LSH, Profiling, DISARM e Matriz ACH da CIA);
4. **`README.md`:** Guia de navegação rápida com links diretos clicáveis (`file:///`) para os 3 volumes e para os arquivos brutos da cadeia de custódia.
---

## 📢 8. REGRA PÉTREA: O RELATÓRIO DE PÚBLICO DEVE PUBLICAR OS COMENTÁRIOS
> **Determinação do Usuário:** *"salvar comentarios e relatorios e publico mostra os comentarios e melhorar analise"*

Todo **Volume 03 (`03_ANALISE_PUBLICO_E_CHAT.md`)** DEVE terminar com a **§11 — Publicação de Comentários**, gerada automaticamente pelo motor a partir de `dados/auditoria_publico_<ID>.json`.

| Regra | Exigência |
| :--- | :--- |
| **R1 — Base consultável** | Publicar no mínimo 25 comentários com autor, curtidas e texto literal (top por curtidas, faixa mediana, sem curtida e críticos ao canal) |
| **R2 — Métricas reprodutíveis** | Gini, concentração top-5/top-10, % sem curtida, raízes vs. respostas (por `parent_id`, nunca por `is_reply`) |
| **R3 — Segunda tela** | Listar os minutos citados pela audiência e o decil do vídeo em que se concentram |
| **R4 — Reação afetiva ≠ bot** | Emoji, `<3` e risadas são `reacao_afetiva`; só há acusação de automação com conteúdo linguístico e $H_{char} < 2{,}2$ |
| **R5 — Contraditório interno** | Publicar as críticas dirigidas ao próprio canal (exige alvo + verbo crítico na mesma frase) |
| **R6 — Cadeia de custódia** | Hashear no Volume 03: `comments_<ID>.json`, `auditoria_publico_<ID>.json` e `live_chat_<ID>_stream.jsonl` (declarando quando não existe) |
| **R7 — Verificação** | O linter roda **C17**; sem a §11 (ou com menos de 10 comentários publicados) o volume não é homologado |

> **Justificativa metodológica:** um relatório que afirma "a audiência reagiu tecnicamente" sem publicar os comentários técnicos é inauditável. Publicar a base é o que converte a Asa B de opinião em prova consultável.

---

## ⚡ 9. WORKFLOW CANONICO DE GERAÇÃO DE DOSSIÊ (MOTOR UNIVERSAL — OTIMIZADO)
> **Determinação do Usuário:** *"Amplie o projeto para usar melhor a IA e gastar menos tokens no IDE"*

Para eliminar o desperdício de tokens gerado pela escrita inline de 300+ linhas de conteúdo por dossiê, **o fluxo oficial passou a ser o seguinte**:

### Pipeline em 5 Passos

| Passo | Comando | Responsável | Tokens Consumidos |
| :---: | :--- | :--- | :---: |
| **1. Aquisição** | `python scripts/aquisitor_v2.py <URL> --analisar` | Motor automático | ~0 (leitura de dados) |
| **2. Forense + Público** | `python scripts/motor_forense_v2.py --video <VIDEO_ID>` e `python scripts/auditar_publico.py <VIDEO_ID>` | Motor automático | ~0 |
| **3. Esqueleto Automático** | `python scripts/motor_dossie_universal.py <VIDEO_ID> <NUM>` | Motor automático | ~0 |
| **4. Narrativa Qualitativa** | Agente escreve **apenas** `scripts/narrativa_rXXX.py` | IA (Agente) | **~75% menos** |
| **5. Montagem Final + Validação** | `python scripts/motor_dossie_universal.py <VIDEO_ID> <NUM> --narrativa scripts/narrativa_rXXX.py` e `python scripts/validar_relatorio.py relatorios/RXXX_...` | Motor automático | ~0 |

### Scripts do Motor Universal

* **[`scripts/motor_dossie_universal.py`](file:///c:/Users/Henrique/Documents/Observatório/scripts/motor_dossie_universal.py):** Gerador automático completo. Lê os 4 JSONs e gera os 3 volumes. O **Volume 03 (forense) é gerado 100% automaticamente** — Shannon, Jaccard, DISARM, ACH, Watchlist, Spammers. As seções narrativas recebem `[PENDENTE]` até que o módulo de narrativa seja fornecido.
* **[`scripts/narrativa_template.py`](file:///c:/Users/Henrique/Documents/Observatório/scripts/narrativa_template.py):** Template que o agente copia e preenche para cada dossiê. Contém apenas as 8 chaves de texto analítico qualitativo. É o ÚNICO arquivo que o agente precisa escrever do zero.

### 📓 Registro Obrigatório no Diário de Bordo

Ao final de **toda sessão de análise**, acrescentar uma entrada no topo de [`DIARIO_DE_BORDO.md`](file:///c:/Users/Henrique/Documents/Observatório/DIARIO_DE_BORDO.md) com:

1. O que foi pedido;
2. Os **comandos exatos** executados, na ordem, com o efeito de cada um;
3. Os **avanços** entregues (antes → depois);
4. As **falhas encontradas e corrigidas**;
5. As **pendências declaradas**.

O diário é append-only: entradas antigas nunca são apagadas; correções entram como **ERRATA** com data e evidência nova.

---

### Regra de Nomenclatura dos Módulos de Narrativa

```
scripts/narrativa_r<NUM>.py
```
Exemplo: `scripts/narrativa_r194.py`

### O que o Agente Escreve vs. O que é Automático

| Seção do Dossiê | Gerado Automaticamente | Escrito pelo Agente |
| :--- | :---: | :---: |
| Hashes SHA-256 e Ficha Técnica | ✅ | — |
| Engajamento (views, likes, cmts) | ✅ | — |
| Camadas 1-7 Motor V2 (Shannon, Jaccard, DISARM, ACH) | ✅ | — |
| Profiling de autores e Watchlist | ✅ | — |
| §11 — Publicação de Comentários (base consultável) | ✅ | — |
| Síntese Executiva & Painel Estratégico | — | ✅ |
| Auditoria de Cena & Tríade do Discurso | — | ✅ |
| Cronologia Verbatim (timestamps + citações) | — | ✅ |
| Matriz Probatória Admiralty (3V) | — | ✅ |
| Fundamentação Jurídica | — | ✅ |
| Contraditório | — | ✅ |
| Prognóstico nos 3 Horizontes | — | ✅ |


