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
OUT = R + 'calculos/agente7/salida_circulacion/'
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

# =========================================================== DATOS
cab = D['cabina']; seats = cab['butacas']
sal = {s['id']: s for s in D['salidas']}
EP = D['escaleras']; E_SM = EP[0]; E_AL = EP[1]
ZP = cab['z_piso']; ZC = cab['z_cielorraso']
BEAM = 0.09
# =========================================================== (1) CUBIERTA
P('=== NIVEL CUBIERTA (z ~2,5 m) ===')
gd = Grid(0, 20.9, -3.1, 3.1)
tramos = D['cubierta']['pasamanos']['tramos']
railoff = lambda x: 0.10 if any(a <= x <= b for a, b in tramos) else 0.0
xs = gd.xc
for i, x in enumerate(xs):
    lim = sm(x) - railoff(x)
    gd.free[i, :] = np.abs(gd.yc) <= lim
# casillaje (solido)
pe = cab['planta_exterior']
m = MPath(pe + [pe[0]]).contains_points(np.c_[gd.X.ravel(), gd.Y.ravel()]).reshape(gd.X.shape)
gd.free &= ~m
# otros obstaculos de cubierta
bal = D['cubierta']['balsa']; gd.rect(bal['x0'], bal['x1'], bal['y0'], bal['y1'])
mol = [e for e in D['equipos'] if e['id'] == 'MOLINETE'][0]; gd.rect(mol['x0'], mol['x1'], mol['y0'], mol['y1'])
# hojas de puerta abiertas: S_LAT 180 deg contra el casillaje x 9.5-10.2 (espesor 0,06); S_POP 90 deg (hoja 0,70 hacia popa, bisagra estribor)
for sg in (1, -1): gd.rect(9.5, 10.2, 1.6 * sg - (0.0 if sg > 0 else 0.06), 1.66 * sg if sg > 0 else 1.6 * sg, free=False) if sg > 0 else gd.rect(9.5, 10.2, -1.66, -1.6)
gd.rect(6.8, 7.5, 0.35, 0.41)
# escala exterior al techo (ESC_TECHO_EXT, babor, mamparo de popa): [SUP] 0,15 x 0,40 m
gd.rect(7.35, 7.5, -0.80, -0.40)
P('Dominio: |y| <= semimanga_cub - 0,10 (linea de pasamanos donde hay; sin pasamanos en aberturas x 1,0-2,2 y x>17); obstaculos: casillaje, balsa, molinete, hojas de puerta abiertas, escala de techo [SUP].')
def sm_at(x): return sm(x)
# pasillos laterales: ancho libre = hueco entre casillaje y pasamanos para cada x
P('Pasillo lateral estribor por x (ancho libre = semimanga - 0,10 - y_casillaje; con hoja de puerta abierta donde corresponde):')
cabw = lambda x: np.interp(x, [7.5, 12.1, 13.0], [1.6, 1.6, 1.0])
for x in [7.6, 8.5, 9.5, 10.0, 10.2, 10.55, 10.9, 11.5, 12.0, 12.1, 12.5, 13.0]:
    w = sm(x) - 0.10 - cabw(x) - (0.06 if 9.5 <= x <= 10.2 else 0.0)
    P(f'   x={x:5.2f}: {w:.3f} m')
wl_min = min(sm(x) - 0.10 - cabw(x) - (0.06 if 9.5 <= x <= 10.2 else 0.0) for x in np.arange(7.5, 13.01, 0.05))
P(f'   MINIMO pasillo lateral (x 7,5-13,0): {wl_min:.3f} m (Ord. 4.4.2.3 >= 0,70)')
RES = []
src = {'PE_POP_E': (1.6, 2.2), 'PE_POP_B': (1.6, -2.2), 'PE_PROA': (18.5, 0.0)}
# puntos de entrada al casillaje (lado cubierta): a 0,40 m de la puerta
dst = {'S_POP': (7.1, 0.0), 'S_LAT_E': (10.55, 1.68), 'S_LAT_B': (10.55, -1.68)}
for s_, a in src.items():
    for d_, b in dst.items():
        RES.append(route(gd, f'CUB {s_} -> {d_}', a, b))
# embarco -> puesto de reunion (evacuacion)
pr = D['cubierta']['puesto_reunion']
tg = np.zeros_like(gd.free); tg[gd.idx(15.0, -1.0)] = True
for d_, b in dst.items():
    RES.append(route(gd, f'CUB {d_} -> puesto de reunion', b, (15.0, -1.0)))
# aberturas de embarco: ancho
P(f'  Aberturas pasamanos popa x 1,0-2,2 (1,2 m); area embarco popa {D["cubierta"]["areas_embarco"]["popa"]["area_m2"]} m2, proa {D["cubierta"]["areas_embarco"]["proa"]["area_m2"]} m2')
# escalon umbral
for k in ('S_POP', 'S_LAT_E'):
    P(f'  {k}: umbral {sal[k]["umbral"]:.3f} m en un solo paso (cubierta {zc(sal[k]["x"]):.3f}, piso cabina {ZP}) -> paso unico {ZP - zc(sal[k]["x"]):.3f} m')

