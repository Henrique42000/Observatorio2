import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

def search_transcript(path, name):
    print(f"\n==========================================")
    print(f"ANÁLISE DE MENÇÕES: {name} ({path})")
    print(f"==========================================")
    try:
        with open(path, 'r', encoding='utf-8') as f:
            text = f.read()
    except Exception as e:
        print(f"Erro ao abrir {path}: {e}")
        return

    keywords = ['twitter', 'tweet', 'x.com', 'mbl', 'renan', 'ataque', 'ligou', 'tse', 'ameaça', 'ameaça', 'bot', 'suicídio', 'suicidio', 'tolerância']
    for kw in keywords:
        matches = [m.start() for m in re.finditer(r'\b' + kw, text, re.IGNORECASE)]
        if matches:
            print(f"\nTermo '{kw}': {len(matches)} ocorrências")
            for idx in matches[:3]:
                snippet = text[max(0, idx-80):min(len(text), idx+150)].replace('\n', ' ')
                print(f"  -> \"...{snippet}...\"")

search_transcript('dados/transcript_caMwq9bsL0o.txt', 'Flow #655 (3 Irmãos + Petry SEM Nando)')
search_transcript('dados/transcript_ZzSDfwQ6nio.txt', '3 Irmãos (com Nando Moura)')
search_transcript('dados/transcript_CkWK3xYDI4Y.txt', 'Flow #653 (com Nando Moura)')
