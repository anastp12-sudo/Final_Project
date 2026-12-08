"""A3-184 (C3): revision independiente de A4-150...158 (ABS HSC 2013 Part 3) con la geometria de A3 (casco.py, C0 v13) y la nueva linea de ejes P1b (A3-182).
Reproducir: python3 -I c3_184_revision_a4.py -> salida_c3/c3_184_revision_a4.txt, c3_184_peso_independiente.csv, c3_184_miembros_luz.csv
Lee (solo lectura): calculos/agente4/c3_salida/c3_abs_miembros.csv y c3_abs_regla.py (formulas de la regla y seccion compuesta). Lo demas es recalculo propio.
Sin regresiones (R2 n/a). [REF] = orden de magnitud; [PH] = placeholder; [NV] = no verificable en fuentes/."""
import os, sys, csv, json, math, re, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "agente4"))
import casco as C
import c3_abs_regla as R
cs = C.Casco(); zk = lambda x: float(cs.zk(x)); zc = lambda x: float(cs.zc(x)); hc = lambda x: float(cs.hc(x)); hd = lambda x: float(cs.hd(x)); zd = lambda x: float(cs.zd(x))
OUT = os.path.join(HERE, "salida_c3"); L = []
def P(s=""): print(s); L.append(s)
rows = list(csv.DictReader(open(os.path.join(HERE, "..", "agente4", "c3_salida", "c3_abs_miembros.csv"), encoding="utf-8")))
P("A3-184 | Revision independiente de A4-150...158 (C3, ABS HSC 2013 Part 3). Unidades SI.")
# ---------------------------------------------------------------- 1. n_cg
Lr = 0.97 * 19.5; Bw = 5.266; Dl = 34000.0
nmin = 2.0 - (Lr - 12.0) / 12.0; nmax = lambda V: 1.39 + 0.256 * V / math.sqrt(Lr)
P("\n(1) n_cg (3-2-2/1.1, p.58): minimo por interpolacion 2,0 g (L 12 m) -> 1,0 g (L 24 m) a L %.2f m = %.3f g (A4 1,424: OK); techo 1,39 + 0,256 V/sqrt(L): V 21 kn %.2f g, V 22,24 kn %.2f g (A4 2,70: OK)." % (Lr, nmin, nmax(21), nmax(22.24)))
for h in (2.0, 3.0, 4.0):
    n = 0.0078 * (h / Bw + 0.084) * 4.0 * (50 - 19.1) * 21 ** 2 * Bw ** 2 / Dl
    P("    formula de diseno temprano de la regla (texto extraido parcialmente legible: n = N2 (h1/3/Bw + 0,084) tau (50 - beta_cg) V^2 Bw^2/Delta, N2 0,0078, tau 4 gr, beta 19,1 gr, V 21 kn): h1/3 %.0f m -> %.2f g [REF, reconstruida]" % (h, n))
P("    => ambas estimaciones fisicas (esta y Savitsky-Brown 0,96 g, A4-147) quedan < minimo de la regla: rige el MINIMO 1,42 g. El techo 2,70 g es una COTA SUPERIOR de la regla ('no mayor que'), no un requisito: usarlo es conservador +0,77 t (A4-155). A3 RATIFICA base 1,42 g; decide Ana.")
pbase = 0.1 * 34000 / (19.5 * Bw) * (1 + nmin); ptecho = 0.1 * 34000 / (19.5 * Bw) * (1 + nmax(22.24))
P("    p fondo slamming (FD = FV = 1): base %.1f kPa (A4 80,3), techo %.1f kPa (A4 122,5): OK." % (pbase, ptecho))
# ---------------------------------------------------------------- 2. chapas: verificacion puntual
P("\n(2) Chapa (3-2-3/1.3): t = s sqrt(k p / (1000 sigma_a)) (k de la tabla de la regla, A4 c3_abs_regla.k_aspect); verificacion puntual de 8 zonas:")
chk = [("fondo E1", 80.3, 313, 500, 125.0, 6), ("fondo E3", 80.3, 320, 1000, 112.5, 7), ("fondo E4", 80.3, 333, 1000, 112.5, 7), ("fondo E5b", 80.3, 453, 500, 125.0, 7), ("fondo E6 pique", 80.3, 639, 500, 125.0, 10), ("costado E3 (hidro 0,55 syw)", 25.8, 453, 1000, 68.75, 7), ("costado E4", 26.6, 587, 1000, 68.75, 8), ("costado E5a (slam 0,9)", 26.6, 606, 500, 112.5, 8)]
for nm, p, s, l, sa, ad in chk:
    sc, lc = (s, l) if s <= l else (l, s); k = R.k_aspect(lc / sc)[0]; t = sc * math.sqrt(k * p / (1000 * sa)); t = max(t, 0.012 * sc)
    P("    %-28s p %5.1f kPa s %3d l %4d sigma_a %6.1f k %.3f -> t_req %.2f mm (min 0,012 s = %.2f) vs adoptado %d mm -> %s" % (nm, p, s, l, sa, k, t, 0.012 * sc, ad, "OK" if ad >= t - 1e-9 else "NO"))
