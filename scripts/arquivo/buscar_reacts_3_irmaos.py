import sys
import yt_dlp
import json

sys.stdout.reconfigure(encoding='utf-8')

queries = [
    'nando moura podcast tres irmaos react',
    'mbl nando moura 3 irmaos',
    'arthur do val nando moura tres irmaos',
    'renan santos nando moura tres irmaos',
    'cortes 3 irmaos nando moura'
]

ydl_opts = {
    'quiet': True,
    'extract_flat': True,
    'skip_download': True
}

results = {}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    for q in queries:
        print(f"\n[*] Buscando: {q}")
        try:
            res = ydl.extract_info(f"ytsearch8:{q}", download=False)
            entries = res.get('entries', [])
            for e in entries:
                vid = e.get('id')
                if vid not in results:
                    results[vid] = {
                        'id': vid,
                        'title': e.get('title'),
                        'uploader': e.get('uploader'),
                        'view_count': e.get('view_count'),
                        'url': f"https://www.youtube.com/watch?v={vid}"
                    }
                    print(f"  -> [{vid}] ({e.get('uploader')}) {e.get('title')} ({e.get('view_count')} views)")
        except Exception as ex:
            print(f"  [!] Erro: {ex}")

with open('dados/reacts_3_irmaos.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"\n[+] Total de vídeos únicos encontrados para 3 Irmãos: {len(results)}")
