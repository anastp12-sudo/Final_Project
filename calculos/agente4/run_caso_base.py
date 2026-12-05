"""Ejecuta el caso base, la matriz de sensibilidad y genera tablas/figuras en calculos/agente4/salida/."""
import os, json, numpy as np, csv
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from params import Diseno
import cierre, normativa, potencia, muestra, carga

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "salida"); os.makedirs(OUT, exist_ok=True)
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)

d = Diseno()
P("=== CASO BASE (Opcion A del Agente 3, propuesta) ===", d)
pc = carga.perfil_carga()
P("\n--- C0.1.7 Perfil de carga ---")
for k, v in pc["personas"].items(): P(f"{k}: {v:.0f} kg")
P(f"viveres {pc['viveres_kg']:.0f} kg; agua dulce {pc['agua_dulce_L']:.0f} L; aguas residuales {pc['aguas_residuales_L']:.0f} L")
for k, v in pc["seguridad"].items(): P(f"  seguridad: {k}: {v:.0f} kg")

R = {}
for mat in ("aluminio", "acero"):
    from dataclasses import replace
    R[mat] = cierre.cerrar(replace(d, material=mat))
r = R["aluminio"]
P("\n--- C0.2.8 Peso en rosca por grupos (aluminio) [t, x/Lw desde espejo, z m] ---")
for k, (w, x, z) in r["G"].items(): P(f"{k:42s} {w:6.2f} t  x={x:.2f}  z={z:.2f}")
P(f"TOTAL rosca {r['W_rosca']:.2f} t; LCG rosca {r['lcg_rosca']:.3f} Lw; KG rosca {r['vcg_rosca']:.2f} m; rosca/(LOA*B) = {r['W_rosca'] / (d.LOA * d.B):.3f} t/m2")
P(f"Acero: rosca {R['acero']['W_rosca']:.2f} t; Delta cierra en {R['acero']['Delta']:.2f} t; MCR {R['acero']['P_MCR']:.0f} kW  (+{R['acero']['W_rosca'] - r['W_rosca']:.1f} t vs aluminio)")
P("LSW/(LOA*B) de la muestra (GRP/Al, F01+Ana):")
for p in muestra.regresion_lsw(): P("   ", p[0], f"{p[3]} t", f"{p[4]:.3f}")
rd = muestra.regresion_desplazamiento()
P(f"Regresion Delta = {rd['k']:.4f} (LOA*B)^{rd['a']:.3f}, n={rd['n']}, sigma_ln={rd['sigma_ln']:.2f} -> Delta({d.LOA*d.B:.1f} m2) = {rd['k'] * (d.LOA * d.B) ** rd['a']:.1f} t")

P("\n--- C0.2.9 Potencia (Savitsky + contraste) ---")
s = r["sav"]
for k in ("Cv", "Fn_L", "Fn_vol", "tau", "lam", "Lk_Lw", "lcp", "R_casco_kN", "R_apend_kN", "R_aire_kN", "R_tot_kN", "R_over_W", "LD", "PE_kW", "T_empuje_kN"):
    P(f"  {k} = {s[k]:.3f}")
if s.get("acotado"): P(f"  ACOTADO: Savitsky libre da Lk/Lw={s['Lk_Lw_libre']:.2f} (>1, no fisico), trim {s['tau_libre']:.1f} gr, R {s['R_tot_libre_kN']:.1f} kN; se adopta R con Lk=Lw (LCG equivalente {s['LCG_equiv_m'] / d.Lw:.3f} Lw)")
P("  validez:", {k: bool(v) for k, v in s["validez"].items()})
P("  propulsion:", {k: round(float(v), 3) for k, v in r["prop"].items()})
P(f"  Keller Ae/A0 min (D 0,85 m, Z=5) = {potencia.cavitacion_keller(d, s['T_empuje_kN']):.2f}")
Pc, rp = potencia.contraste_regresion(r["Delta"], d.V_kn)
P(f"  Contraste regresion P_inst = {rp['k']:.2f}(Delta V)^{rp['a']:.3f} (n={rp['n']}, sigma_ln={rp['sigma_ln']:.2f}) -> {Pc:.0f} kW instalada a Delta={r['Delta']:.1f} t y 21 kn (banda +-1 sigma {Pc*np.exp(-rp['sigma_ln']):.0f}-{Pc*np.exp(rp['sigma_ln']):.0f}); la muestra instala potencia para 24-30 kn")
# Admiralty
adm = r["Delta"] ** (2 / 3) * d.V_kn ** 3 / r["prop"]["PB_calma_kW"]
P(f"  Coef. Admiralty (Delta^2/3 V^3/P_B) = {adm:.0f}")

