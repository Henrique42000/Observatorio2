import json
import math
import sys
import re
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

# Carregar dados consolidados
with open('dados/dossie_comentarios_alex_d1f5e.json', 'r', encoding='utf-8') as f:
    d = json.load(f)

comms = d['comentarios']

chat_comms = [c for c in comms if c['tipo'] == 'Live Chat']
video_comms = [c for c in comms if c['tipo'] == 'Comentário de Vídeo']

def calc_entropy(text):
    if not text: return 0.0
    text = text.lower()
    # Char entropy
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    l = len(text)
    h_char = -sum((cnt / l) * math.log2(cnt / l) for cnt in freq.values())
    
    # Word entropy
    words = re.findall(r'\b\w+\b', text)
    if not words: return h_char, 0.0, 0.0
    w_freq = {}
    for w in words:
        w_freq[w] = w_freq.get(w, 0) + 1
    lw = len(words)
    h_word = -sum((cnt / lw) * math.log2(cnt / lw) for cnt in w_freq.values())
    
    # Herdan's C (log V / log N)
    v = len(w_freq)
    c_herdan = math.log10(v) / math.log10(lw) if lw > 1 and v > 0 else 1.0
    return h_char, h_word, c_herdan

# 1. Entropia comparativa Chat vs Vídeo
chat_texts = [c['texto'] for c in chat_comms]
video_texts = [c['texto'] for c in video_comms]

chat_h_char, chat_h_word, chat_c = calc_entropy(" ".join(chat_texts))
vid_h_char, vid_h_word, vid_c = calc_entropy(" ".join(video_texts))

# 2. Análise Temporal de Intervalos no Live Chat (IMI - Inter-Message Interval)
# Extrair timestamps do Flow #653
flow_chat = [c for c in chat_comms if 'CkWK3xYDI4Y' in c['arquivo']]
dt_list = []
for c in flow_chat:
    ts_str = c['timestamp']
    try:
        dt = datetime.strptime(ts_str, '%Y-%m-%d %H:%M:%S')
        dt_list.append(dt)
    except:
        pass

dt_list.sort()
intervals = []
for i in range(1, len(dt_list)):
    diff = (dt_list[i] - dt_list[i-1]).total_seconds()
    intervals.append(diff)

avg_imi = sum(intervals) / len(intervals) if intervals else 0
min_imi = min(intervals) if intervals else 0
max_imi = max(intervals) if intervals else 0

# Desvio padrão dos intervalos
std_imi = math.sqrt(sum((x - avg_imi) ** 2 for x in intervals) / len(intervals)) if len(intervals) > 1 else 0

# 3. Leet-Speak / Evasão
leet_pattern = re.compile(r'\b\w*[0-9@_$-]+\w*\b|[a-zA-Z]\s+[0-9]\s+[a-zA-Z]')
evasion_words = ['ab0rt0', 'c0ação', 'p4rtid0', 'ne0n4zis', 'ne0n4z1s', 'n4z1sm0', 'b4ndid4', 'vi0lação', 'f 0 d a', 'cr1mes', 'hip0cr1sias', 'pikka', 's0nsa', 'ame4ç4ndo', 'lix0']

evasion_matches = []
for c in comms:
    t = c['texto'].lower()
    for ew in evasion_words:
        if ew in t:
            evasion_matches.append((ew, c['fonte'], c['texto'][:80]))

# 4. Contextual Grounding (Timestamps de vídeo, citações de pessoas reais)
timestamp_mentions = []
for c in video_comms:
    ts_refs = re.findall(r'\b\d{1,2}:\d{2}\b', c['texto'])
    if ts_refs:
        timestamp_mentions.append((ts_refs, c['fonte'], c['texto'][:80]))

# 5. Cruzamento com base de outros suspeitos (Co-ocorrência em vídeos)
with open('dados/base_contas_inorganicas_bots.json', 'r', encoding='utf-8') as f:
    base = json.load(f)

perfis_base = base.get('perfis', [])
alex_fontes = set(c['fonte'].replace('comments_', '').replace('info_', '').replace('comentarios_', '').replace('.json', '').replace('.info', '') for c in comms)

co_ocorrencias = {}
for p in perfis_base:
    p_auth = p.get('author', '')
    if p_auth == '@Alex-d1f5e': continue
    p_comms = p.get('comentarios_auditados', [])
    for pc in p_comms:
        canal = pc.get('canal', '')
        if canal in alex_fontes:
            co_ocorrencias.setdefault(p_auth, set()).add(canal)

top_co = sorted(co_ocorrencias.items(), key=lambda x: len(x[1]), reverse=True)

# Resultados consolidados
res = {
    'total_comentarios': len(comms),
    'chat_count': len(chat_comms),
    'video_count': len(video_comms),
    'metricas_entropia': {
        'chat': {'h_char': round(chat_h_char, 3), 'h_word': round(chat_h_word, 3), 'herdan_c': round(chat_c, 3)},
        'video': {'h_char': round(vid_h_char, 3), 'h_word': round(vid_h_word, 3), 'herdan_c': round(vid_c, 3)},
        'delta_h_char': round(vid_h_char - chat_h_char, 3)
    },
    'temporal_livechat': {
        'total_mensagens_fluxo': len(dt_list),
        'intervalo_medio_segundos': round(avg_imi, 1),
        'intervalo_min_segundos': min_imi,
        'intervalo_max_segundos': max_imi,
        'desvio_padrao_imi': round(std_imi, 1),
        'taxa_rajada_menor_20s': round(sum(1 for x in intervals if x <= 20) / len(intervals) * 100, 1) if intervals else 0
    },
    'evasao_lexical': {
        'total_matches': len(evasion_matches),
        'exemplos': evasion_matches[:8]
    },
    'grounding_contextual': {
        'comentarios_com_minutagem': len(timestamp_mentions),
        'exemplos_minutagem': timestamp_mentions
    },
    'top_co_ocorrencias': [(auth, list(vids)) for auth, vids in top_co[:5]]
}

with open('dados/auditoria_forense_alex_d1f5e_bot_check.json', 'w', encoding='utf-8') as f:
    json.dump(res, f, ensure_ascii=False, indent=2)

print("AUDITORIA CONCLUÍDA! Resumo:")
print(json.dumps(res, ensure_ascii=False, indent=2))
