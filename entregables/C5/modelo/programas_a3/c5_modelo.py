# -*- coding: utf-8 -*-
"""c5_modelo.py - A3 (C5): modelo geometrico de los sistemas auxiliares sobre el arreglo C0 v14 (arreglo_general.json).
Componentes (cajas), tuberias (polilineas 3D x,y,z en m; x desde el espejo + a proa, y + estribor, z desde linea base) y volumenes ocupados/prohibidos.
Se usa en c5_232_revision.py (verificacion de trayectorias: interferencias, longitudes, penetraciones de mamparos) y c5_planos.py (4 planos).
C5 ronda 3 (A3-245...): v3 CONVENCIONAL (decision de Ana, A4-243...248): sin BA3/banco/I_RIS; BI1 (E1) y BI2 (E5) motobombas diesel; achique electrico; escape humedo a |y| 1,00 z 2,00 con waterlift en E1; L_X/F_X sobre el escape. Respaldo v2: salida_c5/v2_respaldo/c5_modelo_v2.py.txt.
C5 ronda 2 (A3-242): ajustes ratificados con A4-235...242 (VF en linea, apice R_D z 2,00, BL/MAN_L x 3,00-3,35, escape humedo DN250, I_BA3 z 2,25, F_T corrido).
POSICIONES = PROPUESTA A3 [EST]: la ficha del D16 MH / ZF 2050 A (posicion de tomas, descarga, PTO) es [NV]. Sin regresiones (R2 n/a).
Reproducir: python3 -I c5_245_revision.py"""
import os, sys, json, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
CAS = C.Casco()
A = json.load(open(os.path.join(HERE, 'salida_c04', 'arreglo_general.json'), encoding='utf-8'))
zk = lambda x: float(CAS.zk(x)); zd = lambda x: float(CAS.zd(x)); hd = lambda x: float(CAS.hd(x))
def hy(x, z, t=0.03):
    (_, k), (h1, z1), (h2, z2), _ = CAS.seccion(x)
    if z <= k: return 0.0
    y = h1*(z-k)/(z1-k) if z <= z1 else (h1+(h2-h1)*(z-z1)/(z2-z1) if z <= z2 else h2)
    return max(0.0, float(y)-t)
def z_bajo_cubierta(x): return zd(x) - 0.15            # cara inferior de viga/baos (viga 0,09 m + holgura)
def z_fondo(x, y):
    sk = CAS.seccion(x); k = float(sk[0][1]); h1, z1 = float(sk[1][0]), float(sk[1][1]); return k + (z1-k)*min(abs(y)/h1, 1.0)
BH = {'BH0': 0.0, 'BH1': 2.0, 'BH2': 5.5, 'BH3': 10.0, 'BH4': 14.0, 'BH5': 18.0}
Z_PISO = {'E1': 1.0, 'E2': 0.9, 'E3': 0.7}
# ---------------------------------------------------------------- OBSTACULOS (cajas x0,x1,y0,y1,z0,z1) del arreglo v14 (solo lo que interfiere con tuberias en E1-E3)
OBS = {}
for e in A['equipos']:
    if e['id'] in ('BAT_E', 'BAT_B', 'TAB', 'SERVO_E', 'SERVO_B'): OBS[e['id']] = (e['x0'], e['x1'], e['y0'], e['y1'], e['z0'], e['z1'])
for t in A['tanques']:
    if t['id'] in ('TAC_L', 'TAC_S'):
        s = t['signo_banda']; OBS[t['id']] = (t['x0'], t['x1'], min(s*t['y_interior'], s*t['y_exterior_max']), max(s*t['y_interior'], s*t['y_exterior_max']), t['z0'], t['z1'])
for t in A['tanques']:
    if t['id'] in ('TF_E', 'TF_B'):
        s = t['signo_banda']; OBS[t['id']] = (t['x0'], t['x1'], min(s*1.87, s*3.3), max(s*1.87, s*3.3), 0.0, 1.857)
for m in A['sala_maquinas']['motores']:
    OBS[m['id']] = (m['x0'], m['x1'], m['y0'], m['y1'], m['z0'], m['z1'])
