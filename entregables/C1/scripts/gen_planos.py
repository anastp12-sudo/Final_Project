#!/usr/bin/env python3
"""Planos DXF (ezdxf) + PDF/PNG del cuadernillo C1. Unidades del dibujo: mm de la nave (1 unidad = 1 mm real); escala 1:75, hoja A3 apaisada (420 x 297 mm).
El PDF se exporta en A3 exacto y a escala 1:75 (sin reduccion); el PNG se recorta al marco y lleva su dpi para insertarlo a tamano real.
Capas: TUNEL, EJES, CASCO, CUBIERTA, FLOTACION, ESC_CALADO, MARCA_FB, LETRAS, TANQUES, AB_E, AB_W, AB_F, AB_N, AB_FALTA, COTAS, NIVELES, FIGURA_HUMANA, TEXTO, CASILLA, MARCO, ROTULO, ESCALA, DETALLE.
Convencion: x desde Ppp (+proa), y + estribor, z desde linea base. Alturas de texto: 2,5 mm de papel (188 unidades) salvo titulos."""
import os, sys, json, math
import numpy as np
import ezdxf
from ezdxf.enums import TextEntityAlignment as TA
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, BackgroundPolicy
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import c1_datos as D
sys.path.insert(0, os.path.join(D.RAIZ, 'calculos', 'agente3'))
from casco import Casco
c = Casco(); Lw = c.p.Lw
J = json.load(open(os.path.join(D.S3, 'arreglo_general_c1.json'), encoding='utf-8'))
PR = J['propulsion_v14']          # A3-192 (v14): helice, tunel, eje
TPP, TPR = 1.023, 0.924           # plena carga C1 v14 (A4-181): Tpp / Tpr; T medio 0,974
OUT = os.path.join(D.C1, 'planos')
K = 1000.0          # m -> mm
ESC = 75.0          # escala 1:75
PM = ESC            # unidades de dibujo por mm de papel
PNG_DPI = 250
COL = {'TUNEL': 4, 'EJES': 6, 'CASCO': 7, 'CUBIERTA': 7, 'FLOTACION': 5, 'ESC_CALADO': 94, 'MARCA_FB': 30, 'LETRAS': 200, 'TANQUES': 140, 'AB_E': 5, 'AB_W': 94, 'AB_F': 8, 'AB_N': 1, 'AB_FALTA': 30,
       'COTAS': 172, 'NIVELES': 8, 'FIGURA_HUMANA': 200, 'TEXTO': 7, 'CASILLA': 8, 'MARCO': 7, 'ROTULO': 7, 'ESCALA': 7, 'DETALLE': 30}
T_N, T_G, T_T = 2.5, 3.5, 4.5   # alturas de texto en mm de papel: normal, subtitulo, titulo

def nuevo():
    d = ezdxf.new('R2010'); d.units = ezdxf.units.MM
    for n, col in COL.items(): d.layers.add(n, color=col)
    return d, d.modelspace()

def P(x, z, ox=0.0, oz=0.0): return (x * K + ox, z * K + oz)

def txt(ms, s, x, z, hp=T_N, layer='TEXTO', rot=0, ox=0, oz=0, al='LEFT'):
    """Texto con la altura en mm de papel; (x, z) en m de la nave."""
    t = ms.add_text(s, height=hp * PM, rotation=rot, dxfattribs={'layer': layer})
    t.set_placement((x * K + ox, z * K + oz), align=getattr(TA, al)); return t

def txtu(ms, s, xu, zu, hp=T_N, layer='TEXTO', al='LEFT', rot=0):
    t = ms.add_text(s, height=hp * PM, rotation=rot, dxfattribs={'layer': layer}); t.set_placement((xu, zu), align=getattr(TA, al)); return t

def ln(ms, p1, p2, layer, **kw): return ms.add_line(p1, p2, dxfattribs=dict(layer=layer, **kw))

def dim(ms, x1, x2, z, off, texto, layer='COTAS', ox=0, oz=0):
    """Cota horizontal entre x1 y x2 (m), linea a z+off; texto centrado sobre la linea."""
    zz = z + off
    ln(ms, P(x1, z, ox, oz), P(x1, zz, ox, oz), layer); ln(ms, P(x2, z, ox, oz), P(x2, zz, ox, oz), layer)
    ln(ms, P(x1, zz, ox, oz), P(x2, zz, ox, oz), layer)
    for xe, s in ((x1, 1), (x2, -1)):   # marcas de cierre a 45 grados
        ln(ms, P(xe - s * .05, zz - .05, ox, oz), P(xe + s * .05, zz + .05, ox, oz), layer)
    txt(ms, texto, (x1 + x2) / 2, zz + .06, T_N, layer, al='BOTTOM_CENTER', ox=ox, oz=oz)

