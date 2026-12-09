#!/usr/bin/env python3
"""Performance de la helice v14 (D 1,00; Z 5; Ae/A0 0,90; P/D de A4-175; 770 rpm; D16 MH + ZF 2050 A) de 0 a 26 kn.
NO es un calculo nuevo de diseño: reutiliza en SOLO LECTURA el modelo de A4 (`calculos/agente4/c2_modelo.py`, `c2_comun.py`, `c2_serieB.py`) con los
mismos insumos de A4-175 (RS = R_v14/R_v13 = 1,0468; costo de tunel +1,32 %; psi 11,32 gr con 0,25 %/gr; coeficientes canonicos w -0,017, t 0,020, P 0,85),
y el mismo metodo de `c2_performance.py` (marcha libre contra la envolvente [EST] del D16 MH). Control: reproduce los valores de A4-175 a 21 kn.
Salida: entregables/C2/modelo/datos/c2_v14_performance.csv, c2_v14_resumen.txt"""
import os, sys, csv, math
HERE = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
A4 = os.path.join(RAIZ, 'calculos', 'agente4'); sys.path.insert(0, A4)
import numpy as np
from scipy.optimize import brentq
import c2_comun as K
K.PROP["C (P 0,85 NPL)"] = dict(w=-0.017, t=0.020, etaR=0.882)
from c2_modelo import *
import c2_serieB as B
CAN = "C (P 0,85 NPL)"; OUTD = os.path.join(RAIZ, 'entregables', 'C2', 'modelo', 'datos'); os.makedirs(OUTD, exist_ok=True)
D = 1.00; Z = 5; AE = 0.90; i_zf = 2.467; NR = 1900; MCR = 551.0
RS = 40.33 / 38.53; DR = 1.32; PSI = 11.32; pc = 1 - 0.0025 * PSI; Rs_tot = RS * (1 + DR / 100)
w_, t_, eR_ = coef(21, CAN); VA = 21 * K.KN * (1 - w_)
T_SEV = (K.R_tot(21) * 1.15 * RS + 1.9 * RS) * 1e3 / 2 / (1 - t_)
nh = NR / i_zf / 60
pd = brentq(lambda p: float(B.KT(VA / (nh * D), p, AE, Z)) * K.RHO * nh**2 * D**4 - T_SEV, 0.5, 2.2)
hel = Helice(Z, AE, pd, D); mot = Motor("D16", MCR, NR)
L = []
def P(s=""): print(s); L.append(s)
P(f"Helice v14: Z {Z}, Ae/A0 {AE}, D {D}, P/D {pd:.3f}, n_nom {nh*60:.0f} rpm, J0 {hel.J0():.3f}, T_sev (A4-175, sin penalidad de tunel) {T_SEV/1e3:.2f} kN/helice, psi {PSI} => f_psi {pc:.4f}")
e21 = estado(hel, 21, CAN, psi_corr=pc, Rscale=Rs_tot)
P(f"Control a 21 kn (prueba, calma): n_helice {e21['n_rpm']:.0f} rpm ({100*e21['n_rpm']*i_zf/NR:.1f} % de 1 900 en el motor), P_B {e21['P_B']:.1f} kW = {100*e21['P_B']/MCR:.1f} % de {MCR:.0f} kW [A4-175: 74,0 %; 747 rpm]")
def Qreq(n, V):
    w, t, eR = coef(V, CAN) if V > 0 else (0, 0, 1.0); VAx = V * K.KN * (1 - w); J = VAx / (n * D)
    return hel.kq(J) * K.RHO * n * n * D**5 / pc / (eR * ETA_M * i_zf), (w, t, eR, VAx, J)
def n_libre(V):
    f = lambda n: Qreq(n, V)[0] - float(mot.Q(n * i_zf * 60))
    if f(nh) <= 0: return nh, "100 % rpm"
    nmin = max(0.5, (V * K.KN * (1 - coef(V, CAN)[0] if V > 0 else 0) / (hel.J0() * D)) * 1.001)
    try: return brentq(f, nmin, nh), "par"
    except ValueError: return nmin, "J>J0"
