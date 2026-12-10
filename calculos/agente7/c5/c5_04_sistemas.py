"""A7 C5-V: recalculo INDEPENDIENTE (sin importar modulos de A3/A4) de combustible/autonomia, refrigeracion, achique, incendio, venteo/rebose, escape y descargas (C5).
Datos de entrada (rotulados): P_B de servicio 977 kW (C0/C2, dato), sfoc 0,215 (A4/ficha: 196-215 g/kWh), rho 0,85, tanques (agente3/salida_c04/tanques_c04_A3.csv), geometria canonica C5.
Hidraulica: Darcy-Weisbach con Colebrook (rugosidad propia), K de accesorios = suposiciones de A4 [EST] (se declaran). Sin regresiones (R2 n/a). [EST] +-30 %, [NV] no verificado."""
import math, csv, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H, "..", ".."))
g = 9.80665
L = []
def P(s=""): print(s); L.append(s)
def colebrook(Re, rel):
    if Re < 2300: return 64.0/Re
    f = 0.02
    for _ in range(60): f = (-2*math.log10(rel/3.7 + 2.51/(Re*math.sqrt(f))))**-2
    return f
def dp(Q, d, Lt, K, rho, nu, eps=0.05e-3):
    A = math.pi/4*d*d; v = Q/A; Re = v*d/nu; f = colebrook(Re, eps/d)
    return (f*Lt/d + K)*rho*v*v/2, v, Re, f
# ------------------------------------------------------------------ 1. combustible
P("== A7 C5-V1: consumo y autonomia ==")
PB = 977.0; sfoc = 0.215; rho = 0.85
for rho_ in (0.85, 0.84):
    Lh = PB*sfoc/rho_
    P(f"  P_B 21 kn {PB} kW x {sfoc} kg/kWh / {rho_} = {Lh:.1f} L/h por los 2 motores ({Lh/21:.3f} L/MN)")
Lh = PB*sfoc/rho
alt = 1.9/0.7*sfoc/rho + 0.05
tot = Lh + alt
P(f"  alternadores 1,9 kW / 0,7 x 0,215 / 0,85 = {1.9/0.7*sfoc/rho:.2f} L/h ; + C5 0,05 -> total {tot:.1f} L/h = {tot/21:.3f} L/MN (A4 248 L/h = 11,80 L/MN)")
tq = {r["tanque"]: r for r in csv.DictReader(open(os.path.join(R, "agente3", "salida_c04", "tanques_c04_A3.csv")))}
util = float(tq["COMB_ES"]["V_util_L"]) + float(tq["COMB_BR"]["V_util_L"])
nec = 300*tot/21; res = nec*1.2
P(f"  necesario 300 MN = {nec:.0f} L ; con reserva 20 % = {res:.0f} L ; util {util:.0f} L ({float(tq['COMB_ES']['V_geom_L']):.0f} geom, 98 % = {float(tq['COMB_ES']['V_neto98_L']):.0f} por TF) -> margen {util-res:+.0f} L ({(util/res-1)*100:+.1f} %)")
P(f"  autonomia total {util/tot*21:.0f} MN ; con reserva 20 % {util/tot*21/1.2:.0f} MN (A4: 366 / 305)")
for k, ps in (("P_B -10 %", 0.9*PB), ("P_B +10 %", 1.1*PB), ("P_B +20 %", 1.2*PB), ("P_B 941 kW (mi cadena V14-21)", 941.0)):
    t = ps*sfoc/rho + alt; P(f"    sensibilidad {k}: {t/21:.2f} L/MN -> {util/t*21:.0f} MN totales / {util/t*21/1.2:.0f} con 20 %")
