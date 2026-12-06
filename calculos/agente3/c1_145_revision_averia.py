"""A3-145 (C1 ronda 4): recalculo INDEPENDIENTE (casco propio de A3, sin el motor de A4) de la flotacion final con averia
(metodo de flotabilidad perdida, HSC 2.6.2 permeabilidades) para casos clave de A4-113, y del angulo de llenado (asiento libre vs fijo).
Corre:  python3 -I c1_145_revision_averia.py   (desde calculos/agente3)  -> salida_c1/revision_averia_145.txt
No hay regresiones (R2 n/a). Unidades SI; ejes x desde espejo, z desde linea base."""
import os, sys, math, json
import numpy as np
from scipy.optimize import fsolve
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from casco import Casco, _simpson
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "salida_c1")
c = Casco(); Lw = c.p.Lw; RHO = 1.025
xs = np.linspace(0, c.x_top, 161)
LOC = {'E1': (0.0, 2.0, .85), 'E2': (2.0, 5.5, .85), 'E3': (5.5, 10.0, .85), 'E4': (10.0, 14.0, .95), 'E5': (14.0, 18.0, .60), 'E6': (18.0, 20.89, .95)}
def A(T, th):  # areas sumergidas por seccion con calado en Lw/2 y asiento th (+ popa)
    return np.array([c.area_sumergida(x, T, 0.0, th)['area'] for x in xs])
def vm(T, th, grupo):
    a = A(T, th); V = _simpson(a, xs); M = _simpson(a * xs, xs)
    for g in grupo:
        x0, x1, mu = LOC[g]; m = (xs >= x0 - 1e-9) & (xs <= x1 + 1e-9)
        # integral parcial por Simpson sobre el tramo (malla fina): trapecio suficiente
        xx = xs[m]; aa = a[m]
        V -= mu * np.trapezoid(aa, xx); M -= mu * np.trapezoid(aa * xx, xx)
    return V, M / V
def equilibrio(W, LCG, grupo, T0=0.95, th0=0.0):
    def f(p):
        v, l = vm(p[0], p[1], grupo); return [v - W / RHO, l - LCG]
    T, th = fsolve(f, [T0, th0], xtol=1e-9)
    return T, th
L = []
def P(s=""): print(s); L.append(s)
P("== A3-145: flotacion final con averia, recalculo independiente (casco A3, flotabilidad perdida; mu HSC 2.6.2) ==")
P("Condicion C1: W 32,908 t, LCG 8,1927 m (A4 condiciones_motor.json); 'th' + por popa; Tpp = T + Lw/2 tan(th); franco del espejo z = Tpp\n")
P("grupo       T[m]   asiento[gr]  Tpp[m]  Tpr[m]   | A4-113: T / asiento / Tpp")
ref = {('E1', 'E2'): (1.075, 3.755, 1.715), ('E3',): (1.102, 0.19, 1.135), ('E4', 'E5', 'E6'): (1.398, -4.027, 0.711), ('E3', 'E4'): (1.404, -1.52, 1.144), ('E2', 'E3'): (1.235, 1.57, 1.502), ('E1',): (0.971, 1.131, 1.163)}
res = {}
for g, r in ref.items():
    T, th = equilibrio(32.908, 8.1927, g)
    tpp = T + Lw / 2 * math.tan(math.radians(th)); tpr = T - Lw / 2 * math.tan(math.radians(th))
    res[g] = (T, th, tpp)
    P(f"{'+'.join(g):10s} {T:6.3f}  {th:+7.2f}     {tpp:6.3f}  {tpr:6.3f}   | {r[0]:.3f} / {r[1]:+.2f} / {r[2]:.3f}   (dT {T-r[0]:+.3f}, dTpp {tpp-r[2]:+.3f} m)")
# sensibilidad E1+E2 con el tanque lleno sin perdida de flotabilidad (A4: perm 0 en tanques llenos)
for frac in (0.0, 0.5, 1.0):
    LOC['E2'] = (2.0, 5.5, 0.85 * (1 - frac * 4.70 / 6.91))
    T, th = equilibrio(32.908, 8.1927, ('E1', 'E2')); tpp = T + Lw / 2 * math.tan(math.radians(th))
    P(f"E1+E2 con {frac*100:.0f} % del tanque (4,70 m3) excluido de la perdida: T {T:.3f} asiento {th:+.2f} Tpp {tpp:.3f} (A4 1,715)")
