"""C0.3.3 - Ajuste de parametros de forma: nabla*rho = Delta (34,88 t) y LCB = 0,4165 Lw con T casco 0,98 m.
Ejecutar: python3 c03_ajuste.py  -> escribe casco_params.json"""
import numpy as np, dataclasses
from scipy.optimize import least_squares
import casco as C

import sys
DELTA, RHO = 34.884, C.RHO_SW
LCB_OBJ = float(sys.argv[1]) if len(sys.argv) > 1 else 0.4300     # C0.4.6: LCB desplazado a proa (antes 0,4165) para cerrar el trimado; ver A3-30
# parametros fijados por criterio de forma (A3-18): quilla elevada 0,30 m en el espejo (tramo 14 m), pantoque
# con cierre de proa p_c=1,6 (tangente continua), ancho de espejo 0,92 de la manga maxima de pantoque.  Libres: x_ks, m_k, s_f.
FIJOS = dict(x_r=14.0, hc_tr=0.92, p_c=1.6, s_a=0.20, s_f=0.30)
names = ["x_ks", "m_k", "rocker"]      # C0.4.6: se libera el rocker (0,30-0,36 m) y s_f queda fijo en 0,30
x0 = np.array([6.0, 4.5, 0.30])
lo = np.array([4.0, 1.5, 0.30]); hi = np.array([17.0, 6.0, 0.36])

def build(v):
    p = C.Params()
    for k, a in FIJOS.items(): setattr(p, k, a)
    for n, a in zip(names, v): setattr(p, n, float(a))
    return p

def res(v, w_reg=0.02):
    c = C.Casco(build(v)); h = c.hidrostaticas(c.p.T, RHO, n=801)
    r = [(h["Delta"] - DELTA) / DELTA / 0.002, (h["LCB_Lw"] - LCB_OBJ) / 0.002]
    r += list(w_reg * (v - x0) / (hi - lo))   # regularizacion suave
    return r

if __name__ == "__main__":
    best = None
    for trial in range(3):
        s = x0 + (np.random.default_rng(trial).uniform(-1, 1, len(x0)) * (hi - lo) * 0.2 if trial else 0)
        s = np.clip(s, lo, hi)
        r = least_squares(res, s, bounds=(lo, hi))
        print(trial, r.cost, dict(zip(names, np.round(r.x, 3))))
        if best is None or r.cost < best.cost: best = r
    p = build(best.x); C.guardar_params(p)
    h = C.Casco(p).hidrostaticas(p.T)
    print({k: round(h[k], 4) for k in ("Delta", "V", "LCB_Lw", "CB", "CP", "CM", "CWP", "bwl")})
