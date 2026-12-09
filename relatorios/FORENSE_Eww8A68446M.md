# 🔬 RELATÓRIO FORENSE — `Eww8A68446M`
> Gerado em: 2026-11-11 20:26:45 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **1,443** |
| Shannon char médio | **3.968** bits |
| Shannon palavra médio | **3.553** bits |
| Msgs sintéticas estimadas (com texto) | **3** |
| Reações afetivas (emoji/risada, não-bot) | **14** |
| Scripts coordenados (J≥0.75) | **1** |
| Perfis suspeitos | **3** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 1 frases quase-idênticas (J≥0.75) compartilhadas por até 1 a... | ❌ I | ❌ I | ✅ C |
| E3: 3 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 2 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 81%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `ALTO` (77%)
> 3 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 1,383 |
| Pares Jaccard confirmados (J≥0.75) | 79 |
| Grupos de near-duplicates | 17 |
| Scripts coordenados multi-autor | 1 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 2 | 1 | `Cada vez que o Trump faz ruindades contra o Brasil nós manda...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (4):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@carolpd20` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@Gabriel-uh4ek` | **1** | `85.0/100` | Militância Coordenada | None |  |
| `@ALEXANDRECORREIADEOLIVEI-xy1zn` | **1** | `54.0/100` | Militância Coordenada | None |  |
| `@gabriel.19992` | **2** | `25.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@rosemeirealvesdecarvalho9063` | 12 | 3.469 | 17% | Não |
| `@edoar7202` | 10 | 4.129 | 10% | Não |
| `@casaesthiago` | 9 | 4.167 | 0% | Não |
| `@gabsfd` | 8 | 4.345 | 12% | Não |
| `@Albano-d1e` | 6 | 3.782 | 17% | Não |
| `@RRELETRO` | 6 | 4.121 | 0% | Não |
| `@wilsonoliveira4920` | 6 | 4.149 | 33% | Não |
| `@weltonbraga7480` | 5 | 4.002 | 20% | Não |
| `@roger-l6e9v` | 5 | 4.313 | 0% | Não |
| `@LucasCorvelo-n6z` | 5 | 4.076 | 0% | Não |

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
| Buckets distintos | 12 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **🟥 NÃO** |
| Fundamento | resolução temporal de 86400s → janelas de 24 h; cadência por minuto é inexistente |

> ⚠️ **Cadência suprimida nesta base.** Os timestamps não distinguem minutos, logo nenhum pico Z nesta seção mede tráfego — mede a granularidade do tempo relativo entregue pela fonte. A Regra 4 do Tier S (sincronização fala↔chat segundo a segundo) é **inaplicável** e nenhuma inferência de CIB pode apoiar-se em ritmo de envio.

- **Início:** 2026-10-31 08:26:22
- **Fim:** 2026-11-11 13:56:22
- **Duração:** 16170 minutos

**Distribuição por janela de dia** (as 12 maiores de 12):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-10-30 | 1070 | 74.15% |
| 2026-10-31 | 222 | 15.38% |
| 2026-11-01 | 59 | 4.09% |
| 2026-11-02 | 26 | 1.80% |
| 2026-11-03 | 17 | 1.18% |
| 2026-11-09 | 10 | 0.69% |
| 2026-11-08 | 9 | 0.62% |
| 2026-11-06 | 9 | 0.62% |
| 2026-11-07 | 7 | 0.49% |
| 2026-11-05 | 7 | 0.49% |
| 2026-11-04 | 5 | 0.35% |
| 2026-11-10 | 2 | 0.14% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*