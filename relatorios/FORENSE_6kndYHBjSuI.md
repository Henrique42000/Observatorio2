# 🔬 RELATÓRIO FORENSE — `6kndYHBjSuI`
> Gerado em: 2026-09-24 16:30:33 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **348** |
| Shannon char médio | **4.016** bits |
| Shannon palavra médio | **3.739** bits |
| Msgs sintéticas estimadas | **4** |
| Scripts coordenados (J≥0.75) | **1** |
| Perfis suspeitos | **7** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 1 frases quase-idênticas (J≥0.75) compartilhadas por até 1 a... | ❌ I | ❌ I | ✅ C |
| E3: 7 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 2 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 81%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (93%)
> 7 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 343 |
| Pares Jaccard confirmados (J≥0.75) | 1 |
| Grupos de near-duplicates | 1 |
| Scripts coordenados multi-autor | 1 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 2 | 1 | `Irmão de batalha tem que ser muito é burro pra não ter enten...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (16):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@FabioLauer` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@oalfa01` | **7** | `40.0/100` | Militância Coordenada | None | Inscreveu-se em 28 de jun. de 2016 |
| `@and-spike` | **2** | `70.0/100` | Militância Coordenada | None | Inscreveu-se em 1 de mai. de 2007 |
| `@PelizaroTattoo` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@ribamarbarbosa8789` | **2** | `30.0/100` | Militância Coordenada | None | Indisponível |
| `@Caroliner78` | **1** | `15.0/100` | Militância Coordenada | None | Inscreveu-se em 23 de jul. de 2010 |
| `@Charlesbirgoline` | **2** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@PedroHenriqueSPN` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@inglesdobrabo` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@Deeeh87` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@Rafael-sp8mh` | **3** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@MatheusSilva-qh7sr` | **1** | `25.0/100` | Militância Coordenada | None | Indisponível |
| `@donniedarko4281` | **2** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@maick05` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@brianflausinos` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@andrecurvelo4323` | 8 | 3.886 | 25% | Não |
| `@oalfa01` | 7 | 4.035 | 14% | 🚨 Sim |
| `@INVOID_362` | 6 | 4.481 | 0% | Não |
| `@neonz6019` | 6 | 4.143 | 17% | Não |
| `@GustavoASM` | 5 | 3.85 | 40% | Não |
| `@jj90679` | 5 | 3.929 | 20% | Não |
| `@Buga714` | 5 | 4.149 | 20% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-23 21:00:00
- **Fim:** 2026-09-24 15:00:00
- **Duração:** 1080 minutos

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*