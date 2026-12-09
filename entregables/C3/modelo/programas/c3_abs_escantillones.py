# -*- coding: utf-8 -*-
"""C3.6.4-6.6 / C3.9 (A4, tarea 3 y 5) Escantillonado ABS HSC 2013 Part 3 con la disposicion de A3 (A3-171...178; calculos/agente3/salida_c3/*.csv).
Reproducir: python3 -I c3_abs_escantillones.py -> c3_salida/c3_abs_escantillones.txt, c3_abs_miembros.csv, c3_abs_pesos.csv
Aluminio: chapa 5083-H116 (sigma_y soldado 125 N/mm2), perfiles extruidos 6082-T6 (soldado 115) y T armadas de chapa 5083-H116; [NV Part 2]. Espesores/perfiles comerciales: F58 (chapa 3-8 mm; escalones enteros [NV]).
Escenarios: A = n_cg base (v14.1: servicio costero; v14: minimo de la regla), FD=FV=1,0 (ADOPTADO, cota conservadora); B = n_cg base, FD piso Tabla 2 3-2-2; C = n_cg techo, FD=1; D = techo, FD piso."""
import os, sys, io, csv, math, itertools, json
import numpy as np
if not hasattr(np,"trapz"): np.trapz = np.trapezoid
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'agente3'))
import c3_abs_regla as R
import casco as CC
cs = CC.Casco()
OUT = os.path.join(HERE, 'c3_salida'); os.makedirs(OUT, exist_ok=True)
L = R.LR; I = R.IN; LW = 19.5
# ------------------------------------------------------------------ geometria (casco.py = C0 v13)
def geo(x):
    zk, zc, hc, hd, zd = (float(f(x)) for f in (cs.zk, cs.zc, cs.hc, cs.hd, cs.zd)); b = float(cs.beta(x))
    return dict(x=x, zk=zk, zc=zc, hc=hc, hd=hd, zd=zd, beta=b, slB=math.hypot(hc, zc-zk), slS=math.hypot(hd-hc, zd-zc))
# zonas de A3-171 (E1..E6; E5 partida en a/b por el paso verdadero del fondo)
ZONAS = [  # nombre, x0, x1, paso de cuadernas sf [m]
    ('E1', 0.0, 2.0, 0.5), ('E2', 2.0, 5.5, 1.0), ('E3', 5.5, 10.0, 1.0), ('E4', 10.0, 14.0, 1.0),
    ('E5a', 14.0, 16.0, 0.5), ('E5b', 16.0, 18.0, 0.5), ('E6', 18.0, 20.89, 0.5)]
def zona_geo(z):
    _, x0, x1, sf = z; xs = np.linspace(x0, x1, 41); G = [geo(x) for x in xs]
    return dict(xs=xs, G=G, sf=sf)
# areas por zona (strips) y calibracion con A3-176 (82,5 / 76,0 / 108,1 m2)
def areas_zona(z):
    zg = zona_geo(z); xs = zg['xs']; G = zg['G']
    ab = np.trapz([2*g['slB'] for g in G], xs); asd = np.trapz([2*g['slS'] for g in G], xs); ac = np.trapz([2*g['hd'] for g in G], xs)
    return ab, asd, ac
# ------------------------------------------------------------------ catalogo de perfiles (F58 / T armadas)
ANG = [('L40x40x4', 40, 40, 4), ('L50x50x5', 50, 50, 5), ('L60x60x6', 60, 60, 6), ('L60x40x4', 60, 40, 4), ('L75x50x5', 75, 50, 5), ('L100x50x5', 100, 50, 5)]   # 6082-T6 F58 p.6 (alma = lado largo)
FBS = [(h, t) for h in (30, 40, 50, 60, 80, 100, 120) for t in (4, 5, 6, 8) if h <= 120]
HT = (60, 70, 80, 90, 100, 110, 120, 140, 160, 180, 200, 220, 250, 300, 350, 400)
TW = (4, 5, 6, 8); BF = (40, 50, 60, 80, 100, 120); TF = (5, 6, 8)
def pool():
    P = []
    for n, H, bf, t in ANG: P.append(dict(nom=n, tipo='L', H=H, tw=t, bf=bf, mat='6082-T6'))
    for h, t in FBS: P.append(dict(nom=f'FB{h}x{t}', tipo='FB', H=h, tw=t, mat='6082-T6'))
    for H, tw, bf, tf in itertools.product(HT, TW, BF, TF):
        if H - tf >= 40 and bf >= 2*tw+10:
            P.append(dict(nom=f'T{H}x{tw}+{bf}x{tf}', tipo='T', H=H, tw=tw, bf=bf, tf=tf, mat='5083-H116'))
    return P
POOL = pool()
EXTRA = [dict(nom='T200x6+70x8', tipo='T', H=200, tw=6, bf=70, tf=8, mat='5083-H116')]    # perfiles adoptados fuera del pool de minima masa (A3-184 punto 5)
def perfil_por_nombre(n):
    return [p for p in POOL + EXTRA if p['nom'] == n][0]
def evalua(p, t_p, w):
    s = R.seccion(p, t_p, w); tp = p['tipo']
    s['hw'] = p['H'] - (p['tf'] if tp == 'T' else (p['tw'] if tp == 'L' else 0)); s['mat'] = p['mat']; return s
def elige(SM, p, s_m, l_m, frac_sig, t_p, w, slam, primario=False, K4=None, Hmax=None, tau_frac=0.5, prefer='min', lock=None):
    """Perfil mas liviano (kg/m) que cumple SM (3-2-4/1.3.1), corte de alma (1.9.1), esbeltez (1.5.6 y 1.9.1) y, si primario, I (1.3.2)."""
    best = None
    for pf in POOL:
        if lock and pf['mat'] != lock: continue
        m = R.MAT[pf['mat']]; sig_a = frac_sig*m['syw']
        e = evalua(pf, t_p, w)
        if min(e['SM_ala'], e['SM_chapa']) < SM(sig_a)*MARGEN_SM: continue
        if Hmax and pf['H'] > Hmax: continue
        hw = e['hw']; tw = pf['tw']
        tipo = pf['tipo']
        # esbeltez 1.5.6 (c) y alma en zona de slamming 1.9.1
        lim = R.lim_proporciones('FB' if tipo == 'FB' else ('L' if tipo == 'L' else 'T'), pf['mat'], sig_a)
        if hw/tw > lim: continue
        if tipo != 'FB' and hw/tw > R.esbeltez_alma(pf['mat'], slam): continue
        if tipo == 'T':
            if ((pf['bf']-tw)/2.0)/pf['tf'] > R.lim_proporciones('ala', pf['mat'], sig_a): continue
        # corte
        tau_yw = m['syw']/math.sqrt(3.0)
        t_need = R.t_alma_corte(p, s_m, l_m, hw, tau_frac*tau_yw)
        if tw < t_need: continue
        if primario and K4:
            if e['I_cm4'] < R.I_req(p, s_m, l_m, K4): continue
        mas = e['masa_kgm']
        if best is None or mas < best[0] - 1e-9: best = (mas, pf, e, sig_a, t_need)
    return best
