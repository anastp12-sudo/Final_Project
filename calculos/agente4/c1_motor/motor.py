"""C1.3.1 (A4-102) Motor de estabilidad propio, por integracion de secciones con corte poligonal (vectorizado).
Entradas: casco.py de A3 (curvas guia -> poligono de cada seccion: quilla, pantoque, trancanil, centro de cubierta, simetrico). SOLO LECTURA de casco.py.
Ejes: x desde Ppp (+proa), y + estribor, z desde linea base (+arriba). Escora + = estribor abajo; asiento + = por popa. Angulos en grados.
Plano de flotacion en el sistema del casco: n.p = d, n = (sin th, -cos th sin phi, cos th cos phi); para phi = 0: z = T + (Lw/2 - x) tan(th), T = calado en crujia a Lw/2. Para phi != 0, T es la distancia normal (T/cos phi = calado en crujia). Equivale a casco.py a phi = 0.
Metodo: area sumergida de cada seccion = poligono recortado por el semiplano (Sutherland-Hodgman vectorizado sobre todas las secciones) y el plano del espejo; volumen y momentos por Simpson en x.
KN = yB cos(phi) + zB sin(phi)  ;  GZ = KN - KGv sin(phi) - TCG cos(phi),  KGv = KG + SL/Delta  (correccion de superficie libre como KG virtual, IS 3.1 / F29 3.1.2).
Libre trimado: para cada phi se resuelven (T, theta) tales que V = Delta/rho y LCB = LCG (Newton 2x2 con Jacobiano por diferencias finitas, continuacion en phi).
"""
import os, sys, math
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); A3 = os.path.join(HERE, "..", "..", "agente3")
sys.path.insert(0, A3)
RHO_SW = 1.025

def _simpson(f, x, axis=-1):
    n = len(x)
    if n % 2 == 0: return np.trapezoid(f, x, axis=axis)
    h = (x[-1]-x[0])/(n-1)
    f = np.moveaxis(f, axis, -1)
    return h/3*(f[..., 0] + f[..., -1] + 4*f[..., 1:-1:2].sum(-1) + 2*f[..., 2:-1:2].sum(-1))

def clip(P, valid, a, b, d):
    """Sutherland-Hodgman vectorizado. P (N,k,2) [y,z] con 'valid' (N,k) (vertices invalidos se saltean). Conserva a*y+b*z <= d (a,b escalares o (N,), d (N,))."""
    N, k, _ = P.shape
    a = np.broadcast_to(np.asarray(a, float), (N,))[:, None]; b = np.broadcast_to(np.asarray(b, float), (N,))[:, None]; d = np.broadcast_to(np.asarray(d, float), (N,))[:, None]
    # relleno hacia adelante de los invalidos (duplican el vertice previo valido: no aportan area)
    idx = np.arange(k)[None, :]
    last = np.maximum.accumulate(np.where(valid, idx, -1), axis=1)
    lastv = last[:, -1:]
    last = np.where(last < 0, lastv, last)
    Pf = np.take_along_axis(P, np.clip(last, 0, k-1)[..., None], axis=1)
    empty = (lastv < 0)[:, 0]
    Pn = np.roll(Pf, -1, axis=1)
    f = a*Pf[..., 0] + b*Pf[..., 1] - d; fn = np.roll(f, -1, axis=1)
    inside = f <= 0
    cr = ((f < 0) & (fn > 0)) | ((fn < 0) & (f > 0))
    t = np.where(cr, f/np.where(cr, f-fn, 1.0), 0.0)
    I = Pf + t[..., None]*(Pn - Pf)
    out = np.stack([Pf, I], axis=2).reshape(N, 2*k, 2)
    val = np.stack([inside, cr], axis=2).reshape(N, 2*k)
    val[empty] = False
    return out, val

