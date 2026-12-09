# 🔬 RELATÓRIO FORENSE — `DeXz10Vo_jk`
> Gerado em: 2026-09-25 13:27:57 | Motor: motor_forense_v2.py | Protocolo: 7 Camadas

---

## 📊 SUMÁRIO EXECUTIVO

| Métrica | Valor |
|---------|-------|
| Total de mensagens analisadas | **97** |
| Shannon char médio | **3.821** bits |
| Shannon palavra médio | **3.644** bits |
| Msgs sintéticas estimadas | **6** |
| Scripts coordenados (J≥0.75) | **0** |
| Perfis suspeitos | **2** |
| Picos anômalos (Z>3.0) | **1** |
| TTPs DISARM detectados | **1** |
| Hipótese ACH vencedora | **H3: Operação de Influência Coordenada (CIB / Astroturfing)** |

---

## 🧮 CAMADA 7 — MATRIZ ACH/HEUER

| Evidência | H1 | H2 | H3 |
|-----------|---|---|---|
| E3: 2 perfis com comportamento suspeito (volume alto + single-to... | ❌ I | ✅ C | ✅ C |
| E4: 1 picos anômalos (Z-score máx = 6.4) em janelas de 1 minuto... | ❌ I | ✅ C | ✅ C |
| E5: 6 mensagens com entropia char < 2.2 bits (6.3% do corpus)... | ❌ I | ❌ I | ✅ C |

**Placar de Inconsistências:** H1: 3 | H2: 1 | H3: 0

**🏆 Hipótese Vencedora:** H3: Operação de Influência Coordenada (CIB / Astroturfing)
**Confiança:** 89%

---

## 🎯 CAMADA 6 — MAPEAMENTO DISARM TTPs

### [T0016] Flooding / Narrative Drowning — `ALTO` (69%)
> 6 mensagens com H_char < 2.2 bits (6.2% do corpus) sugerem flooding por automação ou spam coordenado

---

## 🔍 CAMADA 3 — NEAR-DUPLICATES (MinHash + LSH)

| Métrica | Valor |
|---------|-------|
| Textos analisados | 95 |
| Pares Jaccard confirmados (J≥0.75) | 1 |
| Grupos de near-duplicates | 1 |
| Scripts coordenados multi-autor | 0 |

---

## 🕵️ CAMADA 4 — PROFILING DE AUTORES & BASE DE ASTROTURFING

### 🚨 Contas Registradas no Dossiê de Astroturfing Detectadas (7):

| Autor | Msgs no Vídeo | IMC Score | Grau Certeza | Polo Militância | Data Registro |
|-------|:-------------:|:---------:|:------------:|:----------------|:-------------:|
| `@fundamentalistaIsento` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@HanrryMG42` | **1** | `23.0/100` | Militância Coordenada | None | Indisponível |
| `@EfsunDoVelhoTestamento` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@MarcosVinicius-vh4uk` | **2** | `25.0/100` | Militância Coordenada | None | Inscreveu-se em 10 de fev. de 2021 |
| `@Thiagoventura12` | **2** | `15.0/100` | Militância Coordenada | None | Indisponível |
| `@tonyneto6228` | **1** | `70.0/100` | Militância Coordenada | None | Indisponível |
| `@joaopedroalexandre8873` | **1** | `15.0/100` | Militância Coordenada | None | Indisponível |

---

## 🕸️ CAMADA 5 — REDE DE COORDENAÇÃO (GRAFO BIPARTIDO)

- **Total de autores coordenados em rede:** 0
- **Total de frases de ligação compartilhadas:** 0
- **Densidade da rede:** 0

---

## ⏱️ CAMADA 1 — TELEMETRIA + BURST DETECTION

- **Início:** 2026-09-25 12:00:00
- **Fim:** 2026-09-25 13:26:00
- **Duração:** 86 minutos

**Picos Anômalos (Z > 3.0):**

| Minuto | Msgs/min | Z-Score |
|--------|----------|---------|
| 12:00 | 30 | **6.38** |

---

*Relatório gerado pelo Motor Forense V2 — Observatório 2026*