"""A7 C5 v3.1: recalculo INDEPENDIENTE (sin importar modulos de A3/A4) de: (1) presion de las motobombas de incendio, (2) ventilacion de E3 (3 %; areas netas vs brutas),
(3) temperatura de superficie del escape aislado y calentamiento de tubos de combustible a 0,03-0,05 m, (4) contrapresion del escape y waterlift, (5) holguras de cruces z 2,26.
Datos de entrada rotulados. Sin regresiones (R2 n/a). [EST] +-30 %, [NV] no verificado, [REF] orden de magnitud."""
import math, os, sys, json, csv
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H, "..", ".."))
g = 9.80665; L = []
def P(s=""): print(s); L.append(s)
def colebrook(Re, rel):
    if Re < 2300: return 64.0/Re
    f = 0.02
    for _ in range(80): f = (-2*math.log10(rel/3.7 + 2.51/(Re*math.sqrt(f))))**-2
    return f
nu = 1.0e-6; rho = 1025.0   # agua de mar (A4 usa 1000-1025: diferencia <3 %)
# ---------------------------------------------------------------- 1. incendio
P("== 1. Motobombas BI1/BI2: presion de descarga necesaria (HSC 7.7.5.4: 2 bocas, 25 m3/h; la presion en lanza 250 kPa es criterio de A4 [NV]) ==")
dn = 0.0144; An = math.pi/4*dn**2
for cd in (1.0, 0.97, 0.95):
    Q1 = cd*An*math.sqrt(2*250e3/rho)*3600; P(f"  boquilla Ø14,4 a 250 kPa, Cd {cd}: {Q1:.2f} m3/h por chorro ; 2 chorros {2*Q1:.1f} m3/h (A4 12,7 / 25,4)")
def hose(Q, Dh=0.038, Lh=15.0, eps=0.05e-3):
    A = math.pi/4*Dh**2; v = Q/3600/A; Re = v*Dh/nu; f = colebrook(Re, eps/Dh); return f*Lh/Dh*rho*v*v/2, v
def colect(Q, DI, Lc, K, eps=0.05e-3):
    A = math.pi/4*DI**2; v = Q/3600/A; Re = v*DI/nu; f = colebrook(Re, eps/DI); return (f*Lc/DI + K)*rho*v*v/2, v
res = {}
for nombre, eps_h in (("manguera lisa (eps 0,05 mm)", 0.05e-3), ("manguera rugosa (eps 0,5 mm)", 0.5e-3)):
    ph, vh = hose(12.7, eps=eps_h)
    for DI in (0.066, 0.070):
        for Lc in (17.0, 18.0):
            for Kt, kv in ((4.0, 2.0), (6.0, 3.0)):     # K de accesorios del colector (T, codos, aisladoras) ; K de la valvula del hidrante (sobre la v de DN40)
                pc, vc = colect(25.4, DI, Lc, Kt); Av = math.pi/4*0.040**2; vv = 12.7/3600/Av; pv = kv*rho*vv*vv/2
                el = 1.85*rho*g
                tot = 250e3 + ph + pc + el + pv
                res[(nombre, DI, Lc, Kt)] = tot/1e3
                P(f"  {nombre:30s} DI {DI*1000:.0f} Lc {Lc:.0f} m K {Kt:.0f}/{kv}: lanza 250 + manguera {ph/1e3:5.1f} (v {vh:.2f}) + colector {pc/1e3:5.1f} (v {vc:.2f}) + elevacion 1,85 m {el/1e3:4.1f} + valvula {pv/1e3:4.1f} = {tot/1e3:5.1f} kPa")
vals = np.array(list(res.values())); P(f"  RANGO de presion necesaria: {vals.min():.0f} - {vals.max():.0f} kPa (A4 362-366; A3 355-360) ; 380 kPa especificado: margen {(380/vals.max()-1)*100:+.1f} % sobre el maximo, {(380/vals.min()-1)*100:+.1f} % sobre el minimo")
for pl in (200e3, 250e3, 300e3):
    ph, _ = hose(12.7*math.sqrt(pl/250e3)); pc, _ = colect(25.4*math.sqrt(pl/250e3), 0.066, 18.0, 5.0)
    P(f"  sensibilidad a la presion en lanza {pl/1e3:.0f} kPa (Q {2*12.7*math.sqrt(pl/250e3):.1f} m3/h): total ~ {(pl+ph+pc+1.85*rho*g+0.7*(7.8e3))/1e3:.0f} kPa [solo orden: la HSC no fija 250 kPa en lanza]")
