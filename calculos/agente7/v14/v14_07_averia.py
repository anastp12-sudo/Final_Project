"""V14-averia: 12 casos de casco x {C1, C5} con flotabilidad perdida (HSC 2.6 / Anexo 8), casco CON vacio de los tuneles (no inundable), motor propio A7 sin calibrar contra A4.
Compartimentos E1..E6 (x0,x1; BH de AG v14: dato A3), permeabilidad perm_A4 (A3 compartimentos_143.csv). G intacto (W, LCG, TCG, KG virtual con SL) de items A4 v14.
Salidas: T, asiento, escora de equilibrio, volumen perdido, margen de aberturas (A*: N,W,FALTA; B: + E/B) y Hs_adm = 2 x margen; GZmax residual, rango, area (<= min(27 gr, inundacion progresiva)).
python3 -I v14_07_averia.py"""
import os, sys, csv, json, numpy as np
from multiprocessing import Pool
from scipy.interpolate import PchipInterpolator
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "..", "c1"))
import a7v14 as V14
M = V14.M; R = V14.R; rad = np.radians
COMP = {"E1": (0.0, 2.0, 0.85), "E2": (2.0, 5.5, 0.85), "E3": (5.5, 10.0, 0.85), "E4": (10.0, 14.0, 0.95), "E5": (14.0, 18.0, 0.60), "E6": (18.0, 99.0, 0.95)}
CASOS = ["E1", "E2", "E3", "E4", "E5", "E6", "E1+E2", "E2+E3", "E3+E4", "E4+E5", "E5+E6", "E4+E5+E6"]
from v01_cargas import cargas
CA = cargas()
AB = []
for r in csv.DictReader(open(os.path.join(R, "agente3", "salida_c1", "aberturas_c1.csv"))):
    try: z = float(r["z_inf"]); x0 = float(r["x0"])
    except: continue
    if z != z or x0 != x0: continue
    AB.append(dict(id=r["id"], x0=x0, x1=float(r["x1"]), y0=float(r["y0"]), y1=float(r["y1"]), z=z, clase=r["clase"]))
c = V14.CascoT(801)
def void_est(n, d):
    """area, My, Mz del vacio (2 tuneles) por estacion del casco (interpolado de las estaciones del CSV; 0 fuera de 0..2,985)"""
    nx, ny, nz = n; A = []; My = []; Mz = []
    for k, (P1, P2) in enumerate(c.polys):
        cc = d - nx*c.tx[k]; a = y = z = 0.0
        for P in (P1, P2):
            q = V14.clip_poly(P, ny, nz, cc)
            if len(q) >= 3:
                aa, my, mz = V14.pm(q); a += aa; y += my; z += mz
        A.append(a); My.append(y); Mz.append(z)
    f = lambda v: np.interp(c.x, c.tx, v, left=0.0, right=0.0)
    return f(A), f(My), f(Mz)
TQ = dict(x0=2.5, x1=5.15, yint=1.87, z1=1.857)   # TF_E/TF_B (A3 tanques_listado.csv, dato)
FILL = {"C1": 1.0, "C5": 0.10}
COND_ACT = ["C1"]
def tanques(n, d, ph_cond):
    """area/momentos de la region |y|>=1,87, z<=1,857 bajo el plano de flotacion, por estacion (x 2,5-5,15): se devuelve la 'flotabilidad recuperada' (tanques llenos no se inundan)"""
    nx, ny, nz = n; A = np.zeros(c.N); My = np.zeros(c.N); Mz = np.zeros(c.N)
    for k in np.nonzero((c.x >= TQ["x0"]) & (c.x <= TQ["x1"]))[0]:
        poly = [tuple(p) for p in c.V[k]]
        # recorte por flotacion y por z<=z1
        p1 = V14.clip_poly(poly, ny, nz, d-nx*c.x[k]); p1 = V14.clip_poly(p1, 0.0, 1.0, TQ["z1"]) if len(p1) >= 3 else p1
        for sg in (+1, -1):
            q = V14.clip_poly(p1, -sg, 0.0, -TQ["yint"]) if len(p1) >= 3 else []   # sg*y >= yint
            if len(q) >= 3:
                a, my, mz = V14.pm(q); A[k] += a; My[k] += my; Mz[k] += mz
    return A, My, Mz
