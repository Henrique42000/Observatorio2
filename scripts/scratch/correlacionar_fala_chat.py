#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import re

with open('dados/transcript_2w3ow8x7q_s.txt', 'r', encoding='utf-8') as f:
    transcript = f.readlines()

def get_speech_in_range(start_sec, end_sec):
    res = []
    for line in transcript:
        m = re.match(r'\[(\d{2}):(\d{2}):(\d{2})\]\s*(.*)', line)
        if m:
            hh, mm, ss, text = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4)
            sec = hh * 3600 + mm * 60 + ss
            if start_sec <= sec <= end_sec:
                res.append(f"[{hh:02d}:{mm:02d}:{ss:02d}] {text}")
    return res

print("=== FALA NO PICO 1: 00:38 (Z = 6.03) ===")
for l in get_speech_in_range(37*60, 39*60)[:12]:
    print(" ", l)

print("\n=== FALA NO PICO 2: 01:26 (Z = 4.39) ===")
for l in get_speech_in_range(85*60, 87*60)[:12]:
    print(" ", l)

# Top 10 minutos mais ativos no chat
with open('dados/live_chat_parsed_2w3ow8x7q_s.json', 'r', encoding='utf-8') as f:
    chat_data = json.load(f)

from collections import defaultdict
min_counts = defaultdict(int)
for m in chat_data['messages']:
    min_counts[int(m['video_offset_sec'] // 60)] += 1

top_mins = sorted(min_counts.items(), key=lambda x: x[1], reverse=True)[:10]
print("\n=== TOP 10 MINUTOS MAIS ATIVOS NO CHAT ===")
for m, c in top_mins:
    hh = m // 60
    mm = m % 60
    z = (c - 14.37) / 8.57
    print(f"[{hh:02d}:{mm:02d}] {c} msgs (Z = {z:.2f})")
