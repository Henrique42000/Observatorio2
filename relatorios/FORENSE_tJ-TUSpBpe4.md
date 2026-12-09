# 🔬 RELATÓRIO FORENSE — `tJ-TUSpBpe4`
> Gerado em: 2026-09-30 14:18:39 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **646** |
| Shannon char médio | **4.029** bits |
| Shannon palavra médio | **3.661** bits |
| Msgs sintéticas estimadas | **9** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H2: Militância Emocional Sem Coordenação Central** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 3.1) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 2 | H2: 0 | H3: 0

**🏆 Hipótese Vencedora:** H2: Militância Emocional Sem Coordenação Central

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 631 |
| Pares Jaccard confirmados (J≥0.75) | 11 |
| Grupos de near-duplicates | 5 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (36):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@guilhermebueno7282` | **1** | `53.0/100` | Militância Coordenada | None |  |
| `@Soares.combryq` | **3** | `51.0/100` | Militância Coordenada | None |  |
| `@mthzzslv` | **7** | `60.0/100` | Militância Coordenada | None | Indisponível |
| `@carolpd20` | **3** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@joaorafaeloliveira1781` | **1** | `63.0/100` | Militância Coordenada | None | Indisponível |
| `@Freidenker2` | **1** | `75.0/100` | Militância Coordenada | None | Inscreveu-se em 16 de jan. de 2024 |
| `@felcaedileracortes` | **11** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@Qetuo1000` | **3** | `25.0/100` | Militância Coordenada | None | Indisponível |
| `@ChrisGoldfield` | **17** | `57.0/100` | Militância Coordenada | None |  |
| `@oalfa01` | **2** | `40.0/100` | Militância Coordenada | None | Inscreveu-se em 28 de jun. de 2016 |
| `@JoãoVictorFerreira-v1i` | **18** | `80.0/100` | Militância Coordenada | None |  |
| `@glauciovin` | **3** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@Aprimeiraeaultima` | **4** | `75.0/100` | Militância Coordenada | None | Indisponível |
| `@esteticaalema` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@RafaelSalvador-e8u` | **1** | `53.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@oRocha22` | 26 | 3.877 | 27% | Não |
| `@elizianenogueira179` | 19 | 3.99 | 5% | 🚨 Sim |
| `@JoãoVictorFerreira-v1i` | 18 | 4.288 | 11% | 🚨 Sim |
| `@ChrisGoldfield` | 17 | 4.192 | 0% | 🚨 Sim |
| `@cgbryt` | 17 | 4.358 | 0% | Não |
| `@pegadadeonca` | 16 | 4.02 | 25% | Não |
| `@viniciussantos9711` | 11 | 4.119 | 0% | Não |
| `@augusto8573` | 11 | 4.215 | 0% | Não |
| `@felcaedileracortes` | 11 | 4.05 | 9% | 🚨 Sim |
| `@PedroAntonio-ct3pq` | 11 | 4.171 | 18% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-29 22:00:00
- **Fim:** 2026-09-30 14:04:40
- **Duração:** 964 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 22:00 | 113 | **3.14** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*