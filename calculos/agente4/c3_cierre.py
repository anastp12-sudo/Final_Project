# -*- coding: utf-8 -*-
"""C3 CIERRE (A4-163...): valores canonicos C3, respuesta a A3-184...186, apoyo de ejes P1b, bancadas del D16 MH, izado, vagras de cubierta,
peso estructural REAL con piezas no modeladas (base fisica), sensibilidad a n_cg y cuaderno de uniones por soldadura (ABS HSC 2013 Part 3, 3-2-13).
Reproducir:  cd calculos/agente4 && python3 -I c3_cierre.py   -> c3_salida/c3_cierre.txt + CSV (c3_cierre_*.csv, c3_cuaderno_uniones.csv)
Requiere (ya corridos, en este orden): c3_abs_escantillones.py y c3_abs_verificacion.py (este script los importa, no los reemplaza).
Regresiones: NINGUNA (R2 n/a). Rotulos: [REF] orden de magnitud/cota, [EST] estimacion con base fisica declarada, [PH] hipotesis de geometria de A3 pendiente, [NV] dato no verificado en fuentes."""
import os, sys, io, csv, math
import numpy as np, itertools
if not hasattr(np, 'trapz'): np.trapz = np.trapezoid
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'agente3'))
import c3_abs_regla as R
import c3_abs_escantillones as E
OUT = os.path.join(HERE, 'c3_salida')
buf = io.StringIO()
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); print(s, file=buf)
def wcsv(fn, hdr, rows):
    w = csv.writer(open(os.path.join(OUT, fn), 'w', newline='', encoding='utf-8')); w.writerow(hdr); [w.writerow(r) for r in rows]
NB, NT = R.ncg_limites()
NCGs = lambda n: f'{n:.2f}'.replace('.', ',')
KB = f'base {NCGs(NB)} g'; KT = f'tope {NCGs(NT)} g'
G9 = 9.80665
SYW5 = R.MAT['5083-H116']['syw']; SYW6 = R.MAT['6082-T6']['syw']
RHO = 2660.0        # kg/m3 chapa 5083 (F58)
def Tprof(nom, mat='5083-H116'):
    H, tw, bf, tf = [int(v) for v in nom.replace('T', '').replace('+', 'x').split('x')]
    return dict(nom=nom, tipo='T', H=H, tw=tw, bf=bf, tf=tf, mat=mat)
def SM_solo(p):
    """SM de un perfil T SIN chapa (viga desmontable): minimo entre ambas fibras [cm3]."""
    e = R.seccion(p, 0.0, 0.0); return min(e['SM_ala'], e['SM_chapa']), e
resA = E.total(NB, 'uno')
P('=' * 120); P('C3 CIERRE (A4-163...) - valores canonicos C3.  n_cg base', f'{NB:.3f} g (modo {R.NCG_MODO}; v14 = minimo 1,424 g), tope {NT:.3f} g.  Sin regresiones (R2 n/a).'); P('=' * 120)

# ======================================================================================== 1. IZADO >= 2,5 t (A3-184 objecion 4)
P('\n[1] IZADO >= 2,5 t POR CANCAMO (A3-184 obj. 4; A4-156(3) corregido).  Viga DESMONTABLE entre vagras de escotilla (y 0,45 y 1,75): luz 1,30 m, carga al centro')
fac_b = 1 + 0.5*NB; fac_t = 1 + 0.5*NT
izado = {}
for lab, fac in ((KB, fac_b), (KT, fac_t), ('izado en puerto, factor 1,5 [EST]', 1.5)):
    Pc = 2.5*G9*fac; M = Pc*1.30/4.0
    izado[lab] = (Pc, M)
    P(f"   {lab:36s}: P = 2,5 t x 9,80665 x {fac:.3f} = {Pc:5.1f} kN ; M = P L/4 = {M:5.2f} kN.m ; SM_req = 1000 M/sigma_a = {1000*M/(0.75*SYW5):5.0f} cm3 (sigma_a 0,75 syw = {0.75*SYW5:.1f}) / {1000*M/(0.60*SYW5):5.0f} cm3 (0,60 syw)")
Pc, M = izado[KB]
def I_sec(hw, tw, bf, tf):
    """Doble T simetrica (alma hw x tw, 2 alas bf x tf): SM [cm3], masa [kg/m], I [mm4]."""
    I = tw*hw**3/12.0 + 2*(bf*tf**3/12.0 + bf*tf*((hw + tf)/2.0)**2); c = hw/2.0 + tf
    return I/c/1e3, (hw*tw + 2*bf*tf)*2.70e-3, I
P("   CORRECCION a A3-184/A4: un perfil T SOLTADO (sin chapa) tiene el eje neutro cerca del ala: SM del lado del ala (compresion) es alto, pero el SM del lado del alma (traccion, borde libre del alma) es ~la mitad; con la misma sigma_a en ambas fibras rige el MENOR.")
for nom in ('T90x4+40x5', 'T200x8+80x10', 'T220x8+100x10', 'T240x10+100x12'):
    p = Tprof(nom); e = R.seccion(p, 0.0, 0.0); sa_, sw_ = e['SM_ala'], e['SM_chapa']; sm = min(sa_, sw_)
    hw = p['H'] - p['tf']; tau = (Pc/2.0)*1e3/(hw*p['tw'])
    Af = p['bf']*p['tf']; If = p['tf']*p['bf']**3/12.0; Lb = 1300.0
    scr = math.pi**2*R.E_AL*If/(Af*Lb**2); sig = M*1e6/(sm*1e3)
    P(f"   {nom:16s}: SM ala {sa_:6.1f} / SM alma(traccion) {sw_:6.1f} -> min {sm:6.1f} cm3 ({'CUMPLE' if sm >= 1000*M/(0.75*SYW5) else 'NO CUMPLE'} vs {1000*M/(0.75*SYW5):.0f}); {e['masa_kgm']:.1f} kg/m; sigma = {sig:.0f} N/mm2; tau alma {tau:.1f} (<= {0.5*SYW5/math.sqrt(3):.0f})")
best = None
for hw_, tw_, bf_, tf_ in itertools.product((160, 180, 200, 220, 240, 260, 300), (6, 8), (80, 100, 120), (8, 10, 12)):
    sm, mk, I_ = I_sec(hw_, tw_, bf_, tf_)
    if sm >= 1.10*1000*M/(0.75*SYW5) and hw_/tw_ <= R.esbeltez_alma('5083-H116', False) and ((bf_ - tw_)/2.0/tf_) <= R.lim_proporciones('ala', '5083-H116', 0.75*SYW5):
        if best is None or mk < best[1]: best = (sm, mk, I_, (hw_, tw_, bf_, tf_))
hw_, tw_, bf_, tf_ = best[3]; VIGA = f"I{hw_ + 2*tf_}: alma {hw_}x{tw_} + 2 alas {bf_}x{tf_}"
Af = bf_*tf_; If = tf_*bf_**3/12.0; scr = math.pi**2*R.E_AL*If/(Af*1300.0**2); sig = M*1e6/(best[0]*1e3)
smt = I_sec(hw_, tw_, bf_, tf_)[0]
P(f"   => VIGA DE IZADO ADOPTADA (doble T armada 5083-H116, la mas liviana con SM >= 1,10 x req): {VIGA} mm: SM {best[0]:.0f} cm3 (req {1000*M/(0.75*SYW5):.0f}; margen {(best[0]/(1000*M/(0.75*SYW5))-1)*100:+.0f} %) ; {best[1]:.1f} kg/m ; sigma {sig:.0f} N/mm2 ; sigma_cr ala {scr:.0f} (coef {scr/sig:.1f}) ; con techo (req {1000*izado[KT][1]/(0.75*SYW5):.0f}) {'cumple' if best[0] >= 1000*izado[KT][1]/(0.75*SYW5) else 'NO cumple'}")
best_t = None
for hw_, tw_, bf_, tf_ in itertools.product((160, 180, 200, 220, 240, 260, 300), (6, 8), (80, 100, 120), (8, 10, 12)):
    sm, mk, I_ = I_sec(hw_, tw_, bf_, tf_)
    if sm >= 1.05*1000*izado[KT][1]/(0.75*SYW5) and hw_/tw_ <= R.esbeltez_alma('5083-H116', False) and ((bf_ - tw_)/2.0/tf_) <= R.lim_proporciones('ala', '5083-H116', 0.75*SYW5):
        if best_t is None or mk < best_t[1]: best_t = (sm, mk, (hw_, tw_, bf_, tf_))
P(f"   Alternativa con el tope {NT:.2f} g de la regla (margen 5 %): alma {best_t[2][0]}x{best_t[2][1]} + 2 alas {best_t[2][2]}x{best_t[2][3]}: SM {best_t[0]:.0f} cm3, {best_t[1]:.1f} kg/m")
eV = dict(masa_kgm=best[1])
# cancamo (orejeta) [EST/PH]: chapa 2 x 8 mm (16 mm), ancho 110, agujero 36 (pasador 32)
t_pe, b_pe, d_h = 16.0, 110.0, 36.0
sig_pe = Pc*1e3/((b_pe-d_h)*t_pe); brg = Pc*1e3/(32.0*t_pe)
w_pe = 8.0; L_w = 150.0; sig_w = Pc*1e3/(0.7*w_pe*2*L_w)    # v14.1: base de orejeta 150 mm (v14: 120 mm; con 2,25 de factor la garganta daba 41 > 36 N/mm2)
P(f"   Cancamo (orejeta 2x8 mm 5083, ancho {b_pe:.0f}, agujero {d_h:.0f}): traccion neta {sig_pe:.0f} N/mm2 (<= 0,6 syw {0.6*SYW5:.0f}); aplastamiento {brg:.0f} N/mm2 (<= syu 215); soldadura a la viga: 2 x {L_w:.0f} mm (base de orejeta ampliada), w {w_pe:.0f} mm -> tau garganta {sig_w:.0f} N/mm2 (<= 0,5 tau_yw {0.5*SYW5/math.sqrt(3):.0f})  [EST: la regla no trata cancamos de izado]")
# vagra de escotilla (coaming-viga) y 0,45 / 1,75: luz 2,0 m (BH2 x 5,5 -> frente de casilla x 7,5), cargas 21 kN en x 6,0 y 7,0 (A3-173)
R_ap = Pc/2.0; M_h = R_ap*(1.5/2.0)*0.5 + R_ap*(0.5/2.0)*0.0; M_h = max(R_ap*(1.5/2.0 + 0.5/2.0)*0.5, R_ap*(1.5/2.0 + 0.5/2.0)*0.5)    # dos cargas de 21 kN a 0,5 y 1,5 m de los apoyos: R = 21 kN, M(x=0,5) = 10,5 kN.m
Hc = Tprof('T200x6+80x8'); eh = R.seccion(Hc, 6.0, 750.0)
P(f"   Vagra de escotilla (coaming-viga) y 0,45/1,75, luz 2,0 m, 2 cargas de {R_ap:.1f} kN: M = {M_h:.1f} kN.m ; SM_req = {1000*M_h/(0.75*SYW5):.0f} cm3 ; T200x6+80x8 + cubierta 6 mm (w 750): SM {min(eh['SM_ala'],eh['SM_chapa']):.0f} cm3 -> margen {(min(eh['SM_ala'],eh['SM_chapa'])/(1000*M_h/(0.75*SYW5))-1)*100:+.0f} %")
BHr = R_ap*(1.5/2.0 + 0.5/2.0)
P(f"   Reaccion a BH2 / casilla: {BHr:.1f} kN por vagra de escotilla (x 4 vagras); a BU: la via es vagra de escotilla -> BH2 (rigidizador vertical y 0,45/1,75, ver [4]) y frente de casilla (x 7,5).")
# baos de cubierta cortados por la escotilla
P("   NOTA: los baos de BU #12/#14 (x 6,0 y 7,0) quedan cortados por la escotilla (y 0,45-1,75): se reducen a tramos de 0,9 m (pasillo) y 1,25 m (costado), apoyados en la vagra de escotilla -> su carga no rige.")

