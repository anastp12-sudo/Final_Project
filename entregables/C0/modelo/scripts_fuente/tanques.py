"""C0.4.3  Modulo de tanques y espacios (reemplazo de Maxsurf Stability, solo para la geometria de tanques).
Agente 4.  Usa el casco de A3 (calculos/agente3/casco.py): MISMOS EJES (x desde el espejo/Ppp + a proa, y + a estribor,
z desde la linea base + arriba; escora + = estribor abajo; asiento + = por popa).  Unidades m, m3, t, t*m.

Cada espacio se define por una caja  x1<=x<=x2, y1<=y<=y2, z1<=z<=z2  INTERSECTADA con el casco (poligono de cada cuaderna
recortado por la caja, y por el plano del espejo).  Los volumenes son GEOMETRICOS (a la superficie interior = lineas del casco A3);
el espesor de chapa y el refuerzo interno se descuentan con `f_estr` (factor estructural, [EST] 0,97 integral / 1,00 independiente
con cota ya neta).  Llenado maximo 98 % (EN ISO/practica: expansion termica y venteo) y volumen no aprovechable `inutil_frac`.

API:
  E = Espacio(nombre, x1,x2,y1,y2,z1,z2, fluido='gasoil', rho=0.85, f_estr=0.97, llenado_max=0.98, inutil_frac=0.015, tipo='tanque')
  E.props(h, escora=0, asiento=0)  -> dict(V, LCG, TCG, VCG, I_T, I_L, A_fs, ...)  con superficie libre a z=h (en x=centro de la caja, y=0)
  E.tabla(n=21)                    -> lista de dicts: sonda, % altura, V geom, V neto, masa, LCG,TCG,VCG, I_T, I_L, momento de sup. libre rho*I_T
  E.nivel_para_volumen(V, escora, asiento) -> h
  E.condicion(frac)                -> V, masa, LCG, TCG, VCG, rho*I_T con llenado frac (0-1) de la capacidad neta (llenado_max)
"""
import os, sys, json
import numpy as np
from scipy.optimize import brentq

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "..", "agente3"))
import casco as C                                     # noqa: E402
from casco import _clip, _area_centroid, _simpson     # noqa: E402

_CASCO = None
def casco():
    global _CASCO
    if _CASCO is None:
        _CASCO = C.Casco()
    return _CASCO


def _corda(poly, a, b, d):
    """Puntos (y,z) donde el poligono corta la recta a*y+b*z=d. Devuelve (y_min, y_max) o None."""
    pts = []
    n = len(poly)
    for i in range(n):
        P, Q = poly[i], poly[(i + 1) % n]
        fp, fq = a * P[0] + b * P[1] - d, a * Q[0] + b * Q[1] - d
        if abs(fp) < 1e-9 and abs(fq) < 1e-9:
            pts += [P[0], Q[0]]
        elif (fp <= 1e-9 and fq >= -1e-9) or (fp >= -1e-9 and fq <= 1e-9):
            if abs(fp - fq) > 1e-12:
                t = fp / (fp - fq)
                pts.append(P[0] + t * (Q[0] - P[0]))
    return (min(pts), max(pts)) if len(pts) >= 2 else None


