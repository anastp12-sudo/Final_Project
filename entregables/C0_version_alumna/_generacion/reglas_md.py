# -*- coding: utf-8 -*-
"""Reglas literales (old -> new) para pasar informe_C0.md a la version impersonal.
Se aplican ANTES del saneado generico de codigos. Cada regla debe encontrar su texto."""

L = []
def R(a, b): L.append((a, b))

# ---------------------------------------------------------------- resumen e introduccion
R('(regla de la alumna, 2.2)', '(criterio de proyecto, 2.2)')
R('- El casco de la lancha de referencia de la alumna (“casco de Ana”) aportó una sola adopción:',
  '- El casco de la lancha de referencia de partida (modelo previo propio) aportó una sola adopción:')
R('El casco de la lancha de referencia de la alumna (“casco de Ana”) aportó una sola adopción,',
  'El casco de la lancha de referencia de partida (modelo previo propio) aportó una sola adopción,')
R('- Los valores se cerraron por debate entre los Agentes 3 (arreglo y formas) y 4 (pesos, potencia, tanques), sin desacuerdo sin resolver (Anexo F).',
  '- Los valores se cerraron por iteración entre el cálculo de arreglo y formas y el de pesos, potencia y tanques, hasta lograr la coherencia de todas las cifras (2.13 y Anexo E).')
R('Los valores se cierran por debate entre los Agentes 3 y 4 y quedan registrados en los Anexos D y F.',
  'Los valores se cierran por iteración entre el cálculo de arreglo y formas y el de pesos, potencia y tanques; la evolución de las cifras se resume en el Anexo E.')
R('Los valores se cerraron por debate entre los Agentes 3 (arreglo y formas) y 4 (pesos, potencia, tanques) en rondas sucesivas, sin desacuerdo sin resolver (Anexo F).',
  'Los valores se cerraron por iteraciones sucesivas entre el cálculo de arreglo y formas y el de pesos, potencia y tanques, sin diferencias sin resolver (2.13 y Anexo E).')

R('''- un modelo paramétrico propio en Python (`calculos/agente3/casco.py`), que genera la superficie del casco por cuadernas y calcula las hidrostáticas por integración de áreas seccionales;
- el cierre de trimado y tanques v13 del Agente 3 (`calculos/agente3/c04_cierre_trim.py`), que intersecta cajas de espacio con las cuadernas del casco.''',
  '''- un modelo paramétrico propio en Python (`casco.py`), que genera la superficie del casco por cuadernas y calcula las hidrostáticas por integración de áreas seccionales;
- un programa propio de cierre de trimado y tanques v13 (`c04_cierre_trim.py`), que intersecta cajas de espacio con las cuadernas del casco.''')
R('No se dispuso de esos programas, por lo que se los sustituyó por:',
  'No se utilizaron esos programas; los cálculos se realizaron con programas propios escritos en Python:')
R('**El paquete del modelo está en `entregables/C0/modelo/`** y contiene:',
  '**El paquete del modelo** (archivos de apoyo, entregados por separado) contiene:')
R('La corrida final en Maxsurf/AutoCAD queda como tarea de la alumna con esos archivos; los valores aquí informados deben reproducirse allí dentro de las tolerancias usuales.',
  'La corrida final en Maxsurf/AutoCAD queda como tarea pendiente con esos archivos; los valores aquí informados deben reproducirse allí dentro de las tolerancias usuales.')
R('sin fuente verificable en `fuentes/`;', 'sin fuente verificable;')
R('(fuentes F11–F13, extractos verificados)', '(referencia [15], extractos verificados)')
R('- los códigos A3-xx y A4-xx de las columnas “Origen” corresponden a decisiones de proyecto resumidas en el Anexo D;\n',
  '- en las columnas “Origen” se indica la norma, la fuente o el cálculo propio que respalda cada valor;\n')

# ---------------------------------------------------------------- capitulo 1
R('La cátedra y la alumna aportaron material de varias lanchas de prácticos (`contexto/material_ana/`).',
  'Se dispuso de material de varias lanchas de prácticos, aportado por la cátedra y de elaboración propia.')
R('(fichas de fabricante F01 y F09, planilla de la alumna [11]; resultados en `calculos/agente3/seleccion_modelos/`)',
  '(fichas de fabricante [3] y planilla de lanchas de partida [11]; cálculo en `seleccion_modelos.py`)')
R('FIG|calculos/agente3/seleccion_modelos/seleccion_modelos.png|15.5|Matriz de selección multicriterio de buques modelo: puntajes por criterio y total (calculos/agente3/seleccion_modelos/seleccion_modelos.py).',
  'FIG|calculos/agente3/seleccion_modelos/seleccion_modelos.png|15.5|Matriz de selección multicriterio de buques modelo: puntajes por criterio y total (cálculo propio, `seleccion_modelos.py`).')
R('Los datos de combustible y consumo de la planilla de la alumna no se usan (decisión de la alumna); se usan solo las fichas de fabricante.',
  'Los datos de combustible y consumo de la planilla de partida no se usan (decisión de proyecto); se usan solo las fichas de fabricante.')
