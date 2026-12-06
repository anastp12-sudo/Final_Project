"""C1-V34: averia (informe sec. 12): metodo de flotabilidad perdida con el motor A7. G intacto (cond. de carga), flotabilidad = casco - mu*(volumen sumergido del compartimento averiado).
mu efectiva calibrada por caso para que T/asiento de equilibrio sean los de A4 (averia_casos.csv) -> luego se comparan escora, GZ residual, rango, area (sin recalibrar).
Entrada: averia_casos.csv (solo como dato A4 para calibrar y comparar)."""
import os, sys, csv, json, numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7_motor as M
c = M.Casco(1601); rad = np.radians
R = os.path.abspath(os.path.join(H, "..", "..", ".."))
rows = {(r["cond"], r["caso"]): r for r in csv.DictReader(open(os.path.join(R, "entregables", "C1", "modelo", "datos", "averia_casos.csv")))}
CA = json.load(open(os.path.join(H, "salida", "cargas_a7.json")))
EXT = {"E1": (-1, 2.0), "E2": (2.0, 5.5), "E3": (5.5, 10.0), "E4": (10.0, 14.0), "E5": (14.0, 18.0), "E6": (18.0, 21.0)}
def rango(caso):
    ks = caso.split("+"); return EXT[ks[0]][0], EXT[ks[-1]][1]
def eff(T, th, ph, mu, xr):
    r = c.integrales(T, th, ph); n = r["n"]; d = r["d"]
    A, My, Mz, b = c.secciones(np.array(n), d)
    f = np.where((c.x >= xr[0]) & (c.x < xr[1]), 1.0 - mu, 1.0)
    V = np.dot(c.w, A * f); B = (np.dot(c.w, A * f * c.x) / V, np.dot(c.w, My * f) / V, np.dot(c.w, Mz * f) / V)
    return V, B, n
def equil(V0, G, ph, mu, xr, guess):
    T, th = guess
    def res(T, th):
        V, B, n = eff(T, th, ph, mu, xr); nn, u, w = c.ejes(th, ph); h = np.array(B) - np.array(G)
        return np.array([V - V0, h @ u]), h @ w, V
    for it in range(80):
        f, gz, V = res(T, th)
        if abs(f[0]) < 1e-7 and abs(f[1]) < 1e-7: break
        eT, eth = 1e-4, 1e-3
        J = np.stack([(res(T + eT, th)[0] - f) / eT, (res(T, th + eth)[0] - f) / eth], 1)
        dx = np.linalg.solve(J, -f); dx[0] = np.clip(dx[0], -0.2, 0.2); dx[1] = np.clip(dx[1], -2, 2); T += dx[0]; th += dx[1]
    f, gz, V = res(T, th); return T, th, gz
L = []
def P(s=""): print(s); L.append(s)
P(f"{'cond caso':16s} {'mu_ef':>6s} | {'T A7':>6s} {'A4':>6s} | {'th A7':>7s} {'A4':>7s} | {'esc eq A7':>9s} {'A4':>6s} | {'GZmax res':>9s} {'A4':>6s} | {'rango A7':>8s} {'A4':>6s} | {'area A7':>7s} {'A4':>6s}")
for key in [("C1", "E1+E2"), ("C5", "E4+E5+E6"), ("C7", "E4+E5+E6"), ("C1", "E4+E5+E6"), ("C5", "E1+E2"), ("C1", "E2+E3")]:
    cond, caso = key; r = rows[key]; k = CA[cond]; G = (k["LCG"], k["TCG"], k["KGv"]); xr = rango(caso)
    T4, th4, Vp = float(r["T"]), float(r["asiento_deg"]), float(r["volumen_perdido_m3"])
    # mu efectiva = Vperd / volumen sumergido del tramo en el equilibrio de A4
    Vx = np.dot(c.w, c.integrales(T4, th4, 0.0)["A"] * ((c.x >= xr[0]) & (c.x < xr[1])))
    mu = Vp / Vx; V0 = k["W"] / M.RHO
    T0, th0, _ = equil(V0, G, 0.0, mu, xr, (T4, th4))
    # curva residual a partir del equilibrio
    ph = np.arange(0, 70.01, 1.0); gz = []; g = (T0, th0)
    for p in ph:
        T, th, z = equil(V0, G, p, mu, xr, g); g = (T, th); gz.append(z)
    gz = np.array(gz)
    # TCG en la curva: GZ ya incluye (B-G).w con TCG de G -> el cero de gz es el angulo de equilibrio
    i0 = np.where(np.diff(np.sign(gz)) != 0)[0]
    phi_eq = ph[i0[0]] + (ph[i0[0] + 1] - ph[i0[0]]) * gz[i0[0]] / (gz[i0[0]] - gz[i0[0] + 1]) if len(i0) else 0.0
    # equilibrio fino: gz(0) con TCG -> angulo
    from scipy.interpolate import PchipInterpolator
    f = PchipInterpolator(ph, gz); phi_eq = brentq(lambda p: float(f(p)), -0.5 if gz[0] > 0 else 0.0, 3.0) if gz[0] < 0 else 0.0
    # GZ medido desde phi_eq: curva neta (sin TCG): gz + TCG*cos? aqui G tiene TCG -> gz incluye el brazo de escora de TCG; rango: del equilibrio al 2.o cero
    tt = np.linspace(0, 70, 7001); gg = f(tt); neg = np.where((gg[:-1] > 0) & (gg[1:] <= 0) & (tt[:-1] > 5))[0]
    phi_cero = tt[neg[0]] if len(neg) else 70.0
    # area de phi_eq hasta min(inundacion progresiva A4, 27)
    lim = min(float(r["th_inund_progresiva_deg"]), 27.0); ta = np.linspace(phi_eq, lim, 2001)
    area = float(np.trapezoid(f(ta), rad(ta)))
    gzmax = float(gg.max())
    P(f"{cond+' '+caso:16s} {mu:6.3f} | {T0:6.4f} {T4:6.4f} | {th0:+7.3f} {th4:+7.3f} | {phi_eq:9.2f} {float(r['escora_eq_deg']):6.2f} | {gzmax:9.3f} {float(r['GZmax_res_m']):6.3f} | {phi_cero-phi_eq:8.1f} {float(r['rango_deg']):6.1f} | {area:7.4f} {float(r['area_m_rad']):6.4f}")
open(os.path.join(H, "salida", "v15_averia.txt"), "w", encoding="utf-8").write("\n".join(L))
