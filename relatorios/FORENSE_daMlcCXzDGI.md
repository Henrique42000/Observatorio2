# 🔬 RELATÓRIO FORENSE — `daMlcCXzDGI`
> Gerado em: 2026-09-28 03:43:53 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **5,767** |
| Shannon char médio | **3.86** bits |
| Shannon palavra médio | **3.247** bits |
| Msgs sintéticas estimadas | **97** |
| Scripts coordenados (J≥0.75) | **4** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 4 frases quase-idênticas (J≥0.75) compartilhadas por até 3 a... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 3.4) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `ALTO` (82%)
> 4 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 0 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 5,230 |
| Pares Jaccard confirmados (J≥0.75) | 320 |
| Grupos de near-duplicates | 84 |
| Scripts coordenados multi-autor | 4 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 3 | 3 | `Dito isso, 14...` |
| 2 | 2 | `tu vai querer sim...` |
| 12 | 1 | `Felina ??...` |
| 2 | 1 | `- 10/05/2018 - Nando Moura da espaço do Canal para Cleber Te...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (193):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@Alex-d1f5e` | **2** | `100.0/100` | Militância Coordenada | None |  |
| `@frajol444` | **2** | `57.0/100` | Militância Coordenada | None |  |
| `@joaovitorvaladao8` | **2** | `50.0/100` | Militância Coordenada | None |  |
| `@SouOUsuário39` | **3** | `65.0/100` | Militância Coordenada | None | Indisponível |
| `@LucasSoares-mh2nz` | **2** | `67.0/100` | Militância Coordenada | None |  |
| `@Biotrilheiro` | **2** | `30.0/100` | Militância Coordenada | None | Indisponível |
| `@Soares.combryq` | **5** | `51.0/100` | Militância Coordenada | None |  |
| `@Luiz-m7j3j` | **5** | `82.0/100` | Militância Coordenada | None | Indisponível |
| `@gabrielbarbosa2362` | **2** | `40.0/100` | Militância Coordenada | None | Indisponível |
| `@raphaelwesley9140` | **1** | `57.0/100` | Militância Coordenada | None |  |
| `@Freidenker2` | **11** | `75.0/100` | Militância Coordenada | None | Inscreveu-se em 16 de jan. de 2024 |
| `@bedavi88` | **4** | `75.0/100` | Militância Coordenada | None | Inscreveu-se em 5 de set. de 2016 |
| `@jpbrilhante5373` | **4** | `72.0/100` | Militância Coordenada | None |  |
| `@luanestofados` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@strongf5` | **1** | `72.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@kraftmorrison` | 50 | 4.173 | 20% | 🚨 Sim |
| `@ruanscherrer` | 33 | 4.255 | 9% | Não |
| `@Bananananicavlog` | 30 | 3.662 | 17% | 🚨 Sim |
| `@aponi.wakona` | 21 | 4.117 | 24% | Não |
| `@lilkayne8609` | 19 | 3.98 | 16% | 🚨 Sim |
| `@ElvisMoraes` | 18 | 4.321 | 0% | Não |
| `@brekekekex` | 17 | 4.249 | 0% | 🚨 Sim |
| `@WdGDark` | 16 | 4.131 | 19% | 🚨 Sim |
| `@XxSsLuPXx` | 16 | 4.025 | 12% | Não |
| `@EuCaioFonseca` | 15 | 4.184 | 13% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-27 12:00:00
- **Fim:** 2026-09-28 03:40:00
- **Duração:** 940 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 14:00 | 815 | **3.41** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*