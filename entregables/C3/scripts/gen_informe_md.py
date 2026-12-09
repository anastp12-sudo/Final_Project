#!/usr/bin/env python3
"""Arma informe/informe_C3.md y cuaderno_soldadura/cuaderno_uniones_C3.md desde los CSV canonicos de A4 (c3_salida v14.1)."""
import os, csv, re
HERE = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
A4 = os.path.join(RAIZ, 'calculos', 'agente4', 'c3_salida')
def rd(f): return list(csv.DictReader(open(os.path.join(A4, f), encoding='utf-8')))
def c(s): return str(s).replace('.', ',')


def aplicar_U20(rows):
    """U20 (orejeta de izado): la regla (3-2-13/1.5 con C = 0,50 DC) da w = 5,5 mm, pero la verificacion por tension de garganta exige w >= 8 mm: se adopta w = 8 mm (a = 0,7 w = 5,6 mm)."""
    for u in rows:
        if u['id'] == 'U20':
            u['soldadura_adoptada'] = 'doble continuo (DC), w 8 mm (exige la tensión de garganta; la fórmula de la regla da 5,5 mm)'
            u['w_pierna_mm'] = '8'; u['a_garganta_mm'] = '5.6'
            u['simbolo_regla_(3-2-13_Fig1)'] = 'w 8 (t = 5.6), ambos lados, DC'
            u['simbolo_ISO2553'] = 'z8 (a5.6) ambos lados, continuo'
            u['ref_regla'] = '[no tratado por la regla]: 3-2-13/Tabla 1 End Attachments 0.50 DC (w 5.5 mm) como cota inferior; verificado por tension de garganta (informe, 10.3)'
            u['nota'] = 'w >= 8 mm adoptado (tension de garganta 33 <= 36 N/mm2 con base 150 mm; informe 10.3); el minimo de la formula (5,5 mm) no alcanza'
    return rows
def tab(head, rows): return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(x) for x in r) + ' |' for r in rows])
ZON = rd('c3_valores_canonicos_zonas.csv'); PES = rd('c3_cierre_pesos.csv'); SEN = rd('c3_sensibilidad_ncg.csv'); UN = aplicar_U20(rd('c3_cuaderno_uniones.csv')); ADI = rd('c3_cierre_miembros_adicionales.csv')
# v14.2: c3_cierre_pesos.csv conserva v14.1; se aplica el canonico v14.2 (c3_valores_canonicos_v142.md, punto 3)
for _p in PES:
    if _p['pieza'].startswith('Tuneles de helice'): _p['central_kg'], _p['alto_kg'] = '223', '257'
    elif _p['pieza'] == 'CASCO ESTRUCTURAL REAL': _p['central_kg'], _p['alto_kg'] = '9678', '10005'
    elif _p['pieza'] == 'CASCO + CASILLA': _p['central_kg'], _p['alto_kg'] = '10711', '11038'


def luz(miembro, l_mm, zona):
    """Texto completo y corto del miembro que fija la luz (resultado 7.2); sin cortes de frase."""
    l = c(f"{int(l_mm)/1000:.2f}") + ' m'
    m = miembro.lower()
    if m.startswith('chapa'): return 'lado menor s: separación de longitudinales o cuadernas'
    if m.startswith('long. fondo'): return f'cuadernas, ℓ {l} (los atraviesan con collar; no los mamparos)'
    if m.startswith('long. costado'): return f'cuadernas, ℓ {l}'
    if m.startswith('long. cubierta'): return f'cuadernas o baos, ℓ {l}'
    if m.startswith('varenga'): return f'vagras de fondo y = 0,65 y 1,55 m (tramo mayor {l})'
    if m.startswith('vagra'): return f'cuadernas, ℓ {l} (bulárcamas BU en {zona})'
    if m.startswith('cuaderna'): return f'pantoque (varenga) y trancanil o bao, ℓ {l}'
    if m.startswith('bao lateral'): return f'costado y vagra de cubierta y = 1,6 m, ℓ {l}'
    if m.startswith('bao central'): return f'vagras de cubierta y = ±1,6 m, sin puntales, ℓ {l}'
    return 'ver texto'

def tabla_sec(csvname, zona):
    rows = []
    for r in rd(csvname):
        m = re.search(r'SM_req ([\d.]+) <= SM_prov ([\d.]+)', r['verificacion_y_miembro_que_fija_la_luz'])
        req = c(r['requerido']); prov = (c(m.group(2)) + ' cm^{3}') if m else '–'
        rows.append([r['miembro'], c(r['p_kPa']), f"{r['s_mm']} / {r['l_mm']}", c(r['sigma_a_Nmm2']), req, r['adoptado'], prov, c(r['margen']), luz(r['miembro'], r['l_mm'], zona)])
    return tab(['Miembro', 'p [kN/m^{2}]', 's / ℓ [mm]', 'σ_{a} [N/mm^{2}]', 'Requerido', 'Adoptado', 'Provisto', 'Margen', 'Miembro que fija la luz ℓ'], rows)

T_ZON = tab(['Zona', 'x [m]', 'Chapa fondo / costado / cubierta [mm]', 'Long. fondo', 'Long. costado', 'Long. cubierta', 'Vagra de fondo', 'Varenga', 'Cuaderna de costado', 'Bao lateral', 'Bao central (3,2 m)'],
            [[z['zona'], z['x_m'].replace('.', ','), f"{z['fondo_mm']} / {z['costado_mm']} / {z['cubierta_mm']}", z['long_fondo'], z['long_costado'], z['long_cubierta'], z['vagra_fondo'], z['varenga'], z['cuaderna_costado'], z['bao_lateral'], z['bao_central_3,2m']] for z in ZON])
T_PES = tab(['Pieza', 'Central [kg]', 'Bajo [kg]', 'Alto [kg]'], [[p['pieza'][:150], p['central_kg'], p['bajo_kg'], p['alto_kg']] for p in PES])
T_SEN = tab(['Caso', 'n_{cg} [g]', 'p fondo [kN/m^{2}]', 'Fondo E1/E3/E5b/E6 [mm]', 'Costado E3/E4/E5a [mm]', 'Varenga E3', 'Casco modelado [t]', 'Δ vs v14 [t]'],
            [[s['caso'], c(s['n_cg']), c(s['p_fondo_kPa']), f"{s['fondo_E1']}/{s['fondo_E3']}/{s['fondo_E5b']}/{s['fondo_E6']}", f"{s['costado_E3']}/{s['costado_E4']}/{s['costado_E5a']}", s['varenga_E3'], c(s['casco_modelado_t']), c(s['delta_t'])] for s in SEN])
T_ADI = tab(['Miembro', 'Luz [m]', 'Apoyos', 'Carga', 'Requerido', 'Adoptado', 'Provisto', 'Margen'], [[a['miembro'], c(a['luz_m']), a['apoyos'], a['carga'], a['requerido'], a['adoptado'], a['provisto'], a['margen']] for a in ADI[:-1]])
T_UN = tab(['Id', 'Unión', 'tp [mm]', 'C (Tabla 1)', 'Soldadura adoptada', 'w [mm]', 'a [mm]', 'Referencia de la regla'],
           [[u['id'], u['union'], u['tp_mm'] or '–', u['C'] or '–', u['soldadura_adoptada'], u['w_pierna_mm'] or '–', u['a_garganta_mm'] or '–', u['ref_regla'].replace('3-2-13/', '3-2-13/')] for u in UN])
T_SIMB = tab(['Id', 'Símbolo de la regla (3-2-13 Fig. 1)', 'Símbolo ISO 2553', 'Observación'], [[u['id'], u['simbolo_regla_(3-2-13_Fig1)'], u['simbolo_ISO2553'], u['nota'][:230]] for u in UN])

CAR = 'CARATULA|Alumna / grupo: [completar]|Docente / cátedra: [completar]|Fecha de entrega: [completar]|Legajo: [completar]|Autoría: [completar: nombre de la alumna]|Base: C0 v14, C1 v14 y C2 v14 (ejes paralelos, túnel parcial, motor D16 MH real); C3 v14.2 con n_{cg} = 2,496 g (servicio costero)|Estado: propuesta preliminar (versión C3 v14.2, 2026-12-09); el entregable C3 es independiente de los de C0, C1 y C2'

