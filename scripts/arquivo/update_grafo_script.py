import re

file_path = 'scripts/gerar_grafo_interativo.py'
with open(file_path, 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Update lula reports
code = code.replace(
    '{"id": "lula", "label": "Luiz Inácio Lula da Silva", "group": "governo", "role": "Presidente da República / PT / Recandidatura", "size": 40, "reports": ["R05", "R08", "R34", "R38", "R54", "R58"]}',
    '{"id": "lula", "label": "Luiz Inácio Lula da Silva", "group": "governo", "role": "Presidente da República / PT / Recandidatura", "size": 40, "reports": ["R05", "R08", "R34", "R38", "R54", "R58", "R59"]}'
)

# 2. Update andrei_pf reports
code = code.replace(
    '{"id": "andrei_pf", "label": "Andrei Rodrigues (Dir-Geral PF)", "group": "pf", "role": "Diretor-Geral da PF / Afastado por Mendonça", "size": 34, "reports": ["R18", "R21", "R26", "R49", "R54", "R57", "R58"]}',
    '{"id": "andrei_pf", "label": "Andrei Rodrigues (Dir-Geral PF)", "group": "pf", "role": "Diretor-Geral da PF / Afastado por Mendonça", "size": 34, "reports": ["R18", "R21", "R26", "R49", "R54", "R57", "R58", "R59"]}'
)

# 3. Add congresso_senado after hugo_alcolumbre
code = code.replace(
    '{"id": "hugo_alcolumbre", "label": "Hugo Motta & Davi Alcolumbre", "group": "centrao", "role": "Cúpula da Câmara e Senado / Orçamento", "size": 28, "reports": ["R08", "R10", "R54"]},',
    '{"id": "hugo_alcolumbre", "label": "Hugo Motta & Davi Alcolumbre", "group": "centrao", "role": "Cúpula da Câmara e Senado / Orçamento", "size": 28, "reports": ["R08", "R10", "R54"]},\n    {"id": "congresso_senado", "label": "Congresso Nacional & Senado", "group": "centrao", "role": "Senadores e Deputados / Pedidos de Impeachment e Prisão de Moraes", "size": 36, "reports": ["R60"]},'
)

# 4. Add imprensa nodes before closing nodes list
imprensa_nodes = """
    # Imprensa, Cobertura Investigativa & Liberdade de Expressão (Sky Blue)
    {"id": "cnn_clarissa", "label": "Clarissa Oliveira (CNN)", "group": "imprensa", "role": "Jornalista / Denúncia de 'Cortinaço de Fumaça' no STF", "size": 28, "reports": ["R49", "R59"]},
    {"id": "folha_politica", "label": "Folha Política (Mídia Independente)", "group": "imprensa", "role": "Canal Independente / >2.49M Views / Renda Bloqueada TSE >20m", "size": 28, "reports": ["R60"]}
]"""

code = code.replace(
    '    {"id": "pavanatto", "label": "Lucas Pavanatto (PL/MBL)", "group": "extrema_direita", "role": "Vereador SP / Pânico Moral / Masculinidade", "size": 22, "reports": ["R48"]}\n]',
    '    {"id": "pavanatto", "label": "Lucas Pavanatto (PL/MBL)", "group": "extrema_direita", "role": "Vereador SP / Pânico Moral / Masculinidade", "size": 22, "reports": ["R48"]},' + imprensa_nodes
)

# 5. Add new edges before closing edges list
new_edges = """
    # Crise Institucional R59 e R60: Flávio Dino, Cortinaço de Fumaça e Congresso
    {"from": "dino", "to": "mendonca", "label": "Canetada Monocrática / Estarrecimento", "type": "tipo_4", "severity": 5, "proof": "Flávio Dino cassou/suspendeu monocraticamente a ordem de Mendonça contra Andrei Rodrigues, gerando choque no gabinete e quebra de rito no STF (R59)."},
    {"from": "andrei_pf", "to": "lula", "label": "Despacho no Planalto / 'Dobrar a Aposta'", "type": "tipo_4", "severity": 5, "proof": "CNN Brasil revela que Andrei Rodrigues reuniu-se diretamente com Lula antes de acionar Dino, recebendo ordem para dobrar a aposta (R59)."},
    {"from": "cnn_clarissa", "to": "moraes", "label": "Denúncia de Cortinaço / Fuga Vorcaro", "type": "tipo_4", "severity": 5, "proof": "Clarissa Oliveira expõe na CNN que a guerra de liminares acoberta mensagem de Vorcaro a Moraes: 'devo estar fora na segunda-feira?' (R59)."},
    {"from": "congresso_senado", "to": "moraes", "label": "Clamor por Impeachment e Prisão (Art. 52, II CF)", "type": "tipo_4", "severity": 5, "proof": "Senadores e deputados unidos em plenário exigem afastamento e prisão imediata de Moraes por conluio com o Banco Master (R60)."},
    {"from": "folha_politica", "to": "congresso_senado", "label": "Transmissão Contínua (>2.49M Views) / Asfixia TSE", "type": "tipo_3", "severity": 4, "proof": "Canal independente transmitiu levante parlamentar com renda bloqueada pelo TSE há mais de 20 meses (R60)."}
]"""

code = code.replace(
    '    {"from": "pavanatto", "to": "renan_santos", "label": "Dissidência MBL / Pânico Moral PL", "type": "tipo_2", "severity": 3, "proof": "Pavanatto migrou do MBL para o PL, convertendo o pânico moral paulistano em votação recorde."}\n]',
    '    {"from": "pavanatto", "to": "renan_santos", "label": "Dissidência MBL / Pânico Moral PL", "type": "tipo_2", "severity": 3, "proof": "Pavanatto migrou do MBL para o PL, convertendo o pânico moral paulistano em votação recorde."},\n' + new_edges
)

# 6. Add imprensa to group_meta
code = code.replace(
    '    "extrema_direita": {"name": "Pânico Moral & Extremismo", "color": "#ec4899", "border": "#f472b6", "shape": "square"}\n}',
    '    "extrema_direita": {"name": "Pânico Moral & Extremismo", "color": "#ec4899", "border": "#f472b6", "shape": "square"},\n    "imprensa": {"name": "Imprensa & Liberdade de Expressão", "color": "#38bdf8", "border": "#7dd3fc", "shape": "hexagon"}\n}'
)

# 7. In file saving section, also mirror to Observatório
code = code.replace(
    'print(f"Generated {target_html} successfully with {len(formatted_nodes)} nodes and {len(formatted_edges)} edges!")',
    '''print(f"Generated {target_html} successfully with {len(formatted_nodes)} nodes and {len(formatted_edges)} edges!")
obs_target = r"c:\\Users\\Henrique\\Documents\\Observatório\\relatorios\\consolidados\\grafo_interativo_conexoes_2026.html"
if os.path.exists(os.path.dirname(obs_target)):
    with open(obs_target, "w", encoding="utf-8") as f:
        f.write(html_template)
    print(f"Mirrored to {obs_target} successfully!")'''
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(code)

print("gerar_grafo_interativo.py updated successfully!")
