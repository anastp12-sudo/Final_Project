# -*- coding: utf-8 -*-
"""C4.3 (A4, C4.3.1-C4.3.3, C4.3.7): clasificacion de locales, divisiones, extincion fija (CO2 por HSC 7.7.3.4; alternativas HFC-227ea / FK-5-1-12 por balance de masa),
detectores, extintores, bombas/hidrantes, aislacion y pesos. Fuentes: HSC cap. 7 [V-local, l.2860-4640], F67, F68. Lo no leido (cuadros 7.4-1/2, FSS, NFPA 2001, Ord. 3/05) = [NV].
Sin regresiones."""
import math
from c4_comun import *
o = Out('c4_incendio.txt')
c = C.Casco()
def espacio(nm, x1, x2, z1, z2, y=(-4, 4)):
    return TQ.Espacio(nm, x1, x2, y[0], y[1], z1, z2, fluido='aire', rho=0.0012, f_estr=1.0, llenado_max=1.0, inutil_frac=0.0, tipo='local')
def Vol(nm, x1, x2, z1, z2): return float(espacio(nm, x1, x2, z1, z2).props(z2 + 0.5)['V'])
def area_secc(x, z1, z2):
    return Vol('s', x-0.025, x+0.025, z1, z2)/0.05
def area_piso(x1, x2, z):
    n = 200; xs = [x1 + (x2-x1)*i/n for i in range(n+1)]
    w = [2*float(c.semimanga(x, z)[0]) for x in xs]
    return sum(0.5*(w[i]+w[i+1])*(xs[1]-xs[0]) for i in range(n))
zc = lambda x: float(c.zd(x))
o('== C4.3 INCENDIO (A4) ==')
o('\n-- 1. Clasificacion de locales (HSC 7.3.1; definiciones 1.4.5, 1.4.29, 1.4.36) --')
o('  La lancha tiene 8 practicos + 3 tripulantes = 11 personas (< 12 pasajeros): "nave de CARGA" (HSC 1.4.10, 1.4.47) -> HSC cap. 7 Partes A y C (F67). Tiempo de proteccion por defecto 60 min (7.4.1.1; 4.8.1) [cuadros 7.4-1/2 NV].')
tabla = [
 ('E3 sala de maquinas (2 x 551 kW)', 'A (alto riesgo)', '1.4.36: motores de propulsion principal -> espacio de maquinas; 7.3.1.1'),
 ('E2 auxiliares (grupo electrogeno, baterias, tableros, tanques integrales TF de gasoil)', 'A (CONSERVADOR: 1.4.36 incluye generadores e instalaciones de combustible; el grupo es < 110 kW: 1.4.5 daria B)', 'ver hallazgo 7.5.2 abajo'),
 ('E1 servomotor y timones (hidraulica)', 'B (maquinaria auxiliar < 110 kW, 1.4.5) -> 30 min', '7.3.1.2'),
 ('E4 alojamiento con 2 literas', 'B (7.3.1.2: alojamientos con literas)', ''),
 ('E4 cocina: anafe de induccion 2 x 1,2 kW (< 5 kW por aparato)', 'NO es "cocina" de 1.4.29 (cada aparato > 5 kW): local B; igual se protege con detector termico + manta + extintor', 'A3-104'),
 ('Cabina/timonera (puesto de gobierno)', 'D (puesto de control, 1.4.16); E (vias de evacuacion exteriores) en cubierta', '7.3.1.4/5'),
 ('E5 panol de proa (estachas, defensas, repuestos)', 'C (escaso riesgo; no hay liquidos inflamables)', '7.3.1.3'),
 ('E6 pique/caja de cadenas', 'C (espacio perdido)', ''),
 ('Tanques TF/agua/aceite', 'C (7.3.1.3 compartimentos de tanques de combustible)', ''),
]
for t in tabla: o(f'  {t[0]:78s} -> {t[1]} {t[2]}')
o('  HALLAZGO 7.5.2 (para A3 y consulta a Prefectura): "los tanques de fueloil no estaran situados en zonas de elevado riesgo ni formaran parte de su contorno". Los TF integrales (x 2,5-5,15, |y| 1,87-3,20) forman parte del contorno exterior de E2 (si E2 = A). Salidas: (i) E2 = B (grupo electrogeno < 110 kW, 1.4.5) + E3 = A unico espacio A; los TF quedan en el contorno de un B; el cofferdam de 0,35 m a BH2 separa de E3 [A3-77]; (ii) gasoil FP >= 60 C se acepta en zona A si el tanque es "de acero u otro material equivalente": Al 5083 con aislante A-60 en las caras expuestas (calculado abajo, opcional). Propuesta: tratar E2 como A a efectos de DETECCION/EXTINCION (conservador) y de B a efectos de TANQUES (7.5.2 = propuesta (i)), a confirmar.')
o('\n-- 2. Volumenes brutos (casco.py A3; z desde la quilla local hasta la cubierta; sin descontar maquinas = "volumen bruto" HSC 7.7.3.4.2) --')
V3 = Vol('E3', 5.5, 10.0, -1.0, 2.6)
V3p = Vol('E3p', 5.5, 10.0, 0.7, 2.6)
V2 = Vol('E2', 2.0, 5.5, -1.0, 2.6)
V1 = Vol('E1', 0.0, 2.0, -1.0, 2.6)
V_TF = 2*2.225; V_TAC = 2*0.126
V2m = V2 - V_TF - V_TAC
o(f'  E3 (x 5,5-10,0, de la quilla a cubierta) = {V3:.2f} m3 (sobre el piso z 0,7: {V3p:.2f} m3 ; maquinas desplazan ~3 m3 de motores+reductores: NO se descuenta) ')
o(f'  E2 (x 2,0-5,5) = {V2:.2f} m3 ; menos TF 2 x 2,225 y cajas de aceite 2 x 0,126 = {V2m:.2f} m3 ; E1 (x 0-2) = {V1:.2f} m3')
o(f'  Unico espacio? BH2 es estanco con ejes pasantes sellados: E3 y E2 "completamente separados" -> NO se suman (7.7.3.4.2 ultima frase); si NO se sellara: {V3+V2m:.1f} m3')
o('\n-- 3. Extincion fija (HSC 7.7.3: sistema aprobado, accionable desde el compartimiento de gobierno, 2 descargas independientes, aviso >= 20 s, NO descarga automatica, recipientes fuera del espacio) --')
VE = V3
for pct, rot in ((0.40, '40 % (7.7.3.4.2.1)'), (0.35, '35 % (reduccion naves de carga < 2000 GT: ambiguo en el texto)')):
    m1 = pct*VE/0.56
    o(f'  CO2: {rot}: V_libre = {pct:.2f} x {VE:.2f} = {pct*VE:.2f} m3 ; masa por descarga = V/0,56 = {m1:.1f} kg ; DOS descargas (7.7.3.3.1) = {2*m1:.1f} kg')
