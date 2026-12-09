# DOSSIE R213 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## "O Brasil me roubou isso": o desabafo de quem trocou o país pelo Paraguai | Canal: Brasil Paralelo

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_Whe1UmvzvUI.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_Whe1UmvzvUI.json) | Hash: `ee9003fdc7614212ad4f64c9c449522996e5f615bd240574db7ea8a80ebcc108`
* **Telemetria Forense:** [`dados/forense/forense_Whe1UmvzvUI.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_Whe1UmvzvUI.json) | Hash: `077aa2ff39f76164be37e1492c8d7ead815750f66413363bd3e6688a615529df`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 18,760 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 832 curtidas | Ratio Likes/Views: **4.43%** |
| **Comentários Processados** | 39 comentários auditados | |
| **Autores Únicos Identificados** | 35 autores | |
| **Autores de Msg Única (Orgânicos)** | 31 (88%) | |
| **Taxa Global de Engajamento** | **4.643%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-04 14:18:56 → 2026-11-05 18:48:56 (1710 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 86400 s |
| Janela de agregação | 86400 s |
| Buckets distintos | 2 |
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
* **Entropia de Caractere Media ($H_{char}$):** $4.118$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.946$ bits/token
* **Herdan's C Medio:** $0.97$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$):** **0 mensagens**
* **Mensagens Organicas Estimadas:** 37

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 38 | **Textos Unicos:** 38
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
| — | — | — | Nenhum spammer de alto volume |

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
| (dados insuficientes para matriz) | — | — | — |
| **Escores de Inconsistencia** | **0** | **0** | **0** |
| **Classificacao / Veredito** | 0 | 0 | 0 |

**Conclusao Forense:** Hipotese vencedora: **H1: Reação Popular Orgânica e Espontânea**