def barra_escala(ms, x0, z0):
    """Escala grafica 0-1-2-3-4-5 m (a 1:75: 5 m = 66,7 mm de papel)."""
    ln(ms, P(x0, z0), P(x0 + 5, z0), 'ESCALA'); ln(ms, P(x0, z0 - .15), P(x0 + 5, z0 - .15), 'ESCALA')
    for i in range(6):
        ln(ms, P(x0 + i, z0 - .15), P(x0 + i, z0 + .12), 'ESCALA')
        txt(ms, str(i), x0 + i, z0 + .2, T_N, 'ESCALA', al='BOTTOM_CENTER')
    for i in range(0, 5, 2):   # tramos rayados
        ms.add_lwpolyline([P(x0 + i, z0), P(x0 + i + 1, z0), P(x0 + i + 1, z0 - .15), P(x0 + i, z0 - .15)], close=True, dxfattribs={'layer': 'ESCALA'})
    txt(ms, 'm', x0 + 5.25, z0 - .12, T_N, 'ESCALA'); txt(ms, 'ESCALA GRAFICA  (1:75 en A3)', x0, z0 + .65, T_N, 'ESCALA')

def rotulo(ms, X1, Z0, plano, hoja):
    """Cuadro de rotulos (esquina inferior derecha del marco): 150 x 24 mm de papel."""
    w, h = 200 * PM, 22 * PM; x0, z0 = X1 - w, Z0
    ms.add_lwpolyline([(x0, z0), (X1, z0), (X1, z0 + h), (x0, z0 + h)], close=True, dxfattribs={'layer': 'ROTULO'})
    ln(ms, (x0, z0 + h / 2), (X1, z0 + h / 2), 'ROTULO'); ln(ms, (x0 + 110 * PM, z0), (x0 + 110 * PM, z0 + h), 'ROTULO'); ln(ms, (x0 + 160 * PM, z0), (x0 + 160 * PM, z0 + h / 2), 'ROTULO')
    txtu(ms, 'CUADERNILLO DE ESTABILIDAD C1 - Lancha de practicos', x0 + 2 * PM, z0 + h - 5 * PM, T_N, 'ROTULO')
    txtu(ms, plano, x0 + 2 * PM, z0 + h / 2 + 2 * PM, T_N, 'ROTULO')
    txtu(ms, 'Alumna: Ana [completar apellido]  Legajo: [completar]', x0 + 2 * PM, z0 + 7 * PM, T_N, 'ROTULO')
    txtu(ms, 'Fecha: 2026-12-09   Rev. 0 (proyecto, C0 v14)', x0 + 2 * PM, z0 + 2 * PM, T_N, 'ROTULO')
    txtu(ms, 'Escala 1:75 (A3)', x0 + 112 * PM, z0 + h - 5 * PM, T_N, 'ROTULO')
    txtu(ms, 'Cotas en m', x0 + 112 * PM, z0 + h / 2 + 2 * PM, T_N, 'ROTULO')
    txtu(ms, hoja, x0 + 162 * PM, z0 + 7 * PM, T_N, 'ROTULO')
    txtu(ms, 'Aprobo: [completar]', x0 + 112 * PM, z0 + 2 * PM, T_N, 'ROTULO')

def marco(ms, X0, Z0, X1, Z1):
    ms.add_lwpolyline([(X0, Z0), (X1, Z0), (X1, Z1), (X0, Z1)], close=True, dxfattribs={'layer': 'MARCO'})

def propulsion_perfil(ms):
    """Perfil (v14): cielo del tunel de helice, helice (disco), eje desde el cubo hasta la brida del reductor y salida por el casco (A3-192)."""
    t = PR['tunel']; e = PR['eje']; h = PR['helice']; cielo = t['cielo_z']; xp = t['x_pleno']; xf = t['x_fin']
    pts = [P(0.02, cielo), P(xp, cielo)] + [P(xp + k * (xf - xp) / 12, cielo - math.tan(math.radians(t['alfa_deg'])) * k * (xf - xp) / 12) for k in range(1, 13)]
    ms.add_lwpolyline(pts, dxfattribs={'layer': 'TUNEL'})
    txt(ms, f"TUNEL DE HELICE (d/D 4 %, rampa {t['alfa_deg']:.0f} gr, cielo z {cielo:.3f}; x 0-{xf:.2f})".replace('.', ','), 0.3, 3.10, T_N, 'TUNEL'); ln(ms, P(0.55, 3.0), P(0.55, cielo), 'TUNEL')
    hx, hz = h['hub'][0], h['hub'][2]; ms.add_lwpolyline([P(hx, hz - h['D'] / 2 * 0.99), P(hx, hz + h['D'] / 2 * 0.99)], dxfattribs={'layer': 'EJES'})
    ln(ms, P(hx, hz), P(e['brida'][0], e['brida'][2]), 'EJES')
    txt(ms, f"EJE y = +-1,10 (paralelos a crujia), eps {e['eps_deg']:.2f} gr; helice D {h['D']:.2f}".replace('.', ','), 2.2, hz - .55, T_N, 'EJES')
    xs_, zs_ = e['salida_casco_x'], hz + (e['salida_casco_x'] - hx) * math.tan(math.radians(e['eps_deg']))
    ms.add_circle(P(xs_, zs_), 40, dxfattribs={'layer': 'EJES'}); txt(ms, f"pasacasco x {xs_:.2f}".replace('.', ','), xs_ + .1, zs_ - .38, T_N, 'EJES')

