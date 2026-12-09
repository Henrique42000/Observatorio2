#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🏛️ CLI UNIFICADO DO OBSERVATÓRIO DO CENÁRIO POLÍTICO BRASILEIRO 2026
Permite busca de novos conteúdos, análise acelerada de vídeos (legendas + Whisper AI),
auditoria empírica da imprensa e diagnóstico geral de dados.
"""

import sys
import os
import argparse
import json
import glob
from collections import Counter, defaultdict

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
from youtube_transcript_api import YouTubeTranscriptApi

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
DADOS_DIR = os.path.join(BASE_DIR, "dados")
RELATORIOS_DIR = os.path.join(BASE_DIR, "relatorios")
CONSOLIDADOS_DIR = os.path.join(RELATORIOS_DIR, "consolidados")
ESPECIAIS_DIR = os.path.join(RELATORIOS_DIR, "especiais_fofoca_entretenimento")

os.makedirs(DADOS_DIR, exist_ok=True)
os.makedirs(RELATORIOS_DIR, exist_ok=True)
os.makedirs(CONSOLIDADOS_DIR, exist_ok=True)
os.makedirs(ESPECIAIS_DIR, exist_ok=True)

def extrair_video_id(url_ou_id):
    if "youtu.be/" in url_ou_id:
        return url_ou_id.split("youtu.be/")[1].split("?")[0]
    elif "watch?v=" in url_ou_id:
        return url_ou_id.split("watch?v=")[1].split("&")[0]
    return url_ou_id

def cmd_status():
    print("\n" + "=" * 75)
    print("🏛️ STATUS DO OBSERVATÓRIO DO CENÁRIO POLÍTICO BRASILEIRO 2026")
    print("=" * 75)
    
    # 1. Vídeos catalogados
    videos_file = os.path.join(DADOS_DIR, "videos_descobertos.json")
    meta_dir = os.path.join(DADOS_DIR, "meta")
    v_count = 0
    if os.path.exists(videos_file):
        try:
            with open(videos_file, "r", encoding="utf-8") as f:
                vdata = json.load(f)
                v_count = len(vdata)
        except Exception:
            pass
    if v_count == 0 and os.path.exists(meta_dir):
        v_count = len([f for f in os.listdir(meta_dir) if f.endswith(".json")])
    print(f"[+] Vídeos Catalogados no Ecossistema: {v_count}")
    
    # 2. Relatórios por Categoria
    relat_indiv = [f for f in os.listdir(RELATORIOS_DIR) if f.endswith(".md") and f[0].isdigit()]
    relat_cons = [f for f in os.listdir(CONSOLIDADOS_DIR) if f.endswith(".md")] if os.path.exists(CONSOLIDADOS_DIR) else []
    relat_esp = [f for f in os.listdir(ESPECIAIS_DIR) if f.endswith(".md")] if os.path.exists(ESPECIAIS_DIR) else []
    
    mega_dir = os.path.join(RELATORIOS_DIR, "mega_relatorios")
    personas_dir = os.path.join(RELATORIOS_DIR, "personas")
    dinamicos_dir = os.path.join(RELATORIOS_DIR, "dinamicos")
    demandados_dir = os.path.join(RELATORIOS_DIR, "estudos_demandados")
    
    relat_mega = [f for f in os.listdir(mega_dir) if f.endswith(".md") and f.startswith("MR")] if os.path.exists(mega_dir) else []
    relat_per = [f for f in os.listdir(personas_dir) if f.endswith(".md") and f.startswith("RP")] if os.path.exists(personas_dir) else []
    relat_din = [f for f in os.listdir(dinamicos_dir) if f.endswith(".md")] if os.path.exists(dinamicos_dir) else []
    relat_dem = [f for f in os.listdir(demandados_dir) if f.endswith(".md")] if os.path.exists(demandados_dir) else []
    
    print(f"[+] Relatórios Centrais de Inteligência Política (R01 a R{len(relat_indiv):02d}): {len(relat_indiv)}")
    print(f"[+] Relatórios Especiais Segregados (Fofoca/Entretenimento Esp01 a Esp{len(relat_esp):02d}): {len(relat_esp)}")
    print(f"[+] Macro-Dossiês Estratégicos & Consolidados: {len(relat_cons)}")
    print(f"[+] Mega Relatórios Temáticos (Fusão & Prospectiva): {len(relat_mega)}")
    print(f"[+] Relatórios de Personas & Perfis Políticos: {len(relat_per)}")
    print(f"[+] Relatórios Dinâmicos (Plantão STF / Ao Vivo): {len(relat_din)}")
    print(f"[+] Estudos Demandados & Específicos: {len(relat_dem)}")
    
    # 3. Bases de Comentários e Transcrições (Varredura Completa)
    comments_dir = os.path.join(DADOS_DIR, "comments")
    transcripts_dir = os.path.join(DADOS_DIR, "transcripts")
    subs_dir = os.path.join(DADOS_DIR, "subs")
    
    c_files = glob.glob(os.path.join(comments_dir, "*.json")) + glob.glob(os.path.join(DADOS_DIR, "comments_*.json")) + glob.glob(os.path.join(DADOS_DIR, "comentarios_*.json"))
    c_files = list(set(c_files))
    
    t_files = glob.glob(os.path.join(transcripts_dir, "*.txt")) + glob.glob(os.path.join(DADOS_DIR, "transcript_*.txt"))
    t_files = list(set(t_files))
    
    sub_files = glob.glob(os.path.join(subs_dir, "*")) if os.path.exists(subs_dir) else []
    
    total_comments_count = 0
    for cf in c_files:
        try:
            with open(cf, "r", encoding="utf-8", errors="ignore") as f:
                cjson = json.load(f)
                if isinstance(cjson, list):
                    total_comments_count += len(cjson)
                elif isinstance(cjson, dict):
                    total_comments_count += len(cjson.get("comments", []))
        except Exception:
            pass
            
    print(f"[+] Bases de Comentários Salvas: {len(c_files)} arquivos ({total_comments_count:,} comentários)")
    print(f"[+] Transcrições Integrais em Texto: {len(t_files)} arquivos")
    print(f"[+] Legendas e Arquivos de Legenda (Subs): {len(sub_files)} arquivos")
    
    # 4. Live Streams
    live_chats = glob.glob(os.path.join(DADOS_DIR, "live_chat_*.csv")) + glob.glob(os.path.join(DADOS_DIR, "live", "*"))
    print(f"[+] Monitoramento de Chats e Streams ao Vivo: {len(live_chats)} arquivos")

    # 5. Protocolo Forense Avançado (7 Camadas)
    forenses_md = [f for f in os.listdir(RELATORIOS_DIR) if f.startswith("FORENSE_") and f.endswith(".md")]
    forenses_json = [f for f in os.listdir(DADOS_DIR) if f.startswith("forense_") and f.endswith(".json")]
    print(f"[+] Dossiês Forenses V2 (Protocolo 7 Camadas): {len(forenses_md)} relatórios Markdown ({len(forenses_json)} datasets JSON)")

    indice_forense = os.path.join(DADOS_DIR, "indice_forense_geral.json")
    if os.path.exists(indice_forense):
        try:
            with open(indice_forense, "r", encoding="utf-8") as f:
                idata = json.load(f)
                total_aud = idata.get("total_auditados", 0)
                print(f"[+] Índice Geral de Inteligência Forense: {total_aud} vídeos indexados")
        except Exception:
            pass
    print("=" * 75 + "\n")

def cmd_buscar():
    print("[*] Iniciando varredura automatizada com yt-dlp...")
    queries = [
        "eleicoes 2026 pesquisa lula flavio bolsonaro",
        "augusto cury presidente 2026 entrevista debate",
        "ronaldo caiado presidente 2026 sabatina",
        "renan santos mbl toffoli candidatura 2026",
        "stf alexandre de moraes mendonca banco master",
        "tse julgamento candidatos 2026",
        "congresso nacional centrão gilberto kassab psd",
        "tamir felipe analise politica",
        "tv coiote banco master stf",
        "flow news felipe moura brasil stf",
        "jones manoel renan santos mbl faria lima",
        "igor 3k em quem votar 2026 flow",
        "romeu zema debate eleicoes 2026 novo",
        "geopolitica regional eleicoes brasil sul nordeste"
    ]
    
    videos_file = os.path.join(DADOS_DIR, "videos_descobertos.json")
    catalog = []
    known_ids = set()
    if os.path.exists(videos_file):
        try:
            with open(videos_file, "r", encoding="utf-8") as f:
                catalog = json.load(f)
                known_ids = {v["id"] for v in catalog if "id" in v}
        except Exception:
            pass
            
    new_found = 0
    ydl_opts = {'quiet': True, 'skip_download': True, 'extract_flat': True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for q in queries:
            print(f"[*] Buscando termo: '{q}'...")
            try:
                data = ydl.extract_info(f"ytsearch5:{q}", download=False)
                for e in data.get('entries', []) or []:
                    if not e:
                        continue
                    vid_id = e.get('id')
                    if vid_id and vid_id not in known_ids:
                        known_ids.add(vid_id)
                        catalog.append({
                            'id': vid_id,
                            'title': e.get('title'),
                            'uploader': e.get('uploader'),
                            'url': f"https://www.youtube.com/watch?v={vid_id}",
                            'query': q,
                            'duration': e.get('duration'),
                            'view_count': e.get('view_count')
                        })
                        new_found += 1
            except Exception as err:
                print(f"[!] Erro em '{q}': {err}")
                
    with open(videos_file, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
    print(f"\n[+] Busca finalizada. {new_found} novos vídeos adicionados. Total no catálogo: {len(catalog)}")

def cmd_analisar(url_ou_id):
    video_id = extrair_video_id(url_ou_id)
    url = f"https://www.youtube.com/watch?v={video_id}"
    print("=" * 70)
    print(f"[*] Ingestão e Processamento de Vídeo: {url}")
    print(f"[*] ID: {video_id}")
    print("=" * 70)
    
    # 1. Metadados e Comentários (verificar cache local primeiro)
    comments_file = os.path.join(DADOS_DIR, f"comments_{video_id}.json")
    alt_comments_file = os.path.join(DADOS_DIR, "comments", f"comentarios_{video_id}.json")
    meta_file = os.path.join(DADOS_DIR, "meta", f"{video_id}.json")
    
    info = {}
    comments = []
    
    # Se já existir cache de metadados local, carregar
    if os.path.exists(meta_file):
        try:
            with open(meta_file, "r", encoding="utf-8") as f:
                info = json.load(f)
        except Exception:
            pass

    # Se já existirem comentários salvos localmente
    target_cfile = comments_file if os.path.exists(comments_file) else (alt_comments_file if os.path.exists(alt_comments_file) else None)
    if target_cfile:
        try:
            with open(target_cfile, "r", encoding="utf-8") as f:
                comments = json.load(f)
            print(f"[+] Carregados {len(comments)} comentários existentes do cache local ({target_cfile}).")
        except Exception as e:
            print(f"[!] Erro ao ler comentários locais: {e}")
            
    if not comments:
        ydl_opts = {
            'getcomments': True,
            'skip_download': True,
            'quiet': True
        }
        print("[*] Baixando metadados e comentários com yt-dlp...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            try:
                info = ydl.extract_info(url, download=False)
                comments = info.get("comments", []) or []
            except Exception as e:
                print(f"[!] Aviso ao extrair comentários com yt-dlp: {e}")
                
    title = info.get("title", "Sem Título")
    uploader = info.get("uploader", "Desconhecido")
    view_count = info.get("view_count", 0) or 0
    like_count = info.get("like_count", 0) or 0
    
    print(f"[+] Título: {title}")
    print(f"[+] Canal: {uploader}")
    print(f"[+] Visualizações: {view_count:,} | Likes: {like_count:,} | Comentários analisados: {len(comments)}")
    
    if comments and not os.path.exists(comments_file):
        with open(comments_file, "w", encoding="utf-8") as f:
            json.dump(comments, f, ensure_ascii=False, indent=2)
        print(f"[+] Comentários salvos em: {comments_file}")
    
    # 2. Transcrição Híbrida (Legendas Oficiais ou Whisper AI)
    transcript_file = os.path.join(DADOS_DIR, f"transcript_{video_id}.txt")
    alt_transcript_file = os.path.join(DADOS_DIR, "transcripts", f"{video_id}.txt")
    transcript_text = ""
    
    if os.path.exists(transcript_file):
        with open(transcript_file, "r", encoding="utf-8", errors="ignore") as f:
            transcript_text = f.read()
        print(f"[+] Transcrição carregada do cache local ({len(transcript_text)} caracteres).")
    elif os.path.exists(alt_transcript_file):
        with open(alt_transcript_file, "r", encoding="utf-8", errors="ignore") as f:
            transcript_text = f.read()
        print(f"[+] Transcrição carregada de transcripts/ ({len(transcript_text)} caracteres).")
    else:
        print("[*] Verificando legendas oficiais/automáticas...")
    try:
        api = YouTubeTranscriptApi()
        transcripts = api.fetch(video_id, languages=['pt', 'pt-BR', 'en'])
        transcript_text = " ".join([t.text for t in transcripts])
        with open(transcript_file, "w", encoding="utf-8") as f:
            f.write(transcript_text)
        print(f"[+] Transcrição oficial obtida instantaneamente ({len(transcript_text)} caracteres)!")
    except Exception as e:
        print(f"[*] Legendas diretas não encontradas ({e}). Recorrendo ao motor Whisper AI...")
        try:
            from faster_whisper import WhisperModel
            print("[*] Baixando áudio temporário para Whisper...")
            audio_temp = os.path.join(DADOS_DIR, f"temp_{video_id}.m4a")
            ydl_audio_opts = {
                'format': 'm4a/bestaudio/best',
                'outtmpl': audio_temp,
                'quiet': True
            }
            with yt_dlp.YoutubeDL(ydl_audio_opts) as ydl_audio:
                ydl_audio.download([url])
            
            print("[*] Transcrevendo áudio via Whisper AI (tiny / CPU)...")
            model = WhisperModel("tiny", device="cpu", compute_type="int8")
            segments, _ = model.transcribe(audio_temp, language="pt")
            transcript_text = " ".join([seg.text.strip() for seg in segments])
            with open(transcript_file, "w", encoding="utf-8") as f:
                f.write(transcript_text)
            print(f"[+] Transcrição Whisper concluída ({len(transcript_text)} caracteres)!")
            if os.path.exists(audio_temp):
                os.remove(audio_temp)
        except Exception as err_w:
            print(f"[!] Falha na transcrição Whisper: {err_w}")
            
    # 3. Top Comentários
    top_liked = sorted(comments, key=lambda x: x.get('like_count', 0) or 0, reverse=True)[:5]
    if top_liked:
        print("\n" + "=" * 65)
        print("🔥 TOP COMENTÁRIOS DA AUDIÊNCIA:")
        print("=" * 65)
        for i, c in enumerate(top_liked, 1):
            likes = c.get('like_count', 0)
            author = c.get('author', 'Anônimo')
            txt = (c.get('text') or '').replace('\n', ' ')[:140]
            print(f"[{i}] ({likes} 👍) {author}: {txt}...")

    # 4. Auditoria Forense Avançada em 7 Camadas (Motor V2)
    if comments and len(comments) >= 10:
        print("\n" + "=" * 65)
        print("🔬 EXECUTANDO PROTOCOLO FORENSE EM 7 CAMADAS (MOTOR V2):")
        print("=" * 65)
        try:
            import scripts.motor_forense_v2 as motor
            motor.executar_motor(video_id=video_id, comments_path=target_cfile, salvar_relatorio=True)
        except Exception as e_forense:
            print(f"[!] Aviso ao executar motor forense V2: {e_forense}")
            
    print(f"\n[+] Concluído com sucesso para ID {video_id}!")
    return {
        "id": video_id,
        "title": title,
        "uploader": uploader,
        "views": view_count,
        "likes": like_count,
        "comments_count": len(comments),
        "transcript_len": len(transcript_text)
    }

def cmd_forense(url_ou_id):
    video_id = extrair_video_id(url_ou_id)
    print("=" * 70)
    print(f"🔬 EXECUÇÃO DIRETA DO PROTOCOLO FORENSE EM 7 CAMADAS: {video_id}")
    print("=" * 70)
    import scripts.motor_forense_v2 as motor
    motor.executar_motor(video_id=video_id, salvar_relatorio=True)

def cmd_forense_batch(min_comentarios=100, limite=20, forcar=False):
    import scripts.motor_forense_v2 as motor
    motor.executar_batch(min_comentarios=min_comentarios, max_videos=limite, salvar_relatorio=True, forcar=forcar)

def cmd_auditar_geral():
    import scripts.auditar_sistema_completo as auditor
    auditor.auditar()

def cmd_auditar_midia():
    print("[*] Executando auditoria completa de canais e sentimento dos comentários...")
    script_path = os.path.join(BASE_DIR, "scratch", "analisar_comentarios_canais.py")
    if os.path.exists(script_path):
        import subprocess
        subprocess.run([sys.executable, script_path], cwd=BASE_DIR)
    else:
        print("[!] Script de auditoria não encontrado.")

def main():
    parser = argparse.ArgumentParser(description="🏛️ Observatório do Cenário Político Brasileiro 2026")
    parser.add_argument("--status", action="store_true", help="Exibe o raio-X completo da base de dados e relatórios")
    parser.add_argument("--buscar", action="store_true", help="Executa varredura ampla de novos vídeos eleitorais")
    parser.add_argument("--analisar", type=str, help="Ingere comentários e transcreve vídeo (URL ou ID)")
    parser.add_argument("--forense", type=str, help="Executa o Protocolo Forense em 7 Camadas para um vídeo")
    parser.add_argument("--forense-batch", action="store_true", help="Executa Protocolo Forense em lote nas bases do acervo")
    parser.add_argument("--auditar-geral", action="store_true", help="Audita todo o acervo e gera dossiê de conformidade")
    parser.add_argument("--auditar-midia", action="store_true", help="Recalcula métricas de credibilidade dos veículos")
    parser.add_argument("--min", type=int, default=100, help="Mínimo de comentários no modo batch (padrão: 100)")
    parser.add_argument("--limite", type=int, default=20, help="Limite de vídeos no modo batch (padrão: 20)")
    parser.add_argument("--forcar", action="store_true", help="Força reprocessamento de vídeos já auditados")
    
    args = parser.parse_args()
    
    if args.status:
        cmd_status()
    elif args.buscar:
        cmd_buscar()
    elif args.analisar:
        cmd_analisar(args.analisar)
    elif args.forense:
        cmd_forense(args.forense)
    elif args.forense_batch:
        cmd_forense_batch(min_comentarios=args.min, limite=args.limite, forcar=args.forcar)
    elif args.auditar_geral:
        cmd_auditar_geral()
    elif args.auditar_midia:
        cmd_auditar_midia()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
