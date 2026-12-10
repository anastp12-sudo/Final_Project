# -*- coding: utf-8 -*-
"""c5_242_revision.py - A3 (C5 ronda 2, A3-242...): revision independiente de A4-235...242 (escape humedo DN250, apice del bucle R_D,
VF en linea, bomba/manifold de aceite, neto canonico v2) y generacion de los pesos A3 v2 (salida_c5/c5_pesos_A3.json).
NO importa codigo de A4: lee solo su c5_pesos_v2.json (para comparar) y usa la geometria de c5_modelo.py (modelo de A3, ya con los cambios v2).
Salidas (salida_c5/): c5_242_revision.txt, c5_rutas.csv, c5_penetraciones.csv, c5_pesos_A3.json (v2), c5_items_A3.csv.
Base de pesos: salida_c5/v1_respaldo/c5_pesos_A3.json (v1 de A3: +811 kg); aqui se aplican los 5 cambios de A4-241 tras recalcular cada uno.
Reproducir: cd calculos/agente3 && PYTHONDONTWRITEBYTECODE=1 python3 -I c5_242_revision.py          Sin regresiones (R2 n/a).
Etiquetas: [V-local] leido en el repo; [NV] no verificado; [EST] +-30 %; [REF] orden de magnitud."""
import os, sys, json, csv, math, io
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import c5_modelo as M
OUT = os.path.join(HERE, 'salida_c5')
A4D = os.path.join(HERE, '..', 'agente4', 'c5_salida')
buf = io.StringIO()
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); buf.write(s + '\n')
g = 9.80665; RHO_SW = 1025.0
area = lambda d: math.pi*d*d/4
P('== A3-242: revision de C5 ronda 2 (A4-235...242) - recalculo independiente ==')

# ---------------------------------------------------------------- 1. ESCAPE HUMEDO
P('\n-- 1. ESCAPE DE GASES HUMEDO DN250 (A4-240) --')
Pm, sfoc, Hu = 551.0, 0.215, 42700.0                         # kW al eje por motor, kg/kWh, kJ/kg
mf = Pm*sfoc/3600                                             # kg/s de gasoil
aire = 0.903                                                  # [EST] aire de C5-27 (A4); ficha del D16 [NV]
mg = aire + mf
Qfuel = mf*Hu
Qesc = 0.31*Qfuel                                             # ~31 % del combustible al escape [EST] (A4, balance C5-21)
cp_g = 1.10                                                   # kJ/kgK gases de motor diesel ~500 C [EST]
T0 = 500.0 - Qesc/(mg*cp_g)*0                                # T turbina = 500 C [EST, NV]
P(f'  Combustible {mf*3600:.1f} kg/h = {mf:.4f} kg/s ({Qfuel:.0f} kW); gases {mg:.3f} kg/s por motor al MCR (aire {aire} [EST] + gasoil). Calor al escape 31 % = {Qesc:.0f} kW (A4: 435) -> reproduce.')
Qq = mg*cp_g*(500-90)
P(f'  Enfriar de 500 a 90 C: {Qq:.0f} kW (A4 422). Agua minima solo calentando 25 -> 80 C: {Qq/(4.0*55):.2f} kg/s = {Qq/(4.0*55)/1.025*3.6:.1f} m3/h (A4 6,6): sin vaporizacion; con vaporizacion parcial menos. Se inyectan 15-20 m3/h (la bomba del motor da 51,5 m3/h: 29-39 %).')
Tm = 363.15; rho_g = 101325*0.0290/(8.314*Tm); Qv = mg/rho_g
P(f'  Gas mezclado a 90 C: rho {rho_g:.3f} kg/m3 (aire), caudal {Qv:.2f} m3/s [A4 1,06 incluye vapor de agua evaporado; +10 %].')
def bp(DI, Qv, Lt, K, h_riser, fill, Qw=17.5/3600, rho_g=rho_g, mu_g=2.0e-5):
    A = area(DI); v = Qv/A; q = rho_g*v*v/2
    Re = rho_g*v*DI/mu_g; f = 0.25/(math.log10(0.0003/(3.7*DI)+5.74/Re**0.9))**2
    dpg = f*Lt/DI*q                                           # friccion de gas solo
    vL = Qw/A; ReL = vL*DI/1.0e-6; fL = 0.316/ReL**0.25; dpl = fL*Lt/DI*RHO_SW*vL*vL/2
    X = math.sqrt(dpl/dpg); phi2 = 1 + 20*X + X*X             # Lockhart-Martinelli turbulento-turbulento (C = 20)
    fr = dpg*phi2; acc = K*q
    est = fill*RHO_SW*g*h_riser
    return v, q, fr, acc, est, X
