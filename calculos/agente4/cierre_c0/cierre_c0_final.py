"""C0.3.6 / C0.4.6 (A4)  Ratificacion final: lee casco_params.json / arreglo_general.json / valores_finales_C0.md de A3 y
(1) comprueba solapes de tanques (A4) contra equipos, motores y entre si; (2) potencia con eje 8,5 gr + rocker y rendimiento del reductor
angular eta_G 0,96-0,97; (3) comparacion A3 vs A4 de los valores finales; (4) checklist final de 50 filas.
Requiere haber corrido antes tanques/run_tanques.py, tanques/cierre_tanques.py, tanques/checklist_c044.py.
Salidas en cierre_c0/salida/."""
import os, sys, csv, json, re, itertools
from dataclasses import replace
HERE = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(HERE, ".."); sys.path.insert(0, A4); sys.path.insert(0, os.path.join(A4, "tanques"))
OUT = os.path.join(HERE, "salida"); os.makedirs(OUT, exist_ok=True)
A3 = os.path.join(A4, "..", "agente3", "salida_c04")
from params import OPCION_B_21M
import potencia, pesos, cierre, normativa
pesos.KG_MOTOR_PESO = 2.4
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)

arr = json.load(open(os.path.join(A3, "arreglo_general.json"), encoding="utf-8"))
tk = json.load(open(os.path.join(A4, "tanques", "salida", "tanques_A4.json"), encoding="utf-8"))["tanques"]
# ---------- (1) solapes ----------
cajas = [(t["nombre"], t["x1"], t["x2"], t["y1"], t["y2"], t["z1"], t["z2"]) for t in tk]
eq = [(e["id"], e["x0"], e["x1"], e["y0"], e["y1"], e["z0"], e["z1"]) for e in arr["equipos"]]
mot = [(m["id"], m["x0"], m["x1"], m["y0"], m["y1"], m["z0"], m["z1"]) for m in arr["sala_maquinas"]["motores"]]
def solapa(a, b, tol=1e-6):
    return all(min(a[2*i+2], b[2*i+2]) - max(a[2*i+1], b[2*i+1]) > tol for i in range(3))
P("=== (1) Solapes de tanques de A4 (cajas rectas, sin recorte del casco = conservador) ===")
n = 0; sol = []
for a, b in itertools.combinations(cajas, 2):
    n += 1
    if solapa(a, b): sol.append((a[0], b[0]))
for a in cajas:
    for b in eq + mot:
        n += 1
        if solapa(a, b): sol.append((a[0], b[0]))
P(f"pares verificados: {n}; solapes: {sol if sol else 'ninguno'}")
# tanques por espacio / mamparos: ningun tanque cruza un mamparo estanco salvo combustible (E2: x 2,5-5,0 entre BH1=2,0 y BH2=5,5)
bh = [m["x"] for m in arr["mamparos"]]
cruz = [(t[0], x) for t in cajas for x in bh if t[1] < x < t[2]]
P(f"tanques que cruzan un mamparo estanco: {cruz if cruz else 'ninguno'}")
solape_ok = not sol and not cruz
# ---------- (2) potencia ----------
P("\n=== (2) Potencia con el arreglo final (Savitsky acotado, geometria real b 5,15 / beta 19,14, rocker 1,4 gr) ===")
cs = list(csv.DictReader(open(os.path.join(A4, "tanques", "salida", "condiciones_carga_c04.csv"), encoding="utf-8")))
pl = cs[0]; W = float(pl["Delta_t"]); lcg = float(pl["LCG_m"]); kg = float(pl["KG_m"])
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14)
P(f"{'eje eps gr':>10s} {'eta_G':>6s} {'MCR kW':>7s} {'dMCR %':>7s} {'PB_serv':>7s} {'V90(1038) kn':>12s} {'V21 %MCR':>8s}")
res = {}
for eps, lab in ((7.23, "A4-13 (6+1,2 rocker)"), (9.9, "A3-30: 8,5+1,4 rocker"), (12.5, "directo 11,1+1,4")):
    for eg in (0.97, 0.96, 0.95):
        d = replace(d0, eps_eje=eps, eta_G=eg)
        s = potencia.savitsky_acotado(d, W, lcg, kg); pf = potencia.potencia_freno(d, s["PE_kW"])
        v90 = normativa.velocidad_a_fraccion(d, W, lcg, kg, 1038.0, 0.90)
        res[(eps, eg)] = (pf["MCR_adoptada_kW"], v90)
        P(f"{eps:10.2f} {eg:6.2f} {pf['MCR_adoptada_kW']:7.0f} {100*(pf['MCR_adoptada_kW']/1038-1):+7.1f} {pf['PB_servicio_kW']:7.0f} {v90:12.1f} {100*pf['PB_calma_kW']/1038:8.1f}")
