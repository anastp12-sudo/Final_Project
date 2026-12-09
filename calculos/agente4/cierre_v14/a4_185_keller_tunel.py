"""A4-185 (erratas A7 V14-22): COPIA de a4_175_helice_tunel_v14.py con UNA modificacion: T_SEV incluye el costo del tunel (x (1 + dR/R)). Todo lo demas igual.
Reproducir: cd calculos/agente4/cierre_v14 && python3 -I a4_185_keller_tunel.py -> salida/a4_185_keller_tunel.txt (los valores de a4_175 NO se tocan; comparar).
"""
"""A4-175  CIERRE v14 (parte 2): helice CON TUNEL (D 1,00, Z 5, Ae/A0, P/D, 770 rpm), Keller, serie B, costo del tunel en resistencia (eje expuesto REAL y rampa REAL de A3),
MCR, Vmax, Ord. 4-17 4.11, consumo y autonomia (300 MN + 20 %), decision d/D 3 % vs 4 % y alfa 12 gr vs 15 gr.
Reproducir: cd calculos/agente4/cierre_v14 && python3 -I a4_175_helice_tunel_v14.py (requiere salida/condiciones_v14.json de a4_174) -> salida/a4_175.txt, a4_175.json
Usa en SOLO LECTURA c2_180_geom.py, c2_187_tunel_geom.py (A3) y c2_comun/c2_modelo/c2_serieB (A4). Sin regresiones nuevas: serie B (Oosterveld; R2 no informado; Z 2-7, Ae/A0 0,30-1,05, P/D 0,5-1,4, Re_0,75R >= 2e6),
Keller (R2, n no informados; K bihelice [NV]: 0,2 cota / 0,1 Carlton), perdida por psi 0,25 %/gr [EST A4-30], penalidad de tunel [EST A4-33] => TODO absoluto es REFERENCIA / ORDEN DE MAGNITUD; se informan DIFERENCIAS entre opciones."""
import os, sys, math, json
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); A3 = os.path.join(A4, "..", "agente3"); SAL = os.path.join(H, "salida")
sys.path.insert(0, A4); sys.path.insert(0, A3)
import numpy as np
from dataclasses import replace
from scipy.optimize import brentq
import c2_180_geom as GM
from c2_187_tunel_geom import Tunel, CascoTunel
import c2_comun as K
K.PROP["C (P 0,85 NPL)"] = dict(w=-0.017, t=0.020, etaR=0.882)
from c2_modelo import *
import c2_serieB as B
import potencia
from params import OPCION_B_21M
CAN = "C (P 0,85 NPL)"; L = []
def P(s=""): print(s, flush=True); L.append(s)
RES = json.load(open(os.path.join(SAL, "condiciones_v14.json")))
Lw = 19.5; Y = 1.10; K_PSI = 0.0025; NR = 1900; MCR_INST = 1102.0; MCR_CAN = 1094.0; PBS_CAN = 956.0; SFOC = 0.215; RHO_G = 0.85; TANK = 4315.0; RS_V13_REAL = 1.031
w_, t_, eR_ = coef(21, CAN); VA = 21*K.KN*(1 - w_)
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=7.85 + 1.4, eta_G=0.97)
def sav(c): s = potencia.savitsky_acotado(d0, c["W"], c["LCG"], c["KG"]); return dict(R=s["R_tot_kN"], PE=s["PE_kW"], tau=s["tau"])
def psi_corr(psi): return 1 - K_PSI*psi
# ------------------------------------------------------------------ (1) RESISTENCIA RELATIVA por peso (Savitsky acotado, como A4-123)
P("="*120); P("A4-175  CIERRE v14: helice con tunel, resistencia, MCR, Vmax, 4.11, consumo y autonomia"); P("="*120)
P("\n(1) R relativa por el cambio de Delta / LCG / KG (Savitsky acotado, `potencia.savitsky_acotado`, b 5,15, beta 19,14; igual que A4-123). Referencia: C1 de C0 v13 (32,908; 8,193; 1,787).")
s0 = sav(dict(W=32.908, LCG=8.193, KG=1.787))
# control A4-123: motores reales sin margen (+1,10 t en x 7,75, z 1,299) -> factor 1,031 usado por A4-127/159/172
W2 = 32.908 + 1.10; L2 = (32.908*8.193 + 1.10*7.75)/W2; K2 = (32.908*1.787 + 1.10*1.299)/W2; scc = sav(dict(W=W2, LCG=L2, KG=K2))
P(f"   control A4-123/127: Delta {W2:.2f}, LCG {L2:.3f}, KG {K2:.3f} -> R {scc['R']:.2f} kN (ref {s0['R']:.2f}): x{scc['R']/s0['R']:.4f} (A4-127 usa 1,031)  tau {scc['tau']:.2f}")
SC = {}
for nm in ("V14", "V14C", "V14F"):
    c = RES[nm]["C1"]; s = sav(c); SC[nm] = dict(c1=c, R=s["R"], PE=s["PE"], tau=s["tau"], RS=s["R"]/s0["R"] * 1.0)
    P(f"   {nm:5s} C1: Delta {c['W']:.3f} LCG {c['LCG']:.3f} KG {c['KG']:.3f} -> R {s['R']:.2f} kN ({100*(s['R']/s0['R']-1):+.2f} % vs v13), PE {s['PE']:.0f} kW, tau {s['tau']:.2f} gr")
