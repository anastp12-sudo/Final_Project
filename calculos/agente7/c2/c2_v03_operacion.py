"""C2-V09..V16: punto de operacion helice-resistencia, MCR, regimen motor, caja ZF, Vmax, bollard, eje. Independiente de A3/A4.
Usa: mi serie B (c2_serieB), mis funciones de resistencia (c2_v01_resistencia: Savitsky acotado), mi geometria (c2_geom).
Uso: python3 -I c2_v03_operacion.py"""
import os, sys, numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c2_serieB as B, c2_geom as CG, c2_v01_resistencia as R1
out = []
def P(s=""): print(s); out.append(s)
G0 = 9.80665; RHO = 1025.0; KN = 0.514444
D = 0.90; PD = 1.279; AE = 0.95; Z = 5; I_G = 2.467; N_MOT_MAX = 1900.0; MCR = 551.0
ETA_M = 0.98*0.97; PSI = 0.966
g = CG.geom(); Dl = 32.908*G0; b_ch = g["bchine"]; beta_cg = g["beta"][np.argmin(abs(g["x"]-8.193))]
Sw = g["Sw"]
def Rcasco(V):  # M1 acotado (N) -> kN
    return R1.savitsky(V, Dl, b_ch, beta_cg, 19.5)["R"]
def aire(V): return 0.5*1.225*V**2*0.8*24.6/1e3
def Rtot(Vkn, mar=0.0, sucio=False):
    V = Vkn*KN; R = Rcasco(V)*1.12 + aire(V)      # casco + 12 % apendices + aire (convencion C0)
    R *= (1+mar)
    if sucio: R += 0.0004*0.5*RHO*V**2*Sw/1e3
    return R
def Qmax(nm):  # envolvente [EST] A4: lineal 3267 N.m @1200 -> 2769 @1900 (2 datos de F53)
    return np.interp(nm, [1200.0, 1900.0], [3267.0, 551e3/(2*np.pi*1900/60)])
def helice(Vkn, T, w=0.0):
    """n (rps) y Q0 (N.m) para dar T (N) a V con estela w."""
    V = Vkn*KN
    f = lambda n: B.kt(V*(1-w)/(n*D), PD, AE, Z)*RHO*n**2*D**4 - T
    n = brentq(f, 6.0, 20.0); J = V*(1-w)/(n*D)
    return n, J, B.kq(J, PD, AE, Z)*RHO*n**2*D**5, B.eta0(J, PD, AE, Z)
def operar(Vkn, R, t=0.026, w=0.0, etaR=0.95, psi=PSI):
    T = R*1e3/(2*(1-t)); n, J, Q0, e0 = helice(Vkn, T, w)
    PD_ = 2*np.pi*n*Q0/(etaR*psi); PB = PD_/ETA_M; nm = n*60*I_G
    return dict(T=T, n=n*60, nm=nm, J=J, eta0=e0, PB=PB/1e3, Qm=PB/(2*np.pi*nm/60), pct_rpm=nm/N_MOT_MAX*100, pct_mcr=PB/1e3/MCR*100, env=PB/(2*np.pi*nm/60)/Qmax(nm)*100)
P("== A. Resistencia total (mi M1 acotado + 12 % + aire de A4): ==")
for lab, kw in (("calma limpio", {}), ("+15 % mar", dict(mar=0.15)), ("+15 % + sucio", dict(mar=0.15, sucio=True))):
    P(f"  {lab}: R_tot(21 kn) = {Rtot(21, **kw):.2f} kN  (A4: 38,53 / 44,3 / 46,2)")
