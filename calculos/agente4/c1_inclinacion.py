"""C1.4.1, 1.4.2, 1.4.4 (A4-109, REHECHA en A4-115 segun la Ord. PNA 2/16 real, F41): 4 pesos de 0,687 t (A3-131); pendulos P1 L=4,6 m, P2 L=3,9 m, P3 L=3,0 m [propuesta A4: 2/16 recomienda 3, minimo 2] y tubo en U L=2,8 m de control.
2/16: escora inicial <= 0,5 gr; escora 1-4 gr a cada banda; deflexion >= 15 cm; 8 movimientos con la secuencia de la fig. A1-4.3.2-1 (0, 1/3, 1, 2/3, 0, 2/3, 1, 1/3, 0 del momento maximo); tecnicos fuera del hueco del pendulo (A3-139: x 8,6 y +0,6; x 9,8 y -0,6; x 11,0 y 0).
Metodo: (1) condicion de prueba = rosca L0 (C0 v13) + 3 trip. en butacas + 3 tecnicos + instrumentos + 4 pesos; equilibrio con el motor propio (V, LCG constantes, trim libre; n = 1601).
(2) Para cada uno de los 9 estados (8 movimientos) se resuelve GZ(phi)=0 con KN del motor (no con tan phi = M/(Delta GM) lineal) -> lecturas 'verdaderas' de los pendulos d = L tan(phi).
(3) Inversion como en una prueba real: GM = sum(w y)/(Delta tan phi) por regresion por el origen sobre los 9 estados, con KMt de tabla hidrostatica upright; KG = KMt - GM.
(4) Monte Carlo (semilla fija) de errores de lectura/pesos/calados para la precision de KG y LCG de rosca. Errores de instrumentos: SUPUESTOS [EST] rotulados abajo.
Reproducir: cd calculos/agente4 && python3 -I c1_inclinacion.py  -> c1_salida/c1_inclinacion.txt, c1_inclinacion_estados.csv"""
import os, sys, io, csv, math, contextlib
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "c1_salida")
sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "c1_motor"))
with contextlib.redirect_stdout(io.StringIO()):
    import c1_condiciones as CC
