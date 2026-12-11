# -*- coding: utf-8 -*-
"""C5 v3.2 (A4): correcciones tras A7 (C5v3-V02,V05,V11,V15,V16). (a) C5-42 achique vs rotura DN100, (b) presion de la motobomba con
manguera rugosa y 250/300 kPa en lanza, (c) banda de pesos sobre el bruto, (d) areas netas/brutas de E3. [EST]/[REF]; sin regresiones (R2 n/a)."""
from c5_comun import *
o = Out('c5_r3_05_v32.txt')
o('== C5 v3.2 (A4) ==')
# (a)
Q_rot, Qba, nba = 48.2, 16.0, 2
o(f'\n-- (a) C5-42: rotura DN100 {Q_rot} m3/h vs BA1+BA2 = {nba}x{Qba} = {nba*Qba:.0f} m3/h ({nba*Qba/Q_rot*100:.0f} % del ingreso): NO lo igualan; ingreso neto {Q_rot-nba*Qba:.1f} m3/h')
Vneto = 3.09  # m3 neto bajo el piso de E3 (c5_04, [EST])
for t in (60, 120):
    V = Q_rot/3600*t
    o(f'  valvula cerrada a {t} s: entran {V:.2f} m3; con BA1+BA2 se achican en {V/(nba*Qba)*60:.1f} min')
o(f'  valvula NO cerrada: neto {Q_rot-nba*Qba:.1f} m3/h -> llena los {Vneto} m3 netos bajo el piso (z 0,70) en {Vneto/((Q_rot-nba*Qba))*60:.1f} min')
# (b)
Qb, Qj = 25.0, 12.5
o('\n-- (b) presion en descarga: lanza P_l + manguera + colector + elevacion 1,85 m + valvula 15 kPa --')
res = {}
for Pl in (250e3, 300e3):
    rng = []
    for eps_h in (0.15e-3, 0.5e-3):
        for dcol, L, K in ((0.066, 17, 4.0), (0.070, 17, 4.0), (0.066, 18, 6.0), (0.070, 18, 6.0)):
            dpm = dp_linea(Qj/3600, 0.038, 15.0, 0.6, RHO_SW, NU_SW, eps=eps_h)[0]
            dpp = dp_linea(Qb/3600, dcol, L, K, RHO_SW, NU_SW)[0]
            rng.append((Pl + dpm + dpp + RHO_SW*g*1.85 + 15e3)/1e3)
    res[Pl] = (min(rng), max(rng))
    o(f'  lanza {Pl/1e3:.0f} kPa: necesaria {min(rng):.0f}-{max(rng):.0f} kPa (manguera eps 0,15-0,5 mm; colector DI 66/70, L 17/18, K 4-6)')
for Pa in (380, 400, 420):
    lo, hi = res[250e3]
    o(f'  adoptada {Pa} kPa (lanza 250): vs max {hi:.0f}: {(Pa/hi-1)*100:+.1f} % ; vs min {lo:.0f}: {(Pa/lo-1)*100:+.1f} % ; con lanza 300 (max {res[300e3][1]:.0f}): {(Pa/res[300e3][1]-1)*100:+.1f} %')
for Pa in (380, 400):
    Ph = Qb/3600*Pa*1e3
    o(f'  P={Pa} kPa: hidraulica {Ph:.0f} W')
    for eta in (0.55, 0.50, 0.45):
        Pe = Ph/eta
        o(f'     eta {eta}: eje {Pe/1e3:.2f} kW ; reserva del motor 7 kW x 0,95 = 6,65: {(6.65/(Pe/1e3)-1)*100:+.0f} % ; consumo {Pe/1e3*0.27/0.85:.2f} L/h -> tanque 15 L {15/(Pe/1e3*0.27/0.85):.1f} h')
o('  Masa: sin cambio (motor clase 7-8 kW; 146 kg c/u). Efecto en C1/K1-K9: ninguno.')
# (c)
bruto, retiros, neto = 1856.6, 572.0, 1284.6
o(f'\n-- (c) banda de pesos: +-30 % del BRUTO ({bruto} kg) = +-{0.3*bruto:.0f} kg; retiros fijos {retiros}: neto {neto-0.3*bruto:+.0f} ... {neto+0.3*bruto:+.0f} kg')
o(f'  sin escape (bruto 1 490,6): {918.6-0.3*1490.6:+.0f} ... {918.6+0.3*1490.6:+.0f} kg')
# (d)
Vv = 12570.0; lib = 0.70
An, As = Vv/3600/4.0, Vv/3600/6.0
o(f'\n-- (d) E3: {Vv:.0f} m3/h: entrada neta {An:.3f} m2 (4 m/s), salida neta {As:.3f} m2 (6 m/s) [criterio conservador; REF]')
o(f'  persiana {lib*100:.0f} % libre: brutas necesarias entrada {An/lib:.3f} m2 (c/u {An/lib/2:.3f}), salida {As/lib:.3f} m2 (c/u {As/lib/2:.3f})')
o(f'  A3-248/254: toma 2 x 0,95 x 0,66 = {2*0.95*0.66:.3f} bruta -> {2*0.95*0.66*lib:.3f} neta ({2*0.95*0.66*lib/An*100-100:+.1f} %; {Vv/3600/(2*0.95*0.66*lib):.2f} m/s); salida 2 x 0,33 = 0,66 bruta -> {0.66*lib:.3f} neta ({Vv/3600/(0.66*lib):.2f} m/s: NO cumple 6)')
for l in (0.60, 0.50):
    o(f'  si la persiana libera {l*100:.0f} %: toma necesaria bruta {An/l:.3f} m2, salida {As/l:.3f} m2')
Ag_in = 1.30
o(f'  recomendado: toma 2 x 0,65 = {Ag_in:.2f} m2 bruta -> {Ag_in*lib:.3f} neta ({Vv/3600/(Ag_in*lib):.2f} m/s, margen {(Ag_in*lib/An-1)*100:+.0f} %)')
# (e) TCG
o('\n-- TCG C1 con C5 (c5_k1k9_v3.txt): -1,88 cm (el -2,54 del v3.1 no salia de ninguna cuenta)')
# GMc
o('GMc C1 2,913 (A4) / 2,919 (A7); minimo E3-C5 2,453 (A4) / 2,451 (A7)')
o.close()
