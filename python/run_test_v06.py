#!/usr/bin/env python3
"""Calcul v0.6.1 (code figé) sur les fenêtres de 20 km des cellules du test indépendant.
Entrées : test_v06/raw/win_XX.tif (bandes main, aux v0.5, aux6). Sorties : test_v06/out/win_XX.gpkg.
Refuse de tourner si l'empreinte SHA-256 du code ne correspond pas à celle inscrite dans PROTOCOLE.md."""
import glob, hashlib, os, re, subprocess, sys

proto = open('PROTOCOLE.md', encoding='utf-8').read()
for f in ('scripts/analyze_region.py', 'scripts/tn_lib.js'):
    h = hashlib.sha256(open(f, 'rb').read()).hexdigest()
    if h not in proto:
        sys.exit(f'{f}: empreinte {h} absente de PROTOCOLE.md (code non figé ou modifié)')
os.makedirs('test_v06/out', exist_ok=True)
for f in sorted(glob.glob('test_v06/raw/win_*.tif')):
    o = re.search(r'win_(\d+)\.tif', f).group(1)
    out = f'test_v06/out/win_{o}.gpkg'
    if os.path.exists(out):
        continue
    p = subprocess.run(['python3', 'scripts/analyze_region.py', f, out, '--packed', '--rules', 'v06', '--aux', 'band2', '--aux6', 'band3',
                        '--r2', 'open', '--r3_islands', 'no', '--region', f'T06_{o}'], capture_output=True, text=True)
    print(o, 'ok' if p.returncode == 0 else 'ERREUR ' + p.stderr[-800:])