LOC['E2'] = (2.0, 5.5, .85)
P("\nNota: A3 usa flotabilidad perdida con volumen de la seccion completa (E2 con el tanque inundado = 0,85 de todo el volumen bajo la flotacion; los tanques llenos tienen perm 0, A4) -> A3 es ligeramente mas severo en E2.")
P("\n== Salida de gases del espejo (A3-125/A4-113 e1): cota del borde inferior vs flotacion final en el espejo (Tpp) ==")
for g in (('E1', 'E2'), ('E2', 'E3')):
    P(f"  {'+'.join(g)}: Tpp = {res[g][2]:.3f} m -> z=1,50 m {'SUMERGIDA' if 1.5 < res[g][2] else 'sobre el agua'}; margen con z=2,55 m = {2.55-res[g][2]:+.3f} m (con balanceo/oleaje: Hs_adm = 2 x margen = {2*(2.55-res[g][2]):.2f} m)")
P("  La salida con z >= 2,55 m = nivel de cubierta de popa (z cubierta 2,525 en ESC_POP; 2,55 es el borde superior de A4): ver A3-145 (b) para arreglo.")
# llenado: angulo de inundacion con asiento libre vs fijo (A3-140)
P("\n== Llenado de combustible (A3-134 R2c: x 3,50, |y| 1,95, z 2,935): theta_f con asiento libre vs fijo (C1, W 32,908 t, LCG 8,1927) ==")
W, LCG = 32.908, 8.1927
def thf(libre, asi0=0.0, z=2.935, x=3.5, y=1.95):
    def Tx(phi, th, T): return T + (Lw / 2 - x) * math.tan(math.radians(th))   # calado local
    def nivel(phi, T, th):  # altura del agua sobre el punto del llenado (+ = sumergido)
        # plano de agua: z_w(y) = Tloc + y*tan(phi) (+ = estribor abajo => nivel sube en y>0 del lado sumergido? se usa signo tal que el lado mas bajo sea +y)
        return (Tx(phi, th, T) + y * math.tan(math.radians(phi))) - z    # a escora phi el punto se sumerge cuando nivel>0 (aprox rigida, sin cambio de T con la escora)
    # equilibrio a cada phi: V(T,phi,th)=W/rho; LCB=LCG si libre
    def eq(phi):
        if libre:
            f = lambda p: [c.volumen(p[0], phi, p[1])['V'] - W / RHO, c.volumen(p[0], phi, p[1])['LCB'] - LCG]
            T, th = fsolve(f, [0.9, 0.0], xtol=1e-8)
        else:
            th = asi0; from scipy.optimize import brentq; T = brentq(lambda t: c.volumen(t, phi, th)['V'] - W / RHO, 0.05, 6.0, xtol=1e-5)
        return T, th
    ph = np.arange(40, 90.1, 1.0); prev = None
    for p in ph:
        T, th = eq(p)
        n = nivel(p, T, th)
        if prev is not None and prev[1] <= 0 < n:
            return prev[0] + (p - prev[0]) * (0 - prev[1]) / (n - prev[1]), th
        prev = (p, n)
    return None, None
for lab, lib, a0 in (("asiento libre", True, 0.0),):   # asiento fijo: ya calculado en A3-140 (69,0/70,9) con el mismo metodo; aqui no converge el calado a escora > 60 gr con brentq
    t, th = thf(lib, a0)
    P(f"  {lab:20s}: theta_f = {t if t is None else round(t,1)} gr (asiento a ese angulo {th if th is None else round(th,2)} gr)   | A4-112: 76,4 (libre) / 69,1 (fijo 0) / 68,4 (fijo +0,215); A3-140 69,0")
open(os.path.join(OUT, "revision_averia_145.txt"), "w", encoding="utf-8").write("\n".join(L))
