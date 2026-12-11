# -*- coding: utf-8 -*-
"""c5_245_revision.py - A3 (C5 ronda 3, A3-245...): revision independiente de A4-243...248 (decision de Ana: "la opcion mas convencional y sin complicaciones"):
motobombas BI1 (E1) y BI2 (E5), achique electrico 24 V, colector de cubierta con aisladoras, escape humedo a |y| 1,00 z 2,00 con waterlift en E1, ventilacion E3 3 %,
y generacion de los pesos A3 v3 (salida_c5/c5_pesos_A3.json).
NO importa codigo de A4: lee solo c5_pesos_v3.json (para comparar). Usa la geometria de c5_modelo.py (v3, de A3).
Base de pesos: salida_c5/v2_respaldo/c5_pesos_A3.json (v2 de A3: +997 kg); se aplican los cambios de A4-243/244/245/246 tras recalcular cada uno.
Salidas (salida_c5/): c5_245_revision.txt, c5_rutas.csv, c5_penetraciones.csv, c5_pesos_A3.json (v3), c5_items_A3.csv.
Reproducir: cd calculos/agente3 && PYTHONDONTWRITEBYTECODE=1 python3 -I c5_245_revision.py        Sin regresiones (R2 n/a).
Etiquetas: [V-local] leido en el repo; [NV] no verificado; [EST] +-30 %; [REF] orden de magnitud. (NO correr c5_232_revision.py, v1; c5_242_revision.py es v2.)"""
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
P('== A3-245: revision de C5 ronda 3 (A4-243...248) - recalculo independiente ==')

# ---------------------------------------------------------------- 1. MOTOBOMBAS BI1/BI2: presion y potencia
P('\n-- 1. MOTOBOMBAS DE INCENDIO (A4-243): presion, potencia y masa --')
Cd, dn = 0.97, 0.0144                                  # boquilla 14,4 mm (A4); coef. de descarga 0,97 [EST]
Qn = lambda p: Cd*area(dn)*math.sqrt(2*p/1000.0)        # m3/s por boquilla a presion p [Pa]
pn = 250e3
P(f'  Boquilla 14,4 mm a {pn/1e3:.0f} kPa: {Qn(pn)*3600:.1f} m3/h por chorro -> 2 chorros = {2*Qn(pn)*3600:.1f} m3/h (HSC 7.7.5: bomba >= 25 m3/h; reproduce A4).')
Qb = 25.0/3600
def dp_tubo(Q, DI, L, K=0.0, eps=5e-5):
    v = Q/area(DI); Re = v*DI/1.0e-6
    f = 0.25/(math.log10(eps/(3.7*DI)+5.74/Re**0.9))**2
    return (f*L/DI + K)*1000*v*v/2, v
# colector DN65: A3 modela Al 5083 Ø76x3 => DI 70 (A4 usa DI 66: v 2,03 m/s). Se calculan los dos.
for DI, lab in ((0.070, 'DI 70 (Ø76x3, modelo A3)'), (0.066, 'DI 66 (A4)')):
    for tr, L, K in (('BI1 -> H2 (~18 m)', 18.0, 3.0), ('BI2 -> H3 (~17 m)', 17.0, 3.0)):
        d, v = dp_tubo(Qb, DI, L, K)
        tot = pn + 59e3 + d + 1.85*RHO_SW*g*0 + 1.85*1000*g + 15e3
        P(f'  {lab}, {tr}: v {v:.2f} m/s, friccion+accesorios (K {K}) {d/1e3:.1f} kPa; lanza 250 + manguera 59 + tubo {d/1e3:.0f} + elevacion 1,85 m {1.85*1000*g/1e3:.0f} + valvula 15 = {tot/1e3:.0f} kPa')
