# 🔬 RELATÓRIO FORENSE — `yW1LTKeaRGs`
> Gerado em: 2026-10-30 16:26:23 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **1,214** |
| Shannon char médio | **3.732** bits |
| Shannon palavra médio | **3.01** bits |
| Msgs sintéticas estimadas | **47** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **16** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E3: 16 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E5: 47 mensagens com entropia char < 2.2 bits (4.1% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 2 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 81%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 16 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 1,156 |
| Pares Jaccard confirmados (J≥0.75) | 99 |
| Grupos de near-duplicates | 10 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (23):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@NandoMouraOficial` | **2** | `50.0/100` | Militância Coordenada | None |  |
| `@wagnerschiavon5155` | **1** | `51.0/100` | Militância Coordenada | None |  |
| `@zonacinzentacortes` | **2** | `55.0/100` | Militância Coordenada | None |  |
| `@Gorillaverde` | **2** | `50.0/100` | Militância Coordenada | None |  |
| `@MR.CL0WN777` | **1** | `60.0/100` | Militância Coordenada | None |  |
| `@GabrielSouza-yh4rs` | **2** | `54.0/100` | Militância Coordenada | None |  |
| `@user-pz6jh` | **2** | `66.0/100` | Militância Coordenada | None |  |
| `@reebotmind3327` | **3** | `61.0/100` | Militância Coordenada | None |  |
| `@As-Caretas-do-Nando` | **2** | `72.0/100` | Militância Coordenada | None |  |
| `@erikgaspar1802` | **1** | `63.0/100` | Militância Coordenada | None |  |
| `@RicCG87` | **1** | `25.0/100` | Militância Coordenada | None | Indisponível |
| `@adeilsondias-e9g` | **1** | `56.0/100` | Militância Coordenada | None |  |
| `@ArthurOliveira-ti7jj` | **1** | `70.0/100` | Militância Coordenada | None | Inscreveu-se em 3 de dez. de 2013 |
| `@igorbarbosa7008` | **1** | `54.0/100` | Militância Coordenada | None |  |
| `@ivonelphantomlord2989` | **1** | `54.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@RuthGonçalves-w6q` | 9 | 3.801 | 11% | Não |
| `@Comentaristadecomentarios` | 9 | 4.088 | 11% | Não |
| `@Lucas_Melero` | 5 | 3.682 | 0% | Não |
| `@agropesca-jacare-c3f` | 5 | 3.443 | 40% | Não |
| `@emanoel4497` | 5 | 3.565 | 20% | Não |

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
| Buckets distintos | 6 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **🟥 NÃO** |
| Fundamento | resolução temporal de 3600s → janelas de 1 h; cadência por minuto é inexistente |

> ⚠️ **Cadência suprimida nesta base.** Os timestamps não distinguem minutos, logo nenhum pico Z nesta seção mede tráfego — mede a granularidade do tempo relativo entregue pela fonte. A Regra 4 do Tier S (sincronização fala↔chat segundo a segundo) é **inaplicável** e nenhuma inferência de CIB pode apoiar-se em ritmo de envio.

- **Início:** 2026-10-30 11:56:16
- **Fim:** 2026-10-30 16:24:46
- **Duração:** 268 minutos

**Distribuição por janela de h** (as 6 maiores de 6):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-10-30 12:00 | 449 | 36.99% |
| 2026-10-30 13:00 | 264 | 21.75% |
| 2026-10-30 11:00 | 236 | 19.44% |
| 2026-10-30 14:00 | 149 | 12.27% |
| 2026-10-30 15:00 | 79 | 6.51% |
| 2026-10-30 16:00 | 37 | 3.05% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*