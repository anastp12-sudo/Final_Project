"""A4-172  Diseno propulsivo CONVENCIONAL con ejes paralelos a crujia (y +-1,10): SIN y CON tunel parcial.
Reproducir: cd calculos/agente4/cierre_v14 && python3 -I a4_172_propulsion_convencional.py -> salida/a4_172.txt
Usa en SOLO LECTURA: calculos/agente3/c2_180_geom.py (geometria 3D, A3) y c2_comun/c2_modelo/c2_serieB (A4). Sin regresiones nuevas:
serie B (Oosterveld, R2 no informado, Z 2-7, Ae/A0 0,30-1,05, P/D 0,5-1,4), Keller (R2/n no informados), perdida por inclinacion 0,25 %/gr [EST A4-30] y
penalidad de tunel [EST] => TODO lo absoluto es referencia / orden de magnitud; se informan DIFERENCIAS entre opciones (CLAUDE.md, regla de regresiones).
Restricciones 'convencionales' (Ana 2026-12-08): Z 4-5, Ae/A0 <= 0,90 (hasta 0,95 solo con justificacion), P/D 0,8-1,3, eps <= 10 gr, huelgo punta-casco 0,15-0,20 D."""
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); A4 = os.path.join(H, ".."); A3 = os.path.join(A4, "..", "agente3"); SAL = os.path.join(H, "salida"); os.makedirs(SAL, exist_ok=True)
sys.path.insert(0, A4); sys.path.insert(0, A3)
import numpy as np
from scipy.optimize import brentq
import c2_180_geom as GM
import c2_comun as K
K.PROP["C (P 0,85 NPL)"] = dict(w=-0.017, t=0.020, etaR=0.882)
from c2_modelo import *
import c2_serieB as B
CAN = "C (P 0,85 NPL)"
L = []
def P(s=""): print(s); L.append(s)
RS = 1.031; EXTRA = 1.9 * RS; K_PSI = 0.0025
NR, PR = 1900, 551; MCR_INST = 1102.0; MCR_CAN = 1094.0; PBS_CAN = 956.0; SFOC = 0.215; RHO_G = 0.85; TANK = 4315.0
w_, t_, eR_ = coef(21, CAN); VA = 21 * K.KN * (1 - w_)
T_SEV = (K.R_tot(21) * 1.15 * RS + EXTRA) * 1e3 / 2 / (1 - t_)
EPS_MAX = 10.0; HUB_MIN = GM.ZF0 - math.tan(math.radians(EPS_MAX)) * (GM.XF - GM.XH)
def psi_corr(psi): return 1 - K_PSI * psi
def disena(D, AE, Z, i):
    nh = NR / i / 60
    pd = brentq(lambda p: float(B.KT(VA / (nh * D), p, AE, Z)) * K.RHO * nh**2 * D**4 - T_SEV, 0.5, 2.2)
    J = VA / (nh * D); h = Helice(Z, AE, pd, D)
    return h, J, J * h.kt(J) / (2 * np.pi * h.kq(J)), nh * 60
_, _, E_CAN, _ = disena(0.90, 1.00, 5, 2.467); PC_CAN = psi_corr(13.8)
def ae_keller(D, Z, h, Kk): return K.keller(T_SEV, D, Z, h, Kk)
def paso(x): return math.ceil(x * 20 - 1e-9) / 20
ZW1, ZW7 = GM.ZW["C1"], GM.ZW["C7"]

P("=" * 118); P("A4-172  Propulsion convencional con ejes paralelos (y +-1,10): SIN y CON tunel"); P("=" * 118)
P(f"Datos: T servicio severo/helice {T_SEV/1e3:.2f} kN, V_A {VA:.2f} m/s (w {w_}), brida ZF (6,5; 1,10; {GM.ZF0}), hub x {GM.XH}; flotacion local en x 1,30: C1 {ZW1:.3f} m, C7 {ZW7:.3f} m (A3).")
P(f"Limite eps <= {EPS_MAX} gr (ZF 2050 A 10 gr) => hub z >= {HUB_MIN:.4f} m. Referencia canonica: B5-100 D 0,90 i 2,467 770 rpm, eta0 libre {E_CAN:.4f}, MCR 1 094 kW.")

