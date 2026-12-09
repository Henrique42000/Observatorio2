import glob
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

meta_files = glob.glob('dados/meta_*.json') + glob.glob('dados/meta/*.json')
print(f"Total meta files: {len(meta_files)}")

keywords = ['nando', 'flow', 'irmãos', 'irmaos', 'petry', 'renan', 'mbl']
matches = []

for mf in meta_files:
    try:
        with open(mf, 'r', encoding='utf-8') as f:
            data = json.load(f)
        title = data.get('title', '')
        uploader = data.get('uploader', '')
        vid = data.get('id', '')
        u_date = data.get('upload_date', '')
        
        text_check = (title + " " + uploader).lower()
        if any(k in text_check for k in keywords):
            matches.append({
                "id": vid,
                "title": title,
                "uploader": uploader,
                "date": u_date,
                "meta_file": mf
            })
    except Exception as e:
        continue

print(f"Total matches: {len(matches)}")
# Sort by upload date desc
for m in sorted(matches, key=lambda x: str(x['date']), reverse=True):
    print(f"[{m['id']}] Date: {m['date']} | Channel: {m['uploader']} | Title: \"{m['title']}\"")
