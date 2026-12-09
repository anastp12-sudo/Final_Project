"""A3-200 (C3 v14.1): planos de estructura (plan de fondo, plan de cubierta, S1 #14, S2 #30, BH3 y TUNEL) con los ESCANTILLONES v14.1 de A4-185/186 (n_cg 2,496 g, p fondo 117,1 kPa; c3_abs_miembros.csv v14.1: 35 de 56 perfiles cambian) y la geometria v14
(tuneles de helice, ejes paralelos y +-1,10, hub z 0,2299, bocina x 3,66, arbotante x 1,875 sobre el techo del tunel, motor +0,03 m). Derivado de c3_185 (v13).
Reproducir: python3 -I c3_200_planos_v141.py  ->  salida_c3/ (archivos c3_200_* y C3_200_*_v141) (CSV, JSON, TXT, DXF en mm, PNG)
Entradas (solo lectura): casco.py + casco_params.json, c0_v14.py (CT), salida_c04/arreglo_general.json (v14), ../agente4/c3_salida/c3_abs_miembros.csv (v14).
Convenciones: x desde el espejo (+proa), y + estribor, z desde linea base. Cuaderna #n en x = 0,5 n. Secciones HACIA PROA (estribor a la derecha). Ninguna regresion (R2 n/a); [PH] hipotesis de geometria."""
import os, sys, json, math, csv, io
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import ezdxf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
import c0_v14 as V14
CT = V14.CT
OUT = os.path.join(HERE, "salida_c3"); os.makedirs(OUT, exist_ok=True)
cs = C.Casco(); A = json.load(open(os.path.join(HERE, "salida_c04", "arreglo_general.json")))
zk = lambda x: float(cs.zk(x)); zc = lambda x: float(cs.zc(x)); hc = lambda x: float(cs.hc(x)); hd = lambda x: float(cs.hd(x)); zd = lambda x: float(cs.zd(x)); cb = lambda x: float(cs.comb(x))
beta = lambda x: float(cs.beta(x))
LW = 19.5; XTOP = float(cs.x_top)
log = io.StringIO()
def P(*a):
    s = " ".join(str(v) for v in a); print(s); print(s, file=log)

# ============================================================== 1. RETICULA DE CUADERNAS (numeracion = estaciones de C0, x = 0,5 n)
BH = {4: "BH1", 11: "BH2", 20: "BH3", 28: "BH4", 36: "BH5"}                      # C0 v13: x 2,0; 5,5; 10,0; 14,0; 18,0
st_BU = {2, 12, 14, 16, 18}                                                      # reforzadas: popa/arbotante-timon (#2) y apoyos de bancada en E3 (x 6..9)
st_loc = {8}                                                                     # varenga local de bocina/pasacasco v14: #8 (x 4,00; el eje sale por el forro en x 3,66 y atraviesa #8 a 0,053 m sobre el forro)
stations = sorted(set([0, 1, 2, 3, 4, 6, 8, 10, 11, 12, 14, 16, 18, 20, 22, 24, 26, 28] + list(range(29, 42))))
def tipo(n):
    if n in BH: return "BH"
    if n in st_BU: return "BU"
    if n in st_loc: return "VL"
    return "C"
FR = [dict(n=n, x=0.5 * n, tipo=tipo(n), mamp=BH.get(n, "")) for n in stations]
xf = np.array([f["x"] for f in FR])
zona = lambda x: ("E1 pique de popa (servo/timones)" if x < 2.0 else "E2 auxiliares/tanques" if x < 5.5 else "E3 sala de maquinas" if x < 10.0 else "E4 alojamiento" if x < 14.0 else "E5 panol (zona de slamming)" if x < 18.0 else "E6 pique de proa (colision)")
P("== 1. Reticula de cuadernas (numeracion C0: #n en x = 0,5 n) ==")
P("Paso de cuadernas: 0,5 m (E1, x 0-2), 1,0 m (E2-E4, x 2-14), 0,5 m (E5 + E6, x 14-20,5). BH2 (#11, x 5,5) cae fuera de la grilla de 1,0 m: tramos 0,5 m a cada lado.")
for f in FR: P(f"  #{f['n']:>2d}  x={f['x']:5.2f} m  {f['tipo']:<2s} {f['mamp']:<4s} {zona(f['x'])}")
dx = np.diff(xf)
P(f"Luz entre cuadernas (= luz de los longitudinales): min {dx.min():.2f}, max {dx.max():.2f} m; cuadernas totales {len(FR)} (de ellas mamparos {len(BH)}, BU {len(st_BU)}, local VL {len(st_loc)}).")

# ============================================================== 2. LONGITUDINALES
PITCH_B = 0.30; PITCH_C = 0.40                                                   # fondo / cubierta (proyectados en y); costado: n_s intervalos iguales
N_SIDE = 4                                                                       # 3 longitudinales intermedios + barra de pantoque + trancanil
Y_BED = [0.65, 1.55]                                                             # vagras de bancada (motor y = 1,10 +- 0,45) [PH: pendiente de plano del D16 MH, NV]
X_BED = (5.5, 10.0)
MARG = 0.15                                                                      # el longitudinal termina si hc(x) < y + MARG (se une a la barra de pantoque)
X_LONG0, X_LONG1 = 0.0, 18.0                                                     # longitudinales continuos hasta BH5; en el pique de proa: sistema transversal
def interval_ok(f, xs):
    ok = [f(x) for x in xs]; seg = []; ini = None
    for x, o in zip(xs, ok):
        if o and ini is None: ini = x
        if (not o) and ini is not None: seg.append((ini, xprev)); ini = None
        xprev = x
    if ini is not None: seg.append((ini, xprev))
    return seg
xg = np.arange(X_LONG0, X_LONG1 + 1e-9, 0.05)
LONG = []   # dict(id, grupo, y/frac, x0, x1)
yb = []
for k in range(1, 10):
    y = PITCH_B * k
    for yy in Y_BED:
        if abs(y - yy) <= 0.075: y = yy
    yb.append(y)
    seg = interval_ok(lambda x: hc(x) >= y + MARG, xg)
    for (a, b) in seg:
        # ajustar a cuadernas: arranca en la primera cuaderna >= a, termina en la ultima <= b
        xa = xf[xf >= a - 1e-9].min() if a > 0.01 else 0.0; xb = xf[xf <= b + 1e-9].max()
        if xb > xa: LONG.append(dict(id=f"LF{k}", grupo="fondo", y=y, x0=float(xa), x1=float(xb), bed=any(abs(y - yy) < 1e-9 for yy in Y_BED)))
for k in range(1, 10):
    pass
for k in range(1, 10):
    y = PITCH_C * k
    seg = interval_ok(lambda x: hd(x) >= y + 0.15, xg)
    for (a, b) in seg:
        xa = xf[xf >= a - 1e-9].min() if a > 0.01 else 0.0; xb = xf[xf <= b + 1e-9].max()
        if xb > xa: LONG.append(dict(id=f"LC{k}", grupo="cubierta", y=y, x0=float(xa), x1=float(xb), bed=False))
for j in range(1, N_SIDE):
    LONG.append(dict(id=f"LS{j}", grupo="costado", y=j / N_SIDE, x0=0.0, x1=X_LONG1, bed=False))      # y = fraccion entre pantoque y trancanil
# paso verdadero (a lo largo de la plancha) en el fondo y en el costado
P("\n== 2. Longitudinales ==")
P(f"Fondo: paso proyectado {PITCH_B} m (9 por banda max.); paso verdadero a lo largo del fondo = 0,30/cos(beta): ")
for xx in (0.0, 2.0, 5.5, 8.0, 10.0, 14.0, 16.0, 18.0):
    b_ = math.radians(beta(xx)); ws = math.hypot(hc(xx), zc(xx) - zk(xx))
    wl = math.hypot(hd(xx) - hc(xx), zd(xx) - zc(xx))
    P(f"   x={xx:5.2f}: beta {beta(xx):5.1f} deg, paso verdadero {PITCH_B / math.cos(b_):.3f} m, ancho de fondo (quilla-pantoque) {ws:.3f} m, altura de costado (pantoque-trancanil) {wl:.3f} m -> paso costado {wl / N_SIDE:.3f} m")
P("Longitudinales de fondo (y = 0,30 k; k=2 y k=5 desplazados a 0,65 y 1,55 = vagras de bancada en E3):")
for L_ in LONG:
    if L_["grupo"] == "fondo": P(f"   {L_['id']:<4s} y={L_['y']:.2f}  x {L_['x0']:5.1f} -> {L_['x1']:5.1f} (cuadernas #{int(L_['x0']*2)} -> #{int(L_['x1']*2)}){'  [VAGRA DE BANCADA entre BH2 y BH3]' if L_['bed'] else ''}")
nlong_f = sum(1 for l in LONG if l["grupo"] == "fondo")
# metros de longitudinal por grupo (por banda y total)
mlong = {g: 2 * sum(l["x1"] - l["x0"] for l in LONG if l["grupo"] == g) for g in ("fondo", "cubierta", "costado")}
mlong["costado"] = 2 * (N_SIDE - 1) * X_LONG1
P(f"Metros de longitudinal (ambas bandas): fondo {mlong['fondo']:.1f}, costado {mlong['costado']:.1f}, cubierta {mlong['cubierta']:.1f}")

