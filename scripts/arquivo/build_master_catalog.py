# -*- coding: utf-8 -*-
import os, glob, re, json

def clean_txt(t):
    return re.sub(r'[*_`#]', '', t).strip()

# Detailed channel map for central reports
channel_map = {
    '01': 'Tamir Felipe (Radar Eleitoral) / SBT News',
    '02': 'g1 / TV Globo',
    '03': 'SBT News / g1',
    '04': 'CNN Brasil (Repercussão Política)',
    '05': 'CNN Brasil (Pesquisas BTG/Nexus)',
    '06': 'Luideverso (React Sérgio Sacani x MBL)',
    '07': 'Live Tamir Felipe (Missão no TSE)',
    '08': 'TV Coiote (Centrão e Lula)',
    '09': 'Flow News / Cortes do Flow (Felipe Moura Brasil)',
    '10': 'Flow News / Cortes do Flow (Felipe Moura Brasil)',
    '11': 'O Antagonista',
    '12': 'Flow News (Sabatina Renan Santos)',
    '13': 'Live Tamir Felipe (Zap Vorcaro e Nikolas)',
    '14': 'TV Coiote (Vorcaro, Tarcísio e Bolsonaro)',
    '15': 'Live Tamir Felipe & Frederico Krep',
    '16': 'CNN Brasil (CNN WW / William Waack)',
    '17': 'TV Globo (Jornal Nacional)',
    '18': 'TV Coiote (Relatório PF e Mendonça)',
    '19': 'Fábio Chocolate (Debate Renan Santos)',
    '20': 'Live Tamir Felipe & Felipe Zetel',
    '21': 'TV Coiote (Messias, STF e Couto)',
    '22': 'CNN Brasil (CNN WW / Mendonça no Plenário)',
    '23': 'CNN Brasil (Sabatina Renan Santos)',
    '24': 'Nando Moura',
    '25': 'Metrópoles (Fachin e Inquérito Fake News)',
    '26': 'UOL Notícias (PF e Apurações Master/INSS)',
    '27': 'Luideverso & Felipe Sestaro',
    '28': 'SBT News (Sabatina Augusto Cury)',
    '29': 'g1 / TV Globo (Flávio Bolsonaro)',
    '30': 'New York Treta (Chief, Brigadeiro, Renan)',
    '31': 'Três Irmãos Podcast (Joel e Vorcaro)',
    '32': 'Três Irmãos Podcast (Estrutura Master/BRB/FGC)',
    '33': 'Três Irmãos Podcast (Arthur Petry / China)',
    '34': 'Opera Mundi (José Kobori)',
    '35': 'IronTalks (Felipe Sestaro & Rubão)',
    '36': 'Kritikê Podcast (Miguel Nicolelis & José Kobori)',
    '37': 'Geoforça / Rubão (Prof. HOC & Sestaro)',
    '38': 'Ricardo Feltrin (Lula, Moraes, Fábio Faria e Vorcaro)',
    '39': 'TV Coiote (Dia D do STF)',
    '40': 'O POVO Online (Mendonça e Vorcaro)',
    '41': 'Cortes do Flow (Igor 3K / Eleições 2026)',
    '42': 'Jones Manoel (Crítica a Renan Santos e Burguesia)',
    '43': 'Três Irmãos Podcast (Fábio Rocco / Ucrânia e Drones)',
    '44': 'Iconografia da História (Joel Paviotti / Drones CV RJ)',
    '45': 'História Cabeluda / Gustavo Gaiofato (Brasileiros na Ucrânia)',
    '46': 'Kritikê Podcast (Comte. Robinson Farinazzo)',
    '47': 'História Cabeluda / Gaiofato & Breno Altman (Monark e STF)',
    '48': 'À Deriva Podcast / Arthur Petry (Lucas Pavanatto)',
    '49': 'CNN Brasil (Perícia PF APCF / Plenário STF)',
    '50': 'Três Irmãos Podcast (Arthur Petry / Hipocrisia)',
    '51': 'História Cabeluda / Gaiofato (Michele Eduarda & Pânico Moral)',
    '52': 'Três Irmãos Podcast (Arthur Petry / Brasil Paralelo)',
    '53': 'Papo de Elite (Elias Jabbour / Soberania e China)',
    '54': 'TV Coiote (Mendonça, Governo e Crise Master)',
    '55': 'Nando Moura (Bolsonaro, STF e Vorcaro)',
    '56': 'Luideverso (MamãeFalei e Crise no MBL/Missão)',
    '57': 'Rede TVT (Entrega de Cargos Cúpula da PF)',
    '58': 'UOL Notícias / TV Coiote (Triangulação PF, Mendonça, Lewandowski)'
}

