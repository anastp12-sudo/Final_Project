# -*- coding: utf-8 -*-
"""C4.1 / C4.4 (A4, A4-216..): VERIFICACION contra la Ord. PNA 7/94 (fondeo, amarre y remolque) y la Ord. PNA 3/18 (salvamento).
Fuente: contexto/texto/OM_PNA_7-94.txt y OM_PNA_3-18.txt = [V-local] (texto completo subido por Ana; fichas F73/F74). Reemplaza el rotulo [V-web NV] de F63 para 7/94.
Sin regresiones (R2 n/a): normativa y fisica elemental.  Reproducir: cd calculos/agente4 && python3 c4_ord794.py  (salida c4_salida/c4_ord794.txt/.json)"""
import math, json, os
from c4_comun import *
o = Out('c4_ord794.txt')
c = C.Casco()
o('== A. ORD. 7/94 (V-local): numeral NE2 y Tabla C4 ==')
# --- clasificacion
o('Parte A 1.2: embarcacion pequena = L < 24 m (LOA 21,00): SI. Parte A 1.4: NAVE DE GRAN VELOCIDAD si v [m/s] >= 3,7 V^0,1667 (V = volumen de carena en la flotacion de L)')
Vol = Delta_pc/1.025
vNGV = 3.7*Vol**0.1667; vsrv = 21*0.5144
o(f'  V = {Delta_pc}/1,025 = {Vol:.2f} m3 -> 3,7 V^0,1667 = {vNGV:.2f} m/s ; v max (21 kn de servicio) = {vsrv:.2f} m/s -> {"NGV (Parte C 2.9.1: minimo UN ancla con su cadena y medios de izado; la asignacion queda a criterio de Prefectura)" if vsrv>=vNGV else "no NGV"}')
# --- NE2
zWL = 0.974
L_ne = 0.5*(LOA+Lw)
def NE2_calc(A, D_=D):
    return 10.76*L_ne*(B/2 + D_) + 5.38*A
n = 400; xs = [L_reglas*i/n for i in range(n+1)]
A_sheer = sum(0.5*(max(float(c.zd(xs[i]))-zWL,0)+max(float(c.zd(xs[i+1]))-zWL,0))*(xs[1]-xs[0]) for i in range(n))
A_flat = (float(c.zd(L_reglas/2))-zWL)*L_reglas          # nota b) 'se despreciara el boleo y el arrufo': francobordo de media eslora constante
x0c, x1c, Htecho = 7.5, 13.258, 5.05
A_cab = sum((Htecho - float(c.zd(x0c + (x1c-x0c)*(i+0.5)/100)))*(x1c-x0c)/100 for i in range(100))
A_cab_flat = (Htecho - float(c.zd(L_reglas/2)))*(x1c-x0c)
extra = 2.0
A1 = A_sheer + A_cab + extra            # criterio previo A4 (arrufo real) = cota alta
A2 = A_flat + A_cab_flat + extra        # criterio literal nota b
o(f'  L = (LOA + Lw)/2 = ({LOA} + {Lw})/2 = {L_ne:.2f} m ; B = {B} m ; D = {D} m (puntal, 1.9 Parte A)')
o(f'  A (area lateral sobre la flotacion de maxima carga, WL {zWL}): casco con arrufo real {A_sheer:.2f} + casilla {A_cab:.2f} + antenas/baranda {extra} = {A1:.2f} m2 ; sin arrufo (nota b) {A_flat:.2f} + {A_cab_flat:.2f} + {extra} = {A2:.2f} m2')
for lab, A_ in (('A con arrufo (cota alta)', A1), ('A sin arrufo (nota b)', A2), ('A + 6 m2', A1+6), ('A - 6 m2', A2-6)):
    o(f'  NE2 [{lab:26s}] = 10,76 x {L_ne:.2f} x ({B/2:.2f} + {D}) + 5,38 x {A_:.2f} = {NE2_calc(A_):.0f}')
