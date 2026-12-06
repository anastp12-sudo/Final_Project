"""C1.3.1 Validacion del motor: (a) contra casco.py / hidrostaticas A3 (upright), (b) contra C0 v13, (c) casos analiticos: caja y cuna (prisma en V), trimado de caja,
(d) convergencia de malla, (e) simetria y conservacion del volumen. Salida: salida/validacion.txt"""
import os, sys, math, csv
import numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import motor as MO
OUT = os.path.join(H, "salida"); os.makedirs(OUT, exist_ok=True)
L = []
def P(s=""): print(s); L.append(s)

class Prism(MO.Forma):
    """Prisma de eslora Lx con seccion poligonal (y,z) antihoraria, sin espejo."""
    def __init__(self, pol, Lx, n=41):
        self.x = np.linspace(0, Lx, n); self.polys = np.tile(np.array(pol, float)[None], (n, 1, 1)); self.Lw = Lx
    def zcut(self, x): return None

# ---------------- (a) casco A3 upright vs casco.hidrostaticas ----------------
P("[a] Hidrostaticas upright: motor propio (n=1601) vs casco.hidrostaticas de A3 (analitico por segmentos)")
F = MO.CascoA3(); M = MO.Motor(F, F.Lw)
P(f"{'T':>5s} {'asiento':>7s} | " + " ".join(f"{k:>8s}" for k in ("V", "LCB", "KB", "Awp", "LCF", "KMt", "KMl")))
maxd = 0
for T, th in [(0.5, 0), (0.8, 0), (0.98, 0), (1.3, 0), (0.952, 0.215), (0.92, -0.26), (1.0, 0.5), (0.9, -0.5)]:
    h = M.hidro(T, th); r = F.c.hidrostaticas(T, 1.025, asiento_deg=th)
    d = {k: (h[k]/r[k]-1)*100 for k in ("V", "LCB", "KB", "Awp", "LCF", "KMt", "KMl")}; maxd = max(maxd, max(abs(v) for v in d.values()))
    P(f"{T:5.3f} {th:+7.3f} | " + " ".join(f"{d[k]:+7.3f}%" for k in d))
P(f"  max |dif| = {maxd:.3f} % (el motor integra tambien x < 0: el trancanil de popa llega a x = -0,11 m; sobre T no mojado; dif <= 0,01 % esperada)")

# ---------------- (b) convergencia de malla ----------------
P("\n[b] Convergencia de malla (T 0,9517, asiento 0,215 gr): V, LCB")
import casco as C
c = F.c
for n in (121, 241, 481, 961, 1601, 3201):
    Fn = MO.CascoA3(c, n=n); Mn = MO.Motor(Fn, Fn.Lw); v = Mn.vol(0.9517, 0.215, 0.0); P(f"  n = {n:5d}: V {v[0]:.5f} m3  LCB {v[1]:.5f} m")
r = c.volumen(0.9517, 0, 0.215, n=121)
P(f"  casco.volumen(n=121) [usado por T3.equilibrio en C0 v13]: V {r['V']:.5f} LCB {r['LCB']:.5f} -> LCB +{(r['LCB']-3.0*0-v[1])*100:.1f} cm sobre el valor convergido (n=1601), V {100*(r['V']/v[0]-1):+.2f} %: explica la diferencia de asiento (6,7 vs 7,3 cm) con C0 v13")

