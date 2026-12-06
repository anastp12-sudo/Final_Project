"""C2-V18: efecto del grupo motor+reductor real (F49/F50) sobre Delta, LCG, KG, T (A3-150/A4-123/A3-164). Uso: python3 -I c2_v05_pesos_motor.py"""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c2_geom as CG
out = []
def P(s=""): print(s); out.append(s)
W0, L0, K0 = 32.908, 8.193, 1.787; x_g, z_g = 7.75, 1.299
c, e = CG.equil(W0, L0, K0); h = c.hidro_vertical(e["T"], e["th"]); P(f"Base C1: T {e['T']:.4f}, TPC {h['TPC']:.3f} t/cm")
P(f"C0 v13 motores+reductores: 1 038 kW x 2,85 = {1038*2.85/1000:.3f} t ; real: 2 x (1 624..1 750 + 350) = {2*(1624+350)/1000:.3f}..{2*(1750+350)/1000:.3f} t ; RC 2 x (1 945+350) = {2*(1945+350)/1000:.3f} t")
for nm, new in (("KC 1 624", 2*(1624+350)/1000), ("HE 1 750", 2*(1750+350)/1000), ("RC 1 945", 2*(1945+350)/1000)):
    dW = new-2.958; W1 = W0+dW; L1 = (W0*L0+dW*x_g)/W1; K1 = (W0*K0+dW*z_g)/W1
    c1, e1 = CG.equil(W1, L1, K1); P(f"  {nm}: dW +{dW:.3f} t ({dW/W0*100:+.1f} % Delta)  Delta {W1:.2f}  dLCG {L1-L0:+.3f}  dKG {K1-K0:+.3f}  dT(Lw/2) {(e1['T']-e['T'])*100:+.2f} cm  dasiento {e1['th']-e['th']:+.3f} gr   R +{dW/W0*100:.1f} % (R proporcional a Delta)  frac. del margen 3,54 t: {dW/3.54*100:.0f} %")
kg = lambda m, k: m/ (551)
P(f"kg/kW (a 551 kW): 1 624 -> {1624/551:.2f} ; 1 750 -> {1750/551:.2f}; RC 1 945 -> {1945/551:.2f} (A3/A4 2,95-3,18, 3,53)")
open(os.path.join(H, "salida", "c2_v05_pesos_motor.txt"), "w").write("\n".join(out)+"\n")
