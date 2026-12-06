CARATULA|Universidad: [completar]|Cátedra y docentes: [completar]|Alumna: Ana [completar apellido]|Legajo: [completar]|Buque: lancha de prácticos de 21 m, puerto de asiento Bahía Blanca [completar nombre del buque, matrícula y señal distintiva]|Armador: [completar]|Astillero: [completar]|Año de construcción: [completar]|Versión del cuadernillo: 0 (proyecto; sin buque construido)|Fecha de emisión: 6 de diciembre de 2026|Etapa: C1 – Cuadernillo de Estabilidad|Herramientas: programas propios en Python (numpy, ezdxf, python-docx), LibreOffice y Claude (Anthropic), este último como asistencia en la redacción, el cálculo y la verificación|Estado: borrador para revisión de la cátedra; no es documento oficial aprobado por la Prefectura

# Índice
INDICE

# Cómo usar este cuadernillo (lea esto primero)
Este cuadernillo es el manual de estabilidad de la lancha de prácticos. Está escrito para el Capitán y la tripulación: dice cuánta carga se puede llevar, dónde conviene ponerla, qué aberturas hay que cerrar y cuándo no se debe zarpar. Las secciones siguen el orden pedido por la consigna (a a m) y cada hoja de condición de carga se puede leer sola. Las secciones redactadas para la cátedra y no para la tripulación (1.5, 11, 12 y 13.3) llevan el rótulo “(para la cátedra)” en el índice.
**Las seis reglas que hay que recordar** (cada una se explica y se justifica en la sección indicada):
- **Cierre todo antes de zarpar.** Puertas y ventanas estancas, tapas de escotillas, tapa del llenado y del venteo del combustible y ventilaciones (sección 4 y 5). Nada de esto se moja hasta una escora de 72° o más, pero solo si está cerrado.
- **Alterne los tanques de combustible.** Consumir de un solo lado deja una escora permanente de 3° con 90 % de diferencia; la diferencia entre bandas no debe pasar el 30 % de un tanque (sección 4.2).
- **Embarco por el costado: máximo 4 prácticos esperando en una misma banda.** No junte a toda la gente en un borde (sección 4.3).
- **Verifique cada carga nueva con la planilla** de la sección 6 (hay una planilla en blanco en el Anexo A y una tarjeta de bolsillo en el Anexo B): el GM corregido debe ser de **2,15 m o más**, **o** el KG virtual debe quedar al menos 0,10 m por debajo del KG límite seguro de la tabla 8.1; cualquiera de las dos condiciones basta. Valen para Δ de 26 a 34 t y LCG de 8,0 a 8,8 m. Si no cumple, no salga.
- **No cargue más de 0,5 t en cubierta o en el techo** sin recalcular (sección 6.4).
- **Desplazamiento máximo de servicio: 32,9 t** (calado medio 0,95 m). El francobordo en proa nunca debe ser menor que 1 692 mm (sección 3). En agua dulce (Río de la Plata) el mismo peso hace calar ≈ 1,1 cm más: Δ_dulce = 0,9756 × Δ_mar (sección 3.4).
Importante: esta lancha tiene **estabilidad inicial muy alta** (GM de 2,2 a 2,8 m). No es un problema de seguridad contra el vuelco, pero significa balances rápidos (período de rolido de unos 4 s, referencia / orden de magnitud) y poco confort con mar de costado. El límite que realmente manda en este buque es el criterio meteorológico (viento y balance), no el GM inicial.
**Estado del documento.** Es un cuadernillo de proyecto: el buque no está construido, el peso en rosca es el estimado de la etapa C0 (versión v13) y la prueba de inclinación de la sección 11 es virtual. Lo que depende de datos o aprobaciones que todavía faltan está marcado **[NV]** (no verificado contra el texto original) o **[EST]** (estimado) y se reúne en la sección 13.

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
| Desplazamiento de plena carga (C1) | Δ = 32,908 t; T medio 0,952 m; KG 1,787 m; LCG 8,193 m | 7 |
| Criterios de estabilidad K1 a K9 | **Cumplen en las 18 condiciones** (variante A, casco hasta la cubierta); 0 incumplimientos en 144 verificaciones (K1–K6 y K8 en las 18 condiciones = 126; K7 en las 9 condiciones de desplazamiento; K9 en las 9 con personas movidas, izado o combustible desparejo); también en agua dulce | 6, 7 |
| GM corregido | mínimo operativo 2,235 m (E3-C5, límite extremo); C5 (llegada) 2,310 m (KMt propio − KGv); exigido 0,15 m | 7 |
| Regla operativa de la tripulación | GMc ≥ 2,15 m **o** KGv ≤ KG límite seguro(Δ) − 0,10 m (Δ 26–34 t, LCG 8,0–8,8 m) | 6.2, 8 |
| KG límite seguro (criterio meteorológico K7) | de 2,40 m (24 t) a 2,58 m (34 t), el menor sobre LCG 8,0–8,8 m y ρ 1,000–1,025; KG virtual operativo máximo 1,850 m | 8 |
| Agua dulce (ρ 1,000) | Δ_dulce = 0,9756 Δ_mar; calado +1,1 cm; línea “D” a 11 mm; K1–K9 cumplen (144/144) | 3.4, 6.5 |
| Ángulos de inundación | borde de cubierta 32,1–33,7°; abertura no estanca más baja (llenado de combustible, asiento libre) 76,4–87,3° | 5 |
| Francobordo mínimo OM 5/03 | Fb geométrico 323,7 mm; rige Ord. 4-17 4.3.1.2: 1 692,5 mm en Ppr; real 2 132 mm en plena carga (1,26×) | 3 |
| Avería (HSC 2.6 / 2.15, voluntaria) | cumple con margen en 36 casos de servicio; Hs post-avería admisible: usar 1,4 m (rango 1,4–1,7 m, desacuerdo abierto) | 12 |
| Prueba de inclinación (virtual, OM 2/16) | KG de rosca recuperado 1,790 m vs 1,788 m (C0); σ(KG) 0,025 m | 11 |

**Lo que falta** (detallado en la sección 13): el texto completo de la Ordenanza 29/71, la aprobación de la Prefectura del criterio alternativo de estabilidad (Ord. 1/16, Agregado 2, 1.2.2, eslora < 24 m) y del apartamiento de la marca de francobordo, los datos de identificación del buque, la prueba de inclinación real y la corrida final en Maxsurf Stability.

# 0. Carátula y registro de cambios
La carátula identifica el documento y el buque. La tabla siguiente registra los cambios introducidos en el buque que den origen a una versión revisada del cuadernillo (consigna 6a). Toda modificación de pesos, de la posición de tanques o aberturas, o del casco obliga a recalcular las hojas afectadas y a emitir una versión nueva.
TABLA#cambios|Registro de cambios del cuadernillo
| Versión | Fecha | Cambio introducido en el buque o en el cálculo | Hojas afectadas | Aprobó |
|---|---|---|---|---|
| 0 | 2026-12-06 | Emisión inicial de proyecto (C0 v13; arreglo de C1 con cambios menores de aberturas) | Todas | [completar] |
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
| Velocidad y autonomía | 21 kn de servicio; 300 MN de autonomía (4 315 L útiles de combustible) |
| Propulsión | 2 motores (551 kW cada uno [NV: rating]), 2 hélices de 5 palas Ø 0,90 m de paso fijo |
| Normativa de referencia | Ord. 4-17 PNA; Ord. 1/16 (estabilidad), 2/16 (rosca/inclinación), 5/03 (francobordo), 29/71 (marcas); HSC Code 2000 (Anexo 8, monocasco) como criterio alternativo |

## 1.2 Dimensiones principales
TABLA#dim|Dimensiones principales (C0, versión v13)
| Magnitud | Valor | Observación |
|---|---|---|
| Eslora total LOA | 21,00 m |  |
| Eslora en la flotación Lw | 19,50 m | Ppp x = 0,000; Ppr x = 19,500 |
| Manga máxima B | 6,00 m |  |
| Puntal de trazado D_tr | 2,45 m (mínimo, en x = 9,75 m); cubierta en el costado 2,455 m | z de cubierta 2,55 m en el espejo, 3,05 m en Ppr |
| Calado medio de plena carga | 0,952 m (Tpp 0,985; Tpr 0,918) | asiento 6,7 cm por popa (programa propio, valor canónico); C0 da 7,3 cm (malla de 121 estaciones) y la verificación independiente 6,9 cm |
| Desplazamiento de plena carga | 32,908 t (∇ = 32,11 m³) | ρ = 1,025 t/m³ |
| Desplazamiento en rosca (estimado) | 27,112 t; LCG 8,633 m; KG 1,788 m | incluye margen de diseño del 15 % (3,54 t) [EST] |

## 1.3 Apéndices, espesor de casco y volúmenes incluidos en los cálculos
TABLA#apend|Apéndices (volumen y centro de volumen; todos [EST ±50 %], C2 fija su geometría)
| Apéndice | Cant. | V unit. [m³] | V total [m³] | x / y / z del centro [m] |
|---|---|---|---|---|
| Helice 5 palas D 0,90 (paso fijo) | 2 | 0,0094 | 0,0188 | 1,300 / ±1,750 / 0,152 |
| Eje de cola expuesto D 90 mm (x 1.3-4.50) | 2 | 0,0205 | 0,0411 | 2,899 / ±1,550 / 0,372 |
| Soporte/botella de eje (x 2,4) | 2 | 0,0080 | 0,0160 | 2,400 / ±1,613 / 0,254 |
| Timon compensado (x mecha 0,40) | 2 | 0,0230 | 0,0459 | 0,100 / ±1,750 / 0,152 |
| **Total apéndices** |  |  | **0,1218** |  |

No hay quillas de alivio ni spray rails (pantoque duro sin quilla de balance); el cintón y las defensas están a nivel de cubierta, sobre la flotación y no estancos: no se incluyen en los brazos adrizantes. El **espesor del forro** considerado es de 6 mm [EST] (volumen 0,49 m³, +1,46 % de ∇). Los cálculos usan el casco **moldeado** (sin forro ni apéndices): incluir forro y apéndices baja el calado entre 0,80 y 0,82 cm y cambia KN en 0,19 % o menos (efecto favorable, no incluido en el GZ). Las tablas hidrostáticas dan una columna aparte con ese Δ corregido [EST].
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
Los planos del cuadernillo están en `entregables/C1/planos/` (DXF para AutoCAD y PDF vectorial en hoja A3 a escala 1:75). El plano 2 muestra el perfil y la planta de cubierta con escala gráfica, cotas de x y cuadernas, niveles de piso, una figura humana de 1,75 m, los tanques numerados (T1 a T8) y las aberturas de inundación numeradas, con su tabla de referencia. Es un plano de estabilidad (tanques y aberturas), no el arreglo general con espacios (alojamiento, puertas, escaleras): ese es el arreglo general de C0 (cuatro vistas, a 1:50, `entregables/C0/planos/`), al que remite este cuadernillo. En el PDF del informe cada plano ocupa una hoja A3 y se imprime a tamaño real (sin reducción).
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
| Eslora de francobordo L | **19,913 m** | mayor de (a) 0,96 de la eslora a 0,85 D = 0,96 × 20,390 = 19,574 m y (b) roda–eje de mecha = 20,313 − 0,400 = 19,913 m (5.3) |
| Puntal de francobordo D_FB | **2,461 m** | cubierta en el costado a mitad de L (2,455 m) + 6 mm de trancanil [EST] (5.7–5.8; la quilla no es plana: ±10 mm de D = ±1,3 mm de Fb) |
| Perpendicular de proa / de popa / centro de L | x = 20,313 / 0,400 / 10,356 m | 5.4 y 5.5: centro de L a 53,1 % de Lw |
| Cubierta de francobordo | Cubierta principal continua (sin borda; regala 0,10 m) |  |

EQ|3.1|Fb_{geom} = D_{FB} · L / (11,247 · L − 72,556) · 10^{3} = 2,461 · 19,913 / (11,247 · 19,913 − 72,556) · 10^{3} = 49,006 / 151,406 · 10^{3} = **323,7 mm**   (Ap. I 2.3, L < 24 m)
EQ|3.2|H_{B} = 0,09 · L · (1 + L / (−270)) = 0,09 · 19,913 · (1 − 0,0737) = **1,660 m**   (altura mínima de proa, Ap. I 2.4.2)
EQ|3.3|Fb_{4-17} = 75 · Lw + 230 = 75 · 19,50 + 230 = **1 692,5 mm** en Ppr   (Ord. 4-17 4.3.1.2, navegación costera)
El Apéndice I no trae tabla ni correcciones para L < 24 m: el resultado es la fórmula (323,7 mm, sensibilidad 320–327 mm). Rige la Ordenanza 4-17: **1 692,5 mm es 5,2 veces el valor de la 5/03**.
**Media carga y parámetros de forma (Ord. 4-17 4.3.1).** La 4.3.1.2 fija el francobordo mínimo en Ppr *a media carga*; la condición de media carga es C4 (2 115 mm en Ppr). Por prudencia se verifica en todas las condiciones (tabla {@fbreal}). La 4.3.1.1 pide Lw/∇^{1/3} > 4,2: 19,50 / 3,178 = 6,14 (cumple). La 4.3.1.3 pide 3 < Lw/b < 5, con b = manga en flotación = 5,12 m a T = 0,952 m (5,26 m a 0,98 m): Lw/b = 3,81 (3,70 a 0,98 m); cumple.
TABLA#fbreal|Francobordo real en Ppr (cubierta en Ppr z = 3,050 m) contra el mínimo de la 4-17 (1 692,5 mm)
| Cond. | Descripción | T medio [m] | Tpr [m] | Fb en Ppr [mm] | Relación |
|---|---|---|---|---|---|
| C1 | Plena carga | 0,952 | 0,918 | 2132 | 1,26× |
| C2 | Salida | 0,945 | 0,908 | 2142 | 1,27× |
| C4 | Media carga | 0,929 | 0,937 | 2113 | 1,25× |
| C5 | Llegada 10 % | 0,917 | 0,963 | 2087 | 1,23× |
| C7 | Ligera | 0,894 | 0,942 | 2108 | 1,25× |

NOTA|Tpr de la tabla canónica de C0 v13; el programa propio da calados de popa/proa con ≤ 1 cm de diferencia. Altura de proa 2.4.2 real en plena carga: 2,320 m = 1,40 × H_B. Fb real en el centro (x 10,36): 1 511 mm = 4,7 × Fb_geom.
**Calado máximo de francobordo.** La Sección 7.1 establece que el calado de francobordo es el menor de varios límites. Los valores numéricos son:
FIG|entregables/C1/informe/figuras/calados_limites.png|14.5|Límites de calado: estabilidad y compartimentado no limitan; limita la regla de proa de la Ord. 4-17 (1,357 m a asiento 0; 1,394 m con el asiento de plena carga).

