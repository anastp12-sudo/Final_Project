#!/usr/bin/env python3
"""Utilidades de uniones para los planos C3 (marcas J de juntas del enchapado y de uniones de miembros, tabla de simbolos, perfil tipo acotado).
Simbolos segun ABS HSC 2013 Part 3, 3-2-13 Fig. 1 y ISO 2553; datos de uniones de c3_comun.UNIONES (U1-U24)."""
import math
from c3_comun import *

def tri(h, p, dx, dy, w, layer='C3-SOLDADURA'):
    """filete: triangulo con vertice en p y catetos w en direccion dx, dy"""
    h.solid([p, (p[0] + dx * w, p[1]), (p[0], p[1] + dy * w)], layer, color=1)

def rect(h, x0, y0, x1, y1, layer='C3-CASCO', lw=35):
    h.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], layer, True, lw=lw)

def simbolo(h, tip, bend, txt_sup, txt_inf, side='both', extra='', intermit=None, all_around=False, fp=False):
    """simbolo de soldadura (ABS 3-2-13 Fig. 1 / AWS A2.4): flecha en 'tip', linea de referencia horizontal con triangulos de filete,
    w (pierna) a la izquierda del triangulo; intermitente: l - s a la derecha."""
    S = h.S; L = 34 * S
    h.line(tip, bend, 'C3-SIMBOLOS', lw=25)
    # punta de flecha
    ang = math.atan2(tip[1] - bend[1], tip[0] - bend[0]); a = 2.6 * S
    for da in (0.4, -0.4):
        h.line(tip, (tip[0] - a * math.cos(ang + da), tip[1] - a * math.sin(ang + da)), 'C3-SIMBOLOS', lw=25)
    x0 = bend[0]; x1 = x0 + L; y = bend[1]
    h.line((x0, y), (x1, y), 'C3-SIMBOLOS', lw=25)
    xm = x0 + 4 * S; k = 3.2 * S
    if fp:
        h.poly([(xm - k * 0.8, y), (xm + k * 0.8, y), (xm, y - 2.6 * S)], 'C3-SIMBOLOS', True)
        h.poly([(xm - k * 0.8, y), (xm + k * 0.8, y), (xm, y + 2.6 * S)], 'C3-SIMBOLOS', True) if side == 'both' else None
    else:
        if side in ('both', 'inf'): h.solid([(xm - k / 2, y), (xm + k / 2, y), (xm - k / 2, y - k)], 'C3-SIMBOLOS', color=7)
        if side in ('both', 'sup'): h.solid([(xm - k / 2, y), (xm + k / 2, y), (xm - k / 2, y + k)], 'C3-SIMBOLOS', color=7)
    h.text((x0 + 8.5 * S, y + 2.4 * S), txt_sup, 2.0, 'C3-SIMBOLOS')
    if txt_inf: h.text((x0 + 8.5 * S, y - 2.6 * S), txt_inf, 2.0, 'C3-SIMBOLOS')
    if intermit: h.text((x0 + 8.5 * S, y - 2.6 * S), intermit, 2.0, 'C3-SIMBOLOS')
    if all_around: h.circ((x0, y), 1.6 * S, 'C3-SIMBOLOS')
    if extra: h.text((x0 + 8.5 * S, y - 6.2 * S), extra, 1.8, 'C3-SIMBOLOS')


def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

UN = {u['id']: u for u in UNIONES}

def datos_union(uid):
    u = UN[uid]; w = u['w_pierna_mm']
    if w: return ('z%s (a%s) DC' % (w.replace('.', ','), str(round(0.7 * float(w), 1)).replace('.', ',')), 'DC' if 'DC' in u['soldadura_adoptada'] and 'intermit' not in u['soldadura_adoptada'] else 'intermitente', False)
    return ('penetración completa', 'ISO 9692-3 [NV]', True)

def marca(h, p, n, off, txt=None):
    """etiqueta Jn: circulo en p+off con linea de remate en p; off en mm modelo"""
    q = (p[0] + off[0], p[1] + off[1]); r = h.pm(3.1)
    h.line(p, q, 'C3-SIMBOLOS', lw=25); h.circ(p, h.pm(0.5), 'C3-SIMBOLOS')
    h.circ(q, r, 'C3-SIMBOLOS'); h.text(q, 'J%d' % n, 1.9, 'C3-SIMBOLOS', 'C')

def junta(h, p, tang, nrm, largo=190):
    """trazo de junta a tope de chapa: linea perpendicular a la chapa en p (lleva simbolo de penetracion completa)"""
    a = (p[0] - nrm[0] * largo / 2, p[1] - nrm[1] * largo / 2); b = (p[0] + nrm[0] * largo / 2, p[1] + nrm[1] * largo / 2)
    h.line(a, b, 'C3-SOLDADURA', lw=70)

