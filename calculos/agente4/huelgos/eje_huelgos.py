"""A4-40..A4-43: huelgos de Gerr (F19), inclinacion del eje (def. y reduccion) y tunel/pocket (F24, F25) con geometria real del casco.
Reproducir: cd calculos/agente4/huelgos && python3 -I eje_huelgos.py  -> salida/eje_huelgos.txt
Ejes: x desde espejo (+proa), y + estribor, z desde linea base. SI. Casco: calculos/agente3/casco.py (mismo criterio que c04_eje_psi.py de A3).
[EST] = supuesto de A4 sin fuente."""
import os, sys, math, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "agente3"))
import casco as C
c = C.Casco(); zk = lambda x: float(c.zk(x)); zc = lambda x: float(c.zc(x)); hc = lambda x: float(c.hc(x)); zd = lambda x: float(c.zd(x))
def zh(x, y): return zk(x) + (zc(x) - zk(x)) * min(abs(y), hc(x)) / hc(x)         # fondo en V (z) en (x,y)
def hy(x, z, t=0.03):                                                              # semimanga interior a cota z
    (_, k), (h1, z1), (h2, z2), _ = c.seccion(x)
    if z <= k: return 0.0
    y = h1 * (z - k) / (z1 - k) if z <= z1 else (h1 + (h2 - h1) * (z - z1) / (z2 - z1) if z <= z2 else h2)
    return max(0.0, y - t)
L = []
def P(s=""): print(s); L.append(s)
AG = json.load(open(os.path.join(H, "..", "..", "agente3", "salida_c04", "arreglo_general.json")))
M = AG["sala_maquinas"]["motores"][0]; HUB = np.array(M["eje"]["helice"]); BR = np.array(M["eje"]["brida"])
D = M["eje"]["diam_helice"]; R = D / 2; XSTRUT = AG["sala_maquinas"]["eje"]["soporte_popa_x"]; XMECHA = AG["sala_maquinas"]["timones"]["x_mecha"]
TAU, ASIENTO_DEG = 4.10, math.degrees(math.atan(0.079 / 19.5))     # trimado dinamico 21 kn (A4-36); asiento estatico 7,9 cm por popa (A4-38) -> linea base sube a proa
ZFL = 1.018                                                          # flotacion estatica en x 1,3 (A4-31)
def angulos(hub, br, tau=TAU):
    d = np.array(br) - np.array(hub); L3 = np.linalg.norm(d)
    el3 = math.degrees(math.asin(d[2] / L3))                         # angulo de la recta del eje con el plano horizontal (3D)
    elxz = math.degrees(math.atan2(d[2], d[0]))                      # proyeccion en el plano vertical longitudinal (x-z)
    pl = math.degrees(math.atan2(abs(d[1]), d[0]))                   # divergencia en planta
    psi = math.degrees(math.acos(math.cos(math.radians(el3 + tau)) * math.cos(math.radians(pl))))
    return el3, elxz, pl, psi, L3
_MALLA = []
def _malla():
    if not _MALLA:
        xs = np.arange(0.0, 2.6, 0.025); ys = np.arange(0.8, 2.62, 0.025)
        _MALLA.append(np.array([(x, y, zh(x, y)) for x in xs for y in ys]))
    return _MALLA[0]
def tip_hull(hub, br, Dp=D):
    """distancia minima 3D de la circunferencia de puntas al fondo del casco (malla de 2 cm) y huelgo vertical sobre la punta superior"""
    d = np.array(br) - np.array(hub); d /= np.linalg.norm(d); u = np.array([0, 0, 1.0]) - d[2] * d; u /= np.linalg.norm(u); v = np.cross(d, u)
    th = np.linspace(0, 2 * np.pi, 361); pts = np.array(hub)[None] + (Dp / 2) * (np.cos(th)[:, None] * u[None] + np.sin(th)[:, None] * v[None])
    S = _malla(); S = S * np.array([1, np.sign(hub[1]) if hub[1] != 0 else 1, 1])
    dm = np.array([np.min(np.linalg.norm(S - p, axis=1)) for p in pts[::6]])           # circunferencia cada 6 gr; malla 2,5 cm
    pts = pts[::6]
    return dm.min(), zh(hub[0], hub[1]) - (hub[2] + Dp / 2), pts[np.argmin(dm)]