# RS aplicado (relativo a la curva R_tot(V) de A4-119, que es v13): RS14 = R/R_v13
RS_BASE = RS_V13_REAL
# ------------------------------------------------------------------ (2) geometria del tunel (A3, solo lectura) y costo de tunel
def tunel_caso(dd, alfa, brida_dz=0.03, p=0.15, c1=None, c7=None):
    Dt = 1.0*(1 + 2*dd); hub = GM.zfondo(GM.XH, Y) + (p - 0.5)*Dt; tun = Tunel(D=1.00, dD=dd, hub_z=hub, y=Y, x_full=1.85, alfa=alfa); c3 = CascoTunel(tun)
    zf = GM.ZF0 + brida_dz; eps = GM.eps_de(hub, zf); xfin = c3.x_fin()
    xs = np.arange(tun.x0, xfin, 0.01); plan = np.zeros_like(xs); slope = np.zeros_like(xs)
    for i, x in enumerate(xs):
        Q = c3.vacio_poly(x)
        if len(Q) < 3: continue
        zk, m = c3.fondo_linea(x); res = np.abs(zk + m*Q[:, 0] - Q[:, 1]); ii = np.argsort(res)[:2]; ya, yb = sorted(Q[ii, 0]); plan[i] = yb - ya; slope[i] = (yb - ya)*math.sqrt(1 + m*m)
    Apl = 2*np.trapezoid(plan, xs); Asl = 2*np.trapezoid(slope, xs); Vv = c3.volumen_vacio(0.95)["V"]
    zl = lambda x: hub + (x - GM.XH)*math.tan(math.radians(eps))
    xe = [x for x in np.arange(max(GM.XH + 0.05, xfin), GM.XF, 0.002) if zl(x) >= GM.zfondo(x, Y)][0]
    Lexp = (xe - GM.XH)/math.cos(math.radians(eps))
    g = dict(dd=dd, alfa=alfa, Dt=Dt, hub=hub, crown=tun.crown_z(0.5), eps=eps, xfin=xfin, rampa=xfin - 1.85, Apl=Apl, Asl=Asl, Vv=Vv, xe=xe, ze=zl(xe), Lexp=Lexp, hdin=GM.zfondo(GM.XH, Y) - hub)
    return g
def cf57(Re): return 0.075/(math.log10(Re) - 2)**2
def dshaft(psi_deg, Lsh, V=21.0, dsh=0.105):
    Vm = V*K.KN; q = 0.5*K.RHO*Vm**2; a = math.radians(psi_deg)
    return 2*q*(1.1*dsh*Lsh*math.sin(a)**3 + cf57(Vm*dsh/K.NU + 1)*math.pi*dsh*Lsh*math.cos(a))/1e3
