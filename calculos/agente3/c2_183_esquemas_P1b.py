"""A3-183: esquemas de la linea de ejes PARALELA a crujia (opcion P1b de A4-161, ratificada en A3-182) para A5; alternativa T2 (toe 1,65 gr) en trazo mixto (C2_01, C2_02). PNG + DXF (mm, 1:1).
Reproducir: python3 -I c2_183_esquemas_P1b.py -> salida_c2/C2_01_helice_paralela_v4.{dxf,png}, C2_02_linea_ejes_paralela_v4.{dxf,png}
Capas: CASCO, FLOTACION, HELICE, EJE, ARBOTANTE, TIMON, MOTOR, ESTRUCT, C0_REF, COTAS, TEXTO. Unidades: m en el calculo, mm en el DXF."""
import os, sys, math, json, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import ezdxf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from c2_180_geom import *
OUT = os.path.join(HERE, "salida_c2")
Y = 1.10; D = 0.90; ZH = hub_para(D, 0.175, Y, zf=ZF0); EPS = eps_de(ZH, ZF0); er = math.radians(EPS); u = np.array([math.cos(er), 0, math.sin(er)])
zl = lambda x: ZH + (x - XH) * math.tan(er); zdk = lambda x: float(c.zd(x))
dsc = disco(D, ZH, EPS, Y); dist, _ = TREE.query(dsc); j = int(np.argmin(dist)); CL = float(dist.min()); pcl = dsc[j]
q = M[TREE.query(pcl)[1]]
XE = [x for x in np.arange(XH, XF, 0.002) if zl(x) >= zfondo(x, Y)][0]
SC = 0.58; XC = XH + SC * math.cos(er); ZC = zl(XC); LB = 0.42; DP, DI = 0.105, 0.085
XB_TOP = XH - D / 2 * math.sin(er); XB_BOT = XH + D / 2 * math.sin(er); ZTOP = ZH + D / 2 * math.cos(er); ZBOT = ZH - D / 2 * math.cos(er)
XBA, XBF = 0.40 + 0.25 * 0.30, 0.40 - 0.75 * 0.30
e0 = eps_de(0.152, ZF0)
class Hoja:
    def __init__(s): s.it = []
    def line(s, a, b, ly, d=False): s.it.append(("l", tuple(a), tuple(b), ly, d))
    def poly(s, P_, ly, cl=False, d=False): s.it.append(("p", [tuple(p) for p in P_], ly, cl, d))
    def circ(s, c_, r, ly): s.it.append(("c", tuple(c_), r, ly))
    def txt(s, p, t, h=0.05, ly="TEXTO", an="l"): s.it.append(("t", tuple(p), t, h, ly, an))
    def dv(s, xc, za, zb, tag, pts=True):
        s.line((xc, za), (xc, zb), "COTAS"); [s.line((xc - 0.03, z), (xc + 0.03, z), "COTAS") for z in (za, zb)]; s.txt((xc - 0.04, (za + zb) / 2), tag, 0.055, "COTAS", "r")
    def dh(s, zc_, xa, xb, tag):
        s.line((xa, zc_), (xb, zc_), "COTAS"); [s.line((x, zc_ - 0.03), (x, zc_ + 0.03), "COTAS") for x in (xa, xb)]; s.txt(((xa + xb) / 2, zc_ + 0.06), tag, 0.055, "COTAS", "c")
