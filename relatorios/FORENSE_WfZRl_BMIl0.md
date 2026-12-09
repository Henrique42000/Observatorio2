# 🔬 RELATÓRIO FORENSE — `WfZRl_BMIl0`
> Gerado em: 2026-12-08 23:43:19 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **6,729** |
| Shannon char médio | **3.719** bits |
| Shannon palavra médio | **3.096** bits |
| Msgs sintéticas estimadas (com texto) | **167** |
| Reações afetivas (emoji/risada, não-bot) | **42** |
| Scripts coordenados (J≥0.75) | **1** |
| Perfis suspeitos | **21** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 1 frases quase-idênticas (J≥0.75) compartilhadas por até 2 a... | ❌ I | ❌ I | ✅ C |
| E3: 21 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 2 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 81%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 21 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 6,295 |
| Pares Jaccard confirmados (J≥0.75) | 325 |
| Grupos de near-duplicates | 76 |
| Scripts coordenados multi-autor | 1 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 2 | 2 | `NA ETERNIDADE VOCÊ VAI PRA ONDE? KKKKKKKKKKKKK...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (14):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@pobrededireita14` | **3** | `100.0/100` | Militância Coordenada | None |  |
| `@paulo.dos.santos073` | **2** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@jpbrilhante5373` | **1** | `72.0/100` | Militância Coordenada | None |  |
| `@josue111` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@cecillyana5508` | **4** | `52.0/100` | Militância Coordenada | None |  |
| `@love_minus_zero` | **1** | `41.0/100` | Militância Coordenada | None | Inscreveu-se em 13 de nov. de 2010 |
| `@popefrancis16` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@Bruno_nogx` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@Jonas.G.A` | **2** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@gabrielangelo.z` | **1** | `97.0/100` | Militância Coordenada | None |  |
| `@strongf5` | **1** | `72.0/100` | Militância Coordenada | None |  |
| `@gustavoenrique3377` | **1** | `70.0/100` | Militância Coordenada | None |  |
| `@jose_erik` | **3** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@girafaDaAmazonia1` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@Gojo_TheHonoredOnex` | 52 | 3.72 | 19% | Não |
| `@lis_adm9321` | 43 | 4.024 | 7% | Não |
| `@soficcy` | 42 | 4.24 | 10% | Não |
| `@GraceKellyMarcondes` | 39 | 3.802 | 13% | Não |
| `@switlysx` | 23 | 3.742 | 26% | Não |
| `@3wtz` | 22 | 4.081 | 9% | Não |
| `@_estanilo` | 21 | 4.049 | 0% | Não |
| `@JúliastephannyMonteirodosSanto` | 19 | 3.774 | 42% | Não |
| `@MulherMaravilhaAbsoluta` | 18 | 4.323 | 0% | Não |
| `@victorhugo9495` | 18 | 4.305 | 0% | Não |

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
| Buckets distintos | 6 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **🟥 NÃO** |
| Fundamento | resolução temporal de 86400s → janelas de 24 h; cadência por minuto é inexistente |

> ⚠️ **Cadência suprimida nesta base.** Os timestamps não distinguem minutos, logo nenhum pico Z nesta seção mede tráfego — mede a granularidade do tempo relativo entregue pela fonte. A Regra 4 do Tier S (sincronização fala↔chat segundo a segundo) é **inaplicável** e nenhuma inferência de CIB pode apoiar-se em ritmo de envio.

- **Início:** 2026-12-04 11:42:57
- **Fim:** 2026-12-08 23:41:27
- **Duração:** 6478 minutos

**Distribuição por janela de dia** (as 6 maiores de 6):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-12-05 | 3044 | 45.24% |
| 2026-12-06 | 1486 | 22.09% |
| 2026-12-04 | 1427 | 21.21% |
| 2026-12-07 | 674 | 10.02% |
| 2026-12-08 | 81 | 1.20% |
| 2026-12-03 | 16 | 0.24% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*