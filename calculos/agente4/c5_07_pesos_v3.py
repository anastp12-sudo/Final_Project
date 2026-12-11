# -*- coding: utf-8 -*-
"""C5 ronda 3 (A4, decision de Ana: opcion mas convencional, sin complicaciones): neto de pesos canonico v3.
Parte del canonico v2 (c5_salida/c5_pesos_v2.json) y aplica los cambios convencionales:
 (1) fuera BA3 electrica + banco + cargador + descarga DN65 al espejo; entran 2 motobombas diesel BI1 (E1) y BI2 (E5);
 (2) BA1/BA2: bombas electricas 24 V en lugar de bombas por toma de fuerza (PTO);
 (3) escape: + 2 silenciadores waterlift (E1); el tubo conserva 200 kg (177 calculados + 23 de agua retenida, A3-243).
Escribe c5_salida/c5_pesos_v3.json (para `C5_TAG=_v3 python3 c5_k1k9.py`). Sin regresiones (R2 n/a). Masas [EST +-30 %]."""
from c5_comun import *
_HERE = os.path.dirname(os.path.abspath(__file__))
o = Out("c5_07_pesos_v3.txt")
V2 = json.load(open(os.path.join(SAL5, 'c5_pesos_v2.json')))
C4 = json.load(open(os.path.join(_HERE, 'c4_salida', 'c4_pesos_v3.json')))
nC4 = len(C4['items']); items = V2['items']
assert all(i['n'] == j['n'] for i, j in zip(items[:nC4], C4['items']))
c5 = items[nC4:]
neto_v2 = sum(i['m'] for i in c5)*1000
o(f'== C5 ronda 3 (A4): neto canonico v3 ==\n  v2: {len(c5)} partidas C5, neto {neto_v2:+.1f} kg')
def quita(pref):
    global c5
    sel = [i for i in c5 if i['n'].startswith(pref)]; assert len(sel) == 1, (pref, len(sel))
    o(f'  - QUITA  {sel[0]["n"][:96]:96s} {sel[0]["m"]*1000:7.1f} kg'); c5 = [i for i in c5 if i is not sel[0]]
def mod(pref, nueva, nombre=None):
    for i in c5:
        if i['n'].startswith(pref):
            o(f'  ~ CAMBIA {i["n"][:80]:80s} {i["m"]*1000:7.1f} -> {nueva:7.1f} kg'); i['m'] = nueva/1000
            if nombre: i['n'] = nombre
            return
    raise KeyError(pref)
def add(n, m, x, y, z):
    o(f'  + ENTRA  {n[:96]:96s} {m:7.1f} kg  x {x:5.2f} y {y:+5.2f} z {z:4.2f}'); c5.append(dict(n=n, m=m/1000, x=x, y=y, z=z))
