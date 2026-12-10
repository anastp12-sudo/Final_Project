# -*- coding: utf-8 -*-
"""C4.4 (A4, C4.4.1/.2/.4): medios de salvamento para 11 personas (8 practicos + 3 tripulantes). Fuentes: Ord. 4-17 Agregado 3 y 6.1 [V-local]; HSC cap. 8 [V-local];
Ord. 3/18 Anexo 1 (F69, V-web NV); fichas F70 (V-web NV). Sin regresiones."""
import math
from c4_comun import *
o = Out('c4_salvamento.txt')
c = C.Casco()
N = 11
o('== C4.4 SALVAMENTO (A4) ==')
o('\n-- 1. Norma que rige (F69) --')
o('  Ord. 3/18 4.6 remite a Ord. 4-17 para embarcaciones de practicos -> manda el Agregado 3 (zona I: maritima y Rio de la Plata) [V-local]; Ord. 3/18 Anexo 1 (<24 m) y HSC cap. 8 = analogia/margen (la lancha no es nave HSC certificada, OM 3/79 F42).')
o('  Personas: 8 practicos + 3 tripulantes = 11 (< 12 pasajeros: "nave de carga" HSC 1.4.10/1.4.47; F38). Sin ninos.')
o('\n-- 2. Cantidades (propuesta, con margen sobre el minimo de Ord. 4-17) --')
tabla = [
 ('Balsa inflable SOLAS, zafa hidrostatica, paquete A', 'Ord. 4-17 Ag.3 (1 balsa 100 %, zafa hidrostatica); HSC 8.10.1.1 pide 2 (analogia)', 1, '12 personas (100 % + 1 plaza: 12/11 = 109 %)'),
 ('Chalecos SOLAS 150 N con luz y silbato', 'Ord. 4-17: 100 % = 11; Ord. 3/18 2.2 carga: 150 % = 16,5 -> 17 (analogia, adoptado)', 17, '11 bajo butacas (4.6.2.3) + 6 en pañol de cabina'),
 ('Aros salvavidas', 'Ord. 4-17 Ag.3 zona I: 4 (2 simples); HSC 8.3: luz+humo y rabiza >= 30 m en cada banda', 4, '2 con luz de encendido automatico + fumigena + rabiza flotante 30 m (1 por banda); 2 con luz (sin rabiza)'),
 ('Cohetes con paracaidas', 'Ord. 3/18 1.4 (<24 m): 3 ; HSC 8.2.3: 12 ; Ord. 2/87 NV', 6, '2x el minimo de 3/18; estuche estanco en la timonera'),
 ('Bengalas de mano', 'Ord. 3/18 1.4: 4', 6, 'idem'),
 ('Señales fumigenas flotantes', 'Ord. 3/18 1.4: 2', 2, 'idem'),
 ('EPIRB 406 MHz con zafa hidrostatica (categoria 1)', 'Ord. 3/18 1.3; HSC 8.2 (analogia)', 1, 'v3.1 (A4-221, Ord. 3/18 1.3.2): gabinete en la cara EXTERNA de un mamparo lateral de la timonera con zafa hidrostatica (antes: techo de la cabina, z 5,05; ver c4_ord794.py sec. H)'),
 ('SART / AIS-SART', 'Ord. 3/18 1.2 (1 por banda); HSC 8.2.1 (naves >= 500 GT: analogia)', 1, 'timonera'),
 ('VHF portatil bidireccional (GMDSS)', 'Ord. 3/18 1.1: 2', 2, 'timonera/cargador'),
 ('VHF fijo + segundo equipo independiente', 'Ord. 4-17 Ag.3 instrumental (1)', 2, 'timonera (C5)'),
 ('Dispositivo articulado de recuperacion de hombre al agua + reflector 25 m', 'Ord. 4-17 6.1.1-6.1.3 (H1 de C1: 0,12 t en x 8,5 y 3,5 z 3,3; A3-130)', 1, 'estribor x 8,5'),
 ('Bichero, cabo de guia', 'Ord. 4-17 Ag.3 (hombre al agua)', 1, 'pasillo de estribor'),
 ('Megafono + alarma general', 'Ord. 4-17 Ag.3; HSC 8.2.2', 1, 'timonera'),
 ('Botiquin de primeros auxilios (tipo A/embarcacion)', 'Ord. 4-17 no lo detalla en el texto del repo [NV]; practica', 1, 'cabina (bajo consola)'),
 ('Escala/red de embarco a la balsa (2 m)', 'HSC 8.7.5: embarco directo si francobordo <= 1,5 m (aqui 1,70-1,72 m, ver 3)', 2, 'estiba en la cuna de balsa'),
]
for t in tabla: o(f'  {t[2]:2d} x {t[0]:62s} | {t[1]} | {t[3]}')
o('\n-- 3. Balsa: capacidad, puesto de reunion, lanzamiento, embarco --')
o(f'  Capacidad: 12 plazas >= {N} personas (109 %). Puesto de reunion 0,35 m2/persona (4.6.2.10): {0.35*N:.2f} m2 requeridos; C0 tiene 3,9 m2 (x 14-16, y -2,35..-0,4) -> cumple ({3.9/(0.35*N):.2f}x).')
m_balsa_cont, m_balsa_cuna = 108.0, 126.0   # Zodiac 12 pers. MK14 (F70)
o(f'  Masa: Zodiac 12 pers. SOLAS: balsa+contenedor {m_balsa_cont:.0f} kg, con cuna/caja {m_balsa_cuna:.0f} kg (F70, V-web; la hoja no aclara cual contenedor corresponde a 12 pers.: rango 85-126 kg en otras hojas); C0 supuso ~140 kg [EST] -> usar 126 kg (cota alta de las fichas). Contenedor 1156 x 612 x 584 mm; A3 reservo x 14,6-16,0 (1,40 m) x |y| <= 0,35 (0,70 m) -> 1,156 x 0,612 cabe (0,244 x 0,088 m de holgura).')
o(f'  Limite de traslado: 126 kg < 185 kg (Ord. 3/18 Anexo 1 3.1/3.2 y HSC 8.6: balsa que se desplaza entre bandas) pero > 2 personas x 25 kg: NO se carga a mano; cuna con rodillos.')
# lanzamiento por deslizamiento: cuna inclinada alfa hacia el costado, mu rodillos 0,15
W = m_balsa_cuna*g
for alfa in (10, 15, 20):
    for mu in (0.10, 0.20):
        F = W*(math.sin(math.radians(alfa)) + mu*math.cos(math.radians(alfa)))
        o(f'  Lanzamiento por rodadura: alfa {alfa} grados, mu {mu}: F de empuje = W (sen a + mu cos a) = {W:.0f} x ... = {F:.0f} N = {F/g:.0f} kgf -> {"1-2 personas (<= 25 kgf c/u)" if F/g<=50 else ("2 personas" if F/g<=80 else "requiere palanca/aparejo")}')