# ============================================================== 3. SALA DE MAQUINAS: bancadas, bulárcamas, bocina, arbotante, izado
mot = A["sala_maquinas"]["motores"][0]; ESCM = A["cubierta"]["escotillas_motores"][0]
Z_PIE = 0.63                                                                    # [PH, v14: motor +0,03 m -> 0,63 (v13 0,60)] cara superior de la vagra INTERIOR (y 0,65): carter minimo 0,729 (v13 0,699) (A3-150) - 0,10 m de apoyo [EST]; NV plano D16 MH
Z_PIE_EXT = 0.79                                                                # [PH] vagra EXTERIOR (y 1,55): el forro llega a z ~0,61 -> con 0,60 no habria vagra; patas altas = forro + 0,15 m minimo; v14: 0,79 (v13 0,76)
Z_TOP = {Y_BED[0]: Z_PIE, Y_BED[1]: Z_PIE_EXT}
P("\n== 3. Sala de maquinas (E3 x 5,5-10,0) ==")
P(f"Vagras de bancada (motor y +-1,10; patas a +-0,45 m [PH, NV]): y = +-{Y_BED[0]} y +-{Y_BED[1]}, x {X_BED[0]}-{X_BED[1]} (continuas BH2->BH3; continuan como longitudinales ordinarios fuera de E3). Cara superior z {Z_PIE} (interior) / {Z_PIE_EXT} (exterior) [PH].")
P("   ALERTA GEOMETRICA: con carter a z 0,699 y semiancho 0,535 (A3-150) el forro a y 1,55 esta a z ~0,61-0,64: la pata exterior NO puede apoyar a z 0,60 (altura de vagra <= 0): hace falta pata alta (z >= 0,76) o motor mas hacia crujia / inclinado; depende del plano del D16 MH [NV, pedir a A2].")
for xx in (5.5, 6.0, 6.5, 7.0, 8.0, 9.0, 9.5, 10.0):
    hh = []
    for yy in Y_BED:
        zsh = zk(xx) + (zc(xx) - zk(xx)) * min(yy, hc(xx)) / hc(xx)
        hh.append(Z_TOP[yy] - zsh)
    P(f"   x {xx:4.1f}: altura de vagra de bancada sobre el forro = {hh[0]:.3f} (y 0,65) / {hh[1]:.3f} m (y 1,55); profundidad bajo el piso (z 0,70) en crujia = {0.70 - zk(xx):.3f} m")
P("Bancadas con motor inclinado 2,15 deg (A3-150 opcion A): sobre 2,5 m de largo el plano de apoyo sube/baja " + f"{2.5 * math.tan(math.radians(2.15)):.3f} m: la cara superior de la vagra NO es horizontal (calzas/chocks o vagra inclinada).")
bocina = dict(x=3.66, y=1.10, z=0.534)                                           # A3-151: salida del eje por el fondo
P(f"Pasacasco/bocina: x {bocina['x']}, y {bocina['y']}, z {bocina['z']} (v14; v13 x 4,416; el eje, paralelo a crujia, sale por el forro a x 3,66 a proa del fin del tunel x 2,995; plancha/doblador 500x500x8 [A4-186]; varenga local VL en #8, x 4,00: el eje la cruza a 0,053 m sobre el forro: abertura con collar [A3-199]); eje 105 mm [NV clase]; BH2: la linea de ejes P1b (A3-182, paralela a crujia) cruza a y 1,10, z 0,770 (v14; prensaestopa en BH2: refuerzo local del mamparo); bocina/pasacasco x 3,66 (entre #6 y #8: doblador local + varenga VL #8 reforzada T200x8+80x10, y 0,6-1,6).")
arb = dict(x=1.875, y=1.10, z=0.304)                                              # A3-168: arbotante x 1,87; cojinete y 1,68 (A3-151 S1)
P(f"Arbotante (P1b: y 1,10, pata unica ARRIBA hasta el TECHO DEL TUNEL (cielo z 0,77; pata ~0,47 m; v14): cartela 400x400x12 sobre el techo; cojinete x {arb['x']}, y {arb['y']}, z {arb['z']}: pie sobre el techo del tunel entre el anillo de x 1,75 (= cuaderna local #3.5) y BH1 (x 2,0): cuaderna extra VL#3.5 [coherente con A4-186].")
FR.append(dict(n=3.5, x=1.75, tipo="VL", mamp=""))
# izado y escotilla
P(f"Escotilla de motor C0: x {ESCM['x0']}-{ESCM['x1']} (y 0,45-1,75; 2,2 x 1,3 m). BH2 (x 5,5) cae DENTRO del vano (0,2 m): el mamparo estanco quedaria interrumpido por una tapa abulonada.")
P("   Opcion A (C0, A3-83): viga/cuaderno de BH2 desmontable en el parche [C3, NV]: mala (el mamparo estanco depende de una junta abulonada).")
P("   Opcion B (propuesta A3-173): escotilla x 5,62-7,50 (largo 1,88 m, ancho 1,30): BH2 + 0,12 m de ala; el motor solo (L ~ 1,70 m [NV]) pasa con 0,09 m a cada lado; limite de proa = mamparo de popa de cabina (x 7,5).")
P("   Cancamos C0 x 6,1 y 6,9 (y +-1,10): se proponen en x 6,0 (#12) y 7,0 (#14) = cuadernas BU, para cargar directo a bulárcamas; con vigas de izado DESMONTABLES apoyadas en vagras de escotilla (y 0,45 y 1,75).")
SWL = 2.5; P(f"   Carga de diseno por cancamo (conservadora, uno solo toma la linea): {SWL} t = {SWL * 9.81:.1f} kN (regla fija factores; A4).")

# ============================================================== 4. LUCES DE CARGA (quien las fija) -- geometria pura
def span_fr(x0, x1):
    s = np.diff(xf[(xf >= x0 - 1e-9) & (xf <= x1 + 1e-9)]); return float(s.min()), float(s.max())
