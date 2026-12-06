"""Geometria auxiliar C1: casilla (volumen de flotabilidad, variante B), area/centroide de viento, aberturas (A3-125), borde de cubierta. Fuentes: A3-124 (casilla x 7,5-13,0, ancho 3,2 m con chaflan a 2,0 m, techo z 5,05, V = 44,0 m3, centro 10,16),
aberturas.csv (A3-125), casco.py. Todo lo [EST] va rotulado."""
import os, sys, csv, math
import numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
A3 = os.path.join(H, "..", "..", "agente3")
import motor as MO

X0C, X1C, W1, W2, Z_TECHO = 7.5, 13.0, 1.6, 1.0, 5.05
def _prisma_vol(c, xc):
    xs = np.linspace(X0C, X1C, 2001); w = np.where(xs <= xc, W1, W1 + (W2-W1)*(xs-xc)/(X1C-xc)); z0 = np.array([float(c.zd(x)+c.comb(x)) for x in xs])
    A = 2*w*(Z_TECHO - z0); V = np.trapezoid(A, xs); return V, np.trapezoid(A*xs, xs)/V
def casilla(c, v_obj=44.0, z_piso=None):
    """Prisma de casilla; xc (inicio del chaflan) se calibra para V = 44,0 m3 (A3-124 punto 4; su base z 2,45 incluye el hueco bajo el piso de cabina). Devuelve (Prisma, xc, V, x_centro)."""
    xc = brentq(lambda t: _prisma_vol(c, t)[0] - v_obj, 7.6, 12.99)
    V, xcen = _prisma_vol(c, xc)
    w = lambda x: W1 if x <= xc else W1 + (W2-W1)*(x-xc)/(X1C-xc)
    return MO.Prisma(X0C, X1C, w, lambda x: float(c.zd(x)+c.comb(x)), Z_TECHO, n=551), xc, V, xcen

def viento(c, T, th=0.0, Lw=19.5, A_casilla=None, mastil=(1.0, 6.2)):
    """Area lateral sobre la flotacion (upright, con asiento th) y centroide vertical: casco (perfil entre arrufo y max(flotacion, quilla/roda)), casilla (perfil x 7,5-13,0 hasta z 5,05) y mastil/radar/barandilla (1,0 m2 a z 6,2 m [EST], A3-124).
    Devuelve (A [m2], zc [m s/linea base], Z = zc - T/2 [m] (IS 2.3: brazo desde el punto a mitad de calado), detalle)."""
    xs = np.linspace(c.x_aft, c.x_top, 4001); tt = math.tan(math.radians(th))
    Tx = T + (Lw/2 - xs)*tt; zd = np.array([float(c.zd(x)) for x in xs]); zk = np.array([float(c.zk(x)) for x in xs])
    lo = np.maximum(Tx, zk); h = np.clip(zd - lo, 0, None)
    # tramo de popa x<0: espejo; solo trancanil sobre flotacion (despreciable)
    Ah = np.trapezoid(h, xs); zh = np.trapezoid(h*(lo + zd)/2, xs)/Ah
    xc_ = np.linspace(X0C, X1C, 801); zdc = np.array([float(c.zd(x)+c.comb(x)) for x in xc_]); hc = Z_TECHO - zdc
    Ac = np.trapezoid(hc, xc_); zcas = np.trapezoid(hc*(zdc+Z_TECHO)/2, xc_)/Ac
    Am, zm = mastil
    A = Ah + Ac + Am; zc = (Ah*zh + Ac*zcas + Am*zm)/A
    return A, zc, zc - T/2, dict(A_casco=Ah, z_casco=zh, A_casilla=Ac, z_casilla=zcas, A_mastil=Am, z_mastil=zm)

def aberturas(path=os.path.join(A3, "salida_c1", "aberturas_c1.csv")):
    """Lee aberturas_c1.csv (A3-134, posiciones vigentes de C1 ronda 3; antes aberturas.csv de A3-125, con la boca de llenado provisoria y 52,5-59 gr [A4-112 corrige]). Devuelve lista de dict(id, clase, x0, x1, ymax, z, estado) para las filas con coordenadas; agrega la salida de gases (propuesta A3: x 0, |y| 1,1, z >= 1,5)."""
    out = []; sin = []
    for r in csv.DictReader(open(path, encoding="utf-8")):
        try:
            x0, x1, y0, y1, z = float(r["x0"]), float(r["x1"]), float(r["y0"]), float(r["y1"]), float(r["z_inf"])
            if any(np.isnan([x0, x1, y0, y1, z])): raise ValueError
        except ValueError:
            sin.append(r["id"]); continue
        out.append(dict(id=r["id"], clase=r["clase"], x0=x0, x1=x1, ymax=max(abs(y0), abs(y1)), z=z, estado=r["estado"], brazola=r["brazola_m"]))
    out.append(dict(id="E3_ESCAPE_GASES (z 1,5 [A3 propuesta])", clase="FALTA", x0=0.0, x1=0.0, ymax=1.1, z=1.5, estado="propuesta A3: solo cota minima", brazola=""))
    return out, sin