def momentos(P, valid):
    """Area, My=int y dA, Mz=int z dA del poligono (N,k,2) con 'valid' (antihorario)."""
    N, k, _ = P.shape
    idx = np.arange(k)[None, :]
    last = np.maximum.accumulate(np.where(valid, idx, -1), axis=1); lastv = last[:, -1:]
    last = np.where(last < 0, lastv, last)
    Pf = np.take_along_axis(P, np.clip(last, 0, k-1)[..., None], axis=1)
    Pf = np.where((lastv < 0)[..., None], 0.0, Pf)
    Pn = np.roll(Pf, -1, axis=1)
    cr = Pf[..., 0]*Pn[..., 1] - Pn[..., 0]*Pf[..., 1]
    A = 0.5*cr.sum(1)
    My = ((Pf[..., 0]+Pn[..., 0])*cr).sum(1)/6.0
    Mz = ((Pf[..., 1]+Pn[..., 1])*cr).sum(1)/6.0
    return A, My, Mz

class Forma:
    """Interfaz: x (estaciones), polys (N,k,2), zcut(x) o None (plano del espejo: z >= zcut). Subclases: CascoA3, Caja, Cuna. signo: +1 casco/volumen, -1 vacio (tunel)."""
    signo = 1.0
    x = None; polys = None
    def zcut(self, x): return None

class VacioTunel(Forma):
    """A4-181 (v14): vacio de UN tunel de helice (lado +1 estribor / -1 babor), del CascoTunel de A3 (c0_v14.CT; d/D 4 %, alfa 12 gr, p 15 %, tramo pleno 1,85 m).
    Se RESTA del casco (signo = -1): el motor lo recorta con el mismo plano de flotacion (escora y asiento) que al casco; si la flotacion no llega al techo, el tunel queda como aire (flotabilidad perdida).
    Poligonos de k vertices fijos: el circulo recortado por el fondo en V se rellena repitiendo el ultimo vertice (aristas nulas) y los vacios se degeneran a un punto (area 0)."""
    signo = -1.0
    def __init__(self, ct, lado=+1, dx=0.01, x_end=3.2, k=190, x_ini=None, ymin=None):
        t = ct.tun; self.lado = lado; x0 = t.x0 if x_ini is None else max(t.x0, x_ini)
        n = int(round((x_end - x0)/dx)) + 1; n += (n % 2 == 0)       # impar (Simpson)
        self.x = np.linspace(x0, x_end, n); P = np.zeros((n, k, 2))
        for i, x in enumerate(self.x):
            Q = ct.vacio_poly(x, lado)
            if len(Q) < 3: P[i] = (0.0, 9.0); continue                 # punto sobre cubierta: area 0
            Q = Q[:k]
            if lado < 0: Q = Q[::-1]                                    # espejo: invierte la orientacion; se restituye antihoraria
            P[i, :len(Q)] = Q; P[i, len(Q):] = Q[-1]
        self.polys = P
        if ymin is not None:
            valid = np.ones((n, k), bool); P2, v2 = clip(P, valid, -1.0, 0.0, -ymin); self.polys = P2; self.valid = v2
    def zcut(self, x): return None

TUNEL_V14 = os.environ.get("C1_V13", "0") != "1"     # A4-181: por defecto casco v14 (con tuneles); C1_V13=1 reproduce v13 (sin vacio)
class CascoA3(Forma):
    def __init__(self, casco=None, n=1601, x_ini=None, tunel=None):
        import casco as C
        self.c = casco or C.Casco(C.cargar_params()); c = self.c; p = c.p
        self.Lw = p.Lw; self.T0 = p.T
        self.x = np.linspace(c.x_aft if x_ini is None else x_ini, c.x_top, n)
        pts = [c.seccion(x) for x in self.x]          # (4,2): quilla, pantoque, trancanil, centro de cubierta (estribor)
        P = np.zeros((n, 6, 2))
        for i, s in enumerate(pts):
            P[i] = [s[0], s[1], s[2], s[3], (-s[2][0], s[2][1]), (-s[1][0], s[1][1])]
        self.polys = P
        self.tanr = c.tanr
        self.vacios = []; self._ct = None
        if (TUNEL_V14 if tunel is None else tunel):
            import c0_v14 as V14
            self._ct = V14.CT; self.vacios = [VacioTunel(V14.CT, +1), VacioTunel(V14.CT, -1)]
    def zcut(self, x): return self.T0 - x/self.tanr

