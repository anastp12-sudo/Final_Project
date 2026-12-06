"""Agente 7 - motor propio e INDEPENDIENTE de hidrostaticas y estabilidad (C1.V1).
No importa nada de calculos/agente3 ni agente4: lee SOLO el CSV de offsets (calculos/agente3/salida_c03/offsets_puntos.csv).
Seccion en cada x: hexagono simetrico quilla - pantoque - trancanil - centro de cubierta (a cubierta: variante 'A' de A4).
Interpolacion longitudinal PCHIP de las 6 coordenadas entre cuadernas (0,5 m). Espejo: plano inclinado 4 gr (tope hacia popa)
que pasa por (x=0, z=0,98). Integracion de Simpson en x (N estaciones, impar).
Ejes: x desde Ppp (+proa), y + a estribor, z desde linea base. Escora + = estribor abajo; asiento + = por popa.
Vertical del mundo en ejes del casco: n = (sin th, -cos th sin ph, cos th cos ph). Sumergido: n.p < d, d = n.(Lw/2, 0, T).
GZ = (B - G).w con w = horizontal transversal (+ estribor); equilibrio longitudinal: (B - G).u = 0 (u = horizontal longitudinal)."""
import os, csv
import numpy as np
from scipy.interpolate import PchipInterpolator

H = os.path.dirname(os.path.abspath(__file__))
OFF = os.path.abspath(os.path.join(H, "..", "..", "agente3", "salida_c03", "offsets_puntos.csv"))
LW = 19.5; RHO = 1.025; T_DIS = 0.98; RAKE = np.radians(4.0); XREF = LW / 2


def cargar_offsets(path=OFF):
    d = {}
    with open(path) as f:
        for r in csv.DictReader(f):
            c = r["cuaderna"]
            d.setdefault(c, {})[r["punto"]] = (float(r["x_m"]), float(r["y_m"]), float(r["z_m"]))
    nums = sorted(int(k) for k in d if k != "roda")
    xs = [0.5 * n for n in nums] + [d["roda"]["quilla"][0]]
    keys = [str(n) for n in nums] + ["roda"]
    cols = {k: [] for k in ("zk", "hc", "zc", "hd", "zd", "zcc")}
    for k in keys:
        s = d[k]
        cols["zk"].append(s["quilla"][2]); cols["hc"].append(s["pantoque"][1]); cols["zc"].append(s["pantoque"][2])
        cols["hd"].append(s["trancanil"][1]); cols["zd"].append(s["trancanil"][2]); cols["zcc"].append(s["centro_cubierta"][2])
    return np.array(xs), {k: np.array(v) for k, v in cols.items()}


