CARATULA|Universidad: [completar]|Cátedra y docentes: [completar]|Alumna: Ana [completar apellido]|Legajo: [completar]|Buque: lancha de prácticos de 21 m, puerto de asiento Bahía Blanca [completar nombre del buque, matrícula y señal distintiva]|Armador: [completar]|Astillero: [completar]|Año de construcción: [completar]|Versión del cuadernillo: 0 (proyecto sobre C0 v14; sin buque construido)|Fecha de emisión: 9 de diciembre de 2026|Etapa: C1 – Cuadernillo de Estabilidad|Herramientas: programas propios en Python (numpy, ezdxf, python-docx), LibreOffice y Claude (Anthropic), este último como asistencia en la redacción, el cálculo y la verificación|Estado: borrador para revisión de la cátedra; no es documento oficial aprobado por la Prefectura

# Índice
INDICE

# Cómo usar este cuadernillo (lea esto primero)
Este cuadernillo es el manual de estabilidad de la lancha de prácticos. Está escrito para el Capitán y la tripulación: dice cuánta carga se puede llevar, dónde conviene ponerla, qué aberturas hay que cerrar y cuándo no se debe zarpar. Las secciones siguen el orden pedido por la consigna (a a m) y cada hoja de condición de carga se puede leer sola. Las secciones redactadas para la cátedra y no para la tripulación (1.5, 11, 12 y 13.3) llevan el rótulo “(para la cátedra)” en el índice.
**Las seis reglas que hay que recordar** (cada una se explica y se justifica en la sección indicada):
- **Cierre todo antes de zarpar.** Puertas y ventanas estancas, tapas de escotillas, tapa del llenado y del venteo del combustible y ventilaciones (sección 4 y 5). Nada de esto se moja hasta una escora de 72° o más, pero solo si está cerrado.
- **Alterne los tanques de combustible.** Consumir de un solo lado deja una escora permanente de 3° con 90 % de diferencia; la diferencia entre bandas no debe pasar el 30 % de un tanque (sección 4.2).
- **Embarco por el costado: máximo 4 prácticos esperando en una misma banda.** No junte a toda la gente en un borde (sección 4.3).
- **Verifique cada carga nueva con la planilla** de la sección 6 (hay una planilla en blanco en el Anexo A y una tarjeta de bolsillo en el Anexo B): el GM corregido debe ser de **2,30 m o más**, **o** el KG virtual debe quedar al menos 0,10 m por debajo del KG límite seguro de la tabla 8.1; cualquiera de las dos condiciones basta. Valen para Δ de 26 a 35 t y LCG de 8,0 a 8,8 m. Si no cumple, no salga.
- **No cargue más de 0,5 t en cubierta o en el techo** sin recalcular (sección 6.4).
- **Desplazamiento máximo de servicio: 34,4 t** (calado medio 0,974 m). El francobordo en proa nunca debe ser menor que 1 692 mm (sección 3). En agua dulce (Río de la Plata) el mismo peso hace calar ≈ 1,1 cm más: Δ_dulce = 0,9756 × Δ_mar (sección 3.4).
Importante: esta lancha tiene **estabilidad inicial muy alta** (GM de 2,4 a 2,9 m). No es un problema de seguridad contra el vuelco, pero significa balances rápidos (período de rolido de unos 4 s, referencia / orden de magnitud) y poco confort con mar de costado. El límite que realmente manda en este buque es el criterio meteorológico (viento y balance), no el GM inicial.
**Estado del documento.** Es un cuadernillo de proyecto: el buque no está construido, el peso en rosca es el estimado de la etapa C0 (versión v14: motores D16 MH con reductor ZF 2050 A, ejes paralelos a crujía y túneles parciales de hélice en el casco) y la prueba de inclinación de la sección 11 es virtual. Lo que depende de datos o aprobaciones que todavía faltan está marcado **[NV]** (no verificado contra el texto original) o **[EST]** (estimado) y se reúne en la sección 13.

# Cuadro de simbología, unidades y rótulos
Sistema Internacional. Los ángulos están en grados, los pesos en toneladas (1 t = 9,807 kN), las longitudes en metros salvo que se indique. Convención de signos: **escora positiva a estribor; asiento positivo por popa**. Todas las posiciones se miden desde la perpendicular de popa (Ppp, x = 0, coincide con el espejo a la altura de la flotación; cuaderna 0), positivas hacia proa; y positiva a estribor; z desde la línea base (cara superior de la quilla en su punto más bajo; z = 0).
TABLA#simb|Simbología
| Símbolo | Significado | Unidad |
|---|---|---|
| LOA / Lw | Eslora total (21,00) / eslora en la flotación (19,50, Ppp a Ppr) | m |
| Ppp / Ppr | Perpendicular de popa (x = 0) / de proa (x = 19,500) | m |
| L, D_FB | Eslora y puntal de francobordo (OM 5/03): 19,913 m y 2,461 m | m |
| FWA, línea D | Corrimiento por agua dulce (11 mm) y la línea “D” de la marca de francobordo | mm |
| B / D_tr | Manga máxima 6,00 m / puntal de trazado mínimo 2,45 m | m |
| Túnel de hélice | Vacío parcial del casco sobre cada hélice (d/D 4 %, p 15 %, rampa 12°): no tiene agua en su interior a efectos de flotabilidad; ver 1.1 y 1.3 | – |
| T, Tpp, Tpr | Calado medio (en Lw/2), en Ppp y en Ppr | m |
| d_a, d_f | Calados leídos en las marcas de popa (x = 0) y de proa (x = 16,00) | m |
| t | Asiento = Tpp − Tpr (positivo por popa) | m |
| Δ | Desplazamiento (peso total del buque en la condición) | t |
| ∇ | Volumen sumergido (Δ/ρ) | m³ |
| ρ | Densidad del agua: 1,025 (mar) / 1,000 (dulce) | t/m³ |
| LCG, TCG, KG | Centro de gravedad: longitudinal desde Ppp, transversal (+ estribor), vertical desde línea base | m |
| LCB, KB, LCF | Centro de carena (long., vert.) y centro de flotación (long.) | m |
| KMt, KML | Altura del metacentro transversal / longitudinal sobre la línea base | m |
| GMs, GMc | Altura metacéntrica sólida (KMt − KG) / corregida por superficie libre (KMt − KGv): valor canónico del cuadernillo, con el KMt del programa propio | m |
| GM(GZ) | GM por pendiente de la curva GZ (ajuste 1–3°): difiere hasta ±1 % del canónico; solo de control | m |
| ρ·iT | Momento de superficie libre de un tanque (densidad × inercia de su superficie libre) | t·m |
| KGv | KG virtual = KG + Σ(ρ·iT)/Δ (corrección por superficie libre) | m |
| GZ, KN | Brazo adrizante; KN = brazo respecto del punto K (curvas cruzadas); GZ = KN − KGv·sen φ − TCG·cos φ | m |
| φ, θ | Ángulo de escora | ° |
| θ borde, θf | Ángulo al que se sumerge el borde de cubierta / ángulo de inundación (abertura no estanca más baja) | ° |
| TPC, MTC | Toneladas por cm de inmersión / momento para variar el asiento 1 cm | t/cm; t·m/cm |
| Awp | Área de la flotación | m² |
| K1 a K9 | Criterios de estabilidad verificados (sección 6.1) | – |
| Hs | Altura significativa de ola | m |
| [NV] | No verificado: depende de un texto o aprobación que no se pudo leer o confirmar | – |
| [EST] | Estimado: supuesto de proyecto sin fuente o ficha que lo respalde | – |
| Referencia / orden de magnitud | Resultado con ~30 % de error o regresión con R² < 0,8: solo orienta, no es dato de diseño | – |

**Regla sobre regresiones (alumna, 2026-12-05).** Ninguna cifra de este cuadernillo sale de una regresión: todas provienen de la geometría del casco (integración numérica), de aritmética de pesos o de fórmulas normativas. La única recta ajustada es la de la prueba de inclinación (sección 11; n = 9, φ de 0 a 3,5°, R² = 0,999987), que es el procedimiento de la Ordenanza 2/16 y no un dato de diseño.

# Resumen ejecutivo
Se verifica la estabilidad intacta de una lancha de prácticos de 21 m (8 prácticos + 3 tripulantes, 21 kn, 300 MN) en 18 condiciones de carga, con libre trimado, y se calculan francobordo, marcas de calado, ángulos de inundación, curvas cruzadas, KG límite, una prueba de inclinación virtual y, de forma voluntaria, la estabilidad con avería. **Maxsurf Stability no estuvo disponible**: todos los cálculos se hicieron con un programa propio en Python (sección 1.5), validado contra casos analíticos y contra un segundo programa independiente.
TABLA#clave|Resultados principales
| Tema | Resultado | Sección |
|---|---|---|
| Desplazamiento de plena carga (C1) | Δ = 34,404 t; T medio 0,974 m; KG 1,768 m; LCG 8,176 m | 7 |
| Criterios de estabilidad K1 a K9 | **Cumplen en las 18 condiciones** (variante A, casco hasta la cubierta); 0 incumplimientos en 144 verificaciones (K1–K6 y K8 en las 18 condiciones = 126; K7 en las 9 condiciones de desplazamiento; K9 en las 9 con personas movidas, izado o combustible desparejo); también en agua dulce | 6, 7 |
| GM corregido | mínimo operativo 2,432 m (E3-C5, límite extremo); C5 (llegada) 2,506 m (KMt propio − KGv); exigido 0,15 m | 7 |
| Regla operativa de la tripulación | GMc ≥ 2,30 m **o** KGv ≤ KG límite seguro(Δ) − 0,10 m (Δ 26–35 t, LCG 8,0–8,8 m) | 6.2, 8 |
| KG límite seguro (criterio meteorológico K7) | de 2,45 m (26 t) a 2,59 m (35 t), el menor sobre LCG 8,0–8,8 m y ρ 1,000–1,025; KG virtual operativo máximo 1,826 m | 8 |
| Agua dulce (ρ 1,000) | Δ_dulce = 0,9756 Δ_mar; calado +1,1 cm; línea “D” a 11 mm; K1–K9 cumplen (144/144) | 3.4, 6.5 |
| Ángulos de inundación | borde de cubierta 31,6–33,1°; abertura no estanca más baja (llenado de combustible, asiento libre) 74,4–84,9° | 5 |
| Francobordo mínimo OM 5/03 | Fb geométrico 323,6 mm; rige Ord. 4-17 4.3.1.2: 1 692,5 mm en Ppr; real 2 126 mm en plena carga (1,26×) | 3 |
| Avería (HSC 2.6 / 2.15, voluntaria) | cumple con margen en 36 casos de servicio; Hs post-avería declarado: 1,5 m (cálculo 1,61–1,68 m; limitación operativa, ver sección 12) | 12 |
| Prueba de inclinación (virtual, OM 2/16) | KG de rosca recuperado 1,767 m vs 1,765 m (C0 v14); σ(KG) 0,025 m | 11 |

**Lo que falta** (detallado en la sección 13): el texto completo de la Ordenanza 29/71, la aprobación de la Prefectura del criterio alternativo de estabilidad (Ord. 1/16, Agregado 2, 1.2.2, eslora < 24 m) y del apartamiento de la marca de francobordo, los datos de identificación del buque, la prueba de inclinación real y la corrida final en Maxsurf Stability.

# 0. Carátula y registro de cambios
La carátula identifica el documento y el buque. La tabla siguiente registra los cambios introducidos en el buque que den origen a una versión revisada del cuadernillo (consigna 6a). Toda modificación de pesos, de la posición de tanques o aberturas, o del casco obliga a recalcular las hojas afectadas y a emitir una versión nueva.
TABLA#cambios|Registro de cambios del cuadernillo
| Versión | Fecha | Cambio introducido en el buque o en el cálculo | Hojas afectadas | Aprobó |
|---|---|---|---|---|
| 0 | 2026-12-09 | Emisión de proyecto sobre C0 v14: motores D16 MH con reductor ZF 2050 A (+1,10 t), ejes paralelos a crujía, túneles parciales de hélice (vacío de 0,429 m³), hélices Ø 1,00 m; Δ de plena carga 34,404 t (la emisión del 2026-12-06 sobre C0 v13, Δ 32,908 t, queda reemplazada; Anexo C) | Todas | [completar] |
| 1 | [completar] | Peso en rosca y centro de gravedad según la prueba de inclinación real | 7, 8, 11 | [completar] |
| 2 | [completar] | [completar] | [completar] | [completar] |

# 1. Datos generales del buque (consigna 6b)
## 1.1 Identificación y servicio
TABLA#ident|Identificación del buque
| Dato | Valor |
|---|---|
| Nombre / matrícula / señal distintiva | [completar] |
| Tipo y servicio | Lancha de prácticos (traslado de prácticos y personal calificado; Ordenanza 4-17 DPSN PNA) |
| Navegación | Marítima, costera: Bahía Blanca y Río de la Plata (exterior). Zona y clase: [completar según la Prefectura] |
| Puerto de asiento | Bahía Blanca (opera también en el Río de la Plata) |
| Armador / astillero / año / lugar de construcción | [completar] |
| Material del casco | Aluminio; casco de pantoques duros (fondo en V, rocker), cubierta principal continua sin borda; casilla de timonera |
| Capacidad | 8 prácticos + 3 tripulantes = 11 personas (95 kg por práctico con equipo; 85 kg por tripulante [EST]) |
| Velocidad y autonomía | 21 kn de servicio; 300 MN de autonomía (4 315 L útiles de combustible; 367 MN calculadas, 306 MN con reserva de 20 %, referencia / orden de magnitud: banda 363–381 MN) |
| Propulsión | 2 motores D16 MH (551 kW c/u a 1 900 rpm [NV: rating]; MCR requerida 1 118 kW), reductor ZF 2050 A, **ejes paralelos a crujía** (y = ±1,10 m), 2 hélices de 5 palas Ø 1,00 m de paso fijo (Ae/A0 0,90; P/D 1,076; 770 rpm) en **túneles parciales** del casco (d/D 4 %, rampa 12°); decisión de Ana, A4-175 y A3-192 |
| Normativa de referencia | Ord. 4-17 PNA; Ord. 1/16 (estabilidad), 2/16 (rosca/inclinación), 5/03 (francobordo), 29/71 (marcas); HSC Code 2000 (Anexo 8, monocasco) como criterio alternativo |

## 1.2 Dimensiones principales
TABLA#dim|Dimensiones principales (C0, versión v14)
| Magnitud | Valor | Observación |
|---|---|---|
| Eslora total LOA | 21,00 m |  |
| Eslora en la flotación Lw | 19,50 m | Ppp x = 0,000; Ppr x = 19,500 |
| Manga máxima B | 6,00 m |  |
| Puntal de trazado D_tr | 2,45 m (mínimo, en x = 9,75 m); cubierta en el costado 2,455 m | z de cubierta 2,55 m en el espejo, 3,05 m en Ppr |
| Calado medio de plena carga | 0,974 m (Tpp 1,023; Tpr 0,924) | asiento 9,9 cm por popa (programa propio, valor canónico; A3 obtiene 10,0 cm con su cadena de arreglo; A4-181) |
| Desplazamiento de plena carga | 34,404 t (∇ = 33,565 m³) | ρ = 1,025 t/m³; casco con el vacío de los túneles |
| Desplazamiento en rosca (estimado) | 28,609 t; LCG 8,580 m; KG 1,765 m | incluye margen de diseño del 15 % (3,73 t) [EST] |

## 1.3 Apéndices, espesor de casco y volúmenes incluidos en los cálculos
TABLA#apend|Apéndices (volumen y centro de volumen; todos [EST ±50 %], C2 fija su geometría)
| Apéndice | Cant. | V unit. [m³] | V total [m³] | x / y / z del centro [m] |
|---|---|---|---|---|
| Hélice 5 palas Ø 1,00 m, paso fijo (el volumen del archivo de A3 es el de Ø 0,90 m: [EST], efecto < 0,01 m³) | 2 | 0,0094 | 0,0188 | 1,300 / ±1,100 / 0,230 |
| Eje de cola expuesto Ø 105 mm (x 1,3–3,66) | 2 | 0,0151 | 0,0303 | 2,480 / ±1,100 / 0,382 |
| Arbotante / botella de eje (x 1,875) | 2 | 0,0080 | 0,0160 | 1,875 / ±1,100 / 0,254 |
| Timón compensado (x de mecha 0,40) | 2 | 0,0230 | 0,0459 | 0,100 / ±1,100 / 0,230 |
| **Total apéndices** |  |  | **0,1110** |  |

No hay quillas de alivio ni spray rails (pantoque duro sin quilla de balance); el cintón y las defensas están a nivel de cubierta, sobre la flotación y no estancos: no se incluyen en los brazos adrizantes. El **espesor del forro** considerado es de 6 mm [EST] (volumen 0,49 m³, +1,46 % de ∇). Los cálculos usan el casco **moldeado** (sin forro ni apéndices): incluir forro y apéndices baja el calado entre 0,81 y 0,84 cm y cambia KN en 0,21 % o menos (efecto favorable, no incluido en el GZ). **Túneles de hélice:** son un vacío del casco (0,429 m³ los dos, d/D 4 %, p 15 %, rampa 12°, largo 2,99 m): el programa propio los resta de la geometría sumergida (hidrostáticas, KN, GZ) y los compartimentos de avería E1 y E2 se calculan sin ese volumen (permeables −0,34 y −0,072 m³; A4-177, A3-195). El cielo del túnel (z 0,770 m) queda 0,124 m bajo la flotación de la condición más liviana (C7): el túnel está siempre inundado y no abre al interior del casco (no es una abertura de inundación). Para calados menores de 0,77 m las tablas 9.1 (filas T 0,80 m y menores) incluyen el túnel como aire: aproximado y fuera del rango de servicio (todas las condiciones tienen T ≥ 0,88 m; A3-196). Las tablas hidrostáticas dan una columna aparte con ese Δ corregido [EST].
El volumen de flotabilidad considerado para los brazos adrizantes es el del **casco hasta la cubierta** (variante A, rige). La casilla (44,0 m³) se incluyó solo como variante informativa B: ambas coinciden hasta una escora de unos 70°, porque la casilla (semiancho 1,6 m) recién se sumerge a esa escora; la variante A es la cota inferior.
## 1.4 Nomenclatura y referencias
Referencias de los centros de gravedad: **Ppp** (longitudinal, positivo a proa), **línea base** (vertical) y **crujía** (transversal, positivo a estribor). La Ppp coincide con la cuaderna 0 del arreglo general; las cuadernas están cada 0,5 m (cuaderna n en x = 0,5 n). El centro de flotación y de carena se miden desde Ppp. Escora positiva a estribor, asiento positivo por popa (en las hojas de condición un asiento negativo significa que la lancha está **aproada**, es decir, más sumergida por proa).
## 1.5 Declaración de método y software de cálculo (para la cátedra)
**Maxsurf Stability no estuvo disponible para este trabajo.** La consigna pide ese programa; en su lugar se usó un **programa propio escrito en Python**, que reproduce el procedimiento esencial: lee la geometría del casco (offsets), calcula para cada calado, asiento y escora el volumen sumergido y sus centros por integración numérica, y resuelve el **libre trimado** (el buque se acomoda a calado y asiento de equilibrio en cada escora). Cálculo de GZ = KN − KGv·sen φ − TCG·cos φ con la superficie libre de los tanques como KG virtual. Aberturas de inundación cargadas con sus coordenadas. Resultados reproducibles con los scripts de `entregables/C1/modelo/`.
TABLA#soft|Software y validación
| Concepto | Detalle |
|---|---|
| Herramientas utilizadas | Programas propios en Python (numpy, ezdxf, python-docx), LibreOffice y Claude (Anthropic), este último como asistencia en la redacción, el cálculo y la verificación |
| Programa | Programa propio `motor.py` (Python 3.13.18, numpy 2.5.3); versión de proyecto C1, 2026-12-06 |
| Método | Hidrostática por recorte del casco con el plano de flotación inclinado y trimado (Sutherland–Hodgman) e integración de Simpson sobre 1 601 secciones; libre trimado por Newton (calado y asiento) a cada escora; ángulo de asiento acotado a ±5° solo a escoras mayores de 70° (no entra en ningún criterio) |
| Validación (casos analíticos) | Caja 10 × 4 × 3 m: GZ contra la fórmula de costados verticales, diferencia ≤ 5·10⁻¹⁴ m (φ ≤ 25°); cuña: KN contra el triángulo sumergido, ≤ 2·10⁻¹² m; trimado libre de caja idéntico al analítico; simetría KN(+20°) = −KN(−20°) |
| Validación (contra C0) | Hidrostáticas contra el casco de C0: V ≤ 0,03 %, KMt ≤ 0,12 %; 18 condiciones dentro de ±0,5 % en T, KMt y GM (el asiento difiere ≈ 0,6 cm por la malla de 121 estaciones del cálculo de C0) |
| Verificación independiente | Un segundo programa (distinto código y geometría) reprodujo hidrostáticas (≤ 0,45 %), KN y GZ (≤ 0,005 m; KN ≤ 0,2 %), criterios K1–K9 (≤ 0,7 %) y KG límite (≤ 0,010 m) |
| Limitaciones | Casco moldeado; sin ensayos de apéndices; cálculo de avería sin etapas intermedias de inundación (sección 12); la corrida final en Maxsurf Stability debe hacerla la alumna con los offsets del modelo (`entregables/C1/modelo/LEEME_Maxsurf.md`) |

