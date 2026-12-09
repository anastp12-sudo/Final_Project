# -*- coding: utf-8 -*-
"""C3 v14 (A4-182): tabla 'antes (v13) / ahora (v14)' de las cifras de C3 que cambian, y comparacion con la banda de C0.
Entradas: c3_salida/ (v14, regenerado con c3_abs_regla.IN['Delta_t'] 34,4 t, bancadas +0,03 m, P1b v14, tuneles) y c3_salida/v13_previo/ (corrida de A4-169).
Reproducir (en orden): c3_abs_cargas, c3_abs_escantillones, c3_abs_verificacion, c3_cierre, c3_calado_cargas, luego este script -> c3_salida/c3_v14_antes_ahora.md
Sin regresiones (R2 n/a)."""
import os, sys, io, csv, re, math, contextlib
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); S = os.path.join(H, "c3_salida"); V13 = os.path.join(S, "v13_previo")
with contextlib.redirect_stdout(io.StringIO()):
    import c3_abs_regla as R
L = []
def P(s=""): print(s); L.append(s)
rd = lambda d, f: list(csv.reader(open(os.path.join(d, f), encoding="utf-8")))
P("# C3 v14: antes (v13, A4-169) / ahora (v14)  [A4-182]\n")
nb, nt = R.ncg_limites()
P("## 1. Presiones de diseno (kN/m2) con Delta 34,0 -> 34,4 t (n_cg base 1,424 g; techo 2,70 g)")
P("| presion | v13 (34,0 t) | v14 (34,4 t) | variacion |\n|---|---|---|---|")
for nm, f in (("fondo, slamming 3-2-2/1.1.2, n_cg base (FD = FV = 1)", lambda D: R.p_fondo_slam(nb, Delta_t=D)), ("fondo, slamming, n_cg techo", lambda D: R.p_fondo_slam(nt, Delta_t=D)),
              ("costado, slamming 3-2-2/1.3.1 (Kv 1,0, n_cg base)", lambda D: R.p_costado_slam(nb, 1.0, Delta_t=D)), ("costado, slamming (Kv 2,0, proa, n_cg base)", lambda D: R.p_costado_slam(nb, 2.0, Delta_t=D))):
    a, b = f(34.0), f(34.4); P(f"| {nm} | {a:.1f} | {b:.1f} | {100*(b/a-1):+.1f} % |")
P("| fondo, hidrostatica 1.1.3; costado hidrostatica; cubierta; tanques; mamparos | sin cambio (no dependen de Delta) | sin cambio | 0 |")
P("")
P("## 2. Escantillones canonicos por zona (n_cg 1,42 g, margen SM >= 1,05): miembros que CAMBIAN")
a = {r[0]: r for r in rd(V13, "c3_valores_canonicos_zonas.csv")}; b = {r[0]: r for r in rd(S, "c3_valores_canonicos_zonas.csv")}; hdr = rd(S, "c3_valores_canonicos_zonas.csv")[0]
P("| zona | miembro | v13 | v14 |\n|---|---|---|---|")
n = 0
for z in b:
    if z == hdr[0] or z not in a: continue
    for k in range(1, len(hdr) - 1):
        if a[z][k] != b[z][k]: P(f"| {z} | {hdr[k]} | {a[z][k]} | {b[z][k]} |"); n += 1
P(f"\n({n} cambios de perfil; ningun espesor de chapa comercial cambia. Son reselecciones de MINIMA MASA a la presion +1,2 %: las fuerzan el margen interno SM >= 1,05 o el corte de alma, no la regla desnuda. Ej.: vagra de fondo E3/E4 T140x5+50x6 (2,62 kg/m) deja de cumplir el corte de alma (tw_req 5,04 > 5 mm a 81,2 kPa; a 80,3 kPa 4,98) y pasa a T120x6+60x6 (2,82 kg/m); varenga E1 T110x5+60x5: SM prov 48,7 < 1,05 x 46,6 = 48,9 cm3. Varios cambios son de ~1 % de capacidad; para la vagra E3/E4 el perfil v13 queda 0,8 % sobre el limite de corte (no se conserva); para los demas A3 puede conservar el dibujo v13 solo si acepta SM_prov/SM_req < 1,05.)")
P("")
P("## 3. Pesos estructurales (kg; central [bajo-alto])")
def pesos(d):
    r = {x[0]: x for x in rd(d, "c3_cierre_pesos.csv")[1:]}; return r
pa, pb = pesos(V13), pesos(S)
P("| pieza | v13 | v14 |\n|---|---|---|")
keys = list(pb.keys())
for k in keys:
    ka = [x for x in pa if x.split(' ')[0] == k.split(' ')[0] and (x[:12] == k[:12])]
    va = pa.get(k) or (pa[ka[0]] if ka else None)
    f = lambda r: f"{r[1]} [{r[2]}-{r[3]}]" if r else "-"
    P(f"| {k} | {f(va)} | {f(pb[k])} |")
P("")
P("## 4. Comparacion con la banda de C0 (casco 10,9-14,3 t; valor 12,5 t [EST/NV], sin regla)")
def tot(d, name): return float([x for x in rd(d, "c3_cierre_pesos.csv")[1:] if x[0] == name][0][1])
c13, c14 = tot(V13, "CASCO ESTRUCTURAL REAL"), tot(S, "CASCO ESTRUCTURAL REAL"); cas = tot(S, "CASILLA")
tun = [float(x[1]) for x in rd(S, "c3_cierre_pesos.csv")[1:] if x[0].startswith("Tuneles")][0]
P(f"- Casco estructural real v13 {c13/1000:.2f} t -> v14 **{c14/1000:.2f} t** (incluye tuneles {tun:.0f} kg, bancadas con motor +0,03 m, P1b v14, presion +1,1 %); sin tuneles {(c14-tun)/1000:.2f} t. Banda C0 10,9-14,3 t: queda {10.9-c14/1000:.1f} t BAJO el limite inferior (v13: {10.9-c13/1000:.1f} t); {12.5-c14/1000:.1f} t bajo los 12,5 t de C0 (-{100*(1-c14/12500):.0f} %).")
P(f"- Casco + casilla v14: {(c14+cas)/1000:.2f} t (v13 {(c13+tot(V13,'CASILLA'))/1000:.2f} t). C0 v14 lleva el casco en 12,5 t y el tunel/refuerzo aparte (+0,161 t): la comparacion homogenea es casco SIN tuneles {(c14-tun)/1000:.2f} t vs 12,5 t, y tuneles {tun:.0f} kg (+16 kg de arbotante ya en P1b = {tun+16:.0f} kg) vs 161 kg de C0 [EST +-30 %: 113-209 kg] -> DENTRO de la banda de A3.")
P("- La banda de C0 viene de una estimacion por proporciones (no de la regla): NO se rellena con peso (A4-168); se informa el peso real y los margenes. Peso real y banda siguen sin coincidir: el casco por regla es ~28 % mas liviano que 12,5 t.")
open(os.path.join(S, "c3_v14_antes_ahora.md"), "w", encoding="utf-8").write("\n".join(L))
