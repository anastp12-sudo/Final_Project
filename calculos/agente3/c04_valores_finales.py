"""A3-109 (v12, FINAL C0): alineado con el cierre v12 de A4 (A4-76/77: Delta 34,673 t, LCG 8,257, KG 1,860, T 0,973, GMt 2,80; calculos/agente4/cierre_v12/salida/cierre_v12.txt; v11 superada). Antes A3-100 (v11): alineado con el cierre v11 de A4 (A4-72: casco 12,5 t, 2 x 551 kW, Delta 34,58 t; calculos/agente4/cierre_v11/salida/cierre_v11.txt; v10 y anteriores superadas). Antes A3-88 (v10): alineado con el cierre v10 de A4 (FINAL C0: casco 12,5 t, 2 x 551 kW, modo SUMA, con vidrio 12+12; calculos/agente4/cierre_v10/salida/cierre_v10.txt, parseado; UNICA tabla vigente; v1-v9 superadas). Antes A3-83 (v9).
C0.4.6 punto 5: genera salida_c04/valores_finales_C0.md (tabla unica 'Caracteristicas principales finales C0') leyendo los resultados vigentes.
Requiere haber corrido: c03_ajuste.py, c03_genera.py, c04_arreglo.py, c04_cierre_trim.py, c04_autonomia.py.  Reproducir: python3 c04_valores_finales.py"""
import os, sys, json, csv, math, re
from dataclasses import replace
HERE = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(HERE, "..", "agente4")
sys.path.insert(0, HERE); sys.path.insert(0, A4)
import casco as C
from params import OPCION_B_21M
import potencia
OUT = os.path.join(HERE, "salida_c04")
c = C.Casco(); p = c.p; Lw = p.Lw; g = 9.80665; kn = 0.514444
h = c.hidrostaticas(p.T, 1.025); hd_ = c.hidrostaticas(p.T, 1.000)
J = json.load(open(os.path.join(OUT, "arreglo_general.json"), encoding="utf-8"))
R = {r["nombre"].split(" (")[0]: r for r in json.load(open(os.path.join(OUT, "cierre_trim_c04.json")))}
TK = {r["tanque"]: r for r in csv.DictReader(open(os.path.join(OUT, "tanques_c04_A3.csv")))}
AU = {float(r["V"]): r for r in csv.DictReader(open(os.path.join(OUT, "autonomia_c04.csv")))}
cp = J["centros_propuestos_t"]
rosca_keys = ['casco', 'superestructura', 'maquinaria_motores_y_reductores', 'maquinaria_lineas_helices_timones', 'sistemas_electricos', 'sistemas_tuberias_y_fluidos', 'sistemas_gobierno_y_contra_incendio', 'sistemas_ventilacion_HVAC', 'habilitacion_butacas_y_acomodacion', 'equipo_navegacion_comunicaciones', 'equipo_cubierta_fondeo_defensas', 'margen_de_diseno', 'alojamiento_cocina_toilette']
Wr = sum(cp[k]["peso_t"] for k in rosca_keys); xr = sum(cp[k]["peso_t"] * cp[k]["x"] for k in rosca_keys) / Wr; zr = sum(cp[k]["peso_t"] * cp[k]["z"] for k in rosca_keys) / Wr
V7T = open(os.path.join(A4, "cierre_v12", "salida", "cierre_v12.txt"), encoding="utf-8").read()
SUMA = V7T.split("[5] Condiciones de carga v12")[1].split("[6]")[0]       # A3-88: cierre v10 de A4 (casco 12,5 t, 2 x 551 kW); superadas v1-v9
def _v7(nombre):
    l = [x for x in SUMA.splitlines() if x.startswith(nombre)][0]; n = lambda pat: float(re.search(pat, l).group(1))
    return dict(W=n(r"Delta ([\d.]+) t"), ros=n(r"rosca ([\d.]+)"), LCG=n(r"LCG ([\d.]+) m"), KG=n(r"KG ([\d.]+)"), T=n(r"T ([\d.]+) m"), trim_cm=n(r"asiento ([+-][\d.]+) cm"),
                Tpp=n(r"Tpp ([\d.]+)"), Tpr=n(r"Tpr ([\d.]+)"), dif=n(r"LCG-LCB ([+-][\d.]+) m"), GM=n(r"GMt [\d.]+ / c/asiento ([\d.]+)"), GMc=n(r"GMt [\d.]+ / c/asiento ([\d.]+)"), GM0=n(r"GMt ([\d.]+) / c/asiento"))
