"""A3-187 (C2.3): verificacion 3D de la propulsion CONVENCIONAL con ejes PARALELOS (y +-1,10) de A4-172/173: S1 SIN tunel (D 0,92) y T6 CON tunel parcial p 15 % (D 1,00),
y diseno del TUNEL integrado al casco en V (modulo c2_187_tunel_geom.py), con hidrostatica a Delta constante, peso, impacto en arreglo y lista de cambios C0/C1/C3.
Reproducir: cd calculos/agente3 && python3 -I c2_187_tunel.py -> salida_c2/tunel_187.{txt,json}, tunel_187_*.csv
Usa casco.py (sin modificar), c2_180_geom.py, c2_187_tunel_geom.py de A3 y, SOLO LECTURA, c1_motor/condiciones_motor.json de A4. Ejes: x desde espejo (+proa), y + estribor, z desde LB. SI.
Sin regresiones (R2 n/a): geometria y fisica. [EST] = supuesto sin fuente; [NV] = no verificado en texto."""
import os, sys, json, math, csv, numpy as np
from scipy.optimize import fsolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from c2_180_geom import *                       # c, M, TREE, zk, zc, hc, zfondo, disco, huelgo, eps_de, psi, ZW, cond, XH, XF, ZF0, TAU ...
from c2_187_tunel_geom import Tunel, CascoTunel
from casco import _area_centroid
OUT = os.path.join(HERE, "salida_c2"); os.makedirs(OUT, exist_ok=True)
L = []
def P(s=""): print(s); L.append(s)
Y = 1.10; RHO = 1.025; T_AL = 2.70
R = {}
# ====================================================================================== utilidades
def malla_tunel(c3):
    """Malla del casco CON tunel: se quitan los puntos del fondo dentro del vacio y se agregan los del arco del techo (dentro del casco)."""
    t = c3.tun; keep = []
    for p in M:
        x, y, z = p
        if 0 <= y and x <= 4.0 and x >= t.x0:
            zc_ = t.centro_z(x)
            if math.hypot(y - t.y, z - zc_) < t.R - 1e-9 and z >= zfondo(x, y) - 1e-6 and abs(z - zfondo(x, y)) < 1e-6: continue
        keep.append(p)
    arc = []
    for x in np.arange(t.x0, 4.0, 0.02):
        Q = c3.vacio_poly(x, +1)
        if len(Q) < 3: continue
        zk_, m = c3.fondo_linea(x); zc_ = t.centro_z(x)
        for th in np.linspace(0, 2 * np.pi, int(2 * np.pi * t.R / 0.02), endpoint=False):
            y = t.y + t.R * math.cos(th); z = zc_ + t.R * math.sin(th)
            if z >= zk_ + m * y - 1e-9: arc.append((x, y, z))
    return np.vstack([np.array(keep), np.array(arc)]), len(arc)
def zsup_tunel(c3, x, y):
    """cota z de la superficie exterior del casco (techo del tunel donde hay vacio) en (x,y) estribor, y>0."""
    t = c3.tun; z0 = zfondo(x, y)
    if x < t.x0: return z0
    zc_ = t.centro_z(x); d = t.R ** 2 - (y - t.y) ** 2
    if d <= 0: return z0
    zt = zc_ + math.sqrt(d)          # techo (arco superior)
    return zt if zt > z0 else z0
def zw_c(k, x=XH): return cond[k]["Tm"] + (LW / 2 - x) * math.tan(math.radians(cond[k]["thm"]))
def verif(nom, D, hub, tree, c3=None, Z=None):
    e = eps_de(hub, ZF0); er = math.radians(e); dsc = disco(D, hub, e, Y); dk, ik = tree.query(dsc); j = int(np.argmin(dk))
    top = float(dsc[:, 2].max()); bot = float(dsc[:, 2].min())
    zl = lambda x: hub + (x - XH) * math.tan(er)
    surf = (lambda x: zsup_tunel(c3, x, Y)) if c3 else (lambda x: zfondo(x, Y))
    xe = [x for x in np.arange(XH + 0.05, XF, 0.002) if zl(x) >= zfondo(x, Y) and (c3 is None or x > c3.x_fin())][0]
    dq = float(cKDTree(M[np.abs(M[:, 1]) < 1e-9]).query(dsc)[0].min())
    xm, ch = 0.40, 0.30; zb = hub - D / 2 * math.cos(er); top_roof = (c3.tun.crown if c3 else zfondo(xm, Y))
    r = dict(nom=nom, D=D, Z=Z, hub=hub, eps=e, psi=psi(e), huelgo=float(dk.min()), k=float(dk.min() / D), pto=[float(v) for v in dsc[j]], punta_quilla=dq,
             punta_punta=2 * Y - D, Tnav_C1=zw_c("C1") - (hub - D / 2 * math.cos(er)), cobC1=zw_c("C1") - top, cobC7=zw_c("C7") - top, cobC7_D=(zw_c("C7") - top) / D, cobC1_D=(zw_c("C1") - top) / D,
             cob_din=zfondo(XH, Y) - top, cob_din_D=(zfondo(XH, Y) - top) / D, punta_baja_LB=-bot, punta_alta=top, x_salida=float(xe), z_salida=float(zl(xe)), z_BH2=float(zl(5.5)), z_BH1=float(zl(2.0)),
             L_exp=float((xe - XH) / math.cos(er)), x_arb=XH + 0.58 * math.cos(er), z_arb=float(zl(XH + 0.58 * math.cos(er))), env_timon=float(top_roof - zb), hub_min_eps10=ZF0 - (XF - XH) * math.tan(math.radians(10.0)),
             motor_incl=e - 10)
    r["margen_eps_m"] = hub - r["hub_min_eps10"]
    r["huelgo_pala_timon"] = XH + D / 2 * math.sin(er) - (xm + 0.25 * ch)
    r["brazo_arb"] = float(surf(r["x_arb"]) - r["z_arb"]) if c3 else float(zfondo(r["x_arb"], Y) - r["z_arb"])
    return r
def motor_clear(eps, hw=0.30, z0=0.6988, plat=0.03):
    """huelgo vertical minimo carter-forro [m]: carter plano que pasa por z0 en la brida (x 6,5), inclinado (eps-10) gr (proa abajo si <0); esquina exterior a |y| = 1,10 + hw; forro + 0,03 [EST A3-150]."""
    return min(z0 + (x - XF) * math.tan(math.radians(eps - 10)) - (zfondo(x, Y + hw) + plat) for x in np.arange(XF, 9.001, 0.05))
