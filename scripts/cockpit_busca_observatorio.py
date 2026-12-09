# -*- coding: utf-8 -*-
"""
Cockpit de Busca e Cruzamento Rápido — Observatório 2026
Pesquisa sub-segundo em:
- 58 Relatórios Centrais + 9 Especiais + 14 Dossiês Consolidados
- 78 Transcrições Completas de Áudio (com timestamp e link YouTube)
- >33.200 Comentários Populares Minerados
"""

import os
import sys
import glob
import json
import re

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

def clean_text(t):
    return re.sub(r'[*_`#\n\r]+', ' ', t).strip()

def search_reports(query):
    results = []
    files = glob.glob('relatorios/*.md') + \
            glob.glob('relatorios/mega_relatorios/*.md') + \
            glob.glob('relatorios/especiais_fofoca_entretenimento/*.md') + \
            glob.glob('relatorios/consolidados/*.md')
    
    q_lower = query.lower()
    for fpath in files:
        try:
            with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            if q_lower in content.lower():
                # Extract title
                m_h1 = re.search(r'^#\s+(.+)$', content, re.M)
                title = m_h1.group(1).strip() if m_h1 else os.path.basename(fpath)
                
                # Find matching snippets
                lines = content.splitlines()
                snippets = []
                for line in lines:
                    if q_lower in line.lower() and not line.startswith('#'):
                        clean_l = clean_text(line)
                        if len(clean_l) > 20:
                            snippets.append(clean_l[:140] + '...')
                        if len(snippets) >= 2:
                            break
                results.append({
                    'file': os.path.basename(fpath),
                    'path': fpath.replace('\\', '/'),
                    'title': title,
                    'snippets': snippets
                })
        except Exception:
            pass
    return results

def search_transcripts(query):
    results = []
    q_lower = query.lower()
    files = glob.glob('dados/subs/*.pt.vtt') + glob.glob('dados/transcripts/transcript_*.txt') + glob.glob('dados/transcripts/*.transcript.txt')
    
    for fpath in files:
        fname = os.path.basename(fpath)
        clean_name = fname.replace('transcript_', '')
        m_id = re.search(r'([a-zA-Z0-9_-]{11})', clean_name)
        vid_id = m_id.group(1) if m_id else ''
        
        try:
            with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            if q_lower in content.lower():
                matches = []
                # Check VTT timestamps
                if fpath.endswith('.vtt'):
                    blocks = re.split(r'\n\s*\n', content)
                    for b in blocks:
                        if q_lower in b.lower():
                            # Find timestamp line
                            m_time = re.search(r'(\d{2}:\d{2}:\d{2}\.\d{3})\s*-->', b) or re.search(r'(\d{2}:\d{2}\.\d{3})\s*-->', b)
                            t_str = m_time.group(1) if m_time else '00:00:00'
                            
                            # Convert timestamp to seconds for YouTube URL
                            sec = 0
                            parts = t_str.split(':')
                            if len(parts) == 3:
                                sec = int(parts[0]) * 3600 + int(parts[1]) * 60 + int(float(parts[2]))
                            elif len(parts) == 2:
                                sec = int(parts[0]) * 60 + int(float(parts[1]))
                                
                            text_only = re.sub(r'<\/?c[^>]*>|\d{2}:\d{2}.*', '', b).strip()
                            text_only = ' '.join(text_only.split())
                            matches.append({
                                'time': t_str.split('.')[0],
                                'sec': sec,
                                'text': text_only[:160]
                            })
                            if len(matches) >= 3:
                                break
                else:
                    # Regular text transcript
                    lines = content.splitlines()
                    for l in lines:
                        if q_lower in l.lower():
                            m_sec = re.match(r'\[([\d\.]+)s\]\s*(.*)', l.strip())
                            if m_sec:
                                sec_val = int(float(m_sec.group(1)))
                                m_val = sec_val // 60
                                s_val = sec_val % 60
                                time_str = f"{m_val:02d}:{s_val:02d}"
                                text_clean = m_sec.group(2)
                            else:
                                sec_val = 0
                                time_str = 'Transcr.'
                                text_clean = l.strip()
                            matches.append({
                                'time': time_str,
                                'sec': sec_val,
                                'text': text_clean[:160]
                            })
                            if len(matches) >= 2:
                                break

                if matches:
                    results.append({
                        'vid_id': vid_id,
                        'file': fname,
                        'matches': matches,
                        'url': f"https://www.youtube.com/watch?v={vid_id}" if vid_id else ''
                    })
        except Exception:
            pass
    return results