# ======================================================================================== 2. BAOS CENTRALES y VAGRAS DE CUBIERTA (A3-184 obj. 5)
P('\n[2] BAOS CENTRALES SIN PUNTALES (A3-184 obj. 5) y VAGRAS DE CUBIERTA y = +-1,6 (miembro primario que los apoya)')
pb = R.p_cubierta('expuesta')
for z in ('E3', 'E4'):
    r = [q for q in resA['rows'] if q['clase'].startswith('bao central') and q['zona'] == z][0]
    pf = E.perfil_por_nombre(r['adopt']); e = E.evalua(pf, resA['adopt'][('cubierta', z)], r['w'])
    P(f"   {z}: bao central l 3,20 m, s {r['s_mm']/1000:.2f} m, p {pb:.1f} kPa, sigma_a {r['sigma_a']:.1f}: SM_req {r['req']:.1f} cm3 ; {r['adopt']} SM {r['prov']:.1f} (margen {(r['prov']/r['req']-1)*100:+.0f} %) ; I_req {R.I_req(pb, r['s_mm']/1000, 3.2, 0.0018):.0f} <= I {e['I_cm4']:.0f} cm4 ; tw_req corte {R.t_alma_corte(pb, r['s_mm']/1000, 3.2, e['hw'], 0.5*SYW5/math.sqrt(3)):.2f} <= {pf['tw']} mm ; hw/tw {e['hw']/pf['tw']:.1f} <= {R.esbeltez_alma('5083-H116', False):.1f} ; {e['masa_kgm']:.2f} kg/m")
P("   Altura 200 mm: va SOBRE cubierta dentro del escalon de casilla (0,494 m, A3-172/184); sobre los motores solo hay 0,118 m bajo cubierta (A3-182). E1,E2,E5,E6: baos por debajo de cubierta (sin limite de altura declarado).")
P("   Vagra de cubierta (y +-1,6): tramo entre mamparos estancos (BH1-BH2 3,5 m; BH2-BH3 4,5 m; BH3-BH4 4,0 m; BH4-BH5 4,0 m). Carga: ancho tributario s = 1,6 + (hd-1,6)/2 (mitad del bao central + mitad del lateral); p = 11,38 kPa (expuesta, conservador); 3-2-4/1.3.1 SM = 83,3 p s l^2/sigma_a (extremos con cartela), sigma_a 0,75 syw; I (1.3.2) K4 0,0018 (cubierta)")
# pool local con alas gruesas (>8 mm: catalogo [NV])
import itertools
POOL_G = []
for H, tw, bf, tf in itertools.product((160, 200, 250, 300, 350, 400), (5, 6, 8), (60, 80, 100, 120, 150), (6, 8, 10, 12)):
    if bf >= 2*tw+10: POOL_G.append(dict(nom=f'T{H}x{tw}+{bf}x{tf}', tipo='T', H=H, tw=tw, bf=bf, tf=tf, mat='5083-H116'))
bays = [('BH1-BH2', 2.0, 5.5), ('BH2-BH3', 5.5, 10.0), ('BH3-BH4', 10.0, 14.0), ('BH4-BH5', 14.0, 18.0)]
tcub = resA['adopt'][('cubierta', 'E3')]
poolsave = E.POOL; E.POOL = POOL_G
vag = []
for nm, x0, x1 in bays:
    l = x1 - x0; hd = float(np.mean([E.geo(x)['hd'] for x in np.linspace(x0, x1, 9)])); s = 1.6 + (hd - 1.6)/2.0
    w = R.w_eff(tcub, s*1000, True, l*1000)
    b = E.elige(lambda sa: 83.3*pb*s*l**2/sa, pb, s, l, R.SIG_ST['cubierta_trans'], tcub, w, False, True, 0.0018, 400.0, 0.5, 'min', '5083-H116')
    vag.append((nm, x0, x1, l, hd, s, w, b))
    P(f"   {nm}: l {l:.1f} m, hd {hd:.2f} m, s {s:.2f} m, w_ef {w:.0f} mm: SM_req {83.3*pb*s*l**2/(R.SIG_ST['cubierta_trans']*SYW5):.0f} cm3 -> {b[1]['nom']} (SM {min(b[2]['SM_ala'], b[2]['SM_chapa']):.0f}, I {b[2]['I_cm4']:.0f} >= {R.I_req(pb, s, l, 0.0018):.0f} cm4, tw_req {b[4]:.2f}), {b[0]:.2f} kg/m  [alas > 8 mm: catalogo F58 NV]")
E.POOL = poolsave
# masa: 2 vagras por tramo (menos el longitudinal ordinario LC4 que reemplazan, ya contado)
kg_lc = resA['adopt'][('lc', 'E3')][0]
m_vag = sum(2*(l)*(b[0] - kg_lc) for (nm, x0, x1, l, hd, s, w, b) in vag)
P(f"   Masa neta de las vagras de cubierta (2 lineas, x 2-18, menos LC4 ordinario {kg_lc:.2f} kg/m ya contado): {m_vag:.0f} kg  [EST con la regla; sin credito de los costados de casilla como alma: potencial de ahorro [NV]]")
# reaccion en mamparos
Rb = {nm: pb*s*l/2.0 for (nm, x0, x1, l, hd, s, w, b) in vag}
P("   Reacciones (R = p s l/2 por extremo y por vagra): " + '; '.join(f"{k} {v:.0f} kN" for k, v in Rb.items()) + " -> sobre BH3 (continuidad): " + f"{Rb['BH2-BH3'] + Rb['BH3-BH4']:.0f} kN por lado (y +-1,6)")
R_bh3 = Rb['BH2-BH3'] + Rb['BH3-BH4']

# ======================================================================================== 3. BANCADAS D16 MH (A3-182/184 y P1b)
P('\n[3] BANCADAS y APOYOS DEL D16 MH + ZF 2050 A (real C2: 2,100 t/linea; empuje 24,3 kN; par de salida 6,83 kN.m; P1b: motor casi horizontal -0,33 deg, desnivel de calzas 0,015 m)')
Wl = 20.6                               # kN/linea (A3-150: 2,100 t)
par_F = 6.83/0.90                       # kN por vagra (brazo 0,90 m [PH, A3-177])
hy = {5.5: (0.260, 0.123), 6.0: (0.272, 0.132), 6.5: (0.283, 0.141), 7.0: (0.294, 0.148), 8.0: (0.312, 0.160), 9.0: (0.325, 0.165), 9.5: (0.330, 0.165), 10.0: (0.333, 0.163)}   # A3 c3_185_arreglo_estructural.txt: altura de vagra sobre el forro (y 0,65 / y 1,55)
xs = sorted(hy)
DZ_MOT = 0.03     # v14 (A3-190, A4-175): el motor y su bancada suben 0,03 m (brida z 0,8688 -> 0,8988): la altura de vagra sobre el forro sube 0,03 m
def h_vag(x, k): return DZ_MOT + float(np.interp(x, xs, [hy[v][k] for v in xs]))
casos = {KB: NB, KT: NT}
P(f"   Peso {Wl} kN/linea; par {par_F:.1f} kN por vagra [PH brazo 0,90]; BU a 1,0 m (0,5 m junto a BH2/BH3): luz de flexion l (A3-171); 2 apoyos del motor por vagra, o 1 apoyo equivalente (caso extremo, falta plano D16 MH).")
est = [(5.75, 0.5), (6.5, 1.0), (7.5, 1.0), (8.5, 1.0), (9.5, 1.0)]
BANC = dict(int=('T', 6, 80, 8), ext=('T', 6, 80, 8))      # [alma 6, ala 80x8] sobre h(x) variable
rows_b = []; worst = {}
for cn, n in casos.items():
    Pv = 0.5*Wl*(1 + 0.5*n) + par_F            # carga vertical del vagra mas cargado (peso dinamico/2 + par completo), kN
    for apo in (2, 1):
        Pa = Pv/apo
        for k, nm_v in ((0, 'interior y 0,65'), (1, 'exterior y 1,55')):
            for (x, l) in est:
                h = h_vag(x, k)*1000.0
                p_ = dict(nom='b', tipo='T', H=h, tw=6, bf=80, tf=8, mat='5083-H116')
                tpf = resA['adopt'][('fondo', 'E3')]
                e = R.seccion(p_, tpf, R.w_eff(tpf, 900.0, True, l*1000))
                SMp = min(e['SM_ala'], e['SM_chapa'])
                SMr = 1000*(Pa*l/4.0)/(R.SIG_ST['fondo_trans_slam']*SYW5)
                tau = Pa*1e3/(h*6.0)
                rows_b.append((cn, apo, nm_v, x, l, h, Pa, SMr, SMp, SMp/SMr))
                key = (cn, apo, nm_v)
                if key not in worst or SMp/SMr < worst[key][0]: worst[key] = (SMp/SMr, x, h, SMr, SMp, Pa, tau)
