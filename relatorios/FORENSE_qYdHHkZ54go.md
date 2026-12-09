# 🔬 RELATÓRIO FORENSE — `qYdHHkZ54go`
> Gerado em: 2026-09-23 07:11:13 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **670** |
| Shannon char médio | **3.745** bits |
| Shannon palavra médio | **3.347** bits |
| Msgs sintéticas estimadas | **30** |
| Scripts coordenados (J≥0.75) | **2** |
| Perfis suspeitos | **4** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 2 frases quase-idênticas (J≥0.75) compartilhadas por até 1 a... | ❌ I | ❌ I | ✅ C |
| E3: 4 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 3.6) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 30 mensagens com entropia char < 2.2 bits (4.7% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 4 | H2: 2 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `ALTO` (81%)
> 4 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 644 |
| Pares Jaccard confirmados (J≥0.75) | 40 |
| Grupos de near-duplicates | 6 |
| Scripts coordenados multi-autor | 2 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 2 | 1 | `O futuro é Glorioso, 14!...` |
| 2 | 1 | `Renan Santos 14 para presidente!...` |

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-08-30 21:00:00
- **Fim:** 2026-09-01 10:43:00
- **Duração:** 2263 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 21:00 | 334 | **3.64** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*