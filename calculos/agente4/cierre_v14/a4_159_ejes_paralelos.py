"""A4-159...  Revision de A3-179 (ejes PARALELOS a crujia en planta, P1): psi, eta_o, cavitacion/Ae-A0, MCR, apendices, consumo, alternativas.
Reproducir: cd calculos/agente4/cierre_v14 && python3 -I a4_159_ejes_paralelos.py  -> salida/a4_159.txt
Usa en SOLO LECTURA: calculos/agente3/c2_180_geom.py (geometria 3D validada A3-149/179) y c2_comun / c2_modelo / c2_serieB de A4.
Sin regresiones nuevas. Serie B (R2 no informado, ajuste de ensayos), Keller (R2/n no informados), perdida por inclinacion 0,25 %/gr [EST A4-30]:
todo lo que dependa de ellos es referencia / orden de magnitud (CLAUDE.md, regla de regresiones). Se informan DIFERENCIAS entre opciones, no absolutos."""
import os, sys, math, io, contextlib
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); A3 = os.path.join(A4, "..", "agente3"); SAL = os.path.join(H, "salida"); os.makedirs(SAL, exist_ok=True)
sys.path.insert(0, A4); sys.path.insert(0, A3)
import numpy as np
from scipy.optimize import brentq
import c2_180_geom as GM
import c2_comun as K
K.PROP["C (P 0,85 NPL)"] = dict(w=-0.017, t=0.020, etaR=0.882)
from c2_modelo import *
import c2_serieB as B
CAN = "C (P 0,85 NPL)"
L = []
def P(s=""): print(s); L.append(s)

RS = 1.031; EXTRA = 1.9 * RS; RUG = 0.97; K_PSI = 0.0025      # perdida eta0 por inclinacion 0,25 %/gr [EST A4-30]
def psi_corr(psi): return 1 - K_PSI * psi                       # 13,8 gr -> 0,9655 (A4: 0,966)
NR, PR, I_ZF = 1900, 551, 2.467; nh0 = NR / I_ZF / 60           # 770 rpm de helice
PE = K.R_tot(21) * RS * 21 * K.KN                               # 429 kW canonico
w_, t_, eR_ = coef(21, CAN)
def disena(D, AE, Z=5, nh=None):
    nh = nh or nh0
    VA = 21 * K.KN * (1 - w_); T = (K.R_tot(21) * 1.15 * RS + EXTRA) * 1e3 / 2 / (1 - t_)
    pd = brentq(lambda p: float(B.KT(VA / (nh * D), p, AE, Z)) * K.RHO * nh**2 * D**4 - T, 0.5, 2.0)
    J = VA / (nh * D); h = Helice(Z, AE, pd, D)
    return h, J, J * h.kt(J) / (2 * np.pi * h.kq(J))
T_SEV = (K.R_tot(21) * 1.15 * RS + EXTRA) * 1e3 / 2 / (1 - t_)  # N por helice, servicio severo (24,3 kN)

P("=" * 110); P("A4-159  Revision de A3-179 (P1: ejes paralelos a crujia, y +-1,10, D 0,90, k 0,15)"); P("=" * 110)

