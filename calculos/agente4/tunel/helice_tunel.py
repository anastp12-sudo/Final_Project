"""A4-30..A4-33  Helice preliminar (con/sin tunel) y evaluacion de tunel parcial (Blount, F17).
Reproducir: cd calculos/agente4/tunel && python3 -I helice_tunel.py  -> salida/helice_tunel.txt
Ejes (A3): x desde espejo (+proa), y + estribor, z desde linea base. SI: m, kN, kW, kn, rpm.

Metodo de helice: optimo de Betz/Prandtl con perdidas de perfil, algoritmo de Adkins & Liebeck (1994, J. Propulsion 10(5)) -- NO esta
en fuentes/ (formulas de memoria, verificar con A2); no es B-series ni Gawn. Sirve para COMPARAR D, rpm, inclinacion; el eta_o absoluto
se calibra con el supuesto de proyecto (0,58-0,62). Cavitacion: Keller (formula clasica, tambien de memoria, K=0,2 bimotor). Burrill: sin
curva en fuentes -> NO calculado.
"""
import os, json, numpy as np
from scipy.optimize import brentq
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "salida"); os.makedirs(OUT, exist_ok=True)
A3 = os.path.join(H, "..", "..", "agente3", "salida_c03", "offsets_semimangas.csv")
L = []
def P(s=""): print(s); L.append(s)
RHO, G, KN = 1025.0, 9.80665, 0.514444
PATM, PV = 101325.0, 1700.0

# ---------------- datos de entrada (A4-28 / A3 arreglo) ----------------
V = 21 * KN; W_, T_ = 0.05, 0.05                       # w y t supuestos del proyecto (A4: w ~ t ~ 0,05)
R_calma = 42.0e3                                        # N, A4-28 (R total 21 kn)
Z, ETA_S, ETA_G = 5, 0.98, 0.97
Va = V * (1 - W_)
T_calma = R_calma / 2 / (1 - T_)                        # N por helice
MARGEN = 1.15                                           # +15 % de mar (A4-08): punto de diseno de servicio
T_serv = T_calma * MARGEN
PB_serv_total = 946.0                                   # kW A4-28 (potencia al freno de servicio, eta_o 0,58)
PD_ref = PB_serv_total / 2 * ETA_S * ETA_G              # kW por helice, entregado (eta_o 0,58 implicito)
# geometria actual (A3-25/A3-30)
HUB = dict(x=1.30, y=1.75, z=0.2558); BRIDA = (6.0, 1.10, 0.9578); D0 = 0.85
TPP, TPR, T_LW2 = 1.018, 0.938, 0.985                   # A4-28: calados a plena carga; flotacion en x=1,3 ~ 1,018 - ... ver abajo
def z_flot(x, Tlw2=T_LW2, asiento_m=0.077, Lw=19.5):   # flotacion estatica con asiento 7,7 cm por popa (plena carga)
    return Tlw2 + (Lw / 2 - x) * asiento_m / Lw

# ---------------- fondo del casco z_b(x, y) a partir de offsets (A3) ----------------
def cargar_offsets():
    ls = [l for l in open(A3) if not l.lstrip('"').startswith("#")]
    rows = [l.strip().split(",") for l in ls][1:]
    hdr = ls[0].strip().split(",")
    zl = [0.0, .25, .5, .75, 1.0, 1.25, 1.5]
    X = []; TAB = []
    for r in rows:
        x = float(r[1]); zq = float(r[2]); ys = {}
        for h, v in zip(hdr[8:], r[8:]):
            if v != "": ys[float(h.split("=")[1])] = float(v)
        X.append(x); TAB.append((zq, ys))
    return np.array(X), TAB
XS, TAB = cargar_offsets()
def zb(x, y):
    """cota z del fondo (V-bottom) en (x,y): inversa de y(z) interpolada en x"""
    out = []
    for (zq, ys) in TAB:
        zs = sorted(ys); pts = [(zq, 0.0)] + [(z, ys[z]) for z in zs if ys[z] > 0.0]
        pts = sorted(set(pts)); zz = np.array([p[0] for p in pts]); yy = np.array([p[1] for p in pts])
        out.append(np.interp(y, yy, zz))
    return float(np.interp(x, XS, out))