for key, (r_, x, h, SMr, SMp, Pa, tau) in worst.items():
    P(f"   {key[0]:13s} apoyos/vagra {key[1]} {key[2]:16s}: peor estacion x {x} (alma {h:.0f} mm): P {Pa:.1f} kN ; SM_req {SMr:.0f} <= SM {SMp:.0f} cm3 (x{r_:.2f}) ; tau alma {tau:.1f} N/mm2 ({'OK' if tau <= 0.75*SYW5/math.sqrt(3) else 'NO'})")
P("   => Bancada: MINIMO DE REGLA = vagra T de alma 6 mm (5083-H116) con ALTURA = la del plano (0,12-0,33 m sobre forro, A3) y ala 80x8 mm; ADOPTADO [EST rigidez del asiento] alma 8 + ala 100x10 (SM mayor aun); 4 vagras (y +-0,65 y +-1,55) BH2-BH3 (4,5 m) sobre BU #12-#18; cartelas (2 por apoyo) bajo cada pata. Cumple con base y techo, incluso con 1 apoyo equivalente (ver margenes arriba). Reemplaza la 'reserva' de 0,25 t.")
# empuje axial
Tprop = 24.3
Aax = (6*0.140 + 80*8/1e3*1.0)*1e2                        # cm2 aprox. alma+ala por vagra (orden de magnitud)
P(f"   Empuje {Tprop} kN/linea (A3-166) hacia proa: 2 vagras en traccion/compresion axial: sigma = {Tprop*1e3/2/ (Aax*1e2):.1f} N/mm2 (despreciable); transmision a BH3/BU por cuaderna. Pendiente [NV]: limite de inclinacion y apoyos del D16 MH (A2).")
# masa bancadas
Lb_ = 4.5
def masa_bancada(tw=0.006, bf=0.080, tf=0.008, tcart=0.008, tchock=0.010):
    m = 0.0
    for k in (0, 1):
        h = np.mean([h_vag(x, k) for x in np.linspace(5.5, 10.0, 19)])
        kgm = h*tw*RHO + bf*tf*RHO         # alma + ala [kg/m]
        m += 2*Lb_*kgm                      # 2 vagras por tipo (y +-)
    cart = 4*4*2*(0.5*0.20*0.25)*tcart*RHO      # 4 vagras x 4 apoyos x 2 cartelas (triangulo 0,20x0,25)
    calza = 4*4*(0.30*0.12*tchock)*RHO          # placa de asiento (chock) 300x120 por apoyo
    return m + cart + calza
m_ban_min = masa_bancada()                                       # minimo de regla: alma 6, ala 80x8
m_ban_cen = masa_bancada(0.008, 0.100, 0.010, 0.010, 0.012)     # [EST] rigidez/vibracion del asiento del motor: alma 8, ala 100x10 [NV manual D16 MH]
m_ban_alt = masa_bancada(0.010, 0.120, 0.012, 0.012, 0.015)
# lo ya contado en el modelo para esas 4 vagras: perfil 'vagra de fondo' (T140x5+50x5) x 4 x 4,5 m
m_vg_ya = 4*Lb_*resA['adopt'][('vg', 'E3')][0]
P(f"   Masa bancadas (4 vagras BH2-BH3 + cartelas + asientos): minimo de la REGLA (alma 6, ala 80x8) {m_ban_min:.0f} kg ; ADOPTADO [EST rigidez/vibracion, manual D16 MH NV] alma 8 + ala 100x10 {m_ban_cen:.0f} kg ; alto (alma 10, ala 120x12) {m_ban_alt:.0f} kg ; ya contado en el modelo ('vagra de fondo' {resA['adopt'][('vg','E3')][1]['nom']} x 4 x 4,5 m) {m_vg_ya:.0f} kg ; reserva 250 kg del modelo previo SE ELIMINA")
D_banc = m_ban_cen - m_vg_ya - 250.0
D_banc_l = m_ban_min - m_vg_ya - 250.0
D_banc_h = m_ban_alt - m_vg_ya - 250.0

# ======================================================================================== 4. P1b: bocina x 4,416, prensaestopa BH2 z 0,698, arbotante, skeg
P('\n[4] LINEA DE EJES v14 (A3-192/194: ejes paralelos y +-1,10, hub (1,300; 1,10; 0,2299) DENTRO del TUNEL, arbotante x 1,875 sobre el techo del tunel, pasacasco/bocina x 3,66 z 0,53, prensaestopas BH2 x 5,5 z 0,77, brida ZF x 6,5 z 0,8988 (motor +0,03), eje 105 mm [NV clase]; v13 P1b: bocina x 4,416, hub z -0,017, arbotante x 1,872)')
# (a) pasacasco / bocina: v14 x 3,66 (entre #7 (3,5) y #8 (4,0); v13: 4,416): E2, fondo 6 mm, varenga local VL #9
t_f2 = resA['adopt'][('fondo', 'E2')]
d_tub = 0.150   # m diametro externo de bocina [PH: eje 105 + camisa + holgura]
dbl = 0.50*0.50*8.0e-3*RHO                  # doblador 500x500x8 por bocina
VL9 = (2*E.geo(4.0)['slB'])*(resA['adopt'][('fl', 'E2')][0])
vl_ref = 2*E.geo(4.5)['slB']*(Tprof('T200x8+80x10')['H']*0.008 + 0.080*0.010)*RHO/1e0*0.0 + 0.0
kg_vl_new = R.seccion(Tprof('T200x8+80x10'), 6.0, 400.0)['masa_kgm']
d_VL9 = 2*E.geo(4.0)['slB']*(kg_vl_new - resA['adopt'][('fl', 'E2')][0])*0.5      # refuerzo a mitad de varenga (zona de la bocina, +-y 0,5 de 1,10), por banda
P(f"   (a) Pasacasco/bocina v14 x 3,66 y +-1,10 z 0,53 (E2, forro {t_f2:.0f} mm, 3-2-13 'in way of propellers and shaft struts' 0,25 DC): doblador 500x500x8 mm = {dbl:.1f} kg c/u + varenga local VL #8 (x 4,0; A3-199b, ratificada por A4-185; sin cuaderna local #9) reforzada (T200x8+80x10 {kg_vl_new:.1f} kg/m vs {resA['adopt'][('fl','E2')][0]:.2f}) tramo y 0,6-1,6: {d_VL9:.1f} kg [PH geometria; la varenga debe pasar por vagras de bancada]")
# (b) prensaestopa BH2 (z 0,698)
bh2_ring = 2*(0.35*0.35 - math.pi/4*0.15**2)*(0.010*RHO)          # doble anillo 350x350 e=10 (ambas caras) por linea
P(f"   (b) Prensaestopa en BH2 (x 5,5; y +-1,10; z 0,77 v14): BH2 chapa 5 mm; paso con doble anillo 350x350x10 (ambas caras, soldadura 0,38 DC tp 5 -> w 3,5-4) = {bh2_ring:.1f} kg c/u; el paso NO reduce el mamparo (agujero 0,15 m << s 0,40 entre refuerzos; refuerzo vertical se desvia alrededor). Prueba de estanqueidad 3-7-1 item 11a.")
# (c) arbotante (pata unica): carga por perdida de una pala (desbalance)
m_pala = 14.0; r_pala = 0.25; n_rpm = 770.0; om = n_rpm*2*math.pi/60
F_un = m_pala*r_pala*om**2/1e3
P(f"   (c) Arbotante (pata unica, brazo 0,508 m = 0,56 D; cojinete x 1,872): carga de diseno [EST fisica]: perdida de 1 pala (m {m_pala:.0f} kg [EST bronce Ø0,9 5 palas ~70 kg], r_cg {r_pala:.2f} m, {n_rpm:.0f} rpm): F = m r omega^2 = {F_un:.1f} kN ; M en la raiz = F x 0,508 = {F_un*0.508:.1f} kN.m ; peso eje+helice ~1,5 kN. [NV: la regla de ejes/arbotantes (Part 4) no esta en fuentes: ABS 3-2-13 Tabla 1: 'shaft brackets to boss and doubler: Full Penetration'].")
for t_, h_ in ((16, 190), (20, 190), (20, 220), (25, 140)):
    Z = t_*h_**2/6.0/1e3
    P(f"       pata de chapa 5083 {t_} x {h_} mm: Z = {Z:.0f} cm3 -> sigma = {F_un*0.508*1e3/Z:.0f} N/mm2 (adm. 0,9 syw {0.9*SYW5:.0f})")
F_35 = 35.3
P(f"       Sensibilidad: con F = 35,3 kN (carga de linea de motor que cito A3-182 para 'la cartela': es la carga de la BANCADA 20,6 kN x 1,71, NO del arbotante) M = {F_35*0.508:.1f} kN.m: pata 20 x 220 mm (Z 161 cm3) sigma = {F_35*0.508*1e3/161e3*1e3:.0f} N/mm2 (<= {0.9*SYW5:.0f}); con la perdida de pala {F_un*0.508*1e3/161e3*1e3:.0f} N/mm2")
P("       => ADOPTADO: pata unica de chapa 5083 20 x 220 mm [catalogo > 8 mm NV: pedido a A2] (cubre ambos casos) o fundida; cartela de base 400x400x12 sobre forro (V 16,8 deg) + zapata; unir a cuaderna local #3,5 (x 1,75) y a BH1; soldadura full penetration (Tabla 1).")
m_arb = 2*(0.220*0.45*0.020*RHO + 0.40*0.40*0.012*RHO*0.5 + 0.40*0.012*0.15*RHO*2)
# (d) skeg/zapata bajo cada helice [PH geometria]: punta a 0,46 m bajo LB; forro a y 1,10 ~ z 0,46: profundidad hasta z -0,50
g_ = E.geo(1.9); z_f = g_['zk'] + (g_['zc'] - g_['zk'])*1.10/g_['hc']
dep = z_f + 0.32     # v14: la punta de pala baja a z = hub 0,230 - 0,50 = -0,270 (antes -0,46 con hub -0,017); zapata hasta z -0,32
m_skeg = 2*(1.2*dep*0.010*RHO)*1.2
P(f"   (d) Zapata/skeg bajo cada helice [PH, A3]: forro en y 1,10 z {z_f:.2f} m; para proteger la punta (z -0,46) la zapata baja hasta z -0,50: profundidad {dep:.2f} m x largo 1,2 m x 10 mm (+20 % rigidizadores) = {m_skeg/2:.0f} kg c/u. [EST fuerte: sin dibujo de A3]")
m_P1b = 2*(dbl + d_VL9) + 2*bh2_ring + m_arb + m_skeg
P(f"   Masa local P1b (2 lineas): bocina+VL #8 {2*(dbl+d_VL9):.0f} + BH2 {2*bh2_ring:.0f} + arbotante {m_arb:.0f} + zapatas {m_skeg:.0f} = {m_P1b:.0f} kg  (rango bajo-alto, ver tabla de piezas)")
P("   Efecto P1b sobre escantillones: ninguno en chapa/refuerzos generales (el casco no cambia); cambian: bancadas con motor casi horizontal (calzas 0,015 m: ya incluidas), huella 2,90 m, bocina x 3,66 (v14; v13 4,416), prensaestopa z 0,77 (v14; v13 0,698): sin efecto estructural salvo posicion de los refuerzos locales.")