P("    Nota: el paso de longitudinales de costado (3 intermedios) fija 7-8 mm en E3-E5; ver (6). Pique E6 fondo: A4 usa s = 639 (lado largo) con k 0,308 -> 8,99 mm -> 10; con el lado corto (500 mm, l/s 1,28, k 0,405) da 8,1 mm -> 9-10: 10 mm es CONSERVADOR; 'espesores > 8 mm [NV]' sin ficha de catalogo (pedido a A2: ratifico).")
# ---------------------------------------------------------------- 3. peso independiente
def parse(pf):
    m = re.match(r"T(\d+)x(\d+)\+(\d+)x(\d+)", pf)
    if m: H, tw, bf, tf = map(float, m.groups()); return dict(tipo="T", H=H, tw=tw, bf=bf, tf=tf)
    m = re.match(r"L(\d+)x(\d+)x(\d+)", pf)
    if m: H, bf, tw = map(float, m.groups()); return dict(tipo="L", H=H, tw=tw, bf=bf)
    m = re.match(r"FB(\d+)x(\d+)", pf); H, tw = map(float, m.groups()); return dict(tipo="FB", H=H, tw=tw)
def kgm(pf): d = parse(pf); return R.seccion(d, 5, 100)["masa_kgm"]
zonas = {"E1": (0, 2), "E2": (2, 5.5), "E3": (5.5, 10), "E4": (10, 14), "E5a": (14, 16), "E5b": (16, 18), "E6": (18, 20.89)}
pitch = {"E1": 0.5, "E2": 1.0, "E3": 1.0, "E4": 1.0, "E5a": 0.5, "E5b": 0.5, "E6": 0.5}
def adop(clase, z):
    for r in rows:
        if r["clase"] == clase and r["zona"] == z: return r["adopt"]
