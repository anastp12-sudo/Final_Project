"""A4-21  Diagnostico de la diferencia de consumo 11,2 L/MN (A4) vs 6,8 L/MN (BWB Pilot 20 WP, 150 L/h a 22 kn) y recalculo.
Ejecutar:  cd calculos/agente4/ntua_bwb && python3 -I diag_bwb.py   ->  salida/diag_bwb.txt , salida/waterfall_consumo.csv
Todo en SI (m, t, kN, kW, kn, L, kg).  Consumo L/MN = (L/h)/kn.
Entradas: A4-20 (plena carga: Delta 35,234 t, LCG 8,179 m, KG 1,838 m), b 5,15 m, beta 19,14 gr, eje 9,9 gr, etaG 0,97, eta_o 0,58, etaS 0,98, margen 15 %, sfoc 0,215, rho gasoil 0,85.
BWB 20 WP (fuentes/buques_modelo.csv fila 14, ficha del fabricante): 2 x D16MH 478 kW = 956 kW; 28 kn max; 22 kn 'referencia'; 150 L/h a 22 kn; >400 MN con 3 000 L. Delta NO publicado.
"""
import os, sys, csv, numpy as np
from dataclasses import replace
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); sys.path.insert(0, A4); sys.path.insert(0, H); sys.path.insert(0, os.path.join(A4, "..", "agente3"))
OUT = os.path.join(H, "salida"); os.makedirs(OUT, exist_ok=True)
from params import OPCION_B_21M, KN, G
import potencia, resist2, ntua
import casco as C
from scipy.optimize import brentq
c = C.Casco(); L = []
def P(s=""): print(s); L.append(s)
RHO_G = 0.85; SFOC = 0.215
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=9.9, eta_G=0.97)
W, LCG, KG = 35.234, 8.179, 1.838
lmn = lambda kW, sfoc=SFOC, V=21.0: kW * sfoc / RHO_G / V
# ------------------------------------------------------------------ 1. Resistencia a 21 kn: tres metodos
P("=== 1. Resistencia total a 21 kn, Delta 35,234 t (plena carga) ===")
s = potencia.savitsky_acotado(d0, W, LCG, KG)
WS = c.sup_mojada(0.978, 0.235)
kw = dict(R_aire_kN=s["R_aire_kN"])
n = ntua.resistencia(W, 21.0, 19.5, 21.0, 6.0, WS, **kw)
n_a = ntua.resistencia(W, 21.0, 19.5, 21.0, 6.0, WS, extrap_LB=False, **kw)
n_b = ntua.resistencia(W, 21.0, 19.5, 21.0, 6.0, WS, extrap_LB=False, extrap_cdl=False, **kw)
n_c = ntua.resistencia(W, 21.0, 19.5, 21.0, 6.0, WS, extrap_cdl=False, **kw)
P(f"Savitsky acotado (b 5,15; beta 19,14; tau {s['tau']:.2f} gr; Lk/Lw {s['Lk_Lw']:.2f}; acotado={s['acotado']}): R_casco {s['R_casco_kN']:.1f} + apend. 12 % {s['R_apend_kN']:.1f} + aire {s['R_aire_kN']:.1f} = R_tot {s['R_tot_kN']:.1f} kN ; PE {s['PE_kW']:.0f} kW ; R/W {s['R_over_W']:.4f}")
P(f"NTUA: Fn {n['Fn']:.3f} (0,50-0,90 OK) ; C_DL {n['CDL']:.2f} (serie <= 4,23: FUERA +{100*(n['CDL']/4.23-1):.0f} %) ; L/B {n['LB']:.2f} (serie >= 4,00: FUERA) ; WS estatica {WS:.1f} m2 (casco A3, T 0,978 m, asiento 0,235 gr)")
P(f"  Rn {n['Re']:.3e}; C_F(ITTC-57) {n['CF']*1e3:.3f}e-3 ; C_A 0,4e-3")
for lab, r in (("NTUA extrapolando C_DL y L/B (central)", n), ("NTUA extrapolando solo C_DL (L/B 4,00)", n_a), ("NTUA solo L/B extrapolado (C_DL saturado 4,23)", n_c), ("NTUA sin extrapolar (C_DL 4,23, L/B 4,00) = cota baja", n_b)):
    P(f"  {lab:52s}: C_R {r['CR']*1e3:.2f}e-3 ; R_casco {r['R_casco_kN']:.1f} (Rf {r['Rf_kN']:.1f} + Rr {r['Rr_kN']:.1f}) ; +12 % apend. + aire = R_tot {r['R_tot_kN']:.1f} kN ; PE {r['PE_kW']:.0f} kW ; dif. vs Savitsky {100*(r['R_tot_kN']/s['R_tot_kN']-1):+.1f} %")
