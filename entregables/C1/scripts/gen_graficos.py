#!/usr/bin/env python3
"""Graficos del cuadernillo C1 (matplotlib) a partir de calculos/agente4/c1_motor/salida y c1_salida."""
import os, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(__file__))
import c1_datos as D

AZ, NA, VE, RO, GR = '#1F3A5F', '#D9822B', '#2E8B57', '#B03A2E', '#6B6B6B'
plt.rcParams.update({'font.size': 9, 'axes.grid': True, 'grid.alpha': .25, 'axes.spines.top': False, 'axes.spines.right': False,
                     'font.family': 'DejaVu Sans'})

def guardar(fig, nombre):
    fig.tight_layout(); fig.savefig(os.path.join(D.FIG, nombre), dpi=170); plt.close(fig)

def coma(ax, x=True, y=True):
    from matplotlib.ticker import FuncFormatter
    f = FuncFormatter(lambda v, p: f"{v:g}".replace('.', ','))
    if x: ax.xaxis.set_major_formatter(f)
    if y: ax.yaxis.set_major_formatter(f)

def gz_hoja(cond):
    ph, gz = D.gz_curve(cond)
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.plot(ph, gz, color=AZ, lw=2, label='GZ (libre trimado, con superficie libre)')
    ax.axhline(0.2, color=RO, ls='--', lw=1); ax.text(1, 0.215, 'GZ mínimo 0,20 m (a 30°)', color=RO, fontsize=7.5)
    ax.axvline(30, color=GR, ls=':', lw=1); ax.axvline(40, color=GR, ls=':', lw=1)
    cr = [r for r in D.CRIT if r['cond'] == cond and r['var'] == 'A' and r['K'] == 'K8']
    tc = None
    ra = D.RES[cond]
    ax.set_xlim(0, 80); ax.set_ylim(0, max(gz) * 1.15)
    ax.set_xlabel('Ángulo de escora φ [°]'); ax.set_ylabel('GZ [m]')
    i = int(np.argmax(gz)); ax.plot(ph[i], gz[i], 'o', color=NA); ax.annotate(f"GZmáx {gz[i]:.3f} m a {ph[i]:.0f}°".replace('.', ','), (ph[i], gz[i]), (ph[i] + 3, gz[i] - .12), fontsize=8)
    coma(ax); ax.set_title(f'Condición {cond}: brazo adrizante GZ(φ)', fontsize=9.5, loc='left')
    guardar(fig, f'gz_{cond}.png')

def gz_todas():
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    cols = {'C1': AZ, 'C2': '#4C78A8', 'C3': '#59A14F', 'C5': NA, 'C6': '#B07AA1', 'C7': RO, 'E3-C5': GR}
    for c, col in cols.items():
        ph, gz = D.gz_curve(c); ax.plot(ph, gz, color=col, lw=1.8, label=c)
    ax.axhline(0.2, color='k', ls='--', lw=.8); ax.text(1, .22, 'mínimo 0,20 m', fontsize=7.5)
    ax.set_xlim(0, 80); ax.set_ylim(0, 1.05); ax.set_xlabel('Ángulo de escora φ [°]'); ax.set_ylabel('GZ [m]')
    ax.legend(ncol=4, fontsize=8, frameon=False, loc='upper right'); coma(ax)
    guardar(fig, 'gz_todas.png')

