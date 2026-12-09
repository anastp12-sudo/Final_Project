"""A4-174  CIERRE v14 (parte 1): pesos, centros e hidrostatica CON TUNEL de las 20 condiciones de C1 (L0, C1-C8, E1-E4, H1, I1) con motor real, tunel, helices, motor elevado y casillaje 1,4 t.
Reproducir: cd calculos/agente4/cierre_v14 && python3 -I a4_174_pesos_condiciones_v14.py  (~5-10 min)  -> salida/a4_174.txt, condiciones_v14.csv, condiciones_v14.json
Cadena = c1_condiciones.py (A4-99; modo SUMA: margen 15 % sobre la rosca sin margen) + CAMBIOS v14:
  (1) motor+reductor REAL: D16 MH + ZF 2050 A 2 x (1 624..1 750 + 350) = 3,95..4,20 t vs 2,958 t de C0 -> +1,10 t central (rango +0,99..+1,24; F49/F50, pesos secos [NV]); x 7,75; z 1,299 + 0,03 (motor elevado 0,03 m, A3-190);
  (2) tunel +0,161 t (x 1,38; z 0,66) y helices D 1,00 Z 5 vs D 0,90 +0,040 t (x 1,30; z 0,237): A3-188 [EST +-30 %] (suma 0,20 t);
  (3) casco con VACIO del tunel (CascoTunel de A3, solo lectura; d/D 4 %, alfa 12 gr, p 15 %): equilibrio de T y asiento a Delta y LCG dados (n = 801 estaciones; v13 usaba n = 121: +0,6 cm de asiento).
Sin regresiones (R2 n/a): suma de pesos + hidrostatica de casco.py. [EST] = supuesto sin fuente (orden de magnitud)."""
import os, sys, csv, copy, json, math
import numpy as np
from scipy.optimize import fsolve
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); A3 = os.path.join(A4, "..", "agente3"); OUT = os.path.join(H, "salida"); os.makedirs(OUT, exist_ok=True)
for p in (A3, os.path.join(A4, "tanques"), A4): sys.path.insert(0, p)
import layout_A4 as _LA
_LA.TF_X2 = 5.15; _LA.LUTIL_COMB = 4315.0; _LA.V_GEOM_COMB = _LA.LUTIL_COMB/1000/(_LA.F_ESTR*(_LA.LLEN-_LA.INUTIL))
import c04_cierre_trim as T3
import casco as C
from c2_187_tunel_geom import Tunel, CascoTunel
import c2_180_geom as GM
RHO = 1.025
cc = C.Casco(C.cargar_params()); T3.c = cc; Lw = cc.p.Lw
assert abs(cc.p.p_c - 1.3) < 1e-9
Y = 1.10
DD = float(os.environ.get("DD", "0.04"))                     # d/D del tunel adoptado (A4-175)
Dt = 1.00*(1+2*DD); HUB = GM.zfondo(GM.XH, Y) + (0.15-0.5)*Dt     # p 15 % de D_t
tun = Tunel(D=1.00, dD=DD, hub_z=HUB, y=Y, x_full=1.85, alfa=12.0); c3 = CascoTunel(tun)
D, TK, S = T3.cargar(); cp0 = D["centros_propuestos_t"]            # JSON v14 de A3 (fondeo x 16,008; seguridad x 16,0; motor 4,058 t; lineas 1,105 t; margen 3,057 t)
CP13 = json.load(open(os.path.join(H, "ag_v13_snapshot.json"), encoding="utf-8"))["centros_propuestos_t"]   # JSON v13 (git a13aeb2): base de los escenarios heredados V13/V14/V14C/V14F de A4-174
ROSCA_SIN_MARGEN = [k for k in T3.ROSCA_KEYS if k not in ("margen_de_diseno", "alojamiento_cocina_toilette")]
NUEVOS = D["nuevos_items_para_A4"] + D["nuevos_items_A3_41_para_A4"] + [dict(id="PARABRISAS_VISERA_12+12", masa_t=0.30, x=12.9, y=0.0, z=4.4)]
ELEC = dict(id="ELEC_HOTEL", masa_t=0.100, x=3.8, y=0.0, z=1.2)
F11 = [('mastil', .080, 8.70, .080, 8.30, 5.20), ('TAB', .150, 2.75, .150, 3.09, 1.35), ('CO2', .200, 3.00, .200, 3.10, 1.40), ('ESC_AUX', .005, 4.35, .005, 5.30, 1.7),
 ('ESC_ALOJ', .045, 11.20, .045, 11.35, 1.75), ('ESC_SM_herraje', 0, 9.0, .010, 9.80, 2.2), ('ESC_POP', .010, 1.30, .010, 1.20, 2.0), ('butacas1+practicos', .46, 8.80, .46, 8.70, 3.70),
 ('panol_E5', .300, 16.0, .300, 16.10, 1.40), ('ESC_CAD', 0, 18.65, .020, 18.65, 2.55), ('techo', 0, 7.65, .020, 7.65, 5.05), ('peldanos', 0, 12.10, .012, 12.10, .95), ('asideros', 0, 9.50, .020, 9.50, 4.60)]
