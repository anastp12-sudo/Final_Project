"""C1-V07: (a) calados/asiento/KMt/GM por condicion vs C0 v13 (c1_condiciones_resumen.csv = tabla canonica A4-95) y vs motor A4; (b) momento y brazo de viento con 48,7 m2 (A3-124);
(c) sensibilidad de K7 (area, phi1, presion); (d) escora por embarco (momentos de los items); (e) francobordo en Ppr y transposicion Delta_tab (A3-123)."""
import os, sys, csv, json, numpy as np
from scipy.interpolate import PchipInterpolator
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7_motor as M
from v01_cargas import cargas
R = os.path.abspath(os.path.join(H, "..", ".."))
rad = np.radians
A = cargas(); G = json.load(open(os.path.join(H, "salida", "gz_a7.json")))
res0 = {r["id"]: r for r in csv.DictReader(open(os.path.join(R, "agente4", "c1_salida", "c1_condiciones_resumen.csv")))}
L = []
def P(s=""): print(s); L.append(s)
cas = M.Casco(2001)
P("[a] Condiciones (libre trimado, rho 1,025). C0 = c1_condiciones_resumen.csv (equilibrio de C0 v13, T3.equilibrio con n = 121 estaciones). Asiento + = por popa.")
P(f"{'cond':7s} {'T A7':>7s} {'T C0':>7s} {'asi A7 cm':>9s} {'asi C0':>7s} {'Tpp A7':>7s} {'C0':>6s} {'Tpr A7':>7s} {'C0':>6s} {'KMt A7':>7s} {'C0':>6s} {'GMc A7':>7s} {'C0':>6s} {'dGM %':>6s} {'esc.est A7':>10s} {'C0':>6s}")
mx = dict(T=0, KMt=0, GM=0, asi=0)
for k in G:
    c = A[k]; o = G[k][0]; th = rad(o["th"]); r = res0[k]
    e = cas.equilibrio(c["W"]/M.RHO, (c["LCG"], 0.0, c["KGv"]), 0.25, guess=(o["T"], o["th"]))
    GM = e["GZ"]/np.sin(rad(0.25)); KMt = GM + c["KGv"]
    asi = 100*19.5*np.tan(th); Tpp = o["T"] + 9.75*np.tan(th); Tpr = o["T"] - 9.75*np.tan(th)
    gz = np.array([q["GZ"] for q in G[k]]); wey = np.array([q["wey"] for q in G[k]]); ph = np.array([q["phi"] for q in G[k]])
    g = gz - c["TCG"]*wey; est = 0.0
    if abs(c["TCG"]) > 1e-9:
        for i in range(len(ph)-1):
            if g[i] < 0 <= g[i+1]: est = ph[i] + (ph[i+1]-ph[i])*(-g[i])/(g[i+1]-g[i]); break
    d = 100*(GM - float(r["GMc"]))/float(r["GMc"])
    mx["T"] = max(mx["T"], abs(o["T"] - float(r["T"]))); mx["KMt"] = max(mx["KMt"], abs(KMt - float(r["KMt"]))/float(r["KMt"])*100); mx["GM"] = max(mx["GM"], abs(d)); mx["asi"] = max(mx["asi"], abs(asi - float(r["asiento_cm"])))
    P(f"{k:7s} {o['T']:7.4f} {float(r['T']):7.4f} {asi:+9.1f} {float(r['asiento_cm']):+7.1f} {Tpp:7.4f} {float(r['Tpp']):6.3f} {Tpr:7.4f} {float(r['Tpr']):6.3f} {KMt:7.4f} {float(r['KMt']):6.3f} {GM:7.4f} {float(r['GMc']):6.3f} {d:+6.2f} {est:10.3f} {float(r['escora_deg']):6.3f}")
P(f"max|dT| {mx['T']:.4f} m | max|dKMt| {mx['KMt']:.2f} % | max|dGMc| {mx['GM']:.2f} % | max|dasiento| {mx['asi']:.2f} cm (la diferencia de asiento es la de la malla de 121 estaciones de C0: A4-102 (b))")
# ---------- viento ----------
P("\n[b] Momento y brazo de viento (HSC A8 1.1 / IS 2.3): P = 504 Pa, A = 48,7 m2 constante (A3-124: plena carga), centroide 1,51 m s/ flotacion de C1 = 2,462 m s/ linea base; Z = centroide - T/2")
P(f"{'cond':7s} {'T m':>7s} {'Z m':>6s} {'M viento kN.m':>13s} {'lw1 m':>7s} {'lw2 m':>7s}   (A4: A por condicion 48,3-49,5 m2; lw1 A4 en c1_run.txt)")
a4lw = {}
for ln in open(os.path.join(R, "agente4", "c1_motor", "salida", "c1_run.txt")):
    t = ln.split()
    if t and t[0] in A and "lw1" in ln: a4lw[t[0]] = float(ln.split("lw1")[1].split()[0])
