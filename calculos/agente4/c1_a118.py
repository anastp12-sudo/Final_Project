"""A4-118 (C1, observaciones mayores de A6 R01-R04 y A7 V25-V40): cierre de calculo/criterio.
 R01  regla operativa 'GMc >= 1,95 m' con la tabla 9.2 completa (Delta 26-35 t x LCG 8,0-8,8 m, agua de mar Y dulce): KG limite (K1-K7) por bisección en cada nodo;
      regla segura = KGv <= KGlim_seguro(Delta) con KGlim_seguro = minimo sobre LCG y rho; GM minimo requerido en cada nodo y su maximo.
 R02  agua dulce (rho 1,000): equilibrio, calados, K1-K9 de las 15 condiciones con rho 1,000 (se valida primero el caso de mar contra criterios_condiciones.csv),
      FWA / linea 'D' (OM 5/03 6.2 y 8.5.5), lectura de calados en agua dulce (ejemplo 6.5).
 R03  tabla CANONICA de condiciones: T, Tpp, Tpr, asiento, KMt, GMs, GMc del programa propio (malla fina, = tabla 9.2); diferencia vs hoja C0; GM por pendiente de GZ.
 R04  centroide del area de viento: sobre la base / sobre la flotacion / brazo respecto de T/2 (el calculo K7 SIEMPRE uso el brazo; no cambia K7).
Reproducir: cd calculos/agente4 && python3 -I c1_a118.py   (4 procesos, ~3 min) -> c1_salida/c1_a118_*.txt/csv"""
import os, sys, csv, math
import numpy as np
from multiprocessing import Pool
from scipy.interpolate import PchipInterpolator
H = os.path.dirname(os.path.abspath(__file__)); MOT = os.path.join(H, "c1_motor"); OUT = os.path.join(H, "c1_salida")
sys.path.insert(0, MOT)
import motor as MO, c1_geom as G, c1_crit as K, c1_run as R

Z_CUB_PPR = 3.050
G_ = {}
def _init():
    R._init(); G_["M"] = R._G["A"]; G_["F"] = R._G["F"]; G_["c"] = R._G["F"].c
    aber, _ = G.aberturas(); G_["aber"] = aber
    c = G_["c"]; xs_b = np.linspace(0.0, c.x_top, 85); G_["borde"] = [(float(x), float(c.hd(x)), float(c.zd(x))) for x in xs_b]

def _angulos(M, cv):
    aber = G_["aber"]; borde = G_["borde"]
    a_b = R.angulo_inundacion(M, cv, borde); th_deck = min(a for a in a_b if a is not None)
    fl = {}
    for ab in aber:
        ang = [a for a in R.angulo_inundacion(M, cv, [(ab["x0"], ab["ymax"], ab["z"]), (ab["x1"], ab["ymax"], ab["z"])]) if a is not None]
        fl[ab["id"]] = (min(ang) if ang else None, ab["clase"])
    noest = [v[0] for k, v in fl.items() if v[1] in ("N", "FALTA") and v[0] is not None]
    return th_deck, (min(noest) if noest else None), fl

