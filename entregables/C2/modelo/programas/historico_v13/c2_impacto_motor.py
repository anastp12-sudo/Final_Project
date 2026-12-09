"""C2.6/C2.5 previo (A4-123): impacto de motor y reductor REALES (F49/F50) y de los coeficientes propulsivos (c2_propulsivos.py) sobre C0 v13. NO modifica C0 (propuesta para A3 y la alumna).
Reproducir: cd calculos/agente4 && python3 -I c2_impacto_motor.py -> c2_salida/c2_impacto_motor.txt
"""
import os, sys
import numpy as np
from dataclasses import replace
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from params import OPCION_B_21M
import potencia
OUT = os.path.join(H, "c2_salida"); L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=7.85 + 1.4, eta_G=0.97)
D1, LCG1, KG1 = 32.908, 8.193, 1.787
XM, ZM = 7.75, 1.299      # grupo motores+reductores de C0 v13 (arreglo_general.json)
P("=== (1) Peso de motores+reductores: C0 vs fichas ===")
w0 = 2.958
P(f"C0 v13: {w0:.3f} t = 1 038 kW x (2,4 motor + 0,45 reductor) kg/kW (nota: usa 1 038 kW, no 1 102).")
casos = {"D16MH KC 1624 + ZF2050A 350": 2 * (1624 + 350) / 1e3, "D16MH HE 1750 + ZF2050A 350": 2 * (1750 + 350) / 1e3, "D16MH RC 1945 + ZF2050A 350": 2 * (1945 + 350) / 1e3,
         "Cat C18 1814-1950 + ZF2050A": 2 * (1950 + 350) / 1e3}
P(f"kg/kW del D16 MH: {1624/551:.2f}-{1750/551:.2f} (RC {1945/551:.2f}); C18 D: {1814/577:.2f}-{1950/577:.2f}; supuesto C0 2,4 (+{(1624/551/2.4-1)*100:.0f} % a +{(1750/551/2.4-1)*100:.0f} %). Pesos 'secos' [NV: confirmar con/sin fluidos].")
res = {}
for nm, w in casos.items():
    dW = w - w0
    D2 = D1 + dW; LCG2 = (D1 * LCG1 + dW * XM) / D2; KG2 = (D1 * KG1 + dW * ZM) / D2
    s = potencia.savitsky_acotado(d0, D2, LCG2, KG2); pf = potencia.potencia_freno(d0, s["PE_kW"])
    res[nm] = (w, dW, D2, LCG2, KG2, s["R_tot_kN"], pf["MCR_adoptada_kW"])
s0 = potencia.savitsky_acotado(d0, D1, LCG1, KG1); pf0 = potencia.potencia_freno(d0, s0["PE_kW"])
P(f"Base C0 (reproduccion): Delta {D1} LCG {LCG1} KG {KG1} -> R_tot {s0['R_tot_kN']:.1f} kN, PE {s0['PE_kW']:.0f} kW, MCR req. {pf0['MCR_adoptada_kW']:.0f} kW")
for nm, (w, dW, D2, LCG2, KG2, R, M) in res.items():
    P(f"{nm:34s}: grupo {w:.2f} t (+{dW:.2f} t, +{100*dW/w0:.0f} %), sin margen 15 %; Delta {D2:.2f} t (+{100*dW/D1:.1f} %), LCG {LCG2:.3f} (d {LCG2-LCG1:+.3f} m), KG {KG2:.3f} (d {KG2-KG1:+.3f}), R {R:.1f} kN (+{100*(R/s0['R_tot_kN']-1):.1f} %), MCR req. {M:.0f} kW (+{100*(M/pf0['MCR_adoptada_kW']-1):.1f} %)")
P("Si el margen de diseno de 15 % (3,54 t) se aplica tambien al peso nuevo: +1,15 x dW. El margen de 15 % ya absorbe hasta 3,54 t de omisiones: la rosca 27,11 t NO cambia si se acepta que el margen cubra el aumento (decision de A3/alumna; el criterio A4-07 'modo SUMA' manda sumar el peso real y recalcular el margen).")

