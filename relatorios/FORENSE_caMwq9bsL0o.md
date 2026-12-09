# 🔬 RELATÓRIO FORENSE — `caMwq9bsL0o`
> Gerado em: 2026-09-25 03:34:33 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **306** |
| Shannon char médio | **4.071** bits |
| Shannon palavra médio | **3.89** bits |
| Msgs sintéticas estimadas | **3** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **9** |
| Picos anômalos (Z>3.0) | **2** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H2: Militância Emocional Sem Coordenação Central** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E3: 9 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 2 picos anômalos (Z-score máx = 3.5) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 2 | H2: 0 | H3: 0

**🏆 Hipótese Vencedora:** H2: Militância Emocional Sem Coordenação Central

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 9 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0042] Platform Abuse / Weaponized Moderation — `MÉDIO` (75%)
> 2 picos anômalos de tráfego (Z > 3.0) detectados, padrão típico de flooding/reporting coordenado em burst

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 300 |
| Pares Jaccard confirmados (J≥0.75) | 3 |
| Grupos de near-duplicates | 3 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (10):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@empreendedordanet7100` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@elizianenogueira179` | **7** | `65.0/100` | Militância Coordenada | None | Inscreveu-se em 21 de abr. de 2020 |
| `@HenriqueDihh` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@renanbertolini2446` | **3** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@victorartuzi` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@simao1902` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@MatheusColt1` | **6** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@FMID1313` | **3** | `30.0/100` | Militância Coordenada | None | Indisponível |
| `@danilocavalcanti3564` | **3** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@murillophillipe4223` | **2** | `15.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@gustavoenrique3377` | 17 | 4.315 | 0% | Não |
| `@tiago-brandao` | 13 | 4.105 | 15% | Não |
| `@erikapretel8568` | 10 | 4.049 | 10% | Não |
| `@elizianenogueira179` | 7 | 4.172 | 0% | 🚨 Sim |
| `@MatGs-d5l` | 6 | 3.513 | 33% | Não |
| `@academiadekonohaoficial` | 6 | 4.548 | 0% | Não |
| `@alancorrea6772` | 6 | 4.198 | 17% | Não |
| `@MatheusColt1` | 6 | 3.828 | 33% | 🚨 Sim |
| `@Gabriel-uh4ek` | 6 | 3.594 | 17% | Não |
| `@otaviosilvasouza2677` | 5 | 4.376 | 0% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-25 00:00:00
- **Fim:** 2026-09-25 03:32:00
- **Duração:** 212 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 01:00 | 93 | **3.47** |
| 00:00 | 82 | **3.01** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*