## 1.6 Conversión de unidades
TABLA#conv|Factores de conversión
| Para convertir | Multiplicar por | Para obtener |
|---|---|---|
| metros (m) | 3,2808 | pies (ft) |
| toneladas (t) | 9,80665 | kilonewton (kN) |
| toneladas (t) | 1 000 | kilogramos (kg) |
| toneladas (t) | 0,98421 | toneladas largas (LT) |
| nudos (kn) | 0,5144 | metros por segundo (m/s) |
| millas náuticas (MN) | 1,852 | kilómetros (km) |
| metros cúbicos (m³) | 1 000 | litros (L) |
| grados (°) | 0,017453 | radianes (rad) |
| t/m³ (agua de mar 1,025) | 1,000 en agua dulce | diferencia de densidad: +2,5 % |
| Pascal (Pa) | 0,10197 | kgf/m² |

# 2. Arreglo general y tanques (consignas 6c y 6d)
## 2.1 Arreglo general a la escala del cuadernillo
Los planos del cuadernillo están en `entregables/C1/planos/` (DXF para AutoCAD y PDF vectorial en hoja A3 a escala 1:75). El plano 2 muestra el perfil y la planta de cubierta con escala gráfica, cotas de x y cuadernas, niveles de piso, una figura humana de 1,75 m, los tanques numerados (T1 a T8) y las aberturas de inundación numeradas, con su tabla de referencia. Es un plano de estabilidad (tanques y aberturas), no el arreglo general con espacios (alojamiento, puertas, escaleras): ese es el arreglo general de C0 (cuatro vistas, a 1:50, `entregables/C0/planos/`, versión v14), al que remite este cuadernillo; el plano 2 muestra además la traza de los túneles de hélice y de los ejes paralelos (y = ±1,10 m). En el PDF del informe cada plano ocupa una hoja A3 y se imprime a tamaño real (sin reducción).
A3APAISADO
VISTA3|entregables/C1/planos/C1_02_aberturas_tanques.png|Plano 2: perfil y planta de cubierta con tanques y aberturas de inundación. Hoja A3 a escala 1:75, tamaño real (vectorial: .pdf y .dxf).

VERTICAL
## 2.2 Tanques: listado y capacidades
Los tanques están numerados de popa a proa, empezando por el combustible. El volumen útil es el que se debe usar para cargar; el volumen bruto es el geométrico. Los tanques de combustible son dos tanques laterales integrales (uno por banda) de 2 157,5 L útiles cada uno (4 315 L en total).
TABLA#tanques|Listado de tanques (número, tipo, volumen y centro de volumen)
| Nº | Id | Tipo | Banda | x [m] | V bruto [L] | V útil [L] | Centro x / y / z [m] |
|---|---|---|---|---|---|---|---|
| 1 | TF_E | combustible | estribor | 2,50–5,15 | 2225 | 2 157,5 | 3,841 / 2,298 / 1,399 |
| 2 | TF_B | combustible | babor | 2,50–5,15 | 2225 | 2 157,5 | 3,841 / -2,298 / 1,399 |
| 3 | TAD | agua dulce | estribor | 10,30–11,10 | 493 | 200 | 10,699 / 1,099 / 0,699 |
| 4 | TAG | aguas grises | estribor | 11,20–12,20 | 587 | 100 | 11,693 / 1,082 / 0,704 |
| 5 | TAN | aguas negras | babor | 11,20–12,20 | 587 | 120 | 11,693 / -1,082 / 0,704 |
| 6 | TAC_L | aceite lubricante limpio | babor | 3,55–4,15 | 126 | 120 | 3,850 / -0,800 / 1,030 |
| 7 | TAC_S | aceite sucio | estribor | 3,55–4,15 | 126 | s/d | 3,850 / 0,800 / 1,030 |
| 8 | TSL | sentinas y lodos | crujia | 7,20–7,80 | 105 | s/d | 7,500 / 0,000 / 0,210 |

NOTA|En las hojas de condición el 100 % de un tanque de combustible es su volumen neto de 2 191 L (1,862 t con 0,85 t/m³); el volumen útil de 2 157,5 L es ese neto menos 1,5 % inutilizable. s/d: sin dato de volumen útil (tanques de aceite sucio y de sentinas/lodos). Los llenados de la superficie libre se calculan con la forma real del tanque dentro del casco.
Tanques en perfil y planta: ver plano 2 (figura 2.1). Los tanques de agua dulce, grises y negras están en la sala de alojamiento (bajo el piso, x 10,3–12,2 m); los de combustible a ambos lados de la bodega auxiliar (x 2,5–5,15 m); el aceite al lado de ellos (x 3,55–4,15 m).
# 3. Francobordo y marcas (consigna 6e)
## 3.1 Francobordo mínimo reglamentario (OM 5/03, Apéndice I)
El texto de la Ordenanza 5/03 (Apéndice I) se leyó sobre el PDF original. Aplica porque la eslora es de 18 m o más; la lancha **no está exenta de la Sección 7** aunque la Sección 4.2 la exima de marcas por no llevar carga ni pasajeros; la 4.4.2 deja el francobordo de las naves de gran velocidad a criterio de la Prefectura **[NV]**: por eso se verifica el valor geométrico (conservador) y se pintan las marcas. Parámetros:
TABLA#fbpar|Parámetros de francobordo (OM 5/03, secciones 5.3 a 5.8)
| Parámetro | Valor | Cómo se obtiene |
|---|---|---|
| Eslora de francobordo L | **19,913 m** | mayor de (a) 0,96 de la eslora a 0,85 D = 0,96 × 20,390 = 19,574 m y (b) roda–eje de mecha = 20,313 − 0,400 = 19,913 m (5.3; sin cambio en v14: el casco exterior no cambia) |
| Puntal de francobordo D_FB | **2,461 m** | cubierta en el costado a mitad de L (2,455 m) + 6 mm de trancanil [EST] (5.7–5.8; la quilla no es plana: ±10 mm de D = ±1,3 mm de Fb) |
| Perpendicular de proa / de popa / centro de L | x = 20,313 / 0,400 / 10,356 m | 5.4 y 5.5: centro de L a 53,1 % de Lw |
| Cubierta de francobordo | Cubierta principal continua (sin borda; regala 0,10 m) |  |

EQ|3.1|Fb_{geom} = D_{FB} · L / (11,247 · L − 72,556) · 10^{3} = 2,461 · 19,913 / (11,247 · 19,913 − 72,556) · 10^{3} = 49,006 / 151,405 · 10^{3} = **323,6 mm**   (Ap. I 2.3, L < 24 m)
EQ|3.2|H_{B} = 0,09 · L · (1 + L / (−270)) = 0,09 · 19,913 · (1 − 0,0737) = **1,660 m**   (altura mínima de proa, Ap. I 2.4.2)
EQ|3.3|Fb_{4-17} = 75 · Lw + 230 = 75 · 19,50 + 230 = **1 692,5 mm** en Ppr   (Ord. 4-17 4.3.1.2, navegación costera)
El Apéndice I no trae tabla ni correcciones para L < 24 m: el resultado es la fórmula (323,6 mm, sensibilidad 320–327 mm). Rige la Ordenanza 4-17: **1 692,5 mm es 5,2 veces el valor de la 5/03**.
**Media carga y parámetros de forma (Ord. 4-17 4.3.1).** La 4.3.1.2 fija el francobordo mínimo en Ppr *a media carga*; la condición de media carga es C4 (2 108 mm en Ppr). Por prudencia se verifica en todas las condiciones (tabla {@fbreal}). La 4.3.1.1 pide Lw/∇^{1/3} > 4,2: 19,50 / 3,226 = 6,04 (cumple; ∇ = 33,565 m³). La 4.3.1.3 pide 3 < Lw/b < 5, con b = manga en flotación = 5,23 m a T = 0,974 m (5,31 m con el asiento de plena carga): Lw/b = 3,73 (3,67); cumple.
TABLA#fbreal|Francobordo real en Ppr (cubierta en Ppr z = 3,050 m) contra el mínimo de la 4-17 (1 692,5 mm)
| Cond. | Descripción | T medio [m] | Tpr [m] | Fb en Ppr [mm] | Relación |
|---|---|---|---|---|---|
| C1 | Plena carga | 0,974 | 0,924 | 2126 | 1,26× |
| C2 | Salida | 0,968 | 0,915 | 2135 | 1,26× |
| C4 | Media carga | 0,952 | 0,942 | 2108 | 1,25× |
| C5 | Llegada 10 % | 0,940 | 0,966 | 2084 | 1,23× |
| C7 | Ligera | 0,918 | 0,945 | 2105 | 1,24× |

NOTA|Tpr de la tabla canónica del programa propio (C1 v14, A4-181; A3 obtiene 0,927 m). Altura de proa 2.4.2 real en plena carga: 2,312 m = 1,39 × H_B. Fb real en el centro (x 10,36): 1 490 mm = 4,6 × Fb_geom.
**Calado máximo de francobordo.** La Sección 7.1 establece que el calado de francobordo es el menor de varios límites. Los valores numéricos son:
FIG|entregables/C1/informe/figuras/calados_limites.png|14.5|Límites de calado: estabilidad y compartimentado no limitan; limita la regla de proa de la Ord. 4-17 (1,357 m a asiento 0; 1,407 m con el asiento de plena carga).

- Regla de proa Ord. 4-17: **1,357 m a asiento 0** (1,407 m con 9,9 cm de asiento por popa; con asiento por proa baja más).
- Estabilidad: ninguna condición limita el calado hasta 1,40 m (Δ ≈ 69 t; el KG límite sigue en 2,69 m o más); compartimentado: cumple hasta el calado de 1,10 m probado (se usó Δ = 44,09 t de la versión anterior de la corrida, algo mayor que los 43,6 t que da la tabla 9.1 con el túnel: conservador; A4-183).
- Plena carga C1: **0,974 m**: margen de 0,383 m (asiento 0) respecto de la regla de proa. Propuesta: asignar como calado de francobordo el de proyecto de plena carga **T_LL = 0,970 m medido en x = 10,36 m** (calado de C1 en el centro de L: 1,023 − 0,099 × 10,356/19,5 = 0,970 m; A3, francobordo_141), que da un francobordo asignado de **1 490 mm**, y declarar que no se debe superar. El calado medio de C1 (0,974 m) se mide en Lw/2 = 9,75 m y es otra cosa; el embarco (E2-C1, E3-C1: 0,977–0,979 m) es una situación transitoria de maniobra, sin carga adicional. En las marcas, T_LL en C1 corresponde a d_a = 1,023 m y d_f = 0,942 m (lancha en el asiento libre de C1); con asiento 0 se lee 0,970 m en ambas. **Pendiente de A3 (A3-207): revalidar la línea FB con T = 0,974 m**; la cifra 0,970 m sale del cálculo directo con el Tpp/Tpr de A4. Asignar el francobordo mínimo geométrico pondría el disco a 2,14 m de la base, casi a nivel de cubierta, lo que no tiene sentido para una lancha de planeo.
## 3.2 Marca de francobordo
Se propone **una marca a cada banda en x = 10,356 m** (centro de L, OM 5/03 8.3–8.4 y Anexo 1): disco de Ø 300 mm con trazo de 25 mm, cortado por una línea horizontal de 450 × 25 mm con su borde superior por el centro del disco, que va a **z = 0,970 m** (T_LL); línea de cubierta de 300 × 25 mm con su borde superior en z = 2,455 m (cubierta en el costado), pintada sobre el cintón; las líneas de carga de 230 × 25 mm a 350 mm del centro del disco (Anexo 1). El cintón (de cubierta −0,45 m a +0,05 m) no interfiere con el disco.
**Apartamiento a gestionar.** El HSC 2.9 (anillo en la abscisa del centro de flotación, x = 7,78 m) caería donde la flotación toca el pantoque (18 mm sobre él): el anillo quedaría 108 mm por debajo del pantoque, sobre el fondo en V. En x = 10,36 m el borde inferior del anillo queda 5 mm sobre el pantoque: sin conflicto. Se pide a la Prefectura el apartamiento del HSC 2.9.2.1 **[NV: aprobación de la Prefectura]**; si exigiera ambas marcas, serían dos juegos separados 2,64 m.
**Línea de agua dulce “D”.** La lancha navega en el Río de la Plata (agua dulce o salobre): la marca lleva la línea “D” (OM 5/03 6.2 y 8.5.5), con su borde superior **11 mm por encima** del borde superior de la línea FB (z = 0,981 m); el cálculo está en la sección 3.4 y el dibujo, en el detalle A del plano 1.
## 3.3 Marcas de calado y fórmulas de transposición (Ord. 29/71)
Las marcas de calado se pintan a cada banda, con cifras de 0,10 m de alto (el borde inferior de la cifra marca el calado, en decímetros) y se leen desde la línea base. **No se propone marca al centro**: la Ordenanza 29/71 no la pide “si corresponde” y no sería legible (a x 9,75 m el pantoque está a z = 0,842 m y la flotación, a 0,97 m, cae sobre el fondo en V). La ubicación definitiva y el tamaño de las letras dependen del **texto completo de la 29/71 [NV]**, que no se pudo obtener (se usó lo verificado de los arts. 3–5 y 8 según F33/F44).
TABLA#marcas|Marcas de calado: posición de cada cifra
| Marca | Cifra (dm) | Calado [m] | x desde Ppp [m] | |y| [m] | Distancia a Ppr [m] |
|---|---|---|---|---|---|
| Popa (espejo, inclinado 4°) | 8, 10, 12, 14 | 0,8 a 1,4 | 0,00 (±0,03) | 0,90 | 19,50 |
| Proa (costado) | 10, 12, 14 | 1,0 a 1,4 | 16,00 | sobre el costado: 1,14 / 1,30 / 1,45 (cifras 10 / 12 / 14) | 3,50 |

NOTA|En x = 16,00 m el pantoque está a z = 0,816 m: la cifra 8 de proa quedaría bajo el pantoque y no se usa. La marca de proa está retrasada respecto de Ppr (3,5 m) porque la flotación queda por debajo de la raíz de la roda. Las hélices (Ø 1,00 m, centro a z 0,230 m) tienen su punta inferior a z = −0,27 m, **0,26 m bajo la línea base** (dentro del túnel parcial): el calado a punta de hélice es la lectura + 0,27 m (calado navegacional de plena carga ≈ 1,28 m con el asiento de C1; A4-176). En proa, la flotación de plena carga a x = 16 m (0,942 m) queda **bajo la cifra 10** (z 1,00 m): para C1 la lectura de proa se estima entre el pantoque y esa cifra; se recomienda el indicador de calados del HSC 2.7.8 como respaldo [EST].
**Nombre, matrícula y puerto** (29/71 arts. 3–5, E = LOA = 21 m, tramo de 20 a 50 m): letras de 0,15 m y números de 0,07 m, color a definir (blanco sobre fondo oscuro o negro sobre claro). Nombre en el espejo (z 1,88–2,03 m, centrado) y en ambas amuras (x 15,2–15,9 m, z 1,80–1,95 m); puerto debajo del nombre en el espejo (0,12 m [EST]); matrícula en ambas aletas (x 1,2–1,5 m, z 1,70–1,77 m). IRAM 4503 y los arts. 2 y 8 completos **[NV]**.
A3APAISADO
VISTA3|entregables/C1/planos/C1_01_marcado_francobordo.png|Plano 1: perfil con marcas de calado, marca de francobordo con línea D, letras y transposición. Hoja A3 a escala 1:75, tamaño real (vectorial: .pdf y .dxf).

VERTICAL
**Transposición de calados.** Sean d_a la lectura en la marca de popa (x = 0) y d_f la lectura en la marca de proa (x = 16,00 m), ambas desde la línea base, promediadas entre bandas:
EQ|3.4|Tpp = d_a ;   Tpr = d_a + (Lw / 16,00) · (d_f − d_a) = d_a + 1,21875 · (d_f − d_a) ;   T = (Tpp + Tpr) / 2 ;   t = Tpp − Tpr
EQ|3.5|d_f = Tpp − (16,00 / Lw) · t = Tpp − 0,82051 · t     (inversa: de las perpendiculares a la marca de proa)
EQ|3.6|Δ = Δ_{tab}(T) + 100 · t · TPC · (Lw/2 − LCF) / Lw     (t en m, TPC en t/cm, LCF en m desde Ppp; primera corrección de asiento)
La extrapolación a Ppr amplifica 1,22 veces el error de lectura de proa. El rocker de la quilla (0,342 m en el espejo) no cambia las fórmulas, porque las escalas se leen desde la línea base y no desde la quilla local; la inclinación del espejo agrega ≤ 0,03 m en x y es despreciable. Con escora, **lea ambas bandas y promedie**. Las marcas solo sirven con la lancha parada o a menos de 3 kn: en planeo no son legibles. Para entrar a las tablas con un desplazamiento exacto es mejor la **tabla Δ–LCG de la sección 9.2** que la corrección de primer orden (esta última reproduce Δ con −0,05 % en C1 y −0,10 % en C5).
**Comprobación (plena carga C1):** Tpp = 1,023 m y Tpr = 0,924 m dan d_f = 1,023 − 0,82051 × (+0,099) = 0,942 m; con d_a = 1,023 y d_f = 0,942 se recupera Tpr = 1,023 + 1,21875 × (0,942 − 1,023) = 0,924 m.
## 3.4 Navegación en agua dulce (Río de la Plata)
Con la misma carga (mismo Δ y mismo LCG), en agua dulce (ρ = 1,000 t/m³) el volumen sumergido es 2,5 % mayor que en agua de mar (ρ = 1,025 t/m³) y el calado medio aumenta ≈ 1,1 cm. Todas las tablas del cuadernillo están en agua de mar; para agua dulce se aplican las reglas siguientes. Los valores salen del programa propio (A4-118, `calculos/agente4/c1_salida/c1_a118.txt`).
EQ|3.7|FWA = Δ / (40 · TPC) = 34,404 / (40 · 0,771) = 1,12 cm = **11 mm**   (OM 5/03 6.2; Δ y TPC de C1 en agua de mar, a T_LL)
EQ|3.8|Δ_{dulce} = Δ_{mar} · (1,000 / 1,025) = 0,9756 · Δ_{mar}   (mismo volumen sumergido)
Control físico: con el mismo Δ de 34,404 t en agua dulce el calado medio sube de 0,974 a 0,985 m (+1,16 cm), coincidente con el FWA de 11 mm (11,2 mm calculados). A la línea “D” (T_LL + 11 mm) se carga, por lo tanto, **el mismo Δ de servicio de 34,4 t**: no hay pérdida de carga útil en agua dulce.
TABLA#dulce|Misma carga en agua de mar y en agua dulce (mar / dulce): calados, francobordo en Ppr, GM corregido y ángulo de inundación
| Cond. | T mar [m] | T dulce [m] | ΔT [cm] | Tpr dulce [m] | Fb Ppr [mm] | GMc [m] | θf [°] |
|---|---|---|---|---|---|---|---|
| L0 | 0,907 | 0,917 | 1,05 | 0,927 | 2136 / 2123 | 2,554 / 2,569 | 84,0 / 83,2 |
| C1 | 0,974 | 0,985 | 1,16 | 0,938 | 2126 / 2112 | 2,886 / 2,893 | 74,4 / 73,4 |
| C2 | 0,968 | 0,979 | 1,15 | 0,928 | 2135 / 2122 | 2,875 / 2,883 | 74,8 / 73,8 |
| C3 | 0,956 | 0,968 | 1,13 | 0,910 | 2153 / 2140 | 2,927 / 2,937 | 75,6 / 74,6 |
| C4 | 0,952 | 0,963 | 1,12 | 0,956 | 2108 / 2094 | 2,675 / 2,686 | 78,9 / 78,0 |
| C5 | 0,940 | 0,951 | 1,10 | 0,980 | 2084 / 2070 | 2,506 / 2,518 | 81,9 / 81,0 |
| C6 | 0,928 | 0,939 | 1,08 | 0,963 | 2101 / 2087 | 2,551 / 2,564 | 82,7 / 81,8 |
| C7 | 0,918 | 0,929 | 1,06 | 0,958 | 2105 / 2092 | 2,483 / 2,497 | 84,0 / 83,1 |
| C8 | 0,968 | 0,980 | 1,15 | 0,939 | 2125 / 2111 | 2,828 / 2,836 | 75,4 / 74,4 |
| E1-C1 | 0,974 | 0,986 | 1,16 | 0,942 | 2122 / 2108 | 2,877 / 2,884 | 74,5 / 73,5 |
| E2-C1 | 0,977 | 0,988 | 1,16 | 0,954 | 2110 / 2096 | 2,845 / 2,852 | 74,9 / 73,9 |
| E3-C1 | 0,979 | 0,991 | 1,17 | 0,969 | 2096 / 2081 | 2,809 / 2,816 | 75,4 / 74,4 |
| E1-C5 | 0,940 | 0,951 | 1,10 | 0,984 | 2080 / 2066 | 2,498 / 2,510 | 82,0 / 81,1 |
| E2-C5 | 0,942 | 0,953 | 1,10 | 0,997 | 2067 / 2053 | 2,466 / 2,478 | 82,3 / 81,5 |
| E3-C5 | 0,944 | 0,956 | 1,11 | 1,012 | 2053 / 2038 | 2,432 / 2,443 | 82,7 / 81,9 |
| E4-C5 | 0,937 | 0,948 | 1,09 | 0,961 | 2103 / 2089 | 2,560 / 2,573 | 81,3 / 80,5 |
| H1-C5 | 0,941 | 0,952 | 1,10 | 0,978 | 2086 / 2072 | 2,515 / 2,527 | 81,6 / 80,7 |
| I1 | 0,959 | 0,971 | 1,13 | 0,962 | 2102 / 2088 | 2,709 / 2,719 | 78,1 / 77,1 |