def search_comments(query):
    results = []
    q_lower = query.lower()
    files = glob.glob('dados/comments/comments_*.json')
    
    for fpath in files:
        fname = os.path.basename(fpath)
        m_id = re.search(r'comments_([a-zA-Z0-9_-]{11})\.json', fname)
        vid_id = m_id.group(1) if m_id else ''
        
        try:
            with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
                comments = json.load(f)
            
            items = comments if isinstance(comments, list) else comments.get('comments', [])
            matched_items = []
            for c in items:
                text = c.get('text', '') or c.get('textOriginal', '') or c.get('comment', '')
                if q_lower in text.lower():
                    matched_items.append({
                        'author': c.get('author', 'Anônimo'),
                        'likes': c.get('like_count', c.get('likes', 0)),
                        'text': text.strip().replace('\n', ' ')[:150]
                    })
                    if len(matched_items) >= 3:
                        break
            if matched_items:
                results.append({
                    'vid_id': vid_id,
                    'comments': matched_items,
                    'url': f"https://www.youtube.com/watch?v={vid_id}" if vid_id else ''
                })
        except Exception:
            pass
    return results

def run_search(query):
    print("=" * 80)
    print(f"🔍 COCKPIT DE BUSCA DO OBSERVATÓRIO 2026: \"{query}\"")
    print("=" * 80)
    
    rep_res = search_reports(query)
    trans_res = search_transcripts(query)
    comm_res = search_comments(query)
    
    total_matches = len(rep_res) + len(trans_res) + len(comm_res)
    print(f"\n📊 Total de Mídias Localizadas: {total_matches}")
    print(f"   • Relatórios/Dossiês com Ocorrência: {len(rep_res)}")
    print(f"   • Transcrições de Áudio com Menção Exata: {len(trans_res)}")
    print(f"   • Bases de Comentários Populares com Menção: {len(comm_res)}")
    print("-" * 80)
    
    # 1. Relatórios
    print("\n📑 1. OCORRÊNCIAS EM RELATÓRIOS & DOSSIÊS:")
    if not rep_res:
        print("   (Nenhum relatório citado)")
    else:
        for r in rep_res[:6]:
            print(f"\n  📄 [{r['file']}] — {r['title']}")
            for s in r['snippets']:
                print(f"     💬 \"{s}\"")
        if len(rep_res) > 6:
            print(f"  ... e mais {len(rep_res) - 6} relatórios adicionais.")

    # 2. Transcrições
    print("\n🎧 2. MENÇÕES EM ÁUDIOS TRANSRITOS (COM TIMESTAMPS & LINKS):")
    if not trans_res:
        print("   (Nenhuma transcrição com menção exata)")
    else:
        for t in trans_res[:5]:
            print(f"\n  🎥 Vídeo [{t['vid_id']}]: {t['url']}")
            for m in t['matches']:
                yt_link = f"{t['url']}&t={m['sec']}s" if m['sec'] > 0 else t['url']
                print(f"     ⏱️ [{m['time']}] {m['text']}")
                print(f"        🔗 Ouvir no ponto exato: {yt_link}")
        if len(trans_res) > 5:
            print(f"  ... e mais {len(trans_res) - 5} vídeos adicionais.")

    # 3. Comentários Populares
    print("\n🗣️ 3. TERMÔMETRO POPULAR NOS COMENTÁRIOS MINERADOS:")
    if not comm_res:
        print("   (Nenhum comentário citado)")
    else:
        for c in comm_res[:4]:
            print(f"\n  💬 Vídeo [{c['vid_id']}]:")
            for item in c['comments']:
                likes_str = f"👍 {item['likes']}" if item['likes'] else ""
                print(f"     👤 @{item['author']} {likes_str}: \"{item['text']}\"")
        if len(comm_res) > 4:
            print(f"  ... e mais {len(comm_res) - 4} bases de comentários.")
            
    print("\n" + "=" * 80)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        q = " ".join(sys.argv[1:])
        run_search(q)
    else:
        print("Digite o termo a pesquisar (ex: 'Vorcaro', 'drones', 'Cury', 'Andrei Rodrigues'):")
        try:
            q = input("Query > ").strip()
            if q:
                run_search(q)
        except (KeyboardInterrupt, EOFError):
            pass
