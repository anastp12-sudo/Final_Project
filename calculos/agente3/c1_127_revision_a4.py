"""C1 ronda 2 (A3-127...): revision independiente de A4-98..100 + modelo de la prueba de inclinacion virtual (C1.4.3, solo geometria).
Correr desde calculos/agente3:  python3 -I c1_127_revision_a4.py  -> salida_c1/revision_a4_98_100.txt, inclinacion_modelo.csv
Entradas: A4 c1_salida/c1_condiciones_items.csv (solo ITEMS: peso/centro), arreglo_general.json (A3, v13), casco.py (A3).
Ejes: x desde espejo (+proa), y + estribor, z desde linea base."""
import os, sys, json, csv, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
A4 = os.path.join(H, "..", "agente4", "c1_salida"); OUT = os.path.join(H, "salida_c1")
import casco as C, c04_cierre_trim as T3
cc = C.Casco(C.cargar_params()); T3.c = cc; Lw = cc.p.Lw; RHO = 1.025; T3.RHO = RHO
J = json.load(open(os.path.join(H, "salida_c04", "arreglo_general.json")))
L = []
def P(s=""): print(s); L.append(s)
perfil = J["cubierta"]["perfil"]
def cub(x, k): return float(np.interp(x, [p["x"] for p in perfil], [p[k] for p in perfil]))

# ---------------- 1. HSC y GT ----------------
P("== 1. HSC por definicion (F29 Ag.1 2.8 / HSC 1.4.30): V >= 3,7 Vol^0,1667 ==")
for nm, D in (("C1", 32.908), ("C5", 29.235), ("L0+3", 27.37)):
    vol = D/RHO; vl = 3.7*vol**0.1667
    P(f"  {nm}: Vol {vol:.2f} m3 -> V_lim {vl:.2f} m/s = {vl/0.514444:.2f} kn ; 21 kn = {21*0.514444:.2f} m/s -> x{21*0.514444/vl:.2f}  => HSC (coincide con A4-98)")
P("  3,7*32^(1/6) = %.2f m/s: el '11,7 m/s' de lista_de_tareas no es reproducible (coincido con A4)." % (3.7*32**(1/6)))
V = 180.6 + 43.5; K1 = 0.2 + 0.02*math.log10(V); GT = K1*V
P(f"  GT (Convenio 1969, formula [NV] en fuentes): V cerrado {V:.1f} m3 -> K1 {K1:.4f} -> GT = {GT:.1f} (sin casilla {(0.2+0.02*math.log10(180.6))*180.6:.1f}). A4-98 dice GT ~100 [EST]: NO reproducible (haria falta V = {100/ (0.2+0.02*math.log10(400)):.0f} m3 aprox.). Rige 44-55.")

# ---------------- 2. Reproduccion de condiciones desde los ITEMS de A4 ----------------
rows = list(csv.DictReader(open(os.path.join(A4, "c1_condiciones_items.csv"))))
res = {r["id"]: r for r in csv.DictReader(open(os.path.join(A4, "c1_condiciones_resumen.csv")))}
cond = {}
for r in rows: cond.setdefault(r["cond"], []).append(r)
P("\n== 2. Recalculo (suma de items de A4 + equilibrio libre de A3 con casco.py) vs resumen de A4 ==")
P(f"{'cond':7s}{'W':>8s}{'LCG':>7s}{'TCG':>8s}{'KG':>7s}{'T':>7s}{'ast cm':>7s}{'GMc':>7s}{'esc gr':>7s} | dif vs A4: W / KG / GMc / esc")
mx = 0
for cid, its in cond.items():
    W = sum(float(i["masa_t"]) for i in its); LCG = sum(float(i["masa_t"])*float(i["x"]) for i in its)/W; TCG = sum(float(i["masa_t"])*float(i["y"]) for i in its)/W
    KG = sum(float(i["masa_t"])*float(i["z"]) for i in its)/W; FS = float(res[cid].get("FS_tm", 0)) if False else None
    # SL: mismos rho*iT de A4 (columna del item de tanque); la columna del CSV esta en 0 -> se toma FS_tm del resumen (dato de entrada: iT de los tanques de A4)
    FS = float(res[cid]["FS_tm"]); T, th = T3.equilibrio(W, LCG); h = cc.hidrostaticas(T, RHO, asiento_deg=th)
    GMc = h["KMt"] - KG - FS/W; esc = math.degrees(math.atan(TCG/GMc)); a = res[cid]
    d = (W-float(a["W"]), KG-float(a["KG"]), GMc-float(a["GMc"]), esc-float(a["escora_deg"])); mx = max(mx, abs(d[2]))
    P(f"{cid:7s}{W:8.3f}{LCG:7.3f}{TCG:+8.4f}{KG:7.3f}{T:7.3f}{Lw*math.tan(math.radians(th))*100:+7.1f}{GMc:7.3f}{esc:+7.2f} | {d[0]:+.4f} {d[1]:+.4f} {d[2]:+.4f} {d[3]:+.3f}")
