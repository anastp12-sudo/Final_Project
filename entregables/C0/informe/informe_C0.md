CARATULA|Alumna: Ana [completar apellido y legajo]|Departamento de Ingeniería Naval – Proyecto Final [completar universidad, cátedra y docentes]|Fecha de emisión: 5 de diciembre de 2026|Etapa: C0 – Proyecto básico (perfil operacional, características principales, formas del casco y arreglo general preliminar)|Versión 3 – C0 FINAL (valores canónicos v7)

# Índice
INDICE

PAGEBREAK


# Cuadro de simbología y unidades
Todas las magnitudes están en el Sistema Internacional (SI). Las velocidades se expresan además en nudos (1 kn = 0,5144 m/s) y las distancias de navegación en millas náuticas (1 MN = 1,852 km), por ser la práctica del servicio. Ejes del modelo: x desde la perpendicular de popa (espejo en flotación), positivo hacia proa; y positivo a estribor; z desde la línea base (canto inferior de la quilla), positivo hacia arriba.

TABLA|Simbología
| Símbolo | Significado | Unidad |
|---|---|---|
| LOA | Eslora total | m |
| Lw, Lpp | Eslora en la flotación de diseño; eslora entre perpendiculares (Lpp = Lw) | m |
| B / BOA | Manga de trazado / manga máxima con cintón y defensas | m |
| b | Manga de pantoque (Savitsky) / bwl: manga en flotación | m |
| D | Puntal de trazado (cubierta en x = 9,75 m) | m |
| T | Calado de casco (quilla–flotación de diseño) | m |
| Δ | Desplazamiento (masa); Δ de diseño = plena carga (2.1.1) | t |
| ∇ | Volumen de carena | m³ |
| ρ | Densidad del agua (mar 1,025; dulce 1,000) | t/m³ |
| CB, CP, CM, CWP | Coeficientes de bloque, prismático, de la maestra y del plano de flotación | – |
| LCB, LCF, LCG | Posición longitudinal de los centros de carena, de flotación y de gravedad (desde el espejo) | m |
| KB, KMt, KG, GMt | Alturas del centro de carena, del metacentro transversal, del centro de gravedad y altura metacéntrica | m |
| BMt | Radio metacéntrico transversal | m |
| TPC, MTC | Toneladas por centímetro de inmersión; momento para trimar 1 cm | t/cm; t·m/cm |
| Fn, Fn∇, Cv | Números de Froude de eslora, volumétrico y de velocidad (por manga) | – |
| V, v | Velocidad (m/s; kn en las fórmulas de la Ordenanza) | m/s; kn |
| R, PE, PB, MCR | Resistencia total; potencia efectiva; potencia al freno; potencia máxima continua instalada | kN; kW |
| η_{o}, η_{D}, η_{S}, η_{G} | Rendimientos de hélice en aguas abiertas, propulsivo, de línea de ejes y de reductor/generación | – |
| τ, β, λ | Trimado dinámico, astilla muerta (deadrise), relación mojada media/manga (Savitsky) | °; °; – |
| sfoc | Consumo específico de combustible | kg/kWh |
| DW | Porte bruto (peso muerto) en la condición de proyecto | t |
| fb | Francobordo en la perpendicular de proa | mm |
| Ppp, Ppr | Perpendiculares de popa y de proa | m |
| NP | Nivel de piso (m sobre la línea base) | m |
| E1…E6 | Locales bajo cubierta (servomotor, auxiliares, máquinas, alojamiento y servicios, pañol, pique) | – |
| CDL | Coeficiente de desplazamiento-eslora ∇/(0,1·Lwl)³ (serie NTUA) | – |
| C_R, C_F | Coeficientes residual y de fricción de resistencia (serie NTUA, ITTC-57) | – |
| D, Z, Ae/A0 | Diámetro, número de palas y relación de áreas expandida de la hélice | m; –; – |
| ψ | Ángulo entre el eje de la hélice y el flujo (elevación + trimado + divergencia en planta) | ° |
| ε | Inclinación del eje respecto de la base | ° |
| g, h | Huella y contrahuella de una escalera (criterio 0,600 ≤ g + 2h ≤ 0,660 m) | m |
| ESC_xx | Escaleras y escalas: ESC_SM (a sala de máquinas), ESC_ALOJ (a alojamiento), ESC_E3, ESC_AUX, ESC_AUX2, ESC_POP, ESC_PP y ESC_EMERG (escapes y accesos verticales) | – |
| CU, TAD, TAN, TAG | Cucheta; tanques de agua dulce, aguas negras y aguas grises | – |
| [EST] | Valor estimado de ingeniería a confirmar | – |

PAGEBREAK


# Resumen y nota de metodología
Se desarrolla el proyecto básico de una lancha de prácticos de 21 m de eslora total, con puerto de asiento en Bahía Blanca y operación también en el Río de la Plata, para 8 prácticos y 3 tripulantes, velocidad de servicio de 21 kn, autonomía de 300 MN, dos motores diésel con hélices de paso fijo y casco de aluminio naval. La condición de diseño es la plena carga: Δ = 36,08 t, T = 0,988 m (calado a Lw/2 con asiento), con rosca de 30,42 t y porte bruto de 5,65 t; la resistencia a 21 kn es 42,3 kN, la potencia de servicio 954 kW (2 × 519 kW instalados, hélices de 0,90 m y 850 rpm, sin túnel), el consumo de diseño 241 L/h (11,49 L/MN) y el combustible útil de 4 150 L da 361 MN a 21 kn (301 MN con 20 % de reserva). Los buques modelo se eligieron por una matriz multicriterio (BWB Pilot 20 WP, BWB Pilot 22 WP y Hart ORC 181 para el arreglo); el arreglo incluye 2 cuchetas, toilette y cocina eléctrica, y fue corregido tras una auditoría normativa (escaleras, escapes, puertas, alturas netas, evacuación). Todos los valores del informe provienen de la tabla única de valores canónicos v7 de la sección 2.1.1.

**Nota de metodología sobre las herramientas.** La consigna prevé Maxsurf Modeler/Stability para formas y espacios y AutoCAD para el arreglo general. No se dispuso de esos programas, por lo que se los sustituyó por un modelo paramétrico propio en Python (`calculos/agente3/casco.py`), que genera la superficie del casco por cuadernas y calcula las hidrostáticas por integración de áreas seccionales, y un módulo de tanques y espacios (`calculos/agente4/tanques/tanques.py`) que intersecta cajas de espacio con las cuadernas del casco. Los planos se producen en DXF (ezdxf) con exportación a PDF y PNG de alta resolución (220 dpi). **El paquete del modelo está en `entregables/C0/modelo/`:** DXF 3D del casco con astilla de proa P1 (`casco/casco_3d.dxf`: 42 secciones de 3 puntos y las capas SECCIONES, CUBIERTA, LINEAS_AGUA, LONGITUDINALES, QUILLA_RODA, PANTOQUE, TRANCANIL, ESPEJO, PERPENDICULARES y FLOTACION_DISENO), offsets, hidrostáticas, DXF 3D de tanques y espacios regenerado para el tanque de 4 150 L (`tanques/tanques_espacios_3d.dxf`), tabla de tanques con permeabilidades (`tanques/tanques_maxsurf.csv`), el arreglo general en JSON y CSV (con la verificación normativa y la evacuación), los DXF de los planos, los scripts generadores y un `LEEME.md` con los pasos para cargarlo en Maxsurf (*Data > Frame of Reference*: perpendicular de popa en 0,000 m, de proa en 19,500 m y línea base en 0,000 m; *Data > Coefficients*: longitud 19,50 m y calado 0,98 m; recrear los tanques en Maxsurf Stability, ver 3.1). El DXF contiene curvas, no una superficie ni un IGES. La corrida final en Maxsurf/AutoCAD queda como tarea de la alumna con esos archivos; los valores aquí informados deben reproducirse allí dentro de las tolerancias usuales.

**Estado de los resultados.** Los valores marcados [EST] son estimaciones de ingeniería sin fuente verificable en `fuentes/`; se enumeran en la sección 5. Las normas HSC Code, SOLAS II-2/13 e ISO 14122-3 se usan solo por analogía donde la Ordenanza 4-17 no fija valores (fuentes F11–F13, extractos verificados). Cada párrafo de texto lleva al comienzo una marca [sección-orden] (por ejemplo [2.5-1]) para citarlo; las ecuaciones, tablas y figuras tienen numeración correlativa propia. Los códigos A3-xx y A4-xx de las columnas “Origen” corresponden a decisiones de proyecto resumidas en el Anexo D; [n] remite a las Referencias.

# 1. Perfil operacional

## 1.1 Buques adoptados como modelo (consigna 1.a)

### 1.1.1 Selección multicriterio
La cátedra y la alumna aportaron material de varias lanchas de prácticos (`contexto/material_ana/`). Para elegir los modelos se armó una matriz multicriterio sobre 22 lanchas de 15 a 23,4 m (fichas de fabricante F01 y F09, planilla de la alumna [11]; resultados en `calculos/agente3/seleccion_modelos/`). Se excluyeron las que tienen waterjet o una sola hélice (BWB Pilot 180, Damen Stan Pilot 1905, Couach 2200), porque el armador exige hélice de paso fijo y la Ordenanza pide dos vectores de propulsión (4.7.1). Los nueve criterios y sus pesos son: propulsión con dos hélices de paso fijo (15 %), disponibilidad de datos técnicos (15 %), eslora entre 19 y 23 m (12 %), disponibilidad de arreglo general (12 %), capacidad de 8 + 3 personas (10 %), casco de aluminio (10 %), servicio en mar abierto (10 %), velocidad de servicio de 21 a 25 kn (8 %) y compatibilidad con la Ordenanza 4-17, cubierta corrida sin borda (8 %). Los puntajes de eslora, personas y velocidad salen de una regla numérica; los de propulsión, material, datos, arreglo y compatibilidad son juicio de proyecto, explicado en la columna de notas de la matriz.

TABLA|Matriz de selección: primeras diez lanchas y referencias complementarias (puntaje total sobre 100; la tabla completa está en seleccion_modelos/matriz_seleccion.csv)
| Orden | Lancha | LOA [m] | Personas | v [kn] | Total | Top-3 en sorteos de pesos ±40 % | Observación |
|---|---|---|---|---|---|---|---|
| 1 | BWB Pilot 20 WP | 20,3 | 10 | 22 | 88,0 | 100 % | aluminio, 2 × Volvo D16MH, 2 + 8; > 400 MN a 22 kn; ficha completa |
| 2 | BWB Pilot 22 WP | 22,0 | 11 | 25 | 87,0 | 100 % | aluminio, 2 × D16MH de 478 kW con hélices de paso fijo, 3 + 8; ≈ 300 MN con 3 000 L |
| 3 | Hart ORC 181 Pilot | 18,55 | 11 | 25 | 82,0 | 100 % | GRP; 3 + 8; único con plano de arreglo general completo; cubierta de proa sin borda |
| 4 | Niche Berkeley | 19,2 | 14 | 25 | 74,8 | 0 % | aluminio; solo planilla de la alumna, sin arreglo |
| 5 | Southerly Genesis 18.5 | 19,2 | 11 | 25 | 74,8 | 0 % | aluminio; solo planilla |
| 6 | Camarc/Holyhead 16 m | 16,6 | 8 | 25 | 74,2 | 0 % | GRP; eslora corta |
| 9 | Damen Stan Pilot 2205 | 22,7 | 8 | 25 | 72,2 | 0,8 % | referencia: 2 × MTU 1 800 kW total, 2 hélices; material en conflicto (FRP o aluminio) |
| 15 | Metal Shark Defiant 64 | 19,5 | 9 | – | 64,0 | 0 % | referencia: aluminio 5086, cubierta enrasada 360° |
| 17 | ZEYA LP (Unidelta, Argentina) | 21,0 | 20 | 25 | 63,8 | 0 % | referencia local de 21 m; sin plano ni propulsión |
| 12 y 19 | Hart ORC 156 y Cheoy Lee 15 m | 16,0 y 15,0 | 9 y 10 | 25 y – | 68,8 y 57,4 | 0 % | descartados: Lw < 16 m |
FIG|calculos/agente3/seleccion_modelos/seleccion_modelos.png|15.5|Matriz de selección multicriterio de buques modelo: puntajes por criterio y total (calculos/agente3/seleccion_modelos/seleccion_modelos.py).
La brecha de 7 puntos entre el tercero (82,0) y el cuarto (74,8) es robusta: con pesos iguales el orden de los tres primeros no cambia, y en el 100 % de 5 000 sorteos con pesos variados ±40 % los tres elegidos quedan entre los tres primeros (el cuarto aparece entre los cuatro primeros solo en el 49 % de los sorteos). Se toman tres modelos y no cuatro porque el cuarto por puntaje (Niche Berkeley, Southerly Genesis) tiene solo datos de la planilla y ningún arreglo general: no aportaría aspectos adoptables (decisión A3-32, [12]).

### 1.1.2 Modelos elegidos y referencias complementarias
**Modelos elegidos.** (M-A) **BWB Pilot 20 WP** y (M-B) **BWB Pilot 22 WP** de Baltic Workboats: aluminio, 2 × Volvo Penta D16MH de 478 kW, dos hélices de paso fijo con reductor ZF; con 20,3 y 22,0 m de eslora encuadran los 21 m del proyecto, por lo que se los usa para relaciones principales, potencia, consumo y autonomía [3]. (M-C) **Hart Marine / Pantocarène ORC 181.P-sr** (18,55 m, 3 + 8 personas): es el único con plano de arreglo general completo y se lo usa para el arreglo, no para material ni eslora (es de GRP y de 18,55 m).
**Referencias complementarias** (se citan para un aspecto puntual, no son modelos): el *ZEYA LP* (lancha argentina de 21 m para el Río de la Plata, 20 personas; la manga de 8,2 m publicada es dudosa y no hay plano ni datos de propulsión), el *Metal Shark Defiant 64* (aluminio 5086, cubierta enrasada 360°, plataforma de embarco, escotillas estancas a la maquinaria) y el *Damen Stan Pilot 2205* (22,7 m, dos hélices; el astillero informa FRP y la planilla aluminio). **Descartados:** Hart ORC 156 y Cheoy Lee 15 m, por tener eslora total de 15–16 m y eslora en flotación de 13,7–14,9 m, menor que los 16 m que exige el artículo 4.3.3.4 de la Ordenanza para el Río de la Plata y la navegación marítima.

TABLA|Características de los buques modelo y referencias (datos de fichas y planos; n/d = no disponible; [EST] = no publicado)
| Característica | M-A BWB Pilot 20 WP | M-B BWB Pilot 22 WP | M-C Hart ORC 181.P-sr | Ref.: ZEYA LP | Ref.: Defiant 64 | Ref.: Damen 2205 |
|---|---|---|---|---|---|---|
| LOA [m] | 20,3 | 22,0 | 18,55 (Lw 17,40) | 21,0 | 19,5 | 22,7 |
| B [m] | 6,0 | n/d | 6,14 (casco 5,50) | 8,2 (dudosa) | n/d | 6,1 |
| T [m] | 1,4 (máx.) | 1,6–1,75 | 1,55 | n/d | n/d | 1,9 |
| Δ [t] | ≈ 33 (folleto; 30 t en otra página; condición no declarada) | ≈ 40 | n/d | n/d | n/d | n/d |
| Motores | 2 × 478 kW (Volvo D16MH) | 2 × 478 kW (D16MH) | 2 × 535 kW | Scania 550 hp | n/d | 2 × MTU (1 800 kW total) |
| Velocidad [kn] | 28 máx. / 22 serv. | 25 | 27 | 25 | n/d | 30 |
| Personas | n/d (10 en planilla) | 3 + 8 | 3 + 8 | 20 | 9 | 8 |
| Material | aluminio | aluminio | GRP, clase BV HSC | n/v | aluminio 5086 | FRP / aluminio (conflicto) |
| Combustible / consumo | 3 000 L; 150 L/h a 22 kn (6,8 L/MN) | ≈ 3 000 L; ≈ 300 MN a 25 kn | 2 × 1,50 m³ (plano) | n/d | n/d | 5 000 L |
| Fuente | [3] (F09) | [3] (F09) | [8], [11] | [3] fila 26 | [3] | [3] fila 5 |
Los datos de combustible y consumo de la planilla de la alumna no se usan (decisión de la alumna); se usan solo las fichas de fabricante. El desplazamiento del BWB 20 WP (≈ 33 t) es un valor de folleto sin condición de carga declarada; el 22 WP tiene ≈ 40 t.
FIG|contexto/material_ana/ORC181-GA_end-1_-_MODELO_1.jpg|10.5|Modelo M-C: Hart Marine / Pantocarène ORC 181.P-sr, plano de arreglo general (perfil, cubierta, sección y bajo cubierta). Fuente: plano del astillero provisto por la cátedra [8].

## 1.2 Análisis del perfil operacional y adecuación al ámbito local (consigna 1.b)

### 1.2.1 Misión y ciclo de operación de los modelos
Una lancha de prácticos transporta a los prácticos desde el puerto de asiento hasta el buque que ingresa o egresa, los embarca por escala o por la cubierta, y los recoge a la salida. Los prácticos son unos 500 en el país, 350 de ellos en la Hidrovía, y embarcan normalmente desde una lancha [4]. El ciclo de los modelos es: puerto, tránsito a la estación de embarque a alta velocidad, maniobra de acercamiento y puesta de proa al costado del buque a 6–8 kn (20–30 min [EST]), transferencia, regreso. Los BWB Pilot (aluminio, dos hélices de paso fijo, > 400 MN de autonomía en el 20 WP) están pensados para ese ciclo con tránsito a 22–25 kn; el ORC 181 resuelve la transferencia con una cubierta de proa libre y sin borda protegida por una defensa perimetral de goma y una cabina elevada con visibilidad a ambas áreas de embarco; el Defiant 64 usa una cubierta enrasada 360° con plataforma de embarco.

### 1.2.2 Adecuación al ámbito local: Bahía Blanca y Río de la Plata
**Decisión de la alumna:** puerto de asiento en Bahía Blanca (candidato natural: Puerto Rosales, usado principalmente por lanchas de prácticos [4]; Ingeniero White es la alternativa [EST, a confirmar]) y operación también en el Río de la Plata. El Agregado 2 de la Ordenanza 4-17 [1] exige para ambas zonas una eslora de 21 m y una velocidad mínima de 14 kn, por lo que la eslora total de 21 m cumple sin recurrir al procedimiento de excepción del art. 4.3.3 (que exigiría demostrar con programas de comportamiento en olas una aceleración vertical RMS ≤ 0,275 g y un rolido RMS ≤ 6°). La eslora y la velocidad del Agregado 2 se completan con los requisitos del art. 4.3.3.4 (Lw ≥ 16 m). La eslora de 21 m coincide con el ZEYA LP, único antecedente argentino de ese tamaño para el Río de la Plata [3].

TABLA|Zona de operación, normativa y distancias (V = verificado en fuente; E = estimado, no verificado)
| Ítem | Valor | Estado | Fuente |
|---|---|---|---|
| Eslora/velocidad mínimas, Bahía Blanca y Río de la Plata | 21 m / 14 kn | V | [1] Agregado 2 |
| Estado de mar de diseño (marítima y Río de la Plata) | Beaufort 6 / Hs 4 m | V | [1] 4.3.2 |
| Puerto Rosales o Ing. White – estación de prácticos (exterior de la ría) | ≈ 50 MN (rango 40–60); sin carta del SHN | E | [4], A3-23 |
| Bahía Blanca – Recalada, derrota costera por Quequén (152 MN), Mar del Plata (+65), Cabo San Antonio (+110) y Recalada (+71) | ≈ 398 MN (≈ 420 MN con 5 % de resguardo) | E | cálculo propio (A3, R-10) |
| Bahía Blanca – Recalada, círculo máximo | 352 MN: cruza la provincia de Buenos Aires, no es navegable | cálculo | cálculo propio |
| Bahía Blanca – Buenos Aires, distancia lineal entre puertos | ≈ 320 MN (findaport; no es una derrota de lancha) | V | [4] |
| Buenos Aires – estacionario de Recalada | ≈ 130 MN (Km 239,1) | V | [4] |
| Boya Waverider Río de la Plata exterior | Hs 0,6–1,4 m en el 80 % de los casos; Hs máx. 4,89 m (ago. 2005); Hs > 3 m en < 1 % | V | [4] (INA) |
| Ciclo en Bahía Blanca (estación a 50 MN, ida y vuelta 100 MN) | 6,3 h; ≈ 1 150 L por ciclo (11,5 L/MN medio con maniobras) | cálculo propio | Tabla 5 |

El estado de mar de la boya del Río de la Plata exterior (Hs ≤ 1,4 m en el 80 % del tiempo, Hs > 3 m en menos del 1 %, máximo 4,89 m) es consistente con el criterio normativo de Hs 4 m (Beaufort 6), que se adopta para el comportamiento marinero. No hay estadística de olas ni de corrientes de Bahía Blanca en las fuentes disponibles; se la declara pendiente (sección 5). El canal principal de Bahía Blanca tiene fondos someros y corrientes de marea, por lo que el calado reducido (0,99 m de casco y 1,25 m con hélices) es una ventaja frente a los 1,4 m del BWB 20 WP.

**Perfil de misión por zona.** El perfil se resume en ciclos de misión (Tabla 5), calculados con el consumo de diseño de 241 L/h a 21 kn y 4 150 L útiles. En Bahía Blanca, con la estación de embarque a 50 MN [EST] del puerto de asiento, el ciclo de 100 MN dura 6,3 h y consume ≈ 1 150 L (28 % del combustible útil): 71 % del tiempo a 21 kn, 9 % a 10 kn en canal, 8 % en maniobras de embarco y 12 % en esperas y atraque. Con la estación a 20–35 MN [EST] el porcentaje a 21 kn baja a 47–62 %. En el Río de la Plata, el ciclo Buenos Aires–Recalada (130 MN según la ruta de control, Km 239,1)–Buenos Aires es de 260 MN, 15,5 h y ≈ 2 910 L (70 % del combustible útil), con el 71 % del tiempo a 21 kn.
TABLA|Ciclos de misión (duración, consumo y porcentaje del tiempo; consumos con 241 L/h a 21 kn; regímenes bajos [EST]: canal 10 kn 80 L/h, maniobra ≈ 5 kn 35 L/h, espera 15 L/h, atraque 8 L/h)
| Ciclo | Distancia | Tiempo | Consumo | % del tiempo: 21 kn / 10 kn (canal) / 5 kn (maniobra) / espera y atraque | Estado |
|---|---|---|---|---|---|
| Bahía Blanca, estación a 50 MN (caso base) | 100 MN | 6,3 h | 1 153 L (28 % del útil) | 71 / 9 / 8 / 12 | distancia [EST] |
| Bahía Blanca, estación a 35 MN | 70 MN | 4,9 h | 809 L | 62 / 12 / 10 / 15 | [EST] |
| Bahía Blanca, estación a 20 MN | 40 MN | 3,5 h | 464 L | 47 / 17 / 14 / 21 | [EST] |
| Río de la Plata, Buenos Aires–Recalada–Buenos Aires | 260 MN | 15,5 h | 2 912 L (70 % del útil) | 71 / 19 / 3 / 6 | 130 MN V; canal 15 MN a 10 kn [EST] |
| Río de la Plata, lanzadera local en Recalada (buques a 10 MN) | 20 MN | 2,0 h | 255 L | 49 / 0 / 26 / 26 | [EST] |
FIG|entregables/C0/informe/figuras/v7_perfil.png|15.5|Perfil operacional: ciclos de misión por zona, distribución del tiempo y consumo (v7; entregables/C0/scripts/figuras_c0.py).
TABLA|Servicio, turnos y condiciones de mar (V = verificado en fuente; resto [EST])
| Concepto | Valor | Estado / fuente |
|---|---|---|
| Servicio de la estación de prácticos | continuo, 24 h, VHF 77 y 16 | V: [4] |
| Prácticos habilitados Río de la Plata | 52 capitanes | V: [4] |
| Prácticos de Bahía Blanca | sin dato | pendiente |
| Turnos de la lancha | 3 turnos × 8 h (3 tripulantes por turno) o 2 × 12 h; lancha en servicio 24 h | [EST] |
| Prácticos por viaje | hasta 8 (4 buques: 1 entra + 1 sale cada uno); típico 2–4 | [EST]; capacidad = requerimiento del armador |
| Embarques por día en Bahía Blanca | 4–8 (≈ 2–3 ciclos/día de ≈ 6,3 h) | [EST]; dimensiona el combustible, no el casco |
| Embarques por día en Recalada | 10–20 (lanzadera de 2 h, 8–10 ciclos/día) | [EST]; el pontón fondeado transfiere prácticos por escala con ambos buques en movimiento [4] |
| Condiciones de mar de diseño | Beaufort 6 / Hs 4 m (4.3.2) | V: [1] |
| Olas del Río de la Plata exterior | Hs 0,6–1,4 m en 80 %; Hs > 3 m en < 1 %; máx. 4,89 m | V: boya Waverider (INA) [4] |
| Olas y corrientes de Bahía Blanca | no disponible | limitación (efecto acotado: el criterio Hs 4 m y el margen de servicio del 15 % ya cubren el caso) |
| Límite de operación de embarco | suspender con Hs > 2,5–3 m; con Hs 2–3 m bajar a 14–16 kn (mínimo del Agregado 2: 14 kn) | [EST]; el margen de servicio del 15 % cubre mar de hasta Hs ≈ 2 m a 21 kn |
Los números de embarques por día y los turnos son estimaciones que dimensionan el reabastecimiento, no el casco. De Bahía Blanca no hay estadística de olas ni de corrientes en las fuentes: se declara como limitación.

