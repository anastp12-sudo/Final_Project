"""Plano C0-CI-01 PRUEBAS DE CIRCULACION (A0 apaisado, 1:40) - arreglo general FINAL v14 (A3-192/194: tunel, ejes paralelos y +-1,10, motor D16 MH + ZF 2050 A; p_c 1,3; cocina y toilette bajo cubierta, A3-104).
Fuentes: calculos/agente3/salida_c04/arreglo_general.json (geometria), circulacion_c06.csv (anchos, alturas y cumplimiento de las 79 filas),
circulacion_c06_evac.csv (evacuacion), rutas A* de A3 (c06_circulacion.run_all; copia reducida en scripts/datos_circ/rutas_a3_v14.json, generada por gen_rutas_v14.py),
equipo/decisiones_agente3.md (A3-91...103) y equipo/verificaciones_agente7.md (C0-CI01...).
El modelo esta en mm reales (1 m = 1000 u); la hoja A0 se imprime a escala 1:40 (1 m = 25 mm de papel)."""
import json, csv, math, os, sys
import numpy as np
import planos_comun as PC
PC.ESC = 40.0
from planos_comun import *
_otxt = V.text
V.text = lambda self, a, b, txt, h=2.5, *r, **k: _otxt(self, a, b, txt, h * 1.5, *r, **k)

OUT = '/home/claude/Final_Project/entregables/C0_version_alumna/planos/C0_plano_circulacion'
SD = '/home/claude/Final_Project/calculos/agente3/salida_c04/'
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1189, 841
d = json.load(open(SD + 'arreglo_general.json'))
RUT = json.load(open(os.path.join(HERE, 'datos_circ', 'rutas_a3_v14.json')))
CSV = list(csv.DictReader(open(SD + 'circulacion_c06.csv', encoding='utf-8')))
EVAC = list(csv.DictReader(open(SD + 'circulacion_c06_evac.csv', encoding='utf-8')))
c = Casco()
perf = d['cubierta']['perfil']
semi_cub = lambda x: float(np.interp(x, [a['x'] for a in perf], [a['semimanga_cub'] for a in perf]))
zcub = lambda x: float(np.interp(x, [a['x'] for a in perf], [a['z_cub'] for a in perf]))
EQ = {e['id']: e for e in d['equipos']}
ESCD = {e['id']: e for e in d['escaleras']}
SAL = {s['id']: s for s in d['cabina']['salidas']}
ZC, ZCI, ZT = 2.95, 4.95, 5.05

doc, msp = nuevo_doc()
for n, col, lw in (('RUTA_FREC', (0, 150, 60), 50), ('RUTA_MANT', (235, 120, 0), 50), ('RUTA_EMERG', (0, 150, 210), 50),
                   ('CUELLO', (230, 0, 0), 70), ('OBSTACULOS', (90, 90, 90), 25), ('RELLENO', (190, 190, 190), 9)):
    L = doc.layers.add(n, color=7, lineweight=lw); L.dxf.true_color = ezdxf.colors.rgb2int(col)
CLS = {'F': 'RUTA_FREC', 'M': 'RUTA_MANT', 'E': 'RUTA_EMERG'}
marco(msp, W, H)

def vp(left, xmin, ymid):
    return V(msp, left - xmin * 25.0, ymid)

def rdp(pts, eps=0.06):
    if len(pts) < 3: return pts
    a, b = np.array(pts[0]), np.array(pts[-1]); ab = b - a; n = np.hypot(*ab)
    dd = [abs(ab[0]*(p[1]-a[1]) - ab[1]*(p[0]-a[0]))/n if n > 1e-9 else np.hypot(*(np.array(p)-a)) for p in pts[1:-1]]
    k = int(np.argmax(dd)) + 1
    if dd[k-1] > eps: return rdp(pts[:k+1], eps)[:-1] + rdp(pts[k:], eps)
    return [pts[0], pts[-1]]

def arrow(v, p, q, layer, size=0.13):
    ang = math.atan2(q[1]-p[1], q[0]-p[0]); s = size
    l = (q[0]-s*math.cos(ang)+0.45*s*math.sin(ang), q[1]-s*math.sin(ang)-0.45*s*math.cos(ang))
    r = (q[0]-s*math.cos(ang)-0.45*s*math.sin(ang), q[1]-s*math.sin(ang)+0.45*s*math.cos(ang))
    v.m.add_solid([v.P(*q), v.P(*l), v.P(*r), v.P(*r)], dxfattribs={'layer': layer})

def route(v, pts, cls='F', tag=None, dashed=False, lw=None, mid=True, tagpos=None, th=1.5):
    lay = CLS[cls]; pts = [tuple(p) for p in pts]
    if len(pts) < 2: return
    sp = rdp(pts)
    v.poly(sp, lay, lt='DASHED' if dashed else None, lw=lw)
    arrow(v, sp[-2], sp[-1], lay)
    if mid:
        tot = sum(math.hypot(sp[i+1][0]-sp[i][0], sp[i+1][1]-sp[i][1]) for i in range(len(sp)-1))
        if tot > 3.0:
            acc = 0.0
            for i in range(len(sp)-1):
                sl = math.hypot(sp[i+1][0]-sp[i][0], sp[i+1][1]-sp[i][1])
                if acc + sl >= tot/2:
                    f = (tot/2 - acc)/sl; m = (sp[i][0]+f*(sp[i+1][0]-sp[i][0]), sp[i][1]+f*(sp[i+1][1]-sp[i][1]))
                    e = (m[0]+0.05*(sp[i+1][0]-sp[i][0])/sl, m[1]+0.05*(sp[i+1][1]-sp[i][1])/sl)
                    arrow(v, m, e, lay, 0.12); break
                acc += sl
    if tag:
        x, y = tagpos if tagpos else sp[0]
        v.circle(x, y, 0.20, lay, lw=35); v.text(x, y, tag, 1.4, 'TEXTO', 'MC')

def clip(pts, pred):
    out, cur = [], []
    for p in pts:
        if pred(*p): cur.append(p)
        else:
            if len(cur) > 1: out.append(cur)
            cur = []
    if len(cur) > 1: out.append(cur)
    return out

def P_(key, label=None, lvl=None):
    return [(l, [tuple(p) for p in pts], lab) for l, pts, lab in RUT.get(key, []) if (label is None or lab == label) and (lvl is None or l == lvl)]

def p_plan(v, x, y, rot=0.0, a=0.25, b=0.15, head=True):
    """persona en planta: hombros 2a x espesor 2b (P50 0,50x0,30; P60 0,60x0,35); rot = direccion de los hombros (grados)"""
    cs, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot)); pts = []
    for t in np.linspace(0, 2*math.pi, 29):
        u, w = a*math.cos(t), b*math.sin(t); pts.append((x + u*cs - w*sn, y + u*sn + w*cs))
    v.poly(pts, 'PERSONAS', True)
    if head: v.circle(x, y, 0.09, 'PERSONAS')

def dim(v, p1, p2, txt='', off=0.0, h=1.6, tpos=None, tal='L'):
    """cota entre dos puntos (m) con marcas a 45 grados, en capa CUELLO (rojo); texto horizontal en tpos"""
    dx, dy = p2[0]-p1[0], p2[1]-p1[1]; Ln = math.hypot(dx, dy) or 1e-9; nx, ny = -dy/Ln, dx/Ln
    a = (p1[0]+nx*off, p1[1]+ny*off); b = (p2[0]+nx*off, p2[1]+ny*off)
    if off:
        for p, q in ((p1, a), (p2, b)): v.line(p[0], p[1], q[0], q[1], 'COTAS', lw=13)
    v.line(a[0], a[1], b[0], b[1], 'CUELLO', lw=35)
    ux, uy = dx/Ln, dy/Ln
    for q in (a, b): v.line(q[0]-0.05*(ux-nx), q[1]-0.05*(uy-ny), q[0]+0.05*(ux-nx), q[1]+0.05*(uy-ny), 'CUELLO', lw=50)
    if txt:
        if tpos is None: tpos = ((a[0]+b[0])/2 + 0.07, (a[1]+b[1])/2 + 0.07)
        v.text(tpos[0], tpos[1], txt, h, 'COTAS', tal)

def leader(v, p, q, txt, h=1.5, al='L'):
    v.line(p[0], p[1], q[0], q[1], 'COTAS', lw=13); v.circle(p[0], p[1], 0.03, 'COTAS')
    v.text(q[0] + (0.05 if al == 'L' else -0.05), q[1], txt, h, 'COTAS', 'ML' if al == 'L' else 'MR')

def ptitle(v, x, y, txt, sub=None):
    v.text(x, y, txt, 3.0, 'TEXTO', 'L')
    if sub: v.text(x, y - 0.22, sub, 1.9, 'TEXTO', 'TL')

def hatch_rect(v, x0, y0, x1, y1, paso=0.12):
    v.hatch_lines(x0, y0, x1, y1, paso, 'RELLENO')

def butacas(v, text=True):
    for b in d['cabina']['butacas']:
        y0, y1 = b['yc'] - b['ancho']/2, b['yc'] + b['ancho']/2
        v.rect(b['x_respaldo'], y0, b['x_frente'], y1, 'EQUIPOS', lw=35)
        v.rect(b['x_respaldo'], y0, b['x_respaldo'] + 0.08, y1, 'EQUIPOS', lw=35)
        if text: v.text((b['x_respaldo']+b['x_frente'])/2 + 0.03, b['yc'], b['id'], 1.5, 'TEXTO', 'MC')

def hull_floor(v, x0, x1, z, lw=50):
    xs = np.arange(max(x0, 0.05), x1 + 1e-6, 0.05)
    for sg in (1, -1):
        pts = [(float(x), sg * float(y)) for x, y in zip(xs, c.semimanga(xs, z)) if not np.isnan(y)]
        if len(pts) > 1: v.poly(pts, 'CASCO', lw=lw)

