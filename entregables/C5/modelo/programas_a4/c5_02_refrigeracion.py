# -*- coding: utf-8 -*-
"""C5.2 (A4): refrigeracion de los 2 x Volvo D16 MH (551 kW @ 1 900 rpm) y de los 2 reductores ZF 2050 A.
Normas: HSC 10.5 [V-local: medios adecuados para mantener las temperaturas dentro de los limites del fabricante], 10.3.9-10.3.11 y 10.8 [V-local]; Ord. 4-17 4.7.1/4.7.2 [V-local: alarmas y medidores];
reglas de descarga bajo cubierta de francobordo, MARPOL, Ord. 1/20, 3/05, 8/99: [NV]. Ficha D16 (calor cedido, caudal de agua de mar, volumenes): [NV] -> balance de energia [EST] con sensibilidad."""
from c5_comun import *
o = Out('c5_02_refrigeracion.txt')
o('== C5.2 REFRIGERACION (A4) ==')
P = 551.0; sfoc = 0.215
Ef = P*sfoc*42700/3600                       # kW de combustible
o(f'\n-- 1. Balance de calor por motor a MCR (rating 2: {P:.0f} kW @ 1 900 rpm) [EST +-25 %, ficha NV] --')
frac = {'agua de camisa + aceite del motor': 0.40*P, 'aire de sobrealimentacion (postenfriador)': 0.25*P, 'reductor ZF 2050 A (perdidas 3 % de P)': 0.03*P}
o(f'  Energia del combustible = {Ef:.0f} kW. Fracciones tipicas de diesel rapido sobrealimentado (practica; NO de la ficha): camisa+aceite 0,40 P, postenfriador 0,25 P, reductor 0,03 P.')
Qm = 0
for k, v in frac.items(): o(f'    {k:48s} {v:6.0f} kW'); Qm += v
o(f'    TOTAL cedido al agua de mar = {Qm:.0f} kW por motor ({Qm/P:.2f} P ; {Qm/Ef*100:.0f} % del combustible); resto: escape ~{0.31*Ef:.0f} kW, radiacion/convec. a E3 ~{0.03*Ef:.0f} kW')
cp_sw = 3.99
o('\n-- 2. Caudal de agua de mar (circuito abierto) --')
res = {}
for dT in (6.0, 8.0, 10.0):
    for fq in (0.75, 1.0, 1.25):
        Q = fq*Qm/(RHO_SW*cp_sw*dT)
        res[(dT, fq)] = Q
o('  Q = fq x Qcedido / (rho cp dT)  [m3/h por motor]; fq = +-25 % de incertidumbre del calor; dT = salto del agua de mar (<= 10 K, practica: evita incrustacion/ataque)')
for dT in (6.0, 8.0, 10.0):
    o(f'    dT {dT:4.1f} K: ' + '  '.join(f'fq {fq}: {res[(dT,fq)]*3600:5.1f}' for fq in (0.75, 1.0, 1.25)))
