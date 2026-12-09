"""Recalculo de cifras de A3-121..126 con el motor propio. Salida: salida/revision_a3.txt"""
import os, sys, math, csv
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import motor as MO, c1_geom as G
OUT = os.path.join(H, "salida"); L = []
def P(s=""): print(s); L.append(s)
F = MO.CascoA3(); M = MO.Motor(F, F.Lw); c = F.c; Lw = F.Lw
P("[A3-121] Parametros de francobordo")
D = 2.45; z85 = 0.85*D
xa, xf = float(c.x_transom(z85)), c.x_stem(z85); L85 = xf - xa
P(f"  0,85 D = {z85:.4f} m; popa (espejo) x = {xa:.3f}; roda x = {xf:.3f} => L85 = {L85:.3f} m (A3: -0,077 / 20,313 / 20,390); 0,96 L85 = {0.96*L85:.3f} (A3 19,574)")
V85 = M.vol(z85, 0.0, 0.0)[0]
for Lf, nm in ((19.913, "L LL'66 (roda - eje de mechas 0,40 m)"), (0.96*L85, "0,96 L85")):
    P(f"  Cb(0,85 D) con L = {Lf:.3f} ({nm}), B 6,00: V(0,85 D) {V85:.2f} m3 -> Cb = {V85/(Lf*6.0*z85):.3f} (A3: 129,9 m3; 0,522 / 0,531)")
Vdeck = M.vol(8.0, 0.0, 0.0)[0]; Vcas = G.casilla(c)[2]
P(f"  Volumen del casco hasta la cubierta (plano muy alto, espejo inclinado): {Vdeck:.1f} m3 (A3 180,6); casilla {Vcas:.1f} m3")
for V, nm in ((Vdeck, "sin casilla"), (Vdeck+Vcas, "con casilla")):
    K1 = 0.2 + 0.02*math.log10(V); P(f"  GT ({nm}) = K1 V = {K1:.5f} x {V:.1f} = {K1*V:.1f}  (Convenio 1969: formula de A3, fuera de fuentes [NV]; A4-98 'GT ~ 100' era una sobreestimacion de ~2x: RETIRADO)")
P("\n[A3-122] Francobordo 4-17 4.3.1.2: 75 Lw + 230 = %.1f mm" % (75*Lw+230))
zpr = 3.050; fbreq = (75*Lw+230)/1000
_r0 = {r["id"]: r for r in csv.DictReader(open(os.path.join(H, "..", "c1_salida", "c1_condiciones_resumen.csv")))}
for cid, Tpr in [(k, float(_r0[k]["Tpr"])) for k in ("C1", "C2", "C5", "C7", "C4")]:
    P(f"  {cid}: fb(Ppr) = {zpr:.3f} - {Tpr:.4f} = {1000*(zpr-Tpr):.0f} mm  >= {1000*fbreq:.1f}  ({(zpr-Tpr)/fbreq:.2f}x)")
Tpr_max = zpr - fbreq; t_m = 0.074
P(f"  Tpr max = {Tpr_max:.4f} m; con asiento +7,4 cm: T medio max = {Tpr_max+t_m/2:.4f} m")
tt = math.atan(t_m/Lw); T_m = Tpr_max + (Lw/2)*math.tan(tt); h = M.hidro(T_m, math.degrees(tt))
P(f"  Delta de casco a T medio {T_m:.3f} m con ese asiento (motor): {h['Delta']:.1f} t (A3: ~69 t; plena carga 32,9 t; con forro y apendices +1,8 % -> {h['Delta']*1.0182:.1f} t)")
P("\n[A3-123] Marcas: Delta_tab + correccion de asiento vs Delta exacto (T medio a Lw/2, asiento libre)")
_rs = {r["id"]: r for r in csv.DictReader(open(os.path.join(H, "..", "c1_salida", "c1_condiciones_resumen.csv")))}
for cid, W, LCG in [(k, float(_rs[k]["W"]), float(_rs[k]["LCG"])) for k in ("C1", "C5")]:
    e = M.equilibrio(W/1.025, LCG, 0.0, guess=(0.93, 0.0)); T = e["T"]; th = e["th"]; t_cm = 100*Lw*math.tan(math.radians(th))
    h0 = M.hidro(T, 0.0); h1 = M.hidro(T, th)
    corr = t_cm*h0["TPC"]*(Lw/2 - h0["LCF"])/Lw
    P(f"  {cid}: T {T:.4f} asiento {t_cm:+.2f} cm: Delta_tab(T, asiento 0) {h0['Delta']:.3f} + correccion {corr:+.3f} = {h0['Delta']+corr:.3f} t; exacto (T, asiento) {h1['Delta']:.3f} t (peso {W}) -> dif de la 1ra correccion {100*((h0['Delta']+corr)/h1['Delta']-1):+.2f} %")
P("  Con A3 (T 0,952; +7,3 cm; tabla A3 32,44): la dif de +0,18 % se reproduce con mi motor solo si se usa su T/asiento; la 1ra correccion es de 1er orden: 2do orden ~ +-0,05 t. No hay discrepancia de motor: usar Delta exacto (tabla Delta-LCG) en lugar de la 1ra correccion.")
P("\n[A3-124] Forro: S t / V = 81,96 x 0,006 / 33,708 = %.2f %%; calado -0,8 cm (c1_tablas [6])" % (100*81.962*0.006/33.708))
P("\n[A3-125] Angulos de inundacion de A3 (asiento fijo +0,217 gr, plena) vs motor (trim libre, C1): ver inundacion.csv")
rows = [r for r in csv.DictReader(open(os.path.join(OUT, "inundacion.csv"))) if r["cond"] == "C1"]
A3v = {"BORDE_CUBIERTA (trancanil)": "33,2", "S_LAT_E": "84,5", "S_VENT_E": "84,9", "ESC_MOT_E": "69,9", "TF_LLENADO_VENTEO": "47,9"}
for r in rows:
    if r["id"] in A3v: P(f"  {r['id']:28s} A3 {A3v[r['id']]:>5s}  motor {r['phi_inund']}")
open(os.path.join(OUT, "revision_a3.txt"), "w", encoding="utf-8").write("\n".join(L))
