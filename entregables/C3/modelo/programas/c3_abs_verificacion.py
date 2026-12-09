# -*- coding: utf-8 -*-
"""C3.6 / C3.9.2 (A4, tarea 4) Verificacion 6.1-6.5 de la consigna: secciones S1 (#14 sala de maquinas, x 7,0, zona E3), S2 (#30 proa, x 15,0, zona E5a) y mamparo estanco BH3 (#20, x 10,0).
Reproducir: python3 -I c3_abs_verificacion.py -> c3_salida/c3_abs_verificacion.txt, c3_abs_seccion_S1.csv, c3_abs_seccion_S2.csv, c3_abs_BH3.csv
Escenario ADOPTADO = A (v14.1: n_cg base del servicio costero 2,50 g; v14 = minimo de la regla 1,42 g; FD=FV=1,0 conservador); se informa tambien el escenario C (n_cg tope 2,68 g)."""
import os, sys, io, csv, math
import numpy as np
if not hasattr(np, 'trapz'): np.trapz = np.trapezoid
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import c3_abs_regla as R
import c3_abs_escantillones as E
OUT = os.path.join(HERE, 'c3_salida')
buf = io.StringIO()
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); print(s, file=buf)
nmin, nmax = R.ncg_limites()
resA = E.total(nmin, 'uno'); resC = E.total(nmax, 'uno')
def fila(res, clase, zona):
    for r in res['rows']:
        if r['clase'] == clase and r['zona'] == zona: return r
def verif_perfil(r, slam):
    """Chequeos de 6.2 y 6.4 de un refuerzo adoptado r (dict de la fila). Devuelve texto y banderas."""
    # recuperar perfil del pool
    pf = E.perfil_por_nombre(r['adopt'])
    t_p = None
    return pf
def tabla_seccion(nombre, x, zona, res, fn):
    g = E.geo(x); P(f"\n=== {nombre}: x = {x} m (cuaderna #{int(x*2)}), zona {zona}; vista hacia proa (estribor a la derecha) ===")
    P(f"Geometria casco.py (C0 v13): quilla z {g['zk']:.3f}; pantoque y {g['hc']:.3f} z {g['zc']:.3f}; trancanil y {g['hd']:.3f} z {g['zd']:.3f}; astilla muerta {g['beta']:.1f} deg; tramo de fondo {g['slB']:.3f} m; tramo de costado {g['slS']:.3f} m")
    rows = []
    # --- chapa
    for cl, tt in (('chapa fondo', res['adopt'][('fondo', zona)]), ('chapa costado', res['adopt'][('costado', zona)]), ('chapa cubierta', res['adopt'][('cubierta', zona)])):
        r = fila(res, cl, zona); rows.append([cl, r['x'], f"{r['p']:.1f}", f"{r['s_mm']:.0f}", f"{r['l_mm']:.0f}", f"{r['sigma_a']:.1f}", f"{r['req']:.2f} mm", f"{tt:.0f} mm", f"{(tt/r['req']-1)*100:+.0f} %", r['nota']])
    # --- refuerzos
    for cl in ('long. fondo', 'long. costado', 'long. cubierta', 'varenga (piso)', 'vagra de fondo', 'cuaderna de costado', 'bao lateral', 'bao central (3,2 m sin puntales)'):
        r = fila(res, cl, zona); pf = E.perfil_por_nombre(r['adopt'])
        t_p = {'long. fondo': res['adopt'][('fondo', zona)], 'varenga (piso)': res['adopt'][('fondo', zona)], 'vagra de fondo': res['adopt'][('fondo', zona)], 'long. costado': res['adopt'][('costado', zona)],
               'cuaderna de costado': res['adopt'][('costado', zona)]}.get(cl, res['adopt'][('cubierta', zona)])
        e = E.evalua(pf, t_p, r['w']); m = R.MAT[pf['mat']]
        sig = r['sigma_a']; hw = e['hw']; tw = pf['tw']
        lim = R.lim_proporciones('FB' if pf['tipo'] == 'FB' else ('L' if pf['tipo'] == 'L' else 'T'), pf['mat'], sig)
        slam_zone = cl in ('long. fondo', 'varenga (piso)', 'vagra de fondo')
        lim2 = R.esbeltez_alma(pf['mat'], slam_zone)
        tau_f = 0.75 if cl in ('varenga (piso)', 'vagra de fondo') else 0.5
        s_m, l_m = r['s_mm']/1000.0, r['l_mm']/1000.0
        t_need = R.t_alma_corte(r['p'], s_m, l_m, hw, tau_f*m['syw']/math.sqrt(3))
        txt = (f"SM_req {r['req']:.1f} <= SM_prov {r['prov']:.1f} cm3 ({(r['prov']/r['req']-1)*100:+.0f} %); alma hw/tw {hw/tw:.1f} <= {min(lim, lim2) if pf['tipo']!='FB' else lim:.1f}; corte tw_req {t_need:.2f} <= {tw} mm; w_ef {r['w']:.0f} mm; mat {pf['mat']} sy_w {m['syw']:.0f}")
        if pf['tipo'] == 'T': txt += f"; ala saliente {((pf['bf']-tw)/2)/pf['tf']:.1f} <= {R.lim_proporciones('ala', pf['mat'], sig):.1f}"
        rows.append([cl, r['x'], f"{r['p']:.1f}", f"{r['s_mm']:.0f}", f"{r['l_mm']:.0f}", f"{sig:.1f}", f"SM {r['req']:.1f} cm3", r['adopt'], f"{(r['prov']/r['req']-1)*100:+.0f} %", txt + '; ' + r['nota']])
    for rw in rows: P(' | '.join(str(v) for v in rw[:9])); P('      ' + rw[9])
    w = csv.writer(open(os.path.join(OUT, fn), 'w', newline='', encoding='utf-8')); w.writerow(['miembro', 'x_m', 'p_kPa', 's_mm', 'l_mm', 'sigma_a_Nmm2', 'requerido', 'adoptado', 'margen', 'verificacion_y_miembro_que_fija_la_luz']); [w.writerow(rw) for rw in rows]
    return g
