"""A7 C4-V04: numeral de equipamiento (ABS HSC 3-5-1/3.1), poder de agarre (Ap. 3-5-A1), cadena/caja, molinete (11.3.2), bita de remolque y brida.
Geometria desde offsets (motor A7, c1/a7_motor.py); textos de ABS: contexto/texto/ABS_HSC_estructura.txt (l. 9919-10040, 10790-10810). No importa modulos de A3/A4. Sin regresiones (R2 n/a).
Rotulos: [NV] no verificado; [EST] +-30 %."""
import os, sys, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import c4_common as C
M = C.M; V14 = C.V14
c = V14.CascoT(801)
L = []
def P(s=""): print(s); L.append(s)
D = 34.404; Dsw = 34.404
P("== 1. Numeral de equipamiento EN = k D^(2/3) + m (B a + sum b h) + n A  (k 1; m 2; n 0,1) ==")
# calado en rosca L0 (28,609 t con margen, LCG 8,6224 KG 1,8008): equilibrio libre trimado
e = c.equilibrio(28.6085/M.RHO, (8.6224, 0.0, 1.76), 0.0, guess=(0.9, 0.0)); T0, th0 = e["T"], e["th"]
e1 = c.equilibrio(34.4043/M.RHO, (8.1756, 0.0, 1.77), 0.0, guess=(0.97, 0.0)); T1, th1 = e1["T"], e1["th"]
P(f"  T (en x = Lw/2) en rosca L0: {T0:.4f} m (A4 0,899 sin asiento) ; plena carga C1: {T1:.4f} m; asiento L0 {np.degrees(np.tan(th0))*0+np.tan(np.radians(th0))*1950:+.1f} cm, C1 {np.tan(np.radians(th1))*1950:+.1f} cm (+ popa)")
xm = M.XREF
zd_mid = float(c.itp["zd"](xm)); zcc_mid = float(c.itp["zcc"](xm))
P(f"  a (L/2={xm:.2f} m): zd(trancanil) {zd_mid:.4f}; zcc(crujia) {zcc_mid:.4f} -> a = zd - T0 = {zd_mid-T0:.4f} m (A4 1,551 con zd 2,450) ; con zcc: {zcc_mid-T0:.4f}")
B = 6.0; a = zd_mid - T0
XL = 19.58   # ABS 'A' dentro de L (A4 usa x 0-19,58); c.xmax = largo total del casco
x = np.linspace(0, XL, 4001)
zdx = c.itp["zd"](x); zcx = c.itp["zcc"](x)
# perfil del casco sobre la flotacion de plena carga (summer): recta T(x) con el asiento de C1
Tsw = T1 + (xm - x) * 0 + np.tan(np.radians(th1))*(xm - x)*0   # calado local ~ T1 ; el asiento de 0,3 gr cambia +-0,05 m en los extremos (se evalua abajo)
def perfil(Tfun):
    h = np.clip(zdx - Tfun, 0, None); return float(np.trapezoid(h, x))
A_h0 = perfil(T1)
Tl = T1 + np.tan(np.radians(th1))*(x - xm)*(-1)   # asiento + por popa -> calado mayor a popa
A_hc = perfil(Tl)
xt = np.linspace(0, c.xmax, 4001); P(f"  (hasta la roda x {c.xmax:.2f}: {float(np.trapezoid(np.clip(c.itp[chr(122)+chr(100)](xt) - T1, 0, None), xt)):.2f} m2)"); P(f"  A casco sobre la flotacion C1 (x 0-{XL}): {A_h0:.2f} m2 (WL horizontal {T1:.3f}); con asiento {A_hc:.2f} m2 (A4 31,34 m2 sobre 0,974 desde x 0 a 19,58)")
# casilla: x 7,5-13,0 hasta z 5,05 + parabrisas hasta 13,258 (aprox. cuña)
xc = np.linspace(7.5, 13.0, 1101); A_cab = float(np.trapezoid(5.05 - c.itp["zcc"](xc), xc)) + 0.258*0.5*(5.05 - 3.8 + (5.05-4.95))*0 + 0.258*(5.05-3.8)*0.5
P(f"  A casilla: x 7,5-13,0 {float(np.trapezoid(5.05 - c.itp['zcc'](xc), xc)):.2f} m2 + parabrisas/visera x 13,0-13,258 ~{0.258*(5.05-3.8)*0.5:.2f} = {A_cab:.2f} m2 (A4 14,82)")
A_extra = 2.0
# alturas: casilla b = 3,2 m > B/4; h1 sobre cubierta en crujia
h1 = 5.05 - zcc_mid
bh = 3.2*h1
P(f"  casilla: b 3,2 m > B/4 = 1,5 ; h1 = 5,05 - {zcc_mid:.3f} = {h1:.3f} m ; b h = {bh:.3f} (A4 8,317)")
for nm, Ah in (("A7 WL horizontal", A_h0), ("A7 con asiento", A_hc)):
    A = Ah + A_cab + A_extra
    EN = 1.0*D**(2/3) + 2*(B*a + bh) + 0.1*A
    P(f"  {nm}: A = {A:.2f} m2 ; EN = {D**(2/3):.3f} + 2 ({B*a:.3f} + {bh:.3f}) + 0,1 x {A:.2f} = {EN:.2f} (A4 50,64 / sensibilidad 50,3-54,5)  A/EN = {A/EN:.3f}")
