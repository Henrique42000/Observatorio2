# 🔬 RELATÓRIO FORENSE — `Zunc_Wufn4Q`
> Gerado em: 2026-09-23 07:11:08 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **908** |
| Shannon char médio | **3.794** bits |
| Shannon palavra médio | **3.241** bits |
| Msgs sintéticas estimadas | **34** |
| Scripts coordenados (J≥0.75) | **1** |
| Perfis suspeitos | **5** |
| Picos anômalos (Z>3.0) | **2** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 1 frases quase-idênticas (J≥0.75) compartilhadas por até 1 a... | ❌ I | ❌ I | ✅ C |
| E3: 5 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 2 picos anômalos (Z-score máx = 3.8) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 34 mensagens com entropia char < 2.2 bits (3.9% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 4 | H2: 2 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `ALTO` (85%)
> 5 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0042] Platform Abuse / Weaponized Moderation — `MÉDIO` (75%)
> 2 picos anômalos de tráfego (Z > 3.0) detectados, padrão típico de flooding/reporting coordenado em burst

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 873 |
| Pares Jaccard confirmados (J≥0.75) | 51 |
| Grupos de near-duplicates | 10 |
| Scripts coordenados multi-autor | 1 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 3 | 1 | `​​ @SlowHourClub O Renan contou muita coisa sobre os planos ...` |

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-18 19:00:00
- **Fim:** 2026-09-19 00:38:14
- **Duração:** 338 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 20:00 | 208 | **3.77** |
| 19:00 | 187 | **3.35** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*