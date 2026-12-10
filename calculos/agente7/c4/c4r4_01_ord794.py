"""A7 C4 ronda 4 (A4-216..223, A3-225..231): verificacion independiente contra Ord. PNA 7/94 y 3/18 (texto local).
Tabla C4, notas y formulas transcriptas por A7 desde contexto/texto/OM_PNA_7-94.txt (l. 330, 945-975, 568-585, 233-247, 266-285). No importa modulos de A3/A4.
Geometria: motor A7 (c4_common -> a7v14). Sin regresiones (R2 n/a). [EST] +-30 %, [NV] no verificado."""
import os, sys, csv, math, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
os.environ.setdefault("C4_SAL", "salida_r4")
import c4_common as C
M = C.M; V14 = C.V14
c = V14.CascoT(801)
L = []
def P(s=""): print(s); L.append(s)
# ---- 1. NE2 ----
LOA, Lw, B, D = 21.00, 19.50, 6.00, 2.45
Lne = (LOA+Lw)/2
# calado a plena carga C1 (items v14 + C4 R4) con el motor A7
A = C.cargas()
e = c.equilibrio(A["C1"]["W"]/M.RHO, (A["C1"]["LCG"], 0.0, A["C1"]["KG"]), 0.0, guess=(0.97, 0.0)); T1, th1 = e["T"], e["th"]
P(f"== 1. NE2 = 10,76 L (B/2 + D) + 5,38 A (7/94 Parte C 1.2) ==")
P(f"  L = ({LOA}+{Lw})/2 = {Lne:.2f} m ; B = {B} (1.8: maxima, fuera de miembros) ; D = {D} (1.9: de quilla a bao de la cubierta continua mas elevada; trancanil 2,45 / crujia {float(c.itp['zcc'](9.75)):.3f} a media eslora)")
P(f"  Flotacion de maxima carga C1: T(x=9,75) = {T1:.4f} m, asiento th {th1:+.3f} gr (+ popa)")
x = np.linspace(0, 19.58, 4001)
zd = c.itp["zd"](x); zcc = c.itp["zcc"](x)
Tl = T1 + np.tan(np.radians(th1))*(9.75 - x)
A_arr_h = float(np.trapezoid(np.clip(zd - T1, 0, None), x))
A_arr_t = float(np.trapezoid(np.clip(zd - Tl, 0, None), x))
A_flat = float((c.itp["zd"](9.75) - T1)*19.58)   # nota b: se desprecia el arrufo
xc = np.linspace(7.5, 13.258, 1201)
A_cab = float(np.trapezoid(5.05 - c.itp["zcc"](xc), xc))
A_cab_flat = float((5.05 - c.itp["zcc"](9.75))*(13.258-7.5))
P(f"  A casco x 0-19,58 sobre la flotacion: con arrufo, WL horizontal {A_arr_h:.2f} ; con asiento {A_arr_t:.2f} ; sin arrufo (nota b, fb de media eslora constante) {A_flat:.2f} m2 (A4: 31,34 / 29,6 sin arrufo)")
P(f"  A casilla (x 7,5-13,258, techo z 5,05): con arrufo/cubierta de crujia {A_cab:.2f} ; sin arrufo {A_cab_flat:.2f} m2 (A4 14,82 / 14,0)")
# tabla C4 transcripta (NE2, artic, APA, cad_long, d_sin, d_con, cabos, remolque kN, amarre kN)
T4 = {1200: (65,48,130,11.2,11,65,55.8,21.9), 1600: (90,68,170,12.5,12.5,75,70.7,25.9)}
def tab(N):
    lo, hi = T4[1200], T4[1600]; t = (N-1200)/400
    f = lambda k: lo[k] + t*(hi[k]-lo[k])
    return dict(artic=f(0), APA=f(1), cadena=f(2), d=hi[3], cabos=f(5), tow=f(6), moor=f(7))
