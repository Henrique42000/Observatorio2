#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import glob
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

RELATORIOS_DIR = r"c:\Users\Henrique\Documents\Observatório\relatorios"

def main():
    files = sorted(glob.glob(os.path.join(RELATORIOS_DIR, "*.md")))
    print(f"Total de Relatórios Encontrados: {len(files)}")
    
    reports_data = []
    for f in files:
        fname = os.path.basename(f)
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            content = fp.read()
            
        lines = content.splitlines()
        title = ""
        for line in lines[:5]:
            if line.startswith("# "):
                title = line.replace("# ", "").strip()
                break
        if not title:
            title = fname
            
        # Video link or ID
        vid_match = re.search(r"https?://(?:www\.)?youtube\.com/watch\?v=([a-zA-Z0-9_-]+)", content)
        vid_id = vid_match.group(1) if vid_match else ""
        
        # Source/Vehicle
        fonte_match = re.search(r"\*\*Fonte Primária[^\*]*\*\*\s*\|\s*([^\n|]+)", content)
        fonte = fonte_match.group(1).strip() if fonte_match else ""
        
        # First paragraph of summary
        resumo_match = re.search(r"## 🧭 1\. Resumo Executivo[^\n]*\n\n([^\n#]+)", content)
        resumo = resumo_match.group(1).strip() if resumo_match else ""
        
        reports_data.append({
            "filename": fname,
            "title": title,
            "vid_id": vid_id,
            "fonte": fonte,
            "resumo": resumo
        })
        
    for idx, r in enumerate(reports_data, 1):
        print(f"[{idx:02d}] {r['filename']}")
        print(f"     Título: {r['title'][:90]}")
        print(f"     Fonte/ID: {r['fonte']} ({r['vid_id']})")
        print(f"     Núcleo: {r['resumo'][:160]}...")
        print("-" * 80)

if __name__ == "__main__":
    main()
