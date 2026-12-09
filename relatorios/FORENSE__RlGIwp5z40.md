# 🔬 RELATÓRIO FORENSE — `_RlGIwp5z40`
> Gerado em: 2026-11-06 02:18:50 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **70** |
| Shannon char médio | **3.848** bits |
| Shannon palavra médio | **3.23** bits |
| Msgs sintéticas estimadas | **3** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **0** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **0** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E5: 3 mensagens com entropia char < 2.2 bits (4.4% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 1 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 73%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 68 |
| Pares Jaccard confirmados (J≥0.75) | 0 |
| Grupos de near-duplicates | 0 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

✅ *Nenhuma conta previamente cadastrada no Dossiê de Astroturfing foi identificada nesta base.*

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@daciolls` | 10 | 4.365 | 0% | Não |
| `@lucasdoliveira4463` | 9 | 3.799 | 11% | Não |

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
| Buckets distintos | 7 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **🟥 NÃO** |
| Fundamento | resolução temporal de 86400s → janelas de 24 h; cadência por minuto é inexistente |

> ⚠️ **Cadência suprimida nesta base.** Os timestamps não distinguem minutos, logo nenhum pico Z nesta seção mede tráfego — mede a granularidade do tempo relativo entregue pela fonte. A Regra 4 do Tier S (sincronização fala↔chat segundo a segundo) é **inaplicável** e nenhuma inferência de CIB pode apoiar-se em ritmo de envio.

- **Início:** 2026-10-28 14:18:48
- **Fim:** 2026-11-06 00:48:48
- **Duração:** 12150 minutos

**Distribuição por janela de dia** (as 7 maiores de 7):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-11-01 | 18 | 25.71% |
| 2026-11-03 | 12 | 17.14% |
| 2026-11-04 | 12 | 17.14% |
| 2026-10-31 | 12 | 17.14% |
| 2026-11-05 | 11 | 15.71% |
| 2026-11-02 | 4 | 5.71% |
| 2026-10-27 | 1 | 1.43% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*