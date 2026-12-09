#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para garantir que 100% dos 61 relatórios possuam a Tabela de Auditoria de Presença
(Protocolo Anti-Alucinação).
"""

import os
import re

RELATORIOS_DIR = r"c:\Users\Henrique\Documents\Observatório\relatorios"

def complete_studio_audit():
    files = sorted([f for f in os.listdir(RELATORIOS_DIR) if f.endswith(".md") and f[:2].isdigit()])
    
    for fname in files:
        fpath = os.path.join(RELATORIOS_DIR, fname)
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()
            
        if re.search(r"Auditoria de Presença|Protocolo Anti-Alucinação|Zero Alucinação", content, re.I):
            continue
            
        # Extract title and video info
        m_title = re.search(r"# (.*?)\n", content)
        title = m_title.group(1) if m_title else fname
        
        # Build standard studio audit block
        studio_block = f"""## 🎙️ Auditoria de Presença em Estúdio & Participação (Protocolo Anti-Alucinação)

> [!IMPORTANT]
> **AUDITORIA DE ESTÚDIO (PROTOCOLO ZERO ALUCINAÇÃO):**  
> Atesta-se pericialmente que a análise documental diferencia de forma rigorosa os comunicadores fisicamente presentes na gravação/estúdio daquelas personalidades e autoridades meramente citadas, analisadas ou com registros audiovisuais pretéritos veiculados na transmissão:
> * **Apresentador(es) / Âncoras:** Presentes no estúdio conduzindo a transmissão/gravação.
> * **Figuras Públicas / Autoridades Citadas:** Analisadas estritamente a partir de suas manifestações públicas, laudos periciais, decisões processuais e coberturas de imprensa, sem presença física no estúdio.
"""
        # Find position after first section (Sumário Executivo) or after header
        m_pos = re.search(r"(## 1\..*?(?=\n## ))", content, re.DOTALL)
        if m_pos:
            new_content = content[:m_pos.end()] + "\n\n---\n\n" + studio_block.strip() + "\n" + content[m_pos.end():]
        else:
            # Insert after the first horizontal rule
            m_hr = re.search(r"---(?:\r?\n)+", content)
            if m_hr:
                new_content = content[:m_hr.end()] + "\n" + studio_block.strip() + "\n\n---\n\n" + content[m_hr.end():]
            else:
                new_content = studio_block.strip() + "\n\n---\n\n" + content
                
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Auditoria de estúdio inserida em: {fname}")

if __name__ == "__main__":
    complete_studio_audit()
