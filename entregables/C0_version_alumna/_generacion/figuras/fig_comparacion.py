"""c08_analisis.py - A3-110: analisis cuantitativo del casco de Ana vs el nuestro (Mercier-Savitsky F22, Fung F23, periodos propios heave/pitch, trim, GMt) + figura.
Requiere haber corrido c08_casco_ana.py (lee salida_c08/resumen_c08.json y envolvente_ana.npz). Reproducir: python3 -I c08_analisis.py"""
import os, sys, json, csv, numpy as np
sys.path.insert(0, '/home/claude/Final_Project/calculos/agente3')
import casco as C
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = '/home/claude/Final_Project/calculos/agente3'; O = os.path.join(H, 'salida_c08'); OUTD = os.path.join(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(O, 'resumen_c08.json'))); E = np.load(os.path.join(O, 'envolvente_ana.npz'))
XS, ZS, Y, ZK, YC, ZC, xa, T_a = E['XS'], E['ZS'], E['Y'], E['ZK'], E['YC'], E['ZC'], float(E['xa']), float(E['T'])
a, n = R['ana'], R['nuestro']; c = C.Casco(); Tn = n['T']
g = 9.80665; rho = 1.025; L = []
def P(s=''): print(s); L.append(s)
# --- Mercier-Savitsky (F22 Tabla 4), Fn_vol de servicio; mismos supuestos que c03_mercier_savitsky.py (RT/D indicativo, base D=100000 lb)
rows = {float(r['Fn']): {k: float(v) for k, v in r.items()} for r in csv.DictReader(open(os.path.join(H, '../../fuentes/F22_Tabla4_Mercier_Savitsky.csv')))}
def rt(Fn, X, Z, iE, W):
    ks = sorted(rows); lo = max(k for k in ks if k <= Fn + 1e-9); hi = min(k for k in ks if k >= Fn - 1e-9)
    t = 0 if hi == lo else (Fn - lo) / (hi - lo); U = np.sqrt(2 * iE); out = []
    for k in (lo, hi):
        r = rows[k]
        out.append(r['A1'] + r['A2'] * X + r['A4'] * U + r['A5'] * W + r['A6'] * X * Z + r['A7'] * X * U + r['A8'] * X * W + r['A9'] * Z * U + r['A10'] * Z * W + r['A15'] * W ** 2 + r['A18'] * X * W ** 2 + r['A19'] * Z * X ** 2 + r['A24'] * U * W ** 2 + r['A27'] * W * U ** 2)
    return out[0] * (1 - t) + out[1] * t
def ms(V, Lw, B, iE_deg, W):
    Fnv = 21 * 0.514444 / np.sqrt(g * V ** (1 / 3)); X = V ** (1 / 3) / Lw; Z = V / B ** 3
    iE = np.radians(iE_deg); return Fnv, X, Z, rt(Fnv, X, Z, iE_deg, W)   # c03 usa iE en grados (ver nota)
# c03 pasa iE en grados al polinomio (U=sqrt(2 iE) con iE en grados: unidades de la tabla de Mercier). Se replica igual.
Wa = a['A_espejo'] / a['Am_max']
Wn = c.area_sumergida(0.05, Tn)['area'] / max(c.area_sumergida(x, Tn)['area'] for x in np.linspace(0.05, c.p.Lw, 79))
P('== A3-110 Resistencia indicativa Mercier-Savitsky (F22, Fn_vol %.2f) ==' % (21 * 0.514444 / np.sqrt(g * a['V'] ** (1 / 3))))
res = {}
for nom, V, Lw, B, iEs, W, D in (('Ana', a['V'], a['Lwl'], a['bwl'], R['iE_ana'], Wa, a['Delta']), ('nuestro', n['V'], n['Lwl'], n['bwl'], R['iE_nos'], Wn, n['Delta'])):
    for lab, iE in zip(('secante', 'tangente'), iEs):
        Fnv, X, Z, r = ms(V, Lw, B, iE, W); res[(nom, lab)] = r
        P(f'  {nom:8s} iE {lab:8s} {iE:5.1f} deg  X={X:.4f} Z={Z:.4f} W={W:.3f}  RT/D={r:.4f}  R={r * D * g:.1f} kN (D {D:.2f} t)')
