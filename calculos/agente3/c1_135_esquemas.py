"""A3-135 (C1 ronda 3): esquemas de ARREGLO del cuadernillo, listos para A5 (planta/perfil con aberturas de inundacion, tanques numerados,
marcas de calado y de francobordo, croquis de transposicion). Lee salida_c1/arreglo_general_c1.json (AG v13 + cambios A3-134), aberturas_c1.csv,
marcas_tabla.csv. Corre desde calculos/agente3:  python3 c1_135_esquemas.py
Salida (salida_c1/): esq_planta_aberturas.png, esq_perfil_aberturas.png, esq_tanques.png, esq_marcas_transposicion.png, tanques_listado.csv, esquemas_c1_spec.json
Ejes: x desde Ppp (espejo en flotacion) + a proa; y + estribor; z desde linea base. Cuadernillo: asiento + a popa, escora + a estribor [convencion a confirmar con A4/Maxsurf]."""
import os, sys, json, csv, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from casco import Casco
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "salida_c1")
c = Casco(); Lw = c.p.Lw
J = json.load(open(os.path.join(OUT, "arreglo_general_c1.json"), encoding="utf-8"))
AB = list(csv.DictReader(open(os.path.join(OUT, "aberturas_c1.csv"), encoding="utf-8")))
MK = list(csv.DictReader(open(os.path.join(OUT, "marcas_tabla.csv"), encoding="utf-8")))
xs = np.linspace(0.0, 20.3, 200); xk = np.linspace(0.0, 19.54, 200)
CL = {'E': 'tab:blue', 'W': 'tab:green', 'F': 'tab:gray', 'N': 'tab:red', 'FALTA': 'tab:orange'}
def f(v):
    try: return float(v)
    except: return float('nan')
def casilla_poly(): return [tuple(p) for p in J['cabina']['planta_exterior']]
def hull_plan(ax):
    yd = np.array([float(c.hd(x)) for x in xs])
    ax.plot(xs, yd, 'k', lw=1.2); ax.plot(xs, -yd, 'k', lw=1.2); ax.plot([0, 0], [-yd[0], yd[0]], 'k', lw=1.2)
    ax.plot([20.3], [0], 'k.', ms=2)
    ax.add_patch(Polygon(casilla_poly(), closed=True, fill=False, ec='dimgray', lw=1.2, ls='--'))
    ax.text(10.0, 0.0, 'CASILLA', ha='center', va='center', fontsize=8, color='dimgray')
    for xp in (0.0, Lw): ax.axvline(xp, color='r', lw=0.6); ax.text(xp, 3.6, 'Ppp' if xp == 0 else 'Ppr', color='r', fontsize=7, ha='center')
    for n in range(0, 42, 4): ax.text(0.5 * n, -3.35, f"#{n}", fontsize=5, color='gray', ha='center')
# ---------------- tanques (numeracion de popa a proa; combustible primero)
NUM = [('TF_E', 1, 'combustible', 'estribor'), ('TF_B', 2, 'combustible', 'babor'), ('TAD', 3, 'agua dulce', 'estribor'), ('TAG', 4, 'aguas grises', 'estribor'),
       ('TAN', 5, 'aguas negras', 'babor'), ('TAC_L', 6, 'aceite lubricante limpio', 'babor'), ('TAC_S', 7, 'aceite sucio', 'estribor'), ('TSL', 8, 'sentinas y lodos', 'crujia')]
UTIL = {'TF_E': 2157.5, 'TF_B': 2157.5, 'TAD': 200, 'TAG': 100, 'TAN': 120, 'TAC_L': 120}   # L utiles (A4: 4315 L ambos TF; A4-14/16); TAC_S/TSL: sin dato util de A4 en el JSON
T = {t['id']: t for t in J['tanques']}
rows = []
for tid, n, tipo, banda in NUM:
    t = T[tid]
    rows.append(dict(Nro=n, id=tid, tipo=tipo, banda=banda, x0=t['x0'], x1=t['x1'], y_int=t['y_interior'], z0=t['z0'], z1=t['z1'], V_bruto_m3=t['V_bruto_m3'], V_bruto_L=round(1000 * t['V_bruto_m3']),
                     V_util_L=UTIL.get(tid, ''), cx=t['cx'], cy=t['cy'], cz=t['cz'], fuente='arreglo_general_c1.json (zona; A4 fija el volumen util con la forma real)'))
