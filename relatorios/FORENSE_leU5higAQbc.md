# 🔬 RELATÓRIO FORENSE — `leU5higAQbc`
> Gerado em: 2026-09-23 07:10:29 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **2,273** |
| Shannon char médio | **3.852** bits |
| Shannon palavra médio | **3.267** bits |
| Msgs sintéticas estimadas | **40** |
| Scripts coordenados (J≥0.75) | **2** |
| Perfis suspeitos | **8** |
| Picos anômalos (Z>3.0) | **2** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 2 frases quase-idênticas (J≥0.75) compartilhadas por até 4 a... | ❌ I | ❌ I | ✅ C |
| E3: 8 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 2 picos anômalos (Z-score máx = 5.7) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (97%)
> 8 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0042] Platform Abuse / Weaponized Moderation — `MÉDIO` (75%)
> 2 picos anômalos de tráfego (Z > 3.0) detectados, padrão típico de flooding/reporting coordenado em burst

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 2,154 |
| Pares Jaccard confirmados (J≥0.75) | 100 |
| Grupos de near-duplicates | 24 |
| Scripts coordenados multi-autor | 2 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 4 | 4 | `VOCÊ VAI QUERER SIM......` |
| 3 | 3 | `Acabou pro MBL 😂😂😂😂😂😂...` |

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-21 12:00:00
- **Fim:** 2026-09-21 17:20:00
- **Duração:** 320 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 13:00 | 747 | **5.65** |
| 14:00 | 515 | **3.81** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*