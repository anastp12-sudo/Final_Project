"""Utilidades comunes para los planos C0 (ezdxf).
Modelo en mm REALES (1 m = 1000 u). Hoja a escala 1:50: 1 mm de papel = 50 u de modelo (1 m = 20 mm de papel).
Texto y rótulos se dimensionan en mm de papel (x ESC)."""
import sys, math, os
import numpy as np
import ezdxf
from ezdxf.enums import TextEntityAlignment as TA
sys.path.insert(0, '/home/claude/Final_Project/calculos/agente3')
from casco import Casco
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from sanea_plano import san

ESC = 50.0
FUENTE = 'Standard'
ALIGN = {'L': TA.BOTTOM_LEFT, 'C': TA.BOTTOM_CENTER, 'R': TA.BOTTOM_RIGHT,
         'ML': TA.MIDDLE_LEFT, 'MC': TA.MIDDLE_CENTER, 'MR': TA.MIDDLE_RIGHT,
         'TL': TA.TOP_LEFT, 'TC': TA.TOP_CENTER, 'TR': TA.TOP_RIGHT}

# capa: (color ACI, lineweight 1/100 mm, linetype)
CAPAS = {
    'CASCO':      (5, 50, 'Continuous'),
    'ESTRUCTURA': (30, 35, 'Continuous'),
    'EQUIPOS':    (3, 25, 'Continuous'),
    'TANQUES':    (140, 25, 'Continuous'),
    'COTAS':      (1, 13, 'Continuous'),
    'TEXTO':      (7, 18, 'Continuous'),
    'PERSONAS':   (6, 25, 'Continuous'),
    'EJES':       (8, 13, 'DASHDOT'),
    'MARCO':      (7, 50, 'Continuous'),
    'CUADERNAS':  (8, 9, 'Continuous'),
    'LINEAS_AGUA':(84, 25, 'Continuous'),
    'BUTTOCKS':   (1, 25, 'Continuous'),
    'TABLA':      (7, 18, 'Continuous'),
    'ESCALERAS':  (40, 35, 'Continuous'),
    'SEGURIDAD':  (2, 35, 'Continuous'),
    'TUNEL':      (4, 50, 'Continuous'),
}

RGB = {'CASCO': (0, 0, 170), 'ESTRUCTURA': (160, 70, 0), 'EQUIPOS': (0, 120, 0), 'TANQUES': (0, 110, 175), 'COTAS': (200, 0, 0),
       'PERSONAS': (190, 0, 190), 'ESCALERAS': (120, 85, 0), 'SEGURIDAD': (190, 0, 90), 'TUNEL': (0, 150, 150), 'LINEAS_AGUA': (0, 130, 60), 'BUTTOCKS': (210, 40, 40),
       'EJES': (110, 110, 110), 'CUADERNAS': (150, 150, 150)}

def nuevo_doc():
    doc = ezdxf.new('R2010', setup=True)
    doc.units = ezdxf.units.MM
    doc.header['$LTSCALE'] = 40.0
    for n, (c, lw, lt) in CAPAS.items():
        L = doc.layers.add(n, color=c, linetype=lt, lineweight=lw)
        if n in RGB: L.dxf.true_color = ezdxf.colors.rgb2int(RGB[n])
    return doc, doc.modelspace()