EPS_P1B = GM.eps_de(0.0062, GM.ZF0)
P("\n(2) GEOMETRIA REAL del tunel (A3 `CascoTunel`: arco asimetrico recortado por el fondo en V) para d/D {3, 4 %} x alfa {12, 15 gr}; p 15 %, D 1,00; motor/brida elevada 0,03 m.")
P(f"{'d/D':>4s}{'alfa':>5s}{'D_t':>6s}{'hub z':>7s}{'cielo':>7s}{'eps':>6s}{'x_fin':>6s}{'rampa':>6s}{'A_plan m2':>10s}{'A_fondo m2':>10s}{'V_vacio':>8s}{'x_sal eje':>10s}{'L_exp m':>8s}")
GEO = {}
for dd in (0.03, 0.04):
    for al in (12.0, 15.0):
        g = tunel_caso(dd, al); GEO[(dd, al)] = g
        P(f"{100*dd:4.0f}{al:5.0f}{g['Dt']:6.3f}{g['hub']:7.4f}{g['crown']:7.4f}{g['eps']:6.2f}{g['xfin']:6.2f}{g['rampa']:6.2f}{g['Apl']:10.2f}{g['Asl']:10.2f}{g['Vv']:8.3f}{g['xe']:10.3f}{g['Lexp']:8.3f}")
P(f"   ref P1b sin tunel: eps {EPS_P1B:.2f}, eje expuesto 3,11 m (A3-182). A3-187 (d/D 3 %, brida sin elevar): eje expuesto 2,44 m, rampa 1,12, largo 2,97, vacio 0,411 (reproducido arriba con brida +0,03: L_exp 2,36 = A3-190).")
# ------------------------------------------------------------------ (3) diseno de helice y evaluacion, por escenario de pesos
EXTRA_F = 1.9
MOT = Motor("D16", 551, 1900)
def vmax(hel, i, pc, Rs):
    def g(V):
        e = estado(hel, V, CAN, psi_corr=pc, Rscale=Rs); ne = e["n_rpm"]*i
        return (MOT.P(min(ne, 1900.0)) - e["P_B"]) if ne <= 1900 else -1.0
    lo, hi = 19.0, 26.0
    for _ in range(50):
        m = 0.5*(lo + hi)
        if g(m) > 0: lo = m
        else: hi = m
    return lo
def paso(x): return math.ceil(x*20 - 1e-9)/20
def evaluar(nom, g, Z, AE, i, sc, dR_pct=0.0, D=1.00, psi_ang=None, KCAV=0.2, hC7=None):
    RS = sc["R"]/s0["R"]; T_SEV = (K.R_tot(21)*1.15*RS + EXTRA_F*RS)*(1 + dR_pct/100)*1e3/2/(1 - t_)   # A4-185: el empuje del servicio severo INCLUYE el costo del tunel (V14-22 de A7)
    nh = NR/i/60; pd = brentq(lambda p: float(B.KT(VA/(nh*D), p, AE, Z))*K.RHO*nh**2*D**4 - T_SEV, 0.5, 2.2); J = VA/(nh*D); hel = Helice(Z, AE, pd, D)
    e0 = J*hel.kt(J)/(2*np.pi*hel.kq(J)); psi = (g["eps"] + sc["tau"]) if psi_ang is None else psi_ang; pc = psi_corr(psi)
    hmin = min(g["hdin"], hC7) if hC7 is not None else g["hdin"]
    k1 = K.keller(T_SEV, D, Z, hmin, 0.1); k2 = K.keller(T_SEV, D, Z, hmin, 0.2)
    Rs_tot = RS*(1 + dR_pct/100)       # = RS*(1+dR); la curva R_tot(V) esta a Delta v13
    e21 = estado(hel, 21, CAN, psi_corr=pc, Rscale=Rs_tot)
    # MCR por razon de potencias respecto del canonico (B5-100 D 0,90 770 rpm, MCR 1 094 kW con RS 1,031, psi 13,8)
    PBc = e21["P_B"]; vm = vmax(hel, i, pc, Rs_tot)
    # canonico en la misma base: potencia al freno a 21 kn de B5-100 D0,90 con RS_BASE
    return dict(nom=nom, g=g, Z=Z, AE=AE, i=i, rpm=nh*60, D=D, pd=pd, J=J, e0=e0, psi=psi, pc=pc, T_SEV=T_SEV/1e3, k1=k1, k2=k2, RS=RS, Rs_tot=Rs_tot, PB21=PBc, n21=e21["n_rpm"], vm=vm, e21=e21, hel=hel,
                p411=100*PBc/551, n411=100*e21["n_rpm"]*i/1900, vtip=math.pi*D*nh*60/60*1.0, hmin=hmin)