OBS['TSL'] = (7.2, 7.8, -0.4, 0.4, 0.0, 0.33)
# columnas de escala/escotilla (de piso a cubierta): zonas libres de tuberias
for e in A['escaleras']:
    ab = e.get('abertura')
    if e['id'] in ('ESC_POP', 'ESC_AUX', 'ESC_AUX2', 'ESC_E3') and ab:
        zp = {'ESC_POP': 1.0, 'ESC_AUX': 0.9, 'ESC_AUX2': 0.9, 'ESC_E3': 0.7}[e['id']]
        OBS['COL_' + e['id']] = (ab['x0'], ab['x1'], ab['y0'], ab['y1'], zp, 2.6)
OBS['COL_ESC_SM'] = (8.15, 9.95, -0.35, 0.35, 0.7, 3.0)
for s, nm in ((1, 'E'), (-1, 'B')):
    OBS['EJE_' + nm] = (1.3, 6.5, s*1.1-0.10, s*1.1+0.10, 0.20, 0.95)         # linea de eje paralela (z 0,23 helice ... 0,90 brida) con acople
    OBS['TUNEL_' + nm] = (0.0, 3.0, min(s*0.55, s*1.65), max(s*0.55, s*1.65), 0.0, 0.87)
    OBS['BH_TF_' + nm] = (3.6, 4.0, min(s*1.4, s*1.87), max(s*1.4, s*1.87), 1.15, 1.70)     # espacio de trabajo de la boca de hombre del tanque (A3: 0,62 m frente)
# ---------------------------------------------------------------- COMPONENTES (cajas) de C5 (posiciones propuestas por A3, [EST])
COMP = {}
def comp(i, x0, x1, y0, y1, z0, z1, desc): COMP[i] = dict(box=(x0, x1, min(y0, y1), max(y0, y1), z0, z1), desc=desc)
for s, n in ((1, 'E'), (-1, 'B')):
    comp('PF_' + n, 5.17, 5.48, s*1.93, s*2.27, 0.95, 1.42, 'prefiltro/separador duplex 10-30 um (A3-241: junto a la cabeza del tanque, fuera del pasillo BAT-TF de 0,72 m)')
    comp('SEL_' + n, 5.20, 5.42, s*1.97, s*2.22, 1.50, 1.80, 'selectores de 3 vias acoplados (suministro/retorno) sobre el prefiltro')
    comp('SC_' + n, 6.10, 6.60, s*0.15, s*0.50, z_fondo(6.35, s*0.5)-0.0, 0.58, 'cajon de mar Al + rejilla 230x230')
    comp('VF_' + n, 6.60, 6.82, s*0.22, s*0.44, 0.31, 0.53, 'valvula de fondo bronce DN100 EN LINEA, eje horizontal en la cara de proa del cajon (A4-236 d), husillo vertical prolongado al piso (HSC 10.3.9)')
    comp('STR_' + n, 6.38, 6.62, s*0.39, s*0.54, 0.72, 0.95, 'colador Y de cesto DN100 compacto 0,24 x 0,15 (sobre el piso, limpieza desde el pasillo; A3-241: corrido +0,10 m en x para dejar 0,67 m de pasillo hacia el reductor)')
    comp('BP_' + n, 9.15, 9.55, s*0.90, s*1.20, 0.76, 1.06, 'BA1/BA2: bomba de achique ELECTRICA 24 V autocebante 16 m3/h (A4-244; sin toma de fuerza; frente del motor, x 9,15-9,55; ~11 kg)')
    comp('WL_' + n, 0.40, 1.20, s*0.85, s*1.27, 1.70, 2.12, 'silenciador waterlift del escape (Ø420 x 800 mm, 111 L, 38 kg + 45 kg de agua) en E1 junto al riser (A4-246); A3-246: eje a |y| 1,06 (A4: 1,00) para no achicar 0,06 m el pasillo a servo B/E (c06 R6e 0,57 -> >= 0,60)')
