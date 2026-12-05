"""A4-23  Recalibracion con BWB 20 WP (Delta ~33 t, F09/F10), reconciliacion NTUA (41,2 vs 32 kN), potencia, consumo y masas de habilitacion (Ana).
Ejecutar:  cd calculos/agente4/recalib_a423 && python3 -I recalib_a423.py   ->  salida/recalib_a423.txt
SI: m, t, kN, kW, kn, L, kg.  Lectura de CR de NTUA: ver ../ntua_bwb/ntua.py (verificada contra la tabla de F07 Apendice I)."""
import os, sys, csv, numpy as np
from dataclasses import replace
from scipy.optimize import brentq, fsolve
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); OUT = os.path.join(H, "salida"); os.makedirs(OUT, exist_ok=True)
for p in (A4, os.path.join(A4, "ntua_bwb"), os.path.join(A4, "..", "agente3")): sys.path.insert(0, p)
from params import OPCION_B_21M, RHO_SW, NU_SW, KN, G
import potencia, normativa, ntua
import casco as C
c = C.Casco(); Lw = 19.5; RHO = 1.025; RHO_G = 0.85; L = []
def P(s=""): print(s); L.append(s)
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=9.9, eta_G=0.97)
lmn = lambda kW, sfoc, V: kW * sfoc / RHO_G / V
# ============ 1. NTUA: 41,2 (A4) vs 32 (A2) kN, misma lectura de CR, distinta base ============
P("=== 1. Reconciliacion NTUA a 21 kn, Delta 35,234 t (Fn 0,781; F07 Apendice I L/B 4,00 CDL 4,23) ===")
V = 21 * KN; Re = V * Lw / NU_SW; cf = potencia.cf_ittc57(Re)
# a) lectura de CR contra la tabla numerica de F07 (L/B 4,00 CDL 4,23)
FNt = [0.603, 0.657, 0.713, 0.767, 0.821, 0.877]; CRt = [7.251, 6.374, 5.515, 4.807, 4.267, 3.803]
P("  Control de lectura de A4 (ntua.py, L/B 4,00 CDL 4,23) contra la tabla de F07: " + "; ".join(f"Fn {f:.3f}: tabla {t:.3f} / A4 {ntua.cr_fn(4.00, 4.23, f):.2f}" for f, t in zip(FNt, CRt)))
Fn = V / np.sqrt(G * Lw); cr_tab = float(np.interp(Fn, FNt, CRt))
q = lambda S: 0.5 * RHO_SW * 1000 * V ** 2 * S / 1e3     # kN por unidad de coeficiente
P(f"  Fn {Fn:.3f}; CR(F07, interp.) {cr_tab:.3f}e-3; C_F(ITTC-57, Rn {Re:.3e}) {cf*1e3:.3f}e-3")
s_a2 = 7.66 * (35.234 / RHO) ** (2 / 3)
rows = [("A2 (F07): S 7,66 nabla^(2/3) = %.1f m2, CR 4,67, sin C_A, sin apendices, sin aire" % s_a2, q(s_a2) * (cr_tab * 1e-3 + cf)),
        ("  S real del casco A3 (84,7 m2)", q(84.68) * (cr_tab * 1e-3 + cf)),
        ("  + C_A 0,4e-3 (rugosidad/correlacion, igual que Savitsky de A4)", q(84.68) * (cr_tab * 1e-3 + cf + 0.4e-3)),
        ("  + CR extrapolado a CDL 4,64 y L/B 3,50 (4,70e-3, A4-21 central)", q(84.68) * (4.70e-3 + cf + 0.4e-3)),
        ("  + apendices 12 % (2 ejes/arbotantes/2 timones, mismo criterio que Savitsky)", q(84.68) * (4.70e-3 + cf + 0.4e-3) * 1.12),
        ("  + aire 1,4 kN = R_total de A4 (41,2 kN)", q(84.68) * (4.70e-3 + cf + 0.4e-3) * 1.12 + 1.4)]
