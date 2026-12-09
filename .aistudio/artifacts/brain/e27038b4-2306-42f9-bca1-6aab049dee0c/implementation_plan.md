# Observatório 2026 — Correções Estruturais, Busca Global de Falas e Unificação do Megadossiê

Este plano resolve inconsistências de esquema de dados descobertas entre os motores de análise antigos e os novos, adiciona busca textual global nas 35 transcrições com navegação direta até o segundo exato do vídeo e unifica o megadossiê Malévola × RedCast eliminando marcações antigas de pendência.

## User Review & Critical Decisions

> [!IMPORTANT] Todas as decisões principais abaixo foram confirmadas por você na etapa de esclarecimento e orientam integralmente a execução.

- **Escopo aprovado**: Corrigir bugs técnicos descobertos no painel/servidor, atualizar integralmente o megadossiê e ampliar os recursos analíticos de navegação.
- **Busca global nas 35 transcrições**: Implementar pesquisa em tempo real sobre as **310.678 palavras limpas** (50.523 blocos) com filtro por canal/eixo e salto direto para a aba de transcrição do vídeo selecionado, destacando o trecho e o contexto ao redor.
- **Unificação total do Megadossiê**: Remover todas as marcações antigas de `[PENDENTE: TRANSCRIÇÃO .VTT]`, contagens defasadas (`23.354` comentários / `16.362` autores / `2,92M` views parciais) e atribuições incorretas de canal, integrando a Asa A (falas literais, Tríade do Discurso, Heatmaps e picos de chat) e a Asa B (24.089 comentários e 16.606 autores) em texto único coerente.

---

## 1. Overview & Core Concept

- **O que entrega**:
  1. **Normalização Forense & Metadados**: Alinhamento de leitura e escrita entre dois formatos históricos dos relatórios JSON (campos `z_score`/`zscore`, `ttp_id`/`id`, `confianca_pct`/`confianca`, critérios ACH e contagem de pares Jaccard), corrigindo células vazias nas tabelas de evidências, TTPs e Z-Score máximo.
  2. **Saneamento de Canais e Contagens**: Remoção de espaços residuais nos nomes de canais (`Malévola Alves`, `Cortes da Wanessa Wolf`, `Gabriel Pacheco - Advogado`) e correção nominal de **Don't Lie to Me** (onde estavam rotulados como *Estúdios Ventura* na fase anterior à coleta das fichas técnicas).
  3. **Busca Global na Asa A**: Endpoint de consulta sobre todas as transcrições deduplicadas e interface interativa para pesquisar termos falados no corpus completo de 28,65 horas e abrir diretamente o dossiê do vídeo no ponto exato.
  4. **Megadossiê Unificado + Pacote Exportável**: Reescrita limpa dos quatro volumes do megadossiê sem adendos contraditórios e regeneração do arquivo compactado de exportação com contagem atualizada no botão do painel.
- **Público-alvo**: Analistas políticos, pesquisadores de desinformação e auditores que precisam cruzar rapidamente o que foi falado em vídeo com a reação coordenada ou orgânica nos comentários.
- **Valor principal**: Elimina divergências silenciosas entre os números da tabela geral, os detalhes de cada vídeo e o texto publicado nos relatórios canônicos.

---

## 2. User Experience & Visual Design

- **Fluxos principais do usuário**:
  1. *Pesquisa transversal de falas*: Na área de **Cluster & Coleta**, o analista abre a aba **Asa A (Fala, Picos & Heatmaps)**, digita uma expressão ou termo (ex.: `boletim de ocorrência`, `segurança armado`, `transfobia`), visualiza as ocorrências agrupadas por canal/vídeo com timestamp exato e clica em qualquer ocorrência para abrir o dossiê daquele vídeo já posicionado na aba **Transcrição (Asa A)** com o termo destacado e copiado se desejar.
  2. *Inspeção individual sem lacunas*: Ao abrir vídeos reprocessados recentemente (como Gustavo Lazaro, Jean Luca, Beta Boechat, Missão Avança, Jennifer Prioli, Desce a Letra Show, TMC News e o live chat do RedCast com Adrilles), a Matriz ACH exibe todos os critérios e valores, os TTPs mostram seus códigos DISARM e o Z-Score aparece preenchido corretamente na tabela e no gráfico.
  3. *Filtro e exportação de transcrição*: No catálogo geral de dossiês, um indicador mostra quais vídeos possuem transcrição custodiada; dentro da aba **Transcrição (Asa A)**, além da busca local, o analista conta com botões de cópia e exportação do texto limpo.
