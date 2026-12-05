"""c08_casco_ana.py - C0.8 / A3-110: casco de Ana (IGES de Maxsurf) -> offsets, hidrostaticas y comparacion con nuestro casco.
Agente 3. Reproducir:  python3 -I c08_casco_ana.py   (desde calculos/agente3; ~1-2 min)
Lector propio: c08_iges.py (IGES 5.x: 144 superficie recortada -> 128 NURBS + 142 -> 126/106). Sin Maxsurf.
Convencion del IGES (leida del archivo): unidades = metros (parametro G15 = 6 -> 'M', 1HM); x longitudinal +proa (casco desde x=-0,03 a 21,00),
y transversal: ESTRIBOR NEGATIVO / BABOR POSITIVO (convencion Maxsurf; las superficies '...S' tienen y<0), z desde la LINEA BASE z=0 (quilla en proa),
origen x=0 ~ espejo.  Aqui se reexpresa en nuestra convencion (x desde Ppp +proa, y + a estribor, z desde linea base).
El casco NO tiene cubierta: solo costados ('TOPSIDE'), fondo ('BOTTOM'), faja de pantoque ('CHINE'), proa (om_/op_/ne_fore), espejo y una chapa interna 'l recto'
(arco z 0,45-0,76 sobre el fondo en x -0,03..1,45; es una superficie interior -> no entra en la envolvente exterior, ver nota en decisiones).
Metodo: malla triangular de cada cara recortada (120 x 48 celdas) -> secciones por interseccion con planos x=cte -> semimanga exterior y(z) por
envolvente (max y) -> integrales en x (trapecios, dx 0,025 m) y z (dz 5 mm)."""
import os, sys, json, csv
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import c08_iges as I
import casco as C

HERE = os.path.dirname(os.path.abspath(__file__))
IGS = os.path.join(HERE, '../../contexto/material_ana/casco_ana/casco_3d_Ana.igs')
OUT = os.path.join(HERE, 'salida_c08'); os.makedirs(OUT, exist_ok=True)
RHO = 1.025
DELTA_OBJ = 34.673           # t: cierre v12 de A4 (A4-76/77); el pedido dice ~34,7
G, caras = I.caras(IGS)
print('Cabecera IGES:', G.split(',')[1:12], '-> unidades M (flag 6), LOA modelo 21,03430 en G')

# ---------------------------------------------------------------- mallas
EXT = ('OPSIDE', 'BOTTOM', 'CHINE', 'om_fore', 'op_fore', 'ne_fore')       # caras de la envolvente exterior (banda P, y>0)
tri = {}
for f in caras:
    if f['nombre'].endswith('P'):
        tri[f['nombre'][:-1]] = I.triangulos(f, 120, 48)
for k in tri: print(f'  cara {k:8s} triangulos {len(tri[k])}')
ALL = np.concatenate([tri[k] for k in tri if k.startswith(EXT)])
BOT = tri['BOTTOM']; CHI = tri['CHINE']

# ---------------------------------------------------------------- secciones
def cortar(T, x0):
    """segmentos (y1,z1,y2,z2) de la interseccion del plano x=x0 con triangulos T (N,3,3)"""
    s = T[:, :, 0] - x0
    s = np.where(np.abs(s) < 1e-12, 1e-12, s)
    sel = (s.min(1) < 0) & (s.max(1) > 0)
    if not sel.any(): return np.zeros((0, 4))
    t = T[sel]; ss = s[sel]; segs = []
    pts = []
    for a, b in ((0, 1), (1, 2), (2, 0)):
        c = ss[:, a] * ss[:, b] < 0
        w = ss[:, a] / (ss[:, a] - ss[:, b])
        p = t[:, a, 1:] + w[:, None] * (t[:, b, 1:] - t[:, a, 1:])
        pts.append((c, p))
    c = np.stack([q[0] for q in pts], 1); P = np.stack([q[1] for q in pts], 1)      # (n,3),(n,3,2)
    idx = np.argsort(~c, axis=1, kind='stable')[:, :2]
    n = len(t)
    p1 = P[np.arange(n), idx[:, 0]]; p2 = P[np.arange(n), idx[:, 1]]
    return np.c_[p1, p2]