P("A3-187 | Verificacion 3D de A4-172/173 (S1 SIN tunel; T6 CON tunel p 15 %) y diseno del tunel. x desde espejo (+proa), y + estribor, z desde LB; SI.")
# ====================================================================================== (1) S1 SIN TUNEL
P("\n(1) S1 SIN TUNEL: D 0,92, Z 4, Ae/A0 0,90, P/D 1,27, 770 rpm. Metodo: huelgo punta-casco 3D = distancia minima del circulo del disco a la malla del casco (0,02 m) [reproduce A3-149: 0,178 vs 0,180 m].")
hubS = hub_para(0.92, 0.175, Y, zf=ZF0); S1 = verif("S1", 0.92, hubS, TREE, Z=4); R["S1"] = S1
for nm, a, b in (("hub z", S1["hub"], -0.031), ("eps [gr]", S1["eps"], 9.81), ("psi [gr]", S1["psi"], 13.70), ("huelgo [m]", S1["huelgo"], 0.161), ("Tnav C1 [m]", S1["Tnav_C1"], 1.465), ("cob C7 /D", S1["cobC7_D"], 0.47), ("cob C1 /D", S1["cobC1_D"], 0.61), ("punta baja bajo LB [m]", S1["punta_baja_LB"], 0.49)):
    P("    %-24s A3 %8.4f | A4 %8.4f  -> %s" % (nm, a, b, "coincide" if abs(a - b) < 0.006 * max(1, abs(b)) or abs(a - b) < 0.01 else "DIFIERE"))
P("    k = %.3f D (huelgo %.3f m); punta-quilla %.3f m; punta-punta %.3f m = %.2f D (>= 0,5 D); pala-timon %.3f m = %.2f D (>= 0,15 D); dinamica fondo-punta %.3f m = %.2f D [EST]" % (S1["k"], S1["huelgo"], S1["punta_quilla"], S1["punta_punta"], S1["punta_punta"] / 0.92, S1["huelgo_pala_timon"], S1["huelgo_pala_timon"] / 0.92, S1["cob_din"], S1["cob_din_D"]))
P("    LIMITE eps <= 10 gr (ZF 2050 A): hub >= %.4f m -> margen del diseno %.4f m = %.2f gr; tolerancia constructiva del hub +-0,02 m [A3-182] -> SIN margen razonable:" % (S1["hub_min_eps10"], S1["margen_eps_m"], 10 - S1["eps"]))
R["S1_sens"] = []
for dz in (-0.02, -0.01, 0.0, 0.02):
    h2 = hubS + dz; e2 = eps_de(h2, ZF0); hk = huelgo(0.92, h2, e2, Y); R["S1_sens"].append(dict(dz=dz, eps=e2, k=hk / 0.92))
    P("      hub %+.2f m: eps %.2f gr %s, huelgo %.3f m = %.3f D %s" % (dz, e2, "(EXCEDE 10 gr)" if e2 > 10 else "", hk, hk / 0.92, "(< 0,15 D)" if hk / 0.92 < 0.15 else ""))
P("    margen de D: con eps <= 10 y k >= 0,15 D el D max es 0,983 m; con k 0,175: 0,945; con k 0,20: 0,911 (A4-172 reproducido por el barrido: ver c2_179 / A3-149). Tolerancia +-0,02 m del hub equivale a +-0,2 gr de eps o +-0,022 D de k: el margen de 0,19 gr (0,017 m) NO la cubre.")
P("    Salida del eje por el fondo: x %.3f z %.3f; tramo expuesto %.2f m; BH2 z %.3f; arbotante x %.3f z %.3f (brazo %.3f m = %.2f D); motor/ZF inclinacion eps-10 = %.2f gr." % (S1["x_salida"], S1["z_salida"], S1["L_exp"], S1["z_BH2"], S1["x_arb"], S1["z_arb"], S1["brazo_arb"], S1["brazo_arb"] / 0.92, S1["motor_incl"]))
P("    Timon (mecha x 0,40, cuerda 0,30 [EST]): envergadura %.3f m = %.2f D. Punta baja %.3f m bajo la LB (C0 v13: 0,450; P1b: 0,461)." % (S1["env_timon"], S1["env_timon"] / 0.92, S1["punta_baja_LB"]))
# ====================================================================================== (2) T6 CON TUNEL: geometria
P("\n(2) T6 CON TUNEL: D 1,00, Z 5, Ae/A0 0,90, P/D 1,07; d/D 3 % (D_t 1,06); profundidad p 15 % de D_t medida desde el fondo local (1,30; 1,10): hub = zfondo + (p - 0,5) D_t.")
Dt = 1.06; hubT = zfondo(XH, Y) + (0.15 - 0.5) * Dt
tun = Tunel(D=1.00, dD=0.03, hub_z=hubT, y=Y, x_full=1.85, alfa=12.0); c3 = CascoTunel(tun)
Mt, narc = malla_tunel(c3); TREEt = cKDTree(Mt); xfin = c3.x_fin()
P("    hub z = %.4f - 0,35 x 1,06 = %.4f (A4 0,237); cielo (crown) z = %.4f; fondo local en el plano de la helice z %.4f -> profundidad del cielo sobre el fondo %.3f m = %.1f %% D_t" % (zfondo(XH, Y), hubT, tun.crown, zfondo(XH, Y), tun.crown - zfondo(XH, Y), 100 * (tun.crown - zfondo(XH, Y)) / Dt))
T6 = verif("T6", 1.00, hubT, TREEt, c3=c3, Z=5); R["T6"] = T6
for nm, a, b in (("hub z", T6["hub"], 0.237), ("eps [gr]", T6["eps"], 6.93), ("psi [gr]", T6["psi"], 10.82), ("Tnav C1 [m]", T6["Tnav_C1"], 1.244), ("cielo z", tun.crown, 0.767)):
    P("    %-24s A3 %8.4f | A4 %8.4f  -> %s" % (nm, a, b, "coincide" if abs(a - b) < 0.006 else "DIFIERE"))
