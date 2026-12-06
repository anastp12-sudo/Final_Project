"""casco.py - Modelo parametrico de casco de pantoques duros (hard chine, semiplaneante).
Agente 3 - C0.3.2 / C0.3.3.   Unidades: m, grados, t (agua de mar 1,025 t/m3 por defecto).

CONVENCION DE EJES (ver decisiones_agente3.md A3-17):
  x: longitudinal, origen en la Perpendicular de Popa (Ppp = interseccion del espejo con la flotacion
     de diseno), POSITIVO HACIA PROA.  Ppr en x = Lw.  Cuaderna #n en x = n * paso (paso 0,5 m).
  y: transversal, positivo a ESTRIBOR, 0 en crujia.
  z: vertical, positivo hacia arriba, 0 en la LINEA BASE (canto inferior de la quilla en crujia, tramo recto).
  Escora positiva = estribor abajo. Asiento positivo = por popa (popa mas sumergida).

Curvas guia (todas funcion de x):  quilla/roda zk(x), pantoque en planta hc(x) y en altura zc(x) = zk + hc*tan(beta(x)),
  trancanil (borde de cubierta) en planta hd(x) y en altura zd(x) (arrufo), deadrise beta(x).
Seccion en x: quilla (0,zk) -> pantoque (hc,zc) -> trancanil (hd,zd) -> centro de cubierta (0, zd+combado).
Fondo y costado son rectas en cada seccion (superficie desarrollable por tramos / ruled); el abanico (flare) es
(hd-hc)/(zd-zc) y crece hacia proa.  Espejo: plano inclinado `rake` grados (tope hacia popa) que pasa por (x=0, z=T).
"""
import json, os
from dataclasses import dataclass, asdict, fields
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicHermiteSpline
from scipy.optimize import brentq

RHO_SW = 1.025
RHO_FW = 1.000
_HERE = os.path.dirname(os.path.abspath(__file__))
PARAMS_JSON = os.path.join(_HERE, "casco_params.json")


@dataclass
class Params:
    # principales (A4 "Valores acordados C0.2")
    LOA: float = 21.00
    Lw: float = 19.50
    T: float = 0.98          # T casco (quilla-flotacion de diseno)
    D: float = 2.45
    rake_deg: float = 4.0    # inclinacion del espejo
    camber: float = 0.06     # combado de cubierta en la zona de maxima manga (m)
    # quilla / roda
    rocker: float = 0.0      # elevacion de la quilla en el espejo sobre la linea base (m)
    x_r: float = 9.0         # longitud del tramo de quilla elevada a popa (m)
    x_ks: float = 15.0       # inicio del ascenso de la quilla (m desde Ppp)
    m_k: float = 2.0         # exponente del ascenso de la quilla hasta la flotacion en Ppr
    slope_top: float = 2.4   # pendiente dz/dx de la roda en cubierta
    z_stem_top: float = 3.40 # altura de la roda en cubierta (tope de roda)
    # pantoque en planta
    hc_max: float = 2.725    # semimanga de pantoque maxima (b/2, b = 5,45)
    hc_tr: float = 0.96      # hc en el espejo / hc_max
    s_a: float = 0.20        # fin del estrechamiento de popa (x/Lw)
    s_f: float = 0.40        # inicio del cierre de proa del pantoque (x/Lw)
    s_e: float = 1.04        # fin del pantoque en la roda (x/Lw)
    p_c: float = 1.8
    q_c: float = 1.0
    # deadrise: (x/Lw, grados)
    beta_pts: tuple = ((0.0, 16.0), (0.25, 18.0), (0.50, 20.0), (0.75, 27.0), (0.95, 52.0), (1.04, 62.0))  # A3-35: P1 (antes 38/48)
    # trancanil en planta
    hd_max: float = 3.00     # B/2
    hd_tr: float = 0.93
    s_da: float = 0.20
    s_df: float = 0.50
    p_d: float = 3.0
    q_d: float = 1.0
    # arrufo: (x [m], zd [m])  (el ultimo punto lo fija la roda en cubierta)
    sheer_pts: tuple = ((0.0, 2.55), (5.0, 2.47), (9.75, 2.45), (14.0, 2.60), (19.5, 3.05))


def cargar_params(path=PARAMS_JSON):
    p = Params()
    if os.path.exists(path):
        with open(path) as f:
            d = json.load(f)
        for k, v in d.items():
            if hasattr(p, k):
                setattr(p, k, tuple(map(tuple, v)) if k in ("beta_pts", "sheer_pts") else v)
    return p


