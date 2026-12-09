# 🔬 RELATÓRIO FORENSE — `DVWu8dzKxnc`
> Gerado em: 2026-09-29 19:15:27 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **10,438** |
| Shannon char médio | **3.993** bits |
| Shannon palavra médio | **3.688** bits |
| Msgs sintéticas estimadas | **101** |
| Scripts coordenados (J≥0.75) | **15** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 15 frases quase-idênticas (J≥0.75) compartilhadas por até 17... | ❌ I | ❌ I | ✅ C |
| E2: 2 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 5.6) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 4 | H2: 2 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (99%)
> 15 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 2 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 10,320 |
| Pares Jaccard confirmados (J≥0.75) | 323 |
| Grupos de near-duplicates | 68 |
| Scripts coordenados multi-autor | 15 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 17 | 17 | `Vamos questionar tudo, menos o MBL.😂😂😂😂...` |
| 5 | 5 | `MBL é um lixo...` |
| 3 | 3 | `Esse MBL é uma piada 😂😂😂😂...` |
| 3 | 3 | `Mbl acabou....` |
| 2 | 2 | `MBL é uma vergonha kkkkkkkkk...` |
| 2 | 2 | `MBL É UMA SEITA…...` |
| 2 | 2 | `MBL é uma vergonha...` |
| 2 | 2 | `Vamos criticar tudo. Menos o MBL...` |
| 2 | 2 | `MBL é nojento...` |
| 2 | 2 | `MBL é uma bosta...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (174):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@amBIULAivabou` | **7** | `57.0/100` | Militância Coordenada | None | Indisponível |
| `@micaelmello8886` | **3** | `64.0/100` | Militância Coordenada | None |  |
| `@LucasSoares-mh2nz` | **3** | `67.0/100` | Militância Coordenada | None |  |
| `@gilvandomeireles4454` | **6** | `68.0/100` | Militância Coordenada | None |  |
| `@CanalCoruja` | **3** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@Alex-d1f5e` | **1** | `100.0/100` | Militância Coordenada | None |  |
| `@rmshulk` | **2** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@alemdasconquistas9059` | **1** | `65.0/100` | Militância Coordenada | None | Indisponível |
| `@AvozDoPensar` | **5** | `100.0/100` | Militância Coordenada | None |  |
| `@0xRenan` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@anap-oli-s` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@Cipher12345` | **12** | `67.0/100` | Militância Coordenada | None |  |
| `@carolpd20` | **2** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@cirynalata3612` | **5** | `85.0/100` | Militância Coordenada | None |  |
| `@ESTAPEANDO_O_MOURA` | **1** | `25.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@mrwolf3556` | 56 | 3.85 | 14% | Não |
| `@felipearagaogonsalvesvasco9098` | 44 | 4.085 | 11% | Não |
| `@Caio-gc5sx` | 25 | 2.833 | 56% | Não |
| `@ShogunOFC` | 25 | 3.838 | 20% | Não |
| `@DragonGMB` | 24 | 4.502 | 0% | Não |
| `@GirafaCorinthianoo` | 24 | 4.1 | 8% | 🚨 Sim |
| `@Garovuiffuknb` | 22 | 3.753 | 23% | Não |
| `@Bruno-gd7bx` | 22 | 4.318 | 0% | Não |
| `@gabrielfigueiredo9786` | 21 | 4.342 | 0% | 🚨 Sim |
| `@ViniciusCavalcanteSantos` | 19 | 4.101 | 10% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-06-29 21:00:00
- **Fim:** 2026-09-29 19:01:00
- **Duração:** 132361 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 21:00 | 9376 | **5.64** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*