def propulsion_planta(ms, OY):
    t = PR['tunel']; e = PR['eje']; h = PR['helice']; y = h['hub'][1]; R_ = t['D_t'] / 2
    for s_ in (1, -1):
        yc = s_ * y
        ms.add_lwpolyline([(0.02 * K, (yc - R_) * K + OY), (t['x_pleno'] * K, (yc - R_) * K + OY), (t['x_fin'] * K, yc * K + OY), (t['x_pleno'] * K, (yc + R_) * K + OY), (0.02 * K, (yc + R_) * K + OY)], close=True, dxfattribs={'layer': 'TUNEL'})
        ln(ms, (h['hub'][0] * K, yc * K + OY), (e['brida'][0] * K, yc * K + OY), 'EJES')
        ms.add_circle((h['hub'][0] * K, yc * K + OY), h['D'] / 2 * K, dxfattribs={'layer': 'EJES'})
    txt(ms, 'tuneles de helice (traza) y ejes paralelos y = +-1,10', 0.1, 1.55, T_N, 'TUNEL', oz=OY)

def perfil(ms, fx=11.5, pers=None):
    xs = np.linspace(0, 20.3, 160); xk = np.linspace(0, 19.54, 160)
    ms.add_lwpolyline([P(x, float(c.zk(x))) for x in xk], dxfattribs={'layer': 'CASCO'})
    zs = np.linspace(0.98, 3.2, 40); ms.add_lwpolyline([P(float(c.x_stem(z)), z) for z in zs], dxfattribs={'layer': 'CASCO'})
    zt = np.linspace(float(c.zk(0)), 2.55, 20); ms.add_lwpolyline([P(float(c.x_transom(z)), z) for z in zt], dxfattribs={'layer': 'CASCO'})
    ms.add_lwpolyline([P(x, float(c.zd(x))) for x in xs], dxfattribs={'layer': 'CUBIERTA'})
    ln(ms, P(-1, 0), P(21.2, 0), 'NIVELES')
    txt(ms, 'LINEA BASE z = 0', 19.7, 0.10, T_N, 'NIVELES')
    # flotacion de plena carga C1 v14: Tpp 1,023 / Tpr 0,924
    ln(ms, P(-0.5, TPP + (TPP - TPR) * 0.5 / Lw), P(20.3, TPP - (TPP - TPR) * 20.3 / Lw), 'FLOTACION')
    propulsion_perfil(ms)
    # casilla
    ms.add_lwpolyline([P(7.5, 2.95), P(13.0, 2.95), P(13.0, 5.05), P(7.5, 5.05)], close=True, dxfattribs={'layer': 'CASILLA'})
    txt(ms, 'CASILLA / TIMONERA', 7.7, 4.75, T_N, 'CASILLA')
    # Ppp / Ppr
    for xp, n, al in ((0.0, 'Ppp x = 0,000', 'LEFT'), (Lw, f'Ppr x = {Lw:.3f}'.replace('.', ','), 'RIGHT')):
        ln(ms, P(xp, -0.4), P(xp, 5.6), 'COTAS'); txt(ms, n, xp + (0.1 if al == 'LEFT' else -0.1), 5.7, T_N, 'COTAS', al=al)
    # niveles de piso a la derecha de la proa
    for z, n in ((0.70, 'NP sala de maquinas z 0,70'), (2.95, 'NP cabina / timonera z 2,95'), (2.455, 'Cubierta en el costado z 2,455')):
        ln(ms, P(21.0, z), P(21.9, z), 'NIVELES'); txt(ms, n, 22.0, z - .08, T_N, 'NIVELES')
    # figura humana 1,75 m en cabina
    fz = 2.95
    ms.add_circle(P(fx, fz + 1.65), 90, dxfattribs={'layer': 'FIGURA_HUMANA'})
    ln(ms, P(fx, fz + 1.56), P(fx, fz + .9), 'FIGURA_HUMANA'); ln(ms, P(fx, fz + .9), P(fx - .1, fz), 'FIGURA_HUMANA'); ln(ms, P(fx, fz + .9), P(fx + .1, fz), 'FIGURA_HUMANA')
    ln(ms, P(fx - .25, fz + 1.2), P(fx + .25, fz + 1.2), 'FIGURA_HUMANA')
    txt(ms, pers or 'persona 1,75 m', fx + .45, fz + (1.0 if not pers else 0.25), T_N, 'FIGURA_HUMANA')

def ejes_x(ms, z, oz=0.0):
    """Eje de abscisas con cuadernas (cada 0,5 m, cuaderna n en x = 0,5 n) y rotulos cada 2 m."""
    ln(ms, P(0, z, 0, oz), P(Lw, z, 0, oz), 'COTAS')
    k = 0.0
    while k <= Lw + 1e-6:
        big = abs(k / 2 - round(k / 2)) < 1e-6
        ln(ms, P(k, z, 0, oz), P(k, z - (.16 if big else .08), 0, oz), 'COTAS')
        if big: txt(ms, f'{k:.0f}', k, z - .45, T_N, 'COTAS', al='BOTTOM_CENTER', oz=oz); txt(ms, f'C{int(round(2 * k))}', k, z - .85, 2.0, 'COTAS', al='BOTTOM_CENTER', oz=oz)
        k += 0.5
    txt(ms, 'x [m] desde Ppp  /  cuaderna Cn (n = 2x)', Lw + .3, z - .45, T_N, 'COTAS', oz=oz)

