import json

# 1. Update dados/videos_descobertos.json
with open('dados/videos_descobertos.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

existing_ids = {item.get('id') for item in data}
if 'pco4IGPPvtg' not in existing_ids:
    data.append({
        'id': 'pco4IGPPvtg',
        'video_id': 'pco4IGPPvtg',
        'url': 'https://www.youtube.com/watch?v=pco4IGPPvtg',
        'titulo': 'ODEIO TODOS VOCÊS',
        'canal': 'Nando Moura',
        'duracao_segundos': 1552,
        'views': 23081,
        'data_publicacao': '2026-09-09',
        'relatorio': 'relatorios/61_analise_nando_moura_odeio_todos_voces_mbl_renan_wagner_tragicomico_pco4IGPPvtg.md',
        'tipo': 'Crítica Política / Racha da Direita / MBL & Partido Missão',
        'status': 'Analisado'
    })
    with open('dados/videos_descobertos.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("Added pco4IGPPvtg to videos_descobertos.json! Total:", len(data))
else:
    print("Already in videos_descobertos.json!")

# 2. Update CATALOGO_GERAL_E_ORGANIZACAO_DE_FONTES_OBSERVATORIO.md
catalog_path = 'relatorios/consolidados/CATALOGO_GERAL_E_ORGANIZACAO_DE_FONTES_OBSERVATORIO.md'
with open(catalog_path, 'r', encoding='utf-8') as f:
    cat_text = f.read()

cat_text = cat_text.replace('**60 relatórios** (`R01` a `R60`)', '**61 relatórios** (`R01` a `R61`)')
cat_text = cat_text.replace('**102 vídeos primários**', '**103 vídeos primários**')
cat_text = cat_text.replace('**79 transcrições completas**', '**80 transcrições completas**')
cat_text = cat_text.replace('> 33.250 comentários', '> 33.290 comentários')
cat_text = cat_text.replace('Todos os 60 Relatórios', 'Todos os 61 Relatórios')
cat_text = cat_text.replace('**Todas as 102 fontes**', '**Todas as 103 fontes**')
cat_text = cat_text.replace('inteligência política (60 relatórios)', 'inteligência política (61 relatórios)')

r61_eixo2 = '| **R61** | [61_analise_nando_moura_odeio_todos_voces_mbl_renan_wagner_tragicomico_pco4IGPPvtg.md](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/61_analise_nando_moura_odeio_todos_voces_mbl_renan_wagner_tragicomico_pco4IGPPvtg.md) | **Nando Moura (Racha MBL / Partido Missão)** | [ODEIO TODOS VOCÊS](https://www.youtube.com/watch?v=pco4IGPPvtg) | `Sim` | 40 |\n'
# Add to Eixo 2 table (after R56)
marker_r56_eixo2 = 'D02bBX5AYzo) | `Sim` | 1485 |'
if marker_r56_eixo2 in cat_text:
    idx = cat_text.find(marker_r56_eixo2) + len(marker_r56_eixo2)
    cat_text = cat_text[:idx] + '\n' + r61_eixo2[:-1] + cat_text[idx:]
    print("Added R61 to Eixo 2 table.")

r61_sec3 = '\n| **R61** | [61_analise_nando_moura_odeio_todos_voces_mbl_renan_wagner_tragicomico_pco4IGPPvtg.md](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/61_analise_nando_moura_odeio_todos_voces_mbl_renan_wagner_tragicomico_pco4IGPPvtg.md) | Nando Moura (Racha da Direita - Ataques do MBL ao Tragicômico e Escândalo Refit) | `pco4IGPPvtg` | [Assistir no YT](https://www.youtube.com/watch?v=pco4IGPPvtg) | `Sim` | 40 |'
marker_r60_sec3 = 'gyEESYKtUA8` | [Assistir no YT](https://www.youtube.com/watch?v=gyEESYKtUA8) | `Chat` | 0 |'
if marker_r60_sec3 in cat_text:
    idx = cat_text.find(marker_r60_sec3) + len(marker_r60_sec3)
    cat_text = cat_text[:idx] + r61_sec3 + cat_text[idx:]
    print("Added R61 to Section 3 table.")

with open(catalog_path, 'w', encoding='utf-8') as f:
    f.write(cat_text)
print("Catalog updated successfully!")

# 3. Update 00_RELATORIO_GERAL_CONSOLIDADO_CENARIO_BRASIL_2026.md
rep00_path = 'relatorios/consolidados/00_RELATORIO_GERAL_CONSOLIDADO_CENARIO_BRASIL_2026.md'
with open(rep00_path, 'r', encoding='utf-8') as f:
    rep00_text = f.read()

rep00_text = rep00_text.replace('R01 a R60 Políticos Centrais', 'R01 a R61 Políticos Centrais')
rep00_text = rep00_text.replace('102 Vídeos Analisados / Catalogados | 60 Relatórios Analíticos de Inteligência Política | 9 Relatórios Especiais de Fofoca & Entretenimento | 79 Transcrições Completas Mineradas | Mais de 33.250 Comentários Populares Processados',
                                '103 Vídeos Analisados / Catalogados | 61 Relatórios Analíticos de Inteligência Política | 9 Relatórios Especiais de Fofoca & Entretenimento | 80 Transcrições Completas Mineradas | Mais de 33.290 Comentários Populares Processados')

# Add R61 under Section 9 (after R60)
marker_r60_rep00 = '60_analise_folha_politica_senado_impeachment_moraes_prisao_gyEESYKtUA8.md'
pos_r60 = rep00_text.find(marker_r60_rep00)
if pos_r60 != -1:
    next_item = rep00_text.find('\n*', pos_r60)
    if next_item == -1:
        next_item = rep00_text.find('\n###', pos_r60)
    r61_bullet = """\n* **[R61]** [../61_analise_nando_moura_odeio_todos_voces_mbl_renan_wagner_tragicomico_pco4IGPPvtg.md](../61_analise_nando_moura_odeio_todos_voces_mbl_renan_wagner_tragicomico_pco4IGPPvtg.md): Nando Moura (*ODEIO TODOS VOCÊS*): **O Racha Terminal da Direita, os Ataques do MBL ao Canal Tragicômico, o Escândalo da Refit e o Culto a Renan Santos no Partido Missão** — Manifesto demolidor gravado no Japão onde Nando resgata a bandana preta em solidariedade a Wagner (Tragicômico); desmonta a fachada liberal do MBL revelando as milícias de linchamento virtual do subsolo; denuncia o financiamento do Partido Missão com recursos da Refit; traça o perfil messiânico e sectário de Renan Santos; e aponta a soberania financeira e individual como única saída frente ao engodo de políticos inescrupulosos."""
    rep00_text = rep00_text[:next_item] + r61_bullet + rep00_text[next_item:]
    print("Added R61 to Report 00 Section 9.")

with open(rep00_path, 'w', encoding='utf-8') as f:
    f.write(rep00_text)
print("Report 00 updated successfully!")
