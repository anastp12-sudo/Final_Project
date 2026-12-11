#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera entregables/C5/informe/informe_C5.md (fuente del informe C5) desde scripts/texto_c5.md, completando:
@@K1K9@@ (tabla K1-K9 desde calculos/agente4/c5_salida/c5_k1k9_v3.txt, canonico A4 v3.2), @@RUTAS@@ y @@PENET@@ (CSV de A3 en calculos/agente3/salida_c5/)
y @@A7@@ (seccion C5 de equipo/verificaciones_agente7.md si existe). Cifras canonicas: valores_canonicos_C5.md v3.2 (A7: seccion 'C5 v3')."""
import os, csv, re
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
S3 = os.path.join(RAIZ, 'calculos', 'agente3', 'salida_c5'); S4 = os.path.join(RAIZ, 'calculos', 'agente4', 'c5_salida')
OUT = os.path.join(RAIZ, 'entregables', 'C5', 'informe', 'informe_C5.md')
A7 = os.path.join(RAIZ, 'equipo', 'verificaciones_agente7.md')
c = lambda s: str(s).replace('.', ',')
def tab(rows):
    o = ['| ' + ' | '.join(str(x).replace('|', '/').replace('\n', ' ') for x in rows[0]) + ' |', '|' + '---|' * len(rows[0])]
    for r in rows[1:]: o.append('| ' + ' | '.join(str(x).replace('|', '/').replace('\n', ' ') for x in r) + ' |')
    return '\n'.join(o)
# K1-K9
filas = [['Condición', 'KG [m]', 'LCG [m]', 'GMc [m]', 'T [m]', 'θ_{f} [°]', 'K1–K9']]
for l in open(os.path.join(S4, 'c5_k1k9_v3.txt'), encoding='utf-8'):
    m = re.match(r'^(\S+)\s+KGv ([\d.]+) \(dKG ([+\-\d.]+) cm\) LCG ([\d.]+) TCG ([\-+\d.]+) GMc ([\d.]+) T ([\d.]+) thf ([\d.]+) thcub ([\d.]+) lw1 ([\d.]+) cm\s+K1-K9: (\w+)', l)
    if m and m.group(1) in ('L0', 'C1', 'C2', 'C5', 'C7', 'C8', 'E3-C5', 'I1', 'C1ref', 'C5ref'):
        g = m.groups(); filas.append([g[0], c(g[1]), c(g[3]), c(g[5]), c(g[6]), c(g[7]), g[10]])
K1K9 = 'TABLA|Condiciones principales con los pesos de C5 v3.2 (A4, `c5_k1k9_v3.txt`, variante A; C1ref y C5ref son las condiciones sin cambio de C1)\n' + tab(filas)
rut = list(csv.reader(open(os.path.join(S3, 'c5_rutas.csv'), encoding='utf-8')))
RUT = 'TABLA|Tuberías con ruta real (A3, `c5_rutas.csv`)\n' + tab([['Tubería', 'Servicio', 'Función', 'DN', 'Material', 'L [m]', 'Flujo']] + [[r[0], r[1], r[2], r[3], r[4], c(r[5]), r[6]] for r in rut[1:]])
pen = list(csv.reader(open(os.path.join(S3, 'c5_penetraciones.csv'), encoding='utf-8')))
PEN = 'TABLA|Pasamamparos (A3, `c5_penetraciones.csv`; v1: BH1 4, BH2 10, BH3 1; con el escape v2 y v3.1: BH1 6, BH2 12, BH3 1)\n' + tab([['Tubería', 'Servicio', 'DN', 'Mamparo', '|y| [m]', 'z [m]']] + [[r[0], r[1], r[2], r[3], c(r[4]), c(r[5])] for r in pen[1:]])
a7txt = ''
if os.path.exists(A7):
    t = open(A7, encoding='utf-8').read()
    # v3.2: se toma la seccion "C5 v3" (verificacion de A7 sobre la v3.1), no la historica de la v2
    m = re.search(r'\n## C5 v3 [^\n]*\n(.*?)(?=\n## |\Z)', t, re.S)
    if m and len(m.group(1).strip()) > 40:
        a7txt = m.group(1).strip().replace('\\|', '/')
        a7txt = re.sub(r'^### (.*)$', r'**\1**', a7txt, flags=re.M)
        a7txt = a7txt.replace('\n| ID | Magnitud |', '\nTABLA|Verificaciones C5v3-V01…V28 del Agente 7 sobre la v3.1 (valores A3/A4 contra valores verificados)\n| ID | Magnitud |', 1)
SIN = 'Al momento de generar este informe la sección C5 de `equipo/verificaciones_agente7.md` no contiene hallazgos (el Agente 7 tiene en curso `calculos/agente7/c5/` pero no la había cargado). Cuando la cargue, se incorporan aquí y se regenera el informe (`gen_informe_md.py` los lee automáticamente).'
TXT = open(os.path.join(os.path.dirname(__file__), 'texto_c5.md'), encoding='utf-8').read()
d = {'K1K9': K1K9, 'RUTAS': RUT, 'PENET': PEN, 'A7': a7txt or SIN}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(re.sub(r'@@(\w+)@@', lambda m: d[m.group(1)], TXT))
print('ok', OUT, 'A7:', bool(a7txt))
