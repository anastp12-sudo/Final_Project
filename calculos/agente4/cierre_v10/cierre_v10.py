"""A4-69  CIERRE v10 (FINAL C0): v9 con casco Al 12,5 t (banda 10,9-14,3 t; A3-84) y potencia instalada 2 x 551 kW (A3-85).
Reutiliza la cadena de v9 (ronda2/cierre_v9.py): rosca A3 (arreglo_general.json) + habilitacion + electricidad + vidrio 12+12, margen 15 % sobre la suma (modo SUMA),
tanques 4 315 L (x 2,5-5,15), Savitsky acotado, eta_o 0,58 / margen servicio 15 %.  El casco se escala en su masa (centro x 8,97 / z 1,35 sin cambio, A3-84).
Reproducir: cd calculos/agente4/cierre_v10 && python3 -I cierre_v10.py -> salida/cierre_v10.txt, sensibilidades_v10.csv, condiciones_carga_v10.csv"""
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
W_CASCO_V9 = cp["casco"]["peso_t"]
ROSCA_SIN_MARGEN = [k for k in T3.ROSCA_KEYS if k not in ("margen_de_diseno", "alojamiento_cocina_toilette")]
NUEVOS = D["nuevos_items_para_A4"] + D["nuevos_items_A3_41_para_A4"] + [dict(id="PARABRISAS_VISERA_12+12", masa_t=0.30, x=12.9, y=0.0, z=4.4)]
ELEC = dict(id="ELEC_HOTEL", masa_t=0.100, x=3.8, y=0.0, z=1.2)
EPS = 7.85 + 1.4
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=EPS, eta_G=0.97)
L = []
def P(s=""): print(s); L.append(s)

def cierre(m_casco, rosca_extra=0.0, fc=1.0, fr=1.0):
    """Condicion (modo SUMA): casco m_casco [t]; rosca_extra = % adicional sobre rosca sin margen (p.ej. 0,10)."""
    base = {k: cp[k]["peso_t"] for k in ROSCA_SIN_MARGEN}; base["casco"] = m_casco
    it = [(k, base[k] * (1 + (rosca_extra if k != "casco" else rosca_extra)), cp[k]["x"], 0.0, cp[k]["z"]) for k in ROSCA_SIN_MARGEN]
    it += [(i["id"], i["masa_t"], i["x"], i["y"], i["z"]) for i in NUEVOS] + [(ELEC["id"], ELEC["masa_t"], ELEC["x"], ELEC["y"], ELEC["z"])]
    Wsm = sum(i[1] for i in it); it.append(("margen_15", 0.15 * Wsm, 8.78, 0.0, 1.75))
    Wr = sum(i[1] for i in it)
    for k in T3.PERS: it.append((k, cp[k]["peso_t"], cp[k]["x"], 0.0, cp[k]["z"]))
    it.append((T3.VIV, cp[T3.VIV]["peso_t"] * fc, cp[T3.VIV]["x"], 0.0, cp[T3.VIV]["z"]))
    for nm, f in [(n, fc) for n in T3.CONSUM] + [(n, fr) for n in T3.RESID]:
        cd = TK[nm].condicion(f); it.append((nm, cd["masa"], cd["LCG"], cd["TCG"], cd["VCG"]))
    W = sum(i[1] for i in it)
    LCG = sum(i[1]*i[2] for i in it)/W; KG = sum(i[1]*i[4] for i in it)/W
    Tm, th = T3.equilibrio(W, LCG); h = c.hidrostaticas(Tm, RHO, asiento_deg=th); h0 = c.hidrostaticas(Tm, RHO)
    return dict(W=W, Wr=Wr, LCG=LCG, KG=KG, T=Tm, th=th, asiento_cm=Lw*np.tan(np.radians(th))*100, LCB=h0["LCB"], dif=LCG-h0["LCB"], KMt0=h0["KMt"], KMt=h["KMt"],
                GM0=h0["KMt"]-KG, GM=h["KMt"]-KG, Tpp=Tm+(Lw/2)*np.tan(np.radians(th)), Tpr=Tm-(Lw/2)*np.tan(np.radians(th)))

def pot(r, eta_o=0.58, ms=0.15, sfoc=0.215, V=21.0, MCRinst=1102.0):
    d = replace(d0, eta_o=eta_o, margen_servicio=ms, V_kn=V)
    s = potencia.savitsky_acotado(d, r["W"], r["LCG"], r["KG"]); pf = potencia.potencia_freno(d, s["PE_kW"])
    q = pf["PB_servicio_kW"]*sfoc/RHO_G/V; qe = pf["PB_calma_kW"]*0.205/RHO_G/V
    return dict(R=s["R_tot_kN"], PE=s["PE_kW"], tau=s["tau"], PBc=pf["PB_calma_kW"], PBs=pf["PB_servicio_kW"], MCR=pf["MCR_adoptada_kW"], MCRmin=pf["MCR_min_Ord411_kW"],
                q=q, Lh=q*V, qe=qe, Lh_e=qe*V, res=100*(4315/(300*q)-1), aut=4315/q, aut_res=4315/q/1.2, Lreq=300*1.2*q, pct_inst=100*pf["PB_servicio_kW"]/MCRinst)