L_col = sum(M.longitud(M.PIPES[k]['pts']) for k in ('I_COL_E', 'I_BI1', 'I_BI2'))
P(f'  Longitud REAL de colector en el modelo v3: BI1 -> BI2 por cubierta {L_col:.1f} m (I_COL_E {M.longitud(M.PIPES["I_COL_E"]["pts"]):.1f} + I_BI1 {M.longitud(M.PIPES["I_BI1"]["pts"]):.1f} + I_BI2 {M.longitud(M.PIPES["I_BI2"]["pts"]):.1f}); al hidrante mas lejano de cada bomba ~17-18 m (A4) -> RATIFICADO: 380 kPa (> ~362-366 kPa necesarios, margen ~4 %; A3: con DI 70 la necesaria es ~360 kPa).')
for eta in (0.55, 0.50, 0.45):
    ph = 380e3*Qb
    P(f'  eta bomba {eta}: hidraulica {ph/1e3:.2f} kW (a 380 kPa; A4 2,64 a 365) -> eje {ph/eta/1e3:.2f} kW')
P('  Motor diesel de la clase 7-8 kW: eje 5,3-6,0 kW x 1,20 (reserva) / 0,95 (clima 40 C) = 6,7-7,6 kW continuos -> clase 7-8 kW (10 CV) RATIFICADA [EST; ficha NV]. Con 380 kPa (no 365) el eje al 0,50 es 5,28 kW (A4 5,28 reproduce).')
m_bi = dict(motor_bomba_bancada=85.0, tanque_15L_gasoil=18.0, bateria=20.0, aspiracion_vf_colador=10.0, escape_DN40=8.0, ventilacion=5.0)
# recalculo bottom-up propio
m_motor = 62.0 + 16.0 + 12.0                                  # motor diesel 2 cil. refrigerado por agua ~62 kg + bomba autocebante 16 + bancada/amortiguadores 12 [EST]
m_tk = 0.015*0.84*1000 + 5.0                                  # 15 L de gasoil + tanque de chapa 5 kg
m_bat = 15.5 + 4.5                                            # bateria 12 V 50 Ah ~15,5 kg + caja y cables
A_ = 0.0*0
P(f'  Masa por motobomba: A4 {sum(m_bi.values()):.0f} kg ({" + ".join(f"{k} {v:.0f}" for k, v in m_bi.items())}). A3 bottom-up [EST]: motor 62 + bomba 16 + bancada 12 = {m_motor:.0f}; tanque+gasoil {m_tk:.1f}; bateria+caja {m_bat:.0f}; aspiracion DN65 con VF + colador 10; escape DN40 {M.longitud(M.PIPES["E_BI1"]["pts"])*3.3+2:.0f} (tubo inox Ø48x1,5 ~3,3 kg/m + cuello de ganso); ventilacion 5 = {m_motor+m_tk+m_bat+10+M.longitud(M.PIPES["E_BI1"]["pts"])*3.3+2+5:.0f} kg -> dif. {abs(m_motor+m_tk+m_bat+10+M.longitud(M.PIPES["E_BI1"]["pts"])*3.3+2+5-146)/146*100:.0f} % << 30 %: se adoptan 146 kg (A4). Fichas NV.')

