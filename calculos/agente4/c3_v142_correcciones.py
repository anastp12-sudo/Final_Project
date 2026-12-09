# -*- coding: utf-8 -*-
"""C3 v14.2 (A4-189): correcciones de las inconsistencias de A5 al armar los entregables v14.
 (1) trabe de BH3: T80x4+40x5 vs T70x4+40x6; (2) sa del pandeo de chapa de cubierta 34,8 vs 40,2 N/mm2; (3) anillos del tunel (pulsos x1,5);
 (4) alternativas con espesor comercial <= 8 mm para todo lo > 8 mm [NV catalogo].
Reproducir: cd calculos/agente4 && python3 -I c3_v142_correcciones.py -> c3_salida/c3_v142_correcciones.txt y c3_v142_canonicos.csv
Requiere los modulos c3_abs_regla / c3_abs_escantillones / c3_tunel_v14 (ya existentes). Sin regresiones (R2 n/a). Rotulos: [REF] orden de magnitud, [EST] estimacion, [NV] no verificado."""
import os, sys, io, csv, math, itertools
import numpy as np
if not hasattr(np, 'trapz'): np.trapz = np.trapezoid
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'agente3'))
import c3_abs_regla as R, c3_abs_escantillones as E, c3_tunel_v14 as T
OUT = os.path.join(HERE, 'c3_salida'); buf = io.StringIO()
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); print(s, file=buf)
SYW = R.MAT['5083-H116']['syw']; NB, NT = R.ncg_limites(); res = E.total(NB, 'uno')
def Tp(nom):
    H, tw, bf, tf = [int(v) for v in nom.replace('T', '').replace('+', 'x').split('x')]
    return dict(nom=nom, tipo='T', H=H, tw=tw, bf=bf, tf=tf, mat='5083-H116')
def SMp(nom, t, w):
    e = E.evalua(Tp(nom), t, w); return min(e['SM_ala'], e['SM_chapa']), e
def I_sec(hw, tw, bf, tf):
    I = tw*hw**3/12.0 + 2*(bf*tf**3/12.0 + bf*tf*((hw + tf)/2.0)**2); c = hw/2.0 + tf
    return I/c/1e3, 2.66e-3*(hw*tw + 2*bf*tf), I
CAN = []   # filas de la tabla canonica

# ================================================================== 1. TRABE DE BH3
P('=' * 110); P('C3 v14.2 (A4-189) - correcciones de las inconsistencias de A5'); P('=' * 110)
P('\n[1] TRABE HORIZONTAL DE BH3 (#20, x 10,0): T80x4+40x5 (c3_abs_BH3.csv, v14.1) vs T70x4+40x6 (c3_cierre_BH3.csv)')
g3 = E.geo(10.0); zb, zd = g3['zk'], g3['zd']; H3 = zd - zb; z_tr = zb + 0.59*H3
p = R.p_estanco(z_tr, zd); s = 0.5*(z_tr - zb) + 0.5*(zd - z_tr); sa = R.SIG_ST['mamparo_estanco']*SYW
P(f"   Datos: z trabe {z_tr:.3f} m; p = N3 h = {p:.2f} kN/m2; s {s*1000:.0f} mm; sigma_a 0,85 syw = {sa:.2f} N/mm2; chapa 5 mm; SM_req = 83,3 p s l^2/sa [3-2-4/1.3.1]")
filas = []
for l in (1.5, 1.3):
    w = R.w_eff(5.0, s*1000, True, l*1000); req = 83.3*p*s*l**2/sa; Ireq = R.I_req(p, s, l, 0.0021)
    for n in ('T70x4+40x6', 'T80x4+40x5'):
        sm, e = SMp(n, 5.0, w); hw = e['hw']; tw = Tp(n)['tw']
        tn = R.t_alma_corte(p, s, l, hw, 0.5*SYW/math.sqrt(3.0))
        P(f"   l {l:.2f} m (w_ef {w:.0f}): req {req:.2f} cm3 | {n}: SM {sm:.2f} (margen {100*(sm/req-1):+.1f} %), I {e['I_cm4']:.0f} >= {Ireq:.0f} cm4, tw_req corte {tn:.2f} <= {tw} mm, hw/tw {hw/tw:.1f} <= {R.esbeltez_alma('5083-H116', False):.1f}, {e['masa_kgm']:.2f} kg/m")
        filas.append((l, n, sm, req))
