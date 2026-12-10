# -*- coding: utf-8 -*-
"""[VERSION 1, SUPERADA por c5_242_revision.py (A3-242): NO re-ejecutar, sobrescribiria c5_pesos_A3.json v2] c5_232_revision.py - A3 (C5): revision independiente de A4-224...234 (C5 sistemas auxiliares de maquinas) y generacion de pesos A3.
Recalcula SIN importar el codigo de A4 (solo lee su c5_pesos.json y los datos de arreglo); la geometria sale de c5_modelo.py.
Salidas (salida_c5/): c5_232_revision.txt, c5_rutas.csv, c5_penetraciones.csv, c5_pesos_A3.json, c5_items_A3.csv.
Reproducir: cd calculos/agente3 && python3 -I c5_232_revision.py          Sin regresiones (R2 n/a).
Etiquetas: [V-local] leido en el repo; [NV] no verificado; [EST] +-30 %; [REF] orden de magnitud."""
import os, sys, json, csv, math, io
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import c5_modelo as M
OUT = os.path.join(HERE, 'salida_c5'); os.makedirs(OUT, exist_ok=True)
A4D = os.path.join(HERE, '..', 'agente4')
buf = io.StringIO()
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); buf.write(s + '\n')
g = 9.80665; RHO_GO, NU_GO, RHO_SW, NU_SW = 850.0, 5.0e-6, 1025.0, 1.05e-6
area = lambda d: math.pi*d*d/4
def fD(Re, d, eps=0.045e-3): return 64/Re if Re < 2300 else 0.25/(math.log10(eps/(3.7*d)+5.74/Re**0.9))**2
def dp(Q, d, L, K, rho, nu, eps=0.045e-3):
    v = Q/area(d); Re = v*d/nu; return (fD(Re, d, eps)*L/d + K)*rho*v*v/2, v
fm = lambda x, n=2: f'{x:.{n}f}'.replace('.', ',')
P('== A3-232...: revision de C5 (A4-224...234) - recalculo independiente ==')
# ------------------------------------------------------------------ 1. COMBUSTIBLE
P('\n-- 1. COMBUSTIBLE (A4-224/225) --')
PB = 977.0; sfoc = 0.215
q_h = PB*sfoc/(RHO_GO/1000); lmn = q_h/21.0
P(f'  Consumo a 21 kn: {PB:.0f} kW x {sfoc} kg/kWh / {RHO_GO/1000:.2f} = {q_h:.1f} L/h = {lmn:.2f} L/MN (A4 11,80 incluye alternadores +0,28 %: {lmn*1.0028:.2f}) -> reproduce.')
V300 = 300*lmn*1.0028*1.2
P(f'  300 MN + 20 %: {V300:.0f} L vs 4 315 L utiles ({(4315/V300-1)*100:+.1f} %): autonomia {4315/(lmn*1.0028):.0f} MN totales / {4315/(lmn*1.0028)/1.2:.0f} con reserva 20 % [REF: el consumo viene de la propulsion Savitsky +-20-30 %]. Reproduce A4-224.')
Qs = 600/1000/3600; d = 0.018
for fac in (0.5, 1.0, 1.5): P(f'  v en Ø22x2 (DI 18) a {600*fac:.0f} L/h: {Qs*fac/area(d):.2f} m/s')
# depresion con la ruta real A3: vertical dentro del tanque (tapa 1,857 -> fondo 0,04) + ruta F_S + F_S2
Ltot = (1.857-0.04) + M.longitud(M.PIPES['F_S_E']['pts']) + M.longitud(M.PIPES['F_S2_E']['pts'])
dz = 1.45-0.04
dpl, v = dp(Qs, d, Ltot, 6*0.75+2*0.1+1.0, RHO_GO, NU_GO)
for nm, dpf in (('prefiltro limpio', 5e3), ('prefiltro sucio', 20e3)):
    tot = dpl + RHO_GO*g*dz + dpf
    P(f'  Depresion en la entrada del motor ({nm}) con la ruta A3 (L {Ltot:.1f} m incl. tubo en tanque, bomba del motor a z 1,45): linea {dpl/1e3:.1f} + elevacion {RHO_GO*g*dz/1e3:.1f} + filtro {dpf/1e3:.0f} = {tot/1e3:.1f} kPa = {tot/1e5:.2f} bar (A4: 0,18/0,33 con L 5 m, z 1,20). Limite del D16 [NV] -> la elevadora 24 V queda PREVISTA (masa contada), se instala si la ficha pide < 0,3 bar.')
rows = []
for k, v_ in M.PIPES.items():
    if v_['serv'] == 'COMB' and k.startswith('F_') and k not in ('F_LL_E', 'F_LL_B', 'F_V_E', 'F_V_B'): rows.append((k, M.longitud(v_['pts']), v_['OD']))