def comercial(t):
    for c in (4, 5, 6, 7, 8): 
        if t <= c + 1e-9: return float(c)
    return 10.0 if t <= 10 else 12.0

# ================================================================== DISENO (parametrizado por n_cg y modo de FD)
MARGEN_SM = 1.05      # A4-163: margen minimo de seleccion de perfiles (SM prov >= 1,05 SM req): evita miembros con 0-4 % de reserva (autocritica A4-158 c)
BAO_CEN_L = None      # None: luz = 2 min(1,6; hd) (<= 3,2 m); A4-163
KG_M2 = lambda t: t*2.66       # kg/m2 por mm de espesor (F58: 2,66 t/m3)
def diseno(ncg, fdmode, verbose=False, cub_min=6.0):
    FDf = (lambda s_mm: 1.0) if fdmode == 'uno' else (lambda s_mm: R.FD_piso(s_mm))
    rows = []; masa = dict(); log = []
    def reg(**k): rows.append(k)
    def PL(txt): log.append(txt)
    pd_h, _ = R.p_fondo_hidro()
    M = dict(fondo_plat=0, costado_plat=0, cub_plat=0, espejo=0, bh_plat=0, tq_plat=0, long_fondo=0, long_cost=0, long_cub=0, vagras=0, varengas=0, cuad_cost=0, baos=0, bh_ref=0, tq_ref=0)
    adopt = dict()
    xc_cabina = (7.5, 13.0)
    for z in ZONAS:
        nom, x0, x1, sf = z; zg = zona_geo(z); G = zg['G']; ab, asd, ac = areas_zona(z)
        dentro04L = nom in ('E3', 'E4')          # 0,4 L a mitad de eslora: x ~5,7-13,4 m
        # ---------------- chapa de fondo (3-2-3/1.3, Tabla 2)
        s_b = max(0.30/math.cos(math.radians(g['beta'])) for g in G)*1000.0; l_b = sf*1000.0
        pS = R.p_fondo_slam(ncg, FD=FDf(s_b)); fr = R.SIG_PL['fondo_slam'] if dentro04L else R.SIG_PL['fondo_slam_fuera04L']
        sy = R.MAT['5083-H116']['syw']
        tS, dS = R.t_chapa(pS, s_b, l_b, fr*sy, '5083-H116', 'fondo'); tH, dH = R.t_chapa(pd_h, s_b, l_b, R.SIG_PL['fondo_hidro']*sy, '5083-H116', 'fondo')
        t = max(tS, tH); tc = comercial(t)
        reg(clase='chapa fondo', zona=nom, x=f'{x0}-{x1}', mat='5083-H116', caso='slamming 3-2-2/1.1.2' if tS >= tH else 'hidrostatica 1.1.3', p=pS if tS >= tH else pd_h, s_mm=s_b, l_mm=l_b,
            sigma_a=(fr if tS >= tH else 0.55)*sy, req=t, adopt=tc, nota=f"k {dS['k']:.3f}; t_pres {dS['t_presion']:.2f}; 0,012s {dS['t_rigid']:.2f}; t_min {dS['t_min']:.2f}; fija: {'presion' if dS['t_presion']>=max(dS['t_rigid'],dS['t_min']) else 'rigidez/minimo'}; sigma_a {'0,9' if dentro04L else '1,0 (fuera de 0,4L, Tabla 2 nota 2)'} sy")
        adopt[('fondo', nom)] = tc; M['fondo_plat'] += ab*KG_M2(tc)
        # ---------------- chapa de costado
        ss = max(g['slS']/4.0 for g in G)*1000.0
        yc = min(g['zc'] + 0.5*(g['zd']-g['zc'])/4.0 for g in G); yc_max = max(g['zc'] + 0.5*(g['zd']-g['zc'])/4.0 for g in G)
        Kv = 2.0 if x0 >= 14.0 else 1.0
        pH = R.p_costado_hidro(min(yc, yc_max)); pSl = R.p_costado_slam(ncg, Kv, FD=FDf(ss))
        if nom == 'E6': pSl = max(pSl, R.p_proa_costado(37.0, 19.6))
        tH, dH = R.t_chapa(pH, ss, l_b, R.SIG_PL['costado_hidro']*sy, '5083-H116', 'costado'); tS, dS = R.t_chapa(pSl, ss, l_b, R.SIG_PL['costado_slam']*sy, '5083-H116', 'costado')
        t = max(tH, tS); tc = comercial(t)
        reg(clase='chapa costado', zona=nom, x=f'{x0}-{x1}', mat='5083-H116', caso='hidrostatica 1.3.2' if tH >= tS else ('slamming/proa 1.3.1/1.3.3'), p=pH if tH >= tS else pSl, s_mm=ss, l_mm=l_b,
            sigma_a=(0.55 if tH >= tS else 0.90)*sy, req=t, adopt=tc, nota=f"s = tramo inclinado/4 (A3-171); 0,012s {0.012*ss:.2f}; hidro {tH:.2f}; slam {tS:.2f}; fija: {'presion' if t>0.012*ss+1e-6 else 'rigidez 0,012 s'}")
        adopt[('costado', nom)] = tc; M['costado_plat'] += asd*KG_M2(tc)
        # ---------------- chapa de cubierta (s 0,40)
        tD, dD = R.t_chapa(R.p_cubierta('expuesta'), 400.0, l_b, R.SIG_PL['cubierta_resistente']*sy, '5083-H116', 'cubierta'); tcD = max(comercial(tD), cub_min if nom in ('E2', 'E3', 'E4', 'E5a', 'E5b') else 0.0)
        reg(clase='chapa cubierta', zona=nom, x=f'{x0}-{x1}', mat='5083-H116', caso='cubierta expuesta Tabla 3', p=R.p_cubierta('expuesta'), s_mm=400, l_mm=l_b, sigma_a=0.6*sy, req=tD, adopt=tcD,
            nota=f"0,012 s = {dD['t_rigid']:.2f} FIJA; presion {dD['t_presion']:.2f}; minimo {dD['t_min']:.2f}; PANDEO hull girder puede subirla (ver verificacion)")
        adopt[('cubierta', nom)] = tcD; M['cub_plat'] += ac*KG_M2(tcD)
        # ---------------- longitudinales de fondo
        tp_b = adopt[('fondo', nom)]; sb_m = s_b/1000.0
        def smf(sig, p_=None): return lambda sa: 83.3*(p_)*sb_m*sf**2/sa
        pS_l = R.p_fondo_slam(ncg, FD=FDf(s_b))
        SMs = 83.3*pS_l*sb_m*sf**2/(R.SIG_ST['fondo_long_slam']); SMh = 83.3*pd_h*sb_m*sf**2/(R.SIG_ST['fondo_long_mar'])
        p_eq = pS_l/R.SIG_ST['fondo_long_slam'] ; use_s = (pS_l/R.SIG_ST['fondo_long_slam'] >= pd_h/R.SIG_ST['fondo_long_mar'])
        p_use = pS_l if use_s else pd_h; fsg = R.SIG_ST['fondo_long_slam'] if use_s else R.SIG_ST['fondo_long_mar']
        w = R.w_eff(tp_b, s_b)
        e = elige(lambda sa: 83.3*p_use*sb_m*sf**2/sa, p_use, sb_m, sf, fsg, tp_b, w, True)
        reg(clase='long. fondo', zona=nom, x=f'{x0}-{x1}', caso='slamming' if use_s else 'mar', p=p_use, s_mm=s_b, l_mm=sf*1000, mat=e[1]['mat'], sigma_a=e[3], req=83.3*p_use*sb_m*sf**2/e[3], adopt=e[1]['nom'], prov=min(e[2]['SM_ala'], e[2]['SM_chapa']), kgm=e[0], w=w,
            nota=f"fija la luz: separacion de cuadernas {sf} m (los longitudinales atraviesan las cuadernas con collar; NO los mamparos); t_alma_req {e[4]:.2f}")
        adopt[('lf', nom)] = e
        # ---------------- longitudinales de costado (el mas bajo del costado, 3 por banda)
        sl = ss/1000.0; y1 = max(g['zc'] + (g['zd']-g['zc'])/4.0 for g in G); y1m = min(g['zc'] + (g['zd']-g['zc'])/4.0 for g in G)
        pHh = R.p_costado_hidro(y1m); pSl2 = R.p_costado_slam(ncg, Kv, FD=FDf(ss)) if y1m <= L/12.0 or x0 >= 14.0 else 0.0
        if nom == 'E6': pSl2 = max(pSl2, R.p_proa_costado(37.0, 19.6, Fa=1.0))
        use_s = pSl2/R.SIG_ST['costado_long_slam'] > pHh/R.SIG_ST['costado_long_mar']
        p_use = pSl2 if use_s else pHh; fsg = R.SIG_ST['costado_long_slam'] if use_s else R.SIG_ST['costado_long_mar']
        w = R.w_eff(adopt[('costado', nom)], ss)
        e = elige(lambda sa: 83.3*p_use*sl*sf**2/sa, p_use, sl, sf, fsg, adopt[('costado', nom)], w, True)
        reg(clase='long. costado', zona=nom, x=f'{x0}-{x1}', caso='slamming' if use_s else 'mar', p=p_use, s_mm=ss, l_mm=sf*1000, mat=e[1]['mat'], sigma_a=e[3], req=83.3*p_use*sl*sf**2/e[3], adopt=e[1]['nom'], prov=min(e[2]['SM_ala'], e[2]['SM_chapa']), kgm=e[0], w=w,
            nota=f"fija la luz: cuadernas {sf} m; el mas bajo (y {y1m:.2f}-{y1:.2f} m) se adopta para los 3 de la banda")
        adopt[('ls', nom)] = e
        # ---------------- longitudinales de cubierta (resistente, 0,33 sy)
        pc = R.p_cubierta('expuesta'); w = R.w_eff(adopt[('cubierta', nom)], 400.0)
        e = elige(lambda sa: 83.3*pc*0.40*sf**2/sa, pc, 0.40, sf, R.SIG_ST['cubierta_long_res'], adopt[('cubierta', nom)], w, False)
        reg(clase='long. cubierta', zona=nom, x=f'{x0}-{x1}', caso='cubierta expuesta', p=pc, s_mm=400, l_mm=sf*1000, mat=e[1]['mat'], sigma_a=e[3], req=83.3*pc*0.4*sf**2/e[3], adopt=e[1]['nom'], prov=min(e[2]['SM_ala'], e[2]['SM_chapa']), kgm=e[0], w=w,
            nota=f"fija la luz: cuadernas/baos {sf} m; sigma_a = 0,33 sy (cubierta resistente, Tabla 1 3-2-4)")
        adopt[('lc', nom)] = e
        # ---------------- varenga (piso): tramo mayor entre vagras de fondo (y 0,65 y 1,55 proyectado) o quillote/pantoque
        spans = []
        for g in G:
            cb = math.cos(math.radians(g['beta'])); hc = g['hc']; ys = [0.0, 0.65] + ([1.55] if hc > 1.75 else []) + [hc]
            spans.append(max((b-a)/cb for a, b in zip(ys, ys[1:])))
        lp = max(spans)
        pF = R.p_fondo_slam(ncg, FD=FDf(1000.0)); pFm = pd_h
        use_s = pF/R.SIG_ST['fondo_trans_slam'] > pFm/R.SIG_ST['fondo_trans_mar']
        p_use = pF if use_s else pFm; fsg = R.SIG_ST['fondo_trans_slam'] if use_s else R.SIG_ST['fondo_trans_mar']
        wp = R.w_eff(adopt[('fondo', nom)], sf*1000, True, lp*1000)
        e = elige(lambda sa: 83.3*p_use*sf*lp**2/sa, p_use, sf, lp, fsg, adopt[('fondo', nom)], wp, True, K4=0.0021, tau_frac=0.75, lock='5083-H116')
        reg(clase='varenga (piso)', zona=nom, x=f'{x0}-{x1}', caso='slamming' if use_s else 'mar', p=p_use, s_mm=sf*1000, l_mm=lp*1000, mat=e[1]['mat'], sigma_a=e[3], req=83.3*p_use*sf*lp**2/e[3], adopt=e[1]['nom'], prov=min(e[2]['SM_ala'], e[2]['SM_chapa']), kgm=e[0], w=wp,
            nota=f"fija la luz: vagras de fondo (y 0,65 / 1,55; quillote) -> tramo mayor {lp:.2f} m; I {e[2]['I_cm4']:.0f} >= {R.I_req(p_use, sf, lp, 0.0021):.0f}; tw req {e[4]:.2f} (0,75 tau_yw)")
        adopt[('fl', nom)] = e
        # ---------------- vagras de fondo (LF2 y LF5 reforzadas; quillote): s = 0,9 m (distancia entre vagras), luz = cuadernas
        sg = 0.9
        pG = R.p_fondo_slam(ncg, FD=FDf(sg*1000.0)); use_s = True
        wg = R.w_eff(adopt[('fondo', nom)], sg*1000, True, sf*1000)
        e = elige(lambda sa: 83.3*pG*sg*sf**2/sa, pG, sg, sf, R.SIG_ST['fondo_trans_slam'], adopt[('fondo', nom)], wg, True, K4=0.0021, tau_frac=0.75, lock='5083-H116')
        reg(clase='vagra de fondo', zona=nom, x=f'{x0}-{x1}', caso='slamming', p=pG, s_mm=sg*1000, l_mm=sf*1000, mat=e[1]['mat'], sigma_a=e[3], req=83.3*pG*sg*sf**2/e[3], adopt=e[1]['nom'], prov=min(e[2]['SM_ala'], e[2]['SM_chapa']), kgm=e[0], w=wg,
            nota=f"fija la luz: cuadernas {sf} m (bulárcamas BU en E3); SIN cargas de motor (C3.8.1 las suma)")
        adopt[('vg', nom)] = e
        # ---------------- cuaderna de costado (alma transversal pantoque-trancanil)
        ls_ = max(g['slS'] for g in G); ym = max(g['zc'] + 0.5*(g['zd']-g['zc']) for g in G); ymn = min(g['zc'] + 0.5*(g['zd']-g['zc']) for g in G)
        pHm = R.p_costado_hidro(ymn); pSm = R.p_costado_slam(ncg, Kv, FD=FDf(sf*1000))
        if nom == 'E6': pSm = max(pSm, R.p_proa_costado(37.0, 19.6, Fa=1.0))
        use_s = pSm/R.SIG_ST['costado_trans_slam'] > pHm/R.SIG_ST['costado_trans_mar']
        p_use = pSm if use_s else pHm; fsg = R.SIG_ST['costado_trans_slam'] if use_s else R.SIG_ST['costado_trans_mar']
        wp = R.w_eff(adopt[('costado', nom)], sf*1000, True, ls_*1000)
        e = elige(lambda sa: 83.3*p_use*sf*ls_**2/sa, p_use, sf, ls_, fsg, adopt[('costado', nom)], wp, False, K4=0.0021, lock='5083-H116')
        reg(clase='cuaderna de costado', zona=nom, x=f'{x0}-{x1}', caso='slamming' if use_s else 'mar', p=p_use, s_mm=sf*1000, l_mm=ls_*1000, mat=e[1]['mat'], sigma_a=e[3], req=83.3*p_use*sf*ls_**2/e[3], adopt=e[1]['nom'], prov=min(e[2]['SM_ala'], e[2]['SM_chapa']), kgm=e[0], w=wp,
            nota=f"fija la luz: pantoque (varenga) - trancanil/bao: {ls_:.2f} m (sin apoyos intermedios: los long. de costado son secundarios)")
        adopt[('cc', nom)] = e
        # ---------------- bao de cubierta: tramo 1,5 m (costado - vagra de cubierta y 1,6) ; central 1,6 m con puntal/vagra de cubierta en crujia
        # A4-163 (A3-184 objecion 5): baos centrales SIN puntales en crujia: luz = 2 x min(1,6 ; semimanga de cubierta al inicio de la zona) <= 3,2 m (vagras de cubierta y +-1,6); sobre cubierta en E3/E4 (escalon de casilla)
        lc3 = BAO_CEN_L if BAO_CEN_L else None
        lcen = min(3.2, 2.0*min(1.6, G[0]['hd'])) if lc3 is None else lc3
        for lab, lb in (('lateral', 1.5), ('central (3,2 m sin puntales)', lcen)):
            pb = R.p_cubierta('expuesta'); wb = R.w_eff(adopt[('cubierta', nom)], sf*1000, True, lb*1000)
            Hmx = None
            fm = 1.05 if lab.startswith('central') else 1.0     # A4-163: margen >= 10 % de SM en el bao central (sin puntales)
            e = elige(lambda sa: fm*83.3*pb*sf*lb**2/sa, pb, sf, lb, R.SIG_ST['cubierta_trans'], adopt[('cubierta', nom)], wb, False, K4=0.0018, Hmax=Hmx, lock='5083-H116')
            if lab.startswith('central') and nom in ('E3', 'E4'):      # A3-184 (5) propone T200x6+70x8 (SM 170 cm3): se adopta (altura 200 mm: cabe SOBRE cubierta en el escalon de casilla 0,494 m)
                pfo = dict(nom='T200x6+70x8', tipo='T', H=200, tw=6, bf=70, tf=8, mat='5083-H116'); eo = evalua(pfo, adopt[('cubierta', nom)], wb); sa_o = R.SIG_ST['cubierta_trans']*R.MAT['5083-H116']['syw']
                assert eo['SM_ala'] >= 83.3*pb*sf*lb**2/sa_o and eo['I_cm4'] >= R.I_req(pb, sf, lb, 0.0018)
                e = (eo['masa_kgm'], pfo, eo, sa_o, 0.0)
            if e is None:
                e = elige(lambda sa: fm*83.3*pb*sf*lb**2/sa, pb, sf, lb, R.SIG_ST['cubierta_trans'], adopt[('cubierta', nom)], wb, False, K4=0.0018, lock='5083-H116'); nt = ' [NO CUMPLE altura <= 90 mm de A3-51: ver impacto]'
            else: nt = ''
            reg(clase='bao '+lab, zona=nom, x=f'{x0}-{x1}', caso='cubierta expuesta', p=pb, s_mm=sf*1000, l_mm=lb*1000, mat=e[1]['mat'], sigma_a=e[3], req=83.3*pb*sf*lb**2/e[3], adopt=e[1]['nom'], prov=min(e[2]['SM_ala'], e[2]['SM_chapa']), kgm=e[0], w=wb,
                nota=f"fija la luz: costado - vagra de cubierta (y 1,6) / vagra de cubierta y -1,6 a +1,6 SIN puntales (luz {lb:.2f} m); altura {e[1]['H']} mm{nt}")
            adopt[('bao_'+lab[:3], nom)] = e
    return rows, adopt, M
