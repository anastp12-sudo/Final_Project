#!/usr/bin/env python3
"""Planos C3_01 (plan de fondo), C3_02 (plan de cubierta), C3_05 (mamparo estanco BH3 #20): DXF + PDF + PNG en entregables/C3/planos/.
Datos: A4 c3_salida v14.1/v14.2 y casco.py / c3_200_arreglo.json (A3), solo lectura. Planta: proa a la derecha; estribor (+y) arriba. BH3: vista hacia proa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from c3_comun import *
from gen_secciones import tabla_miembros, base_pos
MM = 1000.0
BHX = {'BH1': 2.0, 'BH2': 5.5, 'BH3': 10.0, 'BH4': 14.0, 'BH5': 18.0}
XS = [i * 0.25 for i in range(0, 84)]

def contorno(h, f, layer, lw=None, lt=None):
    for lado in (1, -1):
        h.poly([(x * MM, lado * f(x) * MM) for x in XS if f(x) > 0.002] , layer, lw=lw, lt=lt)

def hoja_plano(nombre, titulo, pid, S=30, W=841, H=594, ox=-2300, oy=-12000):
    h = Hoja(nombre, W, H, S, titulo, pid, ox=ox, oy=oy)
    h.marco()
    return h

def cuadro_zonas(h, x0, y0, titulo, S):
    h.text((x0, y0 + 6 * S), titulo, 2.6, 'C3-TEXTO')
    enc = ['Zona', 'x [m]', 'fondo/costado/cubierta', 'long. fondo', 'long. costado', 'varenga', 'vagra fondo', 'cuaderna costado']
    filas = [[z['zona'], z['x_m'], f"{z['fondo_mm']}/{z['costado_mm']}/{z['cubierta_mm']}", z['long_fondo'], z['long_costado'], z['varenga'], z['vagra_fondo'], z['cuaderna_costado']] for z in ZONAS]
    return tabla_miembros(h, x0, y0, filas, enc, [10, 17, 34, 25, 22, 25, 25, 27], hh=1.9, dy=5.2)

def plan_fondo():
    S = 30
    h = hoja_plano('A1', 'Plan de fondo — estructura, C3 v14.2', 'C3_01', S)
    # contorno
    contorno(h, hc, 'C3-CASCO', lw=60)
    contorno(h, hd, 'C3-CASCO', lw=25, lt='DASHED')
    h.line((-400, 0), (XTOP * MM + 400, 0), 'C3-EJES', lt='CENTER')
    h.line((0, -hd(0) * MM), (0, hd(0) * MM), 'C3-CASCO', lw=60)
    # zonas
    for k, (a, b) in ZX.items():
        h.line((a * MM, -3350), (a * MM, 3350), 'C3-NIVELES', lt='DASHED')
        h.text(((a + b) / 2 * MM, 3330), f'{k}', 2.6, 'C3-NIVELES', 'C')
    # cuadernas
    for n, x, tipo, mamp in FR:
        y = hc(x) if x < XTOP - 0.05 else 0
        if y < 0.05: continue
        if tipo == 'BH':
            h.line((x * MM, -y * MM), (x * MM, y * MM), 'C3-MAMPAROS', lw=70)
            h.text((x * MM, -y * MM - 230), mamp, 2.4, 'C3-MAMPAROS', 'C')
        elif tipo == 'BU':
            h.line((x * MM, -y * MM), (x * MM, y * MM), 'C3-VARENGAS-VAGRAS', lw=45)
        elif tipo == 'VL':
            h.line((x * MM, -y * MM), (x * MM, y * MM), 'C3-VARENGAS-VAGRAS', lw=30, lt='DASHED')
        else:
            h.line((x * MM, -y * MM), (x * MM, y * MM), 'C3-CUADERNAS', lw=18)
        lab = f'#{n:g}'.replace('.', ',')
        h.text((x * MM, min(y * MM + 160, 3000)), lab, 1.7, 'C3-NUMERACION', 'C', rot=90)
    # longitudinales de fondo y quillote
    h.line((0, 0), (XTOP * MM, 0), 'C3-VARENGAS-VAGRAS', lw=50)
    for L in LONG:
        if L['grupo'] != 'fondo': continue
        for lado in (1, -1):
            xs = [L['x0'] + i * 0.25 for i in range(int((L['x1'] - L['x0']) / 0.25) + 1)]
            xs = [x for x in xs if hc(x) > L['y'] + 0.15] or []
            if len(xs) < 2: continue
            if L['bed']:
                a, b = max(5.5, xs[0]), min(10.0, xs[-1])
                h.line((xs[0] * MM, lado * L['y'] * MM), (a * MM, lado * L['y'] * MM), 'C3-LONGITUDINALES', lw=18)
                h.line((a * MM, lado * L['y'] * MM), (b * MM, lado * L['y'] * MM), 'C3-BANCADAS', lw=60)
                h.line((b * MM, lado * L['y'] * MM), (xs[-1] * MM, lado * L['y'] * MM), 'C3-LONGITUDINALES', lw=18)
            else:
                h.line((xs[0] * MM, lado * L['y'] * MM), (xs[-1] * MM, lado * L['y'] * MM), 'C3-LONGITUDINALES', lw=18)
    for L in LONG:
        if L['grupo'] == 'fondo':
            h.text((-120, L['y'] * MM), f"{L['id']} y {fm(L['y']*MM)}", 1.7, 'C3-LONGITUDINALES', 'R')
    # equipos y apoyos
    for lado in (1, -1):
        m = ARR['sala_maquinas']['motores'][0]
        h.poly([(m['x0'] * MM, lado * m['y0'] * MM), (m['x1'] * MM, lado * m['y0'] * MM), (m['x1'] * MM, lado * m['y1'] * MM), (m['x0'] * MM, lado * m['y1'] * MM)], 'C3-EQUIPOS', True, lt='DASHED')
        h.text(((m['x0'] + m['x1']) / 2 * MM, lado * (m['y0'] + m['y1']) / 2 * MM), 'MOTOR D16 MH + ZF 2050 A', 1.9, 'C3-EQUIPOS', 'C')
        h.line((1.3 * MM, lado * 1100), (6.5 * MM, lado * 1100), 'C3-EJES', lt='CENTER')
        h.circ((ARR3['bocina']['x'] * MM, lado * 1100), 70, 'C3-EJES'); h.circ((ARR3['arbotante']['x'] * MM, lado * 1100), 90, 'C3-EJES')
        # tunel (silueta en planta)
        h.poly([(0, lado * 650), (2995, lado * 650), (2995, lado * 1550), (0, lado * 1550)], 'C3-TUNEL', True, lt='DASHED')
        # tanque
        t = [q for q in ARR['tanques'] if q.get('signo_banda') == lado][:1]
        for q in t:
            yo = min(q['y_exterior_max'], hc(q['x0']) - 0.0)
            h.poly([(q['x0'] * MM, lado * q['y_interior'] * MM), (q['x1'] * MM, lado * q['y_interior'] * MM), (q['x1'] * MM, lado * min(hc(q['x1']) - 0.05, q['y_exterior_max']) * MM), (q['x0'] * MM, lado * min(hc(q['x0']) - 0.05, q['y_exterior_max']) * MM)], 'C3-TANQUES', True, lt='DASHED')
            h.text(((q['x0'] + q['x1']) / 2 * MM, lado * 2400), 'TF tanque integral (pared 7 mm)', 1.8, 'C3-TANQUES', 'C')
    h.text((ARR3['bocina']['x'] * MM, 1350), 'bocina x 3,66 (VL #8)', 1.8, 'C3-EJES', 'C')
    h.text((ARR3['arbotante']['x'] * MM, 1380), 'arbotante x 1,875', 1.8, 'C3-EJES', 'C')
    h.text((1000, 1700), 'túnel T6 (planta)', 1.8, 'C3-TUNEL', 'C')
    h.text((7750, 130), 'bancadas: vagras y ±650 y ±1 550 (alma 8 + ala 100x10)', 1.8, 'C3-BANCADAS', 'C')
    h.text((7750, -130), 'sobre varengas BU #12-#18 (c/1 000) · BH2–BH3', 1.8, 'C3-BANCADAS', 'C')
    h.text((19000, 600), 'PROA →', 3.0, 'C3-TEXTO'); h.text((-1300, 600), '← POPA', 3.0, 'C3-TEXTO')
    # cotas: entre mamparos y paso de cuadernas, cadena y de longitudinales
    xb = [0.0, 2.0, 5.5, 10.0, 14.0, 18.0, XTOP]
    for a, b in zip(xb[:-1], xb[1:]):
        h.dim_h((a * MM, -3350), (b * MM, -3350), -3850, fm((b - a) * MM), h=2.2)
    h.text((XTOP * MM + 200, -3850), 'entre mamparos [mm]', 1.9, 'C3-COTAS')
    seg = [(0, 2, 500, 'paso 500'), (2, 14, 1000, 'paso 1 000 (500 junto a BH2; #3,5 y #8 locales)'), (14, 18, 500, 'paso 500 (slamming)'), (18, XTOP, 500, 'paso 500 (pique)')]
    for a, b, p, t in seg:
        h.dim_h((a * MM, -3350), (b * MM, -3350), -3480, t, h=1.9)
    ys = [0, 0.30, 0.65, 0.90, 1.20, 1.55, 1.80, 2.10, 2.40]
    for a, b in zip(ys[:-1], ys[1:]):
        h.dim_v((-1100, a * MM), (-1100, b * MM), -1500, fm((b - a) * MM), h=1.8, left=True)
    h.dim_v((-1100, 0), (-1100, hc(0) * MM), -1900, f'semimanga al pantoque en el espejo {fm(hc(0)*MM)}', h=1.8, left=True)
    # cuadro
    yb = cuadro_zonas(h, 8000, -4600, 'ESCANTILLONES POR ZONA (mm; 5083-H116 chapas; perfiles T armadas 5083 y L/FB 6082-T6) — ABS HSC 2013 Part 3', S)
    h.mtext((-2000, -4300), [
        'MIEMBRO QUE FIJA LA LUZ DE CARGA (consigna 7.2):',
        '· chapa de fondo/costado/cubierta: separación s de longitudinales (fondo 0,31–0,36 m; costado 0,45–0,61; cubierta 0,40) y l = cuadernas (1,0 / 0,5 m)',
        '· longitudinales: luz = distancia entre cuadernas/varengas (1,0 / 0,5 m); NO la fijan los mamparos (los atraviesan con collar)',
        '· varenga (piso): vagras de fondo y 0,65 / 1,55 (tramo mayor 1,24 m); vagra de fondo y bancada: BU c/1,0 m (0,5 m junto a BH)',
        '· bancada: vagras sobre BU #12–#18 entre BH2 y BH3 (4,5 m); varengas E3 discontinuas bajo el cárter (huelgo ≥ 50 mm)',
        '· numeración: #n con x = 0,5 n m desde el espejo; BH1–BH5 = #4, #11, #20, #28, #36; BU = bulárcama reforzada (#2, #12, #14, #16, #18);',
        '  VL = varenga local (#3,5 pie del arbotante; #8 pasacasco del eje, abertura + collar + bocina tubular)',
        'Soldadura: DC filete w 3,5 mm (a 2,5) en general; bancada w 5,5 (a 3,85); ver cuaderno C3 (U1–U24).'], h=2.0)
    h.simbologia(8000, yb - 8 * S, ['línea gruesa: pantoque (chine); trazos: trancanil', 'verde: cuaderna ordinaria (c/0,5–1,0 m)', 'rojo grueso: bulárcama BU; rojo trazos: VL', 'violeta grueso: mamparo estanco BHn',
                                      'azul: longitudinal de fondo LFn; naranja: vagra de bancada', 'quillote (vagra central) y = 0: continuo #0–#36', 'trazos gris: motor/ZF; marrón: túnel', 'cotas en mm; vista desde arriba, proa a la derecha'], w=110)
    h.text((-2000, 3800), 'PLAN DE FONDO — cuadernas numeradas, longitudinales, vagras, varengas, mamparos (vista desde arriba, proa a la derecha, estribor arriba)', 3.4, 'C3-TEXTO')
    h.guardar(os.path.join(OUT_PL, 'C3_01_plan_de_fondo'), dpi=130)

def plan_cubierta():
    S = 30
    h = hoja_plano('A1', 'Plan de cubierta — estructura, C3 v14.2', 'C3_02', S)
    contorno(h, hd, 'C3-CASCO', lw=60)
    h.line((-400, 0), (XTOP * MM + 400, 0), 'C3-EJES', lt='CENTER')
    h.line((0, -hd(0) * MM), (0, hd(0) * MM), 'C3-CASCO', lw=60)
    for k, (a, b) in ZX.items():
        h.line((a * MM, -3350), (a * MM, 3350), 'C3-NIVELES', lt='DASHED'); h.text(((a + b) / 2 * MM, 3330), k, 2.6, 'C3-NIVELES', 'C')
    for n, x, tipo, mamp in FR:
        y = hd(x)
        if y < 0.05 or tipo == 'VL' and x < 3: continue
        lay = 'C3-MAMPAROS' if tipo == 'BH' else 'C3-CUADERNAS'
        h.line((x * MM, -y * MM), (x * MM, y * MM), lay, lw=70 if tipo == 'BH' else 18)
        h.text((x * MM, min(y * MM + 160, 3050)), f'#{n:g}'.replace('.', ','), 1.7, 'C3-NUMERACION', 'C', rot=90)
        if tipo == 'BH': h.text((x * MM, -y * MM - 230), mamp, 2.4, 'C3-MAMPAROS', 'C')
    for L in LONG:
        if L['grupo'] != 'cubierta': continue
        for lado in (1, -1):
            xs = [L['x0'] + i * 0.25 for i in range(int((L['x1'] - L['x0']) / 0.25) + 1)]
            xs = [x for x in xs if hd(x) > L['y'] + 0.1]
            if len(xs) < 2: continue
            h.line((xs[0] * MM, lado * L['y'] * MM), (xs[-1] * MM, lado * L['y'] * MM), 'C3-LONGITUDINALES', lw=18)
        h.text((-120, L['y'] * MM), f"{L['id']} y {fm(L['y']*MM)}", 1.7, 'C3-LONGITUDINALES', 'R')
    # vagras de cubierta y +-1,6
    tr = [(2.0, 5.5, 'T250x8+120x6'), (5.5, 10.0, 'T300x8+100x12'), (10.0, 14.0, 'T250x8+100x12'), (14.0, 18.0, 'T250x8+150x6')]
    for a, b, p in tr:
        for lado in (1, -1):
            h.line((a * MM, lado * 1600), (b * MM, lado * 1600), 'C3-VARENGAS-VAGRAS', lw=70)
        h.text(((a + b) / 2 * MM, 1760), f'vagra de cubierta y ±1 600: {p}', 1.8, 'C3-VARENGAS-VAGRAS', 'C')
        h.text(((a + b) / 2 * MM, 1930), f'luz {fm((b-a)*MM)}', 1.8, 'C3-COTAS', 'C')
    # escotilla de motores, vagras, cancamos
    for lado in (1, -1):
        h.poly([(5620, lado * 450), (7500, lado * 450), (7500, lado * 1750), (5620, lado * 1750)], 'C3-BANCADAS', True, lw=45)
        for y in (450, 1750): h.line((5620, lado * y), (7500, lado * y), 'C3-BANCADAS', lw=60)
        h.poly([(5800, lado * 520), (7300, lado * 520), (7300, lado * 1680), (5800, lado * 1680)], 'C3-BANCADAS', True, lt='DASHED', lw=18)
        for xc in (6000, 7000):
            h.circ((xc, lado * 1100), 90, 'C3-BANCADAS', lw=45); h.line((xc, lado * 450), (xc, lado * 1750), 'C3-BANCADAS', lw=45, lt='DASHED')
    h.text((6560, 2150), 'escotilla de motor 1 880 x 1 300 (x 5,62–7,50)', 1.9, 'C3-BANCADAS', 'C')
    h.text((6560, 2330), 'vagras de escotilla y 450 / 1 750: T200x6+80x8', 1.9, 'C3-BANCADAS', 'C')
    h.text((6560, 2510), 'vigas de izado desmontables I224 (alma 200x6 + 2 alas 80x12) y cáncamos en #12 / #14 (y ±1 100), SWL ≥ 2,5 t', 1.9, 'C3-BANCADAS', 'C')
    h.text((6560, 2690), 'carga de cálculo 24,5 x (1 + 0,5 · 2,496) = 55,1 kN por cáncamo; orejeta: base 150 mm', 1.9, 'C3-BANCADAS', 'C')
    # casilla
    cab = ARR['cabina']['planta_exterior']
    h.poly([(p[0] * MM, p[1] * MM) for p in cab], 'C3-EQUIPOS', True, lw=45, lt='DASHED')
    h.text((10300, 0), 'CASILLA (x 7,5–13,0): baos centrales T200x6+70x8 SIN puntales, luz 3 200', 2.0, 'C3-EQUIPOS', 'C')
    h.text((10300, -230), '(apoyan en vagras y ±1 600; transmiten 111 kN por lado a BH2/BH3, primarios verticales)', 1.8, 'C3-EQUIPOS', 'C')
    h.text((19000, 600), 'PROA →', 3.0, 'C3-TEXTO'); h.text((-1300, 600), '← POPA', 3.0, 'C3-TEXTO')
    xb = [0.0, 2.0, 5.5, 10.0, 14.0, 18.0, XTOP]
    for a, b in zip(xb[:-1], xb[1:]):
        h.dim_h((a * MM, -3350), (b * MM, -3350), -3850, fm((b - a) * MM), h=2.2)
    for a, b, p, t in [(0, 2, 500, 'paso 500'), (2, 14, 1000, 'paso 1 000 (baos = cuadernas)'), (14, XTOP, 500, 'paso 500')]:
        h.dim_h((a * MM, -3350), (b * MM, -3350), -3480, t, h=1.9)
    for a, b in zip([0, .4, .8, 1.2, 1.6, 2.0, 2.4, 2.8], [.4, .8, 1.2, 1.6, 2.0, 2.4, 2.8, hd(7)]):
        h.dim_v((-1100, a * MM), (-1100, b * MM), -1500, fm((b - a) * MM), h=1.8, left=True)
    rows = [[z['zona'], z['x_m'], z['cubierta_mm'], z['long_cubierta'], z['bao_lateral'], z['bao_central_3,2m']] for z in ZONAS]
    yb = tabla_miembros(h, 8000, -4600, rows, ['Zona', 'x [m]', 'chapa cubierta [mm]', 'long. cubierta (c/400)', 'bao lateral (ℓ 1 500)', 'bao central (ℓ 3 200)'], [10, 17, 32, 38, 38, 38], hh=1.9, dy=5.2)
    h.text((8000, -4600 + 6 * S), 'ESCANTILLONES DE CUBIERTA POR ZONA (5083-H116 chapa; L/FB 6082-T6; T armadas 5083)', 2.6, 'C3-TEXTO')
    h.mtext((-2000, -4300), [
        'MIEMBRO QUE FIJA LA LUZ DE CARGA (consigna 7.2):',
        '· chapa de cubierta: s = 0,40 m (long. c/400) y l = baos/cuadernas (1,0 / 0,5 m); 6 mm lo fija el pandeo de viga casco (3-2-3/1.5.1)',
        '· longitudinal de cubierta: luz = distancia entre baos (1,0 / 0,5 m)',
        '· bao lateral: costado – vagra de cubierta y ±1 600 (1,5 m); bao central: vagras y ±1 600 (3,2 m, sin puntales)',
        '· vagra de cubierta y ±1 600: mamparos estancos adyacentes (3,5 / 4,5 / 4,0 / 4,0 m); apoya en primarios verticales de BH2…BH4',
        '· vagras de escotilla y 0,45 / 1,75: BH2 – frente de casilla (2,0 m); viga de izado: 1,30 m entre vagras de escotilla',
        'Soldadura: baos y long. de cubierta: intermitente escalonado ℓ 65 – s 130 (w 3,5), DC en extremos y cruces; vagras DC w 3,5 (U11, U12).'], h=2.0)
    h.simbologia(8000, yb - 8 * S, ['línea gruesa: trancanil/borda (cubierta)', 'verde: bao/cuadernas; azul: long. de cubierta LCn', 'rojo grueso: vagra de cubierta y ±1,6', 'naranja: escotilla, vagras de escotilla, izado',
                                      'violeta grueso: mamparo estanco', 'trazos gris: casilla', 'cotas en mm; vista desde arriba, proa a la derecha'], w=110)
    h.text((-2000, 3800), 'PLAN DE CUBIERTA — baos, longitudinales, vagras, escotilla y izado (vista desde arriba, proa a la derecha, estribor arriba)', 3.4, 'C3-TEXTO')
    h.guardar(os.path.join(OUT_PL, 'C3_02_plan_de_cubierta'), dpi=130)

def mamparo_BH3():
    x = 10.0; S = 20
    h = Hoja('A2', 594, 420, S, 'Mamparo estanco BH3 — cuaderna #20 (x 10,00 m) — vista hacia proa', 'C3_05', ox=-6800, oy=-1500)
    h.marco()
    cx = -2900
    P = lambda y, z: (cx + y * MM, z * MM)
    # contorno del mamparo (chapa)
    pts = [P(-hd(x), zd(x)), P(-hc(x), zc(x)), P(0, zk(x)), P(hc(x), zc(x)), P(hd(x), zd(x)), P(0, zd(x) + cb(x))]
    h.poly(pts, 'C3-MAMPAROS', True, lw=70)
    h.line((cx, -250), (cx, 3900), 'C3-EJES', lt='CENTER'); h.text((cx + 40, 3950), 'CL', 2.4, 'C3-EJES')
    ztr = 1.46
    def zbase(y): return base_pos(x, y) if abs(y) <= hc(x) else zc(x) + (zd(x) - zc(x)) * (abs(y) - hc(x)) / (hd(x) - hc(x))
    def zdeck(y): return zd(x) + cb(x) * (1 - abs(y) / hd(x))
    def ysup(y): return y
    # refuerzos verticales c/400
    k = 0
    for i in range(-7, 8):
        y = i * 0.4
        if abs(y) > hc(x) - 0.05: continue
        zb = zbase(y); zt = zdeck(y)
        if abs(abs(y) - 0.65) < 0.2 or abs(abs(y) - 1.55) < 0.2: pass
        h.line(P(y, zb), P(y, ztr), 'C3-LONGITUDINALES', lw=25); h.line(P(y, ztr), P(y, zt), 'C3-LONGITUDINALES', lw=18, lt='DASHED')
    # primarios verticales
    for lado in (1, -1):
        for yy, pf, wf in ((0.65, 'T160x6+60x6', 60), (1.55, 'T180x6+70x8', 70)):
            zb = zbase(yy); zt = zdeck(yy)
            h.poly([(P(lado * yy, zb)[0] - wf / 2, zb * MM), (P(lado * yy, zb)[0] + wf / 2, zb * MM), (P(lado * yy, zt)[0] + wf / 2, zt * MM), (P(lado * yy, zt)[0] - wf / 2, zt * MM)], 'C3-VARENGAS-VAGRAS', True, lw=50)
    # trabe horizontal
    ymax = hc(x)
    h.line(P(-ymax + 0.1, ztr), P(ymax - 0.1, ztr), 'C3-BANCADAS', lw=60)
    h.text(P(0, ztr + 0.07), 'trabe horizontal T80x4+40x5 a z 1 460 (luz 1 300 entre primarios)', 2.2, 'C3-BANCADAS', 'C')
    # extremos de vagras de bancada
    for lado in (1, -1):
        for yy in (0.65, 1.55):
            zb = zbase(yy); zt = 0.63 if yy < 1 else 0.79
            h.poly([(P(lado * yy, zb)[0] - 4, zb * MM), (P(lado * yy, zb)[0] - 50, zb * MM + 0), (P(lado * yy, zb)[0] - 50, zt * MM), (P(lado * yy, zb)[0] + 50, zt * MM), (P(lado * yy, zb)[0] + 50, zb * MM)], 'C3-BANCADAS', False, lw=25)
    # cotas
    yy = [i * 0.4 for i in range(0, 6)]
    for a, b in zip(yy[:-1], yy[1:]):
        h.dim_h((cx + a * MM, zbase(a) * MM), (cx + b * MM, zbase(b) * MM), -330, '400', h=2.0)
    h.dim_h((cx + 2.0 * MM, zbase(2.0) * MM), (cx + hc(x) * MM, zc(x) * MM), -330, fm((hc(x) - 2.0) * MM), h=2.0)
    h.dim_h((cx, 0), (cx + 0.65 * MM, 0), -650, '650 (primario int.)', h=2.0); h.dim_h((cx + 0.65 * MM, 0), (cx + 1.55 * MM, 0), -650, '900', h=2.0)
    h.dim_h((cx + 1.55 * MM, 0), (cx + hc(x) * MM, 0), -650, fm((hc(x) - 1.55) * MM), h=2.0)
    h.dim_h((cx, 0), (cx + hc(x) * MM, 0), -950, f'semimanga al pantoque {fm(hc(x)*MM)}', h=2.2)
    h.dim_h((cx, 0), (cx + hd(x) * MM, 0), -1200, f'semimanga en cubierta {fm(hd(x)*MM)}', h=2.2)
    xr = cx + hd(x) * MM + 350
    h.dim_v((cx + hd(x) * MM, 0), (cx + hd(x) * MM, zd(x) * MM), xr, f'puntal al trancanil {fm(zd(x)*1000)}', h=2.2)
    h.dim_v((cx + hd(x) * MM, 0), (cx + hd(x) * MM, ztr * MM), xr + 260, 'trabe z 1 460', h=2.0)
    h.text(P(0, zk(x) - 0.12), f'quilla z {fm(zk(x)*1000)}', 2.0, 'C3-COTAS', 'C')
    h.line(P(-3.3, 0), P(3.3, 0), 'C3-NIVELES', lt='DASHED'); h.text(P(3.35, 0), 'LB z = 0', 2.0, 'C3-NIVELES')
    # consigna 8: uniones del enchapado del mamparo (juntas de chapa a tope) y de los miembros
    from c3_uniones import marca, junta, tabla_marcas, perfil_tipo
    yj = 0.9; junta(h, P(yj, 0.5 * (zbase(yj) + ztr)), None, (0, 1), 260); marca(h, P(yj, 0.5 * (zbase(yj) + ztr)), 1, (230, 120))
    zj = 1.9; junta(h, P(-0.25, zj), None, (1, 0), 300); marca(h, P(0.0, zj), 2, (0, 230))
    marca(h, P(hc(x), zc(x)), 3, (230, -200)); marca(h, P(hd(x), zd(x)), 4, (260, 150))
    marca(h, P(-1.2, zbase(1.2) + 0.05), 5, (-260, 200)); marca(h, P(1.0, ztr), 6, (250, 220)); marca(h, P(-1.55, 1.1), 7, (-260, 0))
    h.text(P(-3.1, 2.0), 'chapa del mamparo t = 5 mm (juntas J1, J2 a tope; ancho de plancha según proveedor)', 2.0, 'C3-COTAS', 'L')
    filas = [(1, 'junta vertical a tope de chapa del mamparo', 'U21', 'D8'), (2, 'junta horizontal a tope de chapa del mamparo', 'U21', 'D8'),
             (3, 'mamparo al forro en el pantoque (perímetro)', 'U14', 'D7'), (4, 'mamparo a cubierta/trancanil (perímetro)', 'U14', 'D7'),
             (5, 'refuerzo vertical a chapa del mamparo', 'U13', 'D7'), (6, 'trabe horizontal a chapa (extremos DC, 1.11.2)', 'U9', 'D5'), (7, 'primario vertical a chapa', 'U13', 'D7')]
    tabla_marcas(h, -6500, 6500, filas, 'UNIONES DEL ENCHAPADO Y DE LOS MIEMBROS DE BH3 (marcas J; detalles D en C3_07; w en mm, a = 0,7 w)')
    perfil_tipo(h, -5200, 4300, 'T80x4+40x5', 'trabe BH3', 3.0)
    h.text((900, 6950), 'BH3 — MAMPARO ESTANCO · CUADERNA #20 · x = 10,00 m · cara de popa, VISTA HACIA PROA · zona E3/E4', 3.4, 'C3-TEXTO')
    ref = ['CHAPA 5 mm 5083-H116 (0,012 s = 4,80 mm rige; p 23,7 kPa, h = 2,42 m; 3-2-2/9.3, 3-2-3/1.3)', 'refuerzos verticales inferiores L60x40x4 c/400 (z base – 1 460), ℓ 1 429', 'refuerzos superiores FB30x5 c/400 (z 1 460 – cubierta), ℓ 993',
           'trabe horizontal T80x4+40x5 a z 1 460 (SM 22,5 cm3; luz 1 500 sin primarios +8,0 %, 1 300 con primarios +43 %)', 'primarios verticales: y ±1 550 T180x6+70x8 (111 kN axial) · y ±650 T160x6+60x6 · ℓ 2 423',
           'apoyo de las 4 vagras de bancada (y ±650, ±1 550; alma 8 + ala 100x10) alineadas con BU #18 – BH3', 'vagras de cubierta y ±1 600 BH2–BH3 y BH3–BH4 apoyan en los primarios (reacción 111 kN por lado)',
           'soldadura: chapa–forro DC w 3,5 (U14); refuerzos–chapa DC w 3,5 (U13); prueba 3-7-1 Tabla 1 ítem 11a']
    for i, t in enumerate(ref): h.text((900, 6600 - i * 2.9 * S), t, 2.2, 'C3-TEXTO')
    NOM = ['chapa 5 mm', 'refuerzo inferior', 'refuerzo superior', 'trabe (l 1,50 sin primarios)', 'trabe (l 1,30 con primarios)', 'primario ext. y ±1,55', 'primario int. y ±0,65']
    rows = [[NOM[k], r['adoptado'], r['requerido'], r['margen'], r['s_mm'] + '/' + r['l_mm']] for k, r in enumerate(rd(os.path.join(A4, 'c3_cierre_BH3.csv')))]
    rows[3][1] = 'T80x4+40x5'; rows[4][1] = 'T80x4+40x5'; rows[4][3] = '+43 %'  # canonico v14.2
    yb = tabla_miembros(h, 900, 3900, rows, ['Miembro', 'Escantillón', 'Requerido', 'Margen', 's / ℓ [mm]'], [60, 48, 52, 14, 22], hh=1.9, dy=7.2)
    h.text((900, 3900 + 6 * S), 'Verificación ABS HSC 2013 Part 3 en BH3 (v14.2)', 2.8, 'C3-TEXTO')
    h.simbologia(900, yb - 5 * S, ['línea gruesa violeta: chapa del mamparo (contorno)', 'azul: refuerzo vertical (llena = L, trazos = FB)', 'rojo: primario vertical T (ancho de ala a escala)', 'naranja: trabe y apoyos de bancada', 'cotas en mm; vista hacia proa, estribor a la derecha'], w=110)
    h.guardar(os.path.join(OUT_PL, 'C3_05_mamparo_estanco_BH3_cuaderna20'))

if __name__ == '__main__':
    os.makedirs(OUT_PL, exist_ok=True)
    plan_fondo(); plan_cubierta(); mamparo_BH3(); print('planos generales OK')