Lf = sum(r[1] for r in rows if r[2] < 0.025); Lf28 = sum(r[1] for r in rows if r[2] >= 0.025)
P(f'  Longitud real de tubo de combustible segun las rutas A3: Ø22 {Lf:.1f} m + Ø28 {Lf28:.1f} m (+ 4 flexibles de 1,0 m) = {Lf+Lf28:.1f} m vs 32 m de A4 (tubo + trasiego + manifold): A4 CONSERVADOR (+{(32/(Lf+Lf28)-1)*100:.0f} %); se conserva su masa (cubre ramales, bridas y repuestos).')
# calor del retorno: balance simple
Qret = (600-q_h/2)/3600*RHO_GO/1000
Qh = Qret*2.0*25
P(f'  Calor del retorno por motor: {Qret*3600:.0f} kg/h x 2,0 kJ/kgK x 25 K = {Qh:.1f} kW por tanque (A4 5,4 kW con q_mcr = 139,4 L/h; aqui q por motor a 21 kn). Con U x A del tanque (G ~ 3,0-3,6 kW/K [EST]) -> sobreelevacion ~{Qh*1000/3300:.1f} K; con 2 motores en un tanque ~{2*Qh*1000/3300:.1f} K: conclusion de A4 (sin enfriador, prohibida la alimentacion cruzada prolongada) CONFIRMADA como orden de magnitud [EST].')
# ------------------------------------------------------------------ 2. LLENADO / VENTEO
P('\n-- 2. LLENADO, VENTEO, SONDEO (A4-226) --')
P('  OBJECION 1 (posiciones): A4-226 pone las bocas de llenado en x 3,9 / |y| 2,75 y habla de cabeza de venteo "a z 3,87"; C1 ya tiene (A3-134 R2c, A4-105 (3), A4-112): llenado x 3,50 |y| 1,95 z 2,935 (brazola 0,45), venteo x 4,20 |y| 1,95 z 3,077 (brazola 0,60); thf libre 76,4-87,3 grados; asiento fijo 67,2/69,3 (A3). Se MANTIENEN: |y| 1,95 (<= 2,0 de A4-226) y sobre el tanque (y_int 1,87).')
Qf = 250/1000/60
zt, zv = 1.857, 3.077
for dv, nm in ((0.052, 'DN50 (DI 52)'), (0.066, 'DN65 (DI 66)')):
    Lv = (zv-zt) + 0.5 + 0.8        # vertical + gooseneck + tramo horizontal
    dpv, vv = dp(Qf, dv, Lv, 3*0.75+1.0+0.5, RHO_GO, NU_GO)
    pst = RHO_GO*g*(zv-zt)
    P(f'  Rebose a caudal pleno (250 L/min = {Qf*3600:.0f} m3/h; falla de la alarma de 95 %), venteo {nm}: v {vv:.2f} m/s, friccion+accesorios {dpv/1e3:.1f} kPa + estatica hasta la boca z {zv} = {pst/1e3:.1f} kPa -> {(dpv+pst)/1e3:.1f} kPa sobre la tapa = {(dpv+pst)/(RHO_GO*g):.2f} m de gasoil (A4, con boca z 3,87 y L 2,0: 16,8 kPa)')
# regla de C3 (3-2-2/9.1): h = max(tapa + 2/3 (z_vent - tapa); ...)
def h_regla(zvent, ztapa=1.857, zinf=0.2, zdeck=2.46, L=19.58):
    p1 = ztapa + 2/3*(zvent-ztapa); p2 = zinf + 2/3*(zdeck-zinf); p3 = ztapa + max(0.01*L+0.15, 0.46); return max(p1, p2, p3), (p1, p2, p3)
for zv_ in (2.93, 3.077):
    h, p = h_regla(zv_); P(f'  Regla ABS HSC 3-2-2/9.1 (como la aplica C3): z_vent {zv_} -> altura de proyecto {h:.3f} m (p1 {p[0]:.3f}, p2 {p[1]:.3f}, p3 {p[2]:.3f}) sobre la linea base')
