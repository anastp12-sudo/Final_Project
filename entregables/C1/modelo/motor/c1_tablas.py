"""C1.3.2 (A4-104): tablas hidrostaticas (calados 0,5-1,3 m, asiento -0,5..+0,5 gr, trim libre en la tabla Delta-LCG), curvas cruzadas KN 0-90 gr (trim libre), KG critico por desplazamiento (K1-K7)
y verificaciones de A3-121/123/124 con el motor propio. Reproducir: cd calculos/agente4/c1_motor && python3 -I c1_tablas.py"""
import os, sys, csv, math, json
import numpy as np
from multiprocessing import Pool
from scipy.interpolate import PchipInterpolator
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import motor as MO, c1_geom as G, c1_crit as K, c1_run as R
OUT = os.path.join(H, "salida"); RHO = 1.025
_G = {}
def _init(): R._init()
def kn_delta(arg):
    D, phis = arg; M = R._G["A"]; V = D/RHO
    # LCG de referencia: LCB en posicion adrizada y asiento 0 para ese volumen
    from scipy.optimize import brentq
    T0 = brentq(lambda T: M.vol(T, 0.0, 0.0)[0] - V, 0.2, 1.6); lcg = M.vol(T0, 0.0, 0.0)[1]
    ks = M.curva_KN(V, lcg, phis, T0=T0)
    return D, lcg, T0, [dict(phi=q["phi"], T=q["T"], th=q["th"], KN=q["KN"], acot=q["acotado"]) for q in ks]

