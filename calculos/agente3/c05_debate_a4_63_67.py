"""A3-84..87: revision independiente de A4-63..67 (casco Al, potencia/motor, beta +-2, ancho de cabina).
Reproducir: cd calculos/agente3 && python3 -I c05_debate_a4_63_67.py > salida_c04/debate_a4_63_67.txt
Unidades SI. Entradas: casco.py (A3), arreglo_general.json (A3), potencia.py (A4, solo para la cadena de potencia)."""
import sys, os, json, math, copy, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
sys.path.insert(0, os.path.join(H, "..", "agente4"))
import casco as C
from dataclasses import replace
c = C.Casco(); p = c.p
J = json.load(open(os.path.join(H, "salida_c04", "arreglo_general.json")))
RHO = 2.700
print("=== 1. CASCO Al 5083-H116: verificacion independiente de A4-64 ===")
xs = np.linspace(0.05, 20.95, 168)
def sec_len(x):
    P = np.asarray(c.poligono_seccion(float(x))); n = len(P)
    seg = [math.hypot(*(P[(k+1) % n]-P[k])) for k in range(n)]
    return seg
S = np.array([sec_len(x) for x in xs])
Af = np.trapezoid(S[:, 0]+S[:, 5], xs); Ac = np.trapezoid(S[:, 1]+S[:, 4], xs); Ad = np.trapezoid(S[:, 2]+S[:, 3], xs)
print(f"Areas (mi integracion de poligono_seccion): fondo {Af:.1f}, costados {Ac:.1f}, cubierta {Ad:.1f} m2; total {Af+Ac+Ad:.0f} m2 (A4: 86,5/71,8/107,8)")
# espesores: t = s*c*sqrt(P*k2/(1000*sd)), k2~0,5 (placa larga, ISO 12215-5 tiene la misma forma); sd = min(0,6 suw; 0,9 syw) soldado 5083-H116
suw, syw = 240., 125.     # MPa [EST de memoria, ISO 12215-5 Tabla 2 NO esta en fuentes/: verificar]
sd = min(0.6*suw, 0.9*syw)
print(f"sigma_d = min(0,6*{suw:.0f}; 0,9*{syw:.0f}) = {sd:.1f} MPa (A4 uso 100 MPa)")
def t_req(s, P_kPa, k2=0.5, corr=1.0):  # mm
    return 1000*s*math.sqrt(P_kPa*k2/(1000*sd))*corr
print("t requerido [mm] (s 0,35 / 0,40 m) y presion [kPa, EST]:")
for nom, Pl, Ph in (("fondo", 50, 65), ("costado", 25, 35), ("cubierta", 12, 18)):
    print(f"  {nom:8s}: P {Pl}-{Ph} kPa -> {t_req(.35,Pl):.1f}-{t_req(.40,Ph):.1f} mm  (A4 adopta bajo/central/alto: 7/5/4, 8/6/5, 9/6/6; minimos de armado por soldadura/corrosion 4-5 mm)")
# rigidizadores por conteo (perfiles) -- independiente del factor de A4
def rig(sL, mL_kgm, sW, mW):   # longitudinales + marcos
    Lb = Af/sL[0]; Ls = Ac/sL[1]; Ld = Ad/sL[2]
    long_ = (Lb*mL_kgm[0]+Ls*mL_kgm[1]+Ld*mL_kgm[2])/1000
    girth = (Af+Ac+Ad)/ (xs[-1]-xs[0])
    marcos = (20.0/ sW)*girth*mW/1000      # marcos cada sW m
    return long_, marcos
lg, mr = rig((0.35, 0.40, 0.40), (2.0, 1.5, 1.5), 1.0, 4.0)
print(f"Rigidizadores por conteo: longitudinales {lg:.2f} t + marcos {mr:.2f} t = {lg+mr:.2f} t (A4: 1,32 / 2,02 / 2,76 t)")
chapa_c = (Af*8+Ac*6+Ad*5)*RHO/1000
tot_c = (chapa_c + lg + mr + 1.02 + 0.69 + 0.35 + 1.12 + 0.55)*1.06
print(f"Mi central (chapa 8/6/5 = {chapa_c:.2f} t, resto de A4): {tot_c:.2f} t  vs A4 central 10,85 t")
print(f"Elementos NO contados por A4 (omisiones): brazolas/regala, vigas de cubierta del parche 2,2x1,3 m + cancamos, bancadas reforzadas por 551 kW, basamentos de quilla/ejes/timones, mamparos de tanque. Estimacion +8..+15 % -> {tot_c*1.08:.1f}..{tot_c*1.15:.1f} t")
env = Af+Ac+Ad
for nm, m in (("A4 central 10,9", 10.9), ("A4 alto 12,5", 12.5), ("vigente 14,33", 14.33)):
    print(f"  {nm}: {1000*m/env:.1f} kg/m2 de envolvente ({env:.0f} m2)")
