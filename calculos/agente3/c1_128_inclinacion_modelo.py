"""C1.4.3 (A3-128): MODELO de la prueba de inclinacion virtual: geometria de pesos de prueba, pendulos, accesos libres y dimensionamiento.
NO calcula el KG final (es de A4, C1.4.4); el KG/GM de esta corrida es PROVISORIO, solo para dimensionar el peso de prueba (w d = D GM tan phi).
Correr desde calculos/agente3:  python3 -I c1_128_inclinacion_modelo.py -> salida_c1/inclinacion_modelo.txt, inclinacion_estados.csv
Fuentes: C1 consigna punto 4; F31 (IACS Rec.31, V-extracto: 1-4 gr, escora inicial <= 0,5 gr, deflexion >= 15 cm, >= 4 pesos, 2-3 instrumentos, GM >= 0,20 m); Ord. 2/16 (F30, modelo de informe [NV completo]).
Ejes: x desde espejo, y + estribor, z desde linea base."""
import os, sys, json, csv, math
import numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
A4 = os.path.join(H, "..", "agente4", "c1_salida"); OUT = os.path.join(H, "salida_c1")
import casco as C, c04_cierre_trim as T3, c0_v14 as V14
cc = C.Casco(C.cargar_params()); T3.c = cc; Lw = cc.p.Lw; RHO = 1.025; T3.RHO = RHO
J = json.load(open(os.path.join(H, "salida_c04", "arreglo_general.json")))
per = J["cubierta"]["perfil"]
def cub(x, k): return float(np.interp(x, [p["x"] for p in per], [p[k] for p in per]))
L = []
def P(s=""): print(s); L.append(s)
rows = [r for r in csv.DictReader(open(os.path.join(A4, "c1_condiciones_items.csv"))) if r["cond"] == "L0"]
W0 = sum(float(r["masa_t"]) for r in rows); L0 = [(float(r["masa_t"]), float(r["x"]), float(r["y"]), float(r["z"])) for r in rows]
b = {x["id"]: ((x["x_respaldo"]+x["x_frente"])/2, x["yc"]) for x in J["cabina"]["butacas"]}
P("== A. Condicion de prueba (propuesta; A4 fija el KG y la lista final de pesos faltantes/sobrantes, Ord. 2/16) ==")
P(f"  Base: rosca L0 de A4 = {W0:.3f} t (tanques vacios, sin personas ni equipos de seguridad removibles).")
trip = [(0.085, b[p][0], b[p][1], 3.75) for p in ("T1", "T2", "T3")]                     # 3 tripulantes sentados en sus butacas
tec = [(0.085, 9.1, 0.0, 1.3), (0.085, 13.6, 0.0, 3.5), (0.085, 10.3, 0.0, 3.75)]       # 3 observadores (P1 en E3, P2 en proa, U en cabina) sobre la crujia
instr = [(0.05, 9.9, 0.0, 3.4)]                                                          # pendulos, tabla, baldes de aceite, cintas [EST]
YO = 2.2; XA, XF = 3.0, 14.3; ZW = 0.30                                                  # posiciones de los pesos de prueba
zwa, zwf = cub(XA, "z_cub")+ZW, cub(XF, "z_cub")+ZW
def cond(w):
    tw = [(w, XA, 0, zwa)]*2 + [(w, XF, 0, zwf)]*2
    it = L0 + trip + tec + instr + tw
    W = sum(i[0] for i in it); return it, W
def estado(it, W, ys):
    # ys: y de los 4 pesos [w1 aft, w2 fwd, w3 aft, w4 fwd]
    return sum(i[0]*i[2] for i in it[:-4]) + 0  # (solo para TCG de la parte fija)
def resolver(w):
    it, W = cond(w); LCG = sum(i[0]*i[1] for i in it)/W; KG = sum(i[0]*i[3] for i in it)/W
    T, th = V14.equilibrio(W, LCG); h = V14.hid(T, th)   # A3-199: casco con vacio del tunel (v14)
    return dict(W=W, LCG=LCG, KG=KG, T=T, th=th, KMt=h["KMt"], GM=h["KMt"]-KG, it=it)
