"""A4-53: opciones de tanque de combustible para v9 (hueco >= 0,50 m: z2 <= 1,857 fijo). Ejecutar: python3 -I tanque_v9.py (desde esta carpeta)."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tanques"))
from tanques import Espacio
import layout_A4 as L
D = json.load(open(L.RUTA_A3))
zf = {z["id"]: z for z in D["tanques"]}["TF_E"]
kf = dict(fluido="gasoil", rho=0.85, material="Al")
Z2 = 1.857
def util(x1, x2, yi):
    e = Espacio("C", x1, x2, yi, zf["y_exterior_max"], 0.0, Z2, **kf, n_x=31)
    return e.V_geom, e.V_util * 1000, e.m_llena if hasattr(e, "m_llena") else None
print("opcion                         V_geom c/u [L]  util total [L]  (x1,x2,y_int; z2 1,857)")
for nom, a in {"v8 (4 150)": (2.5, 5.05, 1.87), "A3: x2 5,15": (2.5, 5.15, 1.87), "x2 5,20": (2.5, 5.20, 1.87),
               "x2 5,10 + y_int 1,80": (2.5, 5.10, 1.80), "x1 2,45, x2 5,15": (2.45, 5.15, 1.87),
               "x2 5,15 + y_int 1,80": (2.5, 5.15, 1.80), "x2 5,05, y_int 1,70": (2.5, 5.05, 1.70)}.items():
    Vg, Vu, _ = util(*a)
    print(f"{nom:30s} {Vg*1000:10.1f} {2*Vu:14.1f}   cofferdam BH2 (5,5): {5.5-a[1]:.2f} m; BH1(2,0): {a[0]-2.0:.2f}; corredor BAT: {0.72+(1.87-a[2]):.2f}")
# reserva con consumos: A4 v8, F (parab A4), E (parab+rails 0,85), A3 +0,8 %
print("\nReserva = util/(300 MN * q) - 1")
for tk in (4150, 4300, 4330):
    print(tk, {k: f"{100*(tk/(300*q)-1):.1f} %" for k, q in {"v8 11,52": 11.52, "A3 11,61": 11.61, "F parab 11,61": 11.61, "A3 cadena+parab 11,70": 11.70, "E rails+parab 11,88": 11.88, "E x1,008 (A3) 11,98": 11.98}.items()})
print("\nAlternativa B (cofferdam BH2 0,45 m): x 2,5-5,05, y_int variable")
for yi in (1.87, 1.84, 1.82):
    print(f"y_int {yi}: util total {2*util(2.5,5.05,yi)[1]:.1f} L; corredor a BAT {0.72-(1.87-yi):.2f} m")
