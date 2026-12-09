"""Datos y biblioteca de dibujo comunes para los planos de C3 (Agente 5).
Lee SOLO datos canonicos de A4 (c3_salida v14.1) y de A3 (casco.py, arreglo_general.json) en modo lectura.
Convenciones: x desde el espejo (+proa), y + estribor, z desde la linea base; cuaderna #n en x = 0,5 n m; unidades mm en los DXF."""
import os, sys, csv, json, math, re
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
A3 = os.path.join(RAIZ, 'calculos', 'agente3'); A4 = os.path.join(RAIZ, 'calculos', 'agente4', 'c3_salida')
OUT_PL = os.path.join(RAIZ, 'entregables', 'C3', 'planos'); OUT_CU = os.path.join(RAIZ, 'entregables', 'C3', 'cuaderno_soldadura')
sys.path.insert(0, A3)
import casco as C
import ezdxf
from ezdxf.enums import TextEntityAlignment as TA
cs = C.Casco()
zk = lambda x: float(cs.zk(x)); zc = lambda x: float(cs.zc(x)); hc = lambda x: float(cs.hc(x))
hd = lambda x: float(cs.hd(x)); zd = lambda x: float(cs.zd(x)); cb = lambda x: float(cs.comb(x))
XTOP = float(cs.x_top)
ARR = json.load(open(os.path.join(A3, 'salida_c04', 'arreglo_general.json')))
ARR3 = json.load(open(os.path.join(A3, 'salida_c3', 'c3_200_arreglo.json')))
def rd(p):
    return list(csv.DictReader(open(p, encoding='utf-8')))
ZONAS = rd(os.path.join(A4, 'c3_valores_canonicos_zonas.csv'))
MIEM = rd(os.path.join(A4, 'c3_abs_miembros.csv'))
UNIONES = rd(os.path.join(A4, 'c3_cuaderno_uniones.csv'))

def aplicar_U20(rows):
    """U20 (orejeta de izado): la regla (3-2-13/1.5 con C = 0,50 DC) da w = 5,5 mm, pero la verificacion por tension de garganta exige w >= 8 mm: se adopta w = 8 mm (a = 0,7 w = 5,6 mm)."""
    for u in rows:
        if u['id'] == 'U20':
            u['soldadura_adoptada'] = 'doble continuo (DC), w 8 mm (exige la tensión de garganta; la fórmula de la regla da 5,5 mm)'
            u['w_pierna_mm'] = '8'; u['a_garganta_mm'] = '5.6'
            u['simbolo_regla_(3-2-13_Fig1)'] = 'w 8 (t = 5.6), ambos lados, DC'
            u['simbolo_ISO2553'] = 'z8 (a5.6) ambos lados, continuo'
            u['ref_regla'] = '[no tratado por la regla]: 3-2-13/Tabla 1 End Attachments 0.50 DC (w 5.5 mm) como cota inferior; verificado por tension de garganta (informe, 10.3)'
            u['nota'] = 'w >= 8 mm adoptado (tension de garganta 33 <= 36 N/mm2 con base 150 mm; informe 10.3); el minimo de la formula (5,5 mm) no alcanza'
    return rows
UNIONES = aplicar_U20(UNIONES)
ZX = {'E1': (0, 2), 'E2': (2, 5.5), 'E3': (5.5, 10), 'E4': (10, 14), 'E5a': (14, 16), 'E5b': (16, 18), 'E6': (18, 20.89)}
ZD = {z['zona']: z for z in ZONAS}
def zona(x):
    for k, (a, b) in ZX.items():
        if a <= x < b: return k
    return 'E6'
def esc(x, campo): return ZD[zona(x)][campo]
def fm(v, n=0):
    s = f'{v:,.{n}f}'.replace(',', 'X').replace('.', ',').replace('X', ' ')
    return s
BH = {4: 'BH1', 11: 'BH2', 20: 'BH3', 28: 'BH4', 36: 'BH5'}; BU = {2, 12, 14, 16, 18}
FR = [(f['n'], f['x'], f['tipo'], f['mamp']) for f in ARR3['frames']]
if not any(abs(f[0] - 3.5) < 1e-6 for f in FR): FR.append((3.5, 1.75, 'VL', ''))
FR.sort(key=lambda f: f[1])
LONG = ARR3['longitudinales']

