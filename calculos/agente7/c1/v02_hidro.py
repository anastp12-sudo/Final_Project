"""C1-V02: hidrostaticas propias (motor A7) vs (a) hidrostaticas_mar_1025.csv de A3 (casco.py, asiento 0) y (b) hidrostaticas_motor.csv de A4 (con asiento); tolerancia +-1 %."""
import os, sys, csv, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7_motor as M
R = os.path.abspath(os.path.join(H, "..", ".."))
c = M.Casco(2001)
L = []
def P(s=""): print(s); L.append(s)
A3 = {round(float(r["T"]), 3): r for r in csv.DictReader(open(os.path.join(R, "agente3", "salida_c03", "hidrostaticas_mar_1025.csv")))}
cols = ["V", "LCB", "KB", "Awp", "LCF", "KMt", "KMl", "TPC", "MTC"]
a3c = {"V": "V", "LCB": "LCB", "KB": "KB", "Awp": "Awp", "LCF": "LCF", "KMt": "KMt", "KMl": "KMl", "TPC": "TPC", "MTC": "MTC"}
P("[a] Asiento 0, agua de mar 1,025: motor A7 vs A3 (casco.py, hidrostaticas_mar_1025.csv). Dif % (A7 - A3)/A3")
P(f"{'T':>5s} " + " ".join(f"{k:>8s}" for k in cols))
mx = {k: 0 for k in cols}; mxr = {k: 0 for k in cols}
for T in np.arange(0.5, 1.301, 0.05):
    h = c.hidro_vertical(T)
    r = A3[round(T, 3)]
    d = {k: 100*(h[k]-float(r[a3c[k]]))/float(r[a3c[k]]) for k in cols}
    for k in cols: mx[k] = max(mx[k], abs(d[k]))
    P(f"{T:5.2f} " + " ".join(f"{d[k]:+8.3f}" for k in cols))
P("max|dif| % " + " ".join(f"{mx[k]:8.3f}" for k in cols) + "    (tolerancia 1 %)")
P("\n[b] Con asiento: motor A7 vs A4 (hidrostaticas_motor.csv; asiento + = por popa [convencion A4 coincide: Tpp = T + (Lw/2) tan th])")
a4 = list(csv.DictReader(open(os.path.join(R, "agente4", "c1_motor", "salida", "hidrostaticas_motor.csv"))))
cmp4 = {"V": "V_m3", "LCB": "LCB", "KB": "KB", "Awp": "Awp", "LCF": "LCF", "KMt": "KMt", "KMl": "KMl", "TPC": "TPC", "MTC": "MTC"}
mx4 = {k: 0 for k in cols}; n = 0
for r in a4:
    T = float(r["T_m"]); th = float(r["asiento_deg"])
    h = c.hidro_vertical(T, th)
    for k in cols:
        ref = float(r[cmp4[k]]); dd = 100*(h[k]-ref)/ref
        mx4[k] = max(mx4[k], abs(dd))
    n += 1
P(f"n = {n} filas (T 0,50-1,30 m, asiento -0,5..+0,5 gr). max|dif| % " + "  ".join(f"{k} {mx4[k]:.3f}" for k in cols))
P("   (dif de TPC/MTC/Awp en los extremos de T = 0,5 y asiento: las dos implementaciones difieren en como se corta la flotacion cerca de la quilla elevada y de la roda;)")
P("\n[c] Detalle en T 0,98 (flotacion de diseno), asiento 0, comparacion con C0 (resumen_c03.txt) y con A3-124:")
h = c.hidro_vertical(0.98)
ref = dict(V=33.7082, Delta=34.5509, LCB=8.3448, KB=0.6861, Awp=74.5445, LCF=7.8457, BMt=3.7549, KMt=4.4410, BMl=49.7769, KMl=50.4630, TPC=0.7641, MTC=0.8820, Am=2.4285, CB=0.3350, bwl=5.2658)
for k, v in ref.items(): P(f"  {k:6s} A3 {v:10.4f}  A7 {h[k]:10.4f}  dif {100*(h[k]-v)/v:+.3f} %")
open(os.path.join(H, "salida", "v02_hidro.txt"), "w").write("\n".join(L))
