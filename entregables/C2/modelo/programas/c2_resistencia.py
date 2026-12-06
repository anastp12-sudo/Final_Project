"""C2.1 (A4-119/120) Resistencia al avance por 3 metodos, curva R(V)/PE(V) 0-26 kn, cargas, mar, profundidad, corriente.
Reproducir:  cd calculos/agente4 && python3 -I c2_resistencia.py   ->  c2_salida/c2_resistencia.txt, c2_R_V.csv
Unidades SI: m, t, kN, kW, kn (1 kn = 0,514444 m/s). Fuente de cada formula en el comentario.

Metodos (todos casco desnudo + CA; apendices y aire se suman aparte, igual para los tres):
 M1  Savitsky 1964 acotado Lk<=Lw (potencia.savitsky_acotado; base fisica de planeo, con equilibrio de fuerzas y momentos). Valido Cv>=1 (V>=13,8 kn).
     Es el de C0 (A4-13). No es regresion (no tiene R^2); incertidumbre +-20-30 % por Lk>Lw (A4-34).
 M2  Mercier-Savitsky 1973 (F22 Eq. 18-20, F26; Tabla 4 en fuentes/F22_Tabla4_Mercier_Savitsky.csv): REGRESION n = 1285 puntos, 118 modelos, 7 series;
     R^2 NO informado por la fuente (error < 10 % en el 90 % de los casos); rango Fn_vol 1,0-2,0 (V 10,9-21,7 kn aqui) => orden de magnitud / cota.
     CORRECCION A4-09: X = vol^(1/3)/L, Z = vol/B^3, U = sqrt(2 iE) (F22, leido de imagen); resist2.py usaba L/vol^(1/3), B^3/vol e iE^2 (erroneo).
 M3  Froude con CR medido de la serie NTUA (F07 Apendice I: L/B 4,00, CDL 3,00/3,62/4,23 'S'; ITTC-57 para CF): n = 60+ puntos medidos por CDL,
     NO es regresion; EXTRAPOLADO (L/B 3,5-3,85 < 4,00; CDL 4,6 > 4,23; forma doble pantoque alabeado) => orden de magnitud / cota. Fn 0,22-1,14.
"""
import os, sys, csv
import numpy as np
from dataclasses import replace
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "..", "agente3"))
OUT = os.path.join(H, "c2_salida"); os.makedirs(OUT, exist_ok=True)
from params import OPCION_B_21M, RHO_SW, NU_SW, G, KN
import potencia
from potencia import cf_ittc57
import casco as C

RHO = RHO_SW * 1000.0   # kg/m3
Lw = 19.5
c = C.Casco()
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=7.85 + 1.4, eta_G=0.97)   # = cierre_v13

# condiciones (C1 canonico: c1_salida/c1_a118_canonico.csv): id, Delta t, LCG m, KG m, T m (Lw/2), asiento cm (+popa)
CONDS = {"C1 plena":   (32.908, 8.193, 1.787, 0.952, 6.7),
         "C5 llegada": (29.235, 8.684, 1.838, 0.917, -9.3),
         "C7 ligera":  (27.642, 8.726, 1.818, 0.894, -9.6)}

L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)

# ------------------------------------------------------------------ geometria de la condicion
def geom(cond):
    D, lcg, kg, T, ast_cm = CONDS[cond]
    ast = np.degrees(np.arctan(ast_cm / 100.0 / Lw))
    h = c.hidrostaticas(T, asiento_deg=ast)
    tt = np.tan(np.radians(ast)); Tx = lambda x: T + (Lw / 2 - x) * tt
    xs = h["x_stem"]
    # semiangulo de entrada iE de la flotacion: recta por los puntos a 0,8 y 1,0 de la eslora de flotacion (media de 3 definiciones)
    def y_wl(x): return float(c.semimanga(x, Tx(x))[0])
    ies = []
    for f in (0.70, 0.80, 0.90):
        x = f * xs; ies.append(np.degrees(np.arctan(y_wl(x) / (xs - x))))
    iE = float(np.mean(ies))
    # area de espejo inmersa: seccion en x = T0 tan(rake) (donde el espejo inclinado llega a la quilla) bajo Tx(0)
    x_t = Tx(0.0) * c.tanr + 1e-3
    A_T = float(c.area_momentos(x_t, Tx(x_t))[0][0]) if hasattr(c, "area_momentos") else 0.0
    A_X = h["Am_max"]
    return dict(D=D, lcg=lcg, kg=kg, T=T, ast=ast, V=h["V"], Delta_h=h["Delta"], S=h["S"], bwl=h["bwl"], Am=h["Am_max"], A_T=A_T, AT_AX=A_T / A_X,
                iE=iE, iE_rango=(min(ies), max(ies)), Awp=h["Awp"], xs=xs, LCB=h["LCB"])