- Regla de proa Ord. 4-17: **1,357 m a asiento 0** (1,394 m con 7,4 cm de asiento por popa; con asiento por proa baja más).
- Estabilidad: ninguna condición limita el calado hasta 1,40 m (Δ ≈ 69 t); compartimentado: cumple hasta el calado de 1,10 m (Δ 44 t) probado.
- Plena carga C1: **0,952 m**: margen de 0,405 m (asiento 0) respecto de la regla de proa. Propuesta: asignar como calado de francobordo el de proyecto de plena carga **T_LL = 0,950 m medido en x = 10,36 m** (en C1 vale 0,9495 m), que da un francobordo asignado de **1 511 mm**, y declarar que no se debe superar. El calado medio de C1 se mide en x = 9,75 m (0,952 m) y es otra cosa; el embarco (E2-C1, E3-C1: 0,954–0,957 m) es una situación transitoria de maniobra, sin carga adicional. En las marcas, T_LL en C1 corresponde a d_a = 0,985 m y d_f = 0,930 m (lancha en el asiento libre de C1); con asiento 0 se lee 0,950 m en ambas. Asignar el francobordo mínimo geométrico pondría el disco a 2,14 m de la base, casi a nivel de cubierta, lo que no tiene sentido para una lancha de planeo.
## 3.2 Marca de francobordo
Se propone **una marca a cada banda en x = 10,356 m** (centro de L, OM 5/03 8.3–8.4 y Anexo 1): disco de Ø 300 mm con trazo de 25 mm, cortado por una línea horizontal de 450 × 25 mm con su borde superior por el centro del disco, que va a **z = 0,950 m** (T_LL); línea de cubierta de 300 × 25 mm con su borde superior en z = 2,455 m (cubierta en el costado), pintada sobre el cintón; las líneas de carga de 230 × 25 mm a 350 mm del centro del disco (Anexo 1). El cintón (de cubierta −0,45 m a +0,05 m) no interfiere con el disco.
**Apartamiento a gestionar.** El HSC 2.9 (anillo en la abscisa del centro de flotación, x = 7,78 m) caería donde la flotación toca el pantoque (21 mm sobre él): el anillo quedaría 129 mm por debajo del pantoque, sobre el fondo en V. En x = 10,36 m roza el pantoque a 15 mm, tolerable. Se pide a la Prefectura el apartamiento del HSC 2.9.2.1 **[NV: aprobación de la Prefectura]**; si exigiera ambas marcas, serían dos juegos separados 2,58 m.
**Línea de agua dulce “D”.** La lancha navega en el Río de la Plata (agua dulce o salobre): la marca lleva la línea “D” (OM 5/03 6.2 y 8.5.5), con su borde superior **11 mm por encima** del borde superior de la línea FB (z = 0,961 m); el cálculo está en la sección 3.4 y el dibujo, en el detalle A del plano 1.
## 3.3 Marcas de calado y fórmulas de transposición (Ord. 29/71)
Las marcas de calado se pintan a cada banda, con cifras de 0,10 m de alto (el borde inferior de la cifra marca el calado, en decímetros) y se leen desde la línea base. **No se propone marca al centro**: la Ordenanza 29/71 no la pide “si corresponde” y no sería legible (a x 9,75 m el pantoque está a z = 0,842 m y la flotación cae sobre el fondo en V). La ubicación definitiva y el tamaño de las letras dependen del **texto completo de la 29/71 [NV]**, que no se pudo obtener (se usó lo verificado de los arts. 3–5 y 8 según F33/F44).
TABLA#marcas|Marcas de calado: posición de cada cifra
| Marca | Cifra (dm) | Calado [m] | x desde Ppp [m] | |y| [m] | Distancia a Ppr [m] |
|---|---|---|---|---|---|
| Popa (espejo, inclinado 4°) | 8, 10, 12, 14 | 0,8 a 1,4 | 0,00 (±0,03) | 0,90 | 19,50 |
| Proa (costado) | 10, 12, 14 | 1,0 a 1,4 | 16,00 | sobre el costado: 1,14 / 1,30 / 1,45 (cifras 10 / 12 / 14) | 3,50 |

NOTA|En x = 16,00 m el pantoque está a z = 0,816 m: la cifra 8 de proa quedaría bajo el pantoque y no se usa. La marca de proa está retrasada respecto de Ppr (3,5 m) porque la flotación queda por debajo de la raíz de la roda. Las hélices tienen su punta inferior a z = −0,298 m: el calado a punta de hélice es la lectura + 0,30 m (calado navegacional ≈ 1,28–1,30 m).
**Nombre, matrícula y puerto** (29/71 arts. 3–5, E = LOA = 21 m, tramo de 20 a 50 m): letras de 0,15 m y números de 0,07 m, color a definir (blanco sobre fondo oscuro o negro sobre claro). Nombre en el espejo (z 1,88–2,03 m, centrado) y en ambas amuras (x 15,2–15,9 m, z 1,80–1,95 m); puerto debajo del nombre en el espejo (0,12 m [EST]); matrícula en ambas aletas (x 1,2–1,5 m, z 1,70–1,77 m). IRAM 4503 y los arts. 2 y 8 completos **[NV]**.
A3APAISADO
VISTA3|entregables/C1/planos/C1_01_marcado_francobordo.png|Plano 1: perfil con marcas de calado, marca de francobordo con línea D, letras y transposición. Hoja A3 a escala 1:75, tamaño real (vectorial: .pdf y .dxf).

VERTICAL
**Transposición de calados.** Sean d_a la lectura en la marca de popa (x = 0) y d_f la lectura en la marca de proa (x = 16,00 m), ambas desde la línea base, promediadas entre bandas:
EQ|3.4|Tpp = d_a ;   Tpr = d_a + (Lw / 16,00) · (d_f − d_a) = d_a + 1,21875 · (d_f − d_a) ;   T = (Tpp + Tpr) / 2 ;   t = Tpp − Tpr
EQ|3.5|d_f = Tpp − (16,00 / Lw) · t = Tpp − 0,82051 · t     (inversa: de las perpendiculares a la marca de proa)
EQ|3.6|Δ = Δ_{tab}(T) + 100 · t · TPC · (Lw/2 − LCF) / Lw     (t en m, TPC en t/cm, LCF en m desde Ppp; primera corrección de asiento)
La extrapolación a Ppr amplifica 1,22 veces el error de lectura de proa. El rocker de la quilla (0,342 m en el espejo) no cambia las fórmulas, porque las escalas se leen desde la línea base y no desde la quilla local; la inclinación del espejo agrega ≤ 0,03 m en x y es despreciable. Con escora, **lea ambas bandas y promedie**. Las marcas solo sirven con la lancha parada o a menos de 3 kn: en planeo no son legibles. Para entrar a las tablas con un desplazamiento exacto es mejor la **tabla Δ–LCG de la sección 9.2** que la corrección de primer orden (esta última reproduce Δ con −0,05 % en C1 y −0,10 % en C5).
**Comprobación (plena carga C1):** Tpp = 0,985 m y Tpr = 0,918 m dan d_f = 0,985 − 0,82051 × (+0,067) = 0,930 m; con d_a = 0,985 y d_f = 0,930 se recupera Tpr = 0,985 + 1,21875 × (0,930 − 0,985) = 0,918 m.
## 3.4 Navegación en agua dulce (Río de la Plata)
Con la misma carga (mismo Δ y mismo LCG), en agua dulce (ρ = 1,000 t/m³) el volumen sumergido es 2,5 % mayor que en agua de mar (ρ = 1,025 t/m³) y el calado medio aumenta ≈ 1,1 cm. Todas las tablas del cuadernillo están en agua de mar; para agua dulce se aplican las reglas siguientes. Los valores salen del programa propio (A4-118, `calculos/agente4/c1_salida/c1_a118.txt`).
EQ|3.7|FWA = Δ / (40 · TPC) = 32,908 / (40 · 0,754) = 1,09 cm = **11 mm**   (OM 5/03 6.2; Δ y TPC de C1 en agua de mar, a T_LL)
EQ|3.8|Δ_{dulce} = Δ_{mar} · (1,000 / 1,025) = 0,9756 · Δ_{mar}   (mismo volumen sumergido)
Control físico: con el mismo Δ de 32,908 t en agua dulce el calado medio sube de 0,952 a 0,963 m (+1,13 cm), coincidente con el FWA de 11 mm. A la línea “D” (T_LL + 11 mm) se carga, por lo tanto, **el mismo Δ de servicio de 32,9 t**: no hay pérdida de carga útil en agua dulce.
TABLA#dulce|Misma carga en agua de mar y en agua dulce (mar / dulce): calados, francobordo en Ppr, GM corregido y ángulo de inundación
| Cond. | T mar [m] | T dulce [m] | ΔT [cm] | Tpr dulce [m] | Fb Ppr [mm] | GMc [m] | θf [°] |
|---|---|---|---|---|---|---|---|
| L0 | 0,883 | 0,894 | 1,02 | 0,926 | 2137 / 2124 | 2,333 / 2,355 | 86,2 / 85,3 |
| C1 | 0,952 | 0,963 | 1,13 | 0,931 | 2132 / 2119 | 2,722 / 2,736 | 76,4 / 75,4 |
| C2 | 0,945 | 0,957 | 1,12 | 0,922 | 2142 / 2128 | 2,706 / 2,720 | 76,8 / 75,8 |
| C3 | 0,934 | 0,945 | 1,10 | 0,903 | 2160 / 2147 | 2,753 / 2,769 | 77,6 / 76,6 |
| C4 | 0,929 | 0,940 | 1,09 | 0,951 | 2113 / 2099 | 2,490 / 2,506 | 80,8 / 79,9 |
| C5 | 0,917 | 0,927 | 1,07 | 0,976 | 2087 / 2074 | 2,310 / 2,326 | 83,9 / 83,0 |
| C6 | 0,905 | 0,915 | 1,05 | 0,959 | 2104 / 2091 | 2,351 / 2,368 | 84,7 / 83,9 |
| C7 | 0,894 | 0,904 | 1,03 | 0,955 | 2108 / 2095 | 2,272 / 2,290 | 86,1 / 85,2 |
| C8 | 0,946 | 0,957 | 1,12 | 0,932 | 2131 / 2118 | 2,658 / 2,672 | 77,4 / 76,4 |
| E1-C1 | 0,952 | 0,964 | 1,13 | 0,935 | 2129 / 2115 | 2,713 / 2,727 | 76,5 / 75,5 |
| E2-C1 | 0,954 | 0,966 | 1,13 | 0,948 | 2116 / 2102 | 2,681 / 2,694 | 76,9 / 75,9 |
| E3-C1 | 0,957 | 0,968 | 1,13 | 0,962 | 2101 / 2088 | 2,645 / 2,658 | 77,4 / 76,4 |
| E1-C5 | 0,917 | 0,928 | 1,07 | 0,980 | 2083 / 2070 | 2,302 / 2,318 | 84,0 / 83,1 |
| E2-C5 | 0,919 | 0,930 | 1,07 | 0,994 | 2070 / 2056 | 2,269 / 2,287 | 84,4 / 83,5 |
| E3-C5 | 0,921 | 0,932 | 1,08 | 1,009 | 2055 / 2041 | 2,235 / 2,250 | 84,8 / 83,9 |
| E4-C5 | 0,914 | 0,924 | 1,06 | 0,956 | 2107 / 2094 | 2,363 / 2,380 | 83,3 / 82,5 |
| H1-C5 | 0,918 | 0,928 | 1,07 | 0,974 | 2090 / 2076 | 2,319 / 2,335 | 83,6 / 82,7 |
| I1 | 0,937 | 0,948 | 1,10 | 0,956 | 2107 / 2094 | 2,530 / 2,545 | 80,0 / 79,1 |

En agua dulce el francobordo en Ppr baja 13–14 mm (mínimo 2 074 mm en C5, contra 1 692,5 mm exigidos), el KMt sube 0,013–0,022 m (el GM mejora), las áreas de GZ y el margen del criterio meteorológico bajan menos de 0,002 m·rad y el ángulo de inundación baja ≈ 1° (mínimo 75,4° en C1). **Los 144 criterios se verifican también en agua dulce: 0 incumplimientos.**
**Regla para el Capitán en agua dulce.** (1) Lea los calados como siempre (las marcas no cambian). (2) El desplazamiento real es Δ_dulce = 0,9756 × Δ de la tabla de mar (ecuación 3.8). (3) Para saber cuánto calará una carga conocida, entre a las tablas con Δ × 1,025 (equivale a sumar ≈ 1,1 cm al calado de mar). (4) La planilla (sección 6) se hace igual, con el KMt de la tabla de mar entrando con Δ × 1,025: el KMt real en agua dulce es 0,013–0,022 m mayor, de modo que la regla queda del lado seguro. (5) El francobordo en proa baja ≈ 1,1 cm; la línea “D” indica el límite de carga.

# 4. Instrucciones al Capitán para evitar la zozobra (consigna 6f)
Esta sección reúne las medidas especiales. Todas las cifras salen de los cálculos de las secciones 5 a 8; las reglas simples (2,15 m, 0,10 m, 0,5 t, 30 %) son resúmenes prácticos de proyecto **[EST]**, que deberán ser revisados por la cátedra y la Prefectura.
## 4.1 Antes de zarpar
- Cierre y trinque **puertas y ventanas estancas** (S_LAT, S_VENT: se mojan a 80° o más), las **tapas de escotillas** de la cubierta y la **tapa del llenado y del venteo del combustible**. Ninguna abertura estanca se moja antes de 72° de escora; el borde de cubierta toca el agua a 32–34°.
- Verifique con la planilla de la sección 6 el desplazamiento, el KG virtual y los calados. Compare el calado de proa con el límite de francobordo (sección 3).
- Estibe y trinque todo equipo suelto, especialmente en cubierta y en el techo. No cargue más de **0,5 t** en cubierta o techo sin recalcular.
## 4.2 Combustible: alternar los tanques
Consumir de un solo tanque desparejo la lancha: con el estribor al 100 % y el babor al 10 % la escora permanente es de **3,0°** (condición I1, **prohibida**). La escora crece de forma casi lineal: unos 3,3° por cada 100 % de diferencia entre tanques. Para quedarse en 1° o menos, la diferencia de llenado entre bandas no debe pasar **30 %** de un tanque; para 0,5° o menos, 15 %. Alterne el consumo (cambie de tanque con frecuencia) y verifique el nivel de ambos con la sonda.
Los demás tanques (agua dulce, grises, negras, aceite, sentinas) son pequeños: con todos en su llenado más desfavorable a la vez, la pérdida de GM por superficie libre es de apenas 0,017 m (0,6 % del GM); en la llegada, 0,006 m. **La superficie libre no es el problema de esta lancha**, pero la corrección se hace igual en la planilla.
## 4.3 Embarco y desembarco de prácticos
FIG|entregables/C1/informe/figuras/embarco.png|12.5|Escora estática por prácticos esperando en el borde de proa de una banda (base llegada, C5). Cada tramo se verifica contra el límite propio K9 = 5°.

- **Máximo 4 prácticos esperando en el borde de una misma banda**: escora 0,8°. El caso extremo de 8 prácticos juntos en el borde da 1,5° y **no es una maniobra normal**; las 11 personas juntas en un borde dan 2,1°, aceptable pero no deseable (referencia 10°, [NV]).
- Repártalos entre bandas y entre proa y popa; no concentre la gente en un solo borde ni sobre el techo.
- Desembarco por la popa-costado: máximo 4 en el borde de popa (0,84°).
- Recuperación de un hombre al agua con el brazo articulado: máximo 0,12 t izadas, escora de 0,4° como máximo (adoptado ≤ 0,5°). **No se iza ningún otro peso con el brazo** (la lancha no tiene pescante ni grúa).
## 4.4 En navegación: mar y velocidad
- La estabilidad estática es muy grande (GZ máximo de 0,90 a 0,97 m a 45–47°), pero el HSC 2.1.5 advierte, para las lanchas planeadoras, de **choque del pantoque (chine tripping), porpoising y pérdida de estabilidad transversal con la velocidad**. No hay ensayos ni criterio normativo cuantitativo en las fuentes (F36): **reduzca la velocidad con mar de aleta o de cuarta y evite giros cerrados a régimen de planeo** [EST, criterio cualitativo hasta que C2 o los ensayos lo cuantifiquen].
- Un giro a 21 kn con un radio de 3 a 5 esloras (58–98 m) escora la lancha unos 7° a 4° (referencia / orden de magnitud, circular estacionario, ángulo chico).
- **Engelamiento: no aplica** en la zona (Bahía Blanca, ≈ 38,7° S, y Río de la Plata) [NV: no hay climatología en las fuentes]. El cuadernillo declara: **no apto para zonas con engelamiento**.
## 4.5 Si hay avería o inundación
- Cierre las aberturas y los pasamuros; use las bombas de sentina.
- Con avería de costado o de fondo en uno o dos compartimentos contiguos, la lancha mantiene estabilidad y flotabilidad (sección 12). Después de una avería, **limite el estado de mar a Hs ≤ 1,4 m y vuelva a puerto a velocidad reducida**: es el valor conservador (rango 1,4–1,7 m; hay un desacuerdo abierto de 0,3 m entre los dos cálculos, sección 12).
- La salida de gases debe tener su boca por encima de la cubierta de popa (z ≥ 2,55 m) con cuello de ganso y válvula antirretorno; si no, una avería de popa inundaría los motores por el escape.

