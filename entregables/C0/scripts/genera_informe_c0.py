#!/usr/bin/env python3
"""Genera entregables/C0/informe/informe_C0.docx a partir de informe_C0.md.

El motor de maquetacion (estilos, indice, epigrafes, tablas) vive en entregables/plantilla_informe.py
y es comun a C0-C5; la sintaxis del .md esta documentada alli. Uso: python3 genera_informe_c0.py
"""
import os, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'entregables'))
import plantilla_informe as P

INF = os.path.join(RAIZ, 'entregables', 'C0', 'informe')
CFG = P.Config(
    md=os.path.join(INF, 'informe_C0.md'), docx=os.path.join(INF, 'informe_C0.docx'), raiz=RAIZ,
    planos_dir=os.path.join(RAIZ, 'entregables', 'C0', 'planos'),
    titulo_corto='Lancha de prácticos LOA 21 m – C0 Proyecto básico',
    consigna='Consigna Nro. 0: Proyecto básico',
    subtitulo='Lancha de prácticos de 21 m de eslora total',
)

if __name__ == '__main__':
    P.generar(CFG)
