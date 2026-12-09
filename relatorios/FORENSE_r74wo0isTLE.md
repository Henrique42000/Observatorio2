# 🔬 RELATÓRIO FORENSE — `r74wo0isTLE`
> Gerado em: 2026-09-23 07:09:18 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **4,101** |
| Shannon char médio | **3.808** bits |
| Shannon palavra médio | **3.103** bits |
| Msgs sintéticas estimadas | **90** |
| Scripts coordenados (J≥0.75) | **20** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 20 frases quase-idênticas (J≥0.75) compartilhadas por até 20... | ❌ I | ❌ I | ✅ C |
| E2: 3 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 4.6) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 4 | H2: 2 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (99%)
> 20 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 3 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 3,919 |
| Pares Jaccard confirmados (J≥0.75) | 478 |
| Grupos de near-duplicates | 70 |
| Scripts coordenados multi-autor | 20 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 34 | 20 | `Flávio Bolsonaro 2026🙌🙌🙌🙌🙌🙌🙌...` |
| 16 | 16 | `Flávio Bolsonaro presidente 22...` |
| 4 | 4 | `22 FLÁVIO BOLSONARO PRESIDENTE DO BRASIL - 2026...` |
| 3 | 3 | `Lula presidente...` |
| 3 | 3 | `tá de parabéns Flávio bolsonaro...` |
| 2 | 2 | `Flávio Bolsonaro 2026 Presidente 🙌🙌🙌🙌🙌🙌🙌🙌...` |
| 3 | 2 | `Lula no primeiro turno...` |
| 2 | 2 | `LULA 13 ❤️🇧🇷...` |
| 2 | 2 | `RENAN SANTOS 14...` |
| 2 | 2 | `Esse é meu presidente.  Flávio Bolsonaro.   2026...` |

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-08-29 21:00:00
- **Fim:** 2026-09-01 10:49:00
- **Duração:** 3709 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 21:00 | 3104 | **4.58** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*