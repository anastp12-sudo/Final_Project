"""A4-76  CIERRE v12 (FINAL C0): v11 + A3-104..108 (camas, cocina y toilette BAJO CUBIERTA; TAG a estribor x 11,2-12,0; TAD bolsillo de popa de estribor x 10,3-11,1). Agrega TCG/escora.
Reutiliza la cadena de v9 (ronda2/cierre_v9.py): rosca A3 (arreglo_general.json) + habilitacion + electricidad + vidrio 12+12, margen 15 % sobre la suma (modo SUMA),
tanques 4 315 L (x 2,5-5,15), Savitsky acotado, eta_o 0,58 / margen servicio 15 %.  El casco se escala en su masa (centro x 8,97 / z 1,35 sin cambio, A3-84).
Reproducir: cd calculos/agente4/cierre_v12 && python3 -I cierre_v12.py -> salida/cierre_v12.txt, sensibilidades_v12.csv, condiciones_carga_v12.csv"""
import os, sys, csv
import numpy as np
from dataclasses import replace
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); A3 = os.path.join(A4, "..", "agente3"); OUT = os.path.join(H, "salida"); os.makedirs(OUT, exist_ok=True)
for p in (A3, os.path.join(A4, "tanques"), A4): sys.path.insert(0, p)
import layout_A4 as _LA
_LA.TF_X2 = 5.15; _LA.LUTIL_COMB = 4315.0; _LA.V_GEOM_COMB = _LA.LUTIL_COMB/1000/(_LA.F_ESTR*(_LA.LLEN-_LA.INUTIL))
import c04_cierre_trim as T3
import potencia, normativa
from params import OPCION_B_21M
c = T3.c; Lw = c.p.Lw; RHO = 1.025; RHO_G = 0.85
D, TK, S = T3.cargar(); cp = D["centros_propuestos_t"]
W_CASCO_V9 = 14.333   # casco de v9 (el JSON ya trae 12,5 t desde A3-84)
ROSCA_SIN_MARGEN = [k for k in T3.ROSCA_KEYS if k not in ("margen_de_diseno", "alojamiento_cocina_toilette")]
NUEVOS = D["nuevos_items_para_A4"] + D["nuevos_items_A3_41_para_A4"] + [dict(id="PARABRISAS_VISERA_12+12", masa_t=0.30, x=12.9, y=0.0, z=4.4)]
CP_NEW = cp
import copy, json
# estado previo (v11): JSON de A3 anterior, conservado en entregables/C0/modelo/arreglo/arreglo_general.json (no reescrito por A3-104)
D_OLD = json.load(open(os.path.join(A4, "..", "..", "entregables", "C0", "modelo", "arreglo", "arreglo_general.json"), encoding="utf-8"))
assert [z for z in D_OLD["tanques"] if z["id"] == "TAG"][0]["signo_banda"] == -1
TK_OLD = {t.nombre: t for t in T3.LA.construir_A3(D_OLD)[0]}
CP_OLD = D_OLD["centros_propuestos_t"]
NUEVOS_OLD = D_OLD["nuevos_items_para_A4"] + D_OLD["nuevos_items_A3_41_para_A4"] + [dict(id="PARABRISAS_VISERA_12+12", masa_t=0.30, x=12.9, y=0.0, z=4.4)]
_NEW_IDS = {"TABIQUES_WC", "CAMPANA_DUCTO_COC", "EXTRACTOR_DUCTO_WC", "REVEST_INCOMB_ANAFE", "BOMBA_GRISES_VALV", "COCINA", "TOILETTE"}
ELEC = dict(id="ELEC_HOTEL", masa_t=0.100, x=3.8, y=0.0, z=1.2)
EPS = 7.85 + 1.4
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=EPS, eta_G=0.97)
L = []
def P(s=""): print(s); L.append(s)


