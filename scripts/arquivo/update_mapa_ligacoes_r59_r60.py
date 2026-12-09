mapa_path = 'relatorios/consolidados/MAPA_LIGACOES_ERRADAS_E_CONEXOES_COMPROMETEDORAS_2026.md'

with open(mapa_path, 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Update ASCII table in Item 6
table_marker = "? Prazo Fatal de Fachin (11/09)"
pos_marker = text.find(table_marker)
if pos_marker != -1:
    pos_table_end = text.find("```", pos_marker)
    table_addition = """? Flávio Dino, Andrei & Lula    ? Canetada monocrática de Dino    ? Anarquia processual no STF e  ?
? (Conluio Palaciano - R59)     ? após reunião com Lula no Planalto? desmoralização de ritos regimentais.?
???????????????????????????????????????????????????????????????????????????????????????????????????
? CNN Brasil & Vorcaro          ? Denúncia de 'Cortinaço de Fumaça'? Desmascaramento da manobra de ?
? (Clarissa Oliveira - R59)     ? para ocultar consulta de fuga.   ? blindagem no horário nobre.   ?
???????????????????????????????????????????????????????????????????????????????????????????????????
? Congresso Nacional & Senado   ? Impeachment e Prisão Urgente de  ? Emparedamento de Pacheco e    ?
? (Art. 52, II CF - R60)        ? Moraes exigidos na tribuna.      ? fim do pacto STF-Legislativo. ?
???????????????????????????????????????????????????????????????????????????????????????????????????
"""
    # replace the ending line before ```
    text = text[:pos_table_end] + table_addition + text[pos_table_end:]
    print("Table updated successfully in Item 6.")
else:
    print("Table marker not found!")

# 2. Add Fato Concreto 6 and 7
facts_marker = "* **Fato Concreto 5"
pos_facts = text.find(facts_marker)
if pos_facts != -1:
    pos_facts_end = text.find("\n---\n", pos_facts)
    new_facts = """* **Fato Concreto 6 — O Apagão na PF, o 'Cortinaço de Fumaça' de Dino e a Consulta de Fuga de Vorcaro (Relatórios 57, 58, 59):**  
  A decisão monocrática de André Mendonça afastando o diretor-geral Andrei Rodrigues e o diretor de inteligência Leandro Almada deflagrou o pedido de renúncia coletiva de 11 diretores da PF (R57, R58). Em resposta, Andrei Rodrigues despachou pessoalmente com o presidente Lula no Palácio do Planalto e recebeu a ordem de "dobrar a aposta" (R59). O ministro Flávio Dino ingressou no embate com decisão monocrática contra Mendonça, gerando absoluto estarrecimento na Corte. Em cobertura ao vivo na CNN Brasil (R59), a jornalista Clarissa Oliveira desmascarou a operação como um *"cortinaço de fumaça escancarado"* orquestrado para tirar o foco do verdadeiro escândalo: o acordão para passar pano em Dias Toffoli e a mensagem periciada pela PF no celular de Daniel Vorcaro para o número atribuído a Alexandre de Moraes, onde o banqueiro pergunta se deveria deixar o país (*"Eu devo estar fora na segunda-feira?"*) 48 horas antes de sua prisão.
* **Fato Concreto 7 — O Transbordamento no Congresso e o Clamor por Impeachment e Prisão (Relatório 60):**  
  A crise institucional transbordou definitivamente para o Congresso Nacional. Em transmissão ao vivo da Folha Política com mais de 2,49 milhões de visualizações (R60), senadores e deputados federais uniram forças no plenário do Senado Federal para exigir formalmente a pauta imediata do impeachment de Alexandre de Moraes com base no art. 52, II da CF e medidas cautelares de prisão preventiva por obstrução de justiça. A manifestação emparedou a presidência do Senado (Rodrigo Pacheco) e contrastou a censura e asfixia financeira impostas pelo TSE a veículos independentes há mais de 20 meses com a complacência e os contratos milionários mantidos entre o Judiciário e o conglomerado financeiro do Banco Master.
"""
    text = text[:pos_facts_end] + "\n" + new_facts + text[pos_facts_end:]
    print("Fatos Concretos 6 and 7 added successfully.")
else:
    print("Facts marker not found!")

with open(mapa_path, 'w', encoding='utf-8') as f:
    f.write(text)

print("MAPA_LIGACOES updated successfully!")
