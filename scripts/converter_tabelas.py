import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

def box_to_markdown_table(box_text):
    lines = box_text.strip().splitlines()
    # Filter out boundary lines containing ┌, └, ├
    content_lines = []
    for l in lines:
        if any(c in l for c in ['┌', '└', '├', '─', '═']):
            continue
        # If line contains │
        if '│' in l:
            # Split by │
            parts = [p.strip() for p in l.split('│')[1:-1]]
            if any(parts):
                content_lines.append(parts)
    
    if not content_lines:
        return box_text
    
    # Determine number of columns
    max_cols = max(len(row) for row in content_lines)
    
    # Build markdown table
    md_lines = []
    # Header is first row
    header = content_lines[0]
    while len(header) < max_cols:
        header.append('')
    md_lines.append('| ' + ' | '.join(header) + ' |')
    md_lines.append('| ' + ' | '.join([':---'] * max_cols) + ' |')
    
    for row in content_lines[1:]:
        while len(row) < max_cols:
            row.append('')
        md_lines.append('| ' + ' | '.join(row) + ' |')
    
    return '\n'.join(md_lines)

print("Função pronta!")