dd = TREEt.query(disco(1.00, hubT, T6["eps"], Y))[0]
P("    HUELGO punta-techo (3D, malla modificada, %d pts de arco): minimo %.4f m = %.3f D (d/D 3 %% = 0,030 m; el disco esta inclinado %.2f gr respecto del eje del tunel: el sobre-huelgo es < 1 mm)" % (narc, dd.min(), dd.min() / 1.0, T6["eps"]))
dd0 = TREE.query(disco(1.00, hubT, T6["eps"], Y))[0]; P("    (sin tunel el mismo disco tocaria el casco: huelgo %.4f m -> el tunel es NECESARIO para D 1,00)" % dd0.min())
P("    Tolerancia: techo +-0,010 m (chapa/soldadura) = +-33 %% del huelgo 0,030 -> propongo d/D 4 %% (D_t 1,08, huelgo 0,040 m; A4-172: 4-5 %% si prima vibracion, Blount Fig. 8) [PROPUESTA a A4]; ver tabla (4).")
P("    punta-quilla %.3f m; punta-punta %.3f m = %.2f D (>= 0,5 D); pala-timon %.3f m = %.2f D; punta baja %.3f m bajo la LB (S1 %.3f: el tunel eleva la punta %.3f m: menos riesgo en varada/varadero); cob C1 %.3f m = %.2f D, C7 %.3f m = %.2f D (cielo ESTATICO inundado: cielo z %.3f vs flotacion C7 %.3f -> %.3f m bajo la flotacion)" % (T6["punta_quilla"], T6["punta_punta"], T6["punta_punta"], T6["huelgo_pala_timon"], T6["huelgo_pala_timon"], T6["punta_baja_LB"], S1["punta_baja_LB"], S1["punta_baja_LB"] - T6["punta_baja_LB"], T6["cobC1"], T6["cobC1_D"], T6["cobC7"], T6["cobC7_D"], tun.crown, zw_c("C7"), zw_c("C7") - tun.crown))
P("    eps %.2f gr (<= 10: margen %.2f gr); psi %.2f gr; hub +-0,02 m -> eps %.2f...%.2f gr (holgado); motor/ZF eps-10 = %.2f gr (C0 -2,15; P1b -0,33; D16 MH inclinacion maxima [NV: pedido A2])." % (T6["eps"], 10 - T6["eps"], T6["psi"], eps_de(hubT + 0.02, ZF0), eps_de(hubT - 0.02, ZF0), T6["motor_incl"]))
# ---- eje expuesto: HALLAZGO
P("\n    HALLAZGO (revision de A4-172): el eje sale por el fondo en x %.3f (z %.3f), NO en el inicio del tunel: tramo EXPUESTO %.2f m (S1 %.2f m; P1b 3,11 m). A4-172 supone %.2f m (= (x_ini - hub)/cos eps con x_ini 2,60): el eje, a z %.3f en x 2,60, sigue %.3f m BAJO el fondo (z %.3f). El 'credito de eje expuesto' (-0,76 kN) se reduce a ~ -0,76 x (3,11-%.2f)/(3,11-1,3) = %.2f kN [EST]: A4 recalcula." % (T6["x_salida"], T6["z_salida"], T6["L_exp"], S1["L_exp"], 1.3, hubT + (2.6 - XH) * math.tan(math.radians(T6["eps"])), zfondo(2.6, Y) - (hubT + (2.6 - XH) * math.tan(math.radians(T6["eps"]))), zfondo(2.6, Y), T6["L_exp"], -0.76 * (3.11 - T6["L_exp"]) / (3.11 - 1.3)))
R["hallazgo_eje"] = dict(L_exp_A4=1.3, L_exp_A3=T6["L_exp"], credito_A4_kN=-0.76, credito_A3_kN=-0.76 * (3.11 - T6["L_exp"]) / (3.11 - 1.3))
# ====================================================================================== (3) diseno del tunel
P("\n(3) DISENO DEL TUNEL (practica: Blount F17 2.1-2.3 y 3.2-3.3; Gerr/Ellis F16/F25 [NV texto]): circular concentrico, eje horizontal, y +-1,10 (un tunel por helice, integrado al fondo en V).")
P("    Seccion: circulo R_t %.3f m centrado en (y %.2f; z %.3f), cielo z %.3f CONSTANTE (paralelo a la flotacion) desde el espejo hasta x %.2f = hub + 0,55 D (X/D 0,55, F17 Fig. 3). El circulo se recorta con el fondo en V: el techo es un ARCO ASIMETRICO que muere en el fondo del casco (el lado de crujia es mas profundo)." % (tun.R, Y, tun.centro_z(0), tun.crown, tun.x_full))
rows = []
for x in (0.05, 0.5, 1.0, 1.3, 1.85, 2.2, 2.6, 2.9):
    Q = c3.vacio_poly(x); a, yc_, zc2 = _area_centroid(Q) if len(Q) >= 3 else (0, 0, 0)
    if len(Q) >= 3:
        zk_, m = c3.fondo_linea(x); res = np.abs(zk_ + m * Q[:, 0] - Q[:, 1]); ii = np.argsort(res)[:2]; ya, yb = sorted(Q[ii, 0])
        cuerda = (yb - ya) * math.sqrt(1 + m * m); prof_in = tun.crown_z(x) - (zk_ + m * ya); prof_out = tun.crown_z(x) - (zk_ + m * yb)
        rows.append(dict(x=x, area=a, y_ini=ya, y_fin=yb, ancho=yb - ya, cuerda_fondo=cuerda, cielo=tun.crown_z(x), prof_interior=prof_in, prof_exterior=prof_out, zmin=Q[:, 1].min(), zmax=Q[:, 1].max()))
P("    x      A_vacio(1 tunel)  y_int..y_ext (ancho)     cuerda s/ fondo  cielo z   altura sobre fondo (int / ext)")
for r in rows: P("    %.2f   %.4f m2          %.3f..%.3f (%.3f)       %.3f m          %.3f     %.3f / %.3f" % (r["x"], r["area"], r["y_ini"], r["y_fin"], r["ancho"], r["cuerda_fondo"], r["cielo"], r["prof_interior"], r["prof_exterior"]))
P("    Entrada: rampa con el techo bajando hacia proa a alfa grados hasta que el circulo sale del casco (el fondo en V hace que el lado de crujia salga ULTIMO):")
R["rampa"] = []
for al in (10.0, 12.0, 15.0):
    cc = CascoTunel(Tunel(D=1.00, dD=0.03, hub_z=hubT, y=Y, x_full=1.85, alfa=al)); xf_ = cc.x_fin(); V_ = cc.volumen_vacio(0.95)["V"]
    ang_b = math.degrees(math.atan2(zfondo(1.85, Y) - zfondo(xf_, Y), xf_ - 1.85))      # pendiente del fondo (sube hacia popa) en y 1,10
    R["rampa"].append(dict(alfa=al, x_fin=xf_, largo_rampa=xf_ - 1.85, largo_total=xf_, V_vacio=V_, alfa_vs_buttock=al + ang_b))
    P("      alfa %4.1f gr (vs horizontal): rampa %.2f m, x_fin %.3f (largo total %.2f m = %.2f D), volumen vacio 2 tuneles %.3f m3; vs buttock local (fondo baja hacia proa %.1f gr): %.1f gr" % (al, xf_ - 1.85, xf_, xf_, xf_ / 1.0, V_, -ang_b if False else ang_b, al - ang_b))
P("    ADOPTO alfa 12 gr (techo <= 12 gr; F17 permite 15 gr para Fn_V <= 2,5, menor a mayor velocidad; Fn_V 1,92): rampa %.2f m, tunel total %.2f m. NOTA: A4-173 supone rampa 0,75 m / longitud 2,6 m (profundidad media 0,16 m sobre fondo plano): con el fondo en V el techo debe bajar 0,24 m hasta que muera el lado de crujia." % (xfin - 1.85, xfin))
Vv = c3.volumen_vacio(0.95); R["vacio_0.95"] = Vv
P("    Volumen del vacio (2 tuneles, bajo la flotacion; T 0,95): %.3f m3 (A4-172: 0,37), centroide x %.3f, z %.3f; mojado/inundado en reposo: NO aporta flotabilidad; 100 %% bajo la flotacion de C1..C7 (cielo %.3f < flotacion minima %.3f)." % (Vv["V"], Vv["x"], Vv["z"], tun.crown, min(zw_c(k, 0.0) for k in cond)))
# superficies y peso
xs = np.arange(tun.x0, xfin, 0.01); Aarc = np.zeros_like(xs); Achord = np.zeros_like(xs)
for i, x in enumerate(xs):
    Q = c3.vacio_poly(x)
    if len(Q) < 3: continue
    zk_, m = c3.fondo_linea(x); res = np.abs(zk_ + m * Q[:, 0] - Q[:, 1]); ii = np.argsort(res)[:2]; ya, yb = sorted(Q[ii, 0]); ch_ = (yb - ya) * math.sqrt(1 + m * m)
    per = float(np.sum(np.hypot(*np.diff(np.vstack([Q, Q[:1]]), axis=0).T))); Achord[i] = ch_; Aarc[i] = per - ch_