# ------------------------------------------------------------------ (1) SIN TUNEL: D maximo alojable
P("\n(1) SIN TUNEL: D max alojable (hub bajo la brida, eps <= 10 gr) segun huelgo punta-casco k (Gerr F19 0,15-0,20 D)")
P(f"{'D':>5s}{'k':>6s}{'hub z':>8s}{'eps':>7s}{'ok eps':>7s}{'huelgo m':>9s}{'Tnav C1':>8s}{'cobC1/D':>8s}{'cobC7/D':>8s}{'h din':>7s}{'h C7':>7s}{'psi':>7s}")
SIN = {}
def geom_sin(D, k, y=1.10):
    zh = GM.hub_para(D, k, y, zf=GM.ZF0); e = GM.eps_de(zh, GM.ZF0)
    disc = GM.disco(D, zh, e, y); ztop = disc[:, 2].max(); zbot = disc[:, 2].min(); xt = disc[np.argmax(disc[:, 2]), 0]
    return dict(D=D, k=k, hub=zh, eps=e, ok=e <= EPS_MAX + 1e-9, huelgo=GM.huelgo(D, zh, e, y), Tnav=ZW1 - zbot, cob1=(ZW1 - ztop) / D, cob7=(ZW7 - ztop) / D,
                hdin=GM.zfondo(xt, y) - zh, hC7=ZW7 - zh, psi=GM.psi(e), zbot=zbot, ztop=ztop)
for D in (0.84, 0.88, 0.90, 0.92, 0.94, 0.96, 1.00):
    for k in (0.15, 0.175, 0.20):
        g = geom_sin(D, k); SIN[(D, k)] = g
        P(f"{D:5.2f}{k:6.3f}{g['hub']:8.3f}{g['eps']:7.2f}{'si' if g['ok'] else 'NO':>7s}{g['huelgo']:9.3f}{g['Tnav']:8.3f}{g['cob1']:8.2f}{g['cob7']:8.2f}{g['hdin']:7.3f}{g['hC7']:7.3f}{g['psi']:7.2f}")
Dmax = {}
for k in (0.15, 0.175, 0.20):
    lo, hi = 0.80, 1.20
    for _ in range(40):
        m = 0.5 * (lo + hi)
        if geom_sin(m, k)["ok"]: lo = m
        else: hi = m
    Dmax[k] = lo; P(f"   D max sin tunel con k {k}: {lo:.3f} m  (hub {geom_sin(lo,k)['hub']:.3f}, eps 10,00, Tnav C1 {geom_sin(lo,k)['Tnav']:.3f})")

# ------------------------------------------------------------------ (2) CON TUNEL: geometria
P("\n(2) CON TUNEL parcial (Blount F17): seccion circular concentrica, d/D 3 %, profundidad p (% de D_t) medida desde el fondo local en el plano del eje (x 1,30; y 1,10)")
P("    hub z = z_fondo(1,30; 1,10) + (p - 0,5) D_t ;  cielo (crown) z_c = hub + D_t/2 ;  D_t = D (1 + 2 d/D)")
ALFA = 12.0; XD = 0.55; DD = 0.03
def geom_tun(D, p, y=1.10):
    Dt = D * (1 + 2 * DD); zfo = GM.zfondo(GM.XH, y); zh = zfo + (p - 0.5) * Dt; zc = zh + Dt / 2
    e = GM.eps_de(zh, GM.ZF0); psi = GM.psi(e); zbot = zh - D / 2; ztop = zh + D / 2
    # exterior bajo el fondo
    hh = zc - zfo; Lin = hh / math.tan(math.radians(ALFA)); x_full = GM.XH + XD * D; x_ini = x_full + Lin
    # area en planta (cuerda a nivel del fondo, ancho), dos tuneles
    Rt = Dt / 2; ancho = 2 * math.sqrt(max(2 * Rt * hh - hh**2, 0)) if hh < Rt else Dt
    a_pl = 2 * ancho * (x_full + 0.5 * Lin)
    # eje expuesto: desde donde la linea del eje corta el cielo/rampa hasta el hub
    zeje = lambda x: zh + math.tan(math.radians(e)) * (x - GM.XH)
    xs = np.linspace(GM.XH, 6.5, 2000); zroof = lambda x: (zc if x <= x_full else max(zfo * 0 + GM.zfondo(x, y), zc - (x - x_full) * math.tan(math.radians(ALFA))))
    Lexp = 0.0
    for x in xs:
        if zeje(x) < zroof(x) - 0.0 and x < x_ini: Lexp = x - GM.XH
        else: break
    return dict(D=D, p=p, Dt=Dt, hub=zh, zc=zc, eps=e, psi=psi, Tnav=ZW1 - zbot, zbot=zbot, ztop=ztop, hh=hh, Lin=Lin, x_full=x_full, x_ini=x_ini, a_pl=a_pl,
                hdin=zfo - zh, hC7=ZW7 - zh, hC1=ZW1 - zh, cielo_C1=ZW1 - zc, cielo_C7=ZW7 - zc, Lexp=Lexp, zfo=zfo, d=DD * D, ancho=ancho)
