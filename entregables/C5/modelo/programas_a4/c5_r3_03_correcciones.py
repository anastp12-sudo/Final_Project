# -*- coding: utf-8 -*-
"""C5 ronda 3 (A4): correcciones C5-27 (ventilacion E3: criterio unico 3 %), C5-61 (contrapresion a ralenti) y C5-63 (177 kg). Sin regresiones (R2 n/a). [REF]/[EST]."""
from c5_comun import *
o = Out('c5_r3_03_correcciones.txt')
P = 551.0; sfoc = 0.215; Ef = P*sfoc*42700/3600
o(f'== Correcciones ==\n  Energia del combustible por motor al MCR: {Ef:.0f} kW (c5_02: 551 kW x 215 g/kWh x 42 700 kJ/kg)')
o('\n-- 1. Ventilacion de E3: UN criterio --')
m_air = 6.0*P/3600; V_air = m_air/1.2*3600
for frac in (0.02, 0.03):
    Qrad = frac*Ef*2; V_rad = Qrad/(1.006*20)/1.2*3600
    V = max(2*V_air, V_rad)
    o(f'  calor a E3 = {frac*100:.0f} % del combustible x 2 motores = {Qrad:.0f} kW -> {V_rad:.0f} m3/h (dT 20 K); aire de combustion de los 2 motores {2*V_air:.0f} m3/h incluido; entrada a 4 m/s = {V/3600/4:.2f} m2 ; salida a 6 m/s = {V/3600/6:.2f} m2')
o(f'  CRITERIO ADOPTADO: 3 %. Razon: el balance de C5-21 (c5_02) da radiacion/conveccion a E3 de 0,03 x Ef = {0.03*Ef:.0f} kW por motor; el 2 % de la formula original omitia 1 punto sin base y la diferencia es el lado inseguro (A7 lo observo). Con el escape humedo convencional el silenciador y 7 m de tubo salen de E3 hacia E1/E2 (dentro del 3 %: conservador). -> C5-27: 12 570 m3/h, 0,87 m2 netos de entrada a 4 m/s y 0,58 m2 de salida a 6 m/s [REF; orden de magnitud: ficha D16 NV]. En E1 y E5 la ventilacion de las motobombas (2 x DN150) es aparte.')
o('\n-- 2. Contrapresion de escape a ralenti (C5-61) --')
rho = 1025.0
o(f'  Columna del riser 0,95 m: {rho*g*0.95*0.5/1e3:.1f} kPa (50 % de agua, supuesto) a {rho*g*0.95/1e3:.1f} kPa (riser lleno, cota fisica). A ralenti el gas es 1/10 del caudal: la friccion es despreciable. El "4,8 de friccion + subida = 6,7 kPa" de C5-61 sumaba una friccion que no existe a esa carga; A3-243 tiene razon. Valor correcto: ralenti 4,8 a 9,6 kPa (rango, no valor unico), plena carga 2,4-2,7 kPa con el waterlift [EST +-40 %]; limite 10 kPa tipico [NV].')
o('\n-- 3. Masa del escape (C5-63) --')
tubo, mezcl, ganso, pasam, sop, deriv = 74, 24, 28, 16, 20, 15
s = tubo+mezcl+ganso+pasam+sop+deriv
o(f'  {tubo} + {mezcl} + {ganso} + {pasam} + {sop} + {deriv} = {s} kg (A4-240 decia 189: error de suma, A3-243 tiene razon). Con agua retenida en las bases de los risers (~23 kg, A3-243): {s+23} = 200 kg [EST +-35 %]; se conserva 200 kg para el tubo. Nuevo (v3): + 2 waterlift 166 kg = 366 kg de escape.')
o('\n-- 4. Presion de la bomba de incendio: 350 vs 364 kPa --')
o('  A4-232 calculaba 364 kPa (250 lanza + 59 manguera + 19 colector + 21 elevacion + 15 valvula) y adoptaba 350: incoherente (-4 %). Con la longitud real del colector (18 m) y la elevacion BI1-hidrante, 365-366 kPa; se ESPECIFICA 380 kPa a 25 m3/h (c5_r3_02). Potencia al eje 4,8-5,9 kW segun eta 0,55-0,45 (antes 4,4 kW).')
o.close()
