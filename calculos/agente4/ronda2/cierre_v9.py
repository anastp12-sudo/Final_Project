"""A4-44  CIERRE v8 (FINAL C0): v7 + arreglo A3-59/61 (motores +0,5 m, hub z 0,152, eje 7,8 gr, GEN fuera) + tanque COMB bajado (z2 1,857 m, y_int 1,87) + ganchos editables para A3-63 (parabrisas/deflectores).
Heredado de A4-37: CIERRE v7 (FINAL C0) = v6 con el tanque de combustible de 4 315 L YA en layout_A4 (tanque largo x 2,5-5,05 m; se elimina COMB_extra_v6 para no contar dos veces) + arreglo_general.json regenerado (A3-50/51) + autonomia a 15,5 kn recalculada.
Derivado de cierre_v6.py (sin editarlo). Reproducir: cd calculos/agente4/cierre_v8 && python3 -I cierre_v8.py -> salida/cierre_v9.txt
(Original v5: Cierre FINAL C0 v5: habilitacion de A3 (A3-40, coordenadas reales) SUMADA a rosca, casco con astilla P1 (A3-35),
tanques reubicados bajo cuchetas, potencia y balance electrico preliminar.
Reproducir: cd calculos/agente4/cierre_v5 && python3 -I cierre_v5.py  ->  salida/cierre_v6.txt
Ejes A3: x desde espejo (+proa), y + estribor, z desde linea base.  SI: m, t, kN, kW, kn, L."""
import os, sys, json
import numpy as np
from dataclasses import replace
from scipy.optimize import fsolve, brentq
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); A3 = os.path.join(A4, "..", "agente3"); OUT = os.path.join(H, "salida_v9"); os.makedirs(OUT, exist_ok=True)
for p in (A3, os.path.join(A4, "tanques"), A4): sys.path.insert(0, p)
import layout_A4 as _LA
_LA.TF_X2 = 5.15; _LA.LUTIL_COMB = 4315.0; _LA.V_GEOM_COMB = _LA.LUTIL_COMB/1000/(_LA.F_ESTR*(_LA.LLEN-_LA.INUTIL))   # A4-53: tanque 4 315 L (x 2,5-5,15), z2 resultante
import c04_cierre_trim as T3          # A3 (solo importado: no escribe nada)
import potencia, normativa
from params import OPCION_B_21M

# ================= PARAMETROS EDITABLES (A4-44; incorporar A3-63 parabrisas / deflectores de spray aqui) =================
EPS_EJE_KEEL = 7.85 + 1.4      # gr: eje 7,85 (A3-59, proyectado x-z) + rocker 1,4 (A4-25); v7: 8,5 + 1,4 = 9,9
ETA_O_DISENO, ETA_O_ESPERADO = 0.58, 0.62   # sin credito por menor psi (13,8 vs 15,2 gr: +0,4 % [EST] A3-62) -> conservador
# Items nuevos de masa (A3-63): lista de dict(id, masa_t, x, y, z). Se SUMAN a la rosca ANTES del margen 15 % (modo SUMA).
EXTRAS_MASA = [dict(id="PARABRISAS_VISERA_12+12", masa_t=0.30, x=12.9, y=0.0, z=4.4)]   # A4-55 (EST): vidrio 12+12 ~0,35 t brutas - vigente ~0,05 t   # p.ej. [dict(id="PARABRISAS_DEFLECTORES", masa_t=0.0, x=0.0, y=0.0, z=0.0)]
# Resistencia adicional a 21 kn [kN] (deflectores/parabrisas): se suma a R_tot; aire y apendices ya estan en Savitsky (A4-25).
DELTA_R_KN = 0.0

_sav0 = potencia.savitsky_acotado
def _sav_extra(d, *a, **k):            # suma DELTA_R_KN (A3-63) a la resistencia total y a P_E a la velocidad de cada caso
    r = dict(_sav0(d, *a, **k)); Vv = (k.get("V_kn") or d.V_kn) * 0.514444
    r["R_tot_kN"] = r["R_tot_kN"] + DELTA_R_KN; r["PE_kW"] = r["PE_kW"] + DELTA_R_KN * Vv; return r