Pcrit = util/1.2/300*21*rho/sfoc
P(f"  P_B de servicio maxima admisible para cumplir 300 MN + 20 % = {Pcrit:.0f} kW (+{(Pcrit/PB-1)*100:.1f} % sobre 977; menos alternadores: {(util/1.2/300*21-alt)*rho/sfoc:.0f} kW) -> margen +1,6 % en volumen: el resultado es [REF] (propulsion +-20-30 %): NO es dato de diseno")
P(f"  MCR 551 kW x 2 x 0,215 / 0,85 = {2*551*0.215/0.85:.1f} L/h ({551*0.215/0.85:.1f} por motor; A4 139,4)")
P(f"  ficha D16 (web A4): rho ref 0,84 y sfoc 196-215: con 0,84 y 0,215 -> {PB*0.215/0.84+alt:.1f} L/h ; con sfoc 0,200 y 0,85 -> {PB*0.200/0.85+alt:.1f} L/h")
# fuel tubes
A18 = math.pi/4*0.018**2
for Ql in (300, 600, 900): P(f"  tubo DI 18: {Ql} L/h -> {Ql/1000/3600/A18:.2f} m/s (A4 0,33/0,65/0,98)")
# calor del retorno
mret = 461*0.85/3600; Qret = mret*2.0*25
P(f"  retorno 461 L/h = {mret*3600:.0f} kg/h x cp 2,0 x 25 K = {Qret:.2f} kW (A4 5,44)")
# trasiego
P(f"  1 grado de escora (A4 C5-11): GMc 2,9 -> tan(1 grado) x 34,4 x 2,9 = {math.tan(math.radians(1))*34.4*2.9:.2f} t.m ; desbalance entre TF d = momento/2,31 m (TCG de cada TF +-2,31) = {math.tan(math.radians(1))*34.4*2.9/2.31:.3f} t (A4 0,73 con GMc 2,82)")
# ------------------------------------------------------------------ 2. refrigeracion
P("\n== A7 C5-V2: refrigeracion ==")
Pm = 551.0
Q_kW = (0.40+0.25+0.03)*Pm
rho_sw, cp = 1025.0, 3.99
for dT, fq in ((8, 1.0), (8, 1.25), (10, 1.25), (6, 1.25)):
    q = fq*Q_kW/(rho_sw*cp*dT)*3600
    P(f"  calor al mar {Q_kW:.0f} kW por motor [fracciones de practica 0,40/0,25/0,03; ficha NV] dT {dT} K fq {fq}: {q:.1f} m3/h = {q/3.6:.1f} L/s")
Qd = 1.25*Q_kW/(rho_sw*cp*8)*3600
P(f"  caudal de diseno {Qd:.1f} m3/h por motor ; 0,075 m3/h/kW nominal = {Q_kW/(rho_sw*cp*8)*3600/Pm:.3f}")
for di in (0.089, 0.102):
    v = Qd/3600/(math.pi/4*di**2); P(f"  DI {di*1000:.0f}: v {v:.2f} m/s a {Qd:.1f} m3/h")
d_, v_, Re_, f_ = dp(Qd/3600, 0.102, 3.0, 5.15, rho_sw, 1.0e-6, 0.1e-3)
P(f"  aspiracion L 3,0 m, sumaK 5,15 (A4): dp {d_/1e3:.2f} kPa = {d_/(rho_sw*g):.2f} m c.a. (A4 0,89) ; v {v_:.2f}")
d_, v_, Re_, f_ = dp(Qd/3600, 0.102, 7.5, 4.5, rho_sw, 1.0e-6, 0.1e-3)
P(f"  descarga L 7,5 m, sumaK 4,5: dp {d_/1e3:.2f} kPa = {d_/(rho_sw*g):.2f} m c.a. (A4 0,92)")
Qj = Qd + 25.0
d_, v_, Re_, f_ = dp(Qj/3600, 0.102, 7.5, 0.0, rho_sw, 1.0e-6, 0.1e-3)
P(f"  descarga unida DN100 {Qj:.1f} m3/h: v {v_:.2f} m/s (<= 3,0 [practica]) ; con DN50 real 20 m3/h: {(Qd+20)/3600/(math.pi/4*0.102**2):.2f} m/s ; dp friccion en 7,5 m {d_/1e3:.1f} kPa (A4 21,3 con K)")
Qm = Qd/3600
P(f"  inyeccion de escape 15-20 m3/h: {15/Qd*100:.0f}-{20/Qd*100:.0f} % del caudal de la bomba de mar [de diseno {Qd:.1f}]; la descarga al espejo queda con {Qd-20:.1f}-{Qd-15:.1f} m3/h")
# keel cooler
P(f"  keel cooler descartado: 220 kW / (500 W/m2K x 15 K) = {220e3/(500*15):.1f} m2 por motor (A4 29)")
# ventilacion E3
mair = 2*0.92
for frac in (0.02, 0.03):
    Qh = frac*1405*2
    m = Qh/(1.006*20); vol = m/1.2*3600
    P(f"  ventilacion E3: calor {frac*100:.0f} % del combustible x 2 motores = {Qh:.0f} kW -> {vol:.0f} m3/h (dT 20 K) -> entrada a 4 m/s {vol/3600/4:.2f} m2 [REF]  (A4 2 %: 8 380 m3/h, 0,58 m2; el propio balance C5-21 da ~42 kW por motor = 3 % de radiacion/conveccion a E3)")