Lt = 6.35 + 0.95 + 1.2                                        # tendido + riser + cuello de ganso [m] (ruta c5_modelo: 7,6 m + tramo vertical)
Kacc = 6.1
P('  Contrapresion [EST +-40 %]: friccion bifasica (Lockhart-Martinelli, C=20) + accesorios (K 6,1: codos, mezclador, cuello de ganso con antirretorno, boca) + columna de agua en el riser (0,95 m):')
res = {}
for DN, DI in (('DN200', 0.203), ('DN250', 0.254)):
    v, q, fr, acc, est, X = bp(DI, Qv, Lt, Kacc, 0.95, 0.02)
    full = (fr + acc*1.0 + est)/1e3
    P(f'    {DN} plena carga: v {v:.1f} m/s, q {q:.0f} Pa, X {X:.2f}; friccion {fr/1e3:.2f} + accesorios {acc/1e3:.2f} + columna (2 % de agua) {est/1e3:.2f} = {full:.1f} kPa')
    # ralenti: gas 1/10, agua 1/10 -> friccion ~0, columna hasta llenar
    vi, qi, fri, acci, esti, Xi = bp(DI, Qv/10, Lt, Kacc, 0.95, 0.50, Qw=1.75/3600)
    vi2, qi2, fri2, acci2, esti2, Xi2 = bp(DI, Qv/10, Lt, Kacc, 0.95, 1.00, Qw=1.75/3600)
    r50 = (fri+acci+esti)/1e3; r100 = (fri2+acci2+esti2)/1e3
    P(f'    {DN} ralenti (gas y agua 1/10): v {vi:.1f} m/s; con 50 % del riser lleno (A4) {r50:.1f} kPa; COTA SUPERIOR con riser 100 % lleno {r100:.1f} kPa (rho g h = {RHO_SW*g*0.95/1e3:.1f} kPa)')
    res[DN] = (full, r50, r100)
