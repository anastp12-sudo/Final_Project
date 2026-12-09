"""A3-192: REVISION INDEPENDIENTE del cierre v14 de A4 (A4-174...180). Recalcula con el modulo de A3 (casco.py + CascoTunel, n = 801) lo esencial:
(1) geometria del tunel d/D 4 %/alfa 12 (hub, eps, psi, rampa, largo, vacio, salida del eje, L_exp, huelgo punta-techo con malla modificada, Tnav, cielo vs flotacion C7);
(2) hidrostatica de las condiciones C1, C5, C7, E3-C5 de A4-179 (T, asiento, Tpp/Tpr, KMt, GMc) con el casco con vacio;
(3) aritmetica de A4: delta de C1, MCR/margen, autonomia, Keller; (4) corrimientos de equipos (viabilidad en el arreglo): volumen util del panol E5 a proa de x;
(5) sensibilidad de la condicion con seguridad en x 16,0 (objecion A3-193).
Reproducir: cd calculos/agente3 && python3 c2_192_revision_a4_v14.py -> salida_c2/revision_a4_v14_192.{txt,json}   (~4 min)
Solo LECTURA de calculos/agente4/cierre_v14/salida/*. Sin regresiones (R2 n/a). [EST] = supuesto; [NV] = no verificado."""
import os, sys, json, csv, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import c0_v14 as V
from c0_v14 import *
from c2_180_geom import M as MALLA, TREE, disco, eps_de, psi as psi_f, zk, zc, hc, ZW, cond as COND13
from scipy.spatial import cKDTree
OUT = os.path.join(HERE, "salida_c2"); A4S = os.path.join(HERE, "..", "agente4", "cierre_v14", "salida")
L = []; R = {}
def P(s=""): print(s); L.append(s)
P("A3-192 | Revision independiente del cierre v14 de A4 (A4-174...180). x desde espejo (+proa), y + estribor, z desde LB; SI.")
# ------------------------------------------------------------------ (1) geometria
P("\n(1) GEOMETRIA del tunel d/D 4 % / alfa 12 gr / p 15 % (CascoTunel, A3-187): hub = zfondo(1,30; 1,10) + (0,15 - 0,5) D_t")
xf = CT.x_fin(); vv = CT.volumen_vacio(0.95); xe = x_salida_eje(); ze = HUB + (xe - X_HUB) * math.tan(math.radians(EPS)); Lexp = (xe - X_HUB) / math.cos(math.radians(EPS))
TAU = 3.99; psi_v = EPS + TAU
Asl = 0.0; xs = np.arange(TUN.x0, xf, 0.01)
for x in xs:
    Q = CT.vacio_poly(x)
    if len(Q) < 3: continue
    zk_, m = CT.fondo_linea(x); res = np.abs(zk_ + m * Q[:, 0] - Q[:, 1]); ii = np.argsort(res)[:2]; ya, yb = sorted(Q[ii, 0]); Asl += (yb - ya) * math.sqrt(1 + m * m) * 0.01
Asl *= 2
G = dict(Dt=DT, hub=HUB, crown=TUN.crown, eps=EPS, psi=psi_v, x_fin=xf, rampa=xf - X_FULL, vacio=vv["V"], x_salida=xe, z_salida=ze, L_exp=Lexp, A_fondo_quitado=Asl, brida_z=Z_FL)
A4G = dict(Dt=1.080, hub=0.2299, crown=0.7699, eps=7.33, psi=11.32, x_fin=2.99, rampa=1.14, vacio=0.429, x_salida=3.66, L_exp=2.38, A_fondo_quitado=4.16)
for k in A4G: P("    %-16s A3 %8.4f | A4 %8.4f  -> %s" % (k, G[k], A4G[k], "coincide" if abs(G[k] - A4G[k]) <= 0.006 * max(1, abs(A4G[k])) else "DIFIERE"))
# huelgo punta-techo con la malla modificada (copia de malla_tunel de c2_187)
def malla_tunel(c3):
    t = c3.tun; keep = []
    for p in MALLA:
        x, y, z = p
        if 0 <= y and t.x0 <= x <= 4.0:
            zc_ = t.centro_z(x)
            if math.hypot(y - t.y, z - zc_) < t.R - 1e-9 and abs(z - zfondo(x, y)) < 1e-6: continue
        keep.append(p)
    arc = []
    for x in np.arange(t.x0, 4.0, 0.02):
        if len(c3.vacio_poly(x, +1)) < 3: continue
        zk_, m = c3.fondo_linea(x); zc_ = t.centro_z(x)
        for th in np.linspace(0, 2 * np.pi, int(2 * np.pi * t.R / 0.02), endpoint=False):
            y = t.y + t.R * math.cos(th); z = zc_ + t.R * math.sin(th)
            if z >= zk_ + m * y - 1e-9: arc.append((x, y, z))
    return np.vstack([np.array(keep), np.array(arc)])
