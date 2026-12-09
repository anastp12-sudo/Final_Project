"""C1-V04: comparacion de KN/GZ con A4 (gz_curvas.csv), criterios K1-K9 (exigido vs obtenido), angulos de inundacion, escora estatica.
Entrada: salida/gz_v14_a7.json (v03), cargas (v01), aberturas de A3 (aberturas_c1.csv: dato de entrada), curvas de A4 solo para COMPARAR.
Momento de viento: A = 48,7 m2 (A3-124; area constante en todas las condiciones, sensibilidad +-), centroide 2,462 m sobre la linea base (1,51 m sobre la flotacion de C1), P = 504 Pa."""
import os, sys, json, csv, re, numpy as np
from scipy.interpolate import PchipInterpolator
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "..", "c1"))
import a7v14 as V14; M = V14.M
from v01_cargas import cargas
R = os.path.abspath(os.path.join(H, "..", ".."))
A = cargas(); G = json.load(open(os.path.join(H, "salida", "gz_v14_a7.json")))
AREA, ZC_BASE, P_VIENTO, PHI1 = 48.7, 1.51 + 0.9517, 504.0, 15.0
L = []
def P(s=""): print(s); L.append(s)
rad = np.radians
# ---------- A4 ----------
A4gz = {}
for r in csv.DictReader(open(os.path.join(R, "agente4", "c1_motor", "salida", "gz_curvas.csv"))):
    if r["var"] == "A": A4gz.setdefault(r["cond"], []).append((float(r["phi"]), float(r["KN"]), float(r["GZ"]), float(r["T"]), float(r["asiento"])))
A4kr = {}
for r in csv.DictReader(open(os.path.join(R, "agente4", "c1_motor", "salida", "criterios_condiciones.csv"))):
    if r["var"] == "A": A4kr[(r["cond"], r["K"])] = r
A4inu = {}
for r in csv.DictReader(open(os.path.join(R, "agente4", "c1_motor", "salida", "inundacion.csv"))):
    A4inu[(r["cond"], r["id"])] = r["phi_inund"]
# ---------- aberturas (dato de A3) ----------
AB = []
for r in csv.DictReader(open(os.path.join(R, "agente3", "salida_c1", "aberturas_c1.csv"))):
    try: z = float(r["z_inf"])
    except: continue
    if z != z: continue
    AB.append(dict(id=r["id"], x0=float(r["x0"]), x1=float(r["x1"]), y0=float(r["y0"]), y1=float(r["y1"]), z=z, clase=r["clase"]))
# apertura provisional de A3-125 (la que uso el motor de A4: x 3,8; |y| 2,7; z 2,931) para reproducir 52,5 gr
AB_OLD = dict(id="TF_LLENADO_VENTEO(A3-125 provisorio)", x0=3.8, x1=3.8, y0=2.7, y1=2.7, z=2.931, clase="FALTA")
cas = V14.CascoT(801)
def inund(cond, ab):
    pts = [(x, abs(y), ab["z"]) for x in {ab["x0"], ab["x1"]} for y in {ab["y0"], ab["y1"]}]
    g = []
    for o in G[cond]:
        n = np.array(o["n"]); g.append(min(n @ np.array(p) - o["d"] for p in pts))
    g = np.array(g); ph = np.array([o["phi"] for o in G[cond]])
    for i in range(len(g) - 1):
        if g[i] >= 0 and g[i+1] < 0: return ph[i] + (ph[i+1]-ph[i]) * g[i] / (g[i] - g[i+1])
    return None
def borde(cond):
    # borde de cubierta: min sobre las estaciones del trancanil (x, hd, zd)
    S = cas.S; pts = np.stack([cas.x, S["hd"], S["zd"]], 1)
    ph = np.array([o["phi"] for o in G[cond]]); g = []; ix = []
    for o in G[cond]:
        n = np.array(o["n"]); v = pts @ n - o["d"]; g.append(v.min()); ix.append(int(v.argmin()))
    g = np.array(g)
    for i in range(len(g) - 1):
        if g[i] >= 0 and g[i+1] < 0:
            return ph[i] + (ph[i+1]-ph[i]) * g[i] / (g[i] - g[i+1]), cas.x[ix[i+1]]
    return None, None
def cruce(phi, f, desde=0.0, desc=False):
    for i in range(len(phi) - 1):
        if phi[i] < desde: continue
        a, b = f[i], f[i+1]
        if (not desc and a < 0 <= b) or (desc and a >= 0 > b): return phi[i] + (phi[i+1]-phi[i]) * a / (a - b)
    return None
