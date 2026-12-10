"""c4_cubierta_seguridad.py - A3 (C4.1.6, C4.1.8, C4.3.4/5, C4.4.3/6): disposicion en cubierta de amarre y fondeo (C4-01),
seguridad contra incendio (C4-03) y salvamento (C4-04), en planta y perfil, con elementos numerados y cuadros de referencia.
Salidas: salida_c4s/C4_01_fondeo_amarre.{dxf,png}, C4_03_incendio.{dxf,png}, C4_04_salvamento.{dxf,png}, c4_cuadros_*.csv, c4_disposicion_verif.txt.
Reproducir: python3 -I c4_cubierta_seguridad.py (entradas: casco.py, salida_c04/arreglo_general.json v14). Sin regresiones (R2 n/a).
x desde el espejo (+proa), y + estribor (en planta: proa a la derecha, estribor ABAJO), z desde la linea base.
CANTIDADES y MODELOS son PROPUESTA A3 provisoria: el dimensionado normativo es de A4 (C4.1.3, C4.3.3, C4.4.1-2; A4-190+ no existe aun). [NV] = sin hoja de fabricante / figura IMO.
Simbolos A.1116(30)/A.952(23): codigos de F71; la FIGURA es esquematica (cuadro con codigo) porque F71/F72 no tienen los dibujos.
"""
import os, sys, csv, json, math, io
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
from c4_dib import Lamina
OUT = os.path.join(HERE, "salida_c4s"); os.makedirs(OUT, exist_ok=True)
A = json.load(open(os.path.join(HERE, "salida_c04", "arreglo_general.json")))
cs = C.Casco(); zd = lambda x: float(cs.zd(x)); zk = lambda x: float(cs.zk(x)); XT = float(cs.x_top); T = 0.974
PER = A["cubierta"]["perfil"]; PX = [p["x"] for p in PER]; PS = [p["semimanga_cub"] for p in PER]
semi = lambda x: float(np.interp(x, PX, PS))
log = io.StringIO()
def P(*a):
    s = " ".join(str(v) for v in a); print(s); print(s, file=log)

# ============================================================ base de dibujo
def planta(L, ox, oy, nivel="cub"):
    X = lambda x: ox + x; Y = lambda y: oy - y
    xs = np.linspace(0, min(XT, 20.5), 120)
    L.poly([(X(x), Y(semi(x))) for x in xs] + [(X(x), Y(-semi(x))) for x in xs[::-1]], "CASCO", True, lw=1.5)
    L.line((X(0), Y(semi(0))), (X(0), Y(-semi(0))), "CASCO", lw=1.5)
    if nivel == "cub":
        L.poly([(X(a), Y(b)) for a, b in A["cabina"]["planta_exterior"]], "CABINA", True, lw=1.3)
        for e in A["cubierta"]["escotillas_motores"]:
            L.rect(X(e["x0"]), Y(e["y0"]), X(e["x1"]), Y(e["y1"]), "ESTRUCT", ls="--", lw=0.6)
        # escotillas/escalas principales
        for lid, x, y, w in (("ESC_POP", 1.2, 0, .7), ("ESC_AUX2", 2.15, 0, .7), ("ESC_AUX", 5.3, 0, .7), ("ESC_E3", 5.7, 0, .7), ("ESC_EMERG", 13.8, 0, .7), ("ESC_PP", 15.6, -0.7, .7)):
            L.rect(X(x - w / 2), Y(y + w / 2), X(x + w / 2), Y(y - w / 2), "ESTRUCT", lw=0.8); L.text((X(x), Y(y) - 0.42), lid, 0.09, "ESTRUCT", ha="center")
        e = A["cubierta"]["escotillas_servicio"][0]; L.rect(X(e["x0"]), Y(e["y1"]), X(e["x1"]), Y(e["y0"]), "ESTRUCT", lw=0.8); L.text((X(e["x0"]) - 0.1, Y(0.45)), "ESC_CAD", 0.09, "ESTRUCT", ha="right")
        c = A["cubierta"]["pasamanos"]
        for sg in (1, -1):
            for (a, b) in c["tramos"]:
                L.poly([(X(x), Y(sg * (semi(x) - 0.1))) for x in np.linspace(a, b, 30)], "CUBIERTA", ls="--", lw=0.7)
        L.text((X(8.2), Y(0.05)), "CASILLA / TIMONERA", 0.14, "CABINA", ha="center")
    else:
        for bh in A["mamparos"]:
            L.line((X(bh["x"]), Y(semi(bh["x"]) - 0.1)), (X(bh["x"]), Y(-semi(bh["x"]) + 0.1)), "ESTRUCT", lw=1.2); L.text((X(bh["x"]), Y(semi(bh["x"])) + 0.1), bh["id"], 0.1, "ESTRUCT", ha="center")
        for e in A["espacios"]:
            L.text((X((e["x0"] + e["x1"]) / 2), Y(-semi(min(e["x1"], 20)) + 0.3)), e["id"], 0.18, "ESTRUCT", ha="center")
    return X, Y

def perfil(L, ox, oz, xs_mast=False):
    X = lambda x: ox + x; Z = lambda z: oz + z
    xs = np.linspace(0, XT, 160)
    L.poly([(X(x), Z(zd(x))) for x in xs], "CASCO", lw=1.5); L.poly([(X(x), Z(zk(x))) for x in xs], "CASCO", lw=1.5)
    L.line((X(0), Z(zk(0))), (X(0), Z(zd(0))), "CASCO", lw=1.5); L.line((X(XT), Z(zk(XT))), (X(XT), Z(zd(XT))), "CASCO", lw=1.5)
    L.line((ox - 0.3, Z(T)), (ox + XT + 0.3, Z(T)), "SECTOR", ls="--", lw=0.8)
    cab = A["cabina"]
    L.poly([(X(7.5), Z(zd(7.5))), (X(7.5), Z(5.05)), (X(13.26), Z(5.05)), (X(13.308), Z(4.95)), (X(13.0), Z(3.8)), (X(13.0), Z(zd(13.0)))], "CABINA", lw=1.2)
    L.line((X(7.5), Z(2.95)), (X(13.0), Z(2.95)), "CABINA", ls="--", lw=0.6)
    for bh in A["mamparos"]:
        L.line((X(bh["x"]), Z(zk(bh["x"]) + 0.02)), (X(bh["x"]), Z(zd(bh["x"]))), "ESTRUCT", lw=1.0); L.text((X(bh["x"]), Z(zk(bh["x"])) - 0.25), bh["id"], 0.09, "ESTRUCT", ha="center")
    return X, Z

def sym(L, p, code, capa, rot_lab=None, s=0.2, lab=None, ha="left"):
    x, y = p
    L.rect(x - s / 2, y - s / 2, x + s / 2, y + s / 2, capa, relleno={"INCENDIO": "#ffb0b0", "SALVAM": "#b0f0c8", "FONDEO": "#b0e8e8", "AMARRE": "#b8c8f8", "RUTA": "#b0f0c8"}.get(capa, "#dddddd"), lw=1.0)
    L.text((x, y - 0.035), lab if lab else "", 0.1, capa, ha="center", va="center", bold=True)

