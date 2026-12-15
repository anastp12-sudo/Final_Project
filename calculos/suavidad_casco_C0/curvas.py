"""Muestreo de las curvas guia del IGES C0 v14 (solo lectura) y curvatura."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'agente3'))
import numpy as np
from c08_iges import leer, Superficie

IGES = '/mnt/project-files/v14/C0/casco_C0_v14.igs'

def superficies(path=IGES):
    G, ents, par = leer(path)
    return {e['nombre']: Superficie(par[de]) for de, e in ents.items() if e['tipo'] == 128}

def borde(S, v, n=4001):
    u = np.linspace(0, 1, n)
    return S.eval(u, np.full(n, float(v)))

def curv_plana(a, b):
    """Curvatura con signo de la curva plana (a(t), b(t)) y abscisa curvilinea."""
    da, db = np.gradient(a), np.gradient(b)
    dda, ddb = np.gradient(da), np.gradient(db)
    k = (da * ddb - db * dda) / np.maximum((da**2 + db**2) ** 1.5, 1e-30)
    s = np.r_[0, np.cumsum(np.hypot(np.diff(a), np.diff(b)))]
    return k, s

from scipy.interpolate import BSpline

def borde_bs(S, v):
    """Borde v=0/1 de una superficie reglada (grado 1 en v) como BSpline 3D exacta."""
    j = 0 if v == 0 else -1
    return BSpline(S.U, S.P[:, j, :], S.p)

def curv_bs(B, i, j, u):
    """Curvatura con signo de la proyeccion (coord i, coord j) y dk/ds, exactas."""
    d1, d2, d3 = B(u, 1), B(u, 2), B(u, 3)
    a1, b1, a2, b2, a3, b3 = d1[:, i], d1[:, j], d2[:, i], d2[:, j], d3[:, i], d3[:, j]
    N = a1 * b2 - b1 * a2; v2 = a1**2 + b1**2; v = np.sqrt(v2)
    k = N / v**3
    dN = a1 * b3 - b1 * a3; dv = (a1 * a2 + b1 * b2) / v
    dk_du = (dN * v**3 - N * 3 * v2 * dv) / v**6
    return k, dk_du / v

def rulings(Ssurf, n=6001):
    """Puntos de quilla, pantoque y trancanil por estacion (misma u en las tres curvas, secciones casi planas).
    Incluye el tramo de proa (PROA: roda->trancanil) con pantoque = roda."""
    u = np.linspace(0, 1, n)
    K = borde_bs(Ssurf['FONDO_E'], 1)(u); C = borde_bs(Ssurf['FONDO_E'], 0)(u); D = borde_bs(Ssurf['COSTA_E'], 0)(u)
    up = np.linspace(0, 1, n // 10)[1:]
    Kp = borde_bs(Ssurf['PROA_E'], 1)(up); Dp = borde_bs(Ssurf['PROA_E'], 0)(up)
    return np.r_[K, Kp], np.r_[C, Kp], np.r_[D, Dp]

def linea_agua(K, C, D, z):
    """Semimanga y(x) de la linea de agua z (NaN fuera del casco)."""
    x = np.full(len(K), np.nan); y = np.full(len(K), np.nan)
    a = (K[:, 2] <= z) & (z <= C[:, 2]) & (C[:, 2] > K[:, 2])
    t = (z - K[a, 2]) / (C[a, 2] - K[a, 2]); P = K[a] + t[:, None] * (C[a] - K[a]); x[a], y[a] = P[:, 0], P[:, 1]
    b = (C[:, 2] < z) & (z <= D[:, 2])
    t = (z - C[b, 2]) / (D[b, 2] - C[b, 2]); P = C[b] + t[:, None] * (D[b] - C[b]); x[b], y[b] = P[:, 0], P[:, 1]
    return x, y

def buttock(K, C, D, yb):
    """Altura z(x) del buttock y = yb (tramo de fondo y de costado, el mas bajo)."""
    x = np.full(len(K), np.nan); z = np.full(len(K), np.nan)
    a = (yb <= C[:, 1]) & (C[:, 1] > 0)
    t = yb / C[a, 1]; P = K[a] + t[:, None] * (C[a] - K[a]); x[a], z[a] = P[:, 0], P[:, 2]
    b = (~a) & (C[:, 1] < yb) & (yb <= D[:, 1])
    t = (yb - C[b, 1]) / (D[b, 1] - C[b, 1]); P = C[b] + t[:, None] * (D[b] - C[b]); x[b], z[b] = P[:, 0], P[:, 2]
    return x, z

def curv_xy(x, y):
    """Curvatura de y(x) muestreada (diferencias finitas sobre el parametro de muestreo)."""
    m = ~np.isnan(x); x, y = x[m], y[m]
    k, s = curv_plana(x, y)
    return x, y, k
