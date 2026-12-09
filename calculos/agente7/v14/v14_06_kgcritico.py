"""C1-V05: KG virtual critico (maximo) por desplazamiento, motor A7. Para cada Delta (y LCG de referencia de A4: kg_critico.csv, dato de entrada)
se calcula KN(phi) con libre trimado (G a KG = 2,5 m; la dependencia del trim con KG es de 2.o orden: se verifica con KG 2,0) y, para cada criterio,
el KG maximo por biseccion con GZ = KN - KG*(w.ez). K7 con A = 48,7 m2, centroide 2,462 m s/ base, P 504 Pa, phi1 15 gr. K3 >= 25 gr."""
import os, sys, csv, json, numpy as np
from scipy.interpolate import PchipInterpolator
from multiprocessing import Pool
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, '..', 'c1'))
import a7v14 as V14; M = V14.M
R = os.path.abspath(os.path.join(H, "..", ".."))
RHO_W = 1.025
rad = np.radians
AREA, ZC_BASE, PV, PHI1 = 48.7, 1.51 + 0.9517, 504.0, 15.0
PH = np.arange(0.0, 71.0, 1.0)
def knc(args):
    D, LCG, KGg, rho = args
    c = V14.CascoT(801); V0 = D / rho; G = (LCG, 0.0, KGg); guess = (0.93, 0.0)
    kn, wz, ns, ds, T0 = [], [], [], [], None
    for ph in PH:
        e = c.equilibrio(V0, G, ph, guess=guess); guess = (e["T"], e["th"])
        n, u, w = c.ejes(e["th"], ph)
        kn.append(float((np.array(e["B"]) - np.array([LCG, 0, 0])) @ w)); wz.append(float(w[2])); ns.append(n); ds.append(e["d"])
        if ph == 0: T0 = e["T"]
    # borde de cubierta
    S = c.S; pts = np.stack([c.x, S["hd"], S["zd"]], 1); g = [min(pts @ n - d) for n, d in zip(ns, ds)]
    th_deck = None
    for i in range(len(g) - 1):
        if g[i] >= 0 > g[i+1]: th_deck = PH[i] + (g[i] / (g[i] - g[i+1])); break
    e1 = c.equilibrio(V0, G, 0.25, guess=(T0, 0.0)); n, u, w = c.ejes(e1["th"], 0.25)
    KMt = float((np.array(e1["B"]) - np.array([LCG, 0, 0])) @ w) / np.sin(rad(0.25))
    return (D, LCG, rho), dict(LCG=LCG, T0=T0, KN=kn, wz=wz, th_deck=th_deck, KMt=KMt)
def cruce(phi, f, desde=0.0, desc=False):
    for i in range(len(phi) - 1):
        if phi[i] < desde: continue
        a, b = f[i], f[i+1]
        if (not desc and a < 0 <= b) or (desc and a >= 0 > b): return phi[i] + (phi[i+1]-phi[i]) * a / (a - b)
    return None
def cumple(KG, d, D):
    kn = np.array(d["KN"]); wz = np.array(d["wz"]); gz = kn - KG * wz
    fi = PchipInterpolator(PH, gz); tt = np.linspace(0, 70, 7001); g = fi(tt)
    res = {}
    res["K1"] = d["KMt"] - KG >= 0.15
    res["K2"] = fi(30.0) >= 0.20
    pm = tt[np.argmax(g)]
    res["K3"] = pm >= 25
    ex4 = 0.055 if pm >= 30 else 0.055 + 0.001 * (30 - pm)
    ar = lambda a, b: float(np.trapezoid(fi(np.linspace(a, b, 2001)), rad(np.linspace(a, b, 2001))))
    res["K4"] = ar(0, 30) >= ex4; res["K5"] = ar(30, 40) >= 0.03; res["K6"] = ar(0, 40) >= 0.09
    Z = ZC_BASE - d["T0"] / 2; lw1 = PV * AREA * Z / (9.80665 * D * 1000.0); lw2 = 1.5 * lw1
    p0 = cruce(tt, g - lw1)
    if p0 is None: res["K7"] = False; return res
    pc1 = cruce(tt, g - lw2, p0)
    if pc1 is None: res["K7"] = False; return res
    pc2 = cruce(tt, g - lw2, pc1, desc=True); phi2 = min(50.0, pc2 if pc2 else 1e9)
    odd = lambda t: np.where(t >= 0, fi(np.clip(t, 0, 70)), -fi(np.clip(-t, 0, 70)))
    ta = np.linspace(p0 - PHI1, pc1, 3001); a = float(np.trapezoid(lw2 - odd(ta), rad(ta)))
    tb = np.linspace(pc1, phi2, 3001); b = float(np.trapezoid(odd(tb) - lw2, rad(tb)))
    lim0 = min(16.0, 0.8 * (d["th_deck"] or 90))
    res["K7"] = (p0 <= lim0) and (b >= a)
    return res
