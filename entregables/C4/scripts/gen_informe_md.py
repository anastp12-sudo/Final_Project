#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera entregables/C4/informe/informe_C4.md (fuente del informe C4) a partir de calculos/agente3/salida_c4s (cuadros CSV)
y de las cifras canonicas de calculos/agente4/c4_salida/valores_canonicos_C4.md (v3.1, 2026-12-10; ronda 4: Ord. 7/94 y 3/18). Las cifras de calculo se citan con su origen."""
import os, csv, re
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
S4 = os.path.join(RAIZ, 'calculos', 'agente3', 'salida_c4s')
OUT = os.path.join(RAIZ, 'entregables', 'C4', 'informe', 'informe_C4.md')
A7 = os.path.join(RAIZ, 'equipo', 'verificaciones_agente7.md')
def rd(n): return list(csv.reader(open(os.path.join(S4, n), encoding='utf-8')))
def tab(rows):
    o = ['| ' + ' | '.join(c.replace('|', '/').replace('\n', ' ') for c in rows[0]) + ' |', '|' + '---|' * len(rows[0])]
    for r in rows[1:]: o.append('| ' + ' | '.join(c.replace('|', '/').replace('\n', ' ') for c in r) + ' |')
    return '\n'.join(o)
def coma(s): return re.sub(r'(?<=\d)\.(?=\d)', ',', s).replace(' deg', '°').replace('deg)', '°)')   # 1.5 -> 1,5 en celdas de cuadros del plano

# ---- cuadros desde los CSV de A3 (fondeo, luces)
fon = rd('c4_cuadros_fondeo_amarre.csv'); fon = [['N', 'Elemento', 'Función en la maniobra', 'x / y [m]']] + [[r[0], coma(r[1]), r[2], coma(r[3])] for r in fon[1:]]
lu = rd('c4_luces_cuadros.csv')
i2 = next(i for i, r in enumerate(lu) if r and r[0].startswith('Condicion')); i3 = next(i for i, r in enumerate(lu) if r and r[0] == 'Marca')
cu1 = [['Nro. de luz', 'Función', 'Color', 'Alcance', 'Ángulo de visión', 'Posición x / y / z [m]', 'h s/cubierta [m]']] + [[coma(c) for c in r] for r in lu[1:i2 - 1]]
cu2 = [['Condición de navegación', 'Nros. de luces visibles simultáneamente']] + [r for r in lu[i2 + 1:i3 - 1] if r]
cu2 = [[c.replace('Regla 24(a)(v))', 'Regla 24(a)(v)): nota: > 200 m exige 3 luces de tope, Regla 24(a)(i); cabo de 72 m no lo alcanza') if 'remolque > 200' in c else c for c in r] for r in cu2]
mar = [['Marca', 'Descripción']] + [r for r in lu[i3 + 1:] if r and len(r) == 2]
vl = rd('c4_luces_verificacion.csv')
print(vl[0])
ver = [['ID', 'Verificación', 'Regla y valor exigido', 'Resultado', 'Cumple']]
for r in vl[1:]:
    if r[0] in ('V01','V04','V05','V06','V09','V10','V11','V12','V13','V14','V15b','V14b','V16','V17','V18','V19b','V20','V21','V22','V23','V24','V25'):
        fila = [r[0], coma(r[1]), coma(r[2] + ' → ' + r[3]), coma(r[4]), r[5]]
        if r[0] == 'V14b': fila[1] = 'Luz de popa L6 (z 3,75 m) y cofre de CO2: el cofre está a proa de L6 (143,8–153,4° del eje de popa), fuera del sector de ±67,5°; no obstruye (C4-V25; A3-229, A4-223)'
        ver.append(fila)

# ---- cuadros de incendio y salvamento: texto completo (A3 trunca la descripcion en el CSV; cantidades = canonicas A4 v3)
inc = [['N', 'Símbolo (dispositivo) [A.1116(30) / A.952(23), códigos F71]', 'Cant.', 'Descripción', 'Ubicación a bordo'],
 ['1', 'SIS052 / A.952 2.38 (panel de detección)', '1', 'Panel direccionable de 8 zonas (E1, E2, E3, E4, cabina, cocina, pañol, evacuación), alimentación principal + emergencia 24 V, repetidor de alarma sonora y luminosa, monitor de las cámaras de TV (HSC 7.7.1)', 'Cabina, consola (x 12,1 / y +1,3)'],
 ['2', 'A.952 2.41 (detector de humo)', '7', 'E1 (x 1,0), E2 (x 4,0), E3 (x 7,0 y x 9,2), E4 (x 11,6), cabina (x 7,9 y x 9,6)', 'Bajo cubierta y cabina'],
 ['3', 'A.952 2.41 var. (detector térmico / de llama)', '4', 'E3: llama UV/IR (x 8,0) y térmico (x 9,2); E2: térmico (x 4,0); E4: térmico en la cocina (x 13,3) ("otros factores" de HSC 7.7.1)', 'Bajo cubierta'],
 ['4', 'FES004 (A.1116) / A.952 2.40 (pulsador de alarma)', '6', 'Uno en cada salida: S_POP, S_LAT_E, S_LAT_B, pie de ESC_EMERG (E4), ESC_E3 y ESC_SM (HSC 7.7.1)', 'Cabina y cubierta'],
 ['5', 'FES001 / A.952 2.28 (extintor CO₂ 5 kg)', '2', 'Agente no conductor en el puesto de gobierno y en el acceso ESC_SM (HSC 7.7.4); no se ubica CO₂ en alojamientos', 'Cabina x 11,9 / y −1,4 y x 10,1 / y −0,45'],
 ['6', 'FES001 / A.952 2.28 (extintor polvo ABC 6 kg)', '5', 'Cabina popa (x 7,7), alojamiento E4 (x 13,8), cubierta junto a ESC_E3/ESC_AUX (x 5,9), cubierta junto a ESC_AUX2/ESC_POP (x 1,7) y cubierta de proa junto a ESC_PP (pañol)', 'Ver planta'],
 ['7', 'FES005 / A.952 2.22 (batería fija de CO₂)', '2', 'Dos cilindros de 45 kg en cofre ventilado de aluminio, FUERA de E2 (HSC 7.7.3.3.11/14), puerta hacia afuera, x 4,3–5,1, |y| 2,35–2,85', 'Cubierta de popa, babor (x 4,7 / y −2,6)'],
 ['8', 'FES011 / A.952 2.13 (mando de la extinción fija)', '2', 'Dos mandos independientes con llave rompible (HSC 7.7.3.4.5–6), accionables desde el puesto de gobierno; aviso previo de 30 s; parada de motores y ventiladores por presostato [propuesta]', 'Cabina, consola (x 12,5 / y −1,3) y local'],
 ['9', 'SIS026/SIS030, A.952 2.6–2.10 (cierres y válvulas)', '1', 'Tablero de emergencia: cierre de válvulas de los tanques TF_E y TF_B, mariposas y paro de ventiladores (HSC 7.5.3, 7.6)', 'Cabina, consola (x 12,5 / y −0,9)'],
 ['10', 'SIS023 / A.952 2.3 (motobomba contraincendio)', '2', 'Dos motobombas ≥ 25 m³/h con fuentes independientes (toma de fuerza en cada motor [NV: PTO del D16 MH] y eléctrica) (HSC 7.7.5)', 'E2/E3 (x 4,6–7,5 / y 0)'],
 ['11', 'SIS034 + A.952 2.27 (boca con manguera)', '3', 'Bocas en x 5,9 / y +1,9 (entrada a E3), x 13,4 / y +1,9 (proa de la casilla) y x 1,8 / y −1,9 (entrada a E2/E1); mangueras 2 × 15 m con lanza', 'Cubierta, ambas bandas'],
 ['12', 'A.952 1.1 (división clase A: A-60 y A-30)', '≈ 75 m²', 'A-60 en BH2, BH3 y cubierta de E3 (SeaRox FM 6050 ALU 75 mm, 5,3 kg/m²); A-30 en BH1 y cubierta de E2 (ISOVER SeaProtect Slab 66); paneles desmontables en ESC_MOT', 'BH1, BH2 (x 5,5), BH3 (x 10,0), cubiertas de E2/E3'],
 ['13', 'EES… / A.952 2.31 (manta ignífuga)', '1', 'Manta 1,2 × 1,8 m junto al anafe de inducción (2 × 1,2 kW, sin gas) + extintor', 'E4 cocina (x 13,6 / y +0,6)'],
 ['14', 'A.952 (plano de lucha contra incendios, HSC 7.9.2)', '1', 'Plano de incendio plastificado en el exterior de la casilla', 'Casilla (x 7,45 / y +1,0)'],
 ['15', '(sin símbolo en F71) cámara de TV, HSC 7.7.1', '2', 'Supervisión de E3 (2 × 551 kW) y de E2 desde el puesto de gobierno; monitor en consola [E2: criterio conservador de A4]', 'E3 x 7,5; E2 x 4,0 (techo); monitor x 12,3'],
 ['16', 'Equipos de bombero (HSC 7.10, por analogía)', '2', 'Traje, botas, casco, linterna, hacha, 2 ERA con recarga y cable de 30 m [NV: aplicabilidad a 21 m]', 'Cabina (x 9,5 / z 3,4)']]
sal = [['N', 'Símbolo (dispositivo) [A.1116(30) / A.952(23), códigos F71]', 'Cant.', 'Descripción', 'Ubicación a bordo'],
 ['1', 'LSS003 (E038) – balsa salvavidas', '1', 'Balsa inflable SOLAS A/B de 12 personas (Survitec Zodiac TOB, MK14 1 156 × 612 × 584 mm, 108 kg; 126 kg con cuna) en cuna elevada 0,25 m con rampa de 15° al portillo de babor y tobogán abatible al de estribor (lanzamiento por una u otra banda, Ord. 3/18 8.6.8; propuesta a confirmar por la alumna); zafa hidrostática y boza de 35 m', 'Cubierta de proa, babor x 14,75–16,0 / |y| 1,60–2,30'],
 ['2', 'MSS026 (arriar la balsa) – portillos, rampa y tobogán', '2', 'Portillos del pasamanos en ambas bandas (x 14,8–16,0; 1,20 m) con cadena y pestillo; rampa fija de la cuna a babor y tobogán abatible de 0,80 m a 15° a estribor; el pasamanos es continuo en el resto (Ord. 4-17 4.4.3)', 'Costados, x 14,8–16,0'],
 ['3', 'LSS009 (E044) – chaleco salvavidas', '11', 'Chalecos SOLAS 150 N con luz y silbato, uno por persona (P1–P8, T1–T3), bajo las butacas (Ord. 4-17 4.6.2.3)', 'Cabina, bajo butacas'],
 ['4', 'LSS009 (E044) – chalecos de reserva', '6', 'Cofre estanco con 6 chalecos, hasta 17 en total (150 %, analogía Ord. 3/18 2.2)', 'Cubierta de proa x 14,3 / y −2,0'],
 ['5', 'LSS008 (E043) – aro con rabiza y luz', '2', 'Aros con rabiza flotante ≥ 30 m y luz, una por banda (HSC 8.3.3)', 'Pasamanos de popa x 2,6 / y ±2,85'],
 ['6', 'LSS005 (E040) / LSS008.1 – aro con luz y humo', '2', 'Aros con luz de encendido automático y señal fumígena junto a cada puerta lateral (HSC 8.3.2)', 'Pasamanos x 10,2 / y ±2,85'],
 ['7', 'LSS017 (E052) – EPIRB 406 MHz', '1', 'McMurdo/Orolia SmartFind G8 (0,71 kg; con zafa 1,075 kg), zafa hidrostática, en gabinete en la cara externa del mamparo lateral de la timonera (Ord. 3/18 1.3.2)', 'Mamparo lateral de estribor x 8,8–9,0 / y +1,6 / z 4,45–4,85'],
 ['8', 'LSS012 (E047) / LSS016 (E051) – SART y VHF portátil', '4', '2 SART (uno por banda) y 2 VHF portátiles bidireccionales con cargadores en mochila de abandono (Ord. 3/18 1.1–1.2)', 'Consola x 12,3 / y +1,0'],
 ['9', 'LSS014 (E049) – pirotecnia', '14', '6 cohetes con paracaídas, 6 bengalas de mano y 2 fumígenas flotantes (mínimo Ord. 3/18 1.4: 3/4/2) [NV Ord. 2/87]', 'Cabina x 12,0 / y +1,35'],
 ['10', 'EES006 (E027) – botiquín', '1', 'Botiquín de primeros auxilios', 'Cabina x 7,9 / y −1,2'],
 ['11', '(sin símbolo en F71) dispositivo articulado de recuperación', '1', 'Dispositivo de rescate de hombre al agua (Ord. 4-17 6.1) con luz propia y torno 24 V; SWL 2,94 kN (≈ 300 kgf)', 'Estribor x 6,2–8,5 / y +2,9'],
 ['12', '(sin símbolo en F71) reflector, megáfono, linternas', '1 jgo', 'Reflector orientable 360° (25 m alrededor del espejo, 4-17 6.1.3); megáfono y 2 linternas en consola', 'Techo x 12,6 / y 0'],
 ['13', 'LSS018 (E053) – escala de embarco', '2', 'Escalas de 3,2 m (11 peldaños), una por portillo; L = 1,86 + 0,75 + 0,15 + 0,40 = 3,16 m con calado mínimo (francobordo 1,79–1,86 m > 1,5 m, Ord. 3/18 8.4.5, HSC 8.7.5)', 'Portillos x 14,8–16,0 / y ±2,6'],
 ['14', 'EES012 (E031) – alarma general y megafonía', '1', 'Pulsador de alarma general y megafonía', 'Cabina x 12,5 / y −1,0'],
 ['15', 'MES002/MES003 (E001/E002), MES001 (E032)', '8 + 1', 'Señales de salida de emergencia y de rutas (fotoluminiscentes) y puesto de reunión de 3,90 m²', 'Salidas de cabina, escotillas y x 14,0–16,0']]
a7txt = ''
if os.path.exists(A7):
    t = open(A7, encoding='utf-8').read()
    m = re.search(r'\n#+ [^\n]*C4[^\n]*\n(.*?)(?=\n#+ [^\n]*\bC[0-9]\b|\Z)', t, re.S)
    if m and len(m.group(1).strip()) > 40: a7txt = m.group(1).strip()
PREAMBULO = open(os.path.join(os.path.dirname(__file__), 'texto_c4.md'), encoding='utf-8').read()
def sub(m):
    k = m.group(1)
    d = {'FONDEO': tab(fon), 'CU1': tab(cu1), 'CU2': tab(cu2), 'MARCAS': tab(mar), 'VER': tab(ver), 'INC': tab(inc), 'SAL': tab(sal),
         'A7': a7txt or 'Al momento de generar este informe la sección C4 de `equipo/verificaciones_agente7.md` no contiene hallazgos (el Agente 7 no la había cargado). Cuando la cargue, se incorporan aquí y se regenera el informe (`gen_informe_md.py` los lee automáticamente).'}
    return d[k]
open(OUT, 'w', encoding='utf-8').write(re.sub(r'@@(\w+)@@', sub, PREAMBULO))
print('ok', OUT)