P(f"{'D':>5s}{'p%':>5s}{'D_t':>6s}{'hub z':>7s}{'cielo z':>8s}{'eps':>6s}{'psi':>6s}{'Tnav C1':>8s}{'cielo-ZW C1':>12s}{'cielo-ZW C7':>12s}{'h din':>7s}{'h C7':>7s}{'x_full':>7s}{'x_ini':>7s}{'ancho':>6s}{'L_eje exp':>10s}")
TUN = {}
for D in (0.90, 0.95, 1.00, 1.05, 1.10):
    for p in (0.10, 0.15, 0.20, 0.30, 0.40):
        g = geom_tun(D, p); TUN[(D, p)] = g
        P(f"{D:5.2f}{100*p:5.0f}{g['Dt']:6.3f}{g['hub']:7.3f}{g['zc']:8.3f}{g['eps']:6.2f}{g['psi']:6.2f}{g['Tnav']:8.3f}{-g['cielo_C1']:12.3f}{-g['cielo_C7']:12.3f}{g['hdin']:7.3f}{g['hC7']:7.3f}{g['x_full']:7.2f}{g['x_ini']:7.2f}{g['ancho']:6.2f}{g['Lexp']:10.2f}")
P("   (cielo-ZW > 0: el cielo del tunel queda SOBRE la flotacion estatica -> tunel con aire a baja velocidad / ventilacion; <= 0: inundado. h din = z_fondo - hub; h C7 = ZW(C7) - hub.)")

# ------------------------------------------------------------------ (3) helice convencional: grilla
P("\n(3) Helice convencional (serie B, Z 4-5): Keller Ae/A0 min con K 0,1 / 0,2 [K bihelice NV: 0,2 = cota], T severo; Ae/A0 adoptado = paso 0,05 >= Keller(K 0,2, h MIN(din,C7)); i ZF 2050 A: 2,467 / 2,250* / 2,029")
P("   Criterio de aceptacion: Ae/A0 <= 0,90, P/D 0,8-1,3, Z 4-5, Ae/A0 >= Keller (K 0,2) [cubre cota] ; 'K0,1' = cubre solo K 0,1 (informativo).")
P(f"{'caso':>26s}{'Z':>3s}{'i':>6s}{'rpm':>5s}{'Vtip':>6s}{'Kel K0,1':>9s}{'Kel K0,2':>9s}{'Ae/A0':>6s}{'P/D':>6s}{'eta0 lib':>9s}{'psi':>6s}{'MCR kW':>7s}{'vs1102':>7s}{'ok_cav':>8s}{'ok_PD':>6s}")
def caso_helice(nom, g, Z, i, extra_R=1.0):
    h_min = min(g["hdin"], g["hC7"])
    k1, k2 = ae_keller(g["D"], Z, h_min, 0.1), ae_keller(g["D"], Z, h_min, 0.2)
    ae = paso(max(k2, 0.55)); ae_use = min(ae, 1.05)
    hel, J, e0, rpm = disena(g["D"], ae_use, Z, i)
    f = (E_CAN * PC_CAN) / (e0 * psi_corr(g["psi"])) * extra_R
    mcr = MCR_CAN * f
    return dict(nom=nom, g=g, Z=Z, i=i, rpm=rpm, vtip=math.pi * g["D"] * rpm / 60, k1=k1, k2=k2, ae=ae_use, ae_req=ae, pd=hel.PD, e0=e0, psi=g["psi"], mcr=mcr, f=f, hel=hel,
                ok_cav=(ae_use <= 0.90 + 1e-9 and ae_use >= k2 - 1e-9), ok_cav_K1=(ae_use <= 0.90 + 1e-9 and ae_use >= k1 - 1e-9), ok_pd=(0.8 <= hel.PD <= 1.3))
