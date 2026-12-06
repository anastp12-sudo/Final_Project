#!/usr/bin/env python3
"""Planos DXF (ezdxf) + PDF/PNG del cuadernillo C1. Unidades: mm; escala de plano 1:75 (en papel A3 apaisado).
Capas: CASCO, CUBIERTA, FLOTACION, ESC_CALADO, MARCA_FB, LETRAS, TANQUES, AB_E, AB_W, AB_F, AB_N, AB_FALTA, COTAS, NIVELES, FIGURA_HUMANA, TEXTO, CASILLA, MARCO.
Convencion: x desde Ppp (+proa), y + estribor, z desde linea base."""
import os, sys, json, math
import numpy as np
import ezdxf
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import c1_datos as D
sys.path.insert(0, os.path.join(D.RAIZ, 'calculos', 'agente3'))
from casco import Casco
c = Casco(); Lw = c.p.Lw
J = json.load(open(os.path.join(D.S3, 'arreglo_general_c1.json'), encoding='utf-8'))
OUT = os.path.join(D.C1, 'planos')
K = 1000.0  # m -> mm
COL = {'CASCO': 7, 'CUBIERTA': 7, 'FLOTACION': 5, 'ESC_CALADO': 94, 'MARCA_FB': 30, 'LETRAS': 200, 'TANQUES': 140, 'AB_E': 5, 'AB_W': 94, 'AB_F': 8, 'AB_N': 1, 'AB_FALTA': 30,
       'COTAS': 172, 'NIVELES': 8, 'FIGURA_HUMANA': 200, 'TEXTO': 7, 'CASILLA': 8, 'MARCO': 7}

def nuevo():
    d = ezdxf.new('R2010'); d.units = ezdxf.units.MM
    for n, col in COL.items(): d.layers.add(n, color=col)
    return d, d.modelspace()

def P(x, z, ox=0.0, oz=0.0): return (x * K + ox, z * K + oz)

def txt(ms, s, x, z, h=90, layer='TEXTO', rot=0, ox=0, oz=0, al='LEFT'):
    t = ms.add_text(s, height=h*2.0, rotation=rot, dxfattribs={'layer': layer})
    t.set_placement((x * K + ox, z * K + oz), align=getattr(ezdxf.enums.TextEntityAlignment, al)); return t

def dim(ms, p1, p2, off, texto, layer='COTAS', h=70):
    """Cota con lineas (LINE + TEXT) horizontal/vertical."""
    (x1, z1), (x2, z2) = p1, p2
    if abs(z1 - z2) < 1e-6:  # horizontal
        z = z1 + off
        ms.add_line((x1, z1), (x1, z), dxfattribs={'layer': layer}); ms.add_line((x2, z2), (x2, z), dxfattribs={'layer': layer})
        ms.add_line((x1, z), (x2, z), dxfattribs={'layer': layer})
        t = ms.add_text(texto, height=h*2.0, dxfattribs={'layer': layer}); t.set_placement(((x1 + x2) / 2, z + 20), align=ezdxf.enums.TextEntityAlignment.BOTTOM_CENTER)
    else:
        x = x1 + off
        ms.add_line((x1, z1), (x, z1), dxfattribs={'layer': layer}); ms.add_line((x2, z2), (x, z2), dxfattribs={'layer': layer})
        ms.add_line((x, z1), (x, z2), dxfattribs={'layer': layer})
        t = ms.add_text(texto, height=h*2.0, rotation=90, dxfattribs={'layer': layer}); t.set_placement((x - 20, (z1 + z2) / 2), align=ezdxf.enums.TextEntityAlignment.BOTTOM_CENTER)