def stair_plan(v, e, layer='ESCALERAS'):
    xs_ = [p['x'] for p in e['peldanos']]; yc = e['y']; w = e['ancho']
    v.rect(min(xs_) - e['huella_g']/2, yc - w/2, max(xs_) + e['huella_g']/2, yc + w/2, layer, lw=35)
    for x in xs_: v.line(x, yc - w/2, x, yc + w/2, layer, lw=13)

def ladder_plan(v, x, y, w=0.5, layer='ESCALERAS'):
    v.rect(x - 0.12, y - w/2, x + 0.12, y + w/2, layer, lw=35)
    for k in range(5): v.line(x - 0.12, y - w/2 + (k+1)*w/6, x + 0.12, y - w/2 + (k+1)*w/6, layer, lw=13)

def hatch_hole(v, ab, layer='ESCALERAS'):
    v.rect(ab['x0'], ab['y0'], ab['x1'], ab['y1'], layer, lw=35)
    v.line(ab['x0'], ab['y0'], ab['x1'], ab['y1'], layer, lw=13); v.line(ab['x0'], ab['y1'], ab['x1'], ab['y0'], layer, lw=13)

paper(msp, 15, 829, 'C0-CI-01  PRUEBAS DE CIRCULACION (interior, cabina/casillaje y cubierta) - ARREGLO GENERAL FINAL v14 (A3-192/194)', 6, 'TEXTO')
paper(msp, 15, 822, 'Una vista por nivel. Metodo: mapa de ocupacion + persona P50 (0,50 x 0,30 m) / P60 (0,60 x 0,35 m, con chaleco) + A* sobre el arreglo v14 (A3-91...120, A3-194). Cotas rojas = ancho libre minimo (m) en cada cuello de botella. Figuras humanas de 1,75 m.', 2.5, 'TEXTO')

# =============================================================================================== N0 CUBIERTA
cV = vp(25, -0.3, 728)
ptitle(cV, -0.3, 3.3, 'N0 - CUBIERTA PRINCIPAL (z 2,45-3,05): embarco, tripulacion, pasillos y evacuacion', 'R1 embarco-butaca | R2/R9 tripulantes | R3 umbral | R6b a ESC_E3 | R7 pasillos laterales | R8 evacuacion | R10 proa, panol, caja de cadenas')
xx = np.arange(0, 20.9, 0.05)
for sg in (1, -1): cV.poly([(float(x), sg*semi_cub(float(x))) for x in xx], 'CASCO', lw=70)
cV.line(0, -semi_cub(0), 0, semi_cub(0), 'CASCO', lw=70); cV.line(-0.3, 0, 21.1, 0, 'EJES')
for sg in (1, -1):
    for a_, b_ in d['cubierta']['pasamanos']['tramos']:
        cV.poly([(float(x), sg*(semi_cub(float(x)) - 0.10)) for x in np.arange(a_, b_ + 0.001, 0.1)], 'EQUIPOS', lw=35)
for m in d['mamparos']:
    if m['id'] != 'BH0': cV.line(m['x'], -semi_cub(m['x']), m['x'], semi_cub(m['x']), 'ESTRUCTURA', lt='DASHDOT', lw=13)
    cV.text(m['x'], -(semi_cub(m['x']) - 0.3), m['id'], 1.0, 'TEXTO', 'C')
cV.poly(d['cabina']['planta_exterior'], 'ESTRUCTURA', True, lw=70); hatch_rect(cV, 7.5, -1.6, 12.1, 1.6, 0.25)
cV.text(10.0, 0.0, 'CABINA (ver vista N0 cabina)', 1.6, 'TEXTO', 'C')
for sid in ('S_LAT_E', 'S_LAT_B'):
    s = SAL[sid]; sg = 1 if s['y'] > 0 else -1
    cV.rect(s['x'] - 0.35, sg*1.6 - 0.04, s['x'] + 0.35, sg*1.6 + 0.04, 'SEGURIDAD', lw=50)
    cV.line(9.5, sg*1.68, 10.2, sg*1.68, 'SEGURIDAD', lw=50)
    cV.text(10.55, sg*1.43, sid, 1.2, 'SEGURIDAD', 'C')
cV.rect(7.46, -0.35, 7.54, 0.35, 'SEGURIDAD', lw=50); cV.line(7.5, 0.35, 6.8, 0.35, 'SEGURIDAD', lw=50); cV.text(7.35, 0.5, 'S_POP', 1.2, 'SEGURIDAD', 'R')
for sg in (1, -1): cV.line(11.5, sg*1.6, 12.1, sg*1.6, 'SEGURIDAD', lt='DASHED', lw=35)
cV.text(11.8, 1.38, 'vent. escape', 1.0, 'SEGURIDAD', 'C')
for e in d['cubierta']['escotillas_motores']: hatch_hole(cV, e, 'ESTRUCTURA')
cV.text(6.4, 1.93, 'parche 2,20 x 1,30', 1.1, 'TEXTO', 'C'); cV.text(6.4, -1.93, 'parche 2,20 x 1,30', 1.1, 'TEXTO', 'C')
for k_ in ('ESC_POP', 'ESC_AUX2', 'ESC_AUX', 'ESC_E3', 'ESC_EMERG', 'ESC_PP'):
    ab = ESCD[k_]['abertura']; hatch_hole(cV, ab); cV.text((ab['x0']+ab['x1'])/2, ab['y1'] + 0.14, k_.replace('ESC_', ''), 1.0, 'TEXTO', 'C')
cV.rect(18.35, -0.3, 18.95, 0.3, 'ESCALERAS', lw=35); cV.text(18.65, 0.45, 'ESC_CAD', 1.0, 'TEXTO', 'C')
mo = EQ['MOLINETE']; cV.rect(mo['x0'], mo['y0'], mo['x1'], mo['y1'], 'EQUIPOS', lw=35); cV.text(19.3, -0.5, 'molinete', 1.0, 'TEXTO', 'C')
bl = d['cubierta']['balsa']; cV.rect(bl['x0'], bl['y0'], bl['x1'], bl['y1'], 'SEGURIDAD', lw=50); cV.text(15.3, 0.0, 'BALSA', 1.3, 'SEGURIDAD', 'C')
pr = d['cubierta']['puesto_reunion']; cV.rect(pr['x0'], pr['y0'], pr['x1'], pr['y1'], 'SEGURIDAD', lt='DASHED', lw=35)
cV.text(15.0, -2.1, 'PUESTO DE REUNION 3,9 m2', 1.2, 'SEGURIDAD', 'C')
cV.rect(7.2, -1.475, 7.5, -1.025, 'ESCALERAS', lw=35); cV.text(7.0, -1.75, 'ESC_TECHO_EXT', 1.0, 'TEXTO', 'C')
cV.rect(0.1, -2.5, 6.9, 2.5, 'SEGURIDAD', lt='DASHED', lw=13); cV.text(1.0, 2.62, 'area de embarco popa 39,4 m2', 1.2, 'SEGURIDAD', 'L')
cV.rect(13.6, -1.8, 17.0, 1.8, 'SEGURIDAD', lt='DASHED', lw=13); cV.text(16.8, 2.0, 'area de embarco proa 25,3 m2', 1.2, 'SEGURIDAD', 'R')
outc = lambda x, y: not (7.55 < x < 13.05 and abs(y) < 1.58)
def draw_n0(v, key, label, cls, tag, lvl='N0', pred=outc, tagpos=None, dashed=False):
    for l, pts, lab in P_(key, label, lvl):
        for seg in clip(pts, pred): route(v, seg, cls, tag, dashed=dashed, tagpos=tagpos); tag = None
draw_n0(cV, 'R1 proa-E|P60', 'P8', 'F', 'R1', tagpos=(17.5, 1.5)); draw_n0(cV, 'R1 proa-B|P60', 'P5', 'F', 'R1', tagpos=(17.5, -1.5))
draw_n0(cV, 'R1 popa-E|P60', 'P4', 'F', 'R1', tagpos=(1.6, 2.5)); draw_n0(cV, 'R1 popa-B|P60', 'P1', 'F', 'R1', tagpos=(1.6, -2.5))
draw_n0(cV, 'R2 T1|P60', 'T1 ida', 'F', 'R2', tagpos=(13.6, 1.85)); draw_n0(cV, 'R2 T2|P60', 'T2 ida', 'F', 'R2', tagpos=(4.5, -2.0)); draw_n0(cV, 'R2 T3|P60', 'T3 ida', 'F', None)
draw_n0(cV, 'R9 T3|P60', 'T3 vuelta', 'F', 'R9', tagpos=(19.4, 0.95), dashed=True)
draw_n0(cV, 'R7 estribor|P60', None, 'F', 'R7', tagpos=(15.0, 2.45)); draw_n0(cV, 'R7 babor|P60', None, 'F', 'R7', tagpos=(12.0, -2.45))
draw_n0(cV, 'R6b|P60', 'cubierta>escotilla', 'M', 'R6b', tagpos=(5.2, 0.95))
draw_n0(cV, 'R10a|P50', None, 'M', 'R10a', tagpos=(16.4, -1.0)); draw_n0(cV, 'R10b|P50', None, 'F', 'R10b', tagpos=(19.0, 1.0)); draw_n0(cV, 'R10c|P50', None, 'M', 'R10c', tagpos=(18.2, -0.9))
for k in ('R3 S_LAT_E|P60', 'R3 S_LAT_B|P60', 'R3 S_POP|P60'):
    for l, pts, lab in P_(k, 'entra'): route(cV, [p for p in pts if outc(*p)] or pts, 'F', 'R3' if k.startswith('R3 S_POP') else None, mid=False, tagpos=(6.3, 0.9))
