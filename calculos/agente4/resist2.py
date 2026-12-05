"""C0.2.12 Segundo metodo de resistencia: Mercier-Savitsky (regresion de la serie Sklad, Brodarski) y Lahtiharju.
Fuente: Varda, Degiuli, Pedisic Buca (2012), SORTA2012, https://core.ac.uk/download/34008607.pdf (tablas 2 y 3 leidas por Agente 4 via
lectura del PDF; el texto de las ecuaciones esta degradado: exponentes/forma de los terminos tomados de los encabezados de tabla -> [S]).
Mercier-Savitsky: (R_T/Delta)_100000lb [lb/1000 lb] = sum Ai*Pi  con X=L/V^(1/3), Z=B^3/V, U=ie^2 (ie semiangulo de entrada de la flotacion, gr),
  W=AT/AX; tabulado para Fn_V = 1,0...2,0 (interpolacion lineal). Correccion de friccion a la nave real: ITTC-57 + CA (Eq. 2 del articulo, forma
  reconstruida: R/(Delta g) = [R/Delta]_100k - 0,5 V^2 S/(g V) (CF0 - CF - CA)).
Lahtiharju: se implementa la suma (Tabla 2) pero NO se adopta: la escala de la variable de salida no esta legible en la fuente (ver decisiones_agente4.md)
  y CX = 0,47 del casco queda fuera del rango (0,567-0,888).
Unidades: m, t, kn, kW.
"""
import numpy as np
from params import Diseno, RHO_SW, NU_SW, G, KN
from potencia import cf_ittc57

FN = [1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0]
# columnas: A1 A2(X) A4(U) A5(W) A6(XZ) A7(XU) A8(XW) A9(ZU) A10(ZW) A15(W^2) A18(XW^2) A19(ZX^2) A24(UW^2) A27(WU^2)
MS = np.array([
 [0.0647,-0.487,-0.01,-0.065,0,0.1063,0.9731,-0.003,0.0109,0,-1.41,0.2914,0.0297,-0.002],
 [0.1078,-0.888,-0.016,-0.134,0,0.1819,1.8308,-0.004,0.0147,0,-2.467,0.4731,0.0588,-0.004],
 [0.0948,-0.637,-0.015,-0.136,-0.16,0.168,1.5597,-0.003,0.0348,0,-2.156,1.0299,0.052,-0.003],
 [0.0348,0,-0.01,-0.051,-0.219,0.1043,0.4351,-0.002,0.0411,0,-0.927,1.0639,0.0221,-0.001],
 [0.0301,0,-0.007,-0.055,-0.194,0.0961,0.5182,-0.002,0.039,0,-0.953,0.9776,0.0241,-0.001],
 [0.0316,0,0,-0.105,-0.205,0.0601,0.5823,-0.004,0.0479,0.0832,-0.709,1.1974,0,0],
 [0.0319,0,0,-0.086,-0.194,0.0619,0.5205,-0.004,0.0444,0.0737,-0.721,1.1812,0,0],
 [0.0434,0,0,-0.133,-0.181,0.0549,0.782,-0.003,0.0419,0.1215,-0.959,1.0156,0,0],
 [0.0504,0,0,-0.156,-0.178,0.051,0.9286,-0.003,0.0411,0.1493,-1.122,0.9314,0,0],
 [0.0561,0,0,-0.187,-0.183,0.0474,1.1857,-0.002,0.0412,0.1809,-1.386,0.7841,0,0],
 [0.0597,0,0,-0.198,-0.202,0.0465,1.3003,-0.002,0.0434,0.1977,-1.551,0.7828,0,0]])

def ms_rt_delta_1000(L, nab, B, AT_AX, ie_deg, FnV):
    """(R_T/Delta) de la nave de 100 000 lb [lb/1000 lb = 1e-3 R/(W)]; FnV fuera de 1-2 se satura (extrapolacion marcada por el llamador)."""
    Fc = min(max(FnV, 1.0), 2.0)
    c = np.array([np.interp(Fc, FN, MS[:, j]) for j in range(MS.shape[1])])
    X = L / nab ** (1 / 3); Z = B ** 3 / nab; U = ie_deg ** 2; W = AT_AX
    P = np.array([1, X, U, W, X * Z, X * U, X * W, Z * U, Z * W, W * W, X * W * W, Z * X * X, U * W * W, W * U * U])
    return float(c @ P)

def mercier_savitsky(d: Diseno, Delta_t, V_kn, S_wet, L_mojada, AT_AX=0.5, ie_deg=10.0, CA=0.0004):
    """R_casco desnudo [kN] para la nave real. S_wet [m2], L_mojada [m] (longitud mojada media) para la correccion de friccion."""
    V = V_kn * KN; nab = Delta_t / RHO_SW
    FnV = V / np.sqrt(G * nab ** (1 / 3))
    r100 = ms_rt_delta_1000(d.Lw, nab, d.b, AT_AX, ie_deg, FnV) / 1000.0     # R/W de la nave de 100 000 lb
    lam_s = (45.359 / Delta_t) ** (1 / 3)            # factor lineal nave 100 000 lb / nave real (mismo Fn_V)
    Re = V * L_mojada / NU_SW; Re0 = Re * lam_s ** 1.5
    corr = 0.5 * V ** 2 * S_wet / (G * nab) * (cf_ittc57(Re0) - cf_ittc57(Re) - CA)
    r = r100 - corr
    W = Delta_t * 1000 * G
    return dict(FnV=FnV, R_W_100k=r100, corr=corr, R_casco_kN=r * W / 1e3, extrap=not (1.0 <= FnV <= 2.0))

def lahtiharju_suma(L, nab, B, T, AT_AX, CX, FnV):
    """Suma de la Tabla 2 (escala de salida NO verificada). Solo informativo."""
    A = [0.0859948,0.0040336,0.00005043,0.503754,0.0044195,0.0100667,0.0002296,0.0064852,0.0171609,0.0929154,0.00007032,0.0103444,0.0230531,0.0159698,
         0.00000325,0.0465103,0.0746891,0.0010341,0.0006942,0.0033695,0.000125,0.0531271,0.1174979,0.0000022,0.0047056]
    v3 = nab ** (1 / 3); Z = B ** 3 / nab; a = AT_AX; c2 = CX ** 2
    P = [1,(v3/T)**2,(L/T)**2,B/L*a,(B/T)**2*a,(B/T)**2*c2,(L/T)**2*c2, L/v3,Z,Z*c2,(L/T)**2*a, L/v3*a,L/v3*c2,Z*c2,
         (L/T)**2,a,c2, Z,Z*a,Z*c2,(v3/T)**2*c2,B/L*a,B/L*c2,(L/T)**2*a,a*c2]
    pw = [0]*7 + [1]*4 + [2]*3 + [3]*3 + [4]*8
    return sum(A[i] * P[i] * FnV ** pw[i] for i in range(25))