for t, r in rows: P(f"  {t:100s} R = {r:5.1f} kN")
P("  => la lectura de CR coincide con la tabla de F07 (<1 %); 32 kN y 41,2 kN son la MISMA curva en bases distintas (casco desnudo sin margenes vs. resistencia total de diseno). Correcta para comparar contra potencia al eje: la total (41,2 kN).")
P(f"     Base A2 a potencia al eje: 32 kN x 10,80 m/s = {31.9*V:.0f} kW (EHP desnudo) -> con eta_tot 0,551: {31.9*V/0.551:.0f} kW; con eta_tot 0,62*0,98*0,97 = 0,589: {31.9*V/0.589:.0f} kW. A2 reporta 650-750 kW porque suma +15-20 % y usa eta_D 0,55-0,60 y no incluye apendices.")
# ============ 2. BWB 20 WP ============
P(); P("=== 2. BWB 20 WP con Delta 33 t (F09: ~33 t folleto 2019; 30 t pagina EE.UU.) - casco A3 como proxy (Lw 19,5; BWB LOA 20,3 = 0,97 de la nuestra) ===")
BWB = {22.0: 150.0, 28.0: 220.0}    # L/h de la ficha; 140 L/h pag. EE.UU. a 22 kn
def pb_modelo(Dl, V_kn, eo, met="S"):
    s = potencia.savitsky_acotado(d0, Dl, 0.43 * Lw, 1.75, V_kn=V_kn)
    if met == "S": PE = s["PE_kW"]
    else:
        n = ntua.resistencia(Dl, V_kn, Lw, 21.0, 6.0, c.sup_mojada(c.calado_para_delta(Dl)), R_aire_kN=s["R_aire_kN"]); PE = n["PE_kW"]
    return PE / (eo * 0.98 * 0.97), s["R_tot_kN"]
P(f"{'Delta t':>7s} {'met':>3s} {'eta_o':>5s} {'sfoc':>5s} | {'PB22 kW':>7s} {'L/h 22':>6s} {'dif vs 150':>10s} | {'PB28 kW':>7s} {'L/h 28':>6s} {'dif vs 220':>10s} {'PB28<=956':>9s}")
tab = []
for Dl in (33.0, 30.0, 28.0):
    for met in ("S", "N"):
        for eo, sf in ((0.58, 0.215), (0.62, 0.205), (0.65, 0.205)):
            p22, _ = pb_modelo(Dl, 22.0, eo, met); p28, _ = pb_modelo(Dl, 28.0, eo, met)
            l22 = p22 * sf / RHO_G; l28 = p28 * sf / RHO_G
            P(f"{Dl:7.1f} {met:>3s} {eo:5.2f} {sf:5.3f} | {p22:7.0f} {l22:6.0f} {100*(l22/150-1):+9.0f}% | {p28:7.0f} {l28:6.0f} {100*(l28/220-1):+9.0f}% {'si' if p28<=956 else 'NO':>9s}")
            tab.append((Dl, met, eo, sf, p22, l22, p28, l28))
P("  (S = Savitsky acotado de A4; N = NTUA central; BWB: 2 x 478 kW = 956 kW, 31 kn max segun folleto)")
# Delta implicito con 2 puntos (22 y 28 kn), eta_o 0,65 sfoc 0,205
def err(Dl, eo=0.65, sf=0.205):
    a = pb_modelo(Dl, 22.0, eo)[0] * sf / RHO_G / 150 - 1; b = pb_modelo(Dl, 28.0, eo)[0] * sf / RHO_G / 220 - 1; return a, b
P("  Delta implicito (eta_o 0,65; sfoc 0,205) con cada punto de la ficha:")
for V_, Q_ in BWB.items():
    x = brentq(lambda D: pb_modelo(D, V_, 0.65)[0] * 0.205 / RHO_G - Q_, 15, 45); P(f"    {V_:.0f} kn, {Q_:.0f} L/h -> Delta {x:.1f} t")