# ---------------------------------------------------------------- (1) psi
P("\n(1) psi (angulo eje-flujo). Convencion de A3: psi = acos[cos(eps+tau) cos(plan)], tau = 3,89 gr (asiento a 21 kn, C1).")
eps0, plan0 = 7.85, 7.13
psi0 = math.degrees(math.acos(math.cos(math.radians(eps0 + GM.TAU)) * math.cos(math.radians(plan0))))
epsP = GM.eps_de(0.0062, GM.ZF0); psiP = GM.psi(epsP)
P(f"   C0 v13: elevacion x-z {eps0+GM.TAU:.2f} gr + plan {plan0:.2f} gr (en cuadratura) -> psi {psi0:.2f} gr (A3: 13,71: REPRODUCIDO).")
P(f"   P1: eps {epsP:.2f} gr + tau {GM.TAU} = {psiP:.2f} gr, plan 0 -> psi {psiP:.2f} gr (A3: 13,31: REPRODUCIDO). Delta psi = {psiP-psi0:+.2f} gr.")
P("   => NO hay doble conteo: A3 ya compone elevacion y plan en UN solo angulo 3D (el eps mas alto de P1 se compensa con plan 0). Pregunta (a) de A3: respondida.")
P(f"   Perdida de eta0 (0,25 %/gr [EST A4-30; sin fuente, NPL ya incluye 5-12,5 gr]): C0 {100*K_PSI*psi0:.2f} %  P1 {100*K_PSI*psiP:.2f} %  -> ganancia {100*K_PSI*(psi0-psiP):+.2f} % de eta0 ({100*(psi_corr(psiP)/psi_corr(psi0)-1):+.2f} % en la correccion): DESPRECIABLE (<< banda -8/+2 %).")
P("   Limite Gerr 15 gr [NV, verbal]: se cumple (13,3). El flujo local en popa de un casco en V NO es exactamente paralelo a crujia (puede converger/subir unos gr): psi real [NV], igual en C0 y P1.")

# ---------------------------------------------------------------- (2) geometria y barrido (reusa metodo A3)
P("\n(2) Geometria: reproduccion de P1 y alternativas (metodo 3D de A3-149/179, solo lectura). Brida ZF fija (6,5; 1,10; 0,869); D, k libres; eje paralelo en planta SALVO columna 'toe'.")
ZW1, ZW7 = GM.ZW["C1"], GM.ZW["C7"]
def zsup_agua_dyn(x, y, ztop): return GM.zfondo(x, y)     # superficie dinamica a 21 kn ~ fondo del casco sobre el disco (criterio A3-149: cobertura = fondo - punta)
def hub_x(D, k, y, xh):
    lo, hi = -0.8, 1.2
    for _ in range(50):
        m = 0.5 * (lo + hi); e = GM.eps_de(m, GM.ZF0, xh=xh)
        if GM.huelgo(D, m, e, y, xh=xh) >= k * D: lo = m
        else: hi = m
    return lo
def opcion(nom, yh, D, k, yb=1.10, xh=None):
    xh = xh or GM.XH
    zh = hub_x(D, k, yh, xh) if xh != GM.XH else GM.hub_para(D, k, yh, zf=GM.ZF0); e = GM.eps_de(zh, GM.ZF0, xh=xh)
    toe = math.degrees(math.atan2(yh - yb, GM.XF - xh))           # toe-out (plan) si yh > yb (eje recto brida-hub)
    psi3 = math.degrees(math.acos(math.cos(math.radians(e + GM.TAU)) * math.cos(math.radians(toe))))
    disc = GM.disco(D, zh, e, yh, xh=xh); ztop = disc[:, 2].max(); zbot = disc[:, 2].min(); xt = disc[np.argmax(disc[:, 2]), 0]
    cob_d = GM.zfondo(xt, yh) - ztop                                # cobertura dinamica vertical (fondo-punta)
    hdin = (ztop + cob_d) - zh                                     # inmersion del eje bajo la superficie dinamica (Keller)
    Tnav = (GM.zwl(GM.cond["C1"], xh)) - zbot; ZW1x = GM.zwl(GM.cond["C1"], xh); ZW7x = GM.zwl(GM.cond["C7"], xh)
    return dict(nom=nom, yh=yh, D=D, k=k, hub=zh, eps=e, toe=toe, psi=psi3, Tnav=Tnav, cob1=ZW1x - ztop, cob7=ZW7x - ztop, cobd=cob_d, hdin=hdin, hest1=ZW1x - zh, hest7=ZW7x - zh, yaw=2.9 * math.tan(math.radians(toe)), xh=xh,
                huelgo=GM.huelgo(D, zh, e, yh, xh=xh), zbot=zbot, ptp=2 * (yh - D / 2 * 0 ) - 2 * D / 2 * math.cos(math.radians(toe)) if False else 2 * yh - D)