# ------------------------------------------------------------------ M1 Savitsky
def m1(cond, V_kn):
    g = geom_cache[cond]
    s = potencia.savitsky_acotado(d0, g["D"], g["lcg"], g["kg"], V_kn=V_kn)
    # casco desnudo = R_casco (N sin tau + Rf cos tau, incluye CA 0,0004); aire se suma aparte; apendices aparte
    return dict(R_bare=s["R_casco_kN"], tau=s["tau"], Cv=s["Cv"], Lk_Lw=s["Lk_Lw"], valido=(s["Cv"] >= 1.0))

# ------------------------------------------------------------------ M2 Mercier-Savitsky (definiciones F22)
_rows = list(csv.reader(open(os.path.join(H, "..", "..", "fuentes", "F22_Tabla4_Mercier_Savitsky.csv"))))
_hdr = _rows[0]; _FN = np.array([float(r[0]) for r in _rows[1:]]); _A = np.array([[float(x) for x in r[1:]] for r in _rows[1:]])
_ix = {n: i for i, n in enumerate(_hdr[1:])}
def ms_rd(FnV, X, Z, U, W):
    Fc = min(max(FnV, 1.0), 2.0)
    a = {n: np.interp(Fc, _FN, _A[:, i]) for n, i in _ix.items()}
    return (a["A1"] + a["A2"] * X + a["A4"] * U + a["A5"] * W + a["A6"] * X * Z + a["A7"] * X * U + a["A8"] * X * W + a["A9"] * Z * U
            + a["A10"] * Z * W + a["A15"] * W * W + a["A18"] * X * W * W + a["A19"] * Z * X * X + a["A24"] * U * W * W + a["A27"] * W * U ** 2)

def m2(cond, V_kn, iE=None, AT_AX=None, B=None, CA=0.0004):
    g = geom_cache[cond]; V = V_kn * KN; vol = g["D"] / RHO_SW
    iE = g["iE"] if iE is None else iE; W = g["AT_AX"] if AT_AX is None else AT_AX; B = g["bwl"] if B is None else B
    v3 = vol ** (1 / 3); FnV = V / np.sqrt(G * v3)
    X = v3 / Lw; Z = vol / B ** 3; U = np.sqrt(2 * iE)
    r100 = ms_rd(FnV, X, Z, U, W)                      # R/Delta de la nave de 100 000 lb (ITTC-47, CA = 0)
    BT = B / g["T"]; S_nd = 2.262 * np.sqrt(Lw / v3) * (1 + 0.046 * BT + 0.00287 * BT ** 2)   # S/vol^(2/3) (F22 Eq. 20, +-9 %)
    lam = (45.359 / g["D"]) ** (1 / 3)                                          # L_100k / L_real = (45,359 t / Delta)^(1/3)
    V100 = V * np.sqrt(lam); L100 = Lw * lam
    CF100 = cf_ittc57(V100 * L100 / NU_SW); CF = cf_ittc57(V * Lw / NU_SW)
    corr = (CF - CF100 + CA) * 0.5 * S_nd * FnV ** 2     # F22 Eq. 19 (el 1/2 sale de R/(rho g vol) = 0,5 CF S/vol^(2/3) Fn_vol^2: identidad)
    rd = r100 + corr
    return dict(R_bare=rd * g["D"] * 1000 * G / 1e3, FnV=FnV, valido=(1.0 <= FnV <= 2.0), r100=r100, corr=corr, S_nd=S_nd)