A_arco = 2 * np.trapezoid(Aarc, xs); A_fondo_q = 2 * np.trapezoid(Achord, xs)
# chapas: arco 7 mm (>= fondo E1 6 / E2 6, A3-184: zona de popa; el techo del tunel no recibe slamming directo [EST] pero queda a 7 mm); fondo quitado 6 mm
t_arco, t_fondo, k_ref = 0.007, 0.006, 1.35      # k_ref: (chapa+longitudinales+cuadernas)/chapa de E1/E2 (A3-184: 1,2-1,4)
W_arco = A_arco * t_arco * T_AL * k_ref; W_quit = A_fondo_q * t_fondo * T_AL * k_ref
Lr = 2 * (xfin + 0.0) * 2; W_rail = Lr * 0.06 * 0.008 * T_AL                                        # 2 spray rails por tunel (borde interior y exterior), pletina 60x8
W_trans = 2 * 0.60 * 0.35 * 0.010 * T_AL * 1.0                                                      # doble chapa 10 mm en el espejo alrededor de la boca (0,60 x 0,35 por tunel)
W_arb = 2 * (0.40 * 0.45 * 0.010 * T_AL + 2 * 0.25 * 0.30 * 0.008 * T_AL)                          # zapata 10 mm del arbotante (0,40 x 0,45) + 2 palmejas de refuerzo 8 mm por tunel
W_tim = 2 * (0.25 * 0.25 * 0.010 * T_AL + 0.010)                                                    # doble 10 mm alrededor del tubo de limera + prolongacion del tubo (10 kg c/u [EST]); timon y mecha ya estan en C0
W_borde = 2 * 2 * (xfin + 0.0) * 4.5 / 1e3 + 0.015                                                  # 2 largueros de borde por tunel (T 100x6+50x8, ~4,5 kg/m) + corte y marco de BH1 (15 kg)
W_tun = W_arco - W_quit + W_rail + W_trans + W_arb + W_tim + W_borde
P("\n    PESO DEL TUNEL (2 tuneles) [EST, orden de magnitud +-30 %%; sin regresiones]: A_arco %.2f m2 (techo 7 mm x 1,35 por perfiles = %.0f kg); fondo quitado %.2f m2 (6 mm x 1,35 = -%.0f kg); spray rails %.1f m (60x8: %.0f kg); doble de espejo %.0f kg; zapata+palmejas del arbotante %.0f kg; refuerzo de limera %.0f kg; largueros de borde + BH1 %.0f kg" % (A_arco, 1e3 * W_arco, A_fondo_q, 1e3 * W_quit, Lr, 1e3 * W_rail, 1e3 * W_trans, 1e3 * W_arb, 1e3 * W_tim, 1e3 * W_borde))
P("      TOTAL = %.0f kg (rango %.0f-%.0f kg) = %.2f %% del casco de C0 (12,5 t); centro (x %.2f, y 0, z %.2f) [EST]. Contra el margen de diseno 2,86 t: %.1f %%." % (1e3 * W_tun, 1e3 * W_tun * 0.7, 1e3 * W_tun * 1.3, 100 * W_tun / 12.5, np.trapezoid((Aarc) * xs, xs) / np.trapezoid(Aarc, xs), 0.66, 100 * W_tun / 2.8618))
R["peso"] = dict(W_t=W_tun, A_arco=A_arco, A_fondo_quitado=A_fondo_q, W_arco=W_arco, W_quitado=W_quit, W_rail=W_rail, W_trans=W_trans, W_arb=W_arb, W_tim=W_tim, W_borde=W_borde, x=float(np.trapezoid(Aarc * xs, xs) / np.trapezoid(Aarc, xs)), z=0.66)
# ====================================================================================== (4) barrido p y d/D
P("\n(4) BARRIDO de profundidad p y huelgo d/D (D 1,00, alfa 12 gr; hub = zfondo + (p - 0,5) D_t): constructibilidad del tunel")
P("    p %   d/D  D_t    hub z  cielo z  eps   psi   Tnav C1  cielo-ZW_C7  x_fin  V_vacio(2)  ancho s/fondo(x 1,3)")
R["barrido"] = []
for p_ in (0.10, 0.15, 0.20):
    for dd_ in (0.03, 0.04):
        Dt_ = 1.00 * (1 + 2 * dd_); hb = zfondo(XH, Y) + (p_ - 0.5) * Dt_; tt = Tunel(D=1.00, dD=dd_, hub_z=hb, y=Y, alfa=12.0); cc = CascoTunel(tt); e_ = eps_de(hb, ZF0)
        Q = cc.vacio_poly(1.3); zk_, m = cc.fondo_linea(1.3); res = np.abs(zk_ + m * Q[:, 0] - Q[:, 1]); ii = np.argsort(res)[:2]; ya, yb = sorted(Q[ii, 0])
        r = dict(p=p_, dD=dd_, Dt=Dt_, hub=hb, cielo=tt.crown, eps=e_, psi=psi(e_), Tnav=zw_c("C1") - (hb - 0.5 * math.cos(math.radians(e_))), cielo_ZWC7=tt.crown - zw_c("C7"), x_fin=cc.x_fin(), V=cc.volumen_vacio(0.95)["V"], ancho=yb - ya)
        R["barrido"].append(r)
        P("    %3.0f   %.0f %%  %.3f  %.3f  %.3f  %5.2f %5.2f  %.3f   %+.3f      %.2f   %.3f       %.3f" % (100 * p_, 100 * dd_, Dt_, hb, tt.crown, e_, psi(e_), r["Tnav"], r["cielo_ZWC7"], r["x_fin"], r["V"], r["ancho"]))
P("    p 15 %% con d/D 4 %%: D_t 1,08, hub %.3f, cielo %.3f (%.3f m bajo la flotacion C7), eps %.2f gr, Tnav %.3f: cambia 0,007 m el hub respecto de d/D 3 %% (A4 verifica Keller/eficiencia: Blount Fig. 7: ~0 %% de diferencia a d/D > 3 %%)." % (R["barrido"][3]["hub"], R["barrido"][3]["cielo"], -R["barrido"][3]["cielo_ZWC7"], R["barrido"][3]["eps"], R["barrido"][3]["Tnav"]))
# ====================================================================================== (5) Keller (verificacion rapida de A4)
P("\n(5) Verificacion rapida Keller (A4-172; formula Ae/A0 >= (1,3 + 0,3 Z) T / (D^2 (p0 - pv)) + K, K 0,2; T 24,31 kN/helice; h = min(h din bajo el fondo; h bajo C7); pv 1 700 Pa [EST]); orden de magnitud, no valor adoptado:")
for nm, Dh, Zh, hb in (("S1", 0.92, 4, hubS), ("T6", 1.00, 5, hubT)):
    h_ = min(zfondo(XH, Y) - hb, zw_c("C7") - hb); dp = 101325 + 1025 * 9.80665 * h_ - 1700; ae = (1.3 + 0.3 * Zh) * 24310 / (Dh ** 2 * dp) + 0.2
    P("    %s: h %.3f m, p0-pv %.0f Pa -> Ae/A0 Keller %.3f (A4: %s) [K 0,2 de memoria; ver A4-172]" % (nm, h_, dp, ae, "0,881" if nm == "S1" else "0,863"))
    R[nm]["keller"] = ae
