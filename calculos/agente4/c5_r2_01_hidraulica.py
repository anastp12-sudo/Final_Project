# -*- coding: utf-8 -*-
"""C5 ronda 2 (A4), parte 1: recalculo independiente de las objeciones hidraulicas de A3-233/236/237 (venteo, DN50 real, emergencia 10.3.8, BA3 electrica, descargas).
Normas [V-local]: HSC 10.3.5-10.3.8, 7.7.5.1-.4 (contexto/texto/Codigo_NGV_2000_HSC.txt). Sin regresiones (R2 n/a). [EST] = +-30 %."""
from c5_comun import *
o = Out('c5_r2_01_hidraulica.txt')
o('== C5 ronda 2 (A4) parte 1: hidraulica ==')
# ---- 1. rebose por el venteo
o('\n-- 1. Llenado/venteo: rebose a caudal pleno (falla de la alarma 95 %) --')
z_top_TF, z_boca = 1.857, 3.077           # tapa del TF (arreglo_general), boca del venteo de C1 (A3-134, brazola 0,60)
Kv = 1.0 + 0.9*2 + 0.5                    # entrada + 2 codos 90 + cuello de ganso/pantalla antillama [EST]
Lv = 1.9
for dn, di in (('DN50', 0.052), ('DN65', 0.066), ('DN80', 0.080)):
    for Ql in (250.0, 125.0):
        dp, v, Re, f = dp_linea(Ql/1000/60, di, Lv, Kv, RHO_GO, NU_GO)
        est = RHO_GO*g*(z_boca - z_top_TF)
        ptot = dp + est
        o(f'  venteo {dn} (DI {di*1000:.0f}) a {Ql:.0f} L/min: v {v:.2f} m/s, dp {dp/1e3:.1f} kPa + estatica hasta la boca {est/1e3:.1f} kPa = {ptot/1e3:.1f} kPa sobre la tapa = columna a z {z_top_TF+ptot/(RHO_GO*g):.2f} m')
o('  Regla de C3 (A3-233, abs 3-2-2/9.1): altura de proyecto 2,67 m con la boca a 3,077 m (la propia estatica hasta la boca, 3,077 - 1,857 = 1,22 m = 10,2 kPa, ya pone la columna en z 3,08 > 2,67 aunque el caudal sea cero): el rebose NO es un caso nuevo de la regla; es el caso "tanque lleno hasta la boca", que C3 (v14.2) aplico con la altura de la regla. A4 coincide con A3: se ratifica el criterio (alarma 95 % + llenado limitado) y se pide a C3/A7 confirmar la presion de prueba (columna 3,08-3,45 m).')
zc = lambda Ql, di: z_top_TF + (dp_linea(Ql/1000/60, di, Lv, Kv, RHO_GO, NU_GO)[0] + RHO_GO*g*(z_boca - z_top_TF))/(RHO_GO*g)
o(f'  DECISION A4 ronda 2: venteo DN65 (columna a z {zc(250.0, 0.066):.2f} m a 250 L/min; {zc(125.0, 0.066):.2f} m con limitador de llenado a 125 L/min en la boca, cartel y orificio calibrado). DN50: {zc(250.0, 0.052):.2f} m. DN80 ({zc(250.0, 0.080):.2f} m) no se justifica: ahorra 0,2 m de columna y agranda la brazola. A3 calculo 18,5 kPa (DN50) / 13,2 (DN65); A4 {dp_linea(250/1000/60, 0.052, Lv, Kv, RHO_GO, NU_GO)[0]/1e3 + RHO_GO*g*(z_boca-z_top_TF)/1e3:.1f} / {dp_linea(250/1000/60, 0.066, Lv, Kv, RHO_GO, NU_GO)[0]/1e3 + RHO_GO*g*(z_boca-z_top_TF)/1e3:.1f} kPa: diferencia < 7 % (K de accesorios 3,3 contra el de A3).')
# ---- 2. DN50 real
o('\n-- 2. Colector de achique DN50 con BA1/BA2 de 25 m3/h: caudal real --')
dDN50 = 0.050; K_asp = 0.5 + 6*0.3 + 3.0 + 1.0   # entrada + 6 codos/ts + colador + retencion/valvulas [EST]
p_lim = 60e3                                       # aspiracion practica de una autocebante a membrana/engranajes [EST, ficha NV]
for L in (6.0, 12.0, 15.0):
    for Q in (14.1, 20.0, 25.0):
        dp, v, Re, f = dp_linea(Q/3600, dDN50, L, K_asp, 1000.0, 1.3e-6)
        o(f'  L {L:4.1f} m, Q {Q:5.1f} m3/h: v {v:.2f} m/s, dp friccion+acc {dp/1e3:5.1f} kPa + elevacion 1 m (9,8) = {(dp+9.8e3)/1e3:5.1f} kPa vs 60 kPa admisible [EST]')
    # Q maximo con dp+9.8 <= 60
    lo, hi = 1.0, 60.0
    for _ in range(40):
        m = (lo+hi)/2; d = dp_linea(m/3600, dDN50, L, K_asp, 1000.0, 1.3e-6)[0] + 9.8e3
        lo, hi = (m, hi) if d < p_lim else (lo, m)
    o(f'    -> caudal maximo por DN50 con aspiracion <= 60 kPa: {lo:.1f} m3/h (L {L:.0f} m)')