DX = 0.025
XS = np.arange(-0.025, 21.0 + 1e-9, DX)
ZS = np.arange(0.0, 2.8 + 1e-9, 0.005)
Y = np.zeros((len(XS), len(ZS))); ZK = np.full(len(XS), np.nan)
YC = np.full(len(XS), np.nan); ZC = np.full(len(XS), np.nan); YCH = np.full(len(XS), np.nan); ZCH = np.full(len(XS), np.nan)
for i, x0 in enumerate(XS):
    sg = cortar(ALL, x0)
    if len(sg) == 0: continue
    y1, z1, y2, z2 = sg.T
    zlo = np.minimum(z1, z2); zhi = np.maximum(z1, z2)
    ZK[i] = zlo.min()
    act = (ZS[None, :] >= zlo[:, None]) & (ZS[None, :] <= zhi[:, None])
    dz = np.where(np.abs(z2 - z1) < 1e-12, 1.0, z2 - z1)
    yy = y1[:, None] + (ZS[None, :] - z1[:, None]) / dz[:, None] * (y2 - y1)[:, None]
    Y[i] = np.where(act, yy, 0.0).max(0)
    sb = cortar(BOT, x0)                                   # pantoque = borde exterior del fondo
    if len(sb):
        P = np.r_[sb[:, :2], sb[:, 2:]]; j = P[:, 0].argmax(); YC[i], ZC[i] = P[j]
    sc = cortar(CHI, x0)
    if len(sc):
        P = np.r_[sc[:, :2], sc[:, 2:]]; j = P[:, 0].argmax(); YCH[i], ZCH[i] = P[j]
Y = np.maximum(Y, 0)

# espejo: x en funcion de z (plano casi vertical)
esp = [f for f in caras if f['nombre'] == 'EspejoP'][0]
TE = I.triangulos(esp, 40, 40).reshape(-1, 3)
cx = np.polyfit(TE[:, 2], TE[:, 0], 1)                      # x = a z + b
print(f"Espejo: x = {cx[0]:.5f} z + {cx[1]:.4f}  (rake {np.degrees(np.arctan(cx[0])):.2f} deg, tope hacia popa si <0)")

def xppp(T): return np.polpolyval(cx, T) if False else float(np.polyval(cx, T))
def xstem(T):
    """x de la roda en crujia a la altura z=T (donde la quilla/roda cruza T), por interpolacion de ZK(x) en el tramo de proa"""
    k = np.where(~np.isnan(ZK))[0]; x = XS[k]; z = ZK[k]
    j = np.where((z[:-1] < T) & (z[1:] >= T) & (x[:-1] > 15))[0]
    if len(j) == 0: return np.nan
    j = j[0]; return x[j] + (T - z[j]) / (z[j + 1] - z[j]) * (x[j + 1] - x[j])

# ---------------------------------------------------------------- superficie mojada (triangulos recortados en z<T)
def area_bajo(T, tris, zc):
    a = 0.0
    z = tris[:, :, 2]; n_ab = (z > zc).sum(1)
    def A(p, q, r): return 0.5 * np.linalg.norm(np.cross(q - p, r - p), axis=-1)
    full = tris[n_ab == 0]; a += A(full[:, 0], full[:, 1], full[:, 2]).sum()
    for t in tris[(n_ab > 0) & (n_ab < 3)]:
        P = list(t); poly = []
        for k in range(3):
            p, q = P[k], P[(k + 1) % 3]
            if p[2] <= zc: poly.append(p)
            if (p[2] - zc) * (q[2] - zc) < 0:
                w = (zc - p[2]) / (q[2] - p[2]); poly.append(p + w * (q - p))
        for k in range(1, len(poly) - 1): a += A(poly[0], poly[k], poly[k + 1])
    return a

