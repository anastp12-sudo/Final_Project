# -*- coding: utf-8 -*-
"""C5 ronda 2 (A4), parte 3: (a) escape de gases (ruta, diametro, contrapresion orientativa, masa), (b) bucle de descarga de refrigeracion vs ESC_MOT, (c) lineas de aceite con la ruta real de A3.
Geometria: modelo de A3 (agente3/c5_modelo.py, SOLO LECTURA; PYTHONDONTWRITEBYTECODE=1). Fichas D16 MH / ZF [NV]: todo lo del motor es [EST]. Sin regresiones (R2 n/a)."""
import sys, os, math
sys.dont_write_bytecode = True
from c5_comun import *
H3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'agente3'); sys.path.insert(0, H3)
import c5_modelo as M
o = Out('c5_r2_03_escape_bucle_aceite.txt')
o('== C5 ronda 2 (A4) parte 3: escape de gases, bucle de refrigeracion, aceite ==')
# ------------------------------------------------ (a) ESCAPE
o('\n-- A. Escape de gases de los 2 x D16 MH (551 kW @ 1 900 rpm) --')
o('  Estado previo: E3_ESCAPE_GASES = FALTA en C0/C1/C5. Acordado en C1 (A3-147 / A4-113 e1): boca >= 2,55 m (nivel de cubierta de popa) con cuello de ganso y antirretorno, porque la flotacion final de averia en el espejo llega a 1,72 m (E1+E2) y 2,01 m (T_LL): una boca a 1,5-1,9 m se sumerge. A3-147 propuso x 0,05-0,40, |y| 1,0-1,2, caño sobre cubierta (boca z ~2,90), 0,20-0,30 t [EST].')
m_air = 2755.0*1.18/3600.0           # kg/s (C5-27: 2 755 m3/h de aire de combustion, rho 1,18 a 25 C)
m_fuel = 139.4*0.84/3600.0           # kg/s al MCR (c5_01)
m_gas = m_air + m_fuel
o(f'  Gases por motor al MCR: aire {m_air:.3f} + combustible {m_fuel:.4f} = {m_gas:.3f} kg/s [aire de C5-27, EST; ficha NV]. Temperatura despues de la turbina ~ 500 C [EST, NV]; calor al escape ~31 % del combustible = 435 kW (balance de C5-21).')
cp_g = 1.10
# agua de inyeccion para bajar a 90 C con evaporacion parcial
q_gas = m_gas*cp_g*(500-90)
Tm = 25.0
m_w = q_gas/(4.19*(80-Tm))        # kg/s si el agua solo se calienta a 80 C (cota superior del agua necesaria sin evaporacion)
o(f'  Calor a quitar 500 -> 90 C: {q_gas:.0f} kW ; agua de mar necesaria (solo calentamiento 25 -> 80 C) {m_w:.2f} kg/s = {m_w*3.6:.1f} m3/h ({m_w*3.6/51.5*100:.0f} % de los 51,5 m3/h de la bomba del motor); con evaporacion parcial menos. Se adopta: escape HUMEDO con inyeccion de 15-20 m3/h de la descarga de refrigeracion en un codo de mezcla a la salida de la turbina (el resto sigue por la DN100 al espejo).')
o('  Escape SECO descartado: 500 C en DN200 exige aislacion a < 220 C superficial (HSC 7.5/10.2: lejos de aceite/combustible) y recorre E3-E2-E1 con servos, combustible y CO2; masa ~19 kg/m x 28 m = 0,5 t [EST] contra ~0,26 t del humedo. El humedo deja paredes a < 100 C.')
Tg = 90.0 + 273.15
rho_g = 101325.0/(287.0*Tg)
Qg = m_gas/rho_g*1.10     # +10 % de vapor de agua
L_tot, bends = 13.5, 5
for dn, di in (('DN200', 0.203), ('DN250', 0.254)):
    v = Qg/area(di); q = 0.5*rho_g*v*v
    K = 0.02*L_tot/di + bends*0.3 + 1.0 + 1.5 + 1.0     # tubo + codos + mezclador + cuello de ganso + salida
    dp = K*q*1.5                                          # x1,5 por flujo bifasico [EST]
    # columna de agua arrastrada en la subida al cuello de ganso (z 1,95 -> 2,90): fraccion de liquido en el tramo vertical
    for frac, nm in ((0.02, 'a plena carga (agua arrastrada, 2 % en volumen)'), (0.5, 'a ralenti (agua acumulada en la subida, 50 %)')):
        rho_m = (1-frac)*rho_g + frac*1025.0
        dz = 2.90 - 1.95
        dh = rho_m*g*dz
        o(f'  {dn} (DI {di*1000:.0f}): gas {Qg:.2f} m3/s -> v {v:.1f} m/s, q {q:.0f} Pa, K {K:.1f}, dp friccion bifasica {dp/1e3:.1f} kPa + subida {dz:.2f} m {nm}: {dh/1e3:.1f} kPa -> contrapresion {(dp+dh)/1e3:.1f} kPa')
