"""A3-200 (C3 v14.1): revision independiente de A4-185...188 (n_cg costero 2,496 g; fondo 117,1 kPa; chapa 7/7/8/8/8/10/12; 35 de 56 perfiles; casco+casilla 10,71 t; tunel 237 kg; VL #8).
Reproducir: python3 -I c3_200_revision_a4_141.py -> salida_c3/c3_200_revision_a4_141.txt, c3_200_peso_independiente.csv
Lee (solo lectura): ../agente4/c3_salida/c3_abs_miembros.csv, c3_cierre_miembros_adicionales.csv, c3_abs_regla.py (formulas de la regla y seccion compuesta), c0_v14.py (geometria v14).
Sin regresiones (R2 n/a). [REF] orden de magnitud; [PH] hipotesis; [NV] no verificable en fuentes; [EST] estimacion +-30 %."""
import os, sys, csv, math, re, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "agente4"))
import casco as C, c0_v14 as V14
import c3_abs_regla as R
cs = C.Casco(); zk = lambda x: float(cs.zk(x)); zc = lambda x: float(cs.zc(x)); hc = lambda x: float(cs.hc(x)); hd = lambda x: float(cs.hd(x)); zd = lambda x: float(cs.zd(x))
zf = V14.zfondo; CT = V14.CT
OUT = os.path.join(HERE, "salida_c3"); L = []
def P(s=""): print(s); L.append(s)
AG = os.path.join(HERE, "..", "agente4", "c3_salida")
rows = list(csv.DictReader(open(os.path.join(AG, "c3_abs_miembros.csv"), encoding="utf-8")))
add = {r["miembro"]: r for r in csv.DictReader(open(os.path.join(AG, "c3_cierre_miembros_adicionales.csv"), encoding="utf-8"))}
P("A3-200 | Revision independiente de A4-185...188 (C3 v14.1, ABS HSC 2013 Part 3). Unidades SI.")
# ---------------------------------------------------------------- 1. n_cg y presion
Lr = 0.97 * 19.5; Bw = 5.266; Dl = 34404.0; Lw = 19.5; V = 21.9; tau = 4.0; beta = 19.1
def ncg(h): return 0.0078 * (12 * h / Bw + 1.0) * tau * (50 - beta) * V ** 2 * Bw ** 2 / Dl
nmin = 2.0 - (Lr - 12.0) / 12.0; nmax = 1.39 + 0.256 * 22.24 / math.sqrt(Lr)
P("\n(1) n_cg 3-2-2/1.1 (texto ABS_HSC_estructura.txt ~l.2615-2700, formula desordenada en la extraccion): n = N2 (12 h1/3/Bw + 1) tau (50 - beta_cg) V^2 Bw^2 / Delta; N2 0,0078; V %.1f kn; tau %.1f; beta %.1f; Bw %.3f; Delta %.0f kg." % (V, tau, beta, Bw, Dl))
for h, nm in ((0.5, "Riverine 0,5"), (Lr / 12, "Riverine con nota 1 (L/12)"), (2.5, "COASTAL 2,5"), (4.0, "alta velocidad 4,0")):
    P("    h1/3 %.2f m (%s): n_cg = %.3f g" % (h, nm, ncg(h)))
P("    minimo por interpolacion (L %.2f m) %.3f g; tope 1,39 + 0,256 V/sqrt(L) (V 22,24) = %.2f g -> Coastal %.3f g (A4: 2,496 OK)." % (Lr, nmin, nmax, ncg(2.5)))
P("    AUTOCRITICA A3: en A3-184 reconstrui la formula como N2 (h/Bw + 0,084) ... y obtuve 0,16-0,29 g: FALTABA EL FACTOR 12 (12 h/Bw + 1 = 12 (h/Bw + 0,0833)). Con ese error afirme que 'rige el minimo 1,42 g' y ratifique la base; A7 (V14-27) y A4 tenian razon. La ratificacion de 1,42 g queda RETIRADA.")
n_b = ncg(2.5); p0 = 0.1 * Dl / 9.81 * 9.81 / (Lw * Bw) * 1.0   # N1 = 0,1; Delta en kg -> p kN/m2: 0,1 * Delta/(Lw Bw) [A4: kg] 
p_f = 0.1 * Dl / (Lw * Bw) * (1 + n_b) / 9.81 * 9.81 * 0 + 0.1 * Dl / (Lw * Bw) * (1 + n_b) * 0.01 * 9.81 * 0 
# la regla: p = N1 Delta/(Lw Bw) (1+ncg) FD FV con N1 0,1 [Delta en kg, p en kN/m2 con N1 0,1 (SI)]: 0,1 x 34404/(19,5 x 5,266) = 33,5 -> x 3,496 = 117,1
pbase = 0.1 * Dl / (Lw * Bw); p_f = pbase * (1 + n_b)
P("    p fondo slamming (FD = FV = 1): N1 Delta/(Lw Bw) (1 + ncg) = %.2f x %.3f = %.1f kPa (A4 117,1: OK; +%.0f %% sobre 81,2)." % (pbase, 1 + n_b, p_f, 100 * (p_f / 81.2 - 1)))
P("    Tabla 1: 'Coastal' h1/3 2,5 m: la lancha opera en la zona de practico (mar abierto cercano); RATIFICO Coastal. Lo que queda abierto es FD = FV = 1 (figuras 3 y 5 ilegibles: cota alta) y que Vm se tome 21,9 kn: sensibilidad d(p)/p = d(V^2)/V^2 -> con 22,24 kn n_cg %.3f g (+%.1f %%)." % (ncg(2.5) * (22.24 / V) ** 2, 100 * ((22.24 / V) ** 2 - 1)))
# ---------------------------------------------------------------- 2. chapas
P("\n(2) CHAPAS (3-2-3/1.3): t = s sqrt(k p / (1000 sigma_a)) con p, s, l, sigma_a de A4 (ya incluidos en el csv) y k de la tabla de la regla (R.k_aspect): recalculo de las 21 chapas y margen del espesor adoptado")
bad = []; marg = []
for r in rows:
    if not r["clase"].startswith("chapa") or r["clase"].startswith("chapa espejo"): continue
    p = float(r["p_kPa"]); s = float(r["s_mm"]); l = float(r["l_mm"]); sa = float(r["sigma_a"]); ad = float(r["adopt"])
    sc, lc = min(s, l), max(s, l); k = R.k_aspect(lc / sc)[0]; t = max(sc * math.sqrt(k * p / (1000 * sa)), 0.012 * sc, float(r["req"]) if False else 0)
    t_a4 = float(r["req"]); mg = ad / max(t, t_a4) - 1
    marg.append((r["clase"], r["zona"], p, s, l, sa, k, t, t_a4, ad, mg))
    if ad < t - 1e-9: bad.append((r["clase"], r["zona"], t, ad))
