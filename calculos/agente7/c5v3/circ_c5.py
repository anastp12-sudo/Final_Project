"""Agente 7 - Verificacion independiente de circulacion interior/casillaje (C0, arreglo v10).
Entrada: calculos/agente3/salida_c04/arreglo_general.json (solo datos) y offsets_semimangas.csv.
Metodo: mapas de ocupacion rasterizados (2,5D: obstaculo + altura libre) por nivel; radio de
claridad por transformada de distancia; ancho libre de ruta = 2 x max-min radio (biseccion sobre
conectividad). Buffer de persona: 0,50 y 0,60 m (diametro). Salida: calculos/agente7/salida_circulacion/
No importa modulos de A3/A4."""
import json, csv, os, math, heapq
import numpy as np
from scipy import ndimage as ndi
from matplotlib.path import Path as MPath
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

R = '/home/claude/Final_Project/'
D = json.load(open(R + 'calculos/agente3/salida_c04/arreglo_general.json'))
OUT = R + 'calculos/agente7/c5v3/salida/'
os.makedirs(OUT, exist_ok=True)
LOG = []
def P(s):
    print(s); LOG.append(s)

DX = 0.02
perf = D['cubierta']['perfil']
px = np.array([p['x'] for p in perf]); pz = np.array([p['z_cub'] for p in perf]); ps = np.array([p['semimanga_cub'] for p in perf])
zc = lambda x: np.interp(x, px, pz)
sm = lambda x: np.interp(x, px, ps)
# semimanga del casco a z (offsets) para interiores
rows = [r for r in csv.reader(open(R + 'calculos/agente3/salida_c03/offsets_semimangas.csv')) if r and not r[0].startswith('#')]
hdr = rows[0]; data = rows[1:]
zs = [float(h.split('=')[1]) for h in hdr if h.startswith('y@z=')]
ox = np.array([float(r[1]) for r in data])
def hull_y(x, z):
    out = []
    for r in data:
        ys = [(zz, float(v)) for zz, v in zip(zs, r[8:]) if v != '']
        if not ys: out.append(0.0); continue
        out.append(np.interp(z, [a for a, b in ys], [b for a, b in ys]))
    return np.interp(x, ox, out)

class Grid:
    def __init__(s, x0, x1, y0, y1, dx=DX):
        s.x0, s.y0, s.dx = x0, y0, dx
        s.nx = int(round((x1 - x0) / dx)); s.ny = int(round((y1 - y0) / dx))
        s.xc = x0 + (np.arange(s.nx) + .5) * dx; s.yc = y0 + (np.arange(s.ny) + .5) * dx
        s.X, s.Y = np.meshgrid(s.xc, s.yc, indexing='ij')
        s.free = np.zeros((s.nx, s.ny), bool)
        s.head = np.full((s.nx, s.ny), 99.0)   # altura libre sobre el piso [m]
    def poly(s, pts, val=True):
        m = MPath(pts).contains_points(np.c_[s.X.ravel(), s.Y.ravel()]).reshape(s.X.shape)
        s.free = np.where(m, val, s.free); return m
    def rect(s, xa, xb, ya, yb, free=False, head=None):
        m = (s.X >= xa) & (s.X <= xb) & (s.Y >= ya) & (s.Y <= yb)
        if head is None: s.free[m] = free
        else: s.head[m] = np.minimum(s.head[m], head)
        return m
    def rad(s, hmin=0.0):
        f = s.free & (s.head >= hmin)
        return ndi.distance_transform_edt(np.pad(f, 1))[1:-1, 1:-1] * s.dx
    def idx(s, x, y):
        return int(round((x - s.x0) / s.dx - .5)), int(round((y - s.y0) / s.dx - .5))
    def widest(s, a, b, hmin=0.0, targets=None):
        """ancho libre max-min (2*radio) entre a y b (o cualquier celda de 'targets'); None si imposible"""
        rd = s.rad(hmin)
        ia = s.idx(*a)
        tg = targets if targets is not None else np.zeros_like(s.free)
        if targets is None: tg = np.zeros_like(s.free); tg[s.idx(*b)] = True
        lo, hi = 0.0, float(rd.max())
        def ok(r):
            lab, _ = ndi.label(rd >= r, structure=np.ones((3, 3)))
            la = lab[ia]
            return la > 0 and (lab[tg] == la).any()
        # radio minimo para que exista la celda (DX/2)
        if not ok(DX * 0.5): return None, None, rd
        for _ in range(22):
            mid = (lo + hi) / 2
            if ok(mid): lo = mid
            else: hi = mid
        return 2 * lo, lo, rd
    def path(s, a, b, rmin, hmin=0.0, targets=None):
        """camino mas corto (8-conexo) restringido a radio>=rmin; devuelve lista de celdas y longitud"""
        rd = s.rad(hmin); ok = rd >= rmin - 1e-9
        ia = s.idx(*a)
        tg = targets
        if tg is None:
            tg = np.zeros_like(ok); tg[s.idx(*b)] = True
        dist = np.full(ok.shape, np.inf); prev = {}
        dist[ia] = 0; pq = [(0.0, ia)]
        nb = [(1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, 1.4142), (1, -1, 1.4142), (-1, 1, 1.4142), (-1, -1, 1.4142)]
        end = None
        while pq:
            d, c = heapq.heappop(pq)
            if d > dist[c]: continue
            if tg[c]: end = c; break
            for dx_, dy_, w in nb:
                n = (c[0] + dx_, c[1] + dy_)
                if 0 <= n[0] < s.nx and 0 <= n[1] < s.ny and ok[n]:
                    nd = d + w * s.dx
                    if nd < dist[n]: dist[n] = nd; prev[n] = c; heapq.heappush(pq, (nd, n))
        if end is None: return None, None
        p = [end]
        while p[-1] != ia: p.append(prev[p[-1]])
        return p[::-1], dist[end]
    def at(s, c): return (s.xc[c[0]], s.yc[c[1]])
    def bn(s, pt, R=0.45, hmin=0.0):
        rd = s.rad(hmin); m = ((s.X - pt[0]) ** 2 + (s.Y - pt[1]) ** 2 <= R * R) & s.free
        k = np.unravel_index(np.argmax(np.where(m, rd, -1)), rd.shape)
        return (s.xc[k[0]], s.yc[k[1]])