# -------------------------------------------------------------- perfiles
def parse_perfil(s):
    s = s.strip()
    m = re.match(r'^T(\d+)x(\d+(?:\.\d+)?)\+(\d+)x(\d+(?:\.\d+)?)$', s)
    if m: return ('T',) + tuple(float(v) for v in m.groups())
    m = re.match(r'^L(\d+)x(\d+)x(\d+(?:\.\d+)?)$', s)
    if m: return ('L',) + tuple(float(v) for v in m.groups())
    m = re.match(r'^FB(\d+)x(\d+(?:\.\d+)?)$', s)
    if m: return ('FB',) + tuple(float(v) for v in m.groups())
    return None

# -------------------------------------------------------------- hoja de dibujo
LAYERS = {'C3-CASCO': (0, 0, 0), 'C3-CUADERNAS': (0, 110, 50), 'C3-LONGITUDINALES': (0, 90, 160), 'C3-VARENGAS-VAGRAS': (190, 30, 30), 'C3-MAMPAROS': (110, 40, 150),
          'C3-BANCADAS': (200, 90, 0), 'C3-TUNEL': (120, 80, 20), 'C3-EQUIPOS': (110, 110, 110), 'C3-COTAS': (20, 20, 20), 'C3-TEXTO': (0, 0, 0), 'C3-SIMBOLOS': (0, 0, 0),
          'C3-NIVELES': (90, 90, 90), 'C3-EJES': (160, 0, 0), 'C3-SOLDADURA': (170, 60, 0), 'C3-ROTULO': (0, 0, 0), 'C3-NUMERACION': (0, 110, 50), 'C3-TANQUES': (0, 120, 160)}
def aci_cercano(rgb):
    """indice ACI (10..249) mas cercano al RGB pedido (el render de ezdxf aclara los true_color de capa)"""
    if sum(rgb) < 40: return 7
    best, bd = 7, 1e9
    for i in range(10, 250):
        r, g, b = ezdxf.colors.DXF_DEFAULT_COLORS[i] >> 16 & 255, ezdxf.colors.DXF_DEFAULT_COLORS[i] >> 8 & 255, ezdxf.colors.DXF_DEFAULT_COLORS[i] & 255
        d = (r - rgb[0]) ** 2 + (g - rgb[1]) ** 2 + (b - rgb[2]) ** 2
        if d < bd: best, bd = i, d
    return best