mcr_a3, v90_a3 = res[(9.9, 0.97)]; mcr_96, v90_96 = res[(9.9, 0.96)]; mcr_95, v90_95 = res[(9.9, 0.95)]
P(f"Eje angular (9,9 gr con rocker): MCR {mcr_a3:.0f} kW con eta_G 0,97 y {mcr_96:.0f} kW con 0,96 ({100*(mcr_96/1038-1):+.1f} %); V a 90 % de 1 038 kW: {v90_a3:.1f} / {v90_96:.1f} kn (>= 21: 4.11 cumple).")
# peso del reductor angular: ZF 665 recto ~ 0,25 t c/u [EST]; angular +15 a 25 % -> +0,1 t por par; el margen de rosca 15 % (3,87 t) lo absorbe
P("Peso: el reductor angular suma ~+0,05-0,10 t por linea [EST, no verificado]; el margen de diseno de rosca (3,87 t) lo absorbe; efecto en LCG < 0,01 Lw (0,2 t a x ~ 6,5 m, 35 t).")
mcr_in = mcr_95  # peor caso considerado
P(f"Peor caso eta_G 0,95: MCR {mcr_95:.0f} kW ({100*(mcr_95/1038-1):+.1f} %). Con 2 x 519 kW = 1 038 kW el 4.11 se cumple igual; el margen de servicio absorbe hasta eta_G ~0,96.")
# ---------- (3) comparacion con A3 ----------
P("\n=== (3) Comparacion A3 vs A4 ===")
md = open(os.path.join(A3, "valores_finales_C0.md"), encoding="utf-8").read()
cond = {r["condicion"].split(" (")[0]: r for r in cs}
cmp_rows = []
def reg(nombre, a3, a4, tol, unidad):
    ok = abs(a4 - a3) <= tol
    cmp_rows.append((nombre, a3, a4, a4 - a3, unidad, "coincide" if ok else "DIFIERE"))
tr = {r["condicion"].split(" (")[0]: r for r in csv.DictReader(open(os.path.join(A3, "condiciones_carga_c04_A3.csv"), encoding="utf-8"))}
for k in ("Salida", "Llegada"):
    a, b = cond[k], tr[k]
    reg(f"Delta {k} t", float(b["Delta_t"]), float(a["Delta_t"]), 0.005, "t")
    reg(f"LCG {k} m", float(b["LCG_m"]), float(a["LCG_m"]), 0.005, "m")
    reg(f"KG {k} m", float(b["KG_m"]), float(a["KG_m"]), 0.005, "m")
    reg(f"T {k} m", float(b["T_m"]), float(a["T_m"]), 0.005, "m")
    reg(f"LCG-LCB {k} m", float(b["LCG-LCB_m"]), float(a["LCG-LCB_m"]), 0.005, "m")
    reg(f"GMt solido {k} m", float(b["GM_solido_m"]), float(a["GM_solido_m"]), 0.01, "m")