NE2 = NE2_calc(A1)
T4 = [(200,14,11,55,8,None,55,19.9,13.9),(300,18,14,55,8,None,55,19.9,14.9),(400,23,17,55,8,None,55,19.9,15.9),(500,27,20,55,8,None,55,24.9,16.9),(600,32,23,55,9,None,55,28.9,17.9),
      (700,36,27,55,9,None,55,33.9,18.4),(800,41,30,80,9,None,65,38.8,18.9),(1000,50,37,110,11.2,11,65,46.8,19.9),(1200,65,48,130,11.2,11,65,55.8,21.9),(1600,90,68,170,12.5,12.5,75,70.7,25.9),
      (2000,125,95,190,14,14,80,84.7,29.9),(2400,160,120,210,18,14,90,96.6,33.9)]
def tab(N):
    lo = [r for r in T4 if r[0] <= N][-1]; hi = [r for r in T4 if r[0] > N][0]; t = (N-lo[0])/(hi[0]-lo[0])
    f = lambda k: lo[k]+t*(hi[k]-lo[k])
    return dict(artic=f(1), APA=f(2), cadena=f(3), d_cad=hi[4], d_cad_ct=hi[5], cabos=f(6), remolque=f(7), amarre=f(8))
t = tab(NE2)
o(f'  Tabla C4 interpolada (nota a: lineal, EXCEPTO diametro de cadena = numeral inmediato superior) a NE2 = {NE2:.0f} [entre 1200 y 1600], DOS anclas: articulada {t["artic"]:.1f} kg ; APA {t["APA"]:.1f} kg (>= 75 % de la articulada: {0.75*t["artic"]:.1f}, 1.1.5) ; cadena {t["cadena"]:.1f} m ; Ø {t["d_cad"]} mm (sin y con contrete) ; cabos {t["cabos"]:.1f} m ; carga de rotura remolque {t["remolque"]:.1f} kN, amarre {t["amarre"]:.1f} kN ; amarras minimo 2 (nota b)')
o(f'  Valor del 1.1.2: cada ancla puede variar 7 % si el total no baja: APA minima por ancla {0.93*t["APA"]:.1f} kg')
# --- alternativas por zona
o('\n-- Zona de operacion: Rio de la Plata exterior/Recalada (perfil_operacional_local.md; Ord. 4-17 Ag.3 zona I) -> 7/94 Parte C 2.3 (RdlP); NO 2.2 (fondeo protegido <= 10 MN: Recalada esta a ~130 MN del puerto base) --')
a_b = (1.4*t['APA'], 0.6*t['cadena'])
o(f'  2.3.1 b): 1 ancla con peso 40 % mayor ({t["APA"]:.1f} x 1,4 = {a_b[0]:.1f} kg APA) y cadena 40 % menor ({t["cadena"]:.1f} x 0,6 = {a_b[1]:.1f} m), Ø {t["d_cad"]} mm  | 2.3.1 a): 2 anclas de 0,9 x {t["APA"]:.1f} = {0.9*t["APA"]:.1f} kg y {t["cadena"]:.1f} m cada una')
o('  2.3.2: embarcaciones de servicio que solo fondeen en emergencia: UNA sola linea a consideracion de la Autoridad ; 2.9.1 (NGV): minimo un ancla con cadena y medios de izado, a criterio de Prefectura -> UNA ancla es admisible pero SUJETA a aprobacion de Prefectura (consulta).')
o(f'  2.3.3 / 2.2.6: reemplazo de cadena por cabo solo si NE2 <= 1000: NE2 = {NE2:.0f} > 1000 -> NO (la alternativa B2 de A4-188, 20 m de cadena + cabo, NO es admisible con 7/94: DESCARTADA).')
ABS_anc, ABS_ch = 0.75*120, 0.5*192.5
o(f'  ABS HSC 3-5-1 (EN 50,6 -> UA3: 2 x 120 kg y 192,5 m; HHP -25 % = 90 kg; un ancla con la mitad de la cadena, 5.1) = {ABS_anc:.0f} kg y {ABS_ch:.2f} m')
o(f'  MAS EXIGENTE (por componente): ancla {max(a_b[0],ABS_anc):.0f} kg (ABS 90 vs 7/94 {a_b[0]:.1f}); cadena {max(a_b[1],ABS_ch):.2f} m (ABS 96,25 vs 7/94 {a_b[1]:.1f}); diametro {t["d_cad"]} mm = ABS 12,5 -> ADOPTADO: 1 HHP 90 kg + 96,25 m Ø12,5 (la propuesta vigente CUMPLE ambas; margen sobre 7/94: ancla {90/a_b[0]-1:+.1%}, cadena {96.25/a_b[1]-1:+.1%})')
# sensibilidad de NE2 a la cota de 90 kg
NE2_lim = 1200 + (90/1.4/1.0-48)/(68-48)*400 if False else None
APA_req_max = 90.0/1.4
NE2_max = 1200 + (APA_req_max-48)/(68-48)*400
o(f'  Sensibilidad: 90 kg cumple 2.3.1 b) mientras APA req <= {APA_req_max:.1f} kg <=> NE2 <= {NE2_max:.0f} (hoy {NE2:.0f}; holgura {NE2_max-NE2:.0f} = {(NE2_max-NE2)/5.38:.1f} m2 de A o {(NE2_max-NE2)/(10.76*L_ne):.2f} m de puntal) -> robusto; la cadena: 0,6 x L_tab <= 96,25 <=> L_tab <= {96.25/0.6:.1f} m (hoy {t["cadena"]:.1f})')
# --- anclas: APA, pruebas
B1 = {50:23.2,55:25.2,60:27.1,65:28.9,70:30.7,75:32.4,80:33.9,90:36.3,100:39.1,120:44.3,140:49.1,160:53.3}
m_ancla = 90.0
o('\n-- B. Ancla: 1.1.5 (APA >= 75 % de la articulada, agarre >= 2x o certificado de Sociedad Clasificadora), 1.3 pruebas, 1.1.6 arganeo --')
o(f'  APA 90 kg >= 0,75 x articulada requerida ({t["artic"]:.1f} -> {0.75*t["artic"]:.1f} kg): {"OK" if m_ancla>=0.75*t["artic"] else "NO"} ; con la tolerancia de 1.1.2 (-7 %): {0.93*m_ancla:.1f} kg')
m_prueba = 4/3*m_ancla
o(f'  1.3.1: APA > 56 kg -> prueba de resistencia: masa de prueba = 4/3 x {m_ancla:.0f} = {m_prueba:.0f} kg -> Tabla B1: {B1[int(round(m_prueba))]} (unidad rotulada "kg" en el texto; coincide con kN de IACS UR A1: 120 kg -> 44,3 kN [inferencia]) aplicada en las unas a l/3 de la punta (1.3.2)')
Dc = 12.5
o(f'  1.1.6: Dp (perno del arganeo) >= 1,4 Dc = 1,4 x {Dc} = {1.4*Dc:.1f} mm (ficha del fabricante; pedido A2)')
o('  Parte A 4: TODO equipo con CERTIFICADO DEL FABRICANTE (ancla, cadena, molinete, cabos) con identificacion y caracteristicas; 1.1.5: el agarre 2x se acredita con ensayos de fondeadero o certificado de Sociedad Clasificadora reconocida (ABS/LR/DNV de la HHP elegida).')
# --- cadena
o('\n-- C. Cadena: 2.2.3 (grado 1 normalmente NO con APA), Tabla B2 (V-local) --')
mu = 3.7; BS1 = 66.0; BS2 = 92.0; PR1, PR2 = 46.0, 66.0
o(f'  Tabla B2 Ø12,5 con contrete: grado 1 prueba {PR1:.0f} / rotura {BS1:.0f} ; grado 2 prueba {PR2:.0f} / rotura {BS2:.0f} ; grado 3 {92}/{132} (valores rotulados "kg" en el texto; = kN: 66 kN coincide con d2(44-0,08d) g/1000 = {12.5**2*(44-0.08*12.5)*g/1000:.1f} kN del ABS) ; masa aprox. {mu} kg/m (A4 usaba 3,41 por formula de memoria: SE CORRIGE a {mu})')
o(f'  => ADOPTADO grado 2 (Ø12,5; K2 = {BS2:.0f} kN, {BS2/BS1:.2f}x el grado 1; 2.2.3 prohibe "normalmente" el grado 1 con APA). Ensayos: 3 impactos / 100 m y rotura de 3 eslabones por cada 100 m (2.3.1-2.3.2); cada largo de 27,5 m se prueba a la carga de prueba (2.3.4). 96,25 m = 3,5 largos de 27,5 m (un largo parcial: pedir al fabricante).')
m_cad = 96.25*mu
o(f'  masa cadena = 96,25 x {mu} = {m_cad:.0f} kg (antes 328 kg: {m_cad-328:+.0f} kg)')
# --- molinete
o('\n-- D. Molinete: 3.1.2-3.1.5, 3.3.2 --')
F31 = 41.7*Dc**2/1000
Pmec = F31*1e3*(9/60)
o(f'  3.1.4 (grado 2): tiro de izado 41,7 Dc2 = 41,7 x {Dc}^2 = {F31*1e3:.0f} N = {F31:.2f} kN durante 30 min a 9 m/min (grado 1: {38.8*Dc**2/1000:.2f} kN). Potencia mecanica en el barbotin = F v = {F31*1e3:.0f} x 0,15 m/s = {Pmec:.0f} W')
for nm, Pel in (('Maxwell HWC3500 1 200 W (F64)', 1200), ('Maxwell RC12HD 2 000 W (F64)', 2000)):
    for eta in (0.55, 0.70):
        o(f'    {nm}: eta electromec. {eta:.2f} -> {Pel*eta:.0f} W disponibles {">=" if Pel*eta>=Pmec else "<"} {Pmec:.0f} W requeridos')