# ---------- Ajustes v11 (A3-96/98, tabla de c06_efecto_masas.py). Cada fila (m_v10, x_v10, m_v11, x_v11, z) -> dos items (+nuevo, -viejo): rosca = v10 + delta ----------
# Las masas [EST] de A3 se revisan en el debate (A4-72): se aceptan (ver justificacion) y entran en la SUMA, por lo que el margen 15 % las incrementa.
F11 = [('mastil', .080, 8.70, .080, 8.30, 5.20), ('TAB', .150, 2.75, .150, 3.09, 1.35), ('CO2', .200, 3.00, .200, 3.10, 1.40), ('ESC_AUX', .005, 4.35, .005, 5.30, 1.7),
 ('ESC_ALOJ', .045, 11.20, .045, 11.35, 1.75), ('ESC_SM_herraje', 0, 9.0, .010, 9.80, 2.2), ('ESC_POP', .010, 1.30, .010, 1.20, 2.0), ('butacas1+practicos', .46, 8.80, .46, 8.70, 3.70),
 ('panol_E5', .300, 16.0, .300, 16.10, 1.40), ('ESC_CAD', 0, 18.65, .020, 18.65, 2.55),
 ('techo', 0, 7.65, .020, 7.65, 5.05), ('peldanos', 0, 12.10, .012, 12.10, .95), ('asideros', 0, 9.50, .020, 9.50, 4.60)]
# TAN<->TAG (A3: filas de tanques) NO se ponen aqui: los liquidos salen de TK (tanques A4 regenerados por el JSON v12, layout_A4 corregido para TAG en x 10,3-11,1)
F11_OLD = [('cocina', .095, 7.95, .090, 7.90, 3.40), ('toilette', .045, 7.95, .045, 7.90, 3.35)]
AJ11 = []
for n, m0, x0, m1, x1, z in F11:
    if m1: AJ11.append(("v11+" + n, m1, x1, 0.0, z))
    if m0: AJ11.append(("v11-" + n, -m0, x0, 0.0, z))

AJ11_OLD = list(AJ11)
for n, m0, x0, m1, x1, z in F11_OLD:
    AJ11_OLD += [('v11+' + n, m1, x1, 0.0, z), ('v11-' + n, -m0, x0, 0.0, z)]

