#!/usr/bin/env python3
"""Planos C5 (Agente 5): toma los DXF de calculos/agente3/salida_c5/ (A3, v2 ratificada con A4), reposiciona rotulos superpuestos
(C5_02, C5_04), agrega el rotulo de entrega y las notas [NV], y exporta .dxf, .pdf (vectorial) y .png (220 dpi) en entregables/C5/planos/."""
import os, glob
import ezdxf
from ezdxf import bbox
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, BackgroundPolicy, ColorPolicy
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SRC = os.path.join(RAIZ, 'calculos', 'agente3', 'salida_c5'); OUT = os.path.join(RAIZ, 'entregables', 'C5', 'planos')
os.makedirs(OUT, exist_ok=True)
NOTA = {
 'C5_01_combustible': 'Simbologia ISO 10628-2/14617 simplificada [NV: simbologia de catedra no disponible]. Fichas D16 MH (caudal de alimentacion/retorno, depresion maxima) y valvulas de cierre rapido [NV]. Ord. 1/20, 3/05, 8/99, MARPOL y ABS HSC Parte 4 [NV]. Sin tanque diario (A3-232/A4-224). Cruces L_X/F_X sobre el escape a z 2,26 (A3-253).',
 'C5_02_refrigeracion': 'Calor cedido 375 kW por motor [EST +-25 %]; ficha D16 MH / ZF 2050 A [NV]. Escape humedo DN250 a |y| 1,00 z 2,00 con silenciador waterlift en E1 y boca z 2,90; contrapresion a ralenti 4,8-9,6 kPa sin margen demostrado (ficha D16 [NV]). Altura de boca: decide la alumna. Descargas del espejo: 2 x DN100. Alarma TSH/FSL en el codo mezclador.',
 'C5_03_lubricacion': 'Volumenes de carter 50 + 8 L y ZF 20 L [EST; fichas NV]. Descarga de aceite usado a tierra (MARPOL Anexo I [NV]). L_X cruza sobre el escape a z 2,26 sin juntas. Simbologia de catedra [NV].',
 'C5_04_achique_lastre_incendio': 'Cierre C5 v3.2 (opcion convencional pedida por la alumna): incendio con 2 motobombas diesel autonomas BI1 (E1) y BI2 (E5), 25 m3/h a 400 kPa [EST; fichas NV; motor 7-8 kW pendiente de ficha]; 250 kPa en lanza = criterio de A4, no HSC 7.7.5; BA1+BA2 = 32 m3/h = 66 % de la rotura DN100 (48,2 m3/h): no la igualan; achique con 2 bombas electricas 24 V de 16 m3/h sin toma de fuerza; colector de cubierta con 2 valvulas aisladoras (x 7,6 y 12). Ord. 1/20, 3/05 (incendio), 8/99 (inundacion), MARPOL, ABS HSC Parte 4 [NV].'}
# reposicionado de rotulos superpuestos: (prefijo del texto) -> nueva posicion (x, y) en unidades de dibujo (mm de lamina); v3.2: A3 ya reviso los rotulos, se mueve solo lo que se detecte superpuesto
MOVER = {}
def _mover(ms, base):
    n = 0
    for e in ms.query('TEXT'):
        for pref, (x, y) in MOVER.get(base, {}).items():
            if e.dxf.text.startswith(pref):
                e.dxf.halign = 0; e.dxf.valign = 0; e.dxf.insert = (x, y, 0); n += 1; e.dxf.discard('align_point')
    return n
for f in sorted(glob.glob(os.path.join(SRC, 'C5_0*.dxf'))):
    base = os.path.basename(f)[:-4]
    doc = ezdxf.readfile(f); ms = doc.modelspace()
    nm = _mover(ms, base)
    bb = bbox.extents(ms); (x0, y0, _), (x1, y1, _) = bb.extmin, bb.extmax
    h = max((x1 - x0) / 400, 1.0)
    ms.add_text('Proyecto Final - Lancha de practicos LOA 21 m - C5 Sistemas auxiliares de maquinas - Agente 5 (entregables) - [completar: alumna/legajo/fecha] - ' + base,
                height=h * 1.1, dxfattribs={'insert': (x0, y0 - 4 * h)})
    ms.add_text('NOTA [NV]: ' + NOTA[base], height=h * 0.9, dxfattribs={'insert': (x0, y0 - 6.5 * h), 'color': 1})
    doc.saveas(os.path.join(OUT, base + '.dxf'))
    bb = bbox.extents(doc.modelspace()); (x0, y0, _), (x1, y1, _) = bb.extmin, bb.extmax
    W, H = (x1 - x0), (y1 - y0); k = 420.0 / max(W, H)
    fig = plt.figure(figsize=(W * k / 25.4, H * k / 25.4)); ax = fig.add_axes([0.01, 0.01, 0.98, 0.98]); ax.set_axis_off()
    ctx = RenderContext(doc); Frontend(ctx, MatplotlibBackend(ax), config=Configuration(background_policy=BackgroundPolicy.WHITE, color_policy=ColorPolicy.COLOR, lineweight_scaling=0.6)).draw_layout(doc.modelspace(), finalize=True)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect('equal')
    fig.savefig(os.path.join(OUT, base + '.pdf'), facecolor='white'); fig.savefig(os.path.join(OUT, base + '.png'), dpi=220, facecolor='white'); plt.close(fig)
    print(base, round(W), round(H), 'textos movidos', nm)
