# -*- coding: utf-8 -*-
"""C5 ronda 2 (A4): conciliacion partida por partida del neto de pesos (A4 v1 +599 kg vs A3 +811 kg) y valor CANONICO v2.
Base: partidas de A3 (calculos/agente3/salida_c5/c5_items_A3.csv; posiciones de A3 donde A4 ratifica la reubicacion) con 4 ajustes de A4 (ver AJUSTES) y la partida nueva "escape" (c5_r2_03).
Escribe c5_salida/c5_pesos_v2.json (formato de c5_pesos.json) para `C5_TAG=_v2 python3 c5_k1k9.py`. Efecto: regla de pesos (margen absorbe, Delta fijo)."""
import csv
from c5_comun import *
_HERE = os.path.dirname(os.path.abspath(__file__))
o = Out('c5_06_pesos_v2.txt')
H3 = os.path.join(_HERE, '..', 'agente3', 'salida_c5')
A3 = [(r['partida'], float(r['masa_kg']), float(r['x']), float(r['y']), float(r['z'])) for r in csv.DictReader(open(os.path.join(H3, 'c5_items_A3.csv'), encoding='utf-8'))]
A4v1 = json.load(open(os.path.join(SAL5, 'c5_pesos.json')))
neto_A4 = A4v1['neto_c5_t']*1000
neto_A3 = sum(m for _, m, *_ in A3)
o(f'== C5 ronda 2 (A4): neto de pesos ==\n  A4 v1 (A4-233) = {neto_A4:+.1f} kg ; A3 (A3-239, c5_items_A3.csv, {len(A3)} partidas) = {neto_A3:+.1f} kg ; diferencia {neto_A3-neto_A4:+.1f} kg')
# --- AJUSTES de A4 sobre las partidas de A3 (clave = inicio del nombre) -> (nueva masa, motivo)
AJ = {
 'C5: pasamamparos DN65/DN50/DN32 en BH1-BH3 (6) + 1 descarga': (9.0, 'A4 v1 = 18 kg = 6 pasamamparos (9) + 1 descarga DN50 de achique (9). En el esquema de A3 la descarga DN50 se ELIMINA (BA1/BA2 van a la descarga de refrigeracion; BA3 tiene la DN65 propia, ya contada en +28): se acredita -9 kg para no contarla dos veces'),
 'C5-A3: pasamamparos adicionales reales': (5.0, 'A3 +12 kg por 15 pasamamparos reales contra 6; A4 recuenta: A4 ya tenia 2 de DN100 (refrigeracion) + 6 de achique/incendio + 4 de combustible en "soportes"; la diferencia real es +2 DN100 (BH1) +2 Ø15/20 de aceite = +4,0 + 1,0 = +5 kg [EST]'),
 'C5-A3: aspiracion de refrigeracion con ruta real': (15.0, 'A3 usa +0,74 m x 2 de manguera; la ruta real R_A mide 3,64 m contra 3,0 de A4: +0,64 x 2 x (3,0 manguera + 8,4 agua) = +14,6 kg'),
}
ADD = [('C5-A4: cargador/aislador 24 V 20 A del banco de BA3 (HSC 7.7.5: recarga en ~5 h) + contactor 250 A', 4.0, 1.7, 0.57, 1.20),
       ('C5-A4: ESCAPE de gases humedo DN250 x 2 lineas (codo-mezclador, cuello de ganso, pasamuros, soportes; A3-147: 200-300 kg) [EST +-35 %, NO estaba en C0]', 200.0, 3.3, 0.0, 2.05)]
canon = []
for n, m, x, y, z in A3:
    for k, (m2, mot) in AJ.items():
        if n.startswith(k): n, m = n + ' [A4 v2]', m2
    canon.append((n, m, x, y, z))
canon += ADD
neto_c5_sin_escape = sum(m for n, m, *_ in canon if not n.startswith('C5-A4: ESCAPE'))
esc = sum(m for n, m, *_ in canon if n.startswith('C5-A4: ESCAPE'))
neto = neto_c5_sin_escape + esc
o('\n-- Conciliacion partida por partida: variacion sobre la base A4 v1 (+598,5 kg), kg --')
o(f'  {"partida / motivo":112s} {"A3":>6s} {"A4 v2":>6s}')
rows = [
 ('BA3 25 m3/h 350 kPa 24 V (35) + valvulas/tuberia (6) = 41 en lugar de BA3 10 m3/h (18)  [HSC 7.7.5.1 leido: >= 25 m3/h; A4 ratifica]', 23, 23),
 ('Banco dedicado 2 x 12 V 150 Ah (84) + soporte y cables 70 mm2 (15)  [autonomia 27-32 min segun eta de bomba; decide Ana (a)/(b)/(c)]', 99, 99),
 ('Cargador/aislador 24 V 20 A + contactor 250 A (A3 no lo conto)', 0, 4),
 ('Descarga DN65 propia de BA3 al espejo + 2 ramales DN65 de BA1/BA2 a la descarga de refrigeracion', 28, 28),
 ('Credito: la descarga DN50 de achique de A4 v1 (9 kg) desaparece en el esquema de A3', 0, -9),
 ('Aspiracion de refrigeracion con ruta real (3,64 m contra 3,0 m)', 17, 15),
 ('Aspiracion de emergencia a la bomba de mar de cada motor (HSC 10.3.8)', 6, 6),
 ('Marco y refuerzo de fondo de los 2 cajones de mar (interrumpen el longitudinal y 0,30; C3)', 8, 8),
 ('Colector de incendio de cubierta: canaleta de proteccion (la tuberia es la misma de A4)', 15, 15),
 ('Pasamamparos adicionales (A3 12; A4 recuenta 5)', 12, 5),
 ('Venteos DN65 en lugar de DN50', 4, 4)]
