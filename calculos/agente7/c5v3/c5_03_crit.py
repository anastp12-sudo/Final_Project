"""C1-V04: comparacion de KN/GZ con A4 (gz_curvas.csv), criterios K1-K9 (exigido vs obtenido), angulos de inundacion, escora estatica.
Entrada: salida/gz_v14_a7.json (v03), cargas (v01), aberturas de A3 (aberturas_c1.csv: dato de entrada), curvas de A4 solo para COMPARAR.
Momento de viento: A = 48,7 m2 (A3-124; area constante en todas las condiciones, sensibilidad +-), centroide 2,462 m sobre la linea base (1,51 m sobre la flotacion de C1), P = 504 Pa."""
import os, sys, json, csv, re, numpy as np
from scipy.interpolate import PchipInterpolator
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c5_common as C4; V14 = C4.V14; M = C4.M
cargas = C4.cargas
R = os.path.abspath(os.path.join(H, "..", ".."))
A = cargas(); G = json.load(open(os.path.join(H, os.environ.get("C5_SAL", "salida"), "gz_c5_a7.json")))
# viento: v14 48,7 m2 con centroide 2,4617 m s/l.b. (incluye mastil 1,0 m2 a z 6,2, segun A4); C4: mastil 1,6 m2 a z 7,0 reemplaza al anterior
AREA = 48.7 - 1.0 + 1.6; ZC_BASE = (48.7*(1.51+0.9517) - 1.0*6.2 + 1.6*7.0)/AREA; P_VIENTO, PHI1 = 504.0, 15.0
L = []
def P(s=""): print(s); L.append(s)
rad = np.radians
# ---------- aberturas (dato de A3) ----------
AB = []
for r in csv.DictReader(open(os.path.join(R, "agente3", "salida_c1", "aberturas_c1.csv"))):
    try: z = float(r["z_inf"])
    except: continue
    if z != z: continue
    AB.append(dict(id=r["id"], x0=float(r["x0"]), x1=float(r["x1"]), y0=float(r["y0"]), y1=float(r["y1"]), z=z, clase=r["clase"]))
# C5 (A7): aberturas nuevas de C5 como "N" (abiertas, conservador): 3 descargas del espejo (x 0,0; 2 x DN100 |y| 0,46 z 1,75; DN65 |y| 0,75 z 1,90)
# y la boca del cuello de ganso del escape (x 0,15; |y| 1,40; z 2,90; DN250: 2 lineas). Datos de A4 (C5-25, C5-60). Con C5_SIN_ABERT=1 no se agregan (control).
if os.environ.get("C5_SIN_ABERT") != "1":
    AB += [dict(id="DESC_REF_DN100_E", x0=0.0, x1=0.0, y0=0.46, y1=0.46, z=1.75, clase="N"),
           dict(id="DESC_REF_DN100_B", x0=0.0, x1=0.0, y0=-0.46, y1=-0.46, z=1.75, clase="N"),
           dict(id="ESCAPE_BOCA_E (x 0,02-0,15 |y| 1,00 z 2,90)", x0=0.02, x1=0.15, y0=1.00, y1=1.00, z=2.90, clase="N"),
           dict(id="BI1_ESC_DN40", x0=0.30, x1=0.45, y0=0.58, y1=0.58, z=2.90, clase="N"),
           dict(id="BI1_VENT", x0=1.1, x1=1.3, y0=0.8, y1=0.8, z=3.00, clase="N"),
           dict(id="BI2_ESC_DN40", x0=15.25, x1=15.35, y0=0.67, y1=0.67, z=3.10, clase="N"),
           dict(id="BI2_VENT", x0=14.9, x1=15.1, y0=0.9, y1=0.9, z=3.15, clase="N")]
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
    gzs = gz0 - abs(c["TCG"])*wey
    out["phi_est"] = cruce(ph[:lim], gzs[:lim]) if abs(c["TCG"]) > 1e-9 else 0.0
    # raiz desde la izquierda: GZ0(0)=0 y gzs<0 -> primer cruce ascendente
    out["phi_est"] = float(cruce(ph[:lim], gzs[:lim], 0.0) or 0.0) if abs(c["TCG"]) > 1e-9 else 0.0
    return out