# ======================================================================================== 4b. TUNEL DE HELICE COMO ESTRUCTURA (v14, A4-182)
P('\n[4b] TUNEL DE HELICE v14 COMO ESTRUCTURA (ABS HSC 2013 Part 3: 3-2-2 presiones de fondo, 3-2-3 chapa, 3-2-4 refuerzos, 3-2-13 soldadura): techo, perfiles curvos, largueros, rails, doblador de boca; masa neta vs +0,161 t de C0 (A3-188)')
import c3_tunel_v14 as TUN
tun_min = TUN.calcula(R, E, NB, resA['adopt'][('fondo', 'E1')], 1.0)
tun_pul = TUN.calcula(R, E, NB, resA['adopt'][('fondo', 'E1')], 1.5)
for ln in tun_min['lines']: P(ln)
P(f"   Sensibilidad a PULSOS DE HELICE [NV; huelgo 0,04 m = 4 % D; orden de magnitud: presion de fondo x 1,5]: chapa {tun_pul['tcom']:.0f} mm, perfiles curvos {tun_pul['perfil']} ({tun_pul['kgm']:.2f} kg/m), masa 2 tuneles {tun_pul['total_kg']:.0f} kg (minimo de regla {tun_min['total_kg']:.0f} kg)")
P(f"   => ADOPTADO (propuesta): techo {tun_pul['tcom']:.0f} mm 5083-H116 + perfiles curvos {tun_pul['perfil']} cada 0,5 m (cubre la regla y los pulsos [NV]); masa neta de 2 tuneles {tun_pul['total_kg']:.0f} kg [bajo: minimo de regla {tun_min['total_kg']:.0f}; alto: x 1,15 = {1.15*tun_pul['total_kg']:.0f}] + arbotante 16 kg de A3-188 ya contado en P1b = {tun_pul['total_kg']+16:.0f} kg vs +161 kg de C0 [EST +-30 %: 113-209 kg]: {100*((tun_pul['total_kg']+16)/161-1):+.0f} %, DENTRO de la banda de A3 (el margen de C0 de 3,73 t lo absorbe).")
m_tunel = tun_pul['total_kg']; m_tunel_l = tun_min['total_kg']; m_tunel_h = 1.15*tun_pul['total_kg']

# ======================================================================================== 5. ESCOTILLA, COAMING, TAPA, IZADO (masas)
P('\n[5] ESCOTILLAS DE MOTOR (2 x 1,88 x 1,30 m; opcion B x 5,62-7,50), VIGAS DE IZADO Y CANCAMOS - masas')
Ah = 1.88*1.30
cut = -2*Ah*tcub*2.66                                                    # chapa de cubierta que desaparece
edge = 2*(2*2.0 + 2*1.30)*eh['masa_kgm']       # 2 escotillas: 2 vagras (2,0 m) + 2 cabezales (1,30 m) T200x6+80x8
t_tapa = max(E.comercial(R.t_chapa(pb, 400.0, 1300.0, 0.6*SYW5, '5083-H116', 'cubierta')[0]), 6.0)
rig_t = E.elige(lambda sa: 83.3*pb*0.40*1.30**2/sa, pb, 0.40, 1.30, R.SIG_ST['cubierta_long_otra'], t_tapa, R.w_eff(t_tapa, 400.0), False)
tapa = 2*(Ah*t_tapa*2.66 + 4*1.88*rig_t[0] + 2*1.30*rig_t[0])*1.10      # chapa + 4 rigidizadores + 2 cabezales, +10 % bridas/juntas
viga = 4*1.50*eV['masa_kgm']; canc = 4*(0.110*0.150*0.016*RHO + 0.5)
bao_cortado = -2*(3.2 - 0.9 - 1.25*0)*resA['adopt'][('bao_cen', 'E3')][0]
P(f"   Corte de cubierta ({t_tapa:.0f} mm): {cut:.0f} kg ; marco de escotilla (vagras T200x6+80x8 y cabezales): {edge:.0f} kg ; tapas ({t_tapa:.0f} mm + {rig_t[1]['nom']} c/0,40) {tapa:.0f} kg ; baos centrales cortados (2 x BU #12/#14, tramo central 3,2 -> 0,9 m): {bao_cortado:.0f} kg")
P(f"   Vigas de izado 4 x 1,50 m {VIGA} ({eV['masa_kgm']:.1f} kg/m) = {viga:.0f} kg ; cancamos 4 x ~{canc/4:.1f} kg = {canc:.0f} kg (equipo desmontable de a bordo: se cuenta en peso estructural/accesorios, NO en la rosca del casco si se estiba como equipo)")
m_esc = cut + edge + tapa + bao_cortado
m_izado = viga + canc

# ======================================================================================== 6. BH3, primarios verticales (A3-184 obs. final)
P('\n[6] BH3 (#20, x 10,0): CHAPA, REFUERZOS, TRABE Y RIGIDIZADORES PRIMARIOS VERTICALES (y +-0,65 y +-1,55) - pedido A3')
g3 = E.geo(10.0); zb, zd = g3['zk'], g3['zd']; H3 = zd - zb
BH = {o['clase'] + '|' + o['zona']: o for o in resA['bh']}
trb = BH['mamparo estanco trabe|BH3']; tc3 = BH['mamparo estanco chapa|BH3']['adopt']
z_tr = zb + 0.59*H3
l_tr_old, l_tr_new = 1.5, 1.30
SMtr_new = 83.3*trb['p']*(trb['s_mm']/1000)*l_tr_new**2/trb['sigma_a']
P(f"   Trabe horizontal z {z_tr:.2f}: con apoyos solo en costados (l 1,50 m): req {trb['req']:.1f} <= {trb['prov']:.1f} cm3 (margen {(trb['prov']/trb['req']-1)*100:+.1f} %, {trb['adopt']}); con primarios verticales cada <= 1,30 m: req {SMtr_new:.1f} cm3 -> margen {(trb['prov']/SMtr_new-1)*100:+.0f} %")
# primario vertical: l = H3 (sin trabe como apoyo; la trabe se apoya EN ellos), s = separacion entre primarios 1,3 m (0,65-+0,65), p centro (ABS 9.3: al centro del area)
s_pr, l_pr = 1.30, H3
p_pr = R.p_estanco(zb + H3/2.0, zd)
pf_pr = Tprof('T140x5+50x5'); t_bh = tc3
SM_req_pr = 83.3*p_pr*s_pr*l_pr**2/(R.SIG_ST['mamparo_estanco']*SYW5)
w_pr = R.w_eff(t_bh, s_pr*1000, True, l_pr*1000)
cands = [Tprof(n) for n in ('T140x5+50x5', 'T160x6+60x6', 'T180x6+70x8', 'T200x6+70x8')]
sel = None
for pf in cands:
    e = R.seccion(pf, t_bh, w_pr); smp = min(e['SM_ala'], e['SM_chapa']); Ar = e['A_cm2']
    # axial: reaccion de las vagras de cubierta (y +-1,6 ~ primario y +-1,55) + flexion
    Pax = R_bh3 if abs(1.55 - 1.6) < 0.1 else 0.0
    s_ax = Pax*1e3/(Ar*1e2); s_bd = 1000*(83.3*p_pr*s_pr*l_pr**2/83.3*0 + p_pr*s_pr*l_pr**2/12.0)/smp     # flexion M = q l^2/12 (extremos con cartela)
    scr = math.pi**2*R.E_AL*e['I_cm4']*1e4/((e['A_cm2']*1e2)*(0.7*l_pr*1000)**2)      # Euler, K 0,7 (extremos con cartela)
    inter = s_ax/ (0.6*SYW5) + s_bd/(R.SIG_ST['mamparo_estanco']*SYW5)
    ok = smp >= SM_req_pr and inter <= 1.0 and scr >= 1.2*s_ax
    P(f"   primario vertical {pf['nom']:13s}: SM {smp:5.1f} (req {SM_req_pr:.1f}); A {Ar:.1f} cm2; axial {Pax:.0f} kN -> sigma_ax {s_ax:.0f}; flexion {s_bd:.0f}; interaccion {inter:.2f}; Euler {scr:.0f} >= 1,2 sigma_ax -> {'CUMPLE' if ok else 'NO'}")
    if ok and sel is None: sel = (pf, smp, e)
PR = sel[0]['nom']; PR_kgm = sel[2]['masa_kgm']
sel_i = None
for pf in cands:
    e = R.seccion(pf, t_bh, w_pr); smp = min(e['SM_ala'], e['SM_chapa'])
    if smp >= SM_req_pr and sel_i is None: sel_i = (pf, smp, e)