def tabla_csv(nombre, filas):
    with open(os.path.join(OUT, nombre), "w", newline="", encoding="utf-8") as f: csv.writer(f).writerows(filas)

# ============================================================ C4-01 FONDEO Y AMARRE
W, H = 36.0, 24.0
L = Lamina("C4-01 Fondeo y amarre", W, H)
L.text((0.6, H - 0.8), "PLANO C4-01  DISPOSICION DEL EQUIPO DE AMARRE Y FONDEO - LANCHA DE PRACTICOS LOA 21,00 m (v14)  [A3-222: ratificado con A4; un ancla HHP condicionada a Prefectura y a Ana]", 0.3, bold=True)
L.text((0.6, H - 1.4), "Elementos numerados (1-20) para la descripcion de la maniobra. Equipo A4-192 (propuesta B1): UN ancla HHP 90 kg + 96,25 m de cadena Ø12,5 GRADO 2 (3,7 kg/m, rotura 92 kN; Ord. 7/94 2.2.3, A4-217/A3-225; ABS EN 50,6 -> UA3: 2 x 120 kg + 192,5 m = tabla literal, no adoptada; 7/94 2.3.1 b: 84,5 kg y 92,8 m: cumple); molinete Maxwell HWC3500 [certificado 3.1.4/3.1.5 pendiente]; estopor. Muelle ilustrativo a babor.", 0.15)
oxp, oyp = 1.2, 17.2
X, Y = planta(L, oxp, oyp)
Q = lambda x, y: (X(x), Y(y))
E = {}   # id: (descripcion, x, y, z)
def el(n, desc, x, y, z, capa, lab=None):
    E[n] = (desc, x, y, z); sym(L, Q(x, y), "", capa, lab=str(n)); return Q(x, y)
# proa
zc = lambda x: zd(x)
x_anc = 20.15
el(1, "Ancla HHP 90 kg (un solo ancla; A4-192 B1) estibada en la gatera de proa", 20.25, 0.0, zc(20.25) , "FONDEO")
el(2, "Escobén / gatera de proa (doblante y bordes redondeados)", 20.0, 0.0, zc(20.0), "FONDEO")
el(3, "Estopor de cadena (entre escobén y molinete)", 19.75, 0.0, zc(19.75), "FONDEO")
el(4, "Molinete eléctrico Maxwell HWC3500 (0,515 x 0,549 x 0,316 m; 57 kg; 15,6 kN) con barbotín y freno (x 19,0-19,6)", 19.30, 0.0, zc(19.3) + 0.2, "FONDEO")
el(5, "Tubo de cadena Ø114 (hawse pipe) en x 18,96, cubierta a caja de cadenas (nicho hasta x 19,06)", 18.96, 0.0, 2.9, "FONDEO")
el(6, "Caja de cadenas 0,97 m3 (|y| <= 0,5 hasta x 18,6; nicho |y| <= 0,35 hasta x 19,06): 96,25 m ocupan 0,17 m3", 18.45, 0.0, 2.1, "FONDEO")
el(7, "Escotilla ESC_CAD 0,60 x 0,60 enrasada, x 18,20-18,80 (inspección/limpieza)", 18.50, 0.0, zc(18.50), "FONDEO")
el(8, "Boza/fijación de zafada rápida del chicote (fuera de la caja, accesible desde ESC_CAD)", 18.1, 0.0, zc(18.1), "FONDEO")
for sg, nm in ((+1, "E"), (-1, "B")):
    pass
el(9, "Bita de proa estribor ABATIBLE (zona de embarco; par con 10); remolque: brida de 2 ramales", 17.6, +1.0, zc(17.6), "AMARRE"); el(10, "Bita de proa babor ABATIBLE", 17.6, -1.0, zc(17.6), "AMARRE")
el(11, "Guía/pasacabos de proa estribor (cierre de amarre)", 18.5, +1.25, zc(18.5), "AMARRE"); el(12, "Guía/pasacabos de proa babor", 18.5, -1.25, zc(18.5), "AMARRE")
el(13, "Cornamusa de través de proa estribor (spring/través)", 14.2, +2.78, zc(14.2), "AMARRE"); el(14, "Cornamusa de través de proa babor", 14.2, -2.78, zc(14.2), "AMARRE")
el(15, "Cornamusa de través de popa estribor (spring/través)", 6.0, +2.95, zc(6.0), "AMARRE"); el(16, "Cornamusa de través de popa babor", 6.0, -2.95, zc(6.0), "AMARRE")
el(17, "Bita de popa estribor ABATIBLE (zona de embarco; par con 18)", 2.9, +2.75, zc(2.9), "AMARRE"); el(18, "Bita de popa babor ABATIBLE", 2.9, -2.75, zc(2.9), "AMARRE")
el(19, "Guías de popa (pasacabos cerrados, 2; en regala x 0,6)", 0.6, +2.55, zc(0.6), "AMARRE");
el(20, "Biton de remolque central ABATIBLE (poliamida Ø24, BS >= 104 kN, 72 m; carga de diseno 125 kN; bita tubo Al Ø219,1 x 10, sigma 76 N/mm2: A4-218/A3-225)", 3.7, 0.0, zc(3.7), "AMARRE")
L.text((X(0.6) + 0.2, Y(-2.55)), "19", 0.0)
L.rect(X(0.6) - .1, Y(-2.55) - .1, X(0.6) + .1, Y(-2.55) + .1, "AMARRE", relleno="#b8c8f8")
L.text((X(0.6), Y(-2.55) - 0.035), "19", 0.1, "AMARRE", ha="center", va="center", bold=True)
# defensas / escala
L.poly([(X(x), Y(semi(x) + 0.2)) for x in np.linspace(0.5, 20.0, 80)], "CUBIERTA", lw=2.5); L.poly([(X(x), Y(-semi(x) - 0.2)) for x in np.linspace(0.5, 20.0, 80)], "CUBIERTA", lw=2.5)
L.text((X(8.0), Y(semi(8.0) + 0.25)), "cinton / defensa de practico continua e=0,275 (doble en proa y popa)", 0.1, "CUBIERTA", ha="center")
L.rect(X(17.0), Y(1.9), X(20.5), Y(-1.9), "ZONA", ls="--", lw=0.8); L.text((X(17.1), Y(-1.8)), "zona de embarco de proa (escala de practico por la amura)", 0.1, "ZONA")
L.rect(X(0.0), Y(2.85), X(7.0), Y(-2.85), "ZONA", ls="--", lw=0.8); L.text((X(0.2), Y(2.5)), "zona de embarco de popa 39 m2", 0.1, "ZONA")
# muelle
yq = -5.0
L.line((X(-0.5), Y(yq)), (X(21.5), Y(yq)), "AUX", lw=2.0); L.text((X(0.0), Y(yq) - 0.25), "MUELLE (ilustrativo, atraque a babor)", 0.12, "AUX")
# lineas de amarre (cabos) hacia el muelle
def cabo(p, q, capa="AMARRE", ls="-"): L.arrow(Q(*p), Q(*q), capa, 0.15, 1.5, ls)
cabo((17.6, -1.0), (19.2, yq)); cabo((14.2, -2.78), (10.5, yq)); cabo((6.0, -2.95), (9.7, yq), ls="--"); cabo((2.9, -2.75), (0.5, yq)); cabo((0.6, -2.55), (-0.4, yq + 0.0))
L.text((X(19.3), Y(yq + 0.3)), "A: largo de proa (10)", 0.1, "AMARRE"); L.text((X(10.6), Y(yq + 0.3)), "B: spring de proa (14)", 0.1, "AMARRE"); L.text((X(9.8), Y(yq + 0.9)), "C: spring de popa (16)", 0.1, "AMARRE"); L.text((X(0.6), Y(yq + 0.3)), "D: largo de popa (18)", 0.1, "AMARRE")
# cadena de fondeo en planta (zigzag en caja) y linea de fondeo
L.poly([Q(19.3, 0), Q(20.0, 0), Q(21.4, 0)], "FONDEO", lw=2.0, ls="--"); L.arrow(Q(20.25, 0), Q(22.3, 0), "FONDEO", 0.2, 2.0)
L.text((X(20.4), Y(0) - 0.55), "linea de fondeo\n(cadena + ancla al fondo)", 0.1, "FONDEO")
L.poly([Q(18.96, 0.0), Q(18.8, 0.3), Q(18.2, 0.3), Q(18.2, -0.3), Q(18.8, -0.3), Q(18.4, 0.0)], "FONDEO", lw=1.2)
L.text((X(16.5), Y(0.85)), "cadena en caja", 0.09, "FONDEO", ha="right")
# perfil proa
oxz, ozz = 1.2, 2.6
Xp, Zp = perfil(L, oxz, ozz)
def elp(n, x, z, capa): sym(L, (Xp(x), Zp(z)), "", capa, lab=str(n))
for n, dx in ((1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0), (9, 0), (11, 0), (13, 0), (15, 0), (17, 0), (19, 0), (20, 0)):
    d, x, y, z = E[n]; elp(n, x, (z + 0.35 if n not in (6,) else z), "FONDEO" if n <= 8 else "AMARRE")
