# -*- coding: utf-8 -*-
"""C5.5 (A4): efecto de pesos de tuberias, bombas y fluidos de C5 sobre rosca, KG, LCG, asiento y GMc (motor de C1 en c5_k1k9.py). Regla de pesos (alumna).
Neto = C5 de abajo hacia arriba - lo que C0 ya reservaba (sistemas_tuberias_y_fluidos 0,462 t en x 7,0 z 0,9: 0,40 tuberias de sentina/combustible/refrigeracion + 0,066 fluidos de motor) - lo que C4-15 ya sumaba (motobombas+piping+hidrantes 85 kg, mangueras 25 kg).
Correr antes c5_01..c5_04. Escribe c5_salida/c5_pesos.json (C4 v3.1 + C5 neto) para c5_k1k9.py."""
from c5_comun import *
o = Out('c5_05_pesos.txt')
J = lambda n: json.load(open(os.path.join(SAL5, n)))
S = {'combustible': J('c5_combustible.json')['items'], 'refrigeracion': J('c5_refrigeracion_items.json')['items'], 'lubricacion': J('c5_lubricacion.json')['items'], 'achique+incendio': J('c5_achique_incendio.json')['items']}
o('== C5: efecto de pesos (propuesta; el margen de 3,73 t absorbe, Delta fijo) ==')
tot = []
for k, it in S.items():
    m = sum(i['m'] for i in it); r = efecto_pesos([(i['n'], i['m']/1000, i['x'], i['z']) for i in it])
    o(f'  {k:18s} bruto {m:6.0f} kg (centro x {sum(i["m"]*i["x"] for i in it)/m:.2f}, z {sum(i["m"]*i["z"] for i in it)/m:.2f})')
    tot += it
mb = sum(i['m'] for i in tot)
flu = {'agua de mar en mangueras': 'agua de mar en mangueras', 'refrigerante': 'refrigerante', 'aceite de carter': 'aceite de carter', 'aceite de los 2 reductores': 'aceite de los 2', 'combustible dentro': 'combustible dentro', 'colector de incendio (agua)': None}
mfl = sum(i['m'] for i in tot if i['n'].startswith(('agua de mar en mangueras', 'refrigerante', 'aceite de carter', 'aceite de los 2', 'combustible dentro')))
m_fire_water = 22*area(0.066)*RHO_SW
o(f'  TOTAL C5 bruto = {mb:.0f} kg, de los cuales fluidos (agua de mar, glicol, aceite de carter/reductor, gasoil en tuberias) {mfl:.0f} kg + agua del colector de incendio {m_fire_water:.0f} kg = {mfl+m_fire_water:.0f} kg')
neg = [dict(n='C0: sistemas_tuberias_y_fluidos (0,40 t tuberias + 0,066 t fluidos de motor)', m=-462.0, x=7.0, z=0.9, y=0.0),
       dict(n='C4-15: 2 motobombas + piping + 3 hidrantes (se rehacen en C5)', m=-85.0, x=7.5, z=1.4, y=0.0),
       dict(n='C4-15: mangueras 2 x 15 m + lanzas (se rehacen en C5)', m=-25.0, x=9.0, z=2.8, y=0.0)]
for i in neg: o(f'  {i["n"]:80s} {i["m"]:7.0f} kg')
items5 = [dict(n='C5: ' + i['n'], m=i['m']/1000, x=i['x'], z=i['z'], y=i['y']) for i in tot] + [dict(n=i['n'], m=i['m']/1000, x=i['x'], z=i['z'], y=i['y']) for i in neg]
mnet = sum(i['m'] for i in items5)
r = efecto_pesos([(i['n'], i['m'], i['x'], i['z']) for i in items5])
o(f'  NETO C5 vs C0+C4 v3.1 = {mnet*1000:+.0f} kg  [EST +-30 %: banda {mnet*1000*0.7:+.0f}...{mnet*1000*1.3:+.0f}]')
o(f'    solo C5 (efecto con Delta fijo): dLCG {r["dLCG"]*100:+.2f} cm, dKG {r["dKG"]*100:+.2f} cm, asiento {r["dtrim_cm_proa"]:+.2f} cm (+ por proa)')
C4 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c4_salida', 'c4_pesos_v3.json')))
allit = C4['items'] + items5
r2 = efecto_pesos([(i['n'], i['m'], i['x'], i['z']) for i in allit])
My = sum(i['m']*i['y'] for i in allit)
m4 = C4['masa_t']
o(f'  C4 v3.1 {m4*1000:+.0f} kg + C5 {mnet*1000:+.0f} kg = {r2["masa_t"]*1000:+.0f} kg = {r2["masa_t"]/margen_t*100:.0f} % del margen de {margen_t} t ; quedan {margen_t-r2["masa_t"]:.2f} t = {(margen_t-r2["masa_t"])/Delta_rosca_sin_margen*100:.1f} % de la rosca sin margen (24,88 t; criterio interno 15 %, ya incumplido desde C4: 10,8 %)')
o(f'  LCG {LCG:.3f} -> {LCG+r2["dLCG"]:.3f} m ({r2["dLCG"]*100:+.2f} cm; C4 solo +5,03) ; KG {KG:.3f} -> {KG+r2["dKG"]:.3f} m ({r2["dKG"]*100:+.2f} cm; C4 +3,01) ; asiento 9,9 -> {9.9-r2["dtrim_cm_proa"]:.1f} cm por popa (limite 17) ; TCG {My/Delta_pc*100:+.2f} cm')
o(f'  Si el margen NO absorbiera: Delta +{r2["masa_t"]*1000:.0f} kg = {r2["masa_t"]/Delta_pc*100:+.2f} %, T {r2["masa_t"]/TPC:+.2f} cm.')
rr = efecto_pesos([(i['n'], i['m'], i['x'], i['z']) for i in allit], absorbe_en_margen=False)
o(f'    -> dDelta {rr["dDelta"]*1000:+.0f} kg, dT {rr["T_cm"]:+.2f} cm, dLCG {rr["dLCG"]*100:+.2f} cm, dKG {rr["dKG"]*100:+.2f} cm')
MNtot = 366.0/(1+rr['dDelta']/Delta_pc)
o(f'  Autonomia [REF/orden de magnitud]: con el margen absorbiendo, sin cambio (366 MN totales; 305 con reserva 20 %). Si el margen NO absorbiera (consumo ~ proporcional a Delta, como en C4): 366/(1+{rr["dDelta"]/Delta_pc:.4f}) = {MNtot:.0f} MN = {MNtot/300*100-100:.1f} % de reserva sobre 300 MN (C4 solo: 356 MN, 18,6 %): sigue cumpliendo 300 MN, no el 20 % de convencion.')
# JSON compatible con c4_pesos_v3.json
out = dict(masa_t=r2['masa_t'], dLCG=r2['dLCG'], dKG=r2['dKG'], dtrim_cm_proa=r2['dtrim_cm_proa'], dTCG=My/Delta_pc, items=allit, neto_c5_t=mnet)
json.dump(out, open(os.path.join(SAL5, 'c5_pesos.json'), 'w'))
o('\n  Partidas de fluidos de motor NUEVAS frente a C0 (C0 solo preveia 0,066 t: 0,06 kg/kW):')
o(f'    aceite de carter y filtros {102.1:.0f} + reductores {35.2:.0f} + glicol {127.2:.0f} = {102.1+35.2+127.2:.0f} kg vs {66} kg de C0 -> +{102.1+35.2+127.2-66:.0f} kg: el peso seco de ficha D16 (1 750 kg) no incluye fluidos [NV: confirmar peso humedo].')
o.close()