def route(g, nombre, a, b, hmin=0.0, targets=None, tag='', exact=False):
    if not exact:
        a = g.bn(a, 0.45, hmin)
        if b is not None: b = g.bn(b, 0.45, hmin)
    w, r, rd = g.widest(a, b, hmin, targets)
    if w is None:
        P(f'  {nombre}: RUTA IMPOSIBLE (ni con 0,02 m)'); return dict(nombre=nombre, w=None)
    p, L = g.path(a, b, r - 1e-6, hmin, targets)
    # cuello: celda del camino con radio minimo y altura minima
    rr = [rd[c] for c in p]; k = int(np.argmin(rr))
    hh = min(g.head[c] for c in p)
    res = dict(nombre=nombre, w=w, L=L, cuello=g.at(p[k]), hmin=hh, path=[g.at(c) for c in p])
    P(f'  {nombre}: ancho libre {w:.3f} m (cuello x={res["cuello"][0]:.2f} y={res["cuello"][1]:.2f}); L={L:.1f} m; ' +
      f'50:{"OK" if w >= .5 else "NO"} 60:{"OK" if w >= .6 else "NO"}; altura libre min en ruta {hh:.2f}' + tag)
    return res


RES = []
J = D['sistemas_c5']['componentes']
def comp(g, ids, z_floor):
    for k in ids:
        b = J[k]['caja']; g.rect(b[0], b[1], b[2], b[3])
EQ = {e['id']: e for e in D['equipos']}
# ---------------- E1 (piso 1,0): servos, BI1, waterlift (colgado a z 1,70-2,12: altura libre debajo 0,70 m)
P('=== A7 C5 v3 - E1 (piso z 1,00) ===')
g1 = Grid(0.0, 2.0, -1.9, 1.9)
for i, x in enumerate(g1.xc): g1.free[i, :] = np.abs(g1.yc) <= max(hull_y(x, 1.05) - 0.03, 0.0)
g1.head = np.array([[zc(x) - 0.09 - 1.0 for y in g1.yc] for x in g1.xc])
for k in ('SERVO_E', 'SERVO_B'): e = EQ[k]; g1.rect(e['x0'], e['x1'], e['y0'], e['y1'])
comp(g1, ['BI1'], 1.0)
for k in ('WL_E', 'WL_B'):
    b = J[k]['caja']; g1.rect(b[0], b[1], b[2], b[3], head=b[4] - 1.0)       # bajo el waterlift: 0,70 m de altura libre
