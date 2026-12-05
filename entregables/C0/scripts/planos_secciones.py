"""Plano C0-AG-02: cortes transversales A-A (x = 8,2 m, sala de maquinas y cabina) y B-B (x = 10,55 m, puertas laterales y butacas).
R-21e. Fuentes: casco.py (secciones), arreglo_general.json. A2 apaisado 1:50. Piso de cabina z = 2,95 m (R-06)."""
import json
import numpy as np
from planos_comun import *

OUT = '/home/claude/Final_Project/entregables/C0/planos/C0_secciones_arreglo'
SD = '/home/claude/Final_Project/calculos/agente3/salida_c04/'
W, H = 594, 420
d = json.load(open(SD + 'arreglo_general.json'))
c = Casco(); T = c.p.T
perf = d['cubierta']['perfil']
zcub = lambda x: float(np.interp(x, [a['x'] for a in perf], [a['z_cub'] for a in perf]))
ZC, ZCI, ZT = 2.95, 4.95, 5.05
doc, msp = nuevo_doc(); marco(msp, W, H)

def corte(px, py, x, titulo, sub):
    v = V(msp, px, py)
    paper(msp, px - 55, py + 150, titulo, 5, 'TEXTO'); paper(msp, px - 55, py + 143, sub, 2.6, 'TEXTO')
    sec = c.seccion(x); hc, zc = sec[1]; hd, zd = sec[2]; zcen = sec[3][1]; zk = sec[0][1]
    for sg in (1, -1):
        v.poly([(0, zk), (sg * hc, zc), (sg * hd, zd), (0, zcen)], 'CASCO', lw=70)
        v.line(sg * hd, zd, sg * (hd + 0.275), zd - 0.2, 'ESTRUCTURA', lt='DASHED', lw=25)
    v.line(-3.4, 0, 3.4, 0, 'EJES'); v.text(3.45, -0.05, 'LB z=0', 1.4, 'TEXTO', 'L')
    v.line(-3.4, T, 3.4, T, 'COTAS', lt='DASHDOT', lw=25); v.text(3.45, T - 0.05, 'FD ref. 0,98 (T dis. 0,970)', 1.4, 'TEXTO', 'L')
    v.line(0, -0.3, 0, 8.0, 'EJES')
    # cabina
    yi = 1.5; ye = 1.6
    for sg in (1, -1):
        v.line(sg * ye, zd, sg * ye, ZT, 'ESTRUCTURA', lw=70); v.line(sg * yi, ZC, sg * yi, ZCI, 'ESTRUCTURA', lw=35)
    v.line(-ye, ZT, ye, ZT, 'ESTRUCTURA', lw=70); v.line(-yi, ZCI, yi, ZCI, 'ESTRUCTURA', lw=35); v.line(-ye, ZC, ye, ZC, 'ESTRUCTURA', lw=50)
    v.line(-ye, ZC - 0.05, ye, ZC - 0.05, 'ESTRUCTURA', lw=18)
    return v, hd, zd, zk

def niveles(v, x0, lst):
    for z, t in lst:
        v.line(x0, z, x0 + 0.3, z, 'COTAS', lw=35); v.text(x0 + 0.35, z - 0.04, t, 1.3, 'COTAS', 'L')

# ---- Corte A-A
xa = 8.2
A, hd, zd, zk = corte(100, 235, xa, 'CORTE A-A  (x = 8,2 m, mirando a proa)', 'E3, ESC_SM, vestíbulo (toilette / cocina)')
A.line(-2.9, 0.7, 2.9, 0.7, 'ESTRUCTURA', lw=50)
for m in d['sala_maquinas']['motores']:
    A.rect(m['y0'], m['z0'], m['y1'], m['z1'], 'EQUIPOS', lw=50)
    A.text((m['y0'] + m['y1']) / 2, (m['z0'] + m['z1']) / 2, 'MOTOR 551 kW', 1.2, 'TEXTO', 'C'); A.text((m['y0'] + m['y1']) / 2, m['z0'] + 0.1, 'caja base z 0,70', 0.9, 'TEXTO', 'C')
