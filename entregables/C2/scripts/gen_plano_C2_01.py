#!/usr/bin/env python3
"""C2_01 Esquema dimensional del alojamiento de la helice (perfil y popa). Geometria: esquema_geom.py (A3-158, d eje 105 mm de A4-140/A3-168).
A2 apaisado, 1:30. Salida: entregables/C2/planos/C2_01_esquema_dimensional_helice.{dxf,pdf,png}"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import esquema_geom as G
from planos_comun import Hoja
RAIZ = G.RAIZ; OUT = os.path.join(RAIZ, 'entregables', 'C2', 'planos'); os.makedirs(OUT, exist_ok=True)
ESC = 30.0; h = Hoja(594, 420, ESC); e = ESC
TF = 1.55   # factor de altura de texto de las vistas (m -> papel legible a 1:30)

def vista(hoja_items, ox, oy):
    for it in hoja_items.items:
        if it[0] == 'text' and it[4] == 'TEXTO' and len(it[2]) > 20: continue   # leyendas largas -> cuadro
        P = lambda p: (p[0] * 1000 + ox, p[1] * 1000 + oy)
        if it[0] == 'line': h.L(P(it[1]), P(it[2]), it[3], linetype='DASHED' if it[4] else 'Continuous')
        elif it[0] == 'poly': h.PL([P(q) for q in it[1]], it[2], it[3], linetype='DASHED' if it[4] else 'Continuous')
        elif it[0] == 'circle': h.C(P(it[1]), it[2] * 1000, it[3])
        elif it[0] == 'text':
            al = {'c': 'c', 'l': 'l', 'r': 'r'}[it[6]]; h.T(P(it[1]), it[2], it[3] * 1000 * TF / e, it[4], al, it[5])
h.marco()
ox1, oy1 = 51.7 * e, 250 * e; ox2, oy2 = 398 * e, 240 * e
vista(G.pf, ox1, oy1); vista(G.po, ox2, oy2)
h.T((35 * e, 385 * e), 'VISTA DE PERFIL (x-z) - alojamiento de la hélice B5-100, D 0,90 m', 4.2, 'TEXTO', 'l')
h.T((300 * e, 385 * e), 'VISTA DESDE POPA (y-z), sección x = 1,30 m', 4.2, 'TEXTO', 'l')
h.T((35 * e, 376 * e), 'x desde el espejo (+ proa), y + a estribor, z desde la línea base. Cotas numeradas: ver cuadro. Flotaciones C1 plena y C7 ligera (peor inmersión).', 2.6)
for ox, oy, x0 in ((ox1, oy1, 0.0), ):
    pass
# barra de escala 1 m
for (xb, yb) in ((ox1 + 0.0, oy1 - 1.30 * 1000), ):
    h.PL([(xb, yb), (xb + 1000, yb)], 'COTAS'); h.L((xb, yb - 40), (xb, yb + 40), 'COTAS'); h.L((xb + 1000, yb - 40), (xb + 1000, yb + 40), 'COTAS'); h.T((xb + 1100, yb), '1 m (escala gráfica)', 2.4, 'COTAS')
# ---- cuadro de cotas (papel)
ptop, pbot, D = G.ptop, G.pbot, G.D
zw = G.zw; xs = G.xs; zt, zbo = G.zt, G.zbo
filas = [('N°', 'Cota', 'Valor', 'Estado / fuente'),
 ('1', 'Calado navegacional en la hélice (C1 plena)', '%.3f m' % (G.c1b - pbot[2]), '≤ 1,40 m [EST A3-48]'),
 ('2', 'Cobertura de punta, C1 plena', '%.3f m = %.2f D' % (G.c1t - ptop[2], (G.c1t - ptop[2]) / D), 'A3-149; < 0,5 D deseable (Gerr [NV])'),
 ('3', 'Cobertura de punta, C7 ligera (peor caso)', '%.3f m = %.2f D' % (G.c7t - ptop[2], (G.c7t - ptop[2]) / D), 'A3-149; dinámica 21 kn ≈ 0,23 D [EST]'),
 ('4', 'Timón - pala (distancia en x)', '%.2f m = %.2f D' % (pbot[0] - G.xa_, (pbot[0] - G.xa_) / D), 'Gerr ≥ 0,15 D (F19)'),
 ('5', 'Huelgo punta - casco (3D)', '%.3f m = %.2f D' % (G.clr3d, G.clr3d / D), 'Gerr 0,15-0,20 D (F19)'),
 ('6', 'Hub - espejo', '%.2f m' % G.H[0], 'A3-149'),
 ('7', 'Arbotante (centro del cojinete), x', '%.2f m (voladizo %.2f m = %.1f d)' % (G.sp[0], G.s_c, G.s_c / G.d_p), '[EST]; objeción leve A4-134'),
 ('8', 'Salida del eje por el casco, x', '%.2f m' % G.S['exit'][0], 'A3-151'),
 ('9', 'Punta - punta entre hélices', '%.2f m = %.1f D' % (2 * G.H[1] - D, (2 * G.H[1] - D) / D), 'Gerr ≥ 0,5 D'),
 ('10', 'Eje a crujía (y)', '%.2f m (punta int. - crujía %.2f m)' % (G.H[1], G.H[1] - D / 2), 'A3-149'),
 ('11', 'Punta exterior - pantoque', '%.2f m' % (G.hc(xs) - (G.H[1] + D / 2)), 'A3-149'),
 ('-', 'Eje portahélice / intermedio (macizos)', 'd %.0f mm / %.0f mm' % (G.d_p * 1e3, G.d_i * 1e3), '[NV] UR M68 reconstruida, a confirmar con clase (C3)'),
 ('-', 'Inclinación del eje ε (3D) / toe-out', '%.2f° / 7,13°' % G.eps3, 'A3-149 (ε 7,85° en el plano x-z)'),
 ('-', 'Maza de la hélice', '162 mm = 0,18 D = 1,54 d', 'A4-140 [EST]'),
 ('-', 'Hélice', 'B5-100, Z 5, D 0,90 m, P/D 1,31, 770 rpm', 'A4-139 / A3-167 (valor de diseño de referencia)')]
cx = [20, 32, 128, 205]; y = 195; rh = 7.4
h.rect(cx[0] * e, (y - rh * len(filas)) * e, 392 * e, y * e, 'TABLA')
for i, f in enumerate(filas):
    yy = y - (i + 0.62) * rh
    for j, t in enumerate(f): h.T(((cx[j] + 1.5) * e, yy * e), t, 2.5 if i else 2.7, 'TEXTO', 'l')
    if i: h.L((20 * e, (y - i * rh) * e), (392 * e, (y - i * rh) * e), 'TABLA')
    else: h.L((20 * e, (y - rh) * e), (392 * e, (y - rh) * e), 'TABLA', lineweight=35)
for xc in cx[1:] : h.L((xc * e, y * e), (xc * e, (y - rh * len(filas)) * e), 'TABLA')
h.T((410 * e, 192 * e), 'NOTAS', 3, 'TEXTO', 'l')
notas = ['1. Cotas de A3-149/A3-158 (calculos/agente3); eje 105 mm de A4-140 (ratificado A3-168).', '2. Todo el cuadro es PROPUESTA preliminar; arbotante, timón y',
         '    maza son [EST]. La clase (C3) fija diámetro de eje y arbotante.', '3. Cobertura de punta < 0,5 D en todas las condiciones: aviso de',
         '    ventilación (sin criterio verificable); ver informe, sec. 6.', '4. Disco de hélice dibujado en el plano normal al eje (elipse en perfil).',
         '5. Túnel / pocket descartado (A4-32); D máx. alojable ≈ 0,93 m (cota).']
for i, t in enumerate(notas): h.T((410 * e, (184 - i * 5.6) * e), t, 2.4, 'TEXTO', 'l')
h.rotulo('ESQUEMA DIMENSIONAL DE HELICE', 'C2_01', '1:30 (A2)')
h.guardar(os.path.join(OUT, 'C2_01_esquema_dimensional_helice'))
print('C2_01 OK')
