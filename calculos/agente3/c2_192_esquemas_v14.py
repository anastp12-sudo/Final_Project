"""A3-192 (copia de c2_188 con d/D 4 %, hub 0,2299, condiciones v14 de A4-179): esquemas para A5 de la propulsion CON TUNEL (T6, A3-187; cierre v14: ratificado por A3, A4-174...180; Ana autorizo aplicar a C0/C1): C2_01_helice_tunel_v14 (perfil de popa + vista de popa),
C2_02_linea_ejes_tunel_v14 (planta + perfil longitudinal), C2_03_tunel_secciones_v14 (secciones transversales del tunel, planta y perfil del techo). PNG + DXF (mm, 1:1).
Reproducir: python3 c2_192_esquemas_v14.py (requiere salida_c2/tunel_187.json (solo opcion S1 de referencia)) -> salida_c2/C2_0{1,2,3}_*_v14.{dxf,png}
Capas: CASCO, FLOTACION, HELICE, EJE, ARBOTANTE, TIMON, MOTOR, TUNEL, ESTRUCT, ALT_S1 (opcion sin tunel, rosa), C0_REF (gris), COTAS, TEXTO."""
import os, sys, math, json, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import ezdxf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from c2_180_geom import *
from c2_187_tunel_geom import Tunel, CascoTunel
from casco import _area_centroid
OUT = os.path.join(HERE, "salida_c2")
import c0_v14 as V14
from scipy.spatial import cKDTree
J187 = json.load(open(os.path.join(OUT, "tunel_187.json")))          # solo para la opcion S1 (sin tunel, D 0,92) de referencia (rosa)
_dsc = disco(1.00, V14.HUB, V14.EPS, 1.10)
_xe = V14.x_salida_eje(); _CJ = json.load(open(os.path.join(HERE, "..", "agente4", "cierre_v14", "salida", "condiciones_v14.json")))["V14C"]
cond = {k: dict(Tm=_CJ[k]["T"], thm=_CJ[k]["asiento_deg"]) for k in ("C1", "C7")}      # condiciones v14 (A4-179): flotacion en el hub
_zw1 = cond["C1"]["Tm"] + (LW / 2 - XH) * math.tan(math.radians(cond["C1"]["thm"]))
J = dict(T6=dict(hub=V14.HUB, punta_quilla=float(cKDTree(M[np.abs(M[:, 1]) < 1e-9]).query(_dsc)[0].min()), punta_punta=2 * 1.10 - 1.00, Tnav_C1=_zw1 - (V14.HUB - 0.5 * math.cos(math.radians(V14.EPS)))),
         S1=J187["S1"], motor_eleva=dict(dz=V14.LIFT_V14), linea6=dict(x_salida=_xe, L_exp=(_xe - XH) / math.cos(math.radians(V14.EPS))), hid=dict(C1=dict(Tnav1=_zw1 - (V14.HUB - 0.5 * math.cos(math.radians(V14.EPS))))),
         tunel=dict(d_huelgo=V14.huelgo_techo(1.00, V14.HUB, V14.EPS)))