# ------------------------------------------------------------------ mamparos estancos, tanques, espejo, casilla
BHS = [('BH1', 2.0, 10.487), ('BH2', 5.5, 10.886), ('BH3', 10.0, 10.336), ('BH4', 14.0, 9.158), ('BH5 colision', 18.0, 4.538)]   # x, area A3-176
def mamparos(ncg, fdmode):
    out = []; sy = R.MAT['5083-H116']['syw']; Mbh = 0.0; Mst = 0.0
    for nom, x, area in BHS:
        g = geo(x); zb = g['zk']; zdk = g['zd']; H = zdk - zb; s = 0.40
        # chapa: p al borde inferior (3-2-2/9.3 p.64) ; sigma_a = 0,95 sy (Tabla 2 3-2-3)
        pw = R.p_estanco(zb, zdk); tp, d = R.t_chapa(pw, s*1000, 1000.0, 0.95*sy, '5083-H116', 'mamparo'); tc = comercial(tp)
        # refuerzos verticales con trabe a z_zb + 0,58 H [PH A3]: tramos
        trabe = zb + 0.59*H
        for tr, (za, zbb) in (('inferior', (zb, trabe)), ('superior', (trabe, zdk))):
            lm = zbb - za; zc_ = 0.5*(za+zbb); p_s = R.p_estanco(zc_, zdk)
            w = R.w_eff(tc, s*1000)
            e = elige(lambda sa: 83.3*p_s*s*lm**2/sa, p_s, s, lm, R.SIG_ST['mamparo_estanco'], tc, w, False)
            out.append(dict(clase='mamparo estanco refuerzo '+tr, zona=nom, x=x, p=p_s, s_mm=400, l_mm=lm*1000, mat=e[1]['mat'], sigma_a=e[3], req=83.3*p_s*s*lm**2/e[3], adopt=e[1]['nom'], prov=min(e[2]['SM_ala'], e[2]['SM_chapa']), kgm=e[0], w=w,
                nota=f"fija la luz: {'trabe horizontal z {:.2f} - fondo'.format(trabe) if tr=='inferior' else 'trabe - cubierta de mamparos'} ; p al centro del area (3-2-2/9.3)"))
        # trabe horizontal (girder): s = 1,2 m (altura tributaria), l = ancho del mamparo/2 hasta apoyo (puntales/costados): se toma l = 1,6 m (media manga de mamparo en E3/E4: 2 hc)
        ptr = R.p_estanco(trabe, zdk); sT = 0.5*(trabe-zb) + 0.5*(zdk-trabe); lT = 1.5
        wT = R.w_eff(tc, sT*1000, True, lT*1000)
        eT = elige(lambda sa: 83.3*ptr*sT*lT**2/sa, ptr, sT, lT, R.SIG_ST['mamparo_estanco'], tc, wT, False, K4=0.0021, lock='5083-H116')
        out.append(dict(clase='mamparo estanco trabe', zona=nom, x=x, p=ptr, s_mm=sT*1000, l_mm=lT*1000, mat=eT[1]['mat'], sigma_a=eT[3], req=83.3*ptr*sT*lT**2/eT[3], adopt=eT[1]['nom'], prov=min(eT[2]['SM_ala'], eT[2]['SM_chapa']), kgm=eT[0], w=wT,
            nota='[PH luz 1,5 m: hasta puntal/crujia]; fija la luz: costado - apoyo central (A3 define)'))
        out.append(dict(clase='mamparo estanco chapa', zona=nom, x=x, p=pw, s_mm=400, l_mm=1000, mat='5083-H116', sigma_a=0.95*sy, req=tp, adopt=tc, nota=f"{d['t_rigid']:.2f} (0,012 s) fija; presion {d['t_presion']:.2f}; minimo {d['t_min']:.2f}; H {H:.2f} m"))
        # masa: chapa + refuerzos (area/0,40 de longitud de perfil) + trabe (ancho = area/H)
        Mbh += area*KG_M2(tc)
        ki = [o for o in out if o['zona'] == nom and o['clase'].startswith('mamparo estanco refuerzo')]
        kg_avg = (ki[0]['kgm']*(trabe-zb) + ki[1]['kgm']*(zdk-trabe))/H
        Mst += (area/s)*kg_avg + (area/H)*eT[0]
    return out, Mbh, Mst