Mt = malla_tunel(CT); Tt = cKDTree(Mt)
dsc = disco(D_PROP, HUB, EPS, Y_EJE); dk = Tt.query(dsc)[0]; G["huelgo_techo"] = float(dk.min())
P("    huelgo punta-techo (3D, malla modificada): %.4f m (d/D 4 %% = 0,040 m; con d/D 3 %% 0,030 m); si el techo se construye +-0,010 m: %.0f-%.0f %% del huelgo (3 %%: %.0f-%.0f %%)" % (dk.min(), 100 * 0.010 / 0.050, 100 * 0.010 / 0.030, 100 * 0.010 / 0.040, 100 * 0.010 / 0.020))
P("    punta baja bajo la LB %.3f m; psi = eps + tau = %.2f + %.2f = %.2f gr (A4 11,32); motor inclinado eps - 10 = %.2f gr proa abajo (limite del D16 MH [NV, pedido A2])" % (-dsc[:, 2].min(), EPS, TAU, psi_v, EPS - 10))
G["punta_baja"] = float(-dsc[:, 2].min())
# ------------------------------------------------------------------ (2) hidrostatica
P("\n(2) HIDROSTATICA con el casco CON vacio, condiciones de A4-179 (V14C: Delta, LCG, KG de condiciones_v14.json; asiento libre; T en Lw/2; n = 801)")
J14 = json.load(open(os.path.join(A4S, "condiciones_v14.json")))["V14C"]
P("    cond   W      LCG    KG    | A3: T      asiento cm  Tpp    Tpr    KMt    GMc  | A4: T      asiento cm  Tpp    Tpr    KMt    GMc  | dT mm  dasiento cm")
R["hid"] = {}
for k in ("L0", "C1", "C5", "C7", "E3-C5"):
    d = J14[k]; T, th = equilibrio(d["W"], d["LCG"], (d["T"], d["asiento_deg"])); h = hid(T, th)
    Tpp = T + (LW / 2) * math.tan(math.radians(th)); Tpr = T - (LW / 2) * math.tan(math.radians(th)); tr = 100 * LW * math.tan(math.radians(th))
    fs = (d["KMt"] - d["KG"] - d["GMc"]) * d["W"]         # superficies libres de A4 [t m] = (KMt - KG - GMc) * W
    gmc = h["KMt"] - d["KG"] - fs / d["W"]
    R["hid"][k] = dict(W=d["W"], LCG=d["LCG"], KG=d["KG"], T=T, asiento_cm=tr, Tpp=Tpp, Tpr=Tpr, KMt=h["KMt"], GMc=gmc, KB=h["KB"], Vv=h["Vv"], A4=dict(T=d["T"], asiento_cm=d["asiento_cm"], Tpp=d["Tpp"], Tpr=d["Tpr"], KMt=d["KMt"], GMc=d["GMc"]))
    P("    %-6s %6.3f %6.3f %5.3f | %.4f %+6.1f   %.3f  %.3f  %.3f  %.3f | %.4f %+6.1f   %.3f  %.3f  %.3f  %.3f | %+.1f  %+.1f" % (k, d["W"], d["LCG"], d["KG"], T, tr, Tpp, Tpr, h["KMt"], gmc, d["T"], d["asiento_cm"], d["Tpp"], d["Tpr"], d["KMt"], d["GMc"], 1000 * (T - d["T"]), tr - d["asiento_cm"]))
# ------------------------------------------------------------------ (3) aritmetica de A4
P("\n(3) ARITMETICA de A4 (A4-174/176/177), de la tabla v14")
A175 = json.load(open(os.path.join(A4S, "a4_175.json")))["adop"]
dm = 1.10 + 0.161 + 0.040; marg = 0.15 * dm
P("    Delta C1: +%.3f (motor 1,10 + tunel 0,161 + helices 0,040) + margen 15 %% SUMA %.3f = +%.3f t -> %.3f t (A4 34,404): %s" % (dm, marg, dm + marg, 32.908 + dm + marg, "coincide" if abs(32.908 + dm + marg - 34.404) < 0.005 else "DIFIERE"))
P("    Margen de MCR disponible = 1,15 x 1102 / %.1f - 1 = %.1f %% (A4 13,4 %%); req +%.1f %% sobre 1102 instalados" % (A175["MCR"], 100 * (1.15 * 1102 / A175["MCR"] - 1), 100 * (A175["MCR"] / 1102 - 1)))
aut = 4315 / A175["q"]; P("    Autonomia = 4315 L / %.2f L/MN = %.1f MN (A4 367); con reserva 20 %% = %.1f MN (A4 306); exigido 300 x 1,2 = 360 MN -> margen %.1f %%; con la cota superior (+2,47 %% de R) A4 da 363 MN: margen %.1f %%" % (A175["q"], aut, aut / 1.2, 100 * (aut / 360 - 1), 100 * (363 / 360 - 1)))
T_sev = A175["T_SEV"]; hmin = 0.378
for Kk in (0.1, 0.2):
    dp = 101325 + 1025 * 9.80665 * hmin - 1704; ae = (1.3 + 0.3 * 5) * T_sev * 1e3 / (D_PROP ** 2 * dp) + Kk
    P("    Keller (K %.1f, T severo %.2f kN, h %.3f m, pv 1704 Pa): Ae/A0 >= %.3f (A4 %.3f); con T +5 %%: %.3f" % (Kk, T_sev, hmin, ae, A175["k2"] if Kk == 0.2 else A175["k1"], (1.3 + 0.3 * 5) * T_sev * 1.05e3 / (D_PROP ** 2 * dp) + Kk))