P(f"  Delta R sucio (CA 0,0004, Sw {Sw:.1f} m2) = {0.0004*0.5*RHO*(21*KN)**2*Sw/1e3:.2f} kN (A4 1,9)")
P("\n== B. Punto de operacion a 21 kn, helice B5-95 P/D 1,279 D 0,90, i 2,467 (caso M: w 0, t 0,026, eta_R 0,95, psi 0,966, eta_M 0,951) ==")
P("  condicion | R kN | T/hel | n_hel | n_mot | %rpm | J | eta0 | P_B kW | %MCR | Q_mot N.m | %envolvente")
casos = (("prueba (calma, limpio)", Rtot(21)), ("servicio +15 %", Rtot(21, mar=0.15)), ("servicio severo", Rtot(21, mar=0.15, sucio=True)))
for lab, R in casos:
    r = operar(21, R); P(f"  {lab:24s} | {R:5.2f} | {r['T']/1e3:5.2f} | {r['n']:5.0f} | {r['nm']:5.0f} | {r['pct_rpm']:5.1f} | {r['J']:.3f} | {r['eta0']:.3f} | {r['PB']:6.1f} | {r['pct_mcr']:5.1f} | {r['Qm']:6.0f} | {r['env']:5.1f}")
P("  Con la R_tot de A4 (38,53 / 44,3 / 46,2 kN) como dato (aisla helice+motor de mi resistencia):")
for lab, R in (("prueba", 38.53), ("servicio", 44.3), ("severo", 46.2)):
    r = operar(21, R); P(f"  {lab:24s} | {R:5.2f} | {r['T']/1e3:5.2f} | {r['n']:5.0f} | {r['nm']:5.0f} | {r['pct_rpm']:5.1f} | {r['J']:.3f} | {r['eta0']:.3f} | {r['PB']:6.1f} | {r['pct_mcr']:5.1f} | {r['Qm']:6.0f} | {r['env']:5.1f}   (A4 M: 740/96,1 %/351,9 | 763/99,1/410,7 | 770/100/430,5)")
P("  Variante NPL (A3-154: w -0,017, t 0,020, eta_H 0,964, eta_R 0,882 -> P 0,85):")
for lab, R in (("prueba", Rtot(21)), ("severo", Rtot(21, mar=0.15, sucio=True))):
    r = operar(21, R, t=0.020, w=-0.017, etaR=0.85/0.964); P(f"    {lab}: n_hel {r['n']:.0f} ({r['pct_rpm']:.1f} % rpm), P_B {r['PB']:.1f} kW = {r['pct_mcr']:.1f} % MCR, Q {r['Qm']:.0f} N.m ({r['env']:.0f} % env.)")
P("\n== C. Cadena MCR = PE/(eta_o P eta_M) x 1,15/0,90 (A3-155/A3-162/A4-133), total 2 lineas (kW) ==")
PEs = {"PE 416 (A4-119)": 416.0, "PE 429 (A3-155, motor real)": 429.0, "PE mia 21 kn (M1+12 %+aire)": Rtot(21)*21*KN}
P("  PE usadas: " + "; ".join(f"{k} = {v:.0f}" for k, v in PEs.items()))
for nm, PE in PEs.items():
    P(f"  [{nm}]  eta_o \\ P:   0,82     0,85     0,885    0,925")
    for e0 in (0.58, 0.62, 0.66, 0.672):
        P(f"     eta_o {e0:.3f}: " + "  ".join(f"{PE/(e0*p*ETA_M)*1.15/0.90:7.0f}" for p in (0.82, 0.85, 0.885, 0.925)))
