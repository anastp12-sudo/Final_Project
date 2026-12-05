"""C0.1.8 / C0.2.12 (Agente 3): cierre de dimensiones y desplazamiento para LOA = 21 m (Opcion B, recomendada) y Opcion A (alternativa).
Importa (sin editar) las funciones del Agente 4 (calculos/agente4): cierre.cerrar (rosca + porte bruto + potencia iterados),
normativa.velocidad_a_fraccion. Aqui se cierra la GEOMETRIA: T de casco para que el volumen de carena = Delta/rho,
y se verifican los criterios de la Ord. 4-17. SI: m, t, m3, kn.   Uso: python3 c0_cierre_opcionB.py
"""
import os, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'agente4'))
from dataclasses import replace
from params import Diseno
import cierre, normativa

g = 9.81; KN = 0.514444

def geometria(d, Delta, rho, CP, CWP, beta_mid, Tprop):
    """T de casco (quilla-flotacion) tal que V = Delta/rho = CP*Am*Lw con seccion maestra en V (deadrise beta_mid en media nave)."""
    V = Delta / rho
    rise = (d.b / 2) * np.tan(np.radians(beta_mid))
    Am = V / (CP * d.Lw)
    Tc = Am / d.b + 0.5 * rise
    CM = Am / (d.b * Tc); CB = V / (d.Lw * d.b * Tc)
    return dict(V=V, Tc=Tc, Am=Am, CM=CM, CB=CB, T_total=Tc + Tprop, CB_total=V / (d.Lw * d.b * (Tc + Tprop)))

def caso(nombre, d, CP=0.68, CWP=0.78, beta_mid=20.0, Tprop=0.60, LCB_obj=0.42, rho=1.000):
    r = cierre.cerrar(d)
    Delta = r['Delta']
    # criterio de A3 (rho = 1,000 t/m3, conservador) y verificacion con agua de mar (1,025)
    G = geometria(d, Delta, rho, CP, CWP, beta_mid, Tprop)
    G25 = geometria(d, Delta, 1.025, CP, CWP, beta_mid, Tprop)
    V = G['V']; vms = d.V_kn * KN
    fb = 75 * d.Lw + 230                       # mm, 4.3.1.2 (a media carga)
    # calado a media carga: consumibles al 50 % (comb., aceite, agua, viveres) -> dT = dW / (rho*Awp)
    consum = ["combustible (300 MN + 20 % reserva)", "aceite lubricante de reserva", "viveres", "agua dulce"]
    dW = 0.5 * sum(r['items'][k] for k in consum) / 1000
    Awp = CWP * d.Lw * d.b
    Thalf = G['T_total'] - dW / (rho * Awp)
    cub_proa = Thalf + fb / 1000
    MCR = r['P_MCR']
    V90 = normativa.velocidad_a_fraccion(d, Delta, r['LCG_m'], r['KG'], MCR, 0.90)
    kb = cierre.kb_bm(d, Delta)
    out = dict(nombre=nombre, d=d, r=r, G=G, G25=G25, fb=fb, Thalf=Thalf, cub_proa=cub_proa, V90=V90, kb=kb,
               Fn=vms / np.sqrt(g * d.Lw), FnV=vms / np.sqrt(g * V ** (1 / 3)), Cv=vms / np.sqrt(g * d.b),
               v_sqrtLw=d.V_kn / np.sqrt(d.Lw), Lw_V13=d.Lw / V ** (1 / 3), Lw_V13_sw=d.Lw / G25['V'] ** (1 / 3), Lw_b=d.Lw / d.b,
               LCB_obj=LCB_obj, LCG_frac=r['LCG_frac'], sheer=cub_proa - d.D)
    p = lambda *a: print(*a)
    p(f"\n=== {nombre} ===")
    p(f"LOA {d.LOA} Lw {d.Lw} B {d.B} b {d.b} D {d.D} | Delta cerrado = {Delta:.2f} t = rosca {r['W_rosca']:.2f} + DW {r['DW']:.2f}  ({r['iter']} iter.)")
    p(f"MCR {MCR:.0f} kW (2 x {MCR/2:.0f}); V a 90 % MCR = {V90:.1f} kn; combustible tanque {r['comb']['L_tanque']:.0f} L; KG {r['KG']:.2f} m (KG/D {r['KG']/d.D:.2f}); LCG {r['LCG_frac']:.3f} Lw (obj. LCB {LCB_obj})")
    p(f"Volumen carena rho=1,000: {V:.2f} m3 ; rho=1,025: {G25['V']:.2f} m3")
    p(f"T casco (CP {CP}, deadrise {beta_mid} gr) = {G['Tc']:.3f} m ; T con helices/skeg (+{Tprop}) = {G['T_total']:.3f} m ; (agua de mar: T casco {G25['Tc']:.3f})")
    p(f"CB(casco) {G['CB']:.3f}  CP {CP}  CM {G['CM']:.3f}  CWP {CWP} ; CB(T total) {G['CB_total']:.3f}")
    p(f"LCB objetivo {LCB_obj} Lw desde espejo = {(LCB_obj-0.5)*100:+.1f} % Lw desde seccion media = {(LCB_obj-0.5)*d.Lw:+.2f} m ; LCG calculado {r['LCG_frac']*d.Lw:.2f} m desde espejo")
    p(f"Fn {out['Fn']:.3f}  FnV {out['FnV']:.2f}  Cv {out['Cv']:.2f}  v/sqrt(Lw) {out['v_sqrtLw']:.2f}  Lw/V^1/3 {out['Lw_V13']:.2f} (agua mar {out['Lw_V13_sw']:.2f})  Lw/b {out['Lw_b']:.2f}")
    p(f"fb proa = 75*Lw+230 = {fb:.0f} mm ; T media carga {Thalf:.3f} m ; cubierta en PP sobre LB >= {cub_proa:.2f} m ; D = {d.D} -> sheer/trimado proa {out['sheer']:.2f} m")
    ok = [("Lw/V^1/3>4,2", out['Lw_V13'] > 4.2), ("3<Lw/b<5", 3 < out['Lw_b'] < 5), ("v/sqrtLw>4", out['v_sqrtLw'] > 4), ("Lw>=16", d.Lw >= 16),
          ("Agregado 2 LOA>=21", d.LOA >= 21), ("V(90 % MCR)>=21", V90 >= 21)]
    p("verificaciones:", ", ".join(f"{n}: {'OK' if c else 'NO'}" for n, c in ok))
    p(f"KMt indicativo {kb['KMt'][0]:.2f}-{kb['KMt'][1]:.2f} m -> GM {kb['KMt'][0]-r['KG']:.2f}-{kb['KMt'][1]-r['KG']:.2f} m (indicativo)")
    return out

