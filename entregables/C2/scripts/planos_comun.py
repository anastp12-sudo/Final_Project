"""Utilidades de planos C2 (ezdxf). Modelo en mm reales; hoja con escala 1:ESC. Capas normalizadas."""
import math, os, ezdxf
from ezdxf.enums import TextEntityAlignment as TA
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, LinePolicy
CAPAS = {  # nombre: (color ACI, lineweight 1/100 mm, linetype)
    'CASCO': (5, 50, 'Continuous'), 'FLOTACION': (4, 25, 'Continuous'), 'MAMPAROS': (30, 35, 'Continuous'),
    'HELICE': (1, 35, 'Continuous'), 'EJE': (3, 35, 'Continuous'), 'ARBOTANTE': (6, 35, 'Continuous'), 'TIMON': (30, 25, 'Continuous'),
    'MOTOR': (2, 35, 'DASHED'), 'REDUCTOR': (2, 50, 'Continuous'), 'EQUIPOS': (3, 25, 'Continuous'), 'NIVELES': (8, 13, 'DASHDOT'),
    'PERSONAS': (6, 25, 'Continuous'), 'COTAS': (1, 13, 'Continuous'), 'TEXTO': (7, 18, 'Continuous'), 'MARCO': (7, 50, 'Continuous'),
    'TABLA': (7, 18, 'Continuous'), 'EJES_CL': (8, 13, 'DASHDOT'), 'TUNEL': (4, 35, 'Continuous'), 'ESTRUCT': (30, 25, 'Continuous')}
RGB = {'CASCO': (0, 0, 170), 'FLOTACION': (0, 120, 200), 'MAMPAROS': (160, 70, 0), 'HELICE': (200, 0, 0), 'EJE': (0, 130, 0), 'ARBOTANTE': (130, 0, 170),
       'TIMON': (220, 120, 0), 'MOTOR': (0, 90, 90), 'REDUCTOR': (0, 90, 90), 'EQUIPOS': (0, 120, 0), 'NIVELES': (110, 110, 110), 'PERSONAS': (190, 0, 190),
       'TUNEL': (0, 170, 190), 'ESTRUCT': (160, 70, 0), 'COTAS': (200, 0, 0), 'TEXTO': (0, 0, 0), 'MARCO': (0, 0, 0), 'TABLA': (0, 0, 0), 'EJES_CL': (110, 110, 110)}
AL = {'l': TA.MIDDLE_LEFT, 'c': TA.MIDDLE_CENTER, 'r': TA.MIDDLE_RIGHT, 'bl': TA.BOTTOM_LEFT, 'bc': TA.BOTTOM_CENTER, 'br': TA.BOTTOM_RIGHT, 'tl': TA.TOP_LEFT}

def nuevo(W, Hh, esc):
    doc = ezdxf.new('R2010', setup=True); doc.units = ezdxf.units.MM; doc.header['$LTSCALE'] = esc * 0.6
    for n, (c, lw, lt) in CAPAS.items():
        L = doc.layers.add(n, color=c, linetype=lt, lineweight=lw)
        if n in RGB: L.dxf.true_color = ezdxf.colors.rgb2int(RGB[n])
    return doc, doc.modelspace()