o('  => con 1 200 W el cumplimiento de 3.1.4 durante 30 min NO esta demostrado [duty continuo del HWC3500: NV; el fabricante da tiro maximo 15,6 kN intermitente]. Pedido A2/fabricante: certificado (Parte A 4 y 3.1.6) o cambiar a un molinete de >= 1,8-2 kW (p. ej. RC12HD 2 kW, 12 m/min, 40 kg: dimensiones NV).')
f45 = 0.45*BS2
o(f'  3.1.5: con el freno aplicado y el embrague desacoplado debe resistir 45 % de la rotura de la cadena mayor = 0,45 x {BS2:.0f} = {f45:.1f} kN (grado 1: {0.45*BS1:.1f} kN) ; Maxwell HWC3500 estatico 2 200 kgf = 21,6 kN (F64: no aclara si es retencion del freno) -> {"NO cumple literal" if 21.6<f45 else "OK"}: la carga la toma el ESTOPOR (3.1.3 exige estopor entre molinete y escobén; ABS 11.3.1: 80 % B.S. al estopor) ; se solicita equivalencia (Parte A 5 / 3.1.6) o ficha con freno >= {f45:.0f} kN.')
o('  3.1.2: barbotin de >= 5 alojamientos; freno y acople en UNA linea (cadena < 26 mm) ; 3.3.2: prueba a bordo de freno/acople y de izado a 9 m/min con 3 largos (82,5 m) sumergidos: la prueba exige 82,5 m: nuestra cadena es 96,25 m (3,5 largos) -> alcanza.')
Pk = 0.8*BS2
o(f'  Cargas de soporte con grado 2 (ABS 11.3.1): estopor/soporte 80 % B.S. = {Pk:.1f} kN (era 52,7 con grado 1) ; molinete 45 % = {f45:.1f} kN')
# --- caja
o('\n-- E. Caja de cadenas (3.5, 3.6) --')
o('  3.5: chicote con dispositivo de desenganche rapido FUERA de la caja (ya: acceso por ESC_CAD, cable de zafa por el tubo) ; 3.6: la caja esta dentro del pique de proa (x 18,2-19,0, a proa de BH5 x 18,0): puede drenar al pique; los mamparos y acceso que lindan con espacios cuya inundacion reduzca la reserva de flotabilidad deben ser ESTANCOS (BH5 estanco y tapa de ESC_CAD estanca); medios de drenaje: caja con fondo z 1,4 sobre la flotacion (T proa 0,92 m + trim): drenaje por gravedad a la mar con valvula de retencion [propuesta].')
# --- amarre y remolque
o('\n-- F. Cabos de remolque y amarre: 4.1.2 (fibra sintetica), 4.1.4, 4.1.5 --')
k_pa = 1.6
BSt = t['remolque']; BSm = t['amarre']
o(f'  Tabla C4 (NE2 {NE2:.0f}): remolque {BSt:.1f} kN ; amarre {BSm:.1f} kN ; longitud {t["cabos"]:.1f} m ("longitud con linea": se aplica por prudencia al cabo de remolque Y a cada amarra: A4 usaba 40 m en estachas -> NO CUMPLE esa lectura) ; minimo 2 amarras')
o(f'  4.1.2 a): las cargas de C valen para acero o fibra natural; para POLIAMIDA la resistencia de rotura equivalente = k x natural, k = {k_pa} -> remolque {k_pa*BSt:.1f} kN ; amarre {k_pa*BSm:.1f} kN [lectura LITERAL, la mas exigente; si se interpretara al reves seria {BSt/k_pa:.1f} / {BSm/k_pa:.1f} kN: consulta a Prefectura]. 4.1.4: diametro de fibra >= 20 mm ; 4.1.2 b/c: diametro tambien por Tablas B4/B5 (mayor de los tres).')
o(f'  ADOPTADO: remolque poliamida 3 cordones Ø24 mm (BS >= {k_pa*BSt:.0f} kN [catalogo NV: ~100-105 kN: confirmar Ø26 si <104]) x {math.ceil(t["cabos"])} m ; o cable de acero galvanizado ISO 2232 con BS >= {BSt:.0f} kN ; amarras poliamida Ø20 mm (BS >= {k_pa*BSm:.0f} kN; Ø20 da ~70 kN [NV]) x {math.ceil(t["cabos"])} m ; 4 amarras (2 bitas en cada extremo, 4.1.5) = ABS 17 +1 (A/EN {A1/50.64:.2f} > 0,9)')
L_c = math.ceil(t['cabos'])
m_est = 4*L_c*0.21; m_rem = L_c*0.35 + 2.0
o(f'  masas [EST, NV catalogo: 0,21 kg/m Ø20, 0,35 kg/m Ø24]: 4 x {L_c} m x 0,21 = {m_est:.0f} kg ; remolque {L_c} m x 0,35 + 2 = {m_rem:.0f} kg -> total {m_est+m_rem:.0f} kg (antes 55 kg: {m_est+m_rem-55:+.0f} kg)')
sw = 1.2*k_pa*BSt
o(f'  Carga de diseno de la bita de remolque (HSC 6.1.4 +20 %) con el cabo de poliamida adoptado: 1,2 x {k_pa*BSt:.0f} = {sw:.0f} kN (antes 78 kN con 65 kN)')
for Dt, tt in ((193.7,10.0),(219.1,10.0),(219.1,12.5)):
    Z = math.pi/32*(Dt**4-(Dt-2*tt)**4)/Dt; sig = sw*1e3*0.20*1e3/Z
    o(f'    bita tubo Al Ø{Dt}x{tt}: Z = {Z/1e3:.0f} cm3 ; sigma = {sig:.0f} N/mm2 vs 100 -> {"CUMPLE" if sig<=100 else "NO"}')