with open(os.path.join(OUT, "tanques_listado.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# ---------------- 1. planta con aberturas
fig, ax = plt.subplots(figsize=(15, 5.5)); hull_plan(ax)
for r in AB:
    x0, x1, y0, y1 = f(r['x0']), f(r['x1']), f(r['y0']), f(r['y1'])
    if any(map(math.isnan, (x0, x1, y0, y1))) or r['id'] == 'TAN_TAG_TAD_VENTEO': continue
    col = CL.get(r['clase'], 'k')
    if r['id'].startswith('VENT_FIJA') or r['id'] == 'PARABRISAS': ax.plot([x0, x1], [y0, y1], color=col, lw=2, alpha=0.6); continue
    ax.add_patch(Rectangle((min(x0, x1) - 0.05, min(y0, y1) - 0.05), abs(x1 - x0) + 0.1, abs(y1 - y0) + 0.1, fc=col, ec=col, alpha=0.5))
    ax.annotate(r['id'], ((x0 + x1) / 2, (y0 + y1) / 2), (0, 8 if (y0 + y1) >= 0 else -12), textcoords='offset points', fontsize=5.5, rotation=45, ha='left')
for k, (t, cl) in enumerate([('E', 'tapa estanca con junta (E)'), ('W', 'puerta/ventana estanca a la intemperie (W)'), ('F', 'vidrio fijo (F)'), ('N', 'no estanca: ventilacion/llenado (N)')]):
    ax.plot([], [], 's', color=CL[t], label=cl)
ax.set_xlim(-0.8, 21.5); ax.set_ylim(-3.6, 3.9); ax.set_aspect('equal'); ax.grid(alpha=0.2)
ax.set_xlabel('x desde Ppp [m]'); ax.set_ylabel('y [m] (+ estribor)'); ax.legend(fontsize=7, ncol=4, loc='upper right')
ax.set_title('C1.2.2 PLANTA de cubierta: aberturas de inundacion descendente (AG v13 + cambios C1 A3-134). Escala de plano: 1:50 [A5]. Angulos de inundacion: ver tabla (los oficiales: motor A4)')
fig.tight_layout(); fig.savefig(os.path.join(OUT, "esq_planta_aberturas.png"), dpi=140); plt.close(fig)
# ---------------- 2. perfil con aberturas
def hull_profile(ax):
    ax.plot(xk, [float(c.zk(x)) for x in xk], 'k', lw=1.2)
    zs = np.linspace(0.98, 3.2, 40); ax.plot([float(c.x_stem(z)) for z in zs], zs, 'k', lw=1.2)
    zt = np.linspace(float(c.zk(0)), 2.55, 20); ax.plot([float(c.x_transom(z)) for z in zt], zt, 'k', lw=1.2)
    ax.plot(xs, [float(c.zd(x)) for x in xs], 'k', lw=1.2)
    ax.plot([0, 20.3], [0, 0], color='gray', lw=0.5, ls=':'); ax.text(-0.7, 0.05, 'LB (z=0)', fontsize=6)
    ax.plot([0, Lw], [0.989, 0.915], 'b', lw=1.0, label='flotacion plena carga (Tpp 0,989 / Tpr 0,915)')
    ax.add_patch(Rectangle((7.5, 2.95), 5.5, 2.1, fill=False, ec='dimgray', ls='--')); ax.text(8.0, 4.7, 'CASILLA', fontsize=7, color='dimgray')
    for xp in (0.0, Lw): ax.axvline(xp, color='r', lw=0.6)
fig, ax = plt.subplots(figsize=(15, 5.5)); hull_profile(ax)
for r in AB:
    x0, x1, z = f(r['x0']), f(r['x1']), f(r['z_inf'])
    if math.isnan(z) or math.isnan(x0): continue
    col = CL.get(r['clase'], 'k'); ax.plot([x0, x1], [z, z], color=col, lw=3)
    ax.annotate(r['id'], ((x0 + x1) / 2, z), (0, 4 + 5 * (hash(r['id']) % 3)), textcoords='offset points', fontsize=5, rotation=60, ha='left')
dd = [(7.60, 8.40, 3.55, 4.35)]
for (a, b, z0, z1) in dd: ax.add_patch(Rectangle((a, z0), b - a, z1 - z0, fc='tab:red', alpha=0.25)); ax.text(a, z1 + 0.05, 'rejilla toma E3', fontsize=5.5)
ax.add_patch(Rectangle((7.60, 2.45), 0.8, 1.9, fill=False, ec='tab:red', ls=':'))   # casing (vista lateral)
ax.set_xlim(-0.8, 21.5); ax.set_ylim(-0.6, 5.9); ax.set_aspect('equal'); ax.grid(alpha=0.2); ax.legend(fontsize=7, loc='upper right')
ax.set_xlabel('x desde Ppp [m]'); ax.set_ylabel('z desde linea base [m]'); ax.set_title('C1.2.2 PERFIL: cotas z (borde inferior) de las aberturas de inundacion; la linea es el borde inferior de cada abertura. Esc. 1:50 [A5]')
fig.tight_layout(); fig.savefig(os.path.join(OUT, "esq_perfil_aberturas.png"), dpi=140); plt.close(fig)
# ---------------- 3. tanques en planta y perfil con numeracion
fig, (a1, a2) = plt.subplots(2, 1, figsize=(15, 9)); hull_plan(a1); hull_profile(a2)
colt = {'combustible': 'tab:orange', 'agua dulce': 'tab:blue', 'aguas grises': 'tab:gray', 'aguas negras': 'tab:brown', 'aceite lubricante limpio': 'gold', 'aceite sucio': 'olive', 'sentinas y lodos': 'black'}
for r in rows:
    t = T[r['id']]; sg = t['signo_banda']; xm = (t['x0'] + t['x1']) / 2
    ya, yb = t['y_interior'], min(t['y_exterior_max'], float(c.semimanga(xm, (t['z0'] + t['z1']) / 2)[0]) - 0.05)
    if r['id'] == 'TSL': ya, yb = -0.2, 0.2
    ys = (sg * ya, sg * yb) if r['id'] != 'TSL' else (ya, yb)
    cl = colt[r['tipo']]
    a1.add_patch(Rectangle((t['x0'], min(ys)), t['x1'] - t['x0'], abs(ys[1] - ys[0]), fc=cl, alpha=0.45, ec='k', lw=0.6))
    a1.text(xm, (ys[0] + ys[1]) / 2, f"N° {r['Nro']}", ha='center', va='center', fontsize=7, weight='bold')
    a2.add_patch(Rectangle((t['x0'], t['z0']), t['x1'] - t['x0'], t['z1'] - t['z0'], fc=cl, alpha=0.45, ec='k', lw=0.6))
    a2.text(xm, t['z1'] + 0.08 + 0.12 * (r['Nro'] % 2), f"N° {r['Nro']}", ha='center', fontsize=7, weight='bold')
txt = "\n".join(f"N° {r['Nro']}  {r['id']:6s} {r['tipo']:24s} {r['banda']:9s} V bruto {r['V_bruto_L']:5d} L" + (f"  util {r['V_util_L']:.0f} L" if r['V_util_L'] != '' else '') for r in rows)
a1.text(21.5, 3.7, txt, fontsize=6, family='monospace', va='top', ha='right', bbox=dict(fc='white', ec='gray'))
a1.set_xlim(-0.8, 21.5); a1.set_ylim(-3.6, 3.9); a1.set_aspect('equal'); a1.set_title('C1 hoja de TANQUES (planta y perfil), numeracion N° 1-8 (de combustible a sentinas). Volumenes definitivos: A4 [layout_A4]. Esc. 1:50 [A5]')
a2.set_xlim(-0.8, 21.5); a2.set_ylim(-0.6, 5.9); a2.set_aspect('equal')
fig.tight_layout(); fig.savefig(os.path.join(OUT, "esq_tanques.png"), dpi=140); plt.close(fig)
# ---------------- 4. marcas de calado y de francobordo + croquis de transposicion
fig, ax = plt.subplots(figsize=(15, 6.2)); hull_profile(ax)
for m in MK:
    xm, d = f(m['x']), f(m['z'])
    ax.plot([xm - 0.12, xm + 0.12], [d, d], 'g', lw=3); ax.text(xm + 0.18, d - 0.05, m['cifra'], fontsize=6, color='g')
ax.text(0.2, 1.65, 'MARCAS POPA\n(espejo, |y| 0,90,\nx_a = 0,00)', fontsize=7, color='g'); ax.text(16.2, 1.65, 'MARCAS PROA\n(costado, x_f = 16,00;\n3,50 m a popa de Ppr)', fontsize=7, color='g')
FBJ = json.load(open(os.path.join(OUT, 'francobordo_141.json'))); xmid = FBJ['x_c']; zdk = FBJ['zd_centro']; TLL = FBJ['z_wl_centro']
ax.add_patch(Circle((xmid, TLL), 0.15, fill=False, ec='darkorange', lw=1.5)); ax.plot([xmid - 0.225, xmid + 0.225], [TLL, TLL], 'darkorange', lw=1.5)
ax.plot([xmid - 0.15, xmid + 0.15], [zdk, zdk], 'darkorange', lw=3)
ax.annotate(f'marca de francobordo 5/03 (A3-141/142): disco Ø300 + linea 450x25, T_LL = calado de proyecto {TLL:.3f}; x = {xmid:.2f}', (xmid, TLL), (xmid + 0.6, 0.15), arrowprops=dict(arrowstyle='->', lw=0.6), fontsize=7, color='darkorange')
ax.annotate('linea de cubierta 300x25 (borde sup. en z cubierta)', (xmid, zdk), (xmid + 0.6, zdk + 0.8), arrowprops=dict(arrowstyle='->', lw=0.6), fontsize=7, color='darkorange')
ax.annotate('hélice: punta z = -0,298 -> calado a hélice = lectura + 0,30', (1.3, -0.298), (3.0, -0.5), arrowprops=dict(arrowstyle='->', lw=0.6), fontsize=7)
ax.text(0.0, 5.2, 'Ppp', color='r', fontsize=8); ax.text(Lw, 5.2, 'Ppr', color='r', fontsize=8)
form = ("TRANSPOSICION (calados medidos desde la linea base, asiento + por popa):\n"
        "  d_a = lectura de popa (x_a = 0,00) ; d_f = lectura de proa (x_f = 16,00) ; Lw = 19,50\n"
        "  T_pp = d_a        T_pr = d_a + 1,21875 (d_f - d_a)        T_m = (T_pp + T_pr)/2        t = T_pp - T_pr\n"
        "  inversa:  d_a = T_pp ;  d_f = T_pp - 0,82051 t ;   T_LCF = T_pp - t LCF/Lw\n"
        "  entrada a tablas:  Delta = Delta_tab(T_m) + 100 t TPC (Lw/2 - LCF)/Lw   (o tabla Delta-LCG de A4)")
ax.text(-0.6, 5.85, form, fontsize=7, family='monospace', va='top', bbox=dict(fc='white', ec='gray'))
ax.set_xlim(-0.8, 21.5); ax.set_ylim(-0.8, 6.0); ax.set_aspect('equal'); ax.grid(alpha=0.2); ax.legend(fontsize=7, loc='lower right')
ax.set_xlabel('x desde Ppp [m]'); ax.set_ylabel('z desde linea base [m]'); ax.set_title('C1.1.5 PERFIL: marcas de calado (29/71 + HSC 2.7.8), francobordo (A3-141) y croquis de transposicion. Esc. 1:50 [A5]')
fig.tight_layout(); fig.savefig(os.path.join(OUT, "esq_marcas_transposicion.png"), dpi=140); plt.close(fig)
# ---------------- spec para A5
spec = dict(descripcion='A3-135: datos de los esquemas de arreglo del cuadernillo C1 (para A5). Escala sugerida 1:50 en A3 apaisado.', ejes='x desde Ppp (+proa), y + estribor, z desde linea base [m]',
            aberturas=[{k: r[k] for k in ('id', 'clase', 'x0', 'x1', 'y0', 'y1', 'z_inf', 'brazola_m', 'phi_E', 'phi_B')} for r in AB],
            tanques=rows, marcas_calado=MK,
            marca_francobordo=dict(x=round(xmid, 3), z_linea_cubierta=round(zdk, 3), z_centro_disco=round(TLL,3), x_LCF_HSC=round(FBJ['x_LCF'],3), Fb_geom_mm=round(FBJ['Fb_geom_mm'],1), L_fb=round(FBJ['L'],3), D_fb=round(FBJ['D_fb'],3), H_B_proa=round(FBJ['H_B'],3), disco_mm=300, linea_mm='450 x 25', linea_cubierta_mm='300 x 25', nota='A3-141/142: formula 5/03 Ap.I 2.3 verificada (F40); T_LL = calado de proyecto plena carga; anillo HSC 2.9 en LCF cae bajo el pantoque'),
            transposicion=dict(x_a=0.0, x_f=16.0, Lw=Lw, T_pp='d_a', T_pr='d_a + 1.21875*(d_f - d_a)', d_f='T_pp - 0.82051*t', delta_tab='Delta_tab(T_m) + 100*t*TPC*(Lw/2 - LCF)/Lw'),
            casing_tomas_E3=[dict(id=t['id'], **t['casing']) for t in J['c1_cambios']['tomas_aire_E3']],
            archivos=['esq_planta_aberturas.png', 'esq_perfil_aberturas.png', 'esq_tanques.png', 'esq_marcas_transposicion.png', 'tanques_listado.csv', 'aberturas_c1.csv', 'marcas_tabla.csv', 'esq_marcado_perfil.png', 'esq_marcado_popa.png', 'compartimentos_143.csv', 'averias_143.csv', 'aberturas_hsc_142.csv', 'francobordo_141.json'])
json.dump(spec, open(os.path.join(OUT, "esquemas_c1_spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("OK", xmid, zdk)