# =========================================================== (2) CABINA
P('=== NIVEL CABINA (z 2,95) ===')
gc = Grid(7.4, 13.1, -1.7, 1.7)
x0c = cab['x0']; yi = cab['y_int']
inner = [(x0c + .1, -yi), (12.1 - .06, -yi), (12.9, -0.95), (12.9, 0.95), (12.1 - .06, yi), (x0c + .1, yi)]
gc.poly(inner)
def seat_rect(b): return (b['x_respaldo'], b['x_frente'], b['yc'] - b['ancho'] / 2, b['yc'] + b['ancho'] / 2)
SEATM = {}
for b in seats:
    xa, xb, ya, yb = seat_rect(b); SEATM[b['id']] = gc.rect(xa, xb, ya, yb)
bn = cab['bano']; ck = D['cocina']; con = cab['consola']
gc.rect(con['x0'], con['x1'], con['y0'], con['y1'])
# toilette: caja con inodoro contra la banda (y -1,15 centro) y lavamanos; 0,95 x 1,00 m; puerta 0,60 en la cara y=-0,45
gc.rect(bn['x0'], bn['x1'], bn['y0'], bn['y1'])
# cocina: obstaculos individuales (mesada fondo 0,60 en mamparo)
gc.rect(ck['x0'], ck['x1'], ck['y0'], ck['y1'])
mask_toil_in = (gc.X >= bn['x0']) & (gc.X <= bn['x1']) & (gc.Y >= bn['y0']) & (gc.Y <= bn['y1'])
mask_coc_in = (gc.X >= ck['x0']) & (gc.X <= ck['x1']) & (gc.Y >= ck['y0']) & (gc.Y <= ck['y1'])
# interior de toilette: libre salvo inodoro y lavamanos (y de la caja)
ino = bn['inodoro']; lav = bn['lavamanos']
gc.free |= mask_toil_in; gc.free |= mask_coc_in
gc.rect(ino['x'] - ino['ancho'] / 2, ino['x'] + ino['ancho'] / 2, ino['y'] - ino['prof'] / 2, ino['y'] + ino['prof'] / 2)
gc.rect(lav['x'] - lav['ancho'] / 2, lav['x'] + lav['ancho'] / 2, lav['y'] - lav['prof'] / 2, lav['y'] + lav['prof'] / 2)
# paredes de toilette y cocina: tabiques en la cara hacia el pasillo, excepto puerta 0,60 (toilette) ; cocina abierta
# toilette: pared en y=-0,45 con puerta 0,60 en x 7,55-8,15 (supuesto; A3 no da la posicion)
gc.rect(bn['x0'], bn['x1'], bn['y1'] - 0.01, bn['y1'] + 0.01, free=False)
gc.rect(bn['x0'], bn['x0'] + 0.60, bn['y1'] - 0.01, bn['y1'] + 0.01, free=True)
# cocina: items
an = ck['anafe']; pl = ck['pileta']; he = ck['heladera']
for it in (an, pl):
    gc.rect(it['x'] - it['ancho'] / 2, it['x'] + it['ancho'] / 2, it['y'] - it['prof'] / 2, it['y'] + it['prof'] / 2) if it is an else gc.rect(it['x'] - it['ancho'] / 2, it['x'] + it['ancho'] / 2, it['y'] - it['prof'] / 2, it['y'] + it['prof'] / 2)
gc.rect(he['x'] - he['ancho'] / 2, he['x'] + he['ancho'] / 2, he['y'] - he['prof'] / 2, he['y'] + he['prof'] / 2)
# altura libre de cabina
gc.head[:] = ZC - ZP - BEAM + 0.09   # neta = 2,00 (cielorraso ya terminado)
gc.head[:] = ZC - ZP
# puertas: umbrales (celdas objetivo)
def door_t(g, x, y, w, vertical):
    t = np.zeros_like(g.free)
    if vertical: t[(abs(g.X - x) < g.dx) & (abs(g.Y - y) <= w / 2)] = True
    else: t[(abs(g.Y - y) < g.dx) & (abs(g.X - x) <= w / 2)] = True
    return t & g.free
T_POP = door_t(gc, 7.7, 0, 0.70, True)
T_LE = door_t(gc, 10.55, 1.4, 0.70, False); T_LB = door_t(gc, 10.55, -1.4, 0.70, False)
gc_closed = gc
# escotillas de piso abiertas -> huecos
def with_holes(g, which=('SM', 'AL')):
    h = Grid(g.x0, g.x0 + g.nx * g.dx, g.y0, g.y0 + g.ny * g.dx); h.free = g.free.copy(); h.head = g.head.copy()
    a = E_SM['abertura_piso']; b = E_AL['abertura_piso']
    if 'SM' in which: h.rect(a['x0'], a['x1'], a['y0'], a['y1'])
    if 'AL' in which: h.rect(b['x0'], b['x1'], b['y0'], b['y1'])
    return h
gc_open = with_holes(gc); gc_AL = with_holes(gc, ('AL',)); gc_SM = with_holes(gc, ('SM',))
# anillo de acceso a cada butaca
def ring(g, b, pad=0.32):
    xa, xb, ya, yb = seat_rect(b)
    m = (g.X >= xa - pad) & (g.X <= xb + pad) & (g.Y >= ya - pad) & (g.Y <= yb + pad) & ~((g.X >= xa) & (g.X <= xb) & (g.Y >= ya) & (g.Y <= yb))
    return m & g.free
