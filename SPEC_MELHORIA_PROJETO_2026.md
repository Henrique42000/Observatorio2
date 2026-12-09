# SPEC — PROGRAMA DE MELHORIA DO OBSERVATÓRIO 2026

| Campo | Valor |
| :--- | :--- |
| **Documento** | `SPEC-MELHORIA-2026` |
| **Versão** | 1.0 |
| **Data** | 30/10/2026 |
| **Status** | Proposta para aprovação |
| **Base auditada** | commit `1bb0445` (07/09/2026) + árvore de trabalho de 30/10/2026 |
| **Escopo** | pipeline de aquisição, análise forense, montagem de dossiês, validação, acervo e operação local |
| **Fora de escopo** | mérito penal dos casos analisados; coleta fora do YouTube; qualquer serviço em nuvem |
| **Regra de ouro** | 100% local e gratuita; nenhuma mudança de nomenclatura de polos, patches do Motor V2 ou reescrita do acervo legado sem decisão explícita |

> **Tese central:** o Observatório já produz análise de nível pericial, mas o selo que atesta essa qualidade mede a presença de cabeçalhos, não a presença de prova. A prioridade do próximo ciclo não é escrever mais laudos: é tornar o pipeline incapaz de publicar um laudo oco.

---

## 1. Sumário executivo

O projeto passou de um conjunto de scripts de coleta para um sistema com **71 scripts Python**, **63 dossiês trípticos** (R144–R207), **253 bases de comentários mineradas** e uma metodologia Tier S de sete regras. A capacidade analítica cresceu mais rápido que a capacidade de verificar a própria análise. Esta spec trata dessa assimetria.

Cinco constatações sustentam o programa.

1. **O selo Tier S é atribuído por cabeçalho, não por conteúdo.** O linter atual concede **100/100** a um dossiê com dez títulos, uma tabela, cinco timestamps, um hash inventado e um link para arquivo inexistente. O teste foi executado em 30/10/2026 e está reproduzido no Anexo D. Um dossiê inteiramente `[PENDENTE]` também seria aprovado se o título da seção 3 contivesse a expressão que o regex espera.
2. **O gate temporal fica no motor e não chega ao produto.** O Motor V2 calcula `cadencia_valida` e escreve o aviso no JSON e no seu relatório próprio; o gerador de dossiê ignora ambos. Em R207, a base tem resolução de 3.600 segundos e o Volume 03 publica, sem ressalva, "Nenhum pico com Z > 3,0 detectado" — uma frase que o dado não autoriza.
3. **O veredito ACH automático é apresentado como conclusão.** Em R206 o motor cravou **H3 (99%)**; a recontagem humana encontrou **H2** e precisou corrigir o README e o Volume 03 à mão. A fórmula que produziu os 99% está em `motor_forense_v2.py:1211-1218` e não tem calibração pública.
4. **O acervo não tem autoridade única.** São 63 dossiês em pasta e 241 relatórios planos, com numeração sobreposta: R199 autointitula-se R193, R198 não existe, e os relatórios planos 144 e 145 duplicam os dossiês R144 e R145. O `--todos` do linter audita 145 arquivos planos e ignora os 63 dossiês.
5. **Os números publicados não trazem o filtro que os produziu.** Em R206, a união de 95.271 autores está correta, mas a decomposição publicada (1.289 autores em comum) não fecha: a interseção real é 459, o chat tem 88.812 autores com ao menos uma mensagem não vazia e 830 autores que só enviaram mensagens vazias. O total de 4.159 superchats só é reproduzível a partir do chat bruto; o arquivo `_superchats.json` omite 10 registros de valor zero. O dossiê é Tier S e os totais centrais estão certos — o que falta é o registro de qual filtro produziu cada denominador.

### 1.1 Prioridades

| Prioridade | Correção | Efeito imediato | Esforço |
| :---: | :--- | :--- | :---: |
| **P0** | Linter de conteúdo (E-01) | O selo Tier S passa a significar alguma coisa; dossiê vazio reprova | M |
| **P0** | Gate temporal no Volume 03 (E-02) | Nenhum dossiê volta a inferir coordenação de uma base horária | P |
| **P0** | ACH reconciliável (E-03) | Fim do pós-patch manual; veredito automático e revisão humana coexistem | M |
| **P1** | Montagem não destrutiva (E-04) | Re-rodar o motor não apaga análise humana | P |
| **P1** | Pipeline orquestrado com manifesto (E-05) | Uma execução reproduzível em vez de quatro comandos manuais | M |
| **P1** | Índice canônico do acervo (E-06) | Numeração, duplicatas e lacunas passam a ser detectáveis por máquina | P |
| **P1** | Normalização de dados (E-07) | `is_reply` e superchats deixam de ser artefato de coletor | M |
| **P1** | Chat e superchats no gerador (E-08) | Asa B completa sem cálculo manual | G |

**Economia esperada:** eliminar o retrabalho que hoje ocorre depois da montagem (reconciliação de ACH, catálogo de superchats, correção de linhas de ficha) e reduzir a operação de um dossiê a um comando com validação bloqueante.

**O que esta spec não propõe:** reescrever os 241 relatórios legados; alterar a classificação de polos; instalar dependências pagas; substituir o julgamento humano por um score; criar infraestrutura em nuvem. Nada aqui autoriza commit automático.

---

## 2. Método e limites da auditoria

### 2.1 O que foi feito

| Etapa | Procedimento | Resultado |
| :--- | :--- | :--- |
| Leitura de código | Leitura integral de `motor_dossie_universal.py` (508 linhas) e `validar_relatorio.py` (201 linhas); inspeção dirigida de `motor_forense_v2.py` (1.726 linhas) e `aquisitor_v2.py` (1.056 linhas) | Identificação de contratos, hardcodes e pontos de perda de informação |
| Inspeção de dados | Leitura de `meta`, `comments` e `forense` de R207 e R206 | Confirmação do gate, do campo `is_reply` e da estrutura de custódia |
| Teste adversarial | Dossiê sintético com dez cabeçalhos, uma tabela, cinco timestamps, hash falso e link quebrado | **100/100 — Tier S** (Anexo D) |
| Censo do acervo | Contagem de pastas, relatórios planos, módulos de narrativa, bases de dados e cobertura de gate | 63 dossiês, 241 planos, 8 narrativas, 60 com forense, 51 sem campo de gate |
| Linha de base do linter | `python scripts/validar_relatorio.py --todos` | 145 relatórios: 2 Tier S, 1 Tier A, 20 Tier B, 122 Tier C |

### 2.2 Limites

- Não houve nova coleta de vídeos nesta auditoria; os números de acervo são um retrato de 30/10/2026.
- Os 241 relatórios planos não foram lidos um a um; a linha de base usa apenas o linter e amostragem de nomes.
- A árvore de trabalho não foi declarada limpa: os filtros de conteúdo do Git impediram a leitura do estado completo. Nenhuma conclusão desta spec depende disso.
- A spec não avalia o mérito das conclusões políticas dos dossiês; avalia a arquitetura que as produz e publica.

---

## 3. Estado atual

### 3.1 Inventário

| Camada | Artefato | Volume verificado | Estado |
| :--- | :--- | :--- | :--- |
| Aquisição | [`aquisitor_v2.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/aquisitor_v2.py) | 253 bases de comentários; 91 JSONs forenses; 47 arquivos em `dados/live`; 3 arquivos de superchat | Funcional, com retry e deduplicação; sem manifesto por vídeo |
| Metadados | `dados/meta/` | 425 arquivos, sendo 408 JSON; apenas 73 no padrão canônico `meta_<id>.json` | Duas convenções de nome convivem sem normalização |
| Análise | [`motor_forense_v2.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_forense_v2.py) | 1.726 linhas; 7 camadas; gate temporal interno | Maduro no cálculo; opaco na publicação |
| Montagem | [`motor_dossie_universal.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_dossie_universal.py) | 508 linhas; 63 dossiês gerados | Rígido, destrutivo e dependente de caminho absoluto |
| Narrativa | `scripts/narrativa_r*.py` | 8 módulos (R200–R207) | Contrato informal; chave ausente vira `[PENDENTE]` |
| Validação | [`validar_relatorio.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/validar_relatorio.py) | 201 linhas; 16 critérios aparentes, nenhum de conteúdo | Heurístico; aprova dossiê vazio |
| Acervo | `relatorios/` | 310 entradas: 241 `.md` planos + 63 dossiês em pasta | Sem índice; formatos incompatíveis |
| Operação | CLI `observatorio.py`, scripts avulsos | Sem `requirements.txt`, sem suíte de testes, sem `doctor` | Depende de memória operacional |

