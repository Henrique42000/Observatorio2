import glob
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

targets = ['CkWK3xYDI4Y', 'caMwq9bsL0o', 'daMlcCXzDGI']
print("Checking target IDs in dados/:")
for tid in targets:
    files = glob.glob(f"dados/*{tid}*") + glob.glob(f"dados/*/*{tid}*")
    print(f"\nTarget: {tid}")
    for f in files:
        print(f"  - {f}")

# Also find the 3 Irmãos Nando Moura video ID
all_metas = glob.glob('dados/meta_*.json') + glob.glob('dados/meta/*.json')
for mf in all_metas:
    try:
        with open(mf, 'r', encoding='utf-8') as jf:
            d = json.load(jf)
        t = d.get('title', '')
        if 'inimigo da missão' in t.lower() or ('3 irmãos' in t.lower() and 'nando moura' in t.lower()):
            print(f"\nFound 3 Irmãos com Nando: ID={d.get('id')} | File={mf} | Title={t}")
    except Exception:
        pass
