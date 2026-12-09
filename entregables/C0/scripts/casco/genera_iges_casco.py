"""genera_iges_casco.py - Casco C0 v14 (sin tunel: los offsets no cambian, A3-187) + 2 superficies del vacio del tunel (TUNEL_E/B) como superficies NURBS (IGES 128) para Maxsurf + verificacion.
C0.  Fuente geometrica: calculos/agente3/casco.py + casco_params.json (solo lectura).
Ejes: x desde Ppp (+proa), y a estribor, z desde linea base (+arriba), unidades m.
Uso: python3 genera_iges_casco.py   (escribe modelo/casco/casco_C0_v14.igs y verificacion_iges_C0_v14.txt)
"""
import os, sys, csv, datetime
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.optimize import brentq
from scipy.spatial import cKDTree

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "calculos", "agente3")); sys.dont_write_bytecode = True
from casco import Casco            # noqa: E402
import c08_iges as ig              # noqa: E402

OUT = os.path.join(RAIZ, "entregables", "C0", "modelo", "casco")
IGS = os.path.join(OUT, "casco_C0_v14.igs")
REP = os.path.join(OUT, "verificacion_iges_C0_v14.txt")
LB = 1.0   # longitud de fusion (m) de las reglas cerca del espejo inclinado


# ------------------------------------------------------------------ geometria
def construir(c):
    p = c.p
    xT = lambda z: (p.T - z) * c.tanr
    fK = lambda x: np.c_[x, 0 * x, c.zk(x)]
    fC = lambda x: np.c_[x, c.hc(x), c.zc(x)]
    fS = lambda x: np.c_[x, c.hd(x), c.zd(x)]
    fD = lambda x: np.c_[x, 0 * x, c.zd(x) + c.comb(x)]
    x0 = {}
    for k, f in (("K", fK), ("C", fC), ("S", fS), ("D", fD)):
        x0[k] = brentq(lambda x: x - xT(f(np.array([x]))[0, 2]), -0.5, 1.0)
    X0 = min(x0.values()); xc_end = p.s_e * p.Lw; xtop = c.x_top
    n1 = int(round((xc_end - X0) / 0.1)); n2 = max(2, int(round((xtop - xc_end) / 0.1)))
    G = np.r_[np.linspace(X0, xc_end, n1 + 1), np.linspace(xc_end, xtop, n2 + 1)[1:]]
    w = np.clip(1 - (G - X0) / LB, 0, 1) ** 2

    def curva(f, k, hasta):
        n = len(G) if hasta is None else hasta + 1
        xs = G[:n] + (x0[k] - X0) * w[:n]
        pts = f(xs)
        pts[0, 0] = x0[k]
        return G[:n], pts
    return dict(x0=x0, X0=X0, G=G, xc_end=xc_end, xtop=xtop, curva=curva, f=dict(K=fK, C=fC, S=fS, D=fD), n1=n1)


def spl(t, pts):
    t = (t - t[0]) / (t[-1] - t[0])
    s = make_interp_spline(t, pts, k=3)
    return s.t, s.c, s


def partir(t, c, x, k=3):
    """Inserta el nudo x hasta multiplicidad k+1 (Boehm) y parte la curva: devuelve (izq, der) = ((nudos, ctrl), (nudos, ctrl))."""
    t = list(t); c = [np.array(q) for q in c]
    while t.count(x) < k + 1:
        i = max(j for j in range(len(t) - 1) if t[j] <= x < t[j + 1])
        new = []
        for j in range(i - k + 1, i + 1):
            al = (x - t[j]) / (t[j + k] - t[j]); new.append((1 - al) * c[j - 1] + al * c[j])
        c = c[:i - k + 1] + new + c[i:]; t.insert(i + 1, x)
    j = t.index(x)
    assert np.allclose(c[j - 1], c[j])
    return (np.array(t[:j + k + 1]), np.array(c[:j])), (np.array(t[j:]), np.array(c[j:]))


