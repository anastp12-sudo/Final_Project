"""A7 C4-V06: sensibilidades de pesos: (S1) el margen NO absorbe (W +981 kg); (S2) 0,25 t de contra incendio de C0 no es un item (retiro 0); (S3) masas agregadas C4 +30 % [EST];
(S4) S2 + S3. GMc y asiento de C1, C5, C7, E3-C5 por equilibrio libre trimado (motor A7). Regla operativa GMc >= 2,25 m (A3/A4)."""
import os, sys, csv, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c4_common as C
M = C.M; c = C.V14.CascoT(801)
rows = list(csv.DictReader(open(C.ITEMS)))
Mn = json.load(open(os.path.join(H, os.environ.get("C4_SAL", "salida"), "c4_00.json")))["Mn"]
def cond(name, mod):
    l = []
    for r in rows:
        if r["cond"] != name: continue
        m = float(r["masa_t"]); it = r["item"]
        m = mod(it, m)
        l.append((m, float(r["x"]), float(r["y"]), float(r["z"]), float(r["rho_iT_t_m"])))
    return l
def run(name, mod, tag):
    l = cond(name, mod); W = sum(i[0] for i in l); LCG = sum(i[0]*i[1] for i in l)/W; KG = sum(i[0]*i[3] for i in l)/W; FS = sum(i[4] for i in l); TCG = sum(i[0]*i[2] for i in l)/W
    e = c.equilibrio(W/M.RHO, (LCG, 0, KG), 0.0, guess=(0.95, 0.0)); h = c.hidro_vertical(e["T"], e["th"])
    return W, LCG, KG, TCG, e["T"], np.tan(np.radians(e["th"]))*1950, h["KMt"] - KG - FS/W
def S0(it, m): return m
def S1(it, m): return m + Mn if it == "margen_15" else m          # el margen NO se consume: W crece (el item vuelve a 3,7315)
def S2(it, m): return m + 0.25 if it.startswith("C4: C0 contra") else m
def S3(it, m): return m*1.3 if (it.startswith("C4:") and m > 0) else m
def S4(it, m): return S3(it, S2(it, m))
def absorb_total(mod):
    # margen ajustado para que W = W de la condicion (el margen absorbe todo el neto)
    return mod
L = []
def P(s=""): print(s); L.append(s)
P(f"{'caso':44s} {'cond':6s} {'W':>7s} {'LCG':>7s} {'KG':>7s} {'T':>7s} {'asiento cm':>10s} {'GMc':>7s}")
for tag, mod in (("S0 canonico (margen absorbe 0,981 t)", S0), ("S1 margen NO absorbe (W +0,981 t)", S1)):
    for k in ("C1", "C5", "C7", "E3-C5"):
        W, LCG, KG, TCG, T, a, GM = run(k, mod, tag); P(f"{tag:44s} {k:6s} {W:7.3f} {LCG:7.4f} {KG:7.4f} {T:7.4f} {a:+10.2f} {GM:7.3f}")
# S2/S3/S4: el margen absorbe el neto del caso (W igual a v14)
for tag, mod in (("S2 retiro de contra incendio C0 = 0", S2), ("S3 masas C4 agregadas +30 %", S3), ("S4 = S2 + S3", S4)):
    net = None
    for k in ("C1", "C5", "C7", "E3-C5"):
        lis = cond(k, mod); Wm = sum(i[0] for i in lis)
        W0 = sum(i[0] for i in cond(k, S0))
        d = Wm - W0       # exceso respecto del canonico -> se resta del margen (en x 8,78 z 1,75)
        def mod2(it, m, mod=mod, d=d): return (mod(it, m) - d) if it == "margen_15" else mod(it, m)
        W, LCG, KG, TCG, T, a, GM = run(k, mod2, tag)
        netkg = (Mn + d)*1000
        P(f"{tag:44s} {k:6s} {W:7.3f} {LCG:7.4f} {KG:7.4f} {T:7.4f} {a:+10.2f} {GM:7.3f}   neto C4 {netkg:+.0f} kg = {(Mn+d)/3.7315*100:.0f} % del margen ; quedan {(3.7315-Mn-d):.2f} t = {(3.7315-Mn-d)/24.877*100:.1f} % de la rosca")
open(os.path.join(H, os.environ.get("C4_SAL", "salida"), "c4_06_sens.txt"), "w").write("\n".join(L))
