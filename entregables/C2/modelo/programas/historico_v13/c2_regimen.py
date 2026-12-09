"""C2.4.2 / C2.5 / C2.6 / C2.7 (A4-126...) Helice por candidato motor+reductor, potencia y margenes, regimen motor-helice.
Reproducir: python3 -I c2_regimen.py -> c2_salida/c2_regimen.txt, c2_regimen.csv, c2_regimen_*.png
Logica: (1) helice Z5 Ae/A0 0,95 (Keller K 0-0,2, c2_cavitacion) con D dado; P/D se despeja para que el PUNTO DE SERVICIO SEVERO (21 kn, C1 plena, +15 % mar + casco sucio 1,9 kN, caso M de w,t,etaR)
caiga a n_helice = n_nominal_motor / i (100 % rpm).  (2) con ESA helice fija se evalua prueba (calma, limpio, Ord. 4.11: V a 90 % MCR) y servicio en la banda N/M/H
de w, t, etaR (A4-121/122), con eta_M 0,951 (0,94-0,97) y perdida por inclinacion de eje psi 13,8 gr (eta0 x 0,966 [EST A4-30]).
Envolvente del motor: SOLO se conoce P_r @ n_r y (D16 MH) par max. 3 267 N.m @ 1 200 rpm (F53): resto [EST] (c2_modelo.Motor); curva de otros motores [NV].
R_tot: c2_R_V_diseno.csv (A4-119; incertidumbre absoluta +-20-30 % => se barre Rscale: resultados = 'referencia / orden de magnitud' fuera de +-10 %)."""
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import brentq
from c2_modelo import *
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)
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
def envP(mot, n_m): return float(mot.P(n_m))
CAND = [  # nombre, motor key, i, D
 ("D16MH 551@1900 i 2,467 (std) D0,90", "Volvo D16 MH 551 kW @1900 (rating 2)", 2.467, 0.90),
 ("D16MH 551@1900 i 2,467 (std) D0,93", "Volvo D16 MH 551 kW @1900 (rating 2)", 2.467, 0.93),
 ("D16MH 551@1900 i 2,250 (esp.) D0,90", "Volvo D16 MH 551 kW @1900 (rating 2)", 2.250, 0.90),
 ("D16MH 551@1900 i 2,029 (std) D0,90", "Volvo D16 MH 551 kW @1900 (rating 2)", 2.029, 0.90),
 ("C18 D 577@2100 i 2,467 (std) D0,90", "Cat C18 D 577 kW @2100", 2.467, 0.90),
 ("C18 D 577@2100 i 2,250 (esp.) D0,90", "Cat C18 D 577 kW @2100", 2.250, 0.90),
 ("D16 r1 478@1800 i 2,250 (esp.) D0,90", "Volvo D16 MH 478 kW @1800 (rating 1)", 2.250, 0.90),
 ("MAN D2676 478@2100 i 2,467 D0,90 [rating NV]", "MAN D2676 LE4xx 478 kW @2100 [rating NV]", 2.467, 0.90),
]
rows = []
P("=== Rango de validez serie B (F51/F45): Z 2-7, Ae/A0 0,30-1,05, P/D 0,5-1,4, Re(0,75R) >= 2e6 ===")
P("Helice: Z %d, Ae/A0 %.2f (Keller 0,74 [K0] - 0,94 [K0,2], c2_cavitacion), D 0,90-0,93 m. R2 de la serie: no informado [NV] (ensayos de modelo, no regresion de proyecto); eta0 'referencia' banda -8/+2 %% [EST]." % (ZZ, AE_ADOP))
P(f"\n=== Candidatos: helice disenada al servicio severo (21 kn, +15 % +sucio, caso M) a 100 % rpm; evaluacion en banda N/M/H. R_tot C1 plena 21 kn calma = {R_tot(21):.2f} kN ===")
for nom, mk, i, D in CAND:
    md = MOTORES[mk]; mot = Motor(mk, md["Pr"], md["nr"], peso=md["peso"]); nh = md["nr"] / i / 60
    try: hel = disena(D, nh)
    except ValueError:
        P(f"{nom}: sin P/D en [0,5-1,4] (fuera de rango)"); continue
    zl = zf_limites(md["nr"])
    P(f"\n--- {nom}: n_hel nominal {nh*60:.0f} rpm, P/D {hel.PD:.3f} (J srv {21*KN/(nh*D):.3f}), Re0,75 {B.Re075(nh,D,21*KN,AE_ADOP,ZZ)/1e6:.1f}e6, V_punta {np.pi*nh*D:.1f} m/s; caja ZF 2050 A: cont {zl['P_cont']:.0f} kW ({zl['Q_cont']:.0f} N.m), medio {zl['P_medio']:.0f} kW")
    P(f"{'caso':8s}{'condicion':34s}{'n_hel':>7s}{'n_mot':>7s}{'%rpm':>6s}{'P_B kW':>8s}{'%MCR':>6s}{'Q_mot':>7s}{'%env':>6s}{'etaO':>6s}{'T kN':>6s}")
    for caso in CASOS:
        cs = caso[0]
        for cn, fac, ex in (("prueba: C1 plena, calma, limpio", 1.0, 0.0), ("servicio: +15 % mar", 1.15, 0.0), ("servicio severo: +15 % +sucio 1,9 kN", 1.15, 1.9)):
            e = PB(hel, 21, caso, fac=fac, extra=ex); nm = e["n_rpm"] * i; pm = e["P_B"]; Q = pm * 1e3 / (2 * np.pi * nm / 60)
            envp = envP(mot, nm) if nm <= md["nr"] * 1.0001 else float("nan")
            P(f"{cs:8s}{cn:34s}{e['n_rpm']:7.0f}{nm:7.0f}{100*nm/md['nr']:6.1f}{pm:8.1f}{100*pm/md['Pr']:6.1f}{Q:7.0f}{100*pm/envp if envp==envp else float('nan'):6.1f}{e['eta0']:6.3f}{e['T']:6.1f}")
            rows.append(dict(cand=nom, caso=cs, cond=cn, n_hel=e["n_rpm"], n_mot=nm, pct_rpm=100*nm/md["nr"], P_B=pm, pct_MCR=100*pm/md["Pr"], Q_mot=Q, eta0=e["eta0"], T=e["T"], PD=hel.PD, D=D, i=i))
        # Ord. 4.11 y velocidad maxima libre: tope de rpm (n_hel <= nominal) y de potencia (<= MCR) ; calma, limpio, C1 plena
        fn = lambda V: PB(hel, V, caso)["n_rpm"] - nh * 60
        Vn = brentq(fn, 10, 25.99) if fn(25.99) > 0 else float("nan")          # V a 100 % rpm
        Pn = PB(hel, Vn, caso)["P_B"] if Vn == Vn else float("nan")
        if Pn > md["Pr"]: Vn = V_a_potencia(hel, md["Pr"], caso); Pn = md["Pr"]; lim = "potencia (100 % MCR)"
        else: lim = "rpm (100 %)"
        if Pn >= 0.9 * md["Pr"]: V90 = V_a_potencia(hel, 0.9 * md["Pr"], caso); n90 = PB(hel, V90, caso)["n_rpm"] * i / md["nr"]; t90 = f"{V90:.2f} kn a 90 % MCR (n {100*n90:.0f} %)"
        else: V90 = Vn; t90 = f"{Vn:.2f} kn (tope de RPM: 100 % rpm absorbe solo {100*Pn/md['Pr']:.0f} % MCR < 90 %: helice 'liviana' respecto del motor)"
        P(f"{cs:8s}Vmax libre (calma, limpio, C1 plena) = {Vn:.2f} kn, limite: {lim}, P_B {Pn:.0f} kW ; Ord 4.11 (V a 90 %MCR o tope rpm) = {t90}  {'CUMPLE >=21' if V90>=21 else 'NO CUMPLE'}")
        rows[-1].update(Vmax=Vn, V90=V90)
    # sensibilidad de R y eta0 (caso M)
    for Rs in (0.8, 1.0, 1.2, 1.3):
        e = PB(hel, 21, CASOS[1], fac=1.15, extra=1.9, Rs=Rs); P(f"   sens. R x{Rs:.1f} (servicio severo, caso M): n_mot {e['n_rpm']*i:.0f} rpm ({100*e['n_rpm']*i/md['nr']:.0f} %), P_B {e['P_B']:.0f} kW = {100*e['P_B']/md['Pr']:.0f} % MCR {'<-- SUPERA' if e['P_B']>md['Pr'] else ''}")
    e = PB(hel, 21, CASOS[1], fac=1.15, extra=1.9)
    for fe in (0.92, 1.0, 1.02):
        P(f"   sens. eta0 x{fe:.2f} (banda -8/+2 %), servicio severo: P_B {e['P_B']/fe:.0f} kW = {100*e['P_B']/fe/md['Pr']:.0f} % MCR")