def tabla_marcas(h, x0, ytop, filas, titulo, dy=8.5):
    """filas: (n, descripcion, uid, detalle). Dibuja tabla con simbolo de la regla real (simbolo())"""
    S = h.S; an = [10, 84, 74, 22, 24]; xs = [x0]
    for a in an: xs.append(xs[-1] + a * S)
    h.text((x0, ytop + 6 * S), titulo, 2.8, 'C3-TEXTO')
    enc = ['Marca', 'Unión / junta', 'Símbolo de soldadura (regla ABS 3-2-13)', 'Unión', 'Detalle']
    n = len(filas) + 1
    h.poly([(xs[0], ytop), (xs[-1], ytop), (xs[-1], ytop - n * dy * S), (xs[0], ytop - n * dy * S)], 'C3-SIMBOLOS', True)
    for k in range(1, n): h.line((xs[0], ytop - k * dy * S), (xs[-1], ytop - k * dy * S), 'C3-SIMBOLOS')
    for xv in xs[1:-1]: h.line((xv, ytop), (xv, ytop - n * dy * S), 'C3-SIMBOLOS')
    for i, t in enumerate(enc): h.text((xs[i] + 1 * S, ytop - dy * S / 2), t, 1.9, 'C3-SIMBOLOS')
    for r, (nn, desc, uid, det) in enumerate(filas):
        yc = ytop - (r + 1.5) * dy * S
        h.text((xs[0] + 1 * S, yc), 'J%d' % nn, 2.0, 'C3-SIMBOLOS'); h.text((xs[1] + 1 * S, yc), desc, 1.9, 'C3-SIMBOLOS')
        sup, inf, fp = datos_union(uid)
        simbolo(h, (xs[2] + 3 * S, yc - 2.2 * S), (xs[2] + 9 * S, yc), sup if not fp else 'PC', '' if not fp else inf, side='both', fp=fp)
        h.text((xs[3] + 1 * S, yc), uid, 2.0, 'C3-SIMBOLOS'); h.text((xs[4] + 1 * S, yc), det, 1.9, 'C3-SIMBOLOS')
    return ytop - n * dy * S

def perfil_tipo(h, x0, y0, perfil, nombre, k=3.0):
    """perfil T sobre chapa dibujado a k veces el tamano real (escala 1:5 en plano 1:20) con cotas de alma y ala [mm reales]"""
    pp = parse_perfil(perfil)
    if not pp or pp[0] != 'T': return
    _, hw, tw, bf, tf = pp
    tp = 8.0
    W = max(bf, 120) * k
    h.poly([(x0 - W / 2 - 40, y0), (x0 + W / 2 + 40, y0), (x0 + W / 2 + 40, y0 + tp * k), (x0 - W / 2 - 40, y0 + tp * k)], 'C3-CASCO', True, lw=35)
    h.poly([(x0 - tw * k / 2, y0 + tp * k), (x0 - tw * k / 2, y0 + (tp + hw) * k), (x0 - bf * k / 2, y0 + (tp + hw) * k), (x0 - bf * k / 2, y0 + (tp + hw + tf) * k),
            (x0 + bf * k / 2, y0 + (tp + hw + tf) * k), (x0 + bf * k / 2, y0 + (tp + hw) * k), (x0 + tw * k / 2, y0 + (tp + hw) * k), (x0 + tw * k / 2, y0 + tp * k)], 'C3-LONGITUDINALES', True, lw=35)
    S = h.S
    h.dim_v((x0 + W / 2 + 40, y0 + tp * k), (x0 + W / 2 + 40, y0 + (tp + hw) * k), x0 + W / 2 + 12 * S, f'alma hw = {fm(hw)}', h=1.9)
    h.dim_h((x0 - bf * k / 2, y0 + (tp + hw + tf) * k), (x0 + bf * k / 2, y0 + (tp + hw + tf) * k), y0 + (tp + hw + tf) * k + 6 * S, f'ala bf = {fm(bf)} · espesor tf = {fm(tf)}', h=1.9)
    h.text((x0 - W / 2 - 40, y0 - 3 * S), f'espesor del alma tw = {fm(tw)} · chapa de forro (ej.) 8', 1.9, 'C3-COTAS')
    h.text((x0 - W / 2 - 40, y0 - 7.5 * S), 'DC filete w = 3,5 mm (a = 2,5) a ambos lados del alma (J6, U2)', 1.9, 'C3-SOLDADURA')
    h.text((x0 - W / 2 - 40, y0 + (tp + hw + tf) * k + 12 * S + 4 * S), f'PERFIL TIPO {nombre} {perfil} · esc. 1:{int(round(h.S / k))} (cotas en mm reales)', 2.2, 'C3-TEXTO')
