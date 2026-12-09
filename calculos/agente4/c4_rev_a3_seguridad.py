# -*- coding: utf-8 -*-
"""C4.1/C4.3/C4.4 (A4, revision de A3-212, A3-213, A3-214): recalculo de cantidades (HSC cap. 7 y 8, Ord. 4-17), cobertura de hidrantes en 2D, escala de embarco (francobordo por condicion),
geometria de fondeo/amarre, y cierre de PESOS C4 v2 (con lo agregado por A3-211..214) -> c4_salida/c4_pesos_v2.json (entrada de c4_k1k9.py).
Fuentes: F63, F65, F67, F69, F70, HSC (via F67/F69), arreglo_general.json y casco.py de A3 (solo lectura). Sin regresiones (R2 n/a). [EST] = estimacion; [NV] = no verificado.
Reproducir: cd calculos/agente4 && python3 c4_rev_a3_seguridad.py -> c4_salida/c4_rev_seg.txt, c4_pesos_v2.json"""
import json, math, csv
import numpy as np
from c4_comun import *
HERE4 = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE4)
o = Out('c4_rev_seg.txt'); R = {}
A = json.load(open(os.path.join(HERE4, '..', 'agente3', 'salida_c04', 'arreglo_general.json')))
c = C.Casco(); zd = lambda x: float(c.zd(x)); sm = lambda x: float(c.semimanga(x, zd(x))[0])

o('== A4 revisa A3-212 / A3-213 / A3-214 ==')
# ------------------------------------------------------------------ 1. EXTINTORES Y DETECCION: cantidades segun HSC 7.7.1 / 7.7.4
o('\n-- 1. Extintores portatiles (HSC 7.7.4 [V-local]): >= 5 en total, >= 1 fuera de cada entrada a maquinas, >= 5 kg (polvo/CO2) o >= 9 L (espuma), <= 23 kg, CO2 no en alojamientos --')
ext = [('CO2 5 kg', 11.9, -1.4, 'puesto de gobierno (equipo electronico)'), ('CO2 5 kg', 10.1, -0.45, 'entrada ESC_SM (maquinas E3) dentro de la cabina'),
       ('polvo 6 kg', 7.7, -0.9, 'cabina popa'), ('polvo 6 kg', 13.8, -0.45, 'E4 alojamiento/cocina'), ('polvo 6 kg', 5.9, -0.5, 'cubierta junto a ESC_E3/ESC_AUX'),
       ('polvo 6 kg', 1.7, -0.5, 'cubierta popa, ESC_AUX2/ESC_POP'), ('polvo 6 kg', 15.0, 0.9, 'proa')]
entradas = {'ESC_SM (x ~10,1)': 10.1, 'ESC_E3/ESC_AUX (x 5,3-5,7)': 5.5, 'ESC_AUX2/ESC_POP (x 1,2-2,15)': 1.7}
for nm, xe in entradas.items():
    d = min(math.hypot(x-xe, y) for _, x, y, _ in ext)
    o(f'  entrada {nm:32s}: extintor mas cercano a {d:.1f} m (<= ~3 m "fuera de cada entrada")  {"SI" if d <= 3.0 else "NO"}')
o(f'  Total {len(ext)} >= 5: SI ; polvo/CO2 >= 5 kg: SI ; CO2 en espacios de alojamiento: el de x 10,1 esta en la CABINA de practicos (espacio publico/puesto de control, no "alojamiento de tripulacion" E4): se acepta CON OBSERVACION (5 kg = 2,8 m3 en ~49 m3 de cabina = {2.8/49*100:.1f} % si se descarga entero: >5 % es peligroso -> cartel de ventilar; alternativa: polvo, +0 kg).')
R['n_ext'] = len(ext)
o('\n-- 2. Deteccion (HSC 7.7.1/7.7.2): humo + avisadores manuales en riesgo elevado/moderado; en espacios de maquinas principales ADEMAS otros factores y supervision con camara de TV desde el puesto de gobierno; 7.7.2: no basta deteccion termica en espacios sin dotacion --')
o('  A3-213: 7 humo + 2 calor/llama + 6 pulsadores + panel = 15 elementos. Faltan segun HSC 7.7.1: (a) 1 detector TERMICO en E3 y 1 en E2 (otros factores; A3 solo tiene llama en E3), (b) 2 CAMARAS de TV (E3 y E2) con monitor en la consola. Tras eso: 7 humo + 4 calor/llama (E3 llama + E3 termico, E2 termico, E4 anafe) + 6 pulsadores (cada salida: A3 6 >= 5 de A4-199) + 2 camaras + panel = 20 elementos. Peso detectores+camaras+panel+cableado [EST] 28 kg (A4-199: 25).')
R['deteccion_kg'] = 28.0
# ------------------------------------------------------------------ 3. HIDRANTES: alcance 2D
o('\n-- 3. Bocas contra incendio (HSC 7.7.5): 2 chorros de 2 mangueras en 2 bocas DISTINTAS alcanzan cualquier punto; manguera 15 m + chorro 8 m [EST] (A4-199) --')
cab = (7.5, 13.26, -1.65, 1.65)      # casilla (x0, x1, y0, y1)
esq = [(cab[0]-0.1, cab[2]-0.1), (cab[0]-0.1, cab[3]+0.1), (cab[1]+0.1, cab[2]-0.1), (cab[1]+0.1, cab[3]+0.1)]
def seg_cruza(p, q, r=cab):
    # el segmento p-q atraviesa el rectangulo r?  (muestreo)
    for t in np.linspace(0, 1, 60):
        x = p[0]+(q[0]-p[0])*t; y = p[1]+(q[1]-p[1])*t
        if r[0] < x < r[1] and r[2] < y < r[3]: return True
    return False
