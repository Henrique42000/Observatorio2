#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re
import sys

def parse_vtt(vtt_path):
    with open(vtt_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    # Blocks: 00:00:00.000 --> 00:00:05.000
    # text
    lines = content.splitlines()
    cues = []
    current_time = None
    seen_texts = set()
    cleaned_dialogue = []
    
    time_re = re.compile(r'(\d{2}:\d{2}:\d{2}\.\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}\.\d{3})')
    tag_re = re.compile(r'<[^>]+>')
    
    last_text = ""
    for line in lines:
        m = time_re.match(line)
        if m:
            current_time = m.group(1)[:8] # HH:MM:SS
            continue
        if current_time and line.strip() and not line.startswith('WEBVTT') and not line.startswith('Kind:') and not line.startswith('Language:'):
            text = tag_re.sub('', line).strip()
            # Deduplicate rolling captions
            if text and text != last_text and not text.isdigit():
                # Avoid simple substring duplicates from rolling vtt
                if not (last_text and text in last_text and len(text) > 5):
                    cleaned_dialogue.append(f"[{current_time}] {text}")
                    last_text = text

    return cleaned_dialogue

if __name__ == '__main__':
    vtt = 'dados/subs_2w3ow8x7q_s.pt.vtt'
    dialogue = parse_vtt(vtt)
    print(f"Total lines extracted: {len(dialogue)}")
    out_path = 'dados/transcript_2w3ow8x7q_s.txt'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write("\n".join(dialogue))
    print(f"Saved to {out_path}")
    print("\nFirst 10 lines:")
    for l in dialogue[:10]:
        print(" ", l)
    print("\nLast 10 lines:")
    for l in dialogue[-10:]:
        print(" ", l)