EV = [([(7.2, 0.0), (7.0, -0.9), (7.2, -2.15), (13.2, -2.15), (14.4, -1.5)]),
      ([(10.55, -1.9), (10.55, -2.15)]), ([(11.8, -1.9), (11.8, -2.15)]),
      ([(10.55, 1.9), (10.55, 2.25), (13.5, 2.25), (13.7, 0.9), (14.3, -0.9)]), ([(11.8, 1.9), (11.8, 2.25)]),
      ([(13.6, 0.0), (13.9, -0.9), (14.4, -1.25)]), ([(5.7, 0.0), (5.4, -1.3), (6.5, -2.15)])]
for pts in EV: route(cV, pts, 'E', None, dashed=True, mid=False)
route(cV, [(14.9, -1.2), (15.0, -0.38)], 'E', 'R8', mid=False, tagpos=(14.2, -0.75))
cV.text(1.0, -3.0, 'R8 (cian, trazos): cabina, durmientes y maquinista -> puesto de reunion (3,9 m2) -> balsa', 1.2, 'RUTA_EMERG', 'L')
dim(cV, (10.0, 1.6), (10.0, semi_cub(10.0) - 0.10), '1,19 pasillo lateral (R7)', tpos=(10.1, 2.5)); dim(cV, (10.0, -1.6), (10.0, -(semi_cub(10.0) - 0.10)), '1,19', tpos=(10.1, -2.4))
dim(cV, (12.0, 1.6), (12.0, semi_cub(12.0) - 0.10), '1,17', tpos=(12.1, 2.3)); dim(cV, (13.0, 1.0), (13.0, semi_cub(13.0) - 0.10), '1,23', tpos=(13.1, 2.0))
dim(cV, (3.5, -0.9), (3.5, 0.9), '', off=0); leader(cV, (3.5, 0.0), (3.9, 0.0), 'embarco popa: franja libre 3,18', 1.4)
leader(cV, (16.3, 1.0), (16.5, 1.3), 'embarco proa 1,95', 1.4)
cV.text(10.55, 1.9, 'umbral 0,484 (1 paso, 2 agarraderas)', 1.0, 'COTAS', 'C')
for (x, y, r, a, b) in [(10.95, 2.0, 90, .25, .15), (9.4, 2.0, 90, .30, .175), (3.0, 1.0, 90, .25, .15), (16.5, -1.2, 0, .25, .15)]: p_plan(cV, x, y, r, a, b)
cV.text(9.4, 2.4, 'P60', 1.0, 'PERSONAS', 'C'); cV.text(10.95, 2.4, 'P50', 1.0, 'PERSONAS', 'C')

# =============================================================================================== N0 CABINA / CASILLAJE
def cabina_base(v, tapas=()):
    cb = d['cabina']
    v.poly(cb['planta_exterior'], 'ESTRUCTURA', True, lw=70)
    v.poly([(7.6, -1.5), (12.05, -1.5), (12.9, -0.95), (12.9, 0.95), (12.05, 1.5), (7.6, 1.5)], 'ESTRUCTURA', True, lw=35)
    co = cb['consola']; v.rect(co['x0'], co['y0'], co['x1'], co['y1'], 'EQUIPOS', lw=50); v.text(12.55, 0.0, 'CONSOLA', 1.5, 'TEXTO', 'MC', rot=90)
    butacas(v)
    v.rect(7.46, -0.35, 7.54, 0.35, 'SEGURIDAD', lw=50); v.line(7.5, 0.35, 6.8, 0.35, 'SEGURIDAD', lw=50); v.text(7.3, 0.45, 'S_POP 0,70', 1.1, 'SEGURIDAD', 'R')
    for sid in ('S_LAT_E', 'S_LAT_B'):
        sg = 1 if sid.endswith('E') else -1
        v.rect(10.2, sg*1.6 - 0.04, 10.9, sg*1.6 + 0.04, 'SEGURIDAD', lw=50); v.line(9.5, sg*1.68, 10.2, sg*1.68, 'SEGURIDAD', lw=50)
        v.text(10.55, sg*1.80, sid + ' 0,70', 1.1, 'SEGURIDAD', 'C')
        v.line(11.5, sg*1.6, 12.1, sg*1.6, 'SEGURIDAD', lt='DASHED', lw=50); v.text(11.8, sg*1.74, 'vent. escape', 1.0, 'SEGURIDAD', 'C')
    v.rect(8.8, -0.3, 9.4, 0.3, 'ESCALERAS', lt='DASHED', lw=25); v.text(9.1, 0.0, 'S_TECHO', 0.8, 'ESCALERAS', 'C')
    for nm in ('ESC_SM', 'ESC_ALOJ'):
        e = ESCD[nm]; ab = e['abertura_piso']
        if nm in tapas:
            v.rect(ab['x0'], ab['y0'], ab['x1'], ab['y1'], 'CUELLO', lw=50); hatch_rect(v, ab['x0'], ab['y0'], ab['x1'], ab['y1'])
            for p in e['peldanos']: v.line(p['x'], e['y'] - e['ancho']/2, p['x'], e['y'] + e['ancho']/2, 'ESCALERAS', lw=13)
        else:
            v.rect(ab['x0'], ab['y0'], ab['x1'], ab['y1'], 'ESCALERAS', lt='DASHED', lw=25)
            v.text((ab['x0']+ab['x1'])/2, (ab['y0']+ab['y1'])/2 + (0.1 if nm == 'ESC_ALOJ' else 0.0), 'tapa ' + nm, 0.9, 'ESCALERAS', 'C')

cabV = vp(25, 7.2, 580)
ptitle(cabV, 7.2, 2.75, 'N0 - CABINA / CASILLAJE (piso z 2,95; h 2,00)', 'navegacion: tapas cerradas; h 2,00; puertas 1,95; sin cocina ni toilette (bajo cubierta, E4)')
cabina_base(cabV)
inw = lambda x, y: 7.0 < x < 13.4 and abs(y) < 2.05
for key, lab, cl, tag, tp in (('R1 proa-E|P60', 'P8', 'F', None, None), ('R1 popa-B|P60', 'P1', 'F', 'R1', (7.1, -0.25)), ('R1 popa-E|P60', 'P4', 'F', None, None), ('R1 proa-B|P60', 'P5', 'F', None, None),
                              ('R2 T3|P60', 'T3 ida', 'F', 'R2', (11.5, -0.1)), ('R2 T1|P60', 'T1 ida', 'F', None, None),
                              ('R4|P60', 'P5>escala', 'F', 'R4', (10.2, -0.62)), ('R3 S_LAT_E|P60', 'entra', 'F', 'R3', (10.55, 1.28))):
    for l, pts, lb in P_(key, lab, 'N0'):
        for seg in clip(pts, inw): route(cabV, seg, cl, tag, tagpos=tp, mid=False); tag = None
for l, pts, lb in P_('R6a|P60', 'T2>escala', 'N0'):
    for seg in clip(pts, inw): route(cabV, seg, 'M', 'R6a', mid=False, tagpos=(10.9, -0.25))
for st, en in (((8.7, -0.9), (7.3, 0.0)), ((8.7, 0.9), (7.3, 0.05)), ((9.83, -0.9), (10.55, -1.9)), ((9.83, 0.9), (10.55, 1.9)), ((11.16, 1.17), (11.8, 1.9)), ((11.16, -0.9), (11.8, -1.9))):
    route(cabV, [st, en], 'E', None, dashed=True, mid=False)
cabV.text(12.3, -1.9, 'R8 (cian): butaca -> salida', 1.1, 'RUTA_EMERG', 'C')
dim(cabV, (8.7, -0.35), (8.7, 0.35)); leader(cabV, (8.7, 0.35), (8.3, 2.05), 'pasillo 0,70', 1.4, al='R')
dim(cabV, (9.02, -1.0), (9.52, -1.0)); leader(cabV, (9.27, -1.0), (9.2, -2.0), 'huelgo 0,50 (P1/P4: 0,51)', 1.4, al='R')
dim(cabV, (10.14, 0.9), (10.85, 0.9)); leader(cabV, (10.5, 0.9), (9.9, 2.0), 'transv. 0,71', 1.4, al='R')
dim(cabV, (9.95, 0.12), (10.55, 0.12)); leader(cabV, (10.25, 0.12), (10.25, 0.55), 'rellano 0,60', 1.4)
dim(cabV, (11.47, 0.0), (12.2, 0.0)); leader(cabV, (11.8, 0.0), (11.6, 0.3), 'consola 0,73', 1.2)
dim(cabV, (10.2, -1.6), (10.9, -1.6), '', off=0); cabV.text(10.55, -1.45, '0,70', 1.1, 'COTAS', 'C')
p_plan(cabV, 9.27, -0.62, 90, .25, .15); p_plan(cabV, 8.2, 0.2, 90, .30, .175)
cabV.text(9.27, -0.33, 'P50', 1.0, 'PERSONAS', 'C'); cabV.text(8.2, 0.5, 'P60', 1.0, 'PERSONAS', 'C')

def cabina_tapas(left, tapas, title, sub):
    v = vp(left, 7.2, 580); ptitle(v, 7.2, 2.75, title, sub); cabina_base(v, tapas); return v
v1 = cabina_tapas(190, ('ESC_ALOJ',), 'N0 - TAPA ESC_ALOJ ABIERTA (R11a)', 'uso normal del alojamiento (cabina con gente)')
for st in ('S_POP', 'S_LAT_E', 'S_LAT_B'):
    for l, pts, lb in P_('R11a %s|P60' % st, None, 'N0t2'): route(v1, pts, 'F' if st == 'S_POP' else 'M', 'R11a' if st == 'S_POP' else None, mid=False, tagpos=(8.1, 0.12))
