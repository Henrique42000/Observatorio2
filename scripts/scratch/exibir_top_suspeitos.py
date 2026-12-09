#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exibe os perfis mais suspeitos da base com seus comentarios auditados."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")

db = json.load(open("dados/base_contas_inorganicas_bots.json", "r", encoding="utf-8"))
perfis = db["perfis"]

# Ordena por score descrescente, filtra descartados
top = []
for p in sorted(perfis, key=lambda x: x.get("score", x.get("imc", 0)), reverse=True):
    score = p.get("score", p.get("imc", 0))
    nivel = p.get("nivel_certeza", p.get("status_certeza", ""))
    if "DESCARTADO" in nivel or "Org\u00e2nico" in nivel:
        continue
    if score < 50:
        break
    top.append(p)

LINHA = "=" * 72
SEP   = "-" * 72

print(LINHA)
print(f"  PERFIS MAIS SUSPEITOS DA BASE — TOP {len(top)} (score >= 50, nao descartados)")
print(LINHA)
print()

for i, p in enumerate(top, 1):
    score    = p.get("score", p.get("imc", 0))
    imc      = p.get("imc", "-")
    autor    = p["author"]
    aid      = p.get("author_id", "N/A")[:22]
    cat      = p.get("categoria", p.get("categoria_adequada", "-"))
    polo     = p.get("polo", "N/A")
    nivel    = p.get("nivel_certeza", p.get("status_certeza", "-"))
    canais   = p.get("videos_count", "?")
    msgs     = p.get("comment_count", "?")
    conf     = p.get("confianca_certeza", "?")
    joined   = p.get("joined_date", "")
    subs     = p.get("subscribers", "")
    sample   = p.get("sample_comment", "")

    print(LINHA)
    print(f"  #{i:>2} | SCORE={score:.0f}  IMC={str(imc):>6}  | {autor}")
    print(SEP)
    print(f"  ID          : {aid}")
    print(f"  Categoria   : {cat}")
    print(f"  Polo        : {polo}")
    print(f"  Certeza     : {nivel}")
    print(f"  Confianca   : {conf}%")
    print(f"  Canais      : {canais}  |  Mensagens: {msgs}")
    if joined: print(f"  Criacao     : {joined}")
    if subs:   print(f"  Inscritos   : {subs}")

    # IMC breakdown
    bd = p.get("imc_breakdown")
    if bd:
        print(f"  IMC V3 DIMS : D1={bd.get('D1_narrativa',0):.0f} D2={bd.get('D2_cross_deploy',0):.0f} "
              f"D3={bd.get('D3_scripts',0):.0f} D4={bd.get('D4_intensidade',0):.0f} "
              f"D5={bd.get('D5_handle',0):.0f} D6={bd.get('D6_entropia_baixa',0):.0f} "
              f"| H={bd.get('entropia_media',0):.3f} "
              f"TP-MBL={bd.get('tp_mbl',0)} TP-Anti={bd.get('tp_anti',0)} Bot={bd.get('tp_bot',0)}")

    # Evidencias
    evids = p.get("evidencias_inorganicas", [])
    if evids:
        print("  EVIDENCIAS  :")
        for e in evids[:4]:
            print(f"    * {e}")

    # Comentarios auditados
    comms = p.get("comentarios_auditados", [])
    if comms:
        print("  COMENTARIOS AUDITADOS:")
        for c in comms[:4]:
            canal  = c.get("canal", c.get("video_id", "N/A"))[:25]
            texto  = c.get("texto", c.get("text", ""))[:130]
            likes  = c.get("curtidas", c.get("likes", 0))
            motivo = c.get("motivo_suspeicao", "")[:80]
            print(f"    [{canal}]")
            print(f"    >> {texto!r}")
            print(f"       {likes} likes | {motivo}")
    elif sample:
        print(f"  AMOSTRA     : {sample[:130]!r}")

    print()

print(LINHA)
print(f"  Total exibido: {len(top)} perfis | Base total: {len(perfis)} perfis")
print(LINHA)