T2 = json.load(open(os.path.join(HERE, "salida_c2", "ejes_P1b_182.json")))["alternativas"]["T2"]
COL = dict(ALT_T2="tab:pink", CASCO="k", FLOTACION="tab:blue", HELICE="tab:red", EJE="tab:green", ARBOTANTE="tab:purple", TIMON="tab:orange", MOTOR="tab:brown", ESTRUCT="0.45", C0_REF="0.6", COTAS="0.25", TEXTO="k")
def mpl(h, ax, tit, xl, yl, ylab="z"):
    for it in h.it:
        if it[0] == "l": ax.plot([it[1][0], it[2][0]], [it[1][1], it[2][1]], color=COL[it[3]], lw=0.8, ls="--" if it[4] else "-")
        elif it[0] == "p": P_ = np.array(it[1] + ([it[1][0]] if it[3] else [])); ax.plot(P_[:, 0], P_[:, 1], color=COL[it[2]], lw=1.0, ls="--" if it[4] else "-")
        elif it[0] == "c": ax.add_patch(plt.Circle(it[1], it[2], fill=False, color=COL[it[3]], lw=1.0))
        else: ax.text(it[1][0], it[1][1], it[2], fontsize=it[3] * 140, color=COL[it[4]], ha={"l": "left", "c": "center", "r": "right"}[it[5]], va="center", bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.8) if it[4] == "COTAS" else None)
    ax.set_aspect("equal"); ax.set_title(tit, fontsize=9); ax.grid(alpha=0.2); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_xlabel("m"); ax.set_ylabel(ylab + " (m)")
def leyenda(h, x0, z0, L_, dz=0.09, t=0.05):
    for i, s_ in enumerate(L_): h.txt((x0, z0 - i * dz), s_, t)
def casco_perfil(h, X, y):
    h.poly([(x, zk(x)) for x in X], "CASCO"); h.poly([(x, zfondo(x, y)) for x in X], "CASCO", d=True); h.poly([(x, zdk(x)) for x in X], "CASCO")
    xt = lambda z: (0.98 - z) * math.tan(math.radians(4)); h.line((xt(0.34), 0.34), (xt(2.55), 2.55), "CASCO")
def banda(h, s0, s1, dd, ly="EJE"):
    a = np.array([XH, ZH]) + s0 * np.array([u[0], u[2]]); b = np.array([XH, ZH]) + s1 * np.array([u[0], u[2]]); n = np.array([-u[2], u[0]]) * dd / 2
    h.poly([a + n, b + n, b - n, a - n], ly, cl=True)
def helice_perfil(h):
    h.poly([(p[0], p[2]) for p in dsc], "HELICE", cl=True); h.line((XB_TOP, ZTOP), (XB_BOT, ZBOT), "HELICE")
    banda(h, -0.30, (XE - XH) / math.cos(er), DP); banda(h, (XE - XH) / math.cos(er), (XF - XH) / math.cos(er), DI)
    h.poly([(XC - 0.10, ZC - 0.10), (XC + 0.10, ZC - 0.10), (XC + 0.10, ZC + 0.10), (XC - 0.10, ZC + 0.10)], "ARBOTANTE", cl=True)
    h.poly([(XC - 0.08, ZC + 0.10), (XC + 0.08, ZC + 0.10), (XC + 0.14, zfondo(XC + 0.14, Y)), (XC - 0.20, zfondo(XC - 0.20, Y))], "ARBOTANTE", cl=True)
    h.poly([(XBA, zfondo(XBA, Y)), (XBF, zfondo(XBF, Y)), (XBF, ZBOT + 0.12), (XBF + 0.07, ZBOT), (XBA - 0.07, ZBOT), (XBA, ZBOT + 0.07)], "TIMON", cl=True)
    h.line((-0.3, zl(-0.3) if False else 0.152 - 1.6 * math.tan(math.radians(e0))), (XF, ZF0), "C0_REF", d=True)   # eje C0 v13 (proyeccion en perfil)
# ======================================================================= C2_01: perfil de popa + vista de popa
pf = Hoja(); X = np.arange(-0.11, 6.01, 0.05); casco_perfil(pf, X, Y)
pf.line((-0.4, 0), (6.0, 0), "COTAS", d=True)
for k, nm in (("C1", "C1 plena"), ("C7", "C7 (peor inmersion)")):
    pf.line((-0.2, zwl(cond[k], -0.2)), (3.4, zwl(cond[k], 3.4)), "FLOTACION"); pf.txt((3.45, zwl(cond[k], 3.4)), nm, 0.045)