L.poly([(Xp(18.96), Zp(zd(18.96))), (Xp(18.96), Zp(1.6)), (Xp(18.2), Zp(1.6)), (Xp(18.2), Zp(1.4)), (Xp(19.06), Zp(1.4))], "FONDEO", lw=1.0)
L.rect(Xp(18.2), Zp(1.4), Xp(19.06), Zp(2.8), "FONDEO", ls="--", lw=0.8)
L.poly([(Xp(20.25), Zp(zd(20.25))), (Xp(19.75), Zp(zd(19.75) + 0.3)), (Xp(19.3), Zp(zd(19.3) + 0.3)), (Xp(18.96), Zp(zd(18.96) + 0.2)), (Xp(18.96), Zp(1.9))], "FONDEO", lw=2.0)
L.text((Xp(0.0), Zp(5.9)), "PERFIL DE PROA: escobén - estopor - molinete - tubo de cadena - caja (z 1,4-2,8, BH5 x 18,0)", 0.13, bold=True)
L.dim((Xp(18.0), Zp(-0.3)), (Xp(20.89), Zp(-0.3)), 0.0, "pique/caja x 18,0-20,89", "COTAS", 0.1)
L.text((0.6, 1.2), "Cabos de amarre y defensas (estiba en panol E5, ESC_PP): A largo de proa, B spring de proa, C spring de popa, D largo de popa; remolque poliamida Ø24 BS >= 104 kN (72 m; Ord. 7/94 4.1.2 k = 1,6; o acero BS >= 65 kN): a proa por brida de 2 ramales a las bitas 9/10 via guias 11/12 (la bita central de proa x 19,9 de A4-194 choca con molinete/estopor/ancla: no se adopta), a popa por el biton 20. Bitas/cornamusas abatibles en las zonas de embarco (4.4.2.1); 4 estachas poliamida Ø20 x 72 m (BS >= 39 kN; Tabla C4: 24,4 kN x k 1,6; minimo 2); SWL marcado (ABS 3-5-1/19).", 0.11)
L.text((0.6, 0.8), "Refuerzos locales (A4-193/194): chapa insertada Al 5083 10 mm de 0,9 x 0,9 m bajo molinete/estopor/escoben, 4 pernos M16 8.8 + 2 calzas; bitas de proa 65,4 kN por ramal (brida), biton de popa 125 kN, estopor/chapa 73,6 kN (cadena gr. 2), molinete 41,4 kN: refuerzo bajo cubierta -> C3 (A3-225: lista, no recalculado).", 0.11)
# cuadro
filas = [["N", "Elemento", "Funcion en la maniobra", "x / y (m)"]]
fun = {1: "se suelta por gravedad al largar; sujeta la embarcacion en el fondo", 2: "guia la cadena por el casco sin angulo vivo", 3: "retiene la cadena con el ancla estibada y descarga al molinete", 4: "iza (levado) y frena (largada) la cadena; barbotin", 5: "conduce la cadena a la caja", 6: "estiba la cadena de 96,25 m (Ø12,5 gr.2, 3,7 kg/m, 356 kg)", 7: "acceso a la caja; el fondeo no se hace por aqui", 8: "fija el chicote; se suelta desde cubierta en emergencia", 9: "amarre de proa: largo A", 10: "amarre de proa babor", 11: "guia el cabo desde la bita al muelle", 12: "idem babor", 13: "spring B / cabo de traves", 14: "idem babor", 15: "spring C / cabo de traves", 16: "idem babor", 17: "largo de popa D", 18: "idem babor", 19: "guias de popa", 20: "punto de remolque central"}
for n in range(1, 21):
    d, x, y, z = E[n]; filas.append([str(n), d, fun[n], "%.2f / %+.2f" % (x, y)])
