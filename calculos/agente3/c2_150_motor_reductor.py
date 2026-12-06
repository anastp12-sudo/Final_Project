"""A3-150 (C2.6.2 anticipado / R6): compatibilidad del arreglo C0 v13 con motores y reductores REALES (F49/F50): Volvo Penta D16 MH, Cat C18, ZF 2050 A (10 gr).
Reproducir: python3 c2_150_motor_reductor.py -> salida_c2/motor_reductor_150.txt/.json. SI; x desde espejo, y + estribor, z desde linea base.
Datos de ficha (F49, F50: lectura de resumenes, sin PDF; [NV] = no figura). NO se aplica nada a C0: es propuesta para A4 (pesos, centros, potencia).
Sin regresiones (R2 n/a)."""
import os, sys, json, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import casco as C
OUT = os.path.join(HERE, "salida_c2"); os.makedirs(OUT, exist_ok=True)
c = C.Casco(); zk = lambda x: float(c.zk(x)); zc = lambda x: float(c.zc(x)); hc = lambda x: float(c.hc(x)); zd = lambda x: float(c.zd(x))
def hint(x, z, t=0.03):
    """semimanga interior del casco (forro t = 0,03 m [EST] como A3-48) a la altura z"""
    (_, k), (h1, z1), (h2, z2), _ = c.seccion(x)
    if z <= k: return 0.0
    y = h1 * (z - k) / (z1 - k) if z <= z1 else (h1 + (h2 - h1) * (z - z1) / (z2 - z1) if z <= z2 else h2)
    return max(0.0, y - t)
L = []
def P(s=""): print(s); L.append(s)
# ---------------- datos de ficha
XH, YH, ZH = 1.30, 1.75, 0.152; XF, YF, ZF_Z = 6.5, 1.10, 0.8688
Z_CARTER, SUMP_H = 0.6988, 0.55; Z_CIG = Z_CARTER + SUMP_H     # C0 v13 (A3-89): cigüeñal 1,249 m; 0,55 m sobre el carter [EST]
BH2, BH3, SERV = 5.5, 10.0, 0.6; H_VIGA = 0.09
MOT = {"Volvo D16 MH (rating 2, 551 kW @ 1900)": dict(kW=551, rpm=1900, m=(1624, 1750), fuente="F49 (Volvo Penta pubs 47708488)"),
       "Cat C18 D (577 kW @ 2100)": dict(kW=577, rpm=2100, m=(1814, 1950), fuente="F49 (Cat spec sheet)"),
       "Scania DI13 (supuesto C0; 551 kW)": dict(kW=551, rpm=None, m=(1295, 1295), fuente="F04/F49 (rpm [NV])")}
ZF = dict(ang=10.0, kwrpm_cont=0.3111, kwrpm_med=0.3771, rpm_cont=2100, rpm_max=2600, m=350, dim=(0.589, 0.640, 0.575), rel=(1.763, 2.029, 2.250, 2.467))   # F50 tds/197; 2,250 = especial
P("A3-150 | Compatibilidad del arreglo C0 v13 con motor/reductor reales (F49/F50)\n")
# ---------------- 1. potencia/rpm/relacion
P("1) Potencia y relacion (ZF 2050 A: 0,3111 kW/rpm continuo, 0,3771 medio; limite continuo 2100 rpm de entrada, F50):")
for n, m in MOT.items():
    if m["rpm"] is None: continue
    cap_c = ZF["kwrpm_cont"] * m["rpm"]; cap_m = ZF["kwrpm_med"] * m["rpm"]
    P("  %-40s %d kW @ %d rpm: ZF continuo %.0f kW (+%.1f %%), medio %.0f kW (+%.1f %%); par de entrada %.0f N.m" % (n, m["kW"], m["rpm"], cap_c, 100 * (cap_c / m["kW"] - 1), cap_m, 100 * (cap_m / m["kW"] - 1), m["kW"] * 1e3 / (m["rpm"] * 2 * math.pi / 60)))
    P("     rpm de helice por relacion: " + "; ".join("i %.3f -> %.0f rpm (par de salida %.2f kN.m)" % (i, m["rpm"] / i, m["kW"] * 1e3 / (m["rpm"] / i * 2 * math.pi / 60) / 1e3) for i in ZF["rel"]))
