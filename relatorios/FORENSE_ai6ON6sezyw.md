# 🔬 RELATÓRIO FORENSE — `ai6ON6sezyw`
> Gerado em: 2026-10-10 17:53:57 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **4,570** |
| Shannon char médio | **4.02** bits |
| Shannon palavra médio | **3.68** bits |
| Msgs sintéticas estimadas | **26** |
| Scripts coordenados (J≥0.75) | **10** |
| Perfis suspeitos | **7** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 10 frases quase-idênticas (J≥0.75) compartilhadas por até 11... | ❌ I | ❌ I | ✅ C |
| E2: 2 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 7 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 2 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 94%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (99%)
> 10 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 2 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (93%)
> 7 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 4,436 |
| Pares Jaccard confirmados (J≥0.75) | 81 |
| Grupos de near-duplicates | 30 |
| Scripts coordenados multi-autor | 10 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 11 | 11 | `Bora Lula!!...` |
| 7 | 7 | `Bora Lula 13 ❤️...` |
| 6 | 6 | `Lula 13 !!...` |
| 4 | 4 | `LULA REELEITO...` |
| 4 | 4 | `Lula presidente ❤...` |
| 3 | 3 | `Lula 1️⃣ 3️⃣...` |
| 2 | 2 | `É Lula 13...` |
| 2 | 2 | `Bolsonaro nunca mais...` |
| 2 | 2 | `Bora Lula 1️⃣ 3️⃣ ❤...` |
| 3 | 1 | `vai atrás.... 20 anos de Pt ; 20 anos de escândalo voce é ce...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (5):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@meatxudjvinilbh29` | **27** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@m.jsouza2782` | **1** | `57.0/100` | Militância Coordenada | None |  |
| `@ronaldo3199` | **1** | `65.0/100` | Militância Coordenada | None |  |
| `@TripanossauroUngido2` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@RafaelSalvador-e8u` | **1** | `53.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@m473u5` | 39 | 4.252 | 5% | Não |
| `@meatxudjvinilbh29` | 27 | 3.414 | 48% | 🚨 Sim |
| `@nomegenerico3` | 19 | 4.244 | 0% | Não |
| `@prosafutebolistica9707-b6z` | 17 | 4.225 | 0% | Não |
| `@sciencewarsveteran6424` | 16 | 4.107 | 12% | Não |
| `@giovannicastelli91` | 14 | 4.36 | 0% | Não |
| `@sidineysalvadormendes2516` | 14 | 3.914 | 14% | Não |
| `@YuriDantasdaSilva` | 13 | 3.815 | 38% | Não |
| `@AnaClaudiaRangelBR` | 13 | 4.133 | 8% | Não |
| `@Sou_Elias` | 12 | 4.229 | 8% | Não |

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
| Buckets distintos | 2 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **🟥 NÃO** |
| Fundamento | resolução temporal de 86400s → janelas de 24 h; cadência por minuto é inexistente |

> ⚠️ **Cadência suprimida nesta base.** Os timestamps não distinguem minutos, logo nenhum pico Z nesta seção mede tráfego — mede a granularidade do tempo relativo entregue pela fonte. A Regra 4 do Tier S (sincronização fala↔chat segundo a segundo) é **inaplicável** e nenhuma inferência de CIB pode apoiar-se em ritmo de envio.

- **Início:** 2026-10-09 05:52:47
- **Fim:** 2026-10-10 17:50:17
- **Duração:** 2157 minutos

**Distribuição por janela de dia** (as 2 maiores de 2):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-10-08 | 3512 | 76.85% |
| 2026-10-09 | 1058 | 23.15% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*