P(f"  Cociente R_Ana/R_nuestro (secante) = {res[('Ana', 'secante')] / res[('nuestro', 'secante')]:.3f}; (tangente) = {res[('Ana', 'tangente')] / res[('nuestro', 'tangente')]:.3f}   [orden de magnitud, +-30 %: F22 base 100000 lb]")
# --- Fung / NPL: parametros
P('== Parametros vs Fung F23 / NPL F20 / Art. 4808 F21 ==')
P(f"  Ana: L/B(flot) {a['Lwl'] / a['bwl']:.2f}; B/T {a['bwl'] / a['T']:.2f}; CB {a['CB']:.3f}; CP {a['CP']:.3f}; LCB {a['LCB_Lw'] * 100:.1f} % Lw desde Ppp ({(a['LCB_Lw'] - 0.5) * 100:+.1f} % Lw de Lw/2); A_T/A_X {Wa:.2f}; semiangulo entrada {R['iE_ana'][0]:.1f} deg")
P(f"  Nuestro: L/B {n['Lwl'] / n['bwl']:.2f}; B/T {n['bwl'] / n['T']:.2f}; CB {n['CB']:.3f}; CP {n['CP']:.3f}; LCB {n['LCB_Lw'] * 100:.1f} %; A_T/A_X {Wn:.2f}; entrada {R['iE_nos'][0]:.1f} deg")
P('  Fung (F23 L/B 5,00-7,23, CB 0,33-0,51, CP 0,61-0,70, LCB ~4 % a popa, A_T/A_X 0,29): Ana L/B 5,14 ENTRA en rango de L/B (nuestro 3,69 fuera); CB 0,385 dentro; CP 0,70 en el limite; A_T/A_X 0,60 (alto, como el nuestro).')
P('  NPL (F20, L/B 3,33-7,5, semiangulo entrada del parente 11 deg, astilla 12 deg en espejo): Ana 12,6 deg y 10 deg en espejo -> mas cercana al parente NPL que la nuestra (15,5 deg y 16 deg).')
# --- trim y estabilidad con los centros de A4 v12
LCG, KG, Dl = 8.257, 1.860, 34.673
tr = lambda h: (h['LCB'] - LCG) * Dl / (h['MTC'] if 'MTC' in h else 1) 
asA = (a['LCB'] - LCG) * Dl / a['MTC']; asN = (n['LCB'] - LCG) * Dl / n['MTC']
P('== Trim y GMt con los centros de A4 v12 (LCG 8,257 m desde Ppp, KG 1,860 m, Delta 34,673 t; informativo, sin superficie libre) ==')
P(f"  Asiento por LCB-LCG (+ = popa): Ana {asA:+.1f} cm (LCB {a['LCB']:.2f}); nuestro {asN:+.1f} cm (LCB {n['LCB']:.2f}). Ojo: LCB de Ana medido desde SU Ppp con Lw {a['Lwl']:.2f} m.")
P(f"  GMt = KMt - KG: Ana {a['KMt'] - KG:.2f} m (KMt {a['KMt']:.2f}); nuestro {n['KMt'] - KG:.2f} m (KMt {n['KMt']:.2f}).  Con 8 practicos de pie en banda + viento, GMt < 1 m exige verificar el criterio 4-17 / HSC de escora (C1)")
# --- periodos naturales (estrips con masa agregada de semicirculo, orden de magnitud)
def pers(Lw, x, yb, Awp, V, IL, LCF, LCGx, D):
    m = D * 1000; a33 = np.trapezoid(rho * 1000 * np.pi / 2 * yb ** 2, x)
    Tz = 2 * np.pi * np.sqrt((m + a33) / (rho * 1000 * g * Awp))
    xg = LCGx; a55 = np.trapezoid(rho * 1000 * np.pi / 2 * yb ** 2 * (x - xg) ** 2, x); k = 0.25 * Lw
    Tt = 2 * np.pi * np.sqrt((m * k ** 2 + a55) / (rho * 1000 * g * IL))
    return Tz, Tt, a33 / m
