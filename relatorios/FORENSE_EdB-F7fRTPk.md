# 🔬 RELATÓRIO FORENSE — `EdB-F7fRTPk`
> Gerado em: 2026-09-24 21:33:12 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **217** |
| Shannon char médio | **3.779** bits |
| Shannon palavra médio | **3.144** bits |
| Msgs sintéticas estimadas | **9** |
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
| E4: 1 picos anômalos (Z-score máx = 4.8) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 9 mensagens com entropia char < 2.2 bits (4.3% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 209 |
| Pares Jaccard confirmados (J≥0.75) | 3 |
| Grupos de near-duplicates | 1 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (7):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@jaderZK` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@vish5465` | **1** | `25.0/100` | Militância Coordenada | None | Indisponível |
| `@karambadodox` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@deivysonneves1` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@thibarreto0103` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@victorartuzi` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@edilaniobarbosa3488` | **1** | `51.0/100` | Militância Coordenada | None | Inscreveu-se em 15 de mar. de 2016 |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@aninhaXibiu-h9o` | 9 | 3.63 | 33% | Não |
| `@perrykkjj` | 5 | 3.228 | 20% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-15 00:00:00
- **Fim:** 2026-09-15 02:08:00
- **Duração:** 128 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 01:00 | 113 | **4.79** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*