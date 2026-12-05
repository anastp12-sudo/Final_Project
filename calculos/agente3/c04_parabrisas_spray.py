"""A3-63/64 - Parabrisas (geometria, reflejos, visibilidad, carga) y spray (Savitsky, ballistica) - Agente 3.
Ejecutar: python3 c04_parabrisas_spray.py   (usa casco.py; no escribe JSON: lo hace c04_arreglo.py con los mismos valores)"""
import math, numpy as np
from scipy.optimize import fsolve
import casco as C
c = C.Casco(); g = 9.81; RHO = 1025.0
print('=== 1. PARABRISAS ===')
# geometria vigente (A3-41): ojos patron, piso, consola
Z_CAB, DAIS = 2.95, 0.30
eye = (11.10, Z_CAB + DAIS + 1.25)         # x, z (c04_arreglo.py)
CON_X1, CON_Z = 12.9, Z_CAB + 0.85         # borde de proa de la consola (x 12,2-12,9), tope z 3,80
Z_CIEL, Z_ROOF = 4.95, 5.05
def reflejo(theta_deg, xb=13.0, zb=CON_Z, zt=Z_CIEL):
    """theta>0: tope hacia proa (top out); theta<0: tope hacia popa. Rayo desde los ojos hacia el horizonte (+-0..8 deg)
    por el vidrio; devuelve a donde va el rayo reflejado: 'cielorraso'/'consola'/'piso'/... y su angulo."""
    th = math.radians(theta_deg); L = (zt - zb) / math.cos(th)
    u = np.array([math.sin(th), math.cos(th)]); n = np.array([-math.cos(th), math.sin(th)])   # normal hacia el ocupante
    out = {}
    for el in (0, 4, 8):                 # elevacion de la visual [deg] sobre el horizonte
        d = np.array([math.cos(math.radians(el)), math.sin(math.radians(el))])
        # interseccion rayo ojo + t d con recta vidrio B + s u
        B = np.array([xb, zb]); E = np.array(eye)
        A = np.array([d, -u]).T; t, s = np.linalg.solve(A, B - E)
        if not (0 <= s <= L): out[el] = 'fuera del vidrio'; continue
        P = E + t * d; r = d - 2 * d.dot(n) * n          # reflejado (hacia el interior)
        # donde cae: techo (z 4,95) o consola/piso
        if r[1] > 1e-6: tt = (Z_CIEL - P[1]) / r[1]; dest = 'cielorraso (oscuro/mate, sin luces)'
        elif r[1] < -1e-6: tt = (CON_Z - P[1]) / r[1]; dest = 'consola/instrumentos'
        else: tt = 0; dest = 'horizontal'
        out[el] = '%s a x=%.2f, ang reflejado %.0f deg' % (dest, P[0] + tt * r[0], math.degrees(math.atan2(r[1], r[0])))
    return out
for th in (-45, -25, 0, 10, 15, 25):
    print('inclinacion %+3d deg (+ tope a proa):' % th, reflejo(th))
# visibilidad hacia proa: borde de ataque de la consola (12,9; 3,80) -> cubierta
def zd(x): return float(c.zd(x))
def hmin(x, occ=(CON_X1, CON_Z)):
    s = (eye[1] - occ[1]) / (occ[0] - eye[0]); return eye[1] - s * (x - eye[0]) - zd(x)
print('h_min visible sobre cubierta [m] (ojos x %.2f z %.2f; borde consola 12,9/3,80):' % eye, {x: round(hmin(x), 2) for x in (13.5, 14, 15, 16, 17, 19.5)})
for zc in (3.80, 3.70, 3.65, 3.60):
    print('  tope consola z=%.2f: h_min(x=14)=%.2f, (x=13.5)=%.2f' % (zc, hmin(14, (CON_X1, zc)), hmin(13.5, (CON_X1, zc))))
# lateral (ventana lateral del patron, alfeizar 0,85 sobre piso)
ysill = 1.50; ye = 0.95
for al in (0.85, 0.80, 0.75):
    s = (eye[1] - (Z_CAB + al)) / (ysill - ye); zz = lambda y: eye[1] - s * (y - ye)
    print('  lateral, alfeizar %.2f: altura visible sobre cubierta (z 2,50) a y=1,8 / 2,0 / 2,2: %s' % (al, [round(zz(y) - 2.50, 2) for y in (1.8, 2.0, 2.2)]))
# angulo vertical util: tope del vidrio sobre ojos
print('angulo hacia arriba hasta el borde superior (x_tope 13,31 z 4,95): %.1f deg' % math.degrees(math.atan2(Z_CIEL - eye[1], 13.31 - eye[0])))
# carga de olas verdes: p = p0 cos(alpha)  [EST]; vidrio plano simplemente apoyado (Roark, a/b 1,2: beta 0,376 [EST])
p0 = 25e3
for th in (45, 25, 15, 0):
    pn = p0 * math.cos(math.radians(th)); a, b_ = 1.1, 0.9
    t = math.sqrt(0.376 * pn * b_ ** 2 / 30e6) * 1e3
    print('inclinacion %2d deg: p_normal %.1f kPa, espesor vidrio templado equivalente (sigma_adm 30 MPa) %.1f mm' % (th, pn / 1e3, t))

print('\n=== 2. SPRAY (Savitsky 1964, planeo) a 21 kn ===')
Delta, LCG, V = 36.08e3 * g, 8.233, 21 * 0.5144
for B, nombre in ((5.45, 'B pantoque'), (5.285, 'b flotacion')):
    for beta in (c.beta(LCG), 20.0):
        beta = float(beta); Cv = V / math.sqrt(g * B)
        def f(z):
            tau, lam = z
            Cl0 = tau ** 1.1 * (0.012 * lam ** 0.5 + 0.0055 * lam ** 2.5 / Cv ** 2)
            Clb = Cl0 - 0.0065 * beta * Cl0 ** 0.6
            lcp = lam * (0.75 - 1 / (5.21 * Cv ** 2 / lam ** 2 + 2.39))     # en eslora de mojado (ancho B): lcp/B desde espejo = lcp_rel
            return [Clb - Delta / (0.5 * RHO * V ** 2 * B ** 2), lcp * B - LCG]
        tau, lam = fsolve(f, (4, 2))
        Lk, Lc = B * (lam + 0.0 ), B * lam
        print('%s B=%.2f beta=%.1f Cv=%.2f -> trim %.2f deg, lambda %.2f (Lm %.2f m)' % (nombre, B, beta, Cv, tau, lam, Lc))
        break
# cortina: raiz de spray y alturas balisticas
beta_m = float(c.beta(8.2)); lam_r = 0.0
print('Altura balistica de la lamina de spray: H = (k V sin(th))^2/(2g); V^2/2g = %.2f m' % (V ** 2 / 2 / g))
for k, th in ((0.8, 25), (0.8, 35), (1.0, 35)):
    print('  k %.1f th %d deg: H %.2f m' % (k, th, (k * V * math.sin(math.radians(th))) ** 2 / 2 / g))
# resistencia agregada por 2 spray rails (hasta pantoque): [EST]
Rb = 33.0e3
for pct in (1.0, 2.0, 3.0): print('  rails +%.1f %% R: %.2f kN -> %.1f kW a 21 kn' % (pct, Rb * pct / 100e3, Rb * pct / 100 * V / 1e3))
