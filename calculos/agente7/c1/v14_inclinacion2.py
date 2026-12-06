"""C1-V31..: prueba de inclinacion virtual REVISADA (A3-148 / A4-115, informe sec. 11): pesos de 0,687 t con y inicial -1/-2/+2/+1, tecnicos en (8,60;+0,6), (9,80;-0,6), (11,0;0).
Items segun informe 11.2 y c1_inclinacion.txt (solo como dato). Recalculo con el motor A7: phi por GZ=0 (no lineal), pendulos d = L tan(phi), inversion (regresion por el origen, 9 estados), sesgo de escora finita, rosca."""
import os, sys, numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7_motor as M
rad = np.radians; cas = M.Casco(1601)
WP = 0.687; XP = dict(w1=3.0, w2=14.3, w3=3.0, w4=14.3); ZP = dict(w1=2.79, w2=2.92, w3=2.79, w4=2.92); Y0 = dict(w1=-1.0, w2=-2.0, w3=2.0, w4=1.0)
ros = (27.1124, 8.633, 0.0001, 1.788)   # L0 (cargas_a7: W 27,1124; TCG +0,0001; KGv 1,788)
import json; l0 = json.load(open(os.path.join(H, "salida", "cargas_a7.json")))["L0"]; ros = (l0["W"], l0["LCG"], l0["TCG"], l0["KG"])
fijos = [(0.085, 11.16, 1.18, 3.75), (0.085, 11.16, -0.70, 3.75), (0.085, 11.16, -1.15, 3.75),
         (0.085, 8.6, 0.6, 3.85), (0.085, 9.8, -0.6, 3.85), (0.085, 11.0, 0.0, 3.85), (0.050, 9.5, 0.0, 3.0)]
SEQ = [("w1", 1.0), ("w2", 2.0), ("w1", -1.0), ("w2", -2.0), ("w3", -2.0), ("w4", -1.0), ("w3", 2.0), ("w4", 1.0)]
def suma(it):
    W = sum(i[0] for i in it); return W, sum(i[0]*i[1] for i in it)/W, sum(i[0]*i[2] for i in it)/W, sum(i[0]*i[3] for i in it)/W
def estado(y): return [ros] + fijos + [(WP, XP[k], y[k], ZP[k]) for k in XP]
L = []
def P(s=""): print(s); L.append(s)
y = dict(Y0); W, LCG, TCG0, KG = suma(estado(y))
e0 = cas.equilibrio(W / M.RHO, (LCG, 0.0, KG), 0.0, guess=(0.93, 0.0)); h = cas.hidro_vertical(e0["T"], e0["th"]); KMt = h["KMt"]
th = np.radians(e0["th"]); Td = lambda x: e0["T"] - (x - 9.75) * np.tan(th)
P("== 1. Condicion de la prueba (motor A7, items revisados) ==")
P(f"Delta {W:.3f} | LCG {LCG:.3f} | KG {KG:.4f} | TCG {TCG0:+.4f} | T {e0['T']:.4f} | asiento {100*19.5*np.tan(th):+.1f} cm (+ popa) | KMt {KMt:.4f} | GM {KMt-KG:.4f}  [informe: 30,420; 8,667; 1,920; -0,002; 0,933; -9,6; 4,188; 2,268]")
P(f"Marcas: popa x0 {Td(0.0):.4f} proa x16 {Td(16.0):.4f}; Tpp {e0['T']+9.75*np.tan(th):.4f} Tpr {e0['T']-9.75*np.tan(th):.4f}  [informe: 0,885 / 0,964; 0,885 / 0,981]")
sobr = sum(i[0] for i in fijos); P(f"Sobrantes {sobr:.3f} t = {100*sobr/ros[0]:.2f} % de la rosca; pesos de prueba {4*WP:.3f} t = {100*4*WP/W:.1f} % de Delta (informe: 0,560 t = 2,07 %; 9,0 %)")
def heel(yy):
    Wt, Lc, Tc, Kg = suma(estado(yy)); V0 = Wt / M.RHO; g = {"g": (e0["T"], e0["th"])}
    def f(ph):
        e = cas.equilibrio(V0, (Lc, Tc, Kg), ph, guess=g["g"]); g["g"] = (e["T"], e["th"]); return e["GZ"]
    return brentq(f, -6.0, 6.0, xtol=1e-9), Tc