AJ11 = []
for n, m0, x0, m1, x1, z in F11:
    if m1: AJ11.append(("v11+" + n, m1, x1, 0.0, z))
    if m0: AJ11.append(("v11-" + n, -m0, x0, 0.0, z))
CAS = (1.4, 10.0, 4.5); Z_SENT = 3.75; Z_PIE = 0.90; M_PRAC, M_TRIP = 0.095, 0.085
BUT = {b["id"]: ((b["x_respaldo"]+b["x_frente"])/2, b["yc"]) for b in D["cabina"]["butacas"]}
PRAC = [f"P{i}" for i in range(1, 9)]; TRIP = ["T1", "T2", "T3"]
perfil = D["cubierta"]["perfil"]
def cub(x, k): return float(np.interp(x, [p["x"] for p in perfil], [p[k] for p in perfil]))
# ---- opciones de escenario ----
V13 = dict(legacy=True, dM=0.0, dz_mot=0.0, tun_w=0.0, hel_w=0.0, margen="SUMA", ancla_x=16.0, seg_x=15.0, tunel=False)
V14 = dict(legacy=True, dM=1.10, dz_mot=0.03, tun_w=0.161, hel_w=0.040, margen="SUMA", ancla_x=16.0, seg_x=15.0, tunel=True)          # sin compensar
V14C = dict(V14, ancla_x=18.2, seg_x=float(os.environ.get("SEG_X", "16.0")))                                                                                  # con corrimientos de equipos (propuesta; A4-181: seg_x 16,0 por A3-193 aceptada; SEG_X=17.0 reproduce A4-174 original)
V14F = dict(V14, margen="FIJO")
V14A = dict(legacy=False, dM=0.0, dz_mot=0.0, tun_w=0.0, hel_w=0.0, margen="SUMA", ancla_x=None, seg_x=None, tunel=True)   # A4-181: usa el JSON v14 de A3 TAL CUAL (ya trae motor, tunel, helices, fondeo 18,2 y seguridad 16,0)                                                                                              # margen 2,862 t fijo (absorbe motor y tunel)
def items_base(op):
    cp = copy.deepcopy(CP13 if op["legacy"] else cp0); cp["superestructura"] = dict(peso_t=CAS[0], x=CAS[1], z=CAS[2])
    f = cp["equipo_cubierta_fondeo_defensas"]
    if op["legacy"]:
        assert abs(f["x"] - 14.654) < 1e-3
        m = f["peso_t"]; X_MOV = 16.0; f["x"] = (0.25*12.5 + 0.4*op["ancla_x"])/m                       # 0,25 t fijas a x 12,5 + 0,4 t moviles a x ancla_x
        mm = cp["maquinaria_motores_y_reductores"]; mm["peso_t"] += op["dM"]; mm["z"] = (2.958*mm["z"] + op["dM"]*mm["z"])/(2.958+op["dM"]) + op["dz_mot"]
    else: assert abs(f["x"] - 16.008) < 1e-3 and abs(cp["maquinaria_motores_y_reductores"]["peso_t"] - 4.058) < 1e-6, "arreglo_general.json no es v14"
    base = {k: cp[k]["peso_t"] for k in ROSCA_SIN_MARGEN}; base["casco"] = 12.5
    it = [(k, base[k], cp[k]["x"], 0.0, cp[k]["z"], 0.0) for k in ROSCA_SIN_MARGEN]
    it += [(i["id"], i["masa_t"], i["x"], i["y"], i["z"], 0.0) for i in NUEVOS] + [(ELEC["id"], ELEC["masa_t"], ELEC["x"], ELEC["y"], ELEC["z"], 0.0)] + [(a, b, c, d, e, 0.0) for a, b, c, d, e in AJ11]
    if op["tun_w"]: it.append(("TUNEL (techo, rails, arbotante, limera, refuerzos) [EST A3-188]", op["tun_w"], 1.38, 0.0, 0.66, 0.0))
    if op["hel_w"]: it.append(("HELICES D 1,00 Z 5 vs D 0,90 [EST A3-188]", op["hel_w"], 1.30, 0.0, HUB, 0.0))
    Wsm = sum(i[1] for i in it)
    marg = 0.15*Wsm if op["margen"] == "SUMA" else 0.15*(Wsm - op["dM"] - op["tun_w"] - op["hel_w"])
    it.append(("margen_15", marg, 8.78, 0.0, 1.75, 0.0))
    return it