dT_d = 8.0
Q_d = 1.0*Qm/(RHO_SW*cp_sw*dT_d); Q_hi = 1.25*Qm/(RHO_SW*cp_sw*dT_d)
o(f'  ADOPTADO PARA DIMENSIONAR TUBERIAS: dT 8 K, calor +25 % -> {Q_hi*3600:.1f} m3/h = {Q_hi*1000:.1f} L/s por motor (nominal {Q_d*3600:.1f} m3/h = {Q_d*3600/P:.3f} m3/h por kW: practica 0,07-0.10 m3/h/kW). El caudal REAL lo fija la bomba del motor [NV]: las tuberias deben pasar el de la bomba (se pide a A2).')
o('  Alternativa descartada, refrigeracion por quilla (keel cooler): calor de camisa+aceite 0,40 P = %.0f kW; con U ~ 500 W/m2K y MLDT 15 K -> %.0f m2 por motor (%.0f m2 los dos = %.0f %% del fondo mojado 82 m2): INVIABLE en el fondo de un planeo con tunel; ademas el postenfriador exigiria igual agua de mar.' % (0.40*P, 0.40*P*1000/(500*15), 2*0.40*P*1000/(500*15), 2*0.40*P*1000/(500*15)/82*100))
o('  Se adopta: circuito CERRADO de agua-glicol (50 %) en cada motor con intercambiador de calor montado en el motor (configuracion estandar D16 MH [NV]) refrigerado por agua de mar; circuito de mar ABIERTO: toma de fondo -> valvula de fondo -> colador -> bomba del motor (acoplada) -> postenfriador/intercambiador/enfriador de aceite del reductor -> descarga.')
# ---------- 3. tuberias
o('\n-- 3. Tuberias de agua de mar (manguera reforzada con espiral + tubo Al; ISO 15540/15541 [NV]) --')
o('  Criterio de practica (SIN fuente en repo): aspiracion <= 2,0 m/s; impulsion/descarga <= 3,0 m/s (Al/PRFV/CuNi ~3).')
for d, nm in ((0.076, 'DI 76 (3")'), (0.089, 'DI 89 (3 1/2")'), (0.102, 'DI 102 (4")')):
    o(f'    {nm:16s}: v a {Q_hi*3600:.1f} m3/h = {vel(Q_hi,d):.2f} m/s ; a {Q_d*3600:.1f} m3/h = {vel(Q_d,d):.2f} m/s')
