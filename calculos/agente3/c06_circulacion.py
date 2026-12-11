"""C0.6 / A3-91..  PRUEBA DE CIRCULACION (Agente 3) sobre el arreglo v10 -> v11 -> v13 (A3-104: cocina y toilette BAJO CUBIERTA, en E4) (salida_c04/arreglo_general.json).  [EST: modelo geometrico 2D]
Metodo: mapa de ocupacion 2D (celda 0,025 m) por nivel con obstaculos reales del JSON del arreglo; la persona es una elipse
(hombros x espesor) que se orienta segun el rumbo de marcha (4 rumbos: 0/45/90/135 grados), de modo que un cuerpo puede pasar "de perfil" por una
holgura de 0,40 m (entre filas) con su espesor y no con sus hombros.  Busqueda de rutas: A* de 8 vecinos sobre el mapa erosionado por la elipse
(con penalizacion por cercania a obstaculos para centrar la ruta).  Se mide ancho libre (rayo perpendicular a la ruta sobre el mapa SIN erosionar),
altura libre (raster de alturas), giros (diametro del mayor circulo libre en cada giro) y tiempos.
Personas: P50 = hombros 0,50 x espesor 0,30 (Ord. 4.6.2.4: 500 mm); P60 = 0,60 x 0,35 (chaleco/equipo puesto); CAM = camilla 0,60 x 2,00 (solo rumbos 0/90).
Unidades: m, s.  Ejes: x desde el espejo (+proa), y + estribor, z desde linea base.
Salidas: salida_c04/circulacion_*.png, circulacion_c06.csv, circulacion_c06_evac.csv, circulacion_c06.txt, filas CIRC en verificaciones_c04.csv.
Reproducir: cd calculos/agente3 && python3 c04_arreglo.py && python3 c06_circulacion.py
 v11 (A3-96): las correcciones de circulacion (antes 'AJ_*') ya estan en c04_arreglo.py / arreglo_general.json; este script evalua el JSON vigente y compara contra la linea base v10
 (salida_c04/circulacion_c06_v10_base.csv, resultados de A3-92). Rutas de operacion frecuente / mantenimiento ocasional / emergencia: columna 'clase'.
"""
import json, os, csv, math, heapq, sys
import numpy as np
from scipy import ndimage as ndi
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyArrowPatch
from matplotlib.path import Path
import casco as C
import c04_evacuacion as EV

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'salida_c04')
J = json.load(open(os.path.join(OUT, 'arreglo_general.json')))
c = C.Casco(); zd = lambda x: float(c.zd(x))
R = 0.025
LOG = []
def p(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s)

def hy(x, z, t=0.03):
    (_, k), (h1, z1), (h2, z2), _ = c.seccion(x)
    if z <= k: return 0.0
    y = h1 * (z - k) / (z1 - k) if z <= z1 else (h1 + (h2 - h1) * (z - z1) / (z2 - z1) if z <= z2 else h2)
    return max(0.0, y - t)

PERF = J['cubierta']['perfil']
SEMI = lambda x: float(np.interp(x, [r['x'] for r in PERF], [r['semimanga_cub'] for r in PERF]))
H_VIGA = 0.09; H_PERS = 1.80; HMIN = 1.80      # altura de persona; altura libre minima para marcha erguida

# ------------------------------------------------------------------------------------------ personas
PERS = {'P50': dict(a=0.25, b=0.15, kind='ell', desc='hombros 0,50 x espesor 0,30'),
        'P60': dict(a=0.30, b=0.175, kind='ell', desc='con chaleco/equipo 0,60 x 0,35'),
        'CAM': dict(a=0.30, b=1.00, kind='rect', desc='camilla/persona asistida 0,60 x 2,00 (solo rumbos 0/90)')}
HEAD = {0: (0.0, [(1, 0), (-1, 0)]), 1: (90.0, [(0, 1), (0, -1)]), 2: (45.0, [(1, 1), (-1, -1)]), 3: (135.0, [(1, -1), (-1, 1)])}

def kernel(per, th_deg):
    a, b = per['a'], per['b']; r = int(math.ceil(max(a, b) / R)) + 1
    dx, dy = np.meshgrid(np.arange(-r, r + 1) * R, np.arange(-r, r + 1) * R, indexing='ij')
    t = math.radians(th_deg); u = dx * math.cos(t) + dy * math.sin(t); v = -dx * math.sin(t) + dy * math.cos(t)
    if per['kind'] == 'ell': return (u / b) ** 2 + (v / a) ** 2 <= 1 + 1e-9
    return (np.abs(u) <= b + 1e-9) & (np.abs(v) <= a + 1e-9)

# ------------------------------------------------------------------------------------------ nivel (raster)
class Lvl:
    def __init__(s, name, x0, x1, y0, y1, zref=None):
        s.name = name; s.x0 = x0; s.y0 = y0; s.nx = int(round((x1 - x0) / R)); s.ny = int(round((y1 - y0) / R)); s.zref = zref
        s.floor = np.zeros((s.nx, s.ny), bool); s.obst = np.zeros_like(s.floor); s.head = np.full((s.nx, s.ny), 9.0)
        s.X = s.x0 + (np.arange(s.nx) + 0.5) * R; s.Y = s.y0 + (np.arange(s.ny) + 0.5) * R
        s.items = []; s.cache = {}; s.labels = []
    def m_rect(s, x0, x1, y0, y1):
        return ((s.X[:, None] >= x0 - 1e-9) & (s.X[:, None] <= x1 + 1e-9) & (s.Y[None, :] >= y0 - 1e-9) & (s.Y[None, :] <= y1 + 1e-9))
    def m_poly(s, pts):
        P = np.array(pts); i0 = max(0, int((P[:, 0].min() - s.x0) / R) - 1); i1 = min(s.nx, int((P[:, 0].max() - s.x0) / R) + 2)
        j0 = max(0, int((P[:, 1].min() - s.y0) / R) - 1); j1 = min(s.ny, int((P[:, 1].max() - s.y0) / R) + 2)
        m = np.zeros((s.nx, s.ny), bool)
        if i1 <= i0 or j1 <= j0: return m
        gx, gy = np.meshgrid(s.X[i0:i1], s.Y[j0:j1], indexing='ij')
        m[i0:i1, j0:j1] = Path(pts).contains_points(np.c_[gx.ravel(), gy.ravel()]).reshape(gx.shape); return m
    def add_floor(s, m): s.floor |= m
    def add_obst(s, m, label=None, kind='obst', geom=None, col='0.35'):
        s.obst |= m
        if geom is not None: s.items.append((kind, geom, col, label))
    def clear(s, m): s.obst &= ~m
    def set_head(s, m, v): s.head = np.where(m, np.minimum(s.head, v), s.head)
    def ij(s, x, y): return int(math.floor((x - s.x0) / R)), int(math.floor((y - s.y0) / R))
    def xy(s, i, j): return s.x0 + (i + 0.5) * R, s.y0 + (j + 0.5) * R
    def base(s, hmin=0.0): return s.floor & ~s.obst & (s.head >= hmin)
    def er(s, per, hmin=HMIN):
        key = (per['a'], per['b'], per['kind'], hmin)
        if key not in s.cache:
            fr = s.base(hmin); out = {}
            for h, (th, _) in HEAD.items():
                if per['kind'] == 'rect' and h in (2, 3): out[h] = (np.zeros_like(fr),) * 2; continue
                ef = ndi.binary_erosion(fr, structure=kernel(per, th), border_value=0)
                if per['kind'] == 'ell':       # de perfil (cangrejo): hombros en la direccion de marcha
                    ps = dict(per); ps['a'], ps['b'] = per['b'], per['a']
                    es = ndi.binary_erosion(fr, structure=kernel(ps, th), border_value=0)
                else: es = ef
                out[h] = (ef, es)
            dist = ndi.distance_transform_edt(fr) * R
            s.cache[key] = (out, dist)
        return s.cache[key]
    def edt(s):
        if 'edt' not in s.cache: s.cache['edt'] = ndi.distance_transform_edt(s.base(0.0)) * R
        return s.cache['edt']

# ------------------------------------------------------------------------------------------ A*
def astar(L, st, go, per='P50', hmin=HMIN, pad=1.5, snap=0.12, wpen=1.2):
    r = _astar(L, st, go, per, hmin, pad, snap, wpen)
    return r if r is not None else _astar(L, st, go, per, hmin, 4.5, snap, wpen)

def _astar(L, st, go, per, hmin, pad, snap, wpen):
    per_ = PERS[per]; er, dist = L.er(per_, hmin)
    (i0, j0), (i1, j1) = L.ij(*st), L.ij(*go)
    def snapc(i, j):
        if any(er[h][0][i, j] or er[h][1][i, j] for h in er): return i, j
        r = int(snap / R); best = None
        for di in range(-r, r + 1):
            for dj in range(-r, r + 1):
                ii, jj = i + di, j + dj
                if 0 <= ii < L.nx and 0 <= jj < L.ny and any(er[h][0][ii, jj] or er[h][1][ii, jj] for h in er):
                    d = di * di + dj * dj
                    if best is None or d < best[0]: best = (d, ii, jj)
        return (best[1], best[2]) if best else None
    s0 = snapc(i0, j0); g0 = snapc(i1, j1)
    if s0 is None or g0 is None: return None
    pi = int(pad / R); ia, ib = max(0, min(s0[0], g0[0]) - pi), min(L.nx, max(s0[0], g0[0]) + pi + 1)
    ja, jb = max(0, min(s0[1], g0[1]) - pi), min(L.ny, max(s0[1], g0[1]) + pi + 1)
    MF = {h: er[h][0][ia:ib, ja:jb] for h in er}; MS = {h: er[h][1][ia:ib, ja:jb] for h in er}; M = {h: MF[h] | MS[h] for h in er}; D = dist[ia:ib, ja:jb]; nx, ny = M[0].shape
    pen = 1.0 + wpen * np.clip((0.45 - D) / 0.45, 0, 1)
    sp = (s0[0] - ia, s0[1] - ja); gp = (g0[0] - ia, g0[1] - ja)
    moves = []
    for h, (th, mv) in HEAD.items():
        for (dx, dy) in mv: moves.append((dx, dy, h, math.hypot(dx, dy) * R))
    gc = {sp: 0.0}; prev = {}; pq = [(math.hypot(sp[0] - gp[0], sp[1] - gp[1]) * R, 0.0, sp)]; done = set()
    while pq:
        f, g, u = heapq.heappop(pq)
        if u in done: continue
        done.add(u)
        if u == gp: break
        ux, uy = u
        for dx, dy, h, ln in moves:
            vx, vy = ux + dx, uy + dy
            if vx < 0 or vy < 0 or vx >= nx or vy >= ny: continue
            m = M[h]
            if not (m[vx, vy] and m[ux, uy]): continue
            gn = g + ln * pen[vx, vy] * (1.0 if (MF[h][vx, vy] and MF[h][ux, uy]) else 2.5)
            if gn < gc.get((vx, vy), 1e18):
                gc[(vx, vy)] = gn; prev[(vx, vy)] = u
                heapq.heappush(pq, (gn + math.hypot(vx - gp[0], vy - gp[1]) * R, gn, (vx, vy)))
    if gp not in done: return None
    path = [gp]
    while path[-1] != sp: path.append(prev[path[-1]])
    path.reverse()
    pts = [L.xy(i + ia, j + ja) for i, j in path]
    return pts

def plen(pts): return sum(math.hypot(pts[k + 1][0] - pts[k][0], pts[k + 1][1] - pts[k][1]) for k in range(len(pts) - 1))
def resample(pts, ds=0.1):
    out = [pts[0]]; acc = 0.0
    for k in range(len(pts) - 1):
        a, b = pts[k], pts[k + 1]; seg = math.hypot(b[0] - a[0], b[1] - a[1]); acc += seg
        if acc >= ds: out.append(b); acc = 0.0
    if out[-1] != pts[-1]: out.append(pts[-1])
    return out

def raymarch(L, x, y, ux, uy, free, maxd=3.0):
    d = 0.0
    while d < maxd:
        i, j = L.ij(x + ux * d, y + uy * d)
        if i < 0 or j < 0 or i >= L.nx or j >= L.ny or not free[i, j]: return d
        d += R / 2
    return maxd

def medir(L, pts, hmin=HMIN, trim=0.3):
    """ancho libre perpendicular (sobre mapa sin erosionar), altura libre minima y giros de una ruta."""
    fr = L.base(0.0); frh = L.base(0.5)          # frh: ignora zonas de altura < 0,5 (bajo escalera) como libres? no: se usan solo para ancho
    pts = resample(pts, 0.1); n = len(pts); W = []; Hh = []; pos = 0.0; acc = [0.0]
    for k in range(1, n): acc.append(acc[-1] + math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]))
    tot = acc[-1]
    for k in range(n):
        a = pts[max(0, k - 2)]; b = pts[min(n - 1, k + 2)]; dx, dy = b[0] - a[0], b[1] - a[1]; ln = math.hypot(dx, dy) or 1.0
        ux, uy = -dy / ln, dx / ln
        w = raymarch(L, pts[k][0], pts[k][1], ux, uy, fr) + raymarch(L, pts[k][0], pts[k][1], -ux, -uy, fr)
        i, j = L.ij(*pts[k]); hh = L.head[i, j] if (0 <= i < L.nx and 0 <= j < L.ny) else 9.0
        W.append(w); Hh.append(hh)
    ok = [k for k in range(n) if trim <= acc[k] <= tot - trim] or list(range(n))
    kw = min(ok, key=lambda k: W[k]); kh = min(range(n), key=lambda k: Hh[k])
    # giros: cambios de rumbo >= 60 grados en 0,8 m; diametro del mayor circulo libre cerca del giro
    giros = []; edt = L.edt(); k = 3
    hd = [math.atan2(pts[min(n - 1, q + 3)][1] - pts[q][1], pts[min(n - 1, q + 3)][0] - pts[q][0]) for q in range(n)]
    last = -99
    for q in range(4, n - 4):
        dth = abs((hd[q + 3] - hd[q - 3] + math.pi) % (2 * math.pi) - math.pi)
        if dth >= math.radians(60) and acc[q] - last > 0.8:
            i, j = L.ij(*pts[q]); r = int(0.30 / R); sub = edt[max(0, i - r):i + r + 1, max(0, j - r):j + r + 1]
            giros.append((round(pts[q][0], 2), round(pts[q][1], 2), round(2 * float(sub.max()), 2))); last = acc[q]
    return dict(L=round(tot, 2), wmin=round(W[kw], 3), wmin_xy=(round(pts[kw][0], 2), round(pts[kw][1], 2)), hmin=round(Hh[kh], 3),
                hmin_xy=(round(pts[kh][0], 2), round(pts[kh][1], 2)), giros=giros, W=W, acc=acc, pts=pts)