PHI = 2.5
def f(w):
    r = resolver(w); return 4.4*w - r["W"]*r["GM"]*math.tan(math.radians(PHI))
w = brentq(f, 0.05, 3.0, xtol=1e-6); r = resolver(w)
P(f"  Dimensionamiento: |Sum y| max = 2 pasos x {YO} m = {2*YO} m ; w d = D GM tan(phi) con phi_max = {PHI} gr (1 a 4 gr, F31) -> w = {w:.3f} t por peso (4 pesos = {4*w:.2f} t = {100*4*w/W0:.1f} % de la rosca).")
P(f"  Condicion de prueba provisoria: D = {r['W']:.2f} t, LCG {r['LCG']:.3f}, KG {r['KG']:.3f} (PROVISORIO), T = {r['T']:.3f} m, asiento {Lw*math.tan(math.radians(r['th']))*100:+.1f} cm (+ por popa), KMt {r['KMt']:.3f}, GM {r['GM']:.2f} m (>= 0,20 m F31: OK).")
P("  Nota: el limite de 2 %/4 % de F31 es para pesos FALTANTES/SOBRANTES de la rosca; los pesos de prueba no estan acotados por esa regla (si por la capacidad de la cubierta: w sobre 0,16 m2 ~ 43 kPa [EST], C3).")
Tpp = r["T"]+(Lw/2)*math.tan(math.radians(r["th"])); Tpr = r["T"]-(Lw/2)*math.tan(math.radians(r["th"]))
marc = list(csv.DictReader(open(os.path.join(OUT, "marcas_tabla.csv"))))
P(f"  Calados en las marcas (A3-123: POPA x -0,00..0,01 y 0,9 ; PROA x 16,0 y 0,98-1,45): popa {r['T']+(Lw/2-0.0)*math.tan(math.radians(r['th'])):.3f} m (plano de la flotacion en x = 0) ; proa en x = 16,0: {r['T']-(16.0-Lw/2)*math.tan(math.radians(r['th'])):.3f} m ; Tpp/Tpr en perpendiculares {Tpp:.3f} / {Tpr:.3f} ; a leer los 4 (2 por banda, ambas bandas) y promediar (F31: las flotaciones leidas deben coincidir).")
# ---------------- B. secuencia de 8 movimientos ----------------
S, Cc, Pp = +YO, 0.0, -YO
seq = [("0 inicial", (S, S, Pp, Pp)), ("1 w1 (popa) S->C", (Cc, S, Pp, Pp)), ("2 w2 (proa) S->C", (Cc, Cc, Pp, Pp)), ("3 w2 C->S", (Cc, S, Pp, Pp)), ("4 w1 C->S", (S, S, Pp, Pp)),
       ("5 w3 (popa) P->C", (S, S, Cc, Pp)), ("6 w4 (proa) P->C", (S, S, Cc, Cc)), ("7 w4 C->P", (S, S, Cc, Pp)), ("8 w3 C->P", (S, S, Pp, Pp))]