def curvas(g, ks):
    out = {}
    for k in ks:
        t, pts = g["curva"](g["f"][k], k, None); out[k] = spl(t, pts)[:2]
    ts = (g["G"][g["n1"]] - g["G"][0]) / (g["G"][-1] - g["G"][0])
    return out, ts


def reglada(g, kl, ku, tramo):
    """Superficie reglada entre las curvas kl (v=0) y ku (v=1). tramo: 'todo' | 'popa' (hasta x=s_e*Lw) | 'proa' (desde ahi).
    Los tramos salen de las MISMAS curvas B-spline (inserccion de nudos): aristas compartidas exactas."""
    cv, ts = curvas(g, (kl, ku))
    (kn, cl), (_, cu) = cv[kl], cv[ku]
    if tramo != "todo":
        (kl_, cl_), (kr_, cr_) = partir(kn, cl, ts); (_, cu_), (_, cur_) = partir(kn, cu, ts)
        if tramo == "popa": kn, cl, cu = kl_ / ts, cl_, cu_
        else: kn, cl, cu = (kr_ - ts) / (1 - ts), cr_, cur_
    return dict(p=3, q=1, U=kn, V=np.array([0., 0., 1., 1.]), CP=np.stack([cl, cu]), curvas=None)


def espejada(s):
    m = dict(s); cp = s["CP"].copy(); cp[..., 1] *= -1; m["CP"] = cp; return m


def superficies(c):
    g = construir(c); sup = []
    fo = reglada(g, "K", "C", "popa"); co = reglada(g, "C", "S", "popa"); pr_ = reglada(g, "K", "S", "proa"); cu = reglada(g, "S", "D", "todo")
    x0 = g["x0"]; f = g["f"]
    P = lambda k: f[k](np.array([x0[k]]))[0]
    es = dict(p=1, q=1, U=np.array([0., 0., 1., 1.]), V=np.array([0., 0., 1., 1.]),
              CP=np.array([[P("K"), P("C")], [P("D"), P("S")]]))   # [v][u]
    for nm, s, col in (("FONDO", fo, 5), ("COSTA", co, 7), ("PROA", pr_, 6), ("CUBIE", cu, 3), ("ESPEJO", es, 2)):
        sup.append(dict(nombre=nm + "_E", color=col, **{k: v for k, v in s.items()}))
        m = espejada(s); sup.append(dict(nombre=nm + "_B", color=col, **{k: v for k, v in m.items()}))
    # orientacion: normal Su x Sv hacia afuera (respecto de un punto interior)
    ref = np.array([10.0, 0.0, 1.6])
    for s in sup:
        S = ig.Superficie(_params(s)); u = np.linspace(0.05, 0.95, 7)
        sg = 0
        for uu in u:
            for vv in (0.3, 0.7):
                uq = S.u0 + uu * (S.u1 - S.u0); vq = S.v0 + vv * (S.v1 - S.v0); e = 1e-5
                p0 = S.eval(uq, vq)[0]; a = (S.eval(uq + e, vq)[0] - p0); b = (S.eval(uq, vq + e)[0] - p0)
                sg += np.sign(np.dot(np.cross(a, b), p0 - ref))
        s["flip"] = sg < 0
        if s["flip"]:
            s["CP"] = s["CP"][::-1].copy()
    return g, sup


def _params(s):
    """Lista de parametros 128 (sin el codigo de entidad)."""
    CP = s["CP"]; n2, n1 = CP.shape[:2]
    a = [n1 - 1, n2 - 1, s["p"], s["q"], 0, 0, 1, 0, 0]
    a += list(s["U"]) + list(s["V"]) + [1.0] * (n1 * n2) + list(CP.reshape(-1))
    a += [0.0, 1.0, 0.0, 1.0]
    return a


# ------------------------------------------------------------------ superficies del tunel (vacio local, v14)
NUM_RAYOS = 360    # puntos por seccion (v, lineal cerrado)
NUM_X = 90         # secciones en x (u, cubico)