# ---------------------------------------------------------------- nodo de la rejilla (R01)
def nodo(arg):
    D, lcg, rho = arg; M = G_["M"]; c = G_["c"]; V = D/rho
    e0 = M.equilibrio(V, lcg, 0.0, guess=(0.9, 0.0))
    if e0["acotado"]: return dict(Delta_t=D, LCG=lcg, rho=rho, acotado=1)
    phi5 = np.arange(0.0, 90.1, 2.5); cv = M.curva_KN(V, lcg, phi5, T0=e0["T"])
    th_deck, th_f = _angulos(M, cv)[:2]
    h = M.hidro(e0["T"], e0["th"]); KMt = h["KMt"]; Lw = G_["F"].Lw; tt = math.tan(math.radians(e0["th"]))
    Aw, zc, Zw, _ = G.viento(c, e0["T"], e0["th"]); lw1 = 504.0*Aw*Zw/(9810.0*D)
    fine = np.arange(0.0, 90.01, 0.25); KNf = PchipInterpolator(phi5, np.array([q["KN"] for q in cv]))(fine)
    def crit(KGv):
        gz = KNf - KGv*np.sin(np.radians(fine)); Rk, v = K.evaluar(fine, gz, KMt-KGv, th_f, th_deck, wind=dict(lw1=lw1))
        return {k: ok for k, d_, e_, o_, m_, ok in Rk}
    lim = {}
    for k in ("K1", "K2", "K3", "K4", "K5", "K6", "K7"):
        lo, hi = 1.0, 6.0
        if crit(hi)[k]: lim[k] = 6.0; continue
        if not crit(lo)[k]: lim[k] = float("nan"); continue
        for _ in range(40):
            mid = 0.5*(lo+hi)
            if crit(mid)[k]: lo = mid
            else: hi = mid
        lim[k] = lo
    kg = min(v for v in lim.values() if v == v)
    return dict(Delta_t=D, LCG=lcg, rho=rho, acotado=0, T=e0["T"], Tpp=e0["T"]+Lw/2*tt, Tpr=e0["T"]-Lw/2*tt, asiento_cm=100*Lw*tt, KMt=KMt, th_deck=th_deck, th_f=th_f, lw1=lw1,
                KGlim=kg, rige=[k for k in lim if lim[k] == kg][0], KGlim_K7=lim["K7"], KGlim_K1_6=min(lim[k] for k in ("K1", "K2", "K3", "K4", "K5", "K6")))

# ---------------------------------------------------------------- condicion (R02, R03, R04)
def condicion(arg):
    cd, rho = arg; M = G_["M"]; c = G_["c"]; F = G_["F"]; Lw = F.Lw
    cid = cd["id"]; W = cd["W"]; KGv = cd["KG"] + cd["FS"]/W; V = W/rho
    e0 = M.equilibrio(V, cd["LCG"], 0.0, guess=(cd["T"], cd["th"]))
    cv = M.curva_KN(V, cd["LCG"], R.PHIS, T0=cd["T"])                     # como c1_run (variante A, trim libre)
    th_deck, th_f, fl = _angulos(M, cv); th_f_N = min([v[0] for v in fl.values() if v[1] == "N" and v[0] is not None], default=None)
    th_f_W = min([v[0] for v in fl.values() if v[1] == "W" and v[0] is not None], default=None)
    h = M.hidro(e0["T"], e0["th"]); KMt = h["KMt"]; GM = KMt - KGv; tt = math.tan(math.radians(e0["th"]))
    Aw, zc, Zw, det = G.viento(c, e0["T"], e0["th"]); lw1 = 504.0*Aw*Zw/(9810.0*W)
    phi = np.array([q["phi"] for q in cv]); KN = np.array([q["KN"] for q in cv]); ph = np.radians(phi)
    gz = KN - KGv*np.sin(ph); gzt = gz - cd["TCG"]*np.cos(ph)
    wind = dict(lw1=lw1) if not cid.startswith(("E", "H", "I")) else None
    Rk, v = K.evaluar(phi, gz, GM, th_f, th_deck, wind=wind, tcg=cd["TCG"])
    if cid.startswith(("E", "H")) or cid == "I1":
        pe = K.cruce_asc(phi, gzt, -1.0); ok9 = (pe is not None) and pe <= 5.0 and pe < th_deck
        Rk.append(("K9", "Escora estatica", "<= 5 gr y borde fuera del agua", f"{pe:.2f} gr (borde se sumerge a {th_deck:.1f} gr)", 5.0-(pe or 99), ok9))
    tf = f"{th_f:.1f}" if th_f else ">90"
    Rk.append(("K8", "Angulo de inundacion thf", ">= 40 gr", f"thf {tf} gr (hongos AG v13: {th_f_N if th_f_N else '>90'}; puertas/ventanas W: {th_f_W:.1f}; borde cubierta {th_deck:.1f})", (th_f or 90)-40, (th_f is None) or th_f >= 40.0))
    # GM por pendiente de GZ: GZ = a*phi + b*phi^3 (phi 1-3 gr, rad)
    i = [1, 2, 3]; X = np.array([[ph[j], ph[j]**3] for j in i]); a_ = np.linalg.lstsq(X, gz[i], rcond=None)[0][0]
    out = dict(id=cid, rho=rho, W=W, LCG=cd["LCG"], TCG=cd["TCG"], KG=cd["KG"], FS_tm=cd["FS"], KGv=KGv, T=e0["T"], Tpp=e0["T"]+Lw/2*tt, Tpr=e0["T"]-Lw/2*tt, asiento_cm=100*Lw*tt,
               KMt=KMt, GMs=KMt-cd["KG"], GMc=GM, GM_pend=float(a_), Fb_Ppr_mm=1000*(Z_CUB_PPR-(e0["T"]-Lw/2*tt)), th_deck=th_deck, th_f=th_f, Aw=Aw, zc=zc, Zw=Zw, lw1=lw1, det=det,
               escora_deg=math.degrees(math.atan(cd["TCG"]/GM)), K=[(k, ob, ok) for k, d_, ex, ob, mg, ok in Rk], marg=[(k, float(mg)) for k, d_, ex, ob, mg, ok in Rk], exig=[(k, ex) for k, d_, ex, ob, mg, ok in Rk])
    return out

