"""C1.2 (A4-108/110): set final de condiciones del cuadernillo, supuesto 'practicos = pasajeros' (aglomeracion en el borde: 11 personas de un lado), curva GM minimo / KG limite
operativa y datos para las instrucciones al Capitan (tanques, superficie libre, angulos de inundacion).
Fuentes de datos: c1_salida/c1_condiciones_resumen.csv (A4-99), c1_motor/salida/{criterios_condiciones,kg_critico,inundacion}.csv (A4-103/104). Aglomeracion: motor propio (c1_motor/motor.py).
Reproducir: cd calculos/agente4 && python3 -I c1_cond_final.py -> c1_salida/c1_cond_final.txt"""
import os, sys, io, csv, math, contextlib
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "c1_salida"); MS = os.path.join(H, "c1_motor", "salida")
sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "c1_motor"))
with contextlib.redirect_stdout(io.StringIO()):
    import c1_condiciones as CC
import motor as MO
RHO = 1.025; L = []
def P(s=""): print(s); L.append(s)
res = {r["id"]: r for r in csv.DictReader(open(os.path.join(OUT, "c1_condiciones_resumen.csv")))}
# A4-118 (R03): T, asiento y GMc CANONICOS = programa propio (malla fina, = tabla 9.2); ejecutar antes c1_a118.py
can = {r["id"]: r for r in csv.DictReader(open(os.path.join(OUT, "c1_a118_canonico.csv")))}
crit = list(csv.DictReader(open(os.path.join(MS, "criterios_condiciones.csv"))))
# ---------- A. set final ----------
P("== A. SET FINAL DE CONDICIONES DEL CUADERNILLO (variante A; GZ con KG virtual, trim libre; 8 practicos 95 kg + 3 trip. 85 kg) ==")
SET = [("L0", "Rosca (referencia, no operativa)", "-", "-"),
       ("C2", "Salida con practicos (8+3, consumibles 100 %, residuos 0 %)", "REGLAMENTARIA (a) [NV: 1/16 Ag.1 3.4]", "Zarpar del puerto con la tripulacion y los 8 practicos"),
       ("C1", "Plena carga de diseno (8+3, consumibles 100 %, residuos 100 %)", "PROPIA (envolvente de Delta max)", "Verificar el mayor desplazamiento / menor francobordo"),
       ("C5", "Llegada con practicos (8+3, consumibles 10 %, residuos 100 %)", "REGLAMENTARIA (b) [NV]; la de menor GM", "Regreso de la pilotina con los practicos"),
       ("C3", "Salida solo tripulacion (3, consumibles 100 %)", "REGLAMENTARIA (c) [NV]", "Salir a recoger practicos"),
       ("C6", "Llegada solo tripulacion (3, consumibles 10 %)", "REGLAMENTARIA (d) [NV]", "Volver sin practicos"),
       ("C4", "Media carga (11 pers., 50 %)", "PROPIA (4-17 4.3.1.2: francobordo a media carga)", "Condicion intermedia / referencia de francobordo"),
       ("C7", "Ligera (rosca + 3 trip. + equipos, tanques vacios)", "PROPIA (Delta minimo)", "Varada / astillero / sin combustible"),
       ("E2-C1", "Embarco por el costado, 4 practicos en el borde de proa (plena)", "PROPIA (4-17 4.4)", "Esperar el embarco de a 4"),
       ("E2-C5", "Idem, llegada (10 %)", "PROPIA (4-17 4.4)", "Idem con poco combustible"),
       ("E3-C5", "Embarco EXTREMO: 8 practicos + 1 trip. en el borde de estribor", "PROPIA (limite no operativo)", "NO es una maniobra normal: es el limite"),
       ("E4-C5", "Embarco por popa-costado, 4 practicos", "PROPIA (4-17 4.4.2.3)", "Desembarco por popa"),
       ("H1-C5", "Hombre al agua: recuperacion con brazo articulado (0,12 t a y 3,2 m)", "PROPIA (4-17 6.1)", "Recuperar a un hombre en el brazo articulado"),
       ("C8", "Superficie libre maxima (envolvente)", "PROPIA (verificacion, no operativa)", "No se opera asi; demuestra que la SL no cambia nada"),
       ("I1", "INFORMATIVA: combustible desparejo ES 100 % / BR 10 %", "PROHIBIDA (ejemplo de lo que NO hacer)", "Muestra la escora si no se alterna el consumo")]
P(f"{'id':6s} {'Delta':>7s} {'KGv':>6s} {'GMc':>6s} {'esc gr':>7s} {'T m':>6s} {'ast cm':>7s} {'thcub':>6s} {'thf':>5s} {'K1-K9':>7s}  tipo | ejemplo de uso")
cr = {}
for r in crit:
    if r["var"] == "A": cr.setdefault(r["cond"], []).append(r["cumple"] == "SI")
