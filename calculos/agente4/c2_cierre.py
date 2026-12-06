"""CIERRE C2 (A4-136...): valores canonicos, resolucion de las discrepancias de A7 (C2-V01...V21).
Reproducir:  cd calculos/agente4 && python3 -I c2_cierre.py
Salidas (c2_salida/): c2_cierre.txt, c2_valores_canonicos.csv, c2_cierre_candidatos.csv, c2_cierre_performance.csv,
                      c2_grafico_{performance,regimen,envolvente,empuje_resistencia,aguas_abiertas}.png  (reemplazan a los de c2_performance.py)
Base canonica (una sola cuenta, ver A4-136):
  R(V) = curva A4-119 (C1 plena, M1 Savitsky acotado + 12 % apendices + aire) x RS, con RS = 1,031 = efecto del peso REAL del grupo D16 MH+ZF 2050 A (c2_impacto_motor: R +3,1 %).
  => R_tot(21 kn) = 39,7 kN y PE = 429 kW. Es el MISMO 429 de A3-155 y la MISMA R_tot 39,70 de A7 (C2-V05; A7 no suma peso): se cuenta UNA vez el +3 %.
  Banda de PE: 416 (A4-119 sin peso) - 429 (canonico) - 442 (metodo de A7 + peso).
  P = eta_H eta_R = 0,85 (banda 0,82-0,88; A3-154/A4-133): w -0,017, t 0,020 (NPL, F20), eta_R 0,882 (0,848-0,912).
  psi 13,8 gr: eta0 x 0,966 [EST A4-30, conservador: NPL ya incluye ejes 5-12,5 gr]; rugosidad/espesor comercial x 0,97 [EST A4-133].  eta_M 0,951 (0,94-0,97).
Todo valor con [NV]/[EST] es referencia / orden de magnitud (regla de regresiones: la serie B es ajuste de ensayos de modelo, R2 no informado, sin escala).
"""
import sys, os, csv, io, contextlib
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import numpy as np
from scipy.optimize import brentq
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import c2_comun as K
CAN = "C (P 0,85 NPL)"; CANm = "C- (P 0,82)"; CANp = "C+ (P 0,88)"
K.PROP[CAN] = dict(w=-0.017, t=0.020, etaR=0.882)
K.PROP[CANm] = dict(w=-0.017, t=0.020, etaR=0.882 * 0.82 / 0.85)
K.PROP[CANp] = dict(w=-0.017, t=0.020, etaR=0.882 * 0.88 / 0.85)
from c2_modelo import *
import c2_serieB as B
with contextlib.redirect_stdout(io.StringIO()):
    import c2_resistencia as RES            # solo para M1/M2 (regenera c2_resistencia.txt identico)
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)
RS = 1.031                # peso real del grupo (D16 MH KC 1 624 kg + ZF 350 kg) sobre C0 v13: R +3,1 % (c2_impacto_motor.txt)
EXTRA = 1.9 * RS          # ensuciamiento (+0,0004 CA) en kN
PSI = 0.966; RUG = 0.97; PSIT = PSI * RUG
MD = MOTORES["Volvo D16 MH 551 kW @1900 (rating 2)"]; NR = MD["nr"]; PR = MD["Pr"]
MOT = Motor("D16MH", PR, NR)
Dh = 0.90
def disena2(D, n_hel, AE, caso=CAN, Z=5, rs=RS, ex=EXTRA):
    w, t, eR = coef(21, caso); VA = 21 * KN * (1 - w); T = (R_tot(21) * 1.15 * rs + ex) * 1e3 / 2 / (1 - t)
    pd = brentq(lambda p: float(B.KT(VA / (n_hel * D), p, AE, Z)) * RHO * n_hel**2 * D**4 - T, 0.5, 1.4)
    return Helice(Z, AE, pd, D)
def ev(h, caso, fac=1.0, ex=0.0, rs=RS, V=21.0, etaM=ETA_M, psit=PSIT):
    return estado(h, V, caso, fac_R=fac, extra_kN=ex, Rscale=rs, etaM=etaM, psi_corr=psit)
CONDS_ = (("prueba (calma, limpio)", 1.0, 0.0), ("servicio +15 %", 1.15, 0.0), ("severo +15 % +sucio", 1.15, EXTRA))

# ============================================================ (1) Resistencia canonica: peso UNA vez y banda
P("=" * 100); P("(1) R_tot y PE canonicos: el +3 % de peso se cuenta UNA vez  [A7 C2-V05]"); P("=" * 100)
g = RES.geom_cache["C1 plena"]
R21_A4 = K.R_tot(21); R21 = R21_A4 * RS
P(f"A4-119 (M1 Savitsky acotado, C1 plena 32,908 t, Cv 1,52): R_casco {RES.m1('C1 plena',21)['R_bare']:.2f} kN -> R_tot (x1,12 apendices + aire 1,41 kN) = {R21_A4:.2f} kN, PE = {R21_A4*21*KN:.0f} kW  (SIN peso real)")
P(f"x {RS} (peso real D16 MH + ZF 2050 A: +0,99 t = +3,0 % de Delta; R +3,1 %, c2_impacto_motor) -> R_tot = {R21:.2f} kN, PE = {R21*21*KN:.0f} kW   <== VALOR CANONICO (idem A3-155 429 kW)")
P(f"A7 (C2-V05): su M1 propio 34,19 kN (b chine 5,45; CA 0,0004) da R_tot 39,70 kN / PE 429 kW SIN sumar peso (Delta 32,908 t). Es una coincidencia numerica entre 'A4+peso' y 'A7 sin peso',")
P(f"   NO dos aumentos independientes. Si se sumara el peso al metodo de A7: R_tot {39.70*RS:.1f} kN, PE {39.70*RS*21*KN:.0f} kW = tope de la banda (+3 % por incertidumbre del metodo M1).")
P("   BANDA de PE a 21 kn (calma, limpio): 416 (A4-119 sin peso) - **429 (canonico)** - 442 kW (M1 de A7 + peso). Peso mayor (D16 HE 1 750 kg: +3,9 %): PE 432 (dentro de la banda).")
ref = RES.m2("C1 plena", 21); corr = ref["corr"]; r100 = ref["r100"]; Dl = g["D"]
Rm2_half = ref["R_bare"]; Rm2_one = (r100 + 2 * corr) * Dl * 1000 * K.G / 1e3
P(f"\n(1b) Factor 1/2 de la Eq. 19 de F22 (Mercier-Savitsky) [NV: leido de imagen]: se trata con AMBOS valores.")
P(f"   Analisis dimensional: R/(rho g vol) = (R/(0,5 rho V^2 S)) * 0,5 * S/vol^(2/3) * Fn_vol^2 => con CF,CA definidos sobre 0,5 rho V^2 S el factor es 0,5 (identidad). Con 1,0 solo si la fuente define C sobre rho V^2 S (no es lo usual).")
P(f"   M2 (casco desnudo, 21 kn, C1 plena): factor 1/2 -> {Rm2_half:.2f} kN ; factor 1,0 -> {Rm2_one:.2f} kN ; M1 {RES.m1('C1 plena',21)['R_bare']:.2f} kN (A7: 34,19 con b 5,45; 33,88 con b 5,165). "
  f"Dif. M2/M1: {100*(Rm2_half/RES.m1('C1 plena',21)['R_bare']-1):+.1f} % (1/2) y {100*(Rm2_one/RES.m1('C1 plena',21)['R_bare']-1):+.1f} % (1,0); con A7 M1 34,19: {100*(Rm2_half/34.19-1):+.1f} % / {100*(Rm2_one/34.19-1):+.1f} %.")
