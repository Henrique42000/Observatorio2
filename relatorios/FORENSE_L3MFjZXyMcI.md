# 🔬 RELATÓRIO FORENSE — `L3MFjZXyMcI`
> Gerado em: 2026-10-07 00:54:06 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **5,711** |
| Shannon char médio | **3.737** bits |
| Shannon palavra médio | **3.065** bits |
| Msgs sintéticas estimadas | **210** |
| Scripts coordenados (J≥0.75) | **8** |
| Perfis suspeitos | **20** |
| Picos anômalos (Z>3.0) | **0** |
| TTPs DISARM detectados | **2** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 8 frases quase-idênticas (J≥0.75) compartilhadas por até 3 a... | ❌ I | ❌ I | ✅ C |
| E3: 20 perfis com comportamento suspeito (volume alto + single-t... | ❌ I | ✅ C | ✅ C |
| E5: 210 mensagens com entropia char < 2.2 bits (3.8% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 2 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 94%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (94%)
> 8 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 0 scripts de cópia exata multi-autor

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 20 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 5,474 |
| Pares Jaccard confirmados (J≥0.75) | 1,013 |
| Grupos de near-duplicates | 104 |
| Scripts coordenados multi-autor | 8 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 3 | 3 | `Missão cumprida 😂😂😂😂😂😂😂😂...` |
| 2 | 2 | `parabéns nando missão cumprida 🎉...` |
| 2 | 2 | `Você vai renunciar sim lkkkkk...` |
| 2 | 2 | `“missão" , concluída com sucesso kkkkk...` |
| 2 | 2 | `O Nando tem mais inscritos que o Renan teve de votos kkkkkkk...` |
| 2 | 2 | `grande parte dos votos que as felinas perderam vieram do seu...` |
| 2 | 2 | `Missão cumprida Nando🎉...` |
| 2 | 2 | `2%? voce vai querer simmmmmmm...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (134):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@NandoMouraOficial` | **7** | `50.0/100` | Militância Coordenada | None |  |
| `@Alex-d1f5e` | **4** | `100.0/100` | Militância Coordenada | None |  |
| `@Ilvanete47` | **5** | `87.0/100` | Militância Coordenada | None |  |
| `@antoniomendonca8352` | **1** | `83.0/100` | Militância Coordenada | None |  |
| `@diegoolimpio7756` | **1** | `61.0/100` | Militância Coordenada | None |  |
| `@evertonjovito` | **1** | `71.0/100` | Militância Coordenada | None |  |
| `@carolpd20` | **2** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@Leandro97Silva28` | **5** | `67.0/100` | Militância Coordenada | None |  |
| `@alysson7231` | **2** | `84.0/100` | Militância Coordenada | None |  |
| `@perrykkjj` | **1** | `91.0/100` | Militância Coordenada | None |  |
| `@OliverStudartStudart` | **3** | `100.0/100` | Militância Coordenada | None | Inscreveu-se em 6 de mar. de 2025 |
| `@artursouzika` | **1** | `63.0/100` | Militância Coordenada | None |  |
| `@PAUNOMOLUSCO` | **4** | `95.0/100` | Militância Coordenada | None | Indisponível |
| `@Soldier2025z` | **1** | `54.0/100` | Militância Coordenada | None |  |
| `@luismateus3845` | **1** | `54.0/100` | Militância Coordenada | None |  |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@JoãoVictorFerreira-v1i` | 18 | 3.736 | 39% | 🚨 Sim |
| `@BrunoJoseTardim` | 13 | 3.121 | 38% | Não |
| `@Lovelyyyaa-g4l` | 10 | 4.219 | 0% | Não |
| `@musiquinhasdaoras` | 9 | 3.966 | 11% | Não |
| `@CavaloMarítimo` | 8 | 4.064 | 25% | Não |
| `@gilvandasilva5879` | 8 | 3.8 | 25% | Não |
| `@pedroferreiradasilvajr239` | 8 | 4.318 | 0% | 🚨 Sim |
| `@itriopeixoto9245` | 8 | 3.925 | 12% | Não |
| `@LeoFreitasp` | 8 | 3.562 | 38% | Não |
| `@NandoMouraOficial` | 7 | 3.885 | 29% | 🚨 Sim |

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

- **Início:** 2026-10-05 12:53:38
- **Fim:** 2026-10-07 00:51:08
- **Duração:** 2157 minutos

**Distribuição por janela de dia** (as 3 maiores de 3):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-10-04 | 5247 | 91.88% |
| 2026-10-05 | 424 | 7.42% |
| 2026-10-06 | 40 | 0.70% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*