# ---------------- 2. pesos
P("\n2) Peso (kg secos; reductor ZF 2050 A 350 kg, F50) frente a lo adoptado en C0 v13 (motores y reductores 2,958 t = 2 x 1,479 t, x 7,75 m, z 1,299 m; centros_propuestos_t de arreglo_general.json):")
W0, X0, Z0M = 2.958, 7.75, 1.299
C1 = json.load(open(os.path.join(HERE, "..", "agente4", "c1_motor", "salida", "condiciones_motor.json")))["C1"]
TPC, MTC, LCF = 0.764, 0.882, 7.78       # t/cm, t.m/cm, m (C0 v13, plena carga; casco A3/C1)
res = {}
for n, m in MOT.items():
    if "Scania" in n: continue
    for lab, mm in (("minimo", m["m"][0]), ("maximo", m["m"][1])):
        w_linea = mm + ZF["m"]; w_tot = 2 * w_linea / 1000.0; dw = w_tot - W0
        W1 = C1["W"] + dw; lcg1 = (C1["W"] * C1["LCG"] + dw * X0) / W1; kg1 = (C1["W"] * C1["KG"] + dw * Z0M) / W1     # motores en el mismo centro (x 7,75; z 1,299)
        dT = dw / (TPC * 100); dtrim = dw * (X0 - LCF) / MTC
        res[(n, lab)] = dict(w_linea=w_linea, w_tot=w_tot, dw=dw, dLCG=lcg1 - C1["LCG"], dKG=kg1 - C1["KG"], dT=dT, dtrim_cm=dtrim, kgkW=mm / m["kW"], dW_pct=100 * dw / C1["W"])
        P("  %-40s %-6s: motor %d kg (%.2f kg/kW) + ZF 350 = %d kg/linea; 2 lineas %.2f t: D = %+.2f t (%+.1f %% de Delta; %.0f %% del margen de diseno 3,54 t); LCG %+.3f m, KG %+.3f m, T %+.1f cm, trim %+.2f cm" % (n, lab, mm, mm / m["kW"], w_linea, w_tot, dw, 100 * dw / C1["W"], 100 * dw / 3.54, lcg1 - C1["LCG"], kg1 - C1["KG"], 100 * dT, dtrim))
P("  Referencia C0: 2,4 kg/kW supuesto (Scania DI13 1 295 kg) y 2,958 t = 1,479 t/linea (motor + reductor). Los 'kg/kW' son cocientes de ficha, no regresiones (R2 n/a).")
P("  Impacto en potencia requerida (orden de magnitud): R proporcional a Delta -> +3 a +5 % de MCR (965 kW -> 995-1 015 kW) frente a 1 102 kW instalados (A4 verifica).")
# ---------------- 3. angulo de eje
P("\n3) Angulo de eje (hub x %.2f |y| %.2f z %.3f -> brida x %.2f |y| %.2f z %.4f) y angulo del reductor (ZF 2050 A: 10 gr entre eje de entrada y de salida, F50; descenso: [NV])" % (XH, YH, ZH, XF, YF, ZF_Z))
DX = XF - XH
eps_xz = math.degrees(math.atan2(ZF_Z - ZH, DX)); ALF = ZF["ang"]
P("  C0 v13: eps(x-z) %.2f gr con el cigueñal a z %.3f (descenso %.3f m [EST A3-88]) -> inclinacion del motor (eje de cigueñal) = eps - alfa = %.2f - %.1f = %.2f gr (negativo = el extremo libre/proa del motor queda mas bajo que el volante: motor 'proa abajo')" % (eps_xz, Z_CIG, Z_CIG - ZF_Z, eps_xz, ALF, eps_xz - ALF))
P("  Si el motor va HORIZONTAL (inclinacion 0): eps = %.1f gr; para el mismo hub y brida x %.2f la brida subiria a z %.3f (+%.3f m)." % (ALF, XF, ZH + DX * math.tan(math.radians(ALF)), ZH + DX * math.tan(math.radians(ALF)) - ZF_Z))
x_ms = np.linspace(XF, XF + 2.5, 20)
tapa_C0 = Z_CARTER + 1.45; lib0 = min(zd(x) for x in x_ms) - H_VIGA - tapa_C0
ZF_h = ZH + DX * math.tan(math.radians(ALF)); lift = ZF_h - ZF_Z
P("  Luz tapa del motor - viga de cubierta (viga 0,09): C0 %.3f m; con motor horizontal (eje a 10 gr, caja +%.3f m): %.3f m -> %s" % (lib0, lift, lib0 - lift, "NO cabe/choca con la viga" if lib0 - lift < 0.05 else "justo"))
P("  Opciones de arreglo con ZF 2050 A (10 gr) [A4 revisa; no aplicadas]:")
def psi_de(eps, plan=math.degrees(math.atan2(abs(YF - YH), DX)), tau=3.89): return math.degrees(math.acos(math.cos(math.radians(eps + tau)) * math.cos(math.radians(plan))))
opts = [("A  motor 2,2 gr proa abajo, eps = 7,85 (C0 v13)", eps_xz, 0.0, eps_xz - ALF), ("B  motor horizontal, eps = 10,0 (caja +0,20 m)", ALF, lift, 0.0), ("C  motor 1 gr proa abajo, eps = 9,0", 9.0, DX * (math.tan(math.radians(9.0)) - math.tan(math.radians(eps_xz))), 9.0 - ALF)]
for nm, e, dz, inc in opts:
    P("   %-48s inclin. motor %+.2f gr; brida %+.3f m; psi %.2f gr (tau 3,89; limite Gerr 15 gr [NV F19]); d eta_o %+.1f %% [EST 0,25 %%/gr, A4 sin fuente]; luz tapa-viga %.3f m" % (nm, inc, dz, psi_de(e), -0.25 * (psi_de(e) - psi_de(eps_xz)), lib0 - dz))
