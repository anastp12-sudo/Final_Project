# -*- coding: utf-8 -*-
"""C5 ronda 3 (A3-245, v3 CONVENCIONAL): igual que c5_242_k1k9.py (v2) con pesos A3 v3 (c5_pesos_A3.json: +919 kg sin escape / +1 285 kg con escape y waterlift), 2 x DN100 del espejo, boca del escape a |y| 1,00, escapes/ventilaciones de BI1/BI2 y salida de aire de E3 como aberturas de K8. Escribe salida_c5/c5_245_k1k9.{txt,csv}. Reproducir: cd calculos/agente3 && PYTHONDONTWRITEBYTECODE=1 python3 c5_245_k1k9.py (~4 min)
(version 2) C5 ronda 2 (A3-242): igual que c5_232_k1k9.py con pesos A3 v2 (c5_pesos_A3.json: +797 kg sin escape / +997 kg con escape 200 kg) y la boca del escape (cuello de ganso, x 0,02-0,15, |y| 1,40+0,15, z 2,90) como abertura de K8. Escribe salida_c5/c5_245_k1k9.{txt,csv}. Reproducir: cd calculos/agente3 && PYTHONDONTWRITEBYTECODE=1 python3 c5_245_k1k9.py (~4 min)
(version 1) C5 (A3, A3-239): COPIA de c5_k1k9.py de A4 (agente4/c5_k1k9.py) con los pesos de A3 (salida_c5/c5_pesos_A3.json) y las 3 descargas del espejo como aberturas de K8; el motor de C1 es el de A4 sin modificar. Escribe salida_c5/c5_232_k1k9.{txt,csv}.
(original) C5 (A4): COPIA de c4_k1k9.py que lee c5_salida/c5_pesos.json (C4 v3.1 + C5 neto) y escribe c5_salida/c5_k1k9.{txt,csv}. Siempre con mastil v3 (1,6 m2 a z 7,0). Original: C4.5 (A4): ¿siguen cumpliendo K1-K9 de C1 con los pesos C4 v2 (+1,15 t absorbidos por el margen de 3,73 t) y el mastil nuevo (viento)?
Usa el MOTOR de C1 (c1_motor/: motor.py, c1_geom.py, c1_crit.py) SIN modificarlo: replica el bucle de c1_run.py (variante A: casco hasta cubierta, la que rige) con
  dKG_c = sum m (z - 1,75)/W_c ; dLCG_c = sum m (x - 8,78)/W_c ; dTCG_c = sum m y/W_c   (W_c igual: el margen absorbe; centro del margen x 8,78 z 1,75, arreglo_general.json)
y area de viento del mastil 1,5 m2 a z 7,0 (A4 conservador; antes 1,0 m2 a z 6,2). Control: 'C1ref'/'C5ref' sin cambios deben reproducir criterios_condiciones.csv.
Entradas: c4_salida/c4_pesos_v2.json (correr antes c4_rev_a3_seguridad.py), c1_salida/c1_condiciones_resumen.csv. Salida: c4_salida/c4_k1k9.txt, c4_k1k9.csv.
Reproducir: cd calculos/agente4 && python3 c4_k1k9.py   (~3-4 min, 4 procesos). Sin regresiones (R2 n/a)."""
import os, sys, csv, json, math
import numpy as np
from multiprocessing import Pool
HERE3 = os.path.dirname(os.path.abspath(__file__)); H = os.path.join(HERE3, '..', 'agente4'); MOT = os.path.join(H, 'c1_motor'); sys.path.insert(0, MOT); sys.path.insert(0, H)
import motor as MO, c1_geom as G, c1_crit as K
import c1_run as RUN
SAL = os.path.join(H, 'c4_salida')
TAG = os.environ.get('C4_TAG', '')   # '' = v2 (A4-206); 'v3' = cierre canonico A4-208+ (c4_pesos_v3.json)
SAL5 = os.path.join(HERE3, 'salida_c5'); W_ = json.load(open(os.path.join(SAL5, 'c5_pesos_A3.json')))
MAST = (1.6, 7.0)   # v3: tubo Ø193,7 (A4-209)
XM_, ZM_ = 8.78, 1.75
items = W_['items']
rows = list(csv.DictReader(open(os.path.join(H, 'c1_salida', 'c1_condiciones_resumen.csv'))))
old = {}
for r in csv.DictReader(open(os.path.join(MOT, 'salida', 'criterios_condiciones.csv'))):
    if r['var'] == 'A': old[(r['cond'], r['K'])] = r
def run_cond(arg):
    cid, W, LCG, T0 = arg
    RUN._init() if not RUN._G else None
    return RUN.curva((cid, 'A', W, LCG, T0))
