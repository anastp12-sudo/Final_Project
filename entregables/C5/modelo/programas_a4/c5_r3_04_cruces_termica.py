# -*- coding: utf-8 -*-
"""C5 ronda 3, 2da ronda (A4 revisa A3-246/247/248): cruces de cañerias POR ENCIMA del escape humedo aislado,
temperatura de superficie del escape, calentamiento del combustible a 0,03-0,05 m, contrapresion, pesos, BI2 y aberturas de E3.
Geometria: lectura de agente3/c5_modelo.py (SOLO LECTURA). Sin regresiones (R2 n/a). [EST] +-30 % salvo lo leido del modelo."""
import sys, os, math
sys.dont_write_bytecode = True
from c5_comun import *
H3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'agente3'); sys.path.insert(0, H3)
import c5_modelo as M
o = Out('c5_r3_04_cruces_termica.txt')
o('== C5 ronda 3, 2da ronda (A4): revision de A3-246/247/248 ==')
sig = 5.670e-8
# ---------------- 1. Temperatura de superficie del escape humedo aislado (DN250, camisa OD 0,30)
Di, t, ODc = 0.254, 0.003, 0.30
Dm = Di + 2*t                       # tubo 0,260
th = (ODc - Dm)/2                   # espesor de aislacion + camisa 0,020
o(f'\n-- 1. Superficie del escape humedo: tubo DI {Di*1000:.0f}, e {t*1000:.0f} mm; aislacion+camisa {th*1000:.0f} mm (OD {ODc:.2f}; modelo A3) --')
def Tsup(Tgas, Tamb, kfun, eps=0.3):
    Ts = Tamb + 0.3*(Tgas-Tamb)
    for _ in range(200):
        Tm = 0.5*(Tgas+Ts); k = kfun(Tm)
        Rins = math.log(ODc/Dm)/(2*math.pi*k)                 # K*m/W
        hr = eps*sig*4*(0.5*(Ts+Tamb)+273.15)**3; hc = 1.32*max(Ts-Tamb, 0.1)**0.25/ODc**0.25
        Rout = 1/((hr+hc)*math.pi*ODc)
        Ts_new = Tamb + (Tgas-Tamb)*Rout/(Rout+Rins)
        if abs(Ts_new-Ts) < 1e-4: break
        Ts = Ts_new
    q = (Tgas-Tamb)/(Rins+Rout)
    return Ts, q, Rins, Rout
k_lana = lambda Tm: 0.036 + 0.00018*(Tm-20)      # lana mineral/silicona-fibra [EST: ficha NV]
for Tamb in (40, 45, 50):
    Ts, q, Ri, Ro = Tsup(90, Tamb, k_lana)
    o(f'  Normal (gas+agua 90 C, ambiente E2 {Tamb} C): T superficie {Ts:.1f} C, perdida {q:.0f} W/m (R_ins {Ri:.2f}, R_ext {Ro:.2f} K m/W); en 3 m de E2: {3*q/1e3:.2f} kW por linea (despreciable frente a los 84 kW de E3).')
Ts_n, q_n, _, _ = Tsup(90, 50, k_lana)
Ts_f, q_f, _, _ = Tsup(500, 50, k_lana)
o(f'  FALLA de inyeccion de agua (gas seco {500} C [NV: D16, tras turbina], ambiente 50 C, regimen permanente): T superficie {Ts_f:.0f} C (k lana a T media), sin camisa estanca ni alarma. Limite tipico de superficie expuesta a combustible/aceite 220 C [NV: SOLAS II-2 / HSC, no esta en fuentes/] y autoignicion del gasoil ~225-250 C [NV]: margen {220-Ts_f:.0f} K. => alarma de temperatura/flujo en el codo-mezclador (practica estandar) y parada; con ella no se llega al regimen.')
# ---------------- 2. Calentamiento del combustible en la tuberia a distancia g de la superficie
o('\n-- 2. Cañeria de combustible Ø22 (inox) a distancia g de la superficie del escape --')
def Tpipe(Ts_hot, Tamb, g, OD_hot=0.30, OD_p=0.022, F_gain=None, eps_p=0.8, hc=6.0, plume=0.5):
    d = OD_hot/2 + g + OD_p/2
    al = math.asin((OD_hot/2)/d); Fp = F_gain if F_gain else math.sin(al)/math.pi     # cilindro pequeño ve un cilindro grande (valor medio)
    Ta = Tamb + plume*(Ts_hot-Tamb)*math.exp(-g/0.10)                 # aire local en la pluma [EST]
    T = Tamb
    for _ in range(300):
        qin = eps_p*sig*Fp*((Ts_hot+273.15)**4 - (T+273.15)**4) + hc*(Ta - T)
        qout = eps_p*sig*(1-Fp)*((T+273.15)**4 - (Tamb+273.15)**4)
        T += 0.02*(qin-qout)
    return T, Fp, Ta
