# -*- coding: utf-8 -*-
"""C5.4 (A4): achique, lastre (no aplica: justificacion) e incendio (bomba, colector, hidrantes, mangueras; CO2 ya dimensionado en C4).
Normas [V-local]: Codigo NGV 2000/HSC 10.3 (achique; 10.3.4-10.3.15), 10.4 (lastre), 10.9/10.10 (cargas: 2 bombas), 7.7.5 (bombas de incendio), 7.7.3 (CO2), 7.5.3 (valvulas), 7.9 (planos);
ABS HSC 7/2/3 "Bilge System Trials" [V-local]; Ord. 4-17 Ag. 3 (Lucha contra incendio: DEROGADO por Ord. 3/05; Lucha contra inundacion: DEROGADO por Ord. 8/99): [NV] 3/05, 8/99, MARPOL, ABS HSC Part 4 Ch. 4 (tuberias/bombas)."""
from c5_comun import *
o = Out('c5_04_achique_lastre_incendio.txt')
o('== C5.4 ACHIQUE, LASTRE E INCENDIO (A4) ==')
# ------------- ACHIQUE
o('\n-- 1. ACHIQUE: colector y bombas (HSC 10.3.5/10.3.6/10.10.1 [V-local]) --')
for L, nm in ((19.5, 'Lw (flotacion)'), (19.58, 'L de reglas 0,96 L85 (A3-16)'), (21.0, 'LOA')):
    d = 25 + 1.68*math.sqrt(L*(6.0+2.45))
    o(f'  L = {L} ({nm}), B = 6,00, D = 2,45: d = 25 + 1,68 sqrt(L (B+D)) = {d:.1f} mm')
d_calc = 25 + 1.68*math.sqrt(19.58*(6.0+2.45))
d_col = 0.050
Qmin_col = area(d_col)*2.0*3600
o(f'  ADOPTADO: colector DN50 (DI {d_col*1000:.0f} mm >= {d_calc:.1f}; HSC 10.3.6 permite redondear a la medida normalizada mas proxima). Cada bomba del colector debe mover agua a >= 2 m/s (10.3.5): Q >= pi/4 x {d_col}^2 x 2 = {Qmin_col:.1f} m3/h (HSC 7.7.5: incendio >= 25 m3/h y >= 2/3 de la de achique: rige 25).')
o('  10.10.1 (nave de carga): 2 bombas a motor conectadas al colector, una puede ser de propulsion; 10.3.4 las autocebantes pueden servir para incendio/servicio general (nunca combustible). 10.3.8: aspiracion de emergencia de sentina en E3 conectada a la MAYOR bomba a motor que no sea de achique, ni de propulsion ni de aceite.')
o('  ADOPTADO: BA1 y BA2 = bombas centrifugas AUTOCEBANTES de 25 m3/h a 3,5 bar (mismas que incendio), accionadas por TOMA DE FUERZA de cada motor (ME_E, ME_B: fuentes independientes); BA3 = electrobomba de emergencia 24 V de 10 m3/h a 2,5 bar en E1 (fuera de E3; incendio/achique) ; BA4 = bomba de membrana 24 V de servicio de 1,2 m3/h para sentinas de E3/E2 hacia separador/tanque SENTINAS_LODOS. 3 bombas a motor (>= 2 exigidas) en 3 fuentes de energia distintas (motor E, motor B, baterias).')
d_ram = {'E1 servo/timones': (0.032, 2.0), 'E2 auxiliares/tanques': (0.040, 3.5), 'E3 maquinas': (0.040, 4.5), 'E4 alojamiento': (0.032, 4.0), 'E5 panol': (0.032, 4.0), 'E6 pique/caja cadenas': (0.025, 1.2)}
o('  Ramales de aspiracion (10.3.7: >= 25 mm, con coladores; el reglamento deja el diametro a la Administracion; practica SOLAS-like 25+2,16 sqrt(l (B+D)) [NV] para comparar) y caudal por ramal a 3 m/s (valvula de retencion en cada ramal, 10.3.15):')
for nm, (d, l) in d_ram.items():
    dref = 25 + 2.16*math.sqrt(l*(6.0+2.45))
    o(f'    {nm:24s} l {l:3.1f} m: practica-ref {dref:5.1f} mm ; adoptado DI {d*1000:.0f} mm -> {vel(8.0/3600,d):.2f} m/s a 8 m3/h (min. HSC 10.3.14) ; caudal a 3 m/s = {area(d)*3*3600:.1f} m3/h')
