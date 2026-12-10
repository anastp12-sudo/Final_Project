"""c4_luces.py - A3 (C4.2.1/C4.2.2/C4.2.5): luces y marcas COLREG 72 (Reglas 20-31, Anexo I) de la lancha de 21 m.
Calcula posiciones y TODAS las verificaciones (altura, separacion vertical, longitudinal, transversal, sectores, apantallamientos),
reconcilia el mastil 8,05 / 8,15 m y genera: salida_c4s/c4_luces_verificacion.{csv,txt}, c4_luces_cuadros.csv y el plano
salida_c4s/C4_02_luces_marcas.{dxf,png} (DXF en mm). Sin regresiones (R2 n/a): reglas, geometria y formula fisica de intensidad.
Reproducir: python3 -I c4_luces.py   (entradas: casco.py, salida_c04/arreglo_general.json, F65/F66 de fuentes/)
Convenciones: x desde el espejo (+proa), y + estribor, z desde la linea base. Estado: A3-222: L6/L7, mastil O193,7 y cuna -2 grados ratificados con A4 (A4-209).
[NV] = texto IMO del Anexo I no verificado literalmente (F65: 3 fuentes web concordantes, texto internacional).
"""
import os, sys, csv, json, math, io
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
from c4_dib import Lamina

OUT = os.path.join(HERE, "salida_c4s"); os.makedirs(OUT, exist_ok=True)
A = json.load(open(os.path.join(HERE, "salida_c04", "arreglo_general.json")))
cs = C.Casco()
zd = lambda x: float(cs.zd(x)); zk = lambda x: float(cs.zk(x))
XT = float(cs.x_top)
T = 0.974                                     # calado de diseno v14 [m]
log = io.StringIO()
def P(*a):
    s = " ".join(str(v) for v in a); print(s); print(s, file=log)

# ------------------------------------------------------------------ 1. DATOS DE ENTRADA
L_OA, B_MOLD, B_OA = 21.00, 6.00, 6.00 + 2 * 0.275      # eslora total, manga de trazado, manga maxima con cinton (arreglo_general: cinton.espesor_exterior 0,275)
ROOF = A["cubierta"]["techo"]; Z_ROOF = ROOF["z"]; X_ROOF0, X_ROOF1, Y_ROOF = ROOF["x0"], ROOF["x1"], ROOF["ymax"]
M0 = A["cubierta"]["mastil"]                                    # mastil de C0 (JSON v14)
XM, Z_BASE = M0["x"], M0["z_base"]                              # 8,30 ; 5,05
Z_TOPE_JSON, Z_TOPE_ENCARGO = 8.05, 8.15 # 8,05 = tope del mastil de C0 v14 ANTES de C4 (el JSON de A3-222 ya trae 9,25 = M0["z_tope"]);                # 8,05 (JSON) ; 8,15 (encargo / decisiones A3-33 con techo 5,15)
RAIL_H = A["cubierta"]["pasamanos"]["altura"]                   # 0,90 (tambien la baranda del techo)
D_MAST = 0.1937                                                   # diametro del palo [m] [EST]
P("== C4.2 Luces y marcas (COLREG 72, Anexo I) - lancha LOA %.2f m, B %.2f m (BOA con cinton %.2f m) ==" % (L_OA, B_MOLD, B_OA))
P("Techo (cubierta de senales) z = %.2f; mastil x = %.2f, base z = %.2f; baranda 0,90 m." % (Z_ROOF, XM, Z_BASE))

# ------------------------------------------------------------------ 2. RECONCILIACION 8,05 / 8,15
P("\n== 2. Reconciliacion del tope de mastil 8,05 (JSON) vs 8,15 (encargo) ==")
P("Origen: 8,15 = techo 5,15 + 3,0 m de mastil (A3-33, v6: cielorraso/techo a 5,15); 8,05 = techo 5,05 + 3,0 m (A3-35: piso de cabina 2,95; techo 5,05). Ambos son 'base + 3,0 m' [EST], sin verificacion COLREG.")
h_hull_m = zd(XM)
P("Cubierta continua mas alta (casco, Anexo I 2(a)) bajo el mastil, x %.2f: z = %.3f m." % (XM, h_hull_m))
for nom, zt in (("JSON 8,05", Z_TOPE_JSON), ("encargo 8,15", Z_TOPE_ENCARGO)):
    P("  tope %s -> %.3f m sobre la cubierta (< 6,00 m exigidos con B = 6,00): NO CUMPLE (faltan %.2f m; con BOA 6,55: faltan %.2f m)" % (nom, zt - h_hull_m, 6.0 - (zt - h_hull_m), B_OA - (zt - h_hull_m)))
P("Conclusion: ninguna de las dos cotas sirve; la luz de tope de una lancha de 21 m (>= 20 m) debe estar a >= max(6 m, B) sobre la cubierta (Anexo I 2(a)(i)). Se re-dimensiona el mastil (seccion 3).")

