"""A3-157 (C2): eje de cola con F54 (IACS UR M68 reconstruida, [NV] verificar con el original), arbotante, apoyos y timon. Reemplaza el predimensionado de A3-151 (que equivalia a k = 1,0).
Reproducir: cd calculos/agente3 && python3 -I c2_154_eje_f54.py -> salida_c2/eje_f54_154.txt/.json. Entradas: salida_c2/soporte_ejes_timon_151.json (geometria), F53 (D16 MH 551 kW @1900; ZF 2050 A i 2,250/2,467), F54.
Formula (F54): d = F k [(P/n0) 560/(sigmaB+160)]^(1/3) [mm]; F 100 (todo eje portahelice y diesel); k 1,0 intermedio brida integral; 1,15 helice con chaveta/tramo cojinete de popa-sello; 1,26 helice con brida o cono sin chaveta; sigmaB tope 600 MPa (portahelice).
Regresiones: ninguna (R2 n/a). Valores [NV]: la formula esta reconstruida (F54), no leida del original."""
import os, json, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "salida_c2"); L = []
def P(s=""): print(s); L.append(s)
S = json.load(open(os.path.join(OUT, "soporte_ejes_timon_151.json")))
Pk = {"rating 2 (551 kW)": 551.0, "RC (516 kW)": 516.0}
P("=== (1) Diametro de eje, UR M68 (F54) [NV formula reconstruida] ===")
d_tab = {}
for pn, pk in Pk.items():
    for n in (770, 844, 851):
        for sB in (500, 600):
            base = 100 * ((pk / n) * 560 / (sB + 160)) ** (1 / 3)
            d_tab[(pn, n, sB)] = base
            P(" P %s n0 %d rpm sigmaB %d: d(k=1,00) %.1f | k 1,15 %.1f | k 1,22 %.1f | k 1,26 %.1f mm" % (pn, n, sB, base, 1.15 * base, 1.22 * base, 1.26 * base))
kmax = 1.26 * d_tab[("rating 2 (551 kW)", 770, 600)]; kmin = 1.15 * d_tab[("rating 2 (551 kW)", 844, 600)]
P(" Rango eje portahelice (sigmaB 600, 551 kW, n 770-844, k 1,15-1,26): %.1f - %.1f mm (F54: 90-98 mm con 851 rpm). sigmaB 500: hasta %.1f mm." % (kmin, kmax, 1.26 * d_tab[("rating 2 (551 kW)", 770, 500)]))
P(" ACTUALIZACION de A3-151/152: el 80 mm era k = 1,0 (intermedio). Propuesta: tramo portahelice (hub -> sello de casco, 3,25 m expuestos) d = 100 mm (redondeo sobre 98,8-101,8; cubre n 770 y 844); eje intermedio (sello -> reductor) d = 80 mm a 844 rpm (78,4 mm; 80,8 mm a 770 rpm: 85 mm si se queda i 2,467) [NV]. Se debe confirmar k (mapeo de columnas incierto) y el tipo de union hélice-eje (cono con chaveta k 1,15 / sin chaveta 1,26).")
T844 = 551e3 / (844 * 2 * math.pi / 60); T770 = 551e3 / (770 * 2 * math.pi / 60)
for d_, T_, n_ in ((0.100, T844, 844), (0.100, T770, 770), (0.080, T844, 844)):
    P("  par %.2f kN.m @%d rpm; d %.0f mm: tau nominal %.1f MPa (sin factores de concentracion)" % (T_ / 1e3, n_, d_ * 1e3, 16 * T_ / (math.pi * d_ ** 3) / 1e6))
P(" Tramo cojinete de popa-sello >= 2,5 d = %.2f m (F54): cumple con holgura (vano 2,5 m)." % (2.5 * 0.100))
# ---------------- apoyos y velocidad critica
E_, rho = 200e9, 7850.0
def nc(d, Ls):
    I = math.pi * d ** 4 / 64; m = rho * math.pi * d ** 2 / 4
    return (math.pi / Ls) ** 2 * math.sqrt(E_ * I / m) * 60 / (2 * math.pi)