def kg_limite():
    T81 = D.rd(os.path.join(D.S4, 'c1_a118_tabla81_nueva.csv')); CAN = {r['id']: r for r in D.rd(os.path.join(D.S4, 'c1_a118_canonico.csv'))}
    X = [D.fl(r['Delta_t']) for r in T81]; Y = [D.fl(r['KGlim_seguro']) for r in T81]; Yo = [D.fl(r['KGv_max_operativo']) for r in T81]
    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    ax.axvspan(26, 34, color='#F3F3F3', zorder=0)
    ax.fill_between(X, 0.9, Y, color='#DCE7F3', alpha=.9, label='Zona permitida (KG virtual por debajo de la curva)')
    ax.plot(X, Y, color=AZ, lw=2.2, label='KG límite seguro (K7; mín. sobre LCG 8,0-8,8 y ρ 1,000-1,025)')
    ax.plot(X, Yo, color=NA, lw=1.6, ls='--', label='KGv máx operativo = límite seguro − 0,10 m (regla de la tripulación)')
    for c in ['C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'H1-C5', 'E3-C5']:
        r = CAN[c]; kv = D.fl(r['KGv'])
        ax.plot(D.fl(r['Delta_t']), kv, 'o', color=RO, ms=4)
        ax.annotate(c, (D.fl(r['Delta_t']), kv), (3, 3), textcoords='offset points', fontsize=7)
    ax.plot([], [], 'o', color=RO, ms=4, label='Condiciones calculadas (KG virtual)')
    ax.set_xlim(24, 36); ax.set_ylim(1.0, 2.8); ax.set_xlabel('Desplazamiento Δ [t] (gris: rango de uso 26-34 t)'); ax.set_ylabel('KG virtual [m]')
    ax.legend(fontsize=7, frameon=False, loc='lower right'); coma(ax)
    guardar(fig, 'kg_limite.png')

def kn_cruz():
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    sel = [24, 27, 30, 33, 36, 45, 55, 69]
    cm = plt.cm.viridis(np.linspace(0, .9, len(sel)))
    for dl, c in zip(sel, cm):
        rr = [r for r in D.KN if D.fl(r['Delta_t']) == dl]
        ax.plot([D.fl(r['phi']) for r in rr], [D.fl(r['KN']) for r in rr], color=c, lw=1.6, label=f'Δ = {dl} t')
    ax.set_xlim(0, 90); ax.set_ylim(0, None); ax.set_xlabel('Ángulo de escora φ [°]'); ax.set_ylabel('KN [m]')
    ax.legend(fontsize=7.5, ncol=2, frameon=False); coma(ax)
    guardar(fig, 'kn_cruzadas.png')

def hidro():
    r0 = [r for r in D.HID if abs(D.fl(r['asiento_deg'])) < 1e-9]
    T = [D.fl(r['T_m']) for r in r0]
    fig, axs = plt.subplots(2, 2, figsize=(7.4, 5.4))
    def p(ax, col, lab, c):
        ax.plot(T, [D.fl(r[col]) for r in r0], color=c, lw=2); ax.set_xlabel('Calado T [m]'); ax.set_ylabel(lab); coma(ax)
        ax.axvline(0.952, color=NA, ls=':', lw=1)
    p(axs[0, 0], 'Delta_mar_t', 'Δ en agua de mar [t]', AZ)
    p(axs[0, 1], 'KMt', 'KMt, KB [m]', AZ); axs[0, 1].plot(T, [D.fl(r['KB']) for r in r0], color=VE, lw=2)
    axs[0, 1].text(.52, 2.2, 'KMt', color=AZ); axs[0, 1].text(.52, .55, 'KB', color=VE)
    p(axs[1, 0], 'TPC', 'TPC [t/cm]', RO); p(axs[1, 1], 'LCB', 'LCB, LCF [m desde Ppp]', AZ)
    axs[1, 1].plot(T, [D.fl(r['LCF']) for r in r0], color=NA, lw=2); axs[1, 1].text(.52, 9.5, 'LCB', color=AZ); axs[1, 1].text(1.0, 8.0, 'LCF', color=NA)
    fig.suptitle('Curvas hidrostáticas (asiento 0, agua de mar 1,025 t/m³). Línea punteada: T de plena carga 0,952 m', fontsize=8.5)
    guardar(fig, 'hidrostaticas.png')

def calado_limites():
    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    items = [('Plena carga C1 (T medio)', 0.952, AZ), ('Calado de proyecto propuesto para la marca (en x 10,36)', 0.950, VE),
             ('Compartimentado: cumple hasta (T_LL provisional)', 1.10, GR), ('Regla de proa Ord. 4-17 4.3.1.2 (asiento 0)', 1.357, RO),
             ('Estabilidad: sin límite hasta', 1.40, GR), ('Altura de proa OM 5/03 2.4.2', 1.612, GR), ('Francobordo geométrico OM 5/03', 2.139, GR)]
    for i, (t, v, c) in enumerate(items):
        ax.barh(i, v, color=c, alpha=.85); ax.text(v + .02, i, f"{v:.3f}".replace('.', ',') + ' m', va='center', fontsize=8)
    ax.set_yticks(range(len(items))); ax.set_yticklabels([t for t, _, _ in items], fontsize=8); ax.invert_yaxis()
    ax.set_xlim(0, 2.6); ax.set_xlabel('Calado medio [m]'); coma(ax, y=False)
    guardar(fig, 'calados_limites.png')

def inclinacion():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    M = [0.687 * D.fl(r['sum_y_m']) for r in D.INC]; tg = [np.tan(np.radians(D.fl(r['phi_gr']))) * 1e3 for r in D.INC]
    ax.plot(M, tg, 'o', color=AZ, label='Lecturas esperadas (9 estados)')
    k = np.polyfit(M, tg, 1); xx = np.linspace(min(M), max(M), 10); ax.plot(xx, np.polyval(k, xx), color=NA, label='Recta de ajuste (procedimiento 2/16)')
    ax.fill_between(xx, np.polyval(k, xx) * 1.04, np.polyval(k, xx) * 0.96, color=NA, alpha=.12, label='Banda ±4 % (2/16)')
    ax.set_xlabel('Momento escorante W·y [t·m]'); ax.set_ylabel('tan φ × 10³'); ax.legend(fontsize=8, frameon=False); coma(ax)
    guardar(fig, 'inclinacion_recta.png')

def embarco():
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    n = [0, 1, 4, 8]; esc = [0, 0.34, 0.79, 1.52]
    ax.plot(n, esc, 'o-', color=AZ, lw=2, label='Escora estática (base C5, llegada)')
    ax.axhline(5, color=RO, ls='--'); ax.text(0.2, 5.1, 'Límite propio K9: 5°', color=RO, fontsize=8)
    ax.axvline(4, color=VE, ls=':'); ax.text(4.1, 3.2, 'Máx. operativo:\n4 por banda', color=VE, fontsize=8)
    ax.set_xlabel('Prácticos esperando en el borde de proa de una banda'); ax.set_ylabel('Escora [°]'); ax.set_ylim(0, 6); ax.legend(frameon=False, fontsize=8, loc='upper left', bbox_to_anchor=(0, .85)); coma(ax)
    guardar(fig, 'embarco.png')

if __name__ == '__main__':
    os.makedirs(D.FIG, exist_ok=True)
    for c in D.RES: gz_hoja(c)
    gz_todas(); kg_limite(); kn_cruz(); hidro(); calado_limites(); inclinacion(); embarco()
    print('graficos OK', len(os.listdir(D.FIG)))