lam = s["lam"] * d0.b
ms = resist2.mercier_savitsky(d0, W, 21.0, WS, lam)
R_ms = ms["R_casco_kN"] * 1.12 + s["R_aire_kN"]
P(f"Mercier-Savitsky (ie 10 gr [EST], AT/AX 0,5; S {WS:.1f} m2, L mojada {lam:.1f} m; Fn_V {ms['FnV']:.2f}): R_casco {ms['R_casco_kN']:.1f} -> R_tot {R_ms:.1f} kN ({100*(R_ms/s['R_tot_kN']-1):+.0f} % vs Savitsky) ; A4-09 informo 64,8 kN a Delta 34,9 t.")
P(f"Relacion R/W: Savitsky {s['R_over_W']:.3f} ; NTUA {n['R_over_W']:.3f} ; M-S {R_ms/(W*G):.3f}.")
# ------------------------------------------------------------------ 2. Cadena de potencia a 21 kn
P(); P("=== 2. Cadena R -> P_E -> P_B -> consumo (Savitsky, igual que C0-07/08) ===")
eta_tot = d0.eta_o * d0.eta_H * d0.eta_R * d0.eta_S * d0.eta_G
PE = s["PE_kW"]; PB0 = PE / eta_tot; PBs = PB0 * 1.15
P(f"eta_total = eta_o {d0.eta_o} x eta_S {d0.eta_S} x eta_G {d0.eta_G} = {eta_tot:.3f} ; P_E {PE:.0f} kW -> P_B calma {PB0:.0f} kW -> con margen 15 % {PBs:.0f} kW")
P(f"Consumo: calma/limpio {lmn(PB0):.2f} L/MN ({PB0*SFOC/RHO_G:.0f} L/h) ; de servicio {lmn(PBs):.2f} L/MN ({PBs*SFOC/RHO_G:.0f} L/h)  [sfoc 0,215]")
P(f"Carga del motor (1 038 kW): calma {100*PB0/1038:.0f} % ; servicio {100*PBs/1038:.0f} %")
for lab, r in (("NTUA central", n), ("NTUA sin extrapolar", n_b)):
    pb = r["PE_kW"] / eta_tot
    P(f"  con {lab}: P_B calma {pb:.0f} kW ; servicio {pb*1.15:.0f} kW ; MCR req. (/0,90) {pb*1.15/0.9:.0f} kW ; consumo servicio {lmn(pb*1.15):.2f} L/MN")
# ------------------------------------------------------------------ 3. BWB 20 WP
P(); P("=== 3. Que implica el dato BWB 20 WP (150 L/h a 22 kn) ===")
for sf in (0.200, 0.215, 0.225):
    P(f"  sfoc {sf:.3f} kg/kWh -> P_B = 150 x 0,85 / sfoc = {150*RHO_G/sf:.0f} kW al eje = {100*150*RHO_G/sf/956:.0f} % de 956 kW")