ab = D['escaleras'][[e['id'] for e in D['escaleras']].index('ESC_POP')]['abertura']
P(f"  E1: altura libre neta sobre piso en x 1,0: {zc(1.0)-0.09-1.0:.3f} m; ESC_POP abertura x {ab['x0']}-{ab['x1']}, y {ab['y0']}..{ab['y1']}")
for hm in (0.0, 0.9):
    P(f'  -- hmin {hm} (altura libre exigida sobre el piso)')
    RES.append(route(g1, f'E1 pie ESC_POP (1,2;0) -> servo E (frente, 0,8; 0,70) h>={hm}', (1.2, 0.0), (0.8, 0.70), hmin=hm))
    RES.append(route(g1, f'E1 pie ESC_POP -> servo B (0,8; -0,70) h>={hm}', (1.2, 0.0), (0.8, -0.70), hmin=hm))
    RES.append(route(g1, f'E1 pie ESC_POP -> BI1 cara de crujia (1,65; 0,12) h>={hm}', (1.2, 0.0), (1.65, 0.12), hmin=hm))
for p0 in ((1.55, 0.0),):
    RES.append(route(g1, f'E1 pie A3 {p0} -> servo E (0,8; 0,70)', p0, (0.8, 0.70), hmin=0.0, exact=True))
    RES.append(route(g1, f'E1 pie A3 {p0} -> servo B (0,8; -0,70)', p0, (0.8, -0.70), hmin=0.0, exact=True))
    RES.append(route(g1, f'E1 pie A3 {p0} -> BI1 cara (1,65; 0,12)', p0, (1.65, 0.12), hmin=0.0, exact=True))
P(f'  separaciones directas (cajas): BI1-servo E: dx {EQ["SERVO_E"]["x1"]-J["BI1"]["caja"][0]:+.2f} (solapan en x), dy {EQ["SERVO_E"]["y0"]-J["BI1"]["caja"][3]:+.3f} m ; BI1 cara de proa a ESC_POP abertura (x1 1,5): {J["BI1"]["caja"][0]-ab["x1"]:+.2f} ; WL_E y 0,85-1,27 vs servo (y 0,85-1,65): ver arriba')
# ---------------- E2 (piso 0,90): + componentes C5 y cruces de tuberias (altura libre 1,35 m)
P('=== A7 C5 v3 - E2 (piso z 0,90) ===')
def build_e2(pipes=True, esc=True):
    g = Grid(2.0, 5.5, -2.0, 2.0)
    for i, x in enumerate(g.xc): g.free[i, :] = np.abs(g.yc) <= 1.87
    for e_ in D['equipos']:
        if e_.get('esp') == 'E2': g.rect(e_['x0'], e_['x1'], e_['y0'], e_['y1'])
    for t in D['tanques']:
        if t['id'] in ('TAC_L', 'TAC_S'): g.rect(t['x0'], t['x1'], (t['y_interior'] * t['signo_banda']) if t['signo_banda'] > 0 else -t['y_exterior_max'], t['y_exterior_max'] if t['signo_banda'] > 0 else -t['y_interior'])
    comp(g, ['PF_E', 'PF_B', 'BT', 'BL', 'MAN_L', 'BA4', 'SEP'], 0.9)
    g.head = zc(g.X) - 0.09 - 0.90
    if esc:   # escape aislado: eje z(x)=2,00+0,01*(x-0,15) [pend.], OD 0,30; |y| 0,85-1,15 -> altura libre bajo el tubo
        for sgn in (1, -1):
            m = (g.X >= 2.0) & (np.abs(g.Y - sgn * 1.0) <= 0.15)
            zb = 2.0 + 0.0108 * (g.X - 0.15) - 0.15
            g.head = np.where(m, np.minimum(g.head, zb - 0.9), g.head)
    if pipes:  # cruces: L_X x 3,5 (y -0,64..1,30; z 2,26 r 0,010), F_X_R x 4,38 (|y|<=1,74), F_X_S x 4,63 (|y|<=2,05) r 0,011
        for xx, ya, yb, r in ((3.5, -0.64, 1.30, 0.010), (4.38, -1.74, 1.74, 0.011), (4.63, -2.05, 2.05, 0.011)):
            m = (np.abs(g.X - xx) <= 0.03) & (g.Y >= ya) & (g.Y <= yb)
            g.head = np.where(m, np.minimum(g.head, 2.26 - r - 0.9), g.head)
    return g