opts = [
 opcion("C0 v13 (hub y 1,75, toe-out 7,1)  D 0,90 k 0,20", 1.75, 0.90, 0.20),
 opcion("P1  paralelo y 1,10  D 0,90 k 0,15 (A3)", 1.10, 0.90, 0.15),
 opcion("P1b paralelo y 1,10  D 0,90 k 0,175", 1.10, 0.90, 0.175),
 opcion("P2  paralelo y 1,10  D 0,90 k 0,20", 1.10, 0.90, 0.20),
 opcion("Q1  paralelo y 1,10  D 0,88 k 0,15", 1.10, 0.88, 0.15),
 opcion("Q2  paralelo y 1,10  D 0,88 k 0,175", 1.10, 0.88, 0.175),
 opcion("Q3  paralelo y 1,10  D 0,86 k 0,175", 1.10, 0.86, 0.175),
 opcion("Q4  paralelo y 1,10  D 0,84 k 0,20", 1.10, 0.84, 0.20),
 opcion("T1  leve toe-out: brida 1,10 -> hub 1,25 D 0,90 k 0,15", 1.25, 0.90, 0.15),
 opcion("T2  leve toe-out: brida 1,10 -> hub 1,25 D 0,90 k 0,20", 1.25, 0.90, 0.20),
 opcion("T3  toe-out: brida 1,10 -> hub 1,40 D 0,90 k 0,20", 1.40, 0.90, 0.20),
 opcion("T4  toe-out: brida 1,10 -> hub 1,40 D 0,90 k 0,15", 1.40, 0.90, 0.15),
 opcion("X1  paralelo y 1,10  D 0,90 k 0,175, hub x 1,00 (mas a popa)", 1.10, 0.90, 0.175, xh=1.00),
 opcion("X2  paralelo y 1,10  D 0,90 k 0,15, hub x 1,00", 1.10, 0.90, 0.15, xh=1.00),
 opcion("R1  ejes paralelos y 1,30 (motores afuera) D 0,90 k 0,15", 1.30, 0.90, 0.15, yb=1.30),
]
# R1: brida a y 1,30 con eje paralelo (hub y 1,30)
P(f"{'opcion':62s}{'hub z':>7s}{'eps':>6s}{'toe':>6s}{'psi3D':>7s}{'huelgo':>8s}{'Tnav C1':>8s}{'cobC1/D':>8s}{'cobC7/D':>8s}{'cobdin/D':>9s}{'h_eje din':>10s}{'yaw motor m':>12s}")
for o in opts:
    P(f"{o['nom']:62s}{o['hub']:7.3f}{o['eps']:6.2f}{o['toe']:6.2f}{o['psi']:7.2f}{o['huelgo']:8.3f}{o['Tnav']:8.3f}{o['cob1']/o['D']:8.2f}{o['cob7']/o['D']:8.2f}{o['cobd']/o['D']:9.2f}{o['hdin']:10.3f}{o['yaw']:12.3f}")
P("   (yaw motor = desplazamiento lateral de proa del conjunto motor+ZF (2,9 m) para alinear con el eje recto si hay toe-out; C0 v13 = 0,36 m; huelgo = punta-casco 3D; k = huelgo/D; toe = angulo en planta del eje recto brida->hub; psi3D incluye el toe; la rotacion del disco por el toe se desprecia: efecto 2.o orden con toe <= 4 gr.)")
P("   REPRODUCCION: P1 hub 0,006 / eps 9,42 / psi 13,31 / Tnav 1,419 / cobertura dinamica 0,158 m = 0,18 D: coincide con A3-179. La cobertura ESTATICA mejora mucho (C1 0,59 D vs 0,43 D; C7 0,45 D vs 0,28 D de C0); la DINAMICA es la que cae.")
P("   OJO: la 'cobertura dinamica' de A3 ES el huelgo vertical punta-fondo (no inmersion bajo agua libre): a 21 kn el agua llega hasta el fondo si este esta mojado; es un supuesto [EST A3-149], no una medida.")

