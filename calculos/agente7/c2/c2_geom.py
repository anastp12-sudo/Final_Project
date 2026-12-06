"""C2.V (Agente 7) - Geometria independiente para resistencia: reutiliza SOLO mi motor a7_motor (C1), que lee el CSV de offsets de A3 (dato).
Condicion C1 plena (C0 v13): W 32,908 t, LCG 8,193 m, KG 1,787 m."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "c1"))
import a7_motor as M
COND = dict(C1=(32.908, 8.193, 1.787), C5=(29.235, 8.684, 1.838), C7=(27.642, None, None))
def equil(W, LCG, KG):
    c = M.Casco(1601); e = c.equilibrio(W / M.RHO, (LCG, 0.0, KG), 0.0, guess=(0.95, 0.0)); return c, e
def geom(W=32.908, LCG=8.193, KG=1.787, verbose=False):
    c, e = equil(W, LCG, KG); T, th = e["T"], e["th"]
    n = (np.sin(np.radians(th)), 0.0, np.cos(np.radians(th))); d = n[0]*M.XREF + n[2]*T
    A, My, Mz, b = c.secciones(n, d); V = np.dot(c.w, A)
    # estaciones: manga de flotacion y area de seccion; mojadura geometria (superficie por segmentos del casco bajo el plano)
    x = c.x; S = c.S
    # superficie mojada: perimetro mojado por estacion (polilinea quilla-pantoque-trancanil recortada por plano de flotacion)
    zw = (d - n[0]*x)/n[2]
    per = np.zeros(len(x))
    for k in range(len(x)):
        pts = [(0.0, S["zk"][k]), (S["hc"][k], S["zc"][k]), (S["hd"][k], S["zd"][k])]
        if S["zk"][k] >= zw[k]: continue
        L = 0.0
        for (y0, z0), (y1, z1) in zip(pts[:-1], pts[1:]):
            if z0 >= zw[k]: break
            if z1 > zw[k]: f = (zw[k]-z0)/(z1-z0); y1, z1 = y0+(y1-y0)*f, zw[k]
            L += np.hypot(y1-y0, z1-z0)
        per[k] = 2*L
    # espejo: estaciones con x<0 ya truncadas por plano de popa (mask_tr) -> aproximacion: se ignora el recorte (efecto < 1 %)
    Sw = np.dot(c.w, per)
    bmax = 2*S["hc"].max()
    # deadrise por estacion
    beta = np.degrees(np.arctan2(S["zc"]-S["zk"], S["hc"]))
    # Am a x = Lw/2 ; A_T: area sumergida del espejo (x = 0) 
    k0 = np.argmin(abs(x-0.0)); kA = np.argmin(abs(x-M.XREF))
    zs = np.linspace(S["zk"][k0], zw[k0], 2001); ys = np.interp(zs, [S["zk"][k0], S["zc"][k0], S["zd"][k0]], [0, S["hc"][k0], S["hd"][k0]])
    AT = 2*np.trapezoid(ys, zs)   # area inmersa del espejo (seccion en x=0 hasta la flotacion trimada)
    # area de la seccion transversal en el espejo y la maestra (x donde A es max)
    Amax = A.max(); xAmax = x[np.argmax(A)]
    out = dict(T=T, th=th, V=V, Delta=V*M.RHO, Sw=Sw, bwl_max=b.max(), bchine=bmax, At=AT, Am=Amax, xAm=xAmax, b_flot=b, x=x, beta=beta, A=A, zw=zw, S=S, c=c)
    return out
if __name__ == "__main__":
    g = geom()
    x = g["x"]
    print(f"T(Lw/2) {g['T']:.4f} m  asiento {g['th']:.3f} gr (+popa)  V {g['V']:.3f} m3  Delta {g['Delta']:.3f} t  Sw {g['Sw']:.1f} m2")
    print(f"bwl max {g['bwl_max']:.3f}  b chine max {g['bchine']:.3f}  At {g['At']:.3f}  Amax {g['Am']:.3f} (x {g['xAm']:.2f})  At/Ax {g['At']/g['Am']:.3f}")
    for xs in (0.0, 2.0, 4.0, 6.0, 8.193, 10.0, 12.0, 14.0, 16.0, 18.0, 19.0):
        k = np.argmin(abs(x-xs)); print(f"x {x[k]:6.2f}: beta {g['beta'][k]:5.1f} gr  b_flot {g['b_flot'][k]:.3f}  zw {g['zw'][k]:.3f} zk {g['S']['zk'][k]:.3f}")
