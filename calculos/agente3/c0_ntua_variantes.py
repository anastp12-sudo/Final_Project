"""Sensibilidad de la forma a variantes sugeridas por el contraste NTUA (NO modifica casco_params.json). Agente 3.
Hidrostaticas a T de diseno (0,98 m, rho 1,025) y T que devuelve el Delta actual."""
import os, sys, numpy as np
from dataclasses import replace
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import casco as C
p0 = C.cargar_params()
V = {
 'base': p0,
 'proa_beta52': replace(p0, beta_pts=((0.0,16.0),(0.25,18.0),(0.50,20.0),(0.75,27.0),(0.95,52.0),(1.04,62.0))),
 'mid_beta23':  replace(p0, beta_pts=((0.0,16.0),(0.25,19.0),(0.50,23.0),(0.75,28.0),(0.95,38.0),(1.04,48.0))),
 'popa_beta12': replace(p0, beta_pts=((0.0,12.0),(0.25,16.0),(0.50,20.0),(0.75,27.0),(0.95,38.0),(1.04,48.0))),
}
D0 = None
print("variante      T[m]  Delta[t] LCB/Lw  CB    CM    CWP   Awp[m2] BMt[m]  KMt[m]  S[m2]  | T para Delta base   LCB/Lw")
for k, p in V.items():
    c = C.Casco(p); h = c.hidrostaticas(p0.T)
    if D0 is None: D0 = h['Delta']
    Tx = brentq(lambda t: c.hidrostaticas(t)['Delta'] - D0, 0.8, 1.2); hx = c.hidrostaticas(Tx)
    print(f"{k:13s} {p0.T:.3f} {h['Delta']:7.2f} {h['LCB_Lw']:.4f} {h['CB']:.3f} {h['CM']:.3f} {h['CWP']:.3f} {h['Awp']:6.1f} {h['BMt']:.3f} {h['KMt']:.3f} {h['S']:6.2f} | {Tx:.3f}  {hx['LCB_Lw']:.4f}  KMt {hx['KMt']:.3f}")
