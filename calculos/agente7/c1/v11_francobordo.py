"""C1-V27/28: francobordo OM 5/03 Ap. I (2.3, 2.4.2, 5.3-5.8) desde offsets + marcas + Fb en Ppr; ejemplos 1-3 del cuadernillo (6.3-6.5)."""
import os, sys, csv, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7_motor as M
from v01_cargas import cargas
c = M.Casco(1601); S = c.S
print("claves casco", list(S.keys())[:12], c.x[:3], c.x[-3:])
x = c.x; zd = S["zd"]; zk = S["zk"]
imin = int(np.argmin(zd)); print("D min trancanil", zd.min(), "en x", x[imin], " zd en x=9.75", np.interp(9.75, x, zd), " en Ppr x=20.313", np.interp(20.313, x, zd), " x=19.5", np.interp(19.5, x, zd))
for xx in (10.356, 10.0, 9.75): print("zd en", xx, np.interp(xx, x, zd), "zk", np.interp(xx, x, zk))
Dmin = zd.min(); wl = 0.85 * Dmin; print("0,85 Dmin =", wl)
# roda: cara proel en z = wl: buscar en el centro (crujia) la x maxima donde la quilla/proa esta por debajo de wl
d = M.cargar_offsets() if False else None
rows = [r for r in csv.DictReader(open(M.OFF))]
roda = [r for r in rows if r["cuaderna"] == "roda"]; print("roda:", [(r["punto"], r["x_m"], r["z_m"]) for r in roda])
c0 = [r for r in rows if r["cuaderna"] == "0"]; print("espejo(c0):", [(r["punto"], r["x_m"], r["z_m"]) for r in c0])
# espejo: plano inclinado 4 gr por (0, z 0,98)
x_esp = 0.0 + (wl - 0.98) * np.tan(M.RAKE) * -1.0
print("x espejo a wl (rake 4 gr, tope hacia popa) ~", x_esp)
for L85, xf in ((20.390, 20.313),):
    print("L85 (A3) ->", 0.96 * L85, " roda-mecha", xf - 0.40)
# formula 2.3 y 2.4.2 con D, L del cuadernillo
def fb(D, L): return D * L / (11.247 * L - 72.556) * 1e3
for D, L in ((2.461, 19.913), (2.455, 19.913), (2.461, 19.574), (2.461, 19.5), (2.471, 19.913)): print(f"Fb_geom D {D} L {L}: {fb(D, L):.2f} mm")
print("H_B", 0.09 * 19.913 * (1 + 19.913 / -270), "con L 19,574:", 0.09 * 19.574 * (1 + 19.574 / -270))
print("4-17 4.3.1.2: ", 75 * 19.5 + 230)
# francobordo en Ppr real: zd(x=19.5?) y 3,050
print("zd(19.5) =", np.interp(19.5, x, zd), " Fb = zd - Tpr")
tabla = {"C1": (0.915, 2135), "C2": (0.906, 2144), "C4": (0.935, 2115), "C5": (0.961, 2089), "C7": (0.941, 2110)}
for k, (tpr, f) in tabla.items(): print(k, "3,050-Tpr =", round((3.050 - tpr) * 1000), "informe", f, "  (rel", round((3.050 - tpr) * 1000 / 1692.5, 3), ")")
print("---- roda a 0,85 D")
xs = c.x; zk_ = S["zk"]
# linea de quilla/roda: x donde zk = wl, ultima cruce
i = np.where(zk_ > wl)[0][0]; xr = np.interp(wl, [zk_[i-1], zk_[i]], [xs[i-1], xs[i]]); print("x roda en z", wl, "=", xr, " (A3: 20,313)")
L85 = xr - x_esp; print("L85 =", L85, " 0,96 L85 =", 0.96 * L85, " roda-mecha(0,40) =", xr - 0.40)
L = max(0.96 * L85, xr - 0.40); print("L =", L, " Fb_geom =", fb(2.461, L), " centro L:", (xr + 0.40) / 2)
D = np.interp((xr + 0.4) / 2, x, zd) + 0.006; print("D = ", D, " Fb =", fb(D, L), " con D sobre quilla (-zk):", fb(D - np.interp((xr+0.4)/2, x, S['zk']), L))
print("H_B", 0.09 * L * (1 + L / -270))
print("altura de proa C1: zd(Ppr)=", np.interp(xr, x, zd), " - T(FP) 0,912 =", np.interp(xr, x, zd) - 0.912, " /H_B:", (np.interp(xr, x, zd) - 0.912) / (0.09 * L * (1 + L / -270)))
# francobordo real en centro (x 10,356) para C1: T medio 0,952 con asiento: calado en x
import json
G = json.load(open(os.path.join(H, "salida", "gz_a7.json")))
th = np.radians(G["C1"][0]["th"]); T = G["C1"][0]["T"]
zw = lambda xx: T - (xx - 9.75) * np.tan(th)   # + popa => th>0 hunde popa: signo a verificar
print("C1 T", T, "th", G["C1"][0]["th"], " Tpp/Tpr:", T + 9.75*np.tan(th), T - 9.75*np.tan(th))
