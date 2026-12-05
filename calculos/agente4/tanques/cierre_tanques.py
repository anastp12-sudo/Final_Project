"""C0.4.2/C0.4.6 (parte A4)  KG / LCG finales con las posiciones REALES de los tanques; cierre de trimado (LCG vs LCB).
Rosca y porte bruto no liquido: de calculos/agente4/salida/tabla_pesos_centros_final.csv (A4-08).  Liquidos: de tanques.py (centros reales segun nivel).
Trimado: se resuelve (calado, asiento) con casco.py tal que V = Delta/rho y LCB = LCG, TCB = TCG = 0 (verticalmente alineados)."""
import os, sys, csv
import numpy as np
from scipy.optimize import fsolve
from dataclasses import replace
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, ".."))
from tanques import casco
import layout_A4 as LA
import run_tanques as RT
from params import OPCION_B_21M
import potencia, pesos
OUT = os.path.join(HERE, "salida")
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)

RHO = 1.025
c = casco(); Lw = c.p.Lw
(T_, S_), fuente = RT.obtener()
TK = {t.nombre: t for t in T_}
CONSUM = ["COMB_ES", "COMB_BR", "AGUA_DULCE", "ACEITE_LIMPIO"]
RESID = ["AGUAS_NEGRAS", "AGUAS_GRISES", "ACEITE_SUCIO", "SENTINAS_LODOS"]

def leer_A408():
    rows = list(csv.DictReader(open(os.path.join(HERE, "..", "salida", "tabla_pesos_centros_final.csv"))))
    ros = [(r["item"], float(r["peso_t"]), float(r["LCG_m_desde_espejo"]), 0.0, float(r["VCG_m_sobre_linea_base"])) for r in rows if r["categoria"] == "rosca"]
    dw = {r["item"]: (float(r["peso_t"]), float(r["LCG_m_desde_espejo"]), float(r["VCG_m_sobre_linea_base"])) for r in rows if r["categoria"] == "porte bruto"}
    return ros, dw
