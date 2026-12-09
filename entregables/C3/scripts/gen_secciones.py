#!/usr/bin/env python3
"""Planos C3_03 (S1 #14), C3_04 (S2 #30), C3_05 (BH3 #20), C3_06 (tunel): DXF + PDF + PNG en entregables/C3/planos/.
Datos: A4 c3_salida v14.1 y casco.py (A3, solo lectura). Vista HACIA PROA (estribor a la derecha). Coordenadas de dibujo: (y_buque, z_buque) en mm."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from c3_comun import *
from c3_uniones import marca, junta, tabla_marcas, perfil_tipo, lerp
MM = 1000.0
def P(y, z): return (y * MM, z * MM)

def forro(h, x, lado):
    """puntos del semicasco (lado=+1 estribor) en mm: quilla, pantoque, trancanil, centro de cubierta"""
    return dict(k=P(0, zk(x)), c=P(lado * hc(x), zc(x)), d=P(lado * hd(x), zd(x)), m=P(0, zd(x) + cb(x)))

def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); return (dx / L, dy / L), L

def base_pos(x, y):
    """z del forro de fondo a |y| (lineal quilla-pantoque) [m]"""
    return zk(x) + (zc(x) - zk(x)) * min(abs(y), hc(x)) / hc(x)

def casco_seccion(h, x):
    for lado in (1, -1):
        f = forro(h, x, lado)
        h.poly([f['k'], f['c'], f['d'], f['m']], 'C3-CASCO', lw=60)
    h.line(P(-hd(x), zd(x)), P(hd(x), zd(x)), 'C3-NIVELES', lt='DASHED') if False else None

def estructura_comun(h, x, z_sec, perf, bed=True, bancada=None, sec='S1'):
    """longitudinales, cuadernas, varengas, baos. perf = dict de perfiles de la zona"""
    tags = []
    for lado in (1, -1):
        f = forro(h, x, lado)
        # --- longitudinales de fondo
        t_b, L_b = unit(f['k'], f['c']); n_b = (-t_b[1] * lado * lado if False else None, None)
        tb = (lado * t_b[0] if False else t_b[0], t_b[1])
        nb = (-tb[1], tb[0]) if lado == 1 else (-tb[1], tb[0])   # normal hacia arriba/adentro (ver abajo)
        # orientacion: para lado=+1, t=(dy,dz) con dy>0,dz>0; normal interior (hacia +z) = (-dz, dy)
        # para lado=-1, t=(-dy,dz) (de quilla a pantoque a la izquierda): normal interior hacia +z = (-dz,-dy) -> invertimos
        if lado == -1: nb = (-nb[0], -nb[1]); nb = (nb[0], nb[1])
        # asegurar nb[1] > 0
        if nb[1] < 0: nb = (-nb[0], -nb[1])
        for L in LONG:
            if L['grupo'] != 'fondo' or not (L['x0'] - 1e-9 <= x <= L['x1'] + 1e-9) or L['bed']: continue
            y = L['y']; z = base_pos(x, y)
            h.stiff(P(lado * y, z), t_b, nb, perf['long_fondo'], 'C3-LONGITUDINALES')
        # --- longitudinales de costado
        t_s, L_s = unit(f['c'], f['d']); ns = (-t_s[1], t_s[0])
        if ns[0] * lado > 0: ns = (-ns[0], -ns[1])    # hacia adentro (hacia crujia)
        for j in (1, 2, 3):
            p = (f['c'][0] + (f['d'][0] - f['c'][0]) * j / 4, f['c'][1] + (f['d'][1] - f['c'][1]) * j / 4)
            h.stiff(p, t_s, ns, perf['long_costado'], 'C3-LONGITUDINALES')
        # --- longitudinales de cubierta
        for L in LONG:
            if L['grupo'] != 'cubierta' or not (L['x0'] - 1e-9 <= x <= L['x1'] + 1e-9): continue
            y = L['y']
            if y > hd(x) - 0.1: continue
            z = zd(x) + cb(x) * (1 - y / hd(x))
            if sec == 'S1' and (0.45 < y < 1.75): continue
            if sec == 'S1' and abs(y - 1.6) < 1e-6: continue
            if abs(y - 1.6) < 1e-6 and sec == 'S2': continue
            h.stiff(P(lado * y, z), (lado, 0), (0, -1), perf['long_cubierta'], 'C3-LONGITUDINALES')
    return tags

def tira(h, p0, p1, nrm, alto, layer='C3-CUADERNAS', ticks=True, dash=False):
    """alma de miembro transversal dibujada como tira de ancho 'alto' (mm) desde la linea p0-p1 hacia nrm (unitario)"""
    q0 = (p0[0] + nrm[0] * alto, p0[1] + nrm[1] * alto); q1 = (p1[0] + nrm[0] * alto, p1[1] + nrm[1] * alto)
    h.line(q0, q1, layer, lt='DASHED' if dash else None)
    if ticks: h.line(p0, q0, layer); h.line(p1, q1, layer)

def circ_num(h, p, n, col=1):
    h.circ(p, h.pm(2.6), 'C3-SIMBOLOS'); h.text(p, str(n), 2.4, 'C3-SIMBOLOS', 'C')

def tabla_miembros(h, x0, y0, filas, enc, anchos, hh=2.3, dy=4.6):
    """tabla de texto en el dibujo (coordenadas modelo); anchos en mm papel"""
    S = h.S; xs = [x0]
    for a in anchos: xs.append(xs[-1] + a * S)
    ytop = y0; nrow = len(filas) + 1
    h.poly([(xs[0], ytop), (xs[-1], ytop), (xs[-1], ytop - nrow * dy * S), (xs[0], ytop - nrow * dy * S)], 'C3-SIMBOLOS', True)
    for k in range(1, nrow): h.line((xs[0], ytop - k * dy * S), (xs[-1], ytop - k * dy * S), 'C3-SIMBOLOS')
    for xv in xs[1:-1]: h.line((xv, ytop), (xv, ytop - nrow * dy * S), 'C3-SIMBOLOS')
    for i, t in enumerate(enc): h.text((xs[i] + 1 * S, ytop - dy * S / 2), t, hh, 'C3-SIMBOLOS')
    for r, fila in enumerate(filas):
        for i, t in enumerate(fila): h.text((xs[i] + 1 * S, ytop - (r + 1.5) * dy * S), str(t), hh, 'C3-SIMBOLOS')
    return ytop - nrow * dy * S

def fila_sec(csvname, clases):
    rows = rd(os.path.join(A4, csvname)); out = []
    for c in clases:
        for r in rows:
            if r['miembro'] == c: out.append(r)
    return rows

def luz_corta(miembro, l_mm, zona):
    l = f"{int(l_mm)} mm"; m = miembro.lower()
    if m.startswith('chapa'): return 'lado menor s (separación de refuerzos)'
    if m.startswith('long. fondo'): return f'cuadernas, ℓ {l}'
    if m.startswith('long. costado'): return f'cuadernas, ℓ {l}'
    if m.startswith('long. cubierta'): return f'cuadernas o baos, ℓ {l}'
    if m.startswith('varenga'): return f'vagras de fondo y 0,65/1,55, ℓ {l}'
    if m.startswith('vagra'): return f'cuadernas (BU en {zona}), ℓ {l}'
    if m.startswith('cuaderna'): return f'pantoque y trancanil/bao, ℓ {l}'
    if m.startswith('bao lateral'): return f'costado y vagra cub. y 1,6, ℓ {l}'
    if m.startswith('bao central'): return f'vagras cub. y ±1,6, sin puntales, ℓ {l}'
    return ''

def resumen_sec(csvname, zonaid=''):
    rows = rd(os.path.join(A4, csvname)); out = []
    for r in rows:
        det = r['verificacion_y_miembro_que_fija_la_luz']
        fija = ''
        m = re.search(r'fija la luz: ([^;]+)', det)
        if m: fija = m.group(1)
        m2 = re.search(r'SM_req ([\d.]+) <= SM_prov ([\d.]+)', det)
        req = f"{r['requerido']}"; prov = (m2.group(2) + ' cm3') if m2 else ''
        out.append((r['miembro'], r['adoptado'], req, prov, r['margen'], r['s_mm'] + '/' + r['l_mm'], luz_corta(r['miembro'], r['l_mm'], zonaid)))
    return out

def uniones_seccion(h, x, sec, cx, perf):
    """consigna 8: uniones del enchapado (juntas a tope de chapas) y de los miembros, con marcas J, espesores de chapa por tramo y perfil tipo acotado"""
    S = h.S; f = forro(h, x, 1); k, c_, d, m = f['k'], f['c'], f['d'], f['m']
    nfd = unit(k, c_)[0]; nfd = (-nfd[1], nfd[0])
    if nfd[1] < 0: nfd = (-nfd[0], -nfd[1])           # normal al fondo, hacia arriba (interior)
    nco = unit(c_, d)[0]; nco = (-nco[1], nco[0])
    if nco[0] > 0: nco = (-nco[0], -nco[1])           # normal al costado, hacia el interior
    ncu = (0, -1)
    t = lambda v: fm(float(v))
    # J1 junta a tope de fondo, J2 pantoque, J3 junta a tope de costado, J4 trancanil, J5 junta a tope de cubierta
    p1 = lerp(k, c_, 0.62); junta(h, p1, None, nfd); marca(h, p1, 1, (140, 560))
    marca(h, c_, 2, (-330, 250))
    p3 = lerp(c_, d, 0.55); junta(h, p3, None, nco); marca(h, p3, 3, (-520, 80))
    marca(h, d, 4, (-300, -300))
    p5 = lerp(d, m, 0.55); junta(h, p5, None, ncu); marca(h, p5, 5, (0, -330))
    # J6 longitudinal a forro, J7 varenga a forro, J8 cuaderna a forro, J9 bao a cubierta, J10 vagra/quillote a forro
    y6 = 0.9; marca(h, P(y6, base_pos(x, y6)), 6, (130, 640 if sec == 'S1' else 520))
    y7 = 1.3 if sec == 'S1' else 1.15; marca(h, P(y7, base_pos(x, y7)), 7, (-90, 820 if sec == 'S1' else 700))
    marca(h, lerp(c_, d, 0.2), 8, (-420, 160))
    y9 = 2.3; marca(h, P(y9, zd(x) + cb(x) * (1 - y9 / hd(x))), 9, (0, -300))
    marca(h, k, 10, (0, 330))
    # espesores de chapa por tramo [mm] (fuera del casco, borde izquierdo)
    f2 = forro(h, x, -1)
    h.text((f2['k'][0] - 1900, f2['k'][1] - 150), f"chapa de fondo t = {t(perf['tf'])} mm (junta J1 a tope, penetración completa)", 2.0, 'C3-COTAS')
    h.text(((f2['c'][0] + f2['d'][0]) / 2 - 2150, (f2['c'][1] + f2['d'][1]) / 2), f"chapa de costado t = {t(perf['tc'])} mm (J3)", 2.0, 'C3-COTAS')
    h.text((f2['m'][0] - 3700, f2['d'][1] + 220), f"chapa de cubierta t = {t(perf['tcu'])} mm (J5)", 2.0, 'C3-COTAS')
    filas = [(1, 'junta a tope de chapa de fondo (juntas long. y transv.)', 'U21', 'D8'),
             (2, 'pantoque: unión fondo-costado', 'U22', 'D8'),
             (3, 'junta a tope de chapa de costado', 'U21', 'D8'),
             (4, 'trancanil: cubierta-costado', 'U17', 'D9'),
             (5, 'junta a tope de chapa de cubierta', 'U21', 'D8'),
             (6, 'longitudinal de fondo a forro', 'U2' if sec == 'S1' else 'U1', 'D1'),
             (7, 'varenga (piso) a forro', 'U4' if sec == 'S1' else 'U5', 'D2'),
             (8, 'cuaderna de costado a forro', 'U10', 'D1'),
             (9, 'bao a cubierta (interior)', 'U11', 'D6'),
             (10, 'vagra de fondo / quillote a forro', 'U6', 'D2')]
    tabla_marcas(h, -6500, 6500, filas, 'UNIONES DEL ENCHAPADO Y DE LOS MIEMBROS (marcas J en la sección; detalles D en C3_07; w en mm, a = 0,7 w)')
    perfil_tipo(h, -5200, 3700, perf['long_fondo'], 'long. de fondo', 3.0)

def seccion_S(nombre, x, sec, cuaderna, zonaid):
    S = 20; W, H = 594, 420
    h = Hoja('A2', W, H, S, f"Sección típica {sec} — cuaderna #{cuaderna} (x {fm(x,2)} m) — vista hacia proa", f'C3_0{3 if sec=="S1" else 4}', ox=-6800, oy=-1500)
    h.marco()
    cx = -2900
    # desplazamiento: el dibujo se centra en cx: usamos funcion local
    global P
    Pold = P
    def P2(y, z): return (cx + y * MM, z * MM)
    import c3_comun
    Pg = P2
    perf = dict(long_fondo=esc(x, 'long_fondo'), long_costado=esc(x, 'long_costado'), long_cubierta=esc(x, 'long_cubierta'),
                vagra=esc(x, 'vagra_fondo'), varenga=esc(x, 'varenga'), cuad=esc(x, 'cuaderna_costado'), baol=esc(x, 'bao_lateral'),
                baoc=esc(x, 'bao_central_3,2m'), tf=esc(x, 'fondo_mm'), tc=esc(x, 'costado_mm'), tcu=esc(x, 'cubierta_mm'))
    # --- reasignar P del modulo
    globals()['P'] = P2
    for lado in (1, -1):
        f = forro(h, x, lado); h.poly([f['k'], f['c'], f['d'], f['m']], 'C3-CASCO', lw=70)
    # ejes y niveles
    h.line((cx, -250), (cx, 3900), 'C3-EJES', lt='CENTER'); h.text((cx + 40, 3950), 'CL', 2.4, 'C3-EJES')
    h.line(P(-3.3, 0), P(3.3, 0), 'C3-NIVELES', lt='DASHED'); h.text(P(3.35, 0), 'LB  z = 0 (línea base)', 2.2, 'C3-NIVELES')
    estructura_comun(h, x, None, perf, sec=sec)
    tags = []
    # ------------ varengas (BU) y vagras
    for lado in (1, -1):
        f = forro(h, x, lado)
        tb, _ = unit(f['k'], f['c']); nb = (-tb[1], tb[0]);
        if nb[1] < 0: nb = (-nb[0], -nb[1])
        pv = parse_perfil(perf['varenga']); hv = pv[1]
        if sec == 'S1':
            segs = [((0, 0.65), False), ((0.65, 1.55), True), ((1.55, hc(x) - 0.02), False)]
        else:
            segs = [((0, hc(x) - 0.02), False)]
        for (a, b), dash in segs:
            p0 = P(lado * a, base_pos(x, a)); p1 = P(lado * b, base_pos(x, b))
            tira(h, p0, p1, nb, hv, 'C3-VARENGAS-VAGRAS', ticks=not dash, dash=dash)
    # quillote y vagras de fondo
    stiff = lambda base, nrm, perfil, layer: h.stiff(base, (1, 0), nrm, perfil, layer)
    stiff(P(0, zk(x)), (0, 1), perf['vagra'], 'C3-VARENGAS-VAGRAS')
    if sec == 'S1':
        for lado in (1, -1):
            for y, ztop in ((0.65, 0.63), (1.55, 0.79)):
                zb = base_pos(x, y); hh = (ztop - zb) * MM
                # alma 8 mm, ala 100x10
                bx, by = P(lado * y, zb)
                h.poly([(bx - 4, by), (bx - 4, by + hh), (bx - 50, by + hh), (bx - 50, by + hh + 10), (bx + 50, by + hh + 10), (bx + 50, by + hh), (bx + 4, by + hh), (bx + 4, by)], 'C3-BANCADAS', True, lw=40)
        # vagras de fondo comunes (LF2/LF5 en E3 son las vagras de bancada)
    else:
        for lado in (1, -1):
            zb = base_pos(x, 0.65); h.stiff(P(lado * 0.65, zb), (1, 0), (0, 1), perf['vagra'], 'C3-VARENGAS-VAGRAS')
    # cuadernas de costado
    for lado in (1, -1):
        f = forro(h, x, lado); ts, Ls = unit(f['c'], f['d']); ns = (-ts[1], ts[0])
        if ns[0] * lado > 0: ns = (-ns[0], -ns[1])
        hc_ = parse_perfil(perf['cuad'])[1]
        tira(h, f['c'], f['d'], ns, hc_, 'C3-CUADERNAS')
    # baos y vagras de cubierta
    for lado in (1, -1):
        f = forro(h, x, lado)
        yv = 1.6
        zv = zd(x) + cb(x) * (1 - yv / hd(x))
        pv = P(lado * yv, zv)
        ped = P(lado * (hd(x)), zd(x))
        td_, Ld = unit(pv, ped)
        nd = (0, -1)
        bl = parse_perfil(perf['baol'])[1]
        tira(h, pv, ped, nd, bl, 'C3-CUADERNAS')
    if sec == 'S1':
        # vagras de cubierta y +-1,6 sobre cubierta (casilla), bao central sobre cubierta, escotilla, izado, motor
        for lado in (1, -1):
            zv = zd(x) + cb(x) * (1 - 1.6 / hd(x)); bx, by = P(lado * 1.6, zv)
            h.poly([(bx - 4, by), (bx - 4, by + 300), (bx - 50, by + 300), (bx - 50, by + 312), (bx + 50, by + 312), (bx + 50, by + 300), (bx + 4, by + 300), (bx + 4, by)], 'C3-VARENGAS-VAGRAS', True, lw=40)
            # vagras de escotilla bajo cubierta
            for y in (0.45, 1.75):
                zz = zd(x) + cb(x) * (1 - y / hd(x)); bx, by = P(lado * y, zz); hh = 200
                h.poly([(bx - 3, by), (bx - 3, by - hh), (bx - 40, by - hh), (bx - 40, by - hh - 8), (bx + 40, by - hh - 8), (bx + 40, by - hh), (bx + 3, by - hh), (bx + 3, by)], 'C3-BANCADAS', True, lw=35)
            # viga de izado desmontable I224 sobre el vano
            zz = zd(x) + cb(x) * (1 - 1.1 / hd(x))
            x0_, y0_ = P(lado * 0.45, zz)[0], zz * MM; x1_ = P(lado * 1.75, zz)[0]
            h.poly([(x0_, y0_), (x1_, y0_), (x1_, y0_ + 224), (x0_, y0_ + 224)], 'C3-BANCADAS', True, lw=35, lt='DASHED')
            cxn = P(lado * 1.10, zz)[0]
            h.circ((cxn, y0_ + 224 + 70), 55, 'C3-BANCADAS', lw=35); h.line((cxn - 40, y0_ + 224), (cxn - 40, y0_ + 224 + 20), 'C3-BANCADAS')
            # vano de escotilla
            h.line(P(lado * 0.45, zz - 0.02), P(lado * 0.45, zz + 0.22), 'C3-NIVELES', lt='DASHED'); h.line(P(lado * 1.75, zz - 0.02), P(lado * 1.75, zz + 0.22), 'C3-NIVELES', lt='DASHED')
            # motor + ZF (envolvente)
            m = ARR['sala_maquinas']['motores'][0]
            h.poly([P(lado * 0.55, m['z0']), P(lado * 1.65, m['z0']), P(lado * 1.65, m['z1']), P(lado * 0.55, m['z1'])], 'C3-EQUIPOS', True, lw=35, lt='DASHED')
            h.text(P(lado * 1.10, 1.45), 'MOTOR D16 MH + ZF 2050 A', 2.0, 'C3-EQUIPOS', 'C'); h.text(P(lado * 1.10, 1.30), '(envolvente, z 0,729–2,179)', 1.8, 'C3-EQUIPOS', 'C')
            # eje (brida) y y 1,10
            h.circ(P(lado * 1.10, 0.899), 52, 'C3-EJES')
        # bao central sobre cubierta
        zc0 = zd(x) + cb(x) * (1 - 1.6 / hd(x))
        tira(h, P(-1.6, zc0), P(1.6, zc0), (0, 1), parse_perfil(perf['baoc'])[1], 'C3-CUADERNAS')
        h.text(P(0, zc0 + 0.31), f"bao central BU {perf['baoc']} sobre cubierta (luz 3 200, sin puntales)", 2.2, 'C3-TEXTO', 'C')
        # piso sala de maquinas + persona
        h.line(P(-0.55, 0.70), P(0.55, 0.70), 'C3-NIVELES', lw=40); h.text(P(0.62, 0.70), 'piso sala de máq. z 0,700', 2.0, 'C3-NIVELES')
        px, pz = cx - 0.0, 0.70 * MM
        # figura humana 1,75 m
        hh = 1750; h.circ((px, pz + hh - 110), 110, 'C3-EQUIPOS'); h.line((px, pz + hh - 220), (px, pz + 900), 'C3-EQUIPOS'); h.line((px, pz + hh - 330), (px - 300, pz + 900), 'C3-EQUIPOS'); h.line((px, pz + hh - 330), (px + 300, pz + 900), 'C3-EQUIPOS')
        h.line((px, pz + 900), (px - 150, pz)); h.line((px, pz + 900), (px + 150, pz)) if False else None
        h.line((px, pz + 900), (px - 140, pz), 'C3-EQUIPOS'); h.line((px, pz + 900), (px + 140, pz), 'C3-EQUIPOS')
        h.text((px, pz + hh + 80), 'persona 1,75 m (escala)', 1.9, 'C3-EQUIPOS', 'C')
    else:
        # S2: vagras de cubierta y bao central bajo cubierta (E5), balsa
        for lado in (1, -1):
            zv = zd(x) + cb(x) * (1 - 1.6 / hd(x)); bx, by = P(lado * 1.6, zv)
            hh = 250
            h.poly([(bx - 4, by), (bx - 4, by - hh), (bx - 75, by - hh), (bx - 75, by - hh - 6), (bx + 75, by - hh - 6), (bx + 75, by - hh), (bx + 4, by - hh), (bx + 4, by)], 'C3-VARENGAS-VAGRAS', True, lw=40)
        zc0 = zd(x) + cb(x) * (1 - 1.6 / hd(x)); bch = parse_perfil(perf['baoc'])[1]
        tira(h, P(-1.6, zc0), P(1.6, zc0), (0, -1), bch, 'C3-CUADERNAS')
        h.text(P(0, zc0 - bch / MM - 0.12), f"bao central {perf['baoc']} (luz 3 200, bajo cubierta, apoyado en vagras y ±1,6)", 2.2, 'C3-TEXTO', 'C')
        bal = ARR['cubierta']['balsa']
        h.poly([P(-0.35, bal['z0']), P(0.35, bal['z0']), P(0.35, bal['z1']), P(-0.35, bal['z1'])], 'C3-EQUIPOS', True, lt='DASHED'); h.text(P(0, bal['z0'] + 0.22), 'balsa (estiba)', 2.0, 'C3-EQUIPOS', 'C')
    # --------- cotas
    f1 = forro(h, x, 1)
    yb = -330
    ys = [0, 0.30, 0.65, 0.90, 1.20, 1.55, 1.80, 2.10, 2.40] if sec == 'S1' else [0, 0.30, 0.65, 0.90]
    ys = [v for v in ys if v < hc(x) - 0.01] + [hc(x)]
    for a, b in zip(ys[:-1], ys[1:]):
        h.dim_h((cx + a * MM, base_pos(x, a) * MM), (cx + b * MM, base_pos(x, b) * MM), -330, fm((b - a) * MM), h=2.0)
    h.dim_h((cx, 0), (cx + hc(x) * MM, 0), -700, f"semimanga al pantoque {fm(hc(x) * MM)}", h=2.2)
    h.dim_h((cx, 0), (cx + hd(x) * MM, 0), -1000, f"semimanga en cubierta {fm(hd(x) * MM)} (manga moldeada {fm(2 * hd(x) * MM)})", h=2.2)
    # alturas (a la derecha)
    xr = cx + hd(x) * MM + 380
    h.dim_v((xr - 380 + 0, zk(x) * MM), (xr - 380, zk(x) * MM + 1), xr, '', h=2) if False else None
    h.dim_v((cx + hd(x) * MM, 0), (cx + hd(x) * MM, zd(x) * MM), xr, f"puntal al trancanil D = {fm(zd(x) * 1000)} (desde LB)", h=2.2)
    h.dim_v((cx + hc(x) * MM, zk(x) * MM), (cx + hc(x) * MM, zc(x) * MM), cx + hc(x) * MM + 160 + 0, '', h=2) if False else None
    h.text((cx + hc(x) * MM + 60, zc(x) * MM - 110), f"pantoque z {fm(zc(x)*1000)}", 2.0, 'C3-COTAS')
    h.text((cx + 60, zk(x) * MM - 110), f"quilla z {fm(zk(x)*1000)}", 2.0, 'C3-COTAS')
    h.text((cx + hd(x) * MM + 60, zd(x) * MM + 90), f"trancanil z {fm(zd(x)*1000)}", 2.0, 'C3-COTAS')
    uniones_seccion(h, x, sec, cx, perf)
    return h, perf, cx

def anotar_S1(h, perf, cx, x, sec):
    # cuadro de etiquetas (referencias numeradas)
    S = h.S
    refs = []
    return refs

def tabla_derecha(h, rows, x0, y0, titulo):
    S = h.S
    h.text((x0, y0 + 6 * S), titulo, 2.8, 'C3-TEXTO')
    enc = ['Miembro', 'Escantillón', 'Requerido', 'Provisto', 'Margen', 's / ℓ [mm]', 'Miembro que fija la luz ℓ']
    an = [38, 32, 22, 17, 12, 20, 60]
    return tabla_miembros(h, x0, y0, [list(r) for r in rows], enc, an, hh=1.9, dy=7.2)

def dibuja_S1():
    x = 7.0
    h, perf, cx = seccion_S('S1', x, 'S1', 14, 'E3')
    S = h.S
    ref = [
        'ESCANTILLONES (mm): chapa fondo 8 · costado 7 · cubierta 6 (5083-H116)',
        f"long. fondo {perf['long_fondo']} c/300 (luz 1 000 = cuadernas) · long. costado {perf['long_costado']} (3/banda)",
        f"varenga BU {perf['varenga']} (luz 1 238 = entre vagras) · vagra/quillote {perf['vagra']}",
        f"cuaderna costado {perf['cuad']} (ℓ 1 813) · bao lateral {perf['baol']} (ℓ 1 500)",
        f"bao central {perf['baoc']} (ℓ 3 200) · long. cubierta {perf['long_cubierta']} c/400",
        'vagras de bancada y ±650 / ±1 550: alma 8 + ala 100x10 (h 324 / 178) sobre BU #12–#18',
        'vagras de cubierta y ±1 600 T300x8+100x12 (BH2–BH3) · vagras de escotilla y 0,45/1,75 T200x6+80x8',
        'viga de izado desmontable I224 (alma 200x6 + 2 alas 80x12) · cáncamo SWL ≥ 2,5 t = 24,5 kN; 55,1 kN de cálculo',
        'varenga E3 interrumpida (trazos) bajo el cárter entre y 0,65 y 1,65 (huelgo ≥ 50 mm)',
    ]
    ytxt = 6400
    h.text((900, 7150), 'S1 — SALA DE MÁQUINAS · CUADERNA #14 (BU) · x = 7,00 m · zona E3 · VISTA HACIA PROA', 3.4, 'C3-TEXTO')
    for i, t in enumerate(ref): h.text((900, 6700 - i * 2.9 * S * 1.0), t, 2.2, 'C3-TEXTO')
    rows = resumen_sec('../../../calculos/agente4/c3_salida/c3_abs_seccion_S1.csv') if False else resumen_sec('c3_abs_seccion_S1.csv', 'E3')
    yb = tabla_derecha(h, rows, 900, 4300, 'Verificación ABS HSC 2013 Part 3 en #14')
    h.simbologia(900, yb - 5 * S, ['—— forro (chapa), línea gruesa', 'perfiles T/L/FB a escala real (1:20)', '- - - elemento interrumpido / desmontable / proyección', 'ⓝ marcas: ver tabla; cotas en mm', 'DC = doble continuo (ver cuaderno de soldadura)', 'Vista hacia proa: estribor a la derecha'], w=95)
    h.text((-6500, -1330), 'Soldadura: filete DC w 3,5 mm (a 2,5) salvo bancada w 5,5 (a 3,85), U8 · ver C3_07 y cuaderno', 2.0, 'C3-SOLDADURA')
    h.guardar(os.path.join(OUT_PL, 'C3_03_seccion_S1_sala_de_maquinas_cuaderna14'))
    return h

def dibuja_S2():
    x = 15.0
    h, perf, cx = seccion_S('S2', x, 'S2', 30, 'E5a')
    S = h.S
    ref = [
        'ESCANTILLONES (mm): chapa fondo 8 (E5b 10, E6 12) · costado 8 · cubierta 6 (5083-H116)',
        f"long. fondo {perf['long_fondo']} c/300 (luz 500 = cuadernas c/0,5 m) · long. costado {perf['long_costado']} (3/banda)",
        f"varenga {perf['varenga']} (luz 863) · vagra/quillote {perf['vagra']} · cuaderna costado {perf['cuad']} (ℓ 2 423)",
        f"bao lateral {perf['baol']} (ℓ 1 500) · bao central {perf['baoc']} (ℓ 3 200) · long. cubierta {perf['long_cubierta']} c/400",
        'vagras de cubierta y ±1 600 T250x8+150x6 (BH4–BH5, bajo cubierta) · ZONA DE SLAMMING (0,3 Lw a proa): cuadernas c/0,5 m',
        'cuaderna de costado: margen +4 % en chapa de costado (miembro de margen mínimo) y +9 % en la cuaderna',
    ]
    h.text((900, 7150), 'S2 — ZONA DE PROA / SLAMMING · CUADERNA #30 · x = 15,00 m · zona E5a · VISTA HACIA PROA', 3.4, 'C3-TEXTO')
    for i, t in enumerate(ref): h.text((900, 6700 - i * 2.9 * S), t, 2.2, 'C3-TEXTO')
    rows = resumen_sec('c3_abs_seccion_S2.csv', 'E5a')
    yb = tabla_derecha(h, rows, 900, 4800, 'Verificación ABS HSC 2013 Part 3 en #30')
    h.simbologia(900, yb - 5 * S, ['—— forro (chapa), línea gruesa', 'perfiles T/L/FB a escala real (1:20)', '- - - elemento proyectado / estiba', 'cotas en mm', 'DC = doble continuo (cuaderno de soldadura)', 'Vista hacia proa: estribor a la derecha'], w=95)
    h.guardar(os.path.join(OUT_PL, 'C3_04_seccion_S2_proa_slamming_cuaderna30'))
    return h

if __name__ == '__main__':
    os.makedirs(OUT_PL, exist_ok=True)
    dibuja_S1(); dibuja_S2()
    print('secciones OK')
