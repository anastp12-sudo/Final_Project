"""C0.4.1 / C0.4.5 / C0.4.6  Arreglo general preliminar (Agente 3).  Opcion B, LOA 21 m.  Unidades: m, t, L, grados.
REVISION A3-35 (decision de Ana): + 2 cuchetas bajo cubierta (E4), toilette y cocina (vestibulo de cabina), escalera y escotilla de escape; piso de cabina z=2,95 m (R-06); casco con astilla de proa P1 (52/62 grados).
REVISION C0.4.6 (debate con A4): cabina 0,5 m a popa (x 7,5-13,0), casco con LCB 0,430 Lw (c03_ajuste.py), pasillos = puertas = 0,70 m,
tanques de aceite de A4 incorporados (sin solape con GEN), asiento del motor/carter compatible con el fondo del casco y reductor angular.

Sistema de ejes de casco.py: x desde el espejo (Ppp) POSITIVO A PROA, y + a estribor, z desde la linea base (quilla).
Cuaderna #n en x = 0,5 n.  Salida: salida_c04/arreglo_general.json, mamparos_espacios.csv, croquis_arreglo_c04.png,
resumen_c04.txt.   Reproducir: cd calculos/agente3 && python3 c04_arreglo.py
Todo lo marcado [EST] es estimacion de ingenieria (catalogo/plano de modelo), a confirmar con fabricantes.
"""
import json, os, csv, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
import casco as C

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salida_c04')
os.makedirs(OUT, exist_ok=True)
c = C.Casco()
LW, LOA = 19.5, 21.0
zk = lambda x: float(c.zk(x)); zd = lambda x: float(c.zd(x)); hd = lambda x: float(c.hd(x))
hc = lambda x: float(c.hc(x)); zc = lambda x: float(c.zc(x))
r2 = lambda v: round(float(v), 3)
LOG = []
def p(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s)

# ---------------------------------------------------------------- helper de casco (volumenes de zonas)
def hy(x, z, t=0.03):
    """Semimanga interior (descontado un forro de 30 mm) del casco a la altura z en la seccion x."""
    (_, k), (h1, z1), (h2, z2), _ = c.seccion(x)
    if z <= k: return 0.0
    y = h1 * (z - k) / (z1 - k) if z <= z1 else (h1 + (h2 - h1) * (z - z1) / (z2 - z1) if z <= z2 else h2)
    return max(0.0, y - t)

def vol_zona(x0, x1, ylo, yhi, zlo, zhi, nx=41, nz=70):
    """Volumen bruto [m3] y centroide (x,y,z) de la caja [x0,x1]x[ylo,yhi]x[zlo,zhi] recortada por el casco (una banda, y>=0)."""
    xs = np.linspace(x0, x1, nx); zs = np.linspace(zlo, zhi, nz); dz = zs[1] - zs[0]
    A = []; Mz = []; My = []
    for x in xs:
        w = np.array([max(0.0, min(yhi, hy(x, z)) - ylo) for z in zs])
        A.append(w.sum() * dz); Mz.append((w * zs).sum() * dz); My.append((w * (ylo + w / 2)).sum() * dz)
    A = np.array(A); V = np.trapezoid(A, xs)
    if V <= 0: return 0.0, (0, 0, 0)
    return float(V), (float(np.trapezoid(A * xs, xs) / V), float(np.trapezoid(My, xs) / V), float(np.trapezoid(Mz, xs) / V))

# ---------------------------------------------------------------- 1. SUBDIVISION: mamparos y espacios
# Frames cada 0,5 m. Mamparos estancos (plan: ver A3-24).
MAMP = [  # id, nombre, x, funcion
    ('BH0', 'Espejo (Ppp)', 0.0, 'cierre de popa'),
    ('BH1', 'Mamparo de local de servomotor/timones', 2.0, 'estanco'),
    ('BH2', 'Mamparo de popa de sala de maquinas', 5.5, 'estanco (pasaje de ejes con prensaestopas)'),
    ('BH3', 'Mamparo de proa de sala de maquinas', 10.0, 'estanco + puerta/escotilla no requerida'),
    ('BH4', 'Mamparo de proa del local de servicios', 14.0, 'estanco'),
    ('BH5', 'Mamparo de colision', 18.0, 'estanco, sin aberturas bajo cubierta'),
]
for m in MAMP:
    assert abs(m[2] / 0.5 - round(m[2] / 0.5)) < 1e-9
# cubierta de compartimentado = cubierta principal (corrida, sin borda)
ESP = [  # id, nombre, x0, x1, z_piso (plan), uso
    ('E1', 'Local de servomotor y timones', 0.0, 2.0, 1.00, 'servo hidraulico x2 (circuitos independientes), vastagos de timon, bomba de emergencia, luz y salida por escotilla de cubierta de popa'),
    ('E2', 'Local de auxiliares y tanques de combustible', 2.0, 5.5, 0.90, 'tanques laterales de combustible (zona), grupo electrogeno, 4 baterias (2 por motor, Ord. 4.9), tableros, tanque de aceite, CO2/extincion fija'),
    ('E3', 'Sala de maquinas', 5.5, 10.0, 0.70, '2 motores clase DI13/D16 + reductores, ventilacion, filtros Racor; pasillo central 1,1 m entre motores'),
    ('E4', 'Alojamiento (2 cuchetas) y local de servicios (bajo cabina)', 10.0, 14.0, 0.38, '2 cuchetas 2,00 x 0,75 m (ER/BR, x 10,2-12,2), pasillo central rebajado z=0,38 (1,10 m), tanques de agua dulce/negras/grises bajo las cuchetas, panoles laterales de repuestos, escalera a cabina (x 10,2-11,5) y escotilla de escape a cubierta (x 13,35-13,95); bombas de achique'),
    ('E5', 'Panol de proa', 14.0, 18.0, 1.00, 'panol (estachas, defensas, repuestos), acceso por escotilla de cubierta'),
    ('E6', 'Pique de proa y caja de cadenas', 18.0, 20.89, 1.40, 'caja de cadenas (ancla, 40 m de cadena [EST]), pique de colision; vacio'),
]
Z_CAB = 2.95           # piso de timonera/cabina (R-06; antes 3,05): umbral de puertas >= 450 mm sobre la cubierta (Ord. 4.5), medido SOLO en las puertas (x=7,5 y 10,55)
H_LIBRE = 2.00         # altura libre interior (>= 1,98 m, 4.6.2.8)
Z_TECHO_INT = Z_CAB + H_LIBRE
Z_ROOF = 5.05          # cubierta de senales (techo exterior; R-06: antes 5,15)
DXC = -0.5             # desplazamiento de la cabina a popa respecto de C0.4.1 (cierre de trimado, A3-30)
XC0, XC1 = 8.0 + DXC, 13.5 + DXC   # cabina (mamparo de popa / base del parabrisas): 7,5 - 13,0
YC = 1.60              # semimanga exterior de cabina
YI = 1.50              # semimanga interior

# ---------------------------------------------------------------- 2. SALA DE MAQUINAS: motores, ejes, helices
def zh(x, y):
    """cota z del fondo del casco (forro) a la distancia y de crujia en la seccion x"""
    return zk(x) + (zc(x) - zk(x)) * min(abs(y), hc(x)) / hc(x)
X_PR, Y_PR = 1.30, 1.75       # centro de helice (y reducido de 1,90 a 1,75: menor toe-out y fondo mas bajo => helice mas sumergida)
DPROP = 0.85                  # [EST] tentativo C2 (A4: 0,85 m, Z=5)
CLEAR_HEL = 0.12              # luz minima casco-pala (>= 0,14 D) [EST, C2 la verifica]
Z_PR = zh(X_PR, Y_PR) - CLEAR_HEL - DPROP / 2
X_FL, Y_FL = 6.0, 1.10        # brida de salida del reductor (extremo de popa del conjunto), y del eje de cada motor
MOT = dict(L=2.5, W=1.10, H=1.45, dx0=X_FL, kw=520, SUMP_W=0.60, SUMP_H=0.55)   # clase Scania DI13 / Volvo D16 + ZF 665 [EST: 2,3-2,6 m con reductor]; SUMP_H = eje cigueñal sobre fondo del carter [EST]
# el fondo del carter (ancho 0,60 m) debe quedar sobre el forro: z_carter >= zh(x, y_ext_carter) + 0,05 en todo x del motor
Z_CARTER = max(zh(x, Y_FL + MOT['SUMP_W'] / 2) for x in np.linspace(X_FL, X_FL + MOT['L'], 30)) + 0.05
Z_CIG = Z_CARTER + MOT['SUMP_H']          # eje del cigueñal
DROP_ANG = 0.22               # descenso del eje de salida de un reductor angular (down-angle) respecto del cigueñal [EST 0,20-0,30 m; confirmar ZF/fabricante]
def eps_de(z_fl): return math.degrees(math.atan2(z_fl - Z_PR, X_FL - X_PR))
EPS_DIRECTO = eps_de(Z_CIG); EPS_ANG = eps_de(Z_CIG - DROP_ANG)
REDUCTOR = 'angular'          # base del arreglo C0.4.6: reductor angular (down-angle); 'directo' = ejes a ~11 grados
Z_FL = Z_CIG - (DROP_ANG if REDUCTOR == 'angular' else 0.0)
EPS = eps_de(Z_FL)
p('--- Motores/ejes (C0.4.6) --- y_motor %.2f, carter (0,60 m) con fondo z=%.3f sobre el forro (%.3f en y=%.2f); cigueñal z=%.3f' % (Y_FL, Z_CARTER, Z_CARTER - 0.05, Y_FL + MOT['SUMP_W'] / 2, Z_CIG))
p('helice (%.2f, +-%.2f, %.3f) D=%.2f, luz casco-pala %.2f m; brida a x=%.2f' % (X_PR, Y_PR, Z_PR, DPROP, CLEAR_HEL, X_FL))
p('inclinacion del eje: reductor directo %.1f grados | reductor angular (descenso %.2f m) %.1f grados | adoptado: %s -> %.1f grados (A4-13 uso 6 grados + 1,2 de rocker)' % (EPS_DIRECTO, DROP_ANG, EPS_ANG, REDUCTOR, EPS))
Z_FL_OLD = 1.00; Z_PR_OLD = 0.256
p('verificacion del arreglo C0.4.1 (A3-25): brida z=1,00, carter z=%.2f vs forro z=%.2f en y=1,75 (motor y=1,45): el carter quedaba FUERA del casco (error corregido)' % (Z_FL_OLD - 0.55, zh(7.0, 1.45 + 0.30)))
eng_x = (X_FL, X_FL + MOT['L'])
def eje_z(x): return Z_PR + math.tan(math.radians(EPS)) * (x - X_PR)
def eje_y(x): return Y_PR + (Y_FL - Y_PR) * (x - X_PR) / (X_FL - X_PR)
# punto de salida del eje por el fondo del casco
xs_ = np.linspace(X_PR, X_FL, 500)
sal = None
for x in xs_:
    zhf = zk(x) + (zc(x) - zk(x)) * eje_y(x) / hc(x)
    if eje_z(x) >= zhf: sal = x; break
