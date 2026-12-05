"""R-08 (revision C0): estudio de coeficientes de fineza y LCB.  Agente 3.  SI: m, t, kn.
(1) objetivos iniciales (A3-08/A3-11) vs resultado de la forma (hidrostaticas salida_c03); (2) rangos de referencia [EST/NV]
y verificados; (3) cotas geometricas (CM de seccion en V con pantoque en flotacion); (4) efecto del LCG/LCB en resistencia
y trimado con Savitsky (codigo de Agente 4, importado sin editar)."""
import os, sys, csv
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from dataclasses import replace
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, '..', 'agente4'); sys.path.insert(0, A4)
from params import OPCION_B_21M
import potencia
g = 9.80665; V = 21 * 0.514444
# ---- resultado de la forma (salida_c03/resumen_c03.txt, T = 0,98 m, rho 1,025)
Vol, Lw, bwl, T, Am, Awp, KB = 34.0331, 19.5, 5.2891, 0.98, 2.4564, 77.5867, 0.6908
CB, CM = Vol / (Lw * bwl * T), Am / (bwl * T); CP = CB / CM; CWP = Awp / (Lw * bwl)
LCB = 8.385; LCBf = LCB / Lw
print(f"CB {CB:.3f}  CM {CM:.3f}  CP {CP:.3f}  CWP {CWP:.3f}  LCB {LCB} m = {LCBf:.3f} Lw desde espejo = {100*(LCBf-0.5):+.1f} % Lw desde sec. media")
print(f"Lw/bwl {Lw/bwl:.2f}  bwl/T {bwl/T:.2f}  KB/T {KB/T:.3f}  Lw/V^(1/3) {Lw/Vol**(1/3):.2f}  Fn_L {V/np.sqrt(g*Lw):.2f}  Fn_vol {V/np.sqrt(g*Vol**(1/3)):.2f}")
# ---- cota geometrica de CM para seccion en V con pantoque (b) y astilla beta:  rise = (b/2) tan(beta)
for beta in (16, 20, 25):
    rise = bwl / 2 * np.tan(np.radians(beta))
    cm = 0.5 if rise >= T else 1 - rise / (2 * T)   # rise>=T: triangulo (CM=0,5) ; rise<T: pantoque sumergido, caja + triangulo
    # triangulo de altura 'rise' bajo la flotacion + rectangulo T-rise : Am = b*(T-rise) + b*rise/2
    cm_g = 0.5 if rise >= T else (bwl * (T - rise) + bwl * rise / 2) / (bwl * T)
    print(f"  beta {beta} gr: rise {rise:.2f} m vs T {T} -> CM(V puro, pantoque {'fuera' if rise>=T else 'sumergido'}) = {0.5 if rise>=T else cm_g:.3f}")
