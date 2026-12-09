#!/usr/bin/env python3
"""
scripts/atualizar_comentarios.py
================================
Script de atualização periódica de comentários.
Re-baixa comentários de vídeos com baixa cobertura (<100 comentários)
e atualiza os arquivos JSON locais.

Uso:
    python scripts/atualizar_comentarios.py
    python scripts/atualizar_comentarios.py --force-all   (força todos os vídeos)
    python scripts/atualizar_comentarios.py --min 50      (atualiza vídeos com <50 comments)

Agendar no Windows com Task Scheduler:
    schtasks /create /tn "AtualizarComments" /tr "python C:\path\scripts\atualizar_comentarios.py" /sc weekly /d MON /st 08:00
"""
import json, pathlib, subprocess, sys, argparse
from datetime import datetime

BASE = pathlib.Path(__file__).parent.parent
DADOS = BASE / "dados"
SCRIPTS_DIR = BASE / "scripts"
INGESTOR = SCRIPTS_DIR / "analisar_novo_video.py"

def get_comment_count(vid_id: str) -> int:
    f = DADOS / f"comments_{vid_id}.json"
    if not f.exists():
        return 0
    try:
        with open(f, encoding="utf-8") as fh:
            return len(json.load(fh))
    except Exception:
        return -1

def update_video(vid_id: str, verbose: bool = True) -> dict:
    url = f"https://www.youtube.com/watch?v={vid_id}"
    antes = get_comment_count(vid_id)
    
    if verbose:
        print(f"  [{vid_id}] Antes: {antes} comentários — baixando...")
    
    result = subprocess.run(
        ["python", str(INGESTOR), url],
        capture_output=True, text=True, timeout=120, encoding="utf-8", errors="replace",
        cwd=str(BASE)
    )
    
    depois = get_comment_count(vid_id)
    ganho = depois - antes
    
    if verbose:
        sinal = "+" if ganho > 0 else ""
        status = "✅" if ganho > 0 else ("⛔" if depois == 0 else "⚠️")
        print(f"  [{vid_id}] Depois: {depois} comentários ({sinal}{ganho}) {status}")
    
    return {"id": vid_id, "antes": antes, "depois": depois, "ganho": ganho, "erro": result.returncode != 0}

def main():
    parser = argparse.ArgumentParser(description="Atualiza comentários dos vídeos do projeto")
    parser.add_argument("--force-all", action="store_true", help="Forçar atualização de todos os vídeos")
    parser.add_argument("--min", type=int, default=100, help="Atualizar vídeos com menos que N comentários (padrão: 100)")
    args = parser.parse_args()

    # Carregar lista de vídeos com relatório produzido
    json_path = DADOS / "videos_descobertos.json"
    if not json_path.exists():
        print("ERRO: videos_descobertos.json não encontrado!")
        sys.exit(1)
    
    with open(json_path, encoding="utf-8") as f:
        videos = json.load(f)

    # Identificar todos os IDs com dados locais
    todos_ids = set()
    for f in DADOS.glob("comments_*.json"):
        todos_ids.add(f.stem.replace("comments_", ""))
    for f in DADOS.glob("transcript_*.txt"):
        todos_ids.add(f.stem.replace("transcript_", ""))

    if args.force_all:
        candidatos = list(todos_ids)
        print(f"🔄 Modo FORCE-ALL: atualizando todos os {len(candidatos)} vídeos...")
    else:
        candidatos = [vid_id for vid_id in todos_ids if get_comment_count(vid_id) < args.min]
        print(f"🔄 Atualizando vídeos com menos de {args.min} comentários: {len(candidatos)} encontrados")
    
    # Filtrar vídeos members-only conhecidos (não tentar re-baixar)
    members_only = {"HUdHilEgtec", "qdDmw1VyobA"}
    candidatos = [v for v in candidatos if v not in members_only]
    
    print(f"   (Excluídos members-only: {members_only})")
    print()

    resultados = []
    for vid_id in sorted(candidatos):
        try:
            r = update_video(vid_id)
            resultados.append(r)
        except subprocess.TimeoutExpired:
            print(f"  [{vid_id}] TIMEOUT (120s)")
            resultados.append({"id": vid_id, "antes": 0, "depois": 0, "ganho": 0, "erro": True})
        except Exception as e:
            print(f"  [{vid_id}] ERRO: {e}")
            resultados.append({"id": vid_id, "antes": 0, "depois": 0, "ganho": 0, "erro": True})

    print()
    print("=" * 60)
    total_ganho = sum(r["ganho"] for r in resultados)
    erros = sum(1 for r in resultados if r["erro"])
    print(f"✅ Concluído em {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   Vídeos processados: {len(resultados)}")
    print(f"   Comentários novos coletados: +{total_ganho}")
    print(f"   Erros: {erros}")

if __name__ == "__main__":
    main()