# ------------------------------------------------------------------ M3 NTUA (CR medido, F07 Apendice I, L/B 4,00 'S')
FN_T = {  # CDL: (Fn, CR*1e3)
 3.00: ([0.222,0.276,0.331,0.385,0.441,0.496,0.551,0.607,0.661,0.717,0.773,0.826,0.885,0.939,0.994,1.045,1.098,1.147],
        [4.712,5.743,6.852,6.975,6.782,5.871,5.238,4.469,3.885,3.465,3.171,2.879,2.677,2.517,2.395,2.268,2.119,1.943]),
 3.62: ([0.220,0.275,0.330,0.385,0.441,0.496,0.550,0.605,0.659,0.715,0.770,0.825,0.881,0.932,0.990,1.042,1.103,1.151],
        [5.523,6.524,7.557,8.385,8.369,7.684,6.757,5.769,5.104,4.449,3.930,3.531,3.259,3.041,2.923,2.781,2.610,2.497]),
 4.23: ([0.220,0.273,0.328,0.384,0.440,0.493,0.548,0.603,0.657,0.713,0.767,0.821,0.877,0.931,0.985,1.038,1.100,1.144],
        [5.798,7.296,8.278,9.747,10.404,9.672,8.569,7.251,6.374,5.515,4.807,4.267,3.803,3.514,3.312,3.174,3.112,2.963])}
def cr_cdl(Fn, cdl):
    """CR*1e3 a Fn: interpola en Fn dentro de cada CDL y extrapola LINEAL en CDL (ultimos dos: 3,62 y 4,23) si cdl > 4,23."""
    v = {}
    for k, (fn, cr) in FN_T.items():
        pts = [(a, b) for a, b in zip(fn, cr) if b is not None]
        v[k] = np.interp(Fn, [p[0] for p in pts], [p[1] for p in pts])
    if cdl <= 4.23: return float(np.interp(cdl, [3.0, 3.62, 4.23], [v[3.0], v[3.62], v[4.23]]))
    return float(v[4.23] + (v[4.23] - v[3.62]) / (4.23 - 3.62) * (cdl - 4.23))
def m3(cond, V_kn, CA=0.0004):
    g = geom_cache[cond]; V = V_kn * KN; Fn = V / np.sqrt(G * Lw)
    cdl = g["V"] / (0.1 * Lw) ** 3
    cr = cr_cdl(Fn, cdl) * 1e-3
    Re = V * Lw / NU_SW
    R = 0.5 * RHO * g["S"] * V ** 2 * (cf_ittc57(Re) + cr + CA) / 1e3
    return dict(R_bare=R, Fn=Fn, cdl=cdl, cr=cr * 1e3, valido=(0.22 <= Fn <= 1.14))

# ------------------------------------------------------------------ apendices (fisico, [EST] geometria) y aire
def apendices(V_kn, psi_deg=13.8):
    """[EST: no hay planos de apendices] 2 ejes expuestos 2,5 m x 0,10 m a psi 13,8 (Hoerner: carga normal Cd 1,1 sobre V sin(psi) + friccion), 2 arbotantes
    (cuerda 0,35, espesor 0,042, altura mojada 0,5: Cf ITTC-57 x (1 + 2 t/c + 60 (t/c)^4)), 2 timones (A_total = Lw T / 30 = 0,62 m2, F20 'cerca de 1/30'), 2 cubos 0,18 m.
    Factor de interferencia 1,5 (Hoerner: +25-50 %). Devuelve kN."""
    V = V_kn * KN; q = 0.5 * RHO * V ** 2; a = np.radians(psi_deg)
    dsh, Lsh = 0.10, 2.5
    D_shaft = 2 * q * (1.1 * dsh * Lsh * np.sin(a) ** 3 + cf_ittc57(V * dsh / NU_SW + 1) * np.pi * dsh * Lsh * np.cos(a)) if V > 0 else 0.0
    ch, tc, hh = 0.35, 0.12, 0.5
    Sa = 2 * ch * hh * 2; k = 1 + 2 * tc + 60 * tc ** 4
    D_strut = q * Sa * cf_ittc57(V * ch / NU_SW + 1) * k
    Sr, cr_ = 0.62, 0.5
    D_rud = q * Sr * cf_ittc57(V * cr_ / NU_SW + 1) * k
    D_hub = 2 * q * (np.pi * 0.18 * 0.3) * cf_ittc57(V * 0.3 / NU_SW + 1)
    fisico = (D_shaft + D_strut + D_rud + D_hub) / 1e3
    return dict(fisico=fisico, con_interf=1.5 * fisico, ejes=D_shaft / 1e3, arbotantes=D_strut / 1e3, timones=D_rud / 1e3, cubos=D_hub / 1e3)