P("   [NV] El factor 1/2 sigue sin verificar contra el original (pedido A2 en F26). CONCLUSION: M2 es solo contraste (orden de magnitud: regresion n 1 285, R2 no informado, Fn_vol 1,94 en el limite superior 2,0); "
  "con cualquiera de los dos factores coincide con M1 dentro de +-5 %, asi que NO discrimina el factor ni cambia R canonico (que sale de M1 acotado). Banda de R: la ya declarada (PE 416-442).")

# ============================================================ (2) Keller, Ae/A0
P("\n" + "=" * 100); P("(2) Ae/A0 contra cavitacion (Keller, F52; K bihelice [NV])  [A7 C2-V09 / A3-160]"); P("=" * 100)
w_, t_, _ = coef(21, CAN)
def Tprop(fac, ex, rs=RS, caso=CAN):
    return (R_tot(21) * fac * rs + ex) * 1e3 / 2 / (1 - K.PROP[caso]["t"])
P(f"Coeficientes canonicos w {w_}, t {t_}.  T por helice: calma {Tprop(1,0)/1e3:.2f}, servicio +15 % {Tprop(1.15,0)/1e3:.2f}, severo +15 % +sucio {Tprop(1.15,EXTRA)/1e3:.2f} kN. D 0,90, Z 5.")
P(f"{'condicion':32s}{'h_eje m':>9s}{'K=0':>8s}{'K=0,1':>8s}{'K=0,2':>8s}")
req = {}
for cn, fac, ex in CONDS_:
    for hn, h in H_EJE.items():
        v = [keller(Tprop(fac, ex), Dh, 5, h, k) for k in (0, 0.1, 0.2)]; req[(cn, hn)] = v
        P(f"{cn:32s}{h:9.3f}{v[0]:8.3f}{v[1]:8.3f}{v[2]:8.3f}   ({hn})")
gov = req[("severo +15 % +sucio", "21 kn dinamica [EST A3]")]
P(f"\nGobernante (severo, h dinamica 0,656 m): K 0 {gov[0]:.3f} / K 0,1 {gov[1]:.3f} / K 0,2 {gov[2]:.3f}.  (A4-126 informaba 0,74-0,94 con T de servicio SIN peso ni sucio: omitia el severo; A3-160/A7: 0,976-0,98 con K 0,2.)")
Tsv = Tprop(1.15, EXTRA); pdyn = K.PATM + K.RHO * K.G * H_EJE["21 kn dinamica [EST A3]"] - K.PV
for AE in (0.90, 0.95, 1.00, 1.05):
    Kmax = AE - 2.8 * Tsv / (pdyn * Dh**2)
    P(f"  Ae/A0 {AE:.2f}: K maximo cubierto en servicio severo = {Kmax:+.3f}  ({'cubre K 0,2' if Kmax >= 0.2 else 'NO cubre K 0,2'}; {'cubre K 0,1' if Kmax >= 0.1 else 'no cubre K 0,1'})")
P("Criterio de adopcion: Ae/A0 >= max sobre condiciones del Keller con K 0,2 (cota; K bihelice [NV]: Carlton da K 0,1 para bihelice, de memoria, [NV, pedir a A2]; el ejemplo ITU de F46 reproduce con K 0; n = 1).")
P(f"=> 0,95 NO alcanza (K max {0.95-2.8*Tsv/(pdyn*Dh**2):+.3f} < 0,2: cubre K <= 0,15); Ae/A0 = 1,00 (B5-100) cubre K 0,2 en el severo ({gov[2]:.3f}) con margen {100*(1.0/gov[2]-1):.1f} % y K 0,1 con {100*(1.0/gov[1]-1):.0f} %; el limite de la serie es 1,05 (+5 %).")
P("   Z 4 (1,3+0,3Z = 2,5): K 0,2 -> %.3f (Ae/A0 0,95 alcanzaria) pero Z 4 aumenta pulsaciones/menor eta (A4-126): no se adopta; queda como alternativa si el fabricante no ofrece B5-100." % (0.2 + 2.5 * Tsv / (pdyn * Dh**2)))
P("   2.o criterio (Burrill/Gawn): SIGUE ABIERTO (diagrama no esta en el repo; pedido a A2). Ventilacion: cobertura 0,23-0,43 D < 0,5 D: aviso, sin criterio verificable [NV].")
P("\nConsecuencia en eta0 y rango de la serie B (D 0,90, J de servicio, misma T): eta0 libre (sin psi/rugosidad) del punto de servicio severo a 100 % rpm, i 2,467:")
P(f"{'Ae/A0':>6s}{'P/D':>7s}{'J':>7s}{'eta0 libre':>11s}{'KT':>8s}{'10KQ':>8s}   rango serie Z 5: Ae/A0 0,30-1,05")
nh0 = NR / 2.467 / 60
eta_AE = {}
for AE in (0.85, 0.90, 0.95, 1.00, 1.05):
    h = disena2(Dh, nh0, AE); J = 21 * KN * (1 - w_) / (nh0 * Dh); eta = J * h.kt(J) / (2 * np.pi * h.kq(J)); eta_AE[AE] = eta
    P(f"{AE:6.2f}{h.PD:7.3f}{J:7.3f}{eta:11.4f}{h.kt(J):8.4f}{10*h.kq(J):8.4f}")
P(f"   eta0 cae {100*(eta_AE[0.95]-eta_AE[1.00]):.2f} puntos de 0,95 a 1,00 (-{100*(1-eta_AE[1.00]/eta_AE[0.95]):.1f} %): despreciable frente a la banda [EST] de -8/+2 %. "
  "Ae/A0 1,00 esta DENTRO del rango del polinomio (<= 1,05; interpolacion entre B5-90 y B5-105, no extrapolacion) pero a 5 % del borde; los 3 puntos de control de F51 son P/D 1,0 y Ae/A0 <= 0,75 (A7 C2-V08): eta0 = referencia / orden de magnitud.")

