"""A3-165..: revision independiente del CIERRE C2 de A4 (A4-136...141) y A7 C2-V01..21; propuesta C0 v14 (NO aplicada).
Reproducir: cd calculos/agente3 && python3 -I c2_165_revision_cierre_a4.py -> salida_c2/c2_165_revision_cierre.txt
Implementacion propia: serie B desde CSV de F51 (reuso de c2_159), Keller (F46/F52), UR M68 reconstruida (F54), hidrostatica con casco.py + items de C1 (solo lectura).
Regresiones: serie B (R2 no informado, validada n=3 a P/D 1,0), Keller (empirica, sin R2/n): REFERENCIA / orden de magnitud. UR M68 reconstruida [NV]."""
import os, sys, csv, math, io, contextlib
import numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
OUT = os.path.join(H, "salida_c2"); L = []
def P(s=""): print(s); L.append(s)
RHO, KN, G = 1025.0, 0.514444, 9.80665
# --- serie B (propia, F51)
rows = list(csv.DictReader(open(os.path.join(H, "..", "..", "fuentes", "F51_Wageningen_B_coeficientes_KT_KQ.csv"))))
def arr(k): return np.array([[float(r[c]) for c in ("C","s_J","t_PD","u_AeAo","v_Z")] for r in rows if r["coef"]==k])
CT, CQ = arr("KT"), arr("KQ")
def Kf(C,J,PD,AE,Z): return float(np.sum(C[:,0]*J**C[:,1]*PD**C[:,2]*AE**C[:,3]*Z**C[:,4]))
KT = lambda J,PD,AE,Z: Kf(CT,J,PD,AE,Z); KQ = lambda J,PD,AE,Z: Kf(CQ,J,PD,AE,Z)

P("=== 1. PE y MCR (A4-136) ===")
R38, RS = 38.53, 1.031
R = R38*RS; PE = R*21*KN
P("R_tot canonico = %.2f x %.3f = %.2f kN; PE = %.1f kW (A4 39,7 / 429)" % (R38, RS, R, PE))
P("Peso: dm 0,99 t / Delta 32,908 t = %.2f %%; dR ~ 0,95-1,0 x dDelta/Delta [EST A4-123] -> +%.1f..%.1f %% (A4 +3,1 %%: coherente; es [EST], sin fuente de R ~ Delta)" % (100*0.99/32.908, 95*0.99/32.908, 100*0.99/32.908))
def MCR(pe, e0, p, em=0.951): return pe*1.15/(0.90*e0*p*em)
P("MCR central = %.0f kW (A4 1094). Instalada 1102: %+.1f %%" % (MCR(PE,.62,.85), 100*(1102/MCR(PE,.62,.85)-1)))
lo = MCR(416,.66,.88); hi = MCR(442,.58,.82)
P("Banda prudente (PE 416-442, eta0 0,58-0,66, P 0,82-0,88): %.0f - %.0f kW (A4 962-1249)" % (lo, hi))
for nm, a in (("eta0 0,58", MCR(PE,.58,.85)), ("eta0 0,66", MCR(PE,.66,.85)), ("P 0,82", MCR(PE,.62,.82)), ("P 0,88", MCR(PE,.62,.88)), ("PE 442", MCR(442,.62,.85))):
    P("  %-10s MCR %.0f kW -> cobertura 1102: %+.1f %%" % (nm, a, 100*(1102/a-1)))
P("Rating continuo 2x516 = 1032 [NV]: %+.1f %% vs central" % (100*(1032/MCR(PE,.62,.85)-1)))
P("Coherencia con A3-162 (MCR 1051 con P 0,885): con P 0,85 y eta0 0,62 -> %.0f; la diferencia 1051->1094 es P (0,885->0,85) y PE 429 vs 429: ratifica." % MCR(PE,.62,.85))

P("\n=== 2. Cavitacion Keller (A4-138) ===")
Z, D = 5, 0.90
for lab, Rt, h in (("severo", 47.6, 0.656), ("servicio +15 %", 45.7, 0.656), ("calma", 39.7, 0.656)):
    for t in (0.020,):
        T = Rt/2/(1-t)
        p0 = 101325 + RHO*G*h - 1704.0
        base = (1.3+0.3*Z)*T*1e3/(p0*D**2)
        P("  %-15s T/helice %.2f kN, h %.3f m: Ae/A0 K0 %.3f | K0,1 %.3f | K0,2 %.3f" % (lab, T, h, base, base+.1, base+.2))
