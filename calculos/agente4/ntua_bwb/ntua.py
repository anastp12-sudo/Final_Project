"""A4-21  Metodo NTUA (Grigoropoulos & Loukakis, 'Resistance of Double-Chine Large High-Speed Craft', 1999) -- fuente: contexto/texto/NTUA_1.txt + PDF.

QUE ES EL METODO (el paper NO da ecuaciones de regresion; da una SERIE SISTEMATICA con CR graficado):
  R = R_F + R_R = 1/2 rho WS V^2 (C_F + C_R [+ C_A])           (paper, pag. 6, ejemplo del ferry)
  C_R = R_R / (1/2 rho WS V^2)  leido de las Figs. 4-8 en funcion de Fn = V/sqrt(g Lwl), L/B (LOA/B) y C_DL = nabla/(0,1 Lwl)^3
  C_F = ITTC-57 (el paper usa ITTC-58 + 'roughness allowance'; aqui ITTC-57 + C_A 0,0004, igual que Savitsky del proyecto)
  WS, Lwl estaticos (en reposo): el paper afirma que en preplaneo basta con los valores estaticos (pag. 6).
LECTURA DE LAS FIGURAS: los valores CR*1e3 de abajo son LECTURA VISUAL de los puntos/curvas del PDF (Figs. 4, 5, 6) a 130 dpi: incertidumbre ~ +-0,15e-3 (+-3-4 %).
RANGO DE VALIDEZ DEL PAPER: L/B 4,00-7,00 ; C_DL 1,00-4,23 (segun L/B, ver Tabla 1) ; Fn 0,50-0,90 (pre-planeo; la tabla llega a ~1,1) ; carga y asiento 'even keel' ;
  casco doble pantoque, espejo ancho, alabeo de fondo, SIN apendices, empuje de eje 6,5 gr.
NUESTRO CASCO (A4-20): LOA/B = 21/6 = 3,50 (< 4,00: FUERA) ; C_DL = 34,37/(0,1*19,5)^3 = 4,64 (> 4,23: FUERA, +10 %) ; Fn = 0,78 (DENTRO) ; casco de pantoque simple (A3) y alabeo distinto.
  => EXTRAPOLACION DECLARADA: (a) lineal en C_DL con los dos ultimos valores (3,62 y 4,23); (b) lineal en L/B con 4,00 y 4,75; se informan ambas por separado
  y la cota 'sin extrapolar' (C_DL 4,23, L/B 4,00). Se usa COMO CONTRASTE, no como metodo de diseno.
"""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); sys.path.insert(0, A4); sys.path.insert(0, os.path.join(A4, "..", "agente3"))
from params import RHO_SW, NU_SW, G, KN
from potencia import cf_ittc57

FN = np.array([0.60, 0.66, 0.71, 0.77, 0.82, 0.87, 0.93, 0.98])
# CR*1e3 leido de las figuras. {L/B: {CDL: [CR(FN)]}}
CR = {4.00: {3.00: [4.45, 3.85, 3.45, 3.15, 2.85, 2.65, 2.50, 2.40],
             3.62: [5.75, 5.10, 4.45, 3.90, 3.50, 3.25, 3.05, 2.95],
             4.23: [7.20, 6.35, 5.50, 4.80, 4.25, 3.80, 3.50, 3.30]},
      4.75: {3.00: [5.05, 4.50, 3.95, 3.50, 3.15, 2.85, 2.70, 2.65],
             3.62: [6.95, 6.05, 5.25, 4.60, 4.15, 3.70, 3.50, 3.30],
             4.23: [8.75, 7.60, 6.50, 5.60, 4.95, 4.50, 4.15, 3.85]},
      5.50: {3.00: [5.60, 4.80, 4.20, 3.70, 3.35, 3.05, 2.90, 2.70],
             3.62: [7.30, 6.30, 5.50, 4.85, 4.25, 3.90, 3.55, 3.25],
             4.23: [8.90, 7.60, 6.50, 5.80, 5.10, 4.55, 4.20, 3.90]}}
# Tabla 1 del paper (LWL, WS, D): para WS/Lwl^2 (control de superficie mojada estatica)
TAB1 = {(4.00, 3.00): (2.0977, 0.80396, 27.707), (4.00, 3.62): (2.1104, 0.85713, 33.993), (4.00, 4.23): (2.1231, 0.90345, 40.462),
        (4.75, 3.00): (2.1343, 0.77624, 29.143), (4.75, 3.62): (2.1488, 0.82664, 35.934), (4.75, 4.23): (2.1615, 0.87376, 42.730),
        (5.50, 3.00): (2.1450, 0.7280, 29.615), (5.50, 3.62): (2.1600, 0.7821, 36.513), (5.50, 4.23): (2.1750, 0.8343, 43.530)}

def cr_fn(LB, cdl, Fn):
    return float(np.interp(Fn, FN, CR[LB][cdl]))

def cr_cdl(LB, cdl, Fn):
    """Extrapolacion lineal en CDL con 3,62 y 4,23 (si cdl > 4,23); interpola si esta dentro."""
    c = sorted(CR[LB]); v = [cr_fn(LB, x, Fn) for x in c]
    if cdl <= c[-1]: return float(np.interp(cdl, c, v))
    return v[-1] + (v[-1] - v[-2]) / (c[-1] - c[-2]) * (cdl - c[-1])

def cr_serie(LB, cdl, Fn, extrap_LB=True, extrap_cdl=True):
    """CR*1e3 para (LB, cdl, Fn).  extrap_cdl=False: satura en CDL 4,23.  extrap_LB=False: satura en L/B 4,00."""
    cd = cdl if extrap_cdl else min(cdl, 4.23)
    a, b = cr_cdl(4.00, cd, Fn), cr_cdl(4.75, cd, Fn)
    if not extrap_LB: return a
    return a + (b - a) / (4.75 - 4.00) * (LB - 4.00)

def resistencia(Delta_t, V_kn, Lwl, LOA, B, WS, extrap_LB=True, extrap_cdl=True, apend=0.12, R_aire_kN=0.0, CA=0.0004):
    V = V_kn * KN; nab = Delta_t / RHO_SW
    Fn = V / np.sqrt(G * Lwl); cdl = nab / (0.1 * Lwl) ** 3
    cr = cr_serie(LOA / B, cdl, Fn, extrap_LB, extrap_cdl) * 1e-3
    Re = V * Lwl / NU_SW; cf = cf_ittc57(Re)
    q = 0.5 * RHO_SW * 1000 * V ** 2 * WS
    R_casco = q * (cr + cf + CA) / 1e3
    R_tot = R_casco * (1 + apend) + R_aire_kN
    return dict(Fn=Fn, CDL=cdl, LB=LOA / B, CR=cr, CF=cf, Re=Re, R_casco_kN=R_casco, R_tot_kN=R_tot, PE_kW=R_tot * V,
                R_over_W=R_tot / (Delta_t * G), Rf_kN=q * (cf + CA) / 1e3, Rr_kN=q * cr / 1e3)

if __name__ == "__main__":
    for k, (L, ws, D) in TAB1.items(): print(k, f"WS/Lwl^2 = {ws/L**2:.4f}")
    r = resistencia(35.234, 21.0, 19.5, 21.0, 6.0, 84.68)
    for k, v in r.items(): print(k, v)
