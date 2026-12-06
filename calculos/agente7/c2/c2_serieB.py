"""Serie Wageningen B (Oosterveld-van Oossanen) a partir del CSV F51 (Carlton 2007 T6.6). Implementacion propia de A7; no importa A3/A4."""
import os, csv, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
def _load():
    kt, kq = [], []
    for r in csv.DictReader(open(os.path.join(H, "..", "..", "..", "fuentes", "F51_Wageningen_B_coeficientes_KT_KQ.csv"))):
        t = (float(r["C"]), float(r["s_J"]), float(r["t_PD"]), float(r["u_AeAo"]), float(r["v_Z"]))
        (kt if r["coef"] == "KT" else kq).append(t)
    return np.array(kt), np.array(kq)
KT_C, KQ_C = _load()
def _eval(C, J, PD, AE, Z):
    return float(np.sum(C[:, 0]*J**C[:, 1]*PD**C[:, 2]*AE**C[:, 3]*Z**C[:, 4]))
def kt(J, PD, AE, Z): return _eval(KT_C, J, PD, AE, Z)
def kq(J, PD, AE, Z): return _eval(KQ_C, J, PD, AE, Z)
def eta0(J, PD, AE, Z):
    k1, k2 = kt(J, PD, AE, Z), kq(J, PD, AE, Z)
    return J*k1/(2*np.pi*k2) if k2 > 0 and k1 > 0 else 0.0
def J0(PD, AE, Z):
    Js = np.linspace(0.05, 1.8, 3501); v = np.array([kt(j, PD, AE, Z) for j in Js]); i = np.argmax(v < 0)
    if i == 0: return float("nan")
    a, b = Js[i-1], Js[i]; fa, fb = v[i-1], v[i]; return a + (b-a)*fa/(fa-fb)
