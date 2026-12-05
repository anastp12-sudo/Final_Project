"""C0.2.12 + cierre: valores acordados con Agente 3 (Opcion B, LOA 21 m, Rio de la Plata). Genera salida/ (txt, csv, png)."""
import os, csv, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from dataclasses import replace
from scipy.optimize import brentq
from params import OPCION_B_21M, RHO_SW, KN, G
import cierre, potencia, resist2, normativa, pesos

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "salida"); os.makedirs(OUT, exist_ok=True)
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)

B0 = replace(OPCION_B_21M, T=1.55)                                   # propuesta A3 (eta_o 0,62; margen 10 %; margen rosca 10 %)
ACORD = replace(B0, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15)   # valores acordados C0.2
casos = {
    "A3-11 original (eta_o .62, m 10 %, rosca +10 %) con V1 F05": B0,
    "eta_o 0,58 solo": replace(B0, eta_o=0.58),
    "ACORDADO (eta_o .58, m 15 %, margen rosca 15 %)": ACORD,
    "acordado + rosca +10 % extra (margen rosca 26,5 %)": replace(ACORD, margen_rosca=1.15 * 1.10 - 1),
    "acordado, eta_o 0,55": replace(ACORD, eta_o=0.55),
    "acordado, motores 1,95 kg/kW (supuesto previo)": ACORD,
    "acordado, sfoc 0,225": replace(ACORD, sfoc=0.225),
    "acordado, tanque comb. x=0,40 Lw (ajuste LCG)": replace(ACORD, x_tanque_comb=0.40),
}
KGKW_FINAL = 2.4     # kg/kW de motor seco: DI13 1 295 kg a ~540 kW (F04: 2,4 kg/kW); el 1,95 de A4-02 era a 662 kW (rating pleasure)
R = {}
for k, d_ in casos.items():
    pesos.KG_MOTOR_PESO = 1.95 if "1,95" in k or "A3-11" in k or "eta_o 0,58 solo" in k else KGKW_FINAL
    R[k] = cierre.cerrar(d_)
pesos.KG_MOTOR_PESO = KGKW_FINAL
P("=== Cierre de Delta, Opcion B (LOA 21 m): sensibilidades ===")
P(f"{'caso':58s} {'rosca':>6s} {'DW':>5s} {'Delta':>6s} {'MCR':>5s} {'comb L':>6s} {'KG':>5s} {'LCG/Lw':>6s}")
for k, r in R.items():
    P(f"{k:58s} {r['W_rosca']:6.2f} {r['DW']:5.2f} {r['Delta']:6.2f} {r['P_MCR']:5.0f} {r['comb']['L_tanque']:6.0f} {r['KG']:5.2f} {r['LCG_frac']:6.3f}")
ka = "ACORDADO (eta_o .58, m 15 %, margen rosca 15 %)"   # con motores 2,4 kg/kW
r = R[ka]; d = r["d"]; Delta = r["Delta"]
P(f"\nACORDADO: Delta {Delta:.2f} t (rosca {r['W_rosca']:.2f} + DW {r['DW']:.2f}); MCR {r['P_MCR']:.0f} kW; rosca/(LOA*B) = {r['W_rosca']/(d.LOA*d.B):.3f} t/m2; iter {r['iter']}")

cb0 = r['comb']
# ---------- curvas R-V (Savitsky acotado vs Mercier-Savitsky) ----------
LCGx, KG = r["LCG_m"], r["KG"]
Vs = np.arange(2, 26.01, 1.0)
S_static = 1.7 * d.Lw * 0.94 + (Delta / RHO_SW) / 0.94   # Mumford (T casco 0,94): superficie mojada en reposo [m2] (solo para V < Savitsky valido)
rows = []
for V in Vs:
    rec = dict(V=V)
    try:
        s = potencia.savitsky_acotado(d, Delta, LCGx, KG, V_kn=V)
        if s["Cv"] >= 1.0 and s["tau"] < 15:
            rec.update(R_sav=s["R_tot_kN"], S=s["lam"] * d.b ** 2 / np.cos(np.radians(d.beta)), Lm=s["lam"] * d.b, tau=s["tau"], Lk_Lw=s["Lk_Lw"],
                       Raire=s["R_aire_kN"])
    except Exception:
        pass
    S = rec.get("S", S_static); Lm = rec.get("Lm", 0.85 * d.Lw)
    ms = resist2.mercier_savitsky(d, Delta, V, S, Lm)
    Vms = V * KN
    Raire = 0.5 * 1.225 * Vms ** 2 * 0.8 * (0.9 * d.B * d.cabina_h * 2.0 + 0.5 * d.B * 1.0) / 1e3
    rec.update(R_ms=ms["R_casco_kN"] * (1 + d.apend_frac) + Raire, FnV=ms["FnV"], ms_extrap=ms["extrap"])
    rows.append(rec)
