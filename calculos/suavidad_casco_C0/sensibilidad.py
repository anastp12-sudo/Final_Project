"""Sensibilidad de las correcciones de suavidad propuestas sobre V, desplazamiento, LCB, Awp, LCF y KMt
(casco C0 v14 sin tunel, T = 0,98 m, sin asiento). Modifica solo copias en memoria del modelo parametrico
(calculos/agente3/casco.py); no toca casco_params.json ni la IGES."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'agente3'))
import numpy as np
from scipy.interpolate import CubicSpline, BSpline, make_interp_spline
from casco import Casco

T = 0.98

def quintic_hermite(x0, x1, f0, f1):
    """Polinomio de grado 5 con (f, f', f'') dados en x0 y x1."""
    h = x1 - x0
    A = []; b = []
    for xx, f in ((0.0, f0), (h, f1)):
        A.append([xx**k for k in range(6)]); b.append(f[0])
        A.append([k * xx**(k - 1) if k >= 1 else 0 for k in range(6)]); b.append(f[1])
        A.append([k * (k - 1) * xx**(k - 2) if k >= 2 else 0 for k in range(6)]); b.append(f[2])
    c = np.linalg.solve(np.array(A, float), np.array(b, float))
    return lambda x: np.polyval(c[::-1], np.asarray(x, float) - x0)

# ---- F1: deadrise beta(x): el PCHIP (C1) tiene saltos de curvatura en los nodos s = 0,25/0,50/0,75/0,95.
#          Se suaviza localmente con un nucleo gaussiano (sigma = SIG m en x) -> C-infinito, mismos valores lejos de los nodos.
class CascoF1(Casco):
    SIG = 0.35
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        p = self.p; b0 = self._beta
        xx = np.linspace(-3.0, p.beta_pts[-1][0] * p.Lw + 3.0, 6001); h = xx[1] - xx[0]
        ss = np.clip(xx / p.Lw, 0, p.beta_pts[-1][0]); bb = b0(ss)
        # extension lineal en los extremos para que el suavizado no deforme las puntas
        sl0 = float(b0(0.0, 1)); sl1 = float(b0(p.beta_pts[-1][0], 1))
        bb = np.where(xx < 0, float(b0(0.0)) + sl0 * xx / p.Lw, bb)
        xe = p.beta_pts[-1][0] * p.Lw
        bb = np.where(xx > xe, float(b0(p.beta_pts[-1][0])) + sl1 * (xx - xe) / p.Lw, bb)
        ker = np.exp(-0.5 * (np.arange(-int(4 * self.SIG / h), int(4 * self.SIG / h) + 1) * h / self.SIG) ** 2); ker /= ker.sum()
        bs = np.convolve(bb, ker, mode='same')
        sp = CubicSpline(xx / p.Lw, bs)
        self._beta = sp

# ---- F2: roda/pie de roda G2: quintica de Hermite desde Ppr (x = Lw, z = T) hasta el tope de roda,
#          con curvatura igual a la de la ley potencial en Ppr y z'' = 2,0 1/m en el tope (minimo desvio con kmax ~1,4) (misma pendiente 2,4 y misma altura)
class CascoF2(Casco):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        p = self.p; L = p.Lw - p.x_ks
        z1 = p.m_k * p.T / L; z2 = p.m_k * (p.m_k - 1) * p.T / L**2
        self._stem = quintic_hermite(p.Lw, self.x_top, (p.T, z1, z2), (p.z_stem_top, p.slope_top, 2.0))

# ---- F3: arranque del cierre de proa del pantoque en planta (s_f, x = 5,85 m): u^p_c con p_c = 1,3 tiene curvatura infinita
#          en u = 0. Se suaviza hc(x) con un nucleo gaussiano (sigma = SIG m) aplicado solo entre x = 2 y 17 m
#          (ventana con rampas cosenoidales de 1 m); tambien suaviza el escalon de curvatura de s_a (x = 3,9 m).
def suavizar_local(f, x0, x1, sig, rampa=1.0, n=8001):
    xx = np.linspace(x0 - 4 * sig - rampa, x1 + 4 * sig + rampa, n); h = xx[1] - xx[0]
    yy = f(xx); m = int(4 * sig / h); ker = np.exp(-0.5 * (np.arange(-m, m + 1) * h / sig) ** 2); ker /= ker.sum()
    ys = np.convolve(np.r_[np.full(m, yy[0]), yy, np.full(m, yy[-1])], ker, mode='same')[m:-m]
    w = np.clip(np.minimum((xx - (x0 - rampa)) / rampa, ((x1 + rampa) - xx) / rampa), 0, 1); w = 0.5 - 0.5 * np.cos(np.pi * w)
    sp = CubicSpline(xx, yy + w * (ys - yy))
    def g(x):
        x = np.asarray(x, float); dentro = (x > x0 - rampa) & (x < x1 + rampa)
        return np.where(dentro, sp(np.clip(x, xx[0], xx[-1])), f(x))
    return g

class CascoF3(Casco):
    SIG = 0.30
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self._hc_s = suavizar_local(super().hc, 2.0, 17.0, self.SIG)
    def hc(self, x):
        return self._hc_s(x)

class CascoTodas(CascoF1, CascoF2, CascoF3):
    pass

def hidro(c):
    r = c.hidrostaticas(T)
    return {k: r[k] for k in ('V', 'Delta', 'LCB', 'LCF', 'Awp', 'KMt', 'Lwl', 'bwl')}

def desvio_mm(c0, c1, xs):
    """Maximo desvio de las curvas guia (pantoque y,z; quilla z) entre dos modelos, mm."""
    out = {}
    for nm in ('hc', 'zc', 'zk'):
        out[nm] = 1000 * np.max(np.abs(getattr(c1, nm)(xs) - getattr(c0, nm)(xs)))
    return out

if __name__ == '__main__':
    base = Casco(); h0 = hidro(base)
    print('Base (modelo v14 sin tunel, T 0,98):', {k: round(v, 4) for k, v in h0.items()})
    xs = np.linspace(0, base.x_top - 1e-6, 4001)
    filas = []
    for nm, C in (('F1 beta C2', CascoF1), ('F2 roda G2', CascoF2), ('F3 pantoque s_f', CascoF3), ('F1+F2+F3', CascoTodas)):
        c = C(); h = hidro(c); d = desvio_mm(base, c, xs)
        dV = 100 * (h['V'] / h0['V'] - 1); dL = 1000 * (h['LCB'] - h0['LCB'])
        print(f"{nm:16s} dV {dV:+.3f} %  dDelta {h['Delta']-h0['Delta']:+.4f} t  dLCB {dL:+.1f} mm  dLCF {1000*(h['LCF']-h0['LCF']):+.1f} mm  "
              f"dAwp {100*(h['Awp']/h0['Awp']-1):+.3f} %  dKMt {1000*(h['KMt']-h0['KMt']):+.1f} mm  dLwl {1000*(h['Lwl']-h0['Lwl']):+.1f} mm  "
              f"desvio max hc {d['hc']:.1f} mm, zc {d['zc']:.1f} mm, zk {d['zk']:.1f} mm")
