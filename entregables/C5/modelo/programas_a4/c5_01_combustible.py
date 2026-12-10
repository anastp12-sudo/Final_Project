# -*- coding: utf-8 -*-
"""C5.1 (A4): sistema de combustible de motores principales (2 x Volvo D16 MH 551 kW @ 1 900 rpm) y auxiliares.
Normas: Codigo NGV 2000/HSC cap. 7.5 y 10.2 [V-local, contexto/texto/Codigo_NGV_2000_HSC.txt l. 3277-3310 y 5468-5590]; Ord. 4-17 4.7 [V-local];
Ord. 1/20, 3/05, 8/99 y MARPOL [NV]. Ficha D16 completa [NV] (solo: sfoc 198-215 g/kWh, PCI 42 700 kJ/kg, rho ref 840 kg/m3, alternador 24 V 110 A: pubs.volvopenta.com/publications/47708488 y /47706705, WebFetch 2026-12-10).
Caudales de alimentacion/retorno del motor NO figuran en lo leido: se adoptan [EST] y se muestra la sensibilidad."""
from c5_comun import *
o = Out('c5_01_combustible.txt')
o('== C5.1 COMBUSTIBLE (A4) ==')
# ---------- 1. consumo y autonomia
P_mcr = 551.0; sfoc = 0.215                      # kW ; kg/kWh a 1 900 rpm (F49/ficha Volvo)
o('\n-- 1. Consumo de motores principales y auxiliares --')
q_mcr = P_mcr*sfoc/(RHO_GO/1000)                 # L/h por motor
o(f'  Plena potencia (rating 2): {P_mcr:.0f} kW x {sfoc} kg/kWh / {RHO_GO/1000:.2f} kg/L = {q_mcr:.1f} L/h por motor ({2*q_mcr:.0f} L/h los dos); energia de combustible {P_mcr*sfoc*42700/3600:.0f} kW (PCI 42 700 kJ/kg) -> rendimiento al freno {P_mcr/(P_mcr*sfoc*42700/3600)*100:.1f} %')
PB_serv = 977.0                                  # kW al freno a 21 kn (C0, A4-176, [REF])
q_serv = PB_serv*sfoc/(RHO_GO/1000); lmn = q_serv/21.0
o(f'  Servicio 21 kn: P_B = {PB_serv:.0f} kW (88,7 % de 1 102) -> {q_serv:.0f} L/h = {lmn:.2f} L/MN ({q_serv/2:.0f} L/h por motor) [REF, C0 A4-176]')
o('  AUXILIARES: la lancha NO tiene motor auxiliar ni grupo electrogeno (C0-15, A4-29/A3-61: 2 alternadores 24 V uno por motor, Ord. 4-17 4.9.4; banco 24 V 200 Ah; inversor 3 kVA). El combustible de "auxiliares" es la carga mecanica de los alternadores sobre los motores principales (y de la bomba de incendio por toma de fuerza solo en emergencia/ejercicio).')
P_el = 1.9; eta_alt = 0.70
q_el = P_el/eta_alt*sfoc/(RHO_GO/1000)
o(f'  Carga electrica media navegando 1,9 kW (A4-29) / eta alternador+correa {eta_alt} = {P_el/eta_alt:.2f} kW mecanicos -> {q_el:.2f} L/h = {q_el/21:.3f} L/MN ({q_el/q_serv*100:.2f} % del consumo de propulsion): despreciable pero se suma.')
Pel_C5 = 0.15   # kW: carga electrica media continua nueva de C5 (verificada en c5_04: transmisores, alarmas, flotadores, panel; las bombas son intermitentes)
q_tot = q_serv + q_el + Pel_C5/eta_alt*sfoc/(RHO_GO/1000)
lmn_t = q_tot/21.0
V_util = 4315.0
o(f'  Consumo total de proyecto a 21 kn = {q_serv:.1f} + {q_el:.2f} + {Pel_C5/eta_alt*sfoc/(RHO_GO/1000):.2f} (C5) = {q_tot:.1f} L/h = {lmn_t:.3f} L/MN')
V300 = 300*lmn_t; V360 = V300*1.2
o(f'  Autonomia 300 MN: {V300:.0f} L ; con reserva 20 % (convencion C0): {V360:.0f} L  vs util {V_util:.0f} L -> margen {V_util-V360:+.0f} L ({(V_util/V360-1)*100:+.1f} %); autonomia total {V_util/lmn_t:.0f} MN ; con reserva 20 % {V_util/lmn_t/1.2:.0f} MN (C0: 367/306 MN; el consumo de alternadores y de C5 resta ~0,3 %) [REF/orden de magnitud: la propulsion es Savitsky +-20-30 %]')
o('  NOTA: el resultado depende de la propulsion de C2/C4 (+-20-30 %): NO es dato de diseno, sino verificacion de que C5 no consume la reserva (autonomia = +1,7 % sobre 360 MN).')
# ---------- 2. caudales del motor
o('\n-- 2. Caudales por motor (alimentacion y retorno) [EST/NV: ficha D16 sin datos de caudal] --')
Qsup_ref = 600.0                                 # L/h supuesto de caudal de bomba de alimentacion a plena carga (motor con inyector-bomba: 3-5 x el consumo)
for fac in (0.5, 1.0, 1.5):
    o(f'  Sensibilidad x{fac}: alimentacion {Qsup_ref*fac:.0f} L/h = {Qsup_ref*fac/q_mcr:.1f} x consumo MCR ({q_mcr:.0f} L/h); retorno {Qsup_ref*fac-q_mcr:.0f} L/h')