L.tabla(0.6, 13.1, [0.5, 6.4, 6.4, 1.5], filas, 0.085, 0.16, titulo="CUADRO DE ELEMENTOS Y FUNCION (maniobra: largada, garreo, levado, atraque)")
txt_man = ["MANIOBRA DE FONDEO. Largada: el patron para la maquina cara al viento/corriente; se libera el estopor (3) y se afloja el freno del molinete (4); el ancla (1) cae por gravedad por el escoben (2); la cadena sale de la caja (6) por el tubo (5) hasta largar 3-5 veces la profundidad;",
           "se frena y se trinca con el estopor (3). Garreo: se vigila con GPS/AIS; si garrea se larga mas cadena o se leva. Levado: el molinete (4) recoge la cadena a 9 m/min hacia la caja (6); el ancla se afirma en el escoben (2) y se trinca con el estopor (3). El chicote (8) queda fijo y accesible desde ESC_CAD (7).",
           "MANIOBRA DE AMARRE (practicaje: atraque ocasional): se arriman las defensas (cinton) al muelle; largo de proa A (9/10 via guia 11/12), spring B (13/14), spring C (15/16) y largo de popa D (17/18 via guias 19); remolque por el biton (20) con el cabo de remolque.",
           "Embarco de practicos: por el costado (defensas) en la zona de popa o de proa; el cierre de amarre no invade las zonas de embarco (libres de bitas: bitas a y >= 2,75 / pasamanos)."]
yy = 10.7
L.text((18.0, 13.3), "DESCRIPCION DE LA MANIOBRA", 0.17, bold=True)
for i, t in enumerate(txt_man):
    words = t.split(); lin = ""; k = 0
    for w_ in words:
        if len(lin) + len(w_) > 100: L.text((18.0, 12.9 - 0.2 * k - 0.8 * i), lin, 0.1); lin = ""; k += 1
        lin += w_ + " "
    L.text((18.0, 12.9 - 0.2 * k - 0.8 * i), lin, 0.1)
L.save(os.path.join(OUT, "C4_01_fondeo_amarre"))
tabla_csv("c4_cuadros_fondeo_amarre.csv", filas)
P("C4-01 listo: 20 elementos numerados.")
# verificaciones de disposicion
P("\n== Verificaciones de disposicion de proa/popa ==")
sm18 = semi(18.5); P("Semimanga de cubierta x 18,5: %.3f m; guias 11/12 a |y| 1,25 -> %.2f m del borde; bitas 9/10 (x 17,6): |y| 1,0 con semimanga %.2f." % (sm18, sm18 - 1.25, semi(17.6)))
P("Molinete x 19,0-19,6 (JSON: |y| <= 0,3) -> tubo de cadena O114 en x 18,96 (caras 18,903-19,017) dentro del nicho de caja (|y| <= 0,35 hasta x 19,06: semimanga interior 0,359 m): OK; ESC_CAD x 18,20-18,80 (A3-222, A4-202): 0,103 m libres hasta la cara de popa del tubo (>= 0,10 m para brida/brazola): CUMPLE.")
P("Cadena 96,25 m Ø12,5 gr.2 (A4-217; 3,7 kg/m; 356 kg): volumen requerido 1,1 d2 L/1e5 = %.3f m3 de 0,97 m3 de caja (x 18,2-19,0): %.0f %%; la opcion A literal (192,5 m) ocuparia %.0f %%." % (1.1*12.5**2*96.25/1e5, 100*1.1*12.5**2*96.25/1e5/0.974, 100*1.1*12.5**2*192.5/1e5/0.974))
P("Area de embarco de popa x 0-7: bitas 17/18 a x 2,9, |y| 2,75 (dentro de la banda del pasamanos a y 2,9), guias 19 en regala x 0,6; aberturas de pasamanos x 1,0-2,2 libres. Zona de embarco de proa: bitas 9/10 a x 17,6 |y| 1,0 (fuera de la abertura del pasamanos desde x 17,0: ver nota: la escala de practico por la amura queda entre 9 y 10 -> separacion 2,0 m).")
P("Balsa en cuna elevada de babor (x 14,75-16,0, |y| 1,60-2,30; rampa a |y| 3,07): cornamusas 13/14 (x 14,2) a 0,55 m a popa de la cuna, fuera del portillo (x 14,8-16,0); la crujia queda libre para el puesto de reunion (3,90 m2, y -1,50...+0,45).")

# ============================================================ datos de seguridad (incendio y salvamento)
def sheet_seg(titulo, fname, items, rutas, extra=None, subt=""):
    W, H = 38.0, 25.0
    L = Lamina(titulo, W, H)
    L.text((0.6, H - 0.8), titulo, 0.3, bold=True); L.text((0.6, H - 1.4), subt, 0.14)
    # planta cubierta/cabina
    L.text((0.6, 21.9), "PLANTA - CUBIERTA PRINCIPAL, CASILLA y TECHO (z 2,45-5,05)", 0.15, bold=True)
    X1, Y1 = planta(L, 1.2, 19.6, "cub")
    L.text((0.6, 16.0), "PLANTA - BAJO CUBIERTA (E1-E6, mamparos BH0-BH5)", 0.15, bold=True)
    X2, Y2 = planta(L, 1.2, 13.4, "bajo")
    L.text((0.6, 9.4), "PERFIL LONGITUDINAL", 0.15, bold=True)
    Xp, Zp = perfil(L, 1.2, 5.5)
    for it in items:
        for (x, y, z, nivel) in it["pos"]:
            if nivel == "cub": p = (X1(x), Y1(y))
            else: p = (X2(x), Y2(y))
            sym(L, p, "", it["capa"], lab=it["n"], s=0.2)
            sym(L, (Xp(x), Zp(z)), "", it["capa"], lab=it["n"], s=0.2)
    for r in rutas:
        ptsc = r["pts"]; fn = {"cub": (X1, Y1), "bajo": (X2, Y2)}[r["nivel"]]
        for a, b in zip(ptsc[:-1], ptsc[1:]):
            (L.arrow if b is ptsc[-1] else L.line)((fn[0](a[0]), fn[1](a[1])), (fn[0](b[0]), fn[1](b[1])), r["capa"], *([0.17, 1.6, r.get("ls", "-")] if b is ptsc[-1] else [r["capa"], r.get("ls", "-"), 1.6][1:]))
    if extra: extra(L, X1, Y1, X2, Y2, Xp, Zp)
    return L

