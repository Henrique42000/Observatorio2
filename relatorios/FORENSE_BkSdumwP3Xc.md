# 🔬 RELATÓRIO FORENSE — `BkSdumwP3Xc`
> Gerado em: 2026-09-27 04:32:31 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **609** |
| Shannon char médio | **3.662** bits |
| Shannon palavra médio | **2.788** bits |
| Msgs sintéticas estimadas | **20** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **6** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E3: 6 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 3.1) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 20 mensagens com entropia char < 2.2 bits (3.5% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `ALTO` (89%)
> 6 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 575 |
| Pares Jaccard confirmados (J≥0.75) | 96 |
| Grupos de near-duplicates | 12 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (1):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@AnônimoBotafoguense` | **1** | `65.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@magomistico562` | 7 | 3.999 | 0% | Não |
| `@regesreinaldogoncalves` | 5 | 3.394 | 60% | Não |
| `@gabrielkosiba1928` | 5 | 4.187 | 0% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-26 18:00:00
- **Fim:** 2026-09-27 04:00:00
- **Duração:** 600 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 19:00 | 421 | **3.12** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*