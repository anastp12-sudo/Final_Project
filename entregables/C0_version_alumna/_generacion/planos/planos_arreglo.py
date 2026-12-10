"""Plano de Arreglo General C0 (A1 apaisado, 1:50). Fuentes: calculos/agente3/salida_c04 (arreglo_general.json,
mamparos_espacios.csv, tanques_c04_A3.csv, valores_finales_C0.md), casco.py (contornos) y A4 (tanques)."""
import json, csv, math
import numpy as np
from planos_comun import *
VT = tunel_v14()   # v14: tunel de helice (vacio local) y ejes paralelos

OUT = '/home/claude/Final_Project/entregables/C0_version_alumna/planos/C0_arreglo_general'
SD = '/home/claude/Final_Project/calculos/agente3/salida_c04/'
W, H = 841, 594
d = json.load(open(SD + 'arreglo_general.json'))
c = Casco(); Pp = c.p; Lw, T = Pp.Lw, Pp.T; XT, XA = c.x_top, c.x_aft
perf = d['cubierta']['perfil']
zcub = lambda x: float(np.interp(x, [a['x'] for a in perf], [a['z_cub'] for a in perf]))
tanques_csv = list(csv.DictReader(open(SD + 'tanques_c04_A3.csv', encoding='utf-8')))
E = {e['id']: e for e in d['espacios']}
EQ = {e['id']: e for e in d['equipos']}
ZC, ZCI, ZT, ZM = 2.95, 4.95, 5.05, 8.05   # R-06: piso de cabina 2,95 m (umbral 494 mm); cielorraso 4,95; techo 5,05; tope de mastil 8,05
doc, msp = nuevo_doc()
marco(msp, W, H)
xs = np.arange(0, XT + 0.005, 0.05)

def hull_prof(v):
    v.poly([(x, float(c.zk(x))) for x in xs], 'CASCO', lw=70)
    v.poly([(x, float(c.zd(x))) for x in xs], 'CASCO', lw=50)
    v.line(XA, float(c.zd(0)), c.x_transom(float(c.zk(0))), float(c.zk(0)), 'CASCO', lw=70)

def ladder_v(v, x, zb, zt, w=0.4, paso=0.28, layer='ESCALERAS'):
    v.line(x - w/2, zb, x - w/2, zt, layer); v.line(x + w/2, zb, x + w/2, zt, layer)
    z = zb + 0.15
    while z < zt - 0.05:
        v.line(x - w/2, z, x + w/2, z, layer, lw=18); z += paso

def stair_prof(v, xb, zb, xt, zt, n):
    dx, dz = (xt - xb) / n, (zt - zb) / n
    pts = [(xb, zb)]
    for i in range(n):
        pts += [(xb + i*dx, zb + (i+1)*dz), (xb + (i+1)*dx, zb + (i+1)*dz)]
    v.poly(pts, 'ESCALERAS', lw=35)
    L = math.hypot(xt - xb, zt - zb); ux, uz = (xt - xb)/L, (zt - zb)/L
    # larguero inferior
    v.line(xb, zb, xt, zt, 'ESCALERAS', lw=18)
    v.line(xb + 0.0, zb - 0.0, xb, zb, 'ESCALERAS')
    # pasamanos (0,90 m perpendicular al larguero) y balaustres
    off = 0.9
    nx, nz = -uz, ux
    h0 = (xb + nx*off, zb + nz*off); h1 = (xt + nx*off, zt + nz*off)
    v.line(h0[0], h0[1], h1[0], h1[1], 'ESCALERAS', lw=35)
    for i in range(0, n + 1, 2):
        px, pz = xb + i*dx, zb + i*dz
        v.line(px, pz + dz*(1 if i < n else 0), px + nx*off, pz + nz*off + (dz if i < n else 0)*0, 'ESCALERAS', lw=13)

def stair_json(v, e, aleta=True):
    pel = e['peldanos']; xs_ = [p['x'] for p in pel]; zs_ = [p['z'] for p in pel]
    g = e['huella_g']; sg = 1 if xs_[-1] > xs_[0] else -1      # sentido hacia el tope
    pts = [(xs_[0], zs_[0])]
    for i in range(1, len(pel)):
        pts += [(xs_[i-1], zs_[i]), (xs_[i], zs_[i])] if False else [(xs_[i], zs_[i])]
    v.line(xs_[0], zs_[0], xs_[-1], zs_[-1], 'ESCALERAS', lw=25)
    for x, z in zip(xs_, zs_):
        v.line(x - sg*g/2, z, x + sg*g/2, z, 'ESCALERAS', lw=35)
    L = math.hypot(xs_[-1]-xs_[0], zs_[-1]-zs_[0]); ux, uz = (xs_[-1]-xs_[0])/L, (zs_[-1]-zs_[0])/L
    nx, nz = -uz, ux
    if nz < 0: nx, nz = -nx, -nz
    off = e['pasamanos']['altura_normal_m']
    h0 = (xs_[0] + nx*off, zs_[0] + nz*off); h1 = (xs_[-1] + nx*off, zs_[-1] + nz*off + 0.0)
    ext = e['pasamanos']['prolongacion_sobre_piso_m']
    v.line(h0[0], h0[1], h1[0] + ux*ext, h1[1] + uz*0.0 if False else h1[1], 'ESCALERAS', lw=35)
    for i in range(0, len(pel), 3):
        v.line(xs_[i], zs_[i], xs_[i] + nx*off, zs_[i] + nz*off, 'ESCALERAS', lw=9)

def level_marks(v):
    pass

# =========================================================== PERFIL
PV = V(msp, 35, 400)
paper(msp, 35, 580, 'PERFIL LONGITUDINAL (corte por crujía)', 5, 'TEXTO')
paper(msp, 35, 574, 'Mamparos con numeración de cuadernas; niveles de piso acotados (m sobre línea base); figuras humanas de 1,75 m', 2.4, 'TEXTO')
hull_prof(PV)
PV.line(-1.2, 0, 22.2, 0, 'EJES'); PV.text(-1.0, 0.07, 'LB z=0', 1.6, 'TEXTO', 'L')
PV.line(-0.2, T, 21.2, T, 'EJES', lw=25); PV.text(21.25, T - 0.05, 'FD 0,98 (ref.)', 1.5, 'TEXTO', 'L')
# --- espacios y pisos
nombres = {'E1': 'E1 SERVO/TIMONES', 'E2': 'E2 AUXILIARES + COMBUSTIBLE', 'E3': 'E3 SALA DE MÁQUINAS', 'E4': 'E4 ALOJAMIENTO',
           'E5': 'E5 PAÑOL DE PROA', 'E6': 'E6 PIQUE / CAJA CAD.'}
for k, e in E.items():
    x0, x1, zp = e['x0'], e['x1'], e['z_piso']
    PV.line(x0, zp, x1, zp, 'ESTRUCTURA', lw=50)
    PV.rect(x0, zp - 0.05, x1, zp, 'ESTRUCTURA', lw=18)
    PV.text((x0 + x1) / 2, 2.15 if k != 'E6' else 2.4, nombres[k], 1.4, 'TEXTO', 'C')
    PV.text(x0 + 0.08, zp + 0.05, 'NP +%.2f' % zp, 1.2, 'COTAS', 'L')
# mamparos
for m in d['mamparos']:
    x = m['x']
    zt = float(c.zd(x)); zb = float(c.zk(x))
    if m['id'] == 'BH0': continue
    PV.line(x, zb, x, zt, 'ESTRUCTURA', lw=70)
