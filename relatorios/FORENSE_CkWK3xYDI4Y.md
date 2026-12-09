# 🔬 RELATÓRIO FORENSE — `CkWK3xYDI4Y`
> Gerado em: 2026-09-23 07:10:22 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **31,133** |
| Shannon char médio | **3.367** bits |
| Shannon palavra médio | **2.344** bits |
| Msgs sintéticas estimadas | **1791** |
| Scripts coordenados (J≥0.75) | **20** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **2** |
| TTPs DISARM detectados | **5** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 20 frases quase-idênticas (J≥0.75) compartilhadas por até 61... | ❌ I | ❌ I | ✅ C |
| E2: 20 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 2 picos anômalos (Z-score máx = 5.8) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 1791 mensagens com entropia char < 2.2 bits (6.9% do corpus)... | ❌ I | ❌ I | ✅ C |
| E6: 14 autores participam de ≥2 scripts coordenados — grafo de c... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 6 | H2: 4 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (99%)
> 20 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 20 scripts de cópia exata multi-autor

### [T0016] Flooding / Narrative Drowning — `ALTO` (68%)
> 1791 mensagens com H_char < 2.2 bits (5.8% do corpus) sugerem flooding por automação ou spam coordenado

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0038] Second Screen / Narrative Distraction — `MÉDIO` (80%)
> 14 atores aparecem em ≥2 scripts coordenados simultaneamente, sugerindo operação de segunda tela ou dispersão de pauta

### [T0042] Platform Abuse / Weaponized Moderation — `MÉDIO` (75%)
> 2 picos anômalos de tráfego (Z > 3.0) detectados, padrão típico de flooding/reporting coordenado em burst

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 25,971 |
| Pares Jaccard confirmados (J≥0.75) | 4,494 |
| Grupos de near-duplicates | 926 |
| Scripts coordenados multi-autor | 20 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 73 | 61 | `mentiroso...` |
| 110 | 52 | `Renan Santos 14...` |
| 46 | 38 | `Chora felinas ...` |
| 64 | 35 | `VOCÊ VAI QUERER SIM...` |
| 57 | 34 | `renan jack...` |
| 40 | 27 | `:face-blue-smiling::face-blue-smiling::face-blue-smiling::fa...` |
| 51 | 25 | `:face-green-smiling::face-green-smiling:...` |
| 54 | 25 | `VAI QUERER SIM...` |
| 20 | 19 | `Calma felinas 3%🤏🏻🤭...` |
| 22 | 17 | `VOCE VAI QUERER SIM! 
SIM, SIM, SIM!...` |

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-23 00:00:00
- **Fim:** 2026-09-23 05:36:08
- **Duração:** 336 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 00:00 | 883 | **5.77** |
| 01:00 | 602 | **3.84** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*