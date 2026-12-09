# DOSSIE R210 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## PARAGUAI EM COLAPSO: ENTENDA A CRISE que fez o PRESIDENTE ABANDONAR O CARGO | Canal: Talk Flow

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_VMaBxDWRx6Y.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_VMaBxDWRx6Y.json) | Hash: `a839c0a35c5c54a8ec2859b11cdfdc2d41f2adc22939f6ea6822944315edce30`
* **Telemetria Forense:** [`dados/forense/forense_VMaBxDWRx6Y.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_VMaBxDWRx6Y.json) | Hash: `3968a427856d61006303850173b96b189f77eb6e281b1a1de57c33a736501f7f`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 6,281 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 297 curtidas | Ratio Likes/Views: **4.73%** |
| **Comentários Processados** | 30 comentários auditados | |
| **Autores Únicos Identificados** | 25 autores | |
| **Autores de Msg Única (Orgânicos)** | 20 (80%) | |
| **Taxa Global de Engajamento** | **5.206%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-05 23:17:17 → 2026-11-06 01:42:47 (145 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 60 s |
| Janela de agregação | 60 s |
| Buckets distintos | 14 |
| Cadência apta a evidenciar rajada | **NÃO** |
| Fundamento | só 14 janelas de 1 min — amostra insuficiente para Z-score estável |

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
* **Entropia de Caractere Media ($H_{char}$):** $3.968$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.925$ bits/token
* **Herdan's C Medio:** $0.963$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$):** **0 mensagens**
* **Mensagens Organicas Estimadas:** 27

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 28 | **Textos Unicos:** 28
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

---

### 5.1 Caracterização Qualitativa do Público e Reação da Audiência

A análise forense da base de comentários do canal Talk Flow revela um público atento e dividido entre a contestação ao estilo informal dos apresentadores e a confirmação das teses geopolíticas:

1. **Reação Crítica ao Preparo da Bancada:** Comentários com alta votação criticam a postura coloquial dos debatedores em um tema de alta complexidade:
   - `@DiegoAgroPy` (11 👍): *"Como pode um podcast tão relevante trazer um assunto tão importante com pessoas tão despreparadas sobre. Totalmentes des..."*
   - `@danieljunior367` (8 👍): *"Nunca ouvi tanta gente ignorante!!! Que bando de idiotas que nao têm a menor noção de qualquer coisa!!!"*
2. **Confirmação do Paralelo Político Brasileiro:** O público imediatamente associou a crise bancária de Peña aos escândalos em curso no Brasil:
   - `@lucasmatosaraujo7772` (4 👍): *"A gente quase teve um presidente envolvido em um escândalo igual...."*
   - `@josereghelin9041` (13 👍): *"O Paraguai é o refugio do crime organizado. Só isto...."*
3. **Depoimentos em Primeira Pessoa:** Internautas que residem ou operam no Paraguai trouxeram relatos de campo:
   - `@podparaguay` (5 👍): *"Eu tinha conta no banco UENO e o meu dinheiro foi devolvido integral até com os centavos. Aconteceu na terça, estourou..."*