# referencia canonica en la MISMA cadena (B5-100, D 0,90, P1b, RS 1,031) para formar la razon
class G0: pass
g_ref = dict(eps=EPS_P1B, hdin=0.0, hub=0.0062)
ref = evaluar("REF canonico P1b (B5-100 D 0,90, RS 1,031)", dict(eps=EPS_P1B, hdin=GM.zfondo(GM.XH, Y) - 0.0062), 5, 1.00, 2.467, dict(R=scc["R"], tau=3.89), D=0.90, psi_ang=13.8)
PB_REF = ref["PB21"]
P(f"\n(3) Referencia canonica (misma cadena): B5-100 D 0,90 P/D {ref['pd']:.3f} 770 rpm eta0 {ref['e0']:.4f}, psi 13,8, P_B(21 kn, calma, limpio) {PB_REF:.1f} kW <-> MCR canonica 1 094 kW, P_B servicio 956 kW (A4-127/159).")
def kpi(r, dRpct_total=None):
    f = r["PB21"]/PB_REF                       # razon de P_B a 21 kn respecto del canonico
    r["f"] = f; r["MCR"] = MCR_CAN*f; r["PBs"] = PBS_CAN*f; r["q"] = r["PBs"]*SFOC/RHO_G/21; r["aut"] = TANK/r["q"]; r["aut20"] = r["aut"]/1.2
    r["vs_inst"] = 100*(r["MCR"]/MCR_INST - 1); return r
kpi(ref)
P(f"    control: f = 1 por construccion; MCR {ref['MCR']:.0f}; L/MN {ref['q']:.2f}; aut {ref['aut']:.0f}/{ref['aut20']:.0f} MN (A4: 11,50 L/MN, 375/313)")
# costo de tunel y eje, por escenario
def costo_tunel(g, sc, psi, Lexp=None):
    RT = K.R_tot(21)*sc["R"]/s0["R"]
    f = 0.5*g["Apl"]/84.7; dRs = 1.05*f*RT
    Lx = g["Lexp"] if Lexp is None else Lexp
    dsh = dshaft(psi, Lx) - dshaft(13.8, 3.11)
    return dict(f=f, RT=RT, dRs=dRs, dsh=dsh, dR=dRs + dsh, pct=100*(dRs + dsh)/RT, cota=100*dRs/RT, dRs_sc=dRs, A=g["Apl"])
# ------------------------------------------------------------------ (4) candidatos con tunel por escenario
PRT = []
def corre(esc, dd, al, Z, AE, i=2.467, Lexp_override=None, etiqueta="", dR_override=None):
    sc = SC[esc]; g = GEO[(dd, al)]; c7 = RES[esc]["C7"]; zw7 = c7["T"] + (Lw/2 - GM.XH)*math.tan(math.radians(c7["asiento_deg"])); hC7 = zw7 - g["hub"]
    psi = g["eps"] + sc["tau"]; ct = costo_tunel(g, sc, psi, Lexp_override)
    r = evaluar(f"{esc} d/D {100*dd:.0f} al {al:.0f} Z{Z} {AE:.2f}{etiqueta}", g, Z, AE, i, sc, ct["pct"] if dR_override is None else dR_override, psi_ang=psi, hC7=hC7); kpi(r); r["ct"] = ct; r["hC7"] = hC7; r["psi"] = psi; r["esc"] = esc; return r
P("\n(4) Costo del TUNEL en resistencia (modelo A4-33 [EST]: perdida de sustentacion f = 0,5 A_plan/84,7; dR_sust = 1,05 f R_tot; menos el CREDITO de eje expuesto = dshaft(psi, L_exp) - dshaft(13,8; 3,11 m) [Morison 1,1 + Cf ITTC-57; d_eje 0,105 m NV]).")
P(f"{'escenario / geom.':44s}{'A_plan':>7s}{'f %':>6s}{'dR sust kN':>11s}{'L_exp':>7s}{'psi':>6s}{'dD_eje kN':>10s}{'dR neta kN':>11s}{'dR/R %':>7s}{'cota s/credito %':>17s}{'credito A4-172 (1,3 m)':>23s}")
for esc in ("V14C",):
    for (dd, al) in GEO:
        g = GEO[(dd, al)]; sc = SC[esc]; psi = g["eps"] + sc["tau"]; ct = costo_tunel(g, sc, psi)
        cred13 = dshaft(psi, 1.30) - dshaft(13.8, 3.11)
        P(f"{esc+' d/D %d %% alfa %d'%(100*dd, al):44s}{g['Apl']:7.2f}{100*ct['f']:6.2f}{ct['dRs']:11.3f}{g['Lexp']:7.2f}{psi:6.2f}{ct['dsh']:10.3f}{ct['dR']:11.3f}{ct['pct']:7.2f}{ct['cota']:17.2f}{cred13:23.3f}")