dpv, _ = dp(Qf, 0.052, (zv-zt)+1.3, 3*0.75+1.5, RHO_GO, NU_GO)
H_over = zt + (dpv + RHO_GO*g*(zv-zt))/(RHO_GO*g)
H_reg = h_regla(3.077)[0]
P(f'  El rebose a caudal pleno equivale a una columna a z = {H_over:.2f} m (DN50) vs altura de proyecto de la regla (z_vent real 3,077) {H_reg:.2f} m: la regla (2/3) queda {H_over-H_reg:+.2f} m por debajo del caso de falla. Es el mismo criterio de A4 (caso de falla con alarma de 95 % y llenado limitado): se RATIFICA el criterio, no la cifra de 16,8 kPa (dependia de la boca a 3,87).')
for dv, nm, Qx in ((0.052, 'DN50', 125), (0.066, 'DN65', 250)):
    dpx, vx = dp(Qx/1000/60, dv, (zv-zt)+1.3, 3*0.75+1.5, RHO_GO, NU_GO)
    P(f'    variante: venteo {nm} a {Qx} L/min: {(dpx+RHO_GO*g*(zv-zt))/1e3:.1f} kPa = {(dpx+RHO_GO*g*(zv-zt))/(RHO_GO*g):.2f} m de gasoil sobre la tapa')
P('  PROPUESTA A3 (venteo): DN65 (area 1,6 x el llenado; ABS pide >= 1,25 x [NV: Parte 4 no leida]) para bajar la contrapresion; C3 (v14.2, no se rehace) debe confirmar que la presion de prueba de la regla cubre la columna de rebose (lista en `registro_cambios_v14.md` §9).')
for y_, z_ in ((1.95, 3.077), (1.95, 2.935), (2.75, 2.935)):
    P(f'    angulo simple (asiento 0, T 1,014): boca |y| {y_} z {z_} -> {math.degrees(math.atan((z_-1.014)/y_)):.1f} grados ; (C1 motor, asiento libre: 76,4-87,3 grados para las de A3-134)')
