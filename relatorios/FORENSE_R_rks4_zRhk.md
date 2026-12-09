# 🔬 RELATÓRIO FORENSE — `R_rks4_zRhk`
> Gerado em: 2026-09-28 05:55:20 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **414** |
| Shannon char médio | **4.028** bits |
| Shannon palavra médio | **3.826** bits |
| Msgs sintéticas estimadas | **5** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **9** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H2: Militância Emocional Sem Coordenação Central** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E3: 9 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 3.8) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 2 | H2: 0 | H3: 0

**🏆 Hipótese Vencedora:** H2: Militância Emocional Sem Coordenação Central

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 9 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 405 |
| Pares Jaccard confirmados (J≥0.75) | 2 |
| Grupos de near-duplicates | 2 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (18):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@opiumtacante` | **2** | `85.0/100` | Militância Coordenada | None |  |
| `@elvissantos3821` | **2** | `57.0/100` | Militância Coordenada | None |  |
| `@pedrohenriquetemistoclessi3273` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@PELOPES-x2n` | **1** | `75.0/100` | Militância Coordenada | None |  |
| `@jackmatheus` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@viniciusrli` | **2** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@ferdinandnedel6363` | **1** | `51.0/100` | Militância Coordenada | None |  |
| `@OliverStudartStudart` | **4** | `100.0/100` | Militância Coordenada | None | Inscreveu-se em 6 de mar. de 2025 |
| `@m.jsouza2782` | **1** | `57.0/100` | Militância Coordenada | None |  |
| `@renatogonzaga1481` | **4** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@MariluZica-s2u` | **1** | `78.0/100` | Militância Coordenada | None |  |
| `@Ninhull` | **1** | `93.0/100` | Militância Coordenada | None |  |
| `@hsuuyema6932` | **2** | `64.0/100` | Militância Coordenada | None |  |
| `@reebotmind3327` | **1** | `61.0/100` | Militância Coordenada | None |  |
| `@RickOliveirax` | **1** | `54.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@tomokochan23` | 13 | 4.222 | 0% | Não |
| `@fefepedroza` | 10 | 4.131 | 10% | Não |
| `@JosianeFarias-u4c` | 7 | 3.876 | 14% | Não |
| `@MangueBeat` | 7 | 4.167 | 14% | Não |
| `@Leon-apXut7` | 6 | 4.31 | 0% | Não |
| `@ultrajerome` | 5 | 3.888 | 0% | Não |
| `@alinexavier8123` | 5 | 2.563 | 80% | 🚨 Sim |
| `@leom8518` | 5 | 4.356 | 0% | Não |
| `@lordsmoker5587` | 5 | 4.206 | 0% | Não |
| `@augustodemczuk7112` | 5 | 4.424 | 0% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-24 21:00:00
- **Fim:** 2026-09-28 03:00:00
- **Duração:** 4680 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 21:00 | 333 | **3.84** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*