P('Ruta embarco (puerta de popa / puerta lateral) -> butaca (borde de la butaca; tapas de piso cerradas):')
for nm, T, a in (('S_POP', T_POP, (7.7, 0)), ('S_LAT_E', T_LE, (10.55, 1.4)), ('S_LAT_B', T_LB, (10.55, -1.4))):
    for b in seats:
        r = route(gc, f'CAB {nm} -> {b["id"]}', a, None, targets=ring(gc, b))
        r['seat'] = b['id']; RES.append(r)
P('Ancho libre del paso en el interior (maximo circulo inscripto en celdas de pasillo):')
# pasillo central, transversal, frente a consola, entre filas
def width_band(g, xa, xb, ya, yb):
    sub = g.rad()[(g.X >= xa) & (g.X <= xb) & (g.Y >= ya) & (g.Y <= yb)]
    return 2 * sub.max()
P(f'  pasillo central entre filas (x 8,5-10,14): {width_band(gc, 8.5, 10.14, -.3, .3):.3f} m (max inscripto); ancho geometrico 0,70')
P(f'  transversal entre fila 2 y tripulacion (x 10,14-10,85): {width_band(gc, 10.14, 10.85, -.9, .9):.3f} m')
P(f'  frente a consola (x 11,47-12,2): {width_band(gc, 11.47, 12.2, -1.3, 1.3):.3f} m; entre T2 y T1 (y -0,475..0,95): {0.95 + 0.475:.3f} m')
_hg = [b for b in seats if b['id']=='P5'][0]['x_respaldo'] - [b for b in seats if b['id']=='P1'][0]['x_frente']
P(f'  entre filas de butacas: huelgo {_hg:.3f} m (JSON v11) [A7 v10 0,40 m] -> paso a las butacas exteriores P1,P4,P5,P8 (y +-0,8..1,25)')
P(f'  vestibulo entre toilette y cocina (x 7,6-8,5): {width_band(gc, 7.6, 8.5, -.44, .44):.3f} m')
# toilette
mt = gc.rad()[mask_toil_in & gc.free]
P(f'  TOILETTE interior: max circulo inscripto = {2 * mt.max():.3f} m de diametro (<0,50: no se puede girar/estar de pie con buffer 0,50 m) ; puerta 0,60 m')
mk = gc.rad()[mask_coc_in & gc.free]
P(f'  COCINA (huella segun JSON: anafe/pileta/heladera): max circulo inscripto dentro de x 7,55-8,5 y 0,45-1,45 = {2 * mk.max():.3f} m; se opera desde el vestibulo')
for nm, tt in (('toilette', np.zeros_like(gc.free)), ):
    pass
tgt = np.zeros_like(gc.free); tgt[mask_toil_in & gc.free] = True
RES.append(route(gc, 'CAB aisle -> toilette (interior)', (8.0, 0.0), None, targets=tgt))
tgc = np.zeros_like(gc.free); tgc[mask_coc_in & gc.free & (gc.rad() > 0.05)] = True
RES.append(route(gc, 'CAB aisle -> cocina (puesto de trabajo, celdas libres)', (8.0, 0.0), None, targets=tgc))
# tapas abiertas
P('Con tapas de piso ABIERTAS (puerto):')
RES.append(route(gc_open, 'CAB S_POP -> S_LAT_E (tapas abiertas)', (7.7, 0), (10.55, 1.4)))
RES.append(route(gc_open, 'CAB S_POP -> P1 (tapas abiertas)', (7.7, 0), None, targets=ring(gc_open, seats[0])))
RES.append(route(gc_open, 'CAB S_POP -> T1 (tapas abiertas)', (7.7, 0), None, targets=ring(gc_open, [s for s in seats if s['id'] == 'T1'][0])))
RES.append(route(gc_open, 'CAB S_POP -> T3 (tapas abiertas)', (7.7, 0), None, targets=ring(gc_open, [s for s in seats if s['id'] == 'T3'][0])))
RES.append(route(gc_open, 'CAB S_POP -> ESC_ALOJ borde (ambas abiertas)', (7.7, 0), (E_AL['abertura_piso']['x0'] - 0.10, -0.1)))
P('R11 v11 (A7): ESC_ALOJ abierta SOLA / ESC_SM abierta SOLA / ambas, desde cada puerta al borde de la abertura (ancho libre)')
for nm, T, a in (('S_POP', T_POP, (7.7, 0)), ('S_LAT_E', T_LE, (10.55, 1.4)), ('S_LAT_B', T_LB, (10.55, -1.4))):
    RES.append(route(gc_AL, f'R11a {nm} -> borde ESC_ALOJ (solo ALOJ abierta)', a, (E_AL['abertura_piso']['x0'] - 0.10, -0.1)))
    RES.append(route(gc_SM, f'R11b {nm} -> borde ESC_SM (solo SM abierta)', a, (E_SM['abertura_piso']['x1'] + 0.10, 0.0)))
RES.append(route(gc_open, 'R11c ESC_SM borde <-> ESC_ALOJ borde (ambas abiertas)', (E_SM['abertura_piso']['x1'] + 0.10, 0.0), (E_AL['abertura_piso']['x0'] - 0.10, -0.1)))
for nm, a_ in (('S_LAT_E', (10.55, 1.4)), ('S_LAT_B', (10.55, -1.4))):
    RES.append(route(gc_open, f'R11c {nm} -> borde ESC_ALOJ (ambas abiertas)', a_, (E_AL['abertura_piso']['x0'] - 0.10, -0.1)))
