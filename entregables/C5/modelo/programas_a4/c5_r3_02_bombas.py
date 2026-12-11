# -*- coding: utf-8 -*-
"""C5 ronda 3 (A4): bombas convencionales sin toma de fuerza. (a) 2 motobombas diesel de incendio (BI1 E1, BI2 E5), (b) BA1/BA2 de achique electricas 24 V,
(c) presion de descarga del incendio (corrige 350 vs 364 kPa), (d) masas. Fichas NV: todo [EST +-30 %]. Sin regresiones (R2 n/a)."""
from c5_comun import *
o = Out('c5_r3_02_bombas.txt')
o('== C5 ronda 3 (A4): bombas sin PTO ==')
# ---- (c) presion de incendio
Qb = 25.0; Qj = 12.5   # 2 chorros simultaneos (HSC 7.7.5: 2 chorros de bocas distintas) -> 12,5 m3/h c/u  [criterio de c5_04]
d_h = 0.038; d_main = 0.066
Dn = math.sqrt(Qj/3600/(0.97*math.sqrt(2*250e3/RHO_SW))*4/math.pi)
dpm, vh, *_ = dp_linea(Qj/3600, d_h, 15.0, 2*0.3, RHO_SW, NU_SW, eps=0.15e-3)
o('\n-- (c) Presion en la descarga del incendio (c5_04 §4 con la longitud REAL del colector) --')
for Lp, nm in ((12.0, 'c5_04 (supuesto 12 m)'), (18.0, 'real BI1 -> H2 (x 1,7 -> 13,4 + subidas ~ 18 m)'), (17.0, 'real BI2 -> H3 (x 15,3 -> 1,8 ~ 17 m)')):
    Kp = 6*0.5 + 2*0.15 + 2.0
    dpp, vp, *_ = dp_linea(Qb/3600, d_main, Lp, Kp, RHO_SW, NU_SW)
    dz = 3.00 - 1.15
    p = 250e3 + dpm + dpp + RHO_SW*g*dz + 15e3
    o(f'  {nm}: lanza 250 + manguera {dpm/1e3:.0f} + colector {dpp/1e3:.0f} (v {vp:.2f} m/s) + elevacion {dz:.2f} m {RHO_SW*g*dz/1e3:.0f} + valvula 15 = {p/1e3:.0f} kPa')
    pm = p
P_ADOP = 380e3
o(f'  CORRECCION (A4-243): el valor 350 kPa adoptado en A4-232 NO cubria el 364 kPa de su propio calculo (4 %, ~14 kPa). Se ESPECIFICA 380 kPa a 25 m3/h en la descarga (>= 364-{pm/1e3:.0f} kPa calculado con la longitud real, margen ~4 %): la boquilla de {Dn*1000:.1f} mm a 250 kPa se mantiene.')
Ph = Qb/3600*P_ADOP
for eta in (0.55, 0.50, 0.45):
    o(f'  eta de bomba {eta}: hidraulica {Ph:.0f} W -> eje {Ph/eta/1e3:.2f} kW')