# triangulo con pantoque justo en flotacion: area = b*T/2 -> CM = 0,5 solo si rise = T (beta = atan(2T/b))
print(f"  beta con pantoque justo en flotacion: {np.degrees(np.arctan(2*T/bwl)):.1f} gr -> CM = 0,50 (la seccion maestra real, con 20 gr y flare, da {CM:.3f})")
# ---- tabla objetivos vs resultado vs rangos
# rango: (lo, hi, etiqueta de fuente)
ref = [
 ('CB (casco, T de trazado)', 0.36, CB, (0.30, 0.45), '[EST] semiplaneantes pantoque duro; sin tabla verificada'),
 ('CP', 0.68, CP, (0.62, 0.75), '[EST] Larsson-Eliasson/Compton (NV)'),
 ('CM', 0.53, CM, (0.45, 0.65), '[EST]; CM<=~0,5 con V y pantoque cerca de la flotacion (cota calculada)'),
 ('CWP', 0.78, CWP, (0.75, 0.85), '[EST] popa de espejo ancha (NV)'),
 ('LCB (% Lw desde espejo)', 42.0, 100 * LCBf, (38, 46), '[EST] Savitsky/Blount: LCG 0,40-0,45 L (NV); Lk<Lw exige <= ~0,40-0,42'),
 ('Lw/b', None, Lw / bwl, (3.0, 5.0), 'V: Ord. 4.3.1.3'),
 ('b/T (flotacion)', None, bwl / T, (1.72, 10.21), 'V: serie Sklad (Varda 2012, F05)'),
 ('Lw/V^(1/3)', None, Lw / Vol ** (1 / 3), (4.2, 99), 'V: Ord. 4.3.1.1'),
]
with open(os.path.join(H, 'r08_coeficientes.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['coef', 'objetivo_inicial', 'resultado', 'ref_min', 'ref_max', 'fuente/estado'])
    for n, o, r, (a, b), s in ref: w.writerow([n, o, round(r, 3), a, b, s])
# ---- Savitsky: R, trimado vs LCG/Lw (Delta 35,23 t = plena carga, KG 1,853, b 5,45, beta 19,1)
d = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, beta=19.1, b=5.45)
fr = np.arange(0.36, 0.5001, 0.02); Rr, tau, lkl = [], [], []
for x in fr:
    s = potencia.savitsky(d, 35.23, x * Lw, 1.853); Rr.append(s['R_tot_kN']); tau.append(s['tau']); lkl.append(s['Lk_Lw'])
print("\nSavitsky (sin acotar Lk), Delta 35,23 t, 21 kn: LCG/Lw  R[kN]  tau[gr]  Lk/Lw")
for x, r, t, l in zip(fr, Rr, tau, lkl): print(f"  {x:.2f}  {r:5.1f}  {t:4.2f}  {l:4.2f}" + ('   (Lk>Lw: fuera de validez)' if l > 1 else ''))
sa = potencia.savitsky_acotado(d, 35.23, 0.42 * Lw, 1.853)
print(f"Con Lk acotado a Lw (criterio A4, conservador) a LCG 0,42 Lw: R = {sa['R_tot_kN']:.1f} kN, tau {sa['tau']:.2f} gr")
dR = np.interp(0.42, fr, Rr) - np.interp(0.40, fr, Rr); print(f"dR/d(LCG/Lw) en 0,40-0,42: {dR/0.02*0.01:.2f} kN por 1 % Lw")
# trimado estatico por LCG-LCB (MTC 0,951 t m/cm)
for dl in (-1.0, 0.0, 1.0):
    print(f"LCG-LCB = {dl:+.1f} % Lw = {dl/100*Lw:+.3f} m -> asiento = {35.23*dl/100*Lw/0.951:+.1f} cm (+ por popa si LCG a popa del LCB: signo segun convencion)")
# ---- grafico
fig, ax = plt.subplots(1, 2, figsize=(9.5, 4.0))
lab = ['CB', 'CP', 'CM', 'CWP']; res = [CB, CP, CM, CWP]; obj = [0.36, 0.68, 0.53, 0.78]
rng = [(0.30, 0.45), (0.62, 0.75), (0.45, 0.65), (0.75, 0.85)]
for i, (a, b) in enumerate(rng): ax[0].fill_between([i - .35, i + .35], a, b, color='0.88', label='rango tipico [EST]' if i == 0 else None)
ax[0].scatter(range(4), obj, marker='_', s=300, c='#555', label='objetivo inicial (A3-08)')
ax[0].scatter(range(4), res, marker='o', c='#d62828', label='resultado de la forma')
ax[0].set_xticks(range(4)); ax[0].set_xticklabels(lab); ax[0].set_ylim(0.25, 0.9); ax[0].grid(alpha=.3); ax[0].legend(fontsize=6)
ax[0].set_title('Coeficientes: objetivo, resultado, rango [EST]', fontsize=8)
a2 = ax[1]; a2.plot(fr, Rr, 'o-', c='#2a6f97', label='R total Savitsky (Lk libre)')
a2.axhline(sa['R_tot_kN'], c='#2a6f97', ls=':', label='R con Lk acotado (A4)')
a2.axvline(0.42, c='k', lw=.8); a2.text(0.421, 36, 'LCG 0,42', fontsize=6)
a2.axvline(LCBf, c='#d62828', lw=.8); a2.text(LCBf + .002, 44, 'LCB 0,430', fontsize=6, color='#d62828')
a2.axvspan(0.40, fr[-1], color='#fde', alpha=.5); a2.text(0.455, 46, 'Lk > Lw:\nfuera de validez', fontsize=6)
a2.set_xlabel('LCG / Lw desde el espejo'); a2.set_ylabel('R total a 21 kn [kN]'); a2.grid(alpha=.3); a2.legend(fontsize=6, loc='lower left')
a2.set_title('Efecto del LCG en R (Savitsky, 35,23 t)', fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(H, 'r08_coeficientes.png'), dpi=200)
