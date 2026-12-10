# -*- coding: utf-8 -*-
"""C5 ronda 2 (A4), parte 2: verificacion geometrica INDEPENDIENTE de las reubicaciones de A3 (A3-232/234/235/236/237) y de la propuesta de escape/bucle.
Lee el arreglo de A3 (salida_c04/arreglo_general.json y casco.py) en SOLO LECTURA; las cajas de C5 se toman de `sistemas_c5` del mismo json (posiciones propuestas por A3).
La rejilla de circulacion es propia de A4 (no usa c06 de A3): obstaculo = caja con z0 < 1,75 y z1 > piso (cuerpo de una persona), erosion de 0,30 m = paso libre 0,60 m.
Sin regresiones (R2 n/a). Ejecutar con PYTHONDONTWRITEBYTECODE=1 para no escribir en agente3."""
import sys, os, json, math
sys.dont_write_bytecode = True
import numpy as np
from scipy import ndimage
from c5_comun import Out
H3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'agente3'); sys.path.insert(0, H3)
import casco as C
CAS = C.Casco()
A = json.load(open(os.path.join(H3, 'salida_c04', 'arreglo_general.json'), encoding='utf-8'))
o = Out('c5_r2_02_geometria.txt')
o('== C5 ronda 2 (A4) parte 2: geometria (verificacion independiente de A3) ==')
zk = lambda x: float(CAS.zk(x)); zd = lambda x: float(CAS.zd(x))
def z_fondo(x, y):
    sk = CAS.seccion(x); k = float(sk[0][1]); h1, z1 = float(sk[1][0]), float(sk[1][1]); return k + (z1-k)*min(abs(y)/h1, 1.0)
def hy(x, z):
    (_, k), (h1, z1), (h2, z2), _ = CAS.seccion(x)
    if z <= k: return 0.0
    y = h1*(z-k)/(z1-k) if z <= z1 else (h1+(h2-h1)*(z-z1)/(z2-z1) if z <= z2 else h2)
    return float(y)
# ---------------- 1. cajon de mar
o('\n-- 1. Cajon de mar: hueco bajo el piso (z 0,70) --')
for y in (0.15, 0.30, 0.50):
    for x in (6.10, 6.35, 6.60):
        o(f'  x {x:.2f} |y| {y:.2f}: fondo del casco z {z_fondo(x, y):.3f} -> hueco {0.70 - z_fondo(x, y):.3f} m')
hh = 0.70 - z_fondo(6.35, 0.50)
o(f'  A4-228 decia >= 0,49 m (valia hasta |y| ~0,3); en |y| 0,50 el hueco es {hh:.2f} m: A3 TIENE RAZON (0,43).')
o(f'  Consecuencia no vista por A3: cajon (0,31 m, z 0,27-0,58) + valvula de fondo DN100 con husillo vertical (cuerpo ~0,22 m con brida) = 0,53 m > hueco {hh:.2f} m: la valvula NO entra encima del cajon. Solucion A4: valvula en linea con eje HORIZONTAL en la cara de proa del cajon (z centro 0,42; OD 0,22 -> 0,31-0,53 < 0,70), husillo vertical prolongado al piso (HSC 10.3.9). A3 debe redibujar VF_E/VF_B (caja x 6,60-6,82, z 0,31-0,53); la masa no cambia. El colador Y (STR) queda aguas abajo, sobre el piso.')
# ---------------- 2. rejilla de circulacion
S = A['sistemas_c5']['componentes']
B = {k: tuple(v['caja']) for k, v in S.items()}
EQ = {e['id']: (e['x0'], e['x1'], e['y0'], e['y1'], e['z0'], e['z1']) for e in A['equipos']}
TQ = {}
for t in A['tanques']:
    s = t['signo_banda']; TQ[t['id']] = (t['x0'], t['x1'], min(s*t['y_interior'], s*t['y_exterior_max']), max(s*t['y_interior'], s*t['y_exterior_max']), t['z0'], t['z1'])