class Hoja:
    """Hoja de dibujo en espacio modelo (mm reales). Hoja de W x H mm de papel a escala 1:S: el marco se dibuja en coordenadas modelo.
    p(x,y): coordenadas de dibujo (mm modelo). Origen de la hoja = (ox, oy) (esquina inferior izquierda del marco)."""
    def __init__(s, nombre, W, H, S, titulo, plano_id, ox=0.0, oy=0.0):
        s.nombre, s.W, s.H, s.S, s.ox, s.oy = nombre, W, H, S, ox, oy
        s.doc = ezdxf.new('R2010', setup=True); s.doc.units = 4; s.ms = s.doc.modelspace()
        for k, c in LAYERS.items(): s.doc.layers.add(k, color=aci_cercano(c))
        for k in ('C3-EJES', 'C3-NIVELES'): s.doc.layers.get(k).dxf.linetype = 'CENTER' if k == 'C3-EJES' else 'DASHED'
        s.titulo, s.plano_id = titulo, plano_id
    # papel -> modelo
    def pm(s, v): return v * s.S
    def line(s, a, b, layer='C3-CASCO', lw=None, lt=None):
        e = s.ms.add_line(a, b, dxfattribs={'layer': layer}); 
        if lw: e.dxf.lineweight = lw
        if lt: e.dxf.linetype = lt
        return e
    def poly(s, pts, layer='C3-CASCO', close=False, lw=None, lt=None):
        e = s.ms.add_lwpolyline(pts, close=close, dxfattribs={'layer': layer})
        if lw: e.dxf.lineweight = lw
        if lt: e.dxf.linetype = lt
        return e
    def circ(s, c, r, layer='C3-CASCO', lw=None):
        e = s.ms.add_circle(c, r, dxfattribs={'layer': layer}); 
        if lw: e.dxf.lineweight = lw
        return e
    def arc(s, c, r, a0, a1, layer='C3-CASCO', lw=None):
        e = s.ms.add_arc(c, r, a0, a1, dxfattribs={'layer': layer})
        if lw: e.dxf.lineweight = lw
        return e
    def text(s, p, t, h=2.5, layer='C3-TEXTO', ha='L', rot=0, color=None):
        al = {'L': TA.MIDDLE_LEFT, 'C': TA.MIDDLE_CENTER, 'R': TA.MIDDLE_RIGHT}[ha]
        e = s.ms.add_text(t, height=s.pm(h), rotation=rot, dxfattribs={'layer': layer}); e.set_placement(p, align=al)
        if color: e.dxf.color = color
        return e
    def mtext(s, p, lines, h=2.5, layer='C3-TEXTO', ha='L', dy=1.5):
        for i, t in enumerate(lines): s.text((p[0], p[1] - i * s.pm(h * dy)), t, h, layer, ha)
    def hatch_rect(s, x0, y0, x1, y1, layer='C3-VARENGAS-VAGRAS', color=None):
        h = s.ms.add_hatch(color=color or 7, dxfattribs={'layer': layer}); h.paths.add_polyline_path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], is_closed=True)
        return h
    def solid(s, pts, layer='C3-VARENGAS-VAGRAS', color=None):
        h = s.ms.add_hatch(color=color or 7, dxfattribs={'layer': layer}); h.paths.add_polyline_path(pts, is_closed=True); return h
    # cotas manuales (lineas de cota con marcas a 45 grados)
    def _tick(s, p, d=None):
        k = s.pm(1.2); s.line((p[0] - k, p[1] - k), (p[0] + k, p[1] + k), 'C3-COTAS')
    def dim_h(s, a, b, yline, txt, off_ext=1.0, h=2.2, above=True):
        """cota horizontal: a=(x,y) b=(x,y) puntos medidos; yline = y de la linea de cota (modelo)"""
        for p in (a, b):
            sgn = 1 if yline >= p[1] else -1
            s.line((p[0], p[1] + sgn * s.pm(0.8)), (p[0], yline + sgn * s.pm(off_ext)), 'C3-COTAS')
        s.line((a[0], yline), (b[0], yline), 'C3-COTAS'); s._tick((a[0], yline)); s._tick((b[0], yline))
        s.text(((a[0] + b[0]) / 2, yline + s.pm(1.6 if above else -1.6)), txt, h, 'C3-COTAS', 'C')
    def dim_v(s, a, b, xline, txt, off_ext=1.0, h=2.2, left=False):
        for p in (a, b):
            sgn = 1 if xline >= p[0] else -1
            s.line((p[0] + sgn * s.pm(0.8), p[1]), (xline + sgn * s.pm(off_ext), p[1]), 'C3-COTAS')
        s.line((xline, a[1]), (xline, b[1]), 'C3-COTAS'); s._tick((xline, a[1])); s._tick((xline, b[1]))
        s.text((xline + s.pm(-1.2 if left else 1.2), (a[1] + b[1]) / 2), txt, h, 'C3-COTAS', 'R' if left else 'L', rot=90)
    def leader(s, tip, txt_pt, txt, h=2.2, ha='L', layer='C3-TEXTO'):
        s.line(tip, txt_pt, layer); s.circ(tip, s.pm(0.35), layer); s.text((txt_pt[0] + (s.pm(1) if ha == 'L' else -s.pm(1)), txt_pt[1]), txt, h, layer, ha)
    # perfil (cuaderna, longitudinal, vagra) dibujado a escala real
    def stiff(s, base, tang, nrm, perfil, layer='C3-LONGITUDINALES', dx=0.0):
        """base: punto sobre la chapa; nrm: vector unitario alejandose de la chapa; tang: vector unitario tangente al forro."""
        pp = parse_perfil(perfil) if isinstance(perfil, str) else perfil
        if not pp: return
        bx, by = base
        P = lambda u, v: (bx + tang[0] * u + nrm[0] * v, by + tang[1] * u + nrm[1] * v)
        if pp[0] == 'T':
            _, h, tw, bf, tf = pp
            s.poly([P(-tw / 2, 0), P(-tw / 2, h), P(-bf / 2, h), P(-bf / 2, h + tf), P(bf / 2, h + tf), P(bf / 2, h), P(tw / 2, h), P(tw / 2, 0)], layer, True)
        elif pp[0] == 'L':
            _, a, b, t = pp
            s.poly([P(0, 0), P(0, a), P(t, a), P(t, t), P(b, t), P(b, 0)], layer, True)
        else:
            _, h, t = pp
            s.poly([P(-t / 2, 0), P(-t / 2, h), P(t / 2, h), P(t / 2, 0)], layer, True)
    # marco + rotulo
    def marco(s, extra_left=None):
        S = s.S; ox, oy, W, H = s.ox, s.oy, s.W * S, s.H * S
        m = 10 * S
        s.poly([(ox, oy), (ox + W, oy), (ox + W, oy + H), (ox, oy + H)], 'C3-ROTULO', True)
        s.poly([(ox + m, oy + 5 * S), (ox + W - 5 * S, oy + 5 * S), (ox + W - 5 * S, oy + H - 5 * S), (ox + m, oy + H - 5 * S)], 'C3-ROTULO', True, lw=50)
        s.rotulo()
    def rotulo(s):
        S = s.S; x1 = s.ox + (s.W - 5) * S; y0 = s.oy + 5 * S; w = 185 * S; hh = 42 * S; x0 = x1 - w
        s.poly([(x0, y0), (x1, y0), (x1, y0 + hh), (x0, y0 + hh)], 'C3-ROTULO', True, lw=35)
        for i in (1, 2, 3): s.line((x0, y0 + i * hh / 4), (x1, y0 + i * hh / 4), 'C3-ROTULO')
        s.line((x0 + 100 * S, y0), (x0 + 100 * S, y0 + hh / 2), 'C3-ROTULO')
        t = lambda dx, dy, txt, h=2.5, ha='L': s.text((x0 + dx * S, y0 + dy * hh), txt, h, 'C3-ROTULO', ha)
        t(2, 0.875, s.titulo, 2.7)
        t(2, 0.625, 'Lancha de prácticos 8+3 · 21 kn · 300 MN — C3 Diseño de la estructura (ABS HSC 2013 Part 3, C3 v14.2)', 2.2)
        t(2, 0.375, f'Plano {s.plano_id} · Escala 1:{s.S} · Hoja {s.nombre} · unidades: mm', 2.3)
        t(2, 0.125, 'Alumna: [completar] · Docente: [completar] · Fecha: [completar]', 2.2)
        t(102, 0.125, 'Al 5083-H116 chapas · 6082-T6 perfiles · n_cg 2,496 g', 2.0)
        sx = x0 + 112 * S; sy = y0 + 0.285 * hh
        s.poly([(sx, sy), (sx + 50 * S, sy)], 'C3-ROTULO')
        for k in range(0, 6): s.line((sx + 10 * k * S, sy), (sx + 10 * k * S, sy + 2.5 * S), 'C3-ROTULO')
        s.text((sx - 1 * S, sy + 5 * S), '0', 2, 'C3-ROTULO', 'C'); s.text((sx + 50 * S, sy + 5 * S), f"{50 * s.S / 1000:g} m".replace('.', ','), 2, 'C3-ROTULO', 'L')
    def simbologia(s, x, y, items, w=95):
        S = s.S; hh = (len(items) + 1.6) * 3.6
        s.poly([(x, y), (x + w * S, y), (x + w * S, y - hh * S), (x, y - hh * S)], 'C3-SIMBOLOS', True)
        s.text((x + 2 * S, y - 3 * S), 'SIMBOLOGÍA', 2.6, 'C3-SIMBOLOS')
        for i, t in enumerate(items): s.text((x + 2 * S, y - (7.2 + 3.6 * i) * S), t, 2.1, 'C3-SIMBOLOS')
        return hh
    def guardar(s, ruta_base, dpi=150):
        s.doc.saveas(ruta_base + '.dxf')
        from ezdxf.addons.drawing import Frontend, RenderContext, matplotlib as mpl_b
        from ezdxf.addons.drawing.config import Configuration, ColorPolicy, BackgroundPolicy
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        fig = plt.figure(figsize=(s.W / 25.4, s.H / 25.4)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_aspect('equal'); ax.axis('off')
        ctx = RenderContext(s.doc); out = mpl_b.MatplotlibBackend(ax)
        cfg = Configuration(color_policy=ColorPolicy.COLOR, background_policy=BackgroundPolicy.WHITE, lineweight_scaling=1.0, min_lineweight=0.2)
        Frontend(ctx, out, config=cfg).draw_layout(s.doc.modelspace(), finalize=True)
        ax.set_aspect('auto'); ax.set_xlim(s.ox, s.ox + s.W * s.S); ax.set_ylim(s.oy, s.oy + s.H * s.S); fig.set_size_inches(s.W / 25.4, s.H / 25.4); ax.set_position([0, 0, 1, 1])
        fig.savefig(ruta_base + '.pdf', dpi=dpi, facecolor='white'); fig.savefig(ruta_base + '.png', dpi=dpi, facecolor='white'); plt.close(fig)
