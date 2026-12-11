"""c5_planos.py - A3 (C5): los 4 planos de sistemas auxiliares (DXF + PNG) en salida_c5/.
  C5_01_combustible, C5_02_refrigeracion, C5_03_lubricacion, C5_04_achique_lastre_incendio
Cada plano: planta + perfil de E1-E3 (rutas REALES de c5_modelo.py, mismas que se verificaron contra interferencias), esquema funcional
(almacenamiento -> distribucion -> descargas, flechas de flujo), un color y un tipo de linea por servicio, lista de simbolos con caracteristicas
(material, diametro, tipo de valvula, caudal, presion) y notas de instalacion.
Simbologia: ISO 10628-2 / ISO 14617 SIMPLIFICADA [NV: simbologia de catedra no disponible]. Normas faltantes (Ord. 1/20, 3/05, 8/99, MARPOL, ABS Parte 4): [NV].
Estado: C5 v3 CONVENCIONAL (decision de Ana; A3-245...256 con A4-243...248): PROPUESTA de A3 pendiente de ratificacion de A4 en lo que cambia (L_X/F_X sobre el escape, BI2 en y 0,45-0,90, waterlift a |y| 1,06); decide Ana: altura de boca, margen 15 %.  Sin regresiones (R2 n/a).
Reproducir: cd calculos/agente3 && python3 c5_planos.py
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import c5_modelo as M
import c5_dib as D
from c5_dib import Lamina

OUT = os.path.join(HERE, "salida_c5")
W_, H_ = 34.0, 25.6
SC = 1.30                      # unidades de lamina por metro de buque
XP, YPC, ZP0 = 2.0 + 0.3 * SC, 17.7, 7.3     # origen de la planta (x=0), crujia de la planta, linea base del perfil
NV = "[NV: simbologia de catedra no disponible]"
FECHA = "2026-12-11 (v3 convencional)"

def P(x, y): return (XP + SC * x, YPC - SC * y)       # planta: proa a la derecha, estribor (y+) hacia abajo
def Q(x, z): return (XP + SC * x, ZP0 + SC * z)       # perfil

ESP = [("E1 servo", 0.0, 2.0), ("E2 aux/combustible", 2.0, 5.5), ("E3 maquinas", 5.5, 10.0), ("E4 aloj.", 10.0, 14.0)]
BHS = [("BH1", 2.0), ("BH2", 5.5), ("BH3", 10.0), ("BH4", 14.0)]
XMAX = 14.3

def casco(L, plano_label):
    xs = [i * 0.25 for i in range(0, int(XMAX / 0.25) + 1)]
    for s in (1, -1):
        L.poly([P(x, s * M.hy(x, min(M.zd(x), 2.4))) for x in xs], "CASCO", False, lw=1.6)
        L.poly([P(x, s * M.hy(x, 0.95)) for x in xs], "ESTRUCT", False, ls="--", lw=0.7)
    L.line(P(0, -M.hy(0, 2.4)), P(0, M.hy(0, 2.4)), "CASCO", lw=1.6)
    L.line(P(0, 0), P(XMAX, 0), "AUX", "-.", 0.6)
    L.poly([Q(x, M.zd(x)) for x in xs], "CASCO", False, lw=1.6)
    L.poly([Q(x, max(0.0, M.z_fondo(x, 0.0))) for x in xs], "CASCO", False, lw=1.6)
    L.line(Q(0, M.z_fondo(0, 0)), Q(0, M.zd(0)), "CASCO", lw=1.6)
    L.line(Q(0, 0.98), Q(XMAX, 0.98), "COTAS", "-.", 0.7); L.text(Q(0.15, 1.02), "flotacion T 0,98 (C1: 0,974)", 0.12, "COTAS")
    for nm, xb in BHS:
        L.line(P(xb, -M.hy(xb, 2.3)), P(xb, M.hy(xb, 2.3)), "ESTRUCT", lw=2.0); L.line(Q(xb, max(0.0, M.z_fondo(xb, 0))), Q(xb, M.zd(xb)), "ESTRUCT", lw=2.0)
        L.text(P(xb, -3.25), nm, 0.17, "ESTRUCT", "center"); L.text(Q(xb, M.zd(xb) + 0.08), nm, 0.15, "ESTRUCT", "center")
    for nm, a, b in ESP:
        L.text(P((a + min(b, XMAX)) / 2, 3.35), nm, 0.18, "TEXTO", "center", "top"); L.dim(P(a, 3.6), P(min(b, XMAX), 3.6), -0.0, "", "COTAS") if False else None
    L.text(P(0.1, -3.55), "PLANTA (z = cubierta; piso de maquinas) - proa a la derecha, estribor abajo", 0.2, "TEXTO", bold=True)
    L.text(Q(0.1, 3.45), "PERFIL LONGITUDINAL en el eje (proyeccion de las tuberias de ambas bandas)", 0.2, "TEXTO", bold=True)
    for xr in range(0, 15, 2):
        L.line(P(xr, 3.15), P(xr, 3.28), "COTAS", lw=0.7); L.text(P(xr, 3.30), str(xr), 0.13, "COTAS", "center")
    L.text(P(14.35, 3.30), "x [m]", 0.13, "COTAS")

def caja(L, nm, b, capa="EQUIPO", rel=None, lab=None, h=0.14, perfil=True):
    x0, x1, y0, y1, z0, z1 = b
    L.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], capa, True, lw=0.9, relleno=rel)
    if perfil: L.poly([Q(x0, z0), Q(x1, z0), Q(x1, z1), Q(x0, z1)], capa, True, lw=0.9, relleno=rel)
    if lab:
        c = P((x0 + x1) / 2, (y0 + y1) / 2); L.text(c, lab, h, capa, "center", "center")

def equipo_base(L, ids=("ME_E", "ME_B", "TF_E", "TF_B", "TAB", "BAT_E", "BAT_B", "SERVO_E", "SERVO_B", "TAC_L", "TAC_S", "TSL"), cl=None):
    rot = {"ME_E": "MOTOR E\nD16 MH+ZF", "ME_B": "MOTOR B\nD16 MH+ZF", "TF_E": "TF-E 2 157 L", "TF_B": "TF-B 2 157 L", "TAB": "TAB", "BAT_E": "BAT-E", "BAT_B": "BAT-B",
           "SERVO_E": "SERVO E", "SERVO_B": "SERVO B", "TAC_L": "TAC-L\naceite limpio", "TAC_S": "TAC-S\naceite usado", "TSL": "TSL"}
    for i in ids:
        b = M.OBS[i]; b = (b[0], min(b[1], XMAX), max(-2.32, b[2]), min(2.32, b[3]), b[4], b[5])
        capa = "TANQUE" if i.startswith(("TF", "TAC", "TSL")) else "EQUIPO"
        caja(L, i, b, capa, None, rot.get(i), 0.13)
    # escotillas/columnas de escala como referencia
    for i in ("COL_ESC_AUX", "COL_ESC_AUX2", "COL_ESC_E3", "COL_ESC_POP", "COL_ESC_SM"):
        b = M.OBS[i]; L.poly([P(b[0], b[2]), P(b[1], b[2]), P(b[1], b[3]), P(b[0], b[3])], "AUX", True, ls=":", lw=0.7)
        L.text(P((b[0] + b[1]) / 2, 0), i.replace("COL_", ""), 0.1, "AUX", "center", "center")
    for s in (1, -1):
        b = M.OBS["TUNEL_" + ("E" if s > 0 else "B")]; L.poly([P(b[0], b[2]), P(b[1], b[2]), P(b[1], b[3]), P(b[0], b[3])], "AUX", True, ls="--", lw=0.7)
        L.line(P(1.3, s * 1.1), P(6.5, s * 1.1), "AUX", "-.", 0.8)
    L.text(P(1.5, 1.35), "tunel + linea de eje", 0.1, "AUX")

def comp_box(L, ids, capa, textos=None):
    for k in ids:
        c = M.COMP[k]; caja(L, k, c["box"], capa, None, (textos or {}).get(k, k), 0.11)

def tubo(L, pid, capa, ls, lw, vista="ambas", flechas=1):
    t = M.PIPES[pid]; pts = t["pts"]
    if vista in ("ambas", "planta"): L.poly([P(p[0], p[1]) for p in pts], capa, False, ls=ls, lw=lw)
    if vista in ("ambas", "perfil"): L.poly([Q(p[0], p[2]) for p in pts], capa, False, ls=ls, lw=lw)
    return t

def flecha_pipe(L, pid, capa, vista="planta", frac=0.5, inv=False):
    pts = M.PIPES[pid]["pts"]; f = (lambda p: P(p[0], p[1])) if vista == "planta" else (lambda p: Q(p[0], p[2]))
    seg = [(f(a), f(b)) for a, b in zip(pts, pts[1:])]
    lens = [math.dist(a, b) for a, b in seg]; i = max(range(len(seg)), key=lambda k: lens[k]) if frac is None else None
    if frac is not None:
        tot = sum(lens); acc = 0.0; tgt = frac * tot; i = 0
        for k, l in enumerate(lens):
            if acc + l >= tgt: i = k; break
            acc += l
    a, b = seg[i]
    if lens[i] < 0.25: return
    u = ((b[0] - a[0]) / lens[i], (b[1] - a[1]) / lens[i]); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if inv: u = (-u[0], -u[1])
    L.arrow((m[0] - u[0] * 0.18, m[1] - u[1] * 0.18), (m[0] + u[0] * 0.18, m[1] + u[1] * 0.18), capa, 0.14, 1.4)

def sim(L, tipo, pos, capa, tag, lado=1, vista="ambas", **kw):
    """pos = (x, y, z) del buque; dibuja el simbolo en planta y/o perfil con su etiqueta"""
    x, y, z = pos
    for v, c in (("planta", P(x, y)), ("perfil", Q(x, z))):
        if vista != "ambas" and vista != v: continue
        if tipo == "bomba": D.sim_bomba(L, c, capa, 0.11, kw.get("m", "E"))
        elif tipo == "filtro": D.sim_filtro(L, c, capa, 0.1)
        elif tipo == "hx": D.sim_hx(L, c, capa, 0.12)
        elif tipo == "cajon": D.sim_cajon(L, c, capa, 0.11)
        elif tipo == "descarga": D.sim_descarga(L, c, capa, 0.11)
        elif tipo == "hidrante": D.sim_hidrante(L, c, capa, 0.1)
        elif tipo == "sensor": D.sim_sensor(L, c, capa, 0.07, kw.get("t", "L"))
        elif tipo == "manometro": D.sim_manometro(L, c, capa, 0.07)
        else: D.sim_valvula(L, c, capa, 0.08, tipo)
        L.text((c[0] + 0.0, c[1] + (0.17 if v == "planta" else -0.19)), tag, 0.12, "TEXTO", "center", "bottom" if v == "planta" else "top")

def escape_dib(L, etiquetas=True):
    """escape humedo DN250 (A4-240/246, A3-243/245): planta + perfil, mezclador, waterlift en E1, cuello de ganso z 2,90 (v3: |y| 1,00, z 2,00)"""
    for n in ("E", "B"):
        t = M.PIPES["E_ESC_" + n]; pts = t["pts"]; s_ = 1 if n == "E" else -1
        L.poly([P(p[0], p[1]) for p in pts], "ESCAPE", False, ls="-", lw=3.2)
        L.poly([Q(p[0], p[2]) for p in pts], "ESCAPE", False, ls="-", lw=3.2)
        b = M.COMP["WL_" + n]["box"]; caja(L, "WL_" + n, b, "ESCAPE", "#f1c9ec", None)
        L.text(P((b[0] + b[1]) / 2, s_ * 0.98), "WL-" + n, 0.11, "ESCAPE", "center", "center")
        sim(L, "bola", (6.50, s_ * 1.00, 2.04), "ESCAPE", f"MZ-{n}", vista="ambas")
        sim(L, "manometro", (5.50, s_ * 1.00, 2.04), "ESCAPE", f"TSH/FSL-{n}", vista="ambas")
        sim(L, "retencion", (0.02, s_ * 1.00, 2.80), "ESCAPE", f"AR-{n}", vista="perfil")
        D.sim_descarga(L, P(0.02, s_ * 1.00), "ESCAPE", 0.09)
        flecha_pipe(L, "E_ESC_" + n, "ESCAPE", "planta", 0.40, inv=True)
        L.line(P(7.0, s_ * 0.46), P(6.5, s_ * 1.00), "ESCAPE", "--", 1.2)
    for k in ("E_BI1",):
        t = M.PIPES[k]
        L.poly([P(p[0], p[1]) for p in t["pts"]], "ESCAPE", False, ls="-", lw=1.6); L.poly([Q(p[0], p[2]) for p in t["pts"]], "ESCAPE", False, ls="-", lw=1.6)
    if etiquetas:
        L.text(P(3.3, 1.45), "ESCAPE HUMEDO DN250 E (DI 254, OD 0,30) |y| 1,00 z 2,00", 0.11, "ESCAPE", "center", "center")
        L.text(P(3.3, -1.45), "ESCAPE HUMEDO DN250 B (DI 254, OD 0,30) |y| 1,00 z 2,00", 0.11, "ESCAPE", "center", "center")
        L.text(Q(0.2, 3.02), "cuello de ganso z 2,90 (boca x 0,02, |y| 1,00): 0,89 m sobre la flotacion final de averia (2,01); WL = waterlift", 0.11, "ESCAPE")
        L.text(Q(0.7, 2.75), "escape DN250: z 2,00-2,07 (pend. 0,01 a popa), tramo bajo ESC_MOT desmontable", 0.1, "ESCAPE")

CANALETAS = [(2.30, 7.00, 2.28, 2.62, "zona de embarco de popa"), (10.15, 10.95, 2.28, 2.62, "puerta lateral S_LAT_E"), (1.85, 2.05, -2.05, 2.62, "cruce de popa BI1 -> H3")]
def canaletas(L):
    """canaletas/protecciones del colector de cubierta (A4-239/245; A3-243/245): v3 sin la subida de BA1/BA2; CAN-3 = cruce de popa de BI1 a H3"""
    for x0, x1, y0, y1, txt in CANALETAS:
        L.poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], "INCE", True, lw=1.3, relleno="#f4b9b9")
        L.poly([Q(x0, 2.46), Q(x1, 2.46), Q(x1, 2.70), Q(x0, 2.70)], "INCE", True, lw=1.3, relleno="#f4b9b9")
    L.text(P(4.65, 2.00), "CAN-1: canaleta rasante con tapa y rampa\n(banda de embarco de popa x 2,3-7,0)", 0.1, "INCE", "center")
    L.text(P(10.55, 3.30), "CAN-2: puerta S_LAT_E\n(umbral 0,484 m)", 0.1, "INCE", "center")
    L.text(P(3.1, -2.75), "CAN-3: cruce de popa\nBI1 -> H3 (x 1,85-2,05)", 0.1, "INCE", "center")

def marco(L, titulo, n, sub):
    L.rect(0.3, 0.3, W_ - 0.3, H_ - 0.3, "TABLA", lw=2.0)
    L.text((0.7, H_ - 0.85), titulo, 0.42, "TEXTO", bold=True)
    L.text((0.7, H_ - 1.35), sub, 0.2, "TEXTO")
    L.text((0.7, H_ - 1.7), "Lancha de practicos 21 m (2 x Volvo D16 MH 551 kW + ZF 2050 A; 8 practicos + 3 tripulantes) - C5 Sistemas auxiliares - A3 (v3 convencional: A3-245...256 / A4-243...252; propuesta, ratifica A4; waterlift y motobombas = base de pesos) - " + FECHA, 0.15, "TEXTO")
    L.text((0.7, H_ - 2.0), "Unidades: m, mm (DN = diametro nominal), kPa, m3/h. Ejes: x desde el espejo (+proa), y + estribor, z desde la linea base. Simbologia ISO 10628-2/14617 simplificada " + NV, 0.15, "TEXTO")
    # bloque de titulo
    L.rect(0.3, 0.3, W_ - 0.3, 1.5, "TABLA", lw=1.5)
    L.text((0.6, 1.0), f"PLANO C5-{n:02d}/04  {titulo}", 0.3, "TEXTO", bold=True)
    L.text((0.6, 0.5), "Dibujo: Agente 3 (calculos/agente3/c5_planos.py). Estado: C5 v3 convencional, propuesta de A3 (ver decisiones A3-245...256). Posiciones de tomas/PTO/conexiones del D16 y ZF: [NV: ficha del fabricante]. Cotas en m salvo indicacion.", 0.14, "TEXTO")
    # barra de escala
    x0 = W_ - 8.5
    L.line((x0, 0.75), (x0 + 5 * SC, 0.75), "TEXTO", lw=2.0)
    for k in range(6): L.line((x0 + k * SC, 0.7), (x0 + k * SC, 0.85), "TEXTO", lw=1.0)
    L.text((x0, 0.9), "escala grafica: 0 - 5 m (1 m de buque = %.2f u de lamina; en A0 (1,19 m de ancho) ~1:%d)" % (SC, round(W_ / SC * 1.0 * 0 + (W_ / 1.19) / SC)), 0.13, "TEXTO")

def notas(L, x0, y0, lineas, titulo="NOTAS DE INSTALACION", h=0.15, ancho=19.0):
    L.text((x0, y0), titulo, 0.2, "TEXTO", bold=True)
    y = y0 - 0.32
    for ln in lineas:
        # corte simple de lineas largas
        palabras = ln.split(" "); cur = ""
        for w in palabras:
            if len(cur) + len(w) + 1 > int(ancho / (h * 0.55)): L.text((x0, y), cur, h, "TEXTO"); y -= h * 1.35; cur = "     " + w
            else: cur = (cur + " " + w) if cur else w
        L.text((x0, y), cur, h, "TEXTO"); y -= h * 1.5
    return y

def leyenda_lineas(L, x0, y0, items):
    L.text((x0, y0), "SERVICIO / LINEA (color + tipo)", 0.17, "TEXTO", bold=True)
    for k, (capa, ls, lw, txt) in enumerate(items):
        yy = y0 - 0.3 - k * 0.3
        L.line((x0, yy + 0.06), (x0 + 1.4, yy + 0.06), capa, ls, lw); L.text((x0 + 1.55, yy), txt, 0.13, "TEXTO")

def tabla_simbolos(L, x0, y0, filas, colw=(0.9, 3.3, 2.0, 1.2, 1.3, 1.3, 1.9), h=0.105, titulo="LISTA DE SIMBOLOS Y CARACTERISTICAS"):
    enc = ["Tag", "Descripcion / simbolo", "Material", "DN/OD [mm]", "Valvula/tipo", "Caudal", "Presion/ref."]
    return L.tabla(x0, y0, list(colw), [enc] + filas, h=h, rowh=0.2, titulo=titulo)

# ------------------------------------------------------------------------------------------------------------------
def plano1():
    L = Lamina("C5-01 combustible", W_, H_); marco(L, "COMBUSTIBLE", 1, "Almacenamiento (2 tanques TF) - suministro con selector - motores - retorno - llenado / venteo / sondeo - trasiego")
    casco(L, ""); equipo_base(L, ("ME_E", "ME_B", "TF_E", "TF_B", "TAB", "BAT_E", "BAT_B", "SERVO_E", "SERVO_B", "TAC_L", "TAC_S"))
    comp_box(L, ("PF_E", "PF_B", "SEL_E", "SEL_B", "BT"), "COMB_S", {"PF_E": "PF-E", "PF_B": "PF-B", "SEL_E": "SEL-E", "SEL_B": "SEL-B", "BT": "BT"})
    E = {"F_S_E": ("COMB_S", "-", 2.0), "F_S_B": ("COMB_S", "-", 2.0), "F_S2_E": ("COMB_S", "-", 2.0), "F_S2_B": ("COMB_S", "-", 2.0), "F_R_E": ("COMB_R", "--", 1.8), "F_R_B": ("COMB_R", "--", 1.8),
         "F_X_S": ("COMB_S", "-.", 1.5), "F_X_R": ("COMB_R", "-.", 1.5), "F_T": ("COMB_S", ":", 1.8), "F_LL_E": ("COMB_V", "-.", 1.6), "F_LL_B": ("COMB_V", "-.", 1.6), "F_V_E": ("COMB_V", ":", 1.6), "F_V_B": ("COMB_V", ":", 1.6)}
    for k, (c, ls, lw) in E.items(): tubo(L, k, c, ls, lw)
    for k in ("F_S_E", "F_S_B", "F_S2_E", "F_S2_B"): flecha_pipe(L, k, "COMB_S", "planta", 0.5)
    for k in ("F_R_E", "F_R_B"): flecha_pipe(L, k, "COMB_R", "planta", 0.5)
    for k in ("F_LL_E", "F_LL_B"): flecha_pipe(L, k, "COMB_V", "perfil", 0.5)
    for k in ("F_V_E", "F_V_B"): flecha_pipe(L, k, "COMB_V", "perfil", 0.4)
    for s, n in ((1, "E"), (-1, "B")):
        sim(L, "cierre_rapido", (4.75, s * 2.10, 1.95), "COMB_S", f"VCR-S{n}", vista="ambas")
        sim(L, "cierre_rapido", (4.45, s * 1.92, 2.00), "COMB_R", f"VCR-R{n}", vista="planta")
        sim(L, "filtro", (5.33, s * 2.10, 1.18), "COMB_S", f"PF-{n}", vista="ambas")
        sim(L, "bola", (3.5, s * 1.95, 2.5), "COMB_V", f"VL-{n}", vista="perfil")
        sim(L, "sensor", (3.0, s * 2.40, 1.50), "SENS", f"LT-{n}", vista="planta", t="L")
        D.sim_descarga(L, P(3.5, s * 1.95), "COMB_V", 0.07)
    sim(L, "bola", (4.63, 0.0, 2.26), "COMB_S", "VX-S", vista="ambas"); sim(L, "bola", (4.38, 0.0, 2.26), "COMB_R", "VX-R", vista="ambas")
    sim(L, "bomba", (4.43, -1.66, 1.30), "COMB_S", "BT", vista="planta", m="E")
    escape_dib(L)
    L.text(P(3.5, 2.7), "boca de llenado\nz 2,935 (brazola 0,45)", 0.1, "COMB_V", "center"); L.text(P(4.4, 2.55), "venteo DN65\nz 3,077", 0.1, "COMB_V", "left")
    L.text(Q(3.0, 3.25), "LLENADO DN50 x2 (A3-134)  x 3,50  |y| 1,95", 0.12, "COMB_V"); L.text(Q(4.5, 3.25), "VENTEO DN65 x2  x 4,20  |y| 1,95", 0.12, "COMB_V")
    L.text(P(6.5, 2.5), "F_S2/F_R: pasamamparos BH2 DN20 (4)", 0.11, "COMB_S"); L.text(P(6.3, -2.2), "flexibles aprobados 1,0 m x 4 al motor", 0.11, "COMB_S")
    # ---- esquema funcional (derecha)
    xs0, ys0 = 22.0, 23.7
    L.text((xs0, ys0 + 0.4), "ESQUEMA FUNCIONAL - COMBUSTIBLE (por banda; la otra banda es simetrica)", 0.2, "TEXTO", bold=True)
    L.rect(xs0, 19.2, xs0 + 2.6, 22.6, "TANQUE", lw=1.5); L.text((xs0 + 1.3, 22.2), "TF-E / TF-B\n2 157 L brutos\n2 080 L utiles\n(tanque unico,\nsin diario)", 0.14, "TEXTO", "center", "top")
    L.text((xs0 + 0.1, 19.3), "sondeo Ø25 / LT", 0.1, "COMB_V")
    D.sim_valvula(L, (xs0 + 3.3, 21.5), "COMB_S", 0.1, "cierre_rapido"); L.text((xs0 + 3.3, 21.0), "VCR-S", 0.12, "TEXTO", "center", "top")
    L.arrow((xs0 + 2.6, 21.5), (xs0 + 3.2, 21.5), "COMB_S", 0.14, 1.6); L.line((xs0 + 3.4, 21.5), (xs0 + 4.3, 21.5), "COMB_S", lw=2.0)
    D.sim_valvula(L, (xs0 + 4.6, 21.5), "3vias", 0.1); L.text((xs0 + 4.6, 22.0), "SEL (3 vias)", 0.12, "TEXTO", "center")
    L.line((xs0 + 4.8, 21.5), (xs0 + 5.4, 21.5), "COMB_S", lw=2.0); D.sim_filtro(L, (xs0 + 5.75, 21.5), "COMB_S", 0.17); L.text((xs0 + 5.75, 21.95), "PF duplex\n10-30 um", 0.12, "TEXTO", "center")
    L.arrow((xs0 + 5.95, 21.5), (xs0 + 7.2, 21.5), "COMB_S", 0.14, 1.6)
    L.rect(xs0 + 7.3, 19.4, xs0 + 9.8, 22.8, "EQUIPO", lw=1.5); L.text((xs0 + 8.55, 22.3), "MOTOR D16 MH\nbomba de\nalimentacion\n(propia)", 0.14, "TEXTO", "center", "top")
    D.sim_manguera(L, (xs0 + 6.3, 21.5), (xs0 + 7.3, 21.5), "COMB_S"); L.text((xs0 + 6.3, 21.0), "flexible 1,0 m", 0.1, "TEXTO")
    # retorno
    L.line((xs0 + 7.3, 20.0), (xs0 + 3.2, 20.0), "COMB_R", "--", 1.8); L.arrow((xs0 + 6.2, 20.0), (xs0 + 5.4, 20.0), "COMB_R", 0.14, 1.6)
    D.sim_valvula(L, (xs0 + 4.6, 20.0), "3vias", 0.1); L.text((xs0 + 4.6, 19.5), "SEL-R", 0.12, "TEXTO", "center", "top")
    D.sim_valvula(L, (xs0 + 3.3, 20.0), "cierre_rapido", 0.1); L.text((xs0 + 3.3, 19.5), "VCR-R", 0.12, "TEXTO", "center", "top")
    L.arrow((xs0 + 3.2, 20.0), (xs0 + 2.6, 20.0), "COMB_R", 0.14, 1.6)
    L.text((xs0 + 4.0, 20.25), "retorno ~405 kg/h/motor: +5,6 kW", 0.1, "TEXTO")
    # alimentacion cruzada
    L.line((xs0 + 4.6, 21.5), (xs0 + 4.6, 18.6), "COMB_S", "-.", 1.5); D.sim_valvula(L, (xs0 + 4.6, 18.9), "bola", 0.1); L.text((xs0 + 4.8, 18.8), "VX (cerrada: alim. cruzada\nsolo en emergencia)", 0.1, "TEXTO")
    # trasiego
    L.rect(xs0, 15.6, xs0 + 2.6, 17.9, "TANQUE", lw=1.5); L.text((xs0 + 1.3, 17.6), "TF otra banda", 0.14, "TEXTO", "center", "top")
    L.line((xs0 + 2.6, 16.7), (xs0 + 3.6, 16.7), "COMB_S", ":", 1.8); D.sim_bomba(L, (xs0 + 4.0, 16.7), "COMB_S", 0.2, "E"); L.text((xs0 + 4.0, 16.3), "BT 24 V\n30 L/min", 0.12, "TEXTO", "center", "top")
    L.arrow((xs0 + 4.2, 16.7), (xs0 + 5.4, 16.7), "COMB_S", 0.14, 1.6); L.text((xs0 + 5.5, 16.6), "-> a cruce de suministro (VX)\n(trasiego entre tanques: HSC 10.4.2: valvulas\npropias, sin conexion a lastre)", 0.1, "TEXTO")
    # llenado / venteo
    L.text((xs0, 15.25), "LLENADO: cubierta (brazola 0,45) -> DN50 + retencion -> TF ; REBOSE/VENTEO: DN65 -> gooseneck z 3,077 (brazola 0,6)", 0.1, "COMB_V")
    D.sim_descarga(L, (xs0 + 0.1, 14.95), "COMB_V", 0.08); L.text((xs0 + 0.3, 14.85), "bocas de cubierta: tapon roscado, drenaje a cubierta", 0.1, "TEXTO")
    leyenda_lineas(L, xs0, 14.3, [("COMB_S", "-", 2.0, "suministro (Ø22x2 inox 316L)"), ("COMB_R", "--", 1.8, "retorno (Ø22x2)"), ("COMB_S", "-.", 1.5, "cruce suministro / retorno (cerrado)"),
                                  ("COMB_S", ":", 1.8, "trasiego Ø28x1,5 / BT"), ("COMB_V", "-.", 1.6, "llenado DN50 Al"), ("COMB_V", ":", 1.6, "venteo / rebose DN65 Al")])
    f = [["VCR-S/R", "4 valvulas de cierre rapido a cable\ndesde cubierta (2 por tanque, HSC 7.5.3)", "bronce / inox", "20", "cierre rapido\n(NC, cable)", "300-900 L/h", "PN 10"],
         ["SEL-E/B", "selectores 3 vias suministro +\nretorno acoplados por banda", "bronce 3 vias", "20", "3 vias L-port", "--", "PN 10"],
         ["PF-E/B", "prefiltro/separador duplex\n10-30 um, drenaje", "Al + vaso\ntransparente", "20", "conmutable", "900 L/h", "dp 5 / 20 kPa"],
         ["VX-S/R", "cruce de suministro y retorno\n(alim. cruzada, normalmente cerrada)", "inox 316L", "20", "bola 1/4 v.", "--", "PN 10"],
         ["BT", "bomba de trasiego 24 V\n(30 L/min) + filtro", "bronce/inox", "25", "autocebante", "1,8 m3/h", "100-200 kPa"],
         ["F_S/F_R", "tubos suministro/retorno\n(22,7 m de Ø22 + 1,1 m Ø28)", "inox 316L Ø22x2", "20", "--", "v 0,33-0,98 m/s", "ISO 7840 [NV]"],
         ["FLEX", "4 flexibles aprobados\n(resist. al fuego) x 1,0 m", "acero-trenzado", "20", "--", "--", "ISO 7840 [NV]"],
         ["F_LL", "llenado x2 con retencion\n(boca z 2,935, brazola 0,45)", "Al 5083", "50 (Ø57x3)", "retencion", "250 L/min", "rebose 13-18 kPa"],
         ["F_V", "venteo/rebose x2 gooseneck\nz 3,077 (brazola 0,6), tela cortallama", "Al 5083", "65 (Ø76x3)", "--", "250 L/min", "1,59 m c.gasoil"],
         ["LT-E/B", "transmisor de nivel + alarma 95 %\n+ sondeo Ø25 (varilla)", "inox", "25", "--", "--", "24 V"],
         ["BANDEJA", "bandeja de goteo bajo PF y VCR,\nbolsillo de recoleccion", "Al 3 mm", "--", "--", "--", "--"]]
    yb = tabla_simbolos(L, xs0 - 0.2, 11.9, f, colw=(1.0, 3.5, 1.8, 1.2, 1.5, 1.3, 1.5))
    notas(L, 0.7, 6.4, [
        "1. Tubos de combustible en acero inox 316L Ø22x2 (retorno igual), soldados / racores de doble virola; ninguna union roscada conica dentro de la sala de maquinas. Uniones a motor por flexibles aprobados (resistentes al fuego) de 1,0 m [ISO 7840: NV].",
        "2. Valvulas de cierre rapido en el tanque (HSC 7.5.3), mando por cable a cubierta fuera del espacio de maquinas (caja de mandos), una por linea; sin tanque diario porque el tanque alimenta directo con 4 VCR (A3-233).",
        "3. Ninguna tuberia de combustible pasa sobre baterias ni tableros: los cruces F_X (z 2,26) pasan por el techo de E2 sobre el pasillo y sobre el escape; separacion minima entre tuberias 0,015 m; apoyos cada 0,8 m con abrazaderas aislantes (dielectricas) de Al.",
        "4. Pasamamparos BH2: 4 x DN20 (suministro/retorno por banda), con manguito y brida de cierre; ninguna toma en el fondo; no hay tuberias de combustible en el espacio de la sentina.",
        "5. Bandeja de goteo bajo prefiltros y valvulas; piso de E2 sin conexiones de rebose a sentina; alimentacion cruzada prolongada PROHIBIDA (aumenta 3,4 K el tanque con 2 motores: A3-233).",
        "6b. ESCAPE DN250 (magenta, ver C5-02, v3): cruza E2 a |y| 1,00, z 1,85-2,22 (sobre BAT y TAB; 0 cm del pasillo BAT-TF); F_X_S (x 4,63, z 2,26) y F_X_R (x 4,38, z 2,26) cruzan POR ENCIMA del escape con 0,05 m de holgura (aislacion) y 0,05 m al cielo, en tramo continuo sin juntas, y la camisa del escape es estanca en ese tramo (A3-253); a z <= 1,70 (A4-246) la altura libre sobre el piso seria 0,79 m y cortaria el pasillo de crujia de E2 (R6d); F_T corrido a |y| 1,66; el tramo caliente inicial (500 C, aislado) queda a ~0,45 m de F_S2/F_R: escudo termico [NV: guia D16].",
        "6. Elevadora 24 V PREVISTA (masa contada): se instala si la ficha del D16 pide depresion < 0,3 bar (calculada 0,20-0,35 bar) [NV: ficha].",
        "7. Llenado/venteo: posiciones de C1 (A3-134): x 3,50 / 4,20, |y| 1,95; venteo DN65 propuesto (A3-234) para bajar la contrapresion de rebose a 13,2 kPa (DN50: 18,5 kPa); C3 debe confirmar la presion de prueba.",
        "8. Normas: HSC Code 2000 7.5 y 10 (leido); Ord. 4-17 PNA 4.7-4.9 (leida); Ord. 1/20, 3/05, 8/99 [NV]; ISO 7840 / 10088 [NV]. Posicion de tomas y dp admisible del D16: [NV]."], ancho=19.5)
    L.save(os.path.join(OUT, "C5_01_combustible"))

# ------------------------------------------------------------------------------------------------------------------
def plano2():
    L = Lamina("C5-02 refrigeracion", W_, H_); marco(L, "REFRIGERACION", 2, "Agua de mar: cajon de mar - valvula de fondo - colador - bomba del motor - motor/ZF - bucle - descarga por el espejo; circuito cerrado glicol")
    casco(L, ""); equipo_base(L, ("ME_E", "ME_B", "TF_E", "TF_B", "TAB", "BAT_E", "BAT_B", "SERVO_E", "SERVO_B", "TAC_L", "TAC_S", "TSL"))
    comp_box(L, ("SC_E", "SC_B", "VF_E", "VF_B", "STR_E", "STR_B"), "REFR_A", {"SC_E": "SC-E", "SC_B": "SC-B", "VF_E": "VF", "VF_B": "VF", "STR_E": "ST-E", "STR_B": "ST-B"})
    for n in ("E", "B"):
        tubo(L, "R_A_" + n, "REFR_A", "-", 2.2); tubo(L, "R_D_" + n, "REFR_D", "--", 2.2); tubo(L, "R_S_" + n, "REFR_C", ":", 1.5)
        flecha_pipe(L, "R_A_" + n, "REFR_A", "perfil", 0.65); flecha_pipe(L, "R_D_" + n, "REFR_D", "planta", 0.35); flecha_pipe(L, "R_D_" + n, "REFR_D", "perfil", 0.75)
    for s, n in ((1, "E"), (-1, "B")):
        sim(L, "cajon", (6.35, s * 0.32, 0.45), "REFR_A", f"SC-{n}", vista="perfil")
        sim(L, "fondo", (6.71, s * 0.33, 0.42), "REFR_A", f"VF-{n}", vista="ambas")
        sim(L, "bomba", (9.15, s * 0.60, 0.85), "REFR_A", f"BM-{n}", vista="ambas", m="P")
        sim(L, "retencion", (0.30, s * 0.46, 1.77), "REFR_D", f"NRV-{n}", vista="ambas")
        sim(L, "descarga", (0.0, s * 0.46, 1.75), "REFR_D", f"D-{n}", vista="planta")
        sim(L, "bola", (5.8, s * 0.80, 1.30), "REFR_C", f"VS-{n}", vista="planta")
        L.text(P(7.2, s * 0.52 - s * 0.2), "bucle z 2,00", 0.1, "REFR_D", "center")
    escape_dib(L)
    L.text(P(0.05, 2.20), "espejo: 2 pasacascos DN100\n(refrigeracion + achique)", 0.11, "REFR_D")
    L.text(P(6.0, -1.15), "caja de mar x 6,10-6,60, |y| 0,15-0,50\nVF EN LINEA x 6,60-6,82 (z 0,31-0,53)", 0.1, "REFR_A", "center")
    # esquema funcional
    xs0 = 22.0
    L.text((xs0, 24.1), "ESQUEMA FUNCIONAL - REFRIGERACION (por motor)", 0.2, "TEXTO", bold=True)
    L.line((xs0, 22.1), (xs0 + 9.8, 22.1), "CASCO", lw=1.5); L.text((xs0 + 0.1, 22.2), "flotacion / mar", 0.12, "COTAS")
    D.sim_cajon(L, (xs0 + 0.7, 21.6), "REFR_A", 0.25); L.text((xs0 + 0.7, 21.1), "CAJON DE MAR\nrejilla 230x230", 0.11, "TEXTO", "center", "top")
    L.line((xs0 + 1.0, 21.6), (xs0 + 1.7, 21.6), "REFR_A", lw=2.2); D.sim_valvula(L, (xs0 + 1.95, 21.6), "fondo", 0.1); L.text((xs0 + 1.95, 21.1), "VF DN100", 0.11, "TEXTO", "center", "top")
    L.line((xs0 + 2.1, 21.6), (xs0 + 2.7, 21.6), "REFR_A", lw=2.2); D.sim_filtro(L, (xs0 + 3.0, 21.6), "REFR_A", 0.17); L.text((xs0 + 3.0, 21.1), "colador Y\nDN100", 0.11, "TEXTO", "center", "top")
    L.arrow((xs0 + 3.2, 21.6), (xs0 + 4.1, 21.6), "REFR_A", 0.14, 1.6)
    D.sim_bomba(L, (xs0 + 4.5, 21.6), "REFR_A", 0.26, "P"); L.text((xs0 + 4.5, 21.1), "bomba de agua de mar\ndel motor 51,5 m3/h", 0.11, "TEXTO", "center", "top")
    L.arrow((xs0 + 4.8, 21.6), (xs0 + 5.4, 21.6), "REFR_A", 0.14, 1.6)
    L.rect(xs0 + 5.5, 20.4, xs0 + 7.7, 22.8, "EQUIPO", lw=1.5); L.text((xs0 + 6.6, 22.6), "MOTOR D16 MH 551 kW", 0.12, "TEXTO", "center", "top")
    D.sim_hx(L, (xs0 + 6.1, 21.5), "REFR_C", 0.2); L.text((xs0 + 6.1, 20.95), "interc.\nglicol 50 %", 0.09, "TEXTO", "center", "top")
    D.sim_hx(L, (xs0 + 7.0, 21.5), "REFR_C", 0.2); L.text((xs0 + 7.0, 20.95), "enfr. aceite\nZF 2050 A", 0.09, "TEXTO", "center", "top")
    L.text((xs0 + 5.6, 20.5), "375 kW al mar por motor [EST +-25 %]", 0.09, "TEXTO")
    L.line((xs0 + 7.7, 21.6), (xs0 + 8.4, 21.6), "REFR_D", "--", 2.2); L.arrow((xs0 + 7.8, 21.6), (xs0 + 8.3, 21.6), "REFR_D", 0.14, 1.6)
    L.line((xs0 + 8.4, 21.6), (xs0 + 8.4, 23.1), "REFR_D", "--", 2.2); L.line((xs0 + 8.4, 23.1), (xs0 + 9.5, 23.1), "REFR_D", "--", 2.2)
    L.text((xs0 + 8.5, 23.2), "bucle z 2,00 (> flotacion 1,02 m; cielo 0,25 m)", 0.1, "TEXTO")
    L.line((xs0 + 9.5, 23.1), (xs0 + 9.5, 22.3), "REFR_D", "--", 2.2); D.sim_valvula(L, (xs0 + 9.5, 21.9), "retencion", 0.09, rot=-math.pi / 2)
    L.text((xs0 + 8.1, 21.85), "NRV positiva", 0.1, "TEXTO"); L.arrow((xs0 + 9.5, 21.7), (xs0 + 9.5, 21.2), "REFR_D", 0.14, 1.6); D.sim_descarga(L, (xs0 + 9.5, 21.0), "REFR_D", 0.11); L.text((xs0 + 8.6, 20.55), "descarga por el espejo (D, z 1,75)", 0.1, "TEXTO")
    # sello de eje
    L.line((xs0 + 4.5, 21.35), (xs0 + 4.5, 19.8), "REFR_C", ":", 1.5); D.sim_valvula(L, (xs0 + 4.5, 20.3), "bola", 0.08); L.arrow((xs0 + 4.5, 19.9), (xs0 + 4.5, 19.5), "REFR_C", 0.12, 1.4)
    L.text((xs0 + 4.7, 19.5), "DN12 a sellos de eje (prensaestopas BH2)", 0.1, "TEXTO")
    # achique que se une
    L.text((xs0 + 0.1, 19.9), "ACHIQUE BA1/BA2 (electricas 24 V, 16 m3/h) descarga DN50 a esta descarga, aguas abajo del bucle (51,5 + 16 = 67,5 m3/h: 2,4 m/s)", 0.1, "ACHI")
    L.line((xs0 + 8.9, 19.8), (xs0 + 9.5, 19.8), "ACHI", "--", 1.5)
    L.text((xs0 + 0.1, 19.2), "Lazos: 2 circuitos independientes (E y B). Mangueras DI 102: aspiracion 4,9 m (VF en linea), descarga 7,3 m, v 1,75 m/s; achique: 2 bombas electricas, sin toma de fuerza", 0.1, "TEXTO")
    L.line((xs0 + 6.0, 21.2), (xs0 + 6.0, 19.9), "ESCAPE", "--", 1.4); L.text((xs0 + 6.1, 19.6), "inyeccion DN50 15-20 m3/h al codo-mezclador del escape (DN250 humedo); alarma TSH/FSL-E/B", 0.09, "ESCAPE")
    leyenda_lineas(L, xs0, 18.6, [("REFR_A", "-", 2.2, "aspiracion agua de mar (manguera DI 102 + tubo Al)"), ("REFR_D", "--", 2.2, "descarga (Al Ø114x4 + mangueras)"), ("REFR_C", ":", 1.5, "derivacion DN12 a sellos de eje (CuNi Ø16x1)"), ("ACHI", "--", 1.5, "union de la descarga de achique (DN65)"), ("ESCAPE", "-", 3.2, "escape humedo DN250 (inyeccion DN50 desde R_D)")])
    f = [["SC-E/B", "cajon de mar x2, rejilla 230x230 (50 % libre,\nv 0,54 m/s), anodos, marco de fondo", "Al 5083", "230x230", "--", "51,5 m3/h", "dp reja < 1 kPa"],
         ["VF-E/B", "valvula de fondo EN LINEA (eje horizontal, cara de\nproa del cajon, x 6,60-6,82), vastago al piso (10.3.9)", "bronce naval", "100", "bola/mariposa\n(a bridas)", "51,5 m3/h", "PN 10"],
         ["ST-E/B", "colador Y de cesto, sobre el piso\n(cuerpo compacto 0,24x0,15 [EST])", "bronce", "100", "--", "51,5 m3/h", "dp 2 kPa"],
         ["R_A", "aspiracion: manguera reforzada DI 102\n+ tubo (L 4,9 m con VF en linea, ~0,95 m c.a.)", "EPDM trenzado\n+ Al", "114 (DI 102)", "--", "v 1,75 m/s", "ISO 15540/15541 [NV]"],
         ["BM-E/B", "bomba de agua de mar del motor\n(inyeccion de achique de emergencia)", "(motor)", "100", "--", "51,5 m3/h", "[NV: ficha D16]"],
         ["R_D", "descarga: tubo Al + mangueras,\napice z 2,00 (L 7,3 m, 0,92 m c.a.)", "Al Ø114x4", "114", "tramo\ndesmontable", "51,5 m3/h", "--"],
         ["NRV-E/B", "valvula de retencion de cierre positivo\n+ chapaleta + pasacasco al espejo", "bronce", "100", "retencion\ncierre positivo", "51,5-76,5 m3/h", "PN 10"],
         ["VS-E/B", "derivacion DN12 a sello de eje\n(agua limpia de refrigeracion)", "CuNi Ø16x1", "12", "bola", "[EST]", "--"],
         ["GLICOL", "circuito cerrado 50 % (2 x 60 L [EST])\nintercambiador + enfriador ZF", "(motor)", "--", "--", "--", "[NV: ficha]"],
         ["D", "2 pasacascos en el espejo (z 1,75,\n0,77 m sobre la flotacion)", "bronce", "100/100", "--", "--", "--"],
         ["ESC-E/B", "escape humedo, 1 linea por motor: codo-mezclador,\nBH2/BH1 con pasamuros de camisa, WATERLIFT en E1\n(Ø420x800), riser x 0,15, cuello de ganso z 2,90", "silicona reforzada /\ninox 316L fino", "250 (DI 254)", "antirretorno", "0,94 kg/s gas +\n15-20 m3/h agua", "2,3-2,8 kPa plena carga;\n4,9-9,9 ralenti [NV]"],
         ["TSH/FSL-E/B", "ALARMA de temperatura alta (sensor en el codo-mezclador,\naguas abajo de la inyeccion; ej. 90-100 C) y de flujo bajo\nde la inyeccion DN50; aviso en timonera [practica, NV]", "sensor inox", "--", "--", "--", "24 V, alarma acust.\ny visual"],
         ["WL-E/B", "silenciador waterlift 111 L por linea (38 kg\nchapa + 45 kg de agua), eje |y| 1,06, x 0,40-1,20", "inox 316L 3 mm", "250", "--", "--", "dp 0,5-0,7 kPa"]]
    tabla_simbolos(L, xs0 - 0.2, 12.4, f, colw=(1.0, 3.6, 1.6, 1.2, 1.3, 1.3, 1.5))
    notas(L, 0.7, 6.4, [
        "1. Cada motor con su cajon de mar propio, valvula de fondo EN LINEA con vastago al piso (accionable desde el pasillo; no entra sobre el cajon: hueco 0,43 m en |y| 0,50) y colador por encima del piso para limpieza; no hay tomas ni descargas en fondo/costado a proa del espejo en x 0-3,0 (tuneles de helice): las descargas salen por el espejo, 0,74-0,89 m sobre la flotacion (no inyectan aire ni agua al flujo de las helices).",
        "2. El cajon de mar interrumpe el longitudinal de fondo y 0,30 en x 6,10-6,60: marco de cajon soldado + refuerzo local (C3, +8 kg [EST]).",
        "3. Mangueras de refrigeracion de DI 102 reforzadas, resistentes al fuego en E3 [ISO 15540/15541: NV]; abrazaderas dobles inox; apoyos cada 0,5 m; el bucle de descarga con apice a z 2,00 (1,02 m sobre la flotacion; holgura al cielo 0,25 m) es un TRAMO DESMONTABLE BRIDADO que se retira para izar el motor por ESC_MOT.",
        "4. Union de descargas de achique (BA1/BA2) y refrigeracion aguas abajo del bucle: la bomba de achique solo trabaja con su motor en marcha; la retencion del ramal DN65 evita retorno hacia la sentina.",
        "5. Aislacion dielectrica entre tuberia de Al, bronce y acero; anodos en cajones; Al 5083 con abrazaderas aisladas. Conexiones de entrada de aire/gases en el bucle: sifon (anti-sifon) por encima de la flotacion maxima de escora.",
        "6. ESCAPE DE GASES HUMEDO (A4-246, v3; base de pesos tubo 200 + 2 waterlift 166 = 366 kg [EST +-35 %]): 1 linea DN250 por motor a |y| 1,00, z 2,00 (pend. 0,01 a popa; sobre BAT y TAB, libera el pasillo BAT-TF), BH2/BH1 con pasamuros de camisa, silenciador waterlift en E1 (x 0,40-1,20, 0,10 m sobre el servo), riser en x 0,15 y cuello de ganso con antirretorno z 2,90 (0,89 m sobre la flotacion final de averia 2,01 m); inyeccion DN50 de 15-20 m3/h desde R_D, con ALARMA de temperatura alta y de flujo bajo en el codo-mezclador (TSH/FSL-E/B; la falta de agua quema el escape humedo; A3-253); contrapresion 2,3-2,8 kPa a plena carga y 4,9-9,9 kPa a ralenti segun el llenado del riser [EST +-40 %; limite del D16 NV tipico 10 kPa]. Sobre el TAB: sin juntas bridadas y con bandeja deflectora (0,08 m).",
        "7. K8: los 2 pasacascos del espejo, la boca del escape, los escapes DN40 y las ventilaciones de BI1/BI2 no inundan antes de 40 grados (ver c5_245_k1k9.txt); NRV de cierre positivo en cada pasacasco.",
        "8. Datos del D16 MH / ZF 2050 A (calor, caudal de bomba, conexiones): [NV: ficha del fabricante]; Ord. 1/20 y 3/05 [NV]."], ancho=19.5)
    L.save(os.path.join(OUT, "C5_02_refrigeracion"))

# ------------------------------------------------------------------------------------------------------------------
def plano3():
    L = Lamina("C5-03 lubricacion", W_, H_); marco(L, "LUBRICACION", 3, "Tanques de aceite limpio / usado - bomba reversible con manifold de 5 valvulas - recambio de carter y reductor - descarga a tierra")
    casco(L, ""); equipo_base(L, ("ME_E", "ME_B", "TF_E", "TF_B", "TAB", "BAT_E", "BAT_B", "SERVO_E", "SERVO_B", "TAC_L", "TAC_S"))
    comp_box(L, ("BL", "MAN_L"), "LUB", {"BL": "BL", "MAN_L": "MAN-L"})
    for k, (c, ls, lw) in {"L_B": ("LUB", "-", 2.0), "L_X": ("LUB", "--", 2.0), "L_TS": ("LUB", ":", 1.8), "L_TL": ("LUB", "-.", 1.8)}.items(): tubo(L, k, c, ls, lw)
    for k in ("L_B", "L_X"): flecha_pipe(L, k, "LUB", "planta", 0.8); flecha_pipe(L, k, "LUB", "planta", 0.8, inv=True)
    sim(L, "bomba", (3.17, -0.97, 1.12), "LUB", "BL 24 V", vista="ambas", m="E")
    for i, p in enumerate([(3.28, -0.97, 1.30), (3.34, -0.97, 1.30), (3.40, -0.97, 1.30), (3.46, -0.97, 1.30)]): pass
    for k, (tag, pos) in enumerate([("V1", (3.18, -0.64, 1.46)), ("V2", (3.18, -0.64, 2.0)), ("V3", (3.5, 1.30, 1.9)), ("V4", (3.5, 0.74, 1.6)), ("V5", (3.45, -0.80, 1.10))]):
        sim(L, "bola", pos, "LUB", tag, vista="ambas")
    for s, n in ((1, "E"), (-1, "B")):
        sim(L, "bola", (5.0, s * 0.97, 1.62), "LUB", f"VD-{n}", vista="planta"); sim(L, "sensor", (7.6, s * 1.45, 1.1), "SENS", f"PT-{n}", vista="planta", t="P")
        L.text(P(6.5, s * 2.05), "carter 58 L + ZF 20 L\nconexion de vaciado\n[NV: posiciones]", 0.1, "LUB", "center")
        L.line(P(6.2, s * 0.97), P(6.5, s * 1.1), "LUB", lw=1.0); D.sim_manguera(L, P(6.5, s * 1.1), P(6.8, s * 1.4), "LUB")
    L.text(P(3.2, 1.45), "TAC-S\n(usado)", 0.1, "LUB", "center")
    # esquema funcional
    xs0 = 22.0
    L.text((xs0, 24.1), "ESQUEMA FUNCIONAL - LUBRICACION (recambio y trasiego; lubricacion propia de motor y reductor: circuitos internos)", 0.17, "TEXTO", bold=True)
    L.rect(xs0, 21.4, xs0 + 2.6, 23.4, "TANQUE", lw=1.5); L.text((xs0 + 1.3, 23.2), "TAC-L (limpio)\nreserva 118 L", 0.13, "TEXTO", "center", "top")
    L.rect(xs0, 18.6, xs0 + 2.6, 20.6, "TANQUE", lw=1.5); L.text((xs0 + 1.3, 20.4), "TAC-S (usado)\n(tanque sucio)", 0.13, "TEXTO", "center", "top")
    L.rect(xs0 + 3.8, 18.6, xs0 + 6.8, 23.4, "LUB", lw=1.5); L.text((xs0 + 5.3, 23.2), "MANIFOLD 5 valvulas de bola", 0.12, "TEXTO", "center", "top")
    for k in range(5): D.sim_valvula(L, (xs0 + 4.4, 22.4 - k * 0.8), "bola", 0.1); L.text((xs0 + 4.7, 22.3 - k * 0.8), ["V1 a carter B/reductor B", "V2 cruce a carter E", "V3 a carter E/reductor E", "V4 a TAC-S (usado)", "V5 desde TAC-L (limpio)"][k], 0.1, "TEXTO")
    D.sim_bomba(L, (xs0 + 8.2, 20.4), "LUB", 0.3, "E"); L.text((xs0 + 8.2, 19.8), "BL 24 V reversible\n10 L/min + bomba manual", 0.11, "TEXTO", "center", "top")
    L.line((xs0 + 6.8, 20.4), (xs0 + 7.9, 20.4), "LUB", lw=2.0); L.arrow((xs0 + 6.9, 20.4), (xs0 + 7.7, 20.4), "LUB", 0.14, 1.4); L.arrow((xs0 + 7.7, 20.55), (xs0 + 6.9, 20.55), "LUB", 0.14, 1.4)
    L.line((xs0 + 2.6, 22.4), (xs0 + 3.8, 22.4), "LUB", "-.", 1.8); L.arrow((xs0 + 2.7, 22.4), (xs0 + 3.6, 22.4), "LUB", 0.14, 1.4)
    L.line((xs0 + 2.6, 19.4), (xs0 + 3.8, 19.4), "LUB", ":", 1.8); L.arrow((xs0 + 3.7, 19.4), (xs0 + 2.7, 19.4), "LUB", 0.14, 1.4)
    L.rect(xs0 + 8.8, 22.0, xs0 + 9.9, 23.4, "EQUIPO", lw=1.5); L.text((xs0 + 9.35, 23.2), "MOTOR B\ncarter 58 L\nZF 20 L", 0.1, "TEXTO", "center", "top")
    L.rect(xs0 + 8.8, 16.9, xs0 + 9.9, 18.3, "EQUIPO", lw=1.5); L.text((xs0 + 9.35, 18.1), "MOTOR E\ncarter 58 L\nZF 20 L", 0.1, "TEXTO", "center", "top")
    L.line((xs0 + 6.8, 22.9), (xs0 + 8.8, 22.9), "LUB", "-", 1.8); L.line((xs0 + 6.8, 17.6), (xs0 + 8.8, 17.6), "LUB", "--", 1.8)
    D.sim_manguera(L, (xs0 + 8.0, 17.6), (xs0 + 8.7, 17.6), "LUB")
    L.line((xs0 + 8.2, 20.0), (xs0 + 8.2, 18.2), "AUX", ":", 0.8)
    L.text((xs0, 17.5), "CONEXION A TIERRA (descarga de aceite usado/sentinas a instalacion de recepcion: MARPOL / Ord. 8/99 [NV: textos no disponibles]):", 0.1, "LUB")
    D.sim_descarga(L, (xs0 + 0.2, 17.0), "LUB", 0.08); L.text((xs0 + 0.5, 16.9), "brida normalizada a cubierta (estribor), bomba manual del pique", 0.1, "TEXTO")
    leyenda_lineas(L, xs0, 16.1, [("LUB", "-", 2.0, "L_B: manifold -> motor B / reductor (reversible)"), ("LUB", "--", 2.0, "L_X: manifold -> motor E (cruce z 2,26, sobre el escape)"), ("LUB", ":", 1.8, "L_TS: a TAC-S (aceite usado)"), ("LUB", "-.", 1.8, "L_TL: desde TAC-L (aceite limpio)")])
    f = [["BL", "bomba de trasiego reversible 24 V 10 L/min\n+ bomba manual (E2 babor, x 3,00-3,35)", "bronce/fund.", "15", "autocebante", "0,6 m3/h", "<= 300 kPa"],
         ["MAN-L", "manifold de aceite, 5 valvulas de bola\nx 3,00-3,35, y -0,78...-0,50", "inox 316L", "15", "bola 1/4 v.", "--", "PN 10"],
         ["V1-V5", "bola: B / cruce / E / usado / limpio\n(rotuladas, enclavadas)", "inox 316L", "15", "bola", "--", "PN 10"],
         ["L_B, L_X", "lineas de recambio carter/reductor\n(18 m de tubo Ø20x2 + aceite)", "inox 316L Ø20x2", "15", "--", "v 0,1-0,5 m/s", "--"],
         ["TAC-L/S", "tanques aceite limpio (118 L utiles) y\nusado (sucio), venteo a cubierta", "Al 5083", "--", "--", "--", "sondeo + LT"],
         ["VD-E/B", "valvula de vaciado, flexible de vaciado\ncon tapon (5 flexibles total)", "bronce + EPDM", "15", "bola + tapon", "--", "--"],
         ["PT-E/B", "sensores de presion/temperatura de aceite\nmotor y reductor, cableado", "(motor)", "--", "--", "--", "24 V, alarmas"],
         ["BANDEJA", "bandeja de goteo bajo manifold,\nbomba y conexion a tierra", "Al 3 mm", "--", "--", "--", "ISO 8849 [NV]"],
         ["CONEX", "conexion de descarga a tierra + bomba\nmanual del pique", "inox 316L", "40 [EST]", "bola", "--", "MARPOL [NV]"]]
    tabla_simbolos(L, xs0 - 0.2, 12.4, f, colw=(1.0, 3.6, 1.7, 1.0, 1.3, 1.3, 1.5))
    notas(L, 0.7, 6.4, [
        "1. Bomba (x 3,00-3,35, y -1,15...-0,78) y manifold (x 3,00-3,35, y -0,78...-0,50) a babor de E2, corridos desde x 2,85-3,50 por A4-237: acceso a la boca de hombre de TF_B y al separador 0,64-0,70 m (c06 R6d). A4 los habia ubicado en x 4,8 sobre las baterias y la escotilla ESC_AUX; TAB esta a estribor. Los tanques TAC-L (babor) y TAC-S (estribor) quedan a x 3,55-4,15: la linea de aceite limpio es corta (<= 1,0 m).",
        "2. Los motores y reductores llevan su lubricacion propia (bomba y filtros del motor, [NV: ficha]); este sistema solo hace RECAMBIO y TRASIEGO en puerto. Volumenes: carter 50 + 8 L, ZF 20 L, un recambio completo = 70 L = 59 % de la reserva limpia (118 L); con filtros 78 L = 66 % del tanque sucio [EST].",
        "3. Tuberias de aceite (11 m reales; A4 asumio 18 m): inox 316L Ø20x2, cruce a estribor por el techo de E2 (z 2,26, holgura al cielo 0,065 m) sobre el pasillo y POR ENCIMA del escape DN250 (0,064 m, tramo continuo sin juntas, camisa estanca; A3-246: a z <= 1,70 cortaria el pasillo de E2), baja a |y| 1,30 fuera de la huella del escape y vuelve bajo el escape a z 1,62 hasta el motor E (separacion >= 0,015 m); ninguna linea de aceite sobre baterias ni tableros (HSC 10.2.3: aceite bajo la cabina: interpretacion pendiente, [EST]).",
        "4. Todas las valvulas del manifold con letrero fijo (V1-V5) y bandeja de goteo; el aceite usado se trasiega al tanque sucio y a tierra: nunca a sentina (MARPOL [NV]).",
        "5. Pasamamparos BH2: 2 x DN15 (L_B, L_X) con manguito; flexibles de vaciado con valvula/tapon en motores y reductores.",
        "6. Las posiciones de los puntos de vaciado, de la PTO y de los sensores en D16/ZF son [NV: ficha del fabricante]; Ord. 1/20, 3/05, 8/99 y MARPOL: [NV]."], ancho=19.5)
    L.save(os.path.join(OUT, "C5_03_lubricacion"))

# ------------------------------------------------------------------------------------------------------------------
def tubo_clip(L, pid, capa, ls, lw, xmax=XMAX, vista="ambas"):
    """como tubo() pero recorta la polilinea en x <= xmax (la planta solo llega a x 14,3; el resto va en el detalle de E5)"""
    pts = M.PIPES[pid]["pts"]; out = []
    for a, b in zip(pts, pts[1:]):
        if a[0] > xmax and b[0] > xmax: continue
        if a[0] <= xmax and b[0] <= xmax: seg = (a, b)
        else:
            t = (xmax - a[0]) / (b[0] - a[0]); c = tuple(a[k] + t * (b[k] - a[k]) for k in range(3)); seg = (a, c) if a[0] <= xmax else (c, b)
        if vista in ("ambas", "planta"): L.line(P(seg[0][0], seg[0][1]), P(seg[1][0], seg[1][1]), capa, ls, lw)
        if vista in ("ambas", "perfil"): L.line(Q(seg[0][0], seg[0][2]), Q(seg[1][0], seg[1][2]), capa, ls, lw)

def detalle_E5(L, x0, y0, sc=2.35):
    """DETALLE E5: planta del panol de proa con BI2 (x 14,0-18,0); origen (x0,y0) = esquina inferior izquierda; 1 m = sc unidades"""
    f = lambda x, y: (x0 + sc * (x - 14.0), y0 + sc * (y + 1.35))
    L.text((x0, y0 + sc * 2.85), "DETALLE E5 (panol de proa) - planta, x 14,0-18,0 (1 m = %.2f u): BI2 en el hueco del modulo de estribor" % sc, 0.16, "TEXTO", bold=True)
    xs = [14.0 + 0.25 * k for k in range(0, 17)]
    for sg in (1, -1): L.poly([f(x, sg * M.hy(x, 1.0)) for x in xs], "CASCO", False, lw=1.4)
    L.line(f(14.0, -1.3), f(14.0, 1.3), "ESTRUCT", lw=2.0); L.line(f(18.0, -0.9), f(18.0, 0.9), "ESTRUCT", lw=2.0)
    L.text(f(14.0, -1.33), "BH4", 0.12, "ESTRUCT", "center", "top"); L.text(f(18.0, -0.93), "BH5", 0.12, "ESTRUCT", "center", "top")
    L.line(f(14.0, 0.0), f(18.0, 0.0), "AUX", "-.", 0.6)
    pan = [("PANOL_E5_B1", 14.2, 15.0, -1.0, -0.45), ("PANOL_E5_B2", 15.9, 17.8, -1.0, -0.45), ("PANOL_E5_E", 14.2, 15.0, 0.45, 1.0), ("PANOL_E5_E2", 15.7, 17.8, 0.45, 1.0)]
    for nm, a, b, c, d in pan:
        L.poly([f(a, c), f(b, c), f(b, d), f(a, d)], "TANQUE", True, lw=0.9)
        L.text(f((a + b) / 2, (c + d) / 2), "estiba", 0.11, "TEXTO", "center", "center")
    L.poly([f(15.3, -1.0), f(15.9, -1.0), f(15.9, -0.4), f(15.3, -0.4)], "AUX", True, ls=":", lw=0.9); L.text(f(15.6, -0.7), "ESC_PP\npozo", 0.1, "AUX", "center", "center")
    b2 = M.COMP["BI2"]["box"]; L.poly([f(b2[0], b2[2]), f(b2[1], b2[2]), f(b2[1], b2[3]), f(b2[0], b2[3])], "INCE", True, lw=1.4, relleno="#f4b9b9")
    L.text(f((b2[0] + b2[1]) / 2, (b2[2] + b2[3]) / 2), "BI2\n146 kg", 0.12, "TEXTO", "center", "center")
    for k, capa, lw in (("I_BI2", "INCE", 2.4), ("E_BI2", "ESCAPE", 1.6), ("A_BI2", "INCE", 1.6)):
        pts = [p for p in M.PIPES[k]["pts"]]
        L.poly([f(p[0], min(p[1], 1.30)) for p in pts if p[0] >= 13.9], capa, False, lw=lw)
    L.text(f(15.05, 1.30), "I_BI2 DN65: sube a z 2,35, sigue a |y| 2,00 (fuera de plano)", 0.1, "INCE")
    L.text(f(15.5, 0.24), "pasillo central 0,90 m", 0.1, "TEXTO", "center")
    L.text(f(16.2, 1.20), "colector DN65 a cubierta (y 2,45) fuera de plano", 0.1, "INCE")
    L.text(f(14.2, -1.25), "A_BI2: aspiracion DN65 con valvula de fondo\n(fondo z 0,53 < piso 1,0)", 0.1, "INCE")
    L.text(f(16.35, -1.17), "E_BI2 DN40: cuello de ganso z 3,10 (x 15,3 y 0,67)\nventilacion 2 x DN150 con coaming (z 3,15)", 0.1, "ESCAPE")
    L.line(f(15.55, -0.45), f(15.55, 0.45), "COTAS", lw=0.8); L.text(f(15.58, 0.0), "0,90", 0.1, "COTAS")

def plano4():
    L = Lamina("C5-04 achique lastre incendio", W_, H_); marco(L, "ACHIQUE - LASTRE - INCENDIO", 4, "Sentinas E1-E3 con 2 bombas electricas 24 V y BA4 - lastre NO APLICA - incendio: 2 motobombas diesel autonomas BI1 (E1) y BI2 (E5), 400 kPa, colector de cubierta con aisladoras")
    casco(L, ""); equipo_base(L, ("ME_E", "ME_B", "TF_E", "TF_B", "TAB", "BAT_E", "BAT_B", "SERVO_E", "SERVO_B", "TAC_L", "TAC_S", "TSL"))
    comp_box(L, ("BP_E", "BP_B", "BI1", "BA4", "SEP"), "ACHI", {"BP_E": "BA1", "BP_B": "BA2", "BI1": "BI1", "BA4": "BA4", "SEP": "SEP 15ppm"})
    st = {"B_COL": ("ACHI", "--", 2.4), "B_D_E": ("ACHI", "--", 2.0), "B_D_B": ("ACHI", "--", 2.0), "B_EM": ("ACHI", ":", 2.0),
          "I_COL_E": ("INCE", "-", 3.0), "I_BI1": ("INCE", "-", 2.4), "I_BI1B": ("INCE", "-", 2.4), "A_BI1": ("INCE", "-", 1.6)}
    for k, (c, ls, lw) in st.items(): tubo_clip(L, k, c, ls, lw)
    tubo(L, "E_BI1", "ESCAPE", "-", 1.6)
    for k in ("B_COL", "B_D_E", "B_D_B"): flecha_pipe(L, k, "ACHI", "planta", 0.55)
    for k in ("I_COL_E", "I_BI1B"): flecha_pipe(L, k, "INCE", "planta", 0.5)
    for tag, (x, z) in (("E1", (0.9, 0.45)), ("E2", (4.0, 0.45)), ("E3", (7.5, 0.45))):
        sim(L, "retencion", (x, 0.0, z), "ACHI", f"VR-{tag}", vista="perfil")
        D.sim_valvula(L, P(x, 0.0), "retencion", 0.07); L.text(P(x, 0.3), f"ramal {tag}", 0.1, "ACHI", "center")
    sim(L, "bomba", (9.35, 1.05, 1.0), "ACHI", "BA1", vista="ambas", m="P"); sim(L, "bomba", (9.35, -1.05, 1.0), "ACHI", "BA2", vista="ambas", m="P")
    sim(L, "bomba", (1.62, 0.52, 1.35), "INCE", "BI1", vista="ambas", m="E"); sim(L, "bomba", (2.20, -1.46, 1.10), "ACHI", "BA4", vista="planta", m="E")
    sim(L, "bola", (7.6, 2.45, 2.72), "INCE", "VA-A", vista="ambas"); sim(L, "bola", (12.0, 2.45, 2.74), "INCE", "VA-B", vista="ambas")
    for tag, (x, y) in (("H1", (5.9, 1.9)), ("H2", (13.4, 1.9)), ("H3", (1.8, -1.95))): sim(L, "hidrante", (x, y, 2.65), "INCE", tag, vista="ambas")
    L.text(P(14.1, 2.45), "a BI2 (E5):\nver detalle E5", 0.1, "INCE", "right", "center")
    canaletas(L)
    sim(L, "retencion", (6.4, 0.46, 1.9), "ACHI", "NRV-A", vista="planta")
    sim(L, "cajon", (5.75, 0.0, 0.2), "ACHI", "TSL/pique E3", vista="perfil")
    for s, n in ((1, "E"), (-1, "B")): sim(L, "sensor", (7.5, s * 0.2, 0.9), "SENS", f"LS-{n}", vista="planta", t="S")
    L.text(P(2.3, 2.95), "colector DN65 de cubierta y 2,45 z 2,60; BI1 por pasacubierta x 1,95", 0.12, "INCE")
    # detalle E5 (abajo a la derecha)
    detalle_E5(L, 22.0, 2.9, 1.45)
    # esquema funcional
    xs0 = 22.0
    L.text((xs0, 24.1), "ESQUEMA FUNCIONAL - ACHIQUE E INCENDIO (A3-245/250; A4-243...245)", 0.2, "TEXTO", bold=True)
    L.text((xs0, 23.6), "SENTINAS (verde)", 0.15, "ACHI", bold=True)
    for k, (nm, y) in enumerate((("SENTINA E1", 23.0), ("SENTINA E2", 22.4), ("SENTINA E3 (TSL)", 21.8))):
        L.rect(xs0, y - 0.2, xs0 + 1.6, y + 0.2, "TANQUE", lw=1.0); L.text((xs0 + 0.8, y), nm, 0.09, "TEXTO", "center", "center")
        L.line((xs0 + 1.6, y), (xs0 + 2.3, y), "ACHI", "--", 1.8); D.sim_valvula(L, (xs0 + 2.55, y), "retencion", 0.07)
    L.line((xs0 + 2.9, 23.0), (xs0 + 3.3, 23.0), "ACHI", "--", 1.8); L.line((xs0 + 3.3, 23.0), (xs0 + 3.3, 21.8), "ACHI", "--", 2.4); L.line((xs0 + 2.9, 22.4), (xs0 + 3.3, 22.4), "ACHI", "--", 1.8); L.line((xs0 + 2.9, 21.8), (xs0 + 3.3, 21.8), "ACHI", "--", 1.8)
    L.text((xs0 + 3.4, 22.8), "COLECTOR DN50\n(HSC 10.3.6: 46,6 mm)", 0.1, "TEXTO")
    L.line((xs0 + 3.3, 22.4), (xs0 + 4.3, 22.4), "ACHI", "--", 2.4); D.sim_valvula(L, (xs0 + 4.55, 22.4), "3vias", 0.08); L.text((xs0 + 4.55, 21.95), "6 val. aspiracion 3 vias", 0.08, "TEXTO", "center", "top")
    L.line((xs0 + 4.8, 22.4), (xs0 + 5.6, 22.4), "ACHI", "--", 2.4); D.sim_bomba(L, (xs0 + 5.95, 22.9), "ACHI", 0.22, "E"); D.sim_bomba(L, (xs0 + 5.95, 21.9), "ACHI", 0.22, "E")
    L.text((xs0 + 6.3, 23.2), "BA1 (electrica 24 V, motor E) 16 m3/h", 0.09, "TEXTO"); L.text((xs0 + 6.3, 21.45), "BA2 (electrica 24 V, motor B) 16 m3/h", 0.09, "TEXTO")
    L.line((xs0 + 5.6, 22.4), (xs0 + 5.6, 22.9), "ACHI", "--", 1.5); L.line((xs0 + 5.6, 22.4), (xs0 + 5.6, 21.9), "ACHI", "--", 1.5)
    L.arrow((xs0 + 6.2, 22.9), (xs0 + 7.5, 22.9), "ACHI", 0.14, 1.5); L.text((xs0 + 7.6, 22.7), "-> NRV -> descarga de refrigeracion DN100\n(aguas abajo del bucle) -> espejo", 0.09, "TEXTO")
    L.text((xs0, 20.9), "BA4 (membrana 1,2 m3/h + separador 15 ppm -> TSL) aspira los ramales E1/E2/E3; 28 A c/u en BA1/BA2, sin banco dedicado", 0.09, "ACHI")
    L.text((xs0, 20.4), "EMERGENCIA (HSC 10.3.8): aspiracion DN65 del pique E3 -> valvula de inyeccion en la aspiracion de la bomba de agua de mar del motor [NV: fabricante]; plan B: BI1", 0.09, "ACHI")
    # incendio
    L.text((xs0, 19.7), "INCENDIO (rojo): 2 motobombas diesel autonomas, ninguna en E3 (HSC 7.7.5.1-.3)", 0.15, "INCE", bold=True)
    D.sim_bomba(L, (xs0 + 0.5, 18.7), "INCE", 0.22, "E"); L.text((xs0 + 0.5, 18.2), "BI1 (E1)\n25 m3/h\n400 kPa", 0.09, "TEXTO", "center", "top")
    D.sim_bomba(L, (xs0 + 9.3, 18.7), "INCE", 0.22, "E"); L.text((xs0 + 9.3, 18.2), "BI2 (E5)\n25 m3/h\n400 kPa", 0.09, "TEXTO", "center", "top")
    L.line((xs0 + 0.75, 18.7), (xs0 + 9.05, 18.7), "INCE", "-", 3.4); L.text((xs0 + 3.0, 18.9), "COLECTOR DN65 sobre cubierta, 400 kPa", 0.1, "TEXTO")
    for k, (xx, tag) in enumerate(((xs0 + 2.4, "VA-A (x 7,6)"), (xs0 + 6.8, "VA-B (x 12)"))):
        D.sim_valvula(L, (xx, 18.7), "bola", 0.09); L.text((xx, 18.25), tag, 0.09, "TEXTO", "center", "top")
    for k, tag in enumerate(("H3", "H1", "H2")):
        xx = xs0 + 1.4 + k * 3.0; L.line((xx, 18.7), (xx, 17.1), "INCE", "-", 2.2); D.sim_hidrante(L, (xx, 16.9), "INCE", 0.18); L.text((xx, 16.5), f"{tag} DN40\nmanguera Ø38x15 m\nlanza 12,5 m3/h", 0.09, "TEXTO", "center", "top")
    L.text((xs0, 15.4), "BI1: tanque 15 L, bateria 12 V 50 Ah propia, escape DN40 humedo, ventilacion 2 x DN150. Las aisladoras seccionan el colector en 3 tramos.", 0.09, "INCE")
    L.text((xs0, 15.0), "LASTRE: NO APLICA. Delta fijo; +1 t = +21 kW (2,1 %); HSC 10.4.1/10.4.2: sin lastre en tanques de combustible, trasiego aislado (A3-239).", 0.09, "TEXTO")
    leyenda_lineas(L, xs0, 14.5, [("ACHI", "--", 2.4, "achique DN50/DN65 (Al 5083)"), ("ACHI", ":", 2.0, "aspiracion de emergencia DN65"), ("INCE", "-", 3.0, "incendio DN65 (Al 5083), 400 kPa"), ("ESCAPE", "-", 1.6, "escape humedo DN40 de BI1/BI2")])
    f = [["BA1/BA2", "bombas de achique ELECTRICAS 24 V autocebantes\n(frente del motor, x 9,15-9,55), sin PTO", "bronce", "50", "autocebante", "16 m3/h\n(2,26 m/s)", "42-52 kPa, 28 A"],
         ["BI1/BI2", "motobombas diesel 7-8 kW autonomas (E1 y E5)\ntanque 15 L, bateria 12 V 50 Ah, 146 kg c/u", "bronce / inox", "65", "autocebante", "25 m3/h", "400 kPa, eje 5,1-6,2 kW"],
         ["BA4+SEP", "membrana 1,2 m3/h 24 V + separador\n15 ppm (E2 babor, a BH1)", "bronce/Al", "25", "membrana", "1,2 m3/h", "15 ppm [NV]"],
         ["B_COL", "colector de achique E1-E3, bajo piso y 0", "Al 5083 Ø57x3", "50", "--", "14,1 req.", "v 2 m/s"],
         ["VR/3V", "6 valvulas de aspiracion 3 vias + 8 de\nramal con retencion (ramales DI 32-40)", "bronce", "32-65", "3 vias /\nretencion", "--", "PN 10"],
         ["I_COL", "colector de incendio sobre cubierta\n(21,5 m con subidas de BI1/BI2 y ramal H3)", "Al 5083 Ø76x3", "65", "--", "25 m3/h", "dp 14-18 kPa"],
         ["VA-A/B", "2 valvulas aisladoras de cubierta (x 7,6 y 12)\nque seccionan el colector (HSC 7.7.5.3)", "bronce", "65", "bola/mariposa", "--", "PN 16"],
         ["H1-H3", "hidrantes + manguera Ø38 x 15 m +\nlanza (14,4 mm a 250 kPa)", "bronce / lona", "40", "boca de\nincendio", "12,7 m3/h c/u", "250 kPa en lanza"],
         ["NRV-A", "retencion de cierre positivo en la\ndescarga de achique (B_D)", "bronce", "50", "retencion", "--", "PN 10"],
         ["LS-E/B", "8 flotadores de sentina + panel de\nalarmas en timonera (consola x 12,2-12,9)", "inox/PP", "--", "--", "--", "24 V"],
         ["CO2", "2 cilindros 45 kg en cofre de cubierta\n(C4, sin cambio)", "acero", "--", "--", "--", "[C4]"]]
    tabla_simbolos(L, xs0 - 0.2, 12.3, f, colw=(1.0, 3.5, 1.5, 0.9, 1.3, 1.3, 1.5), h=0.095)
    notas(L, 0.7, 6.4, [
        "1. HSC 10.3.6: colector d = 25 + 1,68 sqrt(L (B+D)) = 46,6 mm -> DN50; BA1/BA2 electricas de 16 m3/h dan 2,26 m/s en DN50 (>= 2,0 de 10.3.5; >= 14,1 m3/h): el caudal real es el nominal (A4-244). BA1+BA2 = 32 m3/h = 66 % de la rotura de un DN100 (48,2 m3/h): NO la igualan (A4-253); con la valvula cerrada a 60 s se achican 0,80 m3 en 1,5 min; sin cerrar, ingreso neto +16 m3/h. 400 kPa en BI1/BI2 cubre 358-391 kPa necesarios con 250 kPa en la lanza (250 kPa = criterio propio de A4, HSC 7.7.5 no fija presion; A4-254); por la aspiracion DN65 de emergencia da mas.",
        "2. HSC 10.3.8: la aspiracion de emergencia se conecta a la mayor bomba de accionamiento a motor que NO sea de achique: bomba de agua de mar de cada motor (valvula de inyeccion + antirretorno + DN65) [NV: aceptacion del fabricante]; plan B: BI1. HSC 7.7.5.1/.2: BI1 (E1) y BI2 (E5) con motor, combustible y arranque propios: fuentes independientes, ninguna en E3.",
        "3. HSC 7.7.5.3: con fuego en E3 el colector de cubierta no atraviesa ningun espacio de maquinas; las aisladoras VA-A (x 7,6) y VA-B (x 12) seccionan el colector. Canaletas rasantes con tapa y rampa: CAN-1 banda de embarco de popa x 2,3-7,0; CAN-2 puerta S_LAT_E x 10,15-10,95 (umbral 0,484 m); CAN-3 cruce de popa de BI1 a H3 (x 1,85-2,05, y -1,95...+0,62; el colector NO cruza E1 bajo cubierta: escape a |y| 1,00 z 2,00 y 0,06 m de holgura).",
        "4. Cada descarga al espejo con retencion de cierre positivo; B_D de achique une a la descarga de refrigeracion aguas abajo del bucle (51,5 + 16 m3/h en DN100: 2,4 m/s): 2 pasacascos DN100 en el espejo (sin la DN65 de BA3). BI1/BI2 se prueban por un hidrante (manguera), sin descarga propia.",
        "5. Sentinas: BA4 aspira los ramales E1/E2/E3 y descarga por el separador de 15 ppm a TSL; flotadores de sentina en E1-E3 con alarma en timonera; conexion a tierra de aceite/sentinas: MARPOL / Ord. 8/99 [NV].",
        "6. BI1 (E1, x 1,30-2,00, y 0,30-0,75): acceso al servo E 0,62 m y a la cara de BI1 0,74 m (c06 R6e); BI2 (E5): hueco del modulo de estiba de estribor (y 0,45-0,90; A4 y 0,30-0,75 chocaba con el modulo y achicaba el pasillo central a 0,75 m). Arranque electrico local y manual; pulsador de arranque remoto en timonera recomendado para BI2 (local cerrado) [practica, EST].",
        "7. Lastre: NO APLICA (HSC 10.4); la compensacion de escora se hace por consumo alternado de combustible (A3-239). Fuentes: HSC Code 2000 7.7.5, 10.2, 10.3, 10.4, 10.10 (leido); Ord. 5/03 Ap. I 1.3.13 (leida por A4); Ord. 3/05 [NV]; ABS HSC Parte 4 [NV]. Pesos C5 canonicos v3 +919 kg sin escape (+366 kg escape con waterlift): ver c5_245_revision.txt."], ancho=19.5)
    L.save(os.path.join(OUT, "C5_04_achique_lastre_incendio"))

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for f in (plano1, plano2, plano3, plano4): f()
    print("planos en", OUT)