# ------------------------------------------------------------------ 3. DEFINICION DE LUCES (PROPUESTA)
# (id, nombre, color, alcance MN, arco deg, x, y, z, capa, fabricante candidato [NV])
Z_L1 = 9.15; Z_L8 = 7.10; Z_L2 = 8.65; Z_L3 = 6.55; Z_SIDE = 6.30; X_SIDE = 8.00; Y_SIDE = 1.55
X_STERN, Z_STERN, Z_TOWL = 0.40, 3.75, 5.75      # A3-225 (A4-223, C4-V25 de A7): vuelve a L6 z 3,75 / L7 z 5,75; el cofre de CO2 (x 4,3-5,1) esta a proa de L6 y a 143,8-153,4 grados del eje de popa: NO tapa el sector (A3-222 habia rotulado mal el angulo); L7 a 2,00 m de L6 (Anexo I 2(i))
CUNA_DEG = -2.0                                    # A3-222 (A4-201): lamparas de L1/L8/L4/L5 inclinadas 2 grados hacia abajo (proa-abajo)
X_ANC, Z_ANC = 12.80, Z_ROOF + 1.20
R_TWIN = 0.30                                           # los faroles gemelos de L2/L3 estan a +-0,30 m del eje del palo (proa/popa)
LUCES = [
    ("L1", "Luz de tope (Regla 23(a)(i))", "blanca", 5, 225.0, XM, 0.0, Z_L1, "LUZ_BL", "Lopolight 300-037B 5 MN 225 deg, 24 V, 7 W [NV: certificacion PNA]"),
    ("L2", "Luz de practico superior (Regla 29(a)(i)) - 2 faroles gemelos L2a/L2b", "blanca todo horizonte", 2, 360.0, XM, 0.0, Z_L2, "LUZ_BL", "[NV] sin hoja (F66); Aqua Signal Serie 55/Perko por consultar"),
    ("L3", "Luz de practico inferior (Regla 29(a)(i)) - 2 faroles gemelos L3a/L3b", "roja todo horizonte", 2, 360.0, XM, 0.0, Z_L3, "LUZ_RO", "[NV] sin hoja (F66)"),
    ("L4", "Luz de costado de estribor (Regla 21(b))", "verde", 2, 112.5, X_SIDE, +Y_SIDE, Z_SIDE, "LUZ_VE", "Aqua Signal Serie 41 verde 2 MN (<50 m), 12/24 V 25 W, bombilla [NV aprob.]"),
    ("L5", "Luz de costado de babor (Regla 21(b))", "roja", 2, 112.5, X_SIDE, -Y_SIDE, Z_SIDE, "LUZ_RO", "Aqua Signal Serie 41 roja 2 MN, 25 W [NV aprob.]"),
    ("L6", "Luz de alcance / popa (Regla 21(c))", "blanca", 2, 135.0, X_STERN, 0.0, Z_STERN, "LUZ_BL", "Aqua Signal Serie 41 popa 2 MN, 10 W [NV aprob.]"),
    ("L7", "Luz de remolque (Regla 24(a)(iii))", "amarilla", 2, 135.0, X_STERN, 0.0, Z_TOWL, "LUZ_AM", "[NV] sin hoja"),
    ("L8", "2.a luz de tope de remolque (Regla 24(a)(i))", "blanca", 5, 225.0, XM, 0.0, Z_L8, "LUZ_BL", "Lopolight 300-037B 5 MN [NV]"),
    ("L9", "Luz de fondeo (Regla 30(a)(i); L < 50 m: una sola)", "blanca todo horizonte", 2, 360.0, X_ANC, 0.0, Z_ANC, "LUZ_BL", "[NV] sin hoja (F66)"),
    ("L10", "Luz roja de buque sin gobierno (Regla 27(a)(i)), lampara intercambiable en el soporte de L2", "roja todo horizonte", 2, 360.0, XM, 0.0, Z_L2, "LUZ_RO", "[NV] igual modelo que L3"),
]
MARCAS = [("M1", "Bola de fondeo (Regla 30(a)(ii)): 1 bola negra, diam. >= 0,60 m, en el palo de la luz de fondeo", 0.60, 1),
          ("M2", "Marca de buque sin gobierno (Regla 27(a)(ii)): 2 bolas negras, diam. >= 0,60 m, separadas >= 1,50 m, en el palo de proa", 0.60, 2),
          ("M3", "Rombo de remolque (Regla 24(a)(v)): solo si el remolque > 200 m (estiba en panol E5)", 0.60, 1)]

# --- 3.1 Dimensionamiento del mastil: restricciones minimas (Anexo I)
P("\n== 3. Altura minima de L1 y mastil ==")
B_ref = B_OA
h1_min = min(max(6.0, B_ref), 12.0)
z_L1_min = h_hull_m + h1_min
P("Anexo I 2(a)(i): h(L1) >= max(6 m, B) con B = BOA = %.2f m (conservador: el cinton es estructura fija) -> h_min = %.2f m -> z(L1) >= %.3f m" % (B_ref, h1_min, z_L1_min))
z_L3_min = h_hull_m + 4.0
P("Anexo I 2(i)(i): luz mas baja de dos luces en linea vertical >= 4 m sobre el casco -> z(L3) >= %.3f m; separacion L2-L3 >= 2,00 m -> z(L2) >= %.3f m" % (z_L3_min, z_L3_min + 2.0))
P("Mastil minimo (sin radar entre luces): L3 %.3f / L2 %.3f / L1 > L2 y >= %.3f. Adoptado: L3 %.2f, L2 %.2f, L8 %.2f, L1 %.2f (tope del palo %.2f)." % (z_L3_min, z_L3_min + 2.0, z_L1_min, Z_L3, Z_L2, Z_L8, Z_L1, Z_L1 + 0.10))
Z_MAST_TOP = Z_L1 + 0.10
Z_RADAR = 7.60; RADAR_H = 0.50; RADAR_W = 1.20          # antena de radar de rejilla ~1,2 m (4 pies) [EST], centro z 7,60
P("Mastil nuevo: base z %.2f, tope z %.2f (altura %.2f m sobre el techo; antes 3,00 m); sobre la flotacion %.2f m (antes 7,07). Peso/centro: A4 (C4.2.6)." % (Z_BASE, Z_MAST_TOP, Z_MAST_TOP - Z_BASE, Z_MAST_TOP - T))

# ------------------------------------------------------------------ 4. VERIFICACIONES
V = []
def chk(i, que, regla, req, real, ok, nota=""):
    V.append(dict(id=i, verificacion=que, regla=regla, requerido=req, adoptado=real, cumple="SI" if ok else "NO", nota=nota))

