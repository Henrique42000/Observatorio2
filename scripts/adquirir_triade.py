import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

vids = [
    ('qXe_wPcpkg8', 'https://www.youtube.com/watch?v=qXe_wPcpkg8'),
    ('e4L2JZ2IiJ8', 'https://www.youtube.com/watch?v=e4L2JZ2IiJ8'),
    ('jrASkbBOn2o', 'https://www.youtube.com/watch?v=jrASkbBOn2o')
]

for vid, url in vids:
    print(f"\n=======================================================")
    print(f"[*] INICIANDO AQUISIÇÃO E ANÁLISE: {vid}")
    print(f"=======================================================")
    cmd = ['python', 'scripts/aquisitor_v2.py', url, '--analisar']
    res = subprocess.run(cmd, text=True, encoding='utf-8', errors='ignore')
    print(f"[+] Finalizado {vid} com código: {res.returncode}")
