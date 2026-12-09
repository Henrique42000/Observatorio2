# DOSSIE R209 | VOLUME 03: TELEMETRIA FORENSE DE PUBLICO, ENGAGEMENT & PROTOCOLO 7 CAMADAS (MOTOR V2)
## Entenda o caos que derrubou o presidente do Paraguai | Canal: TV Coiote

---

### CADEIA DE CUSTODIA E INTEGRIDADE PROBATORIA (SHA-256)
* **Comentarios Minerados:** [`dados/comments/comments_90I1ZaTyOVc.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/comments/comments_90I1ZaTyOVc.json) | Hash: `54788422be62722df040c0ce42155b32a147bfbd393237cd8ad4c63739353f08`
* **Telemetria Forense:** [`dados/forense/forense_90I1ZaTyOVc.json`](file:///c:/Users/Henrique/Documents/Observatório/dados/forense/forense_90I1ZaTyOVc.json) | Hash: `9ecce4a1eee729fc884e827c367ab8231f15dffd81e2cb97770c4a46455c9e4c`

---

## 7. Auditoria de Engajamento & Superchats

| Métrica de Engajamento | Valor Bruto / Índice | Interpretação Pericial |
| :--- | :--- | :--- |
| **Visualizações Consolidadas** | 16,944 visualizações | Volume de alcance do vídeo |
| **Likes Confirmados** | 1,249 curtidas | Ratio Likes/Views: **7.37%** |
| **Comentários Processados** | 161 comentários auditados | |
| **Autores Únicos Identificados** | 113 autores | |
| **Autores de Msg Única (Orgânicos)** | 91 (80%) | |
| **Taxa Global de Engajamento** | **8.322%** | |

---

## 8. Protocolo Forense em 7 Camadas (Motor V2)

### Camada 1: Telemetria & Deteccao de Rajadas (Burst Detection)
* **Periodo:** 2026-11-05 17:45:45 → 2026-11-05 23:45:45 (360 min)

**Qualidade temporal da base (gate da Regra 4):**

| Grandeza | Valor |
| :--- | :--- |
| Resolução temporal mediana | 3600 s |
| Janela de agregação | 3600 s |
| Buckets distintos | 7 |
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
* **Entropia de Caractere Media ($H_{char}$):** $4.006$ bits/char
* **Entropia de Palavra Media ($H_{palavra}$):** $3.478$ bits/token
* **Herdan's C Medio:** $0.973$
* **Mensagens Sinteticas Estimadas ($H_{char} < 2{,}2$):** **2 mensagens**
* **Mensagens Organicas Estimadas:** 152

### Camada 3: Deteccao de Quase-Duplicatas (MinHash + LSH)
* **Textos Analisados:** 156 | **Textos Unicos:** 156
* **Pares Jaccard Confirmados (J >= 0,75):** 0
* **Scripts Politicos CONFIRMADOS:** 0
* **Scripts SUSPEITOS:** 0


* Nenhum script suspeito detectado.

### Camada 4: Profiling de Autores & Cruzamento com a Watchlist do Observatorio

**CONTAS CADASTRADAS NA WATCHLIST DETECTADAS: 2**

| Autor (@handle) | IMC Score | Msgs | Status | Classificacao |
| :--- | :---: | :---: | :--- | :--- |
| **@BolsonaroDeCalcinha-p1x** | 51.0 | 1 | Militância Coordenada | 📌 Registrado |
| **@edsonandrade.person** | 57.0 | 1 | Militância Coordenada | 📌 Registrado |

**Top Spammers (maior volume):**

| Autor | Msgs | $H_{char}$ | Single-Topic Ratio |
| :--- | :---: | :---: | :---: |
| `@marcossinceromoajzbwk` | 7 | 4.037 | 0% |
| `@telmarodriguesdasilva445` | 6 | 3.645 | 50% |
| `@ClaudioJuniorJR` | 6 | 3.962 | 16% |
| `@erikkernfeldbentenmullerla1732` | 6 | 4.213 | 0% |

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

A análise forense da base de 161 comentários coletados pelo motor unificado revela uma audiência altamente politizada, atenta aos desdobramentos geopolíticos do Cone Sul e particularmente interessada nas interfaces entre o liberalismo econômico paraguaio e a realidade institucional brasileira:

1. **Sátira Política ao Modelo Econômico Paraguaio:** Diversos comentários de grande repercussão exploram a ironia entre a propaganda da "Suíça da América Latina" e o colapso bancário instantâneo:
   - `@pedroDkssia` (73 👍): *"Mas o iPhone é barato, pow..."*
   - `@JoguiGuedes` (57 👍): *"Mas certamente a Suiça da américa latina vai sair dessa kkkkkkkkkk..."*
   - `@caioaco1493` (53 👍): *"É o Collor Paraguaio...."*
2. **Repercussão sobre Refugiados e Foragidos do 8 de Janeiro:** O público brasileiro associou imediatamente a derrocada financeira aos indivíduos foragidos que escolheram o Paraguai como refúgio:
   - `@lumaerex` (59 👍): *"Só não aceito devolução dos "patriotas" que estão lá..."*
   - `@MarcusValerioXR` (50 👍): *"Os paraguaios podem ficar tranquilos. Os bravos brasileiros bolsonaristas recém chegados estarão dispostos a trabalhar t..."*
3. **Confronto com Ideários Neoliberais e o Papel do Estado:** Vários usuários destacam que, nos momentos de falência bancária privada, é o socorro estatal e os fundos públicos de garantia que evitam o colapso absoluto da economia, desmentindo o dogma da auto-regulação pura de mercado.