P("   => T70x4+40x6 da +0,6 % con l 1,50 m (SIN margen: no cumple la regla de seleccion SM >= 1,05 req) y es el perfil que figuraba en el TEXTO fijo de c3_cierre.py (rotulo desactualizado: el valor +8,0 % de su tabla era de T80x4+40x5, SM 22,5 cm3).")
P("   => CANONICO: T80x4+40x5 (5083-H116, alma 80x4, ala 40x5 [todo <= 8 mm]): SM 22,48 cm3, +8,0 % con l 1,50 m (sin primarios) y +43 % con l 1,30 m (con primarios verticales), tw_req 3,27 <= 4. Se corrigio c3_cierre.py (rotulo = perfil seleccionado por el calculo).")
CAN.append(['BH3 trabe horizontal (#20)', 'T80x4+40x5', 'SM 22,48 cm3 vs req 20,80 (+8,0 % con l 1,50; +43 % con l 1,30)', 'c3_abs_BH3.csv; este script [1]', 'reemplaza T70x4+40x6 del informe/cierre'])

# ================================================================== 2. sigma_a DEL PANDEO DE CUBIERTA
P('\n[2] sigma_a DEL PANDEO DE CHAPA DE CUBIERTA (3-2-3/1.5.1 p.73-74): 34,8 vs 40,2 N/mm2')
SMR5, d5 = R.SM_viga(R.LR, R.IN['B'], R.IN['Cb'], R.IN['V_max'], '5083-H116'); Q = d5['Q']
P(f"   sa = fp/(C Q) x SM_R/SM_A = 175/(0,9 x {Q:.3f}) x {SMR5:.1f}/SM_A.  SM_R (regla, 5083, L {R.LR:.2f} m) y Q no cambian; lo unico que cambia es SM_A = modulo de la seccion maestra PROVISTO (fondo, mas debil).")
filas2 = []
for lab, tc in (('v14.1 (adoptado: 6 mm)', 6.0), ('v14.1 con cubierta de 5 mm', 5.0)):
    v = E.viga_casco(res['adopt'], tcub=tc); SMA = min(v['SM_deck'], v['SM_bottom']); sE, sc, sa_ = E.pandeo_chapa(400., 1000., tc, SMA, SMR5, '5083-H116', Q=Q)
    P(f"   {lab}: SM_A = {SMA:.0f} cm2-m (fondo {v['SM_bottom']:.0f}; cubierta {v['SM_deck']:.0f}) -> sa = {sa_:.1f} N/mm2 ; sE chapa {sE:.1f} -> {'CUMPLE' if sE >= sa_ else 'NO CUMPLE'} (margen {100*(sE/sa_-1):+.0f} %)")
    filas2.append((tc, SMA, sa_, sE))
sa140 = 175/(0.9*Q)*SMR5/641.0
P(f"   v14 (A4-169, n_cg 1,42 g, chapa de fondo de E3 = 7 mm): SM_A = 641 cm2-m (A4-169) -> sa = 175/(0,9 x {Q:.3f}) x {SMR5:.1f}/641 = {sa140:.1f} N/mm2 (= 40,2). Con 5 mm: sE 38,8 < 40,2 NO cumplia -> por eso v14 fijo 6 mm.")
P("   => CANONICO v14.1: sa = 34,8 N/mm2 (SM_A 741 con chapa de fondo de 8 mm en E3-E5a, subio por el slamming n_cg 2,50 g). El 40,2 es de v14 (SM_A 641) y queda SUPERADO: no mezclar.")
P(f"   => Consecuencia: con SM_A 741 el criterio que fijaba 6 mm de cubierta (E2-E5b) ya NO lo exige: con 5 mm sa = {filas2[1][2]:.1f} y sE = {filas2[1][3]:.1f} (+{100*(filas2[1][3]/filas2[1][2]-1):.0f} %, cumple). Se MANTIENEN 6 mm (propuesta: margen de pandeo +{100*(filas2[0][3]/filas2[0][2]-1):.0f} % contra +{100*(filas2[1][3]/filas2[1][2]-1):.0f} %; el cambio dejaria el pandeo de cubierta como el miembro mas fino y no esta ratificado por A3).")
area = 0.0
for z in E.ZONAS:
    if z[0] in ('E2', 'E3', 'E4', 'E5a', 'E5b'): area += E.areas_zona(z)[2]
