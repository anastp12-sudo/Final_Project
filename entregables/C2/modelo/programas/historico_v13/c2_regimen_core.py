"""Funciones comunes de c2_regimen.py (diseno de P/D a n dado)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import brentq
from c2_modelo import *
AE_ADOP = 0.95; ZZ = 5
CASOS = list(PROP)           # N, M, H
def disena(D, n_hel, Z=ZZ, AE=AE_ADOP, fac=1.15, extra=1.9, caso="M (intermedio [EST])", cond="C1 plena"):
    w, t, eR = coef(21, caso); VA = 21 * KN * (1 - w); T = (R_tot(21, cond) * fac + extra) * 1e3 / 2 / (1 - t)
    pd_ = brentq(lambda p: float(B.KT(VA / (n_hel * D), p, AE, Z)) * RHO * n_hel**2 * D**4 - T, 0.5, 1.4)
    return Helice(Z, AE, pd_, D)
def PB(hel, V, caso, fac=1.0, extra=0.0, cond="C1 plena", etaM=ETA_M, Rs=1.0):
    return estado(hel, V, caso, fac_R=fac, extra_kN=extra, cond=cond, etaM=etaM, Rscale=Rs)
def V_a_potencia(hel, Ptarget, caso, **kw):
    f = lambda V: PB(hel, V, caso, **kw)["P_B"] - Ptarget
    return brentq(f, 8, 25.99) if f(25.99) > 0 else float("nan")