class Casco:
    def __init__(self, N=2001, off=OFF, data=None, xrange=None, transom=True):
        """data=(xs, cols) permite casos analiticos (caja, cuna); xrange=(x0,x1); transom=False desactiva el espejo inclinado."""
        xs, c = data if data is not None else cargar_offsets(off)
        self.xs_st = xs
        self.itp = {k: PchipInterpolator(xs, v) for k, v in c.items()}
        self.xmin, self.xmax = xrange if xrange else (-0.1137, xs[-1])
        self.N = N if N % 2 == 1 else N + 1
        self.x = np.linspace(self.xmin, self.xmax, self.N)
        self.dx = self.x[1] - self.x[0]
        w = np.ones(self.N); w[1:-1:2] = 4; w[2:-1:2] = 2; self.w = w * self.dx / 3
        xc = np.clip(self.x, 0.0, None)
        S = {k: self.itp[k](xc) for k in self.itp}
        for k in ("hc", "hd"): S[k] = np.clip(S[k], 0, None)
        self.S = S
        # vertices (N,6,2) CCW: K, P, S, C, S', P'
        y = np.stack([np.zeros(self.N), S["hc"], S["hd"], np.zeros(self.N), -S["hd"], -S["hc"]], 1)
        z = np.stack([S["zk"], S["zc"], S["zd"], S["zcc"], S["zd"], S["zc"]], 1)
        self.V = np.stack([y, z], 2)
        # estaciones afectadas por el espejo (plano z_t(x) = T - x/tan(rake)): corte escalar
        zt = T_DIS - self.x / np.tan(RAKE) if transom else np.full(self.N, -1e9)
        self.mask_tr = zt > S["zk"] - 1e-9
        self.zt = zt

    # ---------------- recorte vectorizado por semiplano (poligono convexo) ----------------
    @staticmethod
    def _acc(Ay, Az, By, Bz, m):
        cr = np.where(m, Ay * Bz - By * Az, 0.0)
        return 0.5 * cr, cr * (Ay + By) / 6.0, cr * (Az + Bz) / 6.0

    def secciones(self, n, d):
        """area, momento y_, z_ (integral de y dA, z dA) y ancho de flotacion por estacion. n=(nx,ny,nz)."""
        nx, ny, nz = n
        V = self.V; N = self.N
        c = d - nx * self.x                                         # (N,)
        f = ny * V[:, :, 0] + nz * V[:, :, 1] - c[:, None]          # (N,6)
        A = np.zeros(N); My = np.zeros(N); Mz = np.zeros(N)
        ex = np.zeros((N, 2)); en = np.zeros((N, 2)); nex = np.zeros(N, int); nen = np.zeros(N, int)
        for i in range(6):
            j = (i + 1) % 6
            P = V[:, i, :]; Q = V[:, j, :]; fp = f[:, i]; fq = f[:, j]
            both = (fp <= 0) & (fq <= 0)
            exitm = (fp <= 0) & (fq > 0)
            entrm = (fp > 0) & (fq <= 0)
            t = np.where(exitm | entrm, fp / np.where(fp - fq == 0, 1, fp - fq), 0.0)
            X = P + (Q - P) * t[:, None]
            # tramo interior
            Sa = np.where(entrm[:, None], X, P); Sb = np.where(exitm[:, None], X, Q)
            m = both | exitm | entrm
            a, my, mz = self._acc(Sa[:, 0], Sa[:, 1], Sb[:, 0], Sb[:, 1], m)
            A += a; My += my; Mz += mz
            ex = np.where(exitm[:, None], X, ex); nex += exitm
            en = np.where(entrm[:, None], X, en); nen += entrm
        ch = (nex >= 1) & (nen >= 1)
        a, my, mz = self._acc(ex[:, 0], ex[:, 1], en[:, 0], en[:, 1], ch)
        A += a; My += my; Mz += mz
        ancho = np.where(ch, np.abs(en[:, 0] - ex[:, 0]), 0.0)
        # casos sin cruces: todo adentro (area del poligono completo ya acumulada) o todo afuera (0 acumulado) -> OK
        bad = (nex > 1) | (nen > 1) | self.mask_tr
        if bad.any():
            for k in np.nonzero(bad)[0]:
                A[k], My[k], Mz[k], ancho[k] = self._sh(k, n, d)
        return A, My, Mz, ancho

    # ---------------- Sutherland-Hodgman escalar (espejo y casos no convexos) ----------------
    def _sh(self, k, n, d):
        nx, ny, nz = n
        poly = [tuple(p) for p in self.V[k]]
        planes = [(ny, nz, d - nx * self.x[k]), (0.0, -1.0, -self.zt[k])]      # a y + b z <= c ; z >= zt
        ancho = 0.0
        for q, (a, b, cc) in enumerate(planes):
            out = []
            m = len(poly)
            cross = []
            for i in range(m):
                P = poly[i]; Q = poly[(i + 1) % m]
                fp = a * P[0] + b * P[1] - cc; fq = a * Q[0] + b * Q[1] - cc
                if fp <= 0: out.append(P)
                if (fp <= 0 < fq) or (fq <= 0 < fp):
                    t = fp / (fp - fq); X = (P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])); out.append(X); cross.append(X)
            poly = out
            if len(poly) < 3: return 0.0, 0.0, 0.0, 0.0
        a0, b0, c0 = planes[0]
        ys = [p[0] for p in poly if abs(a0 * p[0] + b0 * p[1] - c0) < 1e-9]
        ancho = (max(ys) - min(ys)) if len(ys) >= 2 else 0.0
        A = My = Mz = 0.0
        for i in range(len(poly)):
            P = poly[i]; Q = poly[(i + 1) % len(poly)]
            cr = P[0] * Q[1] - Q[0] * P[1]
            A += 0.5 * cr; My += cr * (P[0] + Q[0]) / 6.0; Mz += cr * (P[1] + Q[1]) / 6.0
        return A, My, Mz, ancho

    # ---------------- magnitudes integrales ----------------
    def integrales(self, T, th_deg, ph_deg):
        th = np.radians(th_deg); ph = np.radians(ph_deg)
        n = (np.sin(th), -np.cos(th) * np.sin(ph), np.cos(th) * np.cos(ph))
        d = n[0] * XREF + n[2] * T
        A, My, Mz, b = self.secciones(n, d)
        Vv = np.dot(self.w, A)
        if Vv <= 1e-9: return dict(V=0.0, B=(0, 0, 0), n=n, d=d, b=b, A=A)
        Bx = np.dot(self.w, A * self.x) / Vv; By = np.dot(self.w, My) / Vv; Bz = np.dot(self.w, Mz) / Vv
        return dict(V=Vv, B=(Bx, By, Bz), n=n, d=d, b=b, A=A)

    def hidro_vertical(self, T, th_deg=0.0):
        """Hidrostaticas con escora 0 y asiento th (plano de flotacion cortando cada seccion en linea horizontal)."""
        r = self.integrales(T, th_deg, 0.0); b = r["b"]; w = self.w
        Awp = np.dot(w, b); LCF = np.dot(w, b * self.x) / Awp
        IT = np.dot(w, b ** 3) / 12.0
        IL = np.dot(w, b * self.x ** 2) - Awp * LCF ** 2
        V = r["V"]; KB = r["B"][2]
        out = dict(V=V, Delta=V * RHO, LCB=r["B"][0], KB=KB, Awp=Awp, LCF=LCF, IT=IT, BMt=IT / V, KMt=KB + IT / V,
                   BMl=IL / V, KMl=KB + IL / V, TPC=RHO * Awp / 100.0, MTC=RHO * IL / (100.0 * LW))
        # area de la maestra a x = Lw/2 y manga en flotacion
        k = np.argmin(abs(self.x - XREF)); out["Am"] = r["A"][k]; out["bwl"] = b.max()
        out["CB"] = V / (LW * out["bwl"] * T) if T > 0 else 0
        return out

    # ---------------- equilibrio y GZ ----------------
    @staticmethod
    def ejes(th_deg, ph_deg):
        th = np.radians(th_deg); ph = np.radians(ph_deg)
        n = np.array([np.sin(th), -np.cos(th) * np.sin(ph), np.cos(th) * np.cos(ph)])
        ex = np.array([1.0, 0, 0]); ey = np.array([0, 1.0, 0])
        u = ex - ex @ n * n; u /= np.linalg.norm(u)
        w = ey - ey @ n * n - (ey @ u) * u; w /= np.linalg.norm(w)
        return n, u, w

    def _res(self, T, th, ph, V0, G):
        r = self.integrales(T, th, ph)
        n, u, w = self.ejes(th, ph)
        h = np.array(r["B"]) - np.array(G)
        return np.array([r["V"] - V0, h @ u]), r, h @ w

    def equilibrio(self, V0, G, ph_deg, guess=(0.93, 0.0), tol=1e-9):
        """Libre trimado a escora ph: resuelve (T, th) con V = V0 y (B-G).u = 0. Devuelve dict con GZ."""
        T, th = guess
        for it in range(60):
            f, r, gz = self._res(T, th, ph_deg, V0, G)
            if abs(f[0]) < tol * 100 and abs(f[1]) < tol * 100: break
            eT, eth = 1e-4, 1e-3
            fT = (self._res(T + eT, th, ph_deg, V0, G)[0] - f) / eT
            fth = (self._res(T, th + eth, ph_deg, V0, G)[0] - f) / eth
            J = np.stack([fT, fth], 1)
            try: dx = np.linalg.solve(J, -f)
            except np.linalg.LinAlgError: break
            dx[0] = np.clip(dx[0], -0.15, 0.15); dx[1] = np.clip(dx[1], -1.5, 1.5)
            T += dx[0]; th += dx[1]
        f, r, gz = self._res(T, th, ph_deg, V0, G)
        return dict(T=T, th=th, GZ=gz, B=r["B"], res=f, n=r["n"], d=r["d"], V=r["V"])