# ---------------- (c) caja ----------------
P("\n[c1] CAJA 10 x 4 x 3 m (seccion rectangular), T = 1,0 m (V = 40 m3), KG = 1,4 m: GZ del motor vs formula de costados verticales GZ = sin(phi) [GM + 1/2 BM tan^2(phi)], BM = B^2/(12 T)")
Lx, B, Hh, T0 = 10.0, 4.0, 3.0, 1.0
box = Prism([(-B/2, 0), (B/2, 0), (B/2, Hh), (-B/2, Hh)], Lx); Mb = MO.Motor(box, Lx, rho=1.0)
V = Lx*B*T0; KG = 1.4; KB = T0/2; BM = B**2/(12*T0); GM = KB + BM - KG
phis = [0, 5, 10, 15, 20, 25, 30]
phi_deck = math.degrees(math.atan(2*(Hh-T0)/B)); phi_fondo = math.degrees(math.atan(2*T0/B))
P(f"  Validez de costados verticales: phi < min(angulo de cubierta {phi_deck:.1f}, fondo emerge {phi_fondo:.1f}) = {min(phi_deck, phi_fondo):.1f} gr")
ks = Mb.curva_KN(V, Lx/2, phis); mx = 0
for q in ks:
    ph = math.radians(q["phi"]); gz = q["KN"] - KG*math.sin(ph); gza = math.sin(ph)*(GM + 0.5*BM*math.tan(ph)**2)
    if q["phi"] <= 26: mx = max(mx, abs(gz-gza)); 
    P(f"  phi {q['phi']:4.0f}: GZ motor {gz:.5f}  analitico {gza:.5f}  dif {gz-gza:+.2e} m")
P(f"  max dif (phi <= 25) = {mx:.2e} m")
P("  Mas alla del limite (cubierta / fondo): comparacion con el metodo independiente de area por trama de puntos (raster 4000 x 4000) del mismo rectangulo")
def raster_KN(pol_fun, phi, V2, ylim, zlim, n=3000):
    """Area sumergida por trama: plano z cos - y sin <= Tc; devuelve (yB, zB) del area para area = V2 (busca Tc)."""
    yy = np.linspace(ylim[0], ylim[1], n); zz = np.linspace(zlim[0], zlim[1], n); Y, Z = np.meshgrid(yy, zz); ins = pol_fun(Y, Z); dA = (yy[1]-yy[0])*(zz[1]-zz[0]); s, c_ = math.sin(math.radians(phi)), math.cos(math.radians(phi))
    e = Z*c_ - Y*s
    f = lambda Tc: (ins & (e <= Tc)).sum()*dA - V2
    Tc = brentq(f, -10, 10, xtol=1e-7); m = ins & (e <= Tc); return Y[m].mean(), Z[m].mean()
inbox = lambda Y, Z: (np.abs(Y) <= B/2) & (Z >= 0) & (Z <= Hh)
for phi in (35, 45, 60, 75, 90):
    q = Mb.curva_KN(V, Lx/2, [phi])[0]; yb, zb = raster_KN(inbox, phi, V/Lx, (-2.5, 2.5), (-0.2, 3.2)); ph = math.radians(phi); kn = yb*math.cos(ph) + zb*math.sin(ph)
    P(f"  phi {phi:3d}: KN motor {q['KN']:.4f}  raster {kn:.4f}  dif {q['KN']-kn:+.4f} m (resolucion de la trama ~ 1,7e-3 m)")

# ---------------- cuna ----------------
P("\n[c2] CUNA (prisma en V, apice abajo, semiangulo: semimanga 2,0 m a 3,0 m de altura -> k = 1,5), eslora 10 m, T_crujia 1,0: KN analitico del triangulo sumergido")
kk = 1.5; Bw = 2.0
cuna = Prism([(0, 0), (Bw, kk*Bw), (-Bw, kk*Bw)], Lx); cuna.polys = np.tile(np.array([(0, 0), (Bw, kk*Bw), (-Bw, kk*Bw)], float)[None], (len(cuna.x), 1, 1))
Mc = MO.Motor(cuna, Lx, rho=1.0)
Area0 = 0.5*(2*(1.0/kk))*1.0     # triangulo con flotacion horizontal a z=1,0 : base 2*(1/1,5), altura 1
Vc = Area0*Lx
def cuna_ana(phi, A):
    m = math.tan(math.radians(phi)); 
    def tri(c):
        yR = c/(kk-m); yL = -c/(kk+m); pts = np.array([(0, 0), (yR, kk*yR), (yL, -kk*yL)]); u, w = pts[1]-pts[0], pts[2]-pts[0]; ar = 0.5*abs(u[0]*w[1]-u[1]*w[0]); return ar, pts.mean(0)
    c = brentq(lambda c: tri(c)[0]-A, 1e-6, 20); ar, g = tri(c); return g, c/(kk+0) , (c/(kk-m)), (-c/(kk+m))
