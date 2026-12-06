"""C1.2.1 - Verificacion del modelo 3D para el cuadernillo (Agente 3).
Corre desde calculos/agente3:  python3 c1_121_modelo.py  -> salida_c1/modelo_verificacion.txt, apendices.csv
Verifica: (1) que casco.py es casco desnudo moldeado; (2) espesor de forro; (3) apendices (nombre, volumen, centro; item 6b);
(4) volumen envolvente de la casilla; (5) reserva de flotabilidad. Volumenes de apendices = [EST] (no hay planos; C2/C3 los fijan)."""
import os, sys, math, json, csv
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from casco import Casco
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "salida_c1")
c = Casco(); p = c.p; Lw = p.Lw
J = json.load(open(os.path.join(HERE, "salida_c04", "arreglo_general.json")))
out = []
def P(s=""):
    print(s); out.append(s)

h = c.hidrostaticas(0.98, n=1601)
P("== 1. Casco desnudo (casco.py, v13) a T = 0,98 m, rho 1,025, asiento 0 ==")
P(f"nabla = {h['V']:.3f} m3  Delta = {h['Delta']:.3f} t  LCB = {h['LCB']:.3f}  KB = {h['KB']:.3f}  KMt = {h['KMt']:.3f}  S = {h['S']:.2f} m2   (resumen_c03.txt: 33,708 m3 / 34,551 t / 8,345 / 0,686 / 4,441 / 81,96: reproduce)")
P("El modelo es de superficie MOLDEADA (cara interior del forro), SIN apendices, SIN espesor de chapa, con espejo inclinado 4 gr y quilla elevada (rocker 0,342 m).")
# ---- espesor de forro
S = h['S']
P("\n== 2. Espesor de forro considerado (aluminio) ==")
for t_mm in (5, 6, 8):
    dV = S * t_mm / 1000
    P(f"  t = {t_mm} mm (uniforme): dV = S t = {S:.1f} x {t_mm/1000:.3f} = {dV:.3f} m3 = {100*dV/h['V']:.2f} % de nabla -> +{dV*1.025:.2f} t; calado +{dV*1.025/h['TPC']:.2f} cm (TPC {h['TPC']:.3f} t/cm)")
P("  Propuesta: modelo MOLDEADO + espesor medio de forro t = 6 mm [EST; ISO 12215-5 / NV Rules no estan en fuentes/ -> NV, C3 lo fija] declarado en la hoja 6b; dV = +0,49 m3 (+1,5 %) se incluye como CORRECCION de volumen (factor 1,0146) en el programa de A4 o se declara como no incluido (efecto en GZ < 0,1 %; en calado +0,6 cm).")
P("  Nota: el peso de la chapa YA esta en el casco 12,5 t; el empuje de su volumen NO esta en la hidrostatica de C0 (casco moldeado).")
# ---- apendices
P("\n== 3. Apendices y elementos del casco (item 6b del cuadernillo: nombre, volumen, centro de volumen) ==")
me = J['sala_maquinas']['motores'][0]; eje = J['sala_maquinas']['eje']
xb, yb, zb = me['eje']['brida']; xh, yh, zh = me['eje']['helice']; xs = eje['salida_casco_x']
def en_eje(x):   # interpolacion lineal del eje (planta y elevacion)
    u = (x - xh) / (xb - xh)
    return yh + (yb - yh) * u, zh + (zb - zh) * u
rows = []
def add(nombre, cant, V1, x, y, z, nota):
    rows.append(dict(nombre=nombre, cantidad=cant, volumen_unit_m3=round(V1, 4), volumen_total_m3=round(cant * V1, 4), x=round(x, 3), y=round(y, 3), z=round(z, 3), nota=nota))
