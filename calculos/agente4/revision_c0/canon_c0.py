"""Respuesta a revision C0 (R-02, R-03, R-04, R-09): cadena unica de valores canonicos.  Agente 4.
Ejecutar: python3 canon_c0.py  -> salida/canon_c0.txt"""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "agente3"))
import casco as C
c = C.Casco(); Lw = 19.5; RHO = 1.025; out = []
P = lambda s="": out.append(s)
# ---------------- R-02: condiciones (de tanques/salida/tabla_pesos_centros_c04.csv y condiciones_carga_c04.csv)
ROSCA = 29.639
cond = [("Plena carga de diseno (consumibles 100 %, residuos 100 %)", 35.234, 0.978, 1.838),
        ("Salida (consumibles 100 %, residuos 0 %)", 34.810, 0.972, 1.853),
        ("Llegada (consumibles 10 %, residuos 100 %)", 31.741, 0.946, 1.878),
        ("Rosca + 0 (sin porte bruto), referencia", ROSCA, None, 1.831)]
P("R-02  Condiciones de carga   (DW = Delta - rosca 29,639 t)")
for n, D, T, KG in cond:
    Tcalc = c.calado_para_delta(D) if T is None else T
    P(f"  {n:62s} Delta {D:7.3f} t  DW {D-ROSCA:6.3f} t  nabla(1,025) {D/RHO:6.2f} m3  T_sin_asiento {c.calado_para_delta(D):.3f} m")
D = 35.234; nab = D / RHO
P(f"  Ordenanza 4.3.1.1 (max carga): nabla = {nab:.2f} m3; Lw/nabla^(1/3) = {Lw/nab**(1/3):.3f}  (a 34,03 m3: {Lw/34.03**(1/3):.3f})")
P(f"  4.3.3.1 control: v/sqrt(Lw) = 21/sqrt(19,5) = {21/np.sqrt(Lw):.2f} kn/m^0,5")
h = c.hidrostaticas(0.98)
P(f"  Hidrostatica T=0,980 m (casco, trim 0): Delta {h['Delta']:.3f} t, nabla {h['V']:.3f} m3  => cierre ascendente 29,64+5,25 = 34,88 t")
P(f"  Interpolacion lineal 0,95-1,00 (Anexo B, error de interpolacion): "
  f"{np.interp(0.98,[0.95,1.0],[c.hidrostaticas(0.95)['Delta'],c.hidrostaticas(1.0)['Delta']]):.3f} t")
P(f"  35,234-34,884 = 0,350 t / TPC {h['TPC']:.3f} t/cm = {0.35/h['TPC']:.1f} cm (calado sin asiento {c.calado_para_delta(35.234):.3f} m; con el asiento de equilibrio T(Lw/2) = 0,978 m)")
P(f"  T media (x=Lw/2) plena carga con asiento: 0,978 m (tabla 2.10); T 0,980 = referencia del casco (arbitraria, Anexo B)")
# ---------------- R-03: cadena de potencia / consumo / autonomia
P(); P("R-03  Cadena unica de potencia, consumo, autonomia (Delta 35,234 t, Savitsky acotado, b 5,15 m, beta 19,14 gr, eps 9,9 gr, etaG 0,97)")
R = 41.3; V = 21*0.514444; PE = R*V; PBcalma = 809.0; PBs = PBcalma*1.15; sfoc = 0.215; rho_g = 0.85
P(f"  V = 21 kn = {V:.3f} m/s;  R = {R} kN;  PE = R*V = {PE:.1f} kW;  eta_total = PE/PB_calma = {PE/PBcalma:.3f}")
P(f"  PB_servicio = PB_calma*1,15 = {PBs:.1f} kW  (corridas: 919 kW = Delta 34,81 t salida [A3 autonomia_c04]; 934 kW = A4-11 (Delta 34,88/V1 previo))")
kgh = PBs*sfoc; Lh = kgh/rho_g; LMN = Lh/21
P(f"  m_dot = PB*sfoc = {PBs:.1f}*{sfoc} = {kgh:.1f} kg/h;  Q = m_dot/rho = {kgh:.1f}/{rho_g} = {Lh:.1f} L/h;  q = Q/V = {LMN:.2f} L/MN")
util = 4083.0; aut = util/LMN
P(f"  Autonomia total a 21 kn = {util:.0f} L / {LMN:.2f} L/MN = {aut:.1f} MN;  sin reserva-> {aut:.0f} MN;  con reserva 20 % (mision = total/1,2) = {aut/1.2:.1f} MN")
P(f"  Mision 300 MN: {300*LMN:.0f} L; +20 % = {1.2*300*LMN:.0f} L <= 4 083 L (margen {util-1.2*300*LMN:.0f} L); tiempo {300/21:.2f} h")
P(f"  Reserva real tras 300 MN: {util-300*LMN:.0f} L = {(util-300*LMN)/(300*LMN)*100:.1f} % del consumo de la mision")
P(f"  Ida y vuelta Buenos Aires-Recalada 260 MN: {260*LMN:.0f} L = {260*LMN/util*100:.0f} % del util (R-16c)")
P(f"  Ciclo Bahia Blanca (100 MN a 21 kn por 11,2 L/MN, ver 1.2.2): {100*LMN:.0f} L (con 11,1 L/MN: {100*11.1:.0f} L)")
for lab, pb in (("A3 salida 919 kW", 919), ("A4-11 934 kW", 934)):
    q = pb*sfoc/rho_g/21; P(f"  alt. {lab}: {pb*sfoc/rho_g:.1f} L/h, {q:.2f} L/MN, autonomia {util/q:.0f} MN (con reserva {util/q/1.2:.0f} MN)")
