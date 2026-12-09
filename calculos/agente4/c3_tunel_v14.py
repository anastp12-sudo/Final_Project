# -*- coding: utf-8 -*-
"""C3 v14 (A4-181/182): TUNEL de helice como ESTRUCTURA (ABS HSC 2013 Part 3, 3-2-2 / 3-2-3 / 3-2-4 / 3-2-13) y su masa, contra los +0,161 t [EST +-30 %] de C0 (A3-188).
Geometria: A3 `c0_v14.CT` (CascoTunel: d/D 4 %, D_t 1,08 m, p 15 %, alfa 12 gr, tramo pleno x <= 1,85 m, x_fin 2,995 m, dos tuneles y +-1,10). El techo es un arco circular R 0,54 m recortado por el fondo en V.
Cargas: el techo del tunel es chapa EXTERIOR de fondo (el agua lo toca por abajo): se le aplica la presion de fondo (slamming 3-2-2/1.1.2 con FD = 1,0 [FIG fig.3/5 no legibles: cota] y la hidrostatica 1.1.3), tension admisible
de x < 0,4 L del centro (3-2-3 Tabla 2: 'fondo_slam_fuera04L' 1,00 syw). Presion de pulsos de la helice (Keller: huelgo 0,04 m ~ 4 % D): [NV] -> no se suma; el huelgo y la escora de la presion se cubren con el margen de seleccion SM >= 1,05
y con 3-2-13 (doblador 'in way of propellers'). Se informa tambien la sensibilidad a un aumento de presion x 1,5 (pulsos de helice, orden de magnitud).
Miembros: chapa del techo (s = arco/3 entre largueros de borde y central, l = separacion de perfiles curvos), perfiles curvos (anillos) cada 0,5 m con luz = ARCO completo (conservador: un arco trabaja menos que una viga recta de luz = cuerda),
2 largueros de borde T100x6+50x8 por tunel (A3-188), spray rails 2 x 60x8 por tunel, doblador de 10 mm en la boca del espejo, limera y BH1 recortado (valores de A3 [EST], se mantienen).
Masa neta = techo + anillos + largueros + rails + doblador + limera + BH1 (+ soldadura 10 % [EST]) - chapa de fondo quitada dentro del tunel. El arbotante (16 kg en A3-188) ya esta en el apoyo de ejes P1b de c3_cierre (no se duplica).
Sin regresiones (R2 n/a): formulas de la regla y geometria. Rotulos: [REC] regla reconstruida, [FIG] figura no legible, [EST] estimacion, [PH] hipotesis de geometria, [NV] no verificado."""
import os, sys, math
import numpy as np
if not hasattr(np, 'trapz'): np.trapz = np.trapezoid
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'agente3'))
RHO_AL = 2700.0

def geometria(ct, dx=0.02):
    """Por estacion x: arco del techo (sin la arista sobre el fondo en V) y 'cuerda' (tramo del fondo quitado, sobre el forro inclinado), de UN tunel."""
    t = ct.tun; xs = np.arange(t.x0, 3.2, dx); arc = np.zeros_like(xs); cho = np.zeros_like(xs)
    for i, x in enumerate(xs):
        Q = ct.vacio_poly(float(x), +1)
        if len(Q) < 3: continue
        zk, m = ct.fondo_linea(float(x)); n = len(Q)
        for k in range(n):
            a, b = Q[k], Q[(k+1) % n]; d = math.hypot(*(b-a))
            if abs(m*a[0]-a[1]+zk) < 1e-6 and abs(m*b[0]-b[1]+zk) < 1e-6: cho[i] += d
            else: arc[i] += d
    return xs, arc, cho