**Autonomía y traslado entre zonas.** El servicio normal en Bahía Blanca (100 MN por ciclo) permite 2,5 a 3 ciclos con los 300 MN pedidos y unos 3,6 con el combustible útil de 4 150 L. El traslado entre Bahía Blanca y la Recalada no es un tramo único: el círculo máximo de 352 MN cruza tierra y la derrota costera por Quequén y Mar del Plata mide ≈ 398 MN (≈ 420 MN con resguardo) [EST]; a 21 kn son ≈ 19 h y ≈ 4 570 L (110 % del combustible útil; 4 800 L, 116 %, con resguardo; la autonomía total es de 361 MN), de modo que requiere reabastecer en Quequén (152 MN) o Mar del Plata (217 MN). A 15,5 kn la autonomía total sube a 398 MN (332 MN con 20 % de reserva; 10,42 L/MN; valor orientativo ±20–30 %, A4-39): un tramo de 350 MN en una sola navegación queda con apenas 3 % (21 kn) a 14 % (15,5 kn) de reserva, así que sigue requiriendo escala. Se declara el traslado **operación especial de baja frecuencia** (hipótesis [EST]: ≤ 1–2 por año, a confirmar con la alumna) y no dimensiona el tanque: la regla de diseño es 300 MN a 21 kn + 20 % de reserva (4 150 L). Si el armador quisiera servicio regular en ambas zonas con una sola lancha, habría que cargar ≈ 4 800 L (+16 %) o fijar una escala. Limitaciones declaradas: faltan en `fuentes/` la distancia del SHN a Recalada, las profundidades y la velocidad máxima del canal de Bahía Blanca, la ubicación de la estación de prácticos y las mareas; se solicitaron al Agente 2 y mientras tanto los valores marcados [EST] son hipótesis de trabajo.

**Prácticas locales de embarco.** La escala de práctico del buque se coloca entre el primer tercio y la mitad de su eslora (referencia del Decreto 405/2007 de Uruguay, usable como práctica regional [4]); los propulsores del buque no se mueven hasta que la lancha queda libre. De ahí la necesidad de una proa reforzada con defensa perimetral, cubierta de embarco continua y visibilidad total de la zona de embarco desde la timonera (art. 4.6.1).

## 1.3 Parámetros operacionales y especificación técnica ampliada (consigna 1.c)

TABLA|Especificación técnica ampliada: requisitos de cátedra/armador y adicionales adoptados del análisis operacional
| Aspecto | Requisito o valor adoptado | Origen |
|---|---|---|
| Dotación y capacidad | 8 prácticos + 3 tripulantes = 11 personas sentadas, 75 kg/persona + 20 kg (prácticos) o 10 kg (tripulantes) de equipaje | Armador; [7] (75 kg); A4-01 |
| Velocidad de servicio | 21 kn con carga completa, mar calmo y 90 % de la potencia máxima continua (4.11) | Armador; [1] |
| Autonomía | 300 MN a 21 kn + 20 % de reserva de combustible; combustible no tomado de la planilla de la alumna | Armador; decisión de la alumna; A3-24; A4-35 |
| Propulsión | 2 motores diésel (≥ 2 vectores, 4.7.1), 2 reductores angulares, 2 líneas de ejes a 9°, 2 hélices de paso fijo (5 palas, Ø 0,90 m, ≈ 850 rpm, sin túnel), 2 timones telecomandados (4.10) | Armador; [1]; A4-30/32/37 |
| Eslora y zona | LOA = 21,00 m (Agregado 2); Bahía Blanca + Río de la Plata; navegación costera/marítima; Beaufort 6 / Hs 4 m | [1]; decisión de la alumna |
| Material | Aluminio naval (5083-H116/H321 chapa, 6082-T6 perfiles) [EST: aleaciones por práctica de astilleros]; no madera (4.1.2) | A4-02, A3-12 |
| Casco | Monocasco semiplaneante de pantoques duros en V, deadrise 16° espejo, 20° media nave, 52° a 0,95 Lw y 62° en la roda (astilla de proa P1), quilla elevada (rocker) a popa | A3-17, A3-35 |
| Cubierta | Cubierta de embarco corrida de proa a popa, sin borda (regala 100 mm ≤ 150 mm), pasillos ≥ 700 mm, barandas ≥ 900 mm, tapas enrasadas estancas | [1] 4.4 |
| Acomodación | Cabina cerrada y ventilada con 11 butacas de 450 × 620 mm; altura libre ≥ 1,98 m; ≥ 2 salidas (proa y popa); inodoro y lavamanos (viaje redondo > 1 h); puesto de reunión ≥ 0,35 m²/persona | [1] 4.6 |
| Habitabilidad (decisión de la alumna) | 2 cuchetas de 2,00 × 0,75 m en el local E4, toilette con inodoro marino y lavamanos, cocina con anafe eléctrico (sin gas), heladera de 60 L | A3-36/37/38; A4-26/29 |
| Seguridad | Balsa inflable para el 100 % de las personas con zafa hidrostática, chalecos SOLAS 100 %, 4 aros, dispositivo de recuperación de hombre al agua | [1] Agregado 3 |
| Pintura y señales | Casco amarillo RAL 1003; superestructura blanca RAL 9010; cubierta de señales naranja RAL 2005; letra “P” en amuras; “PRACTICAJE” en cabina | [1] 4.2 |
| Condiciones de carga | (1) plena carga (consumibles y residuos 100 %), (2) salida (consumibles 100 %, residuos 0), (3) llegada (10 % consumibles), (4) media carga (50 %) para el francobordo, (5) rosca | A3-03 |
| Clasificación | Ordenanza 4-17 y OM 3/79 (aplicabilidad a confirmar); referencia BV/ABS HSC (como el ORC 181) | [1]; [8] |

## 1.4 Aspectos de los modelos adoptados y motivos (consigna 1.d)

TABLA|Aspectos adoptados de los modelos y de las referencias
| Aspecto | Modelo | Motivo |
|---|---|---|
| Relaciones principales: LOA/B = 3,38 (20 WP) y 3,44 (22 WP); adoptado 3,50; B interpolada a 21 m = 6,16 m (adoptado 6,00 m; regresión 6,11 m) | BWB 20 WP y 22 WP | Únicos modelos de aluminio con dos hélices de paso fijo que encuadran los 21 m |
| Material aluminio y dos hélices de paso fijo con reductor ZF 665 | BWB 20 WP y 22 WP | Coincide con el requisito del armador y con la práctica de las lanchas de 20–22 m |
| Potencia y calado como control: 956 kW instalados (adoptado 1 038 kW, ≥ modelo); calado máximo 1,4–1,6 m (adoptado 1,25 m con hélices) | BWB 20 WP y 22 WP | Verificación de orden de magnitud |
| Autonomía y consumo de referencia: 150 L/h a 22 kn = 6,8 L/MN, > 400 MN con 3 000 L | BWB 20 WP | Contraste de consumo (ver 2.9): el valor adoptado, 11,49 L/MN, es de servicio con margen |
| Arreglo: cabina única de 11 butacas (3 + 8), motores en sala central, auxiliares y gobierno a popa, tanques de aguas bajo piso, cubierta de proa sin borda con defensa perimetral, dos salidas | Hart ORC 181 | Misma dotación que el armador; única fuente de arreglo general completo |
| Cubierta enrasada sin obstáculos, circulación por pasillos laterales, escotillas estancas de maquinaria | Defiant 64 (ref.) | Respalda 4.4 de la Ordenanza y la extracción de motores por escotillas de cubierta |
| Eslora de 21 m y dos hélices de paso fijo en uso en la región | ZEYA LP, Damen 2205 (ref.) | Contexto local y de tamaño |
| No se adopta: eslora ≤ 16 m | ORC 156, Cheoy Lee 15 m | Lw < 16 m (4.3.3.4); borda alta en el Cheoy Lee (contradice 4.4) |
| No se adopta: waterjets o una sola hélice | Damen 1905, Couach 2200, BWB 180 | Requisito de hélice de paso fijo y dos vectores (4.7.1) |
| No se adopta: reductor directo ni túnel de hélice | – | Ver 2.8.3 |

Las dimensiones principales no se escalan de un modelo: provienen de la regresión de la muestra y del cierre por pesos, y se contrastan con la interpolación de los BWB 20 y 22 WP (B = 6,16 m contra 6,00 m adoptado) y con el ORC 181 (escalado isométricamente a 21 m daría B = 6,95 m y T = 1,75 m, valores que no se adoptan). El arreglo general sigue la disposición del ORC 181; la ubicación de la cabina (x = 7,5–13,0 m) y las áreas de embarco son propias, para cumplir la cubierta corrida sin borda de la Ordenanza. La extracción de motores por escotillas de cubierta se respalda en el Defiant 64. Las diferencias respecto de los BWB son: potencia por motor de 519 kW contra 478 kW (porque el proyecto desplaza ≈ 36 t y exige 21 kn al 90 % de la potencia con un margen de servicio del 15 %); calado de casco de 0,99 m (1,25 m con hélices) contra 1,4–1,6 m; y habitabilidad ampliada (cuchetas, toilette, cocina) por decisión de la alumna.


# 2. Características principales

## 2.1 Método
Siguiendo la consigna se aplica el método combinado: (a) regresiones de la muestra de buques similares, (b) modelo publicado de potencia y régimen (Savitsky [5], criterio de régimen de Radojčić et al. [5], Mercier–Savitsky [7] como cota, y la serie sistemática NTUA de doble pantoque [14] como contraste experimental) y (c) un cierre ascendente por pesos por grupos (rosca más porte bruto) que fija el desplazamiento, en lugar de usar el valor de regresión. Las dimensiones finales son las de la Opción B (LOA 21 m) ratificadas por los Agentes 3 y 4 y contrastadas con la interpolación de los BWB Pilot 20 y 22 WP (1.4).

### 2.1.1 Condición de diseño y valores canónicos
Se adopta como **condición de diseño la plena carga**: 11 personas, consumibles al 100 % y residuos (aguas negras, grises, aceite sucio y sentinas) al 100 %. Es la “condición de máxima carga” de la Ordenanza 4.3.1.1 y la que se usa para las verificaciones normativas, para el método de Savitsky y para la potencia. La condición de **salida** (consumibles al 100 % y residuos en cero) se usa para GMt, trimado y planos. El casco a T = 0,980 m (Anexo B) es solo una hidrostática de referencia sin asiento, no una condición de carga. **El calado de diseño es el calado a Lw/2 con asiento** (media de los calados en las perpendiculares); el calado navegacional es el de la punta inferior de la hélice (A4-33). Cada valor del informe proviene de la tabla siguiente (versión 7 y final; reemplaza a todas las anteriores).
TABLA|Valores canónicos C0 v7 (FINAL; tabla única; equipo/decisiones_agente4.md, A4-36/38/39)
| ID | Variable | Valor | Condición / definición |
|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada | **36,08 / 35,65 / 32,53 t** (∇ plena carga = 35,20 m³, ρ = 1,025) | llegada = 10 % de consumibles y residuos 100 % |
| C0-02 | Rosca / porte bruto (plena carga) | **30,42 t** (LCG 8,566 m = 0,439 Lw; KG 1,821 m; margen de diseño 15 % = 3,968 t) / **5,65 t** (salida 5,23 t) | suma de grupos con margen del 15 %; 5,65 = 36,08 − 30,42 |
| C0-03 | Calado de diseño T (Lw/2, con asiento) | **0,988 m** (Tpp 1,028 / Tpr 0,949); T hidrostático sin asiento 0,98 m (∇ 34,03 m³); calado navegacional 1,253 m (1,215 m estático) | plena carga en equilibrio |
| C0-04 | LCG plena / salida / llegada | 8,183 / 8,175 / 8,613 m = 0,420 / 0,419 / 0,442 Lw | desde el espejo |
| C0-05 | LCG − LCB | −0,194 / −0,207 / +0,206 m (−1,00 / −1,06 / +1,05 % Lw) | LCB de la flotación de equilibrio |
| C0-06 | Asiento | 7,9 / 8,3 cm por popa / 6,9 cm por proa | |
| C0-07 | KG plena / salida / llegada | 1,826 / 1,840 / 1,865 m (KG/D = 0,745 en plena carga) | suma de pesos |
| C0-08 | KMt del casco con P1 (T = 0,98 m, sin asiento) | 4,668 m (KB 0,688; BMt 3,980); con asiento de equilibrio 4,816 m (plena carga) | A3-35, A4-38 |
| C0-09 | GMt sólido sin / con asiento (plena carga · salida · llegada) | 2,85 / 2,99 · 2,83 / 2,98 · 2,76 / 2,64 m (con superficie libre ≈ igual) | KMt − KG |
| C0-10 | Resistencia y potencia a 21 kn | R 42,3 kN; PE 457 kW; PB 830 kW (calma) / **954 kW** (+15 %); MCR requerida 1 060 kW | Savitsky acotado, ηo 0,58 |
| C0-11 | Potencia instalada | **2 × 519 kW = 1 038 kW** (MCR requerida +2,1 %; con ηo 0,62: −4,5 %); V al 90 % de MCR: 22,8 kn calma / 20,7 kn con +15 % de mar | 4.11 |
| C0-12 | Consumo de diseño / esperado a 21 kn | **11,49 L/MN = 241 L/h** / 8,91 L/MN = 187 L/h (75 % de MCR) | diseño: PB 954 kW; esperado: ηo 0,62, sfoc 0,205 |
| C0-13 | Combustible útil / autonomía a 21 kn | **4 150 L** (2 × 2 075) = 3,53 t / **361 MN (301 MN con reserva del 20 %)**; reserva real 20,4 % sobre 300 MN | 4 434 L geométricos |
| C0-13b | Autonomía a 15,5 kn | 398 MN (332 MN con 20 % de reserva), 10,42 L/MN | orientativa ±20–30 % |
| C0-14 | Habilitación nueva y electricidad | 0,581 t (14 ítems) + 0,100 t, sumadas a la rosca | A4-36 |
| C0-15 | Eléctrico | media 1,9 kW navegando; cocina 2,4 kW pico; 2 alternadores 24 V de 100 A; inversor 3 kVA; banco 24 V 200 Ah; sin grupo electrógeno | A4-29 [EST] |
| C0-16 | Tanques de agua | dulce 200 L / negras 120 L / grises 100 L | A3-37 |
| C0-17 | Hélice y eje | sin túnel; D 0,90 m, 5 palas, ≈ 850 rpm (i ≈ 2,5), centro (x 1,30; y ±1,75; z 0,215); motores en y = ±1,10 m; eje a 9,0°; **ψ ≈ 15° [EST] provisional, a verificar en C2** | A4-30/32/37 |
Los valores de resistencia, potencia y consumo se recalculan en este informe con los mismos modelos de A4 (entregables/C0/scripts/calc_c0_v7.py) y reproducen la tabla v7 (R 42,34 kN, PE 457 kW, PB 830/954 kW, MCR 1 060 kW).

## 2.2 Regresiones de la muestra
Muestra: 34 lanchas de la planilla de la alumna y 12 filas adicionales de fichas de fabricante [3], con 14 m ≤ LOA ≤ 23,5 m. Se excluyeron Kitset (12 m, waterjet), Rubani 1, Pilot 19 m y HD 200 F (acero, desplazamiento), NASAI P14 (T y D incoherentes), Safehaven 42 (13,2 m), BWB Pilot 160 (hielo, 58 t), calados nulos o incoherentes, T < 0,9 m (waterjets) en la regresión de T, y BWB 180 (un motor) en la de potencia. **Los datos de combustible y autonomía de la planilla de la alumna no se usan** (decisión de la alumna): las regresiones de combustible usan solo fichas de fabricante.

TABLA|Regresiones (LOA en m) evaluadas en LOA = 21 m y valor adoptado. Fuente: calculos/agente3/c0_regresiones.json
| Relación | Ecuación | R² | n | σ | Valor en 21 m | Valor adoptado |
|---|---|---|---|---|---|---|
| B–LOA | B = 0,2425·LOA + 1,021 | 0,54 | 45 | 0,50 m | 6,11 m | 6,00 m (BWB interpolada: 6,16 m) |
| T–LOA | T = 0,0501·LOA + 0,523 | 0,26 | 33 | 0,21 m | 1,57 m | 1,253 m navegacional con hélices (casco 0,988 m; ver 2.11.1) |
| D–LOA | D = 0,0589·LOA + 1,203 | 0,28 | 12 | 0,20 m | 2,44 m | 2,45 m |
| Lw–LOA | Lw = 1,1095·LOA − 3,488 | 0,93 | 12 | 0,72 m | 19,81 m | 19,50 m |
| Δ–LOA | Δ = 0,0734·LOA^{2,061} | 0,72 | 13 | 4,6 t | 38,96 t | 36,08 t (plena carga, cierre por pesos) |
| P–LOA (instalada) | P = 89,94·LOA − 558,2 | 0,45 | 37 | 242 kW | 1 331 kW | 1 038 kW |
| Combustible–LOA (fichas) | C = 290,1·LOA − 2 375 | 0,36 | 16 | 976 L | 3 717 L | 4 434 L geométricos / 4 150 L útiles (cálculo A4) |
| Autonomía–combustible (fichas) | Aut = 0,0808·C + 60,6 | 0,63 | 7 | 99 MN | 4 298 L → ≈ 408 MN a vmax | no se usa para dimensionar |
| Relaciones medias | B/LOA = 0,300 ± 0,026 (n = 45); Lw/LOA = 0,906 ± 0,047 (n = 12) | | | | B/LOA = 0,286; Lw/LOA = 0,929 | |

FIG2|calculos/agente3/reg_LOA_B.png|calculos/agente3/reg_LOA_Lw.png|Regresiones B–LOA (izquierda) y Lw–LOA (derecha).

FIG2|calculos/agente3/reg_LOA_T.png|calculos/agente3/reg_LOA_D.png|Regresiones T–LOA (izquierda) y D–LOA (derecha).

FIG2|calculos/agente3/reg_LOA_disp.png|calculos/agente3/reg_LOA_P.png|Regresiones Δ–LOA (izquierda) y potencia instalada–LOA (derecha).

FIG2|calculos/agente3/reg_LOA_comb.png|calculos/agente3/reg_comb_autonomia.png|Combustible–LOA y autonomía–combustible (fichas de fabricante, sin datos de la planilla de la alumna).

Lectura: la muestra confirma B/LOA ≈ 0,30 y Lw/LOA ≈ 0,91–0,93. El desplazamiento y el calado tienen alta dispersión por mezclar plena carga y rosca y calados con o sin hélices; por eso el desplazamiento no se toma de la regresión sino del cierre ascendente (la regresión da 38,96 t, un 8 % por encima del Δ de diseño de 36,08 t; el cierre del Agente 4 es por grupos y calibrado con las lanchas de aluminio). Los BWB 20 y 22 WP interpolados a 21 m dan B = 6,16 m, T = 1,48 m y 956 kW instalados (A3, `contraste_modelos.txt`), coherentes con los valores adoptados (6,00 m; 1 038 kW). El número de personas no correlaciona con la eslora (R² = 0,14): lo fija el servicio (8 + 3). El consumo medio de las fichas es 10,5 L/MN (rango 7,5–16,7), unos 3 150 L por 300 MN, consistente con el cálculo de 2.9.

## 2.3 Régimen de navegación a 21 kn
Con Lw = 19,50 m, ∇ = 35,20 m³ (plena carga), V = 21 kn = 10,80 m/s y b = 5,15 m (manga de pantoque media entre 0 y 0,6 Lw), se calculan los números adimensionales:
EQ|1|Fn = V / √(g·Lw) = 10,80 / √(9,81 × 19,50) = **0,78**
EQ|2|Fn_{∇} = V / √(g·∇^{1/3}) = 10,80 / √(9,81 × 3,277) = **1,91**
EQ|3|C_{v} = V / √(g·b) = 10,80 / √(9,81 × 5,15) = **1,52**
EQ|4|v / √Lw = 21 / √19,50 = **4,76** kn/m^{1/2}
El criterio de régimen de Radojčić et al. [5] (semiplaneo si Fn > 0,65 y Fn∇ < 3,0) clasifica al casco como **semiplaneante** a 21 kn. Savitsky [5] es válido para Cv ≥ 1 (V ≥ 14,2 kn): 21 kn cae en el rango, pero Fn∇ ≈ 1,9 es el borde inferior del método; por eso se contrasta con la serie NTUA (2.8.2) y con Mercier–Savitsky. El control 4.3.3.1 de la Ordenanza (v/√Lw > 4) da 4,76 (se verifica a modo de control; ver 2.4).

## 2.4 Dimensiones principales y verificaciones de la Ordenanza

TABLA|Dimensiones principales (valores finales C0 v7; calculos/agente3/salida_c04/valores_finales_C0.md)
| Variable | Valor | Observación | Origen |
|---|---|---|---|
| Eslora total LOA | 21,00 m | de x = −0,11 m a x = 20,89 m | A3-11, A3-16 |
| Eslora en flotación Lw = Lpp | 19,50 m | Ppp = espejo en flotación (x = 0); Ppr = roda en flotación (x = 19,50 m) | A3-16 |
| Eslora de reglas | 19,58 m | 0,96 × L85 (flotación al 85 % de D) | A3-16 |
| Manga de trazado B / BOA | 6,00 m / 6,55 m | cintón de 0,275 m por banda | A3-11 |
| Manga de pantoque máx. b / en flotación bwl | 5,45 m / 5,285 m | b medio de pantoque 0–0,6 Lw: 5,15 m | A3-19, A4-13 |
| Puntal D | 2,45 m | cubierta 2,55 m en el espejo y 3,05 m en Ppr; regala 100 mm | A3-17 |
| Calado de diseño T (mar 1,025) | 0,988 m (plena carga, en Lw/2) | Tpp 1,028 / Tpr 0,949 m, asiento 7,9 cm por popa; referencia hidrostática sin asiento 0,98 m (agua dulce: 0,991 m) | A3-19, A4-33/38 |
| Calado navegacional (punta inferior de la hélice) | 1,253 m (1,215 m estático) | hélice Ø 0,90 m, luz casco–pala 0,136 m = 15 % D; menor que 1,4 m del BWB 20 WP | A3-48, A4-32/33 |
| Deadrise β | 16° espejo / 19,1° en el CG / 20° media nave / 52° a 0,95 Lw / 62° en la roda | quilla elevada (rocker) 0,34 m en el espejo; astilla de proa P1 | A3-17, A3-30, A3-35 |
| Desplazamiento de diseño Δ | 36,08 t (∇ = 35,20 m³) | plena carga con residuos (máxima carga, 4.3.1.1); salida 35,65 t; hidrostática de referencia a T = 0,980 m: 34,88 t | A4-36/38 |

