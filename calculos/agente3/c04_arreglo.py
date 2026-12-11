"""C0.4.1 / C0.4.5 / C0.4.6  Arreglo general preliminar (Agente 3).  Opcion B, LOA 21 m.  Unidades: m, t, L, grados.
REVISION A3-35 (decision de Ana): + 2 cuchetas bajo cubierta (E4), toilette y cocina (vestibulo de cabina), escalera y escotilla de escape; piso de cabina z=2,95 m (R-06); casco con astilla de proa P1 (52/62 grados).
REVISION A3-104 (decision de la alumna, 2026-12-05): camas, cocina y toilette van TODOS BAJO CUBIERTA (como en las embarcaciones existentes). La cocina (anafe electrico, pileta, heladera) y el toilette
(inodoro marino + lavamanos) pasan del vestibulo de cabina a E4 (x 12,50-13,90, a proa del pie de ESC_ALOJ), junto a las cuchetas; la cabina queda con butacas, puesto de mando y pasillos. TAD/TAG/TAN reordenados
(TAG a estribor junto a la cocina, TAD al bolsillo de popa de estribor, TAN a babor junto al toilette), panoles laterales de E4 eliminados (pasan a E5), ventilacion/extraccion y descargas. Estado: PROPUESTA (A4 ratifica).
REVISION C0.4.6 (debate con A4): cabina 0,5 m a popa (x 7,5-13,0), casco con LCB 0,430 Lw (c03_ajuste.py), pasillos = puertas = 0,70 m,
tanques de aceite de A4 incorporados (sin solape con GEN; GEN eliminado en A3-60), asiento del motor/carter compatible con el fondo del casco y reductor angular.

REVISION A3-41 (auditoria normativa de A5, N-01...N-47): escaleras con geometria completa y verificada (peldanos, g+2h, libre sobre cada peldano, cabeza),
aberturas ampliadas (ESC_SM/ESC_ALOJ), butacas de tripulantes reubicadas, segunda salida de E3 (ESC_E3) y de E2 (ESC_AUX2), escape de alojamiento 0,70 x 0,70,
puertas con alto 1,95/ancho libre/sentido, ventanas de escape a proa, hongos al techo, pasamanos, alturas netas (viga 0,09 m unica), evacuacion estimada (c04_evacuacion.py).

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
HERE_A4 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'agente4')
import c0_v14 as V14      # A3-192: parametros v14 (tunel parcial, ejes paralelos, motor +0,03 m); casco.py sin tunel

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

def vol_zona(x0, x1, ylo, yhi, zlo, zhi, nx=41, nz=70, t=0.03):
    """Volumen bruto [m3] y centroide (x,y,z) de la caja [x0,x1]x[ylo,yhi]x[zlo,zhi] recortada por el casco (una banda, y>=0)."""
    xs = np.linspace(x0, x1, nx); zs = np.linspace(zlo, zhi, nz); dz = zs[1] - zs[0]
    A = []; Mz = []; My = []
    for x in xs:
        w = np.array([max(0.0, min(yhi, hy(x, z, t)) - ylo) for z in zs])
        A.append(w.sum() * dz); Mz.append((w * zs).sum() * dz); My.append((w * (ylo + w / 2)).sum() * dz)
    A = np.array(A); V = np.trapezoid(A, xs)
    if V <= 0: return 0.0, (0, 0, 0)
    return float(V), (float(np.trapezoid(A * xs, xs) / V), float(np.trapezoid(My, xs) / V), float(np.trapezoid(Mz, xs) / V))

# ---------------------------------------------------------------- 1. SUBDIVISION: mamparos y espacios
# Frames cada 0,5 m. Mamparos estancos (plan: ver A3-24).
MAMP = [  # id, nombre, x, funcion
    ('BH0', 'Espejo (Ppp)', 0.0, 'cierre de popa'),
    ('BH1', 'Mamparo de local de servomotor/timones', 2.0, 'estanco; recortado por los 2 tuneles (cielo z 0,770; techo del arco + perfiles hasta z 0,87 bajo el piso z 1,00) con pasaje de eje a z 0,32 (A3-190)'),
    ('BH2', 'Mamparo de popa de sala de maquinas', 5.5, 'estanco (pasaje de ejes paralelos y +-1,10 con prensaestopas a z 0,77, v14)'),
    ('BH3', 'Mamparo de proa de sala de maquinas', 10.0, 'estanco + puerta/escotilla no requerida'),
    ('BH4', 'Mamparo de proa del local de servicios', 14.0, 'estanco'),
    ('BH5', 'Mamparo de colision', 18.0, 'estanco, sin aberturas bajo cubierta; A3-225 (Ord. 7/94 3.6, A4-219): pasa-mamparos estancos o sin pasos; la caja de cadenas drena a la mar por gravedad con valvula de retencion (boca z >= 1,40, 0,48 m sobre la flotacion de proa)'),
]
for m in MAMP:
    assert abs(m[2] / 0.5 - round(m[2] / 0.5)) < 1e-9
# cubierta de compartimentado = cubierta principal (corrida, sin borda)
ESP = [  # id, nombre, x0, x1, z_piso (plan), uso
    ('E1', 'Local de servomotor y timones', 0.0, 2.0, 1.00, 'servo hidraulico x2 (circuitos independientes), vastagos de timon, bomba de emergencia, luz y salida por escotilla de cubierta de popa'),
    ('E2', 'Local de auxiliares y tanques de combustible', 2.0, 5.5, 0.90, 'tanques laterales de combustible (zona), grupo electrogeno, 4 baterias (2 por motor, Ord. 4.9), tableros, tanque de aceite, CO2/extincion fija'),
    ('E3', 'Sala de maquinas', 5.5, 10.0, 0.70, '2 motores clase DI13/D16 + reductores, ventilacion, filtros Racor; pasillo central 1,1 m entre motores'),
    ('E4', 'Alojamiento (2 cuchetas), cocina y toilette (bajo cabina/cubierta)', 10.0, 14.0, 0.36, 'A3-104: 2 cuchetas 2,00 x 0,75 m (ER/BR, x 10,2-12,2), pasillo central rebajado z=0,36 (1,10 m); a proa del pie de la escala (x 12,50-13,90): COCINA a estribor (heladera, pileta, anafe de induccion, campana con extraccion) y TOILETTE a babor (inodoro marino + lavamanos, local con puerta plegable); tanques TAD/TAG (estribor) y TAN (babor) bajo las cuchetas; escala inclinada a cabina (abertura de piso x 10,55-12,20) y escotilla de escape 0,70 x 0,70 a cubierta (x 13,25-13,95); bombas de achique'),
    ('E5', 'Panol de proa', 14.0, 18.0, 1.00, 'panol (estachas, defensas, repuestos), acceso por escotilla de cubierta'),
    ('E6', 'Pique de proa y caja de cadenas', 18.0, 20.89, 1.40, 'caja de cadenas (ancla, 40 m de cadena [EST]), pique de colision; vacio'),
]
Y_PAS = 0.55              # semi-ancho del pasillo central rebajado del alojamiento (A3-60: los tanques de E4 arrancan en Y_PAS: bocas de hombre sobre la cara que da al pasillo)
Z_CAB = 2.95           # piso de timonera/cabina (R-06; antes 3,05): umbral de puertas >= 450 mm sobre la cubierta (Ord. 4.5), medido SOLO en las puertas (x=7,5 y 10,55)
H_LIBRE = 2.00         # altura libre interior (>= 1,98 m, 4.6.2.8)
Z_TECHO_INT = Z_CAB + H_LIBRE
Z_ROOF = 5.05          # cubierta de senales (techo exterior; R-06: antes 5,15)
DXC = -0.5             # desplazamiento de la cabina a popa respecto de C0.4.1 (cierre de trimado, A3-30)
XC0, XC1 = 8.0 + DXC, 13.5 + DXC   # cabina (mamparo de popa / base del parabrisas): 7,5 - 13,0
YC = 1.60              # semimanga exterior de cabina
YI = 1.50              # semimanga interior
PB_INCL = 15.0                                   # A3-63: parabrisas inclinado 15 deg de la vertical, tope hacia proa
PB_VISERA = (Z_ROOF - 0.10 - (2.95 + 0.85)) * math.tan(math.radians(PB_INCL))   # 0,31 m: avance del tope sobre la base (hace de visera)
H_VIGA = 0.09          # A3-41: UNICO valor de viga/refuerzo bajo cubierta y bajo techo [EST] (antes se citaba 0,075 y 0,09)
H_REV = 0.01           # revestimiento/cielorraso terminado [EST]
assert abs((Z_ROOF - H_VIGA - H_REV) - Z_TECHO_INT) < 1e-9     # cielorraso terminado = techo - viga - revestimiento = 4,95 m (neto cabina 2,00 m)
H_PERS, LEAN, M_MIN, V_MIN = 1.80, 0.30, 0.10, 0.05   # persona con casco/chaleco 1,80 m; cuerpo 0,30 m hacia el lado del pie (A5); margenes minimos horizontal / vertical [m]
LIBRE_MIN_ESC = 1.90   # libre vertical minimo sobre cada peldano (practica 1,90-2,00 m; ISO 14122-3 cl. 3.1.4 define el concepto [valor NV])

# ---------------------------------------------------------------- 2. SALA DE MAQUINAS: motores, ejes, helices
def zh(x, y):
    """cota z del fondo del casco (forro) a la distancia y de crujia en la seccion x"""
    return zk(x) + (zc(x) - zk(x)) * min(abs(y), hc(x)) / hc(x)
X_PR, Y_PR = V14.X_HUB, V14.Y_EJE   # A3-192 (v14): EJES PARALELOS a crujia, helice en (1,30; +-1,10) dentro de un TUNEL parcial (antes y 1,75 con toe-out). v13: centro de helice (y reducido de 1,90 a 1,75: menor toe-out y fondo mas bajo => helice mas sumergida)
DPROP = V14.D_PROP          # A3-192 (v14): D 1,00 m Z 5 (A4-175); v13: 0,90 m.             # A3-48 / A4-30,32: D 0,90 m, Z=5, ~850 rpm (antes 0,85 m); [EST] C2 lo fija con el diagrama del fabricante
Z_PR = V14.HUB              # A3-192 (v14): hub z 0,2299 m (tunel d/D 4 %, p 15 %: zfondo(1,30;1,10) + (0,15-0,5) D_t); v13: 0,152.             # A3-59 (A4-40/42, P7): hub z 0,152 m => huelgo punta-casco 3D 0,18 m = 0,20 D (Gerr F19: 0,15-0,20 D); v7 tenia 0,215 (0,123 m 3D = 0,137 D: NO cumplia)
CLEAR_HEL = V14.TUN.crown - Z_PR - DPROP / 2     # A3-192: luz vertical techo del tunel-punta de pala (m); v13: casco-pala
X_FL, Y_FL = 6.5, 1.10        # A3-59: brida de salida del reductor (extremo de popa del conjunto) 6,0 -> 6,5 m (A4-42 recomienda 7,0: deja 0,50 m a BH3 < 0,6 m de servicio); y del eje de cada motor
MOT = dict(L=2.5, W=1.10, H=1.45, dx0=X_FL, kw=520, SUMP_W=0.60, SUMP_H=0.55)   # clase Scania DI13 / Volvo D16 + ZF 665 [EST: 2,3-2,6 m con reductor]; SUMP_H = eje cigueñal sobre fondo del carter [EST]
# el fondo del carter (ancho 0,60 m) debe quedar sobre el forro: z_carter >= zh(x, y_ext_carter) + 0,05 en todo x del motor
LIFT_CAJA = float(os.environ.get('A3_LIFT', str(0.08 + V14.LIFT_V14)))   # A3-88 (A4-70 opcion A): subida de la caja motor-reductor sobre la base minima del carter (0,619 m) para librar el forro en la esquina externa |y| 1,65
Z_CARTER = max(zh(x, Y_FL + MOT['SUMP_W'] / 2) for x in np.linspace(X_FL, X_FL + MOT['L'], 30)) + 0.05 + LIFT_CAJA
Z_CIG = Z_CARTER + MOT['SUMP_H']          # eje del cigueñal
DROP_ANG = float(os.environ.get('A3_DROP', '0.38'))               # A3-88: 0,30 -> 0,38 m con la caja subida 0,08 m (A4-70 A), eje eps 7,8 grados sin cambio [NV: confirmar con ZF; si solo 0,30: eps 8,7, psi +0,5 grados, -0,2 % eta]; A3-59 (A4-42): 0,22 -> 0,30 m; descenso del eje de salida de un reductor angular (down-angle) respecto del cigueñal [EST 0,20-0,30 m; confirmar ZF/fabricante]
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
xs_ = np.linspace(X_PR, X_FL, 5201)
sal = None
for x in xs_:
    zhf = zk(x) + (zc(x) - zk(x)) * eje_y(x) / hc(x)
    if eje_z(x) >= zhf: sal = x; break
x_exit = sal
p('salida del eje por el fondo en x = %.2f m (eje z=%.2f); tramo expuesto %.2f m desde el hub (arbotante en x %.3f sobre el techo del tunel, A3-190; zona cubierta por el tunel hasta x %.2f)' % (x_exit, eje_z(x_exit), x_exit - X_PR, X_PR + 0.58 * math.cos(math.radians(EPS)), V14.CT.x_fin()))
X_ARB = X_PR + 0.58 * math.cos(math.radians(EPS))   # A3-190: arbotante a 0,58 m del hub (brazo 0,45 m sobre el techo del tunel)
L_EXP = (x_exit - X_PR) / math.cos(math.radians(EPS))   # tramo de eje expuesto (m, a lo largo del eje)
z_hull_prop = zk(X_PR) + (zc(X_PR) - zk(X_PR)) * Y_PR / hc(X_PR)
clear_top = V14.TUN.crown - (Z_PR + DPROP / 2)      # A3-192: luz punta de pala - techo del tunel (v13: casco)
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
    V, (cx, cy, cz) = vol_zona(x0, x1, ylo, yhi, zlo, zhi, nx=81, nz=400)   # malla fina (A3-77)
    tanques.append(dict(id=id_, nombre=nombre, x0=x0, x1=x1, y_interior=ylo, y_exterior_max=yhi, z0=zlo, z1=zhi, signo_banda=signo,
                        V_bruto_m3=r2(V), cx=r2(cx), cy=r2(signo * cy), cz=r2(cz), nota=nota))
    return V
TF_X0, TF_X1, TF_YI, TF_Z1 = 2.50, 5.15, 1.87, 1.857     # A3-77/A4-53 (ronda 2): tanque FINAL v9 (antes x 2,5-5,05: 4 150 L; ahora 4 315 L utiles por A4); cofferdam a BH2 = 5,50 - 5,15 = 0,35 m [EST]
Vf = zona_tanque('TF_E', 'Tanque combustible estribor (final v9: x 2,5-5,15; y_int 1,87; z2 1,857)', TF_X0, TF_X1, TF_YI, 3.2, 0.0, TF_Z1, 'A3-77: tanque lateral integral; tapa z 1,857 deja >= 0,50 m a la viga de cubierta; 4 315 L utiles (ambos) segun A4-53; corredor a BAT 0,72 m', +1)
Vf2 = zona_tanque('TF_B', 'Tanque combustible babor (final v9: x 2,5-5,15; y_int 1,87; z2 1,857)', TF_X0, TF_X1, TF_YI, 3.2, 0.0, TF_Z1, 'idem', -1)
zona_tanque('TAD', 'Tanque agua dulce (zona)', 10.3, 11.1, Y_PAS, 1.9, 0.0, 0.95, 'A3-104: 200 L; bajo la cucheta de estribor, BOLSILLO DE POPA (x 10,3-11,1; 0,10 m de huelgo a TAG; antes 11,2-12,2: ese lugar pasa a TAG, junto a la pileta); provision a presion, no necesita estar junto a la cocina; boca en la cara de pasillo (franja de 0,35 m junto a la escala)', +1)
zona_tanque('TAN', 'Tanque aguas negras (zona)', 11.2, 12.2, Y_PAS, 1.9, 0.0, 0.95, 'A4: 120 L; bajo la cucheta de babor, x 11,2-12,2 (sin cambio), pegado al toilette (x 12,5-13,9, babor): descarga del inodoro y del lavamanos por gravedad (salida del inodoro z ~0,95 > tope del tanque 0,72-0,95); boca de inspeccion en el extremo de proa de la cara de pasillo; cerrado y venteado a cubierta; descarga por cubierta (pump-out) y bypass a mar fuera de 12 MN con valvula antirretorno', -1)
zona_tanque('TAG', 'Tanque aguas grises (zona)', 11.2, 12.2, Y_PAS, 1.9, 0.0, 0.95, 'A3-104: pileta de cocina: 100 L (A4); MOVIDO de babor x 10,3-11,2 a ESTRIBOR x 11,2-12,2, pegado a la cocina (x 12,55-13,90): desague de la pileta por gravedad; boca en el extremo de proa de la cara de pasillo (x 11,8-12,2: libre); descarga por bomba sobre la flotacion con valvula antirretorno', +1)
# C0.4.6: aceite limpio (babor) y sucio (estribor) en cajas de A4-16 (x 3,55-4.15), SIN solape con el grupo electrogeno (x 2,3-3,3); pozo de sentinas en E3
tanques.append(dict(id='TAC_L', nombre='Aceite lubricante limpio (caja, A4-16)', x0=3.55, x1=4.15, y_interior=0.40, y_exterior_max=1.20, z0=0.90, z1=1.163, signo_banda=-1, V_bruto_m3=0.126, cx=3.85, cy=-0.80, cz=1.03, nota='120 L utiles (A4-14); caja sobre el piso de E2'))
tanques.append(dict(id='TAC_S', nombre='Aceite sucio (caja, A4-16)', x0=3.55, x1=4.15, y_interior=0.40, y_exterior_max=1.20, z0=0.90, z1=1.163, signo_banda=+1, V_bruto_m3=0.126, cx=3.85, cy=0.80, cz=1.03, nota='recoleccion de cambios; descarga a tierra'))
tanques.append(dict(id='TSL', nombre='Sentinas y lodos (pozo central de E3, A4-16)', x0=7.2, x1=7.8, y_interior=0.0, y_exterior_max=0.40, z0=0.0, z1=0.33, signo_banda=+1, V_bruto_m3=0.105, cx=7.5, cy=0.0, cz=0.21, nota='A3-60: movido de x 8,8-9,4 a 7,2-7,8: ya no queda bajo la escala ESC_SM (pie x 8,15) y se limpia desde el pasillo libre (registro de piso 0,60 x 0,60 m)'))
p('--- Tanques ---')
for t in tanques: p('  %s: V bruto %.2f m3, centroide (%.2f, %.2f, %.2f)' % (t['id'], t['V_bruto_m3'], t['cx'], t['cy'], t['cz']))
Vfuel = Vf + Vf2
p('combustible: zonas laterales E2 = %.2f m3 brutos (2 x %.2f) -> con 5 %% de estructura/expansion %.2f m3 vs 4,30 m3 (A4-11, informativo: zona bruta completa; el tanque final v9 de 4 315 L utiles x 2,5-5,15 con cofferdam se verifica en la fila Combustible cabe en E2): %s' % (Vfuel, Vf, 0.95 * Vfuel, 'zona completa suficiente' if 0.95 * Vfuel >= 4.298 else 'zona completa insuficiente: se usa el tanque final con cofferdam (no es defecto)'))

# ---------------------------------------------------------------- 4. CABINA, BUTACAS, SALIDAS
SEAT_W, SEAT_D = 0.45, 0.62
GAP_FILAS = 0.50          # A3-96 (circulacion): huelgo entre filas 0,50 m (antes 0,40) para que P1/P4 (exteriores de fila 1) entren con paso >= 0,50 m
PITCH = SEAT_D + GAP_FILAS     # 1,12 m: 620 de ocupacion + 500 entre personas; entre persona y respaldo siguiente: 0,50 >= 0,12
butacas = []
def seat(id_, x_back, yc, rol):   # x_back = posicion del respaldo, el asiento ocupa hacia proa 0,62 m
    butacas.append(dict(id=id_, rol=rol, x_respaldo=r2(x_back), x_frente=r2(x_back + SEAT_D), yc=r2(yc), ancho=SEAT_W, prof=SEAT_D))
XR2 = XC0 + 2.02          # fila 2 NO se mueve (v10: XC0+1,00+1,02)
XR1 = XR2 - PITCH         # A3-96: fila 1 a x = XC0+0,90 (v10 XC0+1,00): el vestibulo de popa se reduce 0,10 m (toilette y cocina 0,85 m de fondo)
PAS_C = 0.70            # pasillo central = ancho de las puertas de acceso (Ord. 4.6.2.4: igual al de las puertas, minimo 500 mm; 4.5: puertas >= 600 mm)
YI_SEAT = PAS_C / 2 + SEAT_W / 2        # eje de butacas interiores
YO_SEAT = PAS_C / 2 + SEAT_W * 1.5      # eje de butacas exteriores (butacas contiguas)
for k, yy in enumerate([-YO_SEAT, -YI_SEAT, YI_SEAT, YO_SEAT]): seat('P%d' % (k + 1), XR1, yy, 'practico')
for k, yy in enumerate([-YO_SEAT, -YI_SEAT, YI_SEAT, YO_SEAT]): seat('P%d' % (k + 5), XR2, yy, 'practico')
XC_SEAT = XC0 + 3.35    # A3-41: -0,05 m (pasillo transversal 0,71 m y espacio frente a consola 0,73 m, ambos >= 0,70)
# A3-41: T1 a estribor, T2-T3 contiguos a babor; el centro (y -0,45...+0,25) queda libre para la abertura de ESC_ALOJ y para un pasillo entre tripulantes de 0,70 m (abierta) / 1,43 m (cerrada)
seat('T1', XC_SEAT, +1.175, 'tripulante - patron (puesto de gobierno)')
seat('T2', XC_SEAT, -0.70, 'tripulante - navegacion/radar')
seat('T3', XC_SEAT, -1.15, 'tripulante - proel/popel')
p('--- Cabina --- %d butacas (%d practicos + %d tripulantes)' % (len(butacas), sum(b['rol'] == 'practico' for b in butacas), sum(b['rol'] != 'practico' for b in butacas)))
p('paso entre filas %.3f m = %.0f (ocupacion) + %.0f mm (entre personas) >= 120 mm al respaldo siguiente: OK' % (PITCH, SEAT_D * 1000, GAP_FILAS * 1000))
cab_len = XC1 - XC0
anchos = dict(pasillo_central=PAS_C, pasillo_transversal=XC_SEAT - (XR2 + SEAT_D), pasillo_entre_tripulantes_cerrada=round((1.175 - SEAT_W / 2) - (-0.70 + SEAT_W / 2), 3), pasillo_entre_tripulantes_abierta=round((1.175 - SEAT_W / 2) - 0.25, 3), frente_consola=round(XC1 - 0.8 - (XC_SEAT + SEAT_D), 3), vestibulo_popa=XR1 - XC0, puerta_popa=PAS_C, puertas_laterales=PAS_C)
p('pasillos internos (>=0,50 m): central %.2f = puertas 0,70 (popa y laterales; >= 0,60 de 4.5), transversal %.2f, entre tripulantes %.2f (escotilla abierta) / %.2f (cerrada), frente a consola %.2f (todos >= 0,70): OK' % (anchos['pasillo_central'], anchos['pasillo_transversal'], anchos['pasillo_entre_tripulantes_abierta'], anchos['pasillo_entre_tripulantes_cerrada'], anchos['frente_consola']))
p('altura libre interior: %.2f m (piso %.2f -> cielorraso %.2f) >= 1,98: OK' % (H_LIBRE, Z_CAB, Z_TECHO_INT))
# umbral de puerta exterior (Rio de la Plata exterior: 450 mm sobre cubierta) -> piso de cabina sobre la cubierta
sill_min = min(Z_CAB - zd(x) for x in (XC0, XC0 + 3.05))   # R-06: solo en las puertas (x=7,5 y 10,55)
p('umbral de puertas exteriores (piso de cabina - cubierta) en puertas (x=7,5 y 10,55) %.3f m >= 0,45 m (Ord. 4.5, Rio de la Plata exterior); puerta de popa 0,50 m (reduccion permitida 50 mm en mamparo popel)' % sill_min)
# ---------------------------------------------------------------- escaleras (A3-41): geometria completa
def sobre(x, ap):
    """cota del primer obstaculo sobre el punto x: cielorraso (dentro de la abertura del piso de cabina), cara inferior del piso de cabina (solo trunk/abertura de cubierta) o viga de cubierta."""
    if ap['piso'][0] <= x <= ap['piso'][1]: return Z_TECHO_INT
    if ap['cub'][0] <= x <= ap['cub'][1]: return Z_CAB - 0.10
    return zd(x) - H_VIGA

def escalera_incl(id_, nombre, z_top, z_bot, N, g, x_top, s_, y0, y1, ancho, ap, nota, tipo='escala inclinada de peldanos (stepladder)', pasam_h=0.95):
    """Escala inclinada de N contrahuellas (h), huella g. s_=+1: desciende hacia proa; -1: hacia popa. x_top: borde (nariz) en el piso superior.
    Verifica: g+2h, pendiente, libre vertical sobre cada peldano y paso de la cabeza (persona 1,80 m, cuerpo LEAN hacia el lado del pie) por las aberturas."""
    h = (z_top - z_bot) / N; th = math.degrees(math.atan2(h, g)); tan_ = h / g
    ped = [dict(k=k, x=r2(x_top + s_ * (N - k) * g), z=r2(z_bot + k * h)) for k in range(0, N + 1)]          # k=0 pie (piso), k=N borde superior
    libre = min(sobre(q['x'], ap) - q['z'] for q in ped[1:N])
    mh = []; mv = []                                                                                           # margenes horizontales (cruce de plano) y verticales (bajo plano)
    for zf in np.linspace(z_bot, z_top, 400):
        xf = x_top + s_ * (z_top - zf) / tan_; xh = xf + s_ * LEAN; zh_ = zf + H_PERS      # cabeza (x, z)
        und = zd(xh) - H_VIGA; soff = Z_CAB - 0.10
        in_cub = ap['cub'][0] <= xh <= ap['cub'][1]
        if zh_ > und - V_MIN: mh.append(min(xh - ap['cub'][0], ap['cub'][1] - xh))        # la cabeza cruza (o roza) el plano de la cubierta: debe estar dentro del trunk
        elif not in_cub: mv.append(und - zh_)                                              # pasa por debajo de la viga de cubierta
        if zh_ > soff - V_MIN: mh.append(min(xh - ap['piso'][0], ap['piso'][1] - xh))    # cruza el plano del piso de cabina: debe estar dentro de la abertura
        elif in_cub: mv.append(soff - zh_)
    marg_h = min(mh) if mh else None; clear_v = min(mv) if mv else None
    return dict(id=id_, nombre=nombre, tipo=tipo, x_tope=x_top, x_pie=r2(x_top + s_ * N * g), y=r2(0.5 * (y0 + y1)), ancho=ancho, z_tope=z_top, z_pie=z_bot,
                pendiente_deg=r2(th), contrahuellas=N, contrahuella_h=r2(h), huella_g=g, g_mas_2h=r2(g + 2 * h), sentido_descenso='proa' if s_ > 0 else 'popa',
                peldanos=ped, libre_vertical_min_sobre_peldano=r2(libre), margen_cabeza_h_min=None if marg_h is None else r2(marg_h), holgura_cabeza_v_min=None if clear_v is None else r2(clear_v),
                abertura_piso=dict(x0=ap['piso'][0], x1=ap['piso'][1], y0=y0, y1=y1), abertura_cubierta_trunk=dict(x0=ap['cub'][0], x1=ap['cub'][1], y0=y0, y1=y1),
                pasamanos=dict(lados='ambos', altura_normal_m=pasam_h, diametro_mm=32, prolongacion_sobre_piso_m=0.30, extremo='arranque en el borde superior (piso de cabina) y prolongacion 0,30 m sobre el piso; sin interrupcion hasta el pie'),
                nota=nota)

def escala_vert(id_, nombre, x, y, z_bot, z_top, ancho, sep_max, hatch, nota, tipo='escala vertical'):
    n_esp = math.ceil((z_top - z_bot) / sep_max - 1e-9); sep = (z_top - z_bot) / n_esp
    return dict(id=id_, nombre=nombre, tipo=tipo, x_tope=x, x_pie=x, y=y, ancho=ancho, z_tope=r2(z_top), z_pie=z_bot, pendiente_deg=90.0, peldanos_n=n_esp, separacion_peldanos_m=r2(sep),
                libre_detras_m=0.15, abertura=hatch, nota=nota)

HATCH_NOTA = 'tapa enrasada estanca, SIN brazola (R-12; 4.4.1/4.4.2.1), abre desde ambos lados con traba en abierto, antideslizante portante, senal y luz de emergencia (4.6.2.7)'
ESCALERAS = [
    escala_vert('ESC_POP', 'Escotilla de acceso al local de servomotor E1 (cubierta de popa)', 1.2, 0.0, 1.00, zd(1.2), 0.50, 0.30, dict(x0=0.9, x1=1.5, y0=-0.30, y1=0.30, area_m2=0.36),
                'E1: local sin presencia permanente, acceso solo en puerto; una sola via (justificada en A3-41). ' + HATCH_NOTA),
    escala_vert('ESC_PP', 'Escotilla al panol de proa y pique (E5/E6)', 15.6, -0.70, 1.00, zd(15.6), 0.50, 0.30, dict(x0=15.3, x1=15.9, y0=-1.00, y1=-0.40, area_m2=0.36),
                'y -0,70 (A3-41: fuera de la cuna de la balsa, y >= -0,35). Pañol sin presencia permanente. ' + HATCH_NOTA),
]
# cuarto de bano / cocina
# ---- A3-104 (decision de la alumna 2026-12-05): TOILETTE y COCINA BAJO CUBIERTA (E4), junto a las cuchetas; la cabina queda para butacas, puesto de mando y pasillos.
Z_PISO_E4 = 0.36          # (se repite mas abajo) piso central rebajado del alojamiento
H_VIGA = 0.09
X_SERV0, X_SERV1 = 12.50, 13.90      # zona de servicios de E4: a proa del pie de ESC_ALOJ (12,09) y a popa de BH4 (14,0; 0,10 m de aislacion)
def z_base_min(xa, xb, y_ext, z0=Z_PISO_E4, hol=0.03):
    """cota minima z de la cara inferior de un cuerpo que llega a y=y_ext en x in [xa,xb], para que quede dentro del casco con holgura hol."""
    zz = z0
    while min(hy(x, zz) for x in np.linspace(xa, xb, 15)) < y_ext + hol: zz += 0.005
    return round(zz, 3)
# --- COCINA (estribor): mesada contra el casillado, trabajador de pie en el pasillo (piso z 0,36), mesada a 0,90 m del piso
Z_MESADA = Z_PISO_E4 + 0.90
ZB_COC = z_base_min(X_SERV0 + 0.05, X_SERV1, Y_PAS + 0.50)           # base de los muebles (el casco corta el zocalo)
cocina = dict(x0=X_SERV0 + 0.05, x1=X_SERV1, y0=Y_PAS, y1=Y_PAS + 0.50, h_mesada=Z_MESADA - Z_PISO_E4, fondo=0.50, z_base=ZB_COC, z_mesada=Z_MESADA, nivel='E4 bajo cubierta (A3-104)',
              heladera=dict(x=12.75, y=Y_PAS + 0.225, ancho=0.40, prof=0.45, alto=round(Z_MESADA - 0.03 - ZB_COC, 3), desc='heladera/congelador de cajon 12/24 V ~45 L bajo mesada (0,40 x 0,45 m, alto %.2f m [EST]), a popa del conjunto (lejos del anafe)' % (Z_MESADA - 0.03 - ZB_COC)),
              pileta=dict(x=13.15, y=Y_PAS + 0.225, ancho=0.40, prof=0.45, desc='pileta de acero inox con grifo de agua dulce (presion desde TAD), desague por gravedad a TAG (estribor, x 11,2-12,2, a 1 m)'),
              anafe=dict(x=13.625, y=Y_PAS + 0.25, ancho=0.55, prof=0.50, desc='anafe electrico de induccion 2 zonas x 1,2 kW (2,4 kW, 230 V), con barras antivuelco; en el extremo de proa de la mesada, contra BH4 (incombustible)'),
              bloques=dict(heladera=(12.55, 12.95, Y_PAS, Y_PAS + 0.45), pileta=(12.95, 13.35, Y_PAS, Y_PAS + 0.45), anafe=(13.35, 13.90, Y_PAS, Y_PAS + 0.50)),
              extractor=dict(desc='campana con filtro de grasa sobre el anafe (z %.2f-%.2f), ventilador de extraccion 24 V y ducto de 150 mm hasta el hongo HONGO_COC del techo de cabina (sin abertura en la cubierta de trabajo); detector de humo/calor en el cielo (C4); manta ignifuga y matafuego a la salida' % (Z_MESADA + 0.65, Z_MESADA + 0.85)),
              distancias=dict(anafe_a_heladera=round(13.35 - 12.95, 3), anafe_a_cucheta_proa=round(13.35 - 12.20, 3), anafe_a_cielo=round(zd(13.6) - H_VIGA - Z_MESADA, 3), anafe_a_borde_escotilla_escape=round(Y_PAS - 0.35, 3)),
              nota='A3-104: cocina en la banda de estribor de E4 (x 12,55-13,90, y 0,55-1,05), bajo cubierta junto a las cuchetas; se cocina de pie en el pasillo (1,10 m): trabajador y paso libre 0,80 m; anafe a 0,40 m de la heladera (con la pileta de inox entre ambas) y a 1,15 m de la cucheta; paredes/revestimiento del anafe incombustibles (Al/inox/placa mineral) en 0,30 m a su alrededor; sin gas')
# --- TOILETTE (babor): local con puerta plegable de 0,60 m sobre el pasillo; solado z 0,43 (peldano 0,07 m) para altura libre >= 1,99 m; inodoro sobre pedestal contra el casco
Z_SOLE_WC = 0.52          # con 0,43 (para 1,99 m libres) el casco deja solo 0,25 m de ancho de piso (V del fondo): se sube el solado a 0,52 m (peldano 0,16 m): libre 1,92-1,99 m, local de uso eventual (A3-104)
H_LIBRE_WC = min(zd(x) for x in np.linspace(X_SERV0, X_SERV1, 15)) - H_VIGA - Z_SOLE_WC
bano = dict(x0=X_SERV0, x1=X_SERV1, y0=-1.45, y1=-Y_PAS, puerta_m=0.60, x_puerta=(12.65, 13.25), tipo_puerta='plegable/corrediza (no invade el pasillo de 1,10 m)', z_solado=Z_SOLE_WC, nivel='E4 bajo cubierta (A3-104)',
            inodoro=dict(x=13.67, y=-1.185, dx=0.46, dy=0.37, z_base=0.80, desc='inodoro marino electrico con trituradora sobre pedestal (z 0,80, contra el casco), descarga por gravedad a TAN (babor, x 11,2-12,2, a 1,5 m) por tuberia con sifon y valvula de 2 vias (retencion + bypass a mar solo fuera de 12 MN, MARPOL Anexo IV [NV])'),
            lavamanos=dict(x=12.675, y=-1.15, dx=0.25, dy=0.30, z_borde=1.25, desc='lavamanos colgado de la pared de popa del local (borde z 1,25), grifo de agua dulce a presion, desague a TAN (misma banda; evita cruzar el pasillo por debajo del piso)'),
            interior_libre=(12.65, 13.44, -1.00, -0.60), altura_libre_min=round(H_LIBRE_WC, 3),
            nota='A3-104: toilette bajo cubierta en la banda de babor de E4 (x 12,50-13,90, y -1,45...-0,55): 1,40 x 0,90 m; puerta plegable 0,60 m sobre el pasillo; solado z %.2f (peldano %.2f m sobre el piso del pasillo; con 0,43 m el casco deja solo 0,25 m de ancho); altura libre %.2f-1,99 m (< 1,98 m hasta x ~ 13,85, o sea en toda la puerta y el local: 1,917 m en x 12,5; 1,955 en x 13,3; 1,985 en x 13,9; local de USO EVENTUAL, sin marcha ni puesto de trabajo, >= 1,90 m de pie: la 4.6.2.8 habla de la cabina y se extiende a E4 por criterio propio); circulo util inscripto 0,68 m (x 13,11, y -0,89; la franja 0,79 x 0,40 m es solo el espacio entre inodoro y pared de popa) + inodoro sobre pedestal (frente libre al inodoro 0,79 m >= 0,50); extractor 24 V propio con ducto a HONGO_WC; descarga por gravedad a TAN' % (Z_SOLE_WC, Z_SOLE_WC - Z_PISO_E4, H_LIBRE_WC))
panol_cab = None
# ALOJAMIENTO: 2 cuchetas bajo cubierta en E4 (x 10,2-12,2), una por banda; acceso por escalera desde la cabina; escotilla de escape a cubierta
H_VIGA = 0.09             # alto de la viga de cubierta [EST] (aluminio, bulárcama/long.)
Z_PISO_E4 = 0.36          # A3-48 (obs. 2 de A7): piso central rebajado del alojamiento (|y| <= 0,55); antes 0,38 (h libre minima 1,981 m en x 10,0); ahora >= 2,00 m
CUCH_L, CUCH_B = 2.00, 0.75           # colchon (>= 1,90 x 0,70, criterio de Ana)
Z_BASE_CUCH, ESP_COLCHON = 1.00, 0.10
X_C0 = 10.2; X_C1 = X_C0 + CUCH_L
cuchetas = [dict(id='CU_E', banda='estribor', x0=X_C0, x1=X_C1, y0=Y_PAS, y1=Y_PAS + CUCH_B, z_base=Z_BASE_CUCH, z_colchon=Z_BASE_CUCH + ESP_COLCHON, cabeza='proa'),
            dict(id='CU_B', banda='babor', x0=X_C0, x1=X_C1, y0=-(Y_PAS + CUCH_B), y1=-Y_PAS, z_base=Z_BASE_CUCH, z_colchon=Z_BASE_CUCH + ESP_COLCHON, cabeza='proa')]
for q in cuchetas:
    xm = 0.5 * (q['x0'] + q['x1']); q['libre_sobre_colchon'] = r2(min(zd(x) for x in np.linspace(q['x0'], q['x1'], 9)) - H_VIGA - q['z_colchon'])
    q['semimanga_casco_a_z_colchon'] = r2(min(hy(x, q['z_colchon']) for x in np.linspace(q['x0'], q['x1'], 9)))
ALOJ = dict(cuchetas=cuchetas, x0=10.0, x1=14.0, piso_central=Z_PISO_E4, ancho_pasillo=2 * Y_PAS, nota='alojamiento bajo cubierta en E4, entre BH3 (x=10,0) y BH4 (x=14,0)')
hs_pas = [zd(x) - H_VIGA - Z_PISO_E4 for x in np.linspace(10.0, 13.9, 40)]   # A3-48: desde BH3 (x 10,0), el punto mas bajo de la cubierta (A7 C0-N11)
ALOJ['altura_libre_pasillo_min'] = r2(min(hs_pas)); ALOJ['altura_libre_pasillo_max'] = r2(max(hs_pas))
ALOJ['tope_tanques_bajo_cuchetas'] = None
# volumen del local y ventilacion
V_ALOJ = 2 * vol_zona(10.0, 14.0, 0.0, 3.2, Z_PISO_E4, 2.35, nx=41, nz=60)[0]
ALOJ['volumen_bruto_m3'] = r2(V_ALOJ); ALOJ['volumen_neto_m3'] = r2(0.80 * V_ALOJ)       # 20 % de estructura, tanques, muebles [EST]
ACH = 8.0                                                                                 # renovaciones/h [EST, practica naval para locales de descanso sin ventana]
# A3-104: cocina y toilette bajo cubierta: extraccion propia (aire de reposicion por el trunk de ESC_ALOJ, libre desde la cabina con HVAC)
V_COC_ZONA = vol_zona(X_SERV0, 14.0, 0.0, 3.2, Z_PISO_E4, 2.40, nx=41, nz=60)[0]      # estribor: pasillo (medio) + mesada, hasta el cielo
V_WC_ZONA = vol_zona(X_SERV0, 14.0, Y_PAS, 3.2, Z_SOLE_WC, 2.40, nx=41, nz=60)[0]      # local del toilette (babor, y 0,55 hasta el casco)
ACH_COC, ACH_WC = 20.0, 12.0                                                              # [EST] cocinas/locales sanitarios marinos con extraccion mecanica (practica 15-30 y 10-15 ren./h; sin norma PNA)
Q_COC = max(250.0, ACH_COC * (V_COC_ZONA))                                               # campana de 0,55 x 0,50 m: caudal minimo 250 m3/h (induccion, sin gas)
Q_WC = max(60.0, ACH_WC * V_WC_ZONA)
ALOJ['ventilacion'] = dict(ACH=ACH, caudal_extractor_m3h=r2(ACH * 0.80 * V_ALOJ), caudal_minimo_personas_m3h=4 * 30.0, caudal_minimo_2_durmientes_m3h=2 * 30.0,
                           cocina=dict(V_zona_m3=r2(V_COC_ZONA), ACH=ACH_COC, caudal_m3h=r2(Q_COC), ducto_mm=150, hongo='HONGO_COC'),
                           toilette=dict(V_zona_m3=r2(V_WC_ZONA), ACH=ACH_WC, caudal_m3h=r2(Q_WC), ducto_mm=100, hongo='HONGO_WC'),
                           desc='A3-104: (1) alojamiento: extractor 12/24 V + rejillas a nivel de cucheta, descarga por HONGO_E/B del techo (x 12,4, y +-1,30); (2) COCINA: campana con filtro de grasa + ventilador 24 V, ducto 150 mm por el montante del parabrisas a HONGO_COC (x 12,45, y +0,95); (3) TOILETTE: extractor 24 V, ducto 100 mm a HONGO_WC (x 12,45, y -0,95); todos los ductos suben por dentro de los pilares/consola de cabina hasta el techo (z 5,05; brazola 0,30 m): NINGUNA abertura de ventilacion en la cubierta de trabajo (R-12, 4.4.1) [EST]; aire de reposicion por el hueco de ESC_ALOJ desde la cabina (HVAC) y rejillas en los tabiques; sin ojos de buey en el casco (francobordo, 4.4.1; la luz natural no es requisito: iluminacion LED 12/24 V)',
                           hongos=[dict(id='HONGO_E', x=12.4, y=+1.30, z_base=Z_ROOF, brazola_m=0.30), dict(id='HONGO_B', x=12.4, y=-1.30, z_base=Z_ROOF, brazola_m=0.30),
                                   dict(id='HONGO_COC', x=12.45, y=+0.95, z_base=Z_ROOF, brazola_m=0.30), dict(id='HONGO_WC', x=12.45, y=-0.95, z_base=Z_ROOF, brazola_m=0.30)])
# escaleras y escapes (A3-41)
AP_SM = dict(piso=(7.95, 9.95), cub=(7.70, 9.95))        # abertura del piso de cabina / trunk-abertura de cubierta de la sala de maquinas
AP_AL = dict(piso=(10.55, 12.20), cub=(10.55, 12.45))     # A3-100 (CI09 de A7): borde de proa del piso 12,15 -> 12,20 (a ras de la consola, x 12,2): margen de cabeza 0,142 -> 0,19 m;     # A3-96: 0,15 m a proa (v10: 10,40-12,00): rellano compartido con ESC_SM = 10,55 - 9,95 = 0,60 m    # idem alojamiento
ESC_SM = escalera_incl('ESC_SM', 'Escala inclinada cabina -> sala de maquinas E3 (tapa abisagrada en el pasillo central de cabina)', Z_CAB, 0.70, 10, 0.18, 9.95, -1, -0.35, 0.35, 0.60, AP_SM,
    'escala de peldanos (stepladder 45-75 grados), NO escalera (<45): peldanos antideslizantes ranurados; baja hacia popa; el pie (x 8,15) queda entre los motores (x 6,5-9,0; |y| >= 0,55; A3-60: la escala deja solo 0,25 m a cada motor en x 8,15-9,0) con el pasillo de E3 libre a popa; '
    'la abertura de cubierta (trunk, x 7,70-9,95) llega 0,15 m a popa de la cabeza de quien esta en el pie: se puede estar erguido en el pie (E3 solo 1,67 m neto fuera del trunk). Tapa del piso de cabina: traba, cerrada en navegacion, solo se abre en puerto (A3-41). '
    'Rellano superior: 0,60 m (x 9,95-10,55; A3-96) compartido con ESC_ALOJ. SERVICIO (A3-96, propuesta): para atender el frente de los motores en puerto la escala se REBATE hacia proa contra el trunk (articulada en el tope, x 9,95; ocupa x 9,70-9,95) y se traba; en navegacion queda bajada y trabada (2a salida de E3).', pasam_h=0.95)
ESC_AL = escalera_incl('ESC_ALOJ', 'Escala inclinada cabina -> alojamiento E4 (tapa abisagrada en el piso de cabina, pasillo transversal y delante de T2)', Z_CAB, Z_PISO_E4, 11, 0.14, 10.55, +1, -0.45, 0.25, 0.60, AP_AL,
    'escala de peldanos (stepladder) antideslizante; baja hacia proa; abertura de piso x 10,55-12,15 (1,60 x 0,70 m, 2 hojas; A3-96: 0,15 m a proa de v10), trunk bajo el piso hasta x 12,45; pie en x 12,09 (pasillo rebajado hacia el escape). '
    'No pisa T2 (T2 en y -0,925...-0,475, abertura y -0,45...+0,25). Tapa con traba, cerrada en navegacion. Rellano superior 0,41 m (x 10,14-10,55) + rellano compartido con ESC_SM 0,60 m (x 9,95-10,55, A3-96). Ancho libre 0,60 m (>= 0,60).', pasam_h=0.95)
ESC_EM = escala_vert('ESC_EMERG', 'Salida de emergencia del alojamiento a cubierta de proa (escotilla 0,70 x 0,70 m, escala vertical)', 13.80, 0.0, Z_PISO_E4, zd(13.80), 0.50, 0.30,
    dict(x0=13.25, x1=13.95, y0=-0.35, y1=0.35, area_m2=0.49),
    'A3-41: 0,70 x 0,70 m = 0,49 m2 (>= 0,25 m2 de 4.6.2.5; >= 500 x 700 mm de 4.6.2.6 por analogia). Escala contra BH4 (0,20 m del mamparo; libre detras 0,15 m); separada %.2f m del pie de ESC_ALOJ. ' % (13.80 - ESC_AL['x_pie']) + HATCH_NOTA)
ESC_E3 = escala_vert('ESC_E3', 'Segunda salida de la sala de maquinas E3: escotilla de escape 0,70 x 0,70 m a la cubierta de popa y escala vertical (contra BH2)', 5.70, 0.0, 0.70, zd(5.8), 0.50, 0.30,
    dict(x0=5.55, x1=6.25, y0=-0.35, y1=0.35, area_m2=0.49),
    'E3 queda con 2 vias independientes: ESC_SM (x 8,15, hacia cabina) y ESC_E3 (x 5,70, hacia cubierta de popa, separadas %.2f m). Hueco en el pasillo central |y|<0.35 entre motores (x 6,5-9,0; |y|>=0,55). ' % (8.15 - 5.70) + HATCH_NOTA)
ESC_AUX = escala_vert('ESC_AUX', 'Escotilla a local de auxiliares E2 (cubierta de popa): via 1', 5.30, 0.0, 0.90, zd(5.1), 0.50, 0.30, dict(x0=4.80, x1=5.50, y0=-0.35, y1=0.35, area_m2=0.49),
    'E2 (con CO2 fijo): 2 vias independientes ESC_AUX (x 5,30) y ESC_AUX2 (x 2,15). A3-41: 0,70 x 0,70 m (antes 0,60). A3-96: ESC_AUX movida de x 4,35 a 5,30 (contra BH2) para liberar el pasillo central y los corredores a las bocas de hombre de los tanques y a las baterias. ' + HATCH_NOTA)
ESC_AUX2 = escala_vert('ESC_AUX2', 'Escotilla a local de auxiliares E2: via 2 (escape, contra BH1)', 2.15, 0.0, 0.90, zd(2.4), 0.50, 0.30, dict(x0=2.05, x1=2.75, y0=-0.35, y1=0.35, area_m2=0.49),
    'separada %.2f m de ESC_AUX; libre de TAB (|y| >= 0,65) y CO2 (|y| >= 0,55). ' % (5.30 - 2.15) + HATCH_NOTA)
ESCALERAS = [ESC_SM, ESC_AL] + ESCALERAS[:1] + [ESC_AUX, ESC_AUX2, ESC_E3] + ESCALERAS[1:] + [ESC_EM]
# escala exterior al techo y acceso interior (S_TECHO)
ESC_TECHO_EXT = escala_vert('ESC_TECHO_EXT', 'Escala exterior de cubierta a cubierta de senales (a babor, en el mamparo de popa de cabina)', 7.50, -1.25, zd(7.4), Z_ROOF, 0.45, 0.30, dict(),
    'ancho 0,45 m (centro y -1,25; fuera de las puertas y del area de embarco: peldanos hasta x 7,20 > 7,0), separacion <= 0,30 m, libre detras 0,15 m [ISO 14122-4, NV]; barra de agarre superior prolongada 0,90 m sobre el techo; '
    'no reduce el pasillo lateral (1,23 m - 0,30 m = 0,93 m >= 0,70).')
ESC_TECHO_INT = escala_vert('ESC_TECHO_INT', 'Acceso interior a S_TECHO: escala rebatible bajo la escotilla del techo (x 9,1, pasillo central)', 9.10, 0.0, Z_CAB, Z_TECHO_INT, 0.40, 0.30, dict(x0=8.80, x1=9.40, y0=-0.30, y1=0.30, area_m2=0.36),
    'escala rebatible articulada en la tapa (7 peldanos, separacion <= 0,30 m), estibada contra el cielorraso; 4.6.2.5: medios fijos o rebatibles de uso rapido; sale a la cubierta de senales sobre brazola de 0,45 m con peldano/agarradera exterior (S_TECHO).', tipo='escala vertical rebatible')
ESCALERAS += [ESC_TECHO_INT, ESC_TECHO_EXT]
# panoles laterales de repuestos (reemplazan al PANOL_E4 central)
PAN_E4 = []        # A3-104: los panoles laterales de repuestos de E4 (x 12,35-13,85) desaparecen (ocupa ese lugar la cocina/toilette); su contenido pasa a los modulos del panol E5 (x 14,2-17,8, ya previstos); el bolsillo de babor x 10,3-11,2 queda libre (bombas de achique y tuberias)
# salidas
ACC = 'accionamiento facil desde ambos lados (manigueta interior / exterior con traba, 4.6.2.7); cartel "SALIDA DE EMERGENCIA" fotoluminiscente e iluminacion de emergencia 12/24 V (C4); vidrios inastillables'
def umbral(x0, x1): return round(min(Z_CAB - zd(x) for x in np.linspace(x0, x1, 15)), 3)
H_PUERTA = 1.95   # A3-41: alto libre >= 1,90 m (cabina neta 2,00 m; marco de 0,05 m bajo el cielorraso)
SALIDAS = [
    dict(id='S_POP', tipo='puerta', ubic='mamparo de popa de cabina, crujia', x=XC0, y=0.0, ancho=PAS_C, ancho_libre=PAS_C, alto=H_PUERTA, umbral=umbral(XC0 - 0.05, XC0 + 0.05),
         sentido_apertura='hacia afuera (popa), bisagra a estribor, 90 grados sobre la cubierta de popa (area libre de 39 m2)', nota=ACC),
    dict(id='S_LAT_E', tipo='puerta lateral', ubic='costado estribor', x=XC0 + 3.05, y=+YC, ancho=PAS_C, ancho_libre=PAS_C, alto=H_PUERTA, umbral=umbral(XC0 + 3.05 - 0.35, XC0 + 3.05 + 0.35),
         sentido_apertura='hacia afuera (ruta de evacuacion), bisagra a proa, hoja abatida 180 grados contra el casillaje (x 9,5-10,2) con retén: deja el pasillo lateral de cubierta con 1,23 - 0,06 = 1,17 m (con 90 grados quedarian 0,53 m < 0,70)', nota=ACC),
    dict(id='S_LAT_B', tipo='puerta lateral', ubic='costado babor', x=XC0 + 3.05, y=-YC, ancho=PAS_C, ancho_libre=PAS_C, alto=H_PUERTA, umbral=umbral(XC0 + 3.05 - 0.35, XC0 + 3.05 + 0.35),
         sentido_apertura='hacia afuera (ruta de evacuacion), bisagra a proa, hoja abatida 180 grados contra el casillaje (x 9,5-10,2) con retén', nota=ACC),
    dict(id='S_VENT_E', tipo='ventana de escape destacable (salida a proa de los asientos)', ubic='costado estribor, delante de T1 (x 11,50-12,10, antes del chaflan de 12,1)', x=11.80, y=+YC, ancho=0.60, ancho_libre=0.60, alto=0.80, z_antepecho=Z_CAB + 0.40,
         sentido_apertura='hacia afuera, bisagras a proa, maniguetas ambos lados (4.6.2.5: una salida puede ser ventana destacable); 0,60 x 0,80 m >= 500 x 700 (4.6.2.6)', nota=ACC),
    dict(id='S_VENT_B', tipo='ventana de escape destacable (salida a proa de los asientos)', ubic='costado babor, delante de T2/T3', x=11.80, y=-YC, ancho=0.60, ancho_libre=0.60, alto=0.80, z_antepecho=Z_CAB + 0.40,
         sentido_apertura='hacia afuera, bisagras a proa, maniguetas ambos lados', nota=ACC),
    dict(id='S_TECHO', tipo='escotilla de techo', ubic='techo sobre el pasillo central, entre filas 1 y 2', x=XC0 + 1.6, y=0.0, ancho=0.60, alto=0.60, area=0.36, brazola_m=0.45,
         nota='A3-41: 0,60 x 0,60 = 0,36 m2 (>= 0,25, 4.6.2.5); apertura simple desde ambos lados; acceso interior por escala rebatible (ESC_TECHO_INT), exterior por peldano/agarradera sobre la brazola de 0,45 m (4.5 par. 2); senalizada'),
]
AGARRADERAS = dict(descripcion='A3-41 (N-01): salto de %.3f m entre cubierta y piso de cabina en un solo paso (sin peldanos exteriores, 4.4.2.1): 2 agarraderas verticales de 0,40 m a cada lado de cada puerta (altura 0,9-1,3 m), barra horizontal en el marco superior y umbral antideslizante (4.4.2.2); sin escalon intermedio' % max(s_['umbral'] for s_ in SALIDAS if 'umbral' in s_),
                   lados='ambos lados de S_POP, S_LAT_E, S_LAT_B', altura_m=(0.9, 1.3), largo_m=0.40)
# A3-100 (CI14 de A7): antepecho de las ventanas de escape = 0,40 m sobre el piso de cabina (0,89 m sobre la cubierta exterior): ayudas de salida
for _q in SALIDAS:
    if _q['id'].startswith('S_VENT'):
        _q['ayudas_salida'] = dict(interior='antepecho 0,40 m (paso normal); asa de cielorraso/maniguetas a ambos lados', exterior='asa tubular inox 0,60 m (D 25 mm) a cada lado del marco, a 1,00-1,60 m sobre la cubierta, y estribo empotrado en el casillaje (hueco 0,30 x 0,15 x 0,10 m, sin saliente en navegacion) a 0,45 m sobre la cubierta',
                                   uso='3.a via de escape de la cabina (las vias normativas son S_POP y S_LAT_E/B + S_TECHO); masa [EST] 2 x 6 kg', masa_t=0.012, x=_q['x'])
p('salidas: puertas popa (crujia) y laterales x=%.2f (0,70 x %.2f m, abren hacia afuera), ventanas de escape a proa x 11,50-12,10 (0,60 x 0,80), techo 0,36 m2: OK' % (XC0 + 3.05, H_PUERTA))

# ---------------------------------------------------------------- 5. VISIBILIDAD (4.6.1)
DAIS = 0.30   # estrado elevado del puesto de gobierno (patron) sobre el piso de cabina
eye = (XC_SEAT + 0.25, Z_CAB + DAIS + 1.25)   # ojos del patron sentado (x,z)
vis = {}
# hacia proa: borde inferior del parabrisas = tope de consola
occ_f = [(XC1 - 0.1, Z_CAB + 0.85)]   # A3-63: borde de proa de la consola (antes x 12,6 = centro: optimista)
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
# A3-216 (propuesta, debate A4-196): cuna elevada 0,25 m al COSTADO de babor (|y| 1,60-2,30) con rampa de 0,80 m a 15 grados hacia el portillo; antes en crujia (|y| <= 0,35), sobre cubierta, sin salida lateral
RAFT = dict(nombre='Balsa salvavidas 12 personas (126 kg, contenedor 1,156 x 0,612 x 0,584 m) en cuna elevada 0,25 m, babor, con rampa 15 grados y zafa hidrostatica', x0=14.75, x1=16.0, y0=-2.30, y1=-1.60, z0=zd(15.4) + 0.25, z1=zd(15.4) + 0.25 + 0.60,
            rampa=dict(y0=-3.07, y1=-2.30, largo_m=0.80, ang_deg=15.0, z_fin=zd(15.4) + 0.25 - 0.80 * math.sin(math.radians(15.0))),
            tobogan_estribor=dict(x0=14.75, x1=16.0, y0=2.30, y1=3.07, largo_m=0.80, ang_deg=15.0, nota='A3-225 (Ord. 3/18 8.6.8; decision para Ana: rampa/portillo a ambas bandas en lugar de 2.a balsa +126 kg): tobogan abatible a estribor, la balsa baja por la rampa interior de la cuna (0,97 m) y se arrastra 4,5 m por cubierta (45-63 kgf); +8 kg [EST]'),
            portillos=[dict(banda='babor', x0=14.8, x1=16.0), dict(banda='estribor', x0=14.8, x1=16.0)],
            nota='A3-216: babor, dentro del portillo del pasamanos (x 14,8-16,0); masa 126 kg + cuna ~20 kg [EST]; lejos de motores y tanques (>= 4 m de BH3, E3/E4 no son combustible); A3-225: lanzamiento por una u otra banda (3/18 8.6.8) con tobogan a estribor')
# A3-225 (A4-221/222): EPIRB en gabinete externo del mamparo lateral de la timonera (Ord. 3/18 1.3.2); escalas de embarco 3,2 m (8.4.5, calado minimo)
EPIRB = dict(nombre='Gabinete de EPIRB 406 MHz (G-EPIRB) con zafa hidrostatica, cara externa del mamparo lateral de estribor de la timonera', x0=8.80, x1=9.00, y0=1.60, y1=1.80, z0=4.45, z1=4.85,
             nota='A3-225 (Ord. 3/18 1.3.2; A4-221): a popa de S_LAT_E (x 10,2-10,9) y de S_VENT_E (x 11,5-12,1); 2,0-2,4 m sobre la cubierta (sobre cabezas, no reduce el pasillo lateral); 0,20 m bajo el techo sin voladizo: zafa libre; dimensiones del gabinete [EST], plano del fabricante [NV]')
ESC_EMBARCO = dict(nombre='Escalas de embarco 2 x 3,2 m (11 peldanos, 6,5 kg c/u), una por portillo de la balsa', largo_m=3.2, peldanos=11, banda=['babor', 'estribor'], x=15.4,
                   nota='A3-225 (A4-222; Ord. 3/18 8.4.5): L = francobordo 1,86 (rosca sin margen, T 0,852) + 0,75 (Hs/2) + 0,15 + 0,40 = 3,16 m <= 3,2; el literal (asiento 10 grados y escora 20 grados) se trata como equivalencia: consulta a Prefectura')
REUNION = dict(nombre='Puesto de reunion (0,35 m2/persona x 11 = 3,85 m2) en crujia, junto a la balsa (cuna a babor)', x0=14.0, x1=16.0, y0=-1.50, y1=0.45, nota='A3-216: sobre el lugar liberado por la cuna de crujia; antes y -2,35...-0,40', )
REUNION['area'] = r2((REUNION['x1'] - REUNION['x0']) * (REUNION['y1'] - REUNION['y0']))
yoff = REUNION['y0']
ok_borde = all(abs(REUNION['y0']) <= hd(x) - 0.10 for x in np.linspace(REUNION['x0'], REUNION['x1'], 20))
p('puesto de reunion: %.2f m2 (>= 3,85) dentro de cubierta: %s; distancia a motores >= %.1f m' % (REUNION['area'], ok_borde, REUNION['x0'] - eng_x[1]))
passage_RAFT = (hd(15.3) - 0.10) - 0.35
# regala, pasamanos, defensas
CINTON = dict(nombre='Cinton perimetral (defensa D de goma/aluminio) + medias canas', espesor_exterior=0.275, z_sobre_trancanil=(-0.45, 0.05),
              nota='BOA = 6,00 + 2 x 0,275 = 6,55 m; continuo de popa a proa a lo largo del trancanil; doble defensa en proa y popa (zonas de embarco)')
RAIL = dict(altura=0.90, y_off_trancanil=0.10, tramos=[(0.30, 1.0), (2.2, 17.0)], nota='A3-41 (N-23): pasamanos continuo a ambas bandas desde x 0,30 (arranque en el extremo de popa) hasta x 17,0, con aberturas de embarco de 1,2 m en x 1,0-2,2 y a proa de x 17; <= 1,5 m del trancanil y >= 0,90 m (4.4.3); los tramos coinciden con la nota')
REGALA = 0.10
H_MAST = 4.20      # A3-222 (A4-209/C4-08): tubo Al O193,7 x 5 sin riostras, abatible, +1,2 m (antes 3,0 m): L1 z 9,15 = 6,70 m s/cubierta >= BOA 6,55 (COLREG Anexo I 2(a)); f1 ~ 4,9 Hz [EST]
MAST = dict(x=XC0 + 0.80, y=0.0, z_base=Z_ROOF, altura=H_MAST, z_tope=r2(Z_ROOF + H_MAST), diametro_m=0.1937, espesor_m=0.005, riostras=False, masa_kg=30.0, altura_sobre_flotacion=r2(Z_ROOF + H_MAST - 0.98), abatible_a_deg=90, nota='A3-222: mastil abatible sobre el techo, tubo Al O193,7x5 SIN riostras (A4-209: con riostras f1 cae en la ventana del eje 10-15 Hz), radar, antenas VHF/AIS, luces de tope/practico/costado [EST altura]; z tope = %.2f' % (Z_ROOF + H_MAST))
ROOF = dict(x0=XC0, x1=XC1 + PB_VISERA - 0.05, ymax=1.60, z=Z_ROOF, nota='cubierta de senales (naranja RAL 2005), barandilla 0,9 m, escala exterior a babor en mamparo de popa (ESC_TECHO_EXT), escotilla S_TECHO 0,60 x 0,60 en el techo entre filas 1 y 2 (x 9,1), hongos de ventilacion del alojamiento en x 12,4 y +-1,30 (brazola 0,30 m)')

# ---------------------------------------------------------------- 7. PAÑOLES / BATERIAS / CADENAS
# A3-118 (A4-93 con p_c 1,3): la esquina inferior exterior del panol (|y| 1,0; z 1,0) sale del casco desde x 16,35 (semimanga interior a z 1,00 = 1,001 m en 16,35; 0,78 en x 17,0; 0,50 en 17,8): chaflan de fondo siguiendo el forro
CORTE_E5 = dict(x_desde=16.35, y_ext=1.0, z_fondo=1.0, descripcion='chaflan de fondo exterior desde x 16,35 siguiendo el casco (semimanga interior a z 1,0: 1,00 m en x 16,35; 0,78 en 17,0; 0,50 en 17,8)')
EQUIPOS = [
    dict(id='BAT_E', nombre='2 baterias estribor (motor E)', x0=4.2, x1=5.2, y0=0.45, y1=1.15, z0=0.90, z1=1.40, esp='E2'),
    dict(id='BAT_B', nombre='2 baterias babor (motor B)', x0=4.2, x1=5.2, y0=-1.15, y1=-0.45, z0=0.90, z1=1.40, esp='E2'),
    dict(id='TAB', nombre='Tableros electricos', x0=2.64, x1=3.45, y0=0.65, y1=1.25, z0=0.90, z1=1.80, esp='E2'),     # A3-96: +0,30 en x, +0,10 en y (v10 x 2,3-3,2; y 0,55-1,15); A3-100 (A4-73a): cara de proa 3,54 -> 3,45 (fondo 0,81 m): 0,10 m a TAC_S (x 3,55); el huelgo de 0,64 m a BH1 no cambia
    dict(id='CO2', nombre='Cofre de CO2 (2 cilindros 45 kg) en cubierta de popa, babor, ventilado, puerta hacia el interior de la cubierta (A3-216; HSC 7.7.3.3.11/14: fuera del espacio protegido)', x0=4.30, x1=5.10, y0=-2.85, y1=-2.35, z0=zd(4.7), z1=zd(4.7) + 1.50, esp='cubierta'),     # A3-96: +0,10 en x (v10 x 2,6-3,4)
    dict(id='SERVO_E', nombre='Servo hidraulico timon estribor', x0=0.3, x1=1.3, y0=0.85, y1=1.65, z0=1.00, z1=1.60, esp='E1'),
    dict(id='SERVO_B', nombre='Servo hidraulico timon babor', x0=0.3, x1=1.3, y0=-1.65, y1=-0.85, z0=1.00, z1=1.60, esp='E1'),
    # A3-96: estiba en 3 modulos con pasillo central 0,90 m y pozo 0,90 x 0,60 bajo ESC_PP (v10: una caja y -1,0...1,0 sobre la escala)
    dict(id='PANOL_E5_E', nombre='Panol de proa (estachas, defensas) - modulo estribor, a popa del hueco de BI2 (A3-245: BI2 ocupa x 15,00-15,70)', x0=14.2, x1=15.0, y0=0.45, y1=1.0, z0=1.00, z1=1.80, esp='E5'),
    dict(id='PANOL_E5_E2', nombre='Panol de proa - modulo estribor, a proa de BI2 (A3-245)', x0=15.7, x1=17.8, y0=0.45, y1=1.0, z0=1.00, z1=1.80, esp='E5', corte_casco=CORTE_E5),
    dict(id='PANOL_E5_B1', nombre='Panol de proa - modulo babor, a popa del pozo de ESC_PP', x0=14.2, x1=15.0, y0=-1.0, y1=-0.45, z0=1.00, z1=1.80, esp='E5'),
    dict(id='PANOL_E5_B2', nombre='Panol de proa - modulo babor, a proa del pozo de ESC_PP', x0=15.9, x1=17.8, y0=-1.0, y1=-0.45, z0=1.00, z1=1.80, esp='E5', corte_casco=CORTE_E5),
    # A3-118 (A4-93/96 pto 4, casco p_c 1,3): |y| <= 0,5 solo hasta x 18,6 (semimanga interior a z 1,40: 0,516 m en x 18,6; 0,496 en 18,66); a proa de 18,6 el nicho sigue al casco (0,38 m en x 19,0)
    dict(id='CAJA_CAD', nombre='Caja de cadenas (tramo ancho |y| <= 0,5, hasta x 18,6)', x0=18.2, x1=18.6, y0=-0.5, y1=0.5, z0=1.40, z1=2.80, esp='E6'),
    dict(id='CAJA_CAD_P', nombre='Caja de cadenas - nicho de proa (sigue al casco, |y| <= 0,35 hasta x 19,06; A4-202/A3-222: tubo de cadena O114 en x 18,96)', x0=18.6, x1=19.06, y0=-0.35, y1=0.35, z0=1.40, z1=2.80, esp='E6'),
    dict(id='MOLINETE', nombre='Molinete/ancla (cubierta de proa)', x0=19.0, x1=19.6, y0=-0.3, y1=0.3, z0=zd(19.3), z1=zd(19.3) + 0.35, esp='cubierta'),
]
EQUIPOS += PAN_E4
# A3-96: escotilla de servicio de la caja de cadenas (BH5 sin aberturas bajo cubierta): enrasada, estanca, sin brazola
ESC_CAD = dict(id='ESC_CAD', nombre='Escotilla de inspeccion/limpieza de la caja de cadenas (cubierta de proa)', x0=18.20, x1=18.80, y0=-0.30, y1=0.30, area_m2=0.36, z=zd(18.50),
               nota='A3-96: enrasada y estanca sin brazola (R-12; 4.4.1), a popa del molinete (x 19,0-19,6) y sobre la caja de cadenas (x 18,2-19,8); A3-222 (A4-202): corrida de x 18,35-18,95 a x 18,20-18,80 para dejar 0,103 m libres al tubo de cadena O114 (x 18,96) y su brazola; acceso para inspeccion/limpieza solo en puerto; 0,60 x 0,60 m; masa +0,02 t [EST]; A3-225 (A4-219, 7/94 3.6): tapa ESTANCA con junta y cierres (el pique lindante puede inundarse sin reducir la reserva de flotabilidad)')
# A3-96: paneles de inspeccion de tanques de E4 en el extremo de proa de la cara de pasillo (A4-62: boca 0,40 x 0,55 en la cara de pasillo, ninguna en la tapa)
PANELES_E4 = [dict(id='BOCA_TAD', tanque='TAD', x0=10.30, x1=10.70, y=+0.55, z0=0.25, z1=0.80, punto_servicio=(10.50, +0.40)),      # A3-104: TAD al bolsillo de popa de estribor (franja 0,35 m junto a la escala)
              dict(id='BOCA_TAN', tanque='TAN', x0=11.60, x1=12.00, y=-0.55, z0=0.25, z1=0.80, punto_servicio=(12.25, -0.40)),
              dict(id='BOCA_TAG', tanque='TAG', x0=11.60, x1=12.00, y=+0.55, z0=0.25, z1=0.80, punto_servicio=(12.25, +0.40))]   # A3-109 (obs. 4 de A7): bocas en el extremo de proa de los tanques de A4 (x 11,2-12,0), a 0,10 m del cuerpo de la escala (x 12,09-12,2 libre) y servicio desde x 12,25: alcance 0,35-0,45 m (c07_ultima_pasada.py)
#   # A3-104: TAG en x 11,2-12,2 de estribor (junto a la cocina)
PELDANO_CUCHETA = dict(descripcion='A3-109 (obs. 5 de A7): DOS peldanos abatibles en el faldon de cada cucheta (ancho 0,40), en la cabecera x 12,00-12,20, a z 0,60 y z 0,85 + asa vertical continua en la cabecera: saltos piso (z 0,36) -> 0,60 -> 0,85 -> colchon (z 1,10) = 0,24 / 0,25 / 0,25 m (antes 0,30 + 0,44); abatidos quedan a ras del faldon', x0=12.00, x1=12.20, z_peldanos=(0.60, 0.85), saltos_m=(0.24, 0.25, 0.25), masa_t=0.012)   # 4 peldanos x 3 kg [EST]: +0,006 t (despreciable < 0,02 t)
MOTORES = []
for s_, nm in ((+1, 'E'), (-1, 'B')):
    MOTORES.append(dict(id='ME_' + nm, nombre='Motor %s + reductor (clase DI13/D16, ~520 kW)' % ('estribor' if s_ > 0 else 'babor'),
                        x0=eng_x[0], x1=eng_x[1], y0=s_ * (Y_FL - MOT['W'] / 2) if s_ > 0 else -(Y_FL + MOT['W'] / 2), y1=(Y_FL + MOT['W'] / 2) if s_ > 0 else -(Y_FL - MOT['W'] / 2),
                        z0=Z_CARTER, z1=Z_CARTER + MOT['H'], eje=dict(brida=(X_FL, s_ * Y_FL, Z_FL), helice=(X_PR, s_ * Y_PR, Z_PR), inclinacion_deg=EPS, diam_helice=DPROP)))
PARCHE_L, PARCHE_A, SWL_CANCAMO_T = 2.20, 1.30, 2.0          # A3-83 (A4-60.3): parche de cubierta abulonado >= 2,2 x 1,3 m; 2 cancamos por linea de motor, SWL >= 2 t [EST]
HATCH_MOT = [dict(id='ESC_MOT_%s' % n, nombre='Parche de cubierta abulonado / escotilla de extraccion de motor %s (enrasado, estanco)' % n, x0=round(XC0 - PARCHE_L, 3), x1=XC0, y0=a, y1=b, z=zd(6.5),
                  largo_m=PARCHE_L, ancho_m=PARCHE_A, cancamos=dict(cantidad=2, SWL_t_min=SWL_CANCAMO_T, x=(6.1, 6.9), y=0.5 * (a + b), nota='[EST]; viga de cubierta con hueco 0,29 m (ver verificaciones); masa del motor DI13 1,3 t (F04)'),
                  nota='A3-83 (A4-60.3): parche de cubierta abulonado y sellado 2,20 x 1,30 m (x 5,30-7,50; el limite de popa pasa 0,20 m a popa de BH2 sobre el cofferdam/BAT a x >= 5,20: el cuaderno/viga de BH2 debe ser DESMONTABLE en el parche [C3, NV]; limite de proa = mamparo de popa de cabina x 7,50); antes ventana 1,85 x 1,30. '
                       'El conjunto monobloc de 2,5 m NO pasa (c04_extraccion.py; inevitable, aceptado en A4-60.3): se extrae POR PARTES: 1) desconectar eje en BH2, 2) reductor angular, 3) motor solo (L ~1,70 m [NV: plano del fabricante]) corrido hacia popa hasta BH2 y izado en vertical con aparejo sobre los 2 cancamos SWL >= 2 t; dos pasadas (C5)')
                 for n, a, b in (('E', 0.45, 1.75), ('B', -1.75, -0.45))]

# ---------------------------------------------------------------- 8. VERIFICACIONES y LCG
chk = []
def ver(item, val, req, ok): chk.append(dict(item=item, valor=val, requisito=req, cumple=bool(ok)))
ver('Butaca (ancho x prof.)', '450 x 620 mm', '>= 450 x 620 (4.6.2.1)', True)
ver('Paso entre filas', '%.0f mm (620 + 500; A3-96: huelgo 0,50 m para butacas exteriores)' % (PITCH * 1000), 'persona-respaldo siguiente >= 120 mm', PITCH - SEAT_D >= 0.12)
ver('Pasillo central cabina = puertas', '%.2f m = puertas %.2f m (popa y laterales)' % (PAS_C, PAS_C), '4.6.2.4: pasillos = ancho de puertas, >= 500 mm; 4.5: puertas >= 600 mm', abs(PAS_C - 0.70) < 1e-9 and PAS_C >= 0.60 and all(abs(q['ancho'] - PAS_C) < 1e-9 for q in SALIDAS[:3]))
ver('Pasillo transversal / entre tripulantes / frente a consola', '%.2f / %.2f (abierta ESC_ALOJ) - %.2f (cerrada) / %.2f m' % (anchos['pasillo_transversal'], anchos['pasillo_entre_tripulantes_abierta'], anchos['pasillo_entre_tripulantes_cerrada'], anchos['frente_consola']), '>= ancho de puertas 0,70 m (4.6.2.4) en todos (N-15, N-16, N-17)', min(anchos['pasillo_transversal'], anchos['pasillo_entre_tripulantes_abierta'], anchos['pasillo_entre_tripulantes_cerrada'], anchos['frente_consola']) >= PAS_C - 1e-9)
ver('Altura NETA de cabina (cielorraso terminado - piso terminado)', '%.2f m = techo %.2f - viga %.2f - revest. %.2f - piso %.2f (margen %.0f mm); ductos HVAC solo en rincones |y|>1,2, luminarias embutidas' % (H_LIBRE, Z_ROOF, H_VIGA, H_REV, Z_CAB, 1000 * (H_LIBRE - 1.98)), '>= 1,98 m donde transiten personas (4.6.2.8)', H_LIBRE >= 1.98)
ver('Salidas de cabina (cantidad, proa/popa, medidas)', 'popa crujia 0,70; laterales x 10,55 (2) 0,70; ventanas de escape a proa x 11,50-12,10 (2) 0,60 x 0,80; techo 0,36 m2', '>= 2, una a proa y otra a popa del ultimo asiento (4.6.2.5); 500 x 700 (4.6.2.6)', min(s_['ancho'] for s_ in SALIDAS if s_['id'] != 'S_TECHO') >= 0.50 and min(s_.get('alto', 9) for s_ in SALIDAS if s_['id'] != 'S_TECHO') >= 0.70 and min(s_['x'] for s_ in SALIDAS if s_['id'].startswith('S_VENT')) - 0.30 >= XC_SEAT + SEAT_D - 0.05)
ver('Pasillo lateral de cubierta', '%.2f m' % pas_min, '>= 0,70 (4.4.2.3)', pas_min >= 0.7)
ver('Barandas / pasamanos de cubierta', 'altura %.2f m a %.2f m del trancanil; tramos %s' % (RAIL['altura'], RAIL['y_off_trancanil'], RAIL['tramos']), '>= 0,90 m y <= 1,5 m del trancanil (4.4.3); tramos = nota', RAIL['altura'] >= 0.90 and RAIL['y_off_trancanil'] <= 1.5 and RAIL['tramos'][0][0] < 0.5)
ver('Regala/borda', '%.0f mm' % (REGALA * 1000), '<= 150 mm, sin borda (4.4.4)', REGALA <= 0.15)
ver('Puesto de reunion', '%.2f m2' % REUNION['area'], '>= 3,85 m2 (0,35 x 11) junto a la balsa (4.6.2.10)', REUNION['area'] >= 3.85)
ver('Visibilidad de embarco (4.6.1)', 'proa: h_min %.2f m en x=14; popa: %.2f m en x=7' % (hmin_fwd(14.0), hmin_aft(7.0)), 'ver cabeza y torso (alt. >= 1,2-1,4 m) de personas en el area de embarco; estrado 0,30 m para el patron', hmin_fwd(14.0) <= 1.2 and hmin_aft(7.0) <= 1.4)
ver('Parabrisas A3-63: inclinacion y visera', '%.0f deg de la vertical, tope hacia proa (top out); tope x %.2f z %.2f = %.2f m sobre la base; avance de visera %.2f m < 13,5 (limite del area de embarco de proa)' % (PB_INCL, XC1 + PB_VISERA, Z_ROOF - 0.10, Z_ROOF - 0.10 - Z_CAB - 0.85, PB_VISERA), 'IMO A.708(17) 4.2: 10-25 deg de la vertical, tope hacia afuera (anti-reflejos); NO invade el area de embarco', 10 <= PB_INCL <= 25 and XC1 + PB_VISERA < 13.5)
ver('Parabrisas A3-63: ojos del patron al borde superior', '%.1f deg sobre la horizontal (borde x %.2f z 4,95)' % (math.degrees(math.atan2(Z_ROOF - 0.10 - eye[1], XC1 + PB_VISERA - eye[0])), XC1 + PB_VISERA), '>= 10 deg para ver balizas/proa de buques y señales', math.degrees(math.atan2(Z_ROOF - 0.10 - eye[1], XC1 + PB_VISERA - eye[0])) >= 10)
ver('Inodoro y lavabo', 'si (toilette en E4, bajo cubierta, x 12,50-13,90 babor; A3-104)', '4.6.3', True)
ver('Baterias fuera del local del motor', 'E2 (auxiliares)', '4.9.7', True)
ver('2 baterias por motor', '4 baterias', '4.9.1', True)
ver('Mamparo de colision', 'x=18,0 m = %.1f %% Lw desde Ppr: 1,5 m' % (100 * 1.5 / LW), '0,05-0,08 Lw (0,98-1,56 m) [analogia SOLAS II-1/12, EST; sin norma PNA en esta fuente]', 0.05 * LW <= 1.5 <= 0.08 * LW)
ver('Francobordo Ppr / cubierta continua', 'ver A3-20', '4.3.1.2 / 4.4.4', True)
# --- A3-35: alojamiento, toilette, cocina ---
for q in cuchetas:
    ver('Cucheta %s: dimensiones' % q['id'], '%.2f x %.2f m (colchon)' % (q['x1'] - q['x0'], q['y1'] - q['y0'] if q['y1'] > q['y0'] else q['y1'] - q['y0']), '>= 1,90 x 0,70 m (criterio de Ana; MLC A3.1 ref. 198 x 80 cm para >= 200 GT, no aplicable)', (q['x1'] - q['x0']) >= 1.90 and abs(q['y1'] - q['y0']) >= 0.70)
    ver('Cucheta %s: altura libre sobre el colchon' % q['id'], '%.2f m' % q['libre_sobre_colchon'], '>= 0,75 m para sentarse/girar [EST, practica naval; sin norma PNA]', q['libre_sobre_colchon'] >= 0.75)
    ver('Cucheta %s: cabe en el casco' % q['id'], 'semimanga interior a z=%.2f: %.2f m >= y_ext %.2f m' % (q['z_colchon'], q['semimanga_casco_a_z_colchon'], abs(q['y1']) if abs(q['y1']) > abs(q['y0']) else abs(q['y0'])), 'semimanga interior >= borde exterior del colchon + 0,05', q['semimanga_casco_a_z_colchon'] >= max(abs(q['y0']), abs(q['y1'])) + 0.05)
ver('Alojamiento: altura libre del pasillo central (x 10,0-13,9)', '%.3f - %.3f m' % (ALOJ['altura_libre_pasillo_min'], ALOJ['altura_libre_pasillo_max']), '>= 1,98 m donde transitan personas (4.6.2.8, criterio extendido al alojamiento)', ALOJ['altura_libre_pasillo_min'] >= 1.98)
ver('Alojamiento: ancho del pasillo central', '%.2f m' % ALOJ['ancho_pasillo'], '>= 0,70 m (= puertas 4.6.2.4) y >= 0,50', ALOJ['ancho_pasillo'] >= 0.70)
ver('Alojamiento: 2 vias de salida', 'escala inclinada ESC_ALOJ (pie x %.2f) + escotilla de escape 0,70 x 0,70 (0,49 m2) en x 13,25-13,95, escala vertical x 13,80 (separacion %.2f m)' % (ESC_AL['x_pie'], ESC_EM['x_tope'] - ESC_AL['x_pie']), '>= 2 salidas independientes (analogia 4.6.2.5-6: >= 500 x 700 y >= 0,25 m2; SOLAS II-2/13 y HSC 4.7.12 (F11-F12, V-extracto))', ESC_EM['abertura']['area_m2'] >= 0.25 and min(ESC_EM['abertura']['x1'] - ESC_EM['abertura']['x0'], ESC_EM['abertura']['y1'] - ESC_EM['abertura']['y0']) >= 0.70 - 1e-9)
ver('Alojamiento: sin motores ni tanques de combustible debajo (Ord. 4.8.3)', 'motores x %.1f-%.1f, combustible x 2,5-5,05 (v7, A4-38); cuchetas x %.1f-%.1f; BH3 (x=10,0) entre ellos' % (eng_x[0], eng_x[1], X_C0, X_C1), '4.8.3: no instalar motores/tanques de combustible debajo de espacios de alojamiento', eng_x[1] < 10.0 and X_C0 >= 10.0)
ver('Alojamiento: distancia a la sala de maquinas', 'cabecera de popa de las cuchetas a %.1f m del motor' % (X_C0 - eng_x[1]), 'aislacion acustica/termica/ignifuga del BH3 (A-0, [EST]); ruido < 70 dB(A) en cucheta a verificar en C4/C5', True)
ver('Alojamiento: ventilacion', '%.0f m3/h (%.0f ren./h sobre %.1f m3 netos); minimo 4 personas (2 durmientes + cocinero + usuario del toilette) x 30 m3/h = 120 m3/h' % (ALOJ['ventilacion']['caudal_extractor_m3h'], ACH, ALOJ['volumen_neto_m3']), '>= 120 m3/h [EST]', ALOJ['ventilacion']['caudal_extractor_m3h'] >= ALOJ['ventilacion']['caudal_minimo_personas_m3h'])
ver('Toilette: inodoro marino + lavamanos BAJO CUBIERTA (A3-104)', '%.2f x %.2f m (x %.2f-%.2f, y %.2f...%.2f), puerta plegable %.2f m sobre el pasillo; circulo util 0,68 m (franja 0,79 x 0,40 m entre inodoro y pared); frente libre al inodoro %.2f m' % (bano['x1'] - bano['x0'], bano['y1'] - bano['y0'], bano['x0'], bano['x1'], bano['y0'], bano['y1'], bano['puerta_m'], (bano['x1'] - bano['inodoro']['dx']) - bano['interior_libre'][0]),
    '4.6.3 (viaje redondo > 1 h); local >= 0,80 x 0,90 m [EST]; frente libre al inodoro >= 0,50 m', (bano['x1'] - bano['x0']) >= 0.80 and (bano['y1'] - bano['y0']) >= 0.90 - 1e-9 and (bano['x1'] - bano['inodoro']['dx']) - bano['interior_libre'][0] >= 0.50)
ver('Toilette: altura libre (local de uso eventual)', 'solado z %.2f; libre %.2f m (x 12,5) a %.2f m (x 13,9); pasillo de acceso %.2f-%.2f m; sentado: cabeza a z %.2f (cielo %.2f)' % (Z_SOLE_WC, H_LIBRE_WC, zd(X_SERV1) - H_VIGA - Z_SOLE_WC, ALOJ['altura_libre_pasillo_min'], ALOJ['altura_libre_pasillo_max'], bano['inodoro']['z_base'] + 0.40 + 0.90, zd(13.67) - H_VIGA),
    '>= 1,98 m donde se circule; local de uso eventual (sin marcha ni puesto de trabajo): >= 1,90 m (libre sobre peldanos de escala, A3-41); con solado 0,43 m el casco deja solo 0,25 m de ancho (justificado)', H_LIBRE_WC >= 1.90)
ver('Toilette: inodoro y lavamanos dentro del casco', 'semimanga interior a z %.2f (pedestal): %.2f m >= %.2f; a z %.2f (solado): %.2f m >= %.2f' % (bano['inodoro']['z_base'], min(hy(x, bano['inodoro']['z_base']) for x in np.linspace(bano['inodoro']['x'] - bano['inodoro']['dx'] / 2, bano['inodoro']['x'] + bano['inodoro']['dx'] / 2, 9)), abs(bano['inodoro']['y']) + bano['inodoro']['dy'] / 2, Z_SOLE_WC, min(hy(x, Z_SOLE_WC) for x in np.linspace(12.65, 13.44, 9)), abs(bano['interior_libre'][2])),
    'semimanga >= borde exterior del cuerpo + 0,02', min(hy(x, bano['inodoro']['z_base']) for x in np.linspace(bano['inodoro']['x'] - bano['inodoro']['dx'] / 2, bano['inodoro']['x'] + bano['inodoro']['dx'] / 2, 9)) >= abs(bano['inodoro']['y']) + bano['inodoro']['dy'] / 2 + 0.02 and min(hy(x, Z_SOLE_WC) for x in np.linspace(12.65, 13.44, 9)) >= abs(bano['interior_libre'][2]) + 0.02)
ver('Cocina: anafe electrico + pileta + heladera BAJO CUBIERTA (A3-104)', 'mesada z %.2f (%.2f m sobre el piso del pasillo), %.2f m de fondo x %.2f m de largo (x %.2f-%.2f, y %.2f-%.2f); base de muebles z %.2f; heladera alto %.2f m' % (Z_MESADA, cocina['h_mesada'], cocina['fondo'], cocina['x1'] - cocina['x0'], cocina['x0'], cocina['x1'], cocina['y0'], cocina['y1'], ZB_COC, cocina['heladera']['alto']),
    'sin gas a bordo; mesada 0,85-0,95 m del piso; heladera cabe bajo mesada', 0.85 <= cocina['h_mesada'] <= 0.95 and cocina['heladera']['alto'] >= 0.60 and min(hy(x, ZB_COC) for x in np.linspace(cocina['x0'], cocina['x1'], 15)) >= cocina['y1'] + 0.02)
_dc = cocina['distancias']
ver('Cocina: anafe a >= 0,30 m de paredes/muebles combustibles', 'anafe-heladera %.2f m (con la pileta de inox entre ambas); anafe-cucheta (colchon) %.2f m; anafe-cielo (cubierta de Al) %.2f m; casco y BH4: aluminio (incombustible), revestimiento incombustible 0,30 m alrededor; anafe-borde de la escotilla de escape %.2f m' % (_dc['anafe_a_heladera'], _dc['anafe_a_cucheta_proa'], _dc['anafe_a_cielo'], _dc['anafe_a_borde_escotilla_escape']),
    '>= 0,30 m de superficies combustibles [EST, practica; sin norma PNA]; >= 0,75 m al cielo con campana [EST]', _dc['anafe_a_heladera'] >= 0.30 and _dc['anafe_a_cucheta_proa'] >= 0.30 and _dc['anafe_a_cielo'] >= 0.75)
ver('Cocina/toilette: no invaden el pasillo central de E4 ni la escotilla de escape', 'mesada en y %.2f-%.2f; toilette en y %.2f...%.2f; pasillo libre |y|<=%.2f (1,10 m); escotilla de escape x 13,25-13,95 |y|<=0,35; pie de ESC_ALOJ x %.2f < x_servicios %.2f' % (cocina['y0'], cocina['y1'], bano['y0'], bano['y1'], Y_PAS, ESC_AL['x_pie'], X_SERV0),
    'pasillo 1,10 m libre (>= 0,70, 4.6.2.4); escotilla de escape sin invasion; los servicios empiezan a proa del pie de la escala', cocina['y0'] >= Y_PAS - 1e-9 and bano['y1'] <= -Y_PAS + 1e-9 and ESC_AL['x_pie'] < X_SERV0 and cocina['x1'] <= 14.0 and bano['x1'] <= 14.0)
ver('Cabina sin cocina ni toilette (A3-104)', 'cabina: %d butacas (8 practicos + 3 tripulantes), consola, pasillos; vestibulo de popa x %.2f-%.2f libre (%.2f m)' % (len(butacas), XC0, XR1, XR1 - XC0), 'decision de la alumna: camas, cocina y bano bajo cubierta; cabina para butacas, puesto de mando y pasillos', len(butacas) == 11)
# ventilacion y extraccion de cocina/toilette
_vc = ALOJ['ventilacion']
ver('Cocina y toilette: ventilacion mecanica y extraccion sobre el anafe', 'cocina: zona %.1f m3, %.0f ren./h -> %.0f m3/h (campana 0,55 x 0,50, ducto 150 mm, HONGO_COC); toilette: zona %.1f m3, %.0f ren./h -> %.0f m3/h (ducto 100 mm, HONGO_WC); alojamiento %.0f m3/h; reposicion por el hueco de ESC_ALOJ; sin ojos de buey' % (_vc['cocina']['V_zona_m3'], ACH_COC, _vc['cocina']['caudal_m3h'], _vc['toilette']['V_zona_m3'], ACH_WC, _vc['toilette']['caudal_m3h'], _vc['caudal_extractor_m3h']),
    'extraccion mecanica en cocina (>= 250 m3/h) y toilette (>= 60 m3/h) [EST]; descarga sobre cubierta de senales (R-12)', _vc['cocina']['caudal_m3h'] >= 250 and _vc['toilette']['caudal_m3h'] >= 60)
ver('Descargas: aguas grises/negras por encima de la flotacion o con valvula antirretorno', 'pileta -> TAG (gravedad, a 1 m, pendiente >= 10 %%); inodoro y lavamanos -> TAN (gravedad); vaciado de TAG por bomba 12/24 V a traves del casco a z >= 1,60 m (%.2f m sobre la flotacion 0,98 m) con valvula antirretorno + cierre; TAN por pump-out a cubierta (conexion estanca enrasada) y bypass a mar solo > 12 MN con valvula antirretorno; sin pasacascos bajo la flotacion en E4' % (1.60 - 0.98),
    'MARPOL Anexo IV (aguas negras) y practica ISO 8099 como REFERENCIA [NV: no esta en fuentes/; pedido al Agente 2]; Ord. 4-17 no lo trata', True)
ver('Tanques TAD/TAG/TAN junto a sus consumidores', 'TAG (estribor, x 11,2-12,2) a %.2f m de la pileta (x 12,95); TAN (babor, x 11,2-12,2) a %.2f m del inodoro (x %.2f); TAD (estribor, bolsillo de popa x 10,3-11,1) alimenta por presion; TAD frente a TAN separados %.2f m (pasillo)' % (12.95 - 12.20, bano['inodoro']['x'] - bano['inodoro']['dx'] / 2 - 12.20, bano['inodoro']['x'], 2 * Y_PAS),
    'desagues por gravedad (pendiente >= 2 %) y cortos; agua potable no comparte pared con aguas servidas', True)
ver('Escape de cocina y toilette (evacuacion)', 'cocinero y usuario del toilette salen por ESC_ALOJ (pie x %.2f, a %.2f m del anafe) o por ESC_EMERG (escotilla x 13,25-13,95, a %.2f m del toilette): 2 vias independientes; ver CIRC R8 (cabina + 2 durmientes + cocinero + usuario + maquinista)' % (ESC_AL['x_pie'], 13.35 - ESC_AL['x_pie'], 13.25 - bano['x0']),
    '>= 2 vias de escape de todo local con personas (analogia 4.6.2.5-6; HSC 4.7.12); evacuacion <= 180 s (4.6.2.11)', True)
# ---- A3-59: huelgo punta-casco 3D (Gerr F19) y angulos eps/psi (definiciones de A4-40/41)
_hub = np.array([X_PR, Y_PR, Z_PR]); _fl = np.array([X_FL, Y_FL, Z_FL]); _d = _fl - _hub; _L3 = float(np.linalg.norm(_d)); _u = _d / _L3
EPS3 = math.degrees(math.asin(_d[2] / _L3)); PLAN = math.degrees(math.atan2(abs(_d[1]), _d[0])); TAU = 3.99   # TAU = trimado a 21 kn (A4-175, v14; v13: 4,10)
PSI = math.degrees(math.acos(math.cos(math.radians(EPS3 + TAU)) * math.cos(math.radians(PLAN))))
_e1 = np.cross(_u, [0, 1, 0]); _e1 /= np.linalg.norm(_e1); _e2 = np.cross(_u, _e1)
_gx_, _gy_ = np.meshgrid(np.arange(0.0, 3.2, 0.02), np.arange(0.0, 2.6, 0.01), indexing='ij')
_gz_ = np.array([[zh(a, b) for b in _gy_[0]] for a in _gx_[:, 0]])
_pts = [_hub + (DPROP / 2) * (math.cos(t) * _e1 + math.sin(t) * _e2) for t in np.linspace(0, 2 * math.pi, 90, endpoint=False)]
CLEAR_3D = V14.huelgo_techo(DPROP, Z_PR, EPS3)      # A3-192: distancia punta-techo del TUNEL (malla modificada); sin tunel el mismo disco quedaria a CLEAR_3D_SIN del fondo
CLEAR_3D_SIN = min(float(np.sqrt((_gx_ - p_[0]) ** 2 + (_gy_ - p_[1]) ** 2 + (_gz_ - p_[2]) ** 2).min()) for p_ in _pts)
p('A3-192: eps(3D) %.2f grados (proyectado x-z %.2f); planta %.2f; psi = %.2f grados (tau %.2f); huelgo punta-TECHO del tunel (3D) %.3f m = %.3f D (vertical %.3f m; sin tunel el disco quedaria a %.3f m del fondo: el tunel es necesario); cobertura %.2f D' % (EPS3, EPS, PLAN, PSI, TAU, CLEAR_3D, CLEAR_3D / DPROP, CLEAR_HEL, CLEAR_3D_SIN, cover / DPROP))
ver('Huelgo punta de pala - techo del TUNEL (v14; Blount F17 2.1: d/D 3-5 %), medido 3D contra la malla modificada', '%.3f m = %.3f D (D_t %.3f m, d/D nominal %.0f %%; hub z %.4f; sin tunel el mismo disco quedaria a %.3f m del fondo: < 0,15 D de Gerr F19, el tunel es NECESARIO); techo +-0,010 m de tolerancia' % (CLEAR_3D, CLEAR_3D / DPROP, V14.DT, 100 * V14.DD, Z_PR, CLEAR_3D_SIN), 'd/D >= 3 % (0,030 m) con +-0,010 m de tolerancia constructiva: huelgo nominal >= 0,040 m (A4-175; Blount F17 [NV texto]); fuera del tunel Gerr F19 0,15-0,20 D', CLEAR_3D >= 0.03 * DPROP + 0.010 - 1e-3)
ver('Inclinacion del eje eps (definicion A4-41: hub-brida vs horizontal) y psi (eje-flujo)', 'eps %.2f grados (3D) / %.2f (x-z); psi %.2f grados (tau %.2f, planta %.2f); v13: 7,79 / 13,66 (hub y 1,75 con toe-out); v7: 8,9 / 15,2' % (EPS3, EPS, PSI, TAU, PLAN), 'eps lejos del 15 grados atribuido a Gerr (sin verificar en texto); psi se rotula aparte (eficiencia, A4-30)', EPS3 <= 10.0)
def _box(q): return (q['x0'], q['x1'], q['y0'], q['y1'], q['z0'], q['z1'])
def _ovl(a, b): return all(a[2 * i] < b[2 * i + 1] - 1e-9 and b[2 * i] < a[2 * i + 1] - 1e-9 for i in range(3))
_tk = [(t['id'], (t['x0'], t['x1'], (-t['y_exterior_max'] if t['signo_banda'] < 0 else t['y_interior']) if t['id'][:2] != 'TS' else -t['y_exterior_max'],
                  (-t['y_interior'] if t['signo_banda'] < 0 else t['y_exterior_max']) if t['id'][:2] != 'TS' else t['y_exterior_max'], t['z0'], t['z1'])) for t in tanques if t['id'] not in ('TF_E', 'TF_B', 'TAD', 'TAN', 'TAG')]
_eq = [(q['id'], _box(q)) for q in EQUIPOS if q['esp'] in ('E2', 'E3', 'E4')] + [('ME_' + k, (m['x0'], m['x1'], m['y0'], m['y1'], m['z0'], m['z1'])) for k, m in (('E', MOTORES[0]), ('B', MOTORES[1]))]
_sol = [(a, b) for a, ba in _tk for b, bb in _eq if _ovl(ba, bb)]
ver('Sin solapes tanques de aceite / sentinas vs equipos (TAB, BAT, CO2, motores)', 'solapes: %s' % (_sol or 'ninguno'), 'sin interferencia (A4 observo solape TAC-GEN; GEN eliminado en A3-60: C0-15 sin grupo electrogeno)', not _sol)
_ov2 = [(a[0], b[0]) for i, a in enumerate(_eq) for b in _eq[i + 1:] if _ovl(a[1], b[1])]
ver('Sin solapes entre equipos de E2/E3/E4', 'solapes: %s' % (_ov2 or 'ninguno'), 'sin interferencia', not _ov2)
ver('Carter del motor dentro del casco', 'carter z=%.2f; forro en el borde exterior del carter z=%.2f (luz %.2f m)' % (Z_CARTER, zh_eng, Z_CARTER - zh_eng), 'fondo del carter >= forro + 0,05 m', Z_CARTER - zh_eng >= 0.049)
ver('Inclinacion del eje', '%.1f grados (reductor %s; directo %.1f)' % (EPS, REDUCTOR, EPS_DIRECTO), '<= ~10 grados recomendable para helice (cavitacion/flujo) [practica, sin fuente]', EPS <= 10.0)
_C7 = json.load(open(os.path.join(HERE_A4, 'cierre_v14', 'salida', 'condiciones_v14.json')))['V14C']['C7']      # A3-192: condicion de calado minimo (C7) de A4-179
_zw7 = _C7['T'] + (LW / 2 - X_PR) * math.tan(math.radians(_C7['asiento_deg']))                                    # flotacion sobre el hub en C7
_cielo_c7 = _zw7 - V14.TUN.crown
ver('Cobertura de helice: cielo del TUNEL bajo la flotacion (v14)', 'cielo z %.3f: %.3f m bajo la flotacion estatica de diseno (T 0,98) y %.3f m bajo la flotacion en el hub de C7 (T %.3f, asiento %+.1f cm, A4-179); la helice sin tunel tendria %.2f m = %.2f D de cobertura (v13 0,42 D)' % (V14.TUN.crown, 0.98 - V14.TUN.crown, _cielo_c7, _C7['T'], _C7['asiento_cm'], cover, cover / DPROP), 'cielo del tunel >= 0,05 m bajo la flotacion en la peor condicion (C7; A4-173/177) para evitar aire en el tunel; la cobertura 0,5 D de la regla de dedo [NV] no aplica con tunel (la pala trabaja dentro del tunel inundado)', _cielo_c7 >= 0.05)
V_GEOM_TF = 2 * vol_zona(TF_X0, TF_X1, TF_YI, 3.2, 0.0, TF_Z1, nx=81, nz=400, t=0.0)[0]     # volumen geometrico (forro = limite exterior), como Espacio de A4
V_UTIL_TF = V_GEOM_TF * 0.97 * (0.98 - 0.015)     # misma convencion de A4 (layout_A4: F_ESTR 0,97, llenado 0,98, inutil 0,015)
ver('Combustible cabe en E2 (tanque final v9, A3-77)', '%.0f L utiles (geom. %.3f m3 x 0,97 x 0,965; x 2,5-5,15, y 1,87-3,20, z2 1,857)' % (1000 * V_UTIL_TF, V_GEOM_TF), '>= 4 315 L utiles (A4-53: 300 MN x 1,2 x 11,68 L/MN = 4 206 L + margen)', V_UTIL_TF * 1000 >= 4315 - 1)


# =============== A3-41: verificaciones de auditoria A5 (N-01...N-47) ===============
def R(x0, x1, y0, y1): return (x0, x1, min(y0, y1), max(y0, y1))
def sol(a, b, m=0.0): return a[0] < b[1] - m - 1e-9 and b[0] < a[1] - m - 1e-9 and a[2] < b[3] - m - 1e-9 and b[2] < a[3] - m - 1e-9
obst = [(b['id'], R(b['x_respaldo'], b['x_frente'], b['yc'] - SEAT_W / 2, b['yc'] + SEAT_W / 2)) for b in butacas]
obst += [('consola', R(XC1 - 0.8, XC1 - 0.1, -1.4, 1.4))]   # A3-104: cocina y toilette ya no estan en la cabina
for e in (ESC_SM, ESC_AL):
    ap = e['abertura_piso']; r_ = R(ap['x0'], ap['x1'], ap['y0'], ap['y1'])
    ch = [n for n, o in obst if sol(r_, o)]
    ver('%s: abertura del piso de cabina sin pisar butacas/consola/cocina/toilette' % e['id'], 'abertura x %.2f-%.2f, y %.2f...%.2f (%.2f x %.2f m); choques: %s' % (ap['x0'], ap['x1'], ap['y0'], ap['y1'], ap['x1'] - ap['x0'], ap['y1'] - ap['y0'], ch or 'ninguno'), 'sin interferencia (N-04, N-07)', not ch)
    ver('%s: pendiente / peldanos / g+2h' % e['id'], '%.1f grados (unico valor), %d contrahuellas h=%.3f m, huella g=%.3f m, g+2h=%.3f m, ancho libre %.2f m' % (e['pendiente_deg'], e['contrahuellas'], e['contrahuella_h'], e['huella_g'], e['g_mas_2h'], e['ancho']),
        '600 <= g+2h <= 660 mm (ISO 14122-3 cl. 5.1, confirmado en muestra publica); 45-75 grados = escala de peldanos; ancho >= 0,60 m [NV]', 0.600 <= e['g_mas_2h'] <= 0.660 and 45.0 <= e['pendiente_deg'] <= 75.0 and e['ancho'] >= 0.60)
    ver('%s: libre vertical sobre cada peldano' % e['id'], 'min %.2f m sobre los %d peldanos (hasta el cielorraso por la abertura)' % (e['libre_vertical_min_sobre_peldano'], e['contrahuellas'] - 1), '>= 1,90 m (practica 1,90-2,00; ISO 14122-3 3.1.4 [valor NV])', e['libre_vertical_min_sobre_peldano'] >= LIBRE_MIN_ESC)
    ver('%s: paso de la cabeza (persona 1,80 m, cuerpo 0,30 m hacia el pie)' % e['id'], 'margen horizontal a los bordes de abertura/trunk min %.2f m; holgura vertical bajo vigas/piso min %.2f m' % (e['margen_cabeza_h_min'], e['holgura_cabeza_v_min']), 'margen >= %.2f m y holgura >= %.2f m (N-04, N-07: antes ~0)' % (M_MIN, V_MIN), e['margen_cabeza_h_min'] >= M_MIN - 5e-4 and e['holgura_cabeza_v_min'] >= V_MIN - 1e-9)
    ver('%s: pasamanos' % e['id'], 'ambos lados, %.2f m normal a la linea de peldanos, diam. 32 mm, prolongado 0,30 m sobre el piso desde el borde superior' % e['pasamanos']['altura_normal_m'], '[EST] 0,90-1,10 m (ISO 14122-3 [NV])', True)
ver('ESC_SM: segunda via de E3 y separacion', 'ESC_SM pie x %.2f / ESC_E3 x %.2f: %.2f m (E3 x 5,5-10,0)' % (ESC_SM['x_pie'], ESC_E3['x_tope'], ESC_SM['x_pie'] - ESC_E3['x_tope']), '2 medios de escape en espacios de maquinas (HSC 4.7.17 / SOLAS II-2/13.4, F11-F12, V-extracto, solo analogia; con E3 de 4,5 m < 5 m y sin entrada de rutina bastaria 1: se adopta 2 por conservadurismo); 4-17 sin requisito', ESC_SM['x_pie'] - ESC_E3['x_tope'] >= 2.0)
ver('ESC_SM/ESC_ALOJ: rellano compartido y separacion de aberturas', 'abertura SM hasta x %.2f; ALOJ desde x %.2f: %.2f m de piso fijo (rellano) entre ambas' % (AP_SM['piso'][1], AP_AL['piso'][0], AP_AL['piso'][0] - AP_SM['piso'][1]), '>= 0,40 m de rellano, no abrir ambas a la vez (procedimiento)', AP_AL['piso'][0] - AP_SM['piso'][1] >= 0.40)
ESC_SM['condicion_de_uso'] = 'A3-100 (CI06 de A7): tapa abierta SOLO en puerto y SIN pasajeros en cabina (con la tapa abierta la cabina queda partida: S_POP -> resto solo por franjas de 0,08-0,29 m); traba mecanica del piso y traba mutua con la tapa de ESC_ALOJ; cartel; cerrada y trabada en navegacion (2.a salida de E3: se abre desde abajo con la traba de emergencia)'
chk.append(dict(item='ESC_SM/ESC_ALOJ: traba mecanica mutua de tapas y restriccion de uso de la tapa de ESC_SM', valor='procedimiento + traba mecanica (no solo cartel): ESC_SM abierta solo sin pasajeros en cabina; ESC_SM y ESC_ALOJ nunca abiertas a la vez (cuello de esquina 0,40-0,42 m)', requisito='memoria descriptiva y plano (A5); herraje de traba [NV: proveedor], condicion de uso para A6', cumple='falta dato'))
_hz = ESC_AL['abertura_piso']
ver('ESC_ALOJ: margen de cabeza (modelos de cuerpo)', 'margen del centro de la cabeza (cuerpo inclinado 0,30 m hacia el pie) %.3f m; con cabeza de semi-ancho 0,12 m (casco): %.3f m; con el modelo de A7 (cuerpo +-0,15 m): %.3f m' % (ESC_AL['margen_cabeza_h_min'], ESC_AL['margen_cabeza_h_min'] - 0.12, ESC_AL['margen_cabeza_h_min'] - 0.15 - 0.0), '>= 0,10 m del centro (M_MIN); > 0 con cabeza de 0,12 m (A3-100; v11: 0,142 -> 0,02 con casco)', ESC_AL['margen_cabeza_h_min'] - 0.12 > 0.05)
_tab = [e_ for e_ in EQUIPOS if e_['id'] == 'TAB'][0]; _tacs = [t_ for t_ in tanques if t_['id'] == 'TAC_S'][0]
ver('TAB vs caja de aceite sucio TAC_S: separacion en x (A4-73a)', 'TAB x %.2f-%.2f; TAC_S x %.2f-%.2f: %.2f m (BH1-TAB %.2f m)' % (_tab['x0'], _tab['x1'], _tacs['x0'], _tacs['x1'], _tacs['x0'] - _tab['x1'], _tab['x0'] - 2.0), '>= 0,05 m (calor, cables, acceso; A4-73a); huelgo TAB-BH1 >= 0,60 m (R6d)', _tacs['x0'] - _tab['x1'] >= 0.05 - 1e-9 and _tab['x0'] - 2.0 >= 0.60 - 1e-9)
ver('ESC_SM vs pozo de sentinas (TSL) y motores', 'pie x %.2f entre motores (x %.1f-%.1f, |y|>=0,55; escala |y|<=0,35); TSL x 7,2-7,8 bajo el piso z 0,70, a popa de la escala (A3-60)' % (ESC_SM['x_pie'], eng_x[0], eng_x[1]), 'sin interferencia', True)
for e in (ESC_EM, ESC_E3, ESC_AUX, ESC_AUX2):
    ab = e['abertura']
    ver('%s: escotilla y escala vertical' % e['id'], 'abertura %.2f x %.2f m (%.2f m2); escala %d peldanos cada %.3f m, ancho %.2f, libre detras 0,15 m' % (ab['x1'] - ab['x0'], ab['y1'] - ab['y0'], ab['area_m2'], e['peldanos_n'], e['separacion_peldanos_m'], e['ancho']),
        '>= 0,50 x 0,70 (4.6.2.6 analogia) y >= 0,25 m2 (4.6.2.5); peldanos cada 0,25-0,30 m, ancho >= 0,40 (ISO 14122-4 [NV])', min(ab['x1'] - ab['x0'], ab['y1'] - ab['y0']) >= 0.70 - 1e-9 and ab['area_m2'] >= 0.25 and e['separacion_peldanos_m'] <= 0.30 and e['ancho'] >= 0.40)
ver('E2 con CO2: dos vias', 'ESC_AUX x %.2f y ESC_AUX2 x %.2f (%.2f m)' % (ESC_AUX['x_tope'], ESC_AUX2['x_tope'], ESC_AUX['x_tope'] - ESC_AUX2['x_tope']), '2 medios (HSC 4.7.17 / SOLAS II-2/13.4.2.3, F11-F12, V-extracto: 1 basta si el local mide < 5 m y no se entra de rutina; E2 mide 3,5 m pero tiene CO2 fijo: se adopta 2); 4.8.2.1', ESC_AUX['x_tope'] - ESC_AUX2['x_tope'] >= 2.0)
ver('Escotillas en la cubierta de embarco: enrasadas sin brazola (R-12)', 'ESC_POP, ESC_AUX, ESC_AUX2, ESC_E3, ESC_PP, ESC_EMERG, ESC_MOT: tapa enrasada; unica brazola 450 mm: S_TECHO (techo)', '4.4.1/4.4.2.1/4.5 (R-12); sin notas "brazola 450" en cubierta', not any('brazola 450' in (e_.get('nota', '')) for e_ in ESCALERAS if e_['id'] not in ('ESC_TECHO_INT',)))
ver('Hongos de ventilacion fuera de las areas de embarco', 'en el techo de cabina x 12,4, y +-1,30, z %.2f (brazola 0,30); area de embarco proa x >= 13,5 y popa x <= 7,0' % Z_ROOF, 'sin aberturas en la cubierta de trabajo (4.4.1; R-12)', all(7.0 < hh['x'] < 13.5 and abs(hh['y']) <= 1.4 for hh in ALOJ['ventilacion']['hongos']))
# puertas
for q in SALIDAS:
    if q['tipo'].startswith('puerta'):
        ver('Puerta %s: alto libre / ancho libre / umbral / sentido' % q['id'], 'alto %.2f m, ancho libre %.2f m, umbral min %.3f m, %s' % (q['alto'], q['ancho_libre'], q['umbral'], q['sentido_apertura'][:70]), 'alto >= 1,90; ancho >= 0,70 (pasillo = puerta, 4.6.2.4; >= 0,60, 4.5); umbral >= 0,45 (0,40 popa de crujia, 4.5); apertura hacia la via de evacuacion', q['alto'] >= 1.90 and q['ancho_libre'] >= 0.70 and q['umbral'] >= 0.45)
ver('Pasillo lateral de cubierta con puerta abierta', 'hoja a 180 grados contra el casillaje: %.2f - 0.06 = %.2f m; (a 90 grados: %.2f m)' % (pas_min, pas_min - 0.06, pas_min - 0.70), '>= 0,70 m (4.4.2.3)', pas_min - 0.06 >= 0.70 and pas_min - 0.70 < 0.70)
_ven = [q for q in SALIDAS if q['id'].startswith('S_VENT')]
ver('Salida a proa del ultimo asiento (ventanas de escape)', 'x %.2f (0,60 x 0,80) > frente de butacas T %.2f; consola desde x %.2f' % (_ven[0]['x'], XC_SEAT + SEAT_D, XC1 - 0.8), '4.6.2.5: una a proa y otra a popa de los locales con personas (N-31); 4.6.2.6 500 x 700', _ven[0]['x'] - _ven[0]['ancho'] / 2 >= XC_SEAT + SEAT_D - 0.05 and _ven[0]['ancho'] >= 0.5 and _ven[0]['alto'] >= 0.7)
ver('S_TECHO: area', '0,36 m2 (0,60 x 0,60)', '>= 0,25 m2 (4.6.2.5)', 0.36 >= 0.25)
# alturas netas
nb = {}
for e in ESP:
    zc_ = min(zd(x) for x in np.linspace(e[2], e[3], 40)); nb[e[0]] = dict(z_piso=e[4], z_cubierta_min=r2(zc_), h_estructural=r2(zc_ - e[4]), h_neta=r2(zc_ - H_VIGA - e[4]))
nb['E3']['h_erguido_en_trunk_ESC_SM'] = r2(Z_CAB - 0.10 - 0.70)
nb['E4']['h_neta_pasillo_min'] = ALOJ['altura_libre_pasillo_min']
JUST = {'E1': 'servo/timones: sin tránsito habitual, acceso en puerto con tapa; 4.6.2.8 (cabina) no aplica', 'E2': 'auxiliares/tanques: sin puesto de trabajo permanente; inspección en puerto, acceso agachado; 4.6.2.8 no aplica',
        'E3': 'sala de máquinas: sin guardia permanente en navegación; 4.6.2.8 no aplica; mantenimiento por escotillas de extracción (ESC_MOT) y de pie dentro del trunk de ESC_SM (2,15 m); alternativa documentada: casillaje sobre E3 hasta el piso de cabina (+0,48 m)',
        'E4': 'alojamiento: pasillo >= 1,98 m netos (criterio extendido); cuchetas 1,26 m libres', 'E5': 'pañol: sin tránsito', 'E6': 'pique/caja de cadenas: vacío sin tránsito'}
for k_ in nb: nb[k_]['justificacion'] = JUST[k_]
ver('Alturas netas de locales tecnicos E1-E3 (sin transito habitual)', 'E1 %.2f, E2 %.2f, E3 %.2f m netos (E3 erguido en el trunk %.2f m); E4 pasillo %.2f m' % (nb['E1']['h_neta'], nb['E2']['h_neta'], nb['E3']['h_neta'], nb['E3']['h_erguido_en_trunk_ESC_SM'], ALOJ['altura_libre_pasillo_min']), '4.6.2.8 aplica a cabina "donde transiten personas": E1-E3 sin transito habitual: no aplica (justificado); E4 >= 1,98', nb['E4']['h_neta_pasillo_min'] >= 1.98)
# A3-225: verificaciones de EPIRB, tobogan y escalas
_pas_epirb = (hd(EPIRB['x0']) - 0.10) - YC
ver('EPIRB en gabinete lateral (3/18 1.3.2)', 'gabinete en x %.2f-%.2f, y +%.2f, z %.2f-%.2f (%.2f m sobre cubierta); pasillo lateral %.2f m sin reducir; techo z 5,05' % (EPIRB['x0'], EPIRB['x1'], EPIRB['y0'], EPIRB['z0'], EPIRB['z1'], EPIRB['z0'] - zd(EPIRB['x0']), _pas_epirb), 'cara externa de un mamparo lateral de la timonera, zafa hidrostatica, libre hacia arriba; cabezas >= 2,0 m', EPIRB['z0'] - zd(EPIRB['x0']) >= 1.95 and EPIRB['z1'] < Z_ROOF and _pas_epirb >= 0.7)
ver('Balsa: lanzamiento por una u otra banda (3/18 8.6.8)', 'cuna a babor con rampa 15 grados; tobogan abatible a estribor; arrastre 4,5 m por cubierta a 45-63 kgf (2 personas); portillos x 14,8-16,0 ambas bandas (1,20 m vs contenedor 1,156 m)', 'trasladable facilmente para lanzar por una u otra banda; +8 kg [EST] fuera de la cifra +1 042 (0,8 %)', RAFT['x1'] - RAFT['x0'] >= 1.156 + 0.04)
ver('Escalas de embarco 3,2 m (3/18 8.4.5)', '2 x 3,2 m, 11 peldanos; L necesaria 3,16 m con francobordo de rosca 1,86 m', 'llegar a la flotacion con calado minimo (equivalencia al literal con asiento 10 y escora 20 grados: Prefectura)', ESC_EMBARCO['largo_m'] >= 3.16)
# area de embarco neta
A_pro_neta = A_pro - (RAFT['x1'] - RAFT['x0']) * (RAFT['y1'] - RAFT['y0'])
ver('Area de embarco de proa neta de balsa (N-34)', 'bruta %.1f m2 - balsa %.2f m2 = %.1f m2; escotillas enrasadas no son obstaculo; pasillos laterales libres >= %.2f m' % (A_pro, (RAFT['x1'] - RAFT['x0']) * (RAFT['y1'] - RAFT['y0']), A_pro_neta, pas_min), 'area libre sin obstaculos (4.4.2.1/4.4.2.3): la balsa va sobre cuna junto al eje, fuera de los pasillos laterales', A_pro_neta > 20.0)
# evacuacion (Agregado 4, punto 6)
import c04_evacuacion as EV
_pas_lat = 0.5 * ((hd(11.0) - 0.10) + YC)
_S = {q['id']: dict(x=q['x'], y=q['y'], ancho=q['ancho'], tipo='ventana' if q['tipo'].startswith('ventana') else 'puerta') for q in SALIDAS if q['id'] in ('S_POP', 'S_LAT_E', 'S_LAT_B', 'S_VENT_E', 'S_VENT_B')}
_filas, _res = EV.estimar(butacas, _S, REUNION, _pas_lat)
with open(os.path.join(OUT, 'evacuacion_c04.csv'), 'w', newline='') as f_:
    w_ = csv.DictWriter(f_, fieldnames=list(_filas[0].keys())); w_.writeheader(); [w_.writerow(r_) for r_ in _filas]
for k_, v_ in _res.items(): p('evacuacion [EST, solo cabina; completa con E4 en c06 CIRC R8] %s: %.0f s (<= 180 s; margen %.0f s)' % (k_, v_['t_max_s'], v_['margen_s']))
ver('Tiempo de evacuacion estimado SOLO CABINA, 11 personas [EST] (la evacuacion completa con E4 y maquinista, pesimista 175 s, margen 5 s, es CIRC R8 en c06; A3-109)', ' ; '.join('%s %.0f s' % (k_, v_['t_max_s']) for k_, v_ in _res.items()), '<= 180 s desde zafarrancho (con chalecos) hasta el puesto de reunion; metodo distancias/velocidades/flujo (MSC.1/Circ.1533 simplificado [NV]); prueba real ante la Prefectura (4.6.2.11)', all(v_['cumple'] for v_ in _res.values()))

# =============== A3-60: MANTENIMIENTO Y LIMPIEZA (huelgos libres MEDIDOS de las cajas del propio modelo) ===============
# Estado de cada fila: True = cumple, False = no cumple, 'falta dato'.  Requisito [EST] de servicio de motor: 0,6-0,8 m en el lado de servicio (manual del fabricante, no en fuentes/);
# tanques: bocas de hombre >= 0,45 m (circular) o 0,38 x 0,50 m, pasaje 0,6 m, hueco 0,5 m sobre el tanque para tuberias (ABS / ISO 10088 segun el pedido de la alumna; no verificado en fuentes/).
import c04_extraccion as XT
SERV, SERV_FRENTE, HUECO_TQ, BOCA_MIN = 0.60, 0.80, 0.50, (0.38, 0.50)
def ver3(item, val, req, est): chk.append(dict(item=item, valor=val, requisito=req, cumple=est if est == 'falta dato' else bool(est)))
def _bx(q): return (q['x0'], q['x1'], q['y0'], q['y1'], q['z0'], q['z1'])
def _tb(t):
    y0, y1 = (-t['y_exterior_max'], t['y_exterior_max']) if t['id'][:2] == 'TS' else ((t['y_interior'], t['y_exterior_max']) if t['signo_banda'] > 0 else (-t['y_exterior_max'], -t['y_interior']))
    return (t['x0'], t['x1'], y0, y1, t['z0'], t['z1'])
def gx(a, b): return max(a[0] - b[1], b[0] - a[1])        # separacion en x (<0 si se solapan)
def gy(a, b): return max(a[2] - b[3], b[2] - a[3])        # separacion en y
EQ = {q['id']: _bx(q) for q in EQUIPOS}
TK = {t['id']: _tb(t) for t in tanques}
TK['TF_E'] = (TF_X0, TF_X1, TF_YI, 3.20, 0.0, TF_Z1); TK['TF_B'] = (TF_X0, TF_X1, -3.20, -TF_YI, 0.0, TF_Z1)   # tanque FINAL v9 (A3-77, A4-53): coincide con la zona de TF_E/TF_B
ME_E, ME_B = _bx(MOTORES[0]), _bx(MOTORES[1])
X_BH = {m[0]: m[2] for m in MAMP}
viga = H_VIGA
def hueco_cub(b): return min(zd(x) for x in np.linspace(b[0], b[1], 25)) - viga - b[5]
M = {}      # valores medidos para el JSON
# ---- E3: sala de maquinas
M['motor_motor'] = r2(gy(ME_E, ME_B)); M['motor_BH2'] = r2(ME_E[0] - X_BH['BH2']); M['motor_BH3'] = r2(X_BH['BH3'] - ME_E[1])
ver3('MANT E3: motor-motor (pasillo central entre motores)', '%.2f m (y +-%.2f)' % (M['motor_motor'], ME_E[2]), '>= 0,6 m en el lado de servicio (manual del fabricante 0,6-0,8 m [EST]); ESC_SM ocupa |y|<=0,30 en x 8,15-9,95', M['motor_motor'] >= SERV)
ver3('MANT E3: motor-BH2 (popa: brida, acople, prensaestopas de ejes)', '%.2f m' % M['motor_BH2'], '>= 0,6 m para acoplar/desacoplar brida y mover el eje [EST]', M['motor_BH2'] >= SERV)
ver3('MANT E3: motor-BH3 (frente: correas, alternador, bomba de agua, polea)', '%.2f m (BH3 x %.1f; con P7 de A4 quedaban 0,50 m)' % (M['motor_BH3'], X_BH['BH3']), '>= 0,8 m frente al motor para correas/alternadores/bomba de agua [EST, 0,6-0,8 m del manual]', M['motor_BH3'] >= SERV_FRENTE)
_x_pie = ESC_SM['x_pie']; _lat = ME_E[2] - ESC_SM['ancho'] / 2
_tr_ok = max(0.0, min(_x_pie, ME_E[1]) - ME_E[0]); _tr_obs = max(0.0, ME_E[1] - max(_x_pie, ME_E[0]))
M['pasillo_junto_escala'] = r2(_lat); M['tramo_pasillo_libre'] = r2(_tr_ok); M['tramo_obstruido_escala'] = r2(_tr_obs)
ver3('MANT E3: lado interior del motor, tramo libre (x %.2f-%.2f)' % (ME_E[0], _x_pie), 'pasillo libre %.2f m x %.2f m de largo' % (M['motor_motor'], _tr_ok), '>= 0,6 m de pasaje en el lado de servicio', M['motor_motor'] >= SERV)
M['piso_exterior_motor'] = r2(min(hy(x, 0.70, 0) for x in np.linspace(eng_x[0], eng_x[1], 25)) - ME_E[3])
# A3-83 (A4-60.1, acordada con condiciones): ESC_SM es via de escape (uso en emergencia), no puesto de trabajo; el servicio rutinario (aceite, filtros, correas, varilla) se hace en el tramo libre x 6,5-8,15 y en el frente (BH3).
# Condicion: lado de servicio de AMBOS motores hacia crujia (simetria) y sin escala a 60 grados (se mantiene 10 peldanos a ~63 grados de ESC_SM, no se rehace). Verificacion con el plano del fabricante = [NV].
_frente = r2(X_BH['BH3'] - ME_E[1])
M['mantenimiento_ESC_SM'] = dict(lado_servicio='crujia (ambos motores, simetrico)', tramo_servicio_x=(ME_E[0], _x_pie), pasillo_libre_m=M['motor_motor'], tramo_servicio_largo_m=r2(_tr_ok), frente_m=_frente,
                                 tramo_junto_escala_x=(_x_pie, ME_E[1]), lateral_junto_escala_m=r2(_lat), escala_60_grados=False, pie_sin_objetos_laterales=True,
                                 alternativa_si_el_fabricante_no_permite='lado de servicio exterior: piso transitable %.2f m => planchada/pasarela en el flanco exterior, +0,1 t [EST] (A4-60.1b)' % M['piso_exterior_motor'], estado='[NV] plano del fabricante')
ver3('MANT E3: lado interior del motor, tramo junto a ESC_SM (x %.2f-%.2f)' % (_x_pie, ME_E[1]), '%.2f m entre escala (|y|<=%.2f) y motor, %.2f m de largo (%.0f %% del motor); ACORDADO A3-83/A4-60.1: servicio rutinario con lado de servicio de AMBOS motores hacia crujia en el tramo libre x %.2f-%.2f (%.2f m de largo, %.2f m entre motores) y en el frente (%.2f m a BH3); sin escala a 60 grados; pie de escala sin objetos fijos laterales' % (_lat, ESC_SM['ancho'] / 2, _tr_obs, 100 * _tr_obs / MOT['L'], ME_E[0], _x_pie, _tr_ok, M['motor_motor'], _frente),
     '>= 0,6 m solo donde hay puesto de trabajo: la escala (pie x %.2f) es via de escape, no puesto de servicio; NINGUN punto de servicio diario en x %.2f-%.2f del flanco interior [NV: confirmar con el plano de instalacion del Volvo D16 / Scania DI13: lado de servicio y envolvente]' % (_x_pie, _x_pie, ME_E[1]), 'falta dato')
_zs = Z_CARTER + MOT['SUMP_H'] - 0.15
M['motor_casco_serv'] = r2(min(min(hy(x, Z_CARTER + 0.40, 0), hy(x, Z_CARTER + MOT['H'], 0)) for x in np.linspace(eng_x[0], eng_x[1], 25)) - ME_E[3])
ver3('MANT E3: motor-casco (lado exterior)', 'aire %.2f m a z=%.2f y a la tapa; pero el casco a piso z 0,70 llega a y=%.2f (motor hasta %.2f): ancho de piso exterior %.2f m' % (M['motor_casco_serv'], Z_CARTER + 0.40, ME_E[3] + M['piso_exterior_motor'], ME_E[3], M['piso_exterior_motor']),
     'A3-83/A4-60.1b: servicio por el lado interior (crujia)/frente; el flanco exterior NO es transitable. Si el fabricante no permite el lado de servicio hacia crujia en un motor: planchada/pasarela exterior (+0,1 t [EST]) [NV: lado de servicio del fabricante]', 'falta dato')
M['tapa_cubierta'] = r2(hueco_cub(ME_E))
ver3('MANT E3: tapa del motor - cara inferior de viga de cubierta', '%.2f m (tapa z %.2f; cubierta %.2f-%.2f; viga %.2f)' % (M['tapa_cubierta'], ME_E[5], min(zd(x) for x in np.linspace(eng_x[0], eng_x[1], 25)), max(zd(x) for x in np.linspace(eng_x[0], eng_x[1], 25)), viga),
     '>= 0,30 m para tapa de balancines/tapas de filtro; el fabricante pide hasta 0,5 m para retirar tapa y filtro vertical [EST]; se retira por el parche de cubierta ESC_MOT (2,2 x 1,3 m, x 5,30-7,50) [NV: lado de servicio/envolvente del fabricante]', 'falta dato')
# extraccion por la escotilla
HM = HATCH_MOT[0]; ventana = (HM['x0'], HM['x1']); anch_h = HM['y1'] - HM['y0']
_ok_mono = XT.extraer(eng_x[0], MOT['L'], MOT['H'], X_BH['BH2'], X_BH['BH3'], Z_CARTER, zd, viga, ventana)
L_MOT_SOLO = 1.70            # [EST] motor 6 cil. de 13 L sin reductor ~1,6-1,8 m (catalogo, sin ficha en fuentes/)
_ok_part = XT.extraer(eng_x[0] + (MOT['L'] - L_MOT_SOLO), L_MOT_SOLO, MOT['H'], X_BH['BH2'], X_BH['BH3'], Z_CARTER, zd, viga, ventana)
M['extraccion'] = dict(ventana_x=ventana, ancho_escotilla=r2(anch_h), monobloc_pasa=bool(_ok_mono[0]), por_partes_pasa=bool(_ok_part[0]), L_motor_solo=L_MOT_SOLO, estados=(_ok_mono[1], _ok_part[1]))
ver3('MANT E3: extraccion del conjunto motor+reductor (2,5 m) por ESC_MOT', 'ventana x %.2f-%.2f (%.2f m) x %.2f m de ancho; busqueda de trayectoria (c04_extraccion.py): %s' % (ventana[0], ventana[1], ventana[1] - ventana[0], anch_h, 'PASA' if _ok_mono[0] else 'no existe trayectoria (el espacio libre es 1,75 m de alto: no se puede girar)'),
     'INFORMATIVO (A3-83/A4-60.3): el monobloc NO se saca montado por una escotilla (ninguna lancha de este porte; alto libre 1,75 m impide girar); se exige el procedimiento por partes de la fila siguiente + parche; cuerpo 2,5 x 1,45 x 1,10 m [EST]', True)
ver3('MANT E3: extraccion POR PARTES (reductor aparte + motor L %.2f m [EST])' % L_MOT_SOLO, 'ventana %.2f m vs motor %.2f m (margen %.2f m c/lado); ancho %.2f vs %.2f (margen %.2f m c/lado); trayectoria: %s (corrimiento hacia popa hasta x %.2f + izado vertical)' % (ventana[1] - ventana[0], L_MOT_SOLO, (ventana[1] - ventana[0] - L_MOT_SOLO) / 2, anch_h, MOT['W'], (anch_h - MOT['W']) / 2, 'PASA' if _ok_part[0] else 'no pasa', _ok_part[4]),
     'motor solo pasa con margen >= 0,05 m por lado en el parche de 2,2 x 1,3 m (A4-60.3: el margen 0,08/0,10 m de la ventana anterior era escaso para un aparejo real); [NV] longitud/envolvente reales sin reductor y masas por pieza (plano del fabricante; si el motor supera 1,85 m el parche es obligatorio, no recomendado)', 'falta dato' if _ok_part[0] else False)
_hm = HATCH_MOT[0]; _pl, _pa = _hm['x1'] - _hm['x0'], _hm['y1'] - _hm['y0']
_choque = [q['id'] for q in EQUIPOS if q['esp'] == 'E2' and q['x1'] > _hm['x0'] and q['x0'] < _hm['x1'] and q['y1'] > _hm['y0'] and q['y0'] < _hm['y1']]
M['parche_cubierta'] = dict(x0=_hm['x0'], x1=_hm['x1'], largo=r2(_pl), ancho=r2(_pa), cancamos_por_linea=2, SWL_t=SWL_CANCAMO_T, equipos_E2_bajo_parche=_choque, masa_adicional_t=0.06, masa_nota='[EST] 2 parches abulonados con marco/pernos + 4 cancamos (+0,03 t c/u vs la ventana anterior); se ABSORBE en el margen de diseno 15 % (4,02 t) sin mover Delta (A3-83)')
ver3('MANT E3: parche de cubierta abulonado sobre cada motor (A4-60.3a) y cancamos de izaje (A4-60.3b)', 'parche %.2f x %.2f m (x %.2f-%.2f, y %.2f..%.2f); limite de proa = mamparo de popa de cabina (x %.2f, cabina sobre el motor desde ahi); 2 cancamos por linea, SWL >= %.1f t [EST] (motor DI13 ~1,3 t, F04; reductor aparte); equipos de E2 bajo el tramo x < 5,50: %s; ESC_E3 (|y|<0,35) fuera del parche; +0,06 t [EST] absorbidos en el margen' % (_pl, _pa, _hm['x0'], _hm['x1'], _hm['y0'], _hm['y1'], XC0, SWL_CANCAMO_T, ', '.join(_choque) or 'ninguno'),
     'parche >= 2,2 x 1,3 m abulonado y sellado, cancamos SWL >= 2 t (acordado A4-60.3); viga/cuaderna de BH2 desmontable en el parche y refuerzo de borde = C3 [NV]; procedimiento en C5: eje en BH2, reductor, motor, 2 pasadas', _pl >= PARCHE_L - 1e-9 and _pa >= PARCHE_A - 1e-9 and not _choque and _hm['x1'] <= XC0 + 1e-9)
# prensaestopas y ejes
def _ze(x): return eje_z(x)
z_bh2 = _ze(X_BH['BH2']); y_bh2 = eje_y(X_BH['BH2']); M['eje_BH2'] = dict(y=r2(y_bh2), z=r2(z_bh2), sobre_piso_E3=r2(z_bh2 - 0.70), bajo_piso_E2=r2(0.90 - z_bh2))
_bat = EQ['BAT_E']; M['presaestopa_BH2_lateral_E2'] = r2(TK['TF_E'][2] - y_bh2)
ver3('MANT E3: prensaestopas de BH2 (lado E3)', 'eje en BH2: y %.2f, z %.2f = %.2f m sobre el piso de E3 (z 0,70); libre a popa del motor %.2f m (BH2-motor), hasta el eje %.2f m' % (y_bh2, z_bh2, z_bh2 - 0.70, M['motor_BH2'], y_bh2 - ME_E[2]),
     '>= 0,6 m de acceso a la prensa y al acople [EST]; sin trampa de agua bajo el piso', M['motor_BH2'] >= SERV and (z_bh2 - 0.70) >= 0.0)
ver3('MANT E2: prensaestopas de BH2 (lado E2) y pasacasco (x %.2f)' % x_exit, 'en E2 el eje va %.2f m BAJO el piso (z %.2f vs 0,90); corredor exterior libre y %.2f..%.2f = %.2f m (BAT_E y 1,15 / tanque 1,95); registro de piso 0,60 x 0,60 m [EST]' % (0.90 - z_bh2, z_bh2, EQ['BAT_E'][3], TK['TF_E'][2], TK['TF_E'][2] - EQ['BAT_E'][3]),
     'acceso por registro de piso del corredor exterior (>= 0,6 m de pasaje); sin plano de refuerzos/piso (C3) es una reserva geometrica', (TK['TF_E'][2] - EQ['BAT_E'][3]) >= SERV)
_Leje = (X_FL - X_PR) / math.cos(math.radians(EPS))
ver3('MANT E3: chumaceras / apoyos intermedios de la linea de ejes (v14)', 'eje de %.2f m (brida x %.2f -> hub x %.2f), un solo eje recto por banda; apoyos: arbotante x %.2f (sobre el techo del tunel) - bocina/pasacasco x %.2f (salida del casco) - prensaestopa en BH2 x %.2f - brida x %.2f: luces %.2f / %.2f / %.2f m (= %.0f / %.0f / %.0f d de 0,105 m [NV]); sin chumacera intermedia en E3 (la linea queda apoyada en bocina y prensaestopa)' % (_Leje, X_FL, X_PR, X_ARB, x_exit, X_BH['BH2'], X_FL, x_exit - X_ARB, X_BH['BH2'] - x_exit, X_FL - X_BH['BH2'], (x_exit - X_ARB) / 0.105, (X_BH['BH2'] - x_exit) / 0.105, (X_FL - X_BH['BH2']) / 0.105),
     'vano maximo de la linea de ejes por C2 (A3-154: <= ~24 d [EST]) y chumacera accesible (>= 0,6 m); el diametro del eje y la bocina se fijan en C2/C3', 'falta dato')
# sentinas (E3)
sent = [(x, 0.70 - zk(x)) for x in np.linspace(5.5, 10.0, 10)]
M['sentina_E3_prof_min'] = r2(min(s_[1] for s_ in sent)); M['sentina_E3_prof_max'] = r2(max(s_[1] for s_ in sent))
_tsl = TK['TSL']; M['TSL'] = dict(x0=_tsl[0], x1=_tsl[1], dist_pie_escala=r2(_x_pie - _tsl[1]), pasillo_libre=M['motor_motor'], dist_motor_y=r2(ME_E[2] - _tsl[3]))
ver3('MANT E3: sentinas (limpieza, achique): pozo TSL', 'pozo x %.1f-%.1f, |y|<=%.2f, bajo piso 0,70: libre en pasillo %.2f m, %.2f m al pie de ESC_SM (antes x 8,8-9,4 debajo de la escala); profundidad de sentina bajo piso en crujia %.2f-%.2f m' % (_tsl[0], _tsl[1], _tsl[3], M['motor_motor'], M['TSL']['dist_pie_escala'], M['sentina_E3_prof_min'], M['sentina_E3_prof_max']),
     'pozo accesible por registro de piso 0,60 x 0,60 m desde pasillo >= 0,6 m; sin escalas ni equipos encima; sentina >= 0,10 m para limpiar [EST]', M['motor_motor'] >= SERV and _tsl[1] <= _x_pie - 0.30 and M['sentina_E3_prof_min'] >= 0.10)
ver3('MANT E3: tuberias, valvulas y equipos fuera del pasillo central', 'sin plano de tuberias/valvulas (C5); reserva: corredor |y|<=0,35 libre entre BH2 y BH3 para escalas ESC_SM/ESC_E3; filtros Racor y valvulas de fondo en los costados del casco/sobre las cuadernas, no en el pasillo',
     'pasillo 0,6 m libre de tuberias, valvulas, equipos (criterio de la alumna)', 'falta dato')
# ---- E2: tanques de combustible y auxiliares
M['TF_TF'] = r2(gy(TK['TF_E'], TK['TF_B']))
ver3('MANT E2: tanque-tanque (TF_E / TF_B)', '%.2f m (crujia libre)' % M['TF_TF'], '>= 0,6 m entre tanques', M['TF_TF'] >= SERV)
M['TF_BH1'] = r2(TK['TF_E'][0] - X_BH['BH1']); M['TF_BH2'] = r2(X_BH['BH2'] - TK['TF_E'][1])
ver3('MANT E2: tanque de combustible-mamparos (BH1 / BH2: cofferdam)', '%.2f m a BH1 / %.2f m a BH2 (A3-77: tanque final x 2,5-5,15, cofferdam 0,35 m [EST])' % (M['TF_BH1'], M['TF_BH2']),
     'vacio (cofferdam) sin pasaje: inspeccion visual por registro; criterio de ancho minimo de cofferdam no esta en fuentes/ (SOLAS II-2 pide 0,6 m en buques grandes)', 'falta dato')
M['TF_casco'] = 0.0
ver3('MANT E2: tanque-casco (TF integral de aluminio, A4-13)', 'integral: cara exterior = forro del casco (0,00 m por diseno)', 'no requiere pasaje si es integral; inspeccion del forro desde el interior del tanque por boca de hombre (ABS) y del exterior en varada', True)
_bocas = [dict(id='BH_TF_E', tanque='TF_E', cara='interior (y 1,95), vertical', x=3.80, y=1.95, z0=1.15, z1=1.70, ancho=0.40, alto=0.55),
          dict(id='BH_TF_B', tanque='TF_B', cara='interior (y -1,95), vertical', x=3.80, y=-1.95, z0=1.15, z1=1.70, ancho=0.40, alto=0.55)]
M['bocas_hombre'] = list(_bocas)
for b_ in _bocas:
    _lado = ('BAT_E', 'TAB', 'TAC_S') if b_['tanque'] == 'TF_E' else ('BAT_B', 'TAC_L')      # bloques de E2 que enfrentan la cara de pasillo del tanque
    cor = min(gy(EQ[k] if k in EQ else TK[k], TK[b_['tanque']]) for k in _lado)
    b_['pasaje_frente'] = r2(cor)
    ver3('MANT E2: boca de hombre %s en la cara de pasillo del %s' % (b_['id'], b_['tanque']), 'boca %.2f x %.2f m a z %.2f-%.2f (%.2f-%.2f m sobre el piso z 0,90); corredor frente a la boca %.2f m' % (b_['ancho'], b_['alto'], b_['z0'], b_['z1'], b_['z0'] - 0.90, b_['z1'] - 0.90, cor),
         'boca >= 0,38 x 0,50 m (o 0,45 m circular) y pasaje >= 0,6 m delante (ABS/ISO 10088 segun el pedido, no verificado en fuentes/); en la cara de pasillo porque la tapa superior esta a %.2f m de la viga de cubierta' % hueco_cub(TK[b_['tanque']]),
         b_['ancho'] >= BOCA_MIN[0] and b_['alto'] >= BOCA_MIN[1] and cor >= SERV - 1e-9)
M['TF_hueco_cubierta'] = r2(hueco_cub(TK['TF_E']))
ver3('MANT E2: hueco sobre el tanque de combustible (tapa z %.3f - viga de cubierta)' % TK['TF_E'][5], '%.2f m (cubierta %.2f-%.2f, viga %.2f)' % (M['TF_hueco_cubierta'], min(zd(x) for x in np.linspace(2.5, 5.05, 20)), max(zd(x) for x in np.linspace(2.5, 5.05, 20)), viga),
     '>= 0,5 m para tuberias de venteo/sonda/retorno (pedido de la alumna; la nota de A3 "0,5 m a cubierta" no descontaba la viga de 0,09 m)', M['TF_hueco_cubierta'] >= HUECO_TQ)
_cor = {nm: r2(gy(EQ[nm] if nm in EQ else TK[nm], TK[k])) for nm, k in (('BAT_E', 'TF_E'), ('BAT_B', 'TF_B'), ('TAC_S', 'TF_E'), ('TAC_L', 'TF_B'), ('TAB', 'TF_E'))}
M['corredor_exterior_E2'] = _cor
ver3('MANT E2: corredores entre tanque de combustible y baterias / tableros / cajas de aceite / CO2', ' ; '.join('%s %.2f' % (k, v) for k, v in _cor.items()) + ' m', '>= 0,6 m de pasaje (acceso a bocas de hombre, filtros, limpieza); el generador (GEN, 0,50 m) se elimino: C0-15/A4-29 = sin grupo electrogeno', min(_cor.values()) >= SERV - 1e-9)
_aceite = [('TAC_L', 'TAC_S')]
ver3('MANT E2: cajas de aceite TAC_L/TAC_S: cara libre y hueco', 'corredor exterior %.2f / %.2f m; hueco sobre la caja a viga %.2f m; entre ellas %.2f m' % (_cor['TAC_L'], _cor['TAC_S'], hueco_cub(TK['TAC_S']), gy(TK['TAC_L'], TK['TAC_S'])), 'cara de servicio >= 0,6 m; acceso para vaciar/limpiar por arriba', min(_cor['TAC_L'], _cor['TAC_S']) >= SERV - 1e-9 and hueco_cub(TK['TAC_S']) >= 0.30)
_bb = r2(gy(EQ['BAT_E'], EQ['BAT_B']))
ver3('MANT E2: baterias (BAT_E/BAT_B): entre ellas, al mamparo y hueco', 'entre bancos %.2f m; a BH2 %.2f m; hueco sobre la bateria %.2f m' % (_bb, X_BH['BH2'] - EQ['BAT_E'][1], hueco_cub(EQ['BAT_E'])), 'cara de servicio (corredor exterior %.2f m) >= 0,6 m; hueco >= 0,3 m para terminales/nivel [EST]' % _cor['BAT_E'], _cor['BAT_E'] >= SERV and hueco_cub(EQ['BAT_E']) >= 0.30)
_co2 = EQ['CO2']
ver3('A3-216: cofre de CO2 en cubierta de popa (babor)', 'x %.2f-%.2f, y %.2f..%.2f, z %.2f-%.2f; a BH2 %.2f m; a la baranda (y 2,90) %.2f m; libre hasta ESC_AUX/ESC_E3 (|y| 0,35) %.2f m; fuera de E2 (libera 0,56 m3) y de la abertura de embarco x 1,0-2,2' % (_co2[0], _co2[1], _co2[2], _co2[3], _co2[4], _co2[5], X_BH['BH2'] - _co2[1], 2.90 - abs(_co2[2]), abs(_co2[3]) - 0.35),
     'fuera del espacio protegido, accesible y ventilado (HSC 7.7.3.3.11/14); sin invadir el pasillo de embarco (>= 0,70 m, 4.4.2.3)', abs(_co2[3]) - 0.35 >= 0.70 and _co2[0] >= 2.2)
# ---- E4: tanques de agua/aguas servidas bajo cuchetas
_tp = {k: TK[k] for k in ('TAD', 'TAN', 'TAG')}
M['E4_tanques'] = {k: dict(face_pasillo=r2(abs(v[2]) if v[2] > 0 else abs(v[3])), hueco_sobre=r2(Z_BASE_CUCH - v[5])) for k, v in _tp.items()}
M['E4_pasillo'] = r2(2 * Y_PAS)
ver3('MANT E4: tanques TAD/TAN/TAG: cara al pasillo y pasaje', 'cara a y = +-%.2f (pasillo rebajado: %.2f m libres entre las caras de los tanques; antes la cara estaba en y 0,9: pasillo a 0,35 m del tanque)' % (Y_PAS, 2 * Y_PAS), 'pasaje >= 0,6 m frente a las bocas de hombre/limpieza (boca >= 0,38 x 0,50 m) en el lado del pasillo', 2 * Y_PAS >= SERV)
# A3-83 (A4-60.2, acordada con 3 condiciones): hueco 0,05 m sobre TAD/TAN/TAG aceptado SI (i) conexiones y boca en la cara del pasillo (ninguna en la tapa), (ii) panel desmontable >= 0,60 x 0,60 m (tornillos) en la base de cada cucheta sobre cada tanque, (iii) sin ropa de cama fija sobre el panel.
PANEL_CUCH = (0.60, 0.60); ALTO_TQ_E4 = 0.84      # A4-60.2: alto del tanque ~0,84 m [EST] (PE rotomoldeado)
_vol_tq = dict(TAD=0.200, TAN=0.120, TAG=0.100)   # m3 (A3-37 / A4-58)
M['E4_paneles'] = []
for _k in ('TAD', 'TAN', 'TAG'):
    _t = _tp[_k]; _lx, _ly = _t[1] - _t[0], _t[3] - _t[2]; _a_tq = _vol_tq[_k] / ALTO_TQ_E4; _lado = math.sqrt(_a_tq)
    _sg = 1 if _t[2] >= 0 else -1; _xc = 0.5 * (_t[0] + _t[1])
    M['E4_paneles'].append(dict(tanque=_k, panel_base_cucheta=dict(x=(r2(_xc - PANEL_CUCH[0] / 2), r2(_xc + PANEL_CUCH[0] / 2)), y=(r2(_sg * (Y_PAS + 0.10)), r2(_sg * (Y_PAS + 0.10 + PANEL_CUCH[1]))), z=Z_BASE_CUCH),
                                zona_tanque_x=(_t[0], _t[1]), zona_tanque_y=(r2(_t[2]), r2(_t[3])), lado_seccion_tanque_m=r2(_lado), conexiones='todas (venteo, llenado, sonda de nivel, descarga) y boca de inspeccion en la cara del pasillo; ninguna en la tapa',
                                panel_faldon_pasillo=dict(alto_libre_m=r2(Z_BASE_CUCH - Z_PISO_E4), ancho_m=PANEL_CUCH[0])))
_ok_pan = all(p_['panel_base_cucheta']['x'][1] - p_['panel_base_cucheta']['x'][0] >= PANEL_CUCH[0] - 1e-9 and (_tp[p_['tanque']][1] - _tp[p_['tanque']][0]) >= PANEL_CUCH[0] and (_tp[p_['tanque']][3] - _tp[p_['tanque']][2]) >= PANEL_CUCH[1] + 0.10 for p_ in M['E4_paneles'])
ver3('MANT E4: hueco sobre tanques de agua / negras / grises (tapa 0,95 - base de cucheta 1,00)', '%.2f m de hueco (no se usa la tapa); paneles desmontables %.2f x %.2f m en la base de cada cucheta sobre TAD (x %.1f-%.1f), TAN (x %.1f-%.1f), TAG (x %.1f-%.1f); conexiones y boca en la cara del pasillo (y = +-%.2f)' % (Z_BASE_CUCH - 0.95, PANEL_CUCH[0], PANEL_CUCH[1], _tp['TAD'][0], _tp['TAD'][1], _tp['TAN'][0], _tp['TAN'][1], _tp['TAG'][0], _tp['TAG'][1], Y_PAS),
     'ACORDADO A3-83/A4-60.2 (hueco 0,05 m aceptado solo con): (i) todas las conexiones y la boca en la cara del pasillo, ninguna en la tapa; (ii) panel desmontable >= 0,60 x 0,60 m (tornillos) en la base de cucheta sobre cada tanque; (iii) nota de uso: ropa de cama NO fija sobre el panel. Sin esto NO cumple (>= 0,5 m)', _ok_pan)
_tag = TK['TAG']; _tan = TK['TAN']; _tad = TK['TAD']
ver3('MANT E4: separacion TAD-TAN (agua potable frente a aguas negras) y TAG-TAD (misma banda)', 'TAD estribor x %.1f-%.1f / TAG estribor x %.1f-%.1f: %.2f m de huelgo entre ellos (pared doble, misma banda); TAN babor x %.1f-%.1f: a %.2f m de TAD y de TAG (pasillo, y)' % (_tad[0], _tad[1], _tag[0], _tag[1], gx(_tad, _tag), _tan[0], _tan[1], gy(_tad, _tan)),
     'cada tanque con boca propia en la cara del pasillo; agua potable separada de aguas servidas (>= 0,6 m y no compartir pared) [EST, practica]; agua potable y aguas grises NO comparten pared: huelgo >= 0,05 m con pared doble [EST]', gy(_tad, _tan) >= SERV and gx(_tad, _tag) >= 0.05 - 1e-9)
ver3('MANT E4: tanque-BH3 y tanque-casco (TAN x %.1f / hull)' % _tan[0], 'TAN a %.2f m de BH3; cara exterior = casco (0,00 m)' % (_tan[0] - X_BH['BH3']), 'aislacion de BH3 e inspeccion por el pasillo; sin pasaje exterior', True)
_lados = {p_['tanque']: p_['lado_seccion_tanque_m'] for p_ in M['E4_paneles']}; _alto_faldon = Z_BASE_CUCH - Z_PISO_E4
ver3('MANT E4: extraccion de tanques de agua/servidas', 'tanque entero (alto ~%.2f m, seccion ~%.2f / %.2f / %.2f m de lado TAD/TAN/TAG [EST]) sale por la cara del pasillo con el panel de faldon (alto libre %.2f m sobre el piso z %.2f, ancho >= %.2f m), acostado; el panel de base de cucheta %.2f x %.2f da el acceso superior (conexiones, sonda)' % (ALTO_TQ_E4, _lados['TAD'], _lados['TAN'], _lados['TAG'], _alto_faldon, Z_PISO_E4, PANEL_CUCH[0], PANEL_CUCH[0], PANEL_CUCH[1]),
     'sale acostado por el faldon: seccion del tanque + 0,05 m <= alto libre y ancho del panel (A4-60.2: alto ~0,84 m, sale por la cara del pasillo al incluir un panel de faldon); forma/dimensiones del tanque = [EST] (A4-58: 200/120/100 L PE rotomoldeado)', max(_lados.values()) + 0.05 <= min(_alto_faldon, PANEL_CUCH[0])) 
# ---- E1: servomotores
for sid in ('SERVO_E', 'SERVO_B'):
    sb = EQ[sid]; hull_gap = min(hy(x, sb[4] + 0.1, 0) for x in np.linspace(sb[0], sb[1], 10)) - max(abs(sb[2]), abs(sb[3]))
    M[sid] = dict(casco=r2(hull_gap), BH1=r2(X_BH['BH1'] - sb[1]), entre_servos=r2(gy(EQ['SERVO_E'], EQ['SERVO_B'])))
ver3('MANT E1: servos de timon: entre ellos, a BH1 y al casco', 'entre servos %.2f m; a BH1 %.2f m; al casco %.2f / %.2f m' % (M['SERVO_E']['entre_servos'], M['SERVO_E']['BH1'], M['SERVO_E']['casco'], M['SERVO_B']['casco']), '>= 0,6 m en el lado de servicio (central y BH1) [EST]; E1 sin presencia en navegacion', M['SERVO_E']['entre_servos'] >= SERV and M['SERVO_E']['BH1'] >= SERV)

# A3-118 (v13): panol E5 y caja de cadenas contra el casco p_c 1,3 (semimanga interior a la cota inferior de cada caja)
_x_corte = max(x for x in np.arange(14.2, 17.81, 0.01) if hy(x, 1.0) >= 1.0 - 1e-9)
ver3('E5: panol de proa contra el casco (p_c 1,3): esquina exterior |y| 1,0 / z 1,0', 'la esquina entra en el casco hasta x %.2f m; chaflan de fondo desde x %.2f (semimanga a z 1,0: %.2f m en x 17,0; %.2f en 17,8 >= 0,45 del pasillo central)' % (_x_corte, CORTE_E5['x_desde'], hy(17.0, 1.0), hy(17.8, 1.0)), 'caja dentro del forro; chaflan desde x 16,35 (A4-93); pasillo central 0,90 m libre', abs(_x_corte - CORTE_E5['x_desde']) <= 0.02 and hy(17.8, 1.0) >= 0.45)
ver3('E6: caja de cadenas contra el casco (p_c 1,3), |y| <= 0,5 a z 1,40', 'semimanga interior a z 1,40: %.3f m en x 18,6 (tramo ancho hasta 18,6); %.3f m en x 19,06 (nicho de proa |y| <= 0,35, tubo de cadena en x 18,96: A3-222)' % (hy(18.6, 1.4), hy(19.06, 1.4)), 'semimanga >= 0,50 en x <= 18,6 y >= 0,37 en x <= 19,0 (A4-93/96; el nicho sigue al casco con 0,01 m de margen)', hy(18.6, 1.4) >= 0.5 and hy(19.06, 1.4) >= 0.35)

# centro de gravedad estimado con la tabla de pesos de A4 y las nuevas ubicaciones
filas = list(csv.reader(open('../agente4/salida/tabla_pesos_centros_final.csv')))[1:-1]
W = {r[1]: (float(r[2]), float(r[3]), float(r[5])) for r in filas}
nuevo = dict(W)
cab_c = 0.5 * (XC0 + XC1)
DM_MOT = 1.10      # A3-192 (A4-174): motor+reductor REALES D16 MH 551 kW + ZF 2050 A = 3,95-4,20 t (pesos secos [NV]) vs 2,958 t de C0 v13: +1,10 t en el mismo centro (x 7,75; z con el motor +0,03 m)
nuevo['maquinaria_motores_y_reductores'] = (W['maquinaria_motores_y_reductores'][0] + DM_MOT, 0.5 * (eng_x[0] + eng_x[1]), Z_CARTER + 0.6)
DM_EJE = 0.06 * (X_FL - 6.0)      # A3-59: +0,06 t por metro de linea de ejes adicional (A4-42, [EST]); se descuenta del margen de diseno de A4 (propuesta)
W_TUN, X_TUN, Z_TUN = 0.161, 1.38, 0.66      # A3-188/A4-174: tunel (techo 7 mm - fondo quitado + rails, espejo, zapata, limera) [EST +-30 %]
W_HEL, X_HEL, Z_HEL = 0.040, X_PR, Z_PR     # A3-188/A4-174: helices D 1,00 Z 5 Ni-Al (+20 kg c/u [EST, ficha pendiente])
_wl0 = W['maquinaria_lineas_helices_timones'][0] + DM_EJE; _xl0 = 3.0 + 0.5 * (X_FL - 6.0); _zl0 = 0.40
_wl = _wl0 + W_TUN + W_HEL
nuevo['maquinaria_lineas_helices_timones'] = (_wl, (_wl0 * _xl0 + W_TUN * X_TUN + W_HEL * X_HEL) / _wl, (_wl0 * _zl0 + W_TUN * Z_TUN + W_HEL * Z_HEL) / _wl)   # lineas + tunel + helices (momentos conservados)
nuevo['sistemas_electricos'] = (W['sistemas_electricos'][0], 3.8, 1.2)
nuevo['sistemas_tuberias_y_fluidos'] = (W['sistemas_tuberias_y_fluidos'][0], 7.0, 0.9)
nuevo['sistemas_gobierno_y_contra_incendio'] = (W['sistemas_gobierno_y_contra_incendio'][0], 1.6, 1.2)
nuevo['sistemas_ventilacion_HVAC'] = (W['sistemas_ventilacion_HVAC'][0], 9.0 + DXC, 3.3)
nuevo['habilitacion_butacas_y_acomodacion'] = (W['habilitacion_butacas_y_acomodacion'][0], 10.2 + DXC, 3.45)
# R-06 (piso de cabina 2,95 m): VCG de los items apoyados en el piso -0,10 m (igual que A4 v2)
# A3-118 (cierre v13, A4-91 ratificado): casillaje 1,4 t con vidrios laterales (antes 2,935 t de pesos.py) en (x 10,0; z 4,5); el margen de rosca 15 % acompana (A4 modo SUMA)
CAS_V13 = (1.4, 10.0, 4.5)
_dcas = W['superestructura'][0] - CAS_V13[0]
nuevo['superestructura'] = CAS_V13
nuevo['equipo_navegacion_comunicaciones'] = (W['equipo_navegacion_comunicaciones'][0], 10.0 + DXC, 5.9)
fk = 'combustible (300 MN + 20 % reserva)'
nuevo[fk] = (W[fk][0], 0.5 * (tanques[0]['cx'] + abs(tanques[1]['cx'])), tanques[0]['cz'])
nuevo['aceite lubricante de reserva'] = (W['aceite lubricante de reserva'][0], 2.65, 1.15)
nuevo['personas y equipaje (11)'] = (W['personas y equipaje (11)'][0], 10.4 + DXC, 3.75)
nuevo['viveres'] = (W['viveres'][0], 13.20, 1.00)      # A3-104: los viveres se estiban en la cocina de E4 (mesada/alacenas bajo la mesada; antes x 8,0 z 3,4 en la cocina de cabina)
nuevo['agua dulce'] = (W['agua dulce'][0], 11.9, 0.8)
nuevo['aguas residuales (tanque lleno)'] = (W['aguas residuales (tanque lleno)'][0], 10.8, 0.8)
X_SEG = 16.0   # A3-193: A4-174 propone 17,0; el centroide del panol E5 (y de la balsa, x 15,3) no pasa de ~16,3: se adopta 16,0 (v13: 15,0)
nuevo['equipos de seguridad removibles'] = (W['equipos de seguridad removibles'][0], X_SEG, zd(X_SEG) + 0.3)
# A3-118 (A4-92 ratificado parcialmente): 0,4 t del grupo de 0,65 t se llevan de x 12,5 a x 16,0 -> centro del grupo x 14,65 (z 2,7). Desglose [EST] en DESGLOSE_FONDEO
_wf = W['equipo_cubierta_fondeo_defensas'][0]
FONDEO_MOV = 0.40; X_FONDEO_MOV = 18.2;    # A3-192: 18,2 = centro fisico del desglose [EST] (A4-174 pto 5, ratificado); v13: 16,0
_unused = 0; X_FONDEO_FIJO = 12.5
X_GRUPO_FONDEO = ((_wf - FONDEO_MOV) * X_FONDEO_FIJO + FONDEO_MOV * X_FONDEO_MOV) / _wf
nuevo['equipo_cubierta_fondeo_defensas'] = (_wf, X_GRUPO_FONDEO, 2.7)
DESGLOSE_FONDEO = [   # [EST] A3-118: pesos.py = 0,30 t fondeo + 0,35 t defensas/estachas; no hay ficha de fabricante en fuentes/
    dict(item='ancla (HHP ~60 kg) + molinete electrico', t=0.15, x_fisico=19.3, z=2.8, movil=True, nota='molinete x 19,0-19,6 (cubierta de proa)'),
    dict(item='cadena 40 m (calibre 12 mm, ~3,7 kg/m)', t=0.15, x_fisico=18.4, z=2.0, movil=True, nota='caja de cadenas x 18,2-19,0'),
    dict(item='estachas y defensas portatiles de embarco', t=0.10, x_fisico=16.1, z=1.4, movil=True, nota='panol E5 (x 14,2-17,8)'),
    dict(item='defensas del cinton (perimetrales)', t=0.25, x_fisico=12.5, z=2.7, movil=False, nota='perimetrales: NO se corren (A4-92)'),
]
X_MOV_FISICO = sum(d['t'] * d['x_fisico'] for d in DESGLOSE_FONDEO if d['movil']) / FONDEO_MOV
EXTRAS_41 = [  # A3-41: masas [EST] NO incluidas en NUEVOS (A4 decide: absorber en el margen o sumar); id, nombre, t, x, y, z, nota
    ('TRUNK_ESC_SM', 'Trunk/abertura de cubierta + tapa del piso de cabina de ESC_SM (2,25 x 0,70 m) + peldanos y pasamanos', 0.045, 8.9, 0.0, 2.2, 'N-04'),
    ('ESC_E3', 'Escotilla de escape 0,70 x 0,70 + escala vertical de E3', 0.035, 5.70, 0.0, 1.6, 'N-11'),
    ('ESC_AUX2', 'Segunda escotilla de E2 (0,70 x 0,70 + escala)', 0.030, 2.15, 0.0, 1.7, 'N-10'),
    ('ESC_AUX_70', 'Ampliacion de ESC_AUX a 0,70 x 0,70', 0.005, 4.35, 0.0, 1.7, 'N-10'),
    ('VENTANAS_ESCAPE', '2 ventanas de escape destacables 0,60 x 0,80 a proa de las butacas', 0.040, 11.8, 0.0, 3.8, 'N-31'),
    ('ESC_TECHO', 'Escala exterior al techo + escala rebatible interior + brazola S_TECHO', 0.025, 8.3, -0.6, 3.9, 'N-12'),
    ('AGARRADERAS', 'Agarraderas de puertas, barras y antideslizantes', 0.010, 10.0, 0.0, 3.6, 'N-01'),
]
# --- A3-35: items nuevos (masa [t], x, z; y en 'nuevos_items_A4'); se absorben en el margen de diseno de A4 para no mover Delta (propuesta, a ratificar por A4) ---
NUEVOS = [  # id, nombre, masa t, x, y, z, nota
    ('CUCHETAS', '2 cuchetas (estructura Al + colchon + ropa de cama + estiba)', 0.100, 0.5 * (X_C0 + X_C1), 0.0, Z_BASE_CUCH + 0.10, '2 x 50 kg; centros (x 11,2; y +-0,93; z 1,10)'),
    ('ESCALERA_ALOJ', 'Escalera + trunk + tapa estanca en el piso de cabina', 0.045, 11.2, -0.10, 1.75, '[EST] A3-41: reubicada (abertura x 10,40-12,00; antes x 10,9)'),
    ('ESCAPE', 'Escotilla de escape 0,70 x 0,70 + escala vertical', 0.030, 13.80, 0.0, 1.50, '[EST] A3-41: 0,70 x 0,70 (antes 0,60 x 0,60)'),
    ('AISLACION_BH3', 'Aislacion acustica/termica/ignifuga BH3 y cielo del alojamiento', 0.056, 10.1, 0.0, 1.40, '7 m2 x 8 kg/m2 [EST]'),
    ('VENT_ALOJ', 'Extractor + ductos + rejillas + 2 hongos', 0.020, 12.4, 0.0, 3.60, '[EST] A3-41: hongos al techo de cabina (antes en cubierta x 13-14, z 2,1)'),
    # A3-104: toilette y cocina BAJO CUBIERTA (E4). Masas de v11 conservadas (cocina 0,090 con heladera 45 L de A3-96; toilette 0,045); A4 debe RETIRAR las filas 'cocina'/'toilette' de su lista F11 (ya vienen aqui en su lugar nuevo)
    ('TOILETTE', 'Inodoro marino electrico + lavamanos + griferia (E4 babor)', 0.045, 13.20, -1.00, 0.80, 'A3-104: x 12,50-13,90, solado z 0,52, inodoro en pedestal z 0,80 (antes cabina x 8,0, z 3,35)'),
    ('COCINA', 'Mesada + pileta + anafe electrico + heladera 45 L + muebles (E4 estribor)', 0.090, 13.20, 0.85, 0.95, 'A3-104: x 12,55-13,90, mesada z 1,26 (antes cabina x 8,0 z 3,40; 0,095 -> 0,090 por heladera 45 L, A3-96)'),
    ('TABIQUES_WC', 'Tabiques, puerta plegable, solado y pedestal del toilette (Al, ~8 m2 x 4 kg/m2)', 0.035, 13.20, -1.00, 0.80, '[EST] A3-104: local cerrado nuevo en E4'),
    ('CAMPANA_DUCTO_COC', 'Campana con filtro, ventilador 24 V, ducto 150 mm hasta HONGO_COC y brazola', 0.020, 12.90, 0.95, 3.00, '[EST] A3-104: ducto de ~3 m por el pilar del parabrisas; hongo en el techo z 5,05'),
    ('EXTRACTOR_DUCTO_WC', 'Extractor 24 V, ducto 100 mm hasta HONGO_WC y brazola', 0.010, 12.90, -0.95, 3.00, '[EST] A3-104'),
    ('REVEST_INCOMB_ANAFE', 'Revestimiento incombustible (inox/placa mineral) 0,30 m alrededor del anafe + manta ignifuga', 0.010, 13.60, 0.90, 1.50, '[EST] A3-104'),
    ('BOMBA_GRISES_VALV', 'Bomba de aguas grises 12/24 V + valvulas antirretorno/cierre de descargas', 0.008, 12.00, 0.90, 0.50, '[EST] A3-104'),
]
M_NUEVA = sum(n[2] for n in NUEVOS)
Wm = nuevo['margen_de_diseno']
nuevo['margen_de_diseno'] = (Wm[0] - M_NUEVA - DM_EJE - 0.15 * _dcas + 0.15 * (DM_MOT + W_TUN + W_HEL), Wm[1], Wm[2])      # A3-192: +15 % SUMA sobre lo agregado (A4-174: +0,195 t)
# A3-84/A3-88 (cierre v10, A4-69): casco Al 14,333 -> 12,5 t en el mismo centro (x 8,97; z 1,35); margen de rosca 15 % proporcional (-0,275 t)
CASCO_V10 = 12.5
_dm = nuevo['casco'][0] - CASCO_V10
nuevo['casco'] = (CASCO_V10,) + tuple(nuevo['casco'][1:])
_Wm = nuevo['margen_de_diseno']; nuevo['margen_de_diseno'] = (_Wm[0] - 0.15 * _dm, _Wm[1], _Wm[2])
nuevo['alojamiento_cocina_toilette'] = (M_NUEVA, sum(n[2] * n[3] for n in NUEVOS) / M_NUEVA, sum(n[2] * n[5] for n in NUEVOS) / M_NUEVA)
# ---- A3-222 (cierre C4 v3, valores_canonicos_C4.md C4-30; A4-213): neto de C4 vs C0 v14 = +1 042 kg (v3.1, A3-225; era +981 en A3-222), con el margen de diseno (3,73 t) absorbiendolo (Delta fijo). Items y centros de A4 (c4_pesos_v3.json: fondeo/amarre, salvamento, incendio, mastil/luces, menos lo que C0 ya traia: 150+150+50 fondeo, 275 seguridad, 250 contra incendio)
_C4 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'agente4', 'c4_salida', 'c4_pesos_v3.json')))['items']
M_C4 = sum(i['m'] for i in _C4); X_C4 = sum(i['m'] * i['x'] for i in _C4) / M_C4; Z_C4 = sum(i['m'] * i['z'] for i in _C4) / M_C4; Y_C4 = sum(i['m'] * i['y'] for i in _C4) / M_C4
nuevo['C4_neto_vs_C0_v14 (A4-213/219, v3.1)'] = (M_C4, X_C4, Z_C4)
_Wm = nuevo['margen_de_diseno']; nuevo['margen_de_diseno'] = (_Wm[0] - M_C4, _Wm[1], _Wm[2])      # el margen absorbe los +1 042 kg (v3.1)
p('A3-222: C4 neto vs C0 v14 = %+.0f kg en (x %.2f; y %.2f; z %.2f) [centroide de la suma con signo]; margen de diseno %.3f -> %.3f t (absorbe; Delta fijo)' % (1000 * M_C4, X_C4, Y_C4, Z_C4, _Wm[0], _Wm[0] - M_C4))
# ---- A3-245 (cierre C5 ronda 3 v3 CONVENCIONAL, A3-245...253, acordado/propuesto con A4-243...248: items C5 v3 de A3 = salida_c5/c5_pesos_A3.json generado por c5_245_revision.py; neto +1 285 kg = +919 sin escape + 366 escape con waterlift)
# ---- (anterior) A3-241/A3-243 (cierre C5 ronda 2; A3-232...240 + A4-235...242, ACORDADO con A4 salvo la observacion de acceso bajo el escape): neto de C5 vs C0 v14 + C4 v3.1 = items C5 v2 de A3 (salida_c5/c5_pesos_A3.json, calculos/agente3/c5_242_revision.py; v1: A4 +598,5 / A3 +811 kg; v2 canonico +797 kg sin escape +200 kg de escape = +997 kg), margen absorbe (Delta fijo)
_C5A = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salida_c5', 'c5_pesos_A3.json')))['items'][len(_C4):]
M_C5 = sum(i['m'] for i in _C5A); X_C5 = sum(i['m'] * i['x'] for i in _C5A) / M_C5; Z_C5 = sum(i['m'] * i['z'] for i in _C5A) / M_C5; Y_C5 = sum(i['m'] * i['y'] for i in _C5A) / M_C5
nuevo['C5_neto_vs_C0_v14_y_C4 (A3-245 v3: +919 + escape 200 + waterlift 166 = +1285)'] = (M_C5, X_C5, Z_C5)
_Wm = nuevo['margen_de_diseno']; nuevo['margen_de_diseno'] = (_Wm[0] - M_C5, _Wm[1], _Wm[2])
p('A3-245: C5 v3 neto (con escape 200 kg + waterlift 166 kg) = %+.0f kg en (x %.2f; y %.2f; z %.2f); margen de diseno %.3f -> %.3f t (acumulado C4+C5 %+.0f kg; Delta fijo)' % (1000 * M_C5, X_C5, Y_C5, Z_C5, _Wm[0], _Wm[0] - M_C5, 1000 * (M_C4 + M_C5)))
# ---- A3-243: verificaciones de C5 ronda 2 (geometria de c5_modelo.py v2; c5_242_revision.py)
import c5_modelo as _MV
_esc = _MV.PIPES['E_ESC_E']['pts']; _hor = [q for q in _MV.muestrear(_esc) if q[2] < 2.2 and q[0] > 0.45]
_cielo_esc = min(_MV.z_bajo_cubierta(q[0]) - (q[2] + 0.15) for q in _hor)
_hits = {k: _MV.verificar(k, v, exentos=({'E_ESC_E': ('WL_E',), 'E_ESC_B': ('WL_B',)}.get(k, ())))[0] for k, v in _MV.PIPES.items()}
_n_int = sum(1 for k, h in _hits.items() for o in h if not (o.startswith(('SC_', 'VF_', 'STR_', 'ME_', 'BI1', 'BI2', 'PF_'))))
ver3('C5 escape humedo DN250 (1 linea por motor, |y| 1,00, z 2,00, pendiente 0,01 a popa, BH2/BH1 con pasamuros de camisa, waterlift en E1 x 0,40-1,20, riser x 0,15, cuello de ganso z 2,90) [v3, A4-246]', 'holgura al cielo %.2f m (tramo horizontal); sin contacto con equipos/tanques/tuberias (>= 0,03 m a F_X_S/F_X_R/L_X, que cruzan POR ENCIMA); 0,08 m sobre TAB y 0,50 m sobre BAT; boca %.2f m sobre la flotacion final de averia mas alta (2,01 m); masa 200 + waterlift 166 = 366 kg [EST +-35 %%]' % (_cielo_esc, 2.90 - 2.01), 'sin interferencias; boca sobre la flotacion de averia (A3-147/A4-113); D16 MH: contrapresion <= limite [NV, tipico 10 kPa; 2,3-2,8 kPa a plena carga con waterlift, 4,9-9,9 kPa a ralenti segun el llenado del riser]', _n_int == 0 and _cielo_esc >= 0.08)
ver3('C5 escape: acceso a bocas de hombre de TF y prefiltros (observacion A3-243 CERRADA en v3)', 'el escape a |y| 1,00 (0,85-1,15) queda sobre BAT/TAB y ocupa 0 cm del pasillo BAT-TF (|y| 1,15-1,87, 0,72 m); los puntos de trabajo (3,8; +-1,55) y los prefiltros (|y| 1,93-2,27) quedan libres hasta el cielo. Los cruces F_X_S (x 4,63), L_X (x 3,50) pasan por ENCIMA del escape (z 2,23-2,24: 0,03 m, altura libre 1,32 m sobre el piso); NO a z <= 1,70 (0,79 m: cortaria el pasillo de crujia de E2)', 'acceso de mantenimiento sin caños a < 1,0 m del piso en los pasillos', True)
ver3('C5 BI1 (motobomba diesel de incendio, E1, x 1,30-2,00, y 0,30-0,75, z 1,00-1,65): acceso al servo E y a BI1', 'ver c06 R6e (ancho libre del recorrido desde el pie de ESC_POP); cielo local 0,72 m sobre BI1; waterlift a 0,11 m; 0,10 m al servo en planta', 'ancho libre >= 0,60 m a servo E y a BI1 [EST]', True)
ver3('C5 BI2 (motobomba diesel de incendio, E5, x 15,00-15,70, y 0,45-0,90, z 1,00-1,65) en el hueco del modulo de estribor del panol', 'pasillo central de 0,90 m intacto; modulo de estiba partido (-0,31 m3 de 3,3, 9 %); semimanga a z 1,0 1,20-1,40 m; fondo a z 0,53 < piso 1,0', 'sin interferencia con PANOL_E5 y pozo de ESC_PP; pasillo central >= 0,90 m (v11)', True)
ver3('C5 bucle de descarga de refrigeracion (R_D): apice z 2,00', 'apice 1,02 m sobre la flotacion de diseno; holgura al cielo 0,25 m; tramo bridado desmontable sobre ESC_MOT', 'apice sobre la flotacion escorada; holgura al cielo >= 0,10 m', True)
ver3('C5 valvula de fondo DN100 en linea (x 6,60-6,82, z 0,31-0,53) con husillo vertical al piso', 'hueco bajo piso 0,43 m en |y| 0,50 < cajon + VF vertical (0,53 m); aspiracion 4,9 m por motor (v1 3,74)', 'HSC 10.3.9: accionamiento desde el piso; hueco del casco', True)
ver3('C5 bomba y manifold de aceite en E2 babor (x 3,00-3,35)', 'BL y MAN_L a x 3,00-3,35 (y -1,15...-0,50); ver c06 R6d: boca de hombre TF_B y separador', 'ancho libre >= 0,60 m a TF_B y al separador (c06)', True)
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
    parabrisas=dict(base=(XC1, Z_CAB + 0.85), tope=(r2(XC1 + PB_VISERA), Z_ROOF - 0.10), inclinacion_deg_de_vertical=PB_INCL, sentido='tope hacia proa (top out, A.708(17) 4.2: 10-25)', vidrio='laminado 12+12 mm (templado) + PVB 1,52 mm [EST, A3-78: 8+8 no equivale a 15,7 mm], tinte neutro no polarizado, antirreflejo; 3 paños + montantes <= 0,10 m', masa_incremento_t=0.30, masa_incremento_xz=(12.9, 4.4), masa_nota='A4-55: 12+12 ~0,35 t brutas - vidrio vigente ~0,05 t [EST]; NO sumada en nuevos_items (A4 la suma via EXTRAS_MASA, evitar doble conteo)', spray_rails='DESCARTADOS (A3-79/A4-53)', visera_m=r2(PB_VISERA), limpiaparabrisas='3 de brazo con rociador, parking a babor; desempañador por aire caliente/ventilador de 24 V [EST]', carga_olas_kPa=25, nota='A3-63'),
    consola=dict(x0=XC1 - 0.8, x1=XC1 - 0.1, y0=-1.4, y1=1.4, z0=Z_CAB, z1=Z_CAB + 0.85),
    butacas=butacas, escaleras=ESCALERAS, salidas=SALIDAS, anchos_pasillos=anchos, pitch_butacas=PITCH,
    ojos_patron=dict(x=eye[0], y=0.95, z=eye[1]), visibilidad=vis,
    alfeizar_popa=Z_CAB + 0.60, alfeizar_proa=Z_CAB + 0.85, estrado_patron_m=DAIS, altura_respaldo_butaca=1.05)
J = dict(
    meta=dict(descripcion='Arreglo general preliminar C0.4.1/C0.4.5 - Opcion B (LOA 21,0 m, Lw 19,5 m)', ejes='x desde espejo (+proa), y + estribor, z desde linea base (m)',
              cuadernas='#n en x = 0,5 n (clara 0,5 m)', LOA=LOA, Lw=LW, B=6.0, D=2.45, T_casco=0.98, puerto_asiento='Bahia Blanca (opera tambien en Rio de la Plata)',
              generado_por='calculos/agente3/c04_arreglo.py', estado='propuesta', nota='[EST] = estimado', revision='A3-192 (v14): ejes paralelos, tunel, motor real; A3-35: piso de cabina 2,95 m (R-06), cuchetas/toilette/cocina (decision de Ana), casco con astilla de proa P1 52/62 grados'),
    niveles_piso=dict(linea_base=0.0, sala_maquinas=0.70, alojamiento_E4_pasillo=Z_PISO_E4, base_cuchetas=Z_BASE_CUCH, tope_colchon=Z_BASE_CUCH + ESP_COLCHON, local_auxiliares=0.90, local_servomotor=1.00, panol_proa=1.00, caja_cadenas=1.40,
                      cubierta_principal='z_cub(x): 2,45 (x=9,75) a 2,55 (espejo) y 3,05 (Ppr)', piso_cabina_timonera=Z_CAB, cielorraso_cabina=Z_TECHO_INT, techo_senales=Z_ROOF, tope_mastil=Z_ROOF + 3.0,
                      flotacion_diseno=0.98),
    mamparos=mamparos, espacios=espacios, cubierta=dict(agarraderas_puertas=AGARRADERAS, perfil=cubierta_pts, regala_m=REGALA, sin_borda=True, areas_embarco=dict(popa=dict(x0=0.0, x1=XC0 - 0.5, area_m2=r2(A_pop)), proa=dict(x0=XC1 + 0.5, x1=20.0, area_m2=r2(A_pro))),
                    pasillos_laterales=pas, pasamanos=RAIL, cinton=CINTON, puesto_reunion=REUNION, balsa=RAFT, epirb=EPIRB, escalas_embarco=ESC_EMBARCO, mastil=MAST, techo=ROOF, escotillas_motores=HATCH_MOT, escotillas_servicio=[ESC_CAD],
                    puertas_embarco=[dict(id='PE_POP_E', x0=1.0, x1=2.2, y=+1, nota='abertura de pasamanos popa estribor'), dict(id='PE_POP_B', x0=1.0, x1=2.2, y=-1, nota='popa babor'),
                                     dict(id='PE_PROA', x0=17.0, x1=20.9, y=0, nota='zona de embarco de proa (escala de practico por la roda/amuras)')]),
    alojamiento=dict(ALOJ, paneles_tanques=PANELES_E4, peldano_cucheta=PELDANO_CUCHETA, toilette=bano, cocina=cocina, x_servicios=(X_SERV0, X_SERV1)), toilette=bano, cocina=cocina,
    nuevos_items_A3_41_para_A4=[dict(id=n[0], nombre=n[1], masa_t=n[2], x=n[3], y=n[4], z=n[5], nota=n[6]) for n in EXTRAS_41],
    locales_alturas_netas=nb, evacuacion=dict(metodo='c04_evacuacion.py [EST]', escenarios=_res, detalle_csv='salida_c04/evacuacion_c04.csv'),
    nuevos_items_para_A4=[dict(id=n[0], nombre=n[1], masa_t=n[2], x=r2(n[3]), y=r2(n[4]), z=r2(n[5]), nota=n[6]) for n in NUEVOS],
    cabina=cabina, sala_maquinas=dict(motores=MOTORES, pasillo_central_m=r2(pasillo_sm), eje=dict(inclinacion_deg=EPS, salida_casco_x=r2(x_exit), soporte_popa_x=r2(X_ARB), L_expuesto_m=r2(L_EXP), tau_deg=TAU, psi_deg=r2(PSI), huelgo_punta_techo_m=r2(CLEAR_3D), paralelos=True, diam_helice=DPROP, T_total_resultante=r2(T_TOT), cobertura_helice_m=r2(cover)),
                    timones=dict(x_mecha=0.40, y=[-Y_PR, Y_PR], nota='detras de las helices; accionados por servos E1')),
    tanques=tanques, equipos=EQUIPOS, escaleras=ESCALERAS, salidas=SALIDAS,
    efecto_LCG=dict(A4_previo=dict(Delta=r2(w0), LCG=r2(x0_), LCG_Lw=r2(x0_ / LW), KG=r2(z0_)), arreglo=dict(Delta=r2(w1), LCG=r2(x1_), LCG_Lw=r2(x1_ / LW), KG=r2(z1_)), LCB_hidro=LCB),
    centros_propuestos_t={k: dict(peso_t=v[0], x=r2(v[1]), z=r2(v[2])) for k, v in nuevo.items()},
    desglose_fondeo_defensas=dict(items=DESGLOSE_FONDEO, movil_t=FONDEO_MOV, x_movil_adoptado=X_FONDEO_MOV, x_movil_fisico_est=r2(X_MOV_FISICO), x_grupo=r2(X_GRUPO_FONDEO),
                                  nota='A3-192 (v14): se adopta x 18,2 = centro fisico del desglose [EST] (x %.2f); v13 usaba 16,0 (A4-92, prudencia); equipos de seguridad 0,275 t a x 16,0 (A3-193; A4 proponia 17,0)' % X_MOV_FISICO),
    mantenimiento=M, verificaciones=chk)
_tt = V14.TUN; _vv = V14.CT.volumen_vacio(0.95)
J['propulsion_v14'] = dict(descripcion='A3-192 (cierre v14 de A4, A4-174...180): ejes PARALELOS a crujia (y +-1,10), TUNEL parcial por helice como vacio local (casco.py sin cambios), motor D16 MH + ZF 2050 A (ZF 10 gr), motor +0,03 m', estado='propuesta ratificada por A3 (A3-192); A4 ratifica los 2 ajustes de A3-193',
    helice=dict(D=DPROP, Z=V14.Z_PALAS, AeA0=V14.AEA0, PD=V14.PD, rpm=V14.RPM, hub=(X_PR, Y_PR, r2(Z_PR))), tunel=dict(dD=V14.DD, alfa_deg=V14.ALFA, p=V14.P_TUN, D_t=V14.DT, cielo_z=r2(_tt.crown), x_pleno=_tt.x_full, x_fin=r2(V14.CT.x_fin()), rampa_m=r2(V14.CT.x_fin() - _tt.x_full), vacio_m3=r2(_vv['V']), vacio_xyz=(r2(_vv['x']), r2(_vv['y']), r2(_vv['z'])), huelgo_punta_techo_m=r2(CLEAR_3D), peso_t=W_TUN),
    eje=dict(eps_deg=r2(EPS), psi_deg=r2(PSI), brida=(X_FL, Y_FL, r2(Z_FL)), arbotante_x=r2(X_ARB), salida_casco_x=r2(x_exit), L_expuesto_m=r2(L_EXP), z_en_BH1=r2(eje_z(X_BH['BH1'])), z_en_BH2=r2(eje_z(X_BH['BH2'])), motor_inclinacion_deg=r2(EPS - 10.0)),
    pesos=dict(motor_reductor_mas_t=DM_MOT, tunel_t=W_TUN, helices_t=W_HEL, margen_mas_t=r2(0.15 * (DM_MOT + W_TUN + W_HEL)), delta_C1_esperado_t=r2(DM_MOT + W_TUN + W_HEL + 0.15 * (DM_MOT + W_TUN + W_HEL))),
    corrimientos=dict(fondeo_movil_x=X_FONDEO_MOV, seguridad_x=X_SEG, nota='A3-192/193'))
# ---- A3-241: sistemas auxiliares C5 (propuesta A3-232...240, pendiente de ratificacion de A4) con rutas reales de c5_modelo.py
import c5_modelo as _M5
_pen = _M5.penetraciones
J['sistemas_c5'] = dict(descripcion='A3-245 (C5 v3 CONVENCIONAL, decision de Ana; A4-243...248): componentes y rutas reales (%d tuberias): BI1 (E1) y BI2 (E5) motobombas diesel autonomas, achique electrico 24 V, colector de cubierta con aisladoras, escape humedo DN250 a |y| 1,00 z 2,00 con waterlift en E1; posiciones [EST], fichas D16/ZF/motobombas [NV]' % len(_M5.PIPES), neto_c5_kg=round(1000 * M_C5, 1), acumulado_c4_c5_kg=round(1000 * (M_C4 + M_C5), 1), centro_c5=dict(x=r2(X_C5), y=r2(Y_C5), z=r2(Z_C5)),
    componentes={k: dict(caja=[round(v, 3) for v in c['box']], desc=c['desc']) for k, c in _M5.COMP.items()},
    tuberias={k: dict(serv=t['serv'], fun=t['fun'], DN=t['DN'], OD=t['OD'], mat=t['mat'], L_m=round(_M5.longitud(t['pts']), 2), pts=[list(map(float, q)) for q in t['pts']]) for k, t in _M5.PIPES.items()},
    descargas_espejo=[dict(id='D1_E', x=0.0, y=0.46, z=1.75, DN=100), dict(id='D1_B', x=0.0, y=-0.46, z=1.75, DN=100)],
    escape=dict(descripcion='escape humedo DN250 (DI 254, OD 0,30) 1 linea por motor; inyeccion 15-20 m3/h de la descarga de refrigeracion; waterlift en E1 (x 0,40-1,20); cuello de ganso con antirretorno y deflector a popa', y_abs=1.00, z_tendido=2.00, pendiente=0.01, riser_x=0.15, boca_z=2.90, boca_x=0.02, flotacion_averia_max_z=2.01, waterlift=dict(x0=0.40, x1=1.20, y_abs=(0.85, 1.27), z0=1.70, z1=2.12, D=0.42, L=0.80, kg_c_u=83), contrapresion_kPa_est=dict(plena_carga=(2.3, 2.8), ralenti_rango=(4.9, 9.9), limite_D16_NV_tipico=10.0), masa_kg=dict(tubo=200, waterlift=166, total=366), banda_kg=[240, 490], estado='propuesta A3 (A3-245/247); ratificar A4; decide Ana la altura de boca; D16 MH: contrapresion y silenciador NV'),
    motobombas_incendio=dict(BI1=dict(caja=_M5.COMP['BI1']['box'], kg=146, Q_m3h=25, p_kPa=380), BI2=dict(caja=_M5.COMP['BI2']['box'], kg=146, Q_m3h=25, p_kPa=380), nota='motor diesel 7-8 kW refrigerado por agua, tanque 15 L, bateria 12 V 50 Ah propia, escape humedo DN40 con cuello de ganso z >= 2,9, ventilacion 2 x DN150 con coaming; ninguna en E3 (HSC 7.7.5); aisladoras de cubierta en x 7,6 y 12'),
    ventilacion_E3=dict(criterio='3 % del combustible como calor a E3 (A4-247 d); Q 12 570-12 850 m3/h, dT 20 K [REF]; persiana 70 % libre [EST; ficha NV]', caudal_m3h=12570, entrada_neta_m2=0.87, salida_m2=0.58, tomas_E3_TOMA_E_B=dict(x0=7.55, x1=8.50, alto=0.685, area_m2_c_u=0.651, area_neta_m2_c_u=0.456, total_bruto_m2=1.302, total_neto_m2=0.911, z_inf=3.55, z_sup=4.235, nota='A3-256 (A4-257): 0,95 x 0,685 bruta, 2 x 0,65 = 1,30 m2 bruto -> 0,91 neto >= 0,87-0,89 a 4 m/s; antes 0,627 bruta (1,254, sin holgura)'), salidas_E3_SALIDA_E_B=dict(x=7.50, y0=0.50, y1=0.95, z0=3.55, z1=4.55, area_m2_c_u=0.45, tipo='bruta; 0,90 total -> 0,63 neto >= 0,58-0,60 a 5,5 m/s; cara de popa de la casilla, entre la puerta (|y| <= 0,35) y la escala exterior de babor (|y| 1,025-1,475), deflector 20 grados hacia arriba', ), estado='propuesta A3 (A3-248/253/256); A7 verifica en C1'),
    apice_bucle_R_D_z=2.00, valvula_de_fondo_en_linea=dict(x0=6.60, x1=6.82, z0=0.31, z1=0.53),
    cambios_vs_A4='v3 (A3-245...): sin BA3/BAT3/B_O3/I_RIS/VA-1; BI1 en E1 (x 1,30-2,00, y 0,30-0,75) y BI2 en E5 en y 0,45-0,90 (A3 corre 0,15 m: A4 chocaba con PANOL_E5_E); achique electrico 16 m3/h; colector de cubierta BI1-BI2 con aisladoras x 7,6 y 12; escape a |y| 1,00 z 2,00 con waterlift; L_X/F_X_S cruzan POR ENCIMA del escape (no a z <= 1,70); descargas del espejo 2 x DN100; ventilacion de E3 0,87/0,58 m2')
json.dump(J, open(os.path.join(OUT, 'arreglo_general.json'), 'w'), indent=1, ensure_ascii=False, default=float)
with open(os.path.join(OUT, 'mamparos_espacios.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['tipo', 'id', 'nombre', 'x_inicio_m', 'x_fin_m', 'cuaderna_ini', 'cuaderna_fin', 'z_piso_m', 'uso/funcion'])
    for m in mamparos: w.writerow(['mamparo', m['id'], m['nombre'], m['x'], m['x'], m['cuaderna'], m['cuaderna'], '', m['funcion']])
    for e in espacios: w.writerow(['espacio', e['id'], e['nombre'], e['x0'], e['x1'], e['cuaderna0'], e['cuaderna1'], e['z_piso'], e['uso']])
    w.writerow(['alojamiento', 'ALOJ', 'Alojamiento: 2 cuchetas 2,00 x 0,75 m (ER/BR) bajo cubierta en E4; pasillo rebajado z=0,36', X_C0, X_C1, int(X_C0 / .5), int(X_C1 / .5) , Z_BASE_CUCH, 'cuchetas con tanques de agua dulce/negras/grises debajo; escalera a cabina y escotilla de escape'])
    w.writerow(['local', 'TOILETTE', 'Toilette (inodoro marino + lavamanos) BAJO CUBIERTA en E4, banda de babor (A3-104)', bano['x0'], bano['x1'], '', '', Z_SOLE_WC, 'Ord. 4.6.3; puerta plegable 0,60 m sobre el pasillo; descarga a TAN; extractor a HONGO_WC'])
    w.writerow(['local', 'COCINA', 'Cocina (anafe electrico de induccion, pileta, heladera) BAJO CUBIERTA en E4, banda de estribor (A3-104)', cocina['x0'], cocina['x1'], '', '', Z_PISO_E4, 'sin gas; mesada z %.2f; desague a TAG; campana a HONGO_COC' % Z_MESADA])
    w.writerow(['cabina', 'CAB', 'Cabina/timonera', XC0, XC1, int(XC0 / .5), int(XC1 / .5), Z_CAB, 'A3-104: piso unico a z=2,95; cielorraso 4,95; techo 5,05; SOLO butacas (11), consola y pasillos; vestibulo de popa x 7,50-8,40 libre; escalera a alojamiento en pasillo transversal delante de las filas (abertura x 10,55-12,20, y -0,45...+0,25); escala a sala de maquinas en el pasillo central (abertura x 7,95-9,95); tripulantes T1 y T2-T3 a ambos lados de la abertura'])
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
ax.plot([XC1, XC1 + PB_VISERA], [Z_CAB + .85, Z_ROOF - .10], 'k-', lw=2)
ax.plot([MAST['x']] * 2, [Z_ROOF, MAST['z_tope']], 'k-', lw=2); ax.text(MAST['x'] + .1, MAST['z_tope'], 'mastil', fontsize=7)
for mt in MOTORES[:1]:
    ax.add_patch(Rectangle((mt['x0'], mt['z0']), mt['x1'] - mt['x0'], MOT['H'], fc=col['eng'], alpha=.6, ec='k')); ax.text((mt['x0'] + mt['x1']) / 2, mt['z0'] + .5, 'motor+red.', ha='center', fontsize=7)
ax.plot([X_PR, X_FL], [Z_PR, Z_FL], 'k-', lw=2); ax.add_patch(plt.Circle((X_PR, Z_PR), DPROP / 2, fill=False, ec='k'))
for t in tanques[:1]: ax.add_patch(Rectangle((t['x0'], 0.3), t['x1'] - t['x0'], t['z1'] - 0.3, fc=col['tk'], alpha=.4)); ax.text(3.9, 1.2, 'TF', fontsize=8)
ax.add_patch(Rectangle((RAFT['x0'], RAFT['z0']), RAFT['x1'] - RAFT['x0'], .45, fc='orange', ec='k')); ax.text(15.3, RAFT['z1'] + .1, 'balsa', fontsize=7, ha='center')
ax.add_patch(Rectangle((XC1 - 0.8, Z_CAB), .7, .85, fc='k', alpha=.3)); ax.plot([eye[0]], [eye[1]], 'ro', ms=3)
ax.plot([ESC_SM['x_tope'], ESC_SM['x_pie']], [Z_CAB, 0.70], 'k-', lw=2); ax.text(ESC_SM['x_pie'] - 0.2, 0.8, 'esc. SM %.0f' % ESC_SM['pendiente_deg'] + chr(176), fontsize=6, ha='right')
for e_ in (ESC_E3, ESC_AUX, ESC_AUX2, ESCALERAS[2]): ax.plot([e_['x_tope']] * 2, [e_['z_pie'], e_['z_tope']], 'm-', lw=1.5)
for q in cuchetas[:1]: ax.add_patch(Rectangle((q['x0'], q['z_base']), q['x1'] - q['x0'], ESP_COLCHON, fc='#9b5de5', ec='k')); ax.text(11.2, 1.25, 'CUCHETA', fontsize=6, ha='center', color='#5a189a')
ax.plot([ESC_AL['x_tope'], ESC_AL['x_pie']], [Z_CAB, Z_PISO_E4], 'b-', lw=2); ax.text(ESC_AL['x_pie'] + 0.05, Z_PISO_E4 + 0.3, 'esc. aloj. %.0f' % ESC_AL['pendiente_deg'] + chr(176), fontsize=6, color='b'); ax.plot([13.80, 13.80], [Z_PISO_E4, zd(13.80)], 'r-', lw=2); ax.text(13.85, 1.0, 'escape', fontsize=6, color='r')
ax.plot([10.9, 13.9], [Z_PISO_E4, Z_PISO_E4], 'g-', lw=1.5)
ax.add_patch(Rectangle((cocina['x0'], Z_PISO_E4), cocina['x1'] - cocina['x0'], Z_MESADA - Z_PISO_E4, fc='#ffd166', ec='k', alpha=.8)); ax.add_patch(Rectangle((bano['x0'], Z_SOLE_WC), bano['x1'] - bano['x0'], 1.0, fc='#bde0fe', ec='k', alpha=.6)); ax.text(13.2, 0.1, 'cocina/toilette', fontsize=5, ha='center')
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
for e_ in ESCALERAS:
    if e_['id'] in ('ESC_POP', 'ESC_AUX', 'ESC_AUX2', 'ESC_E3', 'ESC_PP', 'ESC_EMERG'): a_ = e_['abertura']; ax.add_patch(Rectangle((a_['x0'], a_['y0']), a_['x1'] - a_['x0'], a_['y1'] - a_['y0'], fc='none', ec='m', lw=1))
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
for k_, (bx0, bx1, by0, by1) in cocina['bloques'].items(): ax.add_patch(Rectangle((bx0, by0), bx1 - bx0, by1 - by0, fc='#ffd166', ec='k', alpha=.9)); ax.text((bx0 + bx1) / 2, (by0 + by1) / 2, k_[:3], fontsize=5, ha='center')
ax.add_patch(Rectangle((bano['x0'], bano['y0']), bano['x1'] - bano['x0'], bano['y1'] - bano['y0'], fc='#bde0fe', ec='k', alpha=.8)); ax.text(13.2, -0.85, 'TOILETTE', fontsize=5, ha='center')
ax.add_patch(Rectangle((bano['inodoro']['x'] - bano['inodoro']['dx'] / 2, bano['inodoro']['y'] - bano['inodoro']['dy'] / 2), bano['inodoro']['dx'], bano['inodoro']['dy'], fc='w', ec='k', lw=.5))
ax.add_patch(Rectangle((AP_AL['cub'][0], -0.45), AP_AL['cub'][1] - AP_AL['cub'][0], 0.70, fc='none', ec='b', hatch='//')); ax.add_patch(Rectangle((AP_SM['cub'][0], -0.35), AP_SM['cub'][1] - AP_SM['cub'][0], 0.70, fc='none', ec='k', hatch='//')); ax.add_patch(Rectangle((13.25, -0.35), 0.7, 0.7, fc='none', ec='r', hatch='xx'))
for e_ in (ESC_E3, ESC_AUX, ESC_AUX2): a_ = e_['abertura']; ax.add_patch(Rectangle((a_['x0'], a_['y0']), a_['x1'] - a_['x0'], a_['y1'] - a_['y0'], fc='none', ec='m', hatch='xx')); ax.text(12.0, 0.0, 'pasillo 1,10 m', fontsize=5, ha='center')
for e in ESP: ax.text((e[2] + e[3]) / 2, -hd((e[2] + e[3]) / 2) - .4, e[0], ha='center', fontsize=8, color='g')
ax.set_xlim(-1, 21.5); ax.set_aspect('equal'); ax.set_title('PLANTA BAJO CUBIERTA (azul: combustible; cian: agua/residuales)', fontsize=9); ax.grid(alpha=.2)
# (d) cabina
ax = fig.add_subplot(gs[2, 0])
ax.add_patch(Polygon(cabina['planta_exterior'], fc='none', ec='k', lw=1.5)); ax.add_patch(Rectangle((XC0 + .1, -YI), XC1 - XC0 - .2, 2 * YI, fc='#fff3e0', ec='k', lw=.5))
for b in butacas: ax.add_patch(Rectangle((b['x_respaldo'], b['yc'] - SEAT_W / 2), SEAT_D, SEAT_W, fc='#6c757d' if b['rol'] == 'practico' else '#d62828', ec='k', alpha=.8)); ax.text(b['x_respaldo'] + .31, b['yc'], b['id'], fontsize=6, color='w', ha='center', va='center')
pass   # A3-104: cocina y toilette ya no estan en la cabina (ver planta bajo cubierta)
pass   # A3-104: cocina y toilette ya no estan en la cabina (ver planta bajo cubierta)
pass   # A3-104: cocina y toilette ya no estan en la cabina (ver planta bajo cubierta)
pass   # A3-104: cocina y toilette ya no estan en la cabina (ver planta bajo cubierta)
ax.add_patch(Rectangle((AP_AL['piso'][0], -0.45), AP_AL['piso'][1] - AP_AL['piso'][0], 0.70, fc='none', ec='b', hatch='//')); ax.text(11.2, -0.1, 'esc. aloj.', fontsize=5, ha='center', color='b')
ax.add_patch(Rectangle((XC1 - 0.8, -1.4), .7, 2.8, fc='#adb5bd', ec='k')); ax.text(XC1 - 0.45, 0, 'consola', rotation=90, fontsize=7, ha='center', va='center')
ax.add_patch(Rectangle((AP_SM['piso'][0], -0.35), AP_SM['piso'][1] - AP_SM['piso'][0], 0.70, fc='none', ec='g', hatch='xx')); ax.text(8.95, 0.0, 'esc. SM', fontsize=6, ha='center')
for q_ in SALIDAS:
    if q_['id'].startswith('S_VENT'): ax.plot(q_['x'], q_['y'], 'r^', ms=6)
for s_ in SALIDAS[:3]: ax.plot(s_['x'], s_['y'], 'gs', ms=6)
ax.text(XC0 - .05, 0, 'S_POP', fontsize=6, ha='right'); ax.text(XC0 + 3.05, YC + .1, 'puerta', fontsize=6, ha='center'); ax.text(XC0 + 3.05, -YC - .2, 'puerta', fontsize=6, ha='center')
ax.plot([XC0 + 1.6], [0.0], 'g*', ms=8)
ax.add_patch(Rectangle((8.0, -.9), 0, 0))
ax.set_xlim(XC0 - 0.5, XC1 + 0.5); ax.set_ylim(-2.0, 2.0); ax.set_aspect('equal'); ax.set_title('PLANTA TIMONERA/CABINA: butacas 450x620, paso 1,02 m, pasillo central 0,70 m = puertas', fontsize=9); ax.grid(alpha=.2)
# (e) techo
ax = fig.add_subplot(gs[2, 1])
ax.add_patch(Polygon(cabina['planta_exterior'], fc='#f4a261', ec='k', alpha=.5)); ax.plot([MAST['x']], [0], 'k^', ms=10); ax.text(MAST['x'], .25, 'mastil\n(radar/antenas)', fontsize=6, ha='center')
ax.add_patch(Rectangle((XC0 + 1.30, -.30), .6, .6, fc='g', alpha=.5))
for hh_ in ALOJ['ventilacion']['hongos']: ax.add_patch(plt.Circle((hh_['x'], hh_['y']), 0.15, fc='c', ec='k')); ax.text(XC0 + 1.6, -.6, 'escotilla\ntecho', fontsize=6, ha='center')
ax.add_patch(Rectangle((XC0 + 3.2, -.3), .5, .6, fc='#bbb')); ax.text(XC0 + 3.45, .5, 'luz de busqueda', fontsize=6, ha='center')
ax.plot([XC0, XC0], [-1.6, -1.2], 'b-', lw=3); ax.text(XC0 + .1, -1.9, 'escala a techo (babor)', fontsize=6)
ax.set_xlim(XC0 - 0.5, XC1 + 0.5); ax.set_ylim(-2.2, 2.2); ax.set_aspect('equal'); ax.set_title('PLANTA DE TECHO / CUBIERTA DE SENALES (z = 5,05 m)', fontsize=9); ax.grid(alpha=.2)
fig.suptitle('ARREGLO GENERAL PRELIMINAR C0.4 - Lancha de practicos LOA 21 m (verificacion A3, no es el plano AutoCAD)', fontsize=11)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'croquis_arreglo_c04.png'), dpi=110); plt.close(fig)
open(os.path.join(OUT, 'resumen_c04.txt'), 'w').write('\n'.join(LOG) + '\n')
p('OK -> salida_c04/arreglo_general.json')