def tnum(a): return float(a)
xs = np.arange(0.0, 20.89, 0.02); dx = 0.02
XTOP = float(cs.x_top)
tot_pl = 0; tot_st = 0; detail = []
for z, (a, b) in zonas.items():
    xx = xs[(xs >= a) & (xs < b) & (xs <= XTOP)]
    Wb = np.array([math.hypot(hc(x), zc(x) - zk(x)) for x in xx]); Ws = np.array([math.hypot(hd(x) - hc(x), zd(x) - zc(x)) for x in xx]); Hd = np.array([hd(x) for x in xx])
    Af = 2 * Wb.sum() * dx; Ac = 2 * Ws.sum() * dx; Ak = 2 * Hd.sum() * dx
    tf_, tc_, tk_ = tnum(adop("chapa fondo", z)), tnum(adop("chapa costado", z)), tnum(adop("chapa cubierta", z))
    pl = 2.66 * (tf_ * Af + tc_ * Ac + tk_ * Ak) / 1000
    # longitudinales
    nf = np.mean([sum(1 for k in range(1, 10) if hc(x) >= 0.30 * k + 0.15) for x in xx]); nc = np.mean([sum(1 for k in range(1, 10) if hd(x) >= 0.40 * k + 0.15) for x in xx])
    ml = (b - a) if z != "E6" else (18.0 - 18.0)
    Lz = max(0.0, min(b, 18.0) - a)
    st = 2 * Lz * (nf * kgm(adop("long. fondo", z)) + 3 * kgm(adop("long. costado", z)) + nc * kgm(adop("long. cubierta", z))) / 1000
    if z == "E6": st = 2 * (b - a) * 0  # pique: transversal (se cuenta con cuadernas c/0,5 m)
    # cuadernas
    nfr = (b - a) / pitch[z]; Wm = Wb.mean() if len(xx) else 0; Wsm = Ws.mean(); Hm = Hd.mean()
    fr = nfr * (2 * Wm * kgm(adop("varenga (piso)", z)) + 2 * Wsm * kgm(adop("cuaderna de costado", z)) + 2 * max(Hm - 1.6, 0) * kgm(adop("bao lateral", z)) + 3.2 * kgm(adop("bao central (con vagra+puntales en crujia)", z))) / 1000
    vg = (b - a) * (2 * 0 + 1) * 0  # vagras: abajo
    pl_t = pl; st_t = st + fr
    tot_pl += pl_t; tot_st += st_t; detail.append(dict(zona=z, A_fondo=Af, A_costado=Ac, A_cubierta=Ak, t_f_c_k="%g/%g/%g" % (tf_, tc_, tk_), chapa_t=pl_t, long_t=st, cuadernas_t=fr))
# vagras de fondo (quillote + 4 vagras a 0,65/1,55 de BH2 a BH3 y 2 de fondo en el resto) y quillote
vag = (18.0 * 1 + 4 * (18.0 - 0) * 0) * 0
kg_vag = kgm(adop("vagra de fondo", "E3")); vag_t = (1 * 18.0 + 4 * 18.0) * kg_vag / 1000
# espejo, mamparos, tanques
A_bh = {n: float(cs.__class__.__name__ and 0) for n in ()}
def area_sec(x):
    s = cs.seccion(x); pts = [(0, s[0][1]), (s[1][0], s[1][1]), (s[2][0], s[2][1]), (0, s[3][1]), (-s[2][0], s[2][1]), (-s[1][0], s[1][1])]
    X = np.array([p[0] for p in pts]); Z = np.array([p[1] for p in pts]); return 0.5 * abs(np.dot(X, np.roll(Z, -1)) - np.dot(Z, np.roll(X, -1)))