# ------------------------------------------------------------------ 3. achique
P("\n== A7 C5-V3: achique (HSC 10.3.5-10.3.8) ==")
B, D = 6.00, 2.45
for nm, Lr in (("Lw 19,5 (HSC 1.4.33 envuelta sumergida)", 19.5), ("L reglas 19,58", 19.58), ("LOA 21,0", 21.0), ("L 20,25", 20.25)):
    d = 25 + 1.68*math.sqrt(Lr*(B+D)); P(f"  {nm}: d = 25 + 1,68 sqrt(L (B+D)) = {d:.2f} mm -> DN50 (DI 50) {'cumple' if 50 >= d else 'NO CUMPLE'}")
Qmin = math.pi/4*0.05**2*2*3600
P(f"  bomba >= {Qmin:.2f} m3/h a 2 m/s en DI 50 (10.3.5) ; 2/3 = {2/3*Qmin:.1f} (7.7.5.1) -> incendio rige 25 m3/h")
Kasp = 0.5 + 6*0.3 + 3.0 + 1.0
P(f"  caudal real por DN50 (K aspiracion {Kasp:.1f} [EST de A4], agua dulce 1000 kg/m3, eps 0,05 mm, elevacion 1 m = 9,8 kPa, aspiracion admisible 60 kPa [EST A4]):")
for Lt in (6.0, 12.0, 15.0):
    lo, hi = 1.0, 60.0
    for _ in range(50):
        m = (lo+hi)/2; d_ = dp(m/3600, 0.050, Lt, Kasp, 1000.0, 1.3e-6)[0] + 9.8e3
        lo, hi = (m, hi) if d_ < 60e3 else (lo, m)
    d25 = dp(25/3600, 0.050, Lt, Kasp, 1000.0, 1.3e-6)
    P(f"    L {Lt:4.1f} m: Qmax {lo:5.1f} m3/h (A4 23,8/20,9/19,8) ; a 25 m3/h v {d25[1]:.2f} m/s dp {(d25[0]+9.8e3)/1e3:.1f} kPa")
    if Lt == 12.0:
        for lim in (40e3, 80e3):
            a, b = 1.0, 60.0
            for _ in range(50):
                m = (a+b)/2; d_ = dp(m/3600, 0.050, Lt, Kasp, 1000.0, 1.3e-6)[0] + 9.8e3
                a, b = (m, b) if d_ < lim else (a, m)
            P(f"      (L 12 m, aspiracion admisible {lim/1e3:.0f} kPa: Qmax {a:.1f} m3/h)")
P(f"  nota: aun con 40 kPa admisibles el caudal supera 14,1 m3/h -> 10.3.5 cumple con holgura (>= 1,2x en el peor caso)")
Kem = 0.5 + 3*0.3 + 1.0 + 2.0
for Q in (25.0, 35.0, 51.5):
    d_, v_, Re_, f_ = dp(Q/3600, 0.066, 3.0, Kem, rho_sw, 1.0e-6)
    P(f"  emergencia DN65 L 3 m K {Kem:.1f}: {Q} m3/h v {v_:.2f} m/s dp {d_/1e3:.1f} + estatica 0,7 m {rho_sw*g*0.7/1e3:.1f} = {(d_+rho_sw*g*0.7)/1e3:.1f} kPa")
lo, hi = 1.0, 80.0
for _ in range(50):
    m = (lo+hi)/2; d_ = dp(m/3600, 0.066, 3.0, Kem, rho_sw, 1.0e-6)[0] + rho_sw*g*0.7
    lo, hi = (m, hi) if d_ < 40e3 else (lo, m)