def guardar_params(p, path=PARAMS_JSON):
    with open(path, "w") as f:
        json.dump(asdict(p), f, indent=1)


class Casco:
    def __init__(self, params=None):
        self.p = params or cargar_params()
        p = self.p
        self.tanr = np.tan(np.radians(p.rake_deg))
        zd0 = p.sheer_pts[0][1]
        self.x_aft = -(zd0 - p.T) * self.tanr                # extremo de popa del trancanil
        self.x_top = p.LOA + self.x_aft                      # tope de roda en cubierta
        # quilla: recta hasta x_ks; ley potencial hasta Ppr (z=T); Hermite desde Ppr hasta tope de roda
        u_s = p.m_k * p.T / (p.Lw - p.x_ks)                  # pendiente en Ppr
        self._stem = CubicHermiteSpline([p.Lw, self.x_top], [p.T, p.z_stem_top], [u_s, p.slope_top])
        bx = [x / 1.0 for x, _ in p.beta_pts]
        self._beta = PchipInterpolator([s for s, _ in p.beta_pts], [b for _, b in p.beta_pts])
        sx = list(p.sheer_pts) + [(self.x_top, p.z_stem_top)]
        self._sheer = PchipInterpolator([a for a, _ in sx], [b for _, b in sx])

    # ------------------------------------------------------------------ curvas guia
    def zk(self, x):
        p = self.p
        x = np.asarray(x, float)
        u = np.clip((x - p.x_ks) / (p.Lw - p.x_ks), 0, 1)
        z = p.T * u ** p.m_k + p.rocker * np.clip(1 - x / p.x_r, 0, 1) ** 2
        fw = x > p.Lw
        if np.any(fw):
            z = np.where(fw, self._stem(np.clip(x, p.Lw, self.x_top)), z)
        return z

    def beta(self, x):
        s = np.clip(np.asarray(x, float) / self.p.Lw, 0, self.p.beta_pts[-1][0])
        return self._beta(s)

    @staticmethod
    def _plan(s, hmax, htr, sa, sf, se, p, q):
        s = np.asarray(s, float)
        aft = hmax * (1 - (1 - htr) * (1 - np.clip(s / sa, 0, 1)) ** 2)
        u = np.clip((s - sf) / (se - sf), 0, 1)
        fwd = hmax * (1 - u ** p) ** q
        return np.where(s < sf, aft, fwd)

    def hc(self, x):
        p = self.p
        return self._plan(np.asarray(x) / p.Lw, p.hc_max, p.hc_tr, p.s_a, p.s_f, p.s_e, p.p_c, p.q_c)

    def zc(self, x):
        return self.zk(x) + self.hc(x) * np.tan(np.radians(self.beta(x)))

    def hd(self, x):
        p = self.p
        return self._plan(np.asarray(x) / p.Lw, p.hd_max, p.hd_tr, p.s_da, p.s_df, self.x_top / p.Lw, p.p_d, p.q_d)

    def zd(self, x):
        return self._sheer(np.clip(x, 0, self.x_top))

    def comb(self, x):
        return self.p.camber * self.hd(x) / self.p.hd_max

    def x_transom(self, z):
        """x del plano del espejo a la altura z (z = T -> 0)."""
        return (self.p.T - np.asarray(z, float)) * self.tanr

    def x_stem(self, z):
        """x donde la quilla/roda alcanza la altura z (z>=0)."""
        p = self.p
        if z <= 0:
            return p.x_ks
        return brentq(lambda x: float(self.zk(x)) - z, p.x_ks, self.x_top)  # z>zk(x_ks)

    # ------------------------------------------------------------------ secciones
    def seccion(self, x):
        """Puntos de estribor de la seccion en x: array (4,2) [y,z]: quilla, pantoque, trancanil, centro de cubierta."""
        x = float(x)
        zk, hc, zc, hd, zd = float(self.zk(x)), float(self.hc(x)), float(self.zc(x)), float(self.hd(x)), float(self.zd(x))
        return np.array([[0, zk], [hc, zc], [hd, zd], [0, zd + float(self.comb(x))]])

    def semimanga(self, x, z):
        """Semimanga y(z) en la seccion x (NaN fuera del casco). x puede ser vector, z escalar o vector igual."""
        x = np.atleast_1d(np.asarray(x, float)); z = np.broadcast_to(np.asarray(z, float), x.shape)
        zk, hc, zc, hd, zd = self.zk(x), self.hc(x), self.zc(x), self.hd(x), self.zd(x)
        s1 = np.where(zc > zk, hc * (z - zk) / np.maximum(zc - zk, 1e-12), 0.0)
        s2 = hc + (hd - hc) * (z - zc) / np.maximum(zd - zc, 1e-12)
        y = np.where(z <= zc, s1, s2)
        return np.where((z < zk) | (z > zd), np.nan, y)

    def _segs(self, x):
        zk, hc, zc, hd, zd = self.zk(x), self.hc(x), self.zc(x), self.hd(x), self.zd(x)
        return [(zk, 0 * zk, zc, hc), (zc, hc, zd, hd)]

    def area_momentos(self, x, Tx):
        """Area sumergida (ambas bandas) y momento de area respecto a z=0, y semimanga en flotacion,
        para flotacion horizontal a altura Tx (escalar o array como x) con la mascara del espejo.
        Vectorizado. Devuelve A, Mz, y_wl, girth (perimetro mojado, ambas bandas)."""
        x = np.atleast_1d(np.asarray(x, float)); Tx = np.broadcast_to(np.asarray(Tx, float), x.shape)
        zl = np.maximum(self.p.T - x / self.tanr if self.tanr > 0 else -1e9, 0.0)  # corte del espejo
        A = np.zeros_like(x); M = np.zeros_like(x); G = np.zeros_like(x)
        for (z0, y0, z1, y1) in self._segs(x):
            a = np.maximum(np.maximum(z0, zl), 0.0); c = np.minimum(z1, Tx)
            ok = (c > a) & (z1 > z0 + 1e-12)
            k = np.where(z1 > z0 + 1e-12, (y1 - y0) / np.maximum(z1 - z0, 1e-12), 0.0)
            ya = y0 + k * (a - z0); yc = y0 + k * (c - z0)
            dz = np.where(ok, c - a, 0.0)
            A += 0.5 * (ya + yc) * dz
            M += dz / 6.0 * (ya * (2 * a + c) + yc * (a + 2 * c))
            G += np.where(ok, np.hypot(yc - ya, dz), 0.0)
        # semimanga en la flotacion
        ywl = np.nan_to_num(self.semimanga(x, np.minimum(Tx, self.zd(x))), nan=0.0)
        ywl = np.where(Tx > self.zk(x), ywl, 0.0)
        return 2 * A, 2 * M, ywl, 2 * G

    # ------------------------------------------------------------------ hidrostaticas (flotacion horizontal)
    def hidrostaticas(self, T, rho=RHO_SW, asiento_deg=0.0, n=1601, KG=None):
        """Hidrostaticas por integracion (Simpson) a calado T [m sobre linea base, medido en Ppp... en x=Lw/2 si hay asiento]."""
        p = self.p
        tt = np.tan(np.radians(asiento_deg))
        xref = p.Lw / 2
        Tfun = lambda x: T + (xref - x) * tt
        # extremo de proa: donde zk(x)=Tx
        xs = brentq(lambda x: float(self.zk(x)) - Tfun(x), p.x_ks - 1e-9 if tt == 0 else 0.0, self.x_top) if T > 0 else p.x_ks
        x0 = 0.0
        x = np.linspace(x0, xs, n)
        Tx = Tfun(x)
        A, M, y, G = self.area_momentos(x, Tx)
        S = lambda f: _simpson(f, x)
        V = S(A)
        LCB = S(A * x) / V
        KB = S(M) / V
        Awp = 2 * S(y)
        LCF = 2 * S(y * x) / Awp
        IT = (2.0 / 3.0) * S(y ** 3)   # I_T = 2 bandas * (1/3) Int y^3 dx
        IL = 2 * S(y * x ** 2) - Awp * LCF ** 2
        # eslora y manga en flotacion
        Lwl = xs - x0
        bwl = 2 * y.max()
        xm = x0 + Lwl / 2
        Am = float(self.area_momentos(xm, Tfun(xm))[0][0])
        Am_max = A.max()
        BMt, BMl = IT / V, IL / V
        Delta = V * rho
        res = dict(T=T, rho=rho, V=V, Delta=Delta, LCB=LCB, LCB_Lw=LCB / p.Lw, KB=KB, Awp=Awp, LCF=LCF, LCF_Lw=LCF / p.Lw,
                   IT=IT, IL=IL, BMt=BMt, KMt=KB + BMt, BMl=BMl, KMl=KB + BMl,
                   TPC=Awp * rho / 100.0, MTC=Delta * BMl / (100.0 * p.Lw), Lwl=Lwl, bwl=bwl, Am=Am, Am_max=Am_max,
                   CB=V / (Lwl * bwl * T), CP=V / (Am * Lwl), CM=Am / (bwl * T), CWP=Awp / (Lwl * bwl),
                   S=self.sup_mojada(T, asiento_deg), x_stem=xs)
        if KG is not None:
            res["GMt"] = res["KMt"] - KG
            res["GMl"] = res["KMl"] - KG
        return res

    def perfil_mojado(self, x, T, m=40):
        """Polilinea de estribor mojada (quilla->flotacion) remuestreada por longitud de arco: (m,2) [y,z]."""
        P = self.seccion(x)[:3]
        pts = [P[0]]
        for a, b in ((P[0], P[1]), (P[1], P[2])):
            if b[1] <= T:
                pts.append(b)
            elif a[1] < T:
                t = (T - a[1]) / (b[1] - a[1]); pts.append(a + t * (b - a)); break
            else:
                break
        pts = np.array(pts)
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
        if d[-1] < 1e-9:
            return np.repeat(pts[:1], m, axis=0)
        u = np.linspace(0, d[-1], m)
        return np.c_[np.interp(u, d, pts[:, 0]), np.interp(u, d, pts[:, 1])]

    def sup_mojada(self, T, asiento_deg=0.0, n=400, m=40):
        """Superficie mojada del casco (sin espejo ni apendices), ambas bandas, por malla de cuadrilateros."""
        p = self.p
        tt = np.tan(np.radians(asiento_deg)); xref = p.Lw / 2
        Tf = lambda x: T + (xref - x) * tt
        xs = brentq(lambda x: float(self.zk(x)) - Tf(x), p.x_ks - 1e-9 if tt == 0 else 0.0, self.x_top)
        x0 = float(self.x_transom(0.0)) + 1e-6
        xs_ = np.linspace(x0, xs - 1e-6, n)
        P = np.array([np.c_[np.full(m, xx), self.perfil_mojado(xx, Tf(xx), m)] for xx in xs_])  # (n,m,3) x,y,z
        P = P[:, :, [0, 1, 2]]
        d1 = P[1:, 1:] - P[:-1, :-1]; d2 = P[1:, :-1] - P[:-1, 1:]
        area = 0.5 * np.linalg.norm(np.cross(d1, d2), axis=2).sum()
        return 2 * area

    # ------------------------------------------------------------------ secciones con escora/asiento (tanques, C1)
    def poligono_seccion(self, x, con_cubierta=True):
        """Poligono cerrado de la seccion completa (ambas bandas), orden antihorario en (y,z)."""
        P = self.seccion(x)
        pts = [tuple(P[0]), tuple(P[1]), tuple(P[2]), tuple(P[3]), (-P[2][0], P[2][1]), (-P[1][0], P[1][1])]
        # quilla -> pantoque E -> trancanil E -> centro cubierta -> trancanil W -> pantoque W -> (cierra en quilla)
        # el centro de cubierta se inserta entre trancaniles
        return np.array(pts)

    def area_sumergida(self, x, calado, escora_deg=0.0, asiento_deg=0.0):
        """Seccion en x cortada por la superficie libre.  Devuelve dict(area, yc, zc, perim_mojado, poligono).
        calado: altura de la superficie libre sobre la linea base en x = Lw/2 y crujia; escora + = estribor abajo;
        asiento + = por popa.  Incluye la mascara del espejo."""
        p = self.p
        Tx = calado + (p.Lw / 2 - x) * np.tan(np.radians(asiento_deg))
        phi = np.radians(escora_deg)
        poly = self.poligono_seccion(x)
        # superficie libre (estribor abajo con escora+): z - y*tan(phi) <= Tx  ->  -sin(phi)*y + cos(phi)*z <= Tx*cos(phi)
        poly = _clip(poly, -np.sin(phi), np.cos(phi), Tx * np.cos(phi))
        # mascara del espejo: z >= T - x/tan(rake)
        if len(poly) and self.tanr > 0:
            zcut = p.T - x / self.tanr
            if zcut > 0:
                poly = _clip(poly, 0.0, -1.0, -zcut)
        if len(poly) < 3:
            return dict(area=0.0, yc=0.0, zc=0.0, perim=0.0, poligono=poly)
        A, yc, zc = _area_centroid(poly)
        # perimetro mojado: aristas de casco (quilla-pantoque-trancanil ambas bandas) bajo la superficie libre
        P = self.seccion(x)
        hull = np.array([(-P[2][0], P[2][1]), (-P[1][0], P[1][1]), tuple(P[0]), tuple(P[1]), tuple(P[2])])
        perim = 0.0
        for a, b in zip(hull[:-1], hull[1:]):
            perim += _len_bajo(a, b, -np.sin(phi), np.cos(phi), Tx * np.cos(phi))
        return dict(area=A, yc=yc, zc=zc, perim=perim, poligono=poly)

    def volumen(self, calado, escora_deg=0.0, asiento_deg=0.0, n=161):
        """Volumen sumergido y centro de carena (LCB, TCB, VCB) para calado/escora/asiento arbitrarios."""
        p = self.p
        xs = np.linspace(0, self.x_top, n)
        r = [self.area_sumergida(x, calado, escora_deg, asiento_deg) for x in xs]
        A = np.array([q["area"] for q in r]); yc = np.array([q["yc"] for q in r]); zc = np.array([q["zc"] for q in r])
        V = _simpson(A, xs)
        return dict(V=V, LCB=_simpson(A * xs, xs) / V, TCB=_simpson(A * yc, xs) / V, VCB=_simpson(A * zc, xs) / V)

    def calado_para_volumen(self, V, escora_deg=0.0, asiento_deg=0.0):
        return brentq(lambda t: self.volumen(t, escora_deg, asiento_deg)["V"] - V, 0.05, 2.2, xtol=1e-5)

    def calado_para_delta(self, Delta, rho=RHO_SW):
        """Calado (flotacion horizontal, sin asiento) para un desplazamiento dado [t]."""
        return brentq(lambda t: self.hidrostaticas(t, rho, n=801)["Delta"] - Delta, 0.1, 2.2, xtol=1e-6)