def hidro(T, mojada=True):
    jT = int(round(T / 0.005)); Tz = ZS[jT]
    xa = xppp(T); xb = xstem(T)
    m = (XS >= xa) & (XS <= xb)
    x = XS[m]; Yt = Y[m, :jT + 1]; z = ZS[:jT + 1]
    # area y momento en z de cada seccion (ambas bandas)
    A = 2 * np.trapezoid(Yt, z, axis=1); Mz = 2 * np.trapezoid(Yt * z, z, axis=1)
    V = np.trapezoid(A, x); LCB = np.trapezoid(A * x, x) / V; KB = np.trapezoid(Mz, x) / V
    y = Yt[:, -1]
    Awp = 2 * np.trapezoid(y, x); LCF = 2 * np.trapezoid(y * x, x) / Awp
    IT = (2 / 3) * np.trapezoid(y ** 3, x); IL = 2 * np.trapezoid(y * x ** 2, x) - Awp * LCF ** 2
    Lw = xb - xa; bwl = 2 * y.max()
    iM = np.argmin(abs(x - (xa + Lw / 2))); Am = A[iM]
    r = dict(T=T, V=V, Delta=V * RHO, LCB=LCB - xa, LCB_Lw=(LCB - xa) / Lw, KB=KB, Awp=Awp, LCF=LCF - xa, LCF_Lw=(LCF - xa) / Lw,
             IT=IT, BMt=IT / V, KMt=KB + IT / V, IL=IL, BMl=IL / V, KMl=KB + IL / V, Lwl=Lw, bwl=bwl, Am=Am, Am_max=A.max(),
             x_Am_max=x[A.argmax()] - xa, CB=V / (Lw * bwl * T), CP=V / (Am * Lw), CM=Am / (bwl * T), CWP=Awp / (Lw * bwl),
             TPC=Awp * RHO / 100, MTC=V * RHO * (IL / V) / (100 * Lw), x_ppp=xa, x_ppr=xb, A_espejo=A[0], x=x - xa, Yw=y)
    if mojada:
        S = sum(area_bajo(T, tri[k][:, :, :], Tz) for k in tri if k.startswith(EXT)) * 2
        r['S'] = S
    return r

def calado_para_delta(D):
    lo, hi = 0.6, 1.5
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        # T discretizado a 5 mm -> interpolo linealmente entre mallas
        t0 = np.floor(mid / 0.005) * 0.005; t1 = t0 + 0.005
        v = hidro(t0, False)['Delta'] + (mid - t0) / 0.005 * (hidro(t1, False)['Delta'] - hidro(t0, False)['Delta'])
        if v < D: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)

def T5(T): return round(T / 0.005) * 0.005
T_ana = calado_para_delta(DELTA_OBJ); T_h = T5(T_ana)
print(f'T de Ana para Delta {DELTA_OBJ} t (rho 1,025): {T_ana:.4f} m (se evalua en {T_h:.3f} m, malla de 5 mm)')
hA = hidro(T_h)

# ---------------------------------------------------------------- nuestro casco (solo lectura de casco.py)
c = C.Casco(); Tn = c.calado_para_delta(DELTA_OBJ, RHO)
hN = c.hidrostaticas(Tn, RHO, n=1601)
# cuantos A_espejo / A_max
# ---------------------------------------------------------------- derivadas de forma
def perfil_ana(xrel, T):
    xa = xppp(T); xx = xrel + xa
    return xx