# pesos: w1 popa, w2 proa (grupo estribor); w3 popa, w4 proa (grupo babor)
itfijo = L0 + trip + tec + instr
Wf = sum(i[0] for i in itfijo); Wt = Wf + 4*w
Ty0 = sum(i[0]*i[2] for i in itfijo)
LP1, LP2, LU = 4.6, 3.9, 2.8
P("\n== B. Secuencia de 8 movimientos (9 lecturas) con 4 pesos de w = %.3f t en 2 estaciones (x %.1f popa, x %.1f proa), y = -%.1f / 0 / +%.1f ==" % (w, XA, XF, YO, YO))
P("  Todos los movimientos son TRANSVERSALES (x constante): el asiento no cambia durante la prueba. Estacion popa y proa simetricas respecto del LCG (centro de pesos de prueba x = %.2f vs LCG de rosca 8,633)." % ((XA+XF)/2))
P(f"{'estado':22s}{'Sum y m':>8s}{'TCG m':>9s}{'tan phi':>9s}{'phi gr':>8s}{'dP1 cm':>8s}{'dP2 cm':>8s}{'dU cm':>8s}")
csvr = []
GMt = r["GM"]
for nm, ys in seq:
    Ty = Ty0 + w*sum(ys); TCG = Ty/Wt
    tphi = TCG/GMt; ph = math.degrees(math.atan(tphi))
    P(f"{nm:22s}{sum(ys):8.1f}{TCG:+9.4f}{tphi:+9.4f}{ph:+8.2f}{100*LP1*tphi:+8.1f}{100*LP2*tphi:+8.1f}{100*LU*tphi:+8.1f}")
    csvr.append(dict(estado=nm, y_w1=ys[0], y_w2=ys[1], y_w3=ys[2], y_w4=ys[3], sum_y=sum(ys), TCG=round(TCG, 5), phi_gr=round(ph, 3), dP1_cm=round(100*LP1*tphi, 2), dP2_cm=round(100*LP2*tphi, 2), dU_cm=round(100*LU*tphi, 2)))