dim(v1, (10.14, -0.35), (10.55, -0.45)); leader(v1, (10.35, -0.4), (9.3, -1.95), 'cuello 0,42 (P6): ACEPTADA', 1.4)
dim(v1, (10.14, 0.35), (10.55, 0.25)); leader(v1, (10.35, 0.3), (9.3, 1.95), 'cuello 0,42-0,50 (P7): ACEPTADA', 1.4)
dim(v1, (8.45, -0.35), (8.45, 0.35), '0,70', tpos=(8.52, 0.0)); v1.text(11.4, -1.0, 'ingresar por S_POP (0,70)', 1.2, 'COTAS', 'C')
v2 = cabina_tapas(355, ('ESC_SM',), 'N0 - TAPA ESC_SM ABIERTA (R11b)', 'servicio en puerto, SOLO sin pasajeros')
for l, pts, lb in P_('R11b|P50', None, 'N0t1'): route(v2, pts, 'M', 'R11b', mid=False, tagpos=(7.1, 0.9))
v2.rect(9.7, -0.3, 9.95, 0.3, 'ESCALERAS', lw=50); v2.text(9.82, -0.55, 'rebatida', 0.9, 'ESCALERAS', 'C')
leader(v2, (7.95, 0.4), (8.1, 1.95), 'S_POP -> cabina: franjas 0,08-0,29 (cabina partida)', 1.3)
v2.text(9.3, -2.0, 'traba mecanica mutua con ESC_ALOJ + cartel [NV herraje]', 1.2, 'CUELLO', 'C')
v3 = cabina_tapas(520, ('ESC_SM', 'ESC_ALOJ'), 'N0 - AMBAS TAPAS ABIERTAS (R11c): PROHIBIDO', 'traba mutua: nunca a la vez')
for l, pts, lb in P_('R11c ambas abiertas|P60', None, 'N0t'): route(v3, pts, 'M', 'R11c', mid=False, tagpos=(10.2, -1.35))
dim(v3, (10.14, -0.35), (10.55, -0.45)); leader(v3, (10.35, -0.4), (9.3, -1.95), 'rellano: cuello 0,42 (ACEPTADA: se prohibe)', 1.4)
dim(v3, (9.95, 0.12), (10.55, 0.12)); leader(v3, (10.25, 0.12), (10.25, 0.55), 'rellano 0,60', 1.3)

# =============================================================================================== N1 ALOJAMIENTO (E4)
aV = vp(690, 9.9, 580)
ptitle(aV, 9.9, 2.75, 'N1 - ALOJAMIENTO E4 (piso z 0,36)', 'R4 escalera, R5 toilette/cocina, R12 bocas de tanques')
hull_floor(aV, 10.0, 14.0, 1.1)
for x in (10.0, 14.0): aV.line(x, -float(c.semimanga(x, 1.1)[0]), x, float(c.semimanga(x, 1.1)[0]), 'ESTRUCTURA', lw=70)
aV.text(10.0, -2.15, 'BH3', 1.2, 'TEXTO', 'C'); aV.text(14.0, -2.15, 'BH4', 1.2, 'TEXTO', 'C')
for cu in d['alojamiento']['cuchetas']:
    aV.rect(cu['x0'], cu['y0'], cu['x1'], cu['y1'], 'EQUIPOS', lw=35); aV.text(11.2, (cu['y0']+cu['y1'])/2, cu['id'] + ' 2,00 x 0,75', 1.1, 'TEXTO', 'C')
for (nm, x0, x1, y0, y1) in (('TAD', 10.3, 11.1, 0.9, 1.8), ('TAG', 11.2, 12.0, 0.9, 1.8), ('TAN', 11.2, 12.0, -1.8, -0.9)):
    aV.rect(x0, y0, x1, y1, 'TANQUES', lt='DASHED', lw=25); aV.text((x0+x1)/2, y0 + (0.15 if y0 > 0 else -0.15) if False else (y1 if y0 > 0 else y0) + (0.12 if y0 > 0 else -0.12), nm + ' (bajo cucheta)', 0.9, 'TANQUES', 'C')
for p in d['alojamiento']['paneles_tanques']:
    aV.rect(p['x0'], p['y'] - 0.03, p['x1'], p['y'] + 0.03, 'CUELLO' if p['id'] == 'BOCA_TAD' else 'TANQUES', lw=70)
    aV.circle(p['punto_servicio'][0], p['punto_servicio'][1], 0.05, 'COTAS'); aV.text(p['x0'], p['y'] + (0.12 if p['y'] > 0 else -0.12), p['id'].replace('BOCA_', 'boca ') + (' 0,38 ACEPT.' if p['id'] == 'BOCA_TAD' else ''), 0.9, 'CUELLO' if p['id'] == 'BOCA_TAD' else 'TANQUES', 'L')
_ck = d['cocina']; _tl = d['toilette']
aV.rect(_ck['x0'], _ck['y0'], _ck['x1'], _ck['y1'], 'ESTRUCTURA', lw=35)
for k_, (bx0, bx1, by0, by1) in _ck['bloques'].items():
    aV.rect(bx0, by0, bx1, by1, 'EQUIPOS', lw=25); aV.text((bx0 + bx1) / 2, (by0 + by1) / 2, {'heladera': 'helad.', 'pileta': 'pileta', 'anafe': 'anafe'}[k_], 0.8, 'TEXTO', 'C')
aV.text((_ck['x0'] + _ck['x1']) / 2, _ck['y1'] + 0.12, 'COCINA', 1.0, 'TEXTO', 'C')
aV.rect(_tl['x0'], _tl['y0'], _tl['x1'], _tl['y1'], 'ESTRUCTURA', lw=35)
for k_ in ('inodoro', 'lavamanos'):
    o_ = _tl[k_]; aV.rect(o_['x'] - o_['dx'] / 2, o_['y'] - o_['dy'] / 2, o_['x'] + o_['dx'] / 2, o_['y'] + o_['dy'] / 2, 'EQUIPOS', lw=25); aV.text(o_['x'], o_['y'], 'WC' if k_ == 'inodoro' else 'lav.', 0.8, 'TEXTO', 'C')
aV.text((_tl['x0'] + _tl['x1']) / 2, _tl['y0'] - 0.15, 'TOILETTE', 1.0, 'TEXTO', 'C')
stair_plan(aV, ESCD['ESC_ALOJ']); aV.text(11.3, -0.1, 'ESC_ALOJ 59,3 grados', 0.9, 'ESCALERAS', 'C')
route(aV, [(10.6, -0.1), (12.0, -0.1)], 'F', None, mid=False)
ladder_plan(aV, 13.8, 0.0); hatch_hole(aV, ESCD['ESC_EMERG']['abertura']); aV.text(13.6, 0.5, 'ESC_EMERG', 1.0, 'ESCALERAS', 'C')
for key, lab, cl, tag, tp in (('R4|P60', 'pie escala>cabecera cucheta E', 'F', 'R4', (12.25, -0.25)), ('R4|P60', 'pie escala>cabecera cucheta B', 'F', None, None), ('R4|P60', 'pie escala>pie de ESC_EMERG', 'E', 'R8', (13.0, 0.3)),
                              ('R5 toilette|P60', None, 'F', 'R5', (12.9, -0.62)), ('R5 cocina anafe|P60', None, 'F', None, None),
                              ('R12 BOCA_TAD|P50', None, 'M', 'R12', (11.2, 0.75)), ('R12 BOCA_TAN|P50', None, 'M', None, None), ('R12 BOCA_TAG|P50', None, 'M', None, None)):
    for l, pts, lb in P_(key, lab, 'N1'): route(aV, pts, cl, tag, mid=False, tagpos=tp); tag = None
dim(aV, (10.4, -0.55), (10.4, 0.55)); aV.text(10.47, 0.0, 'pasillo 1,10', 1.3, 'COTAS', 'L')
leader(aV, (12.4, 0.4), (12.55, 0.15), 'cabecera E 1,23 / B 1,60', 1.2)
aV.text(9.95, 2.1, 'h libre 2,001-2,145 | toilette 1,94, cocina 2,07', 1.3, 'TEXTO', 'L')
p_plan(aV, 13.0, 0.0, 90, .30, .175); aV.text(13.0, -0.35, 'P60', 1.0, 'PERSONAS', 'C')
p_plan(aV, 11.1, 0.37, 90, .25, .15); aV.text(10.6, 0.7, 'P50 de lado?', 0.9, 'PERSONAS', 'C') if False else None

