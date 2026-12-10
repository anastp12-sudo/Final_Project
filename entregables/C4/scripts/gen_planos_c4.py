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
 'C4_01_fondeo_amarre': 'v3.1 (Ord. 7/94 y 3/18): 1 ancla HHP 90 kg (APA >= 84,5 kg, 7/94 2.3.1 b) + 96,25 m cadena O12,5 GRADO 2 (3,7 kg/m, rotura 92 kN); Maxwell HWC3500 (F64): >= 2 kW o certificado PENDIENTE (7/94 3.1.4); remolque poliamida O24 BS >= 104 kN 72 m; 4 amarras O20 72 m. Un ancla: consulta a Prefectura. Certificados (7/94 Parte A 4) y de Sociedad Clasificadora PENDIENTES.',
 'C4_02_luces_marcas': 'COLREG 72 Anexo I (F65); luces Lopolight 300-037B (tope, F66); costado/popa/remolque: modelo con COLREG/MED [NV: sin hoja en F66]. L6 z 3,75 / L7 z 5,75 (A3-229): el cofre de CO2 no condiciona (esta a proa de L6, fuera del sector de popa). Remolque > 200 m: 3 luces de tope (Regla 24(a)(i)).',
 'C4_03_incendio': 'Simbolos: codigos A.1116(30)/A.952(23) segun F71; las FIGURAS no se obtuvieron (F72): dibujo esquematico [NV: reemplazar por los simbolos oficiales]. Aislacion A-60/A-30: 75,5 m2.',
 'C4_04_salvamento': 'Simbolos: codigos A.1116(30) (LSS/MES/EES) segun F71; FIGURAS esquematicas [NV]. Sin simbolo en F71 = dibujo propio. Tobogan/portillo a ambas bandas en vez de 2.a balsa: PROPUESTA a confirmar por la alumna. EPIRB en gabinete lateral (3/18 1.3.2); escalas 3,2 m.'}
# correcciones de texto de A7 (C4-V25, C4-V27) sobre el dibujo de A3: se aplican a los TEXT/MTEXT al copiar
def _fix(ms):
    for e in ms.query('TEXT MTEXT'):
        s = e.dxf.text if e.dxftype() == 'TEXT' else e.text
        n = s
        if s.startswith('Luz de popa L6 libre del cofre'): n = 'Luz de popa L6 a z 4,15 m (criterio conservador/de altura; cofre fuera del sector de popa, C4-V25)'
        elif s.startswith('L6 z 4.15 = 0.18 m sobre el cofre'): n = 'L6 z 4.15 (conservador, sin causa de cofre)'
        elif s.startswith('Remolcando, remolque > 200 m'): n = s + ' [> 200 m: 3 luces de tope, Regla 24(a)(i); cabo de 72 m no lo alcanza]'
        if n != s:
            if e.dxftype() == 'TEXT': e.dxf.text = n
            else: e.text = n
def _titulo(ms):
    """El rotulo de A3 trae un corchete de decisiones que lo alarga mas que el dibujo: se pasa a una segunda linea mas chica (misma informacion)."""
    for e in list(ms.query('TEXT')):
        s = e.dxf.text
        if s.startswith('PLANO C4-') and ' [' in s:
            i = s.index(' ['); x, y, _ = e.dxf.insert
            e.dxf.text = s[:i]
            ms.add_text(s[i + 1:], height=e.dxf.height * 0.42, dxfattribs={'insert': (x, y - e.dxf.height * 0.95), 'layer': e.dxf.layer})
for f in sorted(glob.glob(os.path.join(SRC, 'C4_0*.dxf'))):
    base = os.path.basename(f)[:-4]
    doc = ezdxf.readfile(f); ms = doc.modelspace()
    _fix(ms); _titulo(ms)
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
