"""C2.7 / C2.8 (A4-127...) Regimen motor-helice y performance de la helice de 0 a Vmax libre, con la solucion adoptada (PROPUESTA):
Volvo D16 MH rating 2 551 kW @ 1 900 rpm + ZF 2050 A i = 2,467 (std) -> 770 rpm; helice B5-95, D 0,90 m, P/D (despejado en c2_regimen_core: servicio severo a 100 % rpm).
Reproducir: python3 -I c2_performance.py -> c2_salida/c2_performance.txt, c2_performance.csv, c2_openwater.csv, c2_*.png
Metodo estandar K_T/K_Q(J) (serie B, F51) [NV-catedra: el apunte de la catedra de R8 NO esta en el repo]. T = KT rho n^2 D^4 ; Q = KQ rho n^2 D^5 ; eta0 = J KT/(2 pi KQ).
Casco: R(V) A4-119 (<14 kn: 'referencia / orden de magnitud'); w, t(V), etaR caso M (A4-121/122); psi 13,8 gr: Q/0,966 [EST]. Motor: envolvente [EST] (c2_modelo.Motor).
Bollard: J = 0 (extrapolacion del polinomio B en el borde del dominio: orden de magnitud); t a V=0 [NV] (banda 0-0,16), eta_R(V=0) = 1 [NV]."""
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import brentq
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from c2_modelo import *
from c2_regimen_core import disena
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)
md = MOTORES["Volvo D16 MH 551 kW @1900 (rating 2)"]; mot = Motor("D16MH", md["Pr"], md["nr"]); i = 2.467; D = 0.90; nnom = md["nr"] / i / 60
hel = disena(D, nnom); caso = "M (intermedio [EST])"; PSI = 0.966
P(f"Helice: Z {hel.Z}, Ae/A0 {hel.AE}, D {D} m, P/D {hel.PD:.3f}; n_nom {nnom*60:.0f} rpm; J0 (T=0) {hel.J0():.3f}; KT(0) {hel.kt(0):.3f}, 10KQ(0) {10*hel.kq(0):.3f}")
# (a) aguas abiertas
with open(os.path.join(OUT, "c2_openwater.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["J", "KT", "10KQ", "eta0"])
    Js = np.linspace(0, hel.J0(), 41)
    for J in Js: w.writerow([f"{J:.4f}", f"{hel.kt(J):.5f}", f"{10*hel.kq(J):.5f}", f"{(J*hel.kt(J)/(2*np.pi*hel.kq(J)) if J>0 else 0):.5f}"])
Jopt = Js[np.argmax([J*hel.kt(J)/(2*np.pi*hel.kq(J)) if J > 0 else 0 for J in Js])]
P(f"eta0 max (aguas abiertas) {max(J*hel.kt(J)/(2*np.pi*hel.kq(J)) for J in Js[1:]):.3f} a J {Jopt:.3f}; punto de servicio J {21*KN/(nnom*D):.3f} (eta0 {21*KN/(nnom*D)*hel.kt(21*KN/(nnom*D))/(2*np.pi*hel.kq(21*KN/(nnom*D))):.3f} sin psi); validez J: la serie se ensayo hasta J0; ok.")
# (b) 0 -> Vmax, motor a plena admision: n = min(n_nom, limite de par de la envolvente)
def Qreq(n, V, t_unused=None):    # par en el volante [N.m] necesario a n [rps], V [kn]
    w_, t_, eR = coef(V, caso) if V > 0 else (0, 0, 1.0); VA = V * KN * (1 - w_); J = VA / (n * D)
    return hel.kq(J) * RHO * n * n * D**5 / PSI / (eR * ETA_M * i), (w_, t_, eR, VA, J)
def n_libre(V):
    f = lambda n: Qreq(n, V)[0] - float(mot.Q(n * i * 60))
    nlim = nnom
    if f(nlim) <= 0: return nlim, "rpm (100 %)"
    nmin = max(0.5, (V * KN * (1 - coef(V, caso)[0] if V > 0 else 0) / (hel.J0() * D)) * 1.001)
    try: return brentq(f, nmin, nlim), "par (envolvente)"
    except ValueError: return nmin, "J>J0"
rows = []
for V in np.concatenate([[0, 0.5], np.arange(1, 26.01, 1.0)]):
    n, lim = n_libre(V); Q, (w_, t_, eR, VA, J) = Qreq(n, V)
    T = hel.kt(J) * RHO * n * n * D**4; tt = t_ if V > 0 else 0.08
    Tn = 2 * T * (1 - tt) / 1e3
    nm = n * i * 60; PB = Q * 2 * np.pi * nm / 60 / 1e3
    rows.append(dict(V=V, n_hel=n * 60, n_mot=nm, pct_rpm=100 * nm / md["nr"], J=J, KT=hel.kt(J), KQ=hel.kq(J), T_hel_kN=T / 1e3, T_neto_2h_kN=Tn, Q_mot=Q, P_B=PB, pct_MCR=100 * PB / md["Pr"], limite=lim,
                     R_calma=R_tot(V) if V > 0 else 0, R_serv=1.15 * R_tot(V) if V > 0 else 0, R_sev=1.15 * R_tot(V) + (1.9 if V >= 10 else 0.0), eta0=(J * hel.kt(J) / (2 * np.pi * hel.kq(J)) * PSI if J > 0 else 0)))
with open(os.path.join(OUT, "c2_performance.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
P("\n=== Performance libre, motor a plena admision (100 % rpm o par maximo), UN casco C1 plena, 2 helices; Tn = 2 T (1 - t) [t(V=0) = 0,08 [NV]] ===")
P(f"{'V kn':>5s} {'n_hel':>6s} {'n_mot':>6s} {'J':>5s} {'KT':>6s} {'10KQ':>6s} {'T/hel kN':>8s} {'Tn kN':>7s} {'Q_mot':>6s} {'P_B kW':>7s} {'%MCR':>5s} {'R calma':>7s} {'R+15%':>6s} limite")
for r in rows:
    P(f"{r['V']:5.1f} {r['n_hel']:6.0f} {r['n_mot']:6.0f} {r['J']:5.2f} {r['KT']:6.3f} {10*r['KQ']:6.3f} {r['T_hel_kN']:8.1f} {r['T_neto_2h_kN']:7.1f} {r['Q_mot']:6.0f} {r['P_B']:7.0f} {r['pct_MCR']:5.0f} {r['R_calma']:7.1f} {r['R_serv']:6.1f} {r['limite']}")
def vcruce(clave):
    f = lambda V: np.interp(V, [r["V"] for r in rows], [r["T_neto_2h_kN"] - r[clave] for r in rows])
    Vs = np.linspace(14, 26, 1201); vals = [f(v) for v in Vs]
    for k in range(len(Vs) - 1):
        if vals[k] > 0 >= vals[k+1]: return float(Vs[k])
    return float("nan")
P(f"\nVmax libre (Tn = R): calma/limpio {vcruce('R_calma'):.2f} kn ; +15 % mar {vcruce('R_serv'):.2f} kn ; +15 % +sucio {vcruce('R_sev'):.2f} kn   (interpolacion lineal en pasos de 1 kn: +-0,05 kn)")
b = rows[0]; P(f"BOLLARD (V=0): n_hel {b['n_hel']:.0f} rpm ({b['limite']}), n_mot {b['n_mot']:.0f}, Q_mot {b['Q_mot']:.0f} N.m, P_B {b['P_B']:.0f} kW, T por helice {b['T_hel_kN']:.1f} kN; empuje neto (2 hel) con t0 0-0,16 [NV]: {2*b['T_hel_kN']*(1-0.16):.0f}-{2*b['T_hel_kN']:.0f} kN = {2*b['T_hel_kN']*(1-0.16)/9.80665:.1f}-{2*b['T_hel_kN']/9.80665:.1f} tf. [orden de magnitud: extrapolacion de la serie B a J=0, Re 2e6, sin cavitacion/ventilacion; los 2 motores a par maximo]")
P(f"   Referencia ITU (F47): ~130 N/bhp en remolcador P/D bajo; aqui {2*b['T_hel_kN']*1e3/(2*b['P_B']*1.341):.0f} N/bhp (P/D {hel.PD:.2f} alto, helice de crucero: cae el bollard).")
# aceleracion 0 -> 21 kn (orden de magnitud, masa agregada 10 % [EST], R(V<14 kn) 'referencia')
M = 32.908e3 * 1.10; V = 0.0; t = 0.0; dt = 0.25; Vv = lambda x: x
tt_ = {}
while V < 20.9 and t < 600:
    a = (np.interp(V, [r['V'] for r in rows], [r['T_neto_2h_kN'] - r['R_serv'] for r in rows]) * 1e3) / M
    V = V + a / KN * dt; t += dt
    for thr in (10, 14, 18, 20): tt_.setdefault(thr, t) if V >= thr else None
P(f"Aceleracion 0->21 kn (T_neto - R+15 %, masa +10 % [EST], a plena admision): 10 kn {tt_.get(10,float('nan')):.0f} s, 14 kn {tt_.get(14,float('nan')):.0f} s, 18 kn {tt_.get(18,float('nan')):.0f} s, 20 kn {tt_.get(20,float('nan')):.0f} s [COTA OPTIMISTA / orden de magnitud: R(V<14 kn) es 'referencia', sin joroba ni trimado ni retardo de motor/turbo; tiempos reales mayores]")
# (c) regimen: trayectorias potencia-rpm con la helice fija (n impuesto por T = R/2(1-t))
conds = [("prueba: calma, limpio, C1", 1.0, 0.0, 1.0), ("servicio +15 %", 1.15, 0.0, 1.0), ("servicio severo +15 % +sucio", 1.15, 1.9, 1.0), ("R +20 % (incertidumbre)", 1.15, 1.9, 1.2)]
P("\n=== Regimen (helice fija): n_motor [rpm], P_B [kW] y par a 21 kn; limites caja ZF 2050 A (0,3111 kW/rpm cont; 0,3771 medio) ===")
trayec = {}
for nm, fac, ex, rs in conds:
    pts = []
    for V in np.arange(12, 25.01, 0.5):
        e = estado(hel, V, caso, fac_R=fac, extra_kN=ex, Rscale=rs); pts.append((e["n_rpm"] * i, e["P_B"], V))
    trayec[nm] = np.array(pts)
    e = estado(hel, 21, caso, fac_R=fac, extra_kN=ex, Rscale=rs); nm_ = e["n_rpm"] * i; Q = e["P_B"] * 1e3 / (2 * np.pi * nm_ / 60)
    P(f"  {nm:32s}: 21 kn -> n_mot {nm_:.0f} rpm ({100*nm_/md['nr']:.0f} %), P_B {e['P_B']:.0f} kW ({100*e['P_B']/md['Pr']:.0f} % MCR; {100*e['P_B']/(0.3111*nm_):.0f} % de la caja cont.), Q {Q:.0f} N.m (caja cont. 2 971, medio 3 601; motor rated 2 769) {'FUERA: n > 100 %' if nm_>md['nr']*1.0001 else 'dentro del rpm nominal'}")
P("  Margenes (servicio +15 %%): rpm hasta 100 %% = %.1f %% ; potencia hasta MCR = %.0f kW (+%.0f %%)." % (100*(1900/(estado(hel,21,caso,fac_R=1.15)['n_rpm']*i)-1), md["Pr"]-estado(hel,21,caso,fac_R=1.15)['P_B'], 100*(md["Pr"]/estado(hel,21,caso,fac_R=1.15)['P_B']-1)))
open(os.path.join(OUT, "c2_performance.txt"), "w").write("\n".join(L))
# ---------------- graficos
C = dict(a="#1f77b4", b="#d62728", c="#2ca02c", d="#ff7f0e", k="#333333")
Jp = np.linspace(0, hel.J0(), 200)
fig, ax = plt.subplots(figsize=(7, 4.5)); ax.plot(Jp, [hel.kt(j) for j in Jp], C["a"], label="K_T"); ax.plot(Jp, [10*hel.kq(j) for j in Jp], C["b"], label="10 K_Q")
ax.set_xlabel("J = V_A/(n D) [-]"); ax.set_ylabel("K_T, 10 K_Q [-]"); ax2 = ax.twinx(); ax2.plot(Jp[1:], [j*hel.kt(j)/(2*np.pi*hel.kq(j)) for j in Jp[1:]], C["c"], label="eta_0"); ax2.set_ylabel("eta_0 [-]"); ax2.set_ylim(0, 0.9)
ax.axvline(21*KN/(nnom*D), color=C["k"], ls=":"); ax.text(21*KN/(nnom*D)+0.01, 0.05, "servicio 21 kn", rotation=90, fontsize=8)
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels(); ax.legend(h1+h2, l1+l2, loc="upper right"); ax.grid(alpha=.3)
ax.set_title(f"Serie B Z5 Ae/A0 0,95 P/D {hel.PD:.2f} (F51; Re 2e6, sin correccion) - aguas abiertas"); fig.tight_layout(); fig.savefig(os.path.join(OUT, "c2_grafico_aguas_abiertas.png"), dpi=130); plt.close()
Vv = [r["V"] for r in rows]
fig, ax = plt.subplots(figsize=(7.5, 4.8)); ax.plot(Vv, [r["T_neto_2h_kN"] for r in rows], C["a"], lw=2, label="Empuje neto 2 helices, plena admision (motor)")
ax.plot(Vv, [r["R_calma"] for r in rows], C["c"], label="R calma, limpio"); ax.plot(Vv, [r["R_serv"] for r in rows], C["d"], label="R +15 % mar"); ax.plot(Vv, [r["R_sev"] for r in rows], C["b"], label="R +15 % +sucio")
ax.axvspan(0, 14, color="#dddddd", alpha=.5); ax.text(0.5, 5, "V < 14 kn: R 'referencia / orden de magnitud'; bollard extrapolado", fontsize=7); ax.set_xlabel("V [kn]"); ax.set_ylabel("Empuje / Resistencia [kN]"); ax.grid(alpha=.3); ax.legend(fontsize=8); ax.set_title("Empuje disponible vs resistencia (C1 plena)"); fig.tight_layout(); fig.savefig(os.path.join(OUT, "c2_grafico_empuje_resistencia.png"), dpi=130); plt.close()
fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
nn = np.linspace(700, 1900, 100)
axs[0].plot(nn, mot.P(nn), C["k"], lw=2, label="Envolvente plena carga D16 MH [EST]"); axs[0].plot(nn, 0.9*mot.P(nn), C["k"], ls="--", lw=1, label="90 % de la envolvente"); axs[0].plot(nn, 0.3111*nn, "m:", label="Caja ZF 2050 A, continuo"); axs[0].plot(nn, 0.3771*nn, "m-.", label="Caja ZF 2050 A, medio")
axs[1].plot(nn, mot.Q(nn), C["k"], lw=2, label="Par maximo del motor [EST]"); axs[1].axhline(0.3111*9549.3, color="m", ls=":", label="Caja, continuo"); axs[1].axhline(0.3771*9549.3, color="m", ls="-."); 
cols = [C["c"], C["d"], C["b"], C["a"]]
for (nm, tr), c in zip(trayec.items(), cols):
    ok = tr[:, 0] <= 1900*1.12
    axs[0].plot(tr[ok, 0], tr[ok, 1], c, label=nm); axs[1].plot(tr[ok, 0], tr[ok, 1]*1e3/(2*np.pi*tr[ok, 0]/60), c, label=nm)
    k = np.argmin(abs(tr[:, 2]-21)); axs[0].plot(tr[k, 0], tr[k, 1], "o", color=c); axs[1].plot(tr[k, 0], tr[k, 1]*1e3/(2*np.pi*tr[k, 0]/60), "o", color=c)
axs[0].axvline(1900, color="gray", lw=.8); axs[1].axvline(1900, color="gray", lw=.8)
axs[0].set_xlabel("rpm del motor [rpm]"); axs[0].set_ylabel("Potencia al freno por motor [kW]"); axs[1].set_xlabel("rpm del motor [rpm]"); axs[1].set_ylabel("Par [N.m]")
axs[0].legend(fontsize=7); axs[1].legend(fontsize=7); [a.grid(alpha=.3) for a in axs]; axs[0].set_title("Regimen motor-helice (puntos = 21 kn; curvas V 12-25 kn)"); axs[1].set_title("Par vs rpm"); fig.tight_layout(); fig.savefig(os.path.join(OUT, "c2_grafico_regimen.png"), dpi=130); plt.close()
fig, ax = plt.subplots(figsize=(7.5, 4.8)); ax.plot(Vv, [r["n_hel"] for r in rows], C["a"], label="n helice [rpm]"); ax.set_xlabel("V [kn]"); ax.set_ylabel("rpm helice"); ax2 = ax.twinx(); ax2.plot(Vv, [r["P_B"] for r in rows], C["b"], label="P_B por motor [kW]"); ax2.plot(Vv, [r["Q_mot"]/10 for r in rows], C["c"], label="Par motor/10 [N.m/10]"); ax2.set_ylabel("kW ; N.m/10")
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels(); ax.legend(h1+h2, l1+l2, fontsize=8); ax.grid(alpha=.3); ax.set_title("Performance libre 0-Vmax, plena admision"); fig.tight_layout(); fig.savefig(os.path.join(OUT, "c2_grafico_performance.png"), dpi=130); plt.close()