if __name__ == '__main__':
    # --- Opcion B (RECOMENDADA): LOA 21 m, Rio de la Plata. Dimensiones por regresion (c0_regresiones.json) y A3-10 ---
    dB = Diseno(LOA=21.0, Lw=19.5, B=6.00, b=5.45, T=1.62, D=2.45, beta=19.0)   # BOA con defensas = B + 0,55 = 6,55
    B = caso("OPCION B  LOA 21,0 m (Rio de la Plata, Agregado 2)", dB)
    # LCB 0,42 Lw vs 0,44 (tabla de sensibilidad del LCG)
    # Sensibilidades del cierre de B a hipotesis de Agente 4 (objeciones del debate)
    print("\n--- Sensibilidad Opcion B a hipotesis de Agente 4 (MCR y Delta) ---")
    for nom, dd in [("base A4 (eta_o 0,62; margen 10 %)", dB), ("eta_o 0,58", replace(dB, eta_o=0.58)), ("eta_o 0,55", replace(dB, eta_o=0.55)),
                    ("margen servicio 15 %", replace(dB, margen_servicio=0.15)), ("eta_o 0,58 + margen 15 %", replace(dB, eta_o=0.58, margen_servicio=0.15)),
                    ("sfoc 0,225", replace(dB, sfoc=0.225)), ("reserva comb. 10 %", replace(dB, reserva_comb=0.10))]:
        r = cierre.cerrar(dd)
        print(f"{nom:36s} Delta {r['Delta']:.2f} t  MCR {r['P_MCR']:.0f} kW  comb {r['comb']['L_tanque']:.0f} L  KG {r['KG']:.2f}  LCG {r['LCG_frac']:.3f}")
    # sensibilidad a 95 kg/persona prácticos vs 75: ver carga.py (aporte 8x20 kg ya incluido); +20 kg/persona = +0,22 t en DW
    # --- Opcion A (alternativa, paramétrica): 18,5 m con Delta cerrado por Agente 4 ---
    dA = Diseno()
    A = caso("OPCION A  LOA 18,5 m (via art. 4.3.3) - alternativa", dA, Tprop=0.55)