def items_carga(op, fc, fr, fracs=None, personas="todas"):
    it = items_base(op); cp = cp0
    sg = (CP13 if op["legacy"] else cp)["equipos de seguridad removibles"] if False else cp0["equipos de seguridad removibles"]
    it.append(("equipos de seguridad removibles", sg["peso_t"], op["seg_x"] if op["seg_x"] is not None else sg["x"], 0.0, sg["z"], 0.0))
    pe = cp["personas y equipaje (11)"]; it.append(("personas y equipaje (11) [agregado v13]", pe["peso_t"], pe["x"], 0.0, pe["z"], 0.0))
    if personas == "tripulacion":
        for p in PRAC: it.append((f"-{p} (practico no a bordo)", -M_PRAC, BUT[p][0], BUT[p][1], Z_SENT, 0.0))
    it.append(("viveres", cp[T3.VIV]["peso_t"]*fc, cp[T3.VIV]["x"], 0.0, cp[T3.VIV]["z"], 0.0))
    F = {n: fc for n in T3.CONSUM}; F.update({n: fr for n in T3.RESID})
    if fracs: F.update(fracs)
    for nm in T3.CONSUM + T3.RESID:
        cd = TK[nm].condicion(F[nm]); it.append((f"TQ {nm} {100*F[nm]:.0f} %", cd["masa"], cd["LCG"], cd["TCG"], cd["VCG"], cd["rhoIT"]))
    return it
def mover(it, ids, destino, etiqueta):
    out = list(it)
    for p, (x, y, z) in zip(ids, destino):
        m = M_PRAC if p.startswith("P") else M_TRIP
        out.append((f"-{p} butaca ({etiqueta})", -m, BUT[p][0], BUT[p][1], Z_SENT, 0.0)); out.append((f"+{p} {etiqueta}", m, x, y, z, 0.0))
    return out