RES = []
def fila(r):
    P(f"{r['nom']:>26s}{r['Z']:3d}{r['i']:6.3f}{r['rpm']:5.0f}{r['vtip']:6.1f}{r['k1']:9.3f}{r['k2']:9.3f}{r['ae']:6.2f}{r['pd']:6.3f}{r['e0']:9.4f}{r['psi']:6.2f}{r['mcr']:7.0f}{100*(r['mcr']/MCR_INST-1):+6.1f}%{'K0,2' if r['ok_cav'] else ('K0,1' if r['ok_cav_K1'] else 'NO'):>8s}{'si' if r['ok_pd'] else 'NO':>6s}")
P("--- SIN tunel (k 0,175; D max con eps<=10):")
for D in (0.90, 0.92):
    g = SIN[(D, 0.175)] if (D, 0.175) in SIN else geom_sin(D, 0.175)
    for Z in (4, 5):
        for i in (2.467, 2.250, 2.029):
            r = caso_helice(f"sin D {D:.2f} k 0,175" + ("" if g["ok"] else " eps>10"), g, Z, i); RES.append(r); fila(r)
P("--- CON tunel (p 20 %):")
for D in (0.95, 1.00, 1.05, 1.10):
    g = TUN[(D, 0.20)]
    for Z in (4, 5):
        for i in (2.467, 2.250, 2.029):
            r = caso_helice(f"tun20 D {D:.2f}", g, Z, i); RES.append(r); fila(r)
P("   NOTA: MCR = 1 094 x [eta0_lib(B5-100 D 0,90) psi_corr(13,8)] / [eta0_lib(caso) psi_corr(caso)] a igual R, w, t, eta_R; SIN penalidad de tunel (ver (4)). Diferencias = orden de magnitud.")

# ------------------------------------------------------------------ (4) penalidades de tunel y apendices
P("\n(4) Resistencia / LCB del tunel (Blount F17 no da cifra; Ellis-Alder F25 / Borda F24: cota cualitativa a Fn_V 3-4): modelo de A4-33: perdida de sustentacion f = 0,5 A_planta / A_mojada (84,7 m2) [EST];")
P("    dR/R = 1,05 f [EST: A4-33 T20 f 1,9 % -> R +2,0 %]; el eje expuesto baja (shrouding) -> apendices: delta = -(q Cd d L sen^3 + Cf pi d L cos) con L_exp_sin 3,11 m vs L_exp_tun; d_eje 0,105 m [NV A4-140]")
def cf57(Re): return 0.075 / (math.log10(Re) - 2) ** 2
def dshaft(psi_deg, Lsh, V=21.0, dsh=0.105):
    Vm = V * K.KN; q = 0.5 * K.RHO * Vm**2; a = math.radians(psi_deg)
    return 2 * q * (1.1 * dsh * Lsh * math.sin(a) ** 3 + cf57(Vm * dsh / K.NU + 1) * math.pi * dsh * Lsh * math.cos(a)) / 1e3     # kN, dos ejes