### 3.2 Fluxo canônico e pontos de perda

| Passo | Comando atual | Saída | Controle existente | Perda |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `python scripts/aquisitor_v2.py <URL> --analisar` | `meta`, `comments`, `forense` | Retry, deduplicação | Nenhum registro de modo de captura, janela ou ferramenta |
| 2 | `python scripts/motor_forense_v2.py --video <ID>` | `forense_<ID>.json` + relatório próprio | Gate temporal, camadas | O gate não é consumido pela montagem |
| 3 | `python scripts/motor_dossie_universal.py <ID> <NUM>` | 4 arquivos com `[PENDENTE]` | Estrutura tríptica | Sobrescreve qualquer edição anterior |
| 4 | Escrever `scripts/narrativa_r<NNN>.py` | 8 blocos de texto | Nenhum | Chave faltante não bloqueia; não há checagem de citação |
| 5 | `... --narrativa ...` | 4 arquivos finais | Hashes das fontes | Veredito ACH bruto no README |
| 6 | `python scripts/validar_relatorio.py <pasta>` | Score | Heurístico | Aprova conteúdo vazio; ignora hash e link quebrado |

### 3.3 Cobertura de dados nos 63 dossiês

| Indicador | Valor | Leitura |
| :--- | :---: | :--- |
| Dossiês com JSON forense | 60/63 | Base analítica quase completa |
| Gate temporal `True` | 4 | Minoria com cadência de segundos comprovada |
| Gate temporal `False` | 5 | Base sabidamente inadequada para Z-score por minuto |
| Gate temporal ausente | 51 | JSON anterior à introdução do gate; situação desconhecida |
| Dossiês com comentários | 60/63 | Coleta consistente |
| Dossiês com chat ao vivo | 6/63 | Asa B majoritariamente baseada em comentários |
| Bases de comentários sem dossiê | 193 | Acervo coletado e não analisado |
| Módulos de narrativa para 63 dossiês | 8 | O pipeline atual cobre apenas o ciclo recente |

A combinação das duas últimas linhas é o achado mais caro do ponto de vista analítico: existe material coletado para 253 vídeos, mas apenas 60 foram transformados em dossiê, e somente 8 usaram o motor de narrativa atual.

### 3.4 O que já funciona e deve ser preservado

- O Motor V2 tem gate temporal explícito e o aplica internamente (`motor_forense_v2.py:401-450`), inclusive excluindo mensagens fora da janela do Z-score.
- O `aquisitor_v2` preserva `ts_min`, `ts_max` e `resolucao_seg`, o que permite reconstruir a incerteza temporal.
- A estrutura tríptica separa qualitativamente discurso, prova e público, e resiste à compressão.
- A matriz Admiralty com tags e a cadeia de custódia SHA-256 são o padrão correto; faltam verificações automáticas, não conceito.
- O relatório próprio do motor já imprime o bloco de gate em Markdown (`motor_forense_v2.py:1383-1401`); o gerador de dossiê é que não o reaproveita.

---

## 4. Princípios de projeto

1. **Evidência antes de prosa.** Nenhum número publicado sem denominador, janela, filtro e fonte.
2. **Falha ruidosa.** Se o dado não permite a análise, o pipeline para ou rotula; não produz silêncio interpretável.
3. **Nenhuma conclusão sem gate.** Camadas 1, 6 e 7 só podem inferir coordenação quando a cadência é válida.
4. **Humano no circuito para ACH.** O motor propõe; o analista reconcilia; o dossiê mostra as duas camadas.
5. **Acervo é dado, não pasta.** Todo dossiê tem número, vídeo, estado, gate e veredito em um índice reconstruível.
6. **Local e gratuito.** Nenhuma etapa nova pode depender de nuvem, API paga ou telemetria externa.
7. **Compatibilidade sem reescrita.** O legado é lido, indexado e marcado; não é convertido à força.
8. **Determinismo.** Duas execuções com os mesmos insumos produzem os mesmos bytes, salvo carimbo de tempo declarado.

---

## 5. Achados

| ID | Achado | Severidade | Correção |
| :---: | :--- | :---: | :---: |
| F-01 | O linter aprova dossiê vazio e ignora os dossiês em pasta no modo `--todos` | P0 | E-01 |
| F-02 | O gate temporal não é publicado no Volume 03 | P0 | E-02 |
| F-03 | O veredito ACH automático vira conclusão pública sem calibração | P0 | E-03 |
| F-04 | A remontagem sobrescreve análise humana sem aviso | P1 | E-04 |
| F-05 | Não há pipeline nem manifesto por vídeo | P1 | E-05 |
| F-06 | Numeração e acervo não têm autoridade única | P1 | E-06 |
| F-07 | Chat e superchats ficam fora do gerador de dossiê | P1 | E-08 |
| F-08 | O contrato de narrativa não é validado antes da montagem | P2 | E-09 |
| F-09 | A ingestão não normaliza `is_reply`, tempos e nomes de metadados | P2 | E-07 |
| F-10 | O código não é portátil e o repositório não tem higiene mínima | P2 | E-10 |
| F-11 | A checagem de verbatim e de fontes é inteiramente manual | P2 | E-01 + E-09 + E-12 |
| F-12 | Heurísticas de ruído e thresholds são hardcoded e não versionados | P3 | E-10 |
| F-13 | Métricas publicadas sem registro de janela, filtro e denominador | P1 | E-08 + E-07 |

### F-01 — O linter mede cabeçalho, não conteúdo (P0)

**Constatação.** O validador concatena os arquivos da pasta e aplica expressões regulares de título. Ele não verifica se a seção tem conteúdo, se o hash confere, se o link existe, se há `[PENDENTE]`, se o gate foi divulgado ou se o veredito do README coincide com a análise.

**Evidência.** A concatenação está em [`validar_relatorio.py:58-62`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/validar_relatorio.py); a busca de seções em `:77-84`; a contagem frouxa de timestamps em `:112`; a aceitação de qualquer sequência de 64 caracteres hexadecimais como "hash" em `:128`; o modo `--todos` em `:183`, que usa `glob("relatorios/[0-9]*.md")` e portanto ignora as 63 pastas `R*`. O teste adversarial descrito no Anexo D produziu **100/100, Tier S**, com todas as seções `[PENDENTE]`, hash falso e link para arquivo inexistente.

**Impacto.** O Tier S é usado como critério de conclusão na Regra 7 do [`AGENTS.md`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/AGENTS.md) e aparece em READMEs de dossiês. Hoje ele certifica forma, não prova. Um dossiê pode ser publicado com seções vazias e ser citado como "Padrão Ouro".

**Correção.** E-01.

### F-02 — O gate temporal morre no motor (P0)

**Constatação.** O Motor V2 calcula a resolução temporal, decide se a cadência permite Z-score por minuto e grava `granularidade`, `cadencia_valida` e `aviso`. O gerador de dossiê lê apenas o período e a lista de picos. Se a cadência é inválida, o Volume 03 ainda imprime "Nenhum pico com Z > 3,0 detectado", sem dizer que a base não distingue minutos.

**Evidência.** O gate está em [`motor_forense_v2.py:401-450`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_forense_v2.py) e o bloco Markdown correto, com aviso explícito, em `:1383-1401`. O gerador imprime somente período e picos em [`motor_dossie_universal.py:206-209`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_dossie_universal.py). Em R207, `forense_yW1LTKeaRGs.json` registra `cadencia_valida=False`, resolução de 3.600 s e motivo "cadência por minuto é inexistente"; o Volume 03 publicado não menciona nada disso. Dos 60 dossiês com JSON forense, 4 têm gate `True`, 5 têm `False` e **51 não trazem o campo**.

**Impacto.** A ausência de picos pode ser lida como ausência de coordenação, quando é incapacidade de medir. A Regra 4 do Tier S (sincronização fala↔chat segundo a segundo) é declarada cumprida em dossiês que não têm base para cumpri-la.

**Correção.** E-02.

### F-03 — O ACH automático tem confiança inventada e vira texto público (P0)