P("\n--- C0.2.10 Porte bruto ---")
for k, v in r["items"].items(): P(f"  {k}: {v:.0f} kg")
P(f"  PORTE BRUTO {r['DW']:.2f} t; combustible {r['comb']['L_util']:.0f} L utiles ({r['comb']['L_tanque']:.0f} L de tanque), autonomia {r['comb']['t_h']:.1f} h a 21 kn, consumo {r['comb']['caudal_Lh']:.0f} L/h")
P(f"  DELTA de cierre = {r['Delta']:.2f} t (rosca {r['W_rosca']:.2f} + DW {r['DW']:.2f}); iteraciones {r['iter']}")

P("\n--- C0.2.11 KG / LCG ---")
P(f"  Salida (100 %): Delta {r['Delta']:.2f} t, LCG {r['LCG_m']:.2f} m desde espejo = {r['LCG_frac']:.3f} Lw, KG {r['KG']:.2f} m (KG/D {r['KG'] / d.D:.2f})")
ll = r["llegada"]; P(f"  Llegada (10 % consumibles): Delta {ll['Delta']:.2f} t, LCG {ll['LCG_frac']:.3f} Lw, KG {ll['KG']:.2f} m")
kb = cierre.kb_bm(d, r["Delta"])
P(f"  Volumen {kb['nab']:.1f} m3; CB(Lw*b*T) {kb['CB']:.3f}; KB tipico {kb['KB_rango'][0]:.2f}-{kb['KB_rango'][1]:.2f} m; BM {kb['BM']:.2f} m; KMt {kb['KMt'][0]:.2f}-{kb['KMt'][1]:.2f} m -> GM indicativo {kb['KMt'][0] - r['KG']:.2f}-{kb['KMt'][1] - r['KG']:.2f} m (sin superficie libre)")
P("  Barrido de LCG (Savitsky, resistencia total a 21 kn):")
sw = cierre.barrido_lcg(d, r["Delta"], r["KG"])
for x, Rt, tau, lk in sw: P(f"    LCG {x:.2f} Lw: R {Rt:.1f} kN, trimado {tau:.1f} gr, Lk/Lw {lk:.2f}")

P("\n--- C0.2.13 Verificacion normativa ---")
v = normativa.verificar(r)
for f in v["filas"]: P(" | ".join(f))

P("\n--- Sensibilidades (cierre completo Delta-potencia) ---")
S = cierre.matriz_sensibilidad()
rows = []
P(f"{'caso':38s} {'rosca t':>8s} {'DW t':>6s} {'Delta t':>8s} {'PE kW':>6s} {'MCR kW':>7s} {'comb L':>7s} {'KG m':>6s} {'LCG/Lw':>7s} {'tau':>5s} {'Lk/Lw':>6s}")
for k, q in S.items():
    row = [k, q["W_rosca"], q["DW"], q["Delta"], q["sav"]["PE_kW"], q["P_MCR"], q["comb"]["L_tanque"], q["KG"], q["LCG_frac"], q["sav"]["tau"], q["sav"]["Lk_Lw"]]
    rows.append(row)
    P(f"{k:38s} {row[1]:8.1f} {row[2]:6.2f} {row[3]:8.1f} {row[4]:6.0f} {row[5]:7.0f} {row[6]:7.0f} {row[7]:6.2f} {row[8]:7.3f} {row[9]:5.1f} {row[10]:6.2f}")
