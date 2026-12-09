# 🔬 RELATÓRIO FORENSE — `xeCOf3kehA8`
> Gerado em: 2026-09-23 13:53:26 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **848** |
| Shannon char médio | **3.774** bits |
| Shannon palavra médio | **3.291** bits |
| Msgs sintéticas estimadas | **29** |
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
| E4: 1 picos anômalos (Z-score máx = 7.6) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 29 mensagens com entropia char < 2.2 bits (3.5% do corpus)... | ❌ I | ❌ I | ✅ C |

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
| Textos analisados | 818 |
| Pares Jaccard confirmados (J≥0.75) | 69 |
| Grupos de near-duplicates | 13 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (20):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@RicCG87` | **1** | `25.0/100` | Militância Coordenada | None | Indisponível |
| `@guilherme_pato` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@carolpd20` | **7** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@LucreziaCacciatore` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@ravi6759` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@amBIULAivabou` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@0KenkaBanchou0` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@bntrezecodm` | **2** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@EfsunDoVelhoTestamento` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@Meoow05` | **3** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@jaderZK` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@ShinBR` | **1** | `25.0/100` | Militância Coordenada | None | Indisponível |
| `@gabrielalvesjacques` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@Luiz-m7j3j` | **1** | `40.0/100` | Militância Coordenada | None | Indisponível |
| `@Peter65000-t` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@NandoMouraOficial` | 8 | 3.687 | 12% | Não |
| `@carolpd20` | 7 | 3.43 | 71% | 🚨 Sim |
| `@carolinecaldeira6318` | 6 | 4.316 | 0% | Não |
| `@reebotmind3327` | 5 | 4.282 | 0% | Não |
| `@JoãoVictorFerreira-v1i` | 5 | 3.997 | 0% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-23 12:54:00
- **Fim:** 2026-09-23 13:52:11
- **Duração:** 58 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 13:00 | 605 | **7.61** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*