# --- cabina (sobrepiso, cabina, parabrisas, puertas)
cb = d['cabina']; xc0, xc1 = cb['x0'], cb['x1']
zc0 = zcub(xc0)
PV.hatch_lines(xc0, zc0, xc1, ZC, 0.2, 'ESTRUCTURA')
PV.rect(xc0, zc0, xc1, ZC, 'ESTRUCTURA', lw=35)
pb = cb['parabrisas']; xpb0, zpb0 = pb['base']; xpb1, zpb1 = pb['tope']
PV.poly([(xc0, ZC), (xc0, ZT), (xpb1, ZT), (xpb1, zpb1), (xpb0, zpb0), (xpb0, ZC)], 'ESTRUCTURA', lw=70)
PV.line(xc0, ZCI, xpb1, ZCI, 'ESTRUCTURA', lw=18)
PV.line(xpb0, zpb0, xpb1, zpb1, 'SEGURIDAD', lw=70)
PV.text(xpb1 + 0.7, 4.45, 'PARABRISAS 15° (tope a proa) laminado 12+12', 1.1, 'TEXTO', 'L'); PV.text(xpb1 + 0.7, 4.25, 'VISERA 0,31 m; sin spray rails', 1.1, 'TEXTO', 'L')
PV.line(xc0, ZC, xc1, ZC, 'ESTRUCTURA', lw=50)
PV.rect(12.2, ZC, 12.9, ZC + 0.85, 'EQUIPOS', lw=25); PV.text(12.55, ZC + 0.35, 'CONSOLA', 1.2, 'TEXTO', 'C')
PV.rect(8.0, ZC + 0.85, 11.7, ZC + 1.75, 'ESTRUCTURA', lt='DASHED', lw=13)
PV.text(9.85, 4.25, 'VENTANAS LATERALES', 1.4, 'TEXTO', 'C')
PV.text(10.0, 5.25, 'CUBIERTA DE SEÑALES / TECHO  NP +5,05', 1.6, 'TEXTO', 'C')
PV.rect(12.25, ZT, 12.55, ZT + 0.30, 'SEGURIDAD', lw=35); PV.text(12.4, ZT + 0.35, 'HONGO VENT. (brazola 0,30)', 1.0, 'SEGURIDAD', 'C')
PV.rect(11.5, ZC + 0.40, 12.1, ZC + 1.20, 'SEGURIDAD', lt='DASHED', lw=25); PV.text(11.8, ZC + 1.28, 'VENT. ESCAPE 0,60x0,80', 1.0, 'SEGURIDAD', 'C')
PV.text(10.25, 2.68, 'SOBREPISO DE CABINA (bajo piso z = 2,95)', 1.3, 'TEXTO', 'C')
for s in d['cabina']['salidas']:
    if s['id'] == 'S_LAT_E':
        PV.rect(s['x'] - 0.35, ZC, s['x'] + 0.35, ZC + s['alto'], 'SEGURIDAD', lt='DASHED', lw=25); PV.text(s['x'], ZC + s['alto'] + 0.1, '', 1)
        PV.text(s['x'], 5.0 - 0.15 - 1.2 + 0.0 + 0.0, '', 1)
        PV.text(s['x'], 4.85, 'PUERTA 700 x 1950 (abre afuera)', 1.1, 'SEGURIDAD', 'C')
    if s['id'] == 'S_TECHO':
        PV.rect(s['x'] - 0.25, ZT, s['x'] + 0.25, ZT + 0.45, 'SEGURIDAD', lw=35)  # unica brazola de 450 mm (R-12)
        PV.text(s['x'] + 0.35, ZT + 0.12, 'S_TECHO: brazola 450', 1.1, 'SEGURIDAD', 'L')
PV.line(xc0, ZC, xc0, ZCI, 'SEGURIDAD', lw=50)
# escalón de puertas laterales
PV.text(7.4, 2.25, 'umbral 494 (popa) / 484 (lat.)', 1.1, 'COTAS', 'R')
PV.text(10.55, 2.52, 'un paso, sin peldaños exteriores', 1.0, 'TEXTO', 'C')
cota_v(PV, 2.455, ZC, 7.25, '494', 0.0, h=1.2)
# butacas y personas sentadas
for b in cb['butacas']:
    if b['yc'] > 0 and b['id'] not in ('T1',): pass
rows = sorted({(b['x_respaldo'], b['x_frente']) for b in cb['butacas']})
for xr, xf in rows:
    PV.rect(xr, ZC, xf, ZC + 0.45, 'EQUIPOS', lw=25)
    PV.rect(xr - 0.02, ZC, xr + 0.08, ZC + 1.0, 'EQUIPOS', lw=25)
    persona_perfil(PV, xr + 0.30, ZC + 0.45, sentado=True, mirar=1)
# persona de pie en el pasillo de cabina
persona_perfil(PV, 10.55, ZC)
PV.text(10.55 + 0.45, 4.85, '', 1)
# mástil y techo
PV.line(7.8, ZT + 0.9, 12.8, ZT + 0.9, 'EQUIPOS', lw=25)
for x in np.arange(7.8, 12.81, 1.0): PV.line(x, ZT, x, ZT + 0.9, 'EQUIPOS', lw=18)
XM = d['cubierta']['mastil']['x']   # v11: 8,30 m (A3-96)
PV.line(XM, ZT, XM, ZM, 'EQUIPOS', lw=60)
PV.rect(XM - 0.25, ZM - 0.6, XM + 0.25, ZM - 0.3, 'EQUIPOS', lw=25); PV.circle(XM, ZM + 0.05, 0.06, 'EQUIPOS')
PV.line(XM, 6.6, XM + 0.5, 6.3, 'EQUIPOS', lw=13); PV.line(XM, 6.9, XM - 0.45, 6.6, 'EQUIPOS', lw=13)
PV.text(XM + 0.25, 7.85, 'MÁSTIL abatible (radar, VHF/AIS, luz de tope) tope +8,05', 1.4, 'TEXTO', 'L')
ladder_v(PV, 7.38, zc0, ZT, 0.3)
PV.text(7.2, 4.2, 'ESC. A TECHO', 1.2, 'TEXTO', 'R')
persona_perfil(PV, 10.2, ZT)
# --- pasamanos y cubierta
for x in np.arange(0.5, 17.01, 0.5):
    if 7.4 < x < 13.1 or 1.0 < x < 2.2: continue
    PV.line(x, zcub(x), x, zcub(x) + 0.9, 'EQUIPOS', lw=13)
PV.poly([(x, zcub(x) + 0.9) for x in np.arange(0.3, 1.001, 0.35)], 'EQUIPOS', lw=35); PV.poly([(x, zcub(x) + 0.9) for x in np.arange(2.2, 7.401, 0.5)], 'EQUIPOS', lw=35)
PV.poly([(x, zcub(x) + 0.9) for x in np.arange(13.0, 17.001, 0.5)], 'EQUIPOS', lw=35)
PV.text(3.0, zcub(3.0) + 1.0, 'PASAMANOS h = 0,90 m (x 0,3-1,0 y 2,2-17,0)', 1.4, 'TEXTO', 'L')
PV.poly([(x, float(c.zd(x)) - 0.45) for x in np.arange(0, 20.2, 0.5)], 'ESTRUCTURA', lt='DASHED', lw=13)
PV.text(17.3, 2.02, 'CINTÓN', 1.2, 'TEXTO', 'L')
# balsa, puesto, molinete
b = d['cubierta']['balsa']
PV.rect(b['x0'], b['z0'], b['x1'], b['z1'], 'SEGURIDAD', lw=35); PV.text((b['x0'] + b['x1']) / 2, b['z1'] + 0.1, 'BALSA 12 pers. (cuna c/ zafa hidrostática)', 1.3, 'TEXTO', 'C')
mo = EQ['MOLINETE']; PV.rect(mo['x0'], mo['z0'], mo['x1'], mo['z1'], 'EQUIPOS', lw=25); PV.text(mo['x1'] + 0.1, mo['z1'], 'MOLINETE', 1.3, 'TEXTO', 'L')
# areas de embarco
# personas en cubierta (popa y proa)
persona_perfil(PV, 2.8, zcub(2.8), mirar=1); persona_perfil(PV, 4.9, zcub(4.9), mirar=-1)
persona_perfil(PV, 14.0, zcub(14.0)); persona_perfil(PV, 17.3, zcub(17.3), mirar=1)
PV.text(2.8, zcub(2.8) + 1.9, 'persona h = 1,75 m', 1.3, 'PERSONAS', 'C')
# escotillas / escalas verticales
for k, xe in [('ESC_POP', 1.3), ('ESC_AUX2', 2.15), ('ESC_AUX', 4.35), ('ESC_E3', 5.7)]:
    zt = zcub(xe)
    PV.rect(xe - 0.3, zt - 0.04, xe + 0.3, zt, 'ESTRUCTURA', lw=35)   # tapa enrasada estanca (R-12)
    ladder_v(PV, xe, E['E1']['z_piso'] if k == 'ESC_POP' else (E['E3']['z_piso'] if k == 'ESC_E3' else E['E2']['z_piso']), zt - 0.05, 0.4)