potencia.savitsky_acotado = _sav_extra
c = T3.c; Lw = c.p.Lw; RHO = 1.025; L = []
def P(s=""): print(s); L.append(s)
D, TK, S = T3.cargar(); cp = D["centros_propuestos_t"]
ROSCA_SIN_MARGEN = [k for k in T3.ROSCA_KEYS if k not in ("margen_de_diseno", "alojamiento_cocina_toilette")]
NUEVOS = D["nuevos_items_para_A4"] + D["nuevos_items_A3_41_para_A4"]   # v6: + 7 items de A3-41 (0,190 t)
ELEC = dict(id="ELEC_HOTEL", nombre="inversor/cargador 3 kVA 20 kg + banco de servicio LiFePO4 24 V 200 Ah (~5 kWh) 50 kg + cables/protecciones 100 A 30 kg (A4-29)", masa_t=0.100, x=3.8, y=0.0, z=1.2)  # junto a sistemas_electricos
W_old_sm = sum(cp[k]["peso_t"] for k in ROSCA_SIN_MARGEN)
P(f"Rosca sin margen y sin habilitacion nueva: {W_old_sm:.3f} t ; margen vigente 15 % = {0.15*W_old_sm:.3f} t (A3 lo reducia a {cp['margen_de_diseno']['peso_t']:.3f} t para absorber 0,391 t)")
NUEVOS = NUEVOS + EXTRAS_MASA
W_nuevo = sum(i["masa_t"] for i in NUEVOS); W_nuevo_e = W_nuevo + ELEC["masa_t"]
P(f"Items nuevos A3-40 + A3-41: {W_nuevo:.3f} t (14 items) + electricidad A4 {ELEC['masa_t']:.3f} t = {W_nuevo_e:.3f} t")

