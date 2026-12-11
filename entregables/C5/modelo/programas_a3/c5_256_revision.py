# -*- coding: utf-8 -*-
"""A3-256: revision independiente de A4-253...259 (C5 v3.2). Solo base fisica; sin regresiones (R2 n/a). [EST]/[REF]."""
import math
out = []
def o(s=''): print(s); out.append(s)
# --- ventilacion E3
o('== (1) Ventilacion de E3 ==')
rho, cp, dT = 1.15, 1.006, 20.0
Pmax, eta_t = 551.0, 0.40          # kW eje por motor; rendimiento termico del diesel [EST]
for eta in (0.40, 0.42):
    Pf = 2 * Pmax / eta
    q = 0.03 * Pf                    # 3 % del calor de combustible como calor radiado/convectado a E3 [REF]
    Q = q / (rho * cp * dT)          # m3/s
    o(f'  eta_t {eta}: calor a E3 {q:.1f} kW -> Q {Q:.2f} m3/s = {Q*3600:.0f} m3/h (A4: 12 570)')
Q = 12570 / 3600
for Qx, n in ((Q, 'A4 12 570'), (12850 / 3600, 'A3 12 850')):
    o(f'  {n} m3/h: toma neta {Qx/4:.3f} m2 (4 m/s), salida neta {Qx/6:.3f} m2 (6 m/s)')
o('  Persiana 70 % libre [EST; ficha NV]:')
phi = 0.70
need_in_net, need_out_net = 12850 / 3600 / 4, 12850 / 3600 / 6
# toma
w, h = 0.95, 0.685
A = w * h
o(f'  TOMA adoptada {w} x {h} (z 3,55-{3.55+h:.3f}) = {A:.3f} m2 bruto c/u; total {2*A:.3f}; neto {2*A*phi:.3f} vs {need_in_net:.3f} (A3) / {Q/4:.3f} (A4): {"OK" if 2*A*phi >= need_in_net else "NO"}; v {Q/(2*A*phi):.2f} m/s')
# salida
y0, y1, z0, z1 = 0.50, 0.95, 3.55, 4.55
As = (y1 - y0) * (z1 - z0)
o(f'  SALIDA adoptada y {y0}-{y1} x z {z0}-{z1} = {As:.3f} m2 bruto c/u; total {2*As:.3f}; neto {2*As*phi:.3f} vs {need_out_net:.3f} (A3) / {Q/6:.3f} (A4): {"OK" if 2*As*phi >= need_out_net else "NO"}; v {Q/(2*As*phi):.2f} m/s')
o('  Con la salida anterior 0,95 x 0,35 = 0,33 c/u: neto %.3f -> v %.2f m/s (no cumple 6 m/s)' % (2*0.33*phi, Q/(2*0.33*phi)))
o('  Persiana 60 %%: toma neta con 1,30 bruto = %.3f vs %.3f -> NO (pedir ficha); salida 0,90 bruto = %.3f vs %.3f -> %s' % (1.3*0.6, Q/4, 0.9*0.6, Q/6, 'OK' if 0.9*0.6 >= Q/6 else 'NO'))
o('\n== (2) Cabe en la cara de popa de la casilla (x 7,50) y en los costados ==')
o('  Cara de popa, y de babor a estribor: ESC_TECHO_EXT babor y -1,475...-1,025 (centro -1,25, ancho 0,45); puerta de popa |y| <= 0,35 (ancho 0,70); salidas |y| 0,50-0,95.')
o(f'  Holgura salida-puerta {0.50-0.35:.3f} m; salida B-escala {1.025-0.95:.3f} m (con la salida anterior |y| 0,50-1,45 la de babor SOLAPABA 0,425 m con la escala: el aire caliente a 6 m/s da sobre quien sube)')
o(f'  Altura: z 3,55-4,55 = umbral 1,10 m / tope {4.55-2.45:.2f} m sobre cubierta (zd ~2,45); techo z 5,05: queda 0,50 m; deflector a 20 grados hacia arriba (no sobre la cubierta de embarco).')
o('  Tomas laterales y +-1,60, x 7,55-8,50, z 3,55-4,235: sin ventanas ni puertas laterales en x < 10,2 (S_LAT x 10,55); cielo de cabina z 4,95 > 4,235; sin interferencia con ESC_TECHO_EXT (mamparo de popa).')
o('  z_inf de ambas aberturas = 3,55 (sin cambio): K8 y K1-K9 no cambian (las salidas se acercan a crujia: margen igual o mejor).')
# --- bombas
o('\n== (3) Motobombas a 400 kPa ==')
Qb = 25 / 3600
for P in (380e3, 400e3):
    Ph = Qb * P
    o('  %d kPa: hidraulica %.2f kW; eje %s kW (eta 0,55/0,50/0,45); 7 kW x 0,95 = 6,65: reserva %s %%' % (P/1e3, Ph/1e3, '/'.join('%.2f' % (Ph/e/1e3) for e in (0.55, .5, .45)), '/'.join('%+.0f' % ((6.65/(Ph/e/1e3)-1)*100) for e in (0.55, .5, .45)) if False else '/'.join('%+.0f' % ((6.65/(Ph/e/1e3)-1)*100) for e in (0.55, .5, .45))))
o('  BA1+BA2 = 2 x 16 = 32 m3/h = %.0f %% de 48,2 m3/h; neto +%.1f m3/h; 60 s: %.2f m3 -> %.1f min' % (32/48.2*100, 48.2-32, 48.2/3600*60, 48.2/3600*60/32*60))
o('  Rotura DN100: 48,2 m3/h es dato de A4/A7 (no recalculado aqui); la cuenta aritmetica de A4-253 se reproduce.')
# --- pesos / TCG
o('\n== (4) TCG / GMc / banda ==')
o('  A3 (c5_245_k1k9.txt, BI2 en y 0,45-0,90, centro 0,675): C1 TCG -1,81 cm, GMc 2,914. A4: TCG -1,88 (con BI2 en y 0,525, ver c5_k1k9_v3: A4 conserva la posicion v2/1 de su propio motor), GMc 2,913; A7 -1,81 y 2,919.')
o('  Efecto de BI2 desplazada 0,15 m: 146 kg x 0,15 m / 34 400 kg = %.2f cm  = diferencia entre -1,88 y -1,81 (0,07 cm): coherente.' % (146*0.15/34400*100))
b = 1856.6
o('  Banda: +-30 %% de %.1f = +-%.0f; retiros -572: %+.0f ... %+.0f kg (A4-256: +728...+1 842: OK)' % (b, .3*b, 1284.6-.3*b, 1284.6+.3*b))
open('salida_c5/c5_256_revision.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
