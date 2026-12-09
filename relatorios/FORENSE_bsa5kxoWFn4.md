# 🔬 RELATÓRIO FORENSE — `bsa5kxoWFn4`
> Gerado em: 2026-09-25 03:55:02 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **2,346** |
| Shannon char médio | **4.111** bits |
| Shannon palavra médio | **4.031** bits |
| Msgs sintéticas estimadas | **19** |
| Scripts coordenados (J≥0.75) | **4** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **2** |
| TTPs DISARM detectados | **3** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 4 frases quase-idênticas (J≥0.75) compartilhadas por até 4 a... | ❌ I | ❌ I | ✅ C |
| E2: 1 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 2 picos anômalos (Z-score máx = 5.7) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 4 | H2: 2 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `ALTO` (83%)
> 4 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 1 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0042] Platform Abuse / Weaponized Moderation — `MÉDIO` (75%)
> 2 picos anômalos de tráfego (Z > 3.0) detectados, padrão típico de flooding/reporting coordenado em burst

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 2,320 |
| Pares Jaccard confirmados (J≥0.75) | 32 |
| Grupos de near-duplicates | 19 |
| Scripts coordenados multi-autor | 4 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 4 | 4 | `Bot do mbl...` |
| 2 | 2 | `Renan Santos 14 🇧🇷...` |
| 4 | 2 | `Bot do Mbl detectado...` |
| 2 | 1 | `Vou responder na moral, não sei se você vai querer ler… Cara...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (38):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@PedroHenriqueSPN` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@997RDS` | **7** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@CortesdoPeregrinooficial` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@mainling2` | **3** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@Aprimeiraeaultima` | **21** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@glauciovin` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@mauricioschalch8080` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@Cpaladin82` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@rafaelthesir` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@rafaelx742` | **6** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@deivysonneves1` | **6** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@inglesdobrabo` | **5** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@jacareganancioso7728` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@iagomoronitv` | **2** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@lazarohenrrike` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@cortesdamissão014` | 33 | 4.311 | 9% | Não |
| `@fsocietyy99` | 32 | 4.34 | 0% | Não |
| `@marcaopenas7329` | 27 | 4.189 | 18% | Não |
| `@strongf5` | 22 | 4.2 | 4% | Não |
| `@Aprimeiraeaultima` | 21 | 4.059 | 19% | 🚨 Sim |
| `@Adrian-wg8iy` | 21 | 4.288 | 5% | Não |
| `@vnhitman` | 21 | 3.783 | 10% | Não |
| `@ailtonhilario6529` | 19 | 4.144 | 10% | 🚨 Sim |
| `@vnc428` | 16 | 4.188 | 6% | Não |
| `@rf_cip3111` | 16 | 4.377 | 0% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-24 23:00:00
- **Fim:** 2026-09-25 03:54:01
- **Duração:** 294 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 01:00 | 881 | **5.73** |
| 00:00 | 593 | **3.77** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*