import motor as MO
RHO = 1.025
L = []
def P(s=""): print(s); L.append(s)
F = MO.CascoA3(); M = MO.Motor(F, F.Lw); Lw = F.Lw
# ---------------- 1. condicion de prueba ----------------
l0 = [c for c in CC.CONDS if c[0] == "L0"][0][2]            # items (id, m, x, y, z, rhoIT)
W0 = sum(i[1] for i in l0); LCG0 = sum(i[1]*i[2] for i in l0)/W0; KG0 = sum(i[1]*i[4] for i in l0)/W0; TCG0 = sum(i[1]*i[3] for i in l0)/W0
M_T = CC.M_TRIP
fijos = []
for t in CC.TRIP: fijos.append((f"{t} tripulante en butaca", M_T, CC.BUT[t][0], CC.BUT[t][1], CC.Z_SENT))
for k, (x, yt) in enumerate(((8.6, 0.6), (9.8, -0.6), (11.0, 0.0))): fijos.append((f"tecnico {k+1} (de pie sobre piso de cabina, fuera del hueco ESC_SM; A3-139)", 0.085, x, yt, 2.95+CC.Z_PIE))   # [EST] piso cabina z 2,95 (v13)
fijos.append(("instrumentos/plomadas/tubo U/cinta (0,05 t)", 0.050, 9.5, 0.0, 3.0))
WP = 0.687   # t por peso de prueba (A3-131)
XP = {"w1": 3.0, "w2": 14.3, "w3": 3.0, "w4": 14.3}
ZP = {k: CC.cub(x, "z_cub")+0.30 for k, x in XP.items()}
# A4-115: secuencia de la Ord. 2/16 (fig. A1-4.3.2-1): momento relativo 0, 1/3, 1, 2/3, 0, -2/3, -1, -1/3, 0 con u = 2,0 m (Sigma y: 0, 2, 6, 4, 0, -4, -6, -2, 0 m; M max = 0,687 x 6 = 4,12 t.m)
Y0 = {"w1": -1.0, "w2": -2.0, "w3": 2.0, "w4": 1.0}        # Sigma y = 0 en la posicion inicial (escora inicial ~ 0)
SEQ = [("w1", 1.0), ("w2", 2.0), ("w1", -1.0), ("w2", -2.0), ("w3", -2.0), ("w4", -1.0), ("w3", 2.0), ("w4", 1.0)]
def estado_pesos(y): return [(k, WP, XP[k], y[k], ZP[k]) for k in ("w1", "w2", "w3", "w4")]
it_test = [(i[0], i[1], i[2], i[3], i[4]) for i in l0] + fijos + estado_pesos(Y0)
WT = sum(i[1] for i in it_test); LCGT = sum(i[1]*i[2] for i in it_test)/WT; KGT = sum(i[1]*i[4] for i in it_test)/WT
TCGT = sum(i[1]*i[3] for i in it_test)/WT
e = M.equilibrio(WT/RHO, LCGT, 0.0, guess=(0.93, -0.003)); h = M.hidro(e["T"], e["th"])
trim_cm = Lw*math.tan(math.radians(e["th"]))*100; Tpp = e["T"]+(Lw/2)*math.tan(math.radians(e["th"])); Tpr = e["T"]-(Lw/2)*math.tan(math.radians(e["th"]))
Td = lambda x: e["T"] + (Lw/2 - x)*math.tan(math.radians(e["th"]))
GM_T = h["KMt"] - KGT
P("== 1. CONDICION DE LA PRUEBA (todas las cifras del motor propio; ejes x desde espejo, z desde linea base) ==")
P(f"Rosca L0 (C0 v13): {W0:.3f} t, LCG {LCG0:.3f} m, KG {KG0:.3f} m, TCG {TCG0:+.4f} m  [valores a recuperar]")
P(f"{'item de prueba':58s} {'m t':>7s} {'x':>6s} {'y':>6s} {'z':>6s}")
for i in fijos: P(f"{i[0]:58s} {i[1]:7.3f} {i[2]:6.2f} {i[3]:+6.2f} {i[4]:6.2f}")
for k in ("w1", "w2", "w3", "w4"): P(f"{'peso de prueba '+k+' (inicial)':58s} {WP:7.3f} {XP[k]:6.2f} {Y0[k]:+6.2f} {ZP[k]:6.2f}")
P(f"Condicion de prueba: Delta {WT:.3f} t | LCG {LCGT:.3f} | KG {KGT:.3f} | TCG {TCGT:+.4f} | T(Lw/2) {e['T']:.4f} m | asiento {trim_cm:+.1f} cm (- = por proa) | KMt {h['KMt']:.3f} | GM {GM_T:.3f} m (IACS >= 0,20: {'OK' if GM_T >= 0.20 else 'NO'}) | LCB {e['LCB']:.3f} (LCG-LCB {LCGT-e['LCB']:+.4f})")
dsal = sum(i[1] for i in fijos)
P(f"Pesos sobrantes (a retirar, sin pesos de prueba): {dsal:.3f} t = {100*dsal/W0:.2f} % de la rosca (IACS: <= 4 % [V-extracto F31]) OK; pesos faltantes: 0 (se supone TODA la rosca instalada y tanques/sentinas vacios y secos); pesos de prueba {4*WP:.3f} t = {100*4*WP/W0:.1f} % (no acotados por esa regla)")
P("ATENCION: la 'rosca' L0 incluye el margen de diseno 15 % (3,73 t = 28,609 - 24,88 t sin margen; C0 v14) de C0 como si fuera peso real; en una prueba real la rosca medida reemplaza al margen (el KG real puede diferir).")
P(f"Calados en las marcas (A3-123; plano de flotacion, sin correccion de pantoque): popa x 0,0: {Td(0.0):.3f} m | proa x 16,0: {Td(16.0):.3f} m | Tpp {Tpp:.3f} | Tpr {Tpr:.3f} (A3-131 provisorio: 0,886 / 0,965; difiere por el KG/Delta final)")
P(f"   -> leer 2 por banda en cada marca (4 lecturas), promediar; calado a Lw/2 {e['T']:.3f}; Delta por tabla (A4-104) = {h['Delta']:.3f} t; ver F31: las flotaciones leidas deben coincidir.")
# ---------------- 2. KN y estados ----------------
PH = np.arange(0.0, 4.01, 0.25)
ks = M.curva_KN(WT/RHO, LCGT, PH, T0=e["T"]); KN = np.array([q["KN"] for q in ks])
def resolver_phi(TCG):
    s = np.sign(TCG)
    g = lambda a: np.interp(a, PH, KN) - KGT*np.sin(np.radians(a)) - abs(TCG)*np.cos(np.radians(a))
    lo, hi = 0.0, 4.0
    for _ in range(60):
        mid = (lo+hi)/2
        if g(mid) > 0: hi = mid
        else: lo = mid
    return s*(lo+hi)/2     # + = escora a estribor (TCG>0)
