#!/usr/bin/env python3
"""Graficos del informe C2. Lee calculos/agente4/c2_salida (CSV canonicos) y la serie B (F51) via c2_serieB.py
(solo lectura). Salida: entregables/C2/informe/figuras/*.png"""
import os, sys, csv, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
A4 = os.path.join(RAIZ, 'calculos', 'agente4'); S = os.path.join(A4, 'c2_salida')
sys.path.insert(0, A4)
import c2_serieB as SB
import c2_comun as CM
OUT = os.path.join(RAIZ, 'entregables', 'C2', 'informe', 'figuras'); os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'font.size': 9, 'axes.grid': True, 'grid.alpha': .25, 'axes.spines.top': False, 'axes.spines.right': False,
                     'figure.dpi': 160, 'savefig.bbox': 'tight'})
AZ, NA, VE, RO, GR = '#1f3a5f', '#e08a1e', '#2e8b57', '#c0392b', '#7f7f7f'
def rd(f):
    with open(os.path.join(S, f)) as fh: return list(csv.DictReader(fh))
def col(rows, k): return np.array([float(r[k]) for r in rows])

# ---- Fig R(V) 3 metodos, C1 plena
rows = [r for r in rd('c2_R_V.csv') if r['cond'] == 'C1 plena']
V = col(rows, 'V'); fig, ax = plt.subplots(figsize=(7.2, 4))
for k, lab, c, ls in (('R1', 'M1 Savitsky acotado (Lk ≤ Lw)', AZ, '-'), ('R2', 'M2 Mercier-Savitsky 1973', NA, '-'), ('R3', 'M3 Froude + C_R NTUA (extrapolado)', VE, '-')):
    y = col(rows, k); val = np.array([r['v' + k[1]] == 'True' for r in rows])
    ax.plot(V, y, c=c, ls=':', lw=1, alpha=.55); ax.plot(V[val], y[val], '-o', c=c, ms=3.5, label=lab)
ax.axvline(21, c=GR, ls=':'); ax.text(21.2, 3, '21 kn', color=GR)
ax.axvspan(0, 14, color=GR, alpha=.08); ax.text(0.5, 38, 'Cv < 1: Savitsky fuera de validez', color=GR, fontsize=8)
ax.set_xlabel('V [kn]'); ax.set_ylabel('R casco desnudo [kN]'); ax.set_xlim(4, 26); ax.set_ylim(0, 45); ax.legend(loc='lower right', fontsize=8)
ax.set_title('Resistencia de casco desnudo, C1 plena (Δ 32,908 t). trazo continuo con círculos = dentro del rango de validez; punteado = fuera', fontsize=9)
fig.savefig(os.path.join(OUT, 'c2_f_R_3metodos.png')); plt.close(fig)

# ---- Fig R_tot(V)/PE(V) canonico (performance csv: R calma / +15 % / severo)
P = rd('c2_cierre_performance.csv'); Vp = col(P, 'V')
Rc, Rs, Rv = col(P, 'R_calma'), col(P, 'R_serv'), col(P, 'R_sev')
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8))
for y, lab, c in ((Rc, 'calma, limpio (prueba)', AZ), (Rs, 'servicio +15 % mar', NA), (Rv, 'severo (+15 % y sucio)', RO)):
    a1.plot(Vp, y, c=c, label=lab); a2.plot(Vp, y * Vp * 0.514444, c=c, label=lab)
for a, yl in ((a1, 'R_tot [kN]'), (a2, 'PE = R·V [kW]')):
    a.axvline(21, c=GR, ls=':'); a.set_xlabel('V [kn]'); a.set_ylabel(yl); a.set_xlim(0, 26)
a1.axvspan(0, 14, color=GR, alpha=.08); a1.text(.5, 52, 'V < 14 kn: referencia /\norden de magnitud', fontsize=7.5, color=GR)
a1.legend(fontsize=8, loc='lower right'); a1.set_title('Resistencia total (casco + apéndices + aire + peso real)', fontsize=9); a2.set_title('Potencia efectiva', fontsize=9)
fig.savefig(os.path.join(OUT, 'c2_f_R_PE_curva.png')); plt.close(fig)

# ---- Fig R por condicion de carga (M1, R_tot sin peso)
rows = rd('c2_R_V_diseno.csv'); fig, ax = plt.subplots(figsize=(7, 3.6))
for cnd, c in (('C1 plena', AZ), ('C5 llegada', NA), ('C7 ligera', VE)):
    rr = [r for r in rows if r['cond'] == cnd]; ax.plot(col(rr, 'V'), col(rr, 'R_tot'), c=c, label=cnd)
