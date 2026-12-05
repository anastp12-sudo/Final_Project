"""A3-88: verificacion independiente del cierre v10 de A4 (A4-69) con casco.py y los centros de A3 (arreglo con la caja motor subida 0,08 m).
Reproducir: python3 c04_arreglo.py && python3 c04_cierre_trim.py && python3 c06_cierre_v10_A3.py   (salida: salida_c04/cierre_v10_A3.txt)
Define las dos 'T': T0 = calado a quilla paralela para Delta (casco.calado_para_delta, definicion A3-84) y T(Lw/2) = (Tpp+Tpr)/2 con el asiento de equilibrio (definicion A4)."""
import os, sys, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import numpy as np, casco as C
c = C.Casco(); Lw = c.p.Lw
R = json.load(open(os.path.join(H, "salida_c04", "cierre_trim_c04.json")))
L = []
def P(s): print(s); L.append(s)
A4 = dict(W=34.489, LCG=8.211, KG=1.864, T=0.969, asiento_cm=7.4, GM0=2.787)
r = R[0]; W = r["W"]
T0 = c.calado_para_delta(W); h0 = c.hidrostaticas(T0, C.RHO_SW)
th = np.radians(r["th"])
P("Plena carga v10 (A3: casco.py + centros de A3, margen de rosca SUMA 28,694 t)")
P(f"  Delta {W:.3f} t (A4 {A4['W']}) | LCG {r['LCG']:.3f} m (A4 {A4['LCG']}; dif {r['LCG']-A4['LCG']:+.3f} m) | KG {r['KG']:.3f} m (A4 {A4['KG']}; dif {r['KG']-A4['KG']:+.3f})")
P(f"  T(Lw/2) con asiento = {r['T']:.4f} m (A4 {A4['T']}) ; Tpp {r['Tpp']:.3f} / Tpr {r['Tpr']:.3f} ; asiento {np.degrees(th):+.3f} grados = {-r['trim_cm']:.1f} cm por popa (A4 {A4['asiento_cm']} cm)")
P(f"  T0 a quilla paralela (calado_para_delta) = {T0:.4f} m  -> T0 - T(Lw/2) = {1000*(T0-r['T']):.1f} mm")
P(f"  Explicacion de los 6 mm: A3-84 (T 0,975) uso T0 (flotacion SIN asiento, derivada de Delta 34,49 t); A4 usa T(Lw/2) con el asiento de equilibrio. Con asiento 0,2 grados el volumen se redistribuye (LCF {h0["LCF"]:.2f} m = {h0["LCF"]/Lw:.3f} Lw, a popa de Lw/2: con asiento por popa T(Lw/2) < T0; dT = asiento x (Lw/2 - LCF)); no es una discrepancia de pesos. Con la MISMA definicion A3 y A4 difieren {1000*abs(r['T']-A4['T']):.0f} mm.")
P(f"  KMt con asiento {r['KMt']:.3f} m ; GMt solido con asiento {r['GM']:.3f} m (A4 con asiento 2,919); sin asiento {h0['KMt']-r['KG']:.3f} m (A4 {A4['GM0']})")
P(f"  LCG-LCB {r['dif']:+.3f} m = {100*r['dif']/Lw:+.2f} % Lw (A4 -0,95 %) ; criterio asiento <= 0,5 grados: {'cumple' if abs(np.degrees(th))<=0.5 else 'NO cumple'}")
open(os.path.join(H, "salida_c04", "cierre_v10_A3.txt"), "w").write("\n".join(L) + "\n")