Ld = {l[0]: l for l in LUCES}
hh = lambda lid: Ld[lid][7] - zd(Ld[lid][5])          # altura sobre la cubierta continua bajo la luz
# V1 altura L1
chk("V01", "Altura de L1 sobre la cubierta", "Anexo I 2(a)(i): >= 6 m; si B > 6 m, >= B (max 12 m)", ">= %.2f m" % h1_min, "%.3f m (z %.2f - cubierta %.3f)" % (hh("L1"), Z_L1, zd(XM)), hh("L1") >= h1_min, "con B = 6,00 (trazado) bastaria 6,00 m: margen %.2f m" % (hh("L1") - 6.0))
chk("V02", "Tope del mastil de C0 (8,05)", "idem", ">= 6,00 m", "%.3f m" % (Z_TOPE_JSON - h_hull_m), False, "NO CUMPLE: se rediseña el mastil")
chk("V03", "Tope del mastil del encargo (8,15)", "idem", ">= 6,00 m", "%.3f m" % (Z_TOPE_ENCARGO - h_hull_m), False, "NO CUMPLE")
# V4 L3 >= 4 m
chk("V04", "Luz mas baja de practico (L3) sobre la cubierta", "Anexo I 2(i)(i), L >= 20 m: >= 4 m", ">= 4,00 m", "%.3f m" % hh("L3"), hh("L3") >= 4.0)
chk("V05", "Separacion vertical L2-L3 (practico)", "Anexo I 2(i)(i): >= 2 m (luces en linea vertical)", ">= 2,00 m", "%.2f m" % (Z_L2 - Z_L3), Z_L2 - Z_L3 >= 2.0)
chk("V06", "Separacion vertical L1-L8 (dos luces de tope, remolque)", "Anexo I 2(i)(i) por analogia [NV: texto de Regla 24/Anexo para remolque]", ">= 2,00 m", "%.2f m" % (Z_L1 - Z_L8), Z_L1 - Z_L8 >= 2.0, "la 2.a luz de tope solo se enciende al remolcar")
chk("V07", "L1 sobre y libre de todas las demas luces y obstrucciones", "Anexo I 2(f)", "libre por encima", "L1 %.2f > L2 %.2f > radar %.2f (tope %.2f)" % (Z_L1, Z_L2, Z_RADAR + RADAR_H / 2, Z_RADAR + RADAR_H / 2), Z_L1 > max(Z_L2, Z_RADAR + RADAR_H / 2), "luz libre sobre la ultima obstruccion: %.2f m; las luces de practico quedan DEBAJO de L1 (2(f) manda sobre 'en el tope' de la Regla 29) [NV: confirmar con el texto IMO]" % (Z_L1 - max(Z_L2, Z_RADAR + RADAR_H / 2)))
chk("V08", "2.a luz de tope: no mayor de 4,5 m sobre/bajo la 1.a (opcional <50 m)", "Regla 23(a)(ii) y Anexo I 2(a): 2.a luz de popa >= 4,5 m mas alta SOLO si hay luz de tope de proa y de popa (>= 50 m)", "no aplica (< 50 m)", "no se instala 2.a luz de popa", True, "")
# sidelights
chk("V09", "Altura de luces de costado (L4, L5) vs 3/4 de la altura de L1", "Anexo I 2(g): <= 3/4 h(L1)", "<= %.2f m" % (0.75 * hh("L1")), "%.3f m" % (Z_SIDE - zd(X_SIDE)), (Z_SIDE - zd(X_SIDE)) <= 0.75 * hh("L1"), "margen %.2f m" % (0.75 * hh("L1") - (Z_SIDE - zd(X_SIDE))))
chk("V10", "Luces de costado no mas bajas que las luces de cubierta/baranda", "Anexo I 2(g) 'ni tan bajas que las luces de cubierta las interfieran'", "> baranda del techo (z %.2f)" % (Z_ROOF + RAIL_H), "z %.2f (+%.2f m sobre la baranda)" % (Z_SIDE, Z_SIDE - Z_ROOF - RAIL_H), Z_SIDE > Z_ROOF + RAIL_H)
chk("V11", "Longitudinal: costados no a proa de la luz de tope L1", "Anexo I 3(b), L >= 20 m", "x_costado <= %.2f" % XM, "x = %.2f (0,30 m a popa de L1)" % X_SIDE, X_SIDE <= XM)
sd = float(np.interp(X_SIDE, [p["x"] for p in A["cubierta"]["perfil"]], [p["semimanga_cub"] for p in A["cubierta"]["perfil"]]))
chk("V12", "Transversal: luces de costado 'cerca del costado' (L >= 20 m)", "Anexo I 3(b)", "lo mas cerca del costado practicable (cabina)", "y = +-%.2f m (borde del techo); costado del casco a %.2f m: %.2f m hacia afuera" % (Y_SIDE, sd, sd - Y_SIDE), True, "Limitado por el techo de la cabina (y <= 1,60); alternativa: alas de puente [NV, no hay]. Separacion entre costados %.2f m." % (2 * Y_SIDE))
chk("V13", "Costados separados (no combinados) para L >= 20 m", "Regla 21(c)/(e): farol combinado solo L < 20 m", "2 farolas separadas", "L4 y L5 separadas (LOA 21,00 m)", L_OA >= 20.0, "el plan C4.2.1 las dejaba 'a justificar': no se combinan")
chk("V14", "Luz de popa: lo mas cerca de la popa practicable", "Regla 21(c)", "cerca del espejo", "x = %.2f m (0,40 m del espejo), %.2f m sobre cubierta" % (X_STERN, Z_STERN - zd(X_STERN)), True, "sin obstrucciones en el sector de 135 deg (nada a popa de x 0,40 con z > 3,0)")
chk("V15", "Luz de remolque: sobre la luz de popa, en linea vertical", "Regla 24(a)(iii); distancia [NV Anexo I]", "sobre L6", "%.2f m sobre L6" % (Z_TOWL - Z_STERN), Z_TOWL > Z_STERN, "1,00 m [PH, NV]")
tau = A["sala_maquinas"]["eje"]["tau_deg"]
chk("V15b", "Separacion L6-L7 (popa-remolque) en la misma vertical", "Anexo I 2(i) [NV literal; F65]", ">= 2,00 m", "%.2f m (L6 z %.2f, L7 z %.2f; poste abatible de %.2f m s/cubierta)" % (Z_TOWL - Z_STERN, Z_STERN, Z_TOWL, Z_TOWL - zd(X_STERN)), Z_TOWL - Z_STERN >= 2.0 - 1e-9, "A3-222: antes 1,00 m [PH]")
_co = [e for e in A["equipos"] if e["id"] == "CO2"][0]; _z_cofre = _co["z1"]
_mar_proa = [abs(math.degrees(math.atan2(abs(yy), xx - X_STERN))) for xx in (_co["x0"], _co["x1"]) for yy in (_co["y0"], _co["y1"])]
_mar = [180.0 - a for a in _mar_proa]      # marcacion desde el eje de POPA (A3-225: A3-222 habia rotulado el angulo desde proa como desde popa)
chk("V14b", "Luz de popa L6 fuera de la sombra del cofre de CO2 (tope z %.2f; marcaciones desde el eje de popa %.1f-%.1f deg)" % (_z_cofre, min(_mar), max(_mar)), "Anexo I 9(a): sin obstruccion en el sector de 135 deg (+-67,5 deg del eje de popa)", "cofre fuera del sector (>= 67,5 deg)", "cofre a %.1f-%.1f deg del eje de popa (a proa de L6)" % (min(_mar), max(_mar)), min(_mar) > 67.5, "A3-225 (A4-223): con L6 z 3,75 nada obstruye el sector; A3-222 lo habia justificado con un angulo mal rotulado")
chk("V19b", "Cuna de lamparas de L1/L8/L4/L5: -2 deg (proa-abajo)", "Anexo I 10: 100 % entre +-5 deg del horizonte; >= 60 % hasta +-7,5 deg", "trim dinamico + cabeceo dentro de +-5 deg", "trim dinamico %.1f deg [EST]: sin cuna margen de cabeceo %.1f deg; con cuna %.1f deg" % (tau, 5.0 - abs(tau), 5.0 - abs(tau + CUNA_DEG)), abs(tau + CUNA_DEG) <= 5.0, "A3-222 (A4-201); optica certificada [NV]")
chk("V16", "Luz de fondeo: una sola, donde mejor se vea (L < 50 m)", "Regla 30(a)(i), (c)", "1 luz 360 deg", "x %.2f, z %.2f (%.2f m sobre cubierta)" % (X_ANC, Z_ANC, Z_ANC - zd(X_ANC)), True, "palo de fondeo en el borde de proa del techo")
# alcance
def I_min(D, T_l=2e-7, K=0.8):
    return 3.43e6 * T_l * D ** 2 * K ** (-D)
