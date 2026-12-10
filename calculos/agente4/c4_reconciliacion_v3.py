# -*- coding: utf-8 -*-
"""C4 (A4, A4-208): reconciliacion partida por partida de pesos A3 (+957 kg, A3-220) vs A4 (+1 152 kg, A4-206) y cifra CANONICA v3.
Cada partida: masa [kg], x, y, z (y<0 = babor). Convencion: neto vs C0 v14 (se quita lo de C0 y se agrega lo de C4). Autonomia con Savitsky acotado (A4-176).
Reproducir: cd calculos/agente4 && python3 c4_rev_a3_seguridad.py && python3 c4_reconciliacion_v3.py   (escribe c4_salida/c4_pesos_v3.json y c4_reconciliacion_v3.txt)
Sin regresiones (R2 n/a). [EST] = +-30 % (orden de magnitud)."""
import json, os, sys
from dataclasses import replace
from c4_comun import *
o = Out('c4_reconciliacion_v3.txt')
F = json.load(open(os.path.join(SAL, 'c4_fondeo.json')))['items']; S = json.load(open(os.path.join(SAL, 'c4_salvamento.json')))['items']; I = json.load(open(os.path.join(SAL, 'c4_incendio.json')))['items']
def it(l, y=0.0): return [dict(n=a[0], m=a[1], x=a[2], z=a[3], y=y) for a in l]
# ---- A4 v2 (A4-206), tal cual
A4 = it(F) + it(S) + it(I)
for r in A4:
    if r['n'].startswith(('CO2', 'cofre')): r['y'] = -2.2
C0F = [dict(n='C0 ancla+molinete', m=-0.15, x=19.3, z=2.8, y=0.0), dict(n='C0 cadena', m=-0.15, x=18.4, z=2.0, y=0.0), dict(n='C0 estachas', m=-0.05, x=16.1, z=1.4, y=0.0)]
C0S = [dict(n='C0 seguridad removible (140+17+10+8+30+45+25)', m=-0.275, x=16.0, z=3.011, y=0.0)]
add_v2 = [dict(n='mastil +1,2 m (A4-201)', m=0.025, x=8.30, z=7.34, y=0.0), dict(n='TV+termicos (+3)', m=0.003, x=8.0, z=2.5, y=0.0), dict(n='escalas 3 m (+4)', m=0.004, x=15.4, z=2.9, y=0.0),
          dict(n='portillos', m=0.004, x=15.4, z=2.9, y=0.0), dict(n='SART+reflector', m=0.0034, x=12.6, z=5.3, y=0.0)]
v2 = A4 + C0F + C0S + add_v2
def tot(l): return sum(i['m'] for i in l)
o('== 1. Reconciliacion de pesos (neto vs C0 v14) ==')
o(f'  A4 v2 (A4-206): {tot(v2)*1000:+.0f} kg')
# ---- diferencias partida por partida (A3-220)
o('  Diferencias con A3 (A3-220: +957 kg):')
d1 = 45; d2 = 30; d3 = 250; d4 = 20
o(f'   (a) dispositivo articulado de recuperacion 45 kg: C0 lo tenia dentro de los 275 kg de seguridad (carga.py: 140+17+10+8+30+45+25 = {140+17+10+8+30+45+25}); mi lista de 192 kg NO lo repuso -> A3 TIENE RAZON: +{d1} kg (x 6,2, z 3,1 [A3]).')
o(f'   (b) extintores+botiquin 30 kg "ya en C0": C0 los quita (275 completos) y C4 vuelve a poner 77 kg de extintores+manta (incendio) y 12 kg de botiquin etc. (salvamento): quitar 275 y agregar 77+12 es correcto. A3 deja 30 kg en pie Y suma 77+12 -> cuenta 30 kg DOS veces: NO LO ACEPTO (A3 -{d2} kg; neto A4 correcto).')
o(f'   (c) 250 kg de "contra incendio" de C0 (pesos.py: gobierno y contra incendio 0,25+0,25 = 0,5 t; snapshot v14: x 1,6, z 1,2): C0 incluia la bateria de CO2 de E2 y sus lineas; C4 las repone completas (CO2 230+cofre+piping 30 = 295 kg). No netear = doble cuenta. A3 TIENE RAZON: -{d3} kg (x 1,6, z 1,2). Incertidumbre: el 0,25/0,25 es [EST sin item]; si el 0,25 t fuera todo de gobierno (timones/servo), el neteo bajaria a 0 (+250 kg): banda reportada.')
o(f'   (d) cuna elevada 0,25 m + rampa 15 grados (A3-217): +{d4} kg [EST]; la balsa (126 kg, cota alta de fichas) NO incluia la estructura de cuna: ACEPTO +{d4} kg.')
# ---- v3 canonico
v3 = []
for r in A4:
    r = dict(r)
    if r['n'].startswith('cofre'): r['m'] = 0.038; r['y'] = -2.6; r['z'] = 3.2; r['n'] = 'cofre de CO2 1,5 m de alto + soporte (A3-218)'     # +3 kg por 1,5 m en vez de 1,35 m
    if r['n'].startswith('CO2'): r['y'] = -2.6; r['z'] = 3.0
    if r['n'].startswith('balsa'): r['y'] = -1.95; r['x'] = 15.4; r['z'] = 3.0              # cuna elevada a babor, |y| 1,60-2,30
    if r['n'].startswith('escalas'): r['m'] = 0.013; r['n'] = 'escalas de embarco 3,2 m (2 x 6,5 kg; A4-222: calado minimo 3./18 8.4.5)'
    if r['n'].startswith('deteccion'): r['m'] = 0.028; r['n'] = 'deteccion + 2 camaras TV + termicos (HSC 7.7.1)'
    if r['n'].startswith('EPIRB'): r['m'] = 0.0084; r['n'] = 'EPIRB + zafa + 2 SART + 2 VHF + reflector'
    v3.append(r)