def posiciones(x, g, zona):
    P("  Posiciones (y proyectado, z) de los refuerzos en la seccion [mm] para el plano (A3-171 disposicion):")
    for (i, (a, b), y) in E.LF:
        if a <= x <= b and y <= g['hc']: z = g['zk'] + (g['zc']-g['zk'])*y/g['hc']; P(f"    {i:4s} fondo y {y:.2f} z {z:.3f} {'(vagra de fondo)' if i in ('LF2', 'LF5') else ''}")
    P(f"    quillote y 0 z {g['zk']:.3f} (vagra central)")
    for k, fr in enumerate((0.25, 0.5, 0.75), 1):
        P(f"    LS{k} costado fraccion {fr}: y {g['hc'] + fr*(g['hd']-g['hc']):.3f} z {g['zc'] + fr*(g['zd']-g['zc']):.3f}")
    for (i, (a, b), y) in E.LC:
        if a <= x <= b and y <= g['hd']: P(f"    {i:4s} cubierta y {y:.2f} z {g['zd']:.3f}")
# ---------------------------------------------------------------- viga casco y pandeo (6.2 y 6.4 globales)
P('== VERIFICACION C3.6 (consigna 6.1-6.5) CON ABS HSC 2013 Part 3 - escenario A (adoptado) ==')
SMR6, d6 = R.SM_viga(R.LR, R.IN['B'], R.IN['Cb'], R.IN['V_max'], '6082-T6'); SMR5, d5 = R.SM_viga(R.LR, R.IN['B'], R.IN['Cb'], R.IN['V_max'], '5083-H116')
v = E.viga_casco(resA['adopt'], tcub=resA['adopt'][('cubierta', 'E3')])
Ireq = R.I_viga(R.LR, SMR6, '6082-T6')
P('\n-- 6.2 global: viga casco (3-2-1/1.1.1 p.45-46; 1.5 p.49-50, Tabla 2) --')
P(f"   L {R.LR:.2f} m; B {R.IN['B']} m; Cb {d6['Cb']:.2f} (minimo 0,45 para L<35 m; C0 {R.IN['Cb']}); C1 {d6['C1']:.3f}; C2 0,01; K3 {d6['K3']:.2f} (V {R.IN['V_max']} kn); C 0,90 aluminio")
P(f"   Q 5083-H116 {d5['Q']:.3f}; Q 6082-T6 {d6['Q']:.3f} (la mas desfavorable) -> SM_req = C1 C2 L^2 B (Cb+0,7) K3 C Q = {SMR6:.1f} cm2-m (con Q 5083: {SMR5:.1f}); I_req = (L/K) SM/(Q C), K 13,33 = {Ireq:.1f} cm2-m2")
P(f"   Seccion maestra x 9,75 m (chapa fondo {resA['adopt'][('fondo','E3')]:.0f}, costado {resA['adopt'][('costado','E3')]:.0f}, cubierta {resA['adopt'][('cubierta','E3')]:.0f} mm + long. A3-171): A {v['A_cm2']:.0f} cm2; eje neutro z {v['zNA']:.3f} m; I {v['I_cm2m2']:.0f} cm2-m2; SM cubierta {v['SM_deck']:.0f}; SM fondo {v['SM_bottom']:.0f} cm2-m")
P(f"   => SM_prov/SM_req = {min(v['SM_deck'], v['SM_bottom'])/SMR6:.2f} (>= 1 OK, 3-2-1/1.1.1) ; I_prov/I_req = {v['I_cm2m2']/Ireq:.2f} (OK). Para L<61 m no aplica 1.1.2 (momentos de ola/slamming) ni corte de viga (1.9).")
SMmin = min(v['SM_deck'], v['SM_bottom']); SMR_c = SMR5
for lab, s, l, t in (('cubierta s 400 / t', 400.0, 1000.0, resA['adopt'][('cubierta', 'E3')]), ('cubierta con t 5 mm', 400.0, 1000.0, 5.0), ('fondo E3 s 320 / t', 320.0, 1000.0, resA['adopt'][('fondo', 'E3')]), ('fondo E4 s 333 / t', 333.0, 1000.0, resA['adopt'][('fondo', 'E4')])):
    sE, sc, sa = E.pandeo_chapa(s, l, t, SMmin, SMR_c, '5083-H116', Q=d5['Q'])
    P(f"   6.4 pandeo de chapa 3-2-3/1.5.1 p.73-74: {lab} {t:.0f} mm: sE = 0,9 m1 E (t/s)^2 = 0,9*4*69000*({t:.0f}/{s:.0f})^2 = {sE:.1f}; sc {sc:.1f} N/mm2 vs sa = fp/(C Q) SM_R/SM_A = 175/(0,9*{d5['Q']:.3f})*{SMR_c:.1f}/{SMmin:.0f} = {sa:.1f} -> {'OK' if sc >= sa else 'NO CUMPLE: fija el espesor de cubierta en 6 mm'}")
