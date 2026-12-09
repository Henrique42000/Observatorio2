# 🔬 RELATÓRIO FORENSE — `HTwsyd7j-vM`
> Gerado em: 2026-09-27 04:21:13 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **1,441** |
| Shannon char médio | **3.879** bits |
| Shannon palavra médio | **3.271** bits |
| Msgs sintéticas estimadas | **22** |
| Scripts coordenados (J≥0.75) | **6** |
| Perfis suspeitos | **3** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 6 frases quase-idênticas (J≥0.75) compartilhadas por até 4 a... | ❌ I | ❌ I | ✅ C |
| E3: 3 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 3.1) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `ALTO` (88%)
> 6 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 0 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `ALTO` (77%)
> 3 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 1,383 |
| Pares Jaccard confirmados (J≥0.75) | 55 |
| Grupos de near-duplicates | 23 |
| Scripts coordenados multi-autor | 6 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 4 | 4 | `Parabéns Lula ❤❤❤...` |
| 4 | 4 | `Parabéns presidente Lula!...` |
| 3 | 3 | `OBRIGADO LULA 👏👏👏...` |
| 2 | 1 | `Vai acabar não. É só pra ganhar votos nas vésperas do dia da...` |
| 2 | 1 | `O Governo  Lula regulamentou as casas de apostas em 2023  pa...` |
| 3 | 1 | `@Gustavo-o4q6q O governo do presidente Luiz Inácio Lula da S...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (5):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@gabrielbarbosa2362` | **1** | `40.0/100` | Militância Coordenada | None | Indisponível |
| `@vidaderei-c2w` | **1** | `60.0/100` | Militância Coordenada | None |  |
| `@BolsonaroDeCalcinha-p1x` | **1** | `51.0/100` | Militância Coordenada | None |  |
| `@aleatoriosempre01` | **2** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@TheGios100` | **3** | `64.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@showcaseSampa` | 17 | 3.994 | 18% | Não |
| `@dekumidoriya77` | 12 | 3.835 | 25% | Não |
| `@rrc4193` | 11 | 4.202 | 0% | Não |
| `@hitchcock3904` | 10 | 4.335 | 0% | Não |
| `@BrunoSoares-cw4zo` | 8 | 4.546 | 0% | Não |
| `@performance6709` | 7 | 4.473 | 0% | Não |
| `@Goncalves-i1l` | 7 | 4.138 | 14% | Não |
| `@carlasousa7595` | 6 | 3.901 | 50% | Não |
| `@thiagopintonunes5554` | 6 | 3.734 | 17% | Não |
| `@elianramon2013` | 6 | 4.009 | 0% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-26 17:00:00
- **Fim:** 2026-09-27 03:54:00
- **Duração:** 654 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 18:00 | 723 | **3.15** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*