Y = 1.10; D = 1.00; HUB = J["T6"]["hub"]; DZ = J["motor_eleva"]["dz"]; ZF = ZF0 + DZ; EPS = eps_de(HUB, ZF); er = math.radians(EPS); u = np.array([math.cos(er), 0, math.sin(er)])
tun = Tunel(D=1.0, dD=0.04, hub_z=HUB, y=Y, x_full=1.85, alfa=12.0); c3 = CascoTunel(tun); XFIN = c3.x_fin()
zl = lambda x: HUB + (x - XH) * math.tan(er); zdk = lambda x: float(c.zd(x))
XE = J["linea6"]["x_salida"]; XC = XH + 0.58 * math.cos(er); ZC = zl(XC)
S1h = J["S1"]["hub"]; S1e = J["S1"]["eps"]
class Hoja:
    def __init__(s): s.it = []
    def line(s, a, b, ly, d=False): s.it.append(("l", tuple(a), tuple(b), ly, d))
    def poly(s, P_, ly, cl=False, d=False): s.it.append(("p", [tuple(p) for p in P_], ly, cl, d))
    def circ(s, c_, r, ly, d=False): s.it.append(("c", tuple(c_), r, ly, d))
    def txt(s, p, t, h=0.05, ly="TEXTO", an="l"): s.it.append(("t", tuple(p), t, h, ly, an))
    def dv(s, xc, za, zb, tag):
        s.line((xc, za), (xc, zb), "COTAS"); [s.line((xc - 0.03, z), (xc + 0.03, z), "COTAS") for z in (za, zb)]; s.txt((xc - 0.04, (za + zb) / 2), tag, 0.05, "COTAS", "r")
    def dh(s, zc_, xa, xb, tag):
        s.line((xa, zc_), (xb, zc_), "COTAS"); [s.line((x, zc_ - 0.03), (x, zc_ + 0.03), "COTAS") for x in (xa, xb)]; s.txt(((xa + xb) / 2, zc_ + 0.06), tag, 0.05, "COTAS", "c")
COL = dict(CASCO="k", FLOTACION="tab:blue", HELICE="tab:red", EJE="tab:green", ARBOTANTE="tab:purple", TIMON="tab:orange", MOTOR="tab:brown", TUNEL="tab:cyan", ESTRUCT="0.45", ALT_S1="deeppink", C0_REF="0.6", COTAS="0.25", TEXTO="k")
def mpl(h, ax, tit, xl, yl, xlab="x", ylab="z"):
    for it in h.it:
        if it[0] == "l": ax.plot([it[1][0], it[2][0]], [it[1][1], it[2][1]], color=COL[it[3]], lw=0.8, ls="--" if it[4] else "-")
        elif it[0] == "p": P_ = np.array(it[1] + ([it[1][0]] if it[3] else [])); ax.plot(P_[:, 0], P_[:, 1], color=COL[it[2]], lw=1.0 if it[2] != "TUNEL" else 1.6, ls="--" if it[4] else "-")
        elif it[0] == "c": ax.add_patch(plt.Circle(it[1], it[2], fill=False, color=COL[it[3]], lw=1.0, ls="--" if it[4] else "-"))
        else: ax.text(it[1][0], it[1][1], it[2], fontsize=it[3] * 120, color=COL[it[4]], ha={"l": "left", "c": "center", "r": "right"}[it[5]], va="center", bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.8) if it[4] == "COTAS" else None)
    ax.set_aspect("equal"); ax.set_title(tit, fontsize=8); ax.grid(alpha=0.2); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_xlabel(xlab + " (m)"); ax.set_ylabel(ylab + " (m)")
def dxf(h, path):
    d = ezdxf.new("R2010"); d.units = ezdxf.units.MM; ms = d.modelspace()
    for ly in COL:
        if ly not in d.layers: d.layers.add(ly)
    S = 1000.0
    for it in h.it:
        if it[0] == "l": ms.add_line((it[1][0] * S, it[1][1] * S), (it[2][0] * S, it[2][1] * S), dxfattribs=dict(layer=it[3], linetype="DASHED" if it[4] else "CONTINUOUS"))
        elif it[0] == "p": ms.add_lwpolyline([(p[0] * S, p[1] * S) for p in it[1]], close=it[3], dxfattribs=dict(layer=it[2]))
        elif it[0] == "c": ms.add_circle((it[1][0] * S, it[1][1] * S), it[2] * S, dxfattribs=dict(layer=it[3]))
        else:
            t = ms.add_text(it[2], dxfattribs=dict(layer=it[4], height=it[3] * S)); t.set_placement((it[1][0] * S, it[1][1] * S))
    d.saveas(path)