Las dimensiones salen de la regresión (B = 6,11 m contra 6,00 m adoptado; D = 2,44 m contra 2,45 m) y se contrastan con los BWB (B interpolada 6,16 m); el calado y el desplazamiento resultan del cierre por pesos y de la forma del casco (sección 3), no se imponen. Verificaciones de la Ordenanza [1], con el Δ de diseño (la Ordenanza define Lw y ∇ “en máxima carga”):
EQ|5|Lw / ∇^{1/3} = 19,50 / 35,20^{1/3} = 19,50 / 3,277 = **5,95** > 4,2   (art. 4.3.1.1; con 34,03 m³ da 6,02)
EQ|6|fb_{mín} = 75·Lw + 230 = 75 × 19,5 + 230 = **1 692 mm**   (art. 4.3.1.2, navegación costera: Río de la Plata)
EQ|7|Δ = ρ·∇ = 1,025 × 35,20 = **36,08 t**   (con ∇ = 34,03 m³ de la hidrostática de referencia: 34,88 t)
TABLA|Verificaciones de la Ordenanza 4-17 sobre las dimensiones principales (ordenadas por artículo)
| Artículo | Requisito | Valor de diseño | Resultado |
|---|---|---|---|
| 4.3.1.1 | Lw/∇^{1/3} > 4,2 (máxima carga) | 5,95 (∇ = 35,20 m³) | cumple |
| 4.3.1.2 | fb en Ppr a media carga ≥ 1 692 mm | 2 095 mm (cubierta 3,05 m) | cumple (+24 %) |
| 4.3.1.3 | 3 < Lw/b < 5 | 3,69 (bwl 5,285 m); 3,58 (b 5,45 m) | cumple |
| 4.3.3.1 | v/√Lw > 4 (control; el procedimiento de excepción 4.3.3 no se aplica porque el proyecto cumple el Agregado 2) | 4,76 | cumple a modo de control |
| 4.3.3.4 | Lw ≥ 16 m | 19,50 m | cumple |
| 4.4.4 | Cubierta continua, sin borda (≤ 150 mm) | regala 100 mm | cumple |
| 4.11 | 21 kn al 90 % de MCR, carga completa, mar calmo | 22,8 kn | cumple |
| Agregado 2 | LOA ≥ 21 m y v ≥ 14 kn (Bahía Blanca, Río de la Plata) | 21,00 m; 21 kn | cumple |
Lw/∇^{1/3} tiene un margen amplio (el criterio está pensado para cascos más pesados); condicionan Lw/b ≥ 3 (b no debe superar 6,5 m) y v/√Lw. El francobordo se mide desde la flotación hasta la cubierta en la perpendicular de proa (3,05 m); el mínimo exigido de 2,65 m de altura de cubierta sobre la línea base se supera con holgura gracias al arrufo (cubierta en la roda 3,40 m), lo que mejora el secado de la cubierta de proa y la visibilidad de embarco. La eslora de reglas (19,58 m) es 0,4 % mayor que Lw.

## 2.5 Coeficientes de fineza y posición del centro de carena
EQ|8|C_{B} = ∇ / (Lw·b_{wl}·T) = 34,03 / (19,50 × 5,285 × 0,98) = **0,337**
EQ|9|C_{P} = ∇ / (A_{m}·Lw) = 34,03 / (2,457 × 19,50) = **0,71**   (C_{M} = A_{m}/(b·T) = 0,474)
Valores resultantes de la forma del casco con astilla de proa P1 (no impuestos), a T = 0,98 m: CB = 0,337, CP = 0,710, CM = 0,474, CWP = 0,744 (Lw y bwl; superficie mojada estática 83,7 m², Am = 2,457 m², Awp = 76,7 m², sin espejo). Antes de definir la forma se adoptaron objetivos de fineza para un semiplaneante de pantoque duro y popa de espejo (CB 0,36; CP 0,68; CM 0,53; CWP 0,78; LCB 0,42 Lw); la forma resultante da LCB 0,430 Lw. Con la serie NTUA (3.5) se verificaron CB, bwl/T, S/√(∇·Lw) y el rango de astilla; CP, CM y CWP no están publicados en esa serie y siguen como estimaciones. Relaciones verificadas contra fuente: Lw/b = 3,69 (3–5, Ord. 4.3.1.3), Lw/∇^{1/3} = 6,02 con el casco de referencia (> 4,2; 5,95 en plena carga), b/T = 5,4 (1,72–10,21, serie Sklad) y régimen de semiplaneo (Fn_L = 0,78 > 0,65; Fn_∇ = 1,91 < 3,0, Radojčić et al. [5]).
TABLA|Coeficientes y relaciones: objetivo inicial, resultado de la forma y rango de referencia (calculos/agente3/r08_coeficientes.csv; serie NTUA: A3-N02)
| Coeficiente | Objetivo inicial (A3-08) | Resultado de la forma (P1) | Rango de referencia | Fuente / estado |
|---|---|---|---|---|
| CB (∇/Lw·b·T) | 0,36 | 0,337 | 0,34–0,51 (serie NTUA, CDL 3,00–4,23) | V: serie NTUA [14], Tabla 1 (ρ supuesto 1 000 kg/m³); borde inferior del rango |
| CP | 0,68 | 0,710 | 0,62–0,75 | [EST] Larsson–Eliasson/Compton (no verificados) |
| CM | 0,53 | 0,474 | 0,45–0,65 | [EST]; cota geométrica por la sección en V |
| CWP | 0,78 | 0,744 | 0,75–0,85 | [EST] popa de espejo ancha |
| LCB (desde el espejo) | 0,42 Lw | 0,430 Lw (8,385 m) | serie NTUA: 0,36–0,40 Lw (ambiguo) | V con ambigüedad: la serie lo tiene más a popa; no respalda adelantarlo más |
| Lw/b | – | 3,69 | 3–5 (Ord.); serie NTUA 4,29–5,93 | V: Ord. 4.3.1.3; fuera (−14 %) del rango de la serie |
| b/T | – | 5,40 | 1,72–10,21 (Sklad); serie NTUA 3,5–6,1 | V |
| Lw/∇^{1/3} | – | 6,02 (5,95 en plena carga) | > 4,2 | V: Ord. 4.3.1.1 |
| S/√(∇·Lw) | – | 3,27 | serie NTUA 2,7–3,3 | V; extremo alto |
| Régimen | – | Fn_L 0,78; Fn_∇ 1,91 | Fn_L > 0,65 y Fn_∇ < 3,0 = semiplaneo | V: Radojčić et al. [5] |
FIG|entregables/C0/informe/figuras/v7_coeficientes.png|15.5|Coeficientes de fineza y LCB: objetivo, resultado y rangos de referencia (v7; entregables/C0/scripts/figuras_c0.py).
El CM de 0,474 no es un resultado libre: está acotado por la sección en V. Con astilla β y semimanga de pantoque b/2, la altura del pantoque sobre la quilla es (b/2)·tanβ ≈ 0,99 m (β = 20°) ≈ T = 0,98 m: el pantoque queda justo en la flotación y la sección es casi un triángulo (CM = 0,50); la sección maestra real da 0,474. Un CM de 0,57–0,89 (rango Sklad, pantoque redondo) no es alcanzable con casco de pantoque duro, deadrise 20° y b/T = 5,4. Por eso el CM quedó bajo el supuesto inicial (0,53) y, a CB casi igual, CP subió de 0,68 a 0,71 (CP = CB/CM). A Fn_L = 0,78 un CP alto significa extremos llenos y popa de espejo ancha, habitual en semiplaneo [EST]; CWP 0,744 reduce el área de flotación (TPC 0,786 t/cm) pero el BMt alto (4,0 m) se debe a la manga (b/T = 5,4).
El LCB a 0,430 Lw (7 % a popa de la sección media) es coherente con la práctica de LCG de 0,40–0,45 L en semiplaneo (primera razón, hidrodinámica): con Savitsky libre la resistencia baja ≈ 1 kN por cada 1 % Lw que el LCG avanza, valor que es cota superior porque con Lk acotado el efecto es menor; la segunda razón, secundaria, es el trimado estático: LCG − LCB = 1 % Lw = 0,195 m da un asiento de ≈ 8 cm (MTC 0,907 t·m/cm); el LCB se movió de 0,415 a 0,430 Lw para que el LCG (0,419–0,420 Lw, fijado por el arreglo de pesos) quede a −1,0…−1,1 % Lw. El rango de LCB es [EST] hasta contar con la fuente (Larsson–Eliasson, [5], no verificada).

## 2.6 Pesos del buque en rosca
El peso en rosca se estima por grupos con coeficientes tipo Watson/Parsons [5] calibrados con la muestra (ajuste propio; no hay regresión publicada para 15–22 m en aluminio). Para el casco de aluminio:
EQ|10|W_{casco} = K·Lw·B·D = 0,050 t/m³ × 19,50 × 6,00 × 2,45 m³ = **14,33 t**
Se adopta aluminio naval. Acero: rosca 32,5 t (+9,7 t, +43 % respecto de la rosca de aluminio de la Opción A, 22,8 t), Δ 37,9 t y MCR 1 078 kW en el caso con la Opción A (A4-02); solo el MED-P16 de la muestra es de acero. Los márgenes acordados entre A3 y A4 son: margen de diseño de peso del 15 % sobre la suma de grupos (σ de predicción de rosca en aluminio ≈ 10,3 % [7]) y peso de motores de 2,4 kg/kW (Scania DI13: 1 295 kg a ~540 kW [6]). **El margen suma, no absorbe (A4-27/36):** la habilitación nueva (2 cuchetas, toilette, cocina, escaleras, escapes, ventanas, aislación, ventilación; 14 ítems, 0,581 t) y la electricidad de hotel (0,100 t) son alcance definido y se suman a la base; el margen del 15 % se recalcula sobre la base nueva (3,968 t). Absorberlos habría dejado el margen en 13,2 %.
TABLA|Peso en rosca por grupos, v7 (x desde el espejo, z desde la línea base). Fuentes: calculos/agente3/salida_c04/arreglo_general.json (centros propuestos y nuevos ítems), calculos/agente4/cierre_v7/salida/cierre_v7.txt
| Grupo | Peso [t] | LCG [m] | VCG [m] |
|---|---|---|---|
| Casco (aluminio, K = 0,050) | 14,333 | 8,97 | 1,35 |
| Superestructura | 2,935 | 10,25 | 3,95 |
| Motores y reductores (2,4 kg/kW) | 2,958 | 7,25 | 1,23 |
| Ejes, hélices y timones | 0,874 | 3,00 | 0,40 |
| Sistemas eléctricos (4 baterías, 4.9.1) | 0,710 | 3,80 | 1,20 |
| Tuberías y fluidos de motor | 0,462 | 7,00 | 0,90 |
| Gobierno y contra incendio | 0,500 | 1,60 | 1,20 |
| Ventilación y HVAC | 0,350 | 8,50 | 3,30 |
| Habilitación y butacas | 1,851 | 9,70 | 3,45 |
| Navegación y comunicaciones | 0,150 | 9,50 | 5,90 |
| Cubierta, fondeo y defensas | 0,650 | 12,50 | 2,70 |
| Habilitación nueva (A3-40/41: cuchetas, toilette, cocina, escaleras, escapes, ventanas, ventilación, aislación; 14 ítems) | 0,581 | 9,36 | 2,34 |
| Electricidad de hotel (inversor, banco de servicio, cables; A4-27) | 0,100 | 3,80 | 1,20 |
| Margen de diseño (15 %) | 3,968 | 8,78 | 1,75 |
| **Peso en rosca** | **30,422** | **8,57 (0,439 Lw)** | **1,82** |
Control: rosca/(LOA·B) = 0,241 t/m², entre el Naiad 17,3 m de aluminio (0,217) y las lanchas de GRP (0,27–0,29). Sensibilidad: con una rosca 10 % mayor, adicional al margen del 15 % ya incluido, el cierre de A4-08 (con la base anterior, no recalculado en v7) daba +3,5 t de Δ y +12 % de MCR, lo que exigiría 2 × 580–600 kW; es el riesgo principal de la estimación de pesos y se retoma en la sección 5.

## 2.7 Porte bruto en la condición de diseño
TABLA|Porte bruto en la condición de salida (consumibles 100 %, residuos 0). Fuente: A4-01, A4-04, A4-14, A4-38
| Ítem | Masa [t] | Cálculo |
|---|---|---|
| Combustible (4 214 L netos = 4 434 L geométricos × 0,98 × 0,97 de factor estructural) | 3,582 | 4 214 L × 0,85 t/m³ [EST]; útiles 4 150 L (3,53 t) = 300 MN a 21 kn + 20 % de reserva |
| Personas y equipaje (11) | 1,015 | 8 × (75 + 20) + 3 × (75 + 10) kg |
| Equipos de seguridad removibles | 0,275 | balsa de 12 personas, 12 chalecos, 4 aros, pirotecnia (masas de catálogo [EST]) |
| Agua dulce | 0,200 | 200 L útiles (150 L/día con 11 personas más margen, verificado en A3-37) |
| Aceite lubricante limpio | 0,107 | 120 L netos |
| Víveres | 0,050 | 3 kg/persona/día [EST] |
| Aguas negras, grises, aceite sucio, sentinas (en salida: 0) | 0 (0,424 t en plena carga) | tanques vacíos al salir |
| **Porte bruto (salida)** | **5,23** | plena carga con residuos al 100 % (+0,424 t): **5,65 t** (condición de diseño) |
EQ|11|Δ = W_{rosca} + DW = 30,42 + 5,65 = **36,08 t** (plena carga, condición de diseño)   ;   30,42 + 5,23 = 35,65 t (salida)


## 2.8 Potencia propulsiva y propulsión
### 2.8.1 Método 1: Savitsky (1964) con el casco real
Se resuelve el equilibrio de fuerzas y momentos del casco prismático planeante [5], con el **Δ de diseño de 36,08 t** (plena carga), KG = 1,826 m, LCG = 8,183 m, b = 5,15 m (manga de pantoque media real), β = 19,14° en el CG, eje inclinado ε = 9,9° (8,5° más 1,4° de quilla elevada), apéndices +12 % y resistencia del aire con Cd = 0,8. Con τ en grados y V en m/s:
EQ|12|C_{L0} = τ^{1,1} · (0,012·λ^{1/2} + 0,0055·λ^{5/2} / C_{v}^{2}) = 4,10^{1,1} × (0,012 × 3,016^{1/2} + 0,0055 × 3,016^{5/2} / 1,520^{2}) = **0,276**
EQ|13|C_{Lβ} = C_{L0} − 0,0065·β·C_{L0}^{0,6} = 0,276 − 0,0065 × 19,14 × 0,276^{0,6} = **0,218** = N / (½·ρ·V²·b²)
Con ρ = 1 025 kg/m³ y V = 10,80 m/s, N = 0,218 × ½ × 1 025 × 10,80² × 5,15² = 346,4 kN (igual a Δ·g·cosτ − T·sinε). Las incógnitas τ, λ y el empuje T resultan del equilibrio de fuerzas y momentos: τ = 4,10°, λ = 3,016 (relación mojada media/manga), eslora mojada de quilla Lk = λ·b + b·tanβ/(2π·tanτ) = 15,53 + 3,97 = 19,50 m. En el equilibrio libre da Lk = 22,69 m = 1,16 Lw (> 1, fuera de validez; τ = 3,29°, R = 38,7 kN), por lo que se adopta la resistencia **acotada con Lk = Lw**: sin acotar se subestimaría R un 8,6 % y la MCR requerida (≈ 970 kW en lugar de 1 060 kW) (A4-34). Se aplicó el factor V1 de Savitsky con la forma completa de [7]: V1 = 10,68 m/s.
EQ|14|D_{f} = ½·ρ·V_{1}²·S·(C_{f} + ΔC_{A}) = ½ × 1 025 × 10,68² × 84,7 × (0,00199 + 0,0004) = **11,81 kN**   (S = λ·b²/cosβ = 84,7 m²; C_{f} ITTC-57 con Re = 1,4·10^{8}; ΔC_{A} = 0,0004)
EQ|15|R_{casco} = N·sinτ + D_{f}·cosτ = 346,4 × sin 4,10° + 11,81 × cos 4,10° = 24,76 + 11,78 = **36,54 kN**
EQ|16|R = R_{casco} + R_{apend} + R_{aire} = 36,54 + 0,12 × 36,54 + 1,41 = 36,54 + 4,39 + 1,41 = **42,3 kN**   (R/Δ = 0,120)
EQ|17|P_{E} = R·V = 42,3 kN × 10,80 m/s = **457 kW**
EQ|18|P_{B} = P_{E} / (η_{D}·η_{S}·η_{G}) = 457 / (0,58 × 0,98 × 0,97) = **830 kW** (calma); con margen de servicio de 15 %: P_{B,serv} = 830 × 1,15 = **954 kW**
EQ|19|MCR = P_{B,serv} / 0,90 = 954 / 0,90 ≈ **1 060 kW** → 2 × 519 = 1 038 kW instalados (−2,1 %)
Rendimientos: η_{o} = 0,58 (η_{H} = η_{R} = 1,00; Z = 5, carga alta, 21 kn; 0,62 queda como objetivo de la hélice en C2), η_{S} = 0,98, η_{G} = 0,97, η total = 0,551. El margen de servicio del 15 % cubre mar (resistencia añadida 15–25 % con Hs ≤ 4 m, no verificada en `fuentes/`), ensuciamiento y envejecimiento; no entra en el chequeo 4.11 (calma, casco limpio). **Se mantiene 2 × 519 kW** aunque la MCR requerida supera en 2,1 % la instalada: la diferencia está en el borde del error del método (±2 %), con ηo = 0,62 la MCR requerida baja a 992 kW (−4,5 %), y la hélice preliminar da ηo ≈ 0,61 (2.8.3). **Verificación 4.11:** con MCR = 1 038 kW, al 90 % la lancha alcanza **22,8 kn ≥ 21 kn** en calma (20,7 kn con +15 % de mar; con ηo 0,62: 23,9 y 21,7 kn); 21 kn en calma se obtiene con el 80 % de MCR.
FIG|entregables/C0/informe/figuras/v7_curva_R_PE.png|14|Curva de resistencia y potencia efectiva contra velocidad, Δ = 36,08 t (Savitsky acotado válido para Cv ≥ 1; Mercier–Savitsky solo como cota). Recalculada para v7 con entregables/C0/scripts/figuras_c0.py.

### 2.8.2 Método 2: contraste con la serie NTUA, con Mercier–Savitsky y con la regresión de potencia
**Serie NTUA.** Grigoropoulos y Loukakis [14] ensayaron una serie sistemática de doble pantoque con popa de espejo ancha (5 modelos, L/B = 4,00–7,00, CDL = ∇/(0,1·Lwl)³ = 1,00–4,23, pre-planeo Fn = 0,50–0,90). El paper no da ecuaciones: el coeficiente residual C_R = R_R/(½ρ·WS·V²) está graficado contra Fn (F06) y transcripto en tablas para L/B 4,00 y CDL 4,23 (F07); las lecturas gráficas del Agente 4 difieren de la tabla de F07 en ≤ 1,5 % (A4-23). Se usa con superficie mojada y Lwl estáticos, C_F de ITTC-57 y ΔC_A = 0,0004, igual que el Savitsky del proyecto. **Validez:** Fn = 0,78 está dentro del rango (0,50–0,90), pero el casco queda **fuera de la serie en dos ejes**: CDL = 35,20/(0,1 × 19,5)³ = 4,75 (4,59 con el volumen de referencia) frente a un máximo de 4,23 (+12 %), y L/B = 3,50 (LOA/B) frente a un mínimo de 4,00; además la serie es de doble pantoque con fondo alabeado y el casco del proyecto es de pantoque simple. Por eso se usa como contraste con extrapolación declarada (lineal en CDL con 3,62–4,23 y lineal en L/B con 4,00–4,75), no como método de diseño.
TABLA|Resistencia a 21 kn, Δ = 36,08 t: Savitsky acotado contra serie NTUA y Mercier–Savitsky (entregables/C0/scripts/calc_c0_v7.py; equivalentes con base anterior en A4-21)
| Método | C_R·10³ | R casco [kN] | R total [kN] | PE [kW] | contra Savitsky |
|---|---|---|---|---|---|
| Savitsky acotado (método de diseño) | – | 36,5 | **42,3** | 457 | – |
| NTUA central (extrapola CDL y L/B) | 4,8 | 36,4 | **42,2** | 456 | −0,3 % |
| NTUA, solo CDL extrapolado (L/B 4,00) | 5,4 | 39,3 | 45,4 | 491 | +7,3 % |
| NTUA, solo L/B extrapolado (CDL 4,23) | 4,2 | 32,9 | 38,3 | 414 | −9,5 % |
| NTUA sin extrapolar (cota) | 4,7 | 35,6 | 41,3 | 446 | −2,5 % |
| Mercier–Savitsky (semiángulo de entrada 10° [EST]) | – | 49,0 | 56,3 | 609 | +33 % |
Las dos extrapolaciones se compensan (más CDL sube C_R, menos L/B lo baja); la banda honesta es de **±8–10 %**, no el −0,3 % de la central. La relación R/Δ es 0,120 con Savitsky y 0,119 con NTUA: dos fuentes independientes (teoría de casco prismático planeante y experimentos de remolque de una serie de pre-planeo) coinciden. **NTUA corrobora Savitsky y no respalda Mercier–Savitsky** (+33 %), que ya se descartaba como cota alta: su reconstrucción desde la fuente es incierta, fue calibrado con la serie Sklad y pediría ≈ 1 100 kW de freno en calma a 21 kn, inverosímil frente a la lancha comparable. **No se baja el motor:** con NTUA central la MCR requerida sería 1 057 kW (−0,3 %) y con la banda ±8–10 % entre 960 y 1 140 kW. La incertidumbre de la resistencia es ±20–30 %; se recomienda ensayo de remolque o CFD en C2 antes de comprometer motor.
EQ|20|P_{inst} = 16,9 · (Δ·V)^{0,630} = 16,9 × (36,08 × 21)^{0,630} ≈ **1 101 kW**   (n = 42, σ_{ln} = 0,25; banda ±1σ: 860–1 410 kW)
La regresión de potencia de la muestra (F01 y planilla de la alumna; `calculos/agente4/muestra.py`) da ≈ 1 101 kW para Δ = 36,1 t y 21 kn, consistente con los 1 038 kW de MCR (−6 %); la regresión P–LOA (1 331 kW, σ = 242 kW) es más alta porque la muestra instala potencia para 24–30 kn. El coeficiente Admiralty Δ^{2/3}·V³/P_{B} del diseño es 122 (con PB de calma; 106 con PB de servicio), contra ≈ 188 del Hart ORC 181 a 27 kn (más eficiente a mayor velocidad). El BWB Pilot 20 WP (956 kW instalados, 22 kn de servicio [3]) se contrasta en 2.9.

