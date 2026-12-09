# 🔬 RELATÓRIO FORENSE — `bNo4QpWFKr0`
> Gerado em: 2026-10-04 10:49:52 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **3,092** |
| Shannon char médio | **4.024** bits |
| Shannon palavra médio | **3.8** bits |
| Msgs sintéticas estimadas | **33** |
| Scripts coordenados (J≥0.75) | **9** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 9 frases quase-idênticas (J≥0.75) compartilhadas por até 3 a... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 2 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 81%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (97%)
> 9 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 0 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 2,990 |
| Pares Jaccard confirmados (J≥0.75) | 99 |
| Grupos de near-duplicates | 32 |
| Scripts coordenados multi-autor | 9 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 3 | 3 | `Dito isso, é Renan Santos #14...` |
| 2 | 2 | `Renan Santos 14...` |
| 2 | 2 | `Dito isso, o futuro é glorioso! 🟨⬛⬜ 🐆🐆14...` |
| 2 | 2 | `Bem vindo a Missão...` |
| 2 | 1 | `Você é militante do missão?
Topa fazer uma entrevista por te...` |
| 6 | 1 | `Tá, tá certo, Dito isso Renan Santos Presidente 1️⃣4️⃣ O fut...` |
| 4 | 1 | `Tá, Dito isso Renan Santos Presidente 1️⃣4️⃣🐆🐆🐆🐆🐆🐆🐆🐆...` |
| 2 | 1 | `​ @iris_belletti 
Teu filho é nosso!
Podem se debater
Mas a ...` |
| 3 | 1 | ` @rodrigocfguedes  Ele não citou que o MBL saiu de perto do ...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (43):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@jpbrilhante5373` | **1** | `72.0/100` | Militância Coordenada | None |  |
| `@marceloguerrastib` | **1** | `57.0/100` | Militância Coordenada | None |  |
| `@Aprimeiraeaultima` | **2** | `75.0/100` | Militância Coordenada | None | Indisponível |
| `@EfsunDoVelhoTestamento` | **1** | `50.0/100` | Militância Coordenada | None | Indisponível |
| `@cinnamonsoolr` | **2** | `53.0/100` | Militância Coordenada | None |  |
| `@Luiz-m7j3j` | **1** | `82.0/100` | Militância Coordenada | None | Indisponível |
| `@celes8858` | **2** | `40.0/100` | Militância Coordenada | None |  |
| `@OLLEMSOCRAM` | **1** | `68.0/100` | Militância Coordenada | None |  |
| `@jackmatheus` | **2** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@Bananananicavlog` | **7** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@carolpd20` | **10** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@VictorPrimo` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@Rafael_santos3` | **5** | `50.0/100` | Militância Coordenada | None |  |
| `@dreyneg4937` | **1** | `64.0/100` | Militância Coordenada | None |  |
| `@Matheus-h2s1h` | **6** | `53.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@Normose_` | 75 | 3.795 | 17% | Não |
| `@knirvy2` | 24 | 4.355 | 0% | Não |
| `@lakaluy` | 23 | 4.212 | 9% | Não |
| `@anaclaudiadealmeida2594` | 22 | 4.422 | 0% | Não |
| `@questione-sem-medo` | 20 | 4.243 | 0% | Não |
| `@falaveve9465` | 19 | 3.811 | 26% | 🚨 Sim |
| `@victorfernando2333` | 18 | 3.804 | 22% | Não |
| `@MordyDeep` | 17 | 4.081 | 6% | Não |
| `@Alucard-Barcadi` | 17 | 4.037 | 6% | 🚨 Sim |
| `@douglasprado9418` | 17 | 4.064 | 12% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal por item | **86400 s** |
| Janela de agregação usada | 86400 s |
| Buckets distintos | 5 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **🟥 NÃO** |
| Fundamento | resolução temporal de 86400s → janelas de 24 h; cadência por minuto é inexistente |

> ⚠️ **Cadência suprimida nesta base.** Os timestamps não distinguem minutos, logo nenhum pico Z nesta seção mede tráfego — mede a granularidade do tempo relativo entregue pela fonte. A Regra 4 do Tier S (sincronização fala↔chat segundo a segundo) é **inaplicável** e nenhuma inferência de CIB pode apoiar-se em ritmo de envio.

- **Início:** 2026-09-29 22:49:25
- **Fim:** 2026-10-04 10:47:55
- **Duração:** 6478 minutos

**Distribuição por janela de dia** (as 5 maiores de 5):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-09-29 | 1870 | 60.48% |
| 2026-09-30 | 550 | 17.79% |
| 2026-10-02 | 343 | 11.09% |
| 2026-10-01 | 210 | 6.79% |
| 2026-10-03 | 119 | 3.85% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*