T = 47.6/2/0.98
for t_ in (0.07, 0.12):
    Tt = 47.6/2/(1-t_); b = (1.3+.3*Z)*Tt*1e3/((101325+RHO*G*0.656-1704)*D**2); P("  sensibilidad t %.2f: T %.2f kN, K0,2 -> %.3f (>1,05 limite serie: %s)" % (t_, Tt, b+.2, "SUPERA" if b+.2>1.05 else "no supera"))
P("  Ae/A0 1,00 cubre K 0,2 con %.1f %% (justo); limite de la serie 1,05. Keller es empirica sin R2/n informados -> referencia/orden de magnitud.\n  Con Z 4: (1,3+1,2)/(2,8) x -> K0,2: %.3f" % (100*(1.0/((1.3+.3*5)*T*1e3/((101325+RHO*G*0.656-1704)*D**2)+.2)-1), (1.3+1.2)*T*1e3/((101325+RHO*G*0.656-1704)*D**2)+.2))

P("\n=== 3. Helice B5-100, i 2,467 (770 rpm) y alternativa i 2,250 (844 rpm) (A4-139) ===")
w, t, eR, eM = -0.017, 0.020, 0.882, 0.951
VA = 21*KN*(1-w); PSIT = 0.966*0.97
def disena(n_rpm, AE=1.0, Rs=47.6):
    n = n_rpm/60; Tt = Rs*1e3/2/(1-t); J = VA/(n*D)
    pd = brentq(lambda p: KT(J,p,AE,Z)*RHO*n*n*D**4 - Tt, .5, 1.4); return pd, J, KT(J,pd,AE,Z), KQ(J,pd,AE,Z)
def estado(pd, AE, n_rpm, R_kN, psit=PSIT):
    # a rpm dada, empuje por helice = R/2/(1-t): hallar rpm; luego P_B
    Tt = R_kN*1e3/2/(1-t)
    f = lambda n: KT(VA/(n*D),pd,AE,Z)*RHO*n*n*D**4 - Tt
    n = brentq(f, 5, 25); J = VA/(n*D); Q = KQ(J,pd,AE,Z)*RHO*n*n*D**5/psit
    PD_ = 2*np.pi*n*Q; return n*60, J, PD_/eR/eM/1e3, J*KT(J,pd,AE,Z)/(2*np.pi*KQ(J,pd,AE,Z))
for nm, nr in (("A) i 2,467", 770.2), ("B) i 2,250", 844.4)):
    pd, J, kt, kq = disena(nr)
    P("%s (%.0f rpm): P/D %.3f (A4 %s) J %.3f KT %.4f 10KQ %.4f eta0 libre %.3f; Vtip %.1f m/s" % (nm, nr, pd, "1,307" if nr<800 else "1,158", J, kt, 10*kq, J*kt/(2*np.pi*kq), np.pi*nr/60*D))
    for lab, Rk in (("prueba", 39.7), ("servicio +15 %", 45.7), ("severo", 47.6)):
        r, J2, pb, e0 = estado(pd, 1.0, nr, Rk)
        P("    %-15s rpm motor %.0f (%.1f %% de 1900) | P_B %.0f kW = %.0f %% de 551 | eta0 libre %.3f" % (lab, r*(2.467 if nr<800 else 2.250), 100*r*(2.467 if nr<800 else 2.250)/1900, pb, 100*pb/551, e0))
pdA, *_ = disena(770.2)
r, J2, pb, e0 = estado(pdA, 1.0, 770.2, 39.7)
P("4.11 (21 kn, calma, limpio): P_B/motor %.0f kW = %.0f %% MCR (<= 90 %%): %s  [A4 410 kW, 74 %%]" % (pb, 100*pb/551, "cumple" if pb/551 <= .9 else "NO"))
P("  Nota: 4.11 usa MCR = 551 kW (nominal). Si se tomara MCR = rating continuo 516 [NV]: %.0f %%." % (100*pb/516))
# sensibilidad a t (rpm del severo)
for t_ in (0.020, 0.07, 0.12):
    t = t_; r_, _, pb_, _ = estado(pdA, 1.0, 770.2, 47.6); P("  severo, t %.2f: rpm motor %.1f %% (%.0f rpm), P_B %.0f kW (%.0f %% MCR)" % (t_, 100*r_*2.467/1900, r_*2.467, pb_, 100*pb_/551))
t = 0.020
P("  P/D 1,31 vs serie B: P/D en rango nominal (0,5-1,4) pero validada solo P/D 1,0 (n = 3): eta0 y P/D = referencia. El paso real sale de pruebas (helice de paso fijo).")

