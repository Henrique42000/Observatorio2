# DOSSIE R204 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## Flávio Bolsonaro dá as costas a 60 milhões de eleitores; erra o alvo e vira o alvo | Josias | Canal: UOL

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_AL1BulTW7To.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_AL1BulTW7To.json) | Hash: `07285b1fd747e892836dc9d287dbcf062703428e3574da41bc376e116770e22e`
* **Telemetria Forense:** [`dados/forense/forense_AL1BulTW7To.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_AL1BulTW7To.json) | Hash: `43d31f3d0882f22d4b02091d7e47706eaf10f278365585d21efc23ee41c7fe12`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 32,517 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 3,179 curtidas | Ratio Likes/Views: **9.78%** |
| **Comentários Processados** | 252 comentários auditados | |
| **Autores Únicos Identificados** | 195 autores | |
| **Autores de Msg Única (Orgânicos)** | 158 (81%) | |
| **Taxa Global de Engajamento** | **9.78%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-10-29 11:00:00 → 2026-10-29 13:04:27 (124 min)
* **Picos Anomalos (Z > 3,0):**
     * 2026-10-29 12:00 BRT → 116 msgs/min | Z = 6.89

### Camada 2: Entropia de Shannon Multinivel + Herdan's C
* **Entropia de Caractere Media ($H_{char}$):** $3.945$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.399$ bits/token
* **Herdan's C Medio:** $0.975$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$):** **1 mensagens**
* **Mensagens Organicas Estimadas:** 234

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 242 | **Textos Unicos:** 242
* **Pares Jaccard Confirmados (J >= 0,75):** 3
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 3


**Scripts Suspeitos:**
| Script | Ocorr. | Autores |
| :--- | :---: | :---: |
| *"​ @marceloharuo3146 😂😂😂😂😂😂..."* | 2x | 2 autores |
| *"Nós Nordestinos, estamos sendo atacados nas redes e até mesm..."* | 2x | 1 autores |
| *"Fabíola não está usando eufemismo. Sugiro comprar um dicioná..."* | 2x | 1 autores |


### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 1**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@ElizeuKorreia_14** | 43.0 | 2 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@EditorRicardo` | 5 | 4.403 | 0% |
| `@JCard996` | 5 | 3.805 | 40% |

**Total de Perfis Suspeitos (alto volume + baixa diversidade):** 2

### Camada 5: Rede de Coordenacao (Grafo Bipartido)
* **Frases Coordenadas Mapeadas:** 0
* **Nos na Rede (autores):** 0
* **Arestas (participacoes):** 0

### Camada 6: Mapeamento de TTPs pelo Framework DISARM (MITRE IO)
* Nenhum TTP com limiar de confiança atingido detectado.

### Camada 7: Matriz ACH Automatica (CIA / Heuer)

| Evidência Observada | $H_1$ | $H_2$ | $H_3$ |
| :--- | :---: | :---: | :---: |
| **2 perfis com comportamento suspeito (volume alto + single-topic > 70%)** | I | C | C |
| **1 picos anômalos (Z-score máx = 6.9) em janelas de 1 minuto** | I | C | C |
| **Escores de Inconsistencia** | **2** | **0** | **0** |
| **Classificacao / Veredito** | 2 | 🟢 **VENCEDORA** | 0 |

**Conclusao Forense:** Hipotese vencedora: **H2: Militância Emocional Sem Coordenação Central**