def tanque(ncg, fdmode):
    out = []; sy = R.MAT['5083-H116']['syw']; M = 0.0
    Ap = 21.83; s = 0.40
    # chapa de pared interior: p en el borde inferior (z 0,2 -> peor), sigma_a = 0,60 sy (Tabla 2 3-2-3, tanque profundo)
    pt, h, h2 = R.p_tanque(0, 0, nxx=ncg, z_inf=0.2)
    tp, d = R.t_chapa(pt, s*1000, 1000.0, 0.60*sy, '5083-H116', 'mamparo'); tc = comercial(tp)
    out.append(dict(clase='tanque chapa paredes', zona='COMB 2x', x='2,5-5,15', p=pt, s_mm=400, l_mm=1000, mat='5083-H116', sigma_a=0.6*sy, req=tp, adopt=tc, nota=f"pt = max(N3 h {R.N3*h:.1f}; rho g (1+0,5 nxx) h2 {10.05*(1+0.5*ncg)*h2:.1f}); 0,012 s {d['t_rigid']:.2f}; presion {d['t_presion']:.2f}"))
    # refuerzo vertical: l = 1,857 (altura tanque), p al centro (z 0,93), trabe a media altura -> l 0,93 [PH]
    for lab, lm in (('sin trabe', 1.857), ('con trabe a media altura', 0.93)):
        zc_ = 0.93 if lm > 1.0 else 1.40
        p_s = R.p_tanque(0, 0, nxx=ncg, z_inf=zc_)[0]
        w = R.w_eff(tc, s*1000)
        e = elige(lambda sa: 83.3*p_s*s*lm**2/sa, p_s, s, lm, R.SIG_ST['mamparo_tanque'], tc, w, False)
        out.append(dict(clase='tanque refuerzo '+lab, zona='COMB 2x', x='2,5-5,15', p=p_s, s_mm=400, l_mm=lm*1000, mat=e[1]['mat'], sigma_a=e[3], req=83.3*p_s*s*lm**2/e[3], adopt=e[1]['nom'], prov=min(e[2]['SM_ala'], e[2]['SM_chapa']), kgm=e[0], w=w, nota='fija la luz: altura del tanque / trabe (A3)'))
    st = out[-2]
    M = Ap*KG_M2(tc) + (Ap/s)*st['kgm']
    return out, M