R_TOT = K.R_tot(21) * RS
g0 = SIN[(0.90, 0.175)]; Ls0 = 3.11
P(f"   referencia sin tunel (D 0,90 k 0,175): eje expuesto 3,11 m, psi {g0['psi']:.2f}: D_eje {dshaft(g0['psi'], Ls0):.3f} kN (2 ejes); R_tot 21 kn {R_TOT:.2f} kN")
P(f"{'D':>5s}{'p%':>5s}{'f_sust %':>9s}{'dR sust kN':>11s}{'L_exp m':>8s}{'dD_eje kN':>10s}{'dR neta kN':>11s}{'dR/R %':>8s}{'LCB +m':>8s}{'vol m3':>7s}")
def seg(Rt, hh): return Rt**2 * math.acos((Rt - hh) / Rt) - (Rt - hh) * math.sqrt(2 * Rt * hh - hh**2)
PEN = {}
for (D, p), g in TUN.items():
    if p not in (0.10, 0.15, 0.20, 0.30, 0.40) or D not in (0.95, 1.00, 1.05, 1.10): continue
    f = 0.5 * g["a_pl"] / 84.7; dRs = 1.05 * f * R_TOT
    dsh = dshaft(g["psi"], max(g["Lexp"], 0.0)) - dshaft(g0["psi"], Ls0)
    Rt = g["Dt"] / 2; hh = min(g["hh"], 2 * Rt - 1e-6)
    vol = 2 * seg(Rt, hh) * (g["x_full"] + 0.5 * g["Lin"]) if hh > 0 else 0.0
    xc = (g["x_full"] + 0.5 * g["Lin"]) / 2.2; V0 = 34.03; lcb = (V0 * 8.385 - vol * xc) / (V0 - vol) - 8.385
    PEN[(D, p)] = dict(f=f, dRs=dRs, dsh=dsh, dR=dRs + dsh, dRpct=100 * (dRs + dsh) / R_TOT, lcb=lcb, vol=vol)
    P(f"{D:5.2f}{100*p:5.0f}{100*f:9.2f}{dRs:11.3f}{g['Lexp']:8.2f}{dsh:10.3f}{dRs+dsh:11.3f}{100*(dRs+dsh)/R_TOT:8.2f}{lcb:8.3f}{vol:7.2f}")
P("   (hh = cielo - fondo local; si hh <= 0 el 'tunel' no corta el casco: no hay tunel real. Eje expuesto = tramo entre el hub y el punto donde el eje entra al casco/tunel [EST geometrica].)")
P("   COTA superior cualitativa (F24/F25, Fn_V 3-4, casco de planeo): tunel 40 % hasta +21 % de potencia (Borda), 65-100 % +32...43 %: NO aplicable como numero (nuestro Fn_V 1,92, p <= 30 %).")

# ------------------------------------------------------------------ (5) candidatos: MCR, Vmax, 4.11, consumo, calado, ventilacion
P("\n(5) CANDIDATOS conv. (i 2,467 = estandar ZF 2050 A; 2,250* = especial). R de tunel: dR neta de (4) en %; psi con perdida 0,25 %/gr [EST]. Vmax = cruce curva de carga (calma, limpio) con envolvente D16 MH 551 kW @1900 [EST].")
MOT = Motor("D16", 551, 1900)
def vmax(hel, i, pc, Rs):
    def g(V):
        e = estado(hel, V, CAN, psi_corr=pc, Rscale=Rs); ne = e["n_rpm"] * i
        return (MOT.P(min(ne, 1900.0)) - e["P_B"]) if ne <= 1900 else -1.0
    lo, hi = 19.0, 26.0
    for _ in range(50):
        m = 0.5 * (lo + hi)
        if g(m) > 0: lo = m
        else: hi = m
    return lo