- **Identidade visual & Tokens do sistema**:
  - *Direção estética*: Painel editorial-analítico de alta densidade informacional, limpo e sóbrio, mantendo rigorosamente a paleta e a tipografia já existentes no projeto.
  - *Paleta de cores*: Fundo neutro predominante (`#F5F6F8`), superfícies estruturais brancas (`#FFFFFF`) com bordas hairline (`#E2E6EC`), tipografia primária ardósia escura (`#0F172A`) e secundária (`#475569` / `#64748B`), cor de destaque institucional azul-marinho (`#1D3557`) nos pontos de ação e estados semânticos padronizados (`#16A34A` verde, `#D97706` âmbar, `#DC2626` carmesim) sempre acompanhados de rótulo textual.
  - *Tipografia & Hierarquia*: Títulos em sans-serif geométrica de exibição, corpo legível em 13px–14px e obrigatoriedade de numerais tabulares (`font-mono tabular-nums`) para timestamps, contagens de palavras, Z-Scores e coeficientes de Gini.
  - *Disciplina de componentes*: Substituição das bordas laterais grossas (`border-l-2`) nas citações de falas por cartões planos de elevação única com borda hairline completa (`border border-[#E2E6EC]`) e separadores por espaço em branco; zero pílulas estáticas em metadados; controles sempre em linha única (`whitespace-nowrap shrink-0`).
- **Feedback de interação**: Estados claros de carregamento (esqueleto alinhado), estado vazio orientativo quando a busca nas falas não retorna resultados, resposta imediata ao copiar trechos/transcrições e mensagens explícitas de erro caso alguma rota falhe.

---

## 3. Key Product Decisions & Trade-Offs

- **Decisão 1 — Compatibilidade dupla de esquemas no leitor + normalização na fonte**:
  - *Abordagem escolhida*: Atualizar o motor de coleta ao vivo para gravar os dois campos esperados (ou o padrão completo canônico) e tornar tanto o indexador do servidor quanto a tela de detalhes tolerantes a ambos os formatos (`ttp_id` ou `id`, `zscore` ou `z_score`, `confianca_pct` ou `confianca`, `criterio` ou `descricao`).
  - *Por quê*: Garante retrocompatibilidade imediata com todos os 144+ arquivos forenses antigos e futuros sem exigir reprocessamento arriscado de vídeos fora do cluster.
  - *Alternativa descartada*: Regravar todos os 315 JSONs do acervo global, o que alteraria hashes SHA-256 de dossiês históricos já encerrados.
- **Decisão 2 — Índice em memória no servidor para busca nas transcrições**:
  - *Abordagem escolhida*: Carregar e parsear as legendas `.pt.vtt` sob cache no backend (invalidado automaticamente quando novas transcrições são importadas) para responder buscas textuais acento-insensíveis em milissegundos, retornando trechos agrupados por vídeo com limite configurável.
  - *Por quê*: Evita trafegar 12 MB de legendas brutas para o navegador e mantém a infraestrutura 100% local e instantânea.
  - *Alternativa descartada*: Indexação em serviço externo ou busca exclusivamente por vídeo individual.
- **Decisão 3 — Reescrita unificada do Megadossiê em vez de adendos empilhados**:
  - *Abordagem escolhida*: Integrar as descobertas da Asa A (310.678 palavras, Tríade do Discurso completa com falas literais, 10 Heatmaps, 5 picos `Z > 3,0` e 35 hashes `.pt.vtt`) e os números consolidados da Asa B (24.089 comentários, 16.606 autores) diretamente no corpo principal dos quatro documentos Markdown.
  - *Por quê*: Elimina contradições entre o topo e o rodapé dos relatórios e reduz duplicação de tabelas para leitura limpa no visualizador de documentos.

---

## 4. Technical Architecture & Data Strategy

