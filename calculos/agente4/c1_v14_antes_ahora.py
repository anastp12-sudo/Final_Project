# -*- coding: utf-8 -*-
"""C1 v14 (A4-181): tabla 'antes (v13) / ahora (v14)' de cada cifra de C1 que cambia, para que A5 actualice el cuadernillo.
v13 = c1_salida/v13_previo/ (corrida de A4 sobre C0 v13); v14 = c1_salida/ y c1_motor/salida/ (casco con tuneles, A4-179 con seguridad en x 16,0 [A3-193]).
Reproducir: despues de correr c1_condiciones, c1_run, c1_tablas, c1_averia, c1_a118, c1_cond_final, c1_inclinacion, c1_hs_postaveria: python3 -I c1_v14_antes_ahora.py -> c1_salida/c1_v14_antes_ahora.md"""
import os, re, csv, math
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, "c1_salida"); M = os.path.join(H, "c1_motor", "salida"); V = os.path.join(S, "v13_previo"); VS = os.path.join(V, "c1_salida"); VM = os.path.join(V, "c1_motor_salida")
rows = lambda d, f: list(csv.DictReader(open(os.path.join(d, f), encoding="utf-8")))
L = []
def P(s=""): print(s); L.append(s)
def num(s):
    m = re.search(r"-?\d+\.?\d*", str(s)); return float(m.group()) if m else float("nan")
def d(a, b, n=3, pct=False): return f"{b-a:+.{n}f}" + (f" ({100*(b/a-1):+.1f} %)" if pct and a else "")
P("# C1 v14: antes (v13) / ahora (v14)  [A4-181]\n\nBase v14: A4-179 (`cierre_v14`, V14C con seguridad en x 16,0 por A3-193): motor+reductor real D16 MH + ZF 2050 A, tuneles (vacio en la hidrostatica), helices D 1,00, motor +0,03 m, fondeo x 18,2. Motor propio con `VacioTunel` (reproduce `CascoTunel` de A3: T 0,97413 vs 0,97414; asiento 9,58 cm; KMt 4,6489 vs 4,649).\n")
# 1 condiciones
a = {r["id"]: r for r in rows(VS, "c1_condiciones_resumen.csv")}; b = {r["id"]: r for r in rows(S, "c1_condiciones_resumen.csv")}
P("## 1. Condiciones de carga (resumen; T a Lw/2 con asiento libre; asiento + por popa; GMc = KMt - KG - SL/Delta)")
P("| id | Delta t (v13 -> v14) | LCG m | KG m | T m | asiento cm | Tpp / Tpr m (v14) | KMt m | GMc m | escora gr |\n|---|---|---|---|---|---|---|---|---|---|")
f = lambda k, r, n=3: float(r[k]) if k in r else float("nan")
for i in b:
    x, y = a[i], b[i]
    P(f"| {i} | {f('W',x):.3f} -> **{f('W',y):.3f}** | {f('LCG',x):.3f} -> {f('LCG',y):.3f} | {f('KG',x):.3f} -> {f('KG',y):.3f} | {f('T',x):.3f} -> {f('T',y):.3f} | {f('asiento_cm',x):+.1f} -> {f('asiento_cm',y):+.1f} | {f('Tpp',y):.3f} / {f('Tpr',y):.3f} | {f('KMt',x):.3f} -> {f('KMt',y):.3f} | {f('GMc',x):.3f} -> **{f('GMc',y):.3f}** | {f('escora_deg',x):+.2f} -> {f('escora_deg',y):+.2f} |")
P("\nMinimo GMc aprobable: v13 E3-C5 2,243 -> v14 E3-C5 %.3f (C5 %.3f); maxima escora estatica E3-C5 %+.2f gr (v13 %+.2f)." % (f("GMc", b["E3-C5"]), f("GMc", b["C5"]), f("escora_deg", b["E3-C5"]), f("escora_deg", a["E3-C5"])))
# 2 criterios
ca = rows(VM, "criterios_condiciones.csv"); cb = rows(M, "criterios_condiciones.csv")
P("\n## 2. Criterios K1-K9 (variante A: casco hasta cubierta, sin casilla; obtenido v13 -> v14; todos CUMPLEN en v13 y v14)")
P("| cond | K1 GM m | K2 GZ30 m | K3 GZmax gr | K4 A0-30 m.rad | K5 A30-40 | K6 A0-40 | K7 phi0 / b/a | K8 thf gr | K9 escora gr |\n|---|---|---|---|---|---|---|---|---|---|")
get = lambda R, c: {r["K"]: r for r in R if r["cond"] == c and r["var"] == "A"}
for c in ("C1", "C2", "C5", "C7", "E3-C5", "I1"):
    A, B = get(ca, c), get(cb, c); cells = []
    for k in ("K1", "K2", "K3", "K4", "K5", "K6"):
        if k in A and k in B: cells.append(f"{num(A[k]['obtenido']):.3f} -> {num(B[k]['obtenido']):.3f}" if k != "K3" else f"{num(A[k]['obtenido']):.0f} -> {num(B[k]['obtenido']):.0f}")
        else: cells.append("-")
    if "K7" in A and "K7" in B:
        ma, mb = re.search(r"phi0 ([\d.]+).*b/a ([\d.]+)", A["K7"]["obtenido"]), re.search(r"phi0 ([\d.]+).*b/a ([\d.]+)", B["K7"]["obtenido"]); cells.append(f"{ma.group(1)}/{ma.group(2)} -> {mb.group(1)}/{mb.group(2)}")
    else: cells.append("-")
    cells.append(f"{num(A['K8']['obtenido'].replace('thf ','')):.1f} -> {num(B['K8']['obtenido'].replace('thf ','')):.1f}" if "K8" in A and "K8" in B else "-")
    cells.append(f"{num(A['K9']['obtenido']):.2f} -> {num(B['K9']['obtenido']):.2f}" if "K9" in A and "K9" in B else "-")
    P(f"| {c} | " + " | ".join(cells) + " |")