P("=== 1. HUELGOS DE GERR (F19, figura leida) con la geometria actual v7 ===")
P(f"D {D} m; hub {HUB.round(3).tolist()}; brida {BR.round(3).tolist()}; soporte x {XSTRUT}; mecha timon x {XMECHA}; flotacion estatica x 1,3: {ZFL} m")
el3, elxz, pl, psi, L3 = angulos(HUB, BR)
dm, dv, pm = tip_hull(HUB, BR)
P(f"Fondo del casco bajo el hub (x 1,3; y 1,75): z = {zh(1.3,1.75):.3f} m; pendiente del fondo en x: {(zh(2.3,1.75)-zh(0.3,1.75))/2.0:+.3f} (sube hacia popa)")
res = []
res.append(("Punta-casco (0,15-0,20 D)", 0.15 * D, 0.20 * D, dm, f"min 3D circulo de puntas-fondo {dm:.3f} m (vertical {dv:.3f}); en x {pm[0]:.2f}, z {pm[2]:.2f}"))
# timon: cuerda c y compensacion 25 % [EST]; borde de ataque a x_mecha + 0,25 c; pala hace +-0,07 m axial (hub + palas) [EST]
for cc in (0.5, 0.7):
    xle = XMECHA + 0.25 * cc; gap = (HUB[0] - R * math.sin(math.radians(el3))) - xle
    res.append((f"Punta-timon, cuerda {cc} m [EST]", 0.15 * D, None, gap, f"borde de ataque x {xle:.2f}; punta superior mas a popa x {HUB[0]-R*math.sin(math.radians(el3)):.2f}; gap {gap:.3f} m = {gap/D:.2f} D"))
sep = 2 * HUB[1] - D; res.append(("Entre helices (punta-punta) 0,5 D", 0.5 * D, None, sep, f"ejes y +-{HUB[1]} -> {sep:.2f} m = {sep/D:.2f} D"))
gs = (XSTRUT - 0.075) - (HUB[0] + 0.07); res.append(("Helice-soporte/skeg 0,3 D (axial, cara de proa de la pala a cara de popa del soporte; espesor 0,15 m [EST])", 0.3 * D, None, gs, f"{gs:.3f} m = {gs/D:.2f} D"))
gq = HUB[1] - R; res.append(("Punta interior-crujia (quilla/skeg central) 0,3 D", 0.3 * D, None, gq, f"{gq:.2f} m = {gq/D:.2f} D"))
P("%-72s %7s %7s %8s  %s" % ("huelgo", "min m", "max m", "real m", "detalle"))
for n, mn, mx, rv, det in res: P("%-72s %7.3f %7s %8.3f  %s -> %s" % (n, mn, ("%.3f" % mx) if mx else "-", rv, det, "CUMPLE" if rv >= mn - 1e-9 else "NO CUMPLE") + ("" if (mx is None or rv >= mx) else " (en el minimo, < 0,20 D)"))
P(f"Sobresalida de la punta inferior bajo la quilla local: tip z {HUB[2]-R:.3f} vs quilla zk(1,3) {zk(1.3):.3f} -> {zk(1.3)-(HUB[2]-R):.3f} m: exige skeg/soporte de proteccion (no hay huelgo de Gerr, pero es requisito de varada)")

P("\n=== 2a. DEFINICION y valores de la inclinacion del eje ===")
P("epsilon = angulo entre la recta del eje (hub -> brida) y el plano horizontal, medido en el plano vertical longitudinal (+ = el eje sube hacia proa/motor). Estatica, sobre la linea base.")
P(f"  epsilon 3D (asin(dz/L)) = {el3:.2f} gr; proyeccion x-z (atan(dz/dx)) = {elxz:.2f} gr (diferencia {elxz-el3:+.2f}: irrelevante); L eje = {L3:.2f} m, dz {BR[2]-HUB[2]:.3f}, dx {BR[0]-HUB[0]:.2f}")
P(f"  Respecto de la horizontal con el barco a flote en reposo (asiento 7,9 cm por popa = {ASIENTO_DEG:.2f} gr, la linea base sube a proa): {el3+ASIENTO_DEG:.2f} gr")
P(f"  Navegando a 21 kn (trimado {TAU} gr bow-up): epsilon_din = {el3+TAU:.2f} gr respecto de la horizontal real/flujo")
P(f"  Divergencia en planta {pl:.2f} gr (brida y 1,10 -> hub y 1,75). Angulo eje-flujo psi (arccos(cos(eps+tau)cos(plan))) = {psi:.2f} gr  [magnitud DISTINTA: incluye trimado y planta]")
P("  Limite 15 gr de Gerr (F19: dicho por la alumna, NO verificado en la captura): se interpreta como epsilon estatico. Margen: 15 - %.1f = %.1f gr. Si se aplicara a psi o a epsilon_din, los valores serian %.1f y %.1f gr." % (el3, 15 - el3, psi, el3 + TAU))

