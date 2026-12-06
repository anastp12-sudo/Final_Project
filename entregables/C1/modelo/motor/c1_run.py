"""C1.3.1/C1.3.3/C1.3.4 (A4-102/103): GZ(phi) por condicion (variante A: casco hasta cubierta; B: + casilla de A3-124), angulos de inundacion, criterios K1-K9.
Reproducir: cd calculos/agente4/c1_motor && python3 -I c1_run.py   (4 procesos, ~3-5 min)  -> salida/gz_curvas.csv, criterios_condiciones.csv/.txt, inundacion.csv/.txt, gz_condiciones.png"""
import os, sys, csv, math, json
import numpy as np
from multiprocessing import Pool
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import motor as MO, c1_geom as G, c1_crit as K
OUT = os.path.join(H, "salida"); os.makedirs(OUT, exist_ok=True)
RHO = 1.025; PHIS = np.arange(0.0, 91.0, 1.0)
RES = os.path.join(H, "..", "c1_salida", "c1_condiciones_resumen.csv")
_G = {}
def _init():
    F = MO.CascoA3(); P, xc, V, xcen = G.casilla(F.c)
    _G["A"] = MO.Motor(F, F.Lw); _G["B"] = MO.Motor([F, P], F.Lw); _G["F"] = F
def curva(arg):
    cid, var, W, LCG, T0 = arg
    M = _G[var]; V = W/RHO
    ks = M.curva_KN(V, LCG, PHIS, T0=T0)
    return cid, var, [dict(phi=q["phi"], T=q["T"], th=q["th"], yB=q["TCB"], zB=q["VCB"], KN=q["KN"], acot=q["acotado"]) for q in ks]

def angulo_inundacion(M, curv, puntos):
    """Primer phi (interpolado) en que el punto (x, y>0, z) queda bajo la flotacion de equilibrio (volumen y LCG constantes, trim libre). puntos: lista de (x,y,z). None si no antes de 90."""
    phi = np.array([q["phi"] for q in curv]); out = []
    mm = []
    for q in curv:
        a, b, dfun = M.plano(q["T"], q["th"], q["phi"])
        mm.append([dfun(x) - (a*y + b*z) for (x, y, z) in puntos])
    mm = np.array(mm)            # (n_phi, n_pts): >= 0 sumergido
    for j in range(mm.shape[1]):
        f = mm[:, j]; ang = None
        for i in range(1, len(phi)):
            if f[i-1] < 0 <= f[i]: ang = phi[i-1] + (phi[i]-phi[i-1])*(-f[i-1])/(f[i]-f[i-1]); break
        out.append(ang)
    return out

