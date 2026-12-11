"""A7 C5-V00: items C5 (A7) y verificacion de masas/centros del neto canonico v2 (A4-241, A3-242).
Entrada (DATOS, no modulos): partidas con masa y centro de A3 (`agente3/salida_c5/c5_items_A3.csv`: 52 filas, ya con los ajustes de A4-241) y la base C4 de A7
(`agente7/c4/salida_r4/items_c4_a7.csv`: v14 + C4 v3.1 con margen reducido). Se suma con aritmetica propia.
Comprobaciones fisicas independientes de partidas grandes (tubo, agua, aceite, glicol, banco, escape).
Salida: salida/items_c5_a7.csv (18 condiciones; el margen absorbe el neto C5 -> W igual), salida/c5_00_pesos.txt, salida/c5_00.json.
Sin regresiones (R2 n/a). [EST] = +-30 %."""
import csv, os, json, math
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H, "..", ".."))
os.makedirs(os.path.join(H, "salida"), exist_ok=True)
BASE = os.path.join(H, "..", "c4", "salida_r4", "items_c4_a7.csv")
A3 = os.path.join(R, "agente3", "salida_c5", "c5_items_A3.csv")
L = []
def P(s=""): print(s); L.append(s)
rows = list(csv.DictReader(open(A3)))
it = [(r["partida"], float(r["masa_kg"]), float(r["x"]), float(r["y"]), float(r["z"])) for r in rows]
esc = [i for i in it if ("ESCAPE" in i[0] or "waterlift" in i[0].lower())]
sis = [i for i in it if i not in esc]
Msis = sum(i[1] for i in sis); Mesc = sum(i[1] for i in esc)
P("== A7 C5-V00: suma de partidas C5 (52 filas de A3, ajustes de A4-241 incluidos) ==")
P(f"  partidas {len(it)}  (sistemas {len(sis)} + escape y waterlift {len(esc)})")
P(f"  neto sin escape  = {Msis:+.2f} kg  (A4/A3 v3: +918,6 / +918,5 ; canonico +919)")
P(f"  neto con escape  = {Msis+Mesc:+.2f} kg  (canonico +1 285; A4 +1 284,6; A3 +1 284,5)")
pos = sum(i[1] for i in sis if i[1] > 0); neg = sum(i[1] for i in sis if i[1] < 0)
P(f"  bruto C5 = {pos:.1f} kg ; retiros = {neg:.1f} kg (C0 -462 ; C4-15 -110)  [A4 C5-50 v3: bruto sin escape ~1 490 kg]")
# ramas A4 (C5-15, 28, 34, 48): por palabras clave de partida
def rama(n):
    n0 = n.lower()
    if n.startswith("C0:") or n.startswith("C4-15"): return "retiros"
    if any(k in n0 for k in ("combustible", "prefiltro", "selectores", "cierre rapido", "transmisores de nivel", "purga de sedimentos", "elevadoras", "llenado", "tubo ø22", "flexibles aprobados", "bomba de trasiego 24 v + filtro", "soportes, abrazaderas, pasamamparos")): return "combustible"
    if any(k in n0 for k in ("mangueras di 102", "agua de mar en mangueras", "cajones", "valvulas de fondo", "coladores", "retencion de cierre positivo dn100", "intercambiadores", "derivaciones dn12", "glicol", "anodos", "aspiracion", "marco y refuerzo")): return "refrigeracion"
    if any(k in n0 for k in ("aceite", "lineas de trasiego", "bomba de trasiego 24 v reversible", "vaciado", "sensores de presion", "bandeja de goteo, soportes")): return "lubricacion"
    return "achique+incendio+otros"
ram = {}
for n, m, x, y, z in sis: ram[rama(n)] = ram.get(rama(n), 0) + m
for k, v in ram.items(): P(f"    rama {k:24s} {v:8.1f} kg")
P("  (el reparto por rama es mio por palabras clave: solo orientativo; el total es lo que se compara)")
# --- comprobaciones fisicas independientes
P("\n-- Comprobaciones fisicas independientes de partidas grandes --")
def tubo(D, e, rho=7900.0): return math.pi*e*(D-e)*1e-6*rho                 # kg/m, acero inox (D, e en mm)
P(f"  tubo inox 316L Ø22x2: {tubo(22,2):.3f} kg/m x 32 m = {tubo(22,2)*32:.1f} kg (A3 32,2) ; combustible dentro DI 18 x 32 m x 0,85 = {math.pi/4*0.018**2*32*850:.1f} kg (A3 6,9)")
P(f"  tubo inox Ø20x2 x 18 m = {tubo(20,2)*18:.1f} kg + aceite dentro (DI 16, 0,88) {math.pi/4*0.016**2*18*880:.1f} kg = {tubo(20,2)*18+math.pi/4*0.016**2*18*880:.1f} kg (A3 19,5)")
Aw = math.pi/4*0.102**2
P(f"  agua en mangueras DI 102: {Aw*1025:.2f} kg/m (A3 8,4) ; aspiracion 2 x 3 m llena + descarga 2 x 7,5 m al 70 % = {Aw*1025*(6 + 15*0.7):.1f} kg (A3 138,2)")
P(f"  glicol 2 x 60 L x 1,06 = {2*60*1.06:.1f} kg (A3 127,2) [volumen EST, ficha NV] ; aceite carter 2 x 58 L x 0,88 = {2*58*0.88:.1f} (A3 102,1) ; ZF 2 x 20 x 0,88 = {2*20*0.88:.1f} (A3 35,2)")
Ac = math.pi/4*0.066**2
P(f"  colector de incendio DN65 (DI 66) 21,6 m lleno: agua {Ac*1000*21.6:.1f} kg ; A3 130,2 total con canaleta 15 -> tubo+soportes {130.2-15-Ac*1000*21.6:.1f} kg = {(130.2-15-Ac*1000*21.6)/21.6:.2f} kg/m (Al Ø76,1x3,5: {math.pi*3.5*(76.1-3.5)*1e-6*2700:.2f} kg/m)")
P(f"  banco 2 x 12 V 150 Ah: 2 x 42 kg + 15 kg = 99 kg (A3) [42 kg/bateria: orden de magnitud AGM 150 Ah, ficha NV]")
# escape
P("\n-- Escape DN250 (A4-240, A3-243) --")
P(f"  suma de A4: 74 + 24 + 28 + 16 + 20 + 15 = {74+24+28+16+20+15} kg (A4 imprime '189'; A3-243 corrige a 177)  -> adoptado 200 [EST +-35 %]")
Ai = math.pi*1.5*(254-1.5)*1e-6*7900
P(f"  tubo inox 316L Ø254x1,5 = {Ai:.2f} kg/m ; manguera de escape humedo reforzada [EST 4-5,5 kg/m (A4)] ; ruta por linea x 7,2 -> 0,15 + subida 1,0 ~ 8,1 m: 2 lineas = {2*8.1*4.75:.0f} kg (manguera 4,75 kg/m) / {2*8.1*Ai:.0f} kg (inox 1,5 mm) (A3-243: ~146 solo tubo)")
P(f"  banda con agua retenida (~25-30 kg) y accesorios 103 kg: {2*8.1*4.75+103+27:.0f} (manguera) ... {2*8.1*Ai+103+27:.0f} kg (inox) ; adoptado 200 -> dentro de la banda +-35 % si es manguera; con inox el tubo solo es 1,7 x lo supuesto por A4 (74 kg)")
# --- items csv
base = list(csv.DictReader(open(BASE)))
conds = []
for r in base:
    if r["cond"] not in conds: conds.append(r["cond"])
