# 🔬 RELATÓRIO FORENSE — `-xlhbhqU89s`
> Gerado em: 2026-11-13 05:00:56 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **287** |
| Shannon char médio | **4.076** bits |
| Shannon palavra médio | **3.839** bits |
| Msgs sintéticas estimadas (com texto) | **1** |
| Reações afetivas (emoji/risada, não-bot) | **4** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **3** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H2: Militância Emocional Sem Coordenação Central** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E3: 3 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 1 | H2: 0 | H3: 0

**🏆 Hipótese Vencedora:** H2: Militância Emocional Sem Coordenação Central

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `ALTO` (77%)
> 3 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 283 |
| Pares Jaccard confirmados (J≥0.75) | 0 |
| Grupos de near-duplicates | 0 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (2):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@aureliomoreira3860` | **5** | `47.0/100` | Militância Coordenada | None |  |
| `@luizvarella3563` | **5** | `15.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@EndersupremE` | 28 | 4.105 | 7% | Não |
| `@FelipeCohen_bhz` | 16 | 4.19 | 12% | Não |
| `@mafagafosuspeito275` | 9 | 3.827 | 22% | Não |
| `@Eduardo-e7i6x` | 8 | 4.187 | 12% | Não |
| `@LuizFernandes-j7` | 8 | 4.411 | 0% | Não |
| `@Daniel-hf2er` | 8 | 4.137 | 25% | Não |
| `@lucaspereira4949` | 7 | 3.659 | 14% | Não |
| `@Pedrogog` | 7 | 4.355 | 0% | Não |
| `@charleskuramoto` | 6 | 4.48 | 0% | Não |
| `@Linchy-h3r` | 6 | 4.398 | 0% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal por item | **3600 s** |
| Janela de agregação usada | 3600 s |
| Buckets distintos | 23 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **🟥 NÃO** |
| Fundamento | resolução temporal de 3600s → janelas de 1 h; cadência por minuto é inexistente |

> ⚠️ **Cadência suprimida nesta base.** Os timestamps não distinguem minutos, logo nenhum pico Z nesta seção mede tráfego — mede a granularidade do tempo relativo entregue pela fonte. A Regra 4 do Tier S (sincronização fala↔chat segundo a segundo) é **inaplicável** e nenhuma inferência de CIB pode apoiar-se em ritmo de envio.

- **Início:** 2026-11-11 17:00:24
- **Fim:** 2026-11-13 04:42:54
- **Duração:** 2142 minutos

**Distribuição por janela de h** (as 12 maiores de 23):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-11-11 17:00 | 93 | 32.40% |
| 2026-11-12 09:00 | 33 | 11.50% |
| 2026-11-12 14:00 | 24 | 8.36% |
| 2026-11-12 11:00 | 23 | 8.01% |
| 2026-11-12 12:00 | 18 | 6.27% |
| 2026-11-12 10:00 | 14 | 4.88% |
| 2026-11-12 15:00 | 12 | 4.18% |
| 2026-11-12 13:00 | 12 | 4.18% |
| 2026-11-12 08:00 | 9 | 3.14% |
| 2026-11-12 06:00 | 9 | 3.14% |
| 2026-11-12 07:00 | 7 | 2.44% |
| 2026-11-12 17:00 | 6 | 2.09% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*