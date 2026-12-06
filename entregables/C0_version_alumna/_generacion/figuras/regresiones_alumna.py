"""C0.2.3 Regresiones sobre la muestra combinada (Ana + F01) excluyendo atipicos. Agente 3."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sys; sys.path.insert(0,'/home/claude/Final_Project/calculos/agente3')
from c0_muestra import load, fuel_f01
import os, sys, json
OUT = '/home/claude/Final_Project/entregables/C0_version_alumna/_generacion/figuras'; sys.path.insert(0,'/home/claude/Final_Project/calculos/agente3'); os.chdir('/home/claude/Final_Project/calculos/agente3')
R = [r for r in load() if not r['excl'] or r['excl'].startswith('un solo')]
LOA0, LOA1 = 14.0, 23.5
R = [r for r in R if LOA0 <= r['LOA'] <= LOA1]

def fit(x, y, form='lin', names=None):
    x = np.asarray(x, float); y = np.asarray(y, float); m = ~(np.isnan(x) | np.isnan(y))
    x, y = x[m], y[m]
    if form == 'lin':
        a, b = np.polyfit(x, y, 1); yh = a*x+b
    else:  # potencia y = c*x^p
        p, lc = np.polyfit(np.log(x), np.log(y), 1); a, b = p, np.exp(lc); yh = b*x**a
    r2 = 1-np.sum((y-yh)**2)/np.sum((y-y.mean())**2)
    s = np.sqrt(np.sum((y-yh)**2)/(len(x)-2))
    return a, b, r2, s, len(x), x, y

def plot(name, xl, yl, x, y, a, b, form, r2, n, x0=None, y0=None, lab0=None, xr=None):
    fig, ax = plt.subplots(figsize=(6, 4.2))
    ax.scatter(x, y, s=22, c='#2a6f97', label=f'muestra (n={n})')
    xs = np.linspace(14, 23, 50) if xr is None else np.linspace(*xr, 50)
    ys = a*xs+b if form == 'lin' else b*xs**a
    eq = f'y={a:.3f}x{b:+.3f}' if form == 'lin' else f'y={b:.4g}·x^{a:.2f}'
    ax.plot(xs, ys, 'k-', label=f'{eq}  R²={r2:.2f}')
    if x0 is not None: ax.scatter(x0, y0, marker='*', s=140, c='#d62828', label=lab0, zorder=5)
    ax.set_xlabel(xl); ax.set_ylabel(yl); ax.grid(alpha=.3); ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, name), dpi=130); plt.close(fig)

res = {}
def run(key, xk, yk, form, xl, yl, png, flt=None, pt=None, xr=None):
    rows = [r for r in R if (flt is None or flt(r))]
    a, b, r2, s, n, x, y = fit([r[xk] for r in rows], [r[yk] for r in rows], form)
    res[key] = dict(a=a, b=b, R2=r2, s=s, n=n, form=form)
    plot(png, xl, yl, x, y, a, b, form, r2, n, *(pt or (None, None, None)), xr=xr)
    return a, b

LD = 18.5   # LOA de referencia (adoptada, ver decisiones)
pt = lambda k, lab: (LD, k, lab)
# LOA-B (manga total incl. defensas)
run('B_LOA', 'LOA', 'B', 'lin', 'LOA [m]', 'B total (BOA) [m]', 'reg_LOA_B.png')
run('T_LOA', 'LOA', 'T', 'lin', 'LOA [m]', 'Calado T (total) [m]', 'reg_LOA_T.png', flt=lambda r: r['T'] >= 0.9)
run('D_LOA', 'LOA', 'D', 'lin', 'LOA [m]', 'Puntal D [m]', 'reg_LOA_D.png', flt=lambda r: r['D'] < 3.0)
run('Lwl_LOA', 'LOA', 'LWL', 'lin', 'LOA [m]', 'Lw [m]', 'reg_LOA_Lw.png')
# Desplazamiento: se excluye rosca (Naiad 21 t) y se excluye acero (ya fuera)
run('disp_LOA', 'LOA', 'disp', 'pot', 'LOA [m]', 'Desplazamiento [t]', 'reg_LOA_disp.png',
    flt=lambda r: not r['name'].startswith('Naiad'))
run('P_LOA', 'LOA', 'P', 'lin', 'LOA [m]', 'Potencia instalada [kW]', 'reg_LOA_P.png',
    flt=lambda r: not r['name'].startswith('BWB Pilot 180') and r['P'] > 0)
run('pil_LOA', 'LOA', 'pil', 'lin', 'LOA [m]', 'Pasajeros/prácticos [-]', 'reg_LOA_personas.png')
# Personas totales
for r in R: r['pers'] = r['pil'] + (r['crew'] if r['crew'] == r['crew'] else 2)
run('pers_LOA', 'LOA', 'pers', 'lin', 'LOA [m]', 'Personas totales [-]', 'reg_LOA_personas_tot.png')
# Combustible: SOLO fichas de fabricante (F01). No se usa Combustible_lts de Ana (origen desconocido).
FF = [d for d in fuel_f01() if LOA0 <= d['LOA'] <= LOA1]
def fitF(xk, yk, rows):
    rows = [d for d in rows if d[xk] == d[xk] and d[yk] == d[yk]]
    a, b, r2, s, n, x, y = fit([d[xk] for d in rows], [d[yk] for d in rows], 'lin')
    return a, b, r2, s, n, x, y
a, b, r2, s, n, x, y = fitF('LOA', 'comb', FF)
res['comb_LOA'] = dict(a=a, b=b, R2=r2, s=s, n=n, form='lin', fuente='F01 fichas de fabricante')
plot('reg_LOA_comb.png', 'LOA [m]', 'Combustible [L] (fichas de fabricante)', x, y, a, b, 'lin', r2, n)
FA = [d for d in FF if d['aut'] == d['aut'] and d['comb'] > 0]
a, b, r2, s, n, x, y = fitF('comb', 'aut', FA)
res['aut_comb'] = dict(a=a, b=b, R2=r2, s=s, n=n, form='lin', fuente='F01 fichas de fabricante')
plot('reg_comb_autonomia.png', 'Combustible [L] (fichas de fabricante)', 'Autonomía [MN]', x, y, a, b, 'lin', r2, n, xr=(1500, 6000))
# Relacion de eslora (Lw/LOA) y B/LOA estadistica
bl = np.array([r['B']/r['LOA'] for r in R if r['B'] == r['B']])
ll = np.array([r['LWL']/r['LOA'] for r in R if r['LWL'] == r['LWL']])
res['B/LOA'] = dict(mean=bl.mean(), sd=bl.std(), n=len(bl)); res['Lw/LOA'] = dict(mean=ll.mean(), sd=ll.std(), n=len(ll))
# L/MN con datos de autonomia: L por MN (a velocidad de servicio/ maxima segun fuente)
lpm = [(d['comb']/d['aut'], d['name']) for d in FA]  # autonomia de ficha a vmax: cota baja de L/MN
res['L_por_MN'] = dict(valores=[(round(a, 1), n) for a, n in lpm], media=float(np.mean([a for a, _ in lpm])))

# Evaluacion en LOA=LD
ev = {}
for k, d in res.items():
    if 'a' in d and k not in ('aut_comb',):
        ev[k] = d['a']*LD+d['b'] if d['form'] == 'lin' else d['b']*LD**d['a']
res['eval_LOA18.5'] = ev
# Sensibilidad a LOA=21 m
res['eval_LOA21'] = {k: (d['a']*21+d['b'] if d['form'] == 'lin' else d['b']*21**d['a']) for k, d in res.items() if 'a' in d and k != 'aut_comb'}
# Relaciones por rango de eslora medias
for k in ('B_LOA','T_LOA','D_LOA','Lwl_LOA','disp_LOA','P_LOA','pil_LOA','pers_LOA','comb_LOA','aut_comb'):
    d = res[k]; print(f"{k:10s} {d['form']} a={d['a']:.4g} b={d['b']:.4g} R2={d['R2']:.2f} s={d['s']:.3g} n={d['n']}")
print('B/LOA', res['B/LOA']); print('Lw/LOA', res['Lw/LOA']); print('L/MN', res['L_por_MN'])
print('eval 18.5', {k: round(v, 3) for k, v in ev.items()})
print('eval 21', {k: round(v, 3) for k, v in res['eval_LOA21'].items()})
json.dump(res, open(os.path.join(OUT, 'c0_regresiones.json'), 'w'), indent=1, default=float)