# ============================================================ (3) Candidatos motor/reductor con el criterio corregido
P("\n" + "=" * 100); P("(3) Candidatos motor + reductor con los coeficientes CANONICOS (B5-100, D 0,90, helice disenada al servicio severo a 100 % rpm)"); P("=" * 100)
P("A7 C2-V12: con el paso de A4-127 (P/D 1,279, Ae/A0 0,95) y P 0,85 el severo pedia 101,5 % de rpm. Recalculo esa helice con los coeficientes canonicos:")
hold = Helice(5, 0.95, 1.279, 0.90)
for cn, fac, ex in CONDS_:
    e = ev(hold, CAN, fac, ex); P(f"   helice vieja P/D 1,279 Ae 0,95, {cn:24s}: n_mot {e['n_rpm']*2.467:6.0f} rpm = {100*e['n_rpm']*2.467/NR:5.1f} %  P_B {e['P_B']:.0f} kW = {100*e['P_B']/PR:.0f} % MCR")
P("   => n_mot > 1 900 rpm (100 % = rpm nominal a plena carga del D16 MH, F49/F53). Cobertura: (a) caja ZF 2050 A: admite 2 100 rpm continuo (F53) => la caja SI cubre 101,5 % (1 929 rpm); "
  "(b) motor: 1 900 rpm es el rpm maximo a plena carga del rating 2 (el regulador no sostiene mas con carga; la envolvente > 1 900 rpm no existe en F49/F53 [NV]) => NO se cubre; "
  "(c) el motor, ademas, no es el que limita: la causa es una helice demasiado LIVIANA para estos w/t. SOLUCION = aumentar P/D (helice mas pesada), no cambiar de motor:")
cands = [  # nombre, Pr, nr, i, rs (peso grupo), Pmotor kg
    ("A) D16 MH 551@1900 + ZF 2050 A i 2,467 (std) -> 770 rpm", 551, 1900, 2.467, 1.031),
    ("B) D16 MH 551@1900 + ZF 2050 A i 2,250 (especial) -> 844 rpm", 551, 1900, 2.250, 1.031),
    ("C) D16 MH 551@1900 + ZF 2050 A i 2,029 (std) -> 936 rpm", 551, 1900, 2.029, 1.031),
    ("D) Cat C18 577@2100 + ZF 2050 A i 2,467 -> 851 rpm (+0,64 t, R +5,1 %)", 577, 2100, 2.467, 1.051),
    ("E) Cat C18 577@2100 + ZF 2050 A i 2,250 -> 933 rpm (+0,64 t, R +5,1 %)", 577, 2100, 2.250, 1.051)]
cand_rows = []; FIN = None
P(f"\n{'candidato':70s}{'P/D':>6s}{'eta0pr':>7s} | {'prueba %rpm/kW/%MCR':>22s} | {'servicio':>22s} | {'severo':>22s} | Vmax libre calma/+15/+suc | 4.11  | MCR req(0,62) vs inst.")
for nom, Pr, nr, i, rs in cands:
    nh = nr / i / 60; mot = Motor(nom, Pr, nr)
    try: h = disena2(Dh, nh, 1.00, rs=rs, ex=1.9 * rs)
    except ValueError: P(nom, "sin P/D en rango"); continue
    es = [ev(h, CAN, f, (1.9 * rs if x else 0), rs=rs) for (cn, f, x_) in CONDS_ for x in [x_ > 0]]
    cols = [f"{100*e['n_rpm']*i/nr:5.1f}/{e['P_B']:4.0f}/{100*e['P_B']/Pr:3.0f}" for e in es]
    def Vfree(fac, ex):
        f = lambda V: estado(h, V, CAN, fac_R=fac, extra_kN=ex, Rscale=rs, psi_corr=PSIT)["n_rpm"] - nh * 60
        Vn = brentq(f, 10, 25.99); Pn = estado(h, Vn, CAN, fac_R=fac, extra_kN=ex, Rscale=rs, psi_corr=PSIT)["P_B"]
        if Pn > Pr:
            Vn = brentq(lambda V: estado(h, V, CAN, fac_R=fac, extra_kN=ex, Rscale=rs, psi_corr=PSIT)["P_B"] - Pr, 10, 25.99); Pn = Pr
        return Vn, Pn
    vf = [Vfree(1, 0), Vfree(1.15, 0), Vfree(1.15, 1.9 * rs)]
    f90 = lambda V: estado(h, V, CAN, Rscale=rs, psi_corr=PSIT)["P_B"] - 0.9 * Pr
    V90 = brentq(f90, 10, 25.99) if f90(25.99) > 0 else float("nan")
    Vmax_c, Pmax_c = vf[0]
    ok411 = (Vmax_c >= 21.0)       # 21 kn alcanzable en calma con <= 90 % MCR y <= 100 % rpm
    PEc = R21_A4 * rs * 21 * KN; mcr = PEc * 1.15 / 0.90 / (0.62 * 0.85 * ETA_M)
    P(f"{nom:70s}{h.PD:6.3f}{es[0]['eta0']:7.3f} | {cols[0]:>22s} | {cols[1]:>22s} | {cols[2]:>22s} | {vf[0][0]:5.2f}/{vf[1][0]:5.2f}/{vf[2][0]:5.2f}   | {'cumple' if ok411 else 'NO':6s}| {mcr:5.0f} vs {2*Pr} ({100*(2*Pr/mcr-1):+.1f} %)")
    cand_rows.append(dict(cand=nom, PD=h.PD, eta0_prueba=es[0]["eta0"], rpm_prueba=100*es[0]["n_rpm"]*i/nr, PB_prueba=es[0]["P_B"], rpm_serv=100*es[1]["n_rpm"]*i/nr, PB_serv=es[1]["P_B"],
                          rpm_sev=100*es[2]["n_rpm"]*i/nr, PB_sev=es[2]["P_B"], V_libre_calma=vf[0][0], V_libre_serv=vf[1][0], V_libre_sev=vf[2][0], MCR_req_total=mcr, instalada=2*Pr, cobertura_pct=100*(2*Pr/mcr-1)))
    if nom.startswith("A)"): FIN = (h, mot, i, nom)