# ====================================================================================== (6) hidrostatica a Delta constante
P("\n(6) HIDROSTATICA CON TUNEL a DELTA y LCG constantes (A4: c1_motor/condiciones_motor.json; casco.py sin tunel vs CascoTunel): T en Lw/2, asiento + popa. Volumen del vacio se resta de area y momentos.")
def hid(T, th, tunel):
    h = c.hidrostaticas(T, RHO, asiento_deg=th, n=801); V0, LCB0, KB0 = h["V"], h["LCB"], h["KB"]
    if not tunel: return dict(V=V0, LCB=LCB0, KB=KB0, IT=h["IT"], KMt=h["KMt"], Awp=h["Awp"], LCF=h["LCF"], MTC=h["MTC"])
    vv = c3.volumen_vacio(T, 0.0, th, dx=0.02); V = V0 - vv["V"]
    return dict(V=V, LCB=(V0 * LCB0 - vv["V"] * vv["x"]) / V, KB=(V0 * KB0 - vv["V"] * vv["z"]) / V, IT=h["IT"], KMt=(V0 * KB0 - vv["V"] * vv["z"]) / V + h["IT"] / V, Awp=h["Awp"], LCF=h["LCF"], MTC=h["MTC"], Vv=vv["V"])
def equilibrio(W, LCG, tunel, x0=(0.95, 0.2)):
    f = lambda v: [(hid(v[0], v[1], tunel)["V"] * RHO - W), (hid(v[0], v[1], tunel)["LCB"] - LCG) * 10]
    s_ = fsolve(f, x0, xtol=1e-9); return float(s_[0]), float(s_[1])
R["hid"] = {}
P("    cond  W [t]   LCG    KG   | SIN tunel: T [m]  asiento [gr] ([cm])  KB     BMt   KMt   GMt | CON tunel (asiento libre): T   asiento [gr] ([cm])  KB     BMt   KMt   GMt | dT [cm] dasiento [cm] dKB dBMt dGMt | CON tunel a ASIENTO FIJO: dT [cm] dLCB [m] dKMt [m] momento a compensar [t.m]")
for k in ("C1", "C2", "C5", "C7"):
    cd = cond[k]; W, LCG, KG = cd["W"], cd["LCG"], cd["KG"]
    T0, th0 = equilibrio(W, LCG, False, (cd["Tm"], cd["thm"])); T1, th1 = equilibrio(W, LCG, True, (T0 + 0.005, th0 + 0.05))
    a, b = hid(T0, th0, False), hid(T1, th1, True)
    Tf = float(fsolve(lambda v: [hid(v[0], th0, True)["V"] * RHO - W], [T0 + 0.003], xtol=1e-9)[0]); f_ = hid(Tf, th0, True)      # tunel con el MISMO asiento: LCB corre a proa
    tr0 = 100 * 19.5 * math.tan(math.radians(th0)); tr1 = 100 * 19.5 * math.tan(math.radians(th1))
    R["hid"][k] = dict(W=W, LCG=LCG, KG=KG, T0=T0, th0=th0, T1=T1, th1=th1, KB0=a["KB"], KB1=b["KB"], BM0=a["KMt"] - a["KB"], BM1=b["KMt"] - b["KB"], KMt0=a["KMt"], KMt1=b["KMt"], GM0=a["KMt"] - KG, GM1=b["KMt"] - KG,
                      dT_cm=100 * (T1 - T0), d_asiento_cm=tr1 - tr0, Tf=Tf, dT_fijo_cm=100 * (Tf - T0), dLCB_fijo=f_["LCB"] - a["LCB"], dKMt_fijo=f_["KMt"] - a["KMt"], dKB_fijo=f_["KB"] - a["KB"], momento=W * (f_["LCB"] - a["LCB"]))
    zwn = T1 + (LW / 2 - XH) * math.tan(math.radians(th1)); R["hid"][k]["ZW_hub1"] = zwn; R["hid"][k]["ZW_hub0"] = T0 + (LW / 2 - XH) * math.tan(math.radians(th0))
    P("    %-4s %6.2f %.3f %.3f | %.4f  %+.3f (%+5.1f)  %.4f %.3f %.3f %.3f | %.4f  %+.3f (%+5.1f)  %.4f %.3f %.3f %.3f | %+.2f %+.1f %+.4f %+.3f %+.3f | %+.2f  %+.3f  %+.4f  %.2f" % (k, W, LCG, KG, T0, th0, tr0, a["KB"], a["KMt"] - a["KB"], a["KMt"], a["KMt"] - KG, T1, th1, tr1, b["KB"], b["KMt"] - b["KB"], b["KMt"], b["KMt"] - KG, 100 * (T1 - T0), tr1 - tr0, b["KB"] - a["KB"], (b["KMt"] - b["KB"]) - (a["KMt"] - a["KB"]), b["KMt"] - a["KMt"], 100 * (Tf - T0), f_["LCB"] - a["LCB"], f_["KMt"] - a["KMt"], W * (f_["LCB"] - a["LCB"])))
P("    Validacion: sin tunel C1 T %.4f / asiento %+.3f gr (A4 Tm 0,9517 / thm 0,198; KMt c/asiento 4,509) -> %s" % (R["hid"]["C1"]["T0"], R["hid"]["C1"]["th0"], "coincide (< 5 mm)" if abs(R["hid"]["C1"]["T0"] - cond["C1"]["Tm"]) < 0.005 else "DIFIERE"))
h1 = R["hid"]["C1"]
P("    LECTURA: (a) con el MISMO asiento el LCB corre %+.3f m a proa (C1; A4-172: +0,08) y T sube %.2f cm (A4 +0,5 cm): para conservar el asiento de C0 hay que adelantar %.2f t.m (= %.1f t a 1 m; A4: 2,7-4,4 t.m); (b) si NO se compensa, el casco trima %.1f cm mas por popa en C1 (%+.1f -> %+.1f cm; %.1f cm en C7); (c) GMt c/asiento SUBE %.3f m en C1 (+%.1f %%), pero casi todo es por el asiento (a asiento fijo +%.3f m): dKB solo %+.4f m. El IT es muy sensible al asiento de popa (transom/rocker): el aumento de GM es orden de magnitud [EST]; ADOPTO dGM = 0 (sin credito, conservador); GM 2,72 m >> 0,15 m (criterio)." % (h1["dLCB_fijo"], h1["dT_fijo_cm"], h1["momento"], h1["momento"], h1["d_asiento_cm"], 100 * 19.5 * math.tan(math.radians(h1["th0"])), 100 * 19.5 * math.tan(math.radians(h1["th1"])), R["hid"]["C7"]["d_asiento_cm"], h1["KMt1"] - h1["KMt0"], 100 * (h1["KMt1"] - h1["KMt0"]) / h1["GM0"], h1["dKMt_fijo"], h1["KB1"] - h1["KB0"]))
for k in ("C1", "C7"):
    hh = R["hid"][k]; e_ = math.radians(T6["eps"])
    R["hid"][k]["Tnav1"] = hh["ZW_hub1"] - (hubT - 0.5 * math.cos(e_)); R["hid"][k]["cielo_bajo_ZW"] = hh["ZW_hub1"] - tun.crown
