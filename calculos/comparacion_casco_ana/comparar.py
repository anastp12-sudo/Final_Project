"""Comparacion casco de Ana (IGES Maxsurf, contexto/material_ana/casco_ana/casco_3d_Ana.igs) vs casco C0 v14 (casco.py, p_c 1,3).
Mismos criterios para ambos: Delta de diseno v14 = 34,404 t (plena carga), rho 1,025, asiento 0, casco desnudo (sin tunel ni apendices).
Ana: envolvente Y(x,z) leida del IGES por calculos/agente3/c08_casco_ana.py (salida_c08/envolvente_ana.npz). Cubierta de Ana: plana en z 2,80 (no modelada).
Estabilidad: curva GZ por franjas horizontales (dz 5 mm) con escora, asiento fijo 0, casco estanco hasta la cubierta (sin casillaje), KGv comun.
Reproducir: python3 -I comparar.py  (desde esta carpeta)"""
import os, sys, json
import numpy as np
from dataclasses import replace
H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.abspath(os.path.join(H, '..', '..'))
sys.path.insert(0, os.path.join(R0, 'calculos/agente3')); sys.path.insert(0, os.path.join(R0, 'calculos/agente4'))
import casco as C
import potencia as POT
from params import OPCION_B_21M
from c0_muestra import load as muestra
L = []
def P(s=''): print(s); L.append(s)
RHO = 1.025; DELTA = 34.404; V0 = DELTA / RHO; KGV = 1.80; G = 9.80665
# ------------------------------------------------------------------ grillas Y(x,z) de ambos cascos
E = np.load(os.path.join(R0, 'calculos/agente3/salida_c08/envolvente_ana.npz'))
xa = float(E['xa']); XA = E['XS'] - xa; ZS = E['ZS']; YA = np.array(E['Y']); ZKA = E['ZK']; YCA = E['YC']; ZCA = E['ZC']
ok = ~np.isnan(ZKA); XA, YA, ZKA, YCA, ZCA = XA[ok], YA[ok], ZKA[ok], YCA[ok], ZCA[ok]
YA[ZS[None, :] < ZKA[:, None] - 1e-9] = 0.0
c = C.Casco()
XN = np.arange(0.0, c.x_top + 1e-9, 0.025)
YN = np.nan_to_num(np.array([c.semimanga(np.full(ZS.shape, x), ZS) for x in XN]))
DECK_A = np.full(len(XA), 2.80); DECK_N = np.array([float(c.zd(x)) for x in XN])
HULLS = {'Ana': (XA, YA, DECK_A), 'C0 v14': (XN, YN, DECK_N)}
dz = ZS[1] - ZS[0]
def carena(X, Y, d, phi_deg):
    """volumen y centro con superficie libre z cos(phi) - y sin(phi) = d (banda y+ se sumerge)."""
    ph = np.radians(phi_deg); s, co = np.sin(ph), np.cos(ph)
    Z = ZS[None, :]
    if abs(s) < 1e-9:
        lo = -Y; hi = np.where(Z <= d, Y, -Y)
    else:
        y0 = (Z * co - d) / s; lo = np.maximum(-Y, y0); hi = Y
    w = np.clip(hi - lo, 0, None); A = w * dz
    V = np.trapezoid(A.sum(1), X)
    yb = np.trapezoid((A * (hi + lo) / 2).sum(1), X) / V; zb = np.trapezoid((A * Z).sum(1), X) / V
    xb = np.trapezoid(A.sum(1) * X, X) / V
    return V, xb, yb, zb
def calado(X, Y, phi):
    from scipy.optimize import brentq
    return brentq(lambda d: carena(X, Y, d, phi)[0] - V0, -3, 4, xtol=1e-5)