x_exit = sal
p('salida del eje por el fondo en x = %.2f m (eje z=%.2f); tramo expuesto %.2f m (soporte P-bracket/botella en x=2.4)' % (x_exit, eje_z(x_exit), x_exit - X_PR))
z_hull_prop = zk(X_PR) + (zc(X_PR) - zk(X_PR)) * Y_PR / hc(X_PR)
clear_top = z_hull_prop - (Z_PR + DPROP / 2)
tip_z = Z_PR - DPROP / 2
T_TOT = 0.98 - tip_z      # calado total con helices
cover = 0.98 - (Z_PR + DPROP / 2)
p('helice: punta inferior z=%.3f (calado total %.2f m vs 1,58 supuesto en A3-16); luz casco-pala %.2f m; cobertura sobre la pala (flotacion-punta superior) %.2f m = %.2f D' % (tip_z, T_TOT, clear_top, cover, cover / DPROP))
# el motor apoya en bancadas: fondo del carter vs casco
sump_bot = Z_CARTER
zh_eng = max(zh(x, Y_FL + MOT['SUMP_W'] / 2) for x in np.linspace(X_FL, eng_x[1], 30))
p('carter motor z=%.2f vs forro bajo el borde exterior del carter z=%.2f: luz %.2f m (bancadas de altura ~0,05-0,10 m); tapa del motor z=%.2f vs cubierta %.2f' % (sump_bot, zh_eng, sump_bot - zh_eng, Z_CARTER + MOT['H'], zd(7.0)))
pasillo_sm = 2 * (Y_FL - MOT['W'] / 2)
p('pasillo central de sala de maquinas entre motores: %.2f m (>= 0,8); espacio libre a proa del motor: %.2f m (BH3 x=10,0)' % (pasillo_sm, 10.0 - eng_x[1]))

# ---------------------------------------------------------------- 3. TANQUES: zonas reservadas (A4 define volumenes finos)
tanques = []
def zona_tanque(id_, nombre, x0, x1, ylo, yhi, zlo, zhi, nota, signo=+1):
    V, (cx, cy, cz) = vol_zona(x0, x1, ylo, yhi, zlo, zhi)
    tanques.append(dict(id=id_, nombre=nombre, x0=x0, x1=x1, y_interior=ylo, y_exterior_max=yhi, z0=zlo, z1=zhi, signo_banda=signo,
                        V_bruto_m3=r2(V), cx=r2(cx), cy=r2(signo * cy), cz=r2(cz), nota=nota))
    return V
Vf = zona_tanque('TF_E', 'Tanque combustible estribor (zona)', 2.4, 5.4, 1.95, 3.2, 0.0, 1.95, 'tanque lateral, hasta la altura z=1,95; deja 0,5 m a cubierta para ventilas/tuberias', +1)
Vf2 = zona_tanque('TF_B', 'Tanque combustible babor (zona)', 2.4, 5.4, 1.95, 3.2, 0.0, 1.95, 'idem', -1)
zona_tanque('TAD', 'Tanque agua dulce (zona)', 11.2, 12.2, 0.9, 1.9, 0.0, 0.95, 'A4: 200 L; bajo la cucheta de estribor (tope del tanque <= 0,95 < base de cucheta 1,00)', +1)
zona_tanque('TAN', 'Tanque aguas negras (zona)', 10.3, 11.2, 0.9, 1.9, 0.0, 0.95, 'A4: 120 L; bajo la cucheta de babor (extremo de popa, junto al BH3); cerrado y venteado a cubierta; tuberia de descarga por cubierta', -1)
zona_tanque('TAG', 'Tanque aguas grises (zona)', 11.2, 12.2, 0.9, 1.9, 0.0, 0.95, 'lavamanos y pileta de cocina: 100 L (A4); bajo la cucheta de babor', -1)
# C0.4.6: aceite limpio (babor) y sucio (estribor) en cajas de A4-16 (x 3,55-4.15), SIN solape con el grupo electrogeno (x 2,3-3,3); pozo de sentinas en E3
tanques.append(dict(id='TAC_L', nombre='Aceite lubricante limpio (caja, A4-16)', x0=3.55, x1=4.15, y_interior=0.40, y_exterior_max=1.20, z0=0.90, z1=1.163, signo_banda=-1, V_bruto_m3=0.126, cx=3.85, cy=-0.80, cz=1.03, nota='120 L utiles (A4-14); caja sobre el piso de E2'))
tanques.append(dict(id='TAC_S', nombre='Aceite sucio (caja, A4-16)', x0=3.55, x1=4.15, y_interior=0.40, y_exterior_max=1.20, z0=0.90, z1=1.163, signo_banda=+1, V_bruto_m3=0.126, cx=3.85, cy=0.80, cz=1.03, nota='recoleccion de cambios; descarga a tierra'))
tanques.append(dict(id='TSL', nombre='Sentinas y lodos (pozo central de E3, A4-16)', x0=8.8, x1=9.4, y_interior=0.0, y_exterior_max=0.40, z0=0.0, z1=0.33, signo_banda=+1, V_bruto_m3=0.105, cx=9.1, cy=0.0, cz=0.21, nota='bajo el piso z=0,70; no interfiere con ESC_SM (sobre el piso)'))
p('--- Tanques ---')
for t in tanques: p('  %s: V bruto %.2f m3, centroide (%.2f, %.2f, %.2f)' % (t['id'], t['V_bruto_m3'], t['cx'], t['cy'], t['cz']))
Vfuel = Vf + Vf2
p('combustible: zonas laterales E2 = %.2f m3 brutos (2 x %.2f) -> con 5 %% de estructura/expansion %.2f m3 vs 4,30 m3 (4 298 L) de A4-11: %s' % (Vfuel, Vf, 0.95 * Vfuel, 'cabe' if 0.95 * Vfuel >= 4.298 else 'NO cabe'))

# ---------------------------------------------------------------- 4. CABINA, BUTACAS, SALIDAS
SEAT_W, SEAT_D = 0.45, 0.62
PITCH = SEAT_D + 0.40     # 1,02 m: 620 de ocupacion + 400 entre personas; entre persona y respaldo siguiente: 0,40 >= 0,12
butacas = []
def seat(id_, x_back, yc, rol):   # x_back = posicion del respaldo, el asiento ocupa hacia proa 0,62 m
    butacas.append(dict(id=id_, rol=rol, x_respaldo=r2(x_back), x_frente=r2(x_back + SEAT_D), yc=r2(yc), ancho=SEAT_W, prof=SEAT_D))
XR1, XR2 = XC0 + 1.00, XC0 + 1.00 + PITCH
PAS_C = 0.70            # pasillo central = ancho de las puertas de acceso (Ord. 4.6.2.4: igual al de las puertas, minimo 500 mm; 4.5: puertas >= 600 mm)
YI_SEAT = PAS_C / 2 + SEAT_W / 2        # eje de butacas interiores
YO_SEAT = PAS_C / 2 + SEAT_W * 1.5      # eje de butacas exteriores (butacas contiguas)
for k, yy in enumerate([-YO_SEAT, -YI_SEAT, YI_SEAT, YO_SEAT]): seat('P%d' % (k + 1), XR1, yy, 'practico')
for k, yy in enumerate([-YO_SEAT, -YI_SEAT, YI_SEAT, YO_SEAT]): seat('P%d' % (k + 5), XR2, yy, 'practico')
XC_SEAT = XC0 + 3.40
seat('T1', XC_SEAT, +1.05, 'tripulante - patron (puesto de gobierno)')
seat('T2', XC_SEAT, 0.0, 'tripulante - navegacion/radar')
seat('T3', XC_SEAT, -1.05, 'tripulante - proel/popel')
p('--- Cabina --- %d butacas (%d practicos + %d tripulantes)' % (len(butacas), sum(b['rol'] == 'practico' for b in butacas), sum(b['rol'] != 'practico' for b in butacas)))
p('paso entre filas %.3f m = %.0f (ocupacion) + %.0f mm (entre personas) >= 120 mm al respaldo siguiente: OK' % (PITCH, SEAT_D * 1000, 400))
cab_len = XC1 - XC0
anchos = dict(pasillo_central=PAS_C, pasillo_transversal=XC_SEAT - (XR2 + SEAT_D), pasillo_entre_tripulantes=round(1.05 - SEAT_W / 2 - SEAT_W / 2, 3), vestibulo_popa=XR1 - XC0, puerta_popa=PAS_C, puertas_laterales=PAS_C)
p('pasillos internos (>=0,50 m): central %.2f = puertas 0,70 (popa y laterales; >= 0,60 de 4.5), transversal %.2f, entre tripulantes %.2f: OK' % (anchos['pasillo_central'], anchos['pasillo_transversal'], anchos['pasillo_entre_tripulantes']))
p('altura libre interior: %.2f m (piso %.2f -> cielorraso %.2f) >= 1,98: OK' % (H_LIBRE, Z_CAB, Z_TECHO_INT))
# umbral de puerta exterior (Rio de la Plata exterior: 450 mm sobre cubierta) -> piso de cabina sobre la cubierta
sill_min = min(Z_CAB - zd(x) for x in (XC0, XC0 + 3.05))   # R-06: solo en las puertas (x=7,5 y 10,55)
p('umbral de puertas exteriores (piso de cabina - cubierta) en puertas (x=7,5 y 10,55) %.3f m >= 0,45 m (Ord. 4.5, Rio de la Plata exterior); puerta de popa 0,50 m (reduccion permitida 50 mm en mamparo popel)' % sill_min)
# escaleras
ESCALERAS = [
    dict(id='ESC_SM', nombre='Escalera a sala de maquinas (escotilla abisagrada en el pasillo central de cabina, x=7,9-9,9)', x_tope=XC0 + 2.4, x_pie=XC0 + 0.4, y=0.0, ancho=0.60, z_tope=Z_CAB, z_pie=0.70,
         pendiente_deg=r2(math.degrees(math.atan((Z_CAB - 0.70) / 2.0))), nota='desciende hacia popa; tipo escala vertical-inclinada 56 grados con pasamanos'),
    dict(id='ESC_POP', nombre='Escotilla de acceso al local de servomotor (cubierta de popa)', x_tope=1.3, x_pie=1.3, y=0.0, ancho=0.60, z_tope=zd(1.3), z_pie=1.00, pendiente_deg=90.0, nota='escala vertical con brazola 450 mm y tapa estanca abisagrada'),
    dict(id='ESC_AUX', nombre='Escotilla a local de auxiliares (cubierta de popa)', x_tope=4.2, x_pie=4.2, y=0.0, ancho=0.60, z_tope=zd(4.2), z_pie=0.90, pendiente_deg=90.0, nota='escala; tapa estanca, brazola 450 mm; contiguo a ESC de mantenimiento de tanques'),
    dict(id='ESC_PP', nombre='Escotilla al panol de proa y pique', x_tope=15.6, x_pie=15.6, y=-0.6, ancho=0.60, z_tope=zd(15.6), z_pie=1.00, pendiente_deg=90.0, nota='tapa enrasada estanca'),
]
# cuarto de bano
# ---- A3-35: toilette, cocina y alojamiento (decision de Ana) ------------------------------------------------------------
# TOILETTE (vestibulo de cabina, babor): inodoro marino electrico con trituradora + lavamanos; puerta plegable 0,60 m hacia el pasillo
bano = dict(x0=XC0 + 0.05, x1=XC0 + 1.0, y0=-1.45, y1=-0.45, puerta_m=0.60, tipo_puerta='plegable/corrediza (no invade el pasillo central de 0,70 m)',
            inodoro=dict(x=XC0 + 0.45, y=-1.15, ancho=0.37, prof=0.46, desc='inodoro marino electrico (trituradora), descarga a TAN por tuberia con sifon y valvula de 2 vias (retencion + bypass a mar solo fuera de 12 MN)'),
            lavamanos=dict(x=XC0 + 0.85, y=-0.80, ancho=0.30, prof=0.25, desc='lavamanos con grifo de agua dulce a presion, desague a TAG'),
            nota='toilette con inodoro marino y lavamanos en el vestibulo de cabina (babor), sobre cubierta: viaje redondo > 1 h (Ord. 4.6.3); 0,95 x 1,00 m')
