"""A3-153..156 (C2): revision independiente de A4-119/121/123 (resistencia, propulsivos NPL, impacto motor).
Reproducir: cd calculos/agente3 && python3 -I c2_153_revision_a4.py -> salida_c2/revision_a4_153.txt
Implementacion PROPIA de: Savitsky 1964 (libre y acotado Lk<=Lw), Mercier-Savitsky 1973 (F22 Tabla 4 CSV, Eq. 18-20), Froude con C_R NTUA (F07 App. I, valores
transcriptos por A4 -> uso los mismos numeros de tabla, no los releo del PDF), y cadena MCR. Datos de entrada C1 de A4 (c2_resistencia.txt): D 32,908 t, T 0,952, S 80,4, bwl 5,166, iE 17,0, AT/AX 0,627, VCG 1,787, LCG 8,193.
Regresiones: ninguna (R2 n/a)."""
import os, csv, numpy as np
from scipy.optimize import fsolve, brentq
G, KN, RHO, NU = 9.80665, 0.514444, 1025.0, 1.1883e-6
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "salida_c2"); LOG = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); LOG.append(s)
cf57 = lambda Re: 0.075 / (np.log10(Re) - 2) ** 2
Lw, D_t, S, bwl, iE, WAT, T = 19.5, 32.908, 80.4, 5.166, 17.0, 0.627, 0.952
vol = D_t / 1.025
# ---------------- M1 Savitsky propio
def savitsky(Vkn, lcg, vcg=1.787, b=5.15, beta=19.14, CA=0.0004, Dt=D_t):
    V = Vkn * KN; Cv = V / np.sqrt(G * b); Dl = Dt * 1e3 * G
    CLb = Dl / (0.5 * RHO * V ** 2 * b ** 2)
    CL0 = brentq(lambda c: c - 0.0065 * beta * c ** 0.6 - CLb, 1e-6, 5.0)
    def eqs(z):
        tau, lam = z
        r1 = tau ** 1.1 * (0.012 * lam ** 0.5 + 0.0055 * lam ** 2.5 / Cv ** 2) - CL0
        lcp = lam * b * (0.75 - 1 / (5.21 * Cv ** 2 / lam ** 2 + 2.39))
        N = Dl / np.cos(np.radians(tau)); a = vcg - b / 4 * np.tan(np.radians(beta))
        V1 = V * np.sqrt(max(1 - 0.012 * tau ** 1.1 * lam ** 0.5 / np.cos(np.radians(tau)), 0.2))
        Df = 0.5 * RHO * V1 ** 2 * lam * b ** 2 / np.cos(np.radians(beta)) * (cf57(V1 * lam * b / NU) + CA)
        r2 = N * (lcg - lcp) - Df * a
        return [r1, r2 / (Dl * b)]
    tau, lam = fsolve(eqs, [3.5, 2.0])
    V1 = V * np.sqrt(1 - 0.012 * tau ** 1.1 * lam ** 0.5 / np.cos(np.radians(tau)))
    Df = 0.5 * RHO * V1 ** 2 * lam * b ** 2 / np.cos(np.radians(beta)) * (cf57(V1 * lam * b / NU) + CA)
    R = Dl * np.tan(np.radians(tau)) + Df / np.cos(np.radians(tau))
    Lk = lam * b + b * np.tan(np.radians(beta)) / (2 * np.pi * np.tan(np.radians(tau)))   # eslora de quilla mojada (Savitsky): Lk <= Lw
    return dict(tau=tau, lam=lam, Lk_Lw=Lk / Lw, R=R / 1e3, Cv=Cv)
def sav_acot(Vkn, lcg, **k):
    s = savitsky(Vkn, lcg, **k)
    if s["Lk_Lw"] <= 1: s["acot"] = False; return s
    x = brentq(lambda x: savitsky(Vkn, x, **k)["Lk_Lw"] - 1.0, 0.25 * Lw, lcg, xtol=1e-4)
    s2 = savitsky(Vkn, x, **k); s2["acot"] = True; s2["lcg_eq"] = x; s2["libre"] = s; return s2
P("=== (1) Savitsky propio, C1 plena, casco desnudo (b 5,15; beta 19,14; VCG 1,787; LCG 8,193) ===")
for V in (14, 17, 21, 25):
    s = sav_acot(V, 8.193)
    P(" V %4.1f kn: libre R %.1f kN tau %.2f Lk/Lw %.2f | %s R %.1f kN tau %.2f (Cv %.2f)" % (V, s.get("libre", s)["R"], s.get("libre", s)["tau"], s.get("libre", s)["Lk_Lw"], "ACOTADO" if s["acot"] else "libre", s["R"], s["tau"], s["Cv"]))
P("  Referencia A4-119 (M1 acotado, 21 kn): 33,1 kN, tau 3,89 gr. Barrido de LCG (sensibilidad) a 21 kn:")
for dx in (-0.4, -0.2, 0, 0.2):
    s = sav_acot(21, 8.193 + dx); P("   LCG %.2f: R %.1f kN tau %.2f %s" % (8.193 + dx, s["R"], s["tau"], "acot." if s["acot"] else "libre"))
