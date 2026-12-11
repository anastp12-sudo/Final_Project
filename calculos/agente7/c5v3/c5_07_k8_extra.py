"""A7 C5v3: angulo de inundacion de las aberturas de ventilacion nuevas (tomas/salidas de E3 de A3-253/254, ventilaciones de BI1/BI2) en C1, C3, E3-C5, I1. Datos: c5_aberturas_C1_v3.csv (A3)."""
import os, sys, json, csv, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
G = json.load(open(os.path.join(H, "salida", "gz_c5_a7.json")))
AB = [("E3_TOMA_E", 7.55, 8.50, 1.6, 1.6, 3.55), ("E3_TOMA_B", 7.55, 8.50, -1.6, -1.6, 3.55), ("E3_SALIDA_E", 7.5, 7.5, 0.5, 1.45, 3.55), ("E3_SALIDA_B", 7.5, 7.5, -1.45, -0.5, 3.55),
      ("BI1_VENT", 1.1, 1.3, 0.8, 0.8, 3.00), ("BI2_VENT", 14.9, 15.1, 0.9, 0.9, 3.15)]
def inund(cond, a):
    _, x0, x1, y0, y1, z = a
    pts = [(x, abs(y), z) for x in {x0, x1} for y in {y0, y1}]
    g = np.array([min(np.array(o["n"]) @ np.array(p) - o["d"] for p in pts) for o in G[cond]]); ph = np.array([o["phi"] for o in G[cond]])
    for i in range(len(g) - 1):
        if g[i] >= 0 and g[i+1] < 0: return ph[i] + (ph[i+1]-ph[i]) * g[i] / (g[i] - g[i+1])
    return None
out = []
for c in ("C1", "C3", "E3-C5", "I1", "C7"):
    out.append(f"{c}: " + " ; ".join(f"{a[0]} {inund(c, a)}" for a in AB))
print("\n".join(out)); open(os.path.join(H, "salida", "c5_07_k8_extra.txt"), "w").write("\n".join(out))