# =============================================================================================== N2 SALA DE MAQUINAS / E1 / E2
def maquinas(left, servicio):
    v = vp(left, 0.0, 445)
    ptitle(v, 0.0, 2.95, 'N2 - %s' % ('SERVICIO EN PUERTO (ESC_SM rebatida): E3' if servicio else 'NAVEGACION: E1, E2, E3'), 'pisos E1 +1,00 | E2 +0,90 | E3 +0,70')
    hull_floor(v, 0, 10.0, 1.5)
    for x, nm in ((2.0, 'BH1'), (5.5, 'BH2'), (10.0, 'BH3')):
        yy = float(c.semimanga(x, 0.8)[0]); v.line(x, -yy, x, yy, 'ESTRUCTURA', lw=70); v.text(x, -2.45, nm, 1.1, 'TEXTO', 'C')
    for k in ('SERVO_E', 'SERVO_B', 'BAT_E', 'BAT_B', 'TAB', 'CO2'):
        e = EQ[k]; v.rect(e['x0'], e['y0'], e['x1'], e['y1'], 'EQUIPOS', lw=25); v.text((e['x0']+e['x1'])/2, (e['y0']+e['y1'])/2, k.replace('SERVO_', 'SERVO ').replace('BAT_', 'BAT '), 0.9, 'TEXTO', 'C')
    for t in d['tanques']:
        if t['id'] in ('TF_E', 'TF_B'):
            sg = t['signo_banda']; xs_ = np.arange(t['x0'], t['x1'] + 1e-6, 0.05); ye = [min(t['y_exterior_max'], float(c.semimanga(x, 1.5)[0])) for x in xs_]
            v.poly([(float(x), sg*t['y_interior']) for x in xs_] + [(float(x), sg*y) for x, y in zip(xs_[::-1], ye[::-1])], 'TANQUES', True, lw=25)
            v.text(3.8, sg*2.5, t['id'].replace('_', ' ') + ' (boca de hombre)', 0.9, 'TANQUES', 'C'); v.circle(3.8, sg*1.55, 0.2, 'TANQUES', lt='DASHED')
        if t['id'] in ('TAC_L', 'TAC_S'):
            sg = t['signo_banda']; v.rect(t['x0'], min(sg*t['y_interior'], sg*t['y_exterior_max']), t['x1'], max(sg*t['y_interior'], sg*t['y_exterior_max']), 'TANQUES', lw=25); v.text(3.85, sg*0.8, t['id'].replace('_', ' '), 0.9, 'TANQUES', 'C')
    ts = EQ.get('TSL') or [t for t in d['tanques'] if t['id'] == 'TSL'][0]; v.rect(7.2, -0.3, 7.8, 0.3, 'TANQUES', lt='DASHED', lw=25); v.text(7.5, 0.0, 'TSL', 0.9, 'TANQUES', 'C')
    for m in d['sala_maquinas']['motores']:
        v.rect(m['x0'], m['y0'], m['x1'], m['y1'], 'EQUIPOS', lw=50); v.text(7.8, (m['y0']+m['y1'])/2, 'MOTOR 551 kW + reductor' if False else 'MOTOR %s' % m['id'][-1], 1.3, 'TEXTO', 'C')
        e = m['eje']; v.line(e['brida'][0], e['brida'][1], e['helice'][0], e['helice'][1], 'EQUIPOS', lw=35)
        sg = 1 if m['y0'] > 0 else -1; v.rect(6.5, sg*0.55 if sg > 0 else -0.95, 7.2, 0.95 if sg > 0 else -0.55, 'EQUIPOS', lt='DASHED', lw=13) if False else None
    for k_ in ('ESC_POP', 'ESC_AUX2', 'ESC_AUX', 'ESC_E3'):
        ab = ESCD[k_]['abertura']; hatch_hole(v, ab); ladder_plan(v, ESCD[k_]['x_pie'], 0.0, 0.5)
        v.text((ab['x0']+ab['x1'])/2, -0.5 if k_ != 'ESC_AUX' else -0.5, k_.replace('ESC_', ''), 0.9, 'TEXTO', 'C')
    sm = ESCD['ESC_SM']
    if servicio:
        v.rect(9.70, -0.3, 9.95, 0.3, 'ESCALERAS', lw=50); v.text(9.82, 0.45, 'ESC_SM rebatida', 0.9, 'ESCALERAS', 'C'); hatch_rect(v, 7.7, -0.35, 9.95, 0.35)
    else:
        stair_plan(v, sm); v.text(9.0, 0.0, 'ESC_SM 51,3 grados', 0.9, 'ESCALERAS', 'C'); v.rect(7.7, -0.35, 9.95, 0.35, 'ESCALERAS', lt='DASHED', lw=18)
    v.text(0.05, -2.25, 'E1 h 1,42', 1.1, 'TEXTO', 'L'); v.text(2.05, -2.25, 'E2 h 1,48', 1.1, 'TEXTO', 'L'); v.text(6.0, -2.25, 'E3 h 1,66 (2,15 en el trunk)', 1.1, 'TEXTO', 'L')
    return v
mn = maquinas(25, False); ms = maquinas(290, True)
for l, pts, lb in P_('R6a|P60', 'pasillo E3', 'N2'): route(mn, pts, 'M', 'R6a', mid=False, tagpos=(8.0, 0.0))
for l, pts, lb in P_('R6b|P60', 'pasillo E3', 'N2'): route(mn, pts, 'M', 'R6b', mid=False, tagpos=(5.7, 0.55))
first = True
for k in RUT:
    if k.startswith('R6c E3') and 'EXTERIOR' not in k:
        for l, pts, lb in P_(k, None, 'N2'): route(mn, pts, 'M', 'R6c' if first else None, mid=False, tagpos=(6.9, 0.0)); first = False
first = True
for k in RUT:
    if k.startswith('R6d'):
        for l, pts, lb in P_(k, None, 'N2'): route(mn, pts, 'M', 'R6d' if first else None, mid=False, tagpos=(3.0, 0.0)); first = False
first = True
for k in RUT:
    if k.startswith('R6e'):
        for l, pts, lb in P_(k, None, 'N2'): route(mn, pts, 'M', 'R6e' if first else None, mid=False, tagpos=(1.3, 0.0)); first = False
first = True
for k in RUT:
    if k.startswith('R6c-S'):
        for l, pts, lb in P_(k, None, 'N2s'): route(ms, pts, 'M', 'R6c-S' if first else None, mid=False, tagpos=(9.5, 0.0)); first = False
for l, pts, lb in P_('R6b|P60', 'pasillo E3', 'N2'): route(ms, pts, 'M', 'R6b', mid=False, tagpos=(5.7, 0.55))
for v in (mn, ms):
    for sg in (1, -1): v.line(6.5, sg*1.65, 9.0, sg*1.65, 'CUELLO', lw=70)
    v.text(7.75, 1.86, 'cara exterior de motores 0,13-0,31: no es ruta (ACEPTADA)', 1.0, 'CUELLO', 'C') if v is mn else None
    dim(v, (7.5, -0.55), (7.5, 0.55)); v.text(7.58, 0.0, '1,10', 1.4, 'COTAS', 'L') if False else None
dim(mn, (7.6, -0.55), (7.6, 0.55), '', off=0); mn.text(7.66, -0.28, 'pasillo E3 1,10', 1.2, 'COTAS', 'L')
dim(mn, (9.0, 0.9), (10.0, 0.9)); leader(mn, (9.5, 0.9), (9.2, 1.3), 'frente 0,75 (circulo) / 1,04-1,11', 1.2)
dim(mn, (2.0, 0.95), (2.64, 0.95)); leader(mn, (2.3, 0.95), (1.2, 1.25), 'TAB-BH1 0,64', 1.2, al='R')
dim(mn, (3.8, 0.55), (3.8, 1.87), '', off=0); leader(mn, (3.8, 1.2), (3.2, 1.95) , 'corredor a boca TF 0,61-0,64', 1.1, al='R')
leader(mn, (4.7, 0.0), (4.0, -0.05), 'BAT 1,05', 1.1, al='R'); dim(mn, (0.8, 0.3), (0.8, 1.3), '', off=0); leader(mn, (0.8, 0.8), (0.4, 1.0), 'servo 0,70', 1.1)
dim(ms, (9.0, 0.0), (9.7, 0.0)); dim(ms, (9.0, 0.42), (10.0, 0.42)); leader(ms, (9.5, 0.42), (8.6, 1.9), 'frente motor 1,11 (E) / 1,04 (B)', 1.2)
p_plan(mn, 7.0, 0.0, 90, .25, .15); p_plan(mn, 3.0, 0.1, 90, .25, .15); mn.text(7.0, 0.35, 'P50', 1.0, 'PERSONAS', 'C')
p_plan(ms, 9.45, 0.0, 90, .25, .15)

# =============================================================================================== N3 PAÑOL / PROA
pV = vp(805, 13.8, 580)
ptitle(pV, 13.8, 2.75, 'N3 - PANOL E5 / CAJA DE CADENAS E6', 'piso E5 +1,00; escotilla ESC_PP; h libre 1,51')
hull_floor(pV, 14.0, 20.8, 1.6)
for x in (14.0, 18.0): pV.line(x, -float(c.semimanga(x, 1.6)[0]), x, float(c.semimanga(x, 1.6)[0]), 'ESTRUCTURA', lw=70)
pV.text(14.0, -2.0, 'BH4', 1.1, 'TEXTO', 'C'); pV.text(18.0, -2.0, 'BH5 colision', 1.1, 'TEXTO', 'C')
for k in ('PANOL_E5_E', 'PANOL_E5_B1', 'PANOL_E5_B2', 'CAJA_CAD'):
    e = EQ[k]; pV.rect(e['x0'], e['y0'], e['x1'], e['y1'], 'EQUIPOS', lw=35); pV.text((e['x0']+e['x1'])/2, (e['y0']+e['y1'])/2, 'CAJA DE CADENAS' if k == 'CAJA_CAD' else 'modulo de estiba', 1.0, 'TEXTO', 'C')
for sg_ in (1, -1):
    pts_ch = [(x, sg_ * min(1.0, float(c.semimanga(x, 1.0)[0]) - 0.03)) for x in np.arange(16.35, 17.81, 0.05) if not np.isnan(c.semimanga(x, 1.0)[0])]
    if len(pts_ch) > 2: pV.poly(pts_ch, 'EQUIPOS', lt='DASHED', lw=25)
pV.text(17.1, 1.2, 'chaflan de fondo (A3-118)', 0.9, 'TEXTO', 'C')
for k in ('CAJA_CAD_P',):
    e = EQ[k]; pV.rect(e['x0'], e['y0'], e['x1'], e['y1'], 'EQUIPOS', lw=35)
