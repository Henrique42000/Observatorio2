import re, json, sys

sys.stdout.reconfigure(encoding='utf-8')

vtt_path = "dados/WQ00VhT5P3k.pt.vtt"
with open(vtt_path, "r", encoding="utf-8") as f:
    text = f.read()

cue_block_pattern = re.compile(r'(\d{2}:\d{2}:\d{2}\.\d{3}|\d{2}:\d{2}\.\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}\.\d{3}|\d{2}:\d{2}\.\d{3})[^\n]*\n(.*?)(?=\n\n|\Z)', re.DOTALL)
cues = cue_block_pattern.findall(text)

chunks = []
curr_time = ""
curr_words = []

for start, end, body in cues:
    lines = [l.strip() for l in body.split("\n") if l.strip()]
    if not lines:
        continue
    prog_line = None
    for l in lines:
        if '<' in l and '>' in l and ':' in l:
            prog_line = l
            break
    if prog_line:
        cleaned = re.sub(r'</?c>', '', prog_line)
        tokens = re.split(r'<\d{2}:\d{2}:?\d{2}\.\d{3}>', cleaned)
        for tok in tokens:
            tok = tok.strip()
            if tok and not tok.startswith('&nbsp;'):
                tok = tok.replace('&nbsp;', ' ')
                if not curr_time:
                    curr_time = start[:8] # hh:mm:ss or mm:ss
                curr_words.append(tok)
                if ">>" in tok or len(curr_words) >= 28:
                    chunks.append((curr_time, " ".join(curr_words)))
                    curr_time = ""
                    curr_words = []

if curr_words:
    chunks.append((curr_time, " ".join(curr_words)))

print(f"Generated {len(chunks)} timed paragraphs")

txt_lines = [f"[{ts}] {body}" for ts, body in chunks]
with open("dados/transcript_WQ00VhT5P3k.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(txt_lines))

with open("dados/transcript_WQ00VhT5P3k.json", "w", encoding="utf-8") as f:
    json.dump([{"timestamp": ts, "text": body} for ts, body in chunks], f, ensure_ascii=False, indent=2)

print("Saved clean transcript to dados/transcript_WQ00VhT5P3k.txt and dados/transcript_WQ00VhT5P3k.json")
