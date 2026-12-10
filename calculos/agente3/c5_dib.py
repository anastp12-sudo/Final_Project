"""c5_dib.py - A3 (C5), copia ampliada de c4_dib.py: capas/colores por servicio, 4 tipos de linea (continua, trazos, puntos, trazo-punto) y simbolos ISO 10628/14617 SIMPLIFICADOS [NV: simbologia de catedra no disponible]. Antes: c4_dib.py (A3 C4): utilidad de dibujo comun para los planos de C4 (mismo dibujo a DXF en mm y a PNG).
Modelo: lista de primitivas en metros (x, y de la lamina). DXF: unidades mm. Sin regresiones (R2 n/a).
Uso: L = Lamina(titulo, ancho_m, alto_m); L.line(...), L.text(...), L.dim(...); L.save(base) -> base.dxf y base.png
Los simbolos de seguridad (IMO A.1116/A.952) son ESQUEMATICOS [NV]: la figura exacta no esta en fuentes/ (F71/F72).
"""
import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Circle as MCirc, Arc as MArc
import ezdxf

CAPAS = {  # nombre: (aci, color mpl)
    "CASCO": (7, "k"), "CUBIERTA": (8, "#555555"), "CABINA": (30, "#c46a1a"), "ESTRUCT": (8, "#888888"),
    "COTAS": (1, "#c00000"), "TEXTO": (7, "k"), "LUZ_BL": (2, "#b59a00"), "LUZ_RO": (1, "#d00000"), "LUZ_VE": (3, "#008a2e"),
    "LUZ_AM": (40, "#d08000"), "SECTOR": (5, "#1f5fbf"), "MASTIL": (7, "#222222"), "TABLA": (7, "k"), "AMARRE": (5, "#1f5fbf"),
    "FONDEO": (4, "#007a7a"), "INCENDIO": (1, "#d00000"), "SALVAM": (3, "#007a3a"), "RUTA": (3, "#008a2e"), "RUTA2": (6, "#8a2be2"),
    "AUX": (9, "#aaaaaa"), "SIMB": (1, "#d00000"), "ZONA": (5, "#3b78d8"),
    # servicios C5 (A3-241): un color y un tipo de linea por servicio
    "COMB_S": (30, "#b8590a"), "COMB_R": (40, "#d89a3c"), "COMB_V": (42, "#8c6a2f"), "REFR_A": (5, "#1f5fbf"), "REFR_D": (4, "#00a0b4"), "REFR_C": (140, "#6f8fd0"),
    "ESCAPE": (6, "#b0176b"), "LUB": (52, "#8a6d00"), "ACHI": (3, "#14803c"), "INCE": (1, "#d00000"), "AIRE": (8, "#7d7d7d"), "SENS": (6, "#8a2be2"), "TANQUE": (8, "#777777"), "EQUIPO": (7, "#222222"),
}
LT = {"-": "CONTINUOUS", "--": "DASHED", ":": "DOT", "-.": "DASHDOT"}
def _ls(ls): return {"-": "-", "--": "--", ":": ":", "-.": "-."}.get(ls, "-")


