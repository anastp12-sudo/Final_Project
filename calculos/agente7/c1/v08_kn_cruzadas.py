"""C1-V08: curvas cruzadas KN(Delta, phi) del motor A7 vs kn_cruzadas.csv de A4 (A4: LCG de cada Delta dado en el CSV; libre trimado).
KN depende del KG del punto G solo por el trimado (2.o orden): se calcula con G a zG = 0 y a zG = 1,8 m para acotar la convencion."""
import os, sys, csv, numpy as np
from multiprocessing import Pool
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7_motor as M
R = os.path.abspath(os.path.join(H, "..", ".."))
rows = list(csv.DictReader(open(os.path.join(R, "agente4", "c1_motor", "salida", "kn_cruzadas.csv"))))
A4 = {}
for r in rows: A4.setdefault((float(r["Delta_t"]), float(r["LCG"])), []).append((float(r["phi"]), float(r["KN"])))
def run(args):
    (D, LCG), zg = args
    c = M.Casco(1601); V0 = D/M.RHO; guess = (0.93, 0.0); out = []
    for ph, kn4 in A4[(D, LCG)]:
        if ph > 80: continue
        e = c.equilibrio(V0, (LCG, 0.0, zg), ph, guess=guess); guess = (e["T"], e["th"])
        n, u, w = c.ejes(e["th"], ph); kn = float((np.array(e["B"]) - np.array([LCG, 0, 0])) @ w)
        out.append((ph, kn, kn4))
    return D, zg, out
if __name__ == "__main__":
    keys = [k for k in A4 if k[0] in (24, 27, 29, 32, 34, 36, 40, 45, 50)]
    jobs = [(k, zg) for k in keys for zg in (0.0, 1.8)]
    L = []
    def P(s=""): print(s); L.append(s)
    P(f"{'Delta':>5s} {'zG':>4s} | max|dKN| m (phi 5-80) | en phi | max|dKN|/KN % (KN > 0,3) | max|dKN| m (phi<=60)")
    with Pool(4) as p: res = p.map(run, jobs)
    for D, zg, out in sorted(res):
        o = np.array(out); d = np.abs(o[:, 1] - o[:, 2]); i = int(np.argmax(d))
        m = o[:, 2] > 0.3; rel = np.max(d[m]/o[m, 2])*100; m60 = o[:, 0] <= 60
        P(f"{D:5.0f} {zg:4.1f} | {d.max():21.4f} | {o[i,0]:6.1f} | {rel:25.3f} | {d[m60].max():.4f}")
    open(os.path.join(H, "salida", "v08_kn_cruzadas.txt"), "w").write("\n".join(L))