# ---------- 3. tuberias
o('\n-- 3. Tuberias de alimentacion/retorno (tubo inox AISI 316L, Ø22 x 2 mm, DI 18 mm; HSC 7.5.4/10.2.4.9: acero u otro aprobado) --')
d_t = 0.018
o('  Criterio de practica (SIN fuente en repo): aspiracion <= 1,0 m/s; impulsion/retorno <= 1,5 m/s.')
for fac in (0.5, 1.0, 1.5):
    Q = Qsup_ref*fac/1000/3600
    o(f'    caudal {Qsup_ref*fac:.0f} L/h: v = {vel(Q,d_t):.2f} m/s en DI 18 ; en DI 16 (Ø20x2) {vel(Q,0.016):.2f} ; en DI 14 {vel(Q,0.014):.2f}')
# vacio en la entrada del motor (aspiracion desde la boca del tanque, tapa del tanque + elevacion)
Q = Qsup_ref/1000/3600
L_s = 5.0; K_s = 6*0.75 + 2*0.1 + 1.0      # 6 codos, 2 valvulas esfericas, entrada del tubo; filtro aparte
dp_l, v, Re, f = dp_linea(Q, d_t, L_s, K_s, RHO_GO, NU_GO)
dz = 1.20 - 0.04                           # altura de la bomba de alimentacion del motor (z ~1,2) menos el extremo de aspiracion (z 0,04)
dp_el = RHO_GO*g*dz
dp_filt_lim, dp_filt_sucio = 5000.0, 20000.0   # prefiltro/separador duplex: limpio 0,05 bar, sucio 0,20 bar [EST/NV]
for nm, dpf in (('prefiltro limpio', dp_filt_lim), ('prefiltro sucio', dp_filt_sucio)):
    tot = dp_l + dp_el + dpf
    o(f'    Depresion en la entrada del motor ({nm}): linea {dp_l/1e3:.1f} kPa (L {L_s} m, v {v:.2f} m/s, Re {Re:.0f}, f {f:.3f}) + elevacion {dp_el/1e3:.1f} kPa ({dz:.2f} m) + filtro {dpf/1e3:.1f} kPa = {tot/1e3:.1f} kPa = {tot/1e5:.2f} bar')