def hidro(X, Y, T):
    V, xb, _, zb = carena(X, Y, T, 0)
    j = int(round(T / dz)); yw = Y[:, j]; Awp = np.trapezoid(2 * yw, X); LCF = np.trapezoid(2 * yw * X, X) / Awp
    IT = np.trapezoid(2 / 3 * yw ** 3, X); IL = np.trapezoid(2 * yw * (X - LCF) ** 2, X)
    wet = X[yw > 1e-3]; Lwl = wet.max() - wet.min(); bwl = 2 * yw.max()
    Am = np.array([2 * Y[i, :j + 1].sum() * dz for i in range(len(X))]); Amax = Am.max()
    return dict(T=T, V=V, LCB=xb, KB=zb, Awp=Awp, LCF=LCF, BMt=IT / V, KMt=zb + IT / V, BMl=IL / V, Lwl=Lwl, bwl=bwl, x0=wet.min(),
                CB=V / (Lwl * bwl * T), CP=V / (Amax * Lwl), CM=Amax / (bwl * T), CWP=Awp / (Lwl * bwl), MTC=DELTA * IL / V / (100 * Lwl), Amax=Amax)
res = {}
P(f'== Hidrostaticas a igual Delta = {DELTA} t (rho {RHO}, asiento 0, casco desnudo) ==')
for k, (X, Y, D) in HULLS.items():
    T = calado(X, Y, 0); h = hidro(X, Y, T); res[k] = h
for key, fmt in (('T', '.3f'), ('Lwl', '.2f'), ('bwl', '.3f'), ('V', '.2f'), ('LCB', '.3f'), ('KB', '.3f'), ('BMt', '.3f'), ('KMt', '.3f'), ('Awp', '.1f'), ('LCF', '.3f'), ('CB', '.3f'), ('CP', '.3f'), ('CM', '.3f'), ('CWP', '.3f'), ('MTC', '.3f')):
    P(f"  {key:5s} Ana {res['Ana'][key]:{fmt}}   C0 v14 {res['C0 v14'][key]:{fmt}}")
for k in res:
    h = res[k]; X, Y, D = HULLS[k]
    h['LCB_Lw'] = (h['LCB'] - h['x0']) / h['Lwl']
    h['Bmax'] = 2 * max(Y[i, ZS <= D[i] + 1e-9].max() for i in range(len(X)))
    yc = YCA if k == 'Ana' else np.array([float(c.hc(x)) for x in XN])
    sel = (X >= 0) & (X <= 0.6 * h['Lwl']); h['b_sav'] = float(np.nanmean(2 * yc[sel])); h['b_max'] = float(np.nanmax(2 * yc))
    h['Lw_b'] = h['Lwl'] / h['bwl']; h['Lw_bc'] = h['Lwl'] / h['b_max']; h['L_V13'] = h['Lwl'] / h['V'] ** (1 / 3); h['vsL'] = 21 / np.sqrt(h['Lwl'])
    P(f"  {k}: LCB/Lw {h['LCB_Lw']:.3f}; B max (cubierta) {h['Bmax']:.2f} m; b pantoque max {h['b_max']:.2f}, medio 0-0,6Lw {h['b_sav']:.2f} m")
# ------------------------------------------------------------------ estabilidad
P(f'\n== Curva GZ (KGv comun {KGV} m, asiento fijo 0, casco estanco hasta cubierta, sin casillaje) ==')
PH = np.arange(0, 61, 2.5)
for k, (X, Y, D) in HULLS.items():
    gz, de = [], None
    for ph in PH:
        d = calado(X, Y, ph); V, xb, yb, zb = carena(X, Y, d, ph)
        kn = yb * np.cos(np.radians(ph)) + zb * np.sin(np.radians(ph)); gz.append(kn)
    KN = np.array(gz); res[k]['KN'] = KN.tolist()
    # angulo de inmersion del canto de cubierta en la seccion media
    i = np.argmin(abs(X - res[k]['Lwl'] / 2)); jd = ZS <= D[i]; yd = Y[i, jd].max(); zdk = D[i]
    res[k]['phi_deck'] = float(np.degrees(np.arctan((zdk - res[k]['T']) / yd)))