**Constatação.** O motor escolhe a hipótese com menos inconsistências e, se a vencedora for H3, calcula confiança por uma fórmula fixa: 60 + 8 × diferença para H1 + 5 × diferença para H2, limitada a 99%. Não há calibração, limiar mínimo de evidências ou teste de robustez. O gerador publica esse veredito no README e no Volume 03 como conclusão.

**Evidência.** A fórmula está em [`motor_forense_v2.py:1199-1218`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_forense_v2.py). Em R206, o motor produziu **H3 (99%)**; a recontagem humana com a cadência do chat e a escala dos scripts encontrou H1 = 3, H2 = 0, H3 = 2, concluindo **H2 — Militância Partidária Massiva e Simétrica**. O README e o Volume 03 foram corrigidos à mão; o Volume 03 mantém a saída automática e acrescenta um bloco de reconciliação. O gerador grava o veredito bruto no README em [`motor_dossie_universal.py:456`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_dossie_universal.py).

**Impacto.** Um artefato estatístico pode ser citado como conclusão pericial. Como a remontagem sobrescreve o README, a correção humana se perde na próxima execução.

**Correção.** E-03.

### F-04 — A remontagem é destrutiva (P1)

**Constatação.** O gerador abre os quatro arquivos em modo `w` e grava o conteúdo recém-produzido, sem backup, sem diff e sem detectar edição manual. Qualquer seção acrescentada depois da montagem — como o bloco de reconciliação de R206 — desaparece na execução seguinte.

**Evidência.** A escrita incondicional está em [`motor_dossie_universal.py:460-470`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_dossie_universal.py). O caso R206 é o exemplo concreto: o Volume 03 recebeu um bloco de reconciliação após a linha 195, e o README foi reescrito para H2; nenhum dos dois sobreviveria a uma remontagem sem `--narrativa` atualizada.

**Impacto.** Retrabalho e risco de perda de análise. O operador precisa lembrar de fazer backup antes de cada montagem.

**Correção.** E-04.

### F-05 — Não existe pipeline nem manifesto (P1)

**Constatação.** A produção de um dossiê depende de quatro comandos, de um módulo de narrativa escrito à mão e de patches posteriores. Não há registro único de quais insumos foram usados, em que modo foram capturados, qual foi o gate e qual foi o veredito. O índice forense existente está congelado em 20 vídeos e datado de 23/09/2026.

**Evidência.** [`dados/indice_forense_geral.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/indice_forense_geral.json) contém `total_auditados: 20` e `data_atualizacao: 2026-09-23`, contra 63 dossiês e 91 JSONs forenses em disco. A fila de coleta é uma tabela Markdown manual em [`dados/fila_coleta.md`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/fila_coleta.md). Não há `manifest.json` por vídeo.

**Impacto.** Um dossiê não é reproduzível a partir do próprio diretório; a fila depende de disciplina humana; vídeos coletados e não analisados não aparecem em lugar nenhum.

**Correção.** E-05.

### F-06 — A numeração do acervo não tem autoridade única (P1)

**Constatação.** A sequência canônica vai de R144 a R207, com 63 pastas e a lacuna R198. R199 autointitula-se R193 no README e nos volumes. Os relatórios planos 144 e 145 duplicam os dossiês R144 e R145. O README raiz não menciona nenhum dossiê R2xx e está parado desde 30/09/2026.

**Evidência.** `relatorios/R199_tamir_felipe_react_petry_analise_treta_nando_vs_mbl_kqzOm5wUSFo/README.md` abre com "DOSSIE TIER S: R193_..."; existem `144_analise_podcast_3_irmaos...ZzSDfwQ6nio.md` e `R144_podcast_3_irmaos_nando_moura_ZzSDfwQ6nio/`; o mesmo ocorre em 145. O `--todos` não enxerga pastas e, portanto, nunca detectou nada disso.

**Impacto.** Citação cruzada ambígua, risco de referenciar o dossiê errado, impossibilidade de saber quantos casos o Observatório realmente cobriu.

**Correção.** E-06.

### F-07 — Chat e superchats não entram no Volume 03 (P1)

**Constatação.** O gerador do Volume 03 lê apenas `comments_<id>.json`. Quando existe replay de chat ou catálogo de superchats, os números precisam ser calculados por probe e colados na narrativa. R206 exigiu reconciliar 181.591 mensagens de chat e comentários e 4.159 superchats manualmente; o Volume 03 automático não tem sequer uma linha de superchat.

**Evidência.** [`dados/live/`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/live) contém 7 arquivos `live_chat_*_stream.jsonl` e 3 arquivos `*_superchats.json` (Bpt4dgL5748, Gqc1rQtzWUk, gfYjmPoLfiw). O gerador monta a seção 7 apenas com views, likes, comentários e autores em [`motor_dossie_universal.py:191-200`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_dossie_universal.py).

**Impacto.** A Asa B nasce incompleta em qualquer vídeo com chat; o esforço manual é alto e os denominadores variam entre dossiês.

**Correção.** E-08, com pré-requisito E-07.

### F-08 — O contrato de narrativa é informal (P2)

**Constatação.** O módulo de narrativa é um arquivo Python com um dicionário de oito chaves. Chave ausente vira `[PENDENTE — Preencher em narrativa_rXXX.py]`. Não há tamanho mínimo, checagem de citação, verificação de que o timestamp existe na transcrição ou de que a fonte citada foi consultada.

**Evidência.** Os defaults estão em [`motor_dossie_universal.py:357-360`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_dossie_universal.py) e `:400-403`. Existem 8 módulos para 63 dossiês. O R206 tem 84.331 caracteres em um único arquivo Python. O linter não reprova `[PENDENTE]`.

**Impacto.** Buracos silenciosos até a inspeção humana; iteração cara em tokens; risco de citação sem lastro.

**Correção.** E-09.

### F-09 — A ingestão não normaliza dados (P2)

**Constatação.** Todos os 1.214 comentários de R207 vêm com `is_reply=true` e `parent_id="root"`, inclusive o comentário fixado do canal. O campo, portanto, não distingue resposta de comentário de topo. Os metadados convivem em duas convenções de nome, e os tempos relativos exigem reconstrução de janela.

**Evidência.** `comments_yW1LTKeaRGs.json`: 1.214 registros, todos com `parent_id="root"` e `is_reply=true`. `dados/meta/` tem 408 JSONs, dos quais 73 no padrão `meta_<id>.json` e 335 no padrão `<id>.json`. A errata de polos em [`dados/errata_polos.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/errata_polos.json) já registra a necessidade de suspender rótulos atribuídos por substring.

**Impacto.** Métricas de resposta e de conversação ficam erradas; a janela temporal pode ser mal reconstruída; rótulos de polo continuam vulneráveis a atalhos lexicais.

**Correção.** E-07, sem alterar os arquivos originais.

### F-10 — Portabilidade e higiene insuficientes (P2)

**Constatação.** O gerador usa caminho absoluto fixo; o rankeador repete o padrão; não há `requirements.txt`, suíte de testes ou verificação de ambiente; há um arquivo de 16,4 MB na raiz e diretórios de rascunho sem política de descarte.

