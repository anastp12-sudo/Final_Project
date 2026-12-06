"""A3-159..: revision independiente de A4-125..132 (serie B, cavitacion, helice B5-95, puente de MCR 906 -> 1174 kW).
Implementacion PROPIA de la serie B (lee solo el CSV de F51; no importa codigo de A4). Reproducir: python3 -I c2_159_revision_a4_125_132.py
Todo es referencia/orden de magnitud: la serie B es ajuste de Oosterveld sobre ensayos de modelo (R2 no informado [NV]); w,t,eta_R del NPL son lecturas graficas."""
import csv, os, numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(H, "..", "..", "fuentes", "F51_Wageningen_B_coeficientes_KT_KQ.csv")
rows = list(csv.DictReader(open(CSV)))
def arr(k): return np.array([[float(r[c]) for c in ("C","s_J","t_PD","u_AeAo","v_Z")] for r in rows if r["coef"]==k])
CT, CQ = arr("KT"), arr("KQ")
def K(C, J, PD, AE, Z): return float(np.sum(C[:,0]*J**C[:,1]*PD**C[:,2]*AE**C[:,3]*Z**C[:,4]))
KT = lambda J,PD,AE,Z: K(CT,J,PD,AE,Z); KQ = lambda J,PD,AE,Z: K(CQ,J,PD,AE,Z)
eta0 = lambda J,PD,AE,Z: J*KT(J,PD,AE,Z)/(2*np.pi*KQ(J,PD,AE,Z))
RHO, KN, G = 1025.0, 0.514444, 9.80665
out = []
def P(s=""): print(s); out.append(s)
P("=== 1. Validacion de mi implementacion (n terminos KT/KQ: %d/%d) ===" % (len(CT), len(CQ)))
P("F51 B4-55 P/D1 J0,5: KT %.4f 10KQ %.4f eta0 %.4f (F51 0,265/0,418/0,505)" % (KT(.5,1,.55,4), 10*KQ(.5,1,.55,4), eta0(.5,1,.55,4)))
j2 = brentq(lambda J: KT(J,1,.75,5)/J**2-.544, .2, 1.); j4 = brentq(lambda J: KT(J,1,.75,5)/J**4-.544, .2, 1.)
P("MIT B5-75 P/D1: KT/J2=0,544 -> J %.3f eta0 %.3f (0,64/0,61); KT/J4=0,544 -> J %.3f eta0 %.3f (0,74/0,67)" % (j2, eta0(j2,1,.75,5), j4, eta0(j4,1,.75,5)))
P("Validacion = 2 puntos MIT + 1 de F51 (n=3, todos con P/D 1,0, Ae/A0 <= 0,75): NO prueban la region P/D 1,28 / Ae/A0 0,95 (extrapolacion del polinomio dentro del rango nominal).")
P("\n=== 2. Region de uso: P/D 1,28, Z5, Ae/A0 0,95. Comportamiento del polinomio (suavidad, monotonia) ===")
P("Ae/A0 (Z5, P/D 1,279, J 0,935): " + "  ".join("%.2f: KT %.3f 10KQ %.3f eta0 %.3f" % (a, KT(.935,1.279,a,5), 10*KQ(.935,1.279,a,5), eta0(.935,1.279,a,5)) for a in (.60,.75,.90,.95,1.05)))
P("P/D (Z5, Ae 0,95, J 0,935): " + "  ".join("%.2f: KT %.3f eta0 %.3f" % (p, KT(.935,p,.95,5), eta0(.935,p,.95,5)) for p in (1.0,1.15,1.279,1.4)))
J0 = brentq(lambda J: KT(J,1.279,.95,5), .5, 1.6)
Js = np.linspace(.3, J0-.01, 400); e = [eta0(j,1.279,.95,5) for j in Js]; jm = Js[int(np.argmax(e))]
P("B5-95 P/D 1,279: J0 = %.3f; eta0 max = %.3f en J %.3f; eta0(J 0,935) = %.3f" % (J0, max(e), jm, eta0(.935,1.279,.95,5)))
# Ae/A0 sobre la serie: Z5 se ensayo con 0,45/0,60/0,75/0,90?/1,05: el polinomio interpola
P("Efecto del area: eta0 B5-75 vs B5-95 (P/D 1,279, mismo J 0,935): %.3f vs %.3f (la serie pierde ~%.1f puntos por area; consistente con la tendencia conocida de mayor friccion en hojas anchas)" % (eta0(.935,1.279,.75,5), eta0(.935,1.279,.95,5), 100*(eta0(.935,1.279,.75,5)-eta0(.935,1.279,.95,5))))
P("\n=== 3. Punto de diseno (servicio severo, caso M de A4: w 0, t 0,026, eta_R 0,95) ===")
D, V, w, t = 0.90, 21*KN, 0.0, 0.026
Rsev = 38.53*1.15 + 1.9   # kN (R_tot calma 21 kn, +15 % mar, +1,9 kN sucio) A4-128
T = Rsev*1e3/2/(1-t)
n = 770/60.; J = V*(1-w)/(n*D)
pd_ = brentq(lambda p: KT(J,p,.95,5)*RHO*n*n*D**4 - T, .6, 1.4)
kt, kq = KT(J,pd_,.95,5), KQ(J,pd_,.95,5)
Q = kq*RHO*n*n*D**5; PD_ = 2*np.pi*n*Q
P("T/helice %.2f kN (A4: 23,7); J %.3f; P/D que da ese empuje a 770 rpm = %.3f (A4 1,279); KT %.4f 10KQ %.4f eta0 %.3f" % (T/1e3, J, pd_, kt, 10*kq, J*kt/(2*np.pi*kq)))
P("Q0 %.0f N.m; P_D(eta_R 0,95) %.1f kW; P_B(eta_M 0,951) %.1f kW (A4: 430,5)" % (Q, PD_/.95/1e3, PD_/.95/.951/1e3))
Vtip = np.pi*n*D; P("Velocidad de punta %.1f m/s; Re0,75 = %.1e (>= 2e6 OK)" % (Vtip, 2.073*.95*D/5*np.sqrt(V**2+(.75*np.pi*n*D)**2)/1.1883e-6))
P("Carga: KT/J2 = %.3f ; tau_T (T/(0.5 rho A_D V^2)): CTh = %.2f" % (kt/J**2, T/(.5*RHO*np.pi/4*D**2*V**2)))
P("\n=== 4. Keller (F52) con mis numeros ===")
Tsv = 38.53*1.15e3/2/(1-t)
def keller(T, D, Z, h, Kc, pv=2339.): p0 = 101325+RHO*G*h; return Kc+(1.3+.3*Z)*T/((p0-pv)*D**2)
for h, nm in ((0.656, "21 kn dinamica"), (0.701, "C7 estatica"), (0.829, "C1")):
    P("h %.3f (%s): Ae/A0min Z5 (T servicio 22,7 kN) K0 %.3f K0,2 %.3f ; (T severo 23,7 kN) K0 %.3f K0,2 %.3f ; Z4 K0,2 %.3f" % (h, nm, keller(Tsv,D,5,h,0), keller(Tsv,D,5,h,.2), keller(T,D,5,h,0), keller(T,D,5,h,.2), keller(Tsv,D,4,h,.2)))