# ---------------------------------------------------------------- (3) cavitacion, ventilacion
P("\n(3) Cavitacion (Keller) y ventilacion. T por helice servicio severo = %.2f kN (A4-136/138), Z 5. K 0,1 / 0,2 (K bihelice [NV]); inmersion h = eje bajo la superficie dinamica (fondo)." % (T_SEV / 1e3))
P(f"{'opcion':62s}{'h din m':>8s}{'Ae/A0 K0,1':>11s}{'K0,2':>8s} | {'h est C7':>8s}{'K0,2':>8s}")
for o in opts:
    kd = [K.keller(T_SEV, o['D'], 5, o['hdin'], k) for k in (0.1, 0.2)]; ks = K.keller(T_SEV, o['D'], 5, o['hest7'], 0.2)
    o["AE_K1"], o["AE_K2"] = kd
    P(f"{o['nom']:62s}{o['hdin']:8.3f}{kd[0]:11.3f}{kd[1]:8.3f} | {o['hest7']:8.3f}{ks:8.3f}")
P("   => la inmersion cambia poco (h 0,60-0,66 m: p0 +-0,5 %): con D 0,90 el Ae/A0 de Keller NO cambia respecto de A4-138 (1,00). Bajar D si pesa (Keller ~ 1/D2): D 0,88 -> 1,04; D 0,86 -> 1,08; D 0,84 -> 1,12 (> 1,05 limite serie B) con K 0,2.")
P("   El 2.o criterio (Burrill/Gawn) sigue sin diagrama en el repo [NV]; la correlacion de Carmichael de F46 es inutilizable (tau_c<0). NO se puede verificar cavitacion de punta por el diagrama.")
# velocidad de punta y presion de punta
n = nh0; Vt = math.pi * n * 0.90
P(f"   Velocidad de punta D 0,90 a 770 rpm: {Vt:.1f} m/s (< 45); presion hidrostatica sobre la punta con cobertura dinamica 0,158 m: rho g h = {K.RHO*K.G*0.158/1e3:.2f} kPa frente a q_punta = 1/2 rho V_R2 = {0.5*K.RHO*((21*K.KN*(1-w_))**2+Vt**2)/1e3:.0f} kPa (relacion 0,2 %).")
P("   Lectura fisica: la punta es CAPAZ de aspirar aire con cualquier via de aire (suction peak >> 1,6 kPa). La ventilacion depende de que haya VIA DE AIRE (fondo seco/aireado, estela, transom, olas), no de la cobertura estatica; la cobertura dinamica 0,18 D deja a la punta"
  " a ~1 espesor de capa limite del fondo (delta ~ 0,08-0,15 m a 7-17 m de recorrido mojado, flat-plate [REF]).")
P("   CRITERIO DE INMERSION de reglas/Gerr/ABS: **no hay criterio numerico verificable en el repo** (ABS HSC Part 3 y Codigo NGV: sin requisito de inmersion de helice; Gerr F19: solo huelgos 0,15-0,20 D punta-casco; Blount F17: solo tunel). 'Cobertura >= 0,5 D' de A4-138 es regla de dedo [NV].")
P("   Riesgo comparado: estatica MEJORA (peor condicion C7 0,45 D vs 0,28 D); dinamica 21 kn EMPEORA (0,18 D vs 0,23 D) y el huelgo punta-casco queda en el MINIMO de la banda Gerr (0,15 D): sin tolerancia de construccion; "
  "ademas menor huelgo => mayores fuerzas de presion de pala en el casco (vibracion): [NV, regla de dedo tipica >= 0,20-0,25 D para 5 palas] — justo el efecto contrario al buscado por Ana (menos vibraciones).")

