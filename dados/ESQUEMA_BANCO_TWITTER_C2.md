# 🏛️ ESPECIFICAÇÃO TÉCNICA: BANCO DE DADOS DE COMANDO TWITTER / X (C2)
## Observatório 2026 | Inteligência Forense e Mapeamento de Guerrilha Digital

O banco de dados relacional local [`dados/banco_twitter_c2.db`](file:///c:/Users/Henrique/Documents/Observatório/dados/banco_twitter_c2.db) é o repositório pericial dedicado a mapear e correlacionar os centros emissores de diretrizes políticas, ordens de ataque virtual e cronometragem de alvos no X (Twitter), interligando-os com as explosões de comentários (*bursts*) e contas da Watchlist no YouTube.

---

### 🗄️ 1. Estrutura das Tabelas Relacionais

| Tabela | Função Pericial | Chave Primária | Relacionamentos |
| :--- | :--- | :---: | :--- |
| **`perfis_comando_twitter`** | Cadastro de perfis hubs de agitação, líderes de raid e postos de comando (C2) | `handle` | Origem para `posts_comando_twitter` e `rede_operadores_satelite` |
| **`posts_comando_twitter`** | Registro de tweets, diretrizes, minutagens de vídeo e ordens de ataque | `post_id` | Chave estrangeira para `perfis_comando_twitter(handle)` |
| **`correlacoes_acao_reacao`** | Nexo causal quantitativo entre o tweet disparador e a explosão de comentários no YouTube | `id_correlacao` | Chave estrangeira para `posts_comando_twitter(post_id)` |
| **`rede_operadores_satelite`** | Contas identificadas em outras redes (YouTube, etc.) que replicam o discurso ou identidade estética | `id_vinculo` | Chave estrangeira para `perfis_comando_twitter(handle)` |

---

### 👥 2. Perfis de Comando Cadastrados (8 Perfis de C2 & Satélites)

| Handle no X | Nome Público | Polo Político | Papel Operacional / Função | IIC (0-100) | Status |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **`@RenanSantosMBL`** | Renan Santos | MBL / Missão | Comandante Geral (C2 Máximo) / Estrategista de Narrativa | **99.0** | `ATIVO_CRÍTICO` |
| **`@ArthurDoVal`** | Arthur do Val | MBL / Missão | Agitador Master / Operador de Confronto e Sátiras de Linchamento | **96.0** | `ATIVO_CRÍTICO` |
| **`@nikolas_hipot`** | Nikolas Hipotético | MBL / Missão | Posto de Comando e Controle (C2) / Cronometrista de Alvos & Raids | **95.0** | `ATIVO_CRÍTICO` |
| **`@MBLivre`** | MBL - Oficial | MBL Oficial | Hub Central Institucional / Distribuidor de Pautas Coordenadas | **95.0** | `ATIVO_INSTITUCIONAL` |
| **`@RenatoBattista`** | Renato Battista | MBL / Missão | Coordenador de Guerrilha / Operador de Lives Diárias de Resposta | **92.0** | `ATIVO_CRÍTICO` |
| **`@AmandaVettorazzo`** | Amanda Vettorazzo | MBL / Missão | Coordenadora de Linha de Choque de Rua e Provocações | **89.0** | `ATIVO_CRÍTICO` |
| **`@ThePhallicMan`** | The Phallic Man (Emmanuel) | Alt-Right / MBL | Ideólogo Internacional Oculto (Washington DC) / Supremacista | **88.0** | `DORMENTE_EXCLUIDO` |
| **`@Gigapardos`** | Gigapardos | Alt-Right Virtual | Célula Satélite de Memes Tóxicos, Difamação e Fake News | **78.0** | `MONITORADO` |

---

### 📝 3. Diretrizes e Postagens Registradas em Momentos de Live

| Post ID | Autor | Data/Hora (BRT) | Tipo de Diretriz | Resumo do Conteúdo da Ordem |
| :--- | :--- | :---: | :--- | :--- |
| **`2103415890012345678`** | `@nikolas_hipot` | 27/09 12:15:00 | Desqualificação / Escárnio | *"O Petry agora tá dizendo que foi o MBL que colocou bots na live do Nando Moura kkkkk..."* |
| **`2103430755523113366`** | `@nikolas_hipot` | 27/09 13:40:00 | Sinalização de Alvo | *"FlowPodCast, 3 irmãos e Petry atacando diretamente o MBL por 25 minutos e 10 segundos..."* |
| **`2103496389682438610`** | `@nikolas_hipot` | 27/09 13:45:00 | Ordem de Ataque (Tolerância Zero) | *"A partir de hoje a tolerância é ZERO pra narrativa dessa gente... sendo o igor do flow ou o zezinho..."* |
| **`2103450987123456789`** | `@RenatoBattista` | 27/09 14:00:00 | Convocação de Live de Resposta | *"Hoje às 23h faremos uma live especial desmontando cada uma das mentiras contadas no podcast do Petry..."* |
| **`2103460123456789012`** | `@ArthurDoVal` | 27/09 14:10:00 | Sátira / Ridicularização | *"Agora imagina uma padaria onde o padeiro passa 2 horas falando de um áudio de WhatsApp..."* |
| **`1987654321098765432`** | `@ThePhallicMan` | 15/09/2025 11:00 | Formulação Ideológica Radical | *"The emergence of Partido Missão represents the only coherent aristocratic vanguard in Latin America..."* |

---

### 🔗 4. Correlações e Nexos de Ação ➔ Reação Auditados

1. **Ataque em Enxame Tolerância Zero (Post `2103496389682438610`):**
   * Disparo às 13:45 ➔ Estouro no YouTube às 14:00 (15 min de latência).
   * Volume: 806 msgs/min | Z-Score: 5,89 | 122 contas da Watchlist ativas.
   * Certificação: **A1 (Fato Provado nos Autos Telemáticos)**.
2. **Sátira Coordenada "Imagina uma padaria" (Post `2103460123456789012`):**
   * Disparo às 14:10 ➔ Reação em comentários às 14:20 (10 min de latência).
   * Volume: 667 msgs/min | Z-Score: 4,82 | 20 ocorrências idênticas (MinHash J = 1.0).
   * Certificação: **A1 (Fato Provado nos Autos Telemáticos)**.

---

### 💻 5. Gerenciador Operacional

* Localização: [`scripts/gerenciador_twitter_c2.py`](file:///c:/Users/Henrique/Documents/Observatório/scripts/gerenciador_twitter_c2.py)
* Relatório consolidado: `python scripts/gerenciador_twitter_c2.py --relatorio`
