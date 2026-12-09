#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re

keywords = [
    "bet", "influencer", "lula", "haddad", "deive", "jon vlogs", "deolane",
    "carlinhos", "felipe neto", "câmera", "descarregou", "dinheiro", "tigrinho",
    "blaze", "governo", "proibi", "ministério", "fazenda", "anatel", "bloqueio"
]

with open('dados/transcript_2w3ow8x7q_s.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")

# Group by 15-minute segments
segments = {}
for line in lines:
    m = re.match(r'\[(\d{2}):(\d{2}):(\d{2})\]\s*(.*)', line)
    if m:
        hh, mm, ss, text = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4)
        minute_total = hh * 60 + mm
        seg_idx = minute_total // 15 # 15-min buckets
        seg_label = f"{seg_idx*15//60:02d}:{seg_idx*15%60:02d} - {(seg_idx+1)*15//60:02d}:{(seg_idx+1)*15%60:02d}"
        if seg_label not in segments:
            segments[seg_label] = []
        segments[seg_label].append(text)

print(f"Total 15-min buckets: {len(segments)}")
for seg_label, texts in segments.items():
    combined = " ".join(texts).lower()
    matches = [k for k in keywords if k in combined]
    sample = texts[0] if texts else ""
    print(f"[{seg_label}] Lines: {len(texts)} | Keywords: {', '.join(matches[:6])} | Preview: {sample[:80]}")
