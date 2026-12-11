"""A7 C5-V06: sensibilidad de C1 y E3-C5 a la masa de C5 (+-30 % del bruto positivo [EST]; los retiros -572 kg fijos; el margen absorbe) y S_noabs: el margen NO absorbe. GMc, asiento (motor A7; sesgo propio de asiento +0,22 cm)."""
import os, sys, csv, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c5_common as C
M = C.M; c = C.V14.CascoT(801)
rows = list(csv.DictReader(open(C.ITEMS)))
J = json.load(open(os.path.join(H, "salida", "c5_00.json")))
def run(cond, f_pos, absorbe=True):
    l = []; extra = 0.0
    for r in rows:
        if r["cond"] != cond: continue
        m = float(r["masa_t"]); it = r["item"]
        if it.startswith("C5:") and m > 0: extra += m*(f_pos-1.0); m *= f_pos
        l.append([it, m, float(r["x"]), float(r["y"]), float(r["z"]), float(r["rho_iT_t_m"])])
    if absorbe:
        for q in l:
            if q[0] == "margen_15": q[1] -= extra
    else:
        for q in l:
            if q[0] == "margen_15": q[1] += J["Mn"]
    W = sum(q[1] for q in l); LCG = sum(q[1]*q[2] for q in l)/W; KG = sum(q[1]*q[4] for q in l)/W; FS = sum(q[5] for q in l)
    e = c.equilibrio(W/M.RHO, (LCG, 0, KG), 0.0, guess=(0.95, 0.0)); h = c.hidro_vertical(e["T"], e["th"])
    return W, LCG, KG, e["T"], np.tan(np.radians(e["th"]))*1950, h["KMt"] - KG - FS/W, extra
L = []
def P(s=""): print(s); L.append(s)
P(f"{'caso':44s} {'cond':6s} {'W':>7s} {'LCG':>7s} {'KG':>7s} {'T':>7s} {'asiento cm':>10s} {'GMc':>7s} {'extra C5 kg':>11s}")
for tag, f, ab in (("S0 canonico", 1.0, True), ("S1 bruto C5 +30 %", 1.3, True), ("S2 bruto C5 -30 %", 0.7, True), ("S3 margen NO absorbe (W +0,997 t de C5)", 1.0, False)):
    for k in ("C1", "E3-C5", "C5"):
        W, LCG, KG, T, a, GM, ex = run(k, f, ab); P(f"{tag:44s} {k:6s} {W:7.3f} {LCG:7.4f} {KG:7.4f} {T:7.4f} {a:+10.2f} {GM:7.3f} {ex*1000:11.0f}")
P("nota S3: items C5 y C4 sumados con el margen reducido en el CSV; 'no absorbe' = restituir al margen el neto C5 (0,9966 t) como masa adicional: W + 0,997 t")
open(os.path.join(H, "salida", "c5_06_sens.txt"), "w").write("\n".join(L))
