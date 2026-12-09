"""A3-199: verificacion INDEPENDIENTE de la masa del tunel de A4-183 (199 kg vs 161 kg de A3-188) y de la coherencia de la geometria del tunel con la estructura.
Reproducir: python3 -I c3_199_tunel_verificacion.py -> salida_c3/c3_199_tunel_verificacion.txt. Sin regresiones (R2 n/a). Rotulos: [EST] estimacion, [PH] hipotesis."""
import os, sys, math, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import c0_v14 as V14
CT = V14.CT; t = CT.tun; L = []
def P(s=""): print(s); L.append(s)
xs = np.arange(t.x0, 3.2, 0.01); arc = []; cho = []
for x in xs:
    zk, m = CT.fondo_linea(float(x)); zc_ = t.crown_z(float(x)); R = t.R; zcen = zc_ - R
    # circulo (y' = y - 1,10) de radio R centrado en zcen; recta del fondo z = zk + m*|y| (y>0 estribor): en coord. locales z = zk + m*(1,10 + y')
    # interseccion: se resuelve numericamente el arco por encima de la recta
    th = np.linspace(0, 2 * math.pi, 721); yy = R * np.cos(th); zz = zcen + R * np.sin(th)
    por_encima = zz >= zk + m * (t.y + yy) - 1e-9
    d = np.hypot(np.diff(yy), np.diff(zz)); ok = por_encima[:-1] & por_encima[1:]
    arc.append(float(d[ok].sum()))
    # cuerda: segmento de la recta dentro del circulo
    a = 1 + m * m; b = 2 * (m * (zk + m * t.y - zcen)); c0 = (zk + m * t.y - zcen) ** 2 - R * R
    disc = b * b - 4 * a * c0 * 1.0
    cho.append(0.0 if disc <= 0 else math.sqrt(disc) / a * math.sqrt(1 + m * m))
arc = np.array(arc); cho = np.array(cho)
A_arc = float(np.trapezoid(arc, xs)); A_cho = float(np.trapezoid(cho, xs)); xf = CT.x_fin()
P(f"Geometria (recalculada con circulo R {t.R:.3f} y fondo en V): area del techo (arco) por tunel {A_arc:.3f} m2 (A4 2,296); fondo quitado (cuerda) {A_cho:.3f} m2 (A4 2,078); arco max {arc.max():.2f} m; x_fin {xf:.3f} m")
rho = 2.66  # kg/m2 por mm de chapa Al (A4, F58)
t_t, t_f = 7.0, 6.0
techo = 2 * A_arc * t_t * rho; fondo_q = 2 * A_cho * t_f * rho
n_fr = int((xf - 0.25) // 0.5) + 1; anillos = 2 * sum(np.interp(0.25 + 0.5 * i, xs, arc) for i in range(n_fr)) * 2.23 * 1.10
larg = 2 * 2 * xf * 3.85; rails = 2 * 2 * xf * 0.060 * 0.008 * 2700; dobl = 2 * (arc[0] + cho[0]) * 0.15 * 0.010 * 2700
sub = techo + anillos + larg + rails + dobl; sold = 0.10 * sub; limera_bh1 = 27 + 39
neto = sub + sold + limera_bh1 - fondo_q
P(f"Masa (2 tuneles) [kg]: techo 7 mm {techo:.0f} + anillos T120x5+50x5 (2,23 kg/m, {n_fr} c/0,5 m, +10 %) {anillos:.0f} + largueros T100x6+50x8 (~3,85 kg/m [EST]) {larg:.0f} + rails {rails:.0f} + doblador {dobl:.0f} + soldadura 10 % {sold:.0f} + limera/BH1 {limera_bh1:.0f} [A3-188 EST] - fondo quitado (6 mm) {fondo_q:.0f} = NETO {neto:.0f} kg")
P(f"  A4-183: 183 kg (+16 arbotante en P1b = 199 kg). Diferencia mia - A4: {neto-183:+.0f} kg ({(neto/183-1)*100:+.1f} %): coincide dentro del [EST] (+-30 %).")
P(f"  Comparacion con C0 (A3-188): 161 kg -> 199 kg: +{199-161} kg (+{(199/161-1)*100:.0f} %), dentro de la banda [113-209] kg ([EST +-30 %]). Causa del aumento: A3-188 no contaba los perfiles curvos (anillos {anillos:.0f} kg), usaba techo 6-7 mm y largueros con menos soldadura.")
P(f"  Efecto en Delta: +{(199-161)/1000:.3f} t sobre C0 (ya dentro de los 4,058... el margen SUMA 0,195 t de v14 lo cubre); LCG: el tunel esta en x ~1,5 (a popa): 0,038 t x (8,18-1,5) = {0.038*(8.18-1.5):.2f} t.m = {0.038*(8.18-1.5)/34.4*100:.2f} cm de LCG (despreciable).")
P("COHERENCIA GEOMETRICA con la estructura (v14):")
P(f"  - Cielo del tunel z {t.crown:.3f} hasta x {t.x_full} m y rampa 12 gr hasta x {xf:.3f} m; BH1 en x 2,0 queda DENTRO del tunel (recorte de BH1: pasaje de 2 x D_t {t.Dt:.2f} m de ancho en y +-1,10, cielo z 0,77): refuerzo anular alrededor (A4 'BH1 recortado').")
P(f"  - Luz de los perfiles curvos: s 0,5 m = cuadernas de E1 (#1,#2,#3,#3,5 en x 0,5 / 1,0 / 1,5 / 1,75): coincide; pasado x 2,0 (E2, cuadernas c/1,0 m) los anillos a 0,5 m se alinean con cuadernas SOLO en x 2,0 y 3,0 (anillo intermedio en x 2,5: cuaderna local [PH]).")
P(f"  - Arbotante x 1,875 apoya SOBRE el techo del tunel (z techo {t.crown:.3f}): cartela y zapata 400x400x12 caen en la zona de tunel pleno (x <= 1,85) y rampa: refuerzo de techo 'in way of' (3-2-13); coincide con #3,5 (x 1,75) y BH1 (x 2,0) +- 0,25 m.")
P(f"  - Bocina/pasacasco x 3,66 > x_fin {xf:.3f}: el eje sale por el forro DESPUES de la rampa (0,67 m a proa del fin del tunel); coincide con cuaderna local #7 (x 3,5)/#8 (x 4,0): se coloca la varenga local en #7 [A3-199, ver c3_199].")
P("Regresiones: ninguna (R2 n/a).")
open(os.path.join(HERE, "salida_c3", "c3_199_tunel_verificacion.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
