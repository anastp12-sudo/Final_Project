#!/usr/bin/env python3
"""Cuaderno de uniones por soldadura C3 (consigna 9): plano C3_07 (detalles tipicos, A2 1:2, dxf+pdf+png) y
cuaderno_soldadura/cuaderno_uniones_C3.csv/.md (tabla U1-U24 de A4-170 con simbolo de la regla ABS 3-2-13 Fig. 1 y ISO 2553)."""
import os, sys, csv
sys.path.insert(0, os.path.dirname(__file__))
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

def celda(h, i, j, titulo, refs, S):
    cw, ch = 135 * S, 108 * S
    ox = h.ox + (20 + i * 135) * S; oy = h.oy + (H_TOP - (j + 1) * 108) * S
    h.poly([(ox, oy), (ox + cw, oy), (ox + cw, oy + ch), (ox, oy + ch)], 'C3-SIMBOLOS', True, lw=20)
    h.text((ox + 2 * S, oy + ch - 3.2 * S), titulo, 2.5, 'C3-TEXTO')
    for k, t in enumerate(refs): h.text((ox + 2 * S, oy + (7.2 + 3.2 * (len(refs) - 1 - k)) * S - 3 * S + 3 * S), t, 1.9, 'C3-TEXTO')
    return ox, oy

H_TOP = 400