### Diagrama de Arquitetura e Fluxo de Dados

```
┌───────────────────────────────────────────────────────────────────────────┐
│                         CAMADA DE DADOS CUSTODIADOS                       │
│  [Bases JSON/JSONL] ── [35 Legendas .pt.vtt] ── [Megadossiê Unificado]    │
└───────────────────────────────┬──────────────────────┬────────────────────┘
                                │                      │
                                ▼                      ▼
┌───────────────────────────────────────────────────────────────────────────┐
│                      BACKEND EXPRESS + CACHE EM MEMÓRIA                   │
│  ┌─────────────────────────┐  ┌────────────────────────────────────────┐  │
│  │ Normalizador de Índices │  │ Buscador & Parser de Transcrições VTT  │  │
│  │ • Tolerância de esquema │  │ • Deduplicação de tags e janelas       │  │
│  │ • Canais saneados       │  │ • Busca acento-insensível multi-vídeo  │  │
│  │ • Filtro de transcrição │  │ • Correlação Fala ↔ Chat / Heatmap     │  │
│  └────────────┬────────────┘  └───────────────────┬────────────────────┘  │
└───────────────┼───────────────────────────────────┼───────────────────────┘
                │ API REST JSON                     │
                ▼                                   ▼
┌───────────────────────────────────────────────────────────────────────────┐
│                         INTERFACE REACT (PAINEL)                          │
│  ┌──────────────────────┐   salto com   ┌──────────────────────────────┐  │
│  │ Cluster & Coleta     │ ────────────► │ Dossiê Individual do Vídeo   │  │
│  │ • Busca Global Asa A │   timestamp   │ • Aba Transcrição destacada  │  │
│  │ • 7 Eixos & Rede     │               │ • Tabelas ACH / TTP / Z ok   │  │
│  └──────────────────────┘               └──────────────────────────────┘  │
│  ┌──────────────────────┐               ┌──────────────────────────────┐  │
│  │ Dossiês & Visão Geral│               │ Acervo & Docs                │  │
│  │ • Filtro Asa A       │               │ • Leitura unificada + ZIP    │  │
│  └──────────────────────┘               └──────────────────────────────┘  │
└───────────────────────────────────────────────────────────────────────────┘
```

### Modelo de Dados e Mapeamento de Estados

- **Normalização de Campos Forenses e de Canais**:
  - Os leitores de telemetria, entropia, near-duplicates, TTPs e matriz ACH passam a resolver campos equivalentes de forma determinística, assegurando que nenhum indicador de dossiê apareça zerado ou em branco.
  - A lista de canais do cluster e o mapa global têm espaços finais removidos e os dois vídeos atribuídos equivocadamente a outro canal passam a refletir **Don't Lie to Me** de forma uniforme entre servidor, cluster e textos.
- **Estado de Navegação Profunda (`selectedVideoId` + aba/tempo inicial)**:
  - A seleção de vídeo no estado raiz passa a aceitar opcionalmente a aba inicial (`transcricao`) e o segundo exato de destino (`highlightSec`), permitindo que cliques em resultados da busca global, picos de chat ou picos de retenção abram o vídeo diretamente no bloco de fala correspondente, com destaque visual e botão de retorno limpo.
- **Pacote Exportável Sincronizado**:
  - Após a unificação dos relatórios Markdown e o saneamento dos metadados, o arquivo compactado de exportação e a legenda do botão no visualizador de documentos serão regenerados para refletir a contagem exata de arquivos incluídos.

### Sequência de Validação

1. Saneamento de nomes nos dados do cluster e regeneração dos 7 arquivos forenses corrigidos no formato unificado.
2. Atualização do backend (normalização de catálogo, rota de busca global nas transcrições e suporte a filtro de transcrição).
3. Atualização dos componentes de interface (busca global na Asa A, salto profundo para o vídeo, correções de renderização de tabelas ACH/TTP/Z-Score, remoção de bordas laterais grossas e contagem dinâmica de pacote).
4. Reescrita unificada dos documentos do megadossiê e reconstrução do pacote compactado.
5. Compilação TypeScript, validação de lint e testes ao vivo sobre as rotas da API e renderização HTML.