def PE(Rk, V): return Rk * V * KN
P("\n--- Curva R-V y PE-V (casco+apendices 12 %+aire; Delta acordado, LCG/KG del cierre) ---")
P(f"{'V kn':>5s} {'FnV':>5s} {'Cv':>5s} {'R Savitsky kN':>13s} {'R M-S kN':>9s} {'PE Sav kW':>9s} {'PE M-S kW':>9s}  nota")
for q in rows:
    Cv = q["V"] * KN / np.sqrt(G * d.b)
    nota = ("Savitsky valido" if "R_sav" in q else "Savitsky fuera de rango (Cv<1)") + ("; M-S extrapolado (FnV<1 o >2)" if q["ms_extrap"] else "")
    P(f"{q['V']:5.1f} {q['FnV']:5.2f} {Cv:5.2f} {q.get('R_sav', float('nan')):13.1f} {q['R_ms']:9.1f} {PE(q.get('R_sav', float('nan')), q['V']):9.0f} {PE(q['R_ms'], q['V']):9.0f}  {nota}")
# punto de diseno 21 kn
s21 = r["sav"]; V21 = 21.0
S21 = s21["lam"] * d.b ** 2 / np.cos(np.radians(d.beta)); Lm21 = s21["lam"] * d.b
P(f"\nContraste a 21 kn: Savitsky acotado R_tot {s21['R_tot_kN']:.1f} kN (casco {s21['R_casco_kN']:.1f}); trimado {s21['tau']:.1f} gr; Lk/Lw {s21['Lk_Lw']:.2f}")
sens = {}
for (at, ie) in [(0.5, 10), (0.3, 10), (0.7, 10), (0.5, 6), (0.5, 14)]:
    m = resist2.mercier_savitsky(d, Delta, V21, S21, Lm21, AT_AX=at, ie_deg=ie)
    Rt = m["R_casco_kN"] * (1 + d.apend_frac) + s21["R_aire_kN"]
    sens[(at, ie)] = Rt
    P(f"  M-S AT/AX={at} ie={ie} gr: R/W(100k) {m['R_W_100k']:.4f}, corr friccion {m['corr']:.4f}, R_casco {m['R_casco_kN']:.1f} kN -> R_tot {Rt:.1f} kN ({(Rt/s21['R_tot_kN']-1)*100:+.0f} % vs Savitsky), PE {Rt*V21*KN:.0f} kW")
Lah = resist2.lahtiharju_suma(d.Lw, Delta / RHO_SW, d.b, 0.94, 0.5, 0.47, 1.94)
P(f"  Lahtiharju (suma Tabla 2, escala no verificada, CX 0,47 fuera de rango): {Lah:.2f} -> no adoptado")
Rms21 = sens[(0.5, 10)]
P(f"  Cociente R_M-S/R_Savitsky = {Rms21/s21['R_tot_kN']:.2f}; M-S es la cota superior (no adoptada, ver decisiones_agente4.md A4-09); se dimensiona con Savitsky acotado.")

# V a 90 % MCR segun Savitsky y M-S
pf = r["prop"]; MCR = r["P_MCR"]
V90_sav = normativa.velocidad_a_fraccion(d, Delta, LCGx, KG, MCR, 0.90)
PB_ms21 = Rms21 * V21 * KN / pf["eta_total"]
P(f"\n--- 4.11 con MCR adoptada {MCR:.0f} kW: V(90 % MCR, calma, carga completa) = {V90_sav:.1f} kn (Savitsky); con M-S haria falta P_B = {PB_ms21:.0f} kW a 21 kn (MCR M-S con 15 % y 0,9: {PB_ms21*1.15/0.9:.0f} kW) ---")
P(f"    Referencia empirica: BWB Pilot 20 WP (20,3 m, B 6,0, aluminio, 2 x 478 kW = 956 kW): 28 kn max, 22 kn servicio, 150 L/h a 22 kn (F01 fila 14); Savitsky de este diseno con 956 kW: V(90 %) = {normativa.velocidad_a_fraccion(d, Delta, LCGx, KG, 956.0, 0.90):.1f} kn, V(100 %) = {normativa.velocidad_a_fraccion(d, Delta, LCGx, KG, 956.0, 1.00):.1f} kn; consumo de este diseno a 21 kn {cb0['caudal_Lh']:.0f} L/h")
P(f"    Admiralty (Delta^2/3 V^3/P_B calma): Savitsky {Delta**(2/3)*21**3/pf['PB_calma_kW']:.0f}; M-S {Delta**(2/3)*21**3/PB_ms21:.0f}; (A4-03: Hart ORC 188, BWB 20 WP con Delta ~ 32 t y 22 kn al ~90 %: ver nota)")
P(f"    P_B(21 kn): Savitsky {pf['PB_calma_kW']:.0f} kW; M-S {Rms21*V21*KN/pf['eta_total']:.0f} kW; margen servicio 15 %: {pf['PB_servicio_kW']:.0f} kW; MCR minima 4.11 (P_B/0,9) {pf['MCR_min_Ord411_kW']:.0f} kW")

