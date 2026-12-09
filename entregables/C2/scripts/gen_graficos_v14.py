#!/usr/bin/env python3
"""Graficos v14 del informe C2: leen entregables/C2/modelo/datos/c2_v14_*.csv (perf_v14.py) y la serie B (c2_serieB.py, F51, solo lectura)."""
import os, sys, csv, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')); A4 = os.path.join(RAIZ, 'calculos', 'agente4'); sys.path.insert(0, A4)
import c2_comun as K
K.PROP["C (P 0,85 NPL)"] = dict(w=-0.017, t=0.020, etaR=0.882)
from c2_modelo import Helice, Motor, MOTORES
import c2_serieB as B
D_ = os.path.join(RAIZ, 'entregables', 'C2', 'modelo', 'datos'); OUT = os.path.join(RAIZ, 'entregables', 'C2', 'informe', 'figuras')
plt.rcParams.update({'font.size': 9, 'axes.grid': True, 'grid.alpha': .25, 'axes.spines.top': False, 'axes.spines.right': False, 'figure.dpi': 160, 'savefig.bbox': 'tight'})
AZ, NA, VE, RO, GR = '#1f3a5f', '#e08a1e', '#2e8b57', '#c0392b', '#7f7f7f'
rows = list(csv.DictReader(open(os.path.join(D_, 'c2_v14_performance.csv')))); c = lambda k: np.array([float(r[k]) for r in rows])
V = c('V'); hel = Helice(5, 0.90, 1.076, 1.00)
# --- performance 6 paneles
fig, ax = plt.subplots(2, 3, figsize=(11, 6))
a = ax[0, 0]; a.plot(V, c('KT'), c=AZ, label='K_T'); a.plot(V, 10 * c('KQ'), c=NA, label='10·K_Q'); a.set_ylabel('K_T, 10·K_Q'); a.legend(fontsize=8)
a = ax[0, 1]; a.plot(V, c('T_neto_kN'), c=AZ, label='empuje neto 2 hélices'); a.plot(V, c('R_calma'), c=VE, label='R calma'); a.plot(V, c('R_serv'), c=NA, label='R +15 %'); a.plot(V, c('R_sev'), c=RO, label='R severo'); a.set_ylabel('[kN]'); a.legend(fontsize=7)
a = ax[0, 2]; a.plot(V, c('Q_mot'), c=AZ); a.set_ylabel('par del motor [N·m]')
a = ax[1, 0]; a.plot(V, c('n_hel'), c=AZ); a.set_ylabel('rpm de hélice')
a = ax[1, 1]; a.plot(V, c('P_B'), c=AZ); a.axhline(551, c=RO, ls='--', lw=1); a.axhline(0.9 * 551, c=GR, ls=':', lw=1); a.text(0.5, 556, 'MCR 551 kW', color=RO, fontsize=7.5); a.set_ylabel('P_B por motor [kW]')
a = ax[1, 2]; a.plot(V, c('T_hel_kN'), c=AZ); a.set_ylabel('empuje por hélice [kN]')
for a in ax.ravel(): a.axvline(21, c=GR, ls=':'); a.set_xlabel('V [kn]'); a.set_xlim(0, 26)
fig.suptitle('Performance de la hélice B5-90 Ø 1,00 m (P/D 1,076) con D16 MH + ZF 2050 A, plena admisión, C1 plena (envolvente del motor [EST])', fontsize=9)
fig.savefig(os.path.join(OUT, 'c2v14_performance6.png')); plt.close(fig)
# --- aguas abiertas
J = np.linspace(0, hel.J0(), 60); fig, a = plt.subplots(figsize=(6.5, 4))
a.plot(J, [hel.kt(j) for j in J], c=AZ, label='K_T'); a.plot(J, [10 * hel.kq(j) for j in J], c=NA, label='10·K_Q'); a.plot(J[1:], [j * hel.kt(j) / (2 * np.pi * hel.kq(j)) for j in J[1:]], c=VE, label='η_0')
a.axvline(0.856, c=RO, ls=':'); a.text(0.87, 0.6, 'J 0,856\n(21 kn)', color=RO, fontsize=8); a.set_xlabel('J'); a.legend(fontsize=8); a.set_xlim(0, J[-1])
a.set_title('Aguas abiertas, serie B: Z 5, A_E/A_0 0,90, P/D 1,076 (referencia, F51)', fontsize=9); fig.savefig(os.path.join(OUT, 'c2v14_aguas_abiertas.png')); plt.close(fig)
# --- R(V) y PE v14
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6))
for k, lab, col in (('R_calma', 'calma, limpio (prueba)', AZ), ('R_serv', 'servicio +15 %', NA), ('R_sev', 'severo (+15 % y sucio)', RO)):
    a1.plot(V, c(k), c=col, label=lab); a2.plot(V, c(k) * V * 0.514444, c=col, label=lab)