PRi = sel_i[0]['nom']; PRi_kgm = sel_i[2]['masa_kgm']
e_ = sel[2]; pfx = sel[0]
P(f"   Verificacion local del primario exterior {PR}: hw/tw {(pfx['H']-pfx['tf'])/pfx['tw']:.1f} <= {R.esbeltez_alma('5083-H116', False):.1f} ; ala {((pfx['bf']-pfx['tw'])/2)/pfx['tf']:.1f} <= {R.lim_proporciones('ala','5083-H116',R.SIG_ST['mamparo_estanco']*SYW5):.1f} ; corte tw_req {R.t_alma_corte(p_pr, s_pr, l_pr, pfx['H']-pfx['tf'], 0.5*SYW5/math.sqrt(3)):.2f} <= {pfx['tw']} mm")
m_prim = 2*H3*PR_kgm + 2*H3*PRi_kgm
P(f"   => Primarios verticales de BH3 (y igual BH2): 2 exteriores y +-1,55 (reciben la vagra de cubierta y +-1,6 y la bancada LF5) {PR} + 2 interiores y +-0,65 (solo flexion) {PRi}, {H3:.2f} m c/u: {m_prim:.0f} kg por mamparo; BH2 igual (prensaestopa y 4 vagras de bancada). Total 2 mamparos: {2*m_prim:.0f} kg")
m_prim2 = 2*m_prim
wcsv('c3_cierre_BH3.csv', ['miembro', 'p_kPa', 's_mm', 'l_mm', 'requerido', 'adoptado', 'margen'], [
  ['chapa (3-2-3/1.3; 0,012 s rige)', f"{BH['mamparo estanco chapa|BH3']['p']:.1f}", 400, 1000, '4.80 mm', f"{tc3:.0f} mm", f"{(tc3/4.8-1)*100:+.0f} %"],
  ['refuerzo vertical inferior (z zb-trabe)', f"{BH['mamparo estanco refuerzo inferior|BH3']['p']:.1f}", 400, f"{BH['mamparo estanco refuerzo inferior|BH3']['l_mm']:.0f}", f"{BH['mamparo estanco refuerzo inferior|BH3']['req']:.1f} cm3", 'L60x40x4', f"{(BH['mamparo estanco refuerzo inferior|BH3']['prov']/BH['mamparo estanco refuerzo inferior|BH3']['req']-1)*100:+.0f} %"],
  ['refuerzo vertical superior (trabe-cubierta)', f"{BH['mamparo estanco refuerzo superior|BH3']['p']:.1f}", 400, f"{BH['mamparo estanco refuerzo superior|BH3']['l_mm']:.0f}", f"{BH['mamparo estanco refuerzo superior|BH3']['req']:.1f} cm3", 'FB30x5', f"{(BH['mamparo estanco refuerzo superior|BH3']['prov']/BH['mamparo estanco refuerzo superior|BH3']['req']-1)*100:+.0f} %"],
  ['trabe horizontal (l 1,50: sin primarios)', f"{trb['p']:.1f}", f"{trb['s_mm']:.0f}", 1500, f"{trb['req']:.1f} cm3", trb['adopt'], f"{(trb['prov']/trb['req']-1)*100:+.1f} %"],
  ['trabe horizontal (l 1,30: con primarios)', f"{trb['p']:.1f}", f"{trb['s_mm']:.0f}", 1300, f"{SMtr_new:.1f} cm3", trb['adopt'], f"{(trb['prov']/SMtr_new-1)*100:+.0f} %"],
  ['primario vertical exterior y +-1,55 (axial+flexion)', f"{p_pr:.1f}", 1300, f"{l_pr*1000:.0f}", f"SM {SM_req_pr:.1f} cm3; interaccion <= 1", PR, f"{(sel[1]/SM_req_pr-1)*100:+.0f} %"],
  ['primario vertical interior y +-0,65 (flexion)', f"{p_pr:.1f}", 1300, f"{l_pr*1000:.0f}", f"SM {SM_req_pr:.1f} cm3", PRi, f"{(sel_i[1]/SM_req_pr-1)*100:+.0f} %"]])
# ======================================================================================== 7. SOLDADURA: tamanos (regla) y metal depositado
P('\n[7] SOLDADURA (3-2-13 p.182-185): tamano de filete w = tp C (s/l) + 1,5 mm (1.5); continuo s/l = 1; w >= max(0,3 tp; 3,5 mm); garganta >= 0,7 w; delgados <= 6,5 mm: 1.7 (W = tp C s/l + 2,0(1,25 - l/s), Wmin 3,5) NO se usa (conservador: 1.5)')
def w_req(tp, C, sl=1.0, thin=False):
    w = tp*C*sl + 1.5
    return max(w, 0.3*tp, 3.5)
def redond(w): return math.ceil(w*2 - 1e-9)/2.0
adopt = resA['adopt']
tp_f = {z[0]: adopt[('fondo', z[0])] for z in E.ZONAS}
def tw_(k, z): return adopt[(k, z)][1]['tw']          # espesor de alma del perfil adoptado (v14.1: los perfiles cambian con n_cg)
TPQ = [q for q in resA['tq'] if q['clase'] == 'tanque chapa paredes'][0]['adopt']        # espesor de pared de tanque adoptado
tp_U4 = min(tw_('fl', 'E3'), tp_f['E3']); tp_U6 = min(tw_('vg', 'E3'), tp_f['E3']); tp_U7 = min(tw_('fl', 'E3'), tw_('vg', 'E3'))
tp_U5 = max(min(tw_('fl', z), tp_f[z]) for z in ('E1', 'E2', 'E5a', 'E5b', 'E6'))
tp_U3 = max(min(tw_('lf', z), tp_f[z]) for z in ('E1', 'E2')) if True else 6
J = []   # (id, union, miembros, tp, C, DC, nota/regla)
def J_(i, un, mi, tp, C, dc, ref, nota='', adop='doble continuo (DC)'):
    w = redond(w_req(tp, C)); J.append(dict(id=i, union=un, miembros=mi, tp=tp, C=C, DC=dc, w=w, a=round(0.7*w, 2), ref=ref, nota=nota, adop=adop))
J_('U1', 'refuerzo longitudinal de fondo a forro, proa L/4 (x >= 14,2; V 21 kn <= 25)', 'T/L/FB 4 mm a forro 7 mm', 4, 0.18, True, '3-2-13/Tabla 1 Longitudinals to Shell, bottom & side fwd L/4 V<=25: 0.18 DC', 'DC en todo el largo (zona de slamming)')
J_('U2', 'refuerzo longitudinal a forro, resto del casco (elsewhere): fondo y costado', 'T/L/FB 4 mm a forro 6-7 mm', 4, 0.14, False, '3-2-13/Tabla 1 Longitudinals to Shell elsewhere: 0.14 (intermitente permitido por la tabla)', 'se adopta DC: la presion de slamming de fondo es la misma en toda la eslora (v14.1: presion de slamming de fondo) y 1.3.3 exige DC en los extremos y en cada transversal (longitud = altura del longitudinal)')
J_('U3', 'refuerzo longitudinal a forro en zona de helices/arbotante (x <= 2,5)', 'FB60x6 / T a forro 6 mm', 6, 0.25, True, '3-2-13/Tabla 1 Longitudinals to Shell, in way of propellers and shaft struts: 0.25 DC', '')
J_('U4', 'varenga (piso) a forro, sala de maquinas (E3)', f"varenga {tw_('fl','E3')} mm a forro {tp_f['E3']:.0f} mm", tp_U4, 0.20, False, '3-2-13/Tabla 1 Floors... to Shell, In machinery space: 0.20', 'DC adoptado (continuo) por slamming y bancada')
J_('U5', 'varenga a forro, proa L/4 y zona de helices', f'varenga (alma max {tp_U5} mm) a forro {min(tp_f.values()):.0f}-{max(tp_f.values()):.0f} mm', tp_U5, 0.25, True, '3-2-13/Tabla 1 Floors... to Shell: at bottom fwd L/4 0.18 DC / in way of propellers 0.25 DC', 'se usa 0.25 DC (cota)')
J_('U6', 'vagra de fondo (LF2, LF5, quillote) a forro, resto', f"vagra {tw_('vg','E3')} mm a forro {tp_f['E3']:.0f} mm", tp_U6, 0.16, False, '3-2-13/Tabla 1 Floors/Bottom Long. Girders to Shell, elsewhere: 0.16', 'DC adoptado')
J_('U7', 'varenga a vagra de fondo y vagra a mamparo/bulcarcama (bottom girders)', f"varenga {tw_('fl','E3')} mm a vagra {tw_('vg','E3')} mm", tp_U7, 0.30, True, '3-2-13/Tabla 1 Floors and Bottom Transv. to Bottom Girders 0.30 DC; Girders to Bulkheads and Deep Transv. 0.30 DC', '')
J_('U8', 'bancada (vagra de bancada) a forro y a ala (engine foundations to plating and face bar)', 'alma 8 mm (adoptada) a forro 8 mm / a ala 10 mm', 8, 0.50, True, '3-2-13/Tabla 1 Engine Foundations to Plating and Face Bar: 0.50 DC', 'cordon DC en TODA la longitud')
J_('U9', 'extremos de miembros (end attachments): cuaderna a vagra/BU, cartelas, collares', 'miembro 4-6 mm', 5, 0.50, True, '3-2-13/Tabla 1 End Attachments 0.50 DC; 1.11.2 longitud >= profundidad del miembro y >= 0,125 luz o 100 mm', 'collar: soldadura continua en todo el contorno')
J_('U10', 'cuaderna de costado a forro, proa L/4 / resto', 'T 4-5 mm a forro 8 mm / 7 mm', 5, 0.18, True, '3-2-13/Tabla 1 Longitudinals to Shell (incl. frames on transversely framed craft): fwd L/4 V<=25 0.18 DC; elsewhere 0.14', 'resto: 0.14 -> w 3,5 igual')
J_('U11', 'baos y longitudinales de cubierta a cubierta (interior, fuera de tanque)', 'bao 4-6 mm a cubierta 6 mm', 5, 0.14, False, '3-2-13/Tabla 1 Beams, Longitudinals and Stiffeners to Deck: 0.14; 1.5 s/l; 1.9 l >= 65 mm (tp < 7), no soldado <= 32 tp; tp < 7 mm: ESCALONADO; 1.3.3 par enfrentado en cada transversal', 'unico caso con intermitente: l 65 / paso s 130 mm (s/l = 2): w = 5 x 0,14 x 2 + 1,5 = 2,9 -> 3,5 mm (minimo); DC en extremos y cruces', adop='intermitente escalonado l 65 - s 130 (s/l 2), DC en extremos y en cada transversal')
J_('U12', 'vagra de cubierta / bao central / vagra de escotilla a cubierta', 'alma 6 mm a cubierta 6 mm', 6, 0.16, False, '3-2-13/Tabla 1 Side, Deck and Bulkhead Girders... To Deck and Bulkheads Clear of Tanks 0.16 (en tanque 0.18 DC)', 'DC adoptado')
J_('U13', 'refuerzo de mamparo estanco (BH1-BH5) a la chapa del mamparo', 'L60x40x4 / T a chapa 5 mm', 4, 0.14, False, '3-2-13/Tabla 1 Beams, Longitudinals and Stiffeners To Watertight Bulkheads 0.14; extremos DC 1.11.2', 'extremos DC en longitud >= altura del miembro')
J_('U14', 'mamparo estanco / perimetro al forro y a cubierta (BH1-BH5)', 'chapa 5 mm a forro 7 mm', 5, 0.38, True, '3-2-13/Tabla 1 Bulkheads: Watertight, weathertight or exposed 0.38 DC', 'DC perimetral; prueba 3-7-1 item 11a')
J_('U15', 'tanque integral: pared al forro/cubierta/mamparos', f'pared {TPQ:.0f} mm a forro {tp_f["E1"]:.0f}-{tp_f["E2"]:.0f} mm', TPQ, 0.40, True, '3-2-13/Tabla 1 Bulkheads and Tank Boundaries: Tank 0.40 DC', 'prueba hidrostatica 3-7-1')
J_('U16', 'refuerzo de pared de tanque / mamparo de tanque', 'T80x4 a pared 6 mm', 4, 0.14, False, '3-2-13/Tabla 1 Beams... To Tank Boundaries and House Fronts 0.14', 'DC adoptado por estanqueidad')
J_('U17', 'cubierta-costado (periferia de cubierta, trancanil)', 'cubierta 6 mm a costado 7-8 mm / barra de trancanil', 6, 0.38, True, '3-2-13/Tabla 1 Deck Peripheries: weathertight / strength deck 0.38 DC', 'junta a tope con barra de trancanil (FB/extrusion) o filete DC con barra; DC')
J_('U18', 'casilla a cubierta (paredes) y coamings/marco de escotilla a cubierta', 'pared 5 mm a cubierta 6 mm', 5, 0.38, True, '3-2-13/Tabla 1 Deck Peripheries weathertight 0.38 DC', 'frentes de casilla: refuerzos 0.14 con DC en extremos (1.11.2)')
J_('U19', 'cartela/doblador de bocina y prensaestopa (anillos BH2)', 'doblador 8-10 mm a forro 6-7 mm / BH2 5 mm', 5, 0.38, True, '3-2-13/Tabla 1 (in way of propellers and shaft struts 0.25 DC; BH watertight 0.38 DC)', 'contorno continuo; soldaduras de tapon/ranura solo con aprobacion (1.11.5)')
J_('U20', 'cancamo de izado a viga desmontable / viga de izado', 'orejeta 2x8 mm a ala 10 mm', 8, 0.50, True, '[no tratado por la regla]: 3-2-13/Tabla 1 End Attachments 0.50 DC como cota; verificado por tension en [1]', 'w >= 8 mm (calculado en [1])')
for j in J:
    pass
