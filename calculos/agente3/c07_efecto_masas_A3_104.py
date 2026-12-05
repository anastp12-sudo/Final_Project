"""A3-104 (propuesta): efecto de pasar COCINA y TOILETTE (y viveres) de la cabina a E4 BAJO CUBIERTA, con TAG a estribor y TAD al bolsillo de popa, sobre masas, centros, trimado, escora y KG.
Base = tabla v11 de A4 (A4-72, cierre_v11.txt, plena carga) + efecto v12 (A3-100/102, cierre_v12_A3.txt): Delta 34,578 + 0,014 t; LCG 8,220 -> 8,222 m; KG 1,874 -> 1,8746 m; TCG ~0; TPC 0,786 t/cm; MTC 0,907 t m/cm; GMt 2,78 m.
Modo SUMA de A4: la masa AGREGADA de solidos lleva margen 15 % en (x 8,78; z 1,75); las masas MOVIDAS no cambian el margen. Los liquidos (TAD/TAG) con las cifras de tanques_c04_A3.csv (convencion de A4: 0,8 m de largo, 0,9 < |y| < 1,8, util 98 %).
Valores [EST] de A3; A4 los reemplaza con los suyos (cierre_v11.py -> v13).  Reproducir: python3 c07_efecto_masas_A3_104.py  (salida: salida_c04/efecto_masas_A3-104.txt)"""
import os, math, csv, json
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'salida_c04')
W0, X0, Z0, Y0 = 34.578 + 0.014, 8.222, 1.8746, 0.0
TPC, MTC, GM, LW = 0.786, 0.907, 2.78, 19.5
TK = {r['tanque']: r for r in csv.DictReader(open(os.path.join(OUT, 'tanques_c04_A3.csv'), encoding='utf-8'))}
tad, tag = TK['AGUA_DULCE'], TK['AGUAS_GRISES']
# (id, m_v12 [t], x_v12, y_v12, z_v12,  m_v13, x_v13, y_v13, z_v13, es_agregado_solido)
F = [
 ('cocina (mesada, pileta, anafe, heladera 45 L, muebles)', 0.090, 7.95, 0.95, 3.40,   0.090, 13.20, 0.85, 0.95, False),
 ('toilette (inodoro, lavamanos, griferia)',               0.045, 7.95, -0.95, 3.35,  0.045, 13.20, -1.00, 0.80, False),
 ('viveres (estiba en alacenas de la cocina)',            0.050, 8.00, 0.0, 3.40,    0.050, 13.20, 0.85, 1.00, False),
 ('tabiques/puerta/solado/pedestal del toilette (nuevo)',  0.0, 13.2, -1.0, 0.8,      0.035, 13.20, -1.00, 0.80, True),
 ('campana + ventilador + ducto 150 + hongo (nuevo)',      0.0, 12.9, 0.95, 3.0,      0.020, 12.90, 0.95, 3.00, True),
 ('extractor WC + ducto 100 + hongo (nuevo)',              0.0, 12.9, -0.95, 3.0,     0.010, 12.90, -0.95, 3.00, True),
 ('revestimiento incombustible del anafe (nuevo)',         0.0, 13.6, 0.9, 1.5,       0.010, 13.60, 0.90, 1.50, True),
 ('bomba de aguas grises + valvulas antirretorno (nuevo)', 0.0, 12.0, 0.9, 0.5,       0.008, 12.00, 0.90, 0.50, True),
 ('TAD agua dulce 200 L (liquido 100 %)',                  0.200, 11.595, 1.256, 0.674, float(tad['masa98_t']), float(tad['LCG_m']), float(tad['TCG_m']), float(tad['VCG_m']), False),
 ('TAG aguas grises 100 L (liquido 100 %): babor -> ESTRIBOR', 0.100, 10.696, -1.175, 0.569, float(tag['masa98_t']), float(tag['LCG_m']), float(tag['TCG_m']), float(tag['VCG_m']), False),
]
dm = dMx = dMy = dMz = 0.0; out = ['A3-104: efecto de cocina y toilette BAJO CUBIERTA (E4) y de TAD/TAG sobre la tabla v11+v12 de A4 [masas EST]', 'id | m v12 x/y/z -> m v13 x/y/z']
for n, m0, x0, y0, z0, m1, x1, y1, z1, ag in F:
    k = 1.15 if ag else 1.0                      # margen 15 % (SUMA) sobre solidos agregados, en (8,78; 1,75)
    dm += m1 * k - m0
    dMx += m1 * x1 - m0 * x0 + (m1 * 0.15 * 8.78 if ag else 0.0)
    dMy += m1 * y1 - m0 * y0
    dMz += m1 * z1 - m0 * z0 + (m1 * 0.15 * 1.75 if ag else 0.0)
    out.append('%-62s %.3f (%.2f; %+.2f; %.2f) -> %.3f (%.2f; %+.2f; %.2f)%s' % (n, m0, x0, y0, z0, m1, x1, y1, z1, '  [+15 % margen]' if ag else ''))
W1 = W0 + dm; X1 = (W0 * X0 + dMx) / W1; Z1 = (W0 * Z0 + dMz) / W1; Y1 = dMy / W1
dT_cm = dm / TPC                                   # variacion de calado medio [cm]
d_trim_cm = (W1 * (X1 - X0) + dm * 0.0) / MTC       # el brazo LCG-LCB varia en (X1-X0) (LCB casi fijo con dT ~ 0,1 cm)
heel = math.degrees(math.atan2(Y1, GM - (Z1 - Z0)))
out += ['', 'Delta %.3f -> %.3f t (%+.3f t = %+.2f %%) ; LCG %.3f -> %.3f m (%+.3f m = %+.2f %% Lw) ; KG %.4f -> %.4f m (%+.4f m) ; GMt %.3f -> %.3f m' % (W0, W1, dm, 100 * dm / W0, X0, X1, X1 - X0, 100 * (X1 - X0) / LW, Z0, Z1, Z1 - Z0, GM, GM - (Z1 - Z0)),
        'calado medio %+.2f cm ; asiento estatico %+.1f cm hacia proa (brazo LCG-LCB %+.3f m: de %.3f a %.3f m, A4 v11: -0,174 m = -0,89 %% Lw -> %+.2f %% Lw ; |.| <= 1 %% Lw mejora)' % (dT_cm, d_trim_cm, X1 - X0, -0.174, -0.174 + (X1 - X0), 100 * (-0.174 + (X1 - X0)) / LW),
        'TCG %+.4f m (TAG de babor a estribor: +%.3f t m) -> escora %+.2f grados (estribor) con tanques llenos; compensable con la estiba (pañol/repuestos a babor) o trasvase de combustible (A4 decide).' % (Y1, dMy, heel),
        'Conclusion: |dDelta| %.2f %%, dLCG %+.3f m, dKG %.4f m, escora %.2f grados: no cambia potencia ni tanques de combustible; GMt +0,014 m; mejora levemente el trimado; A4 reemplaza las masas [EST].' % (100 * abs(dm) / W0, X1 - X0, Z1 - Z0, abs(heel))]
print('\n'.join(out))
open(os.path.join(OUT, 'efecto_masas_A3-104.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