v3 += C0F + C0S
v3 += [dict(n='dispositivo articulado de recuperacion (C0 lo tenia: A3-220)', m=0.045, x=6.2, z=3.1, y=0.0),
       dict(n='cuna elevada + rampa 15 grados (A3-217)', m=0.020, x=15.4, z=2.9, y=-1.95),
       dict(n='portillos del pasamanos (2 x 2 kg)', m=0.004, x=15.4, z=2.9, y=0.0),
       dict(n='C0: contra incendio 0,25 t (bateria CO2 E2 y lineas) -> repuesto por C4', m=-0.250, x=1.6, z=1.2, y=0.0),
       dict(n='bitas abatibles en zonas de embarco (A3-216; 4 x 1,5 kg) [EST]', m=0.006, x=10.5, z=2.6, y=0.0),
       dict(n='mastil Ø193,7x5 sin riostras, +1,2 m, luces nuevas y cable (A4-209)', m=0.030, x=8.30, z=7.34, y=0.0)]
o(f'\n  CANONICO v3: {tot(v3)*1000:+.0f} kg  (A4 v2 {tot(v2)*1000:+.0f}; A3 +957)')
o('  Puente A4 v2 +1 152 -> v3: +45 dispositivo (A3 correcto) -250 contra incendio C0 (A3 correcto) +20 cuna +6 bitas abatibles +5 mastil Ø193,7 (30 vs 25 kg) +3 cofre 1,5 m = +981 kg (v3 original) ; luego Ord. 7/94 (A4-216..219: cadena gr. 2 masa 3,7 kg/m +28 kg, remolque Ø24 y 4 amarras x 72 m +33 kg) y 3/18 8.4.5 (escalas 3,2 m +1 kg) = +%.0f kg (v3.1, 2026-12-10).' % (tot(v3)*1000))
o('  Puente A3 +957 -> v3 (version 2026-12-09, +981 antes de 7/94 y 3/18; ver linea anterior para v3.1): -30 (doble conteo de extintores/botiquin: no acepto) +30 mastil +3 TV/termicos +4 escalas 3 m +4 portillos +3,4 SART +3 cofre +6 bitas = %+.0f kg (A3-220 no incluia lo de A3-211..214 ni lo nuevo).' % (957-30+30+3+4+4+3.4+3+6))
# tabla por rama
def rama(nm, l):
    r = efecto_pesos([(a['n'], a['m'], a['x'], a['z']) for a in l]); My = sum(a['m']*a['y'] for a in l)
    o(f'    {nm:36s} {r["masa_t"]*1000:+7.0f} kg  dLCG {r["dLCG"]*100:+6.2f} cm  dKG {r["dKG"]*100:+5.2f} cm  dTCG {My/Delta_pc*100:+5.2f} cm')
    return r
