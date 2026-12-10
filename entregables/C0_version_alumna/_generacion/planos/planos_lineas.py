"""Plano de líneas C0 (A2 apaisado, 1:50). Fuentes: calculos/agente3/casco.py + casco_params.json,
salida_c03/offsets_semimangas.csv, salida_c04/valores_finales_C0.md."""
import os, csv, math
import numpy as np
from planos_comun import *

OUT = '/home/claude/Final_Project/entregables/C0_version_alumna/planos/C0_plano_lineas'
W, H = 594, 420
c = Casco(); P = c.p
Lw, T = P.Lw, P.T
XT, XA = c.x_top, c.x_aft
doc, msp = nuevo_doc()
marco(msp, W, H)

ZLEV = [0.5, 1.0, 1.5, 2.0, 2.5]
YBUT = [0.5, 1.0, 1.5, 2.0, 2.5]

def z_en_y(x, y):
    """z (a lo largo de la sección recta de tres puntos) donde la semimanga vale y; None si no hay."""
    pts = c.seccion(x)[:3]
    for i in range(2):
        (y0, z0), (y1, z1) = pts[i], pts[i + 1]
        if min(y0, y1) - 1e-9 <= y <= max(y0, y1) + 1e-9 and abs(y1 - y0) > 1e-9:
            return z0 + (z1 - z0) * (y - y0) / (y1 - y0)
    return None

def extension_agua(z):
    xs = np.arange(max(XA, -0.2), XT, 0.01)
    ok = (c.zk(xs) <= z) & (xs >= c.x_transom(z)) & (z <= c.zd(xs)) & (c.hc(xs) > 0.003)
    if not ok.any(): return None
    return xs[ok].min(), xs[ok].max()

# ---------------------------------------------------------------- PERFIL
pv = V(msp, 35, 305)
paper(msp, 180, 398, 'PERFIL (plano de crujía) - buttocks y líneas de agua', 4, 'TEXTO')
xs = np.arange(0, XT + 0.005, 0.05)
pv.poly([(x, float(c.zk(x))) for x in xs], 'CASCO', lw=70)                    # quilla + roda
xs2 = np.arange(0, XT + 0.005, 0.05)
pv.poly([(x, float(c.zd(x))) for x in xs2], 'CASCO', lw=50)                    # trancanil
pv.poly([(x, float(c.zd(x) + c.comb(x))) for x in xs2], 'CASCO', lt='DASHED', lw=18)  # cubierta en crujía
pv.line(XA, float(c.zd(0)), c.x_transom(float(c.zk(0))), float(c.zk(0)), 'CASCO', lw=70)   # espejo
pv.line(0, 0, 0, 0, 'CASCO')
VT = tunel_v14()
x_fin_t = dibuja_tunel_perfil(pv, VT); pv.text(1.0, 1.35, 'TÚNEL (vacío local, y = ±1,10)', 1.5, 'TEXTO', 'L')
# línea base
pv.line(-1.2, 0, 22.2, 0, 'EJES'); pv.text(22.3, -0.05, 'LÍNEA BASE (z = 0)', 1.8, 'TEXTO', 'L')
# líneas de agua en perfil
for z in ZLEV + [T]:
    e = extension_agua(z)
    if not e: continue
    dw = abs(z - T) < 1e-9
    pv.line(e[0], z, e[1], z, 'LINEAS_AGUA' if not dw else 'COTAS', lt='DASHDOT' if dw else None, lw=35 if dw else 18)
    pv.text(-0.2, z - 0.05 + (0.1 if z == 1.0 else 0) - (0.1 if dw else 0), ('DWL 0,98' if dw else 'LA %.1f' % z), 1.7, 'TEXTO', 'R')
# buttocks
for y in YBUT:
    xx = np.arange(0, XT, 0.05); pts = []
    for x in xx:
        z = z_en_y(x, y)
        if z is not None and z <= c.zd(x) + 1e-6 and c.hc(x) > 0.02: pts.append((x, float(z)))
    if len(pts) > 2:
        pv.poly(pts, 'BUTTOCKS', lw=18)
        pv.text(pts[-1][0] + 0.1, pts[-1][1] - 0.03, 'B %.1f' % y, 1.6, 'TEXTO', 'L')
