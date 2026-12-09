# 🔬 RELATÓRIO FORENSE — `998HLbPIcxE`
> Gerado em: 2026-11-24 02:32:45 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **1,043** |
| Shannon char médio | **3.836** bits |
| Shannon palavra médio | **3.297** bits |
| Msgs sintéticas estimadas (com texto) | **4** |
| Reações afetivas (emoji/risada, não-bot) | **13** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **5** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H2: Militância Emocional Sem Coordenação Central** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E3: 5 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 1 | H2: 0 | H3: 0

**🏆 Hipótese Vencedora:** H2: Militância Emocional Sem Coordenação Central

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `ALTO` (85%)
> 5 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 1,006 |
| Pares Jaccard confirmados (J≥0.75) | 18 |
| Grupos de near-duplicates | 6 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (5):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@Blackmiro_TV` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@TCODESERTSTORM` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@TheGios100` | **1** | `64.0/100` | Militância Coordenada | None |  |
| `@inceptionize1` | **2** | `72.0/100` | Militância Coordenada | None |  |
| `@juliaverissimo55597` | **3** | `65.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@fenix.cosmos` | 21 | 4.142 | 5% | Não |
| `@desaparecido-nn6` | 15 | 3.869 | 27% | Não |
| `@AkaTDOV` | 7 | 3.184 | 43% | Não |
| `@aarcanj0` | 7 | 4.413 | 14% | Não |
| `@nandohenriques2975` | 7 | 4.388 | 0% | Não |
| `@wellingtonmartinsdasilva3485` | 7 | 4.226 | 0% | Não |
| `@SlC7RL7` | 6 | 4.199 | 0% | Não |
| `@ljdallacosta` | 6 | 3.553 | 67% | Não |
| `@NilsonOliveiraJr.` | 6 | 4.177 | 0% | Não |
| `@Osmotocas-g3l` | 5 | 3.84 | 20% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal por item | **86400 s** |
| Janela de agregação usada | 86400 s |
| Buckets distintos | 3 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **🟥 NÃO** |
| Fundamento | resolução temporal de 86400s → janelas de 24 h; cadência por minuto é inexistente |

> ⚠️ **Cadência suprimida nesta base.** Os timestamps não distinguem minutos, logo nenhum pico Z nesta seção mede tráfego — mede a granularidade do tempo relativo entregue pela fonte. A Regra 4 do Tier S (sincronização fala↔chat segundo a segundo) é **inaplicável** e nenhuma inferência de CIB pode apoiar-se em ritmo de envio.

- **Início:** 2026-11-22 14:32:39
- **Fim:** 2026-11-24 01:48:09
- **Duração:** 2115 minutos

**Distribuição por janela de dia** (as 3 maiores de 3):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-11-21 | 802 | 76.89% |
| 2026-11-22 | 229 | 21.96% |
| 2026-11-23 | 12 | 1.15% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*