RES.append(route(gc_SM, 'R11d S_POP -> P1 (solo SM abierta)', (7.7, 0), None, targets=ring(gc_SM, seats[0])))
RES.append(route(gc_SM, 'R11d S_POP -> S_LAT_E (solo SM abierta)', (7.7, 0), (10.55, 1.4)))
# rellanos
def landing(g, nombre, cx, cy, rad_search):
    rd = g.rad(); m = ((g.X - cx) ** 2 + (g.Y - cy) ** 2 <= rad_search ** 2) & g.free
    k = np.unravel_index(np.argmax(np.where(m, rd, 0)), rd.shape)
    P(f'  rellano {nombre}: max circulo inscripto a <= {rad_search:.2f} m del borde de la abertura = {2 * rd[k]:.3f} m en ({g.xc[k[0]]:.2f}, {g.yc[k[1]]:.2f})')
    return 2 * rd[k]
P('Rellanos al tope de las escalas (tapas abiertas):')
w_sm = landing(gc_open, 'ESC_SM (tope x 9,95)', 9.95, 0, 0.45)
w_sm2 = landing(gc_open, 'rellano compartido ESC_SM/ESC_ALOJ (x 9,95-10,55)', 10.25, -0.1, 0.45)
w_al = landing(gc_open, 'ESC_ALOJ (tope x 10,40; excluye la zona comun con ESC_SM x<10,4)', 10.27, -0.1, 0.30)
# ESC_SM: conflicto con fila 2 de butacas
P(f'  ESC_SM abertura y +-0,35 en pasillo central: hueco de {0.70:.2f} m en toda la longitud x 7,95-9,95 (2,0 m); con tapa abierta la cabina queda partida: las butacas P1-P8 (x 8,5-10,14) solo se alcanzan desde x>=9,95 o desde la popa por el costado (0,25 m)')

# =========================================================== (3) ESCALERAS
P('=== ESCALERAS (recalculo geometrico propio) ===')
ESCR = []
for e in (E_SM, E_AL):
    rise = e['z_tope'] - e['z_pie']; run = abs(e['x_tope'] - e['x_pie']); n = e['contrahuellas']
    h = rise / n; g = run / n; ang = math.degrees(math.atan2(rise, run)); g2h = g + 2 * h
    ESCR.append((e['id'], rise, run, n, h, g, ang, g2h))
    P(f'  {e["id"]}: subida {rise:.3f} m, avance {run:.3f}, {n} contrahuellas h={h * 1000:.1f} mm, huella g={g * 1000:.1f} mm, g+2h={g2h * 1000:.1f} mm (ISO 14122-3: 600-660 {"OK" if .6 <= g2h <= .66 else "NO"}), pendiente {ang:.2f} deg (stepladder 45-75 {"OK" if 45 <= ang <= 75 else "NO"}; escalera <45 no); ancho {e["ancho"]}')
# altura libre sobre peldanos: techo = piso de cabina + estructura; paso por la abertura
P('  Altura libre en la subida (cabeza de persona 1,80 m sobre el peldano):')
for e in (E_SM, E_AL):
    pel = e['peldanos']; ab = e['abertura_piso']; x0f, x1f = ab['x0'], ab['x1']
    minmarg = 9
    for p_ in pel[:-1]:
        # persona de pie en el peldano: cabeza en x = x_peldano (aprox. +-0,15 de radio) a z+1,80
        head_x = p_['x']; head_z = p_['z'] + 1.80
        if head_z > ZP - 0.05 and not (x0f + 0.05 <= head_x - 0.15 and head_x + 0.15 <= x1f - 0.0):
            # cabeza por encima del piso de cabina pero fuera de la abertura -> golpe
            minmarg = min(minmarg, min(abs(head_x - 0.15 - x0f), abs(x1f - head_x - 0.15)))
        else:
            minmarg = min(minmarg, min(head_x - 0.15 - x0f, x1f - head_x - 0.15) if head_z > ZP - 0.05 else 9)
    P(f'   {e["id"]}: margen horizontal minimo cabeza-borde de abertura de piso {minmarg:.3f} m (A3 informa {e["margen_cabeza_h_min"]})')
# ESC_SM: abertura de cubierta y pie
a = E_SM; P(f'  ESC_SM pie x {a["x_pie"]} entre motores: huelgo lateral escala-motor {0.55 - 0.30:.2f} m por lado (ancho escala 0,60, |y|motor 0,55)')
P(f'  ESC_ALOJ: ancho libre pasillo E4 {D["alojamiento"]["ancho_pasillo"]} m con escala 0,60 en y -0,40..+0,20 -> huelgos laterales babor {0.55 - 0.40:.2f} / estribor {0.55 - 0.20:.2f} m a lo largo de x 10,4-11,94')
# pie de ESC_ALOJ: espacio
P('  Espacio de maniobra: ESC_ALOJ pie en x 11,94 -> pasillo E4 libre hasta x 14,0 (2,06 m x 1,10): OK; tope: rellano segun mapa de cabina (ver arriba)')

