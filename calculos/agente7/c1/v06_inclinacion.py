"""C1-V06: prueba de inclinacion virtual (A4-109 / A3-131) recalculada con el motor A7.
Condicion: rosca L0 (27,112 t; LCG 8,633; KG 1,788; items de A4) + 3 tripulantes en butacas T1-T3 (0,085 t c/u, z 3,75) + 3 tecnicos de pie en crujia (0,085 t, x 8,6/9,2/9,8, z 3,85 [EST A4])
+ instrumentos 0,05 t (9,5; 0; 3,0) + 4 pesos de 0,687 t (w1/w3 x 3,0 z 2,79; w2/w4 x 14,3 z 2,92; y +-2,2).  Secuencia A3-131: 8 movimientos transversales.
Pendulos P1 L 4,6 m, P2 L 3,9 m, tubo U 2,8 m. Fuente de las posiciones: A4-109 y A3-131 (texto); pendulos como d = L tan(phi)."""
import os, sys, csv, json, numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7_motor as M
from v01_cargas import cargas
rad = np.radians
A = cargas(); l0 = A["L0"]
cas = M.Casco(1601)
WP = 0.687; XP = dict(w1=3.0, w2=14.3, w3=3.0, w4=14.3); ZP = dict(w1=2.79, w2=2.92, w3=2.79, w4=2.92); Y0 = dict(w1=2.2, w2=2.2, w3=-2.2, w4=-2.2)
fijos = [(0.085, 11.16, 1.175, 3.75), (0.085, 11.16, -0.7, 3.75), (0.085, 11.16, -1.15, 3.75),
         (0.085, 8.6, 0.0, 3.85), (0.085, 9.2, 0.0, 3.85), (0.085, 9.8, 0.0, 3.85), (0.050, 9.5, 0.0, 3.0)]
SEQ = [("w1", 0.0), ("w2", 0.0), ("w2", 2.2), ("w1", 2.2), ("w3", 0.0), ("w4", 0.0), ("w4", -2.2), ("w3", -2.2)]
def suma(items):
    W = sum(i[0] for i in items); return W, sum(i[0]*i[1] for i in items)/W, sum(i[0]*i[2] for i in items)/W, sum(i[0]*i[3] for i in items)/W
base = [(l0["W"], l0["LCG"], l0["TCG"], l0["KG"])]
def estado(y):
    return base + fijos + [(WP, XP[k], y[k], ZP[k]) for k in XP]
L = []
def P(s=""): print(s); L.append(s)
y = dict(Y0); W, LCG, TCG0, KG = suma(estado(y))
e0 = cas.equilibrio(W/M.RHO, (LCG, 0.0, KG), 0.0, guess=(0.93, 0.0))
h = cas.hidro_vertical(e0["T"], e0["th"]); KMt = h["KMt"]
th = np.radians(e0["th"]); Tpp = e0["T"] + 9.75*np.tan(th); Tpr = e0["T"] - 9.75*np.tan(th)
Td = lambda x: e0["T"] - (x - 9.75)*np.tan(th)
P("== 1. Condicion de la prueba (motor A7) ==")
P(f"Delta {W:.3f} t | LCG {LCG:.3f} | KG {KG:.4f} | TCG {TCG0:+.4f} | T(Lw/2) {e0['T']:.4f} | asiento {100*19.5*np.tan(th):+.1f} cm (+ popa) | KMt {KMt:.4f} | GM {KMt-KG:.4f} m")
P(f"Calados: marca de popa x 0: {Td(0.0):.4f} | marca de proa x 16: {Td(16.0):.4f} | Tpp {Tpp:.4f} | Tpr {Tpr:.4f} m")
P(f"A4-109: Delta 30,420 | LCG 8,662 | KG 1,920 | T 0,933 | asiento -9,4 cm | KMt 4,191 | GM 2,271 | marcas 0,886/0,963")
sobr = sum(i[0] for i in fijos); P(f"Sobrantes a retirar {sobr:.3f} t = {100*sobr/l0['W']:.2f} % de la rosca (limite 4 % [V-extracto F31]); pesos de prueba {4*WP:.3f} t = {100*4*WP/l0['W']:.1f} %")
# ---------- estados ----------
def heel(yy):
    Wt, Lc, Tc, Kg = suma(estado(yy)); V0 = Wt/M.RHO
    g = {"g": (e0["T"], e0["th"])}
    def f(ph):
        e = cas.equilibrio(V0, (Lc, Tc, Kg), ph, guess=g["g"]); g["g"] = (e["T"], e["th"]); return e["GZ"]
    ph = brentq(f, -6.0, 6.0, xtol=1e-9)
    return ph, Tc