# ---------------------------------------------------------------- 2. WATERLIFT
P('\n-- 2. SILENCIADOR WATERLIFT EN E1 (A4-246) --')
Dw, Lw_ = 0.42, 0.80
Vw = area(Dw)*Lw_; Aw = math.pi*Dw*Lw_ + 2*area(Dw)
m_ch = Aw*0.003*8000*1.20; m_ag = 0.40*Vw*RHO_SW
P(f'  Cuerpo Ø{Dw*1000:.0f} x {Lw_*1000:.0f} mm: V {Vw*1000:.0f} L; superficie {Aw:.3f} m2; chapa inox 3 mm +20 % (baffles, bridas) {m_ch:.1f} kg; agua retenida 40 % {m_ag:.1f} kg -> {m_ch+m_ag:.1f} kg por linea, {2*(m_ch+m_ag):.0f} kg las dos (A4 166): reproduce.')
rho_g = 101325*0.0290/(8.314*363.15); mg = 0.903 + 551*0.215/3600; Qv = mg/rho_g*1.10          # +10 % vapor de agua (A4: 1,06 m3/s)
Ae = area(0.254); v = Qv/Ae; q = rho_g*1.10*v*v/2
Kex = (1-Ae/area(Dw))**2; Kw = Kex + 0.5 + 1.2           # expansion brusca + salida + tubo sumergido/baffle [EST]
P(f'  Gas mezclado {Qv:.2f} m3/s en DN250 (DI 254): v {v:.1f} m/s, q {q:.0f} Pa. K del waterlift [EST]: expansion {Kex:.2f} + salida 0,5 + deflector 1,2 = {Kw:.2f} (A4 adopta 3: conservador) -> dp {Kw*q/1e3:.2f}-{3*q/1e3:.2f} kPa (A4 0,6). Plena carga: 1,8-2,1 (tubo) + {Kw*q/1e3:.1f}-{3*q/1e3:.1f} = {1.8+Kw*q/1e3:.1f}-{2.1+3*q/1e3:.1f} kPa [EST +-40 %] (A4 2,4-2,7): RATIFICADO.')
hc = 2.90 - 1.91
P(f'  Ralenti: columna de agua en el riser, centro del waterlift (z 1,91) a la boca (2,90) = {hc:.2f} m: rho g h = {RHO_SW*g*hc/1e3:.1f} kPa si el riser estuviera lleno (A4: 0,95 m, 9,6 kPa; diferencia 4 %), 50 % = {RHO_SW*g*hc/2e3:.1f} kPa -> rango 4,9-9,9 kPa: igual que A4 (4,8-9,6); limite tipico 10 kPa [NV]: SIN margen demostrado a ralenti; el waterlift evita el reflujo al parar y vacia la columna (vale solo si la ficha lo admite). Condicion: guia del D16 MH (pedido A2).')
P('  Masa tubo + waterlift: 200 + 166 = 366 kg [EST +-35 %, banda 240-490]; el tubo no cambia de longitud (7,6 m modelados por linea; el waterlift reemplaza ~0,8 m de tubo por linea: -9 kg ya dentro de la banda).')

# ---------------------------------------------------------------- 3. GEOMETRIA
P('\n-- 3. GEOMETRIA v3 (c5_modelo.py: %d tuberias, %d componentes) --' % (len(M.PIPES), len(M.COMP)))
rows = []; pen = []
EX = {'E_ESC_E': ('WL_E',), 'E_ESC_B': ('WL_B',)}
for k, v in M.PIPES.items():
    h, cielo, casco = M.verificar(k, v, exentos=EX.get(k, ())); L_ = M.longitud(v['pts'])
    ext = {a: round(b, 3) for a, b in h.items()}
    rows.append([k, v['serv'], v['fun'], v['DN'], v['mat'], round(L_, 2), v['flujo'], ';'.join(f'{a}:{b}' for a, b in ext.items()), '' if cielo is None else round(cielo, 3), round(casco, 3)])
    for nm, y_, z_ in M.penetraciones(v): pen.append([k, v['serv'], v['DN'], nm, round(y_, 2), round(z_, 2)])
