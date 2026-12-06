"""C2.2 (A4-121/122) Estela w, deduccion t, eficiencia rotativa relativa eta_R, eta_H, eta_M en funcion de V (Fn = V/sqrt(g Lw)).
Reproducir: cd calculos/agente4 && python3 -I c2_propulsivos.py -> c2_salida/c2_propulsivos.txt, c2_propulsivos.csv
Metodos:
 N  NPL Bailey 1976 (F20; PDF contexto/material_ana/formas_tunel/NPL_Round_Bilge_Bailey_1976.pdf, pag. 81-83 = Figs. 43-45), curvas AJUSTADAS por los autores
    a medidas de modelo autopropulsado, bihelice con ejes de 5-12,5 gr, M = L/vol^(1/3) ~ 6 (el nuestro 6,1), sin cuña. LECTURA GRAFICA de A4 (no hay tabla): +-0,02 (w),
    +-0,03 (t, P); dispersion de los puntos +-0,04-0,05. No es regresion (sin R^2); n ~ 10-15 puntos por M y curva (conteo visual). Fn 0,3-1,1. Nuestro Fn(21 kn) = 0,78 dentro.
    Limites: casco redondo CB 0,397 (el nuestro doble pantoque CB 0,335), escala de modelo sin correccion de efecto de escala.
 H  Holtrop-Mennen 1982 bihelice (F48): w = 0,3095 CB + 10 CV CB - 0,23 D/sqrt(B T); t = 0,325 CB - 0,1885 D/sqrt(B T); eta_R = 0,9737 + 0,111 (CP - 0,0225 lcb) - 0,06325 P/D.
    R^2 y n NO informados por la fuente; muestra de buques de desplazamiento => solo 'referencia / orden de magnitud' (regla de regresiones).
 B  Estimacion FISICA de w (capa limite turbulenta de placa plana bajo el fondo, perfil 1/7, disco de la helice bajo el fondo): solo w, no t ni eta_R.
"""
import os, sys, csv
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
OUT = os.path.join(H, "c2_salida"); os.makedirs(OUT, exist_ok=True)
G = 9.80665; KN = 0.514444; NU = 1.1883e-6; Lw = 19.5
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)

# --- datos de la lancha (C1 plena, c2_resistencia.py)
CB, CP, bwl, T, D_h = 0.335, 0.722, 5.166, 0.952, 0.90
lcb = (8.193 - Lw / 2) / Lw * 100      # % L desde la media; negativo a popa (LCB hidrostatico 8,177 -> -8,07 %)
lcb = (8.177 - Lw / 2) / Lw * 100
def cf(Re): return 0.075 / (np.log10(Re) - 2) ** 2

# --- N: NPL lectura grafica M ~ 6 sin cuña (Fn, valor)
NPL = {"w": ([0.4, 0.5, 0.6, 0.7, 0.8, 0.9], [0.012, 0.004, -0.004, -0.012, -0.018, -0.022]),
       "t": ([0.3, 0.45, 0.6, 0.77, 0.93], [0.16, 0.078, 0.037, 0.020, 0.014]),
       "P": ([0.4, 0.9], [0.869, 0.888])}
def npl(k, Fn): x, y = NPL[k]; return float(np.interp(Fn, x, y))
# --- H
def holtrop(Vkn, PD=1.2, onepk=1.2):
    V = Vkn * KN; Re = V * Lw / NU; CV = onepk * cf(Re) + 0.0004
    w = 0.3095 * CB + 10 * CV * CB - 0.23 * D_h / np.sqrt(bwl * T)
    t = 0.325 * CB - 0.1885 * D_h / np.sqrt(bwl * T)
    eR = 0.9737 + 0.111 * (CP - 0.0225 * lcb) - 0.06325 * PD
    return w, t, eR