A.text(0, 0.8, 'pasillo 1 100', 1.3, 'COTAS', 'C'); cota_h(A, -0.55, 0.55, 0.7, '1 100', 0.0)
A.rect(-0.3, 0.9, 0.3, 1.0, 'ESCALERAS', lt='DASHED', lw=25); A.text(0, 1.1, 'ESC_SM (peldaño)', 1.1, 'ESCALERAS', 'C'); A.rect(-0.35, ZC - 0.05, 0.35, ZC, 'ESCALERAS', lw=25); A.text(0, ZC - 0.25, 'abertura ESC_SM', 1.0, 'ESCALERAS', 'C')
bn = d['cabina']['bano']; ck = d['cabina']['cocina']
A.rect(bn['y0'], ZC, bn['y1'], ZC + 1.9, 'EQUIPOS', lt='DASHED', lw=25); A.text(-0.95, ZC + 0.5, 'TOILETTE', 1.1, 'TEXTO', 'C')
A.rect(ck['y0'], ZC, ck['y1'], ZC + 0.9, 'EQUIPOS', lt='DASHED', lw=25); A.text(0.95, ZC + 0.5, 'COCINA (mesada 0,90)', 1.1, 'TEXTO', 'C')
A.rect(-0.35, ZC, 0.35, ZC + 0.02, 'SEGURIDAD', lw=50)
persona_perfil(A, 0.0, 0.7)       # de pie en el pasillo (vista frontal esquematica)
A.text(0.0, 2.5, 'h = 1,75 m', 1.2, 'PERSONAS', 'C')
cota_v(A, 0.7, zcub(xa), -2.6, 'h neta E3 1 660', 0.0, h=1.4)
cota_v(A, ZC, ZCI, 2.2, 'h libre cabina 2 000', 0.0, h=1.4)
niveles(A, 3.2, [(0.7, 'NP E3 +0,70'), (zcub(xa), 'cubierta +%.2f' % zcub(xa)), (ZC, 'cabina +2,95'), (ZCI, 'cielorraso +4,95'), (ZT, 'techo +5,05')])
A.rect(-0.3, ZT, 0.3, ZT + 0.45, 'SEGURIDAD', lt='DASHED', lw=25); A.text(0, ZT + 0.5, 'S_TECHO (brazola 450, x = 9,1)', 1.1, 'SEGURIDAD', 'C')

# ---- Corte B-B
xb = 10.55
B, hd, zd, zk = corte(300, 235, xb, 'CORTE B-B  (x = 10,55 m, mirando a proa)', 'Butacas, puertas 700 x 1 950, umbral 492')
zdk = zcub(xb)
B.line(-2.9, 0.7, 2.9, 0.7, 'ESTRUCTURA', lw=50)
for sg in (1, -1):
    B.rect(sg * 1.6 - 0.35 if False else sg * 1.6 - 0.04, ZC, sg * 1.6 + 0.04, ZC + 1.95, 'SEGURIDAD', lt='DASHED', lw=25)
B.text(1.6, ZC + 2.05, 'PUERTA 700 x 1 950', 1.1, 'SEGURIDAD', 'C')
cota_v(B, zdk, ZC, 2.5, 'umbral 492', 0.0, h=1.4)
B.line(1.6, zdk, 2.4, zdk, 'ESTRUCTURA', lw=25)
for yc in (-1.025, -0.575, 0.575, 1.025):      # butacas (dos por lado) con persona sentada
    B.rect(yc - 0.225, ZC, yc + 0.225, ZC + 0.45, 'EQUIPOS', lw=25); B.rect(yc - 0.225, ZC + 0.45, yc + 0.225, ZC + 1.0, 'EQUIPOS', lw=18)
    persona_perfil(B, yc, ZC + 0.45, sentado=True, mirar=1)
persona_perfil(B, 0.0, ZC); B.text(0, ZC + 1.85, 'h = 1,75 m', 1.2, 'PERSONAS', 'C')
cota_h(B, -0.35, 0.35, ZC + 0.05, '700', 0.0)
tk = {t['id']: t for t in d['tanques']}
for t in d['tanques']:
    if t['id'] in ('AGUAS_NEGRAS',): B.rect(t['y0'], t['z0'] if 'z0' in t else 0.1, t['y1'], t.get('z1', 0.71), 'TANQUES', lw=35); B.text(t['y0'] + 0.4, 0.3, 'TAN', 1.1, 'TEXTO', 'C')
niveles(B, 3.2, [(0.7, 'NP E4 +0,70'), (zdk, 'cubierta +%.2f' % zdk), (ZC, 'cabina +2,95'), (ZCI, 'cielorraso +4,95'), (ZT, 'techo +5,05')])
for pr in (0,):
    pass