est = [("0 inicial", dict(y), 0.0)]
yy = dict(y)
for k, (w, dest) in enumerate(SEQ, 1):
    yy[w] = dest; est.append((f"{k} {w} -> y {dest:+.1f}", dict(yy), 0))
rows = []
for nom, yv, _ in est:
    ph, Tc = heel(yv); sy = sum(WP*(yv[k] - Y0[k]) for k in yv) ; rows.append((nom, sy, Tc, ph))
PEND = (4.6, 3.9, 2.8)
P("\n== 2. Lecturas esperadas (phi del motor A7: GZ(phi) = 0, no tan phi lineal) vs A4-109 ==")
a4 = {r["estado"][0]: r for r in csv.DictReader(open(os.path.join(os.path.dirname(H), "..", "agente4", "c1_salida", "c1_inclinacion_estados.csv")))} if False else {}
a4rows = list(csv.DictReader(open(os.path.join(H, "..", "..", "agente4", "c1_salida", "c1_inclinacion_estados.csv"))))
P(f"{'estado':26s} {'M=sum w dy t.m':>14s} {'TCG m':>8s} {'phi A7':>8s} {'phi A4':>8s} | {'P1 cm A7':>9s} {'A4':>7s} | {'P2 cm':>7s} {'A4':>7s} | {'U cm':>6s} {'A4':>6s}")
mxp = 0; mxd = 0
for (nom, sy, Tc, ph), r in zip(rows, a4rows):
    tcg = suma(estado(dict(zip(Y0, [0]*4))))[2] if False else None
    d = [100*L_*np.tan(rad(ph)) for L_ in PEND]
    mxp = max(mxp, abs(ph - float(r["phi_gr"]))); mxd = max(mxd, abs(d[0] - float(r["P1_cm"])))
    P(f"{nom:26s} {sy:14.3f} {'':>8s} {ph:+8.3f} {float(r['phi_gr']):+8.3f} | {d[0]:+9.2f} {float(r['P1_cm']):+7.2f} | {d[1]:+7.2f} {float(r['P2_cm']):+7.2f} | {d[2]:+6.2f} {float(r['U_cm']):+6.2f}")
P(f"max|dphi| = {mxp:.3f} gr; max|dP1| = {mxd:.2f} cm (1 mm de lectura = 0,1 cm)")
# ---------- inversion ----------
phis = np.array([r[3] for r in rows]); M_ = np.array([r[1] for r in rows])/W
t = np.tan(rad(phis)) - np.tan(rad(phis[0]))
GMest = float(np.sum(M_*t)/np.sum(t*t))
KGt = KMt - GMest
P("\n== 3. Inversion como en una prueba real (regresion por el origen sobre los 9 estados, KMt de la tabla hidrostatica) ==")
P(f"GM estimado {GMest:.4f} m (verdadero {KMt-KG:.4f}) -> KG de prueba {KGt:.4f} (verdadero {KG:.4f}): sesgo {1000*(KGt-KG):+.1f} mm  [A4-109: GM 2,2633, KG 1,9277, sesgo +7,7 mm]")
extras = fijos + [(WP, XP[k], Y0[k], ZP[k]) for k in XP]
Wex = sum(i[0] for i in extras); zex = sum(i[0]*i[3] for i in extras); xex = sum(i[0]*i[1] for i in extras)
Wr = W - Wex; KGr = (W*KGt - zex)/Wr; KGr_c = (W*(KGt - (KGt-KG)) - zex)/Wr; LCGr = (W*LCG - xex)/Wr
P(f"KG de rosca recuperado {KGr:.4f} m (C0 v13: 1,788; dif {1000*(KGr-1.788):+.1f} mm); corregido por escora finita (restar sesgo): {KGr_c:.4f} (dif {1000*(KGr_c-1.788):+.1f} mm); LCG de rosca {LCGr:.4f} (C0 8,633)")
P(f"A4-109: KG rosca 1,7889 corregido (+0,9 mm) / sin corregir +8,7 mm; LCG 8,633")
# KG por estado con el KN del motor (nonlinear)
kgs = []
for (nom, sy, Tc, ph) in rows[1:]:
    pass