P("-> Reproduce A4-126 (0,74-0,94). Keller es formula de proyecto de fuente secundaria (F52, sin R2/n; error tipico decenas de pct): Ae/A0 0,95 = orden de magnitud con cota 1,05 de la serie: sin holgura de 2.o criterio. Margen hasta 1,05: +%.0f pct." % (100*(1.05/.95-1)))
P("sigma(0,7R) = (p0-pv)/(0,5 rho (V^2+(0,7 pi n D)^2)): %.3f (A4: 0,27)" % ((101325+RHO*G*.656-2339)/(.5*RHO*(V**2+(.7*np.pi*n*D)**2))))
P("\n=== 5. Puente de MCR: A4 906 kW -> A3-155 1 174 kW (termino a termino) ===")
etaM, mg = 0.951, 1.15/0.90
def mcr(PE, e0, Pp, em=etaM, m=mg): return PE/(e0*Pp*em)*m
PE_A4, PE_A3 = 416.0, 429.0
# A4 reproducido con la cadena de A3 (prueba, calma, limpio, eta0 prueba 0,672 N/M: 0,672; P 0,925)
a = 2*351.9/.9     # A4 prueba/0,90
b = 2*430.5/.95    # A4 servicio severo/0,95 (gobierna)
P("A4: prueba 2x351,9/0,90 = %.0f ; severo 2x430,5/0,95 = %.0f kW (gobierna) -> 906" % (a, b))
c1 = mcr(PE_A4, .672, .925); P("Cadena A3 con datos A4 (PE 416, eta0 0,672 prueba incl. psi, P 0,925, eta_M 0,951, 1,15/0,90): %.0f kW (-> verifica que el margen 1,15/0,90 = 1,278 ~ severo/0,95 = 1,287: diferencia %.1f %%)" % (c1, 100*(b/c1-1)))
c2 = mcr(PE_A3, .672, .925); P("(1) R +3,1 %% por motor real (PE 416 -> 429): %.0f kW  (+%.0f)" % (c2, c2-c1))
c3 = mcr(PE_A3, .672, .850); P("(2) P 0,925 -> 0,85 (A3-154): %.0f kW  (+%.0f)" % (c3, c3-c2))
c4 = mcr(PE_A3, .580, .850); P("(3) eta0 0,672 -> 0,58 (C0): %.0f kW  (+%.0f)  [A3-155: 1 174]" % (c4, c4-c3))
P("Descomposicion en razon: PE %.3f x P %.3f x eta0 %.3f x margen %.3f = %.3f ; 1174/906 = %.3f" % (PE_A3/PE_A4, .925/.85, .672/.58, c1/b, PE_A3/PE_A4*(.925/.85)*(.672/.58)*(c1/b), 1174/906))
P("-> Dominan eta0 (+%.0f kW, %.0f %% de la diferencia) y P (+%.0f kW). Hay ademas un problema de definicion: el 0,58 de C0 es eta_D CONSERVADOR con P=1 (A4-22/A3: 'objetivo 0,62'); multiplicarlo por P 0,85 da eta_D = 0,493 vs 0,622 de A4 (prueba, caso M)." % (c4-c3, 100*(c4-c3)/(c4-c1), c3-c2))
P("eta_D (=eta0 x eta_H x eta_R): A4 caso M %.3f ; N %.3f ; C0 0,58 ; A3-155 %.3f" % (.672*.925, .674*.887, .58*.85))
P("\n=== 6. Banda de MCR total (PE 429 kW motor real; eta_M 0,951; margen 1,15/0,90) ===")
P("eta0\\P   " + "  ".join("%.3f" % p for p in (.85,.885,.925)))
for e0 in (.58,.62,.64,.672):
    P("%.3f     " % e0 + "  ".join("%5.0f" % mcr(PE_A3, e0, p) for p in (.85,.885,.925)))