# ------------------------------------------------------------------------------------------ AJUSTES propuestos (se activan con AJ=True)
# v11: los ajustes AJ_* estan incorporados en c04_arreglo.py (no hay interruptores)

# ------------------------------------------------------------------------------------------ NIVEL N0: cubierta + cabina
cab = J['cabina']; PLANTA = cab['planta_exterior']
def poly_off(pts, d):
    """interseccion de semiplanos desplazados d hacia adentro (poligono convexo, orden horario o antihorario)."""
    P = np.array(pts); A = 0.5 * sum(P[k, 0] * P[(k + 1) % len(P), 1] - P[(k + 1) % len(P), 0] * P[k, 1] for k in range(len(P)))
    sg = 1 if A > 0 else -1; planes = []
    for k in range(len(P)):
        a, b = P[k], P[(k + 1) % len(P)]; t = (b - a) / np.linalg.norm(b - a); nrm = sg * np.array([-t[1], t[0]])   # normal hacia adentro
        planes.append((nrm, nrm @ a + d))
    return planes
def m_inside(L, planes):
    m = np.ones((L.nx, L.ny), bool)
    for nrm, off in planes: m &= (nrm[0] * L.X[:, None] + nrm[1] * L.Y[None, :]) >= off - 1e-9
    return m

def build_N0():
    L = Lvl('N0 cubierta + cabina (piso cabina z 2,95; cubierta z 2,45-3,05)', -0.3, 21.1, -3.2, 3.2)
    # cubierta caminable: |y| <= semimanga_cub - 0,10 (trancanil/pasamanos) - 0,07 (candeleros) entre x 0,3 y 17
    ylim = np.array([max(0.0, SEMI(x) - 0.10 - (0.07 if 0.3 <= x <= 17.0 else 0.0)) for x in L.X])
    deck = (np.abs(L.Y[None, :]) <= ylim[:, None]) & (L.X[:, None] >= 0.0) & (L.X[:, None] <= 20.5)
    L.add_floor(deck); L.deck = deck
    L.items.append(('outline', None, None, None))
    # casillaje: pared 0,10 m; interior = cabina
    ext = m_inside(L, poly_off(PLANTA, 0.0)); inn = m_inside(L, poly_off(PLANTA, 0.10)); L.cabin = inn
    L.add_floor(inn); L.add_obst(ext & ~inn, 'casillaje (paredes 0,10 m)')
    L.add_floor(ext); L.walls = ext & ~inn
    # puertas (huecos en las paredes); ventanas de escape quedan cerradas salvo L.open_vent
    L.doors = {}
    def door(id_, x0, x1, y0, y1): L.clear(L.m_rect(x0, x1, y0, y1)); L.set_head(L.m_rect(x0, x1, y0, y1), 1.95); L.doors[id_] = (x0, x1, y0, y1)
    door('S_POP', 7.45, 7.65, -0.35, 0.35)
    door('S_LAT_E', 10.20, 10.90, 1.45, 1.65); door('S_LAT_B', 10.20, 10.90, -1.65, -1.45)
    # ventanas de escape (cerradas por defecto): hueco 0,60 (x) x 0,10 (y)
    L.vent = {'S_VENT_E': (11.5, 12.1, 1.45, 1.65), 'S_VENT_B': (11.5, 12.1, -1.65, -1.45)}
    # --- mobiliario de cabina
    for b in cab['butacas']:
        m = L.m_rect(b['x_respaldo'], b['x_frente'], b['yc'] - b['ancho'] / 2, b['yc'] + b['ancho'] / 2)
        L.add_obst(m, b['id'], 'rect', (b['x_respaldo'], b['yc'] - b['ancho'] / 2, b['prof'], b['ancho']), '#9db4d6' if b['rol'] == 'practico' else '#e0b070')
    cs = cab['consola']; L.add_obst(L.m_rect(cs['x0'], cs['x1'], cs['y0'], cs['y1']), 'consola', 'rect', (cs['x0'], cs['y0'], cs['x1'] - cs['x0'], cs['y1'] - cs['y0']), '#8c8c8c')
    # A3-104: la cocina y el toilette ya NO estan en la cabina (van bajo cubierta, en E4: ver build_N1); el vestibulo de popa (x 7,50-8,40) queda libre
    # --- obstaculos de cubierta
    rf = J['cubierta']['balsa']; L.add_obst(L.m_rect(rf['x0'], rf['x1'], rf['y0'], rf['y1']), 'balsa (cuna)', 'rect', (rf['x0'], rf['y0'], rf['x1'] - rf['x0'], rf['y1'] - rf['y0']), '#f2a65a')
    # A3-216: cofre de CO2 en cubierta de popa (babor) y rampa de la cuna (fuera de la cubierta: solo se dibuja el cofre)
    co = [e for e in J['equipos'] if e['id'] == 'CO2'][0]; L.add_obst(L.m_rect(co['x0'], co['x1'], co['y0'], co['y1']), 'cofre CO2', 'rect', (co['x0'], co['y0'], co['x1'] - co['x0'], co['y1'] - co['y0']), '#d9534f')
    mo = [e for e in J['equipos'] if e['id'] == 'MOLINETE'][0]; L.add_obst(L.m_rect(mo['x0'], mo['x1'], mo['y0'], mo['y1']), 'molinete', 'rect', (mo['x0'], mo['y0'], mo['x1'] - mo['x0'], mo['y1'] - mo['y0']), '#777777')
    L.add_obst(L.m_rect(7.20, 7.50, -1.475, -1.025), 'escala exterior al techo (peldanos)', 'rect', (7.20, -1.475, 0.30, 0.45), '#b0b0b0')
    L.add_obst(L.m_rect(6.80, 7.50, 0.35, 0.39), 'hoja S_POP abierta 90 grados', 'rect', (6.80, 0.35, 0.70, 0.04), '#444444')
    for sg in (1, -1):
        ya, yb = (1.60, 1.66) if sg > 0 else (-1.66, -1.60)
        L.add_obst(L.m_rect(9.5, 10.2, ya, yb), 'hoja puerta lateral abatida 180 grados', 'rect', (9.5, ya, 0.7, 0.06), '#444444')
    # altura libre en cabina
    L.set_head(L.cabin, cab['h_libre'])
    return L

def vent_open(L, ids=('S_VENT_E', 'S_VENT_B')):
    for i in ids:
        x0, x1, y0, y1 = L.vent[i]; m = L.m_rect(x0, x1, y0, y1); L.clear(m); L.set_head(m, 0.8)
    L.cache = {}

# ------------------------------------------------------------------------------------------ NIVEL N1: alojamiento (E4)
def stair_under(esc, x_sgn, z_floor, thick=0.10):
    """altura libre bajo una escalera inclinada en funcion de x: z_peldano(x) - espesor - z_piso."""
    ped = esc['peldanos']; xs = [q['x'] for q in ped]; zs = [q['z'] for q in ped]
    o = np.argsort(xs); xs = np.array(xs)[o]; zs = np.array(zs)[o]
    return lambda x: float(np.interp(x, xs, zs)) - thick - z_floor, (min(xs), max(xs))

ESC = {e['id']: e for e in J['escaleras']}
def build_N1(cocinero=False):
    L = Lvl('N1 alojamiento E4 (piso rebajado z 0,36; cuchetas z 1,00)', 9.8, 14.2, -2.1, 2.1)
    fl = L.m_rect(10.0, 14.0, -0.55, 0.55); L.add_floor(fl)
    L.set_head(fl, 2.0)
    for x in L.X:                               # altura libre = cubierta - viga - piso
        i = L.ij(x, 0)[0]; L.head[i, :] = np.where(fl[i, :], zd(x) - H_VIGA - 0.36, L.head[i, :])
    # cuchetas (z 1,00-1,10): zona de cama; no son piso caminable; pasillo de acceso por la cara y=+-0,55
    for q in J['alojamiento']['cuchetas']:
        L.items.append(('rect', (q['x0'], q['y0'], q['x1'] - q['x0'], q['y1'] - q['y0']), '#a9c8a5', q['id']))
    for e in J['equipos']:
        if e['id'].startswith('PANOL_E4'): L.items.append(('rect', (e['x0'], e['y0'], e['x1'] - e['x0'], e['y1'] - e['y0']), '#d9c7a0', e['id']))
    for t in J['tanques']:
        if t['id'] in ('TAD', 'TAN', 'TAG'):
            ya, yb = (0.55, 1.9) if t['signo_banda'] > 0 else (-1.9, -0.55)
            L.items.append(('rect', (t['x0'], ya, t['x1'] - t['x0'], yb - ya), '#9cc3d9', t['id']))
    # escalera ESC_ALOJ (altura libre bajo la escalera), y=-0,10 +-0,30
    es = ESC['ESC_ALOJ']; hf, (xa, xb) = stair_under(es, +1, 0.36)
    m = L.m_rect(xa, xb, es['y'] - es['ancho'] / 2, es['y'] + es['ancho'] / 2)
    for x in L.X:
        i = L.ij(x, 0)[0]
        if xa <= x <= xb: L.head[i, :] = np.where(m[i, :], np.minimum(L.head[i, :], hf(x)), L.head[i, :])
    L.items.append(('rect', (xa, es['y'] - 0.3, xb - xa, 0.6), '#f4d35e', 'ESC_ALOJ (escala 59 grados)'))
    # escotilla de escape: escala vertical contra BH4 (x 13,80; ancho 0,50; ocupa 0,20 m a proa de x 13,65)
    L.add_obst(L.m_rect(13.65, 14.0, -0.25, 0.25), 'escala ESC_EMERG', 'rect', (13.65, -0.25, 0.35, 0.5), '#f4d35e')
    # --- A3-104: COCINA (estribor) y TOILETTE (babor) bajo cubierta, a proa del pie de ESC_ALOJ
    al = J['alojamiento']; ck, bn = al['cocina'], al['toilette']
    for nm_, (kx0, kx1, ky0, ky1) in ck['bloques'].items(): L.items.append(('rect', (kx0, ky0, kx1 - kx0, ky1 - ky0), '#c9a27e', nm_))
    L.items.append(('rect', (bn['x0'], bn['y0'], bn['x1'] - bn['x0'], bn['y1'] - bn['y0']), '#d8d8d8', 'TOILETTE (local, solado z %.2f)' % bn['z_solado']))
    ix0, ix1, iy0, iy1 = bn['interior_libre']; xp0, xp1 = bn['x_puerta']
    inter = L.m_rect(ix0, ix1, iy0, iy1) | L.m_rect(xp0, xp1, iy1 - 0.01, -0.55)          # interior libre + hueco de la puerta plegable (0,60 m) en la cara del pasillo
    L.add_floor(inter)
    for x in L.X:
        i = L.ij(x, 0)[0]; L.head[i, :] = np.where(inter[i, :], zd(x) - H_VIGA - bn['z_solado'], L.head[i, :])
    iw = bn['inodoro']; L.items.append(('rect', (iw['x'] - iw['dx'] / 2, iw['y'] - iw['dy'] / 2, iw['dx'], iw['dy']), '#ffffff', 'inodoro'))
    lv = bn['lavamanos']; L.items.append(('rect', (lv['x'] - lv['dx'] / 2, lv['y'] - lv['dy'] / 2, lv['dx'], lv['dy']), '#ffffff', 'lav.'))
    L.wc_front = (bn['x1'] - iw['dx']) - ix0                                              # frente libre al inodoro
    if cocinero:      # cocinero de pie en el pasillo frente al anafe (0,50 x 0,30 m)
        L.add_obst(L.m_rect(13.20, 13.70, 0.25, 0.55), 'cocinero', 'rect', (13.20, 0.25, 0.50, 0.30), '#e07a5f'); L.name += ' [cocinero en el anafe]'
    L.zref = 0.36; return L