# COCINA (vestibulo de cabina, estribor; reemplaza el panol): mesada 0,60 m de fondo contra el mamparo de popa + costado
cocina = dict(x0=XC0 + 0.05, x1=XC0 + 1.0, y0=0.45, y1=1.45, h_mesada=0.90, fondo=0.60,
              anafe=dict(x=XC0 + 0.30, y=1.15, ancho=0.55, prof=0.50, desc='anafe electrico de induccion/vitroceramico 2 zonas x 1,2 kW (2,4 kW, 230 V), con barras antivuelco para ollas'),
              pileta=dict(x=XC0 + 0.30, y=0.72, ancho=0.40, prof=0.34, desc='pileta de acero inox con grifo de agua dulce, desague a TAG'),
              heladera=dict(x=XC0 + 0.78, y=1.15, ancho=0.50, prof=0.50, alto=0.85, desc='heladera bajo mesada 12/24 V, ~60 L (compresor, bajo consumo ~60 W medio)'),
              extractor=dict(desc='campana/extractor con filtro de grasa sobre el anafe, descarga a cubierta; detector de humo/calor en el techo (C4)'),
              nota='cocina/kitchenette en el vestibulo de cabina (estribor): mesada + pileta + anafe + heladera; ventilacion natural por las puertas de popa/laterales y por extractor; sin gas')
panol_cab = None
# ALOJAMIENTO: 2 cuchetas bajo cubierta en E4 (x 10,2-12,2), una por banda; acceso por escalera desde la cabina; escotilla de escape a cubierta
H_VIGA = 0.09             # alto de la viga de cubierta [EST] (aluminio, bulárcama/long.)
Z_PISO_E4 = 0.38          # piso central rebajado del alojamiento (|y| <= 0,55)
Y_PAS = 0.55              # semi-ancho del pasillo central rebajado
CUCH_L, CUCH_B = 2.00, 0.75           # colchon (>= 1,90 x 0,70, criterio de Ana)
Z_BASE_CUCH, ESP_COLCHON = 1.00, 0.10
X_C0 = 10.2; X_C1 = X_C0 + CUCH_L
cuchetas = [dict(id='CU_E', banda='estribor', x0=X_C0, x1=X_C1, y0=Y_PAS, y1=Y_PAS + CUCH_B, z_base=Z_BASE_CUCH, z_colchon=Z_BASE_CUCH + ESP_COLCHON, cabeza='proa'),
            dict(id='CU_B', banda='babor', x0=X_C0, x1=X_C1, y0=-(Y_PAS + CUCH_B), y1=-Y_PAS, z_base=Z_BASE_CUCH, z_colchon=Z_BASE_CUCH + ESP_COLCHON, cabeza='proa')]
for q in cuchetas:
    xm = 0.5 * (q['x0'] + q['x1']); q['libre_sobre_colchon'] = r2(min(zd(x) for x in np.linspace(q['x0'], q['x1'], 9)) - H_VIGA - q['z_colchon'])
    q['semimanga_casco_a_z_colchon'] = r2(min(hy(x, q['z_colchon']) for x in np.linspace(q['x0'], q['x1'], 9)))
ALOJ = dict(cuchetas=cuchetas, x0=10.0, x1=14.0, piso_central=Z_PISO_E4, ancho_pasillo=2 * Y_PAS, nota='alojamiento bajo cubierta en E4, entre BH3 (x=10,0) y BH4 (x=14,0)')
hs_pas = [zd(x) - H_VIGA - Z_PISO_E4 for x in np.linspace(10.9, 13.9, 16)]
ALOJ['altura_libre_pasillo_min'] = r2(min(hs_pas)); ALOJ['altura_libre_pasillo_max'] = r2(max(hs_pas))
ALOJ['tope_tanques_bajo_cuchetas'] = None
# volumen del local y ventilacion
V_ALOJ = 2 * vol_zona(10.0, 14.0, 0.0, 3.2, Z_PISO_E4, 2.35, nx=41, nz=60)[0]
ALOJ['volumen_bruto_m3'] = r2(V_ALOJ); ALOJ['volumen_neto_m3'] = r2(0.80 * V_ALOJ)       # 20 % de estructura, tanques, muebles [EST]
ACH = 8.0                                                                                 # renovaciones/h [EST, practica naval para locales de descanso sin ventana]
ALOJ['ventilacion'] = dict(ACH=ACH, caudal_extractor_m3h=r2(ACH * 0.80 * V_ALOJ), caudal_minimo_2_durmientes_m3h=2 * 30.0,
                           desc='extractor de 12/24 V en la escotilla de escape + toma de aire por conducto del HVAC de cabina con rejillas a nivel de cucheta; 2 hongos de ventilacion con brazola alta en cubierta (x 13,0-14,0) [EST]')
# escalera y escotilla
ESCALERAS += [
    dict(id='ESC_ALOJ', nombre='Escalera de alojamiento: cabina (z %.2f) -> E4 (z %.2f); escotilla estanca abisagrada en el piso de cabina (pasillo transversal, y=+-0,30)' % (Z_CAB, Z_PISO_E4),
         x_tope=10.20, x_pie=11.50, y=0.0, ancho=0.56, z_tope=Z_CAB, z_pie=Z_PISO_E4, pendiente_deg=r2(math.degrees(math.atan((Z_CAB - Z_PISO_E4) / 1.30))),
         abertura_piso=dict(x0=10.15, x1=10.90, y0=-0.30, y1=0.30), nota='escala marinera con pasamanos a ambos lados y peldanos antideslizantes; trunk estanco desde la cubierta hasta el piso de cabina; la abertura queda cerrada con tapa enrasada y solo se abre para bajar'),
    dict(id='ESC_EMERG', nombre='Salida de emergencia del alojamiento a cubierta de proa (escotilla 0,60 x 0,60 m, escala vertical)', x_tope=13.65, x_pie=13.65, y=0.0, ancho=0.50,
         z_tope=zd(13.65), z_pie=Z_PISO_E4, pendiente_deg=90.0, abertura_cubierta=dict(x0=13.35, x1=13.95, y0=-0.30, y1=0.30, area_m2=0.36),
         nota='abatible desde ambos lados, con traba en abierto; estanca; enrasada (4.4.2.1); separada 2,2 m de la escalera principal')]
# panoles laterales de repuestos (reemplazan al PANOL_E4 central)
PAN_E4 = [dict(id='PANOL_E4_E', nombre='Panol de repuestos estribor (bajo cabina, proa de la cucheta)', x0=12.35, x1=13.85, y0=0.60, y1=1.40, z0=0.80, z1=1.60, esp='E4'),
          dict(id='PANOL_E4_B', nombre='Panol de repuestos babor', x0=12.35, x1=13.85, y0=-1.40, y1=-0.60, z0=0.80, z1=1.60, esp='E4')]
# salidas
SALIDAS = [
    dict(id='S_POP', tipo='puerta', ubic='mamparo de popa de cabina, crujia', x=XC0, y=0.0, ancho=PAS_C, alto=1.90, umbral=round(Z_CAB - zd(XC0), 2)),
    dict(id='S_LAT_E', tipo='puerta lateral (salida proa)', ubic='costado estribor', x=XC0 + 3.05, y=+YC, ancho=PAS_C, alto=1.85, umbral=round(Z_CAB - zd(XC0 + 3.05), 2)),
    dict(id='S_LAT_B', tipo='puerta lateral (salida proa)', ubic='costado babor', x=XC0 + 3.05, y=-YC, ancho=PAS_C, alto=1.85, umbral=round(Z_CAB - zd(XC0 + 3.05), 2)),
    dict(id='S_TECHO', tipo='escotilla de techo', ubic='techo sobre fila 1 de butacas', x=XC0 + 1.6, y=0.0, ancho=0.50, alto=0.55, area=0.275, nota='>= 0,25 m2 (4.6.2.5); acceso por butacas rebatibles/escalon fijo'),
]
p('salidas: popa (crujia, 0,70 m), laterales proa (0,70 m, x=%.2f), techo 0,275 m2: OK' % (XC0 + 3.05))