for eta in (0.55, 0.5, 0.45):
    Ph = 25/3600*380e3; P(f"  potencia hidraulica 25 m3/h x 380 kPa = {Ph:.0f} W ; eje (eta {eta}) = {Ph/eta/1e3:.2f} kW ; motor 7-8 kW: reserva {(7.0*0.95/(Ph/eta/1e3)-1)*100:.0f} % [EST]")
P(f"  tanque 15 L a 1,7 L/h: {15/1.7:.1f} h ; consumo a 270 g/kWh y eje 5,3 kW = {5.3*0.27/0.84:.2f} L/h")
# ---------------------------------------------------------------- 2. ventilacion
P("\n== 2. Ventilacion de E3 (criterio 3 % del combustible como calor a E3; dT 20 K [REF]) ==")
Lh_mcr = 551*0.215/0.85; PCI = 42700.0
Ef = Lh_mcr*0.85*PCI/3600; P(f"  energia del combustible por motor al MCR: {Lh_mcr:.1f} L/h x 0,85 x 42 700 kJ/kg / 3600 = {Ef:.0f} kW (A4 1 405)")
for fr in (0.02, 0.03, 0.04, 0.05):
    Q = fr*Ef*2; V = Q/(1.006*20)/1.2*3600; P(f"  {fr*100:.0f} %: calor {Q:.0f} kW -> {V:.0f} m3/h (dT 20 K) ; entrada neta a 4 m/s {V/3600/4:.3f} m2 ; salida a 6 m/s {V/3600/6:.3f} m2")
V3 = 0.03*Ef*2/(1.006*20)/1.2*3600
for dT in (12, 15, 20, 25):
    P(f"  3 % con dT {dT} K: {0.03*Ef*2/(1.006*dT)/1.2*3600:.0f} m3/h ; entrada 4 m/s {0.03*Ef*2/(1.006*dT)/1.2/4:.2f} m2   [dT admisible local sobre exterior: NV]")
P(f"  aire de combustion 2 motores (A4 2 755 m3/h c/u, 6,0 kg/s/MW x P): {2*6.0*551/3600/1.2*3600:.0f} m3/h = {2*6.0*551/3600/1.2*3600/V3*100:.0f} % del caudal total (sale por el escape: la salida minima fisica es el resto)")
Vr = V3/3600
toma_b = 0.95*0.66; sal_b = 0.33
for eta_l in (1.0, 0.7, 0.6, 0.5):
    tn = 2*toma_b*eta_l; sn = 2*sal_b*eta_l
    P(f"  area libre {eta_l*100:.0f} % : toma 2 x {toma_b:.3f} = {2*toma_b:.3f} bruta -> {tn:.3f} neta -> {Vr/tn:.2f} m/s (4,0 de criterio ; req. 0,87) {'CUMPLE' if tn>=0.87 else 'NO'} | salida 2 x {sal_b} = {2*sal_b:.2f} bruta -> {sn:.3f} neta -> {Vr/sn:.2f} m/s (6,0 ; req. 0,58) {'CUMPLE' if sn>=0.58 else 'NO'} ; minimo fisico (sin aire de combustion) {(Vr-2*6.0*551/3600/1.2)/6:.2f} m2")
