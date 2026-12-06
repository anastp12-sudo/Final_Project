"""C1-V (validacion del motor propio de A7 con casos analiticos): caja 10x4x3 (T 1,0, KG 1,4) y cuna (prisma en V, k = 1,5).
Referencias analiticas:
  caja (costados verticales): GZ = sin(phi) [GM + 1/2 BM tan^2 phi], BM = B^2/(12 T), valida para phi < min(atan((D-T)/(B/2)), atan(2T/B)) = 26,6 gr
  cuna: triangulo sumergido (apice K) cortado por la linea de flotacion; KN = (B-K).(cos phi, sin phi); area, centroide cerrados.
"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a7_motor as M
L = []
def P(s=""): print(s); L.append(s)
def prisma(hc, zc, hd, zd, zcc, x0=0.0, x1=10.0):
    xs = np.array([x0, (x0+x1)/2, x1]); one = np.ones(3)
    return (xs, dict(zk=0*one, hc=hc*one, zc=zc*one, hd=hd*one, zd=zd*one, zcc=zcc*one)), (x0, x1)
# ---------------- caja ----------------
data, xr = prisma(2.0, 0.0, 2.0, 3.0, 3.0)
caja = M.Casco(N=801, data=data, xrange=xr, transom=False)
Lc, B, D, T, KG = 10.0, 4.0, 3.0, 1.0, 1.4
V0 = Lc*B*T; G = (Lc/2, 0.0, KG)
BM = B**2/(12*T); GM = T/2 + BM - KG
P("[1] CAJA 10 x 4 x 3 m, T 1,0 m, KG 1,4 m (V = 40 m3); GZ motor A7 vs formula de costados verticales (validez phi < 26,6 gr)")
mx = 0
for ph in (0, 5, 10, 15, 20, 25):
    e = caja.equilibrio(V0, G, ph, guess=(1.0, 0.0))
    an = np.sin(np.radians(ph))*(GM + 0.5*BM*np.tan(np.radians(ph))**2)
    mx = max(mx, abs(e["GZ"]-an)); P(f"  phi {ph:3d}: GZ motor {e['GZ']:.5f}  analitico {an:.5f}  dif {e['GZ']-an:+.2e} m (th {e['th']:+.1e})")
P(f"  max dif (phi <= 25) = {mx:.2e} m")
P("  Mas alla (35-90 gr: cubierta sumergida / fondo emergido): KN contra integracion por trama de puntos 3000 x 3000 (metodo distinto)")
def kn_trama(ph, V0, n=3000):
    # recorta el rectangulo [-2,2] x [0,3] por la linea n.p<c con volumen constante, por trama y biseccion
    yy = (np.arange(n)+0.5)/n*4-2; zz = (np.arange(n)+0.5)/n*3
    Y, Z = np.meshgrid(yy, zz); dA = (4/n)*(3/n)
    nvec = (-np.sin(np.radians(ph)), np.cos(np.radians(ph)))
    s = nvec[0]*Y + nvec[1]*Z
    lo, hi = s.min(), s.max()
    for _ in range(60):
        c = 0.5*(lo+hi); A = (s < c).sum()*dA
        if A < V0/Lc: lo = c
        else: hi = c
    m = s < c; A = m.sum()*dA
    yb = Y[m].sum()*dA/A; zb = Z[m].sum()*dA/A
    return yb*np.cos(np.radians(ph)) + zb*np.sin(np.radians(ph))
mx2 = 0
for ph in (35, 45, 60, 75, 90):
    e = caja.equilibrio(V0, (Lc/2, 0.0, 0.0), ph, guess=(1.0, 0.0))
    kn = e["GZ"]; kt = kn_trama(ph, V0)
    mx2 = max(mx2, abs(kn-kt)); P(f"  phi {ph:3d}: KN motor {kn:.4f}  trama {kt:.4f}  dif {kn-kt:+.4f} m (resolucion ~ 1,3e-3 m)")
# ---------------- cuna ----------------
data, xr = prisma(1.0, 1.5, 2.0, 3.0, 3.0)
cuna = M.Casco(N=801, data=data, xrange=xr, transom=False)
Tcl = 1.0; hw = 2.0/3.0*Tcl*1.0   # semimanga a z = 1: 2/3
Ac = hw*Tcl; V0 = Ac*10.0
P("\n[2] CUNA (apice en la quilla, semimanga 2,0 a z 3,0; k = 1,5), T crujia 1,0, eslora 10: KN motor vs triangulo sumergido analitico")
u1 = np.array([2.0, 3.0]); u2 = np.array([-2.0, 3.0]); l = np.hypot(2, 3); u1 /= l; u2 /= l
mx3 = 0
for ph in (0, 5, 10, 20, 30, 40, 50):
    ph_r = np.radians(ph); nv = np.array([-np.sin(ph_r), np.cos(ph_r)])
    # triangulo K, s1 u1, s2 u2 con s_i = c/(n.u_i): area = 1/2 s1 s2 |u1 x u2|
    cr = abs(u1[0]*u2[1]-u1[1]*u2[0]); k = 0.5*cr/((nv@u1)*(nv@u2))
    c = np.sqrt(Ac/k); s1 = c/(nv@u1); s2 = c/(nv@u2)
    ok = s1 <= l and s2 <= l
    Bc = (s1*u1 + s2*u2)/3.0
    kn = Bc[0]*np.cos(ph_r) + Bc[1]*np.sin(ph_r)
    e = cuna.equilibrio(V0, (5.0, 0.0, 0.0), ph, guess=(1.0, 0.0))
    mx3 = max(mx3, abs(e["GZ"]-kn)); P(f"  phi {ph:3d}: KN motor {e['GZ']:.5f}  analitico {kn:.5f}  dif {e['GZ']-kn:+.2e} m  (triangulo valido: {ok})")
P(f"  max dif cuna = {mx3:.2e} m")
# ---------------- trimado libre de la caja ----------------
P("\n[3] Trimado libre de la caja (G a delta de proa del centro): con G rigido a KG sobre la quilla el equilibrio exige (xB-xG) = -(KG-KB) tan(th):")
P("    |tan th| = delta / (L^2/(12 T) - (KG - KB)); con KG = KB (G a la altura de B) se reduce a 12 T delta / L^2 (formula de A4)")
for kg in (0.5, 1.4):
    for dl in (0.05, 0.10, 0.20):
        e = caja.equilibrio(V0=40.0, G=(Lc/2+dl, 0.0, kg), ph_deg=0.0, guess=(1.0, 0.0))
        th = np.degrees(np.arctan(dl/(Lc**2/(12*T) - (kg - T/2))))
        P(f"  KG {kg:.1f} delta {dl:.2f} m: th motor {e['th']:+.5f} gr (signo - = por proa)  analitico {-th:+.5f}  dif {e['th']+th:+.1e} gr")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "salida_v00_analitico.txt"), "w").write("\n".join(L))