def camino(p, q):
    if not seg_cruza(p, q): return math.dist(p, q)
    best = 1e9
    for e1 in esq:
        if not seg_cruza(p, e1) and not seg_cruza(e1, q): best = min(best, math.dist(p, e1)+math.dist(e1, q))
        for e2 in esq:
            if e1 != e2 and not seg_cruza(p, e1) and not seg_cruza(e1, e2) and not seg_cruza(e2, q): best = min(best, math.dist(p, e1)+math.dist(e1, e2)+math.dist(e2, q))
    return best
pts = []
for x in np.arange(0.3, 20.9, 0.5):
    w = sm(x) - 0.3
    for y in (-w, 0.0, w):
        if cab[0] < x < cab[1] and abs(y) < cab[3]: continue
        pts.append((x, y))
for nm, H in (('A3-213 (x 5,9 y +1,9; x 13,4 y +1,9)', [(5.9, 1.9), (13.4, 1.9)]), ('A4 v2 (x 5,9; 13,4 y +1,9; x 1,8 y -1,9)', [(5.9, 1.9), (13.4, 1.9), (1.8, -1.9)])):
    reach = 15.0 + 8.0
    n2 = sum(1 for p in pts if sum(1 for h in H if camino(h, p) <= reach) >= 2)
    nfail = [p for p in pts if sum(1 for h in H if camino(h, p) <= reach) < 2]
    o(f'  {nm}: {n2}/{len(pts)} puntos de cubierta alcanzados por >= 2 bocas distintas (camino alrededor de la casilla <= 23 m) ; fallan: {[(round(a,1), round(b,1)) for a, b in nfail[:6]]}')
    if 'A3' in nm: R['hidr_A3_ok'] = (n2 == len(pts))