P("    Banda del costo neto [EST]: sin credito (cota superior) +2,3...2,4 %; con credito 2,36-2,44 m: ver columna dR/R; con credito 1,3 m (A4-172, DESCARTADO por A3-187): menor. Ellis/Borda (+21...43 %, Fn_V 3-4, casco de planeo) NO aplicable (Fn_V 1,93).")
# ------------------------------------------------------------------ (5) candidatos
P("\n(5) CANDIDATOS CON TUNEL por escenario de pesos. Z/Ae-A0 y P/D de serie B (referencia). K Keller 0,2 = cota [NV]; 0,1 = Carlton [NV].")
P(f"{'candidato':34s}{'D':>5s}{'Z':>3s}{'AE':>5s}{'P/D':>6s}{'J':>6s}{'rpm':>5s}{'Vtip':>5s}{'eta0':>7s}{'psi':>6s}{'dR%':>5s}{'T sev kN':>9s}{'Kel0,2':>7s}{'Kel0,1':>7s}{'MCR kW':>7s}{'vs1102':>7s}{'Vmax':>6s}{'4.11 %':>7s}{'PBs kW':>7s}{'L/MN':>6s}{'aut MN':>7s}{'/1,2':>6s}")
CAND = []
for esc in ("V14C", "V14", "V14F"):
    for (dd, al, Z, AE) in ((0.04, 12.0, 5, 0.90), (0.04, 12.0, 5, 0.85), (0.03, 12.0, 5, 0.90), (0.04, 15.0, 5, 0.90), (0.04, 12.0, 4, 0.90)):
        r = corre(esc, dd, al, Z, AE); CAND.append(r)
        P(f"{esc+' d/D%d a%d Z%d %.2f'%(100*dd, al, Z, AE):34s}{r['D']:5.2f}{Z:3d}{AE:5.2f}{r['pd']:6.3f}{r['J']:6.3f}{r['rpm']:5.0f}{math.pi*r['D']*r['rpm']/60:5.1f}{r['e0']:7.4f}{r['psi']:6.2f}{r['ct']['pct']:5.2f}{r['T_SEV']:9.2f}{r['k2']:7.3f}{r['k1']:7.3f}{r['MCR']:7.0f}{r['vs_inst']:+6.1f}%{r['vm']:6.2f}{r['p411']:7.1f}{r['PBs']:7.0f}{r['q']:6.2f}{r['aut']:7.0f}{r['aut20']:6.0f}")
# adoptado
ADOP = [r for r in CAND if r["esc"] == "V14C" and r["g"]["dd"] == 0.04 and r["g"]["alfa"] == 12.0 and r["Z"] == 5 and abs(r["AE"] - 0.90) < 1e-9][0]
P("\n    Serie B: Z 5 (2-7), Ae/A0 0,90 (0,30-1,05), P/D %.3f (0,5-1,4), J %.3f; Re_0,75R ~ %.1e (>= 2e6): EN RANGO." % (ADOP["pd"], ADOP["J"], 1.964*ADOP["AE"]*ADOP["D"]/ADOP["Z"]*math.sqrt(VA**2 + (0.75*math.pi*ADOP["rpm"]/60*ADOP["D"])**2)/K.NU))
P("    Sensibilidades de Keller (K 0,2): hub +-0,02 m; T_sev +-5 %: ")
for dz in (-0.02, 0.0, 0.02):
    for fT in (0.95, 1.0, 1.05):
        h_ = ADOP["g"]["hdin"] - dz; kk = K.keller(ADOP["T_SEV"]*1e3*fT, 1.00, 5, min(h_, ADOP["hC7"] - dz), 0.2)
        P(f"      hub {dz:+.2f} m, T {fT:.2f}: Ae/A0 Keller {kk:.3f}  {'cubre 0,90' if kk <= 0.90 else 'NO cubre 0,90'}")
