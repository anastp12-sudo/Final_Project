"""A3-171..178 (C3.6.1 / C3.7.1 / C3.12.1 / C3.9.4 parcial): disposicion estructural del casco de aluminio (21 m, Lw 19,5 m), INDEPENDIENTE DE LA FORMULA DE LA REGLA.
Reproducir: python3 -I c3_171_arreglo_estructural.py  ->  salida_c3/ (CSV, JSON, TXT, DXF en mm, PNG)
Entradas (solo lectura): casco.py + casco_params.json (formas C0 v13), salida_c04/arreglo_general.json (arreglo C0 v13), A3-150/151/166 (motor/eje/arbotante C2).
Convenciones: x desde el espejo (+proa), y + estribor, z desde linea base. Cuaderna #n en x = 0,5 n (C0). Vistas de seccion: HACIA PROA (estribor a la derecha).
LO QUE ESTE SCRIPT NO HACE: no usa ninguna formula de regla (ABS/ISO/DNV no legibles, F55); no hay espesores ni modulos resistentes. Todo valor con [PH] es PLACEHOLDER
(rotulado, para ordenar el trabajo; se reemplaza por el escantillon de la regla). Ninguna regresion (regla R2 >= 0,8: no se usa ninguna)."""
import os, sys, json, math, csv, io
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import ezdxf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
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
st_loc = {9}                                                                     # varenga local de bocina/pasacasco (x 4,50)
stations = sorted(set([0, 1, 2, 3, 4, 6, 8, 10, 9, 11, 12, 14, 16, 18, 20, 22, 24, 26, 28] + list(range(29, 42))))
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
Z_PIE = 0.60                                                                    # [PH] cara superior de la vagra INTERIOR (y 0,65): carter minimo 0,699 (A3-150) - 0,10 m de apoyo [EST]; NV plano D16 MH
Z_PIE_EXT = 0.76                                                                # [PH] vagra EXTERIOR (y 1,55): el forro llega a z ~0,61 -> con 0,60 no habria vagra; patas altas = forro + 0,15 m minimo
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
bocina = dict(x=4.5, y=1.35, z=0.593)                                           # A3-151: salida del eje por el fondo
P(f"Pasacasco/bocina: x {bocina['x']}, y {bocina['y']}, z {bocina['z']} (#9, varenga local VL, plancha de refuerzo en el fondo); eje 105 mm [NV clase]; BH2: eje cruza a y 1,225, z 0,731 (prensaestopa en BH2: refuerzo local del mamparo).")
arb = dict(x=1.87, y=1.68, z=0.224)                                              # A3-168: arbotante x 1,87; cojinete y 1,68 (A3-151 S1)
P(f"Arbotante: cojinete x {arb['x']}, y {arb['y']}, z {arb['z']}: pie sobre el fondo entre #3 (x 1,5) y BH1 (#4, x 2,0): ancla en la varenga reforzada de #3.5? NO: se adopta apoyar el pie entre #3 y BH1 con una cuaderna LOCAL en x 1,75 (#3.5) -> cuaderna extra VL#3.5 [propuesta].")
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
add("Plancha de fondo", f"s = {PITCH_B:.2f} m (lado menor: separacion de longitudinales) x l = 1,0 m (E2-E4; 0,5 m junto a BH2 y #9) / 0,5 m (E1, E5, E6)", "s: longitudinales; l: cuadernas", "panel largo (l/s >= 3,3): flexion en una direccion (secundario fija s)", "ISO/ABS usan s y l (regla pendiente)")
add("Plancha de costado", f"s = 0,29-0,37 m x l = 1,0 m (0,5 m en E1, E5, E6)", "longitudinales de costado / cuadernas", "idem", "paso verdadero: ver seccion 2")
add("Plancha de cubierta", f"s = {PITCH_C:.2f} m x l = 1,0 m (0,5 m en E1, E5, E6)", "longitudinales de cubierta / cuadernas (baos)", "idem", "")
add("Longitudinal de fondo (secundario)", "l = distancia entre cuadernas = 0,5 m (E1, E5-E6, slamming) / 1,0 m (E2-E4) / 0,5 m a cada lado de BH2 y en #9", "CUADERNA (bularcama) o MAMPARO, el que este mas cerca", "apoyos = cuadernas; los longitudinales pasan por las cuadernas con collar; terminan en BH5", "la luz NO es la distancia entre mamparos")
add("Longitudinal de costado (secundario)", "igual al de fondo", "cuadernas", "", "")
add("Longitudinal de cubierta (secundario)", "igual; interrumpido por escotillas (marco de escotilla)", "cuadernas / baos reforzados", "", "")
add("Cuaderna de fondo (varenga) y costado", "varenga: de quillote (y 0) a vagra de bancada (0,65), a la 2.a (1,55) y al pantoque: tramos 0,65 / 0,90 / ~hc-1,55 (E3); sin vagras: quillote->pantoque (hasta 2,7 m) a 2,4 m", "VAGRAS (quillote, bancadas, pantoque) y costado", "luz de la varenga = entre vagras de apoyo; costado: pantoque -> trancanil (~1,4-2,0 m)", "miembro principal (A4 verifica)")
add("Bao de cubierta / cuaderna de cubierta", "de trancanil a vagra de escotilla/cabina (y 1,6 en cabina x 7,5-13) o a crujia con puntal/vagra central", "paredes de cabina (y +-1,6) y vagra central; marco de escotilla", "6,0 m manga sin apoyos intermedios NO es razonable: puntales o vagra central [A4]", "E4: altura de bao <= 0,09 m bajo cubierta (C0 A3-51, margen 21 mm): bao fuerte sobre cubierta dentro de la huella de cabina (escalon 0,494 m) o puntales")
add("Vagra de bancada", "BH2 -> BH3 (4,5 m) apoyada en las cuadernas BU a 1,0 m", "CUADERNAS BU (#12,#14,#16,#18) y BH2/BH3", "luz de flexion 1,0 m; el empuje (22-24 kN) y la reaccion de par recorren los 4,5 m (axial)", "A4 (C3.8.1)")
add("Mamparo estanco (rigidizador vertical)", "altura del mamparo ~2,45 m, con 1 trabe horizontal ~z 1,45 [PH] -> luz 1,0-1,4 m", "TRABE HORIZONTAL y fondo/cubierta", "BH3: separacion de rigidizadores 0,40 m [PH]", "A4 (C3.9.2)")
add("Cartela de arbotante", "pie de 0,28-0,40 m entre #3.5 y BH1", "BH1 y cuaderna local #3.5", "", "A4 (C3.8.2)")
with open(os.path.join(OUT, "c3_171_luces_de_carga.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(luces[0].keys())); w.writeheader(); w.writerows(luces)
P("\n== 4. Luces de carga y miembro que las fija (geometria; el valor lo da la regla) ==")
for l_ in luces: P(f"  - {l_['miembro']}: {l_['luz_o_panel']} | fija: {l_['miembro_que_fija_la_luz']} | {l_['comentario']}")

# ============================================================== 5. CSV de miembros
rows = []
for f in sorted(FR, key=lambda f: f["x"]):
    rows.append(dict(id=f"#{f['n']:g}", tipo={"BH": "mamparo estanco " + f["mamp"], "BU": "cuaderna reforzada (bularcama)", "VL": "varenga/cuaderna local", "C": "cuaderna"}[f["tipo"]], x_m=f["x"], y_m="", zona=zona(f["x"]), escantillon="[falta regla]"))
for l in LONG: rows.append(dict(id=l["id"], tipo=l["grupo"] + (" - vagra de bancada" if l["bed"] else ""), x_m=f"{l['x0']:.2f}-{l['x1']:.2f}", y_m=(f"{l['y']:.2f}" if l["grupo"] != "costado" else f"fraccion {l['y']:.2f} pantoque->trancanil"), zona="", escantillon="[falta regla]"))
with open(os.path.join(OUT, "c3_171_miembros.csv"), "w", newline="", encoding="utf-8") as fh:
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
json.dump(dict(A_fondo=A_fondo, A_cost=A_cost, A_cub=A_cub, A_esp=A_esp, A_bh=A_bh, A_tank=A_tank, A_casilla=A_casilla, m_long=mlong, m_fr=m_fr, m_bed=m_bed, escenarios=esc, resultados=res, banda_C0=[10.9, 12.5, 14.3]), open(os.path.join(OUT, "c3_176_peso_placeholder.json"), "w"), indent=1)

# ============================================================== 7. IMPACTOS DEL MOTOR REAL (D16 MH + ZF 2050 A) -- numeros
m_lin = (1.974, 2.100); m_c0 = 1.479; g = 9.81
P("\n== 6. Impactos del motor real (D16 MH rating 2 + ZF 2050 A, i 2,467) sobre la estructura ==")
P(f"Peso por linea (A3-150): {m_lin[0]:.3f}-{m_lin[1]:.3f} t vs C0 {m_c0:.3f} t: +{100*(m_lin[0]/m_c0-1):.0f} a +{100*(m_lin[1]/m_c0-1):.0f} % ; carga estatica por linea {m_lin[0]*g:.1f}-{m_lin[1]*g:.1f} kN (C0 {m_c0*g:.1f} kN); por vagra de bancada (2 por linea) {m_lin[0]*g/2:.1f}-{m_lin[1]*g/2:.1f} kN a 1 g; la regla da el factor de aceleracion (n_CG/a_v) [falta regla].")
P(f"Empuje de la helice: 22-24,3 kN por linea (A3-166), hacia proa, via cojinete de empuje del ZF a las vagras de bancada y de ahi a BH3/cuadernas: carga AXIAL en el apoyo de proa (4 vagras: ~{24.3/4:.1f} kN c/u).")
P(f"Reaccion de par: entrada {2.769:.2f} kN.m / salida 6,83 kN.m; con brazo de patas 0,90 m [PH]: +-{2.769/0.9:.1f} a +-{6.83/0.9:.1f} kN por vagra (orden de magnitud; A4 define el par externo real).")
P(f"Izado: SWL {SWL} t/linea (C0: 2 t, +25 %): {SWL*g:.1f} kN por cancamo; motor solo {1.624:.3f}-{1.750:.3f} t ({1.624*g:.1f}-{1.750*g:.1f} kN); 2 cancamos -> {1.624*g/2:.1f}-{1.750*g/2:.1f} kN estaticos c/u.")
P("Cota del motor: carter min z 0,699, semiancho de carter 0,535 m (vs 0,30 en C0) -> la banda de bancada y el forro quedan a 0,05 m (huelgo vertical): verificar contra altura de vagra; inclinacion 2,15 deg proa-abajo [NV limite D16 MH]; huella 2,90 m (BH2+0,6 ... BH3-0,6).")
P("Calado +1,3...1,6 cm: no cambia estructura; si cambia el calado de escantillonado (A4-C3.2.2).")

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
COL = dict(CASCO="k", FONDO_LONG="tab:blue", COSTADO_LONG="tab:cyan", CUBIERTA_LONG="tab:green", CUADERNAS="0.55", BH="tab:red", BU="tab:orange", BANCADAS="tab:purple", EJE="tab:brown", EQUIPOS="0.4", TANQUES="tab:olive", COTAS="0.3", TEXTO="k", NUMERACION="tab:gray")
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
    for cap in COL: doc.layers.add(cap, color={"CASCO": 7, "FONDO_LONG": 5, "COSTADO_LONG": 4, "CUBIERTA_LONG": 3, "CUADERNAS": 8, "BH": 1, "BU": 30, "BANCADAS": 6, "EJE": 32, "EQUIPOS": 9, "TANQUES": 62, "COTAS": 8, "TEXTO": 7, "NUMERACION": 9}[cap])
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
# ------------------------------------------------------------- PLAN DE FONDO
H1 = Hoja("C3_171_plan_de_fondo")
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
    H1.line((1.3, sg * 1.75), (6.5, sg * 1.10), "EJE")
    H1.circ((bocina["x"], sg * bocina["y"]), 0.10, "EJE"); H1.circ((arb["x"], sg * arb["y"]), 0.12, "EJE")
    H1.poly([(2.5, sg * 1.87), (5.15, sg * 1.87), (5.15, sg * 3.0), (2.5, sg * 3.0)], "TANQUES", dash=True, close=True)
    H1.text((3.8, sg * 2.5), "TF tanque integral Al", 0.09, "TANQUES")
H1.text((4.5, 1.55), "bocina/pasacasco #9", 0.09, "EJE"); H1.text((1.9, 1.95), "arbotante x1,87 + cuaderna local #3.5", 0.09, "EJE")
# cotas de paso: tres posiciones
H1.dim((8.0, -2.9), (9.0, -2.9), -0.0, "1000 (cuaderna c/ 1,0 m)", cap="COTAS") if False else None
for (xa, xb, tx) in ((6.0, 7.0, "1000"), (15.0, 15.5, "500"), (0.0, 0.5, "500")):
    H1.dim((xa, -3.3), (xb, -3.3), -0.10, tx)
H1.dim((10.0, -1.0 * 0), (10.0, 0.30), 0.0, None) if False else None
H1.text((10.0, 3.25), "Fondo: paso de longitudinales 300 mm (proyectado); vagras de bancada y=+-650/+-1550 (BH2->BH3)", 0.11, "FONDO_LONG")
H1.text((10.0, -3.65), "Costado: 3 longitudinales intermedios + barra de pantoque + trancanil (no visibles en planta). Pique de proa x>18: transversal, cuadernas c/0,5 m.", 0.10)
render(H1, (24, 7.2), "Plan de fondo - estructura (propuesta A3-171, escantillones [falta regla])", xlim=(-0.8, 21.2), ylim=(-4.0, 4.0))
dxf(H1, "")
# ------------------------------------------------------------- PLAN DE CUBIERTA
H2 = Hoja("C3_172_plan_de_cubierta")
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
render(H2, (24, 7.6), "Plan de cubierta - estructura (propuesta A3-172, escantillones [falta regla])", xlim=(-0.8, 21.5), ylim=(-4.3, 4.3)); dxf(H2, "")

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
S1, g1 = seccion("C3_173_seccion_S1_sala_de_maquinas", 7.0, "S1 - SALA DE MAQUINAS, cuaderna #14 (x 7,00) BU reforzada", "S1")
zkx, zdx, hcx, hdx, zcx, cbx = g1
for sg in (1, -1):
    S1.poly([(sg * 0.55, 0.70), (sg * 1.65, 0.70), (sg * 1.65, 2.15), (sg * 0.55, 2.15)], "EQUIPOS", close=True); S1.text((sg * 1.1, 1.5), "motor + ZF (C0 env.)", 0.08, "EQUIPOS")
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
render(S1, (11, 7.4), "S1 sala de maquinas #14", xlim=(-3.4, 3.6), ylim=(-0.3, 3.9)); dxf(S1, "")
# S2: proa/fondo con impacto #30 (x 15)
S2, g2 = seccion("C3_174_seccion_S2_proa_slamming", 15.0, "S2 - PROA / FONDO CON IMPACTO, cuaderna #30 (x 15,00)", "S2")
zkx, zdx, hcx, hdx, zcx, cbx = g2
S2.poly([(bal["y0"], bal["z0"]), (bal["y1"], bal["z0"]), (bal["y1"], bal["z1"]), (bal["y0"], bal["z1"])], "EQUIPOS", close=True); S2.text((0, bal["z1"] + 0.1), "balsa (y +-0,35)", 0.08, "EQUIPOS")
S2.line((-0.3, 1.0), (0.3, 1.0), "EQUIPOS", dash=True); S2.text((0, 0.9), "piso panol E5 z 1000", 0.08, "EQUIPOS")
S2.text((0, 0.3), f"zona de slamming: x >= {X_LONG1-4:.0f} m (0,5 m de cuadernas), pantoque y {hcx*1000:.0f} (< fondo ancho)", 0.08)
render(S2, (9, 6.2), "S2 proa #30", xlim=(-2.2, 2.6), ylim=(0.0, 3.8)); dxf(S2, "")
# BH3 (x 10)
BHs = Hoja("C3_175_mamparo_estanco_BH3"); x = 10.0; zkx, zcx_, hcx_, hdx_, zdx_, cbx_ = zk(x), zc(x), hc(x), hd(x), zd(x), cb(x)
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
render(BHs, (11, 6.6), "BH3 mamparo estanco", xlim=(-3.6, 3.9), ylim=(-0.4, 3.4)); dxf(BHs, "")

# ============================================================== 9. SALIDA
open(os.path.join(OUT, "c3_171_arreglo_estructural.txt"), "w", encoding="utf-8").write(log.getvalue())
json.dump(dict(frames=FR, longitudinales=LONG, y_bed=Y_BED, bocina=bocina, arbotante=arb), open(os.path.join(OUT, "c3_171_arreglo.json"), "w"), indent=1, default=float)
print("OK ->", OUT)