def NE2(Ar, Dd=D): return 10.76*Lne*(B/2+Dd) + 5.38*Ar
casos = [("con arrufo + casilla + 2,0 extra (A4 criterio)", A_arr_h + A_cab + 2.0), ("con arrufo, sin extra", A_arr_h + A_cab), ("sin arrufo (nota b) + extra 2,0", A_flat + A_cab_flat + 2.0), ("sin arrufo, sin extra (literal nota a/b)", A_flat + A_cab_flat)]
res = []
for nm, Ar in casos:
    N = NE2(Ar); t = tab(N); res.append((nm, Ar, N, t))
    P(f"  NE2 [{nm}]: A {Ar:.2f} -> NE2 = {10.76*Lne*(B/2+D):.1f} + 5,38 x {Ar:.2f} = {N:.0f} ; Tabla C4: articulada {t['artic']:.1f} kg, APA {t['APA']:.1f} kg, cadena {t['cadena']:.1f} m Ø{t['d']}, cabos {t['cabos']:.1f} m, remolque {t['tow']:.1f} kN, amarre {t['moor']:.1f} kN")
N0 = res[0][2]; t0 = res[0][3]
P(f"  A4: NE2 1 447 (1 434-1 447) ; remolque 65,0 ; amarre 24,4 ; APA 60,3 ; cadena 154,7 ; cabos 71,2 -> verificado NE2 {N0:.0f}; con D de crujia ({float(c.itp['zcc'](9.75)):.3f}) NE2 {NE2(res[0][1], float(c.itp['zcc'](9.75))):.0f}")
for dN in (-60, 0, +60):
    t = tab(N0+dN); P(f"    sensibilidad NE2 {N0+dN:.0f}: APA {t['APA']:.1f}, 1,4 APA = {1.4*t['APA']:.1f} kg ; 0,6 cadena = {0.6*t['cadena']:.1f} m ; remolque {t['tow']:.1f} ; k 1,6: {1.6*t['tow']:.1f} ; amarre {t['moor']:.1f} ; k1,6 {1.6*t['moor']:.1f}")
NN = 1200 + (90/1.4-48)/(68-48)*400
P(f"  90 kg cumple 2.3.1 b) (1,4 x APA) mientras NE2 <= {NN:.0f}  (A4 1 526).  Alternativa 2.3.1 a) 2 x 0,9 APA = {0.9*t0['APA']:.1f} kg c/u")
# ---- 2. NGV ----
V = 34.404/1.025; vN = 3.7*V**0.1667
P(f"\n== 2. Parte A 1.4 NGV: v >= 3,7 V^0,1667: V = {V:.2f} m3 -> {vN:.2f} m/s ; 21 kn = {21*0.514444:.2f} m/s -> NGV. Con V a 85 % D (si 1.10 'flotacion que define la eslora' fuera 85 % del puntal): V < {V:.0f} -> umbral < {vN:.2f}: igual NGV. (A4 6,65 / 10,80 OK)")
# ---- 3. cadena ----
mu = 3.7; rot2 = 92.0; pr2 = 66.0; rot1 = 66.0
BS_f = 9.80665*12.5**2*(44-0.08*12.5)/1000
P(f"\n== 3. Cadena Ø12,5 (Tabla B2, l. 581: gr.1 46/66 ; gr.2 66/92 ; gr.3 92/132 ; 3,7 kg/m) ==")
P(f"  rotura gr.1 por formula IACS 9,81 d2 (44-0,08 d) = {BS_f:.1f} kN ~ 66 ; gr.2 = 1,4 x = {1.4*BS_f:.1f} kN ~ 92 (la Tabla B2 rotula 'kg' pero numericamente son kN: 66 kgf serian 0,65 kN, fisicamente imposible) ; prueba/rotura {46/66:.3f} y {66/92:.3f}")
P(f"  masa 96,25 x 3,7 = {96.25*mu:.1f} kg (A4 356,1 ; +{96.25*mu-327.9:.1f} kg vs 328) ; 96,25/27,5 = {96.25/27.5:.2f} largos ; 3 largos = {3*27.5} m ; caja 0,165/0,974 m3")
P(f"  Cargas de soporte (ABS 11.3): estopor 0,8 x 92 = {0.8*rot2:.1f} kN ; freno/embrague 3.1.5: 0,45 x 92 = {0.45*rot2:.1f} kN (gr.1: {0.45*rot1:.1f}) ; incremento vs gr.1 0,8 x 65,9 = {0.8*65.9:.1f}: x{0.8*rot2/(0.8*65.9):.2f}")
# ---- 4. molinete ----
Dc = 12.5; F = 41.7*Dc**2; v = 9/60
P(f"\n== 4. Molinete 3.1.4 (gr.2): tiro {F:.0f} N = {F/1e3:.2f} kN x 30 min a 9 m/min ; P mecanica = {F*v:.0f} W (A4 977 W) ; gr.1 {38.8*Dc**2/1e3:.2f} kN ; 30 min a 9 m/min = 4,5 m: recorre 270 m: 'n' del texto = 30 min")
for eta in (0.55, 0.70):
    P(f"   HWC3500 1 200 W x eta {eta}: {1200*eta:.0f} W {'<' if 1200*eta < F*v else '>='} {F*v:.0f} W requeridos ; con 2 000 W: {2000*eta:.0f} W {'>=' if 2000*eta >= F*v else '<'}")
