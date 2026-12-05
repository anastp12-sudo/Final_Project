"""AUDITORIA 'Regla de regresiones' (R2 >= 0,8) del trabajo C0 de A4. Reproducir: cd calculos/agente4/auditoria_r2 && python3 -I auditoria_r2.py > salida/auditoria_r2.txt
Unidades SI. Entradas: geometria de A3 (casco.py), cierre v9 (W 36,597 t; LCG 8,253; KG 1,837), potencia.py de A4."""
import os, sys, io, contextlib
import numpy as np
from dataclasses import replace
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); sys.path.insert(0, A4); sys.path.insert(0, os.path.join(A4, "..", "agente3")); sys.path.insert(0, H)
import muestra, potencia
from params import OPCION_B_21M
import casco_areas as CA
c = CA.c
RHO_AL = 2700.0; out = []
def P(s=""): print(s)

# ---------------- 1. R2 de las regresiones usadas ----------------
def r2_loglog(x, y):
    X = np.log(x); Y = np.log(y); A = np.vstack([X, np.ones_like(X)]).T; co = np.linalg.lstsq(A, Y, rcond=None)[0]; r = Y - A @ co
    return 1 - r.var() / Y.var(), co
rd = muestra.regresion_desplazamiento(); rp = muestra.regresion_potencia()
xd = np.array([p[1]*p[2] for p in rd["puntos"]]); yd = np.array([p[3] for p in rd["puntos"]])
xp = np.array([p[1]*p[2] for p in rp["puntos"]]); yp = np.array([p[3] for p in rp["puntos"]])
R2d, _ = r2_loglog(xd, yd); R2p, _ = r2_loglog(xp, yp)
P("=== 1. R2 (espacio log-log) de las regresiones de la muestra ===")
P(f"  Delta = k (LOA*B)^a : n={rd['n']}, a={rd['a']:.3f}, sigma_ln={rd['sigma_ln']:.2f}, R2={R2d:.2f}")
P(f"  P_inst = k (Delta*V)^a : n={rp['n']}, a={rp['a']:.3f}, sigma_ln={rp['sigma_ln']:.2f}, R2={R2p:.2f}  (Delta imputado con la regresion anterior en parte de los puntos)")

# ---------------- 2. Casco de aluminio: escantillonado preliminar ----------------
xs, f, s, d = CA.areas()
Afo, Aco, Acu = [float(np.trapezoid(v, xs)) for v in (f, s, d)]
def area_sec(x):
    Pp = np.asarray(c.poligono_seccion(x)); x_, y_ = Pp[:, 0], Pp[:, 1]
    return 0.5 * abs(np.dot(x_, np.roll(y_, -1)) - np.dot(y_, np.roll(x_, -1)))
BH = [0.0, 2.0, 5.5, 10.0, 14.0, 18.0]              # arreglo_general.json
Abh = [area_sec(max(x, 0.05)) if x < 18.5 else 0 for x in BH]
Pcub = 0.0
CASOS = {   # t_fondo, t_costado, t_cubierta [mm]; f_rig = masa rigidizadores/masa chapa; extras en t
 "bajo":    dict(tf=7, tc=5, tk=4, frig=0.35, ext=0.85),
 "central": dict(tf=8, tc=6, tk=5, frig=0.45, ext=1.00),
 "alto":    dict(tf=9, tc=6, tk=6, frig=0.55, ext=1.20)}