INF = CAR + '''

# Índice

INDICE

# Simbología y unidades

Se emplea el Sistema Internacional. La unidad náutica (nudo, kn) se convierte con 1 kn = 0,5144 m/s. La densidad del agua de mar es ρ = 1 025 kg/m^{3} y g = 9,80665 m/s^{2} (la regla usa 9,8 m/s^{2} en N_{3}). Las referencias del tipo «3-2-4/1.3.1» indican capítulo, sección y párrafo de ABS *Rules for Building and Classing High-Speed Craft*, ed. 2013, Part 3 (en adelante «la regla»); el texto está en `modelo/normativa_adjunta/ABS_HSC_estructura.txt`.

TABLA|Simbología utilizada en el informe
| Símbolo | Descripción | Unidad |
|---|---|---|
| L | eslora de la regla (3-1-1/3.1): 97 % de L_{w} | m |
| L_{w}, B_{w}, B, D | eslora y manga en la flotación, manga y puntal moldeados | m |
| d, T_{esc} | calado de escantillonado (3-1-1/9) | m |
| Δ | desplazamiento de plena carga (3-1-1/17.1) | kg, t |
| V_{m} | velocidad de diseño (3-1-1/25 y 3-2-2/1.1) | kn |
| n_{cg} | aceleración vertical en el centro de gravedad (3-2-2/1.1) | g |
| h_{1/3} | altura significativa de diseño (3-2-2 Tabla 1) | m |
| β_{cg}, τ | astilla muerta en el CG y ángulo de asiento | grados |
| N_{1}, N_{2}, N_{3} | constantes de la regla: 0,1; 0,0078; 9,8 | – |
| F_{D}, F_{V} | factores de área de diseño y de distribución vertical (figuras ilegibles [NV]; se adopta 1,0) | – |
| p | presión de diseño | kN/m^{2} |
| s, ℓ | separación y luz del miembro | mm, m |
| k | factor de proporción de la chapa (3-2-3/1.3) | – |
| σ_{a} | tensión admisible | N/mm^{2} |
| σ_{yw}, σ_{uw} | tensión de fluencia y de rotura del metal soldado (ZAT) | N/mm^{2} |
| t, t_{w}, t_{f} | espesor de chapa, de alma y de ala | mm |
| SM | módulo resistente de la sección del miembro con chapa asociada | cm^{3} |
| I | momento de inercia | cm^{4} |
| w_{ef} | ancho colaborante de chapa (3-1-2: mín(s; 60 t)) | mm |
| Q, C, K_{3} | factores del módulo de viga casco (3-2-1/1.1.1) | – |
| w, a | pierna y garganta del filete (a = 0,7 w) | mm |
| C | coeficiente de la Tabla 1 de 3-2-13 | – |
| DC | doble continuo (soldadura de filete a ambos lados, continua) | – |
| BU, VL | bulárcama reforzada; varenga local | – |
| #n | cuaderna n, en x = 0,5 n m desde el espejo | – |
| BH1…BH5 | mamparos estancos en #4, #11, #20, #28, #36 | – |
| [NV], [EST], [REF], [FIG], [REC], [PH] | no verificado en fuentes; estimado; referencia / orden de magnitud; figura ilegible; fórmula reconstruida del texto; placeholder | – |

NOTA|Rótulos: [NV] = dato o fórmula no verificable contra su fuente original; [EST] = estimación del proyectista sin norma; [REF] = «referencia / orden de magnitud» (incertidumbre de 30 % o más), nunca valor adoptado; [FIG] = la figura de la regla no es legible en el texto extraído; [REC] = fórmula reconstruida a partir de un texto con símbolos desordenados; [PH] = hipótesis de trabajo.

# Resumen

Este informe diseña y verifica la estructura de aluminio de la lancha de prácticos (L_{oa} 21,0 m, L_{w} 19,5 m, B 6,0 m, D 2,45 m, Δ 34,4 t, 21 kn de servicio) con la regla **ABS HSC 2013, Part 3**. Resultados principales:

- **Regla:** ABS HSC Part 3 (embarcación de gran velocidad según el Código HSC, 21 kn = 1,64 veces el umbral de 12,8 kn); la selección fue decidida por la alumna con la matriz de la sección 2.
- **Calado de escantillonado:** 1,10 m adoptado como cota; la definición literal de la regla (3-1-1/9) da 0,974 m (C1 v14, plena carga; T_{LL} de C1 = 0,970 m) (sección 3).
- **Material:** chapa y perfiles armados en 5083-H116; ángulos y planchuelas extruidos en 6082-T6; con las tensiones del metal soldado (ZAT) como admisibles.
- **Carga de diseño:** n_{cg} = 2,496 g (servicio costero, h_{1/3} = 2,5 m), presión de slamming de fondo 117,1 kN/m^{2}; sensibilidad con 1,42 g (mínimo de la regla, solo válido para servicio fluvial).
- **Espesores de chapa de fondo** (zonas E1…E6): 7/7/8/8/8/10/12 mm; costado 5/5/7/8/8/8/7 mm; cubierta 5/6/6/6/6/6/5 mm.
- **Verificación 6.1–6.5:** cumple en la cuaderna #14 (sala de máquinas), la #30 (proa, slamming) y el mamparo BH3 (#20); el margen más fino es +4 % (chapa de costado de #30).
- **Peso estructural real:** casco 9,68 t [9,35–10,00]; casco más casilla 10,71 t, 0,19 t por debajo de la banda de C0 (10,9–14,3 t); no se rellena con peso y no se modifica C0.
- **Planos:** plan de fondo, plan de cubierta, secciones #14 y #30, mamparo BH3 y cuaderno de detalles de soldadura (24 uniones U1–U24).

# 1. Alcance, método y declaración honesta

## 1.1 Objeto

Se resuelven los nueve resultados de la consigna C.3: selección de regla, calado de escantillonado, material, proveedor, soldadura, verificación en dos secciones y un mamparo estanco, esquemas de plan de fondo y cubierta, planos de secciones y cuaderno de uniones soldadas.

## 1.2 Fuentes de verdad

1. Cálculos canónicos de estructura (v14.1 con las correcciones de v14.2): `c3_valores_canonicos_v142.md`, `c3_v142_correcciones.txt`, `c3_v142_canonicos.csv` y el resto de los resultados, todos copiados en `modelo/datos/` (en el proyecto de cálculo provienen de `calculos/agente4/c3_salida/`; esa ruta no existe en el entregable).
2. Arreglo estructural y planos base de la geometría (proyecto de cálculo, `calculos/agente3/salida_c3/`); las cifras usadas están reproducidas en este informe y en `modelo/datos/`.
3. Verificación independiente de las cifras: la comprobación de la fórmula de n_{cg} originó el cambio de 1,42 g a 2,496 g (sección 7.1).
4. Fuentes F55 a F60 y F62 (`modelo/fuentes_adjuntas/`) y el texto de la regla (`modelo/normativa_adjunta/`).

## 1.3 Método

- Cálculo propio en Python (sin software comercial de elementos finitos): fórmulas de la regla aplicadas miembro por miembro, con las presiones de 3-2-2, el espesor de chapa de 3-2-3, el módulo de refuerzos de 3-2-4 y las gargantas de 3-2-13.
- Cada resultado numérico del informe se puede reproducir con `modelo/programas/` (copias de los programas de A4); las tablas se generan a partir de los CSV sin transcripción manual.
- Todos los espesores se redondean al comercial inmediato superior; los perfiles se eligen con relación SM_{prov}/SM_{req} ≥ 1,04 (selección ajustada; ≥ 1,05 en las correcciones v14.2). Abreviaturas: BU = bulárcama (varenga profunda), VL = varenga local; "fija la luz" = el miembro que determina la separación entre apoyos ℓ del miembro considerado.

## 1.4 Limitaciones declaradas

- **Part 2 y Part 4 de ABS no están disponibles:** el grado mínimo de material y las propiedades del metal soldado (Part 2, Cap. 5) y el cálculo del eje y del arbotante (Part 4) no se pudieron verificar; las propiedades de ZAT provienen de F57 (UR W25 y bibliografía), rotuladas como fuente no-regla [NV].
- **Figuras ilegibles [FIG]:** las figuras 3 y 5 de 3-2-2 (F_{D} y F_{V}) y la figura 4 (K_{v}) no son legibles en el texto extraído; se adopta F_{D} = F_{V} = 1,0 como cota superior (conservador: el piso de la Tabla 2 reduce el casco modelado en unos 0,6 t) y la fórmula de n_{cg} se reconstruyó del texto [REC] con todos sus términos (coincide con dos reconstrucciones independientes).
- **Espesores comerciales mayores de 8 mm:** el catálogo verificado (F58, Hydro) llega a 8 mm; los espesores de 10 y 12 mm (fondo de proa, techo de túnel, alas de vagras de cubierta) y las alas de 10 y 12 mm quedan rotulados [NV] hasta cotizar.
- **ZAT:** en los refuerzos soldados rigen σ_{yw} de 125 N/mm^{2} (5083) y 115 N/mm^{2} (6082-T6) de F57, no el límite elástico del metal base.
- **Sin cálculo directo, fatiga ni vibración** del asiento del motor; sin planos del fabricante del motor D16 MH (apoyos, rigidez, inclinación máxima) [NV].
- **Regla de regresiones (CLAUDE.md):** no se usó ninguna regresión como dato de diseño. Las fórmulas de la regla son de base física y no informan R^{2} ni n [NV]; Savitsky–Brown (0,96 g a H_{s} 4 m) y los pulsos de hélice (×1,5) figuran solo como orden de magnitud [REF] y no determinan ningún valor adoptado.

## 1.5 Diferencias respecto de C0, C1 y C2 originales

Este informe se apoya en la versión v14, que difiere de lo que se usó en C0, C1 y C2 originales (versión v13) en cuatro puntos que afectan a la estructura:

- **Motor real:** se usa el motor D16 MH con caja ZF 2050 A (1,974 a 2,100 t por línea, 19,4 a 20,6 kN estáticos y 24,3 kN de empuje) en lugar del valor de C0 (1,479 t por línea, 14,5 kN): +33 a +42 %. Cambian las bancadas, el izado (2,5 t por cáncamo en lugar de 2 t) y la elevación del motor (+0,03 m).
- **Ejes paralelos a crujía (y = ±1,10 m en toda la línea):** en las versiones originales las hélices estaban a |y| = 1,75 m con ejes divergentes (toe-out 7,13°); en v14 el eje es recto, sale por el forro en x = 3,66 m (varenga local #8, sin cuaderna #9) y el arbotante está en x = 1,875 m.
- **Túnel parcial de hélice** (d/D 4 %, techo y mamparo BH1 recortados): es estructura nueva que no existía en C0 (161 kg estimados en la propuesta v14; aquí 223 kg más 16 kg de arbotante = 239 kg, ver sección 10.1).
- **Δ de plena carga 34,4 t** (en C1 original 32,9 t) y n_{cg} de servicio costero (v14.1), no el mínimo de la regla que se había adoptado en v14.

Ninguno de estos cambios se retrotrae a C0, C1 o C2: son propuesta de la v14 aplicada por la alumna, y este entregable no los modifica.

# 2. Selección de la regla de construcción (resultado 1)

## 2.1 Criterios considerados

1. Alcance al tipo de buque (lancha de gran velocidad, aluminio soldado, L < 24 m).
2. Cobertura completa, del planchaje hasta las uniones soldadas.
3. Cargas de impacto y slamming para navegación costera con oleaje.
4. Soldadura, ZAT y simbología normalizada.
5. Accesibilidad del texto (la regla debe poder leerse y verificarse).
6. Reconocimiento por la PNA y antecedentes en lanchas de práctico.
7. Trazabilidad y verificación independiente.

Hechos que condicionan la elección (F55, F56, F43):

- **La lancha es de gran velocidad:** V ≥ 3,7 ∇^{1/6} = 6,60 m/s = 12,8 kn (Código HSC 1.4.30); 21 kn = 1,64 veces el umbral, por lo que corresponde una regla de alta velocidad.
- **La Ordenanza 4-17 (4.1.1)** admite «reglas reconocidas por la Prefectura o cálculo directo» y no exige clasificar el buque (F56); cuáles reconoce la PNA es [NV]. La regla se usa como «regla reconocida», sin clasificación.
- **ISO 12215-5** es aplicable por tamaño (L < 24 m), pero el texto es de pago y no está disponible; AMSA la excluye para lanchas de práctico por los impactos de embarco.
- El cintón de la Ordenanza 4-17 (4.1.3) se diseña aparte con cualquier regla.

## 2.2 Matriz de selección

Puntajes de 1 a 5 (juicio del proyectista, subjetivos; pesos de los criterios 0,20 / 0,20 / 0,15 / 0,10 / 0,15 / 0,10 / 0,10; `c3_criterios_regla.py`).

TABLA|Matriz de selección de la regla (puntajes subjetivos)
| Regla | Alcance | Cobertura | Impacto | Soldadura | Texto accesible | Práctico / PNA | Total |
|---|---|---|---|---|---|---|---|
| ABS HSC (Part 3) | 5 | 5 | 5 | 4 | 3 | 4 | **4,40** |
| DNV HSLC | 5 | 5 | 5 | 4 | 2 | 4 | 4,25 |
| LR SSC (Parte 7) | 5 | 5 | 5 | 5 | 1 | 5 | 4,20 |
| RINA HSC | 5 | 4 | 4 | 3 | 2 | 3 | 3,60 |
| BV NR 500/467 | 4 | 4 | 4 | 3 | 1 | 3 | 3,25 |
| ISO 12215-5/6 | 3 | 4 | 3 | 3 | 1 | 2 | 2,90 |

## 2.3 Justificación

- **Se adopta ABS HSC 2013, Part 3** por su alcance al tipo (embarcación de alta velocidad, L < 61 m, aluminio), su cobertura completa de planchaje, refuerzos, mamparos y soldadura (Tabla 1 de 3-2-13) y su accesibilidad (PDF público aportado por la alumna).
- **Honestidad sobre la matriz:** con 20 000 sorteos aleatorios de los pesos, ABS queda primero en el 72,7 % y LR en el 27,3 %; con peso de accesibilidad igual a cero, LR (4,76) supera a ABS (4,65). La preferencia por ABS es por accesibilidad del texto, no por superioridad técnica.
- **Alcance numérico verificado:** L = 18,91 m < 61 m (no aplican la verificación de olas de 3-2-1/1.1.2 ni el corte de viga); sí aplican mamparo de colisión y mamparos estancos (L ≥ 15 m, 3-2-5/1.3).

## 2.4 Archivo de la norma adjunto

El texto de la regla (11 414 líneas) está en `entregables/C3/modelo/normativa_adjunta/ABS_HSC_estructura.txt` (copia de `contexto/texto/ABS_HSC_estructura.txt`). Capítulos usados: 3-1-1 (definiciones), 3-1-2 (continuidad), 3-2-1 (viga casco), 3-2-2 (presiones), 3-2-3 (chapas), 3-2-4 (refuerzos), 3-2-5 (arreglo, mamparos), 3-2-9 (escotillas y tanques), 3-2-12 (protección, aluminio) y 3-2-13 (soldadura).

# 3. Calado de escantillonado (resultado 2)

## 3.1 Definición de la regla

La regla define (3-1-1/9, p. 5): «d es el calado, medido a la mitad de la eslora L desde la quilla moldeada hasta la flotación de verano estimada o la flotación de diseño a plena carga en el modo desplazamiento». L (3-1-1/3.1) es la distancia en la flotación de verano de la roda al eje de mecha, entre 96 % y 97 % de la eslora de flotación:

EQ|1|L = 0,97 · L_{w} = 0,97 · 19,50 m = 18,91 m  (3-1-1/3.1)

## 3.2 Valor adoptado y coherencia

- **Calado de diseño a plena carga (C1 v14):** T = 0,974 m a L_{w}/2 con asiento +9,9 cm por popa; máximo operativo en agua dulce 0,985 m (medio) y 1,035 m (popa). El calado de la línea de francobordo de C1 v14 es T_{LL} = 0,970 m, medido en x = 10,36 m (francobordo asignado 1 490 mm).
- **T_{esc} adoptado = 1,10 m** (propuesta), como cota que cubre el máximo operativo en popa (1,035 m) con una reserva de 0,065 m (6,3 %) y el calado de 1,10 m con que C1 prueba la avería (C1, sec. 12). No es T_{LL}: el T_{LL} de C1 v14 es 0,970 m.
- **Efecto en la regla:** d solo entra en la presión hidrostática de fondo (3-2-2/1.1.3), que no rige. Con la definición literal (0,974 m) la presión sería 34,5 kN/m^{2} en lugar de 35,7 kN/m^{2} (−3,4 %); la presión de slamming, que rige, no depende de d.
- **Francobordo (OM 5/03, 7.1):** F_{b} ≥ D − T_{esc} = 2,45 − 1,10 = 1,350 m; el francobordo real a plena carga es 1,476 m en agua de mar (D − T = 2,45 − 0,974; C1 asigna 1 490 mm medidos en x = 10,36 m) y 1,465 m en agua dulce (T = 0,985 m), con margen de 0,126 m y 0,115 m sobre 1,350 m.
- **Δ de escantillonado:** se usa el desplazamiento de plena carga real, Δ = 34,4 t (C1 v14), no el 44,09 t que corresponde a T_{esc} 1,10 m en C1 original (sobredimensionaría el slamming un 28 %).

# 4. Material (resultado 3)

## 4.1 Selección

TABLA|Materiales adoptados y propiedades (F57; UR W25; Part 2 de ABS no disponible [NV])
| Uso | Aleación y temple | R_{p0,2} / R_{m} base [N/mm^{2}] | σ_{yw} / σ_{uw} soldado [N/mm^{2}] | Observación |
|---|---|---|---|---|
| Chapa de casco, cubierta, mamparos, tanques; alma y ala de T armadas | 5083-H116 | 215 / 305 | 125 / 275 | H321 para t > 8 mm si no hay H116 [NV] |
| Ángulos, planchuelas extruidos | 6082-T6 | 260 / 310 | 115 / 170 | pierde 47 a 56 % en ZAT |
| Módulo elástico | – | E = 69 000 | – | – |

## 4.2 Criterios

- **Resistencia a la corrosión marina** y soldabilidad: 5083-H116 (Mg 4,5 %) está calificado para casco; 6082-T6 para refuerzos extruidos de catálogo.
- **ZAT:** en cordón continuo gobierna σ_{yw}, no el límite elástico del metal base; por eso el ahorro de 6082-T6 frente a 5083 puede ser nulo y se prefiere 5083 en perfiles armados.
- **Temperatura:** estructura de 5083 con T < 65 °C sostenida (sensibilización con Mg > 3 %; 3-2-12/7.15): aislar el escape y el entorno del motor.
- **Descartados:** 6061 y 6005A bajo el agua sin ánodos y pintura (UR W25); 5754 solo en interiores no estructurales.
- **Grado mínimo (6.1):** debe fijarlo Part 2, Cap. 5 de ABS [NV]; se adopta el grado naval estándar (5083-H116) con certificado 3.1 de sociedad.

# 5. Proveedores y catálogos (resultado 4)

## 5.1 Proveedores

TABLA|Proveedores evaluados (F58, 2026-12-07; V-extracto)
| Proveedor | Producto | Dimensiones verificadas | Apto para casco |
|---|---|---|---|
| Hydro (Njordal H116/H111) | chapa 5083 | 3 a 8 mm × 800–2 000 mm × 1 500–12 000 mm | sí (importación, certificado 3.1) |
| Hydro (marine standard items) | perfiles 6005A/6082 | ángulos 40×40×4 (0,823 kg/m), 50×50×5 (1,29), 60×60×6 (1,854); desiguales 60×40×4, 100×50×5 (1,965); bulbos HP 60×13…180×47; planchuelas 30×4…120×12; T 30×30×3…170×235 | sí |
| Speira (ex Hydro Rolled) | chapa y perfiles | cotizar | sí (importación) |
| Aluar (local) | chapa 5052 antideslizante; perfiles 6063 | «consulte» | no (no ofrece 5083 ni perfiles navales) |
| voestalpine Argentina | placa 5083 2 030×4 000 mm, 5–100 mm | placa de herramienta, sin certificado | no |

## 5.2 Catálogo adjunto

El catálogo con dimensiones de chapas y perfiles está resumido en la Tabla 5.1 y en `modelo/fuentes_adjuntas/F58_C3_proveedores_chapas_perfiles_aluminio.md` (con enlaces a los catálogos originales de Hydro y Aluar). Se verificaron geométricamente los pesos por metro de los ángulos con A = (a + b − t)·t y ρ = 2,70 t/m^{3}: 0,821 / 1,283 / 1,847 / 1,960 kg/m contra 0,823 / 1,29 / 1,854 / 1,965 kg/m (< 1 %). Las chapas pesan 2,66 t/m^{3} × t: 10,6 (4 mm), 13,3 (5), 16,0 (6), 21,3 (8), 26,6 (10) y 31,9 kg/m^{2} (12 mm).

## 5.3 Faltantes

- **Espesores comerciales > 8 mm [NV]:** fondo E5b (10 mm), E6 (12 mm), techo de túnel (10 mm), alas de vagras de cubierta (10 y 12 mm) y pata del arbotante (20 mm): sin catálogo verificado; no se inventaron escalones. Los escalones 4-5-6-8-10-12 mm son los habituales [NV]. Para cada una existe una alternativa con piezas ≤ 8 mm (sección 10.5).
- Plazo y costo: [NV]. La alumna debe adjuntar el catálogo real de chapa 5083-H116 cotizado.
- Los perfiles T de la tabla de zonas son armados (alma y ala cortadas de chapa 5083 de 4 a 8 mm); los ángulos y planchuelas son de catálogo 6082-T6.

# 6. Método de soldadura y electrodos (resultado 5)

## 6.1 Método

- **GMAW pulsado (ISO 4063-131) en argón 100 %** como proceso principal (espesores hasta unos 19 mm; mezcla Ar/He 50 a 75 % para espesores mayores): alta productividad, baja distorsión y soldadura en posición.
- **TIG (141)** para raíces finas, tapas y reparaciones.
- **Calificación:** procedimiento ISO 15614-2 y soldadores ISO 9606-2; EN ISO 15085 (F13). Parámetros (corriente, tensión, diámetro de alambre) [NV].
- **Precalentamiento** ≤ 66 °C («tibio a la mano»); temperatura máxima entre pasadas 121 °C durante ≤ 15 min (AWS D3.7).

## 6.2 Consumibles

TABLA|Alambres de aporte (F59)
| Unión | Alambre | Características |
|---|---|---|
| 5083 ↔ 5083, tanques integrales | ER5183 | R_{m} ≥ 276 MPa; DNV f_{w} = 144 contra 127 N/mm^{2} con ER5356 (+13 %) |
| 6082 ↔ 6082 y 5083 ↔ 6082 | ER5356 | Mg 5 %, buena ductilidad y color; f_{1} 0,48 para 6082 |
| Zonas con T > 65 °C sostenida | ER5654 [NV] | resistente a la sensibilización |
| Prohibido sobre 5xxx | ER4043 | fisura y resistencia menor |

Se preferirá un solo alambre de Mg alto por obra (5183 y 5356 como máximo). En la ZAT rige σ_{yw} (125 y 115 N/mm^{2}), de modo que el tamaño mínimo de la garganta y el cordón continuo en el fondo (slamming) importan más que la elección del alambre.

# 7. Cargas de diseño (3-2-2)

## 7.1 Aceleración vertical n_{cg}

La regla (3-2-2/1.1, p. 58) da para diseño temprano:

EQ|2|n_{cg} = N_{2} · (12 h_{1/3}/B_{w} + 1) · τ · (50 − β_{cg}) · V_{m}^{2} · B_{w}^{2} / Δ  [REC]

con N_{2} = 0,0078; τ = 4° (mínimo de la regla; calculado 3,99°); β_{cg} = 19,1°; V_{m} = 21,9 kn; B_{w} = 5,266 m; Δ = 34 400 kg y h_{1/3} de la Tabla 1 de la regla (p. 59). Para servicio costero (h_{1/3} = 2,5 m):

EQ|3|n_{cg} = 0,0078 · (12·2,5/5,266 + 1) · 4 · (50 − 19,1) · 21,9^{2} · 5,266^{2} / 34 400 = 2,496 g

Límites de la regla: n_{cg} ≥ 1,424 g (para L = 18,91 m < 24 m, interpolado entre 2,0 g a 12 m y 1,0 g a 24 m) y n_{cg} ≤ 1,39 + 0,256 V/√L = 2,679 g.

TABLA|n_{cg} según el servicio de la Tabla 1 de 3-2-2
| Servicio | h_{1/3} [m] | Fórmula [g] | n_{cg} adoptable [g] |
|---|---|---|---|
| Fluvial (Riverine) | 0,5 | 0,797 | 1,424 (mínimo) |
| Fluvial con nota 1 (h ≥ L/12 = 1,58 m) | 1,58 | 1,712 | 1,712 |
| **Costero (Coastal), base adoptada** | 2,5 | **2,496** | **2,496** |
| Alta velocidad (mar abierto sin restricción) | 4,0 | 3,770 | 2,679 (tope) |

**Decisión.** La lancha de prácticos opera en el mar abierto próximo a la boya de práctico (Bahía Blanca y Río de la Plata exterior): no es servicio fluvial. El texto de la regla no permite justificar 1,42 g: el mínimo solo rige con h_{1/3} = 0,5 m y aun así la nota 1 sube h_{1/3} a L/12. Se adopta **n_{cg} = 2,496 g**, con 2,679 g como tope de sensibilidad. La fórmula de n_{cg} se acepta por ser la de la regla (sin R^{2} ni n disponibles; no es un ajuste propio) y su reconstrucción del texto [REC] fue verificada de forma independiente. Savitsky–Brown (0,96 g a H_{s} = 4 m, fuera de rango de validez, sin R^{2} informado) es de otro orden (mar de 4 m y método distinto); es solo orden de magnitud [REF] y no se usa.

## 7.2 Presiones de diseño

EQ|4|p_{fondo} = N_{1} · Δ/(L_{w} B_{w}) · (1 + n_{cg}) · F_{D} F_{V} = 0,1 · 34 400/(19,5 · 5,266) · 3,496 · 1,0 = 117,1 kN/m^{2}  (3-2-2/1.1.2 [REC])

EQ|5|H = 0,0172 L + 3,653 = 3,978 m;  p_{d} = N_{3} (0,64 H + d) = 9,8 · (0,64 · 3,978 + 1,10) = 35,7 kN/m^{2}  (3-2-2/1.1.3)

TABLA|Presiones de diseño con F_{D} = F_{V} = 1,0 (cota alta [FIG]); v14 con 1,424 g contra v14.1 con 2,496 g
| Presión | v14 [kN/m^{2}] | v14.1 [kN/m^{2}] | Párrafo |
|---|---|---|---|
| Fondo, slamming | 81,2 | **117,1** (+44 %) | 3-2-2/1.1.2 |
| Fondo, hidrostática | 35,7 | 35,7 | 3-2-2/1.1.3 |
| Costado, slamming (K_{v} = 1,0) | 23,9 | 34,5 | 3-2-2/1.3.1 [REC] |
| Costado, slamming proa (K_{v} = 2,0) | 38,0 | 59,2 | 3-2-2/1.3.1 [REC] |
| Costado, hidrostática (y = 0,7 a 2,45 m) | 29,1 a 12,0 | 29,1 a 12,0 | 3-2-2/1.3.2 |
| Cubierta expuesta | 11,4 | 11,4 | Tabla 3 (0,20 L + 7,6) |
| Cubierta interior / alojamiento | 8,0 / 5,0 | 8,0 / 5,0 | Tabla 3 |
| Tanque de combustible (borde inferior z 0,2 m) | 28,5 | 37,4 | 3-2-9/9.1 |
| Mamparo estanco, pie de BH3 | 23,7 | 23,7 | 3-2-2/9.3 (N_{3} h) |

Fuerzas concentradas: izado 24,5 kN × (1 + 0,5 n_{cg}) = 55,1 kN por cáncamo; motor y reductor por línea 19,4 a 20,6 kN × (1 + 0,5 n_{cg}) = 46,3 kN (Tabla 3, «equipment foundations»).

## 7.3 Sensibilidad a n_{cg}

TABLA|Sensibilidad del casco modelado a n_{cg} (modelo por zonas, F_{D} = F_{V} = 1,0)
''' + T_SEN + '''

- La decisión importante es pasar de 1,42 a 2,50 g (+0,68 t de casco); entre el costero y el tope de la regla la diferencia es solo +0,12 t.
- Con el piso de F_{D} de la Tabla 2 (0,83 a s = 300 mm; 0,50 a s = 1 000 mm) la presión baja a 87,8–97,2 kN/m^{2} y el casco modelado a 8,92 t: la cota F_{D} = 1,0 es conservadora en unos 0,6 t.
- La velocidad es V_{m} = 21,9 kn (V_{max} libre de C2 v14 = 21,91 kn); la cota anterior de 22,24 kn pertenecía a v13 y no está vigente.

# 8. Arreglo estructural

## 8.1 Sistema y retícula

- **Sistema longitudinal** en fondo, costado y cubierta, con cuadernas transversales y los mamparos estancos de C0: BH1 a BH5 en x = 2,0; 5,5; 10,0; 14,0 y 18,0 m (#4, #11, #20, #28, #36).
- **Numeración:** #n en x = 0,5 n m desde el espejo (C0).
- **Paso de cuadernas:** 0,5 m en E1 (x 0–2 m); 1,0 m en E2 a E4 (x 2–14 m; 0,5 m junto a BH2); 0,5 m desde x = 14 m (zona de slamming, 0,3 L_{w} a proa) y en el pique (E6).
- **Bulárcamas BU:** #2 (arbotante/timón) y #12, #14, #16, #18 (apoyo de bancadas). Varengas locales VL: #3,5 (pie del arbotante, x 1,75 m) y #8 (pasacasco del eje, x 4,0 m).
- **Longitudinales:** fondo LF1 a LF8 en y = 0,30; 0,65; 0,90; 1,20; 1,55; 1,80; 2,10 y 2,40 m (paso proyectado 0,30 m; verdadero 0,31 a 0,36 m, mayor en proa por la astilla de 34° a 49°); costado LS1 a LS3 (3 por banda, paso 0,37 a 0,60 m); cubierta LC1 a LC7 en y = 0,4 a 2,8 m (paso 0,40 m). Quillote (vagra central) continuo #0–#36.
- **Zonas de escantillones:** E1 (0–2 m), E2 (2–5,5), E3 (5,5–10), E4 (10–14), E5a (14–16), E5b (16–18) y E6 (18–20,89 m, pique).

## 8.2 Esquemas de plan de fondo y de cubierta (resultado 7.1)

Los esquemas con cuadernas numeradas, miembros longitudinales y transversales, distancias entre ellos, mamparos y miembros principales de apoyo están en los planos C3_01 (plan de fondo) y C3_02 (plan de cubierta), reproducidos en las Figuras 12.1 y 12.2. En ellos:

- Cada cuaderna lleva su número #n; BH1 a BH5 están rotulados; las BU en rojo grueso y las VL en trazos.
- Las cotas entre mamparos son 2 000 / 3 500 / 4 500 / 4 000 / 4 000 / 2 890 mm; los pasos de cuadernas, 500 y 1 000 mm.
- La cadena de cotas transversales da la posición de cada longitudinal de fondo (300, 350, 250, 300, 350, 250, 300 y 300 mm).
- En cubierta se indican baos y longitudinales, las vagras y = ±1 600 con su perfil y luz por tramo, el vano de escotilla, las vagras de escotilla, las vigas de izado y la casilla; no hay puntales en crujía.

## 8.3 Escantillones por zona

TABLA|Escantillones canónicos por zona (`c3_valores_canonicos_zonas.csv`; chapas 5083-H116; ángulos y planchuelas 6082-T6)
''' + T_ZON + '''

## 8.4 Miembro que determina la luz de carga (resultado 7.2)

TABLA|Miembro que fija la luz de cada miembro estructural
| Miembro | Luz ℓ | Miembro que la fija |
|---|---|---|
| Chapa de fondo, costado y cubierta | lado menor s | separación de longitudinales (fondo 0,31–0,45 m; costado 0,45–0,61; cubierta 0,40) y cuadernas (ℓ = 1,0 o 0,5 m) |
| Longitudinales de fondo, costado y cubierta | 1,0 / 0,5 m | distancia entre cuadernas o baos; **no** los mamparos (los atraviesan con collar) |
| Varenga (piso) | 0,65–1,24 m | vagras de fondo (y 0,65 y 1,55 m) y quillote |
| Vagra de fondo | 1,0 / 0,5 m | bulárcamas BU (c/1,0 m) o cuadernas |
| Cuaderna de costado | 1,53–2,42 m | pantoque (varenga) y trancanil / bao |
| Bao lateral | 1,5 m | costado y vagra de cubierta y = ±1,6 m |
| **Bao central** | **3,2 m, sin puntales** | vagras de cubierta y = ±1,6 m |
| Vagra de cubierta y = ±1,6 | 3,5 / 4,5 / 4,0 / 4,0 m | mamparos estancos adyacentes |
| Vagra de bancada | 0,5–1,0 m | BU #12–#18; 4,5 m BH2–BH3 |
| Refuerzo de mamparo (BH3) | 1,43 m inferior / 0,99 m superior | trabe horizontal y pie / cubierta |
| Trabe horizontal de BH3 | 1,30 m | primarios verticales y = ±0,65 y ±1,55 m |
| Primarios verticales de BH2/BH3 | 2,42 m | cubierta de mamparos y forro |
| Viga de izado | 1,30 m | vagras de escotilla y = 0,45 y 1,75 m |
| Marco de escotilla | 2,0 m | BH2 y frente de casilla |

# 9. Verificación según la consigna 6.1 a 6.5

Se verifica en dos secciones típicas: **#14** (x = 7,00 m, sala de máquinas, zona E3, cuaderna reforzada BU) y **#30** (x = 15,00 m, zona de proa E5a sometida a slamming), y en el mamparo estanco **BH3** (#20, x = 10,00 m, apoyo de las bancadas).

## 9.1 Materiales, grado mínimo (6.1)

Chapa y T armadas en 5083-H116 (σ_{yw} 125 N/mm^{2}, σ_{uw} 275); extruidos en 6082-T6 (115 / 170). El grado mínimo de Part 2 Cap. 5 no se pudo verificar [NV] (sección 1.4). Las tensiones admisibles se toman del metal soldado: fondo 0,9 σ_{yw} en el 0,4 L central y 1,0 σ_{yw} fuera de él (3-2-3 Tabla 2); costado 0,55 σ_{yw}; cubierta 0,6 σ_{yw}; estanco 0,95 σ_{yw}; refuerzos de fondo 0,65 σ_{yw}; cubierta resistente de 6082-T6 0,33 σ_{yw}. Los valores efectivos figuran en la columna σ_{a} de {@s1} y {@s2}.

## 9.2 Resistencia y estabilidad de miembros (6.2)

**Resistencia global (viga casco, 3-2-1/1.1.1).**

EQ|6|SM_{req} = C_{1} C_{2} L^{2} B (C_{b} + 0,7) K_{3} C Q = 4,582 · 0,01 · 18,91^{2} · 6,0 · 1,15 · 1,30 · 0,90 · 2,197 = 290,8 cm^{2}·m

con C_{b} = 0,45 (mínimo de la regla para L < 35 m; el de C0 es 0,335), K_{3} = 1,30 [REC] (tope de la regla: con V = 21,9 kn la expresión da 0,70 + 0,30 · 21,9/(2,36 √18,91) = 1,34, que se limita a 1,30; 3-2-1/1.1.1), C = 0,90 (aluminio) y Q = 2,197 (6082-T6, el más desfavorable; 1,497 para 5083-H116). En la sección maestra (x = 9,75 m: chapa de fondo 8, costado 7 y cubierta 6 mm con los longitudinales): A = 1 196 cm^{2}, eje neutro z = 1,401 m, I = 1 014 cm^{2}·m^{2}, SM de cubierta 967 y de fondo 741 cm^{2}·m. **SM_{prov}/SM_{req} = 2,55 y I_{prov}/I_{req} = 4,86 (cumple).** Para L < 61 m no aplican 3-2-1/1.1.2 (olas) ni el corte de viga.

**Chapa (3-2-3/1.3):**

EQ|7|t = s √(k p / (1000 σ_{a}))  y  t ≥ 0,012 s  (rigidez)

Ejemplo, chapa de fondo en #14 (E3: s = 320 mm, ℓ = 1 000 mm, k = 0,500, p = 117,1 kN/m^{2}, σ_{a} = 0,9 · 125 = 112,5 N/mm^{2}): t = 320 · √(0,500 · 117,1/(1 000 · 112,5)) = 7,29 mm → adoptado 8 mm (+10 %).

**Espesores mínimos (3-2-3/1.3.3) y forro en zona de ejes (3-2-3/1.1).** Con L = 18,91 m, q_{a} = 115/σ_{ya} = 115/192,5 = 0,597 (σ_{ya} = 0,7 σ_{uw} = 0,7 · 275 = 192,5 N/mm^{2}, menor que 215 N/mm^{2}):

EQ|7a|t_{al,fondo} = 0,70 √(L q_{a}) + 1,0 = 0,70 · √(18,91 · 0,597) + 1,0 = 3,35 mm → mínimo 4,0 mm;  t_{al,costado/cubierta} = 0,62 · 3,36 + 1,0 = 3,08 → 3,5 mm;  t_{al,mamparo} = 0,52 · 3,36 + 1,0 = 2,75 → 3,5 mm

TABLA|Espesores mínimos de la regla (3-2-3/1.3.3) frente a los adoptados
| Elemento | Fórmula (3-2-3/1.3.3) | Calculado [mm] | Mínimo de la regla [mm] | Adoptado mínimo [mm] |
|---|---|---|---|---|
| Fondo (a) | 0,70 √(L q_{a}) + 1,0 | 3,35 | 4,0 | 7 (E1, E2) |
| Costado (b) | 0,62 √(L q_{a}) + 1,0 | 3,08 | 3,5 | 5 (E1, E2) |
| Cubierta resistente (c) | 0,62 √(L q_{a}) + 1,0 | 3,08 | 3,5 | 5 (E1, E6) |
| Mamparos estancos (d) | 0,52 √(L q_{a}) + 1,0 | 2,75 | 3,5 | 5 (BH3) |

Todos los mínimos se cumplen con holgura (rige la carga lateral o el 0,012 s). En la zona de arbotantes, ejes y escobenes (3-2-3/1.1) el espesor del forro debe ser **1,5 veces el de 3-2-3/1.3**: el fondo de E1 y E2 requiere 6,56 y 6,84 mm, es decir 9,84 y 10,26 mm en zona de pie del arbotante (x = 1,75 m) y de pasacasco (x = 4,0 m); la chapa de 7 mm no alcanza sola, de modo que se coloca un **doblador de 8 mm** (500 × 500 mm) soldado en el perímetro, con espesor combinado 7 + 8 = 15 mm ≥ 10,26 mm. El escobén, si se instala, va en el costado de E6 (6,89 mm requeridos → 10,3 mm en su zona): se resuelve con el mismo recurso (doblador de 4 mm o chapa local de 12 mm); su posición no está definida en el arreglo (pendiente).

**Condiciones de carga (3-2-2/1) y presión de proa de costado (3-2-2/1.3.3).** La regla exige revisar plena carga, media carga y carga ligera. Se evalúa solo la plena carga porque es la más severa: la presión de slamming es proporcional a Δ(1 + n_{cg}) con n_{cg} ∝ 1/Δ, de modo que Δ(1 + n_{cg}) = Δ + K crece con Δ (K constante para V, τ, β y B_{w} dados), y la plena carga (34,4 t) maximiza la presión; en carga ligera n_{cg} aumenta pero el producto disminuye. Para el costado de proa, la presión de la regla (3-2-2/1.3.3, α = 37°, β = 19,6°, L ≥ 30 m: p_{sf} = 43,8 kN/m^{2} sobre chapa, 13,5 sobre refuerzos) queda por debajo de los 59,2 kN/m^{2} adoptados en E5a y E6 con K_{v} = 2,0 [FIG], de modo que E6 de 7 mm (6,89 mm requeridos con 59,2) cumple con margen mayor con p_{sf}.

**Refuerzos (3-2-4/1.3):**

EQ|8|SM = 83,3 p s ℓ^{2} / σ_{a}  [cm^{3}]

Ejemplo, longitudinal de fondo en #14 (p = 117,1; s = 0,320 m; ℓ = 1,0 m; σ_{a} = 81,2 N/mm^{2}): SM_{req} = 83,3 · 117,1 · 0,320 · 1,0^{2}/81,2 = 38,4 cm^{3} ≤ SM_{prov} = 42,5 cm^{3} de T110×5+40×6 con w_{ef} = 320 mm (+11 %).

EQ|9|I = 260 p s ℓ^{3} / (K_{4} E)  y  t_{w} = 1000 p s ℓ / (2 d_{w} τ_{a})

Esbeltez (3-2-4/1.5.6 y 1.9.1): h_{w}/t_{w} ≤ 36,3 en general y ≤ 27,1 en zona de slamming; alas salientes ≤ 13 t_{f}.

### Sección #14 (S1, x = 7,00 m, zona E3, sala de máquinas)

TABLA#s1|Verificación en la cuaderna #14 con ABS HSC 2013 Part 3 (v14.1)
''' + tabla_sec('c3_abs_seccion_S1.csv', 'E3') + '''

La varenga (T180×8+100×5, +6 %) verifica corte de alma t_{w,req} = 7,65 ≤ 8 mm y h_{w}/t_{w} = 21,9 ≤ 27,1; la cuaderna de costado h_{w}/t_{w} = 34,8 ≤ 36,3; el bao central de 3,2 m sin puntales trabaja con +67 % de margen.

### Sección #30 (S2, x = 15,00 m, zona E5a, proa)

TABLA#s2|Verificación en la cuaderna #30 con ABS HSC 2013 Part 3 (v14.1)
''' + tabla_sec('c3_abs_seccion_S2.csv', 'E5a') + '''

El margen más fino de las secciones es la chapa de costado de #30 (+4 %: 7,71 mm requeridos con presión de slamming de costado de 59,2 kN/m^{2} y K_{v} = 2,0 [FIG], adoptado 8 mm); la cuaderna de costado T200×6+60×8 (ℓ = 2,42 m) tiene +9 %.

### Mamparo estanco BH3 (#20, x = 10,00 m)

Presión (3-2-2/9.3): p_{w} = N_{3} h = 9,8 · 2,42 = 23,7 kN/m^{2} en el pie de la chapa (no depende de n_{cg}; BH3 no cambia entre v14 y v14.1).

TABLA#bh3|Verificación del mamparo BH3. La trabe adoptada es T80×4+40×5 (c3_abs_BH3.csv y c3_cierre_BH3.csv v14.2)
| Miembro | p [kN/m^{2}] | s / ℓ [mm] | Requerido | Adoptado | Margen |
|---|---|---|---|---|---|
| Chapa (0,012 s rige) | 23,7 | 400 / 1 000 | 4,80 mm | 5 mm | +4 % |
| Refuerzo vertical inferior | 16,7 | 400 / 1 429 | 11,7 cm^{3} | L60×40×4 | +14 % |
| Refuerzo vertical superior | 4,9 | 400 / 993 | 1,6 cm^{3} | FB30×5 | +11 % |
| Trabe horizontal (ℓ 1,50 m sin primarios) | 9,7 | 1 211 / 1 500 | 20,8 cm^{3} | T80×4+40×5 (SM 22,48 cm^{3}) | +8,0 % |
| Trabe horizontal (ℓ 1,30 m con primarios) | 9,7 | 1 211 / 1 300 | 15,6 cm^{3} | T80×4+40×5 (SM 22,38 cm^{3}) | +43 % |
| Primario vertical exterior y = ±1,55 | 11,9 | 1 300 / 2 423 | SM 71,0 cm^{3}; interacción ≤ 1 | T180×6+70×8 | +108 % |
| Primario vertical interior y = ±0,65 | 11,9 | 1 300 / 2 423 | SM 71,0 cm^{3} | T160×6+60×6 | +39 % |

NOTA|Trabe de BH3: T80×4+40×5 con SM 22,48 cm^{3} contra 20,80 cm^{3} requeridos (ℓ 1,50 m: +8,0 %; I 164 ≥ 71 cm^{4}; t_{w,req} 3,27 ≤ 4 mm; h_{w}/t_{w} 18,8 ≤ 36,3). Con los primarios verticales (ℓ 1,30 m, w_{ef} 429 mm) el requerido baja a 15,63 cm^{3} y el margen es +43 %. El perfil T70×4+40×6 (SM 20,94 cm^{3}, +0,6 %) queda descartado por no alcanzar SM ≥ 1,05 del requerido. **Criterio de tensión:** σ_{a} = 0,85 σ_{yw} = 106 N/mm^{2} es el valor que da la regla para mamparos estancos (3-2-4 Tabla 1, «Watertight Bulkheads 0,85 σ_{y}», con σ_{y} = fluencia en estado soldado para el aluminio); queda cerrado el [NV] anterior, sin cambio de resultado.

Primarios y vagras de cubierta: la reacción de las vagras de cubierta sobre BH3 es 111 kN por lado (axial en los primarios, interacción 0,76 en T180×6+70×8, Euler 959 N/mm^{2} ≥ 1,2 σ_{ax}).

## 9.3 Continuidad de la estructura interna (6.3; 3-1-2/5.1, 3-2-5/1.1.1)

- **Longitudinales continuos** a través de las cuadernas con collares; terminan en cuaderna cuando hc(x) < y + 0,15 m; no terminan en mamparos.
- **Cambios de escantillón graduales** (ángulo ≤ 45°): saltos de chapa de fondo E5a 8 → E5b 10 mm y E5b 10 → E6 12 mm (salto ≤ 2 mm; sin bisel especial; bisel 1:3 de la unión a tope [NV]); varenga E4 → E5a (de 200 a 100 mm), coincidente con BH4; cuaderna E3 → E4.
- **Alineaciones:** BU #12 a #18 y BH2/BH3 alineados con las vagras de bancada (y = ±0,65 y ±1,55); vagras de cubierta y = ±1,6 continuas sobre BH2, BH3, BH4 y alineadas con los primarios verticales de mamparo (y = ±1,55) y con LF5.
- **Pasacasco:** varenga local VL #8 (x = 4,0 m) con abertura y collar para el eje de Ø105 mm; el eje cruza el forro a 0,053 m: condición de bocina tubular soldada al alma y al forro y doblador de 500×500×8 mm.
- **Varengas bajo el cárter** discontinuas entre y = 0,65 y 1,55 m en E3 (huelgo cárter–forro ≥ 50 mm); la carga la toma la vagra de bancada.

## 9.4 Estabilidad local (6.4; 3-2-3/1.5.1; 3-2-4/1.5.1, 1.5.6, 1.9.1)

EQ|10|σ_{E} = 0,9 m_{1} E (t/s)^{2} = 0,9 · 4 · 69 000 · (6/400)^{2} = 55,9 N/mm^{2} ≥ σ_{a} = 34,8 N/mm^{2}  (chapa de cubierta, 3-2-3/1.5.1)

- **Chapa de cubierta:** σ_{a} = 175/(0,9 · 1,497) · 198,2/741 = 34,8 N/mm^{2} (v14.1; SM_A = 741 cm²·m con chapa de fondo de 8 mm en E3 a E5a). Con 6 mm σ_{E} = 55,9 N/mm^{2} cumple (+61 %); con 5 mm (SM_A 719, σ_{a} 35,8) σ_{E} = 38,8 N/mm^{2} también cumpliría (+8 %). El valor de 40,2 N/mm^{2} pertenecía a v14 (SM_A 641 con fondo de 7 mm) y está superado: no debe mezclarse. **Se mantienen 6 mm** en E2 a E5 (propuesta: +61 % contra +8 %; con 5 mm el pandeo de cubierta sería el miembro más fino); el ahorro posible de 242 kg [EST, bruto] no se adopta y su decisión queda abierta (se mantienen 6 mm).
- **Chapa de fondo** E3 (s 320, t 8): σ_{E} = 155,3 N/mm^{2}; E4 (s 333, t 8): 143,4 N/mm^{2}: cumplen.
- **Longitudinales (3-2-4/1.5.5, β 1,2):**

EQ|11|σ_{E} = π^{2} E I_{a} / (A ℓ^{2}) = π^{2} · 69 000 · 76,6 cm^{4} / (25,4 cm^{2} · 1,0^{2} m^{2}) = 205 N/mm^{2} ≥ 1,2 σ_{a} = 41,7 N/mm^{2}  (L60×40×4)

(longitudinal de fondo T110×5+40×6: 849 N/mm^{2}). La constante C_{1} = 1 000 impresa en la regla da un valor 10 veces menor que el Euler físico; se usó el valor físico, conservador.
- **Almas y alas:** h_{w}/t_{w} ≤ 36,3 (27,1 en slamming) y alas salientes ≤ 13 t_{f} en todos los miembros (valores por miembro en {@s1} y {@s2} y en `c3_abs_verificacion.txt`).

## 9.5 Márgenes de corrosión (6.5)

- La regla **no discrimina** sobreespesor de corrosión para el aluminio (3-2-12/7 solo exige protección: sin cobre, plomo ni mercurio en pinturas, aislación entre aluminio y otros metales, ánodos y temperatura < 66 °C; 3-2-7 Tabla 4 solo para toberas). **Margen de corrosión adoptado: 0.**
- Orden de magnitud [REF]: con tasas de 0,005 a 0,02 mm/año [NV] y 25 años de vida de diseño (propuesta sin fuente), la pérdida uniforme sería 0,13 a 0,60 mm (1,6 a 10 % de 6 a 8 mm); el redondeo al espesor comercial aporta 0,13 a 1,0 mm. El riesgo real es el picado, el par galvánico (bocina y arbotante de acero o bronce) y la sensibilización por T > 65 °C.
- Protección: pintura anticorrosiva y antiincrustante sin cobre; ánodos Al-Zn-In; aislación dieléctrica aluminio–acero.

# 10. Miembros especiales

## 10.1 Túnel de hélice como estructura

Los dos túneles parciales (D_{t} 1,08 m, cielo a z = 0,770 m hasta x = 1,85 m y rampa de 12° hasta x = 2,995 m) son estructura nueva respecto de C0:

- **Techo:** por la regla, 7 mm (requerido 6,61 mm con 117,1 kN/m^{2}); **adoptado 10 mm** por los pulsos de presión de la hélice (huelgo de 0,04 m = 4 % D; factor ×1,5 sobre la presión de fondo, orden de magnitud [NV]).
- **Perfiles curvos** (anillos) **T140×6+50×8** cada 0,5 m (arco 0,95 m máximo; SM 85,7 cm^{3}; 3,22 kg/m; h_{w}/t_{w} 22 ≤ 36,3); largueros T100×6+50×8; rails 60×8; doblador de boca de 10 mm; BH1 recortado (cielo z 0,770 m; techo y perfiles hasta z 0,87 m bajo el piso de E1).
- **Masa neta de los dos túneles:** 223 kg [171 mínimo de la regla; 257 alto] más 16 kg de arbotante: **239 kg**, contra 161 kg de C0 [EST ±30 %: 113 a 209 kg]: +48 %, **fuera de la banda** por 30 kg (el mínimo de regla daría 187 kg, +16 %). El efecto en Δ es +0,04 a +0,09 t, absorbido por el margen del 15 % de C1 (no se toca Δ). Un segundo modelo independiente da 239 kg para el túnel solo, +7 % sobre los 223 kg: diferencia de modelo, ambos dentro de la banda [EST ±30 %].
- **Anillos:** el −6 % de una primera verificación salía de aplicar a un anillo (transversal) el σ_{a} = 0,65 σ_{yw} de un longitudinal de fondo. Con pulsos ×1,5 [NV] (p 175,7 kN/m^{2}, arco máximo 0,95 m, w_{ef} 314 mm), SM_{req} = 66,1 cm^{3} con 0,80 σ_{yw} (transversal) y 81,4 cm^{3} con 0,65 σ_{yw}. El T140×6+50×6 (SM 74,7) da +13 % y −8 %; el **T140×6+50×8** (SM 85,7) da **+30 % y +5,3 %**: cumple ambos criterios (+2,7 kg en los dos túneles; una verificación independiente da SM 87,5 cm^{3}, +7,6 % / +32,5 %).
- **Arbotante (pata única):** pérdida de una pala 22,8 kN × brazo 0,508 m; Z_{req} 103 cm^{3} (159 con 35,3 kN); pata 20×220 mm 5083 con penetración completa: Z 161 cm^{3} (+57 %; +1 % con 35,3 kN) [EST; Part 4 NV].

La Figura 12.7 reproduce el plano de referencia del túnel como estructura (sin re-rotular).

## 10.2 Bancadas del motor D16 MH con ZF 2050 A

- **Carga:** 2,100 t por línea (20,6 kN estáticos); factor (1 + 0,5 n_{cg}) = 2,248; empuje 24,3 kN; par de salida 6,83 kN·m. Caso de dimensionado: techo n_{cg} con un solo apoyo equivalente: 27,0 a 31,7 kN, SM_{req} 67 a 79 cm^{3}.
- **Disposición:** 4 vagras entre BH2 y BH3 (4,5 m) en y = ±0,65 m (altura 0,31 a 0,36 m) y y = ±1,55 m (pata alta, cara superior z = 0,79 m, altura 0,17 a 0,20 m), sobre BU #12–#18 (c/1,0 m, 0,5 m junto a BH).
- **Escantillón adoptado:** alma 8 mm + ala 100×10 [EST: rigidez del asiento; manual D16 MH [NV]], por encima del mínimo de regla (alma 6, ala 80×8): márgenes ×1,9 (A4) a ×3,1 (A3) con un solo apoyo equivalente; τ_{alma} = 37,6 ≤ 54 N/mm^{2}.
- **Huelgos:** cárter–forro 0,081 m (x = 6,5 m) a 0,104 m (x = 9,0 m) con el motor elevado 0,03 m (≥ 0,05 m); varengas E3 de 180 mm discontinuas bajo el cárter. El semiancho del cárter (0,535 m) es de la caja envolvente [NV].
- **Soldadura:** U8, C = 0,50 DC, w = 5,5 mm (a 3,85 mm), en toda la longitud.
- **Masa:** +175 kg de bancadas definitivas menos 45 kg de vagra de fondo y la reserva de 250 kg: −135 kg neto (rango −184 a −80).

## 10.3 Izado de motor ≥ 2,5 t por cáncamo

- **Disposición:** escotilla de 1,88 × 1,30 m en x = 5,62 a 7,50 m (opción B: no corta BH2), vagras de escotilla y = 0,45 y 1,75 m (T200×6+80×8, SM 188 ≥ 147 cm^{3}), vigas de izado desmontables y cáncamos en #12 y #14 (y = ±1,10 m).
- **Carga:** 2,5 t × 9,80665 = 24,5 kN por cáncamo, factor dinámico (1 + 0,5 n_{cg}) = 2,248: 55,1 kN.

EQ|12|M = P ℓ/4 = 55,1 · 1,30/4 = 17,9 kN·m;  SM_{req} = 10^{3} M/σ_{a} = 17,9 · 10^{3}/93,8 = 191 cm^{3}  (σ_{a} = 0,75 σ_{yw})

- **Viga de izado I224** (alma 200×6 + 2 alas 80×12, 8,4 kg/m): SM = 229 cm^{3} (+20 %). Un perfil T suelto no sirve (T220×8+100×10 da SM 94 cm^{3} del lado del alma, en tracción, contra 145 a 191 requeridos).
- **Observación:** con σ_{a} = 0,60 σ_{yw} (239 cm^{3} requeridos) el margen queda −4 %; el criterio 0,75 σ_{yw} de la regla se mantiene [propuesta].
- **Orejeta:** base de 150 mm (con 120 mm daba τ = 41 N/mm^{2} y no cumplía), w ≥ 8 mm: τ de garganta 33 ≤ 36 N/mm^{2}; tracción neta 47 ≤ 75 y aplastamiento 108 ≤ 215 N/mm^{2} [EST; la regla no trata cáncamos de izado].
- **Reacciones:** 27,6 kN por vagra de escotilla a BH2 y al frente de casilla.

## 10.4 Baos centrales de 3,2 m sin puntales y vagras de cubierta

- **Baos centrales** T200×6+70×8 (E3 y E4: SM 173 contra 104 cm^{3} requeridos, +67 %); sin puntales en crujía, apoyan en las vagras de cubierta y = ±1,6 m.
- **Vagras de cubierta y = ±1,6 m** (miembro primario nuevo; 3-2-4/1.3.1, σ_{a} = 0,75 σ_{yw}, w_{ef} = 750 mm):

TABLA|Miembros adicionales de v14.1 (c3_cierre_miembros_adicionales.csv; las alas > 8 mm están sin catálogo [NV])
''' + T_ADI + '''

La reacción de 111 kN por lado sobre BH2 y BH3 se transfiere a los primarios verticales; masa neta de las vagras de cubierta 231 kg (139 a 266 kg).

## 10.5 Alternativas con piezas de espesor ≤ 8 mm

El catálogo verificado (F58) llega a 8 mm. La base conserva las piezas de 10 y 12 mm con proveedor [NV]; cada una tiene una alternativa ≤ 8 mm calculada (`c3_v142_correcciones.txt`, punto 4) y aceptada solo como alternativa condicionada al proveedor (cifras no recalculadas pieza por pieza salvo el techo del túnel).

TABLA|Alternativas ≤ 8 mm frente a la base (masas [EST])
| Pieza | Base [NV] | Alternativa ≤ 8 mm | Resultado |
|---|---|---|---|
| Chapa de fondo E5b (p 117,1 kN/m^{2}, ℓ 500 mm) | 10 mm, s 453 mm | 8 mm, s ≤ 429 mm | +6 % de longitudinales; −22 kg de chapa |
| Chapa de fondo E6 | 12 mm, s 639 mm | 8 mm, s ≤ 429 mm | ~1,5× longitudinales; −23 kg de chapa, +2 kg de perfiles |
| Vagra de cubierta BH1-2 y BH4-5 | T250×8+120×6 y T250×8+150×6 | sin cambio (ya ≤ 8 mm) | SM 310 y 352 cm^{3}: +9 % |
| Vagra de cubierta BH2-3 | T300×8+100×12 | T250×8+200×8 | SM 505 cm^{3}, +7 % |
| Vagra de cubierta BH3-4 | T250×8+100×12 | T250×8+150×8 | SM 414 cm^{3}, +13 %; +1 kg en total de las cuatro |
| Viga de izado | alma 200×6 + alas 80×12 | alma 200×6 + alas 120×8 | SM 229 cm^{3} (+20 %), 8,3 kg/m igual; σ_{cr} del ala 484 N/mm^{2} (coef. 6,2 contra 2,7) |
| Bancada del motor | alma 8 + ala 100×10 | ala 100×8 | cumple la regla (pide 80×8); −4 kg en 4 vagras |
| Techo del túnel (pulsos ×1,5 [NV]) | 10 mm, 2 largueros (s 317 mm) | 8 mm con 3 largueros (s 238 mm; 7 mm alcanzan) | −6 kg (−18 kg con 7 mm) |
| Pata del arbotante | chapa 20×220 mm (Z 161 cm^{3}) | cajón soldado 76×236 mm, paredes 8 mm | Z 254 cm^{3} (≥ 161, +58 %); +0,45 kg |
| Dobladores y anillos de prensaestopa de 10 mm | 10 mm | 8 mm | −2 kg en total |

Las partidas de la sección 11 corresponden a la base; las alternativas cambian la masa en pocos kilogramos (orden de magnitud [EST]). Sin regresiones (R² n/a).

# 11. Peso estructural y banda de C0

TABLA#pesos|Peso estructural real del casco, por partidas (central y rango bajo–alto) [REF ±5 a 30 % según partida]
''' + T_PES + '''

- **Casco estructural real: 9 678 kg [9 348 a 10 005]**; casco más casilla 10 711 kg [10 381 a 11 038] (v14.2: +3 kg por los anillos del túnel; túnel neto 223 kg). Banda de C0 (casco 12,5 t + casilla 1,4 t): 10,9 a 14,3 t. El valor queda **0,19 t por debajo del límite inferior**, y el extremo alto del rango (11,04 t) ya entra en la banda; contra los 13,9 t de C0 la diferencia es −3,2 t (−23 %).
- v14 (n_{cg} 1,424 g) daba 10 033 kg, 0,88 t por debajo de la cifra actual; el aumento a 2,496 g agrega 0,68 t (+7,5 %).
- Un segundo cálculo con la geometría del arreglo reproduce el peso: 9 365 kg de casco (−3,2 %) y 10,40 t con casilla.
- **No se rellena con peso ni se modifica C0 o Δ:** la diferencia se atribuye a que C0 estimó por proporciones de eslora y manga; Δ de C1 (34,4 t) y la presión de slamming siguen siendo conservadores. La decisión sobre C0 corresponde a la alumna.
- Las partidas de piezas no modeladas (soldadura 93 kg, collares 109 kg, apoyo de ejes 121 kg, túnel 223 kg) son [EST] con base física pero sin planos de detalle.

# 12. Planos y cuaderno de uniones por soldadura (resultados 8 y 9)

## 12.1 Lista de planos

TABLA|Planos del entregable C3 (carpeta `planos/`; cada uno en .dxf, .pdf y .png)
| Plano | Contenido | Hoja / escala |
|---|---|---|
| C3_01_plan_de_fondo | cuadernas numeradas, mamparos, longitudinales, vagras de bancada, varengas, túnel, tanques, cotas, tabla de escantillones, miembro que fija la luz | A1 / 1:30 |
| C3_02_plan_de_cubierta | baos, longitudinales, vagras ±1,6 con perfil y luz, escotilla, izado, casilla, tabla de escantillones | A1 / 1:30 |
| C3_03_seccion_S1_cuaderna14 | sección #14, vista hacia proa, escantillones, cotas, bancadas, izado, motor, tabla de verificación | A2 / 1:20 |
| C3_04_seccion_S2_cuaderna30 | sección #30, vista hacia proa, escantillones, cotas, tabla de verificación | A2 / 1:20 |
| C3_05_mamparo_estanco_BH3 | BH3 (#20) vista hacia proa, refuerzos, primarios, trabe, cotas, tabla de verificación | A2 / 1:20 |
| C3_07_cuaderno_detalles_soldadura | 12 detalles típicos de uniones con símbolo de la regla | A2 / 1:1 |

Los planos DXF tienen capas normalizadas (`C3-CASCO`, `C3-CUADERNAS`, `C3-LONGITUDINALES`, `C3-VARENGAS-VAGRAS`, `C3-MAMPAROS`, `C3-BANCADAS`, `C3-TUNEL`, `C3-EQUIPOS`, `C3-COTAS`, `C3-TEXTO`, `C3-SIMBOLOS`, `C3-NIVELES`, `C3-EJES`, `C3-SOLDADURA`, `C3-ROTULO`, `C3-NUMERACION`, `C3-TANQUES`), unidades en mm y rótulo con escala gráfica y [completar]. Las secciones incluyen una figura humana de 1,75 m y el nivel de piso de la sala de máquinas (z = 0,700 m).

Las figuras siguientes reducen cada plano a una hoja A3 y son solo de consulta: los planos a su tamaño y escala, con todas las cotas, están en `planos/` (PDF y DXF).

A3APAISADO

VISTA|entregables/C3/planos/C3_01_plan_de_fondo.png|Plan de fondo (C3_01): cuadernas numeradas, mamparos, longitudinales, vagras, varengas y cotas.

VISTA|entregables/C3/planos/C3_02_plan_de_cubierta.png|Plan de cubierta (C3_02): baos, longitudinales, vagras de cubierta, escotilla, izado y casilla.

VISTA|entregables/C3/planos/C3_03_seccion_S1_sala_de_maquinas_cuaderna14.png|Sección S1, cuaderna #14, vista hacia proa (C3_03).

VISTA|entregables/C3/planos/C3_04_seccion_S2_proa_slamming_cuaderna30.png|Sección S2, cuaderna #30, vista hacia proa (C3_04).

VISTA|entregables/C3/planos/C3_05_mamparo_estanco_BH3_cuaderna20.png|Mamparo estanco BH3, cuaderna #20, vista hacia proa (C3_05).

VISTA|entregables/C3/planos/C3_07_cuaderno_detalles_soldadura.png|Cuaderno de detalles de soldadura (C3_07).

VISTA|entregables/C3/modelo/datos/A3_C3_200_tunel_estructura_v141.png|Plano de referencia del túnel como estructura (v14.1; sin re-rotular).

VERTICAL

## 12.2 Cuaderno de uniones por soldadura (resultado 9)

El cuaderno completo está en `cuaderno_soldadura/` (informe propio, `cuaderno_uniones_C3.csv` y el plano C3_07). Se aplica la regla ABS 3-2-13: el tamaño del filete se calcula con

EQ|13|w = t_{p} · C · (s/ℓ) + 1,5 mm,  w ≥ máx(0,3 t_{p}; 3,5 mm),  a = 0,7 w  (3-2-13/1.5 y 1.3)

con C de la Tabla 1 (p. 185) y s/ℓ = 1 para cordón continuo. Ejemplo U8 (bancada): w = 8 · 0,50 + 1,5 = 5,5 mm; a = 3,85 mm. Resumen de las uniones principales:

TABLA|Uniones por soldadura U1 a U24 (`c3_cuaderno_uniones.csv`)
''' + T_UN + '''

# 13. Sensibilidad, límites y pendientes

## 13.1 Qué mueve los resultados

- **n_{cg}:** de 1,42 a 2,50 g sube la chapa de fondo 1 a 2 mm y 35 de 56 perfiles; el costero a la cota de la regla agrega solo 0,12 t.
- **F_{D} = F_{V} = 1,0:** cota alta; el piso de la Tabla 2 baja 0,6 t.
- **Calado:** definición literal 0,974 m contra T_{esc} 1,10 m: −3,4 % en la hidrostática; sin efecto en el slamming.
- **E5b:** 8,20 mm requeridos se redondean a 10 mm (8 mm falta por 2,5 %); con separación ≤ 429 mm la chapa de 8 mm cumple (sección 10.5: +6 % de longitudinales, −22 kg de chapa).
- **E6:** A4 usa s = 639 mm (10,86 → 12 mm); con s ≤ 429 mm cumple 8 mm (~1,5× longitudinales; −23 kg de chapa, +2 kg de perfiles; sección 10.5); con el lado corto 500 mm bastarían 10 mm.
- **Túnel:** techo de 10 mm por pulsos ×1,5 [NV] sobre una presión de +44 %: doble conservadurismo; el mínimo de regla da 187 kg (con arbotante). Con 3 largueros el techo cumple con 7 u 8 mm (sección 10.5).

## 13.2 Pendientes y datos que faltan (a la alumna / A2)

- Catálogo de chapa 5083-H116 / H321 con espesores 10 y 12 mm y alas de 10 a 12 mm, y plazo de entrega (F58). Hay alternativa ≤ 8 mm para cada pieza (sección 10.5).
- Part 2 Cap. 5 de ABS (grado mínimo y propiedades soldadas), Part 4 (eje y arbotante) y las figuras 3 a 5 de 3-2-2 (F_{D}, K_{v}, F_{V}).
- Plano y manual del motor D16 MH (apoyos, rigidez del asiento, ancho real del cárter, límite de inclinación).
- Ranuras de soldadura (ISO 9692-3 / AWS D3.7 [NV]) y dimensiones de aberturas.
- **Resueltos en v14.2:** trabe de BH3 T80×4+40×5 (+8,0 %; criterio 0,85 σ_{y} verificado en 3-2-4 Tabla 1), σ_{a} de pandeo de cubierta 34,8 N/mm^{2} (el 40,2 era de v14), anillos del túnel T140×6+50×8 y alternativas ≤ 8 mm (sección 10.5). Queda por decidir si la chapa de cubierta baja a 5 mm (−242 kg [EST]); se mantienen 6 mm.
- Revalidar la línea de francobordo con T = 0,974 m y la regla GMc ≥ 2,30 m en C1.
- Verificar el huelgo del cárter D16 MH con las varengas de 200 mm y el anillo del túnel (anillo del túnel y varengas de bajo el cárter).
- Sin cálculo directo, fatiga ni vibración.

## 13.3 Autocrítica

- Los puntajes de la matriz de la regla son juicio del proyectista; la preferencia por ABS es por accesibilidad.
- El mínimo de la regla (1,42 g) se había adoptado en v14 sin verificar el servicio de la Tabla 1 (error de criterio detectado en la verificación independiente); se corrigió en v14.1.
- Selección de perfiles ajustada (margen 4 a 11 % en miembros principales) sin reservas adicionales.
- Piezas sin norma ni dibujo (pata del arbotante, zapatas, masa de pala, soldadura y collares) son [EST/PH].
- Sin regresiones con R^{2} < 0,8: no se usó ninguna como dato de diseño.

# Anexo A. Trazabilidad de las decisiones de diseño

TABLA|Trazabilidad de decisiones (fuente o cálculo que las respalda; estado)
| Tema | Fuente o cálculo | Estado |
|---|---|---|
| Regla y criterios | matriz de la sección 2; F55, F56, F61 | elegida por la alumna; criterios revisados |
| Calado de escantillonado | sección 3 (3-1-1/9; C1 v14) | propuesta; literal 0,974 m señalado |
| Material y ZAT | sección 4; F57 | propuesta |
| Proveedor y catálogo | sección 5; F58 | propuesta; > 8 mm [NV] |
| Soldadura | sección 6 y cuaderno (3-2-13); F59 | propuesta |
| Cargas y n_{cg} 2,496 g | sección 7; `c3_abs_cargas.txt`, `c3_sensibilidad_ncg.csv` | acordada |
| Chapas y perfiles #14 y #30 | sección 9; `c3_abs_verificacion.txt`, `c3_abs_miembros.csv` | acordada |
| Peso por piezas | sección 11; `c3_cierre_pesos.csv` | acordada (orden de magnitud) |
| Bancadas e izado | secciones 10.2 y 10.3 | acordada |
| Túnel | sección 10.1; `c3_cierre_miembros_adicionales.csv` | propuesta (observación de anillos) |
| Varenga local #8 y varengas bajo el cárter | secciones 9.3 y 10.1 | acordada (con condición) |
| Trabe de BH3, σ_{a} de cubierta, anillos del túnel, alternativas ≤ 8 mm, pesos v14.2 | `c3_valores_canonicos_v142.md`, `c3_v142_correcciones.txt`; 3-2-4 Tabla 1 | acordada |
| Arreglo y planos | sección 8 y 12; `planos/` | propuesta |

# Anexo B. Referencias

- ABS, *Rules for Building and Classing High-Speed Craft*, 2013, Part 3 (texto en `modelo/normativa_adjunta/`).
- Fichas F55 a F60 y F62 (reglas, PNA, aleaciones y ZAT, proveedores, soldadura, ejemplos de lanchas, carta de oleaje); Código HSC (F43); Ordenanza 4-17 PNA; OM 5/03 PNA.
- Hydro, *Njordal H116/H111* y *Marine standard items*; Aluar, catálogo técnico de transporte V0125.
- Registros de cálculo y de verificación del proyecto, copiados en `modelo/datos/` (sección 1.2).
'''