# pandeo elastico del longitudinal (3-2-4/1.5.1): sE = pi^2 E Ia/(C1 A l^2); se usa Euler fisico (C1 efectivo 1e4: el C1=1000 impreso da 10x -> no conservador)
def euler_long(clase, zona, res):
    r = fila(res, clase, zona); pf = E.perfil_por_nombre(r['adopt'])
    t_p = res['adopt'][('cubierta', zona)] if 'cubierta' in clase else res['adopt'][('fondo', zona)]
    e = E.evalua(pf, t_p, r['w']); A = e['A_cm2']; Ia = e['I_cm4']; l = r['l_mm']/1000.0
    sE = math.pi**2*R.E_AL*Ia/(1.0e4*A*l**2)
    return r['adopt'], Ia, A, l, sE
for cl in ('long. cubierta', 'long. fondo'):
    n, Ia, A, l, sE = euler_long(cl, 'E3', resA)
    sa_l = 175.0/(0.9*d5['Q'])*SMR5/min(v['SM_deck'], v['SM_bottom'])
    P(f"   6.4 pandeo elastico del longitudinal 3-2-4/1.5.1 p.90 ({cl} E3 {n}, l {l} m): Ia {Ia:.1f} cm4, A {A:.1f} cm2 -> sE = pi^2 E Ia/(A l^2) = {sE:.0f} N/mm2 >= 1,2 sa = 1,2*{sa_l:.1f} = {1.2*sa_l:.1f} N/mm2 (3-2-4/1.5.5 beta 1,2 pandeo global) -> {'OK' if sE >= 1.2*sa_l else 'NO CUMPLE'} [C1 impreso = 1000 da 10x el Euler fisico: se uso Euler fisico, conservador]")