PV.text(0.55, 3.35, 'ESC_POP', 1.2, 'TEXTO', 'L'); PV.text(2.15, 3.1, 'ESC_AUX2', 1.0, 'TEXTO', 'C'); PV.text(4.5, 3.0, 'ESC_AUX', 1.0, 'TEXTO', 'L'); PV.text(5.7, 3.35, 'ESC_E3 (escape)', 1.0, 'TEXTO', 'C')
PV.text(1.3, 2.85, 'tapa enrasada', 1.0, 'TEXTO', 'C')
ladder_v(PV, 15.6, 1.0, zcub(15.6), 0.4); ladder_v(PV, 13.8, 0.36, zcub(13.8) - 0.05, 0.5); PV.text(13.8, 3.1, 'ESC_EMERG 0,70x0,70', 1.0, 'SEGURIDAD', 'C'); PV.rect(13.25, zcub(13.25) - 0.04, 13.95, zcub(13.25), 'ESTRUCTURA', lw=35); PV.text(15.6, 2.05, '', 1)
PV.line(15.3, zcub(15.3), 15.9, zcub(15.9), 'ESTRUCTURA', lw=70)
PV.line(5.6, zcub(5.6), 7.4, zcub(7.4), 'ESTRUCTURA', lw=70)
PV.text(6.5, zcub(6.5) + 0.12, 'ESC. MOTORES (enrasada)', 1.2, 'TEXTO', 'C')
# --- sala de maquinas: motores, ejes, helices, timones
for m in d['sala_maquinas']['motores']:
    if m['id'] != 'ME_E': continue
    PV.rect(m['x0'], m['z0'], m['x1'], m['z1'], 'EQUIPOS', lw=35)
    PV.rect(m['x0'], m['z0'] + 0.1, m['x0'] + 0.7, m['z0'] + 0.9, 'EQUIPOS', lt='DASHED', lw=18)
    PV.text(7.75, 1.55, 'D16 MH 551 kW [NV]', 1.4, 'TEXTO', 'C'); PV.text(7.75, 1.35, '+ ZF 2050 A (caja z 0,73)', 1.2, 'TEXTO', 'C')
for m in d['sala_maquinas']['motores']:
    e = m['eje']
    PV.line(e['brida'][0], e['brida'][2], e['helice'][0], e['helice'][2], 'EQUIPOS', lw=70)
    break
ZH = VT.HUB
PV.line(1.3, ZH - 0.5, 1.3, ZH + 0.5, 'EQUIPOS', lw=90)
PV.poly([(1.3, ZH), (1.15, ZH - 0.2), (1.15, ZH + 0.2)], 'EQUIPOS', True, lw=13)
x_fin_t = dibuja_tunel_perfil(PV, VT)
PV.circle(1.3, ZH, 0.54, 'TUNEL', lt='DASHED', lw=25)
PV.text(2.1, -0.2, 'TÚNEL d/D 4 %% cielo z 0,770; α 12°; hasta x %.2f' % x_fin_t, 1.1, 'TEXTO', 'L')
PV.poly([(0.7, 0.10), (0.15, 0.10), (0.05, 0.6), (0.2, 1.0), (0.7, 1.0)], 'EQUIPOS', True, lw=35)
PV.line(0.4, 1.0, 0.4, 1.3, 'EQUIPOS', lw=50)
PV.line(1.875, 0.45, 1.875, 0.77, 'EQUIPOS', lw=50); PV.text(1.9, 0.30, 'ARBOTANTE x 1,875', 1.0, 'TEXTO', 'L'); PV.circle(3.66, 0.53, 0.05, 'EQUIPOS'); PV.text(3.75, 0.40, 'BOCINA x 3,66', 1.0, 'TEXTO', 'L')
PV.text(4.7, 0.32, 'EJE 7,33° (brida x=6,5)', 1.3, 'TEXTO', 'C', rot=8)
PV.text(0.25, -0.22, 'HÉLICE Ø 1,00 (x=1,3)', 1.2, 'TEXTO', 'L')
PV.text(0.0, 1.9, 'TIMÓN', 1.2, 'TEXTO', 'R')
# --- equipos E1, E2, E4, E5, E6
for k in ('BAT_E', 'TAB', 'CO2', 'SERVO_E', 'PANOL_E5_E', 'PANOL_E5_B1', 'PANOL_E5_B2', 'CAJA_CAD', 'CAJA_CAD_P'):
    e = EQ[k]
    PV.rect(e['x0'], e['z0'], e['x1'], e['z1'], 'EQUIPOS', lw=25)
lab = {'BAT_E': ('BAT x2', 4.7, 1.0), 'TAB': ('TAB', 3.04, 1.05), 'CO2': ('CO2', 3.10, 1.52),
       'SERVO_E': ('SERVO', 0.8, 1.2), 'PANOL_E5_E': ('PAÑOL DE PROA', 16.0, 1.3), 'CAJA_CAD': ('CAJA DE CADENAS', 19.0, 1.8)}
for k, (t, x, z) in lab.items(): PV.text(x, z, t, 1.1, 'TEXTO', 'C')
# tanques (proyeccion, fondo segun casco)
tk = {t['id']: t for t in d['tanques']}
for r in tanques_csv:
    x1, x2, y1, y2, z1, z2 = [float(r[k]) for k in ('x1', 'x2', 'y1', 'y2', 'z1', 'z2_tope')]
    yin = min(abs(y1), abs(y2)); pts = []
    for x in np.linspace(x1, x2, 12):
        zz = max(z1, z_en := 0.0)
        pts.append((x, z1))
    PV.rect(x1, z1 if z1 > 0.05 else 0.2, x2, z2, 'TANQUES', lw=35)
tt = {'COMB_ES': ('TC (E/B)', 3.75, 1.0), 'ACEITE_LIMPIO': ('', 0, 0), 'SENTINAS_LODOS': ('TSL', 9.1, 0.12), 'AGUA_DULCE': ('TAD', 11.6, 0.35),
      'AGUAS_NEGRAS': ('TAN', 10.7, 0.5), 'AGUAS_GRISES': ('TAG', 11.8, 0.5)}
PV.text(3.75, 0.65, 'TC E/B', 1.3, 'TEXTO', 'C'); PV.text(3.75, 0.48, 'COMBUSTIBLE', 1.1, 'TEXTO', 'C')
PV.text(3.85, 1.2, 'TAC', 1.0, 'TEXTO', 'C'); PV.text(9.1, 0.4, 'TSL', 1.1, 'TEXTO', 'C')
PV.text(10.7, 0.45, 'TAD', 1.1, 'TEXTO', 'C'); PV.text(11.6, 0.2, 'TAN / TAG', 1.1, 'TEXTO', 'C')
# escalera a sala de maquinas y personas en espacios de servicio
ESCD = {e['id']: e for e in d['escaleras']}
stair_json(PV, ESCD['ESC_SM']); stair_json(PV, ESCD['ESC_ALOJ'])
PV.text(8.1, 3.6, 'ESC_SM 51,3° (10 peldaños)', 1.1, 'ESCALERAS', 'R'); PV.text(11.9, 3.7, 'ESC_ALOJ 59,3° (11 peldaños)', 1.1, 'ESCALERAS', 'L')
for cu in d['alojamiento']['cuchetas'][:1]:
    PV.rect(cu['x0'], cu['z_base'], cu['x1'], cu['z_colchon'], 'EQUIPOS', lw=35); PV.text(11.2, 1.18, 'CUCHETA 2,00x0,75', 1.0, 'TEXTO', 'C')