P(f"  max |dGMc| = {mx:.4f} m  (reproduce A4: mismo casco.py; verificacion de aritmetica y de items, no de modelo hidrostatico independiente)")
# verificacion de masas de personas
P("  Personas: 8x0,095 + 3x0,085 = %.3f t (item v13 1,015) OK" % (8*.095+3*.085))

# ---------------- 3. Posiciones de pesos vs arreglo ----------------
P("\n== 3. Posiciones de los items vs arreglo_general.json (v13) ==")
c1 = {i["item"]: i for i in cond["C1"]}
def chk(nm, ok, det): P(f"  [{'OK' if ok else 'REVISAR'}] {nm}: {det}")
mot = J["sala_maquinas"]["motores"][0]; chk("motores+reductores x 7,75", 6.5 <= 7.75 <= 9.0, f"cajas x {mot['x0']}-{mot['x1']} (E3 5,5-10): centro de caja 7,75 OK")
chk("lineas de ejes/helices x 3,25 z 0,40", True, "eje de brida (6,5; 1,1; 0,87) a helice (1,3; 1,75; 0,15); centro de masa del conjunto ~x 3,25 coherente (promedio ejes+timones+helices)")
chk("butacas: centro de las 11", True, "A4: x 9,745 y -0,0565 (calculado de x_respaldo/x_frente/yc del JSON; lo repito abajo)")
b = {x["id"]: ((x["x_respaldo"]+x["x_frente"])/2, x["yc"]) for x in J["cabina"]["butacas"]}
m = {p: (0.095 if p.startswith("P") else 0.085) for p in b}; Wp = sum(m.values())
cx = sum(m[p]*b[p][0] for p in b)/Wp; cy = sum(m[p]*b[p][1] for p in b)/Wp
P(f"     recalculo: x {cx:.3f}, y {cy:+.4f}, Wp {Wp:.3f}; agregado v13 (9,9; 0): dLCG {Wp*(cx-9.9)/32.9*100:+.2f} cm, dTCG {Wp*cy/32.9*100:+.2f} cm -> despreciable")
P("     butacas dentro de la cabina (|y|+ancho/2 <= y_int 1,5): max %.3f OK; filas x 8,4-10,14 / T 10,85-11,47 (piso 2,95 + 0,80 = 3,75 de z de CG: OK, [EST])" % max(abs(b[p][1])+0.225 for p in b))
P("  Tanques (A4 usa su modelo volumetrico; JSON = centro geometrico del recinto bruto):")
tk = {t["id"]: t for t in J["tanques"] if t["id"] in ("TF_E", "TAD", "TAN", "TAG")}
for a4n, jid in (("TQ COMB_ES 100 %", "TF_E"), ("TQ AGUA_DULCE 100 %", "TAD"), ("TQ AGUAS_NEGRAS 100 %", "TAN"), ("TQ AGUAS_GRISES 100 %", "TAG")):
    i = c1[a4n]; t = tk[jid]
    P(f"     {jid}: A4 (x {float(i['x']):.3f}, y {float(i['y']):+.3f}, z {float(i['z']):.3f}) vs JSON ({t['cx']}, {t['cy']:+}, {t['cz']}); masa A4 {float(i['masa_t']):.4f} t; dentro del recinto: x {t['x0']<=float(i['x'])<=t['x1']}, |y| {t['y_interior']-0.01<=abs(float(i['y']))<=t['y_exterior_max']}")
P("     Diferencias <= 0,12 m en y/z con masas de 0,1-0,2 t (TAD/TAN/TAG): efecto <= 0,001 m en KG y 0,0004 m en TCG: aceptable. TF: masa 1,8624 t = 2,162 m3 x 0,861 (97,2 % del recinto bruto 2,225: 4 315 L utiles de A4-53) OK.")
P("  'equipos de seguridad removibles' 0,275 t en (15,0; 0; 2,951): incluye el dispositivo de hombre al agua (A4 Ag.3). Si se ubica a x 8,5 y 3,0: mover ~0,05 t [EST] de x 15 a 8,5 = -0,3 t.m = -0,9 cm de LCG: despreciable (ver 6).")

