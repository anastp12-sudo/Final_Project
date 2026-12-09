"""A3-192 (cierre v14, T6): modulo COMUN de C0/C1 con TUNEL parcial, ejes paralelos y motor real. Estado: propuesta ratificada por A3 sobre A4-174...180.
Parametros v14 (A4-175/178, ratificados en A3-192): d/D 4 %, alfa 12 gr, p 15 %, D_t 1,08 m, helice D 1,00 Z 5, hub (1,30; +-1,10; z = zfondo + (0,15-0,5) D_t), brida del ZF +0,03 m.
casco.py y casco_params.json NO se modifican (A3-187): el tunel es un VACIO LOCAL restado del casco (CascoTunel de c2_187_tunel_geom.py); las formas del casco (offsets) no cambian.
Ejes: x desde espejo (+proa), y + estribor, z desde linea base. SI. Sin regresiones (R2 n/a: geometria, hidrostatica, sumas de pesos)."""
import os, sys, math, numpy as np
from scipy.optimize import fsolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
from c2_187_tunel_geom import Tunel, CascoTunel

# ---- parametros v14 (A4-175/178; ratificados A3-192)
D_PROP, Z_PALAS, AEA0, PD, RPM = 1.00, 5, 0.90, 1.076, 770          # serie B [REF/orden de magnitud, A4-175]
DD, ALFA, P_TUN, X_FULL = 0.04, 12.0, 0.15, 1.85                     # d/D, alfa [gr], profundidad p/D_t, tramo pleno [m]
DT = D_PROP * (1 + 2 * DD)                                           # 1,08 m
Y_EJE, X_HUB, X_FL0, Z_FL0, LIFT_V14 = 1.10, 1.30, 6.5, 0.8688, 0.03   # ejes paralelos (A3-182 P1b); brida v13 z 0,8688; motor +0,03 m (A3-190, A4-175)
Z_FL = Z_FL0 + LIFT_V14                                              # 0,8988
LW, RHO = 19.5, 1.025
c0 = C.Casco()
def zfondo(x, y): return float(c0.zk(x) + (c0.zc(x) - c0.zk(x)) * min(abs(y), float(c0.hc(x))) / float(c0.hc(x)))
HUB = zfondo(X_HUB, Y_EJE) + (P_TUN - 0.5) * DT                      # 0,2299 m
EPS = math.degrees(math.atan2(Z_FL - HUB, X_FL0 - X_HUB))            # 7,33 gr
TUN = Tunel(D=D_PROP, dD=DD, hub_z=HUB, y=Y_EJE, x_full=X_FULL, alfa=ALFA)
CT = CascoTunel(TUN)

def casco_c0():
    """Casco de C0 v14: casco.py + vacio del tunel (CascoTunel). Misma interfaz que C.Casco (hidrostaticas aqui NO resta el vacio: usar hid())."""
    return CT

def hid(T, th_deg, casco=None, n=801):
    """Hidrostatica CON tunel (vacio restado de volumen, LCB, KB; IT del plano de flotacion sin cambio: el vacio esta bajo la flotacion). T en Lw/2, asiento th [gr, + por popa]."""
    cc = casco or CT
    h = cc.hidrostaticas(T, RHO, asiento_deg=th_deg, n=n); V0, LCB0, KB0 = h["V"], h["LCB"], h["KB"]
    vv = cc.volumen_vacio(T, 0.0, th_deg, dx=0.02); V = V0 - vv["V"]
    KB = (V0 * KB0 - vv["V"] * vv["z"]) / V
    return dict(V=V, Delta=V * RHO, LCB=(V0 * LCB0 - vv["V"] * vv["x"]) / V, KB=KB, IT=h["IT"], KMt=KB + h["IT"] / V, Awp=h["Awp"], LCF=h["LCF"], MTC=h["MTC"], Vv=vv["V"])

def equilibrio(W, LCG, x0=(0.95, 0.2), tunel=True):
    """T (Lw/2) y asiento [gr] para Delta W y LCB = LCG (agua de mar 1,025)."""
    def f(v):
        h = hid(v[0], v[1]) if tunel else c0.hidrostaticas(v[0], RHO, asiento_deg=v[1], n=801)
        return [h["V"] * RHO - W, 10 * (h["LCB"] - LCG)]
    s = fsolve(f, x0, xtol=1e-9); return float(s[0]), float(s[1])

def x_salida_eje(eps=None, hub=HUB, y=Y_EJE, xmin=3.0):
    """x donde el eje (recto, hub -> brida) sale por el fondo en V, a proa del fin del tunel (tras la rampa)."""
    e = math.radians(EPS if eps is None else eps)
    for x in np.arange(max(X_HUB + 0.05, xmin), X_FL0, 0.001):
        if hub + (x - X_HUB) * math.tan(e) >= zfondo(x, y): return float(x)
    return None

_MT = None
def huelgo_techo(D, hub, eps_deg, y=Y_EJE, xh=X_HUB):
    """Distancia minima (3D) del circulo del disco (punta de pala) a la malla del casco CON tunel (puntos del fondo dentro del vacio quitados + arco del techo). Lazy (carga c2_180_geom)."""
    global _MT
    from scipy.spatial import cKDTree
    import c2_180_geom as G
    if _MT is None:
        t = CT.tun; keep = []
        for p in G.M:
            x, yy, z = p
            if 0 <= yy and t.x0 <= x <= 4.0:
                zc_ = t.centro_z(x)
                if math.hypot(yy - t.y, z - zc_) < t.R - 1e-9 and abs(z - zfondo(x, yy)) < 1e-6: continue
            keep.append(p)
        arc = []
        for x in np.arange(t.x0, 4.0, 0.02):
            if len(CT.vacio_poly(x, +1)) < 3: continue
            zk_, m = CT.fondo_linea(x); zc_ = t.centro_z(x)
            for th in np.linspace(0, 2 * np.pi, int(2 * np.pi * t.R / 0.02), endpoint=False):
                yy = t.y + t.R * math.cos(th); z = zc_ + t.R * math.sin(th)
                if z >= zk_ + m * yy - 1e-9: arc.append((x, yy, z))
        _MT = cKDTree(np.vstack([np.array(keep), np.array(arc)]))
    return float(_MT.query(G.disco(D, hub, eps_deg, y, xh))[0].min())