_ck = d['cocina']; _tl = d['toilette']
PV.rect(_ck['x0'], _ck['z_base'], _ck['x1'], _ck['z_mesada'], 'EQUIPOS', lw=25); PV.text((_ck['x0'] + _ck['x1']) / 2, _ck['z_mesada'] + 0.08, 'COCINA (mesada +1,26)', 1.0, 'TEXTO', 'C')
PV.rect(_tl['x0'], _tl['z_solado'], _tl['x1'], _tl['z_solado'] + 1.0, 'EQUIPOS', lt='DASHED', lw=25); PV.text((_tl['x0'] + _tl['x1']) / 2, _tl['z_solado'] + 1.08, 'TOILETTE (babor)', 1.0, 'TEXTO', 'C')
PV.line(10.0, 0.36, 14.0, 0.36, 'ESTRUCTURA', lw=50); PV.text(12.5, 0.45, 'pasillo rebajado +0,36', 1.0, 'COTAS', 'C')
persona_perfil(PV, 6.85, 0.7)
persona_agachada(PV, 1.55, 1.0, 1); persona_agachada(PV, 3.55, 0.9, 1)
PV.text(1.6, 2.35, 'E1 h neta 1,42 m', 1.0, 'PERSONAS', 'C'); PV.text(3.6, 2.35, 'E2 h neta 1,48 m', 1.0, 'PERSONAS', 'C')
persona_perfil(PV, 13.0, 0.36); persona_perfil(PV, 17.3, 1.0)
PV.text(13.0, 2.4, 'h = 1,75 m', 1.2, 'PERSONAS', 'C')
# --- cuadernas y cotas bajo la línea base
for k in range(0, 43):
    PV.line(k * 0.5, 0, k * 0.5, -0.1 if k % 2 else -0.18, 'COTAS')
    if k % 4 == 0 and k * 0.5 <= 21: PV.text(k * 0.5, -0.45, '#%d' % k, 1.3, 'TEXTO', 'C')
for m in d['mamparos']:
    x = m['x']
    PV.line(x, -0.2, x, -0.95 if m['id'] != 'BH0' else -0.95, 'ESTRUCTURA', lw=35)
    PV.text(x, -1.3, '%s #%d' % (m['id'] if m['id'] != 'BH0' else 'Ppp/Espejo', m['cuaderna']), 1.5, 'TEXTO', 'C')
    PV.text(x, -1.65, 'x=%.1f' % x, 1.2, 'TEXTO', 'C')
PV.line(Lw, -0.2, Lw, -0.95, 'ESTRUCTURA', lw=35); PV.text(Lw, -1.3, 'Ppr #39', 1.5, 'TEXTO', 'C')
# regla de niveles de piso
niv = [(0.0, 'LB  +0,00'), (0.36, 'E4 +0,36'), (0.7, 'E3 +0,70'), (0.9, 'E2 +0,90'), (0.98, 'FD +0,98'), (1.0, 'E1/E5 +1,00'), (1.4, 'E6 +1,40'),
       (2.45, 'CUBIERTA +2,45'), (ZC, 'CABINA +2,95'), (ZCI, 'CIELORR. +4,95'), (ZT, 'TECHO +5,05'), (ZM, 'MÁSTIL +8,05')]
XR = 21.5
PV.line(XR, 0, XR, ZM, 'COTAS', lw=25)
lastz = -1
pos = []
for z, t in niv:
    zl = max(z, lastz + 0.22); lastz = zl; pos.append((z, zl, t))
for z, zl, t in pos:
    PV.line(XR - 0.15, z, XR + 0.15, z, 'COTAS', lw=35)
    PV.line(XR + 0.15, z, XR + 0.45, zl, 'COTAS', lw=9)
    PV.text(XR + 0.5, zl - 0.04, t, 1.3, 'COTAS', 'L')
# cotas verticales
cota_v(PV, 0, 2.45, -0.6, 'D 2 450', -0.0)
cota_v(PV, ZC, ZCI, 13.7, 'h neta 2 000', 0.0)

# =========================================================== PLANTA CUBIERTA PRINCIPAL
ESC0 = {e['id']: e for e in d['escaleras']}
DV = V(msp, 35, 278)
paper(msp, 35, 346, 'PLANTA DE CUBIERTA PRINCIPAL', 5, 'TEXTO')
hd = lambda x: float(c.hd(x))
xx = np.arange(XA, XT + 0.005, 0.05)
for sg in (1, -1):
    DV.poly([(x, sg * hd(x)) for x in xx], 'CASCO', lw=70)
    DV.poly([(x, sg * (hd(x) + 0.275)) for x in np.arange(XA, 20.3, 0.05)], 'ESTRUCTURA', lt='DASHED', lw=25)
DV.line(XA, -hd(0), XA, hd(0), 'CASCO', lw=70)
DV.text(15.0, 3.1, 'CINTÓN PERIMETRAL (BOA 6,55 m)', 1.4, 'TEXTO', 'L')
DV.line(-1.2, 0, 22.2, 0, 'EJES')
for sg in (1, -1):
    for (a_, b_) in d['cubierta']['pasamanos']['tramos']:
        DV.poly([(x, sg * (hd(x) - 0.1)) for x in np.arange(a_, b_ + 0.001, 0.1)], 'EQUIPOS', lw=35)
        for x in np.arange(a_, b_ + 0.01, 1.5): DV.circle(x, sg * (hd(x) - 0.1), 0.04, 'EQUIPOS')
DV.text(9.5, 2.72, 'PASAMANOS h 0,90 (x 0,3-1,0 y 2,2-17,0)', 1.3, 'TEXTO', 'C')
for m in d['mamparos']:
    x = m['x']
    DV.line(x, -hd(x), x, hd(x), 'ESTRUCTURA', lt='DASHDOT', lw=13)
for k, a in d['cubierta']['areas_embarco'].items():
    x0, x1 = a['x0'], a['x1']
    DV.rect(x0 + 0.1, -2.2 if k == 'popa' else -1.8, x1 - 0.1 if k == 'popa' else 17.0, 2.2 if k == 'popa' else 1.8, 'SEGURIDAD', lt='DASHED', lw=18)
DV.text(3.5, 1.5, 'ÁREA DE EMBARCO POPA', 1.4, 'SEGURIDAD', 'C'); DV.text(3.5, 1.25, '39,4 m²', 1.3, 'SEGURIDAD', 'C')
DV.text(15.3, 1.5, 'ÁREA DE EMBARCO PROA', 1.4, 'SEGURIDAD', 'C'); DV.text(15.3, 1.25, '25,3 m²', 1.3, 'SEGURIDAD', 'C')
for p in d['cubierta']['puertas_embarco']:
    if p['id'].startswith('PE_POP'):
        DV.line(p['x0'], np.sign(p['y']) * (hd(1.6) - 0.1), p['x1'], np.sign(p['y']) * (hd(1.6) - 0.1), 'SEGURIDAD', lw=70)
DV.text(1.6, -2.82, 'PUERTAS DE EMBARCO 1,2 m', 1.2, 'TEXTO', 'C'); DV.text(1.6, 2.85, 'PE_POP_E', 1.2, 'TEXTO', 'C')
DV.line(17.0, -hd(17) + 0.1, 17.0, hd(17) - 0.1, 'SEGURIDAD', lw=70)
# cabina
DV.poly(cb['planta_exterior'], 'ESTRUCTURA', True, lw=70)
DV.text(10.2, 0.75, 'CABINA / TIMONERA', 1.6, 'TEXTO', 'C'); DV.text(10.2, 0.45, 'NP +2,95', 1.3, 'COTAS', 'C')
DV.text(10.2, 0.15, '(11 butacas, ver planta)', 1.2, 'TEXTO', 'C')
for p in (cb['salidas']):
    if p['id'] in ('S_LAT_E', 'S_LAT_B'): DV.rect(p['x'] - 0.35, p['y'] - 0.04, p['x'] + 0.35, p['y'] + 0.04, 'SEGURIDAD', lw=50)
    if p['id'] == 'S_POP': DV.rect(p['x'] - 0.04, -0.35, p['x'] + 0.04, 0.35, 'SEGURIDAD', lw=50)
for e in d['cubierta']['escotillas_motores']:
    DV.rect(e['x0'], e['y0'], e['x1'], e['y1'], 'ESTRUCTURA', lw=35); DV.line(e['x0'], e['y0'], e['x1'], e['y1'], 'ESTRUCTURA', lw=13); DV.line(e['x0'], e['y1'], e['x1'], e['y0'], 'ESTRUCTURA', lw=13)
for e in d['cubierta']['escotillas_motores']:
    for xcz in e['cancamos']['x']: DV.circle(xcz, e['cancamos']['y'], 0.07, 'SEGURIDAD', lw=50)