P(f"  con A3 'antes' (0,437 c/u): bruta 0,874 -> neta 70 % = {0.874*0.7:.3f} m2 -> {Vr/(0.874*0.7):.2f} m/s")
P(f"  opcion A3 salida z 3,55-3,99: 0,418 bruta c/u -> neta 70 % {2*0.418*0.7:.3f} m2 ; v {Vr/(2*0.418*0.7):.2f} m/s (>= 0,58: {'CUMPLE' if 2*0.418*0.7>=0.58 else 'NO'})")
P(f"  salida bruta necesaria para 0,58 neta con 70 %: {0.58/0.7:.3f} m2 total = {0.58/0.7/2:.3f} m2 c/u (A3 0,33 y opcion 0,418)")
# ---------------------------------------------------------------- 3. termica escape
P("\n== 3. Escape humedo aislado DN250 (DI 254 + 20 mm aislacion + camisa: OD 0,30): temperatura de superficie y calentamiento de tuberias a 0,03-0,05 m ==")
sig = 5.670e-8
def h_nat(Ts, Ta, D, eps):
    Tf = (Ts+Ta)/2+273.15; beta = 1/Tf; nu_a = 1.6e-5*(Tf/300)**1.7; al = 2.2e-5*(Tf/300)**1.7; k = 0.026*(Tf/300)**0.8; Pr = 0.71
    Ra = g*beta*abs(Ts-Ta)*D**3/(nu_a*al); Nu = (0.6 + 0.387*Ra**(1/6)/(1+(0.559/Pr)**(9/16))**(8/27))**2   # Churchill-Chu cilindro horizontal
    hc = Nu*k/D; hr = eps*sig*((Ts+273.15)**4-(Ta+273.15)**4)/(Ts-Ta); return hc, hr
r1, r2 = 0.130, 0.150
def sup(Ti, Ta, kfun, eps, tol=1e-3):
    Ts = Ta + 0.3*(Ti-Ta)
    for _ in range(200):
        km = kfun((Ti+Ts)/2); Rins = math.log(r2/r1)/(2*math.pi*km)
        hc, hr = h_nat(Ts, Ta, 2*r2, eps); Rext = 1/((hc+hr)*2*math.pi*r2)
        Tn = Ta + (Ti-Ta)*Rext/(Rins+Rext)
        if abs(Tn-Ts) < tol: break
        Ts = 0.5*Ts + 0.5*Tn
    q = (Ti-Ts)/Rins; return Ts, q, Rins, Rext, hc, hr
k_lana = lambda Tm: 0.040 + 0.00018*(Tm-50)     # lana mineral / roca [EST: 0,045 a 100 C, 0,08 a 300 C]; ficha NV
for eps in (0.3, 0.9):
    for Ta in (40, 50):
        Ts, q, Ri, Re_, hc, hr = sup(90, Ta, k_lana, eps)
        P(f"  NORMAL gas+agua 90 C, ambiente E2 {Ta} C, eps camisa {eps}: superficie {Ts:.1f} C ; perdida {q:.0f} W/m ; R_ins {Ri:.2f} R_ext {Re_:.2f} (h conv {hc:.1f} + rad {hr:.1f}) (A4 54-61 C ; 59-72 W/m)")
for eps in (0.3, 0.9):
    Ts, q, Ri, Re_, hc, hr = sup(500, 50, k_lana, eps)
    P(f"  FALLA de inyeccion (gas seco 500 C [NV]), ambiente 50 C, eps {eps}: superficie {Ts:.0f} C ; {q:.0f} W/m (A4 186 C) ; limite de superficie tipico 220 C [NV, no esta en fuentes/]")
for kfac in (1.5, 2.0):
    Ts, q, *_ = sup(500, 50, lambda Tm: k_lana(Tm)*kfac, 0.9); P(f"  FALLA con k de aislacion x {kfac} (sensibilidad): superficie {Ts:.0f} C")
# tubo de combustible Ø22 a distancia gap del escape: balance radiativo+conv sobre el tubo
def tubo(Ts_sup, Ta, gap, eps_t=0.4):
    D = 0.022; Rc = 0.150                      # radio exterior del escape aislado
    # factor de vista tubo->cilindro caliente (tubo paralelo a distancia gap del cilindro de radio Rc): aprox. por angulo subtendido de la superficie vista
    d = Rc + gap + D/2; F = (1/math.pi)*(math.asin(Rc/d)*1.0)     # F para un cilindro pequeno frente a cilindro grande: ~ (angulo/pi)
    T = Ta
    for _ in range(100):
        hc, hr0 = h_nat(T+5.0, Ta, D, eps_t); hr_loss = 4*eps_t*sig*(Ta+273.15+ (T-Ta)/2)**3
        qin = F*eps_t*sig*((Ts_sup+273.15)**4 - (T+273.15)**4)       # absorbe radiacion del escape
        qout = (hc + hr_loss)*(T-Ta)
        T += 0.2*(qin-qout)/(hc+hr_loss)
    return T, F