P(f"   Oportunidad [EST]: 5 mm en E2-E5b ahorraria {area:.1f} m2 x 1 mm x 2,66 = {area*2.66:.0f} kg (bruto, sin descontar escotillas/casilla); NO adoptada. A3/A5: decidir; el informe C3 debe decir 34,8 (v14.1) y que 40,2 era v14.")
CAN.append(['sigma_a pandeo de chapa de cubierta (3-2-3/1.5.1)', '34,8 N/mm2 (v14.1)', f'SM_A {filas2[0][1]:.0f} cm2-m; sE 6 mm = 55,9 (+{100*(filas2[0][3]/filas2[0][2]-1):.0f} %); 5 mm = 38,8 vs sa {filas2[1][2]:.1f} (+{100*(filas2[1][3]/filas2[1][2]-1):.0f} %)', 'c3_abs_verificacion.txt 6.4; este script [2]', '40,2 era v14 (SM_A 641): superado; cubierta se mantiene en 6 mm'])

# ================================================================== 3. ANILLOS DEL TUNEL
P('\n[3] ANILLOS DEL TUNEL con pulsos x1,5 [NV] (A3-204: SM 76 < 81 cm3, -6 %)')
r = T.calcula(R, E, NB, res['adopt'][('fondo', 'E1')], 1.5, verbose=False)
import c0_v14 as V
xs, arc, cho = T.geometria(V.CT); xfin = V.CT.x_fin(); xf = np.arange(0.25, xfin, 0.5); af = np.interp(xf, xs, arc)
pT = r['p']; tT = r['tcom']; wT = R.w_eff(tT, 500., True, float(arc.max())*1000)
P(f"   Datos: p {pT:.1f} kN/m2 (slamming n_cg {NB:.2f} g x 1,5 pulsos [NV]); techo {tT:.0f} mm; s 0,5 m; luz = arco max {arc.max():.3f} m; w_ef {wT:.0f} mm")
for lab, f in (('A4 (3-2-4 Tabla 1: transversales de fondo en slamming 0,80 syw)', 'fondo_trans_slam'), ('A3-204 (0,65 syw, longitudinales de fondo en slamming)', 'fondo_long_slam')):
    P(f"   SM_req con sa = {R.SIG_ST[f]:.2f} syw = {R.SIG_ST[f]*SYW:.1f}: {83.3*pT*0.5*float(arc.max())**2/(R.SIG_ST[f]*SYW):.1f} cm3  [{lab}]")