P(f"  150 L/h / 22 kn = {150/22:.2f} L/MN ; 3 000 L / 150 L/h = {3000/150:.0f} h x 22 kn = {3000/150*22:.0f} MN (ficha '>400 MN': consistente; es consumo SIN reserva)")
P(f"  Otros BWB (buques_modelo.csv): 17 WP 2 800 L / 250 MN a 25 kn = {2800/250:.1f} L/MN ; 22 WP 3 000 L / ~300 MN a 25 kn = {3000/300:.1f} L/MN")
P(f"  Escala de velocidad q ~ V^2: 6,8 L/MN a 22 kn -> a 25 kn {6.8*(25/22)**2:.1f} L/MN (compatible con 10-11 L/MN de 17/22 WP a 25 kn) ; a 21 kn {6.8*(21/22)**2:.1f} L/MN")
P(f"  Nuestro consumo calma/limpio a 21 kn: {lmn(PB0):.2f} L/MN ; a 22 kn (V^2) {lmn(PB0)*(22/21)**2:.2f} L/MN")
P(); P("Casco A3 mas liviano (Savitsky acotado, LCG 0,43 Lw, KG 1,75 m), 22 y 28 kn; P_B = P_E/eta_tot (eta_o 0,58) y con eta_o 0,65")
P(f"{'Delta t':>8s} {'T m':>6s} {'R22 kN':>7s} {'PB22 .58':>9s} {'L/h':>5s} {'L/MN':>5s} | {'PB22 .65':>8s} {'L/MN s.200':>10s} | {'PB28 .58':>8s} {'PB28 .65':>8s} | {'NTUA R22':>8s} {'NTUA PB22 .65':>13s}")
e65 = 0.65 * 0.98 * 0.97
for Dl in (22, 24, 26, 28, 30, 32, 35.234):
    T = c.calado_para_delta(Dl); ws = c.sup_mojada(T)
    s22 = potencia.savitsky_acotado(d0, Dl, 0.43 * 19.5, 1.75, V_kn=22.0); s28 = potencia.savitsky_acotado(d0, Dl, 0.43 * 19.5, 1.75, V_kn=28.0)
    n22 = ntua.resistencia(Dl, 22.0, 19.5, 21.0, 6.0, ws, R_aire_kN=s22["R_aire_kN"])
    pb22 = s22["PE_kW"] / eta_tot
    P(f"{Dl:8.1f} {T:6.3f} {s22['R_tot_kN']:7.1f} {pb22:9.0f} {pb22*SFOC/RHO_G:5.0f} {lmn(pb22, V=22.0):5.2f} | {s22['PE_kW']/e65:8.0f} {lmn(s22['PE_kW']/e65, 0.200, 22.0):10.2f} | {s28['PE_kW']/eta_tot:8.0f} {s28['PE_kW']/e65:8.0f} | {n22['R_tot_kN']:8.1f} {n22['PE_kW']/e65:13.0f}")
P("  (para que 'vmax 28 kn' sea posible con 956 kW al eje, PB28 debe ser <= 956 kW)")
def pb22f(Dl, eo):
    s_ = potencia.savitsky_acotado(d0, Dl, 0.43 * 19.5, 1.75, V_kn=22.0); return s_["PE_kW"] / (eo * 0.98 * 0.97)
P("Delta de BWB que reproduce 150 L/h a 22 kn con el modelo A4 (casco A3 mas liviano; BWB es 3 % mas corto: simplificacion):")
for eo in (0.58, 0.65):
    for sf in (0.215, 0.200):
        tgt = 150 * RHO_G / sf
        try:
            Dx = brentq(lambda x: pb22f(x, eo) - tgt, 10.0, 40.0); P(f"  eta_o {eo:.2f}, sfoc {sf:.3f}: P_B objetivo {tgt:.0f} kW -> Delta implicito {Dx:.1f} t")
        except ValueError:
            P(f"  eta_o {eo:.2f}, sfoc {sf:.3f}: P_B objetivo {tgt:.0f} kW -> sin solucion en 10-40 t")