ax.axvline(21, c=GR, ls=':'); ax.set_xlabel('V [kn]'); ax.set_ylabel('R_tot [kN] (sin el +3,1 % de peso real)'); ax.legend(fontsize=8); ax.set_xlim(0, 26)
fig.savefig(os.path.join(OUT, 'c2_f_R_condiciones.png')); plt.close(fig)

# ---- Fig w, t, P vs V (NPL y Holtrop)
rows = rd('c2_propulsivos.csv'); Vv = col(rows, 'V'); fig, ax = plt.subplots(1, 3, figsize=(10, 3.2))
for a, kN, kH, tt in ((ax[0], 'wN', 'wH', 'w (estela)'), (ax[1], 'tN', 'tH', 't (deducción)'), (ax[2], 'PN', 'PH', 'P = η_H·η_R')):
    a.plot(Vv, col(rows, kN), c=AZ, label='NPL (F20)'); a.plot(Vv, col(rows, kH), c=NA, label='Holtrop (F48)'); a.set_xlabel('V [kn]'); a.set_title(tt, fontsize=9)
    a.axvspan(Vv[0], 10.8, color=GR, alpha=.08); a.axvline(21, c=GR, ls=':')
ax[2].axhspan(0.82, 0.88, color=VE, alpha=.2); ax[2].text(6, 0.835, 'banda A2 0,82–0,88', fontsize=7.5, color=VE); ax[0].legend(fontsize=8)
fig.savefig(os.path.join(OUT, 'c2_f_estela_deduccion.png')); plt.close(fig)

# ---- Fig Keller
D, Z = 0.9, 5; cas = (('prueba (calma)', 20.27), ('servicio +15 %', 23.31), ('severo +15 % y sucio', 24.31))
fig, ax = plt.subplots(figsize=(7, 3.6)); xs = np.arange(3); w = .25
for j, K in enumerate((0, 0.1, 0.2)):
    ys = [CM.keller(T * 1e3, D, Z, 0.656, K) for _, T in cas]; b = ax.bar(xs + (j - 1) * w, ys, w, label=f'K = {K}', color=(VE, NA, RO)[j])
    for xi, y in zip(xs, ys): ax.text(xi + (j - 1) * w, y + .01, f'{y:.2f}', ha='center', fontsize=7.5)
ax.axhline(0.95, c=GR, ls='--'); ax.text(2.45, .955, '0,95', fontsize=8, color=GR); ax.axhline(1.0, c=AZ); ax.text(2.45, 1.005, '1,00 (adoptado)', fontsize=8, color=AZ, ha='right')
ax.axhline(1.05, c=GR, ls=':'); ax.text(-.45, 1.055, 'límite de la serie B 1,05', fontsize=8, color=GR)
ax.set_xticks(xs); ax.set_xticklabels([c for c, _ in cas]); ax.set_ylabel('(A_E/A_0) mínimo, Keller'); ax.set_ylim(0, 1.15); ax.legend(fontsize=8, loc='lower right')
ax.set_title('Keller, D 0,90 m, Z 5, h_eje dinámica 0,656 m', fontsize=9); fig.savefig(os.path.join(OUT, 'c2_f_keller.png')); plt.close(fig)

# ---- Aguas abiertas B5-100 P/D 1,307
PD, AE, Z = 1.3075, 1.00, 5; J = np.linspace(0, 1.45, 200)
kt = np.array([SB.KT(j, PD, AE, Z) for j in J]); kq = np.array([SB.KQ(j, PD, AE, Z) for j in J])
et = np.where(kt > 0, J * kt / (2 * np.pi * kq), np.nan)
fig, ax = plt.subplots(figsize=(7, 4)); ax.plot(J, kt, c=AZ, label='K_T'); ax.plot(J, 10 * kq, c=NA, label='10·K_Q'); ax.plot(J, et, c=VE, label='η_0')
ax.set_ylim(0, 1.3); ax.set_xlim(0, 1.45); ax.set_xlabel('J'); ax.axhline(0, c='k', lw=.6)
for j, lab in ((0.951, 'severo/servicio'), ):
    pass
for nm, pc, jj in (('prueba', 96.1, None), ):
    pass