o('  E6 (pique de proa, a proa de alojamientos: 10.3.14 la exime de bomba sumergible) y caja de cadenas: se achican con el colector DI 25 (E6 SOLO por gravedad al mar via retencion para la caja de cadenas, A3-228) y una bomba manual de diafragma de cubierta para el pique; E4/E5 por el colector.')
o('  Aspiracion de emergencia de E3 (10.3.8): DN65 (DI 66) directa desde la sentina de E3 a la aspiracion de BA1/BA2 con valvula de retencion de cierre positivo; v = %.2f m/s a 25 m3/h. Mismo DN65 en los cajones de mar (conexion de incendio/achique) y en la aspiracion de las bombas (colector de aspiracion DN65 con valvulas de 3 vias: mar / sentina E3 / colector DN50).' % vel(25/3600, 0.066))
o('  Descarga del colector de achique: DN50 por el ESPEJO a y +-0,60, z 1,75 (con valvula de retencion de cierre positivo accesible e indicador, Ord. 5/03 Ap. I 1.3.13 a [V-local], chapaleta exterior y bucle interior a z 2,20), igual criterio que la de refrigeracion (la boca toca la flotacion a 56 grados > 40 de K8); una descarga al costado sobre la flotacion a y 2,6 m quedaria a solo 13 grados (z 1,6 - T 1,0 = 0,6 m / 2,6 m): se DESCARTA. Total de pasacascos en el espejo: 2 de refrigeracion DN100 + 1 de achique DN50 (+ 1 de BA3 en E1 DN50).')
o('  Separador de sentinas 15 ppm y control de contenido de hidrocarburos: MARPOL Anexo I Reg. 14/16 y Ord. 1/20 [NV]. Propuesta: sentinas de servicio de E3/E2/E1 -> BA4 -> filtro coalescente/separador 15 ppm (0,5-1,2 m3/h) -> SENTINAS_LODOS (100 L) -> conexion de descarga a tierra en cubierta; la descarga al mar por BA1/BA2/BA3 es SOLO de emergencia (inundacion) con valvula de tres vias sellable. [A Ana: pedir MARPOL Anexo I y reglas de descargas de hidrocarburos, Ord. 1/20 y 8/99.]')
# ---- escenarios
o('\n-- 2. Verificacion por escenarios de ingreso de agua (el HSC no da caudal por tiempo: criterio propio, NO reglamentario) --')
cas = C.Casco()
def espacio(nm, x1, x2, z1, z2, y=(-4, 4)): return TQ.Espacio(nm, x1, x2, y[0], y[1], z1, z2, fluido='aire', rho=0.0012, f_estr=1.0, llenado_max=1.0, inutil_frac=0.0, tipo='local')
def Vbajo(x1, x2, z1, h): return float(espacio('v', x1, x2, -1.0, z1).props(h)['V'])
vol = {}
for nm, (x1, x2, zp) in {'E1': (0.0, 2.0, 1.0), 'E2': (2.0, 5.5, 0.9), 'E3': (5.5, 10.0, 0.7), 'E4': (10.0, 14.0, 0.36), 'E5': (14.0, 18.0, 1.0)}.items():
    Vb = Vbajo(x1, x2, zp, zp+0.01); vol[nm] = Vb
    o(f'    {nm}: volumen bruto bajo el piso (z {zp}) = {Vb:.2f} m3 (neto ~{0.6*Vb:.2f} m3 por estructura/maquinas [EST]) ; tiempo con BA1 (25 m3/h) {Vb*0.6/25*60:.1f} min, con BA3 (10) {Vb*0.6/10*60:.1f} min')
