"""A7 C5v3: distancias entre cajas en E1 (BI1, waterlift, servos) y cielo (zd - 0,15). Datos: arreglo_general.json (sistemas_c5.componentes, equipos)."""
import json, os, sys, math, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H, "..", ".."))
D = json.load(open(os.path.join(R, "agente3", "salida_c04", "arreglo_general.json")))
J = D["sistemas_c5"]["componentes"]; EQ = {e["id"]: e for e in D["equipos"]}
sys.path.insert(0, os.path.join(H, "..", "v14")); sys.path.insert(0, os.path.join(H, "..", "c1"))
import a7v14 as V14
cas = V14.CascoT(801); zd = lambda x: float(np.interp(x, cas.x, cas.S["zd"]))
box = lambda k: tuple(J[k]["caja"]) if k in J else (EQ[k]["x0"], EQ[k]["x1"], EQ[k]["y0"], EQ[k]["y1"], EQ[k]["z0"], EQ[k]["z1"])
def d(a, b):
    dx = max(a[0]-b[1], b[0]-a[1], 0); dy = max(a[2]-b[3], b[2]-a[3], 0); dz = max(a[4]-b[5], b[4]-a[5], 0); return math.sqrt(dx*dx+dy*dy+dz*dz), (dx, dy, dz)
L = []
for a, b in (("BI1", "WL_E"), ("BI1", "SERVO_E"), ("WL_E", "SERVO_E"), ("BI1", "SERVO_B")):
    r, c = d(box(a), box(b)); L.append(f"{a}-{b}: distancia 3D {r:.3f} m (dx {c[0]:.2f} dy {c[1]:.2f} dz {c[2]:.2f})")
b = box("BI1"); L.append(f"cielo sobre BI1: zd(x 1,3..2,0) = {zd(1.3):.3f}..{zd(2.0):.3f} - 0,15 - tope BI1 {b[5]} = {zd(2.0)-0.15-b[5]:.3f} .. {zd(1.3)-0.15-b[5]:.3f} m (A3 0,72)")
w = box("WL_E"); L.append(f"cielo sobre waterlift (x 0,4-1,2): {zd(1.2)-0.15-w[5]:.3f} .. {zd(0.4)-0.15-w[5]:.3f} m (A4 0,26 hasta cielo)")
e = box("BI1"); L.append(f"BI1 a la abertura ESC_POP (x 0,9-1,5, |y|<=0,3): dx {e[0]-1.5:+.2f} m (solapa en y 0,30: caja BI1 y 0,30-0,75 vs abertura y<=0,30: contacto en y)")
print("\n".join(L)); open(os.path.join(H, "salida", "c5_09_e1.txt"), "w").write("\n".join(L))