P("\n=== 4. Eje portahelice (A4-140) y geometria con 105 mm ===")
Pk, n0 = 551.0, 770.2
for sB in (400, 450, 500, 540, 600):
    b = 100*((Pk/n0)*560/(sB+160))**(1/3)
    P("  sigmaB %d: d(k 1,15/1,22/1,26) = %.1f / %.1f / %.1f mm" % (sB, 1.15*b, 1.22*b, 1.26*b))
Q = Pk*1e3/(n0*2*np.pi/60); d = 0.105
P("  Q %.0f N.m (A4 6832); d 105: tau %.1f MPa (A4 30,1); maza 162 mm = %.2f d = %.2f D; espesor de pared de maza (162-105)/2 = %.1f mm = %.2f d [EST]" % (Q, 16*Q/(np.pi*d**3)/1e6, .162/d, .162/D, (162-105)/2, 28.5/105))
P("  Hub z 0,152: radio de maza 0,081 -> parte baja z 0,071 m sobre linea base (>0): sin conflicto; cono (conicidad 1:10 [NV, practica]) largo ~1,5 d = 0,16 m [EST]: cabe en maza de ~0,25 D de largo [EST]. [NV: C3]")
# arbotante
E_, rho = 200e9, 7850.0
def nc(d, Ls):
    I = np.pi*d**4/64; m = rho*np.pi*d**2/4; return (np.pi/Ls)**2*np.sqrt(E_*I/m)*60/(2*np.pi)
import json
S = json.load(open(os.path.join(OUT, "soporte_ejes_timon_151.json"))); s_exit = S["s_exit"]
u = np.array([6.5, 1.10, 0.8688]) - np.array([1.30, 1.75, 0.152]); u /= np.linalg.norm(u)
Lb = 4*d; s_aft = 0.10 + 0.3*D; s_c = s_aft + Lb/2; vano = s_exit - s_c
P("  Arbotante con d 105: cojinete 4 d = %.3f m; s_c %.3f m -> x %.2f (A3-157: 1,86 con 100 mm: 0,57 m, +%.0f mm); voladizo %.2f m = %.1f d; vano al pasacasco %.2f m = %.0f d" % (Lb, s_c, 1.30+s_c*u[0], 1000*(s_c-0.57), s_c, s_c/d, vano, vano/d))
P("  n_crit apoyada-apoyada (sin masas): %.0f rpm = %.2f n_op(770) / %.2f (844); criterio 1,4 n_op [EST]: %s. Con d 100 y vano 2,68: %.0f rpm = %.2f n_op(770)" % (nc(d,vano), nc(d,vano)/770.2, nc(d,vano)/844.4, "cumple" if nc(d,vano) >= 1.4*770.2 else "NO", nc(.100,2.68), nc(.100,2.68)/770.2))
P("  Voladizo 5,5 d: tipico guiado <=3-4 d [NV sin cita] (objecion leve de A4-134 ya registrada); barrel OD 0,20 -> 0,21 m [EST]; area frontal eje expuesto +5 %: dR ~ +0,01 kN (despreciable)")

P("\n=== 5. Peso, centros y C1 con el motor real (propuesta v14, NO aplicada) ===")
sys.path.insert(0, os.path.join(H, "..", "agente4", "tanques"))
with contextlib.redirect_stdout(io.StringIO()):
    import c04_cierre_trim as T3
    from casco import Casco
cc = Casco(); T3.c = cc
items = {}
for r in csv.DictReader(open(os.path.join(H, "..", "agente4", "c1_salida", "c1_condiciones_items.csv"))):
    items.setdefault(r["cond"], []).append((r["item"], float(r["masa_t"]), float(r["x"]), float(r["y"]), float(r["z"]), float(r["rho_iT_t_m"])))
res = {r["id"]: r for r in csv.DictReader(open(os.path.join(H, "..", "agente4", "c1_salida", "c1_condiciones_resumen.csv")))}
def solve(it):
    W = sum(i[1] for i in it); lcg = sum(i[1]*i[2] for i in it)/W; kg = sum(i[1]*i[4] for i in it)/W; fs = sum(i[5] for i in it)
    Tm, th = T3.equilibrio(W, lcg); h = cc.hidrostaticas(Tm, 1.025, asiento_deg=th)
    return dict(W=W, LCG=lcg, KG=kg, T=Tm, ast=100*cc.p.Lw*math.tan(math.radians(th)), KMt=h["KMt"], GMc=h["KMt"]-kg-fs/W)