with open(os.path.join(OUT, "c2_cierre_candidatos.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(cand_rows[0].keys())); w.writeheader(); w.writerows(cand_rows)
hel, mot, I, _ = FIN; NNOM = NR / I / 60
P(f"\nDECISION (propuesta final A4): candidato A) D16 MH 551 kW@1 900 + ZF 2050 A i 2,467 (estandar, 10 gr), helice B5-100, Z 5, D 0,90 m, P/D {hel.PD:.3f}, 770 rpm. Motivos: reductor estandar (sin plazo/costo de 'especial' [NV]); "
  "eta0 igual que B (+0,8 punto) y mayor que C (-3 puntos); 4.11 cumple; peso minimo (C18: +0,64 t y +2 % de R para ganar ~3 % de cobertura). Riesgo: P/D 1,31 alto (limite de la serie 1,4; polinomio validado solo a P/D 1,0, A7 C2-V08) => "
  "alternativa B (i 2,250, P/D 1,16, centro del rango, eje 4 % mas chico) si el fabricante de helice objeta P/D > 1,25 o si C3/ensayo lo pide; el paso final se ajusta en pruebas (helice de paso fijo: re-paso en taller).")

# ============================================================ (4) Regimen, 4.11, envolvente, caja
P("\n" + "=" * 100); P("(4) Regimen del candidato A) con la banda de P (0,82-0,88), 4.11, caja ZF 2050 A y sensibilidades de rpm"); P("=" * 100)
P(f"{'caso':14s}{'condicion':26s}{'n_hel':>6s}{'n_mot':>6s}{'%rpm':>6s}{'P_B kW':>7s}{'%MCR':>6s}{'Q Nm':>6s}{'%caja cont':>11s}{'eta0*':>7s}{'T kN':>6s}")
for caso in (CANm, CAN, CANp):
    for cn, fac, ex in CONDS_:
        e = ev(hel, caso, fac, ex); nm = e["n_rpm"] * I; Q = e["P_B"] * 1e3 / (2 * np.pi * nm / 60)
        P(f"{caso[:12]:14s}{cn:26s}{e['n_rpm']:6.0f}{nm:6.0f}{100*nm/NR:6.1f}{e['P_B']:7.0f}{100*e['P_B']/PR:6.1f}{Q:6.0f}{100*e['P_B']/(0.3111*nm):11.0f}{e['eta0']:7.3f}{e['T']:6.1f}")
P("   (*) eta0 incluye psi 0,966 y rugosidad 0,97. El rpm NO depende de eta_R (solo de w, t y R): la banda de P mueve la potencia, no el rpm.")
P("Verificacion Ord. 4-17 4.11 (21 kn, carga completa, mar calmo, 90 % MCR): "
  f"en calma y limpio a 21 kn el motor absorbe {ev(hel,CAN)['P_B']:.0f} kW = {100*ev(hel,CAN)['P_B']/PR:.0f} % MCR (<= 90 % = {0.9*PR:.0f} kW) a {100*ev(hel,CAN)['n_rpm']*I/NR:.0f} % rpm: CUMPLE con margen de potencia {100*(0.9*PR/ev(hel,CAN)['P_B']-1):.0f} % "
  f"(banda P: {ev(hel,CANm)['P_B']:.0f}-{ev(hel,CANp)['P_B']:.0f} kW).")
# sensibilidades de rpm en el severo con helice FIJA
P("\nSensibilidad del rpm de la helice FIJA (candidato A) en servicio severo a 21 kn a w, t, R (el rpm depende de ellos; la lectura de NPL tiene +-0,02-0,03 y A2 resume t 0,05-0,15, A3-154):")
for nm, (w, t) in (("canonico NPL w -0,017 t 0,020", (-0.017, 0.020)), ("caso M (w 0, t 0,026)", (0.0, 0.026)), ("Holtrop (w 0,019, t 0,032)", (0.019, 0.032)), ("t 0,07 (A2, w 0)", (0.0, 0.07)), ("t 0,12 (A2, w 0)", (0.0, 0.12))):
    K.PROP["tmp"] = dict(w=w, t=t, etaR=0.882)
    e = ev(hel, "tmp", 1.15, EXTRA)
    P(f"   {nm:34s}: n_mot {e['n_rpm']*I:6.0f} rpm ({100*e['n_rpm']*I/NR:5.1f} %), P_B {e['P_B']:4.0f} kW ({100*e['P_B']/PR:3.0f} % MCR)")
for rs in (0.9, 1.0, 1.1, 1.2):
    e = ev(hel, CAN, 1.15, EXTRA, rs=RS * rs); P(f"   R x{rs:.1f} (sobre el canonico), severo: n_mot {e['n_rpm']*I:.0f} ({100*e['n_rpm']*I/NR:.1f} %), P_B {e['P_B']:.0f} kW = {100*e['P_B']/PR:.0f} % MCR")
P("   => la helice queda justa en rpm en el severo (100 %) por construccion: si w/t/R reales son mayores, el 21 kn en el severo no se sostiene (Vmax baja ~0,2 kn por cada 1 % de rpm); el 21 kn de SERVICIO (+15 %) tiene "
  f"{100-100*ev(hel,CAN,1.15,0)['n_rpm']*I/NR:.1f} % de margen de rpm y {100*(PR/ev(hel,CAN,1.15,0)['P_B']-1):.0f} % de potencia. Se informa como limite de la solucion, no como valor garantizado.")
zf = zf_limites(NR)
P(f"Caja ZF 2050 A a 1 900 rpm: continuo {zf['P_cont']:.0f} kW / {zf['Q_cont']:.0f} N.m; medio {zf['P_medio']:.0f} kW / {zf['Q_medio']:.0f} N.m. Peor caso (severo, P 0,82 = mayor P_B): {ev(hel,CANm,1.15,EXTRA)['P_B']:.0f} kW = "
  f"{100*ev(hel,CANm,1.15,EXTRA)['P_B']/zf['P_cont']:.0f} % del continuo. Par maximo del motor 3 267 N.m @1 200 rpm > continuo de la caja 2 971 (A7 C2-V16): en el regimen de servicio el par no pasa de "
  f"{max(ev(hel,c,f,x)['P_B']*1e3/(2*np.pi*ev(hel,c,f,x)['n_rpm']*I/60) for c in (CANm,) for (_, f, x) in CONDS_):.0f} N.m (< 2 971); a baja rpm/par maximo solo vale el rating 'medio' de la caja (3 601): [NV, a confirmar con ZF].")

# ============================================================ (5) MCR: una sola cuenta y banda
P("\n" + "=" * 100); P("(5) MCR requerida: UNA cuenta  MCR_total = PE x 1,15 / (0,90 x eta0 x P x eta_M)   [A3-155/A3-162 = A4-133; PE ya incluye el peso]"); P("=" * 100)
def mcr(PE=429.0, e0=0.62, Pp=0.85, eM=ETA_M): return PE * 1.15 / (0.90 * e0 * Pp * eM)
PE0 = R21 * 21 * KN
P(f"PE canonico {PE0:.0f} kW; eta0 de diseno 0,62 (= B5 libre {eta_AE[1.00]:.3f} x psi 0,966 x rugosidad 0,97 = {eta_AE[1.00]*PSIT:.3f}; el 0,62 incluye ademas -4 % [EST] de escala/cavitacion/ventilacion sin fuente, A4-133); P 0,85; eta_M 0,951.")
P(f"   CENTRAL: MCR_total = {mcr(PE0):.0f} kW vs 2 x 551 = 1 102 kW => cobertura {100*(1102/mcr(PE0)-1):+.1f} %  (con rating continuo 2 x 516 = 1 032 [NV]: {100*(1032/mcr(PE0)-1):+.1f} %: NO cubre)")
P("   Banda de un parametro por vez (el resto central):")
for lab, kw in (("PE 416 (sin peso)", dict(PE=416)), ("PE 442 (A7 + peso)", dict(PE=442)), ("eta0 0,58", dict(e0=0.58)), ("eta0 0,66", dict(e0=0.66)), ("eta0 0,648 (calculo directo sin el -4 % EST)", dict(e0=eta_AE[1.0]*PSIT)),
                ("P 0,82", dict(Pp=0.82)), ("P 0,88", dict(Pp=0.88)), ("eta_M 0,94", dict(eM=0.94)), ("eta_M 0,97", dict(eM=0.97))):
    m = mcr(PE0, **{k: v for k, v in kw.items() if k != "PE"}) if "PE" not in kw else mcr(kw["PE"])
    P(f"      {lab:46s}: {m:5.0f} kW  ({100*(1102/m-1):+6.1f} % de cobertura)")
lo = mcr(416, 0.66, 0.88, 0.97); hi = mcr(442, 0.58, 0.82, 0.94)
P(f"   Extremos combinados (todo a favor / todo en contra, NO probables a la vez): {lo:.0f} - {hi:.0f} kW. BANDA PRUDENTE (eta0 0,58-0,66; P 0,82-0,88; PE 416-442; eta_M 0,951): {mcr(416,0.66,0.88):.0f} - {mcr(442,0.58,0.82):.0f} kW.")
P(f"   Calculo directo (cross-check, sin el -4 % EST): P_B prueba {ev(hel,CAN)['P_B']:.0f} kW/motor -> x2 x1,15/0,90 = {2*ev(hel,CAN)['P_B']*1.15/0.9:.0f} kW; severo {ev(hel,CAN,1.15,EXTRA)['P_B']:.0f} kW/motor = {100*ev(hel,CAN,1.15,EXTRA)['P_B']/PR:.0f} % MCR.")
P("   'Sobra ~20 %' (A4-128) y 906 kW quedan RETIRADOS. VALOR DE DISENO: MCR requerida 1 094 kW (banda prudente arriba); 2 x 551 cubre con +0,7 % (+0,7 a +7 % con eta0 >= 0,62, P >= 0,85, PE <= 429) y NO cubre con eta0 0,58 (faltan 5,8 %), P 0,82 (faltan 2,8 %) ni PE 442 (faltan 2,2 %).")

# ============================================================ (6) Eje portahelice (UR M68, F54 reconstruida [NV])
P("\n" + "=" * 100); P("(6) Eje portahelice: d = F k [(P/n0) 560/(sigma_B+160)]^(1/3) [1/(1-(di/do)^4)]^(1/3)  (exponente del agujero 1/3, no 1/4: torsion d^3 (1-q^4) = cte.)  [NV: UR M68 original no esta en el repo]"); P("=" * 100)
def dshaft(Pk, n0, sB, k, F=100.0, q=0.0): return F * k * ((Pk / n0) * 560.0 / (sB + 160.0)) ** (1 / 3) * (1 / (1 - q**4)) ** (1 / 3)
P("F 100, P 551 kW (potencia nominal por linea, sin descontar rendimiento de la caja: conservador). Eje macizo (di = 0): el termino del agujero vale 1 (con 1/4 o 1/3 da igual).")
for n0, lab in ((770.2, "i 2,467 (770 rpm)"), (844.4, "i 2,250 (844 rpm)")):
    P(f"  {lab}:   sigma_B  |  k=1,00   1,10   1,15   1,20   1,22   1,26")
    for sB in (400, 450, 500, 600):
        P(f"        {sB:4d}     |  " + "  ".join(f"{dshaft(551,n0,sB,k):6.1f}" for k in (1.0, 1.10, 1.15, 1.20, 1.22, 1.26)))
P(f"Con hueco di/do 0,4 (limite de F54): factor {(1/(1-0.4**4))**(1/3):.4f} (1/3) vs {(1/(1-0.4**4))**(1/4):.4f} (1/4): +{100*((1/(1-0.4**4))**(1/3)-1):.1f} % / +{100*((1/(1-0.4**4))**(1/4)-1):.1f} %.")
P("Lectura: A7 (C2-V20) reproducido (92,9 / 98,6 / 101,8 mm a sigma_B 600; 97,4 / 103,3 / 106,7 a 500). El rango '102-107' corresponde a k 1,26 con sigma_B 600-500; con sigma_B 400 sube a 112,7 mm. "
  f"sigma_B 450 (k 1,26): {dshaft(551,770.2,450,1.26):.1f} mm.")
Qs = 551e3 / (2 * np.pi * 770.2 / 60)
for d in (100, 105, 110):
    P(f"  d {d} mm: tau = 16 Q/(pi d^3) = {16*Qs/(np.pi*(d/1e3)**3)/1e6:5.1f} MPa (Q {Qs:.0f} N.m); maza B-series 0,18 D = 162 mm = {162/d:.2f} d; cubre (770 rpm, k 1,26) sigma_B >= {next((s for s in range(300,700,10) if dshaft(551,770.2,s,1.26)<=d), None)} MPa; (k 1,22) sigma_B >= {next((s for s in range(300,700,10) if dshaft(551,770.2,s,1.22)<=d), None)} MPa")
d_ad = 105
P(f"PROPUESTA: d portahelice = {d_ad} mm [NV, a confirmar con la sociedad de clasificacion en C3: k (chaveta 1,15 / cono sin chaveta 1,26), sigma_B del material (acero inox/duplex >= 500-600) y el original de UR M68]. "
  f"Cubre k <= 1,26 con sigma_B >= 600 y k <= 1,22 con sigma_B >= 500; si la clase fija k 1,26 y sigma_B 500 -> 107 mm (usar 110). Variante i 2,250: 105 mm cubre con sigma_B >= 450 (k 1,26: {dshaft(551,844.4,450,1.26):.1f} mm). "
  f"Intermedio (k 1,0, F 100): {dshaft(551,770.2,600,1.0):.1f} mm a sigma_B 600 -> 85 mm [NV]. Maza 162 mm = 1,54 d (justa: A3 verifica cono/maza; hub comercial 0,20 D = 180 mm = 1,71 d la alivia). Masa: +{7850*np.pi/4*(0.105**2-0.100**2)*3.25:.0f} kg por eje (3,25 m expuestos): despreciable.")

# ============================================================ (7) Performance 0 -> Vmax con la solucion canonica; graficos
P("\n" + "=" * 100); P("(7) Performance 0-26 kn (candidato A, 2 helices, plena admision), curvas en c2_salida/"); P("=" * 100)
def Qreq(h, n, V, caso=CAN, rs=RS):
    w_, t_, eR = coef(V, caso) if V > 0 else (0, 0, 1.0); VA = V * KN * (1 - w_); J = VA / (n * Dh)
    return h.kq(J) * RHO * n * n * Dh**5 / PSIT / (eR * ETA_M * I), (w_, t_, eR, VA, J)
def n_libre(h, V):
    f = lambda n: Qreq(h, n, V)[0] - float(mot.Q(n * I * 60))
    if f(NNOM) <= 0: return NNOM, "rpm (100 %)"
    nmin = max(0.5, (V * KN * (1 - coef(V, CAN)[0] if V > 0 else 0) / (h.J0() * Dh)) * 1.001)
    try: return brentq(f, nmin, NNOM), "par (envolvente [EST])"
    except ValueError: return nmin, "J>J0"
rows = []
for V in np.concatenate([[0, 0.5], np.arange(1, 26.01, 1.0)]):
    n, lim = n_libre(hel, V); Q, (w_, t_, eR, VA, J) = Qreq(hel, n, V)
    T = hel.kt(J) * RHO * n * n * Dh**4; tt = t_ if V > 0 else 0.08
    nm = n * I * 60; PBv = Q * 2 * np.pi * nm / 60 / 1e3
    rows.append(dict(V=V, n_hel=n * 60, n_mot=nm, pct_rpm=100 * nm / NR, J=J, T_hel_kN=T / 1e3, T_neto_kN=2 * T * (1 - tt) / 1e3, Q_mot=Q, P_B=PBv, pct_MCR=100 * PBv / PR, limite=lim,
                     R_calma=R_tot(V) * RS if V > 0 else 0, R_serv=1.15 * R_tot(V) * RS if V > 0 else 0, R_sev=1.15 * R_tot(V) * RS + (EXTRA if V >= 10 else 0.0)))
with open(os.path.join(OUT, "c2_cierre_performance.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
P(f"{'V kn':>5s}{'n_hel':>6s}{'n_mot':>6s}{'%rpm':>6s}{'J':>6s}{'T/hel':>7s}{'Tn kN':>7s}{'Q Nm':>6s}{'P_B kW':>7s}{'%MCR':>5s}{'R calma':>8s}{'R+15':>6s}{'R sev':>6s} limite")
for r in rows:
    P(f"{r['V']:5.1f}{r['n_hel']:6.0f}{r['n_mot']:6.0f}{r['pct_rpm']:6.1f}{r['J']:6.2f}{r['T_hel_kN']:7.1f}{r['T_neto_kN']:7.1f}{r['Q_mot']:6.0f}{r['P_B']:7.0f}{r['pct_MCR']:5.0f}{r['R_calma']:8.1f}{r['R_serv']:6.1f}{r['R_sev']:6.1f} {r['limite']}")
def vcruce(key):
    Vv = np.linspace(14, 26, 2401); a = np.interp(Vv, [r["V"] for r in rows], [r["T_neto_kN"] - r[key] for r in rows])
    k = np.where((a[:-1] > 0) & (a[1:] <= 0))[0]; return float(Vv[k[0]]) if len(k) else float("nan")
Vm = (vcruce("R_calma"), vcruce("R_serv"), vcruce("R_sev"))
P(f"\nVmax libre (Tn = R): calma/limpio {Vm[0]:.2f} kn; +15 % mar {Vm[1]:.2f} kn; +15 % +sucio {Vm[2]:.2f} kn (interp. lineal en pasos de 1 kn: +-0,05 kn; R(V<14 kn) 'referencia').")
b = rows[0]; P(f"BOLLARD (V = 0; extrapolacion de la serie a J = 0; sin ventilacion/cavitacion; t0 [NV] 0-0,16): n_hel {b['n_hel']:.0f} rpm ({b['limite']}), Q {b['Q_mot']:.0f} N.m, P_B {b['P_B']:.0f} kW, T {b['T_hel_kN']:.1f} kN/hel; "
  f"neto {2*b['T_hel_kN']*(1-0.16):.0f}-{2*b['T_hel_kN']:.0f} kN ({2*b['T_hel_kN']*(1-0.16)/9.80665:.1f}-{2*b['T_hel_kN']/9.80665:.1f} tf): ORDEN DE MAGNITUD (el P/D alto reduce el bollard).")
C = dict(a="#1f77b4", b="#d62728", c="#2ca02c", d="#ff7f0e", k="#333333")
Jp = np.linspace(0, hel.J0(), 200); Jsv = 21 * KN * (1 - w_) / (NNOM * Dh)
fig, ax = plt.subplots(figsize=(7, 4.5)); ax.plot(Jp, [hel.kt(j) for j in Jp], C["a"], label="K_T"); ax.plot(Jp, [10*hel.kq(j) for j in Jp], C["b"], label="10 K_Q")
ax.set_xlabel("J = V_A/(n D) [-]"); ax.set_ylabel("K_T, 10 K_Q [-]"); ax2 = ax.twinx(); ax2.plot(Jp[1:], [j*hel.kt(j)/(2*np.pi*hel.kq(j)) for j in Jp[1:]], C["c"], label="eta_0 (libre)"); ax2.set_ylabel("eta_0 [-]"); ax2.set_ylim(0, 0.9)
ax.axvline(Jsv, color=C["k"], ls=":"); ax.text(Jsv + 0.01, 0.05, "21 kn severo", rotation=90, fontsize=8)
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels(); ax.legend(h1+h2, l1+l2, loc="upper right"); ax.grid(alpha=.3)
ax.set_title(f"B5-100, D 0,90, P/D {hel.PD:.2f} (F51, Re 2e6, sin escala): aguas abiertas [referencia]", fontsize=9); fig.tight_layout(); fig.savefig(os.path.join(OUT, "c2_grafico_aguas_abiertas.png"), dpi=130); plt.close()
Vv = [r["V"] for r in rows]
fig, ax = plt.subplots(figsize=(7.5, 4.8)); ax.plot(Vv, [r["T_neto_kN"] for r in rows], C["a"], lw=2, label="Empuje neto 2 helices, plena admision")
ax.plot(Vv, [r["R_calma"] for r in rows], C["c"], label="R calma, limpio (canonica, con peso)"); ax.plot(Vv, [r["R_serv"] for r in rows], C["d"], label="R +15 % mar"); ax.plot(Vv, [r["R_sev"] for r in rows], C["b"], label="R +15 % +sucio")
ax.axvspan(0, 14, color="#dddddd", alpha=.5); ax.text(0.5, 5, "V < 14 kn: R 'referencia'; bollard extrapolado", fontsize=7); ax.axvline(21, color=C["k"], ls=":")
ax.set_xlabel("V [kn]"); ax.set_ylabel("Empuje / Resistencia [kN]"); ax.grid(alpha=.3); ax.legend(fontsize=8); ax.set_title("Empuje disponible vs resistencia (C1 plena, cierre C2)"); fig.tight_layout(); fig.savefig(os.path.join(OUT, "c2_grafico_empuje_resistencia.png"), dpi=130); plt.close()
fig, ax = plt.subplots(figsize=(7.5, 4.8)); ax.plot(Vv, [r["n_hel"] for r in rows], C["a"], label="n helice [rpm]"); ax.set_xlabel("V [kn]"); ax.set_ylabel("rpm helice"); ax2 = ax.twinx()
ax2.plot(Vv, [r["P_B"] for r in rows], C["b"], label="P_B por motor [kW]"); ax2.plot(Vv, [r["Q_mot"]/10 for r in rows], C["c"], label="Par motor/10 [N.m/10]"); ax2.set_ylabel("kW ; N.m/10")
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels(); ax.legend(h1+h2, l1+l2, fontsize=8, loc="upper left"); ax.grid(alpha=.3)
ax.set_title(f"Performance libre 0-Vmax (Vmax {Vm[0]:.1f} / {Vm[1]:.1f} / {Vm[2]:.1f} kn calma / +15 % / +sucio)", fontsize=9); fig.tight_layout(); fig.savefig(os.path.join(OUT, "c2_grafico_performance.png"), dpi=130); plt.close()
# regimen y envolvente
nn = np.linspace(700, 2000, 200)
fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
axs[0].plot(nn[nn <= 1900], mot.P(nn[nn <= 1900]), C["k"], lw=2, label="Envolvente plena carga D16 MH [EST]"); axs[0].plot(nn[nn <= 1900], 0.9*mot.P(nn[nn <= 1900]), C["k"], ls="--", lw=1, label="90 % MCR (4.11)")
axs[0].plot(nn, 0.3111*nn, "m:", label="ZF 2050 A continuo"); axs[0].plot(nn, 0.3771*nn, "m-.", label="ZF 2050 A medio")
axs[1].plot(nn[nn <= 1900], mot.Q(nn[nn <= 1900]), C["k"], lw=2, label="Par maximo motor [EST]"); axs[1].axhline(0.3111*9549.3, color="m", ls=":", label="ZF continuo"); axs[1].axhline(0.3771*9549.3, color="m", ls="-.", label="ZF medio")
curv = (("prueba: calma, limpio", 1.0, 0.0, C["c"]), ("servicio +15 %", 1.15, 0.0, C["d"]), ("severo +15 % +sucio", 1.15, EXTRA, C["b"]))
for nm, fac, ex, c in curv:
    pts = np.array([(estado(hel, V, CAN, fac_R=fac, extra_kN=ex, Rscale=RS, psi_corr=PSIT)["n_rpm"] * I, estado(hel, V, CAN, fac_R=fac, extra_kN=ex, Rscale=RS, psi_corr=PSIT)["P_B"], V) for V in np.arange(12, 24.01, 0.5)])
    ok = pts[:, 0] <= 2000
    axs[0].plot(pts[ok, 0], pts[ok, 1], c, label=nm + " (A: P/D %.2f)" % hel.PD); axs[1].plot(pts[ok, 0], pts[ok, 1] * 1e3 / (2*np.pi*pts[ok, 0]/60), c)
    k = np.argmin(abs(pts[:, 2] - 21)); axs[0].plot(pts[k, 0], pts[k, 1], "o", color=c); axs[1].plot(pts[k, 0], pts[k, 1]*1e3/(2*np.pi*pts[k, 0]/60), "o", color=c)
pts = np.array([(estado(hold, V, CAN, fac_R=1.15, extra_kN=EXTRA, Rscale=RS, psi_corr=PSIT)["n_rpm"] * 2.467, estado(hold, V, CAN, fac_R=1.15, extra_kN=EXTRA, Rscale=RS, psi_corr=PSIT)["P_B"], V) for V in np.arange(12, 24.01, 0.5)])
axs[0].plot(pts[:, 0], pts[:, 1], "k-.", lw=1, label="severo con helice VIEJA (P/D 1,279): 101,5 % rpm"); k = np.argmin(abs(pts[:, 2] - 21)); axs[0].plot(pts[k, 0], pts[k, 1], "kx", ms=9)
for a in axs: a.axvline(1900, color="gray", lw=.8); a.grid(alpha=.3); a.set_xlabel("rpm del motor [rpm]")
axs[0].set_ylabel("Potencia al freno por motor [kW]"); axs[1].set_ylabel("Par [N.m]"); axs[0].legend(fontsize=7); axs[1].legend(fontsize=7)
axs[0].set_title("Regimen motor-helice (puntos = 21 kn; curvas 12-24 kn), banda P 0,85", fontsize=9); axs[1].set_title("Par vs rpm", fontsize=9); fig.tight_layout(); fig.savefig(os.path.join(OUT, "c2_grafico_regimen.png"), dpi=130); plt.close()
fig, ax = plt.subplots(figsize=(7.5, 5.2))
nn1 = np.linspace(600, 1900, 200); ax.fill_between(nn1, 0, mot.P(nn1), color="#e8eef7", label="Envolvente admisible D16 MH [EST]"); ax.plot(nn1, mot.P(nn1), C["k"], lw=2)
ax.plot(nn, 0.3111*nn, "m:", label="ZF 2050 A continuo (0,3111 kW/rpm)"); ax.plot([1900, 1900], [0, 600], C["k"], lw=1.2); ax.text(1860, 40, "100 % rpm", rotation=90, fontsize=8)
ax.plot(nn1, 0.9*mot.P(nn1), C["k"], ls="--", lw=.8, label="90 % MCR")
for nm, fac, ex, c in curv:
    pts = np.array([(estado(hel, V, CAN, fac_R=fac, extra_kN=ex, Rscale=RS, psi_corr=PSIT)["n_rpm"] * I, estado(hel, V, CAN, fac_R=fac, extra_kN=ex, Rscale=RS, psi_corr=PSIT)["P_B"]) for V in np.arange(14, 24.01, 0.25)])
    ax.plot(pts[:, 0], pts[:, 1], c, label=nm)
for cn, fac, ex in CONDS_:
    e = ev(hel, CAN, fac, ex); ax.plot(e["n_rpm"] * I, e["P_B"], "o", color="k", ms=5)
ax.set_xlim(900, 2000); ax.set_ylim(0, 640); ax.set_xlabel("rpm del motor"); ax.set_ylabel("P_B por motor [kW]"); ax.grid(alpha=.3); ax.legend(fontsize=7, loc="upper left")
ax.set_title("Envolvente motor + caja y curvas de helice (A: B5-100, P/D %.2f, 770 rpm); puntos = 21 kn" % hel.PD, fontsize=9); fig.tight_layout(); fig.savefig(os.path.join(OUT, "c2_grafico_envolvente.png"), dpi=130); plt.close()

# ============================================================ (8) Tabla de valores canonicos (CSV) y lista C0 v14
e_pr = ev(hel, CAN); e_sv = ev(hel, CAN, 1.15, 0); e_sx = ev(hel, CAN, 1.15, EXTRA)
canon = [
 ("R_tot 21 kn calma limpio C1 plena (con peso real)", f"{R21:.1f}", "kN", "38,5-41,0", "M1 x 1,031; peso contado UNA vez (A7 V05)"),
 ("PE 21 kn", f"{PE0:.0f}", "kW", "416-442", "idem; 416 sin peso, 442 = metodo A7 + peso"),
 ("R_tot servicio +15 % / severo (+15 % +sucio)", f"{1.15*R21:.1f} / {1.15*R21+EXTRA:.1f}", "kN", "", ""),
 ("P = eta_H eta_R (w -0,017, t 0,020, eta_R 0,882)", "0,85", "-", "0,82-0,88", "NPL F20 + A2; referencia"),
 ("eta_M", "0,951", "-", "0,94-0,97", "[EST]"),
 ("Ae/A0", "1,00 (B5-100), Z 5", "-", "Keller K 0-0,2: 0,80-1,00", "cota K 0,2 en severo; 2.o criterio abierto"),
 ("D / P/D / i / rpm helice", f"0,90 m / {hel.PD:.3f} / 2,467 / 770", "", "alt. B: P/D 1,158, i 2,250, 844 rpm", "P/D ajustable en pruebas"),
 ("eta0 libre / con psi y rugosidad (prueba)", f"{eta_AE[1.00]:.3f} / {e_pr['eta0']:.3f}", "-", "diseno 0,62 (0,58-0,66)", "referencia, banda -8/+2 % [EST]"),
 ("P_B por motor prueba / servicio / severo", f"{e_pr['P_B']:.0f} / {e_sv['P_B']:.0f} / {e_sx['P_B']:.0f}", "kW", "banda P 0,82-0,88", f"{100*e_pr['P_B']/PR:.0f} / {100*e_sv['P_B']/PR:.0f} / {100*e_sx['P_B']/PR:.0f} % MCR"),
 ("rpm motor prueba / servicio / severo", f"{100*e_pr['n_rpm']*I/NR:.1f} / {100*e_sv['n_rpm']*I/NR:.1f} / {100*e_sx['n_rpm']*I/NR:.1f}", "% de 1 900", "", "severo = 100 % por construccion"),
 ("Vmax libre calma / +15 % / +sucio", f"{Vm[0]:.1f} / {Vm[1]:.1f} / {Vm[2]:.1f}", "kn", "R +-10 %: +-0,4", "orden de magnitud"),
 ("MCR requerida total", f"{mcr(PE0):.0f}", "kW", f"{mcr(416,0.66,0.88):.0f}-{mcr(442,0.58,0.82):.0f}", "instalada 2 x 551 = 1 102: cubre +0,7 %"),
 ("Ord. 4.11 (21 kn a <= 90 % MCR, calma)", f"cumple: {e_pr['P_B']:.0f} kW = {100*e_pr['P_B']/PR:.0f} % MCR", "", "", ""),
 ("Eje portahelice d (UR M68 reconstruida)", "105", "mm", "100-110 (k 1,15-1,26; sigma_B 400-600: 93-113)", "[NV] a confirmar con la clase en C3"),
 ("Eje intermedio d", "85", "mm", "81-85", "[NV]"),
 ("Peso motores + reductores (2 lineas)", "3,95-4,20", "t", "+0,99 a +1,24 vs 2,958", "pesos secos [NV]"),
]
with open(os.path.join(OUT, "c2_valores_canonicos.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["magnitud", "valor_canonico", "unidad", "banda", "nota"]); w.writerows(canon)
P("\n" + "=" * 100); P("(8) VALORES CANONICOS C2 (c2_valores_canonicos.csv)"); P("=" * 100)
for r in canon: P("  " + " | ".join(r))
P("\nQUE CAMBIA EN C0 (propuesta v14; NO aplicada, decide A3 + la alumna, regla A4-95):")
P("  1. Peso: motores+reductores 2,958 -> 3,95-4,20 t (+0,99...+1,24 t; con RC 4,59 t); Delta 32,91 -> 33,90-34,15 t; LCG -0,013...-0,016 m; KG -0,014...-0,018 m; T +1,3...1,6 cm; absorbe 28-35 % del margen de 3,54 t.")
P("  2. Eje portahelice 100 -> 105 mm [NV] (intermedio 80 -> 85 mm); maza 162 mm = 1,54 d: A3 verifica cono/maza.")
P("  3. Izado: >= 2,5 t por linea (D16 MH + ZF ~2,1 t secos; 2,3 t con RC) y huella 2,90 m, carter semiancho 0,535 m (A3-164).")
P("  4. Rpm de helice 850 -> 770 (i 2,467); helice B5-100 P/D %.2f D 0,90 (no 'B5-95 P/D 1,28'); MCR de diseno 965 -> 1 094 kW (banda arriba); eta_o 0,58 -> 0,62 (referencia); P 1,00 -> 0,85." % hel.PD)
P("  5. eps 7,85 gr / psi 13,8 gr con ZF 2050 A 10 gr => motor inclinado 2,15 gr [NV limite D16 MH]; descenso real del ZF [NV].")
P("  6. Consumo: P_B a 21 kn = 2 x %.0f kW (prueba) / 2 x %.0f kW (servicio +15 %%) = %.0f kW vs 868 kW de C0 (+%.0f %%): autonomia de C0 (413 / 344 MN con 20 %% de reserva) bajaria a ~%.0f / ~%.0f MN [orden de magnitud; sfoc F53 198-215 g/kWh]: A3 recalcula (el 300 MN queda justo con reserva)." % (e_pr["P_B"], e_sv["P_B"], 2*e_sv["P_B"], 100*(2*e_sv["P_B"]/868-1), 413/(2*e_sv["P_B"]/868), 344/(2*e_sv["P_B"]/868)))
P("  7. Aviso de ventilacion: cobertura 0,23-0,43 D (< 0,5 D deseable) sin cambio.")
open(os.path.join(OUT, "c2_cierre.txt"), "w").write("\n".join(L))