def eff(T, th, ph, comps, cond="C1"):
    thr = rad(th); phr = rad(ph); n = (np.sin(thr), -np.cos(thr)*np.sin(phr), np.cos(thr)*np.cos(phr)); d = n[0]*M.XREF + n[2]*T
    A, My, Mz, b = c.secciones(np.array(n), d); Av, Myv, Mzv = void_est(n, d)
    A = A-Av; My = My-Myv; Mz = Mz-Mzv
    mu = np.zeros(c.N)
    for k in comps:
        x0, x1, p = COMP[k]; mu = np.where((c.x >= x0) & (c.x < x1), p, mu)
    f = 1.0-mu; Vl = np.dot(c.w, A*mu)
    if "E2" in comps:   # tanques de combustible E2 no se inundan si estan llenos: mu 0,85 -> 0,95 (1-fill) en su region (A4 usa la misma politica)
        At, Myt, Mzt = tanques(n, d, cond); dmu = 0.85-0.95*(1-FILL[cond])
        A = A; f_ = f.copy()
        # corrijo: buoyancy_recuperada = dmu * region
        Vrec = np.dot(c.w, At)*dmu; Vl -= Vrec
        V0_ = np.dot(c.w, A*f)+Vrec
        B = ((np.dot(c.w, A*f*c.x)+dmu*np.dot(c.w, At*c.x))/V0_, (np.dot(c.w, My*f)+dmu*np.dot(c.w, Myt))/V0_, (np.dot(c.w, Mz*f)+dmu*np.dot(c.w, Mzt))/V0_)
        return V0_, B, n, d, Vl
    V = np.dot(c.w, A*f); B = (np.dot(c.w, A*f*c.x)/V, np.dot(c.w, My*f)/V, np.dot(c.w, Mz*f)/V)
    return V, B, n, d, Vl
def equil(V0, G, ph, comps, guess, cond="C1"):
    T, th = guess
    def res(T, th):
        V, B, n, d, Vl = eff(T, th, ph, comps, cond); nn, u, w = c.ejes(th, ph); h = np.array(B)-np.array(G)
        return np.array([V-V0, h @ u]), h @ w, (n, d, Vl)
    for it in range(80):
        f, gz, _ = res(T, th)
        if abs(f[0]) < 1e-7 and abs(f[1]) < 1e-7: break
        eT, eth = 1e-4, 1e-3
        J = np.stack([(res(T+eT, th)[0]-f)/eT, (res(T, th+eth)[0]-f)/eth], 1)
        try: dx = np.linalg.solve(J, -f)
        except np.linalg.LinAlgError: return None
        dx[0] = np.clip(dx[0], -0.3, 0.3); dx[1] = np.clip(dx[1], -3, 3); T += dx[0]; th += dx[1]
    f, gz, ex = res(T, th)
    return dict(T=T, th=th, gz=gz, n=ex[0], d=ex[1], Vl=ex[2], ok=bool(abs(f[0]) < 1e-5 and abs(f[1]) < 1e-5))
def margenes(e):
    n = e["n"]; d = e["d"]; out = {}
    for tag, cls in (("A", ("N", "W", "FALTA")), ("B", ("N", "W", "FALTA", "E", "B"))):
        best = (9, None)
        for a in AB:
            if a["clase"] not in cls: continue
            for x in {a["x0"], a["x1"]}:
                for y in {a["y0"], a["y1"]}:
                    zw = (d-n[0]*x-n[1]*y)/n[2]; m = a["z"]-zw
                    if m < best[0]: best = (m, a["id"])
        out[tag] = best
    return out
def caso(args):
    cond, cs = args
    k = CA[cond]; G = (k["LCG"], k["TCG"], k["KGv"]); V0 = k["W"]/M.RHO; comps = cs.split("+")
    e0 = equil(V0, G, 0.0, comps, (1.2, 0.0), cond)
    if e0 is None or not e0["ok"]: return cond, cs, None
    g = (e0["T"], e0["th"]); ph = np.arange(0.0, 70.01, 2.5); gz = []; ex = []
    # curva desde la escora de equilibrio hacia estribor y babor: se calcula en [-10, 70]
    phis = np.concatenate([np.arange(-10.0, 0.0, 2.5), ph]); res = {}
    g = (e0["T"], e0["th"])
    for p in np.arange(0.0, 70.01, 2.5):
        e = equil(V0, G, p, comps, g, cond)
        if e is None: break
        g = (e["T"], e["th"]); res[p] = e["gz"]
    g = (e0["T"], e0["th"])
    for p in np.arange(-2.5, -10.01, -2.5):
        e = equil(V0, G, p, comps, g, cond)
        if e is None: break
        g = (e["T"], e["th"]); res[p] = e["gz"]
    P_ = np.array(sorted(res)); Z = np.array([res[p] for p in P_]); f = PchipInterpolator(P_, Z)
    tt = np.linspace(P_[0], P_[-1], 8001); gg = f(tt)
    i = np.where((gg[:-1] < 0) & (gg[1:] >= 0) & (tt[:-1] > -9))[0]  # cruce ascendente = equilibrio estable
    peq = float(tt[i[0]] - gg[i[0]]*(tt[i[0]+1]-tt[i[0]])/(gg[i[0]+1]-gg[i[0]])) if len(i) else 0.0
    j = np.where((gg[:-1] > 0) & (gg[1:] <= 0) & (tt[:-1] > peq+1))[0]; pend = float(tt[j[0]]) if len(j) else float(tt[-1])
    ee = equil(V0, G, peq, comps, (e0["T"], e0["th"]), cond); mg = margenes(ee)
    gzmax = float(gg[(tt >= peq) & (tt <= pend)].max()) if len(gg) else 0.0
    # inundacion progresiva (aberturas N,W,FALTA y E,B no estancas: se usa A4: aberturas no estancas) no recalculada: area hasta 27 gr (cota; A4 usa min(27, th_prog))
    lim = min(27.0, pend); mk = (tt >= peq) & (tt <= max(peq, lim)); area = float(np.trapezoid(np.clip(gg[mk], 0, None), rad(tt[mk]))) if mk.sum() > 1 else 0.0
    Tpp = e0["T"]+M.XREF*np.tan(rad(e0["th"])); Tpr = e0["T"]-M.XREF*np.tan(rad(e0["th"]))
    # francobordo de borde
    S = c.S; n = ee["n"]; d = ee["d"]; fb = min(S["zd"][k_]-(d-n[0]*c.x[k_]-n[1]*S["hd"][k_])/n[2] for k_ in range(0, c.N, 4))
    return cond, cs, dict(T=e0["T"], th=e0["th"], Tpp=Tpp, Tpr=Tpr, Vl=e0["Vl"], peq=peq, rango=pend-peq, gzmax=gzmax, area=area, mA=mg["A"], mB=mg["B"], fb=fb)