for eo, sf in ((0.62, 0.205), (0.58, 0.215)):
    x22 = brentq(lambda D: pb_modelo(D, 22.0, eo)[0] * sf / RHO_G - 150, 15, 45); x28 = brentq(lambda D: pb_modelo(D, 28.0, eo)[0] * sf / RHO_G - 220, 15, 45)
    P(f"    (eta_o {eo}, sfoc {sf}: 22 kn -> {x22:.1f} t ; 28 kn -> {x28:.1f} t)")
# factor que cierra el dato con Delta 33 t
for eo, sf in ((0.58, 0.215), (0.62, 0.205), (0.65, 0.205)):
    p22, R22 = pb_modelo(33.0, 22.0, eo); tgt = 150 * RHO_G / sf
    P(f"  Delta 33 t, eta_o {eo}, sfoc {sf}: P_B modelo {p22:.0f} kW vs implicito de la ficha {tgt:.0f} kW -> el modelo sobreestima {100*(p22/tgt-1):+.0f} % (R modelo {R22:.1f} kN; R que cierra la ficha {R22*tgt/p22:.1f} kN)")
P(f"  Densidad del gasoil: 0,84 (A2) vs 0,85 (A4): {100*(0.85/0.84-1):.1f} % en L/h: despreciable.")
P("  Ventaja del doble pantoque NTUA vs pantoque simple (A3-N03): 4-8 % en R, no aplicada a nuestro casco (pantoque simple, sin spray rails).")
# ============ 3. Potencia instalada y consumo ============
P(); P("=== 3. Potencia instalada (Delta de plena carga con habilitacion nueva, ver seccion 4) y consumo ===")
# (seccion 4 calcula W, LCG, KG; aqui se usan los valores calculados abajo; se ejecuta primero el cierre)
rows_w = list(csv.DictReader(open(os.path.join(A4, "tanques", "salida", "tabla_pesos_centros_c04.csv"), encoding="utf-8")))
def cond_items(prefijo): return [(r["item"], float(r["peso_t"]), float(r["LCG_m"]), float(r["TCG_m"]), float(r["VCG_m"])) for r in rows_w if r["condicion"].startswith(prefijo) and r["item"] != "TOTAL"]
# --- nuevos items (masas [EST], coordenadas PROVISORIAS hasta A3 'Para el Agente 4') ---
NEW_ROSCA = [("cuchetas x2 (estructura Al 2x18 + colchon ignifugo 2x10 + ropa 2x3)", 0.062, 10.5, 3.60),
             ("mobiliario, mamparas y puertas de toilette y cocina, forro/aislacion (nuevo)", 0.120, 8.60, 3.80),
             ("toilette: inodoro marino 10 + lavamanos y griferia 8 + bomba y canerias 10 + accesorios 4 kg", 0.032, 8.00, 3.30),
             ("cocina: anafe electrico 2 hornallas 4 + mesada inox con pileta 25 + trinchero 25 + heladera 12 V 50 L 20 + extractor 4 + vajilla 11 pers. 15 kg", 0.093, 9.00, 3.55),
             ("electricidad adicional (anafe 1,6 kW, heladera, extractor): cables, protecciones, inversor 24/230 V 2 kVA", 0.040, 6.00, 2.00)]
W_new_r = sum(i[1] for i in NEW_ROSCA); MARG = 0.15 * W_new_r
P("  Rosca nueva [EST; kg tipicos de equipo marino liviano de aluminio; coordenadas provisorias]:")
for n, w, x, z in NEW_ROSCA: P(f"    {n:140s} {w:6.3f} t  x {x:5.2f}  z {z:4.2f}")
P(f"    margen de diseno 15 % sobre lo nuevo (politica A4-08): {MARG:.3f} t en x 8,78, z 1,75 ;  total rosca nueva {W_new_r+MARG:.3f} t")
NEW_DW = [("AGUA_DULCE extra: +50 L (200 -> 250 L): 11 pers. x ~1,5 L cocina/bebida/lavado + 20 L de cocina", 0.050, 11.593, 0.683, "c"),
          ("AGUAS_GRISES extra: +30 L (100 -> 130 L): lavamanos 11x3x1,5 L + cocina", 0.030, 11.787, 0.599, "r"),
          ("viveres extra (heladera + secos, 11 pers.)", 0.030, 9.00, 3.55, "c")]
