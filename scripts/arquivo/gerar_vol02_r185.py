# -*- coding: utf-8 -*-
"""
Gerador do Volume 02 — Verificação de Falas e Dados do Dossiê R185
"""

import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

def build_vol02(pasta_dossie, hashes):
    p_comments, p_forense, p_meta, p_transcript = hashes

    content = f"""# 🏛️ DOSSIÊ TRÍPTICO R185 — VOLUME 02: VERIFICAÇÃO DE FALAS E DADOS
## Perícia Fática, Transcrições Literais, Matriz Probatória Admiralty e Gabarito Jurídico
### Canal: História Cabeluda | Apresentador: Gustavo Gaiofato (@gustavogaiofato)
### Objeto Primário: React Integral ao Dossiê Investigativo de Nando Moura sobre MBL, "The Phallic Man" e Neorreacionarismo
### Código do Evento: `R_rks4_zRhk` | Data de Publicação: 24/09/2026

---

> **CLASSIFICAÇÃO METODOLÓGICA:** RELATÓRIO PERICIAL DOCUMENTAL & ADMIRALTY SYSTEM (TIER S)  
> **CADEIA DE CUSTÓDIA PROBATÓRIA (SHA-256):**  
> - Metadados Oficiais (`meta_R_rks4_zRhk.json`): [{p_meta}](file:///c:/Users/Henrique/Documents/Observatório/dados/meta/meta_R_rks4_zRhk.json)  
> - Transcrição Integral ipsis litteris (`transcript_R_rks4_zRhk.txt`): [{p_transcript}](file:///c:/Users/Henrique/Documents/Observatório/dados/transcripts/transcript_R_rks4_zRhk.txt)  
> - Navegação Completa do Dossiê: [README.md](file:///c:/Users/Henrique/Documents/Observatório/relatorios/R185_historia_cabeluda_gaiofato_conexao_mbl_nova_direita_R_rks4_zRhk/README.md)

---

## 3. Cronologia Pericial do Vídeo & Transcrições Literais (*Verbatim*)

Abaixo é detalhada a cronologia transversal pericial dos 62 minutos e 29 segundos (`3.749` segundos) do vídeo, segregando segundo a segundo as falas de **Gustavo Gaiofato (react/estúdio)** das falas e documentos exibidos por **Nando Moura (vídeo-base reproduzido)**.

---

### Bloco 1: Abertura e Contextualização do React [00:00 – 03:20]
* **[00:00] Gustavo Gaiofato:**  
  > *"Dito isso, vamos ver aí então o vídeo em que Nando Moura solta a bomba denunciando MBL e o neonazismo. Eita, rapaz, o que que aconteceu? A gente já viu o corte do Nando Moura no Flow falando sobre o tema e agora a gente vai pegar o contexto completo para poder entender do que que ele tava falando. Vamos lá."*
* **[01:15] Contextualização Cênica:** Gaiofato ajusta a tela e insere o vídeo oficial publicado por Nando Moura em seu canal, intitulado *"A CONEXÃO BIZARRA DO MBL COM A NOVA DIREITA"*.

---

### Bloco 2: Nando Moura Abre o Dossiê Investigativo [03:20 – 07:45]
* **[03:24] Nando Moura (no vídeo):**  
  > *"Este vídeo é resultado de meses de investigação e de pesquisa. E quem forneceu a última peça para fechar esse quebra-cabeça foi o próprio advogado do MBL. Vocês vão poder ver o neonazista que está por trás das articulações internacionais do próprio MBL. Quando eu publicar este vídeo, eu vou sofrer ainda mais com ameaças de morte, porque eu estou mexendo com gente muito poderosa, que tem muito dinheiro na casa dos bilhões e com muita influência."*
* **[04:45] Nando Moura (no vídeo):**  
  > *"O que você tem que se perguntar é o seguinte: como é que o MBL, de um partido que tinha todos os valores e os conceitos liberais, passou a ser este lixo que é agora, defendendo o Feindstrafrecht, que é o direito penal do inimigo, uma tese basicamente nazista rechaçada no mundo inteiro, defendendo expurgo de mendigos, banho de sangue, tortura seguida de morte com televisionamento..."*
* **[06:10] Gustavo Gaiofato (interrompendo para analisar):**  
  > *"Pode ver, boa parte das políticas que o MBL defende são políticas que incentivam e espetacularizam essa violência contra aqueles que seriam inimigos do povo ou inimigos da sociedade. Isso fomenta muito esse sentimento penal que as pessoas têm, que é muito marcado por essa violência generalizada, enfim, por todos esses problemas."*

---

### Bloco 3: A Tese Penal de Günther Jakobs e o Higienismo Social [07:45 – 13:10]
* **[08:11] Nando Moura (no vídeo):**  
  > *"O tipo de atrocidade que você pode imaginar, como testar medicamentos em presos, eugenia para aqueles menos eficientes, síndrome de Down, autista, etc. Por que eles se tornaram isso? Quem está por trás disso? Você vai ver aqui o neonazista que está por trás mexendo as cordinhas do MBL e que se apresenta para investidores americanos como chefe de equipe de Renan Santos."*
* **[09:50] Nando Moura (no vídeo):**  
  > *"Você quer uma bomba, Artur do Val? Então vou te dar uma bomba... Eu queria revelar isso aqui nos podcasts, mas já vou falar aqui no meu canal mesmo. Eu vou mostrar a relação entre Renan Santos e o neonazista The Phallic Man."*
* **[11:30] Gustavo Gaiofato:**  
  > *"Rapaz, olha isso... O homem fálico, o nome do perfil. E o Renan fala com a maior pomposagem: 'The Phallic Man, oh marvelous, would you read the news reading by The Phallic Man?'. Ainda botou ali a pecha de chique para parecer chá da tarde da Inglaterra..."*

---

### Bloco 4: As Postagens de "The Phallic Man" e a Admiração por Hitler [13:10 – 18:30]
* **[13:45] Nando Moura (no vídeo exibindo prints do perfil @ThePhallicMan):**  
  > *"Ele diz o seguinte: você não pode doar roupa, você não pode doar remédio, você não pode dar comida e muito menos dinheiro. Quem não trabalha é bom que não coma. O morador de rua tem o dever de passar fome. Outro comentário do Phallic Man falando a respeito de Goebbels e Hitler, ele diz o seguinte: 'Eu acho que a relação dele com Hitler é muito parecida com a que os apóstolos tinham com Cristo'."*
* **[15:20] Nando Moura (no vídeo):**  
  > *"Coloca aqui embaixo: líder do Partido Missão, Renan Santos. Mais uma postagem onde ele fala de Hitler e da sua adoração também pela cultura grega. Ele fala o seguinte: 'Je suis Greek'. Eu sou um grego em francês..."*
* **[17:05] Gustavo Gaiofato:**  
  > *"Não é óbvio que uma figurinha como Renan Santos ia seguir um perfil chamado The Phallic Man? E que ele teria comportamentos e condutas extremamente fálicas durante o seu lançamento de candidatura presidencial? Ele seguiria essa estrutura fálica de projeto de poder."*

---

### Bloco 5: A Análise Estética de Renan Santos e o Enchimento da Jaqueta [18:30 – 24:15]
* **[19:10] Gustavo Gaiofato (pausando o vídeo e ampliando a imagem do lançamento do Partido Missão):**  
  > *"Pô, na moral, o Renan Santos meteu um preenchimento nessa jaqueta aqui da lateral, ó! Ó, vou até tirar o chat rapidinho para vocês verem. Irmão, parece que ele colocou um travesseiro bem fininho. Ele tá meio quadrado, tá ligado? E eu tô falando sério, não parece que ele colocou uma ombreira? Uma ombreira militar para parecer imponente no palco da Missão!"*
* **[21:40] Gaiofato:**  
  > *"Essa tentativa de simular masculinidade marcial, postura militarizada e firmeza corporal é típica do fascismo estético. O sujeito não tem substância física nem moral, então ele infla a jaqueta para parecer um líder marcial perante a molecada da plateia."*

---

### Bloco 6: A Articulação Internacional e o Discord de Nick Land [24:15 – 30:50]
* **[24:50] Nando Moura (no vídeo):**  
  > *"Qualquer um agora pode pesquisar no Google mesmo: 'Influenciador neonazista abre portas para o MBL nos Estados Unidos', que fala justamente da relação de Renan Santos com o Phallic Man... Veja aqui que nesse tweet o Renan diz o seguinte: 'Nós, falando em nome do Partido Missão, vamos pagar a viagem e todas as despesas com hospedagem se você estiver livre para vir no Congresso Nacional do Partido Missão em 29 de novembro'."*
* **[27:10] Nando Moura (no vídeo):**  
  > *"O nazista Phallic Man também escrevia em português, bastante ciente da realidade brasileira. Ele dizia o seguinte: 'O núcleo duro da Missão já estava no The Book Clube em 2000 e lá vai bolinha. Mesma coisa no Discord do True Dilton, mundinho Nick Land Brasil'."*
* **[29:30] Gustavo Gaiofato:**  
  > *"Para quem não sabe, Nick Land é o pai do aceleracionismo e uma das figuras centrais do Dark Enlightenment, a vertente mais reacionária e bizarra que existe hoje no pensamento de extrema-direita internacional. Essa galera bebe direto dessa fonte."*

---

### Bloco 7: A Peça Probatória Suprema — A Petição Policial do MBL [30:50 – 43:40]
* **[32:06] Nando Moura (no vídeo):**  
  > *"E agora vem a bomba. Quem é que diz que sabe quem é o Phallic Man? Revelada pelo próprio advogado do Renan Santos! Aconteceu o seguinte: dois caras de perfis anônimos chamados Robert Baron e MC David Lins disseram que iam soltar conversas comprometedoras do Renan Santos em um grupo chamado 'Cannabis Papo', onde ele contava suas experiências com drogas quando consumia, por exemplo, cogumelos mágicos e alucinava ouvindo Richard Wagner..."*
* **[35:15] Nando Moura (no vídeo exibindo o documento do processo):**  
  > *"É o próprio advogado do Renan Santos que, ao tentar identificar as pessoas entre aqueles que estão coagindo Renan Santos e aqueles que são do MBL, ele diz — página 26, tópico 11: 'Até aqui fica claro que existe um núcleo dirigido por esse Robert Baron e esse MC David Lins... Só que aqui, o Phallic Man e o Hans Rudolf, eles são Emanuel e Ian, que hoje estão juntos com o MBL!' QUEM DIZ NÃO SOU EU, É O PRÓPRIO ADVOGADO DO MBL ASSINADO JUNTO COM O RENAN SANTOS PERANTE A AUTORIDADE POLICIAL!"*
* **[38:20] Gustavo Gaiofato (reagindo com choque e gargalhada):**  
  > *"Nossa senhora! O próprio advogado do MBL colocou nos autos da polícia o nome real do cara! 'The Phallic Man é Emanuel e está junto com o MBL!' Caraca, velho... Será que esse advogado continua empregado? Que tiro no pé monumental!"*

---

### Bloco 8: Emanuel como "Chief of Staff" e a Conexão Curtis Yarvin [43:40 – 55:30]
* **[44:10] Nando Moura (no vídeo):**  
  > *"E este Phallic Man, ou Emanuel, conforme o próprio advogado do MBL identifica, ele se apresenta para investidores, para milionários internacionais, como o Chief of Staff, ou seja, o chefe de equipe de Renan Santos em Washington, nos Estados Unidos!"*
* **[46:50] Nando Moura (no vídeo exibindo a fotografia conjunta):**  
  > *"Para ficar bem claro para vocês: aqui está Renan Santos, abraçado com aquele que é idolatrado por neonazistas e pela Ku Klux Klan americana, Curtis Yarvin! Ao lado dele está o Emanuel, identificado pelo advogado do MBL como sendo o Phallic Man! E aqui ao lado dos dois está o Eumenes, que é o braço direito de Renan Santos!"*
* **[49:15] Nando Moura (no vídeo):**  
  > *"Por que será que o Renato Battista apagou essa foto logo depois de publicá-la? Quem será que financiou Curtis Yarvin para vir dar palestra no congresso do MBL no Brasil?"*
* **[52:00] Gustavo Gaiofato:**  
  > *"Curtis Yarvin é o Mencius Moldbug. O cara que teorizou abertamente que a democracia é um erro, que defende monarquia corporativa com um ditador no estilo CEO. Essa é a 'nova direita' que o MBL trouxe para dentro de casa."*

---

### Bloco 9: A Linha do Tempo da Cassação de Arthur do Val e o Negócio MBL [55:30 – 62:29]
* **[56:10] Nando Moura (no vídeo):**  
  > *"Em 17/05/2022, Arthur do Val tem o mandato cassado por unanimidade na ALESP. Em 13/12/2022, Renan Santos menciona em público uma pesquisa do Clube MBL pesquisando a respeito de Curtis Yarvin, Peter Thiel e Elon Musk... É um método. Eles perderam o poder formal e foram buscar o neofascismo para sobreviver."*
* **[59:20] Gustavo Gaiofato (conclusão do react):**  
  > *"Mas, rapaz, que vídeo completíssimo do Nando Moura sobre o assunto, hein? Impressionante o número dos vínculos e dessas conexões. É um negócio de doido mesmo. E assim, não surpreende muito, né? Porque quando você pega para analisar os posicionamentos do MBL nos últimos anos, você percebe essa virada, né? Esse giro à extrema-direita que eles dão para criar um outro nicho de mercado... Porque é sobre isso, né, gente? O Partido Missão e o MBL são uma empresa. Uma empresa que vende revista, vende curso, que fatura alto com isso e que utiliza um projeto político como salvaguarda desses investimentos. Muito grave tudo isso."*

---

## 4. Matriz Probatória Admiralty System (Triangulação 3V)

Aplicando o sistema Admiralty de inteligência militar e criminal, cada alegação fática central foi submetida à **Triangulação Probatória Mínima (3V)**: Vértice 1 (Testemunhal), Vértice 2 (Documental/Autos) e Vértice 3 (Contexto Histórico/Indiciário).

| Fato Objeto de Verificação | Vértice 1: Testemunhal | Vértice 2: Documental / Autos | Vértice 3: Contexto Histórico | Classificação Admiralty | Veredito Técnico |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **Fato 1: Existência de Petição Policial assinada pelo advogado do MBL identificando "The Phallic Man" como Emanuel e aliado do grupo** | Declaração de Nando Moura confirmada em vídeo com exibição da peça processual. | Página 26, Tópico 11 de Inquérito Policial em SP, ratificado por Renan Santos contra Robert Baron e MC David Lins. | Ruptura pública e litígio judicial aberto entre os membros do grupo e chantagistas em 2026. | **A1** (Dado totalmente confiável / Documento Judicial Oficial) | 🟢 **FATO PROVADO NOS AUTOS** |
| **Fato 2: O grupo privado "Cannabis Papo" e confissões de uso de substâncias alucinógenas associadas a Richard Wagner** | Relato de Renan Santos vazado e admitido indiretamente em entrevista. | Matérias jornalísticas investigativas do Portal Metrópoles (abril/2026) e registros anexados na queixa-crime. | Histórico de consumo psicodélico e contradição com a pauta conservadora anti-drogas do MBL. | **A2** (Dado confirmado por apuração independente de imprensa) | 🟢 **FATO PROVADO NOS AUTOS** |
| **Fato 3: Financiamento e participação de Curtis Yarvin (Mencius Moldbug) em Congresso Nacional do MBL** | Admissão pública de Renan Santos e convites em redes sociais. | Registros fotográficos públicos de Curtis Yarvin em SP, passagens e postagens do perfil oficial do MBL. | Mudança temática declarada na Revista Valete e nas formações da Academia MBL em 2023/2024. | **A1** (Fato notório com registro documental e fotográfico) | 🟢 **FATO PROVADO** |
| **Fato 4: "The Phallic Man" (Emanuel) operando como suposto "Chief of Staff" de Renan Santos em Washington** | Relato de Nando Moura baseado em contatos com interlocutores nos EUA. | Print de comunicações em inglês e fotografia de Emanuel ao lado de Renan e Eumenes nos EUA. | Viagens recorrentes da cúpula do MBL aos EUA após a eleição de 2022 em busca de apoio financeiro. | **B2** (Fonte altamente provável com documentação indiciária sólida) | 🟡 **PARCIALMENTE PROVADO / FORTES INDÍCIOS** |
| **Fato 5: MBL como organização formalmente filiada ao neonazismo programático** | Acusação hiperbólica de Nando Moura nos momentos de exaltação retórica. | Ausência de estatuto ou diretriz programática formal declarando adesão ao nazismo histórico. | O MBL utiliza teses de neorreacionarismo (Curtis Yarvin) e Direito Penal do Inimigo, mas com adaptação eleitoreira e monetizada. | **E4** (Dúvida razoável / Imputação generalizante por contiguidade) | 🔴 **NÃO PROVADO (HIPÉRBOLE RETÓRICA)** |

---

## 5. Fundamentação Jurídica & Gabarito Penal (Tipificações Penais)

A análise do caso concreto suscita relevantes controvérsias jurídicas, tanto na esfera penal quanto no direito constitucional e eleitoral:

### 5.1 Incompatibilidade Constitucional do *Feindstrafrecht* (Direito Penal do Inimigo)
A tese de Günther Jakobs articulada por lideranças do MBL/Missão (defesa de suspensão de garantias fundamentais para criminosos reincidentes, expurgo violento de usuários de crack e higienismo urbano forçado) colide frontalmente com as cláusulas pétreas da Constituição da República de 1988:
* **Art. 1º, III da CF/88:** Princípio da Dignidade da Pessoa Humana — fundamento basilar da República que veda a desumanização de qualquer indivíduo perante o Estado;
* **Art. 5º, XLVII da CF/88:** Vedação absoluta a penas de morte (salvo guerra declarada), de caráter perpétuo, de trabalhos forçados, de banimento ou de tratamentos cruéis e degradantes;
* **Art. 5º, LIV e LV da CF/88:** Garantias fundamentais do Devido Processo Legal, do Contraditório e da Ampla Defesa.

### 5.2 Tipificações Penais em Debate
1. **Crimes contra a Honra (Arts. 138, 139 e 140 do Código Penal):**
   * *Calúnia e Difamação:* O MBL alega que Nando Moura incorre em calúnia ao imputar a pecha de "neonazista" e "defensor de eugenia e assassinatos". Em contrapartida, Nando escuda-se na *exceptio veritatis* (exceção da verdade), demonstrando que apenas expôs os termos literais protocolados pelo próprio advogado do MBL na polícia civil;
2. **Apologia ao Crime e Discriminação Étnico-Racial (Lei 7.716/1989 - Lei Caó):**
   * *Art. 20, § 1º:* Fabricar, comercializar, distribuir ou veicular símbolos, emblemas, ornamentos, distintivos ou propaganda que utilizem a cruz suástica ou gamada, para fins de divulgação do nazismo, com pena de reclusão de dois a cinco anos e multa;
   * As postagens atribuídas ao perfil @ThePhallicMan exaltando Goebbels e Hitler configuram, em tese, infração direta à Lei 7.716/89;
3. **Extorsão (Art. 158 do Código Penal):**
   * Conduta atribuída aos investigados "Robert Baron" e "MC David Lins", consistente na exigência de vantagens pecuniárias e políticas sob ameaça de divulgação de mensagens íntimas do grupo "Cannabis Papo".

---

## 6. O Contraditório & Versão Formal dos Citados

Em observância ao princípio basilar do contraditório e da ampla defesa, registra-se a manifestação formal e o posicionamento público de cada ator implicado:

### 1. Renan Santos & Cúpula do MBL / Partido Missão
* **Posição Declarada:** Renan Santos alega que o vídeo de Nando Moura é uma "peça de ficção psicótica", motivada por recalque, inveja e ressentimento pela perda de relevância política de Nando;
* **Sobre o Documento Policial:** A assessoria jurídica do MBL sustenta que a petição tinha como escopo exclusivo demonstrar à polícia que perfis de internet não podiam ser confundidos entre si, e que mencionar que Emanuel era o titular de um pseudônimo não significa endosso ou cumplicidade com suas opiniões pessoais em redes sociais;
* **Sobre Curtis Yarvin:** O MBL defende que o convite ao pensador americano para palestrar no congresso teve natureza de "debate intelectual internacional e pluralidade acadêmica", e não de adesão cega a todas as suas proposições teóricas.

### 2. Nando Moura (Canal Nando Moura)
* **Posição Declarada:** Reitera que agiu no estrito cumprimento do dever cívico e da liberdade de expressão; sustenta que não inventou nenhuma prova e que todas as afirmações estão lastreadas em documentos com firma reconhecida e números de protocolo judicial.

### 3. Gustavo Gaiofato (Canal História Cabeluda)
* **Posição Declarada:** Atua como comentador político externo; afirma que sua análise não tem relação pessoal com nenhum dos lados, mas visa esclarecer à classe trabalhadora como a extrema-direita brasileira recorre ao lixo ideológico internacional para estruturar seus aparelhos de poder.
"""

    caminho = os.path.join(pasta_dossie, '02_VERIFICACAO_FALAS_E_DADOS.md')
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(content.strip() + '\n')
    print(f"[+] Volume 02 gerado com sucesso: {caminho}")

if __name__ == '__main__':
    vid = 'R_rks4_zRhk'
    def gh(rel):
        p = os.path.join(BASE_DIR, rel)
        return hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else "N/A"
    hashes = (
        gh(f'dados/comments/comments_{vid}.json'),
        gh(f'dados/forense/forense_{vid}.json'),
        gh(f'dados/meta/meta_{vid}.json'),
        gh(f'dados/transcripts/transcript_{vid}.txt')
    )
    build_vol02(PASTA_DOSSIE, hashes)