inu = {}
for r in csv.DictReader(open(os.path.join(MS, "inundacion.csv"))):
    inu.setdefault(r["cond"], []).append(r)
for cid, nm, tipo, uso in SET:
    q = res[cid]; ok = cr.get(cid, [])
    thc = [x for x in inu.get(cid, []) if x["id"].startswith("BORDE")]; thc = thc[0]["phi_inund"] if thc else "-"
    nf = [float(x["phi_inund"]) for x in inu.get(cid, []) if x["clase"] in ("F", "FALTA", "W", "E") and x["phi_inund"] not in (">90",) and "TOMA" not in x["id"]]
    P(f"{cid:6s} {float(q['W']):7.3f} {float(q['KG'])+float(q['FS_tm'])/float(q['W']):6.3f} {float(can[cid]['GMc']):6.3f} {float(q['escora_deg']):+7.2f} {float(can[cid]['T']):6.3f} {float(can[cid]['asiento_cm']):+7.1f} {thc:>6s} {min(nf) if nf else float('nan'):5.1f} {sum(ok)}/{len(ok)}  {tipo} | {uso}")
# ---------- B. aglomeracion ----------
P("\n== B. SUPUESTO 'PRACTICOS = PASAJEROS': aglomeracion = las 11 personas juntas en el borde de UNA banda (peor caso, no operativo) ==")
F = MO.CascoA3(); M = MO.Motor(F, F.Lw)
def escora_estatica(W, LCG, TCG, KGv, T0):
    ph = np.arange(0.0, 21.0, 1.0); ks = M.curva_KN(W/RHO, LCG, ph, T0=T0)
    gz = np.array([k["KN"] - KGv*math.sin(math.radians(p)) - TCG*math.cos(math.radians(p)) for k, p in zip(ks, ph)])
    for i in range(1, len(ph)):
        if gz[i-1] <= 0 < gz[i]: return ph[i-1] + (ph[i]-ph[i-1])*(-gz[i-1])/(gz[i]-gz[i-1]), True
    return float("nan"), False
for base, fc, fr in (("C1", 1.0, 1.0), ("C5", 0.10, 1.0)):
    b = CC.items_carga(fc, fr)
    dest = CC.B_PROA[:8] + CC.B_POP[:3]
    it = CC.mover(b, CC.PRAC + CC.TRIP, dest, "aglomeracion borde E")
    r = CC.resolver(it); KGv = r["KG"] + r["FS_tm"]/r["W"]
    e_ = M.equilibrio(r["W"]/RHO, r["LCG"], 0.0, guess=(r["T"], 0.0)); r["GMc"] = M.hidro(e_["T"], e_["th"])["KMt"] - KGv; r["escora_deg"] = math.degrees(math.atan(r["TCG"]/r["GMc"]))   # A4-118: KMt del programa propio
    phi, ok = escora_estatica(r["W"], r["LCG"], r["TCG"], KGv, r["T"])
    thc = float([x for x in inu[base] if x["id"].startswith("BORDE")][0]["phi_inund"])
    P(f"  {base}+11 en el borde de estribor (8 prac. proa x 14-16,4 + 3 trip. popa x 1-2,2): TCG {r['TCG']:+.4f} m, GMc {r['GMc']:.3f} m, escora lineal {r['escora_deg']:.2f} gr, escora por GZ completo (motor) {phi:.2f} gr; borde de cubierta se sumerge a {thc:.1f} gr")
P("  Criterio de aglomeracion: HSC Anexo 8 (monocasco; F43 VERIFICADO) NO trae criterio de aglomeracion; el limite de 10 gr es de la Parte B del cap. 2 (2.10-2.12: naves de pasaje de MAS de 12 pasajeros: no aplica) y se usa solo como referencia; 1/16 3.3.3 (IS Code) NO leido [NV]. Referencia usada: <= 10 gr y borde de cubierta sin sumergir (K9 5 gr = criterio propio A4 [EST]). Ademas: 95 kg por practico (con equipo) > 75 kg de pasajero tipico (HSC 2.10: 75 kg): conservador.")
# ---------- C. GM minimo / KG limite ----------
P("\n== C. CURVA KG LIMITE y GM MINIMO (criterio que rige: K7 meteorologico; a partir de kg_critico.csv, A4-104) ==")
P(f"{'Delta t':>8s} {'KMt m':>7s} {'KGv max (K7) m':>15s} {'GM min m':>9s} {'GM min -10 cm de resguardo':>27s} {'KGv max K1-K6':>14s}")
KC = list(csv.DictReader(open(os.path.join(MS, "kg_critico.csv"))))
for r in KC:
    D_ = float(r["Delta_t"])
    if D_ in (24, 27, 29, 30, 32, 34, 36, 45, 55):
        kk = float(r["KGv_max_K7"]); km = float(r["KMt"]); k16 = min(float(r["KGv_max_K%d" % i]) for i in (1, 2, 3, 4, 5, 6))
        P(f"{D_:8.0f} {km:7.3f} {kk:15.3f} {km-kk:9.3f} {km-kk+0.10:27.3f} {k16:14.3f}")