P("  Porte bruto nuevo:")
for n, w, x, z, k in NEW_DW: P(f"    {n:100s} {w:6.3f} t  (a x {x:5.2f}, z {z:4.2f}; fraccion de {'consumibles' if k=='c' else 'residuos'})")
P(f"  Agua: 250 L / 11 pers. = 22,7 L/pers (>= 10 L/pers.dia de uso marino de mision de 14 h); aguas negras 120 L: 11 pers. x ~2 usos x 2,5 L = 55 L OK; grises 130 L OK. Cocina: anafe ELECTRICO (sin gas a bordo, coherente con checklist 4.8).")
def cierre(prefijo, fc, fr, con_nuevos=True):
    it = cond_items(prefijo)
    if con_nuevos:
        it += [(n, w, x, 0.0, z) for n, w, x, z in NEW_ROSCA] + [("margen_nuevo", MARG, 8.78, 0.0, 1.75)]
        it += [(n, w * (fc if k == "c" else fr), x, 0.0, z) for n, w, x, z, k in NEW_DW]
    W = sum(i[1] for i in it); lcg = sum(i[1] * i[2] for i in it) / W; kg = sum(i[1] * i[4] for i in it) / W
    tcg = sum(i[1] * i[3] for i in it) / W
    return W, lcg, kg, tcg
def trim(W, lcg):
    def f(z):
        r = c.volumen(z[0], 0.0, z[1], n=121); return [r["V"] - W / RHO, r["LCB"] - lcg]
    s = fsolve(f, [0.98, 0.0], xtol=1e-7); return float(s[0]), float(s[1])
conds = [("Plena carga", "Plena carga", 1.0, 1.0), ("Salida", "Salida", 1.0, 0.0), ("Llegada (10 %)", "Llegada (consumibles", 0.10, 1.0)]
res = {}
P(); P("=== 4. Cierre provisorio con la habilitacion nueva (misma cadena que tanques/cierre_tanques.py; viejo = A4-20) ===")
P(f"{'condicion':16s} {'Delta viejo':>11s} {'Delta nuevo':>11s} {'LCG v':>7s} {'LCG n':>7s} {'LCG/Lw n':>8s} {'KG v':>6s} {'KG n':>6s} {'T v':>6s} {'T n':>6s} {'asiento n':>9s} {'GMt solido v':>12s} {'GMt solido n':>12s}")
for nom, pref, fc, fr in conds:
    Wv, lv, kv, _ = cierre(pref, fc, fr, False); Wn, ln, kn, tn = cierre(pref, fc, fr, True)
    Tv, thv = trim(Wv, lv); Tn, thn = trim(Wn, ln)
    hv = c.hidrostaticas(Tv, asiento_deg=thv); hn = c.hidrostaticas(Tn, asiento_deg=thn)
    res[nom] = dict(W=Wn, lcg=ln, kg=kn, T=Tn, th=thn)
    P(f"{nom:16s} {Wv:11.3f} {Wn:11.3f} {lv:7.3f} {ln:7.3f} {ln/Lw:8.4f} {kv:6.3f} {kn:6.3f} {Tv:6.3f} {Tn:6.3f} {thn:+9.3f} {hv['KMt']-kv:12.3f} {hn['KMt']-kn:12.3f}")
