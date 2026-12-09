#!/usr/bin/env python3
"""Deriva los scripts de planos de la version impersonal desde entregables/C0/scripts/planos_*.py (v14) y los ejecuta.
Cambios: salida en C0_version_alumna/planos, rotulo con 'Dibujo: [completar]', fecha/rev, y saneado de textos (sanea_plano.san)."""
import os, re, shutil, subprocess, sys
AQ = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQ, '..', '..', '..'))
SRC = os.path.join(RAIZ, 'entregables', 'C0', 'scripts'); DST = os.path.join(AQ, 'planos')
os.makedirs(os.path.join(DST, 'datos_circ'), exist_ok=True)
for f in os.listdir(os.path.join(DST, 'datos_circ')): os.remove(os.path.join(DST, 'datos_circ', f))
shutil.copy(os.path.join(SRC, 'datos_circ', 'rutas_a3_v14.json'), os.path.join(DST, 'datos_circ', 'rutas_a3_v14.json'))
for n in ('planos_comun', 'planos_lineas', 'planos_arreglo', 'planos_secciones', 'planos_circulacion'):
    t = open(os.path.join(SRC, n + '.py'), encoding='utf-8').read()
    t = t.replace('/entregables/C0/planos/', '/entregables/C0_version_alumna/planos/')
    if n == 'planos_comun':
        t = t.replace("from casco import Casco", "from casco import Casco\nsys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))\nfrom sanea_plano import san", 1)
        t = t.replace("        t = s.m.add_text(txt, height=h * ESC, dxfattribs=at)", "        txt = san(txt)\n        t = s.m.add_text(txt, height=h * ESC, dxfattribs=at)", 1)
        t = t.replace("    t = msp.add_text(txt, height=h * ESC, dxfattribs={'layer': layer, 'style': FUENTE})", "    txt = san(txt)\n    t = msp.add_text(txt, height=h * ESC, dxfattribs={'layer': layer, 'style': FUENTE})", 1)
        t = t.replace("'Dibujó: Agte. 5 - datos Agtes. 3 y 4'", "'Dibujó: [completar]'")
        assert t.count('san(txt)') == 2 and '[completar]' in t
    open(os.path.join(DST, n + '.py'), 'w', encoding='utf-8').write(t)
if '--run' in sys.argv:
    for n in ('planos_lineas', 'planos_arreglo', 'planos_secciones', 'planos_circulacion'):
        r = subprocess.run([sys.executable, '-B', n + '.py'], cwd=DST, capture_output=True, text=True)
        print(n, r.returncode, (r.stdout + r.stderr)[-300:])
