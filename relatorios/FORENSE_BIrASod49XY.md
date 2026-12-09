# 🔬 RELATÓRIO FORENSE — `BIrASod49XY`
> Gerado em: 2026-09-27 08:45:25 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **1,690** |
| Shannon char médio | **3.673** bits |
| Shannon palavra médio | **3.029** bits |
| Msgs sintéticas estimadas | **80** |
| Scripts coordenados (J≥0.75) | **2** |
| Perfis suspeitos | **12** |
| Picos anômalos (Z>3.0) | **2** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 2 frases quase-idênticas (J≥0.75) compartilhadas por até 3 a... | ❌ I | ❌ I | ✅ C |
| E2: 1 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 12 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 2 picos anômalos (Z-score máx = 3.4) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 80 mensagens com entropia char < 2.2 bits (5.0% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 5 | H2: 3 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 12 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0042] Platform Abuse / Weaponized Moderation — `MÉDIO` (75%)
> 2 picos anômalos de tráfego (Z > 3.0) detectados, padrão típico de flooding/reporting coordenado em burst

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 1,602 |
| Pares Jaccard confirmados (J≥0.75) | 201 |
| Grupos de near-duplicates | 42 |
| Scripts coordenados multi-autor | 2 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 3 | 3 | `RENAN SANTOS 14...` |
| 2 | 2 | `Jaques Wagner votando em Bolsonaro kkkkk...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (3):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@JoãoVictorFerreira-v1i` | **2** | `80.0/100` | Militância Coordenada | None |  |
| `@gustavobaufleur3815` | **1** | `72.0/100` | Militância Coordenada | None |  |
| `@edwardnigh1765` | **1** | `52.0/100` | Militância Coordenada | None | Inscreveu-se em 15 de nov. de 2012 |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@Whiisz` | 12 | 3.685 | 25% | Não |
| `@SalAgosto77` | 9 | 4.39 | 0% | Não |
| `@Dantaszica` | 8 | 4.351 | 0% | Não |
| `@Gilgamesh_Kof` | 8 | 4.295 | 0% | Não |
| `@joaopauloferreirarodrigues5576` | 7 | 4.21 | 14% | Não |
| `@french_cm` | 7 | 2.371 | 86% | 🚨 Sim |
| `@BrunoRodrigues-en2pb` | 7 | 4.301 | 0% | Não |
| `@eduardofarias2603` | 6 | 3.952 | 33% | Não |
| `@CasaRoxa-b7o` | 6 | 4.196 | 33% | Não |
| `@Undefold` | 6 | 2.746 | 33% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-21 21:00:00
- **Fim:** 2026-09-27 08:34:00
- **Duração:** 7894 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 21:00 | 612 | **3.36** |
| 21:00 | 603 | **3.31** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*