a1.set_ylabel('R_tot [kN]'); a2.set_ylabel('P_E = R·V [kW]'); a1.legend(fontsize=8)
for a in (a1, a2): a.axvline(21, c=GR, ls=':'); a.set_xlabel('V [kn]'); a.set_xlim(0, 26)
a1.axvspan(0, 14, color=GR, alpha=.08); a1.set_title('Resistencia total v14 (con túnel y Δ 34,404 t); V < 14 kn: referencia', fontsize=8.5)
fig.savefig(os.path.join(OUT, 'c2v14_R_PE.png')); plt.close(fig)
# --- regimen P_B - rpm del motor
md = MOTORES["Volvo D16 MH 551 kW @1900 (rating 2)"]; mot = Motor("D16MH", 551, 1900); n = np.linspace(800, 1900, 100)
fig, a = plt.subplots(figsize=(7.5, 4.2)); a.plot(n, mot.P(n), c=AZ, label='envolvente de plena carga D16 MH [EST]'); a.plot(n, 0.9 * mot.P(n), c=GR, ls=':', label='90 % de la envolvente')
a.plot(n, 0.3111 * n, c=NA, ls='--', label='ZF 2050 A continuo (0,3111 kW/rpm)'); a.plot(n, 0.3771 * n, c=NA, ls='-.', label='ZF 2050 A medio (0,3771 kW/rpm)')
rg = list(csv.DictReader(open(os.path.join(D_, 'c2_v14_regimen.csv'))))
for r, m, nm in zip(rg, ('o', 's', '^'), ('prueba', 'servicio', 'severo')): a.plot(float(r['n_mot']), float(r['P_B']), m, c=RO, ms=7, label=f'21 kn, {nm}')
Vs = np.arange(12, 25); a.plot([float(r['n_mot']) for r in rows if 12 <= float(r['V']) <= 21], [float(r['P_B']) for r in rows if 12 <= float(r['V']) <= 21], c=VE, lw=1, label='marcha libre 12-21 kn')
a.set_xlabel('rpm del motor'); a.set_ylabel('P_B por motor [kW]'); a.legend(fontsize=7, loc='lower right'); a.set_xlim(800, 1950)
a.set_title('Régimen motor-hélice v14 (B5-90 Ø 1,00; i 2,467)', fontsize=9); fig.savefig(os.path.join(OUT, 'c2v14_regimen.png')); plt.close(fig)
# --- Keller v14
Dh = 1.00; Z = 5; fig, a = plt.subplots(figsize=(6.2, 3.8)); hh = np.linspace(0.3, 0.9, 20)
for Kc, ls in ((0, ':'), (0.1, '--'), (0.2, '-')): a.plot(hh, [K.keller(25.0e3, Dh, Z, x, Kc) for x in hh], ls=ls, c=AZ, label=f'K = {Kc}')
for y in (0.90, 0.95): a.axhline(y, c=RO, lw=.8)
a.text(0.31, 0.905, 'A_E/A_0 = 0,90 (adoptado)', color=RO, fontsize=8); a.set_xlabel('inmersión del eje h [m]'); a.set_ylabel('(A_E/A_0) mínimo de Keller'); a.legend(fontsize=8)
a.set_title('Keller, D 1,00 m, Z 5, T severo 25,0 kN/hélice (referencia)', fontsize=9); fig.savefig(os.path.join(OUT, 'c2v14_keller.png')); plt.close(fig)
print('graficos v14 OK')