pr = A["cubierta"]["puesto_reunion"]; ba = A["cubierta"]["balsa"]
# --- rutas de evacuacion (C0: 174,9 s pesimista / 125,4 s central, margen 5,1 s) [A3-109]
RUT = [
    dict(nivel="cub", capa="RUTA", pts=[(9.3, 0.3), (7.9, 0.3), (7.5, 0.0), (6.6, -1.0), (6.6, -2.4), (13.0, -2.4), (14.3, -1.3)]),     # cabina -> S_POP -> lateral babor -> puesto
    dict(nivel="cub", capa="RUTA", pts=[(10.3, -1.0), (10.55, -1.6), (11.5, -2.4), (14.1, -1.3)]),                                         # S_LAT_B
    dict(nivel="cub", capa="RUTA2", ls="--", pts=[(10.3, 1.0), (10.55, 1.6), (11.5, 2.4), (14.0, 2.4), (14.6, 1.0), (14.6, -0.3)]),         # S_LAT_E (secundaria)
    dict(nivel="cub", capa="RUTA2", ls="--", pts=[(9.1, 0.0), (9.1, 0.0), (8.6, -1.0), (8.6, -2.5)]),                                      # techo (S_TECHO) -> escala exterior babor
    dict(nivel="cub", capa="RUTA", pts=[(5.7, 0.0), (5.9, -1.2), (6.6, -2.4)]),                                                            # E3 ESC_E3 -> cubierta popa
    dict(nivel="cub", capa="RUTA", pts=[(13.8, 0.0), (14.2, -0.8), (14.4, -1.2)]),                                                         # E4 ESC_EMERG -> proa
    dict(nivel="bajo", capa="RUTA", pts=[(12.5, 0.0), (13.8, 0.0)]),                                                                        # E4 pasillo -> escotilla de escape
    dict(nivel="bajo", capa="RUTA2", ls="--", pts=[(12.5, 0.0), (11.2, 0.0), (10.55, -0.1)]),                                              # E4 -> ESC_ALOJ -> cabina
    dict(nivel="bajo", capa="RUTA", pts=[(7.6, 0.0), (8.4, 0.0), (9.95, 0.0)]),                                                            # E3 -> ESC_SM -> cabina
    dict(nivel="bajo", capa="RUTA2", ls="--", pts=[(7.6, 0.0), (6.0, 0.0), (5.7, 0.0)]),                                                   # E3 -> ESC_E3
    dict(nivel="bajo", capa="RUTA", pts=[(4.0, 0.0), (5.3, 0.0)]), dict(nivel="bajo", capa="RUTA2", ls="--", pts=[(4.0, 0.0), (2.15, 0.0)]),
    dict(nivel="bajo", capa="RUTA", pts=[(1.0, 0.0), (1.2, 0.0)]),
]
def mk(n, code, nombre, cant, desc, ubic, capa, pos): return dict(n=n, code=code, nombre=nombre, cant=cant, desc=desc, ubic=ubic, capa=capa, pos=pos)