o('    Limite de depresion de alimentacion del D16 MH: [NV] (tipico de motores de esta clase 0,2-0,4 bar). Propuesta: se deja prevista una bomba elevadora electrica 24 V (cebado/elevadora, 0,6-1 m3/h) por linea, que se INSTALA SOLO si la ficha impone < 0,3 bar; hasta tener la ficha se cuenta su masa (conservador). Prefiltro/separador de agua duplex conmutable en marcha (10-30 um) con caudal nominal >= 900 L/h, instalado en E2 a z ~ 0,95 (bajo el nivel de la bomba).')
# ---------- 4. calor del retorno
o('\n-- 4. Calor del retorno y temperatura del combustible (sin enfriador de combustible) --')
Qret = (Qsup_ref - q_mcr)/3600*RHO_GO/1000       # kg/s
dTret = 25.0                                     # K de calentamiento en el motor del combustible de retorno [EST: inyectores + bomba]
cp = 2.0                                         # kJ/kgK gasoil
Qh = Qret*cp*dTret
o(f'  Retorno por motor = {Qsup_ref-q_mcr:.0f} L/h = {Qret*3600:.0f} kg/h, calentamiento {dTret:.0f} K [EST] -> calor al tanque {Qh:.2f} kW por tanque (un motor por tanque; en trasiego cruzado, 2 motores en uno: {2*Qh:.2f} kW).')
# areas de chapa de cada tanque con el casco A3: fondo/costado mojados (bajo flotacion z 0,98) y costado seco (hasta la tapa z 1,857)
c = C.Casco()
def lados(x, y_in=1.87, zwl=0.98, ztop=1.857):
    sk = c.seccion(x); zk, hc, zc, hd, zd = float(sk[0][1]), float(sk[1][0]), float(sk[1][1]), float(sk[2][0]), float(sk[2][1])
    def y_en(z): return float(c.semimanga(x, z)[0])
    # recorrido del forro desde (y_in, z del fondo) hasta la tapa
    pts = []
    zf = zk + (zc - zk)*min(y_in/hc, 1.0) if y_in < hc else zc
    pts.append((y_in, zf)); 
    if y_in < hc: pts.append((hc, zc))
    zs = [max(zc, zf) + (ztop - max(zc, zf))*i/10 for i in range(1, 11)]
    for z in zs: pts.append((y_en(z), z))
    Lw_, Ld_ = 0.0, 0.0
    for (y1, z1), (y2, z2) in zip(pts, pts[1:]):
        l = math.hypot(y2-y1, z2-z1); zm = (z1+z2)/2
        if zm < zwl: Lw_ += l
        else: Ld_ += l
    return Lw_, Ld_
xs = [2.5 + 2.65*i/20 for i in range(21)]
Aw = sum(0.5*(lados(xs[i])[0] + lados(xs[i+1])[0])*(xs[1]-xs[0]) for i in range(20))
Ad = sum(0.5*(lados(xs[i])[1] + lados(xs[i+1])[1])*(xs[1]-xs[0]) for i in range(20))
Uw, Ud = 100.0, 25.0     # W/m2K [EST]: mojado = conveccion interna natural ~150 en serie con el mar; seco = aire/salpicadura a 21 kn ~30 en serie con la conveccion interna
G_tk = Uw*Aw + Ud*Ad
dT_tk = Qh*1000/G_tk
o(f'  Chapa de cada tanque en contacto con el exterior: mojada (bajo z 0,98) {Aw:.1f} m2 (el pantoque esta a z ~1,0: solo el fondo toca el agua), seca (costado hasta la tapa, aire/salpicadura) {Ad:.1f} m2 ; U mojada {Uw:.0f}, seca {Ud:.0f} W/m2K [EST] -> conductancia {G_tk:.0f} W/K -> sobreelevacion del combustible {dT_tk:.1f} K sobre el ambiente exterior (un motor por tanque) ; con 2 motores sobre UN tanque (alimentacion cruzada prolongada): {2*dT_tk:.1f} K.')
o(f'  Con mar/aire a 25 C: combustible a ~{25+dT_tk:.0f} C (un motor por tanque) y ~{25+2*dT_tk:.0f} C (dos motores en un tanque): el primer caso esta holgado; el segundo queda cerca de 50-55 C. El limite de temperatura de alimentacion del D16 es [NV] (tipico 50-70 C): SIN enfriador de combustible mientras cada motor consuma de su tanque; se PROHIBE la alimentacion cruzada prolongada (solo emergencia/trasiego) y se deja prevista una conexion para un enfriador de placas Al-mar (5-10 kW) si la ficha indica retorno > +25 K o limite < 50 C. Todo [EST]: el +25 K del retorno es hipotesis (la ficha no lo da).')
# ---------- 5. trasiego y escora
o('\n-- 5. Trasiego entre tanques y escora por desbalance --')
m_tk = 1.862; y_tk = 2.31; GMc = 2.82
for dm in (0.2, 0.5, 0.74):
    mom = dm*y_tk; ang = math.degrees(math.atan(mom/(Delta_pc*GMc)))
    o(f'  Desbalance entre tanques {dm:.2f} t ({dm/m_tk*100:.0f} % de un tanque): momento {mom:.2f} t.m -> escora {ang:.2f} grados (GMc {GMc} m; C0 criterio interno <= 1 grado)')