P("  Limite de instalacion longitudinal del motor (inclinacion permitida de D16 MH / C18): [NV] -> PEDIDO a A2 (manual de instalacion). Gerr: eps <= 15 gr (F19, no verificado en texto).")
# sensibilidad al descenso (no figura en ficha): eps vs descenso con carter fijo a z minimo 0,6988
P("\n  Sensibilidad del eps al DESCENSO real del ZF 2050 A (carter fijo en la base minima z %.3f; cigueñal z %.3f):" % (Z_CARTER, Z_CIG))
for d in (0.20, 0.25, 0.30, 0.35, 0.38, 0.42):
    e = math.degrees(math.atan2(Z_CIG - d - ZH, DX)); P("    descenso %.2f m -> brida z %.3f, eps %.2f gr, motor %+.2f gr, psi %.2f gr" % (d, Z_CIG - d, e, e - ALF, psi_de(e)))
# ---------------- 4. huella en sala de maquinas
P("\n4) Huella en sala de maquinas (E3: BH2 x %.1f, BH3 x %.1f; servicio >= %.1f m [EST A3-83]; brida en x %.1f):" % (BH2, BH3, SERV, XF))
Lmax = BH3 - SERV - XF
P("  Longitud maxima del conjunto motor+reductor (brida a BH3 - 0,6 m): %.2f m (C0: 2,50 m -> holgura %.2f m). Conjunto real [NV]: ZF 2050 A 0,589 m (F50, largo de la caja) + motor [NV: dimensiones D16 MH / C18 no estan en F49 -> pedido a A2]." % (Lmax, Lmax - 2.5))
P("  Si la brida se corre a popa para dar mas largo: limite BH2 + 0,6 m = x %.1f (C0 6,5: 1,0 m a BH2; mover a 6,1 da +0,4 m de largo pero eps +0,4 gr aprox.)" % (BH2 + SERV))
P("  Ancho disponible por banda (semimanga interior - eje del motor y = %.2f), minimo en x %.1f-%.1f, forro 0,03 m [EST]:" % (YF, XF, XF + 2.5))
ymin = {}
def zh_(x, y): return zk(x) + (zc(x) - zk(x)) * min(abs(y), hc(x)) / hc(x)
ycar = min(max(y for y in np.arange(0.5, 2.6, 0.005) if zh_(x, y) <= Z_CARTER - 0.05) for x in x_ms)
P("    esquina inferior del carter (z %.3f) con huelgo vertical 0,05 m al forro: |y| maximo %.3f m en el peor x -> semiancho de carter maximo %.3f m (C0: 0,30; A3-89 libra 0,13-0,14 m)" % (Z_CARTER, ycar, ycar - YF))
for z in (0.90, 1.25, 1.80, 2.15):
    hm = min(hint(x, z) for x in x_ms); ymin[z] = hm
    P("    z %.2f: semimanga interior %.3f m -> semiancho libre exterior %.3f m; (C0: semiancho 0,55, carter 0,30)" % (z, hm, hm - YF))
P("  -> a la altura del cigueñal (z 1,25) el bloque/colectores pueden llegar a %.3f m del eje del motor por banda exterior (C0 0,55). El limite practico es la CRUJIA: pasillo central de 1,10 m con semiancho 0,55; no se ensancha hacia adentro sin reducirlo." % (ymin[1.25] - YF))
P("  Pasillo central entre motores: 2 x (1,10 - semiancho 0,55) = 1,10 m (>= 0,8); si el motor real mide 1,25 m de ancho: pasillo 0,95 m.")
# ---------------- 5. mantenimiento / izado
P("\n5) Izado y mantenimiento (A3-83: 2 cancamos SWL >= 2 t por linea; extraccion por partes: eje en BH2, reductor, motor):")
for n, m in MOT.items():
    if "Scania" in n: continue
    mx = m["m"][1] / 1000.0
    P("  %-40s motor solo hasta %.2f t (x 1,25 de factor de izado [EST] = %.2f t) vs SWL 2,0 t por linea -> %s; conjunto %.2f t" % (n, mx, 1.25 * mx, "NO cumple, subir SWL a >= 2,5 t" if 1.25 * mx > 2.0 else "cumple", mx + ZF["m"] / 1000.0))
P("  Reductor ZF 2050 A (350 kg) se extrae solo; lado de servicio (filtros, aceite, bomba) hacia crujia: [NV] en fichas -> pedido a A2.")
json.dump(dict(res={"%s|%s" % k: v for k, v in res.items()}, ymin=ymin, Lmax=Lmax, eps_xz=eps_xz), open(os.path.join(OUT, "motor_reductor_150.json"), "w"), indent=1)
open(os.path.join(OUT, "motor_reductor_150.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