# ---- Corte C-C (alojamiento)
xc = 11.2
C, hdc, zdc, zkc = corte(495, 235, xc, 'CORTE C-C  (x = 11,2 m, mirando a proa)', 'Alojamiento: cuchetas, pasillo rebajado, tanques')
C.line(-2.9, 0.36, 2.9, 0.36, 'ESTRUCTURA', lw=50); C.text(0, 0.44, 'piso E4 +0,36 (pasillo 1 100)', 1.1, 'COTAS', 'C')
for cu in d['alojamiento']['cuchetas']:
    C.rect(cu['y0'], cu['z_base'], cu['y1'], cu['z_colchon'], 'EQUIPOS', lw=35); C.text((cu['y0']+cu['y1'])/2, cu['z_colchon']+0.08, cu['id'], 1.1, 'TEXTO', 'C')
    persona_perfil(C, (cu['y0']+cu['y1'])/2, cu['z_colchon'], h=1.0, sentado=True, mirar=1)
for t in d['tanques']:
    if t['id'] in ('TAD', 'TAG', 'TAN') and t['x0'] <= xc <= t['x1'] + 0.05:
        a, b = sorted([t['signo_banda']*t['y_interior'], t['signo_banda']*t['y_exterior_max']]); C.rect(a, 0.0, b, t['z1'], 'TANQUES', lw=35); C.text((a+b)/2, 0.3, t['id'], 1.1, 'TEXTO', 'C')
C.rect(-0.45, ZC-0.05, 0.25, ZC, 'ESCALERAS', lw=25); C.text(-0.1, ZC-0.25, 'abertura ESC_ALOJ', 1.0, 'ESCALERAS', 'C')
for b in d['cabina']['butacas']:
    if b['id'] in ('T1','T2','T3'):
        C.rect(b['yc']-0.225, ZC, b['yc']+0.225, ZC+0.45, 'EQUIPOS', lw=25)
persona_perfil(C, 0.0, 0.36); C.text(0, 2.2, 'h = 1,75 m', 1.2, 'PERSONAS', 'C')
cota_v(C, 0.36, zdc, -2.6, 'h neta 2 001', 0.0, h=1.4)
niveles(C, 3.2, [(0.36, 'NP E4 +0,36'), (1.10, 'colchón +1,10'), (zdc, 'cubierta +%.2f' % zdc), (ZC, 'cabina +2,95'), (ZCI, 'cielorraso +4,95'), (ZT, 'techo +5,05')])
C.rect(1.0, ZT, 1.6, ZT+0.30, 'SEGURIDAD', lt='DASHED', lw=25); C.text(1.3, ZT+0.35, 'hongo', 1.0, 'SEGURIDAD', 'C')
notas = ['NOTAS', '1. Cortes mirando a proa; y + estribor, z desde la línea base. Cotas en mm donde se indica. Casco con astilla de proa P1.',
         '2. Piso de cabina z = 2,95 m: umbral 494 mm (popa) y 484 mm (laterales) >= 450 mm (Ord. 4.5); un solo paso, agarraderas y antideslizante (4.4.2.1, 4.4.2.2).',
         '3. Puertas 0,70 x 1,95 m, abren hacia afuera (ruta de evacuación). Cabina: altura neta 2,00 m >= 1,98 m (4.6.2.8); pasillos = puertas = 700 mm.',
         '4. ESC_SM: 51,3 grados, 10 contrahuellas de 0,225 m, huella 0,18 m, g+2h = 0,630 m; ESC_ALOJ: 59,3 grados; pasamanos 0,95 m a ambos lados.',
         '5. Alojamiento: cuchetas 2,00 x 0,75 m; altura neta del pasillo 2,001 m (margen 21 mm); tanques de agua bajo cuchetas; sin motores ni combustible debajo (4.8.3).',
         '6. Planos de referencia: C0-AG-01 (arreglo general). Valores canónicos C0 v11 FINAL (Δ plena carga 34,58 t, T 0,970 m; motor-reductor en caja con base z 0,70 m, A3-89).']
for i, t in enumerate(notas): paper(msp, 40, 70 - 5.5 * i, t, 2.4 if i else 3.2, 'TEXTO')
barra_escala(msp, 40, 22)
rotulo(msp, W - 10, 10, 'Lancha de prácticos 21 m - Cortes transversales', 'Cortes A-A (sala de máquinas / cabina), B-B (cabina) y C-C (alojamiento)', 'C0-AG-02', hoja='Hoja 1/1', w=190)
exportar(doc, OUT, W, H, recortes={'cortes': (10, 215, 590, 395)})
print('ok')
