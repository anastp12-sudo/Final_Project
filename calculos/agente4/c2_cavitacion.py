"""C2.4.1 (A4-125) Ae/A0 necesario contra cavitacion.  Reproducir: python3 -I c2_cavitacion.py -> c2_salida/c2_cavitacion.txt
Criterio 1  KELLER (F52; secundaria: docstring de wageningen.py que cita Holtrop-Mennen 1982 y Carlton 2007 9.10 [verificar contra el libro]):
   (Ae/A0)min = K + (1,3 + 0,3 Z) T / ((p0 - pv) D^2), T [N] por helice, p0 = patm + rho g h (h = inmersion del eje), D [m]; K = 0,20 monohelice;
   bihelice K: NO verificado [NV] -> se barre K = 0 / 0,10 / 0,20. Es formula empirica (R^2, n y rango NO informados por la fuente => 'orden de magnitud / cota', no valor
   adoptado por si solo). Comprobacion con el ejemplo de ITU (F46: Z 5, T 22,90 kN, D 1,0 m, h 1,0 m -> 0,591): reproduce con K = 0 (ver abajo).
Criterio 2  BURRILL (F46): tau_c = T/(Ap 1/2 rho VR^2), VR^2 = VA^2 + (0,7 pi n D)^2, Ap/Ad = 1,067 - 0,229 P/D (MIT). Se CALCULA tau_c y sigma_0,7R, pero el limite
   (diagrama de Burrill / Gawn-Burrill) NO esta en el repo [NV]; la 'correlacion de Carmichael' reconstruida en F46 da tau_c < 0 para sigma 0,1-1,0 y C 5-25 % (se muestra
   abajo) => ilegible, NO USABLE. => el 2.o criterio queda PENDIENTE (pedido a A2 / alumna: diagrama de Burrill digitalizado); se informan tau_c y sigma para cuando llegue.
Criterio 3 (verificacion, no dimensiona): velocidad de punta y sigma de punta (ventilacion/cavitacion de punta por poca cobertura).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from c2_comun import *
import c2_serieB as B
L = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)
from c2_comun import keller
P("=== Comprobacion Keller con el ejemplo de ITU (F46): Z 5, T 22,90 kN, D 1,0 m, h 1,0 m, agua dulce/mar ===")
for rho in (1000, 1025):
    for pv in (1704, 2339):
        P(f"  rho {rho} pv {pv}: K=0 -> {keller(22900,1.0,5,1.0,0,pv,rho):.3f} ; K=0,1 -> {keller(22900,1.0,5,1.0,0.1,pv,rho):.3f} ; K=0,2 -> {keller(22900,1.0,5,1.0,0.2,pv,rho):.3f}  (ITU: 0,591)")
P("  => el ejemplo ITU coincide con K = 0 (no con K = 0,2): la constante K de la fuente secundaria NO esta confirmada [NV]; se usa banda K 0-0,2 y se adopta la cota K = 0,2.")
P("\n=== Carmichael (F46) reconstruida: tau_c = C(0,0305 s - 0,0174) + 0,523 s - 0,3064 ===")
for s in (0.2, 0.4, 0.6, 1.0):
    P(f"  sigma {s}: " + "  ".join(f"C={C}%: {C*(0.0305*s-0.0174)+0.523*s-0.3064:+.3f}" for C in (5, 15, 25)))
P("  => negativa en casi todo el rango: la reconstruccion OCR de F46 es inutilizable; NO se usa.")
# --- cargas de diseno (T por helice en N)
D = 0.90; Z_opts = (4, 5)
def T_prop(fac, extra_kN, pk): return (R_tot(21) * fac + extra_kN) * 1e3 / 2 / (1 - PROP[pk]["t"])
casos = [("calma 21 kn (Ord 4.11)", 1.0, 0.0), ("servicio +15 % mar", 1.15, 0.0), ("servicio +15 % +sucio(+1,9 kN)", 1.15, 1.9)]
P("\n=== Ae/A0 minimo (Keller) por helice, D = %.2f m; R_tot C1 plena 21 kn calma = %.1f kN ===" % (D, R_tot(21)))
hdr = " ".join(f"Z{z}/K{k}" for z in Z_opts for k in (0, 0.1, 0.2))
P(f"{'caso':32s} {'t':>5s} {'T kN':>6s} {'h eje m (condicion)':>34s} {'p0-pv':>6s} | {hdr}")
res = {}
for nm, fac, ex in casos:
    for pk in ("N (NPL, banda baja)", "H (Holtrop, alta)") if fac == 1.0 else ("M (intermedio [EST])",):
        T = T_prop(fac, ex, pk)
        for hn, h in H_EJE.items():
            p0 = PATM + RHO * G * h
            v = [keller(T, D, z, h, k) for z in Z_opts for k in (0, 0.1, 0.2)]
            res[(nm, pk, hn)] = v
            P(f"{nm:32s} {PROP[pk]['t']:5.3f} {T/1e3:6.2f} {hn+' '+format(h,'.3f'):>34s} {(p0-PV)/1e3:6.1f} | " + "  ".join(f"{x:6.3f}" for x in v))
P("  Lectura: 'servicio +15 %' con inmersion dinamica 21 kn [EST A3-149] es el caso gobernante.")
v = res[("servicio +15 % mar", "M (intermedio [EST])", "21 kn dinamica [EST A3]")]
P(f"  Gobernante: Z4 -> Ae/A0 {v[0]:.2f}-{v[2]:.2f}; Z5 -> {v[3]:.2f}-{v[5]:.2f} (K 0-0,2). Sensibilidad a D: +-0,05 m => -/+ 10 % en el termino variable.")
P("  Sensibilidad a pv (15 C 1,70 kPa; 30 C 4,25 kPa): ", ", ".join(f"pv {p}: Z5 K0,2 {keller(T_prop(1.15,0,'M (intermedio [EST])'),D,5,H_EJE['21 kn dinamica [EST A3]'],0.2,p):.3f}" for p in (1704, 4246)))
# --- Burrill: tau_c, sigma0,7 (sin limite)
P("\n=== Burrill (solo calculo de tau_c y sigma_0,7R; limite [NV]) en el punto de servicio, D 0,90, n = 770 rpm (i 2,467) ===")
n = 770 / 60.0
for z, ae, pd_ in ((4, 0.85, 1.25), (5, 0.85, 1.25), (5, 0.95, 1.25), (5, 1.05, 1.25)):
    pk = "M (intermedio [EST])"; T = T_prop(1.15, 0, pk); VA = 21 * KN * (1 - PROP[pk]["w"])
    for hn in ("C1 estatica", "21 kn dinamica [EST A3]"):
        h = H_EJE[hn]; p0 = PATM + RHO * G * h
        VR2 = VA**2 + (0.7 * np.pi * n * D)**2
        sig = (p0 - PV) / (0.5 * RHO * VR2)
        Ap = ae * (np.pi * D**2 / 4) * (1.067 - 0.229 * pd_)
        tau = T / (Ap * 0.5 * RHO * VR2)
        P(f"  Z{z} Ae/A0 {ae:.2f} P/D {pd_}: h {h:.3f} ({hn}): sigma_0,7R {sig:.3f}  Ap {Ap:.3f} m2  tau_c {tau:.3f}  V_tip {np.pi*n*D:.1f} m/s  sigma_tip(h punta) {(p0-PV)/(0.5*RHO*(VA**2+(np.pi*n*D)**2)):.3f}")
P("  tau_c y sigma son datos para el diagrama de Burrill [NV]: PENDIENTE (pedir a A2: diagrama/ecuaciones 5-10 % de cavitacion en dorso, Carlton cap. 9).")
# --- ventilacion / cobertura
P("\n=== Aviso de cobertura/ventilacion (A3-149: cobertura de punta 0,383 m C1 / 0,255 m C7 estatica; 0,21 m a 21 kn [EST]) ===")
for c, cov in (("C1 estatica", 0.383), ("C7 estatica", 0.255), ("21 kn dinamica [EST]", 0.21)):
    P(f"  {c}: cobertura de punta {cov:.3f} m = {cov/D:.2f} D ; p_punta_sup - pv = {(PATM+RHO*G*cov-PV)/1e3:.1f} kPa (con p = patm + rho g cov). Deseable >= 0,5 D (Gerr [NV]): NO cumple => riesgo de ventilacion en cabeceo/ola; sin criterio normativo verificado [NV].")
open(os.path.join(OUT, "c2_cavitacion.txt"), "w").write("\n".join(L))