# --- B
def w_bl(Vkn, xw=15.0, clear=0.198, D=D_h):
    V = Vkn * KN; Re = V * xw / NU; dl = 0.37 * xw * Re ** -0.2
    # disco circular; y = distancia al fondo = clear + (z_top - z); media del defecto (1 - (y/dl)^(1/7)) sobre el disco, solo y < dl
    r = D / 2; n = 400; th = np.linspace(0, 2 * np.pi, n); rr = np.linspace(0, r, n // 2)
    RR, TH = np.meshgrid(rr, th); zc = RR * np.sin(TH); y = clear + (r - zc)
    wake = np.where(y < dl, 1 - (np.maximum(y, 1e-6) / dl) ** (1 / 7), 0.0)
    return float(np.sum(wake * RR) / np.sum(RR)), dl

P("=== C2.2 Coeficientes propulsivos (A4-121) ===")
P(f"Datos: CB {CB} CP {CP} bwl {bwl} T {T} D {D_h} lcb {lcb:.2f} % L (a popa) M = Lw/vol^(1/3) = {Lw/(32.13)**(1/3):.2f}; Fn(21 kn) = {21*KN/np.sqrt(G*Lw):.3f}")
rows = []
P(f"{'V kn':>5s} {'Fn':>5s} | {'wN':>6s} {'tN':>6s} {'PN=nHnR':>7s} {'nH_N':>6s} {'nR_N':>6s} | {'wH':>6s} {'tH':>6s} {'nR_H(P/D1,2)':>12s} {'nH_H':>6s} {'PH':>6s} | {'wB':>6s} {'delta m':>7s}")
for V in (6, 8, 10, 12, 14, 16, 18, 20, 21, 22, 24, 26):
    Fn = V * KN / np.sqrt(G * Lw)
    wN, tN, PN = npl("w", Fn), npl("t", Fn), npl("P", Fn)
    nHN = (1 - tN) / (1 - wN); nRN = PN / nHN
    wH, tH, eR = holtrop(V); nHH = (1 - tH) / (1 - wH)
    wB, dl = w_bl(V)
    ext = "" if 0.3 <= Fn <= 1.1 and Fn >= 0.4 else " *extrap. NPL"
    rows.append(dict(V=V, Fn=Fn, wN=wN, tN=tN, PN=PN, nH_N=nHN, nR_N=nRN, wH=wH, tH=tH, nR_H=eR, nH_H=nHH, PH=nHH * eR, wB=wB))
    P(f"{V:5.1f} {Fn:5.2f} | {wN:6.3f} {tN:6.3f} {PN:7.3f} {nHN:6.3f} {nRN:6.3f} | {wH:6.3f} {tH:6.3f} {eR:12.3f} {nHH:6.3f} {nHH*eR:6.3f} | {wB:6.3f} {dl:7.3f}{ext}")
with open(os.path.join(OUT, "c2_propulsivos.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
P("\nHoltrop: sensibilidad a 21 kn (P/D 1,0-1,4; 1+k 1,1-1,4; D 0,85-0,95):")
for pd_ in (1.0, 1.2, 1.4):
    for k in (1.1, 1.4):
        w_, t_, e_ = holtrop(21, PD=pd_, onepk=k); P(f"  P/D {pd_} 1+k {k}: w {w_:.3f} t {t_:.3f} eta_R {e_:.3f} eta_H {(1-t_)/(1-w_):.3f} P {(1-t_)/(1-w_)*e_:.3f}")
P("\nResumen a 21 kn (Fn 0,78): NPL w -0,018 t 0,02 (nH 0,96) P = nH nR 0,88 (+-0,03; dispersion +-0,05) -> nR_impl 0,92; Holtrop w 0,02 t 0,03 nH 0,99 nR 1,00 P 0,99; fisico w_BL ~ 0.")
P("Diferencia principal: P = 0,88 (NPL, modelo bihelice ejes inclinados, M 6) vs 0,99 (Holtrop, buques de desplazamiento) vs 1,00 (C0, A4-07).")
P("Efecto de la inclinacion psi 13,8 gr: NPL ya incluye ejes 5-12,5 gr; fuera de F20 no hay dato de psi > 12,5 gr (nuestro psi geometrico 13,7 gr = ejes 7,8 + 1,4 + trim din. + planta 7,1: A4-30). [EST A4-30: 0,25 %/gr psi sobre eta_o; sin fuente].")

# --- eta_M
P("\n=== eta mecanica (A4-122) ===")
P("M1 (C0, A4-07, F49/F50 no dan eficiencias): eta_S 0,98 (linea de ejes con prensaestopa, 2 apoyos + arbotante) x eta_G 0,97 (reductor angular ZF 2050 A, 2 etapas) = 0,951 [EST, sin ficha de eficiencia].")
P("M2 (por componente, [NV: valores tipicos de catalogo, sin fuente en fuentes/]): reductor angular 2 etapas 2 x 0,985 = 0,970 (plena carga); linea de ejes 2 apoyos 0,995^2 x sello 0,995 = 0,985 => eta_M = 0,955 (banda 0,94-0,97).")
P("Conclusion: eta_M = 0,951 (C0) sin cambio; banda 0,94-0,97 (+-1,5 %); PEDIR A2 ficha de eficiencia ZF 2050 A (kW/rpm de la hoja ZF no la incluye). A carga parcial (<30 %) eta_G baja 1-2 puntos: relevante para 6-10 kn.")
open(os.path.join(OUT, "c2_propulsivos.txt"), "w").write("\n".join(L))
