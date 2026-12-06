#!/usr/bin/env python3
"""Genera entregables/C1/informe/informe_C1.docx (y PDF) desde informe_C1.md con la plantilla comun de entregables/.
Orden: python3 gen_graficos.py; python3 gen_planos.py; python3 gen_informe_md.py; python3 genera_informe_c1.py"""
import os, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'entregables'))
import plantilla_informe as P
INF = os.path.join(RAIZ, 'entregables', 'C1', 'informe')
CFG = P.Config(md=os.path.join(INF, 'informe_C1.md'), docx=os.path.join(INF, 'informe_C1.docx'), raiz=RAIZ,
               planos_dir=os.path.join(RAIZ, 'entregables', 'C1', 'planos'),
               titulo_corto='Lancha de prácticos LOA 21 m – C1 Cuadernillo de estabilidad',
               consigna='Consigna Nro. 1: Cuadernillo de Estabilidad', subtitulo='Lancha de prácticos de 21 m de eslora total',
               tipo_doc='Cuadernillo de estabilidad – manual para la tripulación',
               prefijos_frontales={'simbolog': 'S', 'resumen': 'R', 'cómo usar': 'U'})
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