P("  A3-162/A4-133: (0,62; 0,85) 1 094 ; (0,62; 0,885) 1 051 ; (0,58; 0,85) 1 169 ; (0,66; 0,85) 1 027 ; (0,62; 0,82) 1 134 ; instalado 1 102 (2x551), con 516: 1 032")
P("\n== D. Ord. 4-17 4.11 (21 kn con 90 % de MCR): potencia que la helice absorbe a 100 % rpm ==")
nrps = N_MOT_MAX/I_G/60
for lab, mar, suc in (("calma limpio", 0, False), ("+15 %", 0.15, False), ("+15 % + sucio", 0.15, True)):
    f = lambda V: (lambda n=nrps: (lambda J: 2*0.974*B.kt(J, PD, AE, Z)*RHO*n**2*D**4/1e3 - Rtot(V, mar, suc))(V*KN/(n*D)))()   # T neto = 2 (1-t) KT.. con t 0,026
    Vm = brentq(f, 15, 26); n = nrps; J = Vm*KN/(n*D); PBm = 2*np.pi*n*B.kq(J, PD, AE, Z)*RHO*n**2*D**5/(0.95*PSI)/ETA_M/1e3
    P(f"  Vmax libre a 100 % rpm ({lab}): {Vm:.2f} kn ; J {J:.3f}; P_B/motor {PBm:.0f} kW = {PBm/MCR*100:.0f} % MCR ; Q {PBm*1e3/(2*np.pi*N_MOT_MAX/60):.0f} N.m ({PBm*1e3/(2*np.pi*N_MOT_MAX/60)/Qmax(N_MOT_MAX)*100:.0f} % env.)   (A4 22,25 / 21,30 / 20,99)")
P("  Sensibilidad Vmax a R: R x0,95 / x1,05 (casco desnudo +-5 %), calma limpio:")
for fct in (0.95, 1.05):
    f = lambda V: 2*0.974*B.kt(V*KN/(nrps*D), PD, AE, Z)*RHO*nrps**2*D**4/1e3 - fct*Rtot(V); P(f"    R x{fct}: Vmax {brentq(f, 15, 26):.2f} kn")
P("\n== E. Caja ZF 2050 A (F50/F53) y motor D16 MH rating 2 ==")
Qr = MCR*1e3/(2*np.pi*1900/60); P(f"  Par nominal motor 551 kW @1900: {Qr:.0f} N.m (A4 2 769) ; limite continuo caja 0,3111 kW/rpm -> {0.3111*9549.3:.0f} N.m ; medio 0,3771 -> {0.3771*9549.3:.0f} N.m ; par max motor 3 267 N.m")
P(f"  Potencia caja a 1 900 rpm: continuo {0.3111*1900:.0f} kW (margen {0.3111*1900/MCR*100-100:.1f} %), medio {0.3771*1900:.0f} kW ({0.3771*1900/MCR*100-100:.1f} %) ; a 2 100: {0.3111*2100:.0f} / {0.3771*2100:.0f} (hoja 653 / 792)")
P(f"  Par max motor 3 267 vs limite 'medio' 3 601: {3267/3601*100:.0f} % ; vs continuo 2 971: {3267/2971*100:.0f} % (el par maximo a 1 200 rpm EXCEDE el limite continuo de la caja en {(3267/2971-1)*100:.1f} %: depende del rating de la caja; no es violacion si se usa el rating 'medio')")
P(f"  rpm helice: 1900/2,467 = {1900/2.467:.1f} (A4 770); 1900/2,250 = {1900/2.25:.1f} (844); 2100/2,467 = {2100/2.467:.1f} (851 C18). Par de salida a 551 kW / 770 rpm: {551e3/(2*np.pi*770.2/60):.0f} N.m (A4 6 834)")
P("  Capacidad a rpm de la 'Medio' al regimen del motor en servicio severo (P_B 430 kW, 1 900 rpm): 430/716 = 60 % ; continuo 430/591 = 73 % (A4: 73 %)")
P("\n== F. Bollard (V = 0): extrapolacion de la serie a J = 0 ==")
KT0, KQ0 = B.kt(0.0, PD, AE, Z), B.kq(0.0, PD, AE, Z)
for etaR_b in (1.0, 0.95*PSI):
    f = lambda n: KQ0*RHO*n**2*D**5/etaR_b/(I_G*ETA_M) - Qmax(n*60*I_G)
    n = brentq(f, 4, 14); T = KT0*RHO*n**2*D**4
    P(f"  divisor Q {etaR_b:.3f}: n_hel {n*60:.0f} rpm (n_mot {n*60*I_G:.0f}), T/hel {T/1e3:.1f} kN, Q_hel {KQ0*RHO*n**2*D**5/1e3:.2f} kN.m ; neto 2 hel (t0 0 / 0,16): {2*T/1e3:.1f} / {2*T*0.84/1e3:.1f} kN = {2*T/9806.65:.1f} / {2*T*0.84/9806.65:.1f} tf ; {2*T/(2*MCR*1.341):.0f} N/bhp (ref. remolcador ITU ~130 N/bhp, P/D 0,6 favorece)")