# 5. Ángulos de inundación (consigna 6g)
El **ángulo de inundación** de una abertura es la escora a la que su borde inferior toca el agua (con libre trimado, a volumen y LCG constantes). Se calculó para 26 aberturas en las 18 condiciones; la tabla da el mínimo y el máximo entre las 17 condiciones de operación (todas menos la rosca). La abertura que determina cada ángulo es la de la primera columna.
TABLA#inund|Ángulos de inundación por abertura: mínimo y máximo entre las 17 condiciones de operación [°]
| Abertura | Clase | Mín. [°] | Máx. [°] |
|---|---|---|---|
| Borde de cubierta (trancanil) | – | 32,1 | 33,7 |
| Tapa del hueco de motor E (enrasada, sellada) | E | 72,7 | 84,4 |
| Tapa del hueco de motor B (enrasada, sellada) | E | 72,7 | 84,4 |
| Llenado de combustible E (x 3,50; y 1,95; z 2,935) | N | 76,4 | 87,3 |
| Llenado de combustible B | N | 76,4 | 87,3 |
| Venteo de combustible E (x 4,20; y 1,95; z 3,077) | N | 76,7 | 86,1 |
| Venteo de combustible B | N | 76,7 | 86,1 |
| Puerta lateral de casilla E (x 10,55; z 2,942) | W | 80,0 | 85,6 |
| Puerta lateral de casilla B | W | 80,0 | 85,6 |
| Ventana de escape E (z 3,35) | W | 80,3 | 83,7 |
| Ventana de escape B | W | 80,3 | 83,7 |
| Ventana fija E (z 3,55) | F | 81,3 | 84,4 |
| Ventana fija B | F | 81,3 | 84,4 |
| Toma de aire de sala de máquinas E (casilla, z 3,55) | N | 85,6 | > 90 |
| Toma de aire de sala de máquinas B | N | 85,6 | > 90 |
| S POP | W | > 90 | > 90 |
| S TECHO | E | > 90 | > 90 |
| HONGO E | N | > 90 | > 90 |
| HONGO B | N | > 90 | > 90 |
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
| TAN TAG TAD VENTEO | N | > 90 | > 90 |
| ESCOBEN CADENA | FALTA | > 90 | > 90 |
| E3 ESCAPE GASES (z 1,5 [A3 propuesta]) | FALTA | > 90 | > 90 |

NOTA|Clase: E = tapa estanca con junta; W = puerta/ventana estanca a la intemperie; F = vidrio fijo; N = no estanca (ventilación, llenado). ESCOBEN_CADENA y la salida de gases (z 1,5 m, solo propuesta) están marcadas “por definir”: la salida de gases debe subirse a z ≥ 2,55 m (sección 4.5). Todos los valores salen del programa propio con libre trimado (el buque se acomoda a su asiento de equilibrio en cada escora: 76,4° para el llenado en C1). Con el asiento fijo de la condición adrizada el llenado daría 69,0–69,1°: es una cota inferior que no se usa, pero se informa porque sería menor que los 70° de la 5/03 1.4.4.
**Lectura práctica.** El **borde de cubierta toca el agua a 32–34°**: es el primer límite que ve el Capitán. La abertura **no estanca más baja es el llenado y venteo de combustible: 76,4° o más** (θf de la hoja de cada condición); la regla de la Ord. 5/03 1.4.4 (ventilaciones no sumergidas por debajo de 70°) se cumple con 6,4° de margen **con asiento libre** (la lectura física); con asiento fijo daría 69,0°. **Recomendación opcional:** si la Prefectura leyera la regla con asiento fijo, bastaría elevar la boca de llenado al menos 0,10 m (z ≥ 3,035 m), a decidir con el proyectista del arreglo. Las puertas y ventanas estancas están a 80° o más, y los hongos de ventilación, la puerta de popa, las escotillas de escape y el parabrisas a más de 90°. El hueco del motor (tapa enrasada y abulonada, que no se abre en la mar) es la abertura más baja de cualquier clase: 72,7°.
El ángulo de inundación θf **no limita ninguna área** de las curvas de brazos adrizantes (θf ≫ 40°) y se informa en cada hoja de condición. La posición de las aberturas y su marcado en el arreglo están en el plano 2 (sección 2).

# 6. Criterios de estabilidad e instrucciones de cálculo (consigna 6h)
## 6.1 Criterios que se verifican
La lancha es **de gran velocidad por definición del HSC** (V ≥ 3,7·∇^{0,1667}: con ∇ = 32,1 m³ el umbral es 6,60 m/s = 12,8 kn y la lancha navega a 21 kn = 1,64 veces el umbral). Para una eslora menor de 24 m, la Ordenanza 1/16 (Agregado 2, 1.2.2) admite **criterios alternativos con aprobación de la Prefectura**; se adoptan los del HSC Code 2000 (Anexo 8, monocasco), completados con criterios del IS Code 2008 y propios. La Ordenanza 4-17 y la OM 3/79 no traen criterios numéricos de estabilidad.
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

**Presión de viento:** P = 504 Pa (equivale a 26,1 m/s). Con 13,8 m/s (Beaufort 6, [NV]) sería 141 Pa, 3,6 veces menos severo; se adopta el más severo. **Área lateral** para el viento: unos 48–50 m² (casco 33,5 m² + casilla 13,9 m² + mástil 1,0 m²), con su centroide a 2,46 m sobre la línea base, es decir **1,51 m sobre la flotación** de C1; el brazo del viento se mide hasta T/2 (centro de la obra viva) y vale 1,98–1,99 m: no confundir con la altura sobre la flotación. **Balance:** 15° (HSC Anexo 8 1.1, sin ensayos de apéndices). **Los 8 prácticos se consideran pasajeros como supuesto conservador**, aunque la Ord. 4-17 2.3–2.4 dice que no lo son: el criterio de aglomeración con las 11 personas en un borde da 1,68° (plena) y 2,09° (llegada), frente a una referencia de 10° [NV].
## 6.2 Cómo se calcula una condición de carga (planilla paso a paso)
1. **Armar la planilla.** Anote cada ítem con su peso y su posición: x (desde el espejo), y (+ estribor) y z (desde la quilla). Parta del buque en rosca (**27,112 t**; x 8,633 m; z 1,788 m); agregue las personas (95 kg por práctico, 85 kg por tripulante), cada tanque con su porcentaje de llenado (peso = volumen × densidad; combustible 0,85 t/m³ [EST]), equipos y cargas.
EQ|6.1|Δ = Σ w_{i} ;   LCG = Σ(w_{i} · x_{i}) / Δ ;   KG = Σ(w_{i} · z_{i}) / Δ ;   TCG = Σ(w_{i} · y_{i}) / Δ
2. **Corrección por superficie libre.** Para cada tanque con llenado menor de 98 % sume su ρ·iT (en la hoja de cada condición; máximo 0,19 t·m para un tanque de combustible) y divida por Δ. Todos los tanques en su llenado más desfavorable a la vez suman 0,017 m.
EQ|6.2|KGv = KG + Σ(ρ·iT) / Δ
3. **Entrar a la tabla de la sección 9.2** con Δ y LCG: obtiene el calado medio, Tpp, Tpr, el asiento y el KMt (esta tabla ya incluye el libre trimado).
EQ|6.3|GMc = KMt − KGv
4. **Comparar con los límites.** Basta que se cumpla **una** de estas dos condiciones: (a) **GMc ≥ 2,15 m**; o (b) **KGv ≤ KGv máx(Δ)** de la tabla 8.1 (= KG límite seguro − 0,10 m). Valen solo para **Δ entre 26 y 34 t y LCG entre 8,0 y 8,8 m** (todas las condiciones operativas están dentro: Δ 27,6–32,9 t, LCG 8,18–8,70 m); fuera de ese rango no se pueden usar. Con ellas se cubren los mínimos legales: GM ≥ 0,15 m, GZ(30°) ≥ 0,20 m, área 0–30° ≥ 0,055 m·rad, GZ máximo a 15° o más, y el criterio meteorológico. **Desplazamiento máximo de servicio 32,9 t.**
*Por qué 2,15 m y no 1,95 m.* El GM mínimo que exige el criterio meteorológico depende del KMt, que varía con Δ y LCG (hasta 4,649 m en la tabla 9.2). En toda la rejilla Δ 26–34 t × LCG 8,0–8,8 m, con ρ 1,025 y 1,000, el máximo GM mínimo es 2,034 m (Δ 34 t, LCG 8,0 m); más 0,10 m de resguardo da 2,134 m, y se adopta **2,15 m**. La regla anterior (GMc ≥ 1,95 m) no era estrictamente conservadora: en el nodo Δ 34 t / LCG 8,0 m admitía KGv = 2,699 m, mayor que el KG límite menos 0,10 m (2,515 m); fallaba en 16 de los 45 nodos de la tabla 9.2. La condición (a) es suficiente pero no necesaria: con el LCG real, la condición (b) suele ser menos restrictiva (tabla 8.1, columnas de GMc mínimo por LCG).
5. **Francobordo.** Calcule el francobordo en proa = 3,050 − Tpr (m). Debe ser **≥ 1,6925 m** (Ord. 4-17 4.3.1.2).
6. **Escora estática:** la escora (°) ≈ 57,3 · TCG / GMc. No debería pasar de 1°; si pasa, corrija pesos o tanques.
7. **Si no cumple, no salga:** baje pesos altos, pase combustible o agua a tanques bajos, saque carga de cubierta, reduzca personas en cubierta.
8. **Regla del peso agregado:** cada 0,1 t en el techo (z 5,5 m) sube el KG 0,011 m. El margen operativo (≥ 0,5 m) tolera mucho más, pero **no cargue más de 0,5 t en cubierta o techo sin recalcular** [EST].
## 6.3 Ejemplo 1: planilla de la llegada (condición C5), resuelto
Δ = 29,235 t; KG = 1,838 m; corrección por superficie libre = +0,006 m ⇒ KGv = 1,844 m; KMt (con asiento) = 4,154 m ⇒ **GMc = KMt − KGv = 2,310 m ≥ 2,15 m: cumple** (la hoja 7.4 y la tabla 7.1 dan el mismo valor; el GM por pendiente de la curva GZ da 2,310 m, dentro de ±1 %). KG límite seguro a 29 t: 2,504 m ⇒ KGv máximo operativo 2,404 m; margen 0,560 m. Escora estática +0,06°. Calados Tpp 0,870 / Tpr 0,963 m ⇒ francobordo en proa 2087 mm ≥ 1 692 mm. (Las hojas detalladas están en la sección 7.)
## 6.4 Ejemplo 2: una carga que no está en el cuadernillo
Se quiere llevar, además de la llegada con 8 prácticos (C5), **0,40 t de equipo** estibado en la cubierta de proa (x = 15,0 m; y = 0; z = 2,9 m). Es una carga **[EST, ejemplo ilustrativo]**.
TABLA#ej2|Ejemplo 2: planilla de la carga agregada sobre C5
| Paso | Cálculo | Resultado |
|---|---|---|
| Δ | 29,235 + 0,40 | 29,635 t |
| LCG | (29,235 × 8,684 + 0,40 × 15,0) / 29,635 | 8,769 m |
| KG | (29,235 × 1,838 + 0,40 × 2,9) / 29,635 | 1,852 m |
| KGv (con superficie libre de C5) | 1,852 + 0,006 × 29,235 / 29,635 | 1,858 m |
| Tabla 9.2 con Δ y LCG | interpolación en Δ y LCG | KMt 4,118 m; T 0,925 m; Tpp 0,862 m; Tpr 0,988 m |
| GMc = KMt − KGv | 4,118 − 1,858 | **2,259 m** (≥ 2,15 m: cumple) |
| KG límite seguro (tabla 8.1) | interpolación a 29,6 t | 2,514 m; KGv máx = KG límite − 0,10 = 2,414 m; KGv = 1,858 m: cumple |
| Francobordo en proa | 3,050 − 0,988 | 2062 mm ≥ 1 692,5 mm: cumple |

Conclusión del ejemplo: la carga **se puede llevar** (cumple las dos condiciones, (a) y (b)), porque el GM sigue en 2,26 m y el KG sube solo 14 mm. Este mismo método se aplica a cualquier carga o cambio de tanques.
## 6.5 Ejemplo 3: lectura de calados y desplazamiento
Se leen d_a = 0,900 m en la marca de popa y d_f = 0,950 m en la de proa, con agua de mar. Entonces Tpp = 0,900 m; Tpr = 0,900 + 1,21875 × (0,950 − 0,900) = 0,961 m; T = 0,930 m; asiento t = -0,061 m (**6,1 cm por proa**). De la tabla 9.1 a T = 0,930 m: Δ_tab = 30,866 t; TPC = 0,732 t/cm; LCF = 7,914 m. Corrección de asiento: 100 × (-0,061) × 0,732 × (9,75 − 7,914) / 19,50 = -0,420 t ⇒ **Δ = 30,446 t**. Compare ese Δ con el de su planilla: la diferencia debe ser de 0,3 t o menos; si es mayor, hay un error de pesos o de lectura.
**El mismo ejemplo en agua dulce (Río de la Plata, ρ = 1,000).** Las lecturas de las marcas son las mismas (d_a = 0,900 m; d_f = 0,950 m), por lo tanto Tpp, Tpr, T y asiento son los de arriba. Pero la tabla 9.1 está en agua de mar: los 30,446 t son el desplazamiento que tendría la lancha *si el agua fuera de mar*. En agua dulce el mismo volumen sumergido pesa menos: Δ_dulce = 30,446 × 0,9756 = **29,703 t** (-0,743 t). Al revés: para conocer el calado con una carga de 29,703 t en agua dulce se entra a la tabla con 29,703 × 1,025 = 30,446 t, es decir, la lancha cala ≈ 1,1 cm más que en agua de mar con ese mismo peso. Sección 3.4.