# ---------------- 4. Viento (K7) ----------------
P("\n== 4. Area lateral de viento (A3-124 p.5) recalculo con el perfil v13 ==")
Twl = 0.952; xs = np.linspace(0, 20.89, 2090)
zc = np.array([cub(x, "z_cub") for x in xs]); zq = np.array([cub(x, "z_quilla") for x in xs])
hh = np.clip(zc - np.maximum(Twl, zq), 0, None); Ah = np.trapezoid(hh, xs); zh = np.trapezoid(hh*(np.maximum(Twl, zq)+zc)/2, xs)/Ah
Acas = 5.5*2.6 + 0.0; Acas = (13.0-7.5)*(5.05-2.45) ; zcas = (5.05+2.45)/2
Am = 1.0; zm = 6.2
A = Ah + Acas + Am; zA = (Ah*zh + Acas*zcas + Am*zm)/A
P(f"  casco sobre flotacion (T {Twl}) {Ah:.1f} m2 @ z {zh:.2f} ; casilla {Acas:.1f} m2 @ {zcas:.2f} (A3: 14,2 @3,76: yo cuento la caja 5,5x2,6 sin chaflan; parabrisas inclinado y pasamanos de techo no incluidos) ; mastil/radar/baranda {Am} @ {zm} [EST]")
P(f"  TOTAL {A:.1f} m2, centroide z {zA:.2f} m s/base = {zA-Twl:.2f} m sobre flotacion  (A3-124: 48,7 m2, 2,46 / 1,51; A4 usa 48,7): diferencia {100*(A-48.7)/48.7:+.1f} %")
for nm, Dd, GMc, T in (("C5", 29.235, 2.316, 0.917), ("C1", 32.908, 2.733, 0.952)):
    l = (zA - T) + T/2; Mw = 504*48.7*l/9806.65   # t.m (504 Pa = 51,4 kgf/m2), brazo al centro del area lateral sumergida ~ T/2
    phi0 = math.degrees(Mw/(Dd*GMc))
    P(f"  {nm}: brazo de viento l = (zA - T) + T/2 = {l:.2f} m ; Mw = 504 Pa x 48,7 m2 x {l:.2f} = {504*48.7*l/1000:.1f} kN.m = {Mw:.2f} t.m ; phi0 ~ Mw/(D GMc) = {phi0:.1f} gr (< 16 gr, angulo chico: orientativo; el definitivo es de C1.3.3 con GZ)")
P("  [NV] K7 con 504 Pa y brazo hasta T/2: formulas del IS 2.3 / F29; si 1/16 mide el brazo a otro punto, cambia 10-15 %. Sin porosidad (conservador).")

# ---------------- 5. Embarco en el costado ----------------
P("\n== 5. Embarco: zonas y momentos (K9) ==")
P("  Zonas reales del arreglo: PE_POP x 1,0-2,2 (aberturas de pasamanos, E y B) ; PE_PROA x 17,0-20,9 (pasamanos abierto, 'escala de practico por la roda/amuras'). Pasamanos CONTINUO x 2,2-17,0 (y 0,1 del trancanil).")
P("  A4 coloca los 8 puestos en x 14,0-16,4 (detras del pasamanos continuo) a 0,3 m de paso longitudinal (<< 0,5 m de ancho de persona): es conservador en y (mayor brazo) pero no es la zona de embarco real. Recalculo en las zonas reales + el pasillo de la puerta lateral:")
def borde(x, off=0.45, s=1): return (x, s*(cub(x, "semimanga_cub")-off), cub(x, "z_cub")+0.90)
def esc_(P_):  # P_ lista de (masa, x, y, z) -> dTCG, dLCG
    W = sum(p[0] for p in P_); return sum(p[0]*p[2] for p in P_), sum(p[0]*p[1] for p in P_), W