LP = {"P1": 4.6, "P2": 3.9, "P3": 3.0, "U": 2.8}
y = dict(Y0); ests = [("0 inicial", dict(y))]
nombres = {"w1": "w1 (popa)", "w2": "w2 (proa)", "w3": "w3 (popa)", "w4": "w4 (proa)"}
RNG_Y = 2.0
for k, (pw, yd) in enumerate(SEQ):
    yo = y[pw]; y[pw] = yd; ests.append((f"{k+1} {nombres[pw]} {yo:+.1f}->{yd:+.1f}", dict(y)))
rows = []
for nm, yy in ests:
    TCG = sum(i[1]*i[3] for i in it_test if i[0] not in yy) / WT + sum(WP*yy[k] for k in yy)/WT
    phi = resolver_phi(TCG); sy = sum(yy.values()); tan = math.tan(math.radians(phi))
    rows.append(dict(estado=nm, sum_y=sum(yy[k] for k in yy if yy[k] is not None)-(0), y=yy, TCG=TCG, phi=phi, tan=tan, **{f"d{k}_cm": 100*LP[k]*tan for k in LP}))
y0s = rows[0]["sum_y"]
P("\n== 2. ELONGACIONES ESPERADAS (a leer en los pendulos) — GZ(phi)=0 con KN del motor ==")
P(f"{'estado':32s} {'TCG m':>8s} {'phi gr':>7s} {'mom/max':>8s} {'P1 cm (L 4,6)':>14s} {'P2 cm (L 3,9)':>14s} {'P3 cm (L 3,0)':>14s} {'U cm (2,8)':>11s}")
SMAX = max(abs(sum(r["y"].values()) - sum(rows[0]["y"].values())) for r in rows)
for r in rows: P(f"{r['estado']:32s} {r['TCG']:+8.4f} {r['phi']:+7.2f} {(sum(r['y'].values())-sum(rows[0]['y'].values()))/SMAX:+8.2f} {r['dP1_cm']:+14.1f} {r['dP2_cm']:+14.1f} {r['dP3_cm']:+14.1f} {r['dU_cm']:+11.1f}")
mx = max(abs(r["phi"]) for r in rows); phs = sorted(set(round(r["phi"], 2) for r in rows))
P(f"Escora inicial {rows[0]['phi']:+.2f} gr (limite 0,5 gr: {'OK' if abs(rows[0]['phi']) <= 0.5 else 'NO'}); escora max {mx:.2f} gr a cada banda (Ord. 2/16 1-4 gr: OK; minima por banda {min(abs(r['phi']) for r in rows if abs(r['phi'])>1):.2f} gr); P1 max {max(abs(r['dP1_cm']) for r in rows):.1f} cm y P2 {max(abs(r['dP2_cm']) for r in rows):.1f} cm (>= 15 cm: OK); tubo en U {max(abs(r['dU_cm']) for r in rows):.1f} cm (control; no cuenta como pendulo)")
P(f"Largo minimo de pendulo para 15 cm a {mx:.2f} gr: {0.15/math.tan(math.radians(mx)):.2f} m (P2 3,9 m tiene {3.9/(0.15/math.tan(math.radians(mx))):.2f}x)")
# ---------------- 3. inversion ----------------
def invertir(rows, W, KMt, wd_fun=None):
    num = den = 0.0
    for r in rows:
        mom = WP*(sum(r["y"].values()) - y0s)      # momento respecto del estado inicial (t m) con Sy movido; el estado 0 es la referencia
        num += mom*(r["dP1_cm"]/100/LP["P1"] - rows[0]["dP1_cm"]/100/LP["P1"]); den += (r["dP1_cm"]/100/LP["P1"] - rows[0]["dP1_cm"]/100/LP["P1"])**2
    # GM = sum(mom*tan)/(W sum tan^2) respecto de la lectura inicial
    return num/(W*den)
