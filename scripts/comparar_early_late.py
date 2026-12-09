import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/analise_acao_reacao_nikolas.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

hits = data['specific_hits']
early = [h for h in hits if h['minute_str'].startswith('12:') or h['minute_str'].startswith('13:')]
late = [h for h in hits if h['minute_str'].startswith('14:') or h['minute_str'].startswith('15:')]

print(f"Total Early Hits (12:00 - 13:59): {len(early)}")
for i, h in enumerate(early[:10], 1):
    print(f"E{i} [{h['time_str']}] {h['author']}: \"{h['text'][:120]}...\"")

print("\n" + "="*60)
print(f"Total Post-Command Hits (14:00 - 15:06): {len(late)}")
for i, h in enumerate(late[:15], 1):
    print(f"L{i} [{h['time_str']}] {h['author']}: \"{h['text'][:120]}...\"")