# ------------------------------------------------------------------------------------------ NIVEL N2: bajo cubierta de popa (E1, E2, E3)
def build_N2(rebatida=False):
    """rebatida=True: modo SERVICIO en puerto: ESC_SM rebatida hacia proa contra el trunk (ocupa x 9,70-9,95); False: navegacion (escala bajada y trabada)."""
    L = Lvl('N2 locales de popa E1/E2/E3 (pisos z 1,00 / 0,90 / 0,70)', -0.2, 10.2, -3.0, 3.0)
    spaces = [('E1', 0.0, 2.0, 1.0), ('E2', 2.0, 5.5, 0.9), ('E3', 5.5, 10.0, 0.7)]
    for nm, xa, xb, zf in spaces:
        for x in L.X:
            if xa + 0.03 <= x <= xb - 0.03:
                i = L.ij(x, 0)[0]; w = hy(x, zf + 0.02) - 0.02
                row = np.abs(L.Y) <= w; L.floor[i, :] |= row
                L.head[i, :] = np.where(row, zd(x) - H_VIGA - zf, L.head[i, :])
    # tanques de combustible (cara interior |y| = 1,87), equipos
    for t in J['tanques']:
        if t['id'] in ('TF_E', 'TF_B'):
            ya, yb = (t['y_interior'], 3.3) if t['signo_banda'] > 0 else (-3.3, -t['y_interior'])
            L.add_obst(L.m_rect(t['x0'], t['x1'], ya, yb), t['id'], 'rect', (t['x0'], ya, t['x1'] - t['x0'], yb - ya), '#9cc3d9')
        elif t['id'] in ('TAC_L', 'TAC_S'):
            ya, yb = (0.4, 1.2) if t['signo_banda'] > 0 else (-1.2, -0.4)
            L.add_obst(L.m_rect(t['x0'], t['x1'], ya, yb), t['id'], 'rect', (t['x0'], ya, t['x1'] - t['x0'], yb - ya), '#bbd9e8')
    for e in J['equipos']:
        if e['esp'] in ('E1', 'E2') and e['id'] not in ('PANOL_E5',):
            L.add_obst(L.m_rect(e['x0'], e['x1'], e['y0'], e['y1']), e['id'], 'rect', (e['x0'], e['y0'], e['x1'] - e['x0'], e['y1'] - e['y0']), '#d6d6a0')
    # A3-245 (C5 v3 convencional): componentes de sistemas auxiliares que emergen del piso (BI1 en E1, bombas, filtros, manifolds, colador, separador, waterlift sobre el servo); BI2 (E5) se agrega en build_N3. Antes A3-241/243 (v2: BA3/banco); cajones de mar y valvulas de fondo quedan bajo el piso
    for _k, _c in J.get('sistemas_c5', {}).get('componentes', {}).items():
        _b = _c['caja']
        if _k.startswith(('SC_', 'VF_', 'SEL_')) or _b[5] < 0.95 or _b[0] > 10.0: continue
        L.add_obst(L.m_rect(_b[0], _b[1], _b[2], _b[3]), 'C5 ' + _k, 'rect', (_b[0], _b[2], _b[1] - _b[0], _b[3] - _b[2]), '#c7b3e0')
    # mamparos estancos sin puerta (x 2,0 / 5,5 / 10,0): obstaculo de 0,06 m
    for xb in (2.0, 5.5, 10.0): L.add_obst(L.m_rect(xb - 0.03, xb + 0.03, -3.0, 3.0), 'mamparo', None, None)
    for xb in (2.0, 5.5, 10.0): L.items.append(('rect', (xb - 0.03, -3.0, 0.06, 6.0), '#222222', None))
    # motores
    for mo in J['sala_maquinas']['motores']:
        L.add_obst(L.m_rect(mo['x0'], mo['x1'], mo['y0'], mo['y1']), mo['id'], 'rect', (mo['x0'], mo['y0'], mo['x1'] - mo['x0'], mo['y1'] - mo['y0']), '#d98c8c')
    # escalas: ESC_SM (altura libre bajo la escalera y=0 +-0,30, x 8,15-9,95), verticales (obstaculo del peldanaje)
    es = ESC['ESC_SM']; hf, (xa, xb) = stair_under(es, -1, 0.70)
    m = L.m_rect(xa, xb, -0.30, 0.30)
    if rebatida:
        L.add_obst(L.m_rect(9.70, 9.95, -0.30, 0.30), 'ESC_SM rebatida', 'rect', (9.70, -0.30, 0.25, 0.60), '#f4d35e'); L.name += ' [SERVICIO: ESC_SM rebatida]'
    else:
        for x in L.X:
            i = L.ij(x, 0)[0]
            if xa <= x <= xb: L.head[i, :] = np.where(m[i, :], np.minimum(L.head[i, :], hf(x)), L.head[i, :])
        L.items.append(('rect', (xa, -0.3, xb - xa, 0.6), '#f4d35e', 'ESC_SM (escala 51 grados)'))
    for id_ in ('ESC_E3', 'ESC_AUX', 'ESC_AUX2', 'ESC_POP'):
        e = ESC[id_]; xp = e['x_pie']
        L.add_obst(L.m_rect(xp, xp + 0.10, -0.25, 0.25), id_, 'rect', (xp, -0.25, 0.10, 0.5), '#f4d35e')
    # TSL (pozo de sentinas, plano con tapa de piso): no es obstaculo
    L.zref = 0.7; return L

# ------------------------------------------------------------------------------------------ NIVEL N3: panol de proa (E5) y pique (E6)
def build_N3():
    L = Lvl('N3 panol de proa E5 (z 1,00) y pique/caja de cadenas E6 (z 1,40)', 13.8, 21.0, -2.0, 2.0)
    for nm, xa, xb, zf in [('E5', 14.03, 17.97, 1.0), ('E6', 18.03, 20.8, 1.4)]:
        for x in L.X:
            if xa <= x <= xb:
                i = L.ij(x, 0)[0]; w = hy(x, zf + 0.02) - 0.02; row = np.abs(L.Y) <= w; L.floor[i, :] |= row
                L.head[i, :] = np.where(row, zd(x) - H_VIGA - zf, L.head[i, :])
    for pe in [e for e in J['equipos'] if e['id'].startswith('PANOL_E5')]:      # v11: estiba en modulos laterales + pasillo central 0,90 y pozo bajo la escotilla
        L.add_obst(L.m_rect(pe['x0'], pe['x1'], pe['y0'], pe['y1']), pe['id'], 'rect', (pe['x0'], pe['y0'], pe['x1'] - pe['x0'], pe['y1'] - pe['y0']), '#d9c7a0')
    L.items.append(('rect', (15.0, -1.0, 0.9, 0.6), '#ffffff', 'pozo escotilla ESC_PP'))
    _b2 = J['sistemas_c5']['componentes']['BI2']['caja']      # A3-245: BI2 (motobomba de incendio) en el hueco del modulo de estribor
    L.add_obst(L.m_rect(_b2[0], _b2[1], _b2[2], _b2[3]), 'C5 BI2', 'rect', (_b2[0], _b2[2], _b2[1] - _b2[0], _b2[3] - _b2[2]), '#c7b3e0')
    for cc in [e for e in J['equipos'] if e['id'].startswith('CAJA_CAD')]:      # v13 (A3-118): tramo ancho |y|<=0,5 hasta x 18,6 + nicho de proa que sigue al casco
        L.items.append(('rect', (cc['x0'], cc['y0'], cc['x1'] - cc['x0'], cc['y1'] - cc['y0']), '#bfbfbf', 'caja de cadenas' if cc['id'] == 'CAJA_CAD' else None))
    L.add_obst(L.m_rect(18.03 - 0.03, 18.03 + 0.03, -2, 2), 'BH5 colision', None, None)
    L.items.append(('rect', (17.97, -2.0, 0.06, 4.0), '#222222', None))
    L.add_obst(L.m_rect(15.6, 15.7, -0.95, -0.45), 'ESC_PP', None, None)
    L.zref = 1.0; return L

# ------------------------------------------------------------------------------------------ NIVEL N4: cubierta de senales (techo, z 5,05)
def build_N4():
    L = Lvl('N4 cubierta de senales / techo (z 5,05)', 7.2, 13.6, -2.0, 2.0)
    x0 = J['cubierta']['techo']['x0']
    pl = [(x0, -1.6), (12.1, -1.6), (13.0, -1.0), (13.0, 1.0), (12.1, 1.6), (x0, 1.6)]
    fl = L.m_poly(pl) & m_inside_poly(L, pl, 0.07); L.add_floor(fl); L.head[:, :] = 9.0
    L.roof_poly = pl
    L.add_obst(L.m_rect(8.75, 9.45, -0.35, 0.35), 'brazola S_TECHO (0,45 m)', 'rect', (8.75, -0.35, 0.70, 0.70), '#9c9c9c')
    xm = J['cubierta']['mastil']['x']; L.xmast = xm
    L.add_obst(L.m_poly([(xm + 0.15 * math.cos(t), 0 + 0.15 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 24)]), 'base del mastil (D 0,30)', 'circ', (xm, 0.0, 0.15), '#555555')
    for hh in J['alojamiento']['ventilacion']['hongos']:
        xh, yy = hh['x'], hh['y']
        L.add_obst(L.m_poly([(xh + 0.15 * math.cos(t), yy + 0.15 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 24)]), 'hongo + brazola 0,30', 'circ', (xh, yy, 0.15), '#9c9c9c')
    L.zref = 5.05; return L
def m_inside_poly(L, pl, d):
    # poligono convexo (aprox.) desplazado d hacia adentro: barandilla perimetral
    pts = [(x, y) for x, y in pl]; return m_inside(L, poly_off(pts, d))

def build_N0t(ambas):
    """cabina con las tapas de piso ABIERTAS (puerto): ESC_SM (x 7,95-9,95, |y| <= 0,35) y, si ambas, ESC_ALOJ (x 10,55-12,15, y -0,45...0,25)."""
    L = build_N0(); a1, a2 = ESC['ESC_SM']['abertura_piso'], ESC['ESC_ALOJ']['abertura_piso']
    if ambas != 'ALOJ': L.add_obst(L.m_rect(a1['x0'], a1['x1'], a1['y0'], a1['y1']), 'ESC_SM abierta', 'rect', (a1['x0'], a1['y0'], a1['x1'] - a1['x0'], a1['y1'] - a1['y0']), '#f4d35e')
    if ambas: L.add_obst(L.m_rect(a2['x0'], a2['x1'], a2['y0'], a2['y1']), 'ESC_ALOJ abierta', 'rect', (a2['x0'], a2['y0'], a2['x1'] - a2['x0'], a2['y1'] - a2['y0']), '#f4d35e')
    return L

LV = {}
def build_all():
    LV['N0'] = build_N0(); LV['N1'] = build_N1(); LV['N1c'] = build_N1(True); LV['N2'] = build_N2(); LV['N2s'] = build_N2(True); LV['N0t'] = build_N0t(True); LV['N0t1'] = build_N0t(False); LV['N0t2'] = build_N0t('ALOJ'); LV['N3'] = build_N3(); LV['N4'] = build_N4()

# ================================================================================ RUTAS
V_CAB, V_CUB, V_ESC_B, V_ESC_S, V_VERT = 1.0, 0.8, 0.5, 0.4, 0.3      # m/s [EST]: cabina, cubierta, escala inclinada bajada/subida, escala vertical (subida)
def door_cross(L, pts):
    out = []
    for k, (x0, x1, y0, y1) in L.doors.items():
        if any(x0 - 0.05 <= x <= x1 + 0.05 and y0 - 0.05 <= y <= y1 + 0.05 for x, y in pts): out.append(k)
    return out
def seat_front(b):
    gap = 0.20 if b['x_respaldo'] < 9.0 else 0.35
    return (b['x_frente'] + gap, b['yc'])
BUT = {b['id']: b for b in J['cabina']['butacas']}

class Acc:
    def __init__(s, rid, desc, ref, req_w, req_h=0.0, per='P60'):
        s.rid, s.desc, s.ref, s.req_w, s.req_h, s.per = rid, desc, ref, req_w, req_h, per
        s.L = 0.0; s.t = 0.0; s.w = 9.0; s.wxy = None; s.h = 9.0; s.hxy = None; s.giros = []; s.slope = 0.0; s.ok = True; s.notes = []; s.paths = []; s.cuellos = []; s.doors = []
    def seg(s, lvl, st, go, per=None, hmin=HMIN, v=V_CUB, label='', trim=0.3, wreq=None):
        per = per or s.per; L = LV[lvl]; pts = astar(L, st, go, per, hmin)
        if pts is None:
            s.ok = False; s.notes.append('SIN RUTA %s %s->%s (%s)' % (lvl, st, go, per)); return None
        m = medir(L, pts, trim=trim)
        s.L += m['L']; s.t += m['L'] / v
        if m['wmin'] < s.w: s.w, s.wxy = m['wmin'], (lvl,) + m['wmin_xy']
        if m['hmin'] < s.h: s.h, s.hxy = m['hmin'], (lvl,) + m['hmin_xy']
        s.giros += [(lvl,) + g for g in m['giros']]; s.paths.append((lvl, m['pts'], label)); s.doors += door_cross(L, pts) if hasattr(L, 'doors') else []
        if m['wmin'] < (wreq if wreq is not None else s.req_w) - 1e-9: s.cuellos.append('%s: %.2f m en (%.2f, %.2f)' % (label or lvl, m['wmin'], m['wmin_xy'][0], m['wmin_xy'][1]))
        return m
    def conn(s, L, t, slope=0.0, note=''):
        s.L += L; s.t += t; s.slope = max(s.slope, slope)
        if note: s.notes.append(note)
    def rec(s, nivel, ok_extra=True, extra=''):
        ok = s.ok and ok_extra and not s.cuellos and (s.req_h == 0 or s.h >= s.req_h - 1e-9)
        gd = min([g[3] for g in s.giros], default=None)
        return dict(ruta=s.rid, descripcion=s.desc, persona=s.per, nivel=nivel, L_m=round(s.L, 1), t_s=round(s.t, 1), ancho_min_m=round(s.w, 2) if s.w < 9 else '',
                    ancho_req_m=s.req_w, pos_ancho=('%s (%.2f; %.2f)' % s.wxy) if s.wxy else '', altura_min_m=round(float(s.h), 2) if s.h < 9 else '', altura_req_m=s.req_h or '',
                    pend_max_deg=round(s.slope, 1) if s.slope else '', n_giros=len(s.giros), giro_D_min_m=gd if gd is not None else '',
                    cuellos='; '.join(s.cuellos[:3]), cumple=bool(ok), puertas=','.join(sorted(set(s.doors))), ref=s.ref, nota=(extra + ' ' + ' | '.join(s.notes)).strip())

def stair_rec(esc_id):
    e = ESC[esc_id]; return dict(sl=e['pendiente_deg'], h=e['contrahuella_h'], g=e['huella_g'], dz=e['z_tope'] - e['z_pie'], dx=abs(e['x_tope'] - e['x_pie']))