for g in (0.03, 0.05):
    for lab, Th in (('normal', Ts_n), ('falla', Ts_f)):
        T, Fp, Ta = Tpipe(Th, 50, g)
        o(f'  g {g*1000:.0f} mm, escape {lab} (superficie {Th:.0f} C): pared del tubo QUIETA (motor parado/sin flujo) {T:.1f} C (F {Fp:.2f}, aire local {Ta:.1f} C); +{T-50:.1f} K sobre el ambiente.')
mdot = 600*0.84/1000/3600*1000/1000   # kg/s por motor [EST: 600 L/h; c5_01]
mdot = 600/3600*0.84; cp = 2000.0
Lc = 1.0
Tn = Tpipe(Ts_n, 50, 0.03)[0]
Qm = 8*0.022*math.pi*Lc*(Tn-50)  # cota alta del calor al tubo por metro de cruce
o(f'  Con flujo (600 L/h = {mdot*1000:.0f} g/s, cp 2000 J/kgK): aun suponiendo que TODO el calor absorbido por 1 m de cruce (<= {max(Qm,0):.1f} W) va al combustible, sube <= {max(Qm,0.001)/(mdot*cp):.3f} K. Despreciable.')
o(f'  Combustible en el tanque 44 C (hasta 62 C con 2 motores sobre 1 TF, C5-08) vs punto de inflamacion del gasoil > 60 C [V-local: HSC 7.5.6 >= 35 C; 60 C de C5-04]: el cruce no cambia la temperatura de la linea de suministro; la de retorno ya viene a ~44-62 C (la unica con T apreciable).')
# ---------------- 3. Geometria de los cruces sobre el escape (modelo A3) y holgura equilibrada
o('\n-- 3. Cruces POR ENCIMA del escape: holgura al escape aislado y al cielo; posicion equilibrada --')
cielo = {'L_X': (3.50, 2.335, 0.020, 2.186), 'F_X_S': (4.63, 2.323, 0.022, 2.198), 'F_X_R': (4.38, None, 0.022, None)}
for k in ('L_X', 'F_X_S'):
    x, cl, OD, top = cielo[k]
    libre = cl - top - OD
    z_eq = top + libre/2 + OD/2
    z_A3 = [p[2] for p in M.PIPES[k]['pts']][1] if k == 'F_X_S' else 2.23
    o(f'  {k} (x {x}): tope del escape {top:.3f}, cielo {cl:.3f}, OD {OD*1000:.0f} mm -> hueco libre {libre*1000:.0f} mm; A3 z {z_A3:.3f}: {1000*(z_A3-OD/2-top):.0f} mm al escape / {1000*(cl-z_A3-OD/2):.0f} mm al cielo; EQUILIBRADO z {z_eq:.3f}: {libre/2*1000:.0f} / {libre/2*1000:.0f} mm.')
o('  Altura libre bajo el caño sobre el piso de E2 (0,90): 2,229-0,90 = 1,33 m (A3) / 1,35 m (equilibrado; cielo 1,43): igual que v2 (1,28 m), ya aceptado en v2; la opcion de A4-246 (z 1,70) da 0,79 m: CORTA el pasillo (A3 tiene razon).')
# ---------------- 4. Contrapresion
o('\n-- 4. Contrapresion --')
rho = 101325/(287*(90+273.15)); Q = 0.936/rho*1.10; v = Q/area(0.254); q = 0.5*rho*v**2
o(f'  Gas {Q:.2f} m3/s en DN250: v {v:.1f} m/s, q {q:.0f} Pa. La ruta de las lineas de escape NO cambia con A3-246 (|y| 1,00, z 2,00; la cañeria cruza POR ENCIMA, no toca el tubo): sin cambio. Waterlift a |y| 1,06: desvio de 0,06 m (2 codos suaves, K ~0,2): +{0.2*q:.0f} Pa = +{0.2*q/1e3:.2f} kPa (plena carga 2,3-2,8 -> 2,4-2,9 kPa); ralenti sin cambio (4,9-9,9 kPa: columna del riser, sin margen demostrado; pedido a A2 sigue).')
# ---------------- 5. Pesos: A3 (por encima) vs A4-246 (z 1,70)
o('\n-- 5. Pesos de las cruces: A3 (por encima) vs A4 (bajo, z 1,70) --')
def mkg(OD, wt, DIq_L=None):
    Di_ = OD-2*wt; return math.pi/4*(OD**2-Di_**2)*7900 + math.pi/4*Di_**2*(840 if DIq_L is None else DIq_L)