MOT = {m['id']: (m['x0'], m['x1'], m['y0'], m['y1'], m['z0'], m['z1']) for m in A['sala_maquinas']['motores']}
ESC = {e['id']: e['abertura'] for e in A['escaleras'] if e.get('abertura')}
def rejilla(x0, x1, ymax, piso, obs, h=0.0125, zmax_cuerpo=1.75):
    xs = np.arange(x0, x1+1e-9, h); ys = np.arange(-ymax, ymax+1e-9, h); G = np.zeros((len(ys), len(xs)), bool)
    for X in range(len(xs)):
        for Y in range(len(ys)):
            x, y = xs[X], ys[Y]
            if abs(y) > hy(x, piso+0.9) - 0.03: G[Y, X] = True       # casco a z = piso + 0,9 (altura de cintura)
    for nm, b in obs.items():
        if b[4] < piso + zmax_cuerpo and b[5] > piso + 0.05:
            ix0, ix1 = int((b[0]-x0)/h), int(math.ceil((b[1]-x0)/h)); iy0, iy1 = int((b[2]+ymax)/h), int(math.ceil((b[3]+ymax)/h))
            G[max(iy0, 0):max(iy1, 0), max(ix0, 0):max(ix1, 0)] = True
    return xs, ys, G
def ancho_paso(xs, ys, G, starts, box, h=0.0125, alcance=0.45):
    """Mayor ancho libre (m) de un camino desde cualquier celda a <= 0,30 m de las aberturas `starts` (lista de cajas x0,x1,y0,y1) hasta quedar a <= `alcance` del equipo `box` (x0,x1,y0,y1).
    Se erosiona el espacio libre con discos crecientes (distancia al obstaculo >= w/2) y se prueba la conectividad."""
    libre = ~G; dist = ndimage.distance_transform_edt(libre)*h
    X, Y = np.meshgrid(xs, ys)
    def cerca(b, r): return (X >= b[0]-r) & (X <= b[1]+r) & (Y >= b[2]-r) & (Y <= b[3]+r)
    S = np.zeros_like(libre)
    for b_ in starts: S |= cerca(b_, 0.30)
    T = cerca(box, alcance)
    best = 0.0
    for w in np.arange(0.20, 1.60, 0.0125):
        m = dist >= w/2
        lab, n = ndimage.label(m)
        ls = set(np.unique(lab[S & m])) - {0}; lt = set(np.unique(lab[T & m])) - {0}
        if ls & lt: best = w
        else: break
    return best
# ---- E2 (x 2,0-5,5, piso z 0,90) con los obstaculos del arreglo + C5 de A3
obsE2 = {}
for k, b in {**EQ, **TQ}.items():
    if b[1] > 2.0 and b[0] < 5.5 and k not in ('CO2',): obsE2[k] = b
for k, b in B.items():
    if b[1] > 2.0 and b[0] < 5.5: obsE2[k] = b