P(f'  Lectura: A4 da DN250 2,1 / 6,7 kPa y DN200 5,1 / 9,7 (plena carga / ralenti). A3: DN250 {res["DN250"][0]:.1f} / {res["DN250"][1]:.1f} y DN200 {res["DN200"][0]:.1f} / {res["DN200"][1]:.1f}: la plena carga REPRODUCE dentro de +-40 % [EST]; a ralenti A4 suma una friccion de 4,8 kPa que con 1/10 del caudal de gas no existe (A3: solo columna de agua), de modo que a ralenti ambos diametros dan lo mismo y lo decide el llenado del riser (50 % es un supuesto; cota fisica = columna completa {RHO_SW*g*0.95/1e3:.1f} kPa + perdidas ~ 10 kPa = el limite TIPICO [NV] del D16: no hay margen demostrado a ralenti). Se RATIFICA DN250 (a plena carga 1,8-2,1 contra 4,6-5,1 kPa de DN200) y se agrega la condicion: confirmar con la guia del D16 (contrapresion maxima, inyeccion a ralenti, antirretorno/silenciador). El salto de 0,95 m no se puede reducir: la boca se fija en z 2,90 por la flotacion final de averia (1,72-2,01 m, A3-147/A4-113).')
P(f'  Altura de boca: z 2,90 = {2.90-0.98:.2f} m sobre la flotacion de diseno 0,98 y {2.90-2.01:.2f} m sobre la flotacion de averia final mas alta (2,01 m, T_LL): RATIFICADO (la decision de altura es de Ana; A4 la deja abierta).')
# masa
parts = dict(tubo=74, codos_mezcla=24, cuellos=28, pasamuros=16, soportes=20, derivaciones_DN50=15)
sm = sum(parts.values())
P(f'  Masa del escape (2 lineas): {" + ".join(f"{k} {v}" for k, v in parts.items())} = {sm} kg (A4 escribe 189: la suma correcta es {sm}; error aritmetico de 12 kg, inocuo). Longitud modelada {sum(M.longitud(M.PIPES[f"E_ESC_{n}"]["pts"]) for n in "EB"):.1f} m de DN250: {74/sum(M.longitud(M.PIPES[f"E_ESC_{n}"]["pts"]) for n in "EB"):.1f} kg/m = solo manguera de silicona reforzada (4-5,5 kg/m); con chapa inox 316L de 1,5 mm serian {math.pi*0.254*0.0015*8000:.1f} kg/m x {sum(M.longitud(M.PIPES[f"E_ESC_{n}"]["pts"]) for n in "EB"):.1f} m = {math.pi*0.254*0.0015*8000*sum(M.longitud(M.PIPES[f"E_ESC_{n}"]["pts"]) for n in "EB"):.0f} kg de tubo. Agua retenida en las bases de riser (al parar): ~{2*0.3*area(0.254)*1025:.0f} kg. Se ADOPTA 200 kg = {sm} + ~23 kg de agua retenida y holgura, banda 130-270 kg [EST +-35 %] (A3-147: 200-300 kg; +40 kg por linea si el D16 exige silenciador [NV]). Posicion: x 3,3, z 2,05 (A4); recalculo de centroide por partes x {(74*3.3+24*6.6+28*0.15+16*3.75+20*3.3+15*6.8)/sm:.2f}, z {(74*1.95+24*2.0+28*2.75+16*1.95+20*2.0+15*1.5)/sm:.2f}: dif. < 0,35 m = {200*0.35/34405*100:.2f} cm de LCG (despreciable).')

# ---------------------------------------------------------------- 2. GEOMETRIA (modelo v2)
P('\n-- 2. INTERFERENCIAS Y HOLGURAS CON EL MODELO v2 (c5_modelo.py: 34 tuberias, escape incluido) --')
rows = []; pen = []
for k, v in M.PIPES.items():
    h, cielo, casco = M.verificar(k, v); L_ = M.longitud(v['pts'])
    ext = {a: round(b, 3) for a, b in h.items()}
    rows.append([k, v['serv'], v['fun'], v['DN'], v['mat'], round(L_, 2), v['flujo'], ';'.join(f'{a}:{b}' for a, b in ext.items()), '' if cielo is None else round(cielo, 3), round(casco, 3)])
    for nm, y_, z_ in M.penetraciones(v): pen.append([k, v['serv'], v['DN'], nm, round(y_, 2), round(z_, 2)])
w = csv.writer(open(os.path.join(OUT, 'c5_rutas.csv'), 'w', newline='', encoding='utf-8')); w.writerow(['tuberia', 'servicio', 'funcion', 'DN', 'material', 'largo_m', 'flujo', 'contactos (solo conexiones propias)', 'holgura_cielo_m (incluye subidas que atraviesan cubierta)', 'holgura_casco_m']); w.writerows(rows)
w = csv.writer(open(os.path.join(OUT, 'c5_penetraciones.csv'), 'w', newline='', encoding='utf-8')); w.writerow(['tuberia', 'servicio', 'DN', 'mamparo', 'y_m', 'z_m']); w.writerows(pen)
P(f'  {len(M.PIPES)} tuberias, {sum(r[5] for r in rows):.1f} m (v1: 32 tuberias, 104 m). Contactos (solo los extremos que se conectan a cajon, VF, colador, motor, bomba): ' + '; '.join(f'{r[0]}: {r[7]}' for r in rows if r[7]))
pp = M.pipe_pipe()
P('  Entre tuberias (separacion de superficies >= 0,015 m): ' + (str(pp) if pp else 'sin contactos'))
# escape: holguras horizontales
for n in 'EB':
    pts = M.PIPES[f'E_ESC_{n}']['pts']; r = 0.15
    hor = [p for p in M.muestrear(pts) if p[2] < 2.2 and p[0] > 0.45]
    cielo = min(M.z_bajo_cubierta(p[0]) - (p[2]+r) for p in hor)
    gaps = []
    S = M.muestrear(pts, 0.04)
    for k, v in M.PIPES.items():
        if k.startswith('E_ESC'): continue
        best = min(math.dist(p, q) for p in S[3:-3] for q in M.muestrear(v['pts'], 0.04)[3:-3])
        gaps.append((best - r - v['OD']/2, k))
    gaps.sort()
    P(f'  E_ESC_{n} (|y| 1,40, z 1,95..2,02 con pendiente 0,01): holgura al cielo en el tramo horizontal {cielo:.3f} m (A4 0,211 a z 1,95 plano; el extremo del motor queda 0,07 m mas alto por la pendiente); a otras tuberias: ' + ', '.join(f'{k} {d:.3f}' for d, k in gaps[:4]) + ' m')