# ------------------------------------------------------------------ 3. REFRIGERACION
P('\n-- 3. REFRIGERACION (A4-227/228) --')
Pm = 551.0; Ef = Pm*sfoc*42700/3600
Qm = (0.40+0.25+0.03)*Pm
P(f'  Energia del combustible {Ef:.0f} kW; calor al mar {Qm:.0f} kW ({Qm/Ef*100:.0f} % del combustible; escape ~31 %, radiacion ~3 %: cierra {Pm+Qm+0.31*Ef+0.03*Ef:.0f} vs {Ef:.0f} kW) [EST +-25 %, ficha NV].')
Qnom = Qm/(RHO_SW*3.99*8); Qd = 1.25*Qnom
P(f'  Caudal: nominal {Qnom*3600:.1f} m3/h, diseno (+25 %) {Qd*3600:.1f} m3/h; v en DI 102: {Qd/area(0.102):.2f} m/s ; en DI 89: {Qd/area(0.089):.2f} ; en DI 76: {Qd/area(0.076):.2f}.')
Q_tot = Qd + 25/3600
P(f'  Con el achique de BA1/BA2 a la descarga DN100 (A3: ver 6): {Q_tot*3600:.1f} m3/h -> v {Q_tot/area(0.102):.2f} m/s (<= 3,0 de practica).')
Ra = M.longitud(M.PIPES['R_A_E']['pts']); Rd = M.longitud(M.PIPES['R_D_E']['pts'])
dpa, va = dp(Qd, 0.102, Ra, 1.5+0.15+2.0+3*0.5, RHO_SW, NU_SW); dpd, vd = dp(Qd, 0.102, Rd, 5*0.5+2.0, RHO_SW, NU_SW)
P(f'  Aspiracion con la ruta A3 (L {Ra:.1f} m, no 3,0): {dpa/(RHO_SW*g):.2f} m c.a. (A4 0,89); descarga (L {Rd:.1f} m): {dpd/(RHO_SW*g):.2f} m c.a. (A4 0,92) -> reproducen.')
z_hull = [M.z_fondo(6.35, y) for y in (0.15, 0.5)]
P(f'  Cajon de mar x 6,10-6,60, |y| 0,15-0,50: hueco bajo el piso z 0,70 = {0.70-z_hull[0]:.2f} m (y 0,15) a {0.70-z_hull[1]:.2f} m (y 0,50) [A4 dice >= 0,49: solo vale hasta |y| ~0,3]; rejilla 230 x 230 (50 % libre) -> {Qd/(0.23*0.23*0.5):.2f} m/s.')
P('  OBSERVACION 2 (estructura, para C3): el cajon interrumpe el longitudinal de fondo y = 0,30 en x 6,10-6,60 (A3 c3_171: longitudinales cada 0,30 m; varengas BU en x 6,0 y 7,0) -> marco de cajon soldado + refuerzo local [+8 kg, EST]; C3 no se rehace: queda en la lista de la seccion 9 del registro.')
P('  OBSERVACION 3 (colador/valvula): la valvula de fondo queda bajo el piso (vastago al piso, 10.3.9) y el colador de cesto SOBRE el piso; A4 lo ubica a x 6,28-6,50, |y| 0,40-0,62, y con A3 (mapa de circulacion c06) el paso al reductor (6,1; 1,1) queda 0,57 m < 0,60: A3 lo corre a x 6,38-6,62, |y| 0,39-0,54 (cuerpo compacto 0,24 x 0,15 [EST], contra el frente del motor x 6,50 con |y| < 0,55) y la manguera sube en x 6,50, |y| 0,46: paso 0,67 m (R6c cumple); NO se admiten mas objetos en el pasillo (BA4 y separador pasan a E2).')
P('  ACLARACION (x 0-3,0): "ninguna toma ni descarga en x 0-3,0" es correcto para el FONDO y COSTADO; los 3 pasacascos del espejo (x 0) estan 1,75-1,90 m sobre la quilla y 0,74-0,89 m sobre la flotacion en reposo, entre los tuneles (|y| 0,46 y 0,75 contra tuneles |y| 0,55-1,65) y no inyectan aire ni agua al flujo de las helices (z helice 0,23; cielo del tunel 0,77).')
# ------------------------------------------------------------------ 4. LUBRICACION
P('\n-- 4. LUBRICACION (A4-229) --')
vc, vf, vz = 50, 8, 20
P(f'  Primera carga {2*(vc+vf)+2*vz} L = {(2*(vc+vf)+2*vz)*0.88:.0f} kg; un recambio (motor + reductor) {vc+vz} L = {(vc+vz)/118.2*100:.0f} % de la reserva limpia 118,2 L; con filtros {vc+vz+vf} L = {(vc+vz+vf)/118.2*100:.0f} % del tanque sucio; ambos {2*(vc+vz)} L = {2*(vc+vz+vf)/118.2*100:.0f} % -> 2 tandas. Reproduce A4-229 (volumenes [EST]: ficha NV).')
P('  Ubicacion A3: bomba reversible 24 V + manifold de 5 valvulas a BABOR de E2 (x 2,85-3,50, y -0,78...-1,15; TAB esta a estribor): A4 los puso a x 4,8, z 1,0, que cae sobre BAT_E/BAT_B (x 4,2-5,2) y la escotilla ESC_AUX (x 4,8-5,5). Los tanques TAC_L (babor) y TAC_S (estribor) estan a x 3,55-4,15: la linea de aceite limpio queda corta (<= 1,0 m).')
# ------------------------------------------------------------------ 5. ACHIQUE
P('\n-- 5. ACHIQUE (A4-230) --')
d_c = 25+1.68*math.sqrt(19.58*(6.0+2.45))
P(f'  HSC 10.3.6: d = 25 + 1,68 sqrt(L (B+D)) = {d_c:.1f} mm -> DN50 (DI 50) [V-local]. Cada bomba debe poder dar 2 m/s en el colector: {area(0.050)*2*3600:.1f} m3/h (10.3.5) [V-local]. Parte C (naves de carga, <= 12 personas): 10.10.1 = 2 bombas a motor, una puede ser de propulsion [V-local]. Reproduce.')
Qb = 25/3600
dp50, v50 = dp(Qb, 0.050, 12.0, 10*0.5+2.0, RHO_SW, NU_SW)
P(f'  OBJECION 4 (DN50 con 25 m3/h): v = {v50:.2f} m/s; dp de aspiracion del colector DN50 (L 12 m): {dp50/1e3:.0f} kPa + elevacion 1,0 m ({RHO_SW*g/1e3:.0f} kPa) = {(dp50+RHO_SW*g)/1e3:.0f} kPa -> la bomba autocebante (aspiracion practica <= 60 kPa [EST]) NO entrega 25 m3/h por el colector DN50: se autolimita a ~{25*math.sqrt(max(0.1,(60e3-RHO_SW*g)/dp50)):.0f} m3/h (>= 14,1 m3/h exigido: CUMPLE 10.3.5); por la aspiracion de emergencia/mar DN65 SI da los 25 m3/h (v {Qb/area(0.066):.2f} m/s). No hace falta cambiar el colector; hay que rotular el caudal real de achique [REF].')
P('  OBJECION 5 (HSC 10.3.8, texto local): "aspiracion de sentina de emergencia ... conectada a la mayor bomba de accionamiento a motor disponible que NO sea una bomba de achique, una bomba de propulsion o una de aceite". A4 la conecta a BA1/BA2, que SON las bombas de achique. Propuesta A3: aspiracion de emergencia DN65 desde el pique aft de E3 (x 5,75) a una valvula de inyeccion de sentina en la aspiracion de la BOMBA DE REFRIGERACION de cada motor (51,5 m3/h, la mayor bomba a motor que no es de achique); valvula antirretorno + valvula de 3 vias [NV: el fabricante del D16 debe aceptar agua de sentina en la bomba de mar].')
P('  Descarga de BA1/BA2 (modo achique): A4 la lleva por un DN50 hasta el espejo (L ~9 m); A3 la une a la descarga de refrigeracion DN100 de cada banda aguas abajo del bucle (tramo B_D de 4,0 m, DN65 con retencion): la bomba solo funciona con su motor en marcha (la descarga de refrigeracion fluye). BA3 (E1) descarga por un DN65 propio al espejo (|y| 0,75, z 1,90). Total de pasacascos del espejo = 3 (2 x DN100 + 1 x DN65), IGUAL que A4 (2 x DN100 + 1 x DN50).')
P('  BA4 (membrana 1,2 m3/h) y separador 15 ppm: A4 los dejo en x 8,2-9,0, |y| 0,3-0,52, sobre el pie de ESC_SM (x 8,15; A3 exige "pie sin objetos laterales") y dentro del pasillo de 1,10 m: se PASAN a E2 babor contra BH1, FUERA de los pasos (BA4 x 2,05-2,35, |y| 1,32-1,60; separador x 2,05-2,45, |y| 1,65-2,05): en estribor chocaban con el paso hacia TF_E y en el centro-babor cerraban el paso de 0,35 m entre ellos y la bomba de aceite (c06: 0,36 m < 0,60). Aspira de E1/E2/E3 por los ramales y descarga a TSL (E3, x 7,2-7,8) por DN25 (L ~6 m).')
P('  Ubicacion de BA1/BA2: A4 x 7,2 (no dijo y). La toma de fuerza del D16 es del lado libre del cigueñal (frente del motor = x 9,0; el reductor esta a popa, x 6,5): se ubican a x 9,05-9,60, |y| 0,85-1,25 (hay 1,0 m entre motor y BH3) [NV: PTO del D16 MH].')
# ------------------------------------------------------------------ 6. INCENDIO
P('\n-- 6. INCENDIO (A4-232) --')
P('  OBJECION 6 (HSC 7.7.5.1-7.7.5.3, texto local): al menos 2 bombas de fuentes independientes, CADA UNA >= 25 m3/h y >= 2/3 de la de achique; 7.7.5.2: un incendio en cualquier compartimiento NO debe dejar fuera a todas; 7.7.5.3: valvulas aisladoras fuera del espacio de maquinas y, con ellas cerradas, todas las bocas (salvo las del propio local) alimentadas por una bomba fuera de ese local por tuberias que no lo atraviesen. A4: BA1 y BA2 estan ambas en E3 y BA3 es de 10 m3/h (< 25): con fuego en E3 quedaria una bomba de 10 m3/h = NO cumple 7.7.5.1/2.')
Ph = 25/3600*350e3; eta_b = 0.55
P(f'  Bomba de 25 m3/h a 350 kPa: P hidraulica {Ph:.0f} W; al eje (eta {eta_b}) {Ph/eta_b/1e3:.1f} kW; electrica con motor eta 0,85: {Ph/eta_b/0.85/1e3:.1f} kW = {Ph/eta_b/0.85/24:.0f} A a 24 V (A4: 216 A "inviable" desde el alternador/banco de 200 Ah).')
I_p = Ph/0.65/0.85/24; Ah = I_p*0.5
P(f'  Con una bomba mejor (eta 0,65): {Ph/0.65/0.85/1e3:.1f} kW = {I_p:.0f} A; 30 min = {Ah:.0f} Ah; banco dedicado 2 x 12 V 150 Ah en serie (24 V, 150 Ah nominales, ~{150*0.65:.0f} Ah utiles a 1,2 C [EST, Peukert]) -> cumple 30 min con margen 1,0x [criterio propio: la HSC no fija autonomia de la bomba]. Masa banco 2 x 42 kg + soporte/cables 15 kg = 99 kg; bomba + motor 35 kg; valvulas/tuberia 6 kg = 140 kg vs 18 kg de A4 (+122 kg).')
P('  PROPUESTA A3 (a decidir con Ana): BA3 = 25 m3/h a 350 kPa, ELECTRICA 24 V con banco dedicado en E1 (fuera de E3, fuente independiente: cumple 7.7.5.1-.2). Alternativas: (b) motobomba diesel independiente 5-6 kW (~90 kg + combustible; otro local a clasificar); (c) tomar los 4,4 kW de las 4 baterias de arranque de E2 (sin masa, pero resta reserva de 4.9.1). Se adopta (a) en los pesos por ser la opcion mas pesada y conservadora.')
P('  Colector (7.7.5.3): A4 lo tiende dentro de E3 (22 m desde x 7). A3: colector DN65 SOBRE CUBIERTA (estribor, y 2,45, z 2,60; 11,1 m desde x 2,3 hasta H2 x 13,4) con la subida de BA1/BA2 en x 9,55 y VA-1 (valvula aisladora sobre cubierta, accesible, fuera de E3) y la de BA3 en x 2,30; H3 (babor) por un ramal propio de BA3 (4,2 m). Con VA-1 cerrada (fuego en E3) BA3 alimenta H1, H2 y H3 sin pasar por E3. H1 (5,9; 1,9) y H2 (13,4; 1,9) quedan a 0,55 m del colector (ramal corto). Condiciones: canaleta/proteccion de media cana y rampa en el cruce de la puerta S_LAT_E (x 10,55) [la hoja abierta barre por encima: umbral 0,484 m]; [NV: Ord. 3/05 puede exigir otra cosa].')
P(f'  Chorro por hidrante 12,5 m3/h; boquilla {math.sqrt(12.5/3600/(0.97*math.sqrt(2*250e3/RHO_SW))*4/math.pi)*1000:.1f} mm a 250 kPa [practica]; manguera Ø38 15 m: dp = {dp(12.5/3600, 0.038, 15, 0.6, RHO_SW, NU_SW, 0.15e-3)[0]/1e3:.0f} kPa; colector DN65 {M.longitud(M.PIPES["I_COL_E"]["pts"])+M.longitud(M.PIPES["I_RIS"]["pts"]):.1f} m a 25 m3/h: dp = {dp(25/3600, 0.066, 14.0, 8*0.5+0.3+2.0, RHO_SW, NU_SW)[0]/1e3:.0f} kPa (v {25/3600/area(0.066):.2f} m/s) -> 350 kPa en bomba OK (A4: 350).')
# ------------------------------------------------------------------ 7. LASTRE
P('\n-- 7. LASTRE (A4-231) --')
dP = 0.12*1000*g/1000*(21*0.514444)/0.62
P(f'  +1 t = {0.12*1000*g/1000:.2f} kN de resistencia a 21 kn (R/Delta 0,12 [REF]) -> {dP:.0f} kW al freno ({dP/977*100:.1f} % de 977 kW). HSC 10.4.1/10.4.2 [V-local]: no se lleva lastre en tanques de combustible y el trasiego para compensar escora debe estar aislado de circuitos de lastre -> el trasiego A4-226 (bomba 24 V, valvulas propias) cumple. RATIFICO: no aplica lastre.')
# ------------------------------------------------------------------ 8. RUTAS
P('\n-- 8. TRAYECTORIAS REALES (c5_modelo.py): interferencias, holguras y penetraciones --')
rows = []; pen = []
for k, v in M.PIPES.items():
    h, cielo, casco = M.verificar(k, v); L_ = M.longitud(v['pts'])
    ext = {a: round(b, 3) for a, b in h.items()}
    rows.append([k, v['serv'], v['fun'], v['DN'], v['mat'], round(L_, 2), v['flujo'], ';'.join(f'{a}:{b}' for a, b in ext.items()), '' if cielo is None else round(cielo, 3), round(casco, 3)])
    for nm, y_, z_ in M.penetraciones(v): pen.append([k, v['serv'], v['DN'], nm, round(y_, 2), round(z_, 2)])