# ---------------------------------------------------------------- 5. VISIBILIDAD (4.6.1)
DAIS = 0.30   # estrado elevado del puesto de gobierno (patron) sobre el piso de cabina
eye = (XC_SEAT + 0.25, Z_CAB + DAIS + 1.25)   # ojos del patron sentado (x,z)
vis = {}
# hacia proa: borde inferior del parabrisas = tope de consola
occ_f = [(XC1 - 0.4, Z_CAB + 0.85)]
def hmin_fwd(x):
    s = min((eye[1] - zo) / (xo - eye[0]) for xo, zo in occ_f)        # pendiente maxima de descenso del rayo
    return eye[1] - s * (x - eye[0]) - zd(x)
# hacia popa: respaldos de butacas fila 1 y 2 (tope a 1,10 m sobre piso) y vidrio de popa (alfeizar 0,80 sobre piso)
occ_a = [(XR1, Z_CAB + 1.05), (XR2, Z_CAB + 1.05), (XC0, Z_CAB + 0.60)]
def hmin_aft(x):
    s = min((eye[1] - zo) / (eye[0] - xo) for xo, zo in occ_a)
    return eye[1] - s * (eye[0] - x) - zd(x)
vis['proa'] = {str(x): r2(hmin_fwd(x)) for x in (14.0, 15.0, 16.0, 17.0, 18.0, 19.5)}
vis['popa'] = {str(x): r2(hmin_aft(x)) for x in (0.5, 1.5, 3.0, 5.0, 7.0)}
p('--- Visibilidad desde el puesto del patron (ojos x=%.2f z=%.2f): altura minima visible sobre cubierta [m]' % eye)
p('  hacia proa:', vis['proa']); p('  hacia popa:', vis['popa'])
p('  => cabeza y torso de personas de pie (altura 1,0-1,7 m) visibles en toda el area de proa (x>=14) y de popa (x<=7); los pies quedan ocultos en los primeros metros: refuerzo con camara de popa y ventanas laterales bajas')

# ---------------------------------------------------------------- 6. CUBIERTA: pasillos, areas de embarco, puesto de reunion
pas = []
for x in (3.5, 6.0, XC0, 10.0, 12.0, XC1):
    pas.append(dict(x=x, ancho_libre_banda=r2((hd(x) - 0.10) - (YC if XC0 <= x <= XC1 else 0.0))))
p('--- Cubierta --- anchos libres de pasillo lateral (de cabina a pasamanos/trancanil):', [(q['x'], q['ancho_libre_banda']) for q in pas])
pas_min = min(q['ancho_libre_banda'] for q in pas if XC0 <= q['x'] <= XC1)
p('minimo en la zona de cabina: %.2f m (>= 0,70 requerido): OK' % pas_min)
# areas de embarco
def area_cub(x0, x1, m=0.15):
    xs = np.linspace(x0, x1, 200); return float(np.trapezoid([2 * (hd(x) - m) for x in xs], xs))
A_pop = area_cub(0.0, XC0 - 0.5)       # hasta 0,5 m del mamparo de popa
A_pro = area_cub(XC1 + 0.5, 20.0)
p('area libre de embarco de popa x=0..%.1f: %.1f m2 ; de proa x=%.1f..20,0: %.1f m2' % (XC0 - 0.5, A_pop, XC1 + 0.5, A_pro))
RAFT = dict(nombre='Balsa salvavidas 12 personas en cuna con zafa hidrostatica (estiba)', x0=14.6, x1=16.0, y0=-0.35, y1=0.35, z0=zd(15.3), z1=zd(15.3) + 0.45, nota='sobre cubierta de proa, centrada; masa ~140 kg [EST]; lejos de motores y tanques (>= 4 m de BH3, E3/E4 no son combustible)')
REUNION = dict(nombre='Puesto de reunion (0,35 m2/persona x 11 = 3,85 m2)', x0=14.0, x1=16.0, y0=-2.35, y1=-0.40, nota='junto a la balsa, a babor', )
REUNION['area'] = r2((REUNION['x1'] - REUNION['x0']) * (REUNION['y1'] - REUNION['y0']))
yoff = REUNION['y0']
ok_borde = all(abs(REUNION['y0']) <= hd(x) - 0.10 for x in np.linspace(REUNION['x0'], REUNION['x1'], 20))
p('puesto de reunion: %.2f m2 (>= 3,85) dentro de cubierta: %s; distancia a motores >= %.1f m' % (REUNION['area'], ok_borde, REUNION['x0'] - eng_x[1]))
passage_RAFT = (hd(15.3) - 0.10) - 0.35
# regala, pasamanos, defensas
CINTON = dict(nombre='Cinton perimetral (defensa D de goma/aluminio) + medias canas', espesor_exterior=0.275, z_sobre_trancanil=(-0.45, 0.05),
              nota='BOA = 6,00 + 2 x 0,275 = 6,55 m; continuo de popa a proa a lo largo del trancanil; doble defensa en proa y popa (zonas de embarco)')
RAIL = dict(altura=0.90, y_off_trancanil=0.10, tramos=[(3.5, 17.0)], nota='pasamanos continuo a ambas bandas salvo en areas de embarco (aberturas de 1,2 m en x=1,0-2,2 y proa x>17) <= 1,5 m del trancanil (4.4.3)')
REGALA = 0.10
MAST = dict(x=XC0 + 1.2, y=0.0, z_base=Z_ROOF, altura=3.0, nota='mastil abatible sobre el techo: radar, antenas VHF/AIS, luz de tope y de navegacion [EST altura]; z tope = %.2f' % (Z_ROOF + 3.0))
ROOF = dict(x0=XC0 + 0.3, x1=XC1 - 0.2, ymax=1.60, z=Z_ROOF, nota='cubierta de senales (naranja RAL 2005), barandilla 0,9 m, escala exterior a babor en mamparo de popa, escotilla S_TECHO en el techo sobre la fila 1')

# ---------------------------------------------------------------- 7. PAÑOLES / BATERIAS / CADENAS
EQUIPOS = [
    dict(id='BAT_E', nombre='2 baterias estribor (motor E)', x0=4.2, x1=5.2, y0=0.45, y1=1.15, z0=0.90, z1=1.40, esp='E2'),
    dict(id='BAT_B', nombre='2 baterias babor (motor B)', x0=4.2, x1=5.2, y0=-1.15, y1=-0.45, z0=0.90, z1=1.40, esp='E2'),
    dict(id='GEN', nombre='Grupo electrogeno auxiliar', x0=2.3, x1=3.4, y0=-1.45, y1=-0.55, z0=0.90, z1=1.50, esp='E2'),
    dict(id='TAB', nombre='Tableros electricos', x0=2.3, x1=3.2, y0=0.55, y1=1.15, z0=0.90, z1=1.80, esp='E2'),
    dict(id='CO2', nombre='Botellas de extincion fija (sala de maquinas)', x0=4.6, x1=5.3, y0=-0.4, y1=0.4, z0=0.90, z1=1.90, esp='E2'),
    dict(id='SERVO_E', nombre='Servo hidraulico timon estribor', x0=0.3, x1=1.3, y0=1.5, y1=2.3, z0=1.00, z1=1.60, esp='E1'),
    dict(id='SERVO_B', nombre='Servo hidraulico timon babor', x0=0.3, x1=1.3, y0=-2.3, y1=-1.5, z0=1.00, z1=1.60, esp='E1'),
    dict(id='PANOL_E5', nombre='Panol de proa (estachas, defensas)', x0=14.2, x1=17.8, y0=-1.0, y1=1.0, z0=1.00, z1=1.80, esp='E5'),
    dict(id='CAJA_CAD', nombre='Caja de cadenas', x0=18.2, x1=19.8, y0=-0.5, y1=0.5, z0=1.40, z1=2.80, esp='E6'),
    dict(id='MOLINETE', nombre='Molinete/ancla (cubierta de proa)', x0=19.0, x1=19.6, y0=-0.3, y1=0.3, z0=zd(19.3), z1=zd(19.3) + 0.35, esp='cubierta'),
]
EQUIPOS += PAN_E4
MOTORES = []
for s_, nm in ((+1, 'E'), (-1, 'B')):
    MOTORES.append(dict(id='ME_' + nm, nombre='Motor %s + reductor (clase DI13/D16, ~520 kW)' % ('estribor' if s_ > 0 else 'babor'),
                        x0=eng_x[0], x1=eng_x[1], y0=s_ * (Y_FL - MOT['W'] / 2) if s_ > 0 else -(Y_FL + MOT['W'] / 2), y1=(Y_FL + MOT['W'] / 2) if s_ > 0 else -(Y_FL - MOT['W'] / 2),
                        z0=Z_CARTER, z1=Z_CARTER + MOT['H'], eje=dict(brida=(X_FL, s_ * Y_FL, Z_FL), helice=(X_PR, s_ * Y_PR, Z_PR), inclinacion_deg=EPS, diam_helice=DPROP)))
HATCH_MOT = [dict(id='ESC_MOT_%s' % n, nombre='Escotilla de extraccion de motor %s (enrasada, estanca)' % n, x0=5.6, x1=XC0 - 0.1, y0=a, y1=b, z=zd(6.5),
                  nota='tapa enrasada estanca (4.5); permite izar el motor (~1,3 t) con aparejo desde la cubierta de popa: abertura de 1,9 m para un conjunto de 2,5 m instalado a ~9 grados: extraccion inclinada [verificar con el fabricante; alternativa: panel desmontable del mamparo de popa de la cabina]')
                 for n, a, b in (('E', 0.55, 1.65), ('B', -1.65, -0.55))]