def area(fi, a, b):
    t = np.linspace(a, b, 3001); return float(np.trapezoid(fi(t), rad(t)))
GMtab = {}
rows = []
def evaluar(cond):
    c = A[cond]; o = G[cond]
    ph = np.array([q["phi"] for q in o]); gz0 = np.array([q["GZ"] for q in o]); wey = np.array([q["wey"] for q in o]); kn = np.array([q["KN"] for q in o])
    # GM por la pendiente inicial (GZ a 0,25 gr)
    e = cas.equilibrio(c["W"]/M.RHO, (c["LCG"], 0.0, c["KGv"]), 0.25, guess=(o[0]["T"], o[0]["th"]))
    GM = e["GZ"] / np.sin(rad(0.25))
    tcg = abs(c["TCG"]); gz = gz0 - tcg * wey
    ok = np.array([q["ok"] for q in o]); lim = int(np.argmax(~ok)) if (~ok).any() else len(ph)   # curva valida hasta aqui
    fi0 = PchipInterpolator(ph[:lim], gz0[:lim]); fi = PchipInterpolator(ph[:lim], gz[:lim])
    tt = np.linspace(0, ph[lim-1], 9001); gg = fi0(tt); im = int(np.argmax(gg)); 
    # refinamiento parabolico
    pm, gm = tt[im], gg[im]
    out = dict(cond=cond, W=c["W"], KGv=c["KGv"], T=o[0]["T"], trim_cm=100*(M.LW/2*2)*np.tan(rad(o[0]["th"])) / 2 * 1.0, GM=GM)
    out["asiento_cm"] = 100*M.LW*np.tan(rad(o[0]["th"]))      # Tpp - Tpr (+ popa)
    out["K1"] = GM; out["K2"] = float(fi0(30.0)); out["K3"] = (pm, gm)
    # inundacion y borde
    th_deck, x_deck = borde(cond)
    fl = {}
    for ab in AB + [AB_OLD]:
        fl[ab["id"]] = inund(cond, ab)
    out["th_deck"] = th_deck; out["x_deck"] = x_deck; out["flood"] = fl
    nn = [v for k, v in fl.items() if v is not None and any(a["id"] == k and a["clase"] in ("N", "FALTA") for a in AB)]
    out["thf_N"] = min(nn) if nn else 90.0
    out["thf_old"] = fl[AB_OLD["id"]]
    allw = [v for k, v in fl.items() if v is not None and k != AB_OLD["id"]]
    out["thf_any"] = min(allw) if allw else 90.0
    thf = out["thf_N"]
    out["thf_used"] = thf
    # areas con thf (K5/K6: hasta 40 o thf si thf < 40)
    lim40 = min(40.0, thf)
    A30 = area(fi0, 0, 30); pmx = pm
    ex4 = 0.055 if pmx >= 30 else 0.055 + 0.001*(30-pmx)
    out["K4"] = A30; out["K4_ex"] = ex4
    out["K5"] = area(fi0, 30, lim40) if lim40 > 30 else 0.0
    out["K6"] = area(fi0, 0, lim40)
    # K7
    Z = ZC_BASE - out["T"]/2
    lw1 = P_VIENTO*AREA*Z/(9806.65*c["W"]*1000.0/1000.0) if False else P_VIENTO*AREA*Z/(9.80665*c["W"]*1000.0)
    lw2 = 1.5*lw1
    f = fi(tt)
    p0 = cruce(tt, f - lw1); pc1 = cruce(tt, f - lw2, p0 or 0.0)
    pc2 = cruce(tt, f - lw2, pc1 or 0.0, desc=True) if pc1 else None
    lim0 = min(16.0, 0.8*(th_deck or 90))
    out["lw1"] = lw1; out["Zw"] = Z
    if p0 is not None and pc1 is not None:
        phi2 = min(50.0, thf, pc2 if pc2 else 1e9)
        tw = p0 - PHI1
        gm_odd = lambda t: np.where(t >= 0, fi(np.clip(t, 0, ph[lim-1])), -fi(np.clip(-t, 0, ph[lim-1])))
        ta = np.linspace(tw, pc1, 4001); a = float(np.trapezoid(lw2 - gm_odd(ta), rad(ta)))
        tb = np.linspace(pc1, phi2, 4001); b = float(np.trapezoid(gm_odd(tb) - lw2, rad(tb)))
        out["K7"] = dict(phi0=p0, lim0=lim0, a=a, b=b, ba=b/a, pc1=pc1, phi2=phi2, ok=(p0 <= lim0 and b >= a))
    else: out["K7"] = None
    # escora estatica (E*, H1, I1 y todas): GZ(phi) = TCG cos... -> raiz de gz con TCG (signo +)
    gzs = gz0 - c["TCG"]*wey
    out["phi_est"] = cruce(ph[:lim], gzs[:lim]) if abs(c["TCG"]) > 1e-9 else 0.0
    # raiz desde la izquierda: GZ0(0)=0 y gzs<0 -> primer cruce ascendente
    out["phi_est"] = float(cruce(ph[:lim], gzs[:lim], 0.0)) if abs(c["TCG"]) > 1e-9 else 0.0
    return out
