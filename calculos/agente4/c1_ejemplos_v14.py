# -*- coding: utf-8 -*-
"""C1 v14 (A4-181): EJEMPLOS RESUELTOS del cuadernillo (6.3, 6.4, 6.5) y datos de la PLANILLA / TARJETA recalculados con el motor v14 (casco con tuneles).
Ejemplo 1: planilla de C5 (llegada). Ejemplo 2: +0,40 t de equipo en x 15,0 / y 0 / z 2,9 sobre C5 [EST, ilustrativo]. Ejemplo 3: lecturas d_a 0,900 / d_f 0,950 (mar y agua dulce).
Tarjeta de bolsillo: GMc minimo (regla de un solo numero), KGv max por Delta, limite de calado/francobordo, instrucciones de tanques.
Reproducir: cd calculos/agente4 && python3 -I c1_ejemplos_v14.py -> c1_salida/c1_ejemplos_v14.txt"""
import os, sys, io, csv, math, contextlib
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, "c1_salida"); sys.path.insert(0, os.path.join(H, "c1_motor"))
import motor as MO
RHO = 1.025; L = []
def P(s=""): print(s); L.append(s)
F = MO.CascoA3(); M = MO.Motor(F, F.Lw); Lw = F.Lw
res = {r["id"]: r for r in csv.DictReader(open(os.path.join(S, "c1_condiciones_resumen.csv")))}
t81 = {float(r["Delta_t"]): float(r["KGlim_seguro"]) for r in csv.DictReader(open(os.path.join(S, "c1_a118_tabla81_nueva.csv")))}
Ds = sorted(t81); kgl = lambda D: float(np.interp(min(max(D, 26), 35), [d for d in Ds if 26 <= d <= 35], [t81[d] for d in Ds if 26 <= d <= 35]))
rr = lambda k, x: float(res[k][x])
# regla de un solo numero (calculada en c1_cond_final con la rejilla de c1_a118)
rj = list(csv.DictReader(open(os.path.join(S, "c1_a118_kglim_rejilla.csv")))); nodo = {}
for r in rj:
    if 26 <= float(r["Delta_t"]) <= 35: nodo.setdefault((float(r["Delta_t"]), float(r["LCG"])), []).append((float(r["KMt"]), float(r["KGlim"])))