# 7. Condiciones de carga y verificación de criterios (consigna 6i)
## 7.1 Índice de condiciones y uso
Se calcularon 18 condiciones de carga, todas con libre trimado y superficie libre. Las **reglamentarias** son las cuatro condiciones mínimas por analogía con los buques de pasaje (salida y llegada, con y sin prácticos) **[NV: la Ord. 1/16 Ag. 1 3.4.1 no se pudo leer; no hay una condición específica para lanchas de prácticos]**; las **propias** cubren el desplazamiento máximo y mínimo, el embarco, el hombre al agua y la superficie libre máxima. No se calcula condición especificada con asiento fijo: todas las hojas usan el asiento de equilibrio. No se incluye engelamiento (sección 4.4); el agua embarcada en cubierta no se modela (cubierta sin borda, regala de 0,10 m: el agua drena por el costado); no hay absorción de agua (casco, estructura y cubierta de aluminio).
TABLA#indice|Condiciones de carga calculadas
| Cond. | Δ [t] | KGv [m] | GMc [m] | Escora [°] | T [m] | Asiento [cm] | K1–K9 | Dónde |
|---|---|---|---|---|---|---|---|---|
| L0 | 27,11 | 1,788 | 2,333 | 0,00 | 0,883 | -5,9 | K1–K8 cumple | hoja 7.16 |
| C1 | 32,91 | 1,787 | 2,722 | 0,15 | 0,952 | +6,7 | K1–K8 cumple | hoja 7.6 |
| C2 | 32,48 | 1,802 | 2,706 | 0,11 | 0,945 | +7,4 | K1–K8 cumple | hoja 7.2 |
| C3 | 31,72 | 1,756 | 2,753 | 0,11 | 0,934 | +8,7 | K1–K8 cumple | hoja 7.3 |
| C4 | 30,66 | 1,824 | 2,490 | 0,08 | 0,929 | -1,6 | K1–K8 cumple | hoja 7.7 |
| C5 | 29,23 | 1,844 | 2,310 | 0,06 | 0,917 | -9,3 | K1–K8 cumple | hoja 7.4 |
| C6 | 28,47 | 1,793 | 2,351 | 0,06 | 0,905 | -8,2 | K1–K8 cumple | hoja 7.5 |
| C7 | 27,64 | 1,818 | 2,272 | 0,00 | 0,894 | -9,6 | K1–K8 cumple | hoja 7.8 |
| C8 | 32,37 | 1,815 | 2,658 | 0,09 | 0,946 | +5,3 | K1–K8 cumple | hoja 7.9 |
| E1-C1 | 32,91 | 1,786 | 2,713 | 0,35 | 0,952 | +6,2 | K1–K6, K8, K9 cumple | solo tabla |
| E2-C1 | 32,91 | 1,785 | 2,681 | 0,70 | 0,954 | +4,0 | K1–K6, K8, K9 cumple | hoja 7.10 |
| E3-C1 | 32,91 | 1,783 | 2,645 | 1,25 | 0,957 | +1,6 | K1–K6, K8, K9 cumple | solo tabla |
| E1-C5 | 29,23 | 1,843 | 2,302 | 0,34 | 0,917 | -9,9 | K1–K6, K8, K9 cumple | solo tabla |
| E2-C5 | 29,23 | 1,841 | 2,269 | 0,79 | 0,919 | -12,2 | K1–K6, K8, K9 cumple | hoja 7.11 |
| E3-C5 | 29,23 | 1,839 | 2,235 | 1,52 | 0,921 | -14,7 | K1–K6, K8, K9 cumple | hoja 7.12 |
| E4-C5 | 29,23 | 1,839 | 2,363 | 0,84 | 0,914 | -5,9 | K1–K6, K8, K9 cumple | hoja 7.13 |
| H1-C5 | 29,35 | 1,850 | 2,319 | 0,38 | 0,918 | -8,5 | K1–K6, K8, K9 cumple | hoja 7.14 |
| I1 | 31,23 | 1,808 | 2,530 | 2,99 | 0,937 | -1,2 | K1–K6, K8, K9 cumple | hoja 7.15 |

NOTA|Asiento positivo por popa. GMc = KMt − KGv del programa propio con libre trimado y malla fina (valor canónico; T, Tpp, Tpr y asiento son los mismos). Las condiciones E1-C1, E3-C1 y E1-C5 se calcularon pero no tienen hoja propia: son variantes del embarco con 1 o 8 prácticos sobre C1 o C5 y quedan cubiertas por E2-C1, E2-C5 y E3-C5.
PAGEBREAK
## 7.2 Condición C2: salida de puerto con prácticos
**Tipo:** REGLAMENTARIA (a) [NV]. **Uso:** Zarpar del puerto con la tripulación y los 8 prácticos y los tanques llenos: compare su planilla con esta hoja.
TABLA|Condición C2: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 100 % | 1,862 | 3,841 | 2,310 | 1,385 | – |
| Tanque COMB BR 100 % | 1,862 | 3,841 | -2,310 | 1,385 | – |
| Tanque AGUA DULCE 100 % | 0,200 | 10,697 | 1,261 | 0,657 | – |
| Tanque ACEITE LIMPIO 100 % | 0,107 | 3,850 | -0,800 | 1,029 | – |
| Tanque AGUAS NEGRAS 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque AGUAS GRISES 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque ACEITE SUCIO 0 % | 0,000 | 3,850 | 0,000 | 0,900 | – |
| Tanque SENTINAS LODOS 0 % | 0,000 | 9,100 | 0,000 | 0,000 | – |
| **TOTAL (Δ)** | **32,484** | **8,181** | **0,005** | **1,802** | **0,000** |

TABLA|Condición C2: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 32,484 t | Calado medio T | 0,945 m |
| LCG (x) | 8,181 m | Calado en Ppp / Ppr | 0,982 / 0,908 m |
| TCG (y) | 0,0052 m | Asiento (+ popa) | +7,4 cm |
| KG (sólido) | 1,802 m | KMt (con asiento) | 4,508 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,706 m |
| KG virtual (KGv) | 1,802 m | GM corregido GMc = KMt − KGv | 2,706 m |
| Escora estática | 0,11° | Francobordo en Ppr | 2142 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,4° | θf (abertura no estanca más baja) | 76,8° |
| GM por pendiente de GZ (control) | 2,721 m | Diferencia con GMc | 0,55 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición C2: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,706 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,750 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,925 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2383 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1455 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3838 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,5°; a 0,1023, b 0,3514 m·rad (b/a 3,44) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 76,8°; borde de cubierta 32,4° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C2.png|13.5|Condición C2: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.3 Condición C3: salida solo con tripulación
**Tipo:** REGLAMENTARIA (c) [NV]. **Uso:** Salir a buscar a los prácticos (solo tripulación) con consumibles al 100 %.
TABLA|Condición C3: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Descuento: prácticos que no embarcan (8 × 0,095 t) | -0,760 | 9,270 | -0,000 | 3,750 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 100 % | 1,862 | 3,841 | 2,310 | 1,385 | – |
| Tanque COMB BR 100 % | 1,862 | 3,841 | -2,310 | 1,385 | – |
| Tanque AGUA DULCE 100 % | 0,200 | 10,697 | 1,261 | 0,657 | – |
| Tanque ACEITE LIMPIO 100 % | 0,107 | 3,850 | -0,800 | 1,029 | – |
| Tanque AGUAS NEGRAS 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque AGUAS GRISES 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque ACEITE SUCIO 0 % | 0,000 | 3,850 | 0,000 | 0,900 | – |
| Tanque SENTINAS LODOS 0 % | 0,000 | 9,100 | 0,000 | 0,000 | – |
| **TOTAL (Δ)** | **31,724** | **8,155** | **0,005** | **1,756** | **0,000** |

TABLA|Condición C3: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 31,724 t | Calado medio T | 0,934 m |
| LCG (x) | 8,155 m | Calado en Ppp / Ppr | 0,977 / 0,890 m |
| TCG (y) | 0,0053 m | Asiento (+ popa) | +8,7 cm |
| KG (sólido) | 1,756 m | KMt (con asiento) | 4,509 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,753 m |
| KG virtual (KGv) | 1,756 m | GM corregido GMc = KMt − KGv | 2,753 m |
| Escora estática | 0,11° | Francobordo en Ppr | 2160 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,8° | θf (abertura no estanca más baja) | 77,6° |
| GM por pendiente de GZ (control) | 2,767 m | Diferencia con GMc | 0,51 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición C3: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,753 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,776 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,966 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2456 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1508 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3965 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,5°; a 0,1049, b 0,3659 m·rad (b/a 3,49) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 77,6°; borde de cubierta 32,8° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C3.png|13.5|Condición C3: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.4 Condición C5: llegada con prácticos (10 % de consumibles)
**Tipo:** REGLAMENTARIA (b) [NV]; la de menor GM entre las operativas normales. **Uso:** Regreso con los 8 prácticos y 10 % de consumibles.
TABLA|Condición C5: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **29,235** | **8,684** | **0,003** | **1,838** | **0,176** |

TABLA|Condición C5: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 29,235 t | Calado medio T | 0,917 m |
| LCG (x) | 8,684 m | Calado en Ppp / Ppr | 0,870 / 0,963 m |
| TCG (y) | 0,0025 m | Asiento (+ popa) | -9,3 cm |
| KG (sólido) | 1,838 m | KMt (con asiento) | 4,154 m |
| Corrección por superficie libre | 0,0060 m | GM sólido | 2,316 m |
| KG virtual (KGv) | 1,844 m | GM corregido GMc = KMt − KGv | 2,310 m |
| Escora estática | 0,06° | Francobordo en Ppr | 2087 mm (≥ 1 692,5) |
| θ borde de cubierta | 33,1° | θf (abertura no estanca más baja) | 83,9° |
| GM por pendiente de GZ (control) | 2,310 m | Diferencia con GMc | 0,00 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición C5: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,310 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,715 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,901 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2241 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1396 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3637 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 4,4°; a 0,0988, b 0,3090 m·rad (b/a 3,13) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 83,9°; borde de cubierta 33,1° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C5.png|13.5|Condición C5: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.5 Condición C6: llegada solo con tripulación
**Tipo:** REGLAMENTARIA (d) [NV]. **Uso:** Regreso sin prácticos y 10 % de consumibles.
TABLA|Condición C6: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Descuento: prácticos que no embarcan (8 × 0,095 t) | -0,760 | 9,270 | -0,000 | 3,750 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **28,475** | **8,668** | **0,003** | **1,787** | **0,176** |

TABLA|Condición C6: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 28,475 t | Calado medio T | 0,905 m |
| LCG (x) | 8,668 m | Calado en Ppp / Ppr | 0,864 / 0,946 m |
| TCG (y) | 0,0026 m | Asiento (+ popa) | -8,2 cm |
| KG (sólido) | 1,787 m | KMt (con asiento) | 4,144 m |
| Corrección por superficie libre | 0,0062 m | GM sólido | 2,357 m |
| KG virtual (KGv) | 1,793 m | GM corregido GMc = KMt − KGv | 2,351 m |
| Escora estática | 0,06° | Francobordo en Ppr | 2104 mm (≥ 1 692,5) |
| θ borde de cubierta | 33,4° | θf (abertura no estanca más baja) | 84,7° |
| GM por pendiente de GZ (control) | 2,350 m | Diferencia con GMc | -0,04 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición C6: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,351 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,743 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,945 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2316 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1452 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3768 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 4,4°; a 0,1012, b 0,3233 m·rad (b/a 3,19) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 84,7°; borde de cubierta 33,4° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C6.png|13.5|Condición C6: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.6 Condición C1: plena carga de diseño
**Tipo:** PROPIA: envolvente de desplazamiento máximo. **Uso:** Plena carga de diseño: mayor calado y menor francobordo posibles; no superar.
TABLA|Condición C1: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 100 % | 1,862 | 3,841 | 2,310 | 1,385 | – |
| Tanque COMB BR 100 % | 1,862 | 3,841 | -2,310 | 1,385 | – |
| Tanque AGUA DULCE 100 % | 0,200 | 10,697 | 1,261 | 0,657 | – |
| Tanque ACEITE LIMPIO 100 % | 0,107 | 3,850 | -0,800 | 1,029 | – |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **32,908** | **8,193** | **0,007** | **1,787** | **0,000** |

TABLA|Condición C1: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 32,908 t | Calado medio T | 0,952 m |
| LCG (x) | 8,193 m | Calado en Ppp / Ppr | 0,985 / 0,918 m |
| TCG (y) | 0,0069 m | Asiento (+ popa) | +6,7 cm |
| KG (sólido) | 1,787 m | KMt (con asiento) | 4,509 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,722 m |
| KG virtual (KGv) | 1,787 m | GM corregido GMc = KMt − KGv | 2,722 m |
| Escora estática | 0,15° | Francobordo en Ppr | 2132 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,3° | θf (abertura no estanca más baja) | 76,4° |
| GM por pendiente de GZ (control) | 2,738 m | Diferencia con GMc | 0,59 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición C1: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,722 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,756 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,931 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2399 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1467 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3866 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,4°; a 0,1016, b 0,3568 m·rad (b/a 3,51) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 76,4°; borde de cubierta 32,3° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C1.png|13.5|Condición C1: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.7 Condición C4: media carga
**Tipo:** PROPIA (Ord. 4-17 4.3.1.2: francobordo a media carga). **Uso:** Condición intermedia de navegación.
TABLA|Condición C4: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,025 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 50 % | 0,931 | 3,850 | 2,270 | 1,149 | 0,145 |
| Tanque COMB BR 50 % | 0,931 | 3,850 | -2,270 | 1,149 | 0,145 |
| Tanque AGUA DULCE 50 % | 0,100 | 10,696 | 1,175 | 0,569 | 0,037 |
| Tanque ACEITE LIMPIO 50 % | 0,053 | 3,850 | -0,800 | 0,964 | 0,023 |
| Tanque AGUAS NEGRAS 50 % | 0,061 | 11,590 | -1,108 | 0,535 | 0,016 |
| Tanque AGUAS GRISES 50 % | 0,050 | 11,589 | 1,090 | 0,521 | 0,012 |
| Tanque ACEITE SUCIO 50 % | 0,054 | 3,850 | 0,800 | 0,964 | 0,023 |
| Tanque SENTINAS LODOS 50 % | 0,048 | 9,104 | 0,000 | 0,159 | 0,024 |
| **TOTAL (Δ)** | **30,655** | **8,447** | **0,004** | **1,810** | **0,427** |

TABLA|Condición C4: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 30,655 t | Calado medio T | 0,929 m |
| LCG (x) | 8,447 m | Calado en Ppp / Ppr | 0,921 / 0,937 m |
| TCG (y) | 0,0035 m | Asiento (+ popa) | -1,6 cm |
| KG (sólido) | 1,810 m | KMt (con asiento) | 4,314 m |
| Corrección por superficie libre | 0,0139 m | GM sólido | 2,504 m |
| KG virtual (KGv) | 1,824 m | GM corregido GMc = KMt − KGv | 2,490 m |
| Escora estática | 0,08° | Francobordo en Ppr | 2113 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,8° | θf (abertura no estanca más baja) | 80,8° |
| GM por pendiente de GZ (control) | 2,493 m | Diferencia con GMc | 0,12 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición C4: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,490 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,732 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,914 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2311 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1426 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3737 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,9°; a 0,1010, b 0,3297 m·rad (b/a 3,27) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 80,8°; borde de cubierta 32,8° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C4.png|13.5|Condición C4: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.8 Condición C7: ligera (rosca + tripulación)
**Tipo:** PROPIA: desplazamiento mínimo. **Uso:** Astillero, varada o sin combustible (rosca + 3 tripulantes + equipos).
TABLA|Condición C7: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Descuento: prácticos que no embarcan (8 × 0,095 t) | -0,760 | 9,270 | -0,000 | 3,750 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,000 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 0 % | 0,000 | 3,825 | 0,000 | 0,000 | – |
| Tanque COMB BR 0 % | 0,000 | 3,825 | 0,000 | 0,000 | – |
| Tanque AGUA DULCE 0 % | 0,000 | 10,700 | 0,000 | 0,000 | – |
| Tanque ACEITE LIMPIO 0 % | 0,000 | 3,850 | 0,000 | 0,900 | – |
| Tanque AGUAS NEGRAS 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque AGUAS GRISES 0 % | 0,000 | 11,600 | 0,000 | 0,000 | – |
| Tanque ACEITE SUCIO 0 % | 0,000 | 3,850 | 0,000 | 0,900 | – |
| Tanque SENTINAS LODOS 0 % | 0,000 | 9,100 | 0,000 | 0,000 | – |
| **TOTAL (Δ)** | **27,642** | **8,726** | **0,000** | **1,818** | **0,000** |

