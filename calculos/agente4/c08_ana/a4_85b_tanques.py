"""A4-89: efecto de la V profunda a proa en la zona de tanques de combustible (x 10,3-12,2) y pañol (x>16): altura del pantoque sobre la quilla y semimanga."""
import os, sys, copy
H = os.path.dirname(os.path.abspath(__file__)); A3 = os.path.join(os.path.dirname(os.path.dirname(H)), 'agente3'); sys.path.insert(0, A3)
import casco as C, numpy as np
b0 = C.cargar_params()
bC = ((0.0, 16.0), (0.25, 18.0), (0.50, 20.0), (0.75, 33.0), (0.95, 58.0), (1.04, 64.0))
L = []
for nm, kw in (('base', {}), ('A', dict(p_c=1.3)), ('C', dict(beta_pts=bC)), ('D', dict(p_c=1.3, beta_pts=bC))):
    p = copy.deepcopy(b0)
    for k, v in kw.items(): setattr(p, k, v)
    c = C.Casco(p); T = c.calado_para_delta(34.673)
    L.append(nm + ' T %.3f' % T)
    for x in (10.3, 11.1, 12.2, 14.0, 16.0, 18.0):
        L.append(f"   x {x:5.1f}  semimanga(z=T) {float(np.ravel(c.semimanga(np.array([x]), T))[0]):.3f}  quilla zk {float(c.zk(x)):.3f}  pantoque zc {float(c.zc(x)):.3f}  beta {float(c.beta(x)):.1f}")
print('\n'.join(L)); open(os.path.join(H, 'salida_a4_89.txt'), 'w').write('\n'.join(L) + '\n')
