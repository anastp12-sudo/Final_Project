"""A3-199: recalculo INDEPENDIENTE de lo esencial de A4-181/182 (C1 v14) con el casco de A3 + vacio del tunel (c0_v14.CT).
Reproducir: cd calculos/agente3 && python3 -I c1_199_recalculo_v14.py -> salida_c1/recalculo_199.txt
Calcula: (1) T, asiento, KMt, GMc de C1/C5/E3-C5 (W, LCG, KG de A4-181); (2) GZ(30 gr) y GZ(phi) con asiento libre (KN propio); (3) averia C5 E4+E5+E6 y C1 E1+E2 (flotabilidad perdida,
HSC 2.6.2) y margen a ESC_PP/ESC_CAD/ESCOBEN/ESC_EMERG -> Hs_adm = 2 x margen; palanca para Hs 2,0 m. (4) angulo de borde de cubierta C1. Ninguna regresion (R2 n/a). Unidades SI."""
import os, sys, math, json
import numpy as np
from scipy.optimize import fsolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import c0_v14 as V14
from casco import _simpson
CT = V14.CT; Lw = CT.p.Lw; RHO = 1.025; OUT = os.path.join(HERE, "salida_c1")
J = json.load(open(os.path.join(HERE, "..", "agente4", "c1_motor", "salida", "condiciones_motor.json")))
L = []
def P(s=""): print(s); L.append(s)
xs = np.linspace(0, CT.x_top, 161)
def vol(T, phi, th):
    A = np.array([CT.area_sumergida(x, T, phi, th) for x in xs]); a = np.array([r["area"] for r in A])
    V = _simpson(a, xs)
    return V, _simpson(a * xs, xs) / V, _simpson(a * np.array([r["yc"] for r in A]), xs) / V, _simpson(a * np.array([r["zc"] for r in A]), xs) / V
P("== A3-199 (1) Hidrostatica v14: equilibrio con CascoTunel (n = 801) vs A4-181 ==")
cond = {}
for k, W, LCG, KG, ref in (("C1", 34.4043, 8.1756, 1.7681, (0.9738, 2.886)), ("C5", 30.731, 8.641, 1.814, (0.9398, 2.506)), ("L0", 28.6085, 8.5801, 1.7647, (0.907, 2.553))):
    T, th = V14.equilibrio(W, LCG); h = V14.hid(T, th)
    tpp = T + Lw / 2 * math.tan(math.radians(th)); tpr = T - Lw / 2 * math.tan(math.radians(th))
    GM = h["KMt"] - KG; cond[k] = (W, LCG, KG, T, th)
    P(f"  {k}: W {W} LCG {LCG} KG {KG} -> T {T:.4f} (A4 {ref[0]}), asiento {Lw*math.tan(math.radians(th))*100:+.1f} cm, Tpp/Tpr {tpp:.3f}/{tpr:.3f}, KMt {h['KMt']:.4f}, GMc {GM:.3f} (A4 {ref[1]})")
P("\n== (2) GZ con asiento libre, C1 y C5 (casco hasta cubierta SIN casilla; A4 variante A) ==")
def gz(k, phi):
    W, LCG, KG, T0, th0 = cond[k]
    f = lambda p: [vol(p[0], phi, p[1])[0] * RHO - W, 10 * (vol(p[0], phi, p[1])[1] - LCG)]
    T, th = fsolve(f, [T0, th0], xtol=1e-7); V, lc, tcb, vcb = vol(T, phi, th)
    r = math.radians(phi); return abs(tcb) * math.cos(r) + vcb * math.sin(r) - KG * math.sin(r) - 0.0
for k, ref in (("C1", 0.768), ("C5", 0.731)):
    g = {p: gz(k, p) for p in (10, 20, 30, 40)}
    P(f"  {k}: GZ10 {g[10]:.3f}  GZ20 {g[20]:.3f}  GZ30 {g[30]:.3f} (A4 {ref})  GZ40 {g[40]:.3f} m; GZ10/sin10 = {g[10]/math.sin(math.radians(10)):.3f} (~GMc)")
# ---------------------------------------------------------------- averia (flotabilidad perdida)
LOC = {'E1': (0.0, 2.0, .95), 'E2': (2.0, 5.5, .85), 'E3': (5.5, 10.0, .85), 'E4': (10.0, 14.0, .95), 'E5': (14.0, 18.0, .60), 'E6': (18.0, 20.89, .95)}
def eqd(W, LCG, grupo, T0, th0):
    A_cache = {}
    def vm(T, th):
        a = np.array([CT.area_sumergida(x, T, 0.0, th)["area"] for x in xs]); V = _simpson(a, xs); M = _simpson(a * xs, xs)
        for g in grupo:
            x0, x1, mu = LOC[g]; m = (xs >= x0 - 1e-9) & (xs <= x1 + 1e-9); V -= mu * np.trapezoid(a[m], xs[m]); M -= mu * np.trapezoid((a * xs)[m], xs[m])
        return V, M / V
    f = lambda p: [vm(*p)[0] - W / RHO, vm(*p)[1] - LCG]
    return fsolve(f, [T0, th0], xtol=1e-8)
