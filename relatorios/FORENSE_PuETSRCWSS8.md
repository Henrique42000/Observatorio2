# 🔬 RELATÓRIO FORENSE — `PuETSRCWSS8`
> Gerado em: 2026-09-23 07:10:45 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **1,581** |
| Shannon char médio | **3.711** bits |
| Shannon palavra médio | **2.849** bits |
| Msgs sintéticas estimadas | **50** |
| Scripts coordenados (J≥0.75) | **10** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 10 frases quase-idênticas (J≥0.75) compartilhadas por até 18... | ❌ I | ❌ I | ✅ C |
| E2: 4 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E5: 50 mensagens com entropia char < 2.2 bits (3.4% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 4 | H2: 3 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (99%)
> 10 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 4 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 1,473 |
| Pares Jaccard confirmados (J≥0.75) | 196 |
| Grupos de near-duplicates | 26 |
| Scripts coordenados multi-autor | 10 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 20 | 18 | `Flávio Bolsonaro 🇧🇷🇧🇷🇧🇷2️⃣2️⃣🙏🙏🙏...` |
| 13 | 13 | `Flávio Bolsonaro presidente...` |
| 4 | 4 | `Fora lula...` |
| 3 | 3 | `Flavio bolsonaro 22...` |
| 3 | 3 | `Renan Santos 14...` |
| 2 | 2 | `Lula 2026🎉🎉🎉🎉...` |
| 2 | 2 | `Lula reeleito...` |
| 2 | 2 | `Flávio Bolsonaro no primeiro turno 22...` |
| 2 | 1 | `FLÁVIO BOLSOMASTER IRMÃO DO VORCARO.
💰💰💰💰💰💰💰💰💰💰💰💰💰💰💰💰...` |
| 2 | 1 | `Lula levou um monte de folha e nem podia...` |

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-08-29 21:00:00
- **Fim:** 2026-09-03 21:00:00
- **Duração:** 7200 minutos

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*