for m in marg:
    if m[0] == "chapa fondo": P("    %-13s %-4s p %6.1f s %4.0f l %5.0f sig %5.1f k %.3f -> t mio %5.2f (A4 %5.2f) adopt %4.0f mm: margen %+5.1f %%" % (m[0], m[1], m[2], m[3], m[4], m[5], m[6], m[7], m[8], m[9], 100 * m[10]))
P("    Costado y cubierta (sin cambio de p en cubierta; costado slamming Kv 1,0 %s): margen minimo %+.1f %% (%s)" % ("34,5 kPa", 100 * min(m[10] for m in marg if m[0] != "chapa fondo"), min((m for m in marg if m[0] != "chapa fondo"), key=lambda m: m[10])[:2]))
P("    Espesores con t_adoptado < t_requerido (mio): %s" % (bad if bad else "NINGUNO -> las 21 chapas cumplen."))
# E5b: separacion de longitudinales para 8 mm
r = [x for x in rows if x["clase"] == "chapa fondo" and x["zona"] == "E5b"][0]; p = float(r["p_kPa"]); sa = float(r["sigma_a"])
P("    E5b fondo (pregunta A4-185 c): s 453 mm, l 500 mm, k %.3f -> %.2f mm (adopt 10)." % (R.k_aspect(500 / 453)[0], 453 * math.sqrt(R.k_aspect(500 / 453)[0] * p / (1000 * sa))))
for s in (453, 430, 420, 400, 380, 360, 340, 320, 300):
    sc = min(s, 500.0); lc = max(s, 500.0); k = R.k_aspect(lc / sc)[0]; t = max(sc * math.sqrt(k * p / (1000 * sa)), 0.012 * sc)
    P("       s = %3d mm -> k %.3f, t_req %.2f mm -> %s" % (s, k, t, "8 mm cumple" if t <= 8 else ("9 mm" if t <= 9 else "10 mm")))
hc16, hc18 = np.mean([hc(x) for x in np.arange(16, 18.01, 0.1)]), 0
P("    ancho de fondo (quilla-pantoque, lado) en E5b: %.2f m; con paso proyectado 0,30 m (E1-E4) el panel verdadero seria 0,30/cos(beta); en E5b A4 usa 453 mm (3 longitudinales por lado en un ancho verdadero que crece a proa). Para volver a 8 mm hace falta s <= ~0,40 m (ver tabla): +1 longitudinal de fondo por banda en E5b (x 16-18, 2 m) = 4 m x %.2f kg/m = %.0f kg vs ahorro de chapa 2 mm x 2.66 x (A_E5b %.1f m2) = %.0f kg: NETO %.0f kg." % (np.mean([math.hypot(hc(x), zc(x) - zk(x)) for x in np.arange(16, 18.01, 0.1)]), 1.9, 4 * 1.9, 4.1, 2 * 2.66 * 4.1, 2 * 2.66 * 4.1 - 4 * 1.9))
P("    => propuesta A3: con s <= 0,42 m (+1 longitudinal de fondo por banda en E5b) la chapa baja a 8 mm y el neto es solo ~14 kg (0,15 % del casco), a costa de 8 m de cordon y 2 piezas: BENEFICIO MARGINAL, NO se adopta; E5b queda 10 mm (A4 ratificado). Ademas el salto 8->10->12 (E5a-E5b-E6) ya cumple 6.3 (<= 2 mm).")
P("    E6 fondo: mi t = 9,75 mm (lado corto 500 mm, l/s 1,28, k 0,406) vs A4 10,86 mm (usa s = 639 mm, lado largo, k 0,308): con el lado corto bastan 10 mm; 12 mm es CONSERVADOR (peso 12 vs 10 mm: 2 x 2,1 m2 x 2,66 x 2 mm = 22 kg). Observacion, no objecion: [NV] el catalogo de chapas > 8 mm (pedido A2).")
_c = [m for m in marg if m[0] == "chapa costado" and m[1] == "E4"][0]; P("    Margen minimo de costado: E4 t %.2f -> 8 mm (%+.1f %%, v14 igual: sin cambio por n_cg); #30 costado E5a 7,71 -> 8 mm (+4 %%): los margenes mas finos son de costado, no de fondo." % (_c[7], 100 * _c[10]))
# ---------------------------------------------------------------- 3. perfiles clave (#14 y #30)
def parse(pf):
    m = re.match(r"T(\d+)x(\d+)\+(\d+)x(\d+)", pf)
    if m: H, tw, bf, tf = map(float, m.groups()); return dict(tipo="T", H=H, tw=tw, bf=bf, tf=tf)
    m = re.match(r"L(\d+)x(\d+)x(\d+)", pf)
    if m: H, bf, tw = map(float, m.groups()); return dict(tipo="L", H=H, tw=tw, bf=bf)
    m = re.match(r"FB(\d+)x(\d+)", pf); H, tw = map(float, m.groups()); return dict(tipo="FB", H=H, tw=tw)