# ------------------------------------------------------------------------------------------------ PLANO 1
X0A, X1A = -2000.0, -2000.0 + 396 * PM      # marco de 396 mm de ancho (A3 menos margenes)

def detalle_marca(ms, cx, cz, s=7.5):
    """Detalle A: marca de francobordo a 1:10 (s = factor respecto del dibujo a 1:75). Cotas en mm reales."""
    R, r = 0.150 * s, 0.125 * s
    ms.add_circle(P(cx, cz), R * K, dxfattribs={'layer': 'DETALLE'}); ms.add_circle(P(cx, cz), r * K, dxfattribs={'layer': 'DETALLE'})
    hb, lw = 0.025 * s, 0.450 * s    # linea 450 x 25: borde superior por el centro del disco
    ms.add_lwpolyline([P(cx - lw / 2, cz), P(cx + lw / 2, cz), P(cx + lw / 2, cz - hb), P(cx - lw / 2, cz - hb)], close=True, dxfattribs={'layer': 'DETALLE'})
    # linea "D" (agua dulce): 230 x 25, borde superior 11 mm sobre el borde superior de la linea FB; a 540 mm del centro hacia proa (OM 5/03 Anexo 1)
    xl = cx + 0.540 * s; fw = 0.230 * s; fb = 0.025 * s; fwa = 0.011 * s
    ms.add_lwpolyline([P(xl, cz), P(xl + fw, cz), P(xl + fw, cz - fb), P(xl, cz - fb)], close=True, dxfattribs={'layer': 'DETALLE'})
    ms.add_lwpolyline([P(xl, cz + fwa), P(xl + fw, cz + fwa), P(xl + fw, cz + fwa - fb), P(xl, cz + fwa - fb)], close=True, dxfattribs={'layer': 'DETALLE'})
    ln(ms, P(xl, cz + fwa + .35), P(xl, cz - fb - .35), 'DETALLE')   # linea vertical de las lineas de carga
    txt(ms, 'FB', xl + fw + .12, cz - fb - .02, T_N, 'DETALLE'); txt(ms, 'D', xl + fw + .12, cz + fwa - .08, T_N, 'DETALLE')
    ln(ms, P(cx - R - .35, cz), P(cx + R + .35, cz), 'COTAS')
    txt(ms, 'disco D300; linea 450 x 25 (borde sup. a z 0,970 = T_LL)', cx - R - .3, cz - R - 1.0, T_N, 'DETALLE')
    txt(ms, 'D: 230 x 25, borde sup. 11 mm sobre el de FB (z 0,981);', cx - R - .3, cz - R - 1.35, T_N, 'DETALLE')
    txt(ms, 'se solapa 14 mm con FB: una sola barra de 36 mm de alto', cx - R - .3, cz - R - 1.7, T_N, 'DETALLE')

def detalle_cifras(ms, cx, cz, s=7.5):
    """Detalle B: una cifra de la escala de proa (alto 100 mm; el borde inferior marca el calado en dm), a 1:10."""
    ms.add_lwpolyline([P(cx, cz), P(cx + 0.14 * s, cz), P(cx + 0.14 * s, cz + 0.10 * s), P(cx, cz + 0.10 * s)], close=True, dxfattribs={'layer': 'DETALLE'})
    txt(ms, '12', cx + .07 * s, cz + .05 * s, T_G, 'DETALLE', al='MIDDLE_CENTER')
    ln(ms, P(cx - .3, cz), P(cx + 0.14 * s + 1.2, cz), 'COTAS'); txt(ms, 'calado 1,2 m', cx + 0.14 * s + .15, cz - .3, T_N, 'DETALLE')
    for k, s_ in enumerate(('cifra de 100 mm de alto;', 'el borde inferior marca', 'el calado (1,2 m); separacion', 'entre cifras 200 mm.')):
        txt(ms, s_, cx - .3, cz - 1.0 - k * .35, T_N, 'DETALLE')