d_sw = 0.102
o(f'  ADOPTADO: DI 102 mm (4") en aspiracion y descarga: v {vel(Q_hi,d_sw):.2f} m/s a +25 % (<= 2,0 aspiracion).')
# aspiracion
L_a, K_a = 3.0, 1.5 + 0.15 + 2.0 + 3*0.5     # rejilla de la toma, valvula esferica pasaje total, colador tipo Y, 3 codos
dpa, va, Rea, fa = dp_linea(Q_hi, d_sw, L_a, K_a, RHO_SW, NU_SW)
o(f'  Aspiracion (toma -> bomba): L {L_a} m, sumaK {K_a:.2f} (rejilla 1,5 + valvula 0,15 + colador 2,0 + 3 codos): dp = {dpa/1e3:.2f} kPa = {dpa/(RHO_SW*g):.2f} m c.a. (criterio de practica <= 2 m c.a. de perdida en la aspiracion [NV: limite del fabricante])')
H_est = 0.4*RHO_SW*g*0 + (0.90 - 0.05)    # carga estatica de la bomba del motor (z ~0,9-1,2) sobre la flotacion: ver abajo
dep = dpa + RHO_SW*g*max(1.1 - 0.98, 0)
o(f'  Depresion en la boca de la bomba (bomba a z ~1,1 m sobre la quilla, flotacion de reposo 0,98 m; en planeo la presion del fondo es MAYOR: carga dinamica ~ {Delta_pc*g/(60.0):.1f} kPa si la superficie de apoyo ~60 m2 [EST]) = {dep/1e3:.1f} kPa = {dep/1e5:.2f} bar (limite de depresion de la bomba del motor [NV])')
# descarga
L_d = 7.5; K_d = 5*0.5 + 1.0 + 1.0         # 5 codos, retencion de chapaleta, salida
dpd, vd, Red, fd = dp_linea(Q_hi, d_sw, L_d, K_d, RHO_SW, NU_SW)
lift = 2.20 - 0.98
o(f'  Descarga: E3 -> espejo (L {L_d} m, sumaK {K_d}): dp = {dpd/1e3:.2f} kPa = {dpd/(RHO_SW*g):.2f} m ; bucle de seguridad en E3 a z 2,20 (sobre la flotacion {lift:.2f} m, no es sifon): carga de la bomba por tuberias = {(dpd+dpa)/(RHO_SW*g)+lift:.2f} m c.a. (+ perdidas internas del motor [NV]); retropresion en la salida: despreciable ({RHO_SW*g*0.0/1e3:.0f} kPa).')
o('  Descarga: 2 bocas (una por motor) DN100 por el ESPEJO, y = +-0,50, z 1,75 m (0,74 m sobre la flotacion de plena carga en el espejo, T_pp 1,014 m), con chapaleta antirretorno exterior y bucle interior a z 2,20: (a) sobre la flotacion, sin valvula de casco (no hay descarga bajo la linea de flotacion en servicio); (b) a popa de las helices (x 1,3): el agua de descarga no entra al tunel ni al flujo de las helices ni se airea su entrada; (c) a 21 kn el espejo esta seco (planeo).')
ang = math.degrees(math.atan((1.75-1.014)/ (0.50+0.0)))
o(f'    Escora a la que la boca (y 0,50, z 1,75) toca la flotacion de reposo con la boca del lado bajo: tg = (1,75-1,014)/0,50 -> {ang:.0f} grados (> 40 grados de K8): la boca queda sobre el limite de K8 (con z 1,45 serian 41 grados: se subio a 1,75); A7 la incluye en la lista de aberturas de C1 como abertura con chapaleta.')
o('  Ord. 5/03 (Apendice I 1.3.13, texto local OM_5-03_PNA_Francobordo.txt l. 596-613 [V-local]): (a) toda descarga que atraviese el casco desde espacios bajo la cubierta de trabajo lleva medios accesibles contra la entrada de agua: normalmente VALVULA AUTOMATICA DE RETENCION con medio seguro de cierre accionable desde lugar accesible e INDICADOR abierta/cerrada (no se exige si el tubo es de espesor suficiente y no hay riesgo de ingreso); (b) en maquinas tripuladas las tomas y descargas principales y auxiliares esenciales pueden tener el mando en su lugar, accesible y con indicador; (c) accesorios del forro y valvulas de ACERO, BRONCE u otro material DUCTIL APROBADO, y tramos entre forro y valvula de acero (en buques no de acero la Administracion puede aprobar otros). Ap. I 1.4.7 (texto de embarcaciones de rada < 18 m, referencia): valvula de cierre en toda toma/descarga y de no retorno si la boca esta a < 350 mm de la flotacion; en escapes humedos tramo a >= 350 mm sobre la flotacion.')
o('  APLICACION (propuesta): (1) valvulas de fondo y de descarga de BRONCE (o bronce-aluminio) con cuerpo aislado del casco de Al por aislantes dielectricos; Marelon/compuesto NO es "acero, bronce u otro material ductil" -> solo con aprobacion de Prefectura; (2) los tramos pasacasco son tubo corto de Al 5083 soldado al forro (aprobacion de la Administracion: buque no de acero) y valvula a continuacion; (3) cada descarga (2 de refrigeracion DN100 y 1 de achique DN50 en el espejo, a 0,74 m sobre la flotacion > 350 mm) con valvula de retencion de cierre positivo accesible e indicador, ademas de la chapaleta exterior; (4) en E3 (tripulada ocasionalmente) los mandos pueden estar en el lugar (1.3.13 b): valvulas de fondo con vastago prolongado hasta el piso (HSC 10.3.9) e indicador. MARPOL, Ord. 1/20, 3/05 y 8/99: [NV].')
# ---------- 4. toma de fondo
o('\n-- 4. Tomas de fondo (cajones de mar) y tunel/ejes paralelos --')
c = C.Casco()
for x in (6.0, 6.5, 7.0, 8.0, 9.0):
    zk = float(c.zk(x)); sk = c.seccion(x); hc, zc = float(sk[1][0]), float(sk[1][1])
    zb = lambda y: zk + (zc-zk)*min(abs(y)/hc, 1)
    o(f'    x {x:4.1f}: quilla z {zk:.3f}; fondo en y 0,30: z {zb(0.30):.3f}; y 0,55: z {zb(0.55):.3f}; pantoque y {hc:.2f} z {zc:.3f}; hueco bajo el piso de E3 (z 0,70) en crujia {0.70-zk:.2f} m, en y 0,30 {0.70-zb(0.30):.2f} m')