def seccion_poly(h, x, y0=0.0, dy=0.0, esc=1.0, zmax=1.7, ly="CASCO", tun_ly="TUNEL", lado=(+1, -1), ymax=9.0, lateral=True):
    """seccion transversal en x (y horizontal, z vertical): fondo en V hasta zmax, con el arco del tunel recortando el fondo."""
    zk_, m = c3.fondo_linea(x); hc_ = float(hc(x)); zc_ = float(zc(x))
    for sg in lado:
        Q = c3.vacio_poly(x, sg)
        yy = np.linspace(0, min(hc_, ymax), 60); zz = zk_ + m * yy
        P_ = [(sg * yy[i] + dy, zz[i]) for i in range(len(yy))]
        h.poly([(p[0], p[1]) for p in P_], ly, d=False)
        if len(Q) >= 3:
            zk_a, mm = zk_, m
            res = np.abs(zk_a + mm * (sg * Q[:, 0]) * sg - Q[:, 1]); res = np.abs(zk_a + mm * np.abs(Q[:, 0]) - Q[:, 1])
            on = res < 1e-7; arc = Q[~on]
            if len(arc): 
                # ordenar el arco desde un extremo del fondo
                A = Q[~on]; ang = np.arctan2(A[:, 1] - tun.centro_z(x), np.abs(A[:, 0]) - tun.y); idx = np.argsort(np.where(ang < -np.pi / 2 - 0.01, ang + 2 * np.pi, ang)); A = A[idx]
                h.poly([(a[0] + dy, a[1]) for a in A], tun_ly)
    # costado hasta zmax
    for sg in ((+1, -1) if lateral else ()):
        zs = np.linspace(zc_, zmax, 8); ys = [float(c.semimanga(x, z)[0]) for z in zs]
        h.poly([(sg * y_ + dy, z) for y_, z in zip(ys, zs) if not np.isnan(y_)], ly)
def disco_yz(h, xh, y, Dd, hub, eps, ly="HELICE", d=False):
    # proyeccion del disco en el plano y-z (vista de popa): el disco esta inclinado eps -> elipse muy poco achatada (cos eps)
    th = np.linspace(0, 2 * np.pi, 120); e = math.radians(eps)
    h.poly([(y + Dd / 2 * math.cos(t), hub + Dd / 2 * math.sin(t) * math.cos(e)) for t in th], ly, cl=True, d=d)
LG = lambda h, x0, z0, L_, dz=0.085, t=0.045: [h.txt((x0, z0 - i * dz), s_, t) for i, s_ in enumerate(L_)]
# ======================================================================= C2_01: perfil de popa + vista de popa
pf = Hoja(); X = np.arange(-0.11, 5.01, 0.05)
pf.poly([(x, zk(x)) for x in X], "CASCO"); pf.poly([(x, zfondo(x, Y)) for x in X], "CASCO", d=True); pf.poly([(x, zdk(x)) for x in X], "CASCO")
xt = lambda z: (0.98 - z) * math.tan(math.radians(4)); pf.line((xt(0.34), 0.34), (xt(2.55), 2.55), "CASCO")
for k, nm in (("C1", "C1 plena carga"), ("C7", "C7 (peor inmersion)")): pf.line((-0.2, zw_c(k, -0.2) if False else cond[k]["Tm"] + (LW / 2 + 0.2) * math.tan(math.radians(cond[k]["thm"]))), (4.9, cond[k]["Tm"] + (LW / 2 - 4.9) * math.tan(math.radians(cond[k]["thm"]))), "FLOTACION"); pf.txt((4.92, cond[k]["Tm"] + (LW / 2 - 4.9) * math.tan(math.radians(cond[k]["thm"]))), nm, 0.045)
# techo del tunel en el plano del eje (y 1,10): cielo constante + rampa
xr = np.linspace(0.02, XFIN, 60); pf.poly([(x, tun.crown_z(x)) for x in xr], "TUNEL"); pf.line((0.02, tun.crown), (0.02, zfondo(0.02, Y)), "TUNEL", d=True)
pf.txt((0.10, 1.25), "TUNEL: cielo z %.3f (X/D 0,55 -> x 1,85); rampa 12 gr hasta x %.2f" % (tun.crown, XFIN), 0.045)
# helice
dsc = disco(D, HUB, EPS, Y); pf.poly([(p[0], p[2]) for p in dsc], "HELICE", cl=True); xb1, xb2 = XH - D / 2 * math.sin(er), XH + D / 2 * math.sin(er); zt, zb = HUB + D / 2 * math.cos(er), HUB - D / 2 * math.cos(er); pf.line((xb1, zt), (xb2, zb), "HELICE")
def banda(h, s0, s1, dd, ly="EJE"):
    a = np.array([XH, HUB]) + s0 * np.array([u[0], u[2]]); b = np.array([XH, HUB]) + s1 * np.array([u[0], u[2]]); n = np.array([-u[2], u[0]]) * dd / 2; h.poly([a + n, b + n, b - n, a - n], ly, cl=True)