En agua dulce el francobordo en Ppr baja 13–15 mm (mínimo 2 070 mm en C5 y 2 038 mm en E3-C5, límite extremo, contra 1 692,5 mm exigidos), el KMt sube 0,007–0,016 m (el GM mejora), las áreas de GZ y el margen del criterio meteorológico bajan muy poco y el ángulo de inundación baja ≈ 1° (mínimo 73,4° en C1). **Los 144 criterios se verifican también en agua dulce: 0 incumplimientos.**
**Regla para el Capitán en agua dulce.** (1) Lea los calados como siempre (las marcas no cambian). (2) El desplazamiento real es Δ_dulce = 0,9756 × Δ de la tabla de mar (ecuación 3.8). (3) Para saber cuánto calará una carga conocida, entre a las tablas con Δ × 1,025 (equivale a sumar ≈ 1,1 cm al calado de mar). (4) La planilla (sección 6) se hace igual, con el KMt de la tabla de mar entrando con Δ × 1,025: el KMt real en agua dulce es 0,007–0,016 m mayor, de modo que la regla queda del lado seguro. (5) El francobordo en proa baja ≈ 1,1 cm; la línea “D” indica el límite de carga.

# 4. Instrucciones al Capitán para evitar la zozobra (consigna 6f)
Esta sección reúne las medidas especiales. Todas las cifras salen de los cálculos de las secciones 5 a 8; las reglas simples (2,30 m, 0,10 m, 0,5 t, 30 %) son resúmenes prácticos de proyecto **[EST]**, que deberán ser revisados por la cátedra y la Prefectura.
## 4.1 Antes de zarpar
- Cierre y trinque **puertas y ventanas estancas** (S_LAT, S_VENT: se mojan a 80° o más), las **tapas de escotillas** de la cubierta y la **tapa del llenado y del venteo del combustible**. Ninguna abertura estanca se moja antes de 70° de escora; el borde de cubierta toca el agua a 32–33°.
- Verifique con la planilla de la sección 6 el desplazamiento, el KG virtual y los calados. Compare el calado de proa con el límite de francobordo (sección 3).
- Estibe y trinque todo equipo suelto, especialmente en cubierta y en el techo. No cargue más de **0,5 t** en cubierta o techo sin recalcular.
## 4.2 Combustible: alternar los tanques
Consumir de un solo tanque desparejo la lancha: con el estribor al 100 % y el babor al 10 % la escora permanente es de **2,7°** (condición I1, **prohibida**). La escora crece de forma casi lineal: unos 3,3° por cada 100 % de diferencia entre tanques. Para quedarse en 1° o menos, la diferencia de llenado entre bandas no debe pasar **30 %** de un tanque; para 0,5° o menos, 15 %. Alterne el consumo (cambie de tanque con frecuencia) y verifique el nivel de ambos con la sonda.
Los demás tanques (agua dulce, grises, negras, aceite, sentinas) son pequeños: con todos en su llenado más desfavorable a la vez, la pérdida de GM por superficie libre es de apenas 0,017 m (0,6 % del GM); en la llegada, 0,006 m (datos de A4: sin cambio con v14). **La superficie libre no es el problema de esta lancha**, pero la corrección se hace igual en la planilla.
## 4.3 Embarco y desembarco de prácticos
FIG|entregables/C1/informe/figuras/embarco.png|12.5|Escora estática por prácticos esperando en el borde de proa de una banda (base llegada, C5). Cada tramo se verifica contra el límite propio K9 = 5°.

- **Máximo 4 prácticos esperando en el borde de una misma banda**: escora 0,7° (E2-C5; 0,63° en E2-C1). El caso extremo de 8 prácticos juntos en el borde da 1,3° y **no es una maniobra normal**; las 11 personas juntas en un borde dan 1,8°, aceptable pero no deseable (referencia 10°, [NV]).
- Repártalos entre bandas y entre proa y popa; no concentre la gente en un solo borde ni sobre el techo.
- Desembarco por la popa-costado: máximo 4 en el borde de popa (0,74°).
- Recuperación de un hombre al agua con el brazo articulado: máximo 0,12 t izadas, escora de 0,34° como máximo (adoptado ≤ 0,5°). **No se iza ningún otro peso con el brazo** (la lancha no tiene pescante ni grúa).
## 4.4 En navegación: mar y velocidad
- La estabilidad estática es muy grande (GZ máximo de 0,90 a 0,95 m a 45–46°), pero el HSC 2.1.5 advierte, para las lanchas planeadoras, de **choque del pantoque (chine tripping), porpoising y pérdida de estabilidad transversal con la velocidad**. No hay ensayos ni criterio normativo cuantitativo en las fuentes (F36): **reduzca la velocidad con mar de aleta o de cuarta y evite giros cerrados a régimen de planeo** [EST, criterio cualitativo hasta que C2 o los ensayos lo cuantifiquen].
- Un giro a 21 kn con un radio de 3 a 5 esloras (58–98 m) escora la lancha unos 7° a 4° (referencia / orden de magnitud, circular estacionario, ángulo chico).
- **Engelamiento: no aplica** en la zona (Bahía Blanca, ≈ 38,7° S, y Río de la Plata) [NV: no hay climatología en las fuentes]. El cuadernillo declara: **no apto para zonas con engelamiento**.
## 4.5 Si hay avería o inundación
- Cierre las aberturas y los pasamuros; use las bombas de sentina.
- Con avería de costado o de fondo en uno o dos compartimentos contiguos, la lancha mantiene estabilidad y flotabilidad (sección 12). Después de una avería, **limite el estado de mar a Hs ≤ 1,5 m y vuelva a puerto a velocidad reducida**: es el valor declarado (el cálculo da 1,61–1,68 m en el peor caso; sección 12). Es una limitación operativa de la lancha averiada, no un requisito de diseño; con olas mayores se aplica el criterio del Capitán.
- La salida de gases debe tener su boca por encima de la cubierta de popa (z ≥ 2,55 m) con cuello de ganso y válvula antirretorno; si no, una avería de popa inundaría los motores por el escape.

# 5. Ángulos de inundación (consigna 6g)
El **ángulo de inundación** de una abertura es la escora a la que su borde inferior toca el agua (con libre trimado, a volumen y LCG constantes). Se calculó para 26 aberturas en las 18 condiciones; la tabla da el mínimo y el máximo entre las 17 condiciones de operación (todas menos la rosca). La abertura que determina cada ángulo es la de la primera columna.
TABLA#inund|Ángulos de inundación por abertura: mínimo y máximo entre las 17 condiciones de operación [°]
| Abertura | Clase | Mín. [°] | Máx. [°] |
|---|---|---|---|
| Borde de cubierta (trancanil) | – | 31,6 | 33,1 |
| Tapa del hueco de motor E (enrasada, sellada) | E | 70,3 | 81,2 |
| Tapa del hueco de motor B (enrasada, sellada) | E | 70,3 | 81,2 |
| Llenado de combustible E (x 3,50; y 1,95; z 2,935) | N | 74,4 | 84,9 |
| Llenado de combustible B | N | 74,4 | 84,9 |
| Venteo de combustible E (x 4,20; y 1,95; z 3,077) | N | 74,9 | 84,0 |
| Venteo de combustible B | N | 74,9 | 84,0 |
| Puerta lateral de casilla E (x 10,55; z 2,942) | W | 78,4 | 83,8 |
| Puerta lateral de casilla B | W | 78,4 | 83,8 |
| Ventana de escape E (z 3,35) | W | 79,1 | 82,5 |
| Ventana de escape B | W | 79,1 | 82,5 |
| Ventana fija E (z 3,55) | F | 80,3 | 83,3 |
| Ventana fija B | F | 80,3 | 83,3 |
| Toma de aire de sala de máquinas E (casilla, z 3,55) | N | 84,3 | 89,2 |
| Toma de aire de sala de máquinas B | N | 84,3 | 89,2 |
| HONGO E | N | 89,5 | > 90 |
| HONGO B | N | 89,5 | > 90 |
| TAN TAG TAD VENTEO | N | 89,5 | > 90 |
| S POP | W | > 90 | > 90 |
| S TECHO | E | > 90 | > 90 |
| HONGO COC | N | > 90 | > 90 |
| HONGO WC | N | > 90 | > 90 |
| PARABRISAS | F | > 90 | > 90 |
| ESC POP | E | > 90 | > 90 |
| ESC AUX | E | > 90 | > 90 |
| ESC AUX2 | E | > 90 | > 90 |
| ESC E3 | E | > 90 | > 90 |
| ESC PP | E | > 90 | > 90 |
| ESC EMERG | E | > 90 | > 90 |
| ESC CAD | E | > 90 | > 90 |
| ESCOBEN CADENA | FALTA | > 90 | > 90 |
| E3 ESCAPE GASES (z 1,5 [A3 propuesta]) | FALTA | > 90 | > 90 |

NOTA|Clase: E = tapa estanca con junta; W = puerta/ventana estanca a la intemperie; F = vidrio fijo; N = no estanca (ventilación, llenado). ESCOBEN_CADENA y la salida de gases (z 1,5 m, solo propuesta) están marcadas “por definir”: la salida de gases debe subirse a z ≥ 2,55 m (sección 4.5). Todos los valores salen del programa propio con libre trimado (el buque se acomoda a su asiento de equilibrio en cada escora: 74,4° para el llenado en C1). Con el asiento fijo de la condición adrizada el llenado daría ≈ 69°: es una cota inferior que no se usa, pero se informa porque sería menor que los 70° de la 5/03 1.4.4.
**Lectura práctica.** El **borde de cubierta toca el agua a 31,6–33,1°**: es el primer límite que ve el Capitán. La abertura **no estanca más baja es el llenado y venteo de combustible: 74,4° o más** (θf de la hoja de cada condición); la regla de la Ord. 5/03 1.4.4 (ventilaciones no sumergidas por debajo de 70°) se cumple con 4,4° de margen **con asiento libre** (la lectura física); con el asiento fijo de la condición adrizada daría ≈ 69° (el asiento por popa de v14 es mayor que el de v13: el margen bajó 2°). **Recomendación opcional:** si la Prefectura leyera la regla con asiento fijo, bastaría elevar la boca de llenado al menos 0,10 m (z ≥ 3,035 m), a decidir con el proyectista del arreglo. Las puertas y ventanas estancas están a 78° o más, los hongos de ventilación a 89,5° o más, y la puerta de popa, las escotillas de escape y el parabrisas a más de 90°. El hueco del motor (tapa enrasada y abulonada, que no se abre en la mar) es la abertura más baja de cualquier clase: 70,3° (C1). **El túnel de hélice no es una abertura de inundación**: su cielo (z 0,770 m) está bajo la flotación y no comunica con el interior del casco; la salida del eje atraviesa el casco por un pasacasco con prensaestopas (x 3,66 m, z 0,53 m).
El ángulo de inundación θf **no limita ninguna área** de las curvas de brazos adrizantes (θf ≫ 40°) y se informa en cada hoja de condición. La posición de las aberturas y su marcado en el arreglo están en el plano 2 (sección 2).

# 6. Criterios de estabilidad e instrucciones de cálculo (consigna 6h)
## 6.1 Criterios que se verifican
La lancha es **de gran velocidad por definición del HSC** (V ≥ 3,7·∇^{0,1667}: con ∇ = 33,6 m³ el umbral es 6,65 m/s = 12,9 kn y la lancha navega a 21 kn = 1,63 veces el umbral). Para una eslora menor de 24 m, la Ordenanza 1/16 (Agregado 2, 1.2.2) admite **criterios alternativos con aprobación de la Prefectura**; se adoptan los del HSC Code 2000 (Anexo 8, monocasco), completados con criterios del IS Code 2008 y propios. La Ordenanza 4-17 y la OM 3/79 no traen criterios numéricos de estabilidad.
TABLA#crit|Criterios de estabilidad K1 a K9
| Nº | Criterio | Exigido | Fuente y estado |
|---|---|---|---|
| K1 | GM inicial corregida por superficie libre | ≥ 0,15 m | HSC Anexo 8 1.6 [verificado] |
| K2 | GZ a 30° de escora | ≥ 0,20 m | HSC Anexo 8 1.4 [verificado] |
| K3 | Ángulo del GZ máximo | ≥ 15° | HSC Anexo 8 1.5 [verificado]; el IS Code pide 25° (informativo, también se cumple) |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | HSC Anexo 8 1.2 [verificado] |
| K5 | Área bajo GZ de 30° a 40° (o hasta θf) | ≥ 0,030 m·rad | HSC Anexo 8 1.3 [verificado] |
| K6 | Área bajo GZ de 0 a 40° | ≥ 0,090 m·rad | IS Code 2008 2.2.1.1 (no es HSC); se mantiene por ser más estricto [NV texto 1/16] |
| K7 | Criterio meteorológico (viento + balance) | φ0 ≤ 16° (o 80 % del ángulo del borde de cubierta) y área b ≥ área a; P = 504 Pa; balance 15° | HSC Anexo 8 1.1 [verificado]; φ1 = 15° sin ensayos; el IS 2.3 con tablas queda fuera de rango (B/d = 6,30 > 3,5) |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | Margen propio: el HSC solo usa θf para acotar las áreas; no existe un mínimo normativo |
| K9 | Escora estática por personas o izado | ≤ 5° y borde de cubierta fuera del agua | **Criterio propio [EST]**, sin fuente normativa |

**Presión de viento:** P = 504 Pa (equivale a 26,1 m/s). Con 13,8 m/s (Beaufort 6, [NV]) sería 141 Pa, 3,6 veces menos severo; se adopta el más severo. **Área lateral** para el viento: unos 48–50 m² (casco 33,5 m² + casilla 13,9 m² + mástil 1,0 m²), con su centroide a 2,46 m sobre la línea base, es decir **1,51 m sobre la flotación** de C1; el brazo del viento se mide hasta T/2 (centro de la obra viva) y vale 1,98–1,99 m: no confundir con la altura sobre la flotación. **Balance:** 15° (HSC Anexo 8 1.1, sin ensayos de apéndices). **Los 8 prácticos se consideran pasajeros como supuesto conservador**, aunque la Ord. 4-17 2.3–2.4 dice que no lo son: el criterio de aglomeración con las 11 personas en un borde da 1,53° (plena) y 1,83° (llegada), frente a una referencia de 10° [NV].
## 6.2 Cómo se calcula una condición de carga (planilla paso a paso)
1. **Armar la planilla.** Anote cada ítem con su peso y su posición: x (desde el espejo), y (+ estribor) y z (desde la quilla). Parta del buque en rosca (**28,609 t**; x 8,580 m; z 1,765 m); agregue las personas (95 kg por práctico, 85 kg por tripulante), cada tanque con su porcentaje de llenado (peso = volumen × densidad; combustible 0,85 t/m³ [EST]), equipos y cargas.
EQ|6.1|Δ = Σ w_{i} ;   LCG = Σ(w_{i} · x_{i}) / Δ ;   KG = Σ(w_{i} · z_{i}) / Δ ;   TCG = Σ(w_{i} · y_{i}) / Δ
2. **Corrección por superficie libre.** Para cada tanque con llenado menor de 98 % sume su ρ·iT (en la hoja de cada condición; máximo 0,19 t·m para un tanque de combustible) y divida por Δ. Todos los tanques en su llenado más desfavorable a la vez suman 0,017 m.
EQ|6.2|KGv = KG + Σ(ρ·iT) / Δ
3. **Entrar a la tabla de la sección 9.2** con Δ y LCG: obtiene el calado medio, Tpp, Tpr, el asiento y el KMt (esta tabla ya incluye el libre trimado).
EQ|6.3|GMc = KMt − KGv
4. **Comparar con los límites.** Basta que se cumpla **una** de estas dos condiciones: (a) **GMc ≥ 2,30 m**; o (b) **KGv ≤ KGv máx(Δ)** de la tabla 8.1 (= KG límite seguro − 0,10 m). Valen solo para **Δ entre 26 y 35 t y LCG entre 8,0 y 8,8 m** (las condiciones operativas están dentro: Δ 29,1–34,4 t, LCG 8,14–8,79 m); fuera de ese rango no se pueden usar. Con ellas se cubren los mínimos legales: GM ≥ 0,15 m, GZ(30°) ≥ 0,20 m, área 0–30° ≥ 0,055 m·rad, GZ máximo a 15° o más, y el criterio meteorológico. **Desplazamiento máximo de servicio 34,4 t.**
*Por qué 2,30 m (y no 2,15 m ni 1,95 m).* El GM mínimo que exige el criterio meteorológico depende del KMt, que varía con Δ y LCG (hasta 4,776 m en la tabla 9.2). En toda la rejilla Δ 26–35 t × LCG 8,0–8,8 m, con ρ 1,025 y 1,000, el máximo GM mínimo es 2,144 m (Δ 35 t, LCG 8,0 m, mar); más 0,10 m de resguardo da 2,244 m. Con el KMt de cada nodo, el requerido con resguardo es **2,240 m en agua de mar y 2,254 m en agua dulce** (Δ 34 t, LCG 8,0 m; la verificación independiente de A7 obtiene 2,257 y 2,272 m): la cifra de 2,25 m no tiene holgura en agua dulce (resguardo real 0,096 m). Se adopta por eso **2,30 m** (A4-187, ratificado en A3-207): cuesta nada, porque el GMc operativo mínimo es 2,43–2,50 m, y cubre los 2,272 m con +0,03 m. Las reglas anteriores no eran seguras para los desplazamientos de v14: GMc ≥ 1,95 m fallaba en 30 de los 50 nodos de la tabla 9.2 (ej.: Δ 35 t / LCG 8,0 m admitía KGv = 2,826 m, mayor que el KG límite menos 0,10 m = 2,532 m) y GMc ≥ 2,15 m (versión v13, para Δ ≤ 34 t) no cubre Δ 34,4 t en agua dulce. La condición (a) es suficiente pero no necesaria: con el LCG real, la condición (b) suele ser menos restrictiva (tabla 8.1, columnas de GMc mínimo por LCG; el mayor GMc mínimo de la columna LCG 8,0 m es 2,288 m, también ≤ 2,30 m).
5. **Francobordo.** Calcule el francobordo en proa = 3,050 − Tpr (m). Debe ser **≥ 1,6925 m** (Ord. 4-17 4.3.1.2).
6. **Escora estática:** la escora (°) ≈ 57,3 · TCG / GMc. No debería pasar de 1°; si pasa, corrija pesos o tanques.
7. **Si no cumple, no salga:** baje pesos altos, pase combustible o agua a tanques bajos, saque carga de cubierta, reduzca personas en cubierta.
8. **Regla del peso agregado:** cada 0,1 t en el techo (z 5,5 m) sube el KG 0,011 m. El margen operativo (≥ 0,5 m) tolera mucho más, pero **no cargue más de 0,5 t en cubierta o techo sin recalcular** [EST].
## 6.3 Ejemplo 1: planilla de la llegada (condición C5), resuelto
Δ = 30,731 t; KG = 1,814 m; corrección por superficie libre = +0,006 m ⇒ KGv = 1,820 m; KMt (con asiento) = 4,326 m ⇒ **GMc = KMt − KGv = 2,506 m ≥ 2,30 m: cumple** (la hoja 7.4 y la tabla 7.1 dan el mismo valor; el GM por pendiente de la curva GZ da 2,509 m, dentro de ±1 %). KG límite seguro a 30,7 t: 2,531 m ⇒ KGv máximo operativo 2,431 m; margen 0,611 m. Escora estática +0,05°. Calados Tpp 0,913 / Tpr 0,966 m ⇒ francobordo en proa 2084 mm ≥ 1 692 mm. (Las hojas detalladas están en la sección 7.)
## 6.4 Ejemplo 2: una carga que no está en el cuadernillo
Se quiere llevar, además de la llegada con 8 prácticos (C5), **0,40 t de equipo** estibado en la cubierta de proa (x = 15,0 m; y = 0; z = 2,9 m). Es una carga **[EST, ejemplo ilustrativo]**.
TABLA#ej2|Ejemplo 2: planilla de la carga agregada sobre C5
| Paso | Cálculo | Resultado |
|---|---|---|
| Δ | 30,731 + 0,40 | 31,131 t |
| LCG | (30,731 × 8,641 + 0,40 × 15,0) / 31,131 | 8,722 m |
| KG | (30,731 × 1,814 + 0,40 × 2,9) / 31,131 | 1,828 m |
| KGv (con superficie libre de C5) | 1,828 + 0,006 × 30,731 / 31,131 | 1,834 m |
| Tabla 9.2 con Δ y LCG | interpolación en Δ y LCG | KMt 4,287 m; T 0,948 m; Tpp 0,905 m; Tpr 0,991 m |
| GMc = KMt − KGv | 4,287 − 1,834 | **2,454 m** (≥ 2,30 m: cumple) |
| KG límite seguro (tabla 8.1) | interpolación a 31,1 t | 2,537 m; KGv máx = KG límite − 0,10 = 2,437 m; KGv = 1,834 m: cumple |
| Francobordo en proa | 3,050 − 0,991 | 2059 mm ≥ 1 692,5 mm: cumple |

