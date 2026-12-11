"""A7 C5-V: angulo de inundacion de cada abertura relevante en C1 y E3-C5 (K8), con las aberturas nuevas de C5. Lee gz_c5_a7.json (c5_02) y usa el motor A7."""
import os, sys, json, csv, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c5_common as C; V14 = C.V14
R = C.R
G = json.load(open(os.path.join(H, "salida", "gz_c5_a7.json")))
AB = []
for r in csv.DictReader(open(os.path.join(R, "agente3", "salida_c1", "aberturas_c1.csv"))):
    try: z = float(r["z_inf"])
    except: continue
    if z != z: continue
    AB.append(dict(id=r["id"], x0=float(r["x0"]), x1=float(r["x1"]), y0=float(r["y0"]), y1=float(r["y1"]), z=z, clase=r["clase"]))
AB += [dict(id="DESC_REF_DN100 (z 1,75 |y| 0,46)", x0=0.0, x1=0.0, y0=0.46, y1=0.46, z=1.75, clase="N"),
       dict(id="ESCAPE_BOCA (z 2,90 |y| 1,00 x 0,02-0,15)", x0=0.02, x1=0.15, y0=1.00, y1=1.00, z=2.90, clase="N"),
       dict(id="BI1_ESC_DN40 (z 2,90)", x0=0.30, x1=0.45, y0=0.58, y1=0.58, z=2.90, clase="N"),
       dict(id="BI2_ESC_DN40 (z 3,10)", x0=15.25, x1=15.35, y0=0.67, y1=0.67, z=3.10, clase="N")]
def inund(cond, ab):
    pts = [(x, abs(y), ab["z"]) for x in {ab["x0"], ab["x1"]} for y in {ab["y0"], ab["y1"]}]
    g = []
    for o in G[cond]:
        n = np.array(o["n"]); g.append(min(n @ np.array(p) - o["d"] for p in pts))
    g = np.array(g); ph = np.array([o["phi"] for o in G[cond]])
    for i in range(len(g) - 1):
        if g[i] >= 0 and g[i+1] < 0: return ph[i] + (ph[i+1]-ph[i]) * g[i] / (g[i] - g[i+1])
    return None
out = []
for cond in ("C1", "E3-C5", "C3", "I1"):
    r = sorted(((inund(cond, a), a["id"], a["clase"]) for a in AB if inund(cond, a) is not None), key=lambda t: t[0])[:7]
    out.append(f"{cond}: " + " ; ".join(f"{i} {v:.1f} ({c})" for v, i, c in r))
for cond in ("C1", "E3-C5", "L0", "C7"):
    out.append(f"{cond} aberturas C5: " + " ; ".join(f"{a['id']} {inund(cond, a)}" for a in AB[-4:]))
print("\n".join(out)); open(os.path.join(H, "salida", "c5_05_k8.txt"), "w").write("\n".join(out))