def cierre(m_casco, rosca_extra=0.0, fc=1.0, fr=1.0, v12=True, old=False):
    """Condicion (modo SUMA): casco m_casco [t]; rosca_extra = % adicional sobre rosca sin margen (p.ej. 0,10)."""
    cp = CP_OLD if old else CP_NEW; TKx = TK_OLD if old else TK; NU = NUEVOS_OLD if old else NUEVOS
    base = {k: cp[k]["peso_t"] for k in ROSCA_SIN_MARGEN}; base["casco"] = m_casco
    it = [(k, base[k] * (1 + (rosca_extra if k != "casco" else rosca_extra)), cp[k]["x"], 0.0, cp[k]["z"]) for k in ROSCA_SIN_MARGEN]
    it += [(i["id"], i["masa_t"], i["x"], i["y"], i["z"]) for i in NU] + [(ELEC["id"], ELEC["masa_t"], ELEC["x"], ELEC["y"], ELEC["z"])]
    it += (AJ11_OLD if old else AJ11) if v12 else []
    Wsm = sum(i[1] for i in it); it.append(("margen_15", 0.15 * Wsm, 8.78, 0.0, 1.75))
    Wr = sum(i[1] for i in it)
    for k in T3.PERS: it.append((k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"]))
    it.append((T3.VIV, cp[T3.VIV]["peso_t"] * fc, cp[T3.VIV]["x"], 0.0, cp[T3.VIV]["z"]))
    for nm, f in [(n, fc) for n in T3.CONSUM] + [(n, fr) for n in T3.RESID]:
        cd = TKx[nm].condicion(f); it.append((nm, cd["masa"], cd["LCG"], cd["TCG"], cd["VCG"]))
    W = sum(i[1] for i in it)
    LCG = sum(i[1]*i[2] for i in it)/W; KG = sum(i[1]*i[4] for i in it)/W; TCG = sum(i[1]*i[3] for i in it)/W
    Tm, th = T3.equilibrio(W, LCG); h = c.hidrostaticas(Tm, RHO, asiento_deg=th); h0 = c.hidrostaticas(Tm, RHO)
    return dict(W=W, Wr=Wr, LCG=LCG, KG=KG, TCG=TCG, T=Tm, th=th, asiento_cm=Lw*np.tan(np.radians(th))*100, LCB=h0["LCB"], dif=LCG-h0["LCB"], KMt0=h0["KMt"], KMt=h["KMt"],
                GM0=h0["KMt"]-KG, GM=h["KMt"]-KG, Tpp=Tm+(Lw/2)*np.tan(np.radians(th)), Tpr=Tm-(Lw/2)*np.tan(np.radians(th)))

def pot(r, eta_o=0.58, ms=0.15, sfoc=0.215, V=21.0, MCRinst=1102.0):
    d = replace(d0, eta_o=eta_o, margen_servicio=ms, V_kn=V)
    s = potencia.savitsky_acotado(d, r["W"], r["LCG"], r["KG"]); pf = potencia.potencia_freno(d, s["PE_kW"])
    q = pf["PB_servicio_kW"]*sfoc/RHO_G/V; qe = pf["PB_calma_kW"]*0.205/RHO_G/V
    return dict(R=s["R_tot_kN"], PE=s["PE_kW"], tau=s["tau"], PBc=pf["PB_calma_kW"], PBs=pf["PB_servicio_kW"], MCR=pf["MCR_adoptada_kW"], MCRmin=pf["MCR_min_Ord411_kW"],
                q=q, Lh=q*V, qe=qe, Lh_e=qe*V, res=100*(4315/(300*q)-1), aut=4315/q, aut_res=4315/q/1.2, Lreq=300*1.2*q, pct_inst=100*pf["PB_servicio_kW"]/MCRinst)

# ---------- 0. Control: v11 reproducido con el estado anterior (cocina/toilette en cabina, TAG babor x 10,3-11,1, TAD estribor x 11,2-12,0) ----------
r11 = cierre(12.5, old=True); p11 = pot(r11)
P(f"[0] Control v11 (estado previo reconstruido): Delta {r11['W']:.3f} t (v11 34,578), LCG {r11['LCG']:.3f} (8,220), KG {r11['KG']:.4f} (1,874), T {r11['T']:.3f} (0,970), asiento {r11['asiento_cm']:.1f} cm (7,0), TCG {r11['TCG']:+.4f} m")
r12 = cierre(12.5)
P(f"    v12 - v11 (A4): dDelta {r12['W']-r11['W']:+.3f} t ({100*(r12['W']/r11['W']-1):+.2f} %), dLCG {r12['LCG']-r11['LCG']:+.3f} m, dKG {r12['KG']-r11['KG']:+.4f} m, dGMt {r12['GM0']-r11['GM0']:+.3f} m, dT {100*(r12['T']-r11['T']):+.2f} cm | A3: +0,095 t, +0,037 m, -0,0138 m, +0,014 m, +0,12 cm")
sol = [(i["id"], i["masa_t"]) for i in NUEVOS if i["id"] in _NEW_IDS]
P(f"    Masas solidas nuevas/movidas (JSON v12) {sum(m for _, m in sol):.3f} t, menos cocina/toilette viejos 0,140 t, mas viveres 0 -> neto sin margen {sum(m for _, m in sol)-0.140:+.3f} t; con margen 15 % {1.15*(sum(m for _, m in sol)-0.140):+.3f} t")
# ---------- 1. Casos ----------
casos = [("v11 (control, estado previo)", 12.5, 0.0, True), ("v12 DISENO casco 12,5 t", 12.5, 0.0, True), ("casco BAJO 10,9 t", 10.9, 0.0, True), ("casco ALTO 14,3 t", 14.3, 0.0, True),
         ("12,5 t + rosca +10 %", 12.5, 0.10, True), ("14,33 t + rosca +10 %", W_CASCO_V9, 0.10, True)]
R = {}
P("\n[1] Casco y rosca (v12): Delta/KG/T/GMt y potencia (eta_o 0,58, margen servicio 15 %)")
P(f"{'caso':30s} {'rosca':>6s} {'Delta':>6s} {'T m':>6s} {'ast cm':>6s} {'LCG m':>6s} {'KG m':>6s} {'GMt0':>5s} {'R kN':>5s} {'MCRreq':>6s} {'vs1102':>6s} {'L/MN':>5s} {'res %':>5s} {'aut MN':>6s} {'L req':>5s}")
for nm, m, ex, v in casos:
    r = cierre(m, ex, old=nm.startswith('v11')); p = pot(r); R[nm] = (r, p)
    P(f"{nm:30s} {r['Wr']:6.2f} {r['W']:6.2f} {r['T']:6.3f} {r['asiento_cm']:6.1f} {r['LCG']:6.3f} {r['KG']:6.3f} {r['GM0']:5.2f} {p['R']:5.1f} {p['MCR']:6.0f} {100*(p['MCR']/1102-1):+5.1f}% {p['q']:5.2f} {p['res']:5.1f} {p['aut']:6.0f} {p['Lreq']:5.0f}")
P("\n[2] MCR requerida [kW] segun eta_o y casco; instalada 2 x 551 = 1 102 kW")
P(f"{'casco':26s} " + " ".join(f"eta {e:4.2f}" for e in (0.55, 0.58, 0.62, 0.65)))
for nm in ("casco BAJO 10,9 t", "v12 DISENO casco 12,5 t", "casco ALTO 14,3 t", "12,5 t + rosca +10 %"):
    r = R[nm][0]; P(f"{nm:26s} " + " ".join(f"{pot(r, e)['MCR']:8.0f}" for e in (0.55, 0.58, 0.62, 0.65)))
r10 = R["v12 DISENO casco 12,5 t"][0]; p10 = R["v12 DISENO casco 12,5 t"][1]
pe = pot(r10, 0.62); mi, ma = R["casco BAJO 10,9 t"][1], R["casco ALTO 14,3 t"][1]
P(f"\n[3] Consumo a 21 kn: P_B serv {p10['PBs']:.0f} kW ({p10['pct_inst']:.0f} % de 1 102); diseno {p10['q']:.2f} L/MN = {p10['Lh']:.0f} L/h; esperado {pe['qe']:.2f} L/MN = {pe['Lh_e']:.0f} L/h")
P(f"  Necesario 300 MN x 1,2 x q = {p10['Lreq']:.0f} L; tanque 4 315 L -> reserva real {p10['res']:.1f} %; autonomia {p10['aut']:.0f} MN ({p10['aut_res']:.0f} con reserva 20 %). Banda casco: L/MN {mi['q']:.2f}-{ma['q']:.2f}, reserva {mi['res']:.0f}-{ma['res']:.0f} %, aut. {mi['aut']:.0f}-{ma['aut']:.0f} MN")
P("\n[4] Velocidad al 90 % de 1 102 kW, casco 12,5 t v12")
for eo in (0.55, 0.58, 0.62):
    d = replace(d0, eta_o=eo)
    v = normativa.velocidad_a_fraccion(d, r10["W"], r10["LCG"], r10["KG"], 1102, 0.90); vs = normativa.velocidad_a_fraccion(d, r10["W"], r10["LCG"], r10["KG"], 1102, 0.90, servicio=True)
    P(f"  eta_o {eo}: {v:.1f} kn calma / {vs:.1f} kn con +15 % de servicio")
P("\n[5] Condiciones de carga v12 (casco 12,5 t)")
cond = {}
for nm, fc, fr in [("Plena carga", 1.0, 1.0), ("Salida", 1.0, 0.0), ("Llegada (10 %)", 0.10, 1.0)]:
    r = cierre(12.5, 0.0, fc, fr); cond[nm] = r
    P(f"{nm:15s} Delta {r['W']:.3f} t (rosca {r['Wr']:.3f}) | LCG {r['LCG']:.3f} m = {r['LCG']/Lw:.4f} Lw | KG {r['KG']:.3f} | T {r['T']:.3f} m, asiento {r['asiento_cm']:+.1f} cm Tpp {r['Tpp']:.3f}/Tpr {r['Tpr']:.3f} | LCG-LCB {r['dif']:+.3f} m = {100*r['dif']/Lw:+.2f} % Lw | asiento {r['th']:+.2f} gr | KMt {r['KMt0']:.3f} ({r['KMt']:.3f} c/asiento) | GMt {r['GM0']:.3f} / c/asiento {r['GM']:.3f}")
with open(os.path.join(OUT, "condiciones_carga_v12.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["condicion","casco_t","Delta_t","rosca_t","LCG_m","LCG/Lw","KG_m","T_m","asiento_cm_(+popa)","asiento_gr","Tpp_m","Tpr_m","LCG-LCB_%Lw","KMt_m","GMt_sin_asiento_m","GMt_con_asiento_m"])
    for nm, r in cond.items(): w.writerow([nm, 12.5, round(r["W"],3), round(r["Wr"],3), round(r["LCG"],3), round(r["LCG"]/Lw,4), round(r["KG"],3), round(r["T"],3), round(r["asiento_cm"],1), round(r["th"],3), round(r["Tpp"],3), round(r["Tpr"],3), round(100*r["dif"]/Lw,2), round(r["KMt0"],3), round(r["GM0"],3), round(r["GM"],3)])
with open(os.path.join(OUT, "sensibilidades_v12.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["caso","rosca_t","Delta_t","T_m","KG_m","GMt_m","R_kN","MCR_req_kW_eta058","L_MN","reserva_%","autonomia_MN"])
    for nm, (r, p) in R.items(): w.writerow([nm, round(r["Wr"],2), round(r["W"],2), round(r["T"],3), round(r["KG"],3), round(r["GM0"],2), round(p["R"],1), round(p["MCR"]), round(p["q"],2), round(p["res"],1), round(p["aut"])])

# ---------- 6. Tanques v12: volumenes, centros, solapes, huecos ----------
P("\n[6] Tanques v12 (layout_A4.construir_A3 con JSON v12; TAG corregido para x 10,3-11,1)")
P(f"{'tanque':15s} {'x1-x2':>11s} {'y1..y2':>12s} {'z1-z2':>11s} {'V_geom L':>8s} {'util L':>7s} {'LCG':>6s} {'TCG':>6s} {'VCG':>5s} {'masa t':>6s}")
for t in T3.LA.construir_A3(D)[0]:
    cd = TK[t.nombre].condicion(1.0)
    P(f"{t.nombre:15s} {t.x1:5.2f}-{t.x2:5.2f} {t.y1:5.2f}..{t.y2:5.2f} {t.z1:4.2f}-{t.z2:5.3f} {t.V_geom*1000:8.1f} {t.V_util*1000:7.1f} {cd['LCG']:6.3f} {cd['TCG']:6.3f} {cd['VCG']:5.3f} {cd['masa']:6.3f}")
box = {t.nombre: (t.x1, t.x2, t.y1, t.y2, t.z1, t.z2) for t in T3.LA.construir_A3(D)[0]}
for e in D["equipos"]:
    if e["id"] in ("BAT_E","BAT_B","TAB","CO2","PANOL_E4_E","PANOL_E4_B"): box[e["id"]] = (e["x0"], e["x1"], e["y0"], e["y1"], e["z0"], e["z1"])
for e in D["tanques"]:
    if e["id"] in ("TAD","TAN","TAG"): box["ZONA_"+e["id"]] = (e["x0"], e["x1"], (0.55 if e["signo_banda"]>0 else -1.9), (1.9 if e["signo_banda"]>0 else -0.55), 0.0, e["z1"])
def gap(a, b):
    d = [max(a[0]-b[1], b[0]-a[1]), max(a[2]-b[3], b[2]-a[3]), max(a[4]-b[5], b[4]-a[5])]; return max(d)
ks = [k for k in box if not k.startswith("ZONA_")]; ov = []; tight = []
for i in range(len(ks)):
    for j in range(i+1, len(ks)):
        g = gap(box[ks[i]], box[ks[j]])
        if g < 0: ov.append((ks[i], ks[j], g))
        elif g < 0.05: tight.append((ks[i], ks[j], g))
P(f"  Solapes (cajas) entre tanques y equipos de E2/E4: {'NINGUNO' if not ov else ov}")
P(f"  Separaciones < 0,05 m: {[(a,b,round(g,3)) for a,b,g in tight]}")
for nm in ("AGUA_DULCE","AGUAS_NEGRAS","AGUAS_GRISES"):
    b = box[nm]; z = "ZONA_"+{"AGUA_DULCE":"TAD","AGUAS_NEGRAS":"TAN","AGUAS_GRISES":"TAG"}[nm]; zb = box[z]
    dentro = b[0] >= zb[0]-1e-9 and b[1] <= zb[1]+1e-9 and b[4] >= 0 and b[5] <= zb[5]+1e-9
    P(f"  {nm}: dentro de su zona A3 [{zb[0]:.1f}-{zb[1]:.1f}]: {dentro}; tope z {b[5]:.3f} < base cucheta 1,00 (hueco {1.0-b[5]:.3f} m); largo {b[1]-b[0]:.2f} m (zona {zb[1]-zb[0]:.2f} m)")
for nm in ("COMB_ES","COMB_BR"):
    P(f"  {nm}: tope z {box[nm][5]:.3f}; hueco a viga de cubierta (A3: tapa 1,857 -> >= 0,50 m): {1.857-box[nm][5]:+.3f} m de margen sobre la tapa; sin cambio vs v10 (E2 no cambia en z)")
P("  Hueco >= 0,50 m sobre tanques: aplica solo al combustible (E2, sin cambio: ver C0-15); TAD/TAN/TAG son de agua/sanitarios bajo cuchetas (hueco 0,16-0,32 m a la base de cucheta, inspeccion por boca de hombre en cara de pasillo, no por arriba).")
open(os.path.join(OUT, "cierre_v12.txt"), "w", encoding="utf-8").write("\n".join(L))

# ---------- 7. Balance transversal (A4-76): TCG y escora por asimetria de tanques y solidos ----------
import itertools
P("\n[7] Balance transversal v12 (casco 12,5 t). tan(escora) = TCG / GMt_corregido (GMt sin asiento; FSM de tanques parciales)")
def carga_trans(fc, fr, sani, comb_BR_frac=None, old=False):
    """sani = (f_TAD, f_TAN, f_TAG) llenados; combustible simetrico (fc) salvo comb_BR_frac (llenado del tanque de BR, ES = fc)."""
    TKx = TK_OLD if old else TK; cp = CP_OLD if old else CP_NEW; NU = NUEVOS_OLD if old else NUEVOS
    base = {k: cp[k]["peso_t"] for k in ROSCA_SIN_MARGEN}; base["casco"] = 12.5
    it = [(k, base[k], cp[k]["x"], 0.0, cp[k]["z"]) for k in ROSCA_SIN_MARGEN]
    it += [(i["id"], i["masa_t"], i["x"], i["y"], i["z"]) for i in NU] + [(ELEC["id"], ELEC["masa_t"], ELEC["x"], ELEC["y"], ELEC["z"])] + (AJ11_OLD if old else AJ11)
    Wsm = sum(i[1] for i in it); it.append(("margen_15", 0.15 * Wsm, 8.78, 0.0, 1.75))
    for k in T3.PERS: it.append((k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"]))
    it.append((T3.VIV, cp[T3.VIV]["peso_t"] * fc, cp[T3.VIV]["x"], 0.0, cp[T3.VIV]["z"]))
    fs = 0.0
    fr_ = dict(AGUA_DULCE=sani[0], AGUAS_NEGRAS=sani[1], AGUAS_GRISES=sani[2], ACEITE_LIMPIO=fc, ACEITE_SUCIO=fr, SENTINAS_LODOS=fr, COMB_ES=fc, COMB_BR=fc if comb_BR_frac is None else comb_BR_frac)
    for nm, f in fr_.items():
        cd = TKx[nm].condicion(f); it.append((nm, cd["masa"], cd["LCG"], cd["TCG"], cd["VCG"])); fs += cd["rhoIT"]
    W = sum(i[1] for i in it); TCG = sum(i[1]*i[3] for i in it)/W; KG = sum(i[1]*i[4] for i in it)/W; LCG = sum(i[1]*i[2] for i in it)/W
    Tm, th = T3.equilibrio(W, LCG); KMt = c.hidrostaticas(Tm, RHO)["KMt"]
    GMc = KMt - KG - fs/W
    return dict(W=W, TCG=TCG, KG=KG, GMc=GMc, FSM=fs, escora=np.degrees(np.arctan(TCG/GMc)), momento=W*TCG)
sol = carga_trans(1.0, 1.0, (0, 0, 0), None)   # referencia: solo los tanques de E4 vacios
r_v11 = carga_trans(1.0, 1.0, (1, 1, 1), old=True)
r_v12 = carga_trans(1.0, 1.0, (1, 1, 1))
P(f"  v11 (TAD E x 11,2-12,0; TAG B; TAN B) plena carga: TCG {r_v11['TCG']:+.4f} m, momento {r_v11['momento']:+.2f} t m, escora {r_v11['escora']:+.3f} gr (GMt corr. {r_v11['GMc']:.3f})")
P(f"  v12 (TAD E x 10,3-11,1; TAG E; TAN B) plena carga:  TCG {r_v12['TCG']:+.4f} m, momento {r_v12['momento']:+.2f} t m, escora {r_v12['escora']:+.3f} gr (GMt corr. {r_v12['GMc']:.3f}) | A3: TCG +0,0074 m, +0,15 gr")
P(f"  Solidos solos (tanques de E4 vacios, combustible simetrico): TCG {sol['TCG']:+.4f} m, momento {sol['momento']:+.2f} t m, escora {sol['escora']:+.3f} gr")
P("  Matriz de llenados (TAD, TAN, TAG) x (combustible 100 % / 10 % simetrico; residuos 100 % / 0 %): todas las combinaciones")
P(f"  {'TAD TAN TAG':>12s} {'comb':>5s} {'W t':>7s} {'TCG m':>8s} {'mom t m':>8s} {'GMt corr':>8s} {'escora gr':>9s}")
worst = (0, None); filas = []
for sani in itertools.product((0.0, 0.5, 1.0), repeat=3):
    for fc in (1.0, 0.10):
        r = carga_trans(fc, 1.0 if sani[1] > 0 else 0.0, sani)
        filas.append((sani, fc, r))
        if abs(r["escora"]) > abs(worst[0]): worst = (r["escora"], (sani, fc, r))
for sani, fc, r in filas:
    if sani in [(1,0,1),(1,0,0),(0,1,0),(1,1,1),(0,0,0),(1,1,0),(0.5,0.5,0.5),(1,0.0,0.5)] and True:
        P(f"  {str(sani):>12s} {fc:5.2f} {r['W']:7.3f} {r['TCG']:+8.4f} {r['momento']:+8.2f} {r['GMc']:8.3f} {r['escora']:+9.3f}")
sw, fw, rw = worst[1]; P(f"  PEOR de las 54 combinaciones: tanques (TAD,TAN,TAG) {sw}, combustible {fw:.2f}: TCG {rw['TCG']:+.4f} m, escora {rw['escora']:+.3f} gr, GMt corr. {rw['GMc']:.3f} m")
# combustible desbalanceado: un lado 100 %, el otro 10 % (peor operativo si no se alterna)
rd = carga_trans(1.0, 1.0, (1, 0, 1), comb_BR_frac=0.10)
rd2 = carga_trans(1.0, 1.0, (0, 1, 0), comb_BR_frac=1.0)
P(f"  Combustible desbalanceado (ES 100 %, BR 10 %) + TAD,TAG llenos, TAN vacio: TCG {rd['TCG']:+.4f} m, escora {rd['escora']:+.2f} gr (v11 mismo caso: ver [7b])")
rdv = carga_trans(1.0, 1.0, (1, 0, 0), comb_BR_frac=0.10, old=True); rdn = carga_trans(1.0, 1.0, (1, 0, 1), comb_BR_frac=0.10, old=True)
P(f"  [7b] v11 desbalanceado (TAD E, TAN 0, TAG 0 / TAG llena en B) : escora {rdv['escora']:+.2f} / {rdn['escora']:+.2f} gr")
# simetrizacion
LIM = 1.0
mom_E4_tanques = {n: TK[n].condicion(1.0)["masa"] * TK[n].condicion(1.0)["TCG"] for n in ("AGUA_DULCE", "AGUAS_NEGRAS", "AGUAS_GRISES")}
P(f"  Momentos transversales de los tanques de E4 llenos [t m]: {{{', '.join(f'{k} {v:+.3f}' for k, v in mom_E4_tanques.items())}}}; solidos E4/otros (de la diferencia): {sol['momento']:+.2f} t m")
mom_necesario = r_v12["momento"]
P(f"  Para anular el TCG de la peor combinacion ({rw['momento']:+.2f} t m) bastaria un lastre/estiba de {abs(rw['momento'])/ 1.2:.3f} t a y = {-np.sign(rw['momento'])*1.2:+.1f} m (p.ej. el pañol libre de babor x 10,3-11,2)")
P(f"  Criterio de escora estatica adoptado [EST A4]: <= 1,0 gr con carga y tanques arbitrarios (Ord. 4-17 no fija un valor para escora estatica; ver pedidos A2). Peor v12 {abs(rw['escora']):.2f} gr -> {'CUMPLE' if abs(rw['escora']) <= LIM else 'NO CUMPLE'}")
with open(os.path.join(OUT, "balance_transversal_v12.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["f_TAD","f_TAN","f_TAG","f_combustible","W_t","TCG_m","momento_t_m","GMt_corr_m","escora_gr"])
    for sani, fc, r in filas: w.writerow([*sani, fc, round(r["W"],3), round(r["TCG"],4), round(r["momento"],3), round(r["GMc"],3), round(r["escora"],3)])
open(os.path.join(OUT, "cierre_v12.txt"), "w", encoding="utf-8").write("\n".join(L))
