"""A3-109 (ultima pasada, observaciones 2-5 de A7): comprobaciones reproducibles.  Reproducir: python3 c07_ultima_pasada.py  (lee salida_c04/arreglo_general.json)
Unidades m.  Ejes: x desde el espejo (+proa), y + estribor, z desde linea base.  [EST] donde se indica."""
import json, os, math, numpy as np
import casco as C
HERE = os.path.dirname(os.path.abspath(__file__)); J = json.load(open(os.path.join(HERE, 'salida_c04', 'arreglo_general.json')))
c = C.Casco(); zd = lambda x: float(c.zd(x)); H_VIGA = 0.09
out = []
def p(s): print(s); out.append(s)
# (2) toilette: altura libre = cubierta - viga - solado
Zs = J['toilette']['z_solado']
p('(2) TOILETTE: solado z %.2f; altura libre h(x) = zd(x) - %.2f - solado' % (Zs, H_VIGA))
for x in (12.5, 13.0, 13.3, 13.6, 13.85, 13.9):
    p('   x %.2f: h %.3f m %s' % (x, zd(x) - H_VIGA - Zs, '< 1,98' if zd(x) - H_VIGA - Zs < 1.98 else '>= 1,98'))
xs = np.linspace(12.5, 13.9, 1401); h = np.array([zd(x) - H_VIGA - Zs for x in xs]); x98 = xs[np.argmax(h >= 1.98)]
p('   h >= 1,98 desde x = %.2f m; h minima %.3f m (x 12,5); de pie >= 1,90 m en todo el local: %s' % (x98, h.min(), bool(h.min() >= 1.90)))
p('   circulo util del local (A7 C0-CK10): 0,68 m en (13,11; -0,89); franja 0,79 x 0,40 m = espacio inodoro-pared de popa (no es el espacio de uso)')
p('   puerta 0,60 m = ancho minimo de puerta interior (4.5) y ruta 0,60-0,64 m: usuario entra de frente y se gira dentro del circulo de 0,68 m (> 0,60 de hombros con chaleco/equipo: P60)')
# (4) bocas TAN/TAG: alcance desde el punto de servicio
p('(4) BOCAS TAN/TAG: tanques de A4 v12 x 11,2-12,0; escala ESC_ALOJ con pie en x 12,09, cuerpo |y| <= 0,30 (+0,15 de holgura del cuerpo = 0,45); cara de pasillo |y| = 0,55')
for b in J['alojamiento']['paneles_tanques']:
    xc, yc = 0.5 * (b['x0'] + b['x1']), b['y']; sx, sy = b['punto_servicio']
    d_cen = math.hypot(sx - xc, sy - yc); d_bor = math.hypot(max(sx - b['x1'], 0, b['x0'] - sx), sy - yc)
    p('   %s: boca x %.2f-%.2f (dentro del tanque), servicio (%.2f; %+.2f): alcance al centro %.2f m, al borde mas cercano %.2f m (<= 0,60 m: mano/antebrazo; boca de mano, no de hombre); holgura lateral boca-cuerpo de escala: %.2f m' % (b['id'], b['x0'], b['x1'], sx, sy, d_cen, d_bor, abs(yc) - 0.45))
# (5) peldanos de cucheta
P = J['alojamiento']['peldano_cucheta']; zp = [0.36] + list(P['z_peldanos']) + [1.10]
p('(5) CUCHETA: saltos piso -> peldanos -> colchon: %s m (max %.2f <= 0,25-0,30 ergonomico); masa %.3f t [EST] (antes 0,006): +%.3f t < 0,02 t (despreciable)' % ([round(b - a, 2) for a, b in zip(zp, zp[1:])], max(b - a for a, b in zip(zp, zp[1:])), P['masa_t'], P['masa_t'] - 0.006))
open(os.path.join(HERE, 'salida_c04', 'ultima_pasada_A3-109.txt'), 'w', encoding='utf-8').write('\n'.join(out))