DV.text(6.4, 1.88, 'PARCHE DE CUBIERTA 2,20 x 1,30 (ESC_MOT_E)', 1.0, 'TEXTO', 'C'); DV.text(6.4, -2.0, 'PARCHE 2,20 x 1,30 (ESC_MOT_B)', 1.0, 'TEXTO', 'C')
DV.text(6.4, 0.0, '2 cáncamos SWL ≥ 2 t por línea (O)', 0.9, 'SEGURIDAD', 'C')
for k_ in ('ESC_POP', 'ESC_AUX2', 'ESC_AUX', 'ESC_E3', 'ESC_EMERG', 'ESC_PP'):
    ab = ESC0[k_]['abertura']
    DV.rect(ab['x0'], ab['y0'], ab['x1'], ab['y1'], 'ESCALERAS', lw=35)
    DV.line(ab['x0'], ab['y0'], ab['x1'], ab['y1'], 'ESCALERAS', lw=13); DV.line(ab['x0'], ab['y1'], ab['x1'], ab['y0'], 'ESCALERAS', lw=13)
    DV.text((ab['x0'] + ab['x1']) / 2, ab['y1'] + 0.12, k_ + (' (escape)' if k_ in ('ESC_E3', 'ESC_EMERG', 'ESC_AUX2') else ''), 1.0, 'TEXTO', 'C')
DV.rect(7.2, -1.5, 7.5, -1.1, 'ESCALERAS', lw=35)
for z in np.arange(-1.45, -1.1, 0.1): DV.line(7.2, z, 7.5, z, 'ESCALERAS', lw=13)
DV.text(7.35, -1.75, 'ESC. EXT. A TECHO', 1.1, 'TEXTO', 'C')
DV.text(15.3, 0.5, 'BALSA 12 p.', 1.2, 'TEXTO', 'C')
pr = d['cubierta']['puesto_reunion']; DV.rect(pr['x0'], pr['y0'], pr['x1'], pr['y1'], 'SEGURIDAD', lt='DASHED', lw=35)
DV.text(15.0, -2.62, 'PUESTO DE REUNIÓN 3,9 m²', 1.3, 'SEGURIDAD', 'C')
mo = EQ['MOLINETE']; DV.rect(mo['x0'], mo['y0'], mo['x1'], mo['y1'], 'EQUIPOS', lw=35); DV.text(19.3, 0.5, 'MOLINETE', 1.2, 'TEXTO', 'C')
# personas
for (x, y, rot) in [(3.0, 0.9, 90), (5.0, -1.3, 0), (15.0, -1.5, 0), (16.0, -2.0, 0), (11.5, 2.35, 90), (17.3, 1.4, 0)]:
    persona_planta(DV, x, y, rot)
DV.text(3.0, 1.35, 'h = 1,75 m', 1.2, 'PERSONAS', 'C')
cota_v(DV, 1.6, 1.6 + 1.226, 12.95, 'pasillo lateral libre 1 226 (mín.)', 0.35)
DV.text(-1.0, 2.0, 'ESTRIBOR', 1.5, 'TEXTO', 'R'); DV.text(-1.0, -2.0, 'BABOR', 1.5, 'TEXTO', 'R')

# =========================================================== PLANTA BAJO CUBIERTA
ESCD2 = {e['id']: e for e in d['escaleras']}
BV = V(msp, 35, 132)
paper(msp, 35, 205, 'PLANTA BAJO CUBIERTA (sala de máquinas, tanques, pañoles, pique)', 5, 'TEXTO')
for sg in (1, -1):
    BV.poly([(x, sg * hd(x)) for x in xx], 'CASCO', lw=35)
    BV.poly([(x, sg * float(c.hc(x))) for x in xx if c.hc(x) > 0.003], 'CASCO', lt='DASHED', lw=18)
    dw = [(float(x), sg * float(y)) for x, y in zip(np.arange(0.05, 20.3, 0.05), c.semimanga(np.arange(0.05, 20.3, 0.05), T)) if not np.isnan(y)]
    BV.poly(dw, 'CASCO', lt='DASHDOT', lw=18, color=4)
BV.line(XA, -hd(0), XA, hd(0), 'CASCO', lw=70)
BV.line(-1.2, 0, 22.2, 0, 'EJES')
for m in d['mamparos']:
    x = m['x']
    if m['id'] == 'BH0': continue
    BV.line(x, -float(c.hd(x)), x, float(c.hd(x)), 'ESTRUCTURA', lw=70)
    BV.text(x, 3.15, '%s #%d' % (m['id'], m['cuaderna']), 1.4, 'TEXTO', 'C')
for k, e in E.items():
    BV.text((e['x0'] + min(e['x1'], 20.5)) / 2, -3.3, '%s  NP +%.2f' % (k, e['z_piso']), 1.4, 'COTAS', 'C')
    BV.text((e['x0'] + min(e['x1'], 20.5)) / 2, -3.6, {'E1': 'SERVO/TIMONES', 'E2': 'AUXILIARES + COMBUSTIBLE', 'E3': 'SALA DE MÁQUINAS', 'E4': 'ALOJAMIENTO (2 cuchetas, cocina, toilette)',
                                                    'E5': 'PAÑOL DE PROA', 'E6': 'PIQUE'}[k], 1.3, 'TEXTO', 'C')
# tanques (planta con recorte de casco)
for r in tanques_csv:
    x1, x2, y1, y2, z1, z2 = [float(rr) for rr in [r[k] for k in ('x1', 'x2', 'y1', 'y2', 'z1', 'z2_tope')]]
    sg = 1 if y1 >= 0 or (y1 + y2) > 0 else -1
    ya, yb = sorted([abs(y1), abs(y2)])
    xs_ = np.linspace(x1, x2, 9)
    ymax = [min(yb, float(c.semimanga(x, z2 - 0.02)[0]) - 0.03) if not np.isnan(c.semimanga(x, z2 - 0.02)[0]) else yb for x in xs_]
    pts = [(x, sg * ya) for x in xs_] + [(x, sg * ym) for x, ym in zip(xs_[::-1], ymax[::-1])]
    BV.poly(pts, 'TANQUES', True, lw=50)
labs = {'COMB_ES': ('TC-E', 3.75, 2.5), 'COMB_BR': ('TC-B', 3.75, -2.5), 'ACEITE_LIMPIO': ('TAC-L', 3.85, -0.8), 'ACEITE_SUCIO': ('TAC-S', 3.85, 0.8),
        'SENTINAS_LODOS': ('TSL', 9.1, -0.62), 'AGUA_DULCE': ('TAD', 10.7, 1.35), 'AGUAS_NEGRAS': ('TAN', 11.6, -1.35), 'AGUAS_GRISES': ('TAG', 11.6, 1.35)}
nom = {'COMB_ES': 'Combustible Er', 'COMB_BR': 'Combustible Br', 'ACEITE_LIMPIO': 'Ac. limpio', 'ACEITE_SUCIO': 'Ac. sucio', 'SENTINAS_LODOS': 'Sentinas',
       'AGUA_DULCE': 'Agua dulce', 'AGUAS_NEGRAS': 'A. negras', 'AGUAS_GRISES': 'A. grises'}
for r in tanques_csv:
    t, x, y = labs[r['tanque']]
    BV.text(x, y + 0.05, t, 1.3, 'TEXTO', 'C'); BV.text(x, y - 0.18, '%d L' % round(float(r['V_geom_L'])), 1.1, 'TEXTO', 'C')
# equipos
for k in ('BAT_E', 'BAT_B', 'TAB', 'CO2', 'SERVO_E', 'SERVO_B', 'PANOL_E5_E', 'PANOL_E5_B1', 'PANOL_E5_B2', 'CAJA_CAD', 'CAJA_CAD_P'):
    e = EQ[k]
    BV.rect(e['x0'], e['y0'], e['x1'], e['y1'], 'EQUIPOS', lw=35)
lab2 = {'BAT_E': ('BAT x2', 4.7, 0.8), 'BAT_B': ('BAT x2', 4.7, -0.8), 'TAB': ('TAB', 3.04, 0.95), 'CO2': ('CO2', 3.10, -0.90),
        'SERVO_E': ('SERVO', 0.8, 1.25), 'SERVO_B': ('SERVO', 0.8, -1.25), 'PANOL_E5_E': ('PAÑOL PROA', 16.0, 0.72), 'PANOL_E5_B2': ('PAÑOL PROA', 16.85, -0.72), 'CAJA_CAD': ('CAJA CAD.', 19.0, 0.0)}
for k, (t, x, y) in lab2.items(): BV.text(x, y, t, 1.1, 'TEXTO', 'C')
# A3-118: pañol E5 con chaflán de fondo (esquina inferior exterior cortada desde x 16,35 siguiendo el forro a z 1,0, claro 0,03 m)
for sg_ in (1, -1):
    xs_ch = np.arange(16.35, 17.81, 0.05)
    pts_ch = [(x, sg_ * min(1.0, float(c.semimanga(x, 1.0)[0]) - 0.03)) for x in xs_ch if not np.isnan(c.semimanga(x, 1.0)[0])]
    if len(pts_ch) > 2: BV.poly(pts_ch, 'EQUIPOS', lt='DASHED', lw=25)