dm_max = math.tan(math.radians(1.0))*Delta_pc*GMc/y_tk
o(f'  Desbalance admisible para 1 grado = {dm_max:.2f} t ({dm_max/0.85*1000:.0f} L): se admite sin trasiego hasta ~0,3 t; el consumo normal es simetrico (cada motor de su tanque). Para rebalancear tras operar con UN motor: bomba de trasiego.')
Qtr = 30.0/1000/60                               # m3/s (30 L/min)
d_tr = 0.025
dp_s, vs, Res, fs = dp_linea(Qtr, d_tr, 5.0, 4*0.75+1.0, RHO_GO, NU_GO)
o(f'  Bomba de trasiego 24 V (engranajes, 30 L/min = 1,8 m3/h, presion 1,5 bar): tubo Ø28x1,5 (DI 25): v = {vs:.2f} m/s (<= 1,0 aspiracion), dp 5 m = {dp_s/1e3:.1f} kPa. Tiempo para mover {dm_max/2/0.85*1000:.0f} L (la mitad del desbalance admisible) = {dm_max/2/0.85*1000/30:.0f} min; para igualar 700 L = {700/30:.0f} min. Potencia hidraulica {Qtr*150e3:.0f} W, electrica ~{Qtr*150e3/0.45:.0f} W (~{Qtr*150e3/0.45/24:.0f} A a 24 V, intermitente).')
# ---------- 6. llenado, venteo, rebose
o('\n-- 6. Llenado, venteo y rebose (HSC 10.2.4.7/10.2.4.8: venteos y rebose a lugar seguro, no a espacios de maquinas/tripulacion; C3 uso z_vent 2,93) --')
Qfill = 250/1000/60
for d, nm in ((0.052, 'DI 52 (Ø57x2,5 Al/inox)'), (0.040, 'DI 40')):
    o(f'  Llenado a {Qfill*60000:.0f} L/min ({Qfill*3600:.0f} m3/h; manguera de surtidor de gasoil comercial 100-400 L/min [EST]): {nm}: v = {vel(Qfill,d):.2f} m/s')
