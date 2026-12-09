"""Modelo comun C2 (A4-125): helice adoptada (serie B, F51), casco-helice a V dado, motor (envolvente [EST]) y reductor ZF 2050 A (F50/F53)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, csv
from scipy.optimize import brentq
from c2_comun import *
import c2_serieB as B
# --- t(V) de NPL (A4-121, c2_propulsivos.csv): se usa como forma; el caso fija el nivel a 21 kn
_pr = list(csv.DictReader(open(os.path.join(OUT, "c2_propulsivos.csv"))))
_V = np.array([float(r["V"]) for r in _pr]); _tN = np.array([float(r["tN"]) for r in _pr])
def coef(V_kn, caso):
    p = PROP[caso]; t = float(np.interp(V_kn, _V, _tN)) + (p["t"] - float(np.interp(21, _V, _tN)))
    return p["w"], max(t, 0.0), p["etaR"]
class Helice:
    def __init__(s, Z=5, AE=0.95, PD=1.26, D=0.90): s.Z, s.AE, s.PD, s.D = Z, AE, PD, D
    def kt(s, J): return float(B.KT(J, s.PD, s.AE, s.Z))
    def kq(s, J): return float(B.KQ(J, s.PD, s.AE, s.Z))
    def J0(s): return brentq(lambda J: s.kt(J), 0.3, 2.0)         # empuje nulo (marcha libre del helice aislada)
    def n_para_T(s, T, VA):                                          # rps con KT rho n^2 D^4 = T a VA dado
        if VA <= 1e-9: return float(np.sqrt(T / (s.kt(0) * RHO * s.D**4)))
        f = lambda n: s.kt(VA / (n * s.D)) * RHO * n * n * s.D**4 - T
        nmin = VA / (s.J0() * s.D) * 1.0005                           # J < J0 (empuje positivo)
        return brentq(f, nmin, 40)
    def punto(s, n, VA):
        J = VA / (n * s.D) if n > 0 else 0; return dict(J=J, T=s.kt(J) * RHO * n * n * s.D**4, Q=s.kq(J) * RHO * n * n * s.D**5)
def estado(hel, V_kn, caso, fac_R=1.0, extra_kN=0.0, cond="C1 plena", etaM=ETA_M, psi_corr=0.966, Rscale=1.0):
    """punto de funcionamiento de UNA helice a V: T = R/(2(1-t)); devuelve n (rpm), P_B (kW), eta0, Q etc.  psi_corr multiplica eta0 (=> Q/psi_corr)."""
    w, t, eR = coef(V_kn, caso); V = V_kn * KN
    R = (R_tot(V_kn, cond) * fac_R * Rscale + extra_kN) * 1e3
    T = R / 2 / (1 - t); VA = V * (1 - w)
    n = hel.n_para_T(T, VA); pt = hel.punto(n, VA)
    Q0 = pt["Q"] / psi_corr                      # par de mar abierto equivalente con perdida por inclinacion [EST]
    PD = 2 * np.pi * n * Q0 / eR; PB = PD / etaM
    PE = R * V / 1e3
    return dict(V=V_kn, R=R / 1e3, T=T / 1e3, n_rpm=n * 60, J=pt["J"], eta0=pt["J"] * hel.kt(pt["J"]) / (2 * np.pi * hel.kq(pt["J"])) * psi_corr, P_E=PE, P_D=PD / 1e3, P_B=PB / 1e3,
                w=w, t=t, etaR=eR, Q0=Q0, VA=VA)
# --- motor: envolvente de par a plena carga [EST] (solo se conocen P_r @ n_r y, para el D16 MH, par max. 3 267 N.m @ 1 200 rpm: F53)
class Motor:
    def __init__(s, nombre, Pr, nr, ratio_Qmax=1.18, n_Qmax_frac=1200 / 1900, peso=None, i_zf=2.467, nmin=600):
        s.nombre, s.Pr, s.nr, s.peso, s.nmin = nombre, Pr, nr, peso, nmin
        s.Qr = Pr * 1e3 / (2 * np.pi * nr / 60); s.rq, s.xq = ratio_Qmax, n_Qmax_frac
    def Q(s, n):                      # N.m a plena carga, n en rpm de motor [EST: lineal entre Q_max @ 0,63 n_r y Q_r @ n_r; constante debajo]
        x = np.clip(np.asarray(n, float) / s.nr, 0, 1)
        q = np.where(x >= s.xq, 1 + (s.rq - 1) * (1 - x) / (1 - s.xq), s.rq)
        return s.Qr * q * (np.asarray(n) <= s.nr + 1e-9)
    def P(s, n): return s.Q(n) * 2 * np.pi * np.asarray(n, float) / 60 / 1e3
MOTORES = {   # nombre: (kW, rpm, peso kg 'seco' [F49])  -- rating a confirmar con el fabricante
    "Volvo D16 MH 551 kW @1900 (rating 2)": dict(Pr=551, nr=1900, peso=1750),
    "Volvo D16 MH 478 kW @1800 (rating 1)": dict(Pr=478, nr=1800, peso=1750),
    "Cat C18 D 577 kW @2100":               dict(Pr=577, nr=2100, peso=1950),
    "MAN D2676 LE4xx 478 kW @2100 [rating NV]": dict(Pr=478, nr=2100, peso=1215),
}
ZF2050A = dict(kWrpm_cont=0.3111, kWrpm_medio=0.3771, nmax_cont=2100, nmax=2600, peso=350, i_std=(1.763, 2.029, 2.467), i_esp=(1.267, 1.512, 2.250))
def zf_limites(n_in):
    return dict(P_cont=ZF2050A["kWrpm_cont"] * n_in, P_medio=ZF2050A["kWrpm_medio"] * n_in, Q_cont=ZF2050A["kWrpm_cont"] * 9549.3, Q_medio=ZF2050A["kWrpm_medio"] * 9549.3)
