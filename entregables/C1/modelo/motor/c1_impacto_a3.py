"""Impacto en pesos/centros de los cambios de arreglo propuestos por A3 (A3-125/126), por sensibilidad lineal sobre C1 y C5 (motor propio): dKG, dLCG, hundimiento, asiento, dGM.
Masas [EST] (orden de magnitud, sin fuente normativa): hongos +0,15 m x 4 de ducto 125 mm; tomas de aire E3 (conductos de Al 3 mm, 2 m c/u + rejilla 8 kg); llenado/venteo de combustible (2 x 6 kg [EST])."""
import os, sys, math, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import motor as MO
F = MO.CascoA3(); M = MO.Motor(F, F.Lw); L = []
def P(s=""): print(s); L.append(s)
rho_al = 2700.0
def conducto(A_m2, largo=2.0, esp=0.003, rejilla=8.0):    # conducto cuadrado de area A
    lado = math.sqrt(A_m2); return (4*lado*largo*esp*rho_al + rejilla)/1000.0
tubo125 = math.pi*0.125*0.003*rho_al*0.15*4/1000.0
items = [("R1 hongos +0,15 m x 4 (ducto 125 mm, e 3 mm)", tubo125, 12.4, 5.43),
         ("R2a tomas E3 segun A3 (2 x 0,10 m2): conductos 2 m + rejilla", 2*conducto(0.10), 7.5, 3.75),
         ("R2b tomas E3 si se dimensionan por calor (2 x 0,40 m2) [EST, 4x A3]", 2*conducto(0.40), 7.5, 3.75),
         ("R2c llenado/venteo combustible 2 x 6 kg", 0.012, 3.8, 2.93),
         ("R2d venteos TAD/TAN/TAG (3 tubos 40 mm, 4 m)", 3*math.pi*0.04*0.002*rho_al*4/1000.0, 11.8, 3.5)]
tot = sum(i[1] for i in items); P(f"Masas [EST]: " + "; ".join(f"{n.split(' ')[0]} {m*1000:.1f} kg" for n, m, x, z in items) + f"; total {tot*1000:.0f} kg (R2b en vez de R2a: {(tot-items[1][1]+items[2][1])*1000:.0f} kg)")
import csv
_rs = {r["id"]: r for r in csv.DictReader(open(os.path.join(H, "..", "c1_salida", "c1_condiciones_resumen.csv")))}
for cid, W, LCG, KG in [(k, float(_rs[k]["W"]), float(_rs[k]["LCG"]), float(_rs[k]["KG"])) for k in ("C1", "C5")]:
    e = M.equilibrio(W/1.025, LCG, 0.0, guess=(0.93, 0.0)); h = M.hidro(e["T"], e["th"])
    P(f"\n[{cid}] W {W} t, KG {KG}, LCG {LCG}; TPC {h['TPC']:.3f} t/cm, MTC {h['MTC']:.3f} t.m/cm, LCF {h['LCF']:.2f} m")
    for n, m, x, z in items + [("TOTAL con R2a", tot, 7.9, 3.7), ("TOTAL con R2b", tot-items[1][1]+items[2][1], 7.9, 3.7), ("(el margen de diseno de 2,862 t absorbe el total; sin cambio de Delta canonico)", 0.0, 0, 0)]:
        if m == 0: P(f"  {n}"); continue
        dKG = m*(z-KG)/W; dLCG = m*(x-LCG)/W; sink = m/h["TPC"]; dtrim = m*(x-h["LCF"])/h["MTC"]       # cm, + por proa si x > LCF
        P(f"  {n:70s} m {m*1000:6.1f} kg: dKG {dKG*1000:+6.2f} mm, dLCG {dLCG*1000:+6.2f} mm, T {sink:+5.2f} cm, asiento {-dtrim:+5.2f} cm (+ popa), dGM {-dKG*1000:+6.2f} mm")
open(os.path.join(H, "salida", "impacto_a3.txt"), "w", encoding="utf-8").write("\n".join(L))