# ---------------- M2 Mercier-Savitsky propio
rows = list(csv.reader(open(os.path.join(HERE, "..", "..", "fuentes", "F22_Tabla4_Mercier_Savitsky.csv")))); hdr = rows[0][1:]
FN = np.array([float(r[0]) for r in rows[1:]]); A = np.array([[float(x) for x in r[1:]] for r in rows[1:]])
def coef(Fn): return {h: float(np.interp(min(max(Fn, FN[0]), FN[-1]), FN, A[:, i])) for i, h in enumerate(hdr)}
def ms(Vkn, iE_=iE, W=WAT, B=bwl, Dt=D_t, CA=0.0004):
    V = Vkn * KN; v = Dt / 1.025; v3 = v ** (1 / 3); Fv = V / np.sqrt(G * v3)
    X = v3 / Lw; Z = v / B ** 3; U = np.sqrt(2 * iE_); a = coef(Fv)
    rd = (a["A1"] + a["A2"] * X + a["A4"] * U + a["A5"] * W + a["A6"] * X * Z + a["A7"] * X * U + a["A8"] * X * W + a["A9"] * Z * U + a["A10"] * Z * W
          + a["A15"] * W * W + a["A18"] * X * W * W + a["A19"] * Z * X * X + a["A24"] * U * W * W + a["A27"] * W * U * U)
    BT = B / T; Snd = 2.262 * np.sqrt(Lw / v3) * (1 + 0.046 * BT + 0.00287 * BT ** 2)
    lam = (45.359 / Dt) ** (1 / 3); CF100 = cf57(V * np.sqrt(lam) * Lw * lam / NU); CF = cf57(V * Lw / NU)
    rd += (CF - CF100 + CA) * 0.5 * Snd * Fv ** 2
    return rd * Dt * 1e3 * G / 1e3, Fv, rd
P("\n=== (2) Mercier-Savitsky propio (F22 Tabla 4; X=vol^(1/3)/L, Z=vol/B^3, U=sqrt(2 iE)) ===")
for V in (14, 17, 21, 25):
    R, Fv, rd = ms(V); P(" V %4.1f kn: Fn_vol %.2f R/Delta %.4f R %.1f kN %s" % (V, Fv, rd, R, "(dentro de 1,0-2,0)" if 1 <= Fv <= 2 else "(FUERA)"))
P("  Sensibilidad 21 kn: iE 15/17/19 gr: " + " / ".join("%.1f" % ms(21, iE_=i)[0] for i in (15, 17, 19)) + " kN ; AT/AX 0,3/0,63/0,9: " + " / ".join("%.1f" % ms(21, W=w)[0] for w in (0.3, 0.63, 0.9)) + " kN")
P("  Nota: el primer ensayo de A3 (A3-56, c03_mercier_savitsky.py) usaba ya X=vol^(1/3)/L, Z=vol/B^3, U=sqrt(2 iE): coincide con la errata de A4 (el 64,8 kN de A4-09 era de las definiciones erradas).")
# ---------------- M3 Froude + C_R NTUA
FNT = {3.62: ([0.220,0.275,0.330,0.385,0.441,0.496,0.550,0.605,0.659,0.715,0.770,0.825,0.881,0.932,0.990,1.042,1.103,1.151], [5.523,6.524,7.557,8.385,8.369,7.684,6.757,5.769,5.104,4.449,3.930,3.531,3.259,3.041,2.923,2.781,2.610,2.497]),
       4.23: ([0.220,0.273,0.328,0.384,0.440,0.493,0.548,0.603,0.657,0.713,0.767,0.821,0.877,0.931,0.985,1.038,1.100,1.144], [5.798,7.296,8.278,9.747,10.404,9.672,8.569,7.251,6.374,5.515,4.807,4.267,3.803,3.514,3.312,3.174,3.112,2.963])}
def m3(Vkn, cdl=4.33, CA=0.0004):
    V = Vkn * KN; Fn = V / np.sqrt(G * Lw); v = {k: np.interp(Fn, *FNT[k]) for k in FNT}
    cr = (v[4.23] + (v[4.23] - v[3.62]) / (4.23 - 3.62) * (cdl - 4.23)) * 1e-3
    return 0.5 * RHO * S * V ** 2 * (cf57(V * Lw / NU) + cr + CA) / 1e3, cr * 1e3, Fn
