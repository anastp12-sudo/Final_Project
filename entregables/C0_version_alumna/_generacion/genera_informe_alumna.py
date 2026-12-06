#!/usr/bin/env python3
"""Genera informe_C0_alumna.docx desde informe_C0_alumna.md con la plantilla comun (entregables/plantilla_informe.py)."""
import os, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'entregables'))
import plantilla_informe as P
INF = os.path.join(RAIZ, 'entregables', 'C0_version_alumna', 'informe')
CFG = P.Config(
    md=os.path.join(INF, 'informe_C0_alumna.md'), docx=os.path.join(INF, 'informe_C0_alumna.docx'), raiz=RAIZ,
    planos_dir=os.path.join(RAIZ, 'entregables', 'C0_version_alumna', 'planos'),
    titulo_corto='Lancha de prácticos LOA 21 m – C0 Proyecto básico',
    consigna='Consigna Nro. 0: Proyecto básico',
    subtitulo='Lancha de prácticos de 21 m de eslora total',
)
if __name__ == '__main__':
    P.generar(CFG)
    import docx
    d = docx.Document(CFG.docx); c = d.core_properties
    c.author = 'Ana [completar apellido]'; c.comments = ''; c.title = 'Lancha de prácticos de 21 m - C0 Proyecto básico'
    d.save(CFG.docx)