EN = D**(2/3) + 2*(B*a + bh) + 0.1*(A_h0 + A_cab + A_extra)
P(f"  Sensibilidad: Delta 34,404 -> 35,385 (si el margen no absorbe): EN {35.385**(2/3) + 2*(B*a + bh) + 0.1*(A_h0 + A_cab + A_extra):.2f}; con 6 m2 extra (cofre/cuna/balsa/baranda): +0,6")
P(f"  Tabla 1 (UA3, EN 50 <= EN < 60; nota *: numeral inferior): 2 anclas sin cepo 120 kg, 192,5 m, Ø12,5 gr.1. Si EN < 50: UA2: 2 x 100 kg, 192,5 m. EN depende de 'a' por T en rosca +-0,01 m: +-0,12.")
P(f"  Banda EN {EN-0.6:.1f}-{EN+4:.1f}: UA3 en toda la banda (UA4 recien desde 60).")
# 2. poder de agarre
P("\n== 2. Apendice 3-5-A1: HP = 0,0195 A Vw^2 + 0,114 D L Vc^1,825 + 7,74 Np Ap Vc^2 [kg] (Vw >= 50 kn, Vc >= 3 kn) ==")
Af = 6.0*(zd_mid - T1) + 3.2*h1 + 3.0     # area frontal por encima de la flotacion (B a_sw + b h + 3 m2 [EST: barandas, antenas, mastil])
for Ap, nm in ((0.785, "D 1,00 (A4)"),):
    for Vw in (50, 60):
        HP = 0.0195*Af*Vw**2 + 0.114*D*19.5*3**1.825 + 7.74*2*Ap*3**2
        P(f"  A frontal {Af:.1f} m2 (A4 20,6) Vw {Vw} kn Vc 3 kn Np 2 Ap {Ap} ({nm}): HP = {0.0195*Af*Vw**2:.0f} + {0.114*D*19.5*3**1.825:.0f} + {7.74*2*Ap*9:.0f} = {HP:.0f} kg (A4 {1683} kgf = 16,5 kN a Vw 50) -> HP/masa para 90 kg: {HP/90:.1f} ; para 120 kg: {HP/120:.1f}")
P(f"  Lectura: con un solo ancla (Ap. 3-5-A1, cadena 192,5/2 = 96,25 m) el ancla de 90 kg debe tener poder de agarre CERTIFICADO >= {0.0195*Af*2500 + 0.114*D*19.5*3**1.825 + 7.74*2*0.785*9:.0f} kg (relacion {(0.0195*Af*2500 + 0.114*D*19.5*3**1.825 + 7.74*2*0.785*9)/90:.1f} x masa): [NV certificado]. 5.1 dice que 3-5-1/9 (rebaja 25 % HHP) NO aplica con el Ap.; los 90 kg = 120 x 0,75 provienen de 9.3, que es la via de 2 anclas.")
# 3. caja de cadenas
P("\n== 3. Cadena y caja ==")
mu = 0.0218*12.5**2
P(f"  masa lineal 0,0218 d^2 = {mu:.3f} kg/m [EST NV]; 96,25 m = {96.25*mu:.1f} kg (A4 328) ; 192,5 m = {192.5*mu:.0f} kg")
BS = 9.80665*12.5**2*(44 - 0.08*12.5)/1000
P(f"  BS grado 1 = 9,81 d^2 (44 - 0,08 d)/1000 = {BS:.1f} kN (A4 65,9; formula de memoria NV)")
V_caja = 0.4*1.0*1.4 + 0.4*0.74*1.4
P(f"  caja: x 18,2-18,6 |y|<=0,5 + nicho x 18,6-19,0 |y|<=0,37, z 1,4-2,8: {V_caja:.3f} m3 (A4 0,974) ; cadena 1,1 d^2 L/1e5 = {1.1*12.5**2*96.25/1e5:.3f} m3 -> {1.1*12.5**2*96.25/1e5/V_caja*100:.0f} % ; 192,5 m: {1.1*12.5**2*192.5/1e5/V_caja*100:.0f} %")
# semimanga interior en la caja: casco (hexagono) a z de piso 1,4 y z 2,0, x 18,2-19,06
for xx in (18.2, 18.6, 19.0, 19.06):
    yy = []
    for zz in (1.4, 2.0, 2.8):
        # semimanga del hexagono a la cota zz entre quilla-pantoque-trancanil (casco hasta cubierta)
        zk = float(c.itp["zk"](xx)); zc = float(c.itp["zc"](xx)); hc = float(c.itp["hc"](xx)); zdd = float(c.itp["zd"](xx)); hd = float(c.itp["hd"](xx))
        if zz < zk: yy.append(0.0)
        elif zz < zc: yy.append(hc*(zz-zk)/(zc-zk))
        else: yy.append(hc + (hd-hc)*(zz-zc)/(zdd-zc) if zdd > zc else hd)
    P(f"  semimanga exterior x {xx:5.2f}: z1,4 {yy[0]:.3f} z2,0 {yy[1]:.3f} z2,8 {yy[2]:.3f} (cubierta zd {float(c.itp['zd'](xx)):.3f}; menos chapa+refuerzo ~0,03-0,05)")
