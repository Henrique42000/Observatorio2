#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Prospecção e Descoberta de Canais Estratégicos no YouTube para o Observatório.
Varre categorias-chave (Jornalismo Investigativo, STF/Judiciário, Economia/Finanças, 
Geopolítica/Defesa, Crítica Cultural e Comportamento Digital) e consolida os achados.
"""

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

CATEGORIAS = [
    {
        "nicho": "🏛️ Bastidores do Poder, STF & Investigação Política",
        "buscas": [
            ("Foro de Teresina Revista Piauí", "Foro de Teresina / Piauí"),
            ("Medo e Delírio em Brasília podcast", "Medo e Delírio em Brasília"),
            ("ICL Notícias Eduardo Moreira STF", "ICL Notícias"),
            ("Jota Info STF julgamentos", "JOTA"),
            ("TV GGN Luis Nassif analise", "TV GGN (Luis Nassif)"),
            ("Canal MyNews Mara Luquet analise politica", "MyNews")
        ]
    },
    {
        "nicho": "💰 Economia Política, Sistema Financeiro & Macro",
        "buscas": [
            ("Fernando Ulrich juros bancos macroeconomia", "Fernando Ulrich"),
            ("Andre Roncaglia economia politica", "André Roncaglia"),
            ("Paulo Gala Brasil complexidade economica", "Paulo Gala"),
            ("Suno Noticias Tiago Reis analise mercado", "Suno Notícias / Tiago Reis")
        ]
    },
    {
        "nicho": "🌍 Geopolítica Global, Defesa & Relações Internacionais",
        "buscas": [
            ("Xadrez Verbal Filipe Figueiredo politica internacional", "Xadrez Verbal"),
            ("Petit Journal geopolitica Daniel Sousa", "Petit Journal"),
            ("Hoje no Mundo Militar conflitos", "Hoje no Mundo Militar")
        ]
    },
    {
        "nicho": "🎭 Ensaísmo, Crítica de Mídia & Comportamento Digital",
        "buscas": [
            ("Meteoro Brasil analise semiótica politica", "Meteoro Brasil"),
            ("Normose ensaio visual sociedade", "Normose"),
            ("Gaveta audiovisual internet comportamento", "Gaveta"),
            ("Tiago Santineli stand up politica", "Tiago Santineli")
        ]
    },
    {
        "nicho": "📻 Opinião e Direita Independente / Conservadora",
        "buscas": [
            ("Revista Oeste debate analise politica", "Revista Oeste"),
            ("Claudio Dantas bastidores brasilia", "Claudio Dantas"),
            ("Gazeta do Povo analise politica brasilia", "Gazeta do Povo")
        ]
    }
]

def prospeccionar_canais():
    ydl_opts = {
        'quiet': True,
        'skip_download': True,
        'extract_flat': True
    }
    
    catalogo = []
    canais_vistos = set()

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for cat in CATEGORIAS:
            nicho_nome = cat["nicho"]
            print(f"\n[*] Prospeccionando nicho: {nicho_nome}...")
            
            for termo_busca, nome_sugerido in cat["buscas"]:
                try:
                    res = ydl.extract_info(f"ytsearch2:{termo_busca}", download=False)
                    entries = res.get('entries', [])
                    for e in entries:
                        if not e:
                            continue
                        uploader = e.get('uploader') or nome_sugerido
                        if uploader in canais_vistos:
                            continue
                        canais_vistos.add(uploader)
                        
                        item = {
                            "nicho": nicho_nome,
                            "canal": uploader,
                            "termo_pesquisado": termo_busca,
                            "video_recente_titulo": e.get('title'),
                            "video_url": f"https://www.youtube.com/watch?v={e.get('id')}",
                            "video_id": e.get('id'),
                            "canal_url": e.get('uploader_url') or e.get('channel_url') or f"https://www.youtube.com/results?search_query={uploader.replace(' ', '+')}"
                        }
                        catalogo.append(item)
                        print(f"  -> Encontrado: {uploader} | Vídeo: {e.get('title')[:60]}...")
                        break
                except Exception as err:
                    print(f"  [!] Erro em '{termo_busca}': {err}")

    out_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dados", "prospeccao_novos_canais_youtube.json")
    with open(out_file, "w", encoding="utf-8") as fp:
        json.dump(catalogo, fp, ensure_ascii=False, indent=2)
        
    print(f"\n✅ Prospecção finalizada: {len(catalogo)} canais encontrados.")
    print(f"Arquivo salvo em: {out_file}")

if __name__ == "__main__":
    prospeccionar_canais()