# ---------- seleccion de motores ----------
P("\n--- Seleccion preliminar de familia de motores (F04) ---")
cands = [("Scania DI13 (IFN/ICFN/patrol, 331-772 kW segun rating, 1 295 kg)", 1295, 520.0),
         ("Scania DI16 072M/076M (IFN/patrol 477-662 kW, 1 660-1 670 kg)", 1665, 560.0),
         ("CAT C18 comercial (339-847 kW, >= 1 814 kg)", 1814, 560.0),
         ("Volvo Penta D16MH (478/551 kW segun BWB; peso no verificado)", np.nan, 551.0)]
Pm_req = MCR / 2
P(f"MCR requerida {MCR:.0f} kW => {Pm_req:.0f} kW por motor (continuo/MCR). Candidatos con rating de ese orden (rating exacto a confirmar con el fabricante):")
for n, w, rating in cands:
    Pinst = 2 * rating
    V90i = normativa.velocidad_a_fraccion(d, Delta, LCGx, KG, Pinst, 0.90)
    P(f"  {n}: rating tentativo {rating:.0f} kW/motor => {Pinst:.0f} kW; V(90 %) = {V90i:.1f} kn; peso 2 motores {2*w:.0f} kg (supuesto en rosca: {pesos.KG_MOTOR_PESO*MCR:.0f} kg)")

# ---------- combustible ----------
cb = r["comb"]
P("\n--- Combustible con potencia final ---")
P(f"  P_B,servicio {pf['PB_servicio_kW']:.0f} kW; t(300 MN a 21 kn) = {cb['t_h']:.2f} h; caudal {cb['caudal_Lh']:.0f} L/h = {cb['caudal_Lh']/21:.1f} L/MN")
P(f"  util (con 20 % reserva) {cb['L_util']:.0f} L = {cb['kg_total']:.0f} kg; TANQUE (95 % util.) {cb['L_tanque']:.0f} L = {cb['L_tanque']/300*1.0:.1f} L por MN de requisito")
L_MN_sin_res = (cb["kg_nav"] + cb["kg_aux"]) / 0.85 / 300   # L/MN con P_B servicio
alc = cb["L_util"] / L_MN_sin_res
P(f"  Alcance a 21 kn con el volumen util y consumo con margen de servicio: {alc:.0f} MN (sin reserva distinta de la propia capacidad); con consumo en calma (sin margen): {cb['L_util']/(((pf['PB_calma_kW']*d.sfoc+d.P_aux_kW*0.27)/0.85)/21):.0f} MN")
rt = 260.0
f_rt = rt / 21 * (pf["PB_servicio_kW"] * d.sfoc + d.P_aux_kW * 0.27) / 0.85
f_man = 3.0 * (0.15 * MCR * 0.25 + d.P_aux_kW * 0.27) / 0.85          # 3 h de maniobra/espera a ~15 % MCR, sfoc 0,25 [EST]
P(f"  Misión Buenos Aires-Recalada-Buenos Aires: 260 MN a 21 kn = {f_rt:.0f} L + 3 h de maniobra/espera a 15 % MCR = {f_man:.0f} L => {f_rt+f_man:.0f} L ({(f_rt+f_man)/(cb['L_util'])*100:.0f} % del util)")

