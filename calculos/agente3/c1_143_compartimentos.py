"""A3-143 (C1 ronda 4): geometria de compartimientos BH0-BH5 / E1-E6 y extension de averia HSC 2.6.7-2.6.10 (insumo para A4: hipotesis de averia, C1.1.6).
Corre desde calculos/agente3:  python3 c1_143_compartimentos.py -> salida_c1/compartimentos_143.csv, averias_143.csv, compartimentos_143.txt
V a cubierta y V bajo la flotacion de proyecto: integracion de area_sumergida (casco moldeado, sin espesor de chapa). Permeabilidades: HSC 2.6.2 vs [EST] de A4 (espacios_A4.csv)."""
import os, sys, json, csv, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from casco import Casco, _simpson
import c0_v14 as V14      # A3-192 (v14): compartimientos con el vacio del tunel restado (CascoTunel)
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "salida_c1")
c = V14.CT; Lw = c.p.Lw      # A3-192: casco CON el vacio de los 2 tuneles (area_sumergida lo resta: E1 y E2 pierden volumen)
J = json.load(open(os.path.join(OUT, "arreglo_general_c1.json"), encoding="utf-8"))
out = []
def P(s=""):
    print(s); out.append(s)
Tpp, Tpr = 1.022, 0.926      # A3-192 (v14): C1 de A4-179 (v13: 0,989 / 0,915)
asi = math.degrees(math.atan((Tpp - Tpr) / Lw)); Tm = (Tpp + Tpr) / 2
def vol(x0, x1, calado, asiento=0.0, n=41):
    x = np.linspace(x0, x1, n); A = np.array([c.area_sumergida(xx, calado, 0.0, asiento)['area'] for xx in x])
    xc = _simpson(A * x, x) / _simpson(A, x); return _simpson(A, x), xc
A4 = {'E1': (20.3772, 0.95), 'E2': (37.5601, 0.85), 'E3': (48.7250, 0.85), 'E4': (40.4946, 0.95), 'E5': (29.3635, 0.60), 'E6': (6.2945, 0.95)}
HSC = {'E1': 0.85, 'E2': 0.85, 'E3': 0.85, 'E4': 0.95, 'E5': 0.60, 'E6': 0.95}   # 2.6.2: maquinas 85; alojamiento 95; provisiones 60; espacios perdidos 95
tanq = {}
for t in J['tanques']:
    for e in J['espacios']:
        if e['x0'] - 1e-6 <= (t['x0'] + t['x1']) / 2 <= e['x1'] + 1e-6: tanq.setdefault(e['id'], []).append(t)
rows = []
P("== Compartimientos (E1-E6 entre BH0-BH5; AG v14 + C1) ==")
P("id   x0     x1     L [m]  V cubierta [m3] (A4)   V bajo flotacion proyecto [m3]   centro x   perm A4  perm HSC 2.6.2   V tanques [m3]")
for e in J['espacios']:
    i = e['id']; x0, x1 = e['x0'], e['x1']
    V, xcg = vol(x0, x1, 3.6)
    Vw, xw = vol(x0, min(x1, 19.43), Tm, asi)
    Vt = sum(t['V_bruto_m3'] for t in tanq.get(i, []))
    rows.append(dict(id=i, x0=x0, x1=x1, L=round(x1 - x0, 3), V_cubierta=round(V, 2), V_A4=A4[i][0], V_flotacion=round(Vw, 2), x_cg=round(xcg, 2), perm_A4=A4[i][1], perm_HSC=HSC[i], V_tanques=round(Vt, 3)))
    P(f"{i}  {x0:5.2f}  {x1:5.2f}  {x1-x0:5.2f}   {V:7.2f}  ({A4[i][0]:6.2f}; {100*(V/A4[i][0]-1):+.1f} %)   {Vw:7.2f}   {xcg:6.2f}   {A4[i][1]:.2f}   {HSC[i]:.2f}   {Vt:.3f}")
