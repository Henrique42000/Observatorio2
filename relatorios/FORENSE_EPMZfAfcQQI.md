# 🔬 RELATÓRIO FORENSE — `EPMZfAfcQQI`
> Gerado em: 2026-09-26 06:00:57 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **283** |
| Shannon char médio | **3.846** bits |
| Shannon palavra médio | **3.352** bits |
| Msgs sintéticas estimadas | **11** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **2** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **0** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E3: 2 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 3.3) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 11 mensagens com entropia char < 2.2 bits (4.0% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 277 |
| Pares Jaccard confirmados (J≥0.75) | 5 |
| Grupos de near-duplicates | 3 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (2):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@Leandro_21` | **1** | `30.0/100` | Militância Coordenada | None | Indisponível |
| `@IvanRibeiroize` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@leonardorodrigues5833` | 5 | 4.235 | 0% | Não |
| `@VinnyTheIgni` | 5 | 4.099 | 20% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-23 21:00:00
- **Fim:** 2026-09-26 04:00:00
- **Duração:** 3300 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 21:00 | 229 | **3.27** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*