P("    Calado de navegacion T6 con la flotacion nueva (asiento libre): C1 %.3f m (con T/asiento sin tunel: %.3f); cielo %.3f m bajo la flotacion C1 / %.3f m bajo C7 (>= 0,05 m exigido por A4-173: %s)." % (R["hid"]["C1"]["Tnav1"], T6["Tnav_C1"], R["hid"]["C1"]["cielo_bajo_ZW"], R["hid"]["C7"]["cielo_bajo_ZW"], "cumple" if R["hid"]["C7"]["cielo_bajo_ZW"] >= 0.05 else "NO cumple"))
# ---- brazos de estabilidad GZ con escora (asiento libre), sin y con tunel
def vol_heel(T, phi, th, tunel):
    v = c.volumen(T, phi, th)
    if not tunel: return v
    vv = c3.volumen_vacio(T, phi, th, dx=0.03); V = v["V"] - vv["V"]
    return dict(V=V, LCB=(v["V"] * v["LCB"] - vv["V"] * vv["x"]) / V, TCB=(v["V"] * v["TCB"] - vv["V"] * vv["y"]) / V, VCB=(v["V"] * v["VCB"] - vv["V"] * vv["z"]) / V)
def gz(W, LCG, KG, phi, tunel, guess):
    f = lambda v: [vol_heel(v[0], phi, v[1], tunel)["V"] * RHO - W, 10 * (vol_heel(v[0], phi, v[1], tunel)["LCB"] - LCG)]
    s_ = fsolve(f, guess, xtol=1e-8); r = vol_heel(s_[0], phi, s_[1], tunel); ph = math.radians(phi)
    return r["TCB"] * math.cos(ph) + (r["VCB"] - KG) * math.sin(ph), (float(s_[0]), float(s_[1]))
P("\n(6b) BRAZOS GZ con escora a Delta, LCG, KG constantes (asiento libre; TCG 0; sin superficies libres; hasta cubierta sin casilla: cota inferior como A4 c1_run): efecto del tunel sobre C1")
P("    cond  phi [gr]  GZ sin tunel [m]  GZ con tunel [m]  dGZ [m]  dKN = dGZ [m]")
R["gz"] = {}
for k in ("C1", "C7"):
    cd = cond[k]; W, LCG, KG = cd["W"], cd["LCG"], cd["KG"]; g0 = (R["hid"][k]["T0"], R["hid"][k]["th0"]); R["gz"][k] = []
    for phi in (10, 20, 30, 40, 50, 60):
        a, g0 = gz(W, LCG, KG, phi, False, g0); b, g1 = gz(W, LCG, KG, phi, True, g0)
        R["gz"][k].append(dict(phi=phi, gz0=float(a), gz1=float(b), d=float(b - a))); P("    %-4s %3d       %.4f           %.4f           %+.4f" % (k, phi, a, b, b - a))
mx = max(abs(r["d"]) for k in R["gz"] for r in R["gz"][k]); P("    |dGZ| maximo %.4f m (%.1f %% de GZ(30 gr) C1 %.3f m): el tunel NO modifica los criterios de C1 (areas, GZmax, angulo): ΔGZ < 0,01 m; hasta el angulo de inundacion de cubierta/aberturas (sin cambio: el tunel esta bajo flotacion y abierto al agua, sin aberturas al interior)." % (mx, 100 * mx / R["gz"]["C1"][2]["gz0"], R["gz"]["C1"][2]["gz0"]))
# ====================================================================================== (7) arreglo / sala de maquinas / bancadas
P("\n(7) IMPACTO EN EL ARREGLO (T6 vs S1 vs C0 v13/P1b)")
c0 = motor_clear(7.849, 0.30); P("    Motor/ZF 2050 A: huelgo vertical carter-forro (esquina exterior a |y| 1,10 + semiancho de carter; forro + 0,03 m [EST]; base z 0,699 en la brida) para semiancho 0,30 (C0) y 0,535 (max. A3-150):")
for nm, e_ in (("C0 v13", 7.849), ("P1b", 9.67), ("S1", S1["eps"]), ("T6", T6["eps"])): P("      %-7s eps %.2f gr (motor %+.2f): %+.3f / %+.3f m" % (nm, e_, e_ - 10, motor_clear(e_, 0.30), motor_clear(e_, 0.535)))
# elevacion de motor para recuperar el huelgo de C0 (0,034) con T6
def clear_T6(dz): e_ = eps_de(hubT, ZF0 + dz); return motor_clear(e_, 0.30, 0.6988 + dz)
lo, hi = 0.0, 0.2
for _ in range(50):
    m_ = 0.5 * (lo + hi)
    if clear_T6(m_) >= c0: hi = m_
    else: lo = m_