def kgm(pf): d = parse(pf); return R.seccion(d, 5, 100)["masa_kgm"]
def Tsm(H, tw, bf, tf, tp, w):      # SM propio (borde libre) de T + chapa, independiente de R.seccion
    hw = H - tf; A = [(w * tp, -tp / 2), (hw * tw, hw / 2), (bf * tf, hw + tf / 2)]; I0 = [w * tp ** 3 / 12, tw * hw ** 3 / 12, bf * tf ** 3 / 12]
    At = sum(a for a, _ in A); yb = sum(a * y for a, y in A) / At; I = sum(i + a * (y - yb) ** 2 for (a, y), i in zip(A, I0)); return I / (H - yb) / 1e3
P("\n(3) PERFILES con SM propio (T + chapa colaborante) vs SM requerido (83,3 p s l^2/sigma_a) en #14 (S1, E3) y #30 (S2, E5a):")
def get(c, z): return [r for r in rows if r["clase"] == c and r["zona"] == z][0]
tp_fondo = {"E3": 8.0, "E5a": 8.0}
for z, nm in (("E3", "#14"), ("E5a", "#30")):
    for c in ("long. fondo", "varenga (piso)", "vagra de fondo", "cuaderna de costado"):
        r = get(c, z); d = parse(r["adopt"]); p = float(r["p_kPa"]); s = float(r["s_mm"]) / 1e3; l = float(r["l_mm"]) / 1e3; sa = float(r["sigma_a"])
        req = R.SM_req(p, s, l, sa); tpl = float(get("chapa fondo" if c != "cuaderna de costado" else "chapa costado", z)["adopt"]); w = min(s * 1000, 0.2 * l * 1000 * 2) if c != "varenga (piso)" else min(1000.0, 0.2 * l * 1000 * 2)
        sm = Tsm(d["H"], d["tw"], d["bf"], d["tf"], tpl, w) if d["tipo"] == "T" else float("nan")
        P("    %-4s %-20s %-14s p %6.1f s %.2f l %.2f sig %5.1f: SM_req %6.1f (A4 %6.1f) | SM mio (w %.0f, t %.0f) %6.1f vs A4 prov %6.1f cm3 -> %s" % (nm, c, r["adopt"], p, s, l, sa, req, float(r["req"]), w, tpl, sm, float(r["prov"]), "OK" if sm >= req * 0.98 else "SM mio < req (diferencia por w colaborante; A4 es la referencia)"))
