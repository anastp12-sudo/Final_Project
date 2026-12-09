# -*- coding: utf-8 -*-
"""C4.2 (A4, revision de A3-211): recalculo INDEPENDIENTE de la geometria de luces COLREG 72 (Anexo I, texto internacional segun F65), mastil 8,05/8,15,
sectores/apantallamientos, sector vertical con asiento dinamico, viento, peso/centro del mastil nuevo, frecuencia propia y tension en el pie del mastil.
Entradas: casco.py (A3, solo lectura), arreglo_general.json (A3), c1_motor/c1_geom.py (area de viento), F65. Las posiciones de luces son las PROPUESTAS de A3-211 (se verifican, no se toman como resultado).
Sin regresiones (R2 n/a): reglas, geometria y fisica elemental. [EST] = estimacion; [NV] = texto IMO no verificado (F65: paráfrasis cruzada de 3 fuentes).
Reproducir: cd calculos/agente4 && python3 c4_rev_a3_luces.py  -> c4_salida/c4_rev_luces.txt, c4_rev_luces.json"""
import json, math, os, sys
from c4_comun import *
HERE4 = os.path.dirname(os.path.abspath(__file__))
import numpy as np
o = Out('c4_rev_luces.txt'); R = {}
A = json.load(open(os.path.join(HERE4, '..', 'agente3', 'salida_c04', 'arreglo_general.json')))
c = C.Casco(); zd = lambda x: float(c.zd(x))
BOA = 6.00 + 2*A['cubierta']['cinton']['espesor_exterior']
Z_ROOF = A['cubierta']['techo']['z']; RAIL = A['cubierta']['pasamanos']['altura']
XM, ZB = A['cubierta']['mastil']['x'], A['cubierta']['mastil']['z_base']
# luces de A3-211 (id: x, y, z)
L = dict(L1=(8.30, 0, 9.15), L2=(8.30, 0, 8.65), L3=(8.30, 0, 6.55), L8=(8.30, 0, 7.10), L4=(8.00, 1.55, 6.30), L5=(8.00, -1.55, 6.30), L6=(0.40, 0, 3.75), L7=(0.40, 0, 4.75), L9=(12.80, 0, 6.25))
o('== A4 revisa A3-211: luces COLREG (recalculo independiente) ==')
o(f'Cubierta continua bajo el mastil x {XM}: z = {zd(XM):.3f} m ; manga maxima con cinton BOA = {BOA:.2f} m (Regla 3: "breadth" = manga maxima).')
# 1. mastil 8,05 / 8,15
o('\n-- 1. Reconciliacion del tope del mastil --')
for nm, z in (('JSON 8,05', 8.05), ('encargo 8,15', 8.15)):
    h = z - zd(XM); o(f'  {nm}: luz de tope (a la cota del tope) a {h:.3f} m s/cubierta; exigido max(6,00; B): B 6,00 -> 6,00 ; BOA -> {BOA:.2f}  => faltan {6.0-h:.2f} / {BOA-h:.2f} m  NO CUMPLE')