class V:
    """Vista: origen (papel, mm) y mapeo metros -> modelo."""
    def __init__(s, msp, px, py, flip=False):
        s.m = msp; s.ox = px * ESC; s.oy = py * ESC
    def P(s, a, b):
        return (s.ox + a * 1000.0, s.oy + b * 1000.0)
    def line(s, a1, b1, a2, b2, layer='CASCO', lt=None, lw=None, color=None):
        at = {'layer': layer}
        if lt: at['linetype'] = lt
        if lw: at['lineweight'] = lw
        if color: at['color'] = color
        return s.m.add_line(s.P(a1, b1), s.P(a2, b2), dxfattribs=at)
    def poly(s, pts, layer='CASCO', close=False, lt=None, lw=None, color=None):
        pts = [s.P(a, b) for a, b in pts]
        at = {'layer': layer}
        if lt: at['linetype'] = lt
        if lw: at['lineweight'] = lw
        if color: at['color'] = color
        return s.m.add_lwpolyline(pts, close=close, dxfattribs=at)
    def rect(s, a0, b0, a1, b1, layer='CASCO', lt=None, lw=None, color=None):
        return s.poly([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], layer, True, lt, lw, color)
    def circle(s, a, b, r, layer='CASCO', lt=None, lw=None):
        at = {'layer': layer}
        if lt: at['linetype'] = lt
        if lw: at['lineweight'] = lw
        return s.m.add_circle(s.P(a, b), r * 1000.0, dxfattribs=at)
    def text(s, a, b, txt, h=2.5, layer='TEXTO', al='L', rot=0, color=None):
        at = {'layer': layer, 'style': FUENTE}
        if color: at['color'] = color
        txt = san(txt)
        t = s.m.add_text(txt, height=h * ESC, dxfattribs=at)
        t.set_placement(s.P(a, b), align=ALIGN[al])
        if rot: t.dxf.rotation = rot
        return t
    def hatch_lines(s, a0, b0, a1, b1, paso=0.15, layer='ESTRUCTURA', color=None):
        """Rayado a 45 grados dentro de un rectángulo (líneas)."""
        w, h = a1 - a0, b1 - b0
        k = -h
        while k < w:
            xs, ys = a0 + max(k, 0), b0 + max(-k, 0)
            xe, ye = a0 + min(k + h, w), b0 + min(h, w - k)
            if xe > xs: s.line(xs, ys, xe, ye, layer, lw=9, color=color)
            k += paso

def paper(msp, px, py, txt, h=2.5, layer='TEXTO', al='L', rot=0):
    """texto en coordenadas de papel (mm)"""
    txt = san(txt)
    t = msp.add_text(txt, height=h * ESC, dxfattribs={'layer': layer, 'style': FUENTE})
    t.set_placement((px * ESC, py * ESC), align=ALIGN[al])
    if rot: t.dxf.rotation = rot
    return t

def paper_line(msp, x1, y1, x2, y2, layer='MARCO', lw=None, lt=None):
    at = {'layer': layer}
    if lw: at['lineweight'] = lw
    if lt: at['linetype'] = lt
    return msp.add_line((x1 * ESC, y1 * ESC), (x2 * ESC, y2 * ESC), dxfattribs=at)

def paper_rect(msp, x0, y0, x1, y1, layer='MARCO', lw=None):
    at = {'layer': layer}
    if lw: at['lineweight'] = lw
    return msp.add_lwpolyline([(x0*ESC, y0*ESC), (x1*ESC, y0*ESC), (x1*ESC, y1*ESC), (x0*ESC, y1*ESC)], close=True, dxfattribs=at)

def marco(msp, W, H, borde=10):
    paper_rect(msp, 0, 0, W, H, 'MARCO', 25)
    paper_rect(msp, borde, borde, W - 5, H - 5, 'MARCO', 70)