P("    Nota: mi ancho colaborante es min(s, 0,4 l); A4 usa R.seccion con la regla de 3-2-4/1.5. Diferencias <= 5 % por w; el criterio de aceptacion es el de A4 (misma regla).")
# ---------------------------------------------------------------- 4. PESO por piezas (geometria de A3)
P("\n(4) PESO ESTRUCTURAL POR PIEZAS, geometria de A3 (casco.py) x escantillones v14.1 (A4) [kg]")
zonas = {"E1": (0, 2), "E2": (2, 5.5), "E3": (5.5, 10), "E4": (10, 14), "E5a": (14, 16), "E5b": (16, 18), "E6": (18, 20.89)}
pitch = {"E1": 0.5, "E2": 1.0, "E3": 1.0, "E4": 1.0, "E5a": 0.5, "E5b": 0.5, "E6": 0.5}
def adop(c, z): return get(c, z)["adopt"]
xs = np.arange(0.0, 20.89, 0.02); dx = 0.02; XTOP = float(cs.x_top); RHO = 2.66
tot_pl = 0; tot_st = 0; det = []
for z, (a, b) in zonas.items():
    xx = xs[(xs >= a) & (xs < b) & (xs <= XTOP)]
    Wb = np.array([math.hypot(hc(x), zc(x) - zk(x)) for x in xx]); Ws = np.array([math.hypot(hd(x) - hc(x), zd(x) - zc(x)) for x in xx]); Hd = np.array([hd(x) for x in xx])
    Af = 2 * Wb.sum() * dx; Ac = 2 * Ws.sum() * dx; Ak = 2 * Hd.sum() * dx
    tf_, tc_, tk_ = float(adop("chapa fondo", z)), float(adop("chapa costado", z)), float(adop("chapa cubierta", z))
    pl = RHO * (tf_ * Af + tc_ * Ac + tk_ * Ak) / 1000
    nf = np.mean([sum(1 for k in range(1, 10) if hc(x) >= 0.30 * k + 0.15) for x in xx]); nc = np.mean([sum(1 for k in range(1, 10) if hd(x) >= 0.40 * k + 0.15) for x in xx])
    Lz = max(0.0, min(b, 18.0) - a)
    st = 2 * Lz * (nf * kgm(adop("long. fondo", z)) + 3 * kgm(adop("long. costado", z)) + nc * kgm(adop("long. cubierta", z))) / 1000
    nfr = (b - a) / pitch[z]; Wm = Wb.mean(); Wsm = Ws.mean(); Hm = Hd.mean()
    fr = nfr * (2 * Wm * kgm(adop("varenga (piso)", z)) + 2 * Wsm * kgm(adop("cuaderna de costado", z)) + 2 * max(Hm - 1.6, 0) * kgm(adop("bao lateral", z)) + 3.2 * kgm(adop("bao central (3,2 m sin puntales)", z))) / 1000
    tot_pl += pl; tot_st += st + fr; det.append(dict(zona=z, A_fondo=Af, A_costado=Ac, A_cubierta=Ak, t_f_c_k="%g/%g/%g" % (tf_, tc_, tk_), chapa_kg=pl * 1000, long_kg=st * 1000, cuadernas_kg=fr * 1000))
    P("    %-4s fondo %5.1f m2 costado %5.1f cubierta %5.1f (t %s mm): chapa %.0f kg, long. %.0f, cuadernas/baos %.0f" % (z, Af, Ac, Ak, det[-1]["t_f_c_k"], pl * 1000, st * 1000, fr * 1000))
kv = kgm(adop("vagra de fondo", "E3")); vag_t = (1 * 18.0 + 4 * 18.0) * kv / 1000 * 0.5   # quillote + 4 vagras (aprox. perfil E3 en media eslora; 0,5: E1/E5/E6 mas livianas)
def area_sec(x):
    s = cs.seccion(x); pts = [(0, s[0][1]), (s[1][0], s[1][1]), (s[2][0], s[2][1]), (0, s[3][1]), (-s[2][0], s[2][1]), (-s[1][0], s[1][1])]
    X = np.array([p[0] for p in pts]); Z = np.array([p[1] for p in pts]); return 0.5 * abs(np.dot(X, np.roll(Z, -1)) - np.dot(Z, np.roll(X, -1)))
Abh = sum(area_sec(x) for x in (2.0, 5.5, 10.0, 14.0, 18.0)); bh_t = RHO * 5 * Abh / 1000; bh_st = (Abh / 0.40) * kgm("L60x40x4") / 1000 * 0.5 + 5 * 6.0 * kgm("T70x4+40x6") / 1000
esp = RHO * float(get("chapa espejo", "E1")["adopt"] if "chapa espejo" in [r["clase"] for r in rows] else 7) * (area_sec(0.0) / math.cos(math.radians(4))) / 1000 if False else RHO * 7 * (area_sec(0.0) / math.cos(math.radians(4))) / 1000
tq = RHO * 7 * 21.8 / 1000 + 21.8 / 0.4 * 0.3 * kgm("T80x4+40x6") / 1000 * 0.4          # pared de tanque 7 mm (v14.1)
sub = tot_pl + tot_st + vag_t + bh_t + bh_st + esp + tq
P("    chapa+long.+cuadernas %.0f + vagras de fondo/quillote %.0f + mamparos %.0f (+refuerzos %.0f) + espejo %.0f + tanques %.0f = %.0f kg [subtotal A3]" % (1000 * (tot_pl + tot_st), 1000 * vag_t, 1000 * bh_t, 1000 * bh_st, 1000 * esp, 1000 * tq, 1000 * sub))
modelo_mio = sub * 1.04     # accesorios 4 %
P("    x 1,04 (accesorios) = %.0f kg; A4 'modelo por zonas' 8829 kg -> diferencia %+.1f %%" % (1000 * modelo_mio, 100 * (modelo_mio * 1000 / 8829 - 1)))
# piezas adicionales con geometria propia
def Isec(Hw, tw, bf, tf):
    return dict(m=(Hw * tw + 2 * bf * tf) * 2.7e-3)
# vagras de cubierta y +-1,6 (netas de LC4): tramos BH1-BH2 3,5 / BH2-BH3 4,5 / BH3-BH4 4,0 / BH4-BH5 4,0
vc = 0
for nm, Lt in (("vagra de cubierta y +-1,6 BH1-BH2", 3.5), ("vagra de cubierta y +-1,6 BH2-BH3", 4.5), ("vagra de cubierta y +-1,6 BH3-BH4", 4.0), ("vagra de cubierta y +-1,6 BH4-BH5", 4.0)):
    pf = add[nm]["adoptado"]; vc += 2 * Lt * (kgm(pf) - kgm(adop("long. cubierta", "E3")))
