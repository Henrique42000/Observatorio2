report00_path = 'relatorios/consolidados/00_RELATORIO_GERAL_CONSOLIDADO_CENARIO_BRASIL_2026.md'

with open(report00_path, 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Update Header
text = text.replace(
    'R01 a R58 Políticos Centrais',
    'R01 a R60 Políticos Centrais'
)
text = text.replace(
    '100 Vídeos Analisados / Catalogados | 58 Relatórios Analíticos de Inteligência Política | 9 Relatórios Especiais de Fofoca & Entretenimento | 78 Transcrições Completas Mineradas | Mais de 33.200 Comentários Populares Processados',
    '102 Vídeos Analisados / Catalogados | 60 Relatórios Analíticos de Inteligência Política | 9 Relatórios Especiais de Fofoca & Entretenimento | 79 Transcrições Completas Mineradas | Mais de 33.250 Comentários Populares Processados'
)

# 2. Add to Section 4 (STF Eixo 3)
stf_marker = '* **Relatórios da PF sobre Cadeia de Custódia'
# Let's find the end of the bullets in Section 4
pos_sec4 = text.find('Eixo 3: O Supremo Tribunal Federal')
pos_sec5 = text.find('## 📊 5. Eixo 4:', pos_sec4)
if pos_sec5 == -1:
    pos_sec5 = text.find('5. Eixo 4:', pos_sec4)

stf_additions = """* **A Denúncia do "Cortinaço de Fumaça" no STF e o Estarrecimento de Mendonça com Dino (Live CNN - `8SfbA38a7do` - R59):** A apuração de bastidores da CNN Brasil (Clarissa Oliveira e Elisa Veeck) revela o estado de choque no gabinete de André Mendonça diante da canetada monocrática de Flávio Dino, comprovando que Andrei Rodrigues despachou pessoalmente com o presidente Lula antes de mover a ação. A CNN denuncia categoricamente que a guerra interna sobre o comando da PF opera como um *"cortinaço de fumaça escancarado"* para blindar o verdadeiro coração do escândalo: o acordão para passar pano no envolvimento de Dias Toffoli e as mensagens interceptadas pela PF onde Daniel Vorcaro pergunta diretamente a Alexandre de Moraes se deveria deixar o país (*"Eu devo estar fora na segunda-feira?"*) 48 horas antes de ser preso.
* **O Transbordamento Parlamentar: Clamor por Impeachment e Prisão Urgente de Moraes (Folha Política - `gyEESYKtUA8` - R60):** Com mais de 2,49 milhões de visualizações e mobilização contínua de massa, a crise transborda para o Congresso Nacional. Senadores e deputados federais unificam discursos no plenário exigindo a abertura imediata do processo de impeachment com base no art. 52, II da CF e medidas cautelares de prisão contra Alexandre de Moraes por prevaricação e conluio com o Banco Master. A transmissão documenta o emparedamento definitivo da presidência do Senado (Rodrigo Pacheco) e a materialidade da asfixia financeira e censura prévia impostas pelo Judiciário a canais de jornalismo independente por mais de 20 meses.
"""

# Insert before Section 5
text = text[:pos_sec5] + stf_additions + '\n' + text[pos_sec5:]

# 3. Add to Section 9 (Relatórios de Vídeos Individuais)
# Find end of R58 entry in Section 9
r58_marker = '58_analise_uol_tv_coiote_triangulacao_renuncia_coletiva_pf_mendonca_lewandowski_zuWcADtTsAQ.md'
pos_r58 = text.find(r58_marker)
if pos_r58 != -1:
    # Find next bullet or end of paragraph
    next_bullet = text.find('\n*', pos_r58)
    if next_bullet == -1:
        next_bullet = text.find('\n###', pos_r58)
    
    r59_sec9 = """* [../59_analise_cnn_live_mendonca_surpreso_dino_cortina_fumaca_vorcaro_8SfbA38a7do.md](../59_analise_cnn_live_mendonca_surpreso_dino_cortina_fumaca_vorcaro_8SfbA38a7do.md): CNN Brasil (*André Mendonça ficou surpreso com decisão de Dino, apontam fontes | LIVE CNN* / Clarissa Oliveira & Elisa Veeck): **O "Cortinaço de Fumaça" no STF: O Estarrecimento de Mendonça com Flávio Dino, o Conluio Andrei-Lula e o Desvio do Escândalo Master/Vorcaro** — Análise forense da cobertura ao vivo da CNN Brasil desmascarando a manobra diversionista do Palácio do Planalto e de Flávio Dino; a confirmação de que Andrei Rodrigues consultou Lula antes de peitar a decisão de Mendonça; a guerra real entre Mendonça e Alexandre de Moraes; o acordão de blindagem de Dias Toffoli; e a gravíssima mensagem periciada pela PF onde o banqueiro Daniel Vorcaro consulta Moraes sobre fuga do país (*"Eu devo estar fora na segunda-feira?"*).
* [../60_analise_folha_politica_senado_impeachment_moraes_prisao_gyEESYKtUA8.md](../60_analise_folha_politica_senado_impeachment_moraes_prisao_gyEESYKtUA8.md): Folha Política (*AO VIVO: IMPEACHMENT DE ALEXANDRE DE MORAES E PRISÃO URGENTE EXIGIDOS NO CONGRESSO NACIONAL - SENADO*): **O Transbordamento Parlamentar: O Clamor no Congresso Nacional pelo Impeachment e Prisão de Alexandre de Moraes, a Asfixia Financeira da Imprensa e a Reação do Senado** — Cobertura maciça com mais de 2,49 milhões de visualizações documentando o levante conjunto de senadores e deputados federais no plenário do Senado Federal; a fundamentação jurídica constitucional dos pedidos de impeachment e prisão cautelar de Moraes com base no art. 52, II da CF; a pressão avassaladora sobre a presidência do Senado (Rodrigo Pacheco); e o registro documental de bloqueio de 100% da receita do canal pelo TSE há mais de 20 meses como símbolo da perseguição estatal à oposição pré-eleições 2026.
"""
    text = text[:next_bullet] + '\n' + r59_sec9 + text[next_bullet:]
    print('Successfully added R59 and R60 to Section 9.')
else:
    print('Marker R58 not found in Section 9!')

with open(report00_path, 'w', encoding='utf-8') as f:
    f.write(text)

print('Report 00 updated successfully!')
