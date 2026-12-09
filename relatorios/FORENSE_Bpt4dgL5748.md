# 🔬 RELATÓRIO FORENSE — `Bpt4dgL5748`
> Gerado em: 2026-10-29 19:47:07 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **9,729** |
| Shannon char médio | **3.107** bits |
| Shannon palavra médio | **2.087** bits |
| Msgs sintéticas estimadas | **1173** |
| Scripts coordenados (J≥0.75) | **27** |
| Perfis suspeitos | **280** |
| Picos anômalos (Z>3.0) | **5** |
| TTPs DISARM detectados | **4** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 27 frases quase-idênticas (J≥0.75) compartilhadas por até 42... | ❌ I | ❌ I | ✅ C |
| E2: 4 scripts de cópia exata por múltiplos autores diferentes... | ❌ I | ❌ I | ✅ C |
| E3: 280 perfis com comportamento suspeito (volume alto + single-... | ❌ I | ✅ C | ✅ C |
| E4: 5 picos anômalos (Z-score máx = 5.4) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 1173 mensagens com entropia char < 2.2 bits (13.9% do corpus... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 5 | H2: 3 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 99%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0015] Astroturfing (Consenso Artificial) — `CRÍTICO` (99%)
> 27 frases quase-idênticas (J≥0.75) disparadas por ≥3 perfis distintos; 4 scripts de cópia exata multi-autor

### [T0016] Flooding / Narrative Drowning — `ALTO` (78%)
> 1173 mensagens com H_char < 2.2 bits (12.1% do corpus) sugerem flooding por automação ou spam coordenado

### [T0019] Influence Bots / Controlled Accounts — `CRÍTICO` (99%)
> 280 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

### [T0042] Platform Abuse / Weaponized Moderation — `MÉDIO` (75%)
> 5 picos anômalos de tráfego (Z > 3.0) detectados, padrão típico de flooding/reporting coordenado em burst

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 8,449 |
| Pares Jaccard confirmados (J≥0.75) | 1,460 |
| Grupos de near-duplicates | 179 |
| Scripts coordenados multi-autor | 27 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 46 | 42 | `QUE SITE É ESSE?...` |
| 32 | 32 | `Volta BIAAAAAAA...` |
| 23 | 22 | `Bora Lula...` |
| 9 | 7 | `lula eleito...` |
| 4 | 4 | `Lula ganhou...` |
| 4 | 4 | `É LULA PORRA...` |
| 3 | 3 | `vamo Lula...` |
| 2 | 2 | `Lula na frente...` |
| 2 | 2 | `Lula vai ganhar...` |
| 2 | 2 | `BORA LULA PORRA...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (41):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@JoliotFronsac` | **1** | `35.0/100` | Militância Coordenada | None | Inscreveu-se em 25 de dez. de 2007 |
| `@paulo.dos.santos073` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@juliaverissimo55597` | **1** | `65.0/100` | Militância Coordenada | None |  |
| `@ferdinandnedel6363` | **8** | `51.0/100` | Militância Coordenada | None |  |
| `@meatxudjvinilbh29` | **7** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@bansheedg7990` | **1** | `57.0/100` | Militância Coordenada | None |  |
| `@nathancarneiro6895` | **6** | `100.0/100` | Militância Coordenada | None |  |
| `@joaorafaeloliveira1781` | **2** | `63.0/100` | Militância Coordenada | None | Indisponível |
| `@jovemhipocrita` | **15** | `58.0/100` | Militância Coordenada | None |  |
| `@user-jj6tw8mc3q` | **1** | `50.0/100` | Militância Coordenada | None |  |
| `@futebolarte9403` | **2** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@fernandofernandes8112` | **8** | `53.0/100` | Militância Coordenada | None | Inscreveu-se em 16 de mar. de 2015 |
| `@ZK009` | **1** | `51.0/100` | Militância Coordenada | None |  |
| `@Gabrielhov` | **17** | `59.0/100` | Militância Coordenada | None |  |
| `@hauenderson.santos` | **10** | `15.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@joaolobo.brazil` | 321 | 2.768 | 67% | Não |
| `@irruá_dheyvdson` | 111 | 2.262 | 84% | 🚨 Sim |
| `@pxcchss__` | 77 | 2.629 | 60% | Não |
| `@gabrielmacedo6` | 58 | 2.474 | 91% | 🚨 Sim |
| `@PhanThomasTheGhostBoy` | 57 | 3.187 | 30% | Não |
| `@PedroExKatyusho` | 56 | 3.129 | 48% | Não |
| `@maiconoliveira4221` | 48 | 3.417 | 29% | Não |
| `@bruNotfear` | 44 | 1.865 | 84% | 🚨 Sim |
| `@unkownname8892sa` | 41 | 3.497 | 29% | Não |
| `@joabin4268` | 41 | 4.02 | 10% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal por item | **1 s** |
| Janela de agregação usada | 60 s |
| Buckets distintos | 280 |
| % de tempos alinhados a hora | 0.0% |
| % de tempos alinhados a dia | 0.0% |
| Cadência apta a evidenciar rajada | **✅ SIM** |
| Fundamento | timestamps de segundos reais (live chat / coleta fina) |

- **Início:** 2026-10-25 17:40:12
- **Fim:** 2026-10-29 19:13:25
- **Duração:** 5853 minutos

**Picos Anômalos (Z > 3.0):**

| Janela | Msgs | Z-Score |
|--------|----------|---------|
| 2026-10-25 19:05 | 157 | **5.38** |
| 2026-10-25 18:39 | 138 | **4.54** |
| 2026-10-25 19:08 | 132 | **4.28** |
| 2026-10-25 19:02 | 111 | **3.36** |
| 2026-10-25 20:44 | 109 | **3.27** |

**Distribuição por janela de min** (as 12 maiores de 280):

| Janela | Msgs | % da base |
| :--- | ---: | ---: |
| 2026-10-26 07:39 | 344 | 3.54% |
| 2026-10-25 19:05 | 157 | 1.61% |
| 2026-10-25 18:39 | 138 | 1.42% |
| 2026-10-25 19:08 | 132 | 1.36% |
| 2026-10-25 19:02 | 111 | 1.14% |
| 2026-10-25 20:44 | 109 | 1.12% |
| 2026-10-25 19:07 | 101 | 1.04% |
| 2026-10-25 21:11 | 98 | 1.01% |
| 2026-10-25 21:12 | 97 | 1.00% |
| 2026-10-25 19:41 | 93 | 0.96% |
| 2026-10-25 20:48 | 86 | 0.88% |
| 2026-10-25 19:04 | 85 | 0.87% |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*