xa_ = a['x']; ya_ = np.array(a['Yw']) if a['Yw'] is not None else None
E2 = np.load(os.path.join(O, 'envolvente_ana.npz')); jT = int(round(T_a / 0.005))
m = (XS >= xa) & (XS <= a['x_ppr'] + xa)
xA = XS[m] - xa; yA = Y[m, jT]
xN = np.linspace(0.001, n['Lwl'] - 0.01, 600); yN = np.nan_to_num(c.semimanga(xN, Tn))
rA = pers(a['Lwl'], xA, yA, a['Awp'], a['V'], a['IL'] if 'IL' in a and a['IL'] else a['BMl'] * a['V'], a['LCF'], LCG, a['Delta'])
rN = pers(n['Lwl'], xN, yN, n['Awp'], n['V'], n['IL'], n['LCF'], LCG, n['Delta'])
P('== Periodos naturales de heave y cabeceo (masa agregada de semicirculo por estrips; orden de magnitud +-20 %) ==')
P(f"  Ana: Tz {rA[0]:.2f} s, Tcabeceo {rA[1]:.2f} s (a33/m {rA[2]:.2f}); nuestro: Tz {rN[0]:.2f} s, Tcabeceo {rN[1]:.2f} s (a33/m {rN[2]:.2f})")
lam = 1.5 * a['Lwl']; Te = lambda Lw, V: 1 / (np.sqrt(g / (2 * np.pi * lam)) + V * 0.514444 / lam)
P(f"  Periodo de encuentro olas de proa lambda=1,5 Lw a 21 kn: {1 / (np.sqrt(g / (2 * np.pi * lam)) + 21 * 0.514444 / lam):.2f} s (Ana, lambda {lam:.1f} m)")
# --- fraccion de Awp a proa (amortiguamiento de cabeceo) y distribucion
def frac(x, y, Lw, f0): mm = x >= f0 * Lw; return np.trapezoid(y[mm], x[mm]) / np.trapezoid(y, x)
P(f"  Fraccion de Awp a proa de 0,75 Lw: Ana {frac(xA, yA, a['Lwl'], 0.75):.3f}; nuestro {frac(xN, yN, n['Lwl'], 0.75):.3f}; a proa de 0,5 Lw: Ana {frac(xA, yA, a['Lwl'], 0.5):.3f}; nuestro {frac(xN, yN, n['Lwl'], 0.5):.3f}")
open('/tmp/analisis_c08_tmp.txt', 'w').write('\n'.join(L) + '\n')
# --- figura
fig, ax = plt.subplots(3, 1, figsize=(13, 14))
x = np.linspace(0, 21, 400)
ax[0].plot(XS - xa, ZK, 'r', label='Partida quilla'); ax[0].plot(XS - xa, ZC, 'r--', label='Partida pantoque'); ax[0].axhline(T_a, color='r', ls=':', lw=.8)
ax[0].plot(x, [float(c.zk(v)) if v < 21 else np.nan for v in x], 'b', label='Proyecto quilla'); ax[0].plot(x, c.zc(x), 'b--', label='Proyecto pantoque'); ax[0].axhline(Tn, color='b', ls=':', lw=.8)
ax[0].set_title('Perfil: quilla y pantoque (linea base, T de diseno punteada)'); ax[0].legend(); ax[0].grid(); ax[0].set_ylim(0, 3.2); ax[0].set_aspect('equal')
ax[1].plot(XS - xa, YC, 'r--', label='Partida pantoque'); ax[1].plot(XS - xa, Y[:, -6], 'r', label='Partida trancanil')
ax[1].plot(x, c.hc(x), 'b--', label='Proyecto pantoque'); ax[1].plot(x, c.hd(x), 'b', label='Proyecto trancanil'); ax[1].plot(xA, yA, 'r:', label='Partida flotacion'); ax[1].plot(xN, yN, 'b:', label='Proyecto flotacion')
ax[1].set_title('Planta (semimanga)'); ax[1].legend(ncol=3); ax[1].grid(); ax[1].set_aspect('equal')
for xr, col in ((0.1, 'tab:green'), (0.5, 'k'), (0.9, 'tab:orange')):
    i = int(round((xr * a['Lwl'] + xa - XS[0]) / 0.025)); ax[2].plot(Y[i], ZS, color=col, label=f'Partida x/Lw {xr}')
    xx = xr * c.p.Lw; zz = np.linspace(float(c.zk(xx)), float(c.zd(xx)), 50); ax[2].plot([float(c.semimanga(xx, q)[0]) for q in zz], zz, color=col, ls='--', label=f'Proyecto x/Lw {xr}')
ax[2].set_title('Cuadernas (semimanga; continua casco de partida, trazos casco del proyecto)'); ax[2].legend(ncol=3, fontsize=7); ax[2].grid(); ax[2].set_aspect('equal')
plt.tight_layout(); plt.savefig(os.path.join(OUTD, 'comparacion_cascos_c08.png'), dpi=90)