for Ts_, tag in ((61.0, 'normal (61 C)'), (186.0, 'falla (186 C)')):
    for gap in (0.030, 0.050):
        T, F = tubo(Ts_, 50.0, gap); P(f"  tubo Ø22 INOX quieto a {gap*1000:.0f} mm de superficie {tag}: F {F:.2f} ; T pared {T:.1f} C (+{T-50:.1f} K s/ambiente 50 C ; solo radiacion + conveccion natural, aire ambiente no calentado) (A4: +3,4 / +49,7 K a 30 mm con aire local calentado)")
P("  flujo de combustible 600 L/h x 2000 J/kgK x 0,85: sube < 0,01 K por metro de cruce (A4) -> verificado orden de magnitud: potencia absorbida <= 2 W/m / (140 g/s x 2000) = {:.1e} K/m".format(2.0/(600/3600*0.85*2000)))
P("  punto de inflamacion del gasoil > 60 C [HSC 7.5.6 >= 35 C: dato A4 'V-local' reportado] ; autoignicion 225-250 C [NV] ; superficie normal 54-61 C: es un gotero SOBRE el escape (los cruces van por ENCIMA): condicion A4-249 (tramos continuos, camisa estanca) es la que cuenta.")
# ---------------------------------------------------------------- 4. contrapresion
P("\n== 4. Contrapresion del escape humedo DN250 con waterlift (plena carga y ralenti) [EST +-40 %; ficha D16 NV] ==")
mgas = 0.94; T = 90+273.15; M = 0.029
rho_g = 101325*M/(8.314*T); Vg = mgas/rho_g; D = 0.254; A = math.pi/4*D**2; v = Vg/A
P(f"  gas+aire a 90 C: rho {rho_g:.3f} kg/m3 ; {Vg:.3f} m3/s (A4 1,06 con vapor/spray) ; v {v:.1f} m/s en DI 254 ; q = {rho_g*v*v/2:.0f} Pa")
for Vq, nm in ((Vg, 'gas seco'), (1.06, 'con vapor/spray (A4)')):
    v_ = Vq/A; q = rho_g*v_*v_/2; f = colebrook(v_*D/1.6e-5, 0.1e-3/D)
    for Ktot, lbl in ((3.4, 'K accesorios 3,4'), (5.0, 'K accesorios 5,0')):
        for Kw in (2.1, 3.0):
            dp_ = (f*7.56/D + Ktot + Kw)*q
            P(f"  {nm:22s} f {f:.4f} (L 7,56 m): fric {f*7.56/D*q:.0f} Pa + accesorios ({lbl}) {Ktot*q:.0f} + waterlift K {Kw} {Kw*q:.0f} = {dp_/1e3:.2f} kPa (monofasico)")
P("  flujo bifasico (gas + 15-20 m3/h de agua inyectada): factor 1,5-2,5 sobre el monofasico (Lockhart-Martinelli, orden de magnitud) -> plena carga ~1,7-6 kPa ; A4 2,4-2,7 / A3 2,3-2,8 caen dentro del rango [EST]")
zw = (1.70+2.12)/2
for zb in (2.90,):
    for frac in (0.5, 1.0):
        col = (zb - zw)*frac; P(f"  RALENTI: columna de agua del riser desde el eje del waterlift ({zw:.2f}) hasta la boca ({zb}) al {frac*100:.0f} % de llenado: {col:.2f} m = {col*1025*g/1e3:.1f} kPa (agua de mar 1025) / {col*1000*g/1e3:.1f} (agua dulce) ; A4 4,8-9,6 ; A3 4,9-9,9")
