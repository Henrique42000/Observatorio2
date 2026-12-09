import sys, json, re
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

with open('dados/forense_CkWK3xYDI4Y.json', encoding='utf-8') as f:
    data = json.load(f)

scripts = data.get('near_duplicates', {}).get('scripts_coordenados_multi_autor', [])

print('=== AUDITORIA COMPLETA: SCRIPTS COORDENADOS (%d) ===' % len(scripts))

RUIDO = []
SUSPEITO = []
CONFIRMADO = []

def classificar(texto, ocorrencias, autores):
    t = texto.strip().lower()
    # Ruido: so chars repetidos tipo risada (k, r, s, ha, kk, rs, etc.)
    if re.fullmatch(r'[kKrRsShHaA\s!?.,-]+', t):
        return 'RUIDO_RISADA'
    # Ruido: so emojis unicode ou codigos texto de emoji
    if re.fullmatch(r'[:_a-z0-9\s]+', t) and t.count(':') >= 2:
        return 'RUIDO_EMOJI'
    # Ruido: texto muito curto (< 6 chars significativos)
    stripped = re.sub(r'\s', '', t)
    if len(stripped) < 6:
        return 'RUIDO_CURTO'
    # Ruido: texto em idioma nao-portugues (hindi, chines, arabe)
    if re.search(r'[\u0900-\u097f\u4e00-\u9fff\u0600-\u06ff\u3040-\u30ff]', t):
        return 'RUIDO_IDIOMA_EXTERNO'
    # Script politico confirmado: mencao direta a atores/tacticas
    if re.search(r'\b(renan|missao|missão|felina|gabinete|bot|chora|14\b|voce vai querer|vai querer sim|bolsonaro|lula|stf|mbl)', t, re.I):
        return 'SCRIPT_POLITICO'
    # Coordenado por volume alto de autores distintos
    if autores >= 25:
        return 'SCRIPT_COORDENADO_VOLUME'
    return 'SUSPEITO'

for s in scripts:
    txt = s.get('texto_amostra', '')
    oc = s.get('ocorrencias', 0)
    au = s.get('autores_distintos', 0)
    cat = classificar(txt, oc, au)
    entry = {'cat': cat, 'oc': oc, 'au': au, 'txt': txt[:90]}
    if cat.startswith('RUIDO'):
        RUIDO.append(entry)
    elif 'SCRIPT' in cat:
        CONFIRMADO.append(entry)
    else:
        SUSPEITO.append(entry)

print()
print('=== RUIDO / FALSOS POSITIVOS (%d) ===' % len(RUIDO))
for e in RUIDO:
    print('  [%-24s] %3dx / %3d-autores: %s' % (e['cat'], e['oc'], e['au'], e['txt'][:60]))

print()
print('=== SCRIPTS CONFIRMADOS (%d) ===' % len(CONFIRMADO))
for e in sorted(CONFIRMADO, key=lambda x: x['au'], reverse=True):
    print('  [%-24s] %3dx / %3d-autores: %s' % (e['cat'], e['oc'], e['au'], e['txt'][:60]))

print()
print('=== SUSPEITOS - verificar (%d) ===' % len(SUSPEITO))
for e in sorted(SUSPEITO, key=lambda x: x['au'], reverse=True):
    print('  [%-24s] %3dx / %3d-autores: %s' % (e['cat'], e['oc'], e['au'], e['txt'][:60]))

print()
print('RESUMO:')
print('  Ruido/Falsos Positivos : %d (%.0f%%)' % (len(RUIDO), 100*len(RUIDO)/len(scripts)))
print('  Scripts Confirmados    : %d (%.0f%%)' % (len(CONFIRMADO), 100*len(CONFIRMADO)/len(scripts)))
print('  Suspeitos              : %d (%.0f%%)' % (len(SUSPEITO), 100*len(SUSPEITO)/len(scripts)))