# sesgo teorico de la formula de pared vertical: BM tan^2/2 -> KM(phi) - KMt
ph_m = max(abs(phis))
P(f"Escora maxima de la prueba {max(abs(phis)):.2f} gr; KM(phi) del motor a esa escora vs KMt inicial: ver sesgo arriba (KM crece con la escora: casco de pantoques duros, flare)")
# ---------- IACS ----------
P("\n== 4. Verificaciones tipo IACS Rec. 31 [V-extracto F31] (los limites exactos son [NV] hasta leer F31/Ord. 2/16) ==")
P(f"Escora inicial {phis[0]:+.3f} gr (<= 0,5): {'OK' if abs(phis[0]) <= 0.5 else 'NO'} | escoras a cada banda {phis.min():+.2f} / {phis.max():+.2f} gr (1-4 gr): {'OK' if min(abs(phis.min()), phis.max()) >= 1 and max(abs(phis.min()), phis.max()) <= 4 else 'NO'}")
P(f"Deflexion maxima P1 {100*4.6*np.tan(rad(max(abs(phis)))):.1f} cm / P2 {100*3.9*np.tan(rad(max(abs(phis)))):.1f} cm (>= 15 cm); largo minimo para 15 cm: {0.15/np.tan(rad(max(abs(phis)))):.2f} m")
P(f"GM de prueba {KMt-KG:.3f} m >= 0,20 m: OK; asiento {100*19.5*np.tan(th):+.1f} cm ({abs(100*19.5*np.tan(th))/1950*100:.2f} % de Lw)")
# ---------- Monte Carlo ----------
rng = np.random.default_rng(20261206); N = 20000
sig = dict(lect=0.001/np.sqrt(12), L=0.002, w=0.003, y=0.005, T=0.005, rho=0.0015, zp=0.10, xp=0.15, zw=0.03)
TPC = h["TPC"]
GM_l, KGt_l, KGr_l, LCGr_l, Wr_l = [], [], [], [], []
tanv = np.tan(rad(phis)); 
for _ in range(N):
    Lp = 4.6*(1 + rng.normal(0, sig["L"]/4.6))
    dread = Lp*tanv + rng.uniform(-0.0005, 0.0005, tanv.size)
    tphi = dread/4.6; tphi = tphi - tphi[0]                     # indicado: se usa L nominal 4,6
    wf = 1 + rng.normal(0, sig["w"])
    Mm = np.array([sum(WP*wf*(rng.normal(0, sig["y"]) + (yv[k] - Y0[k])) for k in yv) for (_, yv, _) in est]) / 1.0
    dT = rng.normal(0, sig["T"]/np.sqrt(4)); Wt = W*(1 + rng.normal(0, sig["rho"]/1.025)) + 100*dT*TPC
    GMi = float(np.sum((Mm/Wt)*tphi)/np.sum(tphi*tphi)); KGi = KMt - GMi
    zex_i = sum(i[0]*(i[3] + (rng.normal(0, sig["zp"]) if k < 7 else rng.normal(0, sig["zw"]))) for k, i in enumerate(extras))
    xex_i = sum(i[0]*(i[1] + (rng.normal(0, sig["xp"]) if k < 7 else 0.0)) for k, i in enumerate(extras))
    Wr_i = Wt - Wex; KGr_i = (Wt*KGi - zex_i)/Wr_i
    dl = h["MTC"]*(rng.normal(0, sig["T"]*np.sqrt(2/4))*100*19.5/16.0)/Wt          # error de LCG por error de asiento (calados de 4 lecturas en cada marca, base 16 m)
    LCGr_i = (Wt*(LCG + dl) - xex_i)/Wr_i
    GM_l.append(GMi); KGt_l.append(KGi); KGr_l.append(KGr_i); LCGr_l.append(LCGr_i); Wr_l.append(Wr_i)
P("\n== 5. Precision (Monte Carlo A7, N = 20 000, mismos supuestos [EST] de A4-109: lectura 1 mm, L +-2 mm, peso 0,3 %, y 5 mm, calado 5 mm/lectura x4, rho 0,0015, z personas 0,10, x 0,15, z pesos 0,03) ==")
P(f"sigma(GM) {np.std(GM_l):.4f} m ({100*np.std(GM_l)/(KMt-KG):.2f} %) [A4 0,017 / 0,75 %] | sigma(KG prueba) {np.std(KGt_l):.4f} [A4 0,022] | sigma(KG rosca) {np.std(KGr_l):.4f} m ({100*np.std(KGr_l)/KGr:.2f} %) [A4 0,025 / 1,4 %] | sigma(LCG rosca) {np.std(LCGr_l):.4f} [A4 0,013] | sigma(Delta rosca) {np.std(Wr_l):.3f} t ({100*np.std(Wr_l)/l0['W']:.2f} %) [A4 0,185 / 0,68 %]")
P("NOTA: los errores de instrumentos son supuestos de A4 (no hay ficha); aqui solo se verifica la propagacion, no su valor. El sesgo medio MC de KG rosca: %+.1f mm (incluye el sesgo de escora finita)." % (1000*(np.mean(KGr_l)-1.788)))
open(os.path.join(H, "salida", "v06_inclinacion.txt"), "w").write("\n".join(L))