def rotulo(msp, x1, y0, titulo, subt, num, escala='1:50', rev='v14 (C0 FINAL)', fecha='2026-12-09', w=180, h=62, hoja=''):
    """Rótulo con esquina inferior derecha en (x1, y0)."""
    x0 = x1 - w; y1 = y0 + h
    paper_rect(msp, x0, y0, x1, y1, 'MARCO', 50)
    paper_line(msp, x0, y0 + 36, x1, y0 + 36, 'MARCO', 25)
    paper_line(msp, x0, y0 + 24, x1, y0 + 24, 'MARCO', 25)
    paper_line(msp, x0, y0 + 12, x1, y0 + 12, 'MARCO', 25)
    paper_line(msp, x0 + 90, y0, x0 + 90, y0 + 36, 'MARCO', 25)
    paper(msp, x0 + 3, y1 - 8, titulo, 5, 'TEXTO')
    paper(msp, x0 + 3, y1 - 15, subt, 3.2, 'TEXTO')
    paper(msp, x0 + 3, y1 - 21, 'Proyecto final - Ingeniería Naval (Opción B, LOA 21 m)', 2.6, 'TEXTO')
    paper(msp, x0 + 3, y0 + 29, 'ESCALA: ' + escala, 3.2, 'TEXTO')
    paper(msp, x0 + 3, y0 + 17, 'FECHA: ' + fecha, 3.0, 'TEXTO')
    paper(msp, x0 + 3, y0 + 4, 'UNIDADES: m (cotas en mm donde se indica)', 2.4, 'TEXTO')
    paper(msp, x0 + 93, y0 + 29, 'REV.: ' + rev, 2.8, 'TEXTO')
    paper(msp, x0 + 93, y0 + 17, 'PLANO N°: ' + num + ('   ' + hoja if hoja else ''), 2.8, 'TEXTO')
    paper(msp, x0 + 93, y0 + 4, 'Dibujó: [completar]', 2.4, 'TEXTO')

def barra_escala(msp, px, py):
    """Barra gráfica de escala 1:50 (0-5 m)."""
    for i in range(5):
        x0 = px + i * 20
        paper_rect(msp, x0, py, x0 + 20, py + 2, 'TEXTO', 18)
        if i % 2 == 0:
            msp.add_solid([(x0*ESC, py*ESC), ((x0+20)*ESC, py*ESC), (x0*ESC, (py+2)*ESC), ((x0+20)*ESC, (py+2)*ESC)],
                          dxfattribs={'layer': 'TEXTO'})
        paper(msp, x0, py + 3, str(i), 2.2, 'TEXTO', 'C')
    paper(msp, px + 100, py + 3, '5 m', 2.2, 'TEXTO', 'C')
    paper(msp, px, py - 4, 'ESCALA GRÁFICA 1:50', 2.2, 'TEXTO')

DPI_PNG = 220   # R-11: PNG >= 200 dpi (la hoja A1 a 220 dpi = 7285 x 5146 px)