def espejo(ncg, fdmode):
    sy = R.MAT['5083-H116']['syw']; s = 400.0; p = R.p_costado_hidro(0.5)
    tp, d = R.t_chapa(p, s, 1000.0, R.SIG_PL['costado_hidro']*sy, '5083-H116', 'costado'); tc = comercial(tp)
    return dict(clase='chapa espejo', zona='transom', x=0.0, p=p, s_mm=s, l_mm=1000, mat='5083-H116', sigma_a=0.55*sy, req=tp, adopt=tc, nota='3-2-2/1.3 Lado y espejo: hidrostatica Hs (p. 60-61); s 0,40 [PH]'), 9.87*KG_M2(tc)
def casilla(ncg, fdmode):
    out = []; sy = R.MAT['5083-H116']['syw']; s = 0.40; M = 0.0
    # reparto de los 60 m2 de A3-176 [PH]: frente 15 %, lados 40 %, popa 15 %, techo 30 %
    for lab, frac, pz, pr, sg_f in (('frente', 0.15, 'frente_chapa', 'frente_refuerzo', 0.60), ('lados', 0.40, 'lado_chapa', 'lado_refuerzo', 0.60), ('popa', 0.15, 'lado_chapa', 'lado_refuerzo', 0.60), ('techo', 0.30, 'techo_proa', 'techo_proa', 0.60)):
        pp = R.p_casilla(pz); tp, d = R.t_chapa(pp, s*1000, 1000.0, sg_f*sy, '5083-H116', 'costado'); tc = comercial(tp)
        lm = 2.0 if lab != 'techo' else 1.6
        pr_ = R.p_casilla(pr); w = R.w_eff(tc, s*1000)
        e = elige(lambda sa: 83.3*pr_*s*lm**2/sa, pr_, s, lm, R.SIG_ST['casilla'], tc, w, False)
        out.append(dict(clase=f'casilla {lab} chapa', zona='casilla', x='7,5-13', p=pp, s_mm=400, l_mm=1000, mat='5083-H116', sigma_a=sg_f*sy, req=tp, adopt=tc, nota=f"0,012 s {d['t_rigid']:.2f}; presion {d['t_presion']:.2f}; [PH reparto de area y s 0,40 m, A3]"))
        out.append(dict(clase=f'casilla {lab} refuerzo', zona='casilla', x='7,5-13', p=pr_, s_mm=400, l_mm=lm*1000, mat=e[1]['mat'], sigma_a=e[3], req=83.3*pr_*s*lm**2/e[3], adopt=e[1]['nom'], prov=min(e[2]['SM_ala'], e[2]['SM_chapa']), kgm=e[0], w=w, nota=f'fija la luz: piso-techo de casilla {lm} m [PH, A3]'))
        M += 60.0*frac*KG_M2(tc) + (60.0*frac/s)*e[0]
    return out, M

