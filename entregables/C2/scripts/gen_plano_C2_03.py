#!/usr/bin/env python3
"""C2_03 Regimen motor-helice (graficos de regimen, prueba/servicio/severo, limites de motor y caja). A3 apaisado.
DXF: marco, rotulo, cuadro y notas + graficos como IMAGE referenciados (PNG de planos/img/). PDF/PNG: hoja compuesta."""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from planos_comun import Hoja, render
from PIL import Image
RAIZ = os.path.abspath(os.path.join(HERE, '..', '..', '..')); OUT = os.path.join(RAIZ, 'entregables', 'C2', 'planos'); FIG = os.path.join(RAIZ, 'entregables', 'C2', 'informe', 'figuras')
IMG = os.path.join(OUT, 'img'); os.makedirs(IMG, exist_ok=True)
ESC = 1.0; e = ESC; h = Hoja(420, 297, ESC); h.marco()
imgs = [('c2_grafico_regimen.png', 15, 160, 285), ('c2_grafico_envolvente.png', 15, 62, 130)]
for f, *_ in imgs: shutil.copy(os.path.join(FIG, f), os.path.join(IMG, f))
h.T((15, 283), 'REGIMEN MOTOR - HELICE (D16 MH + ZF 2050 A, i 2,467; hélice B5-100, D 0,90 m, P/D 1,31)', 4.2)
h.T((15, 277.5), 'Curvas de carga de la hélice (12-24 kn), puntos a 21 kn; límites de potencia y par del motor [EST] y de la caja (continuo / medio).', 2.6)
# cuadro de puntos
x0, y0 = 308, 276; cols = [0, 30, 52, 72, 92]
h.T((x0, y0 + 0), 'PUNTOS DE OPERACION A 21 kn (canónicos)', 2.9)
rows = [('Magnitud', 'Prueba', 'Servicio', 'Severo'),
        ('Condición', 'calma, limpio', '+15 % mar', '+15 %, sucio'), ('rpm motor [% de 1 900]', '1 826 [96,1]', '1 882 [99,1]', '1 900 [100]'),
        ('rpm hélice', '740', '763', '770'), ('P_B por motor [kW]', '410', '478', '501'), ('% MCR (551 kW)', '74', '87', '91'),
        ('Par motor [N·m]', '2 143', '2 426', '2 519'), ('% límite continuo caja', '72', '82', '85'), ('Empuje T/hélice [kN]', '20,3', '23,3', '24,3'),
        ('Banda P 0,82-0,88: P_B', '396-425', '462-496', '484-520')]
cw = [36, 20, 20, 22]; yy = y0 - 7
for i, r in enumerate(rows):
    xx = x0
    for j, t in enumerate(r): h.T((xx + 1, yy - 2.2), t, 2.1 if i else 2.3); xx += cw[j]
    h.L((x0, yy - 5.3), (x0 + sum(cw), yy - 5.3), 'TABLA', lineweight=35 if i == 0 else 9); yy -= 5.6
h.rect(x0, yy + 0.3, x0 + sum(cw), y0 - 3.3, 'TABLA')
yy -= 4
for t in ('Verificación Ord. 4-17 4.11 (21 kn, carga completa, mar calmo,', '  <= 90 % MCR): 410 kW = 74 % MCR a 96 % rpm: CUMPLE.',
          'Severo = 100 % rpm por construcción (hélice de paso fijo', '  diseñada al caso severo); sin margen de rpm.', 'Par máx. del motor 3 267 N·m @ 1 200 rpm > límite continuo',
          '  de la caja 2 971 N·m: solo con rating "medio" (3 601) [NV].', 'Envolvente del motor [EST] (2 datos de F53: par máx. y nominal).'):
    h.T((x0, yy), t, 2.2); yy -= 4.6
h.T((155, 143), 'NOTAS', 3, 'TEXTO')
for i, t in enumerate(('1. Fuente: calculos/agente4/c2_cierre.py (A4-139), ratificado por A3-167 (acordada con Agente 4).',
        '2. Envolvente de plena carga del D16 MH: lineal entre par máx. 3 267 N·m @ 1 200 rpm y par nominal 2 769 N·m @ 1 900 rpm [EST];',
        '    la curva real de par/potencia NO está en el repo (la alumna debe aportar el manual del fabricante).',
        '3. ZF 2050 A: 0,3111 kW/rpm continuo, 0,3771 kW/rpm medio (F50/F53); máx. 2 100 rpm continuo.',
        '4. Trazo negro punto-raya: hélice anterior (B5-95, P/D 1,279) que pedía 101,5 % rpm en el severo (descartada).',
        '5. El rpm depende de w, t y R (no de η_R): con t 0,07 el severo pide 100,3 % rpm; con t 0,12, 101,6 % (102 % MCR).',
        '6. Gráficos del informe: capítulo 9 del informe. Todo valor es referencia / orden de magnitud donde el informe lo rotula.')):
    h.T((155, 136 - i * 5.0), t, 2.2)
h.rotulo('REGIMEN MOTOR - HELICE', 'C2_03', 'sin escala (graficos)')
# DXF con imagenes referenciadas
for f, x, y, w in imgs:
    im = Image.open(os.path.join(IMG, f)); hh = w * im.size[1] / im.size[0]
    idef = h.doc.add_image_def(filename='img/' + f, size_in_pixel=im.size)
    h.m.add_image(idef, insert=(x, y), size_in_units=(w, hh), rotation=0, dxfattribs={'layer': 'TEXTO'})
h.doc.saveas(os.path.join(OUT, 'C2_03_regimen_motor_helice.dxf'))
# PNG/PDF compuesto: render sin imagenes (el backend las ignora) + paste
render(h.doc, 420, 297, 1.0, os.path.join(OUT, '_tmp03'), dpi=200)
base = Image.open(os.path.join(OUT, '_tmp03.png')).convert('RGB'); pxmm = base.size[0] / 420.0
for f, x, y, w in imgs:
    im = Image.open(os.path.join(IMG, f)).convert('RGB'); hh = w * im.size[1] / im.size[0]
    im = im.resize((int(w * pxmm), int(hh * pxmm)), Image.LANCZOS); base.paste(im, (int(x * pxmm), int(base.size[1] - (y + hh) * pxmm)))
base.save(os.path.join(OUT, 'C2_03_regimen_motor_helice.png'), dpi=(200, 200)); base.save(os.path.join(OUT, 'C2_03_regimen_motor_helice.pdf'), resolution=200)
for t in ('_tmp03.png', '_tmp03.pdf'): os.remove(os.path.join(OUT, t))
print('C2_03 OK')