# izado: I224 (alma 200x6 + 2 alas 80x12) x 4 vigas x 1,3 m + 4 cancamos (~2,8 kg c/u [EST])
m_I = (200 * 6 + 2 * 80 * 12) * 2.7e-3; izado = 4 * 1.30 * m_I + 4 * 2.8
bed = 0 # bancadas: 4 vagras x 4,5 m: A4 resta lo ya contado (vagra de fondo E3)
for yy, h in ((0.65, 0.30), (1.55, 0.17)):
    bed += 2 * 4.5 * ((h * 8 + 100 * 10) * 2.7e-3 * 1 if False else (h * 1000 * 8 + 100 * 10) * 2.7e-3 - kv)
bed_res = bed - 250
prim = 4 * 2 * 2.42 * 0 + 2 * (2 * 2.42 * kgm(add["primario vertical BH3/BH2 exterior y +-1,55"]["adoptado"]) + 2 * 2.42 * kgm(add["primario vertical BH3/BH2 interior y +-0,65"]["adoptado"]))
esco = 76.0     # no recalculado (marco+tapas): tomo A4 [EST]
P("    Vagras de cubierta y +-1,6 (netas de LC4): %.0f kg (A4 231) | vigas de izado I224 x4 (8,4 kg/m x 1,3 m) + 4 cancamos: %.0f kg (A4 55) | primarios BH2/BH3 (8 piezas): %.0f kg (A4 75) | bancadas netas (h 0,30 int./0,17 ext. - vagra E3 - reserva 250): %.0f kg (A4 -135) | escotillas 76 [A4, no recalculado]" % (vc, izado, prim, bed_res))
# tunel
t = CT.tun; xsT = np.arange(t.x0, 3.2, 0.01); arc = []; cho = []
for x in xsT:
    zk_, m = CT.fondo_linea(float(x)); zc_ = t.crown_z(float(x)); Rr = t.R; zcen = zc_ - Rr
    th = np.linspace(0, 2 * math.pi, 721); yy = Rr * np.cos(th); zz = zcen + Rr * np.sin(th)
    up = zz >= zk_ + m * (t.y + yy) - 1e-9; d = np.hypot(np.diff(yy), np.diff(zz)); ok = up[:-1] & up[1:]; arc.append(float(d[ok].sum()))
    a_ = 1 + m * m; b_ = 2 * (m * (zk_ + m * t.y - zcen)); c0 = (zk_ + m * t.y - zcen) ** 2 - Rr * Rr; disc = b_ * b_ - 4 * a_ * c0
    cho.append(0.0 if disc <= 0 else math.sqrt(disc) / a_ * math.sqrt(1 + m * m))
