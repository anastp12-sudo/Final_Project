"""A3-158 (reemplaza la presentacion de A3-152: cotas reordenadas; d eje 100 mm F54)
Origen A3-152 (C2.3.3 insumo A5 / R3): esquema dimensional del alojamiento de la helice: perfil (x-z), popa (y-z) y planta (x-y). DXF (mm) + PNG.
Reproducir: python3 -I c2_155_esquema_limpio.py -> salida_c2/C2_esquema_dimensional.dxf, esq_v2_{perfil,popa}.png, C2_esquema_dimensional_v2.dxf (A5 usa estos). Mismos datos que c2_149/c2_151 (C0 v13, C1).
Ejes: x desde espejo (+proa), y + estribor, z desde linea base. Capas DXF: CASCO, FLOTACION, HELICE, EJE, ARBOTANTE, TIMON, COTAS, TEXTO."""
import os, sys, json, math, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import ezdxf
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
OUT = os.path.join(HERE, "salida_c2")
cs = C.Casco(); zk = lambda x: float(cs.zk(x)); zc = lambda x: float(cs.zc(x)); hc = lambda x: float(cs.hc(x)); zd = lambda x: float(cs.zd(x))
zh = lambda x, y: zk(x) + (zc(x) - zk(x)) * min(abs(y), hc(x)) / hc(x)
H = np.array([1.30, 1.75, 0.152]); F = np.array([6.5, 1.10, 0.8688]); D = 0.90
u = (F - H) / np.linalg.norm(F - H); eps3 = math.degrees(math.asin(u[2]))
e1 = np.cross(u, [0, 1, 0]); e1 /= np.linalg.norm(e1); e1 = e1 if e1[2] > 0 else -e1; e2 = np.cross(u, e1)
disc = lambda n=120: np.array([H + (D / 2) * (math.cos(p) * e1 + math.sin(p) * e2) for p in np.linspace(0, 2 * np.pi, n, endpoint=False)])
cond = json.load(open(os.path.join(HERE, "..", "agente4", "c1_motor", "salida", "condiciones_motor.json")))
zwl = lambda k, x: cond[k]["Tm"] + (19.5 / 2 - x) * math.tan(math.radians(cond[k]["thm"]))
S = json.load(open(os.path.join(OUT, "soporte_ejes_timon_151.json"))); sj = json.load(open(os.path.join(OUT, "diametro_max_149.json")))
pts_h = []
for x in np.arange(-0.15, 3.0, 0.02):
    k, ch, hh = zk(x), zc(x), hc(x)
    for y in np.arange(0, hh, 0.02): pts_h.append((x, y, k + (ch - k) * y / hh))
pts_h = np.array(pts_h); dd, ii = cKDTree(pts_h).query(disc()); jm = int(np.argmin(dd)); clr3d = float(dd[jm]); p_cl = disc()[jm]; q_cl = pts_h[ii[jm]]
# ------------------------------------------------------------------ primitivas -> matplotlib + ezdxf
class Hoja:
    def __init__(self): self.items = []
    def line(self, a, b, layer, dash=False): self.items.append(("line", a, b, layer, dash))
    def poly(self, P_, layer, close=False, dash=False): self.items.append(("poly", [tuple(p) for p in P_], layer, close, dash))
    def circle(self, c_, r, layer): self.items.append(("circle", tuple(c_), r, layer))
    def text(self, p, s, h=0.05, layer="TEXTO", ang=0, anc="c"): self.items.append(("text", tuple(p), s, h, layer, ang, anc))
    def dim(self, a, b, off, s, layer="COTAS", h=0.045):                      # cota alineada con linea de extension y texto
        a, b = np.array(a, float), np.array(b, float); t = b - a; L_ = np.linalg.norm(t); n = np.array([-t[1], t[0]]) / L_
        a2, b2 = a + n * off, b + n * off
        self.line(a, a2 + n * 0.02 * np.sign(off), layer); self.line(b, b2 + n * 0.02 * np.sign(off), layer); self.line(a2, b2, layer)
        for q, sgn in ((a2, 1), (b2, -1)): self.line(q, q + sgn * t / L_ * 0.04 + n * 0.015, layer); self.line(q, q + sgn * t / L_ * 0.04 - n * 0.015, layer)
        m = (a2 + b2) / 2 + n * 0.03 * np.sign(off); ang = math.degrees(math.atan2(t[1], t[0])); ang = ang if -90 <= ang <= 90 else ang + 180
        self.text(m, s, h, layer, ang)