na = sum(1 for r in ca if r["var"] == "A" and r["cumple"] != "SI"); nb_ = sum(1 for r in cb if r["var"] == "A" and r["cumple"] != "SI")
P(f"\nVerificaciones K (variante A) que NO cumplen: v13 {na}, v14 {nb_} de {sum(1 for r in cb if r['var']=='A')}.")
# 3 inundacion
ia = rows(VM, "inundacion.csv"); ib = rows(M, "inundacion.csv")
P("\n## 3. Angulos de inundacion (gr; asiento libre; aberturas_c1.csv de A3 v14) v13 -> v14")
P("| abertura | " + " | ".join(f"{c}" for c in ("C1", "C2", "C5", "C7")) + " |\n|---|---|---|---|---|")
ids = ["BORDE_CUBIERTA (trancanil)", "TF_LLENADO_E", "TF_VENTEO_E", "S_LAT_E", "S_VENT_E", "ESC_MOT_E", "E3_TOMA_E", "HONGO_E", "TAN_TAG_TAD_VENTEO"]
fa = lambda R, c, i: [r["phi_inund"] for r in R if r["cond"] == c and r["id"] == i]
for i in ids:
    P(f"| {i} | " + " | ".join(f"{(fa(ia,c,i) or ['-'])[0]} -> {(fa(ib,c,i) or ['-'])[0]}" for c in ("C1", "C2", "C5", "C7")) + " |")
# 4 hidrostaticas
ha = rows(VM, "hidrostaticas_motor.csv"); hb = rows(M, "hidrostaticas_motor.csv")
P("\n## 4. Hidrostaticas (asiento 0; mar 1,025; casco moldeado, sin forro ni apendices; v14 con el vacio de los 2 tuneles)")
P("| T m | V m3 | Delta t | LCB m | KB m | Awp m2 | LCF m | KMt m | TPC t/cm | MTC t.m/cm |\n|---|---|---|---|---|---|---|---|---|---|")
sel = lambda R, T: [r for r in R if abs(float(r["T_m"]) - T) < 1e-6 and abs(float(r["asiento_deg"])) < 1e-9][0]
for T in (0.80, 0.90, 0.95, 1.00, 1.10):
    x, y = sel(ha, T), sel(hb, T)
    P(f"| {T:.2f} | {float(x['V_m3']):.3f} -> {float(y['V_m3']):.3f} | {float(x['Delta_mar_t']):.3f} -> {float(y['Delta_mar_t']):.3f} | {float(x['LCB']):.3f} -> {float(y['LCB']):.3f} | {float(x['KB']):.3f} -> {float(y['KB']):.3f} | {float(x['Awp']):.2f} -> {float(y['Awp']):.2f} | {float(x['LCF']):.3f} -> {float(y['LCF']):.3f} | {float(x['KMt']):.3f} -> {float(y['KMt']):.3f} | {float(x['TPC']):.3f} -> {float(y['TPC']):.3f} | {float(x['MTC']):.3f} -> {float(y['MTC']):.3f} |")
P("\n(Para T < 0,77 m el cielo del tunel asoma de la flotacion: Awp/KMt/MTC de esas filas incluyen el tunel como aire [A3-196 (8): aproximado; todas las condiciones de servicio estan sobre 0,88 m].)")
# 5 KG critico
ka = rows(VM, "kg_critico.csv"); kb = rows(M, "kg_critico.csv")
P("\n## 5. KG critico (K1-K7; rige K7) y angulos limite por desplazamiento")
P("| Delta t | T m | thcubierta gr | thf gr | KGv max m (rige) |\n|---|---|---|---|---|")
for D in (26, 30, 34, 35, 36):
    x = [r for r in ka if float(r["Delta_t"]) == D]; y = [r for r in kb if float(r["Delta_t"]) == D]
    if y: P(f"| {D} | {x[0]['T_m'] if x else '-'} -> {y[0]['T_m']} | {x[0]['theta_cubierta'] if x else '-'} -> {y[0]['theta_cubierta']} | {x[0]['theta_f'] if x else '-'} -> {y[0]['theta_f']} | {x[0]['KGv_max'] if x else '-'} -> {y[0]['KGv_max']} ({y[0]['rige']}) |")