# ------------------------------------------------------------------ disposicion de A3 (CSV de miembros)
A3CSV = os.path.join(HERE, '..', 'agente3', 'salida_c3', 'c3_171_miembros.csv')
def lee_A3():
    fr = []; LF = []; LC = []; LS = []
    for r in csv.DictReader(open(A3CSV, encoding='utf-8')):
        i = r['id']
        if i.startswith('#'): fr.append((float(r['x_m']), r['tipo']))
        elif i.startswith('LF'): LF.append((i, tuple(float(v) for v in r['x_m'].split('-')), float(r['y_m'])))
        elif i.startswith('LC'): LC.append((i, tuple(float(v) for v in r['x_m'].split('-')), float(r['y_m'])))
        elif i.startswith('LS'): LS.append((i, tuple(float(v) for v in r['x_m'].split('-'))))
    return fr, LF, LC, LS
FR, LF, LC, LS = lee_A3()
def solape(a, b, x0, x1): return max(0.0, min(b, x1) - max(a, x0))
def masas(adopt, M, ncg, fdmode):
    """Masa estructural [t] por componente. Longitudes de A3-171 (CSV); perfiles = adoptados; chapa = adoptada; extras con base en la regla (3-1-2 Tabla 3B cartelas; 3-2-13 soldaduras)."""
    comp = dict(M)
    mb, ms = 0, 0
    Ml = dict(long_fondo=0.0, long_cost=0.0, long_cub=0.0, vagras=0.0, varengas=0.0, cuad_cost=0.0, baos=0.0)
    n_frames = 0
    for z in ZONAS:
        nom, x0, x1, sf = z; xl = x1 + (1e-9 if nom == 'E6' else 0)
        ord_lf = sum(solape(a, b, x0, x1)*2 for (i, (a, b), y) in LF if i not in ('LF2', 'LF5'))
        vag = sum(solape(a, b, x0, x1)*2 for (i, (a, b), y) in LF if i in ('LF2', 'LF5')) + solape(0.0, 18.0, x0, x1)    # + quillote (1 banda)
        ls_ = sum(solape(a, b, x0, x1)*2 for (i, (a, b)) in LS); lc_ = sum(solape(a, b, x0, x1)*2 for (i, (a, b), y) in LC)
        if nom == 'E6':   # pique: sistema transversal (A3-171): sin longitudinales; las cuadernas 'varenga/costado/bao' ya son los refuerzos
            ord_lf = ls_ = lc_ = vag = 0.0
        Ml['long_fondo'] += ord_lf*adopt[('lf', nom)][0]; Ml['long_cost'] += ls_*adopt[('ls', nom)][0]; Ml['long_cub'] += lc_*adopt[('lc', nom)][0]; Ml['vagras'] += vag*adopt[('vg', nom)][0]
        for (x, tp) in FR:
            if not (x0 <= x < x1 or (nom == 'E6' and x0 <= x <= x1)): continue
            if 'mamparo' in tp: continue
            g = geo(x); n_frames += 1
            Ml['varengas'] += 2*g['slB']*adopt[('fl', nom)][0]; Ml['cuad_cost'] += 2*g['slS']*adopt[('cc', nom)][0]
            Ml['baos'] += 2*max(g['hd']-1.6, 0.0)*adopt[('bao_lat', nom)][0] + 2*min(g['hd'], 1.6)*adopt[('bao_cen', nom)][0]
    for k, v in Ml.items(): comp[k] = v
    # cartelas: 6 por cuaderna (pantoque-costado x2 ... ) Tabla 3B 3-1-2 p.16: cara 305-455 mm, plana 9,5 mm
    comp['cartelas'] = n_frames*6*(0.5*0.40*0.40)*9.5*2.66
    comp['bh_ref'] = 0.0
    return comp, n_frames