def variante(it, dm, margen=0.0):
    out = []
    for i in it:
        if i[0] == "maquinaria_motores_y_reductores": out.append((i[0], i[1]+dm, i[2], i[3], i[4], i[5]))
        elif i[0] == "margen_de_diseno" and margen: out.append((i[0], i[1]+margen*dm, i[2], i[3], i[4], i[5]))
        else: out.append(i)
    return out
P("Motor item C0 v13: %s; margen: %s" % ([i for i in items["C1"] if i[0].startswith("maquinaria_m")][0], [i for i in items["C1"] if i[0]=="margen_de_diseno"]))
P("%-4s | v13 reproducido (A4)        | v14-a (+0,99 t)               | v14-b (+1,24 t)               | v14-c (= a: el margen NO es item en C1)" % "cond")
tab = []
for c in ("C1", "C2", "C3", "C4", "C5", "C6", "C7"):
    b = solve(items[c]); a = solve(variante(items[c], 0.99)); bb = solve(variante(items[c], 1.24)); cm = solve(variante(items[c], 0.99, 0.15))
    ref = res[c]
    def f(s): return "W %.2f KG %.3f GM %.3f T %.3f ast %+.1f" % (s["W"], s["KG"], s["GMc"], s["T"], s["ast"])
    P("%-4s | %s | %s | %s | %s   [A4: GMc %.3f KG %.3f]" % (c, f(b), f(a), f(bb), f(cm), float(ref["GMc"]), float(ref["KG"])))
    tab.append((c, b, a, bb, cm))
P("\nDeltas v14-a - v13 (solo motor real, margen sin tocar): ")
for c, b, a, bb, cm in tab:
    P("  %s: dW %+.2f t, dLCG %+.3f m, dKG %+.3f m, dT %+.1f cm, dasiento %+.2f cm, dKMt %+.3f m, dGMc %+.3f m  (v14-b dGMc %+.3f; v14-c dGMc %+.3f)" % (c, a["W"]-b["W"], a["LCG"]-b["LCG"], a["KG"]-b["KG"], 100*(a["T"]-b["T"]), a["ast"]-b["ast"], a["KMt"]-b["KMt"], a["GMc"]-b["GMc"], bb["GMc"]-b["GMc"], cm["GMc"]-b["GMc"]))
P("Menor GMc: v13 %.3f (C5) -> v14-a %.3f / v14-b %.3f / v14-c %.3f m (criterio de C1 >= 0,15 m, holgura grande)." % (min(t_[1]["GMc"] for t_ in tab), min(t_[2]["GMc"] for t_ in tab), min(t_[3]["GMc"] for t_ in tab), min(t_[4]["GMc"] for t_ in tab)))
P("Rosca (sin margen 23,58 t): modo SUMA con 15 %% sobre el aumento: +%.2f t (v14-a: rosca 27,11 -> %.2f t); modo ABSORBE: Delta igual, margen 3,54 -> %.2f t (%.0f %% consumido)" % (1.15*0.99, 27.112+1.15*0.99, 3.54-0.99, 100*0.99/3.54))
P("\n=== 6. Consumo y autonomia (A4-141 (6)) ===")
P("P_B servicio 2 x 478 = 956 kW vs 868 kW de C0 v13: %+.1f %%. sfoc 0,215 kg/kWh [C0] -> %.0f L/h (C0 220 L/h)  [rho 0,84 kg/L supuesto]" % (100*(956/868-1), 956*0.215/0.84))
for nm, au in (("C0 413 MN", 413.0), ("C0 344 MN (reserva 20 %)", 344.0)):
    P("  %s -> %.0f MN con consumo +%.1f %% (A4: 375/312)" % (nm, au*868/956, 100*(956/868-1)))
P("  Requisito 300 MN: con reserva 20 %%: %.0f MN utiles vs 300 -> cumple con %.1f %%; reserva real = 1 - 300/%.0f = %.1f %% (necesario 20 %%). Combustible 4 315 L: %.1f L/MN a 21 kn = %.0f L por 300 MN (%.0f %% del tanque)" % (344*868/956, 100*(344*868/956/300-1), 413*868/956, 100*(1-300/(413*868/956)), 956*0.215/0.84/21, 300*956*0.215/0.84/21, 100*300*956*0.215/0.84/21/4315))
P("  Consumo 21 kn de SERVICIO con R +15 %% mar (A4: 478 kW/motor); en calma limpio 410 kW/motor: autonomia en calma ~+%.0f %%." % (100*(478/410-1)))
open(os.path.join(OUT, "c2_165_revision_cierre.txt"), "w", encoding="utf-8").write("\n".join(L)+"\n")