o('  Lectura: las 2 bocas de A3 YA dan doble cobertura de toda la cubierta (el tercer hidrante de proa x 18,5 de A4-199 NO hace falta: se retira). HSC 7.7.5 pide ademas una boca fuera cerca de CADA entrada a maquinas: ESC_SM y ESC_E3/AUX quedan servidas por x 5,9 y x 13,4; ESC_AUX2/ESC_POP (x 1,2-2,15) NO -> tercera boca en popa x ~1,8 (babor). Total 3 bocas, mismo peso (85 kg de bombas y piping incluidos).')
# ------------------------------------------------------------------ 4. CO2 fijo: ubicacion de los recipientes
o('\n-- 4. CO2 fijo (HSC 7.7.3.3.11/.14): recipientes FUERA del espacio protegido, en espacio accesible y ventilado --')
o('  A3-213 conserva "bateria de botellas existente en E2 (x 2,7-3,5)": E2 es parte del espacio protegido por A4-197/198 -> NO cumple 7.7.3.3.11. Propuesta A4-198 (cofre de cubierta de popa, babor, x 4,2-5,1, |y| 1,9-2,5) verificada:')
o(f'    semimanga de cubierta en x 4,2-5,1: {sm(4.2):.2f}-{sm(5.1):.2f} m; cofre hasta |y| 2,5 -> faltan {sm(4.65)-2.5:.2f} m hasta el borde (pasamanos en y 2,9): paso libre exterior 0,40 m (< 0,70) pero el paso principal es INTERIOR: crujia a y 1,9 = 1,9 m (A3: ancho libre de banda 2,90 m en x 3,5-6,0): SI cumple el paso de evacuacion (>= 0,70 m) y el pasillo de embarco de popa (x 1,0-2,2) queda libre (cofre a 2 m de la abertura).')
o(f'    carga: 265 kg a y -2,2 m -> dTCG = {-0.265*2.2/34.404*100:.2f} cm por babor (C1 TCG +0,66 cm -> -1,0 cm): escora {math.degrees(math.atan(0.0103/2.87)):.2f} gr hacia babor, efecto favorable en E1-E4 (embarco por estribor).')
# ------------------------------------------------------------------ 5. SALVAMENTO
o('\n-- 5. Salvamento (Ord. 4-17 Ag. 3 zona I; analogia HSC cap. 8, Ord. 3/18) --')
sal = [('Balsa 12 pers.', 1, '>= 11 = 100 % (Ord. 4-17: 1 balsa)', 12, 'HSC 8.10.1.1: 2 (analogia)'), ('Chalecos SOLAS', 17, '11 (100 %); 16,5 -> 17 (150 % Ord. 3/18 2.2)', 17, 'ok'),
       ('Aros', 4, '4 (2 simples) Ord. 4-17; HSC 8.3.1: 1 por banda con luz y humo; 8.3.2: 1 en cada salida y >= 2', 4, 'ok (A3: 2 popa con rabiza + 2 laterales con luz y humo)'),
       ('Cohetes paracaidas', 6, 'Ord. 3/18 1.4: 3 ; HSC 8.2.3: 12 [analogia]', 6, 'A3 3 -> A4 6 (A4-195)'), ('Bengalas de mano', 6, 'Ord. 3/18 1.4: 4', 6, 'A3 4 -> A4 6'),
       ('Fumigenas', 2, 'Ord. 3/18 1.4: 2', 2, 'ok'), ('EPIRB 406', 1, '>= 1', 1, 'ok'), ('SART/AIS-SART', 2, 'Ord. 3/18 1.2 "1 por banda" [NV literal]', 2, 'A3 1 -> A4 2 (+0,4 kg)'),
       ('VHF portatil', 2, 'Ord. 3/18 1.1: 2', 2, 'ok'), ('Dispositivo articulado hombre al agua', 1, 'Ord. 4-17 6.1', 1, 'ok (H1 de C1: 0,12 t)'), ('Puesto de reunion 0,35 m2/pers', 3.85, '3,85 m2', 3.9, 'ok (x 14-16, y -2,35..-0,4)')]
for nm, n, req, adop, nota in sal: o(f'  {nm:38s} adoptado {adop:>5}  | req: {req:70s} | {nota}')
# francobordo de embarco por condicion
o('\n-- 6. Escala de embarco: francobordo local en x 15,3 por condicion (HSC 8.7.5: directo solo si <= 1,5 m) --')
rs = list(csv.DictReader(open(os.path.join(HERE4, 'c1_salida', 'c1_condiciones_resumen.csv'))))
fbs = []
for r in rs:
    if r['id'] in ('L0', 'I1'): continue
    T, th = float(r['T']), float(r['asiento_deg']); Tx = T + (9.75-15.3)*math.tan(math.radians(th)); fb = zd(15.3) - Tx; fbs.append((r['id'], fb))