### 2.8.3 Propulsión: hélice, línea de ejes y evaluación del túnel
**Motores (preliminar, ratings a confirmar con el fabricante [6]):** 2 × ≈ 520 kW de la clase Scania DI13 (331–772 kW según rating) o Volvo Penta D16MH (551 kW), con reductor angular (down-angle) clase ZF 665 [familia no verificada]. Dos motores y dos líneas de ejes cumplen 4.7.1; 2 baterías por motor y un alternador por motor cumplen 4.9; dos timones telecomandados con dos circuitos hidráulicos independientes cumplen 4.10 (el diámetro táctico ≤ 3 L se calcula en C2).
**Hélice preliminar (A4-30/32/37).** Se calculó una hélice de óptimo de Betz/Prandtl con pérdidas de perfil (Adkins y Liebeck 1994, citado de memoria, no está en `fuentes/`: verificación pedida al Agente 2), con cavitación por el criterio de Keller (K = 0,20 para bimotor; fórmula clásica sin fuente en `fuentes/`); Burrill no se calculó por falta de curvas y no se atribuye ningún valor a Gerr (F16, texto no accesible). El empuje de diseño es 22,1 kN por hélice en calma y 25,4 kN con +15 % de mar (se diseña a servicio), con w = t = 0,05 y Va = 10,26 m/s. Con cinco palas la carga es alta: Keller exige Ae/A0 = 1,12 con D = 0,85 m, 1,02 con D = 0,90 m y 0,94 con D = 0,95 m. El óptimo está en 800–850 rpm (relación de reducción ≈ 2,5; el BWB usa ZF 665V con i = 2,517, F09) y con 1 000 rpm la velocidad de punta llega a 45–52 m/s (riesgo de erosión y ruido). **Se adopta D = 0,90 m, cinco palas, ≈ 850 rpm, Ae/A0 ≈ 1,0**, con ηo +0,01 respecto de D = 0,85 m (calibrado 0,61; valen las diferencias, no el absoluto). El diseño de potencia sigue con ηo = 0,58 (extremo conservador) y 0,62 solo para el consumo esperado.
**Línea de ejes.** Motores en y = ±1,10 m (brida en x = 6,00 m, pasillo central de 1,10 m), eje a **9,0°** con el reductor angular (descenso de 0,22 m; con reductor directo sería 11,6°), salida por el fondo en x = 3,87 m, tramo expuesto de 2,57 m con soporte (P-bracket o botella) en x = 2,4 m; centro de hélice en (x = 1,30 m; y = ±1,75 m; z = 0,215 m). Huelgos: punta–casco 0,136 m (15 % de D; orientativo 15–20 % de D, F18 no verificado), punta–punta 2,60 m (2,9 D), punta exterior–pantoque 0,40 m (44 % de D), plano de hélice–eje de mecha del timón 0,90 m (1,0 D); la punta inferior queda en z = −0,235 m (0,52 m bajo la quilla local: requiere skeg o protección). **Calado navegacional** 1,253 m con la flotación trimada (1,215 m estático). **Cobertura de la hélice** (flotación − punta superior) 0,32–0,35 m = 0,35–0,39 D, menor que el 0,5 D deseable (práctica sin fuente): es la única verificación geométrica no cumplida del arreglo (4.3), aceptada como excepción justificada y tema abierto de C2 (riesgo de ventilación a 6–8 kn en maniobra).
**Ángulo eje–flujo ψ.** El ángulo del eje con la dirección del flujo no es el de 9°: sumando la elevación (8,9°), el trimado dinámico (4,10°) y la divergencia en planta (7,9°; brida en y = 1,10 m, hélice en y = 1,75 m) resulta **ψ ≈ 15° [EST]** (A3-48, A4-30/37). El costo estimado es ≈ 3,7 % de ηo con una pérdida de 0,25 %/° [EST, sin fuente: Gerr no accesible, pedido a A2 vigente], contenido en el rango 0,58–0,62. Ninguna reubicación de motores o de hélice gana más de 0,4° (`calculos/agente3/salida_c04/eje_psi.txt`). Es un tema abierto de C2: no pasar de ψ ≈ 15° sin confirmar con el fabricante el descenso real del reductor (0,20–0,30 m [EST]).
**Evaluación del túnel (Blount, F17) y decisión de no usarlo.** El túnel de hélice se evaluó con las reglas de Blount (techo del túnel ≤ 15° a Fn_∇ ≤ 2,5, X/D = 0,5–0,6, d/D = 0,5–3 %, túnel ≤ 40 % de D):
TABLA|Alternativas de hélice con y sin túnel (A4-31; flotación estática en x 1,3 = 1,018 m con asiento)
| Alternativa | D [m] | centro z [m] | elevación / ψ [°] | cobertura estática [m] (D) | Keller Ae/A0 | ηo | MCR req. [kW] | calado navegac. [m] |
|---|---|---|---|---|---|---|---|---|
| A. angular, sin túnel, D 0,85 | 0,85 | 0,256 | 8,4 / 14,7 | 0,338 (0,40 D) | 1,12 | 0,600 | 1 017 | 1,188 |
| A0d. reductor directo, sin túnel | 0,85 | 0,256 | 11,0 / 17,0 | 0,338 | 1,12 | 0,597 | 1 022 | 1,188 |
| A'. sin túnel, hélice bajada a 0,5 D | 0,85 | 0,168 | 9,4 / 15,6 | 0,425 (0,50 D) | 1,11 | 0,599 | 1 017 | 1,275 |
| **R. sin túnel, D 0,90, 850 rpm (adoptada)** | 0,90 | 0,215 | 8,9 / 15,1 | 0,353 (0,39 D) | 1,02 | 0,610 | 1 000 | 1,253 |
| T20. túnel de 20 %, angular | 0,85 | 0,531 | 5,1 / 12,1 | **0,063 (0,07 D)** | 1,14 | 0,601 | 1 014 | 0,913 |
| T20d. túnel de 20 %, directo | 0,85 | 0,531 | 7,8 / 14,2 | 0,063 | 1,14 | 0,598 | 1 020 | 0,913 |
| T30. túnel de 30 %, angular | 0,85 | 0,621 | 4,1 / 11,3 | **−0,027 (sobre la flotación)** | 1,15 | 0,602 | 1 014 | 0,823 |
El túnel **no mejora la inmersión, la empeora**: con 20 % el techo llega a la flotación estática y la cobertura baja a 0,07 D; con 30–40 % la hélice queda emergida en reposo. Sirve a velocidad (techo inundado por la corriente) pero a 6–8 kn, régimen de la maniobra de embarco, hay riesgo de aire y ventilación. Sus ventajas son pequeñas: elevación del eje 8,4° → 5,1° (ψ −2,6°, ηo +0,2 %), calado −0,3 m (no es restrictivo: 1,25 m contra 1,4 m del BWB) y reductor directo viable. Sus costos: volumen quitado 0,40 m³ (0,41 t) con 20 % y 0,62 m³ con 30 %; LCB +0,087 m / +0,136 m, lo que lleva LCG − LCB de −1,0 % a −1,45 % / −1,70 % Lw (fuera de ±1 %); resistencia +2,0 % / +2,5 % [EST, F17 no da cifra] y MCR +2 %; huelgo punta–túnel de 3 % de D, que sube las presiones inducidas a frecuencia de pala (Blount, Fig. 8) en un casco liviano de aluminio. **Decisión: no hacer túnel** (A4-32, confirmada en A3-49/A4-37): (1) no resuelve el problema planteado (cobertura 0,35–0,40 D) y lo agrava; (2) la cavitación casi no depende de la inmersión (−3,4 % de presión estática al bajar el eje 0,35 m); (3) cuesta +2 % de resistencia, 0,4–0,6 t de flotabilidad de popa y −0,5 % Lw de LCG − LCB para ganar ≈ 0,2 % de ηo; (4) el túnel se justificaría con calado limitado (aquí 1,25 m < 1,4 m) o eje > 10° (aquí 9,0°). Tampoco se adopta el “pocket” (rebaje parcial del casco sobre la hélice) de A3-49: cobertura de 0,17 D a cambio de −2° de ψ, +0,5 % de ηo [EST] y +0,8–2 % de R [EST]. Queda **reservado, no modelado**, el espacio de un túnel T20 por banda (ancho 0,90 m, y = ±1,75 m, x = 0–2,62 m, techo en z = 0,98 m, entrada con 12°) por si el ensayo o el armador lo exigieran en C2.

## 2.9 Combustible y autonomía
EQ|21|Q = P_{B,serv} · sfoc / ρ_{comb} = 954 kW × 0,215 kg/kWh / 0,85 kg/L = **241 L/h**   (205 kg/h);   q = 241,3 / 21 kn = **11,49 L/MN**
EQ|22|Aut = V_{útil} / q = 4 150 L / 11,49 L/MN = **361 MN** a 21 kn (301 MN con 20 % de reserva)
Tiempo de 300 MN a 21 kn: 14,29 h; 3 447 L; con +20 % de reserva, 4 137 L ≤ 4 150 L (la reserva real es de 703 L = 20,4 % del consumo de la misión). El sfoc de 0,215 kg/kWh proviene de las fichas de motores (192–225 g/kWh a plena carga [6]), no de la planilla de la alumna. **Evolución del tanque:** con la cadena de A4-25 (4 083 L) la reserva real era 18,4 % (A7); A4-35 y A4-38 lo llevaron a **4 150 L útiles** (+67 L, +1,6 % de volumen): dos tanques integrales de aluminio 5083 simétricos en x = 2,50–5,05 m, |y| = 1,95–3,20 m, z ≤ 1,949 m, con 2 217 L geométricos cada uno (4 434 L), neto al 98 % × 0,97 de factor estructural 4 214 L y útil 4 150 L. Contraste: la regresión de fichas da 3 717 L a 21 m; el volumen geométrico de diseño es +19 % y el útil +12 %, dentro de 1σ.
**Consumo de diseño, esperado y de referencia.** El consumo de 11,49 L/MN es el de servicio con margen de proyecto (90 % de la MCR con el 15 % de mar, ηo conservador 0,58); no es el consumo previsto en la operación en calma. Se separan dos cifras:
TABLA|Consumo a 21 kn: diseño y esperado (entregables/C0/scripts/calc_c0_v7.py; cascada de A4-22 recalculada con v7)
| Paso | PB [kW] | sfoc [kg/kWh] | L/h | L/MN | Autonomía [MN] (con 20 % de reserva) |
|---|---|---|---|---|---|
| 0. Diseño: servicio con +15 %, ηo 0,58 | 954 | 0,215 | 241 | **11,49** | 361 (301) |
| 1. Sin margen de servicio (calma, casco limpio) | 830 | 0,215 | 210 | 9,99 | 415 (346) |
| 2. Con ηo 0,62 (hélice adaptada, C2) | 776 | 0,215 | 196 | 9,35 | 444 (370) |
| 3. **Esperado**: ηo 0,62 y sfoc 0,205 (75 % de MCR) | 776 | 0,205 | 187 | **8,91** | 466 (388) |
El tanque no se reduce aunque el consumo esperado sea 22 % menor: el 15 % es margen de diseño acordado, el Río de la Plata exige mar y corriente, y el tanque ya está cerrado en el arreglo; si C2 confirmara ηo ≥ 0,62 podría reconsiderarse. **Contraste con el BWB 20 WP y otras lanchas.** El BWB 20 WP declara 150 L/h a 22 kn (6,8 L/MN) sin condición de carga; ese dato corresponde a ≈ 593 kW al eje, el 62 % de sus 956 kW (potencia parcial en calma), y con 3 000 L da 440 MN (sin reserva). Con el Δ publicado en folleto (≈ 33 t) el modelo A4 da 37 % más con ηo 0,58 y sfoc 0,215, y 16 % más con ηo 0,65 y sfoc 0,205 (A4-24); para reproducir 150 L/h a 22 kn haría falta un Δ de 28 t con esos parámetros (con nuestro casco: 149 L/h = 6,79 L/MN con Δ = 28 t; 159 L/h con 30 t; 174 L/h con 33 t; 191 L/h = 8,67 L/MN con 36,08 t). La brecha se explica entonces por el margen de servicio (−13 %), por ηo y sfoc, y por el desplazamiento no declarado del BWB, y no es una prueba de error de R (NTUA coincide con Savitsky ±8–10 %). Las diez lanchas de F10 (15–23 m) declaran 6,4–8,6 L/MN: el consumo esperado de 8,9 L/MN queda en el extremo alto de esa banda y el de diseño, de 11,49 L/MN, 1,3 a 1,8 veces por encima; los otros BWB dan 11,2 L/MN (17 WP, 25 kn) y 10,0 L/MN (22 WP, 25 kn), ya a velocidades mayores. Se cubre el viaje redondo Buenos Aires–Recalada de 260 MN con ≈ 2 910 L, el 70 % del combustible útil.

## 2.10 Centro de gravedad: KG y LCG
EQ|23|KG = Σ(w_{i}·z_{i}) / Σ w_{i}
EQ|24|LCG = Σ(w_{i}·x_{i}) / Σ w_{i}
Con los pesos de 2.6 y 2.7 y los centros reales de los tanques por nivel (módulo de tanques de A4, [13]); LCB y KMt son los de la flotación de equilibrio de cada condición (con asiento). El cierre v7 se corrió en el modo “suma” (A4-27/36):
TABLA|Condiciones de carga v7: desplazamiento, centros, calado y trimado (calculos/agente4/cierre_v7/salida/cierre_v7.txt)
| Condición | Δ [t] | LCG [m] (Lw) | KG [m] | T (Lw/2) [m] | LCB equil. [m] | LCG − LCB | Asiento | KMt sin / con asiento [m] | GMt sólido sin / con asiento [m] |
|---|---|---|---|---|---|---|---|---|---|
| Plena carga (consumibles y residuos 100 %): condición de diseño | 36,08 | 8,183 (0,420) | 1,826 | 0,988 | 8,377 | −1,00 % Lw | 7,9 cm por popa | 4,680 / 4,816 | 2,85 / 2,99 |
| Salida (consumibles 100 %, residuos 0) | 35,65 | 8,175 (0,419) | 1,840 | 0,983 | 8,382 | −1,06 % Lw | 8,3 cm por popa | 4,672 / 4,818 | 2,83 / 2,98 |
| Llegada (10 % consumibles, residuos 100 %) | 32,53 | 8,613 (0,442) | 1,865 | 0,956 | 8,407 | +1,05 % Lw | 6,9 cm por proa | 4,627 / 4,507 | 2,76 / 2,64 |
**KMt con asiento.** KMt = KB + BMt, con BMt = I_T/∇ por integración de Simpson sobre las secciones. Sin asiento a T = 0,980 m (casco con P1): 0,688 + 3,980 = 4,668 m. Con el asiento de equilibrio, mismo ∇, la popa inclinada sumerge secciones más anchas y el momento de inercia de flotación I_T (proporcional a y³) crece, lo que lleva KMt a 4,816 m en plena carga. Es una comprobación numérica de la geometría y no un ajuste; por la sensibilidad (casco de pantoques duros con espejo ancho y 3 puntos por sección) se informan **ambos** valores. Para C1 se recomienda usar el GMt **sin asiento** en plena carga y salida (el menor) y el **con asiento** en llegada, hasta que C1 fije la flotación real. El GMt con superficie libre es prácticamente igual (llegada 2,64 → 2,638 m).

## 2.11 Verificación del calado y del centro de gravedad frente a la carena
**Calado.** La condición de diseño (plena carga, 36,08 t) tiene ∇ = 35,20 m³; el casco a T = 0,980 m desplaza 34,88 t (hidrostática de referencia, Anexo B, sin asiento), de modo que la plena carga requiere +1,2 t, a TPC = 0,786 t/cm son +1,5 cm (0,995 m sin asiento); con el asiento de equilibrio de 7,9 cm por popa el calado en Lw/2 es 0,988 m (Tpp = 1,028 m; Tpr = 0,949 m); el calado medio en el LCF (x = 7,84 m) es ≈ 0,996 m. Las definiciones se rotulan siempre: T de diseño = calado en Lw/2 con asiento (0,988 m); T de referencia hidrostático = 0,98 m; calado navegacional = 1,253 m; el francobordo usa Tpr. Las diferencias (≤ 1,6 cm) son menores que las tolerancias del cierre. En agua dulce (ρ = 1,000, Río de la Plata aguas arriba de la Recalada) el calado de referencia es 0,991 m (+1,1 cm). El calado navegacional de 1,253 m es compatible con el canal de acceso (≈ 1,5 m, a confirmar con cartas del SHN).
### 2.11.1 Calado de diseño previsto
El calado de diseño previsto surge del dimensionamiento inicial (A3-11: T de casco 0,94 m + 0,60 m de hélices y skeg = 1,55 m, y calado de canal ≤ 1,5 m [EST]); no existe un valor impuesto por la Ordenanza. La carena resultante da T = 0,988 m a Lw/2 en plena carga y 1,253 m a la punta de la hélice (D = 0,90 m). Con la misma definición (calado máximo total), la regresión T–LOA de la muestra da 1,575 m (σ = 0,21 m; R² = 0,26): el proyecto queda −20 % (−1,5σ), por debajo de los modelos publicados con hélices (ORC 181 1,55 m; Holyhead 15 m 1,30 m; Naiad 17,3 m 1,50 m; BWB 20 WP 1,4 m; BWB 22 WP 1,6–1,75 m; Damen 2205 1,9 m; los dos últimos sin Δ ni Lw en `fuentes/`). La diferencia con la previsión de 1,55 m se debe a que las hélices quedan menos profundas que lo supuesto (quilla elevada 0,34 m hacia el espejo y eje inclinado a 9°); el casco difiere solo 0,05 m. Referido al casco, los modelos tienen T/Lw ≈ 0,052–0,063 [EST: apéndices de 0,55 m] contra 0,051 del proyecto, de modo que el valor es el extremo de la familia y no un dato fuera de ella. Se adopta T bajo por la condición somera de Bahía Blanca (margen de ≈ 0,25 m al límite de 1,5 m [EST]). Sus costos son CB = 0,337, GMt ≈ 3 m, cobertura de hélice 0,35–0,39 D y rocker de 0,34 m: con pantoque paralelo el volumen requerido (44 m³, ≈ 45 t) no cierra, y el volumen se ajustó afinando el pantoque y subiendo la quilla (3.2). Si C1 o 4.3.3 muestran rolido excesivo, la alternativa evaluada es CB = 0,30 (T de casco 1,10 m, total 1,27 m) con pantoque más angosto, a costa de menor BMt y mayor calado en canal somero.
FIG|entregables/C0/informe/figuras/v7_calado.png|15.5|Calado de diseño frente a la regresión T–LOA, los modelos y la descomposición del calado total (v7; entregables/C0/scripts/figuras_c0.py).
### 2.11.2 Centro de gravedad frente a la carena
A T = 0,98 m (referencia): LCB = 8,385 m (0,430 Lw), LCF = 7,959 m, KB = 0,688 m, BMt = 3,980 m, KMt = 4,668 m (sin asiento; 4,816 m con el asiento de equilibrio, 2.10). El LCG de la plena carga (8,183 m) queda 0,194 m a popa del LCB de equilibrio (−1,00 % Lw), el de la salida 0,207 m (−1,06 %) y el de la llegada 0,206 m a proa (+1,05 %). El criterio de trimado ±1 % Lw es un criterio interno del equipo (A4-05/A4-18) sin fuente normativa [EST]; todas las condiciones caen dentro de ±1,06 % Lw (|asiento| ≤ 8,3 cm = 0,4 % Lw), que se acepta como trimado moderado por popa porque el calado a popa mejora la inmersión de la hélice. El recorrido del LCG por consumo de combustible es de ≈ 0,43 m (2,2 % Lw) con los tanques a popa (x = 3,79 m), que no se puede reducir sin llevar combustible a proa.
EQ|25|GM_{t} = KM_{t} − KG = 4,816 − 1,826 = **2,99 m** (plena carga; con asiento);   2,85 m sin asiento (4,680 − 1,826);   2,64 m (llegada, con asiento)
**KG estándar frente a KG por suma de pesos.** No hay fuente verificada en `fuentes/` para KG/D; los rangos son [EST] de práctica en lanchas rápidas y semiplaneantes (Watson/Parsons y Larsson–Eliasson, no verificados).
TABLA|KG estándar [EST] y KG por suma de pesos (D = 2,45 m; T = 0,98 m)
| Método | KG [m] | KG/D | Observación |
|---|---|---|---|
| KG/D = 0,70 (rango 0,60–0,80) [EST] | 1,72 (1,47–1,96) | 0,70 | estimación independiente |
| KG/T = 1,6–2,2 [EST] | 1,57–2,16 | – | estimación independiente |
| Cierre A4-08 sin arreglo (valor inicial) | 1,65 | 0,67 | grupos con superestructura simple |
| Suma de pesos final v7, plena carga | **1,826** | 0,745 | KG/T 1,85; KG/B 0,30; dentro del rango y +6 % sobre el estándar 0,70 D |
El paso de 1,65 a 1,826 m (+0,18 m, +11 %) se debe a la cabina elevada (piso a z = 2,95 m), la superestructura (2,94 t a KG 3,95 m), las butacas (1,85 t a 3,45 m), el HVAC (0,35 t a 3,30 m), la habilitación nueva (0,58 t, a KG 2,34 m) y el combustible a 1,44 m. No es un error del “estándar”: el arreglo es pesado en altura, pero queda 6 % sobre el medio del rango y 7 % bajo su techo. Compatibilidad con la carena: KG − KB = 1,14 m y KMt − KG = 2,64–2,99 m, de modo que el KG no limita la estabilidad (el GMt alto es característico del casco de 6 m de manga, BMt = 4,0 m). **Piso de cabina a 2,95 m:** los valores v7 ya incluyen el piso a 2,95 m (4.1) en los pesos. La estabilidad completa (superficie libre, criterio aplicable, condición de embarco con prácticos en cubierta, +0,3 m de KG [EST]) es de C1; el GMt (≈ 3 m) es **muy alto**, implica rolido rápido y confort reducido. La superficie libre de combustible ocasiona −0,8 cm de GM (despreciable).

## 2.12 Trimado
EQ|26|asiento = Δ·(LCG − LCB) / MTC = 36,08 × (−0,194) / 0,907 = **−7,7 cm** (plena carga: por popa; la corrida completa de A4, con el MTC de la flotación trimada, da 7,9 cm; calados Tpp 1,028 m y Tpr 0,949 m)
Para cerrar el trimado se tomaron dos medidas (A3-30): (a) subir el LCB del casco de 0,415 a 0,430 Lw (reajustando la forma, sin cambiar Δ, CB ni CP apreciablemente) y (b) correr 0,5 m a popa la cabina y todo su grupo (superestructura, habilitación, HVAC, navegación, personas y víveres), a x = 7,5–13,0 m. No se usó lastre ni tanque de trimado. Con ello se pasó de +0,86 % (salida) y +3,13 % Lw (llegada) por proa a −1,06 % y +1,05 % Lw. El método acotado de resistencia (Lk = Lw) hace a la potencia insensible al LCG; la conclusión es válida pero el contraste con Series 62 o Mercier a 12–16 kn queda pendiente. Con la serie NTUA, un trimado por proa de 0,8° reduce la resistencia y por popa de 0,5° la aumenta (F07); el asiento de 0,23° por popa queda dentro de ese margen.

## 2.13 Valores finales C0 y conciliación entre agentes
Los Agentes 3 y 4 ratificaron el cierre C0 v7 sin objeciones (A3-53, A4-37/38): Δ, T, LCG, KG y asiento por condición coinciden con diferencia ≤ 0,001 t y ≤ 0,004 m (cierre v6 reproducido por v7). Las dos verificaciones no son independientes en cuanto a datos de entrada (los scripts se importan entre sí) pero sí en la verificación del equilibrio. Quedan abiertos cinco puntos [EST] de v7 (5).
TABLA|Resumen de características principales finales (valores canónicos C0 v7, 2.1.1)
| Variable | Valor | Origen |
|---|---|---|
| LOA / Lw / B / b / D | 21,00 / 19,50 / 6,00 / 5,45 / 2,45 m | A3-11, A3-19 |
| T de diseño (plena carga) / T de referencia / calado navegacional | 0,988 / 0,980 / 1,253 m | A4-33/38, A3-30 |
| Δ de diseño / rosca / porte bruto | 36,08 / 30,42 / 5,65 t (salida: 35,65 t; DW 5,23 t) | A4-36/38 |
| CB / CP / CM / CWP (T = 0,98 m) | 0,337 / 0,710 / 0,474 / 0,744 | A3-35 |
| LCB / LCF (T = 0,98 m) | 8,385 m (0,430 Lw) / 7,959 m (0,408 Lw) | A3-35 |
| KB / BMt / KMt sin asiento (con asiento) / KG / GMt | 0,688 / 3,980 / 4,668 (4,816) / 1,826 / 2,85 (2,99) m | A3-35, A4-38 |
| R / PE a 21 kn | 42,3 kN / 457 kW | A4-36 |
| PB,serv / MCR instalado / V al 90 % MCR | 954 kW / 2 × 519 = 1 038 kW / 22,8 kn | A4-36/38 |
| Hélice | Ø 0,90 m, 5 palas, ≈ 850 rpm, eje 9,0°, sin túnel (ψ ≈ 15° [EST]) | A4-30/32/37 |
| Combustible útil / consumo / autonomía | 4 150 L (3,53 t) / 241 L/h = 11,49 L/MN / 361 MN (301 MN con reserva del 20 %) | A4-35/38 |
| TPC / MTC | 0,786 t/cm / 0,907 t·m/cm | A3-35 |


# 3. Formas del casco

## 3.1 Perpendiculares, línea base y referencias
TABLA|Referencias del modelo (A3-16)
| Ítem | Definición adoptada |
|---|---|
| Línea base (z = 0) | canto inferior de la quilla en crujía en el tramo más bajo (x ≈ 10–12 m); la quilla sube 0,34 m en el espejo y hacia la roda |
| Perpendicular de proa (Ppr) | intersección de la roda con la flotación de diseño z = 0,98 m: x = 19,50 m |
| Perpendicular de popa (Ppp) | intersección del espejo con la flotación de diseño: x = 0. Se adopta el espejo y no el eje de mechas (a ≈ 0,40 m a proa del espejo, provisorio) para que Lpp = Lw = 19,50 m |
| Origen y signos | x desde Ppp, positivo a proa; y positivo a estribor; z desde la línea base; cuaderna #n en x = 0,5·n m (#0 = Ppp … #39 = Ppr; tope de roda x = 20,89 m) |
| Eslora de reglas | 19,58 m, mayor que la distancia Ppr–mecha (19,10 m) |
| Referencias para coeficientes | longitud 19,50 m (Lpp); calado de referencia 0,98 m (el calado de diseño en plena carga es 0,988 m en Lw/2 con asiento); densidad 1,025 (mar) y 1,000 (dulce); coeficientes sobre Lw y bwl |
EQ|27|L_{reglas} = 0,96 · L_{85} = 0,96 × 20,40 = **19,58 m**   (L_{85}: eslora en la flotación al 85 % de D, z = 2,083 m)
Estas referencias son las que se cargarán en *Data > Frame of Reference* y *Data > Coefficients* de Maxsurf Modeler; la intersección de la roda con la flotación de diseño define la perpendicular de proa y el espejo, la de popa, según la consigna.
**Paquete del modelo (`entregables/C0/modelo/`).** Los pasos detallados están en `modelo/LEEME.md`; en resumen: (1) importar `casco/casco_3d.dxf` (metros) como curvas y construir el casco por paneles de aristas vivas (quilla, pantoque y trancanil); (2) *Frame of Reference*: perpendicular de popa en x = 0,000 m (espejo en la flotación), perpendicular de proa en x = 19,500 m y línea base en z = 0,000 m; (3) *Coefficients*: longitud 19,50 m y calado 0,98 m; (4) contrastar con `casco/hidrostaticas_mar_1025.csv` (∇ 34,03 m³; LCB 8,385 m; KMt 4,668 m a T = 0,98 m); (5) en Maxsurf Stability importar `tanques/tanques_espacios_3d.dxf` (una capa `TQ_*` por tanque, sólidos recortados por el casco) o crear cajas con los límites de `tanques/tanques_maxsurf.csv`, cargar densidades y permeabilidades (0,97 factor estructural, llenado 98 %) y las condiciones de carga de `tanques/condiciones_carga_c04.csv`.