def cand(nom, g, Z, i, ae, dRpct=0.0):
    hel, J, e0, rpm = disena(g["D"], ae, Z, i); pc = psi_corr(g["psi"]); Rs = 1 + dRpct / 100
    f = (E_CAN * PC_CAN) / (e0 * pc) * Rs; mcr = MCR_CAN * f; pb = PBS_CAN * f; q = pb * SFOC / RHO_G / 21; aut = TANK / q
    e21 = estado(hel, 21, CAN, psi_corr=pc, Rscale=Rs); vm = vmax(hel, i, pc, Rs)
    k2 = ae_keller(g["D"], Z, min(g["hdin"], g["hC7"]), 0.2); k1 = ae_keller(g["D"], Z, min(g["hdin"], g["hC7"]), 0.1)
    return dict(nom=nom, g=g, Z=Z, i=i, ae=ae, pd=hel.PD, e0=e0, rpm=rpm, mcr=mcr, pb=pb, q=q, aut=aut, vm=vm, p411=100 * e21["P_B"] / 551, n411=100 * e21["n_rpm"] * i / 1900, k1=k1, k2=k2,
                vtip=math.pi * g["D"] * rpm / 60, hel=hel, dR=dRpct)
gS = geom_sin(0.92, 0.175); gS2 = geom_sin(0.90, 0.175); gS94 = geom_sin(0.94, 0.175)
CANDS = [
 cand("S0 canonico A4-161 (sin, D 0,90, Z5, 1,00)", gS2, 5, 2.467, 1.00),
 cand("S1 sin D 0,92 Z4 0,90 i 2,467", gS, 4, 2.467, 0.90),
 cand("S2 sin D 0,92 Z4 0,90 i 2,250*", gS, 4, 2.250, 0.90),
 cand("S3 sin D 0,94 Z4 0,85 i 2,467 (eps 9,96)", gS94, 4, 2.467, 0.85),
 cand("T1 tun20 D 0,95 Z4 0,90 i 2,467", TUN[(0.95, 0.20)], 4, 2.467, 0.90, PEN[(0.95, 0.20)]["dRpct"]),
 cand("T2 tun20 D 1,00 Z5 0,90 i 2,467", TUN[(1.00, 0.20)], 5, 2.467, 0.90, PEN[(1.00, 0.20)]["dRpct"]),
 cand("T3 tun20 D 1,00 Z4 0,85 i 2,467", TUN[(1.00, 0.20)], 4, 2.467, 0.85, PEN[(1.00, 0.20)]["dRpct"]),
 cand("T4 tun20 D 1,05 Z5 0,85 i 2,467", TUN[(1.05, 0.20)], 5, 2.467, 0.85, PEN[(1.05, 0.20)]["dRpct"]),
 cand("T6 tun15 D 1,00 Z5 0,90 i 2,467", TUN[(1.00, 0.15)], 5, 2.467, 0.90, PEN[(1.00, 0.15)]["dRpct"]),
 cand("T7 tun15 D 1,00 Z4 0,85 i 2,467", TUN[(1.00, 0.15)], 4, 2.467, 0.85, PEN[(1.00, 0.15)]["dRpct"]),
 cand("T5 tun20 D 1,00 Z5 0,90 i 2,250* (P/D<1)", TUN[(1.00, 0.20)], 5, 2.250, 0.90, PEN[(1.00, 0.20)]["dRpct"]),
]
P(f"{'candidato':46s}{'D':>5s}{'Z':>3s}{'Ae/A0':>6s}{'KelK0,2':>8s}{'KelK0,1':>8s}{'P/D':>6s}{'rpm':>5s}{'Vtip':>5s}{'eta0':>7s}{'psi':>6s}{'dR%':>5s}{'MCR kW':>7s}{'vs1102':>7s}{'Vmax kn':>8s}{'4.11 %MCR':>10s}{'PB serv':>8s}{'L/MN':>6s}{'aut MN':>7s}{'/1,2':>6s}{'Tnav':>6s}")
for c in CANDS:
    g = c["g"]
    P(f"{c['nom']:46s}{g['D']:5.2f}{c['Z']:3d}{c['ae']:6.2f}{c['k2']:8.3f}{c['k1']:8.3f}{c['pd']:6.3f}{c['rpm']:5.0f}{c['vtip']:5.1f}{c['e0']:7.4f}{g['psi']:6.2f}{c['dR']:5.2f}{c['mcr']:7.0f}{100*(c['mcr']/MCR_INST-1):+6.1f}%{c['vm']:8.2f}{c['p411']:10.1f}{c['pb']:8.0f}{c['q']:6.2f}{c['aut']:7.0f}{c['aut']/1.2:6.0f}{g['Tnav']:6.3f}")