print("Conclusion: el escantillonado se reproduce (+-3 %); el valor depende de P [EST] y de omisiones: banda 10,9-14,3, esperado corregido ~12,2.")

print("\n=== 1b. Efecto de 12,5 t (en lugar de 14,33): Delta, T, LCB, LCG, KG ===")
W0, LCG0, KG0 = 36.597, 8.253, 1.837
dm = (14.333-12.5); dW = dm*1.15
xh, zh = 8.97, 1.35
W1 = W0 - dW
LCG1 = (W0*LCG0 - dm*xh - 0.15*dm*LCG0)/W1
KG1 = (W0*KG0 - dm*zh - 0.15*dm*KG0)/W1
print(f"dW = -{dW:.2f} t (casco -{dm:.2f} t y margen 15 % -{0.15*dm:.2f} t) -> Delta {W1:.2f} t; LCG {LCG1:.3f} m (antes {LCG0}); KG {KG1:.3f} m (antes {KG0})")
for W in (W0, W1, 32.59):
    T = c.calado_para_delta(W); h = c.hidrostaticas(T, C.RHO_SW, n=801, KG=KG1 if W == W1 else KG0)
    print(f"  Delta {W:6.2f} t: T casco {T:.3f} m, LCB {h['LCB']:.3f} m ({h['LCB_Lw']:.4f} Lw), KMt {h['KMt']:.3f}, GMt {h['KMt']-(KG1 if W==W1 else KG0):.3f}; LCG-LCB {LCG1 if W==W1 else LCG0:.3f}-{h['LCB']:.3f} = {(LCG1 if W==W1 else LCG0)-h['LCB']:+.3f} m = {100*((LCG1 if W==W1 else LCG0)-h['LCB'])/p.Lw:+.2f} % Lw; asiento ~ atan(dx/GML)")

for W, LCG, KG in ((W0, LCG0, KG0), (W1, LCG1, KG1)):
    T = c.calado_para_delta(W); h = c.hidrostaticas(T, C.RHO_SW, n=801, KG=KG)
    print(f"  asiento estatico Delta {W:.2f}: {math.degrees(math.atan((LCG-h['LCB'])/(h['KMl']-KG))):+.2f} deg (criterio A3-80 <= 0,5)")
print("\n=== 2. POTENCIA / MOTOR ===")
import potencia
from params import OPCION_B_21M
d0 = replace(OPCION_B_21M, T=1.55, eta_o=0.58, margen_servicio=0.15, margen_rosca=0.15, b=5.15, beta=19.14, eps_eje=7.85+1.4, eta_G=0.97)
def mcr(W, LCG, KG, eo=0.58, beta=None, ms=0.15):
    d = replace(d0, eta_o=eo, margen_servicio=ms, **({} if beta is None else dict(beta=beta)))
    s = potencia.savitsky_acotado(d, W, LCG, KG); pf = potencia.potencia_freno(d, s["PE_kW"])
    return s["R_tot_kN"], pf["MCR_adoptada_kW"], s
for lab, W, LCG, KG in (("v9 14,33 t", W0, LCG0, KG0), ("12,5 t", W1, LCG1, KG1)):
    row = []
    for eo in (0.55, 0.58, 0.62, 0.65):
        R, M, s = mcr(W, LCG, KG, eo); row.append(f"eta {eo}: {M:5.0f}")
    print(f"  {lab:11s} R {mcr(W,LCG,KG)[0]:.1f} kN | MCR req.: " + " | ".join(row))
print("  Rosca +10 % sobre 12,5 t (W+3,08 t):", f"{mcr(W1+3.08, LCG1, KG1)[1]:.0f} kW (eta 0,58)")
print("  Instalar 2x551 = 1102 kW; 2x519 = 1038 kW (no existe como rating). Margen 4.11 (21 kn al 90 % MCR en calma) con 1102: ver abajo")
for lab, W, LCG, KG in (("14,33 t", W0, LCG0, KG0), ("12,5 t", W1, LCG1, KG1)):
    R, M, s = mcr(W, LCG, KG); PBc = M*0.90/1.15  # no se usa; ver A4
