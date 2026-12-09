# 🔬 RELATÓRIO FORENSE — `gfYjmPoLfiw`
> Gerado em: 2026-10-29 18:36:31 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **14,170** |
| Shannon char médio | **3.104** bits |
| Shannon palavra médio | **2.044** bits |
| Msgs sintéticas estimadas | **1621** |
| Scripts coordenados (J≥0.75) | **56** |
| Perfis suspeitos | **481** |
| Picos anômalos (Z>3.0) | **2** |
| TTPs DISARM detectados | **4** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 20 frases quase-idênticas (J≥0.75) compartilhadas por até 90... | ❌ I | ❌ I | ✅ C |
| E2: 6 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 481 perfis com comportamento suspeito (volume alto + single-... | ❌ I | ✅ C | ✅ C |
| E4: 2 picos anômalos (Z-score máx = 5.8) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 1621 mensagens com entropia char < 2.2 bits (13.3% do corpus... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 5 | H2: 3 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (99%)
> 56 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 6 scripts de cópia exata multi-autor

### [T0016] Flooding / Narrative Drowning — `ALTO` (77%)
> 1621 mensagens com H_char < 2.2 bits (11.4% do corpus) sugerem flooding por automação ou spam coordenado

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 481 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0042] Platform Abuse / Weaponized Moderation — `MÉDIO` (75%)
> 2 picos anômalos de tráfego (Z > 3.0) detectados, padrão típico de flooding/reporting coordenado em burst

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 12,208 |
| Pares Jaccard confirmados (J≥0.75) | 2,293 |
| Grupos de near-duplicates | 358 |
| Scripts coordenados multi-autor | 56 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 168 | 90 | `LIGA PRO NANDO...` |
| 66 | 47 | `BASED BASED BASED...` |
| 45 | 30 | `O FUTURO É GULOSO...` |
| 4 | 4 | `cadê as felinas...` |
| 4 | 4 | `Renan prantos...` |
| 3 | 3 | `missão impossível kkkkk...` |
| 3 | 3 | `MISSÃO IMPOSSÍVEL 2 (%)...` |
| 3 | 3 | `michad bolsonaro...` |
| 3 | 3 | `Renan ta ao vivo...` |
| 3 | 3 | `o canal do renan ta...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (102):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@jato_do_trap` | **2** | `43.0/100` | Militância Coordenada | None |  |
| `@BillyWest-dp2sl` | **1** | `62.0/100` | Militância Coordenada | None | Indisponível |
| `@guy-nt8xt` | **1** | `55.0/100` | Militância Coordenada | None |  |
| `@jovemhipocrita` | **26** | `58.0/100` | Militância Coordenada | None |  |
| `@Johnny_peter_lime` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@gabrielbarbosa2362` | **6** | `40.0/100` | Militância Coordenada | None | Indisponível |
| `@nathancarneiro6895` | **8** | `100.0/100` | Militância Coordenada | None |  |
| `@Samanosuke97D` | **1** | `61.0/100` | Militância Coordenada | None |  |
| `@gilvandomeireles4454` | **6** | `68.0/100` | Militância Coordenada | None |  |
| `@joaorafaeloliveira1781` | **3** | `63.0/100` | Militância Coordenada | None | Indisponível |
| `@amorosodasilvabr` | **2** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@uzielribeiro7020` | **7** | `51.0/100` | Militância Coordenada | None |  |
| `@elinaldo.ribeiro` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@RenanMendes-zd8hj` | **3** | `92.0/100` | Militância Coordenada | None |  |
| `@pedrolima8499` | **12** | `79.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@joaolobo.brazil` | 435 | 2.695 | 65% | Não |
| `@du_nai` | 83 | 2.643 | 75% | 🚨 Sim |
| `@LUTTIERO-3` | 79 | 2.795 | 65% | 🚨 Sim |
| `@Kyoshima` | 77 | 3.176 | 52% | Não |
| `@samuelmartins8707` | 74 | 2.551 | 62% | Não |
| `@kauanbr9957` | 68 | 3.498 | 41% | Não |
| `@gabrielmacedo6` | 65 | 2.804 | 75% | 🚨 Sim |
| `@PRLAX32` | 61 | 3.69 | 31% | Não |
| `@EduardoVasquetá3793` | 54 | 2.887 | 52% | Não |
| `@SrNerd` | 54 | 3.317 | 46% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal por item | **1 s** |
| Janela de agregação usada | 60 s |
| Buckets distintos | 277 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **✅ SIM** |
| Fundamento | timestamps de segundos reais (live chat / coleta fina) |

- **Início:** 2026-10-04 18:33:10
- **Fim:** 2026-10-04 23:35:43
- **Duração:** 302 minutos

**Picos Anômalos (Z > 3.0):**

| Janela | Msgs | Z-Score |
|--------|----------|---------|
| 2026-10-04 21:35 | 260 | **5.81** |
| 2026-10-04 21:39 | 258 | **5.75** |

**Distribuição por janela de min** (as 12 maiores de 277):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-10-04 21:35 | 260 | 1.83% |
| 2026-10-04 21:39 | 258 | 1.82% |
| 2026-10-04 21:31 | 159 | 1.12% |
| 2026-10-04 18:51 | 150 | 1.06% |
| 2026-10-04 21:36 | 147 | 1.04% |
| 2026-10-04 21:29 | 145 | 1.02% |
| 2026-10-04 21:30 | 144 | 1.02% |
| 2026-10-04 21:38 | 133 | 0.94% |
| 2026-10-04 21:52 | 125 | 0.88% |
| 2026-10-04 18:45 | 124 | 0.88% |
| 2026-10-04 18:48 | 120 | 0.85% |
| 2026-10-04 21:43 | 117 | 0.83% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*