V3 = espacio('E3', 5.5, 10.0, -1.0, 2.6)
def nivel(Vq):
    lo, hi = 0.0, 2.4
    for _ in range(60):
        m = (lo+hi)/2
        if float(V3.props(m)['V'])*0.85 < Vq: lo = m
        else: hi = m
    return lo
H_wl = 0.98
esc = []
d_hose = 0.102; dz_valve = 0.60
Q1 = 0.6*area(d_hose)*math.sqrt(2*g*(H_wl-dz_valve))*3600
esc.append(('rotura total de una manguera de mar DN100 junto a la valvula de fondo (z 0,6 m, carga estatica 0,38 m)', Q1))
d_h = 0.050; esc.append(('agujero de 50 mm en el fondo de E3 (z 0,10, carga 0,88 m, no es reglamentario)', 0.6*area(d_h)*math.sqrt(2*g*0.88)*3600))
eje = math.pi*0.075*0.003
esc.append(('falla del cierre del eje (corona 3 mm, z 0,77, carga 0,21 m) por eje', 0.6*eje*math.sqrt(2*g*0.21)*3600))
cap = {'BA1': 25, 'BA2': 25, 'BA3': 10, 'BA4': 1.2}
Qcol = area(0.050)*3.0*3600
o(f'  Capacidad instalada de achique en E3 con el colector DN50 limitado a 3 m/s = {Qcol:.1f} m3/h por linea; por la aspiracion de emergencia DN65 hasta 25 m3/h; BA1+BA2 simultaneas por DN65 + DN50 = ~{25+Qcol:.0f} m3/h.')
for nm, Q in esc:
    o(f'  {nm}: ingreso {Q:.1f} m3/h = {Q/3600*1000:.1f} L/s')
Q1s = esc[0][1]
for tcierre in (30, 60, 120):
    Vin = Q1s/3600*tcierre*1.0
    o(f'    manguera DN100 abierta {tcierre} s hasta cerrar la valvula de fondo (sin bombas): {Vin:.2f} m3 -> nivel en E3 (neto 0,85 del volumen) z = {nivel(Vin):.2f} m (piso z 0,70; base de motores z 0,73)')