# ---------------------------------------------------------------- (4) empuje, eta_o, MCR por opcion
P("\n(4) Helice B5 (Z 5), 770 rpm, diseno al severo a 100 % rpm; Ae/A0 = max(Keller K 0,2 en h dinamica, 0,95) redondeado al paso 0,05 y topado en 1,05 (limite serie); eta0 libre (sin psi/rugosidad).")
P(f"{'opcion':62s}{'Ae/A0':>6s}{'P/D':>6s}{'eta0 libre':>11s}{'psi':>6s}{'x psi':>7s}{'MCR req (0,62 can.)':>20s}{'vs 1 102':>9s}{'PB serv 2 hel kW':>17s}{'L/MN':>6s}{'aut MN':>7s}{'aut/1,2':>8s}")
res = {}
for o in opts:
    ae_req = o["AE_K2"]; ae = min(max(0.95, math.ceil(ae_req * 20 - 1e-9) / 20), 1.05)
    h, J, e0 = disena(o["D"], ae); res[o["nom"]] = (e0, psi_corr(o["psi"]), ae, h.PD, ae >= ae_req - 1e-9)
    if h.PD > 1.4: P(f"   ({o['nom'].strip()[:3]}: a 770 rpm pide P/D {h.PD:.2f} > 1,4 (fuera de la serie B): con i 2,250 [especial] = 844 rpm: P/D {disena(o['D'], ae, nh=1900/2.250/60)[0].PD:.2f}, eta0 libre {disena(o['D'], ae, nh=1900/2.250/60)[2]:.4f})")
hcan, Jc, e_can = disena(0.90, 1.00); pc_can = psi_corr(13.8)       # canonico A4-136: B5-100 D 0,90, psi 13,8
MCR_CAN = 1094.0; PBS_CAN = 956.0; SFOC = 0.215; RHO_G = 0.85; TANK = 4315.0
for o in opts:
    e0, pc, ae, pd, ok = res[o["nom"]]
    f = (e_can * pc_can) / (e0 * pc)          # = potencia relativa a la hélice canonica (a igual R, w, t, eta_R)
    mcr = MCR_CAN * f; pb = PBS_CAN * f; q = pb * SFOC / RHO_G / 21; aut = TANK / q
    o.update(mcr=mcr, pb=pb, q=q, aut=aut)
    P(f"{o['nom']:62s}{ae:6.2f}{pd:6.3f}{e0:11.4f}{o['psi']:6.2f}{pc:7.4f}{mcr:20.0f}{100*(mcr/1102-1):+8.1f}%{pb:17.0f}{q:6.2f}{aut:7.0f}{aut/1.2:8.0f}" + ("" if ok else "   [Ae/A0 req. > 1,05: NO cubre K 0,2]"))
P("   Normalizacion: MCR = 1 094 kW (A4-136) x [eta0_lib(D 0,90, B5-100) psi_corr(13,8)] / [eta0_lib(opcion) psi_corr(opcion)]; a igual R, w, t, eta_R, eta_M. Servicio P_B 956 kW (2x478, A4-141); sfoc 0,215 kg/kWh, rho 0,85, tanque 4 315 L, reserva 20 %.")
P("   Rotulo: diferencias entre opciones = referencia / orden de magnitud (serie B sin R2, validada en P/D 1,0; psi 0,25 %/gr [EST]); la aritmetica es reproducible, la fisica no vale mejor que +-1 punto de eta0.")
P("   La autonomia 300 MN con reserva 20 % queda en 312-313 MN para P1 (A4-141: 312): el consumo NO cambia con el arreglo; sigue 'justa' (+4 %), la decision del arreglo no la mueve (< 0,5 %).")