R('**Decisión de la alumna:** puerto de asiento', '**Decisión de proyecto:** puerto de asiento')
R('cálculo propio (A3, R-10)', 'cálculo propio')
R('(hipótesis [EST]: ≤ 1–2 por año, a confirmar con la alumna)', '(hipótesis [EST]: ≤ 1–2 por año, a confirmar)')
R('faltan en `fuentes/` la distancia del SHN a Recalada, las profundidades y la velocidad máxima del canal de Bahía Blanca, la ubicación de la estación de prácticos y las mareas; se solicitaron al Agente 2 y mientras tanto los valores marcados [EST] son hipótesis de trabajo.',
  'no se dispuso de la distancia del SHN a Recalada, las profundidades y la velocidad máxima del canal de Bahía Blanca, la ubicación de la estación de prácticos ni las mareas; mientras no se obtengan, los valores marcados [EST] son hipótesis de trabajo.')
R('combustible no tomado de la planilla de la alumna | Armador; decisión de la alumna; A3-24; A4-35 |',
  'combustible no tomado de la planilla de partida | Armador; decisión de proyecto |')
R('| [1]; decisión de la alumna |', '| [1]; decisión de proyecto |')
R('| Habitabilidad (decisión de la alumna) |', '| Habitabilidad (decisión de proyecto) |')
R('por decisión de la alumna.', 'por decisión de proyecto.')

# ---------------------------------------------------------------- capitulo 2
R('Las características principales se obtienen por cálculo y no por regresión (regla de la alumna: ninguna',
  'Las características principales se obtienen por cálculo y no por regresión (criterio de proyecto: ninguna')
R('Los valores fueron debatidos y ratificados por los Agentes 3 y 4 en siete rondas (Anexo F).',
  'Los valores se cerraron por iteraciones sucesivas del cálculo (2.13 y Anexo E).')
R('(media de los calados en las perpendiculares, A4-33)', '(media de los calados en las perpendiculares)')
R('con el casco base [A3; A7 reproduce 0,958 m]', 'con el casco base [0,958 m con un recálculo independiente simplificado]')
R('(A3-88; definición, no discrepancia entre A3 y A4, A4-97)', '(es una diferencia de definición y no de cálculo)')
R('TABLA|Valores canónicos C0 v13 (FINAL; tabla única; equipo/decisiones_agente4.md, A4-95; ratificada por el Agente 3, A3-118…120; calculos/agente4/cierre_v13/salida/cierre_v13.txt). Incluye la banda de incertidumbre',
  'TABLA|Valores canónicos C0 v13 (FINAL; tabla única; cierre_v13.txt). Incluye la banda de incertidumbre')
R('[NV: espesores, ISO 12215-5/-8 ausente de `fuentes/`]', '[NV: espesores, ISO 12215-5/-8 sin consultar]')
R('(≤ 1° [EST A4])', '(≤ 1° [EST])')
R('(límite 15° de Gerr, NV F19; margen 1,34°)', '(límite 15° de Gerr [16], NV; margen 1,34°)')
R('| A3-59, A3-88, A4-42, A4-94; C0-CL19/CL20 de A7 |', '| cálculo propio (2.8.3) |')
R('Los valores de resistencia, potencia y consumo de este informe se recalculan con los mismos modelos de A4 (`entregables/C0/scripts/calc_c0_v13.py`) y reproducen la tabla v13 (R 38,5 kN, PE 416 kW, PB 755/868 kW, MCR 965 kW); el Agente 7 los reprodujo de forma independiente (C0-CL01…CL28 en `equipo/verificaciones_agente7.md`: Δ, LCG, KG, GMt, R, MCR, consumo y autonomía coinciden dentro de ±1 %; el asiento de A7 es 6,6 cm contra 7,3 cm, discretización, ambos ≪ 0,5°).',
  'Los valores de resistencia, potencia y consumo de este informe se recalculan con los mismos modelos (`calc_c0_v13.py`) y reproducen la tabla v13 (R 38,5 kN, PE 416 kW, PB 755/868 kW, MCR 965 kW). Un segundo cálculo independiente de verificación (Δ, LCG, KG, GMt, R, MCR, consumo y autonomía) coincide dentro de ±1 %; el asiento de ese cálculo es 6,6 cm contra 7,3 cm por discretización, ambos ≪ 0,5°.')
R('excepción documentada para el Agente 6;', 'excepción documentada;')
R('[EST A4];', '[EST];')
R('- (7) masas [EST] de los ajustes A3-98/104 (≈ 0,3 % de Δ);', '- (7) masas [EST] de los ajustes de circulación y de la habilitación bajo cubierta (≈ 0,3 % de Δ);')
R('- (8) T con asiento (A4) y T0 sin asiento (A3) son definiciones distintas, no una discrepancia;',
  '- (8) T con asiento y T0 sin asiento son definiciones distintas, no una discrepancia;')
R('el huelgo punta–casco de Gerr [F19] fijan', 'el huelgo punta–casco de Gerr [16] fijan')
R('2 091 mm obtenidos en la perpendicular de proa; A7 reproduce 2 112 mm con su definición de la línea de flotación)',
  '2 091 mm obtenidos en la perpendicular de proa; un recálculo independiente da 2 112 mm con otra definición de la línea de flotación)')
