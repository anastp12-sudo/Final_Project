"""c08_variante_proa.py - A3-110: efecto en nuestro casco (solo lectura de casco.py, NO se modifica casco_params.json) de adoptar la proa de Ana:
semiangulo de entrada menor (cierre de proa del pantoque: p_c, s_f) y mayor astilla a proa (beta_pts). Delta fijo 34,673 t (se re-calcula T). Reproducir: python3 -I c08_variante_proa.py"""
import os, sys, copy, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import casco as C
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salida_c08')
D = 34.673; L = []
def P(s=''): print(s); L.append(s)
base = C.cargar_params()
def evalua(nom, **kw):
    p = copy.deepcopy(base)
    for k, v in kw.items(): setattr(p, k, v)
    c = C.Casco(p); T = c.calado_para_delta(D); h = c.hidrostaticas(T, 1.025, n=1601)
    xs = np.linspace(0.6 * p.Lw, p.Lw - 0.01, 200); y = np.nan_to_num(c.semimanga(xs, T))
    iE = np.degrees(np.arctan((y[0] - y[-1]) / (xs[-1] - xs[0])))
    xr = np.linspace(8, p.Lw + 1.5, 2000); xcs = xr[np.argmax(c.zc(xr) > T)]
    b = lambda f: float(c.beta(f * p.Lw))
    P(f"{nom:34s} T {T:.3f} LCB {h['LCB']:.3f} ({h['LCB_Lw']:.3f}Lw) KMt {h['KMt']:.3f} Awp {h['Awp']:.1f} S {h['S']:.1f} CP {h['CP']:.3f} iE {iE:5.1f} chine seco {xcs:5.2f} ({xcs / p.Lw:.2f}Lw) beta .75/.95 {b(.75):.0f}/{b(.95):.0f}")
    return c, h
P('Variantes de proa (Delta 34,673 t, mar 1,025; base = casco_params.json vigente)')
evalua('base (vigente)')
bC = ((0.0, 16.0), (0.25, 18.0), (0.50, 20.0), (0.75, 33.0), (0.95, 58.0), (1.04, 64.0))
evalua('A) p_c 1,6->1,3 (entrada mas fina)', p_c=1.3)
evalua('B) p_c 1,0 y s_f 0,30->0,25', p_c=1.0, s_f=0.25)
evalua('C) beta .75/.95 = 33/58', beta_pts=bC)
evalua('D) A + C', p_c=1.3, beta_pts=bC)
evalua('E) B + C', p_c=1.0, s_f=0.25, beta_pts=bC)
open(os.path.join(O, 'variante_proa_c08.txt'), 'w').write('\n'.join(L) + '\n')
