"""Pasada de suavidad (fairness) sobre la IGES del casco C0 v14 (solo lectura).
Salida: salida/*.png, salida/graficos_suavidad_C0_v14.pdf, salida/tabla_saltos.txt
Uso: python3 calculos/suavidad_casco_C0/analisis.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'agente3'))
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from curvas import *
from casco import Casco
from sensibilidad import CascoF1, CascoF2, CascoF3

OUT = os.path.join(HERE, 'salida'); os.makedirs(OUT, exist_ok=True)
COL = ['#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac', '#008a17', '#6a4ce2', '#ec4647']
TXT, TXT2, GRID = '#191919', '#666666', '#e5e5e5'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': TXT2, 'axes.labelcolor': TXT, 'xtick.color': TXT2, 'ytick.color': TXT2,
                     'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': 0.6, 'axes.spines.top': False, 'axes.spines.right': False,
                     'lines.linewidth': 1.6, 'legend.frameon': False})

S = superficies(); c = Casco()
Bk, Bc, Bd = borde_bs(S['FONDO_E'], 1), borde_bs(S['FONDO_E'], 0), borde_bs(S['COSTA_E'], 0)
Bstem = borde_bs(S['PROA_E'], 1); Bdp = borde_bs(S['PROA_E'], 0)
u = np.linspace(0, 1, 20001)

# zonas marcadas (x [m], etiqueta corta)
MARCAS = [(0.1, 'A espejo'), (5.85, 'C s_f pantoque'), (14.63, 'B nodo beta 0,75'), (18.53, 'D nodo beta 0,95'), (19.5, 'P pie de roda'), (20.28, 'E union PROA')]

def marcas(ax, sel=None):
    for x, t in MARCAS:
        if sel and t[0] not in sel: continue
        ax.axvline(x, color=TXT2, lw=0.7, ls=':')
        ax.text(x, 1.0, ' ' + t[0], transform=ax.get_xaxis_transform(), va='top', ha='left', color=TXT2, fontsize=8)

def kcurve(B, i, j, uu=u):
    k, dk = curv_bs(B, i, j, uu); P = B(uu); return P[:, 0], k

figs = []
# ---------------- Fig 1: curvas guia
f, ax = plt.subplots(5, 1, figsize=(10, 12), sharex=True)
items = [(Bk, 0, 2, 'Quilla / roda: perfil  z(x)', [(Bstem, 0, 2)]), (Bc, 0, 1, 'Pantoque: planta  y(x)', []), (Bc, 0, 2, 'Pantoque: perfil  z(x)', []),
         (Bd, 0, 1, 'Trancanil: planta  y(x)', [(Bdp, 0, 1)]), (Bd, 0, 2, 'Trancanil: perfil  z(x)', [(Bdp, 0, 2)])]
for a, (B, i, j, tit, ext) in zip(ax, items):
    x, k = kcurve(B, i, j)
    for Be, ie, je in ext:
        xe, ke = kcurve(Be, ie, je, np.linspace(0, 1, 2001)); x = np.r_[x, xe]; k = np.r_[k, ke]
    a.plot(x, k, color=COL[0]); a.set_title(tit, loc='left', fontsize=10, color=TXT)
    lim = np.percentile(np.abs(k), 98.5) * 1.6 + 1e-3; a.set_ylim(-lim, lim); a.set_ylabel('curvatura [1/m]')
    marcas(a)
ax[-1].set_xlabel('x [m] desde Ppp (positivo a proa)')
f.suptitle('Fig. 1 - Curvatura de las curvas guia de la IGES C0 v14 (escala recortada; picos fuera de escala = quiebres)', x=0.01, ha='left', fontsize=11, color=TXT)
f.tight_layout(); f.savefig(os.path.join(OUT, 'fig1_curvas_guia.png'), dpi=150); figs.append(f)

# ---------------- Fig 2 y 3: lineas de agua y buttocks (se ocultan +-0,25 m alrededor del cruce con el pantoque, que es arista viva)
K, C, D = rulings(S)
def oculta_pantoque(x, v, cruce):
    m = np.ones_like(x, bool)
    for xc in cruce: m &= np.abs(x - xc) > 0.25
    return np.where(m, v, np.nan)
f, ax = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
for n, z in enumerate([0.3, 0.5, 0.7, 0.98, 1.2, 1.5, 2.0]):
    x, y = linea_agua(K, C, D, z); m = ~np.isnan(x); x, y = x[m], y[m]
    # cruce con el pantoque: x donde zc(x) = z
    zc = np.interp(x, C[:, 0], C[:, 2]); cr = x[np.where(np.diff(np.sign(zc - z)) != 0)[0]]
    xx, yy, k = curv_xy(x, y); k = oculta_pantoque(xx, k, cr)
    k = np.convolve(np.nan_to_num(k), np.ones(5) / 5, 'same') * np.where(np.isnan(k), np.nan, 1)
    ax[0].plot(xx, k, color=COL[n % 8], lw=1.2, label=f'LA z = {z:.2f} m')
ax[0].set_ylim(-0.3, 0.12); ax[0].set_ylabel('curvatura y(x) [1/m]'); ax[0].legend(ncol=4, fontsize=8, loc='lower left')
ax[0].set_title('Lineas de agua (ocultos +-0,25 m en el cruce con el pantoque, arista viva intencional)', loc='left', fontsize=10)
marcas(ax[0])
for n, yb in enumerate([0.25, 0.5, 1.0, 1.5, 2.0, 2.5]):
    x, z = buttock(K, C, D, yb); m = ~np.isnan(x); x, z = x[m], z[m]
    yc = np.interp(x, C[:, 0], C[:, 1]); cr = x[np.where(np.diff(np.sign(yc - yb)) != 0)[0]]
    xx, zz, k = curv_xy(x, z); k = oculta_pantoque(xx, k, cr)
    ax[1].plot(xx, k, color=COL[n % 8], lw=1.2, label=f'buttock y = {yb:.2f} m')
ax[1].set_ylim(-0.15, 0.9); ax[1].set_ylabel('curvatura z(x) [1/m]'); ax[1].legend(ncol=3, fontsize=8, loc='upper left')
ax[1].set_title('Buttocks (idem)', loc='left', fontsize=10); ax[1].set_xlabel('x [m]'); marcas(ax[1])
f.suptitle('Fig. 2 - Curvatura de lineas de agua y buttocks de la IGES C0 v14', x=0.01, ha='left', fontsize=11)
f.tight_layout(); f.savefig(os.path.join(OUT, 'fig2_lineas_agua_buttocks.png'), dpi=150); figs.append(f)

# ---------------- Fig 3: astilla muerta y abanico por seccion
uu = np.linspace(0, 1, 8001); Pk, Pc, Pd = Bk(uu), Bc(uu), Bd(uu); x = Pc[:, 0]
m = Pc[:, 1] > 0.02
beta = np.degrees(np.arctan2(Pc[:, 2] - Pk[:, 2], Pc[:, 1]))
flare = np.degrees(np.arctan2(Pd[:, 1] - Pc[:, 1], Pd[:, 2] - Pc[:, 2]))
f, ax = plt.subplots(3, 1, figsize=(10, 9), sharex=True)
ax[0].plot(x[m], beta[m], color=COL[0], label='astilla muerta beta (IGES)'); ax[0].plot(x[m], flare[m], color=COL[1], label='abanico del costado (IGES)')
xs = np.linspace(0, 20.2, 2000); ax[0].plot(xs, CascoF1().beta(xs), color=COL[2], ls='--', lw=1.2, label='beta suavizado (correccion F1)')
ax[0].set_ylabel('grados'); ax[0].legend(fontsize=8, loc='upper left'); ax[0].set_title('Seccion: astilla muerta y abanico', loc='left', fontsize=10); marcas(ax[0])
d2 = np.gradient(np.gradient(beta, x), x)
d2s = np.gradient(np.gradient(CascoF1().beta(xs), xs), xs)
ax[1].plot(x[m], d2[m], color=COL[0], label='d2 beta/dx2 IGES'); ax[1].plot(xs, d2s, color=COL[2], ls='--', lw=1.2, label='F1')
ax[1].set_ylim(-15, 25); ax[1].set_ylabel('grados/m2'); ax[1].legend(fontsize=8); ax[1].set_title('Variacion de la astilla muerta: escalones = quiebre de curvatura del fondo', loc='left', fontsize=10); marcas(ax[1])
d2f = np.gradient(np.gradient(flare, x), x)
ax[2].plot(x[m], d2f[m], color=COL[1]); ax[2].set_ylim(-20, 20); ax[2].set_ylabel('grados/m2'); ax[2].set_xlabel('x [m]')
ax[2].set_title('d2(abanico)/dx2', loc='left', fontsize=10); marcas(ax[2])
f.suptitle('Fig. 3 - Evolucion de la forma de las secciones (fondo y costado son rectos en cada seccion)', x=0.01, ha='left', fontsize=11)
f.tight_layout(); f.savefig(os.path.join(OUT, 'fig3_secciones_beta_abanico.png'), dpi=150); figs.append(f)

# ---------------- Fig 4: detalles con peine de curvatura (actual vs correccion)
def peine(ax, x, y, k, esc, color, n=6):
    d1 = np.gradient(y, x); nx, ny = -d1 / np.hypot(1, d1), 1 / np.hypot(1, d1)
    for t in range(0, len(x), n):
        ax.plot([x[t], x[t] - esc * k[t] * nx[t]], [y[t], y[t] - esc * k[t] * ny[t]], color=color, lw=0.5, alpha=0.7)
    ax.plot(x - esc * k * nx, y - esc * k * ny, color=color, lw=0.8, alpha=0.9)
f, ax = plt.subplots(2, 2, figsize=(11, 8.5))
# (a) pie de roda, perfil quilla
c2 = CascoF2(); xs = np.linspace(17.5, c.x_top, 700)
for cc, col, lab in ((c, COL[0], 'IGES / modelo actual'), (c2, COL[1], 'correccion F2 (quintica G2)')):
    z = cc.zk(xs); d1 = np.gradient(z, xs); k = np.gradient(d1, xs) / (1 + d1**2)**1.5
    ax[0, 0].plot(xs, z, color=col, label=lab); peine(ax[0, 0], xs, z, -k, 0.25, col)
ax[0, 0].axhline(0.98, color=TXT2, lw=0.7, ls='--'); ax[0, 0].text(17.6, 1.0, 'flotacion T = 0,98 m', color=TXT2, fontsize=8)
ax[0, 0].set_aspect('equal'); ax[0, 0].set_title('P - Pie de roda (perfil de quilla) + peine de curvatura', loc='left', fontsize=10); ax[0, 0].legend(fontsize=8, loc='upper left')
ax[0, 0].set_xlabel('x [m]'); ax[0, 0].set_ylabel('z [m]')
# (b) curvatura pie de roda
for cc, col in ((c, COL[0]), (c2, COL[1])):
    z = cc.zk(xs); d1 = np.gradient(z, xs); k = np.gradient(d1, xs) / (1 + d1**2)**1.5; ax[0, 1].plot(xs, k, color=col)
ax[0, 1].axvline(19.5, color=TXT2, lw=0.7, ls=':'); ax[0, 1].set_title('P - Curvatura de quilla/roda: salto 0,12 -> 2,1 1/m en Ppr', loc='left', fontsize=10)
ax[0, 1].set_xlabel('x [m]'); ax[0, 1].set_ylabel('1/m')
# (c) pantoque en planta s_f
c3 = CascoF3(); xs = np.linspace(4.5, 8.5, 1500); xi, ki = kcurve(Bc, 0, 1); m = (xi > 4.5) & (xi < 8.5)
ax[1, 0].plot(xi[m], ki[m], color=COL[0], label='IGES actual')
y3 = c3.hc(xs); d1 = np.gradient(y3, xs); ax[1, 0].plot(xs, np.gradient(d1, xs) / (1 + d1**2)**1.5, color=COL[1], label='correccion F3 (suavizado local sigma 0,30 m)')
ax[1, 0].axvline(5.85, color=TXT2, lw=0.7, ls=':'); ax[1, 0].legend(fontsize=8, loc='lower right'); ax[1, 0].set_xlabel('x [m]'); ax[1, 0].set_ylabel('1/m')
ax[1, 0].set_title('C - Pantoque en planta: curvatura en el arranque del cierre de proa', loc='left', fontsize=10)
# (d) trancanil en planta cerca del espejo
xi, ki = kcurve(Bd, 0, 1); m = xi < 1.5; ax[1, 1].plot(xi[m], ki[m], color=COL[0], label='trancanil planta')
xi, ki = kcurve(Bc, 0, 1); m = xi < 1.5; ax[1, 1].plot(xi[m], ki[m], color=COL[2], label='pantoque planta')
xi, ki = kcurve(Bd, 0, 2); m = xi < 1.5; ax[1, 1].plot(xi[m], ki[m], color=COL[1], label='trancanil perfil')
ax[1, 1].set_ylim(-0.5, 1.5); ax[1, 1].legend(fontsize=8); ax[1, 1].set_xlabel('x [m]'); ax[1, 1].set_ylabel('1/m')
ax[1, 1].set_title('A - Ultimos 0,2 m contra el espejo: gancho de la interpolacion', loc='left', fontsize=10)
f.suptitle('Fig. 4 - Detalle de las zonas P, C y A', x=0.01, ha='left', fontsize=11)
f.tight_layout(); f.savefig(os.path.join(OUT, 'fig4_detalles.png'), dpi=150); figs.append(f)

with PdfPages(os.path.join(OUT, 'graficos_suavidad_C0_v14.pdf')) as pdf:
    for f in figs: pdf.savefig(f)

# ---------------- tabla de saltos de curvatura (k(x+h) - k(x-h), h = 0,15 m) en lineas representativas
def salto(xv, kv, x0, h=0.15):
    return float(np.interp(x0 + h, xv, kv) - np.interp(x0 - h, xv, kv))
lin = []
xk, kk = kcurve(Bk, 0, 2); xk2, kk2 = kcurve(Bstem, 0, 2, np.linspace(0, 1, 2001)); xk = np.r_[xk, xk2]; kk = np.r_[kk, kk2]
lin.append(('quilla perfil', xk, kk))
for nm, B, i, j in (('pantoque planta', Bc, 0, 1), ('pantoque perfil', Bc, 0, 2), ('trancanil planta', Bd, 0, 1), ('trancanil perfil', Bd, 0, 2)):
    xv, kv = kcurve(B, i, j); lin.append((nm, xv, kv))
for z in (0.5, 0.7):
    x, y = linea_agua(K, C, D, z); m = ~np.isnan(x); xx, yy, k = curv_xy(x[m], y[m]); lin.append((f'LA z={z}', xx, k))
for yb in (0.5, 1.0, 1.5):
    x, z = buttock(K, C, D, yb); m = ~np.isnan(x); xx, zz, k = curv_xy(x[m], z[m]); lin.append((f'buttock y={yb}', xx, k))
puntos = [3.9, 4.875, 5.85, 9.75, 14.0, 14.625, 18.525, 19.5]
with open(os.path.join(OUT, 'tabla_saltos.txt'), 'w') as fo:
    fo.write('Salto de curvatura Dk = k(x+0,15) - k(x-0,15) [1/m] en la IGES C0 v14 (vacio = la curva no pasa por ahi o cruza el pantoque)\n')
    fo.write('curva'.ljust(18) + ''.join(f'{p:>9.3f}' for p in puntos) + '\n')
    for nm, xv, kv in lin:
        fila = nm.ljust(18)
        for p in puntos:
            fila += f'{salto(xv, kv, p):>9.3f}' if xv.min() + 0.15 < p < xv.max() - 0.15 else ' ' * 9
        fo.write(fila + '\n')
print(open(os.path.join(OUT, 'tabla_saltos.txt')).read())