o(f'  Origen del 0,10 m: techo 5,15 (v6) vs 5,05 (v10+) + 3,0 m de palo: coincide con A3 (A3-33/35). Ambas cotas son anteriores a la verificacion COLREG y quedan SUPERADAS por A3-211 (tope 9,25).')
h1 = L['L1'][2] - zd(XM); R['h_L1'] = h1
o(f'  L1 propuesta z {L["L1"][2]:.2f}: {h1:.3f} m s/cubierta >= {BOA:.2f} (BOA) -> margen {h1-BOA:+.3f} m ({(h1/BOA-1)*100:.1f} %); con B 6,00: {h1-6.0:+.3f} m.  Tolerancia de construccion [EST] +-0,05 m: sigue cumpliendo.')
o(f'  Sensibilidad: si el cinton final fuera 0,35 m (BOA 6,70) el margen seria {h1-6.70:+.3f} m (limite: cinton <= {(h1-6.0)/2*1000:.0f} mm por banda). Reglas: mantener el tope en 9,25 como minimo.')
# 2. separaciones verticales
o('\n-- 2. Separaciones verticales (Anexo I 2) --')
hh = lambda k: L[k][2] - zd(L[k][0])
chk = []
def ck(i, q, req, val, ok, nota=''): chk.append((i, q, req, val, ok)); o(f'  {i} {q:55s} req {req:22s} real {val:26s} {"SI" if ok else "NO"} {nota}')
ck('R01', 'L3 (practico inferior) s/cubierta', '>= 4,00 m', f'{hh("L3"):.3f} m', hh('L3') >= 4.0)
ck('R02', 'L2-L3 separacion', '>= 2,00 m', f'{L["L2"][2]-L["L3"][2]:.2f} m', L['L2'][2]-L['L3'][2] >= 2.0)
ck('R03', 'L1-L8 separacion (2 luces de tope, remolque)', '>= 2,00 m [NV]', f'{L["L1"][2]-L["L8"][2]:.2f} m', L['L1'][2]-L['L8'][2] >= 2.0)
ck('R04', 'costados <= 3/4 h(L1)', f'<= {0.75*h1:.3f} m', f'{hh("L4"):.3f} m', hh('L4') <= 0.75*h1)
ck('R05', 'costados no a proa de L1', f'x <= {L["L1"][0]:.2f}', f'x {L["L4"][0]:.2f}', L['L4'][0] <= L['L1'][0])
ck('R06', 'costados sobre baranda del techo', f'> {Z_ROOF+RAIL:.2f} m', f'{L["L4"][2]:.2f} m', L['L4'][2] > Z_ROOF+RAIL)
d67 = L['L7'][2]-L['L6'][2]
ck('R07', 'L7 (remolque) sobre L6 (popa), separacion', '>= 2,00 m si rige 2(i) [NV]', f'{d67:.2f} m', d67 >= 2.0, '<- A3 usa 1,00 m [PH]')
R['L7_sep'] = d67
o(f'     L7: si el Anexo I 2(i) (>= 2 m entre luces en linea vertical) rige tambien para popa + remolque, L7 debe subir a z {L["L6"][2]+2.0:.2f} (poste de {L["L6"][2]+2.0-zd(0.4):.2f} m s/cubierta en el espejo). Pedido a A2: texto de Regla 24(a)(iii) y Anexo I 2(i). Mientras tanto: adoptar 2,00 m (conservador; costo ~1 kg).')
# 3. Alcances e intensidades
o('\n-- 3. Alcances (Regla 22, L = 21,00 m: 20 <= L < 50) e intensidad minima (Anexo I 8: I = 3,43e6 T D^2 K^-D, T 2e-7 lux, K 0,8) --')
I = lambda D: 3.43e6*2e-7*D**2*0.8**(-D)
o('  tope 5 MN: %.1f cd ; costado/popa/remolque/todo horizonte 2 MN: %.2f cd  (F65: 52 / 4,3) -> A3 correcto (el plan C4.2.1 con 3 MN era incorrecto; la lista de tareas debe corregirse).' % (I(5), I(2)))
R['I5'], R['I2'] = I(5), I(2)
# 4. sectores / apantallamiento
o('\n-- 4. Apantallamientos --')
def brg(a, b): return math.degrees(math.atan2(b[1]-a[1], b[0]-a[0]))   # 0 = proa, + estribor
Dm = 0.16
for nm, src, sec in (('L4 (verde 0..+112,5)', 'L4', (0, 112.5)), ('L5 (roja -112,5..0)', 'L5', (-112.5, 0))):
    for obj, pos in (('mastil', (XM, 0)), ('palo L9', (12.8, 0)), ('antena VHF E', (7.8, 1.4)), ('antena VHF B', (7.8, -1.4))):
        b = brg(L[src], pos); d = math.hypot(pos[0]-L[src][0], pos[1]-L[src][1])
        dentro = sec[0] <= b <= sec[1]
        o(f'  {nm:22s} -> {obj:13s} marcacion {b:7.1f} gr a {d:4.2f} m: {"DENTRO del sector (subtiende %.1f gr)" % (2*math.degrees(math.asin(min(1, 0.08/d)))) if dentro else "fuera del sector: no tapa"}')