comp('BT', 4.25, 4.62, -1.72, -1.44, 0.95, 1.30, 'bomba de trasiego de combustible 24 V 30 L/min')
comp('BL', 3.00, 3.35, -1.15, -0.78, 0.95, 1.30, 'bomba de trasiego de aceite 24 V 10 L/min reversible')
comp('MAN_L', 3.00, 3.35, -0.78, -0.50, 0.95, 1.30, 'manifold de aceite (5 valvulas de bola)')
comp('BI1', 1.30, 2.00, 0.30, 0.75, 1.00, 1.65, 'BI1 motobomba diesel autonoma 25 m3/h a 380 kPa (motor 7-8 kW, tanque 15 L, bateria 12 V 50 Ah) en E1 (A4-243) 146 kg')
comp('BI2', 15.00, 15.70, 0.45, 0.90, 1.00, 1.65, 'BI2 motobomba diesel autonoma identica en el hueco del modulo de estribor del panol de proa E5 (A3-245: y 0,45-0,90 para dejar el pasillo central de 0,90 m) 146 kg')
comp('BA4', 2.05, 2.35, -1.60, -1.32, 0.95, 1.20, 'bomba de membrana de sentinas 24 V')
comp('SEP', 2.05, 2.45, -2.05, -1.65, 0.95, 1.40, 'separador 15 ppm')
# ---------------------------------------------------------------- TUBERIAS: id -> (servicio, funcion, DN, OD m, material, [(x,y,z)...], texto de flujo)
PIPES = {}
def pipe(i, serv, fun, DN, OD, mat, pts, flujo=''): PIPES[i] = dict(serv=serv, fun=fun, DN=DN, OD=OD, mat=mat, pts=pts, flujo=flujo)
for s, n in ((1, 'E'), (-1, 'B')):
    # --- COMBUSTIBLE (tubo inox 316L Ø22x2)
    pipe(f'F_S_{n}', 'COMB', 'suministro', 20, 0.022, 'inox 316L Ø22x2', [(4.75, s*2.10, 1.95), (5.32, s*2.10, 1.95), (5.32, s*2.10, 1.80)], f'TF_{n} -> VCR -> prefiltro')
    pipe(f'F_S2_{n}', 'COMB', 'suministro', 20, 0.022, 'inox 316L Ø22x2', [(5.30, s*1.96, 1.10), (5.50, s*1.96, 1.10), (6.20, s*1.70, 1.10), (6.20, s*1.70, 1.45), (6.80, s*1.68, 1.45)], f'prefiltro -> BH2 -> motor {n}')
    pipe(f'F_R_{n}', 'COMB', 'retorno', 20, 0.022, 'inox 316L Ø22x2', [(6.80, s*1.68, 1.58), (6.30, s*1.74, 1.58), (5.50, s*1.74, 1.20), (5.30, s*1.74, 1.20), (5.30, s*1.74, 2.00), (4.45, s*1.74, 2.00), (4.45, s*2.10, 2.00)], f'motor {n} -> BH2 -> VCR -> TF_{n}')
pipe('F_X_S', 'COMB', 'cruce suministro', 20, 0.022, 'inox 316L Ø22x2', [(5.32, 2.05, 1.80), (5.32, 2.05, 2.25), (4.63, 2.05, 2.26), (4.63, -2.05, 2.26), (5.32, -2.05, 2.25), (5.32, -2.05, 1.80)], 'selector E <-> selector B')
pipe('F_X_R', 'COMB', 'cruce retorno', 20, 0.022, 'inox 316L Ø22x2', [(4.38, 1.74, 2.00), (4.38, 1.74, 2.26), (4.38, -1.74, 2.26), (4.38, -1.74, 2.00)], 'selector retorno E <-> B')
pipe('F_T', 'COMB', 'trasiego', 25, 0.028, 'inox 316L Ø28x1,5', [(4.43, -1.66, 1.30), (4.43, -1.66, 2.20), (4.63, -1.66, 2.20)], 'cruce de suministro -> bomba de trasiego (BT)')
for s, n in ((1, 'E'), (-1, 'B')):
    pipe(f'F_LL_{n}', 'COMB', 'llenado', 50, 0.057, 'Al 5083 Ø57x2,5', [(3.50, s*1.95, 2.935), (3.50, s*1.95, 1.90)], f'boca de llenado cubierta -> TF_{n}')
    pipe(f'F_V_{n}', 'COMB', 'venteo/rebose', 50, 0.057, 'Al 5083 Ø57x2,5', [(4.20, s*1.95, 1.90), (4.20, s*1.95, 3.00), (4.35, s*1.95, 3.077)], f'TF_{n} -> cabeza de venteo (gooseneck) z 3,077')
    # --- REFRIGERACION (agua de mar, DI 102)
    pipe(f'R_A_{n}', 'REFR', 'aspiracion', 100, 0.114, 'manguera reforzada DI 102 + tubo Al', [(6.60, s*0.33, 0.42), (6.92, s*0.33, 0.42), (6.92, s*0.46, 0.84), (6.38, s*0.46, 0.84), (6.38, s*0.62, 0.84), (6.38, s*0.62, 0.45), (9.00, s*0.62, 0.45), (9.15, s*0.62, 0.85)], f'cajon de mar -> VF en linea (cara de proa del cajon) -> colador -> bomba del motor {n}  [A3-242: ruta con VF horizontal]')
    pipe(f'R_D_{n}', 'REFR', 'descarga', 100, 0.114, 'tubo Al Ø114x4 + tramos de manguera', [(7.20, s*0.52, 1.95), (7.20, s*0.46, 2.00), (5.50, s*0.46, 1.97), (2.00, s*0.46, 1.90), (0.0, s*0.46, 1.75)], f'motor {n} -> bucle (apice z 2,00, A4-236 f) -> BH2 -> BH1 -> espejo')
    pipe(f'R_S_{n}', 'REFR', 'sello de eje', 12, 0.016, 'cobre-niquel Ø16x1', [(7.20, s*0.80, 1.60), (5.50, s*1.10, 0.95)], f'derivacion DN12 a sello/prensaestopa BH2 eje {n}')
    # --- ACHIQUE / INCENDIO
    pipe(f'B_D_{n}', 'ACHI', 'descarga de BA a la linea de descarga de refrigeracion DN65', 65, 0.076, 'Al 5083 Ø76x3', [(9.30, s*1.05, 1.55), (9.30, s*0.46, 1.60), (6.40, s*0.46, 1.65), (6.40, s*0.46, 1.99)], f'BA{n} (modo achique) -> retencion -> descarga de refrigeracion DN100 (aguas abajo del bucle)')