class Espacio:
    def __init__(self, nombre, x1, x2, y1, y2, z1, z2, fluido="gasoil", rho=0.85, f_estr=0.97, llenado_max=0.98,
                 inutil_frac=0.015, tipo="tanque", n_x=61, material="", nota=""):
        self.nombre, self.fluido, self.rho, self.tipo = nombre, fluido, rho, tipo
        self.x1, self.x2, self.y1, self.y2, self.z1, self.z2 = x1, x2, y1, y2, z1, z2
        self.f_estr, self.llenado_max, self.inutil_frac, self.material, self.nota = f_estr, llenado_max, inutil_frac, material, nota
        self.n_x = n_x if n_x % 2 == 1 else n_x + 1
        self.xs = np.linspace(x1, x2, self.n_x)
        self.xc = 0.5 * (x1 + x2)
        self._polys = [self._poly_caja(x) for x in self.xs]
        zs = [p[:, 1] for p in self._polys if len(p) >= 3]
        self.zmin = min(z.min() for z in zs); self.zmax = max(z.max() for z in zs)

    def _poly_caja(self, x):
        c = casco(); poly = c.poligono_seccion(x)
        poly = _clip(poly, 1.0, 0.0, self.y2)
        if len(poly) >= 3: poly = _clip(poly, -1.0, 0.0, -self.y1)
        if len(poly) >= 3: poly = _clip(poly, 0.0, 1.0, self.z2)
        if len(poly) >= 3: poly = _clip(poly, 0.0, -1.0, -self.z1)
        if len(poly) >= 3 and c.tanr > 0:                       # espejo
            zcut = c.p.T - x / c.tanr
            if zcut > 0: poly = _clip(poly, 0.0, -1.0, -zcut)
        return poly

    # ------------------------------------------------------------------ propiedades a una superficie libre dada
    def props(self, h, escora=0.0, asiento=0.0):
        """Superficie libre: plano que pasa por z=h en (x=xc, y=0), escora + estribor abajo, asiento + por popa."""
        phi, th = np.radians(escora), np.radians(asiento)
        A = np.zeros(self.n_x); Ay = A.copy(); Az = A.copy(); W = A.copy(); Wy = A.copy()
        for i, (x, poly) in enumerate(zip(self.xs, self._polys)):
            if len(poly) < 3: continue
            Tx = h + (self.xc - x) * np.tan(th)
            q = _clip(poly, -np.sin(phi), np.cos(phi), Tx * np.cos(phi))
            if len(q) < 3: continue
            a, yc, zc = _area_centroid(q)
            A[i], Ay[i], Az[i] = a, a * yc, a * zc
            ch = _corda(q, -np.sin(phi), np.cos(phi), Tx * np.cos(phi))
            if ch is not None and Tx < self.zmax - 1e-9 and Tx > self.zmin + 1e-9:
                W[i] = ch[1] - ch[0]; Wy[i] = 0.5 * (ch[0] + ch[1])
        x = self.xs; S = lambda f: _simpson(f, x)
        V = S(A)
        if V < 1e-9:
            return dict(V=0.0, LCG=self.xc, TCG=0.0, VCG=self.z1, I_T=0.0, I_L=0.0, A_fs=0.0)
        Aw = S(W)
        if Aw > 1e-9:
            xcf = S(W * x) / Aw; ycf = S(W * Wy) / Aw
            IT = S(W ** 3 / 12 + W * (Wy - ycf) ** 2); IL = S(W * (x - xcf) ** 2)
        else:
            IT = IL = 0.0
        return dict(V=V, LCG=S(A * x) / V, TCG=S(Ay) / V, VCG=S(Az) / V, I_T=IT, I_L=IL, A_fs=Aw)

    @property
    def V_geom(self):
        return self.props(self.zmax + 1.0)["V"]

    @property
    def V_neto(self):
        """Capacidad neta llena (98 %, factor estructural)."""
        return self.V_geom * self.f_estr * self.llenado_max

    @property
    def V_util(self):
        """Capacidad aprovechable = neta - volumen no aprovechable (fondo/aspiracion)."""
        return self.V_geom * self.f_estr * (self.llenado_max - self.inutil_frac)

    def nivel_para_volumen(self, V, escora=0.0, asiento=0.0):
        if V <= 0: return self.zmin
        f = lambda h: self.props(h, escora, asiento)["V"] - V
        hi = self.zmax + 2.0
        return brentq(f, self.zmin - 1.0, hi, xtol=1e-6)

    def condicion(self, frac):
        """Llenado frac (0-1) respecto de la capacidad neta (98 %). Devuelve volumen real, masa y centros (upright)."""
        Vg = self.V_geom * frac * self.llenado_max
        if Vg <= 1e-9:
            return dict(V=0.0, masa=0.0, LCG=self.xc, TCG=0.0, VCG=self.z1, rhoIT=0.0, h=self.zmin)
        h = self.nivel_para_volumen(Vg)
        p = self.props(h)
        fs = self.rho * p["I_T"] if frac < 0.999 else 0.0     # tanque al 98 % (frac = 1) se toma como lleno: sin superficie libre
        return dict(V=Vg * self.f_estr, masa=Vg * self.f_estr * self.rho, LCG=p["LCG"], TCG=p["TCG"], VCG=p["VCG"], rhoIT=fs, h=h)

    def tabla(self, n=21):
        """Tabla volumen-vs-nivel (sonda desde el fondo del tanque), nivel uniforme en altura."""
        hs = np.linspace(self.zmin, self.zmax, n)
        out = []
        for h in hs:
            p = self.props(h)
            out.append(dict(sonda_m=h - self.zmin, nivel_z_m=h, pct_altura=100 * (h - self.zmin) / (self.zmax - self.zmin), V_geom_m3=p["V"],
                            V_neto_m3=p["V"] * self.f_estr, pct_llenado=100 * p["V"] / self.V_geom, masa_t=p["V"] * self.f_estr * self.rho,
                            LCG_m=p["LCG"], TCG_m=p["TCG"], VCG_m=p["VCG"], I_T_m4=p["I_T"], I_L_m4=p["I_L"],
                            momento_sl_t_m=self.rho * p["I_T"] if 0 < p["V"] < self.V_geom * 0.9999 else 0.0))
        return out

    def dict_def(self):
        return dict(nombre=self.nombre, tipo=self.tipo, fluido=self.fluido, rho=self.rho, x1=self.x1, x2=self.x2, y1=self.y1, y2=self.y2,
                    z1=self.z1, z2=self.z2, f_estr=self.f_estr, llenado_max=self.llenado_max, inutil_frac=self.inutil_frac,
                    material=self.material, nota=self.nota)


def desde_dict(d):
    k = {kk: d[kk] for kk in ("nombre", "x1", "x2", "y1", "y2", "z1", "z2") if kk in d}
    for kk in ("fluido", "rho", "f_estr", "llenado_max", "inutil_frac", "tipo", "material", "nota"):
        if kk in d: k[kk] = d[kk]
    return Espacio(**k)


def cargar_json(path):
    with open(path, encoding="utf-8") as f:
        D = json.load(f)
    lst = D["tanques"] if isinstance(D, dict) and "tanques" in D else D
    return [desde_dict(d) for d in lst]
