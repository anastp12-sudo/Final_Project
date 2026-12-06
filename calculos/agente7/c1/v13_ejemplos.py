"""C1-V30: ejemplos resueltos 6.3, 6.4, 6.5 del cuadernillo recalculados con el motor A7."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import a7_motor as M
c = M.Casco(2001); L = []
def P(s=""): print(s); L.append(s)
def cond(W, LCG, KG, FS=0.0, label=""):
    KGv = KG + FS / W
    e = c.equilibrio(W / M.RHO, (LCG, 0, KGv), 0.0, guess=(0.93, 0.0)); T, th = e["T"], e["th"]
    h = c.hidro_vertical(T, th); tg = np.tan(np.radians(th))
    Tpp, Tpr = T + M.LW / 2 * tg, T - M.LW / 2 * tg
    e1 = c.equilibrio(W / M.RHO, (LCG, 0, KGv), 0.25, guess=(T, th)); GMslope = e1["GZ"] / np.sin(np.radians(0.25))
    P(f"{label}: W {W:.3f} LCG {LCG:.3f} KG {KG:.4f} KGv {KGv:.4f} | T {T:.4f} Tpp {Tpp:.4f} Tpr {Tpr:.4f} asiento {100*M.LW*tg:+.2f} cm | KMt(plano trimado) {h['KMt']:.4f} | KMt-KGv {h['KMt']-KGv:.4f} | GM pendiente GZ {GMslope:.4f} | Fb Ppr {1000*(3.050-Tpr):.0f} mm")
    return T, Tpp, Tpr, h, GMslope
P("--- Ejemplo 1 (C5): informe KMt 4,160; KGv 1,844; GMc 2,317 (ej.1) / 2,310 (hoja 7.4 y tabla 7.1)")
cond(29.2347, 8.684, 1.8380, 0.1758, "C5 (A7, items A4)")
import json
cs = json.load(open(os.path.join(H, "salida", "cargas_a7.json")))["C5"]; cond(cs["W"], cs["LCG"], cs["KG"], cs["FS"], "C5 (A7 exacto)")
P("--- Ejemplo 2 (C5 + 0,40 t en x 15, y 0, z 2,9): informe Delta 29,635; LCG 8,769; KG 1,852; KGv 1,858; KMt 4,118; T 0,925; Tpp 0,862; Tpr 0,988; GMc 2,259; Fb 2062")
W0 = cs["W"]; W = W0 + 0.40; LCG = (W0 * cs["LCG"] + 0.4 * 15.0) / W; KG = (W0 * cs["KG"] + 0.4 * 2.9) / W
P(f"  aritmetica A7: W {W:.3f} LCG {LCG:.3f} KG {KG:.4f} KGv {KG + cs['FS']/W:.4f}  (informe usa 'peso 8,684 x 29,235' redondeado)")
T, Tpp, Tpr, h, gm = cond(W, LCG, KG, cs["FS"], "C5+0,4 t (A7)")
P(f"  GMc (KMt - KGv) {h['KMt'] - KG - cs['FS']/W:.4f}; GM pendiente {gm:.4f}")
kg_lim = 2.528 + 0.6 * (2.545 - 2.528); P(f"  KG limite 29,6 t (interpolacion de la tabla 8): {kg_lim:.4f} (informe 2,539); -0,10 = {kg_lim-0.1:.4f}")
P("--- Ejemplo 3: d_a 0,900, d_f 0,950")
da, df = 0.900, 0.950; Tpp = da; Tpr = da + 19.5 / 16 * (df - da); T = (Tpp + Tpr) / 2; t = Tpp - Tpr
P(f"  Tpr {Tpr:.4f} T {T:.4f} t {t:.4f}")
th = np.degrees(np.arctan(t / 19.5)); h = c.hidro_vertical(T, th); Dex = h["V"] * 1.025
h0 = c.hidro_vertical(0.930); P(f"  tabla 9.1 a T 0,930 (A7): Delta {h0['V']*1.025:.3f} TPC {h0['TPC']:.4f} LCF {h0['LCF']:.3f}  (informe 30,866 / 0,732 / 7,914)")
corr = 100 * t * h0["TPC"] * (9.75 - h0["LCF"]) / 19.5; P(f"  correccion 1.er orden {corr:+.3f} t -> {h0['V']*1.025 + corr:.3f} t ; Delta exacto (volumen con asiento) {Dex:.3f} t (informe 30,446)")
open(os.path.join(H, "salida", "v13_ejemplos.txt"), "w", encoding="utf-8").write("\n".join(L))
