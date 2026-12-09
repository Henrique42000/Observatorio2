import json
import sqlite3
import re
import sys
from datetime import datetime
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')

def tokenize(text):
    text = text.lower()
    text = re.sub(r'[^\w\sáéíóúâêîôûãõç]', ' ', text)
    tokens = [t for t in text.split() if len(t) > 2]
    return set(tokens)

def main():
    comments_path = "dados/comments/comments_daMlcCXzDGI.json"
    db_path = "dados/banco_perfis_audiencia.db"
    
    with open(comments_path, "r", encoding="utf-8") as f:
        comments = json.load(f)
        
    # Twitter / X Action Commands
    t1_text = "FlowPodCast, 3 irmãos e Petry atacando diretamente o MBL por 25 minutos e 10 segundos."
    t2_text = "A partir de hoje a tolerância é ZERO pra narrativa dessa gente. Sendo o igor do flow ou o zezinho da esquina a tolerância é ZERO, aqui a coisa ultrapassou muito o limite do debate ou qualquer tipo de jogo político."
    
    t1_tokens = tokenize(t1_text)
    t2_tokens = tokenize(t2_text)
    combined_tokens = t1_tokens.union(t2_tokens)
    
    # Load watchlist from SQLite
    watchlist = {}
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        for row in cur.execute("SELECT author_name, imc_score, arqueotipo_comportamental FROM perfis_autores WHERE na_watchlist = 1 OR imc_score > 30"):
            if row[0]:
                watchlist[row[0].lower().strip()] = {"imc": row[1], "arquetipo": row[2]}
        conn.close()
    except Exception as e:
        print(f"Aviso DB: {e}")
        
    print(f"Total de comentários carregados: {len(comments)}")
    print(f"Total de perfis na watchlist carregados: {len(watchlist)}")
    
    # Temporal analysis
    # Sort comments chronologically
    comments.sort(key=lambda x: x.get("timestamp", 0))
    
    # Group by 10-minute buckets and by hour
    buckets_10min = defaultdict(lambda: {"total": 0, "mbl_refs": 0, "t1_matches": 0, "t2_matches": 0, "watchlist_hits": 0, "high_sim": 0})
    hourly_stats = defaultdict(lambda: {"total": 0, "mbl_refs": 0, "t1_matches": 0, "t2_matches": 0, "watchlist_hits": 0, "high_sim": 0})
    
    analyzed_comments = []
    
    for c in comments:
        ts = c.get("timestamp", 0)
        dt = datetime.fromtimestamp(ts)
        bucket_key = dt.strftime("%H:%M")[:4] + "0"  # e.g. 12:00, 12:10, 12:20...
        hour_key = dt.strftime("%H:00")
        
        txt = c.get("text", "")
        txt_lower = txt.lower()
        author = c.get("author", "")
        author_lower = author.lower()
        
        c_tokens = tokenize(txt)
        overlap_t1 = c_tokens.intersection(t1_tokens)
        overlap_t2 = c_tokens.intersection(t2_tokens)
        overlap_comb = c_tokens.intersection(combined_tokens)
        
        jaccard_t1 = len(overlap_t1) / len(c_tokens.union(t1_tokens)) if c_tokens else 0
        jaccard_t2 = len(overlap_t2) / len(c_tokens.union(t2_tokens)) if c_tokens else 0
        jaccard_comb = len(overlap_comb) / len(c_tokens.union(combined_tokens)) if c_tokens else 0
        
        # Specific discourse markers
        has_mbl = "mbl" in txt_lower or "renan" in txt_lower or "kataguiri" in txt_lower or "kim" in txt_lower or "partido missão" in txt_lower or "missão 14" in txt_lower or "dito isso 14" in txt_lower
        
        # Action 1 echo: Flow / 3 irmãos / petry atacando
        t1_echo = (("flow" in txt_lower or "irmãos" in txt_lower or "irmaos" in txt_lower or "igor" in txt_lower) and ("mbl" in txt_lower or "petry" in txt_lower or "ataca" in txt_lower)) or len(overlap_t1) >= 3 or jaccard_t1 >= 0.15
        
        # Action 2 echo: Tolerância zero / narrativa / limite / jogo político
        t2_echo = (("tolerância" in txt_lower or "tolerancia" in txt_lower or "zero" in txt_lower or "narrativa" in txt_lower) and ("mbl" in txt_lower or "debate" in txt_lower or "limite" in txt_lower or "jogo" in txt_lower or "dessa gente" in txt_lower or "esquina" in txt_lower)) or len(overlap_t2) >= 3 or jaccard_t2 >= 0.12
        
        is_watchlist = author_lower in watchlist
        
        # Update metrics
        buckets_10min[bucket_key]["total"] += 1
        hourly_stats[hour_key]["total"] += 1
        
        if has_mbl:
            buckets_10min[bucket_key]["mbl_refs"] += 1
            hourly_stats[hour_key]["mbl_refs"] += 1
        if t1_echo:
            buckets_10min[bucket_key]["t1_matches"] += 1
            hourly_stats[hour_key]["t1_matches"] += 1
        if t2_echo:
            buckets_10min[bucket_key]["t2_matches"] += 1
            hourly_stats[hour_key]["t2_matches"] += 1
        if is_watchlist:
            buckets_10min[bucket_key]["watchlist_hits"] += 1
            hourly_stats[hour_key]["watchlist_hits"] += 1
        if jaccard_comb >= 0.10 or len(overlap_comb) >= 3:
            buckets_10min[bucket_key]["high_sim"] += 1
            hourly_stats[hour_key]["high_sim"] += 1
            
        analyzed_comments.append({
            "id": c.get("id"),
            "author": author,
            "timestamp": ts,
            "time_str": dt.strftime("%Y-%m-%d %H:%M:%S"),
            "minute_str": dt.strftime("%H:%M"),
            "text": txt,
            "likes": c.get("likes", 0),
            "jaccard_t1": round(jaccard_t1, 4),
            "jaccard_t2": round(jaccard_t2, 4),
            "jaccard_comb": round(jaccard_comb, 4),
            "overlap_comb": list(overlap_comb),
            "has_mbl": has_mbl,
            "t1_echo": t1_echo,
            "t2_echo": t2_echo,
            "is_watchlist": is_watchlist,
            "watchlist_info": watchlist.get(author_lower)
        })
        
    print("\n" + "="*80)
    print("EVOLUÇÃO HORÁRIA (AÇÃO ➔ REAÇÃO)")
    print("="*80)
    print(f"{'Hora':<8} | {'Total':<6} | {'MBL/Refs':<9} | {'Echo T1':<8} | {'Echo T2':<8} | {'Similares':<10} | {'Watchlist':<10}")
    print("-"*80)
    for h in sorted(hourly_stats.keys()):
        st = hourly_stats[h]
        print(f"{h:<8} | {st['total']:<6} | {st['mbl_refs']:<9} | {st['t1_matches']:<8} | {st['t2_matches']:<8} | {st['high_sim']:<10} | {st['watchlist_hits']:<10}")
        
    print("\n" + "="*80)
    print("PROGRESSÃO TEMPORAL EM JANELAS DE 10 MINUTOS (ORDEM CRONOLÓGICA)")
    print("="*80)
    print(f"{'Janela':<8} | {'Total':<6} | {'MBL/Refs':<9} | {'Echo T1':<8} | {'Echo T2':<8} | {'Similares':<10} | {'Watchlist':<10}")
    print("-"*80)
    for b in sorted(buckets_10min.keys()):
        st = buckets_10min[b]
        print(f"{b:<8} | {st['total']:<6} | {st['mbl_refs']:<9} | {st['t1_matches']:<8} | {st['t2_matches']:<8} | {st['high_sim']:<10} | {st['watchlist_hits']:<10}")

    # Top similar comments to Tweet 1 and Tweet 2
    top_comb = sorted(analyzed_comments, key=lambda x: (x["jaccard_comb"], len(x["overlap_comb"])), reverse=True)
    
    print("\n" + "="*80)
    print("TOP 15 COMENTÁRIOS COM MAIOR SIMILARIDADE DIRETA AO COMANDO")
    print("="*80)
    for i, c in enumerate(top_comb[:15], 1):
        wl_tag = f" [WATCHLIST IMC={c['watchlist_info']['imc']}]" if c['is_watchlist'] else ""
        print(f"\n#{i} | Horário: {c['time_str']} | Autor: {c['author']}{wl_tag}")
        print(f"    Similaridade Jaccard: {c['jaccard_comb']} | Tokens em Comum: {c['overlap_comb']}")
        print(f"    Texto: \"{c['text'][:180]}...\"")
        
    # Comments specifically mentioning Tolerância Zero / Narrativa / Flow / 3 Irmãos
    specific_hits = [c for c in analyzed_comments if c["t1_echo"] or c["t2_echo"]]
    print(f"\nTotal de comentários com match discursivo específico: {len(specific_hits)}")
    
    # Save results to JSON for full verification
    output_path = "dados/analise_acao_reacao_nikolas.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump({
            "hourly_stats": hourly_stats,
            "buckets_10min": buckets_10min,
            "top_similar": top_comb[:30],
            "specific_hits_count": len(specific_hits),
            "specific_hits": specific_hits[:50]
        }, f, indent=2, ensure_ascii=False)
    print(f"\nResultados salvos com sucesso em: {output_path}")

if __name__ == "__main__":
    main()