LW1 = {}
for k in ("L0", "C1", "C5", "C7", "E3-C5", "C8"):
    T = G[k][0]["T"]; Z = 1.51 + 0.9517 - T/2; Mv = 504*48.7*Z/1000; lw1 = 504*48.7*Z/(9.80665*A[k]["W"]*1000)
    LW1[k] = lw1; P(f"{k:7s} {T:7.4f} {Z:6.3f} {Mv:13.2f} {lw1:7.4f} {1.5*lw1:7.4f}   A4 lw1 {a4lw.get(k, float('nan')):.3f}")
# ---------- K7 ----------
def cruce(phi, f, desde=0.0, desc=False):
    for i in range(len(phi)-1):
        if phi[i] < desde: continue
        a, b = f[i], f[i+1]
        if (not desc and a < 0 <= b) or (desc and a >= 0 > b): return phi[i] + (phi[i+1]-phi[i])*a/(a-b)
    return None
def k7(k, area=48.7, phi1=15.0, p=504.0, tope=50.0):
    c = A[k]; o = G[k]; ph = np.array([q["phi"] for q in o]); gz0 = np.array([q["GZ"] for q in o]); wey = np.array([q["wey"] for q in o])
    ok = np.array([q["ok"] for q in o]); lim = int(np.argmax(~ok)) if (~ok).any() else len(ph)
    fi = PchipInterpolator(ph[:lim], gz0[:lim] - abs(c["TCG"])*wey[:lim]); tt = np.linspace(0, ph[lim-1], 9001); g = fi(tt)
    lw1 = p*area*(1.51 + 0.9517 - o[0]["T"]/2)/(9.80665*c["W"]*1000); lw2 = 1.5*lw1
    p0 = cruce(tt, g - lw1); pc1 = cruce(tt, g - lw2, p0 or 0)
    if p0 is None or pc1 is None: return None
    pc2 = cruce(tt, g - lw2, pc1, desc=True); phi2 = min(tope, pc2 if pc2 else 1e9)
    odd = lambda t: np.where(t >= 0, fi(np.clip(t, 0, ph[lim-1])), -fi(np.clip(-t, 0, ph[lim-1])))
    ta = np.linspace(p0 - phi1, pc1, 4001); a = float(np.trapezoid(lw2 - odd(ta), rad(ta)))
    tb = np.linspace(pc1, phi2, 4001); b = float(np.trapezoid(odd(tb) - lw2, rad(tb)))
    return p0, a, b
P("\n[c] Sensibilidad de K7 (b/a; phi0). Exigido b/a >= 1 y phi0 <= min(16, 0,8 thcub):")
P(f"{'cond':7s} {'base A 48,7 phi1 15':>22s} {'A x1,2':>16s} {'phi1 = 25':>14s} {'P x2 (1008 Pa)':>16s} {'phi1 critico (b/a = 1)':>24s}")
for k in ("C1", "C5", "C7", "E3-C5"):
    b0 = k7(k); b1 = k7(k, area=48.7*1.2); b2 = k7(k, phi1=25.0); b3 = k7(k, p=1008.0)
    lo, hi = 15.0, 60.0
    for _ in range(40):
        m = 0.5*(lo+hi); r = k7(k, phi1=m)
        if r[2] >= r[1]: lo = m
        else: hi = m
    f = lambda r: f"{r[0]:4.1f} {r[2]/r[1]:5.2f}"
    P(f"{k:7s} {f(b0):>22s} {f(b1):>16s} {f(b2):>14s} {f(b3):>16s} {lo:24.1f}   [A4: C1 33,0 / C5 30,5 / C7 30,1]")