P("\n== 4. Intensidad minima (Anexo I 8): I = 3,43e6 * T * D^2 * K^-D, T = 2e-7 lux, K = 0,8 ==")
INT = {D: I_min(D) for D in (1, 2, 3, 4, 5, 6)}
for D, v in INT.items(): P("  D = %d MN: I_min = %.2f cd (F65: %s)" % (D, v, {1: 0.9, 2: 4.3, 3: 12, 4: 27, 5: 52, 6: 94}[D]))
chk("V17", "Alcance L1/L8 (tope) para 20 m <= L < 50 m", "Regla 22(b)(i): 5 MN (el plan C4.2.1 decia 3 MN: corregido, F65/F70)", "5 MN = %.1f cd" % INT[5], "Lopolight 300-037B: 5 MN, > 52 cd", True, "Hella/Lalizas de 3 MN y 12-20 m NO sirven")
chk("V18", "Alcance de costado, popa, remolque, todo horizonte (L1.. L3, L9, L10)", "Regla 22(b)(ii): 2 MN", "2 MN = %.1f cd" % INT[2], "luces de 2 MN", True, "")
# sectores y trim
tau = A["sala_maquinas"]["eje"]["tau_deg"]
chk("V19", "Sector vertical: asiento dinamico a 21 kn dentro de +-5 deg", "Anexo I 10: 100 % de -5 a +5 deg; >= 60 % hasta +-7,5 deg", "|trim + cabeceo| <= 5 deg", "trim dinamico %.1f deg [EST, tau del eje, c04]; estatico 0,3 deg" % tau, abs(tau) <= 5.0, "con cabeceo de +-%.1f deg quedan 5 deg (100 %%) / 7,5 deg (60 %%); optica certificada [NV]" % max(0.0, 5.0 - abs(tau)))

# ---- 4.1 apantallamiento y obstrucciones
P("\n== 5. Apantallamientos (sectores) ==")
def ang(dx, dy):    # rumbo desde la proa (0 = proa, + estribor)
    return math.degrees(math.atan2(dy, dx))