def hoja_marcado(path):
    d, ms = nuevo(); perfil(ms)
    # escalas de calado (popa en el espejo, proa en x = 16,00)
    for r in D.MARC:
        if r['marca'] == 'PROA' and r['cifra'] == '8': continue
        x, z = D.fl(r['x']), D.fl(r['z'])
        if r['marca'] == 'POPA': x = 0.0
        ms.add_lwpolyline([P(x - .05, z), P(x + .05, z), P(x + .05, z + .1), P(x - .05, z + .1)], close=True, dxfattribs={'layer': 'ESC_CALADO'})
        txt(ms, r['cifra'], x + .12, z + .02, T_N, 'ESC_CALADO')
    # rotulos de las escalas con llamada
    ln(ms, P(0.1, 1.45), P(1.0, 2.12), 'ESC_CALADO'); txt(ms, 'ESCALA DE POPA (espejo, |y| 0,90): cifras 8-10-12-14 dm', 1.05, 2.12, T_N, 'ESC_CALADO')
    ln(ms, P(16.0, 0.95), P(15.6, -0.15), 'ESC_CALADO'); txt(ms, 'ESCALA DE PROA x = 16,00', 15.65, -0.25, T_N, 'ESC_CALADO'); txt(ms, 'cifras 10-12-14 dm', 15.65, -0.58, T_N, 'ESC_CALADO')
    # flotacion
    txt(ms, 'Flotacion plena carga C1 (v14)', 13.6, 3.35, T_N, 'FLOTACION'); txt(ms, '(Tpp 1,023 / Tpr 0,924; T medio 0,974)', 13.6, 3.10, T_N, 'FLOTACION'); ln(ms, P(13.8, 3.0), P(13.8, 0.93), 'FLOTACION')
    # marca de francobordo (x 10,356; z 0,970 = T_LL de C1 v14) y linea D (z 0,981)
    xf, zf = 10.356, 0.970
    ms.add_circle(P(xf, zf), 150, dxfattribs={'layer': 'MARCA_FB'}); ms.add_circle(P(xf, zf), 125, dxfattribs={'layer': 'MARCA_FB'})
    ms.add_lwpolyline([P(xf - .225, zf), P(xf + .225, zf), P(xf + .225, zf - .025), P(xf - .225, zf - .025)], close=True, dxfattribs={'layer': 'MARCA_FB'})
    ms.add_lwpolyline([P(xf + .54, zf + .011), P(xf + .77, zf + .011), P(xf + .77, zf - .014), P(xf + .54, zf - .014)], close=True, dxfattribs={'layer': 'MARCA_FB'})
    zc = 2.455; ms.add_lwpolyline([P(xf - .15, zc), P(xf + .15, zc), P(xf + .15, zc - .025), P(xf - .15, zc - .025)], close=True, dxfattribs={'layer': 'MARCA_FB'})
    ln(ms, P(xf, zf + .2), P(xf + 0.8, 1.55), 'MARCA_FB'); txt(ms, 'Disco FB + linea D: detalle A', xf + 0.85, 1.5, T_N, 'MARCA_FB')
    ln(ms, P(xf, zc - .03), P(xf + 0.4, 2.3), 'MARCA_FB'); txt(ms, 'Linea de cubierta 300 x 25 (borde sup. z 2,455)', xf + 0.45, 2.27, T_N, 'MARCA_FB')
    ln(ms, P(xf - .8, zf), P(xf - .8, zc), 'COTAS'); ln(ms, P(xf - .86, zf), P(xf - .74, zf), 'COTAS'); ln(ms, P(xf - .86, zc), P(xf - .74, zc), 'COTAS')
    txt(ms, 'FB asignado 1 490 mm', xf - .95, 1.7, T_N, 'COTAS', rot=90, al='BOTTOM_CENTER')
    # letras
    ms.add_lwpolyline([P(15.2, 1.80), P(15.92, 1.80), P(15.92, 1.95), P(15.2, 1.95)], close=True, dxfattribs={'layer': 'LETRAS'}); ln(ms, P(15.55, 1.97), P(15.4, 2.0), 'LETRAS'); txt(ms, 'NOMBRE (letra 0,15 m)', 14.9, 2.0, T_N, 'LETRAS')
    ms.add_lwpolyline([P(1.2, 1.70), P(1.48, 1.70), P(1.48, 1.77), P(1.2, 1.77)], close=True, dxfattribs={'layer': 'LETRAS'}); ln(ms, P(1.34, 1.70), P(2.2, 1.68), 'LETRAS'); txt(ms, 'MATRICULA (cifra 0,07 m)', 2.25, 1.62, T_N, 'LETRAS')
    # cotas x bajo el perfil
    ejes_x(ms, -0.55)
    dim(ms, 0, 16.0, -1.9, -0.0, 'x escala de proa = 16,000', layer='COTAS'); dim(ms, 0, xf, -2.5, 0.0, 'x marca FB = 10,356'); dim(ms, 0, Lw, -3.1, 0.0, 'Lw = 19,500')
    # transposicion
    y0 = -4.2
    for i, s in enumerate(['TRANSPOSICION DE CALADOS (desde linea base)',
                           'd_a = lectura de popa (x = 0); d_f = lectura de proa (x = 16,00 m);  asiento t = Tpp - Tpr (+ por popa)',
                           'Tpp = d_a ;   Tpr = d_a + 1,21875 (d_f - d_a) ;   Tm = (Tpp + Tpr)/2',
                           'Inversa:  d_f = Tpp - 0,82051 t',
                           'Ejemplo plena carga C1: Tpp 1,023, Tpr 0,924 -> d_f = 0,942 m ; entrar a las tablas con Tm = 0,974 m',
                           'AGUA DULCE: Delta_dulce = 0,9756 x Delta_tabla (mar); cala ~1,1 cm mas; D = 11 mm sobre FB']):
        txt(ms, s, 0.0, y0 - i * 0.42, T_G if i == 0 else T_N, 'TEXTO')
    # detalles ampliados 1:10
    ms.add_lwpolyline([P(13.6, -3.5), P(22.4, -3.5), P(22.4, -9.1), P(13.6, -9.1)], close=True, dxfattribs={'layer': 'DETALLE'})
    txt(ms, 'DETALLE A (1:10): marca de francobordo y linea D', 13.75, -3.9, T_N, 'DETALLE'); detalle_marca(ms, 15.7, -6.0)
    ms.add_lwpolyline([P(22.7, -3.5), P(27.6, -3.5), P(27.6, -9.1), P(22.7, -9.1)], close=True, dxfattribs={'layer': 'DETALLE'})
    txt(ms, 'DETALLE B (1:10): cifra de calado', 22.85, -3.9, T_N, 'DETALLE'); detalle_cifras(ms, 23.4, -6.6)
    # notas, escala, marco y rotulo
    for i_, s_ in enumerate(['Marca FB: unica a cada banda en x = 10,36 m (centro de L, OM 5/03 8.3-8.4);', 'apartamiento de HSC 2.9.2.1 [NV: aprobacion Prefectura]. 29/71 completa [NV]. T_LL 0,970 m: revalidar (A3-207).', 'El arreglo general completo (cuatro vistas, alojamiento, puertas, escaleras)', 'es el plano de C0; este plano agrega marcas y calados.']):
        txt(ms, s_, 0.0, -7.2 - i_ * 0.4, T_N, 'TEXTO')
    barra_escala(ms, 0.0, -10.0)
    Z0, Z1 = -11.4, 7.2
    marco(ms, X0A, Z0 * K, X1A, Z1 * K)
    txt(ms, 'PLANO 1 - MARCAS DE CALADO, MARCA DE FRANCOBORDO Y TRANSPOSICION (PERFIL)', -1.8, 6.55, T_T, 'TEXTO')
    rotulo(ms, X1A, Z0 * K, 'Plano 1: marcas de calado y marca de francobordo', 'Hoja 1/2')
    d.saveas(path); return (X0A, Z0 * K, X1A, Z1 * K)