# ---------- embarco ----------
P("\n[d] Escora por embarco: momento escorante = sum(items persona) * y (relativo a la condicion base) y escora linealizada atan(M/(Delta GMc)); vs motor completo (GZ(phi) = TCG cos phi)")
base = {"E1-C1": "C1", "E2-C1": "C1", "E3-C1": "C1", "E1-C5": "C5", "E2-C5": "C5", "E3-C5": "C5", "E4-C5": "C5", "H1-C5": "C5"}
P(f"{'cond':7s} {'dM t.m (TCG*W)':>14s} {'A4-99 (texto)':>13s} {'phi lineal':>10s} {'phi motor':>9s} {'limite K9':>9s}")
txt = {"E1-C1": "0,226 (1 pract.)", "E2-C5": "0,85 (4)", "E3-C5": "1,67 (8+1)"}
for k, b in base.items():
    dM = A[k]["TCG"]*A[k]["W"] - A[b]["TCG"]*A[b]["W"]
    o = G[k][0]; e = cas.equilibrio(A[k]["W"]/M.RHO, (A[k]["LCG"], 0, A[k]["KGv"]), 0.25, guess=(o["T"], o["th"])); GM = e["GZ"]/np.sin(rad(0.25))
    gz = np.array([q["GZ"] for q in G[k]]); wey = np.array([q["wey"] for q in G[k]]); ph = np.array([q["phi"] for q in G[k]]); g = gz - A[k]["TCG"]*wey
    est = next(ph[i] + (ph[i+1]-ph[i])*(-g[i])/(g[i+1]-g[i]) for i in range(len(ph)-1) if g[i] < 0 <= g[i+1])
    P(f"{k:7s} {dM:14.3f} {txt.get(k, ''):>13s} {np.degrees(np.arctan(A[k]['TCG']*A[k]['W']/(A[k]['W']*GM))):10.3f} {est:9.3f} {'<= 5':>9s}")
# ---------- francobordo ----------
P("\n[e] Francobordo en Ppr (x = 19,5): cubierta (trancanil) en x 19,5 vs Tpr; Ord. 4-17 4.3.1.2 costera: 75 Lw + 230 = 1 692,5 mm")
xs = cas.x; zd19 = float(np.interp(19.5, xs, cas.S["zd"])); P(f"z del trancanil en x 19,5 (offsets, PCHIP) = {zd19:.3f} m (A3: 3,050)")
a3fb = {"C1": 2135, "C2": 2144, "C4": 2115, "C5": 2089, "C7": 2109}
for k in ("C1", "C2", "C4", "C5", "C7"):
    th = rad(G[k][0]["th"]); Tpr = G[k][0]["T"] - 9.75*np.tan(th); fb = (zd19 - Tpr)*1000
    P(f"  {k}: Tpr {Tpr:.4f} m -> fb {fb:6.0f} mm (A3-122/A4-101: {a3fb[k]} mm; dif {fb-a3fb[k]:+.0f} mm = {100*(fb-a3fb[k])/a3fb[k]:+.2f} %) ; margen sobre 1 692,5: {fb/1692.5:.2f}x")
# ---------- transposicion ----------
P("\n[f] Transposicion de marcas (A3-123): Delta = Delta_tab(T_m) + 100 t TPC (Lw/2 - LCF)/Lw (t en m, + popa) vs Delta exacto")
for k in ("C1", "C5"):
    th = rad(G[k][0]["th"]); t = 19.5*np.tan(th); Tm = G[k][0]["T"]; h = cas.hidro_vertical(Tm)
    dt = h["Delta"] + 100*t*h["TPC"]*(9.75 - h["LCF"])/19.5
    P(f"  {k}: T_m {Tm:.4f}, asiento {100*t:+.2f} cm, Delta_tab {h['Delta']:.3f} t, TPC {h['TPC']:.4f}, LCF {h['LCF']:.3f} -> Delta 1.er orden {dt:.3f} t vs exacto {A[k]['W']:.3f} t: {100*(dt-A[k]['W'])/A[k]['W']:+.2f} % (A4: -0,05 / -0,10 %; A3: +0,18 %)")
    # identidades de marcas
    Tpp = G[k][0]["T"] + 9.75*np.tan(th); Tpr = G[k][0]["T"] - 9.75*np.tan(th); df = G[k][0]["T"] - (16 - 9.75)*np.tan(th)
    P(f"      marca de proa x 16: d_f {df:.4f}; d_f = Tpp - 0,82051 t -> {Tpp - 0.82051*(Tpp-Tpr):.4f}; Tpr = d_a + 1,21875 (d_f - d_a) -> {Tpp + 1.21875*(df-Tpp):.4f} (Tpr {Tpr:.4f})")
open(os.path.join(H, "salida", "v07_condiciones_viento.txt"), "w").write("\n".join(L))
