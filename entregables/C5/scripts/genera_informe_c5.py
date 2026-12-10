#!/usr/bin/env python3
"""Genera entregables/C5/informe/informe_C5.docx desde informe_C5.md con la plantilla comun (entregables/plantilla_informe.py).
Orden: gen_planos_c5.py, gen_informe_md.py, genera_informe_c4.py; luego soffice --headless --convert-to pdf."""
import os, sys, re, subprocess, tempfile
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'entregables'))
import plantilla_informe as P
INF = os.path.join(RAIZ, 'entregables', 'C5', 'informe')
CFG = P.Config(md=os.path.join(INF, 'informe_C5.md'), docx=os.path.join(INF, 'informe_C5.docx'), raiz=RAIZ,
               planos_dir=os.path.join(RAIZ, 'entregables', 'C5', 'planos'),
               titulo_corto='Lancha de prácticos LOA 21 m – C5 Sistemas auxiliares de máquinas',
               consigna='Consigna Nro. 5: Sistemas Auxiliares de Máquinas', subtitulo='Lancha de prácticos de 21 m de eslora total',
               tipo_doc='Memoria técnica de sistemas auxiliares de máquinas',
               prefijos_frontales={'simbolog': 'S', 'resumen': 'R'})
def _pag(cfg, docx_path):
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
                out.setdefault(t, k); k0 = k; break
    return out, pdf
P.paginas_indice = _pag
if __name__ == '__main__':
    P.generar(CFG)