P("\n=== (2) Reductor ZF 2050 A (10 gr) vs ZF 665 (6 gr) de C0 ===")
P("C0: eje a 7,85 gr (angular, descenso 0,38 m [EST]); 'ZF 665' no esta en F50 (familia no verificada). ZF 2050 A (tds/197): angulo 10 gr fijo respecto del eje del motor.")
P("Para eps = 7,85 gr el motor debe inclinarse 2,15 gr en el sentido que reduce el angulo de salida (eps_ef = 10 gr - inclinacion del motor): permitido por el fabricante del motor [NV: limite de inclinacion longitudinal del D16 MH]; si no, eps = 10 gr:")
for eps in (7.85, 10.0):
    dd = replace(d0, eps_eje=eps + 1.4)
    s = potencia.savitsky_acotado(dd, D1, LCG1, KG1)
    P(f"  eps {eps:5.2f} gr (psi {13.7+eps-7.85:.1f} gr): R_tot {s['R_tot_kN']:.2f} kN (Savitsky: efecto de eps sobre R despreciable); eta_o -{0.25*(eps-7.85):.2f} % x ... = {0.25*(eps-7.85):.2f} % [EST A4-30 0,25 %/gr]")
P("Capacidad ZF 2050 A (F50: kW/rpm Medio 0,3771, Continuo 0,3111): a 1 900 rpm Medio 716 kW, Continuo 591 kW vs 551 kW del D16 MH: margen 7 % (continuo) y 30 % (medio). Cumple. rpm entrada max 2 100 continuo (D16: 1 900 OK).")
P("Relaciones ZF 2050 A (std 1,763; 2,029; 2,467; 'especial' 1,267; 1,512; 2,250): a 1 900 rpm -> helice 770 rpm (2,467), 844 rpm (2,250 *especial*), 936 rpm (2,029). C0 supuso 850 rpm con i ~ 2,5 y motor a 2 100 rpm: con el D16 MH a 1 900 rpm la relacion estandar da 770 rpm (-9,4 %): el optimo de helice (A4-30: 800-850 rpm, D 0,90) se desplaza -> C2.4 con D 0,95-1,0 o i 2,25 (especial, plazo/costo [NV]).")
M = 551e3 / (2 * np.pi * 1900 / 60); P(f"Par de entrada a 551 kW y 1 900 rpm: {M:.0f} N.m; salida a 844 rpm con i 2,25: {551e3/(2*np.pi*844/60):.0f} N.m (a 770 rpm: {551e3/(2*np.pi*770/60):.0f} N.m).")

P("\n=== (3) MCR requerida: efecto combinado de P = eta_H eta_R, eta_o y rating (potencia al freno por motor; 4.11 = 90 % de MCR) ===")
P(f"{'Delta t':>7s} {'eta_o':>5s} {'P=nHnR':>6s} | {'MCR req total kW':>16s} | vs 2x551 = 1 102 | vs 2x516 = 1 032 (rating continuo, [NV: F49 'RC: 516'])")
for Dl, wcase in ((32.908, 0.0), (34.0, 1.1)):
    dW = wcase; D2 = Dl; LCG2 = (D1 * LCG1 + dW * XM) / D2 if dW else LCG1; KG2 = (D1 * KG1 + dW * ZM) / D2 if dW else KG1
    s = potencia.savitsky_acotado(d0, D2, LCG2, KG2)
    for eo in (0.58, 0.62):
        for Pf in (1.0, 0.93, 0.88):
            dd = replace(d0, eta_o=eo, eta_H=Pf)
            pf = potencia.potencia_freno(dd, s["PE_kW"]); m = pf["MCR_adoptada_kW"]
            P(f"{Dl:7.2f} {eo:5.2f} {Pf:6.2f} | {m:16.0f} | {100*(m/1102-1):+6.1f} % ({'cubre' if m<=1102 else 'NO cubre'}) | {100*(m/1032-1):+6.1f} % ({'cubre' if m<=1032 else 'NO cubre'})")
P("MCR_adoptada = P_B,calma x 1,15 (servicio) / 0,90 (Ord. 4.11). P = 0,88: NPL (A4-121); 1,00: C0; 0,93 intermedio. eta_o 0,58 (C0) o 0,62 (objetivo A4-07), a verificar con B-series en C2.4.")
open(os.path.join(OUT, "c2_impacto_motor.txt"), "w").write("\n".join(L))
