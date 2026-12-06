#!/usr/bin/env python3
"""C2_02 Disposicion de linea de ejes y sala de maquinas con el motor/reductor reales (D16 MH + ZF 2050 A). A3 apaisado, 1:50.
Datos: arreglo C0 v13 (entregables/C0/modelo/arreglo/arreglo_general.json), A3-150/A3-164/A3-168, A4-129/A4-140, F49/F50/F53. Geometria de eje: esquema_geom.py."""
import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import esquema_geom as G
from planos_comun import Hoja
import numpy as np
RAIZ = G.RAIZ; OUT = os.path.join(RAIZ, 'entregables', 'C2', 'planos')
AG = json.load(open(os.path.join(RAIZ, 'entregables', 'C0', 'modelo', 'arreglo', 'arreglo_general.json')))
ESC = 50.0; e = ESC; h = Hoja(420, 297, ESC); h.marco()
OX = 25 * e; OZ = 205 * e; OY = 110 * e
XP = lambda x, z: (OX + 1000 * x, OZ + 1000 * z)      # perfil
XL = lambda x, y: (OX + 1000 * x, OY - 1000 * y)      # planta (estribor abajo)
XMAX = 10.6; cs = G.cs
ZF_L, ZF_B, ZF_H = 0.589, 0.640, 0.575; XB = 6.5; XM1 = XB + ZF_L; XM2 = 9.40; Z0 = 0.6988; Z1 = 2.1488

def tx(p, t, hh=2.2, layer='TEXTO', al='l', rot=0): h.T(p, t, hh, layer, al, rot)
def dim_h(x1, x2, z, t, view='P', off=0.0, y=None):
    f = XP if view == 'P' else XL
    a, b = f(x1, z), f(x2, z)
    h.L(a, b, 'COTAS'); 
    for q, s in ((a, 1), (b, -1)): h.L(q, (q[0] + s * 70, q[1] + 25), 'COTAS'); h.L(q, (q[0] + s * 70, q[1] - 25), 'COTAS')
    tx(((a[0] + b[0]) / 2, a[1] + 40), t, 2.0, 'COTAS', 'bc')
def ext(x, z0, z1, view='P'):
    f = XP if view == 'P' else XL
    h.L(f(x, z0), f(x, z1), 'COTAS', linetype='DASHED')

# ============================ PERFIL
tx((25 * e, 278 * e), 'PERFIL LONGITUDINAL - sala de máquinas y línea de ejes (estribor)', 4.2)
X = np.arange(0, XMAX + 0.01, 0.1)
h.PL([XP(x, float(cs.zk(x))) for x in X], 'CASCO'); h.PL([XP(x, float(cs.zd(x))) for x in X], 'CASCO')
h.PL([XP(x, G.zh(x, G.H[1])) for x in X], 'CASCO', linetype='DASHED')
xt = lambda z: (0.98 - z) * math.tan(math.radians(4)); h.L(XP(xt(0.34), 0.34), XP(xt(2.55), 2.55), 'CASCO')
h.PL([XP(x, G.zw('C1', x)) for x in X], 'FLOTACION', linetype='DASHED')
h.L(XP(-0.3, 0), XP(XMAX, 0), 'NIVELES'); tx(XP(XMAX - 0.1, 0.07), 'LB z = 0', 2.0, 'TEXTO', 'r')
for nm, x in (('BH0 espejo', 0.0), ('BH1', 2.0), ('BH2', 5.5), ('BH3', 10.0)):
    h.L(XP(x, float(cs.zk(x)) if x else 0.34), XP(x, float(cs.zd(x))), 'MAMPAROS'); tx(XP(x, float(cs.zd(x)) + 0.30), nm + ' x %.1f' % x, 2.0, 'MAMPAROS', 'c')
for nm, x0, x1, zp in (('E1 servo/timones', 0, 2.0, 1.0), ('E2 auxiliares y tanques', 2.0, 5.5, 0.9), ('E3 SALA DE MÁQUINAS', 5.5, 10.0, 0.7), ('E4 aloj.', 10.0, XMAX, 0.36)):
    h.L(XP(x0 + 0.05, zp), XP(x1 - 0.05, zp), 'NIVELES', lineweight=35); tx(XP((x0 + x1) / 2, 3.20), nm, 2.0, 'TEXTO', 'c')
    tx(XP(x1 - 0.1 if nm[:2] != 'E3' else x0 + 0.1, zp + 0.06), 'piso +%.2f' % zp, 1.8, 'NIVELES', 'r' if nm[:2] != 'E3' else 'l')
# hélice, eje, arbotante, timón (A3-158)
for it in G.pf.items:
    if it[0] == 'poly' and it[2] in ('HELICE', 'EJE', 'ARBOTANTE', 'TIMON'): h.PL([XP(*q) for q in it[1]], it[2], it[3])
    if it[0] == 'line' and it[3] == 'HELICE': h.L(XP(*it[1]), XP(*it[2]), 'HELICE')