P(f"  caudal max. por DN65 con depresion <= 40 kPa [EST] = {lo:.1f} m3/h (A4 43)")
P(f"  manguera DN100 rota: Q = Cd A sqrt(2 g h), h 0,38 m, Cd 0,6 / 0,62: {0.6*math.pi/4*0.1**2*math.sqrt(2*g*0.38)*3600:.1f} / {0.62*math.pi/4*0.1**2*math.sqrt(2*g*0.38)*3600:.1f} m3/h (A4 48,2 = Cd 0,62: orificio de borde vivo)")
Qb = 1.0*math.pi/4*0.1**2*math.sqrt(2*g*0.38)*3600
P(f"      con Cd 1,0: {Qb:.1f} m3/h ; en 60 s {Qb/60:.2f} m3 ; con Cd 0,6 {0.6*Qb/60:.2f} m3 -> A4 usa Cd 0,62 (reproducido); con Cd 1,0 (tubo roto sin contraccion) seria cota superior 77 m3/h")
# ------------------------------------------------------------------ 4. incendio
P("\n== A7 C5-V4: bombas de incendio 25 m3/h a 350 kPa y banco ==")
Qf = 12.5/3600
Cd = 0.97; dp_n = 250e3
An = Qf/(Cd*math.sqrt(2*dp_n/1000.0)); dn = math.sqrt(4*An/math.pi)
P(f"  boquilla 12,5 m3/h a 250 kPa (Cd {Cd}): Ø {dn*1000:.1f} mm (A4 14,4)")
dh, vh, Reh, fh = dp(Qf, 0.038, 15.0, 0.0, 1000.0, 1.0e-6, 0.0015e-3)
P(f"  manguera Ø38 x 15 m a 12,5 m3/h: v {vh:.2f} m/s ; dp con rugosidad lisa {dh/1e3:.1f} kPa ; con eps 0,5 mm (lona/goma) {dp(Qf,0.038,15.0,0.0,1000.0,1.0e-6,0.5e-3)[0]/1e3:.1f} kPa ; con eps 1,5 mm {dp(Qf,0.038,15.0,0.0,1000.0,1.0e-6,1.5e-3)[0]/1e3:.1f} kPa (A4 59)")
dc, vc, Rec, fc = dp(25.0/3600, 0.066, 12.0, 0.0, 1000.0, 1.0e-6, 0.05e-3)
P(f"  colector DN65 12 m a 25 m3/h: v {vc:.2f} m/s dp friccion {dc/1e3:.1f} kPa (A4 19 con accesorios) ; elevacion 2,1 m = {1000*g*2.1/1e3:.1f} kPa ; valvulas/lanza 15 kPa")
for dhose in (32.0, 59.0, 90.0):
    ptot = 250 + dhose + 19 + 21 + 15
    P(f"  presion de bomba con manguera {dhose:.0f} kPa: {ptot:.0f} kPa")
ph = 25.0/3600*350e3
P(f"  potencia hidraulica 25 m3/h x 350 kPa = {ph:.0f} W (A4 2431)")
for eta in (0.65, 0.55):
    Pe = ph/eta; I = Pe/24
    P(f"  eta {eta}: eje {Pe/1e3:.2f} kW ; (A4 usa eta bomba como global bomba+motor, sin eta de motor DC separada) -> corriente a 24 V {I:.0f} A ; a 22 V {Pe/22:.0f} A")
for etam in (0.85, 0.80):
    for eta in (0.65, 0.55):
        Pe = ph/(eta*etam); P(f"    con motor DC eta {etam}: bomba {eta}: {Pe/1e3:.2f} kW elec. = {Pe/24:.0f} A a 24 V ; {Pe/22:.0f} A a 22 V")
P("  Autonomia del banco 2 x 12 V 150 Ah (SERIE = 24 V 150 Ah; no 300 Ah), Peukert t = H (C/(I H))^n, H = 20 h:")
for I in (183.0, 217.0, 236.0, 255.0):
    row = []
    for n in (1.05, 1.1, 1.2, 1.3):
        t = 20*(150/(I*20))**n; row.append(f"n {n}: {t*60:4.0f} min")
    P(f"    I {I:.0f} A ({I/150:.2f} C): " + " | ".join(row) + f" ; 'util 98 Ah' de A4 -> {98/I*60:.0f} min")