banda(pf, -0.30, (XE - XH) / math.cos(er), 0.105); banda(pf, (XE - XH) / math.cos(er), (6.5 - XH) / math.cos(er), 0.085)
pf.poly([(XC - 0.10, ZC - 0.10), (XC + 0.10, ZC - 0.10), (XC + 0.10, ZC + 0.10), (XC - 0.10, ZC + 0.10)], "ARBOTANTE", cl=True)
pf.poly([(XC - 0.10, ZC + 0.10), (XC + 0.10, ZC + 0.10), (XC + 0.14, tun.crown_z(XC)), (XC - 0.14, tun.crown_z(XC))], "ARBOTANTE", cl=True); pf.txt((XC - 0.6, -0.30), "arbotante x %.2f sobre el techo (zapata 10 mm + 2 palmejas)" % XC, 0.04)
XM, CH = 0.40, 0.30; pf.poly([(XM + 0.25 * CH, tun.crown), (XM - 0.75 * CH, tun.crown), (XM - 0.75 * CH, zb + 0.12), (XM - 0.68 * CH, zb), (XM + 0.25 * CH - 0.02, zb), (XM + 0.25 * CH, zb + 0.07)], "TIMON", cl=True); pf.line((XM, tun.crown), (XM, 1.05), "TIMON"); pf.txt((XM + 0.05, 1.08), "limera (estanca, z >= 1,0)", 0.04)
# opcion S1 sin tunel (rosa)
e1 = math.radians(S1e); d1 = disco(0.92, S1h, S1e, Y); pf.poly([(p[0], p[2]) for p in d1], "ALT_S1", cl=True, d=True); pf.line((XH, S1h), (XF, ZF0), "ALT_S1", d=True)
pf.line((XH, HUB), (XF, ZF), "EJE"); pf.txt((2.6, 1.55), "eje T6: eps %.2f gr (brida elevada %.3f m: z %.3f)" % (EPS, DZ, ZF), 0.045); pf.txt((2.6, 1.47), "rosa: opcion S1 sin tunel (D 0,92, eps %.2f gr)" % S1e, 0.045, "ALT_S1")
pf.poly([(XE - 0.07, zl(XE) - 0.10), (XE + 0.07, zl(XE) - 0.10), (XE + 0.07, zl(XE) + 0.08), (XE - 0.07, zl(XE) + 0.08)], "ARBOTANTE", cl=True); pf.txt((XE, zl(XE) - 0.16), "pasacasco x %.2f" % XE, 0.04, "TEXTO", "c")
pf.line((0, 0), (5.0, 0), "COTAS", d=True); pf.txt((4.0, 0.04), "LB", 0.04)
zw1, zw7 = cond["C1"]["Tm"] + (LW / 2 - XB1 if False else LW / 2 - xb1) * math.tan(math.radians(cond["C1"]["thm"])), cond["C7"]["Tm"] + (LW / 2 - xb1) * math.tan(math.radians(cond["C7"]["thm"]))
pf.dv(xb1 - 0.30, zt, tun.crown, "huelgo %.3f" % J["tunel"]["d_huelgo"]); pf.dv(0.95, zb, 0.0, "punta %.2f bajo LB" % (-zb)); pf.dv(1.60, zt, zw7, "C7 %.3f" % (zw7 - zt))
pf.dh(-0.30, 0.0, 1.3, "hub a 1,30 del espejo"); pf.dh(-0.45, 1.3, XF, "largo hasta la brida %.2f m" % ((XF - XH) / math.cos(er)))
LG(pf, 2.1, -0.10, ["T6 CON TUNEL (FINAL v14, A3-192; cierre de A4-174...180): D 1,00 Z 5; hub (1,30; +-1,10; %.3f)" % HUB, "huelgo punta-techo %.3f m (d/D 4 %%); punta-quilla %.3f m; punta-punta %.2f m" % (J["tunel"]["d_huelgo"], J["T6"]["punta_quilla"], J["T6"]["punta_punta"]), "psi %.2f gr; Tnav C1 %.3f m (T nuevo %.3f); eje expuesto %.2f m" % (psi(EPS), J["T6"]["Tnav_C1"], J["hid"]["C1"]["Tnav1"], J["linea6"]["L_exp"])], 0.075, 0.042)
# vista de popa (a la derecha, desplazada +6,3 en x)
OX = 6.3; vp = Hoja()
for sg in (+1, -1):
    yy = np.linspace(0, float(hc(0.0)), 40); pf.poly([(OX + sg * y_, zk(0.0) + (zc(0.0) - zk(0.0)) * y_ / hc(0.0)) for y_ in yy], "CASCO")
    yy = np.linspace(0, float(hc(XH)), 40); pf.poly([(OX + sg * y_, zk(XH) + (zc(XH) - zk(XH)) * y_ / hc(XH)) for y_ in yy], "CASCO", d=True)
    zs = np.linspace(float(zc(0.0)), 1.7, 8); pf.poly([(OX + sg * float(c.semimanga(0.0, z)[0]), z) for z in zs], "CASCO")
    Q = c3.vacio_poly(XH, sg); zk_, m = c3.fondo_linea(XH); A = Q[np.abs(zk_ + m * np.abs(Q[:, 0]) - Q[:, 1]) > 1e-7]; ang = np.arctan2(A[:, 1] - tun.centro_z(XH), np.abs(A[:, 0]) - tun.y); idx = np.argsort(np.where(ang < -np.pi / 2 - 0.01, ang + 2 * np.pi, ang)); pf.poly([(OX + a[0], a[1]) for a in A[idx]], "TUNEL")
    disco_yz(pf, XH, sg * Y, D, HUB, EPS) if False else pf.poly([(OX + sg * Y + D / 2 * math.cos(t), HUB + D / 2 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 120)], "HELICE", cl=True)
    pf.poly([(OX + sg * Y + 0.46 * math.cos(t), S1h + 0.46 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 120)], "ALT_S1", cl=True, d=True)
