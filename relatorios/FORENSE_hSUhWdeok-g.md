# 🔬 RELATÓRIO FORENSE — `hSUhWdeok-g`
> Gerado em: 2026-09-26 03:19:11 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **2,191** |
| Shannon char médio | **3.789** bits |
| Shannon palavra médio | **2.941** bits |
| Msgs sintéticas estimadas | **60** |
| Scripts coordenados (J≥0.75) | **19** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 19 frases quase-idênticas (J≥0.75) compartilhadas por até 2 ... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 3.4) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (99%)
> 19 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 0 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 2,079 |
| Pares Jaccard confirmados (J≥0.75) | 107 |
| Grupos de near-duplicates | 44 |
| Scripts coordenados multi-autor | 19 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 2 | 2 | `renan santos 14...` |
| 2 | 1 | `lula e flavio forçaram a globo a remover o renan do debate, ...` |
| 9 | 1 | `fora Flávio rachadinha e lula mensaleiro petroleiro...` |
| 2 | 1 | `CADÊ O NAMORADO :love_letter: DO RENAN?...` |
| 3 | 1 | `DIA 4 DE OUTUBRO, RENAN 27%...` |
| 6 | 1 | `FORA LULA, FORA FLÁVIO RACHADA, FORA MORAES, FORA TOFFOLI, F...` |
| 2 | 1 | `Voce vai querer sim!...` |
| 4 | 1 | `Renan Renan fiz merda...` |
| 86 | 1 | `NANDO MOURA TEM RAZÃO, GLOBO INVESTIGUE O MISSAO:hand-pink-w...` |
| 20 | 1 | `Massa D++++++ a participação de vocês Rodrigão e Robertinho ...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (83):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@Andre-qc4ng` | **1** | `35.0/100` | Militância Coordenada | None | Inscreveu-se em 1 de out. de 2011 |
| `@esteticaalema` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@brunos5236` | **1** | `90.0/100` | Militância Coordenada | None |  |
| `@mauriciojsantana` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@Pensador1995` | **1** | `97.0/100` | Militância Coordenada | None | Indisponível |
| `@dantredogborsa7048` | **4** | `57.0/100` | Militância Coordenada | None | Indisponível |
| `@luanfreitas2303` | **3** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@marceloguerrastib` | **2** | `57.0/100` | Militância Coordenada | None |  |
| `@antonioon3157` | **1** | `75.0/100` | Militância Coordenada | None |  |
| `@Gabriel-uh4ek` | **3** | `85.0/100` | Militância Coordenada | None |  |
| `@SrTubaina` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@barrovermelho8319` | **2** | `60.0/100` | Militância Coordenada | None |  |
| `@franciscomoraes8464` | **12** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@Felipekimst` | **14** | `60.0/100` | Militância Coordenada | None |  |
| `@bucetinha_suja8833` | **2** | `50.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@Menezesjulio121` | 138 | 4.157 | 36% | 🚨 Sim |
| `@GIUSEPPE_KHADURA` | 63 | 4.448 | 0% | 🚨 Sim |
| `@waychelb9439` | 38 | 3.935 | 3% | 🚨 Sim |
| `@strongf5` | 34 | 3.788 | 12% | 🚨 Sim |
| `@Lirio.dossantos` | 33 | 3.556 | 39% | Não |
| `@madeira-x1r` | 33 | 3.764 | 58% | 🚨 Sim |
| `@Magal.gomes.0` | 31 | 3.907 | 16% | Não |
| `@rafaelx742` | 31 | 3.837 | 6% | 🚨 Sim |
| `@Ventrilokko` | 30 | 4.136 | 0% | Não |
| `@FluidMotion42` | 25 | 3.498 | 40% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-25 19:00:00
- **Fim:** 2026-09-26 03:14:00
- **Duração:** 494 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 20:00 | 173 | **3.41** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*