Ar = math.pi/4*0.254**2
P(f"  volumen de reflujo del riser DN250 (z {zw:.2f} -> 2,90): {Ar*(2.90-zw)*1000:.0f} L ; waterlift 111 L con 45 L de agua normal (41 %): volumen libre {111-45.4:.0f} L ; reflujo + agua normal = {Ar*(2.90-zw)*1000+45.4:.0f} L -> {'cabe' if Ar*(2.90-zw)*1000+45.4<111 else 'NO cabe'} ({111-(Ar*(2.90-zw)*1000+45.4):.0f} L de holgura) [EST: solo el riser; el tubo horizontal drena hacia popa por la pendiente 0,01]")
P(f"  waterlift: V = pi/4 x 0,42^2 x 0,80 = {math.pi/4*0.42**2*0.8*1000:.1f} L ; chapa 38 kg: area {38/(7.9*0.003*1000):.1f} m2 con e 3 mm / e 2 mm {38/(7.9*0.002*1000):.1f} m2 (Ø420x800 con tapas = {math.pi*0.42*0.8+2*math.pi/4*0.42**2:.2f} m2 -> e {38/(7900*(math.pi*0.42*0.8+2*math.pi/4*0.42**2))*1000:.1f} mm inox/acero; si aluminio 2,7: {38/(2700*(math.pi*0.42*0.8+2*math.pi/4*0.42**2))*1000:.1f} mm)")
# ---------------------------------------------------------------- 5. cruces z 2,26
P("\n== 5. Cruces de tuberias por encima del escape (z 2,26) y cielo: holguras (geometria de c5_rutas/c5_modelo como DATO; cielo = zd(x) - 0,15 [convencion A3]) ==")
sys.path.insert(0, os.path.join(H, "..", "v14")); sys.path.insert(0, os.path.join(H, "..", "c1"))
import a7v14 as V14
cas = V14.CascoT(801); xs = np.array(cas.x); zd = np.array(cas.S["zd"])
zcub = lambda x: float(np.interp(x, xs, zd))
def zesc(x): return 2.00 + 0.0108*(x-0.15) if False else 2.00 + 0.0685*(x-0.15)/(6.50-0.15)     # eje del escape: lineal de (0,15; 2,00) a (6,50; 2,0685)
cases = [("L_X x 3,18 (y -0,64..: sobre y 1,00 a x 3,5)", 3.50, 2.26, 0.010), ("L_X x 3,18", 3.18, 2.26, 0.010), ("L_TS x 3,50 y 0,74", 3.50, 2.26, 0.010),
         ("F_X_S x 4,63", 4.63, 2.26, 0.011), ("F_X_S x 5,32 (y 2,05: no cruza el escape)", 5.32, 2.25, 0.011), ("F_X_R x 4,38", 4.38, 2.26, 0.011)]
for nm, x, zc_, r in cases:
    top = zesc(x) + 0.15; cielo = zcub(x) - 0.15
    P(f"  {nm:44s}: escape eje {zesc(x):.4f} tope {top:.4f} ; caño z {zc_} r {r*1000:.0f} mm -> al escape {1000*(zc_-r-top):6.1f} mm ; al cielo (zd {zcub(x):.3f} -0,15 = {cielo:.3f}) {1000*(cielo-(zc_+r)):6.1f} mm ; altura libre bajo el caño sobre piso E2 0,90: {zc_-r-0.90:.3f} m")
# horizontal: L_TS a y 0,74 vs borde del escape (y 0,85)
P(f"  L_TS bajada a y 0,74: borde del escape aislado a y 0,85: holgura horizontal {1000*(0.85-0.74-0.010):.0f} mm ; L_X baja a y 1,30 (borde del escape 1,15): {1000*(1.30-1.15-0.010):.0f} mm")
P(f"  rango para holgura 0,030-0,050: {'>= 0,05 m en los 4 cruces (A3-253: 0,051-0,067)' }")
zesc_alt = [(x, zesc(x)) for x in (3.18, 3.5, 4.38, 4.63)]
open(os.path.join(H, "salida", "c5_08_sistemas_v3.txt"), "w").write("\n".join(L))