P(f"Suma V cubierta = {sum(r['V_cubierta'] for r in rows):.1f} m3 (c.volumen a cubierta 180,6 con x hasta 20,89). Diferencia con A4 = solo cuadratura (A4 usa mi JSON/casco anterior).")
P("Permeabilidades: HSC 2.6.2 (maquinas 85, alojamiento 95, carga/provisiones 60, liquidos 0 o 95, espacios perdidos 95) vs A4: coinciden salvo E1 (A4 0,95 vs 0,85 de HSC por 'maquinas'): A4 es mas severo; se acepta como conservador (o 0,85 si A4 prefiere la letra). Tanques llenos: 0; vacios: 0,95.")
with open(os.path.join(OUT, "compartimentos_143.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# ---- averias
V = 34.404 / 1.025; v3 = V ** (1 / 3)
Ld = min(0.75 * v3, 3 + 0.225 * v3, 11.0); pen = 0.2 * v3
P(f"\n== Extension de averia HSC 2.6.7 (costado): nabla = 34,404/1,025 = {V:.3f} m3, nabla^(1/3) = {v3:.3f} m ==")
P(f"  longitud = min(0,75 v = {0.75*v3:.3f}; 3 + 0,225 v = {3+0.225*v3:.3f}; 11) = {Ld:.3f} m;  penetracion = 0,2 v = {pen:.3f} m (en la flotacion de proyecto);  vertical = toda la altura")
bh = [0.0, 2.0, 5.5, 10.0, 14.0, 18.0, 20.89]
def casos(Ld, lo=0.0, hi=20.89):
    s_pts = sorted(set([lo, hi - Ld] + [b - Ld + 1e-6 for b in bh] + [b for b in bh]))
    res = {}
    for s in np.linspace(lo, hi - Ld, 4001):
        ids = tuple(k for k in range(6) if bh[k] < s + Ld - 1e-9 and bh[k + 1] > s + 1e-9)
        res.setdefault(ids, []).append(s)
    return res
av = []
P("  Casos por posicion x_inicio de la ventana de averia (cualquier lugar del costado):")
for ids, ss in sorted(casos(Ld).items(), key=lambda kv: min(kv[1])):
    nm = "+".join(f"E{k+1}" for k in ids); Vs = sum(rows[k]['V_cubierta'] for k in ids)
    av.append(dict(tipo="costado", longitud=round(Ld, 3), x_ini_min=round(min(ss), 2), x_ini_max=round(max(ss), 2), compartimientos=nm, V_cubierta=round(Vs, 1)))
    P(f"    x_ini {min(ss):5.2f}-{max(ss):5.2f} (ventana hasta {max(ss)+Ld:5.2f}): {nm:6s} V a cubierta {Vs:5.1f} m3")
P("  Observacion: ningun compartimiento es menor que 2,39 m salvo E1 (2,00 m): la averia en la popa siempre alcanza E1+E2 si empieza en x < 2,0; E6 (2,89 m) admite averia en un solo local. Con longitud 2,39 m las parejas adyacentes son 5; es el set de casos que A4 debe correr (peor: E3+E4 o E2+E3 por volumen y momento).")
P("  Extremos 2.6.8: proa (zona 'A proa' de 4.4.1, no definida en el texto local [NV]): 2,39 m desde 20,89 -> E6 sola (BH5 a 18,0 la protege); popa: zona a popa de un plano a 0,2 v = %.2f m del extremo -> E1 (BH1 a 2,0)." % pen)
P("  Penetracion vs paredes del tanque de combustible integral (y_int 1,87; x 2,5-5,15): semimanga en flotacion y holgura")
for x in (2.5, 3.0, 4.0, 5.0, 5.15):
    sm = float(np.atleast_1d(c.semimanga(x, Tm))[0]); ancho = sm - 1.87
    P(f"    x {x:4.2f}: semimanga {sm:.3f} - penetracion {pen:.3f} = y {sm-pen:.3f}  vs pared interior del tanque 1,870  -> {'la averia ATRAVIESA la pared interior del tanque (+%.0f mm): E2 tambien se inunda' % (1000*(1.87-(sm-pen))) if sm-pen<1.87 else 'queda dentro del tanque'}  (ancho del tanque en flotacion {ancho:.2f} m)")
P("  => En la zona de TF_E/TF_B (E2) la penetracion 0,64 m supera el ancho del tanque en la flotacion (0,5-0,6 m): se asume que E2 se inunda ademas del tanque (conservador; A4 decide si la geometria 'paralelepipedo' 2.6.7 permite menos).")
# fondo
Lb = c.hidrostaticas(0.952, n=401)['Lwl']
L55 = 0.55 * Lb; Lany = (Lb / 2 + 10) / 100 * Lb
P(f"\n== Averia de fondo por desgarradura HSC 2.6.9 ([NV] la figura 2.6.8.1 de la zona vulnerable no esta en el texto) ==")
P(f"  L (envolvente a la flotacion de proyecto) = {Lb:.2f} m: (1) 55 % L = {L55:.2f} m desde la proa (x {Lb-L55:.2f}-{Lb:.2f}: E3 parcial, E4, E5, E6 segun BH); (2) (L/2+10) % L = {Lany:.2f} m en cualquier lugar (> E1, E2, E6: tocan 2-3 locales)")
P(f"  penetracion = min(0,04 v = {0.04*v3:.3f} ; 0,5) = {min(0.04*v3,0.5):.3f} m; ancho en el forro = 0,1 v = {0.1*v3:.3f} m; centro en crujia (x constante): inunda locales con piso sobre quilla (z_piso 0,36-1,4 vs quilla 0,02-0,98): abre la sentina de cada local")
for ids, ss in sorted(casos(Lany).items(), key=lambda kv: min(kv[1])):
    av.append(dict(tipo="fondo (L/2+10)%", longitud=round(Lany, 3), x_ini_min=round(min(ss), 2), x_ini_max=round(max(ss), 2), compartimientos="+".join(f"E{k+1}" for k in ids), V_cubierta=round(sum(rows[k]['V_cubierta'] for k in ids), 1)))
P("  (casos de fondo de %.2f m en averias_143.csv)" % Lany)
P("  BH4/BH5 'estanco sin aberturas bajo cubierta' (AG); BH1/BH2 con pasaje de ejes con prensaestopas (BH2): considerar BH2 estanco con prensaestopas. Altura de mamparos: hasta la cubierta principal (plano de referencia = cubierta estanca, HSC 1.4.20).")
with open(os.path.join(OUT, "averias_143.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(av[0].keys())); w.writeheader(); w.writerows(av)
open(os.path.join(OUT, "compartimentos_143.txt"), "w").write("\n".join(out) + "\n")