class Lamina:
    def __init__(self, titulo, ancho, alto):
        self.titulo, self.W, self.H = titulo, ancho, alto
        self.ops = []

    def line(self, p, q, capa="CASCO", ls="-", lw=1.0):
        self.ops.append(("line", p, q, capa, ls, lw))

    def poly(self, pts, capa="CASCO", cerrado=False, ls="-", lw=1.0, relleno=None):
        self.ops.append(("poly", list(pts), capa, cerrado, ls, lw, relleno))

    def rect(self, x0, y0, x1, y1, capa="CASCO", **kw):
        self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], capa, True, **kw)

    def circle(self, c, r, capa="CASCO", relleno=None, lw=1.0, ls="-"):
        self.ops.append(("circle", c, r, capa, relleno, lw, ls))

    def arc(self, c, r, a0, a1, capa="CASCO", lw=1.0, ls="-"):
        self.ops.append(("arc", c, r, a0, a1, capa, lw, ls))

    def text(self, p, s, h=0.12, capa="TEXTO", ha="left", va="bottom", rot=0.0, bold=False):
        self.ops.append(("text", p, s, h, capa, ha, va, rot, bold))

    def arrow(self, p, q, capa="RUTA", h=0.18, lw=1.2, ls="-"):
        self.line(p, q, capa, ls, lw)
        a = math.atan2(q[1] - p[1], q[0] - p[0]); w = 0.3
        for s in (+1, -1):
            self.line(q, (q[0] - h * math.cos(a - s * w), q[1] - h * math.sin(a - s * w)), capa, "-", lw)

    def dim(self, p, q, off, texto, capa="COTAS", h=0.11):
        """cota lineal alineada p-q desplazada 'off' m (perpendicular a la izquierda de p->q si off>0)."""
        dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy)
        if L < 1e-9: return
        ux, uy = dx / L, dy / L; nx, ny = -uy, ux
        p2 = (p[0] + nx * off, p[1] + ny * off); q2 = (q[0] + nx * off, q[1] + ny * off)
        e = 0.06 * (1 if off >= 0 else -1)
        self.line(p, (p2[0] + nx * e, p2[1] + ny * e), capa, "-", 0.6)
        self.line(q, (q2[0] + nx * e, q2[1] + ny * e), capa, "-", 0.6)
        self.line(p2, q2, capa, "-", 0.8)
        for (a, b) in ((p2, q2), (q2, p2)):
            ang = math.atan2(b[1] - a[1], b[0] - a[0]); t = 0.12
            for s in (+1, -1):
                self.line(a, (a[0] + t * math.cos(ang + s * 0.3), a[1] + t * math.sin(ang + s * 0.3)), capa, "-", 0.8)
        mx, my = (p2[0] + q2[0]) / 2 + nx * 0.03, (p2[1] + q2[1]) / 2 + ny * 0.03
        rot = math.degrees(math.atan2(dy, dx)); rot = rot if -90 < rot <= 90 else rot + 180
        self.text((mx, my), texto, h, capa, "center", "bottom", rot)

    def tabla(self, x0, y0, colw, filas, h=0.11, rowh=0.2, capa="TABLA", titulo=None):
        """tabla con esquina superior izquierda (x0, y0); la 1.a fila es encabezado; devuelve y inferior."""
        y = y0
        if titulo:
            self.text((x0, y + 0.06), titulo, h * 1.2, capa, bold=True)
        W = sum(colw)
        for i, f in enumerate(filas):
            nl = max(str(c).count("\n") + 1 for c in f); rh = rowh * nl
            self.line((x0, y), (x0 + W, y), capa, "-", 1.2 if i == 0 else 0.6)
            xx = x0
            for c, w in zip(f, colw):
                for k, ln in enumerate(str(c).split("\n")):
                    self.text((xx + 0.04, y - rowh * (k + 1) + 0.05), ln, h, capa, bold=(i == 0))
                xx += w
            y -= rh
        self.line((x0, y), (x0 + W, y), capa, "-", 1.2)
        xx = x0
        for w in colw + [0]:
            self.line((xx, y0), (xx, y), capa, "-", 0.6); xx += w
        return y

    def save(self, base, dpi=100):
        self._dxf(base + ".dxf"); self._png(base + ".png", dpi)

    def _dxf(self, path):
        doc = ezdxf.new("R2010", setup=True); doc.units = ezdxf.units.MM; msp = doc.modelspace()
        for _n in ("DASHED", "DOT", "DASHDOT"):
            if _n not in doc.linetypes: doc.linetypes.add(_n, pattern=[0.0, 5.0, -2.5] if _n != "DOT" else [0.0, 0.0, -3.0])
        for n, (aci, _) in CAPAS.items():
            doc.layers.add(n, color=aci)
        k = 1000.0
        A = ezdxf.enums.TextEntityAlignment
        for o in self.ops:
            t = o[0]
            if t == "line":
                _, p, q, capa, ls, lw = o
                at = {"layer": capa}
                if ls != "-": at["linetype"] = LT.get(ls, "DASHED")
                msp.add_line((p[0] * k, p[1] * k), (q[0] * k, q[1] * k), dxfattribs=at)
            elif t == "poly":
                _, pts, capa, cer, ls, lw, rel = o
                _at = {"layer": capa}
                if ls != "-": _at["linetype"] = LT.get(ls, "DASHED")
                msp.add_lwpolyline([(a * k, b * k) for a, b in pts], close=cer, dxfattribs=_at)
                if rel and cer:
                    h = msp.add_hatch(color=CAPAS[capa][0], dxfattribs={"layer": capa}); h.paths.add_polyline_path([(a * k, b * k) for a, b in pts], is_closed=True)
            elif t == "circle":
                _, c, r, capa, rel, lw, ls = o
                msp.add_circle((c[0] * k, c[1] * k), r * k, dxfattribs={"layer": capa})
                if rel:
                    h = msp.add_hatch(color=CAPAS[capa][0], dxfattribs={"layer": capa}); e = h.paths.add_edge_path(); e.add_arc((c[0] * k, c[1] * k), r * k, 0, 360)
            elif t == "arc":
                _, c, r, a0, a1, capa, lw, ls = o
                msp.add_arc((c[0] * k, c[1] * k), r * k, a0, a1, dxfattribs={"layer": capa})
            elif t == "text":
                _, p, s, h, capa, ha, va, rot, bold = o
                al = {("left", "bottom"): A.BOTTOM_LEFT, ("center", "bottom"): A.BOTTOM_CENTER, ("right", "bottom"): A.BOTTOM_RIGHT,
                      ("left", "center"): A.MIDDLE_LEFT, ("center", "center"): A.MIDDLE_CENTER, ("right", "center"): A.MIDDLE_RIGHT,
                      ("left", "top"): A.TOP_LEFT, ("center", "top"): A.TOP_CENTER, ("right", "top"): A.TOP_RIGHT}.get((ha, va), A.BOTTOM_LEFT)
                for i, ln in enumerate(str(s).split("\n")):
                    e = msp.add_text(ln, dxfattribs={"layer": capa, "height": h * k, "rotation": rot})
                    e.set_placement((p[0] * k, (p[1] - i * h * 1.25) * k), align=al)
        msp.add_lwpolyline([(0, 0), (self.W * k, 0), (self.W * k, self.H * k), (0, self.H * k)], close=True, dxfattribs={"layer": "TABLA"})
        doc.saveas(path)

    def _png(self, path, dpi):
        fw = 36.0; fh = fw * self.H / self.W
        fig = plt.figure(figsize=(fw, fh)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, self.W); ax.set_ylim(0, self.H); ax.set_aspect("equal"); ax.axis("off")
        ppm = fw * 72.0 / self.W
        ax.add_patch(MPoly([(0, 0), (self.W, 0), (self.W, self.H), (0, self.H)], fill=False, ec="k", lw=1.5))
        for o in self.ops:
            t = o[0]
            if t == "line":
                _, p, q, capa, ls, lw = o; ax.plot([p[0], q[0]], [p[1], q[1]], color=CAPAS[capa][1], ls=_ls(ls), lw=lw)
            elif t == "poly":
                _, pts, capa, cer, ls, lw, rel = o
                ax.add_patch(MPoly(pts, closed=cer, fill=bool(rel), fc=rel if rel else "none", ec=CAPAS[capa][1], lw=lw, ls=_ls(ls)))
            elif t == "circle":
                _, c, r, capa, rel, lw, ls = o; ax.add_patch(MCirc(c, r, fill=bool(rel), fc=rel if rel else "none", ec=CAPAS[capa][1], lw=lw, ls=_ls(ls)))
            elif t == "arc":
                _, c, r, a0, a1, capa, lw, ls = o; ax.add_patch(MArc(c, 2 * r, 2 * r, theta1=a0, theta2=a1, ec=CAPAS[capa][1], lw=lw))
            elif t == "text":
                _, p, s, h, capa, ha, va, rot, bold = o
                ax.text(p[0], p[1], s, fontsize=max(4.0, h * ppm * 0.85), color=CAPAS[capa][1], ha=ha, va=va, rotation=rot, rotation_mode="anchor",
                        fontweight="bold" if bold else "normal", linespacing=1.15)
        fig.savefig(path, dpi=dpi); plt.close(fig)


