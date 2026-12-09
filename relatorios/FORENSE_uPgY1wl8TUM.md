# 🔬 RELATÓRIO FORENSE — `uPgY1wl8TUM`
> Gerado em: 2026-11-24 01:53:35 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **94** |
| Shannon char médio | **3.864** bits |
| Shannon palavra médio | **3.582** bits |
| Msgs sintéticas estimadas (com texto) | **2** |
| Reações afetivas (emoji/risada, não-bot) | **2** |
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
| Textos analisados | 93 |
| Pares Jaccard confirmados (J≥0.75) | 0 |
| Grupos de near-duplicates | 0 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (2):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@stephaniematos404` | **2** | `52.0/100` | Militância Coordenada | None |  |
| `@O_Rei` | **3** | `70.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@mov.resenha.livre_mrl` | 7 | 3.556 | 71% | 🚨 Sim |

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
| Buckets distintos | 12 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **🟥 NÃO** |
| Fundamento | resolução temporal de 3600s → janelas de 1 h; cadência por minuto é inexistente |

> ⚠️ **Cadência suprimida nesta base.** Os timestamps não distinguem minutos, logo nenhum pico Z nesta seção mede tráfego — mede a granularidade do tempo relativo entregue pela fonte. A Regra 4 do Tier S (sincronização fala↔chat segundo a segundo) é **inaplicável** e nenhuma inferência de CIB pode apoiar-se em ritmo de envio.

- **Início:** 2026-11-23 13:23:31
- **Fim:** 2026-11-24 01:26:01
- **Duração:** 722 minutos

**Distribuição por janela de h** (as 12 maiores de 12):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-11-23 16:00 | 16 | 17.02% |
| 2026-11-23 15:00 | 15 | 15.96% |
| 2026-11-23 14:00 | 13 | 13.83% |
| 2026-11-23 19:00 | 10 | 10.64% |
| 2026-11-23 13:00 | 10 | 10.64% |
| 2026-11-23 18:00 | 9 | 9.57% |
| 2026-11-23 21:00 | 7 | 7.45% |
| 2026-11-23 17:00 | 4 | 4.26% |
| 2026-11-24 01:00 | 3 | 3.19% |
| 2026-11-23 23:00 | 3 | 3.19% |
| 2026-11-24 00:00 | 2 | 2.13% |
| 2026-11-23 20:00 | 2 | 2.13% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*