BV.text(17.0, 1.12, 'chaflán de fondo (forro a z 1,0)', 1.0, 'TEXTO', 'C')
for m in d['sala_maquinas']['motores']:
    BV.rect(m['x0'], m['y0'], m['x1'], m['y1'], 'EQUIPOS', lw=50)
    BV.rect(m['x0'], m['y0'], m['x0'] + 0.7, m['y1'], 'EQUIPOS', lt='DASHED', lw=18)
    e = m['eje']
    BV.line(e['brida'][0], e['brida'][1], e['helice'][0], e['helice'][1], 'EQUIPOS', lw=70)
    BV.line(1.3, e['helice'][1] - 0.45, 1.3, e['helice'][1] + 0.45, 'EQUIPOS', lw=90)
    BV.circle(0.4, e['helice'][1], 0.05, 'EQUIPOS')
    BV.rect(0.1, e['helice'][1] - 0.04, 0.7, e['helice'][1] + 0.04, 'EQUIPOS', lw=35)
    BV.text(7.75, m['y0'] + 0.55 if m['y0'] > 0 else m['y1'] - 0.55, 'D16 MH 551 kW + ZF 2050 A', 1.1, 'TEXTO', 'C')
BV.text(0.4, 2.35, 'TIMÓN', 1.1, 'TEXTO', 'C'); BV.text(1.3, 2.45, 'HÉLICE Ø1,00 (ejes ∥ crujía)', 1.1, 'TEXTO', 'C')
dibuja_tunel_planta(BV, VT); BV.text(2.2, -1.95, 'TÚNEL (vacío local en el fondo)', 1.0, 'TEXTO', 'C')
# escalera a sala de maquinas en planta
for k_, (tx_, ty_) in (('ESC_SM', (8.9, 0.5)), ('ESC_ALOJ', (11.2, 0.55))):
    e_ = ESCD2[k_]; ap = e_['abertura_piso']
    BV.rect(ap['x0'], ap['y0'], ap['x1'], ap['y1'], 'ESCALERAS', lw=35)
    for p_ in e_['peldanos']: BV.line(p_['x'], ap['y0'], p_['x'], ap['y1'], 'ESCALERAS', lw=13)
    BV.line(e_['peldanos'][0]['x'], e_['y'], e_['peldanos'][-1]['x'], e_['y'], 'ESCALERAS', lw=18)
    BV.text(tx_, ty_, k_ + (' 51,3° (sube a cabina)' if k_ == 'ESC_SM' else ' 59,3° (sube a cabina)'), 1.0, 'ESCALERAS', 'C')
for k_ in ('ESC_POP', 'ESC_AUX2', 'ESC_AUX', 'ESC_E3', 'ESC_EMERG', 'ESC_PP'):
    ab = ESCD2[k_]['abertura']; BV.rect(ab['x0'], ab['y0'], ab['x1'], ab['y1'], 'ESCALERAS', lw=35)
    BV.text((ab['x0'] + ab['x1']) / 2, ab['y0'] - 0.25, k_, 0.9, 'TEXTO', 'C')
for cu in d['alojamiento']['cuchetas']:
    BV.rect(cu['x0'], cu['y0'], cu['x1'], cu['y1'], 'EQUIPOS', lw=50); BV.text((cu['x0'] + cu['x1']) / 2, (cu['y0'] + cu['y1']) / 2, cu['id'] + ' 2,00x0,75', 1.0, 'TEXTO', 'C')
_ck = d['cocina']; _tl = d['toilette']
BV.rect(_ck['x0'], _ck['y0'], _ck['x1'], _ck['y1'], 'ESTRUCTURA', lw=35)
for k_, (bx0, bx1, by0, by1) in _ck['bloques'].items():
    BV.rect(bx0, by0, bx1, by1, 'EQUIPOS', lw=25); BV.text((bx0 + bx1) / 2, (by0 + by1) / 2, {'heladera': 'HEL.', 'pileta': 'PIL.', 'anafe': 'ANAFE'}[k_], 0.8, 'TEXTO', 'C')
BV.text((_ck['x0'] + _ck['x1']) / 2, _ck['y1'] + 0.1, 'COCINA 1,35x0,50 (E4)', 0.9, 'TEXTO', 'C')
BV.rect(_tl['x0'], _tl['y0'], _tl['x1'], _tl['y1'], 'ESTRUCTURA', lw=35)
for k_, nm_ in (('inodoro', 'WC'), ('lavamanos', 'LAV')):
    o_ = _tl[k_]; BV.rect(o_['x'] - o_['dx'] / 2, o_['y'] - o_['dy'] / 2, o_['x'] + o_['dx'] / 2, o_['y'] + o_['dy'] / 2, 'EQUIPOS', lw=25); BV.text(o_['x'], o_['y'], nm_, 0.8, 'TEXTO', 'C')
BV.text((_tl['x0'] + _tl['x1']) / 2, _tl['y0'] - 0.25, 'TOILETTE 1,40x0,90 (E4)', 0.9, 'TEXTO', 'C')
BV.rect(10.0, -0.55, 13.9, 0.55, 'ESTRUCTURA', lt='DASHED', lw=18); BV.text(12.9, 0.62, 'pasillo rebajado +0,36 (1,10)', 0.9, 'COTAS', 'C')
for (x, y, rot) in [(6.85, 0.0, 90), (13.0, 0.0, 90), (17.3, 1.4, 0)]:
    persona_planta(BV, x, y, rot)
cota_v(BV, -0.55, 0.55, 8.7, 'pasillo 1 100', 0.0)
BV.text(0.0, 0.0, '', 1)
BV.text(0.0, -3.7, '', 1)

# =========================================================== PLANTA DE CABINA / TIMONERA
CV = V(msp, 350, 522)
paper(msp, 480, 570, 'PLANTA DE CABINA / TIMONERA (NP +2,95)', 4, 'TEXTO')
CV.poly(cb['planta_exterior'], 'ESTRUCTURA', True, lw=70)
CV.poly([(7.6, -1.5), (12.1, -1.5), (12.9, -0.95), (12.9, 0.95), (12.1, 1.5), (7.6, 1.5)], 'ESTRUCTURA', True, lw=18)
co = cb['consola']; CV.rect(co['x0'], co['y0'], co['x1'], co['y1'], 'EQUIPOS', lw=35); CV.text(12.55, 0, 'CONSOLA', 1.4, 'TEXTO', 'C', rot=90)
for bt in cb['butacas']:
    yc = bt['yc']; xr, xf = bt['x_respaldo'], bt['x_frente']
    CV.rect(xr, yc - 0.225, xf, yc + 0.225, 'EQUIPOS', lw=35)
    CV.rect(xr, yc - 0.225, xr + 0.08, yc + 0.225, 'EQUIPOS', lw=35)
    persona_planta(CV, xr + 0.30, yc, 90)
    CV.text(xf - 0.06, yc - 0.05, bt['id'], 1.1, 'TEXTO', 'C')
CV.text(8.4, 0.0, '', 1)
CV.text(10.2, 1.85, 'Cocina y toilette: BAJO CUBIERTA (E4, A3-104)', 1.0, 'TEXTO', 'C')
# escaleras ESC_SM y ESC_ALOJ (aberturas del piso)
for k_ in ('ESC_SM', 'ESC_ALOJ'):
    e_ = ESC0[k_]; ap = e_['abertura_piso']
    CV.rect(ap['x0'], ap['y0'], ap['x1'], ap['y1'], 'ESCALERAS', lw=35)
    for p_ in e_['peldanos']: CV.line(p_['x'], ap['y0'], p_['x'], ap['y1'], 'ESCALERAS', lw=9)
    CV.text((ap['x0'] + ap['x1']) / 2, ap['y1'] + 0.08, k_ + ' (tapa con traba)', 0.9, 'ESCALERAS', 'C')