# ------------------------------------------------------------------ 4. Cascada
P(); P("=== 4. Cascada de consumo: 11,2 L/MN (A4, 21 kn) -> comparable con BWB (6,8 L/MN, 22 kn) ===")
casc = []
def paso(nombre, kW, sfoc, V=21.0, nota=""):
    q = lmn(kW, sfoc, V); casc.append((nombre, kW, sfoc, V, q, nota)); P(f"  {nombre:70s} P_B {kW:5.0f} kW sfoc {sfoc:.3f} V {V:4.1f} -> {q:5.2f} L/MN ({kW*sfoc/RHO_G:4.0f} L/h)")
paso("0. A4: servicio (margen 15 %), eta_o 0,58, sfoc 0,215, Delta 35,2 t", PBs, 0.215)
paso("1. sin margen de servicio (calma, casco limpio)", PB0, 0.215)
pb_e65 = PE / e65
paso("2. eta_o 0,65 (helice bien adaptada, [EST] practica 0,60-0,70)", pb_e65, 0.215)
paso("3. sfoc 0,205 (motor al 70-80 % de carga, [EST]; banda 192-225)", pb_e65, 0.205)
Dl_ = 28.0
sl = potencia.savitsky_acotado(d0, Dl_, 0.43 * 19.5, 1.75, V_kn=21.0); paso(f"4. Delta {Dl_:.0f} t (carga ligera, [EST]) a 21 kn", sl["PE_kW"] / e65, 0.205)
sl22 = potencia.savitsky_acotado(d0, Dl_, 0.43 * 19.5, 1.75, V_kn=22.0); paso("5. misma condicion a 22 kn (velocidad de la cifra BWB)", sl22["PE_kW"] / e65, 0.205, 22.0)
paso("BWB 20 WP (ficha): 150 L/h a 22 kn (P_B implicito con sfoc 0,205)", 150 * RHO_G / 0.205, 0.205, 22.0, "dato")
with open(os.path.join(OUT, "waterfall_consumo.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["paso", "P_B_kW", "sfoc", "V_kn", "L_por_MN", "nota"]); [w.writerow([a, f"{b:.0f}", c_, d_, f"{q:.2f}", n_]) for a, b, c_, d_, q, n_ in casc]
# ------------------------------------------------------------------ 5. Decision
P(); P("=== 5. Decision de potencia y consumo ===")
P(f"Potencia: Savitsky (R {s['R_tot_kN']:.1f} kN) y NTUA central (R {n['R_tot_kN']:.1f} kN, {100*(n['R_tot_kN']/s['R_tot_kN']-1):+.1f} %) coinciden dentro de la incertidumbre (+-5 %); M-S ({R_ms:.0f} kN) queda {100*(R_ms/s['R_tot_kN']-1):+.0f} % y NTUA no lo respalda.")
P(f"  MCR requerida se mantiene: PB_serv {PBs:.0f} kW ; MCR {PBs/0.9:.0f} kW ; instalada 2 x 519 = 1 038 kW. Con NTUA central la requerida seria {n['PE_kW']/eta_tot*1.15/0.9:.0f} kW ({100*(n['PE_kW']/s['PE_kW']-1):+.1f} %).")
P(f"Consumo: (i) DISENO/TANQUES (servicio, margen 15 %, sfoc 0,215, plena carga): {lmn(PBs):.1f} L/MN ({PBs*SFOC/RHO_G:.0f} L/h) -> autonomia 4 083 L / {lmn(PBs):.2f} = {4083/lmn(PBs):.0f} MN (con reserva 20 %: {4083/lmn(PBs)/1.2:.0f} MN) ; (ii) ESPERADO (calma, limpio, plena carga): {lmn(PB0):.1f} L/MN ({PB0*SFOC/RHO_G:.0f} L/h).")
open(os.path.join(OUT, "diag_bwb.txt"), "w", encoding="utf-8").write("\n".join(L))
