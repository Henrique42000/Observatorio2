# DOSSIE R212 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## O que fica depois de conhecer o Paraguai de perto | Canal: Brasil Paralelo

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments__RlGIwp5z40.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments__RlGIwp5z40.json) | Hash: `2bc2c3129cde59ae65ebf043df9db84173364616c0d013ae805c59b077073c2a`
* **Telemetria Forense:** [`dados/forense/forense__RlGIwp5z40.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense__RlGIwp5z40.json) | Hash: `a01df1adf000085593e48fc4d4b83968d1783ca96e7675aaffdd7ae9ee5889af`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 52,415 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 1,011 curtidas | Ratio Likes/Views: **1.93%** |
| **Comentários Processados** | 70 comentários auditados | |
| **Autores Únicos Identificados** | 39 autores | |
| **Autores de Msg Única (Orgânicos)** | 29 (74%) | |
| **Taxa Global de Engajamento** | **2.062%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-10-28 14:18:48 → 2026-11-06 00:48:48 (12150 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 86400 s |
| Janela de agregação | 86400 s |
| Buckets distintos | 7 |
| Cadência apta a evidenciar rajada | **NÃO** |
| Fundamento | resolução temporal de 86400s → janelas de 24 h; cadência por minuto é inexistente |

`cadencia_valida = false`

> ⚠️ **Picos Anomalos (Z > 3,0): Não aplicável.**
>
> Os timestamps não distinguem minutos; nenhum pico Z nesta seção mede tráfego. A Regra 4 do Tier S é inaplicável e nenhuma inferência de coordenação pode apoiar-se em ritmo de envio.

**Conclusões não autorizadas por esta base:**
* Não é possível afirmar ausência de coordenação — a base não mede rajada.
* Não é possível afirmar presença de picos coordenados.
* Não é possível sincronizar fala do vídeo e chat segundo a segundo (Regra 4 do Tier S).
* Não é possível calcular ritmo de envio por minuto.

### Camada 2: Entropia de Shannon Multinivel + Herdan's C
* **Entropia de Caractere Media ($H_{char}$):** $3.848$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.23$ bits/token
* **Herdan's C Medio:** $0.954$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$):** **3 mensagens**
* **Mensagens Organicas Estimadas:** 61

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 68 | **Textos Unicos:** 68
* **Pares Jaccard Confirmados (J >= 0,75):** 0
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 0


* Nenhum script suspeito detectado.

### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 0**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| — | — | — | — | Nenhuma conta da Watchlist detectada |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@daciolls` | 10 | 4.365 | 0% |
| `@lucasdoliveira4463` | 9 | 3.799 | 11% |

**Total de Perfis Suspeitos (alto volume + baixa diversidade):** 0

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** 0
* **Nos na Rede (autores):** 0
* **Arestas (participacoes):** 0

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* Nenhum TTP com limiar de confiança atingido detectado.

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |
| :--- | :---: | :---: | :---: |
| **3 mensagens com entropia char < 2.2 bits (4.4% do corpus)** | I | I | C |
| **Escores de Inconsistencia** | **1** | **1** | **0** |
| **Classificacao / Veredito** | 1 | 1 | 🟢 **VENCEDORA** |

**Conclusao Forense:** Hipotese vencedora: **H3: Operação de Influência Coordenada (CIB / Astroturfing) (73%)**