for s_ in cb['salidas']:
    if s_['id'] in ('S_VENT_E', 'S_VENT_B'):
        sg_ = 1 if s_['y'] > 0 else -1
        CV.rect(11.5, sg_ * 1.6 - 0.05, 12.1, sg_ * 1.6 + 0.05, 'SEGURIDAD', lw=50); CV.text(11.8, sg_ * 1.6 + sg_ * 0.2, 'VENT. ESCAPE 0,60x0,80', 0.9, 'SEGURIDAD', 'C')
# puertas con arco de giro
for s in cb['salidas']:
    if s['id'] == 'S_POP':
        CV.rect(7.46, -0.35, 7.54, 0.35, 'SEGURIDAD', lw=50)
    if s['id'] in ('S_LAT_E', 'S_LAT_B'):
        sg = 1 if s['y'] > 0 else -1
        CV.line(s['x'] - 0.35, s['y'], s['x'] + 0.35, s['y'], 'SEGURIDAD', lw=70)
        arc = [(s['x'] - 0.35 + 0.7 * math.sin(a), s['y'] - sg * 0.7 * (1 - math.cos(a)) + 0) for a in np.linspace(0, math.pi / 2, 12)]
        CV.poly([(s['x'] - 0.35 + 0.7 * math.cos(a), s['y'] - sg * 0.7 * math.sin(a)) for a in np.linspace(0, math.pi / 2, 12)], 'SEGURIDAD', lw=13)
        CV.text(s['x'] + 0.45, s['y'] + (0.12 if sg > 0 else -0.3), 'PUERTA 700x1950 (abre afuera)', 0.9, 'SEGURIDAD', 'L')
CV.rect(9.1 - 0.3, -0.3, 9.1 + 0.3, 0.3, 'SEGURIDAD', lt='DASHED', lw=25)
# cotas de pasillos
cota_v(CV, -0.35, 0.35, 8.82, '700', 0.0)
cota_h(CV, 10.14, 10.90, 0.35, '710', 0.0)
cota_h(CV, 7.5, 13.0, -1.6, '5 500', -0.3); cota_v(CV, -1.6, 1.6, 7.5, '3 200', -0.3)
# =========================================================== PLANTA TECHO
RV = V(msp, 350, 428)
paper(msp, 480, 468, 'PLANTA DE TIMONERA / TECHO (CUBIERTA DE SEÑALES NP +5,05)', 4, 'TEXTO')
RV.rect(7.8, -1.6, 12.8, 1.6, 'ESTRUCTURA', lw=70)
RV.poly(cb['planta_exterior'], 'ESTRUCTURA', True, lt='DASHED', lw=13)
RV.rect(7.9, -1.5, 12.7, 1.5, 'EQUIPOS', lt='DASHED', lw=25)
RV.text(10.3, 1.18, 'BARANDILLA h 0,90', 1.1, 'TEXTO', 'C')
RV.circle(8.7, 0, 0.15, 'EQUIPOS', lw=50); RV.line(8.55, 0, 8.85, 0, 'EQUIPOS', lw=25); RV.line(8.7, -0.15, 8.7, 0.15, 'EQUIPOS', lw=25)
RV.rect(9.1 - 0.3, -0.3, 9.1 + 0.3, 0.3, 'SEGURIDAD', lw=50); RV.text(9.45, 0.4, 'S_TECHO 0,36 m² (brazola 450)', 1.1, 'SEGURIDAD', 'L')
for hg in d['alojamiento']['ventilacion']['hongos']:
    RV.circle(hg['x'], hg['y'], 0.15, 'SEGURIDAD', lw=50); RV.text(hg['x'], hg['y'] + (0.25 if hg['y'] > 0 else -0.4), 'HONGO', 1.0, 'SEGURIDAD', 'C')
RV.rect(10.7, -0.275, 11.25, 0.275, 'EQUIPOS', lw=35); RV.text(10.95, 0.4, 'luz de búsqueda', 1.1, 'TEXTO', 'C')
RV.rect(7.3, -1.45, 7.55, -1.05, 'ESCALERAS', lw=35)
for z in np.arange(-1.4, -1.05, 0.1): RV.line(7.3, z, 7.55, z, 'ESCALERAS', lw=13)
RV.text(7.4, -1.7, 'ESC. EXT. A TECHO', 1.1, 'TEXTO', 'L')
persona_planta(RV, 11.9, -0.9, 0)
cota_h(RV, 7.8, 12.8, -1.6, '5 000', -0.3)

# =========================================================== CUADROS
def tabla(x0, y0, titulo, cols, filas, rh=5.0, h=2.1):
    wtot = sum(w for _, w in cols)
    paper(msp, x0, y0 + 2, titulo, 3, 'TEXTO')
    paper_rect(msp, x0, y0 - rh * (len(filas) + 1), x0 + wtot, y0, 'TABLA', 25)
    xx_ = x0
    for nm, w in cols:
        paper(msp, xx_ + 1.5, y0 - rh + 1.4, nm, h, 'TEXTO')
        xx_ += w
        if xx_ < x0 + wtot - 0.1: paper_line(msp, xx_, y0 - rh * (len(filas) + 1), xx_, y0, 'TABLA', 13)
    paper_line(msp, x0, y0 - rh, x0 + wtot, y0 - rh, 'TABLA', 25)
    for j, f in enumerate(filas):
        xx_ = x0
        for (nm, w), s in zip(cols, f):
            paper(msp, xx_ + 1.5, y0 - rh * (j + 2) + 1.4, s, h, 'TEXTO'); xx_ += w
        if j: paper_line(msp, x0, y0 - rh * (j + 1), x0 + wtot, y0 - rh * (j + 1), 'TABLA', 5)

# características principales
carac = [('Eslora total LOA', '21,00 m'), ('Eslora en flotación Lw = Lpp', '19,50 m'), ('Manga B (BOA con cintón)', '6,00 m (6,55 m)'),
         ('Puntal D (en x = 9,75 m)', '2,45 m'), ('Δ plena carga', '34,40 t (casco 10,9-14,3 t: 32,56-36,47 t)'), ('Calado T diseño (Lw/2, con asiento) / navegacional', '0,976 m / 1,28 m'),
         ('Condición de salida / llegada', 'Δ 33,98 t; T 0,968 m / Δ 30,73 t; T 0,940 m'), ('Rosca (casco Al 12,5 t, banda 10,9-14,3 t) / porte bruto', '28,61 t (margen 3,73 t) / 5,80 t'),
         ('Propulsión (hélices de paso fijo)', '2 x D16 MH 551 kW [NV] + ZF 2050 A; 2 x 5 palas Ø 1,00 m, 770 rpm, en túnel'), ('P_B servicio / MCR req. / V al 90 % MCR', '977 kW / 1 118 kW (referencia) / 23,9 kn calma (21,8 kn con +15 %)'),
         ('Consumo de diseño a 21 kn', '247 L/h = 11,77 L/MN (referencia / orden de magnitud)'), ('Combustible útil (tanque 2 x 2 305 L geom.)', '4 315 L (3,67 t)'), ('Autonomía a 21 kn', '367 MN (306 MN con 20 % de reserva)'),
         ('Personas', '11 (8 prácticos + 3 trip.)'), ('Zona / reglas', 'Bahía Blanca - Río de la Plata / Ord. 4-17 (Ag. 2)'),
         ('KG / KMt plena carga / GMt sólido', '1,798 m / 4,622 m (con asiento) / GMc 2,82 m (llegada 2,44 m) [C4 v3.1]'), ('Asiento plena carga / LCG', '8,0 cm por popa (0,24°) / 8,226 m [C4 v3.1]'),
         ('Piso de cabina / umbral de puertas', '+2,95 m / 494 mm (popa), 484 mm (lat.)'), ('Alojamiento E4', '2 cuchetas 2,00 x 0,75 m; piso +0,36 m'),
         ('Eje / ψ / caja motor-reductor', 'ε 7,33° / ψ 11,32° / ejes ∥ crujía; túnel d/D 4 %'), ('Parabrisas / mantenimiento E3', '15° tope a proa + visera; parche 2,2 x 1,3 m, cáncamos ≥ 2 t')]
tabla(636, 572, 'CUADRO DE CARACTERÍSTICAS PRINCIPALES (valores canónicos C0)', [('Característica', 82), ('Valor', 113)], carac, 4.5, 1.9)
# tanques
filasT = []
nm2 = {'COMB_ES': 'TC-E Combustible Er', 'COMB_BR': 'TC-B Combustible Br', 'ACEITE_LIMPIO': 'TAC-L Aceite limpio', 'ACEITE_SUCIO': 'TAC-S Aceite sucio',
       'SENTINAS_LODOS': 'TSL Sentinas y lodos', 'AGUA_DULCE': 'TAD Agua dulce', 'AGUAS_NEGRAS': 'TAN Aguas negras', 'AGUAS_GRISES': 'TAG Aguas grises'}