def exportar(doc, base, W, H, dpi_png=DPI_PNG, recortes=None):
    """Guarda .dxf, .pdf (hoja W x H mm a escala 1:50) y .png a >= 200 dpi.
    recortes: {nombre: (x0, y0, x1, y1)} en mm de papel (origen abajo-izquierda) -> PNG por vista en planos/vistas/."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from ezdxf.addons.drawing import RenderContext, Frontend
    from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
    from ezdxf.addons.drawing.properties import LayoutProperties
    from ezdxf.addons.drawing.config import Configuration, LineweightPolicy
    doc.saveas(base + '.dxf')
    fig = plt.figure(figsize=(W / 25.4, H / 25.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W * ESC); ax.set_ylim(0, H * ESC); ax.set_aspect('equal'); ax.axis('off')
    ctx = RenderContext(doc)
    msp = doc.modelspace()
    lp = LayoutProperties.from_layout(msp); lp.set_colors('#FFFFFF')
    cfg = Configuration(lineweight_scaling=1.0, min_lineweight=0.3, line_policy=ezdxf.addons.drawing.config.LinePolicy.ACCURATE)
    Frontend(ctx, MatplotlibBackend(ax), config=cfg).draw_layout(msp, layout_properties=lp, finalize=False)
    fig.savefig(base + '.pdf', facecolor='white')
    fig.savefig(base + '.png', dpi=dpi_png, facecolor='white')
    plt.close(fig)
    if recortes:
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        im = Image.open(base + '.png')
        vd = os.path.join(os.path.dirname(base), 'vistas'); os.makedirs(vd, exist_ok=True)
        k = dpi_png / 25.4
        for nm, (x0, y0, x1, y1) in recortes.items():
            box = (int(x0 * k), int((H - y1) * k), int(x1 * k), int((H - y0) * k))
            im.crop(box).save(os.path.join(vd, os.path.basename(base) + '_' + nm + '.png'))

# ------------------------------------------------------------------ figura humana 1,75 m
def persona_perfil(v, x, z, h=1.75, mirar=1, sentado=False):
    k = h / 1.75
    d = mirar
    if not sentado:
        v.circle(x, z + 1.64 * k, 0.105 * k, 'PERSONAS')
        v.poly([(x, z + 1.535*k), (x, z + 0.95*k)], 'PERSONAS')            # tronco
        v.poly([(x, z + 1.45*k), (x + d*0.22*k, z + 1.15*k), (x + d*0.28*k, z + 0.95*k)], 'PERSONAS')  # brazo
        v.poly([(x, z + 0.95*k), (x - d*0.05*k, z + 0.5*k), (x - d*0.08*k, z)], 'PERSONAS')
        v.poly([(x, z + 0.95*k), (x + d*0.08*k, z + 0.5*k), (x + d*0.12*k, z)], 'PERSONAS')
        v.line(x - d*0.08*k, z, x + d*0.02*k, z, 'PERSONAS')
        v.line(x + d*0.12*k, z, x + d*0.22*k, z, 'PERSONAS')
        v.line(x, z + 1.75*k, x, z + 1.75*k + 0.0001, 'PERSONAS')
    else:  # sentado (altura de ojos ~1,15 m sobre el piso)
        v.circle(x, z + 1.28*k, 0.105*k, 'PERSONAS')
        v.poly([(x, z + 1.17*k), (x, z + 0.50*k)], 'PERSONAS')
        v.poly([(x, z + 1.05*k), (x + d*0.25*k, z + 0.8*k), (x + d*0.35*k, z + 0.62*k)], 'PERSONAS')
        v.poly([(x, z + 0.50*k), (x + d*0.45*k, z + 0.5*k), (x + d*0.5*k, z)], 'PERSONAS')
        v.line(x + d*0.5*k, z, x + d*0.62*k, z, 'PERSONAS')

def persona_agachada(v, x, z, mirar=1, h=1.40):
    """Persona de 1,75 m caminando agachada (altura total ~1,40 m) en locales de altura libre < 1,75 m."""
    d = mirar
    v.circle(x + d*0.50, z + 1.30, 0.105, 'PERSONAS')
    v.poly([(x + d*0.12, z + 0.88), (x + d*0.42, z + 1.18)], 'PERSONAS')                       # tronco inclinado
    v.poly([(x + d*0.38, z + 1.12), (x + d*0.58, z + 0.90), (x + d*0.55, z + 0.70)], 'PERSONAS')  # brazo
    v.poly([(x + d*0.12, z + 0.88), (x + d*0.35, z + 0.48), (x + d*0.10, z)], 'PERSONAS')       # pierna flexionada
    v.poly([(x + d*0.12, z + 0.88), (x - d*0.06, z + 0.45), (x - d*0.10, z)], 'PERSONAS')
    v.line(x + d*0.10, z, x + d*0.24, z, 'PERSONAS'); v.line(x - d*0.10, z, x + d*0.04, z, 'PERSONAS')

def persona_planta(v, x, y, rot=0.0):
    """Hombros (0,45 x 0,22) + cabeza, vista en planta."""
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    pts = []
    for t in np.linspace(0, 2*math.pi, 25):
        a, b = 0.225*math.cos(t), 0.11*math.sin(t)
        pts.append((x + a*c - b*s, y + a*s + b*c))
    v.poly(pts, 'PERSONAS', True)
    v.circle(x, y, 0.09, 'PERSONAS')

# ------------------------------------------------------------------ cotas manuales
def cota_h(v, a1, a2, b, txt, off=0.0, h=2.0, ext=None):
    """Cota horizontal entre a1 y a2 (m) dibujada a altura b+off con líneas de extensión desde b."""
    yy = b + off
    sg = 1 if off >= 0 else -1
    if off != 0:
        v.line(a1, b + sg*0.05, a1, yy + sg*0.08, 'COTAS')
        v.line(a2, b + sg*0.05, a2, yy + sg*0.08, 'COTAS')
    v.line(a1, yy, a2, yy, 'COTAS')
    for a in (a1, a2):
        v.line(a - 0.06, yy - 0.06, a + 0.06, yy + 0.06, 'COTAS', lw=25)
    v.text((a1 + a2) / 2, yy + 0.06, txt, h, 'COTAS', 'C')

def cota_v(v, b1, b2, a, txt, off=0.0, h=2.0, ext=None):
    xx = a + off
    sg = 1 if off >= 0 else -1
    if off != 0:
        v.line(a + sg*0.05, b1, xx + sg*0.08, b1, 'COTAS')
        v.line(a + sg*0.05, b2, xx + sg*0.08, b2, 'COTAS')
    v.line(xx, b1, xx, b2, 'COTAS')
    for b in (b1, b2):
        v.line(xx - 0.06, b - 0.06, xx + 0.06, b + 0.06, 'COTAS', lw=25)
    v.text(xx - 0.06 * sg, (b1 + b2) / 2, txt, h, 'COTAS', 'C' if False else ('R' if sg > 0 else 'L'), rot=90)

def triangulo_nivel(v, a, b, txt, h=2.0, lado=1):
    """Símbolo de nivel: triángulo + texto."""
    v.poly([(a, b), (a - 0.09, b + 0.16), (a + 0.09, b + 0.16)], 'COTAS', True)
    v.line(a, b, a + lado * 0.9, b, 'COTAS')
    v.text(a + lado * 0.95, b + 0.04, txt, h, 'COTAS', 'L' if lado > 0 else 'R')

def zig(cs, arr):
    return np.interp(arr, cs[0], cs[1])

# ------------------------------------------------------------------ tunel de helice v14 (vacio local restado del casco; calculos/agente3/c0_v14.py, solo lectura)
def tunel_v14():
    """Devuelve (CT, parametros). Importa c0_v14 sin escribir bytecode en calculos/."""
    sys.dont_write_bytecode = True
    import c0_v14 as V
    return V

def dibuja_tunel_perfil(v, V, lado_y=None):
    """Perfil longitudinal: techo (cielo) del tunel en y = 1,10 (linea llena), tramo plano hasta x_full y rampa a alfa 12 gr hasta que corta el fondo;
    disco de helice D 1,00 (linea de trazos) en x 1,30."""
    t = V.CT.tun
    xs_ = np.arange(t.x0, V.CT.x_fin() + 0.001, 0.02)
    v.poly([(float(x), float(t.crown_z(x))) for x in xs_], 'TUNEL', lw=50)
    zh = V.HUB
    v.line(V.X_HUB, zh - V.D_PROP / 2, V.X_HUB, zh + V.D_PROP / 2, 'EQUIPOS', lw=90)
    return float(xs_[-1])

def dibuja_tunel_planta(v, V, lados=(1, -1)):
    """Planta: contorno del vacio del tunel en el fondo (y_min e y_max de cada seccion), ambas bandas."""
    CT_ = V.CT; xs_ = np.arange(CT_.tun.x0, CT_.x_fin(), 0.05)
    for lado in lados:
        lo, hi = [], []
        for x in xs_:
            q = CT_.vacio_poly(float(x), lado)
            if len(q) < 3: continue
            lo.append((float(x), float(q[:, 0].min()))); hi.append((float(x), float(q[:, 0].max())))
        pts = lo + hi[::-1]
        if len(pts) > 3: v.poly(pts, 'TUNEL', close=True, lw=35)