A_pipe = area(d_sw)
for fr in (2.5, 3.0, 4.0):
    A_net = fr*A_pipe; A_gross = A_net/0.5
    o(f'    Rejilla con relacion de area neta {fr} x area del tubo ({A_pipe*1e4:.0f} cm2): neta {A_net*1e4:.0f} cm2, bruta (50 % abierta) {A_gross*1e4:.0f} cm2 = {math.sqrt(A_gross)*1000:.0f} x {math.sqrt(A_gross)*1000:.0f} mm; velocidad de pasaje a +25 %: {Q_hi/A_net:.2f} m/s')
o('  ADOPTADO (propuesta): 2 cajones de mar de aluminio soldados al fondo (uno por motor, SC_E y SC_B) en x 6,10-6,60, |y| 0,15-0,50 (bajo el piso del pasillo entre motores, hueco >= 0,5 m), rejilla enrasada con el forro de 230 x 230 mm (relacion de area neta 3,2), valvula de fondo de pasaje total DN100 de BRONCE con aislante dielectrico (Ord. 5/03 Ap. I 1.3.13 c), vastago prolongado hasta el piso (HSC 10.3.9: vastagos de valvulas de toma de mar prolongados hasta sobre el piso), colador Y tipo cesto de limpieza desde el pasillo, y una conexion DN65 en cada cajon para la bomba de incendio/achique (ver C5.4).')
o('  Ubicacion en x 6,1-6,6: (i) a proa del eje de salida (x 3,66) y de la helice (x 1,3) en el tunel (tunel x <= 3,0): no capta la estela ni burbujas del tunel; (ii) con trimado dinamico 4 grados y Lk ~ Lw (C0), el fondo en x 6-7 esta mojado y a presion >= la hidrostatica; (iii) a >= 0,5 m del pozo de sentinas x 8,8-9,4; (iv) cada cajon debajo del lado del motor que sirve (y +-0,3) con interconexion cruzada DN65 solo para incendio/achique.')
o('  Ejes paralelos (y = +-1,10, ejes con inclinacion 7,33 grados, prensaestopas en BH2 a z 0,77): las lineas de mar y descarga van a y = +-0,45-0,50 (corredor central de 1,10 m, sobre el piso o bajo el), sin cruzar los ejes; en E2 pasan por encima de BAT_E/BAT_B (z 0,9-1,4; a y 0,45-1,15): tendido aereo a z 1,6-2,2 con soportes a BH2 (pasamamparos DN100 estancos a z ~2,0). Fuera del tunel: SIN descargas ni tomas dentro de x 0-3,0 (zona de helices).')
Q_sello = 5.0/1000/60
o(f'  Cierre del eje en BH2 (prensaestopas de empaquetadura o cierre mecanico tipo PSS [NV]): refrigeracion/lubricacion con 5 L/min [EST] = {Q_sello*3600:.2f} m3/h por derivacion DN12 desde la impulsion de la bomba de mar de cada motor (v = {vel(Q_sello,0.010):.2f} m/s en DI 10) ; el cojinete del arbotante (x 1,875) se lubrica por agua de mar circulante (cutless).')
o('  Galvanico (casco Al 5083): seacocks y bridas con aislacion dielectrica, tuberia de mar en Al 5083/6061 o manguera; sin cobre/bronce en contacto con el casco; ánodos Al-Zn-In en cajones (A4 C3 anotó ánodos) [practica].')
# ---------- 5. ventilacion E3 (dato para A3)
o('\n-- 5. DATO PARA A3 (no pedido): aire de combustion y ventilacion de E3 (HSC 10.6/10.7; hoy "FALTA" en C1) [REF] --')
m_air = 6.0*P/3600            # kg/s por motor (6,0 kg/kWh, motor diesel sobrealimentado) [EST]
V_air = m_air/1.2*3600
Qrad = 0.02*Ef*2           # kW los dos motores (2 % del combustible por motor, escapes aislados) [EST]
dTv = 20.0
V_rad = Qrad/(1.006*dTv)/1.2*3600
V_tot = max(2*V_air, 2*V_air*0 + V_rad + 0.0)
o(f'  Aire de combustion: {m_air:.2f} kg/s = {V_air:.0f} m3/h por motor ({2*V_air:.0f} m3/h los dos) a 1,2 kg/m3. Calor a E3 (2 % del combustible por motor, escape aislado) = {Qrad:.0f} kW -> {V_rad:.0f} m3/h para dT 20 K. El aire de combustion ya enfria: caudal total ~ {max(2*V_air, V_rad):.0f} m3/h con {max(2*V_air,V_rad)/V_air/2:.1f} x el de combustion; entrada a 4 m/s: {max(2*V_air, V_rad)/3600/4:.2f} m2 de abertura neta (E3 mide ~40 m3: {max(2*V_air, V_rad)/40:.0f} renov/h); salida a 6 m/s con ventiladores detenibles desde fuera y mariposas (HSC 7.6.2/7.6.4 y CO2 7.7.3.3.5) [A3: aberturas en la caja del mamparo de popa de cabina |y| 0,5-0,9, A3-221; verificar con ficha de aire del D16 NV].')
json.dump(dict(Qm=Qm, Q_hi=Q_hi, Q_d=Q_d, d_sw=d_sw, dpa=dpa, dpd=dpd, V_air=V_air, V_rad=V_rad), open(os.path.join(SAL5, 'c5_refrigeracion.json'), 'w'))
# ---------- 6. masas
o('\n-- 6. Masas y centros (lista; agua incluida en tuberias llenas) [EST +-30 %] --')
it = []
def add(n, m, x, z, y=0.0): it.append(dict(n=n, m=m, x=x, y=y, z=z)); o(f'  {n:76s} {m:6.1f} kg  x {x:5.2f} y {y:+5.2f} z {z:4.2f}')
m_hose = 3.0                                   # kg/m manguera DI 102 reforzada (vacia) [EST]
Lh_a, Lh_d = 2*3.0, 2*7.5
add('mangueras DI 102 reforzadas: aspiracion 2 x 3 m + descarga 2 x 7,5 m', (Lh_a+Lh_d)*m_hose, 5.0, 1.4)
add('agua de mar en mangueras (DI 102 llena: 8,4 kg/m; descarga 70 % llena)', (Lh_a + 0.7*Lh_d)*area(d_sw)*RHO_SW, 5.0, 1.4)
add('2 cajones de mar Al + rejilla + anodos', 2*14.0, 6.35, 0.35)
add('2 valvulas de fondo DN100 de bronce + vastago prolongado + indicador', 2*9.0, 6.35, 0.55)
add('2 coladores Y DN100', 2*6.0, 6.35, 0.8)
add('2 valvulas de retencion de cierre positivo DN100 (bronce) + 2 chapaletas + 2 pasacascos Al + 2 pasamamparos', 2*8.0+2*3.0+2*2.5+2*2.0, 0.6, 1.7)
add('2 intercambiadores/enfriador de aceite ZF 2050 A (externos) + lineas', 2*10.0, 7.0, 1.0)
add('derivaciones DN12 a sellos de eje + valvulas', 2*1.5+2.0, 5.6, 0.9)
add('refrigerante glicol 50 % en circuitos cerrados (2 x 60 L [EST] x 1,06)', 2*60*1.06, 7.75, 1.3)
add('soportes, abrazaderas, aislantes dielectricos, anodos', 14.0, 5.5, 1.2)
mt = sum(i['m'] for i in it)
o(f'  TOTAL refrigeracion (sin motor) = {mt:.0f} kg (centro x {sum(i["m"]*i["x"] for i in it)/mt:.2f}, z {sum(i["m"]*i["z"] for i in it)/mt:.2f})')
json.dump(dict(items=it), open(os.path.join(SAL5, 'c5_refrigeracion_items.json'), 'w'))
o.close()