P(f"  Tanque dimensionado (A4-11) con 238 L/h / 11,3 L/MN: 300 MN*11,34*1,2 = {300*11.34*1.2:.0f} L = 4 083 L (conservador +1,2 % sobre 11,20)")
P(f"  MCR requerida = PBs/0,90 = {PBs/0.9:.0f} kW (+ etaG 0,97: 1 034 kW); instalada 2x519 = 1 038 kW")
# ---------------- R-04: KMt con y sin asiento
P(); P("R-04  KMt/GMt (casco A3, casco.py)")
rows = []
for nom, T, th, KG in (("Salida", 0.972, 0.247, 1.853), ("Plena carga", 0.978, 0.235, 1.838), ("Llegada", 0.946, -0.194, 1.878)):
    he = c.hidrostaticas(T, asiento_deg=th); h0 = c.hidrostaticas(T)
    P(f"  {nom:12s} T {T:.3f}: sin asiento KB {h0['KB']:.3f} BMt {h0['BMt']:.3f} KMt {h0['KMt']:.3f} Awp {h0['Awp']:.1f} LCB {h0['LCB']:.3f} -> GMt {h0['KMt']-KG:.3f} | "
      f"con asiento {th:+.3f} gr: KB {he['KB']:.3f} BMt {he['BMt']:.3f} KMt {he['KMt']:.3f} Awp {he['Awp']:.1f} LCB {he['LCB']:.3f} -> GMt {he['KMt']-KG:.3f}")
h0 = c.hidrostaticas(0.98)
P(f"  T=0,980 sin asiento: KMt {h0['KMt']:.3f} (KB {h0['KB']:.3f} + BMt {h0['BMt']:.3f}); KMt - KG(1,853) = {h0['KMt']-1.853:.3f} m (hipotetico, Delta 34,88, LCG=LCB 8,385)")
P(f"  Origen del +0,14 m: BMt = I_T/V; I_T crece 3,5 % al sumergir el espejo/popa ancha (cuna de popa), Awp +0,5 % (I_T ~ y^3 pesa la popa) a V casi igual.")
P(f"  LCG-LCB salida: LCB a T 0,972 sin asiento = {c.hidrostaticas(0.972)['LCB']:.3f} m -> 8,171-{c.hidrostaticas(0.972)['LCB']:.3f} = {8.171-c.hidrostaticas(0.972)['LCB']:+.3f} m = {100*(8.171-c.hidrostaticas(0.972)['LCB'])/Lw:+.2f} % Lw;  con LCB T 0,98 (8,385): {8.171-8.385:+.3f} m = {100*(8.171-8.385)/Lw:+.2f} %")
# ---------------- R-09
P(); P("R-09  KG estandar (independiente) vs KG por suma de pesos")
D_ = 2.45; B = 6.0; T = 0.98
for r0, r1, lab in ((0.60, 0.80, "KG/D 0,60-0,80 [EST]"),):
    P(f"  {lab}: KG = {r0*D_:.2f} - {r1*D_:.2f} m, medio 0,70 D = {0.70*D_:.3f} m")
P(f"  KG/T 1,6-2,2 [EST]: {1.6*T:.2f}-{2.2*T:.2f} m ;  KG/B 0,25-0,35 [EST] : {0.25*B:.2f}-{0.35*B:.2f} m")
for n, kg in (("inicial A4-08 (cierre sin arreglo)", 1.65), ("rosca por grupos con arreglo (A3-30)", 1.831), ("salida", 1.853), ("plena carga", 1.838), ("llegada", 1.878)):
    P(f"  {n:40s} KG {kg:.3f} m  KG/D {kg/D_:.3f}  KG/T {kg/T:.2f}  KG/B {kg/B:.3f}  KG-KB {kg-0.691:.3f} m  KMt-KG {4.693-kg:.3f} (sin asiento)")
P(f"  Cambio 1,65 -> 1,853 m = +{1.853-1.65:.3f} m (+{(1.853/1.65-1)*100:.0f} %): la rosca final lleva cabina elevada (piso z 3,05 m), masas de superestructura 2,94 t a KG 3,60 m, HVAC 2,85, butacas 3,00 m, tanques de combustible a 1,44 m.")
Dsup = 2.935*0.05 + 1.851*0.05 + 0.35*0.05
P(f"  Efecto de bajar el piso de cabina 50 mm (R-06), grupos superestructura+butacas+HVAC: dKG = sum(m_i*dz_i)/Delta = ({2.935}+{1.851}+{0.35})*0.05/34,81 = {Dsup/34.81:.4f} m")
open(os.path.join(H, "salida", "canon_c0.txt"), "w").write("\n".join(out)); print("\n".join(out))