# ------------------------------------------------------------------------------------------------ PLANO 2
def clase_layer(cl): return {'E': 'AB_E', 'W': 'AB_W', 'F': 'AB_F', 'N': 'AB_N'}.get(cl, 'AB_FALTA')

def lanes_etiquetas(ms, items, base_fn, dz=0.26, ancho=0.34):
    """items: lista de (x, texto, capa, z_ancla). Asigna carriles verticales para que los rotulos no se superpongan."""
    ocup = []   # por carril: x del ultimo extremo derecho
    for x, s, ly, za in sorted(items, key=lambda a: a[0]):
        w = max(len(s), 1) * 0.19 + ancho * 0.3
        for k, ult in enumerate(ocup):
            if x - w / 2 > ult + 0.08: ocup[k] = x + w / 2; ln_ = k; break
        else:
            ocup.append(x + w / 2); ln_ = len(ocup) - 1
        zl = base_fn(za) + ln_ * dz
        ln(ms, P(x, za), P(x, zl), ly); txt(ms, s, x, zl + .03, T_N, ly, al='BOTTOM_CENTER')

def hoja_aberturas(path):
    d, ms = nuevo(); perfil(ms, fx=8.2, pers='1,75 m')
    # numeracion de las aberturas con geometria
    AB = [r for r in D.ABER]
    num = {}; k = 0
    for r in AB:
        k += 1; num[r['id']] = k
    # --- perfil: aberturas
    grp = {}
    for r in AB:
        x0, x1, z = D.fl(r['x0']), D.fl(r['x1']), D.fl(r['z_inf'])
        if math.isnan(z) or math.isnan(x0): continue
        grp.setdefault((round(x0, 2), round(x1, 2), round(z, 3), r['clase']), []).append(num[r['id']])
    its = []
    for (x0, x1, z, cl), ns in grp.items():
        ly = clase_layer(cl)
        ms.add_lwpolyline([P(x0 - .04, z), P(x1 + .04, z), P(x1 + .04, z + .12), P(x0 - .04, z + .12)], close=True, dxfattribs={'layer': ly})
        its.append(((x0 + x1) / 2, ','.join(str(n) for n in sorted(ns)), ly, z + .12))
    lanes_etiquetas(ms, its, lambda za: za + .15 if za < 3.9 else za + .15)
    # --- perfil: tanques (numero dentro/encima) con carriles
    TQ = []
    for t in D.TANQ:
        x0, x1, z0, z1 = D.fl(t['x0']), D.fl(t['x1']), D.fl(t['z0']), D.fl(t['z1'])
        ms.add_lwpolyline([P(x0, z0), P(x1, z0), P(x1, z1), P(x0, z1)], close=True, dxfattribs={'layer': 'TANQUES'})
        TQ.append(((x0, x1, z1), 'T' + t['Nro']))
    gq = {}
    for k_, s in TQ: gq.setdefault(k_, []).append(s)
    for (x0, x1, zt), ss in gq.items():   # numero(s) del tanque encima del rectangulo
        txt(ms, ','.join(ss), (x0 + x1) / 2, zt + .05, T_N, 'TANQUES', al='BOTTOM_CENTER')
    # --- ejes y cotas de los tanques bajo el perfil
    ejes_x(ms, -0.55)
    dim(ms, 2.5, 5.15, -2.1, 0, 'TF 2,50-5,15'); dim(ms, 3.55, 4.15, -2.65, 0, 'TAC 3,55-4,15'); dim(ms, 7.2, 7.8, -2.1, 0, 'TSL 7,2-7,8'); dim(ms, 10.3, 12.2, -2.1, 0, 'TAD/TAG/TAN 10,3-12,2')
    # --- planta
    OY = -6.0 * K
    xs = np.linspace(0, 20.3, 160); yd = np.array([float(c.hd(x)) for x in xs])
    ms.add_lwpolyline([(x * K, y * K + OY) for x, y in zip(xs, yd)], dxfattribs={'layer': 'CASCO'}); ms.add_lwpolyline([(x * K, -y * K + OY) for x, y in zip(xs, yd)], dxfattribs={'layer': 'CASCO'})
    ln(ms, (0, yd[0] * K + OY), (0, -yd[0] * K + OY), 'CASCO')
    ms.add_lwpolyline([(p[0] * K, p[1] * K + OY) for p in J['cabina']['planta_exterior']], close=True, dxfattribs={'layer': 'CASILLA'})
    ln(ms, (-0.6 * K, OY), (21.0 * K, OY), 'NIVELES', linetype='CONTINUOUS'); txt(ms, 'crujia (y = 0)', -1.6, -6.0 + 0.1, T_N, 'NIVELES')
    for t in D.TANQ:
        x0, x1 = D.fl(t['x0']), D.fl(t['x1']); yi = D.fl(t['y_int']); banda = t['banda']
        if banda == 'estribor': ya, yb = yi, D.fl(t['cy']) * 2 - yi
        elif banda == 'babor': ya, yb = -yi, -(D.fl(t['cy']) * -2 - yi)
        else: ya, yb = -0.3, 0.3
        if t['id'] in ('TAD', 'TAG', 'TAN'): ya, yb = (0.0, 1.0) if banda == 'estribor' else (-1.0, 0.0)
        ya, yb = min(ya, yb), max(ya, yb)
        ms.add_lwpolyline([(x0 * K, ya * K + OY), (x1 * K, ya * K + OY), (x1 * K, yb * K + OY), (x0 * K, yb * K + OY)], close=True, dxfattribs={'layer': 'TANQUES'})
        txt(ms, 'T' + t['Nro'], (x0 + x1) / 2, (ya + yb) / 2 - .09, T_N, 'TANQUES', al='BOTTOM_CENTER', oz=OY)
    propulsion_planta(ms, OY)
    pit = []
    for r in AB:
        x0, x1, y0, y1 = (D.fl(r[k]) for k in ('x0', 'x1', 'y0', 'y1'))
        if any(map(math.isnan, (x0, x1, y0, y1))): continue
        ly = clase_layer(r['clase'])
        ax0, ax1, ay0, ay1 = min(x0, x1) - .05, max(x0, x1) + .05, min(y0, y1) - .05, max(y0, y1) + .05
        ms.add_lwpolyline([(ax0 * K, ay0 * K + OY), (ax1 * K, ay0 * K + OY), (ax1 * K, ay1 * K + OY), (ax0 * K, ay1 * K + OY)], close=True, dxfattribs={'layer': ly})
        pit.append((r['id'], (x0 + x1) / 2, (y0 + y1) / 2, ay0, ay1, ly))
    # etiquetas de planta: agrupadas por (x, lado) y escalonadas hacia afuera
    for lado in (1, -1):
        its = [((px), str(num[i]), ly, (ay1 if lado > 0 else ay0)) for i, px, py, ay0, ay1, ly in pit if (py > 1e-6) == (lado > 0) and abs(py) > 1e-6]
        its += [(px, str(num[i]), ly, (ay1 if lado > 0 else ay0)) for i, px, py, ay0, ay1, ly in pit if abs(py) <= 1e-6 and lado > 0]
        ocup = []
        for x, s, ly, ya in sorted(its):
            w = len(s) * 0.19 + 0.15
            for k_, ult in enumerate(ocup):
                if x - w / 2 > ult + 0.06: ocup[k_] = x + w / 2; lane = k_; break
            else:
                ocup.append(x + w / 2); lane = len(ocup) - 1
            ye = ya + lado * (0.12 + lane * 0.26)
            ln(ms, (x * K, ya * K + OY), (x * K, ye * K + OY), ly)
            txt(ms, s, x, ye + (0.03 if lado > 0 else -0.24), T_N, ly, al='BOTTOM_CENTER', oz=OY)
    txt(ms, 'PLANTA DE CUBIERTA (y + estribor)', 13.5, 3.5, T_G, 'TEXTO', oz=OY); txt(ms, 'PERFIL (numeros = aberturas de la tabla; T1-T8 = tanques)', 0.0, 6.4, T_G, 'TEXTO')
    # --- tabla de referencia de aberturas (derecha de la planta)
    xt, zt = 20.9, -2.1
    txt(ms, 'REFERENCIA: N, id, [clase], x / z inferior [m]', xt, zt + .3, T_N, 'TEXTO')
    for i, r in enumerate(AB):
        x0, z = D.fl(r['x0']), D.fl(r['z_inf'])
        s = f"{num[r['id']]:>2} {r['id']} [{r['clase'] if r['clase'] != 'FALTA' else 'a definir'}]"
        if not math.isnan(x0) and not math.isnan(z): s += f" {x0:.2f} / {z:.2f}".replace('.', ',')
        txt(ms, s, xt, zt - i * 0.24, T_N, clase_layer(r['clase']))
    # --- leyenda de clases y tanques
    for i, (ly, s) in enumerate([('TUNEL', 'tunel de helice (vacio)'), ('AB_E', 'E: tapa estanca con junta'), ('AB_W', 'W: puerta/ventana estanca'), ('AB_F', 'F: vidrio fijo'), ('AB_N', 'N: no estanca (ventil./llenado)'), ('AB_FALTA', 'a definir (escoben, gases)'), ('TANQUES', 'T1-T8: tanque (ver cuadro)')]):
        ms.add_lwpolyline([P(22.0, 5.6 - i * .36), P(22.4, 5.6 - i * .36), P(22.4, 5.6 - i * .36 + .2), P(22.0, 5.6 - i * .36 + .2)], close=True, dxfattribs={'layer': ly}); txt(ms, s, 22.55, 5.62 - i * .36, T_N, ly)
    for i, t in enumerate(D.TANQ):
        txt(ms, f"T{t['Nro']} {t['id']} ({t['tipo']}, x {D.fl(t['x0']):.2f}-{D.fl(t['x1']):.2f}; bruto {int(D.fl(t['V_bruto_L']))} L)".replace('.', ','), 0.0 + (10.3 if i >= 4 else 0), -9.55 - (i % 4) * 0.30, T_N, 'TANQUES')
    barra_escala(ms, 0.0, -11.6)
    Z0, Z1 = -12.3, 7.3
    marco(ms, X0A, Z0 * K, X1A, Z1 * K)
    txt(ms, 'PLANO 2 - ABERTURAS DE INUNDACION Y TANQUES (PERFIL Y PLANTA; ARREGLO v14: TUNELES Y EJES PARALELOS)', -1.8, 6.8, T_T, 'TEXTO')
    rotulo(ms, X1A, Z0 * K, 'Plano 2: aberturas de inundacion y tanques', 'Hoja 2/2')
    d.saveas(path); return (X0A, Z0 * K, X1A, Z1 * K)