P(f"  KT0 {KT0:.4f} 10KQ0 {10*KQ0:.4f} (A4: T 41,3 kN a 588 rpm: {KT0*RHO*(588/60)**2*D**4/1e3:.1f})")
P("\n== G. Eje portahelice, IACS UR M68 (reconstruida en F54; F=100; solido di=0) ==")
for rpm in (770.2, 844.4):
    for sb in (600.0, 500.0):
        base = ((MCR/rpm)*560/(sb+160))**(1/3)*100
        P(f"  n0 {rpm:.0f} rpm, sB {sb:.0f}: d(k=1,0) {base:.1f}; k 1,15: {base*1.15:.1f}; k 1,22: {base*1.22:.1f}; k 1,26: {base*1.26:.1f} mm")
Q = MCR*1e3/(2*np.pi*770.2/60)
P(f"  Par {Q:.0f} N.m; tau a 100 mm = {16*Q/(np.pi*0.1**3)/1e6:.1f} MPa ; a 80 mm = {16*Q/(np.pi*0.08**3)/1e6:.1f} MPa (A4-134: 34,8 / 68)")
P(f"  Maza 0,18 D = {0.18*D*1e3:.0f} mm = {0.18*D/0.1:.2f} d(100) ; 1,6 d. Termino de agujero: F54 exponente 1/4 sobre [1/(1-(di/do)^4)]: dimensionalmente d^3(1-q^4)=cte => exponente 1/3 (no cambia nada con eje macizo)")
P(f"  Cojinete-sello >= 2,5 d = {2.5*100} mm ; cojinete 4d = 400 mm")
open(os.path.join(H, "salida", "c2_v03_operacion.txt"), "w").write("\n".join(out)+"\n")
# --- anexo: sensibilidades con la R_tot de A4 como dato ---
out2 = []
def P2(s): print(s); out2.append(s)
P2("\n== H. Sensibilidad a R (servicio severo, R_tot A4 46,2 kN x f): n_mot, %rpm, P_B, %MCR  (A4: x1,2 -> 1 980 / 104 % / 526 kW / 95 %; x1,3 -> 2 018 / 106 % / 575 / 104 %) ==")
for f_ in (0.8, 1.0, 1.2, 1.3):
    r = operar(21, 46.2*f_); P2(f"  x{f_}: n_mot {r['nm']:.0f} ({r['pct_rpm']:.0f} % rpm), P_B {r['PB']:.0f} kW = {r['pct_mcr']:.0f} % MCR")
P2("== I. Vmax libre a 100 % rpm escalando mi R_tot por 38,53/39,70 (equivale a la R de A4 a 21 kn) ==")
k = 38.53/Rtot(21)
for lab, mar, suc in (("calma limpio", 0, False), ("+15 %", 0.15, False), ("+15 % + sucio", 0.15, True)):
    fv = lambda V: 2*0.974*B.kt(V*KN/(nrps*D), PD, AE, Z)*RHO*nrps**2*D**4/1e3 - k*Rtot(V, mar, suc)
    P2(f"  {lab}: {brentq(fv, 15, 26):.2f} kn   (A4 22,25 / 21,30 / 20,99)")
open(os.path.join(H, "salida", "c2_v03_operacion.txt"), "a").write("\n".join(out2)+"\n")
