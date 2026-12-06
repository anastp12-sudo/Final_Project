"""C2-V17: cobertura/inmersion de la helice (D 0,90, hub x 1,30, z 0,152, eps 7,85 gr) por condicion, con mi motor de casco (libre trimado).
Uso: python3 -I c2_v04_inmersion.py"""
import os, sys, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c2_geom as CG
d = json.load(open(os.path.join(H, "..", "c1", "salida", "cargas_a7.json"))); out = []
def P(s=""): print(s); out.append(s)
D = 0.90; zh = 0.152; xh = 1.30; eps = np.radians(7.85)
P("cond | W t | LCG | T(Lw/2) | asiento gr | z flot en x 1,30 | cobertura punta sup. m | /D | h_eje (z fl - zh) m")
for c in ("C1", "C5", "C7", "L0"):
    r = d[c]; g = CG.geom(r["W"], r["LCG"], r["KG"]); th = np.radians(g["th"])
    zfl = g["T"] + (9.75-xh)*np.tan(th)
    cov = zfl - (zh + D/2*np.cos(eps)); P(f"{c} | {r['W']:.3f} | {r['LCG']:.3f} | {g['T']:.4f} | {g['th']:+.3f} | {zfl:.3f} | {cov:.3f} | {cov/D:.2f} D | {zfl-zh:.3f}")
P("A3-149: C1 0,981 / 0,383 m = 0,43 D ; C5 0,876 / 0,31 D ; C7 0,853 / 0,255 m = 0,28 D ; L0 0,858 / 0,29 D. Dinamica 21 kn ~ 0,20 m = 0,23 D [EST A3]")
# capa limite: delta turbulento bajo el fondo
V = 21*0.514444; nu = 1.188e-6
for L in (14.0, 18.0):
    Re = V*L/nu; P(f"capa limite turbulenta placa plana a {L:.0f} m de la proa: delta = 0,37 x Re^-0,2 = {0.37*L*Re**-0.2:.3f} m (A4 0,13 m; huelgo punta-casco 0,18-0,198 m)")
open(os.path.join(H, "salida", "c2_v04_inmersion.txt"), "w").write("\n".join(out)+"\n")
