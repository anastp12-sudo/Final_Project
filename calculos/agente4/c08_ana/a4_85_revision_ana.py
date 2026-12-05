"""A4-85..88: revision del casco de Ana y de la propuesta A3-113 (entrada fina + V profunda a proa).
Reproducir: cd calculos/agente4/c08_ana && python3 -I a4_85_revision_ana.py   (salida en salida_a4_85.txt). No modifica casco_params.json ni valores canonicos."""
import os, sys, copy, numpy as np
from dataclasses import replace
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.dirname(H); A3 = os.path.join(os.path.dirname(A4), 'agente3')
sys.path[:0] = [A3, A4]
import casco as C
from params import OPCION_B_21M
import potencia
L = []
def P(s=''): print(s); L.append(s)
base = C.cargar_params()
bC = ((0.0, 16.0), (0.25, 18.0), (0.50, 20.0), (0.75, 33.0), (0.95, 58.0), (1.04, 64.0))
bC30 = ((0.0, 16.0), (0.25, 18.0), (0.50, 20.0), (0.75, 30.0), (0.95, 55.0), (1.04, 62.0))
VAR = {'base': {}, 'A p_c1,3': dict(p_c=1.3), 'C beta33/58': dict(beta_pts=bC), 'D A+C': dict(p_c=1.3, beta_pts=bC), 'F A+beta30/55': dict(p_c=1.3, beta_pts=bC30)}
# estados de A4 (cierre v12 / propuesta A4-83): (Delta, LCG desde Ppp, KG)
EST = {'v12 (casillaje 2,935)': (34.673, 8.257, 1.860), 'A4-83 (casillaje 1,1)': (32.56, 8.141, 1.744)}
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=7.85 + 1.4, eta_G=0.97)
P('== A4-85 Trimado y GMt por variante (casco.py, mar 1,025). asiento: + = por popa; LCG-LCB en % Lw (+ = CG a proa de CB = por proa) ==')
for en, (D, lcg, kg) in EST.items():
    P(f'-- estado {en}: Delta {D} t, LCG {lcg}, KG {kg}')
    for nm, kw in VAR.items():
        p = copy.deepcopy(base)
        for k, v in kw.items(): setattr(p, k, v)
        c = C.Casco(p); T = c.calado_para_delta(D); h = c.hidrostaticas(T, 1.025, n=1601)
        dif = lcg - h['LCB']; trim_cm = -dif * D / h['MTC']          # MTC t.m/cm ; + popa cuando LCG<LCB
        fb = (p.D - T) * 1000
        P(f"{nm:14s} T {T:.3f} LCB {h['LCB']:.3f} ({h['LCB_Lw']:.3f} Lw) LCG-LCB {dif:+.3f} m = {100*dif/p.Lw:+.2f} % Lw -> asiento {trim_cm:+.1f} cm | KMt {h['KMt']:.3f} GMt {h['KMt']-kg:.2f} | Lw/BWL {h['Lwl']/h['bwl']:.2f} (BWL {h['bwl']:.2f}) | Awp {h['Awp']:.1f} S {h['S']:.1f}")
P('\n== A4-86 Resistencia: Savitsky (prismatico) NO ve la proa. Lo que SI cambia: LCG/Delta/KG. Ana via Savitsky solo como cota ==')
for en, (D, lcg, kg) in EST.items():
    s = potencia.savitsky_acotado(d0, D, lcg, kg)
    P(f"nuestro {en}: R_tot {s['R_tot_kN']:.1f} kN, tau {s['tau']:.2f}, Lk/Lw {s['Lk_Lw']:.2f}, PE {s['PE_kW']:.0f} kW  (la variante A/C/D no cambia b ni beta de popa -> mismo resultado Savitsky)")
for bb, be in ((3.95, 10.0), (3.95, 13.0)):
    dA = replace(d0, b=bb, beta=be, Lw=20.9, LOA=21.03)
    try:
        s = potencia.savitsky_acotado(dA, 34.673, 8.257 * 20.9 / 19.5, 1.86)   # LCG escalado por Lw (solo cota)
        P(f"Ana (b {bb}, beta {be}) Savitsky acotado: R_tot {s['R_tot_kN']:.1f} kN, tau {s['tau']:.2f}, Lk/Lw {s['Lk_Lw']:.2f}, acotado={s.get('acotado')}")
    except Exception as e: P(f'Ana b {bb} beta {be}: {e}')
P('Orden de magnitud entrada/V (NO Savitsky): A3 M-S 0,935-0,884 (+-30 %, Z fuera de rango); entrada 15,5->14,5 gr: -1 a -3 % de R (Delta semiangulo ~1 gr, dRw~ ~2-3 %/gr en semiplaneo, [EST] sin fuente directa; NPL F20: parente 11 gr)')
R0 = 41.5
for f, nom in ((0, 'sin credito'), (-0.03, '-3 %'), (-0.06, '-6 % (A3 techo)')):
    P(f"  R {R0*(1+f):.1f} kN -> MCR req {1038*(1+f*0.85):.0f} kW (aprox. 85 % de la R es hidrodinamica de casco; ref. MCR 1 038 kW cierre B)")
P('\n== A4-87 Seakeeping (F08 RAO, orden de magnitud) ==')
g = 9.80665
for nm, Lw in (('nuestro Lw 19,49', 19.49), ('Ana Lw 20,90', 20.90)):
    for A in (0.5, 1.0):
        P(f"{nm} A_ola {A} m: a_proa(RAO 43) {43*g*A/Lw:.1f} m/s2 = {43*A/Lw:.2f} g ; a_CG(RAO 17) {17*g*A/Lw:.1f} m/s2 = {17*A/Lw:.2f} g")
P('Factor de impacto (Savitsky-Brown 1976, NV en fuentes): (5/3 - beta/30): beta 27 ->' + f' {5/3-27/30:.3f}; 30 -> {5/3-30/30:.3f}; 33 -> {5/3-33/30:.3f}; 40 -> {5/3-40/30:.3f}  (cociente 33/27 = {(5/3-1.1)/(5/3-0.9):.2f})')
P('\n== A4-88 GMt de Ana (A3: KMt 2,78) ==')
KMt = 2.78; Dn = 34.673
for KG in (1.86, 1.95, 2.05):
    GM = KMt - KG
    for fs in (0.0, 0.10, 0.20):
        P(f"KG {KG:.2f} sup.libre {fs:.2f} -> GMt_fluido {GM-fs:.2f} m ; T_roll = 2*0.40*B/sqrt(GM) = {2*0.40*4.53/np.sqrt(max(GM-fs,1e-3)):.1f} s")
# escora por 8 practicos en banda: 8x0.09 t a y=1.8 m + viento (momento)
m_p = 8*0.095; y = 1.8; Mh = m_p*y
for nm, GM in (('nuestro 2,80', 2.80), ('Ana 0,92', 0.92)):
    th = np.degrees(np.arctan(Mh/(Dn*GM)))
    P(f"{nm}: escora por 8 personas a {y} m de crujia: {th:.1f} gr (GM_t {GM} m, Delta {Dn} t)")
open(os.path.join(H, 'salida_a4_85.txt'), 'w').write('\n'.join(L) + '\n')