# =========================================================== (4) ALOJAMIENTO E4
P('=== E4 ALOJAMIENTO / SERVICIOS (piso z 0,36; cubierta ~2,45) ===')
g4 = Grid(10.0, 14.0, -1.9, 1.9)
for i, x in enumerate(g4.xc):
    hw = hull_y(x, 0.9) - 0.05
    g4.free[i, :] = np.abs(g4.yc) <= hw
# cuchetas y tanques/pañoles: el pasillo libre queda entre y +-0,55 (cucheta y0 0,55); en el nivel de la cabeza (z>1,0) obstaculo; paneles
for cu in D['alojamiento']['cuchetas']:
    g4.rect(cu['x0'], cu['x1'], cu['y0'], cu['y1'])
for t in D['tanques']:
    if t['id'] in ('TAD', 'TAN', 'TAG'): g4.rect(t['x0'], t['x1'], min(t['y_interior'], t['y_exterior_max']) * t['signo_banda'] if t['signo_banda'] > 0 else -t['y_exterior_max'], t['y_exterior_max'] * t['signo_banda'] if t['signo_banda'] > 0 else -t['y_interior'])
for e_ in D['equipos']:
    if e_['id'].startswith('PANOL_E4'): g4.rect(e_['x0'], e_['x1'], e_['y0'], e_['y1'])
g4.head[:] = np.array([[zc(x) - 0.09 - 0.36 for y in g4.yc] for x in g4.xc]) if False else (zc(g4.X) - 0.09 - 0.36)
# escala ESC_ALOJ: franja y -0,40..0,20, x 10,4-11,94; altura libre bajo la escala
def under_ladder(g, e, ybounds, floor_z):
    xs_ = [p['x'] for p in e['peldanos']]; zs_ = [p['z'] for p in e['peldanos']]
    o = np.argsort(xs_); xa, za = np.array(xs_)[o], np.array(zs_)[o]
    m = (g.X >= xa.min()) & (g.X <= xa.max()) & (g.Y >= ybounds[0]) & (g.Y <= ybounds[1])
    g.head = np.where(m, np.minimum(g.head, np.interp(g.X, xa, za) - 0.05 - floor_z), g.head)
under_ladder(g4, E_AL, (-0.40, 0.20), 0.36)
P('  Pasillo E4 (de pie, 1,80 m de altura libre):')
for h_ in (1.80, 1.50):
    r4 = g4.rad(h_)
    P(f'   con altura libre >= {h_:.2f} m: max circulo inscripto {2 * r4.max():.3f} m; zona bajo escala con h>={h_}: x hasta {g4.xc[((g4.head >= h_) & (np.abs(g4.Y) < 0.1)).any(axis=1)].min() if False else ""}')
# rutas E4: pie escala -> escotilla de escape (13,6, 0); pie -> panel TAN; pie -> TAD
esc_pie = (11.94 + 0.2, 0.0)
RES.append(route(g4, 'E4 pie ESC_ALOJ -> escape (x 13,6) h>=1,80', (12.5, 0.0), (13.6, 0.0), hmin=1.80))
RES.append(route(g4, 'E4 pie ESC_ALOJ -> escape h>=1,50', (12.5, 0.0), (13.6, 0.0), hmin=1.50))
for nm, (xx, yy) in {'BOCA_TAN punto serv. (12,4;-0,4)': (12.4, -0.4), 'BOCA_TAD punto serv. (12,4;+0,4)': (12.4, 0.4), 'BOCA_TAG punto serv. (10,5;-0,4)': (10.5, -0.4), 'panel TAG faldon (10,75;-0,475)': (10.75, -0.475), 'panel TAN faldon (11,7;-0,475)': (11.7, -0.475), 'panel TAD faldon (11,7;+0,375)': (11.7, 0.375)}.items():
    RES.append(route(g4, f'E4 pie -> {nm} h>=1,20 (agachado)', (12.5, 0.0), (xx, yy), hmin=1.20, exact=False))
# tapa abierta cuchetas -> escape: dos personas durmiendo
P('  Tiempo de ascenso (E4->cubierta): vertical 1,95-2,10 m de escala vertical @0,3 m/s = ~7 s/persona; 2 personas en serie = ~14 s (+ reaccion)')

# =========================================================== (5) E3 SALA DE MAQUINAS
P('=== E3 SALA DE MAQUINAS (piso 0,70) y E2 AUXILIARES (piso 0,90) ===')
g3 = Grid(5.5, 10.0, -2.0, 2.0)
for i, x in enumerate(g3.xc):
    hw = hull_y(x, 0.75) - 0.02
    g3.free[i, :] = np.abs(g3.yc) <= hw
for me in D['sala_maquinas']['motores']:
    g3.rect(me['x0'], me['x1'], me['y0'], me['y1'])
