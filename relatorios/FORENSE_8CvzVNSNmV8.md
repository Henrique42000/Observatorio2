# 🔬 RELATÓRIO FORENSE — `8CvzVNSNmV8`
> Gerado em: 2026-12-09 00:05:34 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **4,829** |
| Shannon char médio | **3.769** bits |
| Shannon palavra médio | **3.214** bits |
| Msgs sintéticas estimadas (com texto) | **111** |
| Reações afetivas (emoji/risada, não-bot) | **37** |
| Scripts coordenados (J≥0.75) | **2** |
| Perfis suspeitos | **9** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 2 frases quase-idênticas (J≥0.75) compartilhadas por até 37 ... | ❌ I | ❌ I | ✅ C |
| E3: 9 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 2 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 81%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 9 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 4,622 |
| Pares Jaccard confirmados (J≥0.75) | 500 |
| Grupos de near-duplicates | 45 |
| Scripts coordenados multi-autor | 2 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 37 | 37 | `Batendo ponto...` |
| 33 | 33 | `KKKKKKKKKKKK tentativa de assassinato?KKKKKKKKKK...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (1):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@ernanigiovanihoffmannboeir9948` | **1** | `59.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@ClaraPeopleRenault` | 21 | 3.791 | 24% | Não |
| `@oreizinhoóris88` | 17 | 3.809 | 18% | Não |
| `@BeaaS2_03` | 14 | 3.879 | 14% | Não |
| `@vansaucerde45` | 12 | 4.172 | 8% | Não |
| `@sophsslp` | 12 | 3.39 | 42% | Não |
| `@Amyziiin` | 10 | 4.001 | 10% | Não |
| `@primeiramentefurry` | 10 | 3.335 | 50% | Não |
| `@detudoumpoucodavivilauren` | 9 | 4.008 | 11% | Não |
| `@yasminqueiroz9441` | 9 | 3.682 | 11% | Não |
| `@luisateles1695` | 9 | 4.277 | 11% | Não |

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

- **Início:** 2026-11-28 12:05:21
- **Fim:** 2026-12-09 00:01:51
- **Duração:** 15116 minutos

**Distribuição por janela de dia** (as 12 maiores de 12):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-11-27 | 2193 | 45.41% |
| 2026-11-28 | 1254 | 25.97% |
| 2026-11-29 | 533 | 11.04% |
| 2026-11-30 | 268 | 5.55% |
| 2026-12-01 | 159 | 3.29% |
| 2026-12-02 | 142 | 2.94% |
| 2026-12-05 | 74 | 1.53% |
| 2026-12-03 | 62 | 1.28% |
| 2026-12-06 | 55 | 1.14% |
| 2026-12-04 | 51 | 1.06% |
| 2026-12-07 | 25 | 0.52% |
| 2026-12-08 | 13 | 0.27% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*