def total(ncg, fdmode, con_detalle=False, cub_min=6.0):
    rows, adopt, M = diseno(ncg, fdmode, cub_min=cub_min)
    bh, Mbh, Mst = mamparos(ncg, fdmode); tq, Mtq = tanque(ncg, fdmode); esp, Mesp = espejo(ncg, fdmode); cas, Mcas = casilla(ncg, fdmode)
    comp, nfr = masas(adopt, M, ncg, fdmode)
    # BH: chapa + refuerzos (perfil de tramo inferior en toda la altura, constructivo) + trabes
    Mst2 = 0.0
    for nom, x, area in BHS:
        ref = [o for o in bh if o['zona'] == nom and o['clase'] == 'mamparo estanco refuerzo inferior'][0]; tr = [o for o in bh if o['zona'] == nom and o['clase'] == 'mamparo estanco trabe'][0]
        g = geo(x); H = g['zd']-g['zk']
        Mst2 += (area/0.40)*ref['kgm'] + (area/H)*tr['kgm']
    comp['bh_plat'] = Mbh; comp['bh_ref'] = Mst2; comp['tanque'] = Mtq; comp['espejo'] = Mesp
    # lumps con base en regla: barra de pantoque, trancanil +50 %, roda (3-2-7/5.1: t 0,625 L+6,35, w 1,25 L+90; aluminio x Q), refuerzo local de arbotante +50 % (3-2-3/1.1)
    t_roda = 0.625*L+6.35; w_roda = 1.25*L+90.0; Qa = R.Q_alu('5083-H116')
    comp['roda'] = t_roda*w_roda*1e-6*2660.0*Qa*3.6
    comp['barra_pantoque'] = 37.0*4.0
    comp['trancanil'] = 0.30*21.0*2*0.5*adopt[('cubierta', 'E3')]*2.66
    comp['arbotante_local'] = 1.0*0.5*6.0*2.66
    comp['soldadura'] = 0.07*1000     # 3-2-13/1.5 patas minimas 3,5 mm: ~1 200 m de filete x 0,033 kg/m + ~240 m de topes x 0,1 kg/m
    comp['bancadas_reserva_C38'] = 250.0     # [EST] pendiente C3.8.1 (cargas de motor); A3-176: 18 m x 18 kg/m = 0,32 t en C0
    base_kg = sum(v for k, v in comp.items() if k not in ('bancadas_reserva_C38',))
    comp['accesorios_4pct'] = 0.04*base_kg   # collares, tripping, doublers, aberturas (3-2-6/1.1; [EST])
    casco_kg = sum(comp.values())
    return dict(rows=rows, adopt=adopt, comp=comp, casco_kg=casco_kg, casilla_kg=Mcas, bh=bh, tq=tq, esp=esp, cas=cas, nfr=nfr, cub_min=cub_min)

# ------------------------------------------------------------------ viga casco (3-2-1) y pandeo de chapa (3-2-3/1.5)
def perfil_props(p):
    """A [mm2], centroide desde la cara de la chapa [mm], I propia [mm4] del perfil solo."""
    tp = p['tipo']; H = p['H']; tw = p['tw']
    if tp == 'FB': parts = [(H*tw, H/2.0, tw*H**3/12.0)]
    elif tp == 'T':
        hw = H - p['tf']; parts = [(hw*tw, hw/2.0, tw*hw**3/12.0), (p['bf']*p['tf'], hw+p['tf']/2.0, p['bf']*p['tf']**3/12.0)]
    else:
        hw = H - tw; parts = [(hw*tw, hw/2.0, tw*hw**3/12.0), (p['bf']*tw, hw+tw/2.0, p['bf']*tw**3/12.0)]
    A = sum(a for a, _, _ in parts); yc = sum(a*y for a, y, _ in parts)/A; I = sum(i + a*(y-yc)**2 for a, y, i in parts)
    return A, yc, I
def viga_casco(adopt, x=9.75, zona='E3', tcub=5.0):
    """Modulo y momento de inercia de la seccion maestra (x = 9,75 m = D medido a mitad de L) con chapa + longitudinales adoptados (A3: LF1,3,4,6 + vagras LF2,LF5 + quillote; 3 LS por banda; LC1-LC6)."""
    g = geo(x); tb = adopt[('fondo', zona)]; ts = adopt[('costado', zona)]; tc = tcub
    parts = []   # (A cm2, z m, I_propia cm2 m2)
    def plate(y0, z0, y1, z1, t):
        ln = math.hypot(y1-y0, z1-z0); A = t*ln*10.0      # t mm x ln m = 1e-3 m2 = 10 cm2
        return (2*A, 0.5*(z0+z1), 2*A*(z1-z0)**2/12.0)       # ambas bandas
    parts.append(plate(0, g['zk'], g['hc'], g['zc'], tb)); parts.append(plate(g['hc'], g['zc'], g['hd'], g['zd'], ts)); parts.append(plate(0, g['zd'], g['hd'], g['zd'], tc))
    def stiff(pf, z_plate, dz_dir, n):
        A, yc, I = perfil_props(pf); return (n*A/100.0, z_plate + dz_dir*yc/1000.0, 0.0)
    # fondo: ordinarios LF1,3,4,6 (ambas bandas) + vagras LF2,LF5 (ambas) + quillote (1)
    pf = adopt[('lf', zona)][1]; pv = adopt[('vg', zona)][1]
    for y in (0.30, 0.90, 1.20, 1.80):
        z = g['zk'] + (g['zc']-g['zk'])*min(y, g['hc'])/g['hc']; parts.append(stiff(pf, z, 1.0, 2))
    for y in (0.65, 1.55):
        z = g['zk'] + (g['zc']-g['zk'])*min(y, g['hc'])/g['hc']; parts.append(stiff(pv, z, 1.0, 2))
    parts.append(stiff(pv, g['zk'], 1.0, 1))
    pl = adopt[('ls', zona)][1]
    for fr in (0.25, 0.5, 0.75): parts.append(stiff(pl, g['zc'] + fr*(g['zd']-g['zc']), 0.0, 2))
    pc = adopt[('lc', zona)][1]
    for y in (0.4, 0.8, 1.2, 1.6, 2.0, 2.4): parts.append(stiff(pc, g['zd'], -1.0, 2))
    A = sum(a for a, _, _ in parts); zn = sum(a*z for a, z, _ in parts)/A; Ii = sum(i + a*(z-zn)**2 for a, z, i in parts)    # cm2 m2
    SMd = Ii/(g['zd']-zn); SMb = Ii/(zn-g['zk'])
    return dict(A_cm2=A, zNA=zn, I_cm2m2=Ii, SM_deck=SMd, SM_bottom=SMb, g=g)