P("\n=== 2b. REDUCCION de epsilon sin tunel (modelo de A3: carter apoyado a 0,05 m del fondo, cigueñal 0,55 sobre el carter, reductor angular con descenso 'drop') ===")
SW, SH, LM, WM, HM = 0.60, 0.55, 2.5, 1.10, 1.45; MASA_MOT, W_PL = 2.958, 36.08; LCB_MARGEN_M = 0.01 * 19.5
def conf(xf, yf=1.10, drop=0.22, hubz=HUB[2], yp=1.75, hx=1.30, tilt=0.0):
    xm = np.linspace(xf, xf + LM, 30)
    zcar = max(zh(x, yf + SW / 2) + 0.05 - (x - xf) * math.tan(math.radians(tilt)) for x in xm)    # tilt>0: popa baja (eje del motor bajando hacia popa)
    zfl = zcar + SH - drop; hub = (hx, yp, hubz); br = (xf, yf, zfl)
    e3, exz, p, ps, L3 = angulos(hub, br); dm_, dv_, _ = tip_hull(hub, br) if False else (None, zh(hx, yp) - (hubz + R), None)
    hold = min(hy(x, zcar + 0.40) for x in xm) - (yf + WM / 2)
    lib = min(zd(x) for x in xm) - 0.09 - (zcar + HM)
    dLCG = MASA_MOT * (xf - 6.0) / W_PL
    return dict(xf=xf, drop=drop, hubz=hubz, zcar=zcar, zfl=zfl, eps=e3, plan=p, psi=ps, L3=L3, hold=hold, lib=lib, dLCG=dLCG, cover=ZFL - (hubz + R), tipcas=dv_, Tnav=ZFL - (hubz - R))
b = conf(6.0)
P(f"Base (v7): eps {b['eps']:.2f}, plan {b['plan']:.1f}, psi {b['psi']:.1f}, zcar {b['zcar']:.3f}, hold {b['hold']:.3f}, lib tapa-cubierta {b['lib']:.3f}")
P("  sensibilidades de epsilon: d(eps)/d(z_hub) = %+.2f gr por +0,10 m de hub mas bajo (cobertura); d(eps)/d(drop) = %+.2f gr por +0,10 m de descenso; d(eps)/d(xf) = %+.2f gr por +1 m de motor a proa" % (
    (conf(6.0, hubz=HUB[2] - 0.10)['eps'] - b['eps']), (conf(6.0, drop=0.32)['eps'] - b['eps']), (conf(7.0)['eps'] - b['eps'])))
P("\n%-46s %5s %5s %6s | %5s %5s %5s | %6s %6s %6s %7s | %s" % ("opcion", "xf", "drop", "hub z", "eps", "plan", "psi", "hold", "libTap", "dLCG m", "LCG-LCB%", "cobertura m (D) / Tnav / tip-casco"))
OPC = [("V7 actual", 6.0, 0.22, HUB[2]), ("drop 0,30", 6.0, 0.30, HUB[2]), ("drop 0,38 (eps~7)", 6.0, 0.38, HUB[2]), ("drop 0,47 (eps~6)", 6.0, 0.47, HUB[2]),
       ("motores 0,5 m a proa", 6.5, 0.22, HUB[2]), ("motores 1,0 m a proa (x 7,0)", 7.0, 0.22, HUB[2]), ("x 7,0 + drop 0,30", 7.0, 0.30, HUB[2]),
       ("x 6,5 + drop 0,30", 6.5, 0.30, HUB[2]), ("x 6,5 + drop 0,30 + hub 0,5 D de cobertura", 6.5, 0.30, ZFL - 0.5 * D - R), ("x 7,0 + drop 0,30 + hub 0,5 D de cobertura", 7.0, 0.30, ZFL - 0.5 * D - R),
       ("x 7,0 + drop 0,30 + hub tip-casco 0,20 D", 7.0, 0.30, zh(1.3, 1.75) - 0.20 * D - R), ("hub 0,5 D de cob., motor v7, drop 0,22", 6.0, 0.22, ZFL - 0.5 * D - R),
       ("motores a popa 0,3 m (x 5,7)", 5.7, 0.22, HUB[2])]