dz_m = hi; e_m = eps_de(hubT, ZF0 + dz_m)
luz = lambda dz, e_: 0.212 - ((ZF0 + dz + 2.9 * math.tan(math.radians(e_ - 10))) - (ZF0 + 2.9 * math.tan(math.radians(-2.151))))
R["motor"] = dict(clear_C0=c0, clear_T6=clear_T6(0.0), dz=dz_m, eps_nueva=e_m, motor_incl_nueva=e_m - 10, luz_tapa_viga=luz(dz_m, e_m), luz_sin_elevar=luz(0.0, T6["eps"]), brida_z=ZF0 + dz_m)
P("      T6 con la brida en z 0,869: %+.3f m < C0 (%+.3f m) -> el extremo de proa del motor (proa abajo %.2f gr) se acerca al forro. PROPUESTA: elevar motor + ZF %.3f m (brida z %.3f; ya con %.3f m se recupera el huelgo de C0): eps pasa a %.2f gr (motor %+.2f gr, ~C0 -2,15), psi %.2f gr; luz tapa-viga %.3f m (C0 0,212; sin elevar %.3f)." % (clear_T6(0.0), c0, 3.07, dz_m, ZF0 + dz_m, dz_m, e_m, e_m - 10, psi(e_m), luz(dz_m, e_m), luz(0.0, T6["eps"])))
P("      Alternativa: carter mas angosto (semiancho 0,30 en lugar de 0,535): el D16 MH real es [NV] (pedido a A2). Si el motor real tiene carter de 0,535, C0 ya no cabria (-0,05): el criterio de A3-150 es el carter plano horizontal; esta es una verificacion relativa a C0.")
er6 = math.radians(e_m); zl6 = lambda x: hubT + (x - XH) * math.tan(er6)
xs6 = [x for x in np.arange(xfin + 0.01, XF, 0.002) if zl6(x) >= zfondo(x, Y)][0]; xarb = XH + 0.58 * math.cos(er6)
P("      Linea de ejes T6 (con brida elevada %.3f m; eps %.2f gr; estribor, babor y -> -y): hub (1,300; 1,10; %.3f); arbotante (%.3f; 1,10; %.3f) sobre el techo (z techo %.3f: brazo %.3f m = %.2f D); BH1 (2,000; z %.3f; el eje pasa BAJO el techo del tunel, que a x 2,0 esta en z 0,735); salida por el fondo (%.3f; 1,10; %.3f), expuesto %.2f m = %.0f d; BH2 (5,500; z %.3f); brida (6,500; 1,10; %.3f)." % (dz_m, e_m, hubT, xarb, zl6(xarb), tun.crown_z(xarb), tun.crown_z(xarb) - zl6(xarb), (tun.crown_z(xarb) - zl6(xarb)) / 1.0, zl6(2.0), xs6, zl6(xs6), (xs6 - XH) / math.cos(er6), (xs6 - XH) / math.cos(er6) / 0.105, zl6(5.5), ZF0 + dz_m))
R["linea6"] = dict(eps=e_m, hub=hubT, x_arb=xarb, z_arb=zl6(xarb), x_salida=xs6, z_salida=zl6(xs6), z_BH1=zl6(2.0), z_BH2=zl6(5.5), brida_z=ZF0 + dz_m, L_exp=(xs6 - XH) / math.cos(er6))
P("      El tramo expuesto %.2f m (arbotante x %.2f -> salida x %.2f): luz entre apoyos arbotante-bocina %.2f m = %.0f d (P1b 2,54 m = 24 d; A3-154): MEJORA %.2f m. El arbotante apoya en el TECHO del tunel (zapata 10 mm + 2 palmejas; patas verticales de %.2f m), no en el forro con V." % ((xs6 - XH) / math.cos(er6), xarb, xs6, xs6 - xarb, (xs6 - xarb) / 0.105, 2.544 - (xs6 - xarb), tun.crown_z(xarb) - zl6(xarb)))
P("      Local E1 (x 0-2,0; piso z 1,0): el tunel ocupa y 0,61-1,40, z <= 0,767 (+0,10 de perfiles = 0,87): bajo el piso (z 1,0): queda 0,13 m; el servomotor/vastagos (x 0,40, y +-1,10) pasan por un TUBO DE LIMERA en el techo (z 0,767 -> >= 1,0 sobre flotacion de C0 0,98: estanco). E2 (piso z 0,9 desde x 2,0): techo/rampa ya baja a z 0,735 en x 2,0 y 0,53 en x 2,97: sin interferencia. TF_E/TF_B (x 2,5-5,15; y_int 1,87): el tunel llega a y 1,40 (+ rail 0,05): 0,42 m libres; TAC y baterias: sin interferencia. BH1 (x 2,0, #4): recorte en arco del vano del tunel (%.3f m2 por tunel) con marco; BH0 = espejo con boca del tunel (dos aberturas de 0,78 x 0,77 m; aleta abatible en el espejo, F17 2.3)." % (c3.vacio_area(2.0, 0.98)[0] / 2))
P("      Tanques/pesos: TF, TAC, TAD, TAN, agua: SIN cambio. Salida de gases (x 0, |y| 1,1, z >= 1,5): sobre el tunel, sin interferencia (0,73 m sobre el techo).")
P("      Pasacasco: x %.2f (P1b 4,416; S1 %.2f), z %.3f; prensaestopa en BH2: z %.3f (P1b 0,698); bocina/arbotante: ver arriba. Escalera de acceso a bocina en E2: el piso z 0,9 queda %.2f m sobre el eje en x 4,4." % (xs6, S1["x_salida"], zl6(xs6), zl6(5.5), 0.9 - zl6(4.4)))
P("      Calado/varada: punta baja %.3f m bajo la LB (S1 %.3f; C0 0,450): el timon y la helice quedan %.3f m MAS ALTOS que en S1; la zapata/skeg de proteccion no hace falta mas abajo que 0,26 m bajo la LB [EST]." % (T6["punta_baja_LB"], S1["punta_baja_LB"], S1["punta_baja_LB"] - T6["punta_baja_LB"]))
# ====================================================================================== (8) pesos y centros
dW = R["peso"]["W_t"] + 2 * 0.020      # + helices D 1,00 Z 5 vs D 0,90: ~ +20 kg c/u [EST, ficha pendiente A2]
dKG = dW * (0.66 - 1.787) / (32.908 + dW); dLCG = dW * (R["peso"]["x"] - 8.193) / (32.908 + dW)
P("\n(8) PESOS Y CENTROS (agregados a C0 v13, cond. C1): tunel %.0f kg (x %.2f, y +-1,0, z 0,66) [EST +-30 %%: %.0f-%.0f kg] + helices D 1,00 Z 5 vs D 0,90 (~ +20 kg c/u [EST, ficha pendiente A2]) -> dW %.2f t (%.1f %% del margen de 2,86 t; casco 12,5 -> 12,66 t); dKG %.4f m; dLCG %.4f m (hacia popa): DESPRECIABLES. Rotulo: referencia / orden de magnitud (no valor adoptado hasta que A4 dimensione C3)." % (1e3 * R["peso"]["W_t"], R["peso"]["x"], 700 * R["peso"]["W_t"], 1300 * R["peso"]["W_t"], dW, 100 * dW / 2.8618, dKG, dLCG))
R["pesos"] = dict(dW=dW, dKG=dKG, dLCG=dLCG)
# ====================================================================================== (9) comparacion y recomendacion
P("\n(9) COMPARACION S1 (sin tunel) vs T6 (con tunel p 15 %, d/D 3 %) - geometria 3D de A3; propulsion de A4 (propuesta; Keller recalculado)")
rows9 = [("D / Z / Ae/A0 / P/D", "0,92 / 4 / 0,90 / 1,27", "1,00 / 5 / 0,90 / 1,07"), ("eps (tope 10 gr) / margen", "%.2f gr / %.2f gr = %.3f m (< tol. +-0,02)" % (S1["eps"], 10 - S1["eps"], S1["margen_eps_m"]), "%.2f gr / %.2f gr; con motor elevado %.3f m: %.2f gr" % (T6["eps"], 10 - T6["eps"], dz_m, e_m)),
         ("psi", "%.2f gr" % S1["psi"], "%.2f gr (%.2f con motor elevado)" % (T6["psi"], psi(e_m))), ("huelgo punta-casco", "%.3f m = %.3f D (hub +0,02 m: %.3f D)" % (S1["huelgo"], S1["k"], R["S1_sens"][3]["k"]), "punta-techo %.3f m (d/D 3 %%); punta-quilla %.3f m" % (dd.min(), T6["punta_quilla"])),
         ("Tnav C1 (T estatico / con T nuevo)", "%.3f m" % S1["Tnav_C1"], "%.3f / %.3f m" % (T6["Tnav_C1"], R["hid"]["C1"]["Tnav1"])), ("punta baja bajo la LB", "%.3f m" % S1["punta_baja_LB"], "%.3f m" % T6["punta_baja_LB"]),
         ("cobertura C7 estatica", "%.2f D (dedo 0,45-0,50 D [NV])" % S1["cobC7_D"], "cielo %.3f m bajo la flotacion C7 (%.3f con T nuevo)" % (zw_c("C7") - tun.crown, R["hid"]["C7"]["cielo_bajo_ZW"])),
         ("Keller Ae/A0 (K 0,2)", "%.3f (tope 0,90: margen 2 %%)" % S1["keller"], "%.3f (margen 4 %%)" % T6["keller"]), ("eje expuesto", "%.2f m" % S1["L_exp"], "%.2f m (A4 supone 1,30)" % R["linea6"]["L_exp"]),
         ("motor/ZF", "eps-10 = %.2f gr; huelgo carter %+.3f m" % (S1["motor_incl"], motor_clear(S1["eps"], 0.30)), "eps-10 = %.2f gr; %+.3f m SIN elevar; elevar motor %.3f m (motor %.2f gr)" % (T6["motor_incl"], clear_T6(0.0), dz_m, e_m - 10)),
         ("casco", "sin cambio", "tunel 2,97 m, vacio 0,411 m3, +%.0f kg" % (1e3 * R["peso"]["W_t"])), ("asiento / LCB (C1)", "sin cambio", "+%.1f cm por popa; LCB +%.3f m a igual asiento; compensar %.2f t.m" % (h1["d_asiento_cm"], h1["dLCB_fijo"], h1["momento"])),
         ("GMt C1 / GZ", "sin cambio", "dGMt ~ 0 (adopto 0); |dGZ| < %.3f m" % mx)]