P('  I_BA3E / I_BA3B subidos a z 2,25 (cielo local 2,35-2,38): holgura tuberia-cielo ' + ', '.join(f'{k} {M.z_bajo_cubierta(1.95)-(2.25+M.PIPES[k]["OD"]/2):.3f}' for k in ('I_BA3E', 'I_BA3B')) + ' m; sobre el escape (cara superior z 2,10): ' + f'{2.25-M.PIPES["I_BA3E"]["OD"]/2-2.10:.3f} m (A4: era 0,035/0,0 con z 2,10) -> ACEPTADO.')
P('  F_T corrido de |y| 1,58 a 1,66 (BT x 4,25-4,62, |y| 1,44-1,72: sigue dentro de la huella de la bomba): holgura al escape babor ' + f'{1.66-0.014-1.55:.3f} m (A4: 0,017) -> ACEPTADO.')
P('  Pasamamparos (con el escape): ' + '; '.join(f'{nm}: {sum(1 for r in pen if r[3] == nm)}' for nm in ('BH1', 'BH2', 'BH3')) + ' (el escape agrega 2 en BH1 y 2 en BH2, Ø0,30 con camisa, ya contados en los 16 kg de pasamuros de A4-240).')
# OBSERVACION de acceso bajo el escape
P('  OBSERVACION A3 (circulacion/mantenimiento, no es una interferencia volumetrica): el escape (|y| 1,25-1,55, z 1,80-2,10, 0,90 m sobre el piso de E2) cruza la franja y 1,15-1,87 entre BAT y TF, que es el acceso a las bocas de hombre de TF (x 3,6-4,0, y 1,40-1,87; punto de trabajo (3,8; +-1,55) de R6d) y a los prefiltros PF (x 5,17-5,48, |y| 1,93-2,27; servicio frecuente). Debajo del caño la altura libre es 0,90 m (a gatas, no agachado: el criterio de c06 para E3 es 1,66 m). A4 no lo evaluo (solo volumenes).')
for yy in (2.25, 2.30, 2.35):
    Bp = [(6.50, 1.40, 2.07), (6.20, 1.40, 2.05), (5.80, yy, 2.05), (0.15, yy, 1.98), (0.15, yy, 2.90)]
    hb, cb, cab = M.verificar('t', dict(OD=0.30, pts=Bp))
    P(f'    alternativa B (escape por la banda exterior |y| {yy:.2f}, z 2,05, sobre los TF): contactos {({k: round(v, 3) for k, v in hb.items()})}; holgura al casco {cab:.2f} m; sobre la tapa del TF (z 1,857): {2.05-0.07*(5.8-3.0)/5.65-0.15-1.857:.3f} m con pendiente (<0,05 m: no hay lugar para refuerzos/bridas de la tapa [NV]; ademas el caño pasa sobre PF/SEL con 0,10 m)')