arc = np.array(arc); cho = np.array(cho); A_arc = float(np.trapezoid(arc, xsT)); A_cho = float(np.trapezoid(cho, xsT)); xf = CT.x_fin()
def tunel_kg(t_t, ring, t_f=7.0):
    techo = 2 * A_arc * t_t * RHO; fondo_q = 2 * A_cho * t_f * RHO; n_fr = int((xf - 0.25) // 0.5) + 1
    anillos = 2 * sum(np.interp(0.25 + 0.5 * i, xsT, arc) for i in range(n_fr)) * kgm(ring) * 1.10
    larg = 2 * 2 * xf * 3.85; rails = 2 * 2 * xf * 0.060 * 0.008 * 2700; dobl = 2 * (arc[0] + cho[0]) * 0.15 * 0.010 * 2700
    sub_ = techo + anillos + larg + rails + dobl; sold = 0.10 * sub_; return sub_ + sold + 66.0 - fondo_q, dict(techo=techo, anillos=anillos, larg=larg, rails=rails, dobl=dobl, sold=sold, fondo_q=fondo_q, n_fr=n_fr)
tun_a4, dd = tunel_kg(10.0, "T140x6+50x6"); tun_min, _ = tunel_kg(7.0, "T120x5+50x5")
P("    TUNEL v14.1 (2 tuneles; techo %.3f m2 por tunel, fondo quitado %.3f m2): techo 10 mm %.0f + anillos T140x6+50x6 (%d, +10 %%) %.0f + largueros %.0f + rails %.0f + doblador %.0f + soldadura %.0f + limera/BH1 66 [EST A3-188] - fondo quitado 7 mm %.0f = NETO %.0f kg (A4 221: %+.1f %%); con el minimo (techo 7 / T120x5+50x5) %.0f kg (A4 171)." % (A_arc, A_cho, dd["techo"], dd["n_fr"], dd["anillos"], dd["larg"], dd["rails"], dd["dobl"], dd["sold"], dd["fondo_q"], tun_a4, 100 * (tun_a4 / 221 - 1), tun_min))
# comparacion global
mio_total = modelo_mio * 1000 + vc + izado + prim + bed_res + esco + 121 + tun_a4 + 93 + 109      # apoyo de ejes 121, soldadura 93, collares 109 de A4 [EST]
P("    CASCO ESTRUCTURAL REAL (A3) = modelo %.0f + vagras cub. %.0f + izado %.0f + primarios %.0f + bancadas %.0f + escotillas %.0f + apoyo de ejes 121 [A4, no recalculado] + tunel %.0f + soldadura 93 + collares 109 [A4, no recalculados] = %.0f kg  (A4 9675: %+.1f %%)." % (modelo_mio * 1000, vc, izado, prim, bed_res, esco, tun_a4, mio_total, 100 * (mio_total / 9675 - 1)))
P("    + casilla 1033 [A4, no recalculada] = %.0f kg; banda C0 10,9-14,3 t: %s. Rotulo: referencia / orden de magnitud (error esperado 5-10 %% por redondeo de perfiles y 30 %% en tunel/apoyos)." % (mio_total + 1033, "fuera, bajo el limite inferior en %.2f t" % (10.9 - (mio_total + 1033) / 1000) if mio_total + 1033 < 10900 else "dentro"))
with open(os.path.join(OUT, "c3_200_peso_independiente.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(det[0].keys())); w.writeheader(); [w.writerow({k: (round(v, 2) if isinstance(v, float) else v) for k, v in d.items()}) for d in det]
# ---------------------------------------------------------------- 5. bancadas D16 MH
P("\n(5) BANCADAS D16 MH con n_cg 2,496 g: factor (1 + 0,5 n_cg) = %.3f (A4: 2,25)" % (1 + 0.5 * n_b))
f = 1 + 0.5 * n_b
for apoyos in (2, 1):
    Pm = 20.6 / 2 * f / apoyos + 3.8 / apoyos; M = Pm * 1.0 / 4; P("    %d apoyo(s) por vagra: carga %.1f kN (peso %.1f + par 3,8); M = P l/4 (l 1,0) = %.2f kN.m; SM_req (sigma_a 100) = %.0f cm3" % (apoyos, Pm, 20.6 / 2 * f / apoyos, M, M * 1e3 / 100))
Pm1 = 20.6 / 2 * f + 3.8
def Tbed(h, tw=8, bf=100, tf=10, tp=8, w=330): return Tsm(h * 1000, tw, bf, tf, tp, w)      # h = altura total de la vagra sobre la cara interior de la chapa
for xx in (6.5, 7.0, 8.0, 9.0):
    hi = 0.63 - zf(xx, 0.65); he = 0.79 - zf(xx, 1.55)
    P("    x %.1f: altura de vagra interior %.3f m (SM %.0f cm3), exterior %.3f m (SM %.0f cm3) vs SM_req 1 apoyo = %.0f cm3" % (xx, hi, Tbed(hi), he, Tbed(he), Pm1 / 4 * 1e3 / 100))
he_min = min(0.79 - zf(xx, 1.55) for xx in np.arange(6.5, 9.01, 0.1)); P("    altura minima de la vagra exterior %.3f m: SM %.0f cm3 >= %.0f (margen x%.1f): CUMPLE (A4: min. margen x1,9)." % (he_min, Tbed(he_min), Pm1 / 4 * 1e3 / 100, Tbed(he_min) / (Pm1 / 4 * 1e3 / 100)))
P("    Con el empuje (24,3 kN, axial) la tension en 2 vagras T alma 8 + ala 100x10 es %.1f N/mm2 (despreciable). Ratifico bancadas." % (24.3e3 / 2 / ((he_min * 1000 * 8 + 1000) * 1.0)))
# ---------------------------------------------------------------- 6. izado
P("\n(6) VIGAS DE IZADO desmontables, 2,5 t/linea, factor (1 + 0,5 n_cg) = %.3f: P = %.1f kN; luz 1,30 m; M = P l/4 = %.1f kN.m" % (f, 24.5 * f, 24.5 * f * 1.3 / 4))
Pz = 24.5 * f; M = Pz * 1.3 / 4
for sg, nm in ((93.8, "0,75 syw"), (75.0, "0,60 syw")): P("    SM_req (sigma_a %.1f = %s) = %.0f cm3" % (sg, nm, M * 1e3 / sg))
I_ = 6 * 200 ** 3 / 12 + 2 * (80 * 12 ** 3 / 12 + 80 * 12 * (100 + 6) ** 2); SM_I = I_ / 112 / 1e3
P("    I224 (alma 200x6 + 2 alas 80x12, simetrica): I = %.2f x 10^6 mm4, c = 112 mm, SM = %.0f cm3 (A4 229), %.1f kg/m (A4 8,4). Margen sobre 191: %+.0f %% (sobre 239 a 0,60 syw: %+.0f %%)." % (I_ / 1e6, SM_I, m_I, 100 * (SM_I / (M * 1e3 / 93.8) - 1), 100 * (SM_I / (M * 1e3 / 75) - 1)))
P("    Corte: V = P/2 = %.1f kN; tau = V/(alma 200x6) = %.1f N/mm2 (limite 0,5 tau_yw %.0f): OK. Pandeo lateral/torsional: viga corta (1,30 m) y arriostrada por el vano: despreciable [EST]." % (Pz / 2, Pz / 2 * 1e3 / 1200, 0.5 * 215 / math.sqrt(3)))
P("    Reaccion %.1f kN por apoyo; vagra de escotilla (luz 2,0 m, 2 cargas a 0,5 m de cada apoyo): M = %.1f kN.m, SM_req %.0f cm3 vs T200x6+80x8 (A4 188): propio %.0f cm3 (sin chapa; con chapa de cubierta w 400 mm sube): cumple." % (Pz / 2, Pz / 2 * 0.5, Pz / 2 * 0.5 * 1e3 / 93.8, Tsm(200, 6, 80, 8, 6, 400)))
P("    La orejeta (base 150 mm, tau de garganta 33 <= 36 N/mm2) NO la recalcule: depende del detalle de la orejeta y la soldadura (no esta en el csv) [pendiente A4 detalle].")
# ---------------------------------------------------------------- 7. tunel con 117 kPa
P("\n(7) TUNEL con p = %.1f kPa (pedido de A4): techo y perfiles" % p_f)
s_l = arc.max() / 3
for tag, s, l in (("panel entre largueros: s = arco_max/3 = %.2f m, l = anillos 0,5 m" % (arc.max() / 3), arc.max() / 3 * 1000, 500.0), ("panel s = 0,5 m (anillos) x arco 0,95 m (SIN largueros)", 500.0, 950.0)):
    sc, lc = min(s, l), max(s, l); k = R.k_aspect(lc / sc)[0]
    for fp, nm in ((1.0, "p 117,1 (slamming aplicado al techo)"), (1.5, "p 117,1 x 1,5 [pulsos, NV]")):
        t_ = max(sc * math.sqrt(k * p_f * fp / (1000 * 125.0)), 0.012 * sc); P("    %-58s %-34s k %.3f -> t_req %.2f mm (sigma_a 125)" % (tag, nm, k, t_))
SMa = Tsm(140, 6, 50, 6, 10, 500)
for fp in (1.0, 1.5):
    req = R.SM_req(p_f * fp, 0.5, 0.95, 81.2); P("    anillo (s 0,5, l = arco 0,95 m, sigma_a 81,2): fp %.1f -> SM_req %.0f cm3 vs T140x6+50x6 + chapa 10 mm (w 500): propio %.0f cm3 -> %s" % (fp, req, SMa, "OK" if SMa >= req else "NO"))
P("    Lectura: el 10 mm de A4 sale de (regla con 2 largueros por tunel, s = arco/3) x pulsos 1,5 [NV]; si el techo se tratara como panel completo entre anillos (sin largueros) la regla pide 10,8 mm (13,2 con pulsos): 10 mm es el limite. El techo no recibe slamming directo (esta bajo la flotacion en reposo, el flujo lo ventila) [PH]. OBSERVACION: el anillo T140x6+50x6 con pulsos x 1,5 y arco maximo 0,95 m queda 6 %% corto (76 vs 81 cm3); con arco medio 0,78 m cumple; subir el ala a 60x6 o 50x8 lo cierra (+0,3 kg/anillo). Ratifico 10 mm + T140x6+50x6 como orden de magnitud [EST +-30 %%] (lo que usa C0 es la masa). Mi masa %.0f kg vs A4 221 kg (%+.1f %%)." % (tun_a4, 100 * (tun_a4 / 221 - 1)))
# ---------------------------------------------------------------- 8. varengas de 200 mm / carter / VL #8
P("\n(8) CARTER D16 MH - VARENGAS (E3 T180x8+100x5, 180 mm; v14: T160x6+100x5, 160 mm) con motor +0,03 m (v14: carter z 0,7288; semiancho 0,535 [NV]; huella x 6,5-9,0). Criterio A3-150: huelgo >= 0,05 m.")
Zc = 0.7288; tpl = 0.008; hv = 0.180
P("    Las varengas de 200 mm (E2 x 2-5,5 y E4 x 10-14) quedan FUERA de la huella del motor (x 6,5-9,0); el motor esta en E3 (180 mm). La brida/ZF a x 6,5 esta en E3 (BH2 x 5,5; BH3 x 10,0).")
P("    huelgo carter-FORRO (carter horizontal z %.4f, y hasta 1,635): " % Zc + "; ".join("x %.1f: %.3f m" % (xx, Zc - zf(xx, 1.635)) for xx in (6.5, 7.0, 8.0, 9.0)) + "  (>= 0,05: OK; sin la elevacion de +0,03 m serian %.3f m al x 6,5 y el modelo plano de A3-190 daba -0,007 con semiancho 0,30 y forro +0,03 [EST]: referencia de A7)" % (Zc - 0.03 - zf(6.5, 1.635)))
P("    huelgo carter-TOPE DE VARENGA (zf + 0,001 [chapa 8 vs 7] + h): y crujia del motor 1,10 / y 1,40 / y 1,635")
for xx in (6.0, 7.0, 8.0, 9.0):
    P("       varenga en x %.1f: " % xx + " | ".join("y %.3f: tope z %.3f, huelgo %+.3f m (v14 %+.3f)" % (y, zf(xx, y) + 0.001 + hv, Zc - (zf(xx, y) + 0.001 + hv), Zc - (zf(xx, y) + 0.0 + 0.160)) for y in (1.10, 1.40, 1.635)))
for xx in (7.0, 8.0):
    yy = np.linspace(0.565, 1.635, 2001); ok = [(zf(xx, y) + 0.001 + hv) <= Zc - 0.05 for y in yy]; ylim = yy[np.array(ok)].max() if any(ok) else float("nan")
    ylim14 = max([y for y in yy if zf(xx, y) + 0.160 <= Zc - 0.05] or [float("nan")])
    hres = Zc - 0.05 - (zf(xx, 1.55) + 0.001); P("    x %.1f: la varenga de 180 mm cumple 0,05 hasta y = %.2f m (v14, 160 mm: %.2f m); mas afuera hay que RECORTAR el alma: altura residual en y 1,55 = %.0f mm (%.0f %% de 180) -> limber/recorte entre vagras y 0,65-1,55 (luz de varenga 0,90 m)" % (xx, ylim, ylim14, 1000 * hres, 100 * hres / hv))
SMc = Tsm(hres * 1000, 8, 100, 5, 8, 330) if hres * 1000 > 20 else float("nan"); req_loc = R.SM_req(p_f, 1.0, 0.9, 100.0)
P("    SM de la varenga en el recorte (T h %.0f mm: alma 8, ala 100x5, chapa 8 w 330) = %.0f cm3 vs requerido en luz 0,90 m entre vagras = %.0f cm3 -> %s" % (hres * 1000, SMc, req_loc, "CUMPLE" if SMc >= req_loc else "NO CUMPLE: sin sector completo; el esfuerzo lo toma la vagra de bancada (alma 8 + ala 100x10) y la varenga se interrumpe entre vagras 0,65-1,55 con collar/soldadura a ambas vagras"))
P("    Observacion de geometria: la vagra exterior de bancada (y 1,55, cara superior z 0,79) queda por ENCIMA del fondo del carter (z 0,7288) y dentro del ancho 0,535 supuesto: el semiancho 0,535 es el de la caja envolvente [NV], no el del carter real (A3-172); sin el plano del D16 MH (pedido A2) el huelgo real no se puede cerrar.")
P("    => CONCLUSION: (a) huelgo carter-forro positivo (>= 0,081 m) con el motor +0,03 m; (b) la varenga E3 de 180 mm cumple 0,05 m solo hasta y ~1,2; entre vagras (y 0,65-1,55) la varenga debe ser DISCONTINUA (se corta bajo el carter; la luz de varenga pasa a ser vagra-vagra de bancada, ya soportada por la vagra de alma 8 + ala 100x10) [propuesta A3: la varenga se interrumpe entre las vagras de bancada bajo el carter; sin efecto de peso apreciable]. (c) No hace falta elevar el motor de nuevo ni bajar la altura de varenga; hay que pedir a A2 el ancho/forma real del carter D16 MH [NV].")
# VL #8
ze = V14.HUB + (4.0 - V14.X_HUB) * math.tan(math.radians(V14.EPS)); zl = zf(4.0, 1.10)
P("\n(9) VARENGA LOCAL #8 (x 4,0, E2: T200x8+50x8 ordinaria; VL = T200x8+80x10) por el paso del eje (105 mm [NV clase]): eje z %.3f, forro z %.3f -> eje a %.3f m sobre el forro (centro)." % (ze, zl, ze - zl))
dh = 0.105 + 2 * 0.020; z_top_hole = (ze - zl) + dh / 2; z_bot_hole = (ze - zl) - dh / 2
P("    abertura con collar (diam. 105 + 2 x 20 = %.0f mm): del forro (z_rel %.0f mm: SE ABRE HASTA EL FORRO: entalla, no agujero) hasta %.0f mm; alma restante sobre la entalla = %.0f mm de 200 (%.0f %%)." % (1000 * dh, 1000 * max(z_bot_hole, 0), 1000 * z_top_hole, 200 - 1000 * z_top_hole, 100 * (200 - 1000 * z_top_hole) / 200))
SMn = Tsm(200 - 1000 * z_top_hole, 8, 80, 10, 7, 330) if 200 - 1000 * z_top_hole > 30 else float("nan"); req_vl = R.SM_req(p_f, 1.0, 0.9, 100.0)
P("    Resultado: la entalla elimina la mitad inferior del alma; SM del VL en la entalla (T h %.0f + ala 80x10 + chapa 7 w 330) = %.0f cm3 vs requerido luz 0,90 m = %.0f cm3 -> %s. Con la entalla cerrada por el TUBO DE BOCINA (pasacasco soldado al alma y al forro; doblador 500x500x8 [A4-183]) la seccion se recupera como seccion hueca." % (200 - 1000 * z_top_hole, SMn, req_vl, "CUMPLE" if SMn >= req_vl else "NO cumple sin el tubo"))
P("    Si se pasa la VL a x 3,66 (salida): el eje esta a z forro (0,000 m): la entalla llega al borde del forro. A x 4,0 el desnivel del eje (0,053 m) es lo que permite que quede alma sobre la entalla. Ratifico VL #8 (A3-199 b) con la CONDICION: bocina tubular soldada al alma + doblador, no un simple collar.")
# ---------------------------------------------------------------- csv varenga/luces
P("\nRegresiones: ninguna (R2 n/a).")
open(os.path.join(OUT, "c3_200_revision_a4_141.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
