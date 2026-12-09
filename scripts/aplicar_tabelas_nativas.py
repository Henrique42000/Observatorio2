import re
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

def convert_file(fpath):
    print(f"\n[*] Processando: {fpath}")
    with open(fpath, 'r', encoding='utf-8') as f:
        text = f.read()

    # Pattern to find code blocks containing box-drawing characters
    def replacer(match):
        code_content = match.group(1)
        if any(c in code_content for c in ['┌', '├', '└', '│']):
            lines = code_content.strip().splitlines()
            content_lines = []
            for l in lines:
                if any(c in l for c in ['┌', '└', '├', '─', '═']):
                    continue
                if '│' in l:
                    parts = [p.strip() for p in l.split('│')[1:-1]]
                    if any(parts):
                        content_lines.append(parts)
            
            if not content_lines:
                return match.group(0)
            
            max_cols = max(len(row) for row in content_lines)
            if max_cols < 2:
                # If it's just a single column banner, make it a nice blockquote or simple heading
                header = content_lines[0][0] if content_lines else ""
                rows = [r[0] for r in content_lines[1:]]
                out = [f"### 📋 {header}"]
                for r in rows:
                    out.append(f"* {r}")
                return '\n'.join(out)
            
            md_lines = []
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
        return match.group(0)

    new_text = re.sub(r'```(?:\w+)?\n([\s\S]*?)```', replacer, text)
    
    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(new_text)
    print(f"[+] Arquivo {fpath} atualizado com sucesso!")

files = [
    'relatorios/144_analise_podcast_3_irmaos_nando_moura_maior_inimigo_da_missao_revelacoes_ao_vivo_ZzSDfwQ6nio.md',
    'relatorios/145_analise_cross_reacts_nando_moura_flow_tres_irmaos_mbl_reacao_publico_debate_2026.md',
    'METODOLOGIA_RELATORIOS_OBSERVATORIO.md'
]

for f in files:
    if os.path.exists(f):
        convert_file(f)

print("\n[+] Conversão geral finalizada!")