class Prisma(Forma):
    """Volumen extra (casilla): seccion trapezoidal media anchura w(x), z0..z1 (sin espejo)."""
    def __init__(self, x0, x1, w_fun, z0_fun, z1, n=551):
        self.x = np.linspace(x0, x1, n); w = np.array([w_fun(x) for x in self.x]); z0 = np.array([z0_fun(x) for x in self.x])
        self.polys = np.stack([np.stack([-w, z0], 1), np.stack([w, z0], 1), np.stack([w, np.full(n, z1)], 1), np.stack([-w, np.full(n, z1)], 1)], 1)
        # orden antihorario: (-w,z0)->(w,z0)->(w,z1)->(-w,z1)
        self.Lw = None
    def zcut(self, x): return None

class Motor:
    def __init__(self, formas, Lw, rho=RHO_SW):
        F0 = formas if isinstance(formas, (list, tuple)) else [formas]
        self.F = [f for f in F0] + [v for f in F0 for v in getattr(f, "vacios", [])]       # vacios de tunel (signo -1) detras de las formas positivas
        self.Lw = Lw; self.rho = rho; self.xref = Lw/2

    def plano(self, T, th, phi):
        """Coeficientes (a, b, d_fun) del semiplano sumergido a*y + b*z <= d_fun(x). Normal vertical-terrestre en ejes del casco: n = (sin th, -cos th sin phi, cos th cos phi);
        T = distancia normal del plano al origen referida a x = Lw/2 (para phi = 0 es el calado en crujia a Lw/2; calado en crujia a phi != 0: T/cos(phi)). Evita la singularidad de 'T cos phi' en phi = 90 gr."""
        ph = math.radians(phi); t = math.radians(th); s, c, st, ct = math.sin(ph), math.cos(ph), math.sin(t), math.cos(t)
        d0 = (T + self.xref*math.tan(t))*ct
        return -ct*s, ct*c, (lambda x: d0 - x*st)

    def _una(self, F, T, th, phi):
        a, b, dfun = self.plano(T, th, phi)
        x = F.x; P = F.polys; N, k, _ = P.shape
        Q, v = clip(P, np.ones((N, k), bool), a, b, dfun(x))
        zc = F.zcut(x)
        if zc is not None: Q, v = clip(Q, v, 0.0, -1.0, -zc)
        A, My, Mz = momentos(Q, v)
        return x, A, My, Mz

    def vol(self, T, th, phi=0.0):
        """V, LCB, TCB (y), VCB (z) -- en ejes del casco."""
        V = Mx = My_ = Mz_ = 0.0
        for F in self.F:
            x, A, My, Mz = self._una(F, T, th, phi)
            sg = F.signo
            V += sg*_simpson(A, x); Mx += sg*_simpson(A*x, x); My_ += sg*_simpson(My, x); Mz_ += sg*_simpson(Mz, x)
        return V, Mx/V, My_/V, Mz_/V

    def equilibrio(self, V, LCG, phi, guess=(0.95, 0.0), tol=1e-9, it=40, thmax=5.0):
        """(T, theta) con volumen V y LCB = LCG a escora phi (Newton 2x2, dif. finitas). Si |theta| > thmax (grados) la solucion libre deja de ser fisica (escoras > 65-70 gr):
        se fija theta = +-thmax y solo se resuelve T para el volumen (bandera 'acotado' = 1; el LCB ya no coincide con LCG). T = altura de la flotacion en crujia a x = Lw/2 (puede ser < 0)."""
        T, th = guess; acot = 0
        try:
            for _ in range(it):
                v, l, _, _ = self.vol(T, th, phi); r = np.array([v - V, (l - LCG)*max(V, 1e-9)])
                if abs(r[0]) < tol*V and abs(r[1]) < tol*V*10: break
                hT, hth = 1e-4, 1e-3
                v1, l1, _, _ = self.vol(T+hT, th, phi); v2, l2, _, _ = self.vol(T, th+hth, phi)
                J = np.array([[(v1-v)/hT, (v2-v)/hth], [((l1-LCG)*V-r[1])/hT, ((l2-LCG)*V-r[1])/hth]])
                dx = np.linalg.solve(J, -r)
                dx[0] = np.clip(dx[0], -0.25, 0.25); dx[1] = np.clip(dx[1], -2.0, 2.0)
                T += dx[0]; th += dx[1]
                if abs(th) > thmax + 3: raise ValueError("trim fuera de rango")
            else: raise ValueError("sin convergencia")
            if abs(th) > thmax: raise ValueError("trim > thmax")
        except (ValueError, np.linalg.LinAlgError):
            th = math.copysign(thmax, th if th != 0 else -1.0); acot = 1
            T = brentq(lambda t: self.vol(t, th, phi)[0] - V, -8.0, 8.0, xtol=1e-10)
        v, l, yb, zb = self.vol(T, th, phi)
        return dict(T=T, th=th, V=v, LCB=l, TCB=yb, VCB=zb, err_V=v/V-1, err_LCB=l-LCG, phi=phi, acotado=acot)

    def curva_KN(self, V, LCG, phis, trim_libre=True, th_fijo=0.0, T0=0.95):
        """KN(phi) con libre trimado (continuacion desde phi=0). Devuelve lista de dicts con T, theta, yB, zB, KN."""
        out = []; g = (T0, 0.0)
        for phi in phis:
            if trim_libre: e = self.equilibrio(V, LCG, phi, g)
            else:
                Tf = brentq(lambda T: self.vol(T, th_fijo, phi)[0] - V, -8.0, 8.0, xtol=1e-9)
                v, l, yb, zb = self.vol(Tf, th_fijo, phi); e = dict(T=Tf, th=th_fijo, V=v, LCB=l, TCB=yb, VCB=zb, err_V=0.0, err_LCB=l-LCG, phi=phi, acotado=0)
            g = (e["T"], e["th"]); ph = math.radians(phi)
            e["KN"] = e["TCB"]*math.cos(ph) + e["VCB"]*math.sin(ph); out.append(e)
        return out

    # ---------- hidrostaticas de plano (upright) ----------
    def hidro(self, T, th=0.0, KG=None):
        """Hidrostaticas a escora 0: V, Delta, LCB, KB, Awp, LCF, IT, IL, BMt, KMt, BMl, KMl, TPC, MTC. y_w = 1/2 dA/dT (diferencias finitas centradas por estacion)."""
        h = 1e-4
        V, LCB, _, KB = self.vol(T, th, 0.0)
        Awp = IT = IL = Mx = 0.0; Lwl = 0.0
        for F in self.F:
            x, Ap, _, _ = self._una(F, T+h, th, 0.0); _, Am, _, _ = self._una(F, T-h, th, 0.0)
            yw = (Ap - Am)/(4*h)         # semimanga de flotacion
            sg = F.signo     # el vacio solo aporta si la flotacion corta el tunel (T < techo)
            Awp += sg*2*_simpson(yw, x); Mx += sg*2*_simpson(yw*x, x); IT += sg*(2/3)*_simpson(yw**3, x); IL += sg*2*_simpson(yw*x**2, x)
        LCF = Mx/Awp; IL -= Awp*LCF**2
        BMt, BMl = IT/V, IL/V; Delta = V*self.rho
        r = dict(T=T, th=th, V=V, Delta=Delta, LCB=LCB, KB=KB, Awp=Awp, LCF=LCF, IT=IT, IL=IL, BMt=BMt, KMt=KB+BMt, BMl=BMl, KMl=KB+BMl,
                 TPC=Awp*self.rho/100, MTC=Delta*BMl/(100*self.Lw))
        if KG is not None: r["GMt"] = r["KMt"] - KG
        return r

def interpola_cero(phis, f):
    """Primer angulo en que f pasa de + a - (o toca 0) por interpolacion lineal; None si no ocurre."""
    for i in range(1, len(phis)):
        if f[i-1] > 0 and f[i] <= 0:
            return phis[i-1] + (phis[i]-phis[i-1])*f[i-1]/(f[i-1]-f[i])
    return None
