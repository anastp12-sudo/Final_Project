#!/usr/bin/env python3
"""Genera entregables/C3/informe/informe_C3.docx (y PDF) desde informe_C3.md con la plantilla comun de entregables/.
Orden: gen_secciones.py, gen_planos_generales.py, gen_cuaderno.py, gen_informe_md.py, genera_informe_c3.py"""
import os, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'entregables'))
import plantilla_informe as P
INF = os.path.join(RAIZ, 'entregables', 'C3', 'informe')
CFG = P.Config(md=os.path.join(INF, 'informe_C3.md'), docx=os.path.join(INF, 'informe_C3.docx'), raiz=RAIZ,
               planos_dir=os.path.join(RAIZ, 'entregables', 'C3', 'planos'),
               titulo_corto='Lancha de prácticos LOA 21 m – C3 Diseño de la estructura',
               consigna='Consigna Nro. 3: Diseño de la Estructura', subtitulo='Lancha de prácticos de 21 m de eslora total',
               tipo_doc='Informe técnico de estructura',
               prefijos_frontales={'simbolog': 'S', 'resumen': 'R'})
CU = os.path.join(RAIZ, 'entregables', 'C3', 'cuaderno_soldadura')
CFG2 = P.Config(md=os.path.join(CU, 'cuaderno_uniones_C3.md'), docx=os.path.join(CU, 'cuaderno_uniones_C3.docx'), raiz=RAIZ, figdir=os.path.join(INF, 'figuras'),
                planos_dir=os.path.join(RAIZ, 'entregables', 'C3', 'planos'), titulo_corto='Lancha de prácticos LOA 21 m – C3 Cuaderno de soldadura',
                consigna='Consigna Nro. 3: Cuaderno de uniones por soldadura', subtitulo='Lancha de prácticos de 21 m de eslora total', tipo_doc='Cuaderno de uniones por soldadura',
                prefijos_frontales={'simbolog': 'S', 'resumen': 'R'})
import re, subprocess, tempfile
_orig = P.paginas_indice
def _pag(cfg, docx_path):
    # igual que la plantilla pero ignora las paginas del propio indice (lineas con puntos guia)
    td = tempfile.mkdtemp()
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', td, docx_path], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    pdf = os.path.join(td, os.path.splitext(os.path.basename(docx_path))[0] + '.pdf')
    paginas = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout.split('\f')
    heads = [m.group(2) for l in open(cfg.md, encoding='utf-8').read().split('\n') if (m := re.match(r'^(#{1,3}) (.+)$', l))]
    ini = max(i for i, pg in enumerate(paginas[:6]) if '.....' in pg) + 2
    out = {}; k0 = ini
    for t in heads:
        if t.startswith('Índice'): continue
        for k in range(k0, len(paginas) + 1):
            if any(ln.strip() == t or ln.strip().startswith(t[:45]) for ln in paginas[k - 1].split('\n')):
                out[t] = k; k0 = k; break
    return out, pdf
P.paginas_indice = _pag
if __name__ == '__main__':
    P.generar(CFG)
    P.generar(CFG2)