n_eq = lambda I, t_min: math.log(t_min/60/20)/math.log(150/(I*20))
P(f"  exponente de Peukert implicito en la cifra de A4: 32 min a 183 A -> n = {n_eq(183, 32):.3f} ; 27 min a 217 A -> n = {n_eq(217, 27):.3f} (tipico plomo-acido 1,1-1,3; AGM 1,05-1,15) ; para 30 min a 217 A haria falta n <= {n_eq(217, 30):.3f}")
P(f"  capacidad necesaria para 30 min a 217 A con n 1,2: C tal que 20 (C/(217x20))^1,2 = 0,5 h -> C = {217*20*(0.5/20)**(1/1.2):.0f} Ah ; n 1,1 -> {217*20*(0.5/20)**(1/1.1):.0f} Ah ; n 1,3 -> {217*20*(0.5/20)**(1/1.3):.0f} Ah (por bateria en serie: igual)")
P(f"  carga: 98 Ah / 20 A = {98/20:.1f} h (A4 ~5 h) ; cable 70 mm2 Cu 1 m ida+vuelta a 217 A: R = {0.0172*2/70*1000:.3f} mOhm -> caida {217*0.0172*2/70:.3f} V")
# ------------------------------------------------------------------ 5. venteo / rebose
P("\n== A7 C5-V5: llenado, venteo y rebose vs columna de C3 ==")
rho_go, nu_go = 850.0, 4.0e-6
zt, zb = 1.857, 3.077
Kv, Lv = 3.3, 1.9
est = rho_go*g*(zb-zt)
P(f"  estatica hasta la boca: ({zb} - {zt}) = {zb-zt:.3f} m x 850 x g = {est/1e3:.2f} kPa (A4 10,2)")
for nm, di in (("DN50 DI 52", 0.052), ("DN65 DI 66", 0.066), ("DN80 DI 80", 0.080)):
    for Ql in (250.0, 125.0):
        d_, v_, Re_, f_ = dp(Ql/1000/60, di, Lv, Kv, rho_go, nu_go)
        P(f"  {nm} {Ql:.0f} L/min: v {v_:.2f} m/s dp {d_/1e3:.2f} kPa -> total {(d_+est)/1e3:.1f} kPa -> columna z {zt+(d_+est)/(rho_go*g):.2f} m")
P(f"  llenado DN50 DI 52 a 250 L/min: v {250/1000/60/(math.pi/4*0.052**2):.2f} m/s (A4 1,96) ; relacion de areas venteo/llenado DN65 = {(66/52)**2:.2f}")
P("  ABS 3-2-2/9.1 (texto local l. 2998-3026): h = mayor de (1) 2/3 de (tapa -> rebose) sobre la tapa, (2) 2/3 hasta la cubierta principal, (3) >= max(0,01 L + 0,15; 0,46) sobre la tapa; pt = mayor de N3 h y rho g (1+0,5 nxx) h2:")
N3 = 9.8; zdeck = 2.46; Lr = 19.58
for zv in (2.93, 3.077):
    p1 = zt + 2/3*(zv-zt); p3 = zt + max(0.01*Lr+0.15, 0.46)
    for zinf in (0.2, 1.0, 1.6, 1.857):
        p2 = zinf + 2/3*(zdeck-zinf)
        hh = max(p1, p2, p3) - zinf; h2 = zt - zinf
        a = N3*hh; b = 10.05*(1+0.5*1.0)*h2
        P(f"    z_vent {zv}: z_inf {zinf}: p1 {p1:.3f} p2 {p2:.3f} p3 {p3:.3f} -> h {hh:.3f} m ; N3 h = {a:.1f} kN/m2 ; 2.a ecuacion (nxx 1,0) {b:.1f} -> pt {max(a,b):.1f}")
