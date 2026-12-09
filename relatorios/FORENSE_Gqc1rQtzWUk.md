# 🔬 RELATÓRIO FORENSE — `Gqc1rQtzWUk`
> Gerado em: 2026-10-29 20:52:54 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **181,591** |
| Shannon char médio | **3.405** bits |
| Shannon palavra médio | **2.028** bits |
| Msgs sintéticas estimadas | **6226** |
| Scripts coordenados (J≥0.75) | **2055** |
| Perfis suspeitos | **8538** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **3** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 2055 frases quase-idênticas (J≥0.75) compartilhadas por até ... | ❌ I | ❌ I | ✅ C |
| E2: 916 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 8538 perfis com comportamento suspeito (volume alto + single... | ❌ I | ✅ C | ✅ C |
| E5: 6226 mensagens com entropia char < 2.2 bits (4.6% do corpus)... | ❌ I | ❌ I | ✅ C |
| E6: 140 autores participam de ≥2 scripts coordenados — grafo de ... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 5 | H2: 4 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (99%)
> 2055 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 916 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 8538 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0038] Second Screen / Narrative Distraction — `MÉDIO` (80%)
> 140 atores aparecem em ≥2 scripts coordenados simultaneamente, sugerindo operação de segunda tela ou dispersão de pauta

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 135,277 |
| Pares Jaccard confirmados (J≥0.75) | 55,948 |
| Grupos de near-duplicates | 3736 |
| Scripts coordenados multi-autor | 2055 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 4799 | 4170 | `Bora Lula...` |
| 3259 | 2027 | `#lulavaivencer...` |
| 1839 | 1256 | `Flávio Bolsonaro 22...` |
| 1389 | 1124 | `#ExplicaOCasoAnaElisaFlavio...` |
| 1313 | 1036 | `Flávio 22 🇧🇷✅...` |
| 1309 | 986 | `#ExplicaAMansaoFlavio...` |
| 1005 | 780 | `#ProsperidadeSoComLula...` |
| 947 | 761 | `@abreosigiloflavio...` |
| 960 | 724 | `Flávio Bolsonaro22 presidente 🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷🇧🇷...` |
| 920 | 719 | `13 13 13 bora Lula 13 13 13...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (47):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@Rafael_santos3` | **26** | `50.0/100` | Militância Coordenada | None |  |
| `@juan9090yo` | **4** | `74.0/100` | Militância Coordenada | None |  |
| `@Jowie10` | **1** | `51.0/100` | Militância Coordenada | None |  |
| `@FellowRoach` | **3** | `58.0/100` | Militância Coordenada | None |  |
| `@diegoalves8792` | **6** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@UnderD.` | **1** | `53.0/100` | Militância Coordenada | None |  |
| `@noobzinhobr2880` | **1** | `43.0/100` | Militância Coordenada | None | Inscreveu-se em 21 de mar. de 2013 |
| `@DlDA_GA` | **2** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@danielDsN` | **2** | `44.0/100` | Militância Coordenada | None |  |
| `@Jonas.G.A` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@cla40788` | **4** | `52.0/100` | Militância Coordenada | None |  |
| `@Carlos-lv9lu` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@Xurumela` | **3** | `30.0/100` | Militância Coordenada | None | Indisponível |
| `@Cpaladin82` | **13** | `59.0/100` | Militância Coordenada | None | Indisponível |
| `@diegooal8682` | **3** | `25.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@robertosim` | 166 | 4.528 | 1% | Não |
| `@marcinacurvo3707` | 99 | 3.673 | 26% | Não |
| `@ederlima7308` | 78 | 2.285 | 87% | 🚨 Sim |
| `@alexandreaguiar6123` | 77 | 2.76 | 71% | 🚨 Sim |
| `@alailsoncorreia7265` | 75 | 3.82 | 12% | Não |
| `@karenprisciladossantosmade3255` | 73 | 4.064 | 6% | Não |
| `@hermesmiranda0176` | 66 | 2.937 | 68% | Não |
| `@CristinaAragão-l5z` | 65 | 3.81 | 29% | Não |
| `@grazielesouza8796` | 62 | 2.802 | 79% | 🚨 Sim |
| `@JulianoAzevedo-b7z` | 59 | 4.422 | 15% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal por item | **1 s** |
| Janela de agregação usada | 60 s |
| Buckets distintos | 394 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **✅ SIM** |
| Fundamento | timestamps de segundos reais (live chat / coleta fina) |

- **Início:** 2026-10-18 15:54:50
- **Fim:** 2026-10-29 19:26:30
- **Duração:** 16051 minutos

**Distribuição por janela de min** (as 12 maiores de 394):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-10-19 08:06 | 12018 | 6.62% |
| 2026-10-18 21:42 | 1116 | 0.61% |
| 2026-10-18 21:29 | 1112 | 0.61% |
| 2026-10-18 20:40 | 1089 | 0.60% |
| 2026-10-18 21:01 | 1084 | 0.60% |
| 2026-10-18 21:15 | 1075 | 0.59% |
| 2026-10-18 20:35 | 1065 | 0.59% |
| 2026-10-18 21:31 | 1058 | 0.58% |
| 2026-10-18 20:58 | 1055 | 0.58% |
| 2026-10-18 21:09 | 1051 | 0.58% |
| 2026-10-18 21:06 | 1050 | 0.58% |
| 2026-10-18 20:39 | 1049 | 0.58% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*