def run_all(tag):
    """Corre todas las rutas con el AJ vigente; devuelve (registros, accs, detalle, vent)."""
    build_all(); recs = []; accs = {}; det = []
    N0 = LV['N0']
    # ---------- (1) practico desde embarco proa/popa -> puerta -> butaca
    starts = {'proa-E': (17.5, 1.5), 'proa-B': (17.5, -1.5), 'popa-E': (1.6, 2.5), 'popa-B': (1.6, -2.5)}
    for sn, st in starts.items():
        for per in ('P50', 'P60'):
            a = Acc('R1 %s' % sn, 'practico desde area de embarco %s -> puerta -> butaca (8 butacas, todas ocupadas)' % sn, 'Ord. 4.6.2.1, 4.6.2.4, 4.4.2.3', 0.50, 1.90, per)
            for k in range(1, 9):
                b = BUT['P%d' % k]; m = a.seg('N0', st, seat_front(b), per=per, label='P%d' % k, wreq=0.50 if k in (1, 2, 3, 4) else 0.70)
                if m: det.append(dict(ruta='R1 %s' % sn, persona=per, butaca='P%d' % k, L_m=m['L'], ancho_min=m['wmin'], pos='%.2f;%.2f' % m['wmin_xy'], puertas=','.join(door_cross(N0, m['pts'])), t_s=round(m['L'] / V_CUB, 1)))
            a.L /= 8; a.t /= 8; a.notes.append('L y t = promedio de las 8 butacas'); accs[(a.rid, per)] = a; recs.append(a.rec('N0'))
    # ---------- (2) tripulantes: puesto -> cubierta de embarco -> vuelta
    for tid, st, goal, nm in (('T3', None, (17.5, -1.5), 'proa-B'), ('T2', None, (1.6, -2.5), 'popa-B'), ('T1', None, (17.5, 1.5), 'proa-E')):
        for per in ('P50', 'P60'):
            a = Acc('R2 %s' % tid, '%s: butaca/puesto -> cubierta de embarco %s y vuelta' % (tid, nm), 'Ord. 4.6.1, 4.4.2.3, 4.6.2.4', 0.70, 1.90, per)
            sf = seat_front(BUT[tid])
            a.seg('N0', sf, goal, per=per, label=tid + ' ida'); a.seg('N0', goal, sf, per=per, label=tid + ' vuelta'); a.L /= 2; a.t /= 2; a.notes.append('promedio ida/vuelta')
            accs[(a.rid, per)] = a; recs.append(a.rec('N0'))
    # ---------- (3) cubierta <-> cabina (desnivel 2,95 - cubierta: salto en puerta; sin escalera exterior)
    for did, (x0, x1, y0, y1) in N0.doors.items():
        sg = 1 if y0 > 0 else -1 if y0 < 0 else 0; xo = 10.55 if sg else 6.6; yo = sg * 2.0 if sg else 0.0; xi, yi = (10.55, sg * 1.2) if sg else (8.2, 0.0)
        zc = [d for d in J['salidas'] if d['id'] == did][0]
        for per in ('P50', 'P60'):
            a = Acc('R3 %s' % did, 'cubierta <-> cabina por %s (salto de umbral %.3f m, agarraderas, ambos sentidos)' % (did, zc['umbral']), 'Ord. 4.5 (umbral >= 450 mm), 4.4.2.1, 4.4.2.2', 0.70, 1.90, per)
            a.seg('N0', (xo, yo), (xi, yi), per=per, label='entra'); a.seg('N0', (xi, yi), (xo, yo), per=per, label='sale'); a.L /= 2; a.t = a.t / 2 + 2 * 3.0
            a.slope = 0; a.notes.append('salto %.3f m en un paso (+3 s/cruce); 2 agarraderas verticales 0,40 m por lado; 1 escalon de 0,49 m es mayor que la contrahuella ergonomica 0,15-0,25 m: riesgo de caida -> agarraderas + antideslizante' % zc['umbral'])
            accs[(a.rid, per)] = a; recs.append(a.rec('N0', ok_extra=zc['umbral'] >= 0.45 - 1e-9 or did == 'S_POP'))
    # ---------- (4) cabina <-> alojamiento por escalera
    es = stair_rec('ESC_ALOJ'); Ls = math.hypot(es['dx'], es['dz'])
    for per in ('P50', 'P60'):
        a = Acc('R4', 'cabina <-> alojamiento (cuchetas) por ESC_ALOJ (11 contrahuellas de %.3f, huella %.2f, %.1f grados, ancho 0,60, pasamanos ambos lados), ida y vuelta, desde las 11 butacas' % (es['h'], es['g'], es['sl']), 'Ord. 4.6.2.4; ISO 14122-3 cl.5.1 (600<=g+2h<=660) por analogia', 0.60, 1.80, per)
        for bid, b in BUT.items(): a.seg('N0', seat_front(b), (10.27, -0.10), per=per, label=bid + '>escala', wreq=0.50 if bid in ('P1', 'P2', 'P3', 'P4') else 0.60)
        a.L /= 11; a.t /= 11; a.notes.append('promedio de las 11 butacas hasta el rellano')
        a.conn(Ls, Ls / V_ESC_B, es['sl'], 'escala %.2f m de largo, g+2h=%.3f m, bajada %.1f s; subida 0,4 m/s' % (Ls, es['g'] + 2 * es['h'], Ls / V_ESC_B))
        for goal, nm, wr in (((12.30, 0.40), 'cabecera cucheta E', 0.50), ((12.30, -0.40), 'cabecera cucheta B', 0.50), ((13.40, 0.0), 'pie de ESC_EMERG', 0.50)):
            a.seg('N1', (12.20, -0.10), goal, per=per, v=V_CAB, label='pie escala>' + nm, hmin=HMIN, trim=0.1, wreq=wr)
        accs[(a.rid, per)] = a; r = a.rec('N0+N1', ok_extra=es['sl'] <= 60.0, extra='la escalera de 59,3 grados es "escala inclinada" (45-75 grados) no escalera (<45): uso de cara a los peldanos; rellano 0,41 m + rellano compartido con ESC_SM 0,60 m (v11).')
        recs.append(r)
    # ---------- (5) A3-104: toilette y cocina BAJO CUBIERTA (E4): rellano de ESC_ALOJ -> escala -> pie -> destino y vuelta (el tramo butaca -> rellano de las 11 butacas es R4)
    es = stair_rec('ESC_ALOJ'); Ls = math.hypot(es['dx'], es['dz']); xp = ESC['ESC_ALOJ']['x_pie']
    for per in ('P50', 'P60'):
        for rid, goal, nm, wr, ex in (('R5 toilette', (13.12, -0.80), 'toilette (interior libre, solado z 0,52; puerta plegable 0,60 m)', 0.60, 'frente libre al inodoro %.2f m (>= 0,50); altura libre 1,92-1,99 m (uso eventual)' % LV['N1'].wc_front),
                                      ('R5 cocina anafe', (13.45, 0.37), 'cocina: puesto de trabajo frente al anafe (pasillo, x 13,45, y 0,37)', 0.60, 'cocinero de pie en el pasillo; anafe a 0,30 m del borde de la escotilla de escape'),
                                      ('R5 cocina pileta', (13.15, 0.37), 'cocina: pileta', 0.60, ''), ('R5 cocina heladera', (12.75, 0.37), 'cocina: heladera', 0.60, '')):
            a = Acc(rid, 'rellano de ESC_ALOJ -> escala -> %s y vuelta (A3-104: bajo cubierta; butaca -> rellano = R4)' % nm, 'Ord. 4.6.3 (inodoro y lavabo); 4.6.2.4; A3-104', wr, 1.80 if rid != 'R5 toilette' else 1.90, per)
            a.conn(Ls, Ls / V_ESC_B, es['sl'], 'escala %.2f m, bajada %.1f s, subida %.1f s (0,4 m/s)' % (Ls, Ls / V_ESC_B, Ls / V_ESC_S))
            a.seg('N1', (xp + 0.11, -0.10), goal, per=per, v=V_CAB, label=nm, hmin=1.8 if rid != 'R5 toilette' else 1.9, trim=0.1, wreq=wr)
            if rid == 'R5 toilette':
                mi = LV['N1']; a.wc_ok = mi.wc_front >= 0.50 - 1e-9
            accs[(a.rid, per)] = a; recs.append(a.rec('N1', ok_extra=getattr(a, 'wc_ok', True), extra=ex))
        a = Acc('R5 paso con cocinero', 'pie de ESC_ALOJ -> pie de ESC_EMERG con el cocinero trabajando en el anafe (ocupa y 0,25-0,55 de x 13,20 a 13,70)', 'A3-104; 4.6.2.4', 0.60, 1.80, per)
        a.seg('N1c', (xp + 0.11, -0.10), (13.40, 0.0), per=per, v=V_CAB, label='pie escala>pie ESC_EMERG', hmin=HMIN, trim=0.1, wreq=0.60)
        accs[(a.rid, per)] = a; recs.append(a.rec('N1', extra='paso libre 0,80 m (y -0,55...+0,25) con el cocinero en el pasillo'))
    return rest(recs, accs, det)

def vert(a, e_id, up=True):
    e = ESC[e_id]; Lv = e['z_tope'] - e['z_pie']; a.conn(Lv, Lv / V_VERT + 5.0, 90.0, '%s: escala vertical %.2f m, %d peldanos cada %.3f m (ascenso %.1f s + 5 s tapa)' % (e_id, Lv, e['peldanos_n'], e['separacion_peldanos_m'], Lv / V_VERT))