def dibujar_mpl(h, ax, tit):
    col = dict(CASCO="k", FLOTACION="tab:blue", HELICE="tab:red", EJE="tab:green", ARBOTANTE="tab:purple", TIMON="tab:orange", COTAS="0.35", TEXTO="k")
    for it in h.items:
        if it[0] == "line": ax.plot([it[1][0], it[2][0]], [it[1][1], it[2][1]], color=col[it[3]], lw=0.7, ls="--" if it[4] else "-")
        elif it[0] == "poly": P_ = np.array(it[1] + ([it[1][0]] if it[3] else [])); ax.plot(P_[:, 0], P_[:, 1], color=col[it[2]], lw=1.0 if it[2] != "COTAS" else 0.6, ls="--" if it[4] else "-")
        elif it[0] == "circle": ax.add_patch(plt.Circle(it[1], it[2], fill=False, color=col[it[3]], lw=1.0))
        elif it[0] == "text": ax.text(it[1][0], it[1][1], it[2], fontsize=it[3] * 150, color=col[it[4]], rotation=it[5], ha={"c": "center", "l": "left", "r": "right"}[it[6]], va="center", bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85) if it[4] == "COTAS" else None)
    ax.set_aspect("equal"); ax.set_title(tit, fontsize=9); ax.grid(alpha=0.2); ax.set_xlabel("m"); ax.set_ylabel("m")
# ---- metodos de cota limpios (numerados; el detalle va en una leyenda, no sobre el dibujo)
def _dv(self, xc, pts, tag, ext=True):
    (xa, za), (xb, zb_) = pts
    if ext:
        for (x_, z_) in pts: self.line((x_, z_), (xc + 0.03 * np.sign(xc - x_), z_), "COTAS", dash=True)
    self.line((xc, za), (xc, zb_), "COTAS")
    for z_, s_ in ((za, 1), (zb_, -1)): self.line((xc - 0.025, z_ - s_ * 0.04 * np.sign(zb_ - za) * -1 * 0), (xc + 0.025, z_ + 0.0), "COTAS"); self.line((xc, z_), (xc - 0.02, z_ + 0.05 * np.sign(zb_ - za) * (1 if s_ == 1 else -1)), "COTAS"); self.line((xc, z_), (xc + 0.02, z_ + 0.05 * np.sign(zb_ - za) * (1 if s_ == 1 else -1)), "COTAS")
    self.text((xc - 0.045, (za + zb_) / 2), tag, 0.05, "COTAS", 0, "r")
def _dh(self, zc, pts, tag, ext=True):
    (xa, za), (xb, zb_) = pts
    if ext:
        for (x_, z_) in pts: self.line((x_, z_), (x_, zc - 0.03 * np.sign(zc - z_)), "COTAS", dash=True)
    self.line((xa, zc), (xb, zc), "COTAS")
    for x_, s_ in ((xa, 1), (xb, -1)):
        sg = np.sign(xb - xa) * s_
        self.line((x_, zc), (x_ + 0.05 * sg, zc + 0.02), "COTAS"); self.line((x_, zc), (x_ + 0.05 * sg, zc - 0.02), "COTAS")
    self.text(((xa + xb) / 2, zc + 0.05), tag, 0.05, "COTAS", 0, "c")
Hoja.dv = _dv; Hoja.dh = _dh
def leyenda(h, x0, z0, lines, dz=0.085, tam=0.047):
    for i, s_ in enumerate(lines): h.text((x0, z0 - i * dz), s_, tam, "TEXTO", 0, "l")
E54 = json.load(open(os.path.join(OUT, "eje_f54_154.json"))); d_p, d_i = E54["d_port"], E54["d_int"]; s_c = E54["s_c"]; x_c = E54["x_c"]; Lb = E54["Lb"]
zw = lambda k, x: zwl(k, x)
# ================================================================== PERFIL (x-z)
pf = Hoja(); X = np.arange(-0.11, 6.61, 0.05)
pf.poly([(x, zk(x)) for x in X], "CASCO"); pf.poly([(x, zh(x, H[1])) for x in X], "CASCO", dash=True)
xt = lambda z: (0.98 - z) * math.tan(math.radians(4)); pf.line((xt(0.34), 0.34), (xt(2.55), 2.55), "CASCO"); pf.poly([(x, zd(x)) for x in X if x >= -0.11], "CASCO")
pf.line((-0.4, 0), (6.6, 0), "COTAS", dash=True); pf.text((6.45, 0.07), "LB (z=0)", 0.045, "TEXTO", 0, "r")
for k, nm, dz_ in (("C1", "C1 plena", 0.04), ("C7", "C7 (peor inmersion)", -0.05)):
    pf.line((-0.2, zw(k, -0.2)), (3.4, zw(k, 3.4)), "FLOTACION"); pf.text((3.45, zw(k, 3.4)), nm, 0.045, "TEXTO", 0, "l")
