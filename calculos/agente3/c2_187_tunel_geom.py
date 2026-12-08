"""A3-187 modulo: geometria 3D del TUNEL de helice parcial (p 15 % D_t) integrado al casco en V, y casco con tunel (CascoTunel).
Metodo: el tunel es un cilindro circular concentrico con la helice (R_t = D_t/2), eje horizontal (paralelo a la flotacion, Blount F17 2.2), en y = +-1,10.
Vacio del tunel en la seccion x = circulo  INTERSECCION  semiplano interior del casco (por encima del fondo en V).  Tramo pleno x <= X_FULL; luego RAMPA de entrada
con el techo descendiendo hacia proa a ALFA grados hasta que el circulo sale del casco (vacio = 0). Mismo casco.py (no se modifica); el vacio se resta de area/momentos.
Ejes: x desde espejo (+proa), y + estribor, z desde linea base. SI. Sin regresiones (R2 n/a)."""
import os, sys, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
from casco import _clip, _area_centroid, _simpson

class Tunel:
    def __init__(s, D=1.00, dD=0.03, hub_z=0.237, y=1.10, x_full=1.85, alfa=12.0, x0=0.02, n_arc=181):
        s.D = D; s.dD = dD; s.Dt = D * (1 + 2 * dD); s.R = s.Dt / 2; s.zh = hub_z; s.y = y
        s.crown = hub_z + s.R; s.x_full = x_full; s.alfa = alfa; s.x0 = x0; s.n_arc = n_arc
        s.th = np.linspace(0, 2 * np.pi, n_arc, endpoint=False)
    def crown_z(s, x):
        return s.crown if x <= s.x_full else s.crown - math.tan(math.radians(s.alfa)) * (x - s.x_full)
    def centro_z(s, x): return s.crown_z(x) - s.R

class CascoTunel(C.Casco):
    """Casco con dos tuneles (+-y). area_sumergida resta el vacio recortado por la superficie libre y la mascara del espejo."""
    def __init__(s, tun, params=None):
        super().__init__(params); s.tun = tun
        s._cache = {}
    def fondo_linea(s, x):
        zk, hc, zc = float(s.zk(x)), float(s.hc(x)), float(s.zc(x)); return zk, (zc - zk) / hc   # z = zk + m |y|
    def vacio_poly(s, x, lado=+1):
        """Poligono (y,z) del vacio del tunel en la seccion x (lado +1 estribor): circulo recortado por el fondo en V (z >= zk + m|y|). Vacio si el techo no entra."""
        t = s.tun
        if x < t.x0 or x > 4.0: return np.empty((0, 2))
        zc_ = t.centro_z(x); zk, m = s.fondo_linea(x)
        P = np.c_[t.y + t.R * np.cos(t.th), zc_ + t.R * np.sin(t.th)]       # y en lado +
        # semiplano interior: z >= zk + m*y   ->  m*y - z <= -zk
        Q = _clip(P, m, -1.0, -zk)
        if len(Q) < 3: return np.empty((0, 2))
        return Q if lado > 0 else Q * np.array([-1.0, 1.0])
    def vacio_area(s, x, Tx, escora_deg=0.0):
        """Area, y-centroide, z-centroide del vacio (ambos tuneles) bajo la superficie libre (con escora) en la seccion x."""
        phi = math.radians(escora_deg); tot = 0.0; my = 0.0; mz = 0.0
        for lado in (+1, -1):
            Q = s.vacio_poly(x, lado)
            if len(Q) < 3: continue
            Q = _clip(Q, -math.sin(phi), math.cos(phi), Tx * math.cos(phi))
            if len(Q) < 3: continue
            A, yc, zc = _area_centroid(Q); tot += A; my += A * yc; mz += A * zc
        return (tot, my / tot, mz / tot) if tot > 0 else (0.0, 0.0, 0.0)
    def area_sumergida(s, x, calado, escora_deg=0.0, asiento_deg=0.0):
        r = super().area_sumergida(x, calado, escora_deg, asiento_deg)
        Tx = calado + (s.p.Lw / 2 - x) * math.tan(math.radians(asiento_deg))
        # mascara del espejo: el vacio solo existe para x >= plano del espejo a esa altura (se ignora: <2 cm)
        a, yc, zc = s.vacio_area(x, Tx, escora_deg)
        if a <= 0: return r
        A0 = r["area"]; A1 = A0 - a
        r = dict(r); r["yc"] = (A0 * r["yc"] - a * yc) / A1; r["zc"] = (A0 * r["zc"] - a * zc) / A1; r["area"] = A1
        return r
    def volumen_vacio(s, calado, escora_deg=0.0, asiento_deg=0.0, dx=0.01):
        """Volumen del vacio (ambos tuneles) bajo flotacion y su centroide (x,y,z): integral fina en x (0..x_end)."""
        t = s.tun; xs = np.arange(t.x0, 3.2, dx); A = np.zeros_like(xs); Ay = np.zeros_like(xs); Az = np.zeros_like(xs)
        for i, x in enumerate(xs):
            Tx = calado + (s.p.Lw / 2 - x) * math.tan(math.radians(asiento_deg)); a, yc, zc = s.vacio_area(x, Tx, escora_deg); A[i] = a; Ay[i] = a * yc; Az[i] = a * zc
        V = np.trapezoid(A, xs)
        if V <= 0: return dict(V=0.0, x=0.0, y=0.0, z=0.0)
        return dict(V=V, x=np.trapezoid(A * xs, xs) / V, y=np.trapezoid(Ay, xs) / V, z=np.trapezoid(Az, xs) / V)
    def x_fin(s, dx=0.005):
        for x in np.arange(s.tun.x_full, 4.0, dx):
            if len(s.vacio_poly(x)) < 3: return float(x)
        return None