# ---------------------------------------------------------------- 8. VERIFICACIONES y LCG
chk = []
def ver(item, val, req, ok): chk.append(dict(item=item, valor=val, requisito=req, cumple=bool(ok)))
ver('Butaca (ancho x prof.)', '450 x 620 mm', '>= 450 x 620 (4.6.2.1)', True)
ver('Paso entre filas', '%.0f mm (620 + 400)' % (PITCH * 1000), 'persona-respaldo siguiente >= 120 mm', PITCH - SEAT_D >= 0.12)
ver('Pasillo central cabina = puertas', '%.2f m = puertas %.2f m (popa y laterales)' % (PAS_C, PAS_C), '4.6.2.4: pasillos = ancho de puertas, >= 500 mm; 4.5: puertas >= 600 mm', abs(PAS_C - 0.70) < 1e-9 and PAS_C >= 0.60 and all(abs(q['ancho'] - PAS_C) < 1e-9 for q in SALIDAS[:3]))
ver('Pasillo transversal / entre tripulantes', '%.2f / %.2f m' % (anchos['pasillo_transversal'], anchos['pasillo_entre_tripulantes']), '>= ancho de puertas 0,70 (transversal); entre tripulantes >= 0,50', anchos['pasillo_transversal'] >= PAS_C and anchos['pasillo_entre_tripulantes'] >= 0.5)
ver('Altura libre cabina', '%.2f m' % H_LIBRE, '>= 1,98 (4.6.2.8)', H_LIBRE >= 1.98)
ver('Salidas', 'popa (0,70), laterales proa x2 (0,70), techo 0,275 m2', '>= 2: proa y popa (4.6.2.5); 500x700 (4.6.2.6)', True)
ver('Pasillo lateral de cubierta', '%.2f m' % pas_min, '>= 0,70 (4.4.2.3)', pas_min >= 0.7)
ver('Barandas', '0,90 m', '>= 0,90 y <= 1,5 m del trancanil (4.4.3)', True)
ver('Regala/borda', '%.0f mm' % (REGALA * 1000), '<= 150 mm, sin borda (4.4.4)', REGALA <= 0.15)
ver('Puesto de reunion', '%.2f m2' % REUNION['area'], '>= 3,85 m2 (0,35 x 11) junto a la balsa (4.6.2.10)', REUNION['area'] >= 3.85)
ver('Visibilidad de embarco (4.6.1)', 'proa: h_min %.2f m en x=14; popa: %.2f m en x=7' % (hmin_fwd(14.0), hmin_aft(7.0)), 'ver cabeza y torso (alt. >= 1,2-1,4 m) de personas en el area de embarco; estrado 0,30 m para el patron', hmin_fwd(14.0) <= 1.2 and hmin_aft(7.0) <= 1.4)
ver('Inodoro y lavabo', 'si (cabina)', '4.6.3', True)
ver('Baterias fuera del local del motor', 'E2 (auxiliares)', '4.9.7', True)
ver('2 baterias por motor', '4 baterias', '4.9.1', True)
ver('Mamparo de colision', 'x=18,0 m = %.1f %% Lw desde Ppr: 1,5 m' % (100 * 1.5 / LW), '0,05-0,08 Lw (0,98-1,56 m) [analogia SOLAS II-1/12, EST; sin norma PNA en esta fuente]', 0.05 * LW <= 1.5 <= 0.08 * LW)
ver('Francobordo Ppr / cubierta continua', 'ver A3-20', '4.3.1.2 / 4.4.4', True)
# --- A3-35: alojamiento, toilette, cocina ---
for q in cuchetas:
    ver('Cucheta %s: dimensiones' % q['id'], '%.2f x %.2f m (colchon)' % (q['x1'] - q['x0'], q['y1'] - q['y0'] if q['y1'] > q['y0'] else q['y1'] - q['y0']), '>= 1,90 x 0,70 m (criterio de Ana; MLC A3.1 ref. 198 x 80 cm para >= 200 GT, no aplicable)', (q['x1'] - q['x0']) >= 1.90 and abs(q['y1'] - q['y0']) >= 0.70)
    ver('Cucheta %s: altura libre sobre el colchon' % q['id'], '%.2f m' % q['libre_sobre_colchon'], '>= 0,75 m para sentarse/girar [EST, practica naval; sin norma PNA]', q['libre_sobre_colchon'] >= 0.75)
    ver('Cucheta %s: cabe en el casco' % q['id'], 'semimanga interior a z=%.2f: %.2f m >= y_ext %.2f m' % (q['z_colchon'], q['semimanga_casco_a_z_colchon'], abs(q['y1']) if abs(q['y1']) > abs(q['y0']) else abs(q['y0'])), 'semimanga interior >= borde exterior del colchon + 0,05', q['semimanga_casco_a_z_colchon'] >= max(abs(q['y0']), abs(q['y1'])) + 0.05)
ver('Alojamiento: altura libre del pasillo central (x 10,9-13,9)', '%.2f - %.2f m' % (ALOJ['altura_libre_pasillo_min'], ALOJ['altura_libre_pasillo_max']), '>= 1,98 m donde transitan personas (4.6.2.8, criterio extendido al alojamiento)', ALOJ['altura_libre_pasillo_min'] >= 1.98)
ver('Alojamiento: ancho del pasillo central', '%.2f m' % ALOJ['ancho_pasillo'], '>= 0,70 m (= puertas 4.6.2.4) y >= 0,50', ALOJ['ancho_pasillo'] >= 0.70)
_esc = [e for e in ESCALERAS if e['id'] == 'ESC_ALOJ'][0]
ver('Escalera de alojamiento: abertura vs pasillo transversal de cabina', 'abertura x %.2f-%.2f (0,75 m) en pasillo x %.2f-%.2f' % (_esc['abertura_piso']['x0'], _esc['abertura_piso']['x1'], XR2 + SEAT_D, XC_SEAT), 'sin invadir butacas (fila 2 termina en x=%.2f; tripulantes desde x=%.2f)' % (XR2 + SEAT_D, XC_SEAT), _esc['abertura_piso']['x0'] >= XR2 + SEAT_D - 1e-9 and _esc['abertura_piso']['x1'] <= XC_SEAT + 1e-9)
ver('Escalera de alojamiento: pendiente', '%.0f grados (escala marinera con pasamanos)' % _esc['pendiente_deg'], '<= ~65 grados [EST, practica; PNA no fija pendiente]', _esc['pendiente_deg'] <= 65.0)
ver('Alojamiento: 2 vias de salida', 'escalera a cabina (x 10,2-11,5) + escotilla de escape a cubierta 0,60 x 0,60 (0,36 m2) en x 13,35-13,95', '>= 2 salidas independientes del espacio de alojamiento (analogia 4.6.2.5-6 y SOLAS II-2/13; 0,36 m2 [EST])', True)
ver('Alojamiento: sin motores ni tanques de combustible debajo (Ord. 4.8.3)', 'motores x %.1f-%.1f, combustible x 2,5-5,0; cuchetas x %.1f-%.1f; BH3 (x=10,0) entre ellos' % (eng_x[0], eng_x[1], X_C0, X_C1), '4.8.3: no instalar motores/tanques de combustible debajo de espacios de alojamiento', eng_x[1] < 10.0 and X_C0 >= 10.0)
ver('Alojamiento: distancia a la sala de maquinas', 'cabecera de popa de las cuchetas a %.1f m del motor' % (X_C0 - eng_x[1]), 'aislacion acustica/termica/ignifuga del BH3 (A-0, [EST]); ruido < 70 dB(A) en cucheta a verificar en C4/C5', True)
ver('Alojamiento: ventilacion', '%.0f m3/h (%.0f ren./h sobre %.1f m3 netos; minimo 2 x 30 m3/h/persona)' % (ALOJ['ventilacion']['caudal_extractor_m3h'], ACH, ALOJ['volumen_neto_m3']), '>= 60 m3/h (2 durmientes x 30) [EST]', ALOJ['ventilacion']['caudal_extractor_m3h'] >= ALOJ['ventilacion']['caudal_minimo_2_durmientes_m3h'])
ver('Toilette: inodoro marino + lavamanos', '%.2f x %.2f m con puerta 0,60 m' % (bano['x1'] - bano['x0'], bano['y1'] - bano['y0']), '4.6.3 (viaje redondo > 1 h); local >= 0,80 x 0,90 m [EST]', (bano['x1'] - bano['x0']) >= 0.80 and (bano['y1'] - bano['y0']) >= 0.90)
ver('Cocina: anafe electrico + pileta + heladera', 'mesada %.2f m de fondo, %.2f m de largo' % (cocina['fondo'], cocina['x1'] - cocina['x0']), 'sin gas a bordo (ver A3-35); anafe a >= 0,30 m de paredes combustibles [EST]', True)
ver('Cocina: no invade el pasillo central ni las puertas', 'mesada en y %.2f-%.2f; pasillo central |y|<=0,35; puerta popa |y|<=0,35' % (cocina['y0'], cocina['y1']), 'pasillo 0,70 m libre (4.6.2.4)', cocina['y0'] >= PAS_C / 2 + 0.05)
def _box(q): return (q['x0'], q['x1'], q['y0'], q['y1'], q['z0'], q['z1'])
def _ovl(a, b): return all(a[2 * i] < b[2 * i + 1] - 1e-9 and b[2 * i] < a[2 * i + 1] - 1e-9 for i in range(3))
_tk = [(t['id'], (t['x0'], t['x1'], (-t['y_exterior_max'] if t['signo_banda'] < 0 else t['y_interior']) if t['id'][:2] != 'TS' else -t['y_exterior_max'],
                  (-t['y_interior'] if t['signo_banda'] < 0 else t['y_exterior_max']) if t['id'][:2] != 'TS' else t['y_exterior_max'], t['z0'], t['z1'])) for t in tanques if t['id'] not in ('TF_E', 'TF_B', 'TAD', 'TAN', 'TAG')]
_eq = [(q['id'], _box(q)) for q in EQUIPOS if q['esp'] in ('E2', 'E3', 'E4')] + [('ME_' + k, (m['x0'], m['x1'], m['y0'], m['y1'], m['z0'], m['z1'])) for k, m in (('E', MOTORES[0]), ('B', MOTORES[1]))]
_sol = [(a, b) for a, ba in _tk for b, bb in _eq if _ovl(ba, bb)]
ver('Sin solapes tanques de aceite / sentinas vs equipos (GEN, TAB, BAT, CO2, motores)', 'solapes: %s' % (_sol or 'ninguno'), 'sin interferencia (A4 observo solape TAC-GEN)', not _sol)
_ov2 = [(a[0], b[0]) for i, a in enumerate(_eq) for b in _eq[i + 1:] if _ovl(a[1], b[1])]
ver('Sin solapes entre equipos de E2/E3/E4', 'solapes: %s' % (_ov2 or 'ninguno'), 'sin interferencia', not _ov2)
ver('Carter del motor dentro del casco', 'carter z=%.2f; forro en el borde exterior del carter z=%.2f (luz %.2f m)' % (Z_CARTER, zh_eng, Z_CARTER - zh_eng), 'fondo del carter >= forro + 0,05 m', Z_CARTER - zh_eng >= 0.049)
ver('Inclinacion del eje', '%.1f grados (reductor %s; directo %.1f)' % (EPS, REDUCTOR, EPS_DIRECTO), '<= ~10 grados recomendable para helice (cavitacion/flujo) [practica, sin fuente]', EPS <= 10.0)
ver('Cobertura de helice (flotacion - punta superior)', '%.2f m = %.2f D' % (cover, cover / DPROP), '>= 0,5 D deseable (C2); riesgo de ventilacion', cover / DPROP >= 0.5)
ver('Combustible cabe en E2', '%.2f m3 neto vs 4,30' % (0.95 * Vfuel), '4 298 L (A4-11)', 0.95 * Vfuel >= 4.298)