o('  Conclusion: BA1/BA2 son de 25 m3/h NOMINALES; por el colector DN50 entregan ~20 m3/h [REF/EST ±25 %, ficha de la bomba NV]; >= 14,1 m3/h exigidos (HSC 10.3.5): CUMPLE. A3 acierta; se rotula "25 nominal / ~20 real por DN50".')
# ---- 3. aspiracion de emergencia 10.3.8
o('\n-- 3. Aspiracion de emergencia (HSC 10.3.8, texto local): "conectada a la mayor bomba de accionamiento a motor que NO sea de achique, de propulsion o de aceite" --')
o('  Texto leido [V-local]: la regla EXCLUYE las bombas de achique: BA1/BA2 de A4-230 SON las de achique -> A4 estaba equivocado; la candidata es la bomba de agua de mar del motor (51,5 m3/h de diseno). No es bomba de propulsion (propulsion = helice/eje) ni de aceite. Se ratifica A3-236(a).')
dEm = 0.066; Lem = 3.0; Kem = 0.5 + 3*0.3 + 1.0 + 2.0    # entrada, codos, antirretorno, 3 vias + colador
for Q in (25.0, 35.0, 51.5):
    dp, v, Re, f = dp_linea(Q/3600, dEm, Lem, Kem, RHO_SW, NU_SW)
    o(f'  DN65 (DI 66) a {Q:5.1f} m3/h: v {v:.2f} m/s, dp {dp/1e3:5.1f} kPa + elevacion (bomba z 0,85 - sentina z 0,16 = 0,7 m) {RHO_SW*g*0.7/1e3:.1f} kPa = {(dp+RHO_SW*g*0.7)/1e3:.1f} kPa')
lo, hi = 1.0, 80.0
for _ in range(40):
    m = (lo+hi)/2; d = dp_linea(m/3600, dEm, Lem, Kem, RHO_SW, NU_SW)[0] + RHO_SW*g*0.7
    lo, hi = (m, hi) if d < 40e3 else (lo, m)