P("   4.11 = potencia al freno a 21 kn, calma, limpio, como % de la MCR de UN motor (551 kW); regla: <= 90 %. Consumo: P_B servicio 956 kW (canonico) x f; sfoc 0,215; tanque 4 315 L; 20 % de reserva en columna '/1,2'.")

# ventilacion: tip, cielo y carga hidrostatica en la salida del tunel
P("\n(6) Inmersion / ventilacion. Criterio de punta (regla de dedo [NV, A4-138/160]): cobertura estatica C7 >= 0,45-0,50 D y C1 >= 0,55 D. Criterio de tunel (Blount F17 2.3): cielo INUNDADO en reposo y carga hidrostatica en el punto mas alto de la salida > caida de presion de la helice en marcha atras.")
def zw_x(cd, x): return GM.zwl(cd, x)
for (D, p) in ((0.95, 0.20), (1.00, 0.15), (1.00, 0.20), (1.00, 0.10), (1.05, 0.20), (1.00, 0.30)):
    g = TUN[(D, p)]; ztop = g["ztop"]
    hx1 = zw_x(GM.cond["C1"], 0.0) - g["zc"]; hx7 = zw_x(GM.cond["C7"], 0.0) - g["zc"]
    for Z in (4, 5):
        # arco cubierto 2*phi
        hh = g["hh"]; Rt = g["Dt"] / 2; phi2 = 2 * math.degrees(math.acos((Rt - hh) / Rt)); fr = (phi2 * Z / 360) % 1
        if Z == 4 and False: pass
        P(f"   D {D:.2f} p {100*p:.0f} %  Z {Z}: cielo-flot. C1 {g['zc']-ZW1:+.3f} / C7 {g['zc']-ZW7:+.3f} m ; cobertura de punta C1 {(ZW1-ztop)/D:+.2f} D, C7 {(ZW7-ztop)/D:+.2f} D (punta sobre el agua si < 0, pero dentro del tunel); carga sobre el cielo en la salida (x 0): C1 {hx1:+.3f} m, C7 {hx7:+.3f} m ({K.RHO*K.G*hx7/1e3:+.1f} kPa); arco cubierto 2phi {phi2:.0f} gr, 2phi*Z/360 = {phi2*Z/360:.2f} (parte fraccionaria {fr:.2f}: 0 = pala entra y otra sale a la vez, 0,5 = optimo)")
P("   Sin tunel (D 0,92 k 0,175): cobertura estatica C1 %.2f D / C7 %.2f D (< 0,50 D en C7: aviso [NV]); h din %.3f m." % (gS["cob1"], gS["cob7"], gS["hdin"]))
P("   2.o criterio de cavitacion (Burrill/Gawn): SIN diagrama en el repo [NV]; se informan sigma_0,7R y tau_c de los candidatos para cotejo por A2:")
for c in CANDS:
    g = c["g"]; hel = c["hel"]; h_ = min(g["hdin"], g["hC7"]); p0 = K.PATM + K.RHO * K.G * h_ - K.PV; nh = NR / c["i"] / 60
    VR2 = VA**2 + (0.7 * math.pi * nh * g["D"])**2; sig = p0 / (0.5 * K.RHO * VR2)
    Ap = c["ae"] * math.pi / 4 * g["D"]**2 * (1.067 - 0.229 * c["pd"]); tau = T_SEV / (Ap * 0.5 * K.RHO * VR2)
    P(f"   {c['nom']:46s} sigma_0,7R {sig:.3f}  tau_c {tau:.3f}  (T severo, A_P/A_D = 1,067-0,229 P/D [F46])")

open(os.path.join(SAL, "a4_172.txt"), "w").write("\n".join(L) + "\n")