def render(dxf, pdf, png, fr):
    """PDF en A3 exacto a 1:75; PNG recortado al marco (se inserta a tamano real)."""
    doc = ezdxf.readfile(dxf); fw, fh = 420.0 / 25.4, 297.0 / 25.4
    cx, cz = (fr[0] + fr[2]) / 2, (fr[1] + fr[3]) / 2
    fig = plt.figure(figsize=(fw, fh)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_aspect('auto'); ax.axis('off')
    xl, yl = (cx - 210 * PM, cx + 210 * PM), (cz - 148.5 * PM, cz + 148.5 * PM)
    ax.set_xlim(*xl); ax.set_ylim(*yl)
    Frontend(RenderContext(doc), MatplotlibBackend(ax), config=Configuration(background_policy=BackgroundPolicy.WHITE)).draw_layout(doc.modelspace())
    fig.set_size_inches(fw, fh, forward=True); ax.set_position([0, 0, 1, 1]); ax.set_aspect('auto'); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.axis('off'); fig.patch.set_facecolor('white')
    fig.savefig(pdf, dpi=PNG_DPI); fig.savefig(png, dpi=PNG_DPI); plt.close(fig)
    from PIL import Image
    im = Image.open(png).convert('RGB'); W, H = im.size
    def px(xu, zu): return ((xu - xl[0]) / (xl[1] - xl[0]) * W, (yl[1] - zu) / (yl[1] - yl[0]) * H)
    a, b = px(fr[0], fr[3]), px(fr[2], fr[1])
    im.crop((int(round(a[0])) - 2, int(round(a[1])) - 2, int(round(b[0])) + 2, int(round(b[1])) + 2)).save(png, dpi=(PNG_DPI, PNG_DPI))

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for nm, f in (('C1_01_marcado_francobordo', hoja_marcado), ('C1_02_aberturas_tanques', hoja_aberturas)):
        fr = f(os.path.join(OUT, nm + '.dxf')); render(os.path.join(OUT, nm + '.dxf'), os.path.join(OUT, nm + '.pdf'), os.path.join(OUT, nm + '.png'), fr)
    print('planos OK')