Conclusión del ejemplo: la carga **se puede llevar** (cumple las dos condiciones, (a) y (b)), porque el GM sigue en 2,45 m y el KG sube solo 14 mm. Este mismo método se aplica a cualquier carga o cambio de tanques.
## 6.5 Ejemplo 3: lectura de calados y desplazamiento
Se leen d_a = 0,900 m en la marca de popa y d_f = 0,950 m en la de proa, con agua de mar. Entonces Tpp = 0,900 m; Tpr = 0,900 + 1,21875 × (0,950 − 0,900) = 0,961 m; T = 0,930 m; asiento t = -0,061 m (**6,1 cm por proa**). De la tabla 9.1 a T = 0,930 m: Δ_tab = 30,405 t; TPC = 0,732 t/cm; LCF = 7,913 m. Corrección de asiento: 100 × (-0,061) × 0,732 × (9,75 − 7,913) / 19,50 = -0,420 t ⇒ **Δ = 29,985 t**. Compare ese Δ con el de su planilla: la diferencia debe ser de 0,3 t o menos; si es mayor, hay un error de pesos o de lectura.
**El mismo ejemplo en agua dulce (Río de la Plata, ρ = 1,000).** Las lecturas de las marcas son las mismas (d_a = 0,900 m; d_f = 0,950 m), por lo tanto Tpp, Tpr, T y asiento son los de arriba. Pero la tabla 9.1 está en agua de mar: los 29,985 t son el desplazamiento que tendría la lancha *si el agua fuera de mar*. En agua dulce el mismo volumen sumergido pesa menos: Δ_dulce = 29,985 × 0,9756 = **29,254 t** (-0,732 t). Al revés: para conocer el calado con una carga de 29,254 t en agua dulce se entra a la tabla con 29,254 × 1,025 = 29,985 t, es decir, la lancha cala ≈ 1,1 cm más que en agua de mar con ese mismo peso. Sección 3.4.

# 7. Condiciones de carga y verificación de criterios (consigna 6i)
## 7.1 Índice de condiciones y uso
Se calcularon 18 condiciones de carga, todas con libre trimado y superficie libre. Las **reglamentarias** son las cuatro condiciones mínimas por analogía con los buques de pasaje (salida y llegada, con y sin prácticos) **[NV: la Ord. 1/16 Ag. 1 3.4.1 no se pudo leer; no hay una condición específica para lanchas de prácticos]**; las **propias** cubren el desplazamiento máximo y mínimo, el embarco, el hombre al agua y la superficie libre máxima. No se calcula condición especificada con asiento fijo: todas las hojas usan el asiento de equilibrio. No se incluye engelamiento (sección 4.4); el agua embarcada en cubierta no se modela (cubierta sin borda, regala de 0,10 m: el agua drena por el costado); no hay absorción de agua (casco, estructura y cubierta de aluminio).
TABLA#indice|Condiciones de carga calculadas
| Cond. | Δ [t] | KGv [m] | GMc [m] | Escora [°] | T [m] | Asiento [cm] | K1–K9 | Dónde |
|---|---|---|---|---|---|---|---|---|
| L0 | 28,61 | 1,765 | 2,554 | 0,00 | 0,907 | -1,5 | K1–K8 cumple | hoja 7.16 |
| C1 | 34,40 | 1,768 | 2,886 | 0,13 | 0,974 | +9,9 | K1–K8 cumple | hoja 7.6 |
| C2 | 33,98 | 1,782 | 2,875 | 0,10 | 0,968 | +10,6 | K1–K8 cumple | hoja 7.2 |
| C3 | 33,22 | 1,738 | 2,927 | 0,10 | 0,956 | +11,9 | K1–K8 cumple | hoja 7.3 |
| C4 | 32,15 | 1,802 | 2,675 | 0,07 | 0,952 | +2,0 | K1–K8 cumple | hoja 7.7 |
| C5 | 30,73 | 1,820 | 2,506 | 0,05 | 0,940 | -5,3 | K1–K8 cumple | hoja 7.4 |
| C6 | 29,97 | 1,771 | 2,551 | 0,05 | 0,928 | -4,1 | K1–K8 cumple | hoja 7.5 |
| C7 | 29,14 | 1,794 | 2,483 | 0,00 | 0,918 | -5,4 | K1–K8 cumple | hoja 7.8 |
| C8 | 33,87 | 1,794 | 2,828 | 0,08 | 0,968 | +8,6 | K1–K8 cumple | hoja 7.9 |
| E1-C1 | 34,40 | 1,768 | 2,877 | 0,32 | 0,974 | +9,3 | K1–K6, K8, K9 cumple | solo tabla |
| E2-C1 | 34,40 | 1,766 | 2,845 | 0,63 | 0,977 | +7,2 | K1–K6, K8, K9 cumple | hoja 7.10 |
| E3-C1 | 34,40 | 1,764 | 2,809 | 1,13 | 0,979 | +4,9 | K1–K6, K8, K9 cumple | solo tabla |
| E1-C5 | 30,73 | 1,819 | 2,498 | 0,30 | 0,940 | -5,9 | K1–K6, K8, K9 cumple | solo tabla |
| E2-C5 | 30,73 | 1,817 | 2,466 | 0,70 | 0,942 | -8,1 | K1–K6, K8, K9 cumple | hoja 7.11 |
| E3-C5 | 30,73 | 1,815 | 2,432 | 1,34 | 0,944 | -10,6 | K1–K6, K8, K9 cumple | hoja 7.12 |
| E4-C5 | 30,73 | 1,816 | 2,560 | 0,74 | 0,937 | -2,0 | K1–K6, K8, K9 cumple | hoja 7.13 |
| H1-C5 | 30,85 | 1,826 | 2,515 | 0,34 | 0,941 | -4,6 | K1–K6, K8, K9 cumple | hoja 7.14 |
| I1 | 32,73 | 1,787 | 2,709 | 2,67 | 0,959 | +2,3 | K1–K6, K8, K9 cumple | hoja 7.15 |

NOTA|Asiento positivo por popa. GMc = KMt − KGv del programa propio con libre trimado y malla fina (valor canónico; T, Tpp, Tpr y asiento son los mismos). Las condiciones E1-C1, E3-C1 y E1-C5 se calcularon pero no tienen hoja propia: son variantes del embarco con 1 o 8 prácticos sobre C1 o C5 y quedan cubiertas por E2-C1, E2-C5 y E3-C5.
PAGEBREAK
## 7.2 Condición C2: salida de puerto con prácticos
**Tipo:** REGLAMENTARIA (a) [NV]. **Uso:** Zarpar del puerto con la tripulación y los 8 prácticos y los tanques llenos: compare su planilla con esta hoja.
TABLA|Condición C2: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 100 % | 1,862 | 3,841 | 2,310 | 1,385 | – |
| Tanque COMB BR 100 % | 1,862 | 3,841 | -2,310 | 1,385 | – |
| Tanque AGUA DULCE 100 % | 0,200 | 10,697 | 1,261 | 0,657 | – |
| Tanque ACEITE LIMPIO 100 % | 0,107 | 3,850 | -0,800 | 1,029 | – |
| Tanque AGUAS NEGRAS 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque AGUAS GRISES 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque ACEITE SUCIO 0 % | 0,000 | 3,850 | 0,000 | 0,900 | – |
| Tanque SENTINAS LODOS 0 % | 0,000 | 9,100 | 0,000 | 0,000 | – |
| **TOTAL (Δ)** | **33,980** | **8,164** | **0,005** | **1,782** | **0,000** |

TABLA|Condición C2: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 33,980 t | Calado medio T | 0,968 m |
| LCG (x) | 8,164 m | Calado en Ppp / Ppr | 1,020 / 0,915 m |
| TCG (y) | 0,0050 m | Asiento (+ popa) | +10,6 cm |
| KG (sólido) | 1,782 m | KMt (con asiento) | 4,657 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,875 m |
| KG virtual (KGv) | 1,782 m | GM corregido GMc = KMt − KGv | 2,875 m |
| Escora estática | 0,10° | Francobordo en Ppr | 2135 mm (≥ 1 692,5) |
| θ borde de cubierta | 31,9° | θf (abertura no estanca más baja) | 74,8° |
| GM por pendiente de GZ (control) | 2,880 m | Diferencia con GMc | 0,17 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición C2: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,875 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,762 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,931 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2427 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1477 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3904 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,1°; a 0,1036, b 0,3680 m·rad (b/a 3,55) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 74,8°; borde de cubierta 31,9° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C2.png|13.5|Condición C2: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.3 Condición C3: salida solo con tripulación
**Tipo:** REGLAMENTARIA (c) [NV]. **Uso:** Salir a buscar a los prácticos (solo tripulación) con consumibles al 100 %.
TABLA|Condición C3: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Descuento: prácticos que no embarcan (8 × 0,095 t) | -0,760 | 9,270 | -0,000 | 3,750 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 100 % | 1,862 | 3,841 | 2,310 | 1,385 | – |
| Tanque COMB BR 100 % | 1,862 | 3,841 | -2,310 | 1,385 | – |
| Tanque AGUA DULCE 100 % | 0,200 | 10,697 | 1,261 | 0,657 | – |
| Tanque ACEITE LIMPIO 100 % | 0,107 | 3,850 | -0,800 | 1,029 | – |
| Tanque AGUAS NEGRAS 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque AGUAS GRISES 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque ACEITE SUCIO 0 % | 0,000 | 3,850 | 0,000 | 0,900 | – |
| Tanque SENTINAS LODOS 0 % | 0,000 | 9,100 | 0,000 | 0,000 | – |
| **TOTAL (Δ)** | **33,220** | **8,139** | **0,005** | **1,737** | **0,000** |

TABLA|Condición C3: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 33,220 t | Calado medio T | 0,956 m |
| LCG (x) | 8,139 m | Calado en Ppp / Ppr | 1,016 / 0,897 m |
| TCG (y) | 0,0051 m | Asiento (+ popa) | +11,9 cm |
| KG (sólido) | 1,737 m | KMt (con asiento) | 4,664 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,927 m |
| KG virtual (KGv) | 1,738 m | GM corregido GMc = KMt − KGv | 2,927 m |
| Escora estática | 0,10° | Francobordo en Ppr | 2153 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,2° | θf (abertura no estanca más baja) | 75,6° |
| GM por pendiente de GZ (control) | 2,937 m | Diferencia con GMc | 0,34 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición C3: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,927 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,787 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,971 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2498 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1528 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,4026 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,2°; a 0,1062, b 0,3823 m·rad (b/a 3,60) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 75,6°; borde de cubierta 32,2° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C3.png|13.5|Condición C3: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.4 Condición C5: llegada con prácticos (10 % de consumibles)
**Tipo:** REGLAMENTARIA (b) [NV]; la de menor GM entre las operativas normales. **Uso:** Regreso con los 8 prácticos y 10 % de consumibles.
TABLA|Condición C5: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **30,731** | **8,641** | **0,002** | **1,814** | **0,176** |

TABLA|Condición C5: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 30,731 t | Calado medio T | 0,940 m |
| LCG (x) | 8,641 m | Calado en Ppp / Ppr | 0,913 / 0,966 m |
| TCG (y) | 0,0024 m | Asiento (+ popa) | -5,3 cm |
| KG (sólido) | 1,814 m | KMt (con asiento) | 4,326 m |
| Corrección por superficie libre | 0,0057 m | GM sólido | 2,512 m |
| KG virtual (KGv) | 1,820 m | GM corregido GMc = KMt − KGv | 2,506 m |
| Escora estática | 0,05° | Francobordo en Ppr | 2084 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,6° | θf (abertura no estanca más baja) | 81,9° |
| GM por pendiente de GZ (control) | 2,509 m | Diferencia con GMc | 0,12 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición C5: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,506 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,731 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,909 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2298 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1426 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3724 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,8°; a 0,1014, b 0,3293 m·rad (b/a 3,25) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 81,9°; borde de cubierta 32,6° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C5.png|13.5|Condición C5: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.5 Condición C6: llegada solo con tripulación
**Tipo:** REGLAMENTARIA (d) [NV]. **Uso:** Regreso sin prácticos y 10 % de consumibles.
TABLA|Condición C6: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Descuento: prácticos que no embarcan (8 × 0,095 t) | -0,760 | 9,270 | -0,000 | 3,750 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **29,971** | **8,625** | **0,002** | **1,765** | **0,176** |

TABLA|Condición C6: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 29,971 t | Calado medio T | 0,928 m |
| LCG (x) | 8,625 m | Calado en Ppp / Ppr | 0,908 / 0,949 m |
| TCG (y) | 0,0024 m | Asiento (+ popa) | -4,1 cm |
| KG (sólido) | 1,765 m | KMt (con asiento) | 4,322 m |
| Corrección por superficie libre | 0,0059 m | GM sólido | 2,557 m |
| KG virtual (KGv) | 1,771 m | GM corregido GMc = KMt − KGv | 2,551 m |
| Escora estática | 0,05° | Francobordo en Ppr | 2101 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,9° | θf (abertura no estanca más baja) | 82,7° |
| GM por pendiente de GZ (control) | 2,553 m | Diferencia con GMc | 0,08 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición C6: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,551 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,757 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,952 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2371 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1480 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3851 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,8°; a 0,1040, b 0,3436 m·rad (b/a 3,30) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 82,7°; borde de cubierta 32,9° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C6.png|13.5|Condición C6: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.6 Condición C1: plena carga de diseño
**Tipo:** PROPIA: envolvente de desplazamiento máximo. **Uso:** Plena carga de diseño: mayor calado y menor francobordo posibles; no superar.
TABLA|Condición C1: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 100 % | 1,862 | 3,841 | 2,310 | 1,385 | – |
| Tanque COMB BR 100 % | 1,862 | 3,841 | -2,310 | 1,385 | – |
| Tanque AGUA DULCE 100 % | 0,200 | 10,697 | 1,261 | 0,657 | – |
| Tanque ACEITE LIMPIO 100 % | 0,107 | 3,850 | -0,800 | 1,029 | – |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **34,404** | **8,176** | **0,007** | **1,768** | **0,000** |

TABLA|Condición C1: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 34,404 t | Calado medio T | 0,974 m |
| LCG (x) | 8,176 m | Calado en Ppp / Ppr | 1,023 / 0,924 m |
| TCG (y) | 0,0066 m | Asiento (+ popa) | +9,9 cm |
| KG (sólido) | 1,768 m | KMt (con asiento) | 4,654 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,886 m |
| KG virtual (KGv) | 1,768 m | GM corregido GMc = KMt − KGv | 2,886 m |
| Escora estática | 0,13° | Francobordo en Ppr | 2126 mm (≥ 1 692,5) |
| θ borde de cubierta | 31,7° | θf (abertura no estanca más baja) | 74,4° |
| GM por pendiente de GZ (control) | 2,887 m | Diferencia con GMc | 0,03 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición C1: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,886 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,768 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,937 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2441 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1488 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3929 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,1°; a 0,1028, b 0,3728 m·rad (b/a 3,63) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 74,4°; borde de cubierta 31,7° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C1.png|13.5|Condición C1: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.7 Condición C4: media carga
**Tipo:** PROPIA (Ord. 4-17 4.3.1.2: francobordo a media carga). **Uso:** Condición intermedia de navegación.
TABLA|Condición C4: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,025 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 50 % | 0,931 | 3,850 | 2,270 | 1,149 | 0,145 |
| Tanque COMB BR 50 % | 0,931 | 3,850 | -2,270 | 1,149 | 0,145 |
| Tanque AGUA DULCE 50 % | 0,100 | 10,696 | 1,175 | 0,569 | 0,037 |
| Tanque ACEITE LIMPIO 50 % | 0,053 | 3,850 | -0,800 | 0,964 | 0,023 |
| Tanque AGUAS NEGRAS 50 % | 0,061 | 11,590 | -1,108 | 0,535 | 0,016 |
| Tanque AGUAS GRISES 50 % | 0,050 | 11,589 | 1,090 | 0,521 | 0,012 |
| Tanque ACEITE SUCIO 50 % | 0,054 | 3,850 | 0,800 | 0,964 | 0,023 |
| Tanque SENTINAS LODOS 50 % | 0,048 | 9,104 | 0,000 | 0,159 | 0,024 |
| **TOTAL (Δ)** | **32,151** | **8,417** | **0,003** | **1,789** | **0,427** |

TABLA|Condición C4: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 32,151 t | Calado medio T | 0,952 m |
| LCG (x) | 8,417 m | Calado en Ppp / Ppr | 0,962 / 0,942 m |
| TCG (y) | 0,0034 m | Asiento (+ popa) | +2,0 cm |
| KG (sólido) | 1,789 m | KMt (con asiento) | 4,477 m |
| Corrección por superficie libre | 0,0133 m | GM sólido | 2,689 m |
| KG virtual (KGv) | 1,802 m | GM corregido GMc = KMt − KGv | 2,675 m |
| Escora estática | 0,07° | Francobordo en Ppr | 2108 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,3° | θf (abertura no estanca más baja) | 78,9° |
| GM por pendiente de GZ (control) | 2,686 m | Diferencia con GMc | 0,41 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición C4: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,675 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,746 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,922 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2362 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1452 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3814 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,5°; a 0,1029, b 0,3483 m·rad (b/a 3,38) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 78,9°; borde de cubierta 32,3° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C4.png|13.5|Condición C4: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.8 Condición C7: ligera (rosca + tripulación)
**Tipo:** PROPIA: desplazamiento mínimo. **Uso:** Astillero, varada o sin combustible (rosca + 3 tripulantes + equipos).
TABLA|Condición C7: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Descuento: prácticos que no embarcan (8 × 0,095 t) | -0,760 | 9,270 | -0,000 | 3,750 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,000 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 0 % | 0,000 | 3,825 | 0,000 | 0,000 | – |
| Tanque COMB BR 0 % | 0,000 | 3,825 | 0,000 | 0,000 | – |
| Tanque AGUA DULCE 0 % | 0,000 | 10,700 | 0,000 | 0,000 | – |
| Tanque ACEITE LIMPIO 0 % | 0,000 | 3,850 | 0,000 | 0,900 | – |
| Tanque AGUAS NEGRAS 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque AGUAS GRISES 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque ACEITE SUCIO 0 % | 0,000 | 3,850 | 0,000 | 0,900 | – |
| Tanque SENTINAS LODOS 0 % | 0,000 | 9,100 | 0,000 | 0,000 | – |
| **TOTAL (Δ)** | **29,139** | **8,678** | **0,000** | **1,794** | **0,000** |

TABLA|Condición C7: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 29,139 t | Calado medio T | 0,918 m |
| LCG (x) | 8,678 m | Calado en Ppp / Ppr | 0,891 / 0,945 m |
| TCG (y) | 0,0001 m | Asiento (+ popa) | -5,4 cm |
| KG (sólido) | 1,794 m | KMt (con asiento) | 4,277 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,483 m |
| KG virtual (KGv) | 1,794 m | GM corregido GMc = KMt − KGv | 2,483 m |
| Escora estática | 0,00° | Francobordo en Ppr | 2105 mm (≥ 1 692,5) |
| θ borde de cubierta | 33,1° | θf (abertura no estanca más baja) | 84,0° |
| GM por pendiente de GZ (control) | 2,484 m | Diferencia con GMc | 0,04 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición C7: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,483 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,746 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,940 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2332 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1458 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3790 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 4,0°; a 0,1041, b 0,3310 m·rad (b/a 3,18) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 84,0°; borde de cubierta 33,1° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C7.png|13.5|Condición C7: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.9 Condición C8: superficie libre máxima
**Tipo:** PROPIA: verificación de superficie libre (no operativa). **Uso:** No se opera así: demuestra que la superficie libre de los tanques no cambia la conclusión.
TABLA|Condición C8: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 95 % | 1,769 | 3,841 | 2,307 | 1,362 | 0,185 |
| Tanque COMB BR 95 % | 1,769 | 3,841 | -2,307 | 1,362 | 0,185 |
| Tanque AGUA DULCE 63 % | 0,126 | 10,696 | 1,208 | 0,594 | 0,049 |
| Tanque ACEITE LIMPIO 5 % | 0,005 | 3,850 | -0,800 | 0,906 | 0,023 |
| Tanque AGUAS NEGRAS 95 % | 0,115 | 11,592 | -1,187 | 0,598 | 0,043 |
| Tanque AGUAS GRISES 95 % | 0,095 | 11,591 | 1,162 | 0,578 | 0,032 |
| Tanque ACEITE SUCIO 5 % | 0,005 | 3,850 | 0,800 | 0,906 | 0,023 |
| Tanque SENTINAS LODOS 36 % | 0,034 | 9,106 | 0,000 | 0,141 | 0,024 |
| **TOTAL (Δ)** | **33,868** | **8,217** | **0,004** | **1,778** | **0,563** |