w = csv.writer(open(os.path.join(OUT, 'c5_rutas.csv'), 'w', newline='', encoding='utf-8')); w.writerow(['tuberia', 'servicio', 'funcion', 'DN', 'material', 'largo_m', 'flujo', 'contactos (solo conexiones propias)', 'holgura_cielo_m (incluye subidas que atraviesan cubierta)', 'holgura_casco_m']); w.writerows(rows)
w = csv.writer(open(os.path.join(OUT, 'c5_penetraciones.csv'), 'w', newline='', encoding='utf-8')); w.writerow(['tuberia', 'servicio', 'DN', 'mamparo', 'y_m', 'z_m']); w.writerows(pen)
P(f'  {len(M.PIPES)} tuberias, {sum(r[5] for r in rows):.1f} m. Contactos (solo los extremos que se conectan a motor, bomba, cajon, VF, colador, BI): ' + '; '.join(f'{r[0]}: {r[7]}' for r in rows if r[7]))
pp = M.pipe_pipe()
P('  Entre tuberias (separacion de superficies >= 0,015 m): ' + (str(pp) if pp else 'sin contactos'))
# 3a. escape a |y| 1,00
r = 0.15
for n in 'EB':
    pts = M.PIPES[f'E_ESC_{n}']['pts']
    hor = [p for p in M.muestrear(pts) if p[2] < 2.2 and p[0] > 0.45]
    cielo = min(M.z_bajo_cubierta(p[0]) - (p[2]+r) for p in hor)
    S = M.muestrear(pts, 0.04); gaps = []
    for k, v in M.PIPES.items():
        if k.startswith('E_ESC'): continue
        Sk = M.muestrear(v['pts'], 0.04)
        gaps.append((min(math.dist(p, q) for p in S[3:-3] for q in Sk[3:-3]) - r - v['OD']/2, k))
    gaps.sort()
    obs = {}
    for k, b in list(M.OBS.items()) + [(a, c['box']) for a, c in M.COMP.items()]:
        if k in ('ME_E', 'ME_B', 'WL_E', 'WL_B') : continue
        d = min(M.box_dist(p, b) for p in S[3:-3]) - r
        obs[k] = d
    near = sorted(obs.items(), key=lambda t: t[1])[:5]
    P(f'  E_ESC_{n} (|y| 1,00, z 2,00..2,07, pend. 0,01 a popa): holgura al cielo (tramo horizontal) {cielo:.3f} m (A4 0,092); a otras tuberias: ' + ', '.join(f'{k} {d:.3f}' for d, k in gaps[:4]) + ' m; a equipos/tanques: ' + ', '.join(f'{k} {d:.3f}' for k, d in near) + ' m')
b = M.OBS['TAB']; ezz = lambda x: 2.0+0.0685*(x-0.15)/6.35
P(f'  Sobre TAB (x 2,64-3,45, z top 1,80): generatriz inferior del escape {ezz(3.0)-r:.2f} m -> {ezz(3.0)-r-1.80:.2f} m (A4 0,05-0,10); sobre BAT (top 1,40): {ezz(4.7)-r-1.40:.2f} m; bajo el cielo 0,09 m.')
P('  OBSERVACION NUEVA (A3): el tramo sobre el TAB (tableros electricos) lleva un caño con agua de refrigeracion (90 C, condensacion) a 0,08 m: sin juntas bridadas en x 2,5-3,6, con bandeja deflectora/goteo y aislacion (practica; ~8 kg [EST], absorbidos por la banda +-35 % del escape; no se suman).')
# 3b. ESCAPE vs L_X / F_X: objecion a "bajar a z <= 1,70"
P('\n  -- A4-246: "bajar L_X y F_X_S/F_X_B a z <= 1,70 en los cruces" --')
piso = 0.90
for nm, x in (('L_X (x 3,50)', 3.50), ('F_X_S (x 4,63)', 4.63)):
    z_esc_sup = ezz(x)+0.15
    P(f'  {nm}: tope del escape z {z_esc_sup:.3f}; piso de E2 z {piso}; cielo z {M.z_bajo_cubierta(x):.3f}. A4 (z 1,70): altura libre bajo el caño sobre el piso {1.70-0.011-piso:.2f} m (el cruce atraviesa TODO el ancho de E2 incluido el pasillo de crujia |y| < 0,45 por el que pasan R6d: pie de ESC_AUX (5,1; 0) -> TAB (2,75), CO2, TAC_S, ESC_AUX2): NO transitable ni agachado (el cielo de E2 deja 1,43 m sobre el piso) -> la ruta de servicio quedaria cortada.')
    zc = 2.26
    P(f'     A3-253: cruce POR ENCIMA del escape a z {zc:.2f} (tramo continuo sin juntas sobre la camisa estanca): holgura {zc-0.011-z_esc_sup:.3f} m al escape aislado (>= 0,05), {M.z_bajo_cubierta(x)-(zc+0.011):.3f} m al cielo (>= 0,05); altura libre bajo el caño {zc-0.011-piso:.2f} m (pasillo de E2 sin cambio; v2/v3.0: z 2,23-2,24, 0,03 al escape). F_X_S sube a z 2,25 en x 5,32 (cielo 0,052; a 2,26 daba 0,047 < 0,05).')
