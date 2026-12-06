"""C1-V26: angulo de inundacion con paso fino (0,1 gr) para C1, C5, C7, E3-C5: llenado (x 3,5; y 1,95; z 2,935), venteo (x 4,2; z 3,077), tapa motor ESC_MOT; borde de cubierta."""
import os, sys, csv, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7_motor as M
from v01_cargas import cargas
A = cargas(); c = M.Casco(1601)
R = os.path.abspath(os.path.join(H, "..", ".."))
AB = {r["id"]: r for r in csv.DictReader(open(os.path.join(R, "agente3", "salida_c1", "aberturas_c1.csv")))}
print([k for k in AB if "TF" in k or "ESC_MOT" in k], AB[[k for k in AB if "TF" in k][0]])
def pts(a): return [(x, abs(y), float(a["z_inf"])) for x in {float(a["x0"]), float(a["x1"])} for y in {float(a["y0"]), float(a["y1"])}]
for cond in ["C1", "C5", "C7", "E3-C5", "L0"]:
    k = A[cond]; V0 = k["W"]/M.RHO; G = (k["LCG"], 0, k["KGv"]); guess = (0.93, 0.0); res = {}
    prev = {i: None for i in AB}
    for ph in np.arange(0, 90.01, 0.25):
        e = c.equilibrio(V0, G, ph, guess=guess); guess = (e["T"], e["th"]); n = np.array(e["n"])
        for i, a in AB.items():
            try: z = float(a["z_inf"])
            except: continue
            if z != z or i in res: continue
            g = min(n @ np.array(p) - e["d"] for p in pts(a))
            if g < 0: res[i] = ph
    sel = {i: v for i, v in res.items() if any(s in i for s in ("TF", "ESC_MOT", "LLEN", "VENT"))}
    print(cond, {i: round(v, 2) for i, v in sorted(res.items(), key=lambda t: t[1])[:6]})