def criterios(KN, KG):
    gz = KN - KG * np.sin(np.radians(PH)); r = np.radians(PH)
    area = lambda a, b: np.trapezoid(np.interp(np.linspace(a, b, 200), PH, gz), np.radians(np.linspace(a, b, 200)))
    GM = np.gradient(gz, r)[0]
    return dict(GZ30=float(np.interp(30, PH, gz)), phimax=float(PH[np.argmax(gz)]), GZmax=float(gz.max()), A030=area(0, 30), A3040=area(30, 40), A040=area(0, 40), gz=gz)
LIM = dict(GZ30=0.20, phimax=15, A030=0.055, A3040=0.030, A040=0.090)
for k in res:
    h = res[k]; KN = np.array(h['KN']); cr = criterios(KN, KGV); h['crit'] = {q: v for q, v in cr.items() if q != 'gz'}; h['gz'] = cr['gz'].tolist()
    GM0 = h['KMt'] - KGV
    P(f"  {k}: GM0 {GM0:.2f} m | GZ30 {cr['GZ30']:.3f} | phi GZmax {cr['phimax']:.1f} deg (GZmax {cr['GZmax']:.2f}) | A0-30 {cr['A030']:.3f} | A30-40 {cr['A3040']:.3f} | A0-40 {cr['A040']:.3f} | canto cubierta {h['phi_deck']:.1f} deg")
    # KG limite por criterio (K1-K6)
    from scipy.optimize import brentq
    lims = {}
    for q, lim in LIM.items():
        f = lambda kg: criterios(KN, kg)[q] - lim
        try: lims[q] = brentq(f, 0.5, 4.5)
        except ValueError: lims[q] = np.nan
    lims['GM015'] = h['KMt'] - 0.15
    h['KG_lim'] = lims
    P(f"     KG limite: " + ', '.join(f'{q} {v:.2f}' for q, v in lims.items()) + f"  -> gobierna {min(lims.values()):.2f} m (margen {min(lims.values()) - KGV:+.2f} m)")
# escora por 8 practicos (85 kg) agrupados en una banda a 0,5 m del canto (K9 <= 5 deg)
P('\n== Escora por 8 practicos x 85 kg agrupados en una banda (a 0,5 m del canto de cubierta en la seccion media) ==')
for k, (X, Y, D) in HULLS.items():
    i = np.argmin(abs(X - res[k]['Lwl'] / 2)); yd = Y[i, ZS <= D[i]].max(); M = 8 * 0.085 * (yd - 0.5)
    gz = np.array(res[k]['gz']); arm = M / DELTA * np.cos(np.radians(PH)); ph = np.interp(0, (gz - arm)[:8], PH[:8])
    res[k]['escora_8p'] = float(ph); P(f'  {k}: brazo {yd - 0.5:.2f} m, momento {M:.2f} t m -> escora {ph:.1f} deg (K9 <= 5 deg)')