def aire(V_kn):
    V = V_kn * KN
    return 0.5 * 1.225 * V ** 2 * 0.8 * (0.9 * d0.B * d0.cabina_h * 2.0 + 0.5 * d0.B * 1.0) / 1e3     # igual a potencia.savitsky (Cd 0,8 x A frontal 19,7 m2)

# ------------------------------------------------------------------ main
geom_cache = {k: geom(k) for k in CONDS}
P("=== C2.1 Resistencia (A4-119/120) ===")
P("Geometria por condicion (casco.py v13, T en Lw/2 con asiento de C1):")
for k, g in geom_cache.items():
    P(f"  {k:11s} Delta {g['D']:.3f} t (hidr. {g['Delta_h']:.3f}) vol {g['V']:.2f} m3 T {g['T']:.3f} asiento {g['ast']:+.3f} gr S {g['S']:.1f} m2 bwl {g['bwl']:.3f} Am {g['Am']:.3f} A_T {g['A_T']:.3f} "
      f"AT/AX {g['AT_AX']:.3f} iE {g['iE']:.1f} gr (rango {g['iE_rango'][0]:.1f}-{g['iE_rango'][1]:.1f}) CDL {g['V']/(0.1*Lw)**3:.2f} CB {g['V']/(Lw*g['bwl']*g['T']):.3f} S/vol^(2/3) {g['S']/g['V']**(2/3):.2f}")

VS = [4, 6, 8, 10, 12, 14, 16, 18, 20, 21, 22, 23, 24, 25, 26]
rows = []
for cond in CONDS:
    P(f"\n--- {cond}: R casco desnudo [kN] por metodo (valido solo donde se indica); R_tot = casco + apendices(12 % C0) + aire ---")
    P(f"{'V kn':>5s} {'Fn':>5s} {'FnV':>5s} {'Cv':>5s} | {'M1 Sav':>7s} {'M2 M-S':>7s} {'M3 NTUA':>8s} | {'app12%':>6s} {'app fis':>7s} {'aire':>5s} | {'Rtot M1':>7s} {'PE M1':>6s} {'Rtot M3':>7s} {'PE M3':>6s} val1/2/3")
    for V in VS:
        a1 = m1(cond, V) if V >= 4 else None
        a2 = m2(cond, V); a3 = m3(cond, V)
        ap = apendices(V); ai = aire(V)
        a12 = 0.12 * a1["R_bare"]
        r1 = a1["R_bare"] + a12 + ai; r3 = a3["R_bare"] + 0.12 * a3["R_bare"] + ai; r2 = a2["R_bare"] + 0.12 * a2["R_bare"] + ai
        rows.append(dict(cond=cond, V=V, Fn=a3["Fn"], FnV=a2["FnV"], Cv=a1["Cv"], R1=a1["R_bare"], R2=a2["R_bare"], R3=a3["R_bare"], app12=a12, app_fis=ap["con_interf"], aire=ai,
                         Rt1=r1, Rt2=r2, Rt3=r3, PE1=r1 * V * KN, PE2=r2 * V * KN, PE3=r3 * V * KN, tau=a1["tau"], v1=a1["valido"], v2=a2["valido"], v3=a3["valido"]))
        P(f"{V:5.1f} {a3['Fn']:5.2f} {a2['FnV']:5.2f} {a1['Cv']:5.2f} | {a1['R_bare']:7.1f} {a2['R_bare']:7.1f} {a3['R_bare']:8.1f} | {a12:6.2f} {ap['con_interf']:7.2f} {ai:5.2f} | {r1:7.1f} {r1*V*KN:6.0f} {r3:7.1f} {r3*V*KN:6.0f}  {int(a1['valido'])}/{int(a2['valido'])}/{int(a3['valido'])}")
