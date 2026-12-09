import re

catalog_path = 'relatorios/consolidados/CATALOGO_GERAL_E_ORGANIZACAO_DE_FONTES_OBSERVATORIO.md'
with open(catalog_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Metrics
content = content.replace(
    '| **Relatórios Centrais de Inteligência** | **58 relatórios** (`R01` a `R58`) |',
    '| **Relatórios Centrais de Inteligência** | **60 relatórios** (`R01` a `R60`) |'
)
content = content.replace(
    '| **Catálogo Geral de Vídeos Registrados** | **100 vídeos primários** |',
    '| **Catálogo Geral de Vídeos Registrados** | **102 vídeos primários** |'
)
content = content.replace(
    '| **Transcrições Integrais em Áudio/VTT** | **78 transcrições completas** |',
    '| **Transcrições Integrais em Áudio/VTT** | **79 transcrições completas** |'
)
content = content.replace(
    '| **Comentários de Usuários Minerados** | **> 33.200 comentários** |',
    '| **Comentários de Usuários Minerados** | **> 33.250 comentários** |'
)

# 2. Update Section 3 header
content = content.replace(
    '## 📚 3. Tabela Mestra Exaustiva de Todos os 58 Relatórios Centrais de Inteligência',
    '## 📚 3. Tabela Mestra Exaustiva de Todos os 60 Relatórios Centrais de Inteligência'
)

# 3. Add to Eixo 1
r59_eixo1 = '| **R59** | [59_analise_cnn_live_mendonca_surpreso_dino_cortina_fumaca_vorcaro_8SfbA38a7do.md](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/59_analise_cnn_live_mendonca_surpreso_dino_cortina_fumaca_vorcaro_8SfbA38a7do.md) | **CNN Brasil (Live CNN - Clarissa Oliveira & Elisa Veeck)** | [André Mendonça ficou surpreso com decisão de Dino, apontam fontes | LIVE CNN](https://www.youtube.com/watch?v=8SfbA38a7do) | `Sim` | 30 |\n'
r60_eixo1 = '| **R60** | [60_analise_folha_politica_senado_impeachment_moraes_prisao_gyEESYKtUA8.md](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/60_analise_folha_politica_senado_impeachment_moraes_prisao_gyEESYKtUA8.md) | **Folha Política (Cobertura Contínua Senado Federal)** | [AO VIVO: IMPEACHMENT DE ALEXANDRE DE MORAES E PRISÃO URGENTE EXIGIDOS NO CONGRESSO NACIONAL - SENADO](https://www.youtube.com/watch?v=gyEESYKtUA8) | `Chat` | 0 |\n'

# Find end of Eixo 1 table (after R58 row)
marker_eixo1 = 'zuWcADtTsAQ) | `Sim` | 2229 |'
if marker_eixo1 in content:
    idx = content.find(marker_eixo1) + len(marker_eixo1)
    content = content[:idx] + '\n' + r59_eixo1 + r60_eixo1[:-1] + content[idx:]
    print('Added R59 and R60 to Eixo 1 table.')
else:
    print('Marker Eixo 1 not found!')

# 4. Add to Section 3 Master Table
r59_sec3 = '| **R59** | [59_analise_cnn_live_mendonca_surpreso_dino_cortina_fumaca_vorcaro_8SfbA38a7do.md](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/59_analise_cnn_live_mendonca_surpreso_dino_cortina_fumaca_vorcaro_8SfbA38a7do.md) | CNN Brasil (Live CNN - Bastidores Brasília e "Cortinaço de Fumaça") | `8SfbA38a7do` | [Assistir no YT](https://www.youtube.com/watch?v=8SfbA38a7do) | `Sim` | 30 |\n'
r60_sec3 = '| **R60** | [60_analise_folha_politica_senado_impeachment_moraes_prisao_gyEESYKtUA8.md](file:///c:/Users/Henrique/Documents/Observat%C3%B3rio/relatorios/60_analise_folha_politica_senado_impeachment_moraes_prisao_gyEESYKtUA8.md) | Folha Política (Senado Federal - Impeachment e Prisão Urgente de Moraes) | `gyEESYKtUA8` | [Assistir no YT](https://www.youtube.com/watch?v=gyEESYKtUA8) | `Chat` | 0 |\n'

# Find second occurrence of R58 marker (in section 3)
pos_sec3 = content.find('## 📚 3. Tabela Mestra')
if pos_sec3 != -1:
    marker_sec3 = content.find('zuWcADtTsAQ) | `Sim` | 2229 |', pos_sec3)
    if marker_sec3 != -1:
        idx = marker_sec3 + len('zuWcADtTsAQ) | `Sim` | 2229 |')
        content = content[:idx] + '\n' + r59_sec3 + r60_sec3[:-1] + content[idx:]
        print('Added R59 and R60 to Section 3 table.')
    else:
        print('Marker Sec 3 not found!')
else:
    print('Section 3 header not found!')

# 5. Update conclusion
content = content.replace('**Todas as 100 fontes**', '**Todas as 102 fontes**')
content = content.replace('inteligência política (58 relatórios)', 'inteligência política (60 relatórios)')

with open(catalog_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('Catalog successfully updated!')