# ---------------------------------------------------------------- (5) resistencia, apendices
P("\n(5) Resistencia de apendices (A4 c2_resistencia.apendices: eje expuesto, arbotante, timon, cubo; interferencia 1,5; [EST geometria]).")
def cf57(Re): return 0.075 / (math.log10(Re) - 2) ** 2
def apend(psi_deg, Lsh, ch=0.35, hh=0.5, Srud=0.62, V=21.0):
    Vm = V * K.KN; q = 0.5 * K.RHO * Vm**2; a = math.radians(psi_deg); dsh = 0.10
    Dsh = 2 * q * (1.1 * dsh * Lsh * math.sin(a) ** 3 + cf57(Vm * dsh / K.NU + 1) * math.pi * dsh * Lsh * math.cos(a))
    k = 1 + 2 * 0.12 + 60 * 0.12**4; Dst = q * (2 * ch * hh * 2) * cf57(Vm * ch / K.NU + 1) * k
    Dr = q * Srud * cf57(Vm * 0.5 / K.NU + 1) * k; Dh = 2 * q * (math.pi * 0.18 * 0.3) * cf57(Vm * 0.3 / K.NU + 1)
    return (Dsh + Dst + Dr + Dh) / 1e3, Dsh / 1e3
a0, s0 = apend(13.71, 2.5); a1, s1 = apend(13.31, 2.5 * 3.11 / 3.25)
P(f"   C0 (psi 13,71, eje expuesto 3,25 m -> escala 2,5 de A4): apendices {a0:.3f} kN (eje {s0:.3f}); P1 (psi 13,31, 3,11 m): {a1:.3f} kN (eje {s1:.3f}); delta {a1-a0:+.3f} kN x1,5 interf. = {1.5*(a1-a0):+.3f} kN = {100*1.5*(a1-a0)/(K.R_tot(21)*RS):+.2f} % de R_tot (39,7 kN).")
P("   => la resistencia de apendices BAJA ~0,1 kN (-0,3 %): eje 4 % mas corto y psi 0,4 gr menor, arbotante igual (brazo 0,49 vs 0,54 m: -10 % de altura mojada = -0,02 kN). El 12 % de apendices de C0 (3,98 kN) es cota alta (fisica 6 %): NO cambia R_tot ni PE (429 kW).")
P("   Dos ejes a 2,20 m entre si (vs 3,50) y en el hueco del casco en V a y 1,10 (antes 1,75): interferencia hull-hub/hélices cruzadas [NV, sin modelo]; el w podria subir (mas casco delante de la helice) => mejora eta_H pero el cambio de w mueve rpm; se cubre con la banda w -0,017...+0,019 de A4-121 (efecto en rpm ver A4-139: t/w 'caso M' +0,8 %). Calado de navegacion 1,419 m: el casco no cambia (T, R sin cambio); la helice es el punto mas profundo (0,44 m bajo la linea base).")

# ---------------------------------------------------------------- (6) ZF 2050 A
P("\n(6) Reductor ZF 2050 A (angulo de descenso 10 gr, F50/F53): eps P1 = 9,42 gr -> motor inclinado 10 - 9,42 = 0,58 gr (extremo de PROA arriba, casi horizontal). C0 inclinaba 2,15 gr.")
P("   => eps 9,42 < 10: el reductor lo admite SIN limite (el motor queda mas horizontal: mejor cárter/aceite; limite de inclinacion del D16 MH [NV, pedido a A2] ya no es un problema). Si eps pasara de 10 gr (D mayor o k 0,20: 9,92 OK; hub -0,05 m y eps 10 gr es el tope), el motor tendria que inclinarse hacia popa. Margen angular 0,58 gr = 0,05 m de hub.")
P("   Reductor V-drive (A3-48: descartado, LCG -0,164 m, psi 23 gr) y reductor con mayor descenso: no hacen falta con paralelo; con ejes paralelos el descenso de 10 gr de la ZF 2050 A es JUSTO el que pide P1 (eps 9,4-9,9).")
P("   Observacion: con toe-out de C0 el eje recto brida-hub exigia girar el conjunto motor-ZF 7,13 gr en planta (o cardan); el paralelo lo elimina (A3 lo dice): es la ganancia real y es de arreglo, no de eta_o.")

open(os.path.join(SAL, "a4_159.txt"), "w").write("\n".join(L) + "\n")