R3, cr3, Fn3 = m3(21)
P("\n=== (3) Froude/NTUA (C_R de A4 por CDL 3,62 y 4,23, extrapolado a CDL 4,33; R sobre S) ===")
P(" 21 kn: Fn %.3f C_R*1e3 %.2f R %.1f kN (A4: 34,3) ; C_R 4,23 sin extrapolar: %.1f kN ; Cf ITTC57 %.5f" % (Fn3, cr3, R3, m3(21, 4.23)[0], cf57(21 * KN * Lw / NU)))
Rs, Rm, Rn = sav_acot(21, 8.193)["R"], ms(21)[0], R3
P("\n=== (4) Comparacion a 21 kn, C1, casco desnudo [kN] ===")
P(" A3 propio: Savitsky acotado %.1f | M-S %.1f | NTUA %.1f | media %.1f ; A4: 33,1 / 32,6 / 34,3 (media 33,3). Dispersion A3-A4: %+.1f %% / %+.1f %% / %+.1f %%" % (Rs, Rm, Rn, (Rs + Rm + Rn) / 3, 100 * (Rs / 33.1 - 1), 100 * (Rm / 32.6 - 1), 100 * (Rn / 34.3 - 1)))
app, air = 3.98, 1.41
P(" R_tot C0 = casco(A4 M1 33,1) + 12 %% apend (3,98) + aire (1,41) = %.1f kN (C0 38,5 OK); con apendices fisicos 1,97: %.1f kN (-%.1f %%)" % (33.1 + app + air, 33.1 + 1.97 + air, 100 * (app - 1.97) / (33.1 + app + air)))
# ---------------- propulsivos NPL
P("\n=== (5) Propulsivos NPL (A4-121) ===")
w, t = -0.017, 0.020
eH = (1 - t) / (1 - w); P(" eta_H = (1-t)/(1-w) con w %.3f t %.3f -> %.3f ; P=0,883 -> eta_R implicita %.3f (A4: 0,964 / 0,92) OK aritmetica" % (w, t, eH, 0.883 / eH))
P(" CONTRASTE con F20 resumen de A2 (fuentes/F20, Sec. 4.3): t 0,05-0,15 (tipico 0,10; M~6: 0,07-0,12 a Fn 0,7-0,9) y eta_H*eta_R 0,82-0,88 (M~6, Fn 0,5-1,0); A4 lee t = 0,020 y P = 0,883 a Fn 0,78.")
P("  -> t de A4 (0,02) es 3-6 veces menor que el rango de A2 (0,07-0,12); P 0,883 es el extremo SUPERIOR del rango 0,82-0,88, no su centro. Banda honesta de P: 0,82-0,88 (centro 0,85) [lectura de grafico, sin R2; dispersion de puntos +-0,04-0,05].")
P("  Doble conteo: A4-30 resta 0,25 %/gr de eta_o por inclinacion del eje; la P del NPL ya incluye ejes inclinados 5-12,5 gr (via eta_R/estela): aplicar ambos penaliza dos veces (efecto de 2-3 % de potencia): declararlo.")
# ---------------- cadena MCR
P("\n=== (6) Cadena MCR (A4-123) ===")
def MCR(PE, eo, Pp, es=0.98, eg=0.97, ms_=0.15): return PE / (eo * Pp) / (es * eg) * (1 + ms_) / 0.90
PE_21 = 416.0
for (lab, PEx) in (("C0 (PE 416 kW, R 38,5 kN)", 416.0), ("motor real Delta 34,0 (R +3,1..3,9 %: PE 429 kW)", 416.0 * 1.035)):
    for eo in (0.58, 0.62):
        P(" %-48s eta_o %.2f: " % (lab, eo) + "  ".join("P %.2f -> %.0f kW" % (p, MCR(PEx, eo, p)) for p in (1.00, 0.93, 0.88, 0.85, 0.82)))
P("  A4 (P 0,88; Delta 32,9; eta_o 0,58): 1 096 kW. Mi cadena: %.0f kW (diferencia %.1f %% por eta_S eta_G 0,951 y margen 15 %% / 0,90)." % (MCR(416, 0.58, 0.88), 100 * (MCR(416, 0.58, 0.88) / 1096 - 1)))
P("  Con la banda P 0,82-0,85: (Delta 34,0, eta_o 0,58) %.0f-%.0f kW vs 1 102 instalados: NO cubre (+%.0f %% a +%.0f %%); con eta_o 0,62: %.0f-%.0f kW (%s)." % (MCR(416 * 1.035, .58, .85), MCR(416 * 1.035, .58, .82), 100 * (MCR(416 * 1.035, .58, .85) / 1102 - 1), 100 * (MCR(416 * 1.035, .58, .82) / 1102 - 1), MCR(416 * 1.035, .62, .85), MCR(416 * 1.035, .62, .82), "cubre solo con P>=0,85" if MCR(416 * 1.035, .62, .85) <= 1102 else "NO cubre"))
P("  Motor real: 2 x 551 kW es rating 2 (servicio medio, 1 900 rpm): para servicio continuo 516 kW (F53/F49 'RC') queda 1 032 kW.")
P("  D16 MH: peso 2 x (1 624..1 750 + 350) = 3,95-4,20 t (+0,99..+1,24 t): coincide con A3-150 (reviso: 3,948 / 4,200). OK.")
open(os.path.join(OUT, "revision_a4_153.txt"), "w", encoding="utf-8").write("\n".join(LOG) + "\n")