COMB_EXTRA = 0.0   # v7: el tanque de 4 315 L ya viene de layout_A4 (x 2,5-5,05 m); v6 sumaba 67 L aparte   # t (67 L de gasoil, rho 0,85) en el centroide de los tanques de A3 (x 3,76, z 1,44)
def items_rosca(modo):
    it = [(k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"], 0.0) for k in ROSCA_SIN_MARGEN]
    if modo == "ABSORBE":     # propuesta A3: 0,391 t dentro del margen (margen 3,475 t); sin electricidad
        it += [(i["id"], i["masa_t"], i["x"], i["y"], i["z"], 0.0) for i in NUEVOS] + [("margen_de_diseno", cp["margen_de_diseno"]["peso_t"], 8.78, 0.0, 1.75, 0.0)]
    else:                     # SUMA: items + electricidad y margen 15 % recalculado sobre la base nueva
        nu = [(i["id"], i["masa_t"], i["x"], i["y"], i["z"], 0.0) for i in NUEVOS] + [(ELEC["id"], ELEC["masa_t"], ELEC["x"], ELEC["y"], ELEC["z"], 0.0)]
        it += nu; it.append(("margen_de_diseno", 0.15 * (W_old_sm + W_nuevo_e), 8.78, 0.0, 1.75, 0.0))
    return it

def condicion(modo, fc, fr):
    items = items_rosca(modo)
    for k in T3.PERS: items.append((k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"], 0.0))
    items.append((T3.VIV, cp[T3.VIV]["peso_t"] * fc, cp[T3.VIV]["x"], 0.0, cp[T3.VIV]["z"], 0.0))
    for nm, f in [(n, fc) for n in T3.CONSUM] + [(n, fr) for n in T3.RESID]:
        cd = TK[nm].condicion(f); items.append((nm, cd["masa"], cd["LCG"], cd["TCG"], cd["VCG"], cd["rhoIT"]))
    pass   # tanque 4 083 -> 4 315 L utiles (reserva >= 20 %)
    W = sum(i[1] for i in items)
    return dict(W=W, LCG=sum(i[1]*i[2] for i in items)/W, TCG=sum(i[1]*i[3] for i in items)/W, KG=sum(i[1]*i[4] for i in items)/W, FSM=sum(i[5] for i in items), items=items,
                Wr=sum(i[1] for i in items_rosca(modo)))
CONDS = [("Plena carga", 1.0, 1.0), ("Salida", 1.0, 0.0), ("Llegada (10 %)", 0.10, 1.0)]
res = {}
for modo in ("ABSORBE", "SUMA"):
    P(); P(f"=== Cierre, modo {modo} (casco con P1: KMt {c.hidrostaticas(0.98, RHO)['KMt']:.3f} m; LCB 0,98 m = {c.hidrostaticas(0.98, RHO)['LCB']:.3f} m) ===")
    for nm, fc, fr in CONDS:
        cd = condicion(modo, fc, fr); Tm, th = T3.equilibrio(cd["W"], cd["LCG"])
        h = c.hidrostaticas(Tm, RHO, asiento_deg=th); h0 = c.hidrostaticas(Tm, RHO)
        cd.update(T=Tm, th=th, asiento_cm=Lw*np.tan(np.radians(th))*100, dif=cd["LCG"]-h0["LCB"], KMt0=h0["KMt"], KMt=h["KMt"], GM0=h0["KMt"]-cd["KG"], GM=h["KMt"]-cd["KG"],
                  GMc=h["KMt"]-cd["KG"]-cd["FSM"]/cd["W"], Tpp=Tm+(Lw/2)*np.tan(np.radians(th)), Tpr=Tm-(Lw/2)*np.tan(np.radians(th)))
        res[(modo, nm)] = cd
        P(f"{nm:15s} Delta {cd['W']:.3f} t (rosca {cd['Wr']:.3f}) | LCG {cd['LCG']:.3f} m = {cd['LCG']/Lw:.4f} Lw | KG {cd['KG']:.3f} | T(Lw/2) {Tm:.3f} m, asiento {cd['asiento_cm']:+.1f} cm (+popa) Tpp {cd['Tpp']:.3f}/Tpr {cd['Tpr']:.3f} | LCG-LCB {cd['dif']:+.3f} m = {100*cd['dif']/Lw:+.2f} % Lw | KMt sin asiento {cd['KMt0']:.3f}, con asiento {cd['KMt']:.3f} | GMt sin asiento {cd['GM0']:.3f}, con asiento {cd['GM']:.3f}, con SL {cd['GMc']:.3f}")
r0 = res[("SUMA", "Plena carga")]; rA = res[("ABSORBE", "Plena carga")]
P(f"\n  Diferencia SUMA - ABSORBE en plena carga: Delta {r0['W']-rA['W']:+.3f} t ({100*(r0['W']/rA['W']-1):+.2f} %), T {1000*(r0['T']-rA['T']):+.1f} mm, LCG {r0['LCG']-rA['LCG']:+.3f} m, KG {r0['KG']-rA['KG']:+.3f} m")
# --- criterio del margen: cuanto margen queda frente a la incertidumbre de la rosca (sigma 10,3 % de F05) ---
P(f"  Margen de rosca: ABSORBE -> {cp['margen_de_diseno']['peso_t']:.3f} t sobre {W_old_sm+W_nuevo:.3f} t = {100*cp['margen_de_diseno']['peso_t']/(W_old_sm+W_nuevo):.1f} % (< 15 % de A4-08) ; SUMA -> {0.15*(W_old_sm+W_nuevo_e):.3f} t = 15,0 %")
# --- potencia con el casco nuevo ---
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=EPS_EJE_KEEL, eta_G=0.97)
P("\n=== Potencia a 21 kn (Savitsky acotado; mismos parametros que A4-25), Delta/LCG/KG de SUMA plena carga ===")
RHO_G = 0.85; lmn = lambda kW, sf, V: kW*sf/RHO_G/V
pots = {}
for eo in (0.58, 0.62):
    d = replace(d0, eta_o=eo); s = potencia.savitsky_acotado(d, r0["W"], r0["LCG"], r0["KG"]); pf = potencia.potencia_freno(d, s["PE_kW"]); pots[eo] = (s, pf)
    v90 = normativa.velocidad_a_fraccion(d, r0["W"], r0["LCG"], r0["KG"], 1038, 0.90); v90s = normativa.velocidad_a_fraccion(d, r0["W"], r0["LCG"], r0["KG"], 1038, 0.90, servicio=True)
    P(f"  eta_o {eo}: R {s['R_tot_kN']:.1f} kN, P_E {s['PE_kW']:.0f} kW, tau {s['tau']:.2f} gr, P_B calma {pf['PB_calma_kW']:.0f}, serv. {pf['PB_servicio_kW']:.0f}, MCR req. {pf['MCR_adoptada_kW']:.0f} ({100*(pf['MCR_adoptada_kW']/1038-1):+.1f} % vs 1 038), MCR min 4.11 {pf['MCR_min_Ord411_kW']:.0f}; V al 90 % de 1 038 kW: {v90:.1f} kn calma / {v90s:.1f} kn con +15 % mar")
s58, pf58 = pots[0.58]; s62, pf62 = pots[0.62]
q = lmn(pf58["PB_servicio_kW"], 0.215, 21); qe = lmn(pf62["PB_calma_kW"], 0.205, 21)
P(f"  Consumo de diseno {q:.2f} L/MN = {pf58['PB_servicio_kW']*0.215/RHO_G:.0f} L/h ; esperado {qe:.2f} L/MN = {pf62['PB_calma_kW']*0.205/RHO_G:.0f} L/h ({100*pf62['PB_calma_kW']/1038:.0f} % MCR)")
TK_UTIL = TK["COMB_ES"].V_util*1000 + TK["COMB_BR"].V_util*1000
P(f"  Tanque util layout_A4 (COMB_ES+COMB_BR) = {TK_UTIL:.0f} L: autonomia {TK_UTIL/q:.0f} MN diseno ({TK_UTIL/q/1.2:.0f} MN con reserva 20 %); {TK_UTIL/qe:.0f} MN esperado. Requerido 300 MN x 1,2 x {q:.2f} = {300*1.2*q:.0f} L")

# --- reserva de combustible >= 20 % (observacion A7 C0-R07) ---
s0 = pots[0.58][0]
q58 = lmn(pf58["PB_servicio_kW"], 0.215, 21)
for tank in (4083, 4315):
    P(f"  Tanque util {tank} L: consumo 300 MN x {q58:.3f} L/MN = {300*q58:.0f} L -> reserva real {100*(tank/(300*q58)-1):.1f} % ; autonomia {tank/q58:.0f} MN ({tank/q58/1.2:.0f} MN con reserva 20 %)")
P(f"  Adoptado: 4 315 L utiles (tanque largo x 2,5-5,05 m, z2 {TK[chr(67)+chr(79)+chr(77)+chr(66)+chr(95)+chr(69)+chr(83)].z2:.3f} m): reserva {100*(4315/(300*q58)-1):.1f} % (>= 20 %). Con el consumo esperado ({lmn(pf62['PB_calma_kW'],0.205,21):.2f} L/MN): reserva {100*(4315/(300*lmn(pf62['PB_calma_kW'],0.205,21))-1):.0f} %")
# --- Savitsky acotado (Lk = Lw) vs libre ---
P("\n=== Savitsky libre vs acotado (Lk <= Lw) con Delta/LCG/KG de plena carga v8 ===")
d = replace(d0, eta_o=0.58)
sa = potencia.savitsky_acotado(d, r0["W"], r0["LCG"], r0["KG"])
try:
    sl = potencia.savitsky(d, r0["W"], r0["LCG"], r0["KG"])
    P(f"  libre: {sl}")
except Exception as e:
    P(f"  libre: error {e}")
P(f"  acotado: R {sa['R_tot_kN']:.2f} kN, P_E {sa['PE_kW']:.0f} kW, tau {sa['tau']:.2f} gr, lk/lw {sa.get('Lk_Lw', float('nan'))}")
# --- definiciones de calado en plena carga v7 ---
P("\n=== Calados plena carga v8 ===")
c0 = res[("SUMA", "Plena carga")]
h0_ = c.hidrostaticas(c0["T"], RHO, asiento_deg=c0["th"]); 
P(f"  T(Lw/2) {c0['T']:.3f} m ; Tpp {c0['Tpp']:.3f} ; Tpr {c0['Tpr']:.3f} ; asiento {c0['asiento_cm']:+.1f} cm por popa; LCF {h0_.get('LCF', float('nan'))}")
# --- autonomia vs velocidad con Delta/LCG/KG v7 plena carga y 4 315 L (reemplaza la escalada [aprox.] de A3) ---
P("\n=== Autonomia vs V (Savitsky acotado, eta_o 0,58, +15 % mar, sfoc 0,215 (x1,05 si < 60 % MCR [EST, A3]), Delta/LCG/KG v7 plena carga, util 4 315 L) ===")
P(f"{'V kn':>5s} {'R kN':>6s} {'PB serv':>8s} {'%MCR':>5s} {'sfoc':>6s} {'L/h':>5s} {'L/MN':>6s} {'aut MN':>7s} {'c/res 20 %':>10s} {'350 MN: reserva %':>17s}")
for V in (21.0, 19.0, 17.0, 16.0, 15.5, 15.0, 14.0):
    dv = replace(d0, eta_o=0.58, V_kn=V); sv = potencia.savitsky_acotado(dv, r0["W"], r0["LCG"], r0["KG"]); pv = potencia.potencia_freno(dv, sv["PE_kW"])
    pb = pv["PB_servicio_kW"]; fr = pb/1038; sf = 0.215*(1.05 if fr < 0.60 else 1.0); lh = pb*sf/RHO_G; lm = lh/V; au = 4315/lm
    P(f"{V:5.1f} {sv['R_tot_kN']:6.1f} {pb:8.0f} {100*fr:5.0f} {sf:6.3f} {lh:5.0f} {lm:6.2f} {au:7.0f} {au/1.2:10.0f} {100*(4315/(350*lm)-1):17.0f}")
open(os.path.join(OUT, "cierre_v9.txt"), "w", encoding="utf-8").write("\n".join(L))

# --- A4-59: exportes CSV v9 (tanques 4 315 L y condiciones de carga con vidrio 12+12), mismo formato que A3 (tanques_c04_A3.csv / condiciones_carga_c04_A3.csv) ---
import csv
with open(os.path.join(OUT, "tanques_c04_A4_v9.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["tanque","fluido","x1","x2","y1","y2","z1","z2_tope","V_geom_L","V_neto98_L","V_util_L","masa98_t","LCG_m","TCG_m","VCG_m"])
    for k, t in TK.items():
        c98 = t.condicion(1.0)
        w.writerow([k, t.fluido, t.x1, t.x2, t.y1, t.y2, t.z1, round(t.zmax,3), round(t.V_geom*1000,1), round(t.V_neto*1000,1), round(t.V_util*1000,1), round(c98["masa"],3), round(c98["LCG"],3), round(c98["TCG"],3), round(c98["VCG"],3)])
with open(os.path.join(OUT, "condiciones_carga_v9.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["condicion","modo","Delta_t","rosca_t","LCG_m","LCG_sobre_Lw","KG_m","T_m","asiento_cm_(+popa)","Tpp_m","Tpr_m","LCG-LCB_m","LCG-LCB_%Lw","KMt_m","GM_solido_sin_asiento_m","GM_solido_con_asiento_m","GM_corr_SL_m","incluye_vidrio_12+12_t"])
    for (modo, nm), cd in res.items():
        w.writerow([nm, modo, round(cd["W"],3), round(cd["Wr"],3), round(cd["LCG"],3), round(cd["LCG"]/Lw,4), round(cd["KG"],3), round(cd["T"],3), round(cd["asiento_cm"],1), round(cd["Tpp"],3), round(cd["Tpr"],3), round(cd["dif"],3), round(100*cd["dif"]/Lw,2), round(cd["KMt0"],3), round(cd["GM0"],3), round(cd["GM"],3), round(cd["GMc"],3), 0.30])