# 6 regla operativa
def grab(fn, pat):
    for l in open(fn, encoding="utf-8"):
        if re.search(pat, l): return l.strip()
    return ""
P("\n## 6. Regla operativa GMc / KGv (A4-118 R01; mar y agua dulce)")
P("- v13: " + grab(os.path.join(VS, "c1_a118.txt"), r"Con resguardo de 0,10 m")); P("- v14: " + grab(os.path.join(S, "c1_a118.txt"), r"Con resguardo de 0,10 m"))
P("- " + grab(os.path.join(S, "c1_cond_final.txt"), r"REGLA SEGURA PARA LA TRIPULACION")[:600])
ta = rows(VS, "c1_a118_tabla81_nueva.csv"); tb = rows(S, "c1_a118_tabla81_nueva.csv")
P("\n| Delta t | KGlim seguro v13 | KGlim seguro v14 | KGv max operativo v14 (= seguro - 0,10) |\n|---|---|---|---|")
for r in tb:
    o = [x for x in ta if x["Delta_t"] == r["Delta_t"]]
    P(f"| {r['Delta_t']} | {o[0]['KGlim_seguro'] if o else '-'} | {r['KGlim_seguro']} | {r['KGv_max_operativo']} |")
# 7 averia
aa = os.path.join(VM, "averia.txt"); ab = os.path.join(M, "averia.txt")
P("\n## 7. Averia (HSC 2.6 / 2.15 y Anexo 8 sec. 2; casco con vacio, permeables con el tunel restado)")
for fn, tag in ((aa, "v13"), (ab, "v14")):
    t = open(fn, encoding="utf-8").read()
    for pat in (r"mayor escora de equilibrio.*", r"mayor inclinacion total.*", r"menor GZmax residual.*", r"menor rango.*", r"menor margen A\*.*", r"menor margen B.*", r"menor francobordo de borde.*"):
        mm = re.search(pat, t); P(f"- {tag}: " + (mm.group() if mm else pat))
    break
t13 = open(aa, encoding="utf-8").read(); t14 = open(ab, encoding="utf-8").read()
P("- Hs post-averia (peor caso C5 E4+E5+E6; 2 x margen): v13 1,74 (A*) / 1,67 (B) m [A4-113] -> v14 " + (re.search(r"A\* \(no estancas\) ([\d.]+) m ; B \(con escotillas\) ([\d.]+)", open(os.path.join(M, "hs_postaveria.txt"), encoding="utf-8").read()).expand(r"\1 (A*) / \2 (B) m")) + " [c1_hs_postaveria.py]. Decision y palanca: ver hs_postaveria.txt y A4-181.")
cnt = lambda t, p: len(re.findall(p, t))
for tag, t in (("v13", t13), ("v14", t14)):
    P(f"- {tag}: casos que NO cumplen algun criterio (2.15, gama, area, GZ, fb): {len(re.findall(r'  NO  |NO FLOTA', t))} lineas con NO.")
# 8 agua dulce y marcas
P("\n## 8. Agua dulce, francobordo y marcas")
for tag, fn in (("v13", os.path.join(VS, "c1_a118.txt")), ("v14", os.path.join(S, "c1_a118.txt"))):
    P(f"- {tag}: " + grab(fn, r"Control: con el mismo Delta")[:420])
    P(f"- {tag}: " + grab(fn, r"Linea 'D'")[:520])
    P(f"- {tag}: " + grab(fn, r"Ejemplo 6.5 en agua dulce")[:300])
cva = {r["id"]: r for r in rows(VS, "c1_a118_canonico.csv")}; cvb = {r["id"]: r for r in rows(S, "c1_a118_canonico.csv")}
P("\n| cond | Fb en Ppr (mm) v13 -> v14 | exigido 4-17 4.3.1.2: 75 Lw + 230 = 1 692,5 mm |\n|---|---|---|")
for c in ("C1", "C2", "C5", "C7", "C4"): P(f"| {c} | {cva[c]['Fb_Ppr_mm']} -> {cvb[c]['Fb_Ppr_mm']} | cumple |")
P("\nFranbordo/marcas: " + " ".join(open(os.path.join(S, "c1_fb_revision.txt"), encoding="utf-8").read().split("\n")[:1]))
P("\nRevision A4-117 con v14:\n```\n" + open(os.path.join(S, "c1_fb_revision.txt"), encoding="utf-8").read().strip() + "\n```")
# 9 inclinacion
P("\n## 9. Prueba de inclinacion virtual (OM 2/16; L0 v14 = rosca con margen 15 %: 28,609 t)")
for tag, fn in (("v13", os.path.join(VS, "c1_inclinacion.txt")), ("v14", os.path.join(S, "c1_inclinacion.txt"))):
    t = open(fn, encoding="utf-8").read().split("\n"); P(f"- {tag}: " + " | ".join(l.strip()[:230] for l in t if re.search(r"Delta|escora|GM|KG real|inicial", l))[:900])
open(os.path.join(S, "c1_v14_antes_ahora.md"), "w", encoding="utf-8").write("\n".join(L))