helice_perfil(pf)
c1t, c7t, c1b = zwl(cond["C1"], XB_TOP), zwl(cond["C7"], XB_TOP), zwl(cond["C1"], XB_BOT)
pf.dv(0.75, ZTOP, c1t, "2"); pf.dv(0.90, ZTOP, c7t, "3"); pf.dv(0.60, ZBOT, c1b, "1")
pf.line(tuple(pcl[[0, 2]]), tuple(q[[0, 2]]), "COTAS"); pf.txt((q[0] + 0.12, q[2] - 0.12), "4", 0.055, "COTAS")
pf.dh(-0.62, XBA, XB_BOT, "5"); pf.dh(-0.78, 0, XH, "6"); pf.dh(-0.94, 0, XC, "7"); pf.dh(-1.10, 0, XE, "8")
leyenda(pf, 2.55, 2.0, ["PERFIL (x-z) en y = 1,10 (eje de cada linea). Rojo: helice D 0,90 (disco normal al eje); verde: eje d 105 mm / 85 mm; gris punteado: eje C0 v13",
    "eje PARALELO a crujia: eps = %.2f gr (C0 7,85), toe-out 0; psi = eps + tau = %.2f + 3,89 = %.2f gr (C0 13,71)" % (EPS, EPS, EPS + TAU),
    "hub (1,30; +-1,10; %.3f); brida ZF (6,50; +-1,10; 0,869); salida del eje x %.2f, z %.3f; arbotante x %.2f" % (ZH, XE, zl(XE), XC),
    "1 calado navegacional C1 %.3f m ([EST] ref. 1,40)   2 cobertura C1 %.3f m = %.2f D   3 cobertura C7 %.3f m = %.2f D" % (c1b - ZBOT, c1t - ZTOP, (c1t - ZTOP) / D, c7t - ZTOP, (c7t - ZTOP) / D),
    "4 huelgo punta-casco 3D %.3f m = %.2f D (k 0,175 D; banda Gerr 0,15-0,20 D)   5 pala-timon %.2f m = %.2f D" % (CL, CL / D, XB_BOT - XBA, (XB_BOT - XBA) / D),
    "6 hub-espejo 1,30   7 arbotante x %.2f   8 salida de eje x %.2f (tramo expuesto %.2f m)" % (XC, XE, (XE - XH) / math.cos(er)),
    "P1b (A4-161, A3-182): propuesta, decide Ana paralelo vs T2. Dimensiones del eje: [NV clase]; timon: orden de magnitud"], dz=0.1, t=0.047)
po = Hoja(); xs = XH
po.poly([(-hc(xs), zc(xs)), (0, zk(xs)), (hc(xs), zc(xs))], "CASCO"); sec = c.seccion(xs)
po.poly([(hc(xs), zc(xs)), (sec[2][0], sec[2][1]), (sec[2][0] - 0.1, zdk(xs))], "CASCO"); po.poly([(-hc(xs), zc(xs)), (-sec[2][0], sec[2][1]), (-sec[2][0] + 0.1, zdk(xs))], "CASCO")
for sg in (1, -1):
    po.circ((sg * Y, ZH), D / 2, "HELICE"); po.line((sg * Y - 0.06, ZH), (sg * Y + 0.06, ZH), "HELICE"); po.line((sg * Y, ZH - 0.06), (sg * Y, ZH + 0.06), "HELICE")
    po.poly([(sg * Y - 0.0225, zfondo(0.4, Y)), (sg * Y + 0.0225, zfondo(0.4, Y)), (sg * Y + 0.0225, ZBOT), (sg * Y - 0.0225, ZBOT)], "TIMON", cl=True)
    po.circ((sg * 1.75, 0.152), D / 2, "C0_REF"); po.circ((sg * T2['hub_y'], T2['hub_z']), D / 2, "ALT_T2")
