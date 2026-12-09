"""V14-01/02: (a) re-suma independiente de pesos y centros de las 18 condiciones v14 (items A4 = dato de entrada) vs resumen de A4;
(b) equilibrio libre trimado con casco+vacio de los 2 tuneles (motor propio A7), T, asiento, Tpp/Tpr, KMt, GMc (GMc = KMt - KG - FS/W). python3 -I v14_01_cargas_hidro.py"""
import os, sys, csv, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7v14 as V
M = V.M; R = V.R
ITEMS = os.path.join(R, "agente4", "c1_salida", "c1_condiciones_items.csv"); RES = os.path.join(R, "agente4", "c1_salida", "c1_condiciones_resumen.csv")
it = {}
for r in csv.DictReader(open(ITEMS)): it.setdefault(r["cond"], []).append((float(r["masa_t"]), float(r["x"]), float(r["y"]), float(r["z"]), float(r["rho_iT_t_m"])))
res = {r["id"]: r for r in csv.DictReader(open(RES))}
print(list(res["C1"].keys()))
c = V.CascoT(801); c0 = V.CascoT(801, void=False)
out = {}; L = []
P = lambda s: (print(s), L.append(s))
P(f"{'cond':7s} {'W':>7s} {'dW':>6s} {'LCG':>6s} {'KG':>6s} {'TCG':>7s} | {'T':>6s} {'dT':>6s} {'asient':>7s} {'d(cm)':>6s} {'Tpp':>6s} {'Tpr':>6s} {'KMt':>6s} {'dKMt':>6s} {'GMc':>6s} {'dGMc':>6s} {'escora':>6s}")
for k, l in it.items():
    W = sum(i[0] for i in l); LCG = sum(i[0]*i[1] for i in l)/W; TCG = sum(i[0]*i[2] for i in l)/W; KG = sum(i[0]*i[3] for i in l)/W; FS = sum(i[4] for i in l)
    a = res[k]; W4 = float(a["W"]); 
    e = c.equilibrio(W/M.RHO, (LCG, 0.0, KG), 0.0, guess=(0.95, 0.0)); T, th = e["T"], e["th"]
    h = c.hidro_vertical(T, th); KMt = h["KMt"]; GMc = KMt - KG - FS/W
    Tpp = T + M.XREF*np.tan(np.radians(th)); Tpr = T - (19.5 - M.XREF)*np.tan(np.radians(th))
    # escora estatica: GM*sin(phi) = W*TCG ... usar GMc (momento escorante W*TCG)
    esc = np.degrees(np.arctan(TCG/GMc)) if GMc > 0 else float("nan")
    out[k] = dict(W=W, LCG=LCG, TCG=TCG, KG=KG, FS=FS, T=T, th=th, KMt=KMt, GMc=GMc, Tpp=Tpp, Tpr=Tpr, esc=esc)
    as_cm = np.tan(np.radians(th))*19.5*100
    P(f"{k:7s} {W:7.3f} {W-W4:+6.3f} {LCG:6.3f} {KG:6.3f} {TCG:+7.4f} | {T:6.4f} {T-float(a['T']):+6.4f} {as_cm:+7.2f} {as_cm-float(a['asiento_cm']):+6.2f} {Tpp:6.3f} {Tpr:6.3f} {KMt:6.3f} {KMt-float(a['KMt']):+6.3f} {GMc:6.3f} {GMc-float(a['GMc']):+6.3f} {esc:6.3f}")
json.dump(out, open(os.path.join(H, "salida", "cond_v14_a7.json"), "w"), indent=1)
open(os.path.join(H, "salida", "v14_01.txt"), "w").write("\n".join(L))