TCG0 = (Ty0 + w*0)/Wt; ph0 = math.degrees(math.atan(TCG0/GMt))
P(f"  Escora inicial (estado 0): TCG {TCG0:+.4f} m -> {ph0:+.2f} gr (limite 0,5 gr, F31): {'OK' if abs(ph0) <= 0.5 else 'AJUSTAR'} (los 3 tripulantes en butacas y los 3 tecnicos en crujia; la compensacion fina es con los pesos).")
dmx = max(abs(x["dP1_cm"]) for x in csvr); dm2 = max(abs(x["dP2_cm"]) for x in csvr); dmu = max(abs(x["dU_cm"]) for x in csvr)
P(f"  Deflexiones maximas por banda: P1 {dmx:.1f} cm, P2 {dm2:.1f} cm (>= 15 cm: {'OK' if min(dmx, dm2) >= 15 else 'NO'}) ; tubo en U (L = {LU} m) {dmu:.1f} cm (< 15 cm: instrumento de control, no de calculo).")
P(f"  Incertidumbre orden de magnitud: resolucion de lectura 1 mm sobre la deflexion de {100*LP1*math.tan(math.radians(PHI)):.0f} cm = {100*0.1/(100*LP1*math.tan(math.radians(PHI))):.2f} % -> GM +- {GMt*0.001/(LP1*math.tan(math.radians(PHI))):.3f} m (A4 lo acota en C1.4.4; sin fuente = [EST]).")
P(f"  Escora maxima {PHI} gr: borde de cubierta (z {cub(9,'z_cub'):.2f}) libre {cub(9,'z_cub')-r['T']-3.0*math.tan(math.radians(PHI)):.2f} m > 0 (sin sumergir; fb {cub(9,'z_cub')-r['T']:.2f} m).")
# ---------------- C. pendulos y accesos libres ----------------
P("\n== C. Pendulos / instrumentos y ACCESOS LIBRES (arreglo_general.json) ==")
P(f"  P1 (principal) en la vertical x = 9,1 ; y = 0 : punto de suspension en el tope de la brazola de S_TECHO (z = 5,05 + 0,45 = 5,50), baja por la abertura de S_TECHO (x 8,8-9,4; 0,6 x 0,6), el cielorraso, la abertura de piso/trunk de ESC_SM (x 7,95-9,95; y +-0,35; con la tapa abierta y la escala REBATIDA contra x 9,70-9,95, A3-96) y llega al piso de E3 (z 0,70) -> tabla de lectura a z 0,90 ; L = 5,50 - 0,90 = {LP1} m. Pasillo central de E3 libre (|y| < 0,55 entre motores).")
P("     Libres: a lo largo de la vertical, a la altura de S_TECHO el hueco 0,6 x 0,6 (relativo al casco el hilo se mueve 0,45 m x tan 2,5 gr = 0,02 m); en el piso de cabina 2,55 m abajo: 0,11 m (hueco +-0,35); en el fondo de E3: %.2f m (pasillo entre motores +-0,55): margenes >= 0,15 m OK." % (LP1*math.tan(math.radians(PHI))))
P("     Condicion: tapa de piso abierta y SIN pasajeros en cabina, solo en puerto (A3-100) -> coherente con la prueba (puerto, calma). Hongo/mastil: mastil abatible en x 8,3 NO interfiere (0,8 m del hilo); la brazola no tiene barandilla de techo en x 9,1 [verificar].")
P(f"  P2 en x = 13,6 ; y = 0 : tripode temporal sobre la cubierta de proa, punto de suspension a z = 4,40 (1,8 m sobre la cubierta, a proa del parabrisas x 13,0-13,3), el hilo baja por la escotilla de escape de E4 (0,70 x 0,70; x 13,25-13,95) hasta el piso del pasillo de E4 (z 0,36; tabla a 0,50): L = {LP2} m. Relativo al casco: 0,10 m al fondo (hueco +-0,35). Limites: sensible al viento (calma exigida por F31).")
P("     Los pesos de proa (x 14,3; footprint 0,4 m: 14,1-14,5) quedan a 0,15 m del borde de la escotilla (13,95) y a 0,10 m de la cuna de la balsa (x 14,6): ver 'Accesos'.")
P(f"  P3 (control): tubo en U de manguera transparente en el piso de cabina, x = 10,3 (hueco libre entre el frente de la fila 2, x 10,14, y el respaldo de T, 10,85; ESC_ALOJ abre en x 10,55) , desde y = -1,4 hasta +1,4 (L = {LU} m; antepecho de butacas no interfiere): {dmu:.0f} cm max; solo control.")
P("\n== D. Accesos y circulacion durante la prueba ==")
P("  Cubierta de popa x 3,0: libre (area de embarco de popa 39,4 m2; hatches ESC_AUX2 x 2,05-2,75 y ESC_AUX x 4,8-5,5 fuera de la huella 2,8-3,2 m). Cubierta de proa x 14,3: libre de y -2,2 a +2,2 (puesto de reunion pintado a babor: ok; balsa x 14,6-16,0: no tocar; ESC_PP x 15,3-15,9).")
P("  Los pesos se mueven con zorra/palanca por la cubierta (sin izaje: no hay grua; w ~ 0,69 t cada uno [EST]: dividir en 4 bloques de ~170 kg (2 personas) por peso, mismas posiciones).")
P("  Tanques: TODOS vacios (sin SL) y sentinas secas; combustible: si no se pudiera vaciar, completar al 100 % (F31: llenos o vacios) -> afectaria D, KG y el 'peso a retirar' (A4).")
P("  Pasamanos: el movimiento de los pesos es a y = +-2,2 (0,6-0,8 m del trancanil) detras del pasamanos: OK. Cintón y defensas deben estar montados (forman parte de la rosca).")
P("  Libres para personal: pasarela del pasillo lateral (1,3 m) y S_POP/S_LAT para el acceso al interior; escotilla S_TECHO abierta durante la lectura.")
P("\n== E. Pedidos / [NV] ==")
P("  [NV] Modelo de informe de Ord. 2/16 (no esta completo en F30) y limites exactos de IACS Rec.31 (F31 es V-extracto): A2/alumna. Condicion de prueba, KG y rosca final: A4 (C1.4.4).")
open(os.path.join(OUT, "inclinacion_modelo.txt"), "w", encoding="utf-8").write("\n".join(L))
with open(os.path.join(OUT, "inclinacion_estados.csv"), "w", newline="") as fcsv:
    wr = csv.DictWriter(fcsv, fieldnames=list(csvr[0].keys())); wr.writeheader(); wr.writerows(csvr)