class Hoja:
    """W,H en mm de papel; coordenadas de modelo = papel * esc."""
    def __init__(s, W, Hh, esc):
        s.W, s.H, s.esc = W, Hh, esc; s.doc, s.m = nuevo(W, Hh, esc)
    def mm(s, v): return v * s.esc            # papel -> modelo
    def L(s, a, b, layer='TEXTO', **kw): return s.m.add_line((a[0], a[1]), (b[0], b[1]), dxfattribs=dict(layer=layer, **kw))
    def PL(s, pts, layer='CASCO', close=False, **kw): return s.m.add_lwpolyline([(p[0], p[1]) for p in pts], close=close, dxfattribs=dict(layer=layer, **kw))
    def C(s, c, r, layer='HELICE'): return s.m.add_circle((c[0], c[1]), r, dxfattribs=dict(layer=layer))
    def T(s, p, txt, h_mm=2.5, layer='TEXTO', al='l', rot=0):
        t = s.m.add_text(txt, height=s.mm(h_mm), dxfattribs=dict(layer=layer, rotation=rot)); t.set_placement((p[0], p[1]), align=AL[al]); return t
    def rect(s, x0, y0, x1, y1, layer='TEXTO', **kw): return s.PL([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], layer, True, **kw)
    def marco(s, m_mm=10):
        e = s.esc; s.rect(m_mm * e, m_mm * e, (s.W - m_mm) * e, (s.H - m_mm) * e, 'MARCO')
        s.rect(5 * e, 5 * e, (s.W - 5) * e, (s.H - 5) * e, 'MARCO', lineweight=13)
    def rotulo(s, titulo, nro, escala, hoja_n='1/1', notas=None, extra=None):
        e = s.esc; bw, bh = 185, 48; x1 = (s.W - 10) * e; y0 = 10 * e; x0 = x1 - bw * e; y1 = y0 + bh * e
        s.rect(x0, y0, x1, y1, 'TABLA')
        s.L((x0, y0 + 30 * e), (x1, y0 + 30 * e), 'TABLA'); s.L((x0, y0 + 15 * e), (x1, y0 + 15 * e), 'TABLA')
        s.L((x0 + 120 * e, y0), (x0 + 120 * e, y0 + 30 * e), 'TABLA'); s.L((x0 + 150 * e, y0), (x0 + 150 * e, y0 + 15 * e), 'TABLA')
        s.T((x0 + 3 * e, y1 - 3.5 * e), 'DEPARTAMENTO DE INGENIERIA NAVAL - PROYECTO FINAL - LANCHA DE PRACTICOS LOA 21 m', 2.2)
        s.T((x0 + 3 * e, y0 + 38 * e), titulo, 3.4, al='l'); s.T((x0 + 3 * e, y0 + 23 * e), 'Consigna C2 Diseno de Propulsion - Plano ' + nro, 2.8)
        s.T((x0 + 3 * e, y0 + 8 * e), 'Alumna: [completar]   Docente: [completar]', 2.2)
        s.T((x0 + 123 * e, y0 + 23 * e), 'Escala: ' + escala, 2.8)
        if escala.startswith('1:'):   # escala grafica: barra de 20 mm de papel, rotulada en metros reales
            N = int(escala[2:].split()[0]); xb = x0 + 160 * e; yb = y0 + 21 * e; Lr = 20 * N / 1000.0
            s.L((xb, yb), (xb + 20 * e, yb), 'TABLA'); [s.L((xb + k * 10 * e, yb), (xb + k * 10 * e, yb + 2 * e), 'TABLA') for k in range(3)]
            s.T((xb, yb + 4 * e), '0', 1.6, al='c'); s.T((xb + 20 * e, yb + 4 * e), f'{Lr:g} m'.replace('.', ','), 1.6, al='c'); s.T((x0 + 123 * e, y0 + 8 * e), 'Fecha: [completar]', 2.2)
        s.T((x0 + 153 * e, y0 + 8 * e), 'Hoja ' + hoja_n, 2.2); s.T((x0 + 3 * e, y0 + 16.6 * e - 0.0), '', 2)
        s.T((x0 + 123 * e, y0 + 33.5 * e), 'Dibujo: [completar]', 2.0)
        s.T((x0 + 3 * e, y0 + 3.6 * e), 'Unidades: mm. [NV] no verificado, [EST] estimado. Version v14: ejes paralelos + tunel (A3-179...199, A4-172...188).', 1.8)
        return x0, y0, x1, y1
    def guardar(s, base, solo_dxf=False):
        s.doc.saveas(base + '.dxf')
        if solo_dxf: return
        render(s.doc, s.W, s.H, s.esc, base)