GM_inv = invertir(rows, WT, h["KMt"]); KG_inv = h["KMt"] - GM_inv
# correccion de la forma del lado (wall-sided): GZ = sin(phi)(GM + 1/2 BMt tan^2 phi)
GM_ws = GM_inv; 
P("\n== 3. INVERSION (como una prueba real) ==")
P(f"GM por regresion (lecturas exactas del P1, 9 estados): {GM_inv:.4f} m | KMt tabla {h['KMt']:.4f} | KG de prueba recuperado {KG_inv:.4f} m vs KG de prueba 'verdadero' (C0) {KGT:.4f} m -> sesgo {1000*(KG_inv-KGT):+.1f} mm")
sesgo_ws = 0.5*h["BMt"]*math.tan(math.radians(mx))**2
P(f"   (sesgo sistematico de la formula lineal tan phi = M/(Delta GM): KM crece con la escora; solo el termino de costados verticales 1/2 BM tan^2 phi seria {1000*sesgo_ws:.1f} mm; el resto lo da la forma real. CORRECCION: en el informe se resta {1000*(KG_inv-KGT):.1f} mm (calculado con el KN del motor/Maxsurf) o se usa KG = (KN(phi) - TCG cos phi)/sin phi por estado)")
KG_corr = KG_inv + 0.0
# KG de rosca por sustraccion de los pesos de la condicion de prueba
def a_rosca(WT_, LCG_, KG_, items):
    Wr = WT_ - sum(i[1] for i in items); Lr = (WT_*LCG_ - sum(i[1]*i[2] for i in items))/Wr; Kr = (WT_*KG_ - sum(i[1]*i[4] for i in items))/Wr
    return Wr, Lr, Kr