fmin, fmax = min(f for _, f in fbs), max(f for _, f in fbs)
o('  ' + ' ; '.join(f'{i} {f:.3f}' for i, f in fbs))
o(f'  Francobordo: {fmin:.3f} - {fmax:.3f} m > 1,5 m en TODAS las condiciones -> no hay embarco directo (A3 1,69 = plena carga de otra version; vigente v14: {dict(fbs)["C1"]:.3f} m).')
Hs_op = 1.5
Lesc = fmax + Hs_op/2 + 0.15 + 0.4
o(f'  Escala (A4-196 proponia 2 m): L >= francobordo max {fmax:.2f} + semiamplitud de ola Hs/2 = {Hs_op/2:.2f} + gancho sobre cubierta 0,15 + penetracion bajo el agua 0,40 = {Lesc:.2f} m -> 3,0 m (10 peldaños de 0,30 m, ancho >= 0,40 m [NV]); masa ~6 kg c/u [EST] x 2 (una por banda, junto a cada portillo).  A3 la ubica en los portillos x 14,8-16,0.')
R['escala_m'] = 3.0; R['fb_min'] = fmin; R['fb_max'] = fmax
o('  Evacuacion (Ord. 4-17 4.6.2.11 / Ag. 4 p.6): la prueba termina con las personas "en el punto de reunion listas para embarcar": NO incluye el embarco a la balsa -> se RETIRA el pedido de A4-196 de sumar t_balsa; los 174,9 s pesimistas (margen 5,1 s) de A3-109 siguen vigentes (los portillos no cambian puertas ni recorrido). No recalculado (c04_evacuacion es de A3).')
# ------------------------------------------------------------------ 7. FONDEO / AMARRE
o('\n-- 7. Fondeo y amarre (A3-212) --')
d_pipe = 0.1143
o(f'  Tubo de cadena Ø{d_pipe*1000:.0f} (cadena Ø12,5: pasa con holgura 8x d = 100 mm) centrado en x 18,98: cara de proa {18.98+d_pipe/2:.3f} (nicho termina en 19,00 -> sobresale {18.98+d_pipe/2-19.0:.3f} m) ; cara de popa {18.98-d_pipe/2:.3f} vs borde de proa de ESC_CAD 18,95 -> SOLAPE {18.95-(18.98-d_pipe/2):.3f} m: CONFIRMA el hallazgo de A3 (0,03 m solo entre ejes). PROPUESTA: ESC_CAD x 18,20-18,80 (0,60 m) y tubo en x 18,96 con nicho hasta 19,06: separacion libre tubo-escotilla {(18.96-d_pipe/2)-18.80:.3f} m (>= 0,10 para brida y brazola).')
o(f'  Volumen de caja: A3 {0.8*1.0*1.4:.2f} m3 (prisma 0,8 x 1,0 x 1,4) vs casco.py {0.974:.3f} m3 (A4-193): se adopta 0,974. Necesario 0,165 m3 (96 m, Ø12,5): {0.165/0.974*100:.0f} %; con 192,5 m 0,331 m3 (34 %).')
for nm, x in (('bitas proa 9/10', 17.6), ('guias proa 11/12', 18.5), ('cornamusas traves 13/14', 14.2), ('cornamusas traves 15/16', 6.0), ('bitas popa 17/18', 2.9), ('guias popa 19', 0.6)):
    o(f'  {nm:26s} x {x:5.1f}: semimanga de cubierta {sm(x):.3f} m')
o('  Remolque: A3 solo tiene el biton central x 3,7 (popa). A4-194: 2 puntos de remolque (proa y popa) para 78 kN (1,2 x 65 kN). PROPUESTA: biton 20 (x 3,7) Ø193,7x8 (78 kN a 0,20 m: sigma 75 N/mm2) y, para ser remolcada de proa, las bitas 9/10 con malla/pie de gallo: carga por bita 1,2 x 65 / (2 cos 30 gr) = 45 kN -> M = 9,0 kN m: tubo Ø168,3x8 (W 154 cm3): sigma = {:.0f} N/mm2 <= 100.'.format(45e3*0.2/154e-6/1e6))
R['sigma_bita_remolque'] = 45e3*0.2/154e-6/1e6
# ------------------------------------------------------------------ 8. PESOS v2
o('\n-- 8. Pesos y centros C4 v2 (A4-200 + lo agregado por A3-211..214) --')
F = json.load(open(os.path.join(SAL, 'c4_fondeo.json'))); S = json.load(open(os.path.join(SAL, 'c4_salvamento.json'))); I = json.load(open(os.path.join(SAL, 'c4_incendio.json')))
C0 = [('C0 ancla+molinete', -0.15, 19.3, 2.8), ('C0 cadena', -0.15, 18.4, 2.0), ('C0 estachas', -0.05, 16.1, 1.4), ('C0 seguridad removible', -0.275, 16.0, 3.011)]
add = [('mastil +1,2 m + luces nuevas + cable (A3-211)', 0.025, 8.30, 7.34, 0.0),
       ('2 camaras TV + termicos E2/E3 (HSC 7.7.1) (+3 kg sobre 25)', 0.003, 8.0, 2.5, 0.0),
       ('escalas de embarco 3,0 m (2 x 6 kg) en vez de 2 x 4 kg', 0.004, 15.4, 2.9, 0.0),
       ('portillos del pasamanos x 14,8-16,0 (2 x 2 kg)', 0.004, 15.4, 2.9, 0.0),
       ('2.o SART + reflector 360 gr en techo', 0.0034, 12.6, 5.3, 0.0)]