t81n = list(csv.DictReader(open(os.path.join(OUT, "c1_a118_tabla81_nueva.csv"))))
P("  KGlim SEGURO (A4-118, R01; minimo sobre LCG 8,0-8,8 y rho 1,025/1,000; ver c1_a118.txt): " + "; ".join(f"{r_['Delta_t']} t: {float(r_['KGlim_seguro']):.3f}" for r_ in t81n))
_rj = list(csv.DictReader(open(os.path.join(OUT, "c1_a118_kglim_rejilla.csv")))); _nodo = {}
for _r in _rj:
    if 26 <= float(_r["Delta_t"]) <= 35: _k = (float(_r["Delta_t"]), float(_r["LCG"])); _nodo.setdefault(_k, []).append((float(_r["KMt"]), float(_r["KGlim"])))
XREQ = max(v[0][0] - min(kg for _, kg in v) for v in _nodo.values()); XR = math.ceil((XREQ + 0.10)*20 - 1e-9)/20     # GMmin maximo de la rejilla (mar y dulce) + 0,10 m, redondeado hacia arriba a 0,05 m
P(f"  REGLA SEGURA PARA LA TRIPULACION (A4-118, v14): (a) KGv <= KGlim seguro(Delta) - 0,10 m (tabla 8.1 nueva), o (b) GMc >= {XR:.2f} m (= {XREQ+0.10:.3f} m: maximo requerido en toda la tabla 9.2 (26-35 t) en mar y agua dulce, +0,10 m de resguardo, redondeado hacia arriba; v13: 2,15 m). Cualquiera de las dos basta (cada una es suficiente por si sola); la regla anterior 'GMc >= 1,95 m' NO era segura. Validas para Delta 26-35 t y LCG 8,0-8,8 m.")
# ---------- D. tanques / SL ----------
P("\n== D. TANQUES Y SUPERFICIE LIBRE (datos para las instrucciones) ==")
rr5 = res["C5"]; rr1 = res["C1"]; rrc8 = res["C8"]
P(f"  Perdida de GM por SL maxima (C8, todos los tanques en su llenado mas desfavorable a la vez): {float(rrc8['dGM_FS']):.4f} m ({100*float(rrc8['dGM_FS'])/float(rrc8['GMs']):.1f} % del GM); en C5: {float(rr5['dGM_FS']):.4f} m. Despreciable frente al margen (GM 2,2 m vs minimo 1,8 m): la SL NO es el problema de esta lancha.")
P(f"  Consumo desparejo (I1: ES 100 %, BR 10 %): escora permanente {float(res['I1']['escora_deg']):+.2f} gr con GM {float(res['I1']['GMc']):.2f} m (K9 limite 5 gr, A4-103) -> instruccion: alternar los tanques de combustible (ver abajo)")
# diferencia admisible: linealidad de escora con (ES-BR)
I1 = res["I1"]; e_I1 = float(I1["escora_deg"]); dfrac = 0.90
P(f"  Escora ~ lineal con la diferencia de llenado: {e_I1/dfrac:.2f} gr por cada 100 % de diferencia ES-BR -> para escora permanente <= 1 gr: diferencia <= {100*1.0/(e_I1/dfrac):.0f} % de la capacidad de un tanque; para <= 0,5 gr: {100*0.5/(e_I1/dfrac):.0f} %.")
# ---------- E. angulos de inundacion ----------
P("\n== E. ANGULOS DE INUNDACION (motor, asiento libre; aberturas_c1.csv de A3-134: llenado/venteo vigentes): minimo por abertura entre las 17 condiciones de operacion ==")
mn = {}
for cid, rows in inu.items():
    if cid in ("L0", "I1"): continue
    for x in rows:
        v = x["phi_inund"]; k = (x["id"], x["clase"])
        mn.setdefault(k, []).append(float("inf") if v == ">90" else float(v))
for k in sorted(mn, key=lambda k: min(mn[k])):
    lo, hi = min(mn[k]), max(mn[k]); P(f"  {k[0]:42s} clase {k[1]:5s}  {'>90' if lo == float('inf') else f'{lo:5.1f} - {hi:5.1f} gr'}")
open(os.path.join(OUT, "c1_cond_final.txt"), "w", encoding="utf-8").write("\n".join(L))