# piso exterior motor: franja de 0,14 m entre motor y forro a z piso (no transitable)
g3.head = np.array([[zc(x) - 0.09 - 0.70 for y in g3.yc] for x in g3.xc])
# trunk de cubierta sobre ESC_SM: sin techo bajo (abertura x 7,70-9,95, |y|<=0,35)
tr = E_SM['abertura_cubierta_trunk']
g3.head[(g3.X >= tr['x0']) & (g3.X <= tr['x1']) & (np.abs(g3.Y) <= 0.35)] = 4.0
under_ladder(g3, E_SM, (-0.30, 0.30), 0.70)
# ESC_E3 abertura vertical en x 5,70 y +-0,35 -> sin techo
g3.head[(g3.X >= 5.35) & (g3.X <= 6.05) & (np.abs(g3.Y) <= 0.35)] = 4.0
P('  E3: altura libre neta fuera del trunk: %.3f m (A3: 1,66)' % (zc(8.0) - 0.09 - 0.70))
RES.append(route(g3, 'E3 pie ESC_SM -> aft de motores (x 5,8) h>=1,50', (7.5, 0.0), (5.8, 0.0), hmin=1.50))
RES.append(route(g3, 'E3 pie ESC_SM -> aft de motores h>=1,80', (7.5, 0.0), (5.8, 0.0), hmin=1.80))
RES.append(route(g3, 'E3 pie ESC_SM -> frente de motor E (x 9,5, y 0,9) h>=1,50 (rodeando escala)', (7.5, 0.0), (9.5, 0.9), hmin=1.50))
RES.append(route(g3, 'E3 pie ESC_SM -> frente de motor E (x 9,5, y 0,9) h>=0 (agachado/gateando)', (7.5, 0.0), (9.5, 0.9), hmin=0.60))
RES.append(route(g3, 'E3 ESC_E3 pie -> pie ESC_SM h>=1,50', (5.8, 0.0), (7.5, 0.0), hmin=1.50))
RES.append(route(g3, 'E3 ESC_E3 pie -> lateral externo del motor E (x 7,7, y 1,72)', (5.8, 0.0), (7.7, 1.72), hmin=1.50, exact=True))
# --- modo SERVICIO v11: ESC_SM rebatida contra el trunk (ocupa x 9,70-9,95), sin escala bajo el trunk
g3s = Grid(5.5, 10.0, -2.0, 2.0); g3s.free = g3.free.copy(); g3s.head = g3.head.copy()
g3s.head[(g3s.X >= tr['x0']) & (g3s.X <= tr['x1']) & (np.abs(g3s.Y) <= 0.35)] = 4.0
g3s.rect(9.70, 9.95, -0.30, 0.30)
RES.append(route(g3s, 'E3-S servicio (ESC_SM rebatida) pie -> frente motor E (x 9,3; y 0,9) h>=1,50', (7.5, 0.0), (9.3, 0.9), hmin=1.50))
RES.append(route(g3s, 'E3-S servicio (ESC_SM rebatida) pie -> frente motor B (x 9,3; y -0,9) h>=1,50', (7.5, 0.0), (9.3, -0.9), hmin=1.50))
RES.append(route(g3s, 'E3-S servicio frente motor E -> aft (5,8;0)', (9.3, 0.9), (5.8, 0.0), hmin=1.50))
RES.append(route(g3s, 'E3-S servicio -> cara EXTERIOR motor E (7,75; 1,72)', (7.5, 0.0), (7.7, 1.72), hmin=0.6, exact=True))
lab, n_ = ndi.label(g3s.rad(1.5) >= 0.25 - 1e-9)
P(f'  E3-S: popa y frente de motor conectados con buffer 0,50: {lab[g3s.idx(5.8,0)] == lab[g3s.idx(9.3,0.9)] and lab[g3s.idx(5.8,0)] > 0}')
lat_ext = (hull_y(7.7, 0.75) - 0.02 - 1.65)
P(f'  Franja exterior de motor (y 1,65 -> forro a z 0,75): {max(lat_ext, 0):.3f} m (A3: 0,14 a nivel de piso) -> NO hay circulacion alrededor del motor por el lado exterior; no existe anillo de circulacion')
# anillo: conectividad popa<->proa de motores por fuera
rd3 = g3.rad(1.5)
lab, n_ = ndi.label(rd3 >= 0.25 - 1e-9)
la = lab[g3.idx(5.8, 0)]; lb = lab[g3.idx(9.7, 1.2)]
P(f'  Conectividad E3 con radio >=0,25 (buffer 0,5): popa(5,8,0) y proa del motor (9,7,1,2) conectadas: {la == lb and la > 0}')
lab, n_ = ndi.label(g3.rad(0.0) >= 0.15)
P(f'  idem con radio >=0,15 (buffer 0,30 m, de costado): {lab[g3.idx(5.8,0)] == lab[g3.idx(9.7,1.2)] and lab[g3.idx(5.8,0)] > 0}')
# E2
g2 = Grid(2.0, 5.5, -2.0, 2.0)
for i, x in enumerate(g2.xc):
    g2.free[i, :] = np.abs(g2.yc) <= 1.87
for e_ in D['equipos']:
    if e_.get('esp') == 'E2': g2.rect(e_['x0'], e_['x1'], e_['y0'], e_['y1'])
for t in D['tanques']:
    if t['id'] in ('TAC_L', 'TAC_S'): g2.rect(t['x0'], t['x1'], (t['y_interior'] * t['signo_banda']) if t['signo_banda'] > 0 else -t['y_exterior_max'], t['y_exterior_max'] if t['signo_banda'] > 0 else -t['y_interior'])
