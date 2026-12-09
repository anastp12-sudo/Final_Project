# -*- coding: utf-8 -*-
"""C4 (A4, A4-209): frecuencia propia del mastil de luces (tubo Al, empotrado en z 5,05 con articulacion) con y sin riostras laterales.
Viga Euler-Bernoulli por elementos finitos (20 elementos), masa de punta, apoyo simple lateral opcional a z_r. Excitaciones a evitar (+-20 %): giro del eje, paso de pala.
Entradas: E 70 GPa (Al 6061/5083, A3-211), tubo D x t, L 4,20 m (z 5,05 -> 9,25), masa de punta 20 kg [EST A4-201], masa distribuida = tubo + 14 kg de faroles/brazos/cable repartidos en el tercio superior [EST].
Sin regresiones (R2 n/a). Resultado [EST +-30 %]: sirve para elegir entre opciones, no como valor de diseno fino."""
import numpy as np, math, os
from scipy.linalg import eigh
HERE = os.path.dirname(os.path.abspath(__file__)); out = []
def P(s=''): print(s); out.append(s)
E = 70e9; rho = 2700.0; Lm = 4.20
def modos(D, t, z_riostra=None, k_riostra=None, m_punta=20.0, n=40):
    d = D-2*t; I = math.pi/64*(D**4-d**4); A = math.pi/4*(D**2-d**2); h = Lm/n
    N = n+1; K = np.zeros((2*N, 2*N)); M = np.zeros((2*N, 2*N))
    ke = E*I/h**3*np.array([[12, 6*h, -12, 6*h], [6*h, 4*h*h, -6*h, 2*h*h], [-12, -6*h, 12, -6*h], [6*h, 2*h*h, -6*h, 4*h*h]])
    me = rho*A*h/420*np.array([[156, 22*h, 54, -13*h], [22*h, 4*h*h, 13*h, -3*h*h], [54, 13*h, 156, -22*h], [-13*h, -3*h*h, -22*h, 4*h*h]])
    for e in range(n):
        s = slice(2*e, 2*e+4); K[s, s] += ke; M[s, s] += me
    M[2*n, 2*n] += m_punta + 8.0       # punta + faroles gemelos y brazos [EST]
    M[2*int(0.8*n), 2*int(0.8*n)] += 6.0   # cable y herrajes en el tercio superior [EST]
    if z_riostra is not None:
        j = int(round(z_riostra/h)); kk = k_riostra if k_riostra else 1e12; K[2*j, 2*j] += kk   # riostras laterales: rigidez lateral kk [N/m]
    keep = list(range(2, 2*N))          # empotrado en la base (pie del mastil sobre la brazola de S_TECHO)
    w2, _ = eigh(K[np.ix_(keep, keep)], M[np.ix_(keep, keep)])
    return np.sqrt(w2[:3])/2/math.pi, I, A
P('== Frecuencias propias del mastil de luces [EST +-30 %] (viga FE; base empotrada, L 4,20 m, masa de punta 20+8 kg, 6 kg en 0,8 L) ==')
f_eje = 770/60.0; f_pala = 4*747/60.0
P(f'  excitaciones: giro del eje 747-770 rpm = {747/60:.1f}-{f_eje:.1f} Hz (ventana +-20 %: {0.8*747/60:.1f}-{1.2*f_eje:.1f} Hz) ; paso de pala (4 palas) {f_pala:.1f} Hz ; olas < 1 Hz ; impacto de slamming: banda ancha (respuesta transitoria amortiguada)')
for nm, D, t, zr, kr in (('Ø168,3x5 sin riostras (A4-201)', 0.1683, 0.005, None, None), ('Ø193,7x5 sin riostras', 0.1937, 0.005, None, None),
                         ('Ø168,3x5 + 2 riostras laterales a z 8,05 (k 5e6 N/m c/par)', 0.1683, 0.005, 3.0, 5e6),
                         ('Ø168,3x5 + 2 riostras a z 8,05 (k 2e6 N/m: cable/varilla corta)', 0.1683, 0.005, 3.0, 2e6),
                         ('Ø168,3x5 + 2 riostras a z 7,05 (k 5e6)', 0.1683, 0.005, 2.0, 5e6)):
    f, I, A = modos(D, t, zr, kr)
    m_tubo = rho*A*Lm
    P(f'  {nm:68s} f1 {f[0]:5.1f}  f2 {f[1]:5.1f} Hz  (tubo {m_tubo:4.1f} kg, I {I*1e8:.0f} cm4) ' + ('| f1 dentro de la ventana del eje: EVITAR' if 0.8*747/60 <= f[0] <= 1.2*f_eje or 0.8*747/60 <= f[1] <= 1.2*f_eje else '| fuera de la ventana del eje'))
P('  Lectura: sin riostras f1 = 4,0 (Ø168,3x5) / 4,9 Hz (Ø193,7x5), muy por debajo de la ventana del eje (10,0-15,4 Hz; relacion 2,5) y por encima de las olas. Con riostras laterales f1 salta a 8-16 Hz segun rigidez y altura de amarre y puede CAER DENTRO de la ventana del eje (k 2e6 N/m a z 8,05: 14,5 Hz): riostras = mayor incertidumbre (pretension, articulacion abatible).')
P('  Propuesta A4-209 (para C3): preferir SIN riostras con tubo Ø193,7x5 (f1 4,9 Hz, +4,5 kg: mastil +30 kg en total, [EST +-30 %]); si C3 prefiere riostras: amarre a z 7,05 con k >= 5e6 N/m (f1 8,1 Hz, fuera de la ventana) y f1 verificada por ensayo de golpe en la prueba de mar. La f1 es [EST +-30 %]: sirve para elegir la opcion, no es valor fino.')
open(os.path.join(HERE, 'c4_salida', 'c4_mastil_modos.txt'), 'w', encoding='utf-8').write('\n'.join(out))