rows = []
for V in np.concatenate([[0, 0.5], np.arange(1, 26.01, 1.0)]):
    n, lim = n_libre(V); Q, (w, t, eR, VAx, J) = Qreq(n, V); T = hel.kt(J) * K.RHO * n * n * D**4
    tt = t if V > 0 else 0.08; Tn = 2 * T * (1 - tt) / 1e3; nm = n * i_zf * 60; PB = Q * 2 * np.pi * nm / 60 / 1e3
    Rc = K.R_tot(V) * Rs_tot if V > 0 else 0.0
    rows.append(dict(V=V, n_hel=n * 60, n_mot=nm, J=J, KT=hel.kt(J), KQ=hel.kq(J), T_hel_kN=T / 1e3, T_neto_kN=Tn, Q_mot=Q, P_B=PB, pct_MCR=100 * PB / MCR, limite=lim,
                     R_calma=Rc, R_serv=1.15 * Rc, R_sev=(1.15 * K.R_tot(V) + (1.9 if V >= 10 else 0.0)) * Rs_tot if V > 0 else 0.0))
with open(os.path.join(OUTD, 'c2_v14_performance.csv'), 'w', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
def vcruce(k):
    Vs = np.linspace(14, 26, 2401); a = [r['V'] for r in rows]
    vals = [np.interp(v, a, [r['T_neto_kN'] - r[k] for r in rows]) for v in Vs]
    for j in range(len(Vs) - 1):
        if vals[j] > 0 >= vals[j + 1]: return float(Vs[j])
    return float('nan')
Vc, Vs_, Vv = vcruce('R_calma'), vcruce('R_serv'), vcruce('R_sev')
P(f"Vmax libre (Tn = R, envolvente [EST]): calma {Vc:.2f} kn; +15 % {Vs_:.2f} kn; +15 % y sucio {Vv:.2f} kn  [A4-175: 21,91 kn]")
# regimen a 21 kn (prueba / servicio / severo)
reg = []
for nm_, fac, ex in (("prueba", 1.0, 0.0), ("servicio", 1.15, 0.0), ("severo", 1.15, 1.9)):
    e = estado(hel, 21, CAN, fac_R=fac, extra_kN=ex, psi_corr=pc, Rscale=Rs_tot); nmot = e['n_rpm'] * i_zf
    reg.append(dict(cond=nm_, R=e['R'], T=e['T'], n_hel=e['n_rpm'], n_mot=nmot, pct_rpm=100 * nmot / NR, P_B=e['P_B'], pct_MCR=100 * e['P_B'] / MCR, Q=e['P_B'] * 1e3 / (2 * np.pi * nmot / 60), eta0=e['eta0']))
    P(f"Regimen {nm_}: R {e['R']:.1f} kN; T/helice {e['T']:.1f} kN; n_hel {e['n_rpm']:.0f} rpm; n_motor {nmot:.0f} ({100*nmot/NR:.1f} %); P_B {e['P_B']:.0f} kW = {100*e['P_B']/MCR:.0f} % MCR; Q {reg[-1]['Q']:.0f} N.m; eta0 (con psi) {e['eta0']:.3f}")
with open(os.path.join(OUTD, 'c2_v14_regimen.csv'), 'w', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(reg[0].keys())); wr.writeheader(); wr.writerows(reg)
b = rows[0]; P(f"Bollard (V=0): n_hel {b['n_hel']:.0f} rpm ({b['limite']}); T por helice {b['T_hel_kN']:.1f} kN; Q_mot {b['Q_mot']:.0f} N.m; P_B {b['P_B']:.0f} kW; K_T0 {hel.kt(0):.3f}; 10 K_Q0 {10*hel.kq(0):.3f}")
open(os.path.join(OUTD, 'c2_v14_resumen.txt'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