# 4. molinete (11.3.2)
P("\n== 4. Molinete HWC3500 (ABS 3-5-1/11.3) ==")
Bw, Hw, Lw_ = 0.549, 0.316, 0.515
Px = 200*Bw*Hw; f_ = min(1 + Bw/Hw, 2.5); Py = 150*f_*Lw_*Hw
P(f"  Px = 200 B H = {Px:.1f} kN ; f = {f_:.2f} ; Py = 150 f L H = {Py:.1f} kN (A4 34,7 / 61,0)")
for hh in (0.20,):
    for (xi, yi, nm) in ((0.130, 0.154, "x = 0,130 / y = 0,154 (A4)"), (0.154, 0.130, "invertido")):
        Rb = Px*hh/(4*xi) + Py*hh/(4*yi) - 57*9.81/4/1000
        for d, As, nmb in ((12, 84.3, "M12"), (16, 157, "M16")):
            P(f"  pernos {nmb} 8.8 (As {As} mm2, prueba 580 MPa) h_eje {hh} m, {nm}: R_tracc = {Rb:.1f} kN/perno ; prueba {As*580/1000:.1f} kN -> coef. {As*580/1000/Rb:.2f}")
# 5. remolque / bita
P("\n== 5. Brida de remolque y bita ==")
BSr = 65.0
for (xg, yg, xv) in ((18.5, 1.25, 22.5),):
    th = np.degrees(np.arctan(yg/(xv-xg)))
    Tl_ = BSr/(2*np.cos(np.radians(th)))
    P(f"  guia (x {xg}, |y| {yg}) a vertice a {xv-xg:.1f} m: angulo {th:.2f} gr; tension por ramal {Tl_:.1f} kN ; x1,2 = {1.2*Tl_:.1f} kN (A4 34,0 / 40,9)")
    dir_b = np.array([17.6-xg, 1.0-yg]); dir_b /= np.linalg.norm(dir_b); dir_v = np.array([xv-xg, -yg]); dir_v /= np.linalg.norm(dir_v)
    Fg = Tl_*np.linalg.norm(dir_b + dir_v)
    P(f"  carga RESULTANTE sobre cada guia (linea bita-guia-vertice): {Fg:.1f} kN (x1,2 = {1.2*Fg:.1f} kN), dirigida hacia crujia/popa-proa {np.degrees(np.arctan2(*(dir_b+dir_v)[::-1])):.0f} gr -> NO verificada en A3/A4 (guia a 0,30 m del borde)")
def Zt(D_, t_): d_ = D_ - 2*t_; return np.pi/32*(D_**4 - d_**4)/D_/1e3   # cm3 (D en mm)
for D_, t_, F in ((168.3, 8, 40.9), (193.7, 8, 78.0), (168.3, 8, 78.0)):
    Z = Zt(D_, t_)
    P(f"  bita tubo Ø{D_}x{t_}: Z {Z:.0f} cm3 (A4 154/208) ; F {F} kN a 0,20 m: sigma = {F*0.20*1e3/ (Z*1e-6)/1e6:.0f} N/mm2 (limite 0,8 x 125 = 100)")
open(os.path.join(H, "salida", "c4_04_fondeo.txt"), "w").write("\n".join(L))