especiais_channel_map = {
    '01': 'Youtubers Maromba / Francisco',
    '02': 'Rodrigo Góes / Gorgonoid',
    '03': 'Um Especialista de Sofá',
    '04': 'Quadrinhos na Sarjeta (Alexandre Linck)',
    '05': 'Quadrinhos na Sarjeta (Cortes)',
    '06': 'Felipe Durante / Coisa de Nerd (Leon & Nilce)',
    '07': 'Iconografia da História (Joel Paviotti)',
    '08': 'LUANGAMEPLAY CORTES [OFICIAL]',
    '09': 'Matando Robôs Gigantes PODCAST (MRG)'
}

# Thematic mapping for central reports
thematic_map = {
    'Eixo 1: STF, Judiciário, Polícia Federal & Caso Banco Master': [
        '09', '10', '11', '13', '14', '15', '16', '17', '18', '20', '21', '22', '24', '25', '26',
        '31', '32', '38', '39', '40', '47', '49', '54', '55', '57', '58'
    ],
    'Eixo 2: Sucessão Presidencial 2026, Sabatinas & Racha da Direita': [
        '01', '02', '03', '04', '05', '06', '07', '08', '12', '19', '23', '27', '28', '29', '30',
        '41', '42', '56'
    ],
    'Eixo 3: Segurança Pública, Militarização, Drones & Conflitos Assimétricos': [
        '43', '44', '45', '46'
    ],
    'Eixo 4: Geopolítica, Soberania Econômica & Relações Internacionais': [
        '33', '34', '35', '36', '37', '53'
    ],
    'Eixo 5: Guerra Cultural, Pânico Moral & Crítica Social': [
        '48', '50', '51', '52'
    ]
}

def parse_report_file(filepath, num_prefix, is_especial=False):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()

    # Extract Title
    m_h1 = re.search(r'^#\s+(.+)$', text, re.M)
    raw_title = clean_txt(m_h1.group(1)) if m_h1 else os.path.basename(filepath)
    raw_title = re.sub(r'^[^\w\s\(\)\[\]\-]+', '', raw_title).strip()

    # Extract Video ID
    m_id = re.search(r'([a-zA-Z0-9_-]{11})\.md$', filepath)
    vid_id = m_id.group(1) if m_id else ''

    # Channel
    if is_especial:
        channel = especiais_channel_map.get(num_prefix, 'Canal de Entretenimento')
    else:
        channel = channel_map.get(num_prefix, 'Canal Desconhecido')

    # Video URL
    m_url = re.search(r'https://(?:www\.)?youtube\.com/(?:watch\?v=|shorts/)([a-zA-Z0-9_-]{11})', text)
    if m_url:
        url = m_url.group(0)
    elif vid_id:
        url = f'https://www.youtube.com/watch?v={vid_id}'
    else:
        url = 'N/A'

    # Check transcript and comments
    has_vtt = os.path.exists(f'dados/{vid_id}.pt.vtt')
    has_txt = os.path.exists(f'dados/transcript_{vid_id}.txt') or os.path.exists(f'dados/{vid_id}.transcript.txt')
    has_comments = os.path.exists(f'dados/comments_{vid_id}.json')
    comm_count = 0
    if has_comments:
        try:
            with open(f'dados/comments_{vid_id}.json', 'r', encoding='utf-8', errors='ignore') as cf:
                cd = json.load(cf)
                comm_count = len(cd) if isinstance(cd, list) else len(cd.get('comments', []))
        except:
            comm_count = 'OK'

    rel_path = filepath.replace('\\', '/')
    return {
        'num': num_prefix,
        'title': raw_title,
        'vid_id': vid_id,
        'channel': channel,
        'url': url,
        'rel_path': rel_path,
        'transcription': 'Sim' if (has_vtt or has_txt) else 'Não',
        'comments': comm_count if has_comments else 0
    }

# Build catalog
central_files = sorted(glob.glob('relatorios/*.md'))
centrais = []
for f in central_files:
    m = re.search(r'(\d{2})_', os.path.basename(f))
    if m:
        num = m.group(1)
        centrais.append(parse_report_file(f, num, is_especial=False))

especiais_files = sorted(glob.glob('relatorios/especiais_fofoca_entretenimento/*.md'))
especiais = []
for f in especiais_files:
    m = re.search(r'(\d{2})_', os.path.basename(f))
    if m:
        num = m.group(1)
        especiais.append(parse_report_file(f, num, is_especial=True))

with open('dados/videos_descobertos.json', 'r', encoding='utf-8') as f:
    catalog_videos = json.load(f)

analyzed_ids = set(c['vid_id'] for c in centrais + especiais)
candidates = [v for v in catalog_videos if v.get('id') not in analyzed_ids]

print(f"Centrais: {len(centrais)}, Especiais: {len(especiais)}, Candidatos: {len(candidates)}")

with open('scratch/catalog_data_ready.json', 'w', encoding='utf-8') as f:
    json.dump({
        'centrais': centrais,
        'especiais': especiais,
        'candidates': candidates,
        'thematic_map': thematic_map
    }, f, ensure_ascii=False, indent=2)
print("Saved scratch/catalog_data_ready.json!")
