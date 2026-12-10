# -*- coding: utf-8 -*-
"""C5.3 (A4): lubricacion de los 2 x D16 MH y los 2 x ZF 2050 A. Normas: HSC 10.2.5 y 10.2.4.1/.4-.8 [V-local]; HSC 7.5.2 (aluminio aceptado en carter y filtros) [V-local];
Ord. 4-17 4.7.1/4.7.2 (alarma de baja presion de aceite; instrumentos) [V-local]; MARPOL Anexo I y reglas de descarga/Ord. 1/20 [NV]. Volumen de carter D16, aceite ZF: [NV] -> [EST] con sensibilidad."""
from c5_comun import *
o = Out('c5_03_lubricacion.txt')
o('== C5.3 LUBRICACION (A4) ==')
P = 551.0
o('\n-- 1. Volumenes de aceite [EST/NV: fichas D16 MH y ZF 2050 A sin volumenes en lo leido] --')
v_carter = 50.0; v_filtros = 8.0; v_zf = 20.0   # L: carter (0,09 L/kW), filtros/enfriador/tuberias propios, reductor [EST]
o(f'  Carter D16 [EST]: {v_carter:.0f} L (0,09 L/kW; motores de 16 L tipicos 38-60 L: banda -25/+20 %) + filtros/enfriador {v_filtros:.0f} L = {v_carter+v_filtros:.0f} L por motor ; reductor ZF 2050 A [EST] {v_zf:.0f} L (banda 12-25 L).')
V_llen = 2*(v_carter+v_filtros) + 2*v_zf
o(f'  Primera carga total = {V_llen:.0f} L = {V_llen*RHO_OIL/1000:.0f} kg (aceite de los motores NO esta en el peso seco de ficha 1 750 kg).')
# consumo de aceite
E300 = 977.0*300/21.0
for soc, nm in ((0.3, '0,3 g/kWh (tipico bueno)'), (0.5, '0,5 g/kWh (limite de garantia tipico [NV])'), (1.0, '1,0 g/kWh (motor desgastado)')):
    m = E300*soc/1000
    o(f'  Consumo de aceite {nm}: energia de la travesia 300 MN a 21 kn = {E300:.0f} kWh -> {m:.1f} kg = {m/RHO_OIL*1000:.1f} L ({m/RHO_OIL*1000/(2*v_carter)*100:.0f} % de los carteres)')
o('  Tanques de C0 (arreglo A3): ACEITE_LIMPIO 120 L netos (118 L utiles) y ACEITE_SUCIO 120 L (E2, x 3,55-4,15, |y| 0,4-1,2, z 0,9-1,163; 126 L geometricos c/u).')
Vl, Vs = 118.2, 118.2
o(f'  Reserva: un recambio completo de UN motor ({v_carter:.0f} L) + un reductor ({v_zf:.0f} L) = {v_carter+v_zf:.0f} L = {(v_carter+v_zf)/Vl*100:.0f} % de la reserva limpia ({Vl:.0f} L): queda {Vl-(v_carter+v_zf):.0f} L; reponer 300 MN a 1 g/kWh = {E300/1000/RHO_OIL*1000:.0f} L: CUMPLE ampliamente.')
o(f'  Aceite usado: cambio de UN motor + su reductor = {v_carter+v_zf:.0f} L (+filtros ~{v_filtros} L de residuo) <= {Vs:.0f} L ({(v_carter+v_zf+v_filtros)/Vs*100:.0f} %): cabe; el cambio de AMBOS motores y reductores = {2*(v_carter+v_zf):.0f} L = {2*(v_carter+v_zf)/Vs*100:.0f} % -> se hace en dos tandas o con descarga a tierra entre ellas. Si el carter fuera 60 L (+20 %): {2*(60+v_zf):.0f} L = {2*(60+v_zf)/Vs*100:.0f} %: la reserva y el tanque sucio siguen alcanzando para un motor.')
# ---------- 2. lineas y bombas de trasiego
o('\n-- 2. Trasiego (llenado/ cambio de aceite) --')
Qb = 10.0/1000/60
for d, nm in ((0.016, 'DI 16 (Ø20x2)'), (0.013, 'DI 13 (Ø16x1,5)')):
    for T, nu in ((15.0, 1.5e-4), (40.0, 9.0e-5), (70.0, 2.5e-5)):
        dp, v, Re, f = dp_linea(Qb, d, 6.0, 4*0.75+1.0, RHO_OIL, nu)
        o(f'    10 L/min por {nm} a {T:.0f} C (nu {nu*1e6:.0f} cSt SAE 15W-40 [EST]): v = {v:.2f} m/s, Re {Re:.0f} ({"laminar" if Re<2300 else "turbulento"}), dp (6 m, 5 K) = {dp/1e3:.1f} kPa')