with open(os.path.join(OUT, "c2_R_V.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# ------------------------------------------------------------------ sensibilidad M2 (iE, AT/AX, B) y M3 (CDL)
g = geom_cache["C1 plena"]
P("\n=== Sensibilidad a 21 kn, C1 plena (casco desnudo, kN) ===")
P(f"M1 Savitsky acotado: {m1('C1 plena',21)['R_bare']:.1f}  (libre sin acotar: ver A4-34: -8,6 %)")
for ie in (10, 12, 15, g["iE"], 20):
    P(f"M2 M-S iE {ie:5.1f} gr (AT/AX {g['AT_AX']:.2f}, B {g['bwl']:.2f}): {m2('C1 plena',21,iE=ie)['R_bare']:.1f}")
for w_ in (0.1, 0.2, 0.3, 0.4, 0.5):
    P(f"M2 M-S AT/AX {w_:.2f}: {m2('C1 plena',21,AT_AX=w_)['R_bare']:.1f}")
P(f"M2 M-S con B = 5,45 (pantoque): {m2('C1 plena',21,B=5.45)['R_bare']:.1f}")
import resist2
_r = resist2.mercier_savitsky(d0, g["D"], 21.0, g["S"], Lw, AT_AX=0.5, ie_deg=10.0)
P(f"M2 con resist2.py (A4-09; X=L/vol^(1/3), U=iE^2, iE 10, AT/AX 0,5): {_r['R_casco_kN']:.1f} kN  <- ERRATA: definiciones distintas de F22 (ver docstring)")
for cd in (4.23, g['V']/(0.1*Lw)**3):
    Fn = 21 * KN / np.sqrt(G * Lw); R = 0.5 * RHO * g["S"] * (21 * KN) ** 2 * (cf_ittc57(21 * KN * Lw / NU_SW) + cr_cdl(Fn, cd) * 1e-3 + 4e-4) / 1e3
    P(f"M3 NTUA CDL {cd:.2f}: CR*1e3 {cr_cdl(Fn, cd):.2f} -> R {R:.1f} kN")
P(f"Dinamica: NTUA trim ~2,2-2,3 gr a Fn 0,78 (F07) vs Savitsky tau {m1('C1 plena',21)['tau']:.2f} gr (acotado).")

# ------------------------------------------------------------------ apendices
P("\n=== Apendices [EST geometria] ===")
for V in (14, 21, 25):
    ap = apendices(V); r = m1("C1 plena", V)["R_bare"]
    P(f"V {V} kn: ejes {ap['ejes']:.2f} arbotantes {ap['arbotantes']:.2f} timones {ap['timones']:.2f} cubos {ap['cubos']:.2f} = {ap['fisico']:.2f} kN; x1,5 interf. = {ap['con_interf']:.2f} kN = {100*ap['con_interf']/r:.1f} % de R_casco(M1) vs 12 % de C0 = {0.12*r:.2f} kN")

# ------------------------------------------------------------------ mar: resistencia anadida (F08, orden de magnitud)
P("\n=== Mar de proa: resistencia anadida (orden de magnitud; F08 Fig. 11: pico RAO ~6 a lambda/L 1,2-1,4, solo Fn 0,34; forma lognormal [EST]) ===")
def Raw_irreg(Hs, Tp, Fscale=1.0, bwl=5.27, cond="C1 plena", Vkn=21.0):
    w = np.linspace(0.2, 4.0, 4000); lam = 2 * np.pi * G / w ** 2
    S = (5 / 16) * Hs ** 2 * (2 * np.pi / Tp) ** 4 / w ** 5 * np.exp(-1.25 * (2 * np.pi / Tp / w) ** 4)     # Bretschneider/ITTC (Hs, Tp)
    # encuentro: la RAO de F08 esta en funcion de lambda/L (no de w_e); con V = 21 kn la ola de proa se encuentra mas rapido: se usa lambda/L (misma convencion de F08)
    rao = 6.0 * Fscale * np.exp(-0.5 * (np.log(lam / Lw / 1.3) / 0.45) ** 2)
    f = rao * RHO * G * bwl ** 2 / Lw / 1e3 * 2 * S    # kN/(m^2 s/rad): R = int 2 S(w) Raw/A^2 dw  (A^2 = 2 S dw)
    return float((np.trapezoid if hasattr(np,'trapezoid') else np.trapz)(f, w))
for Hs, Tps in ((4.0, (6.0, 7.5, 9.0)), (2.0, (4.5, 5.5, 6.5))):
    for Tp in Tps:
        R0 = Raw_irreg(Hs, Tp); r_c = m1("C1 plena", 21)["R_bare"] * 1.12 + aire(21)
        P(f"Hs {Hs:.0f} m Tp {Tp:.1f} s: R_aw = {R0:.1f} kN = {100*R0/r_c:.0f} % de R_tot calma (21 kn, C1); x2 si el RAO a Fn 0,78 fuese el doble: {2*R0:.1f} kN")
P("Lectura: orden de magnitud con +-50-100 % (RAO de otra forma, Fn 0,34 vs 0,78, mar de proa pura, forma lognormal supuesta); NO es valor adoptado.")

# ------------------------------------------------------------------ profundidad restringida (Schlichting, [NV de memoria; verificar F-nueva]) y corriente
P("\n=== Profundidad restringida (Schlichting-Lackenby: dV/V = 0,1242 (Ax/h^2 - 0,05)^0,5 + 1 - tanh(g h/V^2)^0,25; [NV: de memoria, no esta en fuentes/]; Fn_h < ~0,9 desplazamiento) ===")
Am = g["Am"]
def dVV(h, Vkn):
    V = Vkn * KN; a = max(Am / h ** 2 - 0.05, 0.0)
    return 0.1242 * np.sqrt(a) + 1 - np.tanh(G * h / V ** 2) ** 0.25
R1 = {v: m1("C1 plena", v)["R_bare"] * 1.12 + aire(v) for v in (14, 16, 18, 19, 20, 21, 22, 23)}
for h in (30.0, 20.0, 15.0, 12.0, 10.0, 8.0, 6.0):
    v = 21; Fh = v * KN / np.sqrt(G * h)
    P(f"h {h:4.0f} m (h/T {h/g['T']:.0f}) Fn_h {Fh:.2f}  dV/V {100*dVV(h,v):4.1f} % (valido solo Fn_h < 0,9: {'si' if Fh < 0.9 else 'NO, transcritico/supercritico: sin metodo'})")
P("Fn_h(21 kn) = 1,0 en h = 11,9 m; Fn_h = 0,9 en h = 14,7 m. En canales de Bahia Blanca/Rio de la Plata (profundidades de 10-14 m [NV]) la lancha pasa por Fn_h 0,9-1,1 a 21 kn: zona critica; "
  "para casco semiplaneante la literatura (Savitsky) indica que la resistencia en Fn_h > 1 puede ser MENOR que la de agua profunda; sin datos propios se reporta como riesgo y se propone limitar a 14-16 kn en canales < 15 m (coincide con el minimo de 14 kn del Agregado 2).")

P("\n=== Corriente (efecto sobre velocidad sobre fondo, no sobre R(V_agua)) [valor de la corriente NV: 1-3 kn de marea en Bahia Blanca] ===")
for Uc in (-3, -2, 0, 2, 3):
    Vw = 21.0; Vg = Vw + Uc
    P(f"corriente {Uc:+d} kn (+ = a favor): Vg {Vg:.0f} kn, tiempo por MN x{Vw/Vg:.2f}, combustible por MN x{Vw/Vg:.2f} a 21 kn de agua (potencia igual); para mantener 21 kn sobre fondo contra 2 kn: V_agua 23 kn -> R_tot M1 {m1('C1 plena',23)['R_bare']*1.12+aire(23):.1f} kN (+{100*((m1('C1 plena',23)['R_bare']*1.12+aire(23))/(m1('C1 plena',21)['R_bare']*1.12+aire(21))-1):.0f} %), PE x{(m1('C1 plena',23)['R_bare']*1.12+aire(23))*23/((m1('C1 plena',21)['R_bare']*1.12+aire(21))*21):.2f}" if Uc == -2 else
      f"corriente {Uc:+d} kn (+ = a favor): Vg {Vg:.0f} kn, tiempo/combustible por MN x{Vw/Vg:.2f} a 21 kn de agua")
P("Remolque: no aplica como requisito de proyecto (la lancha no remolca); el empuje a 0 kn (bollard) se calcula en C2.8.")


# ------------------------------------------------------------------ curva de DISENO compuesta y condiciones
P("\n=== Curva de DISENO R(V), PE(V): V >= 14 kn = M1 (Savitsky acotado); V < 14 kn = M3 (NTUA, extrapolado) x [M1(14)/M3(14)] (continuidad; REFERENCIA / ORDEN DE MAGNITUD, no se usa para dimensionar) ===")
P("R_tot = R_casco x 1,12 (apendices C0; la estimacion fisica da ~6 % a 21 kn, ver arriba: el 12 % queda como cota hasta tener planos) + aire. Mar calmo, casco limpio (CA 0,0004).")
dis = []
for cond in CONDS:
    k = m1(cond, 14)["R_bare"] / m3(cond, 14)["R_bare"]
    for V in [0.5, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 21, 22, 23, 24, 25, 26]:
        Rb = m1(cond, V)["R_bare"] if V >= 14 else m3(cond, V)["R_bare"] * k
        Rt = Rb * 1.12 + aire(V)
        dis.append(dict(cond=cond, V=V, R_bare=Rb, R_tot=Rt, PE=Rt * V * KN, fuente="M1" if V >= 14 else "M3xk (ref.)"))
    P(f"{cond}: k(14 kn) = {k:.3f}")
with open(os.path.join(OUT, "c2_R_V_diseno.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(dis[0].keys())); w.writeheader(); w.writerows(dis)
P(f"{'V kn':>5s} " + " ".join(f"{c[:8]+' R kN':>12s} {'PE kW':>6s}" for c in CONDS))
for V in [0.5, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 21, 22, 23, 24, 25, 26]:
    P(f"{V:5.1f} " + " ".join(f"{[d for d in dis if d['cond']==c and d['V']==V][0]['R_tot']:12.1f} {[d for d in dis if d['cond']==c and d['V']==V][0]['PE']:6.0f}" for c in CONDS))
P("\nBanda de incertidumbre a 21 kn, C1 (casco desnudo): M1 %.1f / M2 %.1f / M3 %.1f kN -> media %.1f, dispersion entre metodos +-%.1f %%; incertidumbre ABSOLUTA +-20-30 %% (A4-34: Savitsky con Lk>Lw; M2 y M3 extrapolados)."
  % (m1('C1 plena',21)['R_bare'], m2('C1 plena',21)['R_bare'], m3('C1 plena',21)['R_bare'], np.mean([m1('C1 plena',21)['R_bare'], m2('C1 plena',21)['R_bare'], m3('C1 plena',21)['R_bare']]),
     50*(max(m1('C1 plena',21)['R_bare'], m2('C1 plena',21)['R_bare'], m3('C1 plena',21)['R_bare'])-min(m1('C1 plena',21)['R_bare'], m2('C1 plena',21)['R_bare'], m3('C1 plena',21)['R_bare']))/np.mean([m1('C1 plena',21)['R_bare'], m2('C1 plena',21)['R_bare'], m3('C1 plena',21)['R_bare']])))
Rc = m1("C1 plena", 21)["R_bare"]; ds = 0.5 * RHO * geom_cache["C1 plena"]["S"] * (21 * KN) ** 2 * 0.0004 / 1e3
P(f"Ensuciamiento: +0,0004 de CA adicional a 21 kn = +{ds:.2f} kN = +{100*ds/Rc:.1f} % de R_casco (M1): entra en el margen de servicio de 15 %.")
P("Hs que consume el margen de servicio (R_aw = 15 % de R_tot calma a 21 kn, C1) segun Tp (aprox. R_aw ~ Hs^2; RAO de F08: orden de magnitud):")
rt21 = m1("C1 plena", 21)["R_bare"] * 1.12 + aire(21)
for Tp in (4.0, 5.0, 6.0, 7.0):
    hs = [h for h in np.arange(0.2, 4.01, 0.05) if Raw_irreg(h, Tp) >= 0.15 * rt21][0]
    P(f"  Tp {Tp:.0f} s: Hs ~ {hs:.2f} m consume 15 %; 25 %: Hs ~ {[h for h in np.arange(0.2,4.01,0.05) if Raw_irreg(h,Tp)>=0.25*rt21][0]:.2f} m (Rio de la Plata exterior: Hs 0,6-1,4 m en 80 % de los casos, perfil_operacional_local sec. 6)")
open(os.path.join(OUT, "c2_resistencia.txt"), "w").write("\n".join(L))