for (xx, zz, zt_, nm_, ly) in ((0.35, 1.25, 0.85, 'timón', 'TIMON'), (1.30, 1.45, 0.62, 'hélice', 'HELICE'), (G.sp[0], 1.25, 0.78, 'arbotante', 'ARBOTANTE')):
    h.L(XP(xx, zz - 0.04), XP(xx, zt_), ly, linetype='DASHED'); tx(XP(xx, zz), nm_, 2.0, ly, 'c')
h.L(XP(XB, 0.40), XP(XB, 1.25), 'EJE', lineweight=50); tx(XP(XB - 0.08, 0.25), 'brida de salida (6,50; 0,869)', 2.0, 'EJE', 'r')
tx(XP(3.3, 0.68), 'eje d 105 mm → 85 mm tras el pasacasco (x 4,50)', 2.0, 'EJE', 'c', math.degrees(math.atan2(G.F[2] - G.H[2], G.F[0] - G.H[0])))
# reductor y motor
h.rect(*XP(XB, Z0), *XP(XM1, Z0 + ZF_H), 'REDUCTOR'); tx(XP((XB + XM1) / 2, Z0 - 0.10), 'ZF 2050 A', 2.0, 'REDUCTOR', 'c')
tx(XP((XB + XM1) / 2, Z0 - 0.22), '589 x 575, 350 kg', 1.7, 'REDUCTOR', 'c')
h.rect(*XP(XM1, Z0), *XP(XM2, Z1), 'MOTOR'); tx(XP(8.45, 2.00), 'VOLVO PENTA D16 MH, rating 2', 2.4, 'MOTOR', 'c')
tx(XP(8.45, 1.80), '551 kW @ 1 900 rpm; 1 624-1 750 kg (RC 1 945)', 2.0, 'MOTOR', 'c'); tx(XP(8.45, 1.60), 'envolvente disponible 2,31 x 1,45 m (L x alto)', 2.0, 'MOTOR', 'c')
tx(XP(8.45, 1.40), 'dimensiones de ficha no rotuladas en F53: [NV]', 1.8, 'MOTOR', 'c')
tan = math.tan(math.radians(2.15)); h.L(XP(XM1 - 0.15, 1.249 + 0.15 * tan * 0 + (XM1 - 0.15 - XM1) * -tan), XP(XM2, 1.249 - (XM2 - XM1) * tan), 'EJES_CL')
tx(XP(8.25, 0.98), 'eje del cigüeñal, 2,15° proa abajo [NV límite D16 MH]', 1.8, 'EJES_CL', 'c')
# cubierta, escotilla, cáncamos, persona
h.L(XP(5.3, 2.4606), XP(7.5, 2.4606), 'EQUIPOS', lineweight=70); tx(XP(6.4, 2.55), 'escotilla ESC_MOT 2,2 x 1,3 m', 1.9, 'EQUIPOS', 'c')
for xc in (6.1, 6.9):
    h.C(XP(xc, 2.36), 45, 'EQUIPOS'); h.L(XP(xc, 2.405), XP(xc, 2.46), 'EQUIPOS')
tx(XP(6.0, 1.55), 'cáncamos SWL ≥ 2,5 t', 1.9, 'EQUIPOS', 'c'); h.L(XP(6.1, 2.30), XP(6.15, 1.70), 'EQUIPOS', linetype='DASHED'); h.L(XP(6.9, 2.30), XP(6.5, 1.70), 'EQUIPOS', linetype='DASHED')
px = 9.72; h.C(XP(px, 2.35), 100, 'PERSONAS'); h.L(XP(px, 2.25), XP(px, 1.30), 'PERSONAS'); h.L(XP(px, 1.30), XP(px - 0.14, 0.70), 'PERSONAS'); h.L(XP(px, 1.30), XP(px + 0.14, 0.70), 'PERSONAS')
h.L(XP(px - 0.28, 1.85), XP(px + 0.28, 1.85), 'PERSONAS'); h.L(XP(px + 0.40, 0.70), XP(px + 0.40, 2.36), 'PERSONAS', linetype='DASHED'); tx(XP(px + 0.45, 1.5), 'h neta\n1,66', 1.7, 'PERSONAS', 'l')
tx(XP(px, 0.55), 'persona 1,75 m', 1.8, 'PERSONAS', 'c')
for z in (0.70,): h.L(XP(5.5, z), XP(10, z), 'NIVELES', lineweight=35)
# cotas perfil
zd1, zd2 = -0.30, -0.55
for x in (0.0, 1.30, 1.87, 4.50): ext(x, zd1, (G.zk(x) if hasattr(G, 'zk') else 0.3) - 0.02 if x else 0.3)
dim_h(0, 1.30, zd1, '1,30'); dim_h(1.30, 1.87, zd1, '0,57'); dim_h(1.87, 4.50, zd1, '2,63 (hasta pasacasco)')
for x in (5.5, 6.5, XM2, 10.0): ext(x, zd2, 0.2)
dim_h(5.5, 6.5, zd2, '1,00'); dim_h(6.5, XM2, zd2, '2,90 (conjunto máx.)'); dim_h(XM2, 10.0, zd2, '0,60')
tx(XP(0.0, -0.78), 'Cotas desde el espejo (x). Longitud del eje hélice-brida: 5,29 m; inclinación ε = 7,85°; ZF 10°: motor 2,15° proa abajo.', 2.0, 'COTAS', 'l')