P(f"   3.1.5: freno aplicado/embrague desacoplado resiste 45 % de la carga de rotura de la cadena mayor = {0.45*rot2:.1f} kN vs HWC3500 estatico 21,6 kN (F64 2 200 kgf): {'NO cumple literal' if 21.6 < 0.45*rot2 else 'OK'} -> cociente {21.6/(0.45*rot2):.2f}")
P(f"   Nota: 3.1.5 refiere el 45 % a la 'carga minima de rotura indicada para el tipo de cadena mayor que pueda izar' (el cabrestante), no a la cadena instalada: si el HWC3500 acepta cadena Ø12,5 gr.2 la cifra es 41,4 kN; si sólo gr.1 sería 29,7 kN (tampoco cumple 21,6)")
# ---- 5. cabos ----
P(f"\n== 5. Cabos (4.1.2 a: 'Resistencia Rotura Equivalente = k x Resistencia Fibra Natural', k Poliamida 1,6; 4.1.4: Ø >= 20 mm) ==")
tow, moor = t0["tow"], t0["moor"]
P(f"  Lectura literal: remolque {tow:.1f} x 1,6 = {1.6*tow:.1f} kN ; amarre {moor:.1f} x 1,6 = {1.6*moor:.1f} kN (A4 104,0 / 39,0) ; lectura inversa: {tow/1.6:.1f} / {moor/1.6:.1f} kN (A4 40,6 / 15,2)")
P(f"  Tabla C4 'Longitud con linea' = {t0['cabos']:.1f} m -> 72 m; masas [EST NV catalogo 0,21 / 0,35 kg/m]: 4 x 72 x 0,21 = {4*72*0.21:.1f} ; 72 x 0,35 + 2 = {72*0.35+2:.1f} ; total {4*72*0.21+72*0.35+2:.1f} kg (A4 88 ; A3 86)")
P(f"  4.1.2 c) Tablas B4/B5 (l. 672-765): B5 (remolque) empieza en cable de acero Ø18 -> nailon 30 mm (columna 'Nylon'); B4 (amarre) empieza en acero Ø11 -> nailon 18 mm. Un remolque de 65 kN en acero 6x24 (K ~ 0,33, 1570 N/mm2) seria Ø ~ {math.sqrt(65e3/(0.33*1570)):.1f} mm: FUERA del rango de la tabla (< 18): el minimo de la tabla (nailon Ø30) excede el Ø24 adoptado si se aplicase el piso de la tabla. OBSERVACION (no discrepancia numerica).")
# ---- 6. bitas ----
def Zt(Dt, tt): return math.pi/32*(Dt**4 - (Dt-2*tt)**4)/Dt
F_t = 1.2*1.6*tow
P(f"\n== 6. Bita de remolque (carga de diseno 1,2 x BS cabo; brazo 0,20 m; admisible 100 N/mm2 = criterio A4, no del texto 7/94) ==")
P(f"  F = 1,2 x {1.6*tow:.1f} = {F_t:.1f} kN (A4 125) ; con 104,0 exactos: {1.2*104:.1f}")
for Dt, tt in ((193.7,10.0),(219.1,10.0),(219.1,12.5),(168.3,8.0)):
    Z = Zt(Dt, tt)
    P(f"   tubo Ø{Dt}x{tt}: Z = {Z/1e3:.1f} cm3 ; sigma = {F_t*1e3*200/Z:.1f} N/mm2 (arm 0,20 m) ; arm 0,25: {F_t*1e3*250/Z:.1f} ; D/t = {Dt/tt:.1f}")