w = csv.writer(open(os.path.join(OUT, 'c5_rutas.csv'), 'w', newline='', encoding='utf-8')); w.writerow(['tuberia', 'servicio', 'funcion', 'DN', 'material', 'largo_m', 'flujo', 'contactos (solo conexiones propias)', 'holgura_cielo_m', 'holgura_casco_m']); w.writerows(rows)
w = csv.writer(open(os.path.join(OUT, 'c5_penetraciones.csv'), 'w', newline='', encoding='utf-8')); w.writerow(['tuberia', 'servicio', 'DN', 'mamparo', 'y_m', 'z_m']); w.writerows(pen)
P(f'  {len(M.PIPES)} tuberias modeladas; {sum(r[5] for r in rows):.0f} m en total. Interferencias contra equipos/tanques/columnas de escala/ejes/tuneles/bocas de hombre (margen 0,02 m): ' + ('; '.join(f'{r[0]}: {r[7]}' for r in rows if r[7]) or 'ninguna') + ' [solo los extremos que se conectan al cajon, a la valvula/colador y al motor]')
P('  Entre tuberias: ' + (str(M.pipe_pipe()) if M.pipe_pipe() else 'sin cruces ni contactos (separacion >= 0,015 m entre superficies).'))
for k in ('R_D_E', 'F_R_E', 'F_X_R', 'F_X_S', 'B_D_E'):
    h, cielo, casco = M.verificar(k, M.PIPES[k]); P(f'    {k}: holgura al cielo (cara inferior de viga, 0,15 m bajo cubierta) {cielo:.3f} m')