o(f'  Caudal maximo por DN65 con depresion <= 40 kPa [EST: bomba de impulsor flexible 0,4 bar; ficha D16 NV]: {lo:.0f} m3/h (>= 25 m3/h de achique, >= 14,1 de HSC 10.3.5): CUMPLE. Condiciones: colador accesible en la inyeccion (el impulsor y el intercambiador de agua de mar del motor no admiten lodos), valvula de 3 vias con enclavamiento (mar/sentina, nunca ambas), antirretorno, cartel; ACEPTACION DEL FABRICANTE [NV]: si Volvo no la acepta, plan B = aspiracion de emergencia a la bomba mayor NO de achique = la BA3 (si se mantiene como bomba de incendio de 25 m3/h, ya es una bomba a motor [electrico] distinta de BA1/BA2: 10.3.8 pide "bomba de accionamiento a motor", la electrica sirve).')
# ---- 4. BA3 electrica
o('\n-- 4. BA3 25 m3/h, 350 kPa electrica 24 V (HSC 7.7.5.1-.3) --')
Q = 25.0; P = 350e3
Ph = Q/3600*P
for eta_b, nm in ((0.55, 'bomba eta 0,55 (A4)'), (0.65, 'bomba eta 0,65 (A3)')):
    Pe = Ph/eta_b/0.85
    for V in (24.0, 22.0):
        I = Pe/V
        o(f'  {nm}: hidraulica {Ph:.0f} W, al eje {Ph/eta_b/1e3:.2f} kW, electrica {Pe/1e3:.2f} kW -> {I:.0f} A a {V:.0f} V ; 30 min = {I*0.5:.0f} Ah ; 20 min = {I/3:.0f} Ah')
C_b = 150.0; k_pk = 0.65   # capacidad util a ~1,4 C por Peukert [EST]
o(f'  Banco 2 x 12 V 150 Ah en serie: util a 1,2-1,5 C ~ {C_b*k_pk:.0f} Ah [EST, Peukert k ~ 0,65] -> autonomia a 183 A: {C_b*k_pk/183*60:.0f} min ; a 217 A: {C_b*k_pk/217*60:.0f} min ; a 236 A (22 V, eta 0,55): {C_b*k_pk/236*60:.0f} min')
o('  Lectura A4: con eta de bomba 0,65 [A3, EST] el banco da ~32 min (cumple 30 min, criterio PROPIO: la HSC no fija autonomia de la bomba); con eta 0,55 [A4] da ~27 min. Margen justo: se rotula [EST] y se pide ficha (A2). Cargador/aislador 24 V 20 A (3 kg) para reponer 98 Ah en ~5 h: A3 no lo conto -> +4 kg. Contactor de 250 A y cable 70 mm2 corto (<1 m): caida < 0,3 V.')
o('  Alternativas (decide Ana): (b) motobomba diesel independiente 5-6 kW ~90 kg + combustible + escape/aire: otro local a clasificar; (c) tomar los 4,4 kW de las 4 baterias de arranque de E2: sin masa, resta la reserva de arranque (Ord. 4-17 4.9.1) y quedan en E2 contiguo a E3 (aceptable para 7.7.5.2 solo si E2 no es el compartimiento del incendio). A4 RATIFICA (a) como base de pesos por ser la mas pesada y la unica que no requiere locales nuevos.')
# ---- 5. descargas
o('\n-- 5. Descargas del espejo y caudal unido (A3-236 c) --')
Qm = 51.5 + 25.0
d100 = 0.102
dp, v, Re, f = dp_linea(Qm/3600, d100, 7.5, 6*0.3+1.0+2.0, RHO_SW, NU_SW)
o(f'  DN100 (DI 102) con refrigeracion 51,5 + achique 25 = {Qm:.1f} m3/h: v {v:.2f} m/s (<= 3,0 de practica), dp {dp/1e3:.1f} kPa en 7,5 m (cargada solo con el motor en marcha: la BA es por PTO).')
o('  Descargas por el espejo CANONICAS = 3 pasacascos: 2 x DN100 (refrigeracion + achique PTO de cada banda, y +-0,46, z 1,75) + 1 x DN65 (BA3, y +0,75, z 1,90). A4-228 decia "2 x DN100 + 1 x DN50" y el texto de C5-25 solo 2 x DN100 (de ahi las lecturas de 3 y 4 al sumar el ramal de BA3 aparte). Con la union de A3 el DN50 de achique de A4 DESAPARECE (no se cuenta dos veces).')
o('  Salvedad: BA1/BA2 (PTO) solo achican con su motor en marcha: con ambos motores parados por inundacion de E3 el achique de E3 queda solo en la BA3 (25 m3/h, DN65) por el colector de emergencia: CONSISTENTE con que BA3 sea de 25 m3/h.')
o.close()