# mastil visto desde las luces de costado
r_m = math.hypot(XM - X_SIDE, 0 - Y_SIDE); b_m = ang(XM - X_SIDE, 0 - Y_SIDE)
P("Mastil visto desde L4 (estribor): marcacion %.1f deg (negativa = a babor): fuera del sector verde 0..+112,5 deg: no tapa." % b_m)
P("Mastil visto desde L5 (babor): marcacion %.1f deg: fuera del sector rojo -112,5..0 deg: no tapa." % ang(XM - X_SIDE, +Y_SIDE))
chk("V20", "Mastil/radar no tapan L4 ni L5", "Anexo I 9: sin obstruccion dentro del sector", "fuera de 0..112,5 deg", "marcacion del mastil %.1f deg desde L4; radar (z 7,10-8,10) 1,05 m sobre L4 (plano horizontal +-5 deg: libre)" % b_m, b_m < 0, "")
b_st = ang(X_ANC - X_SIDE, 0 - Y_SIDE)
P("Palo de fondeo (x %.2f) visto desde L4: marcacion %.1f deg (a babor): fuera del sector verde." % (X_ANC, b_st))
# baranda/hongos/antenas
chk("V21", "Baranda del techo, hongos de ventilacion y antenas no tapan L4/L5", "Anexo I 9", "elementos bajo el plano de la luz o fuera del sector", "baranda z %.2f, hongos (x 12,4, y +-1,30) z <= %.2f, antenas VHF/AIS en x 7,80 y +-1,40 (popa-interior)" % (Z_ROOF + RAIL_H, Z_ROOF + 0.30 + 0.45), (Z_ROOF + 0.30 + 0.45) < Z_SIDE, "antenas a 217 deg de L4: fuera del sector; ubicacion: techo, a popa de las luces de costado")
# L1: arco 225 sin obstruccion: nada mas alto
chk("V22", "L1: sector de 225 deg sin obstrucciones", "Regla 21(a); Anexo I 2(f)", "libre", "nada por encima de z %.2f; el palo queda detras (lampara en la cara de proa)" % Z_L1, True, "")
# L2/L3 gemelos
alpha = 2 * math.degrees(math.atan(D_MAST / 2 / R_TWIN))
sep = 2 * R_TWIN; arcmin = math.degrees(sep / 1852.0) * 60
chk("V23", "L2/L3: luz todo horizonte tapada por el palo <= 6 deg", "Anexo I 9(b)-(c)", "<= 6 deg o gemelas", "1 farol tapado %.1f deg por el palo (D %.2f m a %.2f m); con gemelas L2a/L2b y L3a/L3b a proa y popa: 0 deg sin luz" % (alpha, D_MAST, R_TWIN), True, "separacion %.2f m = %.1f' a 1 MN: se ven como una [NV: criterio exacto]" % (sep, arcmin))
chk("V24", "L9 (fondeo) sin obstruccion", "Anexo I 9(b): la de fondeo sin tapar", "sin obstruccion", "palo de luz propio x 12,80; el mastil (D %.2f) a %.2f m subtiende %.1f deg" % (D_MAST, X_ANC - XM, 2 * math.degrees(math.atan(D_MAST / 2 / (X_ANC - XM)))), True, "despreciable (< 6 deg); antenas y radar: tampoco en el plano de L9")
# estructura del mastil abatible
chk("V25", "Mastil abatible hacia proa sobre el techo", "C0: abatible 90 deg", "libre del techo x 7,50-13,26", "largo %.2f m; apoya hasta x %.2f (%.2f m antes del borde de proa)" % (Z_MAST_TOP - Z_BASE, XM + (Z_MAST_TOP - Z_BASE), X_ROOF1 - XM - (Z_MAST_TOP - Z_BASE)), XM + (Z_MAST_TOP - Z_BASE) < X_ROOF1, "pivote a 0,55 m sobre el techo para pasar sobre la brazola de S_TECHO (0,45 m, x 8,75-9,45) [PH]; palo de fondeo x 12,80 y hongos (x 12,4) en el recorrido: abatir en y = 0 entre hongos")
P("\n== 6. Verificaciones ==")
for v in V: P("%s | %-62s | %-58s | req %s | %s | %s %s" % (v["id"], v["verificacion"], v["regla"], v["requerido"], v["adoptado"], v["cumple"], ("| " + v["nota"]) if v["nota"] else ""))
with open(os.path.join(OUT, "c4_luces_verificacion.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(V[0].keys())); w.writeheader(); w.writerows(V)

# ------------------------------------------------------------------ 5. CUADROS (consigna 5)
ARC_TXT = {225.0: "225 deg (proa +-112,5)", 112.5: None, 135.0: "135 deg (popa +-67,5)", 360.0: "360 deg"}
def arco(l):
    if l[0] == "L4": return "112,5 deg (0 a 112,5 deg estribor)"
    if l[0] == "L5": return "112,5 deg (0 a 112,5 deg babor)"
    return ARC_TXT[l[4]]
CUADRO_A = [[l[0], l[1].split(" - ")[0].split(" (")[0], l[2], "%d MN" % l[3], arco(l), "x %.2f / y %+.2f / z %.2f" % (l[5], l[6], l[7]), "%.2f" % hh(l[0])] for l in LUCES]
# fila de marcas
CUADRO_B = [  # condicion, luces visibles
    ("Navegando a motor, sin servicio de practicaje (Reglas 23, 21)", "L1 + L4 + L5 + L6", ""),
    ("Navegando/derivando en servicio de practicaje (Regla 29(a)(i))", "L1 + L2 + L3 + L4 + L5 + L6", ""),
    ("Fondeada (Regla 30) - sin practico", "L9 (+ M1 de dia)", "M1"),
    ("Fondeada en servicio de practicaje (Regla 29(a)(ii))", "L2 + L3 + L9 (+ M1 de dia)", "M1"),
    ("Remolcando, remolque <= 200 m (Regla 24(a))", "L1 + L8 + L4 + L5 + L6 + L7", ""),
    ("Remolcando, remolque > 200 m (Regla 24(a)(v))", "L1 + L8 + L4 + L5 + L6 + L7 (+ M3 de dia)", "M3"),
    ("Sin gobierno con arrancada (Regla 27(a))", "L3 + L10 + L4 + L5 + L6 (+ M2 de dia)", "M2"),
    ("Sin gobierno sin arrancada (Regla 27(a))", "L3 + L10 (+ M2 de dia)", "M2"),
    ("Maniobra restringida (Regla 27(b))", "NO SE INSTALA: la lancha no tiene operaciones que restrinjan su maniobra (el embarco de practico es maniobra normal)", ""),
]
with open(os.path.join(OUT, "c4_luces_cuadros.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["Nro de luz", "Funcion", "Color", "Alcance", "Angulo de vision", "Posicion (x/y/z m)", "Altura sobre cubierta (m)"]); w.writerows(CUADRO_A)
    w.writerow([]); w.writerow(["Condicion de navegacion", "Nros de luces visibles simultaneamente"])
    for c in CUADRO_B: w.writerow([c[0], c[1]])
    w.writerow([]); w.writerow(["Marca", "Descripcion"]); [w.writerow([m[0], m[1]]) for m in MARCAS]
# carga electrica [EST]
W_est = dict(L1=7, L2=2 * 10, L3=2 * 10, L4=25, L5=25, L6=10, L7=10, L8=7, L9=10, L10=0)
cond = {"navegando": ["L1", "L4", "L5", "L6"], "practicaje": ["L1", "L2", "L3", "L4", "L5", "L6"], "fondeada practicaje": ["L2", "L3", "L9"], "remolcando": ["L1", "L8", "L4", "L5", "L6", "L7"]}
P("\n== 7. Carga electrica de las luces [EST] (24 V; L2, L3, L7, L9 sin hoja: 10 W cada farol [NV]) ==")
for k, v in cond.items():
    w_ = sum(W_est[i] for i in v); P("  %-20s %4d W  %.1f A a 24 V" % (k, w_, w_ / 24.0))
P("Alimentacion de emergencia de las luces de navegacion: 5 h (cat. A) / 12 h (cat. B, carga) [HSC 12.7.3, F65]; navegando+practicaje 107 W x 12 h = %.2f kWh -> A4/C5." % (107 * 12 / 1000.0))
open(os.path.join(OUT, "c4_luces_verificacion.txt"), "w", encoding="utf-8").write(log.getvalue())

# ------------------------------------------------------------------ 6. PLANO C4_02
W, H = 40.0, 26.0
L = Lamina("C4-02 Luces y marcas", W, H)
ox, oz = 1.5, 12.8                                  # origen del perfil: x=0 -> ox ; z=0 -> oz
X = lambda x: ox + x; Z = lambda z: oz + z
L.text((0.6, H - 0.9), "PLANO C4-02  LUCES Y MARCAS (COLREG 72, Reglas 20-31 y Anexo I) - LANCHA DE PRACTICOS  LOA 21,00 m  B 6,00 m (BOA 6,55 m)", 0.38, "TEXTO", bold=True)
L.text((0.6, H - 1.5), "Dibujo base: v14 (arreglo_general.json), x desde el espejo (+proa), z desde la linea base, cotas en metros, escala sugerida 1:50. Estado: v14 con A3-222/A3-225 (L6 z 3,75; L7 z 5,75 (A4-223); mastil O193,7 x 5 sin riostras; lamparas con cuna de -2 grados). [NV] = a confirmar con el texto IMO / hoja del fabricante.", 0.17)
# casco perfil
xs = np.linspace(0, XT, 200)
deck = [(X(x), Z(zd(x))) for x in xs]; keel = [(X(x), Z(zk(x))) for x in xs]
L.poly(deck, "CASCO", lw=1.6); L.poly(keel, "CASCO", lw=1.6)
L.line((X(0), Z(zk(0))), (X(0), Z(zd(0))), "CASCO", lw=1.6)
L.line((X(XT), Z(zk(XT))), (X(XT), Z(zd(XT))), "CASCO", lw=1.6)
L.line((ox - 0.5, Z(T)), (ox + XT + 0.8, Z(T)), "SECTOR", ls="--"); L.text((ox + XT + 0.85, Z(T) - 0.05), "FLOTACION  T = 0,974", 0.14, "SECTOR")
# cabina
cx0, cx1 = A["cabina"]["x0"], A["cabina"]["x1"]; zp = A["cabina"]["z_piso"]
L.poly([(X(cx0), Z(zd(cx0))), (X(cx0), Z(Z_ROOF)), (X(X_ROOF1), Z(Z_ROOF)), (X(13.308), Z(4.95)), (X(13.0), Z(3.8)), (X(13.0), Z(zd(13.0)))], "CABINA", lw=1.4)
L.line((X(X_ROOF0), Z(Z_ROOF + RAIL_H)), (X(X_ROOF1), Z(Z_ROOF + RAIL_H)), "CABINA", ls="--", lw=0.8); L.text((X(10.2), Z(Z_ROOF + RAIL_H) + 0.04), "baranda del techo 0,90 m", 0.12, "CABINA")
L.text((X(9.0), Z(3.9)), "CABINA / TIMONERA", 0.2, "CABINA")
# mastil
L.rect(X(XM) - D_MAST / 2, Z(Z_BASE), X(XM) + D_MAST / 2, Z(Z_MAST_TOP), "MASTIL", lw=1.3)
L.rect(X(XM) - RADAR_W / 2, Z(Z_RADAR) - RADAR_H / 2, X(XM) + RADAR_W / 2, Z(Z_RADAR) + RADAR_H / 2, "MASTIL", relleno="#dddddd", lw=1.0)
L.text((X(XM) - RADAR_W / 2 - 0.1, Z(Z_RADAR) + 0.15), "radar (rejilla 1,2 m) [EST]", 0.12, "MASTIL", ha="right", va="center")
# palo de fondeo y de popa
L.line((X(X_ANC), Z(Z_ROOF)), (X(X_ANC), Z(7.30)), "MASTIL", lw=1.3)
L.circle((X(X_ANC), Z(7.00)), 0.30, "MASTIL", relleno="#222222")
L.text((X(X_ANC) + 0.35, Z(7.00)), "M1 bola de fondeo (0,60 m) [al fondear]", 0.12, "MASTIL", va="center")
L.line((X(X_STERN), Z(zd(X_STERN))), (X(X_STERN), Z(Z_TOWL + 0.15)), "MASTIL", lw=1.3)
# antenas
for xx in (7.80,):
    L.line((X(xx), Z(Z_ROOF)), (X(xx), Z(7.05)), "MASTIL", lw=0.8)
L.text((X(7.2), Z(7.2)), "antenas VHF/AIS\n(x 7,80, y +-1,40)", 0.11, "MASTIL", ha="right")
# luces en el perfil
colmap = {"LUZ_BL": "#ffe680", "LUZ_RO": "#ff8080", "LUZ_VE": "#80e0a0", "LUZ_AM": "#ffc040"}
lab_off = {"L1": (0.55, 0.0), "L2": (0.7, 0.0), "L3": (0.7, 0.0), "L8": (0.7, 0.0), "L4": (-0.9, 0.55), "L5": (-0.9, 0.2), "L6": (-0.35, 0.45), "L7": (-0.35, 0.3), "L9": (0.35, 0.3), "L10": (0.7, -0.25)}
for l in LUCES:
    lid, x, z, capa = l[0], l[5], l[7], l[8]
    ycs = 0.0
    if lid in ("L4", "L5"): x = X_SIDE - (0.12 if lid == "L5" else 0.0)
    L.circle((X(x), Z(z)), 0.12, capa, relleno=colmap[capa], lw=1.3)
    dx, dz = lab_off[lid]
    L.line((X(x), Z(z)), (X(x) + dx * 0.8, Z(z) + dz), capa, lw=0.7)
    L.text((X(x) + dx, Z(z) + dz - 0.06), lid, 0.22, capa, bold=True, ha="left" if dx > 0 else "right")
# cotas verticales (sobre cubierta, a la derecha del mastil)
xv = XM + 2.2
def vdim(x_m, z0, z1, off, txt): L.dim((X(x_m), Z(z0)), (X(x_m), Z(z1)), off, txt, "COTAS", 0.12)
zh = zd(XM)
L.line((X(XM) - 0.4, Z(zh)), (X(XM) + 3.2, Z(zh)), "COTAS", ls="--", lw=0.6); L.text((X(XM) + 3.25, Z(zh) - 0.05), "cubierta continua z %.3f (x 8,30)" % zh, 0.11, "COTAS")
for (zz, nm) in ((Z_L1, "L1"), (Z_L2, "L2"), (Z_L8, "L8"), (Z_L3, "L3"), (Z_SIDE, "L4/L5")):
    L.line((X(XM) + 0.2 if nm != "L4/L5" else X(X_SIDE) + 0.2, Z(zz)), (X(XM) + 2.0 + 0.3 * (nm == "L4/L5"), Z(zz)), "COTAS", ls="--", lw=0.5)
vdim(XM + 2.0, zh, Z_L1, -0.0, "")
cot = [(Z_L1, "L1  h = %.2f m (>= 6,55)" % (Z_L1 - zh)), (Z_L2, "L2  %.2f" % (Z_L2 - zh)), (Z_L8, "L8  %.2f" % (Z_L8 - zh)), (Z_L3, "L3  %.2f (>= 4,00)" % (Z_L3 - zh)), (Z_SIDE, "L4/L5  %.2f (<= %.2f)" % (Z_SIDE - zd(X_SIDE), 0.75 * (Z_L1 - zh)))]
for zz, tx in cot:
    L.text((X(XM) + 2.05, Z(zz) + 0.02), tx, 0.12, "COTAS")
# separaciones
L.dim((X(XM) - 1.0, Z(Z_L3)), (X(XM) - 1.0, Z(Z_L2)), -0.0, "", "COTAS")
L.line((X(XM) - 0.3, Z(Z_L3)), (X(XM) - 1.0, Z(Z_L3)), "COTAS", ls="--", lw=0.5); L.line((X(XM) - 0.3, Z(Z_L2)), (X(XM) - 1.0, Z(Z_L2)), "COTAS", ls="--", lw=0.5)
L.text((X(XM) - 1.1, (Z(Z_L3) + Z(Z_L2)) / 2), "L2-L3 = %.2f (>= 2,00)" % (Z_L2 - Z_L3), 0.12, "COTAS", ha="right", rot=90, va="center")
L.line((X(XM) - 0.3, Z(Z_L8)), (X(XM) - 1.6, Z(Z_L8)), "COTAS", ls="--", lw=0.5); L.line((X(XM) - 0.3, Z(Z_L1)), (X(XM) - 1.6, Z(Z_L1)), "COTAS", ls="--", lw=0.5)
L.dim((X(XM) - 1.6, Z(Z_L8)), (X(XM) - 1.6, Z(Z_L1)), 0.0, "", "COTAS")
L.text((X(XM) - 1.7, (Z(Z_L8) + Z(Z_L1)) / 2), "L1-L8 = %.2f (>= 2,00)" % (Z_L1 - Z_L8), 0.12, "COTAS", ha="right", rot=90, va="center")
# cotas longitudinales
yb = oz - 0.9
L.dim((X(0), yb), (X(XM), yb), -0.0, "L1 a espejo: %.2f" % XM, "COTAS")
L.dim((X(XM), yb - 0.7), (X(X_SIDE), yb - 0.7), 0.0, "", "COTAS"); L.text((X(X_SIDE) - 0.05, yb - 1.05), "L4/L5 a 0,30 m a popa de L1 (x %.2f) <= x L1 [Anexo I 3(b)]" % X_SIDE, 0.12, "COTAS", ha="right")
L.dim((X(0), yb - 1.4), (X(X_STERN), yb - 1.4), 0.0, "", "COTAS"); L.text((X(X_STERN) + 0.1, yb - 1.55), "L6/L7 a %.2f del espejo" % X_STERN, 0.12, "COTAS")
L.dim((X(XM), yb - 2.1), (X(X_ANC), yb - 2.1), 0.0, "", "COTAS"); L.text((X(X_ANC) - 0.1, yb - 2.25), "L9 a %.2f de L1 (x %.2f)" % (X_ANC - XM, X_ANC), 0.12, "COTAS", ha="right")
L.text((ox, yb - 3.0), "Alturas sobre la cubierta continua mas alta (Anexo I 2(a)); z base mastil 5,05 (techo); tope del mastil z %.2f (%.2f sobre la flotacion; C0: 8,05 = 7,07 m)." % (Z_MAST_TOP, Z_MAST_TOP - T), 0.13)
# --------------- detalle frontal del mastil
fx, fz0 = 28.4, Z(0) + 4.5               # eje central del detalle; dibujo de z con el mismo origen vertical
FX = lambda y: fx + y                    # estribor (+y) a la derecha, vista desde proa
FZ = lambda z: Z(z)
L.text((fx - 4.4, FZ(10.15)), "DETALLE A: VISTA DE FRENTE DEL MASTIL DE LUCES (desde proa; estribor a la derecha)", 0.2, "TEXTO", bold=True)
L.line((fx - 4.2, FZ(Z_ROOF)), (fx + 4.2, FZ(Z_ROOF)), "CABINA", lw=1.4); L.text((fx + 1.8, FZ(Z_ROOF) - 0.3), "techo z 5,05  (borde y +-1,60)", 0.11, "CABINA")
L.line((fx - 1.55, FZ(Z_ROOF)), (fx - 1.55, FZ(Z_ROOF + RAIL_H)), "CABINA", lw=0.7); L.line((fx + 1.55, FZ(Z_ROOF)), (fx + 1.55, FZ(Z_ROOF + RAIL_H)), "CABINA", lw=0.7)
L.line((fx - 1.55, FZ(Z_ROOF + RAIL_H)), (fx + 1.55, FZ(Z_ROOF + RAIL_H)), "CABINA", ls="--", lw=0.6)
L.rect(fx - D_MAST / 2, FZ(Z_BASE), fx + D_MAST / 2, FZ(Z_MAST_TOP), "MASTIL", lw=1.3)
L.rect(fx - RADAR_W / 2, FZ(Z_RADAR) - RADAR_H / 2, fx + RADAR_W / 2, FZ(Z_RADAR) + RADAR_H / 2, "MASTIL", relleno="#dddddd", lw=1.0)
L.text((fx, FZ(Z_RADAR) - 0.04), "RADAR", 0.12, "MASTIL", ha="center", va="center")
L.line((fx - 0.5, FZ(Z_BASE)), (fx + 0.5, FZ(Z_BASE) + 0.4), "MASTIL", lw=0.6)
L.text((fx + 0.35, FZ(Z_BASE) + 0.1), "pivote de abatimiento (z 5,60)", 0.1, "MASTIL")
def lamp(y, z, capa, nm, dx=0.3, side=1):
    L.circle((FX(y), FZ(z)), 0.11, capa, relleno=colmap[capa], lw=1.2)
    L.text((FX(y) + side * (0.17 + dx), FZ(z)), nm, 0.17, capa, bold=True, ha="left" if side > 0 else "right", va="center")
lamp(0, Z_L1, "LUZ_BL", "L1", 0.0)
lamp(0, Z_L8, "LUZ_BL", "L8", 0.0)
for dy, nm in ((+R_TWIN, ""), (-R_TWIN, "")):
    pass
# gemelas: vista de frente: L2a (proa) tapa a L2b (popa); se dibuja el brazo
L.circle((fx, FZ(Z_L2)), 0.11, "LUZ_BL", relleno=colmap["LUZ_BL"], lw=1.2); L.text((fx + 0.25, FZ(Z_L2)), "L2 gemelos a/b (x +-0,30)  [L10: misma base]", 0.14, "LUZ_BL", va="center")
L.circle((fx, FZ(Z_L3)), 0.11, "LUZ_RO", relleno=colmap["LUZ_RO"], lw=1.2); L.text((fx + 0.25, FZ(Z_L3)), "L3 gemelos a/b (x +-0,30)", 0.14, "LUZ_RO", va="center")
lamp(+Y_SIDE, Z_SIDE, "LUZ_VE", "L4 verde (x 8,00)", 0.0, +1)
lamp(-Y_SIDE, Z_SIDE, "LUZ_RO", "L5 roja (x 8,00)", 0.0, -1)
L.line((FX(-Y_SIDE), FZ(Z_ROOF)), (FX(-Y_SIDE), FZ(Z_SIDE) - 0.11), "MASTIL", lw=1.0); L.line((FX(Y_SIDE), FZ(Z_ROOF)), (FX(Y_SIDE), FZ(Z_SIDE) - 0.11), "MASTIL", lw=1.0)
# cotas del detalle
L.dim((fx - 1.55, FZ(Z_SIDE) + 0.5), (fx + 1.55, FZ(Z_SIDE) + 0.5), 0.0, "L4-L5 transversal = %.2f m (y +-%.2f)" % (2 * Y_SIDE, Y_SIDE), "COTAS")
L.line((fx - 1.55, FZ(Z_SIDE)), (fx - 1.55, FZ(Z_SIDE) + 0.55), "COTAS", lw=0.5); L.line((fx + 1.55, FZ(Z_SIDE)), (fx + 1.55, FZ(Z_SIDE) + 0.55), "COTAS", lw=0.5)
xd = fx - 2.9
for (z0, z1, tx) in ((Z_BASE, Z_L3, "base-L3 %.2f" % (Z_L3 - Z_BASE)), (Z_L3, Z_L8, "L3-L8 %.2f" % (Z_L8 - Z_L3)), (Z_L8, Z_L2, "L8-L2 %.2f" % (Z_L2 - Z_L8)), (Z_L2, Z_L1, "L2-L1 %.2f" % (Z_L1 - Z_L2))):
    L.line((fx - 0.3, FZ(z0)), (xd - 0.15, FZ(z0)), "COTAS", ls="--", lw=0.4); L.line((fx - 0.3, FZ(z1)), (xd - 0.15, FZ(z1)), "COTAS", ls="--", lw=0.4)
    L.dim((xd, FZ(z0)), (xd, FZ(z1)), 0.0, tx, "COTAS", 0.1)
L.dim((fx + 3.4, FZ(zh)), (fx + 3.4, FZ(Z_L1)), 0.0, "L1 sobre cubierta %.2f" % (Z_L1 - zh), "COTAS", 0.11)
L.line((fx + 2.6, FZ(zh)), (fx + 3.5, FZ(zh)), "COTAS", ls="--", lw=0.4); L.line((fx + 1.7, FZ(Z_L1)), (fx + 3.5, FZ(Z_L1)), "COTAS", ls="--", lw=0.4)
L.text((fx + 2.0, FZ(zh) + 0.1), "cubierta z %.2f" % zh, 0.1, "COTAS")
# --------------- esquema de sectores (planta)
sx, sy = 36.0, 13.6                               # centro del esquema
L.text((sx - 2.6, sy + 3.0), "DETALLE B: SECTORES (planta, proa a la derecha)", 0.15, "TEXTO", bold=True)
Ls = 0.17
L.poly([(sx - 3.0 * Ls * 3, sy - 0.5 * Ls * 6), (sx + 2.0 * Ls * 3, sy - 0.5 * Ls * 6), (sx + 3.3 * Ls * 3, sy), (sx + 2.0 * Ls * 3, sy + 0.5 * Ls * 6), (sx - 3.0 * Ls * 3, sy + 0.5 * Ls * 6)], "CASCO", True, lw=1.2)
R = 2.0
def sector(a0, a1, capa, r=R, ls="-"):   # angulos desde la proa (x+), + estribor = hacia -y en pantalla (planta con proa a la derecha, estribor abajo)
    L.arc((sx, sy), r, -a1, -a0, capa, lw=1.2, ls=ls)
    for a in (a0, a1):
        L.line((sx, sy), (sx + r * math.cos(math.radians(-a)), sy + r * math.sin(math.radians(-a))), capa, "-" if capa != "SECTOR" else "-", 0.8)
sector(-112.5, 112.5, "LUZ_BL", R)                    # L1 y L8: 225 deg
sector(0, 112.5, "LUZ_VE", R * 0.8); sector(-112.5, 0, "LUZ_RO", R * 0.8)
sector(180 - 67.5, 180 + 67.5, "LUZ_BL", R * 0.6)          # popa 135
L.circle((sx, sy), R * 0.5, "SECTOR", lw=0.9, ls="--"); L.text((sx - 1.0, sy - 0.1), "L2, L3, L9, L10: 360 deg", 0.1, "SECTOR")
L.text((sx - 1.2, sy + R + 0.1), "L1/L8: 225 deg", 0.11, "LUZ_BL"); L.text((sx + 0.3, sy - R - 0.25), "L4 verde 112,5 deg (estribor)", 0.11, "LUZ_VE"); L.text((sx + 0.3, sy + R * 0.8 + 0.35), "L5 roja 112,5 deg (babor)", 0.11, "LUZ_RO")
L.text((sx - R * 0.6 - 1.3, sy - 0.4), "L6/L7: 135 deg", 0.11, "LUZ_BL")
# --------------- cuadros
y0 = 8.2
L.text((0.6, y0 + 0.25), "CUADRO 1 - LUCES: Nro de luz, color, alcance y angulo de vision (alcances: Regla 22 para 20 m <= L < 50 m)", 0.2, "TEXTO", bold=True)
fil = [["Nro", "Luz", "Color", "Alcance", "Angulo de vision", "Posicion x / y / z (m)", "h cubierta (m)"]] + CUADRO_A
yA = L.tabla(0.6, y0, [0.7, 4.6, 2.5, 1.2, 3.6, 3.4, 1.4], fil, 0.115, 0.215)
L.text((0.6, yA - 0.3), "L2, L3, L7, L9, L10: faroles de 2 MN [NV: sin hoja de fabricante, F66]; L4/L5/L6: farolas separadas (L >= 20 m, Regla 21). Sin luz de maniobra (Anexo I 12: no obligatoria).", 0.11)
L.text((0.6, yA - 0.55), "Marcas (negras, diam. >= 0,60 m): M1 bola de fondeo (x1); M2 dos bolas NUC (x2, sep. >= 1,50 m); M3 rombo de remolque > 200 m. Sin marcas de maniobra restringida (no aplica).", 0.11)
xB = 21.7
L.text((xB, y0 + 0.25), "CUADRO 2 - CONDICION DE NAVEGACION / LUCES VISIBLES SIMULTANEAMENTE", 0.2, "TEXTO", bold=True)
filB = [["Condicion de navegacion", "Nros de las luces visibles"]] + [[c[0], c[1]] for c in CUADRO_B]
yB = L.tabla(xB, y0, [8.2, 9.8], filB, 0.115, 0.215)
# cuadro de verificaciones
L.text((xB, yB - 0.55), "CUADRO 3 - DISTANCIAS VERIFICADAS (Anexo I; detalle en c4_luces_verificacion.txt)", 0.18, "TEXTO", bold=True)
sel = [["Id", "Verificacion", "Requerido", "Adoptado", "Cumple"]]
for v in V:
    if v["id"] in ("V01", "V04", "V14b", "V15b", "V19b", "V05", "V06", "V09", "V11", "V13"):
        sel.append([v["id"], v["verificacion"][:46], v["requerido"][:22], v["adoptado"][:34], v["cumple"]])
L.tabla(xB, yB - 0.75, [0.6, 7.2, 3.2, 5.8, 1.2], sel, 0.105, 0.2)
L.save(os.path.join(OUT, "C4_02_luces_marcas"))
P("\nPlano: salida_c4s/C4_02_luces_marcas.{dxf,png}")
open(os.path.join(OUT, "c4_luces_verificacion.txt"), "w", encoding="utf-8").write(log.getvalue())