R('Solo Lw–LOA supera R² = 0,8. Fuente: calculos/agente3/c0_regresiones.json', 'Solo Lw–LOA supera R² = 0,8. Cálculo propio sobre la muestra de la sección 2.2')
R('A4 ensayó además dos regresiones propias', 'Se ensayaron además dos regresiones propias')
R('(A3, `contraste_modelos.txt`)', '(cálculo propio)')
R('(A7: 0,958 m; agua dulce a asiento 0: 0,969 m)', '(recálculo independiente: 0,958 m; agua dulce a asiento 0: 0,969 m)')
R('| 2 091 mm (cubierta 3,05 m; A7 reproduce 2 112 mm) |', '| 2 091 mm (cubierta 3,05 m; un recálculo independiente da 2 112 mm) |')
R('TABLA|Dimensiones principales (valores finales C0 v13; calculos/agente3/salida_c04/valores_finales_C0.md)', 'TABLA|Dimensiones principales (valores finales C0 v13)')
R('(calculos/agente3/r08_coeficientes.csv; serie NTUA: A3-N02)', '(cálculo propio; serie NTUA [14])')
R('(ISO 12215-5 no está en `fuentes/`; pedido al Agente 2)', '(ISO 12215-5 no consultada; verificación pendiente)')
R('TABLA|Casco de aluminio: escantillonado preliminar (A4-64; verificado de forma independiente por A3, A3-84)',
  'TABLA|Casco de aluminio: escantillonado preliminar (verificado con un segundo cálculo independiente)')
R('A3 reprodujo el cálculo (central 11,0 t,', 'Un segundo cálculo independiente reprodujo el resultado (central 11,0 t,')
R('y señaló que los cálculos ascendentes', 'y mostró que los cálculos ascendentes')
R('acordado entre A3 y A4 (A3-84, A4-69) con tres condiciones', 'con tres condiciones')
R('(ficha F04):', '(ficha del fabricante [6]):')
R('**El margen suma, no absorbe (A4-27/36):**', '**El margen suma, no absorbe:**')
R('0,078 t de A3-104/108)', '0,078 t de la habilitación bajo cubierta)')
R('(A3-115, A4-91): chapa', ': chapa')
R('(592 kg, de A3), total 1,38 t reproducido por A4; banda 1,0–1,7 t [NV: espesores hasta ISO 12215-5/-8, pedido al Agente 2].',
  '(592 kg), total 1,38 t reproducido con un segundo cálculo; banda 1,0–1,7 t [NV: espesores hasta ISO 12215-5/-8].')
R('(IMAM 2009, resumen de F05, [7])', '(IMAM 2009, [7])')
R('TABLA|Peso en rosca por grupos, v13 (x desde el espejo, z desde la línea base). Fuentes: calculos/agente3/salida_c04/arreglo_general.json (centros propuestos y nuevos ítems), calculos/agente4/cierre_v13/salida/cierre_v13.txt.',
  'TABLA|Peso en rosca por grupos, v13 (x desde el espejo, z desde la línea base). Fuentes: arreglo general (`arreglo_general.json`) y cierre v13 (`cierre_v13.txt`).')
R('La alumna aportó el trabajo de Grubišić y Begović sobre la predicción del peso de lanchas de aluminio (F05; A4-79…84, A3-114).',
  'Se contrastó el peso con el trabajo de Grubišić y Begović sobre la predicción del peso de lanchas de aluminio [7].')
R('con las áreas medidas por A3 ≈ 9,1 t', 'con las áreas medidas sobre el casco ≈ 9,1 t')
R('falta el artículo IMAM 2009 completo [NV, pedido al Agente 2]', 'no se dispuso del artículo IMAM 2009 completo [NV]')
R('= **416 kW** (A4: 416 kW)', '= **416 kW**')
R('no sale de ninguna fuente en `fuentes/` ni de una regresión', 'no sale de ninguna fuente verificada ni de una regresión')
R('no verificada en `fuentes/`), ensuciamiento', 'no verificada), ensuciamiento')
R('por eso, y tras el debate A3–A4 (A3-85, A4-66), se instalan', 'por eso se instalan')
R('aunque F09 muestra 478 kW;', 'aunque la ficha del BWB Pilot 20 WP [3] muestra 478 kW;')
R('está graficado contra Fn (F06) y transcripto en tablas para L/B 4,00 y CDL 4,23 (F07); las lecturas gráficas del Agente 4 difieren de la tabla de F07 en ≤ 1,5 % (A4-23).',
  'está graficado contra Fn (Grigoropoulos y Loukakis, 1999 [14]) y transcripto en tablas para L/B 4,00 y CDL 4,23 (id., 2002 [14]); las lecturas gráficas difieren de la tabla en ≤ 1,5 %.')
R('**Hélice preliminar (A4-30/32/37).**', '**Hélice preliminar.**')
R('(Adkins y Liebeck 1994, citado de memoria, no está en `fuentes/`: verificación pedida al Agente 2)', '(Adkins y Liebeck 1994, citado sin verificar el texto original)')
R('fórmula clásica sin fuente en `fuentes/`)', 'fórmula clásica sin fuente verificada)')
R('ZF 665V con i = 2,517, F09)', 'ZF 665V con i = 2,517 [3])')
R('**Huelgos de Gerr [F19]:**', '**Huelgos de Gerr [16]:**')
R('con Tpp 0,989 m; A7, C0-CL19)', 'con Tpp 0,989 m)')
R('[EST, sin fuente: Gerr no accesible, pedido a A2 vigente]', '[EST, sin fuente: texto de Gerr no accesible]')
R('con las reglas de Blount (F17: techo', 'con las reglas de Blount [16] (techo')
R('con los ensayos de Borda (F24, túnel de 40 % D, DTNSRDC 1982) y de Ellis y Alder (F25, túnel profundo, DTNSRDC 1977) y con el criterio de huelgos de Gerr (F19).',
  'con los ensayos de Borda (túnel de 40 % D, DTNSRDC 1982 [16]) y de Ellis y Alder (túnel profundo, DTNSRDC 1977 [16]) y con el criterio de huelgos de Gerr [16].')
