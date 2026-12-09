#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Aplica ao cadastro a errata produzida por `auditar_cadastro_polos.py`.

Regras (as mesmas da errata, sem liberdade criativa aqui):
  🟢 confirmado / 🔵 novo  → polo escrito a partir de POSE da própria conta;
  🟣 bivalência           → "Neutro / Misto";
  🟡 🟠 🟤 ⚫ 🔴           → polaridade SUSPENSA (nunca invertida);
  🟢 sem polo nomeado     → ficha intocada.
Nada é apagado: `polo_original` / `categoria_original` guardam o rótulo anterior,
e cada ficha recebe o bloco `errata` com a evidência que motivou a mudança.
Dry-run por padrão — escrever exige `--aplicar`.

Uso:
    python scripts/aplicar_errata_polos.py            # relatório do que mudaria
    python scripts/aplicar_errata_polos.py --aplicar  # backup + cadastro + changelog
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from collections import Counter
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE_DIR, "dados")
CADASTRO = os.path.join(DADOS, "base_contas_inorganicas_bots.json")
ERRATA = os.path.join(DADOS, "errata_polos.json")
CHANGELOG = os.path.join(DADOS, "errata_polos_changelog.json")

POLO_NO_LABEL = re.compile(r"pró-mbl|anti-mbl|gabinete miss|pró-nando|missão 14", re.I)
SEM_POLO = "Perfil com Padrão Inorgânico Suspeito"
SUSPENSO = "Sem polo demonstrado (errata 2026-10-04)"


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def carregar():
    cadastro = json.load(open(CADASTRO, encoding="utf-8"))
    errata = json.load(open(ERRATA, encoding="utf-8"))
    por_id = {l["author_id"]: l for l in errata if l.get("author_id")}
    por_handle = {l["author"].lower(): l for l in errata if l.get("author")}
    return cadastro, errata, por_id, por_handle


def acao(linha: dict) -> tuple:
    """(polo novo, categoria novo, status) para uma linha da errata; None = não tocar.

    Os dois campos são polarizados por conta própria: `categoria` pode ser um rótulo de
    automação ("Militante Cyborg…") enquanto `polo` é o que declara o lado — descer um não
    é motivo para reescrever o outro."""
    v = linha["veredito"]
    if v.startswith("🟢 sem polo"):
        return None
    polo_at = linha["polo_atual"] or ""
    cat_at = linha["categoria_atual"] or ""
    polo_nomeado = bool(POLO_NO_LABEL.search(polo_at))
    cat_nomeada = bool(POLO_NO_LABEL.search(cat_at))
    if v.startswith("🟢 polo confirmado"):
        return "mantido", "mantido", "confirmado — rótulo mantém"
    if v.startswith("🔵"):
        return linha["polo_proposto"], "mantido", "polo nomeado por POSE"
    if v.startswith("🟣"):
        return "Neutro / Misto", (SEM_POLO if cat_nomeada else "mantido"), "bivalência — sem lado"
    motivo = ("POLO CONTESTADO — exige leitura humana" if v.startswith("🔴")
              else "polaridade suspensa (POSE insuficiente)")
    return (SUSPENSO if (polo_nomeado or cat_nomeada) else "mantido",
            SEM_POLO if cat_nomeada else "mantido", motivo)


def montar_planilha(cadastro, por_id, por_handle):
    plano, sem_match, repetidas = [], [], Counter()
    for p in cadastro["perfis"]:
        l = por_id.get(p.get("author_id")) or por_handle.get((p.get("author") or "").lower())
        if not l:
            if p.get("polo") or p.get("categoria"):
                sem_match.append(p.get("author"))
            continue
        a = acao(l)
        if not a:
            continue
        polo, categoria, motivo = a
        repetidas[p.get("author_id")] += 1
        plano.append((p, l, polo, categoria, motivo))
    return plano, sem_match, repetidas


def aplicar(cadastro, plano, args):
    tocadas = Counter()
    mudancas = []
    for p, l, polo, categoria, motivo in plano:
        old_polo, old_cat = p.get("polo"), p.get("categoria")
        tocadas[l["veredito"].split(" ")[0]] += 1
        if polo != "mantido" and old_polo != polo:
            p.setdefault("polo_original", old_polo)
            p["polo"] = polo
        if categoria != "mantido" and old_cat != categoria:
            p.setdefault("categoria_original", old_cat)
            p["categoria"] = categoria
        p["errata"] = {
            "data": "2026-10-04",
            "veredito": l["veredito"],
            "motivo": motivo,
            "pose_pro": l["pose_pro_ef"],
            "pose_anti": l["pose_anti_ef"],
            "poses_distintas": l["marcas_distintas"],
            "msgs_no_acervo": l["msgs_no_acervo"],
            "videos_no_acervo": l["videos_no_acervo"],
            "videos_count_declarado": l["videos_count_declarado"],
            "fonte": "scripts/auditar_cadastro_polos.py",
        }
        if old_polo != p.get("polo") or old_cat != p.get("categoria"):
            mudancas.append({"author": p.get("author"), "author_id": p.get("author_id"),
                             "veredito": l["veredito"], "motivo": motivo,
                             "polo": [old_polo, p.get("polo")],
                             "categoria": [old_cat, p.get("categoria")]})
    return tocadas, mudancas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--aplicar", action="store_true", help="escreve no cadastro (default: dry-run)")
    args = ap.parse_args()

    cadastro, errata, por_id, por_handle = carregar()
    plano, sem_match, repetidas = montar_planilha(cadastro, por_id, por_handle)
    antes = sha256(CADASTRO)

    print(f"cadastro: {len(cadastro['perfis'])} fichas · errata: {len(errata)} linhas")
    print(f"plano de reescrita: {len(plano)} fichas · fichas com rótulo fora da errata: {len(sem_match)}")
    print(f"author_id duplicado atingido mais de uma vez: {sum(1 for v in repetidas.values() if v > 1)}")
    projeccao = Counter()
    for p, l, polo, categoria, motivo in plano:
        projeccao[motivo] += 1
    for m, q in projeccao.most_common():
        print(f"  {q:5d}  {m}")
    if not args.aplicar:
        print("\ndry-run — nada escrito. Use --aplicar.")
        return 0

    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    bak = f"{CADASTRO}.bak-errata-{ts}"
    shutil.copy2(CADASTRO, bak)

    tocadas, mudancas = aplicar(cadastro, plano, args)
    md = cadastro.setdefault("metadata", {})
    md["errata_polos"] = {
        "data": "2026-10-04",
        "script": "scripts/aplicar_errata_polos.py",
        "base_sha256": antes,
        "fichas_tocadas": len(plano),
        "rotulos_reescritos": len(mudancas),
        "por_veredito": dict(tocadas),
        "criterio": ("polo nomeado só por POSE da conta (≥2 mensagens, ≥2 expressões distintas); "
                     "polaridade suspensa onde não há POSE; nenhuma inversão automática"),
    }
    md["ultima_atualizacao"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    json.dump(cadastro, open(CADASTRO, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump({"antes_sha256": antes, "depois_sha256": sha256(CADASTRO), "backup": os.path.basename(bak),
               "total_rotulos_reescritos": len(mudancas), "mudancas": mudancas},
              open(CHANGELOG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\nbackup: {os.path.basename(bak)}")
    print(f"reescrito: {len(mudancas)} rótulos em {len(plano)} fichas · changelog: {os.path.basename(CHANGELOG)}")
    print(f"sha256 antes {antes[:16]}… depois {sha256(CADASTRO)[:16]}…")
    return 0


if __name__ == "__main__":
    sys.exit(main())
