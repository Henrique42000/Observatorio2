import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/transcripts/transcript_R_rks4_zRhk.txt', encoding='utf-8') as f:
    text = f.read()

# Let's inspect the sections or chunks of the transcript
chunks = [c.strip() for c in text.split('>>') if c.strip()]
print(f"Total de segmentos (>>): {len(chunks)}")

for i, c in enumerate(chunks[:25]):
    # find who is speaking: Gaiofato vs Nando video
    speaker = "Gaiofato" if i == 0 or "Nando Moura" in c or "vamos ver" in c else "Vídeo / Nando / Gaiofato"
    print(f"\n--- Bloco {i+1} ({len(c)} chars) ---")
    print(c[:250].replace('\n', ' ') + "...")
