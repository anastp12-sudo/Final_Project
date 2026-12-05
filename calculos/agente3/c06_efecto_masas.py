"""A3-96: efecto en LCG/KG/desplazamiento de los cambios de circulacion v11 (masas [EST]; A4 las reemplaza por las suyas).
Unidades: t, m.  Delta y LCG base = arreglo v10 vigente (A4/A3: Delta 32,78 t, LCG 8,19 m, KG 1,87 m, c04_arreglo.py).
Cada fila: id, masa movida o agregada [t], x_v10, x_v11, z (para KG).  Signo: delta_M = m_nueva*x_nueva - m_vieja*x_vieja."""
D0, X0, Z0 = 34.489, 8.211, 1.871     # A3-100 (A4-73b): base = v10 corregido de A4 (caja motor +0,08 m; antes v8 32,78 / 8,19 / 1,87)
# id, m_v10, x_v10, m_v11, x_v11, z, nota
F = [
 ('mastil+radar+antenas', 0.080, 8.70, 0.080, 8.30, 5.20, 'AJ mastil -0,40 m [EST 80 kg]'),
 ('tableros TAB', 0.150, 2.75, 0.150, 3.045, 1.35, 'x 2,30-3,20 -> 2,64-3,45 (A3-100: fondo 0,81 m) [EST 150 kg]'),
 ('botellas CO2', 0.200, 3.00, 0.200, 3.10, 1.40, 'x +0,10 [EST 200 kg]'),
 ('ESC_AUX (escala+tapa)', 0.005, 4.35, 0.005, 5.30, 1.7, 'A3-41 ESC_AUX_70'),
 ('ESC_ALOJ (escalera+trunk+tapa)', 0.045, 11.20, 0.045, 11.35, 1.75, 'NUEVOS: +0,15 m'),
 ('ESC_SM rebatible (herrajes de abatimiento)', 0.000, 9.00, 0.010, 9.80, 2.2, 'bisagra + traba [EST 10 kg]'),
 ('ESC_POP', 0.010, 1.30, 0.010, 1.20, 2.0, '-0,10 m'),
 ('butacas P1-P4 (fila 1) + 4 practicos', 4*(0.025+0.090), 8.80, 4*(0.025+0.090), 8.70, 3.70, '-0,10 m (practicos 90 kg c/u)'),
 ('cocina (heladera 60->45 L)', 0.095, 7.95, 0.090, 7.90, 3.40, 'cocina en L; -5 kg'),
 ('toilette', 0.045, 7.95, 0.045, 7.90, 3.35, 'tabique/inodoro movidos <= 0,07 m'),
 ('TAN 120 L', 0.120, 10.75, 0.120, 11.775, 0.70, 'intercambio TAN<->TAG (liquidos al 100 %)'),
 ('TAG 100 L', 0.100, 11.70, 0.100, 10.75, 0.70, 'intercambio TAN<->TAG'),
 ('panol E5 (modulos laterales)', 0.300, 16.00, 0.300, 16.10, 1.40, 'centro del modulo babor +0,3 m; 1/3 de la masa [EST 300 kg]'),
 ('ESC_CAD (escotilla caja de cadenas)', 0.000, 18.65, 0.020, 18.65, 2.55, 'nuevo [EST]'),
 ('techo +0,30 m a popa', 0.000, 7.65, 0.020, 7.65, 5.05, 'nuevo [EST]'),
 ('peldanos abatibles de cucheta (2)', 0.000, 12.10, 0.012, 12.10, 0.95, 'nuevo [EST]'),
 ('asidero de cielorraso y asas', 0.000, 9.50, 0.020, 9.50, 4.60, 'propuesta [EST]'),
 ('asas + estribos exteriores de ventanas de escape (A3-100, CI14)', 0.000, 11.80, 0.012, 11.80, 3.40, 'nuevo [EST 2 x 6 kg]'),
]
dm = sum(f[3] - f[1] for f in F); dMx = sum(f[3] * f[4] - f[1] * f[2] for f in F); dMz = sum(f[3] * f[5] - f[1] * f[5] for f in F)
D1 = D0 + dm; X1 = (D0 * X0 + dMx) / D1; Z1 = (D0 * Z0 + dMz) / D1
out = ['A3-96: efecto de los cambios de circulacion v11 [masas EST]', 'id | m_v10 | x_v10 | m_v11 | x_v11 | z']
for f in F: out.append('%-42s %.3f %6.2f -> %.3f %6.2f  z %.2f  %s' % (f[0], f[1], f[2], f[3], f[4], f[5], f[6]))
out += ['Delta masa = %+.3f t (%.2f %% de %.2f t; absorbida por el margen de diseno de A4)' % (dm, 100 * dm / D0, D0),
        'Delta(M x) = %+.3f t m -> LCG %.3f -> %.3f m (%+.3f m, %+.2f %% Lw)' % (dMx, X0, X1, X1 - X0, 100 * (X1 - X0) / 19.5),
        'KG %.3f -> %.3f m (%+.4f m)' % (Z0, Z1, Z1 - Z0)]
print('\n'.join(out))
import os
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salida_c04', 'efecto_masas_circulacion_A3-96.txt'), 'w', encoding='utf-8').write('\n'.join(out))