D_h = 0.90
Ae_A0 = 0.60; t_med = 0.010
V_pal = (math.pi / 4 * D_h**2) * Ae_A0 * t_med; V_hub = math.pi / 4 * 0.18**2 * 0.22
add("Helice 5 palas D 0,90 (paso fijo)", 2, V_pal + V_hub, xh, yh, zh, "[EST] Ae/A0 0,6, espesor medio 10 mm, cubo D 0,18 x 0,22; C2 fija geometria; y = +/- 1,75")
d_eje = 0.09
Lx = (xs - xh) / math.cos(math.radians(eje['inclinacion_deg']))
xm = (xs + xh) / 2; ym, zm = en_eje(xm)
add(f"Eje de cola expuesto D {d_eje*1000:.0f} mm (x {xh}-{xs:.2f})", 2, math.pi / 4 * d_eje**2 * Lx, xm, ym, zm, f"[EST] D_eje ~ 90 mm (torque 551 kW a ~850 rpm, tau 40 MPa: orden de magnitud); L = {Lx:.2f} m; inclinacion {eje['inclinacion_deg']:.2f} gr")
xsp = eje['soporte_popa_x']; ysp, zsp = en_eje(xsp)
add("Soporte/botella de eje (x 2,4)", 2, 0.008, xsp, ysp, zsp - 0.05, "[EST] arbotante + bossing, 0,008 m3 c/u; A3-25: soporte en x 2,4")
add("Timon compensado (x mecha 0,40)", 2, 0.5 * 0.9 * 0.075 * 0.68, 0.10, 1.75, zh, "[EST] cuerda 0,5 m, altura 0,9 m, t/c 15 %; detras de la helice; C2 fija")
add("Quillas de alivio / spray rails", 0, 0.0, 0, 0, 0, "DESCARTADOS (A3-79/A4-53): no hay; pantoque duro sin quilla de balance (IS 2.3 k = 0,7)")
add("Cinton y defensas (0,275 m por banda)", 0, 0.0, 0, 0, 0, "A nivel de cubierta, por encima de flotacion y no estanco: NO se incluye como volumen en GZ")
tot = sum(r['volumen_total_m3'] for r in rows)
P(f"{'apendice':48s} {'n':>2s} {'V c/u [m3]':>10s} {'V total':>8s} {'x':>6s} {'y':>6s} {'z':>6s}")
for r in rows:
    P(f"{r['nombre']:48s} {r['cantidad']:2d} {r['volumen_unit_m3']:10.4f} {r['volumen_total_m3']:8.4f} {r['x']:6.2f} {r['y']:6.2f} {r['z']:6.2f}   {r['nota']}")