def rest(recs, accs, det):
    N0, N1, N2, N3, N4 = (LV[k] for k in ('N0', 'N1', 'N2', 'N3', 'N4'))
    # ---------- (6) cubierta/cabina -> sala de maquinas e inspeccion
    es = stair_rec('ESC_SM'); Ls = math.hypot(es['dx'], es['dz'])
    for per in ('P50', 'P60'):
        a = Acc('R6a', 'cabina -> sala de maquinas por ESC_SM (10 contrahuellas de %.3f, huella %.2f, %.1f grados, ancho 0,60) hasta el pasillo de E3' % (es['h'], es['g'], es['sl']), 'Ord. 4.6.2.4; F11 HSC 4.7.17 (2 medios de escape de E3); ISO 14122-3 cl.5.1 analogia', 0.60, 1.2, per)
        a.seg('N0', seat_front(BUT['T2']), (10.20, 0.0), per=per, label='T2>escala'); a.conn(Ls, Ls / V_ESC_B, es['sl'], 'escala %.2f m, bajada %.1f s' % (Ls, Ls / V_ESC_B))
        a.seg('N2', (7.95, 0.0), (6.0, 0.0), per=per, hmin=1.2, v=V_CAB, label='pasillo E3', wreq=0.60)
        accs[(a.rid, per)] = a; recs.append(a.rec('N0+N2', extra='E3: h neta 1,66 m (marcha agachada, 4.6.2.8 no aplica a E3, justificado en A3-41).'))
    for per in ('P50', 'P60'):
        a = Acc('R6b', 'cubierta de popa -> sala de maquinas por ESC_E3 (escotilla 0,70 x 0,70, escala vertical 6 peldanos)', 'F11 HSC 4.7.17; ISO 9094 6.1.2/6.2.5 [NV cifras]', 0.60, 1.2, per)
        a.seg('N0', (10.55, -2.0), (5.9, -0.9), per=per, label='cubierta>escotilla'); vert(a, 'ESC_E3'); a.seg('N2', (5.95, 0.0), (8.0, 0.0), per=per, hmin=1.2, v=V_CAB, label='pasillo E3', wreq=0.60)
        accs[(a.rid, per)] = a; recs.append(a.rec('N0+N2'))
    def tour(rid, desc, start, targets, ref, per='P50', req=0.60, hmin=1.2, note='', lv='N2', clase='mantenimiento'):
        for tn, tg in targets:
            a = Acc('%s %s' % (rid, tn), desc + ': ' + tn, ref, req, 0.0, per); a.clase = clase
            m = a.seg(lv, start, tg, per=per, hmin=hmin, v=V_CAB, label=tn, trim=0.15)
            ex = ''
            if m is not None:
                i, j = LV[lv].ij(*tg); hh = LV[lv].head[i, j]; ex = 'altura en el punto %.2f m%s' % (hh, ' (agachado, < 1,80)' if hh < 1.8 else '')
            accs[(a.rid, per)] = a; recs.append(a.rec('N2', extra=ex + ' ' + note))
    tour('R6c E3', 'inspeccion E3 desde el pie de ESC_SM', (7.95, 0.0), [('pozo de sentinas TSL (7,5; 0)', (7.5, 0.0)), ('cara interior motor E (7,75; +0,45)', (7.75, 0.45)), ('cara interior motor B (7,75; -0,45)', (7.75, -0.45)),
        ('reductor/brida E (6,1; +1,1)', (6.1, 1.1)), ('reductor/brida B (6,1; -1,1)', (6.1, -1.1)), ('prensaestopas BH2 E (5,65; +1,225)', (5.65, 1.225)), ('cara EXTERIOR motor E (7,75; +1,72)', (7.75, 1.72)), ('cara EXTERIOR motor B (7,75; -1,72)', (7.75, -1.72))], 'A4-60.1b; F11 HSC 4.7.13 (600 mm espacios sin dotacion) analogia')
    tour('R6c-S E3 (servicio, ESC_SM rebatida)', 'servicio de motores en puerto desde ESC_E3 con ESC_SM rebatida contra el trunk', (6.0, 0.0), [('frente motor E (9,5; +0,42)', (9.5, 0.42)), ('frente motor B (9,5; -0,42)', (9.5, -0.42))], 'A4-60.1b; F11 HSC 4.7.13 analogia; A3-96 (escala rebatible)', lv='N2s', note='v11: con la escala bajada (navegacion) el frente queda a 0,25 m laterales de la escala: no se atiende en navegacion.')
    tour('R6d E2', 'inspeccion E2 desde el pie de ESC_AUX', (5.1, 0.0), [('boca de hombre TF_E (3,8; +1,55)', (3.8, 1.55)), ('boca de hombre TF_B (3,8; -1,55)', (3.8, -1.55)), ('tableros TAB (2,75; +0,30)', (2.75, 0.30)), ('CO2 (3,0; -0,30)', (3.0, -0.30)),
        ('caja aceite TAC_S (3,85; +0,25)', (3.85, 0.25)), ('baterias BAT_E (4,7; +0,25)', (4.7, 0.25)), ('baterias BAT_B (4,7; -0,25)', (4.7, -0.25)), ('prensaestopas BH2 lado E2 (5,25; +1,5)', (5.25, 1.5)), ('pie de ESC_AUX2 (2,4; 0)', (2.4, 0.0))], 'A4-60; F11 HSC 4.7.13/4.7.17')
    tour('R6e E1', 'inspeccion E1 desde el pie de ESC_POP', (1.55, 0.0), [('servo E (0,8; +0,70)', (0.8, 0.70)), ('servo B (0,8; -0,70)', (0.8, -0.70)), ('BI1 cara de crujia (A3-245; 1,65; 0,12)', (1.65, 0.12))], 'A3-41 (E1 solo en puerto); A3-192 (v14): servos en y +-0,85...1,65 (vastagos en y +-1,10, brazo de 0,25 m): punto de servicio en la cara de crujia (y +-0,70)')
    # ---------- (7) pasillos laterales de cubierta
    for sg, nm in ((1, 'estribor'), (-1, 'babor')):
        for per in ('P50', 'P60'):
            a = Acc('R7 %s' % nm, 'pasillo lateral de cubierta de proa a popa, banda de %s (area de embarco proa -> popa)' % nm, 'Ord. 4.4.2.3 (>= 700 mm), 4.4.3 (pasamanos)', 0.70, 0.0, per)
            a.seg('N0', (19.0, sg * 0.8), (1.2, sg * 2.4), per=per, label='lateral ' + nm); accs[(a.rid, per)] = a
            recs.append(a.rec('N0', extra='hoja de puerta lateral abatida 180 grados (0,06 m); con 90 grados el pasillo quedaria 0,53 m (A3-41): la retencion de la hoja es OBLIGATORIA.'))
    # area de embarco libre: ancho maximo de franja libre continua por columna x
    fr = N0.deck & ~N0.obst; zonas = {'popa 1,0-7,0': (1.0, 7.0), 'proa 13,5-19,0': (13.5, 19.0)}
    for zn, (xa, xb) in zonas.items():
        w = []
        for x in np.arange(xa, xb, 0.1):
            i = N0.ij(x, 0)[0]; col = fr[i, :]; lab, n = ndi.label(col); w.append(max([int((lab == k).sum()) for k in range(1, n + 1)], default=0) * R)
        recs.append(dict(ruta='R7 area embarco %s' % zn, descripcion='ancho maximo de franja libre continua de la cubierta (area de embarco)', persona='-', nivel='N0', L_m='', t_s='', ancho_min_m=round(min(w), 2), ancho_req_m=0.70,
                         pos_ancho='x %.1f' % (xa + 0.1 * int(np.argmin(w))), altura_min_m='', altura_req_m='', pend_max_deg='', n_giros='', giro_D_min_m='', cuellos='', cumple=min(w) >= 0.70, puertas='', ref='Ord. 4.4.2.3', nota='area minima libre continua; cubierta sin obstaculos salvo balsa (cuna) y molinete'))
    ru = J['cubierta']['puesto_reunion']; mm = N0.m_rect(ru['x0'], ru['x1'], ru['y0'], ru['y1']); libre = (mm & N0.base(0)).sum() / max(1, mm.sum())
    recs.append(dict(ruta='R7 puesto de reunion', descripcion='puesto de reunion %.2f m2 (0,35 m2 x 11 = 3,85 m2): fraccion libre de obstaculos y dentro de cubierta' % ru['area'], persona='-', nivel='N0', L_m='', t_s='', ancho_min_m='', ancho_req_m='', pos_ancho='', altura_min_m='', altura_req_m='',
                     pend_max_deg='', n_giros='', giro_D_min_m='', cuellos='', cumple=bool(libre > 0.98), puertas='', ref='Ord. 4.6.2.10', nota='fraccion libre %.3f; area libre %.2f m2' % (libre, libre * ru['area'])))
    # ---------- (9) circulacion con el mar (tripulacion)
    for per in ('P60',):
        for tid, goal, nm in (('T3', (18.7, -0.9), 'fondeo/amarre proa (molinete)'), ('T2', (1.6, -2.4), 'amarre popa')):
            a = Acc('R9 %s' % tid, '%s con mar (4.6.2.2: resto sentado): butaca -> %s y vuelta, ancho dinamico = 0,50 + 2 x 0,10 de balanceo del cuerpo' % (tid, nm), 'Ord. 4.6.2.2, 4.4.3; F11 HSC 4.4.5 (asideros)', 0.70, 1.90, per)
            sf = seat_front(BUT[tid]); a.seg('N0', sf, goal, per=per, label=tid + ' ida'); a.seg('N0', goal, sf, per=per, label=tid + ' vuelta'); a.L /= 2; a.t /= 2
            a.notes.append('exterior: pasamanos 0,90 m continuo x 0,3-17,0 (4.4.3) + agarraderas de puerta; interior: sin asidero continuo en el pasillo central 0,70 m (respaldos 1,05 m son el apoyo): se propone asidero en cielorraso y asas en respaldos (AJ_ASIDEROS, masa < 0,02 t, sin efecto en centros)')
            accs[(a.rid, per)] = a; recs.append(a.rec('N0'))
    # ---------- (10) panoles, fondeo, mastil
    for per in ('P50',):
        a = Acc('R10a', 'cubierta -> panol de proa E5 por ESC_PP (escotilla 0,60 x 0,60, 6 peldanos) y recorrido del panol', 'A3-41 (E5 sin transito); F11 HSC 4.7.18', 0.60, 0.0, per)
        a.seg('N0', (10.55, -2.0), (15.6, -1.3), per=per, label='cubierta>escotilla'); vert(a, 'ESC_PP')
        for tg, nm in (((16.6, 0.0), 'centro panol'), ((14.45, 0.0), 'a popa'), ((17.5, 0.0), 'a proa'), ((15.35, 0.20), 'BI2 cara de crujia (15,35; 0,20)')):
            a.seg('N3', (15.30, -0.70), tg, per=per, hmin=1.2, v=V_CAB, label=nm, trim=0.15)
        accs[(a.rid, per)] = a; recs.append(a.rec('N0+N3', extra='h neta E5 1,51 m (sin transito).'))
        a = Acc('R10b', 'cubierta -> molinete / fondeo y amarre en proa (estacion de trabajo junto al molinete)', 'Ord. 4.4.2.3 (area de embarco proa); 4.4.3', 0.70, 0.0, per)
        a.seg('N0', (10.55, -2.0), (18.75, -0.90), per=per, label='molinete B'); a.seg('N0', (10.55, 2.0), (18.75, 0.90), per=per, label='molinete E')
        accs[(a.rid, per)] = a; recs.append(a.rec('N0', extra='la estacion junto al molinete queda con %.2f m a cada lado del molinete y 0,10 m de pasamanos' % 0.88))
        a = Acc('R10c', 'cubierta -> caja de cadenas E6 (inspeccion/limpieza): escotilla de cubierta', 'BH5 colision sin aberturas bajo cubierta; Ord. 4.4.1 (tapas al ras)', 0.60, 0.0, per)
        ec = J['cubierta']['escotillas_servicio'][0]; a.seg('N0', (10.55, -2.0), (18.50, -0.5), per=per, label='escotilla de cadenas'); a.notes.append('ESC_CAD (v11): escotilla enrasada 0,60 x 0,60 en x %.2f-%.2f, y 0 (sobre la caja de cadenas, a popa del molinete)' % (ec['x0'], ec['x1']))
        accs[(a.rid, per)] = a; recs.append(a.rec('N0'))
        # mastil
        a = Acc('R10d', 'techo (cubierta de senales): acceso por escala exterior ESC_TECHO_EXT a babor, hasta la base del mastil', 'Ord. 4.6.2.5 (techo); A3-41', 0.60, 0.0, per)
        gap = N4.roof_poly[0][0] - 7.5; a.notes.append('borde de popa del techo x %.2f vs tope de la escala x 7,50: salto de %.2f m' % (N4.roof_poly[0][0], gap))
        a.seg('N4', (7.9, -1.25), (N4.xmast, -0.62), per=per, hmin=0.0, v=V_CAB, label='escala>mastil', trim=0.1); vert(a, 'ESC_TECHO_EXT')
        accs[(a.rid, per)] = a; recs.append(a.rec('N4', ok_extra=gap <= 0.15))
        a = Acc('R10e', 'techo: salida por S_TECHO (0,60 x 0,60, brazola 0,45) hasta la base del mastil; mastil D 0,30 (en x %.2f) vs brazola x 8,75-9,45' % N4.xmast, 'Ord. 4.6.2.5', 0.50, 0.0, per)
        a.seg('N4', (9.1, -0.62), (N4.xmast, -0.62), per=per, hmin=0.0, v=V_CAB, label='S_TECHO>mastil', trim=0.05)
        sep = 8.75 - (N4.xmast + 0.15); a.notes.append('separacion mastil-brazola %.2f m' % sep); accs[(a.rid, per)] = a; recs.append(a.rec('N4', ok_extra=sep >= 0.0))
    # ---------- (11) tapas de piso abiertas (puerto; mantenimiento): rellano compartido y cabina partida
    Nt, Nt1, Nt2 = LV['N0t'], LV['N0t1'], LV['N0t2']
    for per in ('P50', 'P60'):
        for did, st, go in (('S_POP', (7.30, 0.0), (10.30, -0.10)), ('S_LAT_E', (10.55, 2.0), (10.30, -0.10)), ('S_LAT_B', (10.55, -2.0), (10.30, -0.10))):
            a = Acc('R11a %s' % did, 'ESC_ALOJ ABIERTA (sola): %s -> borde de la abertura (10,30; -0,10) (uso normal del alojamiento, cabina con gente)' % did, 'F11 HSC 4.7.13 analogia (600 mm); A3-96', 0.60, 1.8, per)
            a.seg('N0t2', st, go, per=per, label='tope ESC_ALOJ', wreq=0.60); accs[(a.rid, per)] = a; recs.append(a.rec('N0t2'))
        a = Acc('R11c ambas abiertas', 'ESC_SM y ESC_ALOJ ABIERTAS A LA VEZ: S_LAT_B -> rellano compartido (10,25; 0,0): PROHIBIDO por traba mutua', 'F11 HSC 4.7.13 analogia (600 mm); A3-96', 0.60, 1.8, per)
        a.seg('N0t', (10.55, -2.0), (10.25, 0.0), per=per, label='rellano', wreq=0.60)
        ie, je = Nt.ij(10.25, 0.0); circ = 2 * float(Nt.edt()[ie, je]); a.notes.append('circulo inscripto en el rellano %.2f m; esquinas butaca P6/borde de la abertura a 0,42 m: cuello de esquina' % circ)
        accs[(a.rid, per)] = a; recs.append(a.rec('N0t'))
    a = Acc('R11b', 'ESC_SM ABIERTA (sola): ruta de servicio por cubierta -> S_POP/S_LAT -> rellano (10,25; 0,0)', 'A3-96 (procedimiento: tapa abierta solo sin pasajeros)', 0.60, 1.8, 'P50')
    a.seg('N0t1', (10.55, 2.0), (10.25, 0.0), per='P50', label='S_LAT_E>rellano', wreq=0.60)
    directa = astar(Nt1, (7.90, 0.0), (10.25, 0.0), 'P50', HMIN) is not None
    a.notes.append('S_POP -> rellano por DENTRO de la cabina con ESC_SM abierta: %s (hueco 0,70 x 2,00 m en el pasillo central) -> la tapa NO se abre con pasajeros (traba + cartel + barandilla de tapa); en servicio se rodea por cubierta' % ('POSIBLE' if directa else 'IMPOSIBLE (cabina partida)'))
    a.clase = 'mantenimiento'; accs[(a.rid, 'P50')] = a; recs.append(a.rec('N0t1'))
    # ---------- (12) E4: paneles de tanques y acceso a cuchetas desde el pie de ESC_ALOJ
    xp = ESC['ESC_ALOJ']['x_pie']
    for pn in J['alojamiento']['paneles_tanques']:
        a = Acc('R12 %s' % pn['id'], 'E4: pie de ESC_ALOJ -> punto de servicio de %s (cara de pasillo del %s, boca 0,40 x 0,55)' % (pn['id'], pn['tanque']), 'A4-62 (boca en cara de pasillo); F11 HSC 4.7.13 analogia', 0.60, 0.0, 'P50')
        a.seg('N1', (xp + 0.11, -0.10), pn['punto_servicio'], per='P50', hmin=1.2, v=V_CAB, label=pn['id'], trim=0.1, wreq=0.60)
        a.clase = 'mantenimiento'; accs[(a.rid, 'P50')] = a; recs.append(a.rec('N1'))
    for bed, yy in (('CU_E', 0.40), ('CU_B', -0.40)):
        a = Acc('R12 %s por la cabecera' % bed, 'E4: pie de ESC_ALOJ -> cabecera de la cucheta (2 peldanos abatibles 0,24/0,25/0,25 m, asa, x 12,00-12,20) %s' % bed, 'A3-96/A3-109 (salto piso-colchon 0,74 m en 3 saltos <= 0,25 m)', 0.60, 1.8, 'P60')
        a.seg('N1', (xp + 0.11, -0.10), (12.30, yy), per='P60', hmin=1.2, v=V_CAB, label=bed, trim=0.1, wreq=0.60)
        a.clase = 'operacion'; accs[(a.rid, 'P60')] = a; recs.append(a.rec('N1'))
    return recs, accs, det

# ================================================================================ FIGURAS
def draw_level(ax, L, xlim=None, ylim=None, title=None):
    img = np.ones((L.ny, L.nx, 3)) * 0.93                       # fondo
    fl = L.floor.T; ob = L.obst.T
    img[fl] = (1, 1, 1); img[ob & fl] = (0.55, 0.55, 0.58); img[ob & ~fl] = (0.55, 0.55, 0.58)
    ax.imshow(img, origin='lower', extent=(L.x0, L.x0 + L.nx * R, L.y0, L.y0 + L.ny * R), interpolation='nearest', zorder=0)
    for kind, g, col, lab in L.items:
        if kind == 'rect' and g is not None:
            ax.add_patch(Rectangle((g[0], g[1]), g[2], g[3], fc=col, ec='k', lw=0.4, alpha=0.9, zorder=2))
            if lab and g[2] * g[3] > 0.12: ax.text(g[0] + g[2] / 2, g[1] + g[3] / 2, lab, fontsize=5, ha='center', va='center', zorder=6)
        elif kind == 'circ': ax.add_patch(Circle((g[0], g[1]), g[2], fc=col, ec='k', lw=0.4, zorder=2))
    ax.set_aspect('equal'); ax.grid(True, lw=0.2, alpha=0.5)
    if xlim: ax.set_xlim(*xlim)
    if ylim: ax.set_ylim(*ylim)
    if title: ax.set_title(title, fontsize=8)
    ax.tick_params(labelsize=6)