# Z 5 / 4: arco
for (dd, al) in ((0.04, 12.0),):
    g = GEO[(dd, al)]; hh = g["crown"] - GM.zfondo(GM.XH, Y); Rt = g["Dt"]/2; phi2 = 2*math.degrees(math.acos((Rt - hh)/Rt)); P(f"    Arco del tunel en el plano de la helice: 2phi {phi2:.0f} gr (hh {hh:.3f} m sobre el fondo local); 2phi Z/360 = {phi2*5/360:.2f} (Z 5; fraccion {(phi2*5/360)%1:.2f}) / {phi2*4/360:.2f} (Z 4; fraccion {(phi2*4/360)%1:.2f}): Blount 3.3 exige que no entre y salga una pala a la vez -> fraccion lejos de 0")
# ------------------------------------------------------------------ (6) criterio de decision d/D y alfa
P("\n(6) DECISION d/D (3 % vs 4 %) y alfa (12 vs 15 gr) con los numeros de A3 (CascoTunel) y de A4:")
for (dd, al) in GEO:
    g = GEO[(dd, al)]; r = corre("V14C", dd, al, 5, 0.90)
    P(f"   d/D {100*dd:.0f} % alfa {al:.0f}: huelgo nominal {1000*dd:.0f} mm (tolerancia techo +-10 mm -> minimo {1000*dd-10:.0f} mm = {100*(dd-0.01):.0f} % D); vacio {g['Vv']:.3f} m3; largo {g['xfin']:.2f} m; A_fondo {g['Asl']:.2f} m2; hub {g['hub']:.3f}; eps {g['eps']:.2f}; Keller0,2 {r['k2']:.3f}; MCR {r['MCR']:.0f} ({r['vs_inst']:+.1f} %); costo tunel {r['ct']['pct']:+.2f} % R; eta0 {r['e0']:.4f}; L/MN {r['q']:.2f}")
VOL_D = 34.404/1.025; FNV = lambda v: v*K.KN/math.sqrt(9.80665*VOL_D**(1/3))
P(f"   Blount (F17): eficiencia Fig. 7: ~3 % a d/D 3 %, despreciable para d/D > 4 %; presiones K_P3 (Fig. 8, lectura grafica): 0,17-0,39 a d/D 1 % -> 0,10-0,23 a 7 % (~ -6,8 %/punto de d/D respecto del valor a 1 %: 3 % -> 4 % baja ~8 % [EST]); techo <= 15 gr para Fn_V <= 2,5, 'menor a mayor velocidad'. Fn_V = {FNV(21):.2f} (21 kn) / {FNV(ADOP['vm']):.2f} (Vmax {ADOP['vm']:.1f} kn).")
a = ADOP; mcr_av = 1.15*MCR_INST/a["MCR"] - 1
P(f"\n(7) ADOPTADO (propuesta): V14C d/D 4 %, alfa 12 gr, D 1,00, Z 5, Ae/A0 0,90, P/D {a['pd']:.3f}, 770 rpm. MCR req {a['MCR']:.0f} kW ({a['vs_inst']:+.1f} % vs 1 102); margen de servicio DISPONIBLE = 1,15 x 1102/MCR - 1 = {100*mcr_av:.1f} % (diseno 15 %); 4.11: P_B(21 kn) = {a['p411']:.1f} % de 551 kW (<= 90 %); Vmax {a['vm']:.2f} kn; P_B serv {a['PBs']:.0f} kW; {a['q']:.2f} L/MN; autonomia {a['aut']:.0f} MN ({a['aut20']:.0f} MN con reserva 20 %); necesario 300 MN x 1,2 = 360 MN -> margen {100*(a['aut']/360-1):+.1f} %.")