TABLA|Condición C7: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 27,642 t | Calado medio T | 0,894 m |
| LCG (x) | 8,726 m | Calado en Ppp / Ppr | 0,846 / 0,942 m |
| TCG (y) | 0,0001 m | Asiento (+ popa) | -9,6 cm |
| KG (sólido) | 1,818 m | KMt (con asiento) | 4,090 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,272 m |
| KG virtual (KGv) | 1,818 m | GM corregido GMc = KMt − KGv | 2,272 m |
| Escora estática | 0,00° | Francobordo en Ppr | 2108 mm (≥ 1 692,5) |
| θ borde de cubierta | 33,7° | θf (abertura no estanca más baja) | 86,1° |
| GM por pendiente de GZ (control) | 2,273 m | Diferencia con GMc | 0,04 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición C7: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,272 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,730 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,932 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2273 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1428 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3701 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 4,7°; a 0,1011, b 0,3096 m·rad (b/a 3,06) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 86,1°; borde de cubierta 33,7° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C7.png|13.5|Condición C7: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.9 Condición C8: superficie libre máxima
**Tipo:** PROPIA: verificación de superficie libre (no operativa). **Uso:** No se opera así: demuestra que la superficie libre de los tanques no cambia la conclusión.
TABLA|Condición C8: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 95 % | 1,769 | 3,841 | 2,307 | 1,362 | 0,185 |
| Tanque COMB BR 95 % | 1,769 | 3,841 | -2,307 | 1,362 | 0,185 |
| Tanque AGUA DULCE 63 % | 0,126 | 10,696 | 1,208 | 0,594 | 0,049 |
| Tanque ACEITE LIMPIO 5 % | 0,005 | 3,850 | -0,800 | 0,906 | 0,023 |
| Tanque AGUAS NEGRAS 95 % | 0,115 | 11,592 | -1,187 | 0,598 | 0,043 |
| Tanque AGUAS GRISES 95 % | 0,095 | 11,591 | 1,162 | 0,578 | 0,032 |
| Tanque ACEITE SUCIO 5 % | 0,005 | 3,850 | 0,800 | 0,906 | 0,023 |
| Tanque SENTINAS LODOS 36 % | 0,034 | 9,106 | 0,000 | 0,141 | 0,024 |
| **TOTAL (Δ)** | **32,372** | **8,237** | **0,004** | **1,797** | **0,563** |

TABLA|Condición C8: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 32,372 t | Calado medio T | 0,946 m |
| LCG (x) | 8,237 m | Calado en Ppp / Ppr | 0,973 / 0,919 m |
| TCG (y) | 0,0040 m | Asiento (+ popa) | +5,3 cm |
| KG (sólido) | 1,797 m | KMt (con asiento) | 4,472 m |
| Corrección por superficie libre | 0,0174 m | GM sólido | 2,675 m |
| KG virtual (KGv) | 1,815 m | GM corregido GMc = KMt − KGv | 2,658 m |
| Escora estática | 0,09° | Francobordo en Ppr | 2131 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,4° | θf (abertura no estanca más baja) | 77,4° |
| GM por pendiente de GZ (control) | 2,671 m | Diferencia con GMc | 0,49 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición C8: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,658 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,742 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,915 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2357 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1440 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3796 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 3,5°; a 0,1018, b 0,3459 m·rad (b/a 3,40) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 77,4°; borde de cubierta 32,4° | SÍ |

FIG|entregables/C1/informe/figuras/gz_C8.png|13.5|Condición C8: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.10 Condición E2-C1: embarco por el costado, 4 prácticos (sobre plena carga)
**Tipo:** PROPIA (Ord. 4-17 4.4). **Uso:** Embarco por el costado: 4 prácticos esperando en el borde de proa (base plena carga).
TABLA|Condición E2-C1: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Descuento: prácticos que dejan su butaca (4 × 0,095 t) | -0,380 | 8,710 | -0,000 | 3,750 | – |
| Prácticos de pie en el borde (4 × 0,095 t) | 0,380 | 14,900 | 2,237 | 3,548 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 100 % | 1,862 | 3,841 | 2,310 | 1,385 | – |
| Tanque COMB BR 100 % | 1,862 | 3,841 | -2,310 | 1,385 | – |
| Tanque AGUA DULCE 100 % | 0,200 | 10,697 | 1,261 | 0,657 | – |
| Tanque ACEITE LIMPIO 100 % | 0,107 | 3,850 | -0,800 | 1,029 | – |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **32,908** | **8,264** | **0,033** | **1,785** | **0,000** |