**Evidência.** `BASE = r"C:\Users\Henrique\Documents\Observatório"` em [`motor_dossie_universal.py:32`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_dossie_universal.py); `RELATORIOS_DIR` absoluto em [`rankear_relatorios.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/rankear_relatorios.py); `_teste_concat.m4s` com 16.396.942 bytes na raiz; testes apenas em `scratch/`; nenhum `requirements.txt`.

**Impacto.** Trocar de máquina ou de usuário quebra a reprodução; dependências ficam implícitas; o repositório acumula resíduo.

**Correção.** E-10.

### F-11 — O verbatim não é verificado por máquina (P2)

**Constatação.** A matriz Admiralty e a cronologia são prosa. Não há vínculo estruturado entre uma linha da matriz, o timestamp citado e a fonte. O linter conta timestamps, mas não verifica se eles existem na transcrição. O projeto já registrou caso em que o ASR leu um número e a legenda oficial dizia outro.

**Evidência.** O regex de timestamps em [`validar_relatorio.py:112`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/validar_relatorio.py) aceita qualquer `MM:SS`; não há acesso à transcrição no validador. A dependência de ASR está documentada no próprio histórico de correções do projeto.

**Impacto.** Deriva de citação: o dossiê pode citar um trecho que não existe no vídeo, ou atribuir a um ator uma fala de outro.

**Correção.** E-01 (checagem C10), E-09 (contrato com citações) e E-12 (experimento de claims estruturados).

### F-12 — Heurísticas opacas (P3)

**Constatação.** O gerador classifica automaticamente um script suspeito como "RUIDO MEMICO" quando o texto contém "padaria"; o motor tem limiares e filtros de idioma hardcoded. Não há arquivo de configuração, versão do classificador ou registro de por que um item foi descartado.

**Evidência.** A regra está em [`motor_dossie_universal.py:121-123`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_dossie_universal.py); as categorias de ruído, em `motor_forense_v2.py:674-686`.

**Impacto.** A mesma base pode produzir classificações diferentes conforme a versão do código, sem que o dossiê registre a versão. Um falso positivo de ruído pode apagar um script coordenado real.

**Correção.** E-10 (configuração versionada e registro de descartes); reclassificação manual continua permitida e deve ser registrada.

### F-13 — Métricas publicadas sem ledger de denominadores (P1)

**Constatação.** Os totais de R206 são, em sua maioria, reproduzíveis; a decomposição de alguns deles não é. A união de 95.271 autores só fecha quando se excluem 830 autores do chat que nunca enviaram texto; a interseção publicada de 1.289 é incompatível com essa base — a interseção real é 459. O número de 4.159 superchats só é reproduzível no chat bruto: o arquivo `_superchats.json` tem 4.882 superchats contra 4.892 no stream, diferença de 10 registros de valor zero.

**Evidência.** Recálculo de 30/10/2026 sobre os arquivos cujos hashes conferem com a custódia de R206: comentários, 6.918 autores; chat, 89.642 autores, dos quais 88.812 com ao menos uma mensagem não vazia; interseção, 459; união, 95.271. No chat bruto há 4.892 superchats, 4.159 na janela do debate e R$ 34.676,35; no arquivo `_superchats.json` há 4.882, 4.150 na janela e o mesmo valor. As 9 diferenças dentro da janela têm `amount_value = 0,0`.

**Impacto.** O leitor não consegue reproduzir a conta; um crítico pode tratar a divergência como manipulação, quando ela é ausência de definição. Sem ledger, qualquer recontagem vira disputa.

**Correção.** E-08 e E-07: toda métrica agregada deve vir com numerador, denominador, janela, filtro e hash da fonte; o manifesto registra a conta; o linter pode recalculá-la.

---

## 6. Especificação das melhorias

Cada melhoria tem objetivo, mudanças, contrato e critérios de aceitação verificáveis. Nenhuma depende de serviço externo. A ordem de implementação está no §7.

### E-01 — Linter de conteúdo (P0, esforço M)

**Objetivo.** Fazer o selo Tier S significar que o dossiê tem conteúdo, custódia verificada, gate divulgado e veredito consistente — e não que ele tem dez títulos.

**Mudanças.** Reescrever [`validar_relatorio.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/validar_relatorio.py) como validador por volume, com configuração em `config/linter.json`, modo legado e saída JSON. O validador deixa de concatenar os arquivos: cada volume tem um mapa de seções obrigatórias e um piso de conteúdo.

**Contrato.**

```
python scripts/validar_relatorio.py <pasta_do_dossie> [--strict] [--json <arquivo>]
                                    [--legacy] [--todos] [--no-hashes]
```

| Código | Verificação | Peso | Falha dura |
| :---: | :--- | :---: | :---: |
| C01 | Estrutura por volume: 01 com §1, §2, §3, §9, §10; 02 com §3, §4, §5, §6; 03 com §7, §8; README com tabela, custódia e veredito | 15 | Sim |
| C02 | Corpo mínimo por seção, com limiares em `config/linter.json` (síntese ≥ 1.500; cronologia ≥ 4.000; §7 ≥ 350; §10 ≥ 800; demais ≥ 1.200) | 10 | Sim |
| C03 | Ausência de `[PENDENTE]`, `rXXX`, `???` e campos vazios na ficha técnica | 5 | Sim |
| C04 | Hashes SHA-256 da tabela de custódia recalculados e iguais aos arquivos em disco | 10 | Sim |
| C05 | Todo link `file:///` resolve para arquivo existente; links `https://` são contados e listados | 5 | Sim |
| C06 | UTF-8 válido, sem caractere de substituição (U+FFFD) | 3 | Sim |
| C07 | Gate temporal divulgado no Volume 03 quando o JSON o registra; rótulo "não auditado" quando ausente | 8 | Sim |
| C08 | Veredito do README compatível com o ACH: divergência exige bloco de reconciliação com os dois valores | 8 | Sim |
| C09 | Pelo menos 5 timestamps no Volume 02, em formato `hh:mm:ss`, dentro da duração do vídeo | 5 | Não |
| C10 | Citação após timestamp com similaridade ≥ 0,90 contra a transcrição na janela de ±15 s | 10 | Agregada |
| C11 | Tabelas com número de colunas consistente entre cabeçalho, separador e linhas | 5 | Não |
| C12 | Matriz Admiralty: cada linha tem tag; linha `A1` exige ≥ 2 fontes independentes | 6 | Não |
| C13 | Seções não duplicadas entre volumes (detecta colagem para inflar tamanho) | 3 | Não |
| C14 | Tamanho total mínimo de 40 KB para dossiê Tier S | 2 | Não |
| C15 | README contém estrutura, custódia, veredito e linha de gate | 5 | Não |
| C16 | Saída JSON com código, score, falhas e caminho; códigos de retorno documentados | 0 | Sim |

**Regra de decisão.** O dossiê só é Tier S se o score for ≥ 90 **e** não houver nenhuma falha dura. Falha dura impede o selo mesmo que a soma seja alta. C10 só vira falha dura quando mais de 20% das citações verificáveis ficam abaixo do limiar; abaixo disso, é alerta.

**Critérios de aceitação.**

- O fixture `tests/fixtures/dossie_vazio/` (dez cabeçalhos, tabela, cinco timestamps, hash falso e link quebrado) retorna exit 1, score < 50 e reprova em C02, C03, C04, C05 e C07.
- R206 e R207 continuam Tier S. Em R206, o bloco de reconciliação satisfaz C08; em R207, o gate satisfaz C07.
- Corromper um byte de `meta_yW1LTKeaRGs.json` faz C04 falhar com o hash esperado e o obtido no relatório.
- Remover o bloco de gate do Volume 03 de R207 faz C07 falhar.
- `--todos` audita 63 dossiês e 145 relatórios planos, com resumos separados; o modo `--legacy` não aplica C01/C02 aos planos.
- Em uma amostra de 10 dossiês, o veredito do linter coincide com a auditoria humana em pelo menos 9.

**Riscos.** Falsos positivos de C10 por erro de ASR. Mitigação: normalização de texto, janela de ±15 s e limiar agregado; o alerta mostra o trecho e a linha da transcrição para revisão.

**Estado (30/10/2026).** Implementado em `scripts/validar_relatorio.py` v2.0 e `config/linter.json`, com testes em `tests/test_linter.py` (11 casos, incluindo as mutações do Anexo C). R206 e R207 pontuam 92/100 e permanecem Tier S. No acervo completo, 2 dos 63 dossiês passam: os 61 restantes falham em C01 (estrutura antiga), C04 (custódia sem hash ou com caminho errado), C05 (link quebrado), C07 (gate não divulgado) e C08 (veredito sem reconciliação) — é o passivo que E-11 precisa dimensionar e corrigir.

### E-02 — Gate temporal no produto (P0, esforço P)

**Objetivo.** Impedir que a ausência de picos seja publicada como ausência de coordenação quando a base não tem resolução para medir.