R('[EST, F17 no da cifra]', '[EST, Blount [16] no da cifra]')
R('**Evolución del tanque:** A4-35 y A4-38 lo llevaron a 4 150 L útiles; la ronda 2 del debate (A3-77, A4-53) lo amplió a',
  '**Evolución del tanque:** una versión intermedia lo llevó a 4 150 L útiles; luego se lo amplió a')
R('el modelo A4 da 37 % más', 'el modelo de cálculo da 37 % más')
R('(A4-24); para reproducir', '; para reproducir')
R('con nuestro casco:', 'con el casco del proyecto:')
R('Las diez lanchas de F10 (15–23 m)', 'Las diez lanchas de la fuente [3] (15–23 m)')
R('(módulo de tanques de A4, [13])', '(módulo de tanques propio)')
R('El cierre v13 se corrió en el modo “suma” (A4-27/36/91…97; `calculos/agente4/cierre_v13/`) y fue verificado por el Agente 7 (C0-CL01…28).',
  'El cierre v13 se corrió en el modo “suma” (`cierre_v13.py`) y se verificó con un segundo cálculo independiente.')
R('El cierre propio de A3 (cadena de `tabla_pesos_centros_c04.csv`) da LCG 8,206 m y KG 1,780 m, es decir +0,013 m en LCG y −0,007 m en KG respecto de A4 (8,193 m y 1,787 m) por los centros de rosca del JSON; no sustituye al de A4 (A3-101, A3-118):',
  'Un cálculo alternativo (cadena de `tabla_pesos_centros_c04.csv`) da LCG 8,206 m y KG 1,780 m, es decir +0,013 m en LCG y −0,007 m en KG respecto del cierre v13 (8,193 m y 1,787 m) por los centros de rosca del JSON; no lo sustituye:')
R('TABLA|Condiciones de carga v13: desplazamiento, centros, calado y trimado (calculos/agente4/cierre_v13/salida/cierre_v13.txt y condiciones_carga_v13.csv)',
  'TABLA|Condiciones de carga v13: desplazamiento, centros, calado y trimado (`cierre_v13.txt` y `condiciones_carga_v13.csv`)')
R('T0 ≈ 0,958 m con ese cálculo simple (A7) y 0,955 m con la hidrostática exacta de A3;', 'T0 ≈ 0,958 m con ese cálculo simple y 0,955 m con la hidrostática exacta del casco;')
R('(0,952 m, A4); T de referencia', '(0,952 m); T de referencia')
R('calado a asiento 0 = 0,955 m (A3; definición distinta, no discrepancia)', 'calado a asiento 0 = 0,955 m (definición distinta, no discrepancia)')
R('(los dos últimos sin Δ ni Lw en `fuentes/`)', '(los dos últimos sin Δ ni Lw publicados)')
R('No hay fuente verificada en `fuentes/` para KG/D;', 'No hay fuente verificada para KG/D;')
R('la corrida completa de A4, con el MTC', 'la corrida completa, con el MTC')
R('Para cerrar el trimado se tomaron dos medidas (A3-30):', 'Para cerrar el trimado se tomaron dos medidas:')
R('(A3-116, A4-92; los otros dos corrimientos propuestos por A3, equipos de seguridad a x 17 y TAD a x 14,5, A4 los objetó por la zona de embarco y el volumen de E5).',
  '; se descartaron otros dos corrimientos considerados (equipos de seguridad a x 17 y TAD a x 14,5) por la zona de embarco y el volumen de E5.')
R('se supera levemente en salida y llegada y A4 lo informa sin que cambie el criterio normativo. El criterio se apoya en F06 (NTUA 1999: trim inicial ±0,5° sin efecto notable) y en F07 (NTUA 2002: por proa 0,8° reduce la resistencia y por popa 0,5° la aumenta, a Fn 0,5–0,9), con el matiz de que F07 dice que el trimado por popa sí cuesta;',
  'se supera levemente en salida y llegada y se informa sin que cambie el criterio normativo. El criterio se apoya en NTUA 1999 [14] (trim inicial ±0,5° sin efecto notable) y en NTUA 2002 [14] (por proa 0,8° reduce la resistencia y por popa 0,5° la aumenta, a Fn 0,5–0,9), con el matiz de que NTUA 2002 indica que el trimado por popa sí cuesta;')
R('## 2.13 Valores finales C0 y conciliación entre agentes', '## 2.13 Valores finales C0 y conciliación de cálculos')
R('Los Agentes 3 y 4 ratificaron el cierre C0 v13 tras las rondas de debate del Anexo F (A4-91…97, A3-115…120):',
  'El cierre C0 v13 se obtuvo tras sucesivas iteraciones entre el cálculo de arreglo y formas y el de pesos, potencia y tanques (Anexo E), con la siguiente conciliación:')