dsc = disc(); pf.poly([(p[0], p[2]) for p in dsc], "HELICE", close=True)
pf.line((H[0] - 0.5 * D * e1[0], H[2] - 0.5 * D * e1[2]), (H[0] + 0.5 * D * e1[0], H[2] + 0.5 * D * e1[2]), "HELICE")
# eje como banda (d portahelice 100 mm hasta el pasacasco, 80 mm hasta la brida)
nrm = np.array([-u[2], u[0]]) / math.hypot(u[2], u[0]); pt_ = lambda s: H + u * s
for (s0, s1, dd) in ((-0.30, S["s_exit"], d_p), (S["s_exit"], float(np.linalg.norm(F - H)), d_i)):
    a_, b_ = pt_(s0), pt_(s1)
    pf.poly([(a_[0] + nrm[0] * dd / 2, a_[2] + nrm[1] * dd / 2), (b_[0] + nrm[0] * dd / 2, b_[2] + nrm[1] * dd / 2), (b_[0] - nrm[0] * dd / 2, b_[2] - nrm[1] * dd / 2), (a_[0] - nrm[0] * dd / 2, a_[2] - nrm[1] * dd / 2)], "EJE", close=True)
sp = np.array(S["strut"]); sp = pt_(s_c)
# arbotante: cojinete (barrel) + brazo hasta el casco
zhs = zh(sp[0], sp[1]); bx0, bx1 = sp[0] - Lb / 2 * u[0], sp[0] + Lb / 2 * u[0]
pf.poly([(sp[0] - 0.10, sp[2] - 0.10), (sp[0] + 0.10, sp[2] - 0.10), (sp[0] + 0.10, sp[2] + 0.10), (sp[0] - 0.10, sp[2] + 0.10)], "ARBOTANTE", close=True)
pf.poly([(sp[0] - 0.08, sp[2] + 0.10), (sp[0] + 0.08, sp[2] + 0.10), (sp[0] + 0.12, zh(sp[0] + 0.12, sp[1])), (sp[0] - 0.20, zh(sp[0] - 0.20, sp[1]))], "ARBOTANTE", close=True)
# timon (cuerda 0,30, mecha 0,40, compensacion 25 %: BA 0,475, BF 0,175)
zb = H[2] - D / 2; ch_ = E54["cuerda_timon"]; xa_, xf_ = 0.40 + 0.25 * ch_, 0.40 - 0.75 * ch_
pf.poly([(xa_, zh(xa_, H[1])), (xf_, zh(xf_, H[1])), (xf_, zb + 0.12), (xf_ + 0.07, zb), (xa_ - 0.07, zb), (xa_, zb + 0.07)], "TIMON", close=True)
pf.text((0.33, zb - 0.07), "timon", 0.042, "TEXTO", 0, "c"); pf.text((sp[0] + 0.15, sp[2] + 0.32), "arbotante", 0.042, "TEXTO", 0, "l")
top = dsc[:, 2].argmax(); ptop = dsc[top]; bot = dsc[:, 2].argmin(); pbot = dsc[bot]
c1t = zw("C1", ptop[0]); c7t = zw("C7", ptop[0]); c1b = zw("C1", pbot[0])
pf.dv(0.80, [(ptop[0], ptop[2]), (ptop[0], c1t)], "2"); pf.dv(0.95, [(ptop[0], ptop[2]), (ptop[0], c7t)], "3")
pf.dv(0.62, [(pbot[0], pbot[2]), (pbot[0], c1b)], "1")
xr = H[0] - (D / 2) * math.sin(math.radians(eps3)); zr = zb + 0.0
pf.dh(-0.46, [(xa_, zb), (pbot[0], pbot[2])], "4")
pf.line(tuple(p_cl[[0, 2]]), tuple(q_cl[[0, 2]]), "COTAS"); pf.text((q_cl[0] + 0.12, q_cl[2] - 0.10), "5", 0.05, "COTAS", 0, "l"); pf.line((q_cl[0] + 0.03, q_cl[2] - 0.02), (q_cl[0] + 0.12, q_cl[2] - 0.10), "COTAS")
pf.dh(-0.62, [(0.0, 0.0), (H[0], H[2])], "6"); pf.dh(-0.78, [(0.0, 0.0), (sp[0], sp[2])], "7"); pf.dh(-0.94, [(0.0, 0.0), (S["exit"][0], S["exit"][2])], "8")
leyenda(pf, 2.35, 1.72, ["Helice D 0,90 m (disco rojo), hub (1,30; 1,75; 0,152), eje eps %.2f gr (3D), toe-out 7,13 gr" % eps3,
    "Eje: d %.0f mm hasta el pasacasco, %.0f mm hasta la brida [NV: IACS UR M68 reconstruida, F54]" % (d_p * 1e3, d_i * 1e3),
    "1  calado navegacional C1 %.3f m (<= 1,40 [EST A3-48])" % (c1b - pbot[2]),
    "2  cobertura C1 %.3f m = %.2f D" % (c1t - ptop[2], (c1t - ptop[2]) / D), "3  cobertura C7 %.3f m = %.2f D (peor caso)" % (c7t - ptop[2], (c7t - ptop[2]) / D),
    "4  timon-pala %.2f m = %.2f D (Gerr >= 0,15 D)" % (pbot[0] - xa_, (pbot[0] - xa_) / D), "5  huelgo punta-casco 3D %.3f m = %.2f D (Gerr 0,15-0,20 D)" % (clr3d, clr3d / D),
    "6  hub a espejo 1,30 m   7  arbotante x %.2f m (voladizo %.2f m = %.1f d)   8  salida de eje x %.2f m" % (sp[0], s_c, s_c / d_p, S["exit"][0])], dz=0.095)