u = (np.array([6.5, 1.10, 0.8688]) - np.array([1.30, 1.75, 0.152])); u /= np.linalg.norm(u)
s_exit = S["s_exit"]; d = 0.100
P("\n=== (2) Arbotante y apoyos (d = 100 mm) ===")
s_aft = 0.10 + 0.3 * 0.90; Lb = 4 * d; s_c = s_aft + Lb / 2
P(" Cojinete 4 d = %.2f m; cara de popa a 0,3 D de la maza (s %.2f) -> centro s %.2f m (x %.2f); voladizo hub-centro del cojinete %.2f m = %.1f d (A3-151 con 80 mm: 0,53 m = 6,6 d)" % (Lb, s_aft, s_c, 1.30 + s_c * u[0], s_c, s_c / d))
for nm, sc in (("arbotante nuevo (s %.2f)" % s_c, s_c), ("arbotante A3-151 (s 0,53)", 0.53), ("arbotante C0 (x 2,40, s 1,12)", 1.1189)):
    v = s_exit - sc
    P("  %-32s vano a pasacasco %.2f m = %.0f d; n_c (apoyada-apoyada, sin masas) %.0f rpm = %.2f n_op(844) / %.2f n_op(770); criterio 1,4 n_op [EST sin fuente]: %s" % (nm, v, v / d, nc(d, v), nc(d, v) / 844, nc(d, v) / 770, "cumple" if nc(d, v) >= 1.4 * 844 else "NO cumple"))
v2 = (s_exit - s_c) / 2
P("  Con 2.o apoyo (2 vanos %.2f m): n_c %.0f rpm = %.1f n_op. Con d 100 mm el vano de %.2f m ya da %.2f n_op (A3-151, d 80: %.2f n_op): el 2.o apoyo pasa de 'recomendado' a OPCIONAL (decide analisis de vibraciones de C3/clase, no esta en fuentes)." % (v2, nc(d, v2), nc(d, v2) / 844, s_exit - s_c, nc(d, s_exit - s_c) / 844, nc(0.080, 2.72) / 850))
mh = 55.0; Lv = s_c; I = math.pi * d ** 4 / 64; mp = rho * math.pi * d ** 2 / 4
fv = math.sqrt(3 * E_ * I / (Lv ** 3 * (mh + 0.236 * mp * Lv))) * 60 / (2 * math.pi)
P("  Voladizo helice (55 kg [EST]) con apoyo rigido: n_c %.0f rpm = %.1f n_op (cota alta)." % (fv, fv / 844))
P(" Arbotante: barrel OD 0,20 m [EST: eje 0,10 + ~0,05 de bronce/pared por lado], largo 0,40 m; brazo, espesor 0,15 y cuerda 0,45 m [EST]. Pasa de OD 0,15 (A3-151) a 0,20. Resistencia de apendices (A4-119 uso eje 0,10 m x 2,5 m): el tramo expuesto es 3,25 m (+30 % de la componente de ejes): orden de +0,2 kN sobre 2,0 kN de A4, menor que la holgura 12 % vs 6 % de apendices; A4 revisa.")
P("   Chaveta/cono, sello de casco, pasacasco x %.2f y %.2f: [NV, C3]." % tuple(S["exit"][:2]))
# ---------------- timon
LT = 19.5 * 0.98
P("\n=== (3) Timon (orden de magnitud; NO valor adoptado) ===")
P(" F54 (Wartsila, 'no hay reglamento'): 1,5 %% de L x T = %.2f m2 total (%.2f m2 por timon); F20: 'cerca de 1/30' (base no verificada) = 3,3 %% = %.2f m2 total (%.2f c/u); A3-151 (cuerda 0,40, envergadura 1,13 m) = %.2f m2 c/u = %.2f total = %.1f %% de L x T." % (0.015 * LT, 0.0075 * LT, LT / 30, LT / 60, 0.45, 0.90, 100 * 0.90 / LT))
P("  -> rango sin reglamento 1,5-3,3 %% (F54/F20) = 0,29-0,64 m2 total (0,14-0,32 c/u). El esquema de A3 (0,45 c/u) esta 40 %% sobre el limite alto: es COTA SUPERIOR de espacio, no area de diseno. Cuerda por timon para envergadura 1,13 m: %.2f m (1,5 %%), %.2f m (3,3 %%); AR %.1f / %.1f." % (0.0075 * LT / 1.13, LT / 60 / 1.13, 1.13 / (0.0075 * LT / 1.13), 1.13 / (LT / 60 / 1.13)))
P("  Propuesta: para el esquema A5 dibujar cuerda 0,30 m (0,34 m2 c/u = 3,5 %% total, +-: rotular 'orden de magnitud / sin fuente'); el area definitiva sale de requisito de maniobra (giro/IMO MSC.137) o ensayo, [NV] DNV A = (L T/100)(1+25 (B/L)^2) no verificada: con B/L 0,27 daria %.2f m2 total." % ((LT / 100) * (1 + 25 * (5.27 / 19.5) ** 2)))
json.dump(dict(d_port=0.100, d_int=0.080, s_c=s_c, Lb=Lb, x_c=float(1.30 + s_c * u[0]), cuerda_timon=0.30, d_rango=(kmin, kmax)), open(os.path.join(OUT, "eje_f54_154.json"), "w"), indent=1)
open(os.path.join(OUT, "eje_f54_154.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