# soldaduras sin tabla de la regla: juntas a tope, esquina de pantoque, roda, arbotante
SIN_TABLA = [
 ('U21', 'chapa-chapa a tope (forro, cubierta, mamparos): juntas longitudinales y transversales', 'penetracion completa, ranura en V (t <= 6: V 60-70 deg, talon 1-2 mm, abertura <= 2 mm; t 7-10: V + resane de raiz o doble V)', 'Part 3 no da dimensiones de ranura (solo filetes): AWS D3.7 / ISO 9692-3 [NV, F59]; abertura > 1,0 mm entre piezas de filete: ver 1.1.2'),
 ('U22', 'pantoque (chine): union fondo-costado', 'barra de pantoque extruida (6082-T6 o 5083) con dos juntas a tope de penetracion completa, o chapa plegada (pantoque redondeado: sin junta)', 'La regla no tabula; 3-2-13/5 permite alternativas aprobadas; en slamming: penetracion completa + ensayo (3-7-1)'),
 ('U23', 'espejo (transom) a fondo y costados; roda a forro', 'penetracion completa (a tope) con refuerzo; roda: barra de espesor 0,625 L + 6,35 mm (3-2-7/5.1) soldada a tope', 'idem [NV dimensiones de ranura]'),
 ('U24', 'arbotante (pata unica) a boss y doblador; zapata/skeg a forro', 'Full Penetration (3-2-13/Tabla 1 Shaft brackets to boss and doubler)', 'regla'),
]
wcsv('c3_cuaderno_uniones.csv', ['id', 'union', 'miembros_tp_mm', 'tp_mm', 'C', 'permitido_por_tabla', 'soldadura_adoptada', 'w_pierna_mm', 'a_garganta_mm', 'simbolo_regla_(3-2-13_Fig1)', 'simbolo_ISO2553', 'ref_regla', 'nota'],
     [[j['id'], j['union'], j['miembros'], j['tp'], j['C'], 'DC' if j['DC'] else 'DC o intermitente', j['adop'], f"{j['w']:.1f}", f"{j['a']:.2f}", f"w {j['w']:.1f} (t = {j['a']:.2f}), ambos lados, {'DC' if 'DC' in j['adop'][:20] or 'continuo' in j['adop'][:20] else 'intermitente escalonado'}", f"z{j['w']:.1f} (a{j['a']:.1f}) ambos lados, {'continuo' if 'doble continuo' in j['adop'] else 'Z 65 - (130), alternado'}", j['ref'], j['nota']] for j in J] +
     [[i, u, d, '', '', 'FP', 'penetracion completa', '', '', 'full penetration', 'V (ISO 9692-3) / doble V', ref, '' ] for (i, u, d, ref) in [(a, b, c, d_) for (a, b, c, d_) in SIN_TABLA]])
P(f"   {'id':4s} {'union':92s} tp   C    DC   w_req  w_adopt  a")
for j in J:
    P(f"   {j['id']:4s} {j['union'][:92]:92s} {j['tp']:3.0f} {j['C']:5.2f} {'DC ' if j['DC'] else 'int'} {w_req(j['tp'], j['C']):5.2f}  {j['w']:5.1f}  {j['a']:4.2f}")
P("   (1.1.2: abertura entre piezas > 1,0 mm y <= 5 mm: aumentar w en (abertura - 2,0 mm); > 5 mm: reparacion aprobada; 1.1.3: precalentamiento/bajo hidrogeno no aplican en Al; rellenar crateres por retroceso; 1.3.3: longitudinales a forro con DC en extremos y en cada transversal, longitud = altura del longitudinal; en cubierta: par de filetes enfrentados en el transversal.)")
# metal depositado: longitudes
def longitudes():
    L_ = {'long': 0.0, 'vag': 0.0, 'frames': 0.0, 'baos': 0.0}
    nint = 0; nfr = 0
    for z in E.ZONAS:
        nom, x0, x1, sf = z
        ord_lf = sum(E.solape(a, b, x0, x1)*2 for (i, (a, b), y) in E.LF if i not in ('LF2', 'LF5')); vagl = sum(E.solape(a, b, x0, x1)*2 for (i, (a, b), y) in E.LF if i in ('LF2', 'LF5')) + E.solape(0.0, 18.0, x0, x1)
        ls_ = sum(E.solape(a, b, x0, x1)*2 for (i, (a, b)) in E.LS); lc_ = sum(E.solape(a, b, x0, x1)*2 for (i, (a, b), y) in E.LC)
        if nom == 'E6': ord_lf = ls_ = lc_ = vagl = 0.0
        L_['long'] += ord_lf + ls_ + lc_; L_['vag'] += vagl
        nlf = sum(1 for (i, (a, b), y) in E.LF if a <= 0.5*(x0+x1) <= b)*2; nls = 6; nlc = sum(1 for (i, (a, b), y) in E.LC if a <= 0.5*(x0+x1) <= b)*2
        for (x, tp) in E.FR:
            if not (x0 <= x < x1 or (nom == 'E6' and x0 <= x <= x1)) or 'mamparo' in tp: continue
            g = E.geo(x); nfr += 1; L_['frames'] += 2*g['slB'] + 2*g['slS']; L_['baos'] += 2*g['hd']
            if nom != 'E6': nint += nlf + nls + nlc
    return L_, nint, nfr
Ls, nint, nfr = longitudes()
L_bh = sum(a/0.40 for (_, _, a) in E.BHS) + 21.83/0.40 + 60.0/0.40                       # refuerzos de mamparos, tanque y casilla (s 0,40)
L_per = sum(2*(2*E.geo(x)['hd'] + E.geo(x)['slB']*2 + E.geo(x)['slS']*2) for (_, x, _) in E.BHS)   # perimetro de mamparos (aprox.)
L_fil_st = Ls['long'] + Ls['vag'] + Ls['frames'] + Ls['baos'] + L_bh + L_per/2.0      # m de linea de union filete
w_prom = 4.0                                                                     # mm (3,5-4,5 segun tabla U1-U20)
A_fil = 0.5*w_prom**2*1.15                                                       # mm2 con 15 % de convexidad [EST]
L_fil = 2.0*L_fil_st                                                             # ambos lados
m_fil = L_fil*A_fil*1e-6*RHO
Aplat = 82.5 + 76.0 + 108.1 + 9.87 + sum(a for (_, _, a) in E.BHS) + 21.83
L_butt = Aplat*(1/2.0 + 1/8.0)                                                   # m de junta a tope: chapas 2,0 m de ancho x 8 m [F58: hasta 12 m]
A_butt = 1.3*(0.5*(6.5**2)*math.tan(math.radians(32.5))*2 + 6.5*2.0)             # mm2 V 65 deg t 6,5 + 20 % sobreaspecto [EST]
m_butt = L_butt*A_butt*1e-6*RHO
m_sold = m_fil + m_butt
P(f"   Metal depositado [EST con base fisica]: lineas de filete (un lado) {L_fil_st:.0f} m (long. {Ls['long']:.0f} + vagras {Ls['vag']:.0f} + cuadernas {Ls['frames']:.0f} + baos {Ls['baos']:.0f} + refuerzos BH/tanque/casilla {L_bh:.0f} + perimetros BH {L_per/2:.0f}) x 2 lados x A {A_fil:.1f} mm2 (w {w_prom} mm, +15 % convexidad) = {m_fil:.0f} kg ; juntas a tope {L_butt:.0f} m x A {A_butt:.0f} mm2 = {m_butt:.0f} kg ; TOTAL {m_sold:.0f} kg (modelo previo [EST] 70 kg)")
# collares
n_collar = nint
m_collar = n_collar*(0.10*0.10*0.006*RHO)
P(f"   Collares (3-2-6 / 3-1-2 Tabla 3B: abertura de longitudinal en cuaderna): {nint} cruces longitudinal-cuaderna x collar 100x100x6 mm = {m_collar:.0f} kg ; frames contados {nfr}")

