# DOSSIE R211 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## CRISE FINANCEIRA FAZ PRESIDENTE DO PARAGUAI RENUNCIAR | Canal: DESCE A LETRA SHOW - CUTS

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_SbEoIRAmoRI.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_SbEoIRAmoRI.json) | Hash: `fa5549625ba63ab68d02733609c1c0e0388d5c0dfc871f250ba1be5ef6e13fc1`
* **Telemetria Forense:** [`dados/forense/forense_SbEoIRAmoRI.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_SbEoIRAmoRI.json) | Hash: `ae1d5ee53280b13b79f09af95ab8d8f4401126cafef36cadb781ab30d517e542`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 53,195 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 2,308 curtidas | Ratio Likes/Views: **4.34%** |
| **Comentários Processados** | 69 comentários auditados | |
| **Autores Únicos Identificados** | 65 autores | |
| **Autores de Msg Única (Orgânicos)** | 61 (93%) | |
| **Taxa Global de Engajamento** | **4.468%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-05 16:48:35 → 2026-11-06 01:41:05 (532 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 3600 s |
| Janela de agregação | 3600 s |
| Buckets distintos | 10 |
| Cadência apta a evidenciar rajada | **NÃO** |
| Fundamento | resolução temporal de 3600s → janelas de 1 h; cadência por minuto é inexistente |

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
* **Entropia de Caractere Media ($H_{char}$):** $3.818$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.442$ bits/token
* **Herdan's C Medio:** $0.961$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$):** **1 mensagens**
* **Mensagens Organicas Estimadas:** 63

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

A análise forense da base de 69 comentários do Desce a Letra Show registra uma audiência engajada, altamente coesa em sua rejeição ao bolsonarismo e propensa ao humor sarcástico diante da derrocada paraguaia:

1. **Ironia Direta com a Brasil Paralelo:** O público identificou prontamente a conexão denunciada no vídeo:
   - `@gicangica` (55 👍): *"Brasil Paralerdo 😂"*
   - `@GustavoOliveira26138` (44 👍): *"O gado tá zicado! Tem que benzer, jogar um sal grosso, rezar um pai nosso que o negócio tá tenso 😂😂😂"*
2. **Repúdio aos Foragidos do 8 de Janeiro:** Reações contundentes contra pedidos de anistia ou repatriação com dinheiro público:
   - `@paulayldrm6252` (58 👍): *"Não tenho um pingo de dó, esse cara é pastor e disse o Itamaraty tinha a obrigação de repatriá-lo, pq ele precisa votar..."*
   - `@brunoblueti` (30 👍): *"Fico triste pelos Paraguaios, agora pelos gados 'fouda-se'......"*
3. **Senso de Justiça Cívica e Ironia Histórica:** Comentários comemoram a velocidade com que a propaganda de "paraíso sem impostos" foi desmascarada pelos fatos materiais da quebra bancária.
