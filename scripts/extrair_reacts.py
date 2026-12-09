import sys
import yt_dlp
import json

sys.stdout.reconfigure(encoding='utf-8')

react_ids = [
    'o7q-_Kz9qts', # Marcelo Brigadeiro React
    'eQxBSOgG91Y', # Arthur do Val reage e responde
    'P8lshTiMVx4', # Super Xandao React
    'ND-f7T-Qfx4', # Gustavo Gaiofato (História Cabeluda)
    'opC0q5EcPik', # Não Adivinho
    '4R-0a6ywwj8', # Tamir Felipe
    'wMEXIkViOVY', # Inteligência Ltda #1939
]

ydl_opts = {'quiet': True, 'skip_download': True}
results = {}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    for vid in react_ids:
        try:
            info = ydl.extract_info(f'https://www.youtube.com/watch?v={vid}', download=False)
            results[vid] = {
                'id': vid,
                'title': info.get('title'),
                'uploader': info.get('uploader'),
                'view_count': info.get('view_count'),
                'like_count': info.get('like_count'),
                'duration': info.get('duration'),
                'upload_date': info.get('upload_date'),
                'description': info.get('description')[:500] if info.get('description') else ''
            }
            print(f"[+] {vid} | {info.get('uploader')} | Views: {info.get('view_count')} | Titulo: {info.get('title')}")
        except Exception as e:
            print(f"[!] Erro {vid}: {e}")

with open('dados/reacts_detalhados.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print("[+] Concluído e salvo em dados/reacts_detalhados.json")