P("\n=== 2. Casco aluminio 5083-H116 (rho 2700): escantillonado preliminar (area x espesor x densidad) ===")
P(f"  Areas de chapeado (casco.py A3): fondo {Afo:.1f} m2, costados {Aco:.1f} m2, cubierta {Acu:.1f} m2; areas de mamparos BH0-BH5: " + ", ".join(f"{a:.1f}" for a in Abh) + " m2")
P("  Espesores: fondo/costado/cubierta [mm] por criterio de panel t = s*sqrt(0,5*p/sigma) con s 0,35-0,40 m, sigma adm 100 MPa [EST], p fondo ~50-65 kPa, costado ~25-35 kPa, cubierta ~12-18 kPa [EST]; ISO 12215-5 NO disponible (pedido a A2)")
res_c = {}
for k, q in CASOS.items():
    ch = (Afo*q["tf"] + Aco*q["tc"] + Acu*q["tk"]) * 1e-3 * RHO_AL / 1000          # t de chapa
    rig = q["frig"] * ch                                                              # longitudinales + varengas/cuadernas/baos
    bh = sum(Abh) * 0.005 * RHO_AL / 1000 * 1.35                                      # mamparos 5 mm + 35 % refuerzos
    quilla = (0.012*0.40 + 0.0)*19.0*RHO_AL/1000 + 2*19.0*0.005 + 0.25               # plancha de quilla 12 mm x 0,4 m, barras de pantoque 5 kg/m, roda/espejo
    camas = 0.35; pisos = 80*0.004*RHO_AL/1000*1.3*q["ext"]; tanques = 0.55*q["ext"]
    sub = ch + rig + bh + quilla + camas + pisos + tanques
    tot = sub * 1.06                                                                  # soldaduras/consolas/escotillas 6 %
    res_c[k] = tot
    P(f"  [{k:7s}] chapa {ch:5.2f} + rigid. {rig:5.2f} + mamparos {bh:4.2f} + quilla/roda/pantoque {quilla:4.2f} + camas {camas:4.2f} + pisos interiores {pisos:4.2f} + tanques estruct. {tanques:4.2f} = {sub:5.2f} x1,06 = {tot:5.2f} t")
casco_old = 14.333
P(f"  Casco vigente (K = 0,050 t/m3 x Lw*B*D, 'calibrado' con muestra, R2={R2d:.2f}): {casco_old:.2f} t  -> bottom-up central {res_c['central']:.2f} t (banda {res_c['bajo']:.1f}-{res_c['alto']:.1f}); vigente / central = {casco_old/res_c['central']:.2f}")

# ---------------- 3. Potencia: sensibilidades (Savitsky acotado de A4) ----------------
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=7.85+1.4, eta_G=0.97)
W0, LCG0, KG0 = 36.597, 8.253, 1.837
def mcr(W=W0, eo=0.58, ms=0.15, eG=0.97, R_fac=1.0):
    d = replace(d0, eta_o=eo, margen_servicio=ms, eta_G=eG)
    s = potencia.savitsky_acotado(d, W, LCG0, KG0); PE = s["PE_kW"]*R_fac  # R_fac escala R (p.ej. 0,905 = Savitsky libre)
    pf = potencia.potencia_freno(d, PE)
    return dict(R=s["R_tot_kN"]*R_fac, PE=PE, PBc=pf["PB_calma_kW"], PBs=pf["PB_servicio_kW"], MCR=pf["MCR_adoptada_kW"])
b = mcr()
P("\n=== 3. Cadena de potencia (reproduce v9) ===")
P(f"  W {W0} t: R {b['R']:.1f} kN, P_E {b['PE']:.0f} kW, P_B calma {b['PBc']:.0f}, serv. +15 % {b['PBs']:.0f}, MCR req. = P_Bserv/0,90 = {b['MCR']:.0f} kW (instalada 1 038: {100*(b['MCR']/1038-1):+.1f} %)")
P("\n  3a. MCR requerida [kW] vs eta_o y margen de servicio (W 36,6 t; R Savitsky acotado)")
P("   eta_o  | ms 10 %  | ms 15 %  | ms 20 %")
for eo in (0.55, 0.58, 0.60, 0.62, 0.65, 0.68):
    P(f"   {eo:.2f}   | " + " | ".join(f"{mcr(eo=eo, ms=m)['MCR']:7.0f}  " for m in (0.10, 0.15, 0.20)))