def perfil(ms, oz=0.0, ox=0.0):
    xs = np.linspace(0, 20.3, 160); xk = np.linspace(0, 19.54, 160)
    ms.add_lwpolyline([P(x, float(c.zk(x)), ox, oz) for x in xk], dxfattribs={'layer': 'CASCO'})
    zs = np.linspace(0.98, 3.2, 40); ms.add_lwpolyline([P(float(c.x_stem(z)), z, ox, oz) for z in zs], dxfattribs={'layer': 'CASCO'})
    zt = np.linspace(float(c.zk(0)), 2.55, 20); ms.add_lwpolyline([P(float(c.x_transom(z)), z, ox, oz) for z in zt], dxfattribs={'layer': 'CASCO'})
    ms.add_lwpolyline([P(x, float(c.zd(x)), ox, oz) for x in xs], dxfattribs={'layer': 'CUBIERTA'})
    ms.add_line(P(-1, 0, ox, oz), P(21.5, 0, ox, oz), dxfattribs={'layer': 'NIVELES', 'linetype': 'CONTINUOUS'})
    txt(ms, 'LINEA BASE z = 0', -1.0, 0.05, 70, 'NIVELES', ox=ox, oz=oz)
    # flotacion de plena carga (C1): Tpp 0,989 / Tpr 0,915
    ms.add_line(P(-0.5, 0.989 + (0.989 - 0.915) * 0.5 / Lw, ox, oz), P(20.3, 0.989 - (0.989 - 0.915) * 20.3 / Lw, ox, oz), dxfattribs={'layer': 'FLOTACION'})
    txt(ms, 'Flotacion plena carga C1 (Tpp 0,989 / Tpr 0,915; T medio 0,952)', 12.4, 1.12, 80, 'FLOTACION', ox=ox, oz=oz)
    # casilla
    ms.add_lwpolyline([P(7.5, 2.95, ox, oz), P(13.0, 2.95, ox, oz), P(13.0, 5.05, ox, oz), P(7.5, 5.05, ox, oz)], close=True, dxfattribs={'layer': 'CASILLA'})
    txt(ms, 'CASILLA / TIMONERA', 9.0, 4.6, 80, 'CASILLA', ox=ox, oz=oz)
    # Ppp / Ppr
    for xp, n in ((0.0, 'Ppp x=0,000'), (Lw, f'Ppr x={Lw:.3f}'.replace('.', ','))):
        ms.add_line(P(xp, -0.4, ox, oz), P(xp, 5.4, ox, oz), dxfattribs={'layer': 'COTAS'}); txt(ms, n, xp + 0.05, 5.3, 80, 'COTAS', ox=ox, oz=oz)
    # niveles de piso
    for z, n in ((0.7, 'NP sala de maquinas z 0,70'), (2.95, 'NP cabina/timonera z 2,95')):
        ms.add_line(P(21.1, z, ox, oz), P(21.9, z, ox, oz), dxfattribs={'layer': 'NIVELES'}); txt(ms, n, 22.0, z - .03, 70, 'NIVELES', ox=ox, oz=oz)
    # figura humana 1,75 m en cabina (x 11,5)
    fx, fz = 11.5, 2.95
    ms.add_circle(P(fx, fz + 1.65, ox, oz), 90, dxfattribs={'layer': 'FIGURA_HUMANA'})
    ms.add_line(P(fx, fz + 1.56, ox, oz), P(fx, fz + .9, ox, oz), dxfattribs={'layer': 'FIGURA_HUMANA'})
    ms.add_line(P(fx, fz + .9, ox - 90, oz), P(fx - .1, fz, ox, oz), dxfattribs={'layer': 'FIGURA_HUMANA'})
    ms.add_line(P(fx, fz + .9, ox, oz), P(fx + .1, fz, ox, oz), dxfattribs={'layer': 'FIGURA_HUMANA'})
    ms.add_line(P(fx - .25, fz + 1.2, ox, oz), P(fx + .25, fz + 1.2, ox, oz), dxfattribs={'layer': 'FIGURA_HUMANA'})
    txt(ms, 'persona 1,75 m', fx + .3, fz + .3, 60, 'FIGURA_HUMANA', ox=ox, oz=oz)