RES = {}
for n, xf, dr, hz in OPC:
    o = conf(xf, drop=dr, hubz=hz); RES[n] = o
    lcg = (-0.194 + o["dLCG"]) / 19.5 * 100
    dmn, _, _ = tip_hull((1.30, 1.75, hz), (xf, 1.10, o["zfl"]))
    P("%-46s %5.1f %5.2f %6.3f | %5.1f %5.1f %5.1f | %6.3f %6.3f %+6.3f %+7.2f | %.3f (%.2f D) / %.3f / %.3f m (%.2f D) 3D" % (n, xf, dr, hz, o["eps"], o["plan"], o["psi"], o["hold"], o["lib"], o["dLCG"], lcg, o["cover"], o["cover"] / D, o["Tnav"], dmn, dmn / D))
P("hold = semimanga interior - (yf + 0,55) a z carter+0,40 (>=0 cabe); libTap = cubierta - viga 0,09 - tapa motor; LCG-LCB base -0,194 m (-1,00 % Lw), limite A3 +-1 %; dLCG por masa de motores 2,958 t (A3-48 mismo criterio). Limites de espacio: BH2 x 5,5 (motor desde 6,0), BH3 x 10,0 (motor hasta 8,5 -> 9,5 con 0,5 m de acceso).")
P("Descenso requerido para epsilon objetivo con motor en xf (hub actual): drop = zcar + 0,55 - hub_z - L sin(eps)")
for xf in (6.0, 6.5, 7.0):
    o = conf(xf, drop=0.0)
    for eo in (7.0, 6.0):
        # iterar L
        dr = 0.22
        for _ in range(20):
            Lx = math.hypot(math.hypot(xf - HUB[0], 1.10 - 1.75), 0)  # 3D incluye dz: resolver por biseccion
            lo, hi = 0.0, 1.0
            for _ in range(60):
                mid = (lo + hi) / 2
                if conf(xf, drop=mid)["eps"] > eo: lo = mid
                else: hi = mid
            dr = mid
        P(f"  xf {xf:.1f}: eps {eo:.0f} gr exige descenso total {dr:.2f} m (A3 usa 0,22; la tabla de reductores angulares NO esta en fuentes/ -> pedido a A2)")

P("\n=== 2c. Paquetes: hub resuelto para huelgo punta-casco 3D de Gerr (0,15 D = 0,135 m o 0,20 D = 0,18 m), motor a proa y descenso ===")
def hub_para(xf, drop, objetivo):
    lo, hi = -0.10, 0.40                                  # z hub: mas bajo = mas huelgo
    for _ in range(25):
        mid = (lo + hi) / 2; o = conf(xf, drop=drop, hubz=mid); dmn, _, _ = tip_hull((1.30, 1.75, mid), (xf, 1.10, o["zfl"]))
        if dmn > objetivo: lo = mid
        else: hi = mid
    return (lo + hi) / 2
P("%-52s %6s %6s %5s %5s %5s | %6s %7s %7s %6s %7s" % ("paquete", "xf", "drop", "hub z", "eps", "psi", "cob D", "Tnav m", "3D m", "dLCG", "LCG-LCB%"))
PAQ = [("P0 v7 tal cual (3D 0,122 m = 0,14 D)", 6.0, 0.22, None), ("P1 v7, hub para 0,15 D (Gerr minimo)", 6.0, 0.22, 0.15), ("P2 v7, hub para 0,20 D", 6.0, 0.22, 0.20),
       ("P3 xf 6,5, drop 0,30, 0,15 D", 6.5, 0.30, 0.15), ("P4 xf 6,5, drop 0,30, 0,20 D", 6.5, 0.30, 0.20), ("P5 xf 7,0, drop 0,22, 0,15 D", 7.0, 0.22, 0.15), ("P6 xf 7,0, drop 0,30, 0,15 D", 7.0, 0.30, 0.15),
       ("P7 xf 7,0, drop 0,30, 0,20 D", 7.0, 0.30, 0.20), ("P8 xf 7,0, drop 0,30, cobertura 0,5 D", 7.0, 0.30, "cob")]