# ================================================================== POPA (y-z)
po = Hoja(); xs = H[0]
po.poly([(-hc(xs), zc(xs)), (0, zk(xs)), (hc(xs), zc(xs))], "CASCO")
sec = cs.seccion(xs); po.poly([(hc(xs), zc(xs)), (sec[2][0], sec[2][1]), (sec[2][0] - 0.1, zd(xs))], "CASCO"); po.poly([(-hc(xs), zc(xs)), (-sec[2][0], sec[2][1]), (-sec[2][0] + 0.1, zd(xs))], "CASCO")
for sgn in (1, -1):
    po.circle((sgn * H[1], H[2]), D / 2, "HELICE"); po.line((sgn * H[1] - 0.05, H[2]), (sgn * H[1] + 0.05, H[2]), "HELICE"); po.line((sgn * H[1], H[2] - 0.05), (sgn * H[1], H[2] + 0.05), "HELICE")
    po.poly([(sgn * H[1] - 0.025, zh(0.4, H[1])), (sgn * H[1] + 0.025, zh(0.4, H[1])), (sgn * H[1] + 0.025, zb), (sgn * H[1] - 0.025, zb)], "TIMON", close=True)
for k in ("C1", "C7"): po.line((-3.0, zw(k, xs)), (3.0, zw(k, xs)), "FLOTACION"); po.text((-2.95, zw(k, xs) + 0.05), k, 0.045, "TEXTO", 0, "l")
po.line((-3.0, 0), (3.0, 0), "COTAS", dash=True)
yR = H[1]; zt = H[2] + D / 2; zbo = H[2] - D / 2
po.dv(2.00, [(yR + 0.3, zt - 0.0 - (D / 2 - math.sqrt((D / 2) ** 2 - 0.3 ** 2))), (yR + 0.3, zw("C1", xs))], "2") if False else None
po.dv(yR + 0.55, [(yR, zt), (yR, zw("C1", xs))], "2"); po.dv(yR + 0.72, [(yR, zt), (yR, zw("C7", xs))], "3"); po.dv(yR + 0.89, [(yR, zbo), (yR, zw("C1", xs))], "1")
po.dh(-0.46, [(-H[1] + D / 2, H[2]), (H[1] - D / 2, H[2])], "9"); po.dh(-0.66, [(0.0, zk(xs)), (H[1], H[2])], "10")
po.dh(-0.86, [(H[1] + D / 2, H[2]), (hc(xs), zc(xs))], "11")
leyenda(po, -2.95, 2.95, ["VISTA DESDE POPA, seccion x = 1,30 m (estribor a la derecha)   V del fondo %.1f gr; pantoque |y| %.2f m, z %.2f m" % (math.degrees(math.atan2(zc(xs) - zk(xs), hc(xs))), hc(xs), zc(xs)),
    "1  calado navegacional C1 %.3f m    2  cobertura C1 %.3f m    3  cobertura C7 %.3f m (peor caso)" % (zw("C1", xs) - zbo, zw("C1", xs) - zt, zw("C7", xs) - zt),
    "9  punta-punta entre helices %.2f m = %.1f D (Gerr >= 0,5 D = %.2f m)" % (2 * H[1] - D, (2 * H[1] - D) / D, 0.5 * D), "10  eje a crujia %.2f m (punta interior-crujia %.2f m = %.2f D)" % (H[1], H[1] - D / 2, (H[1] - D / 2) / D),
    "11  punta exterior-pantoque %.2f m" % (hc(xs) - (H[1] + D / 2)), "Timon: perfil delgado, cuerda %.2f m (orden de magnitud, sin fuente)" % ch_], dz=0.095)