# ---------------------------------------------------------------------- utilidades geometricas
def _simpson(f, x):
    n = len(x)
    if n % 2 == 0:  # Simpson necesita impar
        return np.trapezoid(f, x)
    h = (x[-1] - x[0]) / (n - 1)
    return h / 3 * (f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum())


def _clip(poly, a, b, d):
    """Sutherland-Hodgman: conserva a*y + b*z <= d."""
    out = []
    n = len(poly)
    for i in range(n):
        P, Q = poly[i], poly[(i + 1) % n]
        fp, fq = a * P[0] + b * P[1] - d, a * Q[0] + b * Q[1] - d
        if fp <= 0:
            out.append(tuple(P))
        if (fp < 0 < fq) or (fq < 0 < fp):
            t = fp / (fp - fq)
            out.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
    return np.array(out)


def _area_centroid(poly):
    y, z = poly[:, 0], poly[:, 1]
    y2, z2 = np.roll(y, -1), np.roll(z, -1)
    cr = y * z2 - y2 * z
    A = 0.5 * cr.sum()
    if abs(A) < 1e-14:
        return 0.0, 0.0, 0.0
    return abs(A), ((y + y2) * cr).sum() / (6 * A), ((z + z2) * cr).sum() / (6 * A)


def _len_bajo(P, Q, a, b, d):
    fp, fq = a * P[0] + b * P[1] - d, a * Q[0] + b * Q[1] - d
    L = float(np.hypot(Q[0] - P[0], Q[1] - P[1]))
    if fp <= 0 and fq <= 0:
        return L
    if fp > 0 and fq > 0:
        return 0.0
    t = fp / (fp - fq)
    return L * (t if fp < 0 else 1 - t)


def secciones(casco, paso=0.5, x_max=None):
    """Lista de (n, x, puntos[4,2]) de las cuadernas #0.. cada `paso` m desde Ppp (n=#cuaderna)."""
    xm = casco.x_top if x_max is None else x_max
    n = int(np.floor(xm / paso + 1e-9))
    return [(i, i * paso, casco.seccion(i * paso)) for i in range(n + 1)]


if __name__ == "__main__":
    c = Casco()
    h = c.hidrostaticas(c.p.T)
    for k, v in h.items():
        print(f"{k:8s} {v:10.4f}")