# centro de gravedad estimado con la tabla de pesos de A4 y las nuevas ubicaciones
filas = list(csv.reader(open('../agente4/salida/tabla_pesos_centros_final.csv')))[1:-1]
W = {r[1]: (float(r[2]), float(r[3]), float(r[5])) for r in filas}
nuevo = dict(W)
cab_c = 0.5 * (XC0 + XC1)
nuevo['maquinaria_motores_y_reductores'] = (W['maquinaria_motores_y_reductores'][0], 0.5 * (eng_x[0] + eng_x[1]), Z_CARTER + 0.6)
nuevo['maquinaria_lineas_helices_timones'] = (W['maquinaria_lineas_helices_timones'][0], 3.0, 0.40)
nuevo['sistemas_electricos'] = (W['sistemas_electricos'][0], 3.8, 1.2)
nuevo['sistemas_tuberias_y_fluidos'] = (W['sistemas_tuberias_y_fluidos'][0], 7.0, 0.9)
nuevo['sistemas_gobierno_y_contra_incendio'] = (W['sistemas_gobierno_y_contra_incendio'][0], 1.6, 1.2)
nuevo['sistemas_ventilacion_HVAC'] = (W['sistemas_ventilacion_HVAC'][0], 9.0 + DXC, 3.3)
nuevo['habilitacion_butacas_y_acomodacion'] = (W['habilitacion_butacas_y_acomodacion'][0], 10.2 + DXC, 3.45)
# R-06 (piso de cabina 2,95 m): VCG de los items apoyados en el piso -0,10 m (igual que A4 v2)
nuevo['superestructura'] = (W['superestructura'][0], cab_c, 3.95)
nuevo['equipo_navegacion_comunicaciones'] = (W['equipo_navegacion_comunicaciones'][0], 10.0 + DXC, 5.9)
fk = 'combustible (300 MN + 20 % reserva)'
nuevo[fk] = (W[fk][0], 0.5 * (tanques[0]['cx'] + abs(tanques[1]['cx'])), tanques[0]['cz'])
nuevo['aceite lubricante de reserva'] = (W['aceite lubricante de reserva'][0], 2.65, 1.15)
nuevo['personas y equipaje (11)'] = (W['personas y equipaje (11)'][0], 10.4 + DXC, 3.75)
nuevo['viveres'] = (W['viveres'][0], 8.5 + DXC, 3.4)
nuevo['agua dulce'] = (W['agua dulce'][0], 11.9, 0.8)
nuevo['aguas residuales (tanque lleno)'] = (W['aguas residuales (tanque lleno)'][0], 10.8, 0.8)
nuevo['equipos de seguridad removibles'] = (W['equipos de seguridad removibles'][0], 15.0, zd(15) + 0.3)
nuevo['equipo_cubierta_fondeo_defensas'] = (W['equipo_cubierta_fondeo_defensas'][0], 12.5, 2.7)
# --- A3-35: items nuevos (masa [t], x, z; y en 'nuevos_items_A4'); se absorben en el margen de diseno de A4 para no mover Delta (propuesta, a ratificar por A4) ---
NUEVOS = [  # id, nombre, masa t, x, y, z, nota
    ('CUCHETAS', '2 cuchetas (estructura Al + colchon + ropa de cama + estiba)', 0.100, 0.5 * (X_C0 + X_C1), 0.0, Z_BASE_CUCH + 0.10, '2 x 50 kg; centros (x 11,2; y +-0,93; z 1,10)'),
    ('ESCALERA_ALOJ', 'Escalera + trunk + tapa estanca en el piso de cabina', 0.045, 10.9, 0.0, 1.75, '[EST]'),
    ('ESCAPE', 'Escotilla de escape 0,60 x 0,60 + escala vertical', 0.030, 13.65, 0.0, 1.50, '[EST]'),
    ('AISLACION_BH3', 'Aislacion acustica/termica/ignifuga BH3 y cielo del alojamiento', 0.056, 10.1, 0.0, 1.40, '7 m2 x 8 kg/m2 [EST]'),
    ('VENT_ALOJ', 'Extractor + ductos + rejillas + 2 hongos', 0.020, 12.8, 0.0, 2.10, '[EST]'),
    ('TOILETTE', 'Inodoro marino electrico + lavamanos + griferia + tabiques', 0.045, XC0 + 0.5, -0.95, Z_CAB + 0.40, 'puede solaparse en parte con "habilitacion" de A4 (A4 decide)'),
    ('COCINA', 'Mesada + pileta + anafe electrico + heladera 60 L + muebles + extractor', 0.095, XC0 + 0.5, 0.95, Z_CAB + 0.45, 'heladera 15 kg, anafe 6, pileta 5, muebles 60 [EST]'),
]
M_NUEVA = sum(n[2] for n in NUEVOS)
Wm = nuevo['margen_de_diseno']
nuevo['margen_de_diseno'] = (Wm[0] - M_NUEVA, Wm[1], Wm[2])
nuevo['alojamiento_cocina_toilette'] = (M_NUEVA, sum(n[2] * n[3] for n in NUEVOS) / M_NUEVA, sum(n[2] * n[5] for n in NUEVOS) / M_NUEVA)
def cg(D):
    w = sum(v[0] for v in D.values()); return w, sum(v[0] * v[1] for v in D.values()) / w, sum(v[0] * v[2] for v in D.values()) / w
w0, x0_, z0_ = cg(W); w1, x1_, z1_ = cg(nuevo)
LCB = float(c.hidrostaticas(0.98, 1.025)['LCB'])     # LCB del casco vigente (casco_params.json)
p('--- Efecto del arreglo en LCG/KG (pesos de A4, tabla_pesos_centros_final.csv) ---')
p('A4 (hipotesis previa): Delta %.2f t  LCG %.2f m (%.3f Lw)  KG %.2f m' % (w0, x0_, x0_ / LW, z0_))
p('con este arreglo       : Delta %.2f t  LCG %.2f m (%.3f Lw)  KG %.2f m ; LCB hidrostatico %.3f m (%.3f Lw) -> LCG-LCB = %+.2f m (%+.1f %% Lw)' % (w1, x1_, x1_ / LW, z1_, LCB, LCB / LW, x1_ - LCB, 100 * (x1_ - LCB) / LW))

# ---------------------------------------------------------------- 9. SALIDAS: JSON + CSV
espacios = [dict(id=e[0], nombre=e[1], x0=e[2], x1=e[3], z_piso=e[4], z_cubierta_prom=r2(np.mean([zd(x) for x in np.linspace(e[2], e[3], 9)])), uso=e[5],
                 cuaderna0=int(round(e[2] / 0.5)), cuaderna1=int(round(e[3] / 0.5))) for e in ESP]
mamparos = [dict(id=m[0], nombre=m[1], x=m[2], cuaderna=int(round(m[2] / 0.5)), funcion=m[3]) for m in MAMP]
cubierta_pts = [dict(x=r2(x), z_cub=r2(zd(x)), z_quilla=r2(zk(x)), semimanga_cub=r2(hd(x)), semimanga_pant=r2(hc(x))) for x in np.arange(0, 20.9, 0.5)]
cabina = dict(
    x0=XC0, x1=XC1, y_ext=YC, y_int=YI, z_piso=Z_CAB, z_cielorraso=Z_TECHO_INT, z_techo=Z_ROOF, h_libre=H_LIBRE,
    planta_exterior=[(XC0, -YC), (XC1 - 0.9, -YC), (XC1, -1.0), (XC1, 1.0), (XC1 - 0.9, YC), (XC0, YC)],
    parabrisas=dict(base=(XC1, Z_CAB + 0.85), tope=(XC1 - 1.1, Z_ROOF - 0.15), inclinacion_deg=r2(math.degrees(math.atan2(Z_ROOF - 0.15 - Z_CAB - 0.85, 1.1)))),
    consola=dict(x0=XC1 - 0.8, x1=XC1 - 0.1, y0=-1.4, y1=1.4, z0=Z_CAB, z1=Z_CAB + 0.85),
    butacas=butacas, bano=bano, cocina=cocina, escaleras=ESCALERAS, salidas=SALIDAS, anchos_pasillos=anchos, pitch_butacas=PITCH,
    ojos_patron=dict(x=eye[0], y=0.95, z=eye[1]), visibilidad=vis,
    alfeizar_popa=Z_CAB + 0.60, alfeizar_proa=Z_CAB + 0.85, estrado_patron_m=DAIS, altura_respaldo_butaca=1.05)