o('  Recorrido: la balsa esta en crujia (|y| <= 0,35) y el trancanil esta a |y| ~ 2,8 m; la cuna A3 apoya sobre la cubierta (z 2,668 = cubierta en x 15,3): una rampa hacia el costado bajaria %.2f m (a 10 grados) y quedaria bajo cubierta. PROPUESTA a A3: (a) mover la cuna al costado de babor (|y| ~ 2,0, en el puesto de reunion, x 14,6-16,0) con rampa corta de 0,8 m a 15 grados (baja 0,21 m; la cuna se eleva 0,25 m sobre la cubierta con pedestal), o (b) cuna basculante en crujia. La zafa hidrostatica no depende de la posicion.' % (2.3*math.tan(math.radians(10))))
o('  Lanzamiento automatico: zafa hidrostatica (HRU) libera a 2-4 m de profundidad, boza permanente 35 m (F70: estiba hasta 25 m sobre agua; HSC 8.6.10 / IDS 4.1.6) -> la balsa sube sola si la lancha se hunde. Francobordo de la estiba: ver abajo (<= 25 m: OK).')
# francobordo local
for xx in (15.0, 15.3):
    Tx = 1.0234 - (1.0234-0.9242)*xx/19.5
    zc = float(c.zd(xx))
    o(f'  Francobordo local en x {xx}: cubierta zd = {zc:.3f} m, calado local (Tpp 1,0234 -> Tpr 0,9242, plena carga v14) = {Tx:.3f} m -> {zc-Tx:.2f} m (> 1,5 m: HSC 8.7.5 no autoriza el embarco directo: escala/red de embarco 2 m, o embarco desde la plataforma de popa x 0-7 con francobordo {float(c.zd(3.0))-1.0234+(1.0234-0.9242)*3/19.5:.2f} m)')
