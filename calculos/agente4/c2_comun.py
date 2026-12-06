"""Datos comunes C2 (A4-125...): constantes, R_tot(V) de c2_R_V_diseno.csv (A4-119), coeficientes propulsivos (A4-121/122), inmersion (A3-149)."""
import os, csv, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "c2_salida"); os.makedirs(OUT, exist_ok=True)
G = 9.80665; KN = 0.514444; RHO = 1025.0; NU = 1.1883e-6; PATM = 101325.0; PV = 2339.0   # Pa, agua 20 C (15 C: 1704 Pa; 30 C: 4246 Pa)
_R = {}
with open(os.path.join(OUT, "c2_R_V_diseno.csv")) as f:
    for r in csv.DictReader(f):
        _R.setdefault(r["cond"], []).append((float(r["V"]), float(r["R_tot"]), float(r["R_bare"])))
def R_tot(V_kn, cond="C1 plena"):
    a = np.array(sorted(_R[cond])); return float(np.interp(V_kn, a[:, 0], a[:, 1]))   # kN, calma, limpio, con 12 % apendices + aire
CONDS = list(_R)
# coeficientes propulsivos a 21 kn (A4-121): (w, t, eta_R) ; eta_R(NPL) implicita 0,92 ; P = eta_H eta_R
PROP = {"N (NPL, banda baja)":  dict(w=-0.017, t=0.020, etaR=0.92),
        "M (intermedio [EST])": dict(w=0.000, t=0.026, etaR=0.95),
        "H (Holtrop, alta)":    dict(w=0.019, t=0.032, etaR=0.998)}
ETA_M = 0.951       # A4-122 (banda 0,94-0,97)
ETA_M_BANDA = (0.94, 0.97)
# inmersion del eje (hub z 0,152): flotacion local en x 1,30 (A3-149): C1 0,981; C5 0,876; C7 0,853; dinamica 21 kn: cobertura de punta 0,21 m [EST A3-149]
HUB, TIPSUP = 0.152, 0.598
H_EJE = {"C1 estatica": 0.981 - HUB, "C7 estatica (peor)": 0.853 - HUB, "21 kn dinamica [EST A3]": (0.598 + 0.21) - HUB}
def rho_n(): return RHO

def keller(T, D, Z, h, K, pv=PV, rho=RHO):
    p0 = PATM + rho * G * h
    return K + (1.3 + 0.3 * Z) * T / ((p0 - pv) * D**2)
