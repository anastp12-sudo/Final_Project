"""C4-V02 (copia de v14_04_gz.py con items C4 de A7): curvas GZ(phi) y KN con libre trimado, 0-90 gr (paso 1 gr), por condicion, con el motor A7 (casco desde offsets_puntos.csv).
G = (LCG, 0, KGv) (superficie libre como KG virtual); volumen = Delta/rho constante. Guarda salida/gz_v14_a7.json. Uso: python3 -I v03_gz.py [cond ...]"""
import os, sys, json, numpy as np
from multiprocessing import Pool
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c4_common as C4; V14 = C4.V14; M = C4.M
cargas = C4.cargas
PH = np.arange(0.0, 90.01, 1.0)
def curva(args):
    cond, W, LCG, KGv = args
    c = V14.CascoT(801)
    V0 = W / M.RHO; G = (LCG, 0.0, KGv)
    guess = (0.93, 0.0); out = []
    for ph in PH:
        e = c.equilibrio(V0, G, ph, guess=guess)
        # si no converge (muy grandes escoras), reintento con asiento acotado como A4: no se hace; se marca
        ok = bool(abs(e["res"][0]) < 1e-5 and abs(e["res"][1]) < 1e-5)
        n, u, w = c.ejes(e["th"], ph)
        Bx, By, Bz = e["B"]
        KN = (np.array(e["B"]) - np.array([LCG, 0, 0])) @ w
        out.append(dict(phi=float(ph), T=float(e["T"]), th=float(e["th"]), GZ=float(e["GZ"]), KN=float(KN), yB=float(By), zB=float(Bz), xB=float(Bx),
                        wey=float(w[1]), n=[float(v) for v in e["n"]], d=float(e["d"]), ok=ok))
        guess = (e["T"], e["th"])
    return cond, out
if __name__ == "__main__":
    A = cargas()
    conds = sys.argv[1:] or list(A.keys())
    jobs = [(k, A[k]["W"], A[k]["LCG"], A[k]["KGv"]) for k in conds]
    fn = os.path.join(H, os.environ.get("C4_SAL", "salida"), "gz_c4_a7.json")
    res = json.load(open(fn)) if os.path.exists(fn) else {}
    with Pool(6) as p:
        for cond, out in p.imap_unordered(curva, jobs):
            res[cond] = out; print(cond, "ok", sum(o["ok"] for o in out), "/", len(out), flush=True)
    json.dump(res, open(fn, "w"))