hatch_hole(pV, ESCD['ESC_PP']['abertura']); ladder_plan(pV, 15.6, -0.7); pV.text(15.6, -1.15, 'ESC_PP', 1.0, 'ESCALERAS', 'C')
pV.rect(14.6, -0.35, 16.0, 0.35, 'SEGURIDAD', lt='DASHED', lw=25); pV.text(15.3, 0.0, 'balsa (arriba)', 0.9, 'SEGURIDAD', 'C')
hatch_hole(pV, {'x0': 18.35, 'x1': 18.95, 'y0': -0.3, 'y1': 0.3}); pV.text(18.65, 0.45, 'ESC_CAD (cubierta)', 0.9, 'ESCALERAS', 'C')
for l, pts, lb in P_('R10a|P50', None, 'N3'): route(pV, pts, 'M', 'R10a', mid=False, tagpos=(15.6, -0.7))
dim(pV, (15.0, -0.45), (15.9, -0.45)) if False else None
leader(pV, (15.45, -0.42), (14.4, 0.15), 'pozo 0,62 (R10a)', 1.3)
dim(pV, (14.2, -0.45), (14.2, 0.45)); pV.text(14.27, 0.0, '0,90', 1.3, 'COTAS', 'L')
dim(pV, (17.0, -0.45), (17.0, 0.45)); pV.text(17.07, 0.0, '0,90', 1.3, 'COTAS', 'L')
p_plan(pV, 16.5, 0.0, 90, .25, .15); pV.text(16.5, 0.28, 'P50', 1.0, 'PERSONAS', 'C')
pV.text(14.0, 2.1, 'ESC_CAD: caja de cadenas solo desde cubierta (BH5 sin aberturas)', 1.2, 'TEXTO', 'L')

# =============================================================================================== N4 TECHO
tV = vp(995, 7.2, 580)
ptitle(tV, 7.2, 2.75, 'N4 - TECHO / CUBIERTA DE SENALES (z 5,05)', 'R10d escala exterior, R10e S_TECHO y mastil')
tpoly = [(7.5, -1.6), (12.1, -1.6), (13.258, -1.0), (13.258, 1.0), (12.1, 1.6), (7.5, 1.6)]
tV.poly(tpoly, 'ESTRUCTURA', True, lw=70)
tV.poly([(7.65, -1.45), (12.0, -1.45), (13.1, -0.9), (13.1, 0.9), (12.0, 1.45), (7.65, 1.45)], 'EQUIPOS', True, lt='DASHED', lw=25); tV.text(10.4, 1.25, 'baranda h 0,90', 1.0, 'TEXTO', 'C')
tV.rect(8.75, -0.35, 9.45, 0.35, 'SEGURIDAD', lw=50); tV.text(9.1, 0.0, 'S_TECHO', 0.9, 'SEGURIDAD', 'C'); tV.text(9.1, -0.5, 'brazola 0,45', 0.9, 'SEGURIDAD', 'C')
tV.circle(8.3, 0.0, 0.15, 'EQUIPOS', lw=50); tV.text(8.3, 0.28, 'mastil', 0.9, 'TEXTO', 'C')
tV.rect(7.5, -1.475, 7.8, -1.025, 'ESCALERAS', lw=35); tV.text(7.65, -1.7, 'ESC_TECHO_EXT', 0.9, 'ESCALERAS', 'L')
for (x, y) in ((12.4, 0.0), (12.4, 1.3), (12.4, -1.3)): tV.circle(x, y, 0.15, 'SEGURIDAD', lw=35)
tV.text(12.4, 0.3, 'hongo', 0.9, 'SEGURIDAD', 'C')
for l, pts, lb in P_('R10d|P50', None, 'N4'): route(tV, pts, 'M', 'R10d', mid=False, tagpos=(7.9, -1.0))
for l, pts, lb in P_('R10e|P50', None, 'N4'): route(tV, pts, 'M', 'R10e', mid=False, tagpos=(8.6, 0.5))
dim(tV, (7.5, -0.7), (8.15, -0.7)) if False else None
dim(tV, (8.45, 0.0), (8.75, 0.0)) if False else None
leader(tV, (8.0, 0.9), (9.5, 1.65), 'ancho 1,15 (R10d) / 1,20 (R10e)', 1.2)
leader(tV, (8.6, 0.35), (10.0, 0.9), 'mastil 0,30 m a popa de la brazola', 1.1)
p_plan(tV, 10.5, 0.0, 90, .25, .15); tV.text(10.5, 0.3, 'P50', 1.0, 'PERSONAS', 'C')
tV.text(7.2, -2.1, 'tapa S_TECHO 0,60 x 0,60 | escala vertical 0,45 con separacion <= 0,30', 1.1, 'TEXTO', 'L')

# =============================================================================================== PERFIL DE ESCALERAS Y ALTURAS LIBRES
fV = vp(555, 7.0, 388)
fV.text(7.0, 5.3, 'PERFIL: escaleras, rellanos, tapas, alturas', 2.4, 'TEXTO', 'L')
xs_ = np.arange(7.0, 14.21, 0.05)
fV.poly([(float(x), float(c.zk(x))) for x in xs_], 'CASCO', lw=50)
fV.poly([(float(x), zcub(float(x))) for x in xs_], 'CASCO', lw=50)
fV.line(7.0, 0.7, 10.0, 0.7, 'ESTRUCTURA', lw=50); fV.line(10.0, 0.36, 14.2, 0.36, 'ESTRUCTURA', lw=50)
fV.line(10.0, 0.0, 10.0, zcub(10.0), 'ESTRUCTURA', lw=70); fV.line(14.0, 0.0, 14.0, zcub(14.0), 'ESTRUCTURA', lw=70)
fV.text(10.0, 0.15, 'BH3', 1.0, 'TEXTO', 'C'); fV.text(14.0, 0.15, 'BH4', 1.0, 'TEXTO', 'C'); fV.text(8.5, 0.2, 'E3 +0,70', 1.1, 'COTAS', 'C'); fV.text(12.0, 0.15, 'E4 +0,36', 1.1, 'COTAS', 'C')
fV.line(7.5, ZC, 13.0, ZC, 'ESTRUCTURA', lw=70); fV.line(7.5, ZC, 7.5, ZCI, 'ESTRUCTURA', lw=70)
fV.poly([(7.5, ZT), (13.308, ZT), (13.308, 4.95), (13.0, 3.8)], 'ESTRUCTURA', lw=70); fV.line(7.5, ZCI, 13.3, ZCI, 'ESTRUCTURA', lw=25)
fV.rect(12.2, ZC, 12.9, ZC + 0.85, 'EQUIPOS', lw=35); fV.text(12.55, ZC + 0.42, 'consola', 1.0, 'TEXTO', 'C')
for xr, xf in sorted({(b['x_respaldo'], b['x_frente']) for b in d['cabina']['butacas']}):
    fV.rect(xr, ZC, xf, ZC + 0.45, 'EQUIPOS', lw=25); fV.rect(xr, ZC, xr + 0.08, ZC + 1.05, 'EQUIPOS', lw=25)
fV.text(8.7, 3.75 + 0.0, 'butacas', 1.0, 'TEXTO', 'C')
for k_ in ('ESC_SM', 'ESC_ALOJ'):
    e = ESCD[k_]; pel = e['peldanos']; pts = [(pel[0]['x'], pel[0]['z'])]
    sg = 1 if pel[-1]['x'] > pel[0]['x'] else -1
    for p in pel: fV.line(p['x'] - sg*e['huella_g']/2, p['z'], p['x'] + sg*e['huella_g']/2, p['z'], 'ESCALERAS', lw=35)
    fV.line(pel[0]['x'], pel[0]['z'], pel[-1]['x'], pel[-1]['z'], 'ESCALERAS', lw=25)
    Lh = math.hypot(pel[-1]['x'] - pel[0]['x'], pel[-1]['z'] - pel[0]['z']); ux, uz = (pel[-1]['x'] - pel[0]['x'])/Lh, (pel[-1]['z'] - pel[0]['z'])/Lh
    nx, nz = -uz, ux
    if nz < 0: nx, nz = -nx, -nz
    fV.line(pel[0]['x'] + nx*0.95, pel[0]['z'] + nz*0.95, pel[-1]['x'] + nx*0.95, pel[-1]['z'] + nz*0.95, 'ESCALERAS', lw=50)
    for p in pel[::3]: fV.line(p['x'], p['z'], p['x'] + nx*0.95, p['z'] + nz*0.95, 'ESCALERAS', lw=9)
fV.text(8.35, 1.1, '51,3 grados', 1.4, 'ESCALERAS', 'R'); fV.text(8.05, 0.86, 'ESC_SM: 10 x 0,225 / 0,18', 1.1, 'ESCALERAS', 'R')
fV.text(8.2, 0.65, 'g+2h = 0,630 (600-660)', 1.1, 'ESCALERAS', 'R') if False else None
fV.text(11.15, 1.9, '59,3 grados', 1.4, 'ESCALERAS', 'L'); fV.text(11.45, 1.66, 'ESC_ALOJ: 11 x 0,235 / 0,14; g+2h = 0,611', 1.1, 'ESCALERAS', 'L')
fV.text(9.4, 3.9, 'ESC_SM g+2h = 0,630', 1.1, 'ESCALERAS', 'C')
dim(fV, (9.95, ZC + 0.12), (10.55, ZC + 0.12)); fV.text(10.25, ZC + 0.3, 'rellano 0,60', 1.2, 'COTAS', 'C')
fV.line(9.95, ZC, 9.95, ZC + 0.6, 'CUELLO', lt='DASHED', lw=50); fV.text(9.9, ZC + 0.7, 'tapa ESC_SM abierta (solo puerto)', 1.0, 'CUELLO', 'R')
fV.line(12.2, ZC, 12.2, ZC + 0.6, 'CUELLO', lt='DASHED', lw=50); fV.text(12.25, ZC + 0.7, 'tapa ESC_ALOJ', 1.0, 'CUELLO', 'L')
fV.rect(8.8, ZCI - 0.02, 9.4, ZT + 0.45, 'SEGURIDAD', lt='DASHED', lw=25); fV.text(9.1, ZT + 0.55, 'S_TECHO brazola 0,45', 1.0, 'SEGURIDAD', 'C')
fV.line(8.3, ZT, 8.3, 8.05 if False else ZT + 0.6, 'EQUIPOS', lw=50); fV.text(8.3, ZT + 0.7, 'mastil x 8,30', 1.0, 'TEXTO', 'C')
# personas de 1,75 m y alturas libres
persona_agachada(fV, 7.15, 0.7, 1); fV.text(7.3, 0.55, '', 1)
persona_perfil(fV, 13.0, 0.36, mirar=-1); persona_perfil(fV, 10.7, ZC, mirar=1); persona_perfil(fV, 8.55, ZC, mirar=-1)
cota_v(fV, 0.7, 2.36, 7.0, 'h E3 1,66', -0.0, h=1.2); cota_v(fV, 0.36, 2.361, 13.55, 'h E4 2,001', 0.0, h=1.2)
cota_v(fV, ZC, ZCI, 13.45, 'h cabina 2,00', 0.0, h=1.2)
cota_v(fV, ZC, ZC + 1.95, 7.9, 'puerta 1,95', 0.0, h=1.2)
fV.text(7.2, 1.45, 'persona 1,75 m agachada', 1.0, 'PERSONAS', 'L'); fV.text(13.1, 1.7, 'persona 1,75 m', 1.0, 'PERSONAS', 'L'); fV.text(11.2, 4.85, 'persona 1,75 m', 1.0, 'PERSONAS', 'L')
fV.text(9.6, 2.2, 'margen de cabeza ESC_SM 0,144 / ESC_ALOJ 0,191 m', 1.1, 'COTAS', 'C')
fV.line(7.0, 0, 14.2, 0, 'EJES'); fV.text(7.0, -0.2, 'LB z = 0', 1.1, 'TEXTO', 'L')

