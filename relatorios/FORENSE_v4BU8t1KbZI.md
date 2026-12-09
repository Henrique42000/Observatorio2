# 🔬 RELATÓRIO FORENSE — `v4BU8t1KbZI`
> Gerado em: 2026-09-25 10:53:26 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **600** |
| Shannon char médio | **3.401** bits |
| Shannon palavra médio | **2.385** bits |
| Msgs sintéticas estimadas | **24** |
| Scripts coordenados (J≥0.75) | **5** |
| Perfis suspeitos | **18** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 5 frases quase-idênticas (J≥0.75) compartilhadas por até 1 a... | ❌ I | ❌ I | ✅ C |
| E3: 18 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E5: 24 mensagens com entropia char < 2.2 bits (4.3% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 2 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 94%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `ALTO` (85%)
> 5 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 0 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 18 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 559 |
| Pares Jaccard confirmados (J≥0.75) | 36 |
| Grupos de near-duplicates | 15 |
| Scripts coordenados multi-autor | 5 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 6 | 1 | `MBL, como vocês respondem à crítica de que o C.Y. flerta com...` |
| 2 | 1 | `MBL LIXO!!!!!!!!!!!!!!...` |
| 3 | 1 | `VCS TEM Q ESCOLHER O MBL É NAZISTA? PTISTA? BOLSONARISTA? OU...` |
| 2 | 1 | `ROBERTINHO SAFADO MBL...` |
| 2 | 1 | `MBL: NÃO FOI ASSÉDIO. MBL: EU DERRUBARIA. KKKKKKKKK FOI ASSÉ...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (10):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@SendoContraoAlgoritmo` | **3** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@EfsunDoVelhoTestamento` | **3** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@TCODESERTSTORM` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@Peter65000-t` | **2** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@Olivercord` | **2** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@lucasdev18` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@murillophillipe4223` | **2** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@ibraanco01` | **2** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@SergioEmanuelSilva` | **1** | `30.0/100` | Militância Coordenada | None | Indisponível |
| `@brunocruzesilva731` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@LucasMaciel-bq5ge` | 8 | 3.764 | 25% | Não |
| `@trpg546` | 7 | 2.739 | 86% | 🚨 Sim |
| `@josillenecerina7288` | 6 | 3.283 | 33% | Não |
| `@Rony-k5q` | 6 | 4.652 | 0% | Não |
| `@israelsetti3433` | 6 | 2.931 | 100% | 🚨 Sim |
| `@pedromoraes-v4w` | 6 | 3.105 | 67% | Não |
| `@Paralelament` | 6 | 2.942 | 83% | 🚨 Sim |
| `@wesantifa` | 6 | 3.225 | 67% | Não |
| `@Olho_no_futuro` | 6 | 3.946 | 0% | Não |
| `@gabrielbohrer8826` | 6 | 3.339 | 33% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*