COLS = ['#d62728', '#1f77b4', '#2ca02c', '#9467bd', '#ff7f0e', '#17becf', '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22']
def draw_path(ax, pts, col, lw=1.2, label=None, arrow=True):
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]; ax.plot(xs, ys, '-', color=col, lw=lw, alpha=0.85, zorder=5, label=label)
    if arrow and len(pts) > 6:
        k = len(pts) // 2; ax.annotate('', xy=pts[min(k + 3, len(pts) - 1)], xytext=pts[k], arrowprops=dict(arrowstyle='->', color=col, lw=1.0), zorder=6)
    ax.plot(xs[0], ys[0], 'o', color=col, ms=2.5, zorder=6); ax.plot(xs[-1], ys[-1], 's', color=col, ms=2.5, zorder=6)

# ================================================================================ (8) EVACUACION
EXITS = {'S_POP': dict(ins=(7.60, 0.0), out=(7.20, 0.0), w=0.70, tipo='puerta'), 'S_LAT_E': dict(ins=(10.55, 1.38), out=(10.55, 1.90), w=0.70, tipo='puerta'),
         'S_LAT_B': dict(ins=(10.55, -1.38), out=(10.55, -1.90), w=0.70, tipo='puerta'), 'S_VENT_E': dict(ins=(11.80, 1.38), out=(11.80, 1.85), w=0.60, tipo='ventana'),
         'S_VENT_B': dict(ins=(11.80, -1.38), out=(11.80, -1.85), w=0.60, tipo='ventana')}
ASIGN = {'P1': 'S_POP', 'P2': 'S_POP', 'P3': 'S_POP', 'P4': 'S_POP', 'P5': 'S_LAT_B', 'P6': 'S_LAT_B', 'P7': 'S_LAT_E', 'P8': 'S_LAT_E', 'T1': 'S_VENT_E', 'T2': 'S_VENT_B', 'T3': 'S_VENT_B'}
REUNION = (14.0, -1.375); BALSA = (15.35, -1.50)   # A3-225: lanzamiento por ambas bandas (tobogan a estribor, arrastre de la balsa por cubierta) no cambia la evacuacion: la prueba de 3 min es a reunion (4.6.2.11); A3-216: BALSA = acceso a la cuna (borde interior, y -1,60), dentro del puesto de reunion (y -1,50...+0,45)
SCEN = dict(EV.PAR); SCEN['pesim_bloqueo_lat_E'] = dict(EV.PAR['pesimista'], bloqueo='S_LAT_E')
ALT = {'S_LAT_B': 'S_LAT_E', 'S_LAT_E': 'S_LAT_B', 'S_POP': 'S_LAT_E', 'S_VENT_E': 'S_LAT_E', 'S_VENT_B': 'S_LAT_B'}

def run_evac(accs):
    N0 = LV['N0']; vent_open(N0); evac_paths = {}
    cab = {}; deck = {}; notes = []
    for pid, b in BUT.items():
        for ex, e in EXITS.items():
            per = 'P50' if e['tipo'] == 'ventana' else 'P60'
            pts = astar(N0, seat_front(b), e['ins'], per, hmin=0.5 if e['tipo'] == 'ventana' else HMIN)
            cab[(pid, ex)] = (plen(pts), pts) if pts else (None, None)
            if pts is None and e['tipo'] == 'ventana': notes.append('%s no llega a %s' % (pid, ex))
    for ex, e in EXITS.items():
        for gn, g in (('reunion', REUNION), ('balsa', BALSA)):
            pts = astar(N0, e['out'], g, 'P60'); deck[(ex, gn)] = (plen(pts), pts) if pts else (None, None)
    # ventana: paso por la ventana con P60 (hombros 0,60 vs hueco 0,60)
    wv = {per: astar(N0, EXITS['S_VENT_B']['ins'], EXITS['S_VENT_B']['out'], per, hmin=0.5) is not None for per in ('P50', 'P60')}
    # alojamiento y sala de maquinas
    N1 = LV['N1']; N2 = LV['N2']; extra = {}
    for bed, st in (('CU_E', (12.30, 0.40)), ('CU_B', (12.30, -0.40)), ('cocinero', (13.45, 0.37)), ('usuario toilette', (13.12, -0.80))):
        pe = astar(N1, st, (13.40, 0.0), 'P60'); le = plen(pe) if pe else None
        ps = astar(N1, st, (12.20, -0.10), 'P60'); ls = plen(ps) if ps else None
        extra[bed] = dict(L_emerg_N1=le, L_escala_N1=ls)
    rows = []; res = {}
    ar = lambda ex, P: P['t_ventana'] if EXITS[ex]['tipo'] == 'ventana' else 1.0 / (P['Fs'] * EXITS[ex]['w']) + P['t_umbral']
    for nom, P in SCEN.items():
        asg = dict(ASIGN)
        if P['bloqueo']:
            for k, v in list(asg.items()):
                if v == P['bloqueo']: asg[k] = ALT[v]
        arr = {}
        for pid in BUT:
            ex = asg[pid]; L_ = cab[(pid, ex)][0]
            if L_ is None: ex = ALT[ex]; L_ = cab[(pid, ex)][0]; asg[pid] = ex
            arr[pid] = (P['t_reac'] + P['t_chaleco'] + L_ / P['v_cab'], ex, L_)
        fin = {}; finb = {}
        for ex in set(a[1] for a in arr.values()):
            libre = 0.0
            for t, pid in sorted((a[0], k) for k, a in arr.items() if a[1] == ex):
                ini = max(t, libre); libre = ini + ar(ex, P); Ld = deck[(ex, 'reunion')][0]; Lb = deck[(ex, 'balsa')][0]
                fin[pid] = libre + Ld / P['v_cub'] + P['t_pos']; finb[pid] = libre + Lb / P['v_cub']
                rows.append(dict(escenario=nom, persona=pid, salida=ex, L_cabina_m=round(arr[pid][2], 2), t_llegada_s=round(t, 1), cola_s=round(ini - t, 1), L_cubierta_m=round(Ld, 2),
                                 t_reunion_s=round(fin[pid], 1), t_balsa_s=round(finb[pid], 1)))
        # alojamiento E4 (A3-104): 2 durmientes (t_reac +60 s [EST]) + cocinero + usuario del toilette (despiertos); salida por ESC_EMERG (escala vertical, de a uno) o ESC_ALOJ + puerta; cola en cada salida
        Lv = ESC['ESC_EMERG']['z_tope'] - ESC['ESC_EMERG']['z_pie']; Ls = math.hypot(*(stair_rec('ESC_ALOJ')[k] for k in ('dx', 'dz')))
        srv_E = Lv / V_VERT + P['t_tapa']; srv_S = Ls / V_ESC_S + P['t_tapa'] - 1.0
        tail_E = math.hypot(13.8 - REUNION[0], 0.0 - REUNION[1]) / P['v_cub'] + P['t_pos']
        tail_S = cab[('T2', 'S_LAT_B')][0] * 0.5 / P['v_cab'] + deck[('S_LAT_B', 'reunion')][0] / P['v_cub'] + P['t_pos']
        occ = [(bed, P['t_reac'] + 60.0 + P['t_chaleco'] + P['t_bajar'], extra[bed]) for bed in ('CU_E', 'CU_B')] + [(w_, P['t_reac'] + P['t_chaleco'], extra[w_]) for w_ in ('cocinero', 'usuario toilette')]
        libre = {'E': 0.0, 'S': 0.0}; e4fin = {}
        for nm_, tr_, ex_ in sorted(occ, key=lambda q: q[1] + min(q[2]['L_emerg_N1'], q[2]['L_escala_N1']) / P['v_cab']):
            opts = {}
            for k_, L_, sv, tl in (('E', ex_['L_emerg_N1'], srv_E, tail_E), ('S', ex_['L_escala_N1'], srv_S, tail_S)):
                arr_ = tr_ + L_ / P['v_cab']; ini_ = max(arr_, libre[k_]); opts[k_] = (ini_ + sv + tl, ini_ + sv, arr_, ini_)
            k_ = min(opts, key=lambda q: opts[q][0]); libre[k_] = opts[k_][1]; e4fin[nm_] = opts[k_][0]
            rows.append(dict(escenario=nom, persona=nm_ + (' (durmiente)' if nm_.startswith('CU_') else ' (E4)'), salida='ESC_EMERG' if k_ == 'E' else 'ESC_ALOJ + puerta', L_cabina_m=round(ex_['L_emerg_N1'] if k_ == 'E' else ex_['L_escala_N1'], 2), t_llegada_s=round(opts[k_][2], 1),
                             cola_s=round(opts[k_][3] - opts[k_][2], 1), L_cubierta_m=round(math.hypot(13.8 - REUNION[0], 0 - REUNION[1]), 2) if k_ == 'E' else round(deck[('S_LAT_B', 'reunion')][0], 2), t_reunion_s=round(opts[k_][0], 1), t_balsa_s=round(opts[k_][0] - P['t_pos'], 1)))
            fin[nm_] = opts[k_][0]
        # sala de maquinas: 1 persona (maquinista) en el frente/centro: ESC_E3 (cubierta de popa) o ESC_SM
        pa = astar(LV['N2'], (7.75, 0.45), (5.95, 0.0), 'P60', hmin=1.2); La = plen(pa)
        pb = astar(LV['N2'], (7.75, 0.45), (7.95, 0.0), 'P60', hmin=1.2); Lb = plen(pb)
        Lv3 = ESC['ESC_E3']['z_tope'] - ESC['ESC_E3']['z_pie']; Ls3 = math.hypot(stair_rec('ESC_SM')['dx'], stair_rec('ESC_SM')['dz'])
        tE3 = P['t_reac'] + P['t_chaleco'] + La / P['v_cab'] + Lv3 / V_VERT + 5.0 + plen(astar(N0, (5.9, -0.9), REUNION, 'P60')) / P['v_cub'] + P['t_pos']
        tSM = P['t_reac'] + P['t_chaleco'] + Lb / P['v_cab'] + Ls3 / V_ESC_S + 4.0 + deck[('S_LAT_B', 'reunion')][0] / P['v_cub'] + cab[('T2', 'S_LAT_B')][0] * 0.4 / P['v_cab'] + P['t_pos']
        rows.append(dict(escenario=nom, persona='maquinista E3', salida='ESC_E3 (alt. ESC_SM %.0f s)' % tSM, L_cabina_m=round(La, 2), t_llegada_s='', cola_s=0.0, L_cubierta_m='', t_reunion_s=round(min(tE3, tSM), 1), t_balsa_s=''))
        fin['maquinista'] = min(tE3, tSM)
        res[nom] = dict(t_max=max(fin.values()), persona=max(fin, key=fin.get), tmax_cabina=max(v for k, v in fin.items() if k in BUT))
    return rows, res, cab, deck, wv, notes, extra

def evac_figure(cab, deck, fn, central=True):
    N0 = LV['N0']; fig, axs = plt.subplots(2, 1, figsize=(13, 10), gridspec_kw=dict(height_ratios=[1, 1.15]))
    draw_level(axs[0], N0, (7.0, 14.5), (-3.2, 3.2), 'Evacuacion: cabina (central: P1-P4 -> S_POP, P5-P6 -> S_LAT_B, P7-P8 -> S_LAT_E, tripulantes -> ventanas)')
    k = 0
    for pid in BUT:
        ex = ASIGN[pid]; L_, pts = cab[(pid, ex)]
        if pts: draw_path(axs[0], pts, COLS[k % 10], 1.0, pid); k += 1
    for ex in ('S_POP', 'S_LAT_E', 'S_LAT_B', 'S_VENT_E', 'S_VENT_B'):
        L_, pts = deck[(ex, 'reunion')]
        if pts: draw_path(axs[0], pts, '0.3', 0.8, None, False)
    axs[0].legend(fontsize=5, ncol=6, loc='lower center')
    draw_level(axs[1], N0, (-0.3, 21.1), (-3.2, 3.2), 'Evacuacion: cubierta -> puesto de reunion (14,0-16,0; y -2,35...-0,40) y balsa (cuna x 14,6-16,0)')
    for ex in ('S_POP', 'S_LAT_E', 'S_LAT_B', 'S_VENT_E', 'S_VENT_B'):
        for gn, col in (('reunion', '#d62728'), ('balsa', '#1f77b4')):
            L_, pts = deck[(ex, gn)]
            if pts: draw_path(axs[1], pts, col, 1.0, '%s>%s %.1f m' % (ex, gn, L_) if ex in ('S_POP',) else None)
    ru = J['cubierta']['puesto_reunion']; axs[1].add_patch(Rectangle((ru['x0'], ru['y0']), ru['x1'] - ru['x0'], ru['y1'] - ru['y0'], fc='none', ec='g', lw=1.2, ls='--')); axs[1].text(15.0, -2.6, 'puesto de reunion', fontsize=6, ha='center')
    fig.tight_layout(); fig.savefig(os.path.join(OUT, fn), dpi=130); plt.close(fig)

def gather(accs, prefix, per, lvl=None):
    out = []
    for (rid, pp), a in accs.items():
        if rid.startswith(prefix) and pp == per:
            for (lv, pts, lab) in a.paths:
                if lvl is None or lv == lvl: out.append((rid, lab, pts))
    return out

def fig_level(lvl, items, fn, xlim, ylim, title, size=(13, 6), text=None, extra=None):
    fig, ax = plt.subplots(figsize=size); draw_level(ax, lvl, xlim, ylim, title)
    seen = {}
    for k, (rid, lab, pts) in enumerate(items):
        col = COLS[hash(rid) % 10] if rid not in seen else seen[rid]; seen[rid] = col
        draw_path(ax, pts, col, 1.0, None)
    hs = [Line2D([0], [0], color=c_, lw=1.5) for c_ in seen.values()]
    if seen: ax.legend(hs, list(seen.keys()), fontsize=5, ncol=4, loc='upper left', framealpha=0.8)
    if extra: extra(ax)
    if text: ax.text(0.99, 0.01, text, transform=ax.transAxes, fontsize=5.5, ha='right', va='bottom', bbox=dict(fc='w', ec='0.6', alpha=0.9))
    fig.tight_layout(); fig.savefig(os.path.join(OUT, fn), dpi=130); plt.close(fig)
from matplotlib.lines import Line2D

def wtxt(accs, key, per='P60'):
    a = accs.get((key, per)); return '%s: ancho min %.2f m' % (key, a.w) if a and a.w < 9 else key

