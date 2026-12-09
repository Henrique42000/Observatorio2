# 🔬 RELATÓRIO FORENSE — `snjkrNF-aIU`
> Gerado em: 2026-09-23 07:09:30 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **3,462** |
| Shannon char médio | **3.801** bits |
| Shannon palavra médio | **3.083** bits |
| Msgs sintéticas estimadas | **55** |
| Scripts coordenados (J≥0.75) | **20** |
| Perfis suspeitos | **18** |
| Picos anômalos (Z>3.0) | **3** |
| TTPs DISARM detectados | **3** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 20 frases quase-idênticas (J≥0.75) compartilhadas por até 61... | ❌ I | ❌ I | ✅ C |
| E2: 4 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 18 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 3 picos anômalos (Z-score máx = 4.5) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 4 | H2: 2 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (99%)
> 20 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 4 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 18 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0042] Platform Abuse / Weaponized Moderation — `MÉDIO` (75%)
> 3 picos anômalos de tráfego (Z > 3.0) detectados, padrão típico de flooding/reporting coordenado em burst

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 3,185 |
| Pares Jaccard confirmados (J≥0.75) | 936 |
| Grupos de near-duplicates | 74 |
| Scripts coordenados multi-autor | 20 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 62 | 61 | `O futuro é glorioso...` |
| 16 | 16 | `Renan Santos 14 14 14 14 14 14 14 14 14 14
🐆🐆🐆🐆🐆🐆🐆...` |
| 13 | 13 | `Renan Santos Presidente 14 ⬜️🟨⬛️...` |
| 13 | 13 | `A melhor entrevista do Renan é sempre a próxima....` |
| 8 | 7 | `Renan 14 🇧🇷...` |
| 6 | 6 | `O melhor candidato é 14...` |
| 5 | 5 | `É Renan ou NADA...` |
| 5 | 5 | `Bora Renan...` |
| 4 | 4 | `14 🐆🇧🇷 14 🐆🇧🇷 14 🐆🇧🇷...` |
| 4 | 4 | `Renan santos 1️⃣4️⃣🇧🇷🟨⬛...` |

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-03 22:00:00
- **Fim:** 2026-09-04 12:13:07
- **Duração:** 853 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 00:00 | 528 | **4.48** |
| 23:00 | 470 | **3.94** |
| 01:00 | 373 | **3.03** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*