# ---------------- optimo de helice (Adkins-Liebeck) ----------------
def al_diseno(D, n_rpm, T, Va, Z=5, xh=0.2, eps=0.03, Cl=0.25, N=40):
    R = D / 2; om = n_rpm * 2 * np.pi / 60; lam = Va / (om * R)
    xi = np.linspace(xh, 1.0, N + 1)[1:] - (1 - xh) / (2 * N)         # puntos medios
    xi = np.linspace(xh, 1.0, N, endpoint=False) + (1 - xh) / (2 * N)
    Tc = 2 * T / (RHO * Va ** 2 * np.pi * R ** 2)
    def integrales(zeta):
        phit = np.arctan(lam * (1 + zeta / 2)); phi = np.arctan(np.tan(phit) / xi)
        f = Z / 2 * (1 - xi) / np.sin(phit); F = 2 / np.pi * np.arccos(np.exp(-f))
        x = xi / lam; Gf = F * x * np.cos(phi) * np.sin(phi)
        I1 = 4 * xi * Gf * (1 - eps * np.tan(phi)); I2 = lam * I1 / (2 * xi) * (1 + eps / np.tan(phi)) * np.sin(phi) * np.cos(phi)
        J1 = 4 * xi * Gf * (1 + eps / np.tan(phi)); J2 = J1 / 2 * (1 - eps * np.tan(phi)) * np.cos(phi) ** 2
        d = (1 - xh) / N
        return [np.sum(a) * d for a in (I1, I2, J1, J2)], phi, Gf
    zeta = 0.1
    for _ in range(60):
        (I1, I2, J1, J2), phi, Gf = integrales(zeta)
        zn = I1 / (2 * I2) - np.sqrt(max((I1 / (2 * I2)) ** 2 - Tc / I2, 1e-12))
        if abs(zn - zeta) < 1e-10: break
        zeta = zn
    (I1, I2, J1, J2), phi, Gf = integrales(zeta)
    Pc = J1 * zeta + J2 * zeta ** 2; eta = Tc / Pc
    P = Pc * 0.5 * RHO * Va ** 3 * np.pi * R ** 2 / 1000       # kW
    Wloc = Va * (1 + zeta / 2 * np.cos(phi) ** 2) / np.sin(phi)
    c = 4 * np.pi * lam * Gf * Va * R * zeta / (Cl * Z * Wloc)  # cuerda [m]
    Ae_A0 = Z * np.sum(c) * R * (1 - xh) / N / (np.pi * R ** 2)
    return dict(eta=eta, P_kW=P, zeta=zeta, Tc=Tc, Ae_A0=Ae_A0, lam=lam, tip=np.pi * D * n_rpm / 60)

def al_con_Cl(D, n, T, Va, ae_min):
    """Cl tal que Ae/A0 = ae_min (relacion de area limitada por cavitacion), Cl en [0,10; 0,60]"""
    f = lambda cl: al_diseno(D, n, T, Va, Cl=cl)["Ae_A0"] - ae_min
    try: cl = brentq(f, 0.10, 0.60)
    except ValueError: cl = 0.60 if f(0.60) > 0 else 0.10
    r = al_diseno(D, n, T, Va, Cl=cl, eps=0.012 / cl); r["Cl"] = cl; return r

def keller(T, D, h_hub, Z=5, K=0.20):
    p = PATM + RHO * G * h_hub - PV
    return (1.3 + 0.3 * Z) * T / (p * D ** 2) + K, p

# ---------------- inclinacion del eje respecto del flujo ----------------
def inclinacion(hub, brida, tau_dyn_deg=4.08):
    d = np.array(brida) - np.array(hub); L3 = np.linalg.norm(d)
    elev = np.degrees(np.arcsin(d[2] / L3)); plan = np.degrees(np.arctan2(abs(d[1]), d[0]))
    ev = np.radians(elev + tau_dyn_deg); pl = np.radians(plan)          # asiento dinamico (bow-up) suma a la elevacion del eje
    psi = np.degrees(np.arccos(np.cos(ev) * np.cos(pl)))                # angulo eje-flujo (flujo ~ paralelo a la quilla trimada)
    return elev, plan, psi, L3
PEN = 0.0025          # perdida de eta_o por grado de inclinacion eje-flujo [EST, sin fuente en fuentes/; +-50 %]
def pen(psi): return 1 - PEN * psi