def make_figures(accs, cab, deck):
    N0 = LV['N0']; vent_open(N0) if False else None
    # N0 cubierta completa
    it = gather(accs, 'R7', 'P60') + gather(accs, 'R2', 'P60') + gather(accs, 'R9', 'P60') + gather(accs, 'R10b', 'P50') + gather(accs, 'R10a', 'P50', 'N0') + gather(accs, 'R10c', 'P50') + gather(accs, 'R1 proa-B', 'P60')[:3] + gather(accs, 'R1 popa-E', 'P60')[:3]
    def ex_cub(ax):
        for x, lab in ((17.5, 'embarco proa'), (1.6, 'embarco popa')):
            ax.annotate(lab, (x, 2.9), fontsize=6, color='r', ha='center')
        ax.add_patch(Rectangle((1.0, 2.0), 1.2, 1.2, fc='none', ec='r', lw=0.6, ls=':')); ax.add_patch(Rectangle((1.0, -3.2), 1.2, 1.2, fc='none', ec='r', lw=0.6, ls=':'))
        ax.annotate('', xy=(10.55, 1.6), xytext=(10.55, 2.3), arrowprops=dict(arrowstyle='->', color='k'))
    fig_level(N0, it, 'circulacion_N0_cubierta.png', (-0.3, 21.1), (-3.3, 3.3), 'N0 CUBIERTA de trabajo (z 2,45-3,05): pasillos laterales R7, tripulacion R2/R9, panol R10a, fondeo R10b, caja de cadenas R10c, embarco R1 (v11)', (14, 6.5),
              'Pasillo lateral min %.2f m (>= 0,70, 4.4.2.3); area de embarco proa/popa libre; salto de umbral 0,48-0,49 m en puertas' % accs[('R7 babor', 'P60')].w, ex_cub)
    # N0 cabina
    it = gather(accs, 'R1 proa-B', 'P60') + gather(accs, 'R1 popa-E', 'P60') + gather(accs, 'R4', 'P60', 'N0')
    def ex_cab(ax):
        for sid, (x, y) in (('S_POP', (7.5, 0)), ('S_LAT_E', (10.55, 1.6)), ('S_LAT_B', (10.55, -1.6))): ax.annotate(sid, (x, y), fontsize=6, color='b', ha='center', va='bottom' if y >= 0 else 'top')
        ax.add_patch(Rectangle((7.95, -0.35), 2.0, 0.70, fc='none', ec='b', lw=0.8, ls='--')); ax.text(8.95, 0.0, 'tapa ESC_SM', fontsize=5, color='b', ha='center')
        ax.add_patch(Rectangle((10.55, -0.45), 1.6, 0.70, fc='none', ec='m', lw=0.8, ls='--')); ax.text(11.35, -0.1, 'tapa ESC_ALOJ', fontsize=5, color='m', ha='center')
        ax.text(9.27, -1.42, 'holgura 0,50 m', fontsize=5, ha='center'); ax.text(10.5, 1.42, 'pasillo transv. 0,71', fontsize=5, ha='center')
    fig_level(N0, it, 'circulacion_N0_cabina.png', (7.0, 13.6), (-2.1, 2.1), 'N0 CABINA (piso z 2,95, v13/A3-104: SOLO butacas, consola y pasillos; cocina y toilette BAJO CUBIERTA): R1 embarco->puerta->butaca (8 prac.), R4 hacia ESC_ALOJ', (13, 6.3),
              'Pasillo central 0,70 m (= puertas, 4.6.2.4); acceso a butacas exteriores de fila 1 por la holgura de 0,50 m (4.6.2.1): min %.2f m' % accs[('R1 proa-B', 'P60')].w, ex_cab)
    N1 = LV['N1']
    it = gather(accs, 'R4', 'P60', 'N1') + gather(accs, 'R5', 'P60', 'N1') + gather(accs, 'R12', 'P50') + gather(accs, 'R12', 'P60')
    fig_level(N1, it, 'circulacion_N1_alojamiento.png', (9.8, 14.2), (-2.1, 2.1), 'N1 ALOJAMIENTO E4 (A3-104: cuchetas + COCINA estribor + TOILETTE babor, piso rebajado z 0,36; cuchetas z 1,00): pie de ESC_ALOJ -> cabeceras, toilette, cocina y pie de ESC_EMERG', (11, 6), 'escala 59,3 grados (pie x 12,09): franjas junto a la escalera 0,35 m (E) / 0,15 m (B); servicios x 12,50-13,90; pasillo 1,10 m; bocas: TAD x 10,3-10,7 (E), TAG x 11,8-12,2 (E), TAN x 11,8-12,2 (B)')
    N2 = LV['N2']
    it = gather(accs, 'R6a', 'P60', 'N2') + gather(accs, 'R6b', 'P60', 'N2') + gather(accs, 'R6c', 'P50') + gather(accs, 'R6d', 'P50') + gather(accs, 'R6e', 'P50')
    fig, axs = plt.subplots(2, 1, figsize=(14, 9.5))
    draw_level(axs[0], N2, (-0.2, 10.2), (-2.8, 2.8), 'N2 locales de popa E1/E2/E3 (v11, NAVEGACION: ESC_SM bajada y trabada): recorridos de inspeccion R6 (TAB/CO2/ESC_AUX movidos, ESC_POP x 1,2)')
    for k, (rid, lab, pts) in enumerate(it): draw_path(axs[0], pts, COLS[k % 10], 0.9, None)
    axs[0].text(8.5, 2.45, 'cara EXTERIOR de motores (piso 0,13-0,31 m): sin acceso (aceptada, ver A3-96)', fontsize=6, ha='center', color='r')
    draw_level(axs[1], LV['N2s'], (-0.2, 10.2), (-2.8, 2.8), 'N2 modo SERVICIO en puerto: ESC_SM rebatida contra el trunk (x 9,70-9,95): frente de motores desde ESC_E3 con 1,10 m libres (R6c-S)')
    for k, (rid, lab, pts) in enumerate(gather(accs, 'R6c-S', 'P50')): draw_path(axs[1], pts, COLS[k % 10], 1.2, None)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'circulacion_N2_maquinas.png'), dpi=130); plt.close(fig)
    N3 = LV['N3']
    fig_level(N3, gather(accs, 'R10a', 'P50', 'N3'), 'circulacion_N3_panol.png', (13.8, 21.0), (-2.0, 2.0), 'N3 PANOL de proa E5 (z 1,00) y pique/caja de cadenas E6 (sin acceso bajo cubierta: escotilla de cubierta ESC_CAD)', (12, 4.5), 'ESC_PP (escotilla 0,60 x 0,60); pozo 0,90 x 0,60 + pasillo central 0,90 m (modulos de estiba, v11)')
    N4 = LV['N4']
    fig_level(N4, gather(accs, 'R10d', 'P50') + gather(accs, 'R10e', 'P50'), 'circulacion_N4_techo.png', (7.2, 13.6), (-2.0, 2.0), 'N4 CUBIERTA DE SENALES (z 5,05): escala exterior a babor, S_TECHO y mastil', (11, 5.2),
              'v11: borde de popa del techo a x 7,50 (sin salto); mastil a x 8,30 (a 0,30 m de la brazola de S_TECHO)')

# ================================================================================ SALIDAS
ACEPTADAS = {   # rutas sin solucion minima: se aceptan con justificacion y se propone alternativa (A3-96)
    # A3-245 (C5 v3): el escape pasa a |y| 1,00 z 2,00 sobre BAT/TAB: ya NO cruza el pasillo BAT-TF (|y| 1,15-1,87): los puntos de trabajo de TF (3,8; +-1,55) y los prefiltros quedan libres hasta el cielo (observacion de A3-243 cerrada). L_X/F_X_S cruzan por encima del escape a z 2,23-2,24 (altura libre 1,32 m sobre el piso de E2).
    'R6c E3 cara EXTERIOR': 'cara exterior del motor contra el forro (piso 0,13-0,31 m): no es ruta necesaria (filtros, bomba de agua, correas y alternador estan al frente/interior); alternativa para la alumna: motor 0,3 m hacia crujia (pasillo 1,10 -> 0,50 m: peor) o aceptar atencion por 3 caras [NV: manual del fabricante, A4-60.1b]',
    'R11a S_LAT': 'con ESC_ALOJ abierta, desde las puertas laterales se llega al borde de la abertura por un cuello de esquina de 0,42-0,50 m (butaca P6/P7 contra el borde de la abertura; A3-100: el valor gobernante es la distancia esquina-esquina 0,41-0,42 m que mide A7 (0,418), no el rayo perpendicular a la ruta de A3 (0,50/0,47); se adopta 0,42 m: pasa de perfil, no con hombros 0,50); es una ruta de ocasion: se ingresa al alojamiento por S_POP/pasillo central (0,70 m) o de perfil sin equipo; alternativa para la alumna: chaflanar 0,20 m las esquinas de la tapa o correr ESC_ALOJ 0,15 m mas a proa (choca con la consola)',
    'R11c': 'ambas tapas abiertas a la vez dejan un cuello de esquina de 0,42 m (butaca P6/P7 contra el borde de la abertura): se PROHIBE con traba mutua (cada tapa cumple abierta sola: R11a/R11b); alternativa para la alumna: correr ESC_ALOJ >= 0,30 m a proa (choca con la consola x 12,2) o retrasar las filas 2',
    'R12 BOCA_TAD': 'TAD (agua dulce, 200 L) en el bolsillo de popa de estribor de E4 (x 10,3-11,1), junto al cuerpo de la escala: franja de 0,35 m (A3-104; en v11 el TAG tenia 0,15 m a babor); la boca de limpieza es de uso anual, el llenado es por cubierta y la provision a presion; pasa de perfil (espesor 0,30 m); alternativa: estrechar la escala a 0,50 m (franjas 0,45/0,25) o intercambiar TAD con TAG (TAD x 11,2-12,2 con boca libre, TAG al bolsillo: desague de la pileta a 3 m)',
}
def clase_de(rid):
    if rid.startswith('R11a'): return 'operacion frecuente'
    if rid.startswith(('R6c', 'R6d', 'R6e', 'R10a', 'R10c', 'R10d', 'R10e', 'R11')) or rid.startswith('R12 BOCA'): return 'mantenimiento ocasional'
    if rid.startswith(('R6a', 'R6b')): return 'operacion + emergencia'
    return 'operacion frecuente'
def key(r): return (r['ruta'], r['persona'])
def estado(r):
    if r['cumple']: return 'CUMPLE'
    for k, txt in ACEPTADAS.items():
        if r['ruta'].startswith(k): return 'NO CUMPLE - aceptada: ' + txt
    return 'NO CUMPLE'
def load_base():
    fn = os.path.join(OUT, 'circulacion_c06_v10_base.csv'); out = {}
    if os.path.exists(fn):
        with open(fn, newline='', encoding='utf-8') as f:
            for q in csv.DictReader(f): out[(q['ruta'], q['persona'])] = dict(ancho_min_m=q['ancho_min_m_v10'], cumple=(q['cumple_v10'] == 'True') if q['cumple_v10'] != '' else None, cuellos=q['cuellos_v10'])
    return out