R["keller"] = dict(K02=(1.3 + 1.5) * T_sev * 1e3 / (D_PROP ** 2 * (101325 + 1025 * 9.80665 * hmin - 1704)) + 0.2)
P("    arco: 2phi = 91 gr; Z 5 -> fraccion 2phi Z/360 = %.2f; Z 4 -> %.2f (< 1,0 + holgura: Blount 3.3)" % (91 * 5 / 360, 91 * 4 / 360))
# ------------------------------------------------------------------ (4) corrimientos de equipos
P("\n(4) CORRIMIENTOS de equipos (A4-174 punto 5; A4-178 C0-15): viabilidad en el arreglo de A3")
def hy(x, z): return float(c0.semimanga(np.array([x]), np.array([z]))[0])
xs = np.arange(14.2, 17.8, 0.05); wv = []
for x in xs:
    zz = np.arange(1.0, 1.8, 0.02); wv.append(np.mean([max(0, min(1.0, hy(x, z) - 0.03) - 0.45) for z in zz]) * 0.8)
wv = np.array(wv); vt = np.trapezoid(wv, xs); xcg = np.trapezoid(wv * xs, xs) / vt
P("    Panol E5, modulo de estribor (x 14,2-17,8, y 0,45-1,0, z 1,0-1,8, forro 0,03 m): volumen util %.2f m3, centroide x %.2f; a proa de x 16,0: %.2f m3; de 17,0: %.2f m3 (%.0f %% del total)" % (vt, xcg, np.trapezoid(wv[xs >= 16.0], xs[xs >= 16.0]), np.trapezoid(wv[xs >= 17.0], xs[xs >= 17.0]), 100 * np.trapezoid(wv[xs >= 17.0], xs[xs >= 17.0]) / vt))
P("    -> el centro de masa de lo estibado en el panol no puede pasar de ~x 16,3 (espacio util se cierra a proa por el casco, p_c 1,3). Seguridad 0,275 t incluye la balsa (0,14 t, RAFT x 14,6-16,0, centro 15,3; arreglo_general.json): x 17,0 requeriria el resto (0,135 t) en x 18,8 (caja de cadenas): NO es defendible. Propongo x 16,0 (A3-193).")
x_phys = (0.15 * 19.3 + 0.15 * 18.4 + 0.10 * 16.1) / 0.40
P("    Fondeo movil 0,40 t: centro fisico del desglose [EST] (ancla+molinete 0,15 t x 19,3; cadena 0,15 t x 18,4; estachas/defensas 0,10 t x 16,1) = x %.2f -> x 18,2 RATIFICADO (caja de cadenas x 18,2-19,0 existe en el arreglo; A4-92 lo habia dejado en 16,0 por prudencia)." % x_phys)
_d = J14["C1"]; _h = hid(R["hid"]["C1"]["T"], 0.0)
for nm, ax_, sx_ in (("A4 (ancla 18,2; seguridad 17,0)", 18.2, 17.0), ("A3 (ancla 18,2; seguridad 16,0)", 18.2, 16.0), ("sin corrimientos (16,0; 15,0)", 16.0, 15.0)):
    dLCG = (0.4 * (ax_ - 18.2) + 0.275 * (sx_ - 17.0)) / _d["W"]      # respecto de V14C de A4 (ancla 18,2; seg 17,0)
    dtr = -_d["W"] * dLCG / _h["MTC"]                                     # cm (+ por popa); MTC [t m/cm] a T de C1
    P("    %-34s LCG C1 %.4f m (dx %+.4f)  asiento %+.1f cm (A4 V14C %+.1f; MTC %.3f t m/cm)" % (nm, _d["LCG"] + dLCG, dLCG, _d["asiento_cm"] + dtr, _d["asiento_cm"], _h["MTC"]))
R["geom"] = G
json.dump(R, open(os.path.join(OUT, "revision_a4_v14_192.json"), "w"), indent=1, default=float)
open(os.path.join(OUT, "revision_a4_v14_192.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