def hoja_marcado(path):
    d, ms = nuevo(); perfil(ms)
    # escalas de calado
    for r in D.MARC:
        if r['marca'] == 'PROA' and r['cifra'] == '8': continue
        x, z = D.fl(r['x']), D.fl(r['z'])
        if r['marca'] == 'POPA': x = 0.0
        ms.add_lwpolyline([P(x - .05, z), P(x + .05, z), P(x + .05, z + .1), P(x - .05, z + .1)], close=True, dxfattribs={'layer': 'ESC_CALADO'})
        txt(ms, r['cifra'], x + .1, z + .02, 70, 'ESC_CALADO')
    txt(ms, 'ESCALA POPA (espejo, |y| 0,90): cifras 8-10-12-14 dm', 0.2, 0.35, 70, 'ESC_CALADO')
    txt(ms, 'ESCALA PROA x = 16,00: cifras 10-12-14 dm', 13.7, 0.35, 70, 'ESC_CALADO')
    # marca de francobordo (x 10,36; z 0,950)
    xf, zf = 10.356, 0.950
    ms.add_circle(P(xf, zf), 150, dxfattribs={'layer': 'MARCA_FB'}); ms.add_circle(P(xf, zf), 125, dxfattribs={'layer': 'MARCA_FB'})
    ms.add_line(P(xf - .225, zf), P(xf + .225, zf), dxfattribs={'layer': 'MARCA_FB'})
    zc = 2.455; ms.add_lwpolyline([P(xf - .15, zc), P(xf + .15, zc), P(xf + .15, zc - .025), P(xf - .15, zc - .025)], close=True, dxfattribs={'layer': 'MARCA_FB'})
    txt(ms, 'Disco FB (D300, linea 450x25) centro z 0,950', xf + 1.3, zf - .38, 75, 'MARCA_FB'); txt(ms, 'Linea de cubierta 300x25 (borde sup. z 2,455)', xf + 1.3, zc + .15, 75, 'MARCA_FB')
    dim(ms, P(xf + .6, zf), P(xf + .6, zc), 500, 'FB asignado 1 511 mm')
    # letras
    ms.add_lwpolyline([P(15.2, 1.80), P(15.92, 1.80), P(15.92, 1.95), P(15.2, 1.95)], close=True, dxfattribs={'layer': 'LETRAS'}); txt(ms, 'NOMBRE (letra 0,15 m)', 14.6, 2.0, 70, 'LETRAS')
    ms.add_lwpolyline([P(1.2, 1.70), P(1.48, 1.70), P(1.48, 1.77), P(1.2, 1.77)], close=True, dxfattribs={'layer': 'LETRAS'}); txt(ms, 'MATRICULA (cifra 0,07 m)', 0.8, 1.85, 70, 'LETRAS')
    # cotas de posicion
    dim(ms, P(0, -0.25), P(16, -0.25), -350, 'x escala de proa = 16,000 desde Ppp')
    dim(ms, P(0, -0.25), P(xf, -0.25), -700, 'x marca FB = 10,356')
    dim(ms, P(0, -0.25), P(Lw, -0.25), -1050, 'Lw = 19,500')
    # transposicion
    y0 = -2.6
    for i, s in enumerate(['TRANSPOSICION (lecturas en las marcas -> perpendiculares), calados desde linea base:',
                           'd_a = lectura de popa (x = 0); d_f = lectura de proa (x = 16,00 m);  asiento t = Tpp - Tpr (+ por popa)',
                           'Tpp = d_a ;   Tpr = d_a + 1,21875 (d_f - d_a) ;   Tm = (Tpp + Tpr)/2',
                           'Inversa:  d_f = Tpp - 0,82051 t  ( = Tpp + 0,82051 (Tpr - Tpp) )',
                           'Ejemplo plena carga C1: Tpp 0,989, Tpr 0,915 -> d_f = 0,928 m ; entrar a tablas con Tm = 0,952 m']):
        txt(ms, s, 0.0, y0 - i * 0.32, 90 if i else 100, 'TEXTO')
    # marco y rotulo
    ms.add_lwpolyline([(-2000, -5100), (26500, -5100), (26500, 7600), (-2000, 7600)], close=True, dxfattribs={'layer': 'MARCO'})
    txt(ms, 'CUADERNILLO DE ESTABILIDAD C1 - PLANO 1: MARCAS DE CALADO, MARCA DE FRANCOBORDO Y TRANSPOSICION (PERFIL)', -1.8, 7.1, 130, 'TEXTO')
    txt(ms, 'Escala de plano 1:75 (A3 apaisado) | Unidades: m en cotas, dibujo en mm | Alumna: [completar] | Fecha: 2026-12-06 | Hoja 1/2', -1.8, -4.85, 90, 'TEXTO')
    txt(ms, 'Marca FB: propuesta unica a cada banda en x = 10,36 m (centro de L, OM 5/03 8.3-8.4); apartamiento de HSC 2.9.2.1 [NV: aprobacion Prefectura]. 29/71 completa [NV]', -1.8, -4.55, 80, 'TEXTO')
    d.saveas(path)