luces = []
def add(m, panel, luz, fija, nota): luces.append(dict(miembro=m, luz_o_panel=panel, miembro_que_fija_la_luz=fija, comentario=nota))
a_, b_ = 0.5, 1.0; a2, b2 = span_fr(14, 20.5)
add("Plancha de fondo", f"s = {PITCH_B:.2f} m (lado menor: separacion de longitudinales) x l = 1,0 m (E2-E4; 0,5 m junto a BH2) / 0,5 m (E1, E5, E6)", "s: longitudinales; l: cuadernas", "panel largo (l/s >= 3,3): flexion en una direccion (secundario fija s)", "ISO/ABS usan s y l (regla pendiente)")
add("Plancha de costado", f"s = 0,29-0,37 m x l = 1,0 m (0,5 m en E1, E5, E6)", "longitudinales de costado / cuadernas", "idem", "paso verdadero: ver seccion 2")
add("Plancha de cubierta", f"s = {PITCH_C:.2f} m x l = 1,0 m (0,5 m en E1, E5, E6)", "longitudinales de cubierta / cuadernas (baos)", "idem", "")
add("Longitudinal de fondo (secundario)", "l = distancia entre cuadernas = 0,5 m (E1, E5-E6, slamming) / 1,0 m (E2-E4) / 0,5 m junto a BH2 (E2: #6,#8,#10 c/1,0 m)", "CUADERNA (bularcama) o MAMPARO, el que este mas cerca", "apoyos = cuadernas; los longitudinales pasan por las cuadernas con collar; terminan en BH5", "la luz NO es la distancia entre mamparos")
add("Longitudinal de costado (secundario)", "igual al de fondo", "cuadernas", "", "")
add("Longitudinal de cubierta (secundario)", "igual; interrumpido por escotillas (marco de escotilla)", "cuadernas / baos reforzados", "", "")
add("Cuaderna de fondo (varenga) y costado", "varenga: de quillote (y 0) a vagra de bancada (0,65), a la 2.a (1,55) y al pantoque: tramos 0,65 / 0,90 / ~hc-1,55 (E3); sin vagras: quillote->pantoque (hasta 2,7 m) a 2,4 m", "VAGRAS (quillote, bancadas, pantoque) y costado", "luz de la varenga = entre vagras de apoyo; costado: pantoque -> trancanil (~1,4-2,0 m)", "miembro principal (A4 verifica)")
add("Bao de cubierta / cuaderna de cubierta", "de trancanil a vagra de escotilla/cabina (y 1,6 en cabina x 7,5-13) o a crujia con puntal/vagra central", "paredes de cabina (y +-1,6) y vagra central; marco de escotilla", "6,0 m manga sin apoyos intermedios NO es razonable: puntales o vagra central [A4]", "E4: altura de bao <= 0,09 m bajo cubierta (C0 A3-51, margen 21 mm): bao fuerte sobre cubierta dentro de la huella de cabina (escalon 0,494 m) o puntales")
add("Vagra de bancada", "BH2 -> BH3 (4,5 m) apoyada en las cuadernas BU a 1,0 m", "CUADERNAS BU (#12,#14,#16,#18) y BH2/BH3", "luz de flexion 1,0 m; el empuje (22-24 kN) y la reaccion de par recorren los 4,5 m (axial)", "A4 (C3.8.1)")
add("Mamparo estanco (rigidizador vertical)", "altura del mamparo ~2,45 m, con 1 trabe horizontal ~z 1,45 [PH] -> luz 1,0-1,4 m", "TRABE HORIZONTAL y fondo/cubierta", "BH3: separacion de rigidizadores 0,40 m [PH]", "A4 (C3.9.2)")
add("Cartela de arbotante", "pie de 0,28-0,40 m entre #3.5 y BH1", "BH1 y cuaderna local #3.5", "", "A4 (C3.8.2)")
with open(os.path.join(OUT, "c3_200_luces_de_carga.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(luces[0].keys())); w.writeheader(); w.writerows(luces)
P("\n== 4. Luces de carga y miembro que las fija (geometria; el valor lo da la regla) ==")
for l_ in luces: P(f"  - {l_['miembro']}: {l_['luz_o_panel']} | fija: {l_['miembro_que_fija_la_luz']} | {l_['comentario']}")

# ============================================================== 7b. ESCANTILLONES (A4-152/153, ABS HSC 2013 Part 3; propuesta, A3-184 revisa) Y LINEA DE EJES P1b (A3-182)
import re as _re
_A4 = list(csv.DictReader(open(os.path.join(HERE, "..", "agente4", "c3_salida", "c3_abs_miembros.csv"), encoding="utf-8")))
ZONAS_A4 = {"E1": (0, 2), "E2": (2, 5.5), "E3": (5.5, 10), "E4": (10, 14), "E5a": (14, 16), "E5b": (16, 18), "E6": (18, 20.5)}
def A4v(clase, z):
    for r in _A4:
        if r["clase"] == clase and r["zona"] == z: return r["adopt"] or r["prov"]
def zona_a4(x):
    for z, (a, b) in ZONAS_A4.items():
        if a <= x < b: return z
    return "E6"
def perfiles(clase, x0, x1):
    out = []
    for z, (a, b) in ZONAS_A4.items():
        if b > x0 + 1e-9 and a < x1 - 1e-9:
            v = A4v(clase, z)
            if v and v not in out: out.append(v)
    return " / ".join(out)
P1B = dict(hub=(1.30, 1.10, V14.HUB), arb=(1.875, 1.10, 0.304), pas=(3.66, 1.10, 0.534), bh2=(5.50, 1.10, 0.770), brida=(6.50, 1.10, V14.Z_FL), eps=V14.EPS)   # v14 (A3-192, c0_v14.py): ejes paralelos y +-1,10, eps 7,33 gr
def tabla_zonas(h, x0, y0, dy=0.17, hh=0.12, filas=None):
    h.text((x0, y0), "ESCANTILLONES POR ZONA (ABS HSC 2013 Part 3; A4-152/153; n_cg 2,496 g (Coastal), p fondo 117,1 kPa; Al 5083-H116 chapas / 6082-T6 perfiles). Espesores en mm", hh * 1.15, "TEXTO", ha="left")
    for i, f in enumerate(filas): h.text((x0, y0 - dy * (i + 1)), f, hh, "TEXTO", ha="left")
def filas_fondo():
    F = ["zona  | x [m]      | chapa fondo/costado/cubierta | long. fondo (paso 300) | long. costado (3/banda) | varenga | cuaderna costado"]
    for z, (a, b) in ZONAS_A4.items():
        F.append("%-5s | %4.1f-%-5.1f | %s/%s/%s | %s | %s | %s | %s" % (z, a, b, A4v("chapa fondo", z), A4v("chapa costado", z), A4v("chapa cubierta", z), A4v("long. fondo", z), A4v("long. costado", z), A4v("varenga (piso)", z), A4v("cuaderna de costado", z)))
    return F
def lineas_zonas(h, ymax, ymin):
    for z, (a, b) in ZONAS_A4.items():
        h.line((a, ymin), (a, ymax), "NUMERACION", dash=True); h.text((a + 0.05, ymax + 0.05), z, 0.12, "NUMERACION", ha="left")
def esc_miembro(f):
    x = f["x"]; z = zona_a4(x)
    if f["tipo"] == "BH":
        return "chapa 5 mm; refuerzo inf. L60x40x4 c/400; trabe T70x4+40x6 [A4-153/154]"
    return "varenga %s; cuaderna costado %s; bao lat. %s; bao central %s (3,2 m sin puntales)" % (A4v("varenga (piso)", z), A4v("cuaderna de costado", z), A4v("bao lateral", z), A4v("bao central (3,2 m sin puntales)", z))
def esc_long(l):
    cl = {"fondo": "long. fondo", "costado": "long. costado", "cubierta": "long. cubierta"}[l["grupo"]]
    v = perfiles(cl, l["x0"], l["x1"])
    return (v + (" (bancada v14.1: vagra de fondo T140x8+50x8 + alma 8 / ala 100x10, h 0,31-0,36 m int. / 0,17-0,20 m ext. [A4-186; A3-200])" if l["bed"] else ""))

# ============================================================== 5. CSV de miembros
rows = []
for f in sorted(FR, key=lambda f: f["x"]):
    rows.append(dict(id=f"#{f['n']:g}", tipo={"BH": "mamparo estanco " + f["mamp"], "BU": "cuaderna reforzada (bularcama)", "VL": "varenga/cuaderna local", "C": "cuaderna"}[f["tipo"]], x_m=f["x"], y_m="", zona=zona(f["x"]), escantillon=esc_miembro(f)))
for l in LONG: rows.append(dict(id=l["id"], tipo=l["grupo"] + (" - vagra de bancada" if l["bed"] else ""), x_m=f"{l['x0']:.2f}-{l['x1']:.2f}", y_m=(f"{l['y']:.2f}" if l["grupo"] != "costado" else f"fraccion {l['y']:.2f} pantoque->trancanil"), zona="", escantillon=esc_long(l)))
with open(os.path.join(OUT, "c3_200_miembros.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# ============================================================== 6. PESO ESTRUCTURAL: ENVOLVENTE CON PLACEHOLDERS (no es resultado)
RHO = 2700.0
xs = np.linspace(0.0, XTOP, 4001); dxs = xs[1] - xs[0]
def area_bd(x, dz):                                                              # ancho verdadero del forro x factor de pendiente longitudinal
    return 1.0
dzk = np.gradient([zk(x) for x in xs], xs); dzd = np.gradient([zd(x) for x in xs], xs)
Wb = np.array([math.hypot(hc(x), zc(x) - zk(x)) for x in xs]); Ws = np.array([math.hypot(hd(x) - hc(x), zd(x) - zc(x)) for x in xs])
Hd = np.array([hd(x) for x in xs])
A_fondo = 2 * np.sum(Wb * np.sqrt(1 + dzk ** 2)) * dxs
A_cost = 2 * np.sum(Ws * np.sqrt(1 + dzd ** 2)) * dxs
A_cub = 2 * np.sum(Hd) * dxs
def area_sec(x):
    P_ = cs.poligono_seccion(x); P_ = np.vstack([P_[:3], [0.0, zd(x) + cb(x)], P_[3:]]) if False else None
    s = cs.seccion(x); pts = [(0, s[0][1]), (s[1][0], s[1][1]), (s[2][0], s[2][1]), (0, s[3][1]), (-s[2][0], s[2][1]), (-s[1][0], s[1][1])]
    X = np.array([p[0] for p in pts]); Z = np.array([p[1] for p in pts]); return 0.5 * abs(np.dot(X, np.roll(Z, -1)) - np.dot(Z, np.roll(X, -1)))
A_bh = {n: area_sec(0.5 * k) for k, n in [(4, "BH1"), (11, "BH2"), (20, "BH3"), (28, "BH4"), (36, "BH5")]}
A_esp = area_sec(0.0) / math.cos(math.radians(4.0))
A_tank = 2 * (2.65 * 1.857 + 2.65 * 1.33 + 2 * 0.5 * 1.33 * 1.857)               # 2 tanques integrales: pared interior + tapa + 2 testeros (aprox.) [EST]
# casilla (aparte: C0 la cuenta como superestructura 1,4 t, NO dentro del casco 12,5 t)
cab = A["cabina"]["planta_exterior"]; perim = sum(math.dist(cab[i], cab[(i + 1) % len(cab)]) for i in range(len(cab)))
A_casilla = perim * (5.05 - 2.46) + 0.5 * abs(sum(cab[i][0] * cab[(i + 1) % len(cab)][1] - cab[(i + 1) % len(cab)][0] * cab[i][1] for i in range(len(cab))))
# metros de refuerzo
perim_fr = []
for f in FR:
    x = f["x"]
    if x > XTOP or x > 20.5: continue
    perim_fr.append(2 * (math.hypot(hc(x), zc(x) - zk(x)) + math.hypot(hd(x) - hc(x), zd(x) - zc(x)) + hd(x)))      # fondo+costado+cubierta (semi x2)
m_fr = sum(perim_fr)
m_bed = 4 * (X_BED[1] - X_BED[0]); h_bed = 0.45
P("\n== 5. Peso estructural: AREAS y METROS (geometria real) y ENVOLVENTE con espesores PLACEHOLDER ==")
P(f"Area de forro (superficie desarrollada, incluye pendiente longitudinal): fondo {A_fondo:.1f} m2; costado {A_cost:.1f} m2; cubierta {A_cub:.1f} m2 (sin descontar escotillas, ~{2*2.2*1.3+0.36:.1f} m2); espejo {A_esp:.1f} m2")
P("Areas de mamparo (hasta cubierta): " + ", ".join(f"{k} {v:.2f}" for k, v in A_bh.items()) + f" m2; paredes de 2 tanques integrales {A_tank:.1f} m2 [EST]; casilla (paredes+techo) {A_casilla:.1f} m2 (aparte: superestructura 1,4 t C0).")
P(f"Metros: longitudinales fondo {mlong['fondo']:.0f}, costado {mlong['costado']:.0f}, cubierta {mlong['cubierta']:.0f} m (tot. {sum(mlong.values()):.0f}); perimetros de cuadernas {m_fr:.0f} m ({len(perim_fr)} cuadernas); vagras de bancada {m_bed:.0f} m; quillote {X_LONG1:.0f} m.")
esc = {  # [PH] = placeholders geometricos/de proyectista; ninguno es resultado ni sale de la regla
    "bajo":    dict(t_fondo=7, t_cost=6, t_cub=5, t_bh=5, t_esp=6,  t_tq=6,  kg_long=1.7, kg_fr=3.0, kg_bed=18, extra=0.08),
    "central": dict(t_fondo=8, t_cost=7, t_cub=6, t_bh=6, t_esp=8,  t_tq=8,  kg_long=2.4, kg_fr=4.5, kg_bed=26, extra=0.10),
    "alto":    dict(t_fondo=10, t_cost=8, t_cub=7, t_bh=7, t_esp=10, t_tq=10, kg_long=3.5, kg_fr=7.0, kg_bed=40, extra=0.14)}
P("Perfiles placeholder (area x 2700 kg/m3): longitudinal T 80x5+40x6 = 640 mm2 = 1,7 kg/m; 100x6+50x8 = 1 000 mm2 = 2,7; 120x6+60x8 = 1 200 mm2 -> 3,2 kg/m (3,5 redondeado). Cuaderna T 150x6+60x8 -> 1 380 mm2 = 3,7 kg/m; 200x6+60x8 = 1 680 mm2 = 4,5; 250x8+80x10 = 2 800 mm2 = 7,6 kg/m.")
res = {}
for k, e in esc.items():
    pl = RHO * 1e-3 * (e["t_fondo"] * A_fondo + e["t_cost"] * A_cost + e["t_cub"] * A_cub + e["t_esp"] * A_esp + e["t_bh"] * sum(A_bh.values()) + e["t_tq"] * A_tank)
    rf = e["kg_long"] * sum(mlong.values()) + e["kg_fr"] * m_fr + e["kg_bed"] * m_bed + e["kg_long"] * 1.5 * X_LONG1
    tot = (pl + rf) * (1 + e["extra"]) / 1000
    res[k] = dict(planchaje_t=pl / 1000, refuerzos_t=rf / 1000, extra_pct=100 * e["extra"], total_t=tot)
    P(f"  Escenario {k:<7s} (t fondo/cost/cub/BH = {e['t_fondo']}/{e['t_cost']}/{e['t_cub']}/{e['t_bh']} mm; kg/m long {e['kg_long']}, cuad {e['kg_fr']}): planchaje {pl/1000:.2f} t + refuerzos {rf/1000:.2f} t, +{100*e['extra']:.0f} % (soldadura, cartelas, desperdicio [EST]) = {tot:.2f} t")
tot_c = res["central"]["total_t"]; lam_lo, lam_hi = 10.9 / tot_c, 14.3 / tot_c
P(f"  Banda C0 10,9-14,3 t (12,5 t): el escenario central ({tot_c:.1f} t) equivale a un multiplicador de masa 1,0; la banda corresponde a multiplicadores {lam_lo:.2f}-{lam_hi:.2f} (el 12,5 t = {12.5 / tot_c:.2f}).")
A_tot = A_fondo + A_cost + A_cub + A_esp + sum(A_bh.values()) + A_tank
P(f"  SENSIBILIDAD (geometria pura): superficie de chapa {A_tot:.0f} m2 -> +1 mm de espesor uniforme = +{A_tot*RHO*1e-6:.2f} t (+{100*A_tot*RHO*1e-6/12.5:.1f} % de 12,5 t): la banda 10,9-14,3 t equivale a +-{(14.3-10.9)/2/(A_tot*RHO*1e-6):.1f} mm de espesor medio.")
P("  LECTURA: con los refuerzos de este arreglo, el escenario central (fondo/costado/cubierta 8/7/6 mm) cae en la banda de C0 y el 'alto' (10/8/7 mm con perfiles mas pesados) la supera (>14,3 t). NO es un resultado: es el rango de espesores que la regla debera 'entregar' para que C0 siga valido. Rotulo: referencia / orden de magnitud (error esperado >30 %).")
json.dump(dict(A_fondo=A_fondo, A_cost=A_cost, A_cub=A_cub, A_esp=A_esp, A_bh=A_bh, A_tank=A_tank, A_casilla=A_casilla, m_long=mlong, m_fr=m_fr, m_bed=m_bed, escenarios=esc, resultados=res, banda_C0=[10.9, 12.5, 14.3]), open(os.path.join(OUT, "c3_200_peso_placeholder_historico.json"), "w"), indent=1)

# ============================================================== 7. IMPACTOS DEL MOTOR REAL (D16 MH + ZF 2050 A) -- numeros
m_lin = (1.974, 2.100); m_c0 = 1.479; g = 9.81
P("\n== 6. Impactos del motor real (D16 MH rating 2 + ZF 2050 A, i 2,467) sobre la estructura ==")
P(f"Peso por linea (A3-150): {m_lin[0]:.3f}-{m_lin[1]:.3f} t vs C0 {m_c0:.3f} t: +{100*(m_lin[0]/m_c0-1):.0f} a +{100*(m_lin[1]/m_c0-1):.0f} % ; carga estatica por linea {m_lin[0]*g:.1f}-{m_lin[1]*g:.1f} kN (C0 {m_c0*g:.1f} kN); por vagra de bancada (2 por linea) {m_lin[0]*g/2:.1f}-{m_lin[1]*g/2:.1f} kN a 1 g; la regla da el factor de aceleracion (n_CG/a_v) [falta regla].")
P(f"Empuje de la helice: 22-24,3 kN por linea (A3-166), hacia proa, via cojinete de empuje del ZF a las vagras de bancada y de ahi a BH3/cuadernas: carga AXIAL en el apoyo de proa (4 vagras: ~{24.3/4:.1f} kN c/u).")
P(f"Reaccion de par: entrada {2.769:.2f} kN.m / salida 6,83 kN.m; con brazo de patas 0,90 m [PH]: +-{2.769/0.9:.1f} a +-{6.83/0.9:.1f} kN por vagra (orden de magnitud; A4 define el par externo real).")
P(f"Izado: SWL {SWL} t/linea (C0: 2 t, +25 %): {SWL*g:.1f} kN por cancamo; motor solo {1.624:.3f}-{1.750:.3f} t ({1.624*g:.1f}-{1.750*g:.1f} kN); 2 cancamos -> {1.624*g/2:.1f}-{1.750*g/2:.1f} kN estaticos c/u.")
P("Cota del motor: carter min z 0,729 (v14, motor +0,03 m), semiancho de carter 0,535 m -> huelgo vertical al forro ver tabla de alturas de vagra; inclinacion motor -2,67 deg proa abajo con ZF 2050 A 10 gr (v14: eje eps 7,33 gr, calzas segun A3-192) [NV limite D16 MH]; huella 2,90 m (BH2+0,6 ... BH3-0,6).")
P("Calado v14: T 0,974 m, Delta 34,4 t. v14.1: presion de slamming 117,1 kPa (+44 % sobre 81,2) y 35 de 56 perfiles (A4-186).")

# ============================================================== 8. DIBUJOS (primitivas -> PNG + DXF)
class Hoja:
    def __init__(s, nombre): s.nombre = nombre; s.it = []
    def line(s, a, b, cap="CASCO", dash=False): s.it.append(("l", tuple(a), tuple(b), cap, dash))
    def poly(s, pts, cap="CASCO", dash=False, close=False): s.it.append(("p", [tuple(p) for p in pts], cap, dash, close))
    def circ(s, c, r, cap="CASCO"): s.it.append(("c", tuple(c), r, cap))
    def text(s, p, t, h=0.12, cap="TEXTO", ang=0, ha="center"): s.it.append(("t", tuple(p), t, h, cap, ang, ha))
    def dim(s, a, b, off, txt=None, cap="COTAS", h=0.09):
        a = np.array(a, float); b = np.array(b, float); t = b - a; L = np.linalg.norm(t)
        if L < 1e-9: return
        n = np.array([-t[1], t[0]]) / L; a2 = a + n * off; b2 = b + n * off; e = np.sign(off) * 0.04 * n
        s.line(a, a2 + e, cap); s.line(b, b2 + e, cap); s.line(a2, b2, cap)
        for q, sg in ((a2, 1), (b2, -1)): s.line(q, q + sg * t / L * 0.07 + n * 0.025, cap); s.line(q, q + sg * t / L * 0.07 - n * 0.025, cap)
        ang = math.degrees(math.atan2(t[1], t[0])); ang = ang if -90 <= ang <= 90 else ang + 180
        s.text((a2 + b2) / 2 + n * 0.07 * np.sign(off), txt if txt is not None else f"{L * 1000:.0f}", h, cap, ang)
COL = dict(CASCO="k", FONDO_LONG="tab:blue", COSTADO_LONG="tab:cyan", CUBIERTA_LONG="tab:green", CUADERNAS="0.55", BH="tab:red", BU="tab:orange", BANCADAS="tab:purple", EJE="tab:brown", EQUIPOS="0.4", TANQUES="tab:olive", TUNEL="tab:cyan", COTAS="0.3", TEXTO="k", NUMERACION="tab:gray")
def render(h, figsize, tit, xlim=None, ylim=None, dpi=170):
    fig, ax = plt.subplots(figsize=figsize)
    for it in h.it:
        if it[0] == "l": ax.plot([it[1][0], it[2][0]], [it[1][1], it[2][1]], color=COL[it[3]], lw=0.7, ls="--" if it[4] else "-")
        elif it[0] == "p":
            Q = np.array(it[1] + ([it[1][0]] if it[4] else [])); ax.plot(Q[:, 0], Q[:, 1], color=COL[it[2]], lw=1.1 if it[2] in ("CASCO", "BH") else 0.8, ls="--" if it[3] else "-")
        elif it[0] == "c": ax.add_patch(plt.Circle(it[1], it[2], fill=False, color=COL[it[3]], lw=0.9))
        elif it[0] == "t": ax.text(it[1][0], it[1][1], it[2], fontsize=max(4.5, it[3] * 52), color=COL[it[4]], rotation=it[5], ha=it[6], va="center")
    ax.set_aspect("equal"); ax.set_title(tit, fontsize=9); ax.grid(alpha=0.15); ax.set_xlabel("m"); ax.set_ylabel("m")
    if xlim: ax.set_xlim(*xlim)
    if ylim: ax.set_ylim(*ylim)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, h.nombre + ".png"), dpi=dpi); plt.close(fig)
def dxf(h, extra_notes):
    doc = ezdxf.new("R2010", setup=True); doc.units = ezdxf.units.MM; msp = doc.modelspace()
    for cap in COL: doc.layers.add(cap, color={"CASCO": 7, "FONDO_LONG": 5, "COSTADO_LONG": 4, "CUBIERTA_LONG": 3, "CUADERNAS": 8, "BH": 1, "BU": 30, "BANCADAS": 6, "EJE": 32, "EQUIPOS": 9, "TANQUES": 62, "COTAS": 8, "TEXTO": 7, "NUMERACION": 9, "TUNEL": 4}[cap])
    S = 1000.0
    for it in h.it:
        if it[0] == "l": msp.add_line((it[1][0] * S, it[1][1] * S), (it[2][0] * S, it[2][1] * S), dxfattribs=dict(layer=it[3], linetype="DASHED" if it[4] else "Continuous"))
        elif it[0] == "p": msp.add_lwpolyline([(p[0] * S, p[1] * S) for p in it[1]], close=it[4], dxfattribs=dict(layer=it[2], linetype="DASHED" if it[3] else "Continuous"))
        elif it[0] == "c": msp.add_circle((it[1][0] * S, it[1][1] * S), it[2] * S, dxfattribs=dict(layer=it[3]))
        elif it[0] == "t":
            e = msp.add_text(it[2], height=it[3] * S, dxfattribs=dict(layer=it[4], rotation=it[5])); e.set_placement((it[1][0] * S, it[1][1] * S), align=ezdxf.enums.TextEntityAlignment.MIDDLE_CENTER if it[6] == "center" else ezdxf.enums.TextEntityAlignment.MIDDLE_LEFT)
    doc.saveas(os.path.join(OUT, h.nombre + ".dxf"))

def shell_y_to_z(x, y):                                                           # z del forro de fondo a |y| (lineal quilla-pantoque)
    return zk(x) + (zc(x) - zk(x)) * min(abs(y), hc(x)) / hc(x)
XEND = 20.5

def _arrows(h, ytop):
    h.line((-0.5, ytop), (1.5, ytop), "TEXTO"); h.line((-0.5, ytop), (-0.3, ytop + 0.08), "TEXTO"); h.line((-0.5, ytop), (-0.3, ytop - 0.08), "TEXTO"); h.text((0.5, ytop + 0.18), "POPA (espejo x 0)", 0.11, "TEXTO")
    h.line((19.0, ytop), (21.0, ytop), "TEXTO"); h.line((21.0, ytop), (20.8, ytop + 0.08), "TEXTO"); h.line((21.0, ytop), (20.8, ytop - 0.08), "TEXTO"); h.text((20.0, ytop + 0.18), "PROA (roda x 20,5) ->", 0.11, "TEXTO")
def _bhdims(h, yy):
    xb = [0.0, 2.0, 5.5, 10.0, 14.0, 18.0, 20.5]
    for a, b in zip(xb[:-1], xb[1:]): h.dim((a, yy), (b, yy), -0.10, "%.0f" % ((b - a) * 1000))
    h.text((10.25, yy - 0.45), "entre mamparos (BH1 #4 x 2,0 | BH2 #11 x 5,5 | BH3 #20 x 10,0 | BH4 #28 x 14,0 | BH5 #36 x 18,0 | roda x 20,5), mm", 0.09, "COTAS")
# ------------------------------------------------------------- PLAN DE FONDO
H1 = Hoja("C3_200_plan_de_fondo_v141")
xx = np.arange(0.0, 20.4, 0.1)
for sg in (1, -1):
    H1.poly([(x, sg * hc(x)) for x in xx], "CASCO"); H1.poly([(x, sg * hd(x)) for x in np.arange(0, XTOP, 0.1)], "CASCO", dash=True)
H1.line((0, -hd(0)), (0, hd(0)), "CASCO")
H1.line((0, 0), (XTOP, 0), "BANCADAS"); H1.text((16.5, 0.14), "QUILLOTE (vagra central) y=0, continuo #0-#36 (en roda: barra/quilla)", 0.11, "BANCADAS")
for l in LONG:
    if l["grupo"] != "fondo": continue
    for sg in (1, -1):
        H1.line((l["x0"], sg * l["y"]), (l["x1"], sg * l["y"]), "BANCADAS" if l["bed"] else "FONDO_LONG")
    if l["x0"] < 0.4: H1.text((-0.35, l["y"]), f"{l['id']}", 0.09, "FONDO_LONG", ha="center")
for f in FR:
    x = f["x"]
    if x > XTOP: continue
    hh = hc(x) if f["tipo"] != "BH" else hc(x)
    cap = {"BH": "BH", "BU": "BU", "VL": "BU", "C": "CUADERNAS"}[f["tipo"]]
    H1.line((x, -hh), (x, hh), cap)
    if f["n"] == int(f["n"]) and (f["tipo"] in ("BH", "BU") or int(f["n"]) % 2 == 0 or f["n"] < 5):
        H1.text((x, hc(x) + 0.28 + (0.18 if int(f["n"]) % 4 == 2 else 0)), f"#{int(f['n'])}", 0.09, "NUMERACION")
    if f["tipo"] == "BH": H1.text((x, -hc(x) - 0.3), f["mamp"], 0.12, "BH")
H1.text((10.0, 3.6), "PLAN DE FONDO - cuadernas numeradas (C0: #n = x 0,5 n m); vista desde arriba, proa a la derecha", 0.14)
# bancadas, ejes, arbotante, tanques, bocina
for sg in (1, -1):
    H1.poly([(6.5, sg * 0.55), (9.0, sg * 0.55), (9.0, sg * 1.65), (6.5, sg * 1.65)], "EQUIPOS", close=True)
    H1.text((7.75, sg * 1.1), "motor+ZF D16 MH (huella 2,90 m)", 0.09, "EQUIPOS")
    H1.line((1.3, sg * 1.10), (6.5, sg * 1.10), "EJE")
    H1.circ((bocina["x"], sg * bocina["y"]), 0.10, "EJE"); H1.circ((arb["x"], sg * arb["y"]), 0.12, "EJE")
    H1.poly([(2.5, sg * 1.87), (5.15, sg * 1.87), (5.15, sg * 3.0), (2.5, sg * 3.0)], "TANQUES", dash=True, close=True)
    H1.text((3.8, sg * 2.5), "TF tanque integral Al", 0.09, "TANQUES")
H1.text((3.66, 1.55), "bocina/pasacasco (VL #8 x 4,0)", 0.09, "EJE"); H1.text((1.9, 1.95), "arbotante x1,875 s/ techo del tunel + cuaderna local #3.5", 0.09, "EJE")
# cotas de paso: tres posiciones
H1.dim((8.0, -2.9), (9.0, -2.9), -0.0, "1000 (cuaderna c/ 1,0 m)", cap="COTAS") if False else None
for (xa, xb, tx) in ((6.0, 7.0, "1000"), (15.0, 15.5, "500"), (0.0, 0.5, "500")):
    H1.dim((xa, -3.3), (xb, -3.3), -0.10, tx)
H1.dim((10.0, -1.0 * 0), (10.0, 0.30), 0.0, None) if False else None
H1.text((10.0, 3.25), "Fondo: paso de longitudinales 300 mm (proyectado); vagras de bancada y=+-650/+-1550 (BH2->BH3)", 0.11, "FONDO_LONG")
H1.text((10.0, -3.65), "Costado: 3 longitudinales intermedios + barra de pantoque + trancanil (no visibles en planta). Pique de proa x>18: transversal, cuadernas c/0,5 m.", 0.10)
lineas_zonas(H1, 3.55, -3.55)
H1.line((0.9, 1.10 - 0.015), (1.9, 1.10 - 0.015), "EJE", dash=True); H1.line((0.9, -1.10 + 0.015), (1.9, -1.10 + 0.015), "EJE", dash=True); H1.text((1.4, 0.40), "zapata/skeg bajo cada helice [PH, A4-186]", 0.09, "EJE")
H1.text((1.3, 1.10 + 0.62), "helice D 1,00 (hub x 1,30 z 0,230) en tunel", 0.09, "EJE"); H1.text((3.66, 1.10 - 0.30), "pasacasco x 3,66 + doblador 500x500x8; VL #8", 0.09, "EJE"); H1.text((5.5, 1.10 + 0.25), "BH2: prensaestopa y 1,10 z 0,770", 0.09, "EJE")
H1.text((6.5, 0.45), "brida ZF x 6,50 z 0,899", 0.09, "EJE")
for (xa, xb, tx) in ((10.0, 10.5, "500 (cuaderna)"),): H1.dim((xa, -3.3), (xb, -3.3), -0.10, tx)
H1.dim((0.0, 0.0), (0.0, 0.30), 0.0, None) if False else None
tabla_zonas(H1, -0.6, -4.2, 0.22, 0.13, filas_fondo() + ["",
 "LINEA DE EJES v14 (A3-192, A4-174...181): paralela a crujia, y +-1,10; eps 7,33 gr; hub (1,30; 1,10; 0,230) DENTRO del tunel (D_t 1,08, cielo z 0,770 hasta x 1,85, rampa 12 gr hasta x 2,995); arbotante x 1,875 sobre el techo del tunel, pasacasco x 3,66 z 0,534, BH2 z 0,770, brida x 6,50 z 0,899; motor/ZF D16 MH + ZF 2050 A elevado 0,03 m.",
 "VISTA: planta desde arriba (z+), proa a la derecha, estribor (y+) arriba. CUADERNAS: #n en x = 0,5 n m (C0); c/0,5 m en E1 y E5-E6, c/1,0 m en E2-E4 (0,5 m junto a BH2); BH1-BH5 = #4, #11, #20, #28, #36; BU = #2, #12, #14, #16, #18; locales VL: #3,5 (arbotante), #8 (bocina v14; v13: #9 x 4,5).",
 "MIEMBROS QUE FIJAN LA LUZ: chapa de fondo = paso de longitudinales (s 0,30-0,33; 0,36-0,64 en proa) y cuadernas (l); long. de fondo = distancia entre cuadernas (1,0 / 0,5 m); varenga = vagras (tramo mayor 1,17-1,24 m E1-E4); vagras de bancada y 0,65 / 1,55 = BU c/1,0 m (BH2-BH3, 4,5 m). TUNEL: anillos c/0,5 m (luz = arco 0,95 m).",
 "BANCADAS v14.1: vagras y +-0,65 y +-1,55 (BH2-BH3), cara superior z 0,63 (int.) / 0,79 (ext.; motor +0,03 m); alma 8 + ala 100x10 sobre vagra de fondo (A4-186); alturas sobre el forro 0,31-0,36 m (int.) / 0,17-0,20 m (ext.) [A3-200]. Escantillones: A4-186 (ABS HSC 2013 Part 3; v14)."])

# ------------------------------------------------------------- TUNEL v14 (planta): contorno de la boca sobre el forro (cuerda) y anillos c/0,5 m
_xt = np.arange(CT.tun.x0, CT.x_fin() + 1e-9, 0.05); _yl = []; _yh = []
for _x in _xt:
    _Q = CT.vacio_poly(float(_x), +1)
    if len(_Q) < 3: _yl.append(np.nan); _yh.append(np.nan); continue
    _yl.append(float(_Q[:, 0].min())); _yh.append(float(_Q[:, 0].max()))
_yl = np.array(_yl); _yh = np.array(_yh); _ok = np.isfinite(_yl)
for sg in (1, -1):
    H1.poly([(x_, sg * y_) for x_, y_ in zip(_xt[_ok], _yl[_ok])] + [(x_, sg * y_) for x_, y_ in zip(_xt[_ok][::-1], _yh[_ok][::-1])], "TUNEL", close=True)
    for xa in np.arange(0.25, CT.x_fin(), 0.5):
        i_ = int(np.argmin(abs(_xt - xa)))
        if _ok[i_]: H1.line((xa, sg * _yl[i_]), (xa, sg * _yh[i_]), "TUNEL", dash=True)
H1.text((1.5, 2.2), "TUNEL (x 0,02-2,995): techo 10 mm (v14.1; regla 7 mm, 10 por pulsos x1,5 [NV]); anillos T140x6+50x6 c/0,5 m (lineas ---); 2 largueros T100x6+50x8; rails 60x8; doblador 10 mm en la boca [A4-186]", 0.09, "TUNEL", ha="left")
_arrows(H1, 4.0); _bhdims(H1, -2.75)
H1.poly([(6.5, 0.565), (9.0, 0.565), (9.0, 1.635), (6.5, 1.635)], "BU", dash=True, close=True); H1.poly([(6.5, -0.565), (9.0, -0.565), (9.0, -1.635), (6.5, -1.635)], "BU", dash=True, close=True)
H1.text((7.75, 1.9), "[A3-200] varengas E3 T180x8+100x5 DISCONTINUAS entre vagras (y 0,65-1,55) bajo el carter D16 MH (z 0,729): huelgo carter-forro >= 0,081 m", 0.085, "BU")
H1.text((3.66, 0.62), "VL #8 (x 4,0): T200x8+80x10, entalla del eje cerrada con bocina tubular + doblador 500x500x8", 0.085, "EJE")
render(H1, (24, 11.5), "C3 Plan de fondo v14.1 - estructura con escantillones (A4-152/153) y linea de ejes P1b (A3-200)", xlim=(-0.8, 21.2), ylim=(-8.2, 4.3))
dxf(H1, "")
# ------------------------------------------------------------- PLAN DE CUBIERTA
H2 = Hoja("C3_200_plan_de_cubierta_v141")
xd = np.arange(0.0, XTOP, 0.05)
for sg in (1, -1):
    H2.poly([(x, sg * hd(x)) for x in xd], "CASCO"); H2.poly([(x, sg * (hd(x) + 0.275)) for x in xd], "CUADERNAS", dash=True)       # cinton perimetral C0 (defensa D)
H2.line((0, -hd(0)), (0, hd(0)), "CASCO")
for l in LONG:
    if l["grupo"] != "cubierta": continue
    for sg in (1, -1): H2.line((l["x0"], sg * l["y"]), (l["x1"], sg * l["y"]), "CUBIERTA_LONG")
for f in FR:
    x = f["x"]
    if x > XTOP: continue
    cap = {"BH": "BH", "BU": "BU", "VL": "BU", "C": "CUADERNAS"}[f["tipo"]]
    H2.line((x, -hd(x)), (x, hd(x)), cap)
    if f["n"] == int(f["n"]) and (f["tipo"] in ("BH", "BU") or int(f["n"]) % 2 == 0 or f["n"] < 5): H2.text((x, hd(x) + 0.30 + (0.18 if int(f["n"]) % 4 == 2 else 0)), f"#{int(f['n'])}", 0.09, "NUMERACION")
    if f["tipo"] == "BH": H2.text((x, -hd(x) - 0.35), f["mamp"], 0.12, "BH")
H2.poly(cab, "EQUIPOS", close=True); H2.text((10.2, 0.0), "CASILLA x 7,5-13,0 (paredes y=+-1,6: vagras de cubierta de ~2,6 m de alto)", 0.1, "EQUIPOS")
for e_ in A["cubierta"]["escotillas_motores"]:
    H2.poly([(e_["x0"], e_["y0"]), (e_["x1"], e_["y0"]), (e_["x1"], e_["y1"]), (e_["x0"], e_["y1"])], "BANCADAS", close=True)
    sg = 1 if e_["y0"] > 0 else -1
    H2.poly([(5.62, e_["y0"]), (7.5, e_["y0"]), (7.5, e_["y1"]), (5.62, e_["y1"])], "BANCADAS", dash=True, close=True)
    for xc in (6.0, 7.0): H2.circ((xc, 1.1 * sg), 0.07, "BANCADAS")
H2.text((6.5, 2.05), "escotilla motor: C0 5,30-7,50 (llena) / propuesta 5,62-7,50 (trazos); cancamos SWL>=2,5 t en #12 y #14", 0.09, "BANCADAS")
esc_ = A["cubierta"]["escotillas_servicio"][0]; H2.poly([(esc_["x0"], esc_["y0"]), (esc_["x1"], esc_["y0"]), (esc_["x1"], esc_["y1"]), (esc_["x0"], esc_["y1"])], "EQUIPOS", close=True)
bal = A["cubierta"]["balsa"]; H2.poly([(bal["x0"], bal["y0"]), (bal["x1"], bal["y0"]), (bal["x1"], bal["y1"]), (bal["x0"], bal["y1"])], "EQUIPOS", close=True); H2.text((15.3, -0.7), "balsa", 0.09, "EQUIPOS")
H2.text((9.0, 3.9), "PLAN DE CUBIERTA - cuadernas numeradas; vista desde arriba, proa a la derecha", 0.14)
H2.text((10.0, -3.9), "Cubierta: longitudinales de cubierta cada 400 mm; trancanil engrosado (>= +50 % del forro, F60-LR/AMSA); cinton C0 (trazos, 275 mm); E4 (x10-14): altura de vigas <= 90 mm.", 0.10)
for (xa, xb, tx) in ((6.0, 7.0, "1000"), (15.0, 15.5, "500")): H2.dim((xa, -3.5), (xb, -3.5), -0.10, tx)
lineas_zonas(H2, 3.55, -3.55)
for sg in (1, -1):
    for xc in (6.0, 7.0): H2.line((xc, sg * 0.45), (xc, sg * 1.75), "BANCADAS")
    H2.line((7.5, sg * 1.6), (13.0, sg * 1.6), "CUBIERTA_LONG"); H2.text((11.0, sg * 1.75), "vagra de cubierta y +-1,6 (pared de casilla)", 0.09, "CUBIERTA_LONG")
H2.text((6.5, 0.0), "viga de izado desmontable I224 (alma 200x6 + 2 alas 80x12; SM 229 cm3, 8,4 kg/m; 55,1 kN) [A4-186]", 0.09, "BANCADAS")
H2.text((9.0, -0.55), "baos centrales BU c/1,0 m (E3-E4): T200x6+70x8 SOBRE cubierta, luz 3,2 m (y +-1,6) sin puntales [A3-184; A4-186 ratifica]", 0.09, "BU")
F2 = ["zona  | x [m]      | chapa cubierta | long. cubierta (c/400) | bao lateral | bao central (3,2 m sin puntales) | escotilla"]
for z, (a, b) in ZONAS_A4.items(): F2.append("%-5s | %4.1f-%-5.1f | %s | %s | %s | %s |" % (z, a, b, A4v("chapa cubierta", z), A4v("long. cubierta", z), A4v("bao lateral", z), A4v("bao central (3,2 m sin puntales)", z)))
tabla_zonas(H2, -0.6, -4.3, 0.22, 0.13, F2 + ["",
 "VISTA: planta desde arriba, proa a la derecha. Numeracion de cuadernas/baos: #n en x = 0,5 n m. Cubierta 6 mm en E2-E5 FIJADA POR PANDEO de la viga casco (3-2-3/1.5.1: 5 mm da 38,8 < 40,3 N/mm2) - A3-184 ratifica; E1 y E6 5 mm (rigidez 0,012 s).",
 "ESCOTILLA DE MOTOR opcion B x 5,62-7,50 (1,88 x 1,30 m) - evita cortar BH2 (x 5,5); vagras de escotilla y 0,45 y 1,75 (coaming/tapa 3-2-9: pendiente A4, carga 11,4 kPa); cancamos SWL >= 2,5 t en #12 (x 6,0) y #14 (x 7,0), y +-1,10: 42 kN c/u con (1+0,5 n_cg) [A4-156].",
 "MIEMBROS QUE FIJAN LA LUZ: chapa = long. de cubierta (s 0,40) y baos (l 1,0 / 0,5 m); long. de cubierta = baos/cuadernas; bao lateral = trancanil-vagra y +-1,6 (1,5 m); bao central = vagras y +-1,6 (3,2 m, A3-184) ; E4: altura <= 90 mm bajo cubierta (A3-51)."])
_arrows(H2, 4.1); _bhdims(H2, -3.1)
render(H2, (24, 11.5), "C3 Plan de cubierta v14.1 - estructura con escantillones (A4-185/186) (A3-200, v14.1)", xlim=(-0.8, 21.5), ylim=(-8.3, 4.5)); dxf(H2, "")

# ------------------------------------------------------------- SECCIONES
def seccion(nombre, x, tit, kind):
    h = Hoja(nombre); s = cs.seccion(x); hcx, zcx, hdx, zdx, zkx, cbx = hc(x), zc(x), hd(x), zd(x), zk(x), cb(x)
    ring = [(0, zkx), (hcx, zcx), (hdx, zdx), (0, zdx + cbx)]
    h.poly([(-p[0], p[1]) for p in ring[::-1]] + ring[1:], "CASCO")             # contorno completo
    h.line((-hcx, zcx), (hcx, zcx), "CUADERNAS", dash=True)
    # longitudinales de fondo
    for l in LONG:
        if l["grupo"] == "fondo" and l["x0"] - 1e-9 <= x <= l["x1"] + 1e-9:
            for sg in (1, -1):
                y = sg * l["y"]; z = shell_y_to_z(x, y); nrm = np.array([-(zcx - zkx), hcx]) / math.hypot(hcx, zcx - zkx) * (1 if sg > 0 else 1)
                h.circ((y, z + 0.035), 0.03, "BANCADAS" if l["bed"] else "FONDO_LONG")
    for j in range(1, N_SIDE):
        for sg in (1, -1):
            y = sg * (hcx + j / N_SIDE * (hdx - hcx)); z = zcx + j / N_SIDE * (zdx - zcx); h.circ((y - sg * 0.04, z), 0.03, "COSTADO_LONG")
    for l in LONG:
        if l["grupo"] == "cubierta" and l["x0"] - 1e-9 <= x <= l["x1"] + 1e-9:
            for sg in (1, -1):
                y = sg * l["y"]; z = zdx + cbx * (1 - abs(y) / hdx) - 0.04; h.circ((y, z), 0.03, "CUBIERTA_LONG")
    h.circ((0, zkx + 0.06), 0.035, "BANCADAS"); h.text((0.25, zkx + 0.25), "quillote y=0", 0.08, "BANCADAS")
    h.text((0, zdx + cbx + 0.25), tit, 0.13)
    h.text((0, zkx - 0.35), "VISTA HACIA PROA (estribor a la derecha)", 0.09)
    # cotas: paso del fondo
    ys = sorted(set([0.0] + [l["y"] for l in LONG if l["grupo"] == "fondo" and l["x0"] - 1e-9 <= x <= l["x1"] + 1e-9]))
    for a, b in zip(ys[:-1], ys[1:]):
        za, zb = shell_y_to_z(x, a) + 0.0, shell_y_to_z(x, b)
        h.dim((a, za - 0.0), (b, zb - 0.0), -0.12 if False else 0.0, None) if False else None
    h.dim((0, zkx - 0.5), (hcx, zkx - 0.5), 0.0, f"{hcx*1000:.0f} (semi-manga pantoque)")
    h.dim((hcx + 0.0, zcx), (hdx, zdx), 0.15, f"costado {math.hypot(hdx-hcx, zdx-zcx)*1000:.0f}")
    h.dim((hdx + 0.35, zkx), (hdx + 0.35, zdx), 0.0, f"{(zdx - zkx)*1000:.0f}")
    h.dim((-hdx, zdx - 0.0), (hdx, zdx - 0.0), 0.0, f"B cubierta {2*hdx*1000:.0f}") if False else None
    h.text((hcx + 0.2, zcx - 0.3), f"beta {beta(x):.1f} deg; pantoque z {zcx*1000:.0f}", 0.08)
    return h, (zkx, zdx, hcx, hdx, zcx, cbx)
# S1: sala de maquinas #14
S1, g1 = seccion("C3_200_seccion_S1_sala_de_maquinas_v141", 7.0, "S1 - SALA DE MAQUINAS, cuaderna #14 (x 7,00) BU reforzada", "S1")
zkx, zdx, hcx, hdx, zcx, cbx = g1
for sg in (1, -1):
    S1.poly([(sg * 0.55, mot["z0"]), (sg * 1.65, mot["z0"]), (sg * 1.65, mot["z1"]), (sg * 0.55, mot["z1"])], "EQUIPOS", close=True); S1.text((sg * 1.1, 1.5), "motor D16 MH + ZF 2050 A (v14, +0,03 m)", 0.08, "EQUIPOS")
    for yy in Y_BED:
        zb = shell_y_to_z(7.0, yy); S1.line((sg * yy, zb), (sg * yy, Z_TOP[yy]), "BANCADAS"); S1.line((sg * (yy - 0.08), Z_TOP[yy]), (sg * (yy + 0.08), Z_TOP[yy]), "BANCADAS")
        S1.dim((sg * yy, zb), (sg * yy, Z_TOP[yy]), 0.12 * sg, f"{(Z_TOP[yy] - zb)*1000:.0f}")
    S1.poly([(sg * 0.45, zdx + cbx), (sg * 1.75, zdx + cbx)], "BANCADAS")                      # vano de escotilla
S1.line((-hcx * 0.9, 0.70), (hcx * 0.9, 0.70), "EQUIPOS", dash=True); S1.text((0, 0.62), "piso E3 z 700", 0.08, "EQUIPOS")
S1.text((0, 3.15), "escotilla de motor (y 450-1750) y cancamos SWL >=2,5 t (#12, #14)", 0.08, "BANCADAS")
S1.dim((0.65, 0.20), (1.55, 0.20), 0.0, "900 entre vagras") if False else None
S1.dim((-0.65, 0.10), (0.65, 0.10), 0.0, "1300 (entre vagras de bancada)")
S1.dim((0.0, 3.5), (0.65, 3.5), 0.0, "650"); S1.dim((0.65, 3.5), (1.55, 3.5), 0.0, "900"); S1.dim((1.55, 3.5), (hdx, 3.5), 0.0, f"{(hdx-1.55)*1000:.0f}")
S1.text((0, -0.05), "luz de varenga: 650 / 900 / (hasta pantoque) = entre vagras (quillote - bancadas - pantoque)", 0.08)
for sg in (1, -1):
    S1.poly([(sg * 0.45, zdx + cbx + 0.06), (sg * 1.75, zdx + cbx + 0.06), (sg * 1.75, zdx + cbx + 0.28), (sg * 0.45, zdx + cbx + 0.28)], "BANCADAS", close=True); S1.circ((sg * 1.10, zdx + cbx + 0.36), 0.07, "BANCADAS")
S1.poly([(-1.6, zdx + cbx + 0.02), (1.6, zdx + cbx + 0.02), (1.6, zdx + cbx + 0.20), (-1.6, zdx + cbx + 0.20)], "BU", close=True)
S1.text((0, zdx + cbx + 0.35), "bao central BU T200x6+70x8 (luz 3,2 m, sin puntales; A3-184/A4-186)", 0.11, "BU")
S1.text((3.9, 3.7), "CUADERNA #14 (x 7,00) BU; vecinas #12 (x 6,0) y #16 (x 8,0). VISTA HACIA PROA (estribor a la derecha)", 0.13, "TEXTO", ha="left")
_E = lambda c, z="E3": A4v(c, z)
for i, t_ in enumerate(["S1 E3 - ESCANTILLONES v14.1 (A4-186; ABS HSC 2013 Part 3):", "chapa fondo %s / costado %s / cubierta %s mm" % (_E("chapa fondo"), _E("chapa costado"), _E("chapa cubierta")), "long. fondo %s (paso 300; luz 1,0 m = cuadernas)" % _E("long. fondo"), "long. costado %s (3 por banda; luz 1,0 m)" % _E("long. costado"), "long. cubierta %s (c/400)" % _E("long. cubierta"), "varenga #14 %s (v14 T160x6+100x5; luz 1,24 m: entre vagras)" % _E("varenga (piso)"), "vagras de bancada y +-0,65/1,55: vagra de fondo %s + alma 8 / ala 100x10 (cara sup. z 0,63/0,79)" % _E("vagra de fondo"), "vagra de fondo/quillote %s (v14 T120x6+60x6)" % _E("vagra de fondo"), "cuaderna de costado BU %s (v14 T140x4+80x5; luz 1,81 m pantoque-trancanil)" % _E("cuaderna de costado"), "bao lateral %s (v14 igual; luz 1,5 m: trancanil-pared y 1,6)" % _E("bao lateral"), "bao central %s sobre cubierta (3,2 m sin puntales; A3-184/A4-186)" % _E("bao central (3,2 m sin puntales)"), "viga de izado desmontable I224 (alma 200x6 + 2 alas 80x12, SM 229 cm3), cancamo 55,1 kN; orejeta base 150 mm [A4-186]", "LINEA DE EJES v14: y +-1,10, brida ZF x 6,50 z 0,899 (a popa de #14), eps 7,33 gr;", "motor/ZF y 0,55-1,65 (carter 0,535), z 0,729-2,179 (+0,03 m); libre bajo cubierta %.2f m" % (zdx - 0.066 - mot["z1"]), "prensaestopa BH2 y 1,10 z 0,770 (a popa)", "MIEMBROS QUE FIJAN LA LUZ: varenga=vagras; cuad. costado=pantoque-trancanil;", "baos=vagras de cubierta/escotilla; vagra de bancada=BU #12/#14/#16"]):
    S1.text((3.9, 3.45 - 0.2 * i), t_, 0.115, "TEXTO", ha="left")
for sg in (1, -1):
    _yy = np.linspace(0.0, 1.9, 120); S1.poly([(sg * y, V14.zfondo(7.0, y) + 0.001 + 0.18) for y in _yy], "CUADERNAS", dash=True)
    S1.line((sg * 0.565, 0.7288), (sg * 1.635, 0.7288), "EQUIPOS"); S1.text((sg * 1.1, 0.80), "fondo del carter z 729", 0.07, "EQUIPOS")
    S1.line((sg * 1.21, 0.679), (sg * 1.55, 0.679), "BU"); S1.text((sg * 1.40, 0.62), "recorte varenga (huelgo 50 mm)", 0.07, "BU")
S1.text((0, 3.45), "[A3-200] varenga E3 T180x8+100x5 (tope = trazos): se recorta bajo el carter para y > 1,21 (huelgo >= 50 mm)", 0.085, "BU")
render(S1, (17, 8.2), "C3 Seccion S1 v14.1 - sala de maquinas, cuaderna #14, con escantillones y cotas", xlim=(-3.4, 9.5), ylim=(-0.3, 4.0)); dxf(S1, "")
# S2: proa/fondo con impacto #30 (x 15)
S2, g2 = seccion("C3_200_seccion_S2_proa_slamming_v141", 15.0, "S2 - PROA / FONDO CON IMPACTO, cuaderna #30 (x 15,00)", "S2")
zkx, zdx, hcx, hdx, zcx, cbx = g2
S2.poly([(bal["y0"], bal["z0"]), (bal["y1"], bal["z0"]), (bal["y1"], bal["z1"]), (bal["y0"], bal["z1"])], "EQUIPOS", close=True); S2.text((0, bal["z1"] + 0.1), "balsa (y +-0,35)", 0.08, "EQUIPOS")
S2.line((-0.3, 1.0), (0.3, 1.0), "EQUIPOS", dash=True); S2.text((0, 0.9), "piso panol E5 z 1000", 0.08, "EQUIPOS")
S2.text((0, 0.3), f"zona de slamming: x >= {X_LONG1-4:.0f} m (0,5 m de cuadernas), pantoque y {hcx*1000:.0f} (< fondo ancho)", 0.08)
S2.text((3.0, 3.6), "CUADERNA #30 (x 15,00), cuadernas c/0,5 m (vecinas #29 x 14,5 y #31 x 15,5); entre BH4 (#28, x 14,0) y BH5 (#36, x 18,0). VISTA HACIA PROA (estribor a la derecha)", 0.13, "TEXTO", ha="left")
_E = lambda c, z="E5a": A4v(c, z)
for i, t_ in enumerate(["S2 E5a (ZONA DE SLAMMING) - ESCANTILLONES v14.1 (A4-186):", "chapa fondo %s / costado %s / cubierta %s mm (E5b fondo %s, E6 pique %s)" % (_E("chapa fondo"), _E("chapa costado"), _E("chapa cubierta"), A4v("chapa fondo", "E5b"), A4v("chapa fondo", "E6")), "long. fondo %s (paso 0,36 m; luz 0,5 m = cuadernas)" % _E("long. fondo"), "long. costado %s (3 por banda, paso 0,61 m)" % _E("long. costado"), "long. cubierta %s (c/400)" % _E("long. cubierta"), "varenga %s (luz 0,86 m)  [E5b: %s (v14 T110x4+40x5)]" % (_E("varenga (piso)"), A4v("varenga (piso)", "E5b")), "cuaderna de costado %s (v14 T180x5+50x6; luz 2,42 m)" % _E("cuaderna de costado"), "bao lateral %s / bao central %s (3,2 m sin puntales)" % (_E("bao lateral"), _E("bao central (3,2 m sin puntales)")), "p fondo 117,1 kPa (v14 81,2; n_cg 2,496 g Coastal, Delta 34,4 t; tope regla 2,68 g: 123,2)", "MIEMBROS QUE FIJAN LA LUZ: cuaderna de costado = pantoque-trancanil", "(sin apoyo intermedio); long. = cuadernas c/0,5 m;", "paso verdadero mayor en slamming (0,36-0,45 m)"]):
    S2.text((3.0, 3.3 - 0.2 * i), t_, 0.115, "TEXTO", ha="left")
render(S2, (15, 7), "C3 Seccion S2 v14.1 - proa / slamming, cuaderna #30, con escantillones y cotas", xlim=(-2.2, 9.0), ylim=(0.0, 3.9)); dxf(S2, "")
# BH3 (x 10)
BHs = Hoja("C3_200_mamparo_estanco_BH3_v141"); x = 10.0; zkx, zcx_, hcx_, hdx_, zdx_, cbx_ = zk(x), zc(x), hc(x), hd(x), zd(x), cb(x)
cont = [(0, zkx), (hcx_, zcx_), (hdx_, zdx_), (0, zdx_ + cbx_), (-hdx_, zdx_), (-hcx_, zcx_)]
BHs.poly(cont, "BH", close=True)
yv = np.arange(-hdx_ + 0.2, hdx_, 0.40)
for y in yv:
    zb = zk(x) + (zc(x) - zk(x)) * min(abs(y), hcx_) / hcx_ if abs(y) <= hcx_ else zcx_ + (zdx_ - zcx_) * (abs(y) - hcx_) / (hdx_ - hcx_)
    BHs.line((y, zb), (y, zdx_ + cbx_ * (1 - abs(y) / hdx_)), "BANCADAS")
BHs.line((-hcx_ - 0.2, 1.45), (hcx_ + 0.2, 1.45), "BH"); BHs.text((0, 1.52), "trabe horizontal z~1450 [PH]", 0.09, "BH")
BHs.text((0, 3.0), "BH3 (#20, x 10,00): mamparo estanco hasta cubierta; rigidizadores verticales c/ 400 mm [PH]; vista hacia popa/proa: lado sala de maquinas (E3)", 0.1)
for yy in (0.65, -0.65, 1.55, -1.55): BHs.circ((yy, Z_TOP[abs(yy)]), 0.04, "BANCADAS")
BHs.text((0, 0.4), "apoyo de vagras de bancada (4) + empuje: reforzar localmente", 0.08, "BANCADAS")
BHs.dim((-hdx_, 0.0), (hdx_, 0.0), 0.0, f"{2*hdx_*1000:.0f} ancho en cubierta")
BHs.dim((hdx_ + 0.3, zkx), (hdx_ + 0.3, zdx_), 0.0, f"{(zdx_-zkx)*1000:.0f}")
for yy in (0.65, -0.65, 1.55, -1.55):
    zb = zk(10.0) + (zc(10.0) - zk(10.0)) * min(abs(yy), hcx_) / hcx_; BHs.line((yy, zb), (yy, zdx_ + cbx_ * (1 - abs(yy) / hdx_)), "BU")
BHs.text((4.2, 3.2), "BH3 (#20, x 10,00) - VISTA HACIA PROA: se ve la cara de POPA (sala de maquinas E3); entre #19 (x 9,5) y #21 (x 10,5)", 0.13, "TEXTO", ha="left")
_B = {r["miembro"]: r for r in csv.DictReader(open(os.path.join(HERE, "..", "agente4", "c3_salida", "c3_abs_BH3.csv"), encoding="utf-8"))}
for i, t_ in enumerate(["BH3 - ESCANTILLONES v14.1 (A4-154/183, ABS 3-2-2/9.3, 3-2-4; sin cambio respecto de v14: carga hidrostatica):", "p = %s kPa al pie; chapa %s mm (0,012 s rige)" % (_B["mamparo estanco chapa"]["p_kPa"], _B["mamparo estanco chapa"]["adoptado"]), "refuerzos verticales c/400: inferior %s (luz 1,43 m, trabe-fondo)," % _B["mamparo estanco refuerzo inferior"]["adoptado"], "superior %s (luz 0,99 m, trabe-cubierta de mamparos)" % _B["mamparo estanco refuerzo superior"]["adoptado"], "trabe horizontal z 1,46: %s (luz 1,30 m entre rigidizadores primarios" % _B["mamparo estanco trabe"]["adoptado"], "alineados con las vagras y +-0,65/+-1,55; A4 uso 1,5 m)", "PRIMARIOS VERTICALES (A4-186): y +-1,55 T180x6+70x8 (reciben vagra de cubierta y +-1,6 y bancada exterior),", "y +-0,65 T160x6+60x6 (bancada interior); 2,42 m c/u; 38 kg por mamparo (BH2 igual)", "soldadura perimetral w 3,5 mm (3-2-13 Tabla 1); prueba de estanqueidad 3-7-1", "apoyo de 4 vagras de bancada (y +-0,65/+-1,55) y empuje 24,3 kN/linea", "MIEMBRO QUE FIJA LA LUZ: trabe horizontal (rigidizador) y fondo/cubierta", "pie del mamparo z 0,05 (crujia): cuadernas vecinas c/1,0 m"]):
    BHs.text((4.2, 2.9 - 0.2 * i), t_, 0.115, "TEXTO", ha="left")
render(BHs, (16, 6.6), "C3 Mamparo estanco BH3 v14.1 - con escantillones y cotas", xlim=(-3.6, 11.5), ylim=(-0.4, 3.5)); dxf(BHs, "")


# ============================================================== 8b. TUNEL COMO ESTRUCTURA (v14): planta, perfil longitudinal y 3 secciones
HT = Hoja("C3_200_tunel_estructura_v141")
XF = CT.x_fin(); t_ = CT.tun
# (a) perfil longitudinal en y 1,10 (arriba): techo del tunel, fondo, eje, hub, helice, BH1, arbotante, anillos
xx_ = np.arange(0.0, 4.2, 0.02); y0p = 0.0
zf_ = [V14.zfondo(float(x), 1.10) for x in xx_]
HT.text((2.0, 2.2), "PERFIL LONGITUDINAL en y 1,10 (vista desde estribor-crujia; proa a la derecha)", 0.12, "TEXTO")
HT.poly([(x, z) for x, z in zip(xx_, zf_)], "CASCO")
zr = [float(t_.crown_z(float(x))) for x in np.arange(t_.x0, XF + 1e-9, 0.02)]; xr = list(np.arange(t_.x0, XF + 1e-9, 0.02))
HT.poly(list(zip(xr, zr)), "TUNEL")
for xa in np.arange(0.25, XF, 0.5): HT.line((xa, float(t_.crown_z(xa)) - 0.07), (xa, float(t_.crown_z(xa)) + 0.0), "TUNEL")
HT.poly([(x, V14.HUB + (x - 1.3) * math.tan(math.radians(V14.EPS))) for x in (1.0, 4.2)], "EJE")
HT.circ((1.30, V14.HUB), 0.50, "EJE"); HT.text((1.30, V14.HUB - 0.62), "helice D 1,00", 0.08, "EJE")
for xb, nb in ((2.0, "BH1 x 2,0 (recortado: pasaje del tunel)"), (5.5, "")): HT.line((xb, -0.1), (xb, 0.95), "BH")
HT.text((2.0, 1.02), "BH1 (#4) recortado por los 2 tuneles; doble anillo", 0.08, "BH")
HT.line((1.875, P1B["arb"][2]), (1.875, float(t_.crown_z(1.875))), "EJE"); HT.circ((1.875, P1B["arb"][2]), 0.04, "EJE")
HT.text((1.875, float(t_.crown_z(1.875)) + 0.12), "arbotante x 1,875: pata 0,47 m al techo; cartela 400x400x12", 0.08, "EJE")
HT.dim((0.02, 0.0), (XF, 0.0), -0.15, "tunel %.0f (pleno hasta 1850 + rampa 12 gr)" % (1000 * (XF - 0.02)))
HT.text((3.66, 0.80), "pasacasco x 3,66 (fuera del tunel)", 0.08, "EJE"); HT.circ((3.66, P1B["pas"][2]), 0.05, "EJE")
HT.text((2.0, -0.45), "techo 10 mm 5083-H116 (regla 7 mm con p 117,1 kPa; 10 mm por pulsos x1,5 [NV]); anillos c/0,5 m T140x6+50x6 (luz = arco 0,95 m)", 0.08, "TUNEL")
HT.text((2.0, -0.60), "masa neta 2 tuneles 221 kg [A4-186] (A3-200: 237 kg) + arbotante 16 kg = 237-253 kg vs 161 kg de C0 [EST +-30 %: 113-209; fuera de banda]", 0.08, "TEXTO")
# (b) secciones transversales en x 0,5 / 1,5 / 2,5 (desplazadas en x)
for k, (xs_, dxo) in enumerate(((0.5, 5.2), (1.5, 8.6), (2.5, 12.0))):
    Qs = CT.vacio_poly(xs_, +1); zk_, m_ = CT.fondo_linea(xs_); hc_ = float(hc(xs_))
    HT.text((dxo, 1.20), f"SECCION x {xs_}", 0.09, "TEXTO")
    yy_ = np.linspace(0, 1.9, 40); HT.poly([(dxo + y, zk_ + m_ * y) for y in yy_] , "CASCO"); HT.poly([(dxo - y, zk_ + m_ * y) for y in yy_], "CASCO")
    for sg in (1, -1): HT.poly([(dxo + sg * float(q[0]), float(q[1])) for q in Qs] , "TUNEL", close=True)
    HT.dim((dxo + 1.10 - 0.54, 0.05), (dxo + 1.10 + 0.54, 0.05), 0.0, "D_t 1080")
    HT.circ((dxo + 1.10, V14.HUB), 0.5, "EJE")
HT.text((9.0, 1.6), "SECCIONES (hacia proa): arco del techo R 0,54 m; anillos T140x6+50x6; largueros de borde T100x6+50x8 y rails 60x8 en las aristas techo-fondo", 0.09, "TUNEL")
render(HT, (24, 7.5), "C3 Tunel de helice como estructura v14.1 (A4-186 / A3-200): perfil longitudinal y secciones", xlim=(-0.3, 15.0), ylim=(-0.8, 2.5)); dxf(HT, "")
# ============================================================== 9. SALIDA
open(os.path.join(OUT, "c3_200_arreglo_estructural.txt"), "w", encoding="utf-8").write(log.getvalue())
json.dump(dict(frames=FR, longitudinales=LONG, y_bed=Y_BED, bocina=bocina, arbotante=arb), open(os.path.join(OUT, "c3_200_arreglo.json"), "w"), indent=1, default=float)
print("OK ->", OUT)