P("\n=== MCR requerida por motor (D16 MH i 2,467 D 0,90), criterio: MCR >= max(P_B,prueba/0,90 ; P_B,servicio severo/(1-tol)) ; tolerancia/reserva de motor 5 % [EST, ISO 3046 usual; NV ficha] ===")
nom, mk, i, D = CAND[0]; md = MOTORES[mk]; hel = disena(D, md["nr"] / i / 60)
for caso in CASOS:
    for etaM in (0.94, 0.951, 0.97):
        pt = PB(hel, 21, caso, etaM=etaM)["P_B"]; ps = PB(hel, 21, caso, fac=1.15, extra=1.9, etaM=etaM)["P_B"]
        P(f"  {caso[:1]} eta_M {etaM}: P_B prueba {pt:.0f} kW -> /0,90 = {pt/0.9:.0f}; servicio severo {ps:.0f} -> /0,95 = {ps/0.95:.0f}; MCR req por motor {max(pt/0.9, ps/0.95):.0f} kW (total {2*max(pt/0.9, ps/0.95):.0f}) vs 551 instalados")
with open(os.path.join(OUT, "c2_regimen.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) + ["Vmax", "V90"], restval=""); w.writeheader(); w.writerows(rows)
open(os.path.join(OUT, "c2_regimen.txt"), "w").write("\n".join(L))
