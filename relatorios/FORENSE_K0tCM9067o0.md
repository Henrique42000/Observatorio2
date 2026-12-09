# 🔬 RELATÓRIO FORENSE — `K0tCM9067o0`
> Gerado em: 2026-09-25 15:07:27 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **403** |
| Shannon char médio | **4.013** bits |
| Shannon palavra médio | **3.698** bits |
| Msgs sintéticas estimadas | **3** |
| Scripts coordenados (J≥0.75) | **1** |
| Perfis suspeitos | **3** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E1: 1 frases quase-idênticas (J≥0.75) compartilhadas por até 1 a... | ❌ I | ❌ I | ✅ C |
| E3: 3 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 3.9) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0019] Influence Bots / Controlled Accounts — `ALTO` (77%)
> 3 perfis com alto volume + baixa diversidade léxica (single-topic ratio > 70%) — padrão consistente com bots ou conta controlada

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 398 |
| Pares Jaccard confirmados (J≥0.75) | 2 |
| Grupos de near-duplicates | 1 |
| Scripts coordenados multi-autor | 1 |

**Top Scripts Coordenados:**

| Ocorrências | Autores Distintos | Amostra |
|-------------|-------------------|---------|
| 3 | 1 | `O Movimento MBL aberto berto à todos??
A Nazistas também?
A ...` |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (10):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@andrethunderstudiosbr3783` | **2** | `25.0/100` | Militância Coordenada | None | Indisponível |
| `@mthzzslv` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@wndesigner4995` | **1** | `25.0/100` | Militância Coordenada | None | Indisponível |
| `@gabrielmonteiro3991` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@edwardnigh1765` | **2** | `80.0/100` | Militância Coordenada | None | Inscreveu-se em 15 de nov. de 2012 |
| `@Rafael-sp8mh` | **1** | `33.0/100` | Militância Coordenada | None | Indisponível |
| `@Magno-u7i` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@Leandro_21` | **1** | `30.0/100` | Militância Coordenada | None | Indisponível |
| `@LUBRAX15W40` | **1** | `40.0/100` | Militância Coordenada | None | Inscreveu-se em 3 de mai. de 2008 |
| `@Negator8` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |

**Top Autores por Volume e Entropia:**

| Autor | Mensagens | H_char | Single-Topic Ratio | Suspeito |
|-------|:---------:|:------:|:------------------:|:--------:|
| `@assanosun` | 28 | 4.069 | 7% | Não |
| `@psicólogofeliperippel` | 15 | 4.325 | 13% | Não |
| `@Hellmarco` | 14 | 4.419 | 14% | Não |
| `@whitedeathbr1814` | 9 | 4.348 | 0% | Não |
| `@reinaldoneto4262` | 9 | 4.35 | 0% | Não |
| `@PistoleiroDoVelhoOeste` | 6 | 4.152 | 17% | Não |
| `@puppertheyeen` | 5 | 3.749 | 40% | Não |
| `@usuarioastro6176` | 5 | 3.917 | 20% | Não |
| `@matheusmonsores` | 5 | 4.427 | 0% | Não |
| `@Ruiv-zf2zy` | 5 | 4.216 | 0% | Não |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-24 17:00:00
- **Fim:** 2026-09-25 15:04:00
- **Duração:** 1324 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 23:00 | 99 | **3.89** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*