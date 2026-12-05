"""c08_iges.py - Lector propio de IGES 5.x (entidades 106, 126, 128, 142, 144) y evaluador NURBS.
Agente 3 - C0.8. Sin Maxsurf. Evalua superficies NURBS racionales (de Boor) y respeta el recorte (144 -> 142 -> curva B 126 en espacio parametrico).
"""
import numpy as np
from matplotlib.path import Path


def leer(path):
    L = open(path).read().splitlines()
    G = "".join(l[:72] for l in L if l[72] == 'G')
    D = [l for l in L if l[72] == 'D']
    ents, pd = {}, {}
    for i in range(0, len(D), 2):
        de = int(D[i][73:80])
        ents[de] = dict(tipo=int(D[i][:8]), pd=int(D[i][8:16]), nombre=D[i + 1][56:64].strip())
    for l in L:
        if l[72] == 'P':
            pd[int(l[64:72])] = pd.get(int(l[64:72]), '') + l[:64]
    par = {de: [float(v) for v in pd[de].replace(';', '').split(',')[1:] if v.strip() != ''] for de in ents}
    return G, ents, par


def _span(kn, p, u):
    n = len(kn) - p - 2
    if u >= kn[n + 1]: return n
    lo, hi = p, n + 1
    mid = (lo + hi) // 2
    while u < kn[mid] or u >= kn[mid + 1]:
        if u < kn[mid]: hi = mid
        else: lo = mid
        mid = (lo + hi) // 2
    return mid


def _basis(i, u, p, kn):
    N = np.zeros(p + 1); left = np.zeros(p + 1); right = np.zeros(p + 1); N[0] = 1.0
    for j in range(1, p + 1):
        left[j] = u - kn[i + 1 - j]; right[j] = kn[i + j] - u; saved = 0.0
        for r in range(j):
            t = N[r] / (right[r + 1] + left[j - r])
            N[r] = saved + right[r + 1] * t; saved = left[j - r] * t
        N[j] = saved
    return N


class Superficie:
    def __init__(self, a):
        K1, K2, M1, M2 = int(a[0]), int(a[1]), int(a[2]), int(a[3])
        self.p, self.q = M1, M2
        n1, n2 = K1 + 1, K2 + 1
        k = 9
        self.U = np.array(a[k:k + K1 + M1 + 2]); k += K1 + M1 + 2
        self.V = np.array(a[k:k + K2 + M2 + 2]); k += K2 + M2 + 2
        w = np.array(a[k:k + n1 * n2]).reshape(n2, n1); k += n1 * n2   # i (u) varia mas rapido
        cp = np.array(a[k:k + 3 * n1 * n2]).reshape(n2, n1, 3); k += 3 * n1 * n2
        self.W = w.T; self.P = cp.transpose(1, 0, 2)               # [i,j]
        self.u0, self.u1, self.v0, self.v1 = a[k:k + 4]

    def eval(self, u, v):
        u = np.atleast_1d(u); v = np.atleast_1d(v); out = np.zeros((len(u), 3))
        for t, (uu, vv) in enumerate(zip(u, v)):
            iu = _span(self.U, self.p, uu); iv = _span(self.V, self.q, vv)
            Nu = _basis(iu, uu, self.p, self.U); Nv = _basis(iv, vv, self.q, self.V)
            num = np.zeros(3); den = 0.0
            for a in range(self.p + 1):
                for b in range(self.q + 1):
                    i = iu - self.p + a; j = iv - self.q + b
                    c = Nu[a] * Nv[b] * self.W[i, j]
                    num += c * self.P[i, j]; den += c
            out[t] = num / den
        return out


class Curva:
    def __init__(self, a):
        K, M = int(a[0]), int(a[1]); self.p = M; n = K + 1
        k = 6
        self.T = np.array(a[k:k + K + M + 2]); k += K + M + 2
        self.W = np.array(a[k:k + n]); k += n
        self.P = np.array(a[k:k + 3 * n]).reshape(n, 3); k += 3 * n
        self.t0, self.t1 = a[k:k + 2]

    def eval(self, t):
        out = []
        for tt in np.atleast_1d(t):
            i = _span(self.T, self.p, tt); N = _basis(i, tt, self.p, self.T)
            num = np.zeros(3); den = 0.0
            for a in range(self.p + 1):
                c = N[a] * self.W[i - self.p + a]; num += c * self.P[i - self.p + a]; den += c
            out.append(num / den)
        return np.array(out)


def caras(path):
    """Devuelve lista de dict(nombre, surf, borde_uv (poligono param), borde3d)."""
    G, ents, par = leer(path)
    res = []
    for de, e in ents.items():
        if e['tipo'] != 144: continue
        a = par[de]; sd = int(a[0]); bd = int(a[3])
        S = Superficie(par[sd])
        cd = par[bd]  # 142: CRTN, SPTR, BPTR, CPTR, PREF
        B = Curva(par[int(cd[2])])
        uv = B.eval(np.linspace(B.t0, B.t1, 400))[:, :2]
        c3 = par[int(cd[3])]; n = int(c3[1]); b3 = np.array(c3[2:2 + 3 * n]).reshape(n, 3)
        res.append(dict(nombre=ents[sd]['nombre'], surf=S, uv=uv, b3d=b3))
    return G, res


def malla(cara, nu=40, nv=40):
    """Malla triangular de la cara recortada (muestreo en grilla param + mascara por el borde)."""
    S = cara['surf']; pth = Path(cara['uv'])
    us = np.linspace(S.u0, S.u1, nu + 1); vs = np.linspace(S.v0, S.v1, nv + 1)
    UU, VV = np.meshgrid(us, vs, indexing='ij')
    X = S.eval(UU.ravel(), VV.ravel()).reshape(nu + 1, nv + 1, 3)
    return UU, VV, X, pth


def triangulos(cara, nu=120, nv=48):
    """Triangulos (N,3,3) de la cara recortada."""
    UU, VV, X, pth = malla(cara, nu, nv)
    S = cara['surf']; full = np.allclose(cara['uv'].min(0), [S.u0, S.v0]) and np.allclose(cara['uv'].max(0), [S.u1, S.v1]) and len(np.unique(np.round(cara['uv'],3),axis=0))<=8 or False
    cu = 0.25 * (UU[:-1, :-1] + UU[1:, :-1] + UU[:-1, 1:] + UU[1:, 1:]); cv = 0.25 * (VV[:-1, :-1] + VV[1:, :-1] + VV[:-1, 1:] + VV[1:, 1:])
    ok = pth.contains_points(np.c_[cu.ravel(), cv.ravel()]).reshape(cu.shape)
    T = []
    for i in range(nu):
        for j in range(nv):
            if not ok[i, j]: continue
            a, b, c, d = X[i, j], X[i + 1, j], X[i + 1, j + 1], X[i, j + 1]
            T.append([a, b, c]); T.append([a, c, d])
    return np.array(T)
