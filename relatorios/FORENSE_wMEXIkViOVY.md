# 🔬 RELATÓRIO FORENSE — `wMEXIkViOVY`
> Gerado em: 2026-09-23 07:10:41 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **2,117** |
| Shannon char médio | **3.959** bits |
| Shannon palavra médio | **3.495** bits |
| Msgs sintéticas estimadas | **35** |
| Scripts coordenados (J≥0.75) | **5** |
| Perfis suspeitos | **6** |
| Picos anômalos (Z>3.0) | **2** |
| TTPs DISARM detectados | **3** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 5 frases quase-idênticas (J≥0.75) compartilhadas por até 2 a... | ❌ I | ❌ I | ✅ C |
| E3: 6 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 2 picos anômalos (Z-score máx = 5.8) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `ALTO` (85%)
> 5 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 0 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `ALTO` (89%)
> 6 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0042] Platform Abuse / Weaponized Moderation — `MÉDIO` (75%)
> 2 picos anômalos de tráfego (Z > 3.0) detectados, padrão típico de flooding/reporting coordenado em burst

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 2,003 |
| Pares Jaccard confirmados (J≥0.75) | 41 |
| Grupos de near-duplicates | 25 |
| Scripts coordenados multi-autor | 5 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 2 | 2 | `A bomba do MBL contra o Nando era um estalinho de festa juni...` |
| 2 | 2 | ` @KauãDuningham  Ele distorce tudo que é dito!! É um ególatr...` |
| 2 | 2 | `Isso é o que mais me enoja no MBL, um monte de torcedor de p...` |
| 2 | 1 | ` @luismendes2000-pg  eu assisti meu caro e eu acompanho o MB...` |
| 17 | 1 | `PL DO MENSALÃO JUNTO COM LULA...` |

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-22 23:00:00
- **Fim:** 2026-09-23 06:09:00
- **Duração:** 429 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 00:00 | 790 | **5.82** |
| 23:00 | 453 | **3.21** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*