SMreq65 = 83.3*pT*0.5*float(arc.max())**2/(R.SIG_ST['fondo_long_slam']*SYW); SMreq80 = r['SMreq']
P("   Origen de la discrepancia: A3 aplico 0,65 syw (SM_req 81); un anillo es una transversal (0,80 -> 66). Los anillos T140x6+50x6 (SM 74,7) dan +13 % con 0,80 y -8 % con 0,65. Se adopta la alternativa que cumple con AMBOS criterios (envolvente):")
cand = []
for n in ('T140x6+50x6', 'T140x6+60x6', 'T150x6+50x6', 'T140x6+50x8', 'T140x6+60x8', 'T140x8+50x6'):
    sm, e = SMp(n, tT, wT); Tpf = Tp(n); hw = e['hw']
    ok = sm >= SMreq65 and hw/Tpf['tw'] <= R.esbeltez_alma('5083-H116', True) and ((Tpf['bf']-Tpf['tw'])/2.0/Tpf['tf']) <= R.lim_proporciones('ala', '5083-H116', 0.8*SYW)
    cand.append((n, sm, e['masa_kgm'], ok)); P(f"      {n:13s}: SM {sm:5.1f} cm3 ({100*(sm/SMreq65-1):+5.1f} % vs 0,65 ; {100*(sm/SMreq80-1):+5.1f} % vs 0,80), {e['masa_kgm']:.2f} kg/m, hw/tw {hw/Tpf['tw']:.1f}, ala {(Tpf['bf']-Tpf['tw'])/2.0/Tpf['tf']:.1f}: {'CUMPLE ambos' if ok else 'no cumple 0,65'}")
nuevo = 'T140x6+50x8'; sm_n, e_n = SMp(nuevo, tT, wT); k0 = r['kgm']; k1 = e_n['masa_kgm']
sum_arc = float(sum(af)); d_tun = 2*sum_arc*(k1 - k0)*1.10*1.10
P(f"   => ADOPTADO (propuesta): anillo {nuevo} (alma 140x6, ala 50x8: todo <= 8 mm): SM {sm_n:.1f} cm3 (+{100*(sm_n/SMreq65-1):.1f} % con 0,65; +{100*(sm_n/SMreq80-1):.0f} % con 0,80), {k1:.2f} kg/m (+{k1-k0:.2f}); 6 anillos por tunel, arco total {sum_arc:.2f} m (+10 % cartelas, +10 % soldadura de los totales).")
P(f"   => Peso: +{d_tun:.1f} kg (2 tuneles) -> tunel neto {r['total_kg']:.0f} -> {r['total_kg']+d_tun:.0f} kg (+ arbotante 16 = {r['total_kg']+d_tun+16:.0f}); casco estructural 9 675 -> {9675+d_tun:.0f} kg (efecto en KG/LCG despreciable: 3 kg en x 0-3 m).")
P("   Con el arco MEDIO 0,78 m (A3: 'cumple') el T140x6+50x6 ya cumple; el arco maximo 0,95 m se da solo en x 0,25-1,25 m (4 de 6 anillos > 0,84 m) -> se refuerza por conservadurismo y cobertura de pulsos [NV].")
CAN.append(['anillos del tunel (perfiles curvos c/0,5 m)', 'T140x6+50x8', f'SM {sm_n:.1f} vs req 66,1 (sa 0,80) / 81,4 (sa 0,65): cumple ambos; {k1:.2f} kg/m', 'c3_tunel_v14.py + este script [3]', f'reemplaza T140x6+50x6 (SM 74,7: -8 % con 0,65); tunel neto 221 -> {r["total_kg"]+d_tun:.0f} kg'])

# ================================================================== 4. ALTERNATIVAS <= 8 mm
P('\n[4] ESPESORES Y ALAS > 8 mm SIN CATALOGO [NV]: alternativa con comercial <= 8 mm (Hydro/Speira: chapa 5083-H116 hasta 8 mm en F58) o chapa de 10/12 mm con proveedor [NV]')
p_f = 117.1
P("   4.1 Chapa de fondo (3-2-3/1.3.1 slamming, p 117,1 kPa, sa 1,0 syw fuera de 0,4L, l 500 mm): separacion maxima s para t = 8 mm")
alt = {}
for zn, s0, t0 in (('E5b', 453., 10.), ('E6', 639., 12.)):
    lo, hi = 150., s0
    for _ in range(60):
        mid = (lo+hi)/2; tq = R.t_chapa(p_f, mid, 500., 1.00*SYW, '5083-H116', 'fondo')[0]
        lo, hi = (mid, hi) if tq <= 8.0 else (lo, mid)
    alt[zn] = lo; P(f"      {zn}: actual s {s0:.0f} mm -> t {R.t_chapa(p_f, s0, 500., SYW, '5083-H116', 'fondo')[0]:.2f} mm -> {t0:.0f} mm; con t = 8 mm: s <= {lo:.0f} mm (hay que pasar de s {s0:.0f} a {lo:.0f} mm: {s0/lo:.2f}x mas longitudinales)")
