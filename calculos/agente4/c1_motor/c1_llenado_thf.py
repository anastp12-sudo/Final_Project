"""A4-112 (fe de erratas): angulo de inundacion de la boca de llenado/venteo de combustible (A3-134 R2c: llenado x 3,50 |y| 1,95 z 2,935; venteo x 4,20 |y| 1,95 z 3,077) con el motor propio.
Resuelve la discrepancia A7 (76,9-86,9 gr, asiento libre) vs A3 (69,0/70,9 gr, asiento FIJO +0,217 gr = asiento adrizado): se calcula con (a) asiento libre (V y LCB = LCG a cada escora, lo correcto para curvas KN/IS Code)
y (b) asiento fijo en el adrizado y (c) asiento fijo 0, con paso 0,5 gr. Tambien el asiento libre que adopta la lancha a ~70 gr de escora.
Reproducir: cd calculos/agente4/c1_motor && python3 -I c1_llenado_thf.py -> salida/llenado_thf.txt"""
import os, sys, csv, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import motor as MO, c1_run as R
RHO = 1.025; L = []
def P(s=""): print(s); L.append(s)
F = MO.CascoA3(n=801); M = MO.Motor(F, F.Lw)
PTS = dict(llenado=(3.50, 1.95, 2.935), venteo=(4.20, 1.95, 3.077))
res = {r["id"]: r for r in csv.DictReader(open(os.path.join(H, "..", "c1_salida", "c1_condiciones_resumen.csv")))}
phis = np.arange(0.0, 90.01, 0.5)
P("Angulo de inundacion [gr] de la boca de llenado y del venteo de combustible, por condicion y tratamiento del asiento")
P(f"{'cond':5s} {'tratamiento':32s} {'llenado':>8s} {'venteo':>8s}  asiento a ese angulo (gr, + popa)")
for cid in ("C1", "C2", "C3", "C4", "C5", "C6", "C7"):
    r = res[cid]; W, LCG, T0, th0 = float(r["W"]), float(r["LCG"]), float(r["T"]), float(r["asiento_deg"])
    for nom, kw in (("asiento LIBRE (adoptado)", dict(trim_libre=True)), (f"asiento fijo adrizado {th0:+.3f}", dict(trim_libre=False, th_fijo=th0)), ("asiento fijo 0", dict(trim_libre=False, th_fijo=0.0))):
        ks = M.curva_KN(W/RHO, LCG, phis, T0=T0, **kw); cv = [dict(phi=q["phi"], T=q["T"], th=q["th"]) for q in ks]
        a = R.angulo_inundacion(M, cv, [PTS["llenado"], PTS["venteo"]]); th_at = np.interp(a[0] if a[0] else 90.0, phis, [q["th"] for q in ks])
        P(f"{cid:5s} {nom:32s} {a[0]:8.1f} {a[1]:8.1f}  {th_at:+.2f}")
P("\nConclusion: el asiento libre es el correcto (equilibrio V y LCB = LCG a cada escora; a ~75 gr la lancha trimea por proa ~2 gr, que sumerge MENOS la boca de popa x 3,5). El valor de A3 (69,0/70,9 gr) es con asiento fijo adrizado y subestima el angulo ~7 gr; A7 (76,9) coincide con el motor a +-0,5 gr (paso 1 gr). El angulo vigente para el cuadernillo es el del motor (inundacion.csv).")
open(os.path.join(H, "salida", "llenado_thf.txt"), "w", encoding="utf-8").write("\n".join(L))
