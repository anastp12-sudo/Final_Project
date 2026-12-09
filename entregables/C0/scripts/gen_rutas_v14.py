#!/usr/bin/env python3
"""Genera datos_circ/rutas_a3_v14.json: trazas A* de las rutas de circulacion con el arreglo v14 (solo lectura de calculos/agente3;
importa c06_circulacion.run_all y NO ejecuta main(), asi que no escribe nada en calculos/)."""
import sys, os, json
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/claude/Final_Project/calculos/agente3')
import c06_circulacion as C
recs, accs, det = C.run_all('v14')[:3]
out = {'%s|%s' % k: [[l, [[round(float(x), 3), round(float(y), 3)] for x, y in pts], lab] for l, pts, lab in a.paths] for k, a in accs.items()}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos_circ', 'rutas_a3_v14.json'), 'w'), ensure_ascii=False)
print(len(out), 'rutas')