ab = {z: E.areas_zona(zz)[0] for zz in E.ZONAS for z in [zz[0]]}
for zn, s0, t0 in (('E5b', 453., 10.), ('E6', 639., 12.)):
    A = ab[zn]; dm_pl = A*(t0 - 8.0)*2.66
    n0 = round(A/ (s0/1000.0)/max(1.0, 1.0)); 
    P(f"      {zn}: area de fondo {A:.2f} m2: ahorro de chapa {dm_pl:.0f} kg; costo: longitudinales extra (largo ~{(A/(s0/1000.0)):.1f} m a s {s0:.0f} -> {(A/(alt[zn]/1000.0)):.1f} m a s {alt[zn]:.0f}) x 1,0 kg/m (T70x4+40x5 ~ 1,0 kg/m) = +{(A/(alt[zn]/1000.0)-A/(s0/1000.0))*1.0:.0f} kg [EST]")
P("      => Alternativa A (todo <= 8 mm): E5b y E6 con s <= %.0f mm (mismo p y l 500 mm: la cota es la misma) -> chapa 8 mm; E5b pasa de 453 a 429 mm (+6 %% de longitudinales: coincide con la pregunta de A3 'separacion <~ 430'); E6 de 639 a 429 mm (~%.1fx el numero de longitudinales T70x4+40x5). Ahorro de chapa 22 + 23 kg contra +2 kg de longitudinales [EST]. Alternativa B: chapa de 10 y 12 mm de 5083-H116 con proveedor [NV: la lista F58 llega a 8 mm]; soldar a tope con penetracion completa (U21). Recomendacion de A4: A para E5b y E6 (menos masa, todo comercial); B solo si el taller prefiere no multiplicar longitudinales en E6." % (alt['E6'], 639/alt['E6']))
# 4.2 vagras de cubierta
P("   4.2 Vagras de cubierta y +-1,6 (alas de 10-12 mm): alternativa con tw <= 8 y tf <= 8 (ala mas ancha), 5083-H116, sa 0,75 syw, I con K4 0,0018, chapa 6 mm, w_ef 750")
POOL_G = []
for H, tw, bf, tf in itertools.product((160, 200, 250, 300, 350, 400), (5, 6, 8), (60, 80, 100, 120, 150, 180, 200, 250), (6, 8)):
    if bf >= 2*tw + 10: POOL_G.append(dict(nom=f'T{H}x{tw}+{bf}x{tf}', tipo='T', H=H, tw=tw, bf=bf, tf=tf, mat='5083-H116'))
pb = R.p_cubierta_expuesta() if hasattr(R, 'p_cubierta_expuesta') else 11.38
bays = [('BH1-BH2', 2.0, 5.5, 'T250x8+120x6'), ('BH2-BH3', 5.5, 10.0, 'T300x8+100x12'), ('BH3-BH4', 10.0, 14.0, 'T250x8+100x12'), ('BH4-BH5', 14.0, 18.0, 'T250x8+150x6')]
save = E.POOL; E.POOL = POOL_G; dm_v = 0.0; tcub = 6.0
for nm, x0, x1, act in bays:
    l = x1 - x0; hd = float(np.mean([E.geo(x)['hd'] for x in np.linspace(x0, x1, 9)])); s_ = 1.6 + (hd - 1.6)/2.0
    w = R.w_eff(tcub, s_*1000, True, l*1000); b = E.elige(lambda sa_: 83.3*pb*s_*l**2/sa_, pb, s_, l, R.SIG_ST['cubierta_trans'], tcub, w, False, True, 0.0018, 400.0, 0.5, 'min', '5083-H116')
    SMr = 83.3*pb*s_*l**2/(R.SIG_ST['cubierta_trans']*SYW); sm_a, e_a = SMp(act, tcub, w)
    if b is None: P(f"      {nm}: sin solucion con tf <= 8 en el pool"); continue
    sm_b = min(b[2]['SM_ala'], b[2]['SM_chapa']); dm = 2*l*(b[0] - e_a['masa_kgm']); dm_v += dm
    P(f"      {nm}: req {SMr:.0f}; actual {act} SM {sm_a:.0f} {e_a['masa_kgm']:.2f} kg/m -> ALT {b[1]['nom']} SM {sm_b:.0f} ({100*(sm_b/SMr-1):+.0f} %), {b[0]:.2f} kg/m; dif. {dm:+.1f} kg (2 vagras)")
