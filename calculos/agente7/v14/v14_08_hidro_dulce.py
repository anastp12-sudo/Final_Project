"""V14-hidro: tabla hidrostatica (asiento 0, mar 1,025, casco moldeado + vacio de 2 tuneles) vs A3 (hidrostaticas_mar_1025.csv v14) y A4 (c1_v14_antes_ahora); agua dulce: T de C1 con igual Delta, FWA. python3 -I v14_08_hidro_dulce.py"""
import os, sys, csv, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7v14 as V14
M = V14.M; R = V14.R
c = V14.CascoT(1601); L = []
def P(s=""): print(s); L.append(s)
A3 = {round(float(r["T"]), 3): r for r in csv.DictReader(open(os.path.join(R, "agente3", "salida_c03", "hidrostaticas_mar_1025.csv")))}
cols = ["V", "LCB", "KB", "Awp", "LCF", "KMt", "KMl", "TPC", "MTC"]
P("T | dif % (A7 - A3) para " + " ".join(cols))
mx = {k: 0 for k in cols}
for T in (0.80, 0.90, 0.95, 1.00, 1.10):
    h = c.hidro_vertical(T); r = A3[round(T, 3)]
    d = {k: 100*(h[k]-float(r[k]))/float(r[k]) for k in cols}
    for k in cols: mx[k] = max(mx[k], abs(d[k]))
    P(f"{T:.2f} " + " ".join(f"{d[k]:+7.3f}" for k in cols) + f"   (V {h['V']:.3f} Delta {h['Delta']:.3f} KMt {h['KMt']:.3f})")
P("max|dif| % " + " ".join(f"{mx[k]:.3f}" for k in cols))
a4 = {0.80: (20.950, 21.474, 8.707, 0.565, 4.015), 0.90: (27.519, 28.207, 8.547, 0.634, 4.327), 0.95: (31.072, 31.848, 8.476, 0.667, 4.438), 1.00: (34.783, 35.653, 8.409, 0.700, 4.518), 1.10: (42.584, 43.648, 8.295, 0.764, 4.309)}
for T, (V, D, lcb, kb, kmt) in a4.items():
    h = c.hidro_vertical(T); P(f"A4 tabla T {T:.2f}: V {V} vs {h['V']:.3f} ({100*(h['V']/V-1):+.2f} %), LCB {lcb} vs {h['LCB']:.3f}, KB {kb} vs {h['KB']:.3f}, KMt {kmt} vs {h['KMt']:.3f} ({100*(h['KMt']/kmt-1):+.2f} %)")
# vacio a T 0,8: tocas la flotacion en popa? cielo z 0,77: a T 0,80 con asiento 0 no. a T < 0,77 SI
for T in (0.70, 0.76, 0.78):
    h = c.hidro_vertical(T); P(f"  T {T}: cielo 0,770 {'bajo' if T > 0.77 else 'sobre'} flotacion: Awp {h['Awp']:.2f} (A4 nota: aproximado para T < 0,77)")
# C1 agua dulce
cd = json.load(open(os.path.join(H, "salida", "cond_v14_a7.json"))); a = cd["C1"]
for rho, nm in ((1.025, "mar"), (1.000, "dulce")):
    e = c.equilibrio(a["W"]/rho, (a["LCG"], 0.0, a["KG"]), 0.0, guess=(0.95, 0.0)); P(f"C1 {nm}: T {e['T']:.4f} m asiento {np.tan(np.radians(e['th']))*1950:.2f} cm")
e1 = c.equilibrio(a["W"]/1.025, (a["LCG"], 0.0, a["KG"]), 0.0, guess=(0.95, 0.0)); e2 = c.equilibrio(a["W"]/1.000, (a["LCG"], 0.0, a["KG"]), 0.0, guess=(0.95, 0.0))
P(f"dT agua dulce con igual Delta {34.404} t: +{100*(e2['T']-e1['T']):.2f} cm (A4 1,16 cm)")
h = c.hidro_vertical(0.95, 0.0)
P(f"TPC a T 0,95 (mar) {h['TPC']:.4f} t/cm (A4 0,771 en C1 'x 10,36'); FWA = Delta/(40 TPC) = {a['W']/(40*h['TPC'])*10:.2f} mm (A4 11,2 mm; adoptado 11 mm)")
h2 = c.hidro_vertical(e1["T"], e1["th"]); P(f"TPC en C1 (T {e1['T']:.4f}, trim): {h2['TPC']:.4f} -> FWA {a['W']/(40*h2['TPC'])*10:.2f} mm")
open(os.path.join(H, "salida", "v14_08.txt"), "w").write("\n".join(L))