m_co2 = 0.40*VE/0.56
n_cil = 2; cap_cil = 45.0
o(f'  ADOPTADO (propuesta): 40 % (cota alta) -> {m_co2:.1f} kg por descarga -> 2 cilindros de {cap_cil:.0f} kg (67 L, 150 bar) = {n_cil*cap_cil:.0f} kg >= 2 x {m_co2:.1f} = {2*m_co2:.1f} kg ({n_cil*cap_cil/(2*m_co2):.2f}x); un cilindro por descarga (45/{m_co2:.1f} = {cap_cil/m_co2:.2f}x). Descarga >= 85 % en < 2 min (7.7.3.4.4): tuberias DN 15-20 con 2-4 toberas en E3 y 1-2 en E2 (selectora).')
m_co2_E2 = 0.40*V2m/0.56
o(f'  E2: 40 % x {V2m:.1f} = {m_co2_E2:.1f} kg ({m_co2_E2/cap_cil*100:.0f} % de un cilindro): sirve el mismo banco con valvula selectora; 2 mandos separados (7.7.3.4.5-.6) en caja con llave rompible, fuera de E2/E3 y accionables desde la timonera (7.7.3.1).')
o(f'  Control: un cilindro entero de 45 kg libera 45 x 0,56 = {45*0.56:.1f} m3 de gas libre = {45*0.56/VE*100:.0f} % del volumen bruto de E3 (>= 40 %: cumple; 0,56 m3/kg es el volumen especifico, 7.7.3.4.3) ; con 35 %: {0.35*VE:.1f} m3.')
o('  Alternativas gaseosas (balance de masa W = V/S x C/(100-C); S(T) y C de memoria: NFPA 2001 / MSC.1/Circ.1267 NO leidos -> [NV]):')
for nm, S0, S1, Cd in (('HFC-227ea (FM-200)', 0.1269, 0.0005132, 8.7), ('FK-5-1-12 (Novec 1230)', 0.0664, 0.0002741, 5.9)):
    for T in (0.0, 20.0, 40.0):
        S = S0 + S1*T
        W = VE/S*Cd/(100-Cd)
        o(f'    {nm:24s} T {T:4.0f} C: S = {S:.4f} m3/kg, C = {Cd} % -> W = {W:5.1f} kg por descarga ; 2 descargas {2*W:5.1f} kg')
