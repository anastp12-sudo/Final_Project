#!/usr/bin/env python3
"""Figuras del informe C0 con valores v13 (cierre FINAL de A4, A4-94) (copias adaptadas de c0_r07/r08/r10 de A3 y de la curva R-V de A4; no editan calculos/)."""
import os, sys, csv, json, math
from dataclasses import replace
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = '/home/claude/Final_Project/calculos'
for p in (R + '/agente3', R + '/agente4'): sys.path.insert(0, p)
from params import OPCION_B_21M
import potencia
OUT = '/home/claude/Final_Project/entregables/C0_version_alumna/_generacion/figuras/'; os.makedirs(OUT, exist_ok=True)
W, LCG, KG = 32.908, 8.193, 1.787
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=9.25, eta_G=0.97)
# ---------------- R-07 calado
reg = json.load(open(R + '/agente3/c0_regresiones.json'))['T_LOA']; s = reg['s']
T_reg = reg['a'] * 21 + reg['b']; T_cas, T_nav = 0.952, 1.28
mod = [('BWB 20 WP', 20.3, 1.4), ('BWB 22 WP', 22.0, 1.6), ('ORC 181', 18.55, 1.55), ('Damen 2205', 22.7, 1.9), ('Holyhead 15 m', 16.5, 1.30), ('Naiad 17,3', 17.3, 1.50)]
fig, ax = plt.subplots(figsize=(6.4, 4.4)); xs = np.linspace(14, 23, 50); ys = reg['a'] * xs + reg['b']
ax.plot(xs, ys, 'k-', label=f"Referencia / orden de magnitud: T–LOA (n={reg['n']}, R²={reg['R2']:.2f} < 0,8)"); ax.fill_between(xs, ys - s, ys + s, color='0.85', label='±1σ (0,21 m)')
ax.scatter([m[1] for m in mod], [m[2] for m in mod], c='#2a6f97', s=28, label='modelos/comparables (T publicado, total)')
for m in mod: ax.annotate(m[0], (m[1], m[2]), fontsize=6, xytext=(3, 3), textcoords='offset points')
ax.scatter([21], [T_nav], marker='*', s=150, c='#d62828', zorder=5, label='Proyecto, calado navegacional 1,28 m')
ax.scatter([21], [T_cas], marker='v', s=60, c='#d62828', zorder=5, label='Proyecto, T de diseño 0,952 m')
ax.set_xlabel('LOA [m]'); ax.set_ylabel('Calado [m]'); ax.set_ylim(0.6, 2.1); ax.grid(alpha=.3); ax.legend(fontsize=6, loc='upper left')
ax.set_title('Calado del proyecto frente a los modelos (la regresión es solo referencia)', fontsize=9); fig.tight_layout(); fig.savefig(OUT + 'v13_calado.png', dpi=200); plt.close(fig)
# ---------------- R-08 coeficientes y LCG
Vol, Lw, bwl, T, Am, Awp = 33.7082, 19.5, 5.2658, 0.98, 2.4285, 74.5445
CB, CM = Vol / (Lw * bwl * T), Am / (bwl * T); CP = CB / CM; CWP = Awp / (Lw * bwl); LCBf = 8.345 / Lw
fr = np.arange(0.36, 0.5001, 0.02); Rr = []
for x in fr: Rr.append(potencia.savitsky(replace(d0), W, x * Lw, KG)['R_tot_kN'])
sa = potencia.savitsky_acotado(d0, W, LCG, KG)
fig, ax = plt.subplots(1, 2, figsize=(9.5, 4.0)); lab = ['CB', 'CP', 'CM', 'CWP']; res = [CB, CP, CM, CWP]; obj = [0.36, 0.68, 0.53, 0.78]
rng = [(0.34, 0.51), (0.62, 0.75), (0.45, 0.65), (0.75, 0.85)]
for i, (a, b) in enumerate(rng): ax[0].fill_between([i - .35, i + .35], a, b, color='0.88', label='rango de referencia' if i == 0 else None)
ax[0].scatter(range(4), obj, marker='_', s=300, c='#555', label='objetivo inicial'); ax[0].scatter(range(4), res, c='#d62828', label='resultado de la forma (P1)')
ax[0].set_xticks(range(4)); ax[0].set_xticklabels(lab); ax[0].set_ylim(0.25, 0.9); ax[0].grid(alpha=.3); ax[0].legend(fontsize=6); ax[0].set_title('Coeficientes: objetivo, resultado y rango', fontsize=8)
a2 = ax[1]; a2.plot(fr, Rr, 'o-', c='#2a6f97', label='R total Savitsky (Lk libre)'); a2.axhline(sa['R_tot_kN'], c='#2a6f97', ls=':', label='R con Lk acotado (adoptado)')
a2.axvline(0.4202, c='k', lw=.8); a2.text(0.4195, min(Rr) + 1, 'LCG 0,420', fontsize=6, ha='right'); a2.axvline(LCBf, c='#d62828', lw=.8); a2.text(LCBf + .002, max(Rr) - 2, 'LCB 0,428', fontsize=6, color='#d62828')
a2.set_xlabel('LCG / Lw desde el espejo'); a2.set_ylabel('R total a 21 kn [kN]'); a2.grid(alpha=.3); a2.legend(fontsize=6, loc='lower left'); a2.set_title('Efecto del LCG en R (Savitsky, Δ 32,91 t)', fontsize=8)
fig.tight_layout(); fig.savefig(OUT + 'v13_coeficientes.png', dpi=200); plt.close(fig)
# ---------------- curva R-V
Vs = np.arange(14, 26.1, 1.0); Rs, PEs = [], []
for v in Vs:
    r = potencia.savitsky_acotado(replace(d0, V_kn=float(v)), W, LCG, KG); Rs.append(r['R_tot_kN']); PEs.append(r['PE_kW'])
fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.6))
ax[0].plot(Vs, Rs, 's-', c='#d55e00'); ax[0].axvline(21, c='gray', ls=':'); ax[0].set_xlabel('V [kn]'); ax[0].set_ylabel('R total [kN]'); ax[0].grid(alpha=.3); ax[0].set_title('Resistencia (Savitsky acotado, casco + apéndices 12 % + aire)', fontsize=8)
ax[1].plot(Vs, PEs, 's-', c='#d55e00'); ax[1].axvline(21, c='gray', ls=':'); ax[1].axhline(0.9 * 1102 * 0.58 * 0.98 * 0.97, c='k', ls='--', lw=.8); ax[1].text(14.2, 0.9 * 1102 * 0.58 * 0.98 * 0.97 + 8, '0,9 MCR × η total (límite 4.11)', fontsize=6)
ax[1].set_xlabel('V [kn]'); ax[1].set_ylabel('P_E [kW]'); ax[1].grid(alpha=.3); ax[1].set_title('Potencia efectiva, Δ 32,91 t', fontsize=8); fig.tight_layout(); fig.savefig(OUT + 'v13_curva_R_PE.png', dpi=200); plt.close(fig)
# ---------------- R-10 perfil (consumo 21 kn v11)
LH21 = 868.0 * 0.215 / 0.85; LUTIL = 4315.0
K = {'21': LH21, 'canal 10': 80.0, 'maniobra 5': 35.0, 'espera/ralenti': 15.0, 'atraque': 8.0}
def ciclo(n, tramos, fijos):
    t = {}; L = 0; d = 0
    for _, mn, kn, cat in tramos: h = mn / kn; L += h * K[cat]; t[cat] = t.get(cat, 0) + h; d += mn
    for _, h, cat in fijos: L += h * K[cat]; t[cat] = t.get(cat, 0) + h
    return dict(n=n, t=t, T=sum(t.values()), L=L, d=d)
def bb(dd): return ciclo(f'BB {dd}', [('', 3, 10, 'canal 10'), ('', dd - 3, 21, '21'), ('', dd - 3, 21, '21'), ('', 3, 10, 'canal 10')], [('', .5, 'atraque'), ('', .5, 'maniobra 5'), ('', .25, 'espera/ralenti')])
crp = ciclo('RP', [('', 15, 10, 'canal 10'), ('', 115, 21, '21'), ('', 115, 21, '21'), ('', 15, 10, 'canal 10')], [('', .5, 'atraque'), ('', .5, 'maniobra 5'), ('', .5, 'espera/ralenti')])
cre = ciclo('RE', [('', 10, 21, '21'), ('', 10, 21, '21')], [('', .5, 'maniobra 5'), ('', .5, 'espera/ralenti')])
cs = [bb(50), bb(35), bb(20), crp, cre]
for c in cs: print(c['n'], c['d'], round(c['T'], 1), round(c['L']), round(100 * c['L'] / LUTIL), {k: round(100 * v / c['T']) for k, v in c['t'].items()})
cb = [bb(20), bb(50), crp, cre]; lbl = ['BB d=20', 'BB d=50', 'BA-Recalada', 'Recalada local']; cats = ['21', 'canal 10', 'maniobra 5', 'espera/ralenti', 'atraque']; col = ['#2a6f97', '#61a5c2', '#e9a03b', '#999', '#555']
fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.8)); bot = np.zeros(4)
for c_, k in zip(col, cats):
    v = np.array([100 * c['t'].get(k, 0) / c['T'] for c in cb]); ax[0].bar(lbl, v, bottom=bot, color=c_, label=('21 kn' if k == '21' else k)); bot += v
ax[0].set_ylabel('% del tiempo del ciclo'); ax[0].legend(fontsize=6); ax[0].set_title('Reparto de tiempo por régimen [EST]', fontsize=8)
ax[1].bar(lbl, [c['L'] for c in cb], color='#2a6f97'); ax[1].axhline(LUTIL, c='r', ls='--'); ax[1].text(0, LUTIL * .93, 'combustible útil 4 315 L', fontsize=6, color='r')
for i, c in enumerate(cb): ax[1].text(i, c['L'] + 40, f"{c['T']:.1f} h\n{c['L']:.0f} L", ha='center', fontsize=6)
ax[1].set_ylabel('L por ciclo'); ax[1].set_ylim(0, 4800); ax[1].set_title('Duración y consumo por ciclo', fontsize=8); fig.tight_layout(); fig.savefig(OUT + 'v13_perfil.png', dpi=200)
print('Lh21', LH21, 'traslado', 1.05 * 398, 1.05 * 398 / 21, 1.05 * 398 * 10.46, 100 * 1.05 * 398 * 10.46 / LUTIL)
