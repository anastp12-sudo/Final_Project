"""A4-181 (v14): Hs POST-AVERIA y palancas de diseno. HSC 2.6.12.1: flotacion final >= 50 % de Hs por debajo del borde inferior de toda abertura por la que pueda haber inundacion progresiva -> Hs_adm = 2 x margen minimo
(es una LIMITACION OPERATIVA del manual de la lancha averiada, no un requisito de diseno: el HSC no fija el Hs). F62 (carta H-5099, Ana; lectura visual, sin percentil/periodo [NV]): Hs habitual 1,0-1,5 m (Bahia Blanca 1,0-1,25;
Rio de la Plata exterior 1,0-1,5), orden de magnitud; la boya del INA (perfil_operacional): Hs 0,6-1,4 m en el 80 % del tiempo, > 3 m en < 1 %.
Criterio de decision (A4): el Hs post-averia declarado debe CUBRIR LA BANDA HABITUAL (>= 1,5 m, tope de la banda de F62) para poder volver a puerto en las condiciones corrientes; Hs mayor (2,0 m = rada 4-17 4.3.2) se evalua como palanca (cota de las aberturas que mandan).
Reproducir: cd calculos/agente4/c1_motor && python3 -I c1_hs_postaveria.py -> salida/hs_postaveria.txt, hs_postaveria.csv"""
import os, sys, io, csv, math, contextlib
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, ".."))
with contextlib.redirect_stdout(io.StringIO()):
    import c1_averia as AV
import motor as MO, c1_geom as G
OUT = os.path.join(H, "salida"); L = []
def P(s=""): print(s); L.append(s)
F = MO.CascoA3(n=401)
res = {r["id"]: r for r in csv.DictReader(open(AV.RES))}
AV.MPERS = AV.momentos_personas()
aber, _ = G.aberturas()
casos = [("C5", ("E4", "E5", "E6")), ("C1", ("E4", "E5", "E6")), ("C7", ("E4", "E5", "E6")), ("C5", ("E4", "E5")), ("C5", ("E3", "E4")), ("C1", ("E1", "E2")), ("C5", ("E1", "E2"))]
FILL = dict(C1=1.0, C5=0.10, C7=0.0)
P("HS POST-AVERIA v14 (2.6.12.1): margen = z_inf de la abertura - z de la flotacion final en (x, y de la abertura). Hs_adm = 2 x margen. Aberturas no estancas/intemperie (N, W, FALTA) y escotillas estancas (E, B) sin la salida de gases (cota provisoria de A3).")
rows = []
for cid, gr in casos:
    r = res[cid]; cond = dict(W=float(r["W"]), LCG=float(r["LCG"]), TCG=float(r["TCG"]), KG=float(r["KG"]), FS_tm=float(r["FS_tm"]), T=float(r["T"]), asiento_deg=float(r["asiento_deg"]))
    rr, cu, M = AV.evalua(cid, cond, gr, FILL[cid], F)
    T, th, peq = rr["T"], rr["th"], rr["phi_eq"]
    P(f"\n[{cid} + {'+'.join(gr)}] T {T:.3f} m, asiento {th:+.2f} gr, escora {peq:+.2f} gr: margen por abertura (todas, x0 y x1) [m] y Hs_adm = 2 x margen")
    lst = []
    for ab in aber:
        if ab["clase"] == "F" or ab["id"].startswith("E3_ESCAPE"): continue
        mg = min(ab["z"] - M.agua(T, th, peq, xx, ab["ymax"]) for xx in (ab["x0"], ab["x1"]))
        lst.append((mg, ab["id"], ab["clase"], ab["z"]))
    lst.sort()
    for mg, i, c, z in lst[:8]:
        P(f"   {i:22s} clase {c:5s} z_inf {z:6.3f} m  margen {mg:+.3f} m  Hs_adm {2*mg:.2f} m   -> subir {max(0, 0.5*1.5-mg)*1000:5.0f} mm para Hs 1,5 m ; {max(0, 0.5*2.0-mg)*1000:5.0f} mm para Hs 2,0 m")
        rows.append(dict(cond=cid, caso="+".join(gr), abertura=i, clase=c, z_inf=round(z, 3), margen_m=round(mg, 3), Hs_adm_m=round(2*mg, 2), subir_mm_Hs1_5=round(max(0, 0.75-mg)*1000), subir_mm_Hs2_0=round(max(0, 1.0-mg)*1000)))
c5 = [x for x in rows if x["cond"] == "C5" and x["caso"] == "E4+E5+E6"]
# Hs minimo con/sin la sensibilidad de la estimacion
hs_A = min(2*x["margen_m"] for x in c5 if x["clase"] in ("N", "W", "FALTA")); hs_B = min(2*x["margen_m"] for x in c5 if not x["abertura"].startswith("ESC_MOT"))
P(f"\nHs post-averia (peor caso C5 E4+E5+E6): A* (no estancas) {hs_A:.2f} m ; B (con escotillas) {hs_B:.2f} m. v13 (A4-113): 1,74 / 1,67 m; informe_C1 declaraba 1,4 m (conservador) / 1,7 m.")
P("DECISION (propuesta; A5/Ana): (a) DECLARAR en el manual Hs post-averia = 1,5 m (redondeo hacia abajo de B = %.2f m; cubre la banda habitual de F62 1,0-1,5 m y el 80 %% de la boya INA, 0,6-1,4 m); 1,4 m es innecesariamente bajo y 1,7 m excede B. " % hs_B)
P("   (b) Lectura honesta: 1,5 m COINCIDE con el tope de la banda habitual de F62 (1,0-1,5 m; sin percentil ni periodo [NV]): la lancha averiada puede volver a puerto en las olas corrientes, pero sin holgura estadistica; con Hs > 1,5 m (mar de la banda alta, talud 2,0-2,75 m) la limitacion post-averia se excede y se usa el criterio de marinero. El HSC no pide mas, y el Hs de proyecto (4 m, 4-17 4.3.2) es incompatible con el francobordo (A4-113: no cumple ni intacta).")
P("   (c) PALANCA (si Ana quiere Hs 2,0 m = rada 4-17 4.3.2): subir la cota inferior de las aberturas que mandan (tabla de arriba, columna 'subir mm'); la lista se agota cuando la flotacion final llega a la cubierta (E4+E5+E6 en C5: bordes). Es de A3 (brazola/escotilla), costo en peso ~ despreciable; NO se aplica sin pedido.")
open(os.path.join(OUT, "hs_postaveria.txt"), "w", encoding="utf-8").write("\n".join(L))
with open(os.path.join(OUT, "hs_postaveria.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