S_, PL, LL = _v7("Salida"), _v7("Plena carga"), _v7("Llegada (10 %)")
for _d in (S_, PL, LL): _d["trim_cm"] = -_d["trim_cm"]      # A4 v10: + popa; las filas siguientes usan + proa
Wr = PL["ros"]; xr = zr = float("nan")
CONS = re.search(r"diseno ([\d.]+) L/MN = (\d+) L/h", V7T)
AUT = re.search(r"(\d+) L; tanque 4 315 L -> reserva real ([\d.]+) %; autonomia (\d+) MN \((\d+) con reserva 20 %\)", V7T)
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=9.9)
sv = potencia.savitsky_acotado(d0, PL["W"], PL["LCG"], PL["KG"]); pf = potencia.potencia_freno(d0, sv["PE_kW"])
V = 21 * kn; vol = h["V"]
eje = J["sala_maquinas"]["eje"]; cab = J["cabina"]
fuel_geom = sum(float(TK[k]["V_geom_L"]) for k in ("COMB_ES", "COMB_BR")); fuel_neto = sum(float(TK[k]["V_neto98_L"]) for k in ("COMB_ES", "COMB_BR")); fuel_util = sum(float(TK[k]["V_util_L"]) for k in ("COMB_ES", "COMB_BR"))
A21, A155 = AU[21.0], AU[15.5]
f = lambda x, n=2: f"{float(x) + (1e-9 if float(x) >= 0 else -1e-9):.{n}f}".replace(".", ",")      # A3-100: redondeo half-up (2,655 -> 2,66 como A4)
rows = []
def sec(t): rows.append((f"**{t}**", "", "", ""))
def row(a, b, c_="", d=""): rows.append((a, b, c_, d))
sec("1. Dimensiones principales (casco.py, `casco_params.json`; Opción B)")
row("Eslora total LOA", f"{f(p.LOA)} m", "de x = −0,11 a x = 20,89 m", "A3-11/A3-16")
row("Eslora en flotación Lw = Lpp", f"{f(Lw)} m", "Ppp = espejo en flotación (x = 0); Ppr = roda en flotación (x = 19,50 m)", "A3-16")
row("Eslora de reglas", "19,58 m", "0,96 × L85 (flotación al 85 % D)", "A3-16")
row("Manga de trazado B / BOA con cintón", f"{f(6.0)} m / {f(6.55)} m", "cintón 0,275 m por banda", "A3-11")
row("Manga de pantoque máx. b / manga en flotación bwl", f"{f(2*p.hc_max)} m / {f(h['bwl'],3)} m", "b medio de pantoque 0–0,6 Lw: 5,15 m (Savitsky)", "A3-19, A4-13")
row("Puntal D (cubierta en x = 9,75 m)", f"{f(p.D)} m", "cubierta 2,55 m en el espejo; 3,05 m en Ppr; sin borda (regala 100 mm)", "A3-17")
row("Calado de casco T (flotación de diseño, mar 1,025)", f"{f(p.T)} m (referencia hidrostática) / {f(PL['T'],3)} m (T en Lw/2, plena carga v12)", f"T de diseño = calado en Lw/2 con asiento (A4-33); Tpp/Tpr plena carga {f(PL['Tpp'],3)} / {f(PL['Tpr'],3)} m; agua dulce 1,000: T = 0,991 m", "A3-19, A4-33")
row("Calado navegacional (flotación local en la hélice − punta inferior)", "1,316 m (plena carga trimada; estático 0,98 m: " + f(eje['T_total_resultante']) + " m)", "hélice Ø 0,90 m, 5 palas, ≈ 850 rpm, huelgo punta–casco 3D 0,18 m = 0,20 D (Gerr F19); hub z 0,152 m (A3-59/A4-42, antes 0,215 m con 0,123 m = 0,137 D); < 1,4 m del BWB", "A3-48, A4-32/33")
row("Francobordo en Ppr (media carga)", "2 095 mm", "requerido 75·Lw + 230 = 1 692 mm", "A3-20")
row("Deadrise β", "16° espejo / 19,1° en el CG / 20° media nave / 43° Ppr", "pantoques duros, quilla elevada (rocker) 0,34 m en el espejo", "A3-17, A3-30")
sec("2. Desplazamiento y coeficientes (T = 0,98 m, agua de mar 1,025, asiento 0, sin apéndices)")
row("Desplazamiento Δ (plena carga / salida / llegada 10 %)", f"{f(PL['W'],2)} / {f(S_['W'],2)} / {f(LL['W'],2)} t", f"cierre v12 de A4 (modo SUMA, casco 12,5 t, con vidrio 12+12); ∇ de casco = {f(vol,2)} m³ a T 0,98 m ⇒ {f(h['Delta'],2)} t sin asiento", "A4-27/28/36/59/76 (v12)")
row("Peso en rosca / margen de diseño", f"{f(Wr,2)} t / {f(Wr-Wr/1.15,2)} t (15 %)", "rosca sin margen 24,95 t (casco Al 12,5 t, banda 10,9–14,3 t [EST]; v9: 14,33 t) que incluye habilitación nueva y A3-41 0,881 t (14 ítems), electricidad 0,100 t y parabrisas 12+12 0,30 t, sumados ANTES del margen (modo SUMA, A4-59/69) más 15 ajustes de circulación v11 (+0,077 t, A3-98; con margen +0,089 t, A4-72) y cocina/toilette/cuchetas bajo cubierta (A3-104/108: +0,078 t sin margen, +0,090 t con margen 15 %, A4-76); aluminio naval", "A4-07, A4-76 (v12)")
row("Porte bruto (salida / plena carga)", f"{f(S_['W']-Wr,2)} t / {f(PL['W']-Wr,2)} t", "11 personas + equipaje, víveres, 100 % consumibles (combustible 98 % de los tanques)", "A4-14, A4-36")
row("Coeficientes CB / CP / CM / CWP", f"{f(h['CB'],3)} / {f(h['CP'],3)} / {f(h['CM'],3)} / {f(h['CWP'],3)}", "sobre Lw y bwl", "A3-30 (recalculado)")
row("Superficie mojada estática / Am / Awp", f"{f(h['S'],1)} m² / {f(h['Am'],2)} m² / {f(h['Awp'],1)} m²", "sin espejo", "A3-30")
row("Relaciones", f"Lw/∇^(1/3) = {f(Lw/vol**(1/3),2)}; Lw/bwl = {f(Lw/h['bwl'],2)}; Lw/b = {f(Lw/5.45,2)}; v/√Lw = {f(21/math.sqrt(Lw),2)} (kn, m)", "4.3.1.1: > 4,2; 3 < Lw/b < 5; 4.3.3.1: > 4", "A3-20")
row("Régimen a 21 kn", f"Fn = {f(V/math.sqrt(g*Lw),2)}; Fn∇ = {f(V/math.sqrt(g*vol**(1/3)),2)}; Cv = {f(sv['Cv'],2)}", "semiplaneo/planeo", "A4-13")
sec("3. Hidrostáticas y estabilidad inicial (T = 0,98 m)")
row("LCB / LCF", f"{f(h['LCB'],3)} m ({f(h['LCB_Lw'],3)} Lw) / {f(h['LCF'],3)} m ({f(h['LCF']/Lw,3)} Lw)", "desde el espejo; LCB ajustado de 0,415 a 0,430 Lw para cerrar el trimado", "A3-30")
row("KB / BMt / KMt", f"{f(h['KB'],3)} m / {f(h['BMt'],3)} m / {f(h['KMt'],3)} m", "", "A3-30")
row("KG (plena carga / salida / llegada)", f"{f(PL['KG'],3)} / {f(S_['KG'],3)} / {f(LL['KG'],3)} m", "KG/D = 0,76", "A4-76/77 (v12)")
row("GMt sólido sin / con asiento (plena carga · salida · llegada)", f"{f(PL['GM0'])} / {f(PL['GM'])} · {f(S_['GM0'])} / {f(S_['GM'])} · {f(LL['GM0'])} / {f(LL['GM'])} m", f"con superficie libre ≈ igual (llegada {f(LL['GMc'])} m); alto: rolido rápido; C1 lo evalúa", "A4-76/77 (v12)")
row("TPC / MTC", f"{f(h['TPC'],3)} t/cm / {f(h['MTC'],3)} t·m/cm", "", "A3-30")
sec("4. Centro de gravedad, trimado (módulo de tanques de A4 + arreglo de A3)")
row("LCG plena carga / salida / llegada", f"{f(PL['LCG'],3)} / {f(S_['LCG'],3)} / {f(LL['LCG'],3)} m", "= " + " / ".join(f(x['LCG']/Lw,4) for x in (PL, S_, LL)) + " Lw", "A4-76/77 (v12)")
row("LCG − LCB (plena carga / salida)", f"{f(PL['dif'],2)} m = {f(100*PL['dif']/Lw,2)} % Lw / {f(S_['dif'],2)} m = {f(100*S_['dif']/Lw,2)} % Lw", f"asiento {f(abs(PL['trim_cm']),1)} / {f(abs(S_['trim_cm']),1)} cm por popa; T proa/popa (salida) {f(S_['Tpr'],3)} / {f(S_['Tpp'],3)} m", "A4-76/77 (v12)")
row("LCG − LCB (llegada, 10 % consumibles)", f"{f(LL['dif'],2)} m = {f(100*LL['dif']/Lw,2)} % Lw", f"asiento {f(LL['trim_cm'],1)} cm por proa; T {f(LL['T'],3)} m", "A4-76/77 (v12)")
sec("5. Resistencia, propulsión y combustible (Savitsky acotado, ηo 0,58, margen de servicio 15 %)")
row("Potencia efectiva PE a 21 kn / R total", f"{f(sv['PE_kW'],0)} kW / {f(sv['R_tot_kN'],1)} kN", f"R/Δ = {f(sv['R_over_W'],3)}; trimado dinámico τ = {f(sv['tau'],2)}°; Lk/Lw = {f(sv['Lk_Lw'],2)} (acotado)", "A4-13, recalc. A3-30")
row("Rendimiento propulsivo ηD / ηS·ηG", "0,58 / 0,98·0,97", "ηo 0,58 (objetivo de hélice 0,62 en C2)", "A4-07")
row("Potencia al freno P_B (calma) / con margen de servicio", f"{f(pf['PB_calma_kW'],0)} kW / {f(pf['PB_servicio_kW'],0)} kW", "", "A4-07")
row("MCR instalada", "2 × 551 kW = 1 102 kW [rating NV: confirmar con fabricante]", "MCR requerida v12 (casco 12,5 t) con ηo 0,58: 1 018 kW (instalada +8,2 %); ηo 0,55: 1 073 kW; ηo 0,65: 908 kW; banda de casco 962–1 082 kW; casco 12,5 t + rosca +10 %: 1 104 kW (−0,2 %). No cubre 14,3 t + ηo 0,55 (1 142 kW) ni 14,33 t + rosca +10 % (1 180 kW): C2 decide con el diagrama de la hélice", "A4-69, A4-77 (v12)")
row("Motores / reductores", "2 × clase Scania DI13 / Volvo D16MH (551 kW [rating NV]) + reductor angular (down-angle) clase ZF 665 [familia no verificada]", f"motores y= ±1,10 m (se mantienen: A3-48); ejes a {f(eje['inclinacion_deg'],1)}° (directo: 11,1°; A3-59: motores 0,5 m a proa; A3-88: caja motor-reductor subida 0,08 m (base z 0,70; huelgo con el forro 0,13 m en el carter y 0,14 m en la esquina |y| 1,65) y descenso 0,38 m [EST/NV: confirmar con ZF; con 0,30 m: ε 8,7°, ψ +0,5°, −0,2 % ηo]); ángulo eje–flujo ≈ 13,8° (A4-30; elev. + trimado dinámico 4,1° + divergencia en planta 7,1°); hélices 5 palas Ø 0,90 m, ≈ 850 rpm (A4-30)", "A4-10, A3-48")
row("Velocidad de servicio / al 90 % MCR (4.11)", "21 kn / 24,3 kn calma, 22,2 kn con +15 % de mar (ηo 0,58)", "≥ 14 kn mínimo del Agregado 2; ηo 0,55: 23,5 / 21,4 kn; ηo 0,62: 25,4 / 23,2 kn (4.11 ✓ aun con el peor ηo)", "A4-76/77 (v12)")
row("Consumo de diseño a 21 kn", f"{CONS.group(1).replace('.', ',')} L/MN ({CONS.group(2)} L/h)", "P_B,serv 916 kW (83 % de 1 102 kW) × sfoc 0,215 kg/kWh / 0,85; consumo esperado 8,56 L/MN (180 L/h)", "A4-35/76 (v12)")
row("Combustible: tanques (geométrico / neto 98 % / útil)", f"{f(fuel_geom,0)} L / {f(fuel_neto,0)} L / {f(fuel_util,0)} L", "2 tanques integrales Al 5083 simétricos, x 2,5–5,15 m (v12, sin cambio de tanque; A3-77/A4-53; cofferdam 0,35 m a BH2 [EST]), |y| 1,87–3,20 m, tapa z 1,857 (hueco 0,52 m a viga)", "A4-14, A4-38, A4-44, A4-53 (v9: 4 315 L); A3-77; tanques_c04_A3.csv regenerado")
row("Combustible de proyecto (útil)", "4 315 L = 3,67 t (sin cambio en v12: A4-53/59/69/76)", "300 MN a 21 kn + 20 % de reserva: reserva real 30,3 % con consumo de diseño 11,03 L/MN (necesario 3 973 L; calculos/agente4/cierre_v12/salida/cierre_v12.txt; v11: 30,7 %); casco 10,9–14,3 t: 38–23 %; 12,5 t + rosca +10 %: 20,1 %; 14,33 t + rosca +10 %: 12,5 % (incumple 20 %, caso extremo); con parabrisas 12+12 (+0,30 t) y SIN spray rails (A3-79/A4-53); con rails (+0,85 kN) bajaría a ~28 %; centroide x 3,84, z 1,40 (A3-77)", "A4-35/38/53/76 (v12); A3-77/79")
row("Autonomía a 21 kn", f"{AUT.group(3)} MN totales; {AUT.group(4)} MN con reserva 20 %", "BB–Recalada (~350 MN) a 21 kn consume ≈ 90 % del útil (reserva ≈ 10 %); con el consumo esperado (8,56 L/MN) el útil rinde ≈ 500 MN", "A4-35/38/76 (v12)")
row("Autonomía a 15,5 kn (sfoc +5 % por carga parcial)", f"{f(float(A155['aut']),0)} MN totales / {f(float(A155['aut_res']),0)} MN con 20 % de reserva ({f(float(A155['LMN']),2)} L/MN)", "recalculado con Δ/LCG/KG v12 y 4 315 L (c04_autonomia.py = A4-39); orientativa (±20–30 %, Savitsky con Cv < 1,2)", "A3-30 (cota; Savitsky en borde de validez)")
sec("6. Tanques y espacios (A4-14/A4-16 sobre arreglo de A3)")
for k, lab in (("AGUA_DULCE", "Agua dulce"), ("AGUAS_NEGRAS", "Aguas negras"), ("AGUAS_GRISES", "Aguas grises"), ("ACEITE_LIMPIO", "Aceite limpio"), ("ACEITE_SUCIO", "Aceite sucio"), ("SENTINAS_LODOS", "Sentinas y lodos")):
    t = TK[k]; row(f"{lab}", f"{f(float(t['V_neto98_L']),0)} L netos ({f(float(t['V_geom_L']),0)} L geom.)", f"x {f(t['x1'])}–{f(t['x2'])} m, y {f(t['y1'])}…{f(t['y2'])}; LCG {f(float(t['LCG_m']),2)} m, VCG {f(float(t['VCG_m']),2)} m", "A4-16")