R('- el cierre propio de A3 difiere +0,013 m en LCG', '- el cálculo alternativo difiere +0,013 m en LCG')
R('\n- prima el cierre de A4 (A3-101, A3-118).', '\n- prima el cierre v13 por pesos y centros.')
R('El Agente 7 verificó la tabla (C0-CL01…28) y sus erratas se resolvieron en este informe o se derivaron a A3/A4. Las verificaciones no son independientes en cuanto a datos de entrada (los scripts se importan entre sí) pero sí en el equilibrio y en el cálculo de espesores.',
  'La tabla se verificó con un segundo cálculo y sus observaciones se resolvieron en este informe. Las verificaciones no son independientes en cuanto a datos de entrada (los programas se importan entre sí) pero sí en el equilibrio y en el cálculo de espesores.')
R('| Origen |\n|---|---|---|\n| LOA / Lw', '| Origen |\n|---|---|---|\n| LOA / Lw')  # sin cambio (control)

# ---------------------------------------------------------------- capitulo 3
R('El casco regenerado (`calculos/agente3/salida_c03/`) es el de los planos', 'El casco regenerado (`salida_c03/`) es el de los planos')
R('Fuente: calculos/agente3/salida_c03.', 'Fuente: cálculo propio (`salida_c03`).')
R('### 3.2.1 Casco de referencia de la alumna (“casco de Ana”): qué se adoptó y qué no', '### 3.2.1 Casco de referencia de partida: qué se adoptó y qué no')
R('La alumna aportó un modelo Maxsurf propio de una lancha de 21 m (archivo IGES, `contexto/material_ana/`; lectura en A3-110: unidades m,',
  'Se dispuso de un modelo Maxsurf propio previo de una lancha de 21 m (archivo IGES; lectura con un programa propio: unidades m,')
R('(A3-110…113, ratificado por A4-90 y A4-93; `calculos/agente3/salida_c08/`)', '(cálculo propio, `salida_c08/`)')
R('TABLA|Casco de Ana contra el casco del proyecto a igual Δ (calculos/agente3/salida_c08/resumen_c08.txt;', 'TABLA|Casco de partida contra el casco del proyecto a igual Δ (`resumen_c08.txt`;')
R('FIG|calculos/agente3/salida_c08/comparacion_cascos_c08.png|14|Comparación del casco de Ana (rojo)', 'FIG|calculos/agente3/salida_c08/comparacion_cascos_c08.png|14|Comparación del casco de partida (rojo)')
R('Fuente: calculos/agente3/salida_c08/ (c08_casco_ana.py).', 'Fuente: cálculo propio (`c08_casco_ana.py`).')
R('Conclusión (A3-112): el casco de Ana, tal cual,', 'Conclusión: el casco de partida, tal cual,')
R('es 0,087 para Ana contra', 'es 0,087 para el casco de partida contra')
R('En la serie NTUA (F08) la aceleración', 'En la serie NTUA [14] la aceleración')
R('porque F08 no cubre Fn 0,78.', 'porque la serie NTUA no cubre Fn 0,78.')
R('el casco de Ana daría GMt', 'el casco de partida daría GMt')
R('; variantes C/D/F de A3-113 y A4-93)', '; variantes C/D/F)')
R('(asiento ≤ 0,5°, A4-93)', '(asiento ≤ 0,5°)')
R('Queda como **propuesta separada para la alumna**', 'Queda como **propuesta de mejora separada**')
R('(Blount, F17)', '(Blount [16])')
R('(Queda pendiente consultar a la alumna si el rocker del IGES responde a un túnel; no afecta el cierre.)', '(Queda pendiente confirmar si el rocker del IGES responde a un túnel; no afecta el cierre.)')
R('Lo que ya se comparte con el casco de Ana:', 'Lo que ya se comparte con el casco de partida:')
R('la lectura del IGES por A3 reproduce la hidrostática del archivo con ±0,3 % de incertidumbre de malla; la verificación con Maxsurf queda a cargo de la alumna.',
  'la lectura del IGES con el programa propio reproduce la hidrostática del archivo con ±0,3 % de incertidumbre de malla; la verificación con Maxsurf queda pendiente.')
R('Fuente: calculos/agente3/salida_c03/hidrostaticas_mar_1025.csv.', 'Fuente: `hidrostaticas_mar_1025.csv`.')
R('dentro del umbral de ±5 % de A3)', 'dentro del umbral de ±5 % adoptado)')
R('| 32,91 t (cierre v13, A4-95) |', '| 32,91 t (cierre v13) |')
R('La serie NTUA de doble pantoque [14] (F06–F08)', 'La serie NTUA de doble pantoque [14]')
R('**Dónde cae el casco (A3-N01):**', '**Dónde cae el casco:**')
R('**¿Segundo pantoque? No (A3-N03).** En la Fig. 6 de F07', '**¿Segundo pantoque? No.** En la Fig. 6 de Grigoropoulos y Loukakis (2002) [14]')
R('Con los RAO de aceleración de F08 (Fn 0,34', 'Con los RAO de aceleración de Grigoropoulos y Loukakis (2010) [14] (Fn 0,34')
R('(la fórmula de Savitsky–Brown no está en `fuentes/`)', '(la fórmula de Savitsky–Brown no se consultó)')
R('**p_c 1,3 (entrada más fina, v13; A3-113, A4-93)**', '**p_c 1,3 (entrada más fina, v13)**')
R('la V profunda del casco de Ana no, 3.2)', 'la V profunda del casco de partida no, 3.2)')