with open(os.path.join(OUT, "sensibilidad.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["caso", "rosca_t", "DW_t", "Delta_t", "PE_kW", "MCR_kW", "comb_tanque_L", "KG_m", "LCG_Lw", "trim_gr", "Lk_Lw"]); w.writerows(rows)

# --- Matriz Delta provisoria 30 t (para comparar con la sugerencia del coordinador): Savitsky con Delta fijo
P("\n--- Potencia en funcion de Delta (Savitsky, LCG 0,44, KG 1,7; casco base) ---")
tabla = []
for Dl in (26, 28, 29, 30, 32, 34):
    ss = potencia.savitsky_acotado(d, Dl, 0.44 * d.Lw, 1.7); pf = potencia.potencia_freno(d, ss["PE_kW"])
    P(f"  Delta {Dl} t: R {ss['R_tot_kN']:.1f} kN, PE {ss['PE_kW']:.0f} kW, P_B {pf['PB_calma_kW']:.0f} kW, MCR adoptada {pf['MCR_adoptada_kW']:.0f} kW, trim {ss['tau']:.1f} gr, Lk/Lw {ss['Lk_Lw']:.2f}")

# --- figuras
Vs = np.arange(10, 27, 1.0); PBs = []; Rs = []
for V in Vs:
    try:
        q = potencia.savitsky(d, r["Delta"], r["LCG_m"], r["KG"], V_kn=V); PBs.append(potencia.potencia_freno(d, q["PE_kW"])["PB_calma_kW"]); Rs.append(q["R_tot_kN"])
    except Exception:
        PBs.append(np.nan); Rs.append(np.nan)
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].plot(Vs, PBs, "o-", label="P_B calma (Savitsky)"); ax[0].axhline(0.9 * r["P_MCR"], color="r", ls="--", label="90 % MCR adoptada"); ax[0].axhline(r["P_MCR"], color="k", ls=":", label="MCR adoptada")
ax[0].axvline(21, color="g", lw=0.8); ax[0].set_xlabel("V [kn]"); ax[0].set_ylabel("kW"); ax[0].legend(); ax[0].grid(alpha=.3); ax[0].set_title("Potencia al freno vs velocidad (caso base)")
ax[1].plot([x[0] for x in sw], [x[1] for x in sw], "o-"); ax[1].set_xlabel("LCG [fraccion de Lw desde el espejo]"); ax[1].set_ylabel("R total a 21 kn [kN]"); ax[1].grid(alpha=.3); ax[1].set_title("Sensibilidad al LCG")
plt.tight_layout(); plt.savefig(os.path.join(OUT, "potencia_caso_base.png"), dpi=130); plt.close()
# regresion potencia
pts = rp["puntos"]; x = np.array([p[1] * p[2] for p in pts]); y = np.array([p[3] for p in pts])
fig, ax = plt.subplots(figsize=(5.5, 4)); ax.loglog(x, y, "o", label="muestra (F01+Ana)")
xx = np.linspace(x.min(), x.max(), 50); ax.loglog(xx, rp["k"] * xx ** rp["a"], "r-", label="regresion"); ax.loglog([r["Delta"] * 21], [r["P_MCR"]], "g^", ms=10, label="caso base (MCR)")
ax.set_xlabel("Delta*V [t kn]"); ax.set_ylabel("P instalada [kW]"); ax.legend(); ax.grid(alpha=.3, which="both"); plt.tight_layout(); plt.savefig(os.path.join(OUT, "regresion_potencia.png"), dpi=130); plt.close()
open(os.path.join(OUT, "resultados_caso_base.txt"), "w", encoding="utf-8").write("\n".join(L))