row("Mamparos estancos", "BH1 x = 2,0; BH2 5,5; BH3 10,0; BH4 14,0; BH5 (colisión) 18,0 m", "cuadernas cada 0,5 m (#n en x = 0,5 n)", "A3-25")
row("Cabina/timonera", f"x {f(cab['x0'],1)}–{f(cab['x1'],1)} m, piso z = 2,95 m (R-06), h libre 2,00 m", "A3-104: SOLO 11 butacas 450 × 620 mm (paso 1,12 m), consola y pasillos (central = puertas = 0,70 m); cocina y toilette pasan a E4 (bajo cubierta)", "A3-26, A3-30, A3-104")
row("Alojamiento (A3-35, A3-104)", "bajo cubierta en E4 (x 10,0–14,0 m): 2 cuchetas 2,00 × 0,75 m (ER/BR, x 10,2–12,2 m, colchón z 1,10 m) + COCINA (estribor) y TOILETTE (babor) en x 12,50–13,90 m; pasillo central 1,10 m, piso z 0,36 m (h libre 2,00–2,15 m; toilette 1,917–1,985 m: < 1,98 hasta x ≈ 13,8, uso eventual, ≥ 1,90 m de pie)", "escala a cabina (59°) + escotilla de escape 0,70 × 0,70 m a cubierta; ventilación: alojamiento 224 m³/h, cocina ≥ 250 m³/h (HONGO_COC), toilette ≥ 60 m³/h (HONGO_WC); no hay motores ni combustible debajo (4.8.3)", "A3-35, A3-48, A3-104, A3-109")
row("Toilette y cocina (A3-104, ratificada por A4-76)", "BAJO CUBIERTA en E4: toilette 1,40 × 0,90 m (inodoro marino + lavamanos, babor, solado z 0,52, puerta plegable 0,60 m) y cocina 1,35 × 0,50 m (mesada z 1,26: heladera 45 L, pileta, anafe de inducción 2 × 1,2 kW a 0,40 m de la heladera y 1,15 m de la cucheta; estribor; campana con extracción), TAG junto a la cocina (estribor x 11,2–12,0), TAN junto al toilette (babor x 11,2–12,0), bocas de mano 0,40 × 0,55 m en x 11,6–12,0 de la cara de pasillo, TAD en el bolsillo de popa de estribor (x 10,3–11,1)", "Ord. 4.6.3; sin gas; desagües por gravedad (pileta → TAG; inodoro/lavamanos → TAN); descargas sobre la flotación con válvula antirretorno [MARPOL Anexo IV NV]; efecto A3-104 (A4-76): Δ +0,095 t, LCG +0,037 m, KG −0,014 m, escora +0,135°; toilette: círculo útil 0,68 m (la franja 0,79 × 0,40 m es solo el espacio entre inodoro y pared) (`salida_c04/efecto_masas_A3-104.txt`)", "A3-104, A3-109 (antes A3-35, en la cabina)")
row("Sala de máquinas / local de auxiliares", "E3 x 5,5–10,0 m (motores x 6,5–9,0 m (A3-59), y = ±1,10 m, pasillo 1,1 m, 1,00 m a BH2 y a BH3); E2 x 2,0–5,5 m", "baterías fuera de E3 (4.9.7)", "A3-25, A3-30")
row("Tripulación / pasajeros", "11 personas: 8 prácticos + 3 tripulantes", "75 kg + 20/10 kg de equipaje", "A4-01")
sec("7. Reservas y riesgos abiertos")
row("Mantenimiento E3 (A3-83 / A4-60.1, .3)", "parche de cubierta abulonado y sellado 2,20 × 1,30 m sobre cada motor (x 5,30–7,50) + 2 cáncamos SWL ≥ 2 t por línea; extracción por partes (eje en BH2, reductor, motor, 2 pasadas); lado de servicio de ambos motores hacia crujía; ESC_SM sin escala a 60° (10 peldaños a ~63°), vía de escape y no puesto de servicio", "+0,06 t [EST] absorbidos en el margen 15 %; viga/cuaderna de BH2 desmontable en el parche = C3 [NV]; plano del fabricante (lado de servicio, longitud del motor sin reductor, masas por pieza) = [NV]", "A3-83, A4-60")
row("Mantenimiento E4 (A3-83 / A4-60.2; A3-104)", "hueco 0,05 m sobre TAD/TAG/TAN aceptado con: conexiones y boca en la cara del pasillo (ninguna en la tapa), panel desmontable ≥ 0,60 × 0,60 m en la base de cada cucheta sobre cada tanque, ropa de cama no fija sobre el panel", "tanque entero sale acostado por el faldón del pasillo (alto libre ≈ 0,64 m); tanques de PE rotomoldeado, dimensiones [EST]; BOCA_TAD en franja de 0,35 m (aceptada con justificación)", "A3-83, A4-60, A3-104")
row("Vidrio del parabrisas (A3-78 / A4-55)", "laminado 12+12 mm + PVB 1,52 mm, +0,30 t en x 12,9, z 4,4 (incluido en el cierre v12)", "sin spray rails", "A3-78/79, A4-55/59")
row("Cobertura de hélice (flotación − punta superior)", f"{f(eje['cobertura_helice_m'],2)} m = {f(eje['cobertura_helice_m']/0.90,2)} D (T 0,98 sin asiento); ≈ 0,42 m = 0,46 D con flotación trimada (x 1,3; A4-42)", "se adopta sin túnel (A4-32, A3-48): con T20 baja a 0,07 D; la cavitación casi no depende de la inmersión (−3,4 % en p₀)", "A3-48, A4-32")
row("Eje: salida por el fondo", f"x = {f(eje['salida_casco_x'],2)} m", "tramo expuesto ≈ 2,5 m con soporte en x = 2,4 m", "A3-30")
md = ["# Características principales finales C0 (Opción B, LOA 21 m, puerto de asiento Bahía Blanca)", "",
      "Generado por `calculos/agente3/c04_valores_finales.py` a partir de `casco_params.json`, `salida_c04/arreglo_general.json`, `cierre_trim_c04.json`, `tanques_c04_A3.csv` y `autonomia_c04.csv`; **Δ, LCG, KG, calados, GMt, potencia y combustible provienen del cierre v12 (FINAL C0) de A4 (`calculos/agente4/cierre_v12/salida/cierre_v12.txt`, A4-76/77, modo SUMA, con vidrio 12+12; es la única tabla vigente), leído por el script**. "
      "Ejes: x desde el espejo (+proa), y + estribor, z desde la línea base (quilla en x ≈ 10 m). **Versión v12** (supera v1–v11; Δ 34,67 t, LCG 8,257 m, KG 1,860 m, T 0,973 m, GMt 2,80 m, escora estática +0,135°). Estado: acordada con el Agente 4 (A3-84…88, A3-96…100, A3-104…108 / A4-69…77: casco 12,5 t, 2 × 551 kW [NV], caja motor-reductor subida 0,08 m, camas, cocina y toilette bajo cubierta), con las condiciones de A4-77: consumo alternado de combustible obligatorio, vigilar el asiento de llegada (LCG−LCB +1,56 % Lw; asiento −0,30° ≤ 0,5°) y mantenimiento de A4-60 (parche de cubierta, paneles de E4, lado de servicio de motores hacia crujía).", "",
      "| Variable | Valor | Observación | Origen |", "|---|---|---|---|"]