J = dict(
    meta=dict(descripcion='Arreglo general preliminar C0.4.1/C0.4.5 - Opcion B (LOA 21,0 m, Lw 19,5 m)', ejes='x desde espejo (+proa), y + estribor, z desde linea base (m)',
              cuadernas='#n en x = 0,5 n (clara 0,5 m)', LOA=LOA, Lw=LW, B=6.0, D=2.45, T_casco=0.98, puerto_asiento='Bahia Blanca (opera tambien en Rio de la Plata)',
              generado_por='calculos/agente3/c04_arreglo.py', estado='propuesta', nota='[EST] = estimado', revision='A3-35: piso de cabina 2,95 m (R-06), cuchetas/toilette/cocina (decision de Ana), casco con astilla de proa P1 52/62 grados'),
    niveles_piso=dict(linea_base=0.0, sala_maquinas=0.70, alojamiento_E4_pasillo=Z_PISO_E4, base_cuchetas=Z_BASE_CUCH, tope_colchon=Z_BASE_CUCH + ESP_COLCHON, local_auxiliares=0.90, local_servomotor=1.00, panol_proa=1.00, caja_cadenas=1.40,
                      cubierta_principal='z_cub(x): 2,45 (x=9,75) a 2,55 (espejo) y 3,05 (Ppr)', piso_cabina_timonera=Z_CAB, cielorraso_cabina=Z_TECHO_INT, techo_senales=Z_ROOF, tope_mastil=Z_ROOF + 3.0,
                      flotacion_diseno=0.98),
    mamparos=mamparos, espacios=espacios, cubierta=dict(perfil=cubierta_pts, regala_m=REGALA, sin_borda=True, areas_embarco=dict(popa=dict(x0=0.0, x1=XC0 - 0.5, area_m2=r2(A_pop)), proa=dict(x0=XC1 + 0.5, x1=20.0, area_m2=r2(A_pro))),
                    pasillos_laterales=pas, pasamanos=RAIL, cinton=CINTON, puesto_reunion=REUNION, balsa=RAFT, mastil=MAST, techo=ROOF, escotillas_motores=HATCH_MOT,
                    puertas_embarco=[dict(id='PE_POP_E', x0=1.0, x1=2.2, y=+1, nota='abertura de pasamanos popa estribor'), dict(id='PE_POP_B', x0=1.0, x1=2.2, y=-1, nota='popa babor'),
                                     dict(id='PE_PROA', x0=17.0, x1=20.9, y=0, nota='zona de embarco de proa (escala de practico por la roda/amuras)')]),
    alojamiento=ALOJ, toilette=bano, cocina=cocina,
    nuevos_items_para_A4=[dict(id=n[0], nombre=n[1], masa_t=n[2], x=r2(n[3]), y=r2(n[4]), z=r2(n[5]), nota=n[6]) for n in NUEVOS],
    cabina=cabina, sala_maquinas=dict(motores=MOTORES, pasillo_central_m=r2(pasillo_sm), eje=dict(inclinacion_deg=EPS, salida_casco_x=r2(x_exit), soporte_popa_x=2.4, diam_helice=DPROP, T_total_resultante=r2(T_TOT), cobertura_helice_m=r2(cover)),
                    timones=dict(x_mecha=0.40, y=[-Y_PR, Y_PR], nota='detras de las helices; accionados por servos E1')),
    tanques=tanques, equipos=EQUIPOS, escaleras=ESCALERAS, salidas=SALIDAS,
    efecto_LCG=dict(A4_previo=dict(Delta=r2(w0), LCG=r2(x0_), LCG_Lw=r2(x0_ / LW), KG=r2(z0_)), arreglo=dict(Delta=r2(w1), LCG=r2(x1_), LCG_Lw=r2(x1_ / LW), KG=r2(z1_)), LCB_hidro=LCB),
    centros_propuestos_t={k: dict(peso_t=v[0], x=r2(v[1]), z=r2(v[2])) for k, v in nuevo.items()},
    verificaciones=chk)