**Mudanças.** Em [`motor_dossie_universal.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_dossie_universal.py), a seção 8 passa a abrir com a tabela de qualidade temporal; a lista de picos só é impressa quando `cadencia_valida` é `true`; quando falsa, imprime "Não aplicável" e o bloco de conclusões não autorizadas; quando o campo está ausente, imprime "Gate não auditado" e rebaixa a Camada 1 a descritiva. O README ganha uma linha de gate.

**Contrato de saída.**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | `<resolucao_seg>` s |
| Janela de agregação | `<bucket_seg>` s |
| Buckets distintos | `<n>` |
| Cadência apta a evidenciar rajada | `SIM` / `NÃO` / `NÃO AUDITADO` |
| Fundamento | `<motivo>` |

Quando `NÃO`, o texto obrigatório é: "Os timestamps não distinguem minutos; nenhum pico Z nesta seção mede tráfego. A Regra 4 do Tier S é inaplicável e nenhuma inferência de coordenação pode apoiar-se em ritmo de envio."

**Critérios de aceitação.**

- Remontar R207 produz a linha "Cadência apta a evidenciar rajada: NÃO", a frase "Não aplicável" no lugar de "Nenhum pico" e a lista de conclusões não autorizadas.
- Remontar R206 produz "SIM" e mantém os picos.
- Um fixture com JSON forense sem o campo imprime "NÃO AUDITADO" e não afirma ausência de coordenação.
- C07 do linter passa nos três casos e falha se o bloco for removido.

**Riscos.** Dossiês antigos sem o campo podem parecer piores do que são. Mitigação: o rótulo "não auditado" é descritivo, não acusatório, e a reauditoria é fase separada (E-11).

**Estado (30/10/2026).** Implementado em `scripts/motor_dossie_universal.py` com `ler_gate`, `gate_tabela`, `gate_token`, `bloco_picos` e `gate_readme`. A Camada 1 abre com a tabela de qualidade temporal; com `cadencia_valida = false` imprime "Não aplicável", a frase obrigatória e a lista de conclusões não autorizadas; sem o campo imprime "NÃO AUDITADO" e mantém a seção descritiva. O README gerado passa a incluir a linha de gate. Testes em `tests/test_motor_gate.py` (4 casos) e C07 cobre os três estados em `tests/test_linter.py`. R206 e R207 publicam o gate e seguem 92/100 Tier S. **Aceitação parcial:** a remontagem produziu o gate correto, mas apagou edições humanas posteriores à geração — README estendido do R206, nota da defesa no §6 do R207 e os dois vereditos reconciliados da §10.8. O F-04 se confirmou em campo; os dossiês foram restaurados do backup e receberam apenas o bloco do gate, sem remontagem completa, até que E-04 exista.

### E-03 — ACH automático e revisão humana (P0, esforço M)

**Objetivo.** Separar o cálculo automático da conclusão publicada, impedir confiança sem calibração e tornar a reconciliação humana um artefato de primeira classe.

**Mudanças.**

- No motor: rotular a saída como `natureza: "automatica_preliminar"`; emitir confiança apenas quando houver pelo menos 8 evidências e diferença ≥ 2 inconsistências entre H1 e a vencedora; caso contrário, `confianca_pct: null` com `motivo_confianca`. A fórmula continua documentada no código.
- No gerador: aceitar a chave opcional `ACH_REVISAO` no módulo de narrativa, contendo tabela, veredito revisado, justificativa, autor e data. O Volume 03 imprime a matriz bruta, o veredito automático e a revisão; o README usa o veredito revisado quando existir.
- No linter: C08 compara README, Volume 03 e JSON; divergência sem revisão é falha dura; revisão sem os dois valores também.

**Critérios de aceitação.**

- Remontar R206 sem edição manual produz README com **H2**, Volume 03 com a saída automática **H3** visível e o bloco de revisão com a justificativa já registrada.
- A saída automática nunca aparece sozinha no README quando há revisão.
- Um dossiê sem revisão e com README diferente do JSON é reprovado por C08.
- A confiança automática, quando emitida, traz fórmula, número de evidências e limitações no JSON.

**Riscos.** A revisão pode ser lida como ajuste post hoc. Mitigação: os dois vereditos ficam visíveis, com data, autor e a lista de evidências que motivou a mudança.

### E-04 — Montagem não destrutiva e determinística (P1, esforço P)

**Objetivo.** Permitir re-rodar o gerador sem apagar análise humana e sem surpresas de diff.

**Mudanças.** Criar `dossie_state.json` na pasta do dossiê com o hash de cada arquivo gerado, a versão do motor, o hash do módulo de narrativa e o carimbo de geração. Antes de escrever, o gerador compara o hash atual com o registrado; se divergir, aborta e instrui `--force`. Com `--force`, cria `.bak-AAAAMMDD-HHMMSS` antes de sobrescrever. `--dry-run` mostra o que mudaria sem escrever.

**Critérios de aceitação.**

- Editar a §6 de R207 e rodar a montagem sem `--force` aborta com mensagem que nomeia o arquivo alterado.
- Com `--force`, os quatro arquivos são copiados para `.bak-*` antes da escrita e a pasta permanece navegável.
- Duas execuções consecutivas com os mesmos insumos produzem conteúdo idêntico, exceto o carimbo de tempo declarado no box final.
- Nenhum arquivo é apagado em nenhum caminho de código.

**Riscos.** O estado pode ficar dessincronizado se o usuário editar e restaurar manualmente. Mitigação: `--check` recalcula e mostra a divergência sem escrever.

> **Evidência em campo (30/10/2026).** A remontagem de R206 e R207 durante o E-02 sobrescreveu edições humanas feitas depois da geração — o README estendido do R206, a nota da defesa incorporada ao §6 do R207 e os dois vereditos reconciliados da §10.8. O backup `tmp_probe/backup_dossies_pre_E02_2026-10-30/` permitiu restaurar os quatro arquivos, e só o bloco do gate foi reaplicado. O E-04 deixa de ser preventivo: é correção de um dano já observado.

### E-05 — Pipeline orquestrado e manifesto por vídeo (P1, esforço M)

**Objetivo.** Transformar quatro comandos e uma sequência de patches em uma execução reproduzível, com registro do que foi feito, quando e com qual resultado.

**Mudanças.** Criar `scripts/pipeline.py`, que chama as etapas existentes como módulos e grava `dados/videos/<video_id>/manifest.json`. A aquisição continua sendo responsabilidade do `aquisitor_v2`; a análise, do `motor_forense_v2`; a montagem, do `motor_dossie_universal`; a validação, do linter E-01.

**Contrato.**

```
python scripts/pipeline.py run <url_ou_id> <num_dossie>
       [--from aquisicao|forense|montagem|validacao]
       [--resume] [--dry-run] [--force]
python scripts/pipeline.py status <video_id>
```

| Etapa | Pré-condição | Saída | Idempotência |
| :---: | :--- | :--- | :--- |
| aquisicao | URL ou ID válido | `meta`, `comments`, `live`, `forense` | Pula se hash de entrada e arquivos de saída conferem |
| forense | `comments`/`live` presentes | `forense_<id>.json` | Pula se o JSON é mais novo que as fontes |
| montagem | `forense` + narrativa válida | 4 volumes | Respeita o estado de E-04 |
| validacao | 4 volumes | score + JSON de falhas | Sempre executa; falha bloqueia a etapa seguinte |

**Critérios de aceitação.**

- Um vídeo novo percorre as quatro etapas em um comando e termina com Tier S ou com falha explícita que indica a etapa e o motivo.
- Interromper após a etapa forense e rodar com `--resume` não recoleta nem reanalisa o que já está íntegro.
- O manifesto valida contra o schema do Anexo B e contém hashes das fontes, gate, ACH bruto, ACH revisado, número e pasta do dossiê e score.
- Nenhuma etapa grava fora de `dados/`, `relatorios/` e `scripts/`; caminhos são derivados da raiz do repositório.

**Riscos.** Acoplamento excessivo entre etapas. Mitigação: cada etapa continua executável isoladamente; o pipeline é um orquestrador, não uma reimplementação.

### E-06 — Índice canônico do acervo (P1, esforço P)

**Objetivo.** Dar ao acervo uma fonte de verdade reconstruível, capaz de detectar lacunas, duplicatas, autointitulação errada e dossiês incompletos.

**Mudanças.** Criar `scripts/indice.py` e `dados/indice_dossies.json`; gerar também `INDICE_DOSSIES.md` (na raiz do repositório) para navegação humana. O índice é reconstruído a partir do disco, nunca editado à mão.

**Contrato.**

```
python scripts/indice.py rebuild
python scripts/indice.py check
python scripts/indice.py list --status incompleto
```

| Campo | Origem | Uso |
| :--- | :--- | :--- |
| `num` | Nome da pasta | Chave canônica |
| `video_id` | Sufixo da pasta | Cruzamento com dados |
| `auto_titulo` | Primeiro título do README | Detecção de autointitulação |
| `status` | Presença dos 3 volumes + README | `completo` / `incompleto` |
| `gate` | JSON forense | `true` / `false` / `ausente` |
| `ach_motor` | JSON forense | Veredito bruto |
| `ach_revisado` | Bloco de revisão | Veredito publicado |
| `score` | Linter E-01 | Tier atual |
| `duplicata_de` | `video_id` repetido | Marca legado duplicado |

**Critérios de aceitação.**

- O índice lista 63 dossiês e 241 relatórios planos, sem misturar os dois tipos.
- R199 é marcado como `auto_titulo: "R193"` e `num: 199`, com alerta de divergência.
- R198 aparece como lacuna na sequência 144–207.
- Os planos 144 e 145 são marcados como duplicata de R144 e R145.
- `check` retorna exit 1 quando o índice em disco diverge do acervo; `rebuild` completa em menos de 5 segundos.

**Riscos.** Falsos positivos de duplicata por título. Mitigação: a chave de duplicata é o `video_id`, não o título.

---

### E-07 — Normalização de dados sem alterar os originais (P1, esforço M)

**Objetivo.** Corrigir artefatos de coleta na camada de leitura, preservando os arquivos brutos como prova.

**Mudanças.** Criar `scripts/normalizar_dados.py`, que grava `dados/videos/<video_id>/comments.jsonl`, `chat.jsonl`, `superchats.json` e `normalizacao.json`. Os originais em `dados/comments/` e `dados/live/` não são modificados; o hash é calculado antes e depois para provar a imutabilidade.

**Regras de normalização.**

| Campo | Regra | Justificativa |
| :--- | :--- | :--- |
| `is_reply` | `parent_id not in (None, "", "root")` | Corrige o artefato em que 100% dos comentários vêm como resposta |
| `is_reply_origem` | Valor bruto preservado | Auditoria da diferença |
| `timestamp_min` / `timestamp_max` | `ts_min` / `ts_max` quando existirem | Nunca fabricar um instante exato a partir de tempo relativo |
| `resolucao_seg` | Preservada | Alimenta o gate temporal |
| `tipo` | `comentario`, `chat`, `superchat`, `adesivo_pago` | Separação explícita de monetização |
| `autor_id` | Obrigatório quando disponível | Base para união de autores sem depender de handle |
| Duplicatas | Removidas por `id`, com contagem no relatório | Evita inflação de mensagens |

**Critérios de aceitação.**

- R207 passa a registrar 1.214 comentários de topo e 0 respostas, contra 1.214 "respostas" no arquivo bruto; o comentário fixado do canal é preservado.
- R206 reproduz 12.734 comentários minerados e 4.892 superchats no chat bruto, dos quais 4.159 na janela do debate e R$ 34.676,35; o normalizado reconcilia o arquivo `_superchats.json`, que tem 4.882 registros e omite 10 de valor zero.
- Os hashes dos arquivos originais são idênticos antes e depois da normalização.
- `normalizacao.json` registra contagens de entrada, saída, duplicatas e divergência em relação ao `comment_count_declared`.

**Riscos.** A mudança de semântica de `is_reply` altera métricas históricas se aplicada retroativamente ao motor. Mitigação: o normalizado é um novo namespace; o motor antigo continua lendo o bruto; a versão nova declara qual base usou.

### E-08 — Chat e superchats no Volume 03 (P1, esforço G)

**Objetivo.** Fazer a Asa B nascer completa quando existe chat ou monetização, com denominadores explícitos e sem cálculo manual.

**Mudanças.** O `gerar_vol03` passa a consumir o normalizado de E-07 quando existir e a produzir: tabela de fontes e janelas, contagem de mensagens por fonte, união de autores por `autor_id`, interseção entre comentários e chat, catálogo de superchats por faixa, top apoiadores e separação de adesivos pagos. Quando não há chat, imprime "sem chat" em vez de omitir a linha.

**Critérios de aceitação.**

- Remontar R206 reproduz 181.591 mensagens; 95.271 autores com ao menos uma mensagem não vazia; 459 autores em comum; 830 autores de chat só com mensagens vazias; 4.159 superchats na janela, sendo 9 de valor zero, e R$ 34.676,35. O relatório imprime cada denominador e o filtro usado.
- R207, sem chat, mostra "sem chat" e mantém os números de comentários; nenhuma métrica de sincronização é impressa.
- Um fixture com chat de janela diferente da dos comentários emite alerta e não soma as duas bases como se fossem uma.
- A soma de superchats e adesivos pagos é apresentada separadamente, sem misturar tipos.

**Riscos.** Dupla contagem de autores entre fontes. Mitigação: união por `autor_id`, interseção reportada e testes com fixtures conhecidos.

### E-09 — Contrato de narrativa validável (P2, esforço P)

**Objetivo.** Impedir que a montagem comece com seções faltantes, curtas ou sem citação verificável.

**Mudanças.** Acrescentar ao módulo de narrativa um dicionário `NARRATIVA_META` com `fontes`, `citacoes`, `gate_ack` e `ach_revisao`; criar `--check-narrativa` no pipeline, executado antes da montagem.

**Regras.**

| Verificação | Limiar | Ação |
| :--- | :--- | :--- |
| Chaves obrigatórias | 8 de 8 | Falha |
| Tamanho por seção | Síntese ≥ 1.500; cronologia ≥ 4.000; demais ≥ 1.200 caracteres | Falha |
| Placeholders | `[PENDENTE]`, `rXXX`, `???` | Falha |
| Timestamps | Formato `hh:mm:ss` e ≤ duração do vídeo | Falha |
| Citações | Toda citação entre aspas após timestamp tem correspondência ≥ 0,90 na transcrição | Alerta; falha se > 20% |
| Fontes | Toda URL citada aparece em `fontes` com data de consulta | Falha |

**Critérios de aceitação.**

- Um módulo sem `CONTRADITORIO` falha antes de qualquer escrita, com mensagem que nomeia a chave.
- Uma seção de 200 caracteres falha; R206 e R207 passam.
- Um timestamp maior que a duração do vídeo falha e mostra o valor máximo permitido.
- O pipeline não monta dossiê com narrativa reprovada, salvo `--force` explícito.

**Riscos.** A checagem de citação pode ser ruidosa por ASR. Mitigação: normalização e limite agregado, como em C10; o relatório mostra os trechos divergentes.

### E-10 — Testes, ambiente e higiene (P2, esforço M)

**Objetivo.** Tornar o sistema instalável, testável e reproduzível em outra máquina sem depender de memória operacional.

**Mudanças.**

- `requirements.txt` com versões pinadas, gerado a partir do ambiente atual e revisado antes de qualquer instalação. Nenhum pacote novo é instalado por esta spec.
- `tests/` com `unittest` da biblioteca padrão: hash, duração, gate, ACH, normalização, linter adversarial e montagem determinística.
- `scripts/doctor.py`: versão do Python, imports críticos, espaço em disco, presença de `yt-dlp`, existência dos diretórios e permissão de escrita. Não instala nada.
- `.gitignore` para `__pycache__/`, `*.m4s`, `*.mp4`, `*.wav`, `tmp_probe/`, `scratch/`, `dados/media/` e `*.bak-*`.
- Política para o arquivo `_teste_concat.m4s` (16,4 MB na raiz): mover para `dados/media/` ou remover, somente após autorização.

**Critérios de aceitação.**

- `python -m unittest discover -s tests` termina com zero falhas.
- O teste adversarial do linter reproduz o resultado de 30/10/2026: dossiê vazio reprovado.
- `python scripts/doctor.py` imprime um relatório legível e retorna exit 1 se faltar dependência crítica.
- Nenhum arquivo acima de 5 MB permanece na raiz do repositório após a decisão do usuário.

**Riscos.** Fixar versões pode conflitar com o ambiente do usuário. Mitigação: o arquivo é documental; a instalação continua manual e local.

### E-11 — Aproveitamento do acervo e reauditoria de gate (P2, esforço M)

**Objetivo.** Reduzir o material coletado e não analisado, fechar a fila prioritária e rotular corretamente os dossiês cuja base temporal é desconhecida.

**Mudanças.**

- Atualizar [`dados/fila_coleta.md`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/fila_coleta.md) a partir do índice (E-06): os seis itens da Prioridade A recebem estado real; R205 e R206 são marcados como concluídos; os quatro restantes entram no pipeline.
- Triagem das 193 bases de comentários sem dossiê por views, comentários e gate; produzir lista Top 20 em `dados/triagem_bases_orfaos.md`.
- Reauditar o gate dos 51 dossiês sem o campo, recalculando a resolução a partir dos comentários brutos e gravando `gate_status` no índice. Nenhum dossiê é reescrito nesta etapa.
- Medir a taxa de correspondência cross-video usando `author_id` em vez de handle; registrar a linha de base e o método.

**Critérios de aceitação.**

- A fila tem estado verificável para os seis itens da Prioridade A.
- A triagem lista 20 bases com critério reproduzível e não promove nenhuma a dossiê sem decisão.
- Os 63 dossiês têm `gate_status` no índice: `true`, `false` ou `ausente`, sem inferência silenciosa.
- O relatório cross-video informa a taxa com `author_id`, o denominador e a diferença em relação ao método antigo.

**Riscos.** Reauditar gate pode revelar que dossiês publicados usaram base inadequada. Mitigação: o achado é registrado no índice e comunicado; a correção editorial é decisão separada, com escopo e prioridade próprios.

### E-12 — Claims estruturados (P3, experimento)

**Objetivo.** Testar se a checagem de afirmações ganha rigor quando cada fato é um registro, e não uma linha de prosa.

**Mudanças.** Criar `dados/claims/<R>.json` com `id`, `afirmacao`, `timestamp`, `citacao`, `fontes`, `status` e `observacoes`. Piloto em R206 e R207. O linter usa o arquivo, quando existir, para checar C10 e C12.

**Critérios de aceitação.**

- Cada piloto tem pelo menos 10 claims, todos com timestamp, citação e ao menos uma fonte com data.
- Nenhum claim recebe status `confirmado` sem duas fontes independentes ou documento primário.
- O linter cruza os claims com a transcrição e reporta divergências.

**Riscos.** Custo de produção alto. Mitigação: manter como experimento até que o ganho seja medido em dois dossiês.

---

## 7. Roadmap

As datas são alvos propostos, não compromissos. Cada fase termina com critério de saída verificável; a fase seguinte não começa sem ele.

| Fase | Janela | Entregas | Critério de saída |
| :---: | :--- | :--- | :--- |
| **0 — Blindagem** | 31/10 a 03/11/2026 | E-02, E-03, E-01 MVP (C01–C08), E-06 v0 | Dossiê vazio reprova; R207 publica gate; R206 remonta com H2 sem patch; índice detecta R199, R198 e 144/145 |
| **1 — Reprodutibilidade** | 04/11 a 10/11/2026 | E-04, E-05, E-01 completo | Um comando produz dossiê validado; remontagem não destrutiva; `--todos` cobre pastas e planos |
| **2 — Dados completos** | 11/11 a 21/11/2026 | E-07, E-08, E-09, E-10; reauditoria de gate | R206 reproduz chat e superchats sem cálculo manual; narrativa reprovada não monta; testes verdes |
| **3 — Acervo e método** | 22/11 a 05/12/2026 | E-11, E-12 (piloto), índice legado | Fila com estado; 20 bases triadas; 51 gates rotulados; dois pilotos de claims |

**Correção operacional fora do código:** R199 precisa de módulo de narrativa próprio e remontagem para deixar de se autointitular R193. É a tarefa pendente nº 34 da fila e deve ser executada na Fase 0, com o número canônico 199.

---

## 8. Backlog priorizado

| ID | Prioridade | Esforço | Depende de | Ganho principal | Risco principal |
| :---: | :---: | :---: | :--- | :--- | :--- |
| E-01 | P0 | M | — | Selo Tier S verificável | Falso positivo de verbatim |
| E-02 | P0 | P | — | Gate visível em todo dossiê | Nenhum relevante |
| E-03 | P0 | M | — | Fim do veredito automático como conclusão | Revisão vista como post hoc |
| E-04 | P1 | P | — | Remontagem segura | Estado dessincronizado |
| E-05 | P1 | M | E-01, E-04 | Uma execução reproduzível | Acoplamento |
| E-06 | P1 | P | — | Acervo com fonte de verdade | Duplicata por título |
| E-07 | P1 | M | — | Dados normalizados e imutáveis | Mudança de métrica histórica |
| E-08 | P1 | G | E-07 | Asa B completa | Dupla contagem |
| E-09 | P2 | P | E-01 | Narrativa sem buracos | Ruído de ASR |
| E-10 | P2 | M | — | Instalação e testes | Conflito de versões |
| E-11 | P2 | M | E-06, E-07 | Acervo aproveitado | Revelar gate inadequado |
| E-12 | P3 | G | E-01, E-09 | Checagem estruturada de fatos | Custo alto |

**Sequência mínima recomendada:** E-02, E-03, E-01 (MVP), E-06, E-04. Com essas cinco, o projeto deixa de publicar dossiê oco, de esconder o gate, de coroar o ACH automático, de perder edição humana e de não saber o que tem no acervo.

---

## 9. Definição de pronto e métricas de sucesso

### 9.1 Definição de pronto de um dossiê

Um dossiê só é considerado pronto quando todas as condições abaixo são verdadeiras:

- O pipeline executa até o fim e o linter retorna exit 0, com zero falhas duras.
- Existe `manifest.json` com hashes das fontes, gate, ACH bruto e ACH revisado.
- Toda métrica agregada tem numerador, denominador, janela, filtro e hash da fonte registrados no manifesto ou no bloco de método do volume.
- O índice contém o dossiê com número, vídeo, status, gate e score.
- O Volume 03 divulga a qualidade temporal da base e, quando inválida, nomeia as conclusões não autorizadas.
- Se o ACH revisado difere do automático, os dois valores estão visíveis com justificativa.
- Não há `[PENDENTE]`, link quebrado, hash divergente ou caractere de substituição.
- Duas execuções consecutivas produzem o mesmo conteúdo, exceto o carimbo declarado.
- Nenhum arquivo original foi alterado; a custódia prova isso por hash.

### 9.2 Métricas

| Métrica | Linha de base (30/10/2026) | Meta | Como medir |
| :--- | :---: | :---: | :--- |
| Novos dossiês com gate explícito | 3 de 63 | 100% | Índice + linter C07 |
| Dossiês Tier S com falha dura | Não mensurável | 0 | Linter E-01 |
| Correções manuais de ACH após montagem | 1 (R206) | 0 | Diff entre estado gerado e publicado |
| Links quebrados e placeholders | Não auditado | 0 | C03 e C05 |
| Comandos manuais por dossiê | 4 + patches | 1 + narrativa | Log do pipeline |
| Bases coletadas sem dossiê | 193 | ≤ 173 (Top 20 triadas) | Índice e triagem |
| Acervo com numeração inconsistente | 2 casos (R199, 144/145) | 0 | `indice.py check` |
| Concordância linter × auditoria humana | Não medida | ≥ 90% em amostra de 10 | Auditoria trimestral |

---

## 10. Riscos, não-objetivos e decisões pendentes

### 10.1 Riscos

| ID | Risco | Probabilidade | Impacto | Mitigação |
| :---: | :--- | :---: | :---: | :--- |
| R1 | Linter novo reprova dossiês históricos em massa | Alta | Médio | Modo `--legacy`; corrigir apenas o que se pretende publicar |
| R2 | Verificação de hash quebra após edição manual | Média | Médio | Hash das fontes, não dos volumes; estado de geração em arquivo separado |
| R3 | Revisão de ACH ser interpretada como ajuste de conveniência | Média | Alto | Exibir os dois vereditos, com data, autor e evidências |
| R4 | Normalização mudar métricas já publicadas | Alta | Médio | Namespace novo, originais imutáveis, versão declarada no dossiê |
| R5 | Escopo crescer para reescrever o acervo | Média | Alto | Fases com critério de saída; legado apenas indexado |
| R6 | Automação criar falsa confiança | Média | Alto | Linter é filtro, não prova; amostra humana trimestral |
| R7 | Custo de implementação competir com a produção de dossiês | Média | Médio | Executar apenas a sequência mínima P0 se o tempo for curto |

### 10.2 Não-objetivos

- Não substituir o julgamento do analista por score, ACH ou heurística.
- Não usar Google Cloud, BigQuery, AWS, APIs pagas ou qualquer serviço em nuvem.
- Não reescrever os 241 relatórios planos para o padrão tríptico.
- Não alterar a nomenclatura de polos, os patches D-4 a D-7 do Motor V2 ou a contagem de vídeos.
- Não instalar `ffmpeg` ou qualquer dependência de mídia.
- Não promover artefatos de `tmp_probe/` a `scripts/` sem revisão.
- Não criar commit, push ou alteração de configuração de Git sem pedido explícito.

### 10.3 Decisões pendentes do usuário

| ID | Decisão | Opções | Recomendação |
| :---: | :--- | :--- | :--- |
| D1 | Escopo de execução | Só P0 / programa completo | Começar pela sequência mínima P0 |
| D2 | Arquivo `_teste_concat.m4s` (16,4 MB) | Mover para `dados/media/` / manter / remover | Mover, sem apagar |
| D3 | `requirements.txt` | Gerar documento / não gerar | Gerar sem instalar nada |
| D4 | R199 | Renumerar e remontar / deixar como está | Renumerar na Fase 0 |
| D5 | Política de bloqueio | Linter bloqueia publicação / apenas alerta | Bloquear em dossiê novo; alertar em legado |

---

## 11. Anexos

### Anexo A — Mapa de arquivos

| Arquivo | Papel | Ação nesta spec |
| :--- | :--- | :--- |
| [`scripts/aquisitor_v2.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/aquisitor_v2.py) | Coleta e enriquecimento | Reutilizado; ganha manifesto via E-05 |
| [`scripts/motor_forense_v2.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_forense_v2.py) | 7 camadas e gate | Ajuste de ACH em E-03; sem mudança de camadas |
| [`scripts/motor_dossie_universal.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/motor_dossie_universal.py) | Montagem tríptica | Gate, ACH, estado, caminho relativo, chat |
| [`scripts/validar_relatorio.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/validar_relatorio.py) | Linter | Reescrita em E-01 |
| [`scripts/narrativa_template.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/scripts/narrativa_template.py) | Template de narrativa | Ganha `NARRATIVA_META` em E-09 |
| `scripts/pipeline.py` | Novo orquestrador | E-05 |
| `scripts/indice.py` | Novo índice | E-06 |
| `scripts/normalizar_dados.py` | Nova normalização | E-07 |
| `scripts/doctor.py` | Novo diagnóstico | E-10 |
| `tests/` | Nova suíte | E-10 |
| `config/linter.json` | Nova configuração | E-01 |
| `dados/videos/<id>/manifest.json` | Novo manifesto | E-05 |
| `dados/indice_dossies.json` | Novo índice | E-06 |
| `INDICE_DOSSIES.md` | Índice navegável | E-06 |