# ---------- 0. Verificacion de reproduccion de v9 (casco 14,33 t) ----------
r9 = cierre(W_CASCO_V9); p9 = pot(r9)
P(f"[0] Reproduccion v9: casco {W_CASCO_V9:.3f} t -> Delta {r9['W']:.3f} t (v9: 36,597), KG {r9['KG']:.3f} (1,837), T {r9['T']:.3f} (0,998), MCR req. {p9['MCR']:.0f} kW (1 078), R {p9['R']:.1f} kN (43,0)")
assert abs(r9["W"]-36.597) < 0.01 and abs(p9["MCR"]-1078) < 2

# ---------- 1. Caso de diseno v10 y bandas ----------
casos = [("v9 (casco 14,33 t, referencia)", W_CASCO_V9, 0.0), ("casco BAJO 10,9 t", 10.9, 0.0), ("v10 DISENO casco 12,5 t", 12.5, 0.0), ("casco ALTO 14,3 t", 14.3, 0.0),
         ("12,5 t + rosca +10 %", 12.5, 0.10), ("14,33 t + rosca +10 %", W_CASCO_V9, 0.10)]
R = {}
P("\n[1] Casco y rosca: Delta/KG/T/GMt y potencia (eta_o 0,58, margen servicio 15 %)")
P(f"{'caso':34s} {'rosca':>6s} {'Delta':>6s} {'T m':>6s} {'ast cm':>6s} {'LCG m':>6s} {'KG m':>6s} {'GMt0':>5s} {'R kN':>5s} {'MCRreq':>6s} {'vs1102':>6s} {'L/MN':>5s} {'res %':>5s} {'aut MN':>6s} {'L req':>5s}")
for nm, m, ex in casos:
    r = cierre(m, ex); p = pot(r); R[nm] = (r, p)
    P(f"{nm:34s} {r['Wr']:6.2f} {r['W']:6.2f} {r['T']:6.3f} {r['asiento_cm']:6.1f} {r['LCG']:6.3f} {r['KG']:6.3f} {r['GM0']:5.2f} {p['R']:5.1f} {p['MCR']:6.0f} {100*(p['MCR']/1102-1):+5.1f}% {p['q']:5.2f} {p['res']:5.1f} {p['aut']:6.0f} {p['Lreq']:5.0f}")

# ---------- 2. eta_o x casco ----------
P("\n[2] MCR requerida [kW] segun eta_o y casco (margen servicio 15 %); instalada 2 x 551 = 1 102 kW")
P(f"{'casco':26s} " + " ".join(f"eta {e:4.2f}" for e in (0.55, 0.58, 0.62, 0.65)))
for nm in ("casco BAJO 10,9 t", "v10 DISENO casco 12,5 t", "casco ALTO 14,3 t", "12,5 t + rosca +10 %"):
    r = R[nm][0]; P(f"{nm:26s} " + " ".join(f"{pot(r, e)['MCR']:8.0f}" for e in (0.55, 0.58, 0.62, 0.65)))
r10 = R["v10 DISENO casco 12,5 t"][0]; p10 = R["v10 DISENO casco 12,5 t"][1]

