#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atualização em lote dos comentários dos vídeos e lives mais recentes (últimos 3 dias)
Observatório 2026
"""
import sys
import os

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(BASE_DIR, "scripts"))

from aquisitor_v2 import processar_video

# Lista dos vídeos mais recentes e cruciais dos últimos 3 dias
VIDEOS_RECENTES = [
    "EPMZfAfcQQI",  # Desculpa Qualquer Coisa #072
    "-wYzwjaERlI",  # Desce a Letra Show
    "hSUhWdeok-g",  # Podcast 3 Irmãos Caravana (5h47m)
    "v4BU8t1KbZI",  # Podcast 3 Irmãos Caravana (Live Stream)
    "VJ6MP8FTcmY",  # Sobreviva ao Brasil
    "OUMl-5qcBQk",  # Ação Horizontal
    "A_VXJqMGy7w",  # Cortes do Flow Bastidores
    "K0tCM9067o0",  # Legião das Ideias Mabel Reage
    "g8Dhid1t3CM",  # História Cabeluda Gaiofato
    "DeXz10Vo_jk",  # New York Treta Glenda
    "KG5ShYYrEus",  # Nando Moura Coagindo Podcasts
    "bsa5kxoWFn4",  # Talk Flow Igor Solta o Verbo
    "caMwq9bsL0o",  # Flow #655 3 Irmãos + Petry
]

def main():
    print(f"[*] Iniciando atualização de comentários para {len(VIDEOS_RECENTES)} vídeos recentes...")
    sucessos = 0
    total_comms = 0
    
    for i, vid in enumerate(VIDEOS_RECENTES, 1):
        print(f"\n[{i}/{len(VIDEOS_RECENTES)}] Processando {vid}...")
        try:
            res = processar_video(
                url_ou_id=vid,
                force=True,
                cookies_path=None,
                capturar_livechat=False,
                capturar_transcricao=False, # Transcrições já existem
                verbose=True
            )
            if res.get("sucesso"):
                sucessos += 1
                total_comms += res.get("comentarios_salvos", 0)
        except Exception as e:
            print(f"  [!] Erro ao processar {vid}: {e}")

    print(f"\n{'='*70}")
    print(f"[*] Atualização concluída: {sucessos}/{len(VIDEOS_RECENTES)} vídeos atualizados.")
    print(f"[*] Total de comentários atualizados coletados: {total_comms:,}")
    print(f"{'='*70}\n")

if __name__ == "__main__":
    main()