Pe = Ph/0.50
P_motor = Pe*1.20/0.95
o(f'  Motor diesel: eje {Pe/1e3:.2f} kW (eta 0,50 de bomba autocebante pequena [EST]) x 1,20 (reserva) / 0,95 (clima 40 C) = {P_motor/1e3:.1f} kW continuos -> se adopta la clase 7-8 kW (10 CV) a 3 000 rpm, refrigerado por agua [EST; ficha NV].')
sfoc = 0.30   # L/kWh
Qf = Pe/1e3*sfoc/0.85*0.85*1.0   # L/h aprox
Qf = Pe/1e3*0.27/0.85   # 270 g/kWh / 0,85 kg/L
o(f'  Consumo {Qf:.1f} L/h a {Pe/1e3:.1f} kW (270 g/kWh [EST]); tanque propio 15 L -> {15/Qf:.1f} h (criterio propio 3 h: HSC 7.7.5 no fija autonomia). Arranque: electrico con bateria propia 12 V 50 Ah + manivela/arranque manual de respaldo (convencional en motores de esta clase); NO depende del banco de 24 V ni de otro motor.')
Qagua_ref = 1.0
o(f'  Refrigeracion del motor: toma de ~1,5 m3/h de la propia descarga de la bomba (calor ~ 1,0 x eje = {Pe/1e3:.0f} kW -> dT {Pe/(1.5/3600*1025*4186):.0f} K), y escape HUMEDO DN40 con esa agua + cuello de ganso (boca z >= 2,9; mismo criterio que el escape principal).')
Vair = Pe/1e3*0.27/3600*22/1.18*3600
Qrad_ = 0.10*Pe*1.0
o(f'  Aire: combustion {Vair:.0f} m3/h; calor al local ~ 15 % de la potencia del combustible = {0.15*Pe/0.30/1e3:.1f} kW -> ventilacion natural 2 aberturas de ~0,02 m2 (DN150) con coaming en cubierta [EST]; cada local lleva detector de humo/calor (C4) ya existente en E1; E5 +1 detector (+0,5 kg).')
# ---- (b) bombas electricas de achique
o('\n-- (b) BA1/BA2: bombas de achique ELECTRICAS 24 V autocebantes (HSC 10.3.5: 2 bombas a motor, cada una >= 14,1 m3/h a 2 m/s en el colector DN50) --')
Qa = 16.0
for L_, nm in ((6, 'E3'), (12, 'E2'), (15, 'E1')):
    dp, v, *_ = dp_linea(Qa/3600, 0.050, L_, 6*0.3+2.0, RHO_SW, NU_SW)
    o(f'  {nm}: Q {Qa} m3/h, L {L_} m: v {v:.2f} m/s (>= 2,0), dp {dp/1e3:.0f} kPa; altura total ~ {(dp+RHO_SW*g*2.5)/1e3:.0f} kPa')
dp_ = dp_linea(Qa/3600, 0.050, 15, 6*0.3+2.0, RHO_SW, NU_SW)[0] + RHO_SW*g*2.5
Pel = Qa/3600*dp_/0.35
o(f'  Potencia electrica por bomba (eta global 0,35 [EST], peor caso E1): {Pel/1e3:.2f} kW = {Pel/24:.0f} A a 24 V (el alternador de cada motor da 110 A; la carga continua de C5 es 80 W): sin banco dedicado. Dos bombas en circuitos y bancos de arranque distintos (una por banda/motor): fuentes independientes (10.3.5) [NV: ficha].')
o('  Ya no hay toma de fuerza: se elimina la dependencia del D16 [NV] y el "20 m3/h reales por DN50": con 16 m3/h la velocidad es 2,3 m/s (cumple 2,0 de 10.3.5) y el caudal real coincide con el nominal.')
# ---- masas
o('\n-- (d) Masas [EST +-30 %, fichas NV] --')
parts = [('motor diesel 7-8 kW refrigerado por agua + bomba autocebante 25 m3/h + bancada', 85.0), ('tanque propio 15 L + gasoil (12,7 kg)', 18.0), ('bateria 12 V 50 Ah + caja + cables', 20.0),
         ('aspiracion DN65 con valvula de fondo + colador + descarga a colector + antirretorno', 10.0), ('escape humedo DN40 + cuello de ganso + toma de agua', 8.0), ('ventilacion 2 x DN150 con coaming', 5.0)]
tot = sum(m for _, m in parts)
for n, m in parts: o(f'    {n:84s} {m:6.1f} kg')
o(f'  TOTAL por motobomba (BI1 y BI2 identicas) = {tot:.0f} kg ; las dos = {2*tot:.0f} kg')
o(f'  Bombas de achique electricas: 2 x (bomba 16 m3/h 11 kg + cable/rele 3 kg) = 28 kg (antes 2 bombas PTO + toma de fuerza = 48 kg: -20 kg)')
o(f'  Se eliminan: BA3 electrobomba + valvulas 41 + banco 99 + cargador 4 = 144 kg ; descarga DN65 de BA3 al espejo: -14 kg (la motobomba se prueba por un hidrante; queda el ramal de BA1/BA2 14 kg)')
o(f'  Balance de la partida bombas/incendio: +{2*tot} + 28 - 48 - 144 - 14 = {2*tot+28-48-144-14:+.0f} kg respecto de v2.')
o('  Alternativa si el D16 MH admitiera toma de fuerza (A2): BI2 se reemplaza por las bombas PTO (-); no se adopta sin ficha (convencional = sin PTO).')
o.close()