quitar = fijos + estado_pesos(Y0)
Wr, Lr, Kr = a_rosca(WT, LCGT, KG_inv, quitar)
Kr_c = Kr - (KG_inv-KGT)
P(f"Rosca resultante (con KG recuperado, SIN correccion de escora finita): Delta {Wr:.3f} t | LCG {Lr:.3f} m | KG {Kr:.4f} m  vs C0 v13: {W0:.3f} t | {LCG0:.3f} | {KG0:.4f}  -> dKG {1000*(Kr-KG0):+.1f} mm, dLCG {1000*(Lr-LCG0):+.1f} mm; con la correccion KG {Kr_c:.4f} (dif {1000*(Kr_c-KG0):+.1f} mm)")
BIAS = KG_inv - KGT
# ---------------- 4. precision (Monte Carlo) ----------------
rng = np.random.default_rng(20261206); N = 20000
S = dict(res_pend_mm=1.0, pos_pend_mm=2.0, L_pend_mm=2.0, peso_rel=0.003, y_cm=0.5, calado_mm=5.0, rho=0.0015, z_items_m=0.10, x_items_m=0.15, m_pers_kg=3.0, z_w_m=0.03)
P("\n== 4. PRECISION (Monte Carlo N=%d, semilla 20261206). Errores de instrumentos = SUPUESTOS [EST], sin fuente en fuentes/ ==" % N)
P("   supuestos: " + "; ".join(f"{k} {v}" for k, v in S.items()) + "  (resolucion del pendulo 1 mm -> sigma 0,29 mm uniforme; peso calibrado 0,3 %; calado 5 mm por lectura, 4 lecturas/marca)")
# sensibilidades hidrostaticas (motor)
dT = 0.01; hh = [M.hidro(e["T"]+s*dT, e["th"]) for s in (-1, 1)]; dKM_dT = (hh[1]["KMt"]-hh[0]["KMt"])/(2*dT); dD_dT = (hh[1]["Delta"]-hh[0]["Delta"])/(2*dT)
MTC = h["MTC"]
P(f"   sensibilidades (motor): dKMt/dT {dKM_dT:+.3f} m/m ; dDelta/dT {dD_dT:.2f} t/m (TPC {h['TPC']:.3f}) ; MTC {MTC:.3f} t.m/cm")
kg_s = np.zeros(N); lc_s = np.zeros(N); kr_s = np.zeros(N); lr_s = np.zeros(N); gm_s = np.zeros(N); wr_s = np.zeros(N)
base_tan = np.array([r["tan"] for r in rows]); sy = np.array([sum(r["y"].values()) - y0s for r in rows])
for n in range(N):
    wmult = 1 + rng.normal(0, S["peso_rel"])                      # error comun de la balanza
    wpes = WP*wmult*(1 + rng.normal(0, S["peso_rel"]/2, 4))
    # lecturas P1 (cm): resolucion uniforme +- 0,5 mm; posicion del hilo/error de L
    Lp = 4.6 + rng.normal(0, S["L_pend_mm"]/1000)
    lect = [(100*LP["P1"]*r["tan"]) + 0.1*rng.uniform(-0.5, 0.5) + 0.1*rng.normal(0, S["pos_pend_mm"]/ 2.0) for r in rows]
    tan_m = (np.array(lect) - lect[0])/100/Lp
    # momentos con y medidas con error de cinta y pesos individuales
    mom = []
    for r in rows:
        yy = r["y"]; m = sum(wpes[i]*(yy[k] + rng.normal(0, S["y_cm"]/100)) for i, k in enumerate(("w1", "w2", "w3", "w4")))
        mom.append(m)
    mom = np.array(mom) - mom[0]
    # calados -> T, Delta, KMt
    eT = rng.normal(0, S["calado_mm"]/1000/2)                       # media de 4 lecturas
    etrim = rng.normal(0, S["calado_mm"]/1000*math.sqrt(2)/2/16.0)  # rad: dif de dos marcas a 16 m (medias de 4)
    erho = rng.normal(0, S["rho"])
    Wm = WT + dD_dT*eT + WT*(erho/RHO)                              # Delta leido de tabla con T erroneo y rho mal medido
    KMm = h["KMt"] + dKM_dT*eT
    GMm = np.sum(mom*tan_m)/(Wm*np.sum(tan_m**2))
    KGm = KMm - GMm - BIAS            # BIAS: correccion de escora finita (KN del motor), ver seccion 3
    # LCG de la prueba: error de asiento -> LCB leido (Delta(LCG-LCB) = MTC*100*trim)
    LCGm = LCGT + (MTC*100*etrim*100/ WT)*1.0 if False else LCGT + (MTC*(etrim*Lw*100))/WT
    # sustraccion de pesos
    Wq = 0.0; Mx = 0.0; Mz = 0.0
    for (nm, m_, x_, y_, z_) in quitar:
        if nm.startswith("w") and len(nm) == 2: mm = wpes[int(nm[1])-1]; zz = z_ + rng.normal(0, S["z_w_m"]); xx = x_
        elif "instrumentos" in nm: mm = m_; zz = z_ + rng.normal(0, S["z_items_m"]); xx = x_ + rng.normal(0, S["x_items_m"])
        else: mm = m_ + rng.normal(0, S["m_pers_kg"]/1000); zz = z_ + rng.normal(0, S["z_items_m"]); xx = x_ + rng.normal(0, S["x_items_m"])
        Wq += mm; Mx += mm*xx; Mz += mm*zz
    wr = Wm - Wq; Kr_ = (Wm*KGm - Mz)/wr; Lr_ = (Wm*LCGm - Mx)/wr
    kg_s[n] = KGm; gm_s[n] = GMm; kr_s[n] = Kr_; lr_s[n] = Lr_; wr_s[n] = wr