P(f"  altura de proyecto: z_vent 2,93 -> {zt+2/3*(2.93-zt):.3f} m (la que usa C3: c3_abs_regla.p_tanque z_vent=2.93) ; z_vent 3,077 -> {zt+2/3*(3.077-zt):.3f} m (A3/A4 citan 2,67: es la de 3,077)")
P(f"  prueba ABS 3-7-1 Tabla 1 (tanque profundo): mayor de tope del rebose (z {zb}) o 2,4 m sobre la tapa (z {zt+2.4:.3f}) -> columna de prueba z {max(zb, zt+2.4):.3f} m > columna de rebose {zt+12.8e3/(rho_go*g):.2f} m")
# ------------------------------------------------------------------ 6. escape
P("\n== A7 C5-V6: escape humedo DN250 ==")
mdot = 0.903 + 0.0325
for T, nm in ((363.15, "90 C (mezcla)"), (773.15, "500 C (seco, tras turbina)")):
    rhog = 101325/(287*T) * 1.0  # aire
    Qg = mdot/rhog
    P(f"  gas {mdot:.3f} kg/s a {nm}: rho {rhog:.3f} kg/m3 -> {Qg:.2f} m3/s")
rho90 = 101325/(287*363.15); Qg = mdot/rho90
Qv = Qg + 15/3600   # + vapor: se desprecia aqui (conservador menor)
for nm, di in (("DN200 DI 203", 0.203), ("DN250 DI 254", 0.254)):
    v = Qg/(math.pi/4*di**2); q = 0.5*rho90*v*v
    # friccion monofasica gas 90 C: Re
    mu = 2.1e-5; Re = rho90*v*di/mu; f = colebrook(Re, 0.1e-3/di)
    Lt = 8.1; K = 6.1
    dpf = (f*Lt/di)*q; dpk = K*q
    P(f"  {nm}: v {v:.1f} m/s q {q:.0f} Pa ; Re {Re:.2e} f {f:.4f} ; friccion monofasica ({Lt} m) {dpf:.0f} Pa + K {K} = {dpk:.0f} Pa -> {(dpf+dpk)/1e3:.2f} kPa ; con mezcla bifasica x2-3: {2*(dpf+dpk)/1e3:.1f}-{3*(dpf+dpk)/1e3:.1f} kPa [A4 2,1 (DN250) / 5,1 (DN200)] ; columna de agua en el riser 0,95 m = {1025*g*0.95/1e3:.2f} kPa")
P(f"  a ralenti: caudal de gas ~1/10 -> friccion despreciable ; columna de agua acumulada 0,95 m x 100 % = {1025*g*0.95/1e3:.2f} kPa ; x 50 % = {0.5*1025*g*0.95/1e3:.2f} kPa (A3 cota fisica 9,5-9,6 kPa; A4 6,7 con 50 %) ; limite D16 [NV, tipico 10 kPa] -> sin margen si el riser se llena")
P(f"  calor al escape ~31 % del combustible = {0.31*1405:.0f} kW ; 500 -> 90 C: m cp dT = {mdot*1.1*(500-90):.0f} kW (cp gas 1,1 kJ/kgK; A4 422) ; agua minima (25 -> 80 C, sin evaporar) = {mdot*1.1*410/(4.0*55)*3600/1000:.2f} m3/h (A4 6,6)")
P(f"  (si se evapora parte del agua: calor latente 2 257 kJ/kg: {mdot*1.1*410/2257*3600/1000*1000:.0f} kg/h solo evaporando -> minimo muy inferior)")
# ------------------------------------------------------------------ 7. descargas
P("\n== A7 C5-V7: descargas del espejo ==")
for z, y, T in ((1.75, 0.46, 1.014), (1.75, 0.50, 1.014), (1.90, 0.75, 1.014), (1.75, 0.46, 0.9703), (2.90, 1.40, 0.9703)):
    P(f"  boca z {z} |y| {y}: tg(phi) = (z - T)/|y| con T {T} -> {math.degrees(math.atan((z-T)/y)):.1f} grados (aprox. de cuerpo rigido sin forma de casco; el motor de A7 da el valor real)")
for zf in (1.72, 2.01):
    P(f"  flotacion de averia final en el espejo {zf} m: boca z 1,75 -> {'sumergida' if zf > 1.75 else 'sobre'} ({(zf-1.75)*100:+.0f} cm) ; z 1,90 -> {'sumergida' if zf > 1.90 else 'sobre'} ({(zf-1.90)*100:+.0f} cm) ; boca de escape z 2,90 -> sobre ({(zf-2.90)*100:+.0f} cm)")
open(os.path.join(H, "salida", "c5_04_sistemas.txt"), "w").write("\n".join(L))