o('  ADOPTADO: lineas Ø20x2 inox (DI 16) con v <= 1 m/s; bomba de engranajes 24 V de 10 L/min (0,6 m3/h), presion 3 bar, reversible: (a) extrae aceite usado del carter de cada motor y del reductor por su valvula de vaciado (flexible + valvula de bola con tapon) hacia ACEITE_SUCIO; (b) repone desde ACEITE_LIMPIO a cada carter y reductor (manifold de 5 valvulas de bola en E2/E3 con cartel). Tiempo de cambio: 58 L a 10 L/min = %.0f min.' % (58/10))
o('  Potencia de la bomba: Q dp = 10/60000 x 300 kPa = %.0f W hidraulicos, ~%.0f W electricos (~%.0f A a 24 V, intermitente); alternativa: bomba manual de palanca de doble efecto (se cuenta ambas: manual en emergencia).' % (10/60000*300e3, 10/60000*300e3/0.35, 10/60000*300e3/0.35/24))
o('  Descarga del aceite usado: a tierra (instalacion portuaria, conexion de brida estandar en cubierta; "conexion universal de descarga" de MARPOL Anexo I Reg. 13: [NV]); NO hay descarga al mar; tanques sucio y sentinas/lodos (100 L) con conexion a tierra por la misma toma.')
# ---------- 3. normativa
o('\n-- 3. Disposiciones aplicables --')
for t in ('HSC 10.2.5 [V-local]: lo de 10.2.4.1 y 10.2.4.4-10.2.4.8 (fuga, no sobre superficies calientes, goteo, medicion del nivel, rebose a lugar seguro) + (.1) ventanillas indicadoras permitidas si resisten fuego; (.2) tubos de sondeo en maquinas con cierre; (.3) tanques de aceite < 500 L (los de 120 L) pueden NO tener valvulas de cierre por telemando: se omiten las valvulas remotas de aceite y se usan valvulas de bola con manija (simplifica y reduce peso).',
          'HSC 7.5.2 [V-local]: el aluminio se acepta en los colectores de aceite (carter) y alojamientos de filtros montados en el motor; los tanques de aceite de reserva de E2 (PI >= 60 C) pueden estar en zona de riesgo si son de acero o equivalente: E2 es "B para tanques" (A3-219): aluminio aceptable, A3 conserva el rotulo.',
          'Ord. 4-17 4.7.1/4.7.2 [V-local]: alarma VISUAL y SONORA de baja presion de aceite y alta temperatura de refrigeracion en timoneria y sala de maquinas; instrumentos en ambos puestos de: rpm, presion de aceite, temperatura de agua, carga de baterias (V/A). Se agregan (practica) temperatura/presion de aceite del reductor y nivel de los tanques de aceite.',
          'Ventilacion del carter: cerrada con separador de neblina de aceite y retorno al carter (estandar D16 [NV]); sin tubo de venteo al exterior; si el fabricante pide venteo se conduce a cubierta con trampa (HSC 10.2.4.8).',
          'Uniones y pantallas (HSC 10.2.2): lineas de aceite fuera de superficies calientes, flexibles aprobados solo hasta el motor; bandeja de goteo bajo manifold de aceite y bombas.'):
    o('  - ' + t)
# ---------- 4. masas
o('\n-- 4. Masas y centros [EST +-30 %] --')
it = []
def add(n, m, x, z, y=0.0): it.append(dict(n=n, m=m, x=x, y=y, z=z)); o(f'  {n:76s} {m:6.1f} kg  x {x:5.2f} y {y:+5.2f} z {z:4.2f}')
add('aceite de carter y filtros de 2 motores (2 x 58 L x 0,88)', 2*(v_carter+v_filtros)*RHO_OIL/1000, 7.75, 1.0)
add('aceite de los 2 reductores ZF (2 x 20 L x 0,88)', 2*v_zf*RHO_OIL/1000, 6.9, 0.95)
add('tubo Ø20x2 inox lineas de trasiego (~18 m) + aceite dentro', 18*tubo_masa(0.02, 0.002) + 18*area(0.016)*RHO_OIL, 5.0, 1.2)
add('bomba de trasiego 24 V reversible + bomba manual + manifold 5 valvulas', 7.0+3.5+4.0, 4.8, 1.0)
add('5 flexibles de vaciado con valvula/tapon', 5*0.8, 7.0, 0.85)
add('sensores de presion/temperatura de aceite (motores y reductores), cableado, nivel de tanques', 6.0, 7.5, 1.2)
add('bandeja de goteo, soportes, abrazaderas', 10.0, 5.0, 1.0)
mt = sum(i['m'] for i in it); mflu = it[0]['m'] + it[1]['m']
o(f'  TOTAL lubricacion = {mt:.0f} kg (de los cuales {mflu:.0f} kg son aceite de carteres y reductores) (centro x {sum(i["m"]*i["x"] for i in it)/mt:.2f}, z {sum(i["m"]*i["z"] for i in it)/mt:.2f})')
json.dump(dict(items=it, V_llen=V_llen, v_carter=v_carter, v_zf=v_zf), open(os.path.join(SAL5, 'c5_lubricacion.json'), 'w'))
o.close()
