import sqlite3
import json
import sys

# Ensure UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

db_path = r'dados/banco_perfis_audiencia.db'
conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row
c = conn.cursor()

print("\n=== RESUMO CANAIS (TOP 21) ===")
c.execute("SELECT * FROM canais_audiencia_resumo ORDER BY total_comentarios DESC;")
for r in c.fetchall():
    d = dict(r)
    print(f"{d['canal_nome']} | Vídeos: {d['total_videos_analisados']} | Msgs: {d['total_comentarios']} | Likes: {d['total_curtidas']} | Autores: {d['total_autores_unicos']} | Taxa Monocanal Fiel: {d['taxa_monocanal_fiel_pct']:.2f}% | Suspeitos Watchlist: {d['qtd_contas_watchlist_detectadas']}")

print("\n=== ARQUÉTIPOS EM perfis_autores ===")
c.execute("SELECT arqueotipo_comportamental, count(*), avg(total_comentarios), avg(taxa_fidelidade_pct), sum(na_watchlist) FROM perfis_autores GROUP BY arqueotipo_comportamental ORDER BY count(*) DESC;")
for r in c.fetchall():
    print(f"Arquétipo: {r[0]} | Qtd: {r[1]} | Média Comentários: {r[2]:.2f} | Fidelidade Média: {r[3]:.1f}% | Na Watchlist: {r[4]}")

print("\n=== TOP 25 INTERSECÇÕES DE AUDIÊNCIA (CROSS-CANAL) ===")
c.execute("SELECT canal_a, canal_b, autores_em_comum, pct_sobre_canal_a, pct_sobre_canal_b FROM interseccao_audiencia_canais ORDER BY autores_em_comum DESC LIMIT 25;")
for r in c.fetchall():
    print(f"{r['canal_a']} <---> {r['canal_b']}: {r['autores_em_comum']} autores em comum | {r['pct_sobre_canal_a']:.2f}% de A | {r['pct_sobre_canal_b']:.2f}% de B")

print("\n=== TOP 20 AUTORES MAIS ENGAJADOS / HIPERATIVOS ===")
c.execute("SELECT author_name, total_comentarios, total_canais_frequentados, canal_predominante, taxa_fidelidade_pct, arqueotipo_comportamental, na_watchlist, polo_politico FROM perfis_autores ORDER BY total_comentarios DESC LIMIT 20;")
for r in c.fetchall():
    print(f"{r['author_name']} | Comentários: {r['total_comentarios']} | Canais: {r['total_canais_frequentados']} | Predom: {r['canal_predominante']} ({r['taxa_fidelidade_pct']}%) | Arq: {r['arqueotipo_comportamental']} | Watchlist: {r['na_watchlist']} | Polo: {r['polo_politico']}")

print("\n=== DISTRIBUIÇÃO DE ENGAJAMENTO (CURVA DE PARETO / CONCENTRAÇÃO) ===")
c.execute('''
    SELECT 
        CASE 
            WHEN total_comentarios = 1 THEN '1 comentário (Visitante Ocasional)'
            WHEN total_comentarios BETWEEN 2 AND 5 THEN '2 a 5 comentários (Participante Regular)'
            WHEN total_comentarios BETWEEN 6 AND 20 THEN '6 a 20 comentários (Engajado Ativo)'
            WHEN total_comentarios BETWEEN 21 AND 50 THEN '21 a 50 comentários (Super-Engajado)'
            ELSE 'Mais de 50 comentários (Hiperativo / Script / Militante Core)'
        END as faixa,
        count(*) as total_usuarios,
        sum(total_comentarios) as soma_comentarios,
        avg(taxa_fidelidade_pct) as media_fidelidade,
        sum(na_watchlist) as total_na_watchlist
    FROM perfis_autores
    GROUP BY faixa
    ORDER BY total_usuarios DESC;
''')
for r in c.fetchall():
    print(f"{r['faixa']}: {r['total_usuarios']} autores | {r['soma_comentarios']} msgs | Fiel: {r['media_fidelidade']:.1f}% | Watchlist: {r['total_na_watchlist']}")

print("\n=== POLOS POLÍTICOS EM perfis_autores ===")
c.execute("SELECT polo_politico, count(*), sum(total_comentarios), sum(na_watchlist) FROM perfis_autores GROUP BY polo_politico ORDER BY count(*) DESC;")
for r in c.fetchall():
    print(f"Polo: {r[0]} | Autores: {r[1]} | Mensagens: {r[2]} | Watchlist: {r[3]}")

conn.close()
