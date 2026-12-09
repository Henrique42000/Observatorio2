#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analisador Temporal Fino do Live Chat (2w3ow8x7q_s)
Mapeia o Z-Score por minuto do vídeo (0 a 253 min) para sincronização cruzada com a fala.
"""
import json
import math
from collections import defaultdict

with open('dados/live_chat_parsed_2w3ow8x7q_s.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

messages = data.get('messages', [])
print(f"Total msgs: {len(messages)}")

# Agrupar por minuto do vídeo (video_offset_sec // 60)
minute_counts = defaultdict(int)
minute_msgs = defaultdict(list)

for m in messages:
    sec = m.get('video_offset_sec', 0)
    minute = int(sec // 60)
    minute_counts[minute] += 1
    minute_msgs[minute].append(m)

# Calcular Média e Desvio Padrão
minutes = list(range(0, 254))
counts = [minute_counts[m] for m in minutes]
mean_vol = sum(counts) / len(counts)
variance = sum((c - mean_vol) ** 2 for c in counts) / len(counts)
std_vol = math.sqrt(variance)

print(f"Janelas de 1 min: {len(minutes)}")
print(f"Média de msgs/min: {mean_vol:.2f} | Desvio Padrão: {std_vol:.2f}")

bursts = []
for m in minutes:
    c = minute_counts[m]
    z = (c - mean_vol) / std_vol if std_vol > 0 else 0
    if z >= 3.0:
        sample_texts = [msg['text'] for msg in minute_msgs[m][:5]]
        bursts.append({
            'minute': m,
            'hh_mm': f"{m//60:02d}:{m%60:02d}",
            'count': c,
            'z_score': round(z, 2),
            'samples': sample_texts
        })

bursts.sort(key=lambda x: x['count'], reverse=True)
print(f"\nPicos Anômalos Detectados (Z >= 3.0): {len(bursts)}")
for b in bursts[:15]:
    print(f"Minuto {b['hh_mm']} (m={b['minute']}): {b['count']} msgs (Z = {b['z_score']}) | Ex: {b['samples'][0] if b['samples'] else ''}")

# Top 10 momentos mais intensos
out_burst = {
    'mean_msgs_per_min': round(mean_vol, 2),
    'std_msgs_per_min': round(std_vol, 2),
    'total_bursts': len(bursts),
    'top_bursts': bursts
}

with open('dados/bursts_live_chat_2w3ow8x7q_s.json', 'w', encoding='utf-8') as f:
    json.dump(out_burst, f, ensure_ascii=False, indent=2)

print("\nSalvo em dados/bursts_live_chat_2w3ow8x7q_s.json")