# --- ESCAPE HUMEDO DN250 (DI 254; OD 0,30 con camisa) A4-240/A3-242 (v3: |y| 1,00 z 2,00 con waterlift en E1 x 0,40-1,20, A4-246): 1 linea por motor, pendiente 0,01 hacia popa, BH2/BH1 con pasamuros de camisa, riser en x 0,15 y cuello de ganso (boca z 2,90)
ESC_Y, ESC_Z, ESC_XR = 1.00, 2.00, 0.15       # v3 (A4-246): |y| 1,00, z 2,00 (sobre BAT y TAB), libera el pasillo BAT-TF
for s, n in ((1, 'E'), (-1, 'B')):
    pipe(f'E_ESC_{n}', 'ESCAPE', 'escape humedo DN250', 250, 0.30, 'acero inox 316L fino o silicona reforzada DI 254 (camisa)', [(6.50, s*ESC_Y, ESC_Z+0.0685), (ESC_XR, s*ESC_Y, ESC_Z), (ESC_XR, s*ESC_Y, 2.90), (0.02, s*ESC_Y, 2.90), (0.02, s*ESC_Y, 2.72)], f'turbina motor {n} -> codo-mezclador -> BH2 -> BH1 -> riser x 0,15 -> cuello de ganso z 2,90 (antirretorno, deflector a popa); tramo bajo ESC_MOT desmontable (brida)')