r0 = res["Plena carga"]
# potencia
P(); P("  Potencia a 21 kn con Delta/LCG/KG nuevos (Savitsky acotado, b 5,15, beta 19,14, eje 9,9 gr, eta_G 0,97, margen servicio 15 %):")
P(f"{'eta_o':>5s} {'R kN':>6s} {'PE kW':>6s} {'PB calma':>8s} {'PB serv':>7s} {'MCR req.(4.11+15 %)':>19s} {'MCR min 4.11 (calma)':>20s} | V90 calma [kn] con MCR 900 / 956 / 1000 / 1038 / 1102 | V90 con +15 % mar")
pot = {}
for eo in (0.55, 0.58, 0.62, 0.65, 0.675):
    d = replace(d0, eta_o=eo); s = potencia.savitsky_acotado(d, r0["W"], r0["lcg"], r0["kg"]); pf = potencia.potencia_freno(d, s["PE_kW"])
    vs = [normativa.velocidad_a_fraccion(d, r0["W"], r0["lcg"], r0["kg"], M, 0.90) for M in (900, 956, 1000, 1038, 1102)]
    vs2 = [normativa.velocidad_a_fraccion(d, r0["W"], r0["lcg"], r0["kg"], M, 0.90, servicio=True) for M in (900, 956, 1000, 1038, 1102)]
    pot[eo] = (s, pf)
    P(f"{eo:5.3f} {s['R_tot_kN']:6.1f} {s['PE_kW']:6.0f} {pf['PB_calma_kW']:8.0f} {pf['PB_servicio_kW']:7.0f} {pf['MCR_adoptada_kW']:19.0f} {pf['MCR_min_Ord411_kW']:20.0f} | " + " / ".join(f"{v:.1f}" for v in vs) + " | " + " / ".join(f"{v:.1f}" for v in vs2))
s58, pf58 = pot[0.58]
P(f"  (Con Delta 35,234 t: MCR req. 1 034 kW; con el Delta nuevo {r0['W']:.2f} t: {pf58['MCR_adoptada_kW']:.0f} kW = {100*(pf58['MCR_adoptada_kW']/1038-1):+.1f} % vs 1 038 kW)")
for M in (900, 956, 1038):
    e = brentq(lambda eo: potencia.potencia_freno(replace(d0, eo=eo) if False else replace(d0, eta_o=eo), potencia.savitsky_acotado(replace(d0, eta_o=eo), r0["W"], r0["lcg"], r0["kg"])["PE_kW"])["MCR_adoptada_kW"] - M, 0.4, 0.9)
    P(f"  eta_o minimo para cerrar 21 kn al 90 % de MCR = {M} kW CON margen de servicio 15 %: {e:.3f}")
# consumo
P(); P("  Consumo a 21 kn (Delta nuevo):")
for lab, eo, sf, mg in (("DISENO/tanques: eta_o 0,58, sfoc 0,215, margen 15 %", 0.58, 0.215, 0.15), ("diseno con eta_o 0,62 (objetivo C2)", 0.62, 0.215, 0.15),
                        ("ESPERADO calma/limpio: eta_o 0,58, sfoc 0,215", 0.58, 0.215, 0.0), ("ESPERADO recalibrado: eta_o 0,62, sfoc 0,205, sin margen", 0.62, 0.205, 0.0),
                        ("ESPERADO optimista: eta_o 0,65, sfoc 0,205, sin margen", 0.65, 0.205, 0.0)):
    s, pf = pot[eo]; pb = pf["PB_calma_kW"] * (1 + mg); P(f"    {lab:62s} P_B {pb:5.0f} kW ({100*pb/1038:3.0f} % de 1 038) -> {pb*sf/RHO_G:5.0f} L/h = {lmn(pb, sf, 21):5.2f} L/MN ; autonomia 4 083 L: {4083/lmn(pb, sf, 21):4.0f} MN (con reserva 20 %: {4083/lmn(pb, sf, 21)/1.2:4.0f} MN)")
q58 = lmn(pf58["PB_servicio_kW"], 0.215, 21)
P(f"  Tanque (300 MN x 1,2 reserva x consumo de diseno): eta_o 0,58 -> {300*1.2*q58:.0f} L ; eta_o 0,62 -> {300*1.2*lmn(pot[0.62][1]['PB_servicio_kW'], 0.215, 21):.0f} L ; instalado 4 083 L (2 x 2 181 L brutos A3)")
open(os.path.join(OUT, "recalib_a423.txt"), "w", encoding="utf-8").write("\n".join(L))