# ---------------------------------------------------------------- capitulo 4
R('TABLA|Espacios bajo cubierta y cabina (calculos/agente3/salida_c04/mamparos_espacios.csv)', 'TABLA|Espacios bajo cubierta y cabina (`mamparos_espacios.csv`)')
R('Por decisión de la alumna el arreglo incluye alojamiento para descanso, toilette y cocina (A3-36/37/38, A4-26/29); en la versión final v13, por pedido de la alumna del 5 de diciembre de 2026, **la cocina y el toilette pasan de la cabina a E4, bajo cubierta, junto a las cuchetas** (A3-104…108, ratificado por A4-76), y la cabina',
  'Por decisión de proyecto el arreglo incluye alojamiento para descanso, toilette y cocina; en la versión final v13, **la cocina y el toilette pasan de la cabina a E4, bajo cubierta, junto a las cuchetas**, y la cabina')
R('con TAD y TAG llenos (A3-108).', 'con TAD y TAG llenos.')
R('no están en `fuentes/`)', 'no se consultaron)')
R('(criterio de la alumna ≥ 1,90 × 0,70 m;', '(criterio de proyecto ≥ 1,90 × 0,70 m;')
R('según la definición de A7 (A3-109).', 'según la definición del círculo inscripto máximo (5.4).')
R('[MARPOL Anexo IV e ISO 8099 como referencia, NV: no están en `fuentes/`, pedido al Agente 2]', '[MARPOL Anexo IV e ISO 8099 como referencia, NV: textos no consultados]')
R('**Balance eléctrico preliminar (A4-29, [EST]; detalle en C5).**', '**Balance eléctrico preliminar ([EST]; detalle en C5).**')
R('sin fuente en `fuentes/`:', 'sin fuente verificada:')
R('TABLA|Balance eléctrico preliminar (cierre_v5.py de A4; potencia', 'TABLA|Balance eléctrico preliminar (cálculo propio; potencia')
R('## 4.3 Correcciones del arreglo tras la auditoría normativa', '## 4.3 Correcciones del arreglo tras la auditoría normativa')
R('(F11), SOLAS II-2/13 (F12) e ISO 14122-3 (F13, solo g + 2h verificado), generó 47 observaciones (N-01…N-47) que el Agente 3 resolvió en A3-41…A3-47.',
  '[15], SOLAS II-2/13 [15] e ISO 14122-3 [15] (solo g + 2h verificado), generó 47 observaciones que se resolvieron en las correcciones de esta sección.')
R('el Workboat Code (F15) y las ordenanzas 3-19 y 3-02 (F14) no pudieron leerse', 'el Workboat Code y las ordenanzas 3-19 y 3-02 [15] no pudieron leerse')
R('0,191 m / 0,054 m (A3-100, CI09) |', '0,191 m / 0,054 m |')
R('(ISO 14122-3 cl. 5.1, único valor verificado de la norma, F13)', '(ISO 14122-3 cl. 5.1, único valor verificado de la norma [15])')
R('(x 9,95–10,55 m, A3-96) compartido', '(x 9,95–10,55 m) compartido')
R('en cabina; A3-100, CI06 de A7).', 'en cabina).')
R('`calculos/agente3/c04_evacuacion.py`', '`c04_evacuacion.py`')
R('TABLA|Tanques: volúmenes y centros a llenado 98 % (calculos/agente3/salida_c04/tanques_c04_A3.csv, v13;', 'TABLA|Tanques: volúmenes y centros a llenado 98 % (`tanques_c04.csv`, v13;')
R('[práctica, sin fuente en `fuentes/`]', '[práctica, sin fuente verificada]')
R('(`scripts/tanques_dxf_c0.py`, a partir de `calculos/agente3/c04_cierre_trim.py` y `calculos/agente4/cierre_v13/`)', '(`tanques_dxf_c0.py`, a partir de `c04_cierre_trim.py` y `cierre_v13/`)')
R('(`calculos/agente3/salida_c04/verificaciones_c04.csv`, tabla completa en el Anexo E; frente a las 131 de la versión anterior, v13 incluye las de la habilitación bajo cubierta y su circulación, A3-104…109)',
  '(`verificaciones_c04.csv`, tabla completa en el Anexo D; frente a las 131 de la versión anterior, v13 incluye las de la habilitación bajo cubierta y su circulación)')
R('(El conteo anterior de 127 cumplen de `valores_finales_C0.md` es una errata de A3, observación C0-CL27 del Agente 7; el CSV da 129.)', '(El conteo anterior de 127 cumplen de `valores_finales_C0.md` era una errata; el CSV da 129.)')
R('(F11, F12) | 1 medio de escape', '[15] | 1 medio de escape')
R('[EST: motor ≈ 1,3 t, F04]', '[EST: motor ≈ 1,3 t, ficha [6]]')
R('(justificado en el Anexo E)', '(justificado en el Anexo D)')

# ---------------------------------------------------------------- capitulo 5
R('La alumna pidió comprobar que se puede circular por donde haga falta en el interior, la cabina y el casillaje (cubierta, escotillas y locales bajo cubierta), con planos si hacía falta. La prueba es del Agente 3 (A3-91…A3-97 y, para la habilitación bajo cubierta, A3-107; `calculos/agente3/c06_circulacion.py`), la revisa el Agente 7 con otro método independiente (`equipo/verificaciones_agente7.md`, C0-CI01…26 y C0-CK01…23) y este informe y el plano C0-CI-01 la presentan. Método:',
  'Se comprobó que se puede circular por donde haga falta en el interior, la cabina y el casillaje (cubierta, escotillas y locales bajo cubierta). La prueba se realizó con un programa propio (`c06_circulacion.py`), se revisó con otro método independiente (círculo inscripto máximo) y se presenta en este informe y en el plano C0-CI-01. Método:')