if __name__ == "__main__":
    rows = list(csv.DictReader(open(RES)))
    conds = []
    for r in rows:
        conds.append(dict(id=r["id"], nombre=r["nombre"], W=float(r["W"]), LCG=float(r["LCG"]), TCG=float(r["TCG"]), KG=float(r["KG"]), FS=float(r["FS_tm"]), T=float(r["T"]), th=float(r["asiento_deg"]), KMt=float(r["KMt"])))
    with Pool(4, initializer=_init) as pool:
        tasks = [(c["id"], v, c["W"], c["LCG"], c["T"]) for c in conds for v in ("A", "B")]
        res = pool.map(curva, tasks, chunksize=1)
    _init(); Ma, Mb, F = _G["A"], _G["B"], _G["F"]; c = F.c
    cur = {(cid, var): q for cid, var, q in res}
    aber, sin_coord = G.aberturas()
    # puntos de las aberturas (x0 y x1 en la cota inferior, y mas exterior) y del borde de cubierta
    xs_b = np.linspace(0.0, c.x_top, 85); borde = [(float(x), float(c.hd(x)), float(c.zd(x))) for x in xs_b]
    L = []; CR = []; INU = []; GZR = []
    def P(s=""): print(s); L.append(s)
    P("C1 ronda 2 - Motor propio: GZ por condicion. Variante A = casco hasta la cubierta (sin casilla; cota inferior, la que rige); B = casco + casilla (V 44,0 m3; A3-124), informativa.")
    for cd in conds:
        cid = cd["id"]; KGv = cd["KG"] + cd["FS"]/cd["W"]
        cA = cur[(cid, "A")]; cB = cur[(cid, "B")]
        # hidrostaticas upright (variante A) con trim libre
        e0 = Ma.equilibrio(cd["W"]/RHO, cd["LCG"], 0.0, guess=(cd["T"], cd["th"])); h = Ma.hidro(e0["T"], e0["th"])
        GM = h["KMt"] - KGv
        cd.update(Tm=e0["T"], thm=e0["th"], KMt_motor=h["KMt"], GMc=GM, KGv=KGv)
        # angulos de inundacion
        a_borde = angulo_inundacion(Ma, cA, borde); th_deck = min(a for a in a_borde if a is not None)
        fl = {}
        for ab in aber:
            pts = [(ab["x0"], ab["ymax"], ab["z"]), (ab["x1"], ab["ymax"], ab["z"])]
            ang = [a for a in angulo_inundacion(Ma, cA, pts) if a is not None]; fl[ab["id"]] = (min(ang) if ang else None, ab["clase"])
            INU.append(dict(cond=cid, id=ab["id"], clase=ab["clase"], estado=ab["estado"], phi_inund=(round(min(ang), 1) if ang else ">90")))
        INU.append(dict(cond=cid, id="BORDE_CUBIERTA (trancanil)", clase="-", estado="casco", phi_inund=round(th_deck, 1)))
        noest = [v[0] for k, v in fl.items() if v[1] in ("N", "FALTA") and v[0] is not None]
        th_f = min(noest) if noest else None                        # aberturas no estancas (incl. propuestas FALTA): llenado/venteo de combustible, escape
        th_f_N = min([v[0] for k, v in fl.items() if v[1] == "N" and v[0] is not None], default=None)    # solo las del AG v13 (hongos)
        th_f_W = min([v[0] for k, v in fl.items() if v[1] in ("W",) and v[0] is not None], default=None)
        cd.update(th_deck=th_deck, th_f=th_f, th_f_N=th_f_N, th_f_W=th_f_W)
        # viento (area lateral sobre la flotacion, T medio con asiento)
        Aw, zc, Zw, det = G.viento(c, cd["Tm"], cd["thm"])
        lw1 = 504.0*Aw*Zw/(1000*9.81*cd["W"]); cd.update(Aw=Aw, Zw=Zw, lw1=lw1)
        for var, cv in (("A", cA), ("B", cB)):
            phi = np.array([q["phi"] for q in cv]); KN = np.array([q["KN"] for q in cv]); ph = np.radians(phi)
            gz = KN - KGv*np.sin(ph)                      # GZ simetrico (TCG = 0), KG virtual (SL)
            gzt = gz - cd["TCG"]*np.cos(ph)               # con TCG de la condicion
            for q, g0, g1 in zip(cv, gz, gzt): GZR.append(dict(cond=cid, var=var, phi=q["phi"], T=round(q["T"], 4), asiento=round(q["th"], 3), yB=round(q["yB"], 4), zB=round(q["zB"], 4), KN=round(q["KN"], 4), GZ=round(float(g0), 4), GZ_con_TCG=round(float(g1), 4), acotado=q["acot"]))
            wind = dict(lw1=lw1) if not cid.startswith(("E", "H", "I")) else None
            Rk, v = K.evaluar(phi, gz, GM, th_f if th_f is not None else None, th_deck, wind=wind, tcg=cd["TCG"])
            if cid.startswith(("E", "H")) or cid == "I1":
                # K9: escora estatica = primer cero de GZ con TCG; borde no sumergido
                pe = K.cruce_desc(phi, gzt) if gzt[1] < 0 else None
                # GZ con TCG>0 empieza negativo en 0: primer cruce ascendente
                pe = K.cruce_asc(phi, gzt, -1.0)
                ok9 = (pe is not None) and pe <= 5.0 and pe < th_deck
                Rk.append(("K9", "Escora estatica por personas/izado [CRITERIO PROPIO A4, no normativo]", "<= 5 gr y borde de cubierta fuera del agua (ref. HSC 2.11 pasaje: 10 gr, no aplica)", f"{pe:.2f} gr (borde se sumerge a {th_deck:.1f} gr)", 5.0-(pe or 99), ok9)); v["escora_K9"] = pe
            for k, desc, ex, ob, mg, ok in Rk:
                CR.append(dict(cond=cid, var=var, K=k, criterio=desc, exigido=ex, obtenido=ob, margen=round(float(mg), 4), cumple="SI" if ok else "NO"))
            if var == "A": cd["res_A"] = (Rk, v)
            else: cd["res_B"] = (Rk, v)
        # K8
        tf = f"{th_f:.1f}" if th_f else ">90"
        K8ok = (th_f is None) or th_f >= 40.0
        for var in ("A", "B"):
            CR.append(dict(cond=cid, var=var, K="K8", criterio="Angulo de inundacion thf (aberturas no estancas) [margen propio A4; HSC A8 1.3 solo acota areas]", exigido=">= 40 gr (propio; si no, K5/K6/K7 se acotan a thf)", obtenido=f"thf {tf} gr (hongos AG v13: {th_f_N if th_f_N else '>90'}; puertas/ventanas W: {th_f_W:.1f}; borde cubierta {th_deck:.1f})", margen=round((th_f or 90)-40, 2), cumple="SI" if K8ok else "NO"))
        P(f"{cid:7s} W {cd['W']:7.3f} KGv {KGv:.3f} GMc {GM:.3f} (KMt motor {h['KMt']:.3f} vs C0 {cd['KMt']:.3f}) T {e0['T']:.4f} (C0 {cd['T']:.4f}) trim {e0['th']:+.3f} (C0 {cd['th']:+.3f}) | thcub {th_deck:.1f} thf {tf} | A_viento {Aw:.1f} Z {Zw:.2f} lw1 {lw1:.3f}")
    # tablas
    def wcsv(name, rows_):
        with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows_[0].keys())); w.writeheader(); w.writerows(rows_)
    wcsv("gz_curvas.csv", GZR); wcsv("criterios_condiciones.csv", CR); wcsv("inundacion.csv", INU)
    json.dump({cd["id"]: {k: (float(v) if isinstance(v, (np.floating, float)) else v) for k, v in cd.items() if k not in ("res_A", "res_B", "nombre")} for cd in conds}, open(os.path.join(OUT, "condiciones_motor.json"), "w"), indent=1, default=float)
    open(os.path.join(OUT, "c1_run.txt"), "w", encoding="utf-8").write("\n".join(L))
    # resumen legible
    S = []
    for var in ("A", "B"):
        S.append(f"\n===== VARIANTE {var} ({'casco hasta cubierta (rige)' if var == 'A' else 'casco + casilla, informativa'}) =====")
        for cd in conds:
            Rk, v = cd["res_" + var]
            S.append(f"\n[{cd['id']}] {cd['nombre'][:90]}  (W {cd['W']:.3f} t, KGv {cd['KGv']:.3f} m, TCG {cd['TCG']:+.4f} m)")
            for k, desc, ex, ob, mg, ok in Rk: S.append(f"   {k:3s} {desc[:46]:46s} exigido {ex:34s} obtenido {ob:60s} margen {mg:+8.4f}  {'CUMPLE' if ok else 'NO CUMPLE'}")
    open(os.path.join(OUT, "criterios_condiciones.txt"), "w", encoding="utf-8").write("\n".join(L + S)); print("\n".join(S[:60]))