P('  Holgura minima al cielo = 0,05 m en la descarga DN100 (bucle z 2,20 a x 7,2: CAJON mas critico del arreglo): el bucle de refrigeracion queda en la ventana de ESC_MOT (x 5,3-7,5, y 0,45-1,75): TRAMO DESMONTABLE BRIDADO (se saca para izar el motor; el borde del parche es y 0,45 y la tuberia esta a y 0,46).')
Pn = {}
for r in pen: Pn.setdefault(r[3], []).append(f'{r[0]} DN{r[2]}')
for k_, v_ in Pn.items(): P(f'  Pasamamparos {k_}: {len(v_)} -> ' + ', '.join(v_))
P('  OBSERVACION 7 (escape de gases): el escape de los 2 motores no esta definido en C5 ni en C0 (E3_ESCAPE_GASES = FALTA en C1). Si baja por |y| 1,1 a z >= 1,5 hasta el espejo (A3-134) CHOCA con TAB (z hasta 1,80 en x 2,64-3,45, y 0,65-1,25) y compite con el corredor |y| 0,46 de la descarga: o TAB baja a z <= 1,3 o el escape sale por |y| 1,35-1,60 (sobre los TF? no: TF empieza a |y| 1,87) o se adopta ESCAPE HUMEDO (la descarga de refrigeracion DN100 mezclada con el escape: es la practica en motores de este porte). A ABIERTO para A4/A5 (no es parte de los 4 planos).')
# ------------------------------------------------------------------ 9. PESOS
P('\n-- 9. PESOS Y CENTROS (A4-233) --')
J4 = json.load(open(os.path.join(A4D, 'c5_salida', 'c5_pesos.json')))
items4 = J4['items']
c5_4 = [i for i in items4 if i['n'].startswith('C5:') or i['n'].startswith('C0: sistemas_tuberias') or i['n'].startswith('C4-15:')]
c4_only = [i for i in items4 if i not in c5_4]
m4 = sum(i['m'] for i in c5_4)
P(f'  A4: {len(c5_4)} partidas C5/neto = {m4*1000:+.1f} kg (A4-233: +599); C4 v3.1 en el json: {sum(i["m"] for i in c4_only)*1000:+.0f} kg (A4: +1 042). Reproduce.')
W0 = 34.405; XM, ZM = 8.78, 1.75
def efecto(its):
    m = sum(i['m'] for i in its)
    return m, sum(i['m']*(i['x']-XM) for i in its)/W0, sum(i['m']*(i['z']-ZM) for i in its)/W0, sum(i['m']*i['y'] for i in its)/W0