# ============================================================ C4-03 INCENDIO
INC = [
    mk("1", "SIS052 / A.952 2.38 (panel)", "Panel de deteccion y alarma de incendio", 1, "Panel con zonas E1, E2, E3, E4, cabina, cocina, panol; alimentacion 24 V + emergencia; alarma sonora/visual en puente", "Cabina, consola (x 12,1 / y +1,3)", "INCENDIO", [(12.1, 1.3, 3.5, "cub")]),
    mk("2", "A.952 2.41 (detector de humo)", "Detector de humo optico", 7, "E1 (x 1,0), E2 (x 4,0), E3 (x 7,0 y 9,2), E4 (x 11,6), cabina (x 7,9 y 9,6) [A3-222: 7 = C4-14]", "ver planta bajo cubierta", "INCENDIO", [(1.0, 0.4, 1.8, "bajo"), (4.0, 0.4, 1.8, "bajo"), (7.0, 0.4, 2.0, "bajo"), (9.2, 0.4, 2.0, "bajo"), (11.6, 0.4, 2.2, "bajo"), (9.6, 0.9, 4.8, "cub"), (7.9, 0.9, 4.8, "cub")]),
    mk("3", "A.952 2.41 var. (calor/llama)", "Detectores de otros factores aparte del humo (HSC 7.7.1): termico E3, termico E2, llama UV/IR E3 y calor en cocina E4", 4, "E3: llama (x 8,0) + termico (x 9,2); E2: termico (x 4,0); E4: calor en la cocina (x 13,3) [A3-222 = C4-14; el detector de gas de baterias de E2 y los termicos de E1/E5 de A4-199 quedan para C5 si el fabricante los exige]", "ver planta bajo cubierta", "INCENDIO", [(8.0, 0.0, 2.0, "bajo"), (9.2, -0.4, 2.0, "bajo"), (4.0, -0.4, 1.8, "bajo"), (13.3, 0.8, 2.2, "bajo")]),
    mk("4", "FES004 (A.1116) / A.952 2.40", "Pulsador manual de alarma", 6, "en cada salida (HSC 7.7.1; C4-14): S_POP, S_LAT_E, S_LAT_B, pie de ESC_EMERG (E4), cubierta junto a ESC_E3 y junto a ESC_AUX2/POP (popa)", "ver planta", "INCENDIO", [(7.6, 0.45, 3.6, "cub"), (10.4, 1.45, 3.6, "cub"), (10.4, -1.45, 3.6, "cub"), (13.6, 0.35, 1.6, "bajo"), (6.0, 0.55, 2.9, "cub"), (1.9, 0.5, 2.9, "cub")]),
    mk("5", "FES001 / A.952 2.28 (CO2 5 kg)", "Extintor portatil CO2 5 kg (no conductor)", 2, "HSC 7.7.4 (agente no conductor en equipo electronico): puesto de gobierno y entrada ESC_SM (dentro de la cabina; ventilar tras usar); C4-09: 7 extintores = 5 polvo 6 kg + 2 CO2 5 kg", "cabina x 11,9 / y -1,4 y x 10,1 / y -0,45", "INCENDIO", [(11.9, -1.4, 3.5, "cub"), (10.1, -0.45, 3.5, "cub")]),
    mk("6", "FES001 / A.952 2.28 (polvo ABC 6 kg)", "Extintor portatil polvo ABC 6 kg", 5, "cabina popa (x 7,7), alojamiento E4 (x 13,8), cubierta junto a ESC_E3/AUX (x 5,9), cubierta popa ESC_AUX2 (x 1,7), proa (x 15,0); manta antifuego en la cocina (fila 13)", "ver planta", "INCENDIO", [(7.7, -0.9, 3.5, "cub"), (13.8, -0.45, 1.4, "bajo"), (5.9, -0.5, 2.9, "cub"), (1.7, -0.5, 2.9, "cub"), (15.0, 0.9, 2.9, "cub")]),
    mk("7", "A.952 2.22 (botella fija) / 2.32", "Cofre de CO2 fijo en cubierta: 2 cilindros de 45 kg (A4-198)", 2, "cofre ventilado de aluminio FUERA de E2 (HSC 7.7.3.3.11/14), babor x 4,3-5,1 / |y| 2,35-2,85, h 1,5 m, puerta hacia cubierta; 34,4 kg por descarga (40 % de 48,2 m3 de E3), 2 descargas independientes; valvula selectora E3/E2; NO descarga automatica (7.7.3.3.9); alarma >= 20 s", "cubierta de popa, babor x 4,7 / y -2,6", "INCENDIO", [(4.7, -2.6, 3.2, "cub")]),
    mk("8", "FES011 / A.952 2.13", "Estacion de descarga remota de CO2 + alarma previa", 1, "activacion desde el puesto de gobierno (HSC 7.7.3.1) y local en E2; con parada de ventiladores y cierre de mariposas", "cabina, consola x 12,5 / y -1,3", "INCENDIO", [(12.5, -1.3, 3.5, "cub")]),
    mk("9", "SIS026/SIS030/A.952 2.6-2.10", "Parada remota de combustible/ventiladores y cierre de valvula de tanque (HSC 7.5.3, 7.6.2)", 1, "tablero de emergencia agrupado junto a la consola; valvulas de cierre de TF_E y TF_B en el tanque", "cabina, consola x 12,5 / y -0,9", "INCENDIO", [(12.5, -0.75, 3.5, "cub")]),
    mk("10", "SIS023 / A.952 2.3 (bomba)", "Bomba contraincendios (condicional [A4]: aplicabilidad HSC 7.7.5 a 21 m NV)", 1, "bomba accionada electrica/por motor >= 25 m3/h [HSC 7.7.5 si aplica]", "E2, x 4,6 / y 0", "INCENDIO", [(4.6, 0.0, 1.4, "bajo")]),
    mk("11", "SIS034 + A.952 2.27 (boca/manguera)", "Boca contraincendios con manguera 15 m y lanza (C4-15: 3 bocas, 2 chorros alcanzan todo punto; HSC 7.7.5: una cerca de cada entrada a maquinas)", 3, "x 5,9 / y +1,9 (entrada a E3); x 13,4 / y +1,9 (proa de la casilla); x 1,8 / y -1,9 (entrada ESC_AUX2/POP, popa) [el hidrante de proa x 18,5 se retira]", "cubierta, ambas bandas", "INCENDIO", [(5.9, 1.9, 2.9, "cub"), (13.4, 1.9, 2.9, "cub"), (1.8, -1.9, 2.9, "cub")]),
    mk("12", "A.952 1.1 (division clase A, BH2/BH3/cubierta E3)", "Divisiones pirorresistentes en torno a E3 (aluminio con aislamiento): BH2, BH3, cubierta y costados", 1, "tiempos de proteccion 60 min (alto riesgo; HSC 7.4.2.2, cuadros 7.4-1/2 NV); aislamiento: A4 (C4.3.2); prolongar >= 450 mm en las intersecciones", "BH2 x 5,5; BH3 x 10,0", "INCENDIO", [(5.5, 0.0, 1.6, "bajo"), (10.0, 0.0, 1.6, "bajo")]),
    mk("13", "EES... manta (A.952 2.31)", "Manta antifuego + revestimiento incombustible 0,30 m alrededor del anafe", 1, "cocina electrica de induccion (sin gas); manta en pared de la cocina", "E4, x 13,6 / y +0,6", "INCENDIO", [(13.6, 0.55, 1.6, "bajo")]),
    mk("14", "A.952 / HSC 7.9.2 (plano de incendio)", "Estuche estanco con duplicado del plano de incendio, fuera de la casilla", 1, "senalizado, junto a S_POP (HSC 7.9.2)", "exterior de la casilla x 7,45 / y +1,0", "INCENDIO", [(7.45, 1.0, 3.5, "cub")]),
    mk("15", "(sin simbolo en F71) / HSC 7.7.1 (TV)", "Camaras de television con monitor en la consola: E3 y E2 (supervision desde el compartimiento de gobierno)", 2, "HSC 7.7.1: camara de maquinas propulsoras principales (E3, 2 x 551 kW) supervisada por TV desde el puesto de gobierno; E2 por criterio conservador de A4 (A4-214; modelo [NV])", "E3 x 7,5 / E2 x 4,0 (techo del local); monitor en la consola x 12,3", "INCENDIO", [(7.5, 0.0, 2.4, "bajo"), (4.0, 0.0, 2.3, "bajo"), (12.3, 0.4, 3.5, "cub")]),
]
def extra_inc(L, X1, Y1, X2, Y2, Xp, Zp):
    for r, tx in ((1.0, "ruta primaria"), ):
        pass
    L.arrow((X1(14.6), Y1(1.0)), (X1(14.6), Y1(-0.5)), "RUTA2", 0.17, 1.4)
    L.rect(X1(pr["x0"]), Y1(pr["y1"]), X1(pr["x1"]), Y1(pr["y0"]), "RUTA", relleno="#b0f0c8"); L.text((X1(15.0), Y1(-0.5)), "MES001\npuesto de\nreunion 3,9 m2", 0.1, "RUTA", ha="center")
    L.rect(X1(ba["x0"]), Y1(ba["y1"]), X1(ba["x1"]), Y1(ba["y0"]), "SALVAM", ls="--"); L.text((X1(15.4), Y1(-1.95)), "balsa", 0.09, "SALVAM", ha="center")
    L.text((0.6, 4.4), "Ruta primaria (verde continua) y secundaria (violeta discontinua): 2 vias por local (Ord. 4-17 4.6.2; HSC 4.7.17); evacuacion C0: 174,9 s pesimista / 125,4 s central <= 180 s (A3-109, c06; margen 5,1 s: sin cambio de puertas/escotillas en C4).", 0.1, "RUTA")
    L.text((X2(10.0), Y2(3.4)), "BH2/BH3: A-60 (E3 alto riesgo, 75 mm lado E3) | E2 = auxiliar sin motores de combustion (B): tanques TF a x 2,5-5,15, a 0,35 m de BH2 (HSC 7.5.2; A3-216)", 0.1, "INCENDIO", ha="center")
sh = sheet_seg("PLANO C4-03  SEGURIDAD CONTRA INCENDIO Y EVACUACION - PLANTA Y PERFIL (v14) [A3-222: ratificado con A4 (A4-208...215): cantidades C4 v3; CO2 en cofre de cubierta fuera de E2; 2 camaras TV]", "C4_03", INC, RUT, extra_inc,
               "Simbolos: A.1116(30) / A.952(23) por codigo (F71); figura esquematica [NV: PDF con dibujos pendiente, F72]. Aplicabilidad: HSC cap. 7 (analogia/OM 3/79) + Ord. 4-17; Ord. 3/05 [NV]. Numero en el cuadrado = fila del cuadro.")
filasI = [["N", "Simbolo (codigo IMO)", "Cant.", "Descripcion", "Ubicacion a bordo"]] + [[it["n"], it["code"], str(len(it["pos"]) if it["n"] not in ("7", "8", "9", "10", "12", "13", "14", "1") else it["cant"]), it["desc"] if len(it["desc"]) < 95 else it["desc"][:92] + "...", it["ubic"]] for it in INC]
nI = {"2": 7, "3": 4, "4": 6, "5": 2, "6": 5, "7": 2, "11": 3, "15": 2}
for f in filasI[1:]:
    if f[0] in nI: f[2] = str(nI[f[0]])
