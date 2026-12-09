# 🔬 RELATÓRIO FORENSE — `zuWcADtTsAQ`
> Gerado em: 2026-09-23 07:10:34 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **2,229** |
| Shannon char médio | **3.91** bits |
| Shannon palavra médio | **3.261** bits |
| Msgs sintéticas estimadas | **36** |
| Scripts coordenados (J≥0.75) | **3** |
| Perfis suspeitos | **5** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 3 frases quase-idênticas (J≥0.75) compartilhadas por até 2 a... | ❌ I | ❌ I | ✅ C |
| E3: 5 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 3.1) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `ALTO` (79%)
> 3 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 0 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `ALTO` (85%)
> 5 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 2,194 |
| Pares Jaccard confirmados (J≥0.75) | 154 |
| Grupos de near-duplicates | 25 |
| Scripts coordenados multi-autor | 3 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 2 | 2 | `Alexandre de Moraes, né?...` |
| 3 | 1 | `POVO NAS RUAS A FAVOR DE MORAES E POLICIA FEDERAL JA!...` |
| 2 | 1 | `ANDREI PRENDEU O VORCARO E O MENDONÇA NÃO GOSTOU KKKKKKKKKKK...` |

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-08 15:00:00
- **Fim:** 2026-09-09 02:38:00
- **Duração:** 698 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 16:00 | 926 | **3.12** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*