### Anexo B — Schemas propostos

**Manifesto por vídeo** (`dados/videos/<id>/manifest.json`):

```json
{
  "video_id": "yW1LTKeaRGs",
  "num_dossie": "207",
  "pasta": "R207_nando_moura_cariani_51_anos_de_cadeia_yW1LTKeaRGs",
  "coletado_em": "2026-10-30T11:56:16-03:00",
  "modos": ["comments", "live_chat_replay"],
  "fontes": {
    "meta": {"caminho": "dados/meta/meta_yW1LTKeaRGs.json", "sha256": "..."},
    "comments": {"caminho": "dados/comments/comments_yW1LTKeaRGs.json", "sha256": "..."},
    "forense": {"caminho": "dados/forense/forense_yW1LTKeaRGs.json", "sha256": "..."}
  },
  "gate": {"cadencia_valida": false, "resolucao_seg": 3600, "motivo": "..."},
  "ach": {"motor": "H3 (99%)", "revisado": "H2", "justificativa": "..."},
  "validacao": {"score": 100, "tier": "S", "falhas_duras": []}
}
```

**Entrada do índice** (`dados/indice_dossies.json`):

```json
{
  "num": 207,
  "pasta": "R207_nando_moura_cariani_51_anos_de_cadeia_yW1LTKeaRGs",
  "video_id": "yW1LTKeaRGs",
  "auto_titulo": "R207",
  "status": "completo",
  "gate": "false",
  "ach_motor": "H3",
  "ach_revisado": "H3",
  "score": 100,
  "duplicata_de": null,
  "alertas": []
}
```