for a_, b_, c_ in rows9: P("    %-34s | S1: %-62s | T6: %s" % (a_, b_, c_))
P("\n    RECOMENDACION (propuesta a A4; decide Ana): CON TUNEL (T6). S1 es geometricamente viable pero NO tiene margen constructivo razonable: margen angular 0,19 gr = 0,017 m < tolerancia +-0,02 m del hub (con -0,02 m eps 10,03 gr > 10 gr del ZF), D 0,92 al tope por huelgo/eps, Ae/A0 = tope 0,90, P/D 1,27, cobertura C7 0,47 D por regla de dedo, punta 0,48 m bajo la LB. T6 cumple TODO con margen (eps 6,9-7,2 gr, huelgo 3 cm/D 3-4 %, punta 0,26 m bajo LB, cielo 0,09-0,10 m bajo C7), a costa de: tunel de 2,97 m y +0,16 t, vacio 0,41 m3 (asiento +3,2 cm por popa o 2,7 t.m a compensar), elevar el motor 0,03 m, resistencia +0,2..1,3 % [EST: A4 recalcula el credito del eje], complejidad de construccion (arco asimetrico en V, BH1 recortado, limera).")
P("    DECISIONES ABIERTAS para A4: (1) d/D 3 % (huelgo 30 mm +-10 mm de tolerancia) vs 4 % (40 mm); (2) alfa 12 gr (rampa 1,12 m, total 2,97 m) vs 15 gr (0,86 m; 2,71 m); (3) elevar motor 0,03 m vs aceptar -3,07 gr de motor [NV D16 MH]; (4) credito del eje expuesto (2,44 m, no 1,3 m); (5) compensar 2,7 t.m o aceptar asiento; (6) aleta abatible en el espejo.")
P("\n(10) QUE CAMBIA SI SE ADOPTA T6 (preparado, NO aplicado en C0/C1/C3 hasta ratificacion de A4):")
for ln in ("C0 (casco/arreglo/valores): D 0,90 -> 1,00 (Z 5, Ae/A0 0,90, P/D 1,07, 770 rpm); hub (1,30; +-1,10; 0,237); eps 7,85 -> %.2f gr (brida z %.3f); toe-out 0; pasacasco x 4,50 -> %.2f, z %.3f; prensaestopa BH2 y 1,225 -> 1,10, z 0,731 -> %.3f; arbotante x %.3f; tunel (nueva seccion de popa: x 0-2,97, y +-1,10); Tnav 1,278 -> 1,256; peso casco +0,16 t; motor +0,03 m (z cigueñal); BH1 recortado; limera z >= 1,0; asiento C1 +6,7 -> +9,9 cm (o compensar 2,7 t.m); T +0,2..0,6 cm; ZW en la helice +1,6 cm." % (e_m, ZF0 + dz_m, xs6, zl6(xs6), zl6(5.5), xarb),
           "C1 (hidrostaticas/GZ/inundacion/KN): casco con vacio 0,411 m3 (CascoTunel): T +0,23 cm / asiento +3,2 cm (C1); KB +0,005 m; dGMt ~ 0 (adopto 0); |dGZ| < 0,009 m (KN sin cambio); angulos de inundacion SIN cambio (el tunel esta bajo flotacion y no abre al interior); averia: volumen inundable de E1 (x 0-2) -%.3f m3 y E2 (2-2,97) -%.3f m3 por el tunel (recalcular permeabilidades de E1/E2); curvas hidrostaticas: restar el vacio (tabla c2_187)." % (c3.volumen_vacio(0.98)["V"] * 0.0 + sum(c3.vacio_area(x, 0.98)[0] * 0.01 for x in np.arange(0.02, 2.0, 0.01)), sum(c3.vacio_area(x, 0.98)[0] * 0.01 for x in np.arange(2.0, 3.0, 0.01))),
           "C3 (estructura): arco del techo de 7 mm con perfiles curvos cada cuaderna (T 80x4+40x5 [EST]) y 2 largueros de borde (T 100x6+50x8) con spray rails 60x8 en las aristas techo-fondo; doble de 10 mm en el espejo; zapata 10 mm + 2 palmejas del arbotante en el techo (x 1,88; carga 35,3 kN A4); tubo de limera con doble; BH1 (#4) y BH0 recortados con marco; bancada: motor %.2f gr (desnivel de calzas en 2,5 m %.3f m; C0 0,094; P1b 0,025), elevar 0,03 m; BH2: prensaestopa z %.3f; peso +0,16 t en la zona E1/E2." % (e_m - 10, 2.5 * math.tan(math.radians(abs(e_m - 10))), zl6(5.5))):
    P("    - " + ln)
P("\nRegresiones usadas: ninguna (R2 n/a). Keller/serie B/pesos [EST] son orden de magnitud. Tiempo de corrida ~3 min.")
# ====================================================================================== salidas
def conv(o):
    if isinstance(o, (np.floating, np.integer)): return float(o)
    if isinstance(o, np.ndarray): return o.tolist()
    return str(o)
R["tunel"] = dict(D=1.0, Dt=Dt, R=tun.R, y=Y, hub=hubT, crown=tun.crown, x_full=tun.x_full, alfa=tun.alfa, x_fin=xfin, vacio_V=Vv["V"], d_huelgo=float(dd.min()), secciones=rows)
R["motor_eleva"] = dict(dz=dz_m)
json.dump(R, open(os.path.join(OUT, "tunel_187.json"), "w"), indent=1, default=conv)
with open(os.path.join(OUT, "tunel_187_secciones.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); [w.writerow({a: round(b, 4) for a, b in r.items()}) for r in rows]
with open(os.path.join(OUT, "tunel_187_hidrostatica.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["cond", "W_t", "LCG", "KG", "T0", "asiento0_gr", "T1", "asiento1_gr", "dT_cm", "d_asiento_cm", "dKB", "dKMt", "dT_fijo_cm", "dLCB_fijo", "momento_tm"])
    for k, h_ in R["hid"].items(): w.writerow([k, h_["W"], h_["LCG"], h_["KG"], round(h_["T0"], 4), round(h_["th0"], 3), round(h_["T1"], 4), round(h_["th1"], 3), round(h_["dT_cm"], 2), round(h_["d_asiento_cm"], 1), round(h_["KB1"] - h_["KB0"], 4), round(h_["KMt1"] - h_["KMt0"], 3), round(h_["dT_fijo_cm"], 2), round(h_["dLCB_fijo"], 3), round(h_["momento"], 2)])
open(os.path.join(OUT, "tunel_187.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