TABLA|Condición C8: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 33,868 t | Calado medio T | 0,968 m |
| LCG (x) | 8,217 m | Calado en Ppp / Ppr | 1,011 / 0,925 m |
| TCG (y) | 0,0038 m | Asiento (+ popa) | +8,6 cm |
| KG (sólido) | 1,778 m | KMt (con asiento) | 4,622 m |
| Corrección por superficie libre | 0,0166 m | GM sólido | 2,845 m |
| KG virtual (KGv) | 1,794 m | GM corregido GMc = KMt − KGv | 2,828 m |
| Escora estática | 0,08° | Francobordo en Ppr | 2125 mm (≥ 1 692,5) |
| θ borde de cubierta | 31,8° | θf (abertura no estanca más baja) | 75,4° |
| GM por pendiente de GZ (control) | 2,838 m | Diferencia con GMc | 0,35 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición C8: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,828 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,755 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,922 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2402 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1462 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3864 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,2°; a 0,1033, b 0,3628 m·rad (b/a 3,51) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 75,4°; borde de cubierta 31,8° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C8.png|13.5|Condición C8: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.10 Condición E2-C1: embarco por el costado, 4 prácticos (sobre plena carga)
**Tipo:** PROPIA (Ord. 4-17 4.4). **Uso:** Embarco por el costado: 4 prácticos esperando en el borde de proa (base plena carga).
TABLA|Condición E2-C1: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Descuento: prácticos que dejan su butaca (4 × 0,095 t) | -0,380 | 8,710 | -0,000 | 3,750 | – |
| Prácticos de pie en el borde (4 × 0,095 t) | 0,380 | 14,900 | 2,237 | 3,548 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 100 % | 1,862 | 3,841 | 2,310 | 1,385 | – |
| Tanque COMB BR 100 % | 1,862 | 3,841 | -2,310 | 1,385 | – |
| Tanque AGUA DULCE 100 % | 0,200 | 10,697 | 1,261 | 0,657 | – |
| Tanque ACEITE LIMPIO 100 % | 0,107 | 3,850 | -0,800 | 1,029 | – |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **34,404** | **8,244** | **0,031** | **1,766** | **0,000** |