if __name__ == "__main__":
    F = MO.CascoA3(); M = MO.Motor(F, F.Lw); c = F.c; L = []
    def P(s=""): print(s); L.append(s)
    # ---------- hidrostaticas por calado y asiento ----------
    Ts = np.round(np.arange(0.50, 1.3001, 0.05), 3); trims = [-0.5, -0.25, 0.0, 0.25, 0.5]; rows = []
    EXTRA = dict(f_forro=0.0146, V_ap=0.12)       # A3-124: t = 6 mm [EST] (S*t/V = +1,46 %), apendices 0,12 m3 [EST +-50 %]
    for th in trims:
        for T in Ts:
            h = M.hidro(float(T), th); tt = math.tan(math.radians(th)); Lw = F.Lw
            Vd = h["V"]*(1+EXTRA["f_forro"]) + EXTRA["V_ap"]
            rows.append(dict(T_m=T, asiento_deg=th, asiento_cm=round(100*Lw*tt, 1), Tpp=round(T+Lw/2*tt, 3), Tpr=round(T-Lw/2*tt, 3), V_m3=round(h["V"], 3), Delta_mar_t=round(h["Delta"], 3), Delta_dulce_t=round(h["V"]*1.0, 3),
                             Delta_mar_con_forro_ap_t=round(Vd*RHO, 3), LCB=round(h["LCB"], 3), KB=round(h["KB"], 3), Awp=round(h["Awp"], 2), LCF=round(h["LCF"], 3), IT=round(h["IT"], 2), BMt=round(h["BMt"], 3), KMt=round(h["KMt"], 3), KMl=round(h["KMl"], 2), TPC=round(h["TPC"], 3), MTC=round(h["MTC"], 3)))
    with open(os.path.join(OUT, "hidrostaticas_motor.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    P("[1] Hidrostaticas del motor propio (agua de mar 1,025; casco moldeado sin forro ni apendices), asiento 0 (completo en hidrostaticas_motor.csv; asiento -0,5..+0,5 gr)")
    P(f"{'T m':>5s} {'V m3':>7s} {'Delta t':>8s} {'D forro+ap':>10s} {'LCB m':>6s} {'KB m':>6s} {'Awp m2':>7s} {'LCF m':>6s} {'BMt m':>6s} {'KMt m':>6s} {'KMl m':>7s} {'TPC':>6s} {'MTC':>6s}")
    for r in rows:
        if r["asiento_deg"] == 0.0: P(f"{r['T_m']:5.2f} {r['V_m3']:7.3f} {r['Delta_mar_t']:8.3f} {r['Delta_mar_con_forro_ap_t']:10.3f} {r['LCB']:6.3f} {r['KB']:6.3f} {r['Awp']:7.2f} {r['LCF']:6.3f} {r['BMt']:6.3f} {r['KMt']:6.3f} {r['KMl']:7.2f} {r['TPC']:6.3f} {r['MTC']:6.3f}")
    # ---------- tabla Delta-LCG -> calados (trim libre) ----------
    P("\n[2] Calados con trim libre para Delta y LCG dados (T a Lw/2 | Tpp | Tpr | asiento cm (+popa) | KMt con asiento)")
    LC = [8.0, 8.2, 8.4, 8.6, 8.8]; rows2 = []
    P(f"{'Delta t':>8s} | " + " | ".join(f"LCG {l:.1f}".center(34) for l in LC))
    for D in (26, 27, 28, 29, 30, 31, 32, 33, 34, 35):
        line = f"{D:8.1f} | "; cells = []
        for l in LC:
            e = M.equilibrio(D/RHO, l, 0.0, guess=(0.9, 0.0)); h = M.hidro(e["T"], e["th"]); Lw = F.Lw; tt = math.tan(math.radians(e["th"]))
            rows2.append(dict(Delta_t=D, LCG=l, T_m=round(e["T"], 4), Tpp=round(e["T"]+Lw/2*tt, 4), Tpr=round(e["T"]-Lw/2*tt, 4), asiento_cm=round(100*Lw*tt, 1), asiento_deg=round(e["th"], 3), KMt=round(h["KMt"], 3)))
            cells.append(f"{e['T']:.3f} {e['T']+Lw/2*tt:.3f} {e['T']-Lw/2*tt:.3f} {100*Lw*tt:+5.1f} {h['KMt']:.3f}")
        P(line + " | ".join(cells))
    with open(os.path.join(OUT, "calados_delta_lcg.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows2[0].keys())); w.writeheader(); w.writerows(rows2)
    # ---------- curvas cruzadas ----------
    phis5 = np.arange(0.0, 90.1, 2.5); Ds = [24, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 40, 45, 50, 55, 60, 69]
    with Pool(4, initializer=_init) as pool: kn = pool.map(kn_delta, [(D, phis5) for D in Ds], chunksize=1)
    P("\n[3] Curvas cruzadas KN [m] (casco hasta cubierta, trim libre, LCG = LCB adrizado con asiento 0 para cada Delta; * = trim acotado a +-5 gr)")
    sh = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90]
    P(f"{'Delta t':>8s} {'LCG':>6s} | " + " ".join(f"{p:6d}" for p in sh))
    rowsk = []
    for D, lcg, T0, cv in kn:
        P(f"{D:8.1f} {lcg:6.3f} | " + " ".join(f"{[q['KN'] for q in cv if abs(q['phi']-p) < 1e-6][0]:6.3f}" + ("*" if [q['acot'] for q in cv if abs(q['phi']-p) < 1e-6][0] else "") for p in sh))
        for q in cv: rowsk.append(dict(Delta_t=D, LCG=round(lcg, 3), phi=q["phi"], T_normal=round(q["T"], 4), asiento_deg=round(q["th"], 3), KN=round(q["KN"], 4), trim_acotado=q["acot"]))
    with open(os.path.join(OUT, "kn_cruzadas.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rowsk[0].keys())); w.writeheader(); w.writerows(rowsk)
    # ---------- KG critico ----------
    aber, _ = G.aberturas(); noest = [a for a in aber if a["clase"] in ("N", "FALTA") and not a["id"].startswith("E3_ESCAPE")]; gas = [a for a in aber if a["id"].startswith("E3_ESCAPE")]       # A4-112: la salida de gases (cota 1,5 m, solo propuesta de A3) se informa aparte: ERA la causa de theta_f 40/12,9/5,5 gr a 55/60/69 t (no el llenado)
    xs_b = np.linspace(0.0, c.x_top, 85); borde = [(float(x), float(c.hd(x)), float(c.zd(x))) for x in xs_b]
    P("\n[4] KG critico por desplazamiento (KG virtual = KG + SL/Delta, incluye superficie libre); cada criterio por biseccion sobre KGv con KN de [3] (Pchip a 0,25 gr)")
    P(f"{'Delta t':>8s} {'T m':>6s} {'thcub':>6s} {'thf':>6s} {'lw1':>6s} | " + " ".join(f"{k:>7s}" for k in ("K1", "K2", "K3", "K4", "K5", "K6", "K7")) + " | KGv max  rige")
    fine = np.arange(0.0, 90.01, 0.25); rowsg = []
    for D, lcg, T0, cv in kn:
        phi5 = np.array([q["phi"] for q in cv]); KNf = PchipInterpolator(phi5, np.array([q["KN"] for q in cv]))(fine)
        # angulos de inundacion con la flotacion del propio equilibrio
        a_b = R.angulo_inundacion(M, cv, borde); th_deck = min(a for a in a_b if a is not None)
        fl = []
        for ab in noest:
            ang = [a for a in R.angulo_inundacion(M, cv, [(ab["x0"], ab["ymax"], ab["z"]), (ab["x1"], ab["ymax"], ab["z"])]) if a is not None]
            if ang: fl.append(min(ang))
        th_f = min(fl) if fl else None
        ag = [a_ for ab in gas for a_ in R.angulo_inundacion(M, cv, [(ab["x0"], ab["ymax"], ab["z"])]) if a_ is not None]; th_gas = min(ag) if ag else None
        e0 = M.equilibrio(D/RHO, lcg, 0.0, guess=(T0, 0.0)); h = M.hidro(e0["T"], e0["th"]); KMt = h["KMt"]
        Aw, zc, Zw, _ = G.viento(c, e0["T"], e0["th"]); lw1 = 504.0*Aw*Zw/(9810.0*D)
        def crit(KGv):
            gz = KNf - KGv*np.sin(np.radians(fine)); GM = KMt - KGv
            Rk, v = K.evaluar(fine, gz, GM, th_f, th_deck, wind=dict(lw1=lw1))
            return {k: ok for k, d_, e_, o_, m_, ok in Rk}
        lim = {}
        for k in ("K1", "K2", "K3", "K4", "K5", "K6", "K7"):
            lo, hi = 1.0, 6.0
            if crit(hi)[k]: lim[k] = None; continue
            if not crit(lo)[k]: lim[k] = float("nan"); continue      # A4-112: no cumple ni con KGv = 1,0 m (p. ej. theta_f < 30 gr trunca las areas): antes devolvia el piso 1,0 (fila anomala)
            for _ in range(40):
                mid = 0.5*(lo+hi)
                if crit(mid)[k]: lo = mid
                else: hi = mid
            lim[k] = lo
        gov = min((k for k in lim if lim[k] is not None and lim[k] == lim[k]), key=lambda k: lim[k], default=None)
        kgm = lim[gov] if gov else float("nan")
        if any(v_ is not None and v_ != v_ for v_ in lim.values()): gov = (gov or "") + " [n/c por theta_f]"
        P(f"{D:8.1f} {e0['T']:6.3f} {th_deck:6.1f} {(th_f if th_f is not None else float('nan')):6.1f} {lw1:6.3f} | " + " ".join(f"{lim[k]:7.3f}" if lim[k] and lim[k] == lim[k] else ("   n/c " if lim[k] is not None else "    >6 ") for k in lim) + f" | {kgm:6.3f}   {gov}")
        rowsg.append(dict(Delta_t=D, LCG_ref=round(lcg, 3), T_m=round(e0["T"], 4), KMt=round(KMt, 3), theta_cubierta=round(th_deck, 1), theta_f=(round(th_f, 1) if th_f is not None else '>90'), theta_escape_gases_z1p5=(round(th_gas, 1) if th_gas else ">90"), lw1=round(lw1, 4), **{f"KGv_max_{k}": (round(v, 3) if v and v == v else ("n/c" if v is not None else None)) for k, v in lim.items()}, KGv_max=round(kgm, 3), rige=gov))
    with open(os.path.join(OUT, "kg_critico.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rowsg[0].keys())); w.writeheader(); w.writerows(rowsg)
    # Delta en que KGv max = 1,85 m (KG maximo de las condiciones operativas): estabilidad no limita el calado hasta ese Delta (T_est de C1.3.5, supuesto: KG ~ 1,85 m a mayor carga)
    Dd = np.array([r["Delta_t"] for r in rowsg]); Kk = np.array([r["KGv_max"] if isinstance(r["KGv_max"], float) and r["KGv_max"] == r["KGv_max"] else 0.0 for r in rowsg]); Tt = np.array([r["T_m"] for r in rowsg]); thf = np.array([r["theta_f"] if r["theta_f"] != '>90' else 90.0 for r in rowsg])
    bad = np.where(Kk < 1.85)[0]
    if len(bad):
        i0 = bad[0]; P(f"  T_est (C1.3.5, propuesta): con KG 1,85 m todos los criterios se cumplen hasta Delta {Dd[i0-1]:.0f} t (T {Tt[i0-1]:.3f} m; theta_f {thf[i0-1]:.1f} gr, K7 KGmax {Kk[i0-1]:.2f}); a {Dd[i0]:.0f} t (T {Tt[i0]:.3f} m) theta_f cae a {thf[i0]:.1f} gr: LIMITA la abertura no estanca mas baja (llenado/venteo de A3-134: x 3,5/4,2, |y| 1,95, z 2,935/3,077) o el KG critico (ver filas con n/c) [A4-112]")
    _rs = {r_["id"]: r_ for r_ in csv.DictReader(open(R.RES))}; _kv = {k: float(v["KG"]) + float(v["FS_tm"])/float(v["W"]) for k, v in _rs.items()}
    P("  KG virtual de las condiciones operativas (v14, con SL): " + " | ".join(f"{k} {_kv[k]:.3f}" for k in ("L0", "C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "H1-C5")) + f"; maximo {max(_kv[k] for k in _kv if k != 'I1'):.3f} m")
    # ---------- sensibilidad del balance phi1 (K7) en C5 (menor GM) y C1 ----------
    P("\n[5] K7: sensibilidad al angulo de balance phi1 (HSC A8 1.1 da 15 gr; IS 2.3 fuera de rango): b/a y phi1 limite (b = a)")
    GZ = {}
    for r_ in csv.DictReader(open(os.path.join(OUT, "gz_curvas.csv"))):
        if r_["var"] == "A": GZ.setdefault(r_["cond"], []).append((float(r_["phi"]), float(r_["GZ"])))
    cj = json.load(open(os.path.join(OUT, "condiciones_motor.json")))
    for cid in ("C1", "C5", "C7"):
        phi = np.array([p for p, g in GZ[cid]]); gz = np.array([g for p, g in GZ[cid]]); w = cj[cid]
        out = []
        for p1 in (15, 20, 25, 30, 35, 40):
            m = K.meteorologico(phi, gz - abs(w["TCG"])*np.cos(np.radians(phi)), w["lw1"], w["th_f"], w["th_deck"], phi1=p1); out.append(f"phi1 {p1}: b/a {m['b']/m['a']:.2f}")
        lo, hi = 15.0, 90.0
        for _ in range(40):
            mid = 0.5*(lo+hi); m = K.meteorologico(phi, gz - abs(w["TCG"])*np.cos(np.radians(phi)), w["lw1"], w["th_f"], w["th_deck"], phi1=mid)
            if m["b"] >= m["a"]: lo = mid
            else: hi = mid
        P(f"  {cid}: " + "; ".join(out) + f"; phi1 limite {lo:.1f} gr")
    # ---------- sensibilidad: forro/apendices ----------
    P("\n[6] Efecto del forro (+1,46 %) y apendices (+0,12 m3) en GZ: volumen moldeado = (Delta/rho - 0,12)/1,0146 (A3-124), misma LCG")
    for cid in ("C1", "C5"):
        w = cj[cid]; V = w["W"]/RHO; Vm = (V - 0.12)/1.0146
        k0 = M.curva_KN(V, w["LCG"], [10, 20, 30, 40], T0=w["T"]); k1 = M.curva_KN(Vm, w["LCG"], [10, 20, 30, 40], T0=w["T"])
        P(f"  {cid}: dT {100*(k1[0]['T']-k0[0]['T']) if False else 0:.0f}; " + "; ".join(f"GZ{q0['phi']:.0f}: {q0['KN']-w['KGv']*math.sin(math.radians(q0['phi'])):.4f} -> {q1['KN']-w['KGv']*math.sin(math.radians(q1['phi'])):.4f} ({100*(q1['KN']/q0['KN']-1):+.2f} % KN)" for q0, q1 in zip(k0, k1)))
        e_a = M.equilibrio(V, w["LCG"], 0.0, guess=(w["T"], 0.0)); e_b = M.equilibrio(Vm, w["LCG"], 0.0, guess=(w["T"], 0.0)); P(f"      calado: moldeado {e_a['T']:.4f} m -> con forro y apendices {e_b['T']:.4f} m ({100*(e_b['T']-e_a['T']):+.2f} cm)")
    # ---------- sensibilidad LCG en KN ----------
    W5 = float(_rs["C5"]["W"]); L5 = float(_rs["C5"]["LCG"])
    P(f"\n[7] Sensibilidad de KN al LCG (Delta {W5:.3f} t, C5 v14): KN a 20 / 30 / 40 gr con LCG 8,0 / {L5:.2f} (C5) / 9,2")
    for lcg in (8.0, L5, 9.2):
        kk = M.curva_KN(W5/RHO, lcg, [20, 30, 40], T0=0.92); P(f"  LCG {lcg:.3f}: " + " ".join(f"{q['KN']:.4f}" for q in kk) + f"   asiento a 0 gr: {M.equilibrio(W5/RHO, lcg, 0.0, guess=(0.92,0.0))['th']:+.3f}")
    open(os.path.join(OUT, "c1_tablas.txt"), "w", encoding="utf-8").write("\n".join(L))
