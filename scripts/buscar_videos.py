import sys
import os
import json

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

try:
    import truststore
    truststore.inject_into_ssl()
except ImportError:
    pass

import yt_dlp

def search_political_scenario_videos():
    queries = [
        # 1. Eleição Presidencial & Candidatos
        "eleicoes 2026 pesquisa lula flavio bolsonaro",
        "augusto cury presidente 2026 entrevista debate",
        "ronaldo caiado presidente 2026 sabatina",
        "renan santos mbl toffoli candidatura 2026",
        
        # 2. Judiciário, STF e TSE
        "stf alexandre de moraes toffoli decisao politica",
        "tse julgamento candidatos 2026",
        
        # 3. Congresso Nacional, Partidos e Disputas Estaduais
        "congresso nacional centrão gilberto kassab psd",
        "eleicoes 2026 senado governo de sao paulo rj minas",
        
        # 4. Debates Digitais, Reacts e Análise Política Independente
        "tamir felipe analise politica",
        "luideverso react politica mbl lula bolsonaro",
        "analise cenario politico brasil economia juros inflacao"
    ]

    all_results = []
    seen_ids = set()
    
    ydl_opts = {
        'quiet': True,
        'skip_download': True,
        'extract_flat': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for q in queries:
            print(f"[*] Buscando termo político: '{q}'...")
            try:
                data = ydl.extract_info(f"ytsearch5:{q}", download=False)
                entries = data.get('entries', [])
                for e in entries:
                    if not e:
                        continue
                    vid_id = e.get('id')
                    if vid_id and vid_id not in seen_ids:
                        seen_ids.add(vid_id)
                        all_results.append({
                            'id': vid_id,
                            'title': e.get('title'),
                            'uploader': e.get('uploader'),
                            'url': f"https://www.youtube.com/watch?v={vid_id}",
                            'query': q
                        })
            except Exception as err:
                print(f"[!] Erro ao buscar '{q}': {err}")

    print("\n" + "=" * 70)
    print(f"🎯 VÍDEOS ENCONTRADOS PARA O PANORAMA POLÍTICO ({len(all_results)} vídeos):")
    print("=" * 70)

    for i, v in enumerate(all_results, 1):
        print(f"[{i}] {v['title']}")
        print(f"    Canal: {v['uploader']} | Link: {v['url']}")
        print()

    # Salvar em JSON no banco de dados
    out_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dados", "videos_descobertos.json")
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)
    print(f"[+] Catálogo atualizado salvo em: {out_file}")

if __name__ == "__main__":
    search_political_scenario_videos()