for a, b, c_, d in rows: md.append(f"| {a} | {b} | {c_} | {d} |")
md += ["", "## Supuestos y límites", "- [EST] = estimación de ingeniería a confirmar con fabricantes (dimensiones del conjunto motor + reductor angular, descenso del eje de salida 0,38 m (A3-88; v9: 0,30 m; v7: 0,22 m), rating 551 kW por motor, peso del casco 12,5 t [EST P y omisiones; NV hasta ISO 12215-5/12216 en C3], altura del cigüeñal sobre el cárter 0,55 m, densidad del gasoil 0,85 t/m³, permeabilidades).",
       "- Resistencia: Savitsky acotado (Lk = Lw) con geometría real (b 5,15 m, β 19,1°, rocker); es el método de diseño, con Mercier–Savitsky como cota alta (A4-09). Incertidumbre ±20–30 %.",
       "- GMt alto (≈ 2,8 m sólido): resultado preliminar; la estabilidad completa (superficie libre, criterio aplicable) es de C1.",
       "- Distancias de Bahía Blanca estimadas (A3-23); sin carta del SHN en `fuentes/`.",
       "- A3-104…108 (pedido de la alumna 2026-12-05; ratificadas por A4 en A4-76): camas, cocina y toilette BAJO CUBIERTA (E4, junto a las cuchetas); la cabina queda con butacas, consola y pasillos. TAG a estribor (x 11,2–12,0, junto a la pileta), TAD al bolsillo de popa de estribor (x 10,3–11,1), TAN sin cambio. Efecto sobre la v11: Δ +0,095 t (+0,28 %), LCG +0,037 m, KG −0,014 m, GMt +0,018 m, T +0,003 m, escora +0,135° con tanques llenos (peor combinación +0,26°; criterio [EST A4] ≤ 1°).",
       "- A3-109 (última pasada tras A7, C0-CK01…23): evacuación pesimista 174,9 s (≤ 180 s, margen 5,1 s: con bajada de cucheta 4 s y tapas 10 s; central 125 s; A7: 175,2 s) — es un límite estimado [EST], el durmiente (+60 s) domina; toilette: altura libre 1,917–1,985 m (< 1,98 hasta x ≈ 13,8, uso eventual ≥ 1,90 m, criterio extendido; círculo útil 0,68 m); bocas TAN/TAG corridas a x 11,6–12,0 (alcance 0,3–0,5 m desde x 12,25); cuchetas con 2 peldaños abatibles (saltos 0,24/0,25/0,25 m, +0,006 t despreciable); tripulantes T1–T3 llegan al rellano de ESC_ALOJ con 0,40–0,42 m (de perfil). Ninguno cambia masas/centros relevantes (< 0,02 t).",
       "- A3-100 (cambios mínimos tras A7/A4-73, sobre la v11): TAB x 2,64–3,45 m; TAN 0,85 m (hoy 0,80 m, x 11,2–12,0, A4-76); abertura de ESC_ALOJ hasta x 12,20; asas y estribos exteriores de las ventanas de escape (+0,012 t [EST]); incorporados en la v12 de A4."]
open(os.path.join(OUT, "valores_finales_C0.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print("\n".join(md))