for k, nm in (("C1", "C1"), ("C7", "C7")): pf.line((OX - 2.9, cond[k]["Tm"] + (LW / 2 - XH) * math.tan(math.radians(cond[k]["thm"]))), (OX + 2.9, cond[k]["Tm"] + (LW / 2 - XH) * math.tan(math.radians(cond[k]["thm"]))), "FLOTACION")
pf.line((OX, zk(0)), (OX, zk(XH)), "CASCO", d=True); pf.txt((OX, 1.85), "VISTA DE POPA (x 1,30): tunel circular D_t 1,08 con helice D 1,00 (rosa: S1 D 0,92)", 0.05, "TEXTO", "c")
pf.dh(HUB - 0.62, OX - Y, OX + Y, "2,20 entre ejes"); pf.dh(HUB + 0.62, OX + Y - 0.50, OX + Y + 0.50, "")
pf.txt((OX + Y, HUB + 0.80), "D_t 1,08", 0.05, "COTAS", "c")
fig, ax = plt.subplots(figsize=(17, 6)); mpl(pf, ax, "C2_01 v14 - Helice CON TUNEL (T6): perfil de popa (izq., y +1,10) y vista de popa (der.); rosa = opcion S1 sin tunel; A3-192, cierre v14: ratificado por A3, A4-174...180; Ana autorizo aplicar a C0/C1", (-0.6, 9.4), (-0.6, 2.1)); fig.savefig(os.path.join(OUT, "C2_01_helice_tunel_v14.png"), dpi=130, bbox_inches="tight"); plt.close(fig); dxf(pf, os.path.join(OUT, "C2_01_helice_tunel_v14.dxf"))
# ======================================================================= C2_02: planta + perfil de la linea de ejes
pl = Hoja(); X2 = np.arange(-0.11, 9.51, 0.05)
for sg in (+1, -1):
    pl.poly([(x, sg * float(hc(x))) for x in X2], "CASCO"); pl.poly([(x, sg * float(c.hd(x))) for x in X2 if x < 9.5], "CASCO", d=True)
    pl.line((0, sg * Y), (XF, sg * Y), "EJE"); pl.poly([(XH + 0.5 * math.sin(er) * 0 + D / 2 * 0 + 0.0, sg * Y - D / 2), (XH, sg * Y + D / 2)], "HELICE")
    pl.poly([(XH, sg * Y - D / 2), (XH, sg * Y + D / 2)], "HELICE")
    # contorno en planta del tunel: y_int(x), y_ext(x) (aristas techo-fondo = spray rails)
    xs_ = np.arange(0.02, XFIN, 0.02); yi, ye = [], []
    for x in xs_:
        Q = c3.vacio_poly(x); zk_, m = c3.fondo_linea(x); on = np.abs(zk_ + m * Q[:, 0] - Q[:, 1]) < 1e-7; yy = Q[on][:, 0] if on.any() else np.array([Y, Y]); yi.append(yy.min()); ye.append(yy.max())
    pl.poly([(x, sg * y_) for x, y_ in zip(xs_, yi)] + [(x, sg * y_) for x, y_ in zip(xs_[::-1], ye[::-1])], "TUNEL", cl=True)
    pl.poly([(XM + 0.25 * CH, sg * Y - 0.18), (XM - 0.75 * CH, sg * Y - 0.18), (XM - 0.75 * CH, sg * Y + 0.18), (XM + 0.25 * CH, sg * Y + 0.18)], "TIMON", cl=True)
    pl.poly([(6.5, sg * (Y - 0.30)), (9.0, sg * (Y - 0.30)), (9.0, sg * (Y + 0.30)), (6.5, sg * (Y + 0.30))], "MOTOR", cl=True)