o('  4.1.5: >= 2 bitas a proa y 2 a popa, de altura suficiente para adujar 4 vueltas del cabo de amarre: 4 vueltas x Ø20 = 80 mm + 60 mm de libre = altura util >= 140 mm sobre el pie (las bitas ABATIBLES de A3-216 en zonas de embarco deben tener ese resalto util al desplegarse; plegadas < 25 mm segun Ord. 4-17 4.4.2.1).')
o('  3.7: pasacabos/guias: HSC 6.1.3 y ABS 19 (SWL <= 80 % de la carga de diseno, marcado y plano de remolque y amarre).')
o('\n-- G. Resumen fondeo: propuesta vigente vs 7/94 vs ABS --')
filas = [('Anclas', '1 HHP 90 kg', f'1 APA >= {a_b[0]:.0f} kg (2.3.1 b); 2.3.2/2.9.1: una linea a criterio de Prefectura', '2 x 120 sin cepo / 1 HHP 90 (5.1, 9)', 'CUMPLE (90 >= 84,6) sujeto a aprobacion de 1 linea'),
         ('Cadena', 'Ø12,5 gr.1 96,25 m', f'Ø12,5 ; {a_b[1]:.0f} m ; gr. 2 con APA (2.2.3)', '192,5 m / 2 = 96,25 m; Ø12,5 gr.1', 'CAMBIA: gr. 2 (+26 kN de rotura); masa 3,7 kg/m'),
         ('Cabo de remolque', '>= 65 kN, 70 m', f'{BSt:.1f} kN acero/natural ; poliamida x1,6 = {k_pa*BSt:.0f} kN ; {BSt and t["cabos"]:.0f} m', 'Tabla 2 ABS no aplica (< EN 150)', 'CAMBIA: poliamida Ø24, 72 m, BS >= 104 kN'),
         ('Estachas', '4 x 40 m Ø20', f'>= 2 ; {BSm:.1f} kN (poliamida {k_pa*BSm:.0f} kN) ; {t["cabos"]:.0f} m', 'ABS 17: +1 por A/EN > 0,9', 'CAMBIA: 4 x 72 m Ø20 (longitud: lectura literal)'),
         ('Molinete', 'HWC3500 1,2 kW', f'tiro {F31:.2f} kN x 30 min a 9 m/min; freno {f45:.0f} kN', 'ABS 11.5: certificado de fabricante', 'ABIERTO: potencia/freno a certificar'),
         ('Certificados', 'sin tratar', 'Parte A 4: certificado del fabricante de todo el equipo', 'ABS: certificado/tipo', 'AGREGAR al informe C4')]