P('  -> A3 RATIFICA el trazado A de A4 (|y| 1,40, z 1,95) como base de C0 (sin interferencia volumetrica, holguras >= 0,04 m) y deja ABIERTA la observacion de acceso (A4 decide con A3 en la ronda 3: aceptar acceso agachado/a gatas a TF y PF [mantenimiento ocasional/semanal], o ruta B que hoy queda a 0,00-0,06 m de la tapa del TF).')
P('  CALOR: el tramo inicial (1 m desde la turbina, ~500 C, aislado) queda a ~0,45 m de F_S2/F_R (|y| 1,68-1,74, z 1,10-1,58): aislar/escudo termico y verificar distancia a combustible con la guia del D16 [NV] (HSC 7.5/10.2: superficies < 220 C lejos de combustible).')

# ---------------------------------------------------------------- 3. BUCLE R_D
P('\n-- 3. APICE DEL BUCLE R_D (A4-236 f) --')
T_ = 0.98
for z in (2.20, 2.00):
    pts = [(7.20, 0.52, 1.95), (7.20, 0.46, z), (5.50, 0.46, z-0.03 if z == 2.00 else 2.05), (2.00, 0.46, 1.90), (0.0, 0.46, 1.75)]
    h, c, ca = M.verificar('t', dict(OD=0.114, pts=pts))
    P(f'  apice z {z:.2f}: holgura al cielo {c:.3f} m; interferencias {({k: round(v, 3) for k, v in h.items()})}; sobre la flotacion {z-T_:.2f} m = escora equivalente atan({z-T_:.2f}/0,46) = {math.degrees(math.atan((z-T_)/0.46)):.0f} grados')
P('  -> ratificado el apice z 2,00 (R_D en c5_modelo: (7,20; 0,46; 2,00) -> (5,50; 0,46; 1,97) -> (2,00; 0,46; 1,90) -> espejo (0; 0,46; 1,75)); la linea baja siempre hacia popa (sin sifon). B_D ahora cierra en R_D a z 1,99.')

# ---------------------------------------------------------------- 4. VF EN LINEA
P('\n-- 4. CAJON DE MAR Y VALVULA DE FONDO (A4-236 d) --')
hu = M.z_fondo(6.35, 0.5)
P(f'  hueco bajo el piso (z 0,70) a |y| 0,50: {0.70-hu:.2f} m; cajon 0,31 + VF con husillo vertical 0,22 = 0,53 m > {0.70-hu:.2f} m: NO entra encima (A4 tiene razon). VF EN LINEA: caja x 6,60-6,82, z 0,31-0,53 (eje horizontal en la cara de proa del cajon), husillo vertical hasta el piso (HSC 10.3.9) -> ratificado.')
Ra = M.longitud(M.PIPES['R_A_E']['pts'])
P(f'  CONSECUENCIA (A4 no la vio): la aspiracion pasa por VF -> subida x 6,92 -> colador (x 6,38-6,62) -> bajada bajo el piso a |y| 0,62 -> bomba: L = {Ra:.2f} m por motor (v1: 3,74; A4 supuso 3,64). Extra {2*(Ra-3.64):.1f} m de manguera DI 102 x 11,4 kg/m = +{2*(Ra-3.64)*11.4:.0f} kg [EST]. NO se suma al neto: A4-241 no acredita ~23 m de holgura de longitud (127 m supuestos contra 104 m modelados, ~26 kg); esta ruta consume ~{2*(Ra-3.64):.1f} m de esa holgura (queda {127-sum(r[5] for r in rows if r[0] != "E_ESC_E" and r[0] != "E_ESC_B"):.0f} m). Perdida de carga: v 1,75 m/s, longitud +{Ra-3.64:.1f} m ~ +{0.021*(Ra-3.64)/0.102*RHO_SW*1.75**2/2/(RHO_SW*g)+3*0.5*RHO_SW*1.75**2/2/(RHO_SW*g)*0:.2f} m c.a. (aspiracion 0,91 -> ~{0.91+0.021*(Ra-3.64)/0.102*1.75**2/2/g:.2f} m c.a.; bomba autocebante: <= 6 m c.a. [EST]) -> cumple.')