res = {k: evaluar(k) for k in A if k in G}
# -------- A. comparacion de KN y GZ con A4 --------
P("== A. KN y GZ(phi) del motor A7 vs gz_curvas.csv de A4 (variante A, GZ simetrico TCG = 0) ==")
P(f"{'cond':7s} {'max|dGZ| m (0-80)':>18s} {'en phi':>7s} {'max|dKN|/KN %':>14s} {'(KN>=0,3)':>10s} {'dT m (phi 0)':>13s} {'dasiento cm':>12s}  estado (GZ +-0,01 m; KN +-1 %)")
sum_gz = {}
for cnd, r in res.items():
    a4 = np.array(A4gz[cnd]); o = G[cnd]
    mg = 0; mk = 0; pg = 0
    for q in o:
        if q["phi"] > 80: continue
        i = int(round(q["phi"])); rr = a4[i]
        d = q["GZ"] - rr[2]
        if abs(d) > mg: mg, pg = abs(d), q["phi"]
        if abs(rr[1]) > 0.3: mk = max(mk, abs(q["KN"]-rr[1])/abs(rr[1])*100)
    dT = o[0]["T"] - a4[0][3]; dtr = 100*M.LW*np.tan(rad(o[0]["th"])) - a4[0][4]   # asiento A4 en grados: convertir
    a4tr = 100*M.LW*np.tan(rad(a4[0][4])); dtr = 100*M.LW*np.tan(rad(o[0]["th"])) - a4tr
    sum_gz[cnd] = (mg, pg, mk, dT, dtr)
    P(f"{cnd:7s} {mg:18.4f} {pg:7.0f} {mk:14.3f} {'':>10s} {dT:+13.4f} {dtr:+12.2f}  {'OK' if mg <= 0.01 and mk <= 1 else 'DISCREPANCIA'}")
# -------- B. criterios --------
def n1(s):
    return [float(x) for x in re.findall(r"-?\d+\.\d+|-?\d+", s.replace(",", "."))]
P("\n== B. Criterios K1-K9 (valor exigido / obtenido A7 / obtenido A4 / margen A7) ==")
hdr = f"{'cond':7s} {'W':>7s} {'KGv':>6s} | {'K1 GMc':>7s} {'A4':>6s} | {'K2 GZ30':>8s} {'A4':>6s} | {'K3 ang(GZmax)':>14s} {'A4':>11s} | {'K4':>6s} {'A4':>6s} | {'K5':>6s} {'A4':>6s} | {'K6':>6s} {'A4':>6s} | {'K7 phi0 b/a':>12s} {'A4':>11s} | {'thf':>5s} {'thcub':>6s} {'esc.est':>7s} {'A4':>5s}"
P(hdr)
for cnd, r in res.items():
    c = A[cnd]; k = lambda kk: A4kr.get((cnd, kk))
    a4k1 = n1(k("K1")["obtenido"])[0]; a4k2 = n1(k("K2")["obtenido"])[0]; a4k3 = n1(k("K3")["obtenido"])[:2]
    a4k4 = n1(k("K4")["obtenido"])[0]; a4k5 = n1(k("K5")["obtenido"])[0]; a4k6 = n1(k("K6")["obtenido"])[0]
    a4k7 = n1(k("K7")["obtenido"]) if k("K7") else None
    a4k8 = n1(k("K8")["obtenido"])[0]; a4k9 = n1(k("K9")["obtenido"])[0] if k("K9") else None
    k7 = r["K7"]
    k7s = f"{k7['phi0']:5.1f} {k7['ba']:5.2f}" if k7 else "   -     "
    a4k7s = f"{a4k7[0]:4.1f} {a4k7[-1]:5.2f}" if a4k7 else "   -    "
    P(f"{cnd:7s} {c['W']:7.3f} {c['KGv']:6.3f} | {r['K1']:7.3f} {a4k1:6.3f} | {r['K2']:8.3f} {a4k2:6.3f} | {r['K3'][0]:5.1f} ({r['K3'][1]:.3f}) {a4k3[0]:4.0f} ({a4k3[1]:.3f}) | {r['K4']:6.4f} {a4k4:6.4f} | {r['K5']:6.4f} {a4k5:6.4f} | {r['K6']:6.4f} {a4k6:6.4f} | {k7s:>12s} {a4k7s:>11s} | {r['thf_used']:5.1f} {r['th_deck']:6.1f} {r['phi_est']:7.2f} {a4k9 if a4k9 is not None else float('nan'):5.2f}")