o(f'    Con BA1 (25 m3/h por la aspiracion de emergencia) el caudal neto de ingreso {Q1s-25:.1f} m3/h: el nivel crece lento y se estabiliza al cerrar la valvula; con BA1+BA2 ({Q1s-50:+.1f}) el ingreso queda superado. Esto justifica: (i) valvulas de fondo ACCESIBLES y cerrables desde el piso del pasillo, (ii) alarma de nivel en E3 en dos etapas (z 0,45 aviso; z 0,60 alarma alta), (iii) bomba de emergencia por la bomba mayor (10.3.8).')
# ------------- LASTRE
o('\n-- 3. LASTRE: NO APLICA (HSC 10.4 [V-local] solo regula las naves que lo tienen) --')
dR = 0.12*9.81; dPB = dR*10.8/0.62
o(f'  Justificacion: (1) lancha de planeo/semiplaneo de 34,4 t donde cada tonelada de lastre costaria resistencia y potencia (R/Delta = 0,12 [REF]: +1 t = +{dR:.2f} kN a 21 kn = ~+{dPB:.0f} kW al freno, {dPB/977*100:.1f} % de la potencia de servicio, con la autonomia ya justa en +1,6 %) y agravaria el slamming; (2) ninguna condicion de carga lo requiere: GMc >= 2,368 m (E3-C5; regla 2,25-2,30) y K1-K9 CUMPLEN en las 18 condiciones SIN lastre (C4 v3.1, c4_k1k9_v3.csv); el desplazamiento solo varia por consumibles (porte 5,8 t, 17 % de Delta); (3) la unica fuente de asiento/escora es el combustible: asiento por popa 7,9 cm (limite 17 cm) y escora gobernada por el trasiego entre TF_E y TF_B (C5.1, 1 grado = 0,73 t de desbalance); (4) HSC 10.4.1: no se transporta agua de lastre en tanques de combustible: se cumple (no hay lastre). Consecuencia: NO hay tanques, bombas ni tomas de lastre; el "plano de achique y lastre" lleva esta nota y el trasiego de combustible como unica via de compensacion de escora.')
# ------------- INCENDIO
o('\n-- 4. INCENDIO: bombas, colector, hidrantes y mangueras (HSC 7.7.5 [V-local, F67]) --')
Qb = 25.0; Qj = Qb/2
v_nozzle_p = 250e3
Dn = math.sqrt(Qj/3600/(0.97*math.sqrt(2*v_nozzle_p/RHO_SW))*4/math.pi)
o(f'  Chorro por hidrante = {Qj:.1f} m3/h ({Qj/3.6:.2f} L/s) a 250 kPa en la lanza [practica: no figura la presion en F67/HSC leido -> [NV]]: boquilla Q = 0,97 A sqrt(2 dp/rho) -> Ø {Dn*1000:.1f} mm.')
d_h = 0.038
dpm, vh, Reh, fh = dp_linea(Qj/3600, d_h, 15.0, 2*0.3, RHO_SW, NU_SW, eps=0.15e-3)
d_main = 0.066
Lp, Kp = 12.0, 6*0.5 + 2*0.15 + 2.0
dpp, vp, Rep, fp = dp_linea(Qb/3600, d_main, Lp, Kp, RHO_SW, NU_SW)
dz_hyd = 3.00 - 0.90
dp_tot = 250e3 + dpm + dpp + RHO_SW*g*dz_hyd + 15e3
o(f'  Manguera Ø38 (1 1/2") de 15 m a {Qj:.1f} m3/h: v = {vh:.2f} m/s, dp = {dpm/1e3:.0f} kPa ; colector DN65 (DI 66) de {Lp:.0f} m a {Qb} m3/h: v = {vp:.2f} m/s (<= 3,0), dp = {dpp/1e3:.0f} kPa ; elevacion bomba-hidrante {dz_hyd:.1f} m = {RHO_SW*g*dz_hyd/1e3:.0f} kPa ; valvula de hidrante/lanza 15 kPa')
o(f'  Presion de descarga de la bomba = 250 + {dpm/1e3:.0f} + {dpp/1e3:.0f} + {RHO_SW*g*dz_hyd/1e3:.0f} + 15 = {dp_tot/1e3:.0f} kPa -> adoptada 350 kPa (3,5 bar) a 25 m3/h')
Ph = Qb/3600*350e3
o(f'  Potencia hidraulica = {Ph:.0f} W ; al eje (eta 0,55) = {Ph/0.55/1e3:.1f} kW por bomba = {Ph/0.55/1e3/551*100:.2f} % de un motor; par a 1 900 rpm = {Ph/0.55/(1900*2*math.pi/60):.0f} N m [la TOMA DE FUERZA del D16 MH y su par maximo: NV, pedir a A2].')
o('  Alternativa si el D16 MH no admite toma de fuerza: bomba con embrague electromagnetico a polea frontal; o electrobomba: 4,4 kW = 4400/(0,85 x 24) = 216 A a 24 V (excede un alternador de 110 A y el banco de 200 Ah en 30 min = 108 Ah, i.e. 54 % de la capacidad: NO recomendable); o motobomba diesel independiente 5-6 kW (~70-90 kg, tanque propio, otro "espacio" a clasificar): decide Ana.')
Qe = 10.0
Ph_e = Qe/3600*250e3
o(f'  BA3 (electrobomba de emergencia en E1, 24 V): {Qe} m3/h a 250 kPa -> hidraulica {Ph_e:.0f} W, electrica ~{Ph_e/0.45:.0f} W = {Ph_e/0.45/24:.0f} A a 24 V ({Ph_e/0.45/24*0.5:.0f} Ah en 30 min = {Ph_e/0.45/24*0.5/200*100:.0f} % del banco de 200 Ah): un chorro de {Qe/2:.1f} m3/h con lanza Ø10 mm; suministra incendio si el fuego en E3 detiene ambos motores (HSC no pide bomba de emergencia para cargas pequeñas; ver [NV] Ord. 3/05).')
o('  Colector principal de incendio DN65 en Al 5083/6061 (o CuNi 90/10 con bridas dielectricas) desde las aspiraciones/descargas de BA1-BA2 (x ~7,0, junto a los motores) hacia H1 (x 5,9; y +1,9), H3 (x 1,8; y -1,9) y H2 (x 13,4; y +1,9); valvulas de aislacion en BH2, BH3 y a cada hidrante; la BA3 alimenta el mismo colector por una valvula de retencion en E1; las valvulas de hidrante son de angulo con union (Storz/Barcelona [NV]) de DN40; 3 mangueras de 15 m Ø38 con lanza de doble efecto (HSC 7.7.5: 10-15 m en maquinas, <= 20 en otros) y una conexion internacional a tierra [NV: aplicabilidad a 21 m].')
o('  Cobertura: ya verificada en C4 (`c4_incendio.py` seccion 7: 3 bocas, alcance 23 m): se mantiene.')
o('  CO2 (C4 ya dimensionado: 2 x 45 kg, 34,4 kg/descarga, 40 % de 48,2 m3; aislacion 75,5 m2; 385 kg): en C5 solo se dibuja: cofre x 4,3-5,1, y -2,35...-2,85 -> tubo de acero DN20 Sch 80 hasta la valvula selectora E3/E2 en cubierta (x 5,2) y de ahi a E3 (por ESC_E3) y a E2 (por ESC_AUX); caudal minimo 0,85 x 34,4 kg / 120 s = %.3f kg/s (HSC 7.7.3.4.4); diametros de tuberia y toberas con el calculo de flujo del fabricante (NFPA 12 / FSS cap. 5 [NV]); mando doble con llave rompible, aviso 30 s (>= 20 s), presostato de parada de motores y ventiladores y cierre de mariposas/tomas de aire de E3 y E2.')
# ------------- instrumentos y alarmas
o('\n-- 5. Alarmas y cargas electricas de C5 (verificacion de A3-C0-15: 2 alternadores 24 V x 110 A [ficha D16 Volvo: 24 V 110 A], banco 200 Ah) --')
cargas = [('transmisores de nivel de 2 TF + 2 de aceite + sentinas (8 flotadores) + panel de alarma', 0.040, 'continua'), ('indicadores/sensores (presion y temp. aceite, reductores, agua) y alarmas Ord. 4-17 4.7', 0.030, 'continua'),
          ('solenoides/relays de parada de combustible', 0.010, 'continua'), ('bomba de trasiego de combustible 24 V', 0.170, 'intermitente 0,3 h/semana'), ('bomba de trasiego de aceite 24 V', 0.145, 'intermitente'),
          ('BA4 bomba de membrana sentinas 24 V', 0.150, 'intermitente (5 min/h)'), ('BA3 electrobomba de emergencia (incendio/achique) 24 V', 1.55, 'emergencia 30 min')]
