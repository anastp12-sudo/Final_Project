"""C0.3 (A3-192, v14: + hidrostaticas con tunel, tunel_secciones_v14.csv, capa TUNEL del DXF; offsets sin cambio) - Genera offsets, hidrostaticas, verificaciones, figuras y DXF del casco (Agente 3).
Ejecutar: python3 c03_ajuste.py && python3 c03_genera.py     (salidas en salida_c03/)"""
import os, csv, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import ezdxf
from scipy.optimize import brentq
import casco as C
import c0_v14 as V14      # A3-192 (v14): tunel parcial como vacio local (CascoTunel); casco.py y casco_params.json SIN cambios

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "salida_c03"); os.makedirs(OUT, exist_ok=True)
c = C.Casco(); p = c.p
PASO = 0.5                       # separacion de cuadernas [m], #0 en Ppp
DELTA, LCG_A4, KG_A4 = 34.884, 8.06, 1.65      # A4 "Valores acordados C0.2" (salida a plena carga)
DELTA_LLEG, LCG_LLEG = 31.41, 8.21
CONSUMIBLES = 3.471 + 0.187 + 0.050 + 0.148     # t (combustible, aceite, viveres, agua) A4-08
X_MECHA = 0.40                   # eje de mechas de timon, m a proa de Ppp (provisorio, C2)
log = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); log.append(s)

# ------------------------------------------------------------ 1. referencias y eslora de reglas
P("== C0.3.1 Referencias ==")
z85 = 0.85 * p.D
xs85 = c.x_stem(z85); xa85 = float(c.x_transom(z85))
L85 = xs85 - xa85
L96 = 0.96 * L85
Lppm = p.Lw - X_MECHA
P(f"Ppp x=0 (espejo en flotacion de diseno T={p.T} m); Ppr x={p.Lw} m (roda-flotacion); Lpp=Lw={p.Lw:.2f} m")
P(f"LOA={p.LOA:.2f} m: x desde {c.x_aft:.3f} (trancanil de popa) a {c.x_top:.3f} (tope de roda)")
P(f"Eslora de reglas: flotacion al 85% D = {z85:.3f} m -> L85={L85:.3f} m; 0,96*L85={L96:.3f} m; Ppr-mecha={Lppm:.3f} m -> L_reglas={max(L96,Lppm):.3f} m")