o('\n== 2. Partidas por rama (v3) ==')
fon = [a for a in v3 if a['n'] in [x['n'] for x in it(F)] + [x['n'] for x in C0F] or a['n'].startswith('bitas abatibles')]
sal = [a for a in v3 if a['n'] in [x['n'] for x in it(S)] + [C0S[0]['n']] or a['n'].startswith(('dispositivo', 'cuna', 'portillos', 'escalas', 'EPIRB', 'EPIRB'))]
sal = [a for a in sal if a not in fon]
inc = [a for a in v3 if a['n'] in [x['n'] for x in it(I)] or a['n'].startswith(('cofre', 'CO2', 'deteccion', 'C0: contra'))]
inc = [a for a in inc if a not in fon and a not in sal]
res = [a for a in v3 if a not in fon and a not in sal and a not in inc]
for nm, l in (('fondeo/amarre', fon), ('salvamento', sal), ('incendio', inc), ('luces/mastil/varios', res)): rama(nm, l)
for a in v3: o(f'     {a["n"][:70]:70s} {a["m"]*1000:+8.1f} kg  x {a["x"]:5.2f}  y {a["y"]:+5.2f}  z {a["z"]:5.2f}')
r = efecto_pesos([(a['n'], a['m'], a['x'], a['z']) for a in v3]); mt = tot(v3); My = sum(a['m']*a['y'] for a in v3)
o(f'\n  TOTAL v3 (margen absorbe): {mt*1000:+.0f} kg = {mt/margen_t*100:.0f} % del margen de 3,73 t ; dLCG {r["dLCG"]*100:+.2f} cm ; dKG {r["dKG"]*100:+.2f} cm ; asiento {r["dtrim_cm_proa"]:+.2f} cm (+ proa) ; dTCG {My/Delta_pc*100:+.2f} cm')
o(f'  quedan {margen_t-mt:.2f} t = {(margen_t-mt)/Delta_rosca_sin_margen*100:.1f} % de la rosca sin margen (criterio interno 15 %)')
r2 = efecto_pesos([(a['n'], a['m'], a['x'], a['z']) for a in v3], absorbe_en_margen=False)
o(f'  Si NO absorbe: Delta {Delta_pc:.3f} -> {Delta_pc+r2["dDelta"]:.3f} t ({r2["dDelta"]/Delta_pc*100:+.2f} %), dT {r2["T_cm"]:+.2f} cm, dKG {r2["dKG"]*100:+.2f} cm, dLCG {r2["dLCG"]*100:+.2f} cm')
# sensibilidad al neteo de 250 kg
v3b = [a for a in v3 if not a['n'].startswith('C0: contra')]
rb = efecto_pesos([(a['n'], a['m'], a['x'], a['z']) for a in v3b]); mb = tot(v3b)
o(f'  Sensibilidad (si el 0,25 t de contra incendio de C0 NO existiera como item): {mb*1000:+.0f} kg = {mb/margen_t*100:.0f} % del margen ; dLCG {rb["dLCG"]*100:+.2f} cm ; dKG {rb["dKG"]*100:+.2f} cm ; sigue dentro del margen')
# cifras de GM y asiento
GMc0, trim0 = 2.886, 9.9
o(f'  LCG {LCG:.3f} -> {LCG+r["dLCG"]:.3f} m ; KG {KG:.3f} -> {KG+r["dKG"]:.3f} m ; GMc (aprox, motor C1 en k1k9 v3 da el valor oficial) {GMc0:.3f} -> {GMc0-r["dKG"]:.3f} m ; asiento plena carga {trim0:.1f} -> {trim0-r["dtrim_cm_proa"]:.1f} cm por popa (limite 17 cm)')
json.dump(dict(masa_t=mt, dLCG=r['dLCG'], dKG=r['dKG'], dtrim_cm_proa=r['dtrim_cm_proa'], dTCG=My/Delta_pc, sin_absorber=dict(dDelta=r2['dDelta'], dKG=r2['dKG'], dLCG=r2['dLCG']), items=v3), open(os.path.join(SAL, 'c4_pesos_v3.json'), 'w'), indent=1, default=float)
# ---- autonomia
o('\n== 3. Autonomia a 21 kn: contra que exigencia ==')
o('  Exigencia: 300 MN (armador, CLAUDE.md/README) CON 20 % de reserva de combustible (convencion A4-04/A4-17; lista de tareas pide 10-20 %): el combustible util (4 083 L, tanques 4 315 L) debe alcanzar 300 x 1,2 = 360 MN al consumo de servicio (90 % MCR, +15 % de resistencia de servicio, sfoc 0,215). Equivale a >= 300 MN con reserva >= 20 %.')
sys.path.insert(0, os.path.join(HERE := os.path.dirname(os.path.abspath(__file__)), '..', 'agente3')); sys.path.insert(0, HERE)
import potencia
from params import OPCION_B_21M
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=7.85 + 1.4, eta_G=0.97)
def sav(W, lcg, kg): s = potencia.savitsky_acotado(d0, W, lcg, kg); return s['R_tot_kN'], s['tau']
R0, _ = sav(Delta_pc, 8.1840, KG)
casos = (('v14 (V14C)', Delta_pc, 8.1840, KG), ('v3, margen absorbe', Delta_pc, 8.1840+r['dLCG'], KG+r['dKG']), ('v3, margen NO absorbe', Delta_pc+r2['dDelta'], 8.1840+r2['dLCG'], KG+r2['dKG']))
AU = {}
for nm, W, lcg, kg in casos:
    Rk, tau = sav(W, lcg, kg); f = Rk/R0; A = 367/f
    AU[nm] = dict(R=Rk, f=f, aut=A, reserva_equiv=(A/300-1)*100)
    o(f'  {nm:24s} R(21 kn) {Rk:6.2f} kN ({(f-1)*100:+5.2f} %) tau {tau:.2f} gr -> autonomia {A:4.0f} MN total ; sobre 300 MN: reserva real {(A/300-1)*100:4.1f} % ; con reserva 20 % queda {A/1.2:4.0f} MN ; cumple 360: {"SI" if A >= 360 else "NO"} ; cumple 300 con reserva >= 10 %: {"SI" if A >= 330 else "NO"}')
o('  Rotulo [REF/orden de magnitud]: escala por R de Savitsky acotado; eta y sfoc constantes; error del modelo ~ +-10-30 % (A4-176: banda 363-381 sin cambios). La cifra NO es un valor de diseno fino.')
json.dump(AU, open(os.path.join(SAL, 'c4_autonomia_v3.json'), 'w'), indent=1)
o.close()
