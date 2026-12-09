#!/usr/bin/env python3
"""Planos C4 (Agente 5): toma los DXF de calculos/agente3/salida_c4s/ (A3, ratificados con A4), agrega el rotulo
y las notas [NV] de simbolos, y exporta .dxf, .pdf (vectorial) y .png (200 dpi) en entregables/C4/planos/."""
import os, shutil, glob
import ezdxf
from ezdxf import bbox
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, BackgroundPolicy, ColorPolicy
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SRC = os.path.join(RAIZ, 'calculos', 'agente3', 'salida_c4s'); OUT = os.path.join(RAIZ, 'entregables', 'C4', 'planos')
os.makedirs(OUT, exist_ok=True)
NOTA = {
 'C4_01_fondeo_amarre': 'Equipo de fondeo: 1 ancla HHP 90 kg + 96,25 m cadena Ø12,5 gr.1 [cond. a Prefectura]; Maxwell HWC3500 (F64). Masas de cadena y B.S. [EST/NV].',
 'C4_02_luces_marcas': 'COLREG 72 Anexo I (F65); luces Lopolight 300-037B (tope, F66); luces de costado/popa/remolque: modelo con COLREG/MED [NV: sin hoja en F66].',
 'C4_03_incendio': 'Simbolos: codigos A.1116(30)/A.952(23) segun F71; las FIGURAS no se obtuvieron (F72): dibujo esquematico [NV: reemplazar por los simbolos oficiales].',
 'C4_04_salvamento': 'Simbolos: codigos A.1116(30) (LSS/MES/EES) segun F71; FIGURAS esquematicas [NV: reemplazar por simbolos oficiales]. Sin simbolo en F71 = dibujo propio.'}
for f in sorted(glob.glob(os.path.join(SRC, 'C4_0*.dxf'))):
    base = os.path.basename(f)[:-4]
    doc = ezdxf.readfile(f); ms = doc.modelspace()
    bb = bbox.extents(ms); (x0, y0, _), (x1, y1, _) = bb.extmin, bb.extmax
    h = max((x1 - x0) / 400, 1.0)
    # franja de rotulo inferior
    ms.add_text('Proyecto Final - Lancha de practicos LOA 21 m - C4 Seguridad del equipo - Agente 5 (entregables) - [completar: alumna/legajo/fecha] - ' + base,
                height=h * 1.1, dxfattribs={'insert': (x0, y0 - 4 * h)})
    ms.add_text('NOTA [NV]: ' + NOTA[base], height=h * 1.0, dxfattribs={'insert': (x0, y0 - 6.5 * h), 'color': 1})
    doc.saveas(os.path.join(OUT, base + '.dxf'))
    bb = bbox.extents(doc.modelspace()); (x0, y0, _), (x1, y1, _) = bb.extmin, bb.extmax
    W, H = (x1 - x0), (y1 - y0)
    k = 420.0 / max(W, H)   # lado mayor 420 mm (A3)
    fig = plt.figure(figsize=(W * k / 25.4 * 1.0, H * k / 25.4 * 1.0)); ax = fig.add_axes([0.01, 0.01, 0.98, 0.98]); ax.set_axis_off()
    ctx = RenderContext(doc); Frontend(ctx, MatplotlibBackend(ax), config=Configuration(background_policy=BackgroundPolicy.WHITE, color_policy=ColorPolicy.COLOR, lineweight_scaling=0.6)).draw_layout(doc.modelspace(), finalize=True)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect('equal')
    fig.savefig(os.path.join(OUT, base + '.pdf'), facecolor='white')
    fig.savefig(os.path.join(OUT, base + '.png'), dpi=220, facecolor='white'); plt.close(fig)
    print(base, round(W), round(H))