o(f'  Tiempo de llenado de 4 382 L netos (98 %) con 2 bocas en simultaneo, 2 x {Qfill*60000/2:.0f} L/min: {4382/(Qfill*60000):.0f} min')
d_fill = 0.052; d_vent = 0.052             # venteo/rebose = mismo DI que el llenado (DN50)
o(f'  Boca de llenado: DN50, tubo recto desde la cubierta (z 2,53) hasta la tapa del tanque (z 1,857) = 0,68 m con valvula de retencion en el tanque; llenado por cada banda sobre su tanque (x ~3,9, |y| ~2,75).')
Qv = Qfill/2                                 # rebose por tanque si se llena un tanque a 125 L/min? caso peor: un solo tanque recibe todo
for nm, Qx in (('un tanque recibe los 250 L/min', Qfill),):
    L_v = 2.0; K_v = 3*0.75 + 1.0 + 0.5      # 2 codos + gancho (gooseneck) + entrada/salida
    dp, v, Re, f = dp_linea(Qx, d_vent, L_v, K_v, RHO_GO, NU_GO)
    z_tapa, z_vent = 1.857, 2.93
    p_est = RHO_GO*g*(z_vent - z_tapa)
    o(f'  Rebose/venteo DI {d_vent*1000:.0f} mm, {nm}: v = {v:.2f} m/s (liquido), dp friccion+accesorios {dp/1e3:.1f} kPa ; carga estatica hasta la boca (z {z_vent} - tapa {z_tapa} = {z_vent-z_tapa:.2f} m) = {p_est/1e3:.1f} kPa ; presion maxima sobre la tapa = {(dp+p_est)/1e3:.1f} kPa = {(dp+p_est)/(RHO_GO*g):.2f} m de gasoil')
    o(f'    C3 (c3_abs_regla.p_tanque) toma z_vent 2,93: la carga de rebose aqui calculada equivale a una boca a z = {z_tapa+(dp+p_est)/(RHO_GO*g):.2f} m. El rebose a caudal pleno (solo si falla la alarma de 95 %) da una carga mayor que la regla de C3: se acepta como caso de falla; para no depender de ello se LIMITA el caudal de llenado a 250 L/min con alarma de nivel alto (A3/C3 verifican que la presion de prueba de la regla cubra esta carga o la suba). Area de venteo/area de llenado = {area(d_vent)/area(d_fill):.2f} (= 1,0: el rebose evacua el caudal de llenado completo).')
    A_ratio = area(d_vent)/area(d_fill)
o('  Angulo de inundacion de las cabezas de venteo (abiertas, goosenecks a z 2,93; criterio K8 de C1: thf >= 40 grados; T plena carga 0,976-1,014 m): la boca toca la flotacion cuando tg(phi) = (z - T)/y (boca del lado bajo)')
for yv in (2.9, 2.5, 2.2, 1.95, 1.6):
    for zv in (2.93, 3.30):
        o(f'    boca en |y| {yv:.2f}, z {zv:.2f}: phi = {math.degrees(math.atan((zv-1.014)/yv)):.1f} grados')