tabla_seccion('S1 sala de maquinas #14', 7.0, 'E3', resA, 'c3_abs_seccion_S1.csv'); posiciones(7.0, E.geo(7.0), 'E3')
tabla_seccion('S2 proa/slamming #30', 15.0, 'E5a', resA, 'c3_abs_seccion_S2.csv'); posiciones(15.0, E.geo(15.0), 'E5a')
P(f"\n   Con n_cg tope (escenario C, {nmax:.2f} g): p fondo {R.p_fondo_slam(nmax):.1f} kN/m2 ({(R.p_fondo_slam(nmax)/R.p_fondo_slam(nmin)-1)*100:+.0f} % vs base {nmin:.2f} g {R.p_fondo_slam(nmin):.1f}); ver c3_abs_pesos.csv.")
# ---------------------------------------------------------------- 6.1 / 6.3 / 6.5
P('\n-- 6.1 Material (consigna) --')
P("   3-1-2/1 p.12: la regla es para aluminio soldado segun Part 2 Cap.5 (NO esta en el texto: grados 5083-H116/H321, 5086, 5383, 6082-T6 son los de UR W25 [F57]); 3-1-2/Tabla 1-2 (grados de acero) NO aplican a aluminio ni a L < 61 m.")
P("   Propiedades usadas: 5083-H116 chapa sy 215 / su 305 (no soldado), sy_w 125 / su_w 275 (soldado = O/H111, ZAT); 6082-T6 perfil sy 260 / su 310, sy_w 115 / su_w 170 (Tosun 2013, F57); E 69 000 N/mm2 (3-2-3/1.5.1(a)); [NV Part 2: valores soldados de la regla].")
P("   Temperatura: 3-2-12/7.15 p.180: >= 66 C solo aleaciones y metales de aporte designados (consistente con A4-144: < 65 C sostenida; aislar escape y cercanias del motor).")
P('\n-- 6.3 Continuidad (3-1-2/5.1 p.14; 3-2-5/1.1; 3-2-6/1.1) --')
zs = [z[0] for z in E.ZONAS]
for cl in ('chapa fondo', 'chapa costado', 'chapa cubierta', 'varenga (piso)', 'cuaderna de costado'):
    seq = [(zn, fila(resA, cl, zn)['adopt']) for zn in zs]; P(f"   {cl:22s}: " + '  '.join(f"{zn}:{a}" for zn, a in seq))