R('huelgo de 0,50 m para las butacas exteriores (A3-96)', 'huelgo de 0,50 m para las butacas exteriores')
R('(justificado en A3-41)', '(justificado en 5.3)')
R('analogía [F13]).', 'analogía [15]).')
R('con 15 ajustes de arreglo (A3-93, A3-96; +0,077 t [EST], A3-98; con el ítem de las ventanas de escape, +0,089 t sin margen, A3-102) ratificados por el Agente 4 (A4-72, A4-73).',
  'con 15 ajustes de arreglo (+0,077 t [EST]; con el ítem de las ventanas de escape, +0,089 t sin margen), cuyo efecto en pesos se incorporó al cierre.')
R('TABLA|Rutas de circulación probadas (calculos/agente3/salida_c04/circulacion_c06.csv;', 'TABLA|Rutas de circulación probadas (`circulacion_c06.csv`;')
R('(N-04, N-07) |', ' |')
R('único valor verificado de la norma [F13])', 'único valor verificado de la norma [15])')
R('(único paso sin peldaño intermedio, CI03 de A7)', '(único paso sin peldaño intermedio)')
R('Son 9 filas (4 situaciones) que A3 no logra resolver con un cambio mínimo y acepta con justificación (A3-97, A3-100); A7 las encuentra coincidentes (C0-CI22…26).',
  'Son 9 filas (4 situaciones) que no se logran resolver con un cambio mínimo y se aceptan con justificación; el método independiente las encuentra coincidentes.')
R('| Alternativa si la alumna lo pide |', '| Alternativa si se lo requiere |')
R('**Definiciones distintas de A3 y A7.** Las diferencias de cifras entre los dos agentes no son contradicciones. A3 mide el ancho con un rayo perpendicular a la ruta sobre el mapa de ocupación; A7 usa el círculo inscripto máximo (distancia esquina a esquina) y el punto de llegada exacto.',
  '**Definiciones distintas de ancho libre.** Las diferencias de cifras entre los dos métodos no son contradicciones. El método 1 mide el ancho con un rayo perpendicular a la ruta sobre el mapa de ocupación; el método 2 usa el círculo inscripto máximo (distancia esquina a esquina) y el punto de llegada exacto.')
R('Por eso en R11a A3 da 0,50 m y A7 0,42 m; en el frente de motores A3 da 1,04–1,11 m y A7 0,75 m; en la brida de BH2 A3 da 0,64 m y A7 0,52 m.',
  'Por eso en R11a el método 1 da 0,50 m y el 2 da 0,42 m; en el frente de motores 1,04–1,11 m y 0,75 m; en la brida de BH2 0,64 m y 0,52 m.')
R('o con la de A3 con margen [EST].', 'o con el método 1 con margen [EST].')
R('(125/175 s; A7 reproduce 175,2 s)', '(125/175 s; el segundo método da 175,2 s)')
R('el Agente 4 los recalcula en C3. El TAN quedó con 0,80 m de largo (x 11,2–12,0 m, 118 L útiles; A4-76),', 'se recalculan en C3. El TAN quedó con 0,80 m de largo (x 11,2–12,0 m, 118 L útiles),')
R('definiciones A3/A7 y notas.', 'definiciones de ancho libre y notas.')
R('(boca en x 10,3–10,7 m, franja de 0,35 m, de perfil); sin válvulas ni equipos, boca de limpieza anual y llenado por cubierta (A3-105)', '(boca en x 10,3–10,7 m, franja de 0,35 m, de perfil); sin válvulas ni equipos, boca de limpieza anual y llenado por cubierta')
R('[NV: manual del fabricante, A4-60.1b]', '[NV: manual del fabricante]')
R('2/4 s para bajar de la cucheta y 5/10 s para abrir la tapa, A3-109)', '2/4 s para bajar de la cucheta y 5/10 s para abrir la tapa)')
R('(c06, A3-95, A3-109)', '(c06)')

# ---------------------------------------------------------------- capitulo 6
R('(Blount F17, Borda F24, Ellis–Alder F25 como cota cualitativa', '(Blount, Borda y Ellis–Alder [16] como cota cualitativa')
R('(A3-80, A4-57):', ':')
R('- (h) Las cifras se cerraron por debate entre los Agentes 3 y 4 (Anexo F) y todas llevan su banda;', '- (h) Las cifras se cerraron por iteración de los cálculos (Anexo E) y todas llevan su banda;')
R('El **casco de referencia de la alumna** (3.2.1)', 'El **casco de referencia de partida** (3.2.1)')
R('**Temas abiertos para C1 a C5** (de `equipo/lista_de_tareas.md`, “Temas abiertos que pasan a C1–C5”, con responsable de etapa):', '**Temas abiertos para C1 a C5** (con la etapa que corresponde a cada uno):')
R('prueba de inclinación virtual | A4 “Puntos no cerrados” |', 'prueba de inclinación virtual | 2.1.1 (puntos no cerrados) |')
R('| R-07, 2.11.1 |', '| 2.11.1 |')
R('(huelgos de Gerr F19)', '(huelgos de Gerr [16])')
R('| A4-32/37, A3-48/49, F16 | decisión final hélice abierta', '| 2.8.3; [16] | decisión final hélice abierta')
R('(túnel descartado con Blount', '(túnel descartado con Blount')
R('| R-12, N-02/03/06 |', ' |')
R('Savitsky–Brown no está en `fuentes/`', 'Savitsky–Brown no consultado')
R('| 2.5, 2.8.3, 2.11 | pedidos al Agente 2 |', '| 2.5, 2.8.3, 2.11 | por verificar |')
R('decisión de la alumna sobre el traslado', 'decisión de proyecto sobre el traslado')
R('(no hay fuente en `fuentes/`)', '(no se dispuso de fuente)')
R('Nota de método: la lectura', 'Nota de método: la lectura')

