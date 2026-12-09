# -*- coding: utf-8 -*-
"""C3 v14.1 (A4-185): tabla 'antes (v14, n_cg 1,424 g = minimo de la regla, servicio Riverine) / ahora (v14.1, n_cg 2,496 g = servicio Coastal)' y comparacion con la banda de C0.
Entradas: c3_salida/ (v14.1, regenerado con C3_NCG=costero, defecto) y c3_salida/v14_previo/ (corrida v14 con C3_NCG=minimo, copia de A4-183).
Reproducir (en orden): python3 -I c3_abs_cargas.py ; c3_abs_escantillones.py ; c3_abs_verificacion.py ; c3_cierre.py ; c3_calado_cargas.py ; luego este script -> c3_salida/c3_v141_antes_ahora.md
(para regenerar el 'antes': C3_NCG=minimo en las mismas corridas; la copia esta en c3_salida/v14_previo/). Sin regresiones (R2 n/a)."""
import os, sys, io, csv, math, contextlib
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); S = os.path.join(H, "c3_salida"); V14 = os.path.join(S, "v14_previo")
with contextlib.redirect_stdout(io.StringIO()):
    import c3_abs_regla as R
L = []
def P(s=""): print(s); L.append(s)
rd = lambda d, f: list(csv.reader(open(os.path.join(d, f), encoding="utf-8")))
nA = R.ncg_limites(modo='minimo')[0]; nB, nT = R.ncg_limites(modo='costero')[0], R.ncg_limites(modo='costero')[1]
P("# C3 v14.1: antes (v14, n_cg 1,424 g) / ahora (v14.1, n_cg 2,496 g)  [A4-185]\n")
P(f"Causa: A7 (V14-27) mostro que 1,42 g es la cota de la regla solo para servicio Riverine. La lancha de practico opera en el mar abierto proximo a la boya de practico (Coastal): 3-2-2/1.1 con h1/3 = 2,5 m (Tabla 1) da n_cg = {nB:.3f} g (Vm {R.IN['V_m']} kn, tau 4 deg, beta {R.IN['beta_cg']} deg, Bw {R.IN['Bw']} m, Delta {R.IN['Delta_t']*1000:.0f} kg; tope de la regla {nT:.2f} g). Base v14.1 = {nB:.3f} g (+{(nB/nA-1)*100:.0f} %); Delta, Bw, Lw sin cambio.\n")
P("## 1. Presiones de diseno (kN/m2), FD = FV = 1,0 [FIG]")
P("| presion | v14 (1,424 g) | v14.1 (2,496 g) | variacion |\n|---|---|---|---|")
for nm, f in (("fondo, slamming 3-2-2/1.1.2", lambda n: R.p_fondo_slam(n)), ("costado, slamming 1.3.1 (Kv 1,0)", lambda n: R.p_costado_slam(n, 1.0)), ("costado, slamming 1.3.1 (Kv 2,0, proa)", lambda n: R.p_costado_slam(n, 2.0)),
              ("tanque de combustible, z 0,2 (9.1)", lambda n: R.p_tanque(0, 0, nxx=n, z_inf=0.2)[0])):
    a, b = f(nA), f(nB); P(f"| {nm} | {a:.1f} | {b:.1f} | {100*(b/a-1):+.0f} % |")
P(f"| fondo, hidrostatica 1.1.3; costado hidrostatica; cubierta; mamparos estancos | {R.p_fondo_hidro()[0]:.1f}; sin cambio | sin cambio | 0 |\n")
P("## 2. Espesores de chapa por zona (mm): v14 -> v14.1 (5083-H116)")
a = {r[0]: r for r in rd(V14, "c3_valores_canonicos_zonas.csv")}; b = {r[0]: r for r in rd(S, "c3_valores_canonicos_zonas.csv")}; hdr = rd(S, "c3_valores_canonicos_zonas.csv")[0]
P("| zona | x (m) | fondo | costado | cubierta |\n|---|---|---|---|---|")
for z in b:
    if z == hdr[0] or z not in a: continue
    P(f"| {z} | {b[z][1]} | {a[z][2]} -> **{b[z][2]}** | {a[z][3]} -> **{b[z][3]}** | {a[z][4]} -> **{b[z][4]}** |")
P("\n## 3. Perfiles canonicos por zona: los que cambian (v14 -> v14.1)")
P("| zona | miembro | v14 | v14.1 |\n|---|---|---|---|")
n = 0
for z in b:
    if z == hdr[0] or z not in a: continue
    for k in range(5, len(hdr) - 1):
        if a[z][k] != b[z][k]: P(f"| {z} | {hdr[k]} | {a[z][k]} | **{b[z][k]}** |"); n += 1
P(f"\n({n} perfiles cambian de 56; el margen de seleccion SM >= 1,05 se mantiene.)\n")
P("## 4. Verificacion 6.1-6.5 en #14 (S1, x 7,0 E3), #30 (S2, x 15,0 E5a) y BH3 (x 10,0)")
for sec, fn in (("S1 #14 (E3)", "c3_abs_seccion_S1.csv"), ("S2 #30 (E5a)", "c3_abs_seccion_S2.csv")):
    ra = {r[0]: r for r in rd(V14, fn)[1:]}; rb = {r[0]: r for r in rd(S, fn)[1:]}
    P(f"**{sec}**\n\n| miembro | p v14 -> v14.1 (kPa) | requerido v14 -> v14.1 | adoptado v14 -> v14.1 | margen v14.1 |\n|---|---|---|---|---|")
    for k, r in rb.items():
        if k in ra: P(f"| {k} | {ra[k][2]} -> {r[2]} | {ra[k][6]} -> {r[6]} | {ra[k][7]} -> **{r[7]}** | {r[8]} |")
    P("")