# ------------------------------------------------------------------ (8) velocidad al 90 % MCR, sensibilidades, cavitacion, otros
a = ADOP; pc = a["pc"]; hel = a["hel"]
def PB_de_V(V, fR=1.0): return estado(hel, V, CAN, psi_corr=pc, Rscale=a["Rs_tot"]*fR)["P_B"]
f90 = 0.90*MCR_INST/2
v90 = brentq(lambda V: PB_de_V(V) - f90, 18, 26); v90s = brentq(lambda V: PB_de_V(V, 1.15) - f90, 16, 26)
P(f"\n(8) Ord. 4-17 4.11 (a 90 % de la MCR instalada, 2 x 551 kW, P_B por helice {f90:.0f} kW): V = {v90:.2f} kn en calma/limpio; {v90s:.2f} kn con +15 % de resistencia de servicio ({'CUMPLE >= 21' if v90s >= 21 else 'NO CUMPLE'}). P_B a 21 kn = {a['p411']:.1f} % de 551 kW; n_helice a 21 kn {a['n21']:.0f} rpm ({a['n411']:.1f} % de 1 900 rpm del motor); Vmax con envolvente [EST] {a['vm']:.2f} kn.")
for nom, kw in (("costo de tunel cota SIN credito de eje (+%.2f %%)" % corre("V14C", 0.04, 12.0, 5, 0.90)["ct"]["cota"], dict(dR_override=corre("V14C", 0.04, 12.0, 5, 0.90)["ct"]["cota"])), ("tunel sin costo (0 %)", dict(dR_override=0.0)), ("eje expuesto 2,44 m (brida sin elevar)", dict(Lexp_override=2.44))):
    r = corre("V14C", 0.04, 12.0, 5, 0.90, **kw)
    P(f"   sensibilidad {nom:55s}: MCR {r['MCR']:.0f} kW ({r['vs_inst']:+.1f} %), {r['q']:.2f} L/MN, autonomia {r['aut']:.0f} / {r['aut20']:.0f} MN")
hmin = a["hmin"]; p0 = K.PATM + K.RHO*K.G*hmin - K.PV; VR2 = VA**2 + (0.7*math.pi*a["rpm"]/60*a["D"])**2; sg = p0/(0.5*K.RHO*VR2)
Ap = a["AE"]*math.pi/4*a["D"]**2*(1.067 - 0.229*a["pd"]); tc = a["T_SEV"]*1e3/(Ap*0.5*K.RHO*VR2)
P(f"   Cavitacion (referencia): h_min {hmin:.3f} m (dinamica bajo el fondo; C7 estatica {a['hC7']:.3f} m), sigma_0,7R {sg:.3f}, tau_c {tc:.3f} (T severo/helice; A_P/A_D = 1,067-0,229 P/D [F46]); sin diagrama de Burrill/Gawn [NV]: solo para cotejo por A2. Keller K 0,2 -> {a['k2']:.3f} (margen {100*(0.90/a['k2']-1):.1f} % bajo 0,90); K 0,1 -> {a['k1']:.3f}.")
P(f"   Reserva real de combustible a 21 kn: 4 315 L / (300 MN x {a['q']:.2f} L/MN) - 1 = {100*(TANK/(300*a['q'])-1):.1f} % (exigido 20 %).")
P(f"   Tnav (calado de navegacion = ZW(hub) - (hub - D/2 cos eps)) V14C C1: {RES['V14C']['C1']['T'] + (Lw/2 - GM.XH)*math.tan(math.radians(RES['V14C']['C1']['asiento_deg'])) - (a['g']['hub'] - 0.5*math.cos(math.radians(a['g']['eps']))):.3f} m; cielo del tunel bajo la flotacion C7: {a['g']['crown'] - 0 and (RES['V14C']['C7']['T'] + (Lw/2 - GM.XH)*math.tan(math.radians(RES['V14C']['C7']['asiento_deg'])) - a['g']['crown']):.3f} m (>= 0,05 exigido); bajo C1 {(RES['V14C']['C1']['T'] + (Lw/2 - GM.XH)*math.tan(math.radians(RES['V14C']['C1']['asiento_deg'])) - a['g']['crown']):.3f} m.")
json.dump(dict(adop={k: (v if not isinstance(v, (dict,)) else None) for k, v in ADOP.items() if k in ("pd", "J", "e0", "psi", "k1", "k2", "MCR", "PBs", "q", "aut", "aut20", "vm", "p411", "n411", "T_SEV", "hC7", "RS", "f", "rpm")},
               geo={f"{k[0]}_{k[1]}": {a: b for a, b in v.items()} for k, v in GEO.items()}, cand=[{a: b for a, b in r.items() if a in ("nom", "pd", "MCR", "q", "aut", "aut20", "vm", "p411", "k1", "k2", "e0", "psi", "esc")} for r in CAND],
               ref=dict(PB=PB_REF), s0=s0, SC={k: {a: b for a, b in v.items() if a != "c1"} for k, v in SC.items()}), open(os.path.join(SAL, "a4_185_keller_tunel.json"), "w"), indent=1, default=float)
open(os.path.join(SAL, "a4_185_keller_tunel.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