def pandeo_chapa(s_mm, l_mm, t, SM_A, SM_R, mat='5083-H116', Q=None):
    """3-2-3/1.5.1: sE = 0,9 m1 E (t/s)^2 (m1 = 4 longitudinal, s'=s ; l>=s) ; sc = sE si sE <= 0,5 sy ; sa = fp/(C Q) SM_R/SM_A (fp 175 N/mm2, C 0,9) [piso de 1.5.1(c)]."""
    Q = Q or R.Q_alu(mat); sy = R.MAT[mat]['sy_u']; m1 = 4.0   # SM_R y Q DEBEN ser del mismo material (el cociente SM_R/Q no depende de Q)
    sE = 0.9*m1*R.E_AL*(t/s_mm)**2; sc = sE if sE <= 0.5*sy else sy*(1-sy/(4*sE))
    sa = 175.0/(0.9*Q)*SM_R/SM_A
    return sE, sc, sa

def correr_todo():
    nmin, nmax = R.ncg_limites()   # nmin = n_cg BASE segun el servicio (v14.1: costero 2,50 g; modo 'minimo' = v14 1,424 g)
    esc = {'A': (nmin, 'uno'), 'B': (nmin, 'piso'), 'C': (nmax, 'uno'), 'D': (nmax, 'piso')}
    res = {k: total(*v) for k, v in esc.items()}
    return esc, res
if __name__ == '__main__':
    buf = io.StringIO()
    def P(*a):
        s = ' '.join(str(x) for x in a); print(s); print(s, file=buf)
    esc, res = correr_todo(); A = res['A']
    P('== ABS HSC 2013 Part 3 - ESCANTILLONADO (A3-171 disposicion; ESCENARIO A = ADOPTADO) ==')
    P(f"Escenarios: A n_cg {esc['A'][0]:.2f} g, FD=FV=1,0 (ADOPTADO) | B n_cg {esc['B'][0]:.2f}, FD piso Tabla 2 | C n_cg {esc['C'][0]:.2f} (techo), FD=1 | D techo, FD piso")
    P('\n-- Miembros (escenario A) --')
    hdr = ('clase', 'zona', 'x', 'mat', 'caso', 'p_kPa', 's_mm', 'l_mm', 'sigma_a', 'req', 'adopt', 'prov', 'kg_m', 'nota')
    allrows = A['rows'] + A['bh'] + A['tq'] + [A['esp']] + A['cas']
    w = csv.writer(open(os.path.join(OUT, 'c3_abs_miembros.csv'), 'w', newline='', encoding='utf-8')); w.writerow(hdr)
    for r in allrows:
        w.writerow([r.get('clase'), r.get('zona'), r.get('x'), r.get('mat'), r.get('caso', ''), f"{r.get('p', 0):.1f}", f"{r.get('s_mm', 0):.0f}", f"{r.get('l_mm', 0):.0f}", f"{r.get('sigma_a', 0):.1f}", f"{r.get('req', 0):.2f}", r.get('adopt'),
                    f"{r['prov']:.1f}" if r.get('prov') else '', f"{r['kgm']:.2f}" if r.get('kgm') else '', r.get('nota', '')])
        P(f"{r['clase']:34s} {str(r['zona']):9s} p {r.get('p',0):6.1f} s {r.get('s_mm',0):6.0f} l {r.get('l_mm',0):6.0f} req {r.get('req',0):7.2f} -> {r.get('adopt')} {('(prov %.1f)' % r['prov']) if r.get('prov') else ''}")
    P('\n-- Espesores de chapa adoptados [mm] por zona y escenario --')
    for cl in ('fondo', 'costado', 'cubierta'):
        for k, r in res.items(): P(f"   {cl:8s} {k}: " + '  '.join(f"{z[0]}:{r['adopt'][(cl, z[0])]:.0f}" for z in ZONAS))
    P('\n-- Masa estructural por componente [kg] (A) --')
    for k, v in A['comp'].items(): P(f'   {k:26s} {v:9.1f}')
    P('\n-- Resumen por escenario --')
    wp = csv.writer(open(os.path.join(OUT, 'c3_abs_pesos.csv'), 'w', newline='', encoding='utf-8')); wp.writerow(['escenario', 'n_cg', 'FD', 'casco_t', 'casilla_t', 'banda_C0_10,9-14,3'])
    for k, r in res.items():
        P(f"Escenario {k}: n_cg {esc[k][0]:.2f} FD {esc[k][1]} -> CASCO {r['casco_kg']/1000:.2f} t (incluye reserva bancadas 0,25 t y 4 % accesorios) ; casilla {r['casilla_kg']/1000:.2f} t")
        wp.writerow([k, f'{esc[k][0]:.3f}', esc[k][1], f"{r['casco_kg']/1000:.3f}", f"{r['casilla_kg']/1000:.3f}", 'fuera (bajo 10,9 t)' if r['casco_kg']/1000 < 10.9 else 'dentro'])
    open(os.path.join(OUT, 'c3_abs_escantillones.txt'), 'w').write(buf.getvalue())