# --- LUBRICACION (inox Ø20x2): manifold babor E2 -> motores (flexibles de vaciado/llenado a carter y reductor)
pipe('L_B', 'LUBR', 'trasiego aceite babor', 15, 0.020, 'inox 316L Ø20x2', [(3.18, -0.64, 1.30), (3.18, -0.64, 1.62), (3.50, -0.97, 1.62), (6.20, -0.97, 1.62)], 'manifold -> carter/reductor ME_B (reversible)')
pipe('L_X', 'LUBR', 'cruce aceite a estribor', 15, 0.020, 'inox 316L Ø20x2', [(3.18, -0.64, 1.62), (3.18, -0.64, 2.26), (3.50, -0.64, 2.26), (3.50, 1.30, 2.26), (3.50, 1.30, 1.62), (4.00, 1.30, 1.62), (6.20, 0.97, 1.62)], 'manifold -> carter/reductor ME_E (reversible); A3-246: cruza POR ENCIMA del escape (z 2,26; A3-253: >= 0,05 m al escape aislado y al cielo, tramo continuo sin juntas, camisa del escape estanca) y baja a |y| 1,30, fuera de la huella del escape (|y| 0,85-1,15), pasa bajo el escape a z 1,62')
pipe('L_TS', 'LUBR', 'aceite usado a ACEITE_SUCIO (TAC_S)', 15, 0.020, 'inox 316L Ø20x2', [(3.50, 0.74, 2.26), (3.50, 0.74, 1.10), (3.56, 0.74, 1.10)], 'manifold -> TAC_S (aceite usado); derivacion de L_X a y 0,74 (0,10 m del escape)')
pipe('L_TL', 'LUBR', 'aceite limpio desde ACEITE_LIMPIO (TAC_L)', 15, 0.020, 'inox 316L Ø20x2', [(3.56, -0.97, 1.10), (3.45, -0.97, 1.10), (3.45, -0.64, 1.10), (3.35, -0.64, 1.10)], 'TAC_L -> manifold')
pipe('B_COL', 'ACHI', 'colector de achique DN50', 50, 0.057, 'Al 5083 Ø57x3', [(0.60, 0.0, 0.45), (2.00, 0.0, 0.45), (5.50, 0.0, 0.45), (9.60, 0.0, 0.45)], 'sentinas E1 -> E2 -> E3 (bajo piso, y 0)')
pipe('B_EM', 'ACHI', 'aspiracion de emergencia E3 DN65', 65, 0.076, 'Al 5083 Ø76x3', [(5.75, 0.0, 0.16), (5.75, 0.0, 0.45)], 'sentina E3 -> inyeccion a la bomba de mar del motor (10.3.8)')
pipe('I_COL_E', 'INCE', 'colector de incendio DN65', 65, 0.076, 'Al 5083 Ø76x3', [(2.30, 2.45, 2.60), (13.40, 2.45, 2.62), (15.05, 2.45, 2.72)], 'colector de cubierta estribor (x 1,9 -> 15,05) BI1 - BI2; aisladoras en x 7,6 y 12 (A4-245)')
# --- v3 (A4-243...246; A3-245...): motobombas BI1/BI2, escapes DN40, aspiraciones, subidas al colector de cubierta
pipe('I_BI1', 'INCE', 'BI1 (E1) -> cubierta estribor DN65', 65, 0.076, 'Al 5083 Ø76x3', [(1.95, 0.62, 1.65), (1.95, 0.62, 2.60), (1.95, 2.45, 2.60), (2.30, 2.45, 2.60)], 'BI1 -> colector de cubierta; sube vertical por el pasacubierta x 1,95 y 0,62 (A4-243), sin cruzar E1 sobre el escape')
pipe('I_BI1B', 'INCE', 'BI1 (E1) -> H3 babor DN65 sobre cubierta', 65, 0.076, 'Al 5083 Ø76x3', [(1.95, 0.62, 2.60), (1.95, -1.95, 2.60), (1.80, -1.95, 2.60)], 'tramo de cubierta a H3 (babor) protegido con media cana (CAN-3 redefinida: cruce de popa x 1,85-2,05)')
pipe('I_BI2', 'INCE', 'BI2 (E5) -> colector de cubierta DN65', 65, 0.076, 'Al 5083 Ø76x3', [(15.05, 0.62, 1.65), (15.05, 0.62, 2.35), (15.05, 2.00, 2.35), (15.05, 2.00, 2.72), (15.05, 2.45, 2.72)], 'BI2 -> colector: bajo cubierta a z 2,35 hasta |y| 2,00, pasacubierta y empalme a y 2,45')
pipe('E_BI1', 'ESCAPE', 'escape humedo DN40 de BI1', 40, 0.048, 'inox 316L Ø48', [(1.30, 0.58, 1.60), (1.20, 0.58, 1.80), (0.40, 0.58, 1.80), (0.40, 0.58, 2.90), (0.30, 0.58, 2.90), (0.30, 0.58, 2.75)], 'BI1 -> cuello de ganso z 2,90 (x 0,35, y 0,58)')
pipe('E_BI2', 'ESCAPE', 'escape humedo DN40 de BI2', 40, 0.048, 'inox 316L Ø48', [(15.35, 0.67, 1.60), (15.35, 0.67, 2.10), (15.35, 0.67, 3.10), (15.25, 0.67, 3.10), (15.25, 0.67, 2.95)], 'BI2 -> cuello de ganso z 3,10 sobre cubierta de proa (x 15,3, y 0,67)')
pipe('A_BI1', 'INCE', 'aspiracion de BI1 DN65 (valvula de fondo)', 65, 0.076, 'manguera DI 65 + bronce', [(1.60, 0.40, 0.55), (1.60, 0.40, 1.05), (1.45, 0.50, 1.15)], 'valvula de fondo DN65 en crujia (|y| 0,40, fuera del tunel |y| >= 0,55) -> BI1')
pipe('A_BI2', 'INCE', 'aspiracion de BI2 DN65 (valvula de fondo)', 65, 0.076, 'manguera DI 65 + bronce', [(15.40, 0.50, 0.65), (15.40, 0.50, 1.05), (15.35, 0.55, 1.15)], 'valvula de fondo DN65 bajo el piso de E5 -> BI2')
# ---------------------------------------------------------------- verificacion geometrica
def box_dist(p, b):
    dx = max(b[0]-p[0], 0, p[0]-b[1]); dy = max(b[2]-p[1], 0, p[1]-b[3]); dz = max(b[4]-p[2], 0, p[2]-b[5]); return math.sqrt(dx*dx+dy*dy+dz*dz)