TABLA|Condición E2-C1: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 34,404 t | Calado medio T | 0,977 m |
| LCG (x) | 8,244 m | Calado en Ppp / Ppr | 1,013 / 0,940 m |
| TCG (y) | 0,0313 m | Asiento (+ popa) | +7,2 cm |
| KG (sólido) | 1,766 m | KMt (con asiento) | 4,611 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,845 m |
| KG virtual (KGv) | 1,766 m | GM corregido GMc = KMt − KGv | 2,845 m |
| Escora estática | 0,63° | Francobordo en Ppr | 2110 mm (≥ 1 692,5) |
| θ borde de cubierta | 31,6° | θf (abertura no estanca más baja) | 74,9° |
| GM por pendiente de GZ (control) | 2,851 m | Diferencia con GMc | 0,21 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición E2-C1: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,845 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,767 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,936 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2431 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1485 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3916 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 74,9°; borde de cubierta 31,6° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 0,63° (borde se sumerge a 31,6°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_E2-C1.png|13.5|Condición E2-C1: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.11 Condición E2-C5: embarco por el costado, 4 prácticos (sobre llegada)
**Tipo:** PROPIA (Ord. 4-17 4.4). **Uso:** Embarco por el costado: 4 prácticos esperando en el borde de proa (base llegada).
TABLA|Condición E2-C5: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Descuento: prácticos que dejan su butaca (4 × 0,095 t) | -0,380 | 8,710 | -0,000 | 3,750 | – |
| Prácticos de pie en el borde (4 × 0,095 t) | 0,380 | 14,900 | 2,237 | 3,548 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **30,731** | **8,717** | **0,030** | **1,812** | **0,176** |

TABLA|Condición E2-C5: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 30,731 t | Calado medio T | 0,942 m |
| LCG (x) | 8,717 m | Calado en Ppp / Ppr | 0,902 / 0,983 m |
| TCG (y) | 0,0300 m | Asiento (+ popa) | -8,1 cm |
| KG (sólido) | 1,812 m | KMt (con asiento) | 4,284 m |
| Corrección por superficie libre | 0,0057 m | GM sólido | 2,472 m |
| KG virtual (KGv) | 1,817 m | GM corregido GMc = KMt − KGv | 2,466 m |
| Escora estática | 0,70° | Francobordo en Ppr | 2067 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,5° | θf (abertura no estanca más baja) | 82,3° |
| GM por pendiente de GZ (control) | 2,469 m | Diferencia con GMc | 0,12 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición E2-C5: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,466 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,729 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,907 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2284 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1422 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3707 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 82,3°; borde de cubierta 32,5° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 0,70° (borde se sumerge a 32,5°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_E2-C5.png|13.5|Condición E2-C5: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.12 Condición E3-C5: embarco extremo, 8 prácticos juntos en el borde
**Tipo:** PROPIA: límite extremo, NO es una maniobra normal. **Uso:** Los 8 prácticos juntos en el borde de proa de una banda: muestra que aun así hay estabilidad de sobra.
TABLA|Condición E3-C5: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Descuento: prácticos que dejan su butaca (8 × 0,095 t) | -0,760 | 9,270 | -0,000 | 3,750 | – |
| Prácticos de pie en el borde (8 × 0,095 t) | 0,760 | 15,088 | 2,199 | 3,559 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **30,731** | **8,785** | **0,057** | **1,809** | **0,176** |

TABLA|Condición E3-C5: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 30,731 t | Calado medio T | 0,944 m |
| LCG (x) | 8,785 m | Calado en Ppp / Ppr | 0,892 / 0,997 m |
| TCG (y) | 0,0568 m | Asiento (+ popa) | -10,6 cm |
| KG (sólido) | 1,809 m | KMt (con asiento) | 4,247 m |
| Corrección por superficie libre | 0,0057 m | GM sólido | 2,438 m |
| KG virtual (KGv) | 1,815 m | GM corregido GMc = KMt − KGv | 2,432 m |
| Escora estática | 1,34° | Francobordo en Ppr | 2053 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,4° | θf (abertura no estanca más baja) | 82,7° |
| GM por pendiente de GZ (control) | 2,434 m | Diferencia con GMc | 0,08 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición E3-C5: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,432 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,727 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,905 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2272 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1420 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3692 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 82,7°; borde de cubierta 32,4° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 1,34° (borde se sumerge a 32,4°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_E3-C5.png|13.5|Condición E3-C5: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.13 Condición E4-C5: desembarco por popa, 4 prácticos
**Tipo:** PROPIA (Ord. 4-17 4.4.2.3). **Uso:** Desembarco por la popa-costado con 4 prácticos en el borde de popa.
TABLA|Condición E4-C5: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Descuento: prácticos que dejan su butaca (4 × 0,095 t) | -0,380 | 8,710 | -0,000 | 3,750 | – |
| Prácticos de pie en el borde (4 × 0,095 t) | 0,380 | 1,550 | 2,472 | 3,418 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **30,731** | **8,552** | **0,033** | **1,810** | **0,176** |

TABLA|Condición E4-C5: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 30,731 t | Calado medio T | 0,937 m |
| LCG (x) | 8,552 m | Calado en Ppp / Ppr | 0,927 / 0,947 m |
| TCG (y) | 0,0329 m | Asiento (+ popa) | -2,0 cm |
| KG (sólido) | 1,810 m | KMt (con asiento) | 4,376 m |
| Corrección por superficie libre | 0,0057 m | GM sólido | 2,566 m |
| KG virtual (KGv) | 1,816 m | GM corregido GMc = KMt − KGv | 2,560 m |
| Escora estática | 0,74° | Francobordo en Ppr | 2103 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,7° | θf (abertura no estanca más baja) | 81,3° |
| GM por pendiente de GZ (control) | 2,564 m | Diferencia con GMc | 0,16 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición E4-C5: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,560 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,736 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,917 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2323 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1437 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3759 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 81,3°; borde de cubierta 32,7° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 0,74° (borde se sumerge a 32,7°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_E4-C5.png|13.5|Condición E4-C5: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.14 Condición H1-C5: hombre al agua
**Tipo:** PROPIA (Ord. 4-17 6.1.1). **Uso:** Recuperar a un hombre al agua con el brazo articulado (0,12 t izadas).
TABLA|Condición H1-C5: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| +hombre al agua 0,12 t [EST] | 0,120 | 3,000 | 3,200 | 3,300 | – |
| **TOTAL (Δ)** | **30,851** | **8,619** | **0,015** | **1,820** | **0,176** |

TABLA|Condición H1-C5: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 30,851 t | Calado medio T | 0,941 m |
| LCG (x) | 8,619 m | Calado en Ppp / Ppr | 0,918 / 0,964 m |
| TCG (y) | 0,0148 m | Asiento (+ popa) | -4,6 cm |
| KG (sólido) | 1,820 m | KMt (con asiento) | 4,340 m |
| Corrección por superficie libre | 0,0057 m | GM sólido | 2,520 m |
| KG virtual (KGv) | 1,826 m | GM corregido GMc = KMt − KGv | 2,515 m |
| Escora estática | 0,34° | Francobordo en Ppr | 2086 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,5° | θf (abertura no estanca más baja) | 81,6° |
| GM por pendiente de GZ (control) | 2,518 m | Diferencia con GMc | 0,12 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición H1-C5: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,515 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,729 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,906 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2294 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1421 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3715 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 81,6°; borde de cubierta 32,5° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 0,34° (borde se sumerge a 32,5°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_H1-C5.png|13.5|Condición H1-C5: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.15 Condición I1: combustible desparejo (PROHIBIDA)
**Tipo:** PROHIBIDA: ejemplo de lo que NO hay que hacer. **Uso:** Consumir solo de un tanque de combustible (estribor 100 %, babor 10 %): muestra la escora permanente que se genera.
TABLA|Condición I1: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| Equipos de seguridad removibles | 0,275 | 16,000 | 0,000 | 3,011 | – |
| Personas y equipaje (11) | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 100 % | 1,862 | 3,841 | 2,310 | 1,385 | – |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 100 % | 0,200 | 10,697 | 1,261 | 0,657 | – |
| Tanque ACEITE LIMPIO 100 % | 0,107 | 3,850 | -0,800 | 1,029 | – |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **32,728** | **8,398** | **0,126** | **1,785** | **0,075** |

TABLA|Condición I1: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 32,728 t | Calado medio T | 0,959 m |
| LCG (x) | 8,398 m | Calado en Ppp / Ppr | 0,971 / 0,948 m |
| TCG (y) | 0,1264 m | Asiento (+ popa) | +2,3 cm |
| KG (sólido) | 1,785 m | KMt (con asiento) | 4,497 m |
| Corrección por superficie libre | 0,0023 m | GM sólido | 2,711 m |
| KG virtual (KGv) | 1,787 m | GM corregido GMc = KMt − KGv | 2,709 m |
| Escora estática | 2,67° | Francobordo en Ppr | 2102 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,1° | θf (abertura no estanca más baja) | 78,1° |
| GM por pendiente de GZ (control) | 2,722 m | Diferencia con GMc | 0,48 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición I1: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,709 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,753 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,928 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2382 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1464 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3846 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 78,1°; borde de cubierta 32,1° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 2,72° (borde se sumerge a 32,1°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_I1.png|13.5|Condición I1: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

**Esta condición está prohibida.** Aunque cumple todos los criterios (escora de 3,0° ≤ 5°), una lancha con 3° de escora permanente por combustible desparejo es una condición operativa mal gestionada: consumo alternado obligatorio (sección 4.2).
PAGEBREAK
## 7.16 Condición L0: buque en rosca (referencia)
**Tipo:** REFERENCIA (no operativa). **Uso:** Buque en rosca: punto de partida de todas las planillas.
TABLA|Condición L0: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 28,608 | 8,580 | 0,000 | 1,765 | – |
| **TOTAL (Δ)** | **28,608** | **8,580** | **0,000** | **1,765** | **0,000** |

TABLA|Condición L0: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 28,608 t | Calado medio T | 0,907 m |
| LCG (x) | 8,580 m | Calado en Ppp / Ppr | 0,900 / 0,914 m |
| TCG (y) | 0,0001 m | Asiento (+ popa) | -1,5 cm |
| KG (sólido) | 1,765 m | KMt (con asiento) | 4,318 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,554 m |
| KG virtual (KGv) | 1,765 m | GM corregido GMc = KMt − KGv | 2,554 m |
| Escora estática | 0,00° | Francobordo en Ppr | 2136 mm (≥ 1 692,5) |
| θ borde de cubierta | 33,5° | θf (abertura no estanca más baja) | 84,0° |
| GM por pendiente de GZ (control) | 2,555 m | Diferencia con GMc | 0,04 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición L0: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,554 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,766 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,971 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2396 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1498 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3894 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 4,0°; a 0,1069, b 0,3419 m·rad (b/a 3,20) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 84,0°; borde de cubierta 33,5° | SÍ |

FIG|entregables/C1/informe/figuras/gz_L0.png|13.5|Condición L0: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

La rosca incluye el margen de diseño de 15 % (3,73 t en la condición L0 de C0 v14) como si fuera peso real; en el buque real, el peso medido en la prueba de inclinación lo reemplaza.
## 7.17 Síntesis de las curvas de brazos adrizantes
FIG|entregables/C1/informe/figuras/gz_todas.png|14.5|Curvas GZ de las condiciones reglamentarias y críticas: todas superan por mucho el mínimo de 0,20 m a 30°.

TABLA#margenes|Márgenes mínimos entre las 17 condiciones de operación (variante A)
| Criterio | Peor valor obtenido | Exigido |
|---|---|---|
| K1 | 2,432 m (E3-C5) | 0,15 m |
| K2 | 0,727 m (E3-C5) | 0,20 m |
| K3 | 45° (C1) | 15° |
| K4 | 0,2272 m·rad (E3-C5) | 0,055 |
| K5 | 0,1420 m·rad (E3-C5) | 0,030 |
| K6 | 0,3692 m·rad (E3-C5) | 0,090 |
| K8 | 74,4° (C1) | 40° |
| K9 | 2,72° (I1) | 5° |
| K7 | b/a ≥ 3,18 (C7); φ0 ≤ 4,0° (operativas) | b/a ≥ 1; φ0 ≤ 16° |

**Sensibilidad del criterio meteorológico (K7), rotulada como tal, no como margen normativo.** El balance φ1 = 15° es el del HSC sin ensayos. La relación b/a vale 1 recién con φ1 = 33,8° (C1), 31,5° (C5) y 31,1° (C7): la verificación resiste un balance más de dos veces mayor (b/a 3,63 / 3,25 / 3,18 con 15°; A4, c1_tablas). La sensibilidad a la presión de viento (v13: el margen equivalía a unas dos veces la presión adoptada) no se recalculó con v14; la tendencia es la misma porque GZ y KMt mejoraron (+0,01…+0,02 m).

# 8. Curva de KG límite y regla operativa (consigna 6j)
El **KG límite** es el mayor KG virtual con el que se cumplen todos los criterios para cada desplazamiento (se resolvió por bisección con el programa propio, en cada nodo de la tabla 9.2). **Manda siempre el criterio meteorológico K7**; los demás criterios (K1 a K6) permiten un KG de 2,88 m o más. El KG límite baja a medida que el LCG se corre a proa del LCB (−0,05 m por cada 0,4 m) y en agua dulce (−0,004 m): por eso la tabla 8.1 da el **KG límite seguro**, el menor de la rejilla LCG 8,0–8,8 m y ρ 1,000–1,025, independiente del LCG y de la densidad. La tabla se extendió a **Δ de 26 a 35 t** (v14: C1 = 34,4 t quedaba fuera de la tabla anterior, que llegaba a 34 t). El KGv de la condición debe quedar **0,10 m por debajo** del límite seguro (resguardo).
FIG|entregables/C1/informe/figuras/kg_limite.png|14.5|KG límite seguro y KG virtual operativo máximo en función del desplazamiento (Δ 26–35 t de uso; 24 y 36 t informativos). La zona celeste es la permitida; el resguardo operativo es 0,10 m.

TABLA#kglim|KG límite seguro, KGv máximo operativo y GMc mínimo según el LCG (cumplir una de las dos condiciones: KGv ≤ KGv máx, o GMc ≥ 2,30 m)
| Δ [t] | KG límite anterior (LCG = LCB) [m] | KG límite seguro [m] | KGv máx operativo = límite − 0,10 [m] | GMc mín. LCG 8,0 | LCG 8,2 | LCG 8,4 | LCG 8,6 | LCG 8,8 |
|---|---|---|---|---|---|---|---|---|
| 24 (inf.) | 2,416 | 2,403 | **2,303** | – | – | – | – | – |
| 26 | 2,462 | 2,447 | **2,347** | 2,210 | 2,101 | 1,995 | 1,892 | 1,790 |
| 27 | 2,483 | 2,467 | **2,367** | 2,230 | 2,117 | 2,007 | 1,901 | 1,796 |
| 28 | 2,503 | 2,486 | **2,386** | 2,247 | 2,130 | 2,017 | 1,908 | 1,804 |
| 29 | 2,521 | 2,503 | **2,403** | 2,261 | 2,140 | 2,025 | 1,913 | 1,807 |
| 30 | 2,539 | 2,519 | **2,419** | 2,272 | 2,149 | 2,030 | 1,917 | 1,808 |
| 31 | 2,556 | 2,535 | **2,435** | 2,280 | 2,154 | 2,034 | 1,918 | 1,808 |
| 32 | 2,572 | 2,550 | **2,450** | 2,285 | 2,158 | 2,036 | 1,919 | 1,807 |
| 33 | 2,587 | 2,563 | **2,463** | 2,288 | 2,159 | 2,036 | 1,918 | 1,805 |
| 34 | 2,600 | 2,576 | **2,476** | 2,288 | 2,158 | 2,034 | 1,915 | 1,801 |
| 35 | 2,613 | 2,588 | **2,488** | 2,288 | 2,155 | 2,031 | 1,911 | 1,797 |
| 36 (inf.) | 2,625 | 2,600 | **2,500** | – | – | – | – | – |

NOTA|Rango de uso de la regla: Δ de 26 a 35 t y LCG de 8,0 a 8,8 m (24 y 36 t son informativos; más allá de 36 t el KMt baja porque el pantoque se sumerge). KGv máx = KG límite seguro − 0,10 m. Las columnas de GMc mínimo son KMt (tabla 9.2) − KGv máx para cada LCG de la planilla: la regla (a) GMc ≥ 2,30 m es la más exigente de todas (cubre cualquier LCG del rango y agua dulce); si el LCG de la planilla es más a popa, el GMc mínimo de esta tabla es menor y también es válido. Valores de 40 a 69 t, solo informativos, están en `modelo/datos/kg_critico.csv`.
**Margen:** el KG virtual operativo máximo de las condiciones operativas es 1,826 m (H1-C5); el KGv máximo operativo a 29 t es 2,403 m: el KG puede subir ≈ 0,61 m (≈ 30 %) antes de incumplir la regla (margen mínimo 0,607 m entre las condiciones operativas; con la regla de GMc ≥ 2,30 m, margen de 0,18 m en C7 y de 0,21 m en C5). Con una incertidumbre del peso en rosca de +0,20 m en KG (banda de C0) se mantiene GM ≥ 2,2 m. Las condiciones del cuadernillo cumplen las dos condiciones: GMc de 2,432 m (E3-C5, no operativa) a 2,927 m (C3), todas ≥ 2,30 m.

# 9. Curvas hidrostáticas y tablas de valores (consigna 6k)
## 9.1 Hidrostáticas a asiento 0
FIG|entregables/C1/informe/figuras/hidrostaticas.png|15.0|Curvas hidrostáticas del casco moldeado a asiento 0 (programa propio).

TABLA#hidro|Tabla de hidrostáticas, asiento 0, agua de mar (ρ = 1,025 t/m³)
| T [m] | Δ [t] | Δ con forro y ap. [t] [EST] | LCB [m] | KB [m] | Awp [m²] | LCF [m] | KMt [m] | KML [m] | TPC [t/cm] | MTC [t·m/cm] |
|---|---|---|---|---|---|---|---|---|---|---|
| 0,50 | 7,01 | 7,24 | 9,161 | 0,360 | 33,89 | 8,599 | 2,359 | 92,7 | 0,347 | 0,332 |
| 0,55 | 8,85 | 9,10 | 9,046 | 0,395 | 37,91 | 8,618 | 2,642 | 82,7 | 0,389 | 0,374 |
| 0,60 | 10,90 | 11,18 | 8,966 | 0,429 | 42,05 | 8,623 | 2,934 | 75,2 | 0,431 | 0,418 |
| 0,65 | 13,17 | 13,48 | 8,906 | 0,462 | 46,40 | 8,601 | 3,232 | 69,7 | 0,476 | 0,467 |
| 0,70 | 15,66 | 16,01 | 8,853 | 0,496 | 51,13 | 8,536 | 3,532 | 66,1 | 0,524 | 0,527 |
| 0,75 | 18,42 | 18,81 | 8,792 | 0,531 | 56,64 | 8,334 | 3,807 | 65,5 | 0,581 | 0,613 |
| 0,80 | 21,47 | 21,91 | 8,707 | 0,565 | 61,87 | 8,121 | 4,015 | 63,9 | 0,634 | 0,698 |
| 0,85 | 24,74 | 25,23 | 8,624 | 0,600 | 65,71 | 8,043 | 4,184 | 59,6 | 0,674 | 0,749 |
| 0,90 | 28,21 | 28,74 | 8,547 | 0,634 | 69,36 | 7,958 | 4,327 | 56,1 | 0,711 | 0,802 |
| 0,95 | 31,85 | 32,44 | 8,476 | 0,667 | 72,68 | 7,886 | 4,438 | 52,9 | 0,745 | 0,852 |
| 1,00 | 35,65 | 36,30 | 8,409 | 0,700 | 75,73 | 7,820 | 4,518 | 50,0 | 0,776 | 0,902 |
| 1,05 | 39,60 | 40,30 | 8,348 | 0,732 | 78,30 | 7,768 | 4,524 | 47,6 | 0,803 | 0,951 |
| 1,10 | 43,65 | 44,41 | 8,295 | 0,764 | 79,42 | 7,809 | 4,309 | 44,5 | 0,814 | 0,979 |
| 1,15 | 47,74 | 48,56 | 8,256 | 0,795 | 80,36 | 7,865 | 4,106 | 41,7 | 0,824 | 1,001 |
| 1,20 | 51,88 | 52,77 | 8,227 | 0,825 | 81,29 | 7,918 | 3,938 | 39,3 | 0,833 | 1,024 |
| 1,25 | 56,08 | 57,02 | 8,206 | 0,855 | 82,30 | 7,962 | 3,802 | 37,3 | 0,844 | 1,049 |
| 1,30 | 60,32 | 61,32 | 8,190 | 0,885 | 83,22 | 8,012 | 3,684 | 35,5 | 0,853 | 1,070 |

NOTA|Para agua dulce (ρ = 1,000), el mismo volumen pesa 0,9756 Δ (sección 3.4). El KMt máximo (4,52 m en la tabla de arriba) ocurre cerca de T = 1,05 m, cuando el pantoque se sumerge. La tabla completa con asientos de −0,5° a +0,5° está en `modelo/datos/hidrostaticas_motor.csv`. **Las hidrostáticas incluyen el vacío de los túneles** (0,429 m³); para T < 0,77 m el cielo del túnel asoma de la flotación y las filas de T = 0,80 m y menores son aproximadas (fuera del rango de servicio). Las posiciones LCB y LCF se miden desde Ppp.
## 9.2 Calados con libre trimado en función de Δ y LCG
Esta es la tabla que se usa en la planilla (sección 6.2): dado el desplazamiento y la posición longitudinal del centro de gravedad, da el calado medio, los calados en las perpendiculares, el asiento y el KMt, ya con el libre trimado.
TABLA#calados|Calados, asiento y KMt con libre trimado (Δ y LCG)
| Δ [t] | LCG [m] | T medio [m] | Tpp [m] | Tpr [m] | Asiento [cm] (+ popa) | KMt [m] |
|---|---|---|---|---|---|---|
| 26 | 8,0 | 0,849 | 0,950 | 0,748 | +20,1 | 4,558 |
| 26 | 8,2 | 0,856 | 0,923 | 0,789 | +13,4 | 4,448 |
| 26 | 8,4 | 0,862 | 0,895 | 0,829 | +6,6 | 4,342 |
| 26 | 8,6 | 0,869 | 0,868 | 0,869 | -0,2 | 4,240 |
| 26 | 8,8 | 0,874 | 0,840 | 0,909 | -6,9 | 4,138 |
| 27 | 8,0 | 0,864 | 0,962 | 0,765 | +19,8 | 4,597 |
| 27 | 8,2 | 0,871 | 0,935 | 0,806 | +12,8 | 4,484 |
| 27 | 8,4 | 0,877 | 0,907 | 0,848 | +6,0 | 4,374 |
| 27 | 8,6 | 0,884 | 0,879 | 0,888 | -0,9 | 4,268 |
| 27 | 8,8 | 0,890 | 0,851 | 0,929 | -7,8 | 4,164 |
| 28 | 8,0 | 0,878 | 0,975 | 0,781 | +19,4 | 4,633 |
| 28 | 8,2 | 0,885 | 0,947 | 0,824 | +12,3 | 4,515 |
| 28 | 8,4 | 0,892 | 0,919 | 0,866 | +5,3 | 4,402 |
| 28 | 8,6 | 0,899 | 0,890 | 0,907 | -1,7 | 4,294 |
| 28 | 8,8 | 0,905 | 0,861 | 0,948 | -8,7 | 4,189 |
| 29 | 8,0 | 0,892 | 0,987 | 0,797 | +19,0 | 4,664 |
| 29 | 8,2 | 0,900 | 0,959 | 0,841 | +11,8 | 4,543 |
| 29 | 8,4 | 0,907 | 0,930 | 0,883 | +4,7 | 4,427 |
| 29 | 8,6 | 0,913 | 0,901 | 0,926 | -2,5 | 4,316 |
| 29 | 8,8 | 0,920 | 0,872 | 0,968 | -9,6 | 4,209 |
| 30 | 8,0 | 0,906 | 0,999 | 0,813 | +18,6 | 4,691 |
| 30 | 8,2 | 0,914 | 0,970 | 0,857 | +11,3 | 4,568 |
| 30 | 8,4 | 0,921 | 0,941 | 0,901 | +4,0 | 4,449 |
| 30 | 8,6 | 0,928 | 0,912 | 0,944 | -3,2 | 4,336 |
| 30 | 8,8 | 0,934 | 0,882 | 0,987 | -10,5 | 4,227 |
| 31 | 8,0 | 0,920 | 1,011 | 0,829 | +18,2 | 4,715 |
| 31 | 8,2 | 0,928 | 0,982 | 0,874 | +10,8 | 4,589 |
| 31 | 8,4 | 0,935 | 0,952 | 0,918 | +3,4 | 4,469 |
| 31 | 8,6 | 0,942 | 0,922 | 0,962 | -4,0 | 4,353 |
| 31 | 8,8 | 0,949 | 0,892 | 1,006 | -11,4 | 4,243 |
| 32 | 8,0 | 0,934 | 1,023 | 0,845 | +17,8 | 4,735 |
| 32 | 8,2 | 0,942 | 0,993 | 0,891 | +10,2 | 4,607 |
| 32 | 8,4 | 0,949 | 0,963 | 0,936 | +2,7 | 4,485 |
| 32 | 8,6 | 0,957 | 0,933 | 0,980 | -4,8 | 4,368 |
| 32 | 8,8 | 0,963 | 0,902 | 1,024 | -12,2 | 4,256 |
| 33 | 8,0 | 0,948 | 1,034 | 0,861 | +17,4 | 4,751 |
| 33 | 8,2 | 0,956 | 1,004 | 0,907 | +9,7 | 4,622 |
| 33 | 8,4 | 0,963 | 0,974 | 0,953 | +2,1 | 4,499 |
| 33 | 8,6 | 0,971 | 0,943 | 0,998 | -5,5 | 4,381 |
| 33 | 8,8 | 0,978 | 0,912 | 1,043 | -13,1 | 4,268 |
| 34 | 8,0 | 0,961 | 1,046 | 0,876 | +16,9 | 4,764 |
| 34 | 8,2 | 0,969 | 1,015 | 0,923 | +9,2 | 4,635 |
| 34 | 8,4 | 0,977 | 0,984 | 0,970 | +1,4 | 4,510 |
| 34 | 8,6 | 0,985 | 0,953 | 1,016 | -6,3 | 4,391 |
| 34 | 8,8 | 0,992 | 0,922 | 1,062 | -14,0 | 4,278 |
| 35 | 8,0 | 0,974 | 1,057 | 0,892 | +16,5 | 4,776 |
| 35 | 8,2 | 0,983 | 1,026 | 0,940 | +8,6 | 4,644 |
| 35 | 8,4 | 0,991 | 0,995 | 0,987 | +0,8 | 4,519 |
| 35 | 8,6 | 0,998 | 0,963 | 1,034 | -7,0 | 4,400 |
| 35 | 8,8 | 1,006 | 0,931 | 1,080 | -14,9 | 4,285 |


# 10. Curvas cruzadas (consigna 6l)
Las curvas cruzadas dan **KN** (el brazo de la fuerza de flotación respecto del punto K de la quilla) para cada desplazamiento y ángulo de escora, con libre trimado y LCG igual al LCB adrizado con asiento 0. **GZ = KN − KGv · sen φ − TCG · cos φ.** Para las condiciones de carga de la sección 7 se usó el GZ directo con el LCG exacto de cada condición, no esta tabla: KN a 30° y 40° varía unos 0,05 y 0,06 m (3 %) entre LCG de 8,0 y 9,2 m.
FIG|entregables/C1/informe/figuras/kn_cruzadas.png|14.5|Curvas cruzadas KN(φ) para desplazamientos de 24 a 69 t.

TABLA#kn|Curvas cruzadas KN [m]: desplazamiento y ángulo de escora
| Δ [t] | LCG [m] | 5° | 10° | 15° | 20° | 25° | 30° | 40° | 50° | 60° | 70° | 80° | 90° |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24 | 8,642 | 0,358 | 0,674 | 0,950 | 1,201 | 1,435 | 1,661 | 2,093 | 2,354 | 2,401 | 2,307 | 2,109 | 1,831 |
| 26 | 8,595 | 0,366 | 0,679 | 0,951 | 1,199 | 1,431 | 1,656 | 2,085 | 2,337 | 2,383 | 2,289 | 2,094 | 1,820 |
| 28 | 8,552 | 0,371 | 0,682 | 0,951 | 1,197 | 1,427 | 1,651 | 2,077 | 2,319 | 2,365 | 2,272 | 2,079 | 1,809 |
| 30 | 8,511 | 0,373 | 0,684 | 0,951 | 1,195 | 1,425 | 1,648 | 2,068 | 2,301 | 2,346 | 2,255 | 2,065 | 1,799 |
| 32 | 8,473 | 0,373 | 0,685 | 0,951 | 1,194 | 1,422 | 1,645 | 2,058 | 2,283 | 2,327 | 2,238 | 2,052 | 1,790 |
| 34 | 8,437 | 0,373 | 0,685 | 0,950 | 1,192 | 1,420 | 1,643 | 2,047 | 2,264 | 2,308 | 2,221 | 2,038 | 1,780 |
| 36 | 8,403 | 0,371 | 0,683 | 0,949 | 1,190 | 1,419 | 1,642 | 2,035 | 2,245 | 2,289 | 2,205 | 2,026 | 1,772 |
| 40 | 8,342 | 0,366 | 0,678 | 0,946 | 1,188 | 1,416 | 1,640 | 2,011 | 2,207 | 2,252 | 2,172 | 2,001 | 1,756 |
| 45 | 8,281 | 0,357 | 0,668 | 0,941 | 1,184 | 1,414 | 1,639 | 1,979 | 2,158 | 2,205 | 2,133 | 1,971 | 1,737 |
| 50 | 8,239 | 0,346 | 0,657 | 0,933 | 1,181 | 1,413 | 1,634 | 1,946 | 2,110 | 2,157 | 2,095 | 1,943 | 1,720 |
| 55 | 8,211 | 0,334 | 0,645 | 0,924 | 1,177 | 1,412 | 1,625 | 1,914 | 2,063 | 2,108 | 2,057 | 1,916 | 1,706 |
| 60 | 8,191 | 0,323 | 0,633 | 0,914 | 1,172 | 1,411 | 1,612 | 1,881 | 2,020 | 2,063 | 2,018 | 1,890 | 1,691 |
| 69 | 8,174 | 0,306 | 0,612 | 0,897 | 1,162 | 1,399 | 1,581 | 1,822 | 1,949 | 1,987 | 1,952 | 1,843 | 1,666 |

NOTA|Ejemplo: con Δ = 30 t (LCG 8,511 m), KN a 30° = 1,648 m y a 40° = 2,068 m (a 90° la escora supera el ángulo de cubierta: valores solo para integrar). La tabla completa a 2,5° está en `modelo/datos/kn_cruzadas.csv`.

# 11. Informe de la prueba de inclinación (virtual) (consigna 6m) (para la cátedra)
**Esta prueba es virtual.** No hay buque construido: se reproducen los pasos de la Ordenanza 2/16 (que se leyó completa) tomando como “buque real” la condición en rosca de C0 v14 (28,609 t; LCG 8,580 m; KG 1,765 m), simulando las lecturas de los péndulos con el programa propio y recuperando el KG con el procedimiento de una prueba real. Los errores de los instrumentos son supuestos [EST]. La prueba es **obligatoria** para este buque (numeral cúbico ≈ 293–309 m³ > 50 m³ [EST, sin recalcular para v14: el casco exterior no cambia]; 2/16 2.1.1); la excepción de buque gemelo (2.1.2) no aplica a una primera unidad.
## 11.1 Datos generales (modelo de informe, Ord. 2/16)
TABLA#inc1|Información general
| Dato | Valor |
|---|---|
| Nombre / matrícula / tipo | [completar] / lancha de prácticos |
| Lugar y fecha de la prueba | [completar] (prueba virtual) |
| Condiciones de tiempo, mar y viento | calma (se asume cumplida la hidrometeorología, consigna 4a); en la prueba real se registran viento (dirección e intensidad), mar y corriente |
| Peso específico del agua | 1,025 t/m³ (a medir con densímetro en el lugar) |
| Profesional responsable / inspector | [completar] |
| Dimensiones | Lt 21,00 m; Lpp 19,50 m; B 6,00 m; D 2,45 m; asiento de proyecto +0,099 m (por popa, plena carga) |

## 11.2 Condición de la prueba
La condición de prueba es la rosca más los ítems siguientes. Todos los tanques están vacíos y las sentinas secas (se supone toda la rosca instalada; faltantes = 0). La rosca de C0 incluye el margen de 15 % como si fuera un peso real: en una prueba real el peso medido lo reemplaza.
TABLA#inc2|Condición de la prueba: pesos y centros (peso de prueba en posición inicial)
| Ítem | Peso [t] | x [m] | y [m] | z [m] |
|---|---|---|---|---|
| Rosca (buque en prueba) | 28,609 | 8,580 | 0,000 | 1,765 |
| 3 tripulantes sentados en butacas | 0,255 | 11,16 | −1,15 a +1,18 | 3,75 |
| 3 técnicos de pie en cabina, fuera del hueco ESC_SM | 0,255 | 8,60 / 9,80 / 11,00 | +0,6 / −0,6 / 0 | 3,85 |
| Instrumentos, plomadas, tubo en U | 0,050 | 9,50 | 0,00 | 3,00 |
| 4 pesos de prueba de 0,687 t (certificados) | 2,748 | 3,00 (w1, w3) / 14,30 (w2, w4) | ver 11.4 | 2,79 / 2,92 |
| **Condición de prueba** | **31,917** | **8,618** | **−0,002** | **1,893** |

TABLA#inc3|Hidrostática de la condición de prueba
| Parámetro | Valor |
|---|---|
| Δ / calado medio | 31,917 t / 0,956 m (a Lw/2) |
| Asiento | −5,4 cm (por proa) |
| KMt / GM | 4,357 m / 2,464 m |
| Calados que se leerían en las marcas | popa (x 0,0) **0,929 m**; proa (x 16,0) **0,973 m**; Tpp 0,929; Tpr 0,983 m |
| Pesos sobrantes a retirar (sin pesos de prueba) | 0,560 t = 1,96 % de la rosca; pesos de prueba 2,748 t = 8,6 % de Δ |

## 11.3 Péndulos
TABLA#pend|Péndulos (Ord. 2/16: 3 recomendados, mínimo 2; deflexión de 15 cm o más a cada lado)
| Péndulo | Largo [m] | Ubicación | Observación |
|---|---|---|---|
| P1 | 4,60 | cabina (a definir con el arreglo) | verificar la altura libre entre piso de cabina y techo: **pendiente** |
| P2 | 3,90 | cabina (a definir) | ídem |
| P3 | 3,00 | cabina; mínimo recomendado de la 2/16 | deflexión de 16 cm a 3,1° |
| Tubo en U | 2,80 | control | no cuenta como péndulo |

El largo mínimo para 15 cm a 3,1° de escora es de 2,79 m. Con solo 2 péndulos de 2,45 m o más la prueba es válida; con 3 de 3 m o más, mejor. Los técnicos se ubican fuera del hueco de la escalera ESC_SM (|y| < 0,35 m, x 6,5–9,0 m) para dejar pasar los péndulos.
## 11.4 Pesos de prueba y secuencia de los 8 movimientos
La secuencia de la 2/16 (figura A1-4.3.2-1) lleva los momentos escorantes a las fracciones 0, 1/3, 1, 2/3, 0, 2/3, 1, 1/3, 0 del máximo a una y otra banda. Con 4 pesos de 0,687 t (w1 y w3 en x = 3,00 m, a popa; w2 y w4 en x = 14,30 m, a proa; posiciones iniciales y = −1,0, −2,0, +2,0, +1,0 m, suma 0) los movimientos son: (1) w1 de −1 a +1 m; (2) w2 de −2 a +2; (3) w1 de +1 a −1; (4) w2 de +2 a −2; (5) w3 de +2 a −2; (6) w4 de +1 a −1; (7) w3 de −2 a +2; (8) w4 de −1 a +1. Los pesos quedan a 2,0 m o menos de la crujía (la cubierta tiene 2,95–3,0 m de ancho útil). Momento máximo: 0,687 × 6 = 4,12 t·m.
TABLA#elong|Elongaciones esperadas de los péndulos en los 9 estados (0 a 8) [cm]
| Estado (movimiento) | Σ y [m] | Escora φ [°] | P1 (4,6 m) | P2 (3,9 m) | P3 (3,0 m) | Tubo U (2,8 m) |
|---|---|---|---|---|---|---|
| 0 inicial | 0,0 | -0,04 | -0,3 | -0,3 | -0,2 | -0,2 |
| 1 w1 (popa) -1.0->+1.0 | 2,0 | 0,96 | 7,7 | 6,5 | 5,0 | 4,7 |
| 2 w2 (proa) -2.0->+2.0 | 6,0 | 3,00 | 24,1 | 20,4 | 15,7 | 14,7 |
| 3 w1 (popa) +1.0->-1.0 | 4,0 | 1,97 | 15,8 | 13,4 | 10,3 | 9,6 |
| 4 w2 (proa) +2.0->-2.0 | 0,0 | -0,04 | -0,3 | -0,3 | -0,2 | -0,2 |
| 5 w3 (popa) +2.0->-2.0 | -4,0 | -2,05 | -16,5 | -14,0 | -10,7 | -10,0 |
| 6 w4 (proa) +1.0->-1.0 | -6,0 | -3,08 | -24,8 | -21,0 | -16,2 | -15,1 |
| 7 w3 (popa) -2.0->+2.0 | -2,0 | -1,04 | -8,4 | -7,1 | -5,5 | -5,1 |
| 8 w4 (proa) -1.0->+1.0 | 0,0 | -0,04 | -0,3 | -0,3 | -0,2 | -0,2 |

FIG|entregables/C1/informe/figuras/inclinacion_recta.png|11.5|Momento escorante vs tan φ: la recta del procedimiento de la 2/16 (R² = 0,999976, n = 9, φ de 0 a 3,1°; no es una regresión de diseño). Desvío máximo 0,41 % ≪ ±4 %.

**Chequeo contra la Ord. 2/16:** escora inicial −0,04° (≤ 0,5°, cumple); escora de 0,96–1,04° (1/3) a 3,00–3,08° (máximo) por banda, dentro de 1–4° (cumple); deflexión ≥ 15 cm en los tres péndulos (mínimo 16,2 cm en P3); 8 movimientos con la secuencia normalizada; recta dentro de ±4 % (desvío máximo 0,41 %); pesos y personas se restan para llegar a la rosca. La IACS Rec. 31 solo se usó como referencia (GM de prueba 2,46 m ≥ 0,20 m; asiento 5,4 cm).
## 11.5 Cálculo del KG y de la rosca
EQ|11.1|GM = W · y · cos φ / (Δ · tan φ) ,   KG = KM − GM
La fórmula lineal de la prueba (tan φ = M / (Δ·GM)) **sobrestima el KG en 24,1 mm** porque el KM crece con la escora (efecto de la escora finita; con costados verticales sería solo 5,4 mm). **Debe corregirse en el informe real**: restar 24,1 mm (usando el KN de Maxsurf o del programa propio) o calcular KG = (KN(φ) − TCG · cos φ) / sen φ para cada estado. Resultado de la inversión de la prueba virtual:
TABLA#inc5|Resultado de la prueba virtual y comparación con C0
| Magnitud | Prueba virtual | C0 v14 (estimado) | Diferencia |
|---|---|---|---|
| Δ en rosca | 28,609 t | 28,609 t | 0 |
| LCG en rosca | 8,580 m | 8,580 m | 0 |
| KG de prueba (sin corrección de escora finita) | 1,917 m (verdadero 1,893) | – | +24,1 mm |
| KG en rosca, sin corregir | 1,792 m | 1,765 m | +26,9 mm |
| **KG en rosca, corregido** | **1,767 m** | 1,765 m | **+2,8 mm** |

**Precisión (Monte Carlo, N = 20 000, semilla 20261206; errores de instrumentos [EST], sin ficha):** σ(GM) = 0,018 m (0,72 %); σ(KG de rosca) = 0,025 m (IC95 ±0,049 m; 1,4 %); σ(LCG de rosca) = 0,013 m (±0,025 m); σ(Δ de rosca) = 0,190 t (±0,37 t; 0,67 %). Dominan el Δ leído de los calados y la sustracción de los pesos de prueba (2,75 t con z de 2,8–2,9 m), no los péndulos. **La prueba, así diseñada, recupera KG y LCG de rosca con ±5 cm y ±3 cm (IC95), bien dentro del margen de C0 (+0,20 m en KG).** En una prueba real el resultado reemplaza al de C0 y las condiciones del cuadernillo se recalculan.
**Pendientes:** el modelo de informe completo (firmas de la Prefectura, hojas de péndulos, francobordos medidos) **[NV]**, la altura libre para colgar los péndulos de 4,6 y 3,9 m, y el estado de los tanques si no se pudiera vaciar el combustible (cambia la superficie libre).

# 12. Estabilidad con avería y compartimentado (HSC 2.6 y 2.15; verificación voluntaria) (para la cátedra)
**¿Se exige?** Por el texto leído del HSC Code, la avería **no es obligatoria** para esta lancha: el Código se aplica a viajes internacionales y a naves de carga de 500 GT o más (esta lancha tiene unos 44–55 GT [NV: fórmula del Convenio de Arqueo]); además tiene 11 personas (≤ 12 pasajeros). Es exigible solo si la Prefectura o la Ord. 1/16 3.5.1 equiparan la lancha a una nave HSC **[NV]**. Por prudencia y a pedido de la cátedra se **verifica de forma voluntaria** y los resultados se rotulan “cumple (voluntario)”.
**Hipótesis (HSC 2.6.7 a 2.6.10).** Con ∇ = 33,565 m³ (∇^{1/3} = 3,226 m): avería lateral de longitud 2,419 m, penetración 0,645 m y altura total, en cualquier punto del perímetro; proa y popa según 2.6.8; fondo con desgarro de 10,73 m desde proa o 3,85 m en cualquier lugar, penetración 0,129 m y ancho 0,323 m. Permeabilidades (2.6.2): máquinas 0,85; alojamiento 0,95; provisiones 0,60; espacio perdido 0,95; tanques 0,95 por (1 − llenado). Mamparos estancos BH1 a BH5 (x = 2,0; 5,5; 10,0; 14,0; 18,0 m): seis compartimentos E1 a E6. Los túneles de hélice no se inundan en el cálculo de permeables (se restan del volumen de E1 y E2); un compartimento tocado se inunda entero (conservador); un mamparo dentro de la extensión se considera dañado. **12 grupos posibles de compartimentos inundados** (E1, E1+E2, E2, E2+E3, E3, E3+E4, E4, E4+E5, E5, E5+E6, E6 y E4+E5+E6 por la avería de fondo).
TABLA#averia|Resultados de la avería: valores extremos de los 36 casos de servicio (C1, C5, C7 × 12 grupos) y del calado de 1,10 m
| Magnitud | Exigido | C1, C5, C7 (36 casos) | T = 1,10 m (12 casos) |
|---|---|---|---|
| Inclinación total máxima (escora + asiento), HSC 2.15 | ≤ 15° (20° transitorio) | 4,6° | 5,1° |
| Gama de estabilidad residual (Anexo 8 sec. 2) | ≥ 15° desde el equilibrio | 42,0° (mínimo) | 31,7° |
| Área bajo GZ residual | ≥ 0,015 m·rad | 0,152 m·rad (mín.) | 0,160 |
| GZ residual máximo | ≥ M/Δ + 0,04 m: 0,110–0,123 m | 0,665 m (mín.) | 0,592 m |
| Francobordo positivo en el borde (2.6.12.3) | > 0 | 0,77 m (mín.) | 0,49 m |
| Escora de equilibrio máxima | – | 0,19° | – |

**Todos los casos cumplen (2.15 y Anexo 8 sec. 2).** Las escoras son casi nulas porque los compartimentos se inundan completos y simétricos (la escora es solo la del TCG). El peor caso es C5 con E4+E5+E6 (asiento 4,6° por proa) y C1 con E1+E2 (3,9° por popa, gama 42,0°, limitada por la inundación progresiva por la abertura más baja de la popa). **A T = 1,10 m (Δ ≈ 44 t) también cumple**: el compartimentado no limita el calado de francobordo.
**Hs post-avería (HSC 2.6.12.1: la flotación final debe quedar a 50 % de Hs por debajo de cualquier abertura por la que pueda entrar agua).** Con Hs = 4 m (Ord. 4-17 4.3.2; 50 % = 2,0 m) **no cumple, y no puede cumplir**: con la cubierta a 2,45–2,55 m y la lancha intacta a 0,97 m de calado, el franco libre ya es de 1,5 m, menor que 2,0 m. La regla del HSC está pensada para el Hs de la limitación operativa de la nave. Se calcula entonces el **Hs máximo admisible después de la avería**, igual a dos veces el margen mínimo flotación–abertura:
TABLA#hs|Hs admisible después de la avería (limitación operativa; F62 como referencia)
| Cálculo | Hs admisible | Hipótesis |
|---|---|---|
| Peor caso, aberturas no estancas y a la intemperie (C5 + E4+E5+E6; abertura que manda: ESC_PP, z 2,686 m) | 1,68 m | margen mínimo flotación–abertura 0,84 m; Hs = 2 × margen |
| Peor caso incluyendo escotillas estancas (misma condición) | 1,61 m | margen 0,803 m (c1_hs_postaveria, A4-182) |
| **Valor declarado en este cuadernillo** | **1,5 m** | redondeo hacia abajo de 1,61 m; limitación operativa, no requisito de diseño |

**Decisión sobre el valor declarado (A4-182, ratificada por A3-198).** En v13 se declaraba 1,4 m (rango 1,4–1,7 m, con un desacuerdo abierto entre dos cálculos); con v14 hay un único cálculo (el de A4, que A3 reproduce con una diferencia de 0,07 m en el margen, del lado seguro para A4) y se declara **Hs ≤ 1,5 m**: redondeo hacia abajo del menor valor calculado (1,61 m). Como referencia de la mar de la zona, la carta H-5099 aportada por Ana (F62; lectura visual de imagen, fuente, período y percentil **[NV]**) da bandas de Hs de 1,0–1,5 m en el Río de la Plata y ≈ 1,0–1,25 m frente a Bahía Blanca: **referencia / orden de magnitud**, sin percentil ni período. Quiere decir que la lancha averiada puede volver a puerto con las olas corrientes de la zona, pero sin holgura estadística: con Hs mayor se aplica el criterio del Capitán. La instrucción es **Hs ≤ 1,5 m y vuelta a puerto a velocidad reducida** después de una avería. **Palanca (no aplicada, decide Ana):** para Hs = 2,0 m habría que subir la cota inferior de ESC_PP 0,20 m, ESC_CAD 0,18 m, ESCOBEN_CADENA 0,16 m y ESC_EMERG 0,14 m (cálculo de A4; el de A3 da 0,13 / 0,09 / 0,07 / 0,08 m).
**Qué falta [NV]:** (1) etapas intermedias de inundación (Anexo 8 2.2: GZ máx ≥ 0,05 m y gama ≥ 7°) requieren tiempos y aberturas de comunicación: se evaluará en C2/C3 o en Maxsurf; (2) la altura de la zona vulnerable del fondo (figura HSC 2.6.8.1) no está en el texto, por lo que se tomó toda la altura (conservador); (3) la salida de gases (z ≥ 2,55 m con cuello de ganso) es propuesta y su masa (0,20–0,30 t [EST]) no está en la rosca de C0: queda dentro del margen del 15 %; (4) el cálculo de avería no se validó contra otro programa distinto; hubo una validación cruzada con un segundo cálculo propio de A3 (margen de aberturas 0,873 m contra 0,803 m de A4 en el peor caso; se adopta el de A4); (5) los 2 × 13 casos de avería de v14 los corre el motor de A4; la verificación independiente de A7 está pendiente (A4-184); (6) la corrida del calado de 1,10 m usa Δ = 44,09 t de la versión anterior (A4-183, pendiente menor).

# 13. Supuestos, datos no verificados y pendientes de la alumna
## 13.1 Qué falta para cerrar el cuadernillo
TABLA#pend13|Pendientes de la alumna / cátedra / Prefectura
| Nº | Pendiente | Efecto si cambia |
|---|---|---|
| 1 | **Texto completo de la Ordenanza 29/71** (arts. 2 y 8, definición de E, IRAM 4503): tamaño, color y ubicación definitiva de las marcas de calado y del nombre | solo el marcado; no cambia ninguna cifra de estabilidad |
| 2 | **Aprobación de la Prefectura del criterio alternativo de estabilidad** (Ord. 1/16 Ag. 2 1.2.2, eslora < 24 m): K1–K9 como están rotulados (K6 es del IS Code, K8 y K9 son propios) | si exigiera el IS 2.3 con tablas, está fuera de rango de validez |
| 3 | **Aprobación del apartamiento de la marca de francobordo** (HSC 2.9.2.1 y 5/03 4.4.2): marca única en x = 10,36 m; calado de asignación 0,970 m | posición del disco |
| 4 | Condiciones de carga mínimas de la Ord. 1/16 Ag. 1 3.4.1 (texto original) y 1/16 3.3.3 (pasaje, aglomeración) | podría pedir una condición adicional |
| 5 | ¿Se exige la avería (HSC 2.6/2.15; 1/16 3.5.1)? Hs post-avería declarado 1,5 m (confirmar con la cátedra; percentil y período de la carta H-5099 [NV]) | instrucción 4.5 |
| 6 | Datos de identificación del buque, armador, astillero, año, señal distintiva, clase | carátula |
| 7 | Prueba de inclinación **real** con el peso en rosca medido; recalcular las 18 condiciones. Masas reales del D16 MH + ZF 2050 A (pesos secos [NV]) y de túnel/hélices ([EST ±30 %]) | toda la sección 7 |
| 8 | Corrida final en Maxsurf Stability con los offsets del modelo (`entregables/C1/modelo/`) | contrastar ±1 % en hidrostáticas, ±0,01 m en GZ |
| 9 | Climatología de Bahía Blanca (engelamiento) y definición de Beaufort 6 para el viento | solo textos |
| 11 | Revalidación de la línea FB/“D” con T = 0,974 m y verificación independiente (A7) de las averías y de los valores canónicos de v14 | z de la marca de francobordo (0,970 m) |
| 10 | Ficha de los motores (calor radiado, aire de combustión) para dimensionar las tomas de aire de la sala de máquinas y el silenciador/escape | pesos menores (≈ 0,2 t, absorbidos por el margen de 15 %) |

## 13.2 Lista de supuestos [EST] y datos [NV]
- **Personas:** 95 kg por práctico con equipo y 85 kg por tripulante [EST]; sentados con el centro de gravedad a 0,80 m sobre el piso de cabina; de pie en cubierta a 0,90 m [EST].
- **Peso en rosca y su centro** (28,609 t; KG 1,765 m): estimado de C0 v14, con margen del 15 %; los pesos de casco (12,5 t en C0; el casco estructural calculado en C3 da menos, A4-186: no se modificó el peso de C0), espesores y varios ítems son [NV]. Motor D16 MH + ZF 2050 A (4,06 t) con pesos secos [NV]; túnel (0,161 t) y hélices (0,040 t) [EST ±30 %]. Sensibilidad (C5): KG +0,05 / +0,10 / +0,20 m da GM 2,456 / 2,406 / 2,306 m (aún ≥ 2,30 m).
- **K9 (5°)** es un criterio propio. **K8 (40°)** es un margen propio. **K6** es del IS Code y no del HSC.
- **Balance φ1 = 15°** (HSC sin ensayos); **presión de viento 504 Pa**; **área de viento** de 48–50 m².
- **Condiciones reglamentarias** C2, C3, C5, C6: por analogía con buques de pasaje [NV: 1/16 Ag. 1 3.4.1].
- **Hongos** de ventilación con brazola de 0,45 m, tomas de aire de sala de máquinas en la casilla (z 3,55 m), llenado y venteo del combustible en x 3,50 y 4,20 m con z 2,935 y 3,077 m: son cambios de arreglo de C1 respecto del AG de C0 (aplicados en el arreglo de C1).
- **Apéndices** [EST ±50 %]; **forro** 6 mm [EST].
- **Errores de instrumentos** de la prueba de inclinación [EST].
- **Combustible** 0,85 t/m³ [EST].
## 13.3 Trazabilidad de las cifras (para la cátedra)
TABLA#traza|Origen de las cifras del cuadernillo
| Tema | Origen en el repositorio |
|---|---|
| Condiciones de carga e ítems de peso | `calculos/agente4/c1_salida/c1_condiciones_items.csv`, `c1_condiciones_resumen.csv` (decisiones A4-99, A4-108) |
| Hidrostáticas, GZ, KN, KG límite, inundación, criterios | `calculos/agente4/c1_motor/salida/` (A4-102 a A4-104, A4-112, A4-181 y A4-182 para v14); `c1_v14_antes_ahora.md` |
| Francobordo, marcas, aberturas, tanques | `calculos/agente3/salida_c1/` (A3-121 a A3-125, A3-141, A3-142, A3-195, A3-198); fuentes F32, F33, F40 |
| Arreglo v14: túnel, ejes paralelos, motor D16 MH | `equipo/registro_cambios_v14.md`; `calculos/agente3/c0_v14.py`; A3-192 a A3-199; A4-174 a A4-178 |
| Mar de referencia (Hs de la zona) | fuente F62 (carta H-5099 de Ana; lectura visual, [NV]); A4-182 |
| Avería | `calculos/agente4/c1_motor/salida/averia_casos.csv`, `hs_postaveria.txt` (A4-113, A4-182; A3-143, A3-198); fuente F43 |
| Prueba de inclinación | `calculos/agente4/c1_salida/c1_inclinacion.txt` (A4-115; A3-131, A3-148); fuente F41 |
| Verificación independiente | `equipo/verificaciones_agente7.md` (C1-V01 a V40) |
| Regla operativa, agua dulce, GM canónico, centroide del viento | `calculos/agente4/c1_salida/c1_a118*` (A4-118, A4-187; GMc ≥ 2,30 m según A4-187/A3-207): `c1_a118_canonico.csv`, `c1_a118_agua_dulce_K1_K9.csv`, `c1_a118_kglim_rejilla.csv`, `c1_a118_tabla81_nueva.csv`, `c1_a118_tabla_tripulacion.csv` |
| Modelo de cuadernillo | fuente F39 (estructura de cuadernillo de referencia) |

Las citas “A3-xx”, “A4-xx” y “C1-Vxx” son las decisiones y verificaciones del equipo de proyecto, registradas en `equipo/`.

PAGEBREAK
# Anexo A. Planilla en blanco de control de carga
Fotocopie esta hoja y complétela antes de cada salida (sección 6.2). Parta del buque en rosca (28,609 t; x 8,580 m; y 0,000 m; z 1,765 m). Para agua dulce, ver sección 3.4.
TABLA#planilla|Planilla de pesos y centros de gravedad
| Ítem | Peso w [t] | x [m] | y [m] | z [m] | w·x | w·y | w·z | ρ·iT [t·m] |
|---|---|---|---|---|---|---|---|---|
| Buque en rosca | 28,609 | 8,580 | 0,000 | 1,765 | 245,5 | 0,0 | 50,5 | – |
| Ítem 1 |  |  |  |  |  |  |  |  |
| Ítem 2 |  |  |  |  |  |  |  |  |
| Ítem 3 |  |  |  |  |  |  |  |  |
| Ítem 4 |  |  |  |  |  |  |  |  |
| Ítem 5 |  |  |  |  |  |  |  |  |
| Ítem 6 |  |  |  |  |  |  |  |  |
| Ítem 7 |  |  |  |  |  |  |  |  |
| Ítem 8 |  |  |  |  |  |  |  |  |
| Ítem 9 |  |  |  |  |  |  |  |  |
| Ítem 10 |  |  |  |  |  |  |  |  |
| **TOTAL** | Δ = Σw |  |  |  | Σw·x | Σw·y | Σw·z | Σρ·iT |

TABLA#planilla2|Cálculo y verificación
| Paso | Fórmula | Resultado | Límite |
|---|---|---|---|
| LCG | Σ(w·x) / Δ |  | 8,0 a 8,8 m |
| TCG | Σ(w·y) / Δ |  | ≈ 0 (escora ≤ 1°) |
| KG | Σ(w·z) / Δ |  |  |
| KGv | KG + Σ(ρ·iT) / Δ |  | ≤ KGv máx(Δ) [tabla 8.1] |
| Δ | Σw (agua dulce: × 1,025 para entrar a las tablas) |  | 26 a 35 t; ≤ 34,4 t |
| KMt, T, Tpr | tabla 9.2 con Δ y LCG |  |  |
| GMc | KMt − KGv |  | ≥ 2,30 m (o KGv ≤ KGv máx) |
| Escora (°) | 57,3 · TCG / GMc |  | ≤ 1° |
| Francobordo en proa | 3,050 − Tpr [m] |  | ≥ 1,6925 m |
| Decisión | ¿Cumple? SÍ / NO |  | Si NO, no zarpar |
| Fecha / hora / Capitán |  |  |  |


PAGEBREAK
# Anexo B. Tarjeta de bolsillo: límites y reglas
Recorte o fotocopie esta tarjeta. Es un resumen de las secciones 3, 4, 6 y 8; ante cualquier duda vale el cuadernillo.
TABLA#tarjeta1|Límites de servicio
| Concepto | Límite |
|---|---|
| Desplazamiento máximo de servicio | 34,4 t (calado medio 0,974 m; marca de francobordo) |
| Rango de validez de la regla | Δ 26–35 t; LCG 8,0–8,8 m |
| Estabilidad (basta una) | GMc = KMt − KGv ≥ **2,30 m**, o KGv ≤ KGv máx(Δ) de la tabla de abajo |
| Francobordo en proa | ≥ 1 692,5 mm (= 3,050 − Tpr ≥ 1,6925 m); a plena carga 2 126 mm |
| Escora estática | ≤ 1° (corregir pesos o tanques) |
| Combustible | alternar tanques; diferencia entre bandas ≤ 30 % de un tanque (3,3° por cada 100 %) |
| Embarco por el costado | máximo 4 prácticos esperando en una misma banda |
| Cargas en cubierta o techo | máximo 0,5 t sin recalcular (0,1 t en el techo = +0,011 m de KG) |
| Agua dulce | Δ_dulce = 0,9756 Δ_mar; cala ≈ 1,1 cm más; línea “D” 11 mm sobre FB |
| Zarpar | puertas, ventanas, escotillas, llenado y venteo de combustible cerrados |
| Después de una avería | Hs ≤ 1,5 m y vuelta a puerto a velocidad reducida |
| No apto | zonas con engelamiento; velocidad reducida con mar de aleta o de cuarta y en giros cerrados |

TABLA#tarjeta2|KGv máximo operativo según el desplazamiento (y GMc mínimo según el LCG)
| Δ [t] | KGv máx [m] | GMc mín LCG 8,0 | LCG 8,2 | LCG 8,4 | LCG 8,6 | LCG 8,8 |
|---|---|---|---|---|---|---|
| 26 | 2,347 | 2,210 | 2,101 | 1,995 | 1,892 | 1,790 |
| 27 | 2,367 | 2,230 | 2,117 | 2,007 | 1,901 | 1,796 |
| 28 | 2,386 | 2,247 | 2,130 | 2,017 | 1,908 | 1,804 |
| 29 | 2,403 | 2,261 | 2,140 | 2,025 | 1,913 | 1,807 |
| 30 | 2,419 | 2,272 | 2,149 | 2,030 | 1,917 | 1,808 |
| 31 | 2,435 | 2,280 | 2,154 | 2,034 | 1,918 | 1,808 |
| 32 | 2,450 | 2,285 | 2,158 | 2,036 | 1,919 | 1,807 |
| 33 | 2,463 | 2,288 | 2,159 | 2,036 | 1,918 | 1,805 |
| 34 | 2,476 | 2,288 | 2,158 | 2,034 | 1,915 | 1,801 |
| 35 | 2,488 | 2,288 | 2,155 | 2,031 | 1,911 | 1,797 |


PAGEBREAK
# Anexo C. Cambios de la versión anterior (C0 v13) a v14 (histórico)
Este anexo es **histórico**: las cifras “v13” corresponden a la emisión del 2026-12-06 sobre C0 v13 (sin túnel; ejes con apertura hacia afuera, hélices Ø 0,90 m, motor de clase menor) y **no están vigentes**. Se conservan para que la cátedra vea qué cambió y cuánto (fuente: `calculos/agente4/c1_salida/c1_v14_antes_ahora.md`, A4-181 y A4-182). Origen del cambio: decisión de Ana de adoptar ejes paralelos a crujía con túnel parcial en el casco (A4-174 a A4-180, A3-187 a A3-199): el túnel permite hélices de Ø 1,00 m con ε = 7,33° y ψ = 11,32° de inclinación del eje (límite del reductor ZF 10° y ≤ 15° [NV]); el motor D16 MH con reductor ZF 2050 A reemplaza a la clase menor de C0 (+1,10 t).
TABLA#antesahora|Condiciones principales: versión anterior (v13, histórica) → v14 vigente
| Cond. | Δ [t] | LCG [m] | KG [m] | T [m] | Asiento [cm] | KMt [m] | GMc [m] |
|---|---|---|---|---|---|---|---|
| L0 | 27,112 → **28,608** | 8,633 → 8,580 | 1,788 → 1,765 | 0,884 → 0,907 | -5,6 → -1,5 | 4,130 → 4,318 | 2,342 → **2,553** |
| C1 | 32,908 → **34,404** | 8,193 → 8,176 | 1,787 → 1,768 | 0,952 → 0,974 | +7,3 → +9,9 | 4,520 → 4,654 | 2,733 → **2,886** |
| C2 | 32,484 → **33,980** | 8,181 → 8,165 | 1,802 → 1,782 | 0,946 → 0,968 | +8,0 → +10,6 | 4,519 → 4,657 | 2,717 → **2,875** |
| C5 | 29,235 → **30,731** | 8,684 → 8,641 | 1,838 → 1,814 | 0,917 → 0,940 | -8,9 → -5,3 | 4,160 → 4,325 | 2,317 → **2,506** |
| C7 | 27,642 → **29,139** | 8,726 → 8,678 | 1,818 → 1,794 | 0,894 → 0,918 | -9,2 → -5,4 | 4,098 → 4,276 | 2,281 → **2,482** |
| E3-C5 | 29,235 → **30,731** | 8,835 → 8,785 | 1,833 → 1,809 | 0,921 → 0,945 | -14,4 → -10,6 | 4,082 → 4,247 | 2,243 → **2,431** |

TABLA#otros|Otros cambios de v13 (histórica) a v14
| Tema | v13 (histórico, no vigente) | v14 (vigente) |
|---|---|---|
| Regla operativa de GM | GMc ≥ 2,15 m; tablas 8.1 y 9.2 de 26 a 34 t | **GMc ≥ 2,30 m** (agua dulce exige 2,254–2,272 m); tablas a 35 t |
| Δ máximo de servicio / calado | 32,9 t / 0,952 m | 34,4 t / 0,974 m |
| Línea de francobordo (T_LL en x 10,36 m) | 0,950 m (FB asignado 1 511 mm) | 0,970 m (FB asignado 1 490 mm); línea “D” a +11 mm |
| Borde de cubierta / llenado de combustible (C1) | 32,3° / 76,4° | 31,7° / 74,4° |
| Fb en Ppr (C1) | 2 132 mm | 2 126 mm |
| Hs post-avería | declarado 1,4 m (rango 1,4–1,7 m) | declarado 1,5 m (cálculo 1,61–1,68 m) |
| Prueba de inclinación virtual: Δ / GM | 30,420 t / 2,268 m | 31,917 t / 2,464 m |
| KG límite seguro a 34 t | 2,575 m | 2,576 m (K7 rige; a 35 t: 2,588 m) |

# Anexo D. Coherencia con el cierre C4 v3.1 (seguridad del equipo)

Este anexo registra la coherencia con el cierre **C4 v3.1** (`equipo/registro_cambios_v14.md` secciones 7 y 8; A3-216…231 ratificadas con A4-208…223; entrega `entregables/C4/`). La ronda 4 incorporó los textos locales de las Ordenanzas PNA 7/94 (fondeo, amarre y remolque) y 3/18 (salvamento). El peso neto del equipo de seguridad respecto de C0 v14 es **+1 042 kg** (fondeo/amarre +325, salvamento −6, incendio +693, mástil/luces +30), que el margen de 3,73 t absorbe (**28 %**; quedan 2,69 t = **10,8 %** de la rosca sin margen, frente al 15 % del criterio interno: decide la alumna): el desplazamiento de plena carga **no cambia (34,404 t)**. Cambian los centros: LCG 8,176 → **8,226 m** (+5,03 cm), KG 1,768 → **1,798 m** (+3,01 cm), asiento 9,9 → **7,9 cm por popa**, GMc de C1 2,886 → **2,824 m**.

- **Fondeo y amarre (Ord. 7/94):** ancla HHP de 90 kg con **cadena Ø12,5 mm grado 2** de 96,25 m (356 kg; rotura 92 kN), remolque de poliamida Ø24 mm de B.S. ≥ 104 kN y 72 m, 4 estachas Ø20 mm de 72 m, bitón de popa Ø219,1 × 10 mm; molinete Maxwell HWC3500 con certificado o ≥ 2 kW (pendiente).
- **Salvamento (Ord. 3/18):** EPIRB en gabinete lateral de la timonera, escalas de embarco de 3,2 m, balsa lanzable por ambas bandas (portillo y tobogán de estribor: **propuesta, a confirmar por la alumna**; alternativa: 2.ª balsa de +126 kg), BH5 y tapa de ESC_CAD estancos con drenaje de la caja de cadenas con retención; L6/L7 en z 3,75 / 5,75 m; aislación de 75,5 m² (385 kg, sin cambio).

**Alcance:** las tablas de este cuadernillo se calcularon con los pesos de C0 v14 **antes de C4** (motor de C1 sin regenerar por decisión de A4); los valores que siguen son los del mismo motor corrido por A4 con los pesos de C4 v3.1 (`calculos/agente4/c4_salida/c4_k1k9_v3.csv`), variante A, mástil de 1,6 m^{2} a z 7,0 m. Para operar el buque con el equipo de C4 deben usarse estos KG y LCG; las tablas anteriores quedan como v14 base.

TABLA|Condiciones principales con los pesos de C4 v3.1 (A4, `c4_k1k9_v3.txt`)
| Condición | KG [m] | LCG [m] | GMc [m] | T [m] | θ_{f} [°] | K1–K9 |
|---|---|---|---|---|---|---|
| L0 | 1,8009 | 8,6405 | 2,485 | 0,9089 | 84,4 | CUMPLEN |
| C1 | 1,7982 | 8,2259 | 2,824 | 0,9758 | 74,8 | CUMPLEN |
| C2 | 1,8129 | 8,2154 | 2,812 | 0,9697 | 75,2 | CUMPLEN |
| C3 | 1,7686 | 8,1912 | 2,862 | 0,9583 | 76,0 | CUMPLEN |
| C4 | 1,8341 | 8,4706 | 2,611 | 0,9541 | 79,2 | CUMPLEN |
| C5 | 1,8536 | 8,6970 | 2,441 | 0,9417 | 82,2 | CUMPLEN |
| C6 | 1,8055 | 8,6824 | 2,485 | 0,9302 | 83,0 | CUMPLEN |
| C7 | 1,8293 | 8,7374 | 2,416 | 0,9198 | 84,3 | CUMPLEN |
| C8 | 1,8247 | 8,2683 | 2,766 | 0,9702 | 75,8 | CUMPLEN |
| E3-C5 | 1,8488 | 8,8409 | 2,368 | 0,9463 | 83,1 | CUMPLEN |
| I1 | 1,8191 | 8,4508 | 2,646 | 0,9614 | 78,4 | CUMPLEN |
| C1ref | 1,7681 | 8,1756 | 2,886 | 0,9738 | 74,4 | CUMPLEN |
| C5ref | 1,8199 | 8,6407 | 2,506 | 0,9398 | 81,9 | CUMPLEN |

- **K1–K9 cumplen en las 18 condiciones.** Peores márgenes: K1 +2,218 (E3-C5; v14 +2,282); K2 +0,508 (E3-C5); K3 29,0° (C1); K4 +0,167; K5 +0,108; K6 +0,270 (E3-C5); **K7 +0,193 (C7; v14 +0,227)**; K8 +34,8° (C1, θ_{f} 74,8°); K9 +2,90 (I1).
- GMc mínimos: E3-C5 2,368 m, C7 2,416 m, E1-C5 2,433 m, C5 2,441 m (regla ≥ 2,25–2,30 m: cumple). Escora estática en C1: 0,44° a babor (TCG −2,19 cm).
- Mástil: Ø193,7 × 5 mm, tope a z 9,25 m, área expuesta 1,6 m^{2} a z 7,0 m (antes 1,5 m^{2}); calado aéreo 9,25 m sobre la línea base (8,28 m sobre la flotación; abatido 5,8 m).
- Si el margen no absorbiera los +1 042 kg: Δ 35,446 t (+3,03 %), T +1,36 cm, dKG +2,87 cm, dLCG +6,65 cm (informativo).
- **Aberturas de inundación (a A7/A3):** agregar a la lista de C1 la boca de drenaje de la caja de cadenas (válvula de retención, piso de la caja a 0,48 m sobre la flotación de proa; escora de inmersión ≈ 40°; A3-228). El archivo de aberturas de este cuadernillo no se modificó. El tobogán de estribor (+8 kg [EST]) no está incluido en los pesos (A4 lo suma en la v3.2).

# Anexo E. Coherencia con el cierre C5 v3.2 (sistemas auxiliares de máquinas)

Este anexo registra la coherencia con el cierre **C5 v3.2** (sistemas auxiliares de máquinas; `equipo/registro_cambios_v14.md` sección 9d; A4-243…259 y A3-245…258, las últimas en estado «propuesta» hasta la ratificación mutua, con la verificación de A7 C5v3-V01…V28; entrega `entregables/C5/`, cifras de `valores_canonicos_C5.md` v3.2). **Reemplaza al anexo de la v3.1 (y de la v2).** La alumna pidió «la opción más convencional y sin complicaciones»: dos motobombas diésel autónomas BI1 (E1) y BI2 (E5) de 25 m^{3}/h a **400 kPa** en lugar de la electrobomba BA3 con banco de 150 Ah, achique eléctrico de 24 V sin toma de fuerza, colector de incendio sobre cubierta con 2 aisladoras y escape húmedo con silenciador waterlift en E1. El peso neto de C5 respecto de C0 v14 es **+919 kg sin escape y +1 285 kg con escape (tubo 200 + waterlift 166)** [EST ±30 %; banda sobre el bruto **+728…+1 842 kg**, A4-256], que el margen de 3,73 t absorbe (v2: +997 kg; la opción convencional cuesta unos 290 kg más). **Acumulado C4 v3.1 + C5: +2 327 kg = 62 % del margen; quedan 1,40 t = 5,6 % de la rosca, de modo que el criterio interno del 15 % ya no se cumple (lo incumplía desde C4: 10,8 %): decide la alumna.** El desplazamiento de plena carga **no cambia (34,404 t)**. Cambian los centros: LCG 8,176 → **8,091 m** (−8,5 cm), KG 1,768 → **1,795 m** (+2,7 cm), asiento 9,9 → **13,2 cm por popa** (límite 17 cm), TCG **−1,81 cm** (−1,88 con BI2 en y 0,525; el «−2,54» de la v3.1 se retira), GMc de C1 2,886 → **2,913 m (A4) / 2,919 (A7) / 2,914 (A3)**; K1–K9 cumplen en **18 condiciones + 3 de referencia** (162 criterios), sin incumplimientos (mínimo GMc 2,453 m en E3-C5, A7 2,451; K8 +33,8°). Autonomía sin cambio: 11,80 L/MN, **366 MN totales y 305 MN con reserva del 20 %** [REF / orden de magnitud]. **A7 verificó la v3.1** (C5v3-V01…V28): reproduce pesos, centros y K1–K9 (|ΔGMc| ≤ 0,006 m); sus observaciones y las decisiones A4-253…259 se incorporan abajo.

- **Combustible, refrigeración y lubricación:** sin cambios de diseño (139,4 L/h por motor al MCR; 375 kW por motor y 51,5 m^{3}/h de agua de mar; cárter 50 + 8 L y reductor 20 L). **Descargas del espejo: 2 × DN100** (desaparece la DN65 de la BA3), con retención de cierre positivo. Las líneas de cruce F_X_S/F_X_B/F_X_R (combustible) y L_X/L_TS (aceite) pasan por encima del escape a **z 2,26 m**, continuas y sin juntas (A3-253; A4-249).
- **Achique:** colector DN50 con **BA1/BA2 eléctricas de 24 V y 16 m^{3}/h, sin toma de fuerza** (2,26 m/s ≥ 2,0 m/s; 28 A cada una; 28 kg en total); **BA1 + BA2 = 32 m^{3}/h = 66 % de los 48,2 m^{3}/h de una rotura DN100: no la igualan** (A4-253; hay que cerrar la válvula de fondo); aspiración de emergencia a la bomba de mar de cada motor; BA4 con separador de 15 ppm. Lastre: no aplica.
- **Incendio:** **BI1 (E1, x 1,30–2,00, y 0,30–0,75) y BI2 (E5, x 15,00–15,70, y 0,45–0,90)**, motobombas diésel autónomas de 25 m^{3}/h a **400 kPa** (A4-254: la presión necesaria es 358–391 kPa según la rugosidad de la manguera; 380 quedaba −2,9 % bajo el máximo; **los 250 kPa en la lanza son criterio de A4, no de la HSC 7.7.5**; motor de 7–8 kW **pendiente de ficha**: con η 0,45 la reserva es de 8 %, conviene 8 kW), tanque propio de 15 L, batería de 12 V 50 Ah y escape húmedo DN40, 146 kg c/u [EST ±30 %; fichas NV]; ninguna en E3 (HSC 7.7.5.1-.2). Colector DN65 sobre cubierta de BI1 a BI2 **sin subida desde E3**, 2 aisladoras (x 7,6 y 12), hidrantes H1 (x 5,9), H2 (x 13,4), H3 (x 1,8) y canaletas CAN-1…3.
- **Escape de gases:** húmedo DN250 por motor a **|y| 1,00, z 2,00**, **silenciador waterlift** de Ø420 × 800 mm en E1 (x 0,40–1,20), cuello de ganso con boca a z 2,90 m; contrapresión 2,4–2,9 kPa a plena carga y 4,8–9,9 kPa a ralentí [EST ±40 %; límite del D16 10 kPa NV: **sin margen demostrado a ralentí**, A7 C5v3-V21: 5,0–10,0 kPa]; alarma de temperatura/flujo en el codo-mezclador. Libera el pasillo entre baterías y tanques **solo en planta**: A7 (C5v3-V23) halla que la ruta a las bocas de TF cruza bajo el escape con **0,97 m de altura libre** (acceso agachado, junto a una superficie de 54–61 °C); decide la alumna.
- **Ventilación de E3 [REF]:** criterio conservador del 3 % (**12 570–12 859 m^{3}/h**; ΔT 20 K supuesto; rango 0,87–1,45 m^{2}): 0,87–0,89 m^{2} netos de entrada y 0,58–0,60 m^{2} de salida. **A3-256 (v3.2):** tomas **2 × 0,95 × 0,685 m = 1,30 m^{2} brutos** (0,91 netos) y salidas **2 × 0,45 m^{2} = 0,90 m^{2} brutos** (0,63 netos; y 0,50–0,95, z 3,55–4,55, con deflector de 20°), con **persiana del 70 % libre supuesta (ficha pendiente: con 60 % no cumplen)**; z_{inf} 3,55 m sin cambio.
- **Abiertas para la alumna:** altura de la boca del escape y margen del 15 %. **Pendientes [NV]:** Ord. 1/20, 3/05 y 8/99, MARPOL, ABS HSC Parte 4, ISO 15540/15541, fichas del D16 MH, del ZF 2050 A, de la motobomba, del waterlift y de la bomba de achique, y simbología de cátedra. **Hallazgos de A7 vigentes:** circulación al límite en E1 (BI1 a 0,05 m de la escala de ESC_POP y a 0,10–0,15 m del servo y del waterlift) y en E5 (ESC_PP 0,600 m); cruces a z 2,26 con F_X_S sin tolerancia (+0,7 mm sobre 0,05 m) y altura libre de 1,35 m; el 70 % de persiana es un supuesto. A3-253…255 ya fueron revisadas por A4 y C5-42 quedó corregido en A4-253.

**Alcance:** las tablas de este cuadernillo se calcularon con los pesos de C0 v14 antes de C4 y de C5 (motor de C1 sin regenerar, decisión de A4); los valores siguientes son los del mismo motor corrido por A4 con los pesos de C5 v3.2 (+2 327 kg acumulados con C4), variante A (`calculos/agente4/c5_salida/c5_k1k9_v3.txt`, reproducido por A3 en `c5_245_k1k9.txt`; **sin verificación de A7 todavía**).

TABLA|Condiciones principales con los pesos de C4 v3.1 + C5 v3.2 (A4, `c5_k1k9_v3.txt`; C1ref y C5ref son las condiciones sin cambio)
| Condición | KG [m] | LCG [m] | GMc [m] | T [m] | θ_{f} [°] | K1–K9 |
|---|---|---|---|---|---|---|
| L0 | 1,7975 | 8,4784 | 2,577 | 0,9036 | 83,4 | CUMPLEN |
| C1 | 1,7954 | 8,0910 | 2,913 | 0,9703 | 73,8 | CUMPLEN |
| C2 | 1,8101 | 8,0789 | 2,902 | 0,9641 | 74,2 | CUMPLEN |
| C3 | 1,7658 | 8,0516 | 2,955 | 0,9527 | 74,9 | CUMPLEN |
| C4 | 1,8312 | 8,3263 | 2,701 | 0,9488 | 78,3 | CUMPLEN |
| C5 | 1,8505 | 8,5460 | 2,529 | 0,9366 | 81,3 | CUMPLEN |
| C6 | 1,8023 | 8,5276 | 2,574 | 0,9251 | 82,1 | CUMPLEN |
| C7 | 1,8260 | 8,5782 | 2,505 | 0,9147 | 83,4 | CUMPLEN |
| C8 | 1,8219 | 8,1313 | 2,855 | 0,9647 | 74,7 | CUMPLEN |
| E3-C5 | 1,8457 | 8,6899 | 2,453 | 0,9414 | 82,2 | CUMPLEN |
| I1 | 1,8162 | 8,3091 | 2,735 | 0,9561 | 77,5 | CUMPLEN |
| C1ref | 1,7681 | 8,1756 | 2,886 | 0,9738 | 74,4 | CUMPLEN |
| C5ref | 1,8199 | 8,6407 | 2,506 | 0,9398 | 81,9 | CUMPLEN |
| E3-C5ref | 1,8151 | 8,7846 | 2,432 | 0,9445 | 82,7 | CUMPLEN |

- **K1–K9 cumplen en las 18 condiciones + 3 de referencia (C1ref, C5ref, E3-C5ref): 18 × 9 = 162 criterios, sin incumplimientos** (A4-258 corrige el «16 condiciones, 144» de la v3.1; A7 reproduce con |ΔGMc| ≤ 0,006 m). **GMc de C1 2,913 m (A4) / 2,919 (A7) / 2,914 (A3); TCG −1,81 cm (−1,88 con BI2 en y 0,525).** Peores márgenes: K1 +2,303 (E3-C5), K2 +0,516, K3 29,0° (C8), K4 +0,170, K5 +0,110, K6 +0,275, K7 +0,198 (C7), **K8 +33,8° (C1)**, K9 +2,89 (I1). Mínimo GMc operativo E3-C5 **2,453 m** (regla ≥ 2,25–2,30 m). El control sin cambios reproduce C1 a ±0,002.
- **Aberturas de inundación (K8) de la v3.2:** las **2 descargas DN100 del espejo** (x 0, |y| 0,46, z 1,75 m, con retención de cierre positivo; **desaparece la DN65 de z 1,90 m**), la **boca del escape** (cuello de ganso en x 0,02–0,15, |y| 1,00, z 2,90 m), los **escapes DN40 de BI1** (x 0,30–0,45, y 0,58, z 2,90 m) **y de BI2** (x 15,25–15,35, y 0,67, z 3,10 m) y las **ventilaciones 2 × DN150 de BI1** (x 1,1–1,3, y 0,8, z 3,00 m) **y de BI2** (x 14,9–15,1, y 0,9, z 3,15 m); además las tomas de aire de E3 (x 7,55–8,50, 0,95 × 0,685 m = 0,651 m^{2} brutos c/u, z_{inf} 3,55 m; A3-256) y las salidas de aire (x 7,50, |y| 0,50–0,95, z 3,55–4,55, 0,45 m^{2} brutos c/u; la v3.1 traía |y| 0,50–1,45 y 0,33 m^{2}; `c5_245_k1k9.py` conserva ymax 1,45, más conservador: no se re-ejecuta), con persiana del 70 % **supuesta** (ficha pendiente): ninguna baja del z_{inf} 3,55 m y **no gobiernan K8**, que sigue rigiendo el llenado de combustible (74,3° en C1). **BI2 tiene una válvula de fondo DN65 bajo la flotación en E5** (pasacasco, A3-247): es una abertura cerrada con válvula, a considerar por A7. Llenado y venteo **no cambian** (x 3,50 / 4,20 m, |y| 1,95 m, z 2,935 / 3,077 m; venteo DN65).
- Con la flotación final de avería del espejo (1,72–2,01 m) la descarga de z 1,75 m queda sumergida con 2,01 m (+26 cm) y 3 cm sobre el agua con 1,72 m: depende de la retención de cierre positivo (A7 C5-V28, para la v2).
- **`E3_ESCAPE_GASES`** pasa de «FALTA» a **definido** (escape húmedo con waterlift, boca z 2,90 m). Incendio: hidrantes H1 (x 5,9; y +1,9), H2 (x 13,4; +1,9) y H3 (x 1,8; −1,9) y colector de cubierta (y 2,45, z 2,60 m) **sin subida desde E3**; sin efecto en la estabilidad más que el peso (146 kg c/u de BI1/BI2 en E1 y E5).
- Tablas GM/KG/LCG y hojas de condición: usar los KG y LCG de esta tabla para operar con el equipo de C4 y C5; las tablas anteriores quedan como v14 base. Si el margen no absorbiera el Δ de +2 327 kg: Δ +6,76 %, T +3,05 cm, KG +2,44 cm (informativo).
