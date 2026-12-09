#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import json
import os

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

db_path = os.path.join(os.path.dirname(__file__), "..", "dados", "base_contas_inorganicas_bots.json")
with open(db_path, "r", encoding="utf-8") as f:
    data = json.load(f)

perfis = data["perfis"]

# Sort by (confianca_certeza, score)
sorted_p = sorted(perfis, key=lambda x: (x.get("confianca_certeza", 0), x.get("score", 0)), reverse=True)

print(f"Total perfis na base: {len(perfis)}")
print("=" * 80)

for idx, p in enumerate(sorted_p[:6], 1):
    author = p.get("author")
    author_id = p.get("author_id")
    score = p.get("score")
    conf = p.get("confianca_certeza", 0)
    nivel = p.get("nivel_certeza", "N/A")
    cat = p.get("categoria_adequada", p.get("categoria", "N/A"))
    created = p.get("joined_date", "N/A")
    subs = p.get("subscribers", "N/A")
    channels = p.get("channels", [])
    ev_inorg = p.get("evidencias_inorganicas", [])
    ev_hum = p.get("evidencias_humanidade", [])
    comms = p.get("comentarios_auditados", [])
    sample = p.get("sample_comment", "")

    print(f"#{idx:02d} | AUTOR: {author} (ID: {author_id})")
    print(f"     SCORE: {score} | CONFIANÇA: {conf}% | NÍVEL: {nivel}")
    print(f"     CATEGORIA: {cat}")
    print(f"     CRIAÇÃO: {created} | INSCRITOS: {subs} | CANAIS ATUADOS: {len(channels)}")
    if ev_inorg:
        print(f"     EVIDÊNCIAS INORGÂNICAS: {'; '.join(ev_inorg)}")
    if ev_hum:
        print(f"     ATENUANTES HUMANOS: {'; '.join(ev_hum)}")
    if comms:
        print("     COMENTÁRIOS AUDITADOS:")
        for c in comms:
            txt = c.get("texto", "").replace("\n", " ").strip()
            canal = c.get("canal", "Geral")
            likes = c.get("curtidas", 0)
            motivo = c.get("motivo_suspeicao", "")
            print(f"       • [{canal}] ({likes} likes): \"{txt}\"")
            if motivo:
                print(f"         [Motivo: {motivo}]")
    elif sample:
        print(f"     AMOSTRA ÚNICA: \"{sample}\"")
    print("-" * 80)