# ---------------------------------------------------------------- 5. ACEITE
P('\n-- 5. BOMBA Y MANIFOLD DE ACEITE (A4-237 contrapropuesta) --')
P('  BL x 3,00-3,35, y -1,15...-0,78 ; MAN_L x 3,00-3,35, y -0,78...-0,50 (A4): TAB (x 2,64-3,45, y +0,65...+1,25) queda del otro lado de la crujia; TAC_L empieza en x 3,55. Con ellos como obstaculos el mapa de circulacion (c06, rutas R6d) da:')
# (el resultado numerico lo imprime c06_circulacion.py; aqui se verifica la geometria de tuberias de aceite)
for k in ('L_B', 'L_X', 'L_TS', 'L_TL'):
    h, c, ca = M.verificar(k, M.PIPES[k])
    P(f'    {k}: L {M.longitud(M.PIPES[k]["pts"]):.2f} m, contactos {({a: round(b, 3) for a, b in h.items()})}, cielo {"-" if c is None else round(c, 3)}')
Lac = sum(M.longitud(M.PIPES[k]["pts"]) for k in ('L_B', 'L_X', 'L_TS', 'L_TL'))
P(f'  Longitud real de aceite {Lac:.1f} m (A4: 10,2; asumio 18 m = conservador, masa conservada). L_X cruza a estribor a z 2,20 (cielo 0,125); L_B/L_X pasan a 0,22 m sobre BAT: bandeja de goteo ya contada.')

# ---------------------------------------------------------------- 6. PESOS
P('\n-- 6. NETO DE PESOS CANONICO v2 (A4-241) --')
J1 = json.load(open(os.path.join(OUT, 'v1_respaldo', 'c5_pesos_A3.json')))
J4 = json.load(open(os.path.join(A4D, 'c5_pesos_v2.json')))
items = [dict(i) for i in J1['items']]
# los items de C5 en el JSON de A3 son los posteriores a los de C4 (c04_arreglo usa items[len(_C4):])
def find(pref):
    r = [i for i in items if i['n'].startswith(pref)]; assert len(r) == 1, pref; return r[0]
ajustes = []
it = find('C5: pasamamparos DN65/DN50/DN32'); ajustes.append(('descarga DN50 de achique duplicada', -9.0)); it['m'] -= 0.009; it['n'] += ' [A3-242: -9 kg, la DN50 desaparece con la DN65 propia de BA3]'
it = find('C5-A3: pasamamparos adicionales'); ajustes.append(('pasamamparos 12 -> 5 kg', -7.0)); it['m'] = 0.005; it['n'] += ' [A3-242: 5 kg]'
it = find('C5-A3: aspiracion de refrigeracion'); ajustes.append(('aspiracion 17 -> 15 kg', -2.0)); it['m'] = 0.015; it['n'] += ' [A3-242: 15 kg (holgura de longitudes cubre el extra de la ruta con VF en linea)]'
items.append(dict(n='C5-A4: cargador/aislador 24 V 20 A del banco de BA3 (recarga en ~5 h) + contactor 250 A', m=0.004, x=1.7, y=0.57, z=1.2)); ajustes.append(('cargador/aislador', +4.0))
items.append(dict(n='C5-A4: ESCAPE de gases humedo DN250 x 2 lineas (codo-mezclador, cuello de ganso, pasamuros, soportes, agua retenida) [EST +-35 %; NO estaba en C0]', m=0.200, x=3.3, y=0.0, z=2.05)); ajustes.append(('escape (separado)', +200.0))
N_C4 = 32                                                      # items de C4 v3.1 = _C4 de c04_arreglo (los siguientes son C5 neto; incluye creditos C0/C4-15)
c5_items = items[N_C4:]
neto_c5 = sum(i['m'] for i in c5_items); neto_sin_esc = neto_c5 - 0.200
neto_v1 = J1['neto_c5_t']
P(f'  Base A3 v1: {neto_v1*1000:+.1f} kg. Cambios de A4-241 recalculados: ' + '; '.join(f'{a} {b:+.0f}' for a, b in ajustes) + f' -> neto C5 v2 sin escape {neto_sin_esc*1000:+.1f} kg ; con escape {neto_c5*1000:+.1f} kg ; A4 v2: {J4["neto_c5_sin_escape_t"]*1000:+.1f} / {J4["neto_c5_t"]*1000:+.1f} (dif {abs(neto_c5-J4["neto_c5_t"])*1000:.2f} kg).')
P('  Verificacion de los -14 kg: (i) el esquema de A3 tiene 3 pasacascos al espejo (2 x DN100 + 1 x DN65 de BA3, ya en los +28 kg de A3-239) y A4 v1 tenia ademas una DN50 de achique (9 kg dentro de sus 18 kg): doble conteo, -9 CORRECTO; (ii) pasamamparos: de los 15 reales (BH1 4, BH2 10, BH3 1) A4 ya tenia 6 en su partida y 12 de combustible/refrigeracion dentro de sus soportes; el aumento neto real es 2 DN100 + 2 Ø20 = ~5 kg: -7 ACEPTADO (inocuo: 0,9 % del neto); (iii) aspiracion 15 en vez de 17 (3,64 m de ruta de A4): con la ruta nueva (VF en linea) sube a ~4,8 m: lo cubre la holgura de longitudes no acreditada (ver 4); (iv) cargador +4 kg: A3 lo omitio, ACEPTADO.')
M0 = {'W0': 34.405, 'XM': 8.78, 'ZM': 1.75}
def efecto(its):
    m = sum(i['m'] for i in its)
    return m, sum(i['m']*(i['x']-M0['XM']) for i in its)/M0['W0'], sum(i['m']*(i['z']-M0['ZM']) for i in its)/M0['W0'], sum(i['m']*i['y'] for i in its)/M0['W0']