for k in ("C1", "C7"): po.line((-3.0, zwl(cond[k], xs)), (3.0, zwl(cond[k], xs)), "FLOTACION"); po.txt((-2.95, zwl(cond[k], xs) + 0.05), k, 0.045)
po.line((-3.0, 0), (3.0, 0), "COTAS", d=True)
po.dv(Y + 0.62, ZTOP, zwl(cond["C1"], xs), "2"); po.dv(Y + 0.80, ZTOP, zwl(cond["C7"], xs), "3"); po.dv(Y + 0.98, ZBOT, zwl(cond["C1"], xs), "1")
po.dh(-0.50, -Y + D / 2, Y - D / 2, "9"); po.dh(-0.70, 0, Y, "10"); po.dh(-0.90, Y + D / 2, hc(xs), "11")
leyenda(po, -2.95, 3.0, ["VISTA DESDE POPA, seccion x = 1,30 (estribor a la derecha). Rojo: helices PARALELAS (|y| 1,10); gris: posicion de C0 v13 (|y| 1,75)",
    "Rosa: alternativa T2 (hub |y| 1,25; z %.3f; toe 1,65 gr). V del fondo %.1f gr; pantoque |y| %.2f, z %.2f. Eje horizontal a la vista de popa: ambas lineas verticales sin toe-out" % (T2["hub_z"], math.degrees(math.atan2(zc(xs) - zk(xs), hc(xs))), hc(xs), zc(xs)),
    "9 punta-punta entre helices %.2f m = %.2f D (Gerr >= 0,5 D; C0 2,60 m)   10 eje a crujia 1,10 m (punta interior-crujia %.2f m)" % (2 * Y - D, (2 * Y - D) / D, Y - D / 2),
    "11 punta exterior-pantoque %.2f m   1, 2, 3 como en el perfil" % (hc(xs) - (Y + D / 2))], dz=0.1, t=0.047)
# ======================================================================= C2_02: planta + perfil largo (sala de maquinas)
pl = Hoja(); X2 = np.arange(0, 10.01, 0.1)
pl.poly([(x, hc(x)) for x in X2] + [(10.0, 0.0)], "CASCO"); pl.poly([(x, -hc(x)) for x in X2] + [(10.0, 0.0)], "CASCO"); pl.line((0, 0), (10.5, 0), "COTAS", d=True)
for xb, nm in ((2.0, "BH1"), (5.5, "BH2"), (10.0, "BH3")): pl.line((xb, -2.8), (xb, 2.8), "ESTRUCT"); pl.txt((xb + 0.03, 2.9), nm, 0.07)
for sg in (1, -1):
    pl.line((XH, sg * Y), (XF, sg * Y), "EJE"); pl.line((XF, sg * Y), (XF + 0.6, sg * Y), "MOTOR")
    pl.line((XH, sg * 1.75), (XF, sg * Y), "C0_REF", d=True); pl.line((XH, sg * T2['hub_y']), (XF, sg * Y), "ALT_T2", d=True)
    pl.line((XH, sg * (Y - D / 2)), (XH, sg * (Y + D / 2)), "HELICE"); pl.line((XH - 0.03, sg * (Y - D / 2)), (XH - 0.03, sg * (Y + D / 2)), "HELICE"); pl.line((XH, sg * 1.30), (XH, sg * 2.20), "C0_REF", d=True)
    pl.poly([(XBF, sg * Y - 0.02), (XBA, sg * Y - 0.02), (XBA, sg * Y + 0.02), (XBF, sg * Y + 0.02)], "TIMON", cl=True)
    pl.poly([(XC - 0.2, sg * Y - 0.075), (XC + 0.2, sg * Y - 0.075), (XC + 0.2, sg * Y + 0.075), (XC - 0.2, sg * Y + 0.075)], "ARBOTANTE", cl=True)
    pl.poly([(XF + 0.589, sg * (Y - 0.30)), (9.4, sg * (Y - 0.30)), (9.4, sg * (Y + 0.30)), (XF + 0.589, sg * (Y + 0.30))], "MOTOR", cl=True)
    pl.poly([(XF, sg * (Y - 0.25)), (XF + 0.589, sg * (Y - 0.25)), (XF + 0.589, sg * (Y + 0.25)), (XF, sg * (Y + 0.25))], "MOTOR", cl=True)
    pl.circ((XE, sg * Y), 0.07, "EJE")
    pl.poly([(2.5, sg * 1.87), (5.15, sg * 1.87), (5.15, sg * 3.2), (2.5, sg * 3.2)], "ESTRUCT", cl=True)