rows = rd('c2_cierre_performance.csv')
for V_, lab in ((21, '21 kn (severo, 100 % rpm)'),):
    r = [x for x in rows if abs(float(x['V']) - V_) < 1e-6][0]; jp = float(r['J']); ax.axvline(jp, c=RO, ls='--'); ax.text(jp + .01, 1.18, f'J = {jp:.3f}\n{lab}', fontsize=7.5, color=RO)
j0 = float(np.interp(0, kt[::-1], J[::-1])); ax.text(j0 - .02, .05, f'J₀ = {j0:.2f}', ha='right', fontsize=8)
ax.legend(fontsize=8); ax.set_title('Serie B de Wageningen B5-100, P/D 1,307, Z 5 (F51) – referencia, sin corrección de escala', fontsize=9)
fig.savefig(os.path.join(OUT, 'c2_f_aguas_abiertas.png')); plt.close(fig)

# ---- Performance 0-Vmax (6 paneles)
rows = rd('c2_cierre_performance.csv'); Vp = col(rows, 'V'); n = col(rows, 'n_hel'); Th = col(rows, 'T_hel_kN'); Tn = col(rows, 'T_neto_kN')
Jp = col(rows, 'J'); PB = col(rows, 'P_B'); Qm = col(rows, 'Q_mot'); pm = col(rows, 'pct_MCR'); prm = col(rows, 'pct_rpm')
KTv = np.array([SB.KT(j, PD, AE, Z) for j in Jp]); KQv = np.array([SB.KQ(j, PD, AE, Z) for j in Jp])
fig, ax = plt.subplots(2, 3, figsize=(11, 6.2))
a = ax[0, 0]; a.plot(Vp, KTv, c=AZ, label='K_T'); a.plot(Vp, 10 * KQv, c=NA, label='10·K_Q'); a.set_title('K_T, 10·K_Q vs V (J = V(1−w)/(nD))', fontsize=9); a.legend(fontsize=8)
a = ax[0, 1]; a.plot(Vp, Tn, c=AZ, label='empuje neto 2 hélices T_n = 2T(1−t)'); a.plot(Vp, Rc, c=VE, label='R calma'); a.plot(Vp, Rs, c=NA, label='R +15 %'); a.plot(Vp, Rv, c=RO, label='R severo')
a.set_title('Empuje vs resistencia', fontsize=9); a.legend(fontsize=7, loc='upper center', bbox_to_anchor=(.5, .62))
a = ax[0, 2]; a.plot(Vp, Qm / 1e3, c=AZ); a.axhline(2.971, c=GR, ls=':'); a.text(9, 2.6, 'ZF 2050 A continuo 2,971 kN·m', fontsize=7.5, color=GR); a.set_title('Par del motor [kN·m]', fontsize=9)
a = ax[1, 0]; a.plot(Vp, n, c=AZ, label='hélice'); a2 = a.twinx(); a2.plot(Vp, prm, c=NA, ls='--'); a2.set_ylabel('% rpm motor', color=NA); a.set_title('rpm de hélice (770 rpm = 100 %)', fontsize=9); a2.spines['right'].set_visible(True)
a = ax[1, 1]; a.plot(Vp, PB, c=AZ, label='P_B por motor [kW]'); a.axhline(551, c=GR, ls=':'); a.text(1, 556, 'MCR 551 kW', fontsize=7.5, color=GR); a.set_title('Potencia al freno por motor [kW]', fontsize=9)
a = ax[1, 2]; a.plot(Vp, Th, c=AZ); a.plot(0, Th[0], 'o', c=RO); a.annotate(f'bollard: {Th[0]:.1f} kN/hélice\n(neto {Tn[0]:.0f} kN; orden de magnitud)', (0, Th[0]), (8, Th[0] - 22), fontsize=7.5, color=RO, arrowprops=dict(arrowstyle='-', color=RO))
a.set_title('Empuje por hélice T [kN]', fontsize=9)
for a in ax.flat: a.set_xlabel('V [kn]'); a.set_xlim(0, 26); a.axvline(21, c=GR, ls=':', lw=.8)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'c2_f_performance6.png')); plt.close(fig)

# ---- copias de graficos de A4 (regimen, envolvente) sin modificar
import shutil
for f in ('c2_grafico_regimen.png', 'c2_grafico_envolvente.png', 'c2_grafico_empuje_resistencia.png', 'c2_grafico_aguas_abiertas.png', 'c2_grafico_performance.png'):
    shutil.copy(os.path.join(S, f), os.path.join(OUT, f))
print('graficos OK', os.listdir(OUT))