def render(doc, W, Hh, esc, base, dpi=130):
    fig = plt.figure(figsize=(W / 25.4, Hh / 25.4)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_aspect('equal'); ax.axis('off')
    cfg = Configuration(lineweight_scaling=1.6, min_lineweight=0.1, line_policy=LinePolicy.ACCURATE)
    ctx = RenderContext(doc); be = MatplotlibBackend(ax)
    Frontend(ctx, be, config=cfg).draw_layout(doc.modelspace(), finalize=False)
    ax.set_xlim(0, W * esc); ax.set_ylim(0, Hh * esc); fig.patch.set_facecolor('white')
    fig.savefig(base + '.pdf', facecolor='white'); fig.savefig(base + '.png', dpi=dpi, facecolor='white', metadata=None); __import__('PIL.Image', fromlist=['x']).open(base + '.png').save(base + '.png', dpi=(dpi, dpi)); plt.close(fig)


def importar(h, path, ox, oy, skip_layers=('ALT_S1', 'C0_REF'), keep_text=lambda t: len(t) < 40, th_mm=2.4, layer_map=None):
    """Copia (A3, en mm de modelo) las entidades de un DXF de A3 a la hoja h, trasladadas (ox, oy) en mm de modelo; textos con altura de papel th_mm.
    No se copian las capas descartadas ni los textos largos (se vuelcan a cuadros del plano). Devuelve (xmin, ymin, xmax, ymax) del contenido copiado."""
    src = ezdxf.readfile(path); lm = layer_map or {}; xs, ys = [], []
    for e in src.modelspace():
        ly = lm.get(e.dxf.layer, e.dxf.layer)
        if e.dxf.layer in skip_layers: continue
        if ly not in h.doc.layers: ly = 'TEXTO'
        t = e.dxftype()
        if t == 'LINE':
            a, b = e.dxf.start, e.dxf.end; h.L((a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy), ly); xs += [a[0], b[0]]; ys += [a[1], b[1]]
        elif t == 'LWPOLYLINE':
            pts = [(p[0] + ox, p[1] + oy) for p in e.get_points('xy')]; h.PL(pts, ly, close=e.closed); xs += [p[0] - ox for p in pts]; ys += [p[1] - oy for p in pts]
        elif t == 'CIRCLE':
            c = e.dxf.center; h.C((c[0] + ox, c[1] + oy), e.dxf.radius, ly); xs += [c[0] - e.dxf.radius, c[0] + e.dxf.radius]; ys += [c[1] - e.dxf.radius, c[1] + e.dxf.radius]
        elif t == 'TEXT':
            if not keep_text(e.dxf.text) or not e.dxf.text.strip(): continue
            p = e.dxf.insert; h.T((p[0] + ox, p[1] + oy), e.dxf.text, th_mm, ly if ly in ('COTAS', 'TEXTO') else 'TEXTO', 'l')
    return (min(xs), min(ys), max(xs), max(ys))

def persona(h, x, y, alto=1750.0, layer='PERSONAS'):
    """Figura humana esquematica de 1,75 m con los pies en (x, y) (mm de modelo): escala humana."""
    r = alto * 0.065; cy = y + alto - r
    h.C((x, cy), r, layer); h.L((x, cy - r), (x, y + alto * 0.50), layer)
    h.L((x - alto * 0.2, y + alto * 0.80), (x + alto * 0.2, y + alto * 0.80), layer)
    h.L((x, y + alto * 0.50), (x - alto * 0.10, y), layer); h.L((x, y + alto * 0.50), (x + alto * 0.10, y), layer)
    h.T((x + alto * 0.28, y + alto * 0.55), 'persona 1,75 m', 2.2, layer, 'l')

def cuadro(h, x0_mm, ytop_mm, anchos, filas, rh=7.0, th=2.4):
    """Tabla en papel (mm): anchos de columna, filas (la primera es encabezado)."""
    e = h.esc; W = sum(anchos); n = len(filas)
    h.rect(x0_mm * e, (ytop_mm - rh * n) * e, (x0_mm + W) * e, ytop_mm * e, 'TABLA')
    for i, f in enumerate(filas):
        yy = ytop_mm - (i + 0.62) * rh; x = x0_mm
        for j, t in enumerate(f): h.T(((x + 1.5) * e, yy * e), t, th, 'TEXTO', 'l'); x += anchos[j]
        if i: h.L((x0_mm * e, (ytop_mm - i * rh) * e), ((x0_mm + W) * e, (ytop_mm - i * rh) * e), 'TABLA', lineweight=35 if i == 1 else 13)
    x = x0_mm
    for a in anchos[:-1]:
        x += a; h.L((x * e, ytop_mm * e), (x * e, (ytop_mm - rh * n) * e), 'TABLA')