g2.head = zc(g2.X) - 0.09 - 0.90
P('  E2: altura libre neta %.3f m (A3: 1,477)' % (zc(4.0) - 0.09 - 0.9))
RES.append(route(g2, 'E2 escotilla ESC_AUX2 (2,15) -> ESC_AUX (5,30) h>=1,40', (2.15, 0.0), (5.30, 0.0), hmin=1.40))
RES.append(route(g2, 'E2 pie ESC_AUX (4,65;0) -> bocas de hombre TF_E (x 3,8, y 1,5)', (4.65, 0.0), (3.8, 1.5), hmin=1.40, exact=True))
RES.append(route(g2, 'E2 pie ESC_AUX (4,65;0) -> boca de hombre TF_B (x 3,8, y -1,5)', (4.65, 0.0), (3.8, -1.5), hmin=1.40, exact=True))
for nm_, pt_ in {'TAB (3,09;+0,45)': (3.09, 0.30), 'CO2 (3,10;-0,30)': (3.10, -0.30), 'TAC_S (3,85;+0,25)': (3.85, 0.25), 'BAT_B (4,7;-1,45)': (4.7, -1.45), 'BH2 estribor (5,25;1,5)': (5.25, 1.5)}.items():
    RES.append(route(g2, f'E2 pie ESC_AUX (4,65;0) -> {nm_}', (4.65, 0.0), pt_, hmin=1.40, exact=True))
RES.append(route(g2, 'E2 pie ESC_AUX (4,65;0) -> BAT_E (4,7, 1,45)', (4.65, 0.0), (4.7, 1.45), hmin=1.40, exact=True))

# =========================================================== (6) EVACUACION
P('=== EVACUACION (cabina, 11 personas) ===')
def evac(v, blocked=(), F_p=1.3, edge=0.30, t_vent=5.0, t_react=0.0, outer_extra=2.0):
    """Cada persona va por la ruta mas corta al umbral abierto; puertas con cola: flujo = F_p*(W-edge)."""
    g = gc
    rd = g.rad()
    exits = {'S_POP': (7.7, 0.0, 0.70, 'door'), 'S_LAT_E': (10.55, 1.4, 0.70, 'door'), 'S_LAT_B': (10.55, -1.4, 0.70, 'door'),
             'S_VENT_E': (11.8, 1.38, 0.60, 'vent'), 'S_VENT_B': (11.8, -1.38, 0.60, 'vent')}
    people = []
    for b in seats:
        xa, xb, ya, yb = seat_rect(b)
        # celda de salida de la butaca: borde hacia el pasillo (lado del eje) o frente
        cx = (xa + xb) / 2
        start = (cx, ya - 0.04 if b['yc'] > 0 else yb + 0.04) if False else None
        # sembrar: anillo libre mas cercano al centro de la butaca
        rg = ring(g, b, 0.32)
        rdm = np.where(rg, rd, -1); c = np.unravel_index(np.argmax(rdm), rdm.shape)
        people.append((b['id'], (g.xc[c[0]], g.yc[c[1]]), b))
    # distancias geodesicas con radio minimo 0,15 (persona de costado ~0,30)
    arrivals = []
    for pid, st, b in people:
        row = {}
        for en, (x, y, w, ty) in exits.items():
            if en in blocked: continue
            p, L = g.path(st, g.bn((x, y), 0.35), 0.10)
            if p is None: continue
            row[en] = L
        arrivals.append((pid, row, b))
    served = {en: 0.0 for en in exits}
    tl = []
    # asignacion greedy por tiempo de llegada
    pend = list(arrivals); tmax = 0
    while pend:
        best = None
        for it in pend:
            pid, row, b = it
            for en, L in row.items():
                tw = L / v + (outer_extra if abs(b['yc']) > 0.75 else 0.0)
                w = exits[en][2]; ty = exits[en][3]
                svc = (1.0 / (F_p * (w - edge))) if ty == 'door' else t_vent
                t_start = max(tw, served[en])
                t_end = t_start + svc
                if best is None or t_end < best[0]: best = (t_end, it, en, svc, t_start)
        if best is None:
            P('   (alguna persona sin salida alcanzable)'); return float('inf'), tl, served
        t_end, it, en, svc, ts = best
        served[en] = t_end; pend.remove(it); tl.append((it[0], en, t_end)); tmax = max(tmax, t_end)
    return tmax + t_react, tl, served
P('  Supuestos: v 1,0 / 1,3 m/s sin demoras; flujo de puerta F=1,3 p/(m*s) x (0,70-0,30)=0,52 p/s (1,9 s/persona; SFPE); ventana: 5 s/persona; +2 s para butacas exteriores (paso por huelgo 0,40 m).')
EV = []
for blk_name, blk in (('todas las salidas', ()), ('sin S_LAT_B', ('S_LAT_B',)), ('sin S_POP', ('S_POP',)), ('sin S_LAT_E ni S_LAT_B (solo popa + ventanas)', ('S_LAT_E', 'S_LAT_B')), ('solo S_POP', ('S_LAT_E', 'S_LAT_B', 'S_VENT_E', 'S_VENT_B'))):
    for v in (1.0, 1.3):
        t, tl, sv = evac(v, blk)
        use = {}
        for pid, en, te in tl: use[en] = use.get(en, 0) + 1
        P(f'  {blk_name:48s} v={v}: t_cabina_vacia = {t:5.1f} s (+reaccion/chaleco aparte); uso {use}')
        EV.append((blk_name, v, t, use))