CUA = CAR + '''

# Índice

INDICE

# Simbología y unidades

Se aplica la simbología de soldadura de la regla ABS HSC 2013 Part 3, 3-2-13, Fig. 1: w es la pierna del filete, t (o a) la garganta (a = 0,7 w), s el paso y ℓ el largo de cada tramo en soldadura intermitente. El símbolo ISO 2553 equivalente se indica con z (pierna), a (garganta) y n × ℓ (e). AWS A2.4 [NV]. Las dimensiones están en mm.

TABLA|Simbología
| Símbolo | Significado |
|---|---|
| w, z | pierna del filete [mm] |
| a, t | garganta del filete = 0,7 w [mm] |
| t_{p} | espesor de la pieza más delgada [mm] |
| C | coeficiente de la Tabla 1 de 3-2-13 |
| s, ℓ | paso y largo de tramo de la soldadura intermitente [mm] |
| DC | doble continuo |
| FP | penetración completa |
| [NV], [EST] | no verificado en fuentes; estimado |

# 1. Criterios de la regla y del proceso

## 1.1 Tamaño de filete

EQ|1|w = t_{p} · C · (s/ℓ) + 1,5 mm  (3-2-13/1.5; continuo: s/ℓ = 1)

- **Mínimos:** w ≥ máx(0,3 t_{p}; 3,5 mm) y garganta a ≥ 0,7 w (3-2-13/1.3).
- **Abertura entre piezas** mayor de 1,0 mm: w + (abertura − 2,0) mm (1.1.2).
- **Chapas delgadas** (≤ 6,5 mm): la fórmula 1.7 no se usa (conservador).
- **Intermitente:** ℓ ≥ 75 mm (t_{p} ≥ 7 mm) o 65 mm; sin soldar ≤ 32 t_{p}; escalonado si t_{p} < 7 mm (1.9 y 1.5). Se adopta solo para baos y longitudinales de cubierta interiores (ℓ 65, s 130).
- **Extremos sin cartela:** DC en longitud ≥ altura del miembro y ≥ 0,125 de la luz o 100 mm (1.11.2).
- **Prohibido:** lapados > 6 mm (1.11.4); soldaduras de tapón o ranura sin aprobación (1.11.5).
- **Pieza más delgada t_{p}:** la regla usa la pieza más delgada de la unión; en U3, U5 y U15 la columna indica el espesor del miembro y el resultado no cambia, pues rige el mínimo de 3,5 mm.
- **Zona de proa (U1):** «proa L/4» es la zona a proa de 0,75 L = 0,75 · 18,91 = 14,18 m ≈ 14,2 m medidos desde el extremo popel de L (x = 0 de C0), es decir 0,25 L = 4,73 m hacia popa desde la roda.
- **Cáncamo de izado (U20):** la fórmula de la regla con C = 0,50 DC daría w = 8 · 0,50 + 1,5 = 5,5 mm, pero la tensión de garganta del cáncamo (33 ≤ 36 N/mm^{2} con base de 150 mm; informe 10.3) exige **w ≥ 8 mm** (a = 5,6 mm): se adopta w = 8 mm.

## 1.2 Proceso y consumibles

GMAW pulsado (131) en argón 100 % y TIG (141) para raíces y reparaciones; ER5183 para 5083–5083 y tanques; ER5356 para 6082–6082 y 5083–6082; ER5654 [NV] si T > 65 °C; sin ER4043 sobre 5xxx; calificación ISO 15614-2 y ISO 9606-2; precalentamiento ≤ 66 °C. En la ZAT rigen σ_{yw} de 125 N/mm^{2} (5083) y 115 N/mm^{2} (6082-T6).

# 2. Tabla de uniones U1 a U24

TABLA|Uniones por soldadura (`c3_cuaderno_uniones.csv`)
''' + T_UN + '''

# 3. Símbolos de soldadura por unión

TABLA|Símbolo de la regla (3-2-13 Fig. 1) e ISO 2553 por unión
''' + T_SIMB + '''

# 4. Detalles típicos

El plano C3_07 reúne 12 detalles típicos: refuerzo a forro (D1), varenga y vagra a forro (D2), varenga a vagra (D3), bancada del motor (D4), collar y extremos (D5), intermitente escalonado de cubierta (D6), mamparo estanco (D7), junta a tope de penetración completa (D8), trancanil (D9), tanque (D10), orejeta de izado (D11) y arbotante (D12). Cada uno indica la fórmula con valores y el artículo de la regla.

A3APAISADO

VISTA|entregables/C3/planos/C3_07_cuaderno_detalles_soldadura.png|Detalles típicos de uniones soldadas con símbolo de la regla (C3_07).

VERTICAL

# 5. Límites

- La Parte 3 de la regla no da dimensiones de ranura para juntas a tope: se usa ISO 9692-3 / AWS D3.7 [NV].
- **Preparación de ranura típica [NV; ISO 9692-3 / AWS D3.7]** para U21 a U24 (juntas a tope de penetración completa): ranura en V simple de 60° de ángulo incluido, talón de 2 mm y abertura de raíz de 2 a 3 mm para chapas de 6 a 8 mm; doble V (60°/60°, talón 2 mm) para espesores mayores; contra-soldadura de raíz con TIG. Son valores usuales del oficio, no de la regla.
- Parámetros de soldadura (corriente, tensión, alambre) [NV]; cáncamo de izado [EST] fuera de la regla.
- Las uniones de zonas con espesores > 8 mm dependen del catálogo de chapa, aún no cotizado [NV].
- El cuaderno es de propuesta; los detalles son esquemáticos [PH] y no reemplazan la especificación de procedimiento de soldadura (WPS) del astillero.
'''

if __name__ == '__main__':
    os.makedirs(os.path.join(RAIZ, 'entregables', 'C3', 'informe'), exist_ok=True)
    open(os.path.join(RAIZ, 'entregables', 'C3', 'informe', 'informe_C3.md'), 'w', encoding='utf-8').write(INF)
    open(os.path.join(RAIZ, 'entregables', 'C3', 'cuaderno_soldadura', 'cuaderno_uniones_C3.md'), 'w', encoding='utf-8').write(CUA)
    print('md OK', len(INF.split('\n')), len(CUA.split('\n')))
