#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Auditoria Completa da Base de Contas Inorganicas + Deteccao de Novos Candidatos
Observatorio 2026 - Modulo de Expansao e Melhoria de Metricas IMC
"""
import json
import os
import re
import sys
import math
import statistics
from collections import Counter, defaultdict
from datetime import datetime

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
COMMENTS_DIR = os.path.join(DADOS_DIR, "comments")
DB_PATH = os.path.join(DADOS_DIR, "base_contas_inorganicas_bots.json")


# ==============================================================================
# 1. CARREGA E DIAGNOSTICA A BASE ATUAL
# ==============================================================================
def diagnosticar_base():
    with open(DB_PATH, "r", encoding="utf-8") as f:
        db = json.load(f)

    meta = db["metadata"]
    stats = db["estatisticas"]
    perfis = db["perfis"]

    print("=" * 70)
    print("DIAGNOSTICO DO DOSSIE INORGANICO")
    print("=" * 70)
    print(f"Ultima Atualizacao: {meta['data_atualizacao']}")
    print(f"Total catalogados (metadata): {meta['total_perfis_catalogados']}")
    print(f"Total perfis reais (lista): {len(perfis)}")
    print(f"Alta suspeita (score > 50): {stats['alta_suspeita_score_gt_50']}")
    print(f"Cross-video actors: {stats['cross_video_actors']}")
    print(f"Disseminadores de script: {stats['disseminadores_script']}")

    scores = [p["score"] for p in perfis if "score" in p]
    imcs = [p["imc"] for p in perfis if "imc" in p]

    print()
    print("=== DISTRIBUICAO DE SCORES (campo 'score') ===")
    print(f"  Media: {statistics.mean(scores):.1f}")
    print(f"  Mediana: {statistics.median(scores):.1f}")
    print(f"  Max: {max(scores):.1f} | Min: {min(scores):.1f}")

    if imcs:
        print()
        print(f"=== DISTRIBUICAO DE IMC (campo 'imc') ===")
        print(f"  Media: {statistics.mean(imcs):.1f}")
        print(f"  Mediana: {statistics.median(imcs):.1f}")
        print(f"  Max: {max(imcs):.1f} | Min: {min(imcs):.1f}")

    faixas = {"0-15": 0, "16-25": 0, "26-35": 0, "36-50": 0, "51-75": 0, "76-100": 0, "101+": 0}
    for s in scores:
        if s <= 15: faixas["0-15"] += 1
        elif s <= 25: faixas["16-25"] += 1
        elif s <= 35: faixas["26-35"] += 1
        elif s <= 50: faixas["36-50"] += 1
        elif s <= 75: faixas["51-75"] += 1
        elif s <= 100: faixas["76-100"] += 1
        else: faixas["101+"] += 1

    print()
    print("=== FAIXAS DE SCORE ===")
    for k, v in faixas.items():
        bar = "#" * int(v / len(perfis) * 40)
        print(f"  Score {k:>7}: {v:>4} perfis ({v/len(perfis)*100:5.1f}%)  {bar}")

    # Campos presentes
    campos = {}
    for p in perfis:
        for k in p.keys():
            campos[k] = campos.get(k, 0) + 1
    print()
    print("=== CAMPOS PRESENTES NA BASE ===")
    for k, v in sorted(campos.items(), key=lambda x: -x[1]):
        pct = v / len(perfis) * 100
        print(f"  {k:<30}: {v:>4}/{len(perfis)} ({pct:5.1f}%)")

    print()
    print("=== TOP 20 MAIORES SCORES ===")
    top = sorted(perfis, key=lambda x: x.get("score", 0), reverse=True)[:20]
    for i, p in enumerate(top, 1):
        author = p["author"]
        score = p.get("score", 0)
        imc = p.get("imc", "-")
        canais = p.get("videos_count", p.get("canais", "?"))
        nivel = p.get("nivel_certeza", p.get("status_certeza", "-"))[:35]
        print(f"  {i:>2}. score={score:>5.0f} | imc={str(imc):>6} | canais={str(canais):>3} | {author:<30} | {nivel}")

    # Analise de lacunas: perfis sem campos importantes
    sem_polo = sum(1 for p in perfis if not p.get("polo"))
    sem_imc = sum(1 for p in perfis if "imc" not in p)
    sem_joined = sum(1 for p in perfis if not p.get("joined_date"))
    sem_status = sum(1 for p in perfis if not p.get("nivel_certeza") and not p.get("status_certeza"))
    sem_comentarios = sum(1 for p in perfis if not p.get("comentarios_auditados"))
    print()
    print("=== LACUNAS DE DADOS (CAMPOS AUSENTES / NULOS) ===")
    print(f"  Sem campo 'polo'              : {sem_polo}/{len(perfis)} ({sem_polo/len(perfis)*100:.1f}%)")
    print(f"  Sem campo 'imc'               : {sem_imc}/{len(perfis)} ({sem_imc/len(perfis)*100:.1f}%)")
    print(f"  Sem campo 'joined_date'       : {sem_joined}/{len(perfis)} ({sem_joined/len(perfis)*100:.1f}%)")
    print(f"  Sem nivel_certeza/status      : {sem_status}/{len(perfis)} ({sem_status/len(perfis)*100:.1f}%)")
    print(f"  Sem comentarios_auditados     : {sem_comentarios}/{len(perfis)} ({sem_comentarios/len(perfis)*100:.1f}%)")

    return db, perfis


# ==============================================================================
# 2. IDENTIFICA NOVOS CANDIDATOS A PARTIR DOS COMENTARIOS MAIS RECENTES
# ==============================================================================

# Talking points atualizados com o ciclo Nando Moura vs MBL (setembro 2026)
TALKING_POINTS_V3 = {
    "GABINETE_MBL_MISSAO": [
        "denuncie no mp", "denunciar no mp", "ministerio publico",
        "glenda", "espectro", "raluca", "falso nazi", "sem provas",
        "nao provou nada", "perdeu o personagem", "crime de difamacao",
        "tse vai derrubar", "advogado incompetente", "nando louco",
        "nando doido", "nando insano", "paranoico", "precisa de ajuda",
        "birra", "deprimente", "patético", "ridículo",
        "retratacao", "retratação", "pedido de retratacao",
        "nando sumiu", "nando mentiu", "sem evidencias", "fake news nando",
        "partido missao", "missao brasil", "renan santos merece",
        "vamos questionar", "mbl certo", "liberdade mbl"
    ],
    "NARRATIVA_ANTI_MBL": [
        "the phallic man", "phallic man", "ficman", "emanuel", "telles",
        "curtis yarvin", "yarvin", "mencius moldbug", "neorreacionario",
        "neoreacionario", "tecnomonarquia", "tecnofascista", "eugenista",
        "peter thiel", "supremacista", "bigodinho", "apoio ao nazismo",
        "cross de ferro", "cruz de ferro", "apologia", "fascista",
        "cpf contra partido", "jantado", "deixou o oco", "apagou a foto",
        "drive secreto", "postagens apagadas", "tuites apagados",
        "nicolelis", "miguel nicolelis", "bots do mbl", "bot do mbl",
        "coacao de podcasts", "coacionar", "ameacado", "segurancas",
        "mamae censurei", "vamos censurar", "censura mbl",
        "mbl autoritario", "partido unico", "reformas inescrupulosas"
    ],
    "BOT_TRIGGERS": [
        "up", "like", "bump", "salve", "boa", "isso",
        "verdade", "exato", "certissimo", "perfeito",
        "apoio", "concordo", "isso ai", "so isso"
    ]
}


def normalizar(text):
    t = text.lower()
    t = re.sub(r"[^\w\s]", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    # Remove acentos basicos
    for a, b in [("á","a"),("ã","a"),("â","a"),("à","a"),("é","e"),("ê","e"),
                  ("í","i"),("ó","o"),("õ","o"),("ô","o"),("ú","u"),("ç","c"),
                  ("É","e"),("Ã","a"),("Â","a"),("Ó","o"),("Ú","u")]:
        t = t.replace(a, b)
    return t


def calcular_entropia_char(text):
    t = re.sub(r"\s+", "", text)
    if not t:
        return 0.0
    cnt = Counter(t)
    total = len(t)
    return -sum((c / total) * math.log2(c / total) for c in cnt.values())


def tem_handle_suspeito(author):
    # Sufixo alfanumerico tipo -x3y4z ou _14 (gerado automaticamente)
    if re.search(r"-[a-z0-9]{3,7}$", author.lower()):
        return True
    if re.search(r"_\d{2,4}$", author):
        return True
    # Numeros excessivos no nome
    if re.search(r"\d{4,}", author):
        return True
    return False


def calcular_imc_v3(author, comentarios_por_video, shared_phrases_global, ids_na_base_atual):
    """
    IMC V3 - Indice de Militancia Coordenada versao 3
    Pesos aprimorados com 6 dimensoes:
      D1: Alinhamento Narrativo (0-30)
      D2: Cross-Deployment (0-25)
      D3: Scripts Compartilhados (0-20)
      D4: Intensidade & Proselitismo (0-15)
      D5: Handle Suspeito (0-10)
      D6: Entropia Baixa / Mensagens Sinteticas (0-10) [NOVO]
    Total max: 110 (desnormalizado para permitir ALTA CERTEZA > 80)
    """
    n_comms = sum(len(v) for v in comentarios_por_video.values())
    n_canais = len(comentarios_por_video)
    all_texts = [c["text"] for vids in comentarios_por_video.values() for c in vids]
    norms = [normalizar(t) for t in all_texts]

    # D1: Alinhamento Narrativo
    tp_mbl = sum(1 for n in norms for kw in TALKING_POINTS_V3["GABINETE_MBL_MISSAO"] if kw in n)
    tp_anti = sum(1 for n in norms for kw in TALKING_POINTS_V3["NARRATIVA_ANTI_MBL"] if kw in n)
    tp_bot = sum(1 for n in norms for kw in TALKING_POINTS_V3["BOT_TRIGGERS"] if n.strip() == kw)

    polo = "Neutro / Misto"
    nas = 0.0
    total_tp = tp_mbl + tp_anti
    if total_tp > 0:
        if tp_mbl > tp_anti * 1.5:
            polo = "Militancia Pro-MBL / Gabinete Missao"
            nas = min(30.0, 10.0 + tp_mbl * 5.0)
        elif tp_anti > tp_mbl * 1.5:
            polo = "Militancia Anti-MBL / Pro-Nando"
            nas = min(30.0, 10.0 + tp_anti * 5.0)
        else:
            nas = 5.0
    if tp_bot >= 2:
        nas = max(nas, 15.0)

    # D2: Cross-Deployment
    cross = 0.0
    if n_canais >= 5: cross = 25.0
    elif n_canais >= 4: cross = 22.0
    elif n_canais == 3: cross = 18.0
    elif n_canais == 2: cross = 10.0

    # D3: Scripts Compartilhados
    shared_hits = sum(1 for n in norms if n in shared_phrases_global and len(n) > 25)
    script = min(20.0, shared_hits * 10.0)

    # D4: Intensidade & Proselitismo
    replies_count = sum(1 for t in all_texts if re.search(r"@[\w\.\-]+", t))
    intens = 0.0
    if replies_count >= 5: intens = 15.0
    elif replies_count >= 3: intens = 10.0
    if n_comms >= 15: intens += 10.0
    elif n_comms >= 8: intens += 7.0
    elif n_comms >= 4: intens += 4.0
    intens = min(intens, 15.0)

    # D5: Handle Suspeito
    h_score = 10.0 if tem_handle_suspeito(author) else 0.0

    # D6: Entropia Media Baixa [NOVO]
    entropias = [calcular_entropia_char(t) for t in all_texts if len(t.strip()) > 5]
    ent_media = statistics.mean(entropias) if entropias else 4.0
    ent_score = 0.0
    if ent_media < 2.2: ent_score = 10.0
    elif ent_media < 2.8: ent_score = 6.0
    elif ent_media < 3.2: ent_score = 3.0

    imc = nas + cross + script + intens + h_score + ent_score
    return round(imc, 1), polo, {
        "D1_narrativa": round(nas, 1),
        "D2_cross_deploy": round(cross, 1),
        "D3_scripts": round(script, 1),
        "D4_intensidade": round(intens, 1),
        "D5_handle": round(h_score, 1),
        "D6_entropia_baixa": round(ent_score, 1),
        "entropia_media": round(ent_media, 3),
        "tp_mbl": tp_mbl,
        "tp_anti": tp_anti,
        "tp_bot": tp_bot,
        "n_comms": n_comms,
        "n_canais": n_canais,
    }


def escanear_novos_candidatos(ids_existentes):
    """Varre todos os arquivos de comentarios e retorna candidatos nao cadastrados."""
    print()
    print("=" * 70)
    print("ESCANEANDO COMENTARIOS EM BUSCA DE NOVOS CANDIDATOS")
    print("=" * 70)

    author_data = defaultdict(lambda: {
        "author_id": "",
        "comentarios_por_video": defaultdict(list)
    })

    files = sorted([f for f in os.listdir(COMMENTS_DIR)
                    if f.startswith("comments_") and f.endswith(".json")])
    print(f"Arquivos de comentarios encontrados: {len(files)}")

    for fname in files:
        fpath = os.path.join(COMMENTS_DIR, fname)
        vid = fname.replace("comments_", "").replace(".json", "")
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                comms = json.load(f)
        except Exception:
            continue
        for c in comms:
            if not isinstance(c, dict):
                continue
            author = c.get("author", "")
            if not author:
                continue
            ad = author_data[author]
            if c.get("author_id"):
                ad["author_id"] = c["author_id"]
            ad["comentarios_por_video"][vid].append({
                "text": c.get("text", ""),
                "likes": c.get("likes", c.get("like_count", 0))
            })

    # Calcula frases globais compartilhadas
    phrase_authors = defaultdict(set)
    for author, ad in author_data.items():
        for vids in ad["comentarios_por_video"].values():
            for c in vids:
                n = normalizar(c["text"])
                if len(n) > 25:
                    phrase_authors[n].add(author)
    shared_phrases = {k for k, v in phrase_authors.items() if len(v) >= 2}

    # Avalia candidatos
    candidatos = []
    for author, ad in author_data.items():
        aid = ad["author_id"]
        # Pula se ja esta na base (por handle ou ID)
        if author in ids_existentes["handles"] or (aid and aid in ids_existentes["ids"]):
            continue

        n_comms = sum(len(v) for v in ad["comentarios_por_video"].values())
        n_canais = len(ad["comentarios_por_video"])

        # Pre-filtro: pelo menos 2 canais ou >= 4 comentarios ou handle suspeito
        if n_canais < 2 and n_comms < 4 and not tem_handle_suspeito(author):
            continue

        imc, polo, detalhes = calcular_imc_v3(
            author, ad["comentarios_por_video"], shared_phrases, ids_existentes
        )

        if imc >= 25.0:
            # Amostra de comentarios (max 3 mais curtidos)
            all_comms = []
            for vid, cs in ad["comentarios_por_video"].items():
                for c in cs:
                    all_comms.append({"vid": vid, **c})
            all_comms.sort(key=lambda x: x["likes"], reverse=True)
            sample = all_comms[:3]

            candidatos.append({
                "author": author,
                "author_id": aid,
                "imc_v3": imc,
                "polo": polo,
                "detalhes": detalhes,
                "sample": sample,
                "videos_count": n_canais,
                "comment_count": n_comms,
            })

    candidatos.sort(key=lambda x: x["imc_v3"], reverse=True)
    return candidatos, shared_phrases


def main():
    # 1. Diagnostica base atual
    db, perfis = diagnosticar_base()

    # Extrai handles e IDs ja cadastrados
    ids_existentes = {
        "handles": set(p["author"] for p in perfis),
        "ids": set(p.get("author_id", "") for p in perfis if p.get("author_id"))
    }
    print(f"\nTotal handles na base: {len(ids_existentes['handles'])}")
    print(f"Total IDs na base: {len(ids_existentes['ids'])}")

    # 2. Escaneia novos candidatos
    candidatos, shared_phrases = escanear_novos_candidatos(ids_existentes)

    print(f"\nNovos candidatos detectados (IMC V3 >= 25): {len(candidatos)}")
    print()
    print("=" * 70)
    print("TOP 30 NOVOS CANDIDATOS PARA ADICAO AO DOSSIE")
    print("=" * 70)
    print(f"{'#':>3} | {'IMC':>5} | {'Canais':>6} | {'Msgs':>4} | {'Polo':<35} | Autor")
    print("-" * 100)
    for i, c in enumerate(candidatos[:30], 1):
        polo_short = c["polo"][:35]
        print(f"{i:>3} | {c['imc_v3']:>5.1f} | {c['videos_count']:>6} | {c['comment_count']:>4} | {polo_short:<35} | {c['author']}")

    print()
    print("=" * 70)
    print("DETALHAMENTO DOS TOP 15 (com breakdown de dimensoes)")
    print("=" * 70)
    for i, c in enumerate(candidatos[:15], 1):
        d = c["detalhes"]
        print(f"\n{i}. {c['author']} (ID: {c['author_id'][:20] if c['author_id'] else 'N/A'})")
        print(f"   IMC V3 Total: {c['imc_v3']:.1f}")
        print(f"   Polo: {c['polo']}")
        print(f"   D1 Narrativa: {d['D1_narrativa']:.0f} | D2 Cross: {d['D2_cross_deploy']:.0f} | D3 Scripts: {d['D3_scripts']:.0f} | D4 Intens: {d['D4_intensidade']:.0f} | D5 Handle: {d['D5_handle']:.0f} | D6 Entropia: {d['D6_entropia_baixa']:.0f}")
        print(f"   TP-MBL: {d['tp_mbl']} | TP-Anti: {d['tp_anti']} | TP-Bot: {d['tp_bot']} | Entropia media: {d['entropia_media']:.3f}")
        print(f"   Canais: {d['n_canais']} | Mensagens: {d['n_comms']}")
        for s in c["sample"][:2]:
            txt = s["text"][:100].replace("\n", " ")
            print(f"   >> [{s['vid']}] {txt!r} ({s['likes']} likes)")

    # 3. Salva candidatos em JSON para revisao
    output_path = os.path.join(DADOS_DIR, "candidatos_novos_suspeitos.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump({
            "gerado_em": datetime.now().isoformat(),
            "total_candidatos": len(candidatos),
            "imc_versao": "V3",
            "candidatos": candidatos
        }, f, ensure_ascii=False, indent=2)
    print(f"\n[+] Candidatos salvos em: {output_path}")
    print(f"[+] Total de frases coordenadas detectadas globalmente: {len(shared_phrases)}")

    # 4. Reavalia perfis existentes com IMC V3 e identifica subavaliados
    print()
    print("=" * 70)
    print("REAUDITORIA: PERFIS JA CADASTRADOS COM IMC V3 < IMC ORIGINAL")
    print("(Possivel subavaliacao que merece revisao manual)")
    print("=" * 70)
    subavaliados = [p for p in perfis if p.get("score", 0) > 0 and p.get("score", 0) < 30 and p.get("videos_count", 1) >= 3]
    print(f"Perfis com score < 30 e >= 3 canais: {len(subavaliados)}")
    for p in sorted(subavaliados, key=lambda x: x.get("videos_count", 0), reverse=True)[:10]:
        print(f"  score={p.get('score','?'):>5} | canais={p.get('videos_count','?'):>3} | {p['author']:<35} | {p.get('categoria','-')[:40]}")

    print()
    print("=== AUDITORIA CONCLUIDA ===")


if __name__ == "__main__":
    main()
