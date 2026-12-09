# 🔬 RELATÓRIO FORENSE — `8aHr3I91XVU`
> Gerado em: 2026-10-01 12:47:39 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **2,000** |
| Shannon char médio | **4.025** bits |
| Shannon palavra médio | **3.854** bits |
| Msgs sintéticas estimadas | **14** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **3** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H2: Militância Emocional Sem Coordenação Central** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 3 picos anômalos (Z-score máx = 4.2) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 2 | H2: 0 | H3: 0

**🏆 Hipótese Vencedora:** H2: Militância Emocional Sem Coordenação Central

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0042] Platform Abuse / Weaponized Moderation — `MÉDIO` (75%)
> 3 picos anômalos de tráfego (Z > 3.0) detectados, padrão típico de flooding/reporting coordenado em burst

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 1,964 |
| Pares Jaccard confirmados (J≥0.75) | 26 |
| Grupos de near-duplicates | 8 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (94):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@Principe_vegeta157` | **6** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@elvissantos3821` | **2** | `57.0/100` | Militância Coordenada | None |  |
| `@edufreitas6530` | **1** | `50.0/100` | Militância Coordenada | None |  |
| `@Gaxinin` | **1** | `40.0/100` | Militância Coordenada | None | Inscreveu-se em 9 de dez. de 2025 |
| `@IllustriousUnknown416` | **2** | `78.0/100` | Militância Coordenada | None | Indisponível |
| `@fabioibafabio` | **1** | `59.0/100` | Militância Coordenada | None |  |
| `@Fabriciooberon` | **1** | `69.0/100` | Militância Coordenada | None |  |
| `@danilocavalcanti3564` | **3** | `77.0/100` | Militância Coordenada | None | Indisponível |
| `@DJpaman` | **3** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@bimgandaia9529` | **1** | `95.0/100` | Militância Coordenada | None | Indisponível |
| `@simao1902` | **3** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@dan_alighieri` | **1** | `56.0/100` | Militância Coordenada | None | Inscreveu-se em 14 de mar. de 2015 |
| `@jscolb` | **6** | `65.0/100` | Militância Coordenada | None | Indisponível |
| `@vnc428` | **1** | `66.0/100` | Militância Coordenada | None |  |
| `@ivonelphantomlord2989` | **1** | `54.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@djsantosfalcao6401` | 13 | 3.666 | 38% | Não |
| `@saulocavalcante7558` | 12 | 4.162 | 0% | Não |
| `@gustavoenrique3377` | 12 | 4.29 | 0% | 🚨 Sim |
| `@NEStalgia` | 11 | 4.223 | 0% | 🚨 Sim |
| `@CanalRemovido` | 10 | 3.754 | 20% | Não |
| `@tgamer-rl2fz` | 10 | 4.005 | 0% | Não |
| `@carolinecaldeira6318` | 10 | 4.172 | 0% | 🚨 Sim |
| `@GuilhermeGarcia100` | 10 | 3.667 | 10% | Não |
| `@kyler_hs` | 9 | 2.393 | 67% | Não |
| `@NinjaGaiden-z7t` | 9 | 4.205 | 11% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-10-01 06:00:00
- **Fim:** 2026-10-01 12:45:11
- **Duração:** 405 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 12:00 | 361 | **4.24** |
| 11:00 | 325 | **3.78** |
| 10:00 | 323 | **3.75** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*