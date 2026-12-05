"""A3-100: efecto de los cambios finales v12 (respuesta a A7 y A4-73) sobre masas/centros respecto de la tabla v11 de A4 (A4-72).
Cambios: (a) TAB cara de proa 3,54 -> 3,45 m (centro -0,045 m; 150 kg [EST]); (b) TAN 0,85 m de largo en x 11,35-12,20 (A4: 11,2-12,0 -> centro 11,60 -> 11,775 m; 118 L utiles ~ 0,118 t);
(c) asas + estribos exteriores de las ventanas de escape (+0,012 t [EST], x 11,8, z 3,40 m); (d) abertura de ESC_ALOJ +0,05 m (tapa +0,0005 t: despreciable, no se cuenta).
Base v11 (A4-72, cierre_v11.txt): Delta 34,578 t, LCG 8,220 m, KG 1,874 m, T 0,970 m, GMt 2,779 m, TPC 0,786 t/cm. Los solidos se cuentan con el margen de diseno 15 % (modo SUMA de A4).
Reproducir: python3 c06_cierre_v12.py   (salida: salida_c04/cierre_v12_A3.txt)"""
import os
W0, X0, Z0, T0, GM0, TPC, Lw = 34.578, 8.220, 1.874, 0.970, 2.779, 0.786, 19.5
F = [  # id, masa_nueva_t, x_v11, x_v12, z, margen
 ('TAB (tableros)', 0.150, 3.090, 3.045, 1.35, 1.15),
 ('TAN (liquido, 118 L)', 0.118, 11.600, 11.775, 0.62, 1.00),
 ('asas+estribos ventanas (nuevo)', 0.012, 11.800, 11.800, 3.40, 1.15),
]
dm = dMx = dMz = 0.0; out = ['A3-100: efecto v12 vs v11 de A4 (A4-72)', 'id | masa | x v11 -> v12 | z']
for n, m, x1, x2, z, k in F:
    nuevo = (n.startswith('asas'))
    dm_i = m * k if nuevo else 0.0
    dMx_i = (m * k * x2 - (0.0 if nuevo else m * k * x1)); dMz_i = (m * k * z - (0.0 if nuevo else m * k * z))
    dm += dm_i; dMx += dMx_i; dMz += dMz_i
    out.append('%-34s %.3f t  %.3f -> %.3f  z %.2f  (dM_x %+.4f t m)' % (n, m, x1, x2, z, dMx_i))
W1 = W0 + dm; X1 = (W0 * X0 + dMx) / W1; Z1 = (W0 * Z0 + dMz) / W1
dT = dm / (TPC * 100)
out += ['dDelta = %+.4f t (%.3f %% de %.3f t) ; LCG %.3f -> %.3f m (%+.4f m = %+.3f %% Lw) ; KG %.4f -> %.4f m (%+.5f m) ; dT = %+.5f m ; dGMt = %+.5f m' % (dm, 100 * dm / W0, W0, X0, X1, X1 - X0, 100 * (X1 - X0) / Lw, Z0, Z1, Z1 - Z0, dT, -(Z1 - Z0)),
        'Conclusion: variaciones < 0,04 % de Delta, < 0,03 %Lw en LCG, < 0,001 m en KG y T: sin efecto en potencia, tanques ni estabilidad; A4 las incorpora en C3 (lista: TAB centro -0,045 m; TAN x 11,35-12,20 largo 0,85 m; +0,012 t ventanas).']
print('\n'.join(out))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salida_c04', 'cierre_v12_A3.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