m_, dl, dk, dt = efecto(c5_4)
P(f'  Efecto del neto A4 (Delta fijo, margen centro x {XM}, z {ZM}; W {W0} t): dLCG {dl*100:+.2f} cm, dKG {dk*100:+.2f} cm, dTCG {dt*100:+.2f} cm [A4: LCG 8,226 -> 8,162 = -6,4 cm; KG 1,798 -> 1,793 = -0,5 cm]: {"coincide" if abs(dl*100+6.4) < 0.5 and abs(dk*100+0.5) < 0.3 else "REVISAR"}')
# --- version A3
def get(prefix):
    r = [i for i in c5_4 if i['n'].startswith(prefix)]; assert len(r) == 1, prefix; return r[0]
new = []
for i in c5_4:
    j = dict(i); n = j['n']
    if n.startswith('C5: 2 bombas PTO'): j.update(x=9.30, z=0.95, y=0.0, n=n + ' [A3: frente del motor x 9,3]')
    elif n.startswith('C5: electrobomba de emergencia 24 V 10 m3/h en E1'):
        j.update(n='C5-A3: BA3 electrobomba 25 m3/h 350 kPa 24 V (35 kg) + valvulas/tuberia (6 kg) en E1', m=0.041, x=1.70, y=0.57, z=1.18)
    elif n.startswith('C5: bomba de membrana de sentinas'): j.update(x=2.20, z=1.10, y=-1.46, n=n + ' [A3: E2 babor x 2,2 contra BH1, junto al separador]')
    elif n.startswith('C5: colector de incendio DN65'): j.update(m=i['m']+0.015, x=7.60, z=2.55, n='C5-A3: colector de incendio DN65 Al sobre cubierta (21,6 m con subidas y ramal de BA3) + agua + canaleta de proteccion (15 kg)')
    elif n.startswith('C5: 2 prefiltros'): j.update(x=5.32, z=1.20)
    elif n.startswith('C5: bomba de trasiego 24 V + filtro'): j.update(x=4.45, z=1.10, y=-1.58)
    elif n.startswith('C5: 2 selectores'): j.update(x=5.32, z=1.65)
    elif n.startswith('C5: bomba de trasiego 24 V reversible + bomba manual'): j.update(x=3.25, z=1.10, y=-0.95)
    new.append(j)
