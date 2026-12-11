CARATULA|Universidad: [completar]|Cátedra y docentes: [completar]|Alumna: Ana [completar apellido]|Legajo: [completar]|Fecha de emisión: 9 de diciembre de 2026|Etapa: C0 – Proyecto básico (perfil operacional, características principales, formas del casco y arreglo general preliminar)|Versión: v14 – C0 FINAL (valores canónicos v14: túnel parcial en el casco, ejes paralelos a crujía, motor real Volvo Penta D16 MH + reductor ZF 2050 A, hélice Ø 1,00 m; sobre la base v13 de casco p_c 1,3, casillaje 1,4 t, habitabilidad bajo cubierta y pruebas de circulación)

# Índice
INDICE

# Resumen ejecutivo
Se desarrolla el proyecto básico de una lancha de prácticos de 21 m de eslora total, con puerto de asiento en Bahía Blanca y operación también en el Río de la Plata, para 8 prácticos y 3 tripulantes. El armador exige una velocidad de servicio de 21 kn, una autonomía de 300 MN, dos motores diésel con hélices de paso fijo y casco de aluminio naval.

La condición de diseño es la plena carga. La {@clave} reúne las cifras principales; todas provienen de la tabla única de valores canónicos v14 (sección 2.1.1). El Anexo H resume qué cambió respecto de la v13 y por qué.

TABLA#clave|Cifras clave de C0 (valores canónicos v14)
| Magnitud | Valor v14 |
|---|---|
| Desplazamiento a plena carga | Δ = 34,40 t (con el casco de 10,9–14,3 t: 32,56–36,47 t) |
| Calado de diseño | T = 0,976 m (referencia hidrostática 0,98 m; navegacional con hélices 1,28 m) |
| Rosca / porte bruto | 28,61 t (casco de aluminio 12,5 t [NV]; margen del 15 % = 3,73 t) / 5,80 t |
| Centro de gravedad y asiento | LCG = 8,226 m; asiento 8,0 cm por popa (0,24°); KG = 1,798 m |
| Estabilidad inicial | GMt = 2,69 m (2,82 m con asiento) |
| Resistencia a 21 kn | 40,3 kN (Savitsky acotado, incluido el túnel [EST] ⇒ 40,9 kN; serie NTUA: 39,3 kN) |
| Potencia | P_B de servicio 977 kW; MCR requerida 1 118 kW (η_{o} 0,687 de la serie B con túnel, [REF / orden de magnitud] ±1 %); instalada 2 × 551 kW = 1 102 kW (+1,4 % de déficit sobre la requerida; criterio 4.11 cumple) |
| Hélices y ejes | Ø 1,00 m, 5 palas, Ae/A0 0,90, P/D 1,076, 770 rpm, en túnel parcial (d/D 4 %); ejes paralelos a crujía (y = ±1,10 m); ε = 7,33°; ψ = 11,32° |
| Consumo de diseño | 247 L/h (11,77 L/MN) [REF / orden de magnitud] |
| Combustible y autonomía | 4 315 L útiles: 367 MN a 21 kn (306 MN con 20 % de reserva; reserva real 22,3 % sobre los 300 MN) [REF / orden de magnitud] |
| Circulación (plano C0-CI-01) | 85 rutas: 76 cumplen y 9 filas (4 situaciones) se aceptan con justificación; evacuación 125 s (central) y 175 s (pesimista) frente a 180 s [EST] |
| Verificación normativa del arreglo | 142 filas: 130 cumplen y 12 con falta de dato; ninguna no cumple (la cobertura de hélice pasa a ser el cielo del túnel: cumple) |

Los resultados principales son los siguientes:
- La v14 incorpora un **túnel parcial de hélice dentro del casco** (vacío local, d/D 4 %), **ejes paralelos a crujía** (y = ±1,10 m) y el **motor real Volvo Penta D16 MH + reductor ZF 2050 A** (+1,10 t); el casco (offsets) no cambia (Anexo H).
- **Ninguna dimensión ni potencia se toma de una regresión con R² < 0,8** (regla de la alumna, 2.2): surgen del cálculo (pesos por grupos, escantillonado, Savitsky, consumo). La potencia, el consumo y la autonomía de la v14 se rotulan además “referencia / orden de magnitud” (serie B, criterio de Keller y penalidad del túnel [EST]; sin regresiones nuevas).
- El peso del casco de 12,5 t se contrastó con la predicción de Grubišić y Begović (cota inferior de 8,5–9,1 t, sección 2.6.3).
- El casco de la lancha de referencia de la alumna (“casco de Ana”) aportó una sola adopción: el exponente p_c = 1,3 del cierre del pantoque en planta a proa (sección 3.2).
- El arreglo incluye 2 cuchetas, toilette y cocina eléctrica bajo cubierta, en el local E4; la cabina queda solo con las 11 butacas, la consola y los pasillos.
- Los valores se cerraron por debate entre los Agentes 3 (arreglo y formas) y 4 (pesos, potencia, tanques), sin desacuerdo sin resolver (Anexo F); la v14 (túnel, ejes paralelos, motor real) fue autorizada por la alumna y ratificada por ambos agentes (Anexo H).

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

# Introducción, metodología y estado de los resultados
## Alcance
El informe cubre las cuatro partes de la consigna C0: perfil operacional, características principales, formas del casco y arreglo general preliminar, más una prueba de circulación del arreglo (sección 5). Los valores se cierran por debate entre los Agentes 3 y 4 y quedan registrados en los Anexos D y F.

Los buques modelo se eligieron por una matriz multicriterio (BWB Pilot 20 WP, BWB Pilot 22 WP y Hart ORC 181 para el arreglo).

La condición de diseño es la plena carga: Δ = 34,40 t (con el casco de 10,9–14,3 t: 32,56–36,47 t), T = 0,976 m (calado en Lw/2 con asiento; referencia hidrostática 0,98 m; calado navegacional con hélices 1,28 m), con rosca de 28,61 t (casco de aluminio 12,5 t, [NV] hasta el escantillonado de C3; margen del 15 % = 3,73 t) y porte bruto de 5,80 t.

Los demás resultados de diseño son:
- LCG = 8,226 m, asiento 8,0 cm por popa (0,24°), KG = 1,798 m y GMt = 2,69 m (2,82 m con asiento);
- resistencia a 21 kn de 40,3 kN (Savitsky acotado, contrastado con la serie NTUA: 39,3 kN);
- potencia de freno de servicio de 977 kW y MCR requerida de 1 118 kW (η_{o} 0,687 de la serie B con túnel, [REF / orden de magnitud]), contra 2 × 551 kW instalados (1 102 kW; 4.11 cumple); hélices de 1,00 m en túnel parcial, ejes paralelos con ε = 7,33° y ψ = 11,32°;
- consumo de diseño de 247 L/h (11,77 L/MN) y 4 315 L útiles, que dan 367 MN a 21 kn (306 MN con 20 % de reserva; reserva real 22,3 % sobre los 300 MN: cumple por solo +1,9 % sobre los 360 MN exigidos; [REF / orden de magnitud]).

## Regla de regresiones
**Ninguna dimensión ni potencia se toma de una regresión con R² < 0,8** (regla de la alumna, 2.2). Las dimensiones principales, el desplazamiento, la potencia y el combustible surgen del cálculo (pesos por grupos, escantillonado, Savitsky, consumo).

Las regresiones y las fórmulas de rosca por grupo (Grubišić) se muestran solo como “referencia / orden de magnitud”, con su R², n y rango.

El peso del casco de 12,5 t se contrastó con la predicción de Grubišić y Begović (cota inferior de 8,5–9,1 t, sección 2.6.3). El casco de la lancha de referencia de la alumna (“casco de Ana”) aportó una sola adopción, el exponente p_c = 1,3 del cierre del pantoque en planta a proa, que afina la entrada (sección 3.2).

Los valores se cerraron por debate entre los Agentes 3 (arreglo y formas) y 4 (pesos, potencia, tanques) en rondas sucesivas, sin desacuerdo sin resolver (Anexo F).

## Arreglo y pruebas de circulación
El arreglo incluye 2 cuchetas, toilette y cocina eléctrica **bajo cubierta, en el local E4** (la cabina queda solo con las 11 butacas, la consola y los pasillos), parabrisas inclinado 15° con visera y vidrio 12+12 mm, casillaje de 1,4 t y condiciones de mantenimiento de la sala de máquinas (parche de cubierta de 2,20 × 1,30 m con cáncamos de ≥ 2 t).

El arreglo fue corregido tras una auditoría normativa y se sometió a una **prueba de circulación** por cubierta, cabina/casillaje, alojamiento, sala de máquinas, pañoles y techo (sección 5, plano C0-CI-01):
- 85 rutas, 76 cumplen y 9 filas (4 situaciones) se aceptan con justificación;
- evacuación estimada de 125 s (central) y 175 s (pesimista) frente a 180 s [EST];
- la verificación normativa del arreglo tiene 142 filas (130 cumplen y 12 con falta de dato; ninguna no cumple).

Todos los valores del informe provienen de la tabla única de valores canónicos v14 de la sección 2.1.1.

## Nota de metodología sobre las herramientas
La consigna prevé Maxsurf Modeler/Stability para formas y espacios y AutoCAD para el arreglo general. No se dispuso de esos programas, por lo que se los sustituyó por:
- un modelo paramétrico propio en Python (`calculos/agente3/casco.py`), que genera la superficie del casco por cuadernas y calcula las hidrostáticas por integración de áreas seccionales;
- el cierre de trimado y tanques v14 del Agente 3 (`calculos/agente3/c04_cierre_trim.py`, con el casco con túnel de `c0_v14.py`), que intersecta cajas de espacio con las cuadernas del casco.

Los planos se producen en DXF (ezdxf) con exportación a PDF y PNG de alta resolución (220 dpi).

**El paquete del modelo está en `entregables/C0/modelo/`** y contiene:
- el DXF 3D del casco con astilla de proa P1 (`casco/casco_3d.dxf`: 42 secciones de 3 puntos y las capas SECCIONES, TUNEL, CUBIERTA, LINEAS_AGUA, LONGITUDINALES, QUILLA_RODA, PANTOQUE, TRANCANIL, ESPEJO, PERPENDICULARES y FLOTACION_DISENO);
- offsets e hidrostáticas;
- el DXF 3D de tanques y espacios regenerado para los tanques v14 (combustible 2 × 2 305 L geométricos, 4 315 L útiles) (`tanques/tanques_espacios_3d.dxf`) y la tabla de tanques con permeabilidades (`tanques/tanques_maxsurf.csv`);
- el arreglo general en JSON y CSV (con la verificación normativa y la evacuación) y los DXF de los planos, que incluyen el chaflán del pañol E5 y la caja de cadenas;
- los scripts generadores y un `LEEME.md` con los pasos para cargarlo en Maxsurf (*Data > Frame of Reference*: perpendicular de popa en 0,000 m, de proa en 19,500 m y línea base en 0,000 m; *Data > Coefficients*: longitud 19,50 m y calado 0,98 m; recrear los tanques en Maxsurf Stability, ver 3.1).

El DXF contiene curvas, no una superficie. Se entrega además el casco en IGES (`casco/casco_C0_v14.igs`; contenido y verificación en `casco/LEEME_IGES.md`). La corrida final en Maxsurf/AutoCAD queda como tarea de la alumna con esos archivos; los valores aquí informados deben reproducirse allí dentro de las tolerancias usuales.

## Estado de los resultados y convenciones
Los valores marcados [EST] son estimaciones de ingeniería sin fuente verificable en `fuentes/`; los marcados [NV] dependen de un dato no verificado (ficha del fabricante, norma no leída, escantillonado de C3). Ambos se enumeran en la sección 6. Los valores canónicos llevan su banda de incertidumbre y su base (2.1.1).

Las normas HSC Code, SOLAS II-2/13 e ISO 14122-3 se usan solo por analogía donde la Ordenanza 4-17 no fija valores (fuentes F11–F13, extractos verificados).

Convenciones de lectura:
- las tablas y figuras se numeran por capítulo (Tabla 2.1, Figura 3.4) y las ecuaciones de forma correlativa, entre paréntesis;
- los códigos A3-xx y A4-xx de las columnas “Origen” corresponden a decisiones de proyecto resumidas en el Anexo D;
- [n] remite a las Referencias.

# 1. Perfil operacional

## 1.1 Buques adoptados como modelo (consigna 1.a)

### 1.1.1 Selección multicriterio
La cátedra y la alumna aportaron material de varias lanchas de prácticos (`contexto/material_ana/`). Para elegir los modelos se armó una matriz multicriterio sobre 22 lanchas de 15 a 23,4 m (fichas de fabricante F01 y F09, planilla de la alumna [11]; resultados en `calculos/agente3/seleccion_modelos/`).

Se excluyeron las que tienen waterjet o una sola hélice (BWB Pilot 180, Damen Stan Pilot 1905, Couach 2200), porque el armador exige hélice de paso fijo y la Ordenanza pide dos vectores de propulsión (4.7.1). Los nueve criterios y sus pesos son: propulsión con dos hélices de paso fijo (15 %), disponibilidad de datos técnicos (15 %), eslora entre 19 y 23 m (12 %), disponibilidad de arreglo general (12 %), capacidad de 8 + 3 personas (10 %), casco de aluminio (10 %), servicio en mar abierto (10 %), velocidad de servicio de 21 a 25 kn (8 %) y compatibilidad con la Ordenanza 4-17, cubierta corrida sin borda (8 %).

Los puntajes de eslora, personas y velocidad salen de una regla numérica; los de propulsión, material, datos, arreglo y compatibilidad son juicio de proyecto, explicado en la columna de notas de la matriz.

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
La brecha de 7 puntos entre el tercero (82,0) y el cuarto (74,8) es robusta: con pesos iguales el orden de los tres primeros no cambia, y en el 100 % de 5 000 sorteos con pesos variados ±40 % los tres elegidos quedan entre los tres primeros (el cuarto aparece entre los cuatro primeros solo en el 49 % de los sorteos).

Se toman tres modelos y no cuatro porque el cuarto por puntaje (Niche Berkeley, Southerly Genesis) tiene solo datos de la planilla y ningún arreglo general: no aportaría aspectos adoptables (decisión A3-32, [12]).

### 1.1.2 Modelos elegidos y referencias complementarias
**Modelos elegidos.** (M-A) **BWB Pilot 20 WP** y (M-B) **BWB Pilot 22 WP** de Baltic Workboats: aluminio, 2 × Volvo Penta D16MH de 478 kW, dos hélices de paso fijo con reductor ZF; con 20,3 y 22,0 m de eslora encuadran los 21 m del proyecto, por lo que se los usa para relaciones principales, potencia, consumo y autonomía [3].

(M-C) **Hart Marine / Pantocarène ORC 181.P-sr** (18,55 m, 3 + 8 personas): es el único con plano de arreglo general completo y se lo usa para el arreglo, no para material ni eslora (es de GRP y de 18,55 m).

**Referencias complementarias** (se citan para un aspecto puntual, no son modelos): el *ZEYA LP* (lancha argentina de 21 m para el Río de la Plata, 20 personas; la manga de 8,2 m publicada es dudosa y no hay plano ni datos de propulsión), el *Metal Shark Defiant 64* (aluminio 5086, cubierta enrasada 360°, plataforma de embarco, escotillas estancas a la maquinaria) y el *Damen Stan Pilot 2205* (22,7 m, dos hélices; el astillero informa FRP y la planilla aluminio).

**Descartados:** Hart ORC 156 y Cheoy Lee 15 m, por tener eslora total de 15–16 m y eslora en flotación de 13,7–14,9 m, menor que los 16 m que exige el artículo 4.3.3.4 de la Ordenanza para el Río de la Plata y la navegación marítima.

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
Una lancha de prácticos transporta a los prácticos desde el puerto de asiento hasta el buque que ingresa o egresa, los embarca por escala o por la cubierta, y los recoge a la salida. Los prácticos son unos 500 en el país, 350 de ellos en la Hidrovía, y embarcan normalmente desde una lancha [4]. El ciclo de los modelos es: puerto, tránsito a la estación de embarque a alta velocidad, maniobra de acercamiento y puesta de proa al costado del buque a 6–8 kn (20–30 min [EST]), transferencia, regreso.

Los BWB Pilot (aluminio, dos hélices de paso fijo, > 400 MN de autonomía en el 20 WP) están pensados para ese ciclo con tránsito a 22–25 kn; el ORC 181 resuelve la transferencia con una cubierta de proa libre y sin borda protegida por una defensa perimetral de goma y una cabina elevada con visibilidad a ambas áreas de embarco; el Defiant 64 usa una cubierta enrasada 360° con plataforma de embarco.

### 1.2.2 Adecuación al ámbito local: Bahía Blanca y Río de la Plata
**Decisión de la alumna:** puerto de asiento en Bahía Blanca (candidato natural: Puerto Rosales, usado principalmente por lanchas de prácticos [4]; Ingeniero White es la alternativa [EST, a confirmar]) y operación también en el Río de la Plata. El Agregado 2 de la Ordenanza 4-17 [1] exige para ambas zonas una eslora de 21 m y una velocidad mínima de 14 kn, por lo que la eslora total de 21 m cumple sin recurrir al procedimiento de excepción del art. 4.3.3 (que exigiría demostrar con programas de comportamiento en olas una aceleración vertical RMS ≤ 0,275 g y un rolido RMS ≤ 6°).

La eslora y la velocidad del Agregado 2 se completan con los requisitos del art. 4.3.3.4 (Lw ≥ 16 m). La eslora de 21 m coincide con el ZEYA LP, único antecedente argentino de ese tamaño para el Río de la Plata [3].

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
| Ciclo en Bahía Blanca (estación a 50 MN, ida y vuelta 100 MN) | 6,3 h; ≈ 1 179 L por ciclo (11,8 L/MN medio con maniobras) | cálculo propio | Tabla 5 |

El estado de mar de la boya del Río de la Plata exterior (Hs ≤ 1,4 m en el 80 % del tiempo, Hs > 3 m en menos del 1 %, máximo 4,89 m) es consistente con el criterio normativo de Hs 4 m (Beaufort 6), que se adopta para el comportamiento marinero. La alumna aportó además la carta H-5099 con isolíneas de Hs rotuladas (F62; lectura visual de una imagen sin leyenda: **referencia / orden de magnitud, no dato de diseño** [NV]): lee Hs ≈ 1,0–1,25 m en la rada y zona costera de Bahía Blanca, ≈ 1,0–1,5 m en el Río de la Plata exterior, 1,5–2,0 m en la plataforma y hasta 2,75 m en el borde de plataforma; para el Río de la Plata interno la carta no da dato. Es coherente con la boya (misma magnitud, sugiere un valor medio y no un extremo) y sustenta que el Hs 4 m normativo es una condición extrema; no se informan período, percentil ni fuente de la carta (Anexo H). No hay estadística de olas ni de corrientes de Bahía Blanca en las fuentes disponibles; se la declara pendiente (sección 6).

El canal principal de Bahía Blanca tiene fondos someros y corrientes de marea, por lo que el calado reducido (0,97 m de casco y 1,28 m con hélices) es una ventaja frente a los 1,4 m del BWB 20 WP.

**Perfil de misión por zona.** El perfil se resume en ciclos de misión ({@ciclos}), calculados con el consumo de diseño de 247 L/h (11,77 L/MN) a 21 kn y 4 315 L útiles. En Bahía Blanca, con la estación de embarque a 50 MN [EST] del puerto de asiento, el ciclo de 100 MN dura 6,3 h y consume ≈ 1 179 L (27 % del combustible útil): 71 % del tiempo a 21 kn, 9 % a 10 kn en canal, 8 % en maniobras de embarco y 12 % en esperas y atraque.

Con la estación a 20–35 MN [EST] el porcentaje a 21 kn baja a 47–62 %. En el Río de la Plata, el ciclo Buenos Aires–Recalada (130 MN según la ruta de control, Km 239,1)–Buenos Aires es de 260 MN, 15,5 h y ≈ 2 976 L (69 % del combustible útil), con el 71 % del tiempo a 21 kn.
TABLA#ciclos|Ciclos de misión (duración, consumo y porcentaje del tiempo; consumos con 247 L/h a 21 kn; regímenes bajos [EST]: canal 10 kn 80 L/h, maniobra ≈ 5 kn 35 L/h, espera 15 L/h, atraque 8 L/h)
| Ciclo | Distancia | Tiempo | Consumo | % del tiempo: 21 kn / 10 kn (canal) / 5 kn (maniobra) / espera y atraque | Estado |
|---|---|---|---|---|---|
| Bahía Blanca, estación a 50 MN (caso base) | 100 MN | 6,3 h | 1 179 L (27 % del útil) | 71 / 9 / 8 / 12 | distancia [EST] |
| Bahía Blanca, estación a 35 MN | 70 MN | 4,9 h | 826 L | 62 / 12 / 10 / 15 | [EST] |
| Bahía Blanca, estación a 20 MN | 40 MN | 3,5 h | 473 L | 47 / 17 / 14 / 21 | [EST] |
| Río de la Plata, Buenos Aires–Recalada–Buenos Aires | 260 MN | 15,5 h | 2 976 L (69 % del útil) | 71 / 19 / 3 / 6 | 130 MN V; canal 15 MN a 10 kn [EST] |
| Río de la Plata, lanzadera local en Recalada (buques a 10 MN) | 20 MN | 2,0 h | 260 L | 49 / 0 / 26 / 26 | [EST] |
FIG|entregables/C0/informe/figuras/v14_perfil.png|15.5|Perfil operacional: ciclos de misión por zona, distribución del tiempo y consumo (v14; entregables/C0/scripts/figuras_c0.py).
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
| Olas de Bahía Blanca y del Río de la Plata (carta H-5099 de la alumna, F62) | Hs ≈ 1,0–1,25 m (rada y costa de Bahía Blanca); ≈ 1,0–1,5 m (Río de la Plata exterior); sin dato en el interno | referencia / orden de magnitud: lectura visual de imagen, sin leyenda, período ni percentil [NV] |
| Corrientes de Bahía Blanca | no disponible | limitación (efecto acotado: el criterio Hs 4 m y el margen de servicio del 15 % ya cubren el caso) |
| Límite de operación de embarco | suspender con Hs > 2,5–3 m; con Hs 2–3 m bajar a 14–16 kn (mínimo del Agregado 2: 14 kn) | [EST]; el margen de servicio del 15 % cubre mar de hasta Hs ≈ 2 m a 21 kn |
Los números de embarques por día y los turnos son estimaciones que dimensionan el reabastecimiento, no el casco. De Bahía Blanca no hay estadística de olas (solo la lectura de la carta H-5099, referencia / orden de magnitud) ni de corrientes en las fuentes: se declara como limitación.

**Autonomía y traslado entre zonas.** El servicio normal en Bahía Blanca (100 MN por ciclo) permite 2,5 a 3 ciclos con los 300 MN pedidos y unos 3,5 con el combustible útil de 4 315 L (367 MN a 21 kn).

El traslado entre Bahía Blanca y la Recalada no es un tramo único: el círculo máximo de 352 MN cruza tierra y la derrota costera por Quequén y Mar del Plata mide ≈ 398 MN (≈ 420 MN con resguardo) [EST]; a 21 kn son ≈ 19 h y ≈ 4 684 L (109 % del combustible útil; ≈ 4 943 L, 115 %, con resguardo; la autonomía total es de 367 MN), de modo que **no es posible sin reabastecer** en Quequén (152 MN) o Mar del Plata (217 MN) [REF / orden de magnitud].

A 15,5 kn la autonomía total sube a 418 MN (349 MN con 20 % de reserva; 10,31 L/MN; valor orientativo ±20–30 %, A4-39, cadena η_{o} 0,58 de C0: solo orden de magnitud): un tramo de 350 MN en una sola navegación consume ≈ 95 % del combustible útil a 21 kn (reserva ≈ 5 %) y ≈ 84 % a 15,5 kn (reserva ≈ 16 %) (cálculo propio), así que sigue requiriendo escala.

Se declara el traslado **operación especial de baja frecuencia** (hipótesis [EST]: ≤ 1–2 por año, a confirmar con la alumna) y no dimensiona el tanque: la regla de diseño es 300 MN a 21 kn + 20 % de reserva (4 237 L necesarios; 4 315 L útiles dan una reserva real del 22,3 %). Limitaciones declaradas: faltan en `fuentes/` la distancia del SHN a Recalada, las profundidades y la velocidad máxima del canal de Bahía Blanca, la ubicación de la estación de prácticos y las mareas; se solicitaron al Agente 2 y mientras tanto los valores marcados [EST] son hipótesis de trabajo.

**Prácticas locales de embarco.** La escala de práctico del buque se coloca entre el primer tercio y la mitad de su eslora (referencia del Decreto 405/2007 de Uruguay, usable como práctica regional [4]); los propulsores del buque no se mueven hasta que la lancha queda libre. De ahí la necesidad de una proa reforzada con defensa perimetral, cubierta de embarco continua y visibilidad total de la zona de embarco desde la timonera (art. 4.6.1).

## 1.3 Parámetros operacionales y especificación técnica ampliada (consigna 1.c)

TABLA|Especificación técnica ampliada: requisitos de cátedra/armador y adicionales adoptados del análisis operacional
| Aspecto | Requisito o valor adoptado | Origen |
|---|---|---|
| Dotación y capacidad | 8 prácticos + 3 tripulantes = 11 personas sentadas, 75 kg/persona + 20 kg (prácticos) o 10 kg (tripulantes) de equipaje | Armador; [7] (75 kg); A4-01 |
| Velocidad de servicio | 21 kn con carga completa, mar calmo y 90 % de la potencia máxima continua (4.11) | Armador; [1] |
| Autonomía | 300 MN a 21 kn + 20 % de reserva de combustible; combustible no tomado de la planilla de la alumna | Armador; decisión de la alumna; A3-24; A4-35 |
| Propulsión | 2 motores diésel Volvo Penta D16 MH (551 kW a 1 900 rpm, rating [NV]) (≥ 2 vectores, 4.7.1), 2 reductores ZF 2050 A (i 2,467, ángulo entrada–salida 10°), 2 líneas de ejes paralelas a crujía (ε = 7,33°), 2 hélices de paso fijo (5 palas, Ø 1,00 m, Ae/A0 0,90, 770 rpm, en túnel parcial d/D 4 %), 2 timones telecomandados (4.10) | Armador; [1]; A4-30/32/37, A3-85, A4-69; A3-187…192, A4-174…176 (v14) |
| Eslora y zona | LOA = 21,00 m (Agregado 2); Bahía Blanca + Río de la Plata; navegación costera/marítima; Beaufort 6 / Hs 4 m | [1]; decisión de la alumna |
| Material | Aluminio naval (5083-H116/H321 chapa, 6082-T6 perfiles) [EST: aleaciones por práctica de astilleros]; no madera (4.1.2) | A4-02, A3-12 |
| Casco | Monocasco semiplaneante de pantoques duros en V, deadrise 16° espejo, 20° media nave, 52° a 0,95 Lw y 62° en la roda (astilla de proa P1), quilla elevada (rocker) a popa, sin spray rails (A3-79; nota para C2) | A3-17, A3-35 |
| Cubierta | Cubierta de embarco corrida de proa a popa, sin borda (regala 100 mm ≤ 150 mm), pasillos ≥ 700 mm, barandas ≥ 900 mm, tapas enrasadas estancas | [1] 4.4 |
| Acomodación | Cabina cerrada y ventilada con 11 butacas de 450 × 620 mm; altura libre ≥ 1,98 m; ≥ 2 salidas (proa y popa); inodoro y lavamanos (viaje redondo > 1 h; toilette bajo cubierta en E4, de uso eventual: A3-104); puesto de reunión ≥ 0,35 m²/persona | [1] 4.6 |
| Habitabilidad (decisión de la alumna) | 2 cuchetas de 2,00 × 0,75 m, toilette con inodoro marino y lavamanos y cocina con anafe de inducción eléctrico (sin gas) y heladera de 60 L, todo bajo cubierta en el local E4 (A3-104) | A3-36/37/38; A4-26/29 |
| Seguridad | Balsa inflable para el 100 % de las personas con zafa hidrostática, chalecos SOLAS 100 %, 4 aros, dispositivo de recuperación de hombre al agua | [1] Agregado 3 |
| Pintura y señales | Casco amarillo RAL 1003; superestructura blanca RAL 9010; cubierta de señales naranja RAL 2005; letra “P” en amuras; “PRACTICAJE” en cabina | [1] 4.2 |
| Condiciones de carga | (1) plena carga (consumibles y residuos 100 %), (2) salida (consumibles 100 %, residuos 0), (3) llegada (10 % consumibles), (4) media carga (50 %) para el francobordo, (5) rosca | A3-03 |
| Clasificación | Ordenanza 4-17 y OM 3/79 (aplicabilidad a confirmar); referencia BV/ABS HSC (como el ORC 181) | [1]; [8] |

## 1.4 Aspectos de los modelos adoptados y motivos (consigna 1.d)

TABLA|Aspectos adoptados de los modelos y de las referencias
| Aspecto | Modelo | Motivo |
|---|---|---|
| Relaciones principales: LOA/B = 3,38 (20 WP) y 3,44 (22 WP); adoptado 3,50; B interpolada a 21 m = 6,16 m (adoptado 6,00 m, cálculo de 2.4) | BWB 20 WP y 22 WP | Únicos modelos de aluminio con dos hélices de paso fijo que encuadran los 21 m |
| Material aluminio y dos hélices de paso fijo con reductor angular ZF | BWB 20 WP y 22 WP | Coincide con el requisito del armador y con la práctica de las lanchas de 20–22 m (el BWB usa ZF 665V; el proyecto adopta el ZF 2050 A por el motor D16 MH, A4-172) |
| Potencia y calado como control: 956 kW instalados (adoptado 2 × 551 = 1 102 kW; MCR requerida 1 118 kW); calado máximo 1,4–1,6 m (calado navegacional con hélices 1,28 m) | BWB 20 WP y 22 WP | Verificación de orden de magnitud |
| Autonomía y consumo de referencia: 150 L/h a 22 kn = 6,8 L/MN, > 400 MN con 3 000 L | BWB 20 WP | Contraste de consumo (ver 2.9): el valor adoptado, 11,77 L/MN, es de servicio con margen |
| Arreglo: cabina única de 11 butacas (3 + 8), motores en sala central, auxiliares y gobierno a popa, tanques de aguas bajo piso, cubierta de proa sin borda con defensa perimetral, dos salidas | Hart ORC 181 | Misma dotación que el armador; única fuente de arreglo general completo |
| Cubierta enrasada sin obstáculos, circulación por pasillos laterales, escotillas estancas de maquinaria | Defiant 64 (ref.) | Respalda 4.4 de la Ordenanza y la extracción de motores por escotillas de cubierta |
| Eslora de 21 m y dos hélices de paso fijo en uso en la región | ZEYA LP, Damen 2205 (ref.) | Contexto local y de tamaño |
| No se adopta: eslora ≤ 16 m | ORC 156, Cheoy Lee 15 m | Lw < 16 m (4.3.3.4); borda alta en el Cheoy Lee (contradice 4.4) |
| No se adopta: waterjets o una sola hélice | Damen 1905, Couach 2200, BWB 180 | Requisito de hélice de paso fijo y dos vectores (4.7.1) |
| No se adopta: reductor directo; el túnel total o profundo (en v14 se adopta un túnel parcial, d/D 4 %) | – | Ver 2.8.3 |

Las dimensiones principales no se escalan de un modelo ni se toman de una regresión (las de la muestra tienen R² < 0,8 y quedan como referencia de orden de magnitud, 2.2): se obtienen del cálculo (cierre por pesos, escantillonado y resistencia de la sección 2) y se contrastan con la interpolación de los BWB 20 y 22 WP (B = 6,16 m contra 6,00 m adoptado) y con el ORC 181 (escalado isométricamente a 21 m daría B = 6,95 m y T = 1,75 m, valores que no se adoptan).

El arreglo general sigue la disposición del ORC 181; la ubicación de la cabina (x = 7,5–13,0 m) y las áreas de embarco son propias, para cumplir la cubierta corrida sin borda de la Ordenanza. La extracción de motores por escotillas de cubierta se respalda en el Defiant 64.

Las diferencias respecto de los BWB son:
- potencia por motor de 551 kW contra 478 kW (porque el proyecto desplaza ≈ 34,4 t y exige 21 kn al 90 % de la potencia con un margen de servicio del 15 %);
- calado de casco de 0,97 m (1,28 m con hélices) contra 1,4–1,6 m;
- habitabilidad ampliada (cuchetas, toilette, cocina bajo cubierta) por decisión de la alumna.


# 2. Características principales

## 2.1 Método
Las características principales se obtienen por cálculo y no por regresión (regla de la alumna: ninguna regresión con R² < 0,8 se usa como dato; 2.2).

El método tiene tres pasos:
- (a) el criterio de régimen de Radojčić et al. [5] y el cálculo de resistencia de Savitsky [5] con la geometría real del casco, contrastado con la serie sistemática NTUA de doble pantoque [14] y con Mercier–Savitsky [7] como cota;
- (b) un cierre ascendente por pesos por grupos (rosca más porte bruto) que fija el desplazamiento y los centros;
- (c) la forma del casco modelada (sección 3), que cierra el calado para ese desplazamiento.
Las dimensiones principales son las de la Opción B (LOA 21 m): LOA surge de la Ordenanza, B y D son decisiones de diseño con fundamento físico (2.2), y Lw sale de la geometría del casco. Los valores fueron debatidos y ratificados por los Agentes 3 y 4 en siete rondas (Anexo F) y, para la v14, en las rondas A3-192…208 / A4-174…188 (Anexo H). Los supuestos de diseño que no tienen fuente (rendimiento propulsivo, margen de servicio, peso del casco de aluminio) se rotulan [EST] y se acompañan de su banda de incertidumbre.

### 2.1.1 Condición de diseño y valores canónicos
Se adopta como **condición de diseño la plena carga**: 11 personas, consumibles al 100 % y residuos (aguas negras, grises, aceite sucio y sentinas) al 100 %. Es la “condición de máxima carga” de la Ordenanza 4.3.1.1 y la que se usa para las verificaciones normativas, para el método de Savitsky y para la potencia.

La condición de **salida** (consumibles al 100 % y residuos en cero) se usa para GMt, trimado y planos. El casco a T = 0,980 m (Anexo B) es solo una hidrostática de referencia sin asiento, no una condición de carga. **El calado de diseño T es el calado en Lw/2 con asiento** (media de los calados en las perpendiculares, A4-33); el **calado de referencia hidrostático** es el de quilla paralela (T0 ≈ 0,984 m para Δ = 34,40 t con el casco con túnel, por TPC 0,764 t/cm desde los 34,11 t de la tabla del Anexo B; con el casco sin túnel serían 34,55 t a 0,98 m), y el **calado navegacional** es el de la punta inferior de la hélice.

Los 10 mm entre T0 y T (0,984 y 0,976 m) no son de pesos: el LCF (7,85 m) está a popa de Lw/2 y con asiento por popa T(Lw/2) < T0 (A3-88; definición, no discrepancia entre A3 y A4, A4-97). Cada valor del informe proviene de la tabla siguiente (versión 14 y final; reemplaza a todas las anteriores, v1–v13; las cifras de v13 solo aparecen en el Anexo H, rotuladas como históricas).
TABLA|Valores canónicos C0 v14 (FINAL; tabla única; equipo/registro_cambios_v14.md y equipo/decisiones_agente4.md, A4-178/179/181; ratificada por el Agente 3, A3-192/193; calculos/agente4/cierre_v14/salida/ y calculos/agente3/salida_c04/valores_finales_C0.md). Incluye la banda de incertidumbre
| ID | Variable | Valor v14 (diseño) | Banda y base |
|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada (10 %) | **34,40 / 33,98 / 30,73 t** (∇ plena carga = 33,56 m³, ρ = 1,025) | casco 10,9–14,3 t: 32,56–36,47 t (por diferencia, con el margen de 15 %); motor 1,0–1,24 t y túnel 0,11–0,21 t (A4-177): 34,23–34,62 t; casillaje 1,0–1,7 t: 33,94–34,75 t. Las bandas extremas de rosca +10 % / +13,2 % y casco de 14,33 t de la v13 (35,49 / 36,32 / 37,81 t sobre 32,91 t) no se recorrieron en v14 (orden de magnitud: +1,5 t). Cierre por pesos [EST P y omisiones] |
| C0-02 | Rosca (margen 15 %) / porte bruto | **28,61 t** (sin margen 24,88 t + margen 3,73 t) / **5,80 t** (salida 5,37 t) | rosca 24,70 (casco 9,1 t) – 30,68 t (casco 14,3 t), por diferencia |
| C0-03 | Calado de diseño T (Lw/2, con asiento); Tpp / Tpr | **0,976 m**; 1,014 / 0,934 m (referencia hidrostática 0,98 m sin asiento, con túnel; a asiento 0: 0,984 m) | 0,950–1,001 m según el casco (TPC 0,764 t/cm) |
| C0-04 | Asiento (plena / salida / llegada) | **+8,0 cm (0,24°) / +8,6 cm (0,25°) por popa; 7,3 cm (0,21°) por proa en llegada** | criterio ≤ 0,5° (17 cm; A4-57); sin los corrimientos de fondeo (x 18,2) y seguridad (x 16,0): +11,5 cm (A4-177); con seguridad a x 17,0 (propuesta de A4, no adoptada, A3-193) +9,6 cm |
| C0-05 | LCG (plena) / LCG − LCB | **8,226 m = 0,422 Lw** / −1,05 % Lw (salida 8,215 m, −1,14 %; llegada 8,697 m, +1,03 %) | LCG 8,07 (casco 9,1 t) – 8,22 m (14,3 t), estimación por momentos |
| C0-06 | KG plena / salida / llegada | **1,798 / 1,813 / 1,854 m** (KG/D = 0,72) | 1,731–1,795 m (casillaje 1,0–1,7 t); 1,744–1,822 m (casco 14,3–9,1 t), por momentos |
| C0-07 | GMt sólido sin asiento (plena / salida / llegada); con asiento | **2,69 / 2,66 / 2,57 m**; 2,82 / 2,81 / **2,44 m** (KMt 4,488 m sin asiento y 4,622 m con asiento en plena carga, con el vacío del túnel) | mínimo operativo (C7) 2,43 m; cota sin crédito del túnel/asiento −0,11 m: C5 2,33 m ≫ 0,15 m; para C1 el menor es 2,43 m |
| C0-08 | Resistencia a 21 kn / PE / τ | **R 40,3 kN / PE 436 kW / τ = 3,99°** (Savitsky acotado; R = 1,12 × R_casco 34,75 kN + aire 1,41 kN; sin crédito por la entrada p_c 1,3); con el túnel (+0,53 kN [EST]): R 40,9 kN / PE 442 kW | túnel 0 … +1,0 kN; Δ 34,2–34,6 t: 40,1–40,6 kN; Mercier–Savitsky y NTUA como cota (referencia / orden de magnitud) [REF] |
| C0-09 | MCR **requerida** (cadena de C2: η_o serie B 0,687, margen de servicio 15 %, 90 % de MCR) | **1 118 kW** (+1,4 % sobre 1 102; ±1 % de R por el túnel [EST]; referencia / orden de magnitud; P_B calma 815 kW, de servicio 977 kW) | 1 103 (túnel sin costo) – 1 130 kW (cota sin crédito de eje); margen fijo de pesos 1 112; Ae/A0 0,85: 1 108 kW [REF] |
| C0-10 | Potencia **instalada** | **2 × 551 kW = 1 102 kW** [rating NV] (Volvo Penta D16 MH, rating 2 a 1 900 rpm); déficit de +1,4 % frente a la requerida; margen de servicio disponible 13,4 % (< 15 % de criterio interno; la regla 4.11 sí cumple) | C2 decide si se sube a un rating mayor o se aplica alguna palanca de A4-176 (Ae/A0 0,85, margen fijo de pesos, casco real de A4-168, α 15°) |
| C0-11 | V al 90 % de 1 102 kW (4.11) | **23,9 kn en calma / 21,8 kn con +15 % de servicio**; P_B(21 kn) = 74,0 % de 551 kW por motor | Vmax 21,9 kn (envolvente del D16 [EST]); n de hélice a 21 kn 747 rpm = 96,9 % de 1 900 [REF] |
| C0-12 | Consumo a 21 kn: diseño | **11,77 L/MN = 247 L/h** (±30 %, referencia / orden de magnitud; P_B serv. 977 kW = 88,7 % de 1 102 kW; sfoc 0,215 kg/kWh) | 11,61–11,90 L/MN (túnel sin costo / cota sin crédito) [REF] |
| C0-13 | Combustible útil / autonomía a 21 kn | **4 315 L (sin cambio) / 367 MN (306 MN con reserva del 20 %); reserva real 22,3 %** (necesarios 4 237 L = 300 MN × 11,77 L/MN × 1,2); cumple por solo +1,9 % sobre los 360 MN exigidos | 372 / 310 MN (túnel sin costo) – 363 / 302 MN (cota sin crédito): el margen se agota en la cota superior [REF / orden de magnitud] |
| C0-14 | Casillaje / habilitación / electricidad / parabrisas 12+12 | **casillaje 1,4 t en (x 10,0; z 4,5) con vidrios laterales** (sin cambio); habilitación, electricidad y parabrisas sin cambio (0,581 t + 0,100 t + 0,30 t, más 15 ajustes de circulación +0,077 t y cocina/toilette/cuchetas bajo cubierta +0,078 t, sin margen) | casillaje 1,0–1,7 t [NV: espesores, ISO 12215-5/-8 ausente de `fuentes/`] |
| C0-15 | Tanques de agua y combustible; fondeo y seguridad | TAD x 10,3–11,1 m (197 L útiles), TAN x 11,2–12,0 m (118 L), TAG x 11,2–12,0 m (98,5 L), **sin recorte con p_c 1,3**; combustible x 2,5–5,15 m sin cambio (libre del túnel: x ≤ 3,0 m, y 0,56–1,64 m); **fondeo/defensas 0,4 t móviles en su centro físico x 18,2 m** (v14; grupo de 0,65 t); **equipos de seguridad a x 16,0 m** (A3-193; con el cierre C4 v3.1 los equipos reales suman +1 042 kg netos, absorbidos por el margen) | pañol E5 2,64 m³ (−1 %) con la esquina exterior cortada desde x 16,35 |
| C0-16 | Escora estática | **+0,13° a estribor en plena carga; peor combinación +0,28°** (≤ 1° [EST A4]); combustible 100/10 %: +2,68° ⇒ consumo alternado obligatorio | – |
| C0-17 | Eje: ε (3D) / ε dinámico = ψ | **7,33° / 11,32°** (ejes paralelos a crujía: sin divergencia en planta; ψ = ε + τ = 7,33° + 3,99°; límite de 15° de Gerr, NV F19; margen 3,68°; límite del reductor ZF 2050 A: 10° entrada–salida [NV]) | ε 7,25° con d/D 3 % (A4-175) |
| C0-18 | Eléctrico (sin cambio) | media 1,9 kW navegando; cocina 2,4 kW de pico; 2 alternadores 24 V de 100 A; inversor 3 kVA; banco 24 V 200 Ah; sin grupo electrógeno | A4-29 [EST] |
| C0-19 | Hélice y túnel parcial | D 1,00 m, 5 palas, Ae/A0 0,90, P/D 1,076, 770 rpm (i 2,467), η_o 0,687 [REF]; centro (x 1,30; **y ±1,10**; z 0,2299); túnel d/D 4 % (D_t 1,08 m), p 15 %, α 12°, largo 2,99 m, rampa 1,14 m, cielo z 0,770, vacío 0,429 m³ (2 túneles); **huelgo punta–techo 0,042 m** (nominal 0,040 m ± 0,010); cielo 0,246 m bajo la flotación de C1 y **0,124 m bajo la de C7** (≥ 0,05 m: cumple); calado navegacional 1,282 m; caja del motor con base z 0,70 m y brida elevada 0,03 m (z 0,8988 m); descenso del reductor 0,38 m [NV]; Keller (K 0,2): Ae/A0 ≥ 0,872 [REF; sin margen si T +5 %] | A3-59, A3-88, A3-187…192; A4-175/176 |
| C0-20 | Hueco sobre el tanque de combustible / cofferdam a BH2 | 0,52 m / 0,35 m [EST, sin dato normativo] | A4-53 |
| C0-21 | Parabrisas, vidrio, spray rails | inclinado 15° con tope a proa y visera de 0,31 m; vidrio laminado 12+12 mm; **sin spray rails** (nota para C2 en 3.5) | A3-63, A3-78, A3-79 |
| C0-22 | Motor y reductor reales (v14) | **2 × Volvo Penta D16 MH (551 kW a 1 900 rpm, rating 2 [NV]) + 2 × reductor ZF 2050 A (i 2,467; ángulo entrada–salida 10°): 4,058 t (+1,10 t sobre la clase DI13 + ZF 665 de la v13; banda 3,95–4,20 t, pesos secos [NV])** en x 7,75 m, z 1,329 m; motores y = ±1,10 m, ejes paralelos; motor 2,67° proa abajo; caja elevada +0,03 m | masas de ficha F49/F50 (secas) [NV]; izado ≤ 2,5 t: 2,07–2,42 t con fluidos (A4-164) | 
Los valores de resistencia de este informe se recalculan con los mismos modelos de A4 (`entregables/C0/scripts/calc_c0_v14.py`) y reproducen la tabla v14 (R 40,33 kN, PE 436 kW); las cifras de potencia, consumo y autonomía provienen de la cadena de C2 (A4-175/176) y se rotulan [REF / orden de magnitud]. El Agente 7 verificó la v14 (V14-01…32 en `equipo/verificaciones_agente7.md`: Δ, LCG, KG, GMt, R, MCR, consumo y autonomía dentro de ±1 %; el asiento de A3 y el de A4 difieren en pocos milímetros por la discretización, ambos ≪ 0,5°).

**Puntos no cerrados de v14** [NV]:
- (1) espesores del casillaje y peso del casco 12,5 t hasta ISO 12215-5/-8/12216 en C3;
- (2) desglose [EST] de los 0,4 t de fondeo/defensas (centro físico ≈ x 18,2, adoptado en v14; si las defensas no se corren el asiento sería de 11–12 cm, a 0,33°, siempre ≤ 0,5°);
- (3) rating de 551 kW del D16 MH, masas secas del conjunto motor + ZF 2050 A, límite de inclinación del motor y rendimiento η_{o} 0,687 de la serie B con túnel (diagrama de hélice y ensayo/CFD en C2);
- (4) en llegada LCG − LCB = +1,03 % Lw (< 1 %: cumple el objetivo blando [EST]; asiento 0,21° por proa ≤ 0,5°), pero en plena carga y salida es −1,05 / −1,14 % Lw (> 1 % en valor absoluto; asiento 0,24° / 0,25° ≤ 0,5°): excepción documentada para el Agente 6;
- (5) criterio de escora ≤ 1° [EST A4];
- (6) la V profunda de proa queda como propuesta separada sin crédito (3.2);
- (7) masas [EST] de los ajustes A3-98/104 (≈ 0,3 % de Δ);
- (8) T con asiento (A4) y T0 sin asiento (A3) son definiciones distintas, no una discrepancia;
- (9) la cota de Grubišić de 8,5–9,1 t es solo cota inferior [NV] (2.6.3);
- (10) margen de autonomía de solo +1,9 % sobre los 360 MN exigidos (se agota con la cota sin crédito de eje, 363 / 302 MN), MCR requerida 1 118 kW contra 1 102 kW instalados (margen de servicio 13,4 % < 15 %) y holgura de Keller nula si el calado sube 5 %: temas de C2 [REF];
- (11) huelgo punta–techo del túnel de 0,042 m (tolerancia constructiva ±0,010 m = 20–33 %) y ensayo o CFD del túnel (±1 % de R es incertidumbre del modelo de A4).

## 2.2 Origen de las dimensiones principales y regresiones de referencia
**Las dimensiones principales no se obtienen de regresiones.** LOA = 21,00 m viene del Agregado 2 de la Ordenanza 4-17; Lw = 19,50 m se fija con Lw/LOA = 0,93 (muestra de lanchas de 14–23,5 m, R² = 0,93, n = 12, pequeña y solo de respaldo) y con la geometría del casco modelado (casco.py mide Lw en la flotación).

La manga B = 6,00 m (b = 5,45 m) es una **decisión de diseño** con tres fundamentos independientes:
- (i) la Ordenanza 4.3.1.3 exige 3 < Lw/b < 5, que acota b entre 3,9 y 6,5 m (con b = 5,45 m, Lw/b = 3,58; con bwl = 5,27 m, Lw/bwl = 3,70);
- (ii) el arreglo físico: cabina con 11 butacas de 450 mm y pasillo central de 0,70 m (ancho interior mínimo de cabina más pasillos de embarco ≥ 0,70 m: B mínimo ≈ 4,60 m, de modo que la cabina cabe con holgura y no gobierna B; A3-86), motores a y = ±1,10 m, tanques hasta |y| = 3,20 m y escaleras;
- (iii) la estabilidad, con GMt = 2,69 m (KMt 4,488 m − KG 1,798 m) y el régimen de Fn y Cv a 21 kn.
Como contraste (referencia, n pequeño) el BWB 20 WP tiene BOA 6,0 m y los modelos de la muestra, 5,50–6,14 m. El **calado** (T = 0,976 m en Lw/2 y 0,98 m en la referencia hidrostática) resulta del cierre de desplazamiento Δ = 34,40 t con el casco modelado; la hélice de Ø 1,00 m en su túnel parcial y el huelgo punta–casco o punta–techo (Gerr [F19], Blount [F17]) fijan el calado navegacional de 1,28 m, compatible con el canal de ≤ 1,5 m [EST].

El **puntal** D = 2,45 m sale del francobordo de 4.3.1.2 (1 692 mm exigidos, 2 105 mm obtenidos en la perpendicular de proa a media carga v14; A7 reproduce el valor con su definición de la línea de flotación) y de las alturas libres de alojamiento (1,98 m netos), sala de máquinas y cabina (piso z = 2,95 m con 2,00 m libres), con un arrufo de 0,6 m. El **desplazamiento** sale del cierre ascendente por pesos (2.6 y 2.7), con el peso del casco de aluminio estimado por escantillonado preliminar (2.6, banda 10,9–14,3 t).

La **potencia** (Savitsky y cadena de hélice serie B, 2 × 551 kW) y el **combustible** (4 315 L, sfoc de fichas de fabricante) se calculan, no se estiman por regresión (2.8 y 2.9). La astilla de pantoque (16° en el espejo, 20° en la sección media) es una decisión de diseño con sensibilidad declarada: ±2° cambian la resistencia y la MCR ±3 %, T ±0,04 m y GMt −0,31/+0,11 m (A3-86, A4-68); no gobierna.

Las regresiones de la muestra se conservan **solo como referencia / orden de magnitud**, para ubicar el rango de las lanchas existentes. Muestra: 34 lanchas de la planilla de la alumna y 12 filas adicionales de fichas de fabricante [3], con 14 m ≤ LOA ≤ 23,5 m. Se excluyeron Kitset (12 m, waterjet), Rubani 1, Pilot 19 m y HD 200 F (acero, desplazamiento), NASAI P14 (T y D incoherentes), Safehaven 42 (13,2 m), BWB Pilot 160 (hielo, 58 t), calados nulos o incoherentes, T < 0,9 m (waterjets) en la regresión de T, y BWB 180 (un motor) en la de potencia.

**Los datos de combustible y autonomía de la planilla de la alumna no se usan** (decisión de la alumna): las regresiones de combustible usan solo fichas de fabricante.

TABLA|Regresiones de la muestra (LOA en m): REFERENCIA / ORDEN DE MAGNITUD, no son dato de diseño. Solo Lw–LOA supera R² = 0,8. Fuente: calculos/agente3/c0_regresiones.json
| Relación | Ecuación | R² | n | σ | Rango (LOA) | Valor en 21 m (referencia) | Valor adoptado y base real |
|---|---|---|---|---|---|---|---|
| B–LOA | B = 0,2425·LOA + 1,021 | 0,54 | 45 | 0,50 m | 14–23,5 m | 6,11 m | 6,00 m: decisión de diseño (Lw/b, arreglo, estabilidad) |
| T–LOA | T = 0,0501·LOA + 0,523 | 0,26 | 33 | 0,21 m | 14–23,5 m | 1,57 m | 0,976 m (1,28 m navegacional): cierre por pesos y forma del casco |
| D–LOA | D = 0,0589·LOA + 1,203 | 0,28 | 12 | 0,20 m | 15–23,5 m | 2,44 m | 2,45 m: francobordo 4.3.1.2 y alturas libres |
| Lw–LOA | Lw = 1,1095·LOA − 3,488 | 0,93 | 12 | 0,72 m | 14–23,5 m | 19,81 m | 19,50 m: geometría del casco; respaldo Lw/LOA = 0,93 |
| Δ–LOA | Δ = 0,0734·LOA^{2,061} | 0,72 | 13 | 4,6 t | 15–23,5 m | 38,96 t (+13 %) | 34,40 t: cierre por pesos (v14) |
| P–LOA (instalada) | P = 89,94·LOA − 558,2 | 0,45 | 37 | 242 kW | 15–23,5 m | 1 331 kW | 2 × 551 kW: Savitsky y cadena de hélice con margen (2.8.1) [REF] |
| Combustible–LOA (fichas) | C = 290,1·LOA − 2 375 | 0,36 | 16 | 976 L | 15–23,5 m | 3 717 L | 4 315 L: consumo calculado (2.9) |
| Autonomía–combustible (fichas) | Aut = 0,0808·C + 60,6 | 0,63 | 7 | 99 MN | 15–23,5 m | 4 315 L → ≈ 410 MN a vmax | no se usa para dimensionar |
| Relaciones medias | B/LOA = 0,300 ± 0,026 (n = 45); Lw/LOA = 0,906 ± 0,047 (n = 12) | | | | | B/LOA = 0,286; Lw/LOA = 0,929 | |
A4 ensayó además dos regresiones propias, también solo de referencia: Δ = k·(LOA·B)^a (n = 17, R² = 0,55, σ_ln = 0,18) y P_inst = k·(Δ·V)^a (n = 45, R² = 0,29, σ_ln = 0,26; muestra de 15–22 m, 22–30 kn, mezcla de materiales); la segunda daría ≈ 1 069 kW para Δ = 34,4 t y 21 kn (referencia / orden de magnitud; la MCR requerida de 1 118 kW sale del cálculo de Savitsky y de la cadena de hélice), y se cita únicamente como orden de magnitud (la muestra instala 2 × 380–600 kW para 22–28 kn).

Las auditorías A3-84 y A4-63 citan valores de R² algo distintos (B 0,62; Δ 0,38; P 0,42) de una versión previa de la muestra; todos son < 0,8 y la conclusión no cambia. Las regresiones tienen un error de 20–40 % y se usaron solo para ubicar el rango.

**Regla de uso (alumna, 5 de diciembre de 2026):** ninguna regresión con R² < 0,8 es dato de diseño; los resultados con ≈ 30 % de error o más (regresiones, Mercier–Savitsky, fórmulas de rosca por grupo, la resistencia del casco de la lancha de referencia) se rotulan en todo el informe “referencia / orden de magnitud”, y toda regresión citada informa R², n y rango de validez (auditoría A4-63…68, Referencia [17]).

FIG2|calculos/agente3/reg_LOA_B.png|calculos/agente3/reg_LOA_Lw.png|Referencia / orden de magnitud: regresiones B–LOA (R² = 0,54, izquierda) y Lw–LOA (R² = 0,93, derecha).

FIG2|calculos/agente3/reg_LOA_T.png|calculos/agente3/reg_LOA_D.png|Referencia / orden de magnitud: regresiones T–LOA (R² = 0,26, izquierda) y D–LOA (R² = 0,28, derecha).

FIG2|calculos/agente3/reg_LOA_disp.png|calculos/agente3/reg_LOA_P.png|Referencia / orden de magnitud: regresiones Δ–LOA (R² = 0,72, izquierda) y potencia instalada–LOA (R² = 0,45, derecha).

FIG2|calculos/agente3/reg_LOA_comb.png|calculos/agente3/reg_comb_autonomia.png|Referencia / orden de magnitud: combustible–LOA (R² = 0,36) y autonomía–combustible (R² = 0,63), fichas de fabricante sin datos de la planilla de la alumna.

Lectura: la muestra confirma B/LOA ≈ 0,30 y Lw/LOA ≈ 0,91–0,93; el resto tiene dispersión alta por mezclar plena carga y rosca, materiales, velocidades de 22–30 kn y calados con o sin hélices. Los BWB 20 y 22 WP interpolados a 21 m dan B = 6,16 m, T = 1,48 m y 956 kW instalados (A3, `contraste_modelos.txt`): contraste de orden de magnitud, coherente con los valores adoptados (6,00 m; 1 102 kW con η_o y margen declarados; el proyecto es más pesado, 34,4 t, que los BWB).

El número de personas no correlaciona con la eslora (R² = 0,14): lo fija el servicio (8 + 3). El consumo medio de las fichas es 10,5 L/MN (rango 7,5–16,7), unos 3 150 L por 300 MN: referencia consistente con el cálculo de 2.9.

## 2.3 Régimen de navegación a 21 kn
Con Lw = 19,50 m, ∇ = 33,56 m³ (plena carga), V = 21 kn = 10,80 m/s y b = 5,15 m (manga de pantoque media entre 0 y 0,6 Lw), se calculan los números adimensionales:
EQ|1|Fn = V / √(g·Lw) = 10,80 / √(9,81 × 19,50) = **0,78**
EQ|2|Fn_{∇} = V / √(g·∇^{1/3}) = 10,80 / √(9,81 × 3,226) = **1,92**
EQ|3|C_{v} = V / √(g·b) = 10,80 / √(9,81 × 5,15) = **1,52**
EQ|4|v / √Lw = 21 / √19,50 = **4,76** kn/m^{1/2}
El criterio de régimen de Radojčić et al. [5] (semiplaneo si Fn > 0,65 y Fn∇ < 3,0) clasifica al casco como **semiplaneante** a 21 kn. Savitsky [5] es válido para Cv ≥ 1 (V ≥ 14,2 kn): 21 kn cae en el rango, pero Fn∇ ≈ 1,92 es el borde inferior del método; por eso se contrasta con la serie NTUA (2.8.2) y con Mercier–Savitsky. El control 4.3.3.1 de la Ordenanza (v/√Lw > 4) da 4,76 (se verifica a modo de control; ver 2.4).

## 2.4 Dimensiones principales y verificaciones de la Ordenanza

TABLA|Dimensiones principales (valores finales C0 v14; calculos/agente3/salida_c04/valores_finales_C0.md)
| Variable | Valor | Observación | Origen |
|---|---|---|---|
| Eslora total LOA | 21,00 m | de x = −0,11 m a x = 20,89 m | Agregado 2 de [1]; A3-11, A3-16 |
| Eslora en flotación Lw = Lpp | 19,50 m | Ppp = espejo en flotación (x = 0); Ppr = roda en flotación (x = 19,50 m) | A3-16 |
| Eslora de reglas | 19,58 m | 0,96 × L85 (flotación al 85 % de D) | A3-16 |
| Manga de trazado B / BOA | 6,00 m / 6,55 m | decisión de diseño (2.2); cintón de 0,275 m por banda | A3-11, A3-86 |
| Manga de pantoque máx. b / en flotación bwl | 5,45 m / 5,266 m | b medio de pantoque 0–0,6 Lw: 5,15 m | A3-19, A4-13 |
| Puntal D | 2,45 m | decisión de diseño (2.2); cubierta 2,55 m en el espejo y 3,05 m en Ppr; regala 100 mm | A3-17 |
| Calado de diseño T (mar 1,025) | 0,976 m (plena carga, en Lw/2) | Tpp 1,014 / Tpr 0,934 m, asiento 8,0 cm por popa; referencia hidrostática sin asiento 0,98 m (con túnel: 34,11 t); T0 de quilla paralela (asiento 0) 0,984 m; agua dulce: T +1,08 cm (A4-177) | A3-19, A4-33, A3-88, A4-179 |
| Calado navegacional (punta inferior de la hélice) | 1,282 m (plena carga trimada, A4-176; v13: 1,304 m) | hélice Ø 1,00 m en túnel parcial (D_t 1,08 m), punta baja 0,266 m bajo la línea base; huelgo punta–techo 0,042 m; menor que 1,4 m del BWB 20 WP | A3-48, A3-192, A4-175/176 |
| Deadrise β | 16° espejo / 19,1° en el CG / 20° media nave / 52° a 0,95 Lw / 62° en la roda | quilla elevada (rocker) 0,34 m en el espejo; astilla de proa P1; decisión de diseño con sensibilidad ±3 % | A3-17, A3-30, A3-35, A3-86 |
| Desplazamiento de diseño Δ | 34,40 t (∇ = 33,56 m³) | plena carga con residuos (máxima carga, 4.3.1.1); salida 33,98 t; llegada 30,73 t; hidrostática de referencia a T = 0,980 m sin asiento: 34,55 t sin túnel (∇ = 33,71 m³) y 34,11 t con el vacío del túnel (∇ = 33,28 m³) | A4-69, A3-88, A4-178 |

Las dimensiones no se escalan de un modelo ni se toman de regresiones (2.2): B y D son decisiones de diseño, y el calado y el desplazamiento resultan del cierre por pesos y de la forma del casco (sección 3). Verificaciones de la Ordenanza [1], con el Δ de diseño (la Ordenanza define Lw y ∇ “en máxima carga”):
EQ|5|Lw / ∇^{1/3} = 19,50 / 33,56^{1/3} = 19,50 / 3,226 = **6,04** > 4,2   (art. 4.3.1.1; con 33,28 m³ de la hidrostática de referencia con túnel da 6,05)
EQ|6|fb_{mín} = 75·Lw + 230 = 75 × 19,5 + 230 = **1 692 mm**   (art. 4.3.1.2, navegación costera: Río de la Plata)
EQ|7|Δ = ρ·∇ = 1,025 × 33,56 = **34,40 t**   (con ∇ = 33,28 m³ de la hidrostática de referencia con túnel: 34,11 t)
TABLA|Verificaciones de la Ordenanza 4-17 sobre las dimensiones principales (ordenadas por artículo)
| Artículo | Requisito | Valor de diseño | Resultado |
|---|---|---|---|
| 4.3.1.1 | Lw/∇^{1/3} > 4,2 (máxima carga) | 6,04 (∇ = 33,56 m³; 6,05 con la hidrostática de referencia con túnel) | cumple |
| 4.3.1.2 | fb en Ppr a media carga ≥ 1 692 mm | 2 105 mm (cubierta 3,05 m, Tpr de media carga 0,945 m; A7 reproduce el valor) | cumple (+24 %) |
| 4.3.1.3 | 3 < Lw/b < 5 | 3,70 (bwl 5,266 m); 3,58 (b 5,45 m) | cumple |
| 4.3.3.1 | v/√Lw > 4 (control; el procedimiento de excepción 4.3.3 no se aplica porque el proyecto cumple el Agregado 2) | 4,76 | cumple a modo de control |
| 4.3.3.4 | Lw ≥ 16 m | 19,50 m | cumple |
| 4.4.4 | Cubierta continua, sin borda (≤ 150 mm) | regala 100 mm | cumple |
| 4.11 | 21 kn al 90 % de MCR, carga completa, mar calmo | 23,9 kn calma; 21,8 kn con +15 % de resistencia de servicio; P_B(21 kn) = 74,0 % de 551 kW [REF] | cumple |
| Agregado 2 | LOA ≥ 21 m y v ≥ 14 kn (Bahía Blanca, Río de la Plata) | 21,00 m; 21 kn | cumple |
Lw/∇^{1/3} tiene un margen amplio (el criterio está pensado para cascos más pesados); condicionan Lw/b ≥ 3 (b no debe superar 6,5 m) y v/√Lw. El francobordo se mide desde la flotación hasta la cubierta en la perpendicular de proa (3,05 m); el mínimo exigido de 2,65 m de altura de cubierta sobre la línea base se supera con holgura gracias al arrufo (cubierta en la roda 3,40 m), lo que mejora el secado de la cubierta de proa y la visibilidad de embarco. La eslora de reglas (19,58 m) es 0,4 % mayor que Lw.

## 2.5 Coeficientes de fineza y posición del centro de carena
EQ|8|C_{B} = ∇ / (Lw·b_{wl}·T) = 33,71 / (19,50 × 5,266 × 0,98) = **0,335**   (casco sin el vacío del túnel; con el vacío, 33,28 m³: 0,331)
EQ|9|C_{P} = ∇ / (A_{m}·Lw) = 33,71 / (2,4285 × 19,50) = **0,712**   (C_{M} = A_{m}/(b_{wl}·T) = 0,471)
Valores resultantes de la forma del casco con astilla de proa P1 (no impuestos), a T = 0,98 m y con la relación prismática del casco p_c = 1,3: CB = 0,335, CP = 0,712, CM = 0,471, CWP = 0,726 (Lw y bwl; superficie mojada estática 82,0 m², Am = 2,4285 m², Awp = 74,5 m², sin espejo). Se informan para el casco sin el vacío del túnel (el túnel quita el 1,27 % de ∇, 0,429 m³; los offsets del casco no cambian en v14, A3-187). Frente al casco con p_c 1,6 (v12), p_c 1,3 baja el KMt 0,22 m, sube el calado 5 mm, retrasa el LCB 45 mm (hacia popa) y reduce Awp 2 m² y S 1,4 m² (A3-110/118, A4-93; 3.2).

Los coeficientes son resultado de la geometría del casco modelado (hidrostáticas por integración, A3-30); los objetivos iniciales de fineza (CB 0,36; CP 0,68; CM 0,53; CWP 0,78; LCB 0,42 Lw) eran puntos de partida bibliográficos sin verificar y se reemplazaron por los valores calculados. Con la serie NTUA (3.5) se verificaron CB, bwl/T, S/√(∇·Lw) y el rango de astilla; CP, CM y CWP no están publicados en esa serie y los rangos de la tabla son solo de contraste.

Relaciones verificadas contra fuente: Lw/bwl = 3,70 (3–5, Ord. 4.3.1.3), Lw/∇^{1/3} = 6,04 con el casco de referencia (> 4,2; 6,04 en plena carga v14), b/T = 5,37 (1,72–10,21, serie Sklad) y régimen de semiplaneo (Fn_L = 0,78 > 0,65; Fn_∇ = 1,92 < 3,0, Radojčić et al. [5]).
TABLA|Coeficientes y relaciones: valor calculado del casco y rangos de referencia (calculos/agente3/r08_coeficientes.csv; serie NTUA: A3-N02). Los rangos de referencia son solo de contraste
| Coeficiente | Resultado de la forma (P1) | Rango de referencia | Fuente / estado |
|---|---|---|---|
| CB (∇/Lw·b·T) | 0,335 | 0,34–0,51 (serie NTUA, CDL 3,00–4,23) | V: serie NTUA [14], Tabla 1 (ρ supuesto 1 000 kg/m³); apenas bajo el borde inferior del rango (−1,5 %) |
| CP | 0,712 | 0,62–0,75 | [EST] Larsson–Eliasson/Compton (no verificados); solo contraste |
| CM | 0,471 | 0,45–0,65 | [EST]; cota geométrica por la sección en V |
| CWP | 0,726 | 0,75–0,85 | [EST] popa de espejo ancha; solo contraste |
| LCB (desde el espejo) | 0,428 Lw (8,345 m; con el vacío del túnel 0,433 Lw, 8,435 m) | serie NTUA: 0,36–0,40 Lw (ambiguo) | V con ambigüedad: la serie lo tiene más a popa; no respalda adelantarlo más |
| Lw/bwl | 3,70 | 3–5 (Ord.); serie NTUA 4,29–5,93 | V: Ord. 4.3.1.3; fuera (−14 %) del rango de la serie |
| b/T | 5,37 | 1,72–10,21 (Sklad); serie NTUA 3,5–6,1 | V |
| Lw/∇^{1/3} | 6,04 (6,04 en plena carga) | > 4,2 | V: Ord. 4.3.1.1 |
| S/√(∇·Lw) | 3,20 | serie NTUA 2,7–3,3 | V; extremo alto |
| Régimen | Fn_L 0,78; Fn_∇ 1,92 | Fn_L > 0,65 y Fn_∇ < 3,0 = semiplaneo | V: Radojčić et al. [5] |
FIG|entregables/C0/informe/figuras/v14_coeficientes.png|15.5|Coeficientes de fineza (resultado del casco frente a rangos de referencia) y efecto del LCG en la resistencia (v14, Δ 34,40 t; entregables/C0/scripts/figuras_c0.py).
El CM de 0,471 no es un resultado libre: está acotado por la sección en V. Con astilla β y semimanga de pantoque b/2, la altura del pantoque sobre la quilla es (b/2)·tanβ ≈ 0,99 m (β = 20°) ≈ T = 0,98 m: el pantoque queda justo en la flotación y la sección es casi un triángulo (CM = 0,50); la sección maestra real da 0,471.

Un CM de 0,57–0,89 (rango Sklad, pantoque redondo) no es alcanzable con casco de pantoque duro, deadrise 20° y b/T = 5,37. Por eso CP = CB/CM resulta 0,71. A Fn_L = 0,78 un CP alto significa extremos llenos y popa de espejo ancha, habitual en semiplaneo [EST]; CWP 0,726 reduce el área de flotación (TPC 0,764 t/cm) pero el BMt alto (3,76 m) se debe a la manga (b/T = 5,4).

El LCB a 0,428 Lw (7 % a popa de la sección media) es coherente con la práctica de LCG de 0,40–0,45 L en semiplaneo (primera razón, hidrodinámica):
- con Savitsky libre la resistencia baja ≈ 1 kN por cada 1 % Lw que el LCG avanza, valor que es cota superior porque con Lk acotado el efecto es menor;
- la segunda razón, secundaria, es el trimado estático: con el LCB de equilibrio de plena carga (8,431 m con el vacío del túnel; el vacío corre el LCB 0,09 m a proa), LCG − LCB = −1,05 % Lw = −0,20 m da un asiento de ≈ 8 cm (MTC 0,882 t·m/cm);
- el LCB se movió de 0,415 a 0,430 Lw (A3-30) y con p_c 1,3 queda en 0,428 Lw (0,433 Lw con el vacío del túnel) y el LCG (0,422 Lw, fijado por el arreglo de pesos) queda a 0,26 m a popa de él.
El rango de LCB es [EST] hasta contar con la fuente (Larsson–Eliasson, [5], no verificada).
## 2.6 Pesos del buque en rosca
### 2.6.1 Peso del casco de aluminio
El peso en rosca se estima por grupos (A4-02, A4-64). **El peso del casco de aluminio no se toma de una regresión**: el coeficiente de volumen K·Lw·B·D (K = 0,050 t/m³, “calibrado con la muestra”, R² = 0,55, Watson/Parsons no verificado) daba 14,33 t y deja de ser dato (A4-63); queda como cota superior conservadora.

Se lo reemplaza por un **escantillonado preliminar** de base física: masa = Σ área × espesor × ρ (aluminio 5083-H116, 2 700 kg/m³) más rigidizadores, mamparos y elementos locales. Las áreas salen de casco.py (fondo 86,5 m², costados 71,8 m², cubierta 107,8 m²; mamparos BH0–BH5 de 9,9/10,5/10,9/10,6/9,4/4,6 m²) y los espesores por panel de t = s·√(0,5·p/σ), con separación s = 0,35–0,40 m, σ admisible 100 MPa y presiones de diseño p de 50–65 kPa (fondo), 25–35 kPa (costado) y 12–18 kPa (cubierta). **p y σ son [EST]** (ISO 12215-5 no está en `fuentes/`; pedido al Agente 2).
TABLA|Casco de aluminio: escantillonado preliminar (A4-64; verificado de forma independiente por A3, A3-84)
| Caso | Espesores fondo / costado / cubierta | Chapa [t] | Rigidiz. [t] | Mamparos [t] | Quilla, roda, pantoque [t] | Camas [t] | Pisos int. [t] | Tanques estruct. [t] | Total (× 1,06 soldaduras) |
|---|---|---|---|---|---|---|---|---|---|
| bajo | 7 / 5 / 4 mm | 3,77 | 1,32 | 1,02 | 0,69 | 0,35 | 0,95 | 0,47 | **9,1 t** |
| central | 8 / 6 / 5 mm | 4,49 | 2,02 | 1,02 | 0,69 | 0,35 | 1,12 | 0,55 | **10,9 t** |
| alto | 9 / 6 / 6 mm | 5,01 | 2,76 | 1,02 | 0,69 | 0,35 | 1,35 | 0,66 | **12,5 t** |
EQ|10|W_{casco,central} = 1,06 × (4,49 + 2,02 + 1,02 + 0,69 + 0,35 + 1,12 + 0,55) t = **10,9 t**   (alto: 12,5 t; cota superior de K·Lw·B·D: 14,33 t)
A3 reprodujo el cálculo (central 11,0 t, rigidizadores 2,19 t, espesores por panel de 5,2–6,8 mm en el fondo, 3,7–5,0 mm en el costado y 2,6–3,6 mm en la cubierta, que incluyen el mínimo de armado y corrosión de 4–5 mm) y señaló que los cálculos ascendentes **subestiman por elementos omitidos** (brazolas y regala, vigas del parche de extracción de 2,2 × 1,3 m y cáncamos, bancadas reforzadas, basamentos de ejes y timones, mamparos de tanques): +8 a +15 % lleva el central a 11,9–12,7 t. **Se adopta 12,5 t como valor de diseño, con banda 10,9–14,3 t [EST P y omisiones]**, acordado entre A3 y A4 (A3-84, A4-69) con tres condiciones: (i) se mantiene el margen de rosca del 15 % (no se lo recorta); (ii) el peso es [NV] hasta verificar espesores con ISO 12215-5/12216 en C3; (iii) los tanques y la potencia se verifican también con el caso de 14,3 t (cota superior).

Las presiones de *slamming* son la mayor incertidumbre. Se adopta aluminio naval; el acero daría una rosca +43 % (A4-02, Opción A) y solo el MED-P16 de la muestra es de acero.

Motores: Volvo Penta D16 MH (ficha F49/F50, pesos secos [NV]): motor 1 624–1 750 kg (RC 1 945 kg) y reductor ZF 2050 A 350 kg, es decir 1,97–2,10 t por conjunto:
- 2 × (1,624…1,750 + 0,350) = 3,95–4,20 t para los dos conjuntos; se adopta **4,058 t** (2,029 t por conjunto), en x 7,75 m, z 1,329 m (A4-123, A4-174);
- la v13 usaba un grupo de clase Scania DI13 + ZF 665 de 2,958 t (reductor sin ficha [NV]); el motor real agrega **+1,10 t** (+0,185 t de margen SUMA) y baja el KG 0,016 m (A4-177);
- la incertidumbre restante de ±0,12 t en torno al valor adoptado (±0,35 % de Δ) no cambia las conclusiones y está cubierta por el margen y la banda de rosca; el izado cabe en los cáncamos de ≥ 2,5 t (2,07–2,42 t con fluidos, A4-164/177).
**El margen suma, no absorbe (A4-27/36):** la habilitación nueva (2 cuchetas, toilette y cocina bajo cubierta, escaleras, escapes, ventanas, aislación, ventilación; 19 ítems, 0,659 t = 0,581 t + 0,078 t de A3-104/108), la electricidad de hotel (0,100 t) y el vidrio del parabrisas de 12+12 mm (0,30 t) son alcance definido y se suman a la base; el margen del 15 % se calcula sobre la base sin margen de 24,877 t y vale 3,732 t (v13: 23,576 t y 3,536 t). **La superestructura (casillaje) baja de 2,935 t a 1,4 t** en (x 10,0; z 4,5) con los vidrios laterales dentro (A3-115, A4-91): chapa de paredes de 4 mm (16,0 m² netos, 173 kg), techo de 5 mm (238 kg), vidrio (376 kg) y refuerzos, puertas y otros (592 kg, de A3), total 1,38 t reproducido por A4; banda 1,0–1,7 t [NV: espesores hasta ISO 12215-5/-8, pedido al Agente 2].

La banda de rosca de aluminio de ±10,3 % es la del método de Grubišić–Begović (IMAM 2009, resumen de F05, [7]); la dispersión de la ecuación de rosca de EB06 es σ = 13,22 % (2.6.3). Absorber estos ítems habría dejado el margen por debajo de 15 %.
### 2.6.2 Rosca por grupos de peso, v14
TABLA|Peso en rosca por grupos, v14 (x desde el espejo, z desde la línea base). Fuentes: calculos/agente3/salida_c04/arreglo_general.json y tabla_pesos_centros_c04.csv (centros y nuevos ítems), calculos/agente4/cierre_v14/salida/a4_174.txt. Grupos [EST] salvo motores (ficha, pesos secos [NV]); los pesos de túnel y hélices son [EST ±30 %]
| Grupo | Peso [t] | LCG [m] | VCG [m] |
|---|---|---|---|
| Casco (aluminio, escantillonado; banda 10,9–14,3 t) | 12,500 | 8,97 | 1,35 |
| Casillaje (superestructura con vidrios laterales; banda 1,0–1,7 t [NV]) | 1,400 | 10,00 | 4,50 |
| Motores y reductores (Volvo Penta D16 MH + ZF 2050 A; fichas F49/F50, pesos secos [NV]; +1,10 t sobre v13) | 4,058 | 7,75 | 1,33 |
| Ejes, hélices, timones y túnel (túnel +0,161 t [EST ±30 %] y hélices D 1,00 m +0,040 t sobre v13) | 1,105 | 2,91 | 0,43 |
| Sistemas eléctricos (4 baterías, 4.9.1; cables, tableros, alternadores) | 0,710 | 3,80 | 1,20 |
| Tuberías y fluidos de motor | 0,462 | 7,00 | 0,90 |
| Gobierno y contra incendio | 0,500 | 1,60 | 1,20 |
| Ventilación y HVAC | 0,350 | 8,50 | 3,30 |
| Habilitación y butacas | 1,851 | 9,70 | 3,45 |
| Navegación y comunicaciones | 0,150 | 9,50 | 5,90 |
| Cubierta, fondeo y defensas (0,4 t móviles a x 18,2, centro físico) | 0,650 | 16,01 | 2,70 |
| Habilitación nueva (A3-40/41 y A3-104: cuchetas, toilette y cocina bajo cubierta, escaleras, escapes, ventanas, ventilación, aislación; 19 ítems) | 0,659 | 10,90 | 1,73 |
| Electricidad de hotel (inversor, banco de servicio, cables; A4-27) | 0,100 | 3,80 | 1,20 |
| Parabrisas laminado 12+12 mm (A3-78, A4-55) | 0,300 | 12,90 | 4,40 |
| Ajustes de circulación (A3-96/98, neto) | 0,082 | 12,11 | 3,38 |
| Margen de diseño (15 % de la suma de grupos: 24,877 t) | 3,732 | 8,78 | 1,75 |
| **Peso en rosca** | **28,609** | **8,580 (0,440 Lw)** | **1,765** |
Control: rosca/(LOA·B) = 0,227 t/m² (28,61 / (21,00 × 6,00)), apenas sobre el Naiad 17,3 m de aluminio (0,217) y por debajo de las lanchas de GRP (0,27–0,29) [referencia / orden de magnitud]. **Sensibilidad (por diferencia, con el margen de 15 %):** con el casco en 10,9 t la rosca baja a 26,77 t (Δ 32,56 t); con 14,3 t sube a 30,68 t (Δ 36,47 t); con 9,1 t (cota de Grubišić) Δ = 30,49 t. El asiento, la reserva de combustible y la MCR para esos cascos no se recorrieron en v14 (la v13 informaba reserva de 45,7 % y 29,2 % y MCR 852 kW para 9,1 t).

Con una rosca 10 % mayor, adicional al margen (casos de la v13, **históricos, no recorridos en v14**):
- Δ = 35,49 t, MCR requerida 1 043 kW y reserva de combustible 27,2 % (v13); en v14 el mismo +10 % de la rosca sin margen sumaría ≈ 2,7 t (Δ ≈ 37 t) y la reserva de combustible quedaría por debajo del 20 % exigido;
- con una rosca +13,22 % (1σ de EB06): Δ = 36,32 t, MCR 1 069 kW y reserva 24,1 % (v13);
- con el casco de 14,33 t y rosca +10 %: Δ = 37,81 t, MCR 1 116 kW (1 177 kW con η_o 0,55) y reserva 18,8 % (v13; incumplía 20 %, caso extremo).
Con el casillaje en 1,0 / 1,7 t, Δ = 33,94 / 34,75 t (v14). Es el riesgo principal de la estimación de pesos y se retoma en la sección 6.

### 2.6.3 Auditoría de pesos con la predicción de Grubišić y Begović
La alumna aportó el trabajo de Grubišić y Begović sobre la predicción del peso de lanchas de aluminio (F05; A4-79…84, A3-114).

Se lo usó para auditar el casco de 12,5 t, no como dato de diseño:
- (i) con las áreas del arreglo (W_S) da **8,46 t** (banda 7,3–11,9 t) y con las áreas medidas por A3 ≈ 9,1 t, cifra que coincide con el caso bajo del escantillonado (9,1 t) y sirve solo como **cota inferior** (“referencia / orden de magnitud”);
- (ii) la escala de la ecuación (×10⁻³) no se pudo verificar porque falta el artículo IMAM 2009 completo [NV, pedido al Agente 2] y la muestra de la fuente no incluye una lancha tipo pilot;
- (iii) las ecuaciones por grupo W200–W600 no se adoptan;
- (iv) por todo ello **se mantiene el casco de 12,5 t**, con banda 10,9–14,3 t, y el margen del 15 % equivale a ≈ 1,13 σ de la dispersión de EB06 (13,22 %).
Con el casco en la cota de Grubišić (9,1 t) el proyecto bajaría a Δ = 30,49 t (por diferencia, v14); con la rosca +1σ subiría varias toneladas (casos de v13 en 2.6.2). Las dos cotas se informan, pero ninguna reemplaza al escantillonado hasta C3.
## 2.7 Porte bruto en la condición de diseño
TABLA|Porte bruto en la condición de salida (consumibles 100 %, residuos 0). Fuente: A4-01, A4-04, A4-14, A4-38, A4-69
| Ítem | Masa [t] | Cálculo |
|---|---|---|
| Combustible (4 382 L netos = 4 610 L geométricos × 0,98 × 0,97 de factor estructural) | 3,725 | 4 382 L × 0,85 t/m³ [EST]; útiles 4 315 L (3,67 t) = 300 MN a 21 kn + 20 % de reserva con margen |
| Personas y equipaje (11) | 1,015 | 8 × (75 + 20) + 3 × (75 + 10) kg |
| Equipos de seguridad removibles | 0,275 | balsa de 12 personas, 12 chalecos, 4 aros, pirotecnia (masas de catálogo [EST]) |
| Agua dulce | 0,200 | 200 L útiles (150 L/día con 11 personas más margen, verificado en A3-37) |
| Aceite lubricante limpio | 0,107 | 120 L netos |
| Víveres | 0,050 | 3 kg/persona/día [EST] |
| Aguas negras, grises, aceite sucio, sentinas (en salida: 0) | 0 (0,424 t en plena carga) | tanques vacíos al salir |
| **Porte bruto (salida)** | **5,37** | plena carga con residuos al 100 % (+0,424 t): **5,80 t** (condición de diseño) |
EQ|11|Δ = W_{rosca} + DW = 28,61 + 5,80 = **34,40 t** (plena carga, condición de diseño; 28,609 + 5,795)   ;   28,61 + 5,37 = 33,98 t (salida)


## 2.8 Potencia propulsiva y propulsión
### 2.8.1 Método 1: Savitsky (1964) con el casco real
Se resuelve el equilibrio de fuerzas y momentos del casco prismático planeante [5], con el **Δ de diseño de 34,40 t** (plena carga), KG = 1,798 m, LCG = 8,226 m, b = 5,15 m (manga de pantoque media real), β = 19,14° en el CG, eje inclinado ε = 9,25° (parámetro de entrada de A4, sin cambio respecto de v13; su efecto sobre R es de segundo orden: el ε v14 de la línea de ejes es 7,33°, 2.8.3), apéndices +12 % y resistencia del aire con Cd = 0,8. Con τ en grados y V en m/s:
EQ|12|C_{L0} = τ^{1,1} · (0,012·λ^{1/2} + 0,0055·λ^{5/2} / C_{v}^{2}) = 3,99^{1,1} × (0,012 × 2,995^{1/2} + 0,0055 × 2,995^{5/2} / 1,520^{2}) = **0,2646**
EQ|13|C_{Lβ} = C_{L0} − 0,0065·β·C_{L0}^{0,6} = 0,2646 − 0,0065 × 19,14 × 0,2646^{0,6} = **0,2085** = N / (½·ρ·V²·b²)
Con ρ = 1 025 kg/m³ y V = 10,80 m/s, N = 0,2085 × ½ × 1 025 × 10,80² × 5,15² = 330,8 kN (igual a Δ·g·cosτ − T·sinε). Las incógnitas τ, λ y el empuje T resultan del equilibrio de fuerzas y momentos: τ = 3,99°, λ = 2,995 (relación mojada media/manga), eslora mojada de quilla Lk = λ·b + b·tanβ/(2π·tanτ) = 15,42 + 4,08 = 19,50 m. En el equilibrio libre da Lk = 22,9 m = 1,17 Lw (> 1, fuera de validez; τ = 3,17°, R = 36,9 kN), por lo que se adopta la resistencia **acotada con Lk = Lw**: sin acotar se subestimaría R un 8,6 % y la MCR requerida (≈ 1 020 kW en lugar de 1 118 kW, por proporción de R) (A4-34).

Se aplicó el factor V1 de Savitsky con la forma completa de [7]: V1 = 10,69 m/s. El modelo de Savitsky no ve la forma de proa, de modo que el casco con p_c 1,3 no recibe crédito de resistencia (A4-93).
EQ|14|D_{f} = ½·ρ·V_{1}²·S·(C_{f} + ΔC_{A}) = ½ × 1 025 × 10,69² × 84,1 × (0,00199 + 0,0004) = **11,75 kN**   (S = λ·b²/cosβ = 84,1 m²; C_{f} ITTC-57 con Re = 1,4·10^{8}; ΔC_{A} = 0,0004)
EQ|15|R_{casco} = N·sinτ + D_{f}·cosτ = 330,8 × sin 3,99° + 11,75 × cos 3,99° = 23,03 + 11,72 = **34,75 kN**
EQ|16|R = R_{casco} + R_{apend} + R_{aire} = 34,75 + 0,12 × 34,75 + 1,41 = 34,75 + 4,17 + 1,41 = **40,3 kN**   (R/Δ = 0,120; con el túnel +0,53 kN [EST]: 40,9 kN)
EQ|17|P_{E} = R·V = 40,33 kN × 10,80 m/s = **436 kW** (A4: 436 kW; con el túnel, 442 kW)
EQ|18|P_{B,calma} = 74,0 % × 2 × 551 kW = **815 kW** (21 kn, calma, casco limpio, hélice de serie B; η total = P_E / P_B = 442 / 815 = 0,54 [REF]);   P_{B,serv} = **977 kW** (resistencia de servicio +15 %, misma hélice; 88,7 % de 1 102 kW) [REF / orden de magnitud]
EQ|19|MCR_{req} = 1 094 kW × (977 / 956) = **1 118 kW** → 2 × 551 = 1 102 kW instalados (déficit +1,4 %; cadena A3-155/A4-127: razón de P_B,serv contra el canónico v13, B5-100, D 0,90 m, 956 kW ⇒ 1 094 kW) [REF / orden de magnitud]
**Base de los rendimientos y del margen.** La v14 sustituye el supuesto η_{o} = 0,58 de C0 por el rendimiento de la hélice de serie B calculada (Z 5, Ae/A0 0,90, P/D 1,076, J 0,856, 770 rpm; Re_{0,75R} ≈ 9,6·10⁶ ≥ 2·10⁶: en rango): **η_{o} = 0,687 en aguas abiertas** [REF / orden de magnitud: la serie B no informa R² ni n en `fuentes/`; el valor lleva ±1 % de R por el túnel], con η_{S} = 0,98 y η_{G} = 0,97 [EST ±2 %]; la cadena de MCR de C2 usa η_{o} 0,62 de diseño (efectos de casco, estela y túnel) y un margen de servicio del 15 % (banda 10–20 %) que cubre mar (resistencia añadida 15–25 % con Hs ≤ 4 m, no verificada en `fuentes/`), ensuciamiento y envejecimiento, y no entra en el chequeo 4.11 (calma, casco limpio).

Como cota física, la teoría de cantidad de movimiento (empuje T = R/2/(1 − t), Va = V(1 − w), w = t = 0–0,10) da η ideal 0,86–0,89; con η_{o}/η_{i} de 0,75–0,85 para una hélice real resultan 0,64–0,76, de modo que el 0,687 de la serie B está dentro de esa banda. El empuje de diseño es ≈ 24,7 kN por hélice con la resistencia de servicio (A4-175). El ψ = 11,32° (0,25 %/° [EST], ≈ 2,8 %) ya está incluido.

Se verifica en C2 con el diagrama de la hélice (Burrill/Gawn, [NV]) y la curva del reductor y motor. η_{S}, η_{G} son [EST] ±2 % (con η_{G} = 0,95 la MCR requerida sube ≈ 2 %, cálculo propio); la banda total de la MCR requerida es 1 103–1 130 kW (túnel sin costo / cota sin crédito de eje), +0,1 a +2,6 % sobre los 1 102 kW instalados.

**Potencia instalada: 2 × 551 kW [NV].** La MCR requerida (1 118 kW) supera en +1,4 % a la instalada: el margen de servicio disponible es 13,4 % (= 1,15 × 1 102 / 1 118 − 1) contra 15 % de criterio interno. **La regla 4.11 sí se cumple** (P_B a 21 kn = 74,0 % de 551 kW, ≤ 90 %), pero el criterio interno de 15 % no queda cubierto y la autonomía (2.9) queda al límite; no se cambia el motor en C0 porque 551 kW es el rating 2 del D16 MH y el siguiente escalón de rating debe decidirse con el fabricante en C2. Palancas ya evaluadas por A4 (A4-176, ninguna aplicada): Ae/A0 0,85 (MCR 1 108 kW), margen fijo de pesos (1 112 kW), casco real de A4-168 (−2,7 t, R −8 %), α 15° (−0,2 %) y ensayo o CFD del túnel.

Antecedente: la versión anterior del proyecto (2 × 519 kW = 1 038 kW) no cubría el caso base, y 519 kW **no es un rating de catálogo**; tras el debate A3–A4 (A3-85, A4-66) se instalaron 2 × 551 kW, y en la v14 el **Volvo Penta D16 MH de 551 kW a 1 900 rpm (rating 2)** reemplaza a la “clase DI13” genérica (F49/F53).

**El rating de 551 kW del D16 MH es [NV]** (a confirmar con el fabricante, junto con la inclinación máxima de instalación, el lado de servicio y la envolvente): si el rating disponible fuera menor, la decisión pasa a C2. El tanque no cambia con la potencia nominal: el consumo lo fija la potencia demandada (2.9).

**Verificación 4.11:** con MCR = 1 102 kW, al 90 % la lancha alcanza **23,9 kn ≥ 21 kn** en calma (21,8 kn con +15 % de resistencia de servicio); 21 kn en calma requieren 815 kW, el 74,0 % de la MCR; la velocidad máxima con la envolvente del D16 [EST] es 21,9 kn y la hélice gira a 747 rpm a 21 kn (96,9 % de las 770 rpm de diseño, que corresponden a 1 900 rpm del motor).
FIG|entregables/C0/informe/figuras/v14_curva_R_PE.png|14|Curva de resistencia y potencia efectiva contra velocidad, Δ = 34,40 t (Savitsky acotado válido para Cv ≥ 1; Mercier–Savitsky solo como cota). Recalculada para v14 con entregables/C0/scripts/figuras_c0.py.

### 2.8.2 Método 2: contraste con la serie NTUA y con Mercier–Savitsky
**Serie NTUA.** Grigoropoulos y Loukakis [14] ensayaron una serie sistemática de doble pantoque con popa de espejo ancha (5 modelos, L/B = 4,00–7,00, CDL = ∇/(0,1·Lwl)³ = 1,00–4,23, pre-planeo Fn = 0,50–0,90). El paper no da ecuaciones: el coeficiente residual C_R = R_R/(½ρ·WS·V²) está graficado contra Fn (F06) y transcripto en tablas para L/B 4,00 y CDL 4,23 (F07); las lecturas gráficas del Agente 4 difieren de la tabla de F07 en ≤ 1,5 % (A4-23).

Se usa con superficie mojada y Lwl estáticos, C_F de ITTC-57 y ΔC_A = 0,0004, igual que el Savitsky del proyecto. **Validez:** Fn = 0,78 está dentro del rango (0,50–0,90), pero el casco queda **fuera de la serie en dos ejes**: CDL = 33,56/(0,1 × 19,5)³ = 4,53 (4,55 con el volumen de referencia) frente a un máximo de 4,23 (+7 %), y L/B = 3,50 (LOA/B) frente a un mínimo de 4,00; además la serie es de doble pantoque con fondo alabeado y el casco del proyecto es de pantoque simple.

Por eso se usa como contraste con extrapolación declarada (lineal en CDL con 3,62–4,23 y lineal en L/B con 4,00–4,75), no como método de diseño.
TABLA|Resistencia a 21 kn, Δ = 34,40 t (v14): Savitsky acotado contra serie NTUA y Mercier–Savitsky, sin el costo del túnel (entregables/C0/scripts/calc_c0_v14.py)
| Método | C_R·10³ | R casco [kN] | R total [kN] | PE [kW] | contra Savitsky |
|---|---|---|---|---|---|
| Savitsky acotado (método de diseño) | – | 34,8 | **40,3** | 436 | – |
| NTUA central (extrapola CDL y L/B) | 4,6 | 33,9 | **39,3** | 425 | −2,5 % |
| NTUA, solo CDL extrapolado (L/B 4,00) | 5,1 | 36,6 | 42,4 | 458 | +5,0 % |
| NTUA, solo L/B extrapolado (CDL 4,23) | 4,2 | 31,9 | 37,2 | 401 | −7,8 % |
| NTUA sin extrapolar (cota) | 4,7 | 34,5 | 40,0 | 432 | −0,8 % |
| Mercier–Savitsky (semiángulo de entrada 10° [EST]; referencia / orden de magnitud) | – | 49,8 | 57,2 | 618 | +42 % |
Las dos extrapolaciones se compensan (más CDL sube C_R, menos L/B lo baja); la banda honesta es de **−8 a +5 %**, no el −2,5 % de la central. La relación R/Δ es 0,120 con Savitsky y 0,117 con NTUA: dos fuentes independientes (teoría de casco prismático planeante y experimentos de remolque de una serie de pre-planeo) coinciden.

**NTUA corrobora Savitsky y no respalda Mercier–Savitsky** (+42 %), que se usa solo como cota alta de orden de magnitud: su reconstrucción desde la fuente es incierta, fue calibrado con la serie Sklad y pediría ≈ 1 120 kW de freno en calma a 21 kn (618 kW efectivos / 0,551), inverosímil frente a la lancha comparable.

**No se sube ni se baja el motor con este contraste:** con NTUA central la MCR requerida sería ≈ 1 090 kW (−2,5 %) y con la banda de −8 a +5 % entre ≈ 1 030 y 1 170 kW (1 118 kW × cociente de resistencias). La incertidumbre de la resistencia es ±15 % declarada (±20–30 % como cota de método); se recomienda ensayo de remolque o CFD (incluido el túnel) en C2 antes de comprometer motor.
EQ|20|Ad = Δ^{2/3}·V^{3} / P_{B} = 34,40^{2/3} × 21^{3} / 815 = **120**   (con P_{B} de servicio, 977 kW: 100)
El coeficiente Admiralty del diseño es 120 (con PB de calma; 100 con PB de servicio), contra ≈ 188 del Hart ORC 181 a 27 kn (más eficiente a mayor velocidad). El BWB Pilot 20 WP (956 kW instalados, 22 kn de servicio [3]) se contrasta en 2.9. La regresión de potencia de la muestra (R² = 0,29–0,45, ver 2.2) no se usa para respaldar la potencia: solo ubica el orden de magnitud de la potencia instalada en lanchas de 22–30 kn.

### 2.8.3 Propulsión: hélice, línea de ejes y túnel parcial (v14)
**Motores (ratings a confirmar con el fabricante [6]):** 2 × Volvo Penta D16 MH de 551 kW a 1 900 rpm (rating 2 [NV], F49/F53) con reductor ZF 2050 A (i = 2,467, ⇒ 770 rpm de hélice; ángulo entrada–salida 10°, de modo que el motor queda 2,67° con la proa hacia abajo y el eje a 7,33°; el límite de inclinación del D16 MH es [NV], pedido a A2). Dos motores y dos líneas de ejes cumplen 4.7.1; 2 baterías por motor y un alternador por motor cumplen 4.9; dos timones telecomandados con dos circuitos hidráulicos independientes cumplen 4.10 (el diámetro táctico ≤ 3 L se calcula en C2). La v13 suponía un grupo de clase Scania DI13 con ZF 665 (Anexo H).

**Hélice (A4-172/175/176, [REF / orden de magnitud]).** La hélice se calculó con la serie B (Z 5, rango 2–7; Ae/A0 0,90, rango 0,30–1,05; P/D 1,076, rango 0,5–1,4; Re_{0,75R} ≈ 9,6·10⁶ ≥ 2·10⁶: en rango), con cavitación por el criterio de Keller (K = 0,20 para bimotor, cota [NV]; K = 0,10 de Carlton daría Ae/A0 ≥ 0,772) y presión por Blount (F17); no se dispone de diagramas de Burrill/Gawn [NV] y la serie B no informa R² ni n en `fuentes/`, por lo que todos los valores de hélice son orden de magnitud con ±1 % de R por el túnel [EST].

Con **D = 1,00 m, Z = 5, Ae/A0 = 0,90, P/D = 1,076 y 770 rpm** (J = 0,856; velocidad de punta 40,3 m/s) resultan η_{o} = 0,687, σ_{0,7R} = 0,219 y τ_c = 0,090; **Keller con K 0,2 exige Ae/A0 ≥ 0,872** (margen 3,2 % bajo el 0,90 adoptado; sin margen si el calado de servicio sube 5 %: 0,906). Un diámetro mayor que el 0,90 m de la v13 mejora η_{o} y baja el P/D, pero obliga al túnel (abajo) y a subir el eje.

Con cinco palas la carga es alta: con Z = 4 la MCR sube a 1 132 kW (+2,7 % sobre la instalada) y la autonomía baja a 362/302 MN, por lo que se adopta **Z = 5** (A4-175). La relación de reducción 2,467 es la del ZF 2050 A (el BWB usa ZF 665V con i = 2,517, F09); la velocidad de punta de 40,3 m/s es menor que los 45–52 m/s de 1 000 rpm (riesgo de erosión y ruido).

**Línea de ejes y caja motor–reductor.** Motores en y = ±1,10 m (pasillo central de 1,10 m) y **ejes paralelos a crujía**: la brida del reductor está en (x = 6,50 m; y = ±1,10 m; z = 0,8988 m) y el centro de hélice en (x = 1,30 m; y = ±1,10 m; z = 0,2299 m), sin divergencia en planta. La v13 tenía hélices en y = ±1,75 m (eje abierto 7,13° respecto de la crujía); llevarlas a ±1,10 m elimina esa divergencia y el costo de ψ, pero deja la punta de la pala en 0,010 m del fondo en V, lo que exige el túnel.

El conjunto motor + reductor angular se aloja en una caja de 2,5 × 1,10 × 1,45 m (x 6,5–9,0 m, |y| 0,55–1,65 m, **base en z = 0,70 m**, tope en z = 2,15 m; v14: elevada 0,03 m más, brida a z 0,8988 m, para limitar ε a 7,33° y mantener la salida del eje fuera de la rampa del túnel): la base de la caja había subido 0,08 m (de z 0,62 a 0,70 m) en la v13 para librar el forro del fondo en V (semimanga del casco en z 0,62 m: 1,55 m < 1,65 m de la esquina externa de la caja), con huelgo de 0,14 m en la esquina externa (|y| 1,65) y 0,13 m en el cárter, ≥ 0,05 m de soldadura y aislación [EST] (A3-89, A4-70).

Las alternativas (trasladar los motores hacia crujía, que dejaría el pasillo central en 0,40 m < 0,70 m, o angostar la caja por el cárter) se descartaron. El eje queda a **ε = 7,33°** (7,25° con d/D 3 %; el D16 MH + ZF 2050 A entrega un ángulo de 10° y el motor se inclina 2,67°) con un descenso del reductor angular de **0,38 m [NV]**.

La salida por el fondo (bocina o pasacasco) está en **x = 3,66 m** (z 0,53 m), con un tramo expuesto de **2,38 m**, un arbotante en x = 1,875 m apoyado sobre el techo del túnel (zapata en el techo) y el prensaestopas en BH2 (x 5,5 m, z 0,77 m); las luces entre apoyos son 1,78 / 1,84 / 1,00 m (17 / 18 / 10 diámetros de eje de 0,105 m [NV], por debajo de ≈ 24 d [EST]; el diámetro del eje se fija en C2/C3). En la v13 la salida estaba en x = 4,50 m con soporte en x 2,4 m; el x 4,416 de la variante P1b sin túnel queda superado (A3-190). **Huelgos:** punta de pala–techo del túnel **0,042 m** (nominal 0,040 m, d/D 4 %; tolerancia constructiva ±0,010 m, mínimo 0,030 m = 3 % D; Blount F17 exige d/D 3–5 %), punta–punta 1,20 m (1,2 D).

El calado navegacional es **1,282 m** (flotación local en el hub menos la punta inferior, con Tpp 1,023 m; A3-189 daba 1,256 m con el Δ de v13; A4-176), menor que 1,4 m del BWB 20 WP. **Cobertura de la hélice:** con el túnel, la pala trabaja dentro de un conducto inundado y la regla de dedo de 0,5 D (sin fuente) no aplica; se verifica en cambio que el **cielo del túnel (z 0,770 m) quede ≥ 0,05 m bajo la flotación de la peor condición**: 0,210 m bajo la flotación estática de diseño (T 0,98 m), 0,246 m bajo la de plena carga (C1) y **0,124 m bajo la de C7** (llegada con asiento por proa; cumple, +0,074 m sobre el mínimo; A4-173/177). Sin túnel la misma hélice quedaría con 0,25 m = 0,25 D de cobertura (v13: 0,42 D con la hélice de 0,90 m en y ±1,75 m). Riesgo de ventilación a 6–8 kn en maniobra: tema abierto de C2 (ensayo o CFD).

La luz entre la tapa del motor y la viga de cubierta quedó en 0,18 m (0,21 m en v13 menos la elevación de 0,03 m del motor; < 0,30 m [EST] del fabricante): se resuelve con el parche de cubierta (4.6), no con la tapa debajo de la viga.

**Ángulo eje–flujo ψ.** El ángulo del eje con la dirección del flujo no es el de 7,33°: sumando la elevación del eje (7,33° en x–z) y el trimado dinámico (τ = 3,99°) resulta **ψ = 11,32°**; con los ejes paralelos a crujía no hay divergencia en planta (en v13 eran 7,13° y ψ = 13,66°; ε_din = ψ). El límite de 15° atribuido a Gerr [F19] queda con un margen de 3,68° (sin verificar en texto). Con τ libre de 3,17° daría 10,5°, de modo que 11,32° es cota alta.

El costo estimado es ≈ 2,8 % de η_{o} con una pérdida de 0,25 %/° [EST, sin fuente: Gerr no accesible, pedido a A2 vigente], ya incluido en η_{o} = 0,687 [REF]. **ε y ψ se rotulan siempre por separado**: ε es geométrica (instalación) y ψ es hidrodinámica (la que afecta a η_{o}). Es un tema abierto de C2: confirmar con el fabricante el descenso real del reductor y la inclinación admisible del motor.

**Túnel parcial de hélice: de “no hacer túnel” (v13) a túnel parcial d/D 4 % (v14).** El túnel se evaluó con las reglas de Blount (F17: techo del túnel ≤ 15° a Fn_∇ ≤ 2,5, X/D = 0,5–0,6, d/D = 0,5–3 % [A4 adopta 3–5 % con tolerancia constructiva], túnel ≤ 40 % de D), con los ensayos de Borda (F24, túnel de 40 % D, DTNSRDC 1982) y de Ellis y Alder (F25, túnel profundo, DTNSRDC 1977) y con el criterio de huelgos de Gerr (F19). La v13 había decidido no usarlo (A4-32/43, A3-49/74) porque con la hélice de 0,90 m en y = ±1,75 m el casco abierto cumplía el huelgo de Gerr (0,20 D) y un túnel profundo empeoraba la inmersión; con la v14 (ejes paralelos, hélice de 1,00 m) la situación cambia: sin túnel el disco queda a 0,010 m del fondo, menos de los 0,15–0,20 D de Gerr, de modo que **el túnel es necesario** (verificación del arreglo, 4.5).

**Geometría adoptada (A4-175, ratificada por A3-187/188/192; `CascoTunel`, vacío local restado del casco, `calculos/agente3/c0_v14.py`):** d/D = 4 % (D_t = 1,08 m), p = 15 %, α = 12° (rampa de 1,14 m), largo 2,99 m (x 0–2,99 m, pleno hasta x 1,85 m), cielo z = 0,770 m, arco de 91° en el plano de la hélice, vacío 0,429 m³ (2 túneles; 1,27 % de ∇; centroide x 1,31 m, z 0,64 m), +0,161 t de peso [EST ±30 %] y +0,040 t de hélices. Se compararon d/D 3 % y 4 % y α 12° y 15° (A4-175 (6)): con 3 % el huelgo nominal es 0,030 m (mínimo 0,020 m = 2 % D con la tolerancia); con 4 %, 0,040 m (mínimo 0,030 m = 3 % D), y la diferencia de MCR es de solo 1 kW; α 15° acorta el túnel 0,27 m (rampa de 0,87 m) y baja el costo 0,2 %. Blount (F17) da una pérdida de eficiencia de ≈ 3 % a d/D 3 % y despreciable sobre 4 % [lectura gráfica], y la presión inducida a frecuencia de pala baja ≈ 8 % de 3 a 4 %. La fracción de arco 2φ·Z/360 = 1,27 con Z = 5 evita que entre y salga una pala a la vez (Blount 3.3).

**Costo (modelo de A4-33 [EST], A4-176):** pérdida de sustentación del casco f = 0,5·A_plan/84,7 = 2,35 % (A_plan = 3,98 m²) ⇒ +1,00 kN, menos el crédito del eje más corto expuesto (−0,46 kN, L_exp 2,38 m contra 3,11 m) ⇒ **+0,53 kN = +1,3 % de R** (banda 0 % … +2,5 % sin crédito de eje). La MCR requerida crece 1–2 % y la autonomía baja en 3 MN por punto; los ensayos de Ellis y Alder (+43 % de potencia con túnel de 100 % D) y de Borda (121 % de la potencia sin túnel con túnel de 40 % D, mejor caso) son a Fn_∇ 3,0–4,0 y con astilla de 8,5° (casco de planeo), de modo que **no son extrapolables** a Fn_∇ 1,92 y β ≈ 19°: son una **cota cualitativa** (la penalidad crece con la profundidad del túnel), no una cifra aplicable. El +1,3 % de R es [EST ±1 % de R] y requiere ensayo de remolque o CFD (C2).

**Por qué el túnel parcial y no la solución convencional (A4-172, A3-191; decisión de Ana):** el diseño sin túnel con el D16 MH + ZF 2050 A (770 rpm) cabría solo con D 0,92 m, Z 4 y Ae/A0 0,90, con ε = 9,81° (a 0,19° del límite de 10° del reductor, menos que la tolerancia de instalación de ±0,02 m), ψ 13,70°, Keller sin margen (2 %) y cobertura estática de 0,47 D en C7 (dinámica ≈ 0,20 D): “todo al límite”. El túnel parcial deja la hélice de 1,00 m con ε 7,33°, ψ 11,32° y Z 5, a cambio de +1,3 % de R, 0,429 m³ de vacío (LCB +0,09 m a proa, asiento +3 cm a popa sin compensar) y 0,20 t de peso; el espacio reservado en la v13 para un túnel T20 por banda (y ±1,75 m) queda sin uso. El túnel no está en la línea de flotación (cielo ≥ 0,124 m bajo C7) y no toca el tanque de combustible (x 2,5–5,15 m, |y| ≥ 1,87 m; el túnel está a x ≤ 3,0 m, y 0,56–1,64 m); BH1 se recorta por los túneles y BH2 tiene pasaje de ejes a z 0,77 m (prensaestopas).

## 2.9 Combustible y autonomía
EQ|21|Q = P_{B,serv} · sfoc / ρ_{comb} = 977 kW × 0,215 kg/kWh / 0,85 kg/L = **247,1 L/h**   (210,1 kg/h);   q = 247,1 / 21 kn = **11,77 L/MN**   [REF / orden de magnitud]
EQ|22|Aut = V_{útil} / q = 4 315 L / 11,77 L/MN = **367 MN** a 21 kn (306 MN con 20 % de reserva)   [REF / orden de magnitud]
Tiempo de 300 MN a 21 kn: 14,29 h; 3 531 L; con +20 % de reserva, 4 237 L ≤ 4 315 L (la reserva real es de 784 L = 22,3 % del consumo de la misión): **cumple por solo +1,9 % sobre los 360 MN exigidos (300 MN × 1,2), el punto más justo del proyecto**. El sfoc de 0,215 kg/kWh proviene de las fichas de motores (192–225 g/kWh a plena carga [6]), no de la planilla de la alumna, y es un supuesto con banda (±0,01 kg/kWh = ±4,7 % de consumo). Bandas de A4-175/176: 372 / 310 MN si el túnel no cuesta resistencia y 363 / 302 MN con la cota sin crédito de eje: **el margen se agota con la cota superior** (+0,8 %).

**Evolución del tanque:** A4-35 y A4-38 lo llevaron a 4 150 L útiles; la ronda 2 del debate (A3-77, A4-53) lo amplió a **4 315 L útiles** alargando los tanques de x = 5,05 a x = 5,15 m (+165 L), y con el casco de 12,5 t no cambia: dos tanques integrales de aluminio 5083 simétricos en x = 2,50–5,15 m, |y| = 1,87–3,20 m, z ≤ 1,857 m (hueco de 0,52 m hasta la viga de cubierta), con 2 305 L geométricos cada uno (4 610 L), neto al 98 % × 0,97 de factor estructural 4 382 L y útil 4 315 L; cofferdam de 0,35 m a BH2 [EST, sin norma]. En la v14 el tanque no cambia (el túnel está a x ≤ 3,0 m y |y| ≤ 1,64 m, libre del tanque; A3-190); no se amplía para recuperar autonomía porque el volumen de E2 y el cofferdam de BH2 ya están cerrados.

Contraste de orden de magnitud: la regresión de fichas (R² = 0,36) da 3 717 L a 21 m; el volumen útil de diseño es +16 % y el geométrico +24 %, dentro de 1σ (976 L).

**Consumo de diseño y de referencia.** El consumo de 11,77 L/MN es el de servicio con margen de proyecto (88,7 % de la MCR instalada, con el 15 % de resistencia de servicio); no es el consumo previsto en la operación en calma. Se separan dos cifras (la v13 informaba además un “consumo esperado” con η_{o} 0,62 y sfoc 0,205 que la cadena de hélice de la v14 ya incluye: ver Anexo H):
TABLA|Consumo a 21 kn v14: diseño y calma (A4-175/176; sfoc 0,215 kg/kWh, ρ 0,85). Referencia / orden de magnitud: serie B, Keller y penalidad del túnel [EST]
| Paso | PB [kW] | sfoc [kg/kWh] | L/h | L/MN | Autonomía [MN] (con 20 % de reserva) |
|---|---|---|---|---|---|
| 0. Diseño: servicio con +15 % de resistencia, hélice de serie B con túnel | 977 | 0,215 | 247 | **11,77** | 367 (306) |
| 1. Calma, casco limpio (4.11: 74,0 % de 551 kW por motor) | 815 | 0,215 | 206 | 9,82 | 439 (366) |
| 2. Diseño con el túnel sin costo de resistencia (cota baja) | – | 0,215 | – | 11,61 | 372 (310) |
| 3. Diseño con la cota sin crédito de eje (cota alta) | – | 0,215 | – | 11,90 | 363 (302) |
El tanque no se amplía ni se reduce: el 15 % es margen de diseño acordado, el Río de la Plata exige mar y corriente, y el tanque ya está cerrado en el arreglo; la reserva real de 22,3 % cubre el 20 % exigido con muy poca holgura. **Contraste con el BWB 20 WP y otras lanchas.** El BWB 20 WP declara 150 L/h a 22 kn (6,8 L/MN) sin condición de carga; ese dato corresponde a ≈ 593 kW al eje, el 62 % de sus 956 kW (potencia parcial en calma), y con 3 000 L da 440 MN (sin reserva).

Con el Δ publicado en folleto (≈ 33 t) el modelo A4 da 37 % más con η_{o} 0,58 y sfoc 0,215, y 16 % más con η_{o} 0,65 y sfoc 0,205 (A4-24); para reproducir 150 L/h a 22 kn haría falta un Δ de 28 t con esos parámetros (con nuestro casco: 150 L/h = 6,80 L/MN con Δ = 28 t; 159 L/h con 30 t; 175 L/h con 33 t; 182 L/h = 8,27 L/MN con 34,40 t).

La brecha se explica entonces por el margen de servicio (−13 %), por η_{o} y sfoc, y por el desplazamiento no declarado del BWB, y no es una prueba de error de R (NTUA coincide con Savitsky en −8 a +5 %). Las diez lanchas de F10 (15–23 m) declaran 6,4–8,6 L/MN: el consumo de calma de 9,8 L/MN queda 1,1 veces sobre el máximo de esa banda y el de diseño, de 11,77 L/MN, 1,4 a 1,8 veces por encima; los otros BWB dan 11,2 L/MN (17 WP, 25 kn) y 10,0 L/MN (22 WP, 25 kn), ya a velocidades mayores. Se cubre el viaje redondo Buenos Aires–Recalada de 260 MN con ≈ 3 060 L, el 71 % del combustible útil.

## 2.10 Centro de gravedad: KG y LCG
EQ|23|KG = Σ(w_{i}·z_{i}) / Σ w_{i}
EQ|24|LCG = Σ(w_{i}·x_{i}) / Σ w_{i}
Con los pesos de 2.6 y 2.7 y los centros reales de los tanques por nivel (módulo de tanques de A4, [13]); LCB y KMt son los de la flotación de equilibrio de cada condición (con asiento). El cierre v14 se corrió en el modo “suma” (A4-27/36/174…181; `calculos/agente4/cierre_v14/`, escenario V14C: motor real, túnel, hélices, motor elevado y corrimientos de equipos) y fue verificado por el Agente 7 (V14-01…32).

El cierre propio de A3 (cadena de `tabla_pesos_centros_c04.csv`) da Δ 34,405 t, LCG 8,188 m, KG 1,761 m y asiento +10,0 cm, es decir +0,012 m en LCG y −0,007 m en KG respecto de A4 (8,176 m y 1,768 m) por los centros de rosca del JSON; no sustituye al de A4 (A3-101, A3-118):
TABLA|Condiciones de carga v14: desplazamiento, centros, calado y trimado (calculos/agente4/cierre_v14/salida/a4_174.txt y condiciones_v14.csv, escenario V14C)
| Condición | Δ [t] | LCG [m] (Lw) | KG [m] | T (Lw/2) [m] | LCB equil. [m] | LCG − LCB | Asiento | KMt sin / con asiento [m] | GMt sólido sin / con asiento [m] |
|---|---|---|---|---|---|---|---|---|---|
| Plena carga (consumibles y residuos 100 %): condición de diseño | 34,40 | 8,226 (0,422) | 1,798 | 0,976 | 8,431 | −1,05 % Lw | 8,0 cm por popa | 4,488 / 4,622 | 2,69 / 2,82 |
| Salida (consumibles 100 %, residuos 0) | 33,98 | 8,215 (0,421) | 1,813 | 0,968 | 8,437 | −1,14 % Lw | 8,6 cm por popa | 4,473 / 4,623 | 2,66 / 2,81 |
| Llegada (10 % consumibles, residuos 100 %) | 30,73 | 8,697 (0,446) | 1,854 | 0,942 | 8,497 | +1,03 % Lw | 7,3 cm por proa | 4,424 / 4,295 | 2,57 / 2,44 |
**KMt con asiento.** KMt = KB + BMt, con BMt = I_T/∇ por integración de Simpson sobre las secciones del casco con el vacío del túnel (n = 801 estaciones). Sin asiento a T = 0,980 m (casco con P1 y p_c 1,3, con túnel): 0,687 + 3,803 = 4,490 m (sin túnel 0,686 + 3,755 = 4,441 m; el vacío agrega 0,049 m); en la plena carga (∇ menor) el KMt sin asiento es 4,488 m. Con el asiento de equilibrio, mismo ∇, la popa inclinada sumerge secciones más anchas y el momento de inercia de flotación I_T (proporcional a y³) crece, lo que lleva KMt a 4,622 m en plena carga.

Es una comprobación numérica de la geometría y no un ajuste; por la sensibilidad (casco de pantoques duros con espejo ancho y 3 puntos por sección) se informan **ambos** valores. Para C1 se recomienda usar el GMt **sin asiento** en plena carga y salida (el menor) y el **con asiento** en llegada (2,44 m; mínimo operativo C7: 2,43 m), hasta que C1 fije la flotación real; sin crédito del túnel ni del asiento, el menor valor es 2,39 m (C5; −0,11 m). El GMt con superficie libre es prácticamente igual.

## 2.11 Verificación del calado y del centro de gravedad frente a la carena
**Calado.** La condición de diseño (plena carga, 34,40 t) tiene ∇ = 33,56 m³; el casco con el vacío del túnel a T = 0,980 m desplaza 34,11 t (hidrostática de referencia, Anexo B, sin asiento; 34,55 t sin túnel), de modo que la plena carga requiere +0,29 t, a TPC = 0,764 t/cm son +0,4 cm: el calado de quilla paralela es T0 ≈ 0,984 m; con el asiento de equilibrio de 8,0 cm por popa el calado en Lw/2 es 0,976 m (Tpp = 1,023 m; Tpr = 0,924 m; A4-179).

Las definiciones se rotulan siempre: T de diseño = calado en Lw/2 con asiento (0,976 m, A4); T de referencia hidrostático = 0,98 m; calado a asiento 0 = 0,984 m (definición distinta, no discrepancia); calado navegacional = 1,282 m; el francobordo usa Tpr. Las diferencias (≈ 1 cm) son menores que las tolerancias del cierre.

En agua dulce (ρ = 1,000, Río de la Plata aguas arriba de la Recalada) el calado a asiento 0 es ≈ 0,995 m (+1,1 cm; A4-177). El calado navegacional de 1,282 m es compatible con el canal de acceso (≈ 1,5 m [EST], margen 0,22 m, a confirmar con cartas del SHN).
### 2.11.1 Calado de diseño previsto
No existe un valor de calado impuesto por la Ordenanza. El calado del proyecto **resulta del cierre de desplazamiento y de la forma del casco**, no de una regresión: la carena modelada da T = 0,976 m a Lw/2 en plena carga y 1,282 m a la punta de la hélice (D = 1,00 m, en su túnel parcial).

Como referencia de orden de magnitud, la regresión T–LOA de la muestra (R² = 0,26, n = 33, σ = 0,21 m; solo referencia, 2.2) da 1,575 m con la misma definición (calado máximo total) y el proyecto queda por debajo (−19 %, −1,4σ); los modelos publicados con hélices tienen ORC 181 1,55 m, Holyhead 15 m 1,30 m, Naiad 17,3 m 1,50 m, BWB 20 WP 1,4 m, BWB 22 WP 1,6–1,75 m y Damen 2205 1,9 m (los dos últimos sin Δ ni Lw en `fuentes/`).

Referido al casco, los modelos tienen T/Lw ≈ 0,052–0,063 [EST: apéndices de 0,55 m] contra 0,050 del proyecto: el valor es el extremo de la familia y no un dato fuera de ella. Se adopta T bajo por la condición somera de Bahía Blanca (margen de ≈ 0,22 m al límite de 1,5 m [EST]). Sus costos son CB = 0,335, GMt ≈ 2,7 m, túnel de hélice (cielo a 0,124 m bajo la flotación de C7) y rocker de 0,34 m: con pantoque paralelo el volumen requerido (44 m³, ≈ 45 t) no cierra, y el volumen se ajustó afinando el pantoque y subiendo la quilla (3.2).

Si C1 o 4.3.3 muestran rolido excesivo, la alternativa evaluada es CB = 0,30 (T de casco 1,10 m, total 1,27 m) con pantoque más angosto, a costa de menor BMt y mayor calado en canal somero.
FIG|entregables/C0/informe/figuras/v14_calado.png|15.5|Calado de diseño y calado navegacional frente a los modelos publicados (la regresión T–LOA es solo referencia / orden de magnitud; v14; entregables/C0/scripts/figuras_c0.py).
### 2.11.2 Centro de gravedad frente a la carena
A T = 0,98 m (referencia, sin túnel): LCB = 8,345 m (0,428 Lw), LCF = 7,846 m, KB = 0,686 m, BMt = 3,755 m, KMt = 4,441 m; con el vacío del túnel: LCB = 8,435 m (0,433 Lw), KB = 0,687 m, BMt = 3,803 m, KMt = 4,490 m (4,622 m con el asiento de equilibrio en plena carga, 2.10). El LCG de la plena carga (8,226 m) queda 0,255 m a popa del LCB de equilibrio (−1,05 % Lw), el de la salida 0,273 m (−1,14 %) y el de la llegada 0,144 m a proa (+1,03 %).

El criterio de trimado es el **asiento estático ≤ 0,5°** (A3-80, ratificado por A4-57; ver 2.12): el criterio previo de ±1 % Lw es interno del equipo, sin fuente normativa [EST], y se conserva como dato informativo. El recorrido del LCG por consumo de combustible es de ≈ 0,47 m (2,4 % Lw) con los tanques a popa (x = 3,84 m), que no se puede reducir sin llevar combustible a proa.
EQ|25|GM_{t} = KM_{t} − KG = 4,622 − 1,798 = **2,82 m** (plena carga; con asiento);   2,69 m sin asiento (4,488 − 1,798);   2,44 m (llegada, con asiento: 4,295 − 1,854)
**KG estándar frente a KG por suma de pesos.** No hay fuente verificada en `fuentes/` para KG/D; los rangos son [EST] de práctica en lanchas rápidas y semiplaneantes (Watson/Parsons y Larsson–Eliasson, no verificados), se usan solo como control y **no se usan para diseñar**: el KG sale de la suma de pesos.
TABLA|KG estándar [EST, solo control] y KG por suma de pesos (D = 2,45 m; T = 0,98 m)
| Método | KG [m] | KG/D | Observación |
|---|---|---|---|
| KG/D = 0,70 (rango 0,60–0,80) [EST] | 1,72 (1,47–1,96) | 0,70 | estimación independiente de orden de magnitud |
| KG/T = 1,6–2,2 [EST] | 1,57–2,16 | – | estimación independiente de orden de magnitud |
| Cierre A4-08 sin arreglo (valor inicial) | 1,65 | 0,67 | grupos con superestructura simple |
| Suma de pesos final v14, plena carga | **1,798** | 0,72 | KG/T 1,81; KG/B 0,29; dentro del rango y +3 % sobre 0,70 D; banda 1,731–1,795 m según el casillaje |
El paso de 1,65 a 1,798 m (+0,12 m, +7 %) se debe a la cabina elevada (piso a z = 2,95 m), el casillaje (1,4 t a z 4,5 m; antes 2,94 t a 3,95 m), las butacas (1,85 t a 3,45 m), el HVAC (0,35 t a 3,30 m), el vidrio del parabrisas (0,30 t a 4,40 m) y el combustible a 1,39 m; la habilitación nueva (0,66 t) queda bajo cubierta, a KG 1,73 m, y no sube el KG; el motor real (+1,10 t a z 1,33 m) lo baja 0,016 m respecto de la v13 (1,787 m).

No es un error del “estándar”: el arreglo es pesado en altura, pero queda 3 % sobre el medio del rango y 10 % bajo su techo. Compatibilidad con la carena: KG − KB = 1,08 m y KMt − KG = 2,48–2,82 m, de modo que el KG no limita la estabilidad (el GMt alto es característico del casco de 6 m de manga, BMt = 3,80 m).

**Piso de cabina a 2,95 m:** los valores v14 ya incluyen el piso a 2,95 m (4.1) en los pesos. La estabilidad completa (superficie libre, criterio aplicable, condición de embarco con prácticos en cubierta, +0,3 m de KG [EST]) es de C1; el GMt (≈ 2,7 m) es **muy alto**, implica rolido rápido y confort reducido. La superficie libre de combustible ocasiona −0,8 cm de GM (despreciable).

## 2.12 Trimado
EQ|26|asiento = Δ·(LCG − LCB) / MTC = 34,40 × (−0,205) / 0,882 = **−8,0 cm** (plena carga: por popa; la corrida completa de A4 con el MTC de la flotación trimada coincide: 7,9–8,0 cm; calados Tpp 1,014 m y Tpr 0,934 m)
Para cerrar el trimado se tomaron dos medidas (A3-30): (a) subir el LCB del casco de 0,415 a 0,430 Lw (reajustando la forma, sin cambiar Δ, CB ni CP apreciablemente) y (b) correr 0,5 m a popa la cabina y todo su grupo (superestructura, habilitación, HVAC, navegación, personas y víveres), a x = 7,5–13,0 m; en v13 se agregó (c) el corrimiento de 0,4 t de fondeo y defensas a x = 16,0 (A3-116, A4-92) y en la v14 se lo lleva a su centro físico x = 18,2 m (+0,026 m de LCG) y los equipos de seguridad se corren de x 15,0 a 16,0 m (+0,008 m; A4 proponía 17,0 m, pero el centroide del pañol E5 no pasa de x ≈ 16,3: A3-193, ratificado por A4); el TAD a x 14,5 queda descartado (cruce de BH4). Sin esos corrimientos el asiento sería +11,5 cm.

No se usó lastre ni tanque de trimado. **Criterio de trimado (A3-80, ratificado en A4-57):** asiento estático ≤ 0,5° por popa y por proa; los valores v14 con C4 v3.1 son 0,24° por popa (plena), 0,25° por popa (salida) y 0,21° por proa (llegada), todos ≤ 0,5° (≈ 17 cm sobre Lw).

El indicador interno LCG − LCB ±1 % Lw (−1,05 / −1,14 / +1,03 %) es un objetivo blando [EST] sin fuente: se supera en plena carga y salida, cuando el vacío del túnel corre el LCB 0,09 m a proa, y A4 lo informa sin que cambie el criterio normativo. El criterio se apoya en F06 (NTUA 1999: trim inicial ±0,5° sin efecto notable) y en F07 (NTUA 2002: por proa 0,8° reduce la resistencia y por popa 0,5° la aumenta, a Fn 0,5–0,9), con el matiz de que F07 dice que el trimado por popa sí cuesta; el asiento por popa de 0,25° queda dentro de la zona sin efecto notable, y la llegada queda por proa, favorable.

El método acotado de resistencia (Lk = Lw) hace a la potencia insensible al LCG; la conclusión es válida pero el contraste con Series 62 o Mercier a 12–16 kn queda pendiente.

## 2.13 Valores finales C0 y conciliación entre agentes
Los Agentes 3 y 4 ratificaron el cierre C0 v14 tras las rondas de debate del Anexo F y del Anexo H (A4-174…181, A3-192…194):
- Δ, T y asiento coinciden con la misma definición de calado;
- el cierre propio de A3 difiere +0,012 m en LCG (8,188 contra 8,176 m) y −0,007 m en KG (1,761 contra 1,768 m) por los centros de rosca del JSON, sin modificar ninguna decisión;
- prima el cierre de A4 (A3-101, A3-118).
El Agente 7 verificó la tabla v14 (V14-01…32) y sus erratas se resolvieron en este informe o se derivaron a A3/A4. Las verificaciones no son independientes en cuanto a datos de entrada (los scripts se importan entre sí) pero sí en el equilibrio y en el cálculo de espesores. Quedan abiertos once puntos [NV/EST] de v14 (2.1.1 y 6).
TABLA|Resumen de características principales finales (valores canónicos C0 v14, 2.1.1)
| Variable | Valor | Origen |
|---|---|---|
| LOA / Lw / B / b / D | 21,00 / 19,50 / 6,00 / 5,45 / 2,45 m | A3-11, A3-19, A3-86 |
| T de diseño (plena carga) / T de referencia / calado navegacional | 0,974 / 0,980 / 1,282 m | A4-33/179, A3-30, A3-192 |
| Δ de diseño / rosca / porte bruto | 34,40 / 28,61 / 5,80 t (salida: 33,98 t; DW 5,37 t); banda de Δ 32,56–36,47 t | A4-178 |
| Casco de aluminio | 12,5 t (banda 10,9–14,3 t [EST]) | A3-84, A4-64 |
| CB / CP / CM / CWP (T = 0,98 m) | 0,335 / 0,712 / 0,471 / 0,726 | A3-30, A3-118 |
| LCB / LCF (T = 0,98 m) | 8,345 m (0,428 Lw) / 7,846 m (0,402 Lw) | A3-30, A3-118 |
| KB / BMt / KMt plena carga (con asiento; a T 0,98 m sin asiento, con túnel: 4,490) / KG / GMt | 0,687 / 3,803 / 4,488 (4,622) / 1,798 / 2,69 (2,82) m | A3-30, A3-192, A4-179 |
| R / PE a 21 kn | 40,3 kN / 436 kW (con el túnel 40,9 kN / 442 kW) [REF] | A4-175 |
| PB,serv / MCR requerida / MCR instalada / V al 90 % MCR | 977 kW / 1 118 kW (banda 1 103–1 130 kW; ±1 % de R por el túnel, referencia / orden de magnitud) / 2 × 551 kW = 1 102 kW [NV] / 23,9 kn (21,8 kn con +15 %) | A4-175/176, A3-85 |
| Hélice, túnel y eje | Ø 1,00 m, 5 palas, Ae/A0 0,90, P/D 1,076, 770 rpm (η_{o} 0,687 [REF]); túnel parcial d/D 4 %, α 12°, largo 2,99 m, vacío 0,429 m³; ejes paralelos y = ±1,10 m; ε 7,33°; ψ 11,32°; huelgo punta–techo 0,042 m; cielo 0,124 m bajo C7; caja motor-reductor con base z 0,70 m (+0,03 m) | A3-59, A3-89, A3-187…192, A4-175 |
| Combustible útil / consumo / autonomía | 4 315 L (3,67 t) / 247 L/h = 11,77 L/MN (±30 %, referencia / orden de magnitud) / 367 MN (306 MN con reserva del 20 %; reserva real 22,3 %; cumple por +1,9 %) | A4-35/53/176 |
| TPC / MTC | 0,764 t/cm / 0,882 t·m/cm | A3-30 |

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
| Referencias para coeficientes | longitud 19,50 m (Lpp); calado de referencia 0,98 m (el calado de diseño en plena carga es 0,976 m en Lw/2 con asiento); densidad 1,025 (mar) y 1,000 (dulce); coeficientes sobre Lw y bwl |
EQ|27|L_{reglas} = 0,96 · L_{85} = 0,96 × 20,40 = **19,58 m**   (L_{85}: eslora en la flotación al 85 % de D, z = 2,083 m)
Estas referencias son las que se cargarán en *Data > Frame of Reference* y *Data > Coefficients* de Maxsurf Modeler; la intersección de la roda con la flotación de diseño define la perpendicular de proa y el espejo, la de popa, según la consigna.

**Paquete del modelo (`entregables/C0/modelo/`).** Los pasos detallados están en `modelo/LEEME.md`; en resumen:
- (1) importar `casco/casco_3d.dxf` (metros) como curvas y construir el casco por paneles de aristas vivas (quilla, pantoque y trancanil);
- (2) *Frame of Reference*: perpendicular de popa en x = 0,000 m (espejo en la flotación), perpendicular de proa en x = 19,500 m y línea base en z = 0,000 m;
- (3) *Coefficients*: longitud 19,50 m y calado 0,98 m;
- (4) contrastar con `casco/hidrostaticas_mar_1025.csv` (∇ 33,71 m³; LCB 8,345 m; KMt 4,441 m a T = 0,98 m);
- (5) en Maxsurf Stability importar `tanques/tanques_espacios_3d.dxf` (una capa `TQ_*` por tanque, sólidos recortados por el casco) o crear cajas con los límites de `tanques/tanques_maxsurf.csv`, cargar densidades y permeabilidades (0,97 factor estructural, llenado 98 %) y las condiciones de carga de `tanques/condiciones_carga_c04.csv`.

## 3.2 Descripción de las formas
Casco monocasco de pantoques duros en V, de aluminio, con cubierta corrida sin borda. **Curvas guía:** quilla/roda con 0,34 m de elevación (rocker) en el espejo, recta hasta x ≈ 8,1 m y luego ascendente hasta Ppr, con caída de roda de unos 23°; pantoque en planta con máximo de 2,725 m de semimanga (b = 5,45 m), que se cierra hacia proa desde 0,30 Lw; pantoque en altura derivado del deadrise (zc = zk + hc·tanβ), de modo que la geometría es consistente.

**Deadrise** β: 16° en el espejo, 18° a 0,25 Lw, 19,1° en el CG, 20° en la sección media, 27° a 0,75 Lw, **52° a 0,95 Lw y 62° en la roda (astilla de proa P1; antes 38° y 48°)**. **Cubierta:** trancanil con arrufo (2,55 m en el espejo, 2,45 m mínimo en x = 9,75 m, 3,05 m en Ppr, 3,40 m en la roda), combado 0,06 m, línea de margen continua y sin borda (regala 100 mm).

**Sección:** fondo en V y costado con abanico creciente hacia proa; espejo plano inclinado 4°. Cuadernas cada 0,5 m (#0 a #41).

**Astilla de proa P1 y casco regenerado.** A partir del contraste con la serie NTUA (3.5) se aplicó la variante P1, que sube la astilla de proa (a 52° y 62°, en línea con los 55–70° de la serie) y reduce el golpeteo y mejora la entrada, casi sin costo: el casco se reajustó entonces (`c03_ajuste.py`; cifras de la etapa P1, anteriores a p_c 1,3, que luego afinó la entrada) para conservar Δ = 34,88 t a T = 0,98 m y LCB = 0,430 Lw, con lo que el punto de arranque de la quilla elevada pasó de x = 7,08 a 8,14 m y el rocker de 0,338 a 0,342 m. Efecto: KMt 4,693 → 4,668 m, KB 0,691 → 0,688 m, BMt 4,002 → 3,980 m, CWP 0,752 → 0,744, Awp 77,6 → 76,7 m², superficie mojada 84,1 → 83,7 m², LCF 0,413 → 0,408 Lw, MTC 0,951 → 0,907 t·m/cm; CB, CP y CM sin cambio relevante; la potencia no cambia porque Savitsky usa b y β en el CG, no la astilla de proa. El casco regenerado (`calculos/agente3/salida_c03/`) es el de los planos y del paquete `modelo/`.

**Restricción de forma y su costo.** Con pantoque paralelo en toda la eslora el volumen sería 44 m³ a T = 0,98 m (Δ ≈ 45 t); para cerrar Δ ≈ 33–35 t fue necesario cerrar el pantoque en planta desde 0,30 Lw y levantar la quilla en el espejo (rocker). Es una solución de ajuste de volumen y no un casco optimizado en resistencia; se debe validar con Savitsky/CFD en C2.

La forma es preliminar, de rectas por sección (sin superficie NURBS, spray rails ni skeg); la superficie del DXF es de líneas y se importa a Maxsurf o Rhino como curvas para generar la superficie.
FIG|calculos/agente3/salida_c03/plano_lineas_c03.png|12.5|Plano de cuadernas, perfil y planta del casco con astilla de proa P1 (figura de verificación del modelo; los planos formales en DXF/PDF están en entregables/C0/planos/). Fuente: calculos/agente3/salida_c03.

### 3.2.1 Casco de referencia de la alumna (“casco de Ana”): qué se adoptó y qué no
La alumna aportó un modelo Maxsurf propio de una lancha de 21 m (archivo IGES, `contexto/material_ana/`; lectura en A3-110: unidades m, x + proa, y con estribor negativo —se invierte a la convención del proyecto—, línea base z = 0, 16 caras recortadas, **sin cubierta modelada**: trancanil plano a z = 2,80 m).

Se lo analizó como **casco de referencia**, no como casco de diseño (A3-110…113, ratificado por A4-90 y A4-93; `calculos/agente3/salida_c08/`). A igual desplazamiento (Δ = 34,67 t, ρ = 1,025, asiento 0; condición de comparación de esa etapa, previa a los cierres v13 y v14) las hidrostáticas son:
TABLA|Casco de Ana contra el casco del proyecto a igual Δ (calculos/agente3/salida_c08/resumen_c08.txt; los valores del casco del proyecto son los de la etapa de comparación, con p_c 1,6, y no los vigentes v14 de 2.1.1)
| Magnitud | Casco de Ana (T 1,035 m) | Casco del proyecto en la comparación (T 0,977 m) |
|---|---|---|
| ∇ / Δ | 33,84 m³ / 34,69 t | 33,83 m³ / 34,67 t |
| Lw (Ppp–roda) | 20,90 m | 19,49 m |
| BWL / B máx. / b de pantoque | 4,06 / 4,53 / 3,95 m | 5,27 / 6,00 / 5,45 m |
| LCB desde Ppp (/Lw) | 8,69 m (0,416) | 8,39 m (0,430) |
| KB / BMt / KMt | 0,727 / 2,05 / 2,78 m | 0,686 / 3,98 / 4,66 m |
| Awp / LCF (/Lw) | 63,7 m² / 8,62 m (0,412) | 76,5 m² / 7,96 m (0,408) |
| CB / CP / CM / CWP | 0,385 / 0,702 / 0,549 / 0,751 | 0,337 / 0,710 / 0,474 / 0,745 |
| Superficie mojada (sin espejo) | 81,0 m² | 83,5 m² |
| A_T/A_X; rocker en el espejo | 0,60; 0,45 m | 0,58; 0,34 m |
| Semiángulo de entrada (secante 0,6 Lw / tangente) | 12,6° / 12,2° | 15,5° / 19,3° |
| Astilla x/Lw 0 / 0,25 / 0,5 / 0,75 / 0,9 | 10 / 13 / 20 / 40 / 68° | 16 / 18 / 20 / 27 / 45° |
| Quilla bajo la flotación a x/Lw 0,9 / 0,95 | 1,03 / 1,03 m (quilla recta hasta la roda) | 0,60 / 0,36 m |
FIG|calculos/agente3/salida_c08/comparacion_cascos_c08.png|14|Comparación del casco de Ana (rojo) con el casco del proyecto (azul) en la etapa de comparación: perfil de quilla y pantoque, planta y cuadernas. Fuente: calculos/agente3/salida_c08/ (c08_casco_ana.py).
**Verificaciones normativas del casco de Ana.** Lw/∇^{1/3} = 6,46 (> 4,2, cumple) y v/√Lw = 4,59 (> 4, cumple), pero **Lw/b = 5,14 con la manga de flotación (5,30 con la de pantoque) no cumple 3 < Lw/b < 5** (4.3.1.3; el casco del proyecto da 3,70), y el francobordo de proa a media carga es 2,80 − 1,010 = 1 790 mm < 75·Lw + 230 = 1 797 mm (no cumple por 7 mm, sin arrufo ni cubierta modelada; el del proyecto: 2 091 mm).

Conclusión (A3-112): el casco de Ana, tal cual, no cumple la Ordenanza 4-17; su manga de 4,5 m con Lw de 20,9 m es la de una lancha de 19–20 m con 1,7 m más de eslora.

**Resistencia indicativa y límites.** Con Mercier–Savitsky (Fn∇ 1,92; ±30 %, **referencia / orden de magnitud**) R_T/Δ es 0,087 para Ana contra 0,093–0,098 para el proyecto (−6 a −12 %), pero Z = ∇/B³ = 0,50 queda **fuera del rango de la tabla** (el del proyecto, 0,23): es extrapolación y no se usa como valor.

La ventaja plausible es el semiángulo de entrada menor (12,6° contra 15,5–19,3°; el NPL ensayó 11° con astilla de 12° en el espejo). En la serie NTUA (F08) la aceleración de proa es ≈ 3 veces la del CG y no se detectó *slamming* por astilla profunda en proa; el efecto de la V profunda no se cuantifica porque F08 no cubre Fn 0,78.

Con los centros de la etapa previa a v13 (v12) el casco de Ana daría GMt = 0,92 m contra 2,80 m del proyecto y un asiento de +19,7 cm por popa (+5,0 cm el proyecto).

**Adoptado (una sola cosa).** **Entrada más fina con p_c = 1,3** (exponente del cierre del pantoque en planta): baja el semiángulo de entrada de 15,5° a 14,5° (secante), con costos medidos con `casco.py` (A3-113, variante A de `variante_proa_c08.txt`): T +5 mm, LCB −45 mm (0,430 → 0,428 Lw), KMt −0,22 m (4,664 → 4,444 m), Awp −2 m², S −1,4 m².

Se adopta porque **no tiene costo apreciable**, el KMt sigue > 4,4 m y, con el casillaje de 1,4 t (A3-115, A4-91), mantiene el trimado dentro de ≤ 0,5° (asiento 7,3 cm por popa con fondeo a x 16,0; A4-93). **No se le da crédito de resistencia**: el Savitsky acotado no ve la forma de proa (A4-93); el efecto estimado es de 0 a −3 % ± mayor y queda como orden de magnitud.

Se verificó que los tanques de agua conservan su volumen geométrico (210 / 126 / 105 L), que el pañol de proa pierde 1 % (2,64 m³; chaflán de fondo desde x 16,35) y que la caja de cadenas se reduce a x ≤ 18,6 m en |y| ≤ 0,5 m (A3-119/120).

**No adoptado, y por qué.**
- **V profunda a proa** (β 33° a 0,75 Lw y 58° a 0,95 Lw; variantes C/D/F de A3-113 y A4-93): corrige el LCB (−0,31 m, 0,414 Lw), pero con el casillaje de 1,4 t el trimado ya cierra sin ella (asiento ≤ 0,5°, A4-93); sus beneficios (menor *slamming*, ≈ −20–25 % [EST] sin fuente; resistencia 0 a −3 %) son cualitativos y sus costos son medibles: T +30 mm, los tanques TAD/TAN/TAG pierden 4 / 19 / 20 % de volumen, el pañol E5 −7 % y cambia el CP. Queda como **propuesta separada para la alumna** (variante F, β 30/55°: LCG − LCB −0,16 % Lw, asiento +1,8 cm, KMt 4,46 m; o D, por proa, +0,58 % Lw), sin crédito de resistencia ni de aceleración en los valores canónicos.
- **Manga de 4,5 m (L/B 5,14):** incumple 4.3.1.3 (Lw/b > 5), da GMt ≈ 0,5–0,9 m y 2,5° de escora con 8 personas en una banda, y con semimanga de 2,0 m a z 1,0 m no entran las 11 personas en E4 y cabina (A3-113, A4-90).
- **Quilla recta hasta la roda** (quilla 1,03 m bajo la flotación a x/Lw 0,9–0,95 contra 0,36–0,60 m): empeora la maniobra, la varada y el espacio de la hélice (Blount, F17), y no hay ganancia verificable.
- **Puntal plano de 2,80 m sin arrufo:** +0,35 m de obra muerta (más KG y viento), francobordo de proa de 1 790 mm que no cumple 4.3.1.2 y cubierta sin la pendiente que seca la proa.
- **Rocker de 0,45 m con astilla de 10° en el espejo:** espejo más sumergido y menos astilla que los 12° del NPL y los 16° del proyecto: más *slamming* a popa. (Queda pendiente consultar a la alumna si el rocker del IGES responde a un túnel; no afecta el cierre.)
Lo que ya se comparte con el casco de Ana: A_T/A_X ≈ 0,6, CB entre 0,34 y 0,39 y LCF ≈ 0,41 Lw. Nota de método: la lectura del IGES por A3 reproduce la hidrostática del archivo con ±0,3 % de incertidumbre de malla; la verificación con Maxsurf queda a cargo de la alumna.

## 3.3 Hidrostáticas
A la flotación de referencia (T = 0,98 m, ρ = 1,025, asiento 0, sin apéndices) el casco **sin el vacío del túnel** tiene ∇ = 33,71 m³, Δ = 34,55 t, LCB = 8,345 m (0,428 Lw), KB = 0,686 m, BMt = 3,755 m, KMt = 4,441 m, Awp = 74,5 m², LCF = 7,846 m (0,402 Lw), TPC = 0,764 t/cm, MTC = 0,882 t·m/cm y superficie mojada 82,0 m² (sin espejo). **Con el vacío de los dos túneles de hélice (0,429 m³ = 1,27 % de ∇, centroide x 1,31 m, z 0,64 m; v14)** la misma flotación da ∇ = 33,28 m³, Δ = 34,11 t, LCB = 8,435 m (0,433 Lw; +0,091 m a proa), KB = 0,687 m, BMt = 3,803 m, KMt = 4,490 m (4,622 m con el asiento de equilibrio de la condición de diseño, 2.10); LCF, Awp, TPC y MTC no cambian (el vacío está bajo la flotación). La tabla del Anexo B es la **con túnel** (vigente); la v13 sin túnel se conserva en `casco/hidrostaticas_*_sin_tunel.csv` del cálculo de A3.

El volumen de los apéndices (skeg, bocinas, timones; 0,3–0,5 m³ [EST]) no está incluido: bajaría el calado 0,5–1,5 cm (se evalúa en C1). La tabla completa por calado figura en el Anexo B.

### 3.3.1 Túnel de hélice en el casco (v14)
El casco (offsets, `casco_params.json`) **no cambia en v14**: el túnel es un vacío local restado de la superficie (`CascoTunel`, A3-187), con la geometría de 2.8.3: sección circular de D_t = 1,08 m (d/D 4 %) con el centro en y = ±1,10 m y z = 0,2299 m, recortada por el fondo en V (cielo z = 0,770 m); tramo pleno hasta x = 1,85 m y rampa de α = 12° hasta cortar el fondo en x = 2,99 m (largo total 2,99 m; rampa 1,14 m); área de planta 3,98 m² y de fondo 4,16 m² por túnel. Las secciones del vacío (535 puntos por cuaderna, área 0,063 m² en x = 0,05 m) están en `calculos/agente3/salida_c03/tunel_secciones_v14.csv`, y el casco con la capa TUNEL en el DXF 3D (`modelo/casco/casco_3d.dxf`) y en el IGES (`modelo/casco/casco_C0_v14.igs`, ver `LEEME_IGES.md`). Efectos sobre la carena: −0,429 m³ (−0,44 t a T 0,98 m), LCB +0,091 m, BMt +0,048 m; el espejo, la forma de popa y los coeficientes de fineza (CB, CP, CM, CWP) se informan para el casco sin el vacío. El túnel se dibuja en el plano de líneas (C0-PL-01) en perfil, planta y cuadernas.
FIG|calculos/agente3/salida_c03/curvas_hidrostaticas_c03.png|13|Curvas hidrostáticas del casco con P1 y p_c 1,3 (T = 0,30 a 1,40 m, agua de mar). Fuente: calculos/agente3/salida_c03/hidrostaticas_mar_1025.csv.

## 3.4 Comparación con los objetivos
TABLA|Forma lograda contra objetivos de la sección 2 (v14)
| Magnitud | Objetivo (cierre por pesos) | Forma lograda | Diferencia |
|---|---|---|---|
| Δ a T = 0,98 m (referencia, sin asiento) | 34,88 t (cierre A4-08, base de la forma con p_c 1,6) | 34,55 t (p_c 1,3, A3-118) | −0,9 % |
| Δ de diseño (plena carga, T = 0,976 m con asiento) | 34,40 t (cierre v14, A4-178) | 34,11 t a T = 0,98 m con túnel; plena carga a T0 0,984 m sin asiento (calado en Lw/2 0,976 m con asiento 8,0 cm) | 0 (la forma no se rehace: −0,4 % con túnel, −0,5 % con el T de 0,98 m; dentro del umbral de ±5 % de A3) |
| LCB | 0,430 Lw (ajuste de trimado) | 0,428 Lw (8,345 m; p_c 1,3) | −0,002 Lw |
| T de casco (referencia) | 0,98 m (mar) | 0,98 m | 0 |
| Lw/∇^{1/3} | > 4,2 | 6,04 (referencia y plena carga) | cumple |
| Lw/b | 3 a 5 | 3,70 (bwl) / 3,58 (b) | cumple |
| fb en Ppr a media carga | ≥ 1 692 mm | 2 105 mm | cumple |
| Cubierta continua sin borda | sí | sí (regala 100 mm) | cumple |
| Verificaciones geométricas | hd ≥ hc, zc ≤ zd, pantoque fuera del agua desde x ≈ 17 m | cumplen | – |
Las referencias del modelo (perpendiculares, línea base, longitud de coeficientes) son las mismas de la sección 2, de modo que los coeficientes y posiciones de centros son compatibles con los de C0, como exige la consigna.

Los planos formales de líneas (C0-PL-01, A2, escala 1:50) son `entregables/C0/planos/C0_plano_lineas.dxf` y `.pdf` (vectorial); las vistas siguientes son recortes del PNG de 220 dpi (`C0_plano_lineas.png`). El casco es de pantoques duros con 3 puntos por sección (quilla, pantoque, trancanil); la tabla completa de offsets cada 0,5 m está en `modelo/casco/offsets_semimangas.csv` y `offsets_puntos.csv`.
APAISADO
VISTA|entregables/C0/planos/vistas/C0_plano_lineas_perfil_planta.png|Plano de líneas C0-PL-01: perfil (buttocks y líneas de agua) y semi-planta. Vista recortada; ver C0_plano_lineas.pdf.
VISTA|entregables/C0/planos/vistas/C0_plano_lineas_cuadernas.png|Plano de líneas C0-PL-01: plano de cuadernas (popa a la izquierda, proa a la derecha), casco con astilla de proa P1.
VISTA|entregables/C0/planos/vistas/C0_plano_lineas_offsets_datos.png|Plano de líneas C0-PL-01: tabla de offsets (cada 2 m), datos de forma v14 y leyenda.
VERTICAL

## 3.5 Contraste de las formas con la serie NTUA y con los modelos
La serie NTUA de doble pantoque [14] (F06–F08) permite verificar contra datos experimentales parte de lo que antes eran rangos estimados. **Dónde cae el casco (A3-N01):** Fn_L = 0,78 está dentro del rango de la serie (0,50–0,90), pero hay extrapolación leve en dos ejes: CDL = 4,55 con el volumen de referencia (4,33 en plena carga) frente a 4,23 como máximo, y L/B = 3,85 con b = 5,45 m (3,50 con B = 6,00 m) frente a 4,00 como mínimo; Lw/bwl = 3,70 frente a 4,29 como mínimo.

No hay C_R de la serie para nuestro punto (los C_R están solo en gráficos, ±3–4 % de lectura); el contraste de resistencia es el de 2.8.2. Con los BWB: L/B = 3,38 (20 WP) y 3,44 (22 WP) contra 3,50 adoptado, es decir, el casco del proyecto es tan corto y ancho como los modelos comerciales.
TABLA|Coeficientes del casco contra la serie NTUA (A3-N02; ρ supuesto 1 000 kg/m³ para la CB de la serie)
| Coeficiente | Nuestro casco (P1, p_c 1,3) | Serie NTUA (CDL 3,00–4,23, L/B 4,00–5,50) | Lectura |
|---|---|---|---|
| CB | 0,335 | 0,34–0,51 | apenas bajo el borde inferior: a igual CDL, Lw/bwl menor da CB menor |
| LCB / Lw | 0,428 | 0,355–0,371 (media = Lwl/2) o 0,396–0,399 (media = LOA/2) | la serie lo tiene 3–7 % Lw más a popa: no respalda adelantar el LCB |
| Lw/bwl | 3,70 | 4,29–5,93 | 14 % bajo el mínimo de la serie |
| bwl/T | 5,37 | 3,5–6,1 | dentro |
| S/√(∇·Lw) | 3,20 | 2,7–3,3 | dentro (alto: poco refinado) |
| Astilla β(x/L) | 16° (0) – 18° (0,25) – 20° (0,5) – 27° (0,75) – 52° (0,95) – 62° (roda) | 10° (0) – 15° (0,25) – 22° (0,5) – 28° (0,7) – ≈ 55° (proa) | coincide desde la sección media; con P1 la proa queda en el rango de la serie (antes −15°) |
| CP, CM, CWP | 0,712 / 0,471 / 0,726 | no publicados | siguen [EST] |
**¿Segundo pantoque? No (A3-N03).** En la Fig. 6 de F07 (CDL 3,00, L/B 5,5, Fn 0,78) R_T/Δ ≈ 0,108 para el doble pantoque contra ≈ 0,113–0,118 para Series 62 y Deep-V con tiras de pantoque: ventaja de 4–8 %, que los autores atribuyen a la popa de espejo ancha y no al segundo pantoque; el casco del proyecto ya tiene espejo ancho (hc_tr = 0,96 hc_max) y su R/Δ de Savitsky, 0,119, está en el orden de la serie.

La ganancia máxima trasladable, ≈ 6 % de la potencia de servicio, queda dentro de la incertidumbre del método (±15–20 %); con tiras de pantoque la ventaja del doble pantoque desaparece en parte; los papers no cuantifican ventaja en aceleraciones; y el cambio exigiría rehacer líneas, offsets e hidrostáticas (+0,2–0,4 t de refuerzos [EST]) para quedar igualmente fuera de la serie en CDL y L/B. Se mantiene el pantoque simple.

Los spray rails (tiras de pantoque) se descartaron en esta etapa (A3-79, A4-54): su efecto no se incluye en la resistencia, el consumo ni la autonomía, y se deja como nota para C2.
TABLA|Variantes de forma evaluadas (A3-N04, sobre la base anterior con p_c 1,6, y A3-113 para p_c 1,3; T = 0,98 m, ρ = 1,025)
| Variante | Δ a T 0,98 m | LCB/Lw | CB / CM / CWP | KMt | Decisión |
|---|---|---|---|---|---|
| Base | 34,88 t | 0,430 | 0,337 / 0,474 / 0,752 | 4,693 | – |
| **P1: astilla de proa 52° a 0,95 Lw y 62° en la roda** | −0,37 t (−1,1 %) | 0,4247 | 0,333 / 0,474 / 0,741 | 4,725 | **aplicada** (el reajuste de A3-35 recupera Δ y LCB) |
| P2: astilla en la sección media 23° | −2,56 t | 0,426 | 0,340 / 0,445 / 0,781 | 4,492 | descartada (−0,2 m de KMt; CM bajo el rango) |
| P3: astilla en el espejo 12° | +2,51 t | 0,412 | 0,349 / 0,458 / 0,754 | 5,186 | descartada (Δ +2,5 t, menos astilla a popa = más golpeteo) |
| P4 (arreglo): adelantar el LCG 0,2–0,3 m | – | – | – | – | no adoptada: el trimado se resuelve con el asiento ≤ 0,5° (A4-28, A4-57) |
| **p_c 1,3 (entrada más fina, vigente desde v13; A3-113, A4-93)** | 34,55 t (−0,33 t) | 0,428 | 0,335 / 0,471 / 0,726 | 4,441 | **aplicada** (casco vigente; la V profunda del casco de Ana no, 3.2) |
**Aceleración en el puesto de mando: riesgo abierto (4.3.3.2).** Con los RAO de aceleración de F08 (Fn 0,34, CDL 4,23, olas regulares) y un espectro de Bretschneider, la aceleración vertical RMS a 10,6–14,1 kn (60–80 % de la velocidad mínima de 17,66 kn) sería de 0,27 g en el LCG (x = 0,42 Lw) y de 0,36–0,43 g a 0,55–0,65 Lw, con incertidumbre ±40 % (lectura de gráficos, ola regular a espectro lineal).

El límite de 0,275 g de la Ordenanza solo se cumple cerca del LCG y con períodos largos; la cabina está a 0,38–0,67 Lw. Como el proyecto cumple el Agregado 2 (21 m, 14 kn), el procedimiento de 4.3.3 no es obligatorio, pero el riesgo queda declarado: se mitiga con la astilla alta de proa (P1), ubicando el puesto de mando en la mitad de popa de la cabina, y se verificará con un programa de comportamiento en olas en C1–C3 (la fórmula de Savitsky–Brown no está en `fuentes/`).


# 4. Arreglo general

## 4.1 Disposición general, niveles y subdivisión
El arreglo se basa en el ORC 181 (cabina única, motores en sala central, auxiliares y gobierno a popa) con la cabina desplazada hacia proa para liberar la cubierta de popa de embarco y permitir la extracción de los motores por partes a través de un parche de cubierta abulonado de 2,20 × 1,30 m (x 5,30–7,50 m), práctica respaldada por el Defiant 64 (A3-83, A4-60). En la v14 los ejes son paralelos a crujía (y = ±1,10 m), las hélices quedan en túneles parciales bajo E1 (x ≤ 3,0 m) y el motor real D16 MH + ZF 2050 A se eleva 0,03 m (A3-192).

Quedan una cubierta de embarco de popa de 39,4 m² (7,0 m de largo, hasta la cabina en x = 7,5 m) y una de proa de 25,3 m² (24,3 m² netos de la balsa, 6,5 m), ambas corridas, sin borda, sin obstáculos y con pasillos laterales ≥ 1,23 m (≥ 700 mm, 4.4.2.3). El arreglo se corrigió tras la auditoría normativa (4.3), y se agregaron alojamiento, toilette y cocina, estos tres últimos bajo cubierta en el local E4 (4.2; A3-104). Los planos formales son el arreglo general C0-AG-01 y los cortes C0-AG-02 (figuras al final de 4.6).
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
| E1 local de servomotor y timones | 0,0–2,0 | 1,00 | 2 servos hidráulicos independientes (y ±0,85…1,65 m) sobre los vástagos de timón (y = ±1,10 m), 2 túneles de hélice bajo el piso (cielo z 0,770), escotilla de cubierta ESC_POP; BH1 recortado por los túneles con pasaje de eje a z 0,32 m |
| E2 auxiliares y combustible | 2,0–5,5 | 0,90 | tanques laterales de combustible (x 2,5–5,15 m; |y| = 1,87…3,20 m), sin grupo electrógeno (A4-29, A4-58), 4 baterías en 2 cajas (2 por banda, 2 por motor) fuera del local del motor (4.9.7), tableros (TAB, x 2,64–3,45 m, 0,10 m de la caja de aceite sucio, A3-100), aceite, CO₂; dos escotillas de escape (ESC_AUX en x 5,30 m y ESC_AUX2) |
| E3 sala de máquinas | 5,5–10,0 | 0,70 | 2 motores Volvo Penta D16 MH con reductor angular ZF 2050 A en caja de base z = 0,70 m (+0,03 m; x 6,5–9,0 m, |y| 0,55–1,65 m, ejes paralelos en y = ±1,10 m), pasillo central 1,10 m, 1,0 m libres a proa y a popa de los motores (BH3 y BH2; BH2 con pasaje de ejes a z 0,77 m y prensaestopas); escape ESC_E3 y escala ESC_SM a cabina (rebatible hacia proa contra el trunk en modo servicio, A3-96) |
| E4 alojamiento y servicios (bajo cabina) | 10,0–14,0 | 0,36 (pasillo central rebajado; solado del toilette 0,52) | 2 cuchetas de 2,00 × 0,75 m (x 10,2–12,2 m, base z = 1,00 m); tanques TAD (estribor, x 10,3–11,1 m), TAG (estribor, x 11,2–12,0 m) y TAN (babor, x 11,2–12,0 m) bajo las cuchetas; **cocina a estribor (x 12,55–13,90 m) y toilette a babor (x 12,50–13,90 m)** a proa de las cuchetas; pañoles laterales eliminados (estiba pasada a E5); escala ESC_ALOJ a cabina (rellano de 0,60 m compartido con ESC_SM) y escape ESC_EMERG (x 13,25–13,95 m) |
| E5 pañol de proa | 14,0–18,0 | 1,00 | estachas, defensas, repuestos y la estiba de los pañoles de E4 (módulos x 14,2–17,8 m); con p_c 1,3 la esquina inferior exterior se corta con un chaflán desde x = 16,35 m (2,64 m³, −1 %) |
| E6 pique y caja de cadenas | 18,0–20,89 | 1,40 | caja de cadenas (|y| ≤ 0,5 m hasta x = 18,6 m y nicho de |y| ≤ 0,37 m hasta x = 19,0 m; molinete en cubierta x = 19,3 m), pique de colisión; fondeo y defensas (0,4 t) estibados a x = 16,0 m |
| Cabina/timonera | 7,5–13,0 | 2,95 | piso único, cielorraso 4,95 m, altura libre 2,00 m, techo 5,05 m; solo 11 butacas, consola y pasillos: el vestíbulo de popa (x 7,5–8,4 m) queda libre (0,90 m) desde A3-104 |
**Niveles de piso:** plan de sala de máquinas z = 0,70 m (sentina bajo plancha); alojamiento z = 0,36 m en el pasillo central (cuchetas con base en z = 1,00 m); locales de popa 0,90–1,00 m; cubierta principal corrida z = 2,45–3,05 m (según arrufo); piso único de cabina/timonera z = 2,95 m; cielorraso z = 4,95 m; cubierta de señales (techo) z = 5,05 m; mástil abatible (x = 8,30 m, Ø 0,19 m (C4 v3), 0,30 m a popa de la brazola de S_TECHO) hasta z = 9,25 m (8,28 m sobre la flotación); tubo de Al Ø193,7 × 5 mm sin riostras, luz de tope a 6,70 m sobre la cubierta (C4.2, A3-222).

**Umbral de cabina:** con el piso a 2,95 m el umbral de las puertas exteriores es de 494 mm en la puerta de crujía de popa (x = 7,5 m) y 484 mm en las puertas laterales (x = 10,55 m), ≥ 450 mm (Ord. 4.5, navegación marítima y Río de la Plata exterior), con margen de 34–44 mm.

El desnivel se salva con un único paso al nivel del umbral, con dos agarraderas verticales de 0,40 m a cada lado de cada puerta, barra en el marco y umbral antideslizante (4.4.2.2) [EST], sin peldaños exteriores, para mantener la cubierta corrida (4.4.2.1): el umbral pertenece a la puerta del casillaje y no a la cubierta de embarco, que es continua en x = 0–7,0 m y 13,5–20 m.

**Cabina y timonera:** x = 7,5–13,0 m (5,5 m), manga exterior 3,2 m, 11 butacas de 450 × 620 mm (8 prácticos P1–P8 en dos filas de 4: 2 + pasillo + 2; 3 tripulantes T1–T3 en la fila delantera, reubicados para liberar la abertura de ESC_ALOJ: T1 y = +1,175 m, T2 −0,70 m, T3 −1,15 m) con la fila 1 corrida 0,10 m a popa (A3-96; respaldo en x = 8,40 m; fila 2 en x = 9,52 m): paso de 1,12 m (620 mm de ocupación + 500 mm de huelgo entre filas; ≥ 400 mm, 4.6.2.1), por el que P1 y P4 entran con 0,51 m (de perfil) y P2/P3, P5–P8 con 0,64 m (A3-96).

Pasillo central 0,70 m = ancho de puertas; pasillo transversal 0,71 m; entre tripulantes 0,70 m con la escotilla abierta (1,43 m cerrada); frente a la consola 0,73 m.

**Parabrisas (A3-63, A3-78, A3-79):** inclinado 15° respecto de la vertical con el tope hacia proa (A.708(17) 4.2: 10–25°; base x = 13,00 m z = 3,80 m, tope x = 13,31 m z = 4,95 m), 3 paños con montantes ≤ 0,10 m, vidrio laminado 12+12 mm [EST: el 8+8 no equivale al espesor equivalente de 15,7 mm; masa +0,30 t incluida en el cierre], visera de 0,31 m que no invade el área de embarco de proa (límite x = 13,5 m), ojos del patrón a 11,5° bajo el borde superior (≥ 10°); sin spray rails.

**Visibilidad (4.6.1):** patrón en estrado de 0,30 m, ojos a z = 4,50 m; altura mínima visible sobre cubierta a proa 0,55 m en x = 14 m y a popa 1,25 m en x = 7 m; se ven cabeza y torso de las personas de pie en toda el área de embarco de proa y de popa, reforzado con cámara de popa y ventanas laterales bajas (cálculo geométrico simple, no ensayo).

**Puesto de reunión:** 3,90 m² a babor (x = 14–16 m), junto a la balsa de 12 personas con zafa hidrostática, a ≥ 5,5 m de los motores y tanques (4.6.2.10).

## 4.2 Habitabilidad y balance eléctrico preliminar
Por decisión de la alumna el arreglo incluye alojamiento para descanso, toilette y cocina (A3-36/37/38, A4-26/29); desde la v12 y vigente en la v14, por pedido de la alumna del 5 de diciembre de 2026, **la cocina y el toilette pasan de la cabina a E4, bajo cubierta, junto a las cuchetas** (A3-104…108, ratificado por A4-76), y la cabina queda solo con las 11 butacas, la consola y los pasillos.

El efecto en el cierre es de Δ +0,095 t, LCG +0,037 m y KG −0,014 m, con escora estática de +0,15° a estribor con TAD y TAG llenos (A3-108). La 4-17 solo da 4.8.3 (alojamiento), 4.6.2.x (cabina y salidas) y 4.6.3 (sanitarios): no fija dimensiones de cuchetas ni de cocinas, por lo que los valores son criterios de proyecto [EST], con MLC 2006 A3.1 e ISO 9094 como orientación (no aplicables a una lancha de este tamaño; no están en `fuentes/`).

**Dos cuchetas (A3-36).** Una por banda en el local E4 (x 10,2–12,2 m, entre BH3 y BH4), con la cabecera a proa.

Es el espacio bajo cubierta más cercano al LCG que cumple 4.8.3 (no hay motores ni tanques de combustible debajo: motores en x 6,5–9,0 m, combustible en x 2,5–5,15 m, y BH3 en x = 10,0 m entre ambos); a proa de x = 12,2 m la aceleración vertical crece (3.5) y la proa (E5, E6) tiene altura libre menor que 1,6 m. Colchón de 2,00 × 0,75 m (criterio de la alumna ≥ 1,90 × 0,70 m; MLC A3.1 pide 198 × 80 cm para buques ≥ 200 GT, no aplicable), base a z = 1,00 m, tope a 1,10 m, altura libre sobre el colchón 1,26 m (≥ 0,75 m para sentarse [EST]); la semimanga interior del casco a z = 1,10 m es 1,99 m y el colchón llega a y = 1,30 m. Cada cucheta tiene 2 peldaños abatibles (z 0,60 y 0,85 m, 0,40 m de ancho; saltos de 0,24 / 0,25 / 0,25 m) y un asa vertical en la cabecera (A3-109).

Pasillo central rebajado de 1,10 m de ancho con piso a z = 0,36 m y altura libre neta de 2,00–2,145 m. Ventilación forzada: 8 renovaciones/h sobre 27,1 m³ netos = 217 m³/h (mínimo de 120 m³/h para 4 personas: 2 durmientes, cocinero y usuario del toilette [EST]), con extractor de 12/24 V, rejillas a nivel de cucheta y descarga por hongos al techo de cabina.

La cabecera de popa queda a 1,7 m del motor: aislación A-0 [EST] en BH3 y ruido en cucheta a verificar (objetivo < 70 dB(A) [EST], C4/C5).

**Toilette bajo cubierta (A3-37, A3-104).** En E4, a babor, a proa de las cuchetas: local de 1,40 × 0,90 m (x 12,50–13,90 m; y −1,45…−0,55 m), puerta plegable de 0,60 m sobre el pasillo (x 12,65–13,25 m) que no invade el pasillo de 1,10 m, solado a z = 0,52 m (peldaño de 0,16 m; con el solado a 0,43 m el casco dejaría solo 0,25 m de piso: descartado), inodoro marino eléctrico con trituradora sobre pedestal (z = 0,80 m, contra el casco, x 13,44–13,90 m; frente libre 0,79 m ≥ 0,50 m) y lavamanos colgado en la pared de popa.

**Altura libre 1,917 m (x 12,5) a 1,985 m (x 13,9), menor que 1,98 m en la puerta y el local:** se justifica como local de uso eventual (sin marcha ni puesto de trabajo; ≥ 1,90 m de pie; la 4.6.2.8 se refiere a la cabina y se extiende a E4 por criterio propio) y se informa el círculo útil de 0,68 m según la definición de A7 (A3-109).

Extractor de 24 V de 60 m³/h con ducto de 100 mm a HONGO_WC (x 12,45 m, y −0,95 m). Cumple 4.6.3 (viaje redondo > 1 h). Verificación de tanques: aguas negras de 120 L útiles contra 110 L/día (11 personas × 4 usos × 2,5 L), alcanzan para 24 h; aguas grises de 100 L contra 69 L/día (lavamanos y pileta); agua dulce de 200 L contra 150 L/día.

**Tanques de servicio (A3-105):** TAD (x 10,3–11,1 m) y TAG (x 11,2–12,0 m) a estribor y TAN (x 11,2–12,0 m) a babor, con topes en z = 0,823 / 0,694 / 0,724 m, bajo la base de cucheta (1,00 m); el TAN es cerrado, venteado a cubierta, contiguo al toilette (descarga por gravedad), y el TAG contiguo a la cocina.

Paneles desmontables de ≥ 0,60 × 0,60 m en la base de cada cucheta sobre cada tanque y bocas de mano de 0,40 × 0,55 m en la cara del pasillo (TAN y TAG en x 11,6–12,0 m, punto de servicio x 12,25 m; TAD en x 10,3–10,7 m, franja de 0,35 m junto a la escala: es la única ruta de servicio aceptada con justificación en E4, 5.4).

**Descargas** [MARPOL Anexo IV e ISO 8099 como referencia, NV: no están en `fuentes/`, pedido al Agente 2]: TAG por bomba de 12/24 V a través del casco a z ≥ 1,60 m (0,62 m sobre la flotación) con válvula antirretorno y de cierre; TAN por pump-out a cubierta con bypass a mar solo a más de 12 MN con antirretorno; **sin pasacascos bajo la flotación en E4**.

**Cocina eléctrica bajo cubierta (A3-38, A3-104).** En E4, a estribor, a proa de las cuchetas (x 12,55–13,90 m; y 0,55–1,05 m, fondo 0,50 m), con la mesada a z = 1,26 m (0,90 m sobre el piso del pasillo; base de muebles a z = 0,56 m, el casco corta el zócalo). De popa a proa: heladera de cajón de 12/24 V de ≈ 45 L (0,40 × 0,45 × 0,67 m [EST]), pileta de acero inoxidable (0,40 × 0,45 m; desagüe por gravedad al TAG) y anafe de inducción de 2 zonas × 1,2 kW contra BH4.

El anafe queda a 0,40 m de la heladera, 1,15 m de la colchoneta y 1,23 m del cielo (≥ 0,30 m a combustibles y ≥ 0,75 m al cielo con campana [EST]), con revestimiento incombustible de 0,30 m alrededor; campana de 0,55 × 0,50 m con filtro de grasa y ventilador de 24 V de 250 m³/h (zona de 6,1 m³, 20 renovaciones/h) con ducto de 150 mm a HONGO_COC (x 12,45 m, y +0,95 m).

Se cocina de pie en el pasillo, con paso libre de 0,80 m. El anafe queda a 0,20 m del borde de ESC_EMERG: es de inducción (sin llama) y el riesgo se anota para C4 (manta ignífuga, matafuego, detector de humo y calor). Reemplaza al pañol de la cabina (los chalecos van bajo butacas). **Se descarta el gas** porque el GLP es más pesado que el aire y se acumula en sentinas y locales bajos, exige locker ventilado, válvulas y detectores (ISO 10239, no verificada), y se sumaría a los sistemas de combustible ya sujetos a 4.8.2–4.8.5; la inducción no tiene llama y se apaga al retirar la olla. Uso previsto: en espera o atracada, no a 21 kn.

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
| Heladera de 45 L | 60 | 0,50 | 30 | sí | sí |
| Climatización de cabina (split inverter ≈ 1,2 kW eléctricos; sin dato en fuentes) | 1 200 | 0,60 | 720 | sí | no |
| Anafe eléctrico 2 × 1,2 kW, 1 h por comida | 2 400 | 0,50 | 1 200 | no | sí |
| **Navegando a 21 kn (sin cocina)** | | | **≈ 1 900 (pico 3 200)** | | |
| **Atracada o en espera con cocina (sin climatización ni limpiaparabrisas)** | | | **≈ 2 270 (pico 4 120)** | | |
Navegando, la media de 1,9 kW (79 A a 24 V; pico 133 A) la cubren los dos alternadores de 24 V × 100 A (un alternador por motor, 4.9.4; [EST: oferta típica, no verificada en ficha]), que dan 4,1 kW útiles con ambos motores (+115 % sobre la media) y 2,0 kW con uno solo: **no se instala grupo electrógeno** (ahorra ≈ 250–300 kg, bancada, escape, combustible y volumen que el arreglo no tiene).

La cocina exige un **inversor/cargador de 3 kVA** (pico del anafe 2,4 kW más heladera y extractores ≈ 2,9 kW) y un banco de servicio de 24 V y 200 Ah (4,8 kWh nominales, 3,8 kWh útiles al 80 %: una comida y ≈ 7 h de hotel de 0,36 kW con motores parados), independiente de las baterías de arranque para no comprometer 4.9.1 ni la reserva de radio (4.9.2); ya están incluidos en los 0,100 t de electricidad.

Regla de uso: dos zonas del anafe solo con motores en marcha por encima de ralentí (a ralentí los alternadores dan ≈ 1,4 kW, menos que los 2,3 kW sostenidos) o con toma de muelle de 230 V/16 A (3,7 kW). Si el armador exigiera cocina y climatización prolongadas con motores parados haría falta un grupo de ≈ 6 kW (≈ 250–300 kg), no incluido en peso ni arreglo (decisión de C5). Las baterías y el banco deben ubicarse fuera de E3 y de la acomodación (4.9.7): ubicación a fijar en C5.

## 4.3 Correcciones del arreglo tras la auditoría normativa
Una auditoría del arreglo contra la Ordenanza 4-17 y, donde esta calla, por analogía con el HSC Code cap. 4 (F11), SOLAS II-2/13 (F12) e ISO 14122-3 (F13, solo g + 2h verificado), generó 47 observaciones (N-01…N-47) que el Agente 3 resolvió en A3-41…A3-47. HSC, SOLAS e ISO se citan **solo por analogía** (extractos verificados, no obligatorios para una lancha de 11 personas); el Workboat Code (F15) y las ordenanzas 3-19 y 3-02 (F14) no pudieron leerse y los valores sin fuente se declaran [EST]. Se adopta como persona de proyecto 1,80 m con casco y chaleco, con margen horizontal ≥ 0,10 m y vertical ≥ 0,05 m.

### 4.3.1 Escaleras (cabina → sala de máquinas y cabina → alojamiento)
TABLA|Escaleras de cabina (A3-41; arreglo_general.json, `escaleras`)
| | ESC_SM (cabina → sala de máquinas E3) | ESC_ALOJ (cabina → alojamiento E4) |
|---|---|---|
| Rango z | 2,95 → 0,70 m (2,25 m) | 2,95 → 0,36 m (2,59 m) |
| Peldaños | 10 contrahuellas de h = 0,225 m; huella g = 0,18 m | 11 contrahuellas de h = 0,235 m; huella g = 0,14 m (peldaño abatible de 0,30 m en las cabeceras de las cuchetas) |
| g + 2h | **0,630 m** | **0,611 m** |
| Pendiente (valor único) | **51,3°** | **59,3°** |
| Tipo | escala de peldaños (stepladder 45–75°), antideslizante | ídem |
| Ancho libre / abertura | 0,60 m / 0,70 m | 0,60 m / 0,70 m |
| Pasamanos | ambos lados, Ø 32 mm, 0,95 m normal a la línea de peldaños, prolongado 0,30 m sobre el piso desde el borde superior | ídem |
| Sentido y pie | baja hacia popa: tope x 9,95 m, pie x 8,15 m (entre los motores); **rebatible hacia proa contra el trunk** (x 9,70–9,95 m) en modo servicio en puerto | baja hacia proa: tope x 10,55 m, pie x 12,09 m (A3-96: 0,15 m a proa; A3-100: borde del piso a x 12,20 m) |
| Abertura del piso de cabina | x 7,95–9,95 m × y ±0,35 m (2,00 × 0,70 m) | x 10,55–12,20 m × y −0,45…+0,25 m (1,65 × 0,70 m, 2 hojas) |
| Libre vertical sobre cada peldaño | 2,225 m (≥ 1,90) | 2,235 m (≥ 1,90) |
| Cabeza (margen horizontal / holgura vertical mínimos) | 0,144 m / 0,051 m | 0,191 m / 0,054 m (A3-100, CI09) |
Ambas relaciones g + 2h caen dentro de 0,600–0,660 m (ISO 14122-3 cl. 5.1, único valor verificado de la norma, F13); 45–75° corresponde a escala de peldaños y no a escalera (< 45°). Los ángulos se unifican en 51,3° y 59,3° (los valores anteriores de 48,4/49,6/50/56/63° quedan sin efecto). El cálculo recorre 400 posiciones de pies a lo largo de la línea de peldaños, con la cabeza contra la viga de cubierta, la cara inferior del piso de cabina y el cielorraso; la abertura del piso y el trunk de cubierta cubren toda la trayectoria.

Las tapas tienen traba, se cierran en navegación y se abren solo en puerto; la abertura de ESC_SM coincide con el pasillo central de 0,70 m, que queda continuo con la tapa cerrada. No hay interferencia con butacas ni consola (verificado numéricamente); la cocina y el toilette están bajo cubierta, a proa del pie de ESC_ALOJ (x 12,09 m).

Entre ambas aberturas queda un rellano de 0,60 m (x 9,95–10,55 m, A3-96) compartido, y **no se abren a la vez**: traba mutua mecánica [NV: herraje], cartel y regla de uso (ESC_SM abierta solo en puerto y sin pasajeros en cabina; A3-100, CI06 de A7). La escala ESC_SM se rebate hacia proa contra el trunk para atender el frente de los motores (1,04–1,11 m de ancho) y queda bajada y trabada en navegación (2.ª salida de E3). El margen horizontal de cabeza de ESC_ALOJ sube de 0,142 a 0,191 m al alargar el borde del piso de 12,15 a 12,20 m.

### 4.3.2 Escapes y segunda vía de locales técnicos
Se agregan escotillas de escape enrasadas de **0,70 × 0,70 m** (0,49 m², ≥ 0,25 m² de 4.6.2.5 y ≥ 500 × 700 mm por analogía con 4.6.2.6) con escala vertical fija de ancho 0,50 m y 0,15 m libres detrás: **ESC_E3** en la sala de máquinas (x 5,55–6,25 m, escala contra BH2, a 2,45 m del pie de ESC_SM); **ESC_AUX2** en E2 (x 2,05–2,75 m, a 3,15 m de ESC_AUX, que A3-96 corrió de x 4,35 a 5,30 m contra BH2; ampliada a 0,70 × 0,70 m) y **ESC_EMERG** en el alojamiento (x 13,25–13,95 m, escala contra BH4, a 1,71 m del pie de ESC_ALOJ y a 0,75 m del toilette: es la segunda vía del cocinero y del usuario del toilette).

HSC 4.7.17 y SOLAS II-2/13.4.2.3 aceptan un solo medio de escape en un espacio de máquinas de menos de 5 m sin entrada de rutina (E3 mide 4,5 m y E2 3,5 m); se adoptan igualmente **dos vías** por el pedido de la auditoría y por el CO₂ fijo de E2, a costa de 0,07 t [EST]. E1 y E5/E6 (pañoles sin presencia permanente ni CO₂) mantienen una sola vía por esa misma regla.

Las dimensiones de la escotilla y los peldaños de las escalas verticales son [EST] (ISO 14122-4 no verificada). Todas las tapas de la cubierta de embarco son **enrasadas, estancas y sin brazola** (4.4.1, 4.4.2.1, 4.5); ESC_PP se movió a y = −0,70 m para no pisar la cuna de la balsa.

### 4.3.3 Pasillos, puertas, ventanas de escape y techo
**Pasillos (4.6.2.4):** central 0,70 m (igual al ancho de las puertas), transversal 0,71 m, entre tripulantes 0,70 m con la escotilla abierta (1,43 m cerrada) y frente a la consola 0,73 m, todos ≥ 0,70 m; los apoyabrazos de las butacas son retráctiles. **Puertas** (popa en crujía y laterales en x = 10,55 m): ancho libre 0,70 m, **alto 1,95 m**, umbral 0,484–0,494 m ≥ 0,45 m (4.5), abren **hacia afuera** por ser ruta de evacuación; las laterales con la hoja abatida 180° contra el casillaje y retén, que deja 1,17 m de pasillo lateral (a 90° quedarían 0,53 m < 0,70 m, 4.4.2.3).

Accionamiento desde ambos lados, cartel fotoluminiscente, iluminación de emergencia y vidrio inastillable (4.6.2.7): especificados; el equipo es de C4. **Salida a proa del último asiento (4.6.2.5):** dos ventanas de escape destacables de 0,60 × 0,80 m (≥ 500 × 700 mm, 4.6.2.6) a ambos lados en x = 11,50–12,10 m, con antepecho de 0,40 m y bisagras a proa; no se usó una puerta porque el umbral en x ≥ 11,9 m baja de 450 mm.

Total: 3 puertas, 2 ventanas y el techo. **Salida de techo S_TECHO** de 0,60 × 0,60 m (0,36 m²), brazola de 0,45 m (única brazola del arreglo, fuera de la cubierta de embarco), acceso interior por escala rebatible de 7 peldaños y exterior por escala fija de babor (y = −1,25 m, ancho 0,45 m, peldaños ≤ 0,30 m) que no reduce el pasillo lateral (0,93 m ≥ 0,70 m).

**Hongos de ventilación:** los del alojamiento van **al techo de cabina** (x = 12,4 m, y = ±1,30 m, brazola de 0,30 m), con ductos Ø 125 mm por los montantes de la consola, fuera de las áreas de embarco (4.4.1); no hay hongos ni aberturas en la cubierta de trabajo. Pasamanos de cubierta en tramos x = 0,3–1,0 m y 2,2–17,0 m.

### 4.3.4 Alturas netas
Viga única de cubierta de 0,09 m más 0,01 m de revestimiento en todo el arreglo. **Cabina: 2,00 m netos** = techo 5,05 − viga 0,09 − revestimiento 0,01 − piso terminado 2,95 (margen 20 mm sobre 1,98 m; ductos de HVAC solo en los rincones |y| > 1,2 m y luminarias embutidas; en C3 la estructura de techo no debe superar 0,10 m).

**Alojamiento:** pasillo de 2,00–2,145 m (criterio extendido, la 4-17 no lo exige allí; margen 16 mm sobre 1,98 m); cuchetas con 1,26 m libres; cocinero 2,07 m; toilette 1,917–1,985 m (uso eventual, ≥ 1,90 m). **E1 1,42 m, E2 1,48 m, E3 1,66 m (erguido 2,15 m dentro del trunk de ESC_SM), E5 1,51 m y E6 1,38 m netos:** son espacios sin tránsito habitual (acceso en puerto, sin puesto permanente) y 4.6.2.8 se refiere a la cabina “donde transiten personas”, por lo que no aplica; la alternativa de un casillaje bajo la cabina hasta el piso de E3 (+0,48 m netos) no se adopta, a costa de estructura y masa.

### 4.3.5 Evacuación estimada [EST]
El método de distancias, velocidades y flujo por puerta (MSC.1/Circ.1533 simplificado, no verificado; `calculos/agente3/c04_evacuacion.py`) reparte a P1–P4 por la puerta de popa, P5–P6 por la lateral de babor, P7–P8 por la lateral de estribor, T1 por la ventana de estribor y T2–T3 por la de babor, hasta el puesto de reunión (x 14–16 m, babor).

Parámetros [EST]: reacción 10 s (15 s), colocación del chaleco 30 s (60 s), velocidad en cabina 1,0 (0,7) m/s y en cubierta 0,8 (0,6) m/s, flujo 1,3 (1,0) p/(s·m), umbral 1,5 (3,0) s, ventana 6 (10) s, posicionado 5 (10) s; entre paréntesis, el escenario pesimista.
TABLA|Tiempo de evacuación estimado [EST] con el modelo simple de distancias (Agregado 4, punto 6 de la Ord. 4-17: ≤ 180 s desde el zafarrancho con chalecos hasta el puesto de reunión)
| Escenario | Tiempo | Margen sobre 180 s |
|---|---|---|
| central | **71 s** | 109 s |
| pesimista | **123 s** | 57 s |
| pesimista con la puerta lateral de babor bloqueada | 123 s | 57 s |
| pesimista con la puerta de popa bloqueada | **126 s** | 54 s |
Domina el tiempo de colocación del chaleco (30–60 s). Es una estimación de proyecto, no la prueba del Agregado 4 punto 6, que realiza la Prefectura (4.6.2.11); el detalle por persona está en `modelo/arreglo/evacuacion_c04.csv`. **La evacuación con trayectorias A* reales sobre el arreglo v14 (cola en puertas, 2 durmientes en E4, cocinero, usuario del toilette y maquinista en E3) da 125,4 s (central) y 174,9 s (pesimista), con un margen de solo 5,1 s (sección 5.5), más exigente que este modelo simple y también ≤ 180 s [EST].**

## 4.4 Tanques y espacios
Los tanques se dimensionaron con criterios comunes: llenado máximo 98 %, volumen no aprovechable 1,5 %, factor estructural 0,97 [EST], densidades de gasoil 0,85 t/m³ (0,82–0,86, no verificado), aceite 0,89–0,90, agua dulce 1,000 y aguas negras 1,010. No se prevé tanque de servicio diario (cada motor se alimenta por línea independiente del tanque lateral de su banda; a confirmar en C5) ni lastre.
TABLA|Tanques: volúmenes y centros a llenado 98 % (calculos/agente3/salida_c04/tanques_c04_A3.csv, v14 sin cambio de tanques; x desde el espejo, y + estribor, z desde la línea base)
| Tanque | x [m] | y [m] | z tope [m] | V geom. [L] | V neto 98 % [L] | Masa llena [t] | LCG [m] | TCG [m] | VCG [m] |
|---|---|---|---|---|---|---|---|---|---|
| Combustible estribor / babor (cada uno; útil 2 157,5 L) | 2,50–5,15 | ±(1,87–3,20) | 1,857 | 2 305 | 2 191 | 1,862 | 3,84 | ±2,31 | 1,39 |
| Aceite limpio (babor) | 3,55–4,15 | −1,20…−0,40 | 1,16 | 126 | 120 | 0,107 | 3,85 | −0,80 | 1,03 |
| Aceite sucio (estribor) | 3,55–4,15 | 0,40…1,20 | 1,16 | 126 | 120 | 0,108 | 3,85 | 0,80 | 1,03 |
| Sentinas y lodos | 8,80–9,40 | ±0,40 | 0,33 | 105 | 100 | 0,095 | 9,10 | 0,00 | 0,22 |
| Agua dulce TAD (estribor, bolsillo de popa de E4, bajo cucheta) | 10,30–11,10 | 0,90–1,80 | 0,82 | 210 | 200 | 0,200 | 10,70 | 1,26 | 0,66 |
| Aguas negras TAN (babor, bajo cucheta; junto al toilette) | 11,20–12,00 | −1,80…−0,90 | 0,72 | 126 | 120 | 0,121 | 11,59 | −1,19 | 0,60 |
| Aguas grises TAG (estribor, bajo cucheta; junto a la cocina) | 11,20–12,00 | 0,90–1,80 | 0,69 | 105 | 100 | 0,100 | 11,59 | 1,17 | 0,58 |
**Verificación de volúmenes:** el combustible geométrico de 4 610 L (2 × 2 305 L) cabe en las zonas reservadas de E2 (2 × 2,225 m³ brutos del arreglo, con 5 % de estructura y expansión) y entrega 4 315 L útiles (A3-77, A4-53); el agua dulce (200 L: 150 L para 24 h de 11 personas más margen) y las aguas residuales cubren 24 h (4.2).

La altura del tanque de combustible, 1,857 m, deja ≥ 0,50 m a la viga de cubierta para ventilas y tuberías (A3-72, A3-77), con un corredor de 0,72 m hasta las baterías.

**Disposición y material:** combustible lejos del alojamiento, en E2 a popa de la sala de máquinas y separado de las cuchetas por BH2, BH3 y la sala de máquinas (criterio de 4.8.3 aunque formalmente aplica a combustibles con punto de inflamación < 60 °C); cofferdams de 0,45–0,5 m contra BH1 y BH2; tanques de combustible integrales de aluminio 5083-H116 (4.8.2.4: integrados a la estructura, puesta a masa ≥ 2,5 mm²), rompeolas cada ≤ 1,0 m, pozo de purga, venteo a cubierta abierta ≥ 0,75 m [práctica, sin fuente en `fuentes/`] y llenado en cubierta de popa a cada banda.

Agua dulce, negras y grises: tanques independientes de polietileno rotomoldeado (agua dulce también posible en inox 316L); aceite: cajas independientes de aluminio; sentinas: pozo integral. **Simetría:** con un tanque al 10 % y el otro al 100 % la escora es ≈ +2,3° [EST, calculada con el cierre anterior; a recalcular en C1], por lo que el sistema de combustible debe llevar bomba de trasiego y válvula de cruce (C5).

**Superficie libre:** suma máxima de ρ·I_{T} ≈ 0,29 t·m, equivalente a −0,8 cm de GMt. **Permeabilidades** (práctica SOLAS II-1 / HSC [EST, sin verificar]): tanques llenos 0, vacíos 0,95; sala de máquinas 0,85; acomodación 0,95; pañoles 0,60.

El volumen de los espacios hasta cubierta (con permeabilidades [EST]) es: E1 20,4 m³; E2 37,6 m³; E3 48,2 m³; E4 39,5 m³; E5 28,8 m³ (con el chaflán de proa); E6 6,2 m³ (`modelo/tanques/espacios_A4.csv`, regenerado con el arreglo v14). Las tablas de sondaje (21 niveles por tanque: volumen, LCG, TCG, VCG, I_{T}, momento de superficie libre) están en `modelo/tanques/tabla_<TANQUE>.csv`.

El DXF 3D de tanques y espacios (`modelo/tanques/tanques_espacios_3d.dxf`) se regeneró con los tanques v14 de 4 315 L útiles y TAD, TAG y TAN en sus posiciones de E4 (`scripts/tanques_dxf_c0.py`, a partir de `calculos/agente3/c04_cierre_trim.py` y `calculos/agente4/cierre_v14/`); las tablas de pesos y condiciones de carga de `modelo/tanques/` son las v14 (escenario V14C).

## 4.5 Verificación normativa del arreglo
El arreglo se verifica con **142 comprobaciones** geométricas y normativas (`calculos/agente3/salida_c04/verificaciones_c04.csv`, tabla completa en el Anexo E): **130 cumplen, 12 quedan con “falta dato” y ninguna no cumple** (v13: 129 / 12 / 1).

La fila que en v13 no cumplía (cobertura de la hélice de 0,42 D contra 0,5 D deseable) se reemplaza en v14 por la verificación del túnel: el cielo (z 0,770 m) queda 0,124 m bajo la flotación de C7 (≥ 0,05 m) y el huelgo punta–techo es 0,042 m (≥ 0,030 m nominal ± 0,010 m; d/D 4 %): **cumplen**; con túnel, la regla de 0,5 D (sin fuente) no aplica. Los temas de ventilación y de ensayo del túnel quedan abiertos para C2.

(Las 12 “falta dato” son las de la v13; el chequeo de apoyos de la línea de ejes de E3 describe ahora la línea v14. El conteo de 127 cumplen de versiones anteriores de `valores_finales_C0.md` era una errata de A3, observación C0-CL27 del Agente 7.) Las 12 “falta dato” son [NV]:
- 7 de mantenimiento de la sala de máquinas y de E2 (lado de servicio y envolvente del motor, luz entre tapa y viga de cubierta de 0,18 m, extracción por partes, apoyos de la línea de ejes, tuberías, cofferdam), que dependen del plano del fabricante y no se cierran sin él (4.6);
- el herraje de la traba mecánica mutua de las tapas de ESC_SM y ESC_ALOJ;
- 4 filas de circulación (R6c, R11, R12 y giros) que contienen filas aceptadas con justificación (sección 5.4).
Lectura de la Ordenanza sobre las aberturas:
- 4.4.1 exige la cubierta de embarco continua y exceptúa de la protección por casillaje a “las tapas al ras o escotillas de acceso”;
- 4.4.2.1 la exige sin escalones, apéndices ni obstáculos en las zonas de circulación;
- 4.5 (primer párrafo) manda que en la cubierta de trabajo las tapas sean enrasadas estancas con junta de goma que no sobresalgan;
- el segundo párrafo (pasahombres y otras aberturas con tapa abisagrada y brazola ≥ 450 mm) aplica fuera de la cubierta de trabajo.
Todo lo que está en la cubierta de embarco es enrasado y la única brazola de 450 mm es la de la salida de techo; la escalera de la sala de máquinas está dentro del casillaje de cabina y las ventilaciones salen por el techo. Las tapas se calculan en C3 para el paso de personas y objetos, con cierre rápido; E1 y E2 permanecen cerradas con traba en navegación; las portas de desagüe (regala ≤ 150 mm, 4.4.4) evitan acumular agua sobre las tapas.
TABLA|Verificación de la Ordenanza 4-17 sobre el arreglo, por artículo (resumen; analogías HSC/SOLAS/ISO rotuladas)
| Art. / referencia | Requisito | Valor de diseño | Estado |
|---|---|---|---|
| 4.4.1 / 4.4.4 | Cubierta de embarco continua, sin borda, regala ≤ 150 mm | continua; regala 100 mm | cumple |
| 4.4.2.3 | Pasillos ≥ 700 mm a ambas bandas | 1,23 m libres (mínimo en x = 13 m); 1,17 m con la puerta lateral abierta a 180° | cumple |
| 4.4.3 | Barandas ≥ 900 mm y ≤ 1,5 m del trancanil | 0,90 m | cumple |
| 4.4.1 / 4.4.2.1 / 4.5 | Cubierta de trabajo sin obstáculos; tapas enrasadas estancas; brazolas ≥ 450 mm fuera de la cubierta de trabajo | todas las aberturas de la cubierta de embarco enrasadas; única brazola de 450 mm en S_TECHO | cumple |
| 4.5 | Puertas exteriores ≥ 600 mm; umbral ≥ 450 mm | 0,70 m × 1,95 m, abren hacia afuera; umbral 0,494 m (popa) y 0,484 m (laterales) | cumple |
| 4.6.1 | Visión de la zona de embarco | ver 4.1 | cumple (cálculo geométrico) |
| 4.6.2 | 11 butacas de 450 × 620 mm; paso ≥ 400 mm; ≥ 120 mm persona–respaldo | 11; 1,12 m de paso (620 + 500) | cumple |
| 4.6.2.4 | Pasillos = ancho de puertas y ≥ 500 mm | 0,70 / 0,71 / 0,70–1,43 / 0,73 m | cumple |
| 4.6.2.5 / .6 | ≥ 2 salidas (proa y popa); ≥ 500 × 700 mm | popa, 2 laterales y 2 ventanas de escape a proa del último asiento (0,60 × 0,80 m), techo 0,36 m² | cumple |
| 4.6.2.8 | Altura de cabina ≥ 1 980 mm | 2 000 mm netos | cumple |
| 4.6.2.10 | Puesto de reunión ≥ 0,35 m²/persona (3,85 m²) | 3,90 m² | cumple |
| 4.6.2.11 / Agregado 4 | Evacuación en ≤ 3 min | 125 s central, 175 s pesimista con A* real (71 y 123–126 s con el modelo simple) [EST]; sección 5.5 (margen de 5 s) | cumple en la estimación; la prueba es de la Prefectura |
| 4.6.3 | Inodoro y lavamanos si el viaje redondo > 1 h | toilette bajo cubierta en E4 (x 12,50–13,90 m; altura libre 1,917–1,985 m, uso eventual ≥ 1,90 m) | cumple |
| 4.7.1 / 4.7.2 | 2 motores; alarmas; arranque independiente | 2 × 551 kW [NV: clase de motor] | cumple el diseño; paneles diferidos a C5 |
| 4.8.3 | No instalar motores ni tanques de combustible bajo espacios de alojamiento | cuchetas, cocina y toilette en x 10,2–13,9 m; motores x 6,5–9,0 m; combustible x 2,5–5,15 m; BH3 entre ambos | cumple las cuchetas; la cabina de butacas sobre E3 queda a consultar a la Prefectura (¿“alojamiento”?) |
| 4.8 | Seguridad de locales de motores y tanques (gasoil no cae formalmente) | tanques integrales Al 5083; extinción fija; ventilación | prácticas adoptadas; detalle a C4–C5 |
| 4.9.1 / 4.9.4 / 4.9.7 | 2 baterías por motor; alternador por motor; baterías aisladas | 4 baterías (2 cajas) en E2 fuera del local del motor; 1 alternador por motor | cumple |
| 4.10 | 2 timones telecomandados; diámetro táctico ≤ 3 L | 2 timones, 2 circuitos hidráulicos | cumple el diseño; diámetro táctico en C2 |
| Agregado 3 | Balsa 100 %, chalecos 100 %, 4 aros, recuperación de hombre al agua | balsa de 12 personas; 12 chalecos; 4 aros | cumple el diseño; ubicaciones detalladas en C4 |
| Analogía ISO 14122-3 cl. 5.1 | 0,600 ≤ g + 2h ≤ 0,660 m | 0,630 m (ESC_SM); 0,611 m (ESC_ALOJ) | cumple |
| Analogía HSC 4.7.17 / SOLAS II-2/13.4 (F11, F12) | 1 medio de escape en máquinas < 5 m sin entrada de rutina; 2 si hay CO₂ fijo | E3 y E2 con 2 vías | cumple (se adopta más que el mínimo) |
| Analogía SOLAS II-1/12 | Mamparo de colisión a 0,05–0,08 Lw de Ppr | 0,077 Lw | cumple [EST] |
| Criterio de proyecto [EST] | Cuchetas ≥ 1,90 × 0,70 m, altura libre sobre el colchón ≥ 0,75 m, ventilación ≥ 60 m³/h | 2,00 × 0,75 m; 1,26 m; 217 m³/h | cumple |
| Cielo del túnel bajo la flotación (v14; reemplaza a la cobertura de 0,5 D de la v13) | ≥ 0,05 m en C7 (A4-173/177) | 0,124 m bajo C7 (0,246 m bajo C1; hélice sin túnel: 0,25 D) | cumple; ventilación a baja velocidad: C2 |

## 4.6 Accesos y mantenimiento
**Sala de máquinas (A3-83, A4-60; [NV] hasta contar con el plano de instalación del motor).** Pasillo central de 1,10 m entre motores (ejes paralelos en y = ±1,10 m); 1,0 m entre los motores y BH2 (acople de brida, prensaestopas a z 0,77 m) y 1,0 m hasta BH3 para filtros y bombas; ≥ 0,5 m hasta el casco en la zona del cárter. El eje es recto por banda (5,24 m, brida x 6,50 → hélice x 1,30) con apoyos en el arbotante (x 1,875, sobre el techo del túnel), la bocina/pasacasco (x 3,66), el prensaestopas de BH2 (x 5,50) y la brida: sin chumacera intermedia en E3.

La caja motor–reductor se elevó 0,08 m en la v13 (base z = 0,70 m) para librar el forro del fondo en V (huelgo 0,14 m en la esquina externa) y en la v14 el conjunto se eleva otros 0,03 m (brida z 0,8988 m); el reductor angular ZF 2050 A (10°) desciende 0,38 m [NV] y el eje queda a 7,33° (A3-89, A3-190, A4-70, A4-175).

El lado de servicio de ambos motores (filtros, varilla, llenado) se ubica hacia crujía, en el tramo libre x 6,50–8,15 m (1,65 m de largo); en el tramo x 8,15–9,00 m queda la escala ESC_SM a 0,25 m del flanco interior de cada motor (vía de escape, no puesto de trabajo), con el pie sin objetos fijos a los lados; si el fabricante no admite el lado de servicio hacia crujía en un motor, habría que agregar una planchada exterior (+0,1 t [EST]).

**Extracción:** el conjunto de 2,5 m no sale montado; se extrae por partes (reductor y luego motor, de 1,70 m [EST]) por un **parche de cubierta abulonado y sellado de ≥ 2,20 × 1,30 m** (x 5,30–7,50 m, hasta el mamparo de popa de cabina), con **2 cáncamos de izaje de SWL ≥ 2 t por línea de motor** [EST: motor ≈ 1,3 t, F04] (+0,06 t, absorbidas por el margen de diseño del 15 %); la luz entre la tapa del motor y la viga de cubierta es de 0,21 m, resuelta con el parche.

Acceso desde cabina por ESC_SM (51,3°, peldaños con huella de 0,18 m) con tapa abisagrada en el pasillo central, y escape por ESC_E3; el pozo de sentinas queda bajo la escala sin interferencia.

**Tanques bajo cuchetas y E2:** los tanques de agua dulce, negras y grises llevan todas las conexiones y la boca de inspección en la cara del pasillo (ninguna en la tapa) y un **panel desmontable de ≥ 0,60 × 0,60 m (paneles E4)** en la base de cada cucheta para retirar el tanque entero; no se fija ropa de cama sobre los paneles (A4-60.2).

Los pañoles laterales de E4 se eliminaron (A3-104): la estiba pasa a los módulos de E5, cuyo volumen con el chaflán de fondo desde x = 16,35 m es de 2,64 m³ (−1 %; ≈ 0,3 t de estachas, defensas y repuestos [EST]), con el pozo de ESC_PP y el pasillo central de 0,90 m sin cambio. La caja de cadenas se reduce a |y| ≤ 0,5 m hasta x = 18,6 m, con un nicho de |y| ≤ 0,37 m hasta x = 19,0 m (A3-118, A4-95); el fondeo y las defensas (0,4 t) se estiban a x = 16,0 m. En E2 el pasillo exterior de 0,72 m da acceso a las baterías y al registro de piso (0,60 × 0,60 m) del prensaestopas de BH2.

**Tanques:** inspección y bocas de hombre (óvalo ≥ 380 × 530 mm) por la tapa enrasada de E2 en cubierta (x = 4,2 m) y pasillo central de 0,70 m en el piso z = 0,90 m; los tanques de combustible de 1,857 m de alto dejan ≥ 0,5 m a cubierta para ventilas y tuberías. Los tanques de E4 se inspeccionan desde los paneles de la base de cada cucheta y las bocas de mano de la cara del pasillo (TAN y TAG en x 11,6–12,0 m; TAD en x 10,3–10,7 m, franja de 0,35 m).

Escala humana para los planos: persona de pie 1,75 m y sentada con ojos a 1,25 m; en E1 y E2 (altura libre 1,42–1,48 m netos) se dibuja la figura agachada; en la sala de máquinas ≈ 1,66 m netos fuera del trunk de ESC_SM.

Los planos formales son `entregables/C0/planos/C0_arreglo_general.dxf` y `.pdf` (C0-AG-01, A1, escala 1:50) y `C0_secciones_arreglo.dxf` y `.pdf` (C0-AG-02, A2, cortes transversales A-A en la sala de máquinas y la cabina, B-B en la cabina y C-C en el alojamiento, con persona de 1,75 m, pisos, umbrales y escaleras); en el informe se incluyen recortes del PNG de 220 dpi en páginas apaisadas.

Contienen las escaleras con peldaños y pasamanos, escapes, cuchetas, toilette y cocina bajo cubierta (E4), puertas de 1,95 m, hongos al techo (incluidos HONGO_COC y HONGO_WC), chaflán del pañol E5 y caja de cadenas, y los motores D16 MH con caja a z = 0,70 m, ejes paralelos a 7,33°, hélices de Ø 1,00 m en túnel parcial, parche de cubierta con cáncamos y parabrisas con visera.

Las abreviaturas (ESC_POP, ESC_E3, ESC_EMERG, TAD, etc.) están en el cuadro “Abreviaturas” del plano. Las cotas del DXF son líneas y texto (no entidades DIMENSION): no se actualizan al editar el dibujo.
APAISADO
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_perfil_popa.png|Arreglo general C0-AG-01: perfil longitudinal, sector de popa (espejo a x ≈ 11 m): locales E1 a E3, niveles de piso, escaleras con pasamanos, eje a 7,33°, túnel y hélice Ø 1,00 m, y cabina.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_perfil_proa.png|Arreglo general C0-AG-01: perfil longitudinal, sector de proa (hasta x ≈ 23 m; los niveles de piso figuran también en el cuadro de niveles).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cubierta.png|Arreglo general C0-AG-01: planta de cubierta principal (áreas de embarco 39,4 m² popa y 25,3 m² proa; escotillas enrasadas ESC_POP, ESC_AUX2, ESC_AUX, ESC_E3, ESC_EMERG y ESC_PP; parche de cubierta ESC_MOT de 2,20 × 1,30 m con cáncamos).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_bajo_cubierta.png|Arreglo general C0-AG-01: planta bajo cubierta (sala de máquinas, tanques TAD, TAG y TAN, alojamiento con cuchetas, cocina y toilette, pañol E5 con chaflán y caja de cadenas; escaleras y escapes).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cabina.png|Arreglo general C0-AG-01: planta de cabina y timonera (NP +2,95): butacas, consola, escaleras, ventanas de escape y puertas, sin toilette ni cocina (bajo cubierta desde A3-104).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_techo.png|Arreglo general C0-AG-01: planta de techo (NP +5,05): salida S_TECHO y hongos de ventilación.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cuadros_caract.png|Arreglo general C0-AG-01: cuadro de características principales (valores canónicos v14), simbología de capas y abreviaturas.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cuadros_tanques_niveles.png|Arreglo general C0-AG-01: cuadros de tanques y de niveles de piso.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_notas_rotulo.png|Arreglo general C0-AG-01: notas, escala gráfica y rótulo.
VISTA|entregables/C0/planos/vistas/C0_secciones_arreglo_cortes.png|Cortes transversales A-A (x = 8,2 m), B-B (x = 10,55 m) y C-C (x = 11,2 m), C0-AG-02.
VERTICAL


# 5. Pruebas de circulación

## 5.1 Objetivo y metodología
La alumna pidió comprobar que se puede circular por donde haga falta en el interior, la cabina y el casillaje (cubierta, escotillas y locales bajo cubierta), con planos si hacía falta. La prueba es del Agente 3 (A3-91…A3-97 y, para la habilitación bajo cubierta, A3-107; `calculos/agente3/c06_circulacion.py`), la revisa el Agente 7 con otro método independiente (`equipo/verificaciones_agente7.md`, C0-CI01…26 y C0-CK01…23) y este informe y el plano C0-CI-01 la presentan. Método:
- **Mapa de ocupación 2D** por nivel, con celda de 0,025 m, construido con el arreglo general v14 (`arreglo_general.json`): mamparos, butacas, mesada de la cocina, toilette, consola, equipos, tanques, tapas abiertas con su hoja y escaleras como obstáculos, con su altura de paso.
- **Persona**: elipse de hombros P50 de 0,50 × 0,30 m (valor de proyecto [EST]) y P60 de 0,60 × 0,35 m (con ropa de abrigo y equipo, que gobierna); camilla para la ruta de evacuación de una persona tendida. Altura de 1,75 m (1,80 m para el paso de la cabeza por las escaleras).
- **Ruta**: A* de 8 vecinos sobre el mapa erosionado por la persona; se admite el paso de perfil (hombros en la dirección de marcha, costo ×2,5), que es lo que ocurre en la holgura entre filas de butacas. Los giros se evalúan con el mayor círculo libre en cada cambio de rumbo ≥ 60°.
- **Ancho libre** de una ruta: rayo perpendicular a la ruta sobre el mapa sin erosionar, hasta los obstáculos a cada lado; se toma el mínimo a lo largo del recorrido y se ubica el cuello (acotado en el plano).
- **Altura libre**: mínimo del raster de alturas del recorrido (cielorraso 2,00 m; puertas 1,95 m; E4 2,00–2,15 m; E3 1,66 m; E2 1,48–1,57 m; E1 1,43 m; bajo escalera, peldaño menos 0,10 m).
- **Criterios**: pasillos de acceso y de cabina ≥ 0,70 m, igual al ancho de puertas (Ordenanza 4-17, art. 4.6.2.4 y 4.4.2.3 [1]); entre filas de butacas, huelgo de 0,50 m para las butacas exteriores (A3-96); recorridos de mantenimiento ≥ 0,60 m en el lado de servicio (HSC 4.7.13, analogía [EST]); altura ≥ 1,90 m en puertas y ≥ 1,98 m en cabina (art. 4.6.2.8); en E1 a E3 se circula agachado (justificado en A3-41); escaleras entre 45° y 75° con 600 ≤ g + 2h ≤ 660 mm (ISO 14122-3 cl. 5.1, analogía [F13]).
- **Evacuación (R8)**: los mismos caminos con velocidades [EST] (cabina 1,0 m/s; cubierta 0,8 m/s; escala inclinada 0,5 m/s al bajar y 0,4 m/s al subir; escala vertical 0,3 m/s), tiempo de colocación del chaleco y cola por salida (MSC.1/Circ.1533 simplificado [NV]); el límite es de 180 s del Agregado 4 punto 6. El resultado es una estimación [EST]; la prueba real es de la Prefectura (art. 4.6.2.11).

## 5.2 Rutas probadas y resultados
Se probaron **85 filas de ruta** (grupos R1 a R12; R8 se trata aparte en 5.5): **76 cumplen y 9 son filas aceptadas con justificación** (5.4). Todas las filas de operación frecuente cumplen; los incumplimientos de la base v10 (66 rutas; sin acceso a los motores, bocas de hombre con 0,36 m, servos con 0,57 m, WC, escalera ESC_SM sobre el pasillo) se resolvieron con 15 ajustes de arreglo (A3-93, A3-96; +0,077 t [EST], A3-98; con el ítem de las ventanas de escape, +0,089 t sin margen, A3-102) ratificados por el Agente 4 (A4-72, A4-73).

En v13 la cocina y el toilette pasaron a E4 (A3-104) y la prueba se rehízo: R5 (toilette, cocina —anafe, pileta y heladera— y paso con el cocinero, 10 filas) cumple, y la boca del TAD (franja de 0,35 m) reemplaza a la del TAG entre las filas aceptadas. En v14 la prueba se repitió con el arreglo nuevo (servos en y ±0,85…1,65 m, BH1/BH2 con pasajes, motor elevado): las 85 rutas dan el mismo resultado (76 cumplen, 9 aceptadas); el punto de servicio de los servos pasó de (0,8; ±1,30) a (0,8; ±0,70) y R6e cumple con 0,70 m; evacuación central 125,4 s y pesimista 174,9 s (≤ 180 s, margen 5,1 s, igual que v13).
TABLA|Rutas de circulación probadas (calculos/agente3/salida_c04/circulacion_c06.csv; mínimos del grupo, P50/P60)
| Ruta | Origen – destino | Filas | Ancho mín. [m] | Requisito [m] | Altura mín. [m] | Estado |
|---|---|---|---|---|---|---|
| R1 | embarco proa/popa, estribor/babor → puerta → butacas P1–P8 (todas ocupadas) | 8 | 0,51 | 0,50 (4.6.2.1) | 1,95 | cumple |
| R2 | tripulantes T1–T3: puesto → cubierta de embarco y vuelta | 6 | 0,70 | 0,70 (4.6.1, 4.4.2.3) | 1,95 | cumple |
| R3 | cubierta ↔ cabina por S_POP, S_LAT_E y S_LAT_B (umbral 0,494 / 0,484 m) | 6 | 0,71 | 0,70; umbral ≥ 0,45 (4.5) | 1,95 | cumple |
| R4 | cabina ↔ alojamiento por ESC_ALOJ, desde las 11 butacas | 2 | 0,51 | 0,60 | 2,00 | cumple |
| R5 | E4 bajo cubierta: pie de ESC_ALOJ → toilette, cocina (anafe, pileta, heladera) y paso con el cocinero | 10 | 0,70 | 0,60 [EST] | 1,94 | cumple |
| R6 | a E3 por ESC_SM y ESC_E3; mantenimiento E3 (reductor, prensaestopas, sentinas, frente de motores con ESC_SM rebatida), E2 (bocas de hombre, TAB, CO₂, baterías) y E1 (servos) | 25 | 0,61 | 0,60 [EST] | 1,43 | cumple salvo 2 filas aceptadas (cara exterior de motores) |
| R7 | pasillos laterales de cubierta, áreas de embarco y puesto de reunión | 7 | 1,19 | 0,70 (4.4.2.3) | libre | cumple |
| R8 | evacuación: cabina, 2 durmientes, cocinero, usuario del toilette y maquinista → puesto de reunión → balsa | ver 5.5 | ventana 0,60 × 0,80 | ≤ 180 s | – | cumple [EST] |
| R9 | tripulante con mar: butaca → molinete/amarre y vuelta (0,50 + 2 × 0,10 dinámico) | 2 | 0,70 | 0,70 (4.6.2.2) | 1,95 | cumple |
| R10 | proa y techo: pañol E5 (ESC_PP), molinete, caja de cadenas (ESC_CAD), techo (ESC_TECHO_EXT, S_TECHO) | 5 | 0,62 | 0,60 | 1,53 | cumple |
| R11 | tapas abiertas: ESC_ALOJ sola (a), ESC_SM sola (b), ambas (c, prohibido) | 9 | 0,42 | 0,60 [EST] | 1,95 | cumple b y R11a por S_POP; 6 filas aceptadas |
| R12 | E4: pie de ESC_ALOJ → cabeceras de cuchetas y bocas de TAD, TAN y TAG | 5 | 0,38 | 0,60 [EST] | 2,01 | cumple salvo BOCA_TAD (1 fila aceptada) |
El plano C0-CI-01 (`entregables/C0/planos/C0_plano_circulacion.dxf` y `.pdf`, A0, escala 1:40, rótulo C0-CI-01) muestra un nivel por vista: N0 cubierta, cabina (sin toilette ni cocina), alojamiento (con la cocina, el toilette, las rutas R5 y la boca del TAD en rojo), pañol de proa (con el chaflán y la caja de cadenas), techo y sala de máquinas (con la escalera ESC_SM rebatida), más un perfil longitudinal con alturas libres, la tabla de rutas, la de escaleras y la de evacuación.

Cada ruta lleva su número R1…R12 y una flecha, el ancho mínimo está acotado en cada cuello (cota roja), y hay figuras humanas a escala (1,75 m; hombros de 0,50 m) y las tapas abiertas con su hoja.

## 5.3 Alturas libres, escaleras, rellanos y tapas abiertas
**Alturas.** Cabina 2,00 m netos (2,95 → 5,05 m menos viga 0,09 m y revestimientos 0,01 m); alojamiento E4 2,00–2,145 m en el pasillo central; E3 1,66 m (2,15 m erguido bajo el trunk, ancho 1,10 m); E2 1,48 m; E1 1,42 m; pañol E5 y caja de cadenas (R10) ≥ 1,53 m. En E1 a E3 el tránsito no es habitual: se circula agachado y el requisito de 1,98 m del art. 4.6.2.8 no aplica (justificado en el Anexo E); en la cabina y el alojamiento, donde se transita, se cumple.
TABLA|Escaleras de acceso (arreglo v14; A3-96, A3-100)
| Escalera | Vínculo | Pendiente | Peldaños | g + 2h | Ancho libre | Rellano y condición de uso |
|---|---|---|---|---|---|---|
| ESC_ALOJ | cabina ↔ alojamiento E4 | 59,3° | 11 contrahuellas de 0,235 m; huella 0,140 m | 0,611 m | 0,60 m | rellano en cabina; tapa abierta sola; traba mutua con ESC_SM [NV herraje] |
| ESC_SM | cabina ↔ sala de máquinas E3 | 51,3° | 10 contrahuellas de 0,225 m; huella 0,180 m | 0,630 m | 0,60 m | rebatible: abierta solo en puerto y sin pasajeros (cabina partida); rebatida deja el frente de motores libre |
| ESC_E3 (x 5,70 m), ESC_AUX (x 5,30 m), ESC_AUX2 (x 2,15 m), ESC_POP, ESC_PP, ESC_CAD | escalas de cubierta a locales técnicos (E3, E2, E1, pañol, caja de cadenas) | según arreglo general | ver `arreglo_general.json` | – | – | ESC_E3 y ESC_SM son las dos vías de E3 (separación 2,45 m); paso de la cabeza con margen ≥ 0,14 m a los bordes y ≥ 0,05 m bajo vigas (N-04, N-07) |
Ambas relaciones g + 2h están en 0,600–0,660 m (ISO 14122-3 cl. 5.1, único valor verificado de la norma [F13]). Con ESC_ALOJ abierta, el cuello de esquina entre la butaca P6/P7 y el borde de la abertura es de 0,42 m (5.4); con ESC_SM abierta la cabina queda partida por la hoja de la tapa, por lo que solo se abre en puerto y sin pasajeros.

Para el umbral de 0,49 m de las puertas (único paso sin peldaño intermedio, CI03 de A7), se prevé antideslizante y dos agarraderas por lado; la alternativa de un estribo abatible de 0,25 m queda para C4.

## 5.4 Filas aceptadas con justificación
Son 9 filas (4 situaciones) que A3 no logra resolver con un cambio mínimo y acepta con justificación (A3-97, A3-100); A7 las encuentra coincidentes (C0-CI22…26). Ninguna es de operación frecuente.
TABLA|Las 9 filas aceptadas (circulacion_c06.csv, estado “NO CUMPLE – aceptada”)
| Ruta (filas) | Ancho [m] | Justificación | Alternativa si la alumna lo pide |
|---|---|---|---|
| R6c cara exterior de motor E y B (P50; 2 filas) | sin ruta (0,13–0,31 m de piso contra el forro) | no es ruta necesaria: filtros, bomba de agua, correas y alternador están al frente e interior; la atención es por 3 caras [NV: manual del fabricante, A4-60.1b] | ninguna mínima (correr el motor 0,3 m a crujía deja el pasillo en 0,50 m: peor) |
| R11a S_LAT_E y S_LAT_B (P50 y P60; 4 filas) | 0,42–0,50 | cuello de esquina entre la butaca P6/P7 y el borde de ESC_ALOJ abierta; es ruta de ocasión: se ingresa al alojamiento por S_POP (pasillo de 0,70 m) o de perfil sin equipo | chaflanar 0,20 m las esquinas de la tapa o correr ESC_ALOJ 0,15 m a proa (choca con la consola) |
| R11c ambas tapas abiertas (P50 y P60; 2 filas) | 0,42 | se prohíbe con traba mecánica mutua [NV herraje] y cartel; cada tapa cumple abierta sola (R11a, R11b) | correr ESC_ALOJ ≥ 0,30 m a proa (choca con la consola) |
| R12 BOCA_TAD (P50; 1 fila) | 0,38 | TAD de 200 L en el bolsillo de popa de estribor de E4 junto a la escala (boca en x 10,3–10,7 m, franja de 0,35 m, de perfil); sin válvulas ni equipos, boca de limpieza anual y llenado por cubierta (A3-105) | intercambiar TAD y TAG (boca libre para el TAD; el TAG al bolsillo con desagüe a 3 m), escala a 0,50 m o tanque flexible bajo el piso de cabina |
**Definiciones distintas de A3 y A7.** Las diferencias de cifras entre los dos agentes no son contradicciones. A3 mide el ancho con un rayo perpendicular a la ruta sobre el mapa de ocupación; A7 usa el círculo inscripto máximo (distancia esquina a esquina) y el punto de llegada exacto.

Por eso en R11a A3 da 0,50 m y A7 0,42 m; en el frente de motores A3 da 1,04–1,11 m y A7 0,75 m; en la brida de BH2 A3 da 0,64 m y A7 0,52 m. Ambas son válidas, y para las 9 filas se adopta el menor valor (0,42 m), que pasa de perfil y no con hombros de 0,50 m. Las rutas de las otras 76 filas cumplen con las dos definiciones o con la de A3 con margen [EST].

## 5.5 Evacuación a la balsa y al puesto de reunión
La evacuación desde la cabina (3 salidas: S_POP, S_LAT_E, S_LAT_B, más 2 ventanas de escape de 0,60 × 0,80 m a proa del último asiento) al puesto de reunión de 3,90 m² (≥ 0,35 m²/persona para 11 personas) y a la balsa de 12 personas se calculó con A* real (`circulacion_c06_evac.csv`, 5 escenarios: central, pesimista, bloqueo de una banda, bloqueo de popa y bloqueo lateral).

Se incluyen los dos durmientes de E4 (que salen por ESC_ALOJ o por ESC_EMERG, con 2/4 s para bajar de la cucheta y 5/10 s para abrir la tapa, A3-109), el cocinero y el usuario del toilette (también por ESC_ALOJ o ESC_EMERG) y el maquinista de E3 (por ESC_E3 o ESC_SM).
TABLA|Tiempos de evacuación [EST] (Agregado 4 punto 6: ≤ 180 s)
| Modelo | Escenario central | Escenario pesimista | Margen respecto de 180 s | Quién gobierna |
|---|---|---|---|---|
| A* real sobre el mapa de ocupación (c06, A3-95, A3-109) | 125,4 s al puesto de reunión (120,4 s a la balsa) | 174,9 s (164,9 s a la balsa) | 54,6 s / **5,1 s** | durmiente de E4 (CU_E por ESC_ALOJ y la puerta; +60 s de reacción [EST]) |
| Modelo simple por distancias, velocidades y flujo (c04, 4.6.2.11) | 71 s | 123–126 s | 109 s / 54 s | cabina: tiempo de colocación del chaleco (30–60 s) |
**Los dos modelos no se contradicen:** el simple no incluye a los durmientes de E4 ni las colas en la escalera, que sí tiene el A*, y por eso su resultado es menor. Se adopta el de A* (125/175 s; A7 reproduce 175,2 s) como estimación de proyecto, **con un margen de solo 5 s en el caso pesimista** (no de 55 s: el margen de 54,6 s es el del caso central); el supuesto dominante es el +60 s del durmiente [EST], y la mitigación es operativa (alarma audible en E4, chaleco colgado en la cabecera de cada cucheta).

El resultado sigue siendo una estimación [EST] y no la prueba del Agregado 4, que realiza la Prefectura. Con el escenario de durmientes (+60 s) como hipótesis a confirmar en C4.

## 5.6 Condiciones de uso y puntos abiertos
- ESC_SM abierta solo en puerto y sin pasajeros; nunca las dos tapas abiertas a la vez (traba mutua [NV: herraje, fabricante], cartel); mástil abatible; ventanas de escape con asa y estribo exteriores (tercera vía).
- Los centros de los equipos movidos por los ajustes (TAB, CO₂, ESC_AUX, mástil, ESC_ALOJ, butacas, WC y cocina en L, TAN y TAG) y sus masas son [EST] (A3-98, A3-102); el Agente 4 los recalcula en C3. El TAN quedó con 0,80 m de largo (x 11,2–12,0 m, 118 L útiles; A4-76), en el CSV de tanques y en los planos.
- Abiertos [NV]: manual del fabricante del motor (atención por 3 caras, lado de servicio), herraje de traba de tapas, ficha del reductor y cárter, evacuación real ante la Prefectura, tiempos de colocación de chalecos.
- La altura y los anchos de la prueba son geométricos: no incluyen movimiento del buque (aceleración 0,27–0,43 g en cabina, 4.3.3) ni equipos personales de más de 0,60 m de hombros.
APAISADO
VISTA|entregables/C0/planos/vistas/C0_plano_circulacion_cubierta.png|Plano de circulación C0-CI-01: nivel N0, cubierta principal (rutas R1, R2, R3, R6b, R7, R8, R9 y R10 con flechas, anchos mínimos acotados y figuras a escala).
VISTA|entregables/C0/planos/vistas/C0_plano_circulacion_tapas.png|Plano de circulación C0-CI-01: cabina con ESC_ALOJ abierta, con ESC_SM abierta y con ambas (prohibido), con los cuellos de esquina de 0,42 m.
VISTA|entregables/C0/planos/vistas/C0_plano_circulacion_maquinas.png|Plano de circulación C0-CI-01: sala de máquinas E3 (operación y servicio con ESC_SM rebatida), anchos al frente de motores, reductor y BH2, y E2/E1.
VISTA|entregables/C0/planos/vistas/C0_plano_circulacion_evacuacion_simbologia.png|Plano de circulación C0-CI-01: evacuación R8 a la balsa y al puesto de reunión (tiempos [EST]) y simbología.
VISTA|entregables/C0/planos/vistas/C0_plano_circulacion_escaleras.png|Plano de circulación C0-CI-01: escaleras ESC_ALOJ y ESC_SM (pendiente, peldaños, rellanos, g + 2h) y perfil de alturas libres.
VISTA|entregables/C0/planos/vistas/C0_plano_circulacion_tablas.png|Plano de circulación C0-CI-01: tabla de rutas, filas aceptadas, definiciones A3/A7 y notas.
VERTICAL

# 6. Conclusiones y temas abiertos para C1 a C5
**Conclusiones.**
- (a) Los buques modelo se eligieron por una matriz multicriterio: BWB Pilot 20 WP (88,0 puntos), BWB Pilot 22 WP (87,0) y Hart ORC 181 (82,0, solo para el arreglo), con ZEYA LP, Defiant 64 y Damen 2205 como referencias y ORC 156 y Cheoy Lee descartados por Lw < 16 m. Las dimensiones no se escalan de un modelo ni salen de regresiones (todas con R² < 0,8, 2.2): resultan del cierre por pesos y de la forma, y se contrastan con la interpolación de los BWB.
- (b) El perfil operacional (Bahía Blanca más Río de la Plata) fija LOA = 21 m por el Agregado 2. El cierre ascendente por pesos da, en la condición de diseño (plena carga), Δ = 34,40 t (banda 32,56–36,47 t por el casco; rosca 28,61 t con casco de aluminio de 12,5 t, banda 10,9–14,3 t, [NV] hasta C3, margen de diseño 3,73 t, + porte bruto 5,80 t) con T = 0,976 m en Lw/2 con asiento (T0 con quilla paralela 0,984 m; referencia hidrostática 0,98 m; navegacional con hélices 1,28 m); la carena a T = 0,980 m (casco con astilla de proa P1 y p_c 1,3) desplaza 34,55 t sin túnel y 34,11 t con el vacío del túnel.
- (c) La resistencia a 21 kn es 40,3 kN (Savitsky acotado; 40,9 kN con el túnel [EST]), corroborada por la serie NTUA (39,3 kN central, banda −8 a +5 %) y por debajo de la cota de Mercier–Savitsky (57,2 kN, solo referencia / orden de magnitud). La P_B de servicio es 977 kW y la MCR requerida 1 118 kW (serie B con túnel, [REF / orden de magnitud]); 2 × 551 kW (1 102 kW; déficit de +1,4 % frente a la MCR requerida, margen de servicio 13,4 % < 15 %) dan 23,9 kn al 90 % de MCR en calma y 21,8 kn con +15 % de resistencia (4.11 cumple).
- (d) La propulsión es de dos hélices de paso fijo de 1,00 m (5 palas, Ae/A0 0,90, P/D 1,076, 770 rpm) en túnel parcial (d/D 4 %, α 12°), con ejes paralelos a crujía (y = ±1,10 m), ε = 7,33° (ε geométrico; ψ hidrodinámico 11,32°), motor D16 MH + reductor angular ZF 2050 A (10°). El túnel pasó de descartado (v13) a necesario (v14): sin él la punta de pala queda a 0,010 m del fondo, y la alternativa convencional (D 0,92 m, Z 4, ε 9,81°) quedaba “todo al límite”; su costo es +1,3 % de R (Blount F17 y la penalidad de A4-33 [EST]; Borda F24 y Ellis–Alder F25 solo como cota cualitativa a Fn_∇ 3–4). La caja motor–reductor está a z = 0,70 m (+0,03 m) y el reductor desciende 0,38 m [NV]. Quedan abiertos: ventilación a baja velocidad, huelgo punta–techo de 0,042 m (tolerancia ±0,010 m) y Keller sin margen si T +5 % (C2).
- (e) El combustible útil de 4 315 L, con 247 L/h = 11,77 L/MN de diseño, da 367 MN a 21 kn (306 MN con 20 % de reserva) y cubre la misión de 300 MN con una reserva real del 22,3 % (cumple por solo +1,9 % sobre los 360 MN exigidos; 363 / 302 MN con la cota sin crédito de eje); a 15,5 kn son 418 MN (10,31 L/MN, orientativo, cadena η_{o} 0,58 de C0, solo orden de magnitud).
- (f) La habitabilidad (2 cuchetas, toilette y cocina eléctrica, **todo bajo cubierta en E4**), el parabrisas a 15° con visera y vidrio 12+12 mm, las condiciones de mantenimiento de la sala de máquinas (parche de 2,20 × 1,30 m, cáncamos de ≥ 2 t SWL, paneles E4, extracción por partes) y las correcciones de la auditoría normativa (escaleras de 51,3° y 59,3°, escapes de 0,70 × 0,70 m, puertas de 1,95 m, alturas netas) y de circulación (butacas de la fila 1 0,10 m a popa, ESC_ALOJ, ESC_SM rebatible, mástil a x 8,30 m, TAB x 2,64–3,45 m, parche de cubierta) quedan incorporadas; el arreglo cumple 130 de 142 verificaciones y las 12 restantes quedan con “falta dato” [NV] (la cobertura de hélice de la v13 pasa a ser el cielo del túnel, que cumple).
- (f2) La **prueba de circulación** (sección 5) recorre 85 rutas (11 butacas, 3 puertas, 2 escaleras de cabina, cubierta, E1–E6, techo, tapas abiertas y el alojamiento bajo cubierta): 76 cumplen y 9 filas (4 situaciones: cara exterior de motores, R11a desde las puertas laterales, R11c con ambas tapas, boca del TAD) se aceptan con justificación y condición de uso; la evacuación da 125 s (central) y 175 s (pesimista) contra 180 s [EST], con un margen real de solo 5 s en el caso pesimista (el durmiente de E4, +60 s, domina).
- (g) Las condiciones de carga cumplen el criterio de asiento estático ≤ 0,5° (A3-80, A4-57): +8,0 cm por popa (0,24°) en plena carga y 7,3 cm por proa (0,21°) en llegada; el GMt es 2,69 m sin asiento (2,82 m con asiento) en plena carga y el mínimo de C0 es 2,43 m (C7) / 2,44 m (llegada, con asiento), KG = 1,798 m y KMt = 4,488 m (4,622 m con asiento). LCG − LCB = −1,13 / −1,22 / +1,03 % Lw (plena / salida / llegada; > 1 % en las dos primeras, objetivo blando [EST]; excepción documentada).
- (g2) El **casco de referencia de la alumna** (3.2.1) aportó una sola adopción, la entrada más fina con p_c 1,3; no se adoptan la V profunda de proa (propuesta separada sin crédito), la manga de 4,5 m, la quilla recta hasta la roda ni el puntal plano. El peso del casco de 12,5 t se auditó con Grubišić y Begović (2.6.3): su cota inferior de 8,5–9,1 t no reemplaza al escantillonado.
- (h) Las cifras se cerraron por debate entre los Agentes 3 y 4 (Anexo F) y todas llevan su banda; las que dependen de datos no verificados ([NV]) se enumeran a continuación.
**Temas abiertos para C1 a C5** (de `equipo/lista_de_tareas.md`, “Temas abiertos que pasan a C1–C5”, con responsable de etapa):
TABLA|Temas abiertos para C1–C5
| Etapa | Tema | Origen | Nota |
|---|---|---|---|
| C1 (estabilidad) | GMt ≈ 2,5–2,9 m (alto: rolido rápido, confort); criterios de estabilidad intacta aplicables (no hay fuente en `fuentes/`), KG crítico, aberturas de inundación, condición de embarco con prácticos en cubierta (+0,3 m de KG [EST]), superficie libre, volumen de apéndices (0,3–0,5 m³); escora por consumo desigual de combustible (≈ +2,3° con un tanque al 10 %); si el rolido fuera excesivo, evaluar CB = 0,30 (2.11.1) | 2.10, 2.11; A4-28 | usar el menor GMt de cada condición (llegada con asiento: 2,45 m; C7: 2,43 m) |
| C1 | Peso en rosca: masas [EST] de habilitación y electricidad (0,581 + 0,100 t) sin fuente, casco de aluminio 12,5 t (banda 10,9–14,3 t) por escantillonado preliminar [NV: ISO 12215-5/12216 en C3]; riesgo de rosca +10 % adicional al margen del 15 % (v13: Δ 35,49 t con casco de 12,5 t; 37,81 t con 14,33 t; en v14 la reserva de combustible quedaría bajo el 20 %); masas [NV] de motor y reductor (D16 MH + ZF 2050 A, pesos secos 3,95–4,20 t) y [EST ±30 %] de túnel y hélices (0,201 t); prueba de inclinación virtual | A4 “Puntos no cerrados” | cubiertas hoy por el margen del 15 % |
| C1 / C2 | Calado bajo (0,976 m de casco, 1,28 m con hélices navegacional): vigilar francobordo y compatibilidad con el canal de Bahía Blanca | R-07, 2.11.1 | |
| C2 (propulsión) | Resistencia con ensayo de remolque o CFD (Savitsky fuera de validez con Lk > Lw, incertidumbre ±20–30 %; Series 62, Compton, Mercier a 12–16 kn); spray rails descartados en C0 (A3-79): evaluar su efecto | A4-34; 2.8.2; 3.5 | NTUA como contraste (−8 a +5 %) |
| C2 | Hélice y túnel: diagrama del fabricante (Burrill/Gawn [NV]; η_{o} 0,687 de la serie B [REF]), Keller con K 0,2 sin margen si el calado sube 5 % (Ae/A0 0,906 contra 0,90), ventilación a baja velocidad con el cielo 0,124 m bajo C7, huelgo punta–techo de 0,042 m (±0,010 m), ensayo o CFD del túnel (+1,3 % de R [EST], banda 0…+2,5 %), ψ = 11,32° y pérdida de 0,25 %/° [EST] (huelgos de Gerr F19), descenso real del reductor angular (0,38 m [NV]) e inclinación admisible del D16 MH (2,67°), rating de 551 kW por motor [NV: ficha], MCR requerida 1 118 kW contra 1 102 kW instalados (margen 13,4 % < 15 %) y autonomía al límite (+1,9 %; palancas de A4-176), tramo de eje expuesto de 2,38 m, diámetro táctico ≤ 3 L (4.10) | A4-175/176, A3-188/190, F16, F17, F19 | decisión del túnel parcial a confirmar con ensayo o CFD |
| C2 / 4.3.3 | Aceleración vertical en el puesto de mando (0,27 g en el LCG, 0,36–0,43 g a proa; ±40 %) y rolido: verificar con un programa de comportamiento en olas; Savitsky–Brown no está en `fuentes/` | 3.5; A3-N03 | riesgo declarado |
| C3 (estructura) | Escantillonado según reglas de clasificación (BV, ABS, DNV HSC; aleaciones 5083/6082 sin fuente verificada), bancadas del cárter, refuerzos de tanques integrales, resistencia de tapas, puertas y ventanas de escape, estructura de techo ≤ 0,10 m (altura neta de cabina 2,00 m, margen 20 mm; alojamiento 2,001 m, margen 21 mm sobre 1,98 m), espesores del casco por ISO 12215-5/12216 (casco 12,5 t [NV]), rocker y cierre de pantoque como soluciones de volumen | A3-44/51 | confirmar al escantillonar |
| C3 / C4 | Brazolas contra tapas enrasadas en cubierta de embarco; pasamanos, peldaños y escalas verticales (ISO 14122-3 completa e ISO 14122-4 pendientes; Workboat Code cap. 6 y 15 y Ord. 3-19 pendientes) | R-12, N-02/03/06 | |
| C4 (seguridad) | Prueba de evacuación en ≤ 3 min (estimación de 125–175 s con A* real y 71–126 s con el modelo simple [EST]; margen pesimista de 5 s; herraje de traba mutua de tapas [NV]; asa y estribo de las ventanas de escape), extinción fija, detección, cocina (detector y extintor), equipos del Agregado 3 y ubicaciones, fondeo y amarre, interpretación de 4.8.3 con la cabina sobre la sala de máquinas (consulta a la Prefectura), accionamiento de puertas y ventanas de escape, escala de práctico en la roda de 3,05–3,40 m | A3-46; N-35, N-44/45 | |
| C5 (sistemas) / mantenimiento | Plano de instalación del motor (lado de servicio, envolvente, luz tapa–viga de 0,18 m), parche de cubierta y cáncamos (SWL ≥ 2 t), paneles E4 de tanques, procedimiento de extracción por partes; balance eléctrico detallado (alternadores 24 V de 100 A, inversor de 3 kVA, banco de 200 Ah, climatización [EST]; ubicación de baterías según 4.9.7; decisión sobre un grupo electrógeno de ≈ 6 kW si el armador exige hotel prolongado con motores parados); sistema de combustible con trasiego y cruce y sin tanque de servicio; instrumentos 4.7.2; ventilación de la sala de máquinas y del alojamiento (ruido en cucheta < 70 dB(A)); tuberías y aguas negras | A4-29, A3-37/38, A3-83, A4-60 | sin grupo electrógeno (A4-29, A4-58) |
| Operación | Distancias de Bahía Blanca estimadas (sin carta del SHN); decisión de la alumna sobre el traslado a la Recalada (≈ 398–420 MN [EST], ahora 109–115 % del combustible útil con 11,77 L/MN: escala en Quequén o Mar del Plata; ni siquiera el tanque geométrico de 4 610 L alcanza); estadística de olas y corrientes de Bahía Blanca; puerto de asiento (Puerto Rosales o Ing. White) | 1.2.2 | |
| Fuentes [EST] | Rangos de CP, CM, CWP y LCB de Series 62, Compton, Blount–Fox, Larsson–Eliasson; KG/D (Watson/Parsons); permeabilidades (HSC, SOLAS II-1); Adkins–Liebeck y Keller (propulsión); sfoc a carga parcial (×1,05 [EST]); criterio de trimado ±1 % Lw | 2.5, 2.8.3, 2.11 | pedidos al Agente 2 |
Valores no cerrados: contraste con Series 62 o Mercier a 12–16 kn, fichas reales de reductor, motor y ηG, η_o (0,687 [REF]), descenso de 0,38 m, túnel (ventilación, huelgo, costo en R) y ψ (C2), GMt y estabilidad (C1), estructura y casco de 12,5 t (C3), evacuación real y seguridad (C4), electricidad (C5).

# Referencias
- [1] Prefectura Naval Argentina, Ordenanza 4-17 (Practicaje, lanchas de prácticos), con Agregados 1 a 4. https://www.argentina.gob.ar/sites/default/files/2019/03/1-2017-4.pdf (copia local en contexto/normativa/).
- [2] Departamento de Ingeniería Naval, Proyecto Final, Consigna Nro. 0 “Proyecto básico” (contexto/texto/C0_Proyecto_Basico.txt).
- [3] fuentes/buques_modelo.md y buques_modelo.csv (F01); fuentes/F09_BWB_Pilot_20_22_WP.md; fuentes/F10_consumos_lanchas_practicos.md. BWB Pilot 20 WP: https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-20-WP.pdf ; BWB Pilot 22 WP: https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-22-WP.pdf ; Damen Stan Pilot 2205: https://damen.com/vessels/high-speed-crafts/stan-pilots/stan-pilot-2205-frp ; ZEYA LP: https://comexonline.com.ar/noticias/val/62670/grupo-servicios-maritimos-incorporo-la-lancha-de-practicos-zeya-lp-un-paso-adelante-en-la-innovacion-y-seguridad-maritima.html ; Holyhead 15 m: https://pdf.nauticexpo.com/pdf/holyhead-marine-services/15m-pilot-boat/32852-135957.html ; Metal Shark Defiant 64 (contexto/material_ana/Defiant_64_-_Pilot.pdf).
- [4] fuentes/perfil_operacional_local.md (F02): La Nación, qué hacen los prácticos: https://www.lanacion.com.ar/economia/que-hacen-los-practicos-y-por-que-son-fundamentales-para-el-comercio-nid04082026/ ; pontón Recalada: https://www.lanacion.com.ar/sociedad/ponton-recalada-la-ultima-frontera-comercial-del-rio-de-la-plata-nid2200921/ ; Prefectura, estacionario Recalada: https://www.argentina.gob.ar/node/174386 ; Decreto 405/2007 (Uruguay): https://www.impo.com.uy/bases/decretos-reglamento/405-2007 ; Puerto Rosales: https://nabsa.com.ar/ports/bahia-blanca.html ; Bahía Blanca (distancias): https://www.findaport.com/port-of-bahia-blanca ; oleaje del Río de la Plata exterior (INA): https://www.ina.gob.ar/ifrh-2014/Eje4/4.25.pdf
- [5] fuentes/metodos_proyecto.md (F03): Savitsky, D., Hydrodynamic design of planing hulls, Marine Technology 1(1), SNAME, 1964; Savitsky y Brown, Marine Technology 13(4), 1976, https://trid.trb.org/View/44038 ; Radojčić et al., FME Transactions 54(2), 2026, https://simlab.mas.bg.ac.rs/_media/istrazivanje/fme/vol54/2/8_d._radojcic_et_al.pdf ; Watson/Parsons y Larsson–Eliasson (bibliográficos, no verificados).
- [6] fuentes/motores_preliminar.md (F04) y, para la v14, fuentes/F49_Motores_marinos_alta_velocidad_500-650kW.md, F50_Reductores_con_angulo_ZF_TwinDisc_Reintjes.md y F53_Motores_reductores_dimensiones_inclinacion_estado.md (Volvo Penta D16 MH 551 kW a 1 900 rpm; ZF 2050 A, i 2,467, 10°, 350 kg). Scania DI13 (clase usada en v13): https://www.scania.com/content/dam/group/press-and-media/exhibitions---events/smm-2024/scania-marine-power-solutions-product-range.pdf ; Scania DI13 304M: https://scania.com/content/dam/scanianoe/market/us/experience-scania/news-and-events/DI13304M_662kW.PDF ; Volvo Penta D16MH (fichas BWB).
- [7] fuentes/metodos_ampliacion.md (F05): Varda et al., SORTA 2012 (Mercier–Savitsky, Lahtiharju): https://core.ac.uk/download/34008607.pdf ; Grubišić y Begović (predicción de rosca); masa por persona de 75 kg (MGN 347, MCA).
- [8] Pantocarène / Hart Marine, ORC 181.P-sr, plano de arreglo general N° 2M71003-PL01 (contexto/material_ana/ORC181-GA_end-1_-_MODELO_1.jpg).
- [9] Hart Marine, ORC 156.P-se, plano de arreglo general (contexto/material_ana/ORC_156_-_MODELO_2.jpg); modelo descartado (Lw < 16 m).
- [10] Cheoy Lee Shipyards, 15 m Pilot Launch (contexto/material_ana/Pilot_Launch_Cheoy_Lee_-_MODELO_3.jpg); modelo descartado (Lw < 16 m).
- [11] Planilla de lanchas de prácticos de la alumna (contexto/material_ana/Datos_Proyecto_Final.xlsx); no se usan las columnas de combustible ni de autonomía.
- [12] Decisiones del equipo: equipo/decisiones_agente3.md (A3-01 a A3-208) y equipo/decisiones_agente4.md (A4-01 a A4-188), con los cálculos reproducibles en calculos/agente3/ y calculos/agente4/; selección de modelos: calculos/agente3/seleccion_modelos/.
- [13] Modelo de casco y tanques: calculos/agente3/casco.py, calculos/agente3/c04_cierre_trim.py (tanques v14); valores finales: calculos/agente3/salida_c04/valores_finales_C0.md, equipo/registro_cambios_v14.md y calculos/agente4/cierre_v14/salida/ (A4-174…181); verificaciones independientes: equipo/verificaciones_agente7.md (C0-CL01…28 para v13; V14-01…32 para v14).
- [14] Serie NTUA de doble pantoque: Grigoropoulos, G. y Loukakis, T., resistencia de la serie sistemática (1999, SNAME Trans. 110, 2002; olas regulares, 2010); fichas fuentes/F06_NTUA_1_Resistencia_doble_pantoque_1999.md, F07_NTUA_2_Resistencia_Parte_I_2002.md y F08_NTUA_3_Olas_regulares_2010.md; PDF en contexto/material_ana/NTUA/.
- [15] Normas usadas solo por analogía (extractos verificados): fuentes/F11_HSC_Code_cap4_escape.md (HSC Code 2000 cap. 4.7), F12_SOLAS_II2_reg13_escape.md (SOLAS II-2/13), F13_ISO_14122-3_9094_15085_parcial.md (solo 600 ≤ g + 2h ≤ 660 mm verificado), F14_PNA_ordenanzas_busqueda.md y F15_Workboat_Code_3_pendiente.md (pendientes).
- [16] Túnel y huelgos de hélice: fuentes/F17_Blount_Propeller_Tunnels.md (Blount, Design of Propeller Tunnels for High-Speed Craft, leído con figuras 1 y 3), F18_huelgos_otras_fuentes.md (huelgos de otros fabricantes, no verificados); fuentes/F16_Gerr_tuneles_huelgos.md (Gerr: texto no accesible, no se atribuye ningún valor); fuentes/F19_Gerr_huelgos_captura.md (huelgos de Gerr, captura); fuentes/F24_Borda_1982_Tunel_40pct_posicion_helice.md y F25_Ellis_Alder_1977_Tunel_profundo.md (túnel, solo cota cualitativa); hélice serie B y cavitación: fuentes/F45_Wageningen_B_series_polinomios_Oosterveld_vanOossanen.md, F46_Cavitacion_Burrill_Keller_criterios.md, F51_Wageningen_B_coeficientes_KT_KQ.md y F52_Cavitacion_Keller_Gawn-Burrill_estado.md (serie B: sin R² ni n informados, [REF]).
- [18] Material de Ana sobre la mar de la zona: fuentes/F62_Ana_carta_H5099_Hs_y_rosas_viento_Santa_Cruz.md (carta H-5099 con isolíneas de Hs rotuladas; lectura visual de imagen, fuente, período y percentil no confirmados [NV]; referencia / orden de magnitud).
- [17] Auditoría de la regla R² ≥ 0,8: equipo/decisiones_agente3.md y decisiones_agente4.md (A4-63…A4-68) y calculos/agente4/cierre_v14/; regresiones en calculos/agente3/c0_regresiones.json.


# Anexo A. Tabla de offsets (resumida)
Offsets del casco v14 (astilla de proa P1 y p_c 1,3; idénticos a los de v13: el túnel es un vacío local, A3-187) cada cuatro cuadernas (cada 2 m). Semimangas a estribor y alturas desde la línea base, en metros; la tabla completa (cuadernas #0 a #41 cada 0,5 m, semimangas a z = 0 a 3,5 m cada 0,25 m) está en `modelo/casco/offsets_semimangas.csv` y en formato largo en `offsets_puntos.csv` (copias de `calculos/agente3/salida_c03/`).
TABLA|Offsets resumidos (cuaderna #0 = Ppp; #39 = Ppr)
| Cuaderna | x [m] | z quilla [m] | y pantoque [m] | z pantoque [m] | y trancanil [m] | z trancanil [m] | z cubierta crujía [m] |
|---|---|---|---|---|---|---|---|
| #0 | 0,000 | 0,3419 | 2,5070 | 1,0608 | 2,7900 | 2,5500 | 2,6058 |
| #4 | 2,000 | 0,2512 | 2,6733 | 1,0593 | 2,9502 | 2,5092 | 2,5682 |
| #8 | 4,000 | 0,1744 | 2,7250 | 1,0410 | 3,0000 | 2,4790 | 2,5390 |
| #12 | 6,000 | 0,1116 | 2,7178 | 1,0166 | 3,0000 | 2,4636 | 2,5236 |
| #16 | 8,000 | 0,0628 | 2,4957 | 0,9279 | 3,0000 | 2,4534 | 2,5134 |
| #20 | 10,000 | 0,0280 | 2,1858 | 0,8308 | 3,0000 | 2,4508 | 2,5108 |
| #24 | 12,000 | 0,0111 | 1,8258 | 0,7550 | 2,9753 | 2,5044 | 2,5639 |
| #28 | 14,000 | 0,0340 | 1,4283 | 0,7180 | 2,8334 | 2,6000 | 2,6567 |
| #32 | 16,000 | 0,1510 | 1,0003 | 0,8165 | 2,4702 | 2,7109 | 2,7603 |
| #36 | 18,000 | 0,4774 | 0,5459 | 1,0957 | 1,7816 | 2,8732 | 2,9089 |
| #39 | 19,500 | 0,9800 | 0,1899 | 1,2800 | 0,9888 | 3,0500 | 3,0698 |
| #40 | 20,000 | 1,5074 | 0,0685 | 1,6283 | 0,6633 | 3,1485 | 3,1618 |
| #41 | 20,500 | 2,4850 | 0,0000 | 2,4850 | 0,3043 | 3,2858 | 3,2919 |


# Anexo B. Hidrostáticas
Tabla hidrostática del casco final con astilla de proa P1 y p_c 1,3 **con el vacío de los dos túneles de hélice (v14)**, agua de mar (ρ = 1,025), asiento 0, sin apéndices. Archivo completo cada 0,05 m (la fila T = 0,98 m, en negrita, es de `resumen_c03.txt`; su KMl está interpolado): `calculos/agente3/salida_c03/hidrostaticas_mar_1025.csv` (y agua dulce en `hidrostaticas_dulce_1000.csv`; las tablas v13 sin túnel están en `hidrostaticas_*_sin_tunel.csv`). Los coeficientes de fineza (CB 0,335, CP 0,712, CM 0,471, CWP 0,726 a T = 0,98 m) corresponden al casco sin el vacío (2.5).

Para T < 0,6 m la flotación pierde la popa (rocker) y Lwl < Lw. Los valores de diseño a T = 0,98 m son los de la fila exacta de la tabla (no interpolar entre 0,95 y 1,00 m); no son una condición de carga (2.1.1).
TABLA|Hidrostáticas por calado con túnel (fila T = 0,98 m con los valores exactos de la hidrostática de referencia)
| T [m] | ∇ [m³] | Δ [t] | LCB [m] | KB [m] | Awp [m²] | LCF [m] | KMt [m] | KMl [m] | TPC [t/cm] | MTC [t·m/cm] | ∇ vacío [m³] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,30 | 1,83 | 1,87 | 10,095 | 0,218 | 16,0 | 9,429 | 1,324 | 116,8 | 0,165 | 0,112 | 0,000 |
| 0,40 | 3,88 | 3,98 | 9,547 | 0,290 | 25,1 | 8,794 | 1,825 | 111,5 | 0,257 | 0,227 | 0,000 |
| 0,50 | 6,84 | 7,01 | 9,161 | 0,360 | 34,4 | 8,490 | 2,359 | 96,4 | 0,347 | 0,345 | 0,013 |
| 0,60 | 10,63 | 10,90 | 8,966 | 0,429 | 43,8 | 8,331 | 2,937 | 83,7 | 0,431 | 0,465 | 0,129 |
| 0,70 | 15,28 | 15,66 | 8,853 | 0,496 | 53,2 | 8,238 | 3,537 | 73,6 | 0,524 | 0,587 | 0,331 |
| 0,80 | 20,95 | 21,47 | 8,707 | 0,566 | 61,9 | 8,114 | 4,017 | 64,1 | 0,634 | 0,700 | 0,429 |
| 0,90 | 27,52 | 28,21 | 8,547 | 0,634 | 69,4 | 7,958 | 4,327 | 56,1 | 0,711 | 0,802 | 0,429 |
| 0,95 | 31,07 | 31,85 | 8,476 | 0,667 | 72,7 | 7,886 | 4,438 | 52,8 | 0,745 | 0,852 | 0,429 |
| **0,98** | **33,28** | **34,11** | **8,435** | **0,687** | **74,5** | **7,846** | **4,490** | **51,1** | **0,764** | **0,882** | **0,429** |
| 1,00 | 34,78 | 35,65 | 8,409 | 0,700 | 75,7 | 7,821 | 4,518 | 50,0 | 0,776 | 0,902 | 0,429 |
| 1,10 | 42,58 | 43,65 | 8,296 | 0,764 | 79,4 | 7,814 | 4,307 | 44,4 | 0,814 | 0,977 | 0,429 |
| 1,20 | 50,61 | 51,88 | 8,228 | 0,825 | 81,2 | 7,923 | 3,937 | 39,3 | 0,833 | 1,022 | 0,429 |
| 1,30 | 58,83 | 60,30 | 8,193 | 0,885 | 83,1 | 8,025 | 3,679 | 35,4 | 0,852 | 1,066 | 0,429 |
| 1,40 | 67,23 | 68,91 | 8,178 | 0,943 | 84,9 | 8,122 | 3,497 | 32,3 | 0,871 | 1,108 | 0,429 |



# Anexo C. Reproducción de los cálculos y del informe
Cálculo del casco v14 (astilla de proa P1 y p_c 1,3 en `casco_params.json`, sin cambios; el túnel es el vacío de `c0_v14.py`): `cd calculos/agente3 && python3 c03_genera.py` (**no correr `c03_ajuste.py`**: tiene p_c = 1,6 fijo y pisaría `casco_params.json`, A3-119); arreglo, trimado y valores finales, en este orden y sin `-I`: `python3 c04_arreglo.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c06_circulacion.py && python3 c04_valores_finales.py` (evacuación: `c04_evacuacion.py`, llamado por `c04_arreglo.py`).

Selección de modelos: `cd calculos/agente3/seleccion_modelos && python3 seleccion_modelos.py`. Contraste NTUA: `c0_ntua_contraste.py`, `c0_ntua_aceleracion.py`, `c0_ntua_variantes.py`. Casco de Ana: `c08_iges.py`, `c08_casco_ana.py`, `c08_analisis.py`, `c08_variante_proa.py` (salida en `salida_c08/`).

Cierre v14 de pesos, potencia y combustible (A4-174…181): `cd calculos/agente4/cierre_v14 && python3 -I a4_174_pesos_condiciones_v14.py && python3 -I a4_175_helice_tunel_v14.py && python3 -I a4_176_gz_v14.py` (salida en `salida/`; los cierres v11 a v13 quedan como historia). Cifras de este informe recalculadas: `python3 entregables/C0/scripts/calc_c0_v14.py` (resistencia, NTUA, Mercier–Savitsky, consumo) y `python3 entregables/C0/scripts/figuras_c0.py` (figuras v14 de calado, coeficientes y curva R–PE).

DXF 3D de tanques: `python3 entregables/C0/scripts/tanques_dxf_c0.py`; actualización del paquete del modelo: `python3 entregables/C0/scripts/actualiza_modelo_c0.py`; IGES del casco: `python3 entregables/C0/scripts/casco/genera_iges_casco.py`. Planos: `cd entregables/C0/scripts && python3 planos_lineas.py && python3 planos_arreglo.py && python3 planos_secciones.py && python3 planos_circulacion.py` (DXF, PDF y PNG a 220 dpi, más recortes en `planos/vistas/`; las trazas de circulación v14 se regeneran con `gen_rutas_v14.py`).

Informe: `python3 entregables/C0/scripts/genera_informe_c0.py` (genera `informe_C0.docx` desde `informe_C0.md`). Paquete del modelo para Maxsurf: `entregables/C0/modelo/` (ver `LEEME.md`).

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
| A3-48…A3-53 | Eje y ψ, sin túnel ni pocket, hélice D 0,90 m, alineación y ratificación del cierre (superado por la v14: túnel parcial, hélice D 1,00 m, ejes paralelos) |
| A3-54…A3-64 | Formas contra Fung/NPL/Mercier, P7 parcial (ε, ψ, huelgo, motores +0,5 m, hub 0,152, mantenimiento), parabrisas a 15° con visera y spray rails (propuestas, ronda 1) |
| A3-65…A3-76 | Ronda 1 del debate: cierre de Δ/T/KG/LCG, trimado, GMt, Savitsky acotado, η_o y MCR, consumo y autonomía, tanque, huelgos de Gerr, ε contra ψ, túnel descartado, contraste con la BWB |
| A3-77…A3-83 | Ronda 2: tanque final 4 315 L, vidrio 12+12, spray rails descartados, criterio de asiento ≤ 0,5°, mantenimiento de la sala de máquinas, tabla v9 |
| A3-84…A3-87 | Ronda 3: casco de aluminio 12,5 t (banda 10,9–14,3 t), 2 × 551 kW, β ± 2° y ancho de cabina, auditoría de la regla R² |
| A3-88…A3-90 | Ronda 4: cierre v10 (superado), caja motor–reductor subida 0,08 m, regeneración y verificaciones |
| A3-91…A3-99 | Ronda 5: método y resultados de la prueba de circulación (A*), ajustes de circulación, hallazgos abiertos, evacuación con A*, cambios geométricos v11, efecto en masas, datos para el plano |
| A3-100…A3-103 | Cierre v11 (superado): resolución de los abiertos de A7 (TAB, TAN, ESC_SM), verificaciones (131) y archivos finales |
| A3-104…A3-109 | Camas, cocina y toilette bajo cubierta en E4, tanques de agua y descargas, ventilación, pruebas de circulación y evacuación (85 rutas), efecto en masas, centros, trimado y escora; respuesta a las observaciones de A7 (cierre v12, superado) |
| A3-110…A3-113 | Casco de referencia de la alumna (casco de Ana): lectura del IGES, hidrostáticas, verificaciones de la Ordenanza, qué adoptar (p_c 1,3) y qué no (3.2.1) |
| A3-114…A3-117 | Revisión de A4-79…84: casco por áreas de Grubišić (12,5 t se mantiene; 9,1 t como cota inferior), casillaje 1,4 t, asiento, LCG y KG |
| A3-118…A3-120 | Ratificación del cierre v13 de A4, aplicación de “Para A3” (regeneración del casco, el arreglo y las salidas) y verificación bajo el casco p_c 1,3 (142 verificaciones: 129 / 12 / 1) |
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
| A4-20 | Ratificación del cierre (superada) |
| A4-21…A4-26 | Método NTUA, diagnóstico de consumo frente al BWB, recalibración, potencia instalada y habilitación |
| A4-27, A4-28 | El margen de diseño suma; cierre con casco P1 |
| A4-29 | Balance eléctrico preliminar y generación |
| A4-30…A4-32 | Hélice preliminar, alternativas con y sin túnel, recomendación sin túnel (superada por A4-172…176) |
| A4-33…A4-36 | Definición del calado, Savitsky libre y acotado, reserva de combustible, cierre v6 |
| A4-37…A4-39 | Confirmación de A3-48/49/50, tanque de 4 150 L (superado), cierre v7 (superado) y autonomía contra velocidad |
| A4-40…A4-46 | Huelgos de Gerr, ε contra ψ, P7 contra P6,5, túnel descartado, tanque, cierre v8 |
| A4-47…A4-52 | Revisión de A3-54…64: ratificación con condiciones y objeción de masa y espesor del vidrio |
| A4-53…A4-58 | Reserva de combustible y tanque (4 315 L), spray rails descartados, vidrio 12+12, Savitsky acotado, criterio de asiento |
| A4-59…A4-62 | Vidrio +0,30 t, mantenimiento con tres condiciones, regeneración y tabla canónica v9 |
| A4-63…A4-68 | Auditoría de regresiones con R² medido, casco de aluminio por escantillonado, sensibilidades, η_o y MCR, tabla de auditoría |
| A4-69…A4-71 | Cierre v10 (superado; casco 12,5 t, 2 × 551 kW), choque caja motor–forro, debate con A3 |
| A4-72…A4-75 | Ratificación de A3-96…98, tabla v11 (superada; `calculos/agente4/cierre_v11/`), revisión de A3-100…103 |
| A4-76…A4-78 | Revisión de A3-104…108 y cierre v12 (superado; `calculos/agente4/cierre_v12/`), condiciones de trimado, escora y consumo alternado |
| A4-79…A4-84 | Auditoría de pesos: casco por Grubišić y Begović, casillaje con base física, grupos de rosca, banda de rosca (σ = 13,22 %), propuesta de casco y casillaje |
| A4-85…A4-90 | Casco de Ana: entrada más fina y V profunda, efecto en resistencia (orden de magnitud), seakeeping cualitativo, GMt 0,92 m del casco de Ana, espacios; ratificación de A3-113 |
| A4-91…A4-97 | Cierre v13 FINAL: casillaje 1,4 t, corrimiento de fondeo a x 16,0, p_c 1,3 sin V profunda, tabla canónica única v13 (`calculos/agente4/cierre_v13/`), qué regenerar y autocrítica |
| A3-182…A3-191 | Verificación 3D de ejes paralelos y ZF 2050 A, túnel parcial T6 (geometría `CascoTunel`), hidrostática con túnel a Δ y LCG constantes, impacto en el arreglo (salida del eje x 3,66 m, BH1/BH2) y recomendación (decide la alumna) |
| A3-192…A3-194 | Ratificación del cierre v14 de A4; objeción A3-193 (equipos de seguridad a x 16,0, no 17,0); aplicación de la v14 a C0 por autorización de la alumna |
| A3-195…A3-199 | C1 v14 preparado y ratificación de A4-181…183 (C1 y C3) |
| A4-172…A4-173 | Diseño convencional posible (sin túnel, “todo al límite”) y tabla de requisitos para la geometría con túnel |
| A4-174…A4-181 | Cierre v14: pesos y condiciones con túnel (L0, C1–C8, E1–E4, H1, I1), túnel d/D 4 % α 12° y hélice con túnel, costo del túnel, MCR, 4.11, consumo y autonomía, efecto en C1, tabla canónica v14 (A4-178), lista numérica (A4-179), autocrítica (A4-180) y cierre canónico con seguridad a x 16,0 (A4-181) |
| A4-182…A4-188 | C1 y C3 v14 (regla operativa post-avería, n_cg costero 2,50 g, C3 v14.1; erratas de A7): no cambian los valores de C0 |



# Anexo E. Verificación normativa del arreglo (tabla completa)
Tabla completa de `calculos/agente3/salida_c04/verificaciones_c04.csv` (copia en `modelo/arreglo/`), con los valores de diseño v14 del arreglo general, incluidas las filas de circulación CIRC y las correcciones A3-100, A3-118/119 y A3-192 (142 verificaciones: 130 cumplen, 12 con “falta dato” y ninguna no cumple). Las filas 47 y 48 son las de v14: huelgo punta–techo del túnel y cielo del túnel bajo la flotación (reemplaza a la cobertura de hélice de v13).

La columna “Requisito / referencia” cita el artículo de la Ordenanza 4-17 [1] y, donde esta no fija un valor, la analogía HSC Code, SOLAS II-2/13 o ISO 14122-3 [15] (V-extracto) o el criterio de proyecto [EST]; [NV] = referencia no verificada en `fuentes/`. Las etiquetas “v10 (A3-92)” de las filas de circulación son históricas; la corrida vigente es la v14 de `c06_circulacion.py` (la etiqueta fija “v11:” del script se rotula “v14:”). El texto del CSV conserva la ortografía sin tildes del archivo de A3.

TABLA|Verificaciones del arreglo general C0 v14 (Ord. 4-17; HSC/SOLAS/ISO solo por analogía)
| N.º | Ítem | Valor de diseño | Requisito / referencia | Estado |
|---|---|---|---|---|
| 1 | Butaca (ancho x prof.) | 450 x 620 mm | >= 450 x 620 (4.6.2.1) | cumple |
| 2 | Paso entre filas | 1120 mm (620 + 500; A3-96: huelgo 0,50 m para butacas exteriores) | persona-respaldo siguiente >= 120 mm | cumple |
| 3 | Pasillo central cabina = puertas | 0.70 m = puertas 0.70 m (popa y laterales) | 4.6.2.4: pasillos = ancho de puertas, >= 500 mm; 4.5: puertas >= 600 mm | cumple |
| 4 | Pasillo transversal / entre tripulantes / frente a consola | 0.71 / 0.70 (abierta ESC_ALOJ) - 1.43 (cerrada) / 0.73 m | >= ancho de puertas 0,70 m (4.6.2.4) en todos (N-15, N-16, N-17) | cumple |
| 5 | Altura NETA de cabina (cielorraso terminado - piso terminado) | 2.00 m = techo 5.05 - viga 0.09 - revest. 0.01 - piso 2.95 (margen 20 mm); ductos HVAC solo en rincones /y/>1,2, luminarias embutidas | >= 1,98 m donde transiten personas (4.6.2.8) | cumple |
| 6 | Salidas de cabina (cantidad, proa/popa, medidas) | popa crujia 0,70; laterales x 10,55 (2) 0,70; ventanas de escape a proa x 11,50-12,10 (2) 0,60 x 0,80; techo 0,36 m2 | >= 2, una a proa y otra a popa del ultimo asiento (4.6.2.5); 500 x 700 (4.6.2.6) | cumple |
| 7 | Pasillo lateral de cubierta | 1.23 m | >= 0,70 (4.4.2.3) | cumple |
| 8 | Barandas / pasamanos de cubierta | altura 0.90 m a 0.10 m del trancanil; tramos [(0.3, 1.0), (2.2, 17.0)] | >= 0,90 m y <= 1,5 m del trancanil (4.4.3); tramos = nota | cumple |
| 9 | Regala/borda | 100 mm | <= 150 mm, sin borda (4.4.4) | cumple |
| 10 | Puesto de reunion | 3.90 m2 | >= 3,85 m2 (0,35 x 11) junto a la balsa (4.6.2.10) | cumple |
| 11 | Visibilidad de embarco (4.6.1) | proa: h_min 0.77 m en x=14; popa: 1.28 m en x=7 | ver cabeza y torso (alt. >= 1,2-1,4 m) de personas en el area de embarco; estrado 0,30 m para el patron | cumple |
| 12 | Parabrisas A3-63: inclinacion y visera | 15 deg de la vertical, tope hacia proa (top out); tope x 13.31 z 4.95 = 1.15 m sobre la base; avance de visera 0.31 m < 13,5 (limite del area de embarco de proa) | IMO A.708(17) 4.2: 10-25 deg de la vertical, tope hacia afuera (anti-reflejos); NO invade el area de embarco | cumple |
| 13 | Parabrisas A3-63: ojos del patron al borde superior | 11.5 deg sobre la horizontal (borde x 13.31 z 4,95) | >= 10 deg para ver balizas/proa de buques y señales | cumple |
| 14 | Inodoro y lavabo | si (toilette en E4, bajo cubierta, x 12,50-13,90 babor; A3-104) | 4.6.3 | cumple |
| 15 | Baterias fuera del local del motor | E2 (auxiliares) | 4.9.7 | cumple |
| 16 | 2 baterias por motor | 4 baterias | 4.9.1 | cumple |
| 17 | Mamparo de colision | x=18,0 m = 7.7 % Lw desde Ppr: 1,5 m | 0,05-0,08 Lw (0,98-1,56 m) [analogia SOLAS II-1/12, EST; sin norma PNA en esta fuente] | cumple |
| 18 | Francobordo Ppr / cubierta continua | ver A3-20 | 4.3.1.2 / 4.4.4 | cumple |
| 19 | Cucheta CU_E: dimensiones | 2.00 x 0.75 m (colchon) | >= 1,90 x 0,70 m (criterio de Ana; MLC A3.1 ref. 198 x 80 cm para >= 200 GT, no aplicable) | cumple |
| 20 | Cucheta CU_E: altura libre sobre el colchon | 1.26 m | >= 0,75 m para sentarse/girar [EST, practica naval; sin norma PNA] | cumple |
| 21 | Cucheta CU_E: cabe en el casco | semimanga interior a z=1.10: 1.99 m >= y_ext 1.30 m | semimanga interior >= borde exterior del colchon + 0,05 | cumple |
| 22 | Cucheta CU_B: dimensiones | 2.00 x 0.75 m (colchon) | >= 1,90 x 0,70 m (criterio de Ana; MLC A3.1 ref. 198 x 80 cm para >= 200 GT, no aplicable) | cumple |
| 23 | Cucheta CU_B: altura libre sobre el colchon | 1.26 m | >= 0,75 m para sentarse/girar [EST, practica naval; sin norma PNA] | cumple |
| 24 | Cucheta CU_B: cabe en el casco | semimanga interior a z=1.10: 1.99 m >= y_ext 1.30 m | semimanga interior >= borde exterior del colchon + 0,05 | cumple |
| 25 | Alojamiento: altura libre del pasillo central (x 10,0-13,9) | 2.001 - 2.145 m | >= 1,98 m donde transitan personas (4.6.2.8, criterio extendido al alojamiento) | cumple |
| 26 | Alojamiento: ancho del pasillo central | 1.10 m | >= 0,70 m (= puertas 4.6.2.4) y >= 0,50 | cumple |
| 27 | Alojamiento: 2 vias de salida | escala inclinada ESC_ALOJ (pie x 12.09) + escotilla de escape 0,70 x 0,70 (0,49 m2) en x 13,25-13,95, escala vertical x 13,80 (separacion 1.71 m) | >= 2 salidas independientes (analogia 4.6.2.5-6: >= 500 x 700 y >= 0,25 m2; SOLAS II-2/13 y HSC 4.7.12 (F11-F12, V-extracto)) | cumple |
| 28 | Alojamiento: sin motores ni tanques de combustible debajo (Ord. 4.8.3) | motores x 6.5-9.0, combustible x 2,5-5,05 (v7, A4-38); cuchetas x 10.2-12.2; BH3 (x=10,0) entre ellos | 4.8.3: no instalar motores/tanques de combustible debajo de espacios de alojamiento | cumple |
| 29 | Alojamiento: distancia a la sala de maquinas | cabecera de popa de las cuchetas a 1.2 m del motor | aislacion acustica/termica/ignifuga del BH3 (A-0, [EST]); ruido < 70 dB(A) en cucheta a verificar en C4/C5 | cumple |
| 30 | Alojamiento: ventilacion | 217 m3/h (8 ren./h sobre 27.1 m3 netos); minimo 4 personas (2 durmientes + cocinero + usuario del toilette) x 30 m3/h = 120 m3/h | >= 120 m3/h [EST] | cumple |
| 31 | Toilette: inodoro marino + lavamanos BAJO CUBIERTA (A3-104) | 1.40 x 0.90 m (x 12.50-13.90, y -1.45...-0.55), puerta plegable 0.60 m sobre el pasillo; circulo util 0,68 m (franja 0,79 x 0,40 m entre inodoro y pared); frente libre al inodoro 0.79 m | 4.6.3 (viaje redondo > 1 h); local >= 0,80 x 0,90 m [EST]; frente libre al inodoro >= 0,50 m | cumple |
| 32 | Toilette: altura libre (local de uso eventual) | solado z 0.52; libre 1.92 m (x 12,5) a 1.99 m (x 13,9); pasillo de acceso 2.00-2.15 m; sentado: cabeza a z 2.10 (cielo 2.49) | >= 1,98 m donde se circule; local de uso eventual (sin marcha ni puesto de trabajo): >= 1,90 m (libre sobre peldanos de escala, A3-41); con solado 0,43 m el casco deja solo 0,25 m de ancho (justificado) | cumple |
| 33 | Toilette: inodoro y lavamanos dentro del casco | semimanga interior a z 0.80 (pedestal): 1.48 m >= 1.37; a z 0.52 (solado): 1.07 m >= 1.00 | semimanga >= borde exterior del cuerpo + 0,02 | cumple |
| 34 | Cocina: anafe electrico + pileta + heladera BAJO CUBIERTA (A3-104) | mesada z 1.26 (0.90 m sobre el piso del pasillo), 0.50 m de fondo x 1.35 m de largo (x 12.55-13.90, y 0.55-1.05); base de muebles z 0.56; heladera alto 0.67 m | sin gas a bordo; mesada 0,85-0,95 m del piso; heladera cabe bajo mesada | cumple |
| 35 | Cocina: anafe a >= 0,30 m de paredes/muebles combustibles | anafe-heladera 0.40 m (con la pileta de inox entre ambas); anafe-cucheta (colchon) 1.15 m; anafe-cielo (cubierta de Al) 1.23 m; casco y BH4: aluminio (incombustible), revestimiento incombustible 0,30 m alrededor; anafe-borde de la escotilla de escape 0.20 m | >= 0,30 m de superficies combustibles [EST, practica; sin norma PNA]; >= 0,75 m al cielo con campana [EST] | cumple |
| 36 | Cocina/toilette: no invaden el pasillo central de E4 ni la escotilla de escape | mesada en y 0.55-1.05; toilette en y -1.45...-0.55; pasillo libre /y/<=0.55 (1,10 m); escotilla de escape x 13,25-13,95 /y/<=0,35; pie de ESC_ALOJ x 12.09 < x_servicios 12.50 | pasillo 1,10 m libre (>= 0,70, 4.6.2.4); escotilla de escape sin invasion; los servicios empiezan a proa del pie de la escala | cumple |
| 37 | Cabina sin cocina ni toilette (A3-104) | cabina: 11 butacas (8 practicos + 3 tripulantes), consola, pasillos; vestibulo de popa x 7.50-8.40 libre (0.90 m) | decision de la alumna: camas, cocina y bano bajo cubierta; cabina para butacas, puesto de mando y pasillos | cumple |
| 38 | Cocina y toilette: ventilacion mecanica y extraccion sobre el anafe | cocina: zona 6.1 m3, 20 ren./h -> 250 m3/h (campana 0,55 x 0,50, ducto 150 mm, HONGO_COC); toilette: zona 4.3 m3, 12 ren./h -> 60 m3/h (ducto 100 mm, HONGO_WC); alojamiento 217 m3/h; reposicion por el hueco de ESC_ALOJ; sin ojos de buey | extraccion mecanica en cocina (>= 250 m3/h) y toilette (>= 60 m3/h) [EST]; descarga sobre cubierta de senales (R-12) | cumple |
| 39 | Descargas: aguas grises/negras por encima de la flotacion o con valvula antirretorno | pileta -> TAG (gravedad, a 1 m, pendiente >= 10 %); inodoro y lavamanos -> TAN (gravedad); vaciado de TAG por bomba 12/24 V a traves del casco a z >= 1,60 m (0.62 m sobre la flotacion 0,98 m) con valvula antirretorno + cierre; TAN por pump-out a cubierta (conexion estanca enrasada) y bypass a mar solo > 12 MN con valvula antirretorno; sin pasacascos bajo la flotacion en E4 | MARPOL Anexo IV (aguas negras) y practica ISO 8099 como REFERENCIA [NV: no esta en fuentes/; pedido al Agente 2]; Ord. 4-17 no lo trata | cumple |
| 40 | Tanques TAD/TAG/TAN junto a sus consumidores | TAG (estribor, x 11,2-12,2) a 0.75 m de la pileta (x 12,95); TAN (babor, x 11,2-12,2) a 1.24 m del inodoro (x 13.67); TAD (estribor, bolsillo de popa x 10,3-11,1) alimenta por presion; TAD frente a TAN separados 1.10 m (pasillo) | desagues por gravedad (pendiente >= 2 %) y cortos; agua potable no comparte pared con aguas servidas | cumple |
| 41 | Escape de cocina y toilette (evacuacion) | cocinero y usuario del toilette salen por ESC_ALOJ (pie x 12.09, a 1.26 m del anafe) o por ESC_EMERG (escotilla x 13,25-13,95, a 0.75 m del toilette): 2 vias independientes; ver CIRC R8 (cabina + 2 durmientes + cocinero + usuario + maquinista) | >= 2 vias de escape de todo local con personas (analogia 4.6.2.5-6; HSC 4.7.12); evacuacion <= 180 s (4.6.2.11) | cumple |
| 42 | Huelgo punta de pala - techo del TUNEL (v14; Blount F17 2.1: d/D 3-5 %), medido 3D contra la malla modificada | 0.042 m = 0.042 D (D_t 1.080 m, d/D nominal 4 %; hub z 0.2299; sin tunel el mismo disco quedaria a 0.010 m del fondo: < 0,15 D de Gerr F19, el tunel es NECESARIO); techo +-0,010 m de tolerancia | d/D >= 3 % (0,030 m) con +-0,010 m de tolerancia constructiva: huelgo nominal >= 0,040 m (A4-175; Blount F17 [NV texto]); fuera del tunel Gerr F19 0,15-0,20 D | cumple |
| 43 | Inclinacion del eje eps (definicion A4-41: hub-brida vs horizontal) y psi (eje-flujo) | eps 7.33 grados (3D) / 7.33 (x-z); psi 11.32 grados (tau 3.99, planta 0.00); v13: 7,79 / 13,66 (hub y 1,75 con toe-out); v7: 8,9 / 15,2 | eps lejos del 15 grados atribuido a Gerr (sin verificar en texto); psi se rotula aparte (eficiencia, A4-30) | cumple |
| 44 | Sin solapes tanques de aceite / sentinas vs equipos (TAB, BAT, CO2, motores) | solapes: ninguno | sin interferencia (A4 observo solape TAC-GEN; GEN eliminado en A3-60: C0-15 sin grupo electrogeno) | cumple |
| 45 | Sin solapes entre equipos de E2/E3/E4 | solapes: ninguno | sin interferencia | cumple |
| 46 | Carter del motor dentro del casco | carter z=0.73; forro en el borde exterior del carter z=0.57 (luz 0.16 m) | fondo del carter >= forro + 0,05 m | cumple |
| 47 | Inclinacion del eje | 7.3 grados (reductor angular; directo 11.4) | <= ~10 grados recomendable para helice (cavitacion/flujo) [practica, sin fuente] | cumple |
| 48 | Cobertura de helice: cielo del TUNEL bajo la flotacion (v14) | cielo z 0.770: 0.210 m bajo la flotacion estatica de diseno (T 0,98) y 0.124 m bajo la flotacion en el hub de C7 (T 0.918, asiento -5.7 cm, A4-179); la helice sin tunel tendria 0.25 m = 0.25 D de cobertura (v13 0,42 D) | cielo del tunel >= 0,05 m bajo la flotacion en la peor condicion (C7; A4-173/177) para evitar aire en el tunel; la cobertura 0,5 D de la regla de dedo [NV] no aplica con tunel (la pala trabaja dentro del tunel inundado) | cumple |
| 49 | Combustible cabe en E2 (tanque v14, A3-77) | 4 315 L utiles (2 x 2 305 L geometricos = 4 610 L; neto 98 % x 0,97 factor estructural = 4 382 L); x 2,5-5,15, y 1,87-3,20, z2 1,857 | >= 4 315 L utiles (A4-53/176: 4 237 L necesarios = 300 MN x 1,2 x 11,77 L/MN) | cumple |
| 50 | ESC_SM: abertura del piso de cabina sin pisar butacas/consola/cocina/toilette | abertura x 7.95-9.95, y -0.35...0.35 (2.00 x 0.70 m); choques: ninguno | sin interferencia (N-04, N-07) | cumple |
| 51 | ESC_SM: pendiente / peldanos / g+2h | 51.3 grados (unico valor), 10 contrahuellas h=0.225 m, huella g=0.180 m, g+2h=0.630 m, ancho libre 0.60 m | 600 <= g+2h <= 660 mm (ISO 14122-3 cl. 5.1, confirmado en muestra publica); 45-75 grados = escala de peldanos; ancho >= 0,60 m [NV] | cumple |
| 52 | ESC_SM: libre vertical sobre cada peldano | min 2.23 m sobre los 9 peldanos (hasta el cielorraso por la abertura) | >= 1,90 m (practica 1,90-2,00; ISO 14122-3 3.1.4 [valor NV]) | cumple |
| 53 | ESC_SM: paso de la cabeza (persona 1,80 m, cuerpo 0,30 m hacia el pie) | margen horizontal a los bordes de abertura/trunk min 0.14 m; holgura vertical bajo vigas/piso min 0.05 m | margen >= 0.10 m y holgura >= 0.05 m (N-04, N-07: antes ~0) | cumple |
| 54 | ESC_SM: pasamanos | ambos lados, 0.95 m normal a la linea de peldanos, diam. 32 mm, prolongado 0,30 m sobre el piso desde el borde superior | [EST] 0,90-1,10 m (ISO 14122-3 [NV]) | cumple |
| 55 | ESC_ALOJ: abertura del piso de cabina sin pisar butacas/consola/cocina/toilette | abertura x 10.55-12.20, y -0.45...0.25 (1.65 x 0.70 m); choques: ninguno | sin interferencia (N-04, N-07) | cumple |
| 56 | ESC_ALOJ: pendiente / peldanos / g+2h | 59.3 grados (unico valor), 11 contrahuellas h=0.235 m, huella g=0.140 m, g+2h=0.611 m, ancho libre 0.60 m | 600 <= g+2h <= 660 mm (ISO 14122-3 cl. 5.1, confirmado en muestra publica); 45-75 grados = escala de peldanos; ancho >= 0,60 m [NV] | cumple |
| 57 | ESC_ALOJ: libre vertical sobre cada peldano | min 2.23 m sobre los 10 peldanos (hasta el cielorraso por la abertura) | >= 1,90 m (practica 1,90-2,00; ISO 14122-3 3.1.4 [valor NV]) | cumple |
| 58 | ESC_ALOJ: paso de la cabeza (persona 1,80 m, cuerpo 0,30 m hacia el pie) | margen horizontal a los bordes de abertura/trunk min 0.19 m; holgura vertical bajo vigas/piso min 0.05 m | margen >= 0.10 m y holgura >= 0.05 m (N-04, N-07: antes ~0) | cumple |
| 59 | ESC_ALOJ: pasamanos | ambos lados, 0.95 m normal a la linea de peldanos, diam. 32 mm, prolongado 0,30 m sobre el piso desde el borde superior | [EST] 0,90-1,10 m (ISO 14122-3 [NV]) | cumple |
| 60 | ESC_SM: segunda via de E3 y separacion | ESC_SM pie x 8.15 / ESC_E3 x 5.70: 2.45 m (E3 x 5,5-10,0) | 2 medios de escape en espacios de maquinas (HSC 4.7.17 / SOLAS II-2/13.4, F11-F12, V-extracto, solo analogia; con E3 de 4,5 m < 5 m y sin entrada de rutina bastaria 1: se adopta 2 por conservadurismo); 4-17 sin requisito | cumple |
| 61 | ESC_SM/ESC_ALOJ: rellano compartido y separacion de aberturas | abertura SM hasta x 9.95; ALOJ desde x 10.55: 0.60 m de piso fijo (rellano) entre ambas | >= 0,40 m de rellano, no abrir ambas a la vez (procedimiento) | cumple |
| 62 | ESC_SM/ESC_ALOJ: traba mecanica mutua de tapas y restriccion de uso de la tapa de ESC_SM | procedimiento + traba mecanica (no solo cartel): ESC_SM abierta solo sin pasajeros en cabina; ESC_SM y ESC_ALOJ nunca abiertas a la vez (cuello de esquina 0,40-0,42 m) | memoria descriptiva y plano (A5); herraje de traba [NV: proveedor], condicion de uso para A6 | falta dato |
| 63 | ESC_ALOJ: margen de cabeza (modelos de cuerpo) | margen del centro de la cabeza (cuerpo inclinado 0,30 m hacia el pie) 0.191 m; con cabeza de semi-ancho 0,12 m (casco): 0.071 m; con el modelo de A7 (cuerpo +-0,15 m): 0.041 m | >= 0,10 m del centro (M_MIN); > 0 con cabeza de 0,12 m (A3-100; v11: 0,142 -> 0,02 con casco) | cumple |
| 64 | TAB vs caja de aceite sucio TAC_S: separacion en x (A4-73a) | TAB x 2.64-3.45; TAC_S x 3.55-4.15: 0.10 m (BH1-TAB 0.64 m) | >= 0,05 m (calor, cables, acceso; A4-73a); huelgo TAB-BH1 >= 0,60 m (R6d) | cumple |
| 65 | ESC_SM vs pozo de sentinas (TSL) y motores | pie x 8.15 entre motores (x 6.5-9.0, /y/>=0,55; escala /y/<=0,35); TSL x 7,2-7,8 bajo el piso z 0,70, a popa de la escala (A3-60) | sin interferencia | cumple |
| 66 | ESC_EMERG: escotilla y escala vertical | abertura 0.70 x 0.70 m (0.49 m2); escala 8 peldanos cada 0.279 m, ancho 0.50, libre detras 0,15 m | >= 0,50 x 0,70 (4.6.2.6 analogia) y >= 0,25 m2 (4.6.2.5); peldanos cada 0,25-0,30 m, ancho >= 0,40 (ISO 14122-4 [NV]) | cumple |
| 67 | ESC_E3: escotilla y escala vertical | abertura 0.70 x 0.70 m (0.49 m2); escala 6 peldanos cada 0.294 m, ancho 0.50, libre detras 0,15 m | >= 0,50 x 0,70 (4.6.2.6 analogia) y >= 0,25 m2 (4.6.2.5); peldanos cada 0,25-0,30 m, ancho >= 0,40 (ISO 14122-4 [NV]) | cumple |
| 68 | ESC_AUX: escotilla y escala vertical | abertura 0.70 x 0.70 m (0.49 m2); escala 6 peldanos cada 0.262 m, ancho 0.50, libre detras 0,15 m | >= 0,50 x 0,70 (4.6.2.6 analogia) y >= 0,25 m2 (4.6.2.5); peldanos cada 0,25-0,30 m, ancho >= 0,40 (ISO 14122-4 [NV]) | cumple |
| 69 | ESC_AUX2: escotilla y escala vertical | abertura 0.70 x 0.70 m (0.49 m2); escala 6 peldanos cada 0.267 m, ancho 0.50, libre detras 0,15 m | >= 0,50 x 0,70 (4.6.2.6 analogia) y >= 0,25 m2 (4.6.2.5); peldanos cada 0,25-0,30 m, ancho >= 0,40 (ISO 14122-4 [NV]) | cumple |
| 70 | E2 con CO2: dos vias | ESC_AUX x 5.30 y ESC_AUX2 x 2.15 (3.15 m) | 2 medios (HSC 4.7.17 / SOLAS II-2/13.4.2.3, F11-F12, V-extracto: 1 basta si el local mide < 5 m y no se entra de rutina; E2 mide 3,5 m pero tiene CO2 fijo: se adopta 2); 4.8.2.1 | cumple |
| 71 | Escotillas en la cubierta de embarco: enrasadas sin brazola (R-12) | ESC_POP, ESC_AUX, ESC_AUX2, ESC_E3, ESC_PP, ESC_EMERG, ESC_MOT: tapa enrasada; unica brazola 450 mm: S_TECHO (techo) | 4.4.1/4.4.2.1/4.5 (R-12); sin notas "brazola 450" en cubierta | cumple |
| 72 | Hongos de ventilacion fuera de las areas de embarco | en el techo de cabina x 12,4, y +-1,30, z 5.05 (brazola 0,30); area de embarco proa x >= 13,5 y popa x <= 7,0 | sin aberturas en la cubierta de trabajo (4.4.1; R-12) | cumple |
| 73 | Puerta S_POP: alto libre / ancho libre / umbral / sentido | alto 1.95 m, ancho libre 0.70 m, umbral min 0.494 m, hacia afuera (popa), bisagra a estribor, 90 grados sobre la cubierta d | alto >= 1,90; ancho >= 0,70 (pasillo = puerta, 4.6.2.4; >= 0,60, 4.5); umbral >= 0,45 (0,40 popa de crujia, 4.5); apertura hacia la via de evacuacion | cumple |
| 74 | Puerta S_LAT_E: alto libre / ancho libre / umbral / sentido | alto 1.95 m, ancho libre 0.70 m, umbral min 0.484 m, hacia afuera (ruta de evacuacion), bisagra a proa, hoja abatida 180 gr | alto >= 1,90; ancho >= 0,70 (pasillo = puerta, 4.6.2.4; >= 0,60, 4.5); umbral >= 0,45 (0,40 popa de crujia, 4.5); apertura hacia la via de evacuacion | cumple |
| 75 | Puerta S_LAT_B: alto libre / ancho libre / umbral / sentido | alto 1.95 m, ancho libre 0.70 m, umbral min 0.484 m, hacia afuera (ruta de evacuacion), bisagra a proa, hoja abatida 180 gr | alto >= 1,90; ancho >= 0,70 (pasillo = puerta, 4.6.2.4; >= 0,60, 4.5); umbral >= 0,45 (0,40 popa de crujia, 4.5); apertura hacia la via de evacuacion | cumple |
| 76 | Pasillo lateral de cubierta con puerta abierta | hoja a 180 grados contra el casillaje: 1.23 - 0.06 = 1.17 m; (a 90 grados: 0.53 m) | >= 0,70 m (4.4.2.3) | cumple |
| 77 | Salida a proa del ultimo asiento (ventanas de escape) | x 11.80 (0,60 x 0,80) > frente de butacas T 11.47; consola desde x 12.20 | 4.6.2.5: una a proa y otra a popa de los locales con personas (N-31); 4.6.2.6 500 x 700 | cumple |
| 78 | S_TECHO: area | 0,36 m2 (0,60 x 0,60) | >= 0,25 m2 (4.6.2.5) | cumple |
| 79 | Alturas netas de locales tecnicos E1-E3 (sin transito habitual) | E1 1.42, E2 1.48, E3 1.66 m netos (E3 erguido en el trunk 2.15 m); E4 pasillo 2.00 m | 4.6.2.8 aplica a cabina "donde transiten personas": E1-E3 sin transito habitual: no aplica (justificado); E4 >= 1,98 | cumple |
| 80 | Area de embarco de proa neta de balsa (N-34) | bruta 25.3 m2 - balsa 0.98 m2 = 24.3 m2; escotillas enrasadas no son obstaculo; pasillos laterales libres >= 1.23 m | area libre sin obstaculos (4.4.2.1/4.4.2.3): la balsa va sobre cuna junto al eje, fuera de los pasillos laterales | cumple |
| 81 | Tiempo de evacuacion estimado SOLO CABINA, 11 personas [EST] (la evacuacion completa con E4 y maquinista, pesimista 175 s, margen 5 s, es CIRC R8 en c06; A3-109) | central 71 s ; pesimista 123 s ; pesim_bloqueo_babor 123 s ; pesim_bloqueo_popa 126 s | <= 180 s desde zafarrancho (con chalecos) hasta el puesto de reunion; metodo distancias/velocidades/flujo (MSC.1/Circ.1533 simplificado [NV]); prueba real ante la Prefectura (4.6.2.11) | cumple |
| 82 | MANT E3: motor-motor (pasillo central entre motores) | 1.10 m (y +-0.55) | >= 0,6 m en el lado de servicio (manual del fabricante 0,6-0,8 m [EST]); ESC_SM ocupa /y/<=0,30 en x 8,15-9,95 | cumple |
| 83 | MANT E3: motor-BH2 (popa: brida, acople, prensaestopas de ejes) | 1.00 m | >= 0,6 m para acoplar/desacoplar brida y mover el eje [EST] | cumple |
| 84 | MANT E3: motor-BH3 (frente: correas, alternador, bomba de agua, polea) | 1.00 m (BH3 x 10.0; con P7 de A4 quedaban 0,50 m) | >= 0,8 m frente al motor para correas/alternadores/bomba de agua [EST, 0,6-0,8 m del manual] | cumple |
| 85 | MANT E3: lado interior del motor, tramo libre (x 6.50-8.15) | pasillo libre 1.10 m x 1.65 m de largo | >= 0,6 m de pasaje en el lado de servicio | cumple |
| 86 | MANT E3: lado interior del motor, tramo junto a ESC_SM (x 8.15-9.00) | 0.25 m entre escala (/y/<=0.30) y motor, 0.85 m de largo (34 % del motor); ACORDADO A3-83/A4-60.1: servicio rutinario con lado de servicio de AMBOS motores hacia crujia en el tramo libre x 6.50-8.15 (1.65 m de largo, 1.10 m entre motores) y en el frente (1.00 m a BH3); sin escala a 60 grados; pie de escala sin objetos fijos laterales | >= 0,6 m solo donde hay puesto de trabajo: la escala (pie x 8.15) es via de escape, no puesto de servicio; NINGUN punto de servicio diario en x 8.15-9.00 del flanco interior [NV: confirmar con el plano de instalacion del Volvo D16 / Scania DI13: lado de servicio y envolvente] | falta dato |
| 87 | MANT E3: motor-casco (lado exterior) | aire 0.80 m a z=1.13 y a la tapa; pero el casco a piso z 0,70 llega a y=1.79 (motor hasta 1.65): ancho de piso exterior 0.14 m | A3-83/A4-60.1b: servicio por el lado interior (crujia)/frente; el flanco exterior NO es transitable. Si el fabricante no permite el lado de servicio hacia crujia en un motor: planchada/pasarela exterior (+0,1 t [EST]) [NV: lado de servicio del fabricante] | falta dato |
| 88 | MANT E3: tapa del motor - cara inferior de viga de cubierta | 0.18 m (tapa z 2.18; cubierta 2.45-2.46; viga 0.09) | >= 0,30 m para tapa de balancines/tapas de filtro; el fabricante pide hasta 0,5 m para retirar tapa y filtro vertical [EST]; se retira por el parche de cubierta ESC_MOT (2,2 x 1,3 m, x 5,30-7,50) [NV: lado de servicio/envolvente del fabricante] | falta dato |
| 89 | MANT E3: extraccion del conjunto motor+reductor (2,5 m) por ESC_MOT | ventana x 5.30-7.50 (2.20 m) x 1.30 m de ancho; busqueda de trayectoria (c04_extraccion.py): no existe trayectoria (el espacio libre es 1,75 m de alto: no se puede girar) | INFORMATIVO (A3-83/A4-60.3): el monobloc NO se saca montado por una escotilla (ninguna lancha de este porte; alto libre 1,75 m impide girar); se exige el procedimiento por partes de la fila siguiente + parche; cuerpo 2,5 x 1,45 x 1,10 m [EST] | cumple |
| 90 | MANT E3: extraccion POR PARTES (reductor aparte + motor L 1.70 m [EST]) | ventana 2.20 m vs motor 1.70 m (margen 0.25 m c/lado); ancho 1.30 vs 1.10 (margen 0.10 m c/lado); trayectoria: PASA (corrimiento hacia popa hasta x 5.55 + izado vertical) | motor solo pasa con margen >= 0,05 m por lado en el parche de 2,2 x 1,3 m (A4-60.3: el margen 0,08/0,10 m de la ventana anterior era escaso para un aparejo real); [NV] longitud/envolvente reales sin reductor y masas por pieza (plano del fabricante; si el motor supera 1,85 m el parche es obligatorio, no recomendado) | falta dato |
| 91 | MANT E3: parche de cubierta abulonado sobre cada motor (A4-60.3a) y cancamos de izaje (A4-60.3b) | parche 2.20 x 1.30 m (x 5.30-7.50, y 0.45..1.75); limite de proa = mamparo de popa de cabina (x 7.50, cabina sobre el motor desde ahi); 2 cancamos por linea, SWL >= 2.0 t [EST] (motor DI13 ~1,3 t, F04; reductor aparte); equipos de E2 bajo el tramo x < 5,50: ninguno; ESC_E3 (/y/<0,35) fuera del parche; +0,06 t [EST] absorbidos en el margen | parche >= 2,2 x 1,3 m abulonado y sellado, cancamos SWL >= 2 t (acordado A4-60.3); viga/cuaderna de BH2 desmontable en el parche y refuerzo de borde = C3 [NV]; procedimiento en C5: eje en BH2, reductor, motor, 2 pasadas | cumple |
| 92 | MANT E3: prensaestopas de BH2 (lado E3) | eje en BH2: y 1.10, z 0.77 = 0.07 m sobre el piso de E3 (z 0,70); libre a popa del motor 1.00 m (BH2-motor), hasta el eje 0.55 m | >= 0,6 m de acceso a la prensa y al acople [EST]; sin trampa de agua bajo el piso | cumple |
| 93 | MANT E2: prensaestopas de BH2 (lado E2) y pasacasco (x 3.66) | en E2 el eje va 0.13 m BAJO el piso (z 0.77 vs 0,90); corredor exterior libre y 1.15..1.87 = 0.72 m (BAT_E y 1,15 / tanque 1,95); registro de piso 0,60 x 0,60 m [EST] | acceso por registro de piso del corredor exterior (>= 0,6 m de pasaje); sin plano de refuerzos/piso (C3) es una reserva geometrica | cumple |
| 94 | MANT E3: chumaceras / apoyos intermedios de la linea de ejes (v14) | eje de 5.24 m (brida x 6.50 -> hub x 1.30), un solo eje recto por banda; apoyos: arbotante x 1.88 (sobre el techo del tunel) - bocina/pasacasco x 3.66 (salida del casco) - prensaestopa en BH2 x 5.50 - brida x 6.50: luces 1.78 / 1.84 / 1.00 m (= 17 / 18 / 10 d de 0,105 m [NV]); sin chumacera intermedia en E3 (la linea queda apoyada en bocina y prensaestopa) | vano maximo de la linea de ejes por C2 (A3-154: <= ~24 d [EST]) y chumacera accesible (>= 0,6 m); el diametro del eje y la bocina se fijan en C2/C3 | falta dato |
| 95 | MANT E3: sentinas (limpieza, achique): pozo TSL | pozo x 7.2-7.8, /y/<=0.40, bajo piso 0,70: libre en pasillo 1.10 m, 0.35 m al pie de ESC_SM (antes x 8,8-9,4 debajo de la escala); profundidad de sentina bajo piso en crujia 0.57-0.67 m | pozo accesible por registro de piso 0,60 x 0,60 m desde pasillo >= 0,6 m; sin escalas ni equipos encima; sentina >= 0,10 m para limpiar [EST] | cumple |
| 96 | MANT E3: tuberias, valvulas y equipos fuera del pasillo central | sin plano de tuberias/valvulas (C5); reserva: corredor /y/<=0,35 libre entre BH2 y BH3 para escalas ESC_SM/ESC_E3; filtros Racor y valvulas de fondo en los costados del casco/sobre las cuadernas, no en el pasillo | pasillo 0,6 m libre de tuberias, valvulas, equipos (criterio de la alumna) | falta dato |
| 97 | MANT E2: tanque-tanque (TF_E / TF_B) | 3.74 m (crujia libre) | >= 0,6 m entre tanques | cumple |
| 98 | MANT E2: tanque de combustible-mamparos (BH1 / BH2: cofferdam) | 0.50 m a BH1 / 0.35 m a BH2 (A3-77: tanque final x 2,5-5,15, cofferdam 0,35 m [EST]) | vacio (cofferdam) sin pasaje: inspeccion visual por registro; criterio de ancho minimo de cofferdam no esta en fuentes/ (SOLAS II-2 pide 0,6 m en buques grandes) | falta dato |
| 99 | MANT E2: tanque-casco (TF integral de aluminio, A4-13) | integral: cara exterior = forro del casco (0,00 m por diseno) | no requiere pasaje si es integral; inspeccion del forro desde el interior del tanque por boca de hombre (ABS) y del exterior en varada | cumple |
| 100 | MANT E2: boca de hombre BH_TF_E en la cara de pasillo del TF_E | boca 0.40 x 0.55 m a z 1.15-1.70 (0.25-0.80 m sobre el piso z 0,90); corredor frente a la boca 0.62 m | boca >= 0,38 x 0,50 m (o 0,45 m circular) y pasaje >= 0,6 m delante (ABS/ISO 10088 segun el pedido, no verificado en fuentes/); en la cara de pasillo porque la tapa superior esta a 0.52 m de la viga de cubierta | cumple |
| 101 | MANT E2: boca de hombre BH_TF_B en la cara de pasillo del TF_B | boca 0.40 x 0.55 m a z 1.15-1.70 (0.25-0.80 m sobre el piso z 0,90); corredor frente a la boca 0.62 m | boca >= 0,38 x 0,50 m (o 0,45 m circular) y pasaje >= 0,6 m delante (ABS/ISO 10088 segun el pedido, no verificado en fuentes/); en la cara de pasillo porque la tapa superior esta a 0.52 m de la viga de cubierta | cumple |
| 102 | MANT E2: hueco sobre el tanque de combustible (tapa z 1.857 - viga de cubierta) | 0.52 m (cubierta 2.47-2.50, viga 0.09) | >= 0,5 m para tuberias de venteo/sonda/retorno (pedido de la alumna; la nota de A3 "0,5 m a cubierta" no descontaba la viga de 0,09 m) | cumple |
| 103 | MANT E2: corredores entre tanque de combustible y baterias / tableros / cajas de aceite / CO2 | BAT_E 0.72 ; BAT_B 0.72 ; TAC_S 0.67 ; TAC_L 0.67 ; TAB 0.62 ; CO2 0.62 m | >= 0,6 m de pasaje (acceso a bocas de hombre, filtros, limpieza); el generador (GEN, 0,50 m) se elimino: C0-15/A4-29 = sin grupo electrogeno | cumple |
| 104 | MANT E2: cajas de aceite TAC_L/TAC_S: cara libre y hueco | corredor exterior 0.67 / 0.67 m; hueco sobre la caja a viga 1.22 m; entre ellas 0.80 m | cara de servicio >= 0,6 m; acceso para vaciar/limpiar por arriba | cumple |
| 105 | MANT E2: baterias (BAT_E/BAT_B): entre ellas, al mamparo y hueco | entre bancos 0.90 m; a BH2 0.30 m; hueco sobre la bateria 0.98 m | cara de servicio (corredor exterior 0.72 m) >= 0,6 m; hueco >= 0,3 m para terminales/nivel [EST] | cumple |
| 106 | MANT E2: botellas de CO2 (reubicadas a x 2.7-3.5, babor): cara libre y mamparo | a BH1 0.70 m; al tanque 0.62 m; cara interior libre 1.20 m (hasta TAB), ESC_AUX2 a 0.20 m; antes (x 4,6-5,3) quedaba a 0,05 m de BAT y de la escotilla ESC_AUX | >= 0,6 m en la cara de servicio y espacio para pesar/recambiar botellas (NFPA 12/IMO no en fuentes/) | cumple |
| 107 | MANT E4: tanques TAD/TAN/TAG: cara al pasillo y pasaje | cara a y = +-0.55 (pasillo rebajado: 1.10 m libres entre las caras de los tanques; antes la cara estaba en y 0,9: pasillo a 0,35 m del tanque) | pasaje >= 0,6 m frente a las bocas de hombre/limpieza (boca >= 0,38 x 0,50 m) en el lado del pasillo | cumple |
| 108 | MANT E4: hueco sobre tanques de agua / negras / grises (tapa 0,95 - base de cucheta 1,00) | 0.05 m de hueco (no se usa la tapa); paneles desmontables 0.60 x 0.60 m en la base de cada cucheta sobre TAD (x 10.3-11.1), TAN (x 11.2-12.2), TAG (x 11.2-12.2); conexiones y boca en la cara del pasillo (y = +-0.55) | ACORDADO A3-83/A4-60.2 (hueco 0,05 m aceptado solo con): (i) todas las conexiones y la boca en la cara del pasillo, ninguna en la tapa; (ii) panel desmontable >= 0,60 x 0,60 m (tornillos) en la base de cucheta sobre cada tanque; (iii) nota de uso: ropa de cama NO fija sobre el panel. Sin esto NO cumple (>= 0,5 m) | cumple |
| 109 | MANT E4: separacion TAD-TAN (agua potable frente a aguas negras) y TAG-TAD (misma banda) | TAD estribor x 10.3-11.1 / TAG estribor x 11.2-12.2: 0.10 m de huelgo entre ellos (pared doble, misma banda); TAN babor x 11.2-12.2: a 1.10 m de TAD y de TAG (pasillo, y) | cada tanque con boca propia en la cara del pasillo; agua potable separada de aguas servidas (>= 0,6 m y no compartir pared) [EST, practica]; agua potable y aguas grises NO comparten pared: huelgo >= 0,05 m con pared doble [EST] | cumple |
| 110 | MANT E4: tanque-BH3 y tanque-casco (TAN x 11.2 / hull) | TAN a 1.20 m de BH3; cara exterior = casco (0,00 m) | aislacion de BH3 e inspeccion por el pasillo; sin pasaje exterior | cumple |
| 111 | MANT E4: extraccion de tanques de agua/servidas | tanque entero (alto ~0.84 m, seccion ~0.49 / 0.38 / 0.34 m de lado TAD/TAN/TAG [EST]) sale por la cara del pasillo con el panel de faldon (alto libre 0.64 m sobre el piso z 0.36, ancho >= 0.60 m), acostado; el panel de base de cucheta 0.60 x 0.60 da el acceso superior (conexiones, sonda) | sale acostado por el faldon: seccion del tanque + 0,05 m <= alto libre y ancho del panel (A4-60.2: alto ~0,84 m, sale por la cara del pasillo al incluir un panel de faldon); forma/dimensiones del tanque = [EST] (A4-58: 200/120/100 L PE rotomoldeado) | cumple |
| 112 | MANT E1: servos de timon: entre ellos, a BH1 y al casco | entre servos 1.70 m; a BH1 0.70 m; al casco 0.90 / 0.90 m | >= 0,6 m en el lado de servicio (central y BH1) [EST]; E1 sin presencia en navegacion | cumple |
| 113 | E5: panol de proa contra el casco (p_c 1,3): esquina exterior /y/ 1,0 / z 1,0 | la esquina entra en el casco hasta x 16.35 m; chaflan de fondo desde x 16.35 (semimanga a z 1,0: 0.78 m en x 17,0; 0.50 en 17,8 >= 0,45 del pasillo central) | caja dentro del forro; chaflan desde x 16,35 (A4-93); pasillo central 0,90 m libre | cumple |
| 114 | E6: caja de cadenas contra el casco (p_c 1,3), /y/ <= 0,5 a z 1,40 | semimanga interior a z 1,40: 0.516 m en x 18,6 (tramo ancho hasta 18,6); 0.38 m en x 19,0 (nicho de proa /y/ <= 0,37) | semimanga >= 0,50 en x <= 18,6 y >= 0,37 en x <= 19,0 (A4-93/96; el nicho sigue al casco con 0,01 m de margen) | cumple |
| 115 | CIRC R1: embarco proa/popa -> puerta -> butaca (8 practicos, butacas ocupadas) | ancho min 0.51 m; altura min 1.95 m; v14: CUMPLE (0/4 no cumplen); v10 (A3-92): CUMPLE (0/4 no cumplian); butacas exteriores de fila 1 (P1, P4) por el huelgo de 0,50 m; embarcar primero los exteriores | >= 0,70 m pasillos (= puertas, 4.6.2.4; min 0,50); huelgo entre filas 0,50 m (A3-96, antes 0,40); h >= 1,90 en puertas | cumple |
| 116 | CIRC R2: tripulantes puesto <-> cubierta de embarco (ida y vuelta) | ancho min 0.7 m; altura min 1.95 m; v14: CUMPLE (0/3 no cumplen); v10 (A3-92): CUMPLE (0/3 no cumplian) | >= 0,70 m (4.4.2.3 / 4.6.2.4), h >= 1,90 m | cumple |
| 117 | CIRC R3: cubierta <-> cabina por puertas (salto de umbral 0,48-0,49 m, ambos sentidos) | ancho min 0.72 m; altura min 1.95 m; v14: CUMPLE (0/3 no cumplen); v10 (A3-92): CUMPLE (0/3 no cumplian); un solo paso de 0,49 m: riesgo de caida con equipo (agarraderas y antideslizante; alternativa para la alumna: estribo abatible de 0,25 m en cada puerta, solo en puerto) | umbral >= 450 mm (4.5); sin escalon en cubierta de circulacion (4.4.2.1); agarraderas (4.4.2.2) | cumple |
| 118 | CIRC R4: cabina <-> alojamiento por ESC_ALOJ (59,3 grados; 11 x 0,235 m; g+2h 0,611; ancho 0,60; pasamanos ambos lados; abertura x 10,55-12,15) | ancho min 0.51 m; altura min 2.0 m; v14: CUMPLE (0/1 no cumplen); v10 (A3-92): CUMPLE (0/1 no cumplian); R4 = 0,51 m es el minimo de los 8 practicos (P5/P8; P1-P4, P6, P7: 0,64-0,72); los tripulantes T1-T3 llegan al rellano con 0,40-0,42 m por la esquina de las butacas (misma esquina que R11c/CI23-25): pasan de perfil, uso excepcional (cocinero, usuario del toilette, durmientes); acceso a cuchetas por la cabecera con 2 peldanos abatibles de 0,25 m (A3-109; franjas junto a la escalera 0,35 m E / 0,15 m B) | ancho >= 0,60; 600 <= g+2h <= 660 mm (ISO 14122-3 cl.5.1 analogia); pendiente 45-75 grados = escala inclinada | cumple |
| 119 | CIRC R5a (A3-104): toilette BAJO CUBIERTA (E4): rellano de ESC_ALOJ -> escala -> pasillo -> toilette (puerta plegable 0,60 m; solado z 0,52) | ancho min 1.11 m; altura min 1.94 m; v14: CUMPLE (0/1 no cumplen); v10 (A3-92): NO CUMPLE (1/1 no cumplian); frente libre al inodoro 0,79 m; altura libre 1,92-1,99 m (local de uso eventual); el tramo butaca -> rellano es R4 | >= 0,60 m (puerta 4.5; pasillo E4 1,10 m); frente libre al inodoro >= 0,50 m (4.6.2.4) | cumple |
| 120 | CIRC R5b (A3-104): cocina BAJO CUBIERTA (E4): rellano -> escala -> pasillo -> anafe/pileta/heladera | ancho min 0.88 m; altura min 2.07 m; v14: CUMPLE (0/3 no cumplen); v10 (A3-92): CUMPLE (0/0 no cumplian); cocinero de pie en el pasillo (mesada a estribor, y 0,55-1,05) | >= 0,60 m | cumple |
| 121 | CIRC R5c (A3-104): paso al pie de ESC_EMERG con el cocinero trabajando en el anafe | ancho min 1.11 m; altura min 2.07 m; v14: CUMPLE (0/1 no cumplen); v10 (A3-92): CUMPLE (0/0 no cumplian); paso libre 0,80 m | >= 0,60 m | cumple |
| 122 | CIRC R6a: cabina -> sala de maquinas por ESC_SM (51,3 grados; 10 x 0,225 m; g+2h 0,63) | ancho min 0.8 m; altura min 1.66 m; v14: CUMPLE (0/1 no cumplen); v10 (A3-92): CUMPLE (0/1 no cumplian) | ancho >= 0,60; 600 <= g+2h <= 660 mm (analogia); E3: h 1,66 m (marcha agachada, justificado) | cumple |
| 123 | CIRC R6b: cubierta de popa -> sala de maquinas por ESC_E3 (escotilla 0,70 x 0,70) | ancho min 1.11 m; altura min 1.66 m; v14: CUMPLE (0/1 no cumplen); v10 (A3-92): CUMPLE (0/1 no cumplian) | ancho >= 0,60; 2 medios de escape de E3 (F11 HSC 4.7.17, analogia) | cumple |
| 124 | CIRC R6c: inspeccion E3 (reductor, cara interior, prensaestopas, TSL; frente de motores con ESC_SM rebatida en puerto; cara exterior) | ancho min 0.85 m; altura min 1.66 m; v14: CUMPLE (2/10 no cumplen; 2 aceptada(s) con justificacion); v10 (A3-92): NO CUMPLE (2/8 no cumplian); frente de motores solo con ESC_SM REBATIDA (servicio en puerto); cara exterior de motores sin acceso (aceptada) | >= 0,60 m en espacios sin dotacion (F11 HSC 4.7.13, analogia) [EST] | falta dato |
| 125 | CIRC R6d: inspeccion E2 (bocas de hombre de TF, tableros, CO2, aceite, baterias, prensaestopas BH2) | ancho min 0.61 m; altura min 1.48 m; v14: CUMPLE (0/9 no cumplen); v10 (A3-92): NO CUMPLE (5/9 no cumplian); v14: TAB/CO2 corridos, ESC_AUX a x 5,30 | >= 0,60 m (F11 HSC 4.7.13 analogia) [EST] | cumple |
| 126 | CIRC R6e: inspeccion E1 (servos de timon) desde ESC_POP | ancho min 0.7 m; altura min 1.43 m; v14: CUMPLE (0/2 no cumplen); v10 (A3-92): CUMPLE (0/0 no cumplian); ESC_POP a x 1,2 (v10 1,3) | >= 0,60 m [EST]; E1 solo en puerto | cumple |
| 127 | CIRC R7: pasillos laterales de cubierta proa-popa, ambas bandas (hoja de puerta abatida 180 grados) | ancho min 1.19 m; v14: CUMPLE (0/2 no cumplen); v10 (A3-92): CUMPLE (0/2 no cumplian); con la hoja a 90 grados quedarian 0,53 m: retencion obligatoria | >= 0,70 m (4.4.2.3); pasamanos >= 0,90 m y <= 1,5 m del trancanil (4.4.3) | cumple |
| 128 | CIRC R7b: area de embarco proa/popa libre y puesto de reunion | ancho min 1.95 m; v14: CUMPLE (0/3 no cumplen); v10 (A3-92): CUMPLE (0/3 no cumplian) | >= 0,70 m libres (4.4.2.3); 0,35 m2/persona (4.6.2.10) | cumple |
| 129 | CIRC R9: circulacion de tripulacion con mar (T3 proa, T2 popa), resto sentado (4.6.2.2) | ancho min 0.7 m; altura min 1.95 m; v14: CUMPLE (0/2 no cumplen); v10 (A3-92): CUMPLE (0/2 no cumplian); interior: asidero en cielorraso y asas en respaldos (propuesta A3-96, < 0,02 t) | ancho dinamico 0,50 + 2 x 0,10 = 0,70 m; asideros continuos (F11 HSC 4.4.5, analogia) | cumple |
| 130 | CIRC R10a: panol de proa E5 por ESC_PP (escotilla 0,60 x 0,60) | ancho min 0.62 m; altura min 1.53 m; v14: CUMPLE (0/1 no cumplen); v10 (A3-92): NO CUMPLE (1/1 no cumplian); v14: estiba en 3 modulos con pozo bajo ESC_PP (v10: la escala aterrizaba dentro de la caja de estiba) | ancho >= 0,60 m [EST] | cumple |
| 131 | CIRC R10b: fondeo/amarre en proa (estacion junto al molinete) | ancho min 1.21 m; v14: CUMPLE (0/1 no cumplen); v10 (A3-92): CUMPLE (0/1 no cumplian) | >= 0,70 m (4.4.2.3) | cumple |
| 132 | CIRC R10c: inspeccion de caja de cadenas E6 | ancho min 1.21 m; v14: CUMPLE (0/1 no cumplen); v10 (A3-92): NO CUMPLE (1/1 no cumplian); v14: ESC_CAD 0,60 x 0,60 en x 18,35-18,95 | BH5 sin aberturas bajo cubierta -> escotilla de cubierta enrasada (4.4.1) | cumple |
| 133 | CIRC R10d: acceso al techo por ESC_TECHO_EXT hasta el mastil | ancho min 1.15 m; v14: CUMPLE (0/1 no cumplen); v10 (A3-92): NO CUMPLE (1/1 no cumplian); v14: techo desde x 7,50 (sin salto) | salto escala-techo <= 0,15 m; ancho >= 0,60 | cumple |
| 134 | CIRC R10e: techo: S_TECHO y mastil (mastil a x 8,30; brazola x 8,75-9,45) | ancho min 1.2 m; v14: CUMPLE (0/1 no cumplen); v10 (A3-92): NO CUMPLE (1/1 no cumplian); v14: mastil 0,30 m a popa de la brazola | sin solape mastil-brazola; ancho >= 0,50 | cumple |
| 135 | CIRC R11: tapas de piso ABIERTAS en puerto: rellano compartido ESC_SM/ESC_ALOJ >= 0,60 m y ruta de servicio por cubierta | ancho min 0.42 m; altura min 1.95 m; v14: CUMPLE (3/5 no cumplen; 3 aceptada(s) con justificacion); v10 (A3-92): CUMPLE (0/0 no cumplian); con ESC_SM abierta la cabina queda partida: tapa NO se abre con pasajeros (traba + cartel + barandilla de tapa); ESC_ALOJ pasada 0,15 m a proa: rellano 0,60 m | >= 0,60 m (mantenimiento con tapa abierta) [EST] | falta dato |
| 136 | CIRC R12: E4: bocas de tanques (TAN/TAG en el extremo de proa de la cara de pasillo, TAD en el bolsillo de popa) y acceso a cuchetas por la cabecera | ancho min 0.38 m; altura min 2.01 m; v14: CUMPLE (1/3 no cumplen; 1 aceptada(s) con justificacion); v10 (A3-92): CUMPLE (0/0 no cumplian); A3-104: TAG a estribor junto a la cocina (x 11,2-12,2), TAD al bolsillo de popa de estribor (franja 0,35 m, aceptada con justificacion), TAN sin cambio | >= 0,60 m [EST] (A4-62: boca 0,40 x 0,55 en cara de pasillo); cuchetas por la cabecera | falta dato |
| 137 | CIRC giros: diametro libre del mayor circulo en los giros de R1-R5 (P60) | 77 giros: D min 0.50 m, max 1.59 m; 31 con D < 0,90 m (pasillo central 0,70 m = puertas: el giro se hace en el vestibulo de popa 0,90 m, en el pasillo transversal 0,71 m o de perfil) | D >= 0,90 m deseable en giros (criterio de la alumna); 0,50 m = hombros (4.6.2.4) | falta dato |
| 138 | CIRC R8 evacuacion (central): cabina + 2 durmientes + cocinero + usuario del toilette + maquinista -> puesto de reunion con A* real | T max 125 s (CU_E); solo cabina (11 personas) 70 s; limite 180 s (4.6.2.11): margen 55 s; ventanas de escape pasan P50 True / P60 True | <= 180 s (4.6.2.11 / Agregado 4) [EST: durmientes t_reac +60 s y bajada de cucheta +2/+4 s, tapa ESC_EMERG 5/10 s, v 0,3 m/s escala vertical] | cumple |
| 139 | CIRC R8 evacuacion (pesimista): cabina + 2 durmientes + cocinero + usuario del toilette + maquinista -> puesto de reunion con A* real | T max 175 s (CU_E); solo cabina (11 personas) 122 s; limite 180 s (4.6.2.11): margen 5 s; ventanas de escape pasan P50 True / P60 True | <= 180 s (4.6.2.11 / Agregado 4) [EST: durmientes t_reac +60 s y bajada de cucheta +2/+4 s, tapa ESC_EMERG 5/10 s, v 0,3 m/s escala vertical] | cumple |
| 140 | CIRC R8 evacuacion (pesim_bloqueo_popa): cabina + 2 durmientes + cocinero + usuario del toilette + maquinista -> puesto de reunion con A* real | T max 175 s (CU_E); solo cabina (11 personas) 123 s; limite 180 s (4.6.2.11): margen 5 s; ventanas de escape pasan P50 True / P60 True | <= 180 s (4.6.2.11 / Agregado 4) [EST: durmientes t_reac +60 s y bajada de cucheta +2/+4 s, tapa ESC_EMERG 5/10 s, v 0,3 m/s escala vertical] | cumple |
| 141 | CIRC R8 evacuacion (pesim_bloqueo_babor): cabina + 2 durmientes + cocinero + usuario del toilette + maquinista -> puesto de reunion con A* real | T max 175 s (CU_E); solo cabina (11 personas) 122 s; limite 180 s (4.6.2.11): margen 5 s; ventanas de escape pasan P50 True / P60 True | <= 180 s (4.6.2.11 / Agregado 4) [EST: durmientes t_reac +60 s y bajada de cucheta +2/+4 s, tapa ESC_EMERG 5/10 s, v 0,3 m/s escala vertical] | cumple |
| 142 | CIRC R8 evacuacion (pesim_bloqueo_lat_E): cabina + 2 durmientes + cocinero + usuario del toilette + maquinista -> puesto de reunion con A* real | T max 175 s (CU_E); solo cabina (11 personas) 122 s; limite 180 s (4.6.2.11): margen 5 s; ventanas de escape pasan P50 True / P60 True | <= 180 s (4.6.2.11 / Agregado 4) [EST: durmientes t_reac +60 s y bajada de cucheta +2/+4 s, tapa ESC_EMERG 5/10 s, v 0,3 m/s escala vertical] | cumple |

# Anexo F. Proceso de debate entre los Agentes 3 y 4 y decisiones acordadas
El protocolo del proyecto (CLAUDE.md, pedido de la alumna del 5 de diciembre de 2026) exige que los Agentes 3 (arreglo y formas) y 4 (pesos, potencia, tanques) no tomen solos decisiones de diseño no triviales: cada propuesta queda como “propuesta” hasta que el otro agente la revise, recalcule y la ratifique (“acordada con Agente N”) o la objete; si tras dos rondas no hay acuerdo se registra el desacuerdo con ambas posturas y se eleva a la coordinación.

Las decisiones completas están en `equipo/decisiones_agente3.md` y `equipo/decisiones_agente4.md` (secciones “Debate con Agente N”); este anexo resume las rondas. **Resultado: todas las decisiones quedaron acordadas, con condiciones; no hay desacuerdo sin resolver.**
TABLA|Rondas del debate A3–A4 y resultado
| Ronda | Decisiones (A3 / A4) | Tema y resultado |
|---|---|---|
| 1 | A3-65…A3-76 / A4-47…A4-52 | A3 propone P7 parcial (ε 7,8°, ψ 13,8°, huelgo 0,181 m, motores +0,5 m, hub 0,152), parabrisas a 15° con visera y vidrio 8+8, y spray rails. A4 ratifica con condiciones la geometría y objeta con cifras la masa y el espesor del vidrio (8+8 no equivale a 15,7 mm) y revisa el efecto de los spray rails en R, P, consumo y tanque (cierre v8). Acordados: Savitsky acotado (Lk ≤ Lw) como método de diseño, η_o 0,58 con margen del 15 %, tanque lateral, huelgos de Gerr, ε contra ψ, túnel descartado, contraste con la BWB. Pendiente: reserva de combustible y criterio de trimado |
| 2 | A3-77…A3-83 / A4-53…A4-62 | Tanque final de 4 315 L útiles (x 2,50–5,15 m, y interior 1,87 m, z 1,857 m; opción A, A3-77, A4-53); vidrio laminado 12+12 mm con +0,30 t (A3-78, A4-59); **spray rails descartados** (A3-79, A4-54); criterio de trimado **asiento estático ≤ 0,5°** en lugar de LCG−LCB ±1 % Lw (A3-80, A4-57); mantenimiento de la sala de máquinas con tres condiciones (A4-60): lado de servicio hacia crujía y escala ESC_SM sin objetos laterales, paneles desmontables ≥ 0,60 × 0,60 m sobre los tanques bajo cuchetas con conexiones en la cara del pasillo, y extracción por partes con parche de cubierta ≥ 2,2 × 1,3 m y 2 cáncamos de SWL ≥ 2 t por línea (A3-83). Tabla canónica v9 (A4-62) |
| 3 | A3-84…A3-87 / A4-63…A4-68 | **Auditoría de la regla R² ≥ 0,8** (A4-63, A3-87): las regresiones de B, T, D, Lw, Δ, potencia y combustible tienen R² de 0,11 a 0,93 con n de 7 a 45 y dejan de usarse como dato. El casco de aluminio se reemplaza por escantillonado preliminar: **12,5 t, banda 10,9–14,3 t** (A3-84, A4-64; antes 14,33 t por K·Lw·B·D). Sensibilidades de Savitsky acotado (A4-65) y resolución de η_o 0,58 con banda 0,55–0,65: MCR requerida 1 015 kW, **2 × 551 kW** (A3-85, A4-66). β ± 2° y ancho de cabina calculados por A3 (A3-86). A4 revisa la auditoría de B y D y ratifica con condiciones (A4-68) |
| 4 | A3-88…A3-90 / A4-69…A4-71 | **Cierre v10** (A4-69, A3-88; superado después por v11): Δ 34,49 t, T 0,969 m, KG 1,864 m, GMt 2,79 m, consumo 10,97 L/MN, autonomía 393 MN, reserva 31 %. A3 informaba un calado de 0,975 m a quilla paralela: se definen ambos calados. **Choque motor–forro** (A4-70, A3-89): se sube la caja motor–reductor 0,08 m (base z 0,70 m; huelgo de forro 0,14 m) y el reductor desciende 0,38 m [NV] para mantener el eje a 7,8°; la luz tapa–viga de 0,21 m se resuelve con el parche de cubierta. Regeneración de verificaciones (A3-90): 101 verificaciones |
| 5 | A3-91…A3-103 / A4-72…A4-75 | **Pruebas de circulación y cierre v11** (superado por v12 y v13; pedido de la alumna del 5 de diciembre de 2026): A3 prueba 79 rutas con A* sobre mapa de ocupación (A3-91, A3-92), propone 15 ajustes de circulación (A3-93, A3-96: butacas, ESC_ALOJ, WC y cocina en L, ESC_SM rebatible, mástil, TAB/TAN, ESC_AUX) con +0,077 t [EST] (A3-98) y deja 9 filas aceptadas con justificación (A3-97). A4 ratifica (A4-72, A4-73) y fija la tabla v11 (A4-74, A4-75; **superada**): Δ 34,58 t, T 0,970 m, KG 1,874 m, GMt 2,78 m, MCR requerida 1 015 kW, 2 × 551 kW, 11,00 L/MN, 392 MN, reserva 30,7 %. A3-100…A3-103 resuelven los abiertos de A7: TAB x 2,64–3,45 m, TAN de 0,85 m, efecto de masas +0,014 t, 131 verificaciones. Condición: herraje de traba de tapas [NV] |
| 6 | A3-104…A3-109 / A4-76…A4-78 | **Habitabilidad bajo cubierta y cierre v12** (pedido de la alumna del 5 de diciembre de 2026): A3 pasa las cuchetas, la cocina y el toilette a E4, rehace tanques de agua, descargas, ventilación y la prueba de circulación (85 rutas; 76 cumplen, 9 aceptadas) y la evacuación (A3-104…108). A4 ratifica con condiciones (A4-76, A4-77): consumo alternado de combustible, vigilar el asiento de llegada y mantenimiento de A4-60; cierre v12 (Δ 34,67 t, T 0,973 m, GMt 2,80 m, 1 018 kW, 11,03 L/MN, 391 MN). A3-109 responde a las observaciones de A7 (evacuación pesimista 174,9 s, toilette de uso eventual) |
| 7 | A3-110…A3-120 / A4-79…A4-97 | **Casco de Ana, auditoría de pesos con Grubišić y cierre v13 FINAL**: A3 analiza el casco de referencia de la alumna (A3-110…113) y A4 ratifica adoptar solo p_c 1,3 (A4-90). A4 audita el peso del casco con Grubišić y Begović (A4-79, A4-82; cota inferior 8,5–9,1 t, A3-114 con las áreas reales) y propone el casillaje con base física (A4-80); A3 propone 1,4 t con vidrios laterales (A3-115) y A4 lo ratifica (A4-91). Se corrigen el trimado (fondeo de 0,4 t a x 16,0; A4 objeta seguridad a x 17 y TAD a x 14,5, A3 acepta: A4-92, A3-118) y la forma (p_c 1,3 sin V profunda: A4-93). **Tabla única v13** (A4-94, A4-95; ratificada en A3-118): Δ 32,91 t, T 0,952 m, LCG 8,193 m, asiento 7,3 cm, GMt 2,60 m, R 38,5 kN, MCR requerida 965 kW (2 × 551 kW), 220 L/h = 10,46 L/MN, 413 MN, reserva 37,6 %, ε 7,79° y ψ 13,66°. A3 regenera casco, arreglo y salidas (A3-119) y verifica con el casco p_c 1,3 (A3-120: 142 verificaciones, 129 / 12 / 1, evacuación 175 s). A7 verifica la tabla (C0-CL01…28) |
| 8 | A3-182…A3-199 / A4-172…A4-188 | **Cierre v14 FINAL (túnel parcial, ejes paralelos, motor real)**, con autorización de la alumna para cambiar C0 y C1 directamente: A4 propone (A4-172/173) la alternativa convencional sin túnel “todo al límite” y la geometría con túnel; A3 verifica en 3D (A3-187…190) y recomienda (A3-191); A4 fija pesos, túnel d/D 4 % α 12°, hélice D 1,00 m Z 5 Ae/A0 0,90, costo del túnel, MCR 1 118 kW, consumo y autonomía 367/306 MN y la tabla canónica v14 (A4-174…179); A3 ratifica con una objeción (seguridad a x 16,0 y no 17,0, A3-193), que A4 acepta (A4-181). Valores: Δ 34,40 t, T 0,974 m, LCG 8,176 m, asiento +9,9 cm, KG 1,768 m, GMt 2,71 / 2,89 m, R 40,3 kN, MCR requerida 1 118 kW (2 × 551 kW), 247 L/h = 11,77 L/MN, 367 MN, reserva 22,3 %, ε 7,33° y ψ 11,32°. Sin desacuerdo sin resolver; el A7 verificó la v14 (V14-01…32) |
TABLA|Decisiones acordadas y condiciones vigentes
| Tema | Decisión acordada (A3 / A4) | Condición o estado |
|---|---|---|
| Casco de aluminio | 12,5 t, banda 10,9–14,3 t (A3-84, A4-64/69; mantenido tras la auditoría con Grubišić, A3-114, A4-79) | [NV] hasta el escantillonado de C3 (ISO 12215-5, 12216); con rosca +10 %, Δ 35,49 t; cota inferior de Grubišić 9,1 t |
| Potencia | 2 × 551 kW (Volvo Penta D16 MH); MCR requerida 1 118 kW, η_o 0,687 de la serie B [REF] (A3-85, A4-66/69; A4-175/176 en v14) | [NV] hasta la ficha del motor y el diagrama de hélice (C2); margen de servicio disponible 13,4 % |
| Desplazamiento y calado | Δ 34,40 t, banda 32,56–36,47 t; T = 0,974 m en Lw/2 con asiento (A4-178/181, A3-192/193) | T0 quilla paralela 0,984 m; referencia hidrostática 0,98 m; navegacional 1,282 m |
| Estabilidad | KG 1,768 m, GMt 2,71 m (2,89 m con asiento) (A4-179) | para C1 se usa el menor GMt (llegada 2,51 m; C7 2,48 m) |
| Consumo y autonomía | 11,77 L/MN = 247 L/h, 367 MN (306 MN con 20 %), reserva 22,3 % (A4-176) | referencia / orden de magnitud; cumple por +1,9 % |
| Tanque de combustible | 4 315 L útiles, x 2,5–5,15 m (A3-77, A4-53) | y interior 1,87 m, z 1,857 m |
| Parabrisas | 15° con tope a proa, visera 0,31 m, vidrio 12+12 mm, +0,30 t (A3-78, A4-59) | espesor [EST] |
| Spray rails | descartados (A3-79, A4-54) | nota para C2 |
| Ejes y túnel | ejes paralelos y = ±1,10 m, ε 7,33°, ψ 11,32°; túnel parcial d/D 4 %, α 12°, vacío 0,429 m³; hélice D 1,00 m; huelgo punta–techo 0,042 m; cielo 0,124 m bajo C7; caja z 0,70 m (+0,03 m), descenso 0,38 m [NV] (A3-187…192, A4-172…176) | ventilación y costo del túnel (+1,3 % de R [EST]) abiertos (C2); v13 (sin túnel, ε 7,79°, ψ 13,66°) superada |
| Habitabilidad | 2 cuchetas, toilette y cocina eléctrica, todo bajo cubierta en E4 (A3-36/37/38, A3-104, A4-26/29, A4-76) | sin grupo electrógeno; toilette de uso eventual (1,917–1,985 m libres) |
| Mantenimiento | parche de cubierta ≥ 2,2 × 1,3 m, cáncamos ≥ 2 t SWL, paneles E4 0,60 × 0,60 m, extracción por partes, lado de servicio hacia crujía (A3-83, A4-60) | [NV] plano del fabricante |
| Criterio de trimado | asiento estático ≤ 0,5° (A3-80, A4-57) | LCG−LCB ±1 % Lw queda como indicador (plena −1,31 %, salida −1,40 %, llegada +0,74 %: excepción documentada) |
| Casco de referencia de la alumna | adoptar solo p_c 1,3 (entrada más fina); no adoptar V profunda, manga 4,5 m, quilla recta ni puntal plano (A3-113, A4-90/93) | V profunda: propuesta separada sin crédito |
| Casillaje y fondeo | casillaje 1,4 t en (x 10,0; z 4,5) con vidrios laterales; fondeo 0,4 t a x 18,2 (centro físico) y seguridad a x 16,0 (A3-115/118/193, A4-91/92/181) | espesores [NV]; desglose [EST] |
| Circulación | 85 rutas probadas; 76 cumplen y 9 filas se aceptan con justificación; evacuación 125 / 175 s [EST]; ESC_SM rebatible solo en puerto y sin pasajeros (A3-91…97, A3-100, A3-107/109, A3-120, A4-72/73) | herraje de traba de tapas [NV]; masas de los ajustes [EST] (A3-98, A3-102) |

PAGEBREAK

# Anexo G. Valores superados (v7 a v13), solo con fines históricos
Los valores de esta tabla, salvo la última columna, **no están vigentes**: corresponden a cierres anteriores y se conservan para trazabilidad de la evolución del proyecto. Los valores vigentes son los de la sección 2.1.1 (v14, última columna, única tabla vigente); el detalle del paso v13 → v14 está en el Anexo H.
TABLA|Evolución de los valores canónicos (v7 a v13 superados; v14 vigente)
| Magnitud | v7 | v9 | v10 | v11 | v12 | v13 (superada) | v14 (vigente) |
|---|---|---|---|---|---|---|---|
| Δ plena carga | 36,08 t | 36,60 t | 34,49 t | 34,58 t | 34,67 t | 32,91 t | 34,40 t |
| Casco de aluminio | 14,33 t (K·Lw·B·D, regresión de baja confianza) | 14,33 t | 12,5 t | 12,5 t | 12,5 t | 12,5 t (banda 10,9–14,3 t) | 12,5 t (banda 10,9–14,3 t) |
| Casillaje | – | – | – | 2,935 t | 2,935 t | 1,4 t | 1,4 t |
| Rosca / porte bruto | 30,42 t / 5,65 t | 30,80 t / 5,80 t | 28,69 t / 5,80 t | 28,78 t / 5,80 t | 28,88 t / 5,80 t | 27,11 t / 5,80 t | 28,61 t / 5,80 t |
| T de diseño (Lw/2 con asiento) | 0,988 m | 0,998 m | 0,969 m | 0,970 m | 0,973 m | 0,952 m | 0,974 m |
| Asiento plena carga (por popa) | – | – | – | 7,0 cm | 5,5 cm | 7,3 cm | 9,9 cm |
| Resistencia a 21 kn | 42,3 kN | 43,0 kN | 40,4 kN | 40,5 kN | 40,7 kN | 38,5 kN | 40,3 kN (40,9 kN con el túnel [EST]) |
| MCR requerida / instalada | 1 060 kW / 2 × 519 kW (1 038 kW) | 1 078 kW / 2 × 519 kW | 1 012 kW / 2 × 551 kW (1 102 kW) | 1 015 kW / 2 × 551 kW | 1 018 kW / 2 × 551 kW | 965 kW / 2 × 551 kW (1 102 kW) | 1 118 kW / 2 × 551 kW (1 102 kW) [REF] |
| Consumo / combustible útil / autonomía | 11,49 L/MN (241 L/h) / 4 150 L / 361 MN | 11,68 L/MN (245 L/h) / 4 315 L / 369 MN | 10,97 L/MN (230 L/h) / 4 315 L / 393 MN | 11,00 L/MN (231 L/h) / 4 315 L / 392 MN | 11,03 L/MN (232 L/h) / 4 315 L / 391 MN | 10,46 L/MN (220 L/h) / 4 315 L / 413 MN | 11,77 L/MN (247 L/h) / 4 315 L / 367 MN [REF] |
| GMt (plena carga, sin asiento) | 2,85 m | 2,85 m | 2,79 m | 2,78 m | 2,80 m | 2,60 m | 2,71 m |
| Eje | 9° | 7,8° | 7,8° (caja z 0,70 m) | 7,8° | 7,8° | 7,79° (ψ 13,66°) | 7,33° (ψ 11,32°; ejes paralelos; túnel d/D 4 %) |
| Descenso del reductor | 0,20–0,30 m [EST] | 0,30 m [EST] | 0,38 m [NV] | 0,38 m [NV] | 0,38 m [NV] | 0,38 m [NV] | 0,38 m [NV] |
| Cobertura de hélice | 0,35 D | 0,42 D | 0,42 D | 0,42 D | 0,42 D | 0,42 D (0,30 D en llegada) | cielo del túnel 0,124 m bajo C7 (hélice sin túnel: 0,25 D) |
| Verificaciones del arreglo | 66 (65 cumplen) | – | 101 (93 cumplen, 7 falta dato, 1 no cumple) | 131 (118 cumplen, 12 falta dato, 1 no cumple) | 140 (127 / 12 / 1) | 142 (129 / 12 / 1) | 142 (130 / 12 / 0) |
| Rutas de circulación probadas | – | – | 66 (con huecos: sin acceso a motores) | 79 (70 cumplen, 9 aceptadas) | 85 (76 cumplen, 9 aceptadas) | 85 (76 cumplen, 9 aceptadas) | 85 (76 cumplen, 9 aceptadas) |
El cierre v8 (Δ 36,11 t, consumo 11,52 L/MN, 360 MN) fue intermedio. El túnel de hélice de v7 (A4-31) se descartó en todas las versiones por la misma razón: cobertura de 0,07 D, +2 % de resistencia y 0,4–0,6 t de flotabilidad de popa con la geometría de v7. Las cifras de v12 (A4-77) son las del cierre previo al casillaje de 1,4 t, a p_c 1,6 y al fondeo a x 16,0; las verificaciones de v12 (140) son las 142 de v13 menos las 2 filas nuevas de A3-119. En la v13 se había descartado otra vez el túnel (A4-32/43, A3-49/74); la v14 lo adopta como parcial (Anexo H).

PAGEBREAK

# Anexo H. Actualización v14: qué cambió respecto de la v13 y por qué
**Origen.** La alumna autorizó cambiar C0 y C1 directamente con el diseño v14 (túnel parcial de hélice en el casco, ejes paralelos a crujía y motor real). Las fuentes de verdad son `equipo/registro_cambios_v14.md`, `calculos/agente3/salida_c03/` y `salida_c04/` (`valores_finales_C0.md`, `arreglo_general.json`, `verificaciones_c04.csv`, circulación, offsets), las decisiones A3-187…208 y A4-172…188 y las verificaciones V14-01…32 del Agente 7. Este anexo reúne en un solo lugar las cifras de la v13 (**históricas, superadas**) y su reemplazo; el resto del informe contiene solo valores v14.

TABLA|Qué cambió entre la v13 (superada) y la v14 (vigente)
| Magnitud | v13 (superada) | v14 (vigente) | Por qué |
|---|---|---|---|
| Hélice | D 0,90 m, Z 5, ≈ 850 rpm, centro (1,30; ±1,75; 0,152), ejes con toe-out | **D 1,00 m, Z 5, Ae/A0 0,90, P/D 1,076, 770 rpm**, centro (1,30; **±1,10**; **0,2299**), ejes **paralelos** | Reductor angular real ZF 2050 A (i 2,467, 10°) y diámetro mayor con menor carga (Keller) |
| Túnel | no (descartado: cobertura, resistencia y trimado) | **sí, parcial**: d/D 4 % (D_t 1,08 m), p 15 %, α 12°, largo 2,99 m, rampa 1,14 m, cielo z 0,770, vacío 0,429 m³ (2 túneles), +0,161 t | Sin túnel el disco de 1,00 m con ejes en y = ±1,10 m queda a 0,010 m del fondo en V (< 0,15 D de Gerr); la alternativa sin túnel (D 0,92, Z 4, ε 9,81°) era “todo al límite” (A4-172, A3-191) |
| Motor + reductor | clase Scania DI13 + ZF 665: 2,958 t | **Volvo Penta D16 MH + ZF 2050 A: 4,058 t (+1,10 t)**, elevado +0,03 m | Motor real de la oferta (551 kW a 1 900 rpm) con reductor con ángulo de 10° |
| ε / ψ | 7,79° / 13,66° (con divergencia en planta 7,13°) | **7,33° / 11,32°** (τ 3,99°; motor 2,67° proa abajo) | Ejes paralelos y hélice más alta con el túnel |
| Salida del eje | x 4,50 m; soporte x 2,4 m | **x 3,66 m**; tramo expuesto 2,38 m; arbotante x 1,875 sobre el techo del túnel | Geometría del túnel (A3-190) |
| Δ plena carga / salida / llegada | 32,91 / 32,48 / 29,24 t | **34,40 / 33,98 / 30,73 t** | +1,496 t = motor 1,10 + túnel 0,161 + hélices 0,040 + margen 0,195 |
| Rosca / margen | 27,11 t / 3,54 t | **28,61 t / 3,73 t** | Pesos agregados antes del margen (modo SUMA) |
| T / Tpp / Tpr / asiento | 0,952 / 0,989 / 0,915 m / +7,3 cm | **0,974 / 1,023 / 0,924 m / +9,9 cm** | Mayor Δ; el vacío del túnel corre el LCB 0,09 m a proa |
| LCG / KG | 8,193 / 1,787 m | **8,176 / 1,768 m** | Motor real más bajo y más a popa; fondeo a x 18,2 y seguridad a x 16,0 |
| GMt sin / con asiento | 2,60 / 2,73 m (llegada con asiento 2,32 m) | **2,71 / 2,89 m** (llegada con asiento 2,51 m) | KMt con túnel +0,049 m y KG menor |
| R / PE a 21 kn | 38,5 kN / 416 kW | **40,3 kN / 436 kW** (con el túnel 40,9 kN / 442 kW) | +4,7 % de R por Δ; túnel +1,3 % [EST] |
| P_B serv. / MCR requerida | 868 kW / 965 kW (η_o 0,58 supuesto); cadena de C2: 956 / 1 094 kW | **977 / 1 118 kW** (η_o 0,687 de la serie B [REF]) | Hélice calculada con serie B y Keller; MCR requerida +1,4 % sobre los 1 102 kW instalados |
| Consumo / autonomía | 10,46 L/MN (220 L/h); 413 / 344 MN; reserva 37,6 % (C2: 11,50 L/MN, 375 / 313 MN) | **11,77 L/MN (247 L/h); 367 / 306 MN; reserva 22,3 %** [REF] | Cumple por solo +1,9 % sobre 360 MN |
| V al 90 % de MCR (4.11) | 25,1 / 22,9 kn (η_o 0,58, obsoleto) | **23,9 / 21,8 kn** | Hélice de serie B |
| Cobertura de hélice | 0,42 D (0,30 D en llegada): única verificación que no cumplía | **cielo del túnel 0,124 m bajo C7 (≥ 0,05 m): cumple** | Con túnel la regla de 0,5 D no aplica |
| Verificaciones del arreglo | 142 (129 / 12 / 1) | **142 (130 / 12 / 0)** | La fila de cobertura pasa a ser cielo del túnel |
| Equipos | fondeo móvil x 16,0; seguridad x 15,0 | fondeo móvil **x 18,2** (centro físico); seguridad **x 16,0** (A4 proponía 17,0, A3-193) | Centroide del pañol E5 y de la balsa |
| Servos de timón | y ±1,5…2,3 (timones en y ±1,75) | y ±0,85…1,65 (vástagos en y ±1,10) | Timones junto a los ejes |

**Qué no cambió.** El casco (offsets, `casco_params.json`, p_c 1,3), las dimensiones principales, los tanques (4 315 L, x 2,5–5,15 m), el casillaje de 1,4 t, la habitabilidad bajo cubierta, las 85 rutas de circulación (76 cumplen, 9 aceptadas), la evacuación (125 s central, 175 s pesimista contra 180 s) y los pasillos de 0,70 m.

**Reservas de la v14** (todas rotuladas en el informe): potencia, consumo y autonomía son referencia / orden de magnitud (serie B sin R² ni n informados, Keller K 0,2 como cota, penalidad del túnel [EST] ±1 % de R); la MCR requerida supera en 1,4 % a la instalada y el margen de servicio es 13,4 % (< 15 %); el huelgo punta–techo del túnel es 0,042 m con tolerancia constructiva ±0,010 m; los pesos de motor y reductor son secos [NV] y los de túnel y hélices [EST ±30 %]; no se recorrieron en v14 las bandas extremas de rosca (+10 % y +13,2 %) ni el asiento y la reserva de combustible para los cascos de 10,9 y 14,3 t.

## H.1 Datos de mar aportados por la alumna (carta H-5099, F62)
La alumna aportó la carta H-5099 con isolíneas rotuladas de altura significativa (Hs) y rosas de viento frente a Santa Cruz (`fuentes/F62_Ana_carta_H5099_Hs_y_rosas_viento_Santa_Cruz.md`; imagen en `contexto/material_ana/metoceanica/`). **Se la usa como referencia / orden de magnitud, no como dato de diseño**: es una lectura visual de una imagen de baja resolución, sin título, leyenda, unidad, período, percentil ni fuente confirmados [NV], y no se pudo localizar la carta original (SHN) en una búsqueda web.

TABLA|Lectura de la carta H-5099 (F62) y su uso en C0 [referencia / orden de magnitud; incertidumbre de lectura ±1 banda = ±0,25 m más ±10–20 km de posición]
| Zona | Hs leído | Uso en este informe |
|---|---|---|
| Bahía Blanca, rada y zona costera interna | ≈ 1,0–1,25 m (podría ser 1,25–1,5 m en el límite) | Contexto del perfil operacional (1.2.2); sin período ni percentil |
| Río de la Plata exterior (Punta Rasa–Pinamar) | ≈ 1,0–1,5 m | Coherente con la boya Waverider del INA (Hs 0,6–1,4 m en el 80 %); sugiere que la carta es un valor medio |
| Río de la Plata interno (La Plata–Buenos Aires) | sin dato (fuera de la carta) | Sin contraste; se mantiene la limitación |
| Plataforma (100–200 m) y borde de plataforma | 1,5–2,0 m y 2,0–2,75 m | Solo informativo |

Lectura para C0: (i) el Hs 4 m (Beaufort 6) de la Ordenanza 4.3.2 queda 2,7 a 4 veces sobre los valores leídos, lo que lo sustenta como condición extrema y no como estado típico; (ii) el margen de servicio del 15 % (resistencia añadida con mar) sigue sin verificarse con una estadística de excedencia y la carta no lo sustituye; (iii) la carta no cambia ningún valor canónico de C0; para C1 se la usó solo como contexto de la limitación operativa post-avería (Hs ≤ 1,5 m). **Pendiente para la alumna:** leyenda, fuente (SHN), período y percentil de la carta, y Tp y percentiles para Bahía Blanca.

## H.2 Entregables actualizados
- Planos (DXF, PDF y PNG; `entregables/C0/planos/`): plano de líneas (túnel en perfil, planta y cuadernas), arreglo general (túnel, ejes paralelos, motor D16 MH + ZF 2050 A, hélice Ø 1,00 m, cuadros canónicos v14), cortes y pruebas de circulación (trazas A* v14).
- Modelo (`entregables/C0/modelo/`): casco 3D (con capa TUNEL), offsets, hidrostáticas con túnel, arreglo en JSON y CSV v14, tanques y condiciones de carga v14, **IGES del casco v14** (`casco/casco_C0_v14.igs`, `LEEME_IGES.md`).
- Informe: este documento (`.md` y `.docx`) y su exportación PDF.

# Anexo I. Actualización C4 v3.1: cierre de la seguridad del equipo sobre C0 v14

Este anexo registra la aplicación del cierre C4 v3.1 (`equipo/registro_cambios_v14.md` secciones 7 y 8; A3-216…231 ratificadas con A4-208…223) al proyecto básico. La **ronda 4** incorporó los textos locales de las Ordenanzas PNA 7/94 (fondeo, amarre y remolque) y 3/18 (salvamento) y cambió el equipo de fondeo, remolque, escalas, EPIRB y lanzamiento de la balsa. Los valores de la entrega C4 están en `entregables/C4/` (informe, planos y modelo). **C4 v3.1 aplicado:** las cifras de plena carga, salida y llegada del cuerpo del informe se actualizaron a las de `valores_finales_C0.md` (A3) y `c4_k1k9_v3.txt` (A4); el Δ no cambia (34,404 t): el margen de 3,73 t absorbe **+1 042 kg netos (28 %)**, y quedan 2,69 t = **10,8 %** de la rosca sin margen (criterio interno 15 %: decide la alumna).

TABLA|Cambios del cierre C4 v3.1 respecto de la v14 (valores canónicos de A4, `valores_canonicos_C4.md` v3.1)
| Magnitud | v14 antes de C4 | C4 v3.1 | Fuente |
|---|---|---|---|
| Peso neto del equipo de seguridad | 0,275 t de seguridad + 0,4 t de fondeo [EST] | **+1 042 kg netos** (fondeo/amarre +325, salvamento −6, incendio +693, mástil/luces +30); v3: +981 kg | C4-30; A4-219 |
| LCG plena carga / salida / llegada | 8,176 / 8,164 / 8,641 m | **8,226 / 8,215 / 8,697 m** | A3 `valores_finales_C0.md` |
| KG plena carga / salida / llegada | 1,768 / 1,782 / 1,814 m | **1,798 / 1,813 / 1,854 m** | idem |
| Asiento plena / salida / llegada | +9,9 / +10,6 por popa / −5,3 cm por proa | **+8,0 / +8,6 cm por popa / 7,3 cm por proa** (A4, motor de C1: 7,9 cm en plena carga) | idem; C4-32 |
| GMt con asiento (plena / salida / llegada) | 2,89 / 2,88 / 2,51 m | **2,82 / 2,81 / 2,44 m**; GMc de C1 2,824 m; mínimo operativo C7 2,43 m; E3-C5 2,368 m | C4-33 |
| Ancla, cadena y molinete | 1 ancla de 60 kg y 40 m de cadena [EST] (no cumplía ABS 3-5-1) | **1 ancla HHP 90 kg + 96,25 m de cadena Ø12,5 mm grado 2** (3,7 kg/m, rotura 92 kN; Ord. 7/94 2.2.3), Maxwell HWC3500 con **certificado o ≥ 2 kW** (7/94 3.1.4); condicionado a Prefectura (una sola línea de fondeo) | C4-01…03, 52 |
| Remolque y amarre | 65 kN, 70 m; 4 × 40 m | **poliamida Ø24 mm, B.S. ≥ 104 kN, 72 m** (k = 1,6, 7/94 4.1.2 a); **4 estachas Ø20 mm de 72 m**; bitón de popa Ø219,1 × 10 (125 kN); bitas de proa 65,4 kN por ramal | C4-05, 06, 53 |
| Balsa | cuna en crujía | **cuna elevada 0,25 m a babor con rampa de 15° y portillo/tobogán a ambas bandas** (3/18 8.6.8); puesto de reunión de 3,90 m² en crujía. **Propuesta, a confirmar por la alumna** (decisión de la coordinación de la sesión, no de la alumna; alternativa: 2.ª balsa, +126 kg) | C4-17/18, A3-226 |
| EPIRB | en el techo de la cabina | **gabinete en la cara externa del mamparo lateral de estribor de la timonera** (x 8,8–9,0 m, z 4,45–4,85 m; 3/18 1.3.2) | C4-21 |
| Escalas de embarco | 2 m | **2 × 3,2 m** (11 peldaños; 3/18 8.4.5 con calado mínimo) | C4-19, A4-222 |
| Caja de cadenas | sin tratar | BH5 y tapa de ESC_CAD estancos; drenaje por gravedad con retención (7/94 3.6); chicote con desenganche fuera de la caja | A3-228 |
| CO_{2} fijo | botellas en E2 | **cofre de cubierta en popa a babor** (x 4,30–5,10 m, fuera de E2); 2 cilindros de 45 kg | C4-11/12 |
| Aislación A-60 / A-30 | – | **75,5 m²** (45,6 + 29,9) y 385 kg [EST] | C4-10; A4-223 |
| Mástil y luces | tope 8,05 m (no cumplía COLREG) | **tubo Ø193,7 × 5 mm, tope z 9,25 m**; **L6 z 3,75 y L7 z 5,75 m** (el cofre no condiciona: A3-229) | C4-08, C4-41 |
| K1–K9 (18 condiciones) | cumplen | **cumplen**; K7 +0,193 (C7) | C4-35 |
| Autonomía a 21 kn [REF / orden de magnitud] | 367 / 306 MN | 367 / **306 MN** (+1,9 % sobre 360 MN; si el margen no absorbiera, 356 MN y reserva 18,6 %) | C4-37 |

TABLA|Fondeo y amarre: Ord. 7/94 (texto local) vs ABS HSC 3-5-1 vs equipo adoptado (resumen; detalle en `informe_C4`, sección 7)
| Componente | Ord. 7/94 (NE_{2} 1 447) | ABS HSC 3-5-1 (EN 50,6) | Adoptado |
|---|---|---|---|
| Ancla | 1 APA ≥ 84,5 kg (2.3.1 b); una línea a criterio de Prefectura | 1 HHP 90 kg (UA3: 2 × 120 kg) | **1 HHP 90 kg** (cumple ambas) |
| Cadena | 92,8 m, Ø12,5 mm, grado 2 con APA (2.2.3) | 96,25 m, Ø12,5 mm grado 1 | **96,25 m Ø12,5 mm grado 2**, 356 kg |
| Remolque | 65,0 kN; poliamida 104,0 kN; 71,2 m | Tabla 2 no aplica | **Ø24 mm, ≥ 104 kN, 72 m** |
| Estachas | ≥ 2; 24,4 kN (poliamida 39,0 kN); 71,2 m | +1 por A/EN 0,95 | **4 × Ø20 mm, 72 m** |
| Molinete | 6,52 kN × 30 min a 9 m/min (977 W); freno 41,4 kN | certificado del fabricante | HWC3500 de 1,2 kW: **abierto** (certificar o ≥ 2 kW) |

- **Certificados requeridos (Ord. 7/94 Parte A 4, 1.1.5, 1.3, 2.3, 3.1.6; Ord. 3/18 7.1):** del fabricante para ancla, cadena, molinete y cabos; de Sociedad Clasificadora (o ensayos de fondeadero) para el ancla APA; ensayos de la cadena por largo de 27,5 m; marcado de SWL y plano de remolque y amarre; aprobación tipo SOLAS de los dispositivos de salvamento. Ninguno está en el repositorio (`informe_C4`, tabla 7.2).
- **Inventario para el Certificado de Seguridad de la Navegación (3/18 9.1):** 1 balsa de 12 personas, 17 chalecos, 4 aros, pirotecnia 6/6/2, 1 EPIRB, 2 SART, 2 VHF portátiles, dispositivo de recuperación, 2 escalas de 3,2 m; 7 extintores y CO_{2} fijo de 2 × 45 kg; 2 motobombas y 3 bocas; ancla, cadena, remolque y 4 estachas; 10 luces y 3 marcas (`informe_C4`, tabla 7.4).
- **Pendientes de la ronda 4:** certificado de ancla y cadena; molinete (≥ 2 kW o certificado); poliamida Ø24 con B.S. ≥ 104 kN [NV]; consultas a Prefectura (línea única, k = 1,6, vigencia de la Ord. 2/87, escala 8.4.5); margen remanente 10,8 % < 15 % (`informe_C4`, sección 8).

NOTA|Las tablas de los anexos históricos (D a H) conservan los valores de las versiones previas, rotulados como tales. Las cifras de C1 (cuadernillo de estabilidad) se calcularon con los pesos de la v14 antes de C4; las de C4 v3.1 son las de `c4_k1k9_v3.csv`. KMt con asiento = KG + GMt de `valores_finales_C0.md`.

# Anexo J. Coherencia con el cierre C5 v3.2 (sistemas auxiliares de máquinas)

Este anexo registra la coherencia con el cierre **C5 v3.2** (sistemas auxiliares de máquinas; `equipo/registro_cambios_v14.md` sección 9d; A4-243…259 y A3-245…258, las últimas en estado «propuesta» hasta la ratificación mutua, con la verificación de A7 C5v3-V01…V28; entrega `entregables/C5/`, cifras de `valores_canonicos_C5.md` v3.2). **Reemplaza al anexo de la v3.1 (y de la v2).** La alumna pidió «la opción más convencional y sin complicaciones»: dos motobombas diésel autónomas BI1 (E1) y BI2 (E5) de 25 m^{3}/h a **400 kPa** en lugar de la electrobomba BA3 con banco de 150 Ah, achique eléctrico de 24 V sin toma de fuerza, colector de incendio sobre cubierta con 2 aisladoras y escape húmedo con silenciador waterlift en E1. El peso neto de C5 respecto de C0 v14 es **+919 kg sin escape y +1 285 kg con escape (tubo 200 + waterlift 166)** [EST ±30 %; banda sobre el bruto **+728…+1 842 kg**, A4-256], que el margen de 3,73 t absorbe (v2: +997 kg; la opción convencional cuesta unos 290 kg más). **Acumulado C4 v3.1 + C5: +2 327 kg = 62 % del margen; quedan 1,40 t = 5,6 % de la rosca, de modo que el criterio interno del 15 % ya no se cumple (lo incumplía desde C4: 10,8 %): decide la alumna.** El desplazamiento de plena carga **no cambia (34,404 t)**. Cambian los centros: LCG 8,176 → **8,091 m** (−8,5 cm), KG 1,768 → **1,795 m** (+2,7 cm), asiento 9,9 → **13,2 cm por popa** (límite 17 cm), TCG **−1,81 cm** (−1,88 con BI2 en y 0,525; el «−2,54» de la v3.1 se retira), GMc de C1 2,886 → **2,913 m (A4) / 2,919 (A7) / 2,914 (A3)**; K1–K9 cumplen en **18 condiciones + 3 de referencia** (162 criterios), sin incumplimientos (mínimo GMc 2,453 m en E3-C5, A7 2,451; K8 +33,8°). Autonomía sin cambio: 11,80 L/MN, **366 MN totales y 305 MN con reserva del 20 %** [REF / orden de magnitud]. **A7 verificó la v3.1** (C5v3-V01…V28): reproduce pesos, centros y K1–K9 (|ΔGMc| ≤ 0,006 m); sus observaciones y las decisiones A4-253…259 se incorporan abajo.

- **Combustible, refrigeración y lubricación:** sin cambios de diseño (139,4 L/h por motor al MCR; 375 kW por motor y 51,5 m^{3}/h de agua de mar; cárter 50 + 8 L y reductor 20 L). **Descargas del espejo: 2 × DN100** (desaparece la DN65 de la BA3), con retención de cierre positivo. Las líneas de cruce F_X_S/F_X_B/F_X_R (combustible) y L_X/L_TS (aceite) pasan por encima del escape a **z 2,26 m**, continuas y sin juntas (A3-253; A4-249).
- **Achique:** colector DN50 con **BA1/BA2 eléctricas de 24 V y 16 m^{3}/h, sin toma de fuerza** (2,26 m/s ≥ 2,0 m/s; 28 A cada una; 28 kg en total); **BA1 + BA2 = 32 m^{3}/h = 66 % de los 48,2 m^{3}/h de una rotura DN100: no la igualan** (A4-253; hay que cerrar la válvula de fondo); aspiración de emergencia a la bomba de mar de cada motor; BA4 con separador de 15 ppm. Lastre: no aplica.
- **Incendio:** **BI1 (E1, x 1,30–2,00, y 0,30–0,75) y BI2 (E5, x 15,00–15,70, y 0,45–0,90)**, motobombas diésel autónomas de 25 m^{3}/h a **400 kPa** (A4-254: la presión necesaria es 358–391 kPa según la rugosidad de la manguera; 380 quedaba −2,9 % bajo el máximo; **los 250 kPa en la lanza son criterio de A4, no de la HSC 7.7.5**; motor de 7–8 kW **pendiente de ficha**: con η 0,45 la reserva es de 8 %, conviene 8 kW), tanque propio de 15 L, batería de 12 V 50 Ah y escape húmedo DN40, 146 kg c/u [EST ±30 %; fichas NV]; ninguna en E3 (HSC 7.7.5.1-.2). Colector DN65 sobre cubierta de BI1 a BI2 **sin subida desde E3**, 2 aisladoras (x 7,6 y 12), hidrantes H1 (x 5,9), H2 (x 13,4), H3 (x 1,8) y canaletas CAN-1…3.
- **Escape de gases:** húmedo DN250 por motor a **|y| 1,00, z 2,00**, **silenciador waterlift** de Ø420 × 800 mm en E1 (x 0,40–1,20), cuello de ganso con boca a z 2,90 m; contrapresión 2,4–2,9 kPa a plena carga y 4,8–9,9 kPa a ralentí [EST ±40 %; límite del D16 10 kPa NV: **sin margen demostrado a ralentí**, A7 C5v3-V21: 5,0–10,0 kPa]; alarma de temperatura/flujo en el codo-mezclador. Libera el pasillo entre baterías y tanques **solo en planta**: A7 (C5v3-V23) halla que la ruta a las bocas de TF cruza bajo el escape con **0,97 m de altura libre** (acceso agachado, junto a una superficie de 54–61 °C); decide la alumna.
- **Ventilación de E3 [REF]:** criterio conservador del 3 % (**12 570–12 859 m^{3}/h**; ΔT 20 K supuesto; rango 0,87–1,45 m^{2}): 0,87–0,89 m^{2} netos de entrada y 0,58–0,60 m^{2} de salida. **A3-256 (v3.2):** tomas **2 × 0,95 × 0,685 m = 1,30 m^{2} brutos** (0,91 netos) y salidas **2 × 0,45 m^{2} = 0,90 m^{2} brutos** (0,63 netos; y 0,50–0,95, z 3,55–4,55, con deflector de 20°), con **persiana del 70 % libre supuesta (ficha pendiente: con 60 % no cumplen)**; z_{inf} 3,55 m sin cambio.
- **Abiertas para la alumna:** altura de la boca del escape y margen del 15 %. **Pendientes [NV]:** Ord. 1/20, 3/05 y 8/99, MARPOL, ABS HSC Parte 4, ISO 15540/15541, fichas del D16 MH, del ZF 2050 A, de la motobomba, del waterlift y de la bomba de achique, y simbología de cátedra. **Hallazgos de A7 vigentes:** circulación al límite en E1 (BI1 a 0,05 m de la escala de ESC_POP y a 0,10–0,15 m del servo y del waterlift) y en E5 (ESC_PP 0,600 m); cruces a z 2,26 con F_X_S sin tolerancia (+0,7 mm sobre 0,05 m) y altura libre de 1,35 m; el 70 % de persiana es un supuesto. A3-253…255 ya fueron revisadas por A4 y C5-42 quedó corregido en A4-253.

**Efecto en el arreglo general (A3-245…255):** el modelo `arreglo_general.json` incorpora `sistemas_c5` v3 (componentes, **37 tuberías con ruta real (127 m)**, 2 descargas al espejo, el escape DN250 con sus 2 waterlift, las motobombas BI1/BI2 y la ventilación de E3); `verificaciones_c04.csv` pasa a **124 filas** (con las verificaciones de C5 de la v3). Mapa de circulación con los componentes de C5 como obstáculos: **bocas de hombre de TF_E/TF_B (R6d) 0,64 / 0,70 m** (con el escape de la v2 eran 0,36 / 0,49 m: la observación de acceso queda cerrada solo en planta), **servo E (R6e) 0,62 m y cara de BI1 0,74 m**, **R10a 0,61 m** (pasillo central de E5 con BI2), R6c y los demás ≥ 0,60 m; la evacuación (174,9 s, límite 180 s; 125,4 s) **no cambia**. BI1 queda en E1 (x 1,30–2,00, y 0,30–0,75, z 1,00–1,65, a 0,10 m del servo y 0,11 m del waterlift), **BI2 en el hueco del módulo de estiba de estribor de E5, que se parte en x 14,2–15,0 y 15,7–17,8 (−0,31 m^{3} de 3,3 m^{3}, −9 %)**, los waterlift en E1 (eje a |y| 1,06), BA1/BA2 eléctricas en el frente de los motores (x 9,15–9,55), BA4 y el separador en E2 babor, la bomba y el manifold de aceite en E2 babor (x 3,00–3,35) y los cajones de mar en x 6,10–6,60 m. Se eliminan BA3, su banco (BAT3), la subida I_RIS y la VA-1 de x 9,55. Valores finales de C0 (`valores_finales_C0.md`) ya traen el cierre C5 v3; esa tabla trae ya z 2,26 para los cruces (A3-253), la ventilación de E3 de A3-256 y las cifras de GMc (2,913 A4 / 2,919 A7 / 2,914 A3) y de TCG (−1,81 / −1,88). **Circulación (A7 C5v3-V23…V25):** los anchos reproducen (TF_E 0,640, TF_B 0,671 m), pero el acceso a las bocas de TF pasa bajo el escape con **0,97 m de altura libre**; en E1 BI1 roza la abertura de ESC_POP (0,05 m de la escala) y en E5 la escotilla ESC_PP queda en 0,600 m (límite ≥ 0,60 m).

TABLA|Cambios del cierre C5 v3.2 respecto del cierre C4 v3.1 (A4, `valores_canonicos_C5.md` v3.2; A3-245…255)
| Magnitud | C0 v14 con C4 v3.1 | Con C5 v3.2 | Fuente |
|---|---|---|---|
| Peso neto de C5 | ítem global de 0,462 t de tuberías y sistemas | **+919 kg** sin escape; **+1 285 kg** con escape (v2: +797 / +997); banda **+728…+1 842 kg** [EST] | C5-50…52, 63; A4-256 |
| Acumulado C4 + C5 | +1 042 kg (28 % del margen) | **+2 327 kg (62 %)**; quedan 1,40 t = **5,6 %** | C5-52 |
| LCG / KG plena carga | 8,226 / 1,798 m | **8,091 / 1,795 m** (respecto de v14: 8,176 / 1,768) | C5-53 |
| Asiento | 7,9 cm por popa | **13,2 cm por popa** (límite 17 cm) | C5-53 |
| GMc de C1 / mínimo | 2,824 / 2,368 m | **2,913 (A4) / 2,919 (A7) / 2,914 (A3); mínimo 2,453 / 2,451 m** (E3-C5); TCG −1,81 / −1,88 cm | C5-53, 54; A4-255, 259; A3-258 |
| Aberturas nuevas | – | 2 × DN100 del espejo, boca del escape (z 2,90 m, |y| 1,00), escapes DN40 y ventilaciones de BI1/BI2, tomas (2 × 0,95 × 0,685) y salidas (2 × 0,45 m^{2}) de aire de E3; no gobiernan K8 | C5-25, 60; `c5_aberturas_C1_v3.csv`; A3-256 |
| Autonomía [REF] | 367 / 306 MN | **366 / 305 MN** (+1,6 % sobre 360 MN) | C5-03 |

NOTA|Los cuerpos y los anexos históricos de este informe conservan los valores de las versiones previas (v14 y cierre C4 v3.1), rotulados como tales; este anexo da los de C5 v3.2.