pl.txt((3.8, 2.55), "TF (tanque comb.)", 0.06, "TEXTO", "c"); pl.txt((8.0, 1.10 + 0.45), "motor D16 MH [NV dim.]", 0.055, "MOTOR", "c"); pl.txt((6.8, 1.10 - 0.42), "ZF 2050 A", 0.055, "MOTOR", "c")
pl.txt((XE, Y + 0.17), "pasacasco", 0.05, "EJE", "c"); pl.txt((XC, Y - 0.22), "arbot.", 0.05, "ARBOTANTE", "c"); pl.txt((0.28, Y + 0.12), "timon", 0.05, "TIMON", "c")
pl.dh(1.22, 0, XH, "6") if False else None
pl.line((-0.4, -Y), (-0.4, Y), "COTAS"); pl.txt((-0.38, 0.0), "12", 0.055, "COTAS", "l")
pl.line((7.0, -Y + 0.55), (7.0, Y - 0.55), "COTAS"); pl.txt((7.03, 0), "13", 0.055, "COTAS", "l")
leyenda(pl, 0.0, -3.5, ["PLANTA: ejes PARALELOS |y| 1,10 (P1b). Gris: C0 v13 (toe 7,13 gr). Rosa: ALT. T2 (hub |y| 1,25, toe 1,65 gr)",
    "12 eje a eje 2,20 m (C0 3,50)   13 pasillo 1,10 m   motores, BH2/BH3, tanques y escotillas: SIN CAMBIO",
    "pasacasco x %.2f, y 1,10 (C0 x 4,50, y 1,35); BH2 y 1,10 (C0 1,225)" % XE], dz=0.3, t=0.07)
pr = Hoja(); X3 = np.arange(-0.11, 10.01, 0.05); casco_perfil(pr, X3, Y); pr.line((-0.4, 0), (10.0, 0), "COTAS", d=True)
for k in ("C1",): pr.line((-0.2, zwl(cond[k], -0.2)), (10.0, zwl(cond[k], 10.0)), "FLOTACION")
helice_perfil(pr)
for xb, nm in ((2.0, "BH1"), (5.5, "BH2"), (10.0, "BH3")): pr.line((xb, 0.0), (xb, 2.5), "ESTRUCT"); pr.txt((xb + 0.03, 2.58), nm, 0.07)
pr.line((2.0, 1.0), (2.0, 1.0), "ESTRUCT"); pr.line((2.0, 0.9), (5.5, 0.9), "ESTRUCT", d=True); pr.line((5.5, 0.7), (10.0, 0.7), "ESTRUCT", d=True); pr.txt((3.4, 0.95), "piso E2 z 0,9", 0.05); pr.txt((7.5, 0.64), "piso E3 z 0,7", 0.05)
c_zt = 2.148; th = math.radians(EPS - 10)
def rot(x, z): return (XF + (x - XF) * math.cos(th) - (z - 0.869) * math.sin(th), 0.869 + (x - XF) * math.sin(th) + (z - 0.869) * math.cos(th))
mot = [(XF + 0.589, 0.699), (9.4, 0.699), (9.4, c_zt), (XF + 0.589, c_zt)]; zf_ = [(XF, 0.70), (XF + 0.589, 0.70), (XF + 0.589, 1.45), (XF, 1.45)]
pr.poly([rot(*p) for p in mot], "MOTOR", cl=True); pr.poly([rot(*p) for p in zf_], "MOTOR", cl=True); pr.txt((8.2, 1.4), "D16 MH (inclin. %.2f gr) [NV dim.]" % (EPS - 10), 0.055, "MOTOR", "c"); pr.txt((6.8, 1.6), "ZF 2050 A", 0.05, "MOTOR", "c")
pr.line((XF, 0.869), (XF, 0.869), "EJE"); pr.circ((XF, 0.869), 0.03, "EJE")
pr.poly([(XE, zfondo(XE, Y)), (XE, zl(XE))], "EJE")
leyenda(pr, 0.2, 3.7, ["PERFIL LONGITUDINAL en y = 1,10: linea de ejes (verde) hub (1,30; %.3f) -> pasacasco (%.2f; %.3f) -> BH2 (5,50; %.3f) -> brida (6,50; 0,869), eps = %.2f gr" % (ZH, XE, zl(XE), zl(5.5), EPS),
    "motor/ZF a eps - 10 = %.2f gr (C0 -2,15): el extremo de proa del motor sube %.3f m; luz tapa-viga 0,212 -> %.3f m" % (EPS - 10, 2.9 * (math.tan(er) - math.tan(math.radians(e0))), 0.212 - 2.9 * (math.tan(er) - math.tan(math.radians(e0))))], dz=0.17, t=0.07)