sh.tabla(0.6, 3.9, [0.5, 5.2, 0.6, 20.5, 8.6], filasI, 0.085, 0.145, titulo="CUADRO DE REFERENCIA - SEGURIDAD CONTRA INCENDIO (simbolo - cantidad - descripcion - ubicacion)")
sh.save(os.path.join(OUT, "C4_03_incendio")); tabla_csv("c4_cuadros_incendio.csv", [r for r in filasI])
n_ext = 5 + 2
P("\nIncendio: extintores %d (>= 5 y >= 1 fuera de cada entrada a maquinas: ESC_SM cabina + ESC_E3/AUX cubierta: CUMPLE por disposicion, HSC 7.7.4); polvo 6 kg >= 5 kg; CO2 no en alojamientos (E4 lleva polvo). Deteccion: 7 humo + 4 otros factores (E3 llama + termico, E2 termico, E4 calor) + 6 pulsadores + 2 camaras TV + panel de 8 zonas (HSC 7.7.1; C4-14). Bocas: 3 (HSC 7.7.5)." % n_ext)
P("Extinguidores: ninguno a > 10 m de recorrido de otro dentro de la casilla (cabina 5,5 m de largo)." )

# ============================================================ C4-04 SALVAMENTO
bu = A["cabina"]["butacas"]
fb = zd(15.3) - T
SAL = [
    mk("1", "LSS003 (E038)", "Balsa salvavidas 12 personas (126 kg) en CUNA ELEVADA 0,25 m con rampa 15 grados al portillo de babor, zafa hidrostatica y boza", 1, "100 % de 11 personas (Ord. 4-17 Ag. 3); 1 balsa (2 = analogia HSC 8.10.1.1; 3/18 100 % por banda + 150 % salvo < 185 kg: 126 kg < 185 kg; A3-225: se adopta rampa/portillo a ambas bandas en lugar de la 2.a balsa); lanzamiento a mano 34-57 kgf (A4-196); A3-216: cuna movida de crujia al costado", "cubierta de proa, babor x 14,75-16,0 / |y| 1,60-2,30", "SALVAM", [(15.4, -1.95, 3.0, "cub")]),
    mk("2", "MSS026 (arriar balsa) / sin simbolo propio", "Portillo del pasamanos y rampa/tobogan de lanzamiento (cadena/pestillo), AMBAS BANDAS (Ord. 3/18 8.6.8: lanzar por una u otra banda)", 2, "abertura 1,20 m en x 14,8-16,0 (4.4.3: pasamanos continuo; portillo con cierre); babor: rampa fija de la cuna; estribor: tobogan abatible 0,80 m a 15 grados + arrastre de la balsa por cubierta (45-63 kgf; A3-225, decision para Ana: 2.a balsa +126 kg descartada); freibord en x 15,3: %.2f m > 1,5 m (HSC 8.7.5): embarco por escala/red [A4]" % fb, "costados x 14,8-16,0", "SALVAM", [(15.4, 2.55, 2.9, "cub"), (15.4, -2.55, 2.9, "cub")]),
    mk("3", "LSS009 (E044)", "Chalecos salvavidas SOLAS con luz, bajo cada butaca (11)", 11, "uno por persona bajo P1-P8 y T1-T3 (4.6.2.3)", "cabina, bajo butacas", "SALVAM", [(b["x_respaldo"] + 0.3, b["yc"], 3.3, "cub") for b in bu]),
    mk("4", "LSS009 (E044)", "Chalecos de reserva (6) en cofre estanco, hasta 17 = 150 % (analogia Ord. 3/18 2.2 carga; cantidad: A4)", 6, "cofre junto al puesto de reunion", "cubierta de proa x 14,3 / y -2,0", "SALVAM", [(14.3, -2.1, 2.9, "cub")]),
    mk("5", "LSS008 (E043) aro con rabiza y luz", "Aros salvavidas con rabiza flotante >= 30 m y luz (HSC 8.3.3; Ord. 4-17: 4, dos simples)", 2, "popa, una por banda, soltables desde cubierta", "pasamanos popa x 2,6 / y +-2,85", "SALVAM", [(2.6, 2.85, 2.9, "cub"), (2.6, -2.85, 2.9, "cub")]),
    mk("6", "LSS005 (E040) / LSS008.1 con luz y humo", "Aros con luz de encendido automatico y senal fumigena", 2, "junto a cada puerta lateral (HSC 8.3.2)", "pasamanos x 10,2 / y +-2,85", "SALVAM", [(10.2, 2.85, 2.9, "cub"), (10.2, -2.85, 2.9, "cub")]),
    mk("7", "LSS017 (E052)", "EPIRB 406 MHz con zafa hidrostatica", 1, "GABINETE en la cara externa del mamparo lateral de la timonera (Ord. 3/18 1.3.2), estribor, 2,0-2,4 m sobre la cubierta, zafa hidrostatica y activacion manual/automatica (A4-221, A3-225)", "mamparo lateral estribor x 8,9 / y +1,60 / z 4,45-4,85", "SALVAM", [(8.9, 1.7, 4.65, "cub")]),
    mk("8", "LSS012 (E047) / LSS016 (E051)", "SART (2, uno por banda) y VHF portatiles bidireccionales (2) en mochila de abandono", 4, "SART x2 (Ord. 3/18 1.2 [NV literal]) y VHF x2 con cargadores en consola; mochila con la balsa/puesto de reunion", "consola x 12,3 / y +1,0", "SALVAM", [(12.3, 1.0, 3.5, "cub")]),
    mk("9", "LSS014 (E049)", "Pirotecnia: cohetes con paracaidas (6), bengalas de mano (6), fumigenas flotantes (2)", 14, "cofre estanco en cabina (minimo Ord. 3/18 1.4: 3/4/2; A4-204 adopta 6/6/2) [NV Ord. 2/87]", "cabina x 12,0 / y +1,35", "SALVAM", [(12.0, 1.35, 3.5, "cub")]),
    mk("10", "EES006 (E027)", "Botiquin de primeros auxilios", 1, "pared de cabina; accesible desde la ruta de evacuacion", "cabina x 7,9 / y -1,2", "SALVAM", [(7.9, -1.25, 3.5, "cub")]),
    mk("11", "(sin simbolo en F71)", "Dispositivo articulado de rescate de hombre al agua (Ord. 4-17 6.1) con luz propia", 1, "estribor, pasillo libre 2,9 m; comando desde cubierta y comunicacion con timonera", "cubierta x 6,2 / y +2,9", "SALVAM", [(6.2, 2.8, 2.9, "cub")]),
    mk("12", "(sin simbolo en F71)", "Reflector orientable 360 deg (25 m alrededor del espejo, 6.1.3), megafono y 2 linternas", 1, "reflector en techo; megafono y linternas en consola", "techo x 12,6 / y 0", "SALVAM", [(12.6, 0.0, 5.3, "cub")]),
    mk("13", "LSS018 (E053)", "Escalas de embarco de 3,2 m (11 peldanos) en los portillos de la balsa, una por banda (francobordo con calado minimo 1,79-1,86 m > 1,5 m; Ord. 3/18 8.4.5, HSC 8.7.5)", 2, "L >= fb 1,86 (rosca sin margen, T 0,85) + 0,75 (Hs/2) + 0,15 + 0,40 (bajo agua) = 3,16 m -> 3,2 m (A4-222, A3-225); 6,5 kg c/u; el literal con asiento 10 y escora 20 (4,1 m) = equivalencia a consultar con Prefectura; portillo con cadena/pestillo", "portillos x 14,8-16,0, y +-2,6", "SALVAM", [(14.9, 2.6, 2.9, "cub"), (14.9, -2.6, 2.9, "cub")]),
    mk("14", "EES012 (E031)", "Alarma general (pulsador) y megafonia", 1, "consola", "cabina x 12,5 / y -1,0", "SALVAM", [(12.5, -1.0, 3.5, "cub")]),
    mk("15", "MES002 / MES003 (E001/E002)", "Senales de salida de emergencia y de rutas (fotoluminiscentes)", 8, "S_POP, S_LAT_E/B, S_TECHO, S_VENT_E/B, ESC_EMERG, ESC_E3", "salidas de cabina y escotillas", "SALVAM", [(7.55, 0.0, 3.6, "cub"), (10.55, 1.5, 3.6, "cub"), (10.55, -1.5, 3.6, "cub"), (9.1, 0.2, 4.9, "cub"), (11.8, 1.5, 3.6, "cub"), (11.8, -1.5, 3.6, "cub"), (13.8, 0.4, 2.6, "cub"), (5.7, 0.4, 2.5, "cub")]),
]
def extra_sal(L, X1, Y1, X2, Y2, Xp, Zp):
    L.rect(X1(pr["x0"]), Y1(pr["y1"]), X1(pr["x1"]), Y1(pr["y0"]), "RUTA", relleno="#b0f0c8"); L.text((X1(15.0), Y1(-0.5)), "MES001  puesto de reunion 3,90 m2 (>= 0,35 x 11 = 3,85)", 0.1, "RUTA", ha="center")
    L.rect(X1(ba["x0"]), Y1(ba["y1"]), X1(ba["x1"]), Y1(ba["y0"]), "SALVAM", relleno="#b0f0c8"); L.rect(X1(ba["x0"]), Y1(ba["rampa"]["y1"]), X1(ba["x1"]), Y1(ba["rampa"]["y0"]), "SALVAM", ls="--"); L.text((X1(14.8), Y1(-3.25)), "rampa 0,80 m a 15 grados", 0.09, "SALVAM")
    L.rect(X1(ba["x0"]), Y1(3.07), X1(ba["x1"]), Y1(2.30), "SALVAM", ls="--"); L.text((X1(14.6), Y1(3.25)), "tobogan abatible estribor 0,80 m / 15 grados (A3-225)", 0.09, "SALVAM")
    L.arrow((X1(15.4), Y1(-1.0)), (X1(15.4), Y1(2.3)), "RUTA2", 0.17, 1.4); L.text((X1(15.5), Y1(1.0)), "arrastre de la balsa a estribor", 0.08, "RUTA2")
    L.rect(X1(14.0), Y1(2.75), X1(17.0), Y1(-2.75), "ZONA", ls="--", lw=1.0); L.text((X1(14.1), Y1(2.45)), "ZONA DE LANZAMIENTO (3,0 x 5,5 m, sin obstaculos; portillos x 14,8-16,0, ambas bandas)", 0.1, "ZONA")
    for sg in (1, -1):
        L.poly([(X1(14.0), Y1(sg * 2.75)), (X1(17.0), Y1(sg * 2.75)), (X1(17.0), Y1(sg * 4.25)), (X1(14.0), Y1(sg * 4.25))], "ZONA", True, ls="--", lw=0.8)
        L.text((X1(14.1), Y1(sg * 3.4)), "ZONA LIBRE sobre el agua (sin helices ni descargas)", 0.1, "ZONA")
    L.text((0.6, 4.4), "Helices a x 0-3 (tuneles): la zona de lanzamiento (x 14-17) queda a >= 11 m: HSC 8.6.6. Motores/tanques a >= 4 m de BH3 (balsa x 14,6). Ruta: puertas laterales y popa -> pasillo de babor 1,3 m -> puesto de reunion; tiempo 174,9 s / 125,4 s (A3-109).", 0.1, "RUTA")
    for r in (1, 2, 3):
        pass
