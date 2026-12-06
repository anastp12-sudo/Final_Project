"""C1-V29..: tablas 9.1 (hidrostaticas), 9.2 (calados Delta-LCG), 10 (KN) y 8 (KG limite) del cuadernillo vs motor A7."""
import os, sys, re, numpy as np
from multiprocessing import Pool
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7_motor as M
MD = os.path.abspath(os.path.join(H, "..", "..", "..", "entregables", "C1", "informe", "informe_C1.md"))
num = lambda s: float(s.replace("−", "-").replace(",", "."))
def tabla(tag):
    t = open(MD, encoding="utf-8").read().split("\n"); i = [k for k, l in enumerate(t) if l.startswith("TABLA#" + tag + "|")][0]; rows = []
    for l in t[i + 3:]:
        if not l.startswith("|"): break
        rows.append([num(x.strip()) for x in l.strip().strip("|").split("|")])
    return rows
def trim(a):
    D, LCG = a; c = M.Casco(1601)
    e = c.equilibrio(D / M.RHO, (LCG, 0.0, 0.0), 0.0, guess=(0.93, 0.0)); T, th = e["T"], e["th"]
    h = c.hidro_vertical(T, th)
    return D, LCG, T, th, h
if __name__ == "__main__":
    L = []
    def P(s=""): print(s); L.append(s)
    c = M.Casco(2001)
    P("== 9.1 hidrostaticas (informe vs A7), dif % ==")
    mx = {}
    cols = ["V", "LCB", "KB", "Awp", "LCF", "KMt", "KMl", "TPC", "MTC"]
    for r in tabla("hidro"):
        T = r[0]; h = c.hidro_vertical(T)
        v = dict(V=r[1] / 1.025, LCB=r[3], KB=r[4], Awp=r[5], LCF=r[6], KMt=r[7], KMl=r[8], TPC=r[9], MTC=r[10])
        d = {k: 100 * (v[k] - h[k]) / h[k] for k in cols}
        for k in cols: mx[k] = max(mx.get(k, 0), abs(d[k]))
        # Delta con forro y apendices [EST]: relacion
        if abs(T-0.95) < 1e-6 or abs(T - 1.0) < 1e-6: P(f"  T {T}: Delta informe {r[1]} A7 {h['V']*1.025:.3f}; con forro {r[2]} (+{100*(r[2]/r[1]-1):.2f} %)")
    P("  max |dif| %: " + " ".join(f"{k} {mx[k]:.3f}" for k in cols))
    P("  Delta/T pares coherentes con T 0,98: n/a")
    # 9.2
    rows = tabla("calados"); P(f"\n== 9.2 calados libre trimado: {len(rows)} filas ==")
    with Pool(4) as p: res = p.map(trim, [(r[0], r[1]) for r in rows])
    mT = mTpp = mTpr = mas = mK = 0; worst = None
    for r, (D, LCG, T, th, h) in zip(rows, res):
        Tpp = T + M.LW / 2 * np.tan(np.radians(th)); Tpr = T - M.LW / 2 * np.tan(np.radians(th)); asi = 100 * M.LW * np.tan(np.radians(th))
        dd = (abs(r[2] - T), abs(r[3] - Tpp), abs(r[4] - Tpr), abs(r[5] - asi), 100 * abs(r[6] - h["KMt"]) / h["KMt"])
        mT, mTpp, mTpr, mas, mK = max(mT, dd[0]), max(mTpp, dd[1]), max(mTpr, dd[2]), max(mas, dd[3]), max(mK, dd[4])
        if dd[3] > 1.0 or dd[4] > 1.0: P(f"  fila {r[:2]}: asiento {r[5]} vs {asi:.2f}, KMt {r[6]} vs {h['KMt']:.3f}")
    P(f"  max |dT| {mT:.4f} m, |dTpp| {mTpp:.4f}, |dTpr| {mTpr:.4f}, |dasiento| {mas:.2f} cm, |dKMt| {mK:.3f} %")
    P("  diferencia de asiento firmada (informe - A7), cm: " + ", ".join(f"{r[5]-100*M.LW*np.tan(np.radians(x[3])):+.2f}" for r, x in list(zip(rows, res))[:10]))
    # 10 KN
    rows = tabla("kn"); P(f"\n== 10 KN cruzadas: {len(rows)} filas ==")
    angs = [5, 10, 15, 20, 25, 30, 40, 50, 60, 70, 80, 90]
    def knrow(r):
        D, LCG = r[0], r[1]; c = M.Casco(1601); guess = (0.93, 0.0); out = []
        for ph in angs:
            e = c.equilibrio(D / M.RHO, (LCG, 0.0, 0.0), float(ph), guess=guess); guess = (e["T"], e["th"])
            n, u, w = c.ejes(e["th"], ph); out.append(float((np.array(e["B"]) - np.array([LCG, 0, 0])) @ w))
        return out
    with Pool(4) as p: kn = p.map(knrow, rows)
    mxd = 0; mxr = 0
    for r, k in zip(rows, kn):
        for a, v, vi in zip(angs, k, r[2:]):
            if a <= 80: mxd = max(mxd, abs(v - vi)); mxr = max(mxr, abs(v - vi) / vi * 100)
        P(f"  Delta {r[0]:4.0f} LCG {r[1]:.3f}  KN(30) {r[7]:.3f}|{k[5]:.3f}  KN(40) {r[8]:.3f}|{k[6]:.3f}  KN(90) {r[13]:.3f}|{k[11]:.3f}")
    P(f"  max |dKN| (5-80 gr) {mxd:.4f} m; relativo {mxr:.3f} %")
    open(os.path.join(H, "salida", "v12_tablas.txt"), "w", encoding="utf-8").write("\n".join(L))