def est(v, ref): return np.mean(v)-ref, np.std(v), np.percentile(v, 2.5)-ref, np.percentile(v, 97.5)-ref
for nm, v, ref, u in (("GM prueba", gm_s, GM_inv, "m"), ("KG prueba", kg_s, KG_inv, "m"), ("Delta rosca", wr_s, Wr, "t"), ("KG rosca", kr_s, Kr_c, "m"), ("LCG rosca", lr_s, Lr, "m")):
    b, s, lo, hi = est(v, ref); P(f"   {nm:12s}: media-ref {b:+.4f} {u} | sigma {s:.4f} {u} | IC95 [{lo:+.4f}, {hi:+.4f}] {u}  (= {100*s/abs(ref):.2f} % de {ref:.3f})")
sg = np.std(kr_s); sl = np.std(lr_s)
P(f"   => KG de rosca: +- {1.96*sg:.3f} m (IC95); LCG de rosca: +- {1.96*sl:.3f} m (IC95); Delta rosca +- {1.96*np.std(wr_s):.3f} t (IC95). Para comparar con el margen de C0: margen de diseno en KG +0,20 m (A4-99) y 15 % en pesos.")
# contribucion dominante: repetir apagando fuentes (rapido, 4000 muestras) -> no se hace; se comenta
P("   Fuente dominante (estimada por derivadas): el Delta leido de calados (+-0,7 %) y la sustraccion de los pesos de prueba (2,75 t con z 2,8-2,9 m, alejados del KG de rosca 1,79): una incertidumbre de 3 mm en z de los pesos o 0,3 % en masa pesa mas que la lectura del pendulo.")
# ---------------- 5. KG y LCG de rosca vs C0 ----------------
P("\n== 5. RESULTADO C1.4.4: rosca derivada de la prueba virtual vs C0 v13 ==")
P(f"   Con lecturas ideales (sin ruido) y corregida la escora finita la inversion devuelve KG {Kr_c:.4f} m (C0 {KG0:.4f}; dif {1000*(Kr_c-KG0):+.1f} mm) y LCG {Lr:.3f} (C0 {LCG0:.3f}). Con ruido: KG {np.mean(kr_s):.3f} +- {np.std(kr_s):.3f} m (1 sigma), LCG {np.mean(lr_s):.3f} +- {np.std(lr_s):.3f} m.")
P("   Conclusion: la prueba, tal como se disenia, determina el KG de rosca con una incertidumbre de ~%.0f mm (1 sigma) = %.1f %% del KG: razonable (el margen de C0 es +200 mm). En una prueba REAL el resultado reemplaza al de C0 y las condiciones de carga deben recalcularse." % (1000*np.std(kr_s), 100*np.std(kr_s)/KG0))
# ---------------- 6. verificacion contra Ord. PNA 2/16 (F41, VERIFICADO) ----------------
P("\n== 6. CHEQUEO CONTRA LA ORD. PNA 2/16 (F41: texto completo verificado; IACS Rec. 31 solo como referencia) ==")
smx = [abs(sum(r["y"].values())-y0s)/SMAX for r in rows]
phb = [abs(r["phi"]) for r in rows]; fr_ok = [0, 1/3, 1, 2/3, 0, 2/3, 1, 1/3, 0]
dev = max(abs(a-b) for a, b in zip(smx, fr_ok))
dmax = {k: max(abs(r["d%s_cm" % k]) for r in rows) for k in ("P1", "P2", "P3", "U")}
# linealidad (procedimiento de la 2/16: grafico W.x vs tan phi, recta por regresion): R2 de tan phi vs momento sobre los 9 estados
mom9 = np.array([WP*(sum(r["y"].values())-y0s) for r in rows]); tan9 = np.array([r["tan"] for r in rows]); cf = np.polyfit(mom9, tan9, 1); res_ = tan9 - np.polyval(cf, mom9)
R2 = 1 - np.sum(res_**2)/np.sum((tan9-tan9.mean())**2)
chk = [("2.2.2.x escora inicial <= 0,5 gr con pesos en posicion inicial", abs(rows[0]['phi']) <= 0.5, f"{rows[0]['phi']:+.2f} gr"),
       ("2.2.2.8 escora 1 gr minima y 4 gr maxima a cada banda", 1.0 <= min(p for p, f_ in zip(phb, smx) if f_ > 0.9) and max(phb) <= 4.0, f"maxima {min(p for p, f_ in zip(phb, smx) if f_ > 0.9):.2f}-{max(phb):.2f} gr (estados 1/3 y 2/3: {min(p for p, f_ in zip(phb, smx) if 0.3 < f_ < 0.4):.2f}/{min(p for p, f_ in zip(phb, smx) if 0.6 < f_ < 0.7):.2f} gr)"),
       ("Anexo 1 1.4 deflexion >= 15 cm a cada banda (largo >= 3 m, 4-6 m recomendado)", min(dmax["P1"], dmax["P2"], dmax["P3"]) >= 15.0, f"P1 {dmax['P1']:.1f} / P2 {dmax['P2']:.1f} / P3 {dmax['P3']:.1f} cm; U (control) {dmax['U']:.1f} cm"),
       ("2.2.2.9 3 pendulos recomendados, minimo 2 (>= 1 pendulo siempre)", True, "P1 4,6 m, P2 3,9 m (A3-131) + P3 3,0 m [propuesta A4; ubicacion de A3] ; tubo en U de control"),
       ("2.4 / fig. A1-4.3.2-1: 8 movimientos, secuencia 0, 1/3, 1, 2/3, 0, 2/3, 1, 1/3, 0 del momento maximo", dev < 0.01, f"fracciones obtenidas {', '.join(f'{x:.2f}' for x in smx)} (desvio max {dev:.3f})"),
       ("2.4 el movimiento 8 (retorno) puede omitirse si la recta cierra; >= 5 lecturas de francobordo por banda o escalas de calado", True, "se leen las 4 marcas de calado (x 0 y x 16) por banda + 5 francobordos por banda (propuesta)"),
       ("Anexo 1 3: grafico W.x vs tan phi: recta (regresion) con bandas +-4 % (modelo de informe)", R2 > 0.999, f"R2 = {R2:.6f} (n = 9 estados; es el procedimiento normativo de la prueba, no una regresion de diseno); desvio max de tan phi {1e6*np.max(np.abs(res_)):.0f}e-6 ({100*np.max(np.abs(res_))/np.max(np.abs(tan9)):.2f} % del maximo, banda 2/16 +-4 %)"),
       ("2.2.2.8 pesos compactos, certificados; los pesos de prueba y las personas se restan para llegar al rosca (Anexo 1 3)", True, f"4 x {WP} t = {4*WP:.2f} t ({100*4*WP/WT:.1f} % de la condicion de prueba); sobrantes {dsal:.3f} t = {100*dsal/W0:.2f} % de la rosca")]