def leer_A3():
    """Centros propuestos por A3 para cada grupo de rosca y para los items no liquidos del porte bruto (arreglo_general.json, 'centros_propuestos_t')."""
    D = LA.json.load(open(LA.RUTA_A3, encoding="utf-8")); cp = D["centros_propuestos_t"]
    ros_names = [k for k, *_ in leer_A408()[0]]
    ros = [(k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"]) for k in ros_names]
    dw = {k: (cp[k]["peso_t"], cp[k]["x"], cp[k]["z"]) for k in ("personas y equipaje (11)", "viveres", "equipos de seguridad removibles")}
    return ros, dw
ROSCA, DW0 = leer_A3() if fuente == "A3" else leer_A408()
P(f"Centros de rosca y de porte bruto no liquido: {'propuestos por A3 en arreglo_general.json (centros_propuestos_t)' if fuente == 'A3' else 'A4-08 (tabla_pesos_centros_final.csv)'}")
PERS = ["personas y equipaje (11)", "equipos de seguridad removibles"]    # fijos (no consumibles)
VIV = "viveres"                                                         # consumible no liquido (sigue la fraccion de consumibles)

def condicion(nombre, fc, fr):
    """fc: fraccion de consumibles (sobre capacidad neta al 98 %); fr: fraccion de residuos."""
    items = [(k, w, x, 0.0, z, 0.0) for (k, w, x, _, z) in ROSCA]
    for k in PERS: w, x, z = DW0[k]; items.append((k, w, x, 0.0, z, 0.0))
    w, x, z = DW0[VIV]; items.append((VIV, w * fc, x, 0.0, z, 0.0))
    for nm, f in [(n, fc) for n in CONSUM] + [(n, fr) for n in RESID]:
        t = TK[nm]; cd = t.condicion(f)
        items.append((nm, cd["masa"], cd["LCG"], cd["TCG"], cd["VCG"], cd["rhoIT"]))
    W = sum(i[1] for i in items)
    lcg = sum(i[1] * i[2] for i in items) / W; tcg = sum(i[1] * i[3] for i in items) / W; kg = sum(i[1] * i[4] for i in items) / W
    fsm = sum(i[5] for i in items)         # sum rho*I_T [t m]
    return dict(nombre=nombre, W=W, LCG=lcg, TCG=tcg, KG=kg, FSM=fsm, items=items)

def trim_equilibrio(W, lcg):
    V = W / RHO
    def f(z):
        T, th = z
        r = c.volumen(T, 0.0, th, n=121)
        return [r["V"] - V, r["LCB"] - lcg]
    sol = fsolve(f, [0.98, 0.0], xtol=1e-7)
    return float(sol[0]), float(sol[1])

d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=7.23)
def mcr_para(W, lcg, kg):
    s = potencia.savitsky_acotado(d0, W, lcg, kg)
    pf = potencia.potencia_freno(d0, s["PE_kW"])
    return pf["MCR_adoptada_kW"], s

_TK0 = TK
if fuente == "A4":
    P("=== Sensibilidad de la posicion del mamparo de proa de la sala de maquinas x_er (tanques de combustible a proa del cofferdam de 0,6 m) ===")
    P(f"{'x_er m':>7s} {'x comb m':>9s} {'LCG m':>7s} {'LCG/Lw':>7s} {'LCG-LCB m':>10s} {'% Lw':>6s} {'asiento cm (+proa)':>18s}")
    for xer in (7.2, 6.6, 6.0):
        T2, _ = LA.construir(x_er=xer); TK = {t.nombre: t for t in T2}
        cd = condicion("v", 1.0, 1.0); h0 = c.hidrostaticas(0.98, RHO)
        dif = cd["LCG"] - h0["LCB"]
        P(f"{xer:7.2f} {TK['COMB_ES'].condicion(1.0)['LCG']:9.2f} {cd['LCG']:7.3f} {cd['LCG']/Lw:7.4f} {dif:+10.3f} {100*dif/Lw:+6.2f} {cd['W']*dif/h0['MTC']:18.1f}")
    TK = _TK0
if True:
    _Wr = sum(i[1] for i in ROSCA); P(f"Rosca con los centros usados: {_Wr:.3f} t; LCG {sum(i[1]*i[2] for i in ROSCA)/_Wr:.3f} m = {sum(i[1]*i[2] for i in ROSCA)/_Wr/Lw:.4f} Lw; KG {sum(i[1]*i[4] for i in ROSCA)/_Wr:.3f} m  (A4-08: 8,19 m = 0,420 Lw; KG 1,72 m)")
if fuente == "A3":
    _g = ["maquinaria_motores_y_reductores", "maquinaria_lineas_helices_timones", "sistemas_electricos", "sistemas_tuberias_y_fluidos", "sistemas_gobierno_y_contra_incendio"]
    _Wm = sum(i[1] for i in ROSCA if i[0] in _g); P(f"Grupo de maquinaria/electricidad ({_Wm:.2f} t): mover 1,0 m a popa cambia el LCG en {-_Wm/35.0*100/Lw:.2f} % Lw (referido a 35 t)")
if fuente == "A3":
    P("=== Alternativa de reparto de combustible (opcion B): fraccion f en un tanque central bajo el piso del pasillo de la sala de maquinas (E3) ===")
    P(f"{'f central':>9s} {'LCG sal. /Lw':>12s} {'dif sal. %Lw':>12s} {'LCG lleg. /Lw':>13s} {'dif lleg. %Lw':>13s} {'asiento lleg. cm (+ proa)':>25s} {'V centro L':>10s} {'x centro':>8s}")
    _TK0 = TK
    D_ = LA.json.load(open(LA.RUTA_A3, encoding="utf-8"))
    for fcen in (0.0, 0.25, 0.40, 0.50):
        T2, _ = LA.construir_A3(D_, f_central=fcen); TK = {t.nombre: t for t in T2}
        CONSUM[:] = [n for n in TK if n.startswith("COMB")] + ["AGUA_DULCE", "ACEITE_LIMPIO"]
        sal = condicion("s", 1.0, 0.0); lle = condicion("l", 0.10, 1.0)
        h0 = c.hidrostaticas(0.98, RHO); h1 = c.hidrostaticas(0.944, RHO)
        vc = TK["COMB_CEN"].V_neto * 1000 if "COMB_CEN" in TK else 0.0; xc = TK["COMB_CEN"].condicion(1.0)["LCG"] if "COMB_CEN" in TK else float("nan")
        P(f"{fcen:9.2f} {sal['LCG']/Lw:12.4f} {100*(sal['LCG']-h0['LCB'])/Lw:+12.2f} {lle['LCG']/Lw:13.4f} {100*(lle['LCG']-h1['LCB'])/Lw:+13.2f} {lle['W']*(lle['LCG']-h1['LCB'])/h1['MTC']:25.1f} {vc:10.0f} {xc:8.2f}")
    TK = _TK0; CONSUM[:] = ["COMB_ES", "COMB_BR", "AGUA_DULCE", "ACEITE_LIMPIO"]
P("")
P("=== Cierre de KG / LCG / trimado con posiciones reales de tanques (ejes A3: x desde espejo + proa; z desde linea base) ===")
P(f"Fuente de geometria de tanques: {fuente}. LCB de diseno A3-19: 8,096 m (0,4152 Lw) a T 0,98 m, asiento 0.")
conds = [condicion("Plena carga de diseno (consumibles 100 %, residuos 100 %)", 1.0, 1.0),
         condicion("Salida (consumibles 100 %, residuos 0 %)", 1.0, 0.0),
         condicion("Media carga (consumibles 50 %, residuos 50 %)", 0.5, 0.5),
         condicion("Llegada (consumibles 10 %, residuos 100 %)", 0.10, 1.0),
         condicion("Llegada operativa (combustible 25 % = reserva intacta, agua 50 %, residuos 100 %)", 0.25, 1.0)]
res = []
for cd in conds:
    T, th = trim_equilibrio(cd["W"], cd["LCG"])
    h = c.hidrostaticas(T, RHO, asiento_deg=th)
    gm = h["KMt"] - cd["KG"]; gmc = gm - cd["FSM"] / cd["W"]
    Tpp, Tpr = T + (Lw / 2) * np.tan(np.radians(th)), T - (Lw / 2) * np.tan(np.radians(th))
    # asiento "natural" con LCB a T de diseno y sin asiento: trim = W (LCG-LCB)/MTC
    h0 = c.hidrostaticas(T, RHO); trim_cm = cd["W"] * (cd["LCG"] - h0["LCB"]) / h0["MTC"]
    heel = np.degrees(np.arctan(cd["TCG"] / gmc))
    cd.update(T=T, th=th, Tpp=Tpp, Tpr=Tpr, LCB0=h0["LCB"], dif=cd["LCG"] - h0["LCB"], trim_cm=trim_cm, KMt=h["KMt"], GM=gm, GMc=gmc, heel=heel, LCB=h["LCB"])
    res.append(cd)
    P(f"\n{cd['nombre']}")
    P(f"  Delta {cd['W']:.3f} t | LCG {cd['LCG']:.3f} m = {cd['LCG']/Lw:.4f} Lw | TCG {cd['TCG']:+.3f} m | KG {cd['KG']:.3f} m | sum(rho*I_T) {cd['FSM']:.3f} t m (corr. GM {cd['FSM']/cd['W']*100:.1f} cm)")
    P(f"  equilibrio: T(x=Lw/2) {T:.3f} m; asiento {th:+.3f} gr = {19.5*np.tan(np.radians(th))*100:+.1f} cm (+ por popa; negativo = por proa); Tpp {Tpp:.3f} / Tpr {Tpr:.3f} m; LCB a T sin asiento {cd['LCB0']:.3f} m -> LCG-LCB {cd['dif']:+.3f} m = {100*cd['dif']/Lw:+.2f} % Lw; trim por MTC {trim_cm:+.1f} cm (+ por proa)")
    P(f"  KMt {cd['KMt']:.3f} m; GMt solido {gm:.3f} m; con superficie libre {gmc:.3f} m; escora por TCG {heel:+.2f} gr (+ estribor)")
    P(f"  FSM conservador (tanques al 98 % con la superficie libre de la camara de expansion): {sum(TK[n].rho*TK[n].props(TK[n].zmax-0.02)['I_T'] for n in CONSUM+RESID)/cd['W']*100:.1f} cm de GM [no adoptado; ver nota]")
P("\n--- Potencia con LCG/KG/Delta de la condicion de plena carga (Savitsky acotado, geometria real b 5,15; beta 19,1; rocker) ---")
cd = res[0]
mcr, s = mcr_para(cd["W"], cd["LCG"], cd["KG"])
P(f"  MCR requerida {mcr:.0f} kW vs 1 038 kW adoptada (A4-10): {100*(mcr/1038-1):+.1f} % ; trimado Savitsky {s['tau']:.2f} gr; Lk/Lw {s['Lk_Lw']:.2f}; Delta {cd['W']:.2f} t")
# tabla de pesos final (plena carga)
with open(os.path.join(OUT, "tabla_pesos_centros_c04.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["condicion", "item", "peso_t", "LCG_m", "TCG_m", "VCG_m"])
    for cd in res:
        for (k, wt, x, y, z, _) in cd["items"]: w.writerow([cd["nombre"], k, f"{wt:.3f}", f"{x:.3f}", f"{y:.3f}", f"{z:.3f}"])
        w.writerow([cd["nombre"], "TOTAL", f"{cd['W']:.3f}", f"{cd['LCG']:.3f}", f"{cd['TCG']:.3f}", f"{cd['KG']:.3f}"])
with open(os.path.join(OUT, "condiciones_carga_c04.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["condicion", "Delta_t", "LCG_m", "LCG_sobre_Lw", "TCG_m", "KG_m", "FSM_t_m", "T_m", "asiento_gr", "Tpp_m", "Tpr_m", "LCG-LCB_m", "KMt_m", "GM_solido_m", "GM_corr_m", "escora_gr"])
    for cd in res: w.writerow([cd["nombre"], f"{cd['W']:.3f}", f"{cd['LCG']:.3f}", f"{cd['LCG']/Lw:.4f}", f"{cd['TCG']:.3f}", f"{cd['KG']:.3f}", f"{cd['FSM']:.3f}", f"{cd['T']:.3f}", f"{cd['th']:.3f}", f"{cd['Tpp']:.3f}", f"{cd['Tpr']:.3f}", f"{cd['dif']:.3f}", f"{cd['KMt']:.3f}", f"{cd['GM']:.3f}", f"{cd['GMc']:.3f}", f"{cd['heel']:.3f}"])
# sensibilidades de consumo asimetrico y superficie libre maxima
P("\n--- Consumo asimetrico del combustible (salida; un tanque 100 %, otro 50 %) ---")
cd = condicion("asim", 1.0, 0.0)
tES, tBR = TK["COMB_ES"], TK["COMB_BR"]
for f2 in (1.0, 0.5, 0.1):
    a = tBR.condicion(f2); b = tES.condicion(1.0)
    mom = b["masa"] * b["TCG"] + a["masa"] * a["TCG"]
    Wt = cd["W"] - tBR.condicion(1.0)["masa"] + a["masa"]
    tc = (cd["TCG"] * cd["W"] - tBR.condicion(1.0)["masa"] * tBR.condicion(1.0)["TCG"] + a["masa"] * a["TCG"]) / Wt
    P(f"  ES 100 % / BR {int(f2*100):3d} %: TCG {tc:+.3f} m -> escora {np.degrees(np.arctan(tc/res[1]['GMc'])):+.2f} gr (GM con SL {res[1]['GMc']:.2f} m) -> operar con consumo alternado/crossfeed")
P("\n--- Superficie libre maxima de cada tanque (barrido de nivel, vertical) ---")
for nm, t in TK.items():
    tb = t.tabla(41); mx = max(r["momento_sl_t_m"] for r in tb); pc = [r["pct_llenado"] for r in tb if r["momento_sl_t_m"] == mx][0]
    P(f"  {nm:16s} max rho*I_T = {mx:.3f} t m a {pc:.0f} % de llenado")
fs_comb = sum(max(r["momento_sl_t_m"] for r in TK[n].tabla(41)) for n in ("COMB_ES", "COMB_BR"))
P(f"  Ambos tanques de combustible a su maximo: {fs_comb:.3f} t m -> d(GM) = {fs_comb/res[1]['W']*100:.1f} cm (Delta {res[1]['W']:.1f} t)")
open(os.path.join(OUT, "cierre_kg_lcg_trim_c04.txt"), "w").write("\n".join(L))