if __name__ == "__main__":
    A4 = {(r["cond"], r["caso"]): r for r in csv.DictReader(open(os.path.join(R, "agente4", "c1_motor", "salida", "averia_casos.csv")))}
    jobs = [(cd, cs) for cd in ("C1", "C5") for cs in CASOS]
    with Pool(4) as p: out = p.map(caso, jobs)
    L = []
    def P(s=""): print(s); L.append(s)
    P(f"{'cond caso':14s} | {'T':>6s} {'A4':>6s} | {'asiento':>7s} {'A4':>7s} | {'V perd':>6s} {'A4':>6s} | {'phi_eq':>6s} {'A4':>5s} | {'rango':>5s} {'A4':>5s} | {'area':>6s} {'A4':>6s} | {'GZmax':>5s} {'A4':>5s} | {'marg A*':>7s} {'abertura':>15s} {'A4':>6s} | {'marg B':>6s} {'abertura':>10s} {'A4':>6s} | {'HsA':>4s} {'HsB':>4s} | {'fb':>5s}")
    resum = []
    for cd, cs, r in out:
        if r is None: P(f"{cd} {cs}: no converge"); continue
        a = A4.get((cd, cs))
        P(f"{cd+' '+cs:14s} | {r['T']:6.3f} {float(a['T']):6.3f} | {r['th']:+7.2f} {float(a['asiento_deg']):+7.2f} | {r['Vl']:6.2f} {float(a['volumen_perdido_m3']):6.2f} | {r['peq']:+6.2f} {float(a['escora_eq_deg']):+5.2f} | {r['rango']:5.1f} {float(a['rango_deg'] or 0):5.1f} | {r['area']:6.4f} {float(a['area_m_rad']):6.4f} | {r['gzmax']:5.3f} {float(a['GZmax_res_m']):5.3f} | {r['mA'][0]:+7.3f} {r['mA'][1]:>15s} {float(a['margen_aberturas_A_m']):+6.3f} | {r['mB'][0]:+6.3f} {r['mB'][1]:>10s} {float(a['margen_aberturas_B_m']):+6.3f} | {2*r['mA'][0]:4.2f} {2*r['mB'][0]:4.2f} | {r['fb']:+5.3f}")
        resum.append((cd, cs, r, a))
    P("\nPeor caso por criterio (A7 | A4):")
    for nm, key, rev in (("menor margen A* (Hs)", lambda t: t[2]["mA"][0], False), ("menor margen B (Hs con escotillas)", lambda t: t[2]["mB"][0], False), ("menor GZmax residual", lambda t: t[2]["gzmax"], False), ("menor rango", lambda t: t[2]["rango"], False), ("mayor escora eq", lambda t: abs(t[2]["peq"]), True), ("menor fb de borde", lambda t: t[2]["fb"], False)):
        w = sorted(resum, key=key, reverse=rev)[0]; P(f"  {nm}: {w[0]} {w[1]}: A7 {key(w):.3f}")
    P("A4 (hs_postaveria/ averia.txt v14): peor Hs 1,68 (A*) / 1,61 (B) en C5 E4+E5+E6")
    json.dump([(cd, cs, {k: (v if not isinstance(v, tuple) else list(v)) for k, v in r.items()}) for cd, cs, r, a in resum], open(os.path.join(H, "salida", "averia_v14_a7.json"), "w"), default=float)
    open(os.path.join(H, "salida", "v14_07_averia.txt"), "w").write("\n".join(L))