yy = dict(y); est = [("0 inicial", dict(y))]
for k, (w, d) in enumerate(SEQ, 1): yy[w] = d; est.append((f"{k} {w} -> {d:+.1f}", dict(yy)))
rows = []
for nom, yv in est:
    ph, Tc = heel(yv); rows.append((nom, sum(WP * yv[k] for k in yv), Tc, ph))
inf = [-0.04, 1.10, 3.41, 2.24, -0.04, -2.33, -3.50, -1.19, -0.04]
infP1 = [-0.4, 8.8, 27.4, 18.0, -0.4, -18.8, -28.1, -9.5, -0.4]
P("\n== 2. Escoras y elongaciones esperadas: A7 (GZ=0) vs informe 11.4 ==")
mxp = mxd = 0
for (nom, sy, Tc, ph), pi, p1 in zip(rows, inf, infP1):
    d = [100 * L_ * np.tan(rad(ph)) for L_ in (4.6, 3.9, 3.0, 2.8)]; mxp = max(mxp, abs(ph - pi)); mxd = max(mxd, abs(d[0] - p1))
    P(f"{nom:20s} sum y {sy/WP:+5.1f} TCG {Tc:+.4f} phi {ph:+7.3f} (informe {pi:+.2f}) P1 {d[0]:+7.2f} ({p1:+.1f}) P2 {d[1]:+6.2f} P3 {d[2]:+6.2f} U {d[3]:+6.2f}")
P(f"max|dphi| {mxp:.3f} gr; max|dP1| {mxd:.2f} cm")
phis = np.array([r[3] for r in rows]); Mm = np.array([r[1] for r in rows]) - rows[0][1]
Mm = Mm / W; t = np.tan(rad(phis)) - np.tan(rad(phis[0])); GM = float(np.sum(Mm * t) / np.sum(t * t)); KGt = KMt - GM
P(f"\n== 3. Inversion: GM {GM:.4f} (verdadero {KMt-KG:.4f}) KG prueba {KGt:.4f} (verdadero {KG:.4f}) sesgo {1000*(KGt-KG):+.1f} mm  [informe: GM 2,2505 en A4; sesgo +17,8 mm; KG prueba 1,938]")
# R2 recta M vs tan phi (procedimiento normativo)
r2 = 1 - np.sum((Mm - GM * t) ** 2) / np.sum((Mm - Mm.mean()) ** 2); desv = np.max(np.abs(Mm - GM * t)) / np.max(np.abs(Mm)) * 100
P(f"recta M/Delta vs tan(phi) por el origen: R2 {r2:.6f}, n {len(t)}, desvio max {desv:.2f} % del maximo (informe R2 0,999987; 0,29 %)")
extras = fijos + [(WP, XP[k], Y0[k], ZP[k]) for k in XP]
Wex = sum(i[0] for i in extras); zex = sum(i[0] * i[3] for i in extras); xex = sum(i[0] * i[1] for i in extras)
Wr = W - Wex; KGr = (W * KGt - zex) / Wr; KGr_c = (W * KG - zex) / Wr; LCGr = (W * LCG - xex) / Wr
P(f"KG rosca sin corregir {KGr:.4f} ({1000*(KGr-1.788):+.1f} mm vs 1,788); corregido (restando sesgo) {KGr_c:.4f} ({1000*(KGr_c-1.788):+.1f} mm); LCG rosca {LCGr:.4f}  [informe 1,808 / +20,0; 1,790 / +2,2]")
# KG por estado con KN no lineal: KG = (KN(phi) - TCG cos phi)/sin phi, con KN del propio motor (G a z=0, mismo LCG)
kgs = []
for (nom, sy, Tc, ph) in rows[1:]:
    if abs(ph) < 0.3: continue
    Wt, Lc, Tc2, _ = suma(estado(dict(zip(Y0, [0] * 4)))) if False else (None, None, None, None)
P("(sesgo por escora finita: KM(phi) - KMt; efecto = 1/2 * BM tan^2 phi para costados verticales)")
bm = h["KMt"] - h["KB"]; P(f"   BM {bm:.3f}; 1/2 BM tan^2(3,5 gr) = {1000*0.5*bm*np.tan(rad(3.5))**2:.1f} mm [informe: 6,6 mm]")
open(os.path.join(H, "salida", "v14_inclinacion2.txt"), "w", encoding="utf-8").write("\n".join(L))