**Revisão de ACH** (`NARRATIVA_META["ach_revisao"]`):

```json
{
  "veredito_motor": "H3: Operação de Influência Coordenada (CIB / Astroturfing) (99%)",
  "veredito_revisado": "H2: Militância Partidária Massiva e Simétrica",
  "inconsistencias": {"H1": 3, "H2": 0, "H3": 2},
  "justificativa": "Slogans com 1,15 a 1,61 ocorrência por autor; 63,8% de autores de mensagem única; nenhum minuto com Z > 2,0; 0,16% de autores multi-script.",
  "autor": "Henrique",
  "data": "2026-10-30"
}
```

**Metadados da narrativa** (`NARRATIVA_META`):

```json
{
  "fontes": [{"url": "https://...", "consultado_em": "2026-10-28", "tipo": "reportagem"}],
  "citacoes": [{"timestamp": "00:04:04", "texto": "...", "verificada": true}],
  "gate_ack": true,
  "ach_revisao": {}
}
```

### Anexo C — Matriz de testes do linter

| Fixture | Condição | Saída esperada | Códigos |
| :--- | :--- | :---: | :--- |
| `dossie_vazio` | Dez cabeçalhos, tudo `[PENDENTE]` | Exit 1, score < 50 | C02, C03, C04, C05, C07 |
| `dossie_ok` | Dossiê sintético completo gerado por `tests/test_linter.py` | Exit 0, Tier S | Todos |
| `dossie_hash_ruim` | Meta alterada em 1 byte | Exit 1 | C04 |
| `dossie_link_quebrado` | Link para arquivo inexistente | Exit 1 | C05 |
| `dossie_sem_gate` | Remove bloco de gate de R207 | Exit 1 | C07 |
| `dossie_ach_divergente` | README H3, JSON H3, revisão H2 | Exit 1 | C08 |
| `dossie_tabela_quebrada` | Linha com 3 células em tabela de 2 | Exit 0 com alerta | C11 |
| `dossie_citacao_falsa` | Citação inexistente na transcrição | Exit 1 se > 20% | C10 |
| `legado_valido` | Relatório plano Tier A antigo | Exit 0 em `--legacy` | C06, C11 |

