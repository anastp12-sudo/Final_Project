"""C2-V05..V08: serie B (F51), puntos MIT de control, B5-95 P/D 1,28 D 0,90; Keller. Uso: python3 -I c2_v02_serieB.py"""
import os, sys, numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c2_serieB as B
out = []
def P(s=""): print(s); out.append(s)
P(f"F51: {len(B.KT_C)} coef KT, {len(B.KQ_C)} coef KQ (esperado 39 y 47)")
P("\n== Puntos de control ==")
P(f"B4-55 P/D 1,0 J 0,5: KT {B.kt(0.5,1.0,0.55,4):.4f} (F51 0,265) 10KQ {10*B.kq(0.5,1.0,0.55,4):.4f} (0,418) eta0 {B.eta0(0.5,1.0,0.55,4):.3f} (0,505)")
for j, nm in ((0.7, ""), (0.8, "")): P(f"B4-55 P/D 1,0 J {j}: eta0 {B.eta0(j,1.0,0.55,4):.3f}  (F51: 0,652 / 0,697)")
f1 = lambda J: B.kt(J, 1.0, 0.75, 5)/J**2-0.544; f2 = lambda J: B.kt(J, 1.0, 0.75, 5)/J**4-0.544
Ja = brentq(f1, 0.3, 1.0); Jb = brentq(f2, 0.3, 1.2)
P(f"B5-75 P/D 1,0, KT/J^2 = 0,544: J {Ja:.3f} eta0 {B.eta0(Ja,1.0,0.75,5):.3f}  (MIT 0,64 / 0,61)")
P(f"B5-75 P/D 1,0, KT/J^4 = 0,544: J {Jb:.3f} eta0 {B.eta0(Jb,1.0,0.75,5):.3f}  (MIT 0,74 / 0,67)")
P("\n== B5-95, P/D 1,279, Z 5 (nuestra helice): curva de aguas abiertas ==")
PD, AE, Z = 1.279, 0.95, 5
for J in (0.0, 0.2, 0.4, 0.6, 0.8, 0.9, 0.935, 1.0, 1.06, 1.1, 1.2, 1.3):
    P(f"  J {J:5.3f}: KT {B.kt(J,PD,AE,Z):7.4f}  10KQ {10*B.kq(J,PD,AE,Z):7.4f}  eta0 {B.eta0(J,PD,AE,Z):6.3f}")
J0 = B.J0(PD, AE, Z); Js = np.linspace(0.3, J0-0.01, 2000); e = [B.eta0(j, PD, AE, Z) for j in Js]; im = int(np.argmax(e))
P(f"  J0 {J0:.3f} (A4 1,33)  eta0 max {e[im]:.3f} a J {Js[im]:.3f} (A4 0,711 a 1,06)")
P("  Sensibilidad: eta0(J 0,935) segun P/D y Ae/A0")
for pd in (1.0, 1.15, 1.28, 1.40): P(f"    P/D {pd:4.2f}: " + "  ".join(f"Ae/A0 {a:.2f}: {B.eta0(0.935,pd,a,5):.3f}" for a in (0.60, 0.75, 0.95, 1.05)))
P("  Rango F45/F51: Z 2-7, Ae/A0 0,30-1,05, P/D 0,5-1,4 -> OK; R2/n del ajuste de Oosterveld: NO informado por F45/F51. Puntos de control = 3 (P/D 1,0, Ae/A0 <= 0,75): NO validan P/D 1,28 / Ae/A0 0,95 (interpolacion nominal, orden de magnitud)")
# Punto de diseno: T 23,72 kN por helice, D 0,90, n 770 rpm, V 21 kn, w 0
rho = 1025.0; D = 0.90; V = 21*0.514444
for T, w, nm in ((23.72e3, 0.0, "servicio severo, w 0"), (19.8e3, 0.0, "prueba calma, w 0"), (22.7e3, 0.0, "servicio +15 %, w 0")):
    g = lambda n: B.kt(V*(1-w)/(n*D), PD, AE, Z)*rho*n**2*D**4 - T
    n = brentq(g, 8.0, 20.0); J = V*(1-w)/(n*D); k1 = B.kt(J, PD, AE, Z); k2 = B.kq(J, PD, AE, Z)
    P(f"  {nm}: n {n*60:.0f} rpm  J {J:.3f}  KT {k1:.4f}  10KQ {10*k2:.4f}  eta0 {B.eta0(J,PD,AE,Z):.4f}  Q {k2*rho*n**2*D**5/1e3:.3f} kN.m  P_open {2*np.pi*n*k2*rho*n**2*D**5/1e3:.1f} kW")
P("\n== Cavitacion Keller (F52): (Ae/A0)min = K + (1,3+0,3 Z) T / ((p0-pv) D^2) ==")
pv = 2339.0; pa = 101325.0
for h, nm in ((0.656, "21 kn dinamica [EST A3]"), (0.829, "C1 estatica"), (0.701, "C7 estatica")):
    for T in (19.8e3, 22.7e3, 23.7e3):
        s = []
        for K in (0.0, 0.2):
            s.append(K + (1.3+0.3*5)*T/((pa+rho*9.80665*h-pv)*D**2))
        P(f"  h_eje {h:.3f} ({nm}), T {T/1e3:.1f} kN: K 0: {s[0]:.3f}  K 0,2: {s[1]:.3f}   (Z4: {0+(1.3+1.2)*T/((pa+rho*9.80665*h-pv)*D**2):.3f}-{0.2+(1.3+1.2)*T/((pa+rho*9.80665*h-pv)*D**2):.3f})")
T = 23.7e3 + 0  # sucio
P(f"  ITU (Z5, T 22,9 kN, D 1,0, h 1,0): K 0: {0+(2.8)*22.9e3/((pa+rho*9.80665*1.0-pv)*1.0):.3f} (ITU 0,591); K 0,2: {0.2+(2.8)*22.9e3/((pa+rho*9.80665*1.0-pv)):.3f}")
P(f"  sigma(0,7R) a 770 rpm: V_R^2 = V^2 + (0,7 pi n D)^2 ; sigma = (p0-pv)/(0,5 rho V_R^2)")
n = 770/60; VR2 = V**2 + (0.7*np.pi*n*D)**2
for h in (0.656, 0.829): P(f"    h {h}: sigma0,7R {(pa+rho*9.80665*h-pv)/(0.5*rho*VR2):.3f}  (A4 0,270)")
P(f"  V punta {np.pi*n*D:.1f} m/s (A4 36,3); sigma punta = {(pa+rho*9.80665*0.656-pv)/(0.5*rho*(V**2+(np.pi*n*D)**2)):.3f} (A4 0,145)")
open(os.path.join(H, "salida", "c2_v02_serieB.txt"), "w").write("\n".join(out)+"\n")