P("\n== (3) Averia y Hs post-averia (flotabilidad perdida con casco+vacio; E5 mu 0,60; E1 mu 0,95 = A4) ==")
ab = {"ESC_PP": (15.3, 15.9, 2.686), "ESC_CAD": (None, None, 2.943), "ESCOBEN_CADENA": (19.0, 19.5, 3.010), "ESC_EMERG": (None, None, 2.590)}
import csv
for r in csv.DictReader(open(os.path.join(HERE, "salida_c1", "aberturas_c1.csv"))):
    if r["id"] in ab: ab[r["id"]] = (float(r["x0"]) if "x0" in r else None,)  # placeholder
rows = {r[list(r.keys())[0]]: r for r in csv.DictReader(open(os.path.join(HERE, "salida_c1", "aberturas_c1.csv")))}
ks = list(next(iter(rows.values())).keys()); P("  (columnas aberturas_c1.csv: " + ", ".join(ks[:9]) + ")")
res = {}
for k, gr, ref in (("C5", ("E4", "E5", "E6"), (1.392, -4.56)), ("C1", ("E4", "E5", "E6"), (1.431, -4.00)), ("C1", ("E1", "E2"), None)):
    W, LCG, KG, T0, th0 = cond[k]; T, th = eqd(W, LCG, gr, 1.2, 0.0); tpp = T + Lw / 2 * math.tan(math.radians(th))
    P(f"  {k} + {'+'.join(gr)}: T {T:.3f} asiento {th:+.2f} gr Tpp {tpp:.3f}" + (f"   (A4 {ref[0]} / {ref[1]:+.2f})" if ref else "   (A4 Tpp 1,76 est.)"))
    res[(k, gr)] = (T, th)
T, th = res[("C5", ("E4", "E5", "E6"))]
P("  margen = z_inf - z_flot(x_abertura) (x al borde mas desfavorable); Hs_adm = 2 x margen; subir para Hs 2,0 m = 1,0 - margen")
for nm in ("ESC_PP", "ESC_CAD", "ESCOBEN_CADENA", "ESC_EMERG"):
    r = rows.get(nm)
    if r is None: continue
    x0 = float(r[ks[2]]); x1 = float(r[ks[3]]); z = float(r[ks[6]])
    zw = max(T + (Lw / 2 - x) * math.tan(math.radians(th)) for x in (x0, x1)); m = z - zw
    P(f"   {nm:15s} x {x0:.1f}-{x1:.1f} z_inf {z:.3f}  z_flot {zw:.3f}  margen {m:.3f}  Hs_adm {2*m:.2f} m  subir p/ 2,0 m: {max(0,1.0-m)*1000:.0f} mm  (A4: margen {{ESC_PP:.3f}}  )".replace("{ESC_PP:.3f}", "0,803/0,818/0,841/0,863 (PP/CAD/ESCOBEN/EMERG)"))
# ---------------------------------------------------------------- angulo de borde de cubierta
P("\n== (4) Angulo de inundacion del borde de cubierta (trancanil), C1, asiento libre ==")
W, LCG, KG, T0, th0 = cond["C1"]
def borde(phi):
    f = lambda p: [vol(p[0], phi, p[1])[0] * RHO - W, 10 * (vol(p[0], phi, p[1])[1] - LCG)]
    T, th = fsolve(f, [T0, th0], xtol=1e-7)
    # punto del trancanil mas bajo respecto a la flotacion inclinada: se evalua con area_sumergida (poligono) -> nivel del agua en cada x
    best = 1e9
    for x in np.arange(0.5, 18.0, 0.5):
        Tx = T + (Lw / 2 - x) * math.tan(math.radians(th)); y = float(CT.hd(x)); z = float(CT.zd(x)); r = math.radians(phi)
        # plano de agua (escora a estribor): nivel en y (cuerpo): z_w = (Tx*cos(phi)+ y*sin(phi))/cos(phi) = Tx + y tan(phi)  (aprox. rigida: no varia Tx con el lado)
        best = min(best, (Tx + y * math.tan(r)) * -1 + z)
    return best, T, th
for p0 in (28, 30, 32, 34):
    b, T, th = borde(p0); P(f"  phi {p0}: franco minimo del trancanil sobre el agua (aprox.) {b:+.3f} m")
open(os.path.join(OUT, "recalculo_199.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