# ============================ PLANTA
tx((25 * e, 183 * e), 'PLANTA - sala de máquinas y línea de ejes (babor arriba, estribor abajo)', 4.2)
dk = lambda x: float(cs.seccion(x)[2][0])
Xp = np.arange(0.0, 10.0 + 0.01, 0.1)
for s in (1, -1):
    h.PL([XL(x, s * dk(x)) for x in Xp], 'CASCO'); h.PL([XL(x, s * float(cs.hc(x))) for x in Xp], 'CASCO', linetype='DASHED')
h.L(XL(0, -dk(0)), XL(0, dk(0)), 'CASCO'); h.L(XL(-0.4, 0), XL(XMAX, 0), 'EJES_CL'); tx(XL(XMAX - 0.1, 0.1), 'crujía', 1.9, 'EJES_CL', 'r')
for nm, x in (('BH0', 0.0), ('BH1', 2.0), ('BH2', 5.5), ('BH3', 10.0)):
    h.L(XL(x, -dk(x)), XL(x, dk(x)), 'MAMPAROS'); tx(XL(x, -dk(x) - 0.22), nm, 2.0, 'MAMPAROS', 'c')
for s in (1, -1):
    sx = lambda x: s * (G.H[1] + (G.F[1] - G.H[1]) * (x - G.H[0]) / (G.F[0] - G.H[0])) if x <= XB else s * G.F[1]
    for (x0, x1, d) in ((G.H[0] - 0.2, 4.5, 0.105), (4.5, XB, 0.085)):
        for q in (1, -1): h.L(XL(x0, sx(x0) + q * s * d / 2), XL(x1, sx(x1) + q * s * d / 2), 'EJE')
    h.L(XL(1.30, s * G.H[1] - 0.45 * 0.99), XL(1.30, s * G.H[1] + 0.45 * 0.99), 'HELICE', lineweight=50)
    h.rect(*XL(1.77, sx(1.87) - 0.10), *XL(1.97, sx(1.87) + 0.10), 'ARBOTANTE')
    h.rect(*XL(0.25, s * 1.75 - 0.015), *XL(0.55, s * 1.75 + 0.015), 'TIMON')
    h.rect(*XL(XB, s * 1.10 - ZF_B / 2), *XL(XM1, s * 1.10 + ZF_B / 2), 'REDUCTOR')
    h.rect(*XL(XM1, s * 1.10 - 0.55), *XL(XM2, s * 1.10 + 0.55), 'MOTOR')
    h.rect(*XL(5.3, s * 0.45), *XL(7.5, s * 1.75), 'EQUIPOS', linetype='DASHED')
    h.L(XL(XM1 - 0.0, s * 1.10), XL(XM2, s * 1.10), 'EJES_CL')
    h.rect(*XL(0.3, s * 1.5), *XL(1.3, s * 2.3), 'EQUIPOS')
    h.rect(*XL(4.2, s * 0.45), *XL(5.2, s * 1.15), 'EQUIPOS')