# ----------------------------------------------------------------------------------------------------------------
# Simbolos simplificados (ISO 10628-2 / ISO 14617 / ISO 15083 aproximados) [NV: simbologia de catedra no disponible]
# Todos dibujados en una caja de ~0.2 m (s = tamano) alrededor del punto c; devuelven None.
def sim_valvula(L, c, capa, s=0.09, tipo="globo", rot=0.0):
    if capa in ("globo", "bola", "cierre_rapido", "fondo", "mariposa", "retencion", "3vias", "cuadrada"):      # llamada abreviada (L, c, tipo, s): color neutro
        capa, tipo = "EQUIPO", capa
    """tipo: globo/aislacion = dos triangulos opuestos (mariposa de corazon); bola = igual + circulo; cierre_rapido = igual + rombo/volante;
    retencion = triangulo + barra; 3vias = tres triangulos; macho/fondo = igual + trazo de vastago."""
    x, y = c; ca, sa = math.cos(rot), math.sin(rot)
    def T(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    if tipo in ("globo", "bola", "cierre_rapido", "fondo", "mariposa"):
        L.poly([T(-s, -s * 0.6), T(0, 0), T(-s, s * 0.6)], capa, True, lw=1.0); L.poly([T(s, -s * 0.6), T(0, 0), T(s, s * 0.6)], capa, True, lw=1.0)
        if tipo == "bola": L.circle(c, s * 0.38, capa, lw=1.0)
        if tipo == "cierre_rapido": L.line(T(0, 0), T(0, s * 1.3), capa, lw=1.0); L.poly([T(-s * 0.5, s * 1.3), T(s * 0.5, s * 1.3), T(0, s * 1.9)], capa, True, lw=1.0)
        if tipo == "fondo": L.line(T(0, 0), T(0, s * 1.5), capa, lw=1.0); L.line(T(-s * 0.4, s * 1.5), T(s * 0.4, s * 1.5), capa, lw=1.4)
        if tipo == "mariposa": L.line(T(0, -s * 0.8), T(0, s * 0.8), capa, lw=1.6)
    elif tipo == "retencion":
        L.poly([T(-s, -s * 0.6), T(s, 0), T(-s, s * 0.6)], capa, True, lw=1.0); L.line(T(s, -s * 0.7), T(s, s * 0.7), capa, lw=1.6)
    elif tipo == "3vias":
        L.poly([T(-s, -s * 0.6), T(0, 0), T(-s, s * 0.6)], capa, True, lw=1.0); L.poly([T(s, -s * 0.6), T(0, 0), T(s, s * 0.6)], capa, True, lw=1.0)
        L.poly([T(-s * 0.6, -s), T(0, 0), T(s * 0.6, -s)], capa, True, lw=1.0)
    elif tipo == "cuadrada":
        L.rect(x - s, y - s, x + s, y + s, capa, lw=1.0)

def sim_bomba(L, c, capa, r=0.11, motor="E", rot=0.0):
    """circulo con triangulo de descarga (ISO 14617-2 simplificado); motor: E electrica 'M', P toma de fuerza 'P', M manual 'H'."""
    L.circle(c, r, capa, lw=1.2)
    x, y = c
    L.poly([(x - r * 0.55, y + r * 0.45), (x + r * 0.85, y), (x - r * 0.55, y - r * 0.45)], capa, True, lw=1.0)
    L.text((x, y - r * 1.15), motor, r * 0.9, capa, "center", "top")

def sim_filtro(L, c, capa, s=0.1):
    L.rect(c[0] - s, c[1] - s * 0.8, c[0] + s, c[1] + s * 0.8, capa, lw=1.0); L.line((c[0] - s, c[1] + s * 0.8), (c[0] + s, c[1] - s * 0.8), capa, ls="--", lw=0.9)

def sim_tanque(L, p0, p1, capa, rel=None, lw=1.2):
    L.rect(p0[0], p0[1], p1[0], p1[1], capa, lw=lw, relleno=rel)

def sim_manguera(L, p, q, capa, lw=1.1):
    n = 6; dx, dy = (q[0] - p[0]) / n, (q[1] - p[1]) / n; pts = [p]
    for i in range(1, n): pts.append((p[0] + dx * i + (0.03 if i % 2 else -0.03) * (-dy and 0 or 1) * 0, p[1] + dy * i + (0.03 if i % 2 else -0.03)))
    pts.append(q); L.poly(pts, capa, False, lw=lw)

def sim_hx(L, c, capa, s=0.12):
    L.circle(c, s, capa, lw=1.1); L.poly([(c[0] - s * 0.9, c[1]), (c[0] - s * 0.4, c[1] + s * 0.5), (c[0] + s * 0.4, c[1] - s * 0.5), (c[0] + s * 0.9, c[1])], capa, False, lw=1.0)

def sim_manometro(L, c, capa, r=0.06):
    L.circle(c, r, capa, lw=1.0); L.line((c[0], c[1] - r * 0.1), (c[0] + r * 0.6, c[1] + r * 0.6), capa, lw=1.0)

def sim_hidrante(L, c, capa, s=0.1):
    L.circle(c, s, capa, lw=1.2); L.line((c[0] - s, c[1]), (c[0] + s, c[1]), capa, lw=1.0); L.line((c[0], c[1] - s), (c[0], c[1] + s), capa, lw=1.0)

def sim_cajon(L, c, capa, s=0.12):
    """cajon de mar: caja con rejilla (lineas diagonales)"""
    L.rect(c[0] - s, c[1] - s * 0.8, c[0] + s, c[1] + s * 0.8, capa, lw=1.3)
    for k in (-0.6, 0.0, 0.6): L.line((c[0] + k * s - s * 0.3, c[1] - s * 0.8), (c[0] + k * s + s * 0.3, c[1] - s * 1.2), capa, lw=0.9)

def sim_descarga(L, c, capa, s=0.1):
    L.poly([(c[0], c[1] + s * 0.7), (c[0] + s, c[1]), (c[0], c[1] - s * 0.7)], capa, True, lw=1.2)

def sim_sensor(L, c, capa, s=0.07, txt="L"):
    L.circle(c, s, capa, lw=1.0); L.text(c, txt, s * 1.2, capa, "center", "center")