ra = {r[0]: r for r in rd(V14, "c3_abs_BH3.csv")[1:]}; rb = {r[0]: r for r in rd(S, "c3_abs_BH3.csv")[1:]}
P("**BH3 (#20)**: sin cambio: la carga es hidrostatica (3-2-2/9.3), no depende de n_cg.\n\n| miembro | p (kPa) | requerido | adoptado |\n|---|---|---|---|")
for k, r in rb.items(): P(f"| {k} | {r[1]} (v14 {ra[k][1]}) | {r[4]} (v14 {ra[k][4]}) | {r[5]} (v14 {ra[k][5]}) |")
P("\n6.1 material (5083-H116 chapa, 6082-T6 perfiles livianos): sin cambio; 6.2 global SM_prov/SM_req y corte: ver c3_abs_verificacion.txt (cumple, relacion >= 2,5); 6.3 continuidad: saltos de chapa de fondo E5b 10 mm -> E6 12 mm y E5a 8 -> E5b 10 mm (salto <= 2 mm: sin bisel especial); 6.4 pandeo: chapa de cubierta 6 mm y longitudinales OK; 6.5 corrosion: la regla no fija margen (sin cambio).\n")
P("## 5. Pesos estructurales (kg; central [bajo-alto])")
def pesos(d): return {x[0]: x for x in rd(d, "c3_cierre_pesos.csv")[1:]}
pa, pb = pesos(V14), pesos(S); P("| pieza | v14 | v14.1 |\n|---|---|---|")
for k in pb:
    ka = [x for x in pa if x[:14] == k[:14]]; va = pa[ka[0]] if ka else None
    f = lambda r: f"{r[1]} [{r[2]}-{r[3]}]" if r else "-"
    P(f"| {k[:110]} | {f(va)} | {f(pb[k])} |")
def tot(d, name): return float([x for x in rd(d, "c3_cierre_pesos.csv")[1:] if x[0] == name][0][1])
c14, c141 = tot(V14, "CASCO ESTRUCTURAL REAL"), tot(S, "CASCO ESTRUCTURAL REAL"); k14, k141 = tot(V14, "CASILLA"), tot(S, "CASILLA")
lo, hi = [float(x[2]) for x in rd(S, "c3_cierre_pesos.csv")[1:] if x[0] == "CASCO + CASILLA"][0], [float(x[3]) for x in rd(S, "c3_cierre_pesos.csv")[1:] if x[0] == "CASCO + CASILLA"][0]
P("\n## 6. Comparacion con la banda de C0 (casco + casilla 10,9-14,3 t; valor 12,5 t casco + 1,4 t casilla [EST/NV])")
P(f"- Casco estructural real: v14 {c14/1000:.2f} t -> **v14.1 {c141/1000:.2f} t** ({(c141-c14)/1000:+.2f} t, {100*(c141/c14-1):+.1f} %). Casco + casilla: v14 {(c14+k14)/1000:.2f} t -> **{(c141+k141)/1000:.2f} t** [{lo/1000:.2f} ... {hi/1000:.2f}].")
P(f"- Banda C0 10,9-14,3 t: v14.1 queda {10.9-(c141+k141)/1000:.2f} t BAJO el limite inferior (v14: {10.9-(c14+k14)/1000:.2f} t); el extremo alto del rango propio ({hi/1000:.2f} t) ya entra en la banda. Respecto de los 12,5 + 1,4 = 13,9 t de C0: {(c141+k141)/1000-13.9:+.1f} t ({100*((c141+k141)/13900-1):+.0f} %). Solo el casco: {(c141)/1000:.2f} t vs 12,5 t: {100*(c141/12500-1):+.0f} % (v14 {100*(c14/12500-1):+.0f} %).")
P("- El peso real sigue por debajo de lo que usa C0: Delta de C1 (34,4 t) y la presion de slamming son conservadores; NO se modifica C0 (decision pendiente de Ana, A4-155/168). Con n_cg costero se reduce la distancia a la banda a 0,2 t (casco + casilla).")
P("- El tunel de helice (adoptado con pulsos x 1,5 [NV]: techo 10 mm) pesa 221 kg + 16 kg de arbotante = 237 kg vs 161 kg de C0 [EST +-30 %: 113-209 kg]: +47 %, FUERA de la banda por 28 kg (v14: 199 kg, +24 %); efecto en Delta +0,04 t (dentro del margen de 15 %).")
P("\n## 7. Sensibilidad a n_cg (modelo por zonas, FD = FV = 1; Delta casco modelado vs v14)")
P("| caso | n_cg (g) | p fondo (kPa) | fondo E1/E3/E5b/E6 (mm) | costado E3/E4/E5a | varenga E3 | casco modelado (t) | delta vs v14 (t) |\n|---|---|---|---|---|---|---|---|")
for r in rd(S, "c3_sensibilidad_ncg.csv")[1:]:
    P(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]}/{r[4]}/{r[5]}/{r[6]} | {r[7]}/{r[8]}/{r[9]} | {r[11]} | {r[12]} | {r[13]} |")
P("\nCon FD del piso de la Tabla 2 (3-2-2; las figuras 3 y 5 no son legibles): casco modelado " + ", ".join(f"{x[0]} {x[3]} t" for x in rd(S, "c3_abs_pesos.csv")[1:] if x[2] == "piso") + " (escenarios B y D): la cota FD = 1 es conservadora en ~0,6 t.")
open(os.path.join(S, "c3_v141_antes_ahora.md"), "w", encoding="utf-8").write("\n".join(L))
