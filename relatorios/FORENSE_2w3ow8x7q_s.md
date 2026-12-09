# 🔬 RELATÓRIO FORENSE — `2w3ow8x7q_s`
> Gerado em: 2026-09-27 02:13:42 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **4,605** |
| Shannon char médio | **3.197** bits |
| Shannon palavra médio | **2.242** bits |
| Msgs sintéticas estimadas | **455** |
| Scripts coordenados (J≥0.75) | **6** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **3** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 6 frases quase-idênticas (J≥0.75) compartilhadas por até 2 a... | ❌ I | ❌ I | ✅ C |
| E2: 1 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E5: 455 mensagens com entropia char < 2.2 bits (11.1% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 4 | H2: 3 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `ALTO` (89%)
> 6 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 1 scripts de cópia exata multi-autor

### [T0016] Flooding / Narrative Drowning — `ALTO` (74%)
> 455 mensagens com H_char < 2.2 bits (9.9% do corpus) sugerem flooding por automação ou spam coordenado

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 4,105 |
| Pares Jaccard confirmados (J≥0.75) | 670 |
| Grupos de near-duplicates | 30 |
| Scripts coordenados multi-autor | 6 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 4 | 2 | `CHORA MAIS...` |
| 19 | 1 | `É na bandeira americana, que eles acredita. Flávio Bolsonaro...` |
| 3 | 1 | `Flávio Bolsonaro : Se eu ganhar vou liberar as bets...` |
| 4 | 1 | `@chicola se fosse pra um segundo turno de LULA e FLAVIO, em ...` |
| 4 | 1 | `os donos de bets vao fazer o lula perder agr...` |
| 8 | 1 | `É na bandeira americana que eles acredita, Flávio Bolsonaro ...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (2):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@ferdinandnedel6363` | **1** | `51.0/100` | Militância Coordenada | None |  |
| `@angelicasilva8475` | **6** | `72.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@Keyous` | 435 | 3.054 | 54% | Não |
| `@zombie6130` | 221 | 2.51 | 60% | Não |
| `@YungLil-j3g` | 183 | 2.774 | 62% | Não |
| `@aanalisboaa` | 182 | 3.043 | 63% | Não |
| `@Marcio_Alves_s` | 171 | 3.423 | 37% | Não |
| `@RaulSPX` | 159 | 3.672 | 21% | Não |
| `@barbaraborges8097` | 130 | 3.64 | 26% | Não |
| `@vahloveslu` | 116 | 2.681 | 68% | Não |
| `@freedom_Mr` | 114 | 2.997 | 60% | Não |
| `@saitymoon` | 114 | 2.868 | 43% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-26 20:00:00
- **Fim:** 2026-09-27 01:22:00
- **Duração:** 322 minutos

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*