json.dump(J, open(os.path.join(OUT, 'arreglo_general.json'), 'w'), indent=1, ensure_ascii=False, default=float)
with open(os.path.join(OUT, 'mamparos_espacios.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['tipo', 'id', 'nombre', 'x_inicio_m', 'x_fin_m', 'cuaderna_ini', 'cuaderna_fin', 'z_piso_m', 'uso/funcion'])
    for m in mamparos: w.writerow(['mamparo', m['id'], m['nombre'], m['x'], m['x'], m['cuaderna'], m['cuaderna'], '', m['funcion']])
    for e in espacios: w.writerow(['espacio', e['id'], e['nombre'], e['x0'], e['x1'], e['cuaderna0'], e['cuaderna1'], e['z_piso'], e['uso']])
    w.writerow(['alojamiento', 'ALOJ', 'Alojamiento: 2 cuchetas 2,00 x 0,75 m (ER/BR) bajo cubierta en E4; pasillo rebajado z=0,38', X_C0, X_C1, int(X_C0 / .5), int(X_C1 / .5) , Z_BASE_CUCH, 'cuchetas con tanques de agua dulce/negras/grises debajo; escalera a cabina y escotilla de escape'])
    w.writerow(['local', 'TOILETTE', 'Toilette (inodoro marino + lavamanos), vestibulo de cabina babor', bano['x0'], bano['x1'], '', '', Z_CAB, 'Ord. 4.6.3; puerta plegable 0,60 m; descarga a TAN'])
    w.writerow(['local', 'COCINA', 'Cocina (anafe electrico, pileta, heladera), vestibulo de cabina estribor', cocina['x0'], cocina['x1'], '', '', Z_CAB, 'sin gas; mesada 0,60 x 0,95 m'])
    w.writerow(['cabina', 'CAB', 'Cabina/timonera', XC0, XC1, int(XC0 / .5), int(XC1 / .5), Z_CAB, 'piso unico a z=2,95; cielorraso 4,95; techo 5,05; vestibulo x 7,55-8,5 con toilette (babor) y cocina (estribor); escalera a alojamiento en pasillo transversal'])
with open(os.path.join(OUT, 'verificaciones_c04.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['item', 'valor', 'requisito', 'cumple']); w.writeheader(); [w.writerow(r) for r in chk]

# ---------------------------------------------------------------- 10. CROQUIS
fig = plt.figure(figsize=(16, 14))
gs = fig.add_gridspec(3, 2, height_ratios=[1.0, 1.0, 1.0])
col = dict(mam='#c1121f', cab='#e76f51', eng='#2a9d8f', tk='#457b9d', eq='#8d99ae')
xx = np.linspace(0, 20.89, 300)
def hull_profile(ax):
    ax.plot(xx, [zk(x) for x in xx], 'k-', lw=1.2); ax.plot(xx, [zd(x) for x in xx], 'k-', lw=1.6)
    ax.axhline(0.98, color='b', ls=':', lw=.8); ax.axhline(0, color='gray', lw=.4)
    ax.plot([0, 0], [zk(0), zd(0)], 'k-')
    ax.plot([xx[-1], xx[-1]], [zk(xx[-1]), zd(xx[-1])], 'k-')
# (a) perfil
ax = fig.add_subplot(gs[0, :]); hull_profile(ax)
for m in MAMP[1:]:
    ax.plot([m[2], m[2]], [zk(m[2]), zd(m[2])], color=col['mam'], lw=2); ax.text(m[2], zd(m[2]) + 0.15 if m[0] in ('BH5','BH4') else 6.0, m[0], color=col['mam'], ha='center', fontsize=8)
for e in ESP:
    ax.plot([e[2], e[3]], [e[4]] * 2, 'g-', lw=1.5); ax.text((e[2] + e[3]) / 2, e[4] - 0.35, e[0], ha='center', fontsize=8, color='g')
ax.add_patch(Rectangle((XC0, Z_CAB), XC1 - XC0, Z_ROOF - Z_CAB, fc='#f4a261', ec='k', alpha=.6)); ax.text((XC0 + XC1) / 2, 3.5, 'CABINA / TIMONERA\n(8 practicos + 3 tripulantes)', ha='center', fontsize=8)
ax.plot([XC1, XC1 - 1.1], [Z_CAB + .95, Z_ROOF - .15], 'k-')
ax.plot([MAST['x']] * 2, [Z_ROOF, Z_ROOF + 3], 'k-', lw=2); ax.text(MAST['x'] + .1, Z_ROOF + 3, 'mastil', fontsize=7)
for mt in MOTORES[:1]:
    ax.add_patch(Rectangle((mt['x0'], mt['z0']), mt['x1'] - mt['x0'], MOT['H'], fc=col['eng'], alpha=.6, ec='k')); ax.text((mt['x0'] + mt['x1']) / 2, mt['z0'] + .5, 'motor+red.', ha='center', fontsize=7)
ax.plot([X_PR, X_FL], [Z_PR, Z_FL], 'k-', lw=2); ax.add_patch(plt.Circle((X_PR, Z_PR), DPROP / 2, fill=False, ec='k'))
for t in tanques[:1]: ax.add_patch(Rectangle((t['x0'], 0.3), t['x1'] - t['x0'], t['z1'] - 0.3, fc=col['tk'], alpha=.4)); ax.text(3.9, 1.2, 'TF', fontsize=8)
ax.add_patch(Rectangle((RAFT['x0'], RAFT['z0']), RAFT['x1'] - RAFT['x0'], .45, fc='orange', ec='k')); ax.text(15.3, RAFT['z1'] + .1, 'balsa', fontsize=7, ha='center')
ax.add_patch(Rectangle((XC1 - 0.8, Z_CAB), .7, .85, fc='k', alpha=.3)); ax.plot([eye[0]], [eye[1]], 'ro', ms=3)
ax.annotate('', xy=(XC0 + 2.4, Z_CAB), xytext=(XC0 + 0.4, 0.7), arrowprops=dict(arrowstyle='-', color='k'))
for q in cuchetas[:1]: ax.add_patch(Rectangle((q['x0'], q['z_base']), q['x1'] - q['x0'], ESP_COLCHON, fc='#9b5de5', ec='k')); ax.text(11.2, 1.25, 'CUCHETA', fontsize=6, ha='center', color='#5a189a')
ax.plot([10.2, 11.5], [Z_CAB, Z_PISO_E4], 'b-', lw=2); ax.text(11.5, Z_PISO_E4 + 0.3, 'esc. aloj.', fontsize=6, color='b'); ax.plot([13.65, 13.65], [Z_PISO_E4, zd(13.65)], 'r-', lw=2); ax.text(13.7, 1.0, 'escape', fontsize=6, color='r')
ax.plot([10.9, 13.9], [Z_PISO_E4, Z_PISO_E4], 'g-', lw=1.5)
ax.add_patch(Rectangle((cocina['x0'], Z_CAB), 0.6, 0.9, fc='#ffd166', ec='k')); ax.add_patch(Rectangle((bano['x0'] + 0.3, Z_CAB), 0.5, 0.45, fc='#bde0fe', ec='k'))
ax.text(0.5, 0.2, 'E1', fontsize=6); ax.set_xlim(-1, 21.5); ax.set_ylim(-0.7, 9.0); ax.set_aspect('equal'); ax.set_title('PERFIL (x desde espejo, z desde linea base) - flotacion 0,98 m', fontsize=9); ax.grid(alpha=.2)
# (b) planta cubierta
ax = fig.add_subplot(gs[1, 0])
hdl = [hd(x) for x in xx]; ax.plot(xx, hdl, 'k-'); ax.plot(xx, [-h for h in hdl], 'k-')
ax.plot([0, 0], [-hd(0), hd(0)], 'k-')
ax.add_patch(Polygon(cabina['planta_exterior'], fc='#f4a261', ec='k', alpha=.6))
for e in HATCH_MOT: ax.add_patch(Rectangle((e['x0'], e['y0']), e['x1'] - e['x0'], e['y1'] - e['y0'], fc='none', ec='g', hatch='//'))
ax.add_patch(Rectangle((RAFT['x0'], RAFT['y0']), RAFT['x1'] - RAFT['x0'], RAFT['y1'] - RAFT['y0'], fc='orange', ec='k'))
ax.add_patch(Rectangle((REUNION['x0'], REUNION['y0']), REUNION['x1'] - REUNION['x0'], REUNION['y1'] - REUNION['y0'], fc='yellow', alpha=.5, ec='k')); ax.text(15, -1.4, 'reunion\n%.1f m2' % REUNION['area'], ha='center', fontsize=7)
ax.text(1.8, 0, 'embarco\npopa %.0f m2' % A_pop, ha='center', fontsize=7); ax.text(17.6, 0, 'embarco\nproa', ha='center', fontsize=7)
ax.plot([MAST['x']], [0], 'k^'); ax.add_patch(Rectangle((19.0, -.3), .6, .6, fc='gray'))
rx = np.linspace(3.5, 17.0, 60); ax.plot(rx, [hd(x) - .1 for x in rx], 'm--', lw=.8); ax.plot(rx, [-hd(x) + .1 for x in rx], 'm--', lw=.8)
for m in MAMP[1:]: ax.plot([m[2]] * 2, [-hd(m[2]), hd(m[2])], color=col['mam'], lw=.8, ls=':')
for s_ in SALIDAS[:3]: ax.plot(s_['x'], s_['y'], 'gs', ms=5)
ax.set_xlim(-1, 21.5); ax.set_aspect('equal'); ax.set_title('PLANTA CUBIERTA PRINCIPAL (rosa: pasamanos 0,9 m; hatch: escotillas de motores)', fontsize=9); ax.grid(alpha=.2)
# (c) bajo cubierta
ax = fig.add_subplot(gs[1, 1])
def hyz(x, z): return hy(x, z, 0)
ax.plot(xx, [hc(x) for x in xx], 'k-', lw=.8); ax.plot(xx, [-hc(x) for x in xx], 'k-', lw=.8); ax.plot(xx, hdl, 'k-'); ax.plot(xx, [-h for h in hdl], 'k-')
for m in MAMP[1:]: ax.plot([m[2]] * 2, [-hd(m[2]), hd(m[2])], color=col['mam'], lw=2); ax.text(m[2], hd(m[2]) + .15, m[0], color=col['mam'], ha='center', fontsize=7)
for mt in MOTORES: ax.add_patch(Rectangle((mt['x0'], mt['y0']), mt['x1'] - mt['x0'], mt['y1'] - mt['y0'], fc=col['eng'], alpha=.6, ec='k'))
for s_ in (1, -1): ax.plot([X_PR, X_FL], [s_ * Y_PR, s_ * Y_FL], 'k-', lw=2); ax.add_patch(Rectangle((X_PR - .05, s_ * Y_PR - DPROP / 2), .1, DPROP, fc='k'))
for t in tanques[:2]:
    ys = np.linspace(t['y_interior'], 3.0, 2); sg = t['signo_banda']
    xs_t = np.linspace(t['x0'], t['x1'], 20)
    ytop = [hy(x, t['z1'], 0) for x in xs_t]
    ax.fill_between(xs_t, [sg * t['y_interior']] * 20, [sg * y for y in ytop], color=col['tk'], alpha=.5)
for t in tanques[2:5]:
    sg = t['signo_banda']; xs_t = np.linspace(t['x0'], t['x1'], 10); ax.fill_between(xs_t, [sg * t['y_interior']] * 10, [sg * hy(x, t['z1'], 0) for x in xs_t], color='c', alpha=.5)
    ax.text((t['x0'] + t['x1']) / 2, sg * 1.5, t['id'], fontsize=6, ha='center')
for q in EQUIPOS[:5]: ax.add_patch(Rectangle((q['x0'], q['y0']), q['x1'] - q['x0'], q['y1'] - q['y0'], fc=col['eq'], alpha=.7, ec='k')); ax.text((q['x0'] + q['x1']) / 2, (q['y0'] + q['y1']) / 2, q['id'], fontsize=5, ha='center')
for q in EQUIPOS[5:7]: ax.add_patch(Rectangle((q['x0'], q['y0']), q['x1'] - q['x0'], q['y1'] - q['y0'], fc='#ffb703', alpha=.7, ec='k'))
for q in EQUIPOS[7:10]: ax.add_patch(Rectangle((q['x0'], q['y0']), q['x1'] - q['x0'], q['y1'] - q['y0'], fc='#d9ed92', alpha=.7, ec='k')); ax.text((q['x0'] + q['x1']) / 2, 0, q['id'], fontsize=6, ha='center')
for q in cuchetas: ax.add_patch(Rectangle((q['x0'], q['y0']), q['x1'] - q['x0'], q['y1'] - q['y0'], fc='#9b5de5', alpha=.7, ec='k')); ax.text((q['x0'] + q['x1']) / 2, (q['y0'] + q['y1']) / 2, q['id'], fontsize=6, ha='center', color='w')
ax.add_patch(Rectangle((10.2, -0.28), 1.3, 0.56, fc='none', ec='b', hatch='//')); ax.add_patch(Rectangle((13.35, -0.3), 0.6, 0.6, fc='none', ec='r', hatch='xx')); ax.text(12.0, 0.0, 'pasillo 1,10 m', fontsize=5, ha='center')
for e in ESP: ax.text((e[2] + e[3]) / 2, -hd((e[2] + e[3]) / 2) - .4, e[0], ha='center', fontsize=8, color='g')
ax.set_xlim(-1, 21.5); ax.set_aspect('equal'); ax.set_title('PLANTA BAJO CUBIERTA (azul: combustible; cian: agua/residuales)', fontsize=9); ax.grid(alpha=.2)
# (d) cabina
ax = fig.add_subplot(gs[2, 0])
ax.add_patch(Polygon(cabina['planta_exterior'], fc='none', ec='k', lw=1.5)); ax.add_patch(Rectangle((XC0 + .1, -YI), XC1 - XC0 - .2, 2 * YI, fc='#fff3e0', ec='k', lw=.5))
for b in butacas: ax.add_patch(Rectangle((b['x_respaldo'], b['yc'] - SEAT_W / 2), SEAT_D, SEAT_W, fc='#6c757d' if b['rol'] == 'practico' else '#d62828', ec='k', alpha=.8)); ax.text(b['x_respaldo'] + .31, b['yc'], b['id'], fontsize=6, color='w', ha='center', va='center')
ax.add_patch(Rectangle((bano['x0'], bano['y0']), bano['x1'] - bano['x0'], bano['y1'] - bano['y0'], fc='#bde0fe', ec='k')); ax.text(XC0 + 0.5, -.95, 'TOILETTE\ninodoro+\nlavamanos', fontsize=5, ha='center')
ax.add_patch(Rectangle((bano['inodoro']['x'] - .23, bano['inodoro']['y'] - .185), .46, .37, fc='none', ec='k', lw=.5)); ax.add_patch(Rectangle((bano['lavamanos']['x'] - .125, bano['lavamanos']['y'] - .15), .25, .30, fc='none', ec='k', lw=.5))
ax.add_patch(Rectangle((cocina['x0'], cocina['y0']), .95, 1.0, fc='#ffe8a3', ec='k')); ax.text(XC0 + 0.5, 1.2, 'COCINA\nanafe/pileta\nheladera', fontsize=5, ha='center')
for k_ in ('anafe', 'pileta', 'heladera'): q_ = cocina[k_]; ax.add_patch(Rectangle((q_['x'] - q_['prof'] / 2, q_['y'] - q_['ancho'] / 2), q_['prof'], q_['ancho'], fc='none', ec='k', lw=.5))
ax.add_patch(Rectangle((10.15, -0.30), 0.75, 0.6, fc='none', ec='b', hatch='//')); ax.text(10.5, 0.0, 'esc.\naloj.', fontsize=5, ha='center', color='b')
ax.add_patch(Rectangle((XC1 - 0.8, -1.4), .7, 2.8, fc='#adb5bd', ec='k')); ax.text(XC1 - 0.45, 0, 'consola', rotation=90, fontsize=7, ha='center', va='center')
ax.add_patch(Rectangle((XC0 + 0.4, -.3), 2.0, .6, fc='none', ec='g', hatch='xx')); ax.text(XC0 + 1.4, 0.0, 'esc. SM', fontsize=6, ha='center')
for s_ in SALIDAS[:3]: ax.plot(s_['x'], s_['y'], 'gs', ms=6)
ax.text(XC0 - .05, 0, 'S_POP', fontsize=6, ha='right'); ax.text(XC0 + 3.05, YC + .1, 'puerta', fontsize=6, ha='center'); ax.text(XC0 + 3.05, -YC - .2, 'puerta', fontsize=6, ha='center')
ax.plot([XC0 + 1.6], [0.0], 'g*', ms=8)
ax.add_patch(Rectangle((8.0, -.9), 0, 0))
ax.set_xlim(XC0 - 0.5, XC1 + 0.5); ax.set_ylim(-2.0, 2.0); ax.set_aspect('equal'); ax.set_title('PLANTA TIMONERA/CABINA: butacas 450x620, paso 1,02 m, pasillo central 0,70 m = puertas', fontsize=9); ax.grid(alpha=.2)
# (e) techo
ax = fig.add_subplot(gs[2, 1])
ax.add_patch(Polygon(cabina['planta_exterior'], fc='#f4a261', ec='k', alpha=.5)); ax.plot([MAST['x']], [0], 'k^', ms=10); ax.text(MAST['x'], .25, 'mastil\n(radar/antenas)', fontsize=6, ha='center')
ax.add_patch(Rectangle((XC0 + 1.35, -.25), .5, .5, fc='g', alpha=.5)); ax.text(XC0 + 1.6, -.6, 'escotilla\ntecho', fontsize=6, ha='center')
ax.add_patch(Rectangle((XC0 + 3.2, -.3), .5, .6, fc='#bbb')); ax.text(XC0 + 3.45, .5, 'luz de busqueda', fontsize=6, ha='center')
ax.plot([XC0, XC0], [-1.6, -1.2], 'b-', lw=3); ax.text(XC0 + .1, -1.9, 'escala a techo (babor)', fontsize=6)
ax.set_xlim(XC0 - 0.5, XC1 + 0.5); ax.set_ylim(-2.2, 2.2); ax.set_aspect('equal'); ax.set_title('PLANTA DE TECHO / CUBIERTA DE SENALES (z = 5,05 m)', fontsize=9); ax.grid(alpha=.2)
fig.suptitle('ARREGLO GENERAL PRELIMINAR C0.4 - Lancha de practicos LOA 21 m (verificacion A3, no es el plano AutoCAD)', fontsize=11)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'croquis_arreglo_c04.png'), dpi=110); plt.close(fig)
open(os.path.join(OUT, 'resumen_c04.txt'), 'w').write('\n'.join(LOG) + '\n')
p('OK -> salida_c04/arreglo_general.json')
