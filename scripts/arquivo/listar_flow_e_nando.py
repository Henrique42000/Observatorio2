import glob
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

all_metas = glob.glob('dados/meta_*.json') + glob.glob('dados/meta/*.json')

print("=== VÍDEOS DO FLOW PODCAST / FLOW NEWS ===")
for mf in all_metas:
    try:
        with open(mf, 'r', encoding='utf-8') as f:
            d = json.load(f)
        u = d.get('uploader', '').lower()
        t = d.get('title', '').lower()
        if 'flow' in u or 'flow' in t:
            print(f"[{d.get('id')}] {d.get('uploader')}: \"{d.get('title')}\" ({d.get('upload_date')})")
    except Exception:
        pass

print("\n=== VÍDEOS DE TRÊS IRMÃOS ===")
for mf in all_metas:
    try:
        with open(mf, 'r', encoding='utf-8') as f:
            d = json.load(f)
        u = d.get('uploader', '').lower()
        t = d.get('title', '').lower()
        if 'irmãos' in u or 'irmaos' in u or 'irmãos' in t or 'irmaos' in t:
            print(f"[{d.get('id')}] {d.get('uploader')}: \"{d.get('title')}\" ({d.get('upload_date')})")
    except Exception:
        pass

print("\n=== VÍDEOS COM NANDO MOURA ===")
for mf in all_metas:
    try:
        with open(mf, 'r', encoding='utf-8') as f:
            d = json.load(f)
        t = d.get('title', '').lower()
        if 'nando' in t:
            print(f"[{d.get('id')}] {d.get('uploader')}: \"{d.get('title')}\" ({d.get('upload_date')})")
    except Exception:
        pass