# ---------- 3. Consumo, autonomia, tanque a 21 kn (diseno) ----------
P("\n[3] Consumo y autonomia a 21 kn, casco 12,5 t (diseno: eta_o 0,58, margen 15 %, sfoc 0,215; esperado: eta_o 0,62, calma, sfoc 0,205)")
pe = pot(r10, 0.62)
P(f"  P_B servicio {p10['PBs']:.0f} kW ({p10['pct_inst']:.0f} % de 1 102 kW); consumo diseno {p10['q']:.2f} L/MN = {p10['Lh']:.0f} L/h ; esperado (eta_o 0,62) {pe['qe']:.2f} L/MN = {pe['Lh_e']:.0f} L/h ({100*pe['PBc']/1102:.0f} % MCR inst.)")
P(f"  Combustible necesario 300 MN x 1,2 x {p10['q']:.2f} = {p10['Lreq']:.0f} L utiles ; tanque 4 315 L utiles -> reserva real {p10['res']:.1f} % ; autonomia {p10['aut']:.0f} MN ({p10['aut_res']:.0f} MN con reserva 20 %)")
P(f"  Tanque con casco 14,33 t (v9): reserva {R['v9 (casco 14,33 t, referencia)'][1]['res']:.1f} %; peor caso 14,33 t + rosca +10 %: {R['14,33 t + rosca +10 %'][1]['res']:.1f} % (< 20 %: se compensa solo con tanque mayor o V menor)")
P(f"  ¿Cambia el tanque con 551 kW? NO: el consumo depende de P_B demandada (R, Delta), no de la nominal; 4 315 L se mantiene (reserva sube de 23,1 a {p10['res']:.1f} %). El rating solo cambia el sfoc de carga parcial si %MCR < 60 %: {p10['pct_inst']:.0f} % -> sin penalizacion.")
mi, ma = R["casco BAJO 10,9 t"][1], R["casco ALTO 14,3 t"][1]
P(f"  Banda por casco: L/MN {mi['q']:.2f}-{ma['q']:.2f}; reserva {mi['res']:.0f}-{ma['res']:.0f} %; autonomia {mi['aut']:.0f}-{ma['aut']:.0f} MN")
# velocidad al 90 % de 1102 kW (Ord. 4.11) y V maxima
P("\n[4] Velocidad al 90 % de MCR instalada (1 102 kW), casco 12,5 t")
for eo in (0.55, 0.58, 0.62):
    d = replace(d0, eta_o=eo)
    v = normativa.velocidad_a_fraccion(d, r10["W"], r10["LCG"], r10["KG"], 1102, 0.90); vs = normativa.velocidad_a_fraccion(d, r10["W"], r10["LCG"], r10["KG"], 1102, 0.90, servicio=True)
    P(f"  eta_o {eo}: {v:.1f} kn calma / {vs:.1f} kn con +15 % de servicio")
# ---------- 5. Condiciones de carga v10 ----------
P("\n[5] Condiciones de carga v10 (casco 12,5 t)")
cond = {}
for nm, fc, fr in [("Plena carga", 1.0, 1.0), ("Salida", 1.0, 0.0), ("Llegada (10 %)", 0.10, 1.0)]:
    r = cierre(12.5, 0.0, fc, fr); cond[nm] = r
    P(f"{nm:15s} Delta {r['W']:.3f} t (rosca {r['Wr']:.3f}) | LCG {r['LCG']:.3f} m = {r['LCG']/Lw:.4f} Lw | KG {r['KG']:.3f} | T {r['T']:.3f} m, asiento {r['asiento_cm']:+.1f} cm (+popa) Tpp {r['Tpp']:.3f}/Tpr {r['Tpr']:.3f} | LCG-LCB {r['dif']:+.3f} m = {100*r['dif']/Lw:+.2f} % Lw | asiento {r['th']:+.2f} gr | KMt {r['KMt0']:.3f} (con asiento {r['KMt']:.3f}) | GMt {r['GM0']:.3f} / con asiento {r['GM']:.3f}")
with open(os.path.join(OUT, "condiciones_carga_v10.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["condicion","casco_t","Delta_t","rosca_t","LCG_m","LCG/Lw","KG_m","T_m","asiento_cm_(+popa)","asiento_gr","Tpp_m","Tpr_m","LCG-LCB_%Lw","KMt_m","GMt_sin_asiento_m","GMt_con_asiento_m"])
    for nm, r in cond.items(): w.writerow([nm, 12.5, round(r["W"],3), round(r["Wr"],3), round(r["LCG"],3), round(r["LCG"]/Lw,4), round(r["KG"],3), round(r["T"],3), round(r["asiento_cm"],1), round(r["th"],3), round(r["Tpp"],3), round(r["Tpr"],3), round(100*r["dif"]/Lw,2), round(r["KMt0"],3), round(r["GM0"],3), round(r["GM"],3)])
with open(os.path.join(OUT, "sensibilidades_v10.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["caso","rosca_t","Delta_t","T_m","KG_m","GMt_m","R_kN","MCR_req_kW_eta058","L_MN","reserva_%","autonomia_MN"])
    for nm, (r, p) in R.items(): w.writerow([nm, round(r["Wr"],2), round(r["W"],2), round(r["T"],3), round(r["KG"],3), round(r["GM0"],2), round(p["R"],1), round(p["MCR"]), round(p["q"],2), round(p["res"],1), round(p["aut"])])
open(os.path.join(OUT, "cierre_v10.txt"), "w", encoding="utf-8").write("\n".join(L))
open(os.path.join(OUT, "cierre_v10.txt"), "a", encoding="utf-8").write(f"\n[6] P_E diseno 12,5 t: {p10['PE']:.0f} kW, tau {p10['tau']:.2f} gr, P_B calma {p10['PBc']:.0f}")
print(f"PE {p10['PE']:.0f} tau {p10['tau']:.2f} PBc {p10['PBc']:.0f}")