for n, xf, dr, g in PAQ:
    hz = HUB[2] if g is None else (ZFL - 0.5 * D - R if g == "cob" else hub_para(xf, dr, g * D))
    o = conf(xf, drop=dr, hubz=hz); dmn, _, _ = tip_hull((1.30, 1.75, hz), (xf, 1.10, o["zfl"]))
    P("%-52s %6.1f %6.2f %5.3f %5.1f %5.1f | %6.2f %7.3f %7.3f %+6.3f %+7.2f" % (n, xf, dr, hz, o["eps"], o["psi"], o["cover"] / D, o["Tnav"], dmn, o["dLCG"], (-0.194 + o["dLCG"]) / 19.5 * 100))
P("Asiento estimado por LCG (lineal, [EST]): 7,9 cm por popa con LCG-LCB -0,194 m -> con +0,082 m: %.1f cm por popa (requiere rehacer cierre v7/Savitsky)." % (7.9 * (1 - 0.082 / 0.194)))
P("\n=== 3. TUNEL / POCKET con Borda (F24), Ellis (F25) y Gerr (F19) ===")
P("Datos publicados (leidos de los PDF en contexto/material_ana/formas_tunel):")
P("  Ellis y Alder 1977 (p.13 del informe): a Fn_V 4,0 el tunel 100 % D con helice 5,25 in requiere +43 % de potencia vs casco sin tunel (conclusion: ~+40 %); resistencia coef. +50 % (desnudo) / +32 % (con apendices); 65 % requiere mas potencia que 40 %; calado total mejor con tunel (hasta 65 %).")
P("  Borda 1982: tunel 40 % D: mejor caso (helice a proa, huelgo 0 %, sin sideplates) potencia 121 % del casco sin tunel (+21 %) a Fn_V 3,0; con sideplates +13 a +24 % adicional; ejes 12 gr sin tunel / 5 gr con tunel; huelgo 7,1 % D vs 0 %: efecto minimo en potencia; vibracion con 0 %.")
P("  Gerr (F19): punta-casco 0,15-0,20 D. Nuestro casco ya cumple ese huelgo SIN tunel: el fondo bajo el hub esta a z %.3f (tip z %.3f). Un tunel/pocket solo puede ELEVAR la helice (el techo reemplaza al fondo): empeora cobertura." % (zh(1.3, 1.75), HUB[2] + R))
P("  Gerr 0,15 D de huelgo punta-techo exigiria D_tunel = D (1+2 x 0,15) = %.2f m (vs d/D 3 %% de Blount, F17, y 7,1 %% de Borda): tunel de %.2f m de ancho, +%.0f %% de volumen quitado que A4-31 (d/D 3 %%)." % (D * 1.3, D * 1.3, (1.3 ** 2 - 1.06 ** 2) / 1.06 ** 2 * 100))
P("Cobertura estatica y psi (A4-31 recalculado con D 0,90 y eps 3D):")
P("%-44s %7s %7s %6s %6s %14s" % ("variante", "hub z", "elev", "psi", "cobM", "cobertura (D)"))
V = [("Abierta v7 (sin tunel)", HUB[2], 0.22)]
for pD in (0.10, 0.20):
    V.append((f"Pocket {int(pD*100)} % D (techo sobre el fondo, d/D 3 %)", zh(1.3, 1.75) + pD * D - 0.03 * D - R, 0.22))
V.append(("Tunel 40 % D (Borda), eje 5 gr (A4-31 T40)", zh(1.3, 1.75) + 0.40 * D * 1.06 - 0.03 * D - R, 0.22))
for n, hz, dr in V:
    o = conf(6.0, drop=dr, hubz=hz); P("%-44s %7.3f %6.1f %6.1f %6.3f %8.2f D" % (n, hz, o["eps"], o["psi"], o["cover"], o["cover"] / D))
P("Conclusion numerica: cada 0,10 m que sube la helice cuesta 0,11 D de cobertura y baja psi ~1,2 gr (eta_o +0,3 % [EST 0,25 %/gr]); el tunel 40 % deja la helice sobre la flotacion estatica (cobertura < 0).")
os.makedirs(os.path.join(H, "salida"), exist_ok=True)
open(os.path.join(H, "salida", "eje_huelgos.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