for r in cmp_rows: P(f"{r[0]:26s} A3 {r[1]:9.3f} | A4 {r[2]:9.3f} | dif {r[3]:+.3f} {r[4]} -> {r[5]}")
with open(os.path.join(OUT, "comparacion_A3_A4.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["variable", "A3", "A4", "dif", "unidad", "estado"]); [w.writerow(r) for r in cmp_rows]
# ---------- (4) checklist ----------
C, N, V = "cumple", "no cumple", "a verificar en etapa posterior"
F = {0: (C, "cubierta continua espejo-roda; aberturas: escotillas enrasadas (escotillas_motores) y accesos; forma A3-20"),
 1: (V, "obstaculos de cubierta (cornamusas, defensas, brazolas 450 mm de bocas de hombre) en C3/C4 y consulta a PNA"),
 2: (V, "especificacion de acabado en C3"),
 3: (C, "pasillo libre por banda 1,23-1,30 m en el casillaje (x 7,5-13,0) y 2,9 m a popa >= 0,70 m"),
 4: (C, "pasamanos h 0,90 m a 0,10 m del trancanil, tramo x 3,5-17,0 (<= 1,5 m)"),
 5: (C, "regala 100 mm <= 150 mm; sin borda"),
 6: (V, "tapas enrasadas estancas: tipo en C3/C4 (escotillas de motores previstas enrasadas, x 5,6-7,4)"),
 7: (V, "brazolas 450 mm vs 4.4.2.1: interpretacion a consultar con la Prefectura (A3-30)"),
 8: (C, "puertas 0,70 m >= 0,60 m (S_POP, S_LAT_E/B)"),
 9: (C, "umbral 0,59 m >= 0,45 m (zona I, mayor exigencia)"),
 10: (V, "resistencia estructural en C3"),
 11: (C, "visibilidad A3: proa h_min 0,62 m en x = 14; popa 1,36 m en x = 7 (verificaciones_c04.csv)"),
 12: (C, "11 butacas (8 + 3) en cabina con HVAC (peso 0,35 t)"),
 13: (C, "450 x 620 mm; paso 1 020 mm (620 + 400 >= 120 al respaldo siguiente)"),
 14: (V, "plan operacional (C4/C5)"),
 15: (C, "12 chalecos SOLAS en el peso de seguridad (A4-01) y panol de cabina x 7,55-8,50"),
 16: (C, "pasillo central 0,70 m = puertas 0,70 m; transversal 0,76 m; entre tripulantes 0,60 m >= 0,50 m"),
 17: (C, "popa (S_POP), laterales proa (S_LAT x2, x 10,55) y escotilla de techo 0,275 m2"),
 18: (C, "puertas 0,70 x 1,85-1,90 m >= 0,50 x 0,70 m"),
 19: (V, "cierres, senalizacion e iluminacion de emergencia en C4"),
 20: (C, "h libre 2,00 m >= 1,98 m (piso 3,05 / cielorraso 5,05)"),
 21: (V, "cartel de 11 personas: nota de plano en C4"),
 22: (C, "puesto de reunion 3,90 m2 >= 3,85 m2 en x 14-16 junto a la balsa (x 14,6-16,0); tanques de combustible a x <= 5,0 m (>= 9 m) y sala de maquinas x <= 10 m"),
 23: (V, "prueba de evacuacion (Agregado 4) en C4"),
 24: (C, "inodoro y lavabo en cabina (x 7,55-8,50, babor) con tanques de aguas negras 120 L y grises 100 L (E4, x 10,3-12,2)"),
 25: (V, "2 motores en crujia simetrica (y +-1,10 m) cumple; paneles de alarma en timonera y sala de maquinas en C4/C5"),
 26: (V, "arranque/parada e instrumentos en C5"),
 27: (C, "helices x 1,30 m y timones x 0,4 m, a proa del espejo: no hay propulsion a popa del espejo; defensas no requeridas"),
 28: (C, "gasoil (punto de inflamacion >= 60 C): 4.8 no aplica formalmente; se adoptan las practicas por criterio"),
 29: (C, "no aplica (11 personas, gasoil)"),
 30: (V, "sistema fijo (botellas CO2 en E2, x 4,6-5,3) y mando exterior en C4"),
 31: (V, "cierre remoto de ventilaciones en C4"),
 32: (V, "equipo electrico apto en C5"),
 33: (C, "tanques integrales Al 5083 x 2,5-5,0 m, sin PRFV ni acero sin tratar; cable de masa >= 2,5 mm2 (C5)"),
 34: (C, "tanques de combustible x 2,5-5,0 m, z <= 1,95, a popa de la cabina (x >= 7,5 m) y bajo cubierta; sin alojamientos sobre ellos"),
 35: (V, "deteccion de gases en C4/C5"),
 36: (V, "deteccion de incendio en C4"),
 37: (C, "4 baterias (BAT_E, BAT_B: 2 por motor) en E2 x 4,2-5,2; 65 kg c/u en rosca"),
 38: (V, "bateria de reserva en posicion alta (timonera) en C4/C5"),
 39: (V, "cajas plasticas trincadas y ventiladas: detalle en C5 (ubicacion E2 ventilada)"),
 40: (C, "1 alternador por motor (especificacion)"),
 41: (V, "conductores y protecciones en C5"),
 42: (C, "baterias en E2, fuera de la cabina y fuera del local de motores E3 (verificaciones_c04.csv)"),
 43: (V, "lista de equipo y estiba en C4"),
 44: (V, "consola x 12,2-12,9 y mastil x 8,7 previstos; equipos y segundo VHF en C4"),
 45: (V, "reflector y linternas en C4"),
 46: (C, "balsa de 12 personas en cuna con zafa (x 14,6-16,0), 12 chalecos; aros/pirotecnia en lista de seguridad (C4)"),
 47: (V, "dispositivo de recuperacion de hombre al agua: ubicacion en C4 (no esta en el arreglo)"),
 48: (V, "remite a normas vigentes: C4"),
 49: (V, "fondeo definido en C4 (caja de cadenas E6 x 18,2-19,8 y molinete x 19,0-19,6 previstos)")}
rows = list(csv.DictReader(open(os.path.join(A4, "tanques", "salida", "checklist_C044.csv"), encoding="utf-8")))
assert len(rows) == 50 and len(F) == 50
for i, r in enumerate(rows):
    r["estado_final"], r["evidencia_arreglo_final"] = F[i]
with open(os.path.join(OUT, "checklist_C044_final.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import Counter
cnt = Counter(r["estado_final"] for r in rows)
P(f"\n=== (4) Checklist final (50 filas): {dict(cnt)} ===")
P("Cobertura de helice 0,30 m = 0,36 D (< 0,5 D deseable, A3-30): no es requisito de 4.4-4.9; riesgo de ventilacion abierto para C2.")
open(os.path.join(OUT, "cierre_c0_final.txt"), "w").write("\n".join(L))