# ======================================================================================== 8. SENSIBILIDAD a n_cg
P('\n[8] SENSIBILIDAD A n_cg (v14.1, A4-185).  Base: servicio de la regla (3-2-2/Tabla 1)')
_nmin = R.ncg_limites(modo='minimo')[0]; _nc = R.ncg_limites(modo='costero')[0]; _nl12 = R.ncg_limites(modo='fluvial_L12')[0]; _nf05 = R.ncg_formula(0.5)
P(f"   Regla (3-2-2/1.1 p.58) para el diseno temprano: n_cg = N2 (12 h1/3/Bw + 1) tau (50 - beta_cg) Vm^2 Bw^2 / Delta [REC], con h1/3 de la Tabla 1 (alta velocidad 4 m; Coastal 2,5 m; Riverine 0,5 m; nota 1: no menor que L/12 = {R.LR/12:.2f} m), tau >= 4 deg, beta_cg {R.IN['beta_cg']} deg, Vm {R.IN['V_m']} kn, Bw {R.IN['Bw']} m, Delta {R.IN['Delta_t']*1000:.0f} kg; limites: n_cg >= {_nmin:.3f} g (L {R.LR:.2f} m < 24 m) y <= {NT:.3f} g (1,39 + 0,256 Vm/sqrt(L)).")
P(f"   Formula: Riverine h 0,5 m -> {_nf05:.2f} g (< minimo: rige {_nmin:.3f} g = v14); Riverine con nota 1 (h = L/12 = {R.LR/12:.2f} m) -> {_nl12:.2f} g; COASTAL h 2,5 m -> {_nc:.3f} g; alta velocidad h 4 m -> {R.ncg_formula(4.0):.2f} g > tope -> {NT:.2f} g.")
P(f"   => A4-185 (propuesta; v14 usaba el minimo 1,424 g, valido solo para servicio Riverine): n_cg BASE = {NB:.3f} g = servicio COSTERO (Coastal, h1/3 2,5 m): la lancha de practico opera en el mar abierto proximo a la boya de practico (Bahia Blanca, Rio de la Plata). El texto de la regla NO permite justificar un valor menor: la nota 1 de la Tabla 1 impone h1/3 >= L/12 aun para Riverine (1,71 g). Savitsky-Brown 0,96 g [REF, A4-147, fuera de rango] y RMS x pico 0,55-1,0 g [REF] quedan como orden de magnitud: la formula de la regla es la que gobierna. Peso Delta: la carga plena es la que rige (n_cg ~ 1/Delta, pero p ~ Delta (1 + n_cg) crece con Delta).")
sens = []
for lab, n in (('v14 minimo regla (Riverine) 1,42 g', _nmin), ('Riverine con L/12 (1,71 g)', _nl12), ('2,00 g', 2.0), ('COSTERO h 2,5 m (BASE v14.1)', _nc), ('tope regla (alta velocidad)', NT)):
    r = E.total(n, 'uno')
    d = {k: r['adopt'][(k, z)] for k in ('fondo',) for z in ('E3',)}
    sens.append((lab, n, r))
P(f"   {'caso':22s} {'n_cg':>5s} {'p fondo':>8s}  fondo E1/E3/E5b/E6 [mm]   costado E3/E4/E5a  cubierta  baos central E3   varenga E3   casco modelado [t]   delta vs base [t]")
mb0 = sens[0][2]['casco_kg']   # referencia: v14 (n_cg 1,424)
for lab, n, r in sens:
    a = r['adopt']
    P(f"   {lab:22s} {n:5.2f} {R.p_fondo_slam(n):8.1f}  {a[('fondo','E1')]:.0f}/{a[('fondo','E3')]:.0f}/{a[('fondo','E5b')]:.0f}/{a[('fondo','E6')]:.0f}            {a[('costado','E3')]:.0f}/{a[('costado','E4')]:.0f}/{a[('costado','E5a')]:.0f}        {a[('cubierta','E3')]:.0f}   {a[('bao_cen','E3')][1]['nom']:14s}  {a[('fl','E3')][1]['nom']:14s}  {r['casco_kg']/1000:6.2f}   {(r['casco_kg']-mb0)/1000:+.2f}")
wcsv('c3_sensibilidad_ncg.csv', ['caso', 'n_cg', 'p_fondo_kPa', 'fondo_E1', 'fondo_E3', 'fondo_E5b', 'fondo_E6', 'costado_E3', 'costado_E4', 'costado_E5a', 'cubierta_E3', 'varenga_E3', 'casco_modelado_t', 'delta_t'],
     [[lab, f'{n:.3f}', f'{R.p_fondo_slam(n):.1f}'] + [f"{r['adopt'][(c, z)]:.0f}" for (c, z) in (('fondo', 'E1'), ('fondo', 'E3'), ('fondo', 'E5b'), ('fondo', 'E6'), ('costado', 'E3'), ('costado', 'E4'), ('costado', 'E5a'), ('cubierta', 'E3'))] + [r['adopt'][('fl', 'E3')][1]['nom'], f"{r['casco_kg']/1000:.3f}", f"{(r['casco_kg']-mb0)/1000:+.3f}"] for lab, n, r in sens])

# ======================================================================================== 9. PESO ESTRUCTURAL REAL
P(f'\n[9] PESO ESTRUCTURAL REAL (escenario A: n_cg base {NCGs(NB)} g, FD = FV = 1,0) = modelo por zonas SIN reserva/porcentajes + piezas no modeladas CALCULADAS')
comp = dict(resA['comp'])
base_modelo = sum(v for k, v in comp.items() if k not in ('bancadas_reserva_C38', 'accesorios_4pct', 'soldadura', 'arbotante_local'))
P(f"   Modelo por zonas (planchaje, longitudinales, cuadernas, baos 3,2 m, mamparos, tanque, espejo, cartelas, roda, barra de pantoque, trancanil, sin reserva de bancadas, sin 4 % de accesorios, sin soldadura [EST 70 kg], sin arbotante_local [EST 8 kg]) = {base_modelo:.0f} kg")
P(f"   (Reconciliacion con la estimacion independiente de A3-184: A3 {8.00:.2f} t = (chapa+long.+cuadernas+vagras+mamparos+espejo+tanques 7,45 t) x 1,04 + 0,25 t; A4-155 {8.624:.3f} t = nucleo 7,36 t + cartelas 0,340 + barra de pantoque 0,148 + trancanil 0,101 + roda 0,030 + arbotante 0,008 + soldadura 0,070 + reserva 0,250 + 4 % 0,322.  El NUCLEO coincide (A4 7,36 vs A3 7,45 t: -1,3 %); la diferencia de 0,62 t son piezas que A3 no cuenta (cartelas, barra de pantoque, trancanil, roda, soldadura = 0,70 t) y que ya estaban en A4-155.)")
items = [
 # nombre, central, bajo, alto, base fisica
 ('Bancadas D16 MH (alma 8 + ala 100x10, cartelas, asientos) menos vagras ya contadas y menos reserva 0,25 t', D_banc, D_banc_l, D_banc_h, '[3] geometria A3 (alturas), cargas real C2; bajo = minimo de la regla'),
 ('Vagras de cubierta y +-1,6 (netas de LC4)', m_vag, m_vag*0.6, m_vag*1.15, '[2] 3-2-4/1.3, sin credito de costados de casilla; bajo = con p interior 8,0 kPa'),
 ('Escotillas de motor 2x: marco + tapas - corte de cubierta - baos cortados', m_esc, m_esc*0.8, m_esc*1.25, '[5] 3-2-3/3-2-4'),
 ('Vigas de izado (4) + cancamos (4)', m_izado, m_izado*0.9, m_izado*1.2, f"[1] SM_req {1000*M/(0.75*SYW5):.0f} cm3 (doble T), n_cg {NB:.2f} g"),
 ('Primarios verticales BH2 y BH3 (4 c/u)', m_prim2, m_prim2*0.8, m_prim2*1.3, '[6]'),
 ('Apoyo de ejes P1b: bocina + VL #8, anillos BH2, arbotante (2), zapatas (2)', m_P1b, 0.5*m_P1b, 1.5*m_P1b, '[4] [EST/PH]'),
 ('Tuneles de helice v14 (techo, perfiles curvos, largueros, rails, doblador de boca, limera, BH1) netos del fondo quitado, sin arbotante', m_tunel, m_tunel_l, m_tunel_h, '[4b] 3-2-2/3-2-3/3-2-4/3-2-13; geometria A3 c0_v14'),
 ('Soldadura: metal depositado (filetes + juntas a tope)', m_sold, 0.8*m_sold, 1.4*m_sold, '[7] 3-2-13 tamanos'),
 ('Collares y refuerzos de aberturas (cruces long.-cuaderna)', m_collar, 0.8*m_collar, 1.5*m_collar, '[7] 3-2-6'),
]
tot_c = base_modelo + sum(i[1] for i in items); tot_l = base_modelo + sum(i[2] for i in items); tot_h = base_modelo + sum(i[3] for i in items)
P(f"   {'pieza no modelada / ajuste':100s} {'central':>8s} {'bajo':>8s} {'alto':>8s} [kg]")
for nm, c, l_, h_, b in items: P(f"   {nm:100s} {c:8.0f} {l_:8.0f} {h_:8.0f}   {b}")
P(f"   {'CASCO ESTRUCTURAL REAL (n_cg '+NCGs(NB)+' g)':100s} {tot_c:8.0f} {tot_l:8.0f} {tot_h:8.0f}  -> {tot_c/1000:.2f} t  [{tot_l/1000:.2f} ... {tot_h/1000:.2f}] t")
# casilla
cas = resA['casilla_kg']; frac = (m_sold + m_collar)/base_modelo
cas_tot = cas*(1.0 + frac)
P(f"   CASILLA (paredes+techo 60 m2 [PH A3], Tabla 4 interpolada [NV], 5-6 mm): modelo {cas:.0f} kg + soldadura/collares ({frac*100:.1f} % como el casco) = {cas_tot:.0f} kg")
P(f"   TOTAL casco + casilla = {(tot_c + cas_tot)/1000:.2f} t [{(tot_l + cas_tot)/1000:.2f} ... {(tot_h + cas_tot)/1000:.2f}] t ; banda C0 10,9-14,3 t (12,5 t, [EST/NV] ISO 12215-5 / A3): casco solo {'DENTRO' if tot_c/1000 >= 10.9 else 'BAJO'} la banda (-{10.9 - tot_c/1000:.1f} t del limite inferior)")
# techo n_cg
rC = E.total(NT, 'uno'); dC = (rC['casco_kg'] - resA['casco_kg'])
P(f"   Con n_cg tope ({NT:.2f} g): + {dC:.0f} kg de modelo (planchaje/refuerzos) -> casco real {(tot_c + dC)/1000:.2f} t (banda 10,9-14,3: sigue BAJO)")
P(f"   Lectura: el casco estructural REAL por regla ({tot_c/1000:.1f} t) queda ~{(12.5 - tot_c/1000):.1f} t bajo los 12,5 t de C0 (-{(1 - tot_c/1000/12.5)*100:.0f} %). La banda de C0 es [EST/NV] (sin regla); NO se rellena con peso: se registra el peso real + margenes con base fisica (arriba). La diferencia (de ~{(10.9 - tot_h/1000):.1f} a {(12.5 - tot_c/1000):.1f} t) debe ser absorbida por el control de pesos de C0 v14 (A3): equipos no modelados NO estructurales (piso/cielorraso de casilla, aislacion, tuberias, defensas, cabrestante) estan fuera de este valor.")
wcsv('c3_cierre_pesos.csv', ['pieza', 'central_kg', 'bajo_kg', 'alto_kg', 'base'], [['MODELO POR ZONAS (sin reserva/porcentajes)', f'{base_modelo:.0f}', f'{base_modelo:.0f}', f'{base_modelo:.0f}', f'c3_abs_escantillones.py escenario A (n_cg {NB:.3f}; FD=FV=1)']] + [[n, f'{c:.0f}', f'{l_:.0f}', f'{h_:.0f}', b] for n, c, l_, h_, b in items] +
     [['CASCO ESTRUCTURAL REAL', f'{tot_c:.0f}', f'{tot_l:.0f}', f'{tot_h:.0f}', ''], ['CASILLA', f'{cas_tot:.0f}', f'{cas_tot:.0f}', f'{cas_tot:.0f}', 'modelo + soldadura/collares'], ['CASCO + CASILLA', f'{tot_c+cas_tot:.0f}', f'{tot_l+cas_tot:.0f}', f'{tot_h+cas_tot:.0f}', 'banda C0 10,9-14,3 t']])