# =============================================================================================== TABLA DE ESCALERAS
def wrap(txt, n):
    out, cur = [], ''
    for w_ in str(txt).split():
        if len(cur) + len(w_) + 1 > n and cur: out.append(cur); cur = w_
        else: cur = (cur + ' ' + w_).strip()
    if cur: out.append(cur)
    return out or ['']

def tabla(x0, ytop, cols, filas, hdr, h=1.9, hdr_h=2.1, fills=None, bold_rows=()):
    """tabla en papel (mm): cols = anchos; devuelve y inferior. Texto con ajuste por caracteres (0,56 h por caracter)."""
    W_ = sum(cols); y = ytop
    def fila(cells, hh, is_h=False, red=False):
        nonlocal y
        nl = [wrap(t, max(3, int((cw - 1.6) / (0.56 * hh)))) for t, cw in zip(cells, cols)]
        n = max(len(a) for a in nl); rh = n * hh * 1.25 + 1.6
        xx_ = x0
        for cw, lines in zip(cols, nl):
            for i, ln in enumerate(lines): paper(msp, xx_ + 0.8, y - 0.8 - hh * 1.25 * (i + 1) + hh * 0.3, ln, hh, 'COTAS' if red else 'TEXTO')
            paper_line(msp, xx_, y, xx_, y - rh, 'TABLA', 13); xx_ += cw
        paper_line(msp, x0 + W_, y, x0 + W_, y - rh, 'TABLA', 13)
        y -= rh; paper_line(msp, x0, y, x0 + W_, y, 'TABLA', 25 if is_h else 13)
    paper_line(msp, x0, y, x0 + W_, y, 'TABLA', 35)
    fila(hdr, hdr_h, True)
    for i, f in enumerate(filas): fila(f, h, red=(i in bold_rows))
    paper_line(msp, x0, y, x0 + W_, y, 'TABLA', 35)
    return y

esc_rows = []
for k_ in ('ESC_SM', 'ESC_ALOJ'):
    e = ESCD[k_]
    esc_rows.append([k_, 'escala inclinada %.1f grados; sube a %s' % (e['pendiente_deg'], 'popa' if k_ == 'ESC_SM' else 'proa'), '%d x %.3f / %.2f' % (e['contrahuellas'], e['contrahuella_h'], e['huella_g']),
                     '%d' % round((e['huella_g'] + 2*e['contrahuella_h'])*1000), '%.2f' % e['ancho'], 'rellano 0,60 compartido; cabeza %.3f m; tapa trabada' % e['margen_cabeza_h_min']])
for k_ in ('ESC_E3', 'ESC_AUX', 'ESC_AUX2', 'ESC_POP', 'ESC_EMERG', 'ESC_PP', 'ESC_TECHO_INT', 'ESC_TECHO_EXT'):
    e = ESCD[k_]; ab = e.get('abertura') or {}
    esc_rows.append([k_, 'escala vertical 90 grados', '%d x %.3f' % (e['peldanos_n'], e['separacion_peldanos_m']), '-', '%.2f' % e['ancho'],
                     ('abertura %.2f x %.2f m' % (ab['x1']-ab['x0'], ab['y1']-ab['y0'])) if ab else 'exterior; libre detras 0,15'])
paper(msp, 760, 520, 'ESCALAS: pendiente, peldanos y rellanos (ISO 14122-3, analogia)', 3.0, 'TEXTO')
ytab = tabla(760, 516, [27, 62, 34, 20, 15, 235 - 27 - 62 - 34 - 20 - 15 + 80 - 80], esc_rows, ['Escala', 'Tipo / pendiente', 'n x h / g (m)', 'g+2h (mm)', 'Ancho (m)', 'Observaciones'], h=1.7)

# =============================================================================================== TABLA DE EVACUACION Y SIMBOLOGIA (arriba a la derecha)
def evmax(scn, pred=lambda r: True):
    xs = [float(r['t_reunion_s']) for r in EVAC if r['escenario'] == scn and r['t_reunion_s'] and pred(r)]
    return max(xs) if xs else float('nan')
ev_c, ev_p = evmax('central'), evmax('pesimista')
cab_c = evmax('central', lambda r: r['persona'][0] in 'PT' and 'maquinista' not in r['persona']); cab_p = evmax('pesimista', lambda r: r['persona'][0] in 'PT' and 'maquinista' not in r['persona'])
fmt = lambda v: ('%.1f' % v).replace('.', ',')
paper(msp, 590, 828 - 12, 'R8 EVACUACION A BALSA / PUESTO DE REUNION [EST] (c06_evac, A* real)', 3.0, 'TEXTO')
ev_rows = [['central (reaccion 10 s, chaleco 30 s, 1,0 / 0,8 m/s)', fmt(ev_c), fmt(cab_c), fmt(180 - ev_c), 'domina el durmiente en E4 (100 s hasta ESC_EMERG; reunion 120 s)'],
           ['pesimista (15 s, chaleco 60 s, 0,7 / 0,6 m/s)', fmt(ev_p), fmt(cab_p), fmt(180 - ev_p), 'idem; con bloqueo de babor, popa o lateral E: sin cambio'],
           ['modelo simple c04_evacuacion (central / pesimista)', '70,7 / 123,4', '-', '109 / 57', 'sin cola ni durmientes: menor que A* real; se cita solo como contraste']]
paper(msp, 590, 802, 'Limite: 180 s (Agregado 4 de la Ord. 4-17; 4.6.2.11). Todo [EST] (velocidades, tiempos de reaccion y chaleco).', 2.1, 'TEXTO')
yy = tabla(590, 800, [105, 28, 30, 28, 190], ev_rows, ['Escenario', 'T max (s)', 'cabina (s)', 'margen (s)', 'Observaciones'], h=1.8)
paper(msp, 590, yy - 5, 'T max = ultimo en llegar al puesto de reunion; "cabina" = ultimo de los 11 de cabina. Maquinista de E3: 62,7 s (ESC_E3; 63 s por ESC_SM).', 2.0, 'TEXTO')
# simbologia
sx, sy = 590, 735
paper(msp, sx, sy, 'SIMBOLOGIA', 3.0, 'TEXTO')
items = [('RUTA_FREC', 'ruta de operacion frecuente (R1-R5, R7, R9, R10b, R11a S_POP, R12 cabeceras)'), ('RUTA_MANT', 'ruta de mantenimiento ocasional (R6, R10a/c/d/e, R11, R12 bocas)'),
         ('RUTA_EMERG', 'ruta de emergencia / evacuacion R8 (cian)'), ('CUELLO', 'cota roja = ancho libre minimo en el cuello (m); rojo grueso = cuello aceptado'),
         ('PERSONAS', 'persona en planta: elipse de hombros 0,50 x 0,30 (P50) / 0,60 x 0,35 (P60); en perfil 1,75 m'), ('SEGURIDAD', 'puertas con hoja abierta, escapes, balsa, puesto de reunion'),
         ('ESCALERAS', 'escalas (peldanos), aberturas y tapas (trazos = cerrada)'), ('EQUIPOS', 'butacas, consola, motores, baterias, panoles'), ('TANQUES', 'tanques y bocas de hombre')]
for i, (lay, txt) in enumerate(items):
    yq = sy - 7 - i * 6.6
    msp.add_line((sx * 40, yq * 40), ((sx + 16) * 40, yq * 40), dxfattribs={'layer': lay, 'lineweight': 70})
    paper(msp, sx + 19, yq - 1.0, txt, 2.1, 'TEXTO')
paper(msp, sx + 330, sy - 5, 'Capas: RUTA_FREC, RUTA_MANT, RUTA_EMERG, CUELLO, COTAS, PERSONAS,', 2.0, 'TEXTO')
paper(msp, sx + 330, sy - 9, 'ESCALERAS, SEGURIDAD, EQUIPOS, TANQUES, ESTRUCTURA, CASCO, TEXTO.', 2.0, 'TEXTO')
paper(msp, sx + 330, sy - 15, 'Ejes: x desde el espejo (+ proa), y + estribor, z desde la linea base.', 2.0, 'TEXTO')
paper(msp, sx + 330, sy - 19, 'Persona 1,75 m, hombros 0,50 m; E3 1,66 m: se circula agachado (A3-41).', 2.0, 'TEXTO')
# barra de escala 0-5 m (1:40: 1 m = 25 mm)
bx, by = sx + 330, sy - 40
for i in range(5):
    paper_rect(msp, bx + i*25, by, bx + (i+1)*25, by + 2, 'TEXTO', 18)
    if i % 2 == 0: msp.add_solid([((bx + i*25)*40, by*40), ((bx + (i+1)*25)*40, by*40), ((bx + i*25)*40, (by+2)*40), ((bx + (i+1)*25)*40, (by+2)*40)], dxfattribs={'layer': 'TEXTO'})
    paper(msp, bx + i*25, by + 3, str(i), 2.2, 'TEXTO', 'C')