Pc = sum(c[1] for c in cargas if c[2] == 'continua')
for nm, P, mod in cargas: o(f'    {nm:90s} {P*1000:6.0f} W  ({mod})')
o(f'  Carga CONTINUA de C5 = {Pc*1000:.0f} W (+ BA4 media 12 W): <= 0,15 kW usados en el consumo de C5.1; el total medio navegando 1,9 + {Pc+0.012:.2f} = {1.9+Pc+0.012:.2f} kW << 2 x 24 V x 110 A = {2*24*110/1000:.1f} kW (alternador a 28 V: {2*28*110/1000:.1f} kW). Emergencia: + BA3 {1.55:.2f} kW = {1.9+Pc+1.55:.2f} kW < {2*28*110/1000:.1f} kW: CUMPLE.')
o('  Alarmas (HSC 10.3.12; Ord. 4-17 4.7.1): nivel alto de sentinas en E1, E2, E3 (2), E4, E5, E6 -> panel unico en timoneria; baja presion de aceite/alta temperatura de agua de cada motor (visual y sonora, timoneria y E3); nivel bajo/alto de TF_E y TF_B; presostato de CO2; bomba de incendio PTO en marcha. Todas con prueba funcional en puerto (ABS HSC 7/2/3 "Bilge System Trials": prueba de TODOS los elementos incl. aspiraciones de emergencia y mandos [V-local]).')
# ------------- masas
o('\n-- 6. Masas y centros [EST +-30 %] --')
it = []
def add(n, m, x, z, y=0.0): it.append(dict(n=n, m=m, x=x, y=y, z=z)); o(f'  {n:78s} {m:6.1f} kg  x {x:5.2f} y {y:+5.2f} z {z:4.2f}')
rho_al = 2660.0
kg_main = tubo_masa(0.072, 0.003, rho_al)
add('colector de incendio DN65 Al (22 m) + agua dentro', 22*kg_main + 22*area(0.066)*RHO_SW, 7.0, 1.8)
add('colector de achique DN50 Al (20 m) + ramales DI 32-40 (14 m) + retenciones', 20*tubo_masa(0.056, 0.003, rho_al) + 14*tubo_masa(0.044, 0.003, rho_al) + 8*0.9, 6.0, 0.6)
add('2 bombas PTO autocebantes 25 m3/h (c/u 14 kg + soporte + toma de fuerza 7 kg)', 2*(14.0+7.0+3.0), 7.2, 1.0)
add('electrobomba de emergencia 24 V 10 m3/h en E1 + tuberia y retencion', 12.0+6.0, 1.2, 1.2)
add('bomba de membrana de sentinas 24 V + filtro/separador 15 ppm', 5.0+14.0, 8.2, 0.9)
add('3 hidrantes DN40 + 3 mangueras Ø38 x 15 m con lanza (7,5 + 3 + 2 kg c/u)', 3*(1.8+7.5+3.0+2.0), 6.5, 2.4)
add('valvulas: 6 de aislacion DN65, 6 de aspiracion de 3 vias, 8 de ramal con retencion', 6*3.5+6*4.0+8*1.2, 6.5, 1.0)
add('pasamamparos DN65/DN50/DN32 en BH1-BH3 (6) + 1 descarga de achique en el espejo (retencion de cierre positivo + chapaleta + pasacasco)', 6*1.5+9.0, 3.5, 1.5)
add('8 flotadores de sentina + panel de alarmas + cableado', 8*0.25+4.0, 6.0, 1.0)
add('conexion de descarga a tierra (aceite/sentinas) + bomba manual del pique', 6.0, 17.0, 2.0)
add('soportes, abrazaderas, aislantes dielectricos, bandejas', 18.0, 6.0, 1.2)
mt = sum(i['m'] for i in it)
o(f'  TOTAL achique + incendio (sin CO2 ni extintores ni deteccion de C4) = {mt:.0f} kg')
o('  C4-15 ya incluye "2 motobombas + piping + 3 hidrantes" 85 kg y "mangueras" 25 kg = 110 kg [EST]: se RESTAN (no se cuenta dos veces); la parte de achique es nueva (C0 la tenia en el global de 0,40 t de tuberias).')
json.dump(dict(items=it, Pc=Pc, d_col=d_col, vol=vol, Q1=Q1s), open(os.path.join(SAL5, 'c5_achique_incendio.json'), 'w'))
o.close()