tA3 = tC = 0
for n, b, c in rows:
    o(f'  {n:112s} {b:6.0f} {c:6.0f}'); tA3 += b; tC += c
o(f'  {"TOTAL variacion sobre A4 v1":112s} {tA3:6.0f} {tC:6.0f}   (A3: 598,5 + {tA3} = {598.5+tA3:.1f} ~ 811 ; A4 v2: 598,5 + {tC} = {598.5+tC:.1f})')
o('  Posiciones: se adoptan las de A3 (c5_items_A3.csv) para las partidas reubicadas que A4 ratifica (BA1/BA2 PTO x 9,3; BA4+separador E2 babor x 2,2; bomba/manifold de aceite babor x 3,25; prefiltros x 5,32; colector de cubierta x 7,6 z 2,55; BA3+banco E1 x 1,7).')
o(f'\n  NETO CANONICO C5 v2 (sistemas, sin escape) = {neto_A3:+.1f} (A3) + (-9 -7 -2 +4) = {neto_c5_sin_escape:+.1f} kg   [A4 v1 {neto_A4:+.1f} ; A3 {neto_A3:+.1f}] ; banda +-30 %: {neto_c5_sin_escape*0.7:+.0f}...{neto_c5_sin_escape*1.3:+.0f}')
o(f'  + ESCAPE de gases (propuesta nueva, ausente en C0) = {esc:+.0f} kg  -> NETO C5 v2 con escape = {neto:+.1f} kg')
o('  Longitudes de tubo: A4 supuso 127 m en total (combustible 32, aceite 18, mangueras de mar 21, achique 34, incendio 22); A3 modelo 104 m (combustible 28,4, mar 25,9, achique 19,6, aceite 10,2, incendio 20,4). La holgura de ~23 m (~26 kg) NO se acredita: cubre los ramales no modelados (E1/E4/E5/E6), flexibles, bridas y repuestos (criterio simetrico al de A3 para el combustible: "A4 conservador, se conserva su masa").')
# --- efecto
items5 = [dict(n=n, m=m/1000, x=x, z=z, y=y) for n, m, x, y, z in canon]
r = efecto_pesos([(i['n'], i['m'], i['x'], i['z']) for i in items5])
r_sin = efecto_pesos([(i['n'], i['m'], i['x'], i['z']) for i in items5 if not i['n'].startswith('C5-A4: ESCAPE')])
C4 = json.load(open(os.path.join(_HERE, 'c4_salida', 'c4_pesos_v3.json')))
allit = C4['items'] + items5
r2 = efecto_pesos([(i['n'], i['m'], i['x'], i['z']) for i in allit])
My = sum(i['m']*i['y'] for i in allit)
m4 = C4['masa_t']
o(f'\n-- Efecto (margen absorbe, Delta fijo) --')
o(f'  solo C5 v2 con escape: dLCG {r["dLCG"]*100:+.2f} cm, dKG {r["dKG"]*100:+.2f} cm, asiento {r["dtrim_cm_proa"]:+.2f} cm (+ proa) ; sin escape: dLCG {r_sin["dLCG"]*100:+.2f}, dKG {r_sin["dKG"]*100:+.2f}')
o(f'  C4 v3.1 {m4*1000:+.0f} + C5 v2 {neto:+.0f} = {r2["masa_t"]*1000:+.0f} kg = {r2["masa_t"]/margen_t*100:.0f} % del margen de {margen_t} t ; quedan {margen_t-r2["masa_t"]:.2f} t = {(margen_t-r2["masa_t"])/Delta_rosca_sin_margen*100:.1f} % de la rosca sin margen ({Delta_rosca_sin_margen:.2f} t; criterio interno 15 %, ya incumplido desde C4: decide Ana)')
o(f'  LCG {LCG:.3f} -> {LCG+r2["dLCG"]:.3f} m ({r2["dLCG"]*100:+.2f} cm) ; KG {KG:.3f} -> {KG+r2["dKG"]:.3f} m ({r2["dKG"]*100:+.2f} cm) ; asiento 9,9 -> {9.9-r2["dtrim_cm_proa"]:.1f} cm por popa (limite 17) ; TCG {My/Delta_pc*100:+.2f} cm')
rr = efecto_pesos([(i['n'], i['m'], i['x'], i['z']) for i in allit], absorbe_en_margen=False)
o(f'  Si el margen NO absorbiera: dDelta {rr["dDelta"]*1000:+.0f} kg ({rr["dDelta"]/Delta_pc*100:+.2f} %), dT {rr["T_cm"]:+.2f} cm, dKG {rr["dKG"]*100:+.2f} cm ; autonomia [REF] {366.0/(1+rr["dDelta"]/Delta_pc):.0f} MN totales = {366.0/(1+rr["dDelta"]/Delta_pc)/300*100-100:.1f} % de reserva sobre 300 MN')
out = dict(masa_t=r2['masa_t'], dLCG=r2['dLCG'], dKG=r2['dKG'], dtrim_cm_proa=r2['dtrim_cm_proa'], dTCG=My/Delta_pc, items=allit, neto_c5_t=neto/1000, neto_c5_sin_escape_t=neto_c5_sin_escape/1000)
json.dump(out, open(os.path.join(SAL5, 'c5_pesos_v2.json'), 'w'))
o.close()