# ------------------------------------------------------------------ resistencia (Savitsky acotado, potencia.py de A4)
P('\n== Resistencia a 21 kn: Savitsky acotado (potencia.savitsky_acotado de A4), mismos supuestos (eps 9,25 deg, apendices +12 %, aire igual) ==')
bet = {'Ana': None, 'C0 v14': None}
dr = json.load(open(os.path.join(R0, 'calculos/agente3/salida_c08/resumen_c08.json')))
for k in res:
    h = res[k]
    if k == 'Ana':
        xs_ = [0, .1, .25, .4, .5, .6, .75, .9, .95]; dra = [10.3, 11.6, 13.3, 16.4, 20.4, 25.8, 40.1, 68.0, 79.9]
    for lab, LCG in (('LCG = LCB (asiento estatico 0)', h['LCB']), ('LCG a 0,422 Lw desde Ppp (como v14: 8,226/19,5)', h['x0'] + 0.4218 * h['Lwl'])):
        if k == 'Ana': beta = float(np.interp((LCG - h['x0']) / h['Lwl'], xs_, dra))
        else: beta = float(c.beta(LCG))
        d = replace(OPCION_B_21M, Lw=h['Lwl'], b=h['b_sav'], beta=beta, eps_eje=9.25, T=1.55)
        s = POT.savitsky_acotado(d, DELTA, LCG, KGV)
        h.setdefault('sav', {})[lab] = dict(beta=beta, LCG=LCG, R=s['R_tot_kN'], PE=s['PE_kW'], tau=s['tau'], lam=s['lam'], acot=s['acotado'], Rl=s.get('R_tot_libre_kN', s['R_tot_kN']))
        P(f"  {k:7s} {lab:48s} LCG {LCG:.2f} b {h['b_sav']:.2f} beta {beta:.1f}: R {s['R_tot_kN']:.1f} kN, PE {s['PE_kW']:.0f} kW, tau {s['tau']:.2f}, lambda {s['lam']:.2f}, acotado {s['acotado']} (libre {s.get('R_tot_libre_kN', s['R_tot_kN']):.1f} kN)")
# ------------------------------------------------------------------ Ord. 4-17 y L/B de referencia
P('\n== Ordenanza 4-17 (4.3.1.3 / 4.3.3.1) a Delta de diseno ==')
for k in res:
    h = res[k]; P(f"  {k}: Lw/V^1/3 {h['L_V13']:.2f} (>4,2) | Lw/bwl {h['Lw_b']:.2f} | Lw/b pantoque max {h['Lw_bc']:.2f} (3<..<5) | v/sqrt(Lw) {h['vsL']:.2f} (>4)")
m = [r for r in muestra() if not r['excl'] and np.isfinite(r['LOA']) and np.isfinite(r['B']) and 15 <= r['LOA'] <= 23.5]
lb = np.array([r['LOA'] / r['B'] for r in m]); lwb = np.array([r['LWL'] / r['B'] for r in m if np.isfinite(r.get('LWL', np.nan))])
P(f"\n== LOA/B de la muestra de lanchas (c0_muestra, 15-23,5 m, n={len(lb)}): min {lb.min():.2f}, p10 {np.percentile(lb, 10):.2f}, mediana {np.median(lb):.2f}, p90 {np.percentile(lb, 90):.2f}, max {lb.max():.2f}")
for r in sorted(m, key=lambda r: r['LOA'] / r['B']): P(f"     {r['name'][:28]:28s} LOA {r['LOA']:5.2f} B {r['B']:4.2f} LOA/B {r['LOA'] / r['B']:.2f}")
for k in res: P(f"  {k}: LOA/B max = {21.0 / res[k]['Bmax']:.2f}")
json.dump({k: {q: v for q, v in h.items()} for k, h in res.items()}, open(os.path.join(H, 'comparacion.json'), 'w'), indent=1, default=float)
open(os.path.join(H, 'comparacion.txt'), 'w').write('\n'.join(L) + '\n')
# figura GZ
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8, 4.5))
for k, col in (('Ana', 'tab:red'), ('C0 v14', 'tab:blue')): ax.plot(PH, res[k]['gz'], color=col, label=f"{k} (GM0 {res[k]['KMt'] - KGV:.2f} m)")
ax.axhline(0.2, ls=':', color='k', lw=.8); ax.axvline(30, ls=':', color='k', lw=.8)
ax.set_xlabel('Escora [°]'); ax.set_ylabel('GZ [m]'); ax.set_title(f'Curva GZ a Δ {DELTA} t, KGv {KGV} m (casco hasta cubierta, asiento fijo)'); ax.grid(alpha=.3); ax.legend()
plt.tight_layout(); plt.savefig(os.path.join(H, 'gz_comparacion.png'), dpi=110)
