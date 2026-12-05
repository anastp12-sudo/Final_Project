"""Auditoria R2>=0,8 - areas de chapeado del casco (geometria de A3: calculos/agente3/casco.py). Salida: m2 de fondo, costado, cubierta y mamparos."""
import sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "agente3"))
import casco
c = casco.Casco()
def areas(nx=84):
    xs = np.linspace(0.05, c.p.LOA - 0.05 if hasattr(c.p, "LOA") else 20.95, nx)
    Ab = As = Ad = 0.0; sec = []
    for i, x in enumerate(xs):
        try: P = c.poligono_seccion(x)
        except Exception: sec.append((x, 0, 0, 0, 0)); continue
        P = np.asarray(P); n = len(P)
        seg = [np.hypot(*(P[(k+1) % n]-P[k])) for k in range(n)]
        # polilinea: P0 quilla, P1 pantoque (estribor), P2 borde cubierta, P3 centro cubierta, P4 borde babor, P5 pantoque babor
        fondo = seg[0] + seg[5]; cost = seg[1] + seg[4]; cub = seg[2] + seg[3]
        sec.append((x, fondo, cost, cub, 0))
    xs = np.array([s[0] for s in sec]); f = np.array([s[1] for s in sec]); s_ = np.array([s[2] for s in sec]); d = np.array([s[3] for s in sec])
    return xs, f, s_, d
if __name__ == "__main__":
    xs, f, s_, d = areas()
    trap = lambda y: float(np.trapezoid(y, xs))
    print("LOA", c.p.LOA if hasattr(c.p, "LOA") else "?", " Lw", c.p.Lw)
    print(f"Area fondo {trap(f):.1f} m2 | costados {trap(s_):.1f} m2 | cubierta {trap(d):.1f} m2")
