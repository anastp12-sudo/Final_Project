"""A7 C4-V01: equilibrio libre trimado y GMc de las 18 condiciones con los items C4 (A7), vs c4_k1k9_v3.txt de A4 (GMc, T) y c1_condiciones_resumen (v14)."""
import os, sys, csv, re, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c5_common as C
V14, M = C.V14, C.M
A = C.cargas()
c = V14.CascoT(801)
v14 = {r["id"]: r for r in csv.DictReader(open(os.path.join(C.R, "agente4", "c1_salida", "c1_condiciones_resumen.csv")))}
a4 = {}
for l in open(os.path.join(C.R, "agente4", "c5_salida", "c5_k1k9_v2.txt")):
    m = re.match(r"(\S+)\s+KGv ([\d.]+) .*?LCG ([\d.]+) TCG ([+-][\d.]+) GMc ([\d.]+) T ([\d.]+)", l)
    if m and not m.group(1).endswith("ref"): a4[m.group(1)] = dict(KGv=float(m.group(2)), LCG=float(m.group(3)), TCG=float(m.group(4)), GMc=float(m.group(5)), T=float(m.group(6)))
out = {}; L = []
def P(s=""): print(s); L.append(s)
P(f"{'cond':7s} {'W':>7s} {'LCG':>6s} {'dLCG A4':>8s} {'KGv':>6s} {'dKGv A4':>8s} {'TCG':>7s} {'dTCG':>7s} | {'T':>6s} {'dT A4':>7s} {'asient cm':>9s} {'v14':>6s} {'KMt':>6s} {'GMc':>6s} {'dGMc A4':>8s} {'escora':>6s}")
for k, a in A.items():
    e = c.equilibrio(a["W"]/M.RHO, (a["LCG"], 0.0, a["KG"]), 0.0, guess=(0.95, 0.0)); T, th = e["T"], e["th"]
    h = c.hidro_vertical(T, th); KMt = h["KMt"]; GMc = KMt - a["KGv"]
    as_cm = np.tan(np.radians(th))*19.5*100; as14 = 100*M.LW*np.tan(np.radians(float(v14[k]["asiento_deg"])))
    esc = np.degrees(np.arctan(abs(a["TCG"])/GMc))
    out[k] = dict(W=a["W"], LCG=a["LCG"], TCG=a["TCG"], KG=a["KG"], KGv=a["KGv"], T=T, th=th, as_cm=as_cm, KMt=KMt, GMc=GMc, esc=esc)
    r = a4.get(k)
    P(f"{k:7s} {a['W']:7.3f} {a['LCG']:6.4f} {a['LCG']-r['LCG']:+8.4f} {a['KGv']:6.4f} {a['KGv']-r['KGv']:+8.4f} {a['TCG']:+7.4f} {a['TCG']-r['TCG']:+7.4f} | {T:6.4f} {T-r['T']:+7.4f} {as_cm:+9.2f} {as14:+6.2f} {KMt:6.3f} {GMc:6.3f} {GMc-r['GMc']:+8.4f} {esc:6.3f}")
json.dump(out, open(os.path.join(H, os.environ.get("C5_SAL", "salida"), "c5_01_hidro.json"), "w"), indent=1)
open(os.path.join(H, os.environ.get("C5_SAL", "salida"), "c5_01_hidro.txt"), "w").write("\n".join(L))