for f in filas: o('  | ' + ' | '.join(f) + ' |')
json.dump(dict(NE2=NE2, A=A1, A_sin_arrufo=A2, tabla=t, m_cadena=m_cad, m_estachas=m_est, m_remolque=m_rem, F31=F31, f45=f45, BS2=BS2, sw_tow=sw), open(os.path.join(SAL,'c4_ord794.json'),'w'))

# ======================= SALVAMENTO =======================
o('\n\n== H. ORD. 3/18 (V-local) vs Ord. 4-17 Ag.3 vs C4.4 ==')
o('3/18 4.6 (V-local, l. 256): "Las embarcaciones certificadas para el servicio de practicos cumpliran con las disposiciones de la Ordenanza Nº 4/17" -> las CANTIDADES las fija 4-17 Agregado 3 (zona I: maritima y Rio de la Plata). 3/18 conserva: (4.1) puntos 7 y 8 para todos los buques "salvo disposicion expresa" (el preambulo del 8 aclara que depende de la factibilidad tecnica en buques pequenos); Anexo 1/2 y Agregado 3-18 son analogia.')
o('3/18 Art. 4 deroga el Anexo 4 "Pirotecnia" de la Ord. 2/87 y el cuadro "Elementos de Salvamento" de su Anexo 5; la Ord. 4-17 Ag.3 dice "Pirotecnia: acorde a Ordenanza 2-87" -> la pirotecnia vigente de 2/87 fue sustituida por 3/18 Anexo 1 (1.4) [inferencia: consulta a Prefectura]: L < 24 m: 3 cohetes, 4 bengalas de mano, 2 fumigenas flotantes (pueden ser de mano).')
Lw_ = 19.5
filas2 = [
 ('Balsa inflable', '4-17 Ag.3 zona I: 100 % de las personas, zafa hidrostatica (nota 3); zonas II/III: NO SOLAS paquete E', 'Anexo 1 (3.1/3.2): 100 % por banda (+150 % si >185 kg o no trasladable); 8.6.5 zafa; 8.9.11 zafa si prof. > 4 m', 'HSC 8.10.1.1: 100 %, minimo 2', '1 balsa 12 pers.'),
 ('Chalecos', '4-17: SOLAS 100 % = 11', 'Anexo 1 2.2.1 carga 150 % = 16,5 (17); pasaje 105 %', 'HSC 8.3: 100 % + 10 %', '17'),
 ('Aros', '4-17 zona I: 4 (dos simples)', 'Anexo 1 2.1.3 carga 8-24 m: 2 ; 2.1.4 aro con rabiza >= 27,5 m a cada banda ; 2.1.6 >= 4 aros: la mitad con luz', 'HSC 8.3: luz+humo', '4 (2 con luz+fumigena, rabiza 30 m por banda)'),
 ('Pirotecnia', '4-17: "acorde a 2/87" (anexo derogado por 3/18)', 'Anexo 1 1.4: L < 24: 3 cohetes / 4 bengalas / 2 fumigenas', 'HSC 8.2.3: 12 cohetes', '6 / 6 / 2'),
 ('EPIRB', '4-17 no lo detalla', 'Anexo 1 1.3: G-EPIRB 406 MHz en gabinete en la cara externa de un mamparo lateral de la timonera, zafa hidrostatica; RdlP exterior: Anexo 2 1.3 idem salvo < 3 MN de costa', 'HSC 8.2', '1 G-EPIRB categoria 1'),
 ('SART / AIS-SART', '4-17 no lo detalla', 'Anexo 1 1.2: 1 por banda; con UNA sola embarcacion de supervivencia basta 1 (1.2.2)', 'HSC 8.2.1', '2 (1 por banda: mas exigente)'),
 ('VHF portatil', '4-17: 2 VHF fijos (el segundo independiente)', 'Anexo 1 1.1.1: 2 portatiles ; 1.1.3: con una sola balsa: 1', 'HSC 8.2', '2'),
]
for f in filas2: o('  | ' + ' | '.join(f) + ' |')
o('\n-- Cuando 3/18 pide MAS que C4.4 vigente --')
o('  (1) EPIRB: gabinete en la cara EXTERNA de un mamparo lateral de la timonera (Anexo 1 1.3.2): C4.4 lo tenia en el techo de la cabina (z 5,05, banda de estribor): reubicar en gabinete lateral exterior con zafa hidrostatica (el techo no es "mamparo lateral"); A3 mueve.')
o('  (2) Balsa por una u otra banda (8.6.8): la cuna elevada A3-217 lanza SOLO por babor por rampa. Con una balsa de 126 kg (< 185 kg de 3.1.2) y zafa hidrostatica (flota libre y se infla desde cualquier banda al hundirse) la lectura 4-17 (1 balsa 100 %) se mantiene; PERO para lanzamiento manual hacia estribor la balsa debe poder trasladarse en cubierta: cuna con rodillos y rampa en ambos portillos (45-57 kgf 2 personas, A4-200) -> propuesta A4: rampa/portillo a ambas bandas (A3) o 2.a balsa (+126 kg, decide Ana).')
o('  (3) Escala de embarco (8.4.5): escala de un solo tramo desde la cubierta hasta la flotacion con CALADO MINIMO con asiento 10 grados y escora 20 grados; "podran autorizarse otros medios de embarco para balsas" -> la rampa + escala 3,0 m son ese medio: el largo literal de 8.4.5 se calcula abajo (informativo).')
Tmin = c.calado_para_delta(Delta_rosca_sin_margen)
zd15 = float(c.zd(15.3))
fb_min = zd15 - Tmin
o(f'  Escala 8.4.5 literal: francobordo en x 15,3 en rosca sin margen = zd {zd15:.3f} - T {Tmin:.3f} = {fb_min:.2f} m (+ asiento 10 grados por proa: {(15.3-LCF)*math.tan(math.radians(10)):.2f} m ; + escora 20 grados a |y| 2,8: {2.8*math.sin(math.radians(20)):.2f} m) = {fb_min+(15.3-LCF)*math.tan(math.radians(10))+2.8*math.sin(math.radians(20)):.2f} m: inalcanzable para una escala portatil -> equivalencia (6.4) por rampa; en condicion normal (sin asiento/escora) {fb_min:.2f} m: la escala debe medir {fb_min+0.15+0.40+0.75:.2f} m (= francobordo + 0,15 + 0,40 + 0,75 de la formula A4-200): 3,0 m queda 0,12 m CORTA con calado minimo -> ADOPTAR 3,2 m (11 peldanos; +1 kg c/u).')
o('  (4) 8.4.2: puesto de reunion >= 0,35 m2/persona = 3,85 m2 (ya 3,90). 8.2.2: chalecos, aros y balsa MARCADOS con nombre y matricula. 8.2.1: carteles ilustrados de operacion junto a la balsa (simbolos IMO A.1116: C4.4.3). 8.6.1.3: 2 tripulantes preparan el embarco y el lanzamiento en < 5 min (rampa 45-57 kgf: OK). 8.6.4: boza permanente de la balsa amarrada al buque. 8.9.1: sin dispositivo de lanzamiento (balsa < 185 kg y embarco desde < 4,5 m de la flotacion: 1,7 m).')
o('  (5) 2.1.4 / 2.1.3: aro con rabiza flotante >= max(2 x altura de estiba s/ flotacion minima, 27,5 m); L < 15 m 15 m: aqui L = 21 -> 27,5 m: C4.4 usaba 30 m (cumple) ; 2.1.5-2.1.6: con 4 aros, la mitad (2) con luz de encendido automatico y SIN rabiza; los 2 con fumigena/rabiza van uno por banda: ya.')
o('  (6) 8.3 dotacion: personas con formacion para reunir y ayudar (los 3 tripulantes) y encargado de la balsa (8.3.3: en buques pequenos puede ser una persona familiarizada); 8.1.1: cuadro de obligaciones solo con > 10 tripulantes (aqui 3: no obligatorio, pero se recomienda un plano/instrucciones: Ord. 4-17 6/Ag.3); 9.1: el Certificado de Seguridad de la Navegacion lleva el INVENTARIO de salvamento (Anexos 4/5 del Agregado): el informe C4.4 debe incluir esa lista.')
o('  (7) 7.1: dispositivos aprobados u homologados por Prefectura tipo SOLAS; 7.3: balsas Tipo I ISO 9650-1 (no aplican: se usa SOLAS paquete A, que 4-17 exige con zafa).')
o('  (8) Zona: Ord. 4-17 zona I (maritima y Rio de la Plata) rige; si Prefectura aplicara 3/18 Anexo 2 (RdlP/fluvial) los requisitos serian menores en cohetes (igual 3) y EPIRB solo en RdlP exterior a > 3 MN de la costa: C4.4 queda por encima.')
o('  RESULTADO: la lista C4.4 (1 balsa 12 pers., 17 chalecos, 4 aros, 6/6/2 pirotecnia, G-EPIRB, 2 SART, 2 VHF) CUMPLE 4-17 y 3/18 (analogia) en cantidades; cambios: ubicacion del EPIRB (gabinete lateral), rampa a ambas bandas o 2.a balsa, marcado de equipos, inventario en CNSN, y la aprobacion tipo SOLAS (7.1) de cada articulo.')
o.close()
