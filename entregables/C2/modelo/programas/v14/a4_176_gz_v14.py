"""A4-176  CIERRE v14 (parte 3): brazos GZ(phi) CON TUNEL a los Delta/LCG/KG de v14 (V14C) vs v13 sin tunel, condiciones C1, C2, C5, C7 (casco hasta cubierta, sin casilla: cota inferior como c1_run.py;
asiento libre, TCG 0, sin superficie libre en el brazo; GM corregido en K1 con SL de las condiciones). Criterios K1-K6 (HSC A8 1.2-1.6; IS 25 gr informativo). K7-K9 y angulos de inundacion: ver A4-176 (sin cambio de geometria de cubierta).
Metodo = A3 c2_187_tunel.py (6b): V(phi, th) = V_casco - V_vacio(phi, th); LCB y TCB corregidos por el centroide del vacio. Reproducir: cd calculos/agente4/cierre_v14 && python3 -I a4_176_gz_v14.py (~5 min, 4 procesos) -> salida/a4_176.txt"""
import os, sys, json, math
import numpy as np
from multiprocessing import Pool
from scipy.optimize import fsolve
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); A3 = os.path.join(A4, "..", "agente3"); SAL = os.path.join(H, "salida")
sys.path.insert(0, A3); sys.path.insert(0, A4); sys.path.insert(0, os.path.join(A4, "c1_motor"))
import c1_crit as KR
import c2_180_geom as GM
from c2_187_tunel_geom import Tunel, CascoTunel
RHO = 1.025; PHIS = list(range(5, 81, 5))
RES = json.load(open(os.path.join(SAL, "condiciones_v14.json")))
DD = 0.04; Dt = 1.0*(1 + 2*DD); HUB = GM.zfondo(GM.XH, 1.10) + (0.15 - 0.5)*Dt
_G = {}
def _init():
    _G["c3"] = CascoTunel(Tunel(D=1.00, dD=DD, hub_z=HUB, y=1.10, x_full=1.85, alfa=12.0))
def vol(c3, T, phi, th, tunel):
    v = c3.volumen(T, phi, th)
    if not tunel: return v
    vv = c3.volumen_vacio(T, phi, th, dx=0.03); V = v["V"] - vv["V"]
    return dict(V=V, LCB=(v["V"]*v["LCB"] - vv["V"]*vv["x"])/V, TCB=(v["V"]*v["TCB"] - vv["V"]*vv["y"])/V, VCB=(v["V"]*v["VCB"] - vv["V"]*vv["z"])/V)
def gz(arg):
    esc, cid, phi, tunel = arg; c3 = _G["c3"]; c = RES[esc][cid]; W, LCG, KG, FS = c["W"], c["LCG"], c["KG"], c["FS_tm"] if "FS_tm" in c else 0.0
    KGv = KG + FS/W
    f = lambda v: [vol(c3, v[0], phi, v[1], tunel)["V"]*RHO - W, 10*(vol(c3, v[0], phi, v[1], tunel)["LCB"] - LCG)]
    s_ = fsolve(f, [c["T"], c["asiento_deg"]], xtol=1e-8); r = vol(c3, s_[0], phi, s_[1], tunel); ph = math.radians(phi)
    return esc, cid, phi, r["TCB"]*math.cos(ph) + (r["VCB"] - KGv)*math.sin(ph)
if __name__ == "__main__":
    L = []
    def P(s=""): print(s, flush=True); L.append(s)
    # FS_tm no esta en el json de a4_174: se toma de v13 (c1_condiciones_resumen.csv) porque los tanques no cambian
    import csv
    fs = {r["id"]: float(r["FS_tm"]) for r in csv.DictReader(open(os.path.join(A4, "c1_salida", "c1_condiciones_resumen.csv")))}
    for esc in RES:
        for cid in RES[esc]: RES[esc][cid]["FS_tm"] = fs.get(cid, 0.0)
    conds = ["C1", "C2", "C5", "C7"]
    tasks = [("V13", cid, ph, False) for cid in conds for ph in PHIS] + [("V14C", cid, ph, True) for cid in conds for ph in PHIS]
    with Pool(4, initializer=_init) as pool: out = pool.map(gz, tasks, chunksize=2)
    G = {}
    for esc, cid, ph, g in out: G.setdefault((esc, cid), {})[ph] = g
    P("A4-176  GZ con tunel (V14C: Delta/LCG/KG v14, casco con vacio) vs v13 sin tunel. K1-K6 (cota inferior: casco hasta cubierta, sin casilla).")
    P(f"{'cond':5s}{'esc':6s}{'GM c/SL':>8s}" + "".join(f"{p:>7d}" for p in PHIS) + f"{'phiGZmax':>9s}{'GZmax':>7s}{'GZ30':>7s}{'A0-30':>8s}{'A30-40':>8s}{'A0-40':>8s}  K1-K6")
    TAB = {}
    for cid in conds:
        for esc in ("V13", "V14C"):
            g = G[(esc, cid)]; phi = np.array([0.0] + PHIS, float); gzv = np.array([0.0] + [g[p] for p in PHIS])
            pm, gm_ = KR.gzmax(phi, gzv); g30 = float(np.interp(30, phi, gzv)); a30 = KR.area(phi, gzv, 0, 30); a3040 = KR.area(phi, gzv, 30, 40); a040 = KR.area(phi, gzv, 0, 40)
            GMc = RES[esc][cid]["GMc"]; ex4 = 0.055 if pm >= 30 else 0.055 + 0.001*(30 - pm)
            ok = [GMc >= 0.15, g30 >= 0.20, pm >= 15, a30 >= ex4, a3040 >= 0.03, a040 >= 0.09]; TAB[(esc, cid)] = dict(GM=GMc, g30=g30, pm=pm, gm=gm_, a30=a30, a3040=a3040, a040=a040, ok=all(ok))
            P(f"{cid:5s}{esc:6s}{GMc:8.3f}" + "".join(f"{gzv[1+i]:7.3f}" for i in range(len(PHIS))) + f"{pm:9.0f}{gm_:7.3f}{g30:7.3f}{a30:8.4f}{a3040:8.4f}{a040:8.4f}  {'CUMPLE' if all(ok) else 'NO'}")
    P("\nDelta v14 - v13 (mismos phi): dGZ [m] en 20/30/40/60 gr y de las areas:")
    for cid in conds:
        a, b = G[("V13", cid)], G[("V14C", cid)]
        P(f"  {cid}: dGZ20 {b[20]-a[20]:+.3f} dGZ30 {b[30]-a[30]:+.3f} dGZ40 {b[40]-a[40]:+.3f} dGZ60 {b[60]-a[60]:+.3f} | dA0-30 {TAB[('V14C',cid)]['a30']-TAB[('V13',cid)]['a30']:+.4f} dA0-40 {TAB[('V14C',cid)]['a040']-TAB[('V13',cid)]['a040']:+.4f}  dGM {RES['V14C'][cid]['GMc']-RES['V13'][cid]['GMc']:+.3f}")
    json.dump({f"{k[0]}_{k[1]}": v for k, v in G.items()}, open(os.path.join(SAL, "a4_176_gz.json"), "w"))
    open(os.path.join(SAL, "a4_176.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