TABLA|Condición E2-C1: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 32,908 t | Calado medio T | 0,954 m |
| LCG (x) | 8,264 m | Calado en Ppp / Ppr | 0,974 / 0,934 m |
| TCG (y) | 0,0328 m | Asiento (+ popa) | +4,0 cm |
| KG (sólido) | 1,785 m | KMt (con asiento) | 4,465 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,681 m |
| KG virtual (KGv) | 1,785 m | GM corregido GMc = KMt − KGv | 2,681 m |
| Escora estática | 0,70° | Francobordo en Ppr | 2116 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,2° | θf (abertura no estanca más baja) | 76,9° |
| GM por pendiente de GZ (control) | 2,694 m | Diferencia con GMc | 0,48 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición E2-C1: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,681 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,754 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 45° (GZmax 0,930 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2388 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1465 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3852 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 76,9°; borde de cubierta 32,2° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 0,70° (borde se sumerge a 32,2°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_E2-C1.png|13.5|Condición E2-C1: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.11 Condición E2-C5: embarco por el costado, 4 prácticos (sobre llegada)
**Tipo:** PROPIA (Ord. 4-17 4.4). **Uso:** Embarco por el costado: 4 prácticos esperando en el borde de proa (base llegada).
TABLA|Condición E2-C5: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Descuento: prácticos que dejan su butaca (4 × 0,095 t) | -0,380 | 8,710 | -0,000 | 3,750 | – |
| Prácticos de pie en el borde (4 × 0,095 t) | 0,380 | 14,900 | 2,237 | 3,548 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **29,235** | **8,764** | **0,032** | **1,835** | **0,176** |

TABLA|Condición E2-C5: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 29,235 t | Calado medio T | 0,919 m |
| LCG (x) | 8,764 m | Calado en Ppp / Ppr | 0,858 / 0,980 m |
| TCG (y) | 0,0316 m | Asiento (+ popa) | -12,2 cm |
| KG (sólido) | 1,835 m | KMt (con asiento) | 4,110 m |
| Corrección por superficie libre | 0,0060 m | GM sólido | 2,275 m |
| KG virtual (KGv) | 1,841 m | GM corregido GMc = KMt − KGv | 2,269 m |
| Escora estática | 0,79° | Francobordo en Ppr | 2070 mm (≥ 1 692,5) |
| θ borde de cubierta | 33,0° | θf (abertura no estanca más baja) | 84,4° |
| GM por pendiente de GZ (control) | 2,270 m | Diferencia con GMc | 0,04 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición E2-C5: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,269 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,713 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,898 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2227 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1393 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3620 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 84,4°; borde de cubierta 33,0° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 0,80° (borde se sumerge a 33,0°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_E2-C5.png|13.5|Condición E2-C5: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.12 Condición E3-C5: embarco extremo, 8 prácticos juntos en el borde
**Tipo:** PROPIA: límite extremo, NO es una maniobra normal. **Uso:** Los 8 prácticos juntos en el borde de proa de una banda: muestra que aun así hay estabilidad de sobra.
TABLA|Condición E3-C5: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Descuento: prácticos que dejan su butaca (8 × 0,095 t) | -0,760 | 9,270 | -0,000 | 3,750 | – |
| Prácticos de pie en el borde (8 × 0,095 t) | 0,760 | 15,088 | 2,199 | 3,559 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **29,235** | **8,835** | **0,060** | **1,833** | **0,176** |

TABLA|Condición E3-C5: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 29,235 t | Calado medio T | 0,921 m |
| LCG (x) | 8,835 m | Calado en Ppp / Ppr | 0,847 / 0,995 m |
| TCG (y) | 0,0597 m | Asiento (+ popa) | -14,7 cm |
| KG (sólido) | 1,833 m | KMt (con asiento) | 4,074 m |
| Corrección por superficie libre | 0,0060 m | GM sólido | 2,241 m |
| KG virtual (KGv) | 1,839 m | GM corregido GMc = KMt − KGv | 2,235 m |
| Escora estática | 1,52° | Francobordo en Ppr | 2055 mm (≥ 1 692,5) |
| θ borde de cubierta | 33,0° | θf (abertura no estanca más baja) | 84,8° |
| GM por pendiente de GZ (control) | 2,236 m | Diferencia con GMc | 0,04 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición E3-C5: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,235 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,711 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,896 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2214 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1389 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3604 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 84,8°; borde de cubierta 33,0° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 1,53° (borde se sumerge a 33,0°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_E3-C5.png|13.5|Condición E3-C5: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.13 Condición E4-C5: desembarco por popa, 4 prácticos
**Tipo:** PROPIA (Ord. 4-17 4.4.2.3). **Uso:** Desembarco por la popa-costado con 4 prácticos en el borde de popa.
TABLA|Condición E4-C5: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Descuento: prácticos que dejan su butaca (4 × 0,095 t) | -0,380 | 8,710 | -0,000 | 3,750 | – |
| Prácticos de pie en el borde (4 × 0,095 t) | 0,380 | 1,550 | 2,472 | 3,418 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **29,235** | **8,591** | **0,035** | **1,833** | **0,176** |

TABLA|Condición E4-C5: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 29,235 t | Calado medio T | 0,914 m |
| LCG (x) | 8,591 m | Calado en Ppp / Ppr | 0,884 / 0,943 m |
| TCG (y) | 0,0346 m | Asiento (+ popa) | -5,9 cm |
| KG (sólido) | 1,833 m | KMt (con asiento) | 4,203 m |
| Corrección por superficie libre | 0,0060 m | GM sólido | 2,369 m |
| KG virtual (KGv) | 1,839 m | GM corregido GMc = KMt − KGv | 2,363 m |
| Escora estática | 0,84° | Francobordo en Ppr | 2107 mm (≥ 1 692,5) |
| θ borde de cubierta | 33,2° | θf (abertura no estanca más baja) | 83,3° |
| GM por pendiente de GZ (control) | 2,364 m | Diferencia con GMc | 0,04 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición E4-C5: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,363 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,721 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,909 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2267 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1408 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3675 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 83,3°; borde de cubierta 33,2° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 0,84° (borde se sumerge a 33,2°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_E4-C5.png|13.5|Condición E4-C5: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.14 Condición H1-C5: hombre al agua
**Tipo:** PROPIA (Ord. 4-17 6.1.1). **Uso:** Recuperar a un hombre al agua con el brazo articulado (0,12 t izadas).
TABLA|Condición H1-C5: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,005 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 10 % | 0,186 | 3,915 | 2,115 | 0,928 | 0,075 |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 10 % | 0,020 | 10,693 | 1,023 | 0,453 | 0,003 |
| Tanque ACEITE LIMPIO 10 % | 0,011 | 3,850 | -0,800 | 0,913 | 0,023 |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| +hombre al agua (izado) 0,12 t [EST] | 0,120 | 3,000 | 3,200 | 3,300 | – |
| **TOTAL (Δ)** | **29,355** | **8,661** | **0,016** | **1,844** | **0,176** |

TABLA|Condición H1-C5: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 29,355 t | Calado medio T | 0,918 m |
| LCG (x) | 8,661 m | Calado en Ppp / Ppr | 0,875 / 0,960 m |
| TCG (y) | 0,0156 m | Asiento (+ popa) | -8,5 cm |
| KG (sólido) | 1,844 m | KMt (con asiento) | 4,169 m |
| Corrección por superficie libre | 0,0060 m | GM sólido | 2,325 m |
| KG virtual (KGv) | 1,850 m | GM corregido GMc = KMt − KGv | 2,319 m |
| Escora estática | 0,38° | Francobordo en Ppr | 2090 mm (≥ 1 692,5) |
| θ borde de cubierta | 33,1° | θf (abertura no estanca más baja) | 83,6° |
| GM por pendiente de GZ (control) | 2,319 m | Diferencia con GMc | 0,00 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición H1-C5: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,319 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,713 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,897 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2237 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1391 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3629 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 83,6°; borde de cubierta 33,1° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 0,39° (borde se sumerge a 33,1°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_H1-C5.png|13.5|Condición H1-C5: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

PAGEBREAK
## 7.15 Condición I1: combustible desparejo (PROHIBIDA)
**Tipo:** PROHIBIDA: ejemplo de lo que NO hay que hacer. **Uso:** Consumir solo de un tanque de combustible (estribor 100 %, babor 10 %): muestra la escora permanente que se genera.
TABLA|Condición I1: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| Equipos de seguridad removibles | 0,275 | 15,000 | 0,000 | 2,951 | – |
| Personas y equipaje (11) [agregado v13] | 1,015 | 9,900 | 0,000 | 3,750 | – |
| Viveres | 0,050 | 13,200 | 0,000 | 1,000 | – |
| Tanque COMB ES 100 % | 1,862 | 3,841 | 2,310 | 1,385 | – |
| Tanque COMB BR 10 % | 0,186 | 3,915 | -2,115 | 0,928 | 0,075 |
| Tanque AGUA DULCE 100 % | 0,200 | 10,697 | 1,261 | 0,657 | – |
| Tanque ACEITE LIMPIO 100 % | 0,107 | 3,850 | -0,800 | 1,029 | – |
| Tanque AGUAS NEGRAS 100 % | 0,121 | 11,592 | -1,194 | 0,604 | – |
| Tanque AGUAS GRISES 100 % | 0,100 | 11,591 | 1,169 | 0,584 | – |
| Tanque ACEITE SUCIO 100 % | 0,108 | 3,850 | 0,800 | 1,029 | – |
| Tanque SENTINAS LODOS 100 % | 0,095 | 9,102 | 0,000 | 0,217 | – |
| **TOTAL (Δ)** | **31,232** | **8,427** | **0,132** | **1,806** | **0,075** |

TABLA|Condición I1: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 31,232 t | Calado medio T | 0,937 m |
| LCG (x) | 8,427 m | Calado en Ppp / Ppr | 0,931 / 0,943 m |
| TCG (y) | 0,1324 m | Asiento (+ popa) | -1,2 cm |
| KG (sólido) | 1,806 m | KMt (con asiento) | 4,338 m |
| Corrección por superficie libre | 0,0024 m | GM sólido | 2,532 m |
| KG virtual (KGv) | 1,808 m | GM corregido GMc = KMt − KGv | 2,530 m |
| Escora estática | 2,99° | Francobordo en Ppr | 2107 mm (≥ 1 692,5) |
| θ borde de cubierta | 32,6° | θf (abertura no estanca más baja) | 80,0° |
| GM por pendiente de GZ (control) | 2,534 m | Diferencia con GMc | 0,16 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. 
TABLA|Condición I1: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,530 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,739 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 46° (GZmax 0,921 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2333 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1439 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3773 m·rad | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 80,0°; borde de cubierta 32,6° | SÍ |
| K9 | Escora estática por personas o izado | ≤ 5° y borde sin sumergir (criterio propio) | 3,03° (borde se sumerge a 32,6°) | SÍ |

FIG|entregables/C1/informe/figuras/gz_I1.png|13.5|Condición I1: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

**Esta condición está prohibida.** Aunque cumple todos los criterios (escora de 3,0° ≤ 5°), una lancha con 3° de escora permanente por combustible desparejo es una condición operativa mal gestionada: consumo alternado obligatorio (sección 4.2).
PAGEBREAK
## 7.16 Condición L0: buque en rosca (referencia)
**Tipo:** REFERENCIA (no operativa). **Uso:** Buque en rosca: punto de partida de todas las planillas.
TABLA|Condición L0: detalle de pesos y centros de gravedad
| Ítem | Peso [t] | x [m] | y [m] | z [m] | ρ·iT [t·m] |
|---|---|---|---|---|---|
| Buque en rosca (casco, máquinas, sistemas, habilitación, margen 15 %) | 27,112 | 8,633 | 0,000 | 1,788 | – |
| **TOTAL (Δ)** | **27,112** | **8,633** | **0,000** | **1,788** | **0,000** |

TABLA|Condición L0: parámetros hidrostáticos
| Parámetro | Valor | Parámetro | Valor |
|---|---|---|---|
| Desplazamiento Δ | 27,112 t | Calado medio T | 0,883 m |
| LCG (x) | 8,633 m | Calado en Ppp / Ppr | 0,854 / 0,913 m |
| TCG (y) | 0,0001 m | Asiento (+ popa) | -5,9 cm |
| KG (sólido) | 1,788 m | KMt (con asiento) | 4,121 m |
| Corrección por superficie libre | 0,0000 m | GM sólido | 2,333 m |
| KG virtual (KGv) | 1,788 m | GM corregido GMc = KMt − KGv | 2,333 m |
| Escora estática | 0,00° | Francobordo en Ppr | 2137 mm (≥ 1 692,5) |
| θ borde de cubierta | 34,0° | θf (abertura no estanca más baja) | 86,2° |
| GM por pendiente de GZ (control) | 2,334 m | Diferencia con GMc | 0,04 % (límite ±1 %) |

NOTA|GMc = KMt − KGv (KMt del programa propio con asiento libre) es el valor canónico de las hojas, los ejemplos y la tabla 7.1; el GM por pendiente de GZ (ajuste de 1° a 3°) incluye el cambio de asiento con la escora y difiere hasta ±1 %: es solo un control. Sin superficie libre, GM sólido y corregido coinciden.
TABLA|Condición L0: verificación de los criterios (valor exigido y valor obtenido)
| Nº | Criterio | Exigido | Obtenido | Cumple |
|---|---|---|---|---|
| K1 | GM corregida por superficie libre | ≥ 0,15 m | 2,333 m | SÍ |
| K2 | GZ a 30° | ≥ 0,20 m | 0,750 m | SÍ |
| K3 | Ángulo del GZ máximo | ≥ 15° (HSC; IS 25° informativo) | 47° (GZmax 0,964 m) | SÍ |
| K4 | Área bajo GZ de 0 a 30° | ≥ 0,055 m·rad | 0,2336 m·rad | SÍ |
| K5 | Área bajo GZ de 30° a 40° | ≥ 0,030 m·rad | 0,1468 m·rad | SÍ |
| K6 | Área bajo GZ de 0 a 40° (IS Code) | ≥ 0,090 m·rad | 0,3804 m·rad | SÍ |
| K7 | Criterio meteorológico | φ0 ≤ 16° y b ≥ a | φ0 4,6°; a 0,1038, b 0,3200 m·rad (b/a 3,08) | SÍ |
| K8 | Ángulo de inundación θf | ≥ 40° (margen propio) | θf 86,2°; borde de cubierta 34,0° | SÍ |

FIG|entregables/C1/informe/figuras/gz_L0.png|13.5|Condición L0: curva de brazos adrizantes (variante A, libre trimado, KG virtual).

La rosca incluye el margen de diseño de 15 % (3,54 t en la condición L0 de C0) como si fuera peso real; en el buque real, el peso medido en la prueba de inclinación lo reemplaza.
## 7.17 Síntesis de las curvas de brazos adrizantes
FIG|entregables/C1/informe/figuras/gz_todas.png|14.5|Curvas GZ de las condiciones reglamentarias y críticas: todas superan por mucho el mínimo de 0,20 m a 30°.

TABLA#margenes|Márgenes mínimos entre las 17 condiciones de operación (variante A)
| Criterio | Peor valor obtenido | Exigido |
|---|---|---|
| K1 | 2,235 m (E3-C5) | 0,15 m |
| K2 | 0,711 m (E3-C5) | 0,20 m |
| K3 | 45° (C1) | 15° |
| K4 | 0,2214 m·rad (E3-C5) | 0,055 |
| K5 | 0,1389 m·rad (E3-C5) | 0,030 |
| K6 | 0,3604 m·rad (E3-C5) | 0,090 |
| K8 | 76,4° (C1) | 40° |
| K9 | 1,53° (E3-C5) | 5° |
| K7 | b/a ≥ 3,06 (C7); φ0 ≤ 4,7° (operativas) | b/a ≥ 1; φ0 ≤ 16° |

**Sensibilidad del criterio meteorológico (K7), rotulada como tal, no como margen normativo.** El balance φ1 = 15° es el del HSC sin ensayos. La relación b/a vale 1 recién con φ1 = 33° (C1), 30,5° (C5) y 30° (C7): la verificación resiste un balance dos veces mayor. Con una presión de viento doble (1 008 Pa) la relación b/a baja a 1,55 (C1), 1,10 (C5), 1,01 (C7) y 0,97 (E3-C5, no cumpliría): el margen equivale a unas dos veces la presión de viento adoptada.

# 8. Curva de KG límite y regla operativa (consigna 6j)
El **KG límite** es el mayor KG virtual con el que se cumplen todos los criterios para cada desplazamiento (se resolvió por bisección con el programa propio, en cada nodo de la tabla 9.2). **Manda siempre el criterio meteorológico K7**; los demás criterios (K1 a K6) permiten un KG de 2,87 m o más. El KG límite baja a medida que el LCG se corre a proa del LCB (−0,05 m por cada 0,4 m) y en agua dulce (−0,004 m): por eso la tabla 8.1 da el **KG límite seguro**, el menor de la rejilla LCG 8,0–8,8 m y ρ 1,000–1,025, independiente del LCG y de la densidad. La versión anterior de la tabla (LCG = LCB, solo mar) era 0,021–0,028 m menos conservadora. El KGv de la condición debe quedar **0,10 m por debajo** del límite seguro (resguardo).
FIG|entregables/C1/informe/figuras/kg_limite.png|14.5|KG límite seguro y KG virtual operativo máximo en función del desplazamiento (Δ 26–34 t de uso; 24 y 36 t informativos). La zona celeste es la permitida; el resguardo operativo es 0,10 m.

TABLA#kglim|KG límite seguro, KGv máximo operativo y GMc mínimo según el LCG (cumplir una de las dos condiciones: KGv ≤ KGv máx, o GMc ≥ 2,15 m)
| Δ [t] | KG límite anterior (LCG = LCB) [m] | KG límite seguro [m] | KGv máx operativo = límite − 0,10 [m] | GMc mín. LCG 8,0 | LCG 8,2 | LCG 8,4 | LCG 8,6 | LCG 8,8 |
|---|---|---|---|---|---|---|---|---|
| 24 (inf.) | 2,422 | 2,401 | **2,301** | – | – | – | – | – |
| 26 | 2,470 | 2,447 | **2,347** | 2,065 | 1,959 | 1,857 | 1,755 | 1,660 |
| 27 | 2,490 | 2,468 | **2,368** | 2,088 | 1,978 | 1,872 | 1,767 | 1,669 |
| 28 | 2,510 | 2,487 | **2,387** | 2,107 | 1,994 | 1,885 | 1,780 | 1,676 |
| 29 | 2,528 | 2,504 | **2,404** | 2,125 | 2,008 | 1,896 | 1,788 | 1,682 |
| 30 | 2,545 | 2,520 | **2,420** | 2,140 | 2,020 | 1,905 | 1,795 | 1,690 |
| 31 | 2,560 | 2,536 | **2,436** | 2,152 | 2,030 | 1,913 | 1,801 | 1,694 |
| 32 | 2,575 | 2,550 | **2,450** | 2,162 | 2,038 | 1,919 | 1,805 | 1,696 |
| 33 | 2,589 | 2,563 | **2,463** | 2,169 | 2,043 | 1,923 | 1,808 | 1,698 |
| 34 | 2,602 | 2,575 | **2,475** | 2,174 | 2,047 | 1,926 | 1,809 | 1,699 |
| 36 (inf.) | 2,625 | 2,597 | **2,497** | – | – | – | – | – |

NOTA|Rango de uso de la regla: Δ de 26 a 34 t y LCG de 8,0 a 8,8 m (24 y 36 t son informativos; más allá de 36 t el KMt baja porque el pantoque se sumerge). KGv máx = KG límite seguro − 0,10 m. Las columnas de GMc mínimo son KMt (tabla 9.2) − KGv máx para cada LCG de la planilla: la regla (a) GMc ≥ 2,15 m es la más exigente de todas (cubre cualquier LCG del rango); si el LCG de la planilla es más a popa, el GMc mínimo de esta tabla es menor y también es válido. Valores de 40 a 69 t, solo informativos, están en `modelo/kg_critico.csv`.
**Margen:** el KG virtual operativo máximo de las condiciones operativas es 1,850 m (H1-C5); el KGv máximo operativo a 29 t es 2,404 m: el KG puede subir ≈ 0,56 m (≈ 30 %) antes de incumplir la regla (margen mínimo 0,560 m entre las condiciones operativas; con la regla de GMc, margen ≥ 0,10 m, 0,138 m en C7 y 0,176 m en C5). Con una incertidumbre del peso en rosca de +0,20 m en KG (banda de C0) se mantiene GM ≥ 2,0 m. Las condiciones del cuadernillo cumplen las dos condiciones: GMc 2,235 m (E3-C5, no operativa, LCG 8,835 m, 0,035 m fuera del rango de LCG) a 2,753 m ≥ 2,15 m.

# 9. Curvas hidrostáticas y tablas de valores (consigna 6k)
## 9.1 Hidrostáticas a asiento 0
FIG|entregables/C1/informe/figuras/hidrostaticas.png|15.0|Curvas hidrostáticas del casco moldeado a asiento 0 (programa propio).

TABLA#hidro|Tabla de hidrostáticas, asiento 0, agua de mar (ρ = 1,025 t/m³)
| T [m] | Δ [t] | Δ con forro y ap. [t] [EST] | LCB [m] | KB [m] | Awp [m²] | LCF [m] | KMt [m] | KML [m] | TPC [t/cm] | MTC [t·m/cm] |
|---|---|---|---|---|---|---|---|---|---|---|
| 0,50 | 7,03 | 7,25 | 9,147 | 0,361 | 34,41 | 8,497 | 2,355 | 95,9 | 0,353 | 0,344 |
| 0,55 | 8,91 | 9,16 | 8,999 | 0,395 | 39,09 | 8,407 | 2,629 | 88,7 | 0,401 | 0,404 |
| 0,60 | 11,03 | 11,32 | 8,879 | 0,430 | 43,77 | 8,340 | 2,907 | 82,4 | 0,449 | 0,464 |
| 0,65 | 13,40 | 13,71 | 8,779 | 0,465 | 48,47 | 8,288 | 3,189 | 76,7 | 0,497 | 0,524 |
| 0,70 | 16,00 | 16,36 | 8,695 | 0,499 | 53,21 | 8,245 | 3,473 | 71,9 | 0,545 | 0,586 |
| 0,75 | 18,85 | 19,25 | 8,624 | 0,533 | 57,74 | 8,194 | 3,736 | 67,2 | 0,592 | 0,644 |
| 0,80 | 21,91 | 22,36 | 8,559 | 0,567 | 61,87 | 8,121 | 3,947 | 62,7 | 0,634 | 0,698 |
| 0,85 | 25,18 | 25,67 | 8,497 | 0,601 | 65,71 | 8,043 | 4,122 | 58,6 | 0,674 | 0,749 |
| 0,90 | 28,65 | 29,19 | 8,436 | 0,634 | 69,36 | 7,958 | 4,270 | 55,2 | 0,711 | 0,802 |
| 0,95 | 32,29 | 32,88 | 8,378 | 0,667 | 72,68 | 7,886 | 4,386 | 52,1 | 0,745 | 0,852 |
| 1,00 | 36,09 | 36,74 | 8,323 | 0,699 | 75,73 | 7,820 | 4,471 | 49,4 | 0,776 | 0,902 |
| 1,05 | 40,04 | 40,75 | 8,270 | 0,731 | 78,30 | 7,768 | 4,482 | 47,0 | 0,803 | 0,951 |
| 1,10 | 44,09 | 44,85 | 8,226 | 0,763 | 79,42 | 7,809 | 4,272 | 44,0 | 0,814 | 0,979 |
| 1,15 | 48,18 | 49,01 | 8,193 | 0,794 | 80,36 | 7,865 | 4,074 | 41,3 | 0,824 | 1,001 |
| 1,20 | 52,32 | 53,21 | 8,169 | 0,824 | 81,29 | 7,918 | 3,910 | 39,0 | 0,833 | 1,024 |
| 1,25 | 56,52 | 57,46 | 8,152 | 0,854 | 82,30 | 7,962 | 3,777 | 37,0 | 0,844 | 1,049 |
| 1,30 | 60,76 | 61,77 | 8,141 | 0,883 | 83,22 | 8,012 | 3,662 | 35,2 | 0,853 | 1,070 |

NOTA|Para agua dulce (ρ = 1,000), el mismo volumen pesa 0,9756 Δ (sección 3.4). El KMt máximo (4,48 m) ocurre cerca de T = 1,05 m, cuando el pantoque se sumerge. La tabla completa con asientos de −0,5° a +0,5° está en `modelo/hidrostaticas_motor.csv`. Las posiciones LCB y LCF se miden desde Ppp.
## 9.2 Calados con libre trimado en función de Δ y LCG
Esta es la tabla que se usa en la planilla (sección 6.2): dado el desplazamiento y la posición longitudinal del centro de gravedad, da el calado medio, los calados en las perpendiculares, el asiento y el KMt, ya con el libre trimado.
TABLA#calados|Calados, asiento y KMt con libre trimado (Δ y LCG)
| Δ [t] | LCG [m] | T medio [m] | Tpp [m] | Tpr [m] | Asiento [cm] (+ popa) | KMt [m] |
|---|---|---|---|---|---|---|
| 26 | 8,0 | 0,846 | 0,928 | 0,764 | +16,4 | 4,412 |
| 26 | 8,2 | 0,853 | 0,901 | 0,805 | +9,6 | 4,306 |
| 26 | 8,4 | 0,860 | 0,874 | 0,846 | +2,8 | 4,204 |
| 26 | 8,6 | 0,866 | 0,845 | 0,886 | -4,0 | 4,102 |
| 26 | 8,8 | 0,871 | 0,817 | 0,925 | -10,9 | 4,007 |
| 27 | 8,0 | 0,861 | 0,942 | 0,780 | +16,1 | 4,455 |
| 27 | 8,2 | 0,868 | 0,914 | 0,822 | +9,2 | 4,345 |
| 27 | 8,4 | 0,875 | 0,886 | 0,863 | +2,2 | 4,239 |
| 27 | 8,6 | 0,881 | 0,857 | 0,904 | -4,7 | 4,134 |
| 27 | 8,8 | 0,886 | 0,828 | 0,945 | -11,7 | 4,036 |
| 28 | 8,0 | 0,875 | 0,955 | 0,796 | +15,8 | 4,494 |
| 28 | 8,2 | 0,883 | 0,926 | 0,839 | +8,7 | 4,381 |
| 28 | 8,4 | 0,889 | 0,898 | 0,881 | +1,7 | 4,271 |
| 28 | 8,6 | 0,896 | 0,869 | 0,923 | -5,4 | 4,166 |
| 28 | 8,8 | 0,902 | 0,839 | 0,964 | -12,5 | 4,063 |
| 29 | 8,0 | 0,890 | 0,967 | 0,812 | +15,5 | 4,529 |
| 29 | 8,2 | 0,897 | 0,939 | 0,856 | +8,3 | 4,412 |
| 29 | 8,4 | 0,904 | 0,909 | 0,898 | +1,1 | 4,300 |
| 29 | 8,6 | 0,910 | 0,880 | 0,941 | -6,1 | 4,192 |
| 29 | 8,8 | 0,917 | 0,850 | 0,983 | -13,3 | 4,086 |
| 30 | 8,0 | 0,904 | 0,980 | 0,828 | +15,2 | 4,560 |
| 30 | 8,2 | 0,911 | 0,951 | 0,872 | +7,8 | 4,440 |
| 30 | 8,4 | 0,918 | 0,921 | 0,916 | +0,5 | 4,325 |
| 30 | 8,6 | 0,925 | 0,891 | 0,959 | -6,8 | 4,215 |
| 30 | 8,8 | 0,931 | 0,861 | 1,002 | -14,1 | 4,110 |
| 31 | 8,0 | 0,918 | 0,992 | 0,844 | +14,8 | 4,587 |
| 31 | 8,2 | 0,925 | 0,962 | 0,889 | +7,4 | 4,465 |
| 31 | 8,4 | 0,933 | 0,932 | 0,933 | -0,1 | 4,348 |
| 31 | 8,6 | 0,940 | 0,902 | 0,977 | -7,5 | 4,236 |
| 31 | 8,8 | 0,946 | 0,871 | 1,020 | -14,9 | 4,129 |
| 32 | 8,0 | 0,932 | 1,004 | 0,859 | +14,5 | 4,611 |
| 32 | 8,2 | 0,939 | 0,974 | 0,905 | +6,9 | 4,487 |
| 32 | 8,4 | 0,947 | 0,944 | 0,950 | -0,7 | 4,368 |
| 32 | 8,6 | 0,954 | 0,913 | 0,995 | -8,2 | 4,255 |
| 32 | 8,8 | 0,960 | 0,882 | 1,039 | -15,7 | 4,146 |
| 33 | 8,0 | 0,945 | 1,016 | 0,875 | +14,1 | 4,632 |
| 33 | 8,2 | 0,953 | 0,985 | 0,921 | +6,4 | 4,506 |
| 33 | 8,4 | 0,961 | 0,955 | 0,967 | -1,2 | 4,386 |
| 33 | 8,6 | 0,968 | 0,923 | 1,012 | -8,9 | 4,271 |
| 33 | 8,8 | 0,975 | 0,892 | 1,057 | -16,6 | 4,161 |
| 34 | 8,0 | 0,959 | 1,028 | 0,890 | +13,7 | 4,649 |
| 34 | 8,2 | 0,967 | 0,997 | 0,937 | +5,9 | 4,522 |
| 34 | 8,4 | 0,975 | 0,965 | 0,984 | -1,8 | 4,401 |
| 34 | 8,6 | 0,982 | 0,934 | 1,030 | -9,6 | 4,284 |
| 34 | 8,8 | 0,989 | 0,902 | 1,075 | -17,4 | 4,174 |


# 10. Curvas cruzadas (consigna 6l)
Las curvas cruzadas dan **KN** (el brazo de la fuerza de flotación respecto del punto K de la quilla) para cada desplazamiento y ángulo de escora, con libre trimado y LCG igual al LCB adrizado con asiento 0. **GZ = KN − KGv · sen φ − TCG · cos φ.** Para las condiciones de carga de la sección 7 se usó el GZ directo con el LCG exacto de cada condición, no esta tabla: KN a 30° y 40° varía unos 0,05 y 0,06 m (3 %) entre LCG de 8,0 y 9,2 m.
FIG|entregables/C1/informe/figuras/kn_cruzadas.png|14.5|Curvas cruzadas KN(φ) para desplazamientos de 24 a 69 t.

TABLA#kn|Curvas cruzadas KN [m]: desplazamiento y ángulo de escora
| Δ [t] | LCG [m] | 5° | 10° | 15° | 20° | 25° | 30° | 40° | 50° | 60° | 70° | 80° | 90° |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24 | 8,518 | 0,354 | 0,677 | 0,955 | 1,204 | 1,436 | 1,661 | 2,097 | 2,360 | 2,405 | 2,308 | 2,108 | 1,829 |
| 26 | 8,482 | 0,360 | 0,680 | 0,955 | 1,202 | 1,432 | 1,655 | 2,087 | 2,342 | 2,386 | 2,290 | 2,093 | 1,818 |
| 28 | 8,447 | 0,365 | 0,682 | 0,954 | 1,199 | 1,428 | 1,650 | 2,077 | 2,324 | 2,367 | 2,272 | 2,079 | 1,807 |
| 30 | 8,414 | 0,368 | 0,682 | 0,953 | 1,197 | 1,425 | 1,646 | 2,067 | 2,305 | 2,348 | 2,255 | 2,065 | 1,797 |
| 32 | 8,383 | 0,369 | 0,682 | 0,952 | 1,195 | 1,423 | 1,644 | 2,056 | 2,285 | 2,329 | 2,238 | 2,051 | 1,788 |
| 34 | 8,353 | 0,369 | 0,680 | 0,950 | 1,193 | 1,421 | 1,642 | 2,044 | 2,265 | 2,309 | 2,221 | 2,038 | 1,779 |
| 36 | 8,324 | 0,368 | 0,678 | 0,948 | 1,191 | 1,419 | 1,640 | 2,033 | 2,245 | 2,290 | 2,205 | 2,025 | 1,770 |
| 40 | 8,271 | 0,363 | 0,673 | 0,943 | 1,188 | 1,416 | 1,639 | 2,009 | 2,205 | 2,251 | 2,172 | 2,000 | 1,754 |
| 45 | 8,217 | 0,355 | 0,664 | 0,936 | 1,183 | 1,414 | 1,637 | 1,977 | 2,155 | 2,203 | 2,132 | 1,970 | 1,735 |
| 50 | 8,181 | 0,344 | 0,653 | 0,927 | 1,177 | 1,412 | 1,633 | 1,945 | 2,107 | 2,154 | 2,092 | 1,941 | 1,718 |
| 55 | 8,158 | 0,333 | 0,642 | 0,918 | 1,172 | 1,410 | 1,624 | 1,913 | 2,062 | 2,106 | 2,054 | 1,913 | 1,703 |
| 60 | 8,142 | 0,322 | 0,630 | 0,909 | 1,166 | 1,408 | 1,611 | 1,880 | 2,019 | 2,061 | 2,016 | 1,886 | 1,688 |
| 69 | 8,131 | 0,305 | 0,610 | 0,893 | 1,156 | 1,395 | 1,578 | 1,821 | 1,947 | 1,986 | 1,950 | 1,840 | 1,663 |

NOTA|Ejemplo: con Δ = 30 t, KN a 30° = 1,197 m y a 40° = 1,646 m (a 90° la escora supera el ángulo de cubierta: valores solo para integrar). La tabla completa a 2,5° está en `modelo/kn_cruzadas.csv`.

# 11. Informe de la prueba de inclinación (virtual) (consigna 6m) (para la cátedra)
**Esta prueba es virtual.** No hay buque construido: se reproducen los pasos de la Ordenanza 2/16 (que se leyó completa) tomando como “buque real” la condición en rosca de C0 (27,112 t; LCG 8,633 m; KG 1,788 m), simulando las lecturas de los péndulos con el programa propio y recuperando el KG con el procedimiento de una prueba real. Los errores de los instrumentos son supuestos [EST]. La prueba es **obligatoria** para este buque (numeral cúbico ≈ 293–309 m³ > 50 m³; 2/16 2.1.1); la excepción de buque gemelo (2.1.2) no aplica a una primera unidad.
## 11.1 Datos generales (modelo de informe, Ord. 2/16)
TABLA#inc1|Información general
| Dato | Valor |
|---|---|
| Nombre / matrícula / tipo | [completar] / lancha de prácticos |
| Lugar y fecha de la prueba | [completar] (prueba virtual) |
| Condiciones de tiempo, mar y viento | calma (se asume cumplida la hidrometeorología, consigna 4a); en la prueba real se registran viento (dirección e intensidad), mar y corriente |
| Peso específico del agua | 1,025 t/m³ (a medir con densímetro en el lugar) |
| Profesional responsable / inspector | [completar] |
| Dimensiones | Lt 21,00 m; Lpp 19,50 m; B 6,00 m; D 2,45 m; asiento de proyecto +0,07 m (por popa) |

## 11.2 Condición de la prueba
La condición de prueba es la rosca más los ítems siguientes. Todos los tanques están vacíos y las sentinas secas (se supone toda la rosca instalada; faltantes = 0). La rosca de C0 incluye el margen de 15 % como si fuera un peso real: en una prueba real el peso medido lo reemplaza.
TABLA#inc2|Condición de la prueba: pesos y centros (peso de prueba en posición inicial)
| Ítem | Peso [t] | x [m] | y [m] | z [m] |
|---|---|---|---|---|
| Rosca (buque en prueba) | 27,112 | 8,633 | 0,000 | 1,788 |
| 3 tripulantes sentados en butacas | 0,255 | 11,16 | −1,15 a +1,18 | 3,75 |
| 3 técnicos de pie en cabina, fuera del hueco ESC_SM | 0,255 | 8,60 / 9,80 / 11,00 | +0,6 / −0,6 / 0 | 3,85 |
| Instrumentos, plomadas, tubo en U | 0,050 | 9,50 | 0,00 | 3,00 |
| 4 pesos de prueba de 0,687 t (certificados) | 2,748 | 3,00 (w1, w3) / 14,30 (w2, w4) | ver 11.4 | 2,79 / 2,92 |
| **Condición de prueba** | **30,420** | **8,667** | **−0,002** | **1,920** |

TABLA#inc3|Hidrostática de la condición de prueba
| Parámetro | Valor |
|---|---|
| Δ / calado medio | 30,420 t / 0,933 m (a Lw/2) |
| Asiento | −9,6 cm (por proa) |
| KMt / GM | 4,188 m / 2,268 m |
| Calados que se leerían en las marcas | popa (x 0,0) **0,885 m**; proa (x 16,0) **0,964 m**; Tpp 0,885; Tpr 0,981 m |
| Pesos sobrantes a retirar (sin pesos de prueba) | 0,560 t = 2,07 % de la rosca; pesos de prueba 2,748 t = 9,0 % de Δ |

## 11.3 Péndulos
TABLA#pend|Péndulos (Ord. 2/16: 3 recomendados, mínimo 2; deflexión de 15 cm o más a cada lado)
| Péndulo | Largo [m] | Ubicación | Observación |
|---|---|---|---|
| P1 | 4,60 | cabina (a definir con el arreglo) | verificar la altura libre entre piso de cabina y techo: **pendiente** |
| P2 | 3,90 | cabina (a definir) | ídem |
| P3 | 3,00 | cabina; mínimo recomendado de la 2/16 | deflexión de 18 cm a 3,5° |
| Tubo en U | 2,80 | control | no cuenta como péndulo |

El largo mínimo para 15 cm a 3,5° de escora es de 2,45 m. Con solo 2 péndulos de 2,45 m o más la prueba es válida; con 3 de 3 m o más, mejor. Los técnicos se ubican fuera del hueco de la escalera ESC_SM (|y| < 0,35 m, x 6,5–9,0 m) para dejar pasar los péndulos.
## 11.4 Pesos de prueba y secuencia de los 8 movimientos
La secuencia de la 2/16 (figura A1-4.3.2-1) lleva los momentos escorantes a las fracciones 0, 1/3, 1, 2/3, 0, 2/3, 1, 1/3, 0 del máximo a una y otra banda. Con 4 pesos de 0,687 t (w1 y w3 en x = 3,00 m, a popa; w2 y w4 en x = 14,30 m, a proa; posiciones iniciales y = −1,0, −2,0, +2,0, +1,0 m, suma 0) los movimientos son: (1) w1 de −1 a +1 m; (2) w2 de −2 a +2; (3) w1 de +1 a −1; (4) w2 de +2 a −2; (5) w3 de +2 a −2; (6) w4 de +1 a −1; (7) w3 de −2 a +2; (8) w4 de −1 a +1. Los pesos quedan a 2,0 m o menos de la crujía (la cubierta tiene 2,95–3,0 m de ancho útil). Momento máximo: 0,687 × 6 = 4,12 t·m.
TABLA#elong|Elongaciones esperadas de los péndulos en los 9 estados (0 a 8) [cm]
| Estado (movimiento) | Σ y [m] | Escora φ [°] | P1 (4,6 m) | P2 (3,9 m) | P3 (3,0 m) | Tubo U (2,8 m) |
|---|---|---|---|---|---|---|
| 0 inicial | 0,0 | -0,04 | -0,4 | -0,3 | -0,2 | -0,2 |
| 1 w1 (popa) -1.0->+1.0 | 2,0 | 1,10 | 8,8 | 7,5 | 5,7 | 5,4 |
| 2 w2 (proa) -2.0->+2.0 | 6,0 | 3,41 | 27,4 | 23,2 | 17,9 | 16,7 |
| 3 w1 (popa) +1.0->-1.0 | 4,0 | 2,24 | 18,0 | 15,3 | 11,8 | 11,0 |
| 4 w2 (proa) +2.0->-2.0 | 0,0 | -0,04 | -0,4 | -0,3 | -0,2 | -0,2 |
| 5 w3 (popa) +2.0->-2.0 | -4,0 | -2,33 | -18,8 | -15,9 | -12,2 | -11,4 |
| 6 w4 (proa) +1.0->-1.0 | -6,0 | -3,50 | -28,1 | -23,9 | -18,4 | -17,1 |
| 7 w3 (popa) -2.0->+2.0 | -2,0 | -1,19 | -9,5 | -8,1 | -6,2 | -5,8 |
| 8 w4 (proa) -1.0->+1.0 | 0,0 | -0,04 | -0,4 | -0,3 | -0,2 | -0,2 |

FIG|entregables/C1/informe/figuras/inclinacion_recta.png|11.5|Momento escorante vs tan φ: la recta del procedimiento de la 2/16 (R² = 0,999987, n = 9, φ de 0 a 3,5°; no es una regresión de diseño). Desvío máximo 0,29 % ≪ ±4 %.

**Chequeo contra la Ord. 2/16:** escora inicial 0,05° ≤ 0,5° (cumple); escora de 1,10° (1/3) a 3,41–3,50° (máximo) por banda, dentro de 1–4° (cumple); deflexión ≥ 15 cm en los tres péndulos (mínimo 18,4 cm en P3); 8 movimientos con la secuencia normalizada; recta dentro de ±4 % (desvío máximo 0,29 %); pesos y personas se restan para llegar a la rosca. La IACS Rec. 31 solo se usó como referencia (GM de prueba 2,27 m ≥ 0,20 m; asiento 9,6 cm).
## 11.5 Cálculo del KG y de la rosca
EQ|11.1|GM = W · y · cos φ / (Δ · tan φ) ,   KG = KM − GM
La fórmula lineal de la prueba (tan φ = M / (Δ·GM)) **sobrestima el KG en 17,8 mm** porque el KM crece con la escora (efecto de la escora finita; con costados verticales sería solo 6,6 mm). **Debe corregirse en el informe real**: restar 17,8 mm (usando el KN de Maxsurf o del programa propio) o calcular KG = (KN(φ) − TCG · cos φ) / sen φ para cada estado. Resultado de la inversión de la prueba virtual:
TABLA#inc5|Resultado de la prueba virtual y comparación con C0
| Magnitud | Prueba virtual | C0 v13 (estimado) | Diferencia |
|---|---|---|---|
| Δ en rosca | 27,112 t | 27,112 t | 0 |
| LCG en rosca | 8,633 m | 8,633 m | 0 |
| KG de prueba (sin corrección de escora finita) | 1,938 m (verdadero 1,920) | – | +17,8 mm |
| KG en rosca, sin corregir | 1,808 m | 1,788 m | +20,0 mm |
| **KG en rosca, corregido** | **1,790 m** | 1,788 m | **+2,2 mm** |

**Precisión (Monte Carlo, N = 20 000, semilla 20261206; errores de instrumentos [EST], sin ficha):** σ(GM) = 0,016 m (0,72 %); σ(KG de rosca) = 0,025 m (IC95 ±0,048 m; 1,4 %); σ(LCG de rosca) = 0,013 m (±0,026 m); σ(Δ de rosca) = 0,185 t (±0,36 t; 0,68 %). Dominan el Δ leído de los calados y la sustracción de los pesos de prueba (2,75 t con z de 2,8–2,9 m), no los péndulos. **La prueba, así diseñada, recupera KG y LCG de rosca con ±5 cm y ±3 cm, bien dentro del margen de C0 (+0,20 m en KG).** En una prueba real el resultado reemplaza al de C0 y las condiciones del cuadernillo se recalculan.
**Pendientes:** el modelo de informe completo (firmas de la Prefectura, hojas de péndulos, francobordos medidos) **[NV]**, la altura libre para colgar los péndulos de 4,6 y 3,9 m, y el estado de los tanques si no se pudiera vaciar el combustible (cambia la superficie libre).

# 12. Estabilidad con avería y compartimentado (HSC 2.6 y 2.15; verificación voluntaria) (para la cátedra)
**¿Se exige?** Por el texto leído del HSC Code, la avería **no es obligatoria** para esta lancha: el Código se aplica a viajes internacionales y a naves de carga de 500 GT o más (esta lancha tiene unos 44–55 GT [NV: fórmula del Convenio de Arqueo]); además tiene 11 personas (≤ 12 pasajeros). Es exigible solo si la Prefectura o la Ord. 1/16 3.5.1 equiparan la lancha a una nave HSC **[NV]**. Por prudencia y a pedido de la cátedra se **verifica de forma voluntaria** y los resultados se rotulan “cumple (voluntario)”.
**Hipótesis (HSC 2.6.7 a 2.6.10).** Con ∇ = 32,105 m³ (∇^{1/3} = 3,178 m): avería lateral de longitud 2,384 m, penetración 0,636 m y altura total, en cualquier punto del perímetro; proa y popa según 2.6.8; fondo con desgarro de 10,73 m desde proa o 3,85 m en cualquier lugar, penetración 0,127 m y ancho 0,318 m. Permeabilidades (2.6.2): máquinas 0,85; alojamiento 0,95; provisiones 0,60; espacio perdido 0,95; tanques 0,95 por (1 − llenado). Mamparos estancos BH1 a BH5 (x = 2,0; 5,5; 10,0; 14,0; 18,0 m): seis compartimentos E1 a E6. Un compartimento tocado se inunda entero (conservador); un mamparo dentro de la extensión se considera dañado. **12 grupos posibles de compartimentos inundados** (E1, E1+E2, E2, E2+E3, E3, E3+E4, E4, E4+E5, E5, E5+E6, E6 y E4+E5+E6 por la avería de fondo).
TABLA#averia|Resultados de la avería: valores extremos de los 36 casos de servicio (C1, C5, C7 × 12 grupos) y del calado de 1,10 m
| Magnitud | Exigido | C1, C5, C7 (36 casos) | T = 1,10 m (12 casos) |
|---|---|---|---|
| Inclinación total máxima (escora + asiento), HSC 2.15 | ≤ 15° (20° transitorio) | 4,6° | 5,1° |
| Gama de estabilidad residual (Anexo 8 sec. 2) | ≥ 15° desde el equilibrio | 44,6° (mínimo) | 30,5° |
| Área bajo GZ residual | ≥ 0,015 m·rad | 0,148 m·rad (mín.) | 0,158 |
| GZ residual máximo | ≥ M/Δ + 0,04 m: 0,110–0,123 m | 0,665 m (mín.) | 0,581 m |
| Francobordo positivo en el borde (2.6.12.3) | > 0 | 0,83 m (mín.) | 0,49 m |
| Escora de equilibrio máxima | – | 0,19° | – |

**Todos los casos cumplen (2.15 y Anexo 8 sec. 2).** Las escoras son casi nulas porque los compartimentos se inundan completos y simétricos (la escora es solo la del TCG). El peor caso es C5 con E4+E5+E6 (asiento 4,6° por proa) y C1 con E1+E2 (3,8° por popa, gama 44,6°, limitada por la inundación progresiva por la abertura más baja de la popa). **A T = 1,10 m (Δ 44 t) también cumple**: el compartimentado no limita el calado de francobordo.
**Hs post-avería (HSC 2.6.12.1: la flotación final debe quedar a 50 % de Hs por debajo de cualquier abertura por la que pueda entrar agua).** Con Hs = 4 m (Ord. 4-17 4.3.2; 50 % = 2,0 m) **no cumple, y no puede cumplir**: con la cubierta a 2,45–2,55 m y la lancha intacta a 0,95 m de calado, el franco libre ya es de 1,5 m, menor que 2,0 m. La regla del HSC está pensada para el Hs de la limitación operativa de la nave. Se calcula entonces el **Hs máximo admisible después de la avería**, igual a dos veces el margen mínimo flotación–abertura:
TABLA#hs|Hs admisible después de la avería (limitación operativa)
| Cálculo | Hs admisible | Hipótesis |
|---|---|---|
| Cálculo 2 (estabilidad): hipótesis intermedia del tanque lleno de E2 en la avería E1+E2 | 1,67–1,74 m | margen mínimo flotación–abertura 0,83–0,87 m (E4+E5+E6 y E1+E2) |
| Cálculo 1 (formas y compartimentado): cota superior de E1+E2 (tanque de combustible lleno excluido de la flotabilidad) | 1,39 m | Tpp 1,853 m contra boca de salida de gases a z 2,55 m |
| **Valor adoptado en este cuadernillo (conservador)** | **1,4 m** | citar el rango 1,4–1,7 m |

**Desacuerdo abierto (de 0,3 m).** El cálculo 1 (1,39 m) toma la cota superior del tratamiento del tanque lleno en E1+E2; el cálculo 2 (1,7 m) toma una hipótesis intermedia que queda dentro del rango 1,49–1,85 m de calado en popa. Ninguno cambia un solo veredicto de cumplimiento. Se adopta **1,4 m** hasta que se resuelva con la cátedra; la instrucción para el Capitán es **Hs ≤ 1,4 m y vuelta a puerto a velocidad reducida** después de una avería.
**Qué falta [NV]:** (1) etapas intermedias de inundación (Anexo 8 2.2: GZ máx ≥ 0,05 m y gama ≥ 7°) requieren tiempos y aberturas de comunicación: se evaluará en C2/C3 o en Maxsurf; (2) la altura de la zona vulnerable del fondo (figura HSC 2.6.8.1) no está en el texto, por lo que se tomó toda la altura (conservador); (3) la salida de gases (z ≥ 2,55 m con cuello de ganso) es propuesta y su masa (0,20–0,30 t [EST]) no está en la rosca de C0: queda dentro del margen del 15 %; (4) el cálculo de avería no se validó contra otro programa distinto; hubo una validación cruzada con un segundo cálculo propio (diferencias de Tpp ≤ 0,07 m en 5 de 6 casos).

# 13. Supuestos, datos no verificados y pendientes de la alumna
## 13.1 Qué falta para cerrar el cuadernillo
TABLA#pend13|Pendientes de la alumna / cátedra / Prefectura
| Nº | Pendiente | Efecto si cambia |
|---|---|---|
| 1 | **Texto completo de la Ordenanza 29/71** (arts. 2 y 8, definición de E, IRAM 4503): tamaño, color y ubicación definitiva de las marcas de calado y del nombre | solo el marcado; no cambia ninguna cifra de estabilidad |
| 2 | **Aprobación de la Prefectura del criterio alternativo de estabilidad** (Ord. 1/16 Ag. 2 1.2.2, eslora < 24 m): K1–K9 como están rotulados (K6 es del IS Code, K8 y K9 son propios) | si exigiera el IS 2.3 con tablas, está fuera de rango de validez |
| 3 | **Aprobación del apartamiento de la marca de francobordo** (HSC 2.9.2.1 y 5/03 4.4.2): marca única en x = 10,36 m; calado de asignación 0,950 m | posición del disco |
| 4 | Condiciones de carga mínimas de la Ord. 1/16 Ag. 1 3.4.1 (texto original) y 1/16 3.3.3 (pasaje, aglomeración) | podría pedir una condición adicional |
| 5 | ¿Se exige la avería (HSC 2.6/2.15; 1/16 3.5.1)? Hs post-avería definitivo (1,4 o 1,7 m) | instrucción 4.5 |
| 6 | Datos de identificación del buque, armador, astillero, año, señal distintiva, clase | carátula |
| 7 | Prueba de inclinación **real** con el peso en rosca medido; recalcular las 18 condiciones | toda la sección 7 |
| 8 | Corrida final en Maxsurf Stability con los offsets del modelo (`entregables/C1/modelo/`) | contrastar ±1 % en hidrostáticas, ±0,01 m en GZ |
| 9 | Climatología de Bahía Blanca (engelamiento) y definición de Beaufort 6 para el viento | solo textos |
| 10 | Ficha de los motores (calor radiado, aire de combustión) para dimensionar las tomas de aire de la sala de máquinas y el silenciador/escape | pesos menores (≈ 0,2 t, absorbidos por el margen de 15 %) |

## 13.2 Lista de supuestos [EST] y datos [NV]
- **Personas:** 95 kg por práctico con equipo y 85 kg por tripulante [EST]; sentados con el centro de gravedad a 0,80 m sobre el piso de cabina; de pie en cubierta a 0,90 m [EST].
- **Peso en rosca y su centro** (27,112 t; KG 1,788 m): estimado de C0, con margen del 15 %; los pesos de casco (12,5 t), espesores y varios ítems son [NV]. Sensibilidad: KG +0,05 / +0,10 / +0,20 m da GM 2,260 / 2,210 / 2,110 m en C5.
- **K9 (5°)** es un criterio propio. **K8 (40°)** es un margen propio. **K6** es del IS Code y no del HSC.
- **Balance φ1 = 15°** (HSC sin ensayos); **presión de viento 504 Pa**; **área de viento** de 48–50 m².
- **Condiciones reglamentarias** C2, C3, C5, C6: por analogía con buques de pasaje [NV: 1/16 Ag. 1 3.4.1].
- **Hongos** de ventilación con brazola de 0,45 m, tomas de aire de sala de máquinas en la casilla (z 3,55 m), llenado y venteo del combustible en x 3,50 y 4,20 m con z 2,935 y 3,077 m: son cambios de arreglo de C1 respecto del AG v13 de C0 (aplicados en el arreglo de C1, no en el de C0).
- **Apéndices** [EST ±50 %]; **forro** 6 mm [EST].
- **Errores de instrumentos** de la prueba de inclinación [EST].
- **Combustible** 0,85 t/m³ [EST].
## 13.3 Trazabilidad de las cifras (para la cátedra)
TABLA#traza|Origen de las cifras del cuadernillo
| Tema | Origen en el repositorio |
|---|---|
| Condiciones de carga e ítems de peso | `calculos/agente4/c1_salida/c1_condiciones_items.csv`, `c1_condiciones_resumen.csv` (decisiones A4-99, A4-108) |
| Hidrostáticas, GZ, KN, KG límite, inundación, criterios | `calculos/agente4/c1_motor/salida/` (A4-102 a A4-104, A4-112) |
| Francobordo, marcas, aberturas, tanques | `calculos/agente3/salida_c1/` (A3-121 a A3-125, A3-141, A3-142); fuentes F32, F33, F40 |
| Avería | `calculos/agente4/c1_motor/salida/averia_casos.csv` (A4-113; A3-143, A3-146); fuente F43 |
| Prueba de inclinación | `calculos/agente4/c1_salida/c1_inclinacion.txt` (A4-115; A3-131, A3-148); fuente F41 |
| Verificación independiente | `equipo/verificaciones_agente7.md` (C1-V01 a V40) |
| Regla operativa, agua dulce, GM canónico, centroide del viento | `calculos/agente4/c1_salida/c1_a118*` (A4-118): `c1_a118_canonico.csv`, `c1_a118_agua_dulce_K1_K9.csv`, `c1_a118_kglim_rejilla.csv`, `c1_a118_tabla81_nueva.csv`, `c1_a118_tabla_tripulacion.csv` |
| Modelo de cuadernillo | fuente F39 (estructura de cuadernillo de referencia) |

Las citas “A3-xx”, “A4-xx” y “C1-Vxx” son las decisiones y verificaciones del equipo de proyecto, registradas en `equipo/`.

PAGEBREAK
# Anexo A. Planilla en blanco de control de carga
Fotocopie esta hoja y complétela antes de cada salida (sección 6.2). Parta del buque en rosca (27,112 t; x 8,633 m; y 0,000 m; z 1,788 m). Para agua dulce, ver sección 3.4.
TABLA#planilla|Planilla de pesos y centros de gravedad
| Ítem | Peso w [t] | x [m] | y [m] | z [m] | w·x | w·y | w·z | ρ·iT [t·m] |
|---|---|---|---|---|---|---|---|---|
| Buque en rosca | 27,112 | 8,633 | 0,000 | 1,788 | 234,0 | 0,0 | 48,5 | – |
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
| Δ | Σw (agua dulce: × 1,025 para entrar a las tablas) |  | 26 a 34 t; ≤ 32,9 t |
| KMt, T, Tpr | tabla 9.2 con Δ y LCG |  |  |
| GMc | KMt − KGv |  | ≥ 2,15 m (o KGv ≤ KGv máx) |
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
| Desplazamiento máximo de servicio | 32,9 t (calado medio 0,95 m; marca de francobordo) |
| Rango de validez de la regla | Δ 26–34 t; LCG 8,0–8,8 m |
| Estabilidad (basta una) | GMc = KMt − KGv ≥ **2,15 m**, o KGv ≤ KGv máx(Δ) de la tabla de abajo |
| Francobordo en proa | ≥ 1 692,5 mm (= 3,050 − Tpr ≥ 1,6925 m); a plena carga 2 132 mm |
| Escora estática | ≤ 1° (corregir pesos o tanques) |
| Combustible | alternar tanques; diferencia entre bandas ≤ 30 % de un tanque (3,3° por cada 100 %) |
| Embarco por el costado | máximo 4 prácticos esperando en una misma banda |
| Cargas en cubierta o techo | máximo 0,5 t sin recalcular (0,1 t en el techo = +0,011 m de KG) |
| Agua dulce | Δ_dulce = 0,9756 Δ_mar; cala ≈ 1,1 cm más; línea “D” 11 mm sobre FB |
| Zarpar | puertas, ventanas, escotillas, llenado y venteo de combustible cerrados |
| Después de una avería | Hs ≤ 1,4 m y vuelta a puerto a velocidad reducida |
| No apto | zonas con engelamiento; velocidad reducida con mar de aleta o de cuarta y en giros cerrados |

TABLA#tarjeta2|KGv máximo operativo según el desplazamiento (y GMc mínimo según el LCG)
| Δ [t] | KGv máx [m] | GMc mín LCG 8,0 | LCG 8,2 | LCG 8,4 | LCG 8,6 | LCG 8,8 |
|---|---|---|---|---|---|---|
| 26 | 2,347 | 2,065 | 1,959 | 1,857 | 1,755 | 1,660 |
| 27 | 2,368 | 2,088 | 1,978 | 1,872 | 1,767 | 1,669 |
| 28 | 2,387 | 2,107 | 1,994 | 1,885 | 1,780 | 1,676 |
| 29 | 2,404 | 2,125 | 2,008 | 1,896 | 1,788 | 1,682 |
| 30 | 2,420 | 2,140 | 2,020 | 1,905 | 1,795 | 1,690 |
| 31 | 2,436 | 2,152 | 2,030 | 1,913 | 1,801 | 1,694 |
| 32 | 2,450 | 2,162 | 2,038 | 1,919 | 1,805 | 1,696 |
| 33 | 2,463 | 2,169 | 2,043 | 1,923 | 1,808 | 1,698 |
| 34 | 2,475 | 2,174 | 2,047 | 1,926 | 1,809 | 1,699 |