o('  Margen de embarco [EST]: con 1,70 m sobre el agua, el contenedor flota a un costado de la cubierta; los tripulantes deben bajar a la balsa por escala/red (1 persona cada ~6 s -> 11 personas ~ 66-100 s, del mismo orden que t_chaleco/t_ventana de A3 y dentro de los 180 s si empiezan antes; A3 debe incorporar t_balsa a c04_evacuacion).')
o('\n-- 4. Dispositivo de recuperacion de hombre al agua (Ord. 4-17 6.1; A3-130, H1 de C1) --')
m_persona, f_agua, f_din = 100.0, 1.5, 2.0     # kg, mojado+ropa (1,5), dinamico (2,0) -> propuestas
F_izado = m_persona*f_agua*f_din*g/1000
y_base, y_punta = 2.55, 3.50
Mbase = F_izado*(y_punta-y_base) + 0.12*g*0.5*(y_punta-y_base)   # kN m (peso del brazo 0,12 t a media luz [EST])
o(f'  SWL propuesto: {m_persona:.0f} kg x {f_agua} (mojado) x {f_din} (dinamico) = {F_izado:.2f} kN (300 kgf) en la punta (y {y_punta} m); momento en el pedestal = {Mbase:.2f} kN m (+ viento y escora).')
for d_p, e_p in ((139.7, 6.0), (168.3, 6.0)):
    Z = math.pi/32*(d_p**4-(d_p-2*e_p)**4)/d_p
    sig = Mbase*1e6/Z
    o(f'  Pedestal tubo Al Ø{d_p}x{e_p}: Z = {Z/1e3:.0f} cm3, sigma = {sig:.0f} N/mm2 (adm. 0,8 x 125 = 100) -> {"OK" if sig<=100 else "NO"}')
o(f'  Torno electrico 24 V >= 3,0 kN, 0,5 kW; velocidad 5-8 m/min. Escora al recuperar: 100 kg x y 3,5 m = 0,35 t m -> phi = {math.degrees(math.atan(0.35/(Delta_pc*2.9))):.2f} grados (C1: GMc 2,89 m) (despreciable). H1 de C1 ya incluye el dispositivo (0,12 t).')
o('\n-- 5. Pesos y centros (C4.4.4): equipos reales vs C0 "seguridad removible 0,275 t en x 16,0 z 3,01" [EST] --')
items = [
 ('balsa 12 pers. con cuna', 0.126, 15.3, 2.90),
 ('17 chalecos (1,0 kg c/u [EST])', 0.017, 10.0, 3.60),
 ('4 aros con rabiza/luz/humo', 0.018, 8.0, 3.20),
 ('pirotecnia + estuche', 0.006, 12.0, 3.60),
 ('EPIRB + zafa + SART + 2 VHF port.', 0.005, 11.0, 5.00),
 ('botiquin + megafono + linternas + bichero', 0.012, 11.0, 3.40),
 ('escalas de embarco (2)', 0.008, 15.0, 2.90),
]
mt = sum(i[1] for i in items)
xc = sum(i[1]*i[2] for i in items)/mt; zc_ = sum(i[1]*i[3] for i in items)/mt
for i in items: o(f'  {i[0]:44s} {i[1]*1000:6.0f} kg  x {i[2]:5.1f}  z {i[3]:4.2f}')
o(f'  TOTAL salvamento = {mt*1000:.0f} kg, centro x {xc:.2f} z {zc_:.2f}  vs C0 275 kg x 16,0 z 3,01 [EST] -> neto {1000*(mt-0.275):+.0f} kg')
rr = efecto_pesos(items + [('C0 seguridad removible', -0.275, 16.0, 3.011)])
o(f'  Efecto (absorbido por el margen): dLCG {rr["dLCG"]*100:+.1f} cm, dKG {rr["dKG"]*100:+.2f} cm, asiento {rr["dtrim_cm_proa"]:+.1f} cm por proa')
o('  Nota: C0 incluia el equipo de extincion portatil y botiquin dentro de los 0,275 t [NV: A3 debe desglosar]; el extintor/incendio se cuenta aparte en c4_incendio (A4-200).')
o('  Si Ana/A3 eligen 2 balsas de 12 (HSC 8.10.1.1, una por banda): +126 kg a x ~15,3 (|y| = +-1,5): neto %+.0f kg, dLCG %+.1f cm.' % (1000*(mt+0.126-0.275), efecto_pesos(items+[('2da balsa',0.126,15.3,2.9),('C0',-0.275,16.0,3.011)])['dLCG']*100))
import json
json.dump(dict(items=items), open(os.path.join(SAL,'c4_salvamento.json'),'w'))
o.close()
