"""R-07 (revision C0): calado de diseno previsto vs calado obtenido.  Agente 3.  SI: m, t.
Compara T casco (0,98 m) y T total con helices (1,15 m) con la regresion T-LOA (muestra), los modelos y los comparables,
poniendolos en la MISMA definicion (calado maximo total = casco + apendices).  [EST] = estimado/no verificado."""
import json, os
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__))
reg = json.load(open(os.path.join(H, 'c0_regresiones.json')))['T_LOA']
LOA = 21.0
T_reg = reg['a'] * LOA + reg['b']; s = reg['s']
T_casco, apend = 0.98, 0.172          # calado de trazado; prof. de la punta de pala bajo la linea base (A3-25/c04_arreglo, A4 0,172 m)
T_tot = T_casco + apend
print(f"Regresion T-LOA a LOA={LOA}: {T_reg:.3f} m (sigma {s:.3f}, n={reg['n']}, R2={reg['R2']:.2f})")
for nm, T in (('T casco', T_casco), ('T total con helices', T_tot)):
    print(f"  {nm} {T:.3f} m: {100*(T/T_reg-1):+.0f} %  = {(T-T_reg)/s:+.1f} sigma")
# --- Modelos (A3-03, F01). Definicion publicada = calado maximo (casco + helices/skeg), salvo duda [EST]
mod = [  # nombre, LOA, Lw, b_est (B - 0.5), T_pub, Delta_t (plena carga si se dispone)
 ('M1 ORC 181', 18.55, 17.40, 5.0, 1.55, 28.0),
 ('M2 ORC 156', 16.00, 14.94, 4.5, 1.42, None),
 ('M3 Cheoy Lee 15', 15.0, 13.65, 4.2, 1.35, None),
 ('Holyhead 15 m', 16.5, 14.5, 4.3, 1.30, 24.0),
 ('Naiad 17.3', 17.3, 15.0, 5.1, 1.50, 21.0),
]
APE = 0.55   # [EST] A3-08/A3-11: hundimiento de helices+skeg bajo la quilla que se asumio al dimensionar (0,55-0,60 m)
print("\nCB implicito de los modelos si T_casco = T_pub - 0,55 m [EST] (b = B-0,5; rho 1,025):")
rows = []
for n, loa, lw, b, T, D in mod:
    Tc = T - APE
    cb = D / 1.025 / (lw * b * Tc) if D else float('nan')
    print(f"  {n:16s} T_pub {T:.2f}  T_casco_est {Tc:.2f}  T_casco/Lw {Tc/lw:.3f}  CB_est {cb:.3f}")
    rows.append((n, loa, T, Tc, lw))
print(f"  PROYECTO         T_tot {T_tot:.2f}  T_casco {T_casco:.2f}  T_casco/Lw {T_casco/19.5:.3f}  CB 0,337 (calculado)")
# --- T necesario en el casco para otros CB (volumen 34,03 m3, Lw 19,5, bwl 5,289)
V, Lw, bwl = 34.0331, 19.5, 5.2891
print("\nT casco necesario para el volumen de diseno segun CB (V/(Lw*bwl*T)):")
tab = []
for cb in (0.337, 0.30, 0.28, 0.25, 0.22):
    Tn = V / (cb * Lw * bwl); tab.append((cb, Tn, Tn + apend))
    print(f"  CB {cb:.3f}: T casco {Tn:.2f} m ; T total (con 0,172 m de helice) {Tn+apend:.2f} m")
# T para canal: limite 1,5 m (A3-03/A4-08) -> margen
print(f"\nMargen frente al limite de canal 1,5 m [EST]: {1.5-T_tot:.2f} m ; calado a popa con 8 cm de asiento: 1,014 m casco (informe)")
# --- grafico
fig, ax = plt.subplots(figsize=(6.4, 4.4))
xs = np.linspace(14, 23, 50); ys = reg['a'] * xs + reg['b']
ax.plot(xs, ys, 'k-', label=f"Regresion T-LOA (n={reg['n']}, R2={reg['R2']:.2f})")
ax.fill_between(xs, ys - s, ys + s, color='0.85', label=r'$\pm1\sigma$ (0,21 m)')
ax.scatter([r[1] for r in rows], [r[2] for r in rows], c='#2a6f97', s=28, label='modelos/comparables (T publicado, total)')
for r in rows: ax.annotate(r[0], (r[1], r[2]), fontsize=6, xytext=(3, 3), textcoords='offset points')
ax.scatter([21], [T_tot], marker='*', s=150, c='#d62828', zorder=5, label='Proyecto, T total 1,15 m')
ax.scatter([21], [T_casco], marker='v', s=60, c='#d62828', zorder=5, label='Proyecto, T casco 0,98 m')
ax.scatter([r[1] for r in rows], [r[3] for r in rows], marker='x', c='#777', s=22, label='modelos: T casco est. (T-0,55) [EST]')
ax.set_xlabel('LOA [m]'); ax.set_ylabel('Calado [m]'); ax.set_ylim(0.6, 2.1); ax.grid(alpha=.3); ax.legend(fontsize=6, loc='upper left')
ax.set_title('R-07: calado del proyecto vs regresion y modelos', fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(H, 'r07_calado.png'), dpi=200)