# ------------------------------------------------------------ 2. offsets
est = [(i, i * PASO) for i in range(int(np.floor(c.x_top / PASO + 1e-9)) + 1)]
zlev = np.arange(0, 3.51, 0.25)
with open(os.path.join(OUT, "offsets_semimangas.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["# Offsets casco C0.3: x desde Ppp (+proa), y semimanga a estribor, z desde linea base. Unidades m. Cuaderna #0 = Ppp (espejo inclinado %.1f deg)" % p.rake_deg])
    w.writerow(["cuaderna", "x_m", "z_quilla", "y_pantoque", "z_pantoque", "y_trancanil", "z_trancanil", "z_centro_cubierta"] + [f"y@z={z:.2f}" for z in zlev])
    for n, x in est:
        S = c.seccion(x)
        ys = c.semimanga(np.full(len(zlev), x), zlev)
        # sobre la flotacion de popa el espejo corta: aguas abajo del plano del espejo no hay casco
        ys = np.where(x >= c.x_transom(zlev), ys, np.nan)
        w.writerow([n, f"{x:.3f}", f"{S[0,1]:.4f}", f"{S[1,0]:.4f}", f"{S[1,1]:.4f}", f"{S[2,0]:.4f}", f"{S[2,1]:.4f}", f"{S[3,1]:.4f}"] +
                   ["" if np.isnan(v) else f"{v:.4f}" for v in ys])
    x_t = c.x_top
with open(os.path.join(OUT, "offsets_puntos.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["cuaderna", "punto", "x_m", "y_m", "z_m"])
    for n, x in est + [("roda", c.x_top)]:
        S = c.seccion(x)
        for nm, (y, z) in zip(["quilla", "pantoque", "trancanil", "centro_cubierta"], S):
            xx = float(c.x_transom(z)) if n == 0 else x      # cuaderna 0 = espejo inclinado
            if n == "roda": xx = x
            w.writerow([n, nm, f"{xx:.4f}", f"{y:.4f}", f"{z:.4f}"])

# ------------------------------------------------------------ 3. hidrostaticas
Ts = np.round(np.arange(0.30, 1.4001, 0.05), 3)
cols = ["T", "V", "Delta", "LCB", "LCB_Lw", "KB", "Awp", "LCF", "LCF_Lw", "BMt", "KMt", "BMl", "KMl", "TPC", "MTC", "CB", "CP", "CM", "CWP", "S", "Lwl", "bwl"]
H = {rho: [c.hidrostaticas(float(t), rho) for t in Ts] for rho in (C.RHO_SW, C.RHO_FW)}
for rho, nm in ((C.RHO_SW, "mar_1025"), (C.RHO_FW, "dulce_1000")):
    with open(os.path.join(OUT, f"hidrostaticas_{nm}_sin_tunel.csv"), "w", newline="") as f:       # A3-192: v13, casco sin tunel (referencia)
        w = csv.writer(f); w.writerow(cols)
        for h in H[rho]: w.writerow([f"{h[k]:.4f}" for k in cols])
# ---- A3-192 (v14): hidrostaticas CON el vacio del tunel (2 tuneles, d/D 4 %, alfa 12 gr, p 15 %): V, Delta, LCB, KB, KMt, TPC con el vacio restado; MTC, LCF, Awp del casco sin tunel
#      (para T >= cielo 0,770 m el vacio esta 100 % bajo la flotacion y no toca el plano de flotacion; para T < 0,77 m Awp/KMt/MTC son aproximados [EST])
colt = ["T", "V", "Delta", "LCB", "LCB_Lw", "KB", "Awp", "LCF", "LCF_Lw", "BMt", "KMt", "BMl", "KMl", "TPC", "MTC", "V_vacio", "dV_pct"]
def hid_t(T, rho):
    h = c.hidrostaticas(float(T), rho); vv = V14.CT.volumen_vacio(float(T)); v2 = V14.CT.volumen_vacio(float(T) + 0.005)["V"]; v1 = V14.CT.volumen_vacio(float(T) - 0.005)["V"]
    V = h["V"] - vv["V"]; LCB = (h["V"] * h["LCB"] - vv["V"] * vv["x"]) / V; KB = (h["V"] * h["KB"] - vv["V"] * vv["z"]) / V
    BMt = h["IT"] / V; BMl = h["IL"] / V if "IL" in h else h["BMl"] * h["V"] / V
    h1, h2 = c.hidrostaticas(float(T) - 0.005, rho), c.hidrostaticas(float(T) + 0.005, rho)
    TPC = rho * ((h2["V"] - v2) - (h1["V"] - v1)) / 0.01 / 100
    return dict(T=T, V=V, Delta=V * rho, LCB=LCB, LCB_Lw=LCB / p.Lw, KB=KB, Awp=h["Awp"], LCF=h["LCF"], LCF_Lw=h["LCF_Lw"], BMt=BMt, KMt=KB + BMt, BMl=BMl, KMl=KB + BMl, TPC=TPC, MTC=h["MTC"], V_vacio=vv["V"], dV_pct=100 * vv["V"] / h["V"])
HT = {rho: [hid_t(t, rho) for t in Ts] for rho in (C.RHO_SW, C.RHO_FW)}
for rho, nm in ((C.RHO_SW, "mar_1025"), (C.RHO_FW, "dulce_1000")):
    with open(os.path.join(OUT, f"hidrostaticas_{nm}.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(colt)
        for h in HT[rho]: w.writerow([f"{h[k]:.4f}" for k in colt])
with open(os.path.join(OUT, "tunel_secciones_v14.csv"), "w", newline="") as f:      # arco del techo del tunel (estribor; babor y -> -y) para el plano de lineas / C2_03
    w = csv.writer(f); w.writerow(["# A3-192 v14: tunel d/D 4 %% alfa %.0f p 15 %%: D_t %.3f, hub z %.4f, y %.2f, cielo z %.4f; seccion = circulo recortado por el fondo en V (poligono y,z)" % (V14.ALFA, V14.DT, V14.HUB, V14.Y_EJE, V14.TUN.crown)])
    w.writerow(["x_m", "A_vacio_m2_1_tunel", "punto", "y_m", "z_m"])
    for x in list(np.arange(0.05, 3.0, 0.25)) + [V14.CT.x_fin() - 0.01]:
        Q = V14.CT.vacio_poly(float(x), +1)
        if len(Q) < 3: continue
        A_, _, _ = C._area_centroid(Q)
        for i, q in enumerate(Q): w.writerow([f"{x:.3f}", f"{A_:.4f}", i, f"{q[0]:.4f}", f"{q[1]:.4f}"])
hd_ = c.hidrostaticas(p.T)
P("\n== C0.3.3 Hidrostaticas a la flotacion de diseno (T casco %.2f m, rho 1,025, asiento 0) ==" % p.T)
for k in ("V", "Delta", "LCB", "LCB_Lw", "KB", "Awp", "LCF", "LCF_Lw", "BMt", "KMt", "BMl", "KMl", "TPC", "MTC", "Lwl", "bwl", "Am", "CB", "CP", "CM", "CWP", "S"):
    P(f"  {k:7s} {hd_[k]:10.4f}")
P(f"  Delta objetivo A4 = {DELTA} t -> error {100*(hd_['Delta']/DELTA-1):+.2f} %;  LCB-LCG(A4 {LCG_A4/p.Lw:.3f}Lw) = {100*(hd_['LCB_Lw']-LCG_A4/p.Lw):+.2f} % Lw")
_ht = hid_t(p.T, C.RHO_SW)
P("\n== C0.3.3b (A3-192, v14) Hidrostaticas CON TUNEL a T=%.2f m (2 tuneles d/D 4 %%, alfa %.0f gr, vacio %.3f m3 = %.2f %% de V, centroide x %.2f z %.2f) ==" % (p.T, V14.ALFA, _ht["V_vacio"], _ht["dV_pct"], V14.CT.volumen_vacio(p.T)["x"], V14.CT.volumen_vacio(p.T)["z"]))
for k in ("V", "Delta", "LCB", "LCB_Lw", "KB", "BMt", "KMt", "TPC"): P(f"  {k:7s} {_ht[k]:10.4f}   (sin tunel {hd_[k]:10.4f}; dif {_ht[k]-hd_[k]:+.4f})")
_c1 = (34.404, 8.184)
_T1, _th1 = V14.equilibrio(*_c1, x0=(0.974, 0.3))
P(f"  C1 v14 (A4-179: Delta 34,404 t, LCG 8,184 m, con corrimientos): T en Lw/2 = {_T1:.4f} m, asiento {100*p.Lw*np.tan(np.radians(_th1)):+.1f} cm (+ popa), KMt c/asiento {V14.hid(_T1,_th1)['KMt']:.3f} m (A4: 0,9741 / +9,6 / 4,649)")
hf = c.hidrostaticas(p.T, C.RHO_FW)
T_fw = c.calado_para_delta(DELTA, C.RHO_FW)
P(f"  Agua dulce rho 1,000: a T=0,98 Delta = {hf['Delta']:.2f} t; para Delta {DELTA} t T casco = {T_fw:.3f} m (+{(T_fw-p.T)*100:.1f} cm), T total ~ {T_fw+0.60:.2f} m")
T_arr = c.calado_para_delta(DELTA_LLEG); T_half_Delta = DELTA - 0.5 * CONSUMIBLES
T_half = c.calado_para_delta(T_half_Delta)
h_ll = c.hidrostaticas(T_arr)
P(f"  Llegada Delta {DELTA_LLEG} t: T={T_arr:.3f} m; LCB={h_ll['LCB_Lw']:.3f} Lw (LCG A4 {LCG_LLEG/p.Lw:.3f}); media carga Delta {T_half_Delta:.2f} t: T={T_half:.3f} m")
trim_cm = DELTA * (hd_["LCB"] - LCG_A4) / hd_["MTC"]
P(f"  Asiento por LCB != LCG (salida): {trim_cm:+.1f} cm (+ = por popa) con MTC {hd_['MTC']:.2f} t m/cm")
P(f"  KMt = {hd_['KMt']:.2f} m; GMt solido con KG A4 {KG_A4} = {hd_['KMt']-KG_A4:.2f} m (sin superficie libre; informativo, C1 hara el calculo)")

# ------------------------------------------------------------ 4. verificaciones C0.3.4
b_wl = hd_["bwl"]
V = hd_["V"]
fb = c.zd(p.Lw) - T_half
fb_min = 75 * p.Lw + 230
zd_x = np.linspace(0, c.x_top, 2000)
d2 = np.diff(c.zd(zd_x), 2)
P("\n== C0.3.4 Verificaciones ==")
chk = [("Lw/V^(1/3) > 4,2 (4.3.1.1)", p.Lw / V ** (1 / 3), p.Lw / V ** (1 / 3) > 4.2),
       ("3 < Lw/b < 5 con b = manga en flotacion (4.3.1.3)", p.Lw / b_wl, 3 < p.Lw / b_wl < 5),
       ("3 < Lw/b < 5 con b de pantoque 5,45 m", p.Lw / 5.45, 3 < p.Lw / 5.45 < 5),
       ("v/sqrt(Lw) > 4 con v=21 kn (4.3.3.1)", 21 / p.Lw ** 0.5, 21 / p.Lw ** 0.5 > 4),
       ("francobordo proa a media carga >= 75 Lw + 230 [mm] (4.3.1.2)", fb * 1000, fb * 1000 >= fb_min)]
for nm, v, ok in chk: P(f"  {nm}: {v:.3f}  -> {'CUMPLE' if ok else 'NO CUMPLE'}")
P(f"  (fb requerido {fb_min:.0f} mm; cubierta en Ppr z={float(c.zd(p.Lw)):.3f} m, T media carga {T_half:.3f} m => fb={fb*1000:.0f} mm)")
P(f"  Cubierta continua sin borda: trancanil z(x) unico (sin escalones), zd continuo C1, arrufo sin saltos (max |d2z| = {np.abs(d2).max():.2e}); altura de regala/borda = 0 mm (<= 150 mm, 4.4.4)")
fl = [np.degrees(np.arctan((c.hd(x) - c.hc(x)) / max(c.zd(x) - c.zc(x), 1e-6))) for x in (0.0, 9.75, 15.0)]
P(f"  Abanico (flare) desde vertical: espejo {fl[0]:.1f} deg, media nave {fl[1]:.1f} deg, x=15 m {fl[2]:.1f} deg")
P(f"  Controles: hd>=hc: {bool(np.all(c.hd(zd_x) >= c.hc(zd_x)-1e-9))}; zc<zd: {bool(np.all(c.zc(zd_x) <= c.zd(zd_x) + 1e-9))}; chine seco en proa (zc>T) desde x={zd_x[np.argmax((c.zc(zd_x)>p.T)&(zd_x>10))]:.1f} m")
P(f"  Deadrise: espejo {float(c.beta(0)):.1f}, CG(x={LCG_A4}) {float(c.beta(LCG_A4)):.1f}, media nave {float(c.beta(p.Lw/2)):.1f}, Ppr {float(c.beta(p.Lw)):.1f}; semimanga de pantoque max {float(c.hc(zd_x).max()):.3f} m (b={2*float(c.hc(zd_x).max()):.2f}), b medio de pantoque entre x=0 y 0,6Lw {2*float(np.mean(c.hc(np.linspace(0,0.6*p.Lw,200)))):.2f} m")
# contraste volumetrico: via poligonos (recortados) vs formula analitica
v2 = c.volumen(p.T, 0, 0, n=321)["V"]
P(f"  Control numerico: volumen por poligonos {v2:.3f} m3 vs analitico {V:.3f} m3 (dif {100*(v2/V-1):+.3f} %)")
for esc in (0, 5, 10, 20):
    Te = c.calado_para_volumen(V, esc); r = c.volumen(Te, esc)
    P(f"  Escora {esc:2d} deg a V=cte: calado en crujia {Te:.3f} m, VCB {r['VCB']:.3f}, TCB {r['TCB']:.3f}, LCB {r['LCB']:.3f}")
open(os.path.join(OUT, "resumen_c03.txt"), "w").write("\n".join(log) + "\n")

# ------------------------------------------------------------ 5. figuras
xx = np.linspace(0, c.x_top, 600)
fig, ax = plt.subplots(3, 1, figsize=(12, 15))
a = ax[0]  # plano de cuadernas
for n, x in est:
    S = c.seccion(x)[:3]
    aft = x <= p.Lw / 2
    sg = -1 if aft else 1
    col = "tab:blue" if aft else "tab:red"
    a.plot(sg * S[:, 0], S[:, 1], color=col, lw=0.8)
for t_ in (p.T,): a.axhline(t_, color="g", ls="--", lw=1)
a.axhline(0, color="k", lw=0.8); a.axvline(0, color="k", lw=0.5)
a.set_aspect("equal"); a.set_title("Plano de cuadernas (popa a la izquierda, proa a la derecha; cada 0,5 m; #0..#%d)" % est[-1][0]); a.set_xlabel("y [m]"); a.set_ylabel("z [m]"); a.grid(alpha=.3)
a = ax[1]  # perfil
a.plot(xx, c.zk(xx), "k", lw=2, label="quilla / roda"); a.plot(xx, c.zd(xx), "b", lw=2, label="trancanil (arrufo)")
a.plot(xx, c.zc(xx), "r", lw=1.5, label="pantoque (altura)"); a.plot(xx, c.zd(xx) + c.comb(xx), "b:", lw=1, label="cubierta en crujia")
zt = np.linspace(0, p.D + 0.1, 20); a.plot(c.x_transom(zt) * 0 + [float(c.x_transom(z)) for z in zt], zt, "k", lw=1.5)
a.plot([0, p.Lw], [p.T, p.T], "g--", label="flotacion de diseno T=%.2f" % p.T)
a.axvline(0, color="m", lw=.8); a.axvline(p.Lw, color="m", lw=.8); a.text(0, 3.7, "Ppp", color="m"); a.text(p.Lw, 3.7, "Ppr", color="m")
a.axvline(X_MECHA, color="gray", lw=.6, ls=":")
for n, x in est: a.plot([x, x], [float(c.zk(x)), float(c.zk(x)) - 0.05], "k", lw=.5)
a.set_aspect("equal"); a.set_title("Perfil"); a.legend(loc="upper left", fontsize=8); a.set_xlabel("x desde Ppp [m]"); a.grid(alpha=.3)
a = ax[2]  # planta
for z in (0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5):
    xs_ = np.linspace(float(c.x_transom(z)), c.x_stem(z), 300) if z > 0 else xx
    y = c.semimanga(xs_, np.full_like(xs_, z)); a.plot(xs_, y, lw=.7, color="tab:cyan"); a.plot(xs_, -y, lw=.7, color="tab:cyan")
xs_ = np.linspace(float(c.x_transom(p.T)), c.x_stem(p.T), 300); y = c.semimanga(xs_, np.full_like(xs_, p.T))
a.plot(xs_, y, "g", lw=1.8, label="flotacion de diseno"); a.plot(xs_, -y, "g", lw=1.8)
a.plot(xx, c.hc(xx), "r", lw=1.5, label="pantoque"); a.plot(xx, -c.hc(xx), "r", lw=1.5)
a.plot(xx, c.hd(xx), "b", lw=1.8, label="trancanil"); a.plot(xx, -c.hd(xx), "b", lw=1.8)
a.axvline(0, color="m"); a.axvline(p.Lw, color="m"); a.set_aspect("equal"); a.set_title("Planta (semimangas en cada z, celeste: z=0,25…2,5)"); a.legend(fontsize=8); a.set_xlabel("x [m]"); a.grid(alpha=.3)
plt.tight_layout(); plt.savefig(os.path.join(OUT, "plano_lineas_c03.png"), dpi=130); plt.close()

hs = H[C.RHO_SW]
fig, axs = plt.subplots(3, 4, figsize=(16, 11)); axs = axs.ravel()
spec = [("Delta", "Δ [t]"), ("LCB", "LCB desde Ppp [m]"), ("LCF", "LCF desde Ppp [m]"), ("KB", "KB [m]"), ("Awp", "Awp [m²]"), ("KMt", "KMt [m]"), ("BMt", "BMt [m]"),
        ("KMl", "KMl [m]"), ("TPC", "TPC [t/cm]"), ("MTC", "MTC [t·m/cm]"), ("S", "Sup. mojada [m²]"), (None, "Coeficientes")]
for a, (k, lab) in zip(axs, spec):
    if k: a.plot([h[k] for h in hs], Ts, "b-o", ms=3); a.set_xlabel(lab)
    else:
        for kk in ("CB", "CP", "CM", "CWP"): a.plot([h[kk] for h in hs], Ts, label=kk)
        a.legend(); a.set_xlabel(lab)
    a.axhline(p.T, color="g", ls="--", lw=.8); a.set_ylabel("T [m]"); a.grid(alpha=.3)
plt.suptitle("Curvas hidrostaticas (agua de mar 1,025 t/m³, asiento 0, sin apendices); linea verde: T de diseno 0,98 m")
plt.tight_layout(); plt.savefig(os.path.join(OUT, "curvas_hidrostaticas_c03.png"), dpi=120); plt.close()

# ------------------------------------------------------------ 6. DXF
doc = ezdxf.new("R2010", setup=True); doc.units = ezdxf.units.M; m = doc.modelspace()
for nm, col in [("SECCIONES", 1), ("CUBIERTA", 5), ("LINEAS_AGUA", 4), ("LONGITUDINALES", 3), ("QUILLA_RODA", 7), ("PANTOQUE", 1), ("TRANCANIL", 5),
                ("ESPEJO", 6), ("PERPENDICULARES", 2), ("FLOTACION_DISENO", 3), ("SPRAY_RAIL", 6)]: doc.layers.add(nm, color=col)
def pl(pts, layer, close=False):
    pts = [tuple(map(float, q)) for q in pts]
    if len(pts) >= 2: m.add_polyline3d(pts, close=close, dxfattribs={"layer": layer})
def X(n, x, z): return float(c.x_transom(z)) if n == 0 else x
for n, x in est + [("roda", c.x_top)]:
    S = c.seccion(x)
    xk, xc_, xd, xm_ = [X(n if n == 0 else 1, x, z) for z in S[:, 1]]
    pts = [(xd, -S[2, 0], S[2, 1]), (xc_, -S[1, 0], S[1, 1]), (xk, 0, S[0, 1]), (xc_, S[1, 0], S[1, 1]), (xd, S[2, 0], S[2, 1])]
    pl(pts, "ESPEJO" if n == 0 else "SECCIONES")
    pl([(xd, -S[2, 0], S[2, 1]), (xm_, 0, S[3, 1]), (xd, S[2, 0], S[2, 1])], "CUBIERTA")
for z in list(np.arange(0.25, 3.01, 0.25)) + [p.T]:
    xs_ = np.linspace(float(c.x_transom(z)), c.x_stem(z) if z <= c.zk(c.x_top) else c.x_top, 200)
    y = c.semimanga(xs_, np.full_like(xs_, z)); ok = ~np.isnan(y); xs_, y = xs_[ok], y[ok]
    if len(xs_) < 3: continue
    lay = "FLOTACION_DISENO" if abs(z - p.T) < 1e-9 else "LINEAS_AGUA"
    pl([(a_, b_, z) for a_, b_ in zip(xs_, y)], lay); pl([(a_, -b_, z) for a_, b_ in zip(xs_, y)], lay)
for yb in (0.5, 1.0, 1.5, 2.0, 2.5):
    pts = []
    for x in np.linspace(0.0, c.x_top, 300):
        S = c.seccion(x)[:3]
        if yb > S[2, 0]: continue
        ys = np.array([0, max(S[1, 0], 1e-6), S[2, 0]]); z = float(np.interp(yb, ys, S[:, 1]))
        if x >= c.x_transom(z): pts.append((x, z))
    pl([(a_, yb, b_) for a_, b_ in pts], "LONGITUDINALES"); pl([(a_, -yb, b_) for a_, b_ in pts], "LONGITUDINALES")
pl([(x, 0, float(c.zk(x))) for x in np.linspace(float(c.x_transom(0)), c.x_top, 300)], "QUILLA_RODA")
pl([(x, 0, float(c.zd(x) + c.comb(x))) for x in np.linspace(0, c.x_top, 300)], "QUILLA_RODA")
pl([(x, s_ * float(c.hc(x)), float(c.zc(x))) for s_ in (1, -1) for x in [None]] if False else [], "PANTOQUE")
for s_ in (1, -1):
    xs_ = np.linspace(0, p.s_e * p.Lw, 300)
    pl([(x, s_ * float(c.hc(x)), float(c.zc(x))) for x in xs_], "PANTOQUE")
    xs_ = np.linspace(0, c.x_top, 300)
    pl([(x, s_ * float(c.hd(x)), float(c.zd(x))) for x in xs_], "TRANCANIL")
# A3-64: spray rail (chine flat/strip) horizontal, apéndice (NO modifica casco ni hidrostáticas: V ~ 0,03 m3 = 0,09 %% de V)
RAIL_X0, RAIL_X1, RAIL_W, RAIL_T = 10.0, 19.0, 0.08, 0.02      # x desde Ppp [m]; ancho horizontal hacia afuera del pantoque; espesor
SPRAY_RAILS = False     # A3-79 (ronda 2): rails DESCARTADOS (acordado con A4); poner True solo para el ensayo de C2
for s_ in ((1, -1) if SPRAY_RAILS else ()):
    xs_ = np.linspace(RAIL_X0, RAIL_X1, 120)
    pl([(x, s_ * float(c.hc(x)), float(c.zc(x))) for x in xs_], "SPRAY_RAIL")
    pl([(x, s_ * (float(c.hc(x)) + RAIL_W), float(c.zc(x))) for x in xs_], "SPRAY_RAIL")
if SPRAY_RAILS: P("Spray rails A3-64 (apendice, capa SPRAY_RAIL del DXF): x %.1f-%.1f m, ancho %.2f m, horizontales al nivel del pantoque; volumen 2 rails = %.3f m3 (%.3f %% de V): Delta/LCB sin cambio" % (RAIL_X0, RAIL_X1, RAIL_W, 2 * (RAIL_X1 - RAIL_X0) * RAIL_W * RAIL_T, 100 * 2 * (RAIL_X1 - RAIL_X0) * RAIL_W * RAIL_T / 34.03))
if "TUNEL" not in doc.layers: doc.layers.add("TUNEL", color=4)
for x in list(np.arange(0.05, 3.0, 0.25)) + [V14.CT.x_fin() - 0.01]:      # A3-192: secciones del vacio del tunel (capa TUNEL; no modifican SECCIONES del casco)
    for lado in (+1, -1):
        Q = V14.CT.vacio_poly(float(x), lado)
        if len(Q) >= 3: pl([(float(x), q[0], q[1]) for q in Q], "TUNEL", close=True)
for xx_ in (0, p.Lw): pl([(xx_, 0, 0), (xx_, 0, 3.8)], "PERPENDICULARES")
pl([(-0.5, 0, 0), (c.x_top + 0.5, 0, 0)], "PERPENDICULARES")
doc.saveas(os.path.join(OUT, "casco_3d.dxf"))
P("\nArchivos en", OUT)