xs, ys, G = rejilla(2.0, 5.5, 2.45, 0.9, obsE2)
items = {'ESC_AUX (otra escala)': ESC['ESC_AUX'], 'BA4 (bomba de membrana)': dict(x0=B['BA4'][0], x1=B['BA4'][1], y0=B['BA4'][2], y1=B['BA4'][3]), 'SEP (separador 15 ppm)': dict(x0=B['SEP'][0], x1=B['SEP'][1], y0=B['SEP'][2], y1=B['SEP'][3]),
         'BL (bomba de aceite)': dict(x0=B['BL'][0], x1=B['BL'][1], y0=B['BL'][2], y1=B['BL'][3]), 'MAN_L (manifold de aceite)': dict(x0=B['MAN_L'][0], x1=B['MAN_L'][1], y0=B['MAN_L'][2], y1=B['MAN_L'][3]),
         'boca de hombre TF_B (x 3,6-4,0; y -1,87..-1,4)': dict(x0=3.6, x1=4.0, y0=-1.87, y1=-1.4), 'boca de hombre TF_E': dict(x0=3.6, x1=4.0, y0=1.4, y1=1.87),
         'PF_B (prefiltro babor)': dict(x0=B['PF_B'][0], x1=B['PF_B'][1], y0=B['PF_B'][2], y1=B['PF_B'][3]), 'PF_E (prefiltro estribor)': dict(x0=B['PF_E'][0], x1=B['PF_E'][1], y0=B['PF_E'][2], y1=B['PF_E'][3]),
         'BT (trasiego combustible)': dict(x0=B['BT'][0], x1=B['BT'][1], y0=B['BT'][2], y1=B['BT'][3]), 'TAB (tablero)': dict(x0=EQ['TAB'][0], x1=EQ['TAB'][1], y0=EQ['TAB'][2], y1=EQ['TAB'][3]),
         'BAT_E (baterias)': dict(x0=EQ['BAT_E'][0], x1=EQ['BAT_E'][1], y0=EQ['BAT_E'][2], y1=EQ['BAT_E'][3]), 'BAT_B': dict(x0=EQ['BAT_B'][0], x1=EQ['BAT_B'][1], y0=EQ['BAT_B'][2], y1=EQ['BAT_B'][3])}
o('\n-- 2. E2: ancho libre de paso desde ESC_AUX2 / ESC_AUX hasta quedar a 0,45 m de cada equipo (rejilla 12,5 mm; obstaculos = arreglo + C5 de A3) --')
o('  Criterio: >= 0,60 m (mismo del mapa c06 de A3). Metodo propio de A4 (distancia al obstaculo >= w/2 y conectividad).')
bx = lambda d: (d['x0'], d['x1'], d['y0'], d['y1'])
st = [bx(ESC['ESC_AUX2']), bx(ESC['ESC_AUX'])]
for nm, d in items.items():
    st_ = st if 'otra escala' not in nm else [bx(ESC['ESC_AUX2'])]
    w = ancho_paso(xs, ys, G, st_, bx(d))
    o(f'  -> {nm:50s}: ancho libre {w:.2f} m {"OK" if w >= 0.595 else "< 0,60 !"}')
# variante A4 (contrapropuesta): bomba de aceite y manifold corridos a x 3,00-3,35 (manifold hacia el centro y -0,78..-0,50)
obsV = {k: v for k, v in obsE2.items() if k not in ('BL', 'MAN_L')}
obsV['BL'] = (3.00, 3.35, -1.15, -0.78, 0.95, 1.30); obsV['MAN_L'] = (3.00, 3.35, -0.78, -0.50, 0.95, 1.30)
xv, yv, Gv = rejilla(2.0, 5.5, 2.45, 0.9, obsV)
o('  Contrapropuesta A4 (BL x 3,00-3,35, y -1,15..-0,78; MAN_L x 3,00-3,35, y -0,78..-0,50; el resto igual):')
for nm in ('SEP (separador 15 ppm)', 'boca de hombre TF_B (x 3,6-4,0; y -1,87..-1,4)', 'BA4 (bomba de membrana)', 'BL (bomba de aceite)', 'MAN_L (manifold de aceite)'):
    d = dict(items[nm]) if nm in items else None
    if nm.startswith('BL'): d = dict(x0=3.0, x1=3.35, y0=-1.15, y1=-0.78)
    if nm.startswith('MAN_L'): d = dict(x0=3.0, x1=3.35, y0=-0.78, y1=-0.50)
    w = ancho_paso(xv, yv, Gv, st, bx(d)); o(f'    -> {nm:50s}: {w:.2f} m {"OK" if w >= 0.595 else "< 0,60 !"}')