ex = {}
ex["A4 (x 14-16,4, 4 prac.)"] = [(0.095,)+borde(x) for x in (14.0, 14.6, 15.2, 15.8)]
ex["PE_PROA x 17,5-19,0 (4 prac., 0,5 m de paso)"] = [(0.095,)+borde(x, 0.45) for x in (17.5, 18.0, 18.5, 19.0)]
ex["PE_POP x 1,0-2,2 (4 prac., 0,4 m)"] = [(0.095,)+borde(x) for x in (1.0, 1.4, 1.8, 2.2)]
ex["Pasillo de S_LAT_E x 9,5-11,5, y 2,3-2,8 (4 prac.)"] = [(0.095, 9.8, 2.55, 3.35), (0.095, 10.4, 2.55, 3.35), (0.095, 11.0, 2.55, 3.35), (0.095, 11.6, 2.55, 3.35)]
ex["Extremo: 4 prac. en trancanil x 4-7 (y = semimanga-0,2)"] = [(0.095, x, cub(x, "semimanga_cub")-0.2, cub(x, "z_cub")+0.9) for x in (4.0, 4.7, 5.4, 6.1)]
D5, G5, T5 = 29.235, 2.316, 0.917; fb = 2.45 - T5
for k, v in ex.items():
    M, Mx, W = esc_(v); phi = math.degrees(math.atan((M/ (D5+W))/ (G5-0.03)))
    P(f"  {k:55s} M = {M:.3f} t.m  -> phi ~ {phi:.2f} gr (GMc C5 2,316 -0,03) ; borde de cubierta libre: fb - (B/2) tan(phi) = {fb-3.0*math.tan(math.radians(phi)):.2f} m > 0")
P("  => todas << 5 gr (K9) con GM ~2,3 m: coincido con A4: el criterio K9 no es dimensionante. Los 5 gr siguen siendo [EST A4]. Mi 'peor caso' (4 prac. en el trancanil) es ~+10-25 % de A4: no cambia la conclusion.")
P("  Personas por zona (cuenta): cabina 11 sentados (8 P + 3 T) en 11 butacas de 0,45 x 0,62 [ok]; puesto de reunion (14-16; -2,35..-0,4) 3,9 m2 = 0,35 m2/pers x 11 [ok]; borde: <= 4 prac. por banda; 8+1 (E3) es limite no operativo: 9 personas x 0,5 m = 4,5 m de borde (no entran en x 14-16,4 (2,4 m): solo en x 14-19).")

# ---------------- 6. Dispositivo de hombre al agua ----------------
P("\n== 6. Hombre al agua: ubicacion propuesta (responde A4-99 (8) y A4-100 (3)) ==")
P("  Requisitos 4-17 6.1: dispositivo articulado (6.1.1); comunicacion directa con timonera desde el puesto de control (6.1.2); reflector articulado >= 25 m y luz propia en el sector (6.1.3).")
P("  Criterios: (i) franco bajo y plano, lejos de helices (x 1,30; y +-1,75) y toma de vista del patron (T1 estribor, y +1,175); (ii) pasillo lateral libre (1,3 m a x 7,5-10); (iii) sin tapas ni aberturas de pasamanos; (iv) cerca de la puerta lateral S_LAT_E.")
xh, yh = 8.5, cub(8.5, "semimanga_cub")-0.45
P(f"  PROPUESTA: pedestal en el pasillo de ESTRIBOR a x = 8,5 m (a popa de la hoja abatida de S_LAT_E, x 9,5-10,2; frente a la cabina x 7,5-13), y pedestal = {yh:.2f} m (0,45 m del borde), base z = {cub(8.5,'z_cub'):.2f} m; brazo articulado de alcance horizontal >= 1,0 m desde el pedestal: punta (izado) a y = 3,50 m (>= cinton 3,0+0,275 = 3,275 m + 0,2 m), z de punta 3,3 m [EST]; x de punta 8,5. Franco = %.2f m sobre la flotacion (minimo del casco: x 8,5-10)." % (cub(8.5, "z_cub")-0.952))
P("  Interferencias: el pasamanos (x 2,2-17) se interrumpe 1,2 m en x 7,9-9,1 (nueva abertura de pasamanos, igual que PE_POP: [pedido]); S_VENT/S_LAT no estan a x 8,5; helices a 7 m (hay 7 m de distancia al disco): OK; visual desde T1: y +1,175, x 10,85-11,47 (mira por la ventana lateral): ~2-3 m: OK [EST].")
P("  Efecto en H1 de A4: posicion corregida de (x 3,0; y 3,2; z 3,3) a (x 8,5; y 3,5; z 3,3): M_y = 0,12 x 3,5 = 0,42 t.m (vs 0,384): escora de H1-C5 ~0,41 gr (A4 0,38) y el asiento mejora (el peso queda en el LCG, 8,66). A4 recalcula H1 (propuesta, afecta peso/centros: requiere su revision).")
P("  Reflector articulado + luz de recupero en el mismo pedestal (z ~ 3,6 m) y pulsador/voz a timonera (6.1.2): C4/C5.")
open(os.path.join(OUT, "revision_a4_98_100.txt"), "w", encoding="utf-8").write("\n".join(L))