for tag, kw in (('sin cruces de tuberia ni escape (control, como v2)', dict(pipes=False, esc=False)), ('con escape y cruces (v3)', dict())):
    g2 = build_e2(**kw); P(f'  -- E2 {tag}')
    for hm in ((1.40, 1.30) if tag.startswith('sin') else (1.30, 0.90, 0.0)):
        RES.append(route(g2, f'E2 pie ESC_AUX (5,1;0) -> boca TF_E (3,8; 1,55) h>={hm}', (5.1, 0.0), (3.8, 1.55), hmin=hm, exact=True))
        RES.append(route(g2, f'E2 pie ESC_AUX (5,1;0) -> boca TF_B (3,8; -1,55) h>={hm}', (5.1, 0.0), (3.8, -1.55), hmin=hm, exact=True))
        RES.append(route(g2, f'E2 pie ESC_AUX (5,1;0) -> TAB (2,75; 0,30) h>={hm}', (5.1, 0.0), (2.75, 0.30), hmin=hm, exact=True))
        RES.append(route(g2, f'E2 pie ESC_AUX (5,1;0) -> CO2 (3,0; -0,30) h>={hm}', (5.1, 0.0), (3.0, -0.30), hmin=hm, exact=True))
        RES.append(route(g2, f'E2 pie ESC_AUX2 (2,15;0) -> ESC_AUX (5,1;0) h>={hm}', (2.15, 0.0), (5.1, 0.0), hmin=hm))
# pasillo BAT-TF estribor/babor (ancho entre BAT y TF a x 4,7)
P(f'  pasillo BAT_E-TF_E a x 4,7: TF_E y_int {[t for t in D["tanques"] if t["id"]=="TF_E"][0]["y_interior"]} - BAT_E y1 {EQ["BAT_E"]["y1"]} = {[t for t in D["tanques"] if t["id"]=="TF_E"][0]["y_interior"]-EQ["BAT_E"]["y1"]:.2f} m ; escape ocupa |y| 0,85-1,15 (z 1,85-2,15): proyeccion sobre el pasillo 0,00 m')
# ---------------- E5 (piso 1,0): BI2 en el modulo de estiba partido
P('=== A7 C5 v3 - E5 (panol, piso z 1,00) ===')
g5 = Grid(14.0, 18.0, -1.6, 1.6)
for i, x in enumerate(g5.xc): g5.free[i, :] = np.abs(g5.yc) <= max(hull_y(x, 1.05) - 0.03, 0.0)
g5.head = np.array([[zc(x) - 0.09 - 1.0 if True else 0 for y in g5.yc] for x in g5.xc])
for k in ('PANOL_E5_E', 'PANOL_E5_E2', 'PANOL_E5_B1', 'PANOL_E5_B2'): e = EQ[k]; g5.rect(e['x0'], e['x1'], e['y0'], e['y1'])
comp(g5, ['BI2'], 1.0)
a = [e for e in D['escaleras'] if e['id'] == 'ESC_PP'][0]['abertura']; ctr = ((a['x0'] + a['x1']) / 2, (a['y0'] + a['y1']) / 2)
P(f'  ESC_PP abertura x {a["x0"]}-{a["x1"]} y {a["y0"]}..{a["y1"]}; centro {ctr}; hull semimanga a z 1,05: x 14: {hull_y(14.0,1.05):.2f}, x 15,35: {hull_y(15.35,1.05):.2f}, x 17,8: {hull_y(17.8,1.05):.2f}')
for hm in (0.0, 0.9):
    RES.append(route(g5, f'E5 pie ESC_PP {ctr} -> BI2 cara de crujia (15,35; 0,20) h>={hm}', ctr, (15.35, 0.20), hmin=hm, exact=True))
    RES.append(route(g5, f'E5 pie ESC_PP -> centro panol (16,6; 0) h>={hm}', ctr, (16.6, 0.0), hmin=hm, exact=True))
RES.append(route(g5, 'E5 pie ESC_PP -> pasillo central frente a BI2 (15,35; 0,0)', ctr, (15.35, 0.0), hmin=0.0, exact=True))
rd5 = g5.rad(0.0); P(f'  E5: maximo circulo inscripto {2*rd5.max():.3f} m ; pasillo central entre modulos: y {EQ["PANOL_E5_B1"]["y1"]}..{EQ["PANOL_E5_E"]["y0"]} = {EQ["PANOL_E5_E"]["y0"]-EQ["PANOL_E5_B1"]["y1"]:.2f} m')
P(f'  estiba perdida: modulo E original x 14,2-17,8 y 0,45-1,00 z 1,0-1,8 = {(17.8-14.2)*0.55*0.8:.3f} m3 ; actual (partido) = {((15.0-14.2)+(17.8-15.7))*0.55*0.8:.3f} m3 ; perdida {(15.7-15.0)*0.55*0.8:.3f} m3 (A3: 0,31)')
open(OUT.replace('salida/', 'salida/') + 'circ_c5.txt', 'w').write('\n'.join(LOG))