def borde(x, banda=+1): return (x, banda*(cub(x, "semimanga_cub")-0.45), cub(x, "z_cub")+Z_PIE)
B_PROA = [borde(x) for x in (14.0, 14.6, 15.2, 15.8, 16.4, 14.3, 14.9, 15.5)]; B_POP = [borde(x) for x in (1.2, 1.6, 2.0, 1.4, 1.8, 2.2, 1.0, 1.5)]
def conds(op):
    C_ = []
    add = lambda i, nm, it: C_.append((i, nm, it))
    add("L0", "Rosca (referencia)", [i for i in items_carga(op, 0, 0, personas="tripulacion") if not (i[0].startswith("TQ") or i[0] in ("viveres", "equipos de seguridad removibles") or "personas" in i[0] or i[0].startswith("-"))])
    add("C1", "Plena carga 8+3, consumibles 100 %, residuos 100 %", items_carga(op, 1.0, 1.0))
    add("C2", "Salida con practicos, residuos 0 %", items_carga(op, 1.0, 0.0))
    add("C3", "Salida solo tripulacion", items_carga(op, 1.0, 0.0, personas="tripulacion"))
    add("C4", "Media carga 50/50", items_carga(op, 0.5, 0.5))
    add("C5", "Llegada con practicos, consumibles 10 %", items_carga(op, 0.10, 1.0))
    add("C6", "Llegada solo tripulacion, 10 %", items_carga(op, 0.10, 1.0, personas="tripulacion"))
    add("C7", "Ligera: rosca + 3 trip. + equipos, tanques vacios", items_carga(op, 0.0, 0.0, personas="tripulacion"))
    fmax = {}
    for nm in T3.CONSUM + T3.RESID: fmax[nm] = float(max(np.linspace(0.05, 0.95, 91), key=lambda f: TK[nm].condicion(f)["rhoIT"]))
    add("C8", "SL maxima (envolvente)", items_carga(op, 1.0, 1.0, fracs=fmax))
    for bid, fc, fr in (("C1", 1.0, 1.0), ("C5", 0.10, 1.0)):
        b = items_carga(op, fc, fr)
        add(f"E1-{bid}", "Embarco 1 practico borde proa", mover(b, PRAC[:1], B_PROA[:1], "borde proa E"))
        add(f"E2-{bid}", "Embarco 4 practicos borde proa", mover(b, PRAC[:4], B_PROA[:4], "borde proa E"))
        add(f"E3-{bid}", "Embarco extremo 8+1 borde proa", mover(b, PRAC+TRIP[2:], B_PROA, "borde proa E"))
    add("E4-C5", "Embarco popa 4 practicos", mover(items_carga(op, 0.10, 1.0), PRAC[:4], B_POP[:4], "borde popa E"))
    add("H1-C5", "Hombre al agua +0,12 t izados", items_carga(op, 0.10, 1.0) + [("+hombre al agua 0,12 t [EST]", 0.12, 3.0, 3.2, 3.3, 0.0)])
    add("I1", "INFORMATIVA ES 100 % / BR 10 %", items_carga(op, 1.0, 1.0, fracs={"COMB_BR": 0.10}))
    return C_
def hid(T, th, tunel):
    h = c3.hidrostaticas(T, RHO, asiento_deg=th, n=801); V0, LCB0, KB0 = h["V"], h["LCB"], h["KB"]
    if not tunel: return dict(V=V0, LCB=LCB0, KB=KB0, KMt=h["KMt"], IT=h["IT"])
    vv = c3.volumen_vacio(T, 0.0, th, dx=0.02); V = V0 - vv["V"]
    KB = (V0*KB0 - vv["V"]*vv["z"])/V
    return dict(V=V, LCB=(V0*LCB0 - vv["V"]*vv["x"])/V, KB=KB, KMt=KB + h["IT"]/V, IT=h["IT"], Vv=vv["V"])
def equilibrio(W, LCG, tunel, x0=(0.95, 0.2)):
    def f(v):
        h = hid(v[0], v[1], tunel); return [h["V"]*RHO - W, 10*(h["LCB"] - LCG)]
    s_ = fsolve(f, x0, xtol=1e-10); return float(s_[0]), float(s_[1])
def lcb_asiento0(W, tunel):
    """LCB [m] a asiento 0 con el volumen de Delta (definicion de 'LCG-LCB' de C0 v13/A3)."""
    T0 = float(fsolve(lambda v: [hid(v[0], 0.0, tunel)["V"]*RHO - W], [0.95], xtol=1e-10)[0]); return hid(T0, 0.0, tunel)["LCB"]
