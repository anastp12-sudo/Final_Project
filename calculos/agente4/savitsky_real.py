"""C0.4.1 (pedido A3-22/Para el Agente 4 pto 3) Re-evaluacion de Savitsky con la geometria REAL del casco A3 (casco.py).
Caso de referencia (A4-08/A4-10): b = 5,45 m, beta = 19 gr, eps = 6 gr, Delta 34,88 t, MCR 1 038 kW.
Geometria real (A3-17/A3-19 y 'Para el Agente 4'):
  b (semimanga de pantoque x2) vs x: max 5,45 m; MEDIO entre x = 0 y 0,6 Lw (zona mojada de Savitsky) = 5,15 m (calculado de casco.hc)
  beta en el CG (x = 8,06 m) = 19,1 gr (casco.beta); 16 gr en el espejo, 20 gr en media nave
  quilla elevada (rocker) 0,30 m en el espejo, ley zk = 0,30 (1 - x/14)^2: cuerda aft equivalente
Tratamiento del rocker [EST, aproximacion]: la superficie planeante efectiva tiene la quilla inclinada respecto de la linea base:
  theta_r = atan(0,30/14) = 1,2 gr (cuerda del rocker, sube hacia popa).  El eje de helice (6 gr bajo la linea base, hacia popa)
  queda a eps_ef = 6 + 1,2 = 7,2 gr respecto de la quilla efectiva y el brazo del empuje respecto del plano efectivo se mantiene.
  Es una sensibilidad: Savitsky no admite quilla curva.
"""
import os, sys
import numpy as np
from dataclasses import replace
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "agente3"))
from params import OPCION_B_21M
import cierre, pesos, potencia, normativa
import casco as C

c = C.Casco()
Lw = 19.5
# geometria real: b medio y beta en el CG
xx = np.linspace(0, 0.6 * Lw, 400)
b_medio = 2 * float(np.mean(c.hc(xx)))
b_zona_CG = 2 * float(np.mean(c.hc(np.linspace(0.25 * Lw, 0.6 * Lw, 200))))
beta_cg = float(c.beta(8.06)); beta_med = float(np.mean(c.beta(xx)))
theta_r = np.degrees(np.arctan(c.p.rocker / c.p.x_r))
pesos.KG_MOTOR_PESO = 2.4
B0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15)       # ACORDADO A4-08
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)

casos = [("A4-08 acordado (b 5,45; beta 19; eps 6)", dict(b=5.45, beta=19.0, eps_eje=6.0)),
         ("geom. real: b 5,45; beta 19,1", dict(b=5.45, beta=beta_cg, eps_eje=6.0)),
         ("b 5,25; beta 19,1", dict(b=5.25, beta=beta_cg, eps_eje=6.0)),
         ("b 5,15 (medio 0-0,6Lw); beta 19,1", dict(b=round(b_medio, 2), beta=beta_cg, eps_eje=6.0)),
         ("b 5,05 (5,25-0,2); beta 19,1", dict(b=5.05, beta=beta_cg, eps_eje=6.0)),
         ("b 5,45; beta 19,1; rocker (eps 7,2)", dict(b=5.45, beta=beta_cg, eps_eje=6.0 + theta_r)),
         ("b 5,25; beta 19,1; rocker (eps 7,2)", dict(b=5.25, beta=beta_cg, eps_eje=6.0 + theta_r)),
         ("b 5,15; beta 19,1; rocker (eps 7,2)  [ADOPTADO como real]", dict(b=round(b_medio, 2), beta=beta_cg, eps_eje=6.0 + theta_r)),
         ("b 5,15; beta 18,4 (medio 0-0,6Lw); rocker", dict(b=round(b_medio, 2), beta=round(beta_med, 1), eps_eje=6.0 + theta_r)),
         ("b 5,05; beta 16 (espejo); rocker [cota inferior de P]", dict(b=5.05, beta=16.0, eps_eje=6.0 + theta_r)),
         ("b 5,45; beta 20 (media nave); rocker [cota superior de P]", dict(b=5.45, beta=20.0, eps_eje=6.0 + theta_r))]
P(f"Geometria real (casco.py): b medio 0-0,6Lw = {b_medio:.3f} m; b medio 0,25-0,6Lw = {b_zona_CG:.3f} m; beta(CG x=8,06) = {beta_cg:.2f} gr; beta medio 0-0,6Lw = {beta_med:.2f} gr; rocker: cuerda {theta_r:.2f} gr")
P(f"{'caso':62s} {'Delta t':>7s} {'R_T kN':>7s} {'PE kW':>6s} {'PB_serv':>7s} {'MCR kW':>7s} {'dMCR %':>7s} {'tau':>5s} {'Lk/Lw':>5s} {'V90 kn':>6s} {'LCG/Lw':>6s}")
ref = None; R = {}
for nom, kw in casos:
    d = replace(B0, **kw)
    r = cierre.cerrar(d)
    s = r["sav"]; V90 = normativa.velocidad_a_fraccion(d, r["Delta"], r["LCG_m"], r["KG"], 1038.0, 0.90)
    if ref is None: ref = r["P_MCR"]
    R[nom] = r
    P(f"{nom:62s} {r['Delta']:7.2f} {s['R_tot_kN']:7.1f} {s['PE_kW']:6.0f} {r['prop']['PB_servicio_kW']:7.0f} {r['P_MCR']:7.0f} {100*(r['P_MCR']/ref-1):+7.1f} {s['tau']:5.2f} {s['Lk_Lw']:5.2f} {V90:6.1f} {r['LCG_frac']:6.3f}")
P("Nota: V90 = velocidad a 90 % de 1 038 kW (MCR adoptada A4-10) con la geometria del caso; criterio 4.11 >= 21 kn.")
mx = max(r["P_MCR"] for r in R.values()); mn = min(r["P_MCR"] for r in R.values())
P(f"Rango de MCR sobre la banda de geometria: {mn:.0f}-{mx:.0f} kW ({100*(mn/ref-1):+.1f} % / {100*(mx/ref-1):+.1f} %) respecto de 1 038 kW (cierre completo de pesos incluido).")
open(os.path.join(HERE, "tanques", "salida_savitsky_real.txt"), "w").write("\n".join(L))