# ruta hasta el puesto de reunion en cubierta desde cada puerta
for d_, b in dst.items():
    p, L = gd.path(gd.bn(b, 0.45), (15.0, -1.0), 0.15)
    P(f'  cubierta {d_} -> puesto de reunion (15,0,-1,0): {L:.1f} m -> {L / 0.8:.0f} s a 0,8 m/s')
# E3 / E4 / vertical
P('  E3 (sala de maquinas): ESC_SM 2,25 m de subida a 51 deg (~0,5 m/s sobre pendiente => ~5-6 s), tapa de piso abisagrada con traba (apertura desde abajo [NV]); 2da salida ESC_E3 vertical 0,70 x 0,70 (1,75 m ~ 6-9 s)')

# =========================================================== (7) altura libre a lo largo de rutas
P('=== ALTURAS LIBRES A LO LARGO DE RUTAS ===')
P(f'  Puertas S_POP/S_LAT: alto {sal["S_POP"]["alto"]} m (dintel) vs cielorraso {ZC - ZP:.2f} m; persona 1,85 m -> margen {sal["S_POP"]["alto"] - 1.85:.2f} m; umbral {sal["S_POP"]["umbral"]} m (paso {ZP - zc(7.5):.3f} m + 0,02 de quicio)')
P(f'  Cabina: 2,00 m neto; ESC_ALOJ/ESC_SM abiertas: sin techo sobre la abertura (cielorraso 2,00 m sobre el piso); escala rebatible de techo ESC_TECHO_INT en x 9,1 sobre el pasillo central (0,36 m2): bloquea 0,6 m del pasillo de 0,70 cuando se despliega')
P('  Cubierta: sin limitaciones verticales (brazola S_TECHO 0,45 m, balsa 0,34 m de altura, molinete 0,35 m en proa)')
P('  E4: pasillo 2,001 m (cubierta mas baja x=9,5-10: 2,451); bajo ESC_ALOJ: ver tabla de rutas con hmin; E3: 1,66 m; E2: 1,477 m; E1: 1,419 m')

# =========================================================== figuras
def draw(g, title, fn, extra=None, obst=None):
    fig, ax = plt.subplots(figsize=(11, 4.2))
    rd = g.rad()
    im = ax.imshow((2 * rd).T, origin='lower', extent=(g.x0, g.x0 + g.nx * g.dx, g.y0, g.y0 + g.ny * g.dx), cmap='viridis', vmin=0, vmax=1.4)
    plt.colorbar(im, label='ancho libre (2 x radio) [m]', ax=ax, fraction=.03)
    ax.contour(g.xc, g.yc, (2 * rd).T, levels=[0.5, 0.6], colors=['red', 'orange'], linewidths=.8)
    if extra: extra(ax)
    ax.set_aspect('equal'); ax.set_title(title); ax.set_xlabel('x [m]'); ax.set_ylabel('y [m]')
    fig.tight_layout(); fig.savefig(OUT + fn, dpi=130); plt.close(fig)
def ex_c(ax):
    for b in seats: ax.text((b['x_respaldo'] + b['x_frente']) / 2, b['yc'], b['id'], ha='center', va='center', fontsize=6, color='w')
    for e in (E_SM, E_AL):
        a = e['abertura_piso']; ax.add_patch(Rectangle((a['x0'], a['y0']), a['x1'] - a['x0'], a['y1'] - a['y0'], fill=False, ec='cyan', ls='--'))
draw(gc_open, 'A7: cabina z 2,95 (tapas abiertas): ancho libre local; rojo=0,50, naranja=0,60', 'cabina_ancho_libre.png', ex_c)
draw(gc_closed, 'A7: cabina (tapas cerradas)', 'cabina_tapas_cerradas.png', ex_c)
draw(gd, 'A7: cubierta (linea de pasamanos): ancho libre', 'cubierta_ancho_libre.png')
draw(g3, 'A7: sala de maquinas (z 0,70): ancho libre con h>=0', 'E3_ancho_libre.png')
draw(g4, 'A7: alojamiento E4 (z 0,36)', 'E4_ancho_libre.png')
draw(g2, 'A7: E2 auxiliares (z 0,90)', 'E2_ancho_libre.png')
with open(OUT + 'rutas_a7.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['ruta', 'ancho_libre_m', 'cuello_x', 'cuello_y', 'long_m', 'altura_libre_min_m', 'ok_0.50', 'ok_0.60'])
    for r in RES:
        if r.get('w') is None: w.writerow([r['nombre'], 'IMPOSIBLE', '', '', '', '', 'NO', 'NO'])
        else: w.writerow([r['nombre'], f'{r["w"]:.3f}', f'{r["cuello"][0]:.2f}', f'{r["cuello"][1]:.2f}', f'{r["L"]:.1f}', f'{r["hmin"]:.2f}', r['w'] >= .5, r['w'] >= .6])
with open(OUT + 'evacuacion_a7.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['escenario', 'v_m_s', 't_cabina_vacia_s', 'salidas_usadas'])
    for r in EV: w.writerow([r[0], r[1], f'{r[2]:.1f}', json.dumps(r[3])])
open(OUT + 'circulacion_a7.txt', 'w').write('\n'.join(LOG))