def muestrear(pts, ds=0.02):
    out = []
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a, b); n = max(1, int(L/ds))
        for k in range(n+1): out.append(tuple(a[i]+(b[i]-a[i])*k/n for i in range(3)))
    return out
def longitud(pts): return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
def espacio_de(x):
    return 'E1' if x < 2.0 else 'E2' if x < 5.5 else 'E3' if x < 10.0 else 'E4+' if x < 14 else 'E5+'
def verificar(pid, P, extra_obs=None, margen=0.02, exentos=()):
    """Devuelve lista de interferencias (obstaculo, distancia minima libre [m] = distancia eje-caja - OD/2) < margen, y holgura al cielo (bajo cubierta) y al casco."""
    r = P['OD']/2.0; pts = muestrear(P['pts']); hits = {}; ptsE = pts[6:-6] if len(pts) > 14 else pts      # se excluyen los extremos (conexiones)
    obst = dict(OBS); obst.update({k: v['box'] for k, v in COMP.items()})
    if extra_obs: obst.update(extra_obs)
    for p in ptsE:
        for k, b in obst.items():
            if k in exentos: continue
            d = box_dist(p, b) - r
            if d < margen and (k not in hits or d < hits[k]): hits[k] = d
    cielo = min(z_bajo_cubierta(p[0]) - (p[2]+r) for p in pts if p[2] < 2.4 and p[0] < 10.0) if any(p[2] < 2.4 and p[0] < 10.0 for p in pts) else None
    casco = min(hy(p[0], p[2]) - (abs(p[1])+r) for p in pts if p[2] > 0.3 and p[0] < 18 and not (p[2] > 2.45 and abs(p[1]) < 0.3))
    return hits, cielo, casco
def penetraciones(P):
    """cruces de los mamparos BH1/BH2/BH3: (mamparo, y, z)."""
    out = []
    for nm, xb in BH.items():
        if nm in ('BH0', 'BH4', 'BH5'): continue
        for a, b in zip(P['pts'], P['pts'][1:]):
            if (a[0]-xb)*(b[0]-xb) < 0 or (a[0] == xb != b[0]):
                t = (xb-a[0])/(b[0]-a[0]); out.append((nm, a[1]+t*(b[1]-a[1]), a[2]+t*(b[2]-a[2])))
    return out

def pipe_pipe(min_extra=0.015):
    """distancia minima entre tuberias distintas (excluyendo extremos conectados) < r1+r2+min_extra."""
    ids = list(PIPES); out = []
    S = {i: muestrear(PIPES[i]['pts'], 0.04) for i in ids}
    for a in range(len(ids)):
        for b in range(a+1, len(ids)):
            ia, ib = ids[a], ids[b]; Pa, Pb = PIPES[ia], PIPES[ib]
            ra, rb = Pa['OD']/2, Pb['OD']/2; best = 9.0
            for p in S[ia][3:-3]:
                for q in S[ib][3:-3]:
                    d = math.dist(p, q)
                    if d < best: best = d
            if best - ra - rb < min_extra: out.append((ia, ib, round(best-ra-rb, 3)))
    return out
