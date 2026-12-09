"""A7 v14: motor propio (a7_motor de A7, c1/) + vacio de los 2 tuneles leido de tunel_secciones_v14.csv (DATO de A3: poligonos y,z por x).
No importa modulos de A3/A4. Vacio = 2 tuneles (y y -y). Integracion trapezoidal en x entre las 13 estaciones del CSV (extremos: area 0 en x=0 y x=largo+...)."""
import os, sys, io, csv, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H, "..", ".."))
sys.path.insert(0, os.path.join(H, "..", "c1"))
import a7_motor as M
TUN = os.path.join(R, "agente3", "salida_c03", "tunel_secciones_v14.csv")
def cargar_tunel():
    L = open(TUN).readlines()[1:]
    d = {}
    for r in csv.DictReader(io.StringIO("".join(L))):
        d.setdefault(float(r["x_m"]), []).append((float(r["y_m"]), float(r["z_m"])))
    xs = sorted(d); return np.array(xs), [d[x] for x in xs]
def clip_poly(poly, a, b, c):
    """recorta poligono por a*y+b*z <= c"""
    out = []; m = len(poly)
    for i in range(m):
        P = poly[i]; Q = poly[(i+1) % m]; fp = a*P[0]+b*P[1]-c; fq = a*Q[0]+b*Q[1]-c
        if fp <= 0: out.append(P)
        if (fp <= 0 < fq) or (fq <= 0 < fp):
            t = fp/(fp-fq); out.append((P[0]+t*(Q[0]-P[0]), P[1]+t*(Q[1]-P[1])))
    return out
def pm(poly):
    A = My = Mz = 0.0
    for i in range(len(poly)):
        P = poly[i]; Q = poly[(i+1) % len(poly)]; cr = P[0]*Q[1]-Q[0]*P[1]
        A += 0.5*cr; My += cr*(P[0]+Q[0])/6; Mz += cr*(P[1]+Q[1])/6
    return A, My, Mz
class CascoT(M.Casco):
    def __init__(self, N=801, void=True, **k):
        super().__init__(N, **k)
        tx, tp = cargar_tunel(); self.void = void
        # el vacio nace en el espejo (x=0): se extiende la primera seccion (x 0,05) hasta x=0 (el CSV no incluye x<0,05)
        self.tx = np.concatenate([[0.0], tx]); self.tp = [tp[0]] + tp
        # poligonos orientados CCW, ambos tuneles
        self.polys = []
        for p in self.tp:
            P = list(p)
            if pm(P)[0] < 0: P = P[::-1]
            self.polys.append((P, [(-y, z) for (y, z) in P][::-1]))
    def vacio(self, n, d):
        """area, momento y, z, y x*A integrados (vol, x*, y*, z*) del vacio bajo el plano n.p<=d, ambos tuneles (trapecios en x; 0 en x=0 y en x=ultima estacion+0)"""
        nx, ny, nz = n; A = []; My = []; Mz = []
        for k, (P1, P2) in enumerate(self.polys):
            c = d - nx*self.tx[k]; a = 0; yy = 0; zz = 0
            for P in (P1, P2):
                q = clip_poly(P, ny, nz, c)
                if len(q) >= 3:
                    aa, my, mz = pm(q); a += aa; yy += my; zz += mz
            A.append(a); My.append(yy); Mz.append(zz)
        x = np.concatenate([[self.tx[0]], self.tx, [self.tx[-1]]]) if False else self.tx
        A = np.array(A); My = np.array(My); Mz = np.array(Mz)
        V = np.trapezoid(A, x); Mx = np.trapezoid(A*x, x); Myv = np.trapezoid(My, x); Mzv = np.trapezoid(Mz, x)
        return V, Mx, Myv, Mzv
    def integrales(self, T, th_deg, ph_deg):
        th = np.radians(th_deg); ph = np.radians(ph_deg)
        n = (np.sin(th), -np.cos(th)*np.sin(ph), np.cos(th)*np.cos(ph)); d = n[0]*M.XREF + n[2]*T
        A, My, Mz, b = self.secciones(n, d)
        Vv = np.dot(self.w, A); Mx = np.dot(self.w, A*self.x); Myt = np.dot(self.w, My); Mzt = np.dot(self.w, Mz)
        if self.void:
            v, mx, my, mz = self.vacio(n, d); Vv -= v; Mx -= mx; Myt -= my; Mzt -= mz
        if Vv <= 1e-9: return dict(V=0.0, B=(0, 0, 0), n=n, d=d, b=b, A=A)
        return dict(V=Vv, B=(Mx/Vv, Myt/Vv, Mzt/Vv), n=n, d=d, b=b, A=A)
if __name__ == "__main__":
    c = CascoT(801)
    n = (0, 0, 1); v, mx, my, mz = c.vacio(n, 5.0)
    print("vacio total (2 tuneles) %.4f m3 ; x_c %.3f y_c %.4f z_c %.3f" % (v, mx/v, my/v, mz/v))
    print("A por estacion:", [round(pm(p[0])[0], 4) for p in c.polys])