def kgmax(d, D):
    out = {}
    for K in ("K1", "K2", "K3", "K4", "K5", "K6", "K7"):
        lo, hi = 1.0, 4.5
        if not cumple(lo, d, D)[K]: out[K] = None; continue
        if cumple(hi, d, D)[K]: out[K] = 99; continue
        for _ in range(40):
            m = 0.5 * (lo + hi)
            if cumple(m, d, D)[K]: lo = m
            else: hi = m
        out[K] = lo
    return out

if __name__ == "__main__":
    ref = list(csv.DictReader(open(os.path.join(R, "agente4", "c1_motor", "salida", "kg_critico.csv"))))
    L = []
    def P(s=""): print(s); L.append(s)
    jobs = [(float(r["Delta_t"]), float(r["LCG_ref"]), 2.5, 1.025) for r in ref]
    with Pool(4) as p: R1 = dict(p.map(knc, jobs))
    P(f"{'Delta':>5s} {'LCGref':>6s} {'KMt A7':>7s} {'KMt A4':>7s} {'thcub A7':>8s} {'A4':>5s} | KGv max A7 por criterio K1..K7 | A7 min rige | A4 min rige | dif")
    mx = 0
    for r in ref:
        D = float(r["Delta_t"]); d = R1[(D, float(r["LCG_ref"]), 1.025)]; km = kgmax(d, D)
        v = {k: x for k, x in km.items() if x is not None}; kmin = min(v.values()); rige = min(v, key=v.get)
        a4 = float(r["KGv_max"]); 
        if D <= 55: mx = max(mx, abs(kmin - a4))
        P(f"{D:5.0f} {float(r['LCG_ref']):6.2f} {d['KMt']:7.3f} {float(r['KMt']):7.3f} {d['th_deck']:8.1f} {float(r['theta_cubierta']):5.1f} | " + " ".join(f"{(km[k] if km[k] is not None else float('nan')):6.3f}" for k in ("K1","K2","K3","K4","K5","K6","K7")) + f" | {kmin:6.3f} {rige} | {a4:6.3f} {r.get('rige','')} | {kmin-a4:+.3f}")
    P(f"max|dif KGv max| (Delta <= 55 t) = {mx:.3f} m")
    # regla GMc: nodos Delta 26-35 x LCG 8,0-8,8, mar y agua dulce
    P("\nREGLA GMc (A4-118 R01, v14): GMc_req(nodo) = KMt(nodo, trim libre, rho) - (KGlim - 0,10); max sobre Delta 26-35 t, LCG 8,0-8,8 m; mar y agua dulce")
    for rho in (1.025, 1.000):
        jobs = [(float(D), L_, 2.5, rho) for D in range(26, 36) for L_ in (8.0, 8.4, 8.8)]
        with Pool(4) as p: RR = dict(p.map(knc, jobs))
        best = (0, None)
        for (D, L_, rr), d in RR.items():
            km = kgmax(d, D); kmin = min(v for v in km.values() if v is not None); req = d["KMt"]-kmin+0.10
            if req > best[0]: best = (req, (D, L_, kmin, d["KMt"], min(km, key=lambda k: km[k] if km[k] is not None else 9)))
        P(f"  rho {rho:.3f}: GMc_req max = {best[0]:.3f} m en Delta {best[1][0]:.0f} t, LCG {best[1][1]:.1f}: KGlim {best[1][2]:.3f} (rige {best[1][4]}), KMt {best[1][3]:.3f}  (A4: 2,244 m; regla 2,25 m)")
    open(os.path.join(H, "salida", "v14_06_kgcrit.txt"), "w").write("\n".join(L))