def interp_ana(x, arr): return np.interp(x + hA['x_ppp'], XS, arr)
Lw = hA['Lwl']; xa = hA['x_ppp']
beta_ana = lambda x: np.degrees(np.arctan2(interp_ana(x, ZC) - interp_ana(x, ZK), interp_ana(x, YC)))
beta_nos = lambda x: float(np.degrees(np.arctan2(c.zc(x) - c.zk(x), c.hc(x))))
fr = [0.0, 0.1, 0.25, 0.4, 0.5, 0.6, 0.75, 0.9, 0.95]
sta = [(f, beta_ana(f * Lw), beta_nos(f * c.p.Lw)) for f in fr]
# semiangulo de entrada (misma definicion que c03_mercier_savitsky.py: secante 0,6 Lw -> Ppr; y tangente local 0,85-0,97 Lw)
def entrada_ana(T):
    h = hidro(T, False); x = h['x']; y = h['Yw']
    m1 = x >= 0.6 * Lw; xs_, ys_ = x[m1], y[m1]
    sec = np.degrees(np.arctan((ys_[0] - ys_[-1]) / (xs_[-1] - xs_[0])))
    m2 = (x > 0.85 * Lw) & (x < 0.97 * Lw)
    tg = np.degrees(np.arctan(-np.gradient(y, x)[m2].mean()))
    m3 = (x > 0.97 * Lw)
    return sec, tg, h
iE_a = entrada_ana(T_h)
xs_n = np.linspace(0.6 * c.p.Lw, c.p.Lw - 0.01, 200); yn = np.nan_to_num(c.semimanga(xs_n, Tn))
iE_n_sec = np.degrees(np.arctan((yn[0] - yn[-1]) / (xs_n[-1] - xs_n[0])))
iE_n_tg = np.degrees(np.arctan(np.gradient(yn, xs_n)[(xs_n > 0.85 * c.p.Lw) & (xs_n < 0.97 * c.p.Lw)].mean() * -1))
# pantoque seco en proa (z_pantoque > T) y longitud mojada de pantoque
def x_chine_seco_ana(T):
    k = np.where((ZC > T) & (XS > 8))[0]; return XS[k[0]] - xa if len(k) else np.nan
xcs_a = x_chine_seco_ana(T_h)
xr = np.linspace(8, c.p.Lw + 1.5, 2000); xcs_n = xr[np.argmax(c.zc(xr) > Tn)]
# manga maxima, y de pantoque, trancanil
kB = np.nanargmax(Y[:, -6]); Bmax_a = 2 * Y[kB, -6]; xB_a = XS[kB] - xa
Bchine_a = 2 * np.nanmax(YC); xBc_a = XS[np.nanargmax(YC)] - xa
# flare (abanico) desde vertical: de flotacion a z=2,8 en x=0,5Lw y 0,9Lw
def flare_ana(xrel):
    i = int(round((xrel + xa - XS[0]) / DX)); y = Y[i]; jT = int(round(T_h / 0.005))
    return np.degrees(np.arctan((y[-6] - y[jT]) / (2.77 - T_h)))
def flare_nos(x):
    zd = float(c.zd(x)) - 0.03; T = Tn; y = c.semimanga(x, T)[0]; yd = float(c.semimanga(x, zd)[0]); return np.degrees(np.arctan((yd - y) / (zd - T)))
# keel / stem: fondo recto -> profundidad de la quilla bajo la flotacion en 0,9 y 0,95 Lw (proa profunda)
def drop_ana(f): return T_h - interp_ana(f * Lw, ZK)
def drop_nos(f): return Tn - float(c.zk(f * c.p.Lw))
# area de seccion de proa (bajo flotacion): 0,9 Lw / 0,95 Lw, relativa a Am
def Asec_ana(f):
    i = int(round((f * Lw + xa - XS[0]) / DX)); return 2 * np.trapezoid(Y[i, :int(round(T_h / 0.005)) + 1], ZS[:int(round(T_h / 0.005)) + 1])
def Asec_nos(f): return c.area_sumergida(f * c.p.Lw, Tn)['area']