P("\n  3b. Efecto de la masa de casco (rosca +15 % de margen SUMA): MCR req. [kW], consumo [L/MN] y reserva con 4 315 L")
RHO_G = 0.85
def cons(pb, sf=0.215): return pb*sf/RHO_G/21.0
Wc = {k: W0 + (v - casco_old)*1.15 for k, v in res_c.items()}
Wc["vigente (K=0,05)"] = W0; Wc["vigente +10 % rosca"] = W0 + 0.10*30.80*1.0
P("   caso                     W [t]   R [kN]  MCR(eta 0,58)  MCR(eta 0,62)  L/MN   reserva 4 315 L")
for k, W in Wc.items():
    m1 = mcr(W=W); m2 = mcr(W=W, eo=0.62); q = cons(m1["PBs"]); res = 4315/(300*q) - 1
    P(f"   {k:24s} {W:6.2f}  {m1['R']:6.1f}  {m1['MCR']:10.0f}    {m2['MCR']:10.0f}   {q:5.2f}  {100*res:6.1f} %")
P("\n  3c. Combinaciones desfavorables / favorables")
for nom, kw in [("base v9", {}), ("eta_o 0,55", dict(eo=0.55)), ("eta_o 0,62", dict(eo=0.62)), ("eta_G 0,95 (reductor angular)", dict(eG=0.95)),
                ("R libre (-9,5 %)", dict(R_fac=0.905)), ("R +20 % (cota NTUA/M-S, orden de magnitud)", dict(R_fac=1.20)), ("R +30 %", dict(R_fac=1.30)),
                ("casco bottom-up alto + eta 0,58", dict(W=Wc['alto'])), ("casco vigente +10 % rosca", dict(W=Wc['vigente +10 % rosca'])),
                ("eta_o 0,62 + casco central", dict(eo=0.62, W=Wc['central'])), ("eta_o 0,55 + R libre", dict(eo=0.55, R_fac=0.905))]:
    m = mcr(**kw); P(f"   {nom:44s} MCR req. {m['MCR']:6.0f} kW ({100*(m['MCR']/1038-1):+5.1f} % vs 1 038; {100*(m['MCR']/1102-1):+5.1f} % vs 1 102)")

# ---------------- 4. eta_o: base fisica (disco actuador) ----------------
P("\n=== 4. eta_o: cota fisica (teoria de cantidad de movimiento) y rango practico ===")
R_kN = b["R"]; V = 21*0.514444; D = 0.90; T1 = R_kN/2
for w in (0.0, 0.05, 0.10):
    t = w  # hipotesis A4: t ~ w (eta_H = 1)
    Va = V*(1-w); Tp = T1/(1-t); CT = Tp*1e3/(0.5*1025*(np.pi/4*D**2)*Va**2); eta_i = 2/(1+np.sqrt(1+CT))
    P(f"   w=t={w:.2f}: Va {Va:5.2f} m/s, T/helice {Tp:5.1f} kN, C_Th {CT:.3f}, eta_ideal {eta_i:.3f}; con eta_o/eta_i = 0,75 -> {0.75*eta_i:.3f}; 0,80 -> {0.80*eta_i:.3f}; 0,85 -> {0.85*eta_i:.3f}")
P("   -> 0,58 NO sale de ninguna fuente de fuentes/: queda como supuesto de diseno conservador (cota fisica ideal ~0,87; practica 0,58-0,68 por cavitacion Z=5/Ae/A0~0,6 e inclinacion psi 13,8 grados). Se verifica en C2 con diagrama de helice (B-series) y ficha del fabricante.")

# ---------------- 5. Maquinaria ----------------
P("\n=== 5. Motores y reductores (ficha vs modelo) ===")
mot_ficha = 2*1.295
P(f"   Motores Scania DI13 (ficha F04 'motores_preliminar.md': 1 285-1 295 kg seco, el mismo bloque para 331-772 kW): 2 x 1,295 = {mot_ficha:.3f} t (independiente del rating)")
for red in (0.25, 0.35, 0.45):
    P(f"   + 2 reductores angulares de {red:.2f} t c/u [NV, sin ficha] = {mot_ficha+2*red:.2f} t (modelo vigente 2,958 t = 2,85 kg/kW)")
open(os.path.join(H, "salida", "auditoria_r2.txt"), "w") if False else None
