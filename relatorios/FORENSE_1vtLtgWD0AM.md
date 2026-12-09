# 🔬 RELATÓRIO FORENSE — `1vtLtgWD0AM`
> Gerado em: 2026-09-23 07:09:48 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **2,607** |
| Shannon char médio | **3.859** bits |
| Shannon palavra médio | **3.172** bits |
| Msgs sintéticas estimadas | **31** |
| Scripts coordenados (J≥0.75) | **7** |
| Perfis suspeitos | **3** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 7 frases quase-idênticas (J≥0.75) compartilhadas por até 28 ... | ❌ I | ❌ I | ✅ C |
| E3: 3 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 7.6) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (91%)
> 7 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 0 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `ALTO` (77%)
> 3 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 2,552 |
| Pares Jaccard confirmados (J≥0.75) | 167 |
| Grupos de near-duplicates | 30 |
| Scripts coordenados multi-autor | 7 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 28 | 28 | `O poste mijando no cachorro....` |
| 3 | 3 | `O Moraes tem que ser preso...` |
| 3 | 3 | `Fora Moraes...` |
| 2 | 2 | `Esse Moraes é uma piada...` |
| 4 | 1 | `o Mendonça se reuniu secretamente com o Vorcaro vcs vão pedi...` |
| 3 | 1 | `Lula foi eleito por Banqueiros/Judx que controlam a Globo.
...` |
| 2 | 1 | `Moraes e a quadrilha dele entrou em um jogo que não tem como...` |

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-03 22:00:00
- **Fim:** 2026-09-03 23:34:00
- **Duração:** 94 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 23:00 | 1581 | **7.63** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*