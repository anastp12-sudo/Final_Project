"""A3-152 (C2.3.3 insumo A5 / R3): esquema dimensional del alojamiento de la helice: perfil (x-z), popa (y-z) y planta (x-y). DXF (mm) + PNG.
Reproducir: python3 c2_152_esquema_dimensional.py -> salida_c2/C2_esquema_dimensional.dxf, esq_helice_{perfil,popa,planta,conjunto}.png. Mismos datos que c2_149/c2_151 (C0 v13, C1).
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
    def text(self, p, s, h=0.05, layer="TEXTO", ang=0): self.items.append(("text", tuple(p), s, h, layer, ang))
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
        elif it[0] == "text": ax.text(it[1][0], it[1][1], it[2], fontsize=it[3] * 150, color=col[it[4]], rotation=it[5], ha="center", va="center")
    ax.set_aspect("equal"); ax.set_title(tit, fontsize=9); ax.grid(alpha=0.2); ax.set_xlabel("m"); ax.set_ylabel("m")
# ================================================================== PERFIL (x-z)
pf = Hoja(); X = np.arange(-0.11, 5.01, 0.05)
pf.poly([(x, zk(x)) for x in X], "CASCO"); pf.poly([(x, zh(x, H[1])) for x in X], "CASCO", dash=True)
xt = lambda z: (0.98 - z) * math.tan(math.radians(4)); pf.line((xt(0.34), 0.34), (xt(2.55), 2.55), "CASCO"); pf.poly([(x, zd(x)) for x in X if x >= -0.11], "CASCO")
pf.line((-0.3, 0), (5.0, 0), "COTAS", dash=True); pf.text((4.7, 0.05), "LB (z=0)", 0.05)
for k, nm in (("C1", "C1 plena carga"), ("C7", "C7 (peor inmersion)")):
    pf.line((-0.2, zwl(k, -0.2)), (3.2, zwl(k, 3.2)), "FLOTACION"); pf.text((3.5, zwl(k, 3.2) + (0.05 if k == "C1" else -0.06)), nm, 0.045)
dsc = disc(); pf.poly([(p[0], p[2]) for p in dsc], "HELICE", close=True)
pf.line((H[0] - 0.5 * D * e1[0], H[2] - 0.5 * D * e1[2]), (H[0] + 0.5 * D * e1[0], H[2] + 0.5 * D * e1[2]), "HELICE")
pf.line((H[0] - 0.3 * u[0], H[2] - 0.3 * u[2]), (F[0], F[2]), "EJE"); pf.text((3.8, 0.55), "eje eps = %.2f gr (3D); toe-out 7,13 gr" % eps3, 0.05)
# arbotante
sp = np.array(S["strut"]); pf.poly([(sp[0] - 0.08, sp[2] - 0.075), (sp[0] + 0.08, sp[2] - 0.075), (sp[0] + 0.12, zh(sp[0] + 0.12, sp[1])), (sp[0] - 0.20, zh(sp[0] - 0.20, sp[1]))], "ARBOTANTE", close=True); pf.text((sp[0], 0.05), "arbotante x %.2f" % sp[0], 0.04)
# timon (mecha 0,40, cuerda 0,40, 25 %)
zb = H[2] - D / 2; pf.poly([(0.50, zh(0.5, H[1])), (0.10, zh(0.1, H[1])), (0.10, zb + 0.15), (0.20, zb), (0.45, zb), (0.50, zb + 0.1)], "TIMON", close=True); pf.text((0.35, zb - 0.07), "timon x 0,40", 0.04)
# cotas
pf.dim((H[0] + 0.55, H[2] + 0.0), (H[0] + 0.55, zwl("C1", H[0] + 0.55) * 0 + 0.0), 0.0, "", "COTAS") if False else None
top = dsc[:, 2].argmax(); ptop = dsc[top]
pf.dim((ptop[0] - 0.05, ptop[2]), (ptop[0] - 0.05, zwl("C1", ptop[0])), -0.55, "cob. C1 %.3f m (%.2f D)" % (zwl("C1", ptop[0]) - ptop[2], (zwl("C1", ptop[0]) - ptop[2]) / D))
pf.dim((ptop[0] - 0.12, ptop[2]), (ptop[0] - 0.12, zwl("C7", ptop[0])), -0.95, "cob. C7 %.3f m (%.2f D)" % (zwl("C7", ptop[0]) - ptop[2], (zwl("C7", ptop[0]) - ptop[2]) / D))
pf.dim((H[0] - 0.55, H[2] - D / 2), (H[0] - 0.55, H[2] + D / 2), 0.0, "D 0,90", "COTAS") if False else None
pf.text((1.55, -0.62), "Ø 0,90 m  hub (1,30; 1,75; 0,152)  huelgo punta-casco 3D %.3f m = %.2f D (Gerr 0,15-0,20 D)" % (clr3d, clr3d / D), 0.045)
pf.dim((p_cl[0], p_cl[2]), (q_cl[0], q_cl[2]), 0.25, "%.3f" % clr3d)
pf.dim((ptop[0], zb * 0 + H[2] - D / 2 - 0.0), (ptop[0], zwl("C1", ptop[0])), 0.0, "") if False else None
pf.dim((H[0] + 0.50, H[2] - D / 2), (H[0] + 0.50, zwl("C1", H[0] + 0.5)), 0.85, "calado nav. %.3f (<=1,40)" % (zwl("C1", H[0]) - (H[2] - D / 2)))
pf.dim((0.50, zb + 0.0), (ptop[0] - 0.0, zb + 0.0), -0.12, "") if False else None
xr = H[0] - (D / 2) * math.sin(math.radians(eps3)); pf.dim((0.50, zb + 0.3), (xr, zb + 0.3), -0.1, "timon-pala %.2f m (%.2f D; Gerr >= 0,15 D)" % (xr - 0.50, (xr - 0.50) / D))
pf.dim((sp[0], sp[2] - 0.3), (H[0] + 0.1 * u[0], sp[2] - 0.3), 0.0, "") if False else None
# ================================================================== POPA (y-z), seccion en x_hub (vista desde popa: estribor a la derecha)
po = Hoja(); xs = H[0]
ypts = [(-hc(xs), zc(xs)), (0, zk(xs)), (hc(xs), zc(xs))]; po.poly(ypts, "CASCO")
sec = cs.seccion(xs); po.poly([(hc(xs), zc(xs)), (sec[2][0], sec[2][1]), (sec[2][0] - 0.1, zd(xs))], "CASCO"); po.poly([(-hc(xs), zc(xs)), (-sec[2][0], sec[2][1]), (-sec[2][0] + 0.1, zd(xs))], "CASCO")
for sgn in (1, -1):
    po.circle((sgn * H[1], H[2]), D / 2, "HELICE"); po.line((sgn * H[1] - 0.04, H[2]), (sgn * H[1] + 0.04, H[2]), "HELICE"); po.line((sgn * H[1], H[2] - 0.04), (sgn * H[1], H[2] + 0.04), "HELICE")
    # timon visto de popa (perfil delgado)
    po.poly([(sgn * H[1] - 0.025, zh(0.4, H[1])), (sgn * H[1] + 0.025, zh(0.4, H[1])), (sgn * H[1] + 0.025, zb), (sgn * H[1] - 0.025, zb)], "TIMON", close=True)
for k, dy in (("C1", 0), ("C7", 0)): po.line((-3.0, zwl(k, xs)), (3.0, zwl(k, xs)), "FLOTACION"); po.text((-2.55, zwl(k, xs) + 0.045), k, 0.045)
po.line((-3.0, 0), (3.0, 0), "COTAS", dash=True)
po.dim((H[1] - D / 2, H[2] - 0.55), (H[1] + D / 2, H[2] - 0.55), 0.0, "Ø 0,90") if False else None
po.dim((-H[1] + D / 2, H[2] - D / 2 - 0.12), (H[1] - D / 2, H[2] - D / 2 - 0.12), 0.0, "punta-punta %.2f m = %.1f D (Gerr >= 0,5 D = %.2f)" % (2 * H[1] - D, (2 * H[1] - D) / D, 0.5 * D))
po.dim((0, H[2] - D / 2 - 0.40), (H[1], H[2] - D / 2 - 0.40), 0.0, "") if False else None
po.dim((0, H[2] - D / 2 - 0.30), (H[1] + 0.0, H[2] - D / 2 - 0.30), 0.0, "eje a crujia 1,75")
po.dim((H[1] + D / 2 + 0.0, H[2] - D / 2), (H[1] + D / 2, zwl("C1", xs)), 0.0, "") if False else None
po.dim((H[1] + D / 2 + 0.3, H[2] - D / 2), (H[1] + D / 2 + 0.3, H[2] + 0.0), 0.0, "") if False else None
po.dim((H[1], H[2] + D / 2), (H[1], zwl("C1", xs)), 0.30, "cob. C1 %.3f" % (zwl("C1", xs) - (H[2] + D / 2)))
po.dim((H[1], H[2] + D / 2), (H[1], zwl("C7", xs)), 0.55, "cob. C7 %.3f" % (zwl("C7", xs) - (H[2] + D / 2)))
po.dim((H[1], H[2] - D / 2), (H[1], zwl("C1", xs)), 0.85, "calado nav. %.3f" % (zwl("C1", xs) - (H[2] - D / 2)))
po.dim((-H[1] - D / 2 - 0.0, H[2]), (-hc(xs), H[2]), 0.0, "") if False else None
po.text((0, 2.8), "VISTA DESDE POPA, seccion x = 1,30 m (Ppp 0): V del fondo %.1f gr; pantoque |y| %.2f z %.2f" % (math.degrees(math.atan2(zc(xs) - zk(xs), hc(xs))), hc(xs), zc(xs)), 0.05)
po.text((H[1], H[2] - D / 2 - 0.62), "punta interior-crujia %.2f m = %.2f D; punta exterior-pantoque %.2f m" % (H[1] - D / 2, (H[1] - D / 2) / D, hc(xs) - (H[1] + D / 2)), 0.04)
# ================================================================== PLANTA (x-y), semicasco de estribor
pl = Hoja(); Xp = np.arange(-0.11, 7.01, 0.05)
pl.poly([(x, float(cs.hc(x)) * 1.0) for x in Xp], "CASCO"); pl.line((0, 0), (7.0, 0), "COTAS", dash=True)
pl.line((-0.11, 0), (-0.11, 2.9), "CASCO")
pl.poly([(H[0], H[1]), (F[0], F[1])], "EJE"); pl.line((H[0], H[1] - 0.45), (H[0], H[1] + 0.45), "HELICE")
sx = F[0]; pl.poly([(6.5, 0.55), (9.0 if False else 7.0, 0.55), (7.0, 1.65), (6.5, 1.65)], "CASCO", close=True, dash=True); pl.text((6.75, 1.1), "motor", 0.04)
pl.poly([(S["exit"][0], S["exit"][1] - 0.07), (S["exit"][0], S["exit"][1] + 0.07)], "EJE"); pl.text((S["exit"][0], S["exit"][1] + 0.25), "salida x %.2f" % S["exit"][0], 0.04)
pl.poly([(sp[0] - 0.16, sp[1] - 0.04), (sp[0] + 0.16, sp[1] - 0.04), (sp[0] + 0.16, sp[1] + 0.04), (sp[0] - 0.16, sp[1] + 0.04)], "ARBOTANTE", close=True); pl.text((sp[0], sp[1] + 0.22), "arbotante", 0.04)
pl.poly([(0.50, H[1] - 0.02), (0.10, H[1] - 0.02), (0.10, H[1] + 0.02), (0.50, H[1] + 0.02)], "TIMON", close=True); pl.text((0.30, H[1] + 0.22), "timon", 0.04)
pl.dim((H[0], 0.0), (H[0], H[1]), -0.0, "") if False else None
pl.text((3.5, 2.9), "PLANTA (semicasco de estribor): toe-out del eje 7,13 gr; eje 3D %.2f m hub-brida" % np.linalg.norm(F - H), 0.05)
pl.dim((0.0, 0.0), (H[0], 0.0), -0.30, "hub x 1,30"); pl.dim((H[0], 0.0), (F[0], 0.0), -0.45, "hub-brida 5,20 m (x)")
pl.dim((F[0] + 0.15, 0.0), (F[0] + 0.15, F[1]), 0.0, "") if False else None
# ------------------------------------------------------------------ PNG
for nm, h_, tit in (("perfil", pf, "Perfil de popa (x-z): helice Ø 0,90, eje, arbotante, timon, flotaciones C1 y C7"), ("popa", po, "Vista desde popa (y-z) en x = 1,30"), ("planta", pl, "Planta (x-y), semicasco estribor")):
    fig, ax = plt.subplots(figsize=(11, 6.2)); dibujar_mpl(h_, ax, tit); fig.tight_layout(); fig.savefig(os.path.join(OUT, "esq_helice_%s.png" % nm), dpi=150); plt.close(fig)
fig, axs = plt.subplots(1, 3, figsize=(24, 7))
for a, (h_, tit) in zip(axs, ((pf, "Perfil x-z"), (po, "Popa y-z (x=1,30)"), (pl, "Planta x-y"))): dibujar_mpl(h_, a, tit)
axs[0].set_xlim(-0.4, 5.2); axs[0].set_ylim(-0.8, 2.7); axs[1].set_xlim(-3.1, 3.1); axs[1].set_ylim(-0.7, 3.0); axs[2].set_xlim(-0.4, 7.3); axs[2].set_ylim(-0.7, 3.0)
fig.suptitle("A3-152 | C2 R3: alojamiento de la helice (D 0,90 m, sin tunel) - C0 v13 / C1 - preliminar, propuesta A3 (A4 revisa)", fontsize=11); fig.tight_layout(); fig.savefig(os.path.join(OUT, "esq_helice_conjunto.png"), dpi=130); plt.close(fig)
# ------------------------------------------------------------------ DXF (mm); 3 vistas en el mismo modelo, separadas
doc = ezdxf.new("R2010", setup=True); doc.units = ezdxf.units.MM; msp = doc.modelspace()
for ly, colr in (("CASCO", 7), ("FLOTACION", 5), ("HELICE", 1), ("EJE", 3), ("ARBOTANTE", 6), ("TIMON", 30), ("COTAS", 8), ("TEXTO", 7)):
    doc.layers.add(ly, color=colr)
def a_dxf(h, ox, oy):
    for it in h.items:
        if it[0] == "line": msp.add_line(((it[1][0]) * 1000 + ox, it[1][1] * 1000 + oy), ((it[2][0]) * 1000 + ox, it[2][1] * 1000 + oy), dxfattribs=dict(layer=it[3], linetype="DASHED" if it[4] else "CONTINUOUS"))
        elif it[0] == "poly": msp.add_lwpolyline([(p[0] * 1000 + ox, p[1] * 1000 + oy) for p in it[1]], close=it[3], dxfattribs=dict(layer=it[2], linetype="DASHED" if it[4] else "CONTINUOUS"))
        elif it[0] == "circle": msp.add_circle((it[1][0] * 1000 + ox, it[1][1] * 1000 + oy), it[2] * 1000, dxfattribs=dict(layer=it[3]))
        elif it[0] == "text": msp.add_text(it[2], height=it[3] * 1000, rotation=it[5], dxfattribs=dict(layer=it[4])).set_placement((it[1][0] * 1000 + ox, it[1][1] * 1000 + oy), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER)
a_dxf(pf, 0, 0); a_dxf(po, 0, -5000); a_dxf(pl, 0, -10000)
msp.add_text("A3-152 C2 R3 - Alojamiento de helice D 0,90 - ESCALA 1:1 en mm (x desde espejo, +proa; y +Er; z desde LB) - PRELIMINAR", height=70, dxfattribs=dict(layer="TEXTO")).set_placement((-300, 3000))
doc.saveas(os.path.join(OUT, "C2_esquema_dimensional.dxf"))
print("OK; huelgo 3D %.3f m; DXF y PNG en %s" % (clr3d, OUT))
