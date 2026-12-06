"""A4-133/134: revision de A3-153..158. MCR requerida con la cadena de A3 (A3-155) y la de A4 (A4-128), grilla eta_o x P.
Reproducir: python3 -I c2_revision_a3_153_158.py -> c2_salida/c2_revision_a3_153_158.txt"""
import os, math
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "c2_salida"); L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)
PE0, PE_M = 416.0, 429.0      # kW, A4-119 calma 21 kn; con motor real R +3,5 % (A3-155)
etaM = 0.951                  # A4-122
INST, INST_RC = 1102.0, 1032.0
def mcr_A3(PE, eo, p): return PE/(eo*p)/etaM*1.15/0.90   # cadena A3-155 (un solo factor 1,15/0,90, sin separar sucio)
P("== (1) Cadena A3-155: MCR = PE/(eta_o P)/eta_M x 1,15/0,90 [kW totales]; cubre si <= 1102 ==")
P("   PE 416 kW (A4-119) | PE 429 kW (motor real)")
for eo in (0.58, 0.60, 0.62, 0.64, 0.66):
    for p in (0.82, 0.85, 0.88, 0.925):
        a, b = mcr_A3(PE0, eo, p), mcr_A3(PE_M, eo, p)
        P(f"eta_o {eo:.2f} P {p:.3f}: {a:6.0f} ({100*(a/INST-1):+5.1f} %) | {b:6.0f} ({100*(b/INST-1):+5.1f} %)")
P("\n== (2) Descomposicion de eta_o (A4-127): B5-95 D0,90 libre 0,686; x psi 0,966 [EST A4-30] = 0,662 (0,659 servicio) ==")
eo_free = 0.686
for nom, f in (("libre B-series (Re 2e6, sin cavit.)", 1.0), ("x psi 0,966", 0.966), ("x psi x rugosidad/espesor 0,97 [EST]", 0.966*0.97),
               ("banda baja A4-125 (x0,92 s/ psi)", 0.92), ("psi x banda baja", 0.966*0.92)):
    P(f"  {nom:42s}: eta_o {eo_free*f:.3f}")
P("  Doble conteo psi (A3-154): NPL (P) ya incluye ejes 5-12,5 gr; psi 13,8 -> exceso 1,3 gr x 0,25 %/gr = 0,3 %; mantener 0,966 es conservador (-3,1 %).")
P("\n== (3) Ventilacion/cavitacion: penalizaciones supuestas sobre eta_o de servicio (NO hay fuente; rotulo [EST]) ==")
for pen in (0.0, 0.03, 0.06, 0.10):
    P(f"  eta_o 0,659 x (1-{pen:.2f}) = {0.659*(1-pen):.3f}")
P("\n== (4) Candidatos de MCR (kW totales, PE 429 motor real, cadena A3-155) ==")
cand = {"A4-128 original (eta_o .659, P .925 M)": (0.659, 0.925), "eta_o .659, P .85 (A3)": (0.659, 0.85),
        "eta_o .62 (-6 %), P .85  [PRUDENTE]": (0.62, 0.85), "eta_o .62, P .82 (extremo bajo A2)": (0.62, 0.82),
        "eta_o .58 (C0), P .85 (A3-155)": (0.58, 0.85)}
for k, (eo, p) in cand.items():
    v = mcr_A3(PE_M, eo, p)
    P(f"  {k:42s}: eta_o*P {eo*p:.3f} -> {v:6.0f} kW ({100*(v/INST-1):+5.1f} % vs 1102; {100*(v/INST_RC-1):+5.1f} % vs 1032)")
P("  Cadena A4-128 (separa 90 %MCR prueba / 95 % servicio severo, 906 kW) NO duplica el 1,15 con el sucio: con eta_o.P de A3 (0,493) rinde:")
v4 = 906*(0.659*0.925)/(0.62*0.85)*(429/416)
P(f"  906 x (0,6096/0,527) x 1,031 = {v4:.0f} kW")
P("\n== (5) Eje portahelice (A3-157, F54 [NV]) chequeo de torsion ==")
for n in (770, 844):
    Q = 551e3/(2*math.pi*n/60)
    for d in (0.080, 0.100):
        P(f"  n {n} rpm Q {Q/1e3:.2f} kN.m d {1000*d:.0f} mm tau {16*Q/(math.pi*d**3)/1e6:.1f} MPa")
P("  Maza: d_eje 100 mm x 1,6-1,8 = 160-180 mm vs maza B-series 0,18 D = 162 mm: justo [EST]")
open(os.path.join(OUT, "c2_revision_a3_153_158.txt"), "w").write("\n".join(L))