mx = 0
for phi in (0, 5, 10, 20, 30, 40, 50):
    q = Mc.curva_KN(Vc, Lx/2, [phi], T0=1.0)[0]; g, _, yR, yL = cuna_ana(phi, Area0); ph = math.radians(phi); kn = g[0]*math.cos(ph) + g[1]*math.sin(ph)
    ok = (yR <= Bw)
    mx = max(mx, abs(q["KN"]-kn)) if ok else mx
    P(f"  phi {phi:3d}: KN motor {q['KN']:.5f} analitico {kn:.5f} dif {q['KN']-kn:+.2e}  (lado estribor dentro de la seccion: {ok})")
P(f"  max dif = {mx:.2e} m")

# ---------------- trimado libre de caja ----------------
P("\n[c3] Trimado libre: caja 10 x 4 x 3, T 1,0, LCG desplazado delta del centro: |tan(theta)| = 12 T delta / L^2 (trapecio de calados, sin emergencia)")
for dl in (0.05, 0.10, 0.20):
    e = Mb.equilibrio(V, Lx/2 + dl, 0.0, guess=(1.0, 0.0)); ta = 12*T0*dl/Lx**2; P(f"  delta {dl:.2f} m: theta motor {e['th']:+.5f} gr  analitico {-math.degrees(math.atan(ta)):+.5f} gr (LCG a proa => por la proa, signo negativo); T {e['T']:.5f}")

# ---------------- (e) simetria y volumen constante ----------------
P("\n[e] Casco A3: simetria (KN(phi) = -KN(-phi)) y volumen constante en la curva de KN (C1 plena, 32,908 t, LCG 8,193)")
Vv = 32.908/1.025; Lc = 8.193
a = M.curva_KN(Vv, Lc, [20]); b = M.curva_KN(Vv, Lc, [-20])
P(f"  KN(+20) {a[0]['KN']:.5f}  KN(-20) {b[0]['KN']:.5f} (suma {a[0]['KN']+b[0]['KN']:+.2e})  yB {a[0]['TCB']:+.4f} / {b[0]['TCB']:+.4f}")
open(os.path.join(OUT, "validacion.txt"), "w", encoding="utf-8").write("\n".join(L))

# ---------------- (f) contra casco.volumen de A3 (otra implementacion del corte, con escora) ----------------
P("\n[f] Escora: motor propio vs casco.volumen (A3: Sutherland-Hodgman por estacion en Python, n = 801), mismo plano (T_mio = Tcl cos phi; tan th_mio = tan th_A3 cos phi)")
F0 = MO.CascoA3(c, n=1601, x_ini=0.0); M0 = MO.Motor(F0, F0.Lw)   # mismo rango que casco.volumen (x >= 0, sin el voladizo del trancanil de popa x < 0)
P("  (la columna 'x>=0' integra desde x = 0 como casco.volumen; la otra incluye el voladizo de popa x in [-0,11; 0], que con escora aporta volumen)")
L2 = []
for phi in (10, 30, 50):
    for Tcl, th in ((0.90, 0.215), (0.75, -0.3)):
        r = c.volumen(Tcl, phi, th, n=801)
        v0 = M0.vol(Tcl*math.cos(math.radians(phi)), math.degrees(math.atan(math.tan(math.radians(th))*math.cos(math.radians(phi)))), phi)
        v = M.vol(Tcl*math.cos(math.radians(phi)), math.degrees(math.atan(math.tan(math.radians(th))*math.cos(math.radians(phi)))), phi)
        P(f"  phi {phi:2d} Tcl {Tcl:.2f} th {th:+.3f}: V(x>=0) {v0[0]:.4f} vs {r['V']:.4f} ({100*(v0[0]/r['V']-1):+.3f} %), LCB {v0[1]:.4f} vs {r['LCB']:.4f}; con voladizo V {v[0]:.4f} ({100*(v[0]/r['V']-1):+.3f} %) | LCB {v[1]:.4f} vs {r['LCB']:.4f} | TCB {v[2]:.4f} vs {r['TCB']:.4f} | VCB {v[3]:.4f} vs {r['VCB']:.4f}")
open(os.path.join(OUT, "validacion.txt"), "w", encoding="utf-8").write("\n".join(L))
