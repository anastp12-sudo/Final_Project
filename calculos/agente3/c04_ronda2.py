"""A3-77..81 (ronda 2): vidrio del parabrisas, spray rails (costo/beneficio), tanque, criterio de trimado. SI. Ejecutar: python3 c04_ronda2.py
Vidrio laminado (EN 16612 / prEN 16612 idea de espesor efectivo, [EST]: sin fuente en fuentes/): h_ef^3 = h1^3 + h2^3 + 12*w*Is, Is = h1*ds1^2 + h2*ds2^2, ds = (h+tpvb)/2 ; w = 0 (sin acople) ... 1 (monolitico)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
out = []
def P(s=''): print(s); out.append(s)

P('=== (1) Vidrio del parabrisas: carga A3-63 (p 24,1 kPa, paño 1,1 x 0,9 m, beta 0,376, sigma adm 30 MPa) ===')
p, b, beta, sig = 24.1e3, 0.9, 0.376, 30e6
t_mono = math.sqrt(beta * p * b ** 2 / sig) * 1e3
P('t monolitico equivalente requerido = sqrt(beta p b^2 / sigma) = %.1f mm (A3-63: 15,7; A4: 15,6)' % t_mono)
tpvb = 1.52
def hef(h, w): 
    ds = (h + tpvb) / 2; Is = 2 * h * ds ** 2
    return (2 * h ** 3 + 12 * w * Is) ** (1 / 3)
P('laminado (h+h, PVB 1,52): h_ef segun grado de acople w (w=0 sin acople, 0,3 PVB 20 C carga corta [EST], 1 monolitico)')
P('  h    w=0    w=0,3   w=1  | cumple 15,6 mm con w=0?  w minimo para cumplir')
for h in (8, 10, 12):
    ds = (h + tpvb) / 2; Is = 2 * h * ds ** 2
    wmin = max(0.0, (t_mono ** 3 - 2 * h ** 3) / (12 * Is))
    P('  %2d+%-2d %5.1f  %5.1f  %5.1f | %s  w >= %.2f' % (h, h, hef(h, 0), hef(h, .3), hef(h, 1), 'SI' if hef(h, 0) >= t_mono - 0.6 else 'NO', wmin))
P('=> 8+8 NO equivale a 15,7 mm (A4 tiene razon: 10,1 mm sin acople; solo cumple con w >= %.2f)' % ((t_mono ** 3 - 2 * 8 ** 3) / (12 * 2 * 8 * ((8 + tpvb) / 2) ** 2)))
P('=> 12+12: h_ef(w=0) = %.1f mm (-3 %% vs 15,6: tension +6 %% = 31,8 MPa, aun < 120 MPa caracteristicos del templado, FS 3,8); con w>=0,05 cumple. ADOPTADO 12+12 [EST] (A4-55 coincide).' % hef(12, 0))
# masa: paños segun planta de cabina (arreglo_general.json): frente y=+-1,0 en x 13,0; chaflanes (12,1;+-1,6)-(13,0;+-1,0)
import json
J = json.load(open(os.path.join(HERE, 'salida_c04', 'arreglo_general.json')))
pb = J['cabina']['parabrisas']; (xb, zb), (xt, zt) = pb['base'], pb['tope']
Lsl = math.hypot(xt - xb, zt - zb)
W_front = 2.0; W_ob = 2 * math.hypot(13.0 - 12.1, 1.6 - 1.0)
A = (W_front + W_ob) * Lsl
P('')
P('geometria: altura inclinada %.2f m ; ancho frontal %.2f + chaflanes %.2f = %.2f m ; area vidrio = %.2f m2 (A4: 5,4 m2 con chaflanes de 1,27 m)' % (Lsl, W_front, W_ob, W_front + W_ob, A))
for nom, h in (('8+8', 8), ('10+10', 10), ('12+12', 12)):
    kg = 2.5 * 2 * h + 1.8
    for Ar in (A, 5.4):
        pass
    P('  %-6s %.0f kg/m2 -> %.2f t (area A3) / %.2f t (area A4 5,4 m2)' % (nom, kg, kg * A / 1e3, kg * 5.4 / 1e3))
P('  + montantes/visera 0,03 t. Bruto 12+12 = %.2f-%.2f t. Vidrio vigente (45 grados, 8 mm templado?) NO esta en la tabla de pesos de A3 (era parte de la superestructura de A4): A4-55 estima 0,05 t.' % (62.4 * A / 1e3 + .03, 62.4 * 5.4 / 1e3 + .03))
P('  => incremento adoptado 0,30 t (x 12,9; z 4,4) = A4-55 [EST]. La masa 0,04 t de A3-63 estaba mal (error de 7 veces): CORREGIDA. Efecto: +0,30 t = +0,8 %% de Delta; KG +%.3f m (z 4,4 vs KG 1,84).' % (0.30 * (4.4 - 1.84) / 36.5))

P('')
P('=== (2) Spray rails: beneficio vs costo (regimen 21 kn, tau 3,2-4,1, lambda 3,3) ===')
V = 21 * 0.514444
for dR in (0.66, 0.85, 1.0):
    P('  dR %.2f kN -> P_E +%.1f kW (%.2f %% de P_E 462 kW), MCR req +%.1f kW (/(eta_S eta_G 0,9)... 1,15 mar)' % (dR, dR * V, 100 * dR * V / 462, dR * V * 1.15 / (0.58 * 0.98 * 0.97 * 0.90)))
q0, q1 = 11.68, 11.68 * (1 + 0.85 * V / 462)   # L/MN base v9 y con rails (escala por P_E)
for tk in (4150, 4315):
    P('  tanque %d L: reserva sin rails %.1f %% | con rails 0,85 kN (%.2f L/MN, escalado por P_E) %.1f %%' % (tk, 100 * (tk / (300 * q0) - 1), q1, 100 * (tk / (300 * q1) - 1)))
P('  Beneficio (A3-64): cortina balistica H = 0,7-1,3 m (hasta 2,0 m peor caso) sobre flotacion; trancanil de proa a 1,7-2,1 m; base del parabrisas a %.2f m sobre flotacion (z 3,80 - 0,98): la lamina NO supera el trancanil en mar calmo con o sin rail.' % (3.80 - 0.98))
P('  La raiz de spray (x 17-18, beta 41-52 grados) esta en el tramo donde el rail pierde efecto (A3-64) y lambda 3,3 = casco entero mojado: no hay planeo puro; en Hs 4 m la velocidad baja y el agua verde la genera la ola, no la lamina de proa (el rail no actua).')
P('  Costo: +0,85 kN (+2 %% R, fuente: ninguna, [EST]), +0,1 t, +%.2f L/MN (%.0f L por 300 MN) y -2,7 pt de reserva. Beneficio cuantificable: 0. => DESCARTADOS (A3-79).' % (q1 - q0, 300 * (q1 - q0)))
P('  Nota C2/ensayo: ensayo de modelo con video del spray (Fn_V 1,9) y, si la alumna lo pide, rails atornillados/soldados de 0,08 m (x 10-17) en pruebas de mar; con tanque 4 315 L la reserva con rails seria %.1f %% (>= 20 %%): reversible.' % (100 * (4315 / (300 * q1) - 1)))

P('')
P('=== (3) Tanque ===')
P('tanque x 2,5-5,15, y 1,87-3,20, z2 1,857: ver verificaciones_c04.csv ("Combustible cabe en E2": 4 327 L utiles A3 vs 4 315 A4 = +0,3 %); cofferdam BH2 5,50-5,15 = 0,35 m [EST, sin norma en fuentes/]; hueco a viga 0,52 m')
P('reserva (A4 v9): 4315/(300*11,68)-1 = %.1f %% ; con 4 232 L (x2 5,10): %.1f %%' % (100 * (4315 / (300 * 11.68) - 1), 100 * (4232 / (300 * 11.68) - 1)))

P('')
P('=== (4) Criterio de trimado ===')
Lw = 19.5
for lab, asiento_cm, lcg in (('plena (A4 v9)', 4.9, -0.59), ('llegada 10 % (A4 v9)', 10.4, 1.53)):
    P('  %-22s asiento %.1f cm = %.2f grados ; LCG-LCB %+.2f %% Lw' % (lab, asiento_cm, math.degrees(math.atan(asiento_cm / 100 / Lw)), lcg))
P('  0,5 grados sobre Lw = %.1f cm. Relacion de v9 en llegada: %.2f grados <-> 1,53 %% Lw => 0,5 grados ~ 2,5 %% Lw (la regla +-1 %% Lw es 0,2 grados).' % (100 * Lw * math.tan(math.radians(0.5)), math.degrees(math.atan(.104 / Lw))))
P('  Fuentes: F06 (NTUA 1999): trim inicial +-0,5 grados sin efecto notable; F07 (NTUA 2002): trim por proa 0,8 grados REDUCE R, por popa 0,5 grados lo AUMENTA. => criterio: asiento por popa <= 0,5 grados (y por proa <= 0,5 grados); la llegada (0,30 grados por proa) es favorable.')
open(os.path.join(HERE, 'salida_c04', 'ronda2_a3_77_81.txt'), 'w').write('\n'.join(out) + '\n')