m_, dl, dk, dt = efecto(c5_items)
c4items = items[:N_C4]
Mc4 = sum(i['m'] for i in c4items)
P(f'  Efecto del neto v2 con escape (Delta fijo): dLCG {dl*100:+.2f} cm, dKG {dk*100:+.2f} cm, dTCG {dt*100:+.2f} cm [A4: LCG -12,70 cm, KG -0,19 cm sobre C4 v3.1 sin tocar]. Sin escape: {efecto([i for i in c5_items if "ESCAPE" not in i["n"]])[1]*100:+.2f} / {efecto([i for i in c5_items if "ESCAPE" not in i["n"]])[2]*100:+.2f} cm (A4 -9,51 / -0,37).')
Mt = Mc4 + m_
P(f'  Acumulado C4 v3.1 ({Mc4*1000:+.0f} kg) + C5 v2 ({m_*1000:+.0f} kg) = {Mt*1000:+.0f} kg = {Mt/3.73*100:.0f} % del margen de 3,73 t; quedan {3.73-Mt:.2f} t = {(3.73-Mt)/24.88*100:.1f} % de la rosca sin margen 24,88 t (A4: +2 039 = 55 %; 1,69 t = 6,8 %). Criterio interno 15 %: ya incumplido desde C4 (decide Ana).')
P(f'  Banda +-30 % del neto C5 sin escape: {neto_sin_esc*700:+.0f}...{neto_sin_esc*1300:+.0f} kg; neto A3 v1 {neto_v1*1000:+.0f} vs A4 v2 {J4["neto_c5_sin_escape_t"]*1000:+.0f}: dif {abs(neto_v1-J4["neto_c5_sin_escape_t"])*1000:.0f} kg = {abs(neto_v1-J4["neto_c5_sin_escape_t"])/neto_v1*100:.1f} % << 30 %: sin desacuerdo sustantivo; se adopta el canonico de A4 (+797 / +997).')
json.dump(dict(masa_t=Mt, neto_c5_t=m_, neto_c5_sin_escape_t=neto_sin_esc, neto_c5_A4_t=J4['neto_c5_t'], dLCG=dl, dKG=dk, dTCG=dt, items=c4items + c5_items), open(os.path.join(OUT, 'c5_pesos_A3.json'), 'w'), indent=1, ensure_ascii=False)
w = csv.writer(open(os.path.join(OUT, 'c5_items_A3.csv'), 'w', newline='', encoding='utf-8')); w.writerow(['partida', 'masa_kg', 'x', 'y', 'z']); [w.writerow([i['n'], round(i['m']*1000, 1), i['x'], i['y'], i['z']]) for i in c5_items]
open(os.path.join(OUT, 'c5_242_revision.txt'), 'w', encoding='utf-8').write(buf.getvalue())