quita('C5-A3: BA3 electrobomba')
quita('C5-A3: banco dedicado BA3')
quita('C5-A4: cargador/aislador')
mod('C5-A3: descarga de BA3 DN65 propia', 14.0, 'C5-A4 v3: ramales DN65->DN50 de BA1/BA2 a la descarga de refrigeracion (sin descarga propia al espejo)')
mod('C5: 2 bombas PTO', 28.0, 'C5-A4 v3: 2 bombas de achique electricas 24 V 16 m3/h (11 kg + 3 kg de cable/rele c/u), sin PTO [frente del motor x 9,3]')
add('C5-A4 v3: BI1 motobomba diesel 25 m3/h 380 kPa con tanque 15 L, bateria propia, escape humedo DN40 y ventilacion, en E1 (x 1,3-2,0, y 0,30-0,75)', 146.0, 1.65, 0.52, 1.35)
add('C5-A4 v3: BI2 motobomba diesel 25 m3/h 380 kPa (identica) en E5 (x 15,0-15,7, y 0,30-0,75) + linea DN65 al colector de cubierta (3 m)', 146.0, 15.35, 0.52, 1.35)
add('C5-A4 v3: BI2 linea DN65 al colector de cubierta + detector de humo E5', 8.0, 14.5, 0.9, 2.0)
esc_old = [i for i in c5 if i['n'].startswith('C5-A4: ESCAPE')][0]
add('C5-A4 v3: 2 silenciadores waterlift DN250 (cuerpo 420 x 800, 38 kg + 45 kg de agua retenida c/u) en E1, |y| 1,00, z 1,91', 166.0, 0.80, 0.0, 1.91)
neto_sin_esc = sum(i['m'] for i in c5 if not i['n'].startswith(('C5-A4: ESCAPE', 'C5-A4 v3: 2 silenciadores')))*1000
esc = sum(i['m'] for i in c5 if i['n'].startswith(('C5-A4: ESCAPE', 'C5-A4 v3: 2 silenciadores')))*1000
neto = neto_sin_esc + esc
o(f'\n  NETO C5 v3: sistemas sin escape {neto_sin_esc:+.1f} kg ; escape (tubo 200 + waterlift 166) {esc:+.0f} kg ; TOTAL {neto:+.1f} kg   (v2 {neto_v2:+.1f}: delta {neto-neto_v2:+.1f} kg ; banda +-30 % {neto*0.7:+.0f}...{neto*1.3:+.0f})')
o(f'  Delta v3-v2 por concepto: motobombas +292+8 ; bombas de achique -20 ; BA3+banco+cargador -144 ; descarga DN65 -14 ; silenciadores +166 = {292+8-20-144-14+166:+d} kg')
allit = C4['items'] + c5
r2 = efecto_pesos([(i['n'], i['m'], i['x'], i['z']) for i in allit])
My = sum(i['m']*i['y'] for i in allit)
r = efecto_pesos([(i['n'], i['m'], i['x'], i['z']) for i in c5])
o(f'  Solo C5 v3: dLCG {r["dLCG"]*100:+.2f} cm, dKG {r["dKG"]*100:+.2f} cm, asiento {r["dtrim_cm_proa"]:+.2f} cm (+ proa)')
o(f'  C4 v3.1 {C4["masa_t"]*1000:+.0f} + C5 v3 {neto:+.0f} = {r2["masa_t"]*1000:+.0f} kg = {r2["masa_t"]/margen_t*100:.0f} % del margen de {margen_t} t ; quedan {margen_t-r2["masa_t"]:.2f} t = {(margen_t-r2["masa_t"])/Delta_rosca_sin_margen*100:.1f} % de la rosca sin margen (criterio 15 % ya incumplido desde C4: decide Ana)')
o(f'  LCG {LCG:.3f} -> {LCG+r2["dLCG"]:.3f} m ({r2["dLCG"]*100:+.2f} cm) ; KG {KG:.3f} -> {KG+r2["dKG"]:.3f} m ({r2["dKG"]*100:+.2f} cm) ; asiento 9,9 -> {9.9-r2["dtrim_cm_proa"]:.1f} cm por popa (limite 17) ; TCG {My/Delta_pc*100:+.2f} cm')
rr = efecto_pesos([(i['n'], i['m'], i['x'], i['z']) for i in allit], absorbe_en_margen=False)
o(f'  Si el margen NO absorbiera: dDelta {rr["dDelta"]*1000:+.0f} kg ({rr["dDelta"]/Delta_pc*100:+.2f} %), dT {rr["T_cm"]:+.2f} cm, dKG {rr["dKG"]*100:+.2f} cm ; autonomia [REF] {366.0/(1+rr["dDelta"]/Delta_pc):.0f} MN totales = {366.0/(1+rr["dDelta"]/Delta_pc)/300*100-100:.1f} % de reserva sobre 300 MN')
out = dict(masa_t=r2['masa_t'], dLCG=r2['dLCG'], dKG=r2['dKG'], dtrim_cm_proa=r2['dtrim_cm_proa'], dTCG=My/Delta_pc, items=allit, neto_c5_t=neto/1000, neto_c5_sin_escape_t=neto_sin_esc/1000)
json.dump(out, open(os.path.join(SAL5, 'c5_pesos_v3.json'), 'w'))
o.close()