def main():
    m0 = load_base()
    r1, a1, d1 = run_all('v11')
    rows, res, cab, deck, wv, notes, extra = run_evac(a1)
    evac_figure(cab, deck, 'circulacion_evacuacion.png'); make_figures(a1, cab, deck)
    # A3-109 (obs. 6 de A7): el bloque 'evacuacion' del JSON se regenera con el modelo completo (cabina + E4 + maquinista, A* real)
    jf = os.path.join(OUT, 'arreglo_general.json'); Jx = json.load(open(jf, encoding='utf-8'))
    Jx['evacuacion'] = dict(metodo='c06_circulacion.py run_evac [EST] (A* real; cabina 11 personas + 2 durmientes + cocinero + usuario del toilette + maquinista; A3-109)', limite_s=180.0,
        escenarios={k_: dict(t_max_s=round(v_['t_max'], 1), persona_critica=v_['persona'], t_max_solo_cabina_s=round(v_['tmax_cabina'], 1), margen_s=round(180.0 - v_['t_max'], 1), cumple=bool(v_['t_max'] <= 180.0),
                           **{q_: SCEN[k_][q_] for q_ in ('t_reac', 't_chaleco', 'v_cab', 'v_cub', 'Fs', 't_umbral', 't_ventana', 't_pos', 't_bajar', 't_tapa', 'bloqueo')}) for k_, v_ in res.items()},
        supuestos='durmientes t_reac +60 s; bajada de cucheta 2/4 s y tapa de ESC_EMERG 5/10 s (central/pesimista); escala vertical 0,3 m/s; sin cola de cabina en ESC_EMERG (de a uno)',
        detalle_csv='salida_c04/circulacion_c06_evac.csv')
    json.dump(Jx, open(jf, 'w', encoding='utf-8'), indent=1, ensure_ascii=False, default=float)
    fields = ['ruta', 'descripcion', 'clase', 'persona', 'nivel', 'L_m', 't_s', 'ancho_min_m_v10', 'ancho_min_m_v11', 'ancho_req_m', 'pos_ancho_v11', 'altura_min_m', 'altura_req_m', 'pend_max_deg', 'n_giros', 'giro_D_min_m',
              'cuellos_v10', 'cumple_v10', 'cumple_v11', 'estado_v11', 'puertas', 'ref', 'nota_v11']
    with open(os.path.join(OUT, 'circulacion_c06.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for r in r1:
            q = m0.get(key(r), {})
            w.writerow(dict(ruta=r['ruta'], descripcion=r['descripcion'], clase=clase_de(r['ruta']), persona=r['persona'], nivel=r['nivel'], L_m=r['L_m'], t_s=r['t_s'], ancho_min_m_v10=q.get('ancho_min_m', ''), ancho_min_m_v11=r['ancho_min_m'], ancho_req_m=r['ancho_req_m'],
                            pos_ancho_v11=r['pos_ancho'], altura_min_m=r['altura_min_m'], altura_req_m=r['altura_req_m'], pend_max_deg=r['pend_max_deg'], n_giros=r['n_giros'], giro_D_min_m=r['giro_D_min_m'], cuellos_v10=q.get('cuellos', ''),
                            cumple_v10='' if q.get('cumple') is None else q.get('cumple'), cumple_v11=r['cumple'], estado_v11=estado(r), puertas=r['puertas'], ref=r['ref'], nota_v11=r['nota']))
    with open(os.path.join(OUT, 'circulacion_c06_evac.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); [w.writerow(r) for r in rows]
    with open(os.path.join(OUT, 'circulacion_c06_R1_detalle.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(d1[0].keys())); w.writeheader(); [w.writerow(r) for r in d1]
    # ---------------- filas para verificaciones_c04.csv
    def grp(prefixes, per):
        a = [r for r in r1 if any(r['ruta'].startswith(p) for p in prefixes) and r['persona'] in (per, '-')]
        b = [m0[key(r)] for r in a if key(r) in m0 and m0[key(r)]['cumple'] is not None]
        return a, b
    def fila(item, prefixes, per, req, extra=''):
        a, b = grp(prefixes, per)
        ws = [x['ancho_min_m'] for x in a if x['ancho_min_m'] != '']; hs = [x['altura_min_m'] for x in a if x['altura_min_m'] != '']
        nfail0 = sum(1 for x in b if not x['cumple']); nacep = sum(1 for x in a if (not x['cumple']) and estado(x).startswith('NO CUMPLE - aceptada')); nfail1 = sum(1 for x in a if not x['cumple']) - nacep
        val = 'ancho min %s m%s; v11: %s (%d/%d no cumplen%s); v10 (A3-92): %s (%d/%d no cumplian)%s' % (min(ws) if ws else '-', ('; altura min %s m' % min(hs)) if hs else '', 'CUMPLE' if nfail1 == 0 else 'NO CUMPLE', nfail1 + nacep, len(a), ('; %d aceptada(s) con justificacion' % nacep) if nacep else '', 'CUMPLE' if nfail0 == 0 else 'NO CUMPLE', nfail0, len(b), extra)
        return dict(item=item, valor=val, requisito=req, cumple=(False if nfail1 else ('falta dato' if nacep else True)))
    V = []
    V.append(fila('CIRC R1: embarco proa/popa -> puerta -> butaca (8 practicos, butacas ocupadas)', ['R1 '], 'P60', '>= 0,70 m pasillos (= puertas, 4.6.2.4; min 0,50); huelgo entre filas 0,50 m (A3-96, antes 0,40); h >= 1,90 en puertas', '; butacas exteriores de fila 1 (P1, P4) por el huelgo de 0,50 m; embarcar primero los exteriores'))
    V.append(fila('CIRC R2: tripulantes puesto <-> cubierta de embarco (ida y vuelta)', ['R2 '], 'P60', '>= 0,70 m (4.4.2.3 / 4.6.2.4), h >= 1,90 m'))
    V.append(fila('CIRC R3: cubierta <-> cabina por puertas (salto de umbral 0,48-0,49 m, ambos sentidos)', ['R3 '], 'P60', 'umbral >= 450 mm (4.5); sin escalon en cubierta de circulacion (4.4.2.1); agarraderas (4.4.2.2)', '; un solo paso de 0,49 m: riesgo de caida con equipo (agarraderas y antideslizante; alternativa para la alumna: estribo abatible de 0,25 m en cada puerta, solo en puerto)'))
    V.append(fila('CIRC R4: cabina <-> alojamiento por ESC_ALOJ (59,3 grados; 11 x 0,235 m; g+2h 0,611; ancho 0,60; pasamanos ambos lados; abertura x 10,55-12,15)', ['R4'], 'P60', 'ancho >= 0,60; 600 <= g+2h <= 660 mm (ISO 14122-3 cl.5.1 analogia); pendiente 45-75 grados = escala inclinada', '; R4 = 0,51 m es el minimo de los 8 practicos (P5/P8; P1-P4, P6, P7: 0,64-0,72); los tripulantes T1-T3 llegan al rellano con 0,40-0,42 m por la esquina de las butacas (misma esquina que R11c/CI23-25): pasan de perfil, uso excepcional (cocinero, usuario del toilette, durmientes); acceso a cuchetas por la cabecera con 2 peldanos abatibles de 0,25 m (A3-109; franjas junto a la escalera 0,35 m E / 0,15 m B)'))
    V.append(fila('CIRC R5a (A3-104): toilette BAJO CUBIERTA (E4): rellano de ESC_ALOJ -> escala -> pasillo -> toilette (puerta plegable 0,60 m; solado z 0,52)', ['R5 toilette'], 'P60', '>= 0,60 m (puerta 4.5; pasillo E4 1,10 m); frente libre al inodoro >= 0,50 m (4.6.2.4)', '; frente libre al inodoro 0,79 m; altura libre 1,92-1,99 m (local de uso eventual); el tramo butaca -> rellano es R4'))
    V.append(fila('CIRC R5b (A3-104): cocina BAJO CUBIERTA (E4): rellano -> escala -> pasillo -> anafe/pileta/heladera', ['R5 cocina'], 'P60', '>= 0,60 m', '; cocinero de pie en el pasillo (mesada a estribor, y 0,55-1,05)'))
    V.append(fila('CIRC R5c (A3-104): paso al pie de ESC_EMERG con el cocinero trabajando en el anafe', ['R5 paso'], 'P60', '>= 0,60 m', '; paso libre 0,80 m'))
    V.append(fila('CIRC R6a: cabina -> sala de maquinas por ESC_SM (51,3 grados; 10 x 0,225 m; g+2h 0,63)', ['R6a'], 'P60', 'ancho >= 0,60; 600 <= g+2h <= 660 mm (analogia); E3: h 1,66 m (marcha agachada, justificado)'))
    V.append(fila('CIRC R6b: cubierta de popa -> sala de maquinas por ESC_E3 (escotilla 0,70 x 0,70)', ['R6b'], 'P60', 'ancho >= 0,60; 2 medios de escape de E3 (F11 HSC 4.7.17, analogia)'))
    V.append(fila('CIRC R6c: inspeccion E3 (reductor, cara interior, prensaestopas, TSL; frente de motores con ESC_SM rebatida en puerto; cara exterior)', ['R6c'], 'P50', '>= 0,60 m en espacios sin dotacion (F11 HSC 4.7.13, analogia) [EST]', '; frente de motores solo con ESC_SM REBATIDA (servicio en puerto); cara exterior de motores sin acceso (aceptada)'))
    V.append(fila('CIRC R6d: inspeccion E2 (bocas de hombre de TF, tableros, CO2, aceite, baterias, prensaestopas BH2)', ['R6d E2'], 'P50', '>= 0,60 m (F11 HSC 4.7.13 analogia) [EST]', '; v11: TAB/CO2 corridos, ESC_AUX a x 5,30'))
    V.append(fila('CIRC R6e: inspeccion E1 (servos de timon) desde ESC_POP', ['R6e E1'], 'P50', '>= 0,60 m [EST]; E1 solo en puerto', '; ESC_POP a x 1,2 (v10 1,3)'))
    V.append(fila('CIRC R7: pasillos laterales de cubierta proa-popa, ambas bandas (hoja de puerta abatida 180 grados)', ['R7 estribor', 'R7 babor'], 'P60', '>= 0,70 m (4.4.2.3); pasamanos >= 0,90 m y <= 1,5 m del trancanil (4.4.3)', '; con la hoja a 90 grados quedarian 0,53 m: retencion obligatoria'))
    V.append(fila('CIRC R7b: area de embarco proa/popa libre y puesto de reunion', ['R7 area', 'R7 puesto'], '-', '>= 0,70 m libres (4.4.2.3); 0,35 m2/persona (4.6.2.10)'))
    V.append(fila('CIRC R9: circulacion de tripulacion con mar (T3 proa, T2 popa), resto sentado (4.6.2.2)', ['R9 '], 'P60', 'ancho dinamico 0,50 + 2 x 0,10 = 0,70 m; asideros continuos (F11 HSC 4.4.5, analogia)', '; interior: asidero en cielorraso y asas en respaldos (propuesta A3-96, < 0,02 t)'))
    V.append(fila('CIRC R10a: panol de proa E5 por ESC_PP (escotilla 0,60 x 0,60)', ['R10a'], 'P50', 'ancho >= 0,60 m [EST]', '; v11: estiba en 3 modulos con pozo bajo ESC_PP (v10: la escala aterrizaba dentro de la caja de estiba)'))
    V.append(fila('CIRC R10b: fondeo/amarre en proa (estacion junto al molinete)', ['R10b'], 'P50', '>= 0,70 m (4.4.2.3)'))
    V.append(fila('CIRC R10c: inspeccion de caja de cadenas E6', ['R10c'], 'P50', 'BH5 sin aberturas bajo cubierta -> escotilla de cubierta enrasada (4.4.1)', '; v11: ESC_CAD 0,60 x 0,60 en x 18,20-18,80 (A3-222); A3-225: tapa estanca con junta (7/94 3.6) y BH5 estanco; inspeccion solo en puerto'))
    V.append(fila('CIRC R10d: acceso al techo por ESC_TECHO_EXT hasta el mastil', ['R10d'], 'P50', 'salto escala-techo <= 0,15 m; ancho >= 0,60', '; v11: techo desde x 7,50 (sin salto)'))
    V.append(fila('CIRC R10e: techo: S_TECHO y mastil (mastil a x 8,30; brazola x 8,75-9,45)', ['R10e'], 'P50', 'sin solape mastil-brazola; ancho >= 0,50', '; v11: mastil 0,30 m a popa de la brazola'))
    V.append(fila('CIRC R11: tapas de piso ABIERTAS en puerto: rellano compartido ESC_SM/ESC_ALOJ >= 0,60 m y ruta de servicio por cubierta', ['R11'], 'P50', '>= 0,60 m (mantenimiento con tapa abierta) [EST]', '; con ESC_SM abierta la cabina queda partida: tapa NO se abre con pasajeros (traba + cartel + barandilla de tapa); ESC_ALOJ pasada 0,15 m a proa: rellano 0,60 m'))
    V.append(fila('CIRC R12: E4: bocas de tanques (TAN/TAG en el extremo de proa de la cara de pasillo, TAD en el bolsillo de popa) y acceso a cuchetas por la cabecera', ['R12'], 'P50', '>= 0,60 m [EST] (A4-62: boca 0,40 x 0,55 en cara de pasillo); cuchetas por la cabecera', '; A3-104: TAG a estribor junto a la cocina (x 11,2-12,2), TAD al bolsillo de popa de estribor (franja 0,35 m, aceptada con justificacion), TAN sin cambio'))
    gl = [(r.rid, g) for (rid, pp), r in a1.items() if pp == 'P60' and r.rid.startswith(('R1', 'R2', 'R3', 'R4', 'R5')) for g in r.giros]
    gmin = min(g[1][3] for g in gl) if gl else None; gmax = max(g[1][3] for g in gl) if gl else None
    nlt = sum(1 for g in gl if g[1][3] < 0.90)
    V.append(dict(item='CIRC giros: diametro libre del mayor circulo en los giros de R1-R5 (P60)', valor='%d giros: D min %.2f m, max %.2f m; %d con D < 0,90 m (pasillo central 0,70 m = puertas: el giro se hace en el vestibulo de popa 0,90 m, en el pasillo transversal 0,71 m o de perfil)' % (len(gl), gmin or 0, gmax or 0, nlt),
                  requisito='D >= 0,90 m deseable en giros (criterio de la alumna); 0,50 m = hombros (4.6.2.4)', cumple='falta dato' if nlt else True))
    for nom in ('central', 'pesimista', 'pesim_bloqueo_popa', 'pesim_bloqueo_babor', 'pesim_bloqueo_lat_E'):
        V.append(dict(item='CIRC R8 evacuacion (%s): cabina + 2 durmientes + cocinero + usuario del toilette + maquinista -> puesto de reunion con A* real' % nom, valor='T max %.0f s (%s); solo cabina (11 personas) %.0f s; limite 180 s (4.6.2.11): margen %.0f s; ventanas de escape pasan P50 %s / P60 %s' % (res[nom]['t_max'], res[nom]['persona'], res[nom]['tmax_cabina'], 180 - res[nom]['t_max'], wv['P50'], wv['P60']),
                      requisito='<= 180 s (4.6.2.11 / Agregado 4) [EST: durmientes t_reac +60 s y bajada de cucheta +2/+4 s, tapa ESC_EMERG 5/10 s, v 0,3 m/s escala vertical]', cumple=bool(res[nom]['t_max'] <= 180)))
    fn = os.path.join(OUT, 'verificaciones_c04.csv')
    with open(fn, newline='', encoding='utf-8') as f: old = list(csv.DictReader(f))
    old = [r for r in old if not r['item'].startswith('CIRC ')]
    with open(fn, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['item', 'valor', 'requisito', 'cumple']); w.writeheader(); [w.writerow(r) for r in old + V]
    p('filas CIRC agregadas a verificaciones_c04.csv: %d (total %d)' % (len(V), len(old) + len(V)))
    p('=== RESUMEN circulacion v11 (P60/P50) vs v10 (A3-92) ===')
    for r in r1:
        q = m0.get(key(r), {})
        if r['persona'] in ('P60', '-', 'P50') and (r['persona'] != 'P50' or r['ruta'].startswith(('R6c', 'R6d', 'R6e', 'R10', 'R11', 'R12'))):
            p('%-48s %-3s [%-22s] L %-5s w v10 %-5s v11 %-5s req %-4s h %-5s cumple v10 %-5s v11 %-5s | %s' % (r['ruta'][:48], r['persona'], clase_de(r['ruta']), r['L_m'], q.get('ancho_min_m', ''), r['ancho_min_m'], r['ancho_req_m'], r['altura_min_m'], q.get('cumple', ''), r['cumple'], (r['cuellos'] or '')[:70]))
    nf = [r for r in r1 if not r['cumple']]
    p('rutas que no cumplen en v11: %d de %d; aceptadas con justificacion: %d' % (len(nf), len(r1), sum(1 for r in nf if estado(r).startswith('NO CUMPLE - aceptada'))))
    for r in nf: p('  NO CUMPLE: %s (%s) %s' % (r['ruta'], r['persona'], estado(r)[:200]))
    for nom, v in res.items(): p('EVAC %-22s T max %.1f s (%s), cabina %.1f s, margen %.1f s' % (nom, v['t_max'], v['persona'], v['tmax_cabina'], 180 - v['t_max']))
    with open(os.path.join(OUT, 'circulacion_c06.txt'), 'w', encoding='utf-8') as f: f.write('\n'.join(LOG))

if __name__ == '__main__': main()