def resolver(it, tunel):
    W = sum(i[1] for i in it); LCG = sum(i[1]*i[2] for i in it)/W; TCG = sum(i[1]*i[3] for i in it)/W; KG = sum(i[1]*i[4] for i in it)/W; FS = sum(i[5] for i in it)
    Tm, th = equilibrio(W, LCG, tunel); h = hid(Tm, th, tunel); t = math.tan(math.radians(th))
    GMc = h["KMt"] - KG - FS/W
    return dict(W=W, LCG=LCG, TCG=TCG, KG=KG, FS_tm=FS, T=Tm, asiento_deg=th, asiento_cm=Lw*t*100, Tpp=Tm+Lw/2*t, Tpr=Tm-Lw/2*t, KMt=h["KMt"], GMs=h["KMt"]-KG, GMc=GMc, LCB=h["LCB"], KB=h["KB"],
                escora_deg=math.degrees(math.atan(TCG/GMc)), dif_pctLw=100*(LCG - lcb_asiento0(W, tunel))/Lw)
if __name__ == "__main__":
    L = []
    def P(s=""): print(s, flush=True); L.append(s)
    P(f"A4-174 CIERRE v14 pesos y condiciones. Tunel: d/D {100*DD:.0f} % (D_t {Dt:.3f}), p 15 %, hub z {HUB:.4f}, cielo {tun.crown_z(0.5):.4f}, alfa 12 gr, x_fin {c3.x_fin():.3f} m, vacio(T 0,95) {c3.volumen_vacio(0.95)['V']:.3f} m3")
    res = {}
    for nom, op, tun_ in (("V13", V13, False), ("V14", V14, True), ("V14C", V14C, True), ("V14F", V14F, True), ("V14A", V14A, True)):
        P(f"\n===== ESCENARIO {nom}: {op}")
        P(f"{'id':7s}{'Delta':>8s}{'LCG':>7s}{'TCG':>8s}{'KG':>7s}{'T':>7s}{'ast cm':>7s}{'Tpp':>7s}{'Tpr':>7s}{'KMt':>7s}{'GMc':>7s}{'esc gr':>7s}{'LCG-LCB0 %Lw':>12s}")
        res[nom] = {}
        for cid, nm, it in conds(op):
            r = resolver(it, tun_); res[nom][cid] = r
            P(f"{cid:7s}{r['W']:8.3f}{r['LCG']:7.3f}{r['TCG']:+8.4f}{r['KG']:7.3f}{r['T']:7.4f}{r['asiento_cm']:+7.1f}{r['Tpp']:7.3f}{r['Tpr']:7.3f}{r['KMt']:7.3f}{r['GMc']:7.3f}{r['escora_deg']:+7.2f}{r['dif_pctLw']:+12.2f}")
        if nom == "V13":
            ref = {"C1": (32.908, 1.787, 8.193, 2.733), "C2": (32.484, 1.802, 8.181, 2.717), "C5": (29.235, 1.838, 8.684, 2.322)}
            for k, v in ref.items():
                r = res[nom][k]; P(f"   control v13 {k}: Delta {r['W']:.3f} ({v[0]}) KG {r['KG']:.3f} ({v[1]}) LCG {r['LCG']:.3f} ({v[2]}) GMs {r['GMs']:.3f} ({v[3]}; v13 n=121 sobrestima asiento 0,6 cm)")
    json.dump(res, open(os.path.join(OUT, "condiciones_v14.json"), "w"), indent=1)
    with open(os.path.join(OUT, "condiciones_v14.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["escenario", "id", "Delta_t", "LCG_m", "TCG_m", "KG_m", "T_m", "asiento_cm_+popa", "Tpp_m", "Tpr_m", "KMt_m", "GMc_m", "escora_gr", "LCG-LCB_%Lw"])
        for nom, d in res.items():
            for cid, r in d.items(): w.writerow([nom, cid] + [round(r[k], 4) for k in ("W", "LCG", "TCG", "KG", "T", "asiento_cm", "Tpp", "Tpr", "KMt", "GMc", "escora_deg", "dif_pctLw")])
    open(os.path.join(OUT, "a4_174.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