# ---------------------------------------------------------------- verificaciones Ordenanza 4-17
Vn = hA['V']; Lw_ = hA['Lwl']; bwl = hA['bwl']; v = 21.0
ver = {
    'Lw/V^(1/3) > 4,2': (Lw_ / Vn ** (1 / 3), Lw_ / Vn ** (1 / 3) > 4.2),
    '3 < Lw/b(flotacion) < 5': (Lw_ / bwl, 3 < Lw_ / bwl < 5),
    '3 < Lw/b(pantoque) < 5': (Lw_ / Bchine_a, 3 < Lw_ / Bchine_a < 5),
    'v/sqrt(Lw) > 4 (v=21 kn)': (v / np.sqrt(Lw_), v / np.sqrt(Lw_) > 4),
}
# francobordo de proa: cubierta en Ppr. El IGES NO tiene cubierta: el trancanil esta a z=2,80 constante (sin arrufo) en toda la eslora, tope de roda z=2,80.
z_deck = 2.80
Tmc = calado_para_delta(32.96)   # media carga de A4 (Delta 32,96 t) como en salida_c03
fb_req = 75 * Lw_ + 230
fb_proa = (z_deck - T5(Tmc)) * 1000
ver['francobordo proa (media carga) >= 75 Lw + 230 mm'] = (fb_proa, fb_proa >= fb_req)