## 3.2 Descripción de las formas
Casco monocasco de pantoques duros en V, de aluminio, con cubierta corrida sin borda. **Curvas guía:** quilla/roda con 0,34 m de elevación (rocker) en el espejo, recta hasta x ≈ 8,1 m y luego ascendente hasta Ppr, con caída de roda de unos 23°; pantoque en planta con máximo de 2,725 m de semimanga (b = 5,45 m), que se cierra hacia proa desde 0,30 Lw; pantoque en altura derivado del deadrise (zc = zk + hc·tanβ), de modo que la geometría es consistente. **Deadrise** β: 16° en el espejo, 18° a 0,25 Lw, 19,1° en el CG, 20° en la sección media, 27° a 0,75 Lw, **52° a 0,95 Lw y 62° en la roda (astilla de proa P1; antes 38° y 48°)**. **Cubierta:** trancanil con arrufo (2,55 m en el espejo, 2,45 m mínimo en x = 9,75 m, 3,05 m en Ppr, 3,40 m en la roda), combado 0,06 m, línea de margen continua y sin borda (regala 100 mm). **Sección:** fondo en V y costado con abanico creciente hacia proa; espejo plano inclinado 4°. Cuadernas cada 0,5 m (#0 a #41).
**Astilla de proa P1 y casco regenerado.** A partir del contraste con la serie NTUA (3.5) se aplicó la variante P1, que sube la astilla de proa (a 52° y 62°, en línea con los 55–70° de la serie) y reduce el golpeteo y mejora la entrada, casi sin costo: el casco se reajustó (`c03_ajuste.py`) para conservar Δ = 34,88 t a T = 0,98 m y LCB = 0,430 Lw, con lo que el punto de arranque de la quilla elevada pasó de x = 7,08 a 8,14 m y el rocker de 0,338 a 0,342 m. Efecto: KMt 4,693 → 4,668 m, KB 0,691 → 0,688 m, BMt 4,002 → 3,980 m, CWP 0,752 → 0,744, Awp 77,6 → 76,7 m², superficie mojada 84,1 → 83,7 m², LCF 0,413 → 0,408 Lw, MTC 0,951 → 0,907 t·m/cm; CB, CP y CM sin cambio relevante; la potencia no cambia porque Savitsky usa b y β en el CG, no la astilla de proa. El casco regenerado (`calculos/agente3/salida_c03/`) es el de los planos y del paquete `modelo/`.
**Restricción de forma y su costo.** Con pantoque paralelo en toda la eslora el volumen sería 44 m³ a T = 0,98 m (Δ ≈ 45 t); para cerrar Δ ≈ 35 t fue necesario cerrar el pantoque en planta desde 0,30 Lw y levantar la quilla en el espejo (rocker). Es una solución de ajuste de volumen y no un casco optimizado en resistencia; se debe validar con Savitsky/CFD en C2. La forma es preliminar, de rectas por sección (sin superficie NURBS, spray rails ni skeg); la superficie del DXF es de líneas y se importa a Maxsurf o Rhino como curvas para generar la superficie.
FIG|calculos/agente3/salida_c03/plano_lineas_c03.png|12.5|Plano de cuadernas, perfil y planta del casco con astilla de proa P1 (figura de verificación del modelo; los planos formales en DXF/PDF están en entregables/C0/planos/). Fuente: calculos/agente3/salida_c03.

## 3.3 Hidrostáticas
A la flotación de referencia (T = 0,98 m, ρ = 1,025, asiento 0, sin apéndices) se obtienen: ∇ = 34,03 m³, Δ = 34,88 t, LCB = 8,385 m, KB = 0,688 m, BMt = 3,980 m, KMt = 4,668 m (4,816 m con el asiento de equilibrio de la condición de diseño, 2.10), Awp = 76,7 m², LCF = 7,959 m, TPC = 0,786 t/cm, MTC = 0,907 t·m/cm, superficie mojada 83,7 m² (sin espejo). El volumen de los apéndices (skeg, bocinas, timones; 0,3–0,5 m³ [EST]) no está incluido: bajaría el calado 0,5–1,5 cm (se evalúa en C1). La tabla completa por calado figura en el Anexo B.
FIG|calculos/agente3/salida_c03/curvas_hidrostaticas_c03.png|13|Curvas hidrostáticas del casco con P1 (T = 0,30 a 1,40 m, agua de mar). Fuente: calculos/agente3/salida_c03/hidrostaticas_mar_1025.csv.

## 3.4 Comparación con los objetivos
TABLA|Forma lograda contra objetivos de la sección 2 (v7)
| Magnitud | Objetivo (cierre por pesos) | Forma lograda | Diferencia |
|---|---|---|---|
| Δ a T = 0,98 m (referencia, sin asiento) | 34,88 t (cierre A4-08, base de la forma) | 34,88 t | ≈ 0 % |
| Δ de diseño (plena carga, T = 0,988 m con asiento) | 36,08 t (cierre v7) | 36,08 t (calado +0,8 cm sobre la referencia, con asiento) | 0 (la forma no se rehace: +3,4 % sobre la base, bajo el umbral de ±5 % de A3) |
| LCB | 0,430 Lw (ajuste de trimado) | 0,430 Lw (8,385 m) | 0 |
| T de casco (referencia) | 0,98 m (mar) | 0,98 m | 0 |
| Lw/∇^{1/3} | > 4,2 | 6,02 (referencia); 5,95 (plena carga) | cumple |
| Lw/b | 3 a 5 | 3,69 (bwl) / 3,58 (b) | cumple |
| fb en Ppr a media carga | ≥ 1 692 mm | 2 095 mm | cumple |
| Cubierta continua sin borda | sí | sí (regala 100 mm) | cumple |
| Verificaciones geométricas | hd ≥ hc, zc ≤ zd, pantoque fuera del agua desde x ≈ 17 m | cumplen | – |
Las referencias del modelo (perpendiculares, línea base, longitud de coeficientes) son las mismas de la sección 2, de modo que los coeficientes y posiciones de centros son compatibles con los de C0, como exige la consigna.
Los planos formales de líneas (C0-PL-01, A2, escala 1:50) son `entregables/C0/planos/C0_plano_lineas.dxf` y `.pdf` (vectorial); las vistas siguientes son recortes del PNG de 220 dpi (`C0_plano_lineas.png`). El casco es de pantoques duros con 3 puntos por sección (quilla, pantoque, trancanil); la tabla completa de offsets cada 0,5 m está en `modelo/casco/offsets_semimangas.csv` y `offsets_puntos.csv`.
APAISADO
VISTA|entregables/C0/planos/vistas/C0_plano_lineas_perfil_planta.png|Plano de líneas C0-PL-01: perfil (buttocks y líneas de agua) y semi-planta. Vista recortada; ver C0_plano_lineas.pdf.
VISTA|entregables/C0/planos/vistas/C0_plano_lineas_cuadernas.png|Plano de líneas C0-PL-01: plano de cuadernas (popa a la izquierda, proa a la derecha), casco con astilla de proa P1.
VISTA|entregables/C0/planos/vistas/C0_plano_lineas_offsets_datos.png|Plano de líneas C0-PL-01: tabla de offsets (cada 2 m), datos de forma v7 y leyenda.
VERTICAL

## 3.5 Contraste de las formas con la serie NTUA y con los modelos
La serie NTUA de doble pantoque [14] (F06–F08) permite verificar contra datos experimentales parte de lo que antes eran rangos estimados. **Dónde cae el casco (A3-N01):** Fn_L = 0,78 está dentro del rango de la serie (0,50–0,90), pero hay extrapolación leve en dos ejes: CDL = 4,59 con el volumen de referencia (4,75 en plena carga) frente a 4,23 como máximo, y L/B = 3,85 con b = 5,45 m (3,50 con B = 6,00 m) frente a 4,00 como mínimo; Lw/bwl = 3,69 frente a 4,29 como mínimo. No hay C_R de la serie para nuestro punto (los C_R están solo en gráficos, ±3–4 % de lectura); el contraste de resistencia es el de 2.8.2. Con los BWB: L/B = 3,38 (20 WP) y 3,44 (22 WP) contra 3,50 adoptado, es decir, el casco del proyecto es tan corto y ancho como los modelos comerciales.
TABLA|Coeficientes del casco contra la serie NTUA (A3-N02; ρ supuesto 1 000 kg/m³ para la CB de la serie)
| Coeficiente | Nuestro casco (P1) | Serie NTUA (CDL 3,00–4,23, L/B 4,00–5,50) | Lectura |
|---|---|---|---|
| CB | 0,337 | 0,34–0,51 | borde inferior: a igual CDL, Lw/bwl menor da CB menor |
| LCB / Lw | 0,430 | 0,355–0,371 (media = Lwl/2) o 0,396–0,399 (media = LOA/2) | la serie lo tiene 3–7 % Lw más a popa: no respalda adelantar el LCB |
| Lw/bwl | 3,69 | 4,29–5,93 | 14 % bajo el mínimo de la serie |
| bwl/T | 5,40 | 3,5–6,1 | dentro |
| S/√(∇·Lw) | 3,27 | 2,7–3,3 | dentro (alto: poco refinado) |
| Astilla β(x/L) | 16° (0) – 18° (0,25) – 20° (0,5) – 27° (0,75) – 52° (0,95) – 62° (roda) | 10° (0) – 15° (0,25) – 22° (0,5) – 28° (0,7) – ≈ 55° (proa) | coincide desde la sección media; con P1 la proa queda en el rango de la serie (antes −15°) |
| CP, CM, CWP | 0,710 / 0,474 / 0,744 | no publicados | siguen [EST] |
**¿Segundo pantoque? No (A3-N03).** En la Fig. 6 de F07 (CDL 3,00, L/B 5,5, Fn 0,78) R_T/Δ ≈ 0,108 para el doble pantoque contra ≈ 0,113–0,118 para Series 62 y Deep-V con tiras de pantoque: ventaja de 4–8 %, que los autores atribuyen a la popa de espejo ancha y no al segundo pantoque; el casco del proyecto ya tiene espejo ancho (hc_tr = 0,96 hc_max) y su R/Δ de Savitsky, 0,120, está en el orden de la serie. La ganancia máxima trasladable, ≈ 6 % de la potencia de servicio, queda dentro de la incertidumbre del método (±15–20 %); con tiras de pantoque la ventaja del doble pantoque desaparece en parte; los papers no cuantifican ventaja en aceleraciones; y el cambio exigiría rehacer líneas, offsets e hidrostáticas (+0,2–0,4 t de refuerzos [EST]) para quedar igualmente fuera de la serie en CDL y L/B. Se mantiene el pantoque simple y se recomienda evaluar tiras de pantoque (spray rails; peso despreciable) en C2.
TABLA|Variantes de forma evaluadas (A3-N04; T = 0,98 m, ρ = 1,025)
| Variante | Δ a T 0,98 m | LCB/Lw | CB / CM / CWP | KMt | Decisión |
|---|---|---|---|---|---|
| Base | 34,88 t | 0,430 | 0,337 / 0,474 / 0,752 | 4,693 | – |
| **P1: astilla de proa 52° a 0,95 Lw y 62° en la roda** | −0,37 t (−1,1 %) | 0,4247 | 0,333 / 0,474 / 0,741 | 4,725 | **aplicada** (el reajuste de A3-35 recupera Δ y LCB) |
| P2: astilla en la sección media 23° | −2,56 t | 0,426 | 0,340 / 0,445 / 0,781 | 4,492 | descartada (−0,2 m de KMt; CM bajo el rango) |
| P3: astilla en el espejo 12° | +2,51 t | 0,412 | 0,349 / 0,458 / 0,754 | 5,186 | descartada (Δ +2,5 t, menos astilla a popa = más golpeteo) |
| P4 (arreglo): adelantar el LCG 0,2–0,3 m | – | – | – | – | no adoptada: el trimado ya queda dentro de ±1,1 % Lw (A4-28) |
**Aceleración en el puesto de mando: riesgo abierto (4.3.3.2).** Con los RAO de aceleración de F08 (Fn 0,34, CDL 4,23, olas regulares) y un espectro de Bretschneider, la aceleración vertical RMS a 10,6–14,1 kn (60–80 % de la velocidad mínima de 17,66 kn) sería de 0,27 g en el LCG (x = 0,42 Lw) y de 0,36–0,43 g a 0,55–0,65 Lw, con incertidumbre ±40 % (lectura de gráficos, ola regular a espectro lineal). El límite de 0,275 g de la Ordenanza solo se cumple cerca del LCG y con períodos largos; la cabina está a 0,38–0,67 Lw. Como el proyecto cumple el Agregado 2 (21 m, 14 kn), el procedimiento de 4.3.3 no es obligatorio, pero el riesgo queda declarado: se mitiga con la astilla alta de proa (P1), ubicando el puesto de mando en la mitad de popa de la cabina, y se verificará con un programa de comportamiento en olas en C1–C3 (la fórmula de Savitsky–Brown no está en `fuentes/`).


# 4. Arreglo general

## 4.1 Disposición general, niveles y subdivisión
El arreglo se basa en el ORC 181 (cabina única, motores en sala central, auxiliares y gobierno a popa) con la cabina desplazada hacia proa para liberar la cubierta de popa de embarco y permitir la extracción de motores por escotillas de cubierta, solución respaldada por el Defiant 64. Quedan una cubierta de embarco de popa de 39,4 m² (7,0 m de largo, hasta la cabina en x = 7,5 m) y una de proa de 25,3 m² (24,3 m² netos de la balsa, 6,5 m), ambas corridas, sin borda, sin obstáculos y con pasillos laterales ≥ 1,23 m (≥ 700 mm, 4.4.2.3). El arreglo se corrigió tras la auditoría normativa (4.3), y se agregaron alojamiento, toilette y cocina (4.2). Los planos formales son el arreglo general C0-AG-01 y los cortes C0-AG-02 (figuras al final de 4.6).
TABLA|Subdivisión estanca (A3-25)
| Mamparo | x [m] | Cuaderna | Función |
|---|---|---|---|
| Espejo (Ppp) | 0,0 | #0 | cierre de popa (inclinación 4°) |
| BH1 | 2,0 | #4 | popa del local de servomotor y timones |
| BH2 | 5,5 | #11 | popa de la sala de máquinas (pasaje de ejes con prensaestopas) |
| BH3 | 10,0 | #20 | proa de la sala de máquinas; aislación acústica, térmica e ignífuga hacia el alojamiento |
| BH4 | 14,0 | #28 | proa del alojamiento y local de servicios |
| BH5 (colisión) | 18,0 | #36 | a 1,5 m de Ppr = 0,077 Lw (0,05–0,08 Lw por analogía SOLAS II-1/12 [EST]; la Ordenanza no lo fija en el texto leído); sin aberturas |
TABLA|Espacios bajo cubierta y cabina (calculos/agente3/salida_c04/mamparos_espacios.csv)
| Espacio | x [m] | Piso z [m] | Uso |
|---|---|---|---|
| E1 local de servomotor y timones | 0,0–2,0 | 1,00 | 2 servos hidráulicos independientes, vástagos de timón (mecha x = 0,40 m, y = ±1,9 m), escotilla de cubierta ESC_POP |
| E2 auxiliares y combustible | 2,0–5,5 | 0,90 | tanques laterales de combustible (x 2,5–5,05 m; |y| = 1,95…3,20 m), reserva de lugar para un grupo electrógeno en el arreglo de A3 (A4-29 no lo incluye en el peso), 4 baterías en 2 cajas (2 por banda, 2 por motor) fuera del local del motor (4.9.7), tableros, aceite, CO₂; dos escotillas de escape (ESC_AUX y ESC_AUX2) |
| E3 sala de máquinas | 5,5–10,0 | 0,70 | 2 motores (x 6,0–8,5 m, y = ±1,10 m), pasillo central 1,1 m, 1,5 m libres a proa de los motores; escape ESC_E3 y escala ESC_SM a cabina |
| E4 alojamiento y servicios (bajo cabina) | 10,0–14,0 | 0,36 (pasillo central rebajado) | 2 cuchetas de 2,00 × 0,75 m (x 10,2–12,2 m, base z = 1,00 m), tanques de agua dulce, negras y grises bajo las cuchetas, pañoles laterales de repuestos; escala ESC_ALOJ a cabina y escape ESC_EMERG |
| E5 pañol de proa | 14,0–18,0 | 1,00 | estachas, defensas, repuestos |
| E6 pique y caja de cadenas | 18,0–20,89 | 1,40 | caja de cadenas (molinete en cubierta x = 19,3 m), pique de colisión |
| Cabina/timonera | 7,5–13,0 | 2,95 | piso único, cielorraso 4,95 m, altura libre 2,00 m, techo 5,05 m; toilette y cocina en el vestíbulo (x 7,55–8,50 m) |
**Niveles de piso:** plan de sala de máquinas z = 0,70 m (sentina bajo plancha); alojamiento z = 0,36 m en el pasillo central (cuchetas con base en z = 1,00 m); locales de popa 0,90–1,00 m; cubierta principal corrida z = 2,45–3,05 m (según arrufo); piso único de cabina/timonera z = 2,95 m; cielorraso z = 4,95 m; cubierta de señales (techo) z = 5,05 m; mástil abatible hasta 8,05 m (7,07 m sobre la flotación) [EST]. **Umbral de cabina:** con el piso a 2,95 m el umbral de las puertas exteriores es de 494 mm en la puerta de crujía de popa (x = 7,5 m) y 484 mm en las puertas laterales (x = 10,55 m), ≥ 450 mm (Ord. 4.5, navegación marítima y Río de la Plata exterior), con margen de 34–44 mm. El desnivel se salva con un único paso al nivel del umbral, con dos agarraderas verticales de 0,40 m a cada lado de cada puerta, barra en el marco y umbral antideslizante (4.4.2.2) [EST], sin peldaños exteriores, para mantener la cubierta corrida (4.4.2.1): el umbral pertenece a la puerta del casillaje y no a la cubierta de embarco, que es continua en x = 0–7,0 m y 13,5–20 m.
**Cabina y timonera:** x = 7,5–13,0 m (5,5 m), manga exterior 3,2 m, 11 butacas de 450 × 620 mm (8 prácticos P1–P8 en dos filas de 4: 2 + pasillo + 2; 3 tripulantes T1–T3 en la fila delantera, reubicados para liberar la abertura de ESC_ALOJ: T1 y = +1,175 m, T2 −0,70 m, T3 −1,15 m) con paso de 1,02 m (620 mm de ocupación + 400 mm entre personas). Pasillo central 0,70 m = ancho de puertas; pasillo transversal 0,71 m; entre tripulantes 0,70 m con la escotilla abierta (1,43 m cerrada); frente a la consola 0,73 m.
**Visibilidad (4.6.1):** patrón en estrado de 0,30 m, ojos a z = 4,50 m; altura mínima visible sobre cubierta a proa 0,55 m en x = 14 m y a popa 1,25 m en x = 7 m; se ven cabeza y torso de las personas de pie en toda el área de embarco de proa y de popa, reforzado con cámara de popa y ventanas laterales bajas (cálculo geométrico simple, no ensayo). **Puesto de reunión:** 3,90 m² a babor (x = 14–16 m), junto a la balsa de 12 personas con zafa hidrostática, a ≥ 5,5 m de los motores y tanques (4.6.2.10).

## 4.2 Habitabilidad y balance eléctrico preliminar
Por decisión de la alumna el arreglo incluye alojamiento para descanso, toilette y cocina (A3-36/37/38, A4-26/29). La 4-17 solo da 4.8.3 (alojamiento), 4.6.2.x (cabina y salidas) y 4.6.3 (sanitarios): no fija dimensiones de cuchetas ni de cocinas, por lo que los valores son criterios de proyecto [EST], con MLC 2006 A3.1 e ISO 9094 como orientación (no aplicables a una lancha de este tamaño; no están en `fuentes/`).
**Dos cuchetas (A3-36).** Una por banda en el local E4 (x 10,2–12,2 m, entre BH3 y BH4), con la cabecera a proa. Es el espacio bajo cubierta más cercano al LCG que cumple 4.8.3 (no hay motores ni tanques de combustible debajo: motores en x 6,0–8,5 m, combustible en x 2,5–5,05 m, y BH3 en x = 10,0 m entre ambos); a proa de x = 12,2 m la aceleración vertical crece (3.5) y la proa (E5, E6) tiene altura libre menor que 1,6 m. Colchón de 2,00 × 0,75 m (criterio de la alumna ≥ 1,90 × 0,70 m; MLC A3.1 pide 198 × 80 cm para buques ≥ 200 GT, no aplicable), base a z = 1,00 m, tope a 1,10 m, altura libre sobre el colchón 1,26 m (≥ 0,75 m para sentarse [EST]); la semimanga interior del casco a z = 1,10 m es 2,12 m y el colchón llega a y = 1,30 m. Pasillo central rebajado de 1,10 m de ancho con piso a z = 0,36 m y altura libre neta de 2,00–2,14 m. Ventilación forzada: 8 renovaciones/h sobre 27,9 m³ netos = 224 m³/h (mínimo 60 m³/h para dos durmientes [EST]), con extractor de 12/24 V en la escotilla de escape y hongos al techo. La cabecera de popa queda a 1,7 m del motor: aislación A-0 [EST] en BH3 y ruido en cucheta a verificar (objetivo < 70 dB(A) [EST], C4/C5).
**Toilette (A3-37).** En el vestíbulo de cabina, a babor (x 7,55–8,50 m; y −1,45…−0,45 m; 0,95 × 1,00 m): inodoro marino eléctrico con trituradora (0,37 × 0,46 m) y lavamanos (0,30 × 0,25 m), puerta plegable de 0,60 m que no invade el pasillo central de 0,70 m. Cumple 4.6.3 (viaje redondo > 1 h). Verificación de tanques: aguas negras de 120 L útiles contra 110 L/día (11 personas × 4 usos × 2,5 L), alcanzan para 24 h sin cambios de volumen (las cuchetas no suman personas); aguas grises de 100 L contra 69 L/día (lavamanos y pileta); agua dulce de 200 L contra 150 L/día. Los tres tanques están bajo las cuchetas (topes en z = 0,84, 0,71 y 0,69 m < base de cucheta 1,00 m); el tanque negro es cerrado, venteado a cubierta, y no está debajo del anafe ni de zona de víveres. La descarga es a tierra o a mar fuera de 12 MN [EST, MARPOL Anexo IV a confirmar].
**Cocina eléctrica (A3-38).** En el vestíbulo de cabina, a estribor (x 7,55–8,50 m; y 0,45–1,45 m): mesada de 0,90 m de altura y 0,60 m de fondo con pileta (0,40 × 0,34 m), anafe eléctrico de 2 zonas × 1,2 kW (inducción o vitrocerámico con barras antivuelco), heladera bajo mesada de 12/24 V y ≈ 60 L, campana/extractor a cubierta y detector de humo y calor (C4). Reemplaza al pañol de la cabina (los chalecos van bajo butacas). No invade el pasillo central ni la puerta de popa (la mesada empieza en y = 0,45 m). **Se descarta el gas** porque el GLP es más pesado que el aire y se acumula en sentinas y locales bajos, exige locker ventilado, válvulas y detectores (ISO 10239, no verificada), y se sumaría a los sistemas de combustible ya sujetos a 4.8.2–4.8.5; la inducción no tiene llama y se apaga al retirar la olla. Uso previsto: en espera o atracada, no a 21 kn.
**Balance eléctrico preliminar (A4-29, [EST]; detalle en C5).** Sistema de 24 V CC con inversor de 230 V. Las cargas son potencias típicas de equipo marino, sin fuente en `fuentes/`:
TABLA|Balance eléctrico preliminar (cierre_v5.py de A4; potencia instalada, factor de uso y potencia media; nav = navegando a 21 kn, coc = atracada con cocina)
| Carga | Potencia [W] | Factor de uso | Media [W] | Nav | Coc |
|---|---|---|---|---|---|
| Instrumentos de motores, alarmas, gobierno (4.7) | 120 | 1,00 | 120 | sí | sí |
| Navegación (radar, plotter/ecosonda, GPS/AIS) | 100 | 1,00 | 100 | sí | sí |
| VHF × 2 y sirena | 50 | 1,00 | 50 | sí | sí |
| Luces de navegación y cubierta LED | 90 | 1,00 | 90 | sí | sí |
| Proyector de búsqueda | 100 | 0,20 | 20 | sí | no |
| Limpiaparabrisas 3 × 60 W | 180 | 0,50 | 90 | sí | no |
| Extractores de sala de máquinas 2 × 150 W (4.8) | 300 | 1,00 | 300 | sí | sí |
| Bombas de achique 2 × 120 W | 240 | 0,10 | 24 | sí | sí |
| Iluminación interior LED | 150 | 0,80 | 120 | sí | sí |
| Ventilación del alojamiento y extractor de cocina | 260 | 0,70 | 182 | sí | sí |
| Bomba de agua a presión e inodoro eléctrico | 350 | 0,15 | 52 | sí | sí |
| Heladera de 60 L | 60 | 0,50 | 30 | sí | sí |
| Climatización de cabina (split inverter ≈ 1,2 kW eléctricos; sin dato en fuentes) | 1 200 | 0,60 | 720 | sí | no |
| Anafe eléctrico 2 × 1,2 kW, 1 h por comida | 2 400 | 0,50 | 1 200 | no | sí |
| **Navegando a 21 kn (sin cocina)** | | | **≈ 1 900 (pico 3 200)** | | |
| **Atracada o en espera con cocina (sin climatización ni limpiaparabrisas)** | | | **≈ 2 270 (pico 4 120)** | | |
Navegando, la media de 1,9 kW (79 A a 24 V; pico 133 A) la cubren los dos alternadores de 24 V × 100 A (un alternador por motor, 4.9.4; [EST: oferta típica, no verificada en ficha]), que dan 4,1 kW útiles con ambos motores (+115 % sobre la media) y 2,0 kW con uno solo: **no se instala grupo electrógeno** (ahorra ≈ 250–300 kg, bancada, escape, combustible y volumen que el arreglo no tiene). La cocina exige un **inversor/cargador de 3 kVA** (pico del anafe 2,4 kW más heladera y extractores ≈ 2,9 kW) y un banco de servicio de 24 V y 200 Ah (4,8 kWh nominales, 3,8 kWh útiles al 80 %: una comida y ≈ 7 h de hotel de 0,36 kW con motores parados), independiente de las baterías de arranque para no comprometer 4.9.1 ni la reserva de radio (4.9.2); ya están incluidos en los 0,100 t de electricidad. Regla de uso: dos zonas del anafe solo con motores en marcha por encima de ralentí (a ralentí los alternadores dan ≈ 1,4 kW, menos que los 2,3 kW sostenidos) o con toma de muelle de 230 V/16 A (3,7 kW). Si el armador exigiera cocina y climatización prolongadas con motores parados haría falta un grupo de ≈ 6 kW (≈ 250–300 kg), no incluido en peso ni arreglo (decisión de C5). Las baterías y el banco deben ubicarse fuera de E3 y de la acomodación (4.9.7): ubicación a fijar en C5.

## 4.3 Correcciones del arreglo tras la auditoría normativa
Una auditoría del arreglo contra la Ordenanza 4-17 y, donde esta calla, por analogía con el HSC Code cap. 4 (F11), SOLAS II-2/13 (F12) e ISO 14122-3 (F13, solo g + 2h verificado), generó 47 observaciones (N-01…N-47) que el Agente 3 resolvió en A3-41…A3-47. HSC, SOLAS e ISO se citan **solo por analogía** (extractos verificados, no obligatorios para una lancha de 11 personas); el Workboat Code (F15) y las ordenanzas 3-19 y 3-02 (F14) no pudieron leerse y los valores sin fuente se declaran [EST]. Se adopta como persona de proyecto 1,80 m con casco y chaleco, con margen horizontal ≥ 0,10 m y vertical ≥ 0,05 m.

### 4.3.1 Escaleras (cabina → sala de máquinas y cabina → alojamiento)
TABLA|Escaleras de cabina (A3-41; arreglo_general.json, `escaleras`)
| | ESC_SM (cabina → sala de máquinas E3) | ESC_ALOJ (cabina → alojamiento E4) |
|---|---|---|
| Rango z | 2,95 → 0,70 m (2,25 m) | 2,95 → 0,38 m (2,57 m) |
| Peldaños | 10 contrahuellas de h = 0,225 m; huella g = 0,18 m | 11 contrahuellas de h = 0,234 m; huella g = 0,14 m |
| g + 2h | **0,630 m** | **0,611 m** |
| Pendiente (valor único) | **51,3°** | **59,3°** |
| Tipo | escala de peldaños (stepladder 45–75°), antideslizante | ídem |
| Ancho libre / abertura | 0,60 m / 0,70 m | 0,60 m / 0,70 m |
| Pasamanos | ambos lados, Ø 32 mm, 0,95 m normal a la línea de peldaños, prolongado 0,30 m sobre el piso desde el borde superior | ídem |
| Sentido y pie | baja hacia popa: tope x 9,95 m, pie x 8,15 m (entre los motores) | baja hacia proa: tope x 10,40 m, pie x 11,94 m |
| Abertura del piso de cabina | x 7,95–9,95 m × y ±0,35 m (2,00 × 0,70 m) | x 10,40–12,00 m × y −0,45…+0,25 m (1,60 × 0,70 m, 2 hojas) |
| Libre vertical sobre cada peldaño | 2,225 m (≥ 1,90) | 2,234 m (≥ 1,90) |
| Cabeza (margen horizontal / holgura vertical mínimos) | 0,144 m / 0,051 m | 0,134 m / 0,052 m |
Ambas relaciones g + 2h caen dentro de 0,600–0,660 m (ISO 14122-3 cl. 5.1, único valor verificado de la norma, F13); 45–75° corresponde a escala de peldaños y no a escalera (< 45°). Los ángulos se unifican en 51,3° y 59,3° (los valores anteriores de 48,4/49,6/50/56/63° quedan sin efecto). El cálculo recorre 400 posiciones de pies a lo largo de la línea de peldaños, con la cabeza contra la viga de cubierta, la cara inferior del piso de cabina y el cielorraso; la abertura del piso y el trunk de cubierta cubren toda la trayectoria. Las tapas tienen traba, se cierran en navegación y se abren solo en puerto; la abertura de ESC_SM coincide con el pasillo central de 0,70 m, que queda continuo con la tapa cerrada. No hay interferencia con butacas, consola, cocina ni toilette (verificado numéricamente). Entre ambas aberturas queda un rellano fijo de 0,45 m (x 9,95–10,40 m) y no se abren a la vez.

### 4.3.2 Escapes y segunda vía de locales técnicos
Se agregan escotillas de escape enrasadas de **0,70 × 0,70 m** (0,49 m², ≥ 0,25 m² de 4.6.2.5 y ≥ 500 × 700 mm por analogía con 4.6.2.6) con escala vertical fija de ancho 0,50 m y 0,15 m libres detrás: **ESC_E3** en la sala de máquinas (x 5,55–6,25 m, escala contra BH2, a 2,45 m del pie de ESC_SM); **ESC_AUX2** en E2 (x 2,05–2,75 m, a 2,20 m de ESC_AUX, ampliada a 0,70 × 0,70 m) y **ESC_EMERG** en el alojamiento (x 13,25–13,95 m, escala contra BH4, a 1,86 m del pie de ESC_ALOJ). HSC 4.7.17 y SOLAS II-2/13.4.2.3 aceptan un solo medio de escape en un espacio de máquinas de menos de 5 m sin entrada de rutina (E3 mide 4,5 m y E2 3,5 m); se adoptan igualmente **dos vías** por el pedido de la auditoría y por el CO₂ fijo de E2, a costa de 0,07 t [EST]. E1 y E5/E6 (pañoles sin presencia permanente ni CO₂) mantienen una sola vía por esa misma regla. Las dimensiones de la escotilla y los peldaños de las escalas verticales son [EST] (ISO 14122-4 no verificada). Todas las tapas de la cubierta de embarco son **enrasadas, estancas y sin brazola** (4.4.1, 4.4.2.1, 4.5); ESC_PP se movió a y = −0,70 m para no pisar la cuna de la balsa.

### 4.3.3 Pasillos, puertas, ventanas de escape y techo
**Pasillos (4.6.2.4):** central 0,70 m (igual al ancho de las puertas), transversal 0,71 m, entre tripulantes 0,70 m con la escotilla abierta (1,43 m cerrada) y frente a la consola 0,73 m, todos ≥ 0,70 m; los apoyabrazos de las butacas son retráctiles. **Puertas** (popa en crujía y laterales en x = 10,55 m): ancho libre 0,70 m, **alto 1,95 m**, umbral 0,484–0,494 m ≥ 0,45 m (4.5), abren **hacia afuera** por ser ruta de evacuación; las laterales con la hoja abatida 180° contra el casillaje y retén, que deja 1,17 m de pasillo lateral (a 90° quedarían 0,53 m < 0,70 m, 4.4.2.3). Accionamiento desde ambos lados, cartel fotoluminiscente, iluminación de emergencia y vidrio inastillable (4.6.2.7): especificados; el equipo es de C4. **Salida a proa del último asiento (4.6.2.5):** dos ventanas de escape destacables de 0,60 × 0,80 m (≥ 500 × 700 mm, 4.6.2.6) a ambos lados en x = 11,50–12,10 m, con antepecho de 0,40 m y bisagras a proa; no se usó una puerta porque el umbral en x ≥ 11,9 m baja de 450 mm. Total: 3 puertas, 2 ventanas y el techo. **Salida de techo S_TECHO** de 0,60 × 0,60 m (0,36 m²), brazola de 0,45 m (única brazola del arreglo, fuera de la cubierta de embarco), acceso interior por escala rebatible de 7 peldaños y exterior por escala fija de babor (y = −1,25 m, ancho 0,45 m, peldaños ≤ 0,30 m) que no reduce el pasillo lateral (0,93 m ≥ 0,70 m).
**Hongos de ventilación:** los del alojamiento van **al techo de cabina** (x = 12,4 m, y = ±1,30 m, brazola de 0,30 m), con ductos Ø 125 mm por los montantes de la consola, fuera de las áreas de embarco (4.4.1); no hay hongos ni aberturas en la cubierta de trabajo. Pasamanos de cubierta en tramos x = 0,3–1,0 m y 2,2–17,0 m.

### 4.3.4 Alturas netas
Viga única de cubierta de 0,09 m más 0,01 m de revestimiento en todo el arreglo. **Cabina: 2,00 m netos** = techo 5,05 − viga 0,09 − revestimiento 0,01 − piso terminado 2,95 (margen 20 mm sobre 1,98 m; ductos de HVAC solo en los rincones |y| > 1,2 m y luminarias embutidas; en C3 la estructura de techo no debe superar 0,10 m). **Alojamiento:** pasillo de 2,00–2,14 m (criterio extendido, la 4-17 no lo exige allí; margen 16 mm sobre 1,98 m); cuchetas con 1,26 m libres. **E1 1,42 m, E2 1,48 m, E3 1,66 m (erguido 2,15 m dentro del trunk de ESC_SM), E5 1,51 m y E6 1,38 m netos:** son espacios sin tránsito habitual (acceso en puerto, sin puesto permanente) y 4.6.2.8 se refiere a la cabina “donde transiten personas”, por lo que no aplica; la alternativa de un casillaje bajo la cabina hasta el piso de E3 (+0,48 m netos) no se adopta, a costa de estructura y masa.

### 4.3.5 Evacuación estimada [EST]
El método de distancias, velocidades y flujo por puerta (MSC.1/Circ.1533 simplificado, no verificado; `calculos/agente3/c04_evacuacion.py`) reparte a P1–P4 por la puerta de popa, P5–P6 por la lateral de babor, P7–P8 por la lateral de estribor, T1 por la ventana de estribor y T2–T3 por la de babor, hasta el puesto de reunión (x 14–16 m, babor). Parámetros [EST]: reacción 10 s (15 s), colocación del chaleco 30 s (60 s), velocidad en cabina 1,0 (0,7) m/s y en cubierta 0,8 (0,6) m/s, flujo 1,3 (1,0) p/(s·m), umbral 1,5 (3,0) s, ventana 6 (10) s, posicionado 5 (10) s; entre paréntesis, el escenario pesimista.
TABLA|Tiempo de evacuación estimado [EST] (Agregado 4, punto 6 de la Ord. 4-17: ≤ 180 s desde el zafarrancho con chalecos hasta el puesto de reunión)
| Escenario | Tiempo | Margen sobre 180 s |
|---|---|---|
| central | **71 s** | 109 s |
| pesimista | **123 s** | 57 s |
| pesimista con la puerta lateral de babor bloqueada | 123 s | 57 s |
| pesimista con la puerta de popa bloqueada | **126 s** | 54 s |
Domina el tiempo de colocación del chaleco (30–60 s). Es una estimación de proyecto, no la prueba del Agregado 4 punto 6, que realiza la Prefectura (4.6.2.11); el detalle por persona está en `modelo/arreglo/evacuacion_c04.csv`.

## 4.4 Tanques y espacios
Los tanques se dimensionaron con criterios comunes: llenado máximo 98 %, volumen no aprovechable 1,5 %, factor estructural 0,97 [EST], densidades de gasoil 0,85 t/m³ (0,82–0,86, no verificado), aceite 0,89–0,90, agua dulce 1,000 y aguas negras 1,010. No se prevé tanque de servicio diario (cada motor se alimenta por línea independiente del tanque lateral de su banda; a confirmar en C5) ni lastre.
TABLA|Tanques: volúmenes y centros a llenado 98 % (calculos/agente4/tanques/salida/resumen_tanques.csv, v7; x desde el espejo, y + estribor, z desde la línea base)
| Tanque | x [m] | y [m] | z tope [m] | V geom. [L] | V neto 98 % [L] | Masa llena [t] | LCG [m] | TCG [m] | VCG [m] |
|---|---|---|---|---|---|---|---|---|---|
| Combustible estribor / babor (cada uno; útil 2 075 L) | 2,50–5,05 | ±(1,95–3,20) | 1,95 | 2 217 | 2 107 | 1,791 | 3,79 | ±2,36 | 1,44 |
| Aceite limpio (babor) | 3,55–4,15 | −1,20…−0,40 | 1,16 | 126 | 120 | 0,107 | 3,85 | −0,80 | 1,03 |
| Aceite sucio (estribor) | 3,55–4,15 | 0,40…1,20 | 1,16 | 126 | 120 | 0,108 | 3,85 | 0,80 | 1,03 |
| Sentinas y lodos | 8,80–9,40 | ±0,40 | 0,33 | 105 | 100 | 0,095 | 9,10 | 0,00 | 0,22 |
| Agua dulce (estribor, bajo cucheta) | 11,20–12,00 | 0,90–1,80 | 0,84 | 210 | 200 | 0,200 | 11,59 | 1,26 | 0,67 |
| Aguas negras (babor, bajo cucheta) | 10,30–11,10 | −1,80…−0,90 | 0,71 | 126 | 120 | 0,121 | 10,70 | −1,20 | 0,59 |
| Aguas grises (babor, bajo cucheta) | 11,20–12,00 | −1,80…−0,90 | 0,69 | 105 | 100 | 0,100 | 11,59 | −1,17 | 0,58 |
**Verificación de volúmenes:** el combustible geométrico de 4 434 L cabe en las zonas reservadas de E2 (5,10 m³ brutos, 4,85 m³ con 5 % de estructura y expansión) y entrega 4 150 L útiles; el agua dulce (200 L: 150 L para 24 h de 11 personas más margen) y las aguas residuales cubren 24 h (4.2). La altura del tanque de combustible, 1,949 m, cumple por 1 mm la zona de 1,95 m del arreglo (A4-38). **Disposición y material:** combustible lejos del alojamiento, en E2 a popa de la sala de máquinas y separado de las cuchetas por BH2, BH3 y la sala de máquinas (criterio de 4.8.3 aunque formalmente aplica a combustibles con punto de inflamación < 60 °C); cofferdams de 0,45–0,5 m contra BH1 y BH2; tanques de combustible integrales de aluminio 5083-H116 (4.8.2.4: integrados a la estructura, puesta a masa ≥ 2,5 mm²), rompeolas cada ≤ 1,0 m, pozo de purga, venteo a cubierta abierta ≥ 0,75 m [práctica, sin fuente en `fuentes/`] y llenado en cubierta de popa a cada banda. Agua dulce, negras y grises: tanques independientes de polietileno rotomoldeado (agua dulce también posible en inox 316L); aceite: cajas independientes de aluminio; sentinas: pozo integral. **Simetría:** con un tanque al 10 % y el otro al 100 % la escora es ≈ +2,3° [EST, calculada con el cierre anterior], por lo que el sistema de combustible debe llevar bomba de trasiego y válvula de cruce (C5). **Superficie libre:** suma máxima de ρ·I_{T} ≈ 0,29 t·m, equivalente a −0,8 cm de GMt. **Permeabilidades** (práctica SOLAS II-1 / HSC [EST, sin verificar]): tanques llenos 0, vacíos 0,95; sala de máquinas 0,85; acomodación 0,95; pañoles 0,60.
El volumen de los espacios hasta cubierta (con permeabilidades [EST]) es: E1 20,4 m³; E2 37,6 m³; E3 48,7 m³; E4 40,5 m³; E5 29,4 m³; E6 6,3 m³ (`espacios_A4.csv`). Las tablas de sondaje (21 niveles por tanque: volumen, LCG, TCG, VCG, I_{T}, momento de superficie libre) están en `modelo/tanques/tabla_<TANQUE>.csv`. El DXF 3D de tanques y espacios (`modelo/tanques/tanques_espacios_3d.dxf`) se regeneró con el tanque de 4 150 L (`scripts/tanques_dxf_c0.py`).

## 4.5 Verificación normativa del arreglo
El arreglo se verifica con 66 comprobaciones geométricas y normativas (`calculos/agente3/salida_c04/verificaciones_c04.csv`, tabla completa en el Anexo E): **65 cumplen y 1 no cumple**, ya conocida: la cobertura de la hélice, 0,35 D contra 0,5 D deseable, que es un criterio de práctica sin fuente y tema abierto de C2. Lectura de la Ordenanza sobre las aberturas: 4.4.1 exige la cubierta de embarco continua y exceptúa de la protección por casillaje a “las tapas al ras o escotillas de acceso”; 4.4.2.1 la exige sin escalones, apéndices ni obstáculos en las zonas de circulación; 4.5 (primer párrafo) manda que en la cubierta de trabajo las tapas sean enrasadas estancas con junta de goma que no sobresalgan; el segundo párrafo (pasahombres y otras aberturas con tapa abisagrada y brazola ≥ 450 mm) aplica fuera de la cubierta de trabajo. Todo lo que está en la cubierta de embarco es enrasado y la única brazola de 450 mm es la de la salida de techo; la escalera de la sala de máquinas está dentro del casillaje de cabina y las ventilaciones salen por el techo. Las tapas se calculan en C3 para el paso de personas y objetos, con cierre rápido; E1 y E2 permanecen cerradas con traba en navegación; las portas de desagüe (regala ≤ 150 mm, 4.4.4) evitan acumular agua sobre las tapas.
TABLA|Verificación de la Ordenanza 4-17 sobre el arreglo, por artículo (resumen; analogías HSC/SOLAS/ISO rotuladas)
| Art. / referencia | Requisito | Valor de diseño | Estado |
|---|---|---|---|
| 4.4.1 / 4.4.4 | Cubierta de embarco continua, sin borda, regala ≤ 150 mm | continua; regala 100 mm | cumple |
| 4.4.2.3 | Pasillos ≥ 700 mm a ambas bandas | 1,23 m libres (mínimo en x = 13 m); 1,17 m con la puerta lateral abierta a 180° | cumple |
| 4.4.3 | Barandas ≥ 900 mm y ≤ 1,5 m del trancanil | 0,90 m | cumple |
| 4.4.1 / 4.4.2.1 / 4.5 | Cubierta de trabajo sin obstáculos; tapas enrasadas estancas; brazolas ≥ 450 mm fuera de la cubierta de trabajo | todas las aberturas de la cubierta de embarco enrasadas; única brazola de 450 mm en S_TECHO | cumple |
| 4.5 | Puertas exteriores ≥ 600 mm; umbral ≥ 450 mm | 0,70 m × 1,95 m, abren hacia afuera; umbral 0,494 m (popa) y 0,484 m (laterales) | cumple |
| 4.6.1 | Visión de la zona de embarco | ver 4.1 | cumple (cálculo geométrico) |
| 4.6.2 | 11 butacas de 450 × 620 mm; paso ≥ 400 mm; ≥ 120 mm persona–respaldo | 11; 1,02 m de paso | cumple |
| 4.6.2.4 | Pasillos = ancho de puertas y ≥ 500 mm | 0,70 / 0,71 / 0,70–1,43 / 0,73 m | cumple |
| 4.6.2.5 / .6 | ≥ 2 salidas (proa y popa); ≥ 500 × 700 mm | popa, 2 laterales y 2 ventanas de escape a proa del último asiento (0,60 × 0,80 m), techo 0,36 m² | cumple |
| 4.6.2.8 | Altura de cabina ≥ 1 980 mm | 2 000 mm netos | cumple |
| 4.6.2.10 | Puesto de reunión ≥ 0,35 m²/persona (3,85 m²) | 3,90 m² | cumple |
| 4.6.2.11 / Agregado 4 | Evacuación en ≤ 3 min | 71 s central, 123–126 s pesimista [EST] | cumple en la estimación; la prueba es de la Prefectura |
| 4.6.3 | Inodoro y lavamanos si el viaje redondo > 1 h | toilette en cabina | cumple |
| 4.7.1 / 4.7.2 | 2 motores; alarmas; arranque independiente | 2 × 519 kW | cumple el diseño; paneles diferidos a C5 |
| 4.8.3 | No instalar motores ni tanques de combustible bajo espacios de alojamiento | cuchetas en x 10,2–12,2 m; motores x 6,0–8,5 m; combustible x 2,5–5,05 m; BH3 entre ambos | cumple las cuchetas; la cabina de butacas sobre E3 queda a consultar a la Prefectura (¿“alojamiento”?) |
| 4.8 | Seguridad de locales de motores y tanques (gasoil no cae formalmente) | tanques integrales Al 5083; extinción fija; ventilación | prácticas adoptadas; detalle a C4–C5 |
| 4.9.1 / 4.9.4 / 4.9.7 | 2 baterías por motor; alternador por motor; baterías aisladas | 4 baterías (2 cajas) en E2 fuera del local del motor; 1 alternador por motor | cumple |
| 4.10 | 2 timones telecomandados; diámetro táctico ≤ 3 L | 2 timones, 2 circuitos hidráulicos | cumple el diseño; diámetro táctico en C2 |
| Agregado 3 | Balsa 100 %, chalecos 100 %, 4 aros, recuperación de hombre al agua | balsa de 12 personas; 12 chalecos; 4 aros | cumple el diseño; ubicaciones detalladas en C4 |
| Analogía ISO 14122-3 cl. 5.1 | 0,600 ≤ g + 2h ≤ 0,660 m | 0,630 m (ESC_SM); 0,611 m (ESC_ALOJ) | cumple |
| Analogía HSC 4.7.17 / SOLAS II-2/13.4 (F11, F12) | 1 medio de escape en máquinas < 5 m sin entrada de rutina; 2 si hay CO₂ fijo | E3 y E2 con 2 vías | cumple (se adopta más que el mínimo) |
| Analogía SOLAS II-1/12 | Mamparo de colisión a 0,05–0,08 Lw de Ppr | 0,077 Lw | cumple [EST] |
| Criterio de proyecto [EST] | Cuchetas ≥ 1,90 × 0,70 m, altura libre sobre el colchón ≥ 0,75 m, ventilación ≥ 60 m³/h | 2,00 × 0,75 m; 1,26 m; 224 m³/h | cumple |
| Cobertura de hélice (práctica, sin fuente) | ≥ 0,5 D deseable | 0,32–0,35 m = 0,35–0,39 D | **no cumple: riesgo de ventilación, C2** |

## 4.6 Accesos y mantenimiento
**Sala de máquinas:** pasillo central de 1,10 m entre motores (la versión previa de 1,8 m se corrigió al acercar los motores a crujía por la altura del cárter, que queda a 0,05 m del forro), 1,5 m libres a proa de reductores y motores hasta BH3 para filtros y bombas, y ≥ 0,5 m hasta el casco en la zona del cárter (con bancadas). Extracción de motores por escotillas enrasadas de cubierta de 1,9 m (x 5,6–7,4 m) para conjuntos de 2,5 m: extracción inclinada, a verificar con el fabricante (alternativa: panel desmontable en el mamparo de cabina). Acceso desde cabina por ESC_SM (51,3°, peldaños con huella de 0,18 m) con tapa abisagrada en el pasillo central, y escape por ESC_E3; el pozo de sentinas queda bajo la escala sin interferencia.
**Tanques:** inspección y bocas de hombre (óvalo ≥ 380 × 530 mm) por la tapa enrasada de E2 en cubierta (x = 4,2 m) y pasillo central de 0,70 m en el piso z = 0,90 m; los tanques de combustible de 1,95 m de alto dejan 0,5 m a cubierta para ventilas y tuberías. Los tanques de E4 se inspeccionan desde los pañoles laterales y la escotilla del piso de cabina. Escala humana para los planos: persona de pie 1,75 m y sentada con ojos a 1,25 m; en E1 y E2 (altura libre 1,42–1,48 m netos) se dibuja la figura agachada; en la sala de máquinas ≈ 1,66 m netos fuera del trunk de ESC_SM.
Los planos formales son `entregables/C0/planos/C0_arreglo_general.dxf` y `.pdf` (C0-AG-01, A1, escala 1:50) y `C0_secciones_arreglo.dxf` y `.pdf` (C0-AG-02, A2, cortes transversales A-A en la sala de máquinas y la cabina, B-B en la cabina y C-C en el alojamiento, con persona de 1,75 m, pisos, umbrales y escaleras); en el informe se incluyen recortes del PNG de 220 dpi en páginas apaisadas. Contienen las escaleras con peldaños y pasamanos, escapes, cuchetas, toilette, cocina, puertas de 1,95 m, hongos al techo, y los motores con ejes a 9° y hélices de Ø 0,90 m. Las abreviaturas (ESC_POP, ESC_E3, ESC_EMERG, TAD, etc.) están en el cuadro “Abreviaturas” del plano. Las cotas del DXF son líneas y texto (no entidades DIMENSION): no se actualizan al editar el dibujo.
APAISADO
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_perfil_popa.png|Arreglo general C0-AG-01: perfil longitudinal, sector de popa (espejo a x ≈ 11 m): locales E1 a E3, niveles de piso, escaleras con pasamanos, eje a 9° y hélice Ø 0,90 m, y cabina.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_perfil_proa.png|Arreglo general C0-AG-01: perfil longitudinal, sector de proa (hasta x ≈ 23 m; los niveles de piso figuran también en el cuadro de niveles).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cubierta.png|Arreglo general C0-AG-01: planta de cubierta principal (áreas de embarco 39,4 m² popa y 25,3 m² proa; escotillas enrasadas ESC_POP, ESC_AUX2, ESC_AUX, ESC_E3, ESC_EMERG y ESC_PP).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_bajo_cubierta.png|Arreglo general C0-AG-01: planta bajo cubierta (sala de máquinas, tanques, alojamiento con cuchetas, pañoles y pique; escaleras y escapes).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cabina.png|Arreglo general C0-AG-01: planta de cabina y timonera (NP +2,95): butacas, toilette, cocina, escaleras, ventanas de escape y puertas.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_techo.png|Arreglo general C0-AG-01: planta de techo (NP +5,05): salida S_TECHO y hongos de ventilación.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cuadros_caract.png|Arreglo general C0-AG-01: cuadro de características principales (valores canónicos v7), simbología de capas y abreviaturas.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cuadros_tanques_niveles.png|Arreglo general C0-AG-01: cuadros de tanques y de niveles de piso.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_notas_rotulo.png|Arreglo general C0-AG-01: notas, escala gráfica y rótulo.
VISTA|entregables/C0/planos/vistas/C0_secciones_arreglo_cortes.png|Cortes transversales A-A (x = 8,2 m), B-B (x = 10,55 m) y C-C (x = 11,2 m), C0-AG-02.
VERTICAL


# 5. Conclusiones y temas abiertos para C1 a C5
**Conclusiones.**
- (a) Los buques modelo se eligieron por una matriz multicriterio: BWB Pilot 20 WP (88,0 puntos), BWB Pilot 22 WP (87,0) y Hart ORC 181 (82,0, solo para el arreglo), con ZEYA LP, Defiant 64 y Damen 2205 como referencias y ORC 156 y Cheoy Lee descartados por Lw < 16 m. Las dimensiones no se escalan de un modelo: salen de la regresión y del cierre por pesos y se contrastan con la interpolación de los BWB.
- (b) El perfil operacional (Bahía Blanca más Río de la Plata) fija LOA = 21 m por el Agregado 2. El cierre ascendente por pesos da, en la condición de diseño (plena carga), Δ = 36,08 t (rosca 30,42 t + porte bruto 5,65 t) con T = 0,988 m a Lw/2 y calado navegacional de 1,253 m; la carena a T = 0,980 m (casco con astilla de proa P1) desplaza 34,88 t.
- (c) La resistencia a 21 kn es 42,3 kN (Savitsky acotado), corroborada por la serie NTUA (42,2 kN, banda ±8–10 %) y por encima de la cota de Mercier–Savitsky (56,3 kN, descartado). 2 × 519 kW (PB de servicio 954 kW, MCR requerida 1 060 kW, +2,1 %) dan 22,8 kn al 90 % de MCR (4.11) y 21 kn con el 80 % en calma.
- (d) La propulsión es de dos hélices de paso fijo de 0,90 m y 850 rpm con eje a 9° y reductor angular, sin túnel: el túnel agrava la cobertura (0,07 D) y cuesta +2 % de resistencia y 0,4–0,6 t de flotabilidad de popa. Quedan abiertos ψ ≈ 15° [EST] y la cobertura de 0,35 D.
- (e) El combustible útil de 4 150 L, con 241 L/h = 11,49 L/MN de diseño (8,91 L/MN esperado), da 361 MN a 21 kn (301 MN con 20 % de reserva) y cubre la misión de 300 MN + 20 % con una reserva real del 20,4 %.
- (f) La habitabilidad (2 cuchetas, toilette, cocina eléctrica) y las correcciones de la auditoría normativa (escaleras de 51,3° y 59,3° con pasamanos, escapes de 0,70 × 0,70 m en sala de máquinas y alojamiento, puertas de 1,95 m que abren hacia afuera, hongos al techo, alturas netas, evacuación estimada de 71–126 s) quedan incorporadas; el arreglo cumple 65 de 66 verificaciones, y la restante es la cobertura de hélice.
- (g) Las condiciones de carga cierran dentro de ±1,06 % Lw de trimado; el GMt es 2,99 m con asiento (2,85 m sin asiento) en plena carga.
**Temas abiertos para C1 a C5** (de `equipo/lista_de_tareas.md`, “Temas abiertos que pasan a C1–C5”, con responsable de etapa):
TABLA|Temas abiertos para C1–C5
| Etapa | Tema | Origen | Nota |
|---|---|---|---|
| C1 (estabilidad) | GMt ≈ 2,8–3,0 m (muy alto: rolido rápido, confort); criterios de estabilidad intacta aplicables (no hay fuente en `fuentes/`), KG crítico, aberturas de inundación, condición de embarco con prácticos en cubierta (+0,3 m de KG [EST]), superficie libre, volumen de apéndices (0,3–0,5 m³); escora por consumo desigual de combustible (≈ +2,3° con un tanque al 10 %); si el rolido fuera excesivo, evaluar CB = 0,30 (2.11.1) | 2.10, 2.11; A4-28 | usar GMt sin asiento en plena carga y salida y con asiento en llegada |
| C1 | Peso en rosca: masas [EST] de habilitación y electricidad (0,581 + 0,100 t) sin fuente; riesgo de rosca +10 % adicional al margen del 15 %; prueba de inclinación virtual | A4 “Puntos no cerrados” | cubiertas hoy por el margen del 15 % |
| C1 / C2 | Calado bajo (0,988 m de casco, 1,253 m con hélices) frente a la regresión (1,57 m): vigilar francobordo y compatibilidad con el canal de Bahía Blanca | R-07, 2.11.1 | |
| C2 (propulsión) | Resistencia con ensayo de remolque o CFD (Savitsky fuera de validez con Lk > Lw, incertidumbre ±20–30 %; Series 62, Compton, Mercier a 12–16 kn); tiras de pantoque (spray rails) | A4-34; 2.8.2; 3.5 | NTUA como contraste (±8–10 %) |
| C2 | Diseño de la hélice con diagrama del fabricante (Gawn o B-series, Burrill; ηo 0,58 contra 0,62), cobertura de 0,35 D con riesgo de ventilación, ψ ≈ 15° y pérdida de 0,25 %/° [EST] (Gerr no accesible; la alumna debe aportar la Tabla 7-1), descenso real del reductor angular ZF 665 (0,20–0,30 m [EST]), ficha del motor (altura cigüeñal–cárter), tramo de eje expuesto de 2,57 m, diámetro táctico ≤ 3 L (4.10); T20 reservado pero no modelado | A4-32/37, A3-48/49, F16 | decisión final hélice abierta o túnel con ensayo o CFD |
| C2 / 4.3.3 | Aceleración vertical en el puesto de mando (0,27 g en el LCG, 0,36–0,43 g a proa; ±40 %) y rolido: verificar con un programa de comportamiento en olas; Savitsky–Brown no está en `fuentes/` | 3.5; A3-N03 | riesgo declarado |
| C3 (estructura) | Escantillonado según reglas de clasificación (BV, ABS, DNV HSC; aleaciones 5083/6082 sin fuente verificada), bancadas del cárter, refuerzos de tanques integrales, resistencia de tapas, puertas y ventanas de escape, estructura de techo ≤ 0,10 m (altura neta de cabina 2,00 m, margen 20 mm; alojamiento 2,001 m, margen 21 mm sobre 1,98 m), rocker y cierre de pantoque como soluciones de volumen | A3-44/51 | confirmar al escantillonar |
| C3 / C4 | Brazolas contra tapas enrasadas en cubierta de embarco; pasamanos, peldaños y escalas verticales (ISO 14122-3 completa e ISO 14122-4 pendientes; Workboat Code cap. 6 y 15 y Ord. 3-19 pendientes) | R-12, N-02/03/06 | |
| C4 (seguridad) | Prueba de evacuación en ≤ 3 min (estimación de 71–126 s [EST]; estudio con ESC_SM abierta y cerrada), extinción fija, detección, cocina (detector y extintor), equipos del Agregado 3 y ubicaciones, fondeo y amarre, interpretación de 4.8.3 con la cabina sobre la sala de máquinas (consulta a la Prefectura), accionamiento de puertas y ventanas de escape, escala de práctico en la roda de 3,05–3,40 m | A3-46; N-35, N-44/45 | |
| C5 (sistemas) | Balance eléctrico detallado (alternadores 24 V de 100 A, inversor de 3 kVA, banco de 200 Ah, climatización [EST]; ubicación de baterías según 4.9.7; decisión sobre un grupo electrógeno de ≈ 6 kW si el armador exige hotel prolongado con motores parados); sistema de combustible con trasiego y cruce y sin tanque de servicio; instrumentos 4.7.2; ventilación de la sala de máquinas y del alojamiento (ruido en cucheta < 70 dB(A)); tuberías y aguas negras | A4-29, A3-37/38 | el plano muestra la reserva de lugar del GEN de A3, que A4-29 no incluye en el peso |
| Operación | Distancias de Bahía Blanca estimadas (sin carta del SHN); decisión de la alumna sobre el traslado a la Recalada (≈ 398–420 MN [EST], 110–116 % del combustible útil: escala en Quequén o Mar del Plata, o tanque de ≈ 4 800 L); estadística de olas y corrientes de Bahía Blanca; puerto de asiento (Puerto Rosales o Ing. White) | 1.2.2 | |
| Fuentes [EST] | Rangos de CP, CM, CWP y LCB de Series 62, Compton, Blount–Fox, Larsson–Eliasson; KG/D (Watson/Parsons); permeabilidades (HSC, SOLAS II-1); Adkins–Liebeck y Keller (propulsión); sfoc a carga parcial (×1,05 [EST]); criterio de trimado ±1 % Lw | 2.5, 2.8.3, 2.11 | pedidos al Agente 2 |
Valores no cerrados: contraste con Series 62 o Mercier a 12–16 kn, fichas reales de reductor, motor y ηG, cobertura de hélice y ψ (C2), GMt y estabilidad (C1), estructura (C3), evacuación real y seguridad (C4), electricidad (C5).

# Referencias
- [1] Prefectura Naval Argentina, Ordenanza 4-17 (Practicaje, lanchas de prácticos), con Agregados 1 a 4. https://www.argentina.gob.ar/sites/default/files/2019/03/1-2017-4.pdf (copia local en contexto/normativa/).
- [2] Departamento de Ingeniería Naval, Proyecto Final, Consigna Nro. 0 “Proyecto básico” (contexto/texto/C0_Proyecto_Basico.txt).
- [3] fuentes/buques_modelo.md y buques_modelo.csv (F01); fuentes/F09_BWB_Pilot_20_22_WP.md; fuentes/F10_consumos_lanchas_practicos.md. BWB Pilot 20 WP: https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-20-WP.pdf ; BWB Pilot 22 WP: https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-22-WP.pdf ; Damen Stan Pilot 2205: https://damen.com/vessels/high-speed-crafts/stan-pilots/stan-pilot-2205-frp ; ZEYA LP: https://comexonline.com.ar/noticias/val/62670/grupo-servicios-maritimos-incorporo-la-lancha-de-practicos-zeya-lp-un-paso-adelante-en-la-innovacion-y-seguridad-maritima.html ; Holyhead 15 m: https://pdf.nauticexpo.com/pdf/holyhead-marine-services/15m-pilot-boat/32852-135957.html ; Metal Shark Defiant 64 (contexto/material_ana/Defiant_64_-_Pilot.pdf).
- [4] fuentes/perfil_operacional_local.md (F02): La Nación, qué hacen los prácticos: https://www.lanacion.com.ar/economia/que-hacen-los-practicos-y-por-que-son-fundamentales-para-el-comercio-nid04082026/ ; pontón Recalada: https://www.lanacion.com.ar/sociedad/ponton-recalada-la-ultima-frontera-comercial-del-rio-de-la-plata-nid2200921/ ; Prefectura, estacionario Recalada: https://www.argentina.gob.ar/node/174386 ; Decreto 405/2007 (Uruguay): https://www.impo.com.uy/bases/decretos-reglamento/405-2007 ; Puerto Rosales: https://nabsa.com.ar/ports/bahia-blanca.html ; Bahía Blanca (distancias): https://www.findaport.com/port-of-bahia-blanca ; oleaje del Río de la Plata exterior (INA): https://www.ina.gob.ar/ifrh-2014/Eje4/4.25.pdf
- [5] fuentes/metodos_proyecto.md (F03): Savitsky, D., Hydrodynamic design of planing hulls, Marine Technology 1(1), SNAME, 1964; Savitsky y Brown, Marine Technology 13(4), 1976, https://trid.trb.org/View/44038 ; Radojčić et al., FME Transactions 54(2), 2026, https://simlab.mas.bg.ac.rs/_media/istrazivanje/fme/vol54/2/8_d._radojcic_et_al.pdf ; Watson/Parsons y Larsson–Eliasson (bibliográficos, no verificados).
- [6] fuentes/motores_preliminar.md (F04): Scania DI13: https://www.scania.com/content/dam/group/press-and-media/exhibitions---events/smm-2024/scania-marine-power-solutions-product-range.pdf ; Scania DI13 304M: https://scania.com/content/dam/scanianoe/market/us/experience-scania/news-and-events/DI13304M_662kW.PDF ; Volvo Penta D16MH (fichas BWB).
- [7] fuentes/metodos_ampliacion.md (F05): Varda et al., SORTA 2012 (Mercier–Savitsky, Lahtiharju): https://core.ac.uk/download/34008607.pdf ; Grubišić y Begović (predicción de rosca); masa por persona de 75 kg (MGN 347, MCA).
- [8] Pantocarène / Hart Marine, ORC 181.P-sr, plano de arreglo general N° 2M71003-PL01 (contexto/material_ana/ORC181-GA_end-1_-_MODELO_1.jpg).
- [9] Hart Marine, ORC 156.P-se, plano de arreglo general (contexto/material_ana/ORC_156_-_MODELO_2.jpg); modelo descartado (Lw < 16 m).
- [10] Cheoy Lee Shipyards, 15 m Pilot Launch (contexto/material_ana/Pilot_Launch_Cheoy_Lee_-_MODELO_3.jpg); modelo descartado (Lw < 16 m).
- [11] Planilla de lanchas de prácticos de la alumna (contexto/material_ana/Datos_Proyecto_Final.xlsx); no se usan las columnas de combustible ni de autonomía.
- [12] Decisiones del equipo: equipo/decisiones_agente3.md (A3-01 a A3-53) y equipo/decisiones_agente4.md (A4-01 a A4-39), con los cálculos reproducibles en calculos/agente3/ y calculos/agente4/; selección de modelos: calculos/agente3/seleccion_modelos/.
- [13] Modelo de casco y tanques: calculos/agente3/casco.py, calculos/agente4/tanques/tanques.py; valores finales: calculos/agente3/salida_c04/valores_finales_C0.md y calculos/agente4/cierre_v7/salida/cierre_v7.txt.
- [14] Serie NTUA de doble pantoque: Grigoropoulos, G. y Loukakis, T., resistencia de la serie sistemática (1999, SNAME Trans. 110, 2002; olas regulares, 2010); fichas fuentes/F06_NTUA_1_Resistencia_doble_pantoque_1999.md, F07_NTUA_2_Resistencia_Parte_I_2002.md y F08_NTUA_3_Olas_regulares_2010.md; PDF en contexto/material_ana/NTUA/.
- [15] Normas usadas solo por analogía (extractos verificados): fuentes/F11_HSC_Code_cap4_escape.md (HSC Code 2000 cap. 4.7), F12_SOLAS_II2_reg13_escape.md (SOLAS II-2/13), F13_ISO_14122-3_9094_15085_parcial.md (solo 600 ≤ g + 2h ≤ 660 mm verificado), F14_PNA_ordenanzas_busqueda.md y F15_Workboat_Code_3_pendiente.md (pendientes).
- [16] Túnel y huelgos de hélice: fuentes/F17_Blount_Propeller_Tunnels.md (Blount, Design of Propeller Tunnels for High-Speed Craft, leído con figuras 1 y 3), F18_huelgos_otras_fuentes.md (huelgos de otros fabricantes, no verificados); fuentes/F16_Gerr_tuneles_huelgos.md (Gerr: texto no accesible, no se atribuye ningún valor).


# Anexo A. Tabla de offsets (resumida)
Offsets del casco con astilla de proa P1 cada cuatro cuadernas (cada 2 m). Semimangas a estribor y alturas desde la línea base, en metros; la tabla completa (cuadernas #0 a #41 cada 0,5 m, semimangas a z = 0 a 3,5 m cada 0,25 m) está en `modelo/casco/offsets_semimangas.csv` y en formato largo en `offsets_puntos.csv` (copias de `calculos/agente3/salida_c03/`).
TABLA|Offsets resumidos (cuaderna #0 = Ppp; #39 = Ppr)
| Cuaderna | x [m] | z quilla [m] | y pantoque [m] | z pantoque [m] | y trancanil [m] | z trancanil [m] | z cubierta crujía [m] |
|---|---|---|---|---|---|---|---|
| #0 | 0,000 | 0,3419 | 2,5070 | 1,0608 | 2,7900 | 2,5500 | 2,6058 |
| #4 | 2,000 | 0,2512 | 2,6733 | 1,0593 | 2,9502 | 2,5092 | 2,5682 |
| #8 | 4,000 | 0,1744 | 2,7250 | 1,0410 | 3,0000 | 2,4790 | 2,5390 |
| #12 | 6,000 | 0,1116 | 2,7232 | 1,0184 | 3,0000 | 2,4636 | 2,5236 |
| #16 | 8,000 | 0,0628 | 2,5954 | 0,9625 | 3,0000 | 2,4534 | 2,5134 |
| #20 | 10,000 | 0,0280 | 2,3540 | 0,8926 | 3,0000 | 2,4508 | 2,5108 |
| #24 | 12,000 | 0,0111 | 2,0288 | 0,8377 | 2,9753 | 2,5044 | 2,5639 |
| #28 | 14,000 | 0,0340 | 1,6326 | 0,8158 | 2,8334 | 2,6000 | 2,6567 |
| #32 | 16,000 | 0,1510 | 1,1730 | 0,9314 | 2,4702 | 2,7109 | 2,7603 |
| #36 | 18,000 | 0,4774 | 0,6555 | 1,2198 | 1,7816 | 2,8732 | 2,9089 |
| #39 | 19,500 | 0,9800 | 0,2318 | 1,3462 | 0,9888 | 3,0500 | 3,0698 |
| #40 | 20,000 | 1,5074 | 0,0841 | 1,6558 | 0,6633 | 3,1485 | 3,1618 |
| #41 | 20,500 | 2,4850 | 0,0000 | 2,4850 | 0,3043 | 3,2858 | 3,2919 |


# Anexo B. Hidrostáticas
Tabla hidrostática del casco final con astilla de proa P1, agua de mar (ρ = 1,025), asiento 0, sin apéndices. Archivo completo cada 0,05 m: `calculos/agente3/salida_c03/hidrostaticas_mar_1025.csv` (y agua dulce en `hidrostaticas_dulce_1000.csv`). Para T < 0,6 m la flotación pierde la popa (rocker) y Lwl < Lw. Los valores de diseño a T = 0,98 m son los de la fila exacta de la tabla (no interpolar entre 0,95 y 1,00 m); no son una condición de carga (2.1.1).
TABLA|Hidrostáticas por calado (fila T = 0,98 m con los valores exactos de la hidrostática de referencia)
| T [m] | ∇ [m³] | Δ [t] | LCB [m] | KB [m] | Awp [m²] | LCF [m] | KMt [m] | KMl [m] | TPC [t/cm] | MTC [t·m/cm] | CB | CP | CM | CWP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,30 | 1,83 | 1,87 | 10,095 | 0,218 | 16,0 | 9,429 | 1,324 | 116,8 | 0,164 | 0,112 | 0,239 | 0,606 | 0,395 | 0,630 |
| 0,40 | 3,88 | 3,98 | 9,547 | 0,290 | 25,1 | 8,794 | 1,825 | 111,5 | 0,258 | 0,227 | 0,271 | 0,622 | 0,436 | 0,703 |
| 0,50 | 6,85 | 7,03 | 9,147 | 0,360 | 34,4 | 8,490 | 2,355 | 96,2 | 0,353 | 0,345 | 0,294 | 0,645 | 0,456 | 0,739 |
| 0,60 | 10,76 | 11,03 | 8,879 | 0,430 | 43,8 | 8,331 | 2,909 | 82,7 | 0,449 | 0,465 | 0,310 | 0,665 | 0,467 | 0,758 |
| 0,70 | 15,61 | 16,00 | 8,695 | 0,499 | 53,2 | 8,238 | 3,475 | 72,1 | 0,546 | 0,587 | 0,322 | 0,681 | 0,473 | 0,768 |
| 0,80 | 21,40 | 21,94 | 8,565 | 0,567 | 62,7 | 8,181 | 4,048 | 63,8 | 0,643 | 0,712 | 0,330 | 0,693 | 0,475 | 0,773 |
| 0,90 | 28,11 | 28,82 | 8,463 | 0,635 | 71,2 | 8,072 | 4,484 | 56,4 | 0,729 | 0,824 | 0,335 | 0,703 | 0,476 | 0,763 |
| 0,95 | 31,76 | 32,56 | 8,414 | 0,668 | 74,7 | 8,001 | 4,614 | 53,2 | 0,766 | 0,876 | 0,336 | 0,707 | 0,475 | 0,751 |
| 1,00 | 35,58 | 36,47 | 8,366 | 0,701 | 77,9 | 7,933 | 4,693 | 50,3 | 0,798 | 0,927 | 0,339 | 0,713 | 0,475 | 0,741 |
| 1,10 | 43,59 | 44,68 | 8,280 | 0,765 | 81,5 | 7,921 | 4,438 | 44,6 | 0,835 | 1,004 | 0,367 | 0,729 | 0,504 | 0,756 |
| 1,20 | 51,83 | 53,13 | 8,231 | 0,827 | 83,2 | 8,022 | 4,039 | 39,3 | 0,853 | 1,048 | 0,396 | 0,742 | 0,533 | 0,763 |
| 1,30 | 60,24 | 61,75 | 8,209 | 0,886 | 85,0 | 8,117 | 3,760 | 35,3 | 0,871 | 1,091 | 0,420 | 0,753 | 0,558 | 0,770 |
| 1,40 | 68,82 | 70,54 | 8,203 | 0,944 | 86,7 | 8,205 | 3,561 | 32,2 | 0,888 | 1,132 | 0,441 | 0,761 | 0,579 | 0,777 |




# Anexo C. Reproducción de los cálculos y del informe
Cálculo del casco (con astilla de proa P1): `cd calculos/agente3 && python3 c03_ajuste.py && python3 c03_genera.py`; arreglo, trimado y valores finales: `python3 c04_arreglo.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c04_valores_finales.py` (evacuación: `c04_evacuacion.py`, llamado por `c04_arreglo.py`). Selección de modelos: `cd calculos/agente3/seleccion_modelos && python3 seleccion_modelos.py`. Contraste NTUA: `c0_ntua_contraste.py`, `c0_ntua_aceleracion.py`, `c0_ntua_variantes.py`. Tanques y cierre: `cd calculos/agente4/tanques && python3 run_tanques.py && python3 cierre_tanques.py`; cierre v7: `cd ../cierre_v7 && python3 cierre_v7.py`; hélice y túnel: `cd ../tunel && python3 helice_tunel.py`. Cifras de este informe recalculadas: `python3 entregables/C0/scripts/calc_c0_v7.py` (resistencia, NTUA, Mercier–Savitsky, consumo) y `python3 entregables/C0/scripts/figuras_c0.py` (figuras v7 de calado, coeficientes, curva R–PE y perfil de misión). DXF 3D de tanques: `python3 entregables/C0/scripts/tanques_dxf_c0.py`. Planos: `cd entregables/C0/scripts && python3 planos_lineas.py && python3 planos_arreglo.py && python3 planos_secciones.py` (DXF, PDF y PNG a 220 dpi, más recortes en `planos/vistas/`). Informe: `python3 entregables/C0/scripts/genera_informe_c0.py` (genera `informe_C0.docx` desde `informe_C0.md`). Paquete del modelo para Maxsurf: `entregables/C0/modelo/` (ver `LEEME.md`).

# Anexo D. Decisiones de proyecto citadas en la columna “Origen”
Las decisiones completas, con sus cálculos, están en `equipo/decisiones_agente3.md` (A3-xx) y `equipo/decisiones_agente4.md` (A4-xx).
TABLA|Decisiones citadas
| Código | Tema |
|---|---|
| A3-01 | Zona de operación y puerto de asiento (Bahía Blanca, también Río de la Plata) |
| A3-03 | Perfil operacional de los modelos y adecuación local |
| A3-11 | Dimensiones principales cerradas, Opción B, LOA 21 m |
| A3-12 | Especificación técnica ampliada |
| A3-16 | Perpendiculares, línea base y convención de ejes |
| A3-17 | Modelo paramétrico del casco de pantoques duros |
| A3-19 | Hidrostáticas a la flotación de referencia (T = 0,98 m) |
| A3-23 | Corrección del perfil operacional: asiento en Bahía Blanca |
| A3-24 | Regresiones de combustible sin los datos de la alumna |
| A3-25 | Subdivisión, niveles y sala de máquinas |
| A3-30 | Cierre de trimado y correcciones del arreglo |
| A3-31…34 | Re-selección multicriterio de buques modelo y aspectos adoptados |
| A3-N01…N04 | Contraste con la serie NTUA: coeficientes, segundo pantoque, variantes P1–P4, aceleración |
| A3-35 | Astilla de proa P1 aplicada; casco regenerado |
| A3-36, A3-37, A3-38 | Alojamiento de 2 cuchetas, toilette y cocina eléctrica |
| A3-39, A3-40 | Piso de cabina a 2,95 m; hojas de ruta con ítems nuevos |
| A3-41…A3-47 | Auditoría normativa: escaleras, escapes, puertas y ventanas, alturas netas, cubierta, evacuación |
| A3-48…A3-53 | Eje y ψ, sin túnel ni pocket, hélice D 0,90 m, alineación y ratificación del cierre v7 |
| A4-01 | Perfil de carga (sin combustible de la planilla) |
| A4-02 | Peso en rosca por grupos y elección de material |
| A4-04 | Porte bruto |
| A4-05 | KG estándar y LCG por grupos |
| A4-08 | Cierre de Δ con valores acordados |
| A4-09 | Segundo método de resistencia: Mercier–Savitsky |
| A4-10 | Potencia final MCR y familia de motores |
| A4-11 | Combustible con la potencia final y suficiencia de 300 MN |
| A4-13 | Savitsky con la geometría real del casco |
| A4-14 | Requisitos de volumen de tanques |
| A4-20 | Ratificación del cierre (reemplazada por v7) |
| A4-21…A4-26 | Método NTUA, diagnóstico de consumo frente al BWB, recalibración, potencia instalada y habilitación |
| A4-27, A4-28 | El margen de diseño suma; cierre con casco P1 |
| A4-29 | Balance eléctrico preliminar y generación |
| A4-30…A4-32 | Hélice preliminar, alternativas con y sin túnel, recomendación sin túnel |
| A4-33…A4-36 | Definición del calado, Savitsky libre y acotado, reserva de combustible, cierre v6 |
| A4-37…A4-39 | Confirmación de A3-48/49/50, tanque de 4 150 L, cierre v7 FINAL y autonomía contra velocidad |



# Anexo E. Verificación normativa del arreglo (tabla completa)
Tabla completa de `calculos/agente3/salida_c04/verificaciones_c04.csv` (copia en `modelo/arreglo/`), con los valores de diseño v7 del arreglo general (66 verificaciones: 65 cumplen y 1 no cumple). La columna “Requisito / referencia” cita el artículo de la Ordenanza 4-17 [1] y, donde esta no fija un valor, la analogía HSC Code, SOLAS II-2/13 o ISO 14122-3 [15] (V-extracto) o el criterio de proyecto [EST]; [NV] = referencia no verificada en `fuentes/`.
TABLA|Verificaciones del arreglo general C0 v7 (Ord. 4-17; HSC/SOLAS/ISO solo por analogía)
| N.º | Ítem | Valor de diseño | Requisito / referencia | Estado |
|---|---|---|---|---|
| 1 | Butaca (ancho x prof.) | 450 x 620 mm | >= 450 x 620 (4.6.2.1) | cumple |
| 2 | Paso entre filas | 1020 mm (620 + 400) | persona-respaldo siguiente >= 120 mm | cumple |
| 3 | Pasillo central cabina = puertas | 0,70 m = puertas 0,70 m (popa y laterales) | 4.6.2.4: pasillos = ancho de puertas, >= 500 mm; 4.5: puertas >= 600 mm | cumple |
| 4 | Pasillo transversal / entre tripulantes / frente a consola | 0,71 / 0,70 (abierta ESC_ALOJ) - 1,43 (cerrada) / 0,73 m | >= ancho de puertas 0,70 m (4.6.2.4) en todos (N-15, N-16, N-17) | cumple |
| 5 | Altura NETA de cabina (cielorraso terminado - piso terminado) | 2,00 m = techo 5,05 - viga 0,09 - revest. 0,01 - piso 2,95 (margen 20 mm); ductos HVAC solo en rincones /y/>1,2, luminarias embutidas | >= 1,98 m donde transiten personas (4.6.2.8) | cumple |
| 6 | Salidas de cabina (cantidad, proa/popa, medidas) | popa crujía 0,70; laterales x 10,55 (2) 0,70; ventanas de escape a proa x 11,50-12,10 (2) 0,60 x 0,80; techo 0,36 m² | >= 2, una a proa y otra a popa del último asiento (4.6.2.5); 500 x 700 (4.6.2.6) | cumple |
| 7 | Pasillo lateral de cubierta | 1,23 m | >= 0,70 (4.4.2.3) | cumple |
| 8 | Barandas / pasamanos de cubierta | altura 0,90 m a 0,10 m del trancanil; tramos [(0,3, 1,0), (2,2, 17,0)] | >= 0,90 m y <= 1,5 m del trancanil (4.4.3); tramos = nota | cumple |
| 9 | Regala/borda | 100 mm | <= 150 mm, sin borda (4.4.4) | cumple |
| 10 | Puesto de reunión | 3,90 m² | >= 3,85 m² (0,35 x 11) junto a la balsa (4.6.2.10) | cumple |
| 11 | Visibilidad de embarco (4.6.1) | proa: h_min 0,55 m en x=14; popa: 1,25 m en x=7 | ver cabeza y torso (alt. >= 1,2-1,4 m) de personas en el área de embarco; estrado 0,30 m para el patron | cumple |
| 12 | Inodoro y lavabo | si (cabina) | 4.6.3 | cumple |
| 13 | Baterías fuera del local del motor | E2 (auxiliares) | 4.9.7 | cumple |
| 14 | 2 baterías por motor | 4 baterías | 4.9.1 | cumple |
| 15 | Mamparo de colisión | x=18,0 m = 7,7 % Lw desde Ppr: 1,5 m | 0,05-0,08 Lw (0,98-1,56 m) [analogía SOLAS II-1/12, EST; sin norma PNA en esta fuente] | cumple |
| 16 | Francobordo Ppr / cubierta continua | ver A3-20 | 4.3.1.2 / 4.4.4 | cumple |
| 17 | Cucheta CU_E: dimensiones | 2,00 x 0,75 m (colchón) | >= 1,90 x 0,70 m (criterio de Ana; MLC A3.1 ref. 198 x 80 cm para >= 200 GT, no aplicable) | cumple |
| 18 | Cucheta CU_E: altura libre sobre el colchón | 1,26 m | >= 0,75 m para sentarse/girar [EST, práctica naval; sin norma PNA] | cumple |
| 19 | Cucheta CU_E: cabe en el casco | semimanga interior a z=1,10: 2,12 m >= y_ext 1,30 m | semimanga interior >= borde exterior del colchón + 0,05 | cumple |
| 20 | Cucheta CU_B: dimensiones | 2,00 x 0,75 m (colchón) | >= 1,90 x 0,70 m (criterio de Ana; MLC A3.1 ref. 198 x 80 cm para >= 200 GT, no aplicable) | cumple |
| 21 | Cucheta CU_B: altura libre sobre el colchón | 1,26 m | >= 0,75 m para sentarse/girar [EST, práctica naval; sin norma PNA] | cumple |
| 22 | Cucheta CU_B: cabe en el casco | semimanga interior a z=1,10: 2,12 m >= y_ext 1,30 m | semimanga interior >= borde exterior del colchón + 0,05 | cumple |
| 23 | Alojamiento: altura libre del pasillo central (x 10,0-13,9) | 2,001 - 2,145 m | >= 1,98 m donde transitan personas (4.6.2.8, criterio extendido al alojamiento) | cumple |
| 24 | Alojamiento: ancho del pasillo central | 1,10 m | >= 0,70 m (= puertas 4.6.2.4) y >= 0,50 | cumple |
| 25 | Alojamiento: 2 vías de salida | escala inclinada ESC_ALOJ (pie x 11,94) + escotilla de escape 0,70 x 0,70 (0,49 m²) en x 13,25-13,95, escala vertical x 13,80 (separación 1,86 m) | >= 2 salidas independientes (analogía 4.6.2.5-6: >= 500 x 700 y >= 0,25 m²; SOLAS II-2/13 y HSC 4.7.12 (F11-F12, V-extracto)) | cumple |
| 26 | Alojamiento: sin motores ni tanques de combustible debajo (Ord. 4.8.3) | motores x 6,0-8,5, combustible x 2,5-5,05 (v7, A4-38); cuchetas x 10,2-12,2; BH3 (x=10,0) entre ellos | 4.8.3: no instalar motores/tanques de combustible debajo de espacios de alojamiento | cumple |
| 27 | Alojamiento: distancia a la sala de máquinas | cabecera de popa de las cuchetas a 1,7 m del motor | aislación acustica/termica/ignifuga del BH3 (A-0, [EST]); ruido < 70 dB(A) en cucheta a verificar en C4/C5 | cumple |
| 28 | Alojamiento: ventilación | 224 m³/h (8 ren./h sobre 27,9 m3 netos; mínimo 2 x 30 m³/h/persona) | >= 60 m³/h (2 durmientes x 30) [EST] | cumple |
| 29 | Toilette: inodoro marino + lavamanos | 0,95 x 1,00 m con puerta 0,60 m | 4.6.3 (viaje redondo > 1 h); local >= 0,80 x 0,90 m [EST] | cumple |
| 30 | Cocina: anafe eléctrico + pileta + heladera | mesada 0,60 m de fondo, 0,95 m de largo | sin gas a bordo (ver A3-35); anafe a >= 0,30 m de paredes combustibles [EST] | cumple |
| 31 | Cocina: no invade el pasillo central ni las puertas | mesada en y 0,45-1,45; pasillo central /y/<=0,35; puerta popa /y/<=0,35 | pasillo 0,70 m libre (4.6.2.4) | cumple |
| 32 | Sin solapes tanques de aceite / sentinas vs equipos (GEN, TAB, BAT, CO2, motores) | solapes: ninguno | sin interferencia (A4 observo solape TAC-GEN) | cumple |
| 33 | Sin solapes entre equipos de E2/E3/E4 | solapes: ninguno | sin interferencia | cumple |
| 34 | Cárter del motor dentro del casco | cárter z=0,63; forro en el borde exterior del cárter z=0,58 (luz 0,05 m) | fondo del cárter >= forro + 0,05 m | cumple |
| 35 | Inclinación del eje | 9,0 ° (reductor angular; directo 11,6) | <= ~10 ° recomendable para hélice (cavitacion/flujo) [práctica, sin fuente] | cumple |
| 36 | Cobertura de hélice (flotacion - punta superior) | 0,32 m = 0,35 D | >= 0,5 D deseable (C2); riesgo de ventilación | **no cumple** |
| 37 | Combustible cabe en E2 | 4,85 m3 neto vs 4,30 | 4 298 L (A4-11) | cumple |
| 38 | ESC_SM: abertura del piso de cabina sin pisar butacas/consola/cocina/toilette | abertura x 7,95-9,95, y -0,35...0,35 (2,00 x 0,70 m); choques: ninguno | sin interferencia (N-04, N-07) | cumple |
| 39 | ESC_SM: pendiente / peldaños / g+2h | 51,3 ° (único valor), 10 contrahuellas h=0,225 m, huella g=0,180 m, g+2h=0,630 m, ancho libre 0,60 m | 600 <= g+2h <= 660 mm (ISO 14122-3 cl. 5.1, confirmado en muestra publica); 45-75 ° = escala de peldaños; ancho >= 0,60 m [NV] | cumple |
| 40 | ESC_SM: libre vertical sobre cada peldaño | min 2,23 m sobre los 9 peldaños (hasta el cielorraso por la abertura) | >= 1,90 m (práctica 1,90-2,00; ISO 14122-3 3.1.4 [valor NV]) | cumple |
| 41 | ESC_SM: paso de la cabeza (persona 1,80 m, cuerpo 0,30 m hacia el pie) | margen horizontal a los bordes de abertura/trunk min 0,14 m; holgura vertical bajo vigas/piso min 0,05 m | margen >= 0,10 m y holgura >= 0,05 m (N-04, N-07: antes ~0) | cumple |
| 42 | ESC_SM: pasamanos | ambos lados, 0,95 m normal a la linea de peldaños, diám. 32 mm, prolongado 0,30 m sobre el piso desde el borde superior | [EST] 0,90-1,10 m (ISO 14122-3 [NV]) | cumple |
| 43 | ESC_ALOJ: abertura del piso de cabina sin pisar butacas/consola/cocina/toilette | abertura x 10,40-12,00, y -0,45...0,25 (1,60 x 0,70 m); choques: ninguno | sin interferencia (N-04, N-07) | cumple |
| 44 | ESC_ALOJ: pendiente / peldaños / g+2h | 59,3 ° (único valor), 11 contrahuellas h=0,235 m, huella g=0,140 m, g+2h=0,611 m, ancho libre 0,60 m | 600 <= g+2h <= 660 mm (ISO 14122-3 cl. 5.1, confirmado en muestra publica); 45-75 ° = escala de peldaños; ancho >= 0,60 m [NV] | cumple |
| 45 | ESC_ALOJ: libre vertical sobre cada peldaño | min 2,23 m sobre los 10 peldaños (hasta el cielorraso por la abertura) | >= 1,90 m (práctica 1,90-2,00; ISO 14122-3 3.1.4 [valor NV]) | cumple |
| 46 | ESC_ALOJ: paso de la cabeza (persona 1,80 m, cuerpo 0,30 m hacia el pie) | margen horizontal a los bordes de abertura/trunk min 0,14 m; holgura vertical bajo vigas/piso min 0,05 m | margen >= 0,10 m y holgura >= 0,05 m (N-04, N-07: antes ~0) | cumple |
| 47 | ESC_ALOJ: pasamanos | ambos lados, 0,95 m normal a la linea de peldaños, diám. 32 mm, prolongado 0,30 m sobre el piso desde el borde superior | [EST] 0,90-1,10 m (ISO 14122-3 [NV]) | cumple |
| 48 | ESC_SM: segunda vía de E3 y separación | ESC_SM pie x 8,15 / ESC_E3 x 5,70: 2,45 m (E3 x 5,5-10,0) | 2 medios de escape en espacios de máquinas (HSC 4.7.17 / SOLAS II-2/13.4, F11-F12, V-extracto, solo analogía; con E3 de 4,5 m < 5 m y sin entrada de rutina bastaria 1: se adopta 2 por conservadurismo); 4-17 sin requisito | cumple |
| 49 | ESC_SM/ESC_ALOJ: rellano compartido y separación de aberturas | abertura SM hasta x 9,95; ALOJ desde x 10,40: 0,45 m de piso fijo (rellano) entre ambas | >= 0,40 m de rellano, no abrir ambas a la vez (procedimiento) | cumple |
| 50 | ESC_SM vs pozo de sentinas (TSL) y motores | pie x 8,15 entre motores (x 6,0-8,5, /y/>=0,55; escala /y/<=0,35); TSL x 8,8-9,4 bajo el piso z 0,70, bajo la escala | sin interferencia | cumple |
| 51 | ESC_EMERG: escotilla y escala vertical | abertura 0,70 x 0,70 m (0,49 m²); escala 8 peldaños cada 0,279 m, ancho 0,50, libre detras 0,15 m | >= 0,50 x 0,70 (4.6.2.6 analogía) y >= 0,25 m² (4.6.2.5); peldaños cada 0,25-0,30 m, ancho >= 0,40 (ISO 14122-4 [NV]) | cumple |
| 52 | ESC_E3: escotilla y escala vertical | abertura 0,70 x 0,70 m (0,49 m²); escala 6 peldaños cada 0,294 m, ancho 0,50, libre detras 0,15 m | >= 0,50 x 0,70 (4.6.2.6 analogía) y >= 0,25 m² (4.6.2.5); peldaños cada 0,25-0,30 m, ancho >= 0,40 (ISO 14122-4 [NV]) | cumple |
| 53 | ESC_AUX: escotilla y escala vertical | abertura 0,70 x 0,70 m (0,49 m²); escala 6 peldaños cada 0,263 m, ancho 0,50, libre detras 0,15 m | >= 0,50 x 0,70 (4.6.2.6 analogía) y >= 0,25 m² (4.6.2.5); peldaños cada 0,25-0,30 m, ancho >= 0,40 (ISO 14122-4 [NV]) | cumple |
| 54 | ESC_AUX2: escotilla y escala vertical | abertura 0,70 x 0,70 m (0,49 m²); escala 6 peldaños cada 0,267 m, ancho 0,50, libre detras 0,15 m | >= 0,50 x 0,70 (4.6.2.6 analogía) y >= 0,25 m² (4.6.2.5); peldaños cada 0,25-0,30 m, ancho >= 0,40 (ISO 14122-4 [NV]) | cumple |
| 55 | E2 con CO2: dos vías | ESC_AUX x 4,35 y ESC_AUX2 x 2,15 (2,20 m) | 2 medios (HSC 4.7.17 / SOLAS II-2/13.4.2.3, F11-F12, V-extracto: 1 basta si el local mide < 5 m y no se entra de rutina; E2 mide 3,5 m pero tiene CO2 fijo: se adopta 2); 4.8.2.1 | cumple |
| 56 | Escotillas en la cubierta de embarco: enrasadas sin brazola (R-12) | ESC_POP, ESC_AUX, ESC_AUX2, ESC_E3, ESC_PP, ESC_EMERG, ESC_MOT: tapa enrasada; unica brazola 450 mm: S_TECHO (techo) | 4.4.1/4.4.2.1/4.5 (R-12); sin notas "brazola 450" en cubierta | cumple |
| 57 | Hongos de ventilación fuera de las areas de embarco | en el techo de cabina x 12,4, y +-1,30, z 5,05 (brazola 0,30); área de embarco proa x >= 13,5 y popa x <= 7,0 | sin aberturas en la cubierta de trabajo (4.4.1; R-12) | cumple |
| 58 | Puerta S_POP: alto libre / ancho libre / umbral / sentido | alto 1,95 m, ancho libre 0,70 m, umbral min 0,494 m, hacia afuera (popa), bisagra a estribor, 90 ° sobre la cubierta d | alto >= 1,90; ancho >= 0,70 (pasillo = puerta, 4.6.2.4; >= 0,60, 4.5); umbral >= 0,45 (0,40 popa de crujía, 4.5); apertura hacia la via de evacuación | cumple |
| 59 | Puerta S_LAT_E: alto libre / ancho libre / umbral / sentido | alto 1,95 m, ancho libre 0,70 m, umbral min 0,484 m, hacia afuera (ruta de evacuación), bisagra a proa, hoja abatida 180 gr | alto >= 1,90; ancho >= 0,70 (pasillo = puerta, 4.6.2.4; >= 0,60, 4.5); umbral >= 0,45 (0,40 popa de crujía, 4.5); apertura hacia la via de evacuación | cumple |
| 60 | Puerta S_LAT_B: alto libre / ancho libre / umbral / sentido | alto 1,95 m, ancho libre 0,70 m, umbral min 0,484 m, hacia afuera (ruta de evacuación), bisagra a proa, hoja abatida 180 gr | alto >= 1,90; ancho >= 0,70 (pasillo = puerta, 4.6.2.4; >= 0,60, 4.5); umbral >= 0,45 (0,40 popa de crujía, 4.5); apertura hacia la via de evacuación | cumple |
| 61 | Pasillo lateral de cubierta con puerta abierta | hoja a 180 ° contra el casillaje: 1,23 - 0,06 = 1,17 m; (a 90 °: 0,53 m) | >= 0,70 m (4.4.2.3) | cumple |
| 62 | Salida a proa del último asiento (ventanas de escape) | x 11,80 (0,60 x 0,80) > frente de butacas T 11,47; consola desde x 12,20 | 4.6.2.5: una a proa y otra a popa de los locales con personas (N-31); 4.6.2.6 500 x 700 | cumple |
| 63 | S_TECHO: area | 0,36 m² (0,60 x 0,60) | >= 0,25 m² (4.6.2.5) | cumple |
| 64 | Alturas netas de locales técnicos E1-E3 (sin tránsito habitual) | E1 1,42, E2 1,48, E3 1,66 m netos (E3 erguido en el trunk 2,15 m); E4 pasillo 2,00 m | 4.6.2.8 aplica a cabina "donde transiten personas": E1-E3 sin tránsito habitual: no aplica (justificado); E4 >= 1,98 | cumple |
| 65 | Área de embarco de proa neta de balsa (N-34) | bruta 25,3 m² - balsa 0,98 m² = 24,3 m²; escotillas enrasadas no son obstaculo; pasillos laterales libres >= 1,23 m | area libre sin obstaculos (4.4.2.1/4.4.2.3): la balsa va sobre cuna junto al eje, fuera de los pasillos laterales | cumple |
| 66 | Tiempo de evacuación estimado [EST] (Agregado 4 pto 6: <= 180 s) | central 71 s ; pesimista 123 s ; pesim_bloqueo_babor 123 s ; pesim_bloqueo_popa 126 s | <= 180 s desde zafarrancho (con chalecos) hasta el puesto de reunion; metodo distancias/velocidades/flujo (MSC.1/Circ.1533 simplificado [NV]); prueba real ante la Prefectura (4.6.2.11) | cumple |

