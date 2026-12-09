import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open('dados/analise_acao_reacao_nikolas.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"Total specific hits: {len(data['specific_hits'])}")
for i, h in enumerate(data['specific_hits'], 1):
    wl_info = f" [WL IMC={h['watchlist_info']['imc']}]" if h.get('is_watchlist') and h.get('watchlist_info') else ""
    t1 = "T1(Flow/Ataque)" if h['t1_echo'] else ""
    t2 = "T2(Tolerância/Narrativa)" if h['t2_echo'] else ""
    tags = " | ".join(filter(None, [t1, t2]))
    print(f"#{i} [{h['time_str']}] {h['author']}{wl_info} [{tags}]")
    print(f"    \"{h['text']}\"\n")