add = [dict(n='C5-A3: pasamamparos adicionales reales (BH1/BH2: 4 DN100, 4 DN50-65, 10 de Ø20) frente a los 6 de A4', m=0.012, x=3.8, y=0.0, z=1.5),
       dict(n='C5-A3: venteos DN65 en lugar de DN50 (2 x 1,9 m)', m=0.004, x=4.2, y=0.0, z=2.4),
       dict(n='C5-A3: banco dedicado BA3 2 x 12 V 150 Ah (2 x 42 kg) + soporte + cables 70 mm2 (15 kg)', m=0.099, x=1.70, y=0.57, z=1.58),
       dict(n='C5-A3: descarga de BA3 DN65 propia al espejo (retencion de cierre positivo + chapaleta + pasacasco) y ramales DN65 de BA1/BA2 a la descarga de refrigeracion (2 x 4 m)', m=0.028, x=3.0, y=0.0, z=1.7),
       dict(n='C5-A3: aspiracion de refrigeracion con ruta real (3,74 m en lugar de 3,0 m: +0,74 m x 2 de manguera DI 102 con agua)', m=0.017, x=7.70, y=0.0, z=0.50),
       dict(n='C5-A3: aspiracion de emergencia de E3 a la bomba de mar de cada motor (valvula de inyeccion + antirretorno + DN65)', m=0.006, x=6.0, y=0.0, z=0.60),
       dict(n='C5-A3: marco y refuerzo local de fondo de los 2 cajones de mar (interrumpen el longitudinal y 0,30)', m=0.008, x=6.35, y=0.0, z=0.30)]
neg4 = [i for i in new if i['m'] < 0]
c5_A3 = new + add
mA3, dlA, dkA, dtA = efecto(c5_A3)
P(f'  A3 ajusta {len(add)} partidas nuevas y reubica {len([1 for a, b in zip(c5_4, new) if a != b])} (ver c5_items_A3.csv): NETO A3 = {mA3*1000:+.0f} kg (A4 {m4*1000:+.0f}; diferencia {(mA3-m4)*1000:+.0f} kg: BA3 25 m3/h y banco +{(0.041+0.099-0.018)*1000:.0f}, achique/ramales +28, aspiracion +17, emergencia +6, cajones +8, colector de cubierta +15, pasamamparos +12, venteos DN65 +4) banda +-30 %: {mA3*700:+.0f}...{mA3*1300:+.0f} kg [EST]')
P(f'  Efecto del neto A3 con Delta fijo: dLCG {dlA*100:+.2f} cm, dKG {dkA*100:+.2f} cm, dTCG {dtA*100:+.2f} cm')
LCG4, KG4, TR4 = 8.2259, 1.7982, 7.9      # C4 v3.1 (C1 canonico): valores_finales
Mc4 = sum(i['m'] for i in c4_only)
Mtot = Mc4 + mA3
P(f'  Acumulado C4 v3.1 ({Mc4*1000:+.0f} kg) + C5 A3 ({mA3*1000:+.0f}) = {Mtot*1000:+.0f} kg = {Mtot/3.73*100:.0f} % del margen de 3,73 t; quedan {3.73-Mtot:.2f} t = {(3.73-Mtot)/24.88*100:.1f} % de la rosca sin margen 24,88 t (criterio interno 15 %: ya incumplido desde C4; A4 daba 8,4 %)')
P(f'  LCG C1 (aprox.) {LCG4:.3f} -> {LCG4+dlA:.3f} m ; KG {KG4:.4f} -> {KG4+dkA:.4f} m (valores finales: los recalcula el motor de C1, ver c5_232_k1k9.txt)')
json.dump(dict(masa_t=Mtot, neto_c5_t=mA3, neto_c5_A4_t=m4, dLCG=dlA, dKG=dkA, dTCG=dtA, items=c4_only + c5_A3), open(os.path.join(OUT, 'c5_pesos_A3.json'), 'w'), indent=1, ensure_ascii=False)
w = csv.writer(open(os.path.join(OUT, 'c5_items_A3.csv'), 'w', newline='', encoding='utf-8')); w.writerow(['partida', 'masa_kg', 'x', 'y', 'z']); [w.writerow([i['n'], round(i['m']*1000, 1), i['x'], i['y'], i['z']]) for i in c5_A3]
for g_, p_ in (('combustible', 'C5: tubo Ø22'), ):
    pass
open(os.path.join(OUT, 'c5_232_revision.txt'), 'w', encoding='utf-8').write(buf.getvalue())