### Anexo D — Evidências reproduzíveis

**1. Teste adversarial do linter (30/10/2026).** Foi criada uma pasta com um único arquivo contendo dez cabeçalhos canônicos, todas as seções com `[PENDENTE]`, uma tabela, cinco timestamps, 64 caracteres `a` como hash e um link `file:///c:/nao/existe.md`. Resultado:

```
Seções Canônicas Detectadas: 10/10
Pontuação de Rigor (IGRP): 100/100 pts
Classificação: Tier S (Excelente / Padrão Ouro Canônico)
```

O fixture foi removido após o teste; a reprodução está descrita na matriz do Anexo C.

**2. Linha de base do modo `--todos`.** `python scripts/validar_relatorio.py --todos` auditou 145 relatórios planos: 2 Tier S, 1 Tier A, 20 Tier B, 122 Tier C. O comando não inclui nenhuma das 63 pastas de dossiê.

**3. Cobertura de dados dos dossiês.** Contagem sobre `relatorios/R*` e os JSONs correspondentes: 63 dossiês; 60 com JSON forense; 4 com `cadencia_valida=True`, 5 com `False` e 51 sem o campo; 60 com comentários; 6 com chat; 7 arquivos de chat e 3 de superchats em `dados/live`.

**4. Gate de R207.** `forense_yW1LTKeaRGs.json` registra resolução mediana de 3.600 s, `bucket_seg: 3600`, `cadencia_valida: false` e motivo "resolução temporal de 3600s → janelas de 1 h; cadência por minuto é inexistente". O Volume 03 publicado imprime "Nenhum pico com Z > 3,0 detectado" sem mencionar o gate.

**5. ACH de R206.** A saída automática do motor registra "H3: Operação de Influência Coordenada (CIB / Astroturfing) (99%)"; a reconciliação humana registra H1 = 3, H2 = 0, H3 = 2 e veredito H2. Os dois valores estão visíveis no Volume 03; o README foi corrigido à mão.

**6. Divergência de denominadores em R206.** Recálculo sobre os arquivos com hash de custódia confirmado: 6.918 autores de comentários; 89.642 autores de chat, dos quais 88.812 com ao menos uma mensagem não vazia; 459 em comum; união de 95.271. O dossiê publica 1.289 em comum, número incompatível com a base. Superchats: 4.892 no chat bruto, 4.159 na janela e R$ 34.676,35; `_superchats.json` com 4.882, 4.150 na janela e o mesmo valor; as 9 diferenças na janela têm valor zero.

---

*Fim do documento. Versão 1.0 — 30/10/2026.*