P(f'  L_X vertical a |y| 0,97 (v2) estaba DENTRO de la huella del escape (|y| 0,85-1,15): v3 baja a |y| 1,30 (0,15 m del escape) y pasa por debajo del escape a z 1,62 (generatriz sup. 1,63 vs inf. del escape {ezz(4.5)-0.15:.2f}: {ezz(4.5)-0.15-1.63:.2f} m). L_TS (aceite usado) baja a |y| 0,74.')
# 3c. E1: BI1, servo, ESC_POP, waterlift
P('\n  -- E1: BI1 y accesos --')
bi = M.COMP['BI1']['box']; sv = M.OBS['SERVO_E']; wl = M.COMP['WL_E']['box']; hat = (0.9, 1.5, -0.3, 0.3)
def gap2(a, b):
    return math.hypot(max(a[0]-b[1], b[0]-a[1], 0), max(a[2]-b[3], b[2]-a[3], 0))
P(f'  BI1 (x 1,30-2,00, y 0,30-0,75, z 1,00-1,65): al servo E (x 0,3-1,3, y 0,85-1,65): {gap2(bi, sv):.2f} m en planta (esquina); a la abertura de ESC_POP (x 0,9-1,5, |y| 0,3): {gap2(bi, (hat[0], hat[1], hat[2], hat[3])):.2f} m (contacto en la esquina x 1,30-1,50, y 0,30); al waterlift: {gap2(bi, wl):.2f} m; cielo local {M.z_bajo_cubierta(1.65):.2f}: {M.z_bajo_cubierta(1.65)-bi[5]:.2f} m sobre BI1.')
P('  -> el acceso al servo E y a BI1 se verifica con el mapa de circulacion (c06, ruta R6e E1; ver resultado abajo): si el ancho cae < 0,60 m se pasa a plan B (cofre en cubierta de popa).')
P(f'  Waterlift E (x 0,40-1,20, |y| 0,85-1,27 [eje a 1,06: A3-246], z 1,70-2,12): cielo {M.z_bajo_cubierta(0.8)-2.12:.3f} m; sobre el servo E (top 1,60): {1.70-1.60:.2f} m (A4 0,10); {M.OBS["SERVO_E"][2]-0.85:+.2f} m de solape lateral con el servo (al ras de la cara de crujia del servo): se pierde el acceso vertical al servo por encima (los servos se atienden por la cara de crujia, R6e: punto (0,8; +-0,70))')
# 3d. E5: BI2
b2 = M.COMP['BI2']['box']
P(f'  BI2 (x 15,00-15,70, y 0,45-0,90, z 1,00-1,65): casco a z 1,0: semimanga {M.hy(15.0,1.0):.2f}-{M.hy(15.7,1.0):.2f} m > 0,90 (OK); z 1,65: {M.hy(15.0,1.65):.2f}; fondo a |y| 0,75: z {M.z_fondo(15.35,0.75):.2f} < piso 1,0 (OK); cielo {M.z_bajo_cubierta(15.35):.2f} (0,85 m sobre BI2).')
P('  INTERFERENCIA DE A4 (A3-245): A4 ubica BI2 en y 0,30-0,75, pero el modulo de estiba PANOL_E5_E de C0 v14 ocupa x 14,2-17,8, y 0,45-1,00, z 1,0-1,8 -> BI2 (y 0,45-0,75) lo atraviesa, y y 0,30-0,45 invade el pasillo central de 0,90 m (queda 0,75). A3: BI2 en y 0,45-0,90 DENTRO del modulo de estribor, que se parte en 14,2-15,0 y 15,7-17,8 (pierde 0,7 x 0,55 x 0,8 = 0,31 m3 de 3,3 m3 de estiba, 9 %); pasillo central 0,90 m intacto; distancia del pie de ESC_PP (borde y -0,40) a BI2 (y 0,45): 0,85 m [pasillo central].')
# 3e. Penetraciones
P('  Pasamamparos (con escape a |y| 1,00 y waterlift): ' + '; '.join(f'{nm}: {sum(1 for r_ in pen if r_[3] == nm)}' for nm in ('BH1', 'BH2', 'BH3')) + ' (v2: BH1 6, BH2 12, BH3 1; I_RIS y B_O3 desaparecen).')

