"""C2.4.2 (A4-125) Helice optima serie B (F51) para 21 kn, bihelice, D <= 0,93 m.  Reproducir: python3 -I c2_helice_optima.py -> c2_salida/c2_helice_optima.txt/.csv
Metodo: para (Z, Ae/A0, D, n) dados se despeja P/D (<= 1,4, rango de la serie) tal que KT(J,P/D) rho n^2 D^4 = T (T = R/(2(1-t)); J = V(1-w)/(nD));
luego KQ -> Q0 = KQ rho n^2 D^5; potencia entregada a la helice detras del casco P_D = 2 pi n Q0/eta_R; al freno P_B = P_D/eta_M.
Ae/A0 = Keller (K 0,2, cota; c2_cavitacion.py) redondeado a 0,05.  eta0 de la serie B a Re = 2e6 SIN correccion de Reynolds [NV]; correccion de inclinacion de eje
psi 13,8 gr: -0,25 %/gr [EST A4-30, sin fuente] => -3,4 % en eta0 (se aplica en la 'banda baja').  La serie B es un conjunto de ensayos de modelo (no un ajuste de proyecto);
R^2 no informado [NV]: eta0 es 'valor de referencia' con banda -8 % / +2 %, no dato exacto.
"""
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import brentq
from c2_comun import *
import c2_serieB as B
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)
H_DIN = H_EJE["21 kn dinamica [EST A3]"]
def disenar(Z, AE, D, n, T, VA, etaR, etaM=ETA_M):
    """devuelve dict o None si P/D fuera de [0,5;1,4]"""
    f = lambda pd_: B.KT(VA / (n * D), pd_, AE, Z) * RHO * n * n * D**4 - T
    try:
        pd_ = brentq(f, 0.5, 1.4)
    except ValueError:
        return None
    J = VA / (n * D); kt = float(B.KT(J, pd_, AE, Z)); kq = float(B.KQ(J, pd_, AE, Z)); e0 = J * kt / (2 * np.pi * kq)
    Q0 = kq * RHO * n * n * D**5; PD = 2 * np.pi * n * Q0 / etaR
    Bp = (n * 60) * np.sqrt(PD / 745.7) / (VA / KN) ** 2.5     # N rpm, P hp, V kn  (Bp de Taylor; informativo)
    delta = (n * 60) * D / 0.3048 / (VA / KN)                   # delta = N D(ft)/VA(kn)
    return dict(Z=Z, AE=AE, D=D, n_rpm=n * 60, PD_ratio=pd_, J=J, KT=kt, KQ=kq, eta0=e0, Q0=Q0, P_D=PD / 1e3, P_B=PD / etaM / 1e3, Bp=Bp, delta=delta,
                Vtip=np.pi * n * D, Re075=float(B.Re075(n, D, VA, AE, Z)))
if __name__ == "__main__":
    pk = "M (intermedio [EST])"; p = PROP[pk]; V = 21 * KN; VA = V * (1 - p["w"])
    Tsrv = R_tot(21) * 1.15e3 / 2 / (1 - p["t"]); Tcal = R_tot(21) * 1e3 / 2 / (1 - p["t"])
    P(f"Punto de servicio: R_calma {R_tot(21):.2f} kN x 1,15 -> T/helice {Tsrv/1e3:.2f} kN; V {21} kn VA {VA/KN:.2f} kn (w {p['w']}, t {p['t']}, eta_R {p['etaR']}); eta_M {ETA_M}")
    P("\n=== (A) Optimo libre en n (para ver la tendencia) por Z, D: P/D <= 1,4. P_B por helice al freno, servicio ===")
    P(f"{'Z':>2s} {'Ae/A0':>5s} {'D':>5s} | {'n opt rpm':>9s} {'P/D':>5s} {'J':>5s} {'eta0':>6s} {'P_B kW':>7s}")
    rows = []
    for Z in (4, 5):
        AE = float(np.ceil(keller(Tsrv, 0.9, Z, H_DIN, 0.2) / 0.05) * 0.05)
        for D in (0.80, 0.85, 0.90, 0.93):
            best = None
            for nr in np.arange(500, 1100, 10):
                r = disenar(Z, AE, D, nr / 60, Tsrv, VA, p["etaR"])
                if r and (best is None or r["P_B"] < best["P_B"]): best = r
            P(f"{Z:2d} {AE:5.2f} {D:5.2f} | {best['n_rpm']:9.0f} {best['PD_ratio']:5.2f} {best['J']:5.3f} {best['eta0']:6.3f} {best['P_B']:7.1f}")
    P("\n=== (B) Con la reduccion disponible (ZF 2050 A, F50/F53): n_helice = n_motor_nominal / i ; servicio (+15 %) ===")
    P("Motores: D16 MH 551 kW @1900; Cat C18 D 577 kW @2100 (rating D); D16 rating 1 478 kW @1800; MAN D2676 478 kW @2100 [rating NV]")
    P(f"{'motor':14s} {'i':>6s} {'n_hel':>6s} {'Z':>2s} {'AE':>5s} {'D':>5s} | {'P/D':>5s} {'J':>5s} {'eta0':>6s} {'eta0 -3,4%':>10s} {'P_B kW':>7s} {'Bp':>5s} {'delta':>5s} {'Vtip':>5s}")
    motores = {"D16MH 551@1900": 1900, "C18D 577@2100": 2100, "D16 r1 478@1800": 1800, "MAN2676 478@2100": 2100}
    ZFi = (1.267, 1.512, 1.763, 2.029, 2.250, 2.467)
    out = []
    for mn, nm_ in motores.items():
        for i in (2.029, 2.250, 2.467):
            for Z in (4, 5):
                AE = float(np.ceil(keller(Tsrv, 0.9, Z, H_DIN, 0.2) / 0.05) * 0.05)
                for D in (0.90, 0.93):
                    r = disenar(Z, AE, D, nm_ / i / 60, Tsrv, VA, p["etaR"])
                    if r is None: continue
                    r.update(motor=mn, i=i, eta0_psi=r["eta0"] * 0.966); out.append(r)
                    P(f"{mn:14s} {i:6.3f} {r['n_rpm']:6.0f} {Z:2d} {AE:5.2f} {D:5.2f} | {r['PD_ratio']:5.2f} {r['J']:5.3f} {r['eta0']:6.3f} {r['eta0_psi']:10.3f} {r['P_B']:7.1f} {r['Bp']:5.1f} {r['delta']:5.1f} {r['Vtip']:5.1f}")
    with open(os.path.join(OUT, "c2_helice_optima.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    open(os.path.join(OUT, "c2_helice_optima.txt"), "w").write("\n".join(L))