def hoja():
    S = 1
    h = Hoja('A2', 594, 420, S, 'Cuaderno de uniones por soldadura — detalles típicos', 'C3_07', ox=0, oy=0)
    h.marco()
    h.text((22 * S, 410 * S), 'CUADERNO DE UNIONES POR SOLDADURA — detalles típicos · ABS HSC 2013 Part 3, 3-2-13 (Tabla 1, Fig. 1) · GMAW 131 / ER5183 (5083-5083) y ER5356 (6082 y 5083-6082) · escala 1:1 (D6 a 1:2) · cotas en mm', 3.0, 'C3-TEXTO')
    c = lambda i, j, t, r: celda(h, i, j, t, r, S)
    # ---- D1 refuerzo longitudinal a forro (U1, U2, U10, U13)
    ox, oy = c(0, 0, 'D1 · U1/U2/U10/U13 · refuerzo T a chapa (DC)', ['w = tp·C·(s/ℓ) + 1,5 = 4·0,14·1 + 1,5 = 2,1 → mín 3,5 mm (a = 0,7 w = 2,5 mm)', 'proa L/4 C 0,18 DC; resto C 0,14 DC (se adopta DC); extremos DC ≥ altura'])
    bx, by = ox + 60 * S, oy + 40 * S
    rect(h, ox + 5 * S, by - 7, ox + 130 * S, by); rect(h, bx - 2.5, by, bx + 2.5, by + 45); rect(h, bx - 20, by + 45, bx + 20, by + 51)
    tri(h, (bx - 2.5, by), -1, 1, 3.5); tri(h, (bx + 2.5, by), 1, 1, 3.5)
    h.text((ox + 100 * S, by - 7 - 4 * S), 'chapa de forro (7 mm)', 2.0, 'C3-TEXTO'); h.text((bx + 24, by + 48), 'T70x4+40x5 [web cortado]', 2.0, 'C3-TEXTO')
    simbolo(h, (bx + 2.5, by + 1), (ox + 80 * S, oy + 80 * S), 'z 3,5 (a 2,5)', 'ISO 2553: 2 × z3,5', side='both', extra='DC ambos lados')
    # ---- D2 varenga/vagra a forro (U4–U6)
    ox, oy = c(1, 0, 'D2 · U4/U5/U6 · varenga/vagra a forro (DC)', ['C 0,20 (sala de máq.) / 0,16 / 0,25 en hélices → w mín 3,5 mm', 'alma 8 mm: w ≥ 0,3 tp = 2,4 < 3,5 mm (gana el mínimo)'])
    bx, by = ox + 60 * S, oy + 38 * S
    rect(h, ox + 5 * S, by - 8, ox + 130 * S, by); rect(h, bx - 4, by, bx + 4, by + 55); rect(h, bx - 25, by + 55, bx + 25, by + 60)
    tri(h, (bx - 4, by), -1, 1, 3.5); tri(h, (bx + 4, by), 1, 1, 3.5)
    h.text((bx + 30, by + 57), 'T180x8+100x5 [web cortado]', 2.0, 'C3-TEXTO')
    simbolo(h, (bx + 4, by + 1), (ox + 85 * S, oy + 78 * S), 'z 3,5 (a 2,5) DC', '', side='both')
    # ---- D3 varenga-vagra (U7)
    ox, oy = c(2, 0, 'D3 · U7 · varenga a vagra / vagra a mamparo (DC)', ['C 0,30 DC: w = 8·0,30 + 1,5 = 3,9 → 4,0 mm (a 2,8)'])
    bx, by = ox + 50 * S, oy + 30 * S
    rect(h, bx - 4, by, bx + 4, by + 70); rect(h, bx + 4, by + 25, bx + 90 * S, by + 33)
    tri(h, (bx + 4, by + 25), 1, -1, 4); tri(h, (bx + 4, by + 33), 1, 1, 4)
    h.text((bx + 20, by + 72), 'vagra T140x8+50x8 [cortada]', 2.0, 'C3-TEXTO'); h.text((bx + 30 * S, by + 40), 'varenga (alma 8)', 2.0, 'C3-TEXTO')
    simbolo(h, (bx + 4, by + 29), (ox + 80 * S, oy + 80 * S), 'z 4,0 (a 2,8) DC', '', side='both')
    # ---- D4 bancada (U8)
    ox, oy = c(3, 0, 'D4 · U8 · bancada D16 MH a forro y a ala (engine foundations)', ['C 0,50 DC: w = 8·0,50 + 1,5 = 5,5 mm (a 3,85) en TODA la longitud', 'alma 8 + ala 100x10 (rigidez de asiento [EST]; manual D16 MH [NV])'])
    bx, by = ox + 65 * S, oy + 36 * S
    rect(h, ox + 5 * S, by - 8, ox + 130 * S, by); rect(h, bx - 4, by, bx + 4, by + 55); rect(h, bx - 50, by + 55, bx + 50, by + 65)
    tri(h, (bx - 4, by), -1, 1, 5.5); tri(h, (bx + 4, by), 1, 1, 5.5); tri(h, (bx - 4, by + 55), -1, -1, 5.5); tri(h, (bx + 4, by + 55), 1, -1, 5.5)
    h.text((bx + 55, by + 60), 'ala 100x10', 2.0, 'C3-TEXTO')
    simbolo(h, (bx + 4, by + 2), (ox + 88 * S, oy + 70 * S), 'z 5,5 (a 3,85) DC', 'a forro y a ala', side='both')
    # ---- D5 collar / extremo (U9)
    ox, oy = c(0, 1, 'D5 · U9 · cruce long.–cuaderna: collar y extremos (DC en contorno)', ['C 0,50 DC: w = 4,0 mm (a 2,8); extremos DC ≥ altura del miembro y ≥ 0,125 ℓ o 100 mm (1.11.2)'])
    bx, by = ox + 20 * S, oy + 25 * S
    rect(h, bx, by, bx + 100 * S, by + 6, 'C3-CASCO', 35)
    rect(h, bx + 20 * S, by + 6, bx + 28 * S, by + 65)
    h.poly([(bx + 12 * S, by + 6), (bx + 36 * S, by + 6), (bx + 36 * S, by + 32), (bx + 12 * S, by + 32)], 'C3-SOLDADURA', True, lw=35)
    h.poly([(bx + 20 * S, by + 6), (bx + 28 * S, by + 6), (bx + 28 * S, by + 65), (bx + 20 * S, by + 65)], 'C3-CUADERNAS', True, lw=25)
    h.text((bx + 40 * S, by + 50), 'cuaderna (alma)', 2.0, 'C3-TEXTO'); h.text((bx + 40 * S, by + 20), 'collar de contorno 5 mm', 2.0, 'C3-TEXTO')
    h.text((bx + 3 * S, by + 10 + 6), 'longitudinal con collar', 2.0, 'C3-TEXTO')
    simbolo(h, (bx + 36 * S, by + 25), (ox + 85 * S, oy + 85 * S), 'z 4,0 (a 2,8) DC', 'contorno', side='both', all_around=True)
    # ---- D6 intermitente escalonado (U11) (detalle dibujado a 1:2)
    ox, oy = c(1, 1, 'D6 · U11 · bao/long. de cubierta a cubierta: intermitente escalonado (1:2)', ['ℓ 65 – s 130 (s/ℓ = 2): w = 5·0,14·2 + 1,5 = 2,9 → 3,5 mm', 'tp < 7 mm ⇒ escalonado; sin soldar ≤ 32 tp; DC en extremos y cruces (1.5, 1.9)'])
    k = 0.5; bx, by = ox + 8 * S, oy + 55 * S
    rect(h, bx, by + 20, bx + 120 * S, by + 24); rect(h, bx, by, bx + 120 * S, by + 20, 'C3-CUADERNAS', 25)
    for n in range(0, 4):
        xa = bx + 6 + n * 130 * k
        if xa + 130 * k > bx + 118 * S: break
        h.poly([(xa, by + 20), (xa + 65 * k, by + 20), (xa + 65 * k - 2, by + 18), (xa + 2, by + 18)], 'C3-SOLDADURA', True, lw=35)
        xb = xa + 65 * k
        h.poly([(xb, by + 20), (xb + 65 * k, by + 20), (xb + 65 * k - 2, by + 18), (xb + 2, by + 18)], 'C3-SOLDADURA', True, lw=35, lt='DASHED')
    h.text((bx + 3, by + 30), 'lleno: lado visto · trazos: lado opuesto (escalonado)', 2.0, 'C3-TEXTO')
    xa = bx + 6
    h.dim_h((xa, by + 18), (xa + 65 * k, by + 18), by - 8, 'ℓ 65', h=2.0); h.dim_h((xa + 65 * k, by + 18), (xa + 130 * k, by + 18), by - 8, '65', h=2.0)
    h.dim_h((xa, by + 18), (xa + 130 * k, by + 18), by - 20, 's 130', h=2.0)
    simbolo(h, (xa + 15, by + 19), (ox + 70 * S, oy + 95 * S), 'z 3,5 (a 2,5)', '', side='both', intermit='ℓ 65 – s 130 escalonado')
    # ---- D7 mamparo estanco perimetral (U14)
    ox, oy = c(2, 1, 'D7 · U14 · mamparo estanco a forro/cubierta (DC perimetral)', ['C 0,38 DC: w = 5·0,38 + 1,5 = 3,4 → 3,5 mm (a 2,5); prueba 3-7-1 Tabla 1 ítem 11a'])
    bx, by = ox + 12 * S, oy + 30 * S
    rect(h, bx, by, bx + 110 * S, by + 7)
    rect(h, bx + 55 * S - 2.5, by + 7, bx + 55 * S + 2.5, by + 60)
    tri(h, (bx + 55 * S - 2.5, by + 7), -1, 1, 3.5); tri(h, (bx + 55 * S + 2.5, by + 7), 1, 1, 3.5)
    h.text((bx + 55 * S + 8, by + 40), 'chapa BH 5 mm', 2.0, 'C3-TEXTO'); h.text((bx + 4, by - 6), 'forro 8 mm', 2.0, 'C3-TEXTO')
    simbolo(h, (bx + 55 * S + 2.5, by + 8), (ox + 85 * S, oy + 80 * S), 'z 3,5 (a 2,5) DC', 'perimetral', side='both', all_around=True)
    # ---- D8 junta a tope (U21/U22/U23)
    ox, oy = c(3, 1, 'D8 · U21–U23 · chapa–chapa a tope: penetración completa', ['V 60–70°, talón 1–2 mm, abertura ≤ 2 mm (t ≤ 6); t 7–10: resane de raíz o doble V', 'forro, cubierta, mamparos, espejo, roda, barra de pantoque; ensayo 3-7-1; Part 3 no da ranuras: ISO 9692-3 [NV]'])
    bx, by = ox + 67 * S, oy + 50 * S
    t = 8
    h.poly([(bx - 55 * S, by), (bx - 1, by), (bx - 1 - t * 0.0, by + 0), (bx - 1 + t * 0.58, by + t), (bx - 55 * S, by + t)], 'C3-CASCO', True, lw=35)
    h.poly([(bx + 55 * S, by), (bx + 1, by), (bx + 1 - t * 0.58, by + t), (bx + 55 * S, by + t)], 'C3-CASCO', True, lw=35)
    h.poly([(bx - 1, by), (bx + 1, by), (bx + 1 - t * 0.58, by + t), (bx - 1 + t * 0.58, by + t)], 'C3-SOLDADURA', True, lw=15)
    h.text((bx - 50 * S, by + 14), 'chapa 8 mm 5083-H116', 2.0, 'C3-TEXTO'); h.text((bx + 8, by - 8), 'talón 1–2 mm · abertura ≤ 2', 2.0, 'C3-TEXTO')
    simbolo(h, (bx, by + t), (ox + 50 * S, oy + 85 * S), 'V 60–70° penetración completa', 'ER5183 (5083-5083)', side='inf', fp=True)
    # ---- D9 trancanil (U17)
    ox, oy = c(0, 2, 'D9 · U17/U18 · cubierta–costado (trancanil) y casilla/coaming a cubierta', ['C 0,38 DC: w = 6·0,38 + 1,5 = 3,8 → 4,0 mm (a 2,8) con barra de trancanil', 'casilla / coaming–cubierta: w 3,5–4,0 mm DC'])
    bx, by = ox + 50 * S, oy + 14 * S
    rect(h, bx - 4, by, bx + 4, by + 60); rect(h, bx - 4, by + 60, bx + 80 * S, by + 66)
    rect(h, bx + 4, by + 50, bx + 50, by + 60, 'C3-CUADERNAS', 25)
    tri(h, (bx + 4, by + 60), 1, -1, 4); tri(h, (bx + 4, by + 66), 1, 1, 4)
    h.text((bx - 40 * S, by + 30), 'costado 8', 2.0, 'C3-TEXTO'); h.text((bx + 30 * S, by + 72), 'cubierta 6 mm', 2.0, 'C3-TEXTO'); h.text((bx + 56, by + 52), 'barra de trancanil', 2.0, 'C3-TEXTO')
    simbolo(h, (bx + 6, by + 63), (ox + 88 * S, oy + 78 * S), 'z 4,0 (a 2,8) DC', '', side='both')
    # ---- D10 tanque (U15)
    ox, oy = c(1, 2, 'D10 · U15/U16 · tanque integral: pared a forro/mamparos (DC + prueba)', ['C 0,40 DC: w = 7·0,40 + 1,5 = 4,3 → 4,5 mm (a 3,15); prueba hidrostática 3-7-1', 'ER5183 (≥ 276 MPa); refuerzos de pared DC w 3,5 (U16)'])
    bx, by = ox + 60 * S, oy + 32 * S
    rect(h, bx - 60 * S + 12, by, bx + 60 * S - 12, by + 7); rect(h, bx - 3.5, by + 7, bx + 3.5, by + 65)
    tri(h, (bx - 3.5, by + 7), -1, 1, 4.5); tri(h, (bx + 3.5, by + 7), 1, 1, 4.5)
    h.text((bx + 8, by + 45), 'pared de tanque 7 mm', 2.0, 'C3-TEXTO')
    simbolo(h, (bx + 3.5, by + 8), (ox + 85 * S, oy + 80 * S), 'z 4,5 (a 3,15) DC', 'prueba hidrostática', side='both')
    # ---- D11 orejeta de izado (U20)
    ox, oy = c(2, 2, 'D11 · U20 · cáncamo/orejeta a ala de la viga de izado', ['fuera de la regla (3-2-13 Tabla 1 End Attachments 0,50 DC como cota)', 'tensión de garganta 33 ≤ 36 N/mm² con base 150 mm y w ≥ 8 mm [A4-186]'])
    bx, by = ox + 60 * S, oy + 30 * S
    rect(h, bx - 60 * S + 15, by, bx + 60 * S - 15, by + 12)       # ala 80x12
    rect(h, bx - 4, by + 12, bx + 4, by + 62)
    h.circ((bx, by + 45), 12, 'C3-CASCO', lw=35)
    tri(h, (bx - 4, by + 12), -1, 1, 8); tri(h, (bx + 4, by + 12), 1, 1, 8)
    h.text((bx + 12, by + 65), 'orejeta 2×8 mm, base 150', 2.0, 'C3-TEXTO'); h.text((bx - 50 * S + 20, by - 8), 'ala 80x12 (I224)', 2.0, 'C3-TEXTO')
    simbolo(h, (bx + 4, by + 13), (ox + 88 * S, oy + 80 * S), 'z ≥ 8 DC', 'verificado por tensión', side='both')
    # ---- D12 arbotante (U24)
    ox, oy = c(3, 2, 'D12 · U24 · arbotante (pata única) a boss y doblador; zapata–forro', ['penetración completa (3-2-13 Tabla 1: Shaft brackets to boss and doubler)', 'pata 20×220 mm [EST; Part 4 NV]; cartela 400×400×12; doblador 10 mm'])
    bx, by = ox + 60 * S, oy + 12 * S
    rect(h, bx - 55 * S, by + 70, bx + 55 * S, by + 80)     # doblador/forro
    rect(h, bx - 10, by + 20, bx + 10, by + 70)             # pata
    h.circ((bx, by + 8), 12, 'C3-CASCO', lw=35); h.circ((bx, by + 8), 6, 'C3-CASCO', lw=20)
    h.poly([(bx - 10, by + 70), (bx - 22, by + 70), (bx - 10, by + 55)], 'C3-SOLDADURA', True)
    h.poly([(bx + 10, by + 70), (bx + 22, by + 70), (bx + 10, by + 55)], 'C3-SOLDADURA', True)
    h.text((bx + 16, by + 40), 'pata 20×220', 2.0, 'C3-TEXTO'); h.text((bx + 18, by + 6), 'boss', 2.0, 'C3-TEXTO'); h.text((bx - 50 * S, by + 84), 'doblador 10 / forro', 2.0, 'C3-TEXTO')
    simbolo(h, (bx + 10, by + 68), (ox + 88 * S, oy + 82 * S), 'penetración completa', 'ranura: ISO 9692-3 [NV]', side='inf', fp=True)
    # leyenda general
    h.simbologia(20 * S + 0, (H_TOP - 330 - 4) * S, ['w = pierna del filete; t o a = garganta = 0,7 w; s = paso; ℓ = largo de tramo (ABS 3-2-13 Fig. 1)', 'DC = doble continuo; fórmula 3-2-13/1.5: w = tp·C·(s/ℓ) + 1,5 mm; w ≥ máx(0,3 tp; 3,5 mm)',
                                     'abertura entre piezas > 1,0 mm: w + (abertura − 2,0) (1.1.2); lapados prohibidos > 6 mm (1.11.4); sin tapones (1.11.5)', 'triángulo negro = filete; triángulo con círculo = soldadura en todo el contorno; V = penetración completa (ISO 2553)'], w=300)
    h.guardar(os.path.join(OUT_PL, 'C3_07_cuaderno_detalles_soldadura'), dpi=150)

def tabla():
    os.makedirs(OUT_CU, exist_ok=True)
    rows = UNIONES
    with open(os.path.join(OUT_CU, 'cuaderno_uniones_C3.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

if __name__ == '__main__':
    os.makedirs(OUT_PL, exist_ok=True); hoja(); tabla(); print('cuaderno OK')