res = {k: evaluar(k) for k in A if k in G}
a4 = {}
for r in csv.DictReader(open(os.path.join(R, "agente4", "c5_salida", "c5_k1k9_v3.csv"))): a4[(r["cond"], r["K"])] = float(r["margen"])
P("== A7 C5-V03: K1-K9 de las 18 condiciones con los items C4 de A7 (motor A7, variante A, libre trimado) vs c4_k1k9_v3.csv de A4 (margen = obtenido - exigido) ==")
P(f"Viento: A {AREA:.2f} m2, centroide {ZC_BASE:.4f} m s/l.b. (mastil 1,6 m2 a z 7,0)")
P(f"{'cond':7s} " + " ".join(f"{k:>14s}" for k in ['K1 A7/A4','K2 A7/A4','K4 A7/A4','K5 A7/A4','K6 A7/A4','K7 A7/A4','K8 A7/A4','K9 A7/A4']) + "  K3 A7 / cumple")
peor = {}; allok = True
for cnd, r in res.items():
    c = A[cnd]; k7 = r["K7"]
    mg = {"K1": r["K1"]-0.15, "K2": r["K2"]-0.20, "K4": r["K4"]-r["K4_ex"], "K5": r["K5"]-0.03, "K6": r["K6"]-0.09,
          "K7": (k7["b"]-k7["a"]) if k7 else None, "K8": r["thf_used"]-40.0,
          "K9": (5.0 - r["phi_est"]) if (cnd.startswith(("E","H")) or cnd == "I1") else None}
    ok = dict(K1=r["K1"] >= 0.15, K2=r["K2"] >= 0.20, K3=r["K3"][0] >= 25, K4=r["K4"] >= r["K4_ex"], K5=r["K5"] >= 0.03, K6=r["K6"] >= 0.09,
              K7=(k7["ok"] if k7 else True), K8=r["thf_used"] >= 40, K9=(r["phi_est"] <= 5 and r["th_deck"] > r["phi_est"]))
    allok &= all(ok.values())
    cells = []
    for k in ["K1","K2","K4","K5","K6","K7","K8","K9"]:
        m = mg[k]; q = a4.get((cnd, k))
        cells.append(f"{(f'{m:+.3f}' if m is not None else '   -  '):>7s}/{(f'{q:+.3f}' if q is not None else '  -  '):>6s}" )
        if m is not None and q is not None:
            d = m - q; pk = peor.setdefault(k, [0, ""]);
            if abs(d) > abs(pk[0]): pk[0] = d; pk[1] = cnd
        if m is not None and (k not in peor or True):
            pass
    P(f"{cnd:7s} " + " ".join(cells) + f"  {r['K3'][0]:.1f} / {'TODOS CUMPLEN' if all(ok.values()) else 'NO: '+','.join(kk for kk,v in ok.items() if not v)}")
P(f"\nTodas las condiciones cumplen K1-K9 (A7): {allok}")
P("Maxima diferencia de margen A7 - A4 por criterio: " + "; ".join(f"{k} {v[0]:+.4f} ({v[1]})" for k, v in peor.items()))
# peores margenes A7
P("\nPeores margenes A7 (condicion):")
for k in ["K1","K2","K4","K5","K6","K7","K8","K9"]:
    vals = []
    for cnd, r in res.items():
        k7 = r["K7"]
        v = {"K1": r["K1"]-0.15, "K2": r["K2"]-0.20, "K4": r["K4"]-r["K4_ex"], "K5": r["K5"]-0.03, "K6": r["K6"]-0.09, "K7": (k7["b"]-k7["a"]) if k7 else None, "K8": r["thf_used"]-40.0,
             "K9": (5.0-r["phi_est"]) if (cnd.startswith(("E","H")) or cnd == "I1") else None}[k]
        if v is not None: vals.append((v, cnd))
    v, cnd = min(vals); P(f"  {k}: {v:+.4f} en {cnd}")
P("K3 minimo: " + str(min((r["K3"][0], cnd) for cnd, r in res.items())))
P("\nAngulos de inundacion y borde (A7) por condicion: thf_N, th_deck, GMc(slope)")
for cnd, r in res.items(): P(f"  {cnd:7s} thf_N {r['thf_N']:5.1f} borde {r['th_deck']:5.1f} esc.est {r['phi_est']:6.2f} GM(pend) {r['GM']:.3f}  lw1 {100*r['lw1']:.2f} cm")
json.dump({k: {kk: vv for kk, vv in v.items() if kk != "flood"} for k, v in res.items()}, open(os.path.join(H, os.environ.get("C5_SAL", "salida"), "criterios_c5_a7.json"), "w"), default=lambda o: float(o) if hasattr(o, "__float__") else str(o), indent=1)
open(os.path.join(H, os.environ.get("C5_SAL", "salida"), "c5_03_criterios.txt"), "w").write("\n".join(L))