paper(msp, bx + 125, by + 3, '5 m', 2.2, 'TEXTO', 'C'); paper(msp, bx, by - 4, 'ESCALA GRAFICA 1:40', 2.2, 'TEXTO')

# =============================================================================================== TABLAS DE RUTAS
def grp(pref, exact=False):
    return [r for r in CSV if (r['ruta'] == pref if exact else r['ruta'].startswith(pref))]
def minw(rows):
    v = [float(r['ancho_min_m_v11']) for r in rows if r['ancho_min_m_v11']]; return min(v) if v else None
def minh(rows):
    v = [float(r['altura_min_m']) for r in rows if r['altura_min_m']]; return min(v) if v else None
def cumple(rows):
    na = sum(1 for r in rows if r['estado_v11'].startswith('NO CUMPLE')); n = len(rows)
    return 'SI (%d filas)' % n if na == 0 else 'SI, %d de %d filas aceptadas con justificacion' % (na, n)
f2 = lambda v: '-' if v is None else ('%.2f' % v).replace('.', ',')
RT = [
 ('R1', 'R1 ', False, 'embarco proa/popa E-B (4 puntos) -> puerta -> butaca P1-P8 (todas ocupadas)', '>= 0,50 m (4.6.2.1 holgura entre filas; 4.6.2.4); puerta 1,90 m'),
 ('R2', 'R2 ', False, 'tripulantes T1-T3: puesto -> cubierta de embarco y vuelta', '>= 0,70 m (4.6.1, 4.4.2.3); 1,90 m'),
 ('R3', 'R3 ', False, 'cubierta <-> cabina por S_POP / S_LAT_E / S_LAT_B (umbral 0,494 / 0,484 m, 1 paso)', '>= 0,70 m; umbral >= 450 mm (4.5); agarraderas (4.4.2.2)'),
 ('R4', 'R4', True, 'cabina <-> alojamiento por ESC_ALOJ (59,3 grados), desde las 11 butacas', '>= 0,60 m; escala 45-75 grados; g+2h 600-660 mm'),
 ('R5', 'R5 ', False, 'rellano de ESC_ALOJ -> toilette y cocina (bajo cubierta, E4, A3-104) y vuelta; paso con el cocinero trabajando', '>= 0,60 m [EST] (4.6.3; A3-104); frente WC >= 0,50; h >= 1,90 m en toilette'),
 ('R6', 'R6', False, 'cabina/cubierta -> E3 (ESC_SM, ESC_E3), mantenimiento E3/E2/E1 (a-e, servicio con ESC_SM rebatida)', '>= 0,60 m [EST] (F11 HSC 4.7.13, analogia); agachado'),
 ('R7', 'R7 ', False, 'pasillos laterales de cubierta, areas de embarco, puesto de reunion', '>= 0,70 m (4.4.2.3); 0,35 m2/persona'),
 ('R8', None, False, 'EVACUACION: cabina, 2 durmientes y maquinista -> puesto de reunion -> balsa', '<= 180 s (Agregado 4); ventana de escape 0,60 x 0,80 m'),
 ('R9', 'R9 ', False, 'tripulante con mar: butaca -> molinete / amarre y vuelta (ancho dinamico 0,50 + 2 x 0,10)', '>= 0,70 m (4.6.2.2)'),
 ('R10', 'R10', False, 'proa y techo: panol E5 (ESC_PP), molinete, caja de cadenas (ESC_CAD), techo por ESC_TECHO_EXT y S_TECHO', '>= 0,60 m (0,70 m en cubierta; 0,50 m S_TECHO)'),
 ('R11', 'R11', False, 'tapas abiertas: ESC_ALOJ sola (a), ESC_SM sola (b), ambas (c, prohibido)', '>= 0,60 m [EST]; traba mutua'),
 ('R12', 'R12', False, 'E4: pie de ESC_ALOJ -> cabeceras de cuchetas y bocas de TAD / TAN / TAG', '>= 0,60 m [EST]; h >= 1,80 m')]
rows = []
for rid, pref, ex, od, req in RT:
    if rid == 'R8':
        rows.append([rid, od, '0,60 (ventana)', '0,80', req, 'SI: %s / %s s (margen %s / %s s)' % (fmt(ev_c).replace(',0', ''), fmt(ev_p), fmt(180 - ev_c), fmt(180 - ev_p))]); continue
    g = grp(pref, ex)
    if rid == 'R10': g = [r for r in CSV if r['ruta'].startswith('R10')]
    rows.append([rid, od, f2(minw(g)), f2(minh(g)), req, cumple(g)])
paper(msp, 15, 372, 'TABLA DE RUTAS (circulacion_c06.csv, P50/P60; ancho = minimo de las filas del grupo; altura libre minima; %d filas: %d cumplen, %d aceptadas)' % (len(CSV), sum(1 for r in CSV if r['estado_v11'] == 'CUMPLE'), sum(1 for r in CSV if r['estado_v11'].startswith('NO CUMPLE'))), 3.0, 'TEXTO')
yt = tabla(15, 368, [13, 250, 30, 22, 150, 100], rows, ['Ruta', 'Origen - destino', 'Ancho min. (m)', 'h min. (m)', 'Requisito', 'Cumple'], h=2.3, hdr_h=2.4)

ACE = [('R6c cara EXTERIOR de motor E y B (P50, 2 filas)', 'sin ruta (0,13-0,31 m de piso contra el forro)', 'No es ruta necesaria: filtros, bomba de agua, correas y alternador estan al frente e interior (manual [NV]); alternativa para la alumna: ninguna minima.'),
       ('R11a S_LAT_E y S_LAT_B (P50 y P60, 4 filas)', '0,42-0,50 m', 'Cuello de esquina butaca P6/P7 - borde de la abertura de ESC_ALOJ (0,41-0,42 esquina a esquina, A7: 0,418; A3 media 0,50 por rayo perpendicular: diferencia de definicion, A3-100). Se ingresa al alojamiento por S_POP (0,70 m).'),
       ('R11c ambas tapas abiertas (P50 y P60, 2 filas)', '0,42 m', 'Se PROHIBE con traba mecanica mutua [NV herraje] y cartel: cada tapa cumple abierta sola (R11a/b). ESC_SM abierta solo en puerto y sin pasajeros (CI06 de A7).'),
       ('R12 BOCA_TAD (P50, 1 fila)', '0,38 m', 'TAD (agua dulce, 200 L) en el bolsillo de popa de estribor de E4 (x 10,3-11,1), junto al cuerpo de la escala: franja de 0,35 m (A3-104); boca de limpieza de uso anual, llenado por cubierta; pasa de perfil. Alternativas: escala a 0,50 m o intercambiar TAD con TAG.')]
paper(msp, 15, yt - 5, 'LAS 9 FILAS ACEPTADAS (NO CUMPLE - aceptada con justificacion; A3-97, A3-100; A7 C0-CI22...26 coincide)', 3.0, 'TEXTO')
yt2 = tabla(15, yt - 8, [120, 45, 400], [[a, b, cc] for a, b, cc in ACE], ['Ruta (filas)', 'Ancho (m)', 'Justificacion'], h=2.3, hdr_h=2.4, bold_rows=(0, 1, 2, 3))
notas = ['DEFINICIONES (A3 vs A7): A3 mide el ancho con un rayo perpendicular a la ruta sobre el mapa sin erosionar; A7 con el circulo inscripto (distancia esquina a esquina) y punto de llegada exacto: A3 0,50 vs A7 0,42 (R11a), A3 1,04-1,11 vs A7 0,75 (frente de motores), A3 0,64 vs A7 0,52 (BH2). Ambas son validas y cumplen >= 0,60 o quedan aceptadas.',
         'CONDICIONES DE USO: ESC_SM abierta solo en puerto y sin pasajeros; nunca ambas tapas a la vez; mastil abatible; umbral de 0,49 m en un paso con 2 agarraderas por lado y antideslizante (CI03: sin peldaño, A3-100); ventanas de escape con asa y estribo exteriores (3.a via).',
         'ABIERTOS [NV]: herraje de traba de tapas, rating 551 kW por motor, caja de reductor y carter, casco 12,5 t (ISO 12215-5/12216 en C3); cielo del tunel 0,124 m bajo la flotacion de C7 (C2). Servos de E1 en y +-0,85...1,65 (R6e 0,70 m, cumple). TAN 0,85 m en x 11,2-12,0 (A3-100/A4-76).  Tiempos de evacuacion [EST].']
yy = yt2 - 5
for t in notas:
    for ln in wrap(t, 195): paper(msp, 15, yy, ln, 2.4, 'TEXTO'); yy -= 4.0
    yy -= 1.2
rotulo(msp, 1180, 10, 'PRUEBAS DE CIRCULACION', 'Arreglo general FINAL v14 (A3-194), 4 niveles + perfil', 'C0-CI-01', escala='1:40 (A0)', rev='v14 (C0 FINAL)', fecha='2026-12-09', w=180, h=62)
exportar(doc, OUT, W, H, 200, recortes={
    'cubierta': (15, 654, 580, 836), 'cabina': (15, 526, 190, 655), 'tapas': (185, 526, 685, 655), 'alojamiento': (680, 526, 800, 655), 'panol': (800, 526, 990, 655), 'techo': (990, 526, 1180, 655),
    'maquinas': (15, 372, 550, 526), 'perfil': (550, 372, 760, 540), 'escaleras': (755, 372, 1180, 526), 'evacuacion_simbologia': (585, 640, 1180, 830), 'tablas': (10, 10, 1000, 378)})
print('OK', OUT)