W20 = VE/(0.1269+0.0005132*20)*8.7/(100-8.7)
o(f'  Comparacion (E3, V {VE:.1f} m3): CO2 {2*m_co2:.0f} kg de agente (2 cil. x 45 kg + tara ~70 kg [EST] = {2*(45+70):.0f} kg) vs HFC-227ea {2*W20:.0f} kg (2 cil. x 45 L: tara ~45 kg [EST] = {2*(W20+45):.0f} kg). C = 8,7 % < NOAEL 9 %. CO2 = 40 % (letal) vs 8,7 % (tolerable): HFC es mas seguro para el personal pero no hay cuadro de la Prefectura/HSC dentro del repo [NV] y GWP alto; CO2 es el sistema DESCRIPTO en HSC 7.7.3.4 [V-local]: se adopta CO2.')
o('  Ubicacion de las botellas: C0 las tenia DENTRO de E2 (x 2,7-3,5): HSC 7.7.3.3.11/14 [F67]: recipientes FUERA del espacio protegido, en espacio de almacenamiento accesible y ventilado (6 renov./h si esta bajo cubierta, puerta hacia afuera). PROPUESTA (a A3): "cofre de CO2" en cubierta de popa, banda de babor, x 4,2-5,1, |y| 1,9-2,5 (fuera del area de embarco de popa x 0-4? A3 verifica), 0,5 x 0,5 x 1,35 m, de aluminio ventilado, con puerta hacia afuera; elimina el volumen CO2 de E2 (0,56 m3).')
o('  Cierres: todas las aberturas de E2/E3 (tomas de aire de motores, extraccion, escotillas ESC_E3/ESC_AUX/ESC_SM con burlete) cerrables desde afuera (7.7.3.3.5; 7.6.4-.6 mariposas); ventiladores detenibles desde fuera (7.6.2); parada de motores y ventiladores por presostato [propuesta]. Aviso sonoro/visual >= 20 s antes (7.7.3.3.7) con temporizador de 30 s.')
o('  Ord. 4-17 4.8 (125 % si la ventilacion no se cierra a distancia) es de combustibles < 60 C: no aplica a gasoil [V-local F67]; se adopta igual el cierre remoto.')
o('\n-- 4. Pasivos: aislacion de divisiones (Al 4 mm + lana mineral; F68) --')
z_piso3, z_piso2 = 0.7, 0.9
A_BH2 = area_secc(5.5, z_piso3, zc(5.5)); A_BH3 = area_secc(10.0, z_piso3, zc(10.0))
A_BH3b = area_secc(10.0, 0.36, zc(10.0))
A_BH1 = area_secc(2.0, 0.9, zc(2.0))
A_cub3 = (lambda xs: sum(0.5*(2*float(c.hd(xs[i]))+2*float(c.hd(xs[i+1])))*(xs[1]-xs[0]) for i in range(len(xs)-1)))([5.5+4.5*i/100 for i in range(101)])
A_cub2 = (lambda xs: sum(0.5*(2*float(c.hd(xs[i]))+2*float(c.hd(xs[i+1])))*(xs[1]-xs[0]) for i in range(len(xs)-1)))([2.0+3.5*i/100 for i in range(101)])
o(f'  Areas [m2]: BH2 (E2|E3, z 0,7-cubierta) = {A_BH2:.2f} ; BH3 (E3|E4, z 0,7-cubierta; el lado E4 llega a z 0,36: {A_BH3b:.2f}) = {A_BH3:.2f} ; BH1 (E1|E2) = {A_BH1:.2f} ; cubierta de E3 (x 5,5-10,0) = {A_cub3:.2f} ; cubierta de E2 = {A_cub2:.2f}')
A60 = A_BH2 + A_BH3 + A_cub3
k60, k30 = 5.3, 3.3+0.7        # kg/m2: SeaRox 6050 ALU A-60 restringido (F68, un solo lado); A-30 ISOVER 50 mm 66 kg/m3 = 3,3 + fijaciones 0,7 [EST]
o(f'  A-60 equivalente (60 min, 7.4.1.1/7.4.2.2 elevado riesgo): BH2 + BH3 + cubierta E3 = {A60:.1f} m2 x {k60} kg/m2 [Rockwool SeaRox FM 6050 ALU, 75 mm, un lado, F68] = {A60*k60:.0f} kg ; prolongacion 450 mm (7.3.4) +~10 % = {A60*k60*1.10:.0f} kg')
A30 = A_BH1 + A_cub2
o(f'  A-30 (30 min, riesgo moderado: E1/E2 a vias de salida): BH1 + cubierta E2 = {A30:.1f} m2 x {k30} kg/m2 [ISOVER U SeaProtect Slab 66 A-30 LR23165765SF; 3,3 kg/m2 lana + fijaciones EST] = {A30*k30:.0f} kg')
A_TF = 2*(2.65*1.857 + 2.65*1.33*0.5 + 1.857*1.33*0.5)
o(f'  AREA TOTAL DE AISLACION (canonica, corregida 2026-12-10 por A7 C4-V25 / A4-223): A-60 {A60:.1f} + A-30 {A30:.1f} = {A60+A30:.1f} m2 (antes se citaba "~54 m2", cifra sin respaldo en este calculo); masa {A60*k60*1.10+A30*k30:.0f} kg con +10 % de prolongacion 450 mm sobre el A-60 = 385 kg canonico [EST -30/+40 %]; el recalculo en kg no cambia: era solo el rotulo del area.')
o(f'  OPCIONAL (equivalencia de 7.5.2 para TF de Al en E2): aislante A-60 en caras interiores de los 2 TF: ~{A_TF:.0f} m2 x {k60} = {A_TF*k60:.0f} kg [EST geometria; no incluido en el total base].')
m_aisl = A60*k60*1.10 + A30*k30
o(f'  Total aislacion estructural = {m_aisl:.0f} kg (x ~8,0 m, z ~1,7)  [orden de magnitud: banda -30/+40 %]')
o('  Requisitos (7.4.2.4): Al estructura portante: temp. del nucleo <= +200 C sobre ambiente a los 30/60 min -> las certificaciones A-30/A-60 de F68 (Al >= 4 mm) lo cubren [NV: casco de 8-10 mm en BH2/BH3, mas grueso que el ensayado: aceptable]; aislante del lado de E3 (fuego solo de ese lado: "Restricted Application", F68).')
o('  Materiales: tuberias de combustible de acero (7.5.4), flexibles minimos y cortos; valvula de cierre en cada tanque accionable desde fuera de E2/E3 (7.5.3) [ESC_AUX2/cubierta]; sin amianto (ABS 1.7).')
o('\n-- 5. Deteccion y alarma (HSC 7.7.1, 7.7.2) --')
areas = {'E3': area_piso(5.5, 10.0, 0.75), 'E2': area_piso(2.0, 5.5, 0.95), 'E1': area_piso(0.0, 2.0, 1.05), 'E4': area_piso(10.0, 14.0, 0.40), 'E5': area_piso(14.0, 18.0, 1.05)}
for k, v in areas.items(): o(f'  Area de piso aprox. {k} = {v:.1f} m2')
o('  Criterio (FSS cap. 9 / EN 54-14 NO leidos [NV]): 1 detector optico de humo cada <= 30 m2 en recintos con ventilacion forzada + 1 detector termico (fijo 78 C o velocidad) por <= 20 m2; en maquinas ademas detector de llama UV/IR (7.7.1 "otros factores"). Con areas de 10-20 m2 resulta el MINIMO de redundancia (2 sensores de principio distinto por local de riesgo):')
det = [('E3', '2 humo (conducto de extraccion y sobre motor) + 2 termicos + 1 llama UV/IR', 5), ('E2', '1 humo + 1 termico (baterias/grupo) + 1 sensor de H2/gas de baterias (ventilado)', 3), ('E1', '1 termico + 1 humo', 2), ('E4 alojamiento', '2 humo (pasillo y cuchetas) + 1 termico cocina', 3), ('Cabina/timonera', '2 humo (vestibulo de popa y consola)', 2), ('E5 panol', '1 termico', 1), ('Pulsadores manuales (7.7.1: en cada salida)', 'cabina: S_POP, S_LAT_E, S_LAT_B, ESC_EMERG (E4), escala de E3 (ESC_E3 cubierta)', 5)]
nd = 0
for d in det: o(f'    {d[0]:46s} {d[1]} -> {d[2]} u'); nd += d[2]
o(f'  Total {nd} elementos + panel direccionable 8 zonas en timonera (7.7.1.5; alimentacion principal + emergencia 24 V, 7.7.1.1.3) + sirena/flash en cabina, E4 y cubierta; alarma general: 2 min sin atencion -> general (7.7.1.4). Corriente ~0,5 A (12 W) permanente -> C5.')
o('  Camara de TV en E3 (7.7.1: espacios de maquinas principales): propuesta (B/N, 12 V, 0,5 kg) o espejo/visor; no determinante [HSC dice "supervision por camara de TV desde el puesto de gobierno"].')
o('\n-- 6. Extintores portatiles (HSC 7.7.4: >= 5 en total; >= 1 afuera de cada entrada a maquinas; <= 23 kg; polvo/CO2 >= 5 kg; espuma >= 9 L; CO2 NO en alojamientos; no conductores en control/electrico) --')
ext = [('Timonera (control, equipo electronico)', 'CO2 5 kg', 1, 14.0), ('Timonera, junto a la escala ESC_SM (entrada a E3)', 'polvo ABC 6 kg', 1, 9.3), ('E4 alojamiento, al pie de ESC_ALOJ', 'polvo ABC 6 kg', 1, 9.3), ('E4 cocina', 'espuma 9 L (o polvo 6 kg) + manta ignifuga 1,2 x 1,8 m', 1, 15.3), ('Cubierta popa, junto a ESC_E3/ESC_AUX (x 5,5, entrada a E3/E2)', 'polvo ABC 6 kg', 1, 9.3), ('Cubierta popa, junto a ESC_AUX2/ESC_POP (x 1,7: entrada a E2/E1)', 'polvo ABC 6 kg', 1, 9.3), ('Cubierta proa, junto a ESC_PP (pañol)', 'polvo ABC 6 kg', 1, 9.3)]
for e in ext: o(f'    {e[0]:70s} {e[1]:50s} {e[2]} u x {e[3]} kg')
n_ext = sum(e[2] for e in ext); m_ext = sum(e[2]*e[3] for e in ext) + 1.0
o(f'  Total {n_ext} extintores (>= 5 y >= 1 por entrada: 3 entradas a maquinas: ESC_SM, ESC_E3/AUX, ESC_AUX2/POP -> cumple) = {m_ext:.0f} kg con la manta. Fichas F68: Viking 6 kg ABC 9,3 kg MED; Gloria PD 6 GA 9,1 kg; Gloria KS 5 SE CO2 13,5 kg 89B; Gloria SKA+ 9 PRO espuma 15,3 kg. Ord. 3/05 (vigente, NV) puede exigir otra cantidad.')
o('\n-- 7. Bombas, hidrantes, mangueras (HSC 7.7.5) --')
Qmin = 25.0; dp = 250.0
Phid = Qmin/3600*dp
o(f'  >= 2 bombas con fuentes de energia independientes, cada una >= 2/3 del achique y >= {Qmin} m3/h (7.7.5 [V-local]). Potencia hidraulica a {dp:.0f} kPa: Q dp = {Qmin}/3600 x {dp:.0f} = {Phid:.2f} kW ; al eje (eta 0,55) = {Phid/0.55:.1f} kW por bomba. PROPUESTA: 2 motobombas centrifugas con toma de fuerza una en cada motor principal (fuentes independientes: ME_E, ME_B) [NV: PTO del D16 MH: pedir A2] + 1 bomba electrica de emergencia 24 V en E1 (ya existe la de achique de emergencia, A3 E1).')
Lmang, Lchor = 15.0, 8.0
o(f'  Hidrantes: H1 en cubierta de popa x ~5,6 (junto a ESC_E3) y H2 en cubierta de proa-cabina x ~13,3 (a 1,0 m del borde de la cabina); manguera {Lmang:.0f} m (<= 15 m en maquinas; <= 20 m en otros) + chorro {Lchor:.0f} m [EST]. Cobertura: 2 chorros desde 2 bocas distintas a cualquier punto (7.7.5):')
H = [5.6, 13.3]
puntos = [i*0.5 for i in range(0, 43)]
okp = [x for x in puntos if all(abs(x-h) <= Lmang+Lchor for h in H)]
fallos = [x for x in puntos if x not in okp]
o(f'    Alcance por boca = {Lmang+Lchor:.0f} m (manguera 15 + chorro 8): puntos de cubierta x 0-20,9 cubiertos por ambas = {len(okp)}/{len(puntos)} ; sin cobertura doble: x = {fallos}')
H2 = [3.0, 9.0, 15.0]
o('    (Mejora si faltan puntos a proa: tercer hidrante H3 en x ~18,5 junto a ESC_PP/molinete: cubre x 10,5-20,9; asi 3 bocas)')
o('  Equipos de bombero (7.10: >= 2): 2 trajes + botas + casco + linterna + hacha + 2 ERA (30 min o 1200 L) con 2 recargas + cable 30 m: 2 x 22 kg [EST] = 45 kg en la cabina (bajo butacas o pañol de cabina); aplicabilidad a 21 m = analogia [NV].')
o('\n-- 8. Pesos y centros (C4.3.7) [EST: tara y piping +-20 %] --')
cof = 35.0
it = [('CO2: 2 cil. x (45+70) kg', 0.230, 4.7, 2.95), ('cofre de CO2 + soporte', 0.035, 4.7, 2.95), ('tuberia/toberas/valvulas/cajas de mando', 0.030, 7.5, 2.0),
      ('aislacion A-60/A-30', m_aisl/1000, 7.6, 1.9), ('extintores + manta', m_ext/1000, 8.0, 3.0), ('deteccion, panel, pulsadores, sirenas, camara', 0.025, 9.0, 3.0),
      ('2 motobombas PTO + piping + 3 hidrantes', 0.085, 7.5, 1.4), ('mangueras 2 x 15 m + lanzas', 0.025, 9.0, 2.8), ('2 equipos de bombero', 0.045, 9.5, 3.4)]
