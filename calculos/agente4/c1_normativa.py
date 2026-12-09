"""C1.1.2 (A4-98): verificacion de si la lancha es 'embarcacion de gran velocidad' (HSC) por definicion, y tabla de criterios.
Definicion (F29 Ag.1 2.8 / HSC Code 1.4.30): HSC si V >= 3,7 * Vol^0,1667 [m/s], Vol = volumen de carena [m3] en la flotacion de diseno.
Reproducir: python3 -I c1_normativa.py  -> c1_salida/c1_normativa.txt"""
import os, sys, csv
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "c1_salida"); os.makedirs(OUT, exist_ok=True)
RHO = 1.025; KN = 0.514444
_R = {r["id"]: r for r in csv.DictReader(open(os.path.join(OUT, "c1_condiciones_resumen.csv")))}; W1, W2, W5, W7 = (float(_R[k]["W"]) for k in ("C1", "C2", "C5", "L0"))
L = []
def P(s=""): print(s); L.append(s)
P("[1] Definicion HSC: V >= 3,7 Vol^0,1667 (m/s). Volumen = Delta/rho (rho 1,025 t/m3)")
P(f"{'condicion':28s} {'Delta t':>8s} {'Vol m3':>7s} {'V_lim m/s':>9s} {'V_lim kn':>8s} {'V=21 kn m/s':>11s} {'V/Vlim':>7s} {'Vservicio':>9s}")
for nm, D in [("Plena carga", W1), ("Salida", W2), ("Llegada 10 %", W5), ("Rosca + 3 trip.", W7+0.255)]:
    vol = D/RHO; vl = 3.7*vol**(1/6)   # 0,1667 = 1/6
    P(f"{nm:28s} {D:8.2f} {vol:7.2f} {vl:9.2f} {vl/KN:8.2f} {21*KN:11.2f} {21*KN/vl:7.2f} {'HSC' if 21*KN >= vl else 'no HSC'}")
vol = W1/RHO; vl = 3.7*vol**0.1667
P(f"\nUmbral con exponente 0,1667 literal: {vl:.3f} m/s = {vl/KN:.2f} kn (a %.1f m3)" % vol + f". V de servicio 21 kn = {21*KN:.2f} m/s.")
P("Error del plan (lista_de_tareas.md, fila 'IMO HSC Code 2000'): dice 'umbral = 11,7 m/s (22,7 kn)': NO reproducible (3,7*32^(1/6) = 6,6 m/s = 12,8 kn). Con el umbral correcto la lancha ES HSC por definicion (21 kn = 1,64 veces el umbral).")
P("Velocidad en que deja de ser HSC: V < 6,60 m/s = 12,8 kn (en maniobra de embarco a 6-8 kn [EST A3] NO es HSC en esa condicion, pero la condicion de diseno es la de 21 kn).")
P("Sensibilidad: Vol 25-40 m3 -> umbral " + ", ".join(f"{3.7*v**(1/6):.2f} m/s ({3.7*v**(1/6)/KN:.1f} kn)" for v in (25, 32.1, 40)))
import math
G = 9.81
P("\n[2] Ordenes de magnitud para dimensionar la verificacion (NO son criterios; rotulados 'referencia / orden de magnitud')")
B, d, Lw = 6.00, float(_R['C1']['T']), 19.50; GM, KG, T = float(_R['C5']['GMc']), float(_R['C5']['KG']), float(_R['C5']['T'])   # C0 v14: d = T de C1; caso de menor GM (llegada 10 %, con asiento libre)
Bd = B/d; C = 0.373 + 0.023*Bd - 0.043*Lw/100; Tr = 2*C*B/math.sqrt(GM)
P(f"  B/d = {Bd:.2f} (IS 2.3.5 exige < 3,5) ; KG/d - 1 = {float(_R['C1']['KG'])/d-1:.2f} (exige -0,3..0,5) -> el criterio meteorologico del IS Code (tablas X1, X2, k, s) queda FUERA de su rango de validez (F34) -> no usar sus tablas; se usa la variante HSC (balance 15 gr, F35).")
P(f"  Periodo de rolido IS (F34, formula reconstruida del OCR; referencia): T = 2 C B / sqrt(GM) = {Tr:.2f} s con C = {C:.3f}, GM {GM} m (llegada). Rolido rapido: estabilidad excesiva, no insuficiente.")
fb = 2.45 - d
P(f"  Angulo de inmersion del borde de cubierta (geometrico simple, sin cuna ni asiento): atan(fb/(B/2)) = atan({fb:.3f}/{B/2:.2f}) = {math.degrees(math.atan(fb/(B/2))):.1f} gr -> 80 % = {0.8*math.degrees(math.atan(fb/(B/2))):.1f} gr (> 16 gr: manda el limite de 16 gr). Lo calcula el motor C1.3.1 con el casco real.")
for R in (3*Lw, 5*Lw):
    a = (21*0.514444)**2/R; ph = math.degrees(math.atan(a/G*(KG-T/2)/GM))
    P(f"  Escora de giro a 21 kn (circular estacionario, angulo chico, referencia): R = {R:.0f} m ({R/Lw:.0f} Lw): a = {a:.2f} m/s2, phi ~ atan(V2/(gR) (KG-T/2)/GM) = {ph:.1f} gr (criterio de giro del HSC/IS Parte B: NV, no se usa como exigencia)")
P("  Presion de viento: IS Code/Ord.1/16: 504 Pa (F29, F34). HSC Anexo 8 1.1: P = 500 (Vw/26)^2 (F35); con Vw = 13,8 m/s (limite superior de Beaufort 6 [escala Beaufort: conocimiento general, NV]) P = %.0f Pa. Se adopta 504 Pa (mas severo, fuente F29)." % (500*(13.8/26)**2))
open(os.path.join(OUT, "c1_normativa.txt"), "w", encoding="utf-8").write("\n".join(L))