tx(XL(0.8, 2.45), 'servo timón', 1.8, 'EQUIPOS', 'c'); tx(XL(4.7, -1.3), 'baterías', 1.8, 'EQUIPOS', 'c'); tx(XL(0.8, -2.45), 'servo timón', 1.8, 'EQUIPOS', 'c')
h.rect(*XL(2.64, 0.65), *XL(3.45, 1.25), 'EQUIPOS'); tx(XL(3.05, 1.40), 'tableros', 1.8, 'EQUIPOS', 'c'); h.rect(*XL(2.7, -1.25), *XL(3.5, -0.55), 'EQUIPOS'); tx(XL(3.1, -1.40), 'CO2', 1.8, 'EQUIPOS', 'c')
tx(XL((XM1 + XM2) / 2, 1.10), 'D16 MH 551 kW (ER)', 2.2, 'MOTOR', 'c'); tx(XL((XM1 + XM2) / 2, -1.10), 'D16 MH 551 kW (BR)', 2.2, 'MOTOR', 'c')
tx(XL((XB + XM1) / 2, 1.10 + 0.52), 'ZF 2050 A', 1.8, 'REDUCTOR', 'c')
tx(XL(1.30, 2.1), 'hélice', 1.8, 'HELICE', 'c'); tx(XL(6.0, 2.10), 'escotilla ESC_MOT (x 5,3-7,5)', 1.8, 'EQUIPOS', 'c')
# cotas planta
def dim_v(y1, y2, x, t):
    a, b = XL(x, y1), XL(x, y2); h.L(a, b, 'COTAS')
    for q, s in ((a, 1), (b, -1)): h.L(q, (q[0] + 25, q[1] + s * 70 * (-1 if a[1] < b[1] else 1)), 'COTAS'); h.L(q, (q[0] - 25, q[1] + s * 70 * (-1 if a[1] < b[1] else 1)), 'COTAS')
    tx((a[0] + 60, (a[1] + b[1]) / 2), t, 2.0, 'COTAS', 'l')
dim_v(-0.55, 0.55, 8.4, 'pasillo entre motores 1,10 m'); dim_v(0, 1.75, 1.30, '1,75'); dim_v(0, 1.10, 6.0, '1,10 (eje en brida)')
dim_h(XM1, XM2, 2.05, '2,31 (motor, envolvente)', 'L'); dim_h(XB, XM1, 1.95, '0,589', 'L')
tx(XL(0.0, 3.35), 'Vista simétrica respecto de crujía; el motor babor es la imagen del estribor.', 2.0, 'TEXTO', 'l')

# ============================ cuadro derecho
cx = 255 * e; yy = 268
def linea(t, hh=2.3, b=False, layer='TEXTO'):
    global yy; tx((cx, yy * e), t, hh, layer, 'l'); yy -= (hh + 2.0)
linea('GRUPO PROPULSOR ADOPTADO (PROPUESTA)', 3.2); yy -= 1
for t in ('2 líneas: motor Volvo Penta D16 MH rating 2 (F49/F53)', '  551 kW @ 1 900 rpm; par máx. 3 267 N·m @ 1 200 rpm; par nominal 2 769 N·m',
          '  peso seco 1 624 (KC) / 1 750 (HE) / 1 945 (RC) kg; sfoc 198-215 g/kWh', 'reductor ZF 2050 A, 10°, i 2,467 (estándar) (F50/F53)',
          '  continuo 0,3111 kW/rpm = 591 kW @ 1 900; medio 0,3771 kW/rpm = 716 kW', '  límite continuo de par: 2 971 N·m; medio 3 601 N·m (cálculo A4)',
          '  rpm de hélice 1 900 / 2,467 = 770 rpm; par de salida 6 832 N·m', '  589 x 640 x 575 mm, 350 kg; descenso real [NV]', 'hélice B5-100, Z 5, D 0,90 m, P/D 1,31', 'eje portahélice d 105 mm; intermedio 85 mm [NV clase]'):
    linea(t, 2.2)
yy -= 3; linea('IMPACTO EN LA SALA DE MÁQUINAS (A3-150/A3-164)', 3.2); yy -= 1
for t in ('peso grupo 2 líneas 3,95-4,20 t (C0: 2,958 t): +0,99...+1,24 t', 'huella máxima del conjunto 2,90 m (brida x 6,5 a BH3 - 0,6 m)',
          'carter hasta semiancho 0,535 m; pasillo central 1,10 m', 'izado: SWL ≥ 2,5 t por línea (A3-83: 2 t no alcanza)', 'motor inclinado 2,15° proa abajo [NV límite del D16 MH]',
          'altura neta E3 1,66 m: mantenimiento por escotilla / trunk 2,15 m'):
    linea(t, 2.2)
yy -= 3; linea('NOTAS', 3.2); yy -= 1
for t in ('1. Arreglo base: C0 v13 (arreglo_general.json), NO modificado.', '2. Envolvente del motor = espacio disponible; las cotas L x A x H', '   de la ficha del D16 MH no están rotuladas en F53 [NV].',
          '3. Niveles de piso: E1 +1,00; E2 +0,90; E3 +0,70; E4 +0,36 m.', '4. Propuesta v14 de C0 NO aplicada (decide la alumna, A4-95).', '5. Línea celeste (perfil): flotación C1 plena, T 0,95 m.', '6. Persona de 1,75 m (escala humana): no cabe erguida en E3', '   (h neta 1,66 m); trazo = pantoque, llano = borde de cubierta.'):
    linea(t, 2.2)
h.rotulo('LINEA DE EJES Y SALA DE MAQUINAS', 'C2_02', '1:50 (A3)')
h.guardar(os.path.join(OUT, 'C2_02_linea_ejes_sala_maquinas'))
print('C2_02 OK')
