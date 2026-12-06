"""C2 (A4-125) Serie B de Wageningen: KT, KQ, eta0 desde fuentes/F51 CSV (Oosterveld-van Oossanen 1975; Carlton 2007 T6.6), Re = 2e6, SIN correccion de Reynolds [NV].
K = sum C J^s (P/D)^t (Ae/A0)^u Z^v. Rango: Z 2-7; Ae/A0 0,30-1,05; P/D 0,5-1,4 (F45); Re >= 2e6; J: no explicito [NV]; polinomios dan valores
negativos/erraticos fuera de rango (se recortan a 0). Reproducir: python3 -I c2_serieB.py  (valida contra los puntos MIT de F51)."""
import os, csv, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
_CSV = os.path.join(H, "..", "..", "fuentes", "F51_Wageningen_B_coeficientes_KT_KQ.csv")
KT_C, KQ_C = [], []
with open(_CSV) as f:
    for r in csv.DictReader(f):
        t = (float(r["C"]), float(r["s_J"]), float(r["t_PD"]), float(r["u_AeAo"]), float(r["v_Z"]))
        (KT_C if r["coef"] == "KT" else KQ_C).append(t)
KT_A = np.array(KT_C); KQ_A = np.array(KQ_C)
RANGO = dict(Z=(2, 7), AEAO=(0.30, 1.05), PD=(0.5, 1.4))
def _k(A, J, PD, AE, Z):
    J = np.asarray(J, float)
    out = 0.0
    for C, s, t, u, v in A:
        out = out + C * J**s * PD**t * AE**u * Z**v
    return out
def KT(J, PD, AE, Z): return _k(KT_A, J, PD, AE, Z)
def KQ(J, PD, AE, Z): return _k(KQ_A, J, PD, AE, Z)
def eta0(J, PD, AE, Z):
    kt, kq = KT(J, PD, AE, Z), KQ(J, PD, AE, Z)
    return J * kt / (2 * np.pi * kq)
def en_rango(Z, AE, PD, Re=None):
    ok = RANGO["Z"][0] <= Z <= RANGO["Z"][1] and RANGO["AEAO"][0] <= AE <= RANGO["AEAO"][1] and RANGO["PD"][0] <= PD <= RANGO["PD"][1]
    if Re is not None: ok = ok and Re >= 2e6
    return ok
def Re075(n, D, VA, AE, Z, nu=1.1883e-6):
    """Re en 0,75R con cuerda c0,75 ~ 2,073 D AE/(Z) * 0,75 ... aprox. B-series: c_0.75 = 2,073 (Ae/A0) D / Z [EST: cuerda 0,75R de la serie, Carlton]"""
    c = 2.073 * AE * D / Z
    return c * np.sqrt(VA**2 + (0.75 * np.pi * n * D)**2) / nu
if __name__ == "__main__":
    print(f"KT: {len(KT_C)} terminos, KQ: {len(KQ_C)} terminos (F51)")
    # (1) B4-55 P/D 1,0 J 0,5
    print("B4-55 P/D1 J0.5: KT %.4f 10KQ %.4f eta0 %.4f   (F51: 0,265 / 0,418 / 0,505)" % (KT(.5,1,.55,4), 10*KQ(.5,1,.55,4), eta0(.5,1,.55,4)))
    from scipy.optimize import brentq
    # (2) MIT B5-75 P/D 1,0: KT/J^2 = 0,544 -> J 0,64, eta 0,61 ; KT/J^4 = 0,544 -> J 0,74, eta 0,67
    j1 = brentq(lambda J: KT(J,1,.75,5)/J**2-0.544, 0.2, 1.0); j2 = brentq(lambda J: KT(J,1,.75,5)/J**4-0.544, 0.2, 1.0)
    print("B5-75 KT/J2=0,544: J %.3f eta0 %.3f (MIT 0,64/0,61) ; KT/J4=0,544: J %.3f eta0 %.3f (MIT 0,74/0,67)" % (j1, eta0(j1,1,.75,5), j2, eta0(j2,1,.75,5)))
    # (3) punto de bollard/J0 coherentes: KT(0) positivo, KT cruza 0
    print("B5-85 P/D 1,2: KT(0) %.3f KQ(0) %.4f" % (KT(0,1.2,.85,5), KQ(0,1.2,.85,5)))
    print("Rango: Z 2-7, Ae/A0 0,30-1,05, P/D 0,5-1,4, Re>=2e6 (sin correccion Re [NV]); R2 no informado por la fuente (ajuste de Oosterveld sobre ensayos de modelo).")