# ------------------------------------------------------------------ PNG
for nm, h_, tit, xl, yl, fs in (("perfil", pf, "A3-158 Perfil de popa (x-z, m): helice, eje, arbotante, timon y flotaciones C1/C7 - propuesta A3, preliminar", (-0.5, 6.7), (-1.05, 1.85), (13, 6.6)),
                                 ("popa", po, "A3-158 Vista desde popa (y-z, m) en x = 1,30 - propuesta A3, preliminar", (-3.1, 3.1), (-1.0, 3.1), (11, 7.2))):
    fig, ax = plt.subplots(figsize=fs); dibujar_mpl(h_, ax, tit); ax.set_xlim(*xl); ax.set_ylim(*yl); fig.tight_layout(); fig.savefig(os.path.join(OUT, "esq_v2_%s.png" % nm), dpi=160); plt.close(fig)
# ------------------------------------------------------------------ DXF (mm)
doc = ezdxf.new("R2010", setup=True); doc.units = ezdxf.units.MM; msp = doc.modelspace()
for ly, colr in (("CASCO", 7), ("FLOTACION", 5), ("HELICE", 1), ("EJE", 3), ("ARBOTANTE", 6), ("TIMON", 30), ("COTAS", 8), ("TEXTO", 7)): doc.layers.add(ly, color=colr)
def a_dxf(h, ox, oy):
    for it in h.items:
        if it[0] == "line": msp.add_line(((it[1][0]) * 1000 + ox, it[1][1] * 1000 + oy), ((it[2][0]) * 1000 + ox, it[2][1] * 1000 + oy), dxfattribs=dict(layer=it[3], linetype="DASHED" if it[4] else "CONTINUOUS"))
        elif it[0] == "poly": msp.add_lwpolyline([(p[0] * 1000 + ox, p[1] * 1000 + oy) for p in it[1]], close=it[3], dxfattribs=dict(layer=it[2], linetype="DASHED" if it[4] else "CONTINUOUS"))
        elif it[0] == "circle": msp.add_circle((it[1][0] * 1000 + ox, it[1][1] * 1000 + oy), it[2] * 1000, dxfattribs=dict(layer=it[3]))
        elif it[0] == "text": msp.add_text(it[2], height=it[3] * 1000, rotation=it[5], dxfattribs=dict(layer=it[4])).set_placement((it[1][0] * 1000 + ox, it[1][1] * 1000 + oy), align={"c": ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER, "l": ezdxf.enums.TextEntityAlignment.MIDDLE_LEFT, "r": ezdxf.enums.TextEntityAlignment.MIDDLE_RIGHT}[it[6]])
a_dxf(pf, 0, 0); a_dxf(po, 0, -5000)
msp.add_text("A3-158 C2 R3 - Alojamiento de helice D 0,90 - mm, ESCALA 1:1 (x desde espejo +proa; y +Er; z desde LB) - PRELIMINAR; cotas numeradas, detalle en la leyenda", height=60, dxfattribs=dict(layer="TEXTO")).set_placement((-400, 2100))
doc.saveas(os.path.join(OUT, "C2_esquema_dimensional_v2.dxf"))
print("OK v2; huelgo 3D %.3f; centro arbotante x %.2f" % (clr3d, sp[0]))
