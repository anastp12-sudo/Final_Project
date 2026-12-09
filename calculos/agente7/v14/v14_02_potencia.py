"""V14-03..: resistencia (Savitsky acotado propio), costo del tunel [EST A4-33, solo aritmetica], helice serie B (F51 propia), MCR por razon de P_B contra la canonica, Vmax, 4.11, consumo y autonomia. python3 -I v14_02_potencia.py
Referencia / orden de magnitud: Savitsky, penalidad de tunel, perdida por psi (0,25 %/gr) y Keller (sin regresiones nuevas; R2 n/a)."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "..", "cierre_v13")); sys.path.insert(0, os.path.join(H, "..", "c2"))
from cl_potencia import sav_acot
import c2_serieB as B
from scipy.optimize import brentq
import a7v14 as V14
KN = 0.514444; RHO = 1025.0
L = []
def P(s=""): print(s); L.append(s)
# --- 1. resistencia
W, lcg, vcg = 34.4043, 8.1756, 1.7681
for eps in (9.25, 7.33):
    s = sav_acot(W, lcg, vcg, eps_d=eps); P(f"R casco+12 %+aire (eps {eps}): tau {s['tau']:.2f}  Rt {s['Rt']:.2f} kN  PE {s['PE']:.0f} kW  (A4: 40,33 kN / 436 kW / 3,99 gr)")
s = sav_acot(W, lcg, vcg); R0 = s["Rt"]; tau = s["tau"]
s13 = sav_acot(32.908, 8.1927, 1.7875); P(f"control v13: Rt {s13['Rt']:.2f} (A4 38,53); cociente v14/v13 {R0/s13['Rt']:.4f} (A4 1,0468)")
# --- 2. tunel: area en planta y costo [EST]
tx, tp = V14.cargar_tunel()
anch = [max(p[0] for p in q)-min(p[0] for p in q) for q in tp]
Aplan = 2*np.trapezoid([anch[0]]+anch, np.concatenate([[0], tx]))
P(f"A_plan 2 tuneles (ancho de poligono x largo, trapecios): {Aplan:.2f} m2 (A4/A3 3,98)")
f = 0.5*3.98/84.7; dR_s = 1.05*f*40.33
P(f"perdida de sustentacion f = 0,5*A_plan/84,7 = {100*f:.2f} % ; dR_sust = 1,05 f R = {dR_s:.3f} kN (A4 0,996)  [modelo A4-33 EST; solo aritmetica]")
def Deje(psi, Lx, d=0.105, V=10.8, Cd=1.1):
    p = np.radians(psi); qn = 0.5*RHO*(V*np.sin(p))**2*d*Lx*Cd
    Re = V*Lx/1.188e-6; cf = 0.075/(np.log10(Re)-2)**2
    qf = 0.5*RHO*(V*np.cos(p))**2*np.pi*d*Lx*cf
    return (qn*np.sin(p)+qf*np.cos(p))/1e3   # componente sobre la direccion de avance (aprox.)
for lab, (ps, Lx, ps0, L0) in {"v14 (11,32; 2,38 vs 13,8; 3,11)": (11.32, 2.38, 13.8, 3.11)}.items():
    cr = Deje(ps, Lx)-Deje(ps0, L0); P(f"credito de eje {lab}: {cr:.3f} kN (A4 -0,463; modelo Morison+Cf, d 0,105 NV: reproduccion de orden de magnitud)")
P(f"R_tot con tunel = {R0:.2f}+{dR_s-0.463:.2f} = {R0+dR_s-0.463:.2f} kN (A4 40,86) ; costo neto {100*(dR_s-0.463)/R0:.2f} % (A4 1,32 %)")
Rcalm = R0+dR_s-0.463   # kN 21 kn
# --- 3. helice: chain
ETM = 0.98*0.97; nI = 1900/2.467/60
def chain(Rtot_kN, D, PD, AE, Z, rpm, psi_deg, t=0.026, w=0.0, etaR=0.95, V=21.0):
    Vm = V*KN; T = Rtot_kN*1e3/(2*(1-t)); n = rpm/60
    Jf = lambda nn: Vm*(1-w)/(nn*D)
    f = lambda nn: B.kt(Jf(nn), PD, AE, Z)*RHO*nn**2*D**4-T
    nn = brentq(f, 5, 25); J = Jf(nn); Q = B.kq(J, PD, AE, Z)*RHO*nn**2*D**5
    psi = 1-0.0025*psi_deg
    PB = 2*np.pi*nn*Q/(etaR*psi)/ETM; return dict(n=nn*60, J=J, eta0=B.eta0(J, PD, AE, Z), PB=PB/1e3, T=T, Q=Q)
# canonica v13: B5-100 D0,90 P/D 1,309 ; R 38,53 ; psi 13,8
RC = 38.53*1.031   # canonica de A4: C2 a Delta 34,0 t (RS 1,031)
cA = chain(RC, 0.90, 1.309, 1.00, 5, 770, 13.8); cB = chain(Rcalm, 1.00, 1.076, 0.90, 5, 770, 11.32)
P(f"canonica v13 (B5-100 D 0,90 P/D 1,309): n {cA['n']:.0f} rpm J {cA['J']:.3f} eta0 {cA['eta0']:.3f} P_B por linea {cA['PB']:.0f} kW (A4: eta0 0,6776)")
P(f"v14 (B5-90 D 1,00 P/D 1,076): a 21 kn el empuje pide n {cB['n']:.0f} rpm (770 nominal) J {cB['J']:.3f} eta0 {cB['eta0']:.3f} P_B por linea {cB['PB']:.0f} kW (A4: J 0,856, eta0 0,687)")
# A4 usa J 0,856 -> w = -0,0167. con w NPL -0,017:
cB2 = chain(Rcalm, 1.00, 1.076, 0.90, 5, 770, 11.32, w=-0.017, t=0.020, etaR=0.882, ); cA2 = chain(RC, 0.90, 1.309, 1.00, 5, 770, 13.8, w=-0.017, t=0.020, etaR=0.882)
for nm, a, b in (("t 0,026 w 0 etaR 0,95", cA, cB), ("NPL t 0,020 w -0,017 etaR 0,882", cA2, cB2)):
    r = b['PB']/a['PB']; P(f"razon P_B v14/canonica [{nm}] = {r:.4f} -> MCR {1094*r:.0f} kW (A4 1 118, razon 1,0219) ; eta0 {a['eta0']:.3f} -> {b['eta0']:.3f}")
# KT a J 0,856 y empuje a 770 rpm
J = 0.856; Kt = B.kt(J, 1.076, 0.90, 5); Kq = B.kq(J, 1.076, 0.90, 5); n = 770.2/60
P(f"serie B Z5 Ae 0,90 P/D 1,076 J 0,856: KT {Kt:.4f} 10KQ {10*Kq:.4f} eta0 {B.eta0(J,1.076,0.90,5):.4f} (A4 0,687); empuje a 770,2 rpm {Kt*RHO*n**2*1.0**4/1e3:.2f} kN/helice (A4 T severo 24,68); P_D por helice a 770 rpm/J 0,856: {2*np.pi*n*Kq*RHO*n**2/1e3:.0f} kW")
P(f"rango serie B: Z 5 in [2,7], Ae/A0 0,90 in [0,30;1,05], P/D 1,076 in [0,5;1,4]: OK; Re0,75R = {(np.sqrt((10.8*0.856/0.856)**2+(0.75*np.pi*n*1.0)**2)*0.213/1.188e-6):.2e} (c0,75R ~ 0,213 m [EST])")
# Keller: Ae/A0 >= (1,3+0,3 Z)T/((p0-pv) D^2)+K ; p0-pv = patm + rho g h - pv
def keller(T, h, Z=5, K=0.2, D=1.0):
    p0 = 101325+RHO*9.80665*h-1700; return (1.3+0.3*Z)*T/(p0*D**2)+K
for hmin in (0.378, 0.664):
    for Ts, lab in ((24.68e3, "T 24,68"), (24.68e3*1.05, "T +5 %")):
        P(f"Keller Z 5 K 0,2 h {hmin:.3f} m {lab}: Ae/A0 >= {keller(Ts, hmin):.3f} ; K 0,1: {keller(Ts, hmin, K=0.1):.3f} (A4 0,872 / 0,906; 0,772)")
# --- 4. Vmax, 4.11 con MCR
def Rtot_V(Vkn, mar=0.0):
    sv = sav_acot(W, lcg, vcg, Vkn)["Rt"]*(R0+dR_s-0.463)/R0   # tunel escalado igual
    return sv*(1+mar)
def PBeng(Vkn, mar=0.0, D=1.0, PD=1.076, AE=0.90, Z=5, psi_deg=11.32, t=0.026, w=0.0, etaR=0.95):
    R = Rtot_V(Vkn, mar); return chain(R, D, PD, AE, Z, 770, psi_deg, t, w, etaR, V=Vkn)
r21 = chain(Rcalm, 1.00, 1.076, 0.90, 5, 770, 11.32)
P(f"P_B 21 kn calma por linea (t 0,026 w 0): {r21['PB']:.0f} kW = {100*r21['PB']/551:.1f} % de 551 ; NPL: {cB2['PB']:.0f} kW = {100*cB2['PB']/551:.1f} % (A4: 74,0 %)")
for lab, w, t, eR in (("w 0", 0.0, 0.026, 0.95), ("NPL w -0,017", -0.017, 0.020, 0.882)):
    for mar in (0.0, 0.15):
        f90 = lambda Vk: chain(Rtot_V(Vk, mar), 1.00, 1.076, 0.90, 5, 770, 11.32, t, w, eR, V=Vk)["PB"]-0.9*551
        try: Vk = brentq(f90, 18, 28)
        except Exception as e: Vk = float("nan")
        P(f"4.11 V a 90 % MCR instalada [{lab}; mar {mar:.2f}]: {Vk:.1f} kn (A4 23,9 calma / 21,8 con +15 %)")
# Vmax a n=770,2 rpm: balance de empuje con KT (w 0, t 0,026)
nr = 770.2/60
for lab, w, t in (("w 0", 0.0, 0.026), ("NPL", -0.017, 0.020)):
    f = lambda Vk: 2*(1-t)*B.kt(Vk*KN*(1-w)/(nr*1.0), 1.076, 0.90, 5)*RHO*nr**2/1e3 - Rtot_V(Vk)
    Vm = brentq(f, 15, 30); Jm = Vm*KN*(1-w)/nr
    PBm = 2*np.pi*nr*B.kq(Jm, 1.076, 0.90, 5)*RHO*nr**2/(0.95*(1-0.0025*11.32))/ETM/1e3
    P(f"Vmax libre a 100 % rpm [{lab}], calma limpia: {Vm:.2f} kn, P_B/linea {PBm:.0f} kW (= {100*PBm/551:.0f} % de 551) (A4 21,91 con envolvente D16 [EST])")
# --- 5. consumo y autonomia (aritmetica de A4: P_B servicio 977, sfoc 0,215, rho 0,85, 4315 L)
for PBs in (977.0,):
    q = PBs*0.215/0.85; lmn = q/21; aut = 4315/lmn
    P(f"consumo con P_B serv {PBs:.0f} kW: {q:.1f} L/h = {lmn:.2f} L/MN ; autonomia {aut:.0f} MN / {aut/1.2:.0f} MN (20 %) ; reserva real {100*(4315/(300*lmn)-1):.1f} % ; vs 360 MN: {100*(aut/360-1):+.1f} %  (A4 11,77 / 367 / 306 / 22,3 % / +1,9 %)")
# P_B de servicio propio: razon contra canonica (956 kW)
for nm, a, b in (("w 0", cA, cB), ("NPL", cA2, cB2)):
    print(nm, "PBs razon-> ", 956*b['PB']/a['PB'])
# con mi cadena absoluta y +15 % de R (servicio)
rs = chain(Rtot_V(21, 0.15), 1.00, 1.076, 0.90, 5, 770, 11.32, 0.020, -0.017, 0.882)
P(f"P_B servicio (R +15 %, NPL) por linea {rs['PB']:.0f} kW (2 lineas {2*rs['PB']:.0f}; {100*rs['PB']/551:.1f} % de 551) ; A4 P_B serv 977 kW (2 lineas, 88,7 % de 1 102; convencion A4: canonica 956 x razon)")
Tsev = (38.53*1.15+1.9)*1.0606/2/0.98
P(f"T severo con la penalidad del tunel (RS 1,0606, no 1,0468): {Tsev:.2f} kN/helice (A4 24,68) -> Keller K 0,2 (mi formula, h 0,378 m) {keller(Tsev*1e3, 0.378):.3f} (+0,004 de offset de mi formula vs A4 -> ~{keller(Tsev*1e3,0.378)+0.004:.3f}); T +5 %: {keller(Tsev*1.05e3,0.378)+0.004:.3f}")
# Delta/consumo: banda de autonomia
for nm, d in (("tunel sin costo", -(dR_s-0.463)), ("cota sin credito", 0.0)):
    pass
# --- 6. eje: eps/psi/huelgos
br = np.array([6.5, 1.1, 0.8688460923531137+0.03]); 
open(os.path.join(H, "salida", "v14_02.txt"), "w").write("\n".join(L))