# gemelos
d_t = 0.30
a_exact = 2*math.degrees(math.asin(Dm/2/d_t)); a_atan = 2*math.degrees(math.atan(Dm/2/d_t))
o(f'  L2/L3: un farol solo a {d_t:.2f} m del eje del palo (D {Dm:.2f}) queda tapado {a_exact:.1f} gr (A3: {a_atan:.1f} con atan; exacto 2 asin(r/d) = {a_exact:.1f}) > 6 gr (Anexo I 9(b)): gemelos (9(c)) necesarios; con el gemelo opuesto el sector tapado se cubre y no queda sector sin luz.')
sep = 2*d_t; o(f'  Gemelos a {sep:.2f} m: {math.degrees(sep/1852)*60:.2f} minutos de arco a 1 MN (limite del ojo ~1\'): "parecen una" a >= 1 MN [NV criterio exacto 9(c)]; A 0,5 MN se ven separados: aceptable (la distancia de decision de un cruce es > 1 MN).')
R['alpha_gemelo'] = a_exact
# 5. sector vertical
o('\n-- 5. Sector vertical (Anexo I 10: 100 % de -5 a +5 gr; >= 60 % hasta +-7,5 gr) --')
tau_din, tau_est = 3.99, 0.29     # Savitsky acotado a 21 kn (a4_175: 3,99 gr) ; estatico C1 (c1: 0,29 gr)
o(f'  Horizonte visto desde la lampara (eje a 0 gr): estatico {-tau_est:+.2f} gr ; a 21 kn {-tau_din:+.2f} gr (trim {tau_din:.2f} gr por popa -> proa arriba).')
for tilt in (0.0, -2.0):
    m_in = [5.0 - abs(-t - tilt) for t in (tau_est, tau_din)]
    o(f'  Lampara con eje a {tilt:+.1f} gr (proa-abajo = negativo): margen de cabeceo con 100 % de intensidad: estatico {m_in[0]:.1f} gr, 21 kn {m_in[1]:.1f} gr ; con 60 %: {m_in[0]+2.5:.1f} / {m_in[1]+2.5:.1f} gr')
o('  => Con eje horizontal el margen de cabeceo a 21 kn es solo 1,0 gr (A3 lo admite). PROPUESTA A4: base de las lamparas L1/L8 y de los faroles de costado con CUÑA de -2 gr (proa-abajo): margen 3,0 gr a 21 kn y 3,3 gr en reposo (antes 1,0 y 4,7); costo ~0. [NV: que el fabricante admita inclinacion; la optica certificada es de +-5 gr]')
R['margen_cabeceo_sin_cuna'] = 5.0 - tau_din; R['margen_cabeceo_con_cuna'] = 5.0 - abs(-tau_din + 2.0)
# 6. viento (K7 usa 504 Pa)
sys.path.insert(0, os.path.join(HERE4, 'c1_motor'))
import c1_geom as G
o('\n-- 6. Area de viento del mastil nuevo (para K7, 504 Pa) --')
for nm, m in (('C1 actual v14 (1,0 m2 a z 6,2)', (1.0, 6.2)), ('A3: 1,0 m2 a z 7,0', (1.0, 7.0)), ('A4 conservador: 1,5 m2 a z 7,0 (palo +0,19 m2, faroles gemelos, brazos)', (1.5, 7.0))):
    Aw, zc_, Zw, det = G.viento(c, 0.974, 0.29, mastil=m)
    lw1 = 504.0*Aw*Zw/(1000*9.81*34.404)
    o(f'  {nm:70s}: A {Aw:6.2f} m2, Zw {Zw:5.2f} m, lw1 {lw1*100:5.2f} cm (C1)'); R['lw1_'+nm[:3]] = lw1