P("\nExigidos: K1 >= 0,15 m | K2 >= 0,20 m | K3 >= 25 gr (1/16-IS; HSC 15) | K4 >= 0,055 m.rad | K5 >= 0,030 | K6 >= 0,090 | K7 phi0 <= min(16, 0,8 thcub) y b >= a | K8 thf >= 40 gr | K9 <= 5 gr y thcub > escora")
P("\nCumplimiento A7 por condicion (SI/NO):")
for cnd, r in res.items():
    c = A[cnd]; k7 = r["K7"]
    cu = dict(K1=r["K1"] >= 0.15, K2=r["K2"] >= 0.20, K3=r["K3"][0] >= 25, K4=r["K4"] >= r["K4_ex"], K5=r["K5"] >= 0.03, K6=r["K6"] >= 0.09, K7=(k7["ok"] if k7 else None), K8=r["thf_used"] >= 40, K9=(r["phi_est"] <= 5 and r["th_deck"] > r["phi_est"]))
    P(f"  {cnd:7s} " + " ".join(f"{kk}:{'-' if v is None else ('SI' if v else 'NO')}" for kk, v in cu.items()) + f"  | margenes: K1 {r['K1']-0.15:.2f} K2 {r['K2']-0.2:.3f} K4 {r['K4']-r['K4_ex']:.3f} K5 {r['K5']-0.03:.3f} K6 {r['K6']-0.09:.3f}" + (f" K7 b-a {k7['b']-k7['a']:.3f}" if k7 else ""))
# -------- C. inundacion --------
P("\n== C. Angulos de inundacion (gr; motor A7, libre trimado, 1 gr de paso; aberturas de A3 aberturas_c1.csv vigente A3-134) ==")
conds_show = ["L0", "C1", "C5", "C7", "E3-C5"]
ids = [a["id"] for a in AB if res["C1"]["flood"].get(a["id"]) is not None and res["C1"]["flood"][a["id"]] < 90]
P(f"{'abertura':44s} " + " ".join(f"{c:>6s}" for c in conds_show) + "   A4 (inundacion.csv, C1)")
for i in ids + [AB_OLD["id"]]:
    base = i.split("(")[0]
    a4 = A4inu.get(("C1", base), A4inu.get(("C1", "TF_LLENADO_VENTEO") if "TF_" in i else ("C1", i), ""))
    P(f"{i:44s} " + " ".join(f"{(res[c]['flood'][i] if res[c]['flood'][i] is not None else float('nan')):6.1f}" for c in conds_show) + f"   {a4}")
P(f"{'BORDE DE CUBIERTA (trancanil)':44s} " + " ".join(f"{res[c]['th_deck']:6.1f}" for c in conds_show) + f"   {A4inu.get(('C1','BORDE_CUBIERTA (trancanil)'),'')}   [x del primer punto sumergido C1: {res['C1']['x_deck']:.2f} m]")
P("thf adoptado (abertura clase N/FALTA con coordenadas) por condicion A7 / con la posicion provisoria de A4 (A3-125):")
for cnd, r in res.items(): P(f"  {cnd:7s} thf_A7 {r['thf_N']:5.1f} | con coord. A3-125: {r['thf_old']:5.1f} | A4 {n1(A4kr[(cnd,'K8')]['obtenido'])[0]:5.1f} | cualquier abertura (W/E/N/F): {r['thf_any']:5.1f} | borde {r['th_deck']:5.1f}")
json.dump({k: {kk: vv for kk, vv in v.items() if kk != "flood"} | {"flood": v["flood"]} for k, v in res.items()}, open(os.path.join(H, "salida", "criterios_v14_a7.json"), "w"), default=lambda o: float(o) if hasattr(o, "__float__") else str(o), indent=1)
open(os.path.join(H, "salida", "v14_04_criterios.txt"), "w").write("\n".join(L))