o('  => cabezas de venteo NO en el borde (|y| 2,9: 33 grados, bajo el limite de 40): propuesta |y| <= 2,0 (44,5 grados con z 2,93; 55 con z 3,30) por ej. sobre el borde interior del tanque (y 1,87-1,95), o gooseneck mas alto, o cierre automatico por flotador. Los tapones de llenado y de sondeo son de cubierta enrasados con cierre estanco (cerrados): no cuentan. A7 incluye las cabezas de venteo en la lista de aberturas de C1 (A3-221: ventilacion E1/E2 sigue FALTA).')
o('  Sondeo: HSC 10.2.4.7.1 prohibe tubos de sondeo que terminen en espacios de maquinas: se adopta medicion por sensor de nivel hidrostatico (transmisor 4-20 mA) por tanque con indicador en timonera (HSC 10.2.4.7.2: "otros indicadores") + tubo de sondeo recto (Ø25) desde la cubierta con tapon roscado, extremo superior en cubierta (nunca en E2/E3); alarma de nivel bajo al 20 % y alto al 95 %.')
# ---------- 7. valvulas y lista
o('\n-- 7. Valvulas de cierre rapido (HSC 7.5.3 [V-local]: valvula directamente en el tanque, cerrable desde fuera del espacio) --')
o('  4 valvulas de cierre rapido (esfericas de acero inox con mando por cable Bowden a una caja en cubierta de popa x ~5,6 junto al cofre de CO2 y al mando de CO2; una por conexion al tanque: suministro y retorno de cada tanque) + llenado con retencion; el venteo no lleva valvula. Cierre accionado tambien por el pulsador "PARADA DE EMERGENCIA DE COMBUSTIBLE" de timonera con electroválvula de parada del motor (corta el motor y cierra con servo [EST]).')
o('  Conexiones del tanque (todas por la TAPA, ninguna bajo el nivel): aspiracion (tubo bajado hasta 25 mm del fondo en un pozo de sedimentos), retorno (entrada a 100 mm bajo la tapa, sin tubo sumergido), trasiego, llenado, venteo/rebose, sonda de nivel, sondeo. Purga de agua/lodos: desde el pozo por el tubo de aspiracion con bomba manual de membrana hasta el tanque de sentinas/lodos (SENTINAS_LODOS) o recipiente: NO hay conexion en el fondo del casco (evita perforaciones bajo la flotacion).')
o('  Manifold de E2 (x ~ 4,8): por motor un selector de 3 vias en L (aspiracion propio/cruzado) acoplado mecanicamente a otro en el retorno (el motor siempre devuelve al tanque del que aspira); retorno sin cierre posible (selector sin posicion cerrada). Pasamamparos de BH2 con casquillo de acero soldado y brida (tuberias de combustible fuera de E3 en lo posible; a proa de alojamientos nunca: HSC 10.2.3 cumple, el combustible esta a popa de E4).')
o('  Flexibles: solo el ultimo tramo al motor y el tubo entre soporte y motor (tipo aprobado, ISO 15540/15541 [NV], HSC 10.2.4.9); pantallas/mamparas contra chorros a superficies calientes (10.2.2); detector de fugas/bandeja en E2 bajo el manifold y el prefiltro (10.2.4.6 "bandejas de goteo"): conectada a la sentina de E2.')
# ---------- 8. masa
o('\n-- 8. Masas y centros (lista de materiales; [EST +-30 %]) --')
it = []
def add(n, m, x, z, y=0.0): it.append(dict(n=n, m=m, x=x, y=y, z=z)); o(f'  {n:70s} {m:7.1f} kg  x {x:5.2f} y {y:+5.2f} z {z:4.2f}')
rho_tub = tubo_masa(0.022, 0.002); a_int = area(0.018)*RHO_GO
add('tubo Ø22x2 inox 316L: 2 motores x (aspir. 5 + retorno 5 m) + manifold/trasiego 12 m', (20+12)*rho_tub, 5.5, 1.2)
add('combustible dentro de las tuberias (DI 18, 32 m)', 32*a_int, 5.5, 1.2)
add('4 valvulas de cierre rapido con cable y caja de mandos', 4*1.8+3.0, 5.0, 1.6)
add('2 selectores de 3 vias (suministro) + 2 (retorno)', 4*0.8, 4.8, 1.0)
add('2 prefiltros/separadores duplex', 2*7.0, 5.2, 0.95, 0.0)
add('2 flexibles aprobados x 2 por motor (1,0 m)', 8*0.7, 6.5, 1.2)
add('bomba de trasiego 24 V + filtro', 6.0, 4.8, 1.0)
add('2 elevadoras electricas 24 V (opcion, por ficha)', 2*2.5, 5.2, 1.0)
add('llenado 2 x DN50 + retencion + venteos 2 x DN50 + sondeos 2 x Ø25 (aluminio, ~1,5 m c/u)', 2*(1.5*2.6+1.5*2.0+1.5*1.5)+2*1.5, 4.0, 2.1)
add('2 transmisores de nivel + cableado + alarma', 2*0.8+2.0, 3.8, 1.8)
add('soportes, abrazaderas, pasamamparos, aislantes dielectricos, bandeja de goteo', 18.0, 5.0, 1.2)
add('bomba manual de purga de sedimentos + lineas', 3.0, 4.0, 1.5)
mt = sum(i['m'] for i in it)
o(f'  TOTAL combustible = {mt:.0f} kg (centro x {sum(i["m"]*i["x"] for i in it)/mt:.2f}, z {sum(i["m"]*i["z"] for i in it)/mt:.2f})')
json.dump(dict(items=it, q_mcr=q_mcr, q_serv=q_serv, lmn_t=lmn_t, V360=V360, d_t=d_t, d_vent=d_vent, d_fill=d_fill, dT_tk=dT_tk, A_mojada=Aw, A_seca=Ad), open(os.path.join(SAL5, 'c5_combustible.json'), 'w'))
o.close()