# 7. mastil: masa, frecuencia, tension
o('\n-- 7. Mastil nuevo: peso, centro, frecuencia propia y tension en el pie [EST; diseño de C3] --')
rho_al, E = 2660.0, 70e9
Do, t = 0.1683, 0.005; Di = Do - 2*t
Aseccion = math.pi/4*(Do**2 - Di**2); I2 = math.pi/64*(Do**4 - Di**4); W = I2/(Do/2)
mpm = Aseccion*rho_al; Lm = 4.20
o(f'  Tubo Al Ø{Do*1000:.1f}x{t*1000:.0f}: {mpm:.2f} kg/m ; palo {Lm:.1f} m = {mpm*Lm:.1f} kg (C0: 3,0 m = {mpm*3.0:.1f} kg) -> +{mpm*1.2:.1f} kg del tramo nuevo')
d_items = [('tramo +1,2 m de palo', mpm*1.2, 8.3, ZB+3.0+0.6), ('articulacion/pie reforzados + 2 riostras', 5.0, 8.3, ZB+0.3), ('faroles gemelos L2/L3 (4), L8, L9, L10 y brazos', 8.0, 8.3, ZB+2.5), ('cable 24 V 6 mm2 extra + conectores', 3.0, 8.3, ZB+1.5)]
mt = sum(i[1] for i in d_items)
for i in d_items: o(f'    {i[0]:50s} {i[1]:5.1f} kg  x {i[2]:.2f} z {i[3]:.2f}')
zc_m = sum(i[1]*i[3] for i in d_items)/mt
o(f'  TOTAL +{mt:.1f} kg [EST +-30 %] en x 8,30, z {zc_m:.2f}: se adopta +25 kg (dato de pesos); respaldo: C0 "navegacion y comunicaciones" 0,150 t a z 5,9 ya incluia palo, radar y luces.')
R['masa_mastil_kg'] = 25.0; R['z_mastil'] = zc_m
# frecuencia: viga en voladizo con masa de punta (radar + faroles) y masa distribuida
EI = E*I2; m_tip = 20.0; m_eff = m_tip + 0.236*mpm*Lm
f1 = 1/(2*math.pi)*math.sqrt(3*EI/(m_eff*Lm**3))
o(f'  Frecuencia propia (voladizo Ø168,3x5, masa de punta 20 kg [EST: radar 12 + luces 8], L 4,2 m): f1 = {f1:.1f} Hz ; excitaciones: eje 770 rpm = 12,8 Hz (1x), palas Z 5 = 64 Hz, motor 1 800 rpm [NV] 30 Hz. f1 < 1x eje: sin resonancia directa, pero 2,5x debajo del eje: slamming (impulsivo) puede excitarlo -> riostras o tubo mayor [C3].')
# tension: viento 50 kn + aceleracion
q = 0.5*1.225*(50*0.5144)**2*1.2
Fm = q*Do*Lm; Mb = Fm*Lm/2 + q*0.3*(Lm-1.0) + q*0.6*(7.6-ZB)   # palo + faroles 0,3 m2 + radar 0,6 m2
Mh = Mb + 0.55*(Fm + q*0.9)
Ma = 0.5*9.81*30.0*2.5     # aceleracion transversal 0,5 g sobre 30 kg a 2,5 m [EST]
sig = (Mh + Ma)/W/1e6
o(f'  Viento 50 kn (q = {q:.0f} Pa con Cd 1,2): momento en el pie {Mb/1e3:.2f} kN m (en la articulacion, +0,55 m: {Mh/1e3:.2f}); + inercial {Ma/1e3:.2f} kN m ; W = {W*1e6:.0f} cm3 -> sigma = {sig:.0f} N/mm2 (adm. 0,8 x 125 = 100 HAZ): {sig/100*100:.0f} % del admisible. NO rige; rige la rigidez (f1).')
R['f1_Hz'] = f1; R['sigma_mastil'] = sig
o('\n-- 8. Calado aereo [dato para el cuadernillo / Ana] --')
o(f'  Tope del palo z 9,25 m s/linea base = {9.25-0.974:.2f} m s/flotacion de diseno (antes 7,07). Con el palo abatido: {ZB+0.55+0.2:.2f} m s/linea base (roof 5,05 + brazola); requisito de calado aereo: no hay en el repo [NV: pedir a Ana puentes/gruas del puerto].')
json.dump(R, open(os.path.join(SAL, 'c4_rev_luces.json'), 'w'), indent=1, default=float)
n_no = sum(1 for x in chk if not x[4]); o(f'\nRESUMEN: {len(chk)} verificaciones recalculadas, {n_no} no cumplen (R07 solo bajo lectura conservadora del Anexo I 2(i)).')
o.close()
