"""Modulo comun A3-179+: geometria de ejes PARALELOS a crujia en planta (solo inclinacion vertical eps).
Reutiliza el metodo validado de c2_149 (huelgo punta-casco 3D = distancia minima del circulo del disco a la malla del casco).
Ejes: x desde espejo (+proa), y + estribor, z desde linea base. SI. Sin regresiones (R2 n/a)."""
import os, sys, json, math, numpy as np
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
c = C.Casco(); zk = lambda x: float(c.zk(x)); zc = lambda x: float(c.zc(x)); hc = lambda x: float(c.hc(x))
LW = 19.5; TAU = 3.89
XH = 1.30; XF = 6.5; ZF0 = 0.8688; YH0, YF0 = 1.75, 1.10   # C0 v13: hub (1,30; 1,75), brida (6,5; 1,10; 0,869)
LIM_TNAV = 1.40; EPS_MAX = 10.0
def malla(x0=-0.15, x1=9.5, dx=0.02, dy=0.02):
    P = []
    for x in np.arange(x0, x1 + 1e-9, dx):
        k, ch, hh = zk(x), zc(x), hc(x)
        for y in np.arange(0, hh + 1e-9, dy): P.append((x, y, k + (ch - k) * y / hh))
        sec = c.seccion(x); (h1, z1) = sec[1]; (h2, z2) = sec[2]
        for z in np.arange(z1, z2, dy): P.append((x, h1 + (h2 - h1) * (z - z1) / (z2 - z1), z))
    return np.array(P)
M = malla(); TREE = cKDTree(M)
def zfondo(x, y): return zk(x) + (zc(x) - zk(x)) * min(abs(y), hc(x)) / hc(x)
def eje_u(eps_deg): e = math.radians(eps_deg); return np.array([math.cos(e), 0.0, math.sin(e)])   # paralelo a crujia: u_y = 0
def eps_de(zhub, zf, xh=XH, xf=XF): return math.degrees(math.atan2(zf - zhub, xf - xh))
def psi(eps, plan=0.0): return math.degrees(math.acos(math.cos(math.radians(eps + TAU)) * math.cos(math.radians(plan))))
def disco(D, zhub, eps, y, xh=XH, n=240):
    u = eje_u(eps); e1 = np.cross(u, [0, 1, 0]); e1 /= np.linalg.norm(e1); e1 = e1 if e1[2] > 0 else -e1; e2 = np.cross(u, e1)
    ph = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.array([[xh, y, zhub] + (D / 2) * (math.cos(p) * e1 + math.sin(p) * e2) for p in ph])
def huelgo(D, zhub, eps, y, xh=XH):
    d, _ = TREE.query(disco(D, zhub, eps, y, xh)); return float(d.min())
def top_z(D, zhub, eps, y): return float(disco(D, zhub, eps, y)[:, 2].max())
cond = json.load(open(os.path.join(HERE, "..", "agente4", "c1_motor", "salida", "condiciones_motor.json")))
def zwl(cd, x=XH): return cd["Tm"] + (LW / 2 - x) * math.tan(math.radians(cd["thm"]))
ZW = {k: zwl(cond[k]) for k in ("L0", "C1", "C5", "C7")}
def hub_para(D, k, y, eps=None, zf=None):
    """hub z mas alto tal que huelgo>=k D. eps fijo (flange libre) o zf fijo (eps variable)."""
    lo, hi = -0.8, 1.2
    for _ in range(50):
        m = 0.5 * (lo + hi); e = eps if eps is not None else eps_de(m, zf)
        if huelgo(D, m, e, y) >= k * D: lo = m
        else: hi = m
    return lo