# ------------------------------------------------------------------ PNG
for nm, hs, sz in (("C2_01_helice_paralela_v4", [(pf, "A3-183 Perfil de popa, helice y arbotante (ejes paralelos a crujia) - P1b", (-0.5, 6.0), (-1.3, 2.2)), (po, "A3-183 Vista desde popa x = 1,30", (-3.1, 3.1), (-1.0, 3.2))], (13, 14)),
                        ("C2_02_linea_ejes_paralela_v4", [(pl, "A3-183 Planta de la linea de ejes y sala de maquinas (paralelos)", (-0.6, 10.6), (-4.2, 3.1)), (pr, "A3-183 Perfil longitudinal de la linea de ejes (y = 1,10)", (-0.6, 10.6), (-0.7, 4.0))], (14, 11))):
    fig, axs = plt.subplots(len(hs), 1, figsize=sz)
    for ax, (h, t, xl, yl) in zip(axs, hs): mpl(h, ax, t, xl, yl, "y" if h is pl else "z")
    fig.tight_layout(); fig.savefig(os.path.join(OUT, nm + ".png"), dpi=150); plt.close(fig)
# ------------------------------------------------------------------ DXF
def dxf(nm, hs):
    doc = ezdxf.new("R2010", setup=True); doc.units = ezdxf.units.MM; msp = doc.modelspace()
    for ly, cc in (("CASCO", 7), ("FLOTACION", 5), ("HELICE", 1), ("EJE", 3), ("ARBOTANTE", 6), ("TIMON", 30), ("MOTOR", 32), ("ESTRUCT", 8), ("C0_REF", 9), ("ALT_T2", 6), ("COTAS", 8), ("TEXTO", 7)): doc.layers.add(ly, color=cc)
    AL = {"l": ezdxf.enums.TextEntityAlignment.MIDDLE_LEFT, "c": ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER, "r": ezdxf.enums.TextEntityAlignment.MIDDLE_RIGHT}
    for h, oy in hs:
        for it in h.it:
            lt = "DASHED" if (it[0] in "lp" and it[-1] is True) else "CONTINUOUS"
            if it[0] == "l": msp.add_line((it[1][0] * 1000, it[1][1] * 1000 + oy), (it[2][0] * 1000, it[2][1] * 1000 + oy), dxfattribs=dict(layer=it[3], linetype=lt))
            elif it[0] == "p": msp.add_lwpolyline([(p[0] * 1000, p[1] * 1000 + oy) for p in it[1]], close=it[3], dxfattribs=dict(layer=it[2], linetype=lt))
            elif it[0] == "c": msp.add_circle((it[1][0] * 1000, it[1][1] * 1000 + oy), it[2] * 1000, dxfattribs=dict(layer=it[3]))
            else: msp.add_text(it[2], height=it[3] * 1000, dxfattribs=dict(layer=it[4])).set_placement((it[1][0] * 1000, it[1][1] * 1000 + oy), align=AL[it[5]])
    doc.saveas(os.path.join(OUT, nm + ".dxf"))
dxf("C2_01_helice_paralela_v4", [(pf, 0), (po, -5000)]); dxf("C2_02_linea_ejes_paralela_v4", [(pl, 0), (pr, -7000)])
print("OK; hub z %.4f eps %.3f xE %.3f clearance %.3f" % (ZH, EPS, XE, CL))