pl.line((0, 0), (9.5, 0), "COTAS", d=True)
for xb, nm in ((0.0, "BH0 espejo"), (2.0, "BH1 #4"), (5.5, "BH2 #11"), (10.0, "BH3")):
    if xb < 9.5: pl.line((xb, -2.7), (xb, 2.7), "ESTRUCT", d=True); pl.txt((xb + 0.05, 2.55), nm, 0.05)
for x_, y_, t_ in ((0.9, 0.0, "crujia"),): pl.txt((x_, y_ + 0.08), t_, 0.045)
pl.txt((3.2, 1.0), "TUNEL en planta (aristas = spray rails 60x8)", 0.05, "TUNEL"); pl.txt((0.3, -1.65), "ejes PARALELOS a crujia (y +-1,10, toe 0)", 0.05, "EJE")
pl.dh(1.75, 0.0, XFIN, "tunel %.2f m (X/D 0,55: pleno hasta x 1,85)" % XFIN); pl.dh(-1.85, XH, XF, "eje hub-brida (planta) 5,20 m")
pl.txt((5.8, -2.4), "motores sin mover (y +-1,10, carter 0,30 [C0]); elevar motor+ZF %.3f m" % DZ, 0.05, "MOTOR")
# perfil
ZO = -7.0   # desplazar el perfil por debajo de la planta
pp = Hoja()
pp.poly([(x, zk(x)) for x in X2], "CASCO"); pp.poly([(x, zfondo(x, Y)) for x in X2], "CASCO", d=True); pp.poly([(x, zdk(x)) for x in X2], "CASCO")
pp.poly([(x, tun.crown_z(x)) for x in np.linspace(0.02, XFIN, 60)], "TUNEL"); pp.line((0, 0), (9.5, 0), "COTAS", d=True)
for k in ("C1", "C7"): pp.line((-0.2, cond[k]["Tm"] + (LW / 2 + 0.2) * math.tan(math.radians(cond[k]["thm"]))), (9.5, cond[k]["Tm"] + (LW / 2 - 9.5) * math.tan(math.radians(cond[k]["thm"]))), "FLOTACION")
pp.poly([(p[0], p[2]) for p in dsc], "HELICE", cl=True); pp.line((XH, HUB), (XF, ZF), "EJE"); banda(pp, -0.30, (XE - XH) / math.cos(er), 0.105); banda(pp, (XE - XH) / math.cos(er), (6.5 - XH) / math.cos(er), 0.085)
pp.poly([(XC - 0.10, ZC - 0.10), (XC + 0.10, ZC - 0.10), (XC + 0.10, ZC + 0.10), (XC - 0.10, ZC + 0.10)], "ARBOTANTE", cl=True)
th_m = math.radians(EPS - 10); pp.poly([(6.5, ZF - 0.17), (9.0, ZF - 0.17 + 2.5 * math.tan(th_m)), (9.0, ZF - 0.17 + 2.5 * math.tan(th_m) + 1.45), (6.5, ZF + 1.28)], "MOTOR", cl=True)
for xb in (2.0, 5.5, 10.0):
    if xb < 9.5: pp.line((xb, 0.0), (xb, 2.6), "ESTRUCT", d=True)