Abh = sum(area_sec(x) for x in (2.0, 5.5, 10.0, 14.0, 18.0)); bh_t = 2.66 * 5 * Abh / 1000
bh_st = sum((Abh / 5) / 0.4 * 0 for _ in [0])  # refuerzos de mamparo
nref = Abh / 0.40 / 1.6                        # metros de refuerzo vertical 1/0,40 m x altura media
bh_st = (Abh / 0.40) * 1.0 * kgm("L60x40x4") / 1000 / 1.0 * 0.5 + 5 * 6.0 * kgm("T70x4+40x6") / 1000
esp = 2.66 * 7 * (area_sec(0.0) / math.cos(math.radians(4))) / 1000; tq = 2.66 * 6 * 21.8 / 1000 + 21.8 / 0.4 * 0.3 * kgm("T80x4+40x6") / 1000 * 0.4
subt = tot_pl + tot_st + vag_t + bh_t + bh_st + esp + tq
tot_ind = subt * 1.04 + 0.25
P("\n(3) PESO ESTRUCTURAL, estimacion INDEPENDIENTE de A3 (areas y metros de casco.py x escantillones de A4, escenario A) [t]:")
for d in detail: P("    %-4s fondo %5.1f m2 costado %5.1f cubierta %5.1f (t %s mm): chapa %.2f t, longitudinales %.2f, cuadernas/baos %.2f" % (d["zona"], d["A_fondo"], d["A_costado"], d["A_cubierta"], d["t_f_c_k"], d["chapa_t"], d["long_t"], d["cuadernas_t"]))
P("    chapa+long+cuadernas %.2f + vagras/quillote %.2f + mamparos %.2f (+refuerzos %.2f) + espejo %.2f + tanques %.2f = %.2f t; x 1,04 (accesorios) + 0,25 (reserva bancadas) = %.2f t  [A4-155: 8,62 t]  diferencia %+.1f %%" % (tot_pl + tot_st, vag_t, bh_t, bh_st, esp, tq, subt, tot_ind, 100 * (tot_ind / 8.624 - 1)))
P("    Sin soldadura/desperdicio ni lo no contado (vagras de cubierta/puntales, vigas de izado, coamings/tapa, arbotante, bocina, cáncamos): [REF ~1 t, A4]. Con +1 t: %.1f t; banda C0 10,9-14,3 t. Rotulo: referencia / orden de magnitud (+-10 %% por perfiles/redondeos); NO es valor adoptado." % (tot_ind + 1.0))
with open(os.path.join(OUT, "c3_184_peso_independiente.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(detail[0].keys())); w.writeheader(); [w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in d.items()}) for d in detail]
# ---------------------------------------------------------------- 4. cargas de la sala de maquinas y del izado
P("\n(4) CARGAS DE LA SALA DE MAQUINAS (ABS 3-2-2 Tabla 3 equipos: W (1 + 0,5 nxx), nxx = n_cg Kv = 1,424 [base] / 2,70 [techo]); linea de ejes P1b (A3-182):")
sa_v = 100.0   # N/mm2 (0,8 syw 5083 soldado: el que usa A4 para 'vagra de fondo': 83,3 p s l^2/SM = 100)
for nm, n in (("base", 1.424), ("techo", 2.699)):
    f = 1 + 0.5 * n; Wlin = 20.6; P_v = Wlin / 2 * f
    for apoyos, tag in ((2, "2 apoyos por vagra"), (1, "1 apoyo equivalente por vagra (caso extremo)")):
        Pm = P_v / apoyos + 7.6 / 2 / apoyos * 0 + 3.8 / apoyos; M = Pm * 1.0 / 4
        P("    %-5s factor %.2f: peso 20,6 kN/linea -> %.1f kN por vagra; + reaccion de par (+-7,6 kN/vagra [A3-177], %s) -> carga por apoyo %.1f kN; M = P l/4 (l 1,0 m, BU c/1,0 m) = %.2f kN.m -> SM_req = %.0f cm3 (sigma_a %g) vs T140x5+50x5 + chapa: %.0f cm3" % (nm, f, P_v, tag, Pm, M, M * 1e3 / sa_v, sa_v, R.seccion(dict(tipo="T", H=140, tw=5, bf=50, tf=5), 7, 330)["SM_ala"]))
sm160 = R.seccion(dict(tipo="T", H=160, tw=6, bf=60, tf=6), 7, 330)
P("    => vagras de bancada (y 0,65 y 1,55) T140x5+50x5 (SM 62 cm3 con chapa): CUMPLEN en base (27 con 2 apoyos / 54 con 1 apoyo equivalente) y en techo con 2 apoyos (35); con techo y 1 apoyo equivalente 70 > 62 (+13 %%: NO cumple). RATIFICO T140x5+50x5 para base; PIDO plano del D16 MH (A2) para fijar el numero de apoyos; reserva: T160x6+60x6 (SM %.0f cm3, %.1f kg/m) en las 4 vagras BH2-BH3 (4 x 4,5 m): +%.0f kg." % (sm160["SM_ala"], sm160["masa_kgm"], 4 * 4.5 * (sm160["masa_kgm"] - 2.8)))
P("    Empuje axial 24,3 kN por linea (A3-166): tension en 2 vagras = 24,3/2/(A 28 cm2) = %.2f N/mm2 (despreciable). Prensaestopa en BH2 a y 1,10, z %.3f (P1b): refuerzo local de BH2 (doble chapa + anillo): sin efecto sobre escantillones del mamparo (5 mm)." % (24.3e3 / 2 / 2800, 0.698))
# izado
P("\n(5) IZADO >= 2,5 t (A3-173/A4-156 punto 3): cancamos en x 6,0 y 7,0, y +-1,10; viga DESMONTABLE transversal entre vagras de escotilla (y 0,45 y 1,75: luz 1,30 m), carga en el centro:")
for nm, fd in (("A4 (1 + 0,5 n_cg base)", 1 + 0.5 * 1.424), ("izado en puerto, factor 1,5 [EST]", 1.5)):
    Pz = 24.5 * fd; M = Pz * 1.30 / 4
    for sg_nm, sg in (("0,75 syw = 94", 93.8), ("0,60 syw = 75", 75.0)):
        P("    %-28s P = %.1f kN; M = %.1f kN.m; SM_req = %.0f cm3 (sigma_a %s)" % (nm, Pz, M, M * 1e3 / sg, sg_nm))
cand = [("T90x4+40x5 (A4-156 [REF])", dict(tipo="T", H=90, tw=4, bf=40, tf=5)), ("T200x8+80x10", dict(tipo="T", H=200, tw=8, bf=80, tf=10)), ("T220x8+100x10", dict(tipo="T", H=220, tw=8, bf=100, tf=10)), ("T240x10+100x12", dict(tipo="T", H=240, tw=10, bf=100, tf=12))]
for nm, pr in cand:
    s_ = R.seccion(pr, 0.001, 1.0); P("    viga %-28s SM = %.0f cm3 (sin chapa), %.1f kg/m; reaccion en cada apoyo %.1f kN -> BU #12/#14 y vagras de escotilla (coaming)" % (nm, s_["SM_ala"], s_["masa_kgm"], 24.5 * 1.712 / 2))
P("    => OBJECION a A4-156(3): 'T90x4+40x5 como minimo [REF]' (SM 15 cm3 sin chapa: viga desmontable) es ~8-12 veces insuficiente para 37-42 kN a mitad de luz de 1,30 m; se necesitan SM ~ 130-180 cm3 (p. ej. T220x8+100x10 o T240x10+100x12, 7-9 kg/m; 4 vigas de 1,3 m ~ 0,04 t, desmontables). Es una carga de izado, no de ola: el factor dinamico (1+0,5 n_cg) = 1,71 es conservador (izado en puerto ~1,25-1,5 [EST]).")
# ---------------------------------------------------------------- 6. baos / cubierta
P("\n(6) CUBIERTA: bao central. A4 supone vagra de cubierta y +-1,6 + PUNTALES en crujia (y 0, luz 1,6 m). Conflicto geometrico: el pasillo entre motores (y +-0,55 libre; carter semiancho 0,535 en y 1,10 -> borde interior y 0,565) no admite puntales en y 0 sin reducirlo; en E4 (alojamiento) tampoco.")
for p_, nm in ((11.4, "cubierta expuesta 11,4 kPa"), (8.0, "interior 8,0 kPa")):
    sm = R.SM_req(p_, 1.0, 3.2, 93.8); P("    bao de 3,2 m SIN puntales (y -1,6 a +1,6), s 1,0 m, %s: SM_req = %.0f cm3 (A4 con puntal 1,6 m: 26 cm3)" % (nm, sm))
for nm, pr in (("T180x5+60x8", dict(tipo="T", H=180, tw=5, bf=60, tf=8)), ("T200x6+70x8", dict(tipo="T", H=200, tw=6, bf=70, tf=8)), ("T220x6+80x8", dict(tipo="T", H=220, tw=6, bf=80, tf=8))):
    s_ = R.seccion(pr, 6, 528); P("    %-14s + chapa 6 mm w 528 mm: SM_ala %.0f cm3, %.1f kg/m" % (nm, s_["SM_ala"], s_["masa_kgm"]))
P("    => PROPUESTA A3: baos centrales BU 'profundos' T200x6+70x8 (~105-115 cm3) SIN puntales en E3 (sobre el pasillo, altura libre sobre motores 0,131 m: NO cabe 0,20 m bajo cubierta sobre los motores) -> en E3 (x 7,5-10) los baos van SOBRE cubierta dentro del escalón de la casilla (0,494 m), igual que A3-172 para E4. 7 baos x 3,2 m x 4,6 kg/m = 0,10 t (A4: ~0,04 t con puntales): ~ +0,06 t, sin puntales. Decide A4 al ratificar (afecta pesos).")
# ---------------------------------------------------------------- 7. longitudinales de costado
P("\n(7) Mas longitudinales de costado (recomendacion de A4-156(5)): 3 -> 4 intermedios (paso verdadero 0,45 -> 0,36 m en E3; 0,59 -> 0,47 en E4):")
ahorro = 0
for z, (a, b) in (("E3", (5.5, 10)), ("E4", (10, 14)), ("E5a", (14, 16)), ("E5b", (16, 18))):
    xx = np.arange(a, b, 0.05); Ws = np.mean([math.hypot(hd(x) - hc(x), zd(x) - zc(x)) for x in xx]); s3 = Ws / 4; s4 = Ws / 5
    t3 = float(adop("chapa costado", z)); r = None
    for r_ in rows:
        if r_["clase"] == "chapa costado" and r_["zona"] == z: r = r_
    p = float(r["p_kPa"]); l = float(r["l_mm"]); sa = 68.75 if z in ("E3", "E4") else 112.5
    t4 = max(math.ceil(2 * max(s4 * 1000 * math.sqrt(R.k_aspect(l / (s4 * 1000))[0] * p / (1000 * sa)), 0.012 * s4 * 1000)) / 2, 5.0)
    dA = 2 * Ws * (b - a); dm = (t3 - t4) * 2.66 * dA / 1000; dl = 2 * (b - a) * kgm(adop("long. costado", z)) / 1000
    ahorro += dm - dl; P("    %-4s s %.3f -> %.3f m; chapa costado %.0f -> %.1f mm (redondeo 0,5): ahorro chapa %.3f t - 1 long. extra por banda %.3f t = %+.3f t" % (z, s3, s4, t3, t4, dm, dl, dm - dl))
P("    => ahorro neto ~ %.2f t (<= 2 %% del casco), a costa de +2 x 14 m de cordon y mas piezas: BENEFICIO MARGINAL; A3 NO lo adopta (mantiene 3 intermedios); queda como opcion de optimizacion, ya que el peso esta bajo la banda de C0 (no hay urgencia por bajarlo)." % ahorro)
# ---------------------------------------------------------------- 8. luces
P("\n(8) LUCES (reconstruidas con casco.py): varenga E3 entre vagras: quillote-0,65 = 0,65 m; 0,65-1,55 = 0,90; 1,55-pantoque (x 7,0: pantoque y %.2f) = %.2f m [A4: tramo mayor 1,24 m: OK]; cuaderna de costado pantoque-trancanil x 7,0: %.2f m (A4 1,81: OK); x 15,0: %.2f m (A4 2,42: OK)." % (hc(7.0), hc(7.0) - 1.55, math.hypot(hd(7.0) - hc(7.0), zd(7.0) - zc(7.0)), math.hypot(hd(15.0) - hc(15.0), zd(15.0) - zc(15.0))))
# ---------------------------------------------------------------- csv miembros que fijan la luz
with open(os.path.join(OUT, "c3_184_miembros_luz.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["clase", "zona", "x", "adoptado", "luz_l_mm", "separacion_s_mm", "miembro_que_fija_la_luz"])
    for r in rows: w.writerow([r["clase"], r["zona"], r["x"], r["adopt"] or r["prov"], r["l_mm"], r["s_mm"], re.sub(r"^.*fija la luz: ", "", r["nota"].split(";")[0]) if "fija la luz" in r["nota"] else r["nota"][:60]])
open(os.path.join(OUT, "c3_184_revision_a4.txt"), "w", encoding="utf-8").write("\n".join(L) + "\nRegresiones: ninguna (R2 n/a).\n")