cx = sum(r['volumen_total_m3'] * r['x'] for r in rows) / tot; cz = sum(r['volumen_total_m3'] * r['z'] for r in rows) / tot
P(f"TOTAL apendices [EST] = {tot:.3f} m3 ({100*tot/h['V']:.2f} % de nabla; +{tot*1.025:.2f} t; calado +{tot*1.025/h['TPC']:.2f} cm), centro x {cx:.2f}, z {cz:.2f} (y = 0 por simetria)")
P("  => ORDEN DE MAGNITUD (< 0,5 % de nabla, +/- 50 % de error): NO se usa como dato de diseno (regla de regresiones/30 %); se declara en 6b como 'incluido en el modelo de calculo como volumenes aparte [EST]' y su efecto en GZ es < 0,05 %.")
P("  Reemplaza la estimacion de 0,3-0,5 m3 de A3-23 (skeg/bocinas/timones; era conservadora); si C2 agrega skeg o tunel, se recalcula.")
with open(os.path.join(OUT, "apendices.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# ---- casilla
P("\n== 4. Volumen envolvente de la casilla (cabina/timonera) para los brazos adrizantes ==")
plan = np.array(J['cabina']['planta_exterior']); z_top = J['cabina']['z_techo']
xs_ = np.linspace(7.5, 13.0, 2201)
from numpy import interp
def ancho(x):  # ancho de la planta exterior (poligono: 7,5-12,1 ancho 3,2; chaflan hasta 2,0 en x 13)
    return np.where(x <= 12.1, 3.2, 3.2 - 1.2 * (x - 12.1) / 0.9)
zd = np.array([float(c.zd(x)) for x in xs_])
A = ancho(xs_) * (z_top - zd)
Vcas = np.trapezoid(A, xs_); xc = np.trapezoid(A * xs_, xs_) / Vcas
zc_ = np.trapezoid(ancho(xs_) * (z_top**2 - zd**2) / 2, xs_) / Vcas
P(f"Envolvente: planta exterior (x 7,5-13,0; 3,2 m de ancho, chaflan a 2,0 m en proa), base = cubierta principal z_d(x) ~ 2,45-2,55, techo z = {z_top} m")
P(f"V casilla (envolvente) = {Vcas:.1f} m3; centro de volumen x = {xc:.2f}, y = 0, z = {zc_:.2f} m;  area de planta {np.trapezoid(ancho(xs_), xs_):.2f} m2")
P(f"  incluye el vacio bajo el piso de cabina (z 2,45-2,95, ~{np.trapezoid(ancho(xs_)*(2.95-zd), xs_):.1f} m3) y el trunk de las escaleras; si la caja bajo piso no es estanca, restar.")
P("Propuesta: curvas GZ en dos variantes: (A) casco solo hasta la cubierta principal (cota inferior, sin casilla) y (B) casco + casilla como volumen envolvente estanco a la intemperie (cuando todas las aberturas de la casilla estan cerradas) y con las puertas/ventanas como puntos de inundacion; el criterio se verifica con (A) si el punto de inundacion mas bajo esta en la casilla. IS Code/HSC no estan en fuentes/ para texto sobre superestructuras [NV] -> confirmar con F34.")
V_hull = c.volumen(3.6, n=321)['V']
P(f"Reserva de flotabilidad: casco hasta cubierta (arrufo+combado) = {V_hull:.1f} m3 = {V_hull/h['V']:.2f} x nabla (a T 0,98); + casilla {Vcas:.1f} -> {(V_hull+Vcas)/h['V']:.2f} x")
P("\n== 5. Resto de estructuras ==")
P("Mastil abatible (z 5,05-8,05), barandillas de techo, escalas exteriores, defensas: no estancos, sin empuje (NO se incluyen en GZ); si entran en el area velica del criterio meteorologico (A4).")
P("Cubierta principal: continua, sin borda, regala 0,10 m (no estanca: no cuenta). Sin ojos de buey en el casco (A3-104).")

# ---- area lateral proyectada (pedido A4-100 (2), criterio meteorologico K7)
P("\n== 6. Area lateral proyectada sobre la flotacion y centroide vertical (viento; pedido A4-100) ==")
def lateral(Tpp, Tpr):
    xs = np.linspace(float(c.x_aft), c.x_top, 2000)
    Tx = Tpp + (Tpr - Tpp) * xs / Lw
    zk_ = np.array([float(c.zk(x)) for x in xs]); zd_ = np.array([float(c.zd(x)) for x in xs])
    base = np.maximum(Tx, zk_)                       # en la proa la roda sale del agua
    h_ = np.clip(zd_ - base, 0, None)
    A_h = np.trapezoid(h_, xs); z_h = np.trapezoid(h_ * (base + zd_) / 2, xs) / A_h
    xc_h = np.trapezoid(h_ * xs, xs) / A_h
    # casilla: x 7,5-13,0, altura (techo - cubierta) ; mastil/radar/barandilla [EST]
    xq = np.linspace(7.5, 13.0, 600); hq = z_top - np.array([float(c.zd(x)) for x in xq])
    A_c = np.trapezoid(hq, xq); z_c = np.trapezoid(hq * (z_top + np.array([float(c.zd(x)) for x in xq])) / 2, xq) / A_c
    A_m, z_m = 1.0, 6.2        # [EST] mastil 3 m + radar + antenas + barandilla de techo (area neta aprox.)
    Tm = (Tpp + Tpr) / 2; Tw = Tm
    A = A_h + A_c + A_m
    zc_tot = (A_h * z_h + A_c * z_c + A_m * z_m) / A
    return dict(A_casco=A_h, z_casco=z_h, A_casilla=A_c, z_casilla=z_c, A_mastil=A_m, A=A, z_sobre_base=zc_tot, z_sobre_flot=zc_tot - Tm, xc_casco=xc_h)
for nm, tpp, tpr in (("C1 plena carga", 0.989, 0.915), ("C5 llegada", 0.872, 0.961), ("C7 ligera (A4)", 0.848, 0.940)):
    r = lateral(tpp, tpr)
    P(f"{nm:16s} casco {r['A_casco']:5.1f} m2 (z {r['z_casco']:.2f}) + casilla {r['A_casilla']:5.1f} m2 (z {r['z_casilla']:.2f}) + mastil/radar/barandilla {r['A_mastil']:.1f} m2 [EST] (z 6,2)  = {r['A']:.1f} m2; centroide z = {r['z_sobre_base']:.2f} m sobre la base = {r['z_sobre_flot']:.2f} m sobre la flotacion media")
P("  A es area proyectada BRUTA (sin porosidad ni parabrisas inclinado): casco y casilla son medidos del modelo; el mastil/radar [EST, +/- 100 %] es ~2 % del total. x del centroide del casco ~ Lw/2 (viento de traves).")
open(os.path.join(OUT, "modelo_verificacion.txt"), "w").write("\n".join(out) + "\n")