def calcula(R, E, ncg, t_fondo_mm, tfac=1.0, perfil_pool=None, verbose=True):
    """Devuelve dict con espesor, perfiles, masas [kg] (2 tuneles) y lineas de texto."""
    import c0_v14 as V
    ct = V.CT; xs, arc, cho = geometria(ct)
    L = []
    def P(s=""): L.append(s)
    syw = R.MAT['5083-H116']['syw']
    xfin = ct.x_fin()
    A_arc = float(np.trapz(arc, xs)); A_cho = float(np.trapz(cho, xs))
    P(f"   Geometria (A3 c0_v14.CT): D_t {ct.tun.Dt:.3f} m, R {ct.tun.R:.3f}, cielo z {ct.tun.crown:.4f} (x <= {ct.tun.x_full} m) y rampa 12 gr hasta x_fin {xfin:.3f} m; por tunel: area del techo (arco) {A_arc:.3f} m2 (arco {arc.max():.2f} m max, {arc[0]:.2f} en el espejo), fondo quitado (cuerda sobre el forro) {A_cho:.3f} m2")
    # --- carga
    FD = 1.0
    pS = R.p_fondo_slam(ncg, FD=FD) * tfac; pH, _ = R.p_fondo_hidro(); pH *= 1.0
    p = max(pS, pH)
    s_arc = float(arc[0] if False else arc.max())/3.0*1000.0       # 3 paneles entre 2 largueros de borde y 1 central (A3-188 prev. 2 de borde) [PH]
    s_arc = max(s_arc, 300.0)
    l_pf = 500.0                                                   # separacion de perfiles curvos (cada cuaderna de E1, 0,5 m; E2 cada 2.a) [PH]
    t_pres, d = R.t_chapa(p, min(s_arc, l_pf), max(s_arc, l_pf), 1.00*syw, '5083-H116', 'fondo')
    tcom = E.comercial(t_pres); tcom = max(tcom, 6.0 if False else tcom)
    P(f"   Carga del techo (chapa exterior de fondo, ncg {ncg:.2f} g{'' if tfac == 1.0 else f', presion x {tfac:.1f}'}): slamming {pS:.1f} kN/m2 (FD 1,0 [FIG]), hidrostatica {pH:.1f} kN/m2 -> p {p:.1f} kN/m2; panel s {min(s_arc,l_pf):.0f} x l {max(s_arc,l_pf):.0f} mm (k {d['k']:.3f}) sigma_a = 1,00 syw (fuera de 0,4 L) {syw:.0f} N/mm2")
    P(f"   Chapa del techo: t_presion {d['t_presion']:.2f} mm ; 0,012 s {d['t_rigid']:.2f} ; minimo 3-2-3/1.3.3 {d['t_min']:.2f} -> requerido {t_pres:.2f} -> ADOPTADO {tcom:.0f} mm 5083-H116 (A3-188 supone 7 mm; el forro de fondo de E1/E2 es {t_fondo_mm:.0f} mm)")
    # --- perfiles curvos (anillos)
    xs_fr = np.arange(0.25, xfin, 0.5); arc_fr = np.interp(xs_fr, xs, arc)
    s_fr = 0.5; w = R.w_eff(tcom, s_fr*1000, True, float(arc.max())*1000)
    ef = E.elige(lambda sa: 83.3*p*s_fr*float(arc.max())**2/sa, p, s_fr, float(arc.max()), R.SIG_ST['fondo_trans_slam'], tcom, w, True, K4=0.0021, tau_frac=0.75, lock='5083-H116')
    SMreq = 83.3*p*s_fr*float(arc.max())**2/(R.SIG_ST['fondo_trans_slam']*syw)
    P(f"   Perfiles curvos (anillos, 3-2-4/1.3.1; s {s_fr:.2f} m, luz = arco maximo {arc.max():.2f} m, sigma_a 0,80 syw): SM_req {SMreq:.1f} cm3 -> {ef[1]['nom']} (SM {min(ef[2]['SM_ala'], ef[2]['SM_chapa']):.1f} cm3, margen {100*(min(ef[2]['SM_ala'], ef[2]['SM_chapa'])/SMreq-1):+.0f} %, {ef[0]:.2f} kg/m, tw_req {ef[4]:.2f} mm); A3-188 supone T80x4+40x5 [EST]")
    SMcuerda = 83.3*p*s_fr*float(cho.max())**2/(R.SIG_ST['fondo_trans_slam']*syw)
    P(f"      (si la luz fuera la cuerda {cho.max():.2f} m, es decir tratando el techo como arco: SM_req {SMcuerda:.1f} cm3; se adopta la luz del arco por conservadurismo [PH])")
    # --- largueros de borde T100x6+50x8 y central
    pf_l = E.perfil_por_nombre('T100x6+50x8') if 'T100x6+50x8' in [q['nom'] for q in E.POOL + E.EXTRA] else None
    if pf_l is None: pf_l = dict(nom='T100x6+50x8', tipo='T', H=100, tw=6, bf=50, tf=8, mat='5083-H116')
    sl = s_arc/1000.0; wl = R.w_eff(tcom, s_arc, True, l_pf)
    el = R.seccion(pf_l, tcom, wl); SMl = 83.3*p*sl*(l_pf/1000.0)**2/(R.SIG_ST['fondo_long_slam']*syw)
    P(f"   Largueros (2 de borde T100x6+50x8 de A3-188, entre perfiles curvos l 0,5 m; s {sl:.2f} m): SM_req {SMl:.1f} cm3 <= SM {min(el['SM_ala'], el['SM_chapa']):.1f} cm3 (x{min(el['SM_ala'], el['SM_chapa'])/SMl:.1f}): sobrado; son los bordes del techo y del apoyo del arbotante (no por flexion) [PH]")
    # --- masas (por tunel)
    m_techo = A_arc*tcom*2.66                                     # kg (chapa 2,66 kg/m2 por mm, F58)
    m_anillos = float(sum(arc_fr))*ef[0]*1.10                      # +10 % cartelas y empalmes [EST]
    m_larg = 2*(xfin)*el['masa_kgm']*1.0
    m_rails = 2*(xfin)*(0.060*0.008*RHO_AL)                        # pletina 60x8 en las dos aristas techo-fondo
    per_boca = float(arc[0] + cho[0])
    m_doble = per_boca*0.15*0.010*RHO_AL                           # doblador 10 mm x 150 mm alrededor de la boca (3-2-13 'in way of propellers')
    m_fondo_q = A_cho*t_fondo_mm*2.66                              # chapa de fondo que se quita
    sub = m_techo + m_anillos + m_larg + m_rails + m_doble
    m_sold = 0.10*sub
    # limera y BH1 recortado + marco: valores de A3-188 [EST] (27 kg y ~39 kg totales -> por tunel)
    m_limera = 27.0/2; m_bh1 = 39.0/2
    neto = sub + m_sold + m_limera + m_bh1 - m_fondo_q
    P(f"   Masas por tunel [kg]: techo {m_techo:.1f} ({A_arc:.2f} m2 x {tcom:.0f} mm) + anillos {m_anillos:.1f} ({len(xs_fr)} x ~{float(np.mean(arc_fr)):.2f} m x {ef[0]:.2f} kg/m, +10 %) + largueros {m_larg:.1f} + rails {m_rails:.1f} + doblador de boca {m_doble:.1f} + soldadura 10 % {m_sold:.1f} + limera {m_limera:.1f} [A3 EST] + BH1/marco {m_bh1:.1f} [A3 EST] - fondo quitado {m_fondo_q:.1f} ({A_cho:.2f} m2 x {t_fondo_mm:.0f} mm) = NETO {neto:.1f} kg")
    tot = 2*neto
    a3 = dict(techo=114.0, fondo=-89.0, rails=15.0, espejo=11.0, arbotante=16.0, limera=27.0, larg_bh1=70.0)
    P(f"   TOTAL 2 tuneles (sin arbotante, ya en P1b): {tot:.0f} kg vs A3-188 {sum(a3.values())-a3['arbotante']:.0f} kg (= 164 - 16 de arbotante; techo 114, fondo -89, rails 15, espejo 11, limera 27, largueros y BH1 70) [A3 +0,161 t EST +-30 %: 0,11-0,21 t]")
    P(f"   Desglose 2 tuneles [kg]: techo+anillos+soldadura {2*(m_techo+m_anillos+0.10*(m_techo+m_anillos)):.0f} (A3 114) | fondo quitado {-2*m_fondo_q:.0f} (A3 -89) | rails {2*m_rails:.0f} (A3 15) | doblador espejo {2*m_doble:.0f} (A3 11) | largueros+soldadura {2*(m_larg*1.1):.0f} + BH1 {2*m_bh1:.0f} (A3 70)")
    return dict(tcom=tcom, t_req=t_pres, perfil=ef[1]['nom'], kgm=ef[0], p=p, neto_kg=neto, total_kg=tot, techo=2*m_techo, anillos=2*m_anillos, fondo_q=2*m_fondo_q, SMreq=SMreq, SMprov=min(ef[2]['SM_ala'], ef[2]['SM_chapa']),
                a3_kg=sum(a3.values())-a3['arbotante'], lines=L, A_arc=A_arc, A_cho=A_cho, xfin=xfin, SMcuerda=SMcuerda)
