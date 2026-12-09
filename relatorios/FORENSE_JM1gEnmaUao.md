# 🔬 RELATÓRIO FORENSE — `JM1gEnmaUao`
> Gerado em: 2026-11-12 01:13:04 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **198** |
| Shannon char médio | **3.903** bits |
| Shannon palavra médio | **3.467** bits |
| Msgs sintéticas estimadas (com texto) | **2** |
| Reações afetivas (emoji/risada, não-bot) | **1** |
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
| Textos analisados | 190 |
| Pares Jaccard confirmados (J≥0.75) | 0 |
| Grupos de near-duplicates | 0 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (4):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@bios_01` | **2** | `54.0/100` | Militância Coordenada | None |  |
| `@iamDanielMenezes` | **1** | `25.0/100` | Militância Coordenada | None | Indisponível |
| `@otaviosilvasouza2677` | **2** | `57.0/100` | Militância Coordenada | None |  |
| `@alexandre1891` | **2** | `100.0/100` | Militância Coordenada | None |  |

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
| Buckets distintos | 9 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **🟥 NÃO** |
| Fundamento | resolução temporal de 3600s → janelas de 1 h; cadência por minuto é inexistente |

> ⚠️ **Cadência suprimida nesta base.** Os timestamps não distinguem minutos, logo nenhum pico Z nesta seção mede tráfego — mede a granularidade do tempo relativo entregue pela fonte. A Regra 4 do Tier S (sincronização fala↔chat segundo a segundo) é **inaplicável** e nenhuma inferência de CIB pode apoiar-se em ritmo de envio.

- **Início:** 2026-11-11 17:42:57
- **Fim:** 2026-11-12 01:10:27
- **Duração:** 447 minutos

**Distribuição por janela de h** (as 9 maiores de 9):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-11-11 18:00 | 44 | 22.22% |
| 2026-11-11 20:00 | 32 | 16.16% |
| 2026-11-11 19:00 | 32 | 16.16% |
| 2026-11-11 23:00 | 29 | 14.65% |
| 2026-11-11 21:00 | 26 | 13.13% |
| 2026-11-11 22:00 | 18 | 9.09% |
| 2026-11-12 00:00 | 11 | 5.56% |
| 2026-11-11 17:00 | 3 | 1.52% |
| 2026-11-12 01:00 | 3 | 1.52% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*