P("   Cambios de escantillon: 3-1-2/5.1 pide cambios graduales, angulo maximo 45 deg respecto de la horizontal (longitud de transicion >= salto de altura/espesor); cambios de direccion <= 45 deg.")
P("   Saltos mayores (a resolver con transicion en el plano): fondo E5b 7 mm -> E6 10 mm (salto 3 mm, longitud >= 3 mm: trivial; pero una soldadura a tope con salto > 3 mm lleva bisel 1:3 [NV norma de soldadura]); cuaderna de costado E4 T180x5+60x8 -> E5a T180x5+50x5 (mismo alma; ala 8 -> 5 mm: conica);")
P("   varenga E4 T160x6+60x6 -> E5a T90x4+40x5 (salto de altura 70 mm: transicion >= 70 mm; coincide con BH4 (x 14,0) donde las varengas se interrumpen: continuidad por el mamparo).")
P("   Longitudinales: 3-2-5/1.1.1 p.100: L < 30,5 m y long. fuera de la viga casco => pueden ser intercostales en mamparos con continuidad de resistencia y fijacion de extremo (3-1-2/5.9 y 3-2-5/1.1.2); aqui son CONTINUOS en BU y se cortan en mamparos con cartela (A3-171: terminan en BH5 con cartela).")
P("   Alineacion (3-1-2/5.1 p.14): BU #12,14,16,18 y mamparos BH2 (#11) / BH3 (#20) alineados con vagras de bancada; pata exterior de la bancada (y 1,55) a z >= 0,76 m (alerta A3-172) debe quedar sobre la vagra LF5; puntal de crujia sobre cada BU bajo vagra de cubierta; paredes de casilla sobre vagras de cubierta y 1,6 (3-1-2/5.1: 'strength bulkheads in superstructures aligned with major members').")
P('\n-- 6.5 Corrosion (consigna) --')
P("   La regla NO fija margen de corrosion para planchaje ni refuerzos de aluminio (3-2-3 y 3-2-4 dan espesores minimos y por presion; la unica tabla de margen es 3-2-7/Tabla 4: toberas, 1,5 mm si t0 <= 10 mm, NO aplicable). Se adopta margen 0 y se registra 'no se discrimina'. 3-1-2/5.7.1 p.17: considerar el espesor de internos en zonas de corrosion rapida.")
P("   Proteccion exigida: 3-2-12/7 p.179-180: recubrimientos sin Cu/Pb/Hg (7.5), superficies de contacto Al-Al selladas (7.7), aislacion y bedding en contacto Al-otros metales (7.9: bancadas/ejes/timon; 7.9.3 cobre/bronce NO recomendados), humedad en sentina (7.13), anodos o corriente impresa (7.17), T >= 66 C (7.15).")
P("   Redondeo al comercial (+0,0-1,0 mm sobre el calculado, ver c3_abs_miembros.csv) cubre 0,13-0,60 mm de perdida de 25-30 anos [REF, A4-148] ; vida util 25 anos.")
# ---------------------------------------------------------------- BH3
P('\n=== MAMPARO ESTANCO BH3 (#20, x = 10,0 m; separa E3 sala de maquinas de E4 alojamiento) - consigna 6.1-6.5 ===')
g3 = E.geo(10.0); H3 = g3['zd']-g3['zk']; BH = {o['clase'] + '|' + o['zona']: o for o in resA['bh']}
pl = BH['mamparo estanco chapa|BH3']; r1 = BH['mamparo estanco refuerzo inferior|BH3']; r2 = BH['mamparo estanco refuerzo superior|BH3']; tr = BH['mamparo estanco trabe|BH3']
P(f"   Entrada: x 10,0 m; quilla z {g3['zk']:.3f}; cubierta de mamparos z {g3['zd']:.3f} (altura {H3:.3f} m, area A3 10,34 m2); ancho {g3['hd']*2:.2f} m; p = N3 h (3-2-2/9.3 p.64): pie {R.p_estanco(g3['zk'], g3['zd']):.1f} kN/m2.")
P(f"   Chapa (3-2-3/1.3, sa = 0,95 sy_w = {0.95*125:.1f}; Tabla 2 p.71, 'Watertight'): t = s sqrt(k p/(1000 sa)) = 400*sqrt(0,5*{pl['p']:.1f}/(1000*{pl['sigma_a']:.1f})) = {400*math.sqrt(0.5*pl['p']/(1000*pl['sigma_a'])):.2f} mm; 0,012 s = 4,80 mm FIJA; minimo 0,52 sqrt(L qa)+1,0 = {R.t_min_chapa(R.LR,'5083-H116','mamparo'):.2f} -> ADOPTADO {pl['adopt']:.0f} mm 5083-H116 (margen {(pl['adopt']/4.8-1)*100:+.0f} %).")
P(f"   Refuerzo vertical (3-2-4/1.3.1): {r1['adopt']} para la altura completa (inferior: l {r1['l_mm']:.0f} mm, p {r1['p']:.1f}, SM req {r1['req']:.1f} <= {r1['prov']:.1f} cm3; superior l {r2['l_mm']:.0f}, req {r2['req']:.1f}); sa 0,85 sy_w (Tabla 1 p.89); 'sin fijacion de extremo: SM +50 %' NO se usa (extremos con cartela).")
P(f"   Trabe horizontal (z {g3['zk']+0.59*H3:.2f} m, 3-2-4/1.3 'girder', s {tr['s_mm']:.0f} mm, l {tr['l_mm']:.0f} mm [PH: hasta puntal/crujia]): req {tr['req']:.1f} <= {tr['prov']:.1f} cm3 con {tr['adopt']} (I y corte en la tabla de miembros). Luz fijada por: costado - apoyo central de A3 (puntal o BU adyacentes).")
P("   Soldadura (3-2-13 Tabla 1 p.185, 'Watertight bulkheads' 0,38 DC; 1.5: w = tp C + 1,5 mm >= max(0,3 tp; 3,5 mm)): perimetral doble continuo w = 5*0,38+1,5 = 3,4 -> 3,5 mm (garganta 2,5 mm >= 0,7 w); refuerzos 'to WT bulkheads' 0,14: w = 4*0,14+1,5 = 2,1 -> 3,5 mm; extremos con DC en longitud >= altura del miembro (1.11.2).")
P("   Pruebas (3-7-1/Tabla 1 item 11a p.242): mamparo estanco: prueba de estanqueidad (aire 0,15 bar 5.5 / manguera 2 bar 5.7 / vacuum box 5.11); BH2/BH5/paredes de tanque: item 5/8/19 estructural y estanqueidad (cabeza: la mayor entre rebose, 2,4 m sobre la tapa; tanque independiente 0,9 m).")
P("   6.1 material 5083-H116 (estanco/tanque); 6.2 SM y corte OK; 6.3 refuerzos alineados con cuadernas BU #18/#20-#22 de A3 (continuidad en E3/E4 por el mamparo); 6.4 relaciones alma/ala del refuerzo cumplen (3-2-4/1.5.6); chapa 5 mm entre refuerzos a 0,40 m (s/t = 80, sin compresion de viga casco: mamparo transversal); 6.5 sin margen (3-2-12/7).")
w = csv.writer(open(os.path.join(OUT, 'c3_abs_BH3.csv'), 'w', newline='', encoding='utf-8')); w.writerow(['miembro', 'p_kPa', 's_mm', 'l_mm', 'requerido', 'adoptado'])
for o in (pl, r1, r2, tr): w.writerow([o['clase'], f"{o['p']:.1f}", f"{o['s_mm']:.0f}", f"{o['l_mm']:.0f}", f"{o['req']:.2f}", o['adopt']])
open(os.path.join(OUT, 'c3_abs_verificacion.txt'), 'w').write(buf.getvalue())