o('  Lectura [EST ±40 %]: plena carga 2-6 kPa; a ralenti la subida de 0,95 m aporta hasta 5 kPa (a ralenti el caudal de gas es 1/10 y la perdida por friccion despreciable). Limite del D16 MH [NV; tipico de motores marinos 10 kPa]. DN250 deja margen en friccion y es la RECOMENDADA; DN200 solo si el limite fuera >= 10 kPa y el espacio lo exige. Pedido a A2: contrapresion maxima, temperatura de gas y Ø de salida de turbina del D16 MH (pubs.volvopenta, guia de instalacion).')
o('  Recomendacion de diseño (propuesta, A3 verifica trazado): una linea por motor; codo/mezclador de agua a la salida de la turbina (la parte inicial 1 m aislada); tubo/manguera de escape humedo DI 254 (acero inox 316L fino o manguera de silicona reforzada 4-5,5 kg/m) con pendiente descendente hacia popa (0,01), pasa BH2 y BH1 con pasamuros estancos de camisa, sube en x 0,15 a un cuello de ganso en cubierta de popa con antirretorno y deflector hacia popa (A3-147), sin silenciador de agua (lift muffler) por masa/espacio: queda [NV] si el D16 exige silenciador de nivel de ruido (acustica: 4.9 Ord. 4-17 no la fija en lo leido).')
# ruta candidata
def ruta(y, s=1, zr=1.95, OD=0.30):
    pts = [(6.45, s*y, zr), (5.5, s*y, zr-0.03), (2.0, s*y, zr-0.07), (0.60, s*y, zr-0.09), (0.15, s*y, zr-0.09), (0.15, s*y, 2.90)]
    return dict(serv='ESC', fun='escape', DN=250, OD=OD, mat='', pts=pts, flujo='')
o('\n  Verificacion de trazado con el modelo de A3 (OD 0,30 m = DI 254 + pared/camisa; margen 0,02 m):')
for s_ in (1, -1):
    for y in (1.30, 1.40, 1.50):
        P = ruta(y, s_)
        P_h = dict(P); P_h['pts'] = P['pts'][:5]       # tramo horizontal (el ascenso final atraviesa la cubierta por diseno)
        hits, cielo, casco = M.verificar('ESC', P_h)
        r = P['OD']/2; mind = 9.0; who = None; S1 = M.muestrear(P['pts'], 0.04)
        for k, Q in M.PIPES.items():
            for p in M.muestrear(P_h['pts'], 0.04):
                for q in M.muestrear(Q['pts'], 0.04):
                    d = math.dist(p, q) - r - Q['OD']/2
                    if d < mind: mind, who = d, k
        o(f'   {"estribor" if s_ > 0 else "babor   "} |y| {y:.2f} z 1,95: interferencias con equipos {dict((a, round(b, 2)) for a, b in hits.items()) or "ninguna"}; holgura al cielo {cielo:.3f} m; al casco {casco:.2f} m; a otras tuberias {mind:.3f} m ({who})')