pp.line((2.0, 1.0), (0, 1.0), "ESTRUCT"); pp.txt((0.1, 1.05), "piso E1 z 1,0", 0.045); pp.line((2.0, 0.9), (5.5, 0.9), "ESTRUCT"); pp.txt((2.2, 0.95), "piso E2 z 0,9", 0.045)
pp.poly([(p[0], p[2]) for p in d1], "ALT_S1", cl=True, d=True); pp.line((XH, S1h), (XF, ZF0), "ALT_S1", d=True)
pp.dv(5.5, zl(5.5), zfondo(5.5, Y), ""); pp.txt((5.55, zl(5.5) - 0.12), "prensaestopa BH2 z %.3f" % zl(5.5), 0.045); pp.txt((XE, zl(XE) - 0.22), "salida x %.2f z %.3f" % (XE, zl(XE)), 0.045, "TEXTO", "c")
pp.txt((XC, ZC - 0.25), "arbotante x %.2f z %.3f" % (XC, ZC), 0.045, "TEXTO", "c"); pp.txt((6.5, ZF - 0.40), "brida z %.3f (+%.3f m)" % (ZF, DZ), 0.045); pp.txt((3.5, 3.0), "PERFIL: eje T6 eps %.2f gr, motor/ZF %.2f gr; rosa S1" % (EPS, EPS - 10), 0.06)
# fusionar: desplazar perfil
for it in pp.it:
    if it[0] == "l": pl.it.append(("l", (it[1][0], it[1][1] + ZO), (it[2][0], it[2][1] + ZO), it[3], it[4]))
    elif it[0] == "p": pl.it.append(("p", [(p[0], p[1] + ZO) for p in it[1]], it[2], it[3], it[4]))
    elif it[0] == "t": pl.it.append(("t", (it[1][0], it[1][1] + ZO), it[2], it[3], it[4], it[5]))
