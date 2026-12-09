import sys
import yt_dlp
import json

sys.stdout.reconfigure(encoding='utf-8')

queries = [
    'nando moura flow react',
    'nando moura tres irmaos react',
    'react nando moura podcast 3 irmaos',
    'mbl responde nando moura flow',
    'arthur do val react nando moura',
    'renan santos react nando moura'
]

ydl_opts = {
    'quiet': True,
    'extract_flat': True,
    'skip_download': True
}

all_results = {}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    for q in queries:
        print(f"\n==========================================")
        print(f"[*] Buscando: {q}")
        print(f"==========================================")
        try:
            res = ydl.extract_info(f"ytsearch10:{q}", download=False)
            entries = res.get('entries', [])
            all_results[q] = entries
            for i, e in enumerate(entries):
                print(f"[{i+1}] ID: {e.get('id')} | Canal: {e.get('uploader')} | Views: {e.get('view_count', 'N/A')}")
                print(f"    Titulo: {e.get('title')}")
                print(f"    URL: https://www.youtube.com/watch?v={e.get('id')}")
        except Exception as ex:
            print(f"[!] Erro ao buscar '{q}': {ex}")

with open('dados/reacts_descobertos.json', 'w', encoding='utf-8') as f:
    json.dump(all_results, f, ensure_ascii=False, indent=2)

print("\n[+] Busca concluída e salva em dados/reacts_descobertos.json")