tot = 0
for r in tanques_csv:
    filasT.append([nm2[r['tanque']], '%d' % round(float(r['V_geom_L'])), '%d' % round(float(r['V_neto98_L'])), '%.1f-%.1f' % (float(r['x1']), float(r['x2']))])
tabla(478, 372, 'CUADRO DE TANQUES (capacidades, litros)', [('Tanque', 52), ('V geom.', 20), ('V neto 98 %', 24), ('x [m]', 22)], filasT, 5.0, 2.0)
paper(msp, 478, 372 - 5 * 10 - 3, 'Combustible: 2 x 2 305 L geom.; útil total 4 315 L (3,67 t), x 2,5-5,15 m. Tanques integrales Al 5083 (A4-16/53).', 1.8, 'TEXTO')
# niveles de piso
filasN = [['Línea base / quilla', '0,00'], ['Sala de máquinas E3', '+0,70'], ['Alojamiento E4 (piso rebajado; base cuchetas +1,00)', '+0,36'], ['Local de auxiliares E2', '+0,90'], ['Flotación de diseño (T Lw/2 con asiento; ref. 0,98)', '+0,952'],
          ['Servo/timones E1 y pañol E5', '+1,00'], ['Caja de cadenas E6', '+1,40'], ['Cubierta principal (x 9,75 / espejo / Ppr)', '+2,45 / 2,55 / 3,05'],
          ['Piso cabina / timonera (umbral 494 mm)', '+2,95'], ['Cielorraso cabina', '+4,95'], ['Techo (cubierta de señales)', '+5,05'], ['Tope de mástil', '+8,05']]
tabla(478, 296, 'NIVELES DE PISO (m sobre línea base)', [('Nivel', 82), ('z [m]', 40)], filasN, 5.0, 2.0)
# simbología
sx, sy = 636, 452
paper(msp, sx, sy, 'SIMBOLOGÍA / CAPAS', 3, 'TEXTO')
cap = [('CASCO', 'casco, trancanil, flotación'), ('ESTRUCTURA', 'mamparos, pisos, cabina, escotillas'), ('EQUIPOS', 'motores, ejes, hélices, timones, butacas'),
       ('TANQUES', 'tanques'), ('COTAS', 'cotas y niveles'), ('TEXTO', 'rótulos y denominaciones'), ('PERSONAS', 'figuras humanas h = 1,75 m'),
       ('EJES', 'crujía, línea base, ejes'), ('ESCALERAS', 'escaleras y escalas'), ('SEGURIDAD', 'puertas, salidas, balsa, embarco, puesto reunión'), ('TUNEL', 'túnel de hélice (vacío local del casco)')]
for i, (ly, tx) in enumerate(cap):
    yy = sy - 6 - 5 * i
    paper_line(msp, sx, yy + 1, sx + 12, yy + 1, ly, lw=70)
    paper(msp, sx + 14, yy, '%s: %s' % (ly, tx), 2.0, 'TEXTO')
ab = ['ESC_POP / ESC_AUX / ESC_PP: escotillas enrasadas a E1 (servomotor), E2 (auxiliares) y E5 (pañol de proa)',
      'ESC_MOT_E / _B: parche de cubierta abulonado de extracción de motores (estribor / babor)',
      'ESC_SM / ESC_ALOJ: escaleras inclinadas a sala de máquinas / alojamiento;  ESC_E3, ESC_AUX2, ESC_AUX, ESC_POP, ESC_EMERG: escalas verticales;  CU: cucheta',
      'TC-E / TC-B: tanques de combustible;  TAC-L / TAC-S: aceite limpio / sucio;  TSL: sentinas y lodos',
      'TAD: agua dulce;  TAN: aguas negras;  TAG: aguas grises;  TAB: tablero eléctrico;  SWL: carga de trabajo segura (cáncamos)',
      'BAT: caja de 2 baterías (2 cajas = 4 baterías, 2 por motor, 4.9.1);  CO2: extinción fija',
      'S_TECHO: escape 0,60 x 0,60;  hongos de ventilación al techo;  PE_POP: puertas de embarco de popa;  S_POP / S_LAT: salidas de cabina',
      'NP: nivel de piso;  FD: flotación de diseño;  LB: línea base;  E1...E6: locales bajo cubierta;  BH: mamparo']
paper(msp, 636, 330, 'ABREVIATURAS', 3, 'TEXTO')
for i, t in enumerate(ab): paper(msp, 636, 324 - 4.4 * i, t, 1.7, 'TEXTO')
notas = ['NOTAS', '1. Ejes: x desde el espejo (+proa), y + estribor, z desde línea base; cuaderna #n en x = 0,5·n m. Valores canónicos C0 FINAL v14 (A4-174…181; A3-187…197): túnel parcial por hélice, ejes paralelos y = ±1,10, motor D16 MH + ZF 2050 A; fondeo móvil x 18,2; seguridad x 16,0.',
         '2. Altura libre E2 (1,58 m) y E1 (1,5 m) < 1,75 m: acceso agachado (figura en perfil); E3 y E5 ≥ 1,75 m.',
         '3. Motor + reductor angular (ZF 2050 A, 10°): caja 2,5 x 1,10 x 1,45 m, base z 0,729 m (elevada 0,03 m, brida z 0,899); rating 551 kW, descenso 0,38 m y dimensiones [NV/EST].',
         '    Túnel por hélice: d/D 4 % (D_t 1,08 m), p 15 %, α 12°, largo 2,99 m, vacío 0,429 m³ (2 túneles); hélice Ø 1,00 m Z 5, 770 rpm; salida del eje x 3,66; arbotante x 1,875.',
         '4. Cubierta de embarco lisa: tapas enrasadas estancas (4.4.1, 4.5); única brazola de 450 mm en S_TECHO. Parche de cubierta abulonado 2,20 x 1,30 m sobre cada motor (extracción por partes).',
         '5. Pasillos de cabina = puertas = 700 mm (4.6.2.4, 4.5); puertas 1,95 m abren hacia afuera; escapes 0,70 x 0,70 m (E3 y E4); barandas 0,90 m (4.4.3).',
         '6. Piso de cabina z = 2,95 m: umbral 494 mm (popa) y 484 mm (laterales) >= 450 mm (4.5); un solo paso, sin peldaños exteriores.',
         '7. Pañol E5: esquina inferior exterior cortada desde x 16,35 (chaflán, A3-118); caja de cadenas |y| ≤ 0,5 hasta x 18,6 y nicho de proa hasta x 19,0.',
         '    Parabrisas 15° con tope a proa y visera; vidrio laminado 12+12; sin spray rails (a evaluar en C2).',
         '    E4: panel desmontable 0,60 x 0,60 m en base de cada cucheta sobre TAD/TAN/TAG.',
         '8. Cortes A-A, B-B, C-C: plano C0-AG-02. ESC_SM 51,3°, ESC_ALOJ 59,3°, pasamanos 0,95 m. Sin grupo electrógeno (A4-29). Fuente: A3-83...A3-103, A3-187...197, A4-60, A4-172...181 (v14). Circulación: plano C0-CI-01.']
for i, t in enumerate(notas): paper(msp, 478, 152 - 4.6 * i, t, 2.0 if i else 3, 'TEXTO')
barra_escala(msp, 478, 78)
rotulo(msp, W - 10, 10, 'Lancha de prácticos 21 m - Arreglo General', 'Perfil, planta de cubierta, bajo cubierta, cabina y techo', 'C0-AG-01', hoja='Hoja 1/1', w=190)
REC = {'perfil_popa': (8, 345, 300, 592), 'perfil_proa': (270, 345, 497, 566),
       'cubierta': (3, 214, 470, 359), 'bajo_cubierta': (8, 48, 470, 203),
       'cabina': (478, 484, 628, 592), 'techo': (498, 388, 625, 480),
       'cuadros_caract': (630, 255, 840, 592), 'cuadros_tanques_niveles': (470, 225, 630, 382),
       'notas_rotulo': (470, 8, 840, 168)}
exportar(doc, OUT, W, H, recortes=REC)
print('ok')