def length(pts): return sum(math.dist(pts[i], pts[i+1]) for i in range(len(pts)-1))
tot = 0
for k, OD in (('F_X_S', 0.022), ('L_X', 0.020), ('L_TS', 0.020)):
    pts = M.PIPES[k]['pts']; L3 = length(pts)
    if k == 'F_X_S': alt = [(p[0], p[1], 1.70 if p[2] > 2.0 else p[2]) for p in pts]
    elif k == 'L_X':  alt = [(3.18, -0.64, 1.62), (3.18, -0.64, 1.70), (3.50, -0.64, 1.70), (3.50, 1.30, 1.70), (4.00, 1.30, 1.62), (6.20, 0.97, 1.62)]
    else: alt = [(3.50, 0.74, 1.70), (3.50, 0.74, 1.10), (3.56, 0.74, 1.10)]
    L4 = length(alt); m = mkg(OD, 0.002)
    o(f'  {k}: A3 {L3:.2f} m, alternativa A4 {L4:.2f} m, diferencia {L3-L4:+.2f} m x {m:.2f} kg/m = {(L3-L4)*m:+.2f} kg')
    tot += (L3-L4)*m
o(f'  Total A3 menos A4: {tot:+.1f} kg [EST +-30 %]: dentro de la banda; el neto C5 v3 +1 285 kg NO cambia (A3 reproduce +1 284,5; yo +1 284,6).')
o('  Condiciones de A4 (tramos continuos sin juntas, alarma de T en el mezclador, aislacion con camisa estanca): ya estan en las masas (escape +366 kg, camisa OD 0,30 del modelo); sin masa nueva.')
# ---------------- 6. BI2 en y 0,45-0,90 y modulo de estiba
o('\n-- 6. BI2 (A3-247): y 0,45-0,90 dentro de PANOL_E5_E partido --')
dy = 0.675 - 0.525; mBI2 = 146
o(f'  Centro de BI2 se corre de y 0,525 (A4) a 0,675 (A3): dTCG = {mBI2*dy/24880*100:.3f} cm [EST; rosca 24,88 t]: despreciable. dLCG/dKG 0.')
o('  Casco a z 1,0: semimanga 1,20-1,40 > 0,90 (A3) -> hueco lateral 0,30-0,50 m hasta el forro; fondo a |y| 0,75 z 0,53 vs piso 1,0: valvula de fondo DN65 en el piso, 0,45 m bajo el piso; calado de proyecto 0,98 m (sin helices; C0): la cresta del piso (z 1,0) queda ~0,02 m sobre la flotacion en reposo: altura de aspiracion estatica ~0-0,6 m (valvula a z ~0,55 -> bomba z 1,0 + eje) << 3 m [EST]; a 21 kn con el asiento (13 cm por popa, E5 a proa levanta) el agua queda mas baja: cebado autoaspirante verificado hasta 3 m (A4-243).')
o('  Estiba: -0,31 m3 de 3,3 m3 (-9 %), solo C0 de A3 (no hay requisito de volumen minimo de estiba en Ord. 4-17 que yo conozca [NV]): ACEPTO.')
# ---------------- 7. Aberturas de E3
o('\n-- 7. Aberturas de ventilacion de E3 (A3-248) --')
Qv = 12583/3600
for nm, A, vlim, n in (('entrada', 0.437*2, 4.0, 2), ('salida', 0.33*2, 6.0, 2)):
    o(f'  {nm}: {n} x {A/n:.3f} = {A:.3f} m2 -> v {Qv/A:.2f} m/s (limite {vlim} m/s, REF) {"OK" if Qv/A <= vlim*1.0005 else "supera"}')
o(f'  Entrada: 0,874 m2 vs 0,87 requeridos: margen {0.874/0.87*100-100:.1f} % (solo si 0,437 m2 es area LIBRE, no bruta). Rejilla/persiana con 70 % libre: 0,874 bruta -> {0.874*0.7:.3f} libre -> v {Qv/(0.874*0.7):.1f} m/s (> 4: orden de magnitud aun admisible, REF; pero rompe el criterio fijado en A4-247 d).')
o(f'  Salida: 0,66 m2 vs 0,58: con 70 % libre = {0.66*0.7:.2f} m2 -> v {Qv/(0.66*0.7):.1f} m/s (>6). Aire de combustion (5 510 m3/h) sale por el escape: salida minima 0,33 m2 (A3) -> con 70 % libre 0,46 m2 la cumple.')
o('  => A3 debe declarar si 0,437/0,33 m2 son NETAS; si son brutas con rejilla, subir a 0,62 m2 netos/bruta c/u de entrada (0,95 x 0,65) o aceptar 5,7 m/s [REF]. No bloquea C5 (A7 verifica con las aberturas de C1).')
o.close() if hasattr(o, 'close') else None