alpha = math.degrees(math.atan(1.25/4.0))
Tr = 104/(2*math.cos(math.radians(alpha)))
P(f"  Brida de proa: guias |y| 1,25 ; vertice a 4 m -> {alpha:.2f} gr ; ramal = 104/(2 cos) = {Tr:.2f} kN ; x1,2 = {1.2*Tr:.1f} kN (A4 54,5 / 65,4) ; Ø168,3x8: Z {Zt(168.3,8)/1e3:.1f} cm3 (A4 154) -> sigma = {1.2*Tr*1e3*200/Zt(168.3,8):.1f} N/mm2 (A4 85) ; resultante en el vertice 2 x {Tr:.1f} cos = {2*Tr*math.cos(math.radians(alpha)):.1f}")
P(f"  Con alpha 20 gr (guias mas abiertas / vertice a 3,4 m): ramal {104/(2*math.cos(math.radians(20))):.1f} kN -> sigma {1.2*104/(2*math.cos(math.radians(20)))*1e3*200/Zt(168.3,8):.1f}")
# ---- 7. escalas ----
items = list(csv.DictReader(open(os.path.join(C.R, "agente4", "c1_salida", "c1_condiciones_items.csv"))))
l0 = [r for r in items if r["cond"] == "L0" and r["item"] != "margen_15"]
W0 = sum(float(r["masa_t"]) for r in l0); x0 = sum(float(r["masa_t"])*float(r["x"]) for r in l0)/W0; z0 = sum(float(r["masa_t"])*float(r["z"]) for r in l0)/W0
e0 = c.equilibrio(W0/M.RHO, (x0, 0.0, z0), 0.0, guess=(0.85, 0.0)); T0, th0 = e0["T"], e0["th"]
P(f"\n== 7. Escalas de embarco 3/18 8.4.5 (calado minimo: rosca sin margen) ==")
P(f"  rosca sin margen W {W0:.3f} t (A4 24,877) LCG {x0:.3f} KG {z0:.3f} -> T(9,75) {T0:.4f} m (A4 0,845; A3 0,852), asiento {np.tan(np.radians(th0))*19.5*100:+.1f} cm (+ popa)")
for xp in (14.8, 15.3, 16.0):
    zw = T0 + np.tan(np.radians(th0))*(9.75 - xp); fb = float(c.itp["zd"](xp)) - zw
    P(f"   x {xp}: zd {float(c.itp['zd'](xp)):.3f} flotacion {zw:.3f} francobordo {fb:.3f} m ; L = fb + 0,15 + 0,40 + 0,75 [formula A4-200, no verificable: 0,15/0,40/0,75 son supuestos de A4] = {fb+1.30:.2f} m ; peldanos 11 x 0,30 = 3,3 m")
fbm = max(float(c.itp["zd"](xp)) - (T0 + np.tan(np.radians(th0))*(9.75 - xp)) for xp in (14.8, 15.3, 16.0))
LCF0 = float(c.hidro_vertical(T0, 0.0)["LCF"]); dtr = (15.3-LCF0)*math.tan(math.radians(10)); desc = 2.8*math.sin(math.radians(20))
P(f"   Literal 8.4.5 (asiento 10 gr proa arriba alrededor del LCF {LCF0:.2f} m + escora 20 gr): +{dtr:.2f} (A4 1,31) + {desc:.2f} (|y| 2,8; A4 0,96) = {fbm + dtr + desc:.2f} m de francobordo (A4 4,09 ; A3 4,13) ; con la formula +1,30: {fbm+dtr+desc+1.30:.2f} m")
P(f"   3,0 m: francobordo maximo {fbm:.2f} + 1,30 = {fbm+1.30:.2f} {'> 3,0 (corta)' if fbm+1.30 > 3.0 else '<= 3,0'} ; 3,2 m: margen {3.2-(fbm+1.30):+.2f} m")
open(os.path.join(H, os.environ["C4_SAL"], "c4r4_01_ord794.txt"), "w").write("\n".join(L))