Mn = (Msis + Mesc)/1000.0
out = []
for r in base:
    if r["item"] == "margen_15":
        r = dict(r); r["masa_t"] = f"{float(r['masa_t']) - Mn:.6f}"
    out.append(r)
for c in conds:
    for n, m, x, y, z in it:
        out.append(dict(cond=c, item="C5: " + n[:60], masa_t=f"{m/1000:.6f}", x=x, y=y, z=z, rho_iT_t_m=0.0))
with open(os.path.join(H, "salida", "items_c5_a7.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["cond", "item", "masa_t", "x", "y", "z", "rho_iT_t_m"]); w.writeheader(); w.writerows(out)
# --- efecto en C1 (primer orden) sobre la base C4 de A7
c1 = [r for r in base if r["cond"] == "C1"]
W = sum(float(r["masa_t"]) for r in c1); LCG = sum(float(r["masa_t"])*float(r["x"]) for r in c1)/W
KG = sum(float(r["masa_t"])*float(r["z"]) for r in c1)/W; TCG = sum(float(r["masa_t"])*float(r["y"]) for r in c1)/W
def efecto(lista):
    mt = sum(i[1] for i in lista)/1000
    mx = sum(i[1]/1000*i[2] for i in lista) - mt*8.78; mz = sum(i[1]/1000*i[4] for i in lista) - mt*1.75; my = sum(i[1]/1000*i[3] for i in lista)
    return mt, mx/W*100, mz/W*100, my/W*100
for nm, lst in (("sin escape", sis), ("con escape", sis+esc)):
    mt, dx, dz, dy = efecto(lst)
    P(f"\nC1 base C4 (A7): W {W:.4f} LCG {LCG:.4f} KG {KG:.4f} TCG {TCG:+.4f}  | C5 {nm}: neto {mt*1000:+.1f} kg ; (margen absorbe, centro x 8,78 z 1,75) dLCG {dx:+.2f} cm ; dKG {dz:+.2f} cm ; dTCG {dy:+.2f} cm")
mt, dx, dz, dy = efecto(sis+esc)
P(f"  A4 (C5-53, solo C5 con escape): dLCG -12,70 cm ; dKG -0,19 cm [A3-242] ; acumulado C4+C5 LCG 8,176 -> 8,099 (-7,7 cm), KG 1,768 -> 1,796 (+2,8 cm)")
Mt4 = 1.0422
P(f"  Acumulado C4 + C5 = {(Mt4+Mn)*1000:.0f} kg = {(Mt4+Mn)/3.7315*100:.1f} % del margen de 3,7315 t ; quedan {3.7315-Mt4-Mn:.3f} t = {(3.7315-Mt4-Mn)/24.877*100:.2f} % de la rosca sin margen 24,877 t (A4 v3: +2 327 kg, 62 %, 1,40 t, 5,6 %)")
Mnoe = Msis/1000
P(f"  sin escape: {(Mt4+Mnoe)*1000:.0f} kg = {(Mt4+Mnoe)/3.7315*100:.1f} % (v2: 1 839 kg)")
# banda +-30 %
P(f"  banda [EST +-30 %] del neto sin escape: {Msis*0.7:+.0f} ... {Msis*1.3:+.0f} kg (A4 +558...+1 036). OJO: la banda +-30 % se aplica al BRUTO C5 ({pos:.0f} kg -> +-{0.3*pos:.0f} kg): {Msis-0.3*pos:+.0f} ... {Msis+0.3*pos:+.0f} kg con los retiros (-{-neg:.0f}) fijos")
json.dump(dict(Msis=Msis, Mesc=Mesc, Mn=Mn, pos=pos, neg=neg), open(os.path.join(H, "salida", "c5_00.json"), "w"))
open(os.path.join(H, "salida", "c5_00_pesos.txt"), "w").write("\n".join(L))