o('  Lectura: a |y| 1,40 y z 1,95 (centro) el escape pasa sin tocar equipos; el limite es la tuberia I_BA3E / I_BA3B de BA3 (z 2,10 en E1, x 1,7-2,0) y F_T / F_X (babor): holgura 0,01-0,06 m con OD 0,30. ACCION A3: subir I_BA3E/I_BA3B de z 2,10 a z 2,25 (cielo local E1 ~2,38) y correr F_T; el tramo bajo la escotilla ESC_MOT (x 5,3-7,5, |y| 0,45-1,75) debe ser DESMONTABLE (brida) igual que el bucle de refrigeracion.')
# masas del escape
hose = 5.0   # kg/m manguera/tubo humedo DI 254 [EST]
L1 = 6.45 + 1.0     # x 6,45 -> 0,15 + subida
m_line = 2*(L1*hose + 12.0 + 14.0 + 2*4.0 + 6.0)     # tubo + codo-mezclador + cuello de ganso + 2 pasamuros + soportes
m_extra = 20.0 + 2*5*1.45                              # soportes/escudos + 2 derivaciones DN50 de inyeccion (5 m)
m_esc = m_line + m_extra
o(f'  MASA escape (2 lineas): tubo {2*L1*hose:.0f} + 2 codos-mezclador 24 + 2 cuellos de ganso 28 + 4 pasamuros 16 + soportes/escudos 20 + 2 derivaciones DN50 de inyeccion 15 = {m_esc:.0f} kg [EST ±35 %] (A3-147: 200-300 kg). ADOPTADO 200 kg (extremo inferior del rango de A3-147; con silenciador de ruido +40 kg c/u [NV]) en x 3,3, z 2,05 (en el neto C5 v2 como partida separada "escape"; NO estaba en C0: A3-147 no lo encontro y A4 tampoco).')
# ------------------------------------------------ (b) BUCLE
o('\n-- B. Bucle de descarga de refrigeracion (z 2,20, holgura 0,05 m al cielo, ventana de ESC_MOT) --')
zWL = 0.98
o(f'  Funcion del bucle: impedir el retorno de agua por la descarga hacia el motor (bajo la flotacion: motor z 0,73-2,18; flotacion de diseno {zWL} m) y el sifonamiento. Basta con que el punto alto de la descarga quede por encima de la flotacion de servicio escorada y en avería menor; el espejo (z 1,75) ya esta 0,77 m sobre la flotacion y la linea baja hacia popa sin puntos bajos.')
for apex in (2.20, 2.00, 1.95):
    for s_ in (1,):
        P = dict(M.PIPES['R_D_E']); P['pts'] = [(7.20, s_*0.52, 1.95), (7.20, s_*0.46, apex), (5.50, s_*0.46, apex-0.03), (2.00, s_*0.46, apex-0.10), (0.0, s_*0.46, 1.75)]
        hits, cielo, casco = M.verificar('R_D', P)
        o(f'  apice z {apex:.2f}: holgura al cielo {cielo:.3f} m, sobre la flotacion {apex-zWL:.2f} m ({math.degrees(math.atan((apex-zWL)/0.46)):.0f} grados de escora equivalente en |y| 0,46), interferencias {dict((a, round(b, 2)) for a, b in hits.items()) or "ninguna"}')
o('  PROPUESTA A4: bajar el apice a z 2,00 (R_D: (7,20; 0,52; 1,95) -> (7,20; 0,46; 2,00) -> (5,50; 0,46; 1,97) -> (2,00; 0,46; 1,90) -> espejo (0; 0,46; 1,75)): holgura al cielo ~0,25 m en vez de 0,05 m, 1,02 m sobre la flotacion de diseno. El tramo sobre ESC_MOT sigue siendo desmontable (brida) por la ventana de izado del motor. Efecto en pesos: ninguno. Esto resuelve la nota de A3-234 (bucle vs ESC_MOT) y deja de ser la holgura minima del arreglo.')
# ------------------------------------------------ (c) ACEITE
o('\n-- C. Aceite: manifold a babor de E2 (A3-235), longitud real y perdida --')
Lreal = sum(M.longitud(M.PIPES[k]['pts']) for k in ('L_B', 'L_X', 'L_TS', 'L_TL'))
o(f'  Longitud real de las 4 lineas Ø20x2 (rutas de A3): {Lreal:.1f} m (A4 conto 18 m con flexibles y ramales a 5 puntos): A4 conservador, se conserva su masa (como el combustible).')
Qb = 10.0/1000/60
for T, nu in ((15.0, 1.5e-4), (40.0, 9.0e-5), (70.0, 2.5e-5)):
    dp, v, Re, f = dp_linea(Qb, 0.016, Lreal/2 + 2.0, 4*0.75 + 1.0, RHO_OIL, nu)   # tramo mas largo: la mitad de la longitud + 2 m de flexibles
    o(f'  10 L/min, tramo mas largo {Lreal/2 + 2.0:.1f} m, {T:.0f} C: v {v:.2f} m/s, Re {Re:.0f}, dp {dp/1e3:.0f} kPa (bomba 300 kPa [EST]): {"OK" if dp < 300e3 else "NO"}')
o('  A3 acierta con la ubicacion (x 2,85-3,50, babor): ver la comprobacion de A4-229 en c5_r2_02. Observacion: la linea L_X cruza a estribor a z 2,20 (cielo local, holgura ~0,13) y las L_B/L_X recorren BAT a z 1,62 (0,22 m sobre las baterias): proteccion contra goteo sobre baterias (bandeja de goteo ya contada) [practica].')
o.close()