# ======================================================================================== 10. CENTROS (LCG/KG) aproximados de la estructura
P('\n[10] CENTROS del casco estructural [EST: por zona, no por pieza]')
mz = []
for z in E.ZONAS:
    nom, x0, x1, sf = z; ab, asd, ac = E.areas_zona(z)
    t = (adopt[('fondo', nom)]*ab + adopt[('costado', nom)]*asd + adopt[('cubierta', nom)]*ac)*2.66
    g = E.geo(0.5*(x0 + x1)); zc_ = (g['zk']*ab*adopt[('fondo', nom)] + 0.5*(g['zc'] + g['zd'])*asd*adopt[('costado', nom)] + g['zd']*ac*adopt[('cubierta', nom)])/max(adopt[('fondo', nom)]*ab + adopt[('costado', nom)]*asd + adopt[('cubierta', nom)]*ac, 1e-9)
    mz.append((nom, 0.5*(x0 + x1), t, zc_))
mt = sum(m for _, _, m, _ in mz); xg = sum(x*m for _, x, m, _ in mz)/mt; zg = sum(zc*m for _, _, m, zc in mz)/mt
P(f"   Centro del planchaje (x desde popa, z sobre linea base): x {xg:.2f} m ; z {zg:.2f} m (sin refuerzos: refuerzos y bancadas desplazan x hacia popa ~0,1-0,3 m y z hacia abajo ~0,05 m [EST]); ver c3_abs_pesos.csv")

# ======================================================================================== 11. VALORES CANONICOS: perfiles por zona y comparacion con A3-185
P(f'\n[11] ESCANTILLONES CANONICOS POR ZONA (n_cg {NCGs(NB)} g; margen de seleccion SM >= 1,05) y diferencias con c3_185_miembros.csv de A3')
import re
A3M = {r['id']: r['escantillon'] for r in csv.DictReader(open(os.path.join(HERE, '..', 'agente3', 'salida_c3', 'c3_185_miembros.csv'), encoding='utf-8'))}
zfr = {'E1': '#1', 'E2': '#6', 'E3': '#12', 'E4': '#22', 'E5a': '#29', 'E5b': '#33', 'E6': '#37'}
hdr = ['zona', 'x_m', 'fondo_mm', 'costado_mm', 'cubierta_mm', 'long_fondo', 'long_costado', 'long_cubierta', 'vagra_fondo', 'varenga', 'cuaderna_costado', 'bao_lateral', 'bao_central_3,2m', 'cambia_vs_A3-185']
rowsz = []
for z in E.ZONAS:
    nom, x0, x1, sf = z; a = resA['adopt']
    new = dict(varenga=a[('fl', nom)][1]['nom'], cuad=a[('cc', nom)][1]['nom'], bao_lat=a[('bao_lat', nom)][1]['nom'])
    old = A3M.get(zfr[nom], ''); chg = []
    for k, rx in (('varenga', r'varenga (T[^;]*)'), ('cuad', r'cuaderna costado (T[^;]*)'), ('bao_lat', r'bao lat\. (T[^;]*)')):
        m = re.search(rx, old)
        if m and m.group(1).strip() != new[k]: chg.append(f"{k}: {m.group(1).strip()} -> {new[k]}")
    chg.append('bao central: T..(puntales) -> ' + a[('bao_cen', nom)][1]['nom'])
    rowsz.append([nom, f'{x0}-{x1}', f"{a[('fondo', nom)]:.0f}", f"{a[('costado', nom)]:.0f}", f"{a[('cubierta', nom)]:.0f}", a[('lf', nom)][1]['nom'], a[('ls', nom)][1]['nom'], a[('lc', nom)][1]['nom'], a[('vg', nom)][1]['nom'], new['varenga'], new['cuad'], new['bao_lat'], a[('bao_cen', nom)][1]['nom'], '; '.join(chg)])
    P('   ' + ' | '.join(rowsz[-1]))
wcsv('c3_valores_canonicos_zonas.csv', hdr, rowsz)
# miembros adicionales (primarios y locales) con margen
adic = []
for (nm, x0, x1, l, hd, s_, w, b) in vag:
    smr = 83.3*pb*s_*l**2/(R.SIG_ST['cubierta_trans']*SYW5); smp = min(b[2]['SM_ala'], b[2]['SM_chapa'])
    adic.append([f'vagra de cubierta y +-1,6 {nm}', f'{l:.1f}', 'BH adyacentes (mamparos estancos)', f'{pb:.1f}', f'SM {smr:.0f} cm3', b[1]['nom'], f'{smp:.0f} cm3', f'{(smp/smr-1)*100:+.0f} %', '[alas > 8 mm: catalogo NV]'])
adic.append(['viga de izado desmontable', '1.30', 'vagras/coaming de escotilla y 0,45 y 1,75', f'{izado[KB][0]:.1f} kN', f'SM {1000*izado[KB][1]/(0.75*SYW5):.0f} cm3', VIGA, f'{best[0]:.0f} cm3', f'{(best[0]/(1000*izado[KB][1]/(0.75*SYW5))-1)*100:+.0f} %', 'T220x8+100x10 de A3: SM minimo 94 cm3 (alma en traccion): NO cumple'])
adic.append(['vagra de escotilla (marco) y 0,45 / 1,75', '2.0', 'BH2 (x 5,5) - frente de casilla (x 7,5)', f'2 x {R_ap:.1f} kN', f'SM {1000*M_h/(0.75*SYW5):.0f} cm3', 'T200x6+80x8', f'{min(eh["SM_ala"], eh["SM_chapa"]):.0f} cm3', f'{(min(eh["SM_ala"], eh["SM_chapa"])/(1000*M_h/(0.75*SYW5))-1)*100:+.0f} %', ''])
adic.append(['vagra de bancada interior y +-0,65 (BH2-BH3)', '0.5-1.0 (BU)', 'BU #12-#18, BH2, BH3', f'{worst[(KT, 1, "interior y 0,65")][5]:.1f} kN (techo, 1 apoyo)', f'SM {worst[(KT, 1, "interior y 0,65")][3]:.0f} cm3', 'T alma 8 + ala 100x10, h 0,26-0,33 m', f'>= {worst[(KT, 1, "interior y 0,65")][4]:.0f} cm3 (min. regla alma 6/ala 80x8)', f'{(worst[(KT, 1, "interior y 0,65")][0]-1)*100:+.0f} % (min. regla)', 'techo y 1 apoyo equivalente = peor caso'])
adic.append(['vagra de bancada exterior y +-1,55 (BH2-BH3)', '0.5-1.0 (BU)', 'BU #12-#18, BH2, BH3', f'{worst[(KT, 1, "exterior y 1,55")][5]:.1f} kN (techo, 1 apoyo)', f'SM {worst[(KT, 1, "exterior y 1,55")][3]:.0f} cm3', 'T alma 8 + ala 100x10, h 0,12-0,17 m (pata alta z 0,76)', f'>= {worst[(KT, 1, "exterior y 1,55")][4]:.0f} cm3 (min. regla alma 6/ala 80x8)', f'{(worst[(KT, 1, "exterior y 1,55")][0]-1)*100:+.0f} % (min. regla)', 'SM calculado a h minima (x 6,5)'])
adic.append(['primario vertical BH3/BH2 exterior y +-1,55', f'{l_pr:.2f}', 'cubierta de mamparos - forro', f'p {p_pr:.1f} kPa + {R_bh3:.0f} kN axial', f'SM {SM_req_pr:.0f} cm3; interaccion <= 1', PR, f'{sel[1]:.0f} cm3', f'{(sel[1]/SM_req_pr-1)*100:+.0f} %', ''])
adic.append(['primario vertical BH3/BH2 interior y +-0,65', f'{l_pr:.2f}', 'cubierta de mamparos - forro', f'p {p_pr:.1f} kPa', f'SM {SM_req_pr:.0f} cm3', PRi, f'{sel_i[1]:.0f} cm3', f'{(sel_i[1]/SM_req_pr-1)*100:+.0f} %', ''])
adic.append(['pata unica del arbotante (cartela/zapata)', '0.51 (brazo)', 'forro V 16,8 deg + cuaderna local #3,5 + BH1', f'F {F_un:.1f} kN (perdida de 1 pala) x 0,508 m', f'Z {F_un*0.508*1e3/(0.9*SYW5):.0f} cm3 (22,8 kN) / {35.3*0.508*1e3/(0.9*SYW5):.0f} cm3 (35,3 kN)', 'chapa 5083 20 x 220 mm (full penetration)', '161 cm3', f'{(161/(F_un*0.508*1e3/(0.9*SYW5))-1)*100:+.0f} % (35,3 kN: {(161/(35.3*0.508*1e3/(0.9*SYW5))-1)*100:+.0f} %)', '[EST; regla de ejes NV; catalogo > 8 mm NV]'])
wcsv('c3_cierre_miembros_adicionales.csv', ['miembro', 'luz_m', 'apoyos', 'carga', 'requerido', 'adoptado', 'provisto', 'margen', 'nota'], adic)
for a_ in adic: P('   ADIC | ' + ' | '.join(a_))
open(os.path.join(OUT, 'c3_cierre.txt'), 'w').write(buf.getvalue())
