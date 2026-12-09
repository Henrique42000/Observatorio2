# 🔬 RELATÓRIO FORENSE — `VJAEdd40mW0`
> Gerado em: 2026-10-04 07:47:20 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **1,046** |
| Shannon char médio | **3.991** bits |
| Shannon palavra médio | **3.639** bits |
| Msgs sintéticas estimadas | **7** |
| Scripts coordenados (J≥0.75) | **2** |
| Perfis suspeitos | **8** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 2 frases quase-idênticas (J≥0.75) compartilhadas por até 1 a... | ❌ I | ❌ I | ✅ C |
| E3: 8 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 3.1) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (97%)
> 8 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 1,036 |
| Pares Jaccard confirmados (J≥0.75) | 9 |
| Grupos de near-duplicates | 9 |
| Scripts coordenados multi-autor | 2 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 2 | 1 | `Mano MBL nunca verá meu voto nunca jamais...` |
| 2 | 1 | `​ @tsutze5254  Nao
Fascismo é quando o Renan Santos quer mat...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (22):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@PELOPES-x2n` | **1** | `75.0/100` | Militância Coordenada | None |  |
| `@hjyd-p9k` | **2** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@bananaefeijoada` | **2** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@strongf5` | **1** | `72.0/100` | Militância Coordenada | None |  |
| `@VictorSnake718` | **2** | `52.0/100` | Militância Coordenada | None |  |
| `@miltonscire1978` | **1** | `100.0/100` | Militância Coordenada | None |  |
| `@helderoliveira1021` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@JoãoVictorFerreira-v1i` | **2** | `80.0/100` | Militância Coordenada | None |  |
| `@Principe_vegeta157` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@leandrodeveloper2162` | **1** | `51.0/100` | Militância Coordenada | None |  |
| `@leonardorodrigues6125` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@stephaniematos404` | **1** | `52.0/100` | Militância Coordenada | None |  |
| `@LucreziaCacciatore` | **2** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@FARIASGARAGEG2` | **1** | `31.0/100` | Militância Coordenada | None | Indisponível |
| `@Gabrielhov` | **1** | `59.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@tsutze5254` | 18 | 4.122 | 0% | Não |
| `@pedrolucio5490` | 15 | 4.371 | 0% | Não |
| `@Kesebel` | 10 | 4.207 | 10% | Não |
| `@doriangrayest` | 10 | 4.172 | 0% | Não |
| `@porfiriodev` | 8 | 4.377 | 0% | Não |
| `@LEduardoP.deOliveira` | 7 | 3.895 | 14% | Não |
| `@freud410` | 7 | 4.079 | 0% | Não |
| `@patricklourenco5459` | 7 | 4.587 | 0% | Não |
| `@nick_9909` | 7 | 4.317 | 0% | 🚨 Sim |
| `@estudioestudo4615` | 6 | 3.729 | 17% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-29 21:00:00
- **Fim:** 2026-10-03 23:00:00
- **Duração:** 5880 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 21:00 | 898 | **3.14** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*