# ---------------------------------------------------------------- CSV de offsets
estaciones = np.linspace(0, 1, 21) * Lw          # 20 intervalos de Lw/20 desde Ppp
zl = np.arange(0.0, 2.8001, 0.25)
with open(os.path.join(OUT, 'offsets_semimangas_ana.csv'), 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow([f'# Offsets casco de Ana (IGES Maxsurf, unidades m). x desde Ppp (espejo en flotacion T={T_h:.3f}, x_IGES={xa:.3f}) +proa; y semimanga (+estribor, invertido respecto del IGES); z desde linea base (quilla en proa=0).'])
    w.writerow(['est', 'x_m', 'z_quilla', 'y_pantoque', 'z_pantoque', 'y_faja_pantoque', 'z_faja_pantoque', 'y_trancanil_z2.775'] + [f'y@z={q:.2f}' for q in zl])
    for k, xr_ in enumerate(estaciones):
        i = int(round((xr_ + xa - XS[0]) / DX)); i = min(max(i, 0), len(XS) - 1)
        row = [k, f'{XS[i] - xa:.3f}', f'{ZK[i]:.4f}', f'{YC[i]:.4f}', f'{ZC[i]:.4f}', f'{YCH[i]:.4f}', f'{ZCH[i]:.4f}', f'{Y[i, -6]:.4f}']
        for q in zl:
            j = int(round(q / 0.005)); yv = Y[i, j]
            row.append(f'{yv:.4f}' if (q >= ZK[i] - 1e-9 and yv > 0) else '')
        w.writerow(row)
# puntos 3D de la nube de secciones (cada 0,5 m) para reconstruir
with open(os.path.join(OUT, 'offsets_puntos_ana.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['x_m(desde Ppp)', 'z_m', 'y_m(semimanga, + estribor)'])
    for i in range(0, len(XS), 20):
        for j in range(0, len(ZS), 10):
            if Y[i, j] > 0: w.writerow([f'{XS[i] - xa:.3f}', f'{ZS[j]:.3f}', f'{Y[i, j]:.4f}'])

# ---------------------------------------------------------------- hidrostaticas de Ana a varios calados + tabla comparativa
curva = []
for T in np.arange(0.70, 1.301, 0.05):
    h = hidro(T5(T), False); curva.append(h)
with open(os.path.join(OUT, 'hidrostaticas_ana_mar1025.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); keys = ['T', 'V', 'Delta', 'LCB', 'LCB_Lw', 'KB', 'Awp', 'LCF', 'LCF_Lw', 'BMt', 'KMt', 'CB', 'CP', 'CM', 'CWP', 'Lwl', 'bwl', 'TPC', 'MTC']
    w.writerow(keys)
    for h in curva: w.writerow([f'{h[k]:.4f}' for k in keys])
# a la misma T de nuestro casco y al calado propio
hA_098 = hidro(T5(0.98), True)

L = []
P = lambda s='': (print(s), L.append(s))
P('== C0.8 Casco de Ana: IGES -> hidrostaticas ==')
P(f"IGES: Maxsurf 'Version 6.0', 16 caras recortadas (144) de 128 NURBS; unidades m; x +proa (-0,03..21,00), y babor +, z desde linea base 0; LOA {21.0343 - 0.034:.2f} m (-0,03 a 21,00)")
P(f'Ppp: espejo x={xa:.3f} (en la flotacion z={T_h:.3f}); rake del espejo {np.degrees(np.arctan(cx[0])):.2f} deg; Ppr x={hA["x_ppr"]:.3f} -> Lw={Lw_:.3f} m')
P(f'Calado de Ana para Delta={DELTA_OBJ} t: T={T_ana:.4f} m (nuestro casco T={Tn:.4f} m, mismo Delta)')
rows = [('V [m3]', 'V', hA['V'], hN['V']), ('Delta [t]', 'Delta', hA['Delta'], hN['Delta']), ('LCB desde Ppp [m]', 'LCB', hA['LCB'], hN['LCB']),
        ('LCB/Lw', 'LCB_Lw', hA['LCB_Lw'], hN['LCB_Lw']), ('KB [m]', 'KB', hA['KB'], hN['KB']), ('Awp [m2]', 'Awp', hA['Awp'], hN['Awp']),
        ('LCF desde Ppp [m]', 'LCF', hA['LCF'], hN['LCF']), ('LCF/Lw', 'LCF_Lw', hA['LCF_Lw'], hN['LCF_Lw']), ('BMt [m]', 'BMt', hA['BMt'], hN['BMt']),
        ('KMt [m]', 'KMt', hA['KMt'], hN['KMt']), ('BMl [m]', 'BMl', hA['BMl'], hN['BMl']), ('Lwl [m]', 'Lwl', hA['Lwl'], hN['Lwl']), ('BWL [m]', 'bwl', hA['bwl'], hN['bwl']),
        ('Am (x=Lw/2) [m2]', 'Am', hA['Am'], hN['Am']), ('Am max [m2]', 'Am_max', hA['Am_max'], hN['Am_max']),
        ('CB', 'CB', hA['CB'], hN['CB']), ('CP', 'CP', hA['CP'], hN['CP']), ('CM', 'CM', hA['CM'], hN['CM']), ('CWP', 'CWP', hA['CWP'], hN['CWP']),
        ('S mojada sin espejo [m2]', 'S', hA['S'], hN['S']), ('TPC [t/cm]', 'TPC', hA['TPC'], hN['TPC']), ('MTC [t m/cm]', 'MTC', hA['MTC'], hN['MTC'])]
P(f'{"magnitud":28s}{"Ana":>12s}{"nuestro":>12s}')
for n_, k, a, b in rows: P(f'{n_:28s}{a:12.4f}{b:12.4f}')
P(f'Seccion del espejo sumergida (x=Ppp) Ana: {hA["A_espejo"]:.3f} m2 -> A_T/A_X(max) = {hA["A_espejo"] / hA["Am_max"]:.3f}; nuestro: {c.area_sumergida(0.05, Tn)["area"]:.3f} m2 -> {c.area_sumergida(0.05, Tn)["area"] / max(c.area_sumergida(x, Tn)["area"] for x in np.linspace(0.05, c.p.Lw, 79)):.3f}')
P(f'Seccion maxima de Ana en x={hA["x_Am_max"]:.2f} m ({hA["x_Am_max"] / Lw_:.3f} Lw)')
P(f'Manga maxima (trancanil z=2,80) Ana: B={Bmax_a:.3f} m en x={xB_a:.2f}; manga de pantoque (fondo) 2*{np.nanmax(YC):.3f} = {Bchine_a:.3f} m en x={xBc_a:.2f}; nuestro B=6,000 / pantoque 5,450')
P(f'Puntal: Ana trancanil z=2,80 constante (sin arrufo ni cubierta modelada) vs nuestro D=2,45 en media nave (arrufo hasta 3,40 en roda)')
P(f'Semiangulo de entrada en flotacion (secante 0,6 Lw->Ppr / tangente 0,85-0,97 Lw): Ana {iE_a[0]:.1f}/{iE_a[1]:.1f} deg; nuestro {iE_n_sec:.1f}/{iE_n_tg:.1f} deg (A3 c03)')
P(f'Pantoque seco en proa desde x={xcs_a:.2f} m ({xcs_a / Lw_:.3f} Lw) Ana vs {xcs_n:.2f} m ({xcs_n / c.p.Lw:.3f} Lw) nuestro')
P('Deadrise (grados) por seccion, x/Lw: ' + '  '.join(f'{f:.2f}' for f in fr))
P('   Ana    : ' + '  '.join(f'{a:5.1f}' for _, a, _b in sta)); P('   nuestro: ' + '  '.join(f'{b:5.1f}' for _, _a, b in sta))
P('Flare (desde la vertical, flotacion->trancanil) x/Lw 0,5 / 0,75 / 0,9: Ana ' + ' / '.join(f'{flare_ana(f * Lw):.1f}' for f in (0.5, 0.75, 0.9)) + ' deg; nuestro ' + ' / '.join(f'{flare_nos(f * c.p.Lw):.1f}' for f in (0.5, 0.75, 0.9)) + ' deg')
P('Quilla bajo la flotacion (proa profunda) x/Lw 0,75 / 0,9 / 0,95: Ana ' + ' / '.join(f'{drop_ana(f):.2f}' for f in (0.75, 0.9, 0.95)) + ' m (z quilla: ' + ' / '.join(f'{interp_ana(f * Lw, ZK):.2f}' for f in (0.75, 0.9, 0.95)) + '); nuestro ' + ' / '.join(f'{drop_nos(f):.2f}' for f in (0.75, 0.9, 0.95)) + ' m')
P('Area de seccion sumergida x/Lw 0,75 / 0,9 / 0,95 [m2] Ana: ' + ' / '.join(f'{Asec_ana(f):.2f}' for f in (0.75, 0.9, 0.95)) + '; nuestro: ' + ' / '.join(f'{Asec_nos(f):.2f}' for f in (0.75, 0.9, 0.95)))
P(f'Rocker en el espejo (z quilla en x=Ppp): Ana {interp_ana(0.0, ZK):.3f} m; nuestro {float(c.zk(0.0)):.3f} m')
P('== Verificaciones Ordenanza 4-17 (casco de Ana al Delta de diseno) ==')
for k_, (val, ok) in ver.items(): P(f'  {k_:55s}{val:10.3f}  {"CUMPLE" if ok else "NO CUMPLE"}')
P(f'  (fb requerido {fb_req:.0f} mm; cubierta/trancanil en Ppr z=2,80 y T media carga {T5(Tmc):.3f} -> fb {fb_proa:.0f} mm; sin cubierta modelada ni arrufo: fb proa = fb en todo el largo)')
P('== Ana a T=0,98 m (misma T que nuestro casco): ' + f"V {hA_098['V']:.2f} Delta {hA_098['Delta']:.2f} t LCB {hA_098['LCB']:.2f} KMt {hA_098['KMt']:.2f} S {hA_098['S']:.1f}")
open(os.path.join(OUT, 'resumen_c08.txt'), 'w').write('\n'.join(L) + '\n')
json.dump(dict(T_ana=T_ana, ana={k: (float(v) if np.isscalar(v) else None) for k, v in hA.items()},
               nuestro={k: float(v) for k, v in hN.items() if np.isscalar(v)}, iE_ana=iE_a[:2], iE_nos=[iE_n_sec, iE_n_tg],
               deadrise_ana=[a for _, a, _b in sta], deadrise_nos=[b for _, _a, b in sta]), open(os.path.join(OUT, 'resumen_c08.json'), 'w'), indent=1)
np.savez(os.path.join(OUT, 'envolvente_ana.npz'), XS=XS, ZS=ZS, Y=Y, ZK=ZK, YC=YC, ZC=ZC, xa=xa, T=T_h)