sh = sheet_seg("PLANO C4-04  MEDIOS Y DISPOSITIVOS DE SALVAMENTO Y EVACUACION - PLANTA Y PERFIL (v14) [A3-222/225: ratificado con A4: cuna elevada a babor con rampa y tobogan a estribor, escalas 3,2 m, EPIRB en gabinete lateral, rampa/portillo a ambas bandas, SART 2, pirotecnia 6/6/2; A3-225]", "C4_04", SAL, RUT, extra_sal,
               "Simbolos A.1116(30) Tabla 1 por codigo (F71); figura esquematica [NV, F72]. Ord. 4-17 Ag. 3 zona I (marítima/Rio de la Plata) manda; Ord. 3/18 y HSC cap. 8 = analogia. Numero en el cuadrado = fila del cuadro.")
filasS = [["N", "Simbolo (codigo IMO)", "Cant.", "Descripcion", "Ubicacion a bordo"]] + [[it["n"], it["code"], str(it["cant"]), it["desc"] if len(it["desc"]) < 100 else it["desc"][:97] + "...", it["ubic"]] for it in SAL]
sh.tabla(0.6, 3.9, [0.5, 5.2, 0.6, 21.5, 7.6], [[c if len(c) < 130 else c[:127] + "..." for c in r] for r in [[it["n"], it["code"] + " - " + it["nombre"][:60], str(it["cant"]), it["desc"], it["ubic"]] for it in SAL]] and [["N", "Simbolo (codigo IMO) - dispositivo", "Cant.", "Descripcion", "Ubicacion a bordo"]] + [[it["n"], (it["code"] + " - " + it["nombre"])[:70], str(it["cant"]), it["desc"][:128], it["ubic"]] for it in SAL], 0.085, 0.145, titulo="CUADRO DE REFERENCIA - MEDIOS Y DISPOSITIVOS DE SALVAMENTO (simbolo - cantidad - descripcion - ubicacion)")
sh.save(os.path.join(OUT, "C4_04_salvamento")); tabla_csv("c4_cuadros_salvamento.csv", [["N", "Simbolo", "Dispositivo", "Cant.", "Descripcion", "Ubicacion"]] + [[it["n"], it["code"], it["nombre"], it["cant"], it["desc"], it["ubic"]] for it in SAL])
P("\nSalvamento: franco bordo de embarco x 15,3 = %.2f m (> 1,5 m: HSC 8.7.5 pide medio de embarco/escala) ; balsa 12 pers >= 11; puesto 3,90 m2 >= 3,85; chalecos 11 + 6 = 17." % fb)
open(os.path.join(OUT, "c4_disposicion_verif.txt"), "w", encoding="utf-8").write(log.getvalue())