E.POOL = save
P(f"      => Alternativa: las 4 vagras con alas <= 8 mm cambian la masa en {dm_v:+.0f} kg (de 231 kg netos); se usa si el proveedor [NV] no entrega chapa/flat de 10-12 mm. Alternativa B: ala = pletina 100x12 (o 100x10) de 5083 [NV catalogo].")
# 4.3 viga de izado
M = 2.5*9.80665*(1 + 0.5*NB)*1.30/4.0; SMreq_i = 1000*M/(0.75*SYW)
P(f"   4.3 Viga de izado (SM_req {SMreq_i:.0f} cm3, 1,10 de margen): actual I224 alma 200x6 + 2 alas 80x12 SM {I_sec(200, 6, 80, 12)[0]:.0f}, {I_sec(200, 6, 80, 12)[1]:.1f} kg/m")
for hw_, tw_, bf_, tf_ in ((200, 6, 120, 8), (200, 6, 140, 8), (220, 6, 120, 8), (200, 8, 120, 8)):
    sm_, mk_, _ = I_sec(hw_, tw_, bf_, tf_); ok = sm_ >= 1.10*SMreq_i and ((bf_-tw_)/2.0/tf_) <= R.lim_proporciones('ala', '5083-H116', 0.75*SYW) and hw_/tw_ <= R.esbeltez_alma('5083-H116', False)
    P(f"      alt alma {hw_}x{tw_} + 2 alas {bf_}x{tf_}: SM {sm_:.0f} cm3 ({100*(sm_/SMreq_i-1):+.0f} %), {mk_:.1f} kg/m, ala saliente {(bf_-tw_)/2.0/tf_:.1f}: {'CUMPLE' if ok else 'no'}")
Af_ = 120*8; If_ = 8*120**3/12.0; scr_ = math.pi**2*R.E_AL*If_/(Af_*1300.0**2); sig_ = M*1e6/(I_sec(200, 6, 120, 8)[0]*1e3)
P(f"      => ALTERNATIVA: alma 200x6 + 2 alas 120x8 (todo <= 8 mm): mismo SM (229 cm3) y masa (8,3 kg/m) que 80x12; sigma {sig_:.0f} N/mm2, sigma_cr ala (Euler lateral, luz 1,30 m) {scr_:.0f} N/mm2 (coef {scr_/sig_:.1f}; con 80x12 era 2,7): mejora el pandeo lateral.")
# 4.4 bancada
P("   4.4 Bancada (alma 8 + ala 100x10, h 0,12-0,33 m): el minimo de la regla es ala 80x8; basta ala 100x8 (cumple la regla; SM req 79 cm3 por vagra) -> sin ninguna pieza > 8 mm. Costo: -0,2 kg/m por vagra (-4 kg en 4 vagras) [EST].")
# 4.5 tunel techo
sa_arcs = {}
P("   4.5 Techo del tunel (10 mm por pulsos x1,5 [NV]): s del panel = arco/(n largueros + 1); l 0,5 m; p 175,7 kPa; sa 1,0 syw")
for nl in (2, 3, 4):
    s_p = float(arc.max())/(nl + 1)*1000; tq = R.t_chapa(pT, s_p, 500., SYW, '5083-H116', 'fondo')[0]
    P(f"      {nl} largueros (s {s_p:.0f} mm): t_req {tq:.2f} mm -> {E.comercial(tq):.0f} mm comercial")