def hoja_aberturas(path):
    d, ms = nuevo(); perfil(ms, oz=0.0)
    # perfil: aberturas (z_inf)
    for r in D.ABER:
        x0, x1, z = D.fl(r['x0']), D.fl(r['x1']), D.fl(r['z_inf'])
        if math.isnan(z) or math.isnan(x0): continue
        ly = {'E': 'AB_E', 'W': 'AB_W', 'F': 'AB_F', 'N': 'AB_N'}.get(r['clase'], 'AB_FALTA')
        ms.add_lwpolyline([P(x0 - .04, z), P(x1 + .04, z), P(x1 + .04, z + .12), P(x0 - .04, z + .12)], close=True, dxfattribs={'layer': ly})
        txt(ms, r['id'], (x0 + x1) / 2, z + .2 + 0.18 * (hash(r['id']) % 4), 45, ly, rot=60)
    # tanques en perfil
    for t in D.TANQ:
        x0, x1, z0, z1 = D.fl(t['x0']), D.fl(t['x1']), D.fl(t['z0']), D.fl(t['z1'])
        ms.add_lwpolyline([P(x0, z0), P(x1, z0), P(x1, z1), P(x0, z1)], close=True, dxfattribs={'layer': 'TANQUES'})
        txt(ms, f"{t['Nro']} {t['id']}", x0 + .05, z0 + .05, 55, 'TANQUES')
    # planta (desplazada en z)
    OY = -7.2 * K
    xs = np.linspace(0, 20.3, 160); yd = np.array([float(c.hd(x)) for x in xs])
    ms.add_lwpolyline([(x * K, y * K + OY) for x, y in zip(xs, yd)], dxfattribs={'layer': 'CASCO'}); ms.add_lwpolyline([(x * K, -y * K + OY) for x, y in zip(xs, yd)], dxfattribs={'layer': 'CASCO'})
    ms.add_line((0, yd[0] * K + OY), (0, -yd[0] * K + OY), dxfattribs={'layer': 'CASCO'})
    ms.add_lwpolyline([(p[0] * K, p[1] * K + OY) for p in J['cabina']['planta_exterior']], close=True, dxfattribs={'layer': 'CASILLA'})
    for t in D.TANQ:
        x0, x1, y0, y1 = D.fl(t['x0']), D.fl(t['x1']), None, None
        yi = D.fl(t['y_int']); banda = t['banda']
        if banda == 'estribor': ya, yb = yi, D.fl(t['cy']) * 2 - yi
        elif banda == 'babor': ya, yb = -yi, -(D.fl(t['cy']) * -2 - yi)
        else: ya, yb = -0.3, 0.3
        if t['id'] in ('TAD', 'TAG', 'TAN'): ya, yb = (0.0, 1.0) if banda == 'estribor' else (-1.0, 0.0)
        ya, yb = min(ya, yb), max(ya, yb)
        ms.add_lwpolyline([(x0 * K, ya * K + OY), (x1 * K, ya * K + OY), (x1 * K, yb * K + OY), (x0 * K, yb * K + OY)], close=True, dxfattribs={'layer': 'TANQUES'})
        txt(ms, f"{t['Nro']} {t['id']}", x0 + .05, (ya + yb) / 2, 60, 'TANQUES', oz=OY)
    for r in D.ABER:
        x0, x1, y0, y1 = (D.fl(r[k]) for k in ('x0', 'x1', 'y0', 'y1'))
        if any(map(math.isnan, (x0, x1, y0, y1))): continue
        ly = {'E': 'AB_E', 'W': 'AB_W', 'F': 'AB_F', 'N': 'AB_N'}.get(r['clase'], 'AB_FALTA')
        ms.add_lwpolyline([((min(x0, x1) - .05) * K, (min(y0, y1) - .05) * K + OY), ((max(x0, x1) + .05) * K, (min(y0, y1) - .05) * K + OY), ((max(x0, x1) + .05) * K, (max(y0, y1) + .05) * K + OY), ((min(x0, x1) - .05) * K, (max(y0, y1) + .05) * K + OY)], close=True, dxfattribs={'layer': ly})
    txt(ms, 'PLANTA DE CUBIERTA (y + estribor)', 0.0, 3.3, 90, 'TEXTO', oz=OY); txt(ms, 'PERFIL', 0.0, 5.55, 90, 'TEXTO')
    # leyenda
    for i, (ly, s) in enumerate([('AB_E', 'tapa estanca con junta (E)'), ('AB_W', 'puerta/ventana estanca a la intemperie (W)'), ('AB_F', 'vidrio fijo (F)'), ('AB_N', 'no estanca: ventilacion/llenado (N)'), ('AB_FALTA', 'por definir (escoben, salida de gases)'), ('TANQUES', 'tanque (Nro y tipo en Tabla 2.1)')]):
        txt(ms, s, 13.5, -1.2 - i * .45, 70, ly, oz=0)
    ms.add_lwpolyline([(-2000, -11700), (26500, -11700), (26500, 7600), (-2000, 7600)], close=True, dxfattribs={'layer': 'MARCO'})
    txt(ms, 'CUADERNILLO DE ESTABILIDAD C1 - PLANO 2: ABERTURAS DE INUNDACION Y TANQUES (PERFIL Y PLANTA)', -1.8, 7.1, 130, 'TEXTO')
    txt(ms, 'Escala de plano 1:75 (A3 apaisado) | m | Angulos de inundacion: Tabla 5.1 | Alumna: [completar] | Hoja 2/2', -1.8, -11.5, 90, 'TEXTO')
    d.saveas(path)

def render(dxf, pdf, png):
    doc = ezdxf.readfile(dxf); fig = plt.figure(figsize=(16.5, 11.7)); ax = fig.add_axes([0, 0, 1, 1])
    ctx = RenderContext(doc)
    from ezdxf.addons.drawing.config import Configuration, BackgroundPolicy
    Frontend(ctx, MatplotlibBackend(ax), config=Configuration(background_policy=BackgroundPolicy.WHITE)).draw_layout(doc.modelspace())
    ax.set_facecolor('white'); fig.patch.set_facecolor('white')
    fig.savefig(pdf, dpi=200); fig.savefig(png, dpi=200); plt.close(fig)
    from PIL import Image, ImageChops
    im = Image.open(png).convert('RGB'); bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    if bb: im.crop((max(bb[0] - 10, 0), max(bb[1] - 10, 0), bb[2] + 10, bb[3] + 10)).save(png)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for nm, f in (('C1_01_marcado_francobordo', hoja_marcado), ('C1_02_aberturas_tanques', hoja_aberturas)):
        f(os.path.join(OUT, nm + '.dxf')); render(os.path.join(OUT, nm + '.dxf'), os.path.join(OUT, nm + '.pdf'), os.path.join(OUT, nm + '.png'))
    print('planos OK')