# ---------------------------------------------------------------- 4. VENTILACION E3
P('\n-- 4. VENTILACION DE E3 (A4-247 d, criterio 3 %) --')
Ef = 551.0*0.215/3600*42700.0              # kW de combustible por motor al MCR
for pc in (0.02, 0.03):
    Q = 2*pc*Ef/(1.2*1.005*20.0)*3600
    P(f'  {pc*100:.0f} %: calor a E3 {2*pc*Ef:.0f} kW (2 motores) -> {Q:.0f} m3/h (dT 20 K, rho 1,2); entrada a 4 m/s {Q/3600/4:.2f} m2; salida a 6 m/s {Q/3600/6:.2f} m2')
Q3 = 2*0.03*Ef/(1.2*1.005*20.0)*3600
P(f'  Aire de combustion 2 motores 5 510 m3/h [A4]: sale por el escape, no por la salida de aire: salida minima {(Q3-5510)/3600/6:.2f} m2; se adopta 0,58 m2 (A4, conservador +77 %) [REF].')
P('  C1 vigente (A3-134): 2 tomas E3_TOMA 0,397 m2 libres c/u = 0,794 m2 < 0,87 -> insuficiente (-9 %); salida de aire: FALTA. A3: tomas A3-248 x 7,55-8,50 x 0,46 m = 0,437 m2 BRUTOS c/u (0,874 m2 brutos) -> A3-253: BRUTAS con persiana (area libre ~70 % [EST; ficha NV]): subidas a x 7,55-8,50 x 0,66 m (z 3,55-4,21) = 0,627 m2 brutos = 0,439 m2 netos c/u (0,878 >= 0,87); SALIDA: 2 rejillas en la cara de popa de la casilla (x 7,50, |y| 0,50-1,45, z 3,55-3,90 = 0,95 x 0,35 = 0,33 m2 c/u, 0,66 m2 >= 0,58), umbral 1,10 m sobre la cubierta; descarga a popa sobre la cubierta de trabajo. A7 verifica en C1 (K8: abertura clase N, phi de inundacion > 84 gr como las tomas).')

# ---------------------------------------------------------------- 5. PESOS
P('\n-- 5. NETO DE PESOS CANONICO v3 (A4-248) --')
J2 = json.load(open(os.path.join(OUT, 'v2_respaldo', 'c5_pesos_A3.json')))
J4 = json.load(open(os.path.join(A4D, 'c5_pesos_v3.json')))
items = [dict(i) for i in J2['items']]
def find(pref):
    r = [i for i in items if i['n'].startswith(pref)]; assert len(r) == 1, pref; return r[0]
ajustes = []
def quitar(pref, kg):
    it = find(pref); assert abs(it['m']*1000-kg) < 0.6, (pref, it['m']); items.remove(it); ajustes.append((pref[:46], -kg))