fig, ax = plt.subplots(figsize=(17, 9.5)); mpl(pl, ax, "C2_02 v14 - Linea de ejes PARALELA con TUNEL (T6): planta (arriba) y perfil longitudinal en y +1,10 (abajo, desplazado %.1f m); A3-192" % ZO, (-0.6, 10.2), (-7.4, 3.3), ylab="y / z+%.1f" % ZO); fig.savefig(os.path.join(OUT, "C2_02_linea_ejes_tunel_v14.png"), dpi=120, bbox_inches="tight"); plt.close(fig); dxf(pl, os.path.join(OUT, "C2_02_linea_ejes_tunel_v14.dxf"))
# ======================================================================= C2_03: secciones del tunel
sc = Hoja(); xsec = (0.05, 0.50, 1.30, 1.85, 2.30, 2.70); DY = 4.4; DZs = 2.1
for i, x in enumerate(xsec):
    ox, oz = (i % 3) * DY, -(i // 3) * DZs
    sec = Hoja(); seccion_poly(sec, x, zmax=1.55, lado=(+1, -1), ymax=1.95, lateral=False)
    for it in sec.it:
        if it[0] == "p": sc.it.append(("p", [(p[0] + ox, p[1] + oz) for p in it[1]], it[2], it[3], it[4]))
    for sg in (+1, -1):
        sc.poly([(ox + sg * Y + D / 2 * math.cos(t), oz + HUB + D / 2 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 100)], "HELICE", cl=True, d=True)
    for k in ("C1", "C7"):
        zz = cond[k]["Tm"] + (LW / 2 - x) * math.tan(math.radians(cond[k]["thm"])); sc.line((ox - 2.0, oz + zz), (ox + 2.0, oz + zz), "FLOTACION")
    Q = c3.vacio_poly(x); A = _area_centroid(Q)[0] if len(Q) >= 3 else 0.0
    sc.txt((ox, oz + 1.62), "x = %.2f m  (cuaderna #%.1f)  cielo z %.3f  A_vacio %.3f m2 c/u" % (x, x / 0.5, tun.crown_z(x), A), 0.05, "TEXTO", "c")
    sc.line((ox - 2.0, oz), (ox + 2.0, oz), "COTAS", d=True); sc.line((ox, oz - 0.05), (ox, oz + 1.5), "COTAS", d=True)
sc.txt((-2.2, -2.75), "SECCIONES DEL TUNEL (vista hacia proa, y + a estribor; disco D 1,00 punteado en rojo; azul C1 y C7). Circulo R_t 0,53 en (y +-1,10; z 0,237) recortado por el fondo en V:", 0.05)
sc.txt((-2.2, -2.90), "arco asimetrico, mas alto del lado de crujia. x <= 1,85: seccion plena; 1,85-%.2f: rampa 12 gr (techo baja hacia proa) hasta salir del casco." % XFIN, 0.05)
fig, ax = plt.subplots(figsize=(16, 6.5)); mpl(sc, ax, "C2_03 v14 - Secciones transversales del tunel (T6); A3-192", (-2.4, 11.2), (-3.0, 1.9), xlab="y (+ offset por seccion)", ylab="z (- offset por fila)"); fig.savefig(os.path.join(OUT, "C2_03_tunel_secciones_v14.png"), dpi=120, bbox_inches="tight"); plt.close(fig); dxf(sc, os.path.join(OUT, "C2_03_tunel_secciones_v14.dxf"))
print("esquemas OK")