# ---------- tabla final de pesos y centros ----------
lw = d.Lw
rows_t = []
for k, (w, x, z) in r["G"].items(): rows_t.append(("rosca", k, w, x * lw, z))
pos = cierre.posiciones_dw(d)
for k, kg in r["items"].items(): rows_t.append(("porte bruto", k, kg / 1000, pos[k][0] * lw, pos[k][1]))
tot = sum(q[2] for q in rows_t)
lcg = sum(q[2] * q[3] for q in rows_t) / tot; vcg = sum(q[2] * q[4] for q in rows_t) / tot
P("\n--- TABLA FINAL DE PESOS Y CENTROS (salida a plena carga; LCG desde espejo [m]; VCG sobre linea base [m]) ---")
P(f"{'grupo':12s} {'item':44s} {'t':>7s} {'LCG m':>7s} {'x/Lw':>6s} {'VCG m':>6s}")
for g_, k, w, x, z in rows_t: P(f"{g_:12s} {k:44s} {w:7.3f} {x:7.2f} {x/lw:6.3f} {z:6.2f}")
W_r = sum(q[2] for q in rows_t if q[0] == "rosca"); DW = tot - W_r
lr = sum(q[2] * q[3] for q in rows_t if q[0] == "rosca") / W_r; vr = sum(q[2] * q[4] for q in rows_t if q[0] == "rosca") / W_r
P(f"{'SUBTOTAL':12s} {'rosca':44s} {W_r:7.3f} {lr:7.2f} {lr/lw:6.3f} {vr:6.2f}")
P(f"{'SUBTOTAL':12s} {'porte bruto':44s} {DW:7.3f}")
P(f"{'TOTAL':12s} {'Delta salida':44s} {tot:7.3f} {lcg:7.2f} {lcg/lw:6.3f} {vcg:6.2f}   (KG/D {vcg/d.D:.2f}; LCB objetivo 0,42 Lw = {0.42*lw:.2f} m)")
ll = r["llegada"]
P(f"Llegada (10 % consumibles): Delta {ll['Delta']:.2f} t, LCG {ll['LCG_frac']*lw:.2f} m = {ll['LCG_frac']:.3f} Lw, KG {ll['KG']:.2f} m")
with open(os.path.join(OUT, "tabla_pesos_centros_final.csv"), "w", newline="") as f:
    w_ = csv.writer(f); w_.writerow(["categoria", "item", "peso_t", "LCG_m_desde_espejo", "x_sobre_Lw", "VCG_m_sobre_linea_base"])
    for g_, k, w, x, z in rows_t: w_.writerow([g_, k, f"{w:.3f}", f"{x:.2f}", f"{x/lw:.3f}", f"{z:.2f}"])
    w_.writerow(["TOTAL", "Delta salida", f"{tot:.3f}", f"{lcg:.2f}", f"{lcg/lw:.3f}", f"{vcg:.2f}"])

# ---------- verificacion de cierre T ----------
Tc = (Delta / 1.000) / (0.68 * lw) / d.b + 0.5 * (d.b / 2) * np.tan(np.radians(20))
P(f"\nT casco (CP 0,68, deadrise 20 gr, rho 1,000) = {Tc:.3f} m; T total (+0,60) = {Tc+0.60:.3f} m (A3: 1,55 de diseno)")
kb = cierre.kb_bm(d, Delta)
P(f"KMt indicativo con T casco 0,94: {kb['KMt'][0]:.2f}-{kb['KMt'][1]:.2f} m (KB {kb['KB_rango'][0]:.2f}-{kb['KB_rango'][1]:.2f} + BM {kb['BM']:.2f}); GM indicativo {kb['KMt'][0]-r['KG']:.2f}-{kb['KMt'][1]-r['KG']:.2f} m (NO adoptado)")

# ---------- grafico ----------
fig, ax = plt.subplots(1, 2, figsize=(12, 4.8))
V = np.array([q["V"] for q in rows]); Rs = np.array([q.get("R_sav", np.nan) for q in rows]); Rm = np.array([q["R_ms"] if q["FnV"] >= 1.0 else np.nan for q in rows])
ext = np.array([q["ms_extrap"] for q in rows])
Vc = 10.8  # FnV = 1
for a, (ys, ym, lab) in zip(ax, [(Rs, Rm, "R total [kN]"), (Rs * V * KN, Rm * V * KN, "P_E [kW]")]):
    a.plot(V[~ext], ym[~ext], "o-", color="#1f77b4", label="Mercier-Savitsky (Fn$_\\nabla$ 1-2)")
    a.plot(V[ext], ym[ext], "o--", color="#1f77b4", alpha=.35, label="M-S extrapolado")
    a.plot(V, ys, "s-", color="#d95f02", label="Savitsky acotado (Cv>=1)")
    a.axvline(21, color="gray", ls=":"); a.set_xlabel("V [kn]"); a.set_ylabel(lab); a.grid(alpha=.3); a.set_xlim(0, 26); a.legend(fontsize=8)
ax[0].set_title("Resistencia (casco + apendices 12 % + aire)")
ax[1].set_title(f"Potencia efectiva; Delta {Delta:.1f} t, LCG {LCGx/lw:.3f} Lw")
ax[1].plot([0, 26], [0.9 * MCR * pf["eta_total"]] * 2, "k--", lw=.8)
ax[1].text(0.5, 0.9 * MCR * pf["eta_total"] + 15, "0,9 MCR x $\\eta$ total (limite 4.11)", fontsize=8)
plt.tight_layout(); plt.savefig(os.path.join(OUT, "curva_R_PE_V_opcionB.png"), dpi=140)

open(os.path.join(OUT, "resultados_cierre_final_opcionB.txt"), "w").write("\n".join(L))
