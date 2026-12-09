# 🔬 RELATÓRIO FORENSE — `VJ6MP8FTcmY`
> Gerado em: 2026-09-25 17:56:59 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **2,258** |
| Shannon char médio | **4.112** bits |
| Shannon palavra médio | **4.085** bits |
| Msgs sintéticas estimadas | **11** |
| Scripts coordenados (J≥0.75) | **2** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 2 frases quase-idênticas (J≥0.75) compartilhadas por até 72 ... | ❌ I | ❌ I | ✅ C |
| E2: 1 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 4.7) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 4 | H2: 2 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 2,231 |
| Pares Jaccard confirmados (J≥0.75) | 138 |
| Grupos de near-duplicates | 9 |
| Scripts coordenados multi-autor | 2 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 72 | 72 | `Oi sobrevivente...` |
| 2 | 1 | `Prefiro esperar a justiça decidir, se o MBL é neonazista, ou...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (46):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@Cpaladin82` | **4** | `52.0/100` | Militância Coordenada | None | Indisponível |
| `@saooran7364` | **1** | `52.0/100` | Militância Coordenada | None |  |
| `@ElizeuKorreia_14` | **6** | `43.0/100` | Militância Coordenada | None | Inscreveu-se em 8 de jun. de 2026 |
| `@almeida1430` | **1** | `66.0/100` | Militância Coordenada | None |  |
| `@erickfreitas4044` | **3** | `100.0/100` | Militância Coordenada | None |  |
| `@Leandro_21` | **1** | `30.0/100` | Militância Coordenada | None | Indisponível |
| `@Magno-u7i` | **7** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@paufurioso6692` | **1** | `64.0/100` | Militância Coordenada | None |  |
| `@douglascastellobranco` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@BibliaMusicaIA` | **2** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@Bagrezao1` | **1** | `77.0/100` | Militância Coordenada | None |  |
| `@andrethunderstudiosbr3783` | **1** | `25.0/100` | Militância Coordenada | None | Indisponível |
| `@flur9430` | **3** | `30.0/100` | Militância Coordenada | None | Indisponível |
| `@phillipimurta6392` | **2** | `78.0/100` | Militância Coordenada | None |  |
| `@fabricio__a.s46` | **1** | `51.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@Ayon-p1l` | 44 | 4.234 | 9% | Não |
| `@sobrevivaaobrasil` | 27 | 3.533 | 44% | Não |
| `@Cabessudo` | 25 | 4.216 | 4% | Não |
| `@Wilker.ari07` | 24 | 4.277 | 0% | Não |
| `@foundedcupid5286` | 23 | 4.082 | 0% | Não |
| `@rumoaummundomelhor7308` | 22 | 4.267 | 4% | Não |
| `@Eduardo.F.Almeida` | 21 | 4.368 | 5% | Não |
| `@Boryss23` | 20 | 4.218 | 10% | Não |
| `@d0t0is` | 19 | 4.624 | 0% | Não |
| `@diegogamer2661` | 19 | 4.053 | 10% | 🚨 Sim |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-23 21:00:00
- **Fim:** 2026-09-25 17:52:00
- **Duração:** 2692 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 21:00 | 1294 | **4.70** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*