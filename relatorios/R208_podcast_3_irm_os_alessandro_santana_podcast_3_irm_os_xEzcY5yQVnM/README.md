# DOSSIE R208 — Alessandro Santana - Podcast 3 Irmãos
## Canal: Podcast 3 irmãos | ID: `xEzcY5yQVnM`

### ESTRUTURA DO DOSSIE TRIPTICO

| Volume | Arquivo | Conteudo |
| :--- | :--- | :--- |
| **01 — Central** | [`01_RELATORIO_CENTRAL.md`](file:///c:/Users/Henrique/Documents/Observatório/relatorios/R208_podcast_3_irm_os_alessandro_santana_podcast_3_irm_os_xEzcY5yQVnM/01_RELATORIO_CENTRAL.md) | Sintese, Cena, Tríade, Prognostico |
| **02 — Verificacao** | [`02_VERIFICACAO_FALAS_E_DADOS.md`](file:///c:/Users/Henrique/Documents/Observatório/relatorios/R208_podcast_3_irm_os_alessandro_santana_podcast_3_irm_os_xEzcY5yQVnM/02_VERIFICACAO_FALAS_E_DADOS.md) | Verbatim, Admiralty, Juridico, Contraditorio |
| **03 — Forense** | [`03_ANALISE_PUBLICO_E_CHAT.md`](file:///c:/Users/Henrique/Documents/Observatório/relatorios/R208_podcast_3_irm_os_alessandro_santana_podcast_3_irm_os_xEzcY5yQVnM/03_ANALISE_PUBLICO_E_CHAT.md) | Engajamento, Shannon, MinHash, DISARM, ACH + Catalogo de Atores e Inclinacao do Publico |

### CADEIA DE CUSTODIA (SHA-256)
| Arquivo | Hash |
| :--- | :--- |
| `meta_xEzcY5yQVnM.json` | `6f6f405a209c9ef909c32eb4795f0687836707827d7f525269c3cf7f4b021a9a` |
| `transcript_xEzcY5yQVnM.txt` | `86b85ba633ecd1cd2afcd2c26e7a08c879e9564f53e646a472c8f19d546a045b` |
| `comments_xEzcY5yQVnM.json` | `d7e21bbc67196c968855557bede8082654aac7007a29db744261cfb415e8ee2d` |
| `forense_xEzcY5yQVnM.json` | `aca0091320589f773a282458c848ca000dcb30694fae90f77a16dc5d0c76f99a` |

### VEREDITO ACH: **H1: Reação Popular Orgânica e Espontânea**

### GATE TEMPORAL (Vol. 03): **cadência suprimida** — resolução mediana de 86400 s, janela de 86400 s; a Regra 4 do Tier S é inaplicável a esta base.

---

### NOTA DE LEITURA, INSTRUMENTO E PENDÊNCIAS

**O objeto em uma linha.** Alessandro Santana ("Canal do Negão") no Podcast 3 Irmãos, ao vivo em 31/10/2026,
3 h 43 min 12 s (13.392 s), D+6 do segundo turno. A matriz probatória do Volume 02 classificou **33 alegações**:
11 A1 (provadas com duas ou mais fontes), 4 B2, 10 C3 (cifra, órgão ou ano trocados), 6 D4, 3 E5 e **1 F6** —
a única refutação seca é técnica e diz de terceiro (a pena do art. 33 da Lei 11.343/2006 é de 5 a 15 anos,
não de 8 a 15).

**Duas falhas de instrumento, declaradas antes de qualquer conclusão.**

1. **Não existe chat ao vivo neste acervo.** `dados/live/live_chat_xEzcY5yQVnM_stream.jsonl` tem **0 bytes**.
   A Regra 4 do Tier S (sincronização fala ↔ rajada de chat, $Z > 3{,}0$) é **inaplicável**, e o gate publicado
   no Volume 03 é **NÃO**. A análise de público recai inteiramente sobre os 291 comentários permanentes.
2. **Os comentários têm resolução de 24 h, não de minuto.** 197 de 291 declaram apenas "1 day ago";
   `resolucao_seg` = 86400 s em 224 deles. Cadência por minuto é inexistente, e `cadencia_valida = false`.
   Somam-se a isso duas contradições do coletor registradas no Volume 03 (§9.0): `is_reply = true` nos 291
   comentários enquanto `parent_id = "root"` em 171 — a árvore de respostas não é recuperável neste acervo.

**Como a Asa A foi produzida (e por que é confiável).** As seções 3, 4, 5 e 6 do Volume 02 foram geradas por
parser mecânico a partir dos três mapas primários do transcript, com **reancoragem temporal** pelo mesmo
métrico do linter (janela ±15 s, limiar de cobertura 0,90): o segundo exibido é aquele em que a cobertura do
texto é máxima. **8 linhas foram descartadas** por não atingirem o limiar e estão listadas com o motivo em
`tmp_probe/r208_descartadas.txt`. Auditoria desta montagem: **1.095 citações verificadas, 0 abaixo do limiar**
(C10), 926 timestamps únicos dentro da duração do vídeo (C09).

**Veredito forense do público.** Motor V2 sobre 291 comentários: 287 textos únicos, **0 pares por Jaccard**,
**0 scripts coordenados**, grafo de coordenação vazio, entropia média de caracteres **4,003** (faixa humana),
180 autores distintos, **0 perfis suspeitos**, DISARM sem TTP acima do limiar. ACH: **H1 (reação popular
orgânica) vence** com 0 inconsistências contra 0 e 0 — vitória por ausência de competição, não por margem;
o motor não quantificou confiança, e por isso o Volume 03 registra H1 como conclusão de instrumento
(limpeza forense da base), não como prova de que o público aprovou o convidado. A inclinação medida por marcador lexical, porém, é severa contra ele:
30 comentários criticam seu método contra 15 que o apoiam, e a expressão "senso comum" aparece 18 vezes.

**Pendências abertas (não fingir que fecharam).**

* Vínculo do convidado com a Jovem Pan: sem contrato, entrada ou saída localizados — só fecha com documento (linha 10, E5).
* Caso "demitido do Magalu por fazer o L": não localizado, e a cadeia de prova é de ouvir-dizer (linha 13, E5).
* Hipótese de demissões encenadas: **não comprovada e não refutada** — exige revalidação se sair desmentido de verificadora (linha 14, D4).
* Alegações finais da defesa de Cariani pendentes no dossiê R207: as linhas 30 e 31 deste volume devem ser reavaliadas com a sentença.
* Não existe persona cadastrada para Alessandro Santana: recomendação de abrir **RP-05** para que a Regra 5 (confronto com dossiês de personas) passe a valer por comparação neste canal.

### ARTEFATOS DA CADEIA (brutos e de trabalho)

| Artefato | Papel |
| :--- | :--- |
| [`transcript_ts_xEzcY5yQVnM.txt`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/transcripts/transcript_ts_xEzcY5yQVnM.txt) | ASR com timestamps de segundos (base de toda a Asa A) |
| [`transcript_xEzcY5yQVnM.txt`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/transcripts/transcript_xEzcY5yQVnM.txt) | ASR corrido, sem marcas de tempo |
| [`segments_ts_xEzcY5yQVnM.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/transcripts/segments_ts_xEzcY5yQVnM.json) | Cues estruturados usados pelo verificador de citações |
| [`comments_xEzcY5yQVnM.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/comments/comments_xEzcY5yQVnM.json) | 291 comentários permanentes (Asa B) |
| [`forense_xEzcY5yQVnM.json`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/forense/forense_xEzcY5yQVnM.json) | Telemetria das 7 camadas |
| [`live_chat_xEzcY5yQVnM_stream.jsonl`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/dados/live/live_chat_xEzcY5yQVnM_stream.jsonl) | **0 bytes** — prova da inaplicabilidade da Regra 4 |
| [`r208_verificacao_externa.md`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/tmp_probe/r208_verificacao_externa.md) | Rodadas 1 e 2 de verificação com fontes nomeadas (TSE, STF, Senado, imprensa) |
| [`r208_publico.md`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/tmp_probe/r208_publico.md) | Apuração numérica do público feita por script |
| [`r208_descartadas.txt`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/tmp_probe/r208_descartadas.txt) | As 8 linhas rejeitadas pelo limiar de cobertura |
| [`gerar_cronologia_v2.py`](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/tmp_probe/gerar_cronologia_v2.py) | Gerador mecânico da cronologia (colheita + reancoragem) |