quitar('C5-A3: BA3 electrobomba', 41.0); quitar('C5-A3: banco dedicado BA3', 99.0); quitar('C5-A4: cargador/aislador', 4.0)
it = find('C5-A3: descarga de BA3 DN65 propia'); assert abs(it['m']-0.028) < 1e-9
it['n'] = 'C5-A4 v3: ramales DN65->DN50 de BA1/BA2 a la descarga de refrigeracion (sin descarga propia al espejo) [A3-245: 14 kg]'; it['m'] = 0.014; ajustes.append(('descarga DN65 de BA3 (28 -> 14)', -14.0))
it = find('C5: 2 bombas PTO autocebantes'); assert abs(it['m']-0.048) < 1e-9
it['n'] = 'C5-A4 v3: 2 bombas de achique electricas 24 V 16 m3/h (11 kg + 3 kg de cable/rele c/u), sin PTO [frente del motor x 9,3; A3-245: 28 kg]'; it['m'] = 0.028; ajustes.append(('bombas de achique PTO 48 -> electricas 28', -20.0))
p_bi1 = (1.65, 0.525, 1.325); p_bi2 = (15.35, 0.675, 1.325)
items.append(dict(n='C5-A4 v3: BI1 motobomba diesel 25 m3/h 380 kPa con tanque 15 L, bateria propia, escape humedo DN40 y ventilacion, en E1 [A3-245: x 1,30-2,00, y 0,30-0,75]', m=0.146, x=p_bi1[0], y=p_bi1[1], z=p_bi1[2])); ajustes.append(('BI1', +146.0))
items.append(dict(n='C5-A4 v3: BI2 motobomba diesel 25 m3/h 380 kPa (identica) en E5 [A3-245: x 15,00-15,70, y 0,45-0,90 en el hueco del modulo de estribor del panol]', m=0.146, x=p_bi2[0], y=p_bi2[1], z=p_bi2[2])); ajustes.append(('BI2', +146.0))
items.append(dict(n='C5-A4 v3: BI2 linea DN65 al colector de cubierta + detector de humo E5 [A3-245: colector total 21,5 m = 21,6 m de v2: longitud sin cambio]', m=0.008, x=14.5, y=0.9, z=2.0)); ajustes.append(('BI2 linea + detector', +8.0))
items.append(dict(n='C5-A4 v3: 2 silenciadores waterlift DN250 (cuerpo 420 x 800, 38 kg + 45 kg de agua retenida c/u) en E1, |y| 1,00, z 1,91', m=0.166, x=0.80, y=0.0, z=1.91)); ajustes.append(('2 waterlift', +166.0))
# escape: el item de 200 kg ya esta (posicion z 2,05)
N_C4 = 32
c5_items = items[N_C4:]
neto_c5 = sum(i['m'] for i in c5_items); esc = [i for i in c5_items if 'ESCAPE' in i['n']][0]['m']; wl_ = [i for i in c5_items if 'waterlift' in i['n']][0]['m']
neto_sin_esc = neto_c5 - esc - wl_
P(f'  Base A3 v2: {J2["neto_c5_t"]*1000:+.1f} kg. Cambios de A4-243/244/245/246 recalculados: ' + '; '.join(f'{a} {b:+.0f}' for a, b in ajustes) + f' = {sum(b for a, b in ajustes):+.0f} kg')
P(f'  Neto C5 v3 sin escape {neto_sin_esc*1000:+.1f} kg ; escape (tubo {esc*1000:.0f} + waterlift {wl_*1000:.0f}) {(esc+wl_)*1000:+.0f} ; TOTAL {neto_c5*1000:+.1f} kg ; A4 v3: {J4["neto_c5_sin_escape_t"]*1000:+.1f} / {J4["neto_c5_t"]*1000:+.1f} (dif {abs(neto_c5-J4["neto_c5_t"])*1000:.2f} kg = {abs(neto_c5-J4["neto_c5_t"])/J4["neto_c5_t"]*100:.2f} %).')
L2 = sum(M.longitud(p['pts']) for k, p in json.load(open(os.path.join(OUT, 'v2_respaldo', '..', 'v2_respaldo', 'arreglo_general_antes_C5v3.json')))['sistemas_c5']['tuberias'].items() if k in ('I_COL_E', 'I_RIS', 'I_BA3E', 'I_BA3B')) if False else None
a_old = json.load(open(os.path.join(OUT, 'v2_respaldo', 'arreglo_general_antes_C5v3.json')))['sistemas_c5']['tuberias']
L_v2 = sum(a_old[k]['L_m'] for k in ('I_COL_E', 'I_RIS', 'I_BA3E', 'I_BA3B'))
L_v3 = sum(M.longitud(M.PIPES[k]['pts']) for k in ('I_COL_E', 'I_BI1', 'I_BI1B', 'I_BI2'))
kgm = (math.pi/4*(0.076**2-0.070**2)*2700 + area(0.070)*1000)
P(f'  Verificacion de la partida del colector: longitud colector+subidas+ramales v2 {L_v2:.1f} m ; v3 {L_v3:.1f} m ({L_v3-L_v2:+.1f} m x {kgm:.1f} kg/m [Al Ø76x3 + agua] = {(L_v3-L_v2)*kgm:+.0f} kg [no se suma: dentro del +-30 %]): los 130,2 kg de v2 se conservan; BI2 solo agrega el detector (A4: +8 kg).')
P(f'  Verificacion de BI1/BI2: 146 kg c/u [EST +-30 %: banda 102-190]; v2 tenia BA3 + banco + cargador = 144 kg para UNA bomba: 292 kg de 2 motobombas = +148 kg netos de las bombas de incendio (sin PTO, sin banco de 150 Ah).')
M0 = {'W0': 34.405, 'XM': 8.78, 'ZM': 1.75}
def efecto(its):
    m = sum(i['m'] for i in its)
    return m, sum(i['m']*(i['x']-M0['XM']) for i in its)/M0['W0'], sum(i['m']*(i['z']-M0['ZM']) for i in its)/M0['W0'], sum(i['m']*i['y'] for i in its)/M0['W0']
