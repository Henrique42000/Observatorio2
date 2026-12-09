import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/transcripts/transcript_R_rks4_zRhk.txt', encoding='utf-8') as f:
    text = f.read()

total_chars = len(text)
total_seconds = 3749  # 62m 29s

chunks = [c.strip() for c in text.split('>>') if c.strip()]

curr_char = 0
timeline = []

for i, c in enumerate(chunks):
    # approximate timestamp
    start_sec = int((curr_char / total_chars) * total_seconds)
    curr_char += len(c)
    end_sec = int((curr_char / total_chars) * total_seconds)
    
    start_min, start_s = divmod(start_sec, 60)
    end_min, end_s = divmod(end_sec, 60)
    
    time_str = f"{start_min:02d}:{start_s:02d}"
    timeline.append({
        'index': i + 1,
        'time': time_str,
        'start_sec': start_sec,
        'end_sec': end_sec,
        'text': c
    })

print(f"Total chunks: {len(timeline)}")

# Select key thematic milestones across the 62 minutes
milestones = [
    (0, "Abertura de Gaiofato: O 'furo' do Nando Moura e corte do Flow"),
    (5, "Nando inicia denúncia: Investigação de meses e peça-chave do advogado do MBL"),
    (10, "A tese penal: Feindstrafrecht (Direito Penal do Inimigo) e higienismo social"),
    (18, "O perfil 'The Phallic Man' e postagens sobre Hitler/cultura grega ('Je suis Greek')"),
    (30, "A estética do MBL: Jaqueta de Renan Santos e o lançamento da Missão"),
    (45, "A matéria de imprensa e o tweet de convite para o Congresso do MBL em 29/11"),
    (60, "The Phallic Man e o Discord de Nick Land (Dark Enlightenment / Aceleracionismo)"),
    (80, "A BOMBA PROBATÓRIA: A chantagem do 'Cannabis Papo' (Robert Baron e MC David Lins)"),
    (95, "Página 26, Tópico 11 da Petição Policial: O advogado confessa que 'The Felic Man é Emanuel e está com o MBL'"),
    (115, "O papel de Emanuel como 'Chief of Staff' do MBL/Renan Santos em Washington"),
    (130, "Curtis Yarvin (Mencius Moldbug): A conexão neorreacionária no Congresso do MBL"),
    (150, "A foto de Renan Santos, Emanuel, Curtis Yarvin e Eumenes"),
    (170, "Cronologia da virada neorreacionária: Cassação de Arthur do Val (17/05/2022)"),
    (185, "Síntese de Gaiofato: MBL como empresa comercial (Revista Valete) e perigo das bases organizadas"),
]

for idx, label in milestones:
    if idx < len(timeline):
        item = timeline[idx]
        print(f"\n[~{item['time']}] MARCO: {label}")
        print(f"  Texto: {item['text'][:180].replace(chr(10), ' ')}...")