P("      => con 3 largueros (s 238 mm) el techo cumple con 7 mm incluso con pulsos x1,5 (se adopta 8 mm en la alternativa, = forro de E3-E5a); costo: +1 larguero T100x6+50x8")
sl = E.evalua(Tp('T100x6+50x8'), 8.0, 238.); k_l = sl['masa_kgm']; A_arc = r['A_arc']
d_techo = -2*A_arc*2.0*2.66; d_larg = 2*xfin*k_l*1.10*1.10
P(f"      Masa 2 tuneles: techo 10 -> 8 mm: {d_techo:+.0f} kg ; 1 larguero central T100x6+50x8 x {xfin:.2f} m x 2 tuneles (+20 % cartelas/soldadura): {d_larg:+.0f} kg -> neto {d_techo + d_larg:+.0f} kg [EST] (con 7 mm: {d_techo*1.5 + d_larg:+.0f} kg)")
P("      Alternativa B: techo 10 mm de 5083-H116 (chapa de 10 mm con proveedor [NV]).")
# 4.6 arbotante
P("   4.6 Pata del arbotante (chapa 20 x 220 mm, Z 161 cm3; F 35,3 kN x 0,508 m): alternativa CAJON soldado de chapa de 8 mm (todo <= 8 mm):")
B, Hh, tt = 76.0, 236.0, 8.0; Ix = (B*Hh**3 - (B-2*tt)*(Hh-2*tt)**3)/12.0; Z = Ix/(Hh/2)/1e3; A_c = B*Hh - (B-2*tt)*(Hh-2*tt)
P(f"      cajon exterior {B:.0f} x {Hh:.0f} mm, paredes 8 mm: Ix {Ix/1e4:.0f} cm4, Z {Z:.0f} cm3 (>= 161: {'CUMPLE' if Z >= 161 else 'NO'}, +{100*(Z/161-1):.0f} %), area {A_c:.0f} mm2 vs 4400 de la pata de 20 mm ({100*(A_c/4400-1):+.0f} % masa por m: +{(A_c-4400)*2.66e-3*0.508:.2f} kg). Soldadura full penetration en las 4 esquinas (3-2-13 Tabla 1) y cartela de base 400x400x8 + nervios en lugar de 12 mm [EST]. Alternativa B: pata de 20 mm de chapa o fundida [NV proveedor].")
P("   4.7 Otros > 8 mm menores (doblador de boca del tunel 10 mm, anillos de prensaestopa 350x350x10, zapata 10 mm): alternativa de 8 mm sin cambio de masa significativo (-2 kg en total; con FP + doblador adicional local si una verificacion lo pide); la regla 3-2-13 'in way of propellers' fija el tamano de soldadura, no el espesor del doblador (no hay minimo de 10 mm [PH]). Pedido a A2: catalogo de chapa > 8 mm (proveedor) o confirmar que 8 mm es el limite comercial de Speira/Hydro en 5083-H116.")
CAN.append(['espesores y alas > 8 mm (catalogo [NV])', 'alternativa <= 8 mm disponible para cada pieza', 'chapa E5b y E6 con s <= %.0f mm -> 8 mm; vagras de cubierta con alas <= 8; viga de izado alas 120x8; bancada ala 100x8; techo del tunel 8 mm con 3 largueros; pata del arbotante cajon 8 mm' % alt['E6'], 'este script [4]', 'la base sigue con 10/12 mm [NV proveedor]; la alternativa es opcion constructiva'])
open(os.path.join(OUT, 'c3_v142_correcciones.txt'), 'w').write(buf.getvalue())
w_ = csv.writer(open(os.path.join(OUT, 'c3_v142_canonicos.csv'), 'w', newline='', encoding='utf-8')); w_.writerow(['magnitud', 'valor_canonico_C3_v14.2', 'verificacion', 'fuente', 'nota'])
for row in CAN: w_.writerow(row)