m_, dl, dk, dt = efecto(c5_items)
Mc4 = sum(i['m'] for i in items[:N_C4])
P(f'  Efecto del neto v3 (Delta fijo): dLCG {dl*100:+.2f} cm, dKG {dk*100:+.2f} cm, dTCG {dt*100:+.2f} cm [A4 sobre C4 v3.1 sin tocar: ver C5-53; A4 dLCG solo-C5 -13,48 cm, dKG -0,28 cm]. A4 total: LCG 8,176 -> 8,091 m (-8,5 cm), KG 1,768 -> 1,795 (+2,7 cm), asiento 9,9 -> 13,2 cm por popa.')
Mt = Mc4 + m_
P(f'  Acumulado C4 v3.1 ({Mc4*1000:+.0f} kg) + C5 v3 ({m_*1000:+.0f} kg) = {Mt*1000:+.0f} kg = {Mt/3.73*100:.0f} % del margen de 3,73 t; quedan {3.73-Mt:.2f} t = {(3.73-Mt)/24.88*100:.1f} % de la rosca sin margen 24,88 t (A4: +2 327 = 62 %; 1,40 t = 5,6 %). Criterio interno 15 %: incumplido desde C4 (decide Ana; lo convencional cuesta +288 kg sobre v2).')
P(f'  Banda +-30 % del neto C5 total: {neto_c5*700:+.0f}...{neto_c5*1300:+.0f} kg; A3 {neto_c5*1000:+.0f} vs A4 {J4["neto_c5_t"]*1000:+.0f}: sin desacuerdo; se adopta el canonico de A4 (+919 / +1 285).')
json.dump(dict(masa_t=Mt, neto_c5_t=m_, neto_c5_sin_escape_t=neto_sin_esc, neto_c5_A4_t=J4['neto_c5_t'], dLCG=dl, dKG=dk, dTCG=dt, items=items), open(os.path.join(OUT, 'c5_pesos_A3.json'), 'w'), indent=1, ensure_ascii=False)
w = csv.writer(open(os.path.join(OUT, 'c5_items_A3.csv'), 'w', newline='', encoding='utf-8')); w.writerow(['partida', 'masa_kg', 'x', 'y', 'z']); [w.writerow([i['n'], round(i['m']*1000, 1), i['x'], i['y'], i['z']]) for i in c5_items]
open(os.path.join(OUT, 'c5_245_revision.txt'), 'w', encoding='utf-8').write(buf.getvalue())