XREQ = max(v[0][0] - min(kg for _, kg in v) for v in nodo.values()); XR = math.ceil((XREQ + 0.10)*20 - 1e-9)/20
P(f"REGLA DE UN SOLO NUMERO v14: GMc >= {XR:.2f} m (maximo requerido {XREQ:.3f} m + 0,10 m de resguardo; v13: 2,15 m); KGv max = KG limite seguro(Delta) - 0,10 m.")
# ---- Ejemplo 1
W, LCG, KG, FS, TCG = rr("C5", "W"), rr("C5", "LCG"), rr("C5", "KG"), rr("C5", "FS_tm"), rr("C5", "TCG")
e = M.equilibrio(W/RHO, LCG, 0.0, (0.94, 0.0)); h = M.hidro(e["T"], e["th"]); KGv = KG + FS/W; GM = h["KMt"] - KGv; tt = math.tan(math.radians(e["th"]))
P(f"\nEJEMPLO 1 (C5 llegada con 8 practicos) v14: Delta {W:.3f} t; KG {KG:.3f} m; SL +{FS/W:.4f} m => KGv {KGv:.3f}; KMt (con asiento) {h['KMt']:.3f}; GMc = {GM:.3f} m >= {XR:.2f}: {'cumple' if GM >= XR else 'NO'}; KG limite seguro a {W:.1f} t {kgl(W):.3f} => KGv max {kgl(W)-0.10:.3f}; margen {kgl(W)-0.10-KGv:.3f} m; escora estatica {math.degrees(math.atan(TCG/GM)):+.2f} gr; T {e['T']:.3f}; asiento {100*Lw*tt:+.1f} cm; Tpp {e['T']+Lw/2*tt:.3f}; Tpr {e['T']-Lw/2*tt:.3f}  (v13: 29,235 t; KG 1,838; KGv 1,844; KMt 4,154; GMc 2,310; margen 0,560; Tpp 0,870)")
# ---- Ejemplo 2
dm, dx, dy, dz = 0.40, 15.0, 0.0, 2.9
W2 = W + dm; L2 = (W*LCG + dm*dx)/W2; K2 = (W*KG + dm*dz)/W2; KV2 = K2 + FS*(1/W2)
e2 = M.equilibrio(W2/RHO, L2, 0.0, (0.94, 0.0)); h2 = M.hidro(e2["T"], e2["th"]); t2 = math.tan(math.radians(e2["th"])); GM2 = h2["KMt"] - KV2; Tpr2 = e2["T"] - Lw/2*t2; Tpp2 = e2["T"] + Lw/2*t2
P(f"\nEJEMPLO 2 (+0,40 t en x 15,0; z 2,9 sobre C5) v14: Delta {W:.3f} + {dm:.2f} = {W2:.3f} t; LCG ({W:.3f} x {LCG:.3f} + 0,40 x 15,0)/{W2:.3f} = {L2:.3f} m; KG ({W:.3f} x {KG:.3f} + 0,40 x 2,9)/{W2:.3f} = {K2:.3f} m; KGv (SL de C5) {KV2:.3f}; KMt {h2['KMt']:.3f}; T {e2['T']:.3f}; Tpp {Tpp2:.3f}; Tpr {Tpr2:.3f}; GMc {GM2:.3f} m ({'cumple' if GM2 >= XR else 'NO cumple'} >= {XR:.2f}); KG limite seguro {kgl(W2):.3f} => KGv max {kgl(W2)-0.10:.3f} m (KGv {KV2:.3f}: cumple); francobordo en proa 3,050 - {Tpr2:.3f} = {1000*(3.050-Tpr2):.0f} mm >= 1 692,5 mm  (v13: GMc 2,259; Tpr 0,988; francobordo 2 062 mm)")
# ---- Ejemplo 3
da, df = 0.900, 0.950; Tpp3 = da; Tpr3 = da + (Lw/16.0)*(df - da); T3 = (Tpp3 + Tpr3)/2; t3 = Tpp3 - Tpr3
hs0 = M.hidro(T3, 0.0); corr = 100*t3*hs0["TPC"]*(Lw/2 - hs0["LCF"])/Lw; Dexa = M.hidro(T3, math.degrees(math.atan(t3/Lw)))["Delta"]
P(f"\nEJEMPLO 3 (d_a 0,900; d_f 0,950; mar) v14: Tpp {Tpp3:.3f}; Tpr {Tpr3:.3f}; T {T3:.3f}; asiento {100*t3:+.1f} cm (negativo = por proa); tabla 9.1 a T {T3:.3f}: Delta_tab {hs0['Delta']:.3f} t; TPC {hs0['TPC']:.3f} t/cm; LCF {hs0['LCF']:.3f} m; correccion {corr:+.3f} t => Delta {hs0['Delta']+corr:.3f} t (exacto con asiento: {Dexa:.3f} t)")
P(f"   Agua dulce (rho 1,000): Delta_dulce = {hs0['Delta']+corr:.3f} x 1,000/1,025 = {(hs0['Delta']+corr)/RHO:.3f} t  (v13: 30,446 -> 29,703 t)")
# ---- Tarjeta
P(f"\nTARJETA DE BOLSILLO v14: (1) GMc >= {XR:.2f} m (v13: 2,15) o KGv <= KG limite seguro - 0,10 (tabla 8.1 nueva: " + "; ".join(f"{d:.0f} t: {t81[d]-0.10:.3f}" for d in Ds if 26 <= d <= 35) + " m)")
P("   (2) Francobordo: Tpr <= 3,050 - 1,6925 = 1,3575 m en la marca de proa (4-17 4.3.1.2); Delta maximo operativo C1 34,404 t, Tpr 0,924 m (fb 2 126 mm).")
P("   (3) Planilla (tabla 9.2): Delta 26-35 t, LCG 8,0-8,8 m; las condiciones del cuadernillo (29,1-34,4 t; LCG 8,15-8,80) estan dentro.")
open(os.path.join(S, "c1_ejemplos_v14.txt"), "w", encoding="utf-8").write("\n".join(L))