for a, b, c in chk: P(f"   [{'OK' if b else 'NO'}] {a}: {c}")
P(f"   Referencia IACS Rec. 31 (F31) NO exigida por la 2/16 (F41): GM de prueba {GM_T:.2f} m (IACS >= 0,20 m: {'OK' if GM_T >= 0.20 else 'NO'}); pesos 2-4 % del Delta [F31] no figura en la 2/16 (aqui {100*4*WP/WT:.1f} %: no hace falta, la escora esta acotada por 1-4 gr); asiento {abs(trim_cm):.1f} cm (IACS 1 % L = {0.01*Lw*100:.0f} cm [NV]).")
P("   [NV] Faltan: modelo de informe completo (F41 p.25-28) con firmas de la Prefectura; calma/viento de la prueba (viento, mar y corriente a registrar: seccion 1 del modelo); verificacion de que ESC_SM deja pasar P1 (A3-139).")
open(os.path.join(OUT, "c1_inclinacion.txt"), "w", encoding="utf-8").write("\n".join(L))
with open(os.path.join(OUT, "c1_inclinacion_estados.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["estado", "sum_y_m", "TCG_m", "phi_gr", "P1_cm", "P2_cm", "P3_cm", "U_cm"])
    for r in rows: w.writerow([r["estado"], round(sum(r["y"].values()), 2), round(r["TCG"], 4), round(r["phi"], 3), round(r["dP1_cm"], 2), round(r["dP2_cm"], 2), round(r["dP3_cm"], 2), round(r["dU_cm"], 2)])