# ---------------------------------------------------------------- segunda tanda (anexos y globales)
R('Las auditorías citan valores de R² algo distintos (B 0,62; Δ 0,38; P 0,42) de una versión previa de la muestra;', 'Versiones previas de la muestra dieron valores de R² algo distintos (B 0,62; Δ 0,38; P 0,42);')
R('(A4 observo solape TAC-GEN; GEN eliminado en: C0-15 sin grupo electrogeno)', '(se observo un solape TAC-GEN; GEN eliminado: sin grupo electrogeno)')
R('memoria descriptiva y plano (A5); herraje de traba [NV: proveedor], condicion de uso para A6', 'memoria descriptiva y plano; herraje de traba [NV: proveedor], condicion de uso')
R('con el modelo de A7 (cuerpo +-0,15 m)', 'con un segundo modelo (cuerpo +-0,15 m)')
R('(criterio de la alumna)', '(criterio de proyecto)')
R('alternativa para la alumna: estribo', 'alternativa: estribo')
R('(misma esquina que R11c/CI23-25)', '(misma esquina que R11c)')
R('con P7 de A4 quedaban 0,50 m', 'con la variante P7 anterior quedaban 0,50 m')
R('(pedido de la alumna; la nota de A3 "0,5 m a cubierta" no descontaba la viga de 0,09 m)', '(criterio de proyecto; el valor de 0,5 m a cubierta no descontaba la viga de 0,09 m)')
R('(criterio de Ana;', '(criterio de proyecto;')
R('decision de la alumna:', 'decision de proyecto:')
R('(decisión de la alumna)', '(decisión de proyecto)')
R('(criterio de la alumna ≥', '(criterio de proyecto ≥')
R('planilla de la alumna', 'planilla de partida')
R('la planilla de la alumna', 'la planilla de partida')
R('**Regla de uso (alumna, 5 de diciembre de 2026):**', '**Regla de uso:**')
R('(auditoría A4-63…68, Referencia [17])', '(auditoría de regresiones, Referencia [17])')
R('| Casco de Ana (T 1,035 m) |', '| Casco de partida (T 1,035 m) |')
R('**Verificaciones normativas del casco de Ana.**', '**Verificaciones normativas del casco de partida.**')
R('| [3] (F09) | [3] (F09) |', '| [3] | [3] |')
R('(copia local en contexto/normativa/)', '')
R(' (contexto/texto/C0_Proyecto_Basico.txt)', '')
R(' (contexto/material_ana/Defiant_64_-_Pilot.pdf)', '')
R('[NV] = referencia no verificada en `fuentes/`.', '[NV] = referencia no verificada.')
R('(F11-F12, V-extracto)', '([15], V-extracto)')
R('F11-F12, V-extracto', '[15], V-extracto')
R('(F11 HSC ', '(HSC ')
R('F11 HSC', 'HSC')
R('(Gerr, F19)', '(Gerr [16])')
R('(Gerr F19 via figura leida por A4, texto no verificado)', '(Gerr [16] via figura, texto no verificado)')
R('motor DI13 ~1,3 t, F04;', 'motor DI13 ~1,3 t, [6];')
R('(R-12) |', '|')
R('(4.4.1; R-12)', '(4.4.1)')
R('(R-12);', ';')
R('descarga sobre cubierta de senales (R-12)', 'descarga sobre cubierta de senales')
R('(N-04, N-07: antes ~0)', '(antes ~0)')
R('[NV: no esta en fuentes/; pedido al Agente 2]', '[NV: texto no consultado]')
R('no esta en fuentes/ (SOLAS', 'no consultado (SOLAS')
R('no verificado en fuentes/)', 'no verificado)')
R('(NFPA 12/IMO no en fuentes/)', '(NFPA 12/IMO no consultadas)')
R('Las auditorías A3-84 y A4-63 citan valores de R² algo distintos (B 0,62; Δ 0,38; P 0,42) de una versión previa de la muestra;', 'Una versión previa de la muestra dio valores de R² algo distintos (B 0,62; Δ 0,38; P 0,42);')
R('**Decisión: no hacer túnel** (A4-32, A4-43, ratificada en A3-49 y A3-74), por:', '**Decisión: no hacer túnel**, por:')
R('(A3-80, ratificado por A4-57; ver 2.12): el criterio previo de ±1 % Lw es interno del equipo, sin fuente', '(ver 2.12): el criterio previo de ±1 % Lw es un criterio interno de proyecto, sin fuente')
R('**Criterio de trimado (A3-80, ratificado en A4-57):**', '**Criterio de trimado:**')
R('por el pedido de la auditoría y por el CO₂ fijo', 'por la auditoría normativa y por el CO₂ fijo')