def seccion_rayos(Q, M):
    """Poligono convexo Q (n,2) -> M puntos por rayos de igual angulo desde el baricentro (parametrizacion continua en x)."""
    c0 = Q.mean(axis=0); th = np.linspace(0, 2 * np.pi, M, endpoint=False)
    d = np.c_[np.cos(th), np.sin(th)]; out = np.empty((M, 2))
    a, b = Q, np.roll(Q, -1, axis=0); e = b - a
    for k in range(M):
        # c0 + t d = a + s e
        den = d[k, 0] * (-e[:, 1]) - d[k, 1] * (-e[:, 0])
        with np.errstate(divide="ignore", invalid="ignore"):
            t = ((a[:, 0] - c0[0]) * (-e[:, 1]) - (a[:, 1] - c0[1]) * (-e[:, 0])) / den
            sg = (d[k, 0] * (a[:, 1] - c0[1]) - d[k, 1] * (a[:, 0] - c0[0])) / den
        ok = (t > 0) & (sg >= -1e-9) & (sg <= 1 + 1e-9)
        out[k] = c0 + t[ok].min() * d[k]
    return out


def superficies_tunel():
    """Vacio de cada tunel de helice como tubo B-spline (IGES 128): u = x (cubico, NUM_X secciones), v = contorno (lineal, cerrado).
    Fuente: calculos/agente3/c0_v14.py (CascoTunel.vacio_poly). Normal hacia afuera del vacio (hacia el material del casco)."""
    import c0_v14 as V
    CT = V.CT; xf = CT.x_fin(); xs = np.linspace(CT.tun.x0, xf - 0.004, NUM_X)
    sup = []
    for lado, nm in ((+1, "TUNEL_E"), (-1, "TUNEL_B")):
        P = np.empty((NUM_X, NUM_RAYOS + 1, 3))
        for i, x in enumerate(xs):
            Q = CT.vacio_poly(float(x), lado)
            assert len(Q) >= 3, (x, lado)
            R = seccion_rayos(Q, NUM_RAYOS); R = np.vstack([R, R[:1]])
            P[i, :, 0] = x; P[i, :, 1:] = R
        t = (xs - xs[0]) / (xs[-1] - xs[0])
        sp = make_interp_spline(t, P.reshape(NUM_X, -1), k=3)
        CPu = sp.c.reshape(len(sp.c), NUM_RAYOS + 1, 3)      # [u][v]
        CP = np.transpose(CPu, (1, 0, 2)).copy()             # [v][u]
        tv = np.linspace(0, 1, NUM_RAYOS + 1); V_ = np.r_[0.0, tv, 1.0]   # lineal sujeto: N+2 nudos (extremos repetidos)
        s = dict(nombre=nm, color=4, p=3, q=1, U=sp.t, V=V_, CP=CP, curvas=None)
        S_ = ig.Superficie(_params(s)); u = np.linspace(0.1, 0.9, 5); sg = 0
        c0 = np.array([xs[NUM_X // 2], lado * CT.tun.y, CT.tun.centro_z(float(xs[NUM_X // 2]))])
        for uu in u:
            for vv in (0.2, 0.55, 0.8):
                uq = S_.u0 + uu * (S_.u1 - S_.u0); vq = S_.v0 + vv * (S_.v1 - S_.v0); e = 1e-5
                p0 = S_.eval(uq, vq)[0]; a_ = S_.eval(uq + e, vq)[0] - p0; b_ = S_.eval(uq, vq + e)[0] - p0
                sg += np.sign(np.dot(np.cross(a_, b_), p0 - np.array([p0[0], c0[1], c0[2]])))
        s["flip"] = sg < 0
        if s["flip"]: s["CP"] = s["CP"][::-1].copy()
        s["xs"] = xs; s["lado"] = lado
        sup.append(s)
    return CT, sup


# ------------------------------------------------------------------ escritura IGES
def _fmt(v, ent=False):
    return str(int(v)) if ent else "%.10E" % v


def _renglones(tokens, de, seq0):
    out, cur = [], ""
    for i, t in enumerate(tokens):
        t = t + (";" if i == len(tokens) - 1 else ",")
        if len(cur) + len(t) > 64:
            out.append(cur); cur = ""
        cur += t
    out.append(cur)
    return ["%-64s%8d%s%7d" % (l, de, "P", seq0 + i) for i, l in enumerate(out)]


def escribir(sup, path, titulo="Casco C0 v14 NURBS IGES128; x proa, y estbr, z arriba; m"):
    S = ["%-72s%s%7d" % (titulo, "S", 1)]
    fecha = datetime.datetime.now().strftime("%y%m%d.%H%M%S")
    Gl = ["1H,,1H;,7HMaxsurf,16Hcasco_C0_v14.igs,6HPython,8HC0 v14.14,",
          "32,38,6,38,15,,1.00000,6,1HM,1,,",
          "13H%s,0.0001,21.03430,10HIngenieria,13HLancha_Pract.,6,0;" % fecha]
    Gs = ["%-72s%s%7d" % (l, "G", i + 1) for i, l in enumerate(Gl)]
    D, P = [], []
    seqD, seqP = 1, 1
    for k, s in enumerate(sup):
        a = _params(s)
        tok = ["128"] + [_fmt(v, ent=(j < 9)) for j, v in enumerate(a)]
        pl = _renglones(tok, seqD, seqP)
        D.append("%8d%8d%8s%8d%8d%8d%8d%8d%8s%s%7d" % (128, seqP, "", 1, 0, 0, 0, 0, "00000000", "D", seqD))
        D.append("%8d%8d%8d%8d%8d%8s%8s%8s%8d%s%7d" % (128, 0, s["color"], len(pl), 0, "", "", s["nombre"][:8].rjust(8), 0, "D", seqD + 1))
        P += pl; seqD += 2; seqP += len(pl)
    T = "S%7dG%7dD%7dP%7d%40sT%7d" % (1, len(Gs), len(D), len(P), "", 1)
    with open(path, "w") as f:
        f.write("\n".join(S + Gs + D + P + [T]) + "\n")


# ------------------------------------------------------------------ verificacion
def malla(S, nu, nv):
    us = np.linspace(S.u0, S.u1, nu + 1); vs = np.linspace(S.v0, S.v1, nv + 1)
    UU, VV = np.meshgrid(us, vs, indexing="ij")
    return S.eval(UU.ravel(), VV.ravel()).reshape(nu + 1, nv + 1, 3)


def seg_dist(pts, poly):
    a, b = poly[:-1], poly[1:]; ab = b - a; L2 = (ab ** 2).sum(1) + 1e-30
    d = np.empty(len(pts))
    for i, q in enumerate(pts):
        t = np.clip(((q - a) * ab).sum(1) / L2, 0, 1)
        d[i] = np.linalg.norm(a + t[:, None] * ab - q, axis=1).min()
    return d


def corte(Ms, xs):
    """Polilinea de estribor (y,z) del corte x=xs de la malla de superficies de estribor, ordenada por z."""
    pts = []
    for X in Ms:
        for j in range(X.shape[1]):
            x = X[:, j, 0]
            if x.min() <= xs <= x.max() and np.all(np.diff(x) > 0):
                pts.append([np.interp(xs, x, X[:, j, 1]), np.interp(xs, x, X[:, j, 2])])
    return np.array(pts)


def recortar(tri, T):
    """Recorta triangulos (N,3,3) a z<=T. Devuelve triangulos y segmentos de corte (M,2,2) en el plano."""
    out, seg = [], []
    for t in tri:
        z = t[:, 2]
        if np.all(z <= T): out.append(t); continue
        if np.all(z > T): continue
        poly = []; xit = ent = None
        for i in range(3):
            P, Q = t[i], t[(i + 1) % 3]
            if P[2] <= T: poly.append(P)
            if (P[2] - T) * (Q[2] - T) < 0:
                X = P + (T - P[2]) / (Q[2] - P[2]) * (Q - P); poly.append(X)
                if P[2] < T: xit = X
                else: ent = X
        for i in range(1, len(poly) - 1): out.append(np.array([poly[0], poly[i], poly[i + 1]]))
        if xit is not None and ent is not None: seg.append(np.array([xit[:2], ent[:2]]))
    return np.array(out), np.array(seg)


def verificar(c, g, sup, tun):
    L = []; pr = lambda s="": (L.append(s), print(s))
    sp = ig.leer(IGS); G_, ents, par = sp
    S = {ents[de]["nombre"]: ig.Superficie(par[de]) for de in ents if ents[de]["tipo"] == 128}
    ST = {n: S.pop(n) for n in [n for n in S if n.startswith("TUNEL")]}
    pr("VERIFICACION IGES casco_C0_v14.igs (relectura con calculos/agente3/c08_iges.py): casco SIN tunel (10 superficies) + 2 superficies de tunel (vacio)")
    pr("Entidades 128 leidas: %d (%s)" % (len(S), ", ".join(S)))
    # --- secciones vs offsets
    nu, nv = 1600, 6
    M = {n: malla(S[n], nu, nv) for n in S}
    Ms = [M["FONDO_E"], M["COSTA_E"], M["PROA_E"], M["CUBIE_E"]]
    rows = list(csv.DictReader(open(os.path.join(OUT, "offsets_puntos.csv"))))
    nombres = {"quilla": 0, "pantoque": 1, "trancanil": 2, "centro_cubierta": 3}
    sec = {}
    rows = [r for r in rows if r["cuaderna"].isdigit() and r["punto"] in nombres]
    for r in rows: sec.setdefault(int(r["cuaderna"]), []).append((nombres[r["punto"]], float(r["x_m"]), float(r["y_m"]), float(r["z_m"])))
    e_pt = []; e_hd = 0.0; peor = None
    # cuaderna 0: puntos en el plano del espejo (esquinas del espejo)
    esq = S["ESPEJO_E"].eval(np.array([0, 1, 1, 0.]), np.array([0, 0, 1, 1.]))   # K, Cs, D, Ss
    for (k, x, y, z) in sorted(sec[0]):
        e_pt.append(min(np.linalg.norm(np.array([x, y, z]) - q) for q in esq))
    for n in sorted(sec):
        if n == 0: continue
        xs = sec[n][0][1]
        poly = corte(Ms, xs)
        if len(poly) < 4: continue
        poly = poly[np.argsort(poly[:, 1], kind="stable")] if False else poly
        # offsets -> polilinea mia (distancia punto-segmento sobre el contorno ordenado como se genero)
        offs = np.array([[y, z] for k, x, y, z in sorted(sec[n])])
        d1 = seg_dist(offs, poly); e_pt += list(d1)
        # polilinea propia -> poligono de offsets (K,C,S,D)
        d2 = seg_dist(poly, offs); e_hd = max(e_hd, d2.max())
    e_pt = np.array(e_pt)
    pr("Secciones vs offsets (172 puntos, cuadernas #0-#41, offsets_puntos.csv): error max punto->superficie = %.2f mm; max superficie->poligono offsets = %.2f mm" % (1e3 * e_pt.max(), 1e3 * e_hd))
    # semimangas por nivel
    es = []
    for r in csv.DictReader(open(os.path.join(OUT, "offsets_semimangas.csv"), encoding="utf-8"), skipinitialspace=True) if False else []:
        pass
    with open(os.path.join(OUT, "offsets_semimangas.csv"), encoding="utf-8") as f:
        next(f); rd = csv.DictReader(f)
        for r in rd:
            n = int(r["cuaderna"])
            if n == 0: continue
            poly = corte(Ms[:3], float(r["x_m"]))
            for k, v in r.items():
                if k.startswith("y@z=") and v not in ("", None):
                    z = float(k[4:]); poly_z = poly[np.argsort(poly[:, 1])]
                    # primer cruce: mi y(z) usando polilinea quilla->trancanil (solo hasta trancanil)
                    zt = float(r["z_trancanil"])
                    if z > zt - 1e-6: continue
                    zk = float(r["z_quilla"])
                    sub = poly[np.argsort(poly[:, 1], kind="stable")]
                    if z < zk: continue
                    es.append(abs(np.interp(z, sub[:, 1], sub[:, 0]) - float(v)))
    es = np.array(es)
    pr("Semimangas y(z) vs offsets_semimangas.csv: n = %d, error max = %.2f mm" % (len(es), 1e3 * es.max()))
    # --- hidrostaticas
    Tcal = c.p.T; h = c.hidrostaticas(Tcal)
    tris = []
    for n in ("FONDO_E", "FONDO_B", "COSTA_E", "COSTA_B", "ESPEJO_E", "ESPEJO_B"):
        X = malla(S[n], 1200 if not n.startswith("ESPEJO") else 4, 12 if not n.startswith("ESPEJO") else 4)
        a, b, c_, d = X[:-1, :-1], X[1:, :-1], X[1:, 1:], X[:-1, 1:]
        t = np.concatenate([np.stack([a, b, c_], -1).transpose(0, 1, 3, 2).reshape(-1, 3, 3),
                            np.stack([a, c_, d], -1).transpose(0, 1, 3, 2).reshape(-1, 3, 3)])
        tris.append((n, t))
    V = 0.0; V2 = 0.0; A_m = 0.0; segs = []; o2 = np.array([10.0, 3.0, 1.0])
    for n, t in tris:
        rt, sg = recortar(t, Tcal)
        nA = 0.5 * np.cross(rt[:, 1] - rt[:, 0], rt[:, 2] - rt[:, 0])
        V += (rt[:, 0] * nA).sum() / 3.0; V2 += ((rt[:, 0] - o2) * nA).sum() / 3.0
        if not n.startswith("ESPEJO"): A_m += np.linalg.norm(nA, axis=1).sum()
        if len(sg): segs.append(sg)
    sg = np.concatenate(segs)
    Awp = abs(0.5 * (sg[:, 0, 0] * sg[:, 1, 1] - sg[:, 1, 0] * sg[:, 0, 1]).sum())
    V += Tcal * Awp / 3.0; V2 += (Tcal - o2[2]) * Awp / 3.0
    pr("Hidrostaticas a T = %.2f m: V_IGES = %.3f m3 vs C0 v14 (casco sin tunel) %.3f m3 (%.3f %%); S_IGES = %.2f m2 vs %.2f m2 (%.3f %%); Awp_IGES = %.2f vs %.2f m2 (%.2f %%)" % (
        Tcal, V, h["V"], 100 * (V / h["V"] - 1), A_m, h["S"], 100 * (A_m / h["S"] - 1), Awp, h["Awp"], 100 * (Awp / h["Awp"] - 1)))
    # --- cierre (aristas compartidas)
    bord = {}
    for n in S:
        s = S[n]; e = []
        uu = np.linspace(s.u0, s.u1, 6001); vv = np.linspace(s.v0, s.v1, 51)
        for (U, V_) in ((uu, np.full_like(uu, s.v0)), (uu, np.full_like(uu, s.v1)), (np.full_like(vv, s.u0), vv), (np.full_like(vv, s.u1), vv)):
            e.append(s.eval(U, V_))
        bord[n] = e
    # muestreo denso de bordes (interpolando entre muestras)
    def denso(P):
        d = np.linalg.norm(np.diff(P, axis=0), axis=1); m = max(2, int(d.sum() / 5e-4))
        s_ = np.r_[0, np.cumsum(d)]; t = np.linspace(0, s_[-1], m)
        return np.c_[[np.interp(t, s_, P[:, i]) for i in range(3)]].T
    gap = 0; nb = 0; peor = None
    arboles = {n: cKDTree(np.vstack([denso(e) for e in bord[n]])) for n in S}
    for n in S:
        for i, e in enumerate(bord[n]):
            if np.linalg.norm(np.diff(e, axis=0), axis=1).sum() < 1e-4: continue   # arista degenerada (punto)
            q = e[::20]
            d = np.min([arboles[m].query(q)[0] for m in S if m != n], axis=0)
            nb += 1
            if d.max() > gap: gap, peor = d.max(), (n, i)
    pr("Cierre: %d aristas no degeneradas, cada una coincide con la arista de otra superficie; hueco max = %.3f mm (%s arista %d)" % (nb, 1e3 * gap, peor[0], peor[1]))
    pr("Casco cerrado y normales hacia afuera: V por divergencia con origen desplazado = %.3f m3 (invariante, dif. %.1e m3)" % (V2, V2 - V))
    # --- tunel (vacio): secciones de la superficie releida contra vacio_poly de CascoTunel
    CT = tun[0]; xs = tun[1][0]["xs"]; ex = []; Vt = {}
    for n, Sg in ST.items():
        lado = +1 if n.endswith("_E") else -1; A_s = []; A_r = []
        for x in xs[::3]:
            u = Sg.u0 + (x - xs[0]) / (xs[-1] - xs[0]) * (Sg.u1 - Sg.u0)
            vv = np.linspace(Sg.v0, Sg.v1, 721); Q = Sg.eval(np.full_like(vv, u), vv)
            assert abs(Q[:, 0].mean() - x) < 2e-4
            y, z = Q[:, 1], Q[:, 2]; A_s.append(0.5 * abs(np.sum(y[:-1] * z[1:] - y[1:] * z[:-1])))
            R = CT.vacio_poly(float(x), lado); yr, zr = R[:, 0], R[:, 1]; A_r.append(0.5 * abs(np.sum(yr * np.roll(zr, -1) - np.roll(yr, -1) * zr)))
            d = seg_dist(Q[::6, 1:], np.vstack([R, R[:1]])); ex.append(d.max())
        A_s = np.array(A_s); A_r = np.array(A_r); Vt[n] = (np.trapezoid(A_s, xs[::3]), np.trapezoid(A_r, xs[::3]))
    pr("Tunel (vacio) vs CascoTunel.vacio_poly (c0_v14): %d secciones por tunel; desvio max punto->poligono = %.2f mm; V_IGES = %.4f / %.4f m3 (E / B) vs %.4f / %.4f m3 de la integral de vacio_poly (x %.2f a %.2f m); V de ambos = %.3f m3 (CascoTunel.volumen_vacio T 0,98: %.3f m3)" % (
        len(xs[::3]), 1e3 * max(ex), Vt["TUNEL_E"][0], Vt["TUNEL_B"][0], Vt["TUNEL_E"][1], Vt["TUNEL_B"][1], xs[0], xs[-1], Vt["TUNEL_E"][0] + Vt["TUNEL_B"][0], CT.volumen_vacio(0.98, 0.0, 0.0)["V"]))
    pr("Criterios: error secciones < 10 mm: %s; V y S dentro de +-1 %%: %s; hueco < 1 mm: %s" % (
        "CUMPLE" if max(e_pt.max(), e_hd, es.max()) < 0.01 else "NO CUMPLE",
        "CUMPLE" if abs(V / h["V"] - 1) < .01 and abs(A_m / h["S"] - 1) < .01 else "NO CUMPLE",
        "CUMPLE" if gap < 1e-3 else "NO CUMPLE"))
    pr("Tunel: desvio de secciones < 2 mm y V dentro de +-1 %% de la integral de referencia: %s" % ("CUMPLE" if max(ex) < 2e-3 and all(abs(a / b - 1) < .01 for a, b in Vt.values()) else "NO CUMPLE"))
    open(REP, "w", encoding="utf-8").write("\n".join(L) + "\n")


if __name__ == "__main__":
    c = Casco(); g, sup = superficies(c)
    tun = superficies_tunel()
    os.makedirs(OUT, exist_ok=True)
    escribir(sup + tun[1], IGS)
    print("IGES:", IGS, [ (s["nombre"], "flip" if s.get("flip") else "") for s in sup + tun[1]])
    verificar(c, g, sup, tun)