# línea de pantoque en perfil
pts = [(x, float(c.zc(x))) for x in np.arange(0, XT, 0.05) if c.hc(x) > 0.02]
pv.poly(pts, 'CASCO', lt='DASHED', lw=35)
pv.text(pts[len(pts)//2][0] + 1.3, pts[len(pts)//2][1] + 0.1, 'LÍNEA DE PANTOQUE', 1.7, 'TEXTO', 'L')
pv.text(5.5, float(c.zd(5.5)) + 0.12, 'TRANCANIL / CUBIERTA', 1.7, 'TEXTO', 'L')
# cuadernas
for k in range(0, 21):
    x = float(k)
    if x > XT: break
    pv.line(x, 0, x, float(c.zd(x)), 'CUADERNAS')
    pv.text(x, float(c.zd(x)) + 0.35 if x < 20.5 else 3.7, '#%d' % (2 * k), 1.6, 'TEXTO', 'C')
for k in range(0, 42):
    pv.line(k * 0.5, 0, k * 0.5, -0.12 if k % 2 else -0.2, 'COTAS')
# perpendiculares
for xp, nm in [(0.0, 'Ppp  (#0)'), (Lw, 'Ppr  (#39)')]:
    pv.line(xp, -0.4, xp, 4.0, 'EJES', lw=25)
    pv.text(xp, 4.1, nm, 2.2, 'TEXTO', 'C')
# cotas
cota_h(pv, 0, Lw, 0, 'Lw = Lpp = 19 500', -0.7)
cota_h(pv, XA, XT, 0, 'LOA = 21 000', -1.3)
cota_v(pv, 0, T, 21.5, 'T = 980', 0.5)
cota_v(pv, 0, 2.45, 23.0, 'D = 2 450', 0.0) if False else None
paper(msp, 20, 100, 'Cuadernas cada 0,50 m (#n en x = 0,5·n m desde Ppp); se trazan y rotulan las de x entero (#0, #2, #4...).', 2.0, 'TEXTO')

# ---------------------------------------------------------------- SEMI-PLANTA (estribor)
hv = V(msp, 35, 205)
paper(msp, 150, 270, 'SEMI-PLANTA DE LÍNEAS DE AGUA (estribor)', 4, 'TEXTO')
hv.line(-1.2, 0, 22.2, 0, 'EJES'); hv.text(22.3, -0.05, 'CRUJÍA', 1.8, 'TEXTO', 'L')
xsw = np.arange(XA, XT + 0.005, 0.05)
hv.poly([(x, float(c.hd(x))) for x in xs2], 'CASCO', lw=60)  # trancanil
hv.text(2.5, 3.08, 'TRANCANIL', 1.7, 'TEXTO', 'L')
dibuja_tunel_planta(hv, VT, (1,)); hv.text(0.6, 0.45, 'TÚNEL', 1.4, 'TEXTO', 'L')
hv.line(XA, float(c.hd(0)), XA, 0, 'CASCO', lw=60)            # espejo en cubierta
hv.poly([(x, float(c.hc(x))) for x in xs2 if c.hc(x) > 0.003], 'CASCO', lt='DASHED', lw=35)
hv.text(15.3, 1.5, 'LÍNEA DE PANTOQUE', 1.7, 'TEXTO', 'L')
for z in ZLEV + [T]:
    e = extension_agua(z)
    if not e: continue
    dw = abs(z - T) < 1e-9
    xx = np.arange(e[0], e[1] + 1e-9, 0.05)
    yy = c.semimanga(xx, z)
    pts = [(float(a), float(b)) for a, b in zip(xx, yy) if not np.isnan(b)]
    if len(pts) < 3: continue
    hv.poly(pts, 'LINEAS_AGUA' if not dw else 'COTAS', lt='DASHDOT' if dw else None, lw=35 if dw else 18)
    hv.text(pts[-1][0] + 0.12 if dw is False else pts[-1][0] + 0.12, pts[-1][1] + (-0.50 if dw else {1.0: -0.28, 1.5: -0.08, 2.0: 0.14, 2.5: 0.38}.get(z, 0.0)), 'DWL' if dw else 'LA %.1f' % z, 1.5, 'TEXTO', 'L')
for y in YBUT:
    hv.line(-0.6, y, 21.0, y, 'BUTTOCKS', lw=9, lt='DASHED')
    hv.text(21.1, y - 0.05, 'B %.1f' % y, 1.5, 'TEXTO', 'L')
for k in range(0, 21):
    x = float(k)
    hv.line(x, 0, x, float(c.hd(x)) if x <= XT else 0, 'CUADERNAS')
    hv.text(x, -0.35, '#%d' % (2 * k), 1.6, 'TEXTO', 'C')
for xp, nm in [(0.0, 'Ppp'), (Lw, 'Ppr')]:
    hv.line(xp, -0.5, xp, 3.3, 'EJES', lw=25)
    hv.text(xp, 3.4, nm, 2.2, 'TEXTO', 'C')

# ---------------------------------------------------------------- PLANO DE CUADERNAS
bv = V(msp, 523, 305)
paper(msp, 463, 398, 'PLANO DE CUADERNAS', 4, 'TEXTO')
paper(msp, 463, 393, 'Popa a la izquierda - proa a la derecha', 2.2, 'TEXTO')
bv.line(0, -0.2, 0, 3.8, 'EJES')
bv.line(-3.2, 0, 3.2, 0, 'EJES'); bv.text(3.25, -0.05, 'LB', 1.8, 'TEXTO', 'L')
for z in ZLEV + [T]:
    dw = abs(z - T) < 1e-9
    bv.line(-3.15, z, 3.15, z, 'LINEAS_AGUA' if not dw else 'COTAS', lt='DASHDOT' if dw else 'DASHED', lw=25 if dw else 9)
    bv.text(3.2 + (0.45 if dw else 0), z - 0.05, 'DWL' if dw else '%.1f' % z, 1.5, 'TEXTO', 'L')
for y in YBUT:
    for sg in (-1, 1): bv.line(sg * y, 0, sg * y, 3.6, 'BUTTOCKS', lw=9, lt='DASHED')
    bv.text(y, 3.7, 'B%.1f' % y, 1.4, 'TEXTO', 'C')
for x in list(range(0, 21)):
    sec = c.seccion(float(x)); sg = -1 if x < 10 else 1
    pts = [(sg * sec[0][0], sec[0][1]), (sg * sec[1][0], sec[1][1]), (sg * sec[2][0], sec[2][1]), (0, sec[3][1])]
    bv.poly(pts, 'CASCO' if x % 2 == 0 else 'CUADERNAS', lw=25 if x % 2 == 0 else 13)
    if x <= 6:
        q = VT.CT.vacio_poly(float(x), sg)
        if len(q) > 2: bv.poly([(float(a), float(b)) for a, b in q], 'TUNEL', close=True, lw=25)
    if x % 4 == 0:
        bv.text(sg * (sec[2][0] + 0.05), sec[2][1] + 0.05 + 0.2 * ((x // 4) % 2) + (0.22 if x >= 36 else 0), '#%d' % (2 * x), 1.5, 'TEXTO', 'C')
bv.text(-1.6, 4.0, 'ESTACIONES #0 a #18 (popa)', 1.8, 'TEXTO', 'C')
bv.text(1.6, 4.0, '#20 a #40 (proa)', 1.8, 'TEXTO', 'C')
cota_h(bv, -3.0, 3.0, 0, 'B = 6 000', -0.55)

# ---------------------------------------------------------------- TABLA DE OFFSETS
rows = []
with open('/home/claude/Final_Project/calculos/agente3/salida_c03/offsets_semimangas.csv', encoding='utf-8') as f:
    lines = [l for l in f if not l.startswith('"#') and not l.startswith('#')]
rd = list(csv.DictReader(lines))
sel = [r for r in rd if int(r['cuaderna']) % 4 == 0] 
cols = [('Cuad.', 'cuaderna', 0), ('x [m]', 'x_m', 2), ('z quilla', 'z_quilla', 3),
        ('y@z0,5', 'y@z=0.50', 3), ('y@z1,0', 'y@z=1.00', 3), ('y@z1,5', 'y@z=1.50', 3), ('y@z2,0', 'y@z=2.00', 3), ('y@z2,5', 'y@z=2.50', 3),
        ('y pantq.', 'y_pantoque', 3), ('z pantq.', 'z_pantoque', 3), ('y tranc.', 'y_trancanil', 3), ('z tranc.', 'z_trancanil', 3)]
tx, ty = 20, 190
cw = 17.5
paper(msp, tx, ty + 3, 'TABLA DE OFFSETS (semimangas a estribor, m; cuadernas cada 4 = 2,0 m; y: semimanga, z: altura sobre LB)', 3, 'TEXTO')
paper_rect(msp, tx, ty - 6 * len(sel) - 8, tx + cw * len(cols), ty, 'TABLA', 25)
for i, (nm, key, nd) in enumerate(cols):
    paper(msp, tx + cw * i + cw / 2, ty - 5, nm, 2.3, 'TEXTO', 'C')
    if i: paper_line(msp, tx + cw * i, ty - 6 * len(sel) - 8, tx + cw * i, ty, 'TABLA', 13)
paper_line(msp, tx, ty - 7, tx + cw * len(cols), ty - 7, 'TABLA', 18)
for j, r in enumerate(sel):
    yy = ty - 12 - 6 * j
    for i, (nm, key, nd) in enumerate(cols):
        try:
            val = float(r[key]); s = ('%.' + str(nd) + 'f') % val
        except Exception:
            s = '-'
        if key == 'cuaderna': s = '#' + r['cuaderna']
        paper(msp, tx + cw * i + cw / 2, yy, s.replace('.', ','), 2.3, 'TEXTO', 'C')
paper(msp, tx, ty - 6 * len(sel) - 13, "'-' : la sección no corta esa altura (bajo la quilla o sobre la cubierta). Tabla completa: calculos/agente3/salida_c03/offsets_semimangas.csv", 2.0, 'TEXTO')

# ---------------------------------------------------------------- Datos hidrostáticos y notas
dx, dy = 245, 100
paper_rect(msp, dx, dy, dx + 196, dy + 54, 'TABLA', 25)
paper(msp, dx + 3, dy + 48, 'DATOS DE FORMA (referencia T = 0,980 m, mar 1,025, asiento 0: no es condición de carga)', 2.6, 'TEXTO')
datos = ['LOA 21,00 m   Lw = Lpp 19,50 m   B 6,00 m   D 2,45 m   T 0,98 m',
         'Casco sin túnel, T 0,980 m: 34,55 t (33,71 m3)  CB 0,335  CP 0,712  CM 0,471  CWP 0,726 (offsets del casco sin cambio en v14)',
         'Casco sin túnel: LCB 8,345 m (0,428 Lw)  LCF 7,846 m  KB 0,686  BMt 3,755  KMt 4,441 m (sin asiento)',
         'Condición de diseño (plena carga v14 con C4 v3.1): 34,40 t, T 0,976 m en Lw/2 (asiento 8,0 cm por popa; v14 antes de C4: 0,974 m, 9,9 cm)',
         'Con el vacío del túnel (0,429 m3), T 0,98 m: 34,11 t, LCB 8,435 m, KB 0,687, BMt 3,803, KMt 4,490 m; plena carga: KMt 4,622 m (con asiento, C4 v3.1)',
         'TPC 0,764 t/cm   MTC 0,882 t·m/cm   Awp 74,5 m2   S mojada 82,0 m2',
         'Deadrise 16 grados (espejo) / 20 (media nave); astilla de proa P1: 52 grados a 0,95 Lw y 62 en la roda; p_c 1,3',
         'Ppp x = 0;  Ppr x = 19,50 m;  origen y = 0 en crujía; y positivo a estribor']
for i, t in enumerate(datos):
    paper(msp, dx + 3, dy + 42 - 5.0 * i, t.replace('Z Ppp', 'Ppp'), 2.3, 'TEXTO')
paper(msp, dx, dy - 6, 'Fuente: calculos/agente3 (casco.py, casco_params.json, salida_c03, valores_finales_C0.md; A3-187...197, valores C0 FINAL v14).', 2.0, 'TEXTO')
paper(msp, dx, dy - 10, 'Casco de forma preliminar C0: a refinar con Maxsurf (C1). Todas las cotas de líneas en m.', 2.0, 'TEXTO')
paper(msp, dx, dy - 14, 'Casco de pantoques duros: 3 puntos por sección (quilla, pantoque, trancanil).', 2.0, 'TEXTO')
paper(msp, dx, dy - 18, 'Offsets cada 0,5 m: offsets_semimangas.csv / offsets_puntos.csv (entregables/C0/modelo/).', 2.0, 'TEXTO')
barra_escala(msp, dx, dy - 32)

# Leyenda de capas
for i, (n, (col, lw, lt)) in enumerate(list(CAPAS.items())[:12]):
    pass

rotulo(msp, W - 10, 10, 'Lancha de prácticos 21 m - Plano de líneas', 'Perfil, semi-planta y plano de cuadernas', 'C0-PL-01', hoja='Hoja 1/1')
paper(msp, 445, 146, 'Leyenda:', 2.4, 'TEXTO')
leg = [('CASCO', 'contorno / estaciones pares'), ('LINEAS_AGUA', 'líneas de agua z = 0,5…2,5'), ('BUTTOCKS', 'buttocks y = 0,5…2,5'),
       ('COTAS', 'flotación de diseño / cotas'), ('EJES', 'línea base, crujía, Ppp, Ppr')]
for i, (ly_, tx_) in enumerate(leg):
    col, lw, lt = CAPAS[ly_]
    yy = 140 - 4.6 * i
    paper_line(msp, 447, yy + 1, 460, yy + 1, ly_, lw=35)
    paper(msp, 462, yy, tx_, 2.0, 'TEXTO')
exportar(doc, OUT, W, H, recortes={'perfil_planta': (10, 197, 455, 410), 'cuadernas': (456, 268, 594, 412), 'offsets_datos': (10, 20, 440, 200)})
print('ok')