if __name__ == "__main__":
    P("=== 1. Datos de punto de diseno ===")
    P(f"V {V/KN:.1f} kn = {V:.3f} m/s; w = t = {W_}; Va = {Va:.3f} m/s; R(21 kn, calma) = {R_calma/1e3:.1f} kN -> T/helice calma {T_calma/1e3:.2f} kN; servicio (+15 %) {T_serv/1e3:.2f} kN")
    P(f"P_B servicio total {PB_serv_total:.0f} kW -> entregada a cada helice {PD_ref:.0f} kW (eta_S {ETA_S}, eta_G {ETA_G}); eta_o implicito = T Va/P_D = {T_serv*Va/PD_ref/1e3:.3f}")
    KT_J2 = T_serv / (RHO * D0 ** 2 * Va ** 2); P(f"Carga K_T/J_T^2 = T/(rho D^2 Va^2) = {KT_J2:.3f} (D 0,85) -> Fig. 3 de Blount: X/D recomendado 0,4-0,6 (F17: 0,5-0,6)")
    P(f"Fn_V = v/sqrt(g V^(1/3)) = {V/np.sqrt(G*34.03**(1/3)):.2f} (<= 2,5: techo de entrada <= 15 grados)")

    P("\n=== 2. Geometria actual (A3-25/30): eje, inmersion y huelgos ===")
    zw = z_flot(HUB["x"]); zbp = zb(HUB["x"], HUB["y"])
    elev, plan, psi, L3 = inclinacion((HUB["x"], HUB["y"], HUB["z"]), BRIDA)
    P(f"Hub (x {HUB['x']}, y {HUB['y']}, z {HUB['z']}); brida ({BRIDA}). Longitud de eje {L3:.2f} m; elevacion {elev:.2f} gr; divergencia en planta {plan:.2f} gr (hub a y 1,75, brida a y 1,10)")
    P(f"Angulo eje-flujo a 21 kn (elevacion + trimado dinamico 4,08 gr, y planta): psi = {psi:.1f} gr  [el 8,5 gr de A3 es solo la elevacion respecto de la linea base]")
    P(f"Flotacion estatica en x 1,3: {zw:.3f} m (T(Lw/2) 0,985 + asiento 7,7 cm por popa); fondo del casco en (x 1,3, y 1,75): z = {zbp:.3f} m")
    top = HUB["z"] + D0 / 2
    P(f"Punta superior {top:.3f} m: cobertura estatica {zw-top:.3f} m = {(zw-top)/D0:.2f} D (con flotacion 0,98 de A3: {0.98-top:.3f} m = {(0.98-top)/D0:.2f} D); huelgo punta-casco {zbp-top:.3f} m = {100*(zbp-top)/D0:.0f} % D (orientativo 15-20 % D, F18 no verificado)")
    P(f"Calado total con helice: {zw-(HUB['z']-D0/2)-(zw-0.98):.3f} m (0,98 + {D0/2-HUB['z']:.3f})")

    P("\n=== 3. Diametro y rpm (A&L, Z = 5, T servicio, Va). Cavitacion Keller con inmersion del eje ===")
    P("  D[m]  n[rpm] tip[m/s] eta_AL  P_D[kW] Ae/A0 Keller  Ae/A0 usado  Cl   (P_D ref. 0,58: %.0f kW)" % PD_ref)
    tabla = {}
    for D in (0.75, 0.80, 0.85, 0.90, 0.95, 1.00):
        hub_z = HUB["z"] if D <= 0.85 else D / 2 - 0.169     # mantiene calado total 1,15 m si D crece (punta inferior a -0,169)
        hub_z = D / 2 - (D0 / 2 - HUB["z"])
        h = z_flot(HUB["x"]) - hub_z
        ak, p0 = keller(T_serv, D, h)
        for n in (800, 900, 1000, 1100, 1200):
            r = al_con_Cl(D, n, T_serv, Va, max(ak, 0.55)); r["ak"] = ak; r["h"] = h; r["hubz"] = hub_z
            tabla[(D, n)] = r
            P(f"  {D:4.2f}  {n:5d}  {r['tip']:6.1f}  {r['eta']:.3f}  {r['P_kW']:6.0f}   {ak:.2f}      {r['Ae_A0']:.2f}   {r['Cl']:.2f}")
    # calibracion: eta practico = eta_AL * k, con k tal que (D 0,85; 900 rpm) -> 0,60 (centro de 0,58-0,62 de proyecto)
    k = 0.60 / (tabla[(0.85, 900)]["eta"] * pen(psi))
    P(f"\nCalibracion: factor de helice real k = {k:.3f} (=0,60/(eta_AL x pen(psi) a D 0,85, 900 rpm, eje actual)); se aplica igual a todas las alternativas -> solo valen las DIFERENCIAS")
    P("  [Burrill: no calculado: sin curva tau_c-sigma en fuentes/; Keller de formula clasica]")

    P("\n=== 4. Alternativas (mismo T, Va, Z, calibracion k) ===")
    # Motor reductor angular: brida z 0,9578 en x 6,0, y 1,10. Reductor directo: el eje queda a 11,1 gr (A3-30) -> brida 0,22 m mas alta.
    Z_BR_DIR = BRIDA[2] + 0.22
    ALT = []
    def alt(nombre, D, hubz, hubx, huby, brida, tunel=None, n=900):
        elev, plan, psi, L3 = inclinacion((hubx, huby, hubz), brida)
        zw = z_flot(hubx); top = hubz + D / 2; h = zw - hubz; ak, _ = keller(T_serv, D, h)
        r = al_con_Cl(D, n, T_serv, Va, max(ak, 0.55))
        eta_p = r["eta"] * k * pen(psi)
        d = dict(nombre=nombre, D=D, hubx=hubx, huby=huby, hubz=hubz, elev=elev, plan=plan, psi=psi, cob=zw - top, cobD=(zw - top) / D, h=h, ak=ak, ae=r["Ae_A0"],
                 eta=eta_p, PD=r["P_kW"] * (r["eta"] * k * pen(psi)) ** -1 * r["eta"], Ttot=zw - (hubz - D / 2), tip=r["tip"], n=n, zb=zb(hubx, huby), tunel=tunel)
        d["PD"] = T_serv * Va / eta_p / 1e3      # kW entregados por helice para el T de servicio
        d["MCR"] = 2 * d["PD"] / (ETA_S * ETA_G) / 0.90   # kW MCR requerida (90 % MCR, regla 4.11 de A4)
        ALT.append(d); return d
    a0 = alt("A. Estado actual: eje 8,5 gr, reductor angular, sin tunel", 0.85, HUB["z"], 1.30, 1.75, BRIDA)
    a1 = alt("A'. Sin tunel, D 0,85, helice bajada a cobertura 0,5 D", 0.85, z_flot(1.3) - 1.0 * 0.85, 1.30, 1.75, BRIDA)
    a2 = alt("R. RECOMENDADA: sin tunel, D 0,90, 850 rpm, hub z 0,215 (huelgo casco 15 % D)", 0.90, 0.215, 1.30, 1.75, BRIDA, n=850)
    a2b = alt("R'. D 0,90, 850 rpm, mismo hub que hoy (0,256)", 0.90, HUB["z"], 1.30, 1.75, BRIDA, n=850)
    a3 = alt("A0d. Reductor directo (11,1 gr), D 0,85, sin tunel", 0.85, HUB["z"], 1.30, 1.75, (6.0, 1.10, Z_BR_DIR))
    # tunel parcial: la punta superior sube hasta z_techo - d ; techo = fondo + p * D_t ; hub sube
    def tunel_hub(D, p, dD=0.03, huby=1.75, hubx=1.30):
        Dt = D * (1 + 2 * dD); zt = zb(hubx, huby) + p * Dt; return zt - D * dD - D / 2, zt, Dt
    for p in (0.20, 0.30, 0.40):
        hz, zt, Dt = tunel_hub(0.85, p)
        alt(f"T{int(p*100)}. Tunel {int(p*100)} % (techo z {zt:.2f}), D 0,85, d/D 3 %, reductor angular", 0.85, hz, 1.30, 1.75, BRIDA, tunel=dict(p=p, zt=zt, Dt=Dt, d=0.03 * 0.85))
    # tunel en cota actual: la helice no sube (mismo hub); solo carena; p minimo
    hz, zt, Dt = tunel_hub(0.95, 0.20)
    alt("T20-D95. Tunel 20 %, D 0,95 (n 850) a mismo calado ~1,05", 0.95, hz, 1.30, 1.75, BRIDA, tunel=dict(p=0.20, zt=zt, Dt=Dt, d=0.03 * 0.95), n=850)
    hz, zt, Dt = tunel_hub(0.85, 0.30)
    alt("T30d. Tunel 30 %, D 0,85, reductor DIRECTO", 0.85, hz, 1.30, 1.75, (6.0, 1.10, Z_BR_DIR), tunel=dict(p=0.30, zt=zt, Dt=Dt, d=0.03 * 0.85))
    hz, zt, Dt = tunel_hub(0.85, 0.20)
    alt("T20d. Tunel 20 %, D 0,85, reductor DIRECTO", 0.85, hz, 1.30, 1.75, (6.0, 1.10, Z_BR_DIR), tunel=dict(p=0.20, zt=zt, Dt=Dt, d=0.03 * 0.85))
    P("  alternativa | D | hub z | elev | planta | psi | cobertura m (D) | zt-techo | huelgo punta-fondo | Ae/A0 Keller | eta_o | P_D kW | MCR req kW | calado total")
    for d in ALT:
        hv = (d["zb"] - (d["hubz"] + d["D"] / 2)) if d["tunel"] is None else d["tunel"]["d"]
        P(f"  {d['nombre']:62s} {d['D']:.2f} {d['hubz']:.3f} {d['elev']:5.1f} {d['plan']:5.1f} {d['psi']:5.1f}  {d['cob']:+.3f} ({d['cobD']:+.2f}D)  hv {hv:.3f} ({100*hv/d['D']:.0f}%D)  {d['ak']:.2f}  {d['eta']:.3f}  {d['PD']:.0f}  {d['MCR']:.0f}  {d['Ttot']:.3f}")
    json.dump([{k_: (v if not isinstance(v, np.floating) else float(v)) for k_, v in d.items()} for d in ALT], open(os.path.join(OUT, "alternativas.json"), "w"), indent=1, default=float)

    P("\n=== 5. Geometria del tunel T20 / T30 (Blount F17) y costos de flotabilidad/sustentacion ===")
    def seg(R, hh):   # area del segmento circular de altura hh (hh<=2R)
        return R ** 2 * np.arccos((R - hh) / R) - (R - hh) * np.sqrt(2 * R * hh - hh ** 2)
    for p, D in ((0.20, 0.85), (0.30, 0.85)):
        hz, zt, Dt = tunel_hub(D, p); Rt = Dt / 2; hh = p * Dt
        X = 0.55 * D; alpha = 12.0                                  # X/D 0,55 (F17); techo de entrada 12 gr (<= 15 gr)
        Lin = hh / np.tan(np.radians(alpha))                        # rampa de entrada medida en x (aprox.; a lo largo de la buttock)
        x_full = HUB["x"] + X                                       # donde empieza la seccion completa (X desde el plano de la helice)
        x_ini = x_full + Lin                                        # inicio del tunel (techo abandona el fondo)
        A_full = seg(Rt, hh); A_cap = seg(Rt, hh)
        L_full = x_full - 0.0; vol = 2 * (A_full * L_full + 0.5 * A_full * Lin) * min(1, (z_flot(1.3) - zb(1.3, 1.75)) / hh)   # dos tuneles (m3), solo lo que queda bajo la flotacion
        ancho = 2 * np.sqrt(2 * Rt * hh - hh ** 2) if hh < Rt else Dt # cuerda a nivel del fondo (m)
        area_planta = 2 * (ancho * L_full + 0.5 * ancho * Lin)
        zw = z_flot(HUB["x"]); sobre = max(0.0, zt - zw)
        P(f"  T{int(p*100)}: D {D}, d {0.03*D*1000:.0f} mm (3 % D), D_tunel {Dt:.3f} m (ancho = diametro, circular), techo en z {zt:.3f} m (fondo {zb(1.3,1.75):.3f}); hub z {hz:.3f} ({hz-D/2:+.3f} punta inf.); techo {sobre*100:.0f} cm {'SOBRE' if sobre>0 else 'bajo'} la flotacion estatica ({zw:.3f})")
        P(f"       posicion: X = {X:.2f} m (0,55 D) -> seccion completa desde x = {x_full:.2f} m hasta el espejo (x 0, rake 4 gr); rampa de entrada {Lin:.2f} m a {alpha:.0f} gr -> inicio en x = {x_ini:.2f} m; centro y = +-1,75 m; ancho {Dt:.2f} m, cuerda a fondo {ancho:.2f} m; area en planta {area_planta:.1f} m2 (dos tuneles)")
        P(f"       volumen quitado al casco (dos tuneles, segmento sobre el fondo; solo cuenta lo que esta bajo la flotacion en reposo: {min(1,(zw-zb(1.3,1.75))/hh):.0%} del alto) = {vol:.2f} m3 = {vol*1.025:.2f} t (hasta {100*vol*1.025/35.8:.1f} % de Delta)")
    P("  Efecto en resistencia (estimacion primer orden, F17 no da un numero): se quita area de fondo de popa; perdida de sustentacion dinamica ~ proporcional al area en planta / area mojada (84,7 m2), ponderada 0,5 por la menor presion cerca del espejo [EST]")
    import sys; sys.path.insert(0, os.path.join(H, "..")); import potencia
    from params import OPCION_B_21M
    from dataclasses import replace
    d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=9.9, eta_G=0.97)
    base = potencia.savitsky_acotado(d0, 35.80, 8.189, 1.821)
    P(f"  Savitsky base (A4-28): R {base['R_tot_kN']:.2f} kN, tau {base['tau']:.2f} gr")
    for p, D in ((0.20, 0.85), (0.30, 0.85)):
        hz, zt, Dt = tunel_hub(D, p); hh = p * Dt; Rt = Dt / 2
        ancho = 2 * np.sqrt(2 * Rt * hh - hh ** 2); Lin = hh / np.tan(np.radians(12)); x_full = HUB["x"] + 0.55 * D
        A_pl = 2 * ancho * (x_full + 0.5 * Lin); f = 0.5 * A_pl / 84.7
        dW = 35.80 * f; LCGe = (35.80 * 8.189 + dW * 1.4) / (35.80 + dW)
        s = potencia.savitsky_acotado(d0, 35.80 + dW, LCGe, 1.821)
        P(f"  T{int(p*100)}: sustentacion perdida {100*f:.1f} % (= {dW:.2f} t equivalentes en x 1,4): R {s['R_tot_kN']:.2f} kN ({100*(s['R_tot_kN']/base['R_tot_kN']-1):+.1f} %), tau {s['tau']:.2f} gr [EST]")
    P("\n=== 5b. Efecto en LCB / asiento del volumen quitado por el tunel (Delta 35,80 t, LCB 8,385 m, MTC 0,907 t m/cm, A3/A7) ===")
    for p in (0.20, 0.30):
        hz, zt, Dt = tunel_hub(0.85, p); hh = p * Dt; Rt = Dt / 2; Lin = hh / np.tan(np.radians(12)); xf = HUB["x"] + 0.55 * 0.85
        vol = 2 * seg(Rt, hh) * (xf + 0.5 * Lin) * min(1, (z_flot(1.3) - zb(1.3, 1.75)) / hh); xc = (xf + 0.5 * Lin) / 2.2
        V0 = 34.03; lcb = (V0 * 8.385 - vol * xc) / (V0 - vol)
        P(f"  T{int(p*100)}: vol {vol:.2f} m3 en x ~{xc:.1f} m -> LCB {lcb:.3f} m (+{lcb-8.385:.3f}); LCG-LCB plena carga {8.189-lcb:+.3f} m = {100*(8.189-lcb)/19.5:+.2f} % Lw (hoy -0,98 %, limite A3 +-1 %); asiento extra por popa {35.8*(lcb-8.385)/0.907:.1f} cm (hoy 7,7 cm)")
    P("\n=== 6. Huelgos y calado de la alternativa R (recomendada) y del tunel T20 (reserva) ===")
    for d in (a0, a2):
        zw = z_flot(d["hubx"])
        P(f"  {d['nombre'][:60]}: calado navegacional en la helice = flotacion local {zw:.3f} - punta inf. {d['hubz']-d['D']/2:+.3f} = {zw-(d['hubz']-d['D']/2):.3f} m; punta-casco {d['zb']-(d['hubz']+d['D']/2):.3f} m = {100*(d['zb']-(d['hubz']+d['D']/2))/d['D']:.0f} % D; cobertura {d['cob']:.3f} m = {d['cobD']:.2f} D")
    D = a2["D"]; sep = 2 * HUB["y"] - D; ycasco = 2.60
    P(f"  Separacion entre helices (punta-punta) {sep:.2f} m = {sep/D:.1f} D; punta exterior a pantoque (y_pantoque ~{ycasco} m en x 1,3): {ycasco-(HUB['y']+D/2):.2f} m = {100*(ycasco-HUB['y']-D/2)/D:.0f} % D; plano de helice a eje de mecha del timon (x 0,4): {HUB['x']-0.4:.2f} m = {(HUB['x']-0.4)/D:.2f} D; plano de helice al espejo {HUB['x']:.2f} m")
    P(f"  Punta inferior {a2['hubz']-D/2:+.3f} m respecto de la linea base (la quilla local en x 1,3 esta en z {zb(1.3,0.0):.2f} m: la punta queda {zb(1.3,0.0)-(a2['hubz']-D/2):.2f} m bajo la quilla local -> skeg/proteccion; la 'distancia minima a linea base 50-100 mm' de F18 es de buque mercante y no aplica a helice protegida)")
    open(os.path.join(OUT, "helice_tunel.txt"), "w", encoding="utf-8").write("\n".join(L))