P("Instaladas 2x551 = 1 102 ; 2x516 = 1 032. Cobertura: cubre si MCR <= 1 102 (0 % de reserva).")
P("Intermedio prudente: eta0 0,62 (= 0,672 x 0,92, banda baja de A4 incl. escala/ventilacion) y P 0,885 (N de A4, promedio de 0,85 y 0,925): MCR = %.0f kW (reserva %.0f %% sobre 1 102)" % (mcr(PE_A3,.62,.885), 100*(1102/mcr(PE_A3,.62,.885)-1)))
P("Con 516 kW continuo: 1 032 kW -> %s" % ("cubre" if 1032 >= mcr(PE_A3,.62,.885) else "NO cubre el intermedio (%.0f)" % mcr(PE_A3,.62,.885)))
P("\n=== 7. Ventilacion/cobertura (A3-149) ===")
for cob, nm in ((.383,"C1 est."),(.255,"C7 est."),(.21,"21 kn din.")):
    P("cobertura punta %s: %.3f m = %.2f D" % (nm, cob, cob/D))
P("Gerr [NV] 0,5 D deseable; ninguna condicion llega a 0,5 D (maximo 0,43 D estatica C1): ventilacion creible en cabeceo. Perdida de empuje por ventilacion parcial: sin fuente verificada [NV].")
open(os.path.join(H, "salida_c2", "c2_159_revision_a4.txt"), "w").write("\n".join(out))