base = [(n, m, x, z, 0.0) for n, m, x, z in F['items'] + S['items'] + I['items'] + C0]
# el cofre y los cilindros de CO2 van a babor (y -2,2)
base = [(n, m, x, z, (-2.2 if n.startswith(('CO2', 'cofre')) else 0.0)) for n, m, x, z, y in base]
items = base + add
tot = sum(i[1] for i in items); o(f'  Neto vs C0: {tot*1000:+.0f} kg (A4-200: +1112 kg; +{(tot-1.112)*1000:.0f} kg por lo de A3-211..214).')
for nm, sub in (('fondeo/amarre', F['items'] + C0[:3]), ('salvamento', S['items'] + C0[3:]), ('incendio', I['items']), ('A3 (mastil, camaras, escalas, portillos, SART)', [a[:4] for a in add])):
    r = efecto_pesos(sub); o(f'    {nm:46s} {r["masa_t"]*1000:+7.0f} kg  dLCG {r["dLCG"]*100:+5.2f} cm  dKG {r["dKG"]*100:+5.2f} cm')
r = efecto_pesos([i[:4] for i in items])
Mx = sum(i[1]*(i[2]-x_margen) for i in items); Mz = sum(i[1]*(i[3]-z_margen) for i in items); My = sum(i[1]*i[4] for i in items)
o(f'  TOTAL (margen absorbe): dLCG {r["dLCG"]*100:+.2f} cm, dKG {r["dKG"]*100:+.2f} cm, asiento {r["dtrim_cm_proa"]:+.2f} cm (+ proa), dTCG {My/Delta_pc*100:+.2f} cm ; uso del margen {tot/margen_t*100:.0f} % (quedan {margen_t-tot:.2f} t = {(margen_t-tot)/Delta_rosca_sin_margen*100:.1f} % de la rosca sin margen 24,88 t; criterio interno 15 %).')
r2 = efecto_pesos([i[:4] for i in items], absorbe_en_margen=False)
o(f'  Si NO absorbe: Delta {Delta_pc:.3f} -> {Delta_pc+r2["dDelta"]:.3f} t ({r2["dDelta"]/Delta_pc*100:+.2f} %), T {r2["T_cm"]:+.2f} cm, dKG {r2["dKG"]*100:+.2f} cm.')
R.update(masa_t=tot, dLCG=r['dLCG'], dKG=r['dKG'], dtrim_cm_proa=r['dtrim_cm_proa'], dTCG=My/Delta_pc, sin_absorber_dDelta=r2['dDelta'], sin_absorber_dKG=r2['dKG'], sin_absorber_dLCG=r2['dLCG'])
R['items'] = [dict(n=n, m=m, x=x, z=z, y=y) for n, m, x, z, y in items]
# ------------------------------------------------------------------ 9. AUTONOMIA (resistencia de Savitsky relativa)
o('\n-- 9. Autonomia a 21 kn (A4-175/176: 367 / 306 MN [REF], banda 363-381 / 302-317; exigido 300 MN x 1,2 = 360 MN) --')
sys.path.insert(0, os.path.join(HERE4, '..', 'agente3')); sys.path.insert(0, HERE4)
from dataclasses import replace
import potencia
from params import OPCION_B_21M
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=7.85 + 1.4, eta_G=0.97)
def sav(W, lcg, kg): s = potencia.savitsky_acotado(d0, W, lcg, kg); return s['R_tot_kN'], s['tau']
R0, t0 = sav(Delta_pc, 8.1840, KG)          # V14C de A4-175
caso = {}
for nm, W, lcg, kg in (('v14 (V14C)', Delta_pc, 8.1840, KG), ('C4 con margen que absorbe', Delta_pc, 8.1840+r['dLCG'], KG+r['dKG']),
                       ('C4 SIN absorber (Delta +%.2f t)' % tot, Delta_pc+r2['dDelta'], 8.1840+r2['dLCG'], KG+r2['dKG'])):
    Rk, tau = sav(W, lcg, kg); f = Rk/R0
    caso[nm] = f
    o(f'  {nm:34s} Delta {W:7.3f} LCG {lcg:6.3f} KG {kg:5.3f}: R(21 kn) {Rk:6.2f} kN ({(f-1)*100:+5.2f} %), tau {tau:.2f} gr -> autonomia {367/f:5.0f} / {306/f:5.0f} MN (reserva 20 %) vs 360 requeridos [REF: escala por R, eta y sfoc constantes]')
R['aut_absorbe'] = 367/caso['C4 con margen que absorbe']; R['aut_sin'] = 367/list(caso.values())[2]
R['aut_absorbe_res20'] = 306/caso['C4 con margen que absorbe']; R['aut_sin_res20'] = 306/list(caso.values())[2]
json.dump(R, open(os.path.join(SAL, 'c4_pesos_v2.json'), 'w'), indent=1, default=float)
o.close()