# A4-229: posicion original de la bomba/manifold de aceite (x 4,8, z 1,0)
BL_A4 = (4.55, 5.15, -0.50, 0.10, 1.0, 1.35)
o(f'  Posicion A4-229 original (x 4,8 centrada): cae sobre ESC_AUX (x 4,8-5,5, y +-0,35) y BAT (x 4,2-5,2): interseccion con ESC_AUX en y y x -> {max(0, min(BL_A4[1], 5.5)-max(BL_A4[0], 4.8)):.2f} m en x : A3 TIENE RAZON, la ubicacion de A4 no era viable.')
# ---- E3: colador y paso hacia el reductor
obsE3 = {}
for k, b in {**MOT}.items(): obsE3[k] = b
for k in ('SC_E', 'SC_B', 'VF_E', 'VF_B', 'STR_E', 'STR_B'): obsE3[k] = B[k]
obsE3['COL_ESC_E3'] = (5.55, 6.25, -0.35, 0.35, 0.7, 2.6)
xs3, ys3, G3 = rejilla(5.5, 7.5, 1.7, 0.7, obsE3)
o('\n-- 3. E3: pasillo del colador (desde ESC_E3 hasta quedar a 0,45 m de la brida del reductor y del pasillo central) --')
b_esc = (5.55, 6.25, -0.35, 0.35)
for nm, bxx in (('brida del reductor E (x 6,5; y 0,55..1,65)', (6.2, 6.5, 0.9, 1.3)), ('brida del reductor B', (6.2, 6.5, -1.3, -0.9)), ('pasillo central a proa (x 7,4; y +-0,3)', (7.3, 7.5, -0.3, 0.3))):
    w = ancho_paso(xs3, ys3, G3, [b_esc], bxx)
    o(f'  ESC_E3 -> {nm:44s}: ancho libre {w:.2f} m {"OK" if w >= 0.595 else "< 0,60 !"}')
# variante: colador en la posicion de A4-228 (x 6,28-6,50, |y| 0,40-0,62)
obsA4 = dict(obsE3)
for s_, n in ((1, 'E'), (-1, 'B')): obsA4['STR_'+n] = (6.28, 6.50, min(s_*0.40, s_*0.62), max(s_*0.40, s_*0.62), 0.72, 0.95)
xa, ya, Ga = rejilla(5.5, 7.5, 1.7, 0.7, obsA4)
w = ancho_paso(xa, ya, Ga, [b_esc], (6.2, 6.5, 0.9, 1.3)); o(f'  Variante A4-228 (colador x 6,28-6,50, |y| 0,40-0,62): ESC_E3 -> brida del reductor E: {w:.2f} m')
# ---- E1: BA3 + banco
obsE1 = {k: v for k, v in EQ.items() if k.startswith('SERVO')}
for k in ('BA3', 'BAT3'): obsE1[k] = B[k]
xs1, ys1, G1 = rejilla(0.2, 2.0, 1.75, 1.0, obsE1)
o('\n-- 4. E1: acceso a BA3, banco y servos desde ESC_POP (x 0,9-1,5, y +-0,3) con BA3 + banco de A3 (x 1,45-1,95, y 0,34-0,80) --')
b_pop = (0.9, 1.5, -0.3, 0.3)
for nm, bxx in (('servo E (x 0,3-1,3; y 0,85-1,65)', (0.3, 1.3, 0.85, 1.65)), ('servo B', (0.3, 1.3, -1.65, -0.85)), ('BA3 (x 1,45-1,95; y 0,34-0,80)', (1.45, 1.95, 0.34, 0.80)), ('BH1 / paso a E2 (x 2,0; y 0)', (1.95, 2.0, -0.2, 0.2))):
    w = ancho_paso(xs1, ys1, G1, [b_pop], bxx)
    o(f'  ESC_POP -> {nm:40s}: ancho libre {w:.2f} m {"OK" if w >= 0.595 else "< 0,60 !"}')
o('  Banco 99 kg en estante z 1,42-1,75 sobre BA3: fijacion estructural a varenga/cubierta, caja ventilada y con tapa (gases de recarga; Ord. 4-17 4.9) [nota para A3; masa del estante en los 15 kg de soporte].')
o.close()