print("  Cabida en E3 (caja del conjunto motor+reductor 2,5 x 1,10 x 1,45 m en x 6,5-9,0; z 0,619-2,069):")
for m in J["sala_maquinas"]["motores"][:1]:
    print("   caja", m["x0"], m["x1"], m["y0"], m["y1"], m["z0"], m["z1"], "eje", m["eje"]["inclinacion_deg"])
for x in (6.5, 7.5, 9.0):
    for z in (0.62, 1.5, 2.07):
        hw = float(np.atleast_1d(c.semimanga(x, z))[0]) if hasattr(c, "semimanga") else float("nan")
        print(f"   x {x} z {z}: semimanga casco {hw:.2f} m -> luz lateral al motor (y 1,65): {hw-1.65:+.2f} m")
print(f"   cubierta en x 6,5/9,0: z {float(np.atleast_1d(c.zd(6.5))[0]):.2f}/{float(np.atleast_1d(c.zd(9.0))[0]):.2f} m; luz sobre el motor (z1 2,069): {float(np.atleast_1d(c.zd(6.5))[0])-2.069:.2f}/{float(np.atleast_1d(c.zd(9.0))[0])-2.069:.2f} m")
print("  Catalogo (fuentes/motores_preliminar.md): DI13 1 285-1 295 kg, rating 331-772 kW (SIN 551 explicito); D16MH 478 y 551 kW (BWB, F09 muestra solo 478); sin largo/ancho/alto de ninguno: [NV].")

print("\n=== 3. BETA +-2 grados ===")
bp0 = [list(q) for q in p.beta_pts]
print("beta_pts base:", bp0)
for dB in (-2, 0, 2):
    pp = copy.deepcopy(p); pp.beta_pts = [[q[0], q[1]+(dB if 0.2 <= q[0] <= 0.8 else 0)] for q in bp0]
    cc = C.Casco(pp)
    T = cc.calado_para_delta(W0)
    h = cc.hidrostaticas(T, C.RHO_SW, n=801, KG=KG0)
    R, M, s = mcr(W0, LCG0, KG0, beta=19.14+dB)
    print(f" dbeta {dB:+d}: T {T:.3f} m LCB {h['LCB_Lw']:.4f} Lw KMt {h['KMt']:.3f} GMt {h['KMt']-KG0:.3f} | Savitsky R {R:.1f} kN, MCR req. {M:.0f} kW, tau {s['tau']:.2f} deg")
print(" (beta_pts de 0,2 a 0,8 Lw desplazados; hull sin re-ajuste: orden de magnitud. La aceleracion vertical sube al bajar beta: ver A3-54/56)")

print("\n=== 4. ANCHO INTERIOR DE CABINA vs B = 6,00 ===")
cab = J["cabina"]; yi = cab["y_int"]; ye = cab["y_ext"]
fila = sorted(b["yc"] for b in cab["butacas"] if b["x_respaldo"] == 8.5)
print("Fila 1 yc:", fila, "ancho butaca 0,45; pasillo central = ", min(abs(v) for v in fila)-0.225, "x2")
print(f"Ancho interior {2*yi:.2f} m = pasillo 0,70 + 4 x 0,45 = {0.70+1.80:.2f} m + 2 x {yi-(1.025+0.225):.2f} m de holgura lateral (butaca contra ventana)")
print("Escaleras: ESC_SM (y +-0,35, 0,60 util) en el pasillo central 0,70: libre 0,05 m por lado en la abertura; ESC_ALOJ y -0,45..+0,25 en pasillo transversal 0,71")
for x in (7.5, 9.5, 10.55, 12.1, 13.0):
    zdx = float(np.atleast_1d(c.zd(x))[0]); sm = float(np.atleast_1d(c.semimanga(x, zdx))[0])
    print(f" x {x:5.2f}: semimanga cubierta {sm:.2f} m; cabina ext {ye if x<=12.1 else ye-(x-12.1)*0.6/0.9:.2f} m; pasillo lateral de cubierta {sm-(ye if x<=12.1 else 1.0):.2f} m (>= 0,70 requerido)")
Bmin = 2*(0.70+ye)
print(f"B minimo por cabina + pasillos laterales 0,70 = {Bmin:.2f} m < 6,00 (BOA 6,55): la cabina NO gobierna B; lo gobiernan Lw/b 3-5, sala de maquinas (motores y +-1,65, tanques |y| 3,20) y estabilidad.")
