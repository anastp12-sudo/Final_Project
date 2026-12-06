# -*- coding: utf-8 -*-
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sanea import limpia_codigos
REG = [
 (r'DEFINICIONES \(A3 vs A7\): A3 mide', 'DEFINICIONES (metodo 1 vs metodo 2): el metodo 1 mide'),
 (r'; A7 con el circulo', '; el metodo 2 con el circulo'),
 (r'A3 (\d[\d,]*(?:-\d[\d,]*)?) vs A7 (\d[\d,]*)', r'\1 vs \2'),
 (r'A7 C0-CI22\.\.\.26 coincide', 'el metodo 2 coincide'),
 (r'A7 C0-CI\d+[^)]*', 'el metodo 2 coincide'),
 (r'\(CI0\d de A7\)', ''),
 (r'CI06 de A7', 'verificacion independiente'),
 (r'\(CI03: sin peldaño, A3-100\)', '(sin peldaño)'),
 (r'\(0,41-0,42 esquina a esquina, A7: 0,418; A3 media 0,50 por rayo perpendicular: diferencia de definicion, A3-100\)', '(0,41-0,42 esquina a esquina con el metodo 2; 0,50 con el metodo 1 por rayo perpendicular: diferencia de definicion)'),
 (r'Fuente: calculos/agente3 \(casco\.py, casco_params\.json, salida_c03, valores_finales_C0\.md; A3-35, valores C0 FINAL v13\)\.', 'Fuente: calculo propio (casco.py, casco_params.json, salida_c03, valores_finales_C0.md; valores C0 FINAL v13).'),
 (r'Tabla completa: calculos/agente3/salida_c03/offsets_semimangas\.csv', 'Tabla completa: offsets_semimangas.csv'),
 (r'\(entregables/C0/modelo/\)', '(carpeta modelo/)'),
 (r'F11 HSC', 'HSC'),
 (r'rutas A\* de A3', 'rutas A*'),
 (r'alternativa para la alumna', 'alternativa'),
 (r'alumna', 'proyecto'),
 (r'\bA7\b', 'metodo 2'),
 (r'\bA3\b', 'metodo 1'),
 (r'\bA4\b', ''),
 (r'calculos/agente[34]/?', ''),
 (r'\(F\d\d[^)]*\)', ''),
 (r'\bF1[1-9]\b|\bF2[0-9]\b', '[15]'),
 (r'\bN-0\d\b|\bR-\d\d\b|\bCI\d\d\b', ''),
]
REG = [(re.compile(a), b) for a, b in REG]
NESP = 11   # reglas especificas (antes de eliminar codigos)
def san(t):
    for a, b in REG[:NESP]:
        t = a.sub(b, t)
    t = limpia_codigos(t)
    for a, b in REG[NESP:]:
        t = a.sub(b, t)
    t = re.sub(r'\s*\(\s*[,;]?\s*\)', '', t)
    t = re.sub(r'  +', ' ', t)
    return t
