# 🔬 RELATÓRIO FORENSE — `qXe_wPcpkg8`
> Gerado em: 2026-09-29 18:17:32 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **2,111** |
| Shannon char médio | **3.887** bits |
| Shannon palavra médio | **3.253** bits |
| Msgs sintéticas estimadas | **22** |
| Scripts coordenados (J≥0.75) | **1** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 1 frases quase-idênticas (J≥0.75) compartilhadas por até 2 a... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 4.9) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 2,045 |
| Pares Jaccard confirmados (J≥0.75) | 75 |
| Grupos de near-duplicates | 27 |
| Scripts coordenados multi-autor | 1 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 2 | 2 | `As felinas estão DESESPERADAS 😊...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (100):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@NandoMouraOficial` | **8** | `50.0/100` | Militância Coordenada | None |  |
| `@Alex-d1f5e` | **5** | `100.0/100` | Militância Coordenada | None |  |
| `@cecillyana5508` | **5** | `52.0/100` | Militância Coordenada | None |  |
| `@anap-oli-s` | **10** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@guilhermeoliveiraneves2422` | **1** | `40.0/100` | Militância Coordenada | None |  |
| `@Gorillaverde` | **1** | `50.0/100` | Militância Coordenada | None |  |
| `@vsenafx` | **1** | `57.0/100` | Militância Coordenada | None |  |
| `@artursouzika` | **3** | `63.0/100` | Militância Coordenada | None |  |
| `@bolinha12-q5t` | **1** | `84.0/100` | Militância Coordenada | None |  |
| `@brunofelipebarros` | **1** | `53.0/100` | Militância Coordenada | None |  |
| `@denysoliveira2498` | **1** | `53.0/100` | Militância Coordenada | None |  |
| `@gabrielteixeira5874` | **1** | `54.0/100` | Militância Coordenada | None |  |
| `@alysson7231` | **1** | `84.0/100` | Militância Coordenada | None |  |
| `@ionesouza2215` | **1** | `71.0/100` | Militância Coordenada | None |  |
| `@otaviosilvasouza2677` | **1** | `57.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@anap-oli-s` | 10 | 3.76 | 20% | 🚨 Sim |
| `@Tesoura1` | 10 | 3.854 | 20% | Não |
| `@cesao.v.f` | 10 | 3.699 | 30% | Não |
| `@ViniciusdeAraujoFilho` | 9 | 4.006 | 11% | Não |
| `@NandoMouraOficial` | 8 | 3.875 | 38% | 🚨 Sim |
| `@verdadeiroWolfRAC` | 8 | 4.03 | 25% | Não |
| `@lucascostadacruz3215` | 6 | 3.124 | 67% | Não |
| `@SpeedRacerBR01` | 6 | 4.069 | 17% | Não |
| `@Alex-d1f5e` | 5 | 4.359 | 0% | 🚨 Sim |
| `@cecillyana5508` | 5 | 3.346 | 60% | 🚨 Sim |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-28 19:00:00
- **Fim:** 2026-09-29 18:01:00
- **Duração:** 1381 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 21:00 | 1681 | **4.89** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*