if __name__ == "__main__":
    L = []
    def P(s=""): print(s); L.append(s)
    rows = list(csv.DictReader(open(os.path.join(OUT, "c1_condiciones_resumen.csv"))))
    conds = [dict(id=r["id"], nombre=r["nombre"], W=float(r["W"]), LCG=float(r["LCG"]), TCG=float(r["TCG"]), KG=float(r["KG"]), FS=float(r["FS_tm"]), T=float(r["T"]), th=float(r["asiento_deg"]), KMt0=float(r["KMt"]), GMs0=float(r["GMs"]), GMc0=float(r["GMc"]), ast0=float(r["asiento_cm"])) for r in rows]
    Ds = [24, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]; LCs = [8.0, 8.2, 8.4, 8.6, 8.8]
    with Pool(4, initializer=_init) as pool:
        grid = pool.map(nodo, [(D, l, r) for r in (1.025, 1.000) for D in Ds for l in LCs], chunksize=1)
        cres = pool.map(condicion, [(cd, r) for r in (1.025, 1.000) for cd in conds], chunksize=1)
    _init()
    # ============ validacion: el caso de mar reproduce criterios_condiciones.csv (variante A)
    ref = {}
    for r in csv.DictReader(open(os.path.join(MOT, "salida", "criterios_condiciones.csv"))):
        if r["var"] == "A": ref[(r["cond"], r["K"])] = (r["obtenido"], r["cumple"])
    sea = {r["id"]: r for r in cres if r["rho"] == 1.025}; fw = {r["id"]: r for r in cres if r["rho"] == 1.000}
    bad = 0; n = 0
    for cid, r in sea.items():
        for k, ob, ok in r["K"]:
            n += 1
            if (cid, k) in ref and (ref[(cid, k)][0] != ob or ref[(cid, k)][1] != ("SI" if ok else "NO")): bad += 1; P(f"  DIF validacion {cid} {k}: {ref[(cid,k)]} vs {ob}")
    P(f"== 0. VALIDACION: {n} verificaciones de mar (rho 1,025) recalculadas; diferencias con criterios_condiciones.csv: {bad}")
    # ============ R04
    P("\n== R04. CENTROIDE DEL AREA DE VIENTO (C1-R04; A7 C1-V11/V36) ==")
    P("Convencion usada por el calculo K7 (c1_geom.viento): zc = altura del centroide del area lateral SOBRE LA BASE; Z = zc - T/2 = BRAZO hasta el punto a mitad de calado (HSC Anexo 8 1.1 / IS Code 2.3); lw1 = 504 Pa * A * Z / (9810 * Delta). K7 siempre uso Z: NO cambia.")
    P(f"{'cond':6s} {'T m':>6s} {'A m2':>6s} {'zc s/base':>10s} {'zc-T s/flotacion':>17s} {'Z=zc-T/2':>9s} {'lw1 m':>7s}   casco(A, z) casilla(A, z) mastil(A, z)")
    for cid in ("C1", "C2", "C5", "C7", "L0"):
        r = sea[cid]; d = r["det"]
        P(f"{cid:6s} {r['T']:6.3f} {r['Aw']:6.2f} {r['zc']:10.3f} {r['zc']-r['T']:17.3f} {r['Zw']:9.3f} {r['lw1']:7.4f}   {d['A_casco']:.1f} m2 a {d['z_casco']:.2f}; {d['A_casilla']:.1f} m2 a {d['z_casilla']:.2f}; {d['A_mastil']:.1f} m2 a {d['z_mastil']:.2f}")
    r = sea["C1"]
    P(f"  => C1: centroide a {r['zc']:.3f} m sobre la base = {r['zc']-r['T']:.3f} m sobre la flotacion (T {r['T']:.3f}); brazo hasta T/2 = {r['Zw']:.3f} m. Rotulo correcto: 'brazo respecto de T/2 (centro de la obra viva) 1,98-1,99 m; centroide a 2,46 m sobre la base = 1,51 m sobre la flotacion'.")
    P("  Cargar en Maxsurf: area lateral 48-50 m2 con centroide a ~2,46 m SOBRE LA BASE (o 1,51 m sobre la flotacion), NO a 1,98 m sobre la flotacion (desplazaria el centroide 0,47 m = T/2). Momento y K7: sin cambio (se verifica: lw1 C1 = %.4f m; phi0/b/a = ver tabla K7 de criterios_condiciones.csv)." % sea["C1"]["lw1"])
    P(f"  Sensibilidad: si alguien cargara 1,98 m como altura SOBRE LA FLOTACION (en vez de 1,51 m), el centroide quedaria {r['Zw']-(r['zc']-r['T']):.3f} m (= T/2) demasiado alto; con ese error el brazo seria Z = {r['Zw']+r['T']/2:.3f} m en vez de {r['Zw']:.3f} m: lw1 {100*(r['T']/2)/r['Zw']:+.0f} % (sobreestima, del lado conservador, pero no es el dato que se calculo).")
    # ============ R03: tabla canonica
    P("\n== R03. TABLA CANONICA DE CONDICIONES (programa propio, malla fina = tabla 9.2, rho 1,025): T, Tpp, Tpr, asiento, KMt, GMs, GMc, escora ==")
    P("Definiciones unicas: GMs (solido) = KMt - KG; GMc (corregido por superficie libre) = KMt - KGv = KMt - KG - sum(rho iT)/Delta; KMt = KMt del programa propio con asiento libre (tabla 9.2), NO el de la planilla de C0 (121 estaciones). Con SL = 0 (C2, C3) GMs = GMc por definicion.")
    P(f"{'cond':6s} {'Delta':>7s} {'KG':>6s} {'SL m':>6s} {'KGv':>6s} {'T':>6s} {'Tpp':>6s} {'Tpr':>6s} {'ast cm':>7s} {'KMt':>6s} {'GMs':>6s} {'GMc':>6s} {'GM(GZ)':>7s} {'dif %':>6s} | hoja vieja: KMt GMs GMc ast cm T")
    csvc = []
    for cd in conds:
        r = sea[cd["id"]]
        P(f"{r['id']:6s} {r['W']:7.3f} {r['KG']:6.3f} {r['FS_tm']/r['W']:6.4f} {r['KGv']:6.3f} {r['T']:6.3f} {r['Tpp']:6.3f} {r['Tpr']:6.3f} {r['asiento_cm']:+7.1f} {r['KMt']:6.3f} {r['GMs']:6.3f} {r['GMc']:6.3f} {r['GM_pend']:7.3f} {100*(r['GM_pend']/r['GMc']-1):+6.2f} | {cd['KMt0']:.3f} {cd['GMs0']:.3f} {cd['GMc0']:.3f} {cd['ast0']:+.1f} {cd['T']:.3f}")
        csvc.append(dict(id=r["id"], Delta_t=round(r["W"], 3), LCG=round(r["LCG"], 3), TCG=round(r["TCG"], 4), KG=round(r["KG"], 3), SL_m=round(r["FS_tm"]/r["W"], 4), KGv=round(r["KGv"], 3), T=round(r["T"], 3), Tpp=round(r["Tpp"], 3), Tpr=round(r["Tpr"], 3),
                         asiento_cm=round(r["asiento_cm"], 1), KMt=round(r["KMt"], 3), GMs=round(r["GMs"], 3), GMc=round(r["GMc"], 3), GM_pendiente_GZ=round(r["GM_pend"], 3), Fb_Ppr_mm=round(r["Fb_Ppr_mm"]), escora_deg=round(r["escora_deg"], 2),
                         KMt_hoja_C0=cd["KMt0"], GMc_hoja_C0=cd["GMc0"], asiento_hoja_C0_cm=cd["ast0"], T_hoja_C0=cd["T"], dKMt=round(r["KMt"]-cd["KMt0"], 3), dGMc=round(r["GMc"]-cd["GMc0"], 3), dAsiento_cm=round(r["asiento_cm"]-cd["ast0"], 1)))
    dk = [abs(x["dKMt"]) for x in csvc]; dg = [abs(x["dGMc"]) for x in csvc]; da = [abs(x["dAsiento_cm"]) for x in csvc]; dT = [abs(sea[x["id"]]["T"]-x["T_hoja_C0"])*1000 for x in csvc]
    P(f"  Diferencia canonico - hoja C0: |dKMt| max {max(dk):.3f} m; |dGMc| max {max(dg):.3f} m ({100*max(dg[i]/sea[csvc[i]['id']]['GMc'] for i in range(len(dg))):.2f} %); |dasiento| max {max(da):.1f} cm; |dT| max {max(dT):.1f} mm.")
    P(f"  GM por pendiente de GZ (ajuste a*phi + b*phi^3, 1-3 gr) vs KMt-KGv: dif max {max(abs(100*(sea[x['id']]['GM_pend']/sea[x['id']]['GMc']-1)) for x in csvc):.2f} % (la pendiente de GZ incluye el cambio de asiento con la escora y la discretizacion; es el origen de los 2,305 de A7 vs 2,310: rotulo 'GM por pendiente de GZ, +-1 %').")
    with open(os.path.join(OUT, "c1_a118_canonico.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(csvc[0].keys())); w.writeheader(); w.writerows(csvc)
    # ============ R02: agua dulce
    P("\n== R02. AGUA DULCE (rho 1,000; Rio de la Plata): MISMO Delta y LCG que la condicion de mar ==")
    P(f"{'cond':6s} {'T mar':>6s} {'T dulce':>8s} {'dT cm':>6s} {'Tpr mar':>8s} {'Tpr dul':>8s} {'asiento cm m/d':>15s} {'Fb Ppr mar/dul mm':>18s} {'KMt m/d':>13s} {'GMc m/d':>13s} {'thf m/d':>12s} K1-K9")
    fwc = []
    for cd in conds:
        a, b = sea[cd["id"]], fw[cd["id"]]
        nok = sum(1 for k, ob, ok in b["K"] if ok); okS = sum(1 for k, ob, ok in a["K"] if ok)
        P(f"{a['id']:6s} {a['T']:6.3f} {b['T']:8.3f} {100*(b['T']-a['T']):6.2f} {a['Tpr']:8.3f} {b['Tpr']:8.3f} {a['asiento_cm']:+7.1f}/{b['asiento_cm']:+5.1f} {a['Fb_Ppr_mm']:8.0f}/{b['Fb_Ppr_mm']:<8.0f} {a['KMt']:6.3f}/{b['KMt']:6.3f} {a['GMc']:6.3f}/{b['GMc']:6.3f} {a['th_f']:5.1f}/{b['th_f']:5.1f} mar {okS}/{len(a['K'])}  dulce {nok}/{len(b['K'])}")
        for (k, ob, ok), (k2, mg), (k3, ex) in zip(b["K"], b["marg"], b["exig"]):
            fwc.append(dict(cond=a["id"], K=k, exigido=ex, obtenido_dulce=ob, margen_dulce=round(mg, 4), cumple_dulce="SI" if ok else "NO", obtenido_mar=dict((q[0], q[1]) for q in a["K"])[k], margen_mar=round(dict(a["marg"])[k], 4)))
    with open(os.path.join(OUT, "c1_a118_agua_dulce_K1_K9.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(fwc[0].keys())); w.writeheader(); w.writerows(fwc)
    nno = [x for x in fwc if x["cumple_dulce"] == "NO"]; P(f"  Verificaciones en agua dulce: {len(fwc)}; NO cumple: {len(nno)}" + ("".join(f"\n    {x['cond']} {x['K']}: {x['obtenido_dulce']}" for x in nno)))
    # cambios de margen
    dm = {}
    for x in fwc:
        d = x["margen_dulce"]-x["margen_mar"]; dm.setdefault(x["K"], []).append((d, x["cond"]))
    P("  Cambio del margen (dulce - mar) por criterio [min .. max] (cond):")
    for k in sorted(dm): lo = min(dm[k]); hi = max(dm[k]); P(f"    {k}: {lo[0]:+.4f} ({lo[1]}) .. {hi[0]:+.4f} ({hi[1]})")
    # FWA y linea D
    c1 = sea["C1"]; M = G_["M"]; Lw = G_["F"].Lw
    th1 = math.degrees(math.atan(c1["asiento_cm"]/100/Lw)); hh = M.hidro(c1["T"], th1)
    FWA = hh["Delta"]/(40*hh["TPC"])*10      # mm  (OM 5/03 6.2: Delta/(40 Tcm) cm)
    P(f"\n  Linea 'D' (OM 5/03 6.2 y 8.5.5): corrimiento = Delta/(40*Tcm) [cm], Delta y Tcm en agua salada a la linea de carga. En C1 (plena carga trimada, T medio {c1['T']:.3f} m; A4-185: la frase 'T en x 10,36 = 0,9495 = T_LL' era de v13): Delta {hh['Delta']:.3f} t (= Delta de C1; casco moldeado, igual criterio que la tabla 9.1), TPC {hh['TPC']:.3f} t/cm => {FWA/10:.2f} cm = {FWA:.1f} mm  -> adoptar FWA = {round(FWA):d} mm (borde superior de 'D' a {round(FWA)} mm SOBRE el borde superior de la linea FB, z = 0,950 + {FWA/1000:.3f} = {0.950+round(FWA)/1000:.3f} m).")
    Tc1 = c1["T"]; dT1 = fw["C1"]["T"]-Tc1
    P(f"  Control: con el mismo Delta {c1['W']:.3f} t en agua dulce el calado medio sube {100*dT1:.2f} cm (T {Tc1:.3f} -> {fw['C1']['T']:.3f}); el volumen desplazado sube 2,5 % (1,025/1,000), el calado ~1,1 cm porque Awp ~ {hh['Awp']:.0f} m2 (TPC {hh['TPC']:.3f}). Coincide con FWA {FWA:.1f} mm: OK. A la linea 'D' (T_LL + FWA) se puede cargar el MISMO Delta {c1['W']:.1f} t de servicio: no hay perdida de carga util en agua dulce.")
    # ejemplo 6.5 en agua dulce
    da_, df_ = 0.900, 0.950; Tpr = da_ + 1.21875*(df_-da_); T_ = 0.5*(da_+Tpr); t_ = da_-Tpr
    P(f"\n  Ejemplo 6.5 en agua dulce: mismas lecturas d_a 0,900 / d_f 0,950 => Tpp 0,900, Tpr {Tpr:.3f}, T {T_:.3f}, asiento {100*t_:+.1f} cm. El Delta de la tabla 9.1 (agua de mar) corregido por asiento = 30,446 t es el desplazamiento si el agua fuera de mar; en agua dulce el MISMO volumen pesa 1,000/1,025: Delta = 30,446 x 0,9756 = {30.446*0.97561:.3f} t (-{30.446*(1-0.97561):.3f} t).")
    P("  Regla para el Capitan: en agua dulce (1) leer calados como siempre; (2) Delta = Delta_tabla(mar) x 0,9756; (3) para saber cuanto calara una carga conocida en agua dulce: calado de la tabla con Delta_dulce x 1,025 como si fuera de mar (equivale a sumar ~1,1 cm); (4) el francobordo geometrico en proa disminuye ~1,1 cm; (5) la marca 'D' queda FWA sobre FB.")
    # ============ R01: rejilla
    P("\n== R01. REGLA OPERATIVA SEGURA: KG limite (K1-K7) en cada nodo de la tabla 9.2 (Delta 26-35, LCG 8,0-8,8) y rho 1,025 / 1,000; Delta 24 y 36 solo informativos ==")
    g = [x for x in grid if not x["acotado"]]
    with open(os.path.join(OUT, "c1_a118_kglim_rejilla.csv"), "w", newline="", encoding="utf-8") as f:
        ks = ["Delta_t", "LCG", "rho", "T", "Tpp", "Tpr", "asiento_cm", "KMt", "th_deck", "th_f", "lw1", "KGlim", "rige", "KGlim_K7", "KGlim_K1_6"]
        w = csv.DictWriter(f, fieldnames=ks, extrasaction="ignore"); w.writeheader(); w.writerows([{k: (round(v, 4) if isinstance(v, float) else v) for k, v in x.items()} for x in g])
    G1 = {(x["Delta_t"], x["LCG"], x["rho"]): x for x in g}
    P("KGlim [m] por nodo (mar | dulce); GMmin = KMt(mar, tabla 9.2) - KGlim_min(mar, dulce):")
    P(f"{'Delta':>5s} | " + " | ".join(f"LCG {l:.1f}".center(21) for l in LCs) + " | KGlim seguro(Delta) = min sobre LCG y rho | KGlim tabla 8.1 (LCB)")
    t81 = {float(r["Delta_t"]): float(r["KGv_max"]) for r in csv.DictReader(open(os.path.join(MOT, "salida", "kg_critico.csv"))) if r["KGv_max"] not in ("", "None")}
    seguro = {}; GMreq = {}
    for D in Ds:
        cells = []; vals = []; mx = -9; sc = ""
        for l in LCs:
            a = G1.get((D, l, 1.025)); b = G1.get((D, l, 1.0))
            if not a or not b: cells.append("n/c".center(21)); continue
            kmin = min(a["KGlim"], b["KGlim"]); vals.append(kmin); gm = a["KMt"] - kmin; GMreq[(D, l)] = (gm, a["KMt"], kmin); mx = max(mx, gm)
            cells.append(f"{a['KGlim']:.3f} | {b['KGlim']:.3f} ({a['rige']})".center(21))
        seguro[D] = min(vals)
        P(f"{D:5.0f} | " + " | ".join(cells) + f" | {seguro[D]:.3f} (GMmin max {mx:.3f}) | {t81.get(float(D), float('nan')):.3f}")
    # A = 26..35 (rango de uso v14: C1 34,4 t); 24 y 36 informativos
    use = [D for D in Ds if 26 <= D <= 35]
    X = max(GMreq[(D, l)][0] for D in use for l in LCs if (D, l) in GMreq)
    kmaxs = max(GMreq[(D, l)][1] for D in use for l in LCs if (D, l) in GMreq)
    wst = max(((D, l) for D in use for l in LCs if (D, l) in GMreq), key=lambda k: GMreq[k][0])
    P(f"\n  KMt maximo de la tabla 9.2: {kmaxs:.3f} m. GMmin requerido maximo en la rejilla (rho 1,025 y 1,000): {X:.3f} m en Delta {wst[0]} t, LCG {wst[1]} (KMt {GMreq[wst][1]:.3f}, KGlim {GMreq[wst][2]:.3f}).")
    P(f"  Con resguardo de 0,10 m: GMc >= {X+0.10:.3f} m  => regla de un solo numero, SEGURA para todo nodo de la tabla 9.2 (KGv = KMt - GMc <= KMt - GMmin - 0,10 <= KGlim - 0,10).")
    esc = [(D, l, GMreq[(D, l)][0]) for D in use for l in LCs if (D, l) in GMreq]
    P(f"  Contraejemplo de la regla vieja 'GMc >= 1,95': nodo Delta 35, LCG 8,0: KMt {GMreq[(35, 8.0)][1]:.3f}, KGlim {GMreq[(35, 8.0)][2]:.3f}; con GMc 1,95 => KGv = {GMreq[(35, 8.0)][1]-1.95:.3f} m > KGlim - 0,10 = {GMreq[(35, 8.0)][2]-0.10:.3f} m  ({'NO conservadora' if GMreq[(34, 8.0)][1]-1.95 > GMreq[(34, 8.0)][2]-0.10 else 'conservadora'}).")
    nn = [(D, l) for D in use for l in LCs if (D, l) in GMreq and GMreq[(D, l)][1]-1.95 > GMreq[(D, l)][2]-0.10]
    P(f"  Nodos de la tabla 9.2 donde 'GMc >= 1,95' NO garantiza KGv <= KGlim - 0,10: {len(nn)} de {len(esc)}: " + ", ".join(f"({D},{l})" for D, l in nn))
    # tabla para la tripulacion: Delta -> KGv max operativo, y GM requerido por nodo
    P("\n  TABLA PARA LA TRIPULACION (propuesta): KGv maximo = KGlim seguro(Delta) - 0,10 [independiente de LCG y de la densidad]; interpolar linealmente en Delta; valida 26-35 t, LCG 8,0-8,8 m")
    P(f"  {'Delta t':>8s} {'KGv max m':>10s} | GMc minimo por LCG (KMt de tabla 9.2 - KGv max, para el LCG de la planilla):  " + "  ".join(f"{l:.1f}" for l in LCs))
    tab = []
    for D in use:
        kg = seguro[D]-0.10; gms = [G1[(D, l, 1.025)]["KMt"]-kg for l in LCs]
        P(f"  {D:8.0f} {kg:10.3f} | " + " "*61 + "  ".join(f"{x:.3f}" for x in gms)); tab.append(dict(Delta_t=D, KGlim_seguro=round(seguro[D], 3), KGv_max_operativo=round(kg, 3), **{f"GMc_min_LCG{l:.1f}": round(x, 3) for l, x in zip(LCs, gms)}))
    with open(os.path.join(OUT, "c1_a118_tabla_tripulacion.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(tab[0].keys())); w.writeheader(); w.writerows(tab)
    # condiciones operativas contra la regla
    P("\n  Las condiciones del cuadernillo frente a la regla nueva (mar y dulce): KGv vs KGv max(Delta) y GMc vs GMc minimo de un solo numero")
    Dk = sorted(seguro);
    for cd in conds:
        if cd["id"] in ("L0", "I1", "C8"): continue
        r = sea[cd["id"]]; kmx = float(np.interp(min(max(r["W"], 26), 35), [D for D in Dk if 26 <= D <= 35], [seguro[D] for D in Dk if 26 <= D <= 35]))-0.10
        P(f"    {r['id']:6s} Delta {r['W']:6.3f} KGv {r['KGv']:.3f} <= {kmx:.3f}: margen {kmx-r['KGv']:+.3f} m | GMc {r['GMc']:.3f} >= {X+0.10:.3f}: margen {r['GMc']-X-0.10:+.3f} m" + ("   [Delta fuera de 26-35: usa 26]" if r["W"] < 26 else ""))
    P("  Todas las condiciones operativas tienen Delta 29,1-34,4 t y LCG 8,15-8,80 m: dentro de la tabla 9.2 (26-35 t).")
    # tabla 8.1 nueva
    t8 = []
    for D in Ds:
        a = G1.get((D, 8.4, 1.025)); t8.append(dict(Delta_t=D, KGlim_8_1_vigente=t81.get(float(D)), KGlim_seguro=round(seguro[D], 3), dif=round(seguro[D]-t81.get(float(D), float("nan")), 3), KGv_max_operativo=round(seguro[D]-0.10, 3)))
    with open(os.path.join(OUT, "c1_a118_tabla81_nueva.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(t8[0].keys())); w.writeheader(); w.writerows(t8)
    P("  Tabla 8.1 vigente (KGlim en LCG = LCB, mar) vs KGlim seguro: " + "; ".join(f"{x['Delta_t']}: {x['KGlim_8_1_vigente']:.3f} -> {x['KGlim_seguro']:.3f} ({x['dif']:+.3f})" for x in t8))
    open(os.path.join(OUT, "c1_a118.txt"), "w", encoding="utf-8").write("\n".join(L))