mt = sum(i[1] for i in it)
for i in it: o(f'  {i[0]:48s} {i[1]*1000:6.0f} kg  x {i[2]:4.1f}  z {i[3]:4.2f}')
xc = sum(i[1]*i[2] for i in it)/mt; zc_ = sum(i[1]*i[3] for i in it)/mt
o(f'  TOTAL C4.3 = {mt*1000:.0f} kg, centro x {xc:.2f} z {zc_:.2f}.  C0 reservo "gobierno y contra incendio" 0,5 t en x 1,6 z 1,2 [EST; no desglosado: A3 debe indicar la parte de incendio; CO2 en E2 0,56 m3]. Aqui se suma como INCREMENTO (cota alta) a absorber por el margen:')
r = efecto_pesos(it)
o(f'  Efecto (margen 3,73 t absorbe): dLCG {r["dLCG"]*100:+.1f} cm, dKG {r["dKG"]*100:+.2f} cm, asiento {r["dtrim_cm_proa"]:+.1f} cm por proa')
r2 = efecto_pesos(it, absorbe_en_margen=False)
o(f'  Si NO se absorbe: dDelta {r2["dDelta"]*1000:+.0f} kg, dT {r2["T_cm"]:+.2f} cm, dLCG {r2["dLCG"]*100:+.1f} cm, dKG {r2["dKG"]*100:+.2f} cm')
o('\n-- 9. Evacuacion y fuego (C4.3.5 es de A3; A4 aporta) --')
o('  HSC 4.8.1: tiempo de evacuacion = (PEC-7)/3 min: PEC 60 -> 17,7 min; 30 -> 7,7 min [F67]. Ord. 4-17 4.6.2.11: <= 3 min (mas exigente; C0 174,9 s pesimista, margen 5,1 s).')
o('  Fuego en E3: ESC_SM (cabina -> E3) queda cerrada y con burlete; vias de la cabina: S_POP, S_LAT_E/B, ventanas S_VENT, escotilla de techo (5 salidas). El aislante A-60 en la cubierta de E3 protege el piso de la cabina 60 min. Fuego en E4 (cocina): ESC_EMERG a cubierta de proa + ESC_ALOJ a cabina; deteccion termica en cocina; anafe con barras antivuelco y corte de energia por el panel [A3-104].')
o('  La alarma general (7.7.1.4) y el aviso de CO2 (>= 20 s) agregan un t_reaccion de 10-15 s a la persona que duerme (ya incluido en A3-109: t_reac 15 s pesimista, +60 s durmientes). No hay cambios de puertas/escotillas por C4.3 (el cofre de CO2 en cubierta de popa x 4,2-5,1 |y| 1,9-2,5 queda fuera del pasillo de embarco de popa de 0,7 m [A3 verifica]).')
import json
json.dump(dict(items=it, m_co2=m_co2, V3=V3, V2m=V2m, m_aisl=m_aisl), open(os.path.join(SAL,'c4_incendio.json'),'w'))
o.close()
