# 🔬 RELATÓRIO FORENSE — `06d1PIH8sHo`
> Gerado em: 2026-09-23 15:32:28 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **51** |
| Shannon char médio | **3.779** bits |
| Shannon palavra médio | **3.421** bits |
| Msgs sintéticas estimadas | **3** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **0** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E4: 1 picos anômalos (Z-score máx = 4.4) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 3 mensagens com entropia char < 2.2 bits (6.1% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 2 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 81%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0016] Flooding / Narrative Drowning — `ALTO` (68%)
> 3 mensagens com H_char < 2.2 bits (5.9% do corpus) sugerem flooding por automação ou spam coordenado

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 49 |
| Pares Jaccard confirmados (J≥0.75) | 0 |
| Grupos de near-duplicates | 0 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (2):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@dantredogborsa7048` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@deivysonneves1` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-23 14:36:00
- **Fim:** 2026-09-23 15:31:26
- **Duração:** 55 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 15:00 | 24 | **4.44** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*