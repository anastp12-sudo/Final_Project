"""V14-extra: margen 15 % SUMA, Delta de C1 (descomposicion), Ord. 4-17 4.3.1.1/4.3.1.2 con v14, Lw/b. python3 -I v14_10_extra.py"""
import os, sys, csv, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7v14 as V14
M = V14.M; R = V14.R
L = []
def P(s=""): print(s); L.append(s)
it = {}
for r in csv.DictReader(open(os.path.join(R, "agente4", "c1_salida", "c1_condiciones_items.csv"))): it.setdefault(r["cond"], []).append((r["item"], float(r["masa_t"]), float(r["x"]), float(r["z"])))
for k in ("L0", "C1"):
    mar = [m for n, m, x, z in it[k] if n == "margen_15"][0]
    ros = sum(m for n, m, x, z in it[k] if n in [q[0] for q in it["L0"]] and n != "margen_15")
    P(f"{k}: margen_15 {mar:.4f} t ; rosca sin margen (items de L0) {ros:.4f} t -> margen/rosca {mar/ros:.4f} (A4 0,15 SUMA) ; rosca con margen {ros+mar:.3f}")
names0 = {q[0]: q for q in it["L0"]}
d = {}
for n, m, x, z in it["C1"]:
    if n.startswith("maquinaria_motores") or n.startswith("TUNEL") or n.startswith("HELICES"): d[n] = m
P("v14 motor+reductor / tunel / helices (items C1): " + "; ".join(f"{k[:22]} {v:.3f}" for k, v in d.items()))
mot13 = 2.958; dD = d["maquinaria_motores_y_reductores"] - mot13 + 0.161 + 0.040
P(f"Delta aprox v13->v14 = motor {d['maquinaria_motores_y_reductores']-mot13:+.3f} + tunel 0,161 + helices 0,040 = {dD:+.3f} t ; con margen 15 % SUMA: {dD*1.15:+.3f} t (A4 +1,496 = 1,10+0,161+0,040+0,195)")
P(f"  1,15 x (1,100+0,161+0,040) = {1.15*1.301:.3f} t ; Delta C1 v13 32,908 + {1.15*1.301:.3f} = {32.908+1.15*1.301:.3f} (A4 34,404)")
cd = json.load(open(os.path.join(H, "salida", "cond_v14_a7.json"))); a = cd["C1"]
P(f"\nOrd. 4-17 4.3.1.1: Lw/nabla^(1/3) con nabla = {a['W']/1.025:.3f} m3: {19.5/(a['W']/1.025)**(1/3):.3f} (> 4,2 exigido; v13 6,14)")
zd = 3.050; Tpr = a["Tpr"]; P(f"Ord. 4-17 4.3.1.2 francobordo en Ppr, C1: trancanil {zd:.3f} - Tpr {Tpr:.3f} = {1000*(zd-Tpr):.0f} mm (A4 2 126; exigido 75 Lw + 230 = 1 692,5 mm): {'cumple' if 1000*(zd-Tpr) >= 1692.5 else 'NO'}")
for k in ("C5", "C7"):
    b = cd[k]; P(f"   {k}: {1000*(zd-b['Tpr']):.0f} mm")
c = V14.CascoT(801); e = c.hidro_vertical(a["T"], a["th"]); P(f"4.3.1.3 Lw/bwl con bwl {e['bwl']:.3f} (C1 trimado): {19.5/e['bwl']:.3f} (3 < . < 5; v13 3,71)")
open(os.path.join(H, "salida", "v14_10.txt"), "w").write("\n".join(L))