if __name__ == '__main__':
    conds = []
    for r in rows:
        W = float(r['W']); dkg = sum(i['m']*(i['z']-ZM_) for i in items)/W; dlcg = sum(i['m']*(i['x']-XM_) for i in items)/W; dtcg = sum(i['m']*i['y'] for i in items)/W
        conds.append(dict(id=r['id'], nombre=r['nombre'], W=W, LCG=float(r['LCG'])+dlcg, TCG=float(r['TCG'])+dtcg, KG=float(r['KG'])+dkg, FS=float(r['FS_tm']), T=float(r['T']), dkg=dkg, dlcg=dlcg, dtcg=dtcg, ref=False, mast=MAST))
    for r in rows:
        if r['id'] in ('C1', 'C5', 'E3-C5'):
            conds.append(dict(id=r['id']+'ref', nombre='control sin cambios', W=float(r['W']), LCG=float(r['LCG']), TCG=float(r['TCG']), KG=float(r['KG']), FS=float(r['FS_tm']), T=float(r['T']), dkg=0, dlcg=0, dtcg=0, ref=True, mast=(1.0, 6.2)))
    with Pool(4, initializer=RUN._init) as pool:
        res = pool.map(run_cond, [(c['id'], c['W'], c['LCG'], c['T']) for c in conds], chunksize=1)
    RUN._init(); Ma, F = RUN._G['A'], RUN._G['F']; cc = F.c
    cur = {cid: q for cid, var, q in res}
    aber, sin_coord = G.aberturas()
    # v3 (A3-245): 2 x DN100 del espejo (sin la DN65 de BA3), cuello de ganso del escape a |y| 1,00, escapes DN40 y ventilaciones de BI1/BI2 (posiciones de A4-243), salida de aire de E3 (A3-248; las tomas E3_TOMA ya estan en aberturas_c1.csv)
    aber += [dict(id='C5_DESC_REFR_DN100 (espejo y 0,46 z 1,75)', clase='N', x0=0.0, x1=0.0, ymax=0.46, z=1.75, estado='A3-245', brazola=''), dict(id='C5_BOCA_ESCAPE_DN250 (cuello de ganso x 0,02-0,15 |y| 1,00(+0,15) z 2,90)', clase='N', x0=0.02, x1=0.15, ymax=1.15, z=2.90, estado='A4-246', brazola=''),
             dict(id='C5_BI1_ESC DN40 (x 0,35 y 0,58 z 2,90)', clase='N', x0=0.30, x1=0.45, ymax=0.60, z=2.90, estado='A4-243', brazola=''), dict(id='C5_BI1_VENT (x 1,2 y 0,8 z 3,00)', clase='N', x0=1.1, x1=1.3, ymax=0.80, z=3.00, estado='A4-243', brazola=''),
             dict(id='C5_BI2_ESC DN40 (x 15,3 y 0,67 z 3,10)', clase='N', x0=15.25, x1=15.35, ymax=0.67, z=3.10, estado='A4-243', brazola=''), dict(id='C5_BI2_VENT (x 15,0 y 0,9 z 3,15)', clase='N', x0=14.9, x1=15.1, ymax=0.90, z=3.15, estado='A4-243', brazola=''),
             dict(id='C5_E3_SALIDA_AIRE (cara de popa de la casilla x 7,50 |y| 0,50-1,45 z 3,55)', clase='N', x0=7.50, x1=7.50, ymax=1.45, z=3.55, estado='A3-248', brazola='')]
    xs_b = np.linspace(0.0, cc.x_top, 85); borde = [(float(x), float(cc.hd(x)), float(cc.zd(x))) for x in xs_b]
    L = []; CSV = []
    def P(s=''): print(s); L.append(s)
    P('== A4: K1-K9 de C1 con pesos C4 v2 (variante A, motor propio c1_motor) ==')
    P(f'Items C4 v2: {len(items)} partidas, neto {W_["masa_t"]*1000:+.0f} kg absorbido por el margen (W de cada condicion sin cambio). Viento del mastil nuevo 1,5 m2 a z 7,0.')
    resumen = []
    for cd in conds:
        cid = cd['id']; KGv = cd['KG'] + cd['FS']/cd['W']; cA = cur[cid]
        e0 = Ma.equilibrio(cd['W']/RUN.RHO, cd['LCG'], 0.0, guess=(cd['T'], 0.0)); h = Ma.hidro(e0['T'], e0['th']); GM = h['KMt'] - KGv
        a_borde = RUN.angulo_inundacion(Ma, cA, borde); th_deck = min(a for a in a_borde if a is not None)
        fl = {}
        for ab in aber:
            pts = [(ab['x0'], ab['ymax'], ab['z']), (ab['x1'], ab['ymax'], ab['z'])]
            ang = [a for a in RUN.angulo_inundacion(Ma, cA, pts) if a is not None]; fl[ab['id']] = (min(ang) if ang else None, ab['clase'])
        noest = [v[0] for k, v in fl.items() if v[1] in ('N', 'FALTA') and v[0] is not None]; th_f = min(noest) if noest else None
        Aw, zc_, Zw, det = G.viento(cc, e0['T'], e0['th'], mastil=cd['mast']); lw1 = 504.0*Aw*Zw/(1000*9.81*cd['W'])
        phi = np.array([q['phi'] for q in cA]); KN = np.array([q['KN'] for q in cA]); ph = np.radians(phi)
        gz = KN - KGv*np.sin(ph); tcg_a = abs(cd['TCG'])     # casco simetrico: la magnitud de la escora es la misma a una u otra banda
        gzt = gz - tcg_a*np.cos(ph)
        base = cid.replace('ref', '')
        wind = dict(lw1=lw1) if not base.startswith(('E', 'H', 'I')) else None
        Rk, v = K.evaluar(phi, gz, GM, th_f, th_deck, wind=wind, tcg=tcg_a)
        if base.startswith(('E', 'H')) or base == 'I1':
            pe = K.cruce_asc(phi, gzt, -1.0); ok9 = (pe is not None) and pe <= 5.0 and pe < th_deck
            Rk.append(('K9', 'Escora estatica', '<= 5 gr', (f'{pe:.2f} gr' if pe is not None else 'sin cruce'), 5.0-(pe if pe is not None else 99), ok9))
        K8ok = (th_f is None) or th_f >= 40.0
        Rk.append(('K8', 'thf', '>= 40 gr', f'thf {th_f:.1f}' if th_f else '>90', (th_f or 90)-40.0, K8ok))
        allok = all(k[5] for k in Rk)
        P(f'{cid:8s} KGv {KGv:.4f} (dKG {cd["dkg"]*100:+.2f} cm) LCG {cd["LCG"]:.4f} TCG {cd["TCG"]:+.4f} GMc {GM:.3f} T {e0["T"]:.4f} thf {th_f if th_f else 99:.1f} thcub {th_deck:.1f} lw1 {lw1*100:.2f} cm  K1-K9: {"CUMPLEN" if allok else "NO CUMPLE"}')
        for k, desc, ex, ob, mg, ok in Rk:
            o_ = old.get((base, k)); mo = float(o_['margen']) if o_ else None
            CSV.append(dict(cond=cid, K=k, exigido=ex, obtenido=ob, margen=round(float(mg), 4), margen_v14=mo if mo is not None else '', dmargen=round(float(mg)-mo, 4) if mo is not None else '', cumple='SI' if ok else 'NO'))
        resumen.append((cid, GM, allok, min(float(k[4]) for k in Rk if k[0] != 'K9')))
    P('\n== Control: condiciones sin cambios vs criterios_condiciones.csv (variante A) ==')
    for r in CSV:
        if r['cond'].endswith('ref'):
            P(f"  {r['cond']:7s} {r['K']}: margen recalculado {r['margen']:+.4f} vs publicado {r['margen_v14']}  (d {r['dmargen']})")
    P('\n== Diferencias por criterio (peor caso entre condiciones C4 v2 vs v14), K1-K9 ==')
    peor = {}
    for r in CSV:
        if r['cond'].endswith('ref') or r['dmargen'] == '': continue
        k = r['K']
        if k not in peor or r['dmargen'] < peor[k][0]: peor[k] = (r['dmargen'], r['cond'], r['margen'])
    for k, (d, cid, mg) in sorted(peor.items()): P(f'  {k}: mayor perdida de margen {d:+.4f} en {cid} (margen resultante {mg:+.4f})')
    nno = [r for r in CSV if r['cumple'] == 'NO' and not r['cond'].endswith('ref')]
    P(f'\nCriterios que NO cumplen en las {len([c for c in conds if not c["ref"]])} condiciones: {len(nno)} ' + ('; '.join(f"{r['cond']} {r['K']}" for r in nno) if nno else '(ninguno)'))
    old_no = [k for k, v in old.items() if v['cumple'] == 'NO']
    P(f'(v14: {len(old_no)} incumplimientos en la variante A: {old_no[:6]})')
    with open(os.path.join(SAL5, 'c5_245_k1k9.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(CSV[0].keys())); w.writeheader(); w.writerows(CSV)
    open(os.path.join(SAL5, 'c5_245_k1k9.txt'), 'w', encoding='utf-8').write('\n'.join(L))
