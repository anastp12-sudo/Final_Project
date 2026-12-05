CARATULA|Alumna: Ana [completar apellido y legajo]|Departamento de Ingeniería Naval – Proyecto Final [completar universidad, cátedra y docentes]|Fecha de emisión: 5 de diciembre de 2026|Etapa: C0 – Proyecto básico (perfil operacional, características principales, formas del casco y arreglo general preliminar)|Versión 2 (con las correcciones de la revisión de la etapa)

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
| E1…E6 | Locales bajo cubierta (servomotor, auxiliares, máquinas, servicios, pañol, pique) | – |
| [EST] | Valor estimado de ingeniería a confirmar | – |

PAGEBREAK

# Resumen y nota de metodología
Se desarrolla el proyecto básico de una lancha de prácticos de 21 m de eslora total, con puerto de asiento en Bahía Blanca y operación también en el Río de la Plata, para 8 prácticos y 3 tripulantes, velocidad de servicio de 21 kn, autonomía de 300 MN, dos motores diésel con hélices de paso fijo y casco de aluminio naval. La condición de diseño es la plena carga: Δ = 35,23 t, T = 0,978 m, con rosca de 29,64 t y porte bruto de 5,60 t; la potencia de servicio es 930 kW (2 × 519 kW instalados), el consumo 235 L/h (11,2 L/MN) y el combustible útil de 4 083 L da 364 MN a 21 kn (304 MN con 20 % de reserva). Todos los valores del informe provienen de la tabla única de valores canónicos de la sección 2.1.1.

**Nota de metodología sobre las herramientas.** La consigna prevé Maxsurf Modeler/Stability para formas y espacios y AutoCAD para el arreglo general. No se dispuso de esos programas, por lo que se los sustituyó por un modelo paramétrico propio en Python (`calculos/agente3/casco.py`), que genera la superficie del casco por cuadernas, calcula las hidrostáticas por integración de áreas seccionales (verificadas contra la fórmula analítica con diferencia de −0,03 %) y un módulo de tanques y espacios (`calculos/agente4/tanques/tanques.py`) que intersecta cajas de espacio con las cuadernas del casco (validado: suma de volúmenes hasta T = 0,98 m = 34,050 m³ contra 34,049 m³ del casco). Los planos se producen en DXF (ezdxf) con exportación a PDF y PNG de alta resolución (220 dpi). **El paquete del modelo está en `entregables/C0/modelo/`:** DXF 3D del casco (`casco/casco_3d.dxf`: 42 secciones de 3 puntos y las capas SECCIONES, CUBIERTA, LINEAS_AGUA, LONGITUDINALES, QUILLA_RODA, PANTOQUE, TRANCANIL, ESPEJO, PERPENDICULARES y FLOTACION_DISENO), offsets (`offsets_semimangas.csv`, `offsets_puntos.csv`), hidrostáticas, DXF 3D de tanques y espacios (`tanques/tanques_espacios_3d.dxf`, sólidos recortados por el casco, una capa por tanque), tabla de tanques con permeabilidades (`tanques/tanques_maxsurf.csv`), los scripts generadores y un `LEEME.md` con los pasos para cargarlo en Maxsurf: importar las curvas y construir la superficie, fijar en *Data > Frame of Reference* la perpendicular de popa en 0,000 m, la de proa en 19,500 m y la línea base en 0,000 m, en *Data > Coefficients* la longitud de 19,50 m y el calado de 0,98 m, y recrear los tanques en Maxsurf Stability (ver 3.1). El DXF contiene curvas, no una superficie ni un IGES. La corrida final en Maxsurf/AutoCAD queda como tarea de la alumna con esos archivos; los valores aquí informados deben reproducirse allí dentro de las tolerancias usuales.

**Estado de los resultados.** Los valores marcados [EST] son estimaciones de ingeniería sin fuente verificable en `fuentes/`; se enumeran en la sección 5. Cada párrafo de texto lleva al comienzo una marca [sección-orden] (por ejemplo [2.5-1]) para citarlo; las ecuaciones, tablas y figuras tienen numeración correlativa propia. Los códigos A3-xx y A4-xx de las columnas “Origen” corresponden a decisiones de proyecto resumidas en el Anexo D; [n] remite a las Referencias.

# 1. Perfil operacional

## 1.1 Buques adoptados como modelo (consigna 1.a)
La cátedra y la alumna preseleccionaron tres lanchas de prácticos como modelos (material en `contexto/material_ana/`, planos de arreglo general de los astilleros); se las complementa con una base de 46 lanchas de 13 a 23 m (34 de la planilla de la alumna y 12 adicionales de fichas de fabricantes, fuente [3]) usada en las regresiones de la sección 2.

FIG|contexto/material_ana/ORC181-GA_end-1_-_MODELO_1.jpg|10.5|Modelo 1: Hart Marine / Pantocarène ORC 181.P-sr, plano de arreglo general (perfil, cubierta, sección y bajo cubierta). Fuente: plano del astillero provisto por la cátedra [8].

FIG2|contexto/material_ana/ORC_156_-_MODELO_2.jpg|contexto/material_ana/Pilot_Launch_Cheoy_Lee_-_MODELO_3.jpg|Modelo 2 (Hart ORC 156.P-se, izquierda) y Modelo 3 (Cheoy Lee 15 m Pilot Launch, derecha). Fuentes: planos de los astilleros [9], [10].

TABLA|Características de los buques modelo (datos de planos y fichas de fabricante; [EST] = no publicado)
| Característica | M1 Hart ORC 181.P-sr | M2 Hart ORC 156.P-se | M3 Cheoy Lee 15 m | Referencia local: ZEYA LP (21 m) | Referencia: BWB Pilot 20 WP | Referencia: Damen Stan Pilot 2205 |
|---|---|---|---|---|---|---|
| LOA [m] | 18,55 | 16,00 | 15,00 | 21,0 | 20,3 | 22,7 |
| Lw [m] | 17,40 | 14,94 | 13,65 | n/d | n/d | n/d |
| B (BOA) [m] | 6,14 (casco 5,50) | 5,39 | 4,40 (trazado) | 8,2 (no verificado) | 6,0 | 6,1 |
| D / T [m] | 2,30 / 1,55 | 2,11 / 1,42 | 2,33 / 1,35 | n/d | n/d / 1,4 | n/d / 1,9 |
| Motores | 2 × 535 kW | 2 × 412 kW | 2 × 357 kW (CAT C18) | Scania 550 hp (cantidad n/v) | 2 × 478 kW (Volvo D16MH) | 2 × MTU, 1 800 kW total |
| Velocidad [kn] | 27 | 25 | 25 | 25 | 28 máx. / 22 serv. | 30 |
| Personas | 3 + 8 | 2 + 7 | 2 + 8 | 20 | n/d | n/d |
| Casco / material | CVR, GRP, autoadrizante, clase BV HSC | GRP | Aluminio, borda alta | n/v | Aluminio | GRP |
| Combustible | 2 × 1,50 m³ (plano) | n/d | n/d | n/d | 3 000 L; 150 L/h a 22 kn | 5 000 L |
| Fuente | [8], [11] | [9], [11] | [10], [11] | [3] fila 26 | [3] fila 14 | [3] fila 5 |

El Modelo 1 es el más cercano al servicio pedido: transporta 8 prácticos más 3 tripulantes (11 personas), tiene Lw de 17,4 m (supera el mínimo de 16 m de la Ordenanza 4.3.3.4 para el Río de la Plata y navegación marítima) y su dotación de propulsión es de dos motores en una sala de máquinas central con auxiliares y gobierno a popa. Los modelos 2 y 3 aportan soluciones de arreglo (cubierta de popa con escotillas de extracción de motores en el Modelo 3), pero quedan por debajo de la eslora requerida.

## 1.2 Análisis del perfil operacional y adecuación al ámbito local (consigna 1.b)

### 1.2.1 Misión y ciclo de operación de los modelos
Una lancha de prácticos transporta a los prácticos desde el puerto de asiento hasta el buque que ingresa o egresa, los embarca por escala o por la cubierta, y los recoge a la salida. Los prácticos son unos 500 en el país, 350 de ellos en la Hidrovía, y embarcan normalmente desde una lancha [4]. El ciclo de los modelos es: puerto, tránsito a la estación de embarque a alta velocidad, maniobra de acercamiento y puesta de proa al costado del buque a 6–8 kn (20–30 min [EST]), transferencia, regreso. El Modelo 1 resuelve la transferencia con una cubierta de proa libre y sin borda protegida por una defensa perimetral de goma y una cabina elevada con visibilidad a ambas áreas de embarco; el Modelo 3 usa borda alta con defensas laterales.

### 1.2.2 Adecuación al ámbito local: Bahía Blanca y Río de la Plata
**Decisión de la alumna:** puerto de asiento en Bahía Blanca (candidato natural: Puerto Rosales, usado principalmente por lanchas de prácticos [4]; Ingeniero White es la alternativa [EST, a confirmar]) y operación también en el Río de la Plata. El Agregado 2 de la Ordenanza 4-17 [1] exige para ambas zonas una eslora de 21 m y una velocidad mínima de 14 kn, por lo que la eslora total de 21 m cumple sin recurrir al procedimiento de excepción del art. 4.3.3 (que exigiría demostrar con programas de comportamiento en olas una aceleración vertical RMS ≤ 0,275 g y un rolido RMS ≤ 6°). La eslora y la velocidad del Agregado 2 se completan con los requisitos del art. 4.3.3.4 (Lw ≥ 16 m).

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
| Ciclo en Bahía Blanca (estación a 50 MN, ida y vuelta 100 MN) | 6,3 h; ≈ 1 130 L por ciclo (11,3 L/MN medio con maniobras); a 21 kn constante serían 1 121 L | cálculo propio | Tabla 4 |

El estado de mar de la boya del Río de la Plata exterior (Hs ≤ 1,4 m en el 80 % del tiempo, Hs > 3 m en menos del 1 %, máximo 4,89 m) es consistente con el criterio normativo de Hs 4 m (Beaufort 6), que se adopta para el comportamiento marinero. No hay estadística de olas ni de corrientes de Bahía Blanca en las fuentes disponibles; se la declara pendiente (sección 5). El canal principal de Bahía Blanca tiene fondos someros y corrientes de marea, por lo que el calado total reducido (1,15 m con hélices) es una ventaja.

**Perfil de misión por zona.** El perfil se resume en ciclos de misión (Tabla 4). En Bahía Blanca, con la estación de embarque a 50 MN [EST] del puerto de asiento, el ciclo de 100 MN dura 6,3 h y consume ≈ 1 130 L (11,3 L/MN medio, mayor que los 11,2 L/MN a 21 kn constantes porque incluye maniobras y esperas): 71 % del tiempo a 21 kn, 9 % a 10 kn en canal, 8 % en maniobras de embarco y 12 % en esperas y atraque. Con la estación a 20–35 MN [EST] el porcentaje a 21 kn baja a 47–62 %. (La estimación inicial de 75–80 % a 21 kn se corrige a ≈ 70 % por incluir el canal a 10 kn y las esperas.) En el Río de la Plata, el ciclo Buenos Aires–Recalada (130 MN según la ruta de control, Km 239,1)–Buenos Aires es de 260 MN, 15,5 h y 2 845 L (70 % del combustible útil; 2 914 L = 71 % a 21 kn constantes), con el 71 % del tiempo a 21 kn.
TABLA|Ciclos de misión (duración, consumo y porcentaje del tiempo; consumos a 21 kn = valores canónicos; regímenes bajos [EST]: canal 10 kn 80 L/h, maniobra ≈ 5 kn 35 L/h, espera 15 L/h, atraque 8 L/h)
| Ciclo | Distancia | Tiempo | Consumo | % del tiempo: 21 kn / 10 kn (canal) / 5 kn (maniobra) / espera y atraque | Estado |
|---|---|---|---|---|---|
| Bahía Blanca, estación a 50 MN (caso base) | 100 MN | 6,3 h | 1 126 L (28 % del útil) | 71 / 9 / 8 / 12 | distancia [EST] |
| Bahía Blanca, estación a 35 MN | 70 MN | 4,9 h | 790 L | 62 / 12 / 10 / 15 | [EST] |
| Bahía Blanca, estación a 20 MN | 40 MN | 3,5 h | 454 L | 47 / 17 / 14 / 21 | [EST] |
| Río de la Plata, Buenos Aires–Recalada–Buenos Aires | 260 MN | 15,5 h | 2 845 L (70 % del útil) | 71 / 19 / 3 / 6 | 130 MN V; canal 15 MN a 10 kn [EST] |
| Río de la Plata, lanzadera local en Recalada (buques a 10 MN) | 20 MN | 2,0 h | 249 L | 49 / 0 / 26 / 26 | [EST] |
FIG|calculos/agente3/r10_perfil.png|15.5|Perfil operacional: ciclos de misión por zona, distribución del tiempo y consumo (calculos/agente3/c0_r10_perfil.py).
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
Los números de embarques por día y los turnos son estimaciones que dimensionan el reabastecimiento, no el casco. De Bahía Blanca no hay estadística de olas ni de corrientes en las fuentes: se declara como limitación; el calado de 1,15 m con hélices favorece el canal somero.

**Autonomía y traslado entre zonas.** El servicio normal en Bahía Blanca (100 MN por ciclo) permite 2,5 a 3 ciclos con los 300 MN pedidos y unos 3,6 con el combustible útil de 4 083 L. El traslado entre Bahía Blanca y la Recalada no es un tramo único: el círculo máximo de 352 MN cruza tierra y la derrota costera por Quequén y Mar del Plata mide ≈ 398 MN (≈ 420 MN con resguardo) [EST]; a 21 kn son ≈ 20 h y ≈ 4 680 L (115 % del combustible útil; la autonomía total es de 364 MN), de modo que requiere reabastecer en Quequén (152 MN) o Mar del Plata (217 MN). Se declara el traslado **operación especial de baja frecuencia** (hipótesis [EST]: ≤ 1–2 por año, a confirmar con la alumna) y no dimensiona el tanque: la regla de diseño es 300 MN a 21 kn + 20 % de reserva (4 083 L). Si el armador quisiera servicio regular en ambas zonas con una sola lancha, habría que cargar ≈ 4 700 L (+15 %) o fijar una escala. Se mantiene el requisito del armador de 300 MN a 21 kn. Limitaciones declaradas: faltan en `fuentes/` la distancia del SHN a Recalada, las profundidades y la velocidad máxima del canal de Bahía Blanca, la ubicación de la estación de prácticos y las mareas; se solicitaron al Agente 2 y mientras tanto los valores marcados [EST] son hipótesis de trabajo.

**Prácticas locales de embarco.** La escala de práctico del buque se coloca entre el primer tercio y la mitad de su eslora (referencia del Decreto 405/2007 de Uruguay, usable como práctica regional [4]); los propulsores del buque no se mueven hasta que la lancha queda libre. De ahí la necesidad de una proa reforzada con defensa perimetral, cubierta de embarco continua y visibilidad total de la zona de embarco desde la timonera (art. 4.6.1). Existe un antecedente local directo de 21 m: la lancha ZEYA LP de Lanchas del Este (Unidelta, Scania 550 hp, 25 kn, 20 personas, presentada el 3-7-2025) [3], aunque sin datos técnicos completos.

## 1.3 Parámetros operacionales y especificación técnica ampliada (consigna 1.c)

TABLA|Especificación técnica ampliada: requisitos de cátedra/armador y adicionales adoptados del análisis operacional
| Aspecto | Requisito o valor adoptado | Origen |
|---|---|---|
| Dotación y capacidad | 8 prácticos + 3 tripulantes = 11 personas sentadas, 75 kg/persona + 20 kg (prácticos) o 10 kg (tripulantes) de equipaje | Armador; [7] (75 kg); A4-01 |
| Velocidad de servicio | 21 kn con carga completa, mar calmo y 90 % de la potencia máxima continua (4.11) | Armador; [1] |
| Autonomía | 300 MN a 21 kn + 20 % de reserva de combustible; combustible no tomado de la planilla de la alumna | Armador; decisión de la alumna; A3-24 |
| Propulsión | 2 motores diésel (≥ 2 vectores, 4.7.1), 2 reductores, 2 líneas de ejes, 2 hélices de paso fijo (5 palas, Ø 0,85 m tentativo), 2 timones telecomandados (4.10) | Armador; [1] |
| Eslora y zona | LOA = 21,00 m (Agregado 2); Bahía Blanca + Río de la Plata; navegación costera/marítima; Beaufort 6 / Hs 4 m | [1]; decisión de la alumna |
| Material | Aluminio naval (5083-H116/H321 chapa, 6082-T6 perfiles) [EST: aleaciones por práctica de astilleros]; no madera (4.1.2) | A4-02, A3-12 |
| Casco | Monocasco semiplaneante de pantoques duros en V, deadrise 16° espejo, 20° media nave, quilla elevada (rocker) a popa | A3-17 |
| Cubierta | Cubierta de embarco corrida de proa a popa, sin borda (regala 100 mm ≤ 150 mm), pasillos ≥ 700 mm, barandas ≥ 900 mm, tapas enrasadas estancas | [1] 4.4 |
| Acomodación | Cabina cerrada y ventilada con 11 butacas de 450 × 620 mm; altura libre ≥ 1,98 m; ≥ 2 salidas (proa y popa); inodoro y lavabo (viaje redondo > 1 h); puesto de reunión ≥ 0,35 m²/persona | [1] 4.6 |
| Seguridad | Balsa inflable para el 100 % de las personas con zafa hidrostática, chalecos SOLAS 100 %, 4 aros, dispositivo de recuperación de hombre al agua | [1] Agregado 3 |
| Pintura y señales | Casco amarillo RAL 1003; superestructura blanca RAL 9010; cubierta de señales naranja RAL 2005; letra “P” en amuras; “PRACTICAJE” en cabina | [1] 4.2 |
| Condiciones de carga | (1) salida a plena carga (consumibles 100 %), (2) llegada (10 % consumibles), (3) media carga (50 %) para el francobordo, (4) rosca | A3-03 |
| Clasificación | Ordenanza 4-17 y OM 3/79 (aplicabilidad a confirmar); referencia BV/ABS HSC (como el Modelo 1) | [1]; [8] |

## 1.4 Aspectos de los modelos adoptados y motivos (consigna 1.d)

TABLA|Aspectos adoptados y descartados
| Aspecto | Modelo | Motivo |
|---|---|---|
| Dotación 3 + 8 personas y relaciones principales (B/LOA ≈ 0,29, Lw/LOA = 0,93) | M1 | Misma dotación que el armador; Lw > 16 m; coincide con las regresiones de la sección 2 |
| Caseta única con timonera a proa y butacas en dos filas, cubierta de proa libre | M1, M2 | Visibilidad de la zona de embarco (4.6.1) y cubierta de embarco continua (4.4) |
| Dos motores en sala central, líneas de ejes dobles, auxiliares y gobierno a popa | M1, M2 | Dos vectores de propulsión (4.7.1); dos timones (4.10); accesibilidad |
| Defensa perimetral de goma (cintón) y cubierta sin borda | M1 | 4.4: cubierta de embarco sin borda |
| Tanques de aguas negras y grises bajo piso, un inodoro | M1 | 4.6.3 |
| Hélices de paso fijo en ejes inclinados | M1, M2 | Requisito del armador |
| Casco duro de pantoque con deadrise variable | M1, M2 | Régimen semiplaneante a 21 kn |
| Cubierta de popa libre con escotillas enrasadas para extracción de motores | M3 | Mantenimiento de motores |
| No se adopta: LOA ≤ 16 m | M2, M3 | Lw < 16 m (4.3.3.4); 7 personas en M2; borda alta en M3 (contradice 4.4) |
| No se adopta: waterjets | Damen 1605/1905 | Requisito de hélice de paso fijo; excluidos de la muestra |
| Se modifica: LOA 21 m (en lugar de 18,5 m) | M1 escalado | Agregado 2 para Bahía Blanca y Río de la Plata |

Las modificaciones respecto del Modelo 1 son: eslora de 21 m (+13 %); potencia por motor similar a la del Modelo 1 (2 × 519 kW contra 2 × 535 kW) pese a un desplazamiento mayor y a un margen de servicio explícito del 15 %, porque el Modelo 1 navega a 27 kn con un casco más liviano y esbelto y este proyecto exige 21 kn; cabina desplazada hacia proa de la sala de máquinas para liberar una cubierta de embarco de popa de 39,4 m²; y aluminio en lugar de GRP (el aluminio domina en 16–22 m en la muestra y da menor peso en rosca que el acero, ver 2.6).

# 2. Características principales

## 2.1 Método
Siguiendo la consigna se aplica el método combinado: (a) regresiones de la muestra de buques similares, (b) modelo publicado de potencia y régimen (Savitsky [5], criterio de régimen de Radojčić et al. [5], Mercier–Savitsky [7] como cota) y (c) un cierre ascendente por pesos por grupos (rosca más porte bruto) que fija el desplazamiento, en lugar de usar el valor de regresión. Las dimensiones finales son las de la Opción B (LOA 21 m) ratificadas por los Agentes 3 y 4.

### 2.1.1 Condición de diseño y valores canónicos
Se adopta como **condición de diseño la plena carga**: 11 personas, consumibles al 100 % y residuos (aguas negras, grises, aceite sucio y sentinas) al 100 %. Es la “condición de máxima carga” de la Ordenanza 4.3.1.1 y la que se usa para las verificaciones normativas, para el método de Savitsky y para la potencia. La condición de **salida** (consumibles al 100 % y residuos en cero) se usa para GMt, trimado y planos de arreglo. El casco a T = 0,980 m (Anexo B) es solo una hidrostática de referencia, no una condición de carga. Cada valor del informe proviene de la Tabla siguiente.
TABLA|Valores canónicos C0 (tabla única; calculos/agente4/revision_c0/salida/canon_c0.txt)
| ID | Variable | Valor | Condición / definición |
|---|---|---|---|
| C0-01 | Δ de diseño | 35,23 t (∇ = 34,37 m³, ρ = 1,025) | plena carga, residuos 100 %: “máxima carga” de 4.3.1.1 |
| C0-02 | Porte bruto de diseño DW | 5,60 t (5,595) = Δ − rosca | mismo estado; incluye 0,42 t de residuos |
| C0-03 | Rosca | 29,64 t (LCG 8,566 m = 0,439 Lw; KG 1,831 m) | suma de grupos con margen del 15 % |
| C0-04 | Calado de diseño T | 0,978 m en Lw/2 (Tpp 1,018 / Tpr 0,938; asiento 0,235° = 8 cm por popa) | plena carga en equilibrio; 0,98 m es solo el calado de referencia de las hidrostáticas |
| C0-05 | Condición de salida | Δ 34,81 t; DW 5,17 t; T 0,972 m; LCG 8,171 m (0,419 Lw); KG 1,853 m; LCG−LCB −0,22 m (−1,13 % Lw) | consumibles 100 %, residuos 0 %: GMt, trimado y planos |
| C0-06 | Llegada | Δ 31,74 t; T 0,946 m; LCG 8,615 m; KG 1,878 m; +1,05 % Lw | consumibles 10 %, residuos 100 % |
| C0-07 | Potencia a 21 kn | R 41,3 kN; PE 446 kW; PB calma 809 kW; **PB,serv 930 kW** (+15 %); MCR req. 1 034 kW; instalada 2 × 519 = 1 038 kW | Δ 35,23 t, Savitsky acotado, ηG 0,97 |
| C0-08 | Consumo a 21 kn | **235 L/h = 11,2 L/MN** (200 kg/h) | 930 kW × 0,215 kg/kWh ÷ 0,85 kg/L; ÷ 21 kn |
| C0-09 | Autonomía a 21 kn | **364 MN** totales; **304 MN** con reserva del 20 % | 4 083 L útiles ÷ 11,21 L/MN; ÷ 1,2 |
| C0-10 | Misión de 300 MN | 3 362 L (14,29 h); con +20 % = 4 034 L ≤ 4 083 L (margen 49 L); reserva real 721 L = 21,5 % | cumple la consigna |
| C0-11 | Hidrostática de referencia (T = 0,980 m, sin asiento) | Δ 34,88 t (∇ 34,03 m³); LCB 8,385 m; KB 0,691 m; BMt 4,002 m; KMt 4,693 m | casco a calado de referencia (Anexo B) |
| C0-12 | KMt de diseño | 4,834 m (salida y plena carga, con asiento de equilibrio); 4,517 m (llegada) | KMt de la flotación real con asiento |
| C0-13 | GMt de diseño (sólido) | 2,98 m salida (= 4,834 − 1,853); 3,00 m plena carga; 2,64 m llegada | KMt con asiento − KG de la condición |
| C0-14 | GMt, cota inferior (sin asiento) | 2,84 m (= 4,693 − 1,853) | cota conservadora, se informa junto al anterior |
| C0-15 | KG por suma de pesos | 1,853 m salida (KG/D 0,756) | ver 2.11 |
Otros valores que aparecen en el informe y qué son: 34,88 t (DW 5,25 t) es el cierre ascendente de A4-08, previo al arreglo de tanques (combustible 3,471 → 3,525 t, aceite 0,187 → 0,107 t, agua 0,148 → 0,200 t, residuos 0,100 → 0,424 t), y coincide con la carena a T = 0,980 m (34,884 t); se cita solo como historia del cierre y en el Anexo B. 34,90 t es un error de interpolación lineal del Anexo B y no se usa. 919 kW, 232 L/h, 11,1 L/MN y 369 MN son la corrida A3 con Δ de salida (34,81 t); 934 kW, 238 L/h y 11,3 L/MN son el cierre previo con el que se dimensionó el tanque (2.9).

## 2.2 Regresiones de la muestra
Muestra: 34 lanchas de la planilla de la alumna y 12 filas adicionales de fichas de fabricante [3], con 14 m ≤ LOA ≤ 23,5 m. Se excluyeron Kitset (12 m, waterjet), Rubani 1, Pilot 19 m y HD 200 F (acero, desplazamiento), NASAI P14 (T y D incoherentes), Safehaven 42 (13,2 m), BWB Pilot 160 (hielo, 58 t), calados nulos o incoherentes, T < 0,9 m (waterjets) en la regresión de T, y BWB 180 (un motor) en la de potencia. **Los datos de combustible y autonomía de la planilla de la alumna no se usan** (decisión de la alumna): las regresiones de combustible usan solo fichas de fabricante.

TABLA|Regresiones (LOA en m) evaluadas en LOA = 21 m y valor adoptado. Fuente: calculos/agente3/c0_regresiones.json
| Relación | Ecuación | R² | n | σ | Valor en 21 m | Valor adoptado |
|---|---|---|---|---|---|---|
| B–LOA | B = 0,2425·LOA + 1,021 | 0,54 | 45 | 0,50 m | 6,11 m | 6,00 m |
| T–LOA | T = 0,0501·LOA + 0,523 | 0,26 | 33 | 0,21 m | 1,57 m | 1,15 m con hélices (casco 0,978 m; ver 2.11.1) |
| D–LOA | D = 0,0589·LOA + 1,203 | 0,28 | 12 | 0,20 m | 2,44 m | 2,45 m |
| Lw–LOA | Lw = 1,1095·LOA − 3,488 | 0,93 | 12 | 0,72 m | 19,81 m | 19,50 m |
| Δ–LOA | Δ = 0,0734·LOA^{2,061} | 0,72 | 13 | 4,6 t | 38,96 t | 35,23 t (plena carga, cierre por pesos) |
| P–LOA (instalada) | P = 89,94·LOA − 558,2 | 0,45 | 37 | 242 kW | 1 331 kW | 1 038 kW |
| Combustible–LOA (fichas) | C = 290,1·LOA − 2 375 | 0,36 | 16 | 976 L | 3 717 L | 4 362 L geom. (cálculo A4) |
| Autonomía–combustible (fichas) | Aut = 0,0808·C + 60,6 | 0,63 | 7 | 99 MN | 4 298 L → ≈ 408 MN a vmax | no se usa para dimensionar |
| Relaciones medias | B/LOA = 0,300 ± 0,026 (n = 45); Lw/LOA = 0,906 ± 0,047 (n = 12) | | | | B/LOA = 0,286; Lw/LOA = 0,929 | |

FIG2|calculos/agente3/reg_LOA_B.png|calculos/agente3/reg_LOA_Lw.png|Regresiones B–LOA (izquierda) y Lw–LOA (derecha).

FIG2|calculos/agente3/reg_LOA_T.png|calculos/agente3/reg_LOA_D.png|Regresiones T–LOA (izquierda) y D–LOA (derecha).

FIG2|calculos/agente3/reg_LOA_disp.png|calculos/agente3/reg_LOA_P.png|Regresiones Δ–LOA (izquierda) y potencia instalada–LOA (derecha).

FIG2|calculos/agente3/reg_LOA_comb.png|calculos/agente3/reg_comb_autonomia.png|Combustible–LOA y autonomía–combustible (fichas de fabricante, sin datos de la planilla de la alumna).

Lectura: la muestra confirma B/LOA ≈ 0,30 y Lw/LOA ≈ 0,91–0,93. El desplazamiento y el calado tienen alta dispersión por mezclar plena carga y rosca y calados con o sin hélices; por eso el desplazamiento no se toma de la regresión sino del cierre ascendente (la regresión da 38,96 t, un 11 % por encima del Δ de diseño (35,23 t); el cierre del Agente 4 es por grupos y calibrado con las lanchas de aluminio). El número de personas no correlaciona con la eslora (R² = 0,14): lo fija el servicio (8 + 3). El consumo medio de las fichas es 10,5 L/MN (rango 7,5–16,7), unos 3 150 L por 300 MN, consistente con el cálculo de 2.9.

## 2.3 Régimen de navegación a 21 kn
Con Lw = 19,50 m, ∇ = 34,37 m³ (plena carga), V = 21 kn = 10,80 m/s y b = 5,15 m (manga de pantoque media entre 0 y 0,6 Lw), se calculan los números adimensionales:
EQ|1|Fn = V / √(g·Lw) = 10,80 / √(9,81 × 19,50) = **0,78**
EQ|2|Fn_{∇} = V / √(g·∇^{1/3}) = 10,80 / √(9,81 × 3,251) = **1,91**
EQ|3|C_{v} = V / √(g·b) = 10,80 / √(9,81 × 5,15) = **1,52**
EQ|4|v / √Lw = 21 / √19,50 = **4,76** kn/m^{1/2}
El criterio de régimen de Radojčić et al. [5] (semiplaneo si Fn > 0,65 y Fn∇ < 3,0) clasifica al casco como **semiplaneante** a 21 kn. Savitsky [5] es válido para Cv ≥ 1 (V ≥ 14,2 kn): 21 kn cae en el rango, pero Fn∇ ≈ 1,9 (1,92 con el volumen de referencia de 34,03 m³) es el borde inferior del método; por eso se contrasta con un segundo método (2.8). El control 4.3.3.1 de la Ordenanza (v/√Lw > 4) da 4,76 (se verifica a modo de control; ver 2.4).

## 2.4 Dimensiones principales y verificaciones de la Ordenanza

TABLA|Dimensiones principales (valores finales C0 ratificados por A4; calculos/agente3/salida_c04/valores_finales_C0.md)
| Variable | Valor | Observación | Origen |
|---|---|---|---|
| Eslora total LOA | 21,00 m | de x = −0,11 m a x = 20,89 m | A3-11, A3-16 |
| Eslora en flotación Lw = Lpp | 19,50 m | Ppp = espejo en flotación (x = 0); Ppr = roda en flotación (x = 19,50 m) | A3-16 |
| Eslora de reglas | 19,58 m | 0,96 × L85 (flotación al 85 % de D) | A3-16 |
| Manga de trazado B / BOA | 6,00 m / 6,55 m | cintón de 0,275 m por banda | A3-11 |
| Manga de pantoque máx. b / en flotación bwl | 5,45 m / 5,289 m | b medio de pantoque 0–0,6 Lw: 5,15 m | A3-19, A4-13 |
| Puntal D | 2,45 m | cubierta 2,55 m en el espejo y 3,05 m en Ppr; regala 100 mm | A3-17 |
| Calado de diseño T (mar 1,025) | 0,978 m (plena carga, en Lw/2) | asiento 8 cm por popa (Tpp 1,018 / Tpr 0,938 m); calado de referencia de las hidrostáticas 0,980 m (agua dulce: 0,991 m) | A3-19, A4-20 |
| Calado total con hélices | 1,15 m | hélice Ø 0,85 m, luz casco–pala 0,12 m | A3-30 |
| Deadrise β | 16° espejo / 19,1° en el CG / 20° media nave / 43° Ppr | quilla elevada (rocker) 0,34 m en el espejo | A3-17, A3-30 |
| Desplazamiento de diseño Δ | 35,23 t (∇ = 34,37 m³) | plena carga con residuos (condición de máxima carga, 4.3.1.1); salida 34,81 t; hidrostática de referencia a T = 0,980 m: 34,88 t | A4-14, A4-20 |

Las dimensiones salen de la regresión (B = 6,11 m contra 6,00 m adoptado; D = 2,44 m contra 2,45 m) y del Modelo 1 escalado; el calado y el desplazamiento resultan del cierre por pesos y de la forma del casco (sección 3), no se imponen. Verificaciones de la Ordenanza [1], con el Δ de diseño (la Ordenanza define Lw y ∇ “en máxima carga”):
EQ|5|Lw / ∇^{1/3} = 19,50 / 34,37^{1/3} = 19,50 / 3,251 = **6,00** > 4,2   (art. 4.3.1.1; con 34,03 m³ da 6,02)
EQ|6|fb_{mín} = 75·Lw + 230 = 75 × 19,5 + 230 = **1 692 mm**   (art. 4.3.1.2, navegación costera: Río de la Plata)
EQ|7|Δ = ρ·∇ = 1,025 × 34,37 = **35,23 t**   (con ∇ = 34,03 m³ de la hidrostática de referencia: 34,88 t)
TABLA|Verificaciones de la Ordenanza 4-17 sobre las dimensiones principales (ordenadas por artículo)
| Artículo | Requisito | Valor de diseño | Resultado |
|---|---|---|---|
| 4.3.1.1 | Lw/∇^{1/3} > 4,2 (máxima carga) | 6,00 (∇ = 34,37 m³) | cumple |
| 4.3.1.2 | fb en Ppr a media carga ≥ 1 692 mm | 2 092 mm (cubierta 3,05 m, T media carga 0,958 m) | cumple (+24 %) |
| 4.3.1.3 | 3 < Lw/b < 5 | 3,69 (bwl 5,289 m); 3,58 (b 5,45 m) | cumple |
| 4.3.3.1 | v/√Lw > 4 (control; el procedimiento de excepción 4.3.3 no se aplica porque el proyecto cumple el Agregado 2) | 4,76 | cumple a modo de control |
| 4.3.3.4 | Lw ≥ 16 m | 19,50 m | cumple |
| 4.4.4 | Cubierta continua, sin borda (≤ 150 mm) | regala 100 mm | cumple |
| 4.11 | 21 kn al 90 % de MCR, carga completa, mar calmo | 23,1 kn | cumple |
| Agregado 2 | LOA ≥ 21 m y v ≥ 14 kn (Bahía Blanca, Río de la Plata) | 21,00 m; 21 kn | cumple |
Lw/∇^{1/3} tiene un margen amplio (el criterio está pensado para cascos más pesados); condicionan Lw/b ≥ 3 (b no debe superar 6,5 m) y v/√Lw. El francobordo se mide desde la flotación (T de media carga 0,958 m) hasta la cubierta en la perpendicular de proa (3,05 m); el mínimo exigido de 2,65 m de altura de cubierta sobre la línea base se supera con holgura gracias al arrufo (cubierta en la roda 3,40 m), lo que mejora el secado de la cubierta de proa y la visibilidad de embarco. La eslora de reglas (19,58 m) es 0,4 % mayor que Lw.

## 2.5 Coeficientes de fineza y posición del centro de carena
EQ|8|C_{B} = ∇ / (Lw·b_{wl}·T) = 34,03 / (19,50 × 5,289 × 0,98) = **0,337**
EQ|9|C_{P} = ∇ / (A_{m}·Lw) = 34,03 / (2,46 × 19,50) = **0,71**   (C_{M} = A_{m}/(b·T) = 0,474)
Valores resultantes de la forma del casco (no impuestos), a T = 0,98 m: CB = 0,337, CP = 0,711, CM = 0,474, CWP = 0,752 (Lw y bwl; superficie mojada estática 84,1 m², Am = 2,46 m², Awp = 77,6 m², sin espejo).
Antes de definir la forma se adoptaron objetivos de fineza para un semiplaneante de pantoque duro y popa de espejo (CB 0,36; CP 0,68; CM 0,53; CWP 0,78; LCB 0,42 Lw). La forma resultante da CB 0,337; CP 0,711; CM 0,474; CWP 0,752 y LCB 0,430 Lw, todos dentro de los rangos típicos [EST: bibliografía sin acceso abierto, Larsson–Eliasson, Compton, Savitsky/Blount]; verificados contra fuente: Lw/b = 3,69 (3–5, Ord. 4.3.1.3), Lw/∇^{1/3} = 6,02 con el casco de referencia (> 4,2, Ord. 4.3.1.1; 6,00 en plena carga), b/T = 5,4 (1,72–10,21, serie Sklad) y régimen de semiplaneo (Fn_L = 0,78 > 0,65; Fn_∇ = 1,92 < 3,0 con el volumen de referencia, Radojčić et al. [5]).
TABLA|Coeficientes y relaciones: objetivo inicial, resultado de la forma y rango de referencia (calculos/agente3/r08_coeficientes.csv)
| Coeficiente | Objetivo inicial (A3-08) | Resultado de la forma | Rango de referencia | Fuente / estado |
|---|---|---|---|---|
| CB (∇/Lw·b·T) | 0,36 | 0,337 | 0,30–0,45 | [EST] semiplaneantes de pantoque duro |
| CP | 0,68 | 0,711 | 0,62–0,75 | [EST] Larsson–Eliasson/Compton (no verificados) |
| CM | 0,53 | 0,474 | 0,45–0,65 | [EST]; cota geométrica por la sección en V |
| CWP | 0,78 | 0,752 | 0,75–0,85 | [EST] popa de espejo ancha |
| LCB (desde el espejo) | 0,42 Lw | 0,430 Lw (8,385 m; −7,0 % Lw respecto de la sección media) | 0,38–0,46 Lw | [EST] Savitsky/Blount: LCG ≈ 0,40–0,45 L |
| Lw/b | – | 3,69 | 3–5 | V: Ord. 4.3.1.3 |
| b/T | – | 5,40 | 1,72–10,21 | V: serie Sklad (Varda 2012) [7] |
| Lw/∇^{1/3} | – | 6,02 (6,00 en plena carga) | > 4,2 | V: Ord. 4.3.1.1 |
| KB/T | – | 0,705 | – | calculado |
| Régimen | – | Fn_L 0,78; Fn_∇ 1,92 | Fn_L > 0,65 y Fn_∇ < 3,0 = semiplaneo | V: Radojčić et al. [5] |
FIG|calculos/agente3/r08_coeficientes.png|15.5|Coeficientes de fineza y LCB: objetivo, resultado y rangos de referencia; efecto del LCG sobre la resistencia de Savitsky (calculos/agente3/c0_r08_coeficientes.py).
El CM de 0,474 no es un resultado libre: está acotado por la sección en V. Con astilla β y semimanga de pantoque b/2, la altura del pantoque sobre la quilla es (b/2)·tanβ = 0,96 m (β = 20°) ≈ T = 0,98 m: el pantoque queda justo en la flotación y la sección es casi un triángulo (CM = 0,50); la sección maestra real (20°, abanico 21°) da 0,474. Un CM de 0,57–0,89 (rango Sklad, pantoque redondo) no es alcanzable con casco de pantoque duro, deadrise 20° y b/T = 5,4. Por eso el CM quedó bajo el supuesto inicial (0,53) y, a CB casi igual, CP subió de 0,68 a 0,711 (CP = CB/CM). A Fn_L = 0,78 un CP alto significa extremos llenos y popa de espejo ancha, habitual en semiplaneo [EST]; CWP 0,752 reduce el área de flotación (TPC 0,795 t/cm) pero el BMt alto (4,0 m) se debe a la manga (b/T = 5,4).
El LCB a 0,430 Lw (7 % a popa de la sección media) es coherente con la práctica de LCG de 0,40–0,45 L en semiplaneo (primera razón, hidrodinámica): con Savitsky (Δ 35,23 t, 21 kn, KG 1,853 m) la resistencia baja ≈ 1 kN por cada 1 % Lw que el LCG avanza entre 0,36 y 0,44 (46,3 kN a 0,36 Lw; 38,5 kN a 0,42 Lw; 37,0 kN a 0,44 Lw) y el trimado de planeo cae de 4,9° a 2,8°, hasta el límite de validez Lk = Lw (Lk/Lw = 1,17 a 0,42 Lw); por eso se acota Lk = Lw y se mantiene R = 41,3 kN, criterio conservador. La segunda razón, secundaria, es el trimado estático: LCG − LCB = 1 % Lw = 0,195 m da un asiento de 7,2 cm (MTC 0,951 t·m/cm); el LCB se movió de 0,415 a 0,430 Lw para que el LCG (0,419–0,420 Lw, fijado por el arreglo de pesos) quede a −1,0…−1,1 % Lw. El rango de LCB es [EST] hasta contar con la fuente (Larsson–Eliasson, [5], no verificada).

## 2.6 Pesos del buque en rosca
El peso en rosca se estima por grupos con coeficientes tipo Watson/Parsons [5] calibrados con la muestra (ajuste propio; no hay regresión publicada para 15–22 m en aluminio). Para el casco de aluminio:
EQ|10|W_{casco} = K·Lw·B·D = 0,050 t/m³ × 19,50 × 6,00 × 2,45 m³ = **14,33 t**
Se adopta aluminio naval. Acero: rosca 32,5 t (+9,7 t, +43 % respecto de la rosca de aluminio de la Opción A, 22,8 t, y no respecto de la rosca final de 29,64 t), Δ 37,9 t y MCR 1 078 kW en el caso con la Opción A (A4-02); solo el MED-P16 de la muestra es de acero. Los márgenes acordados entre A3 y A4 son: margen de diseño de peso del 15 % sobre la suma de grupos (σ de predicción de rosca en aluminio ≈ 10,3 % [7]) y peso de motores de 2,4 kg/kW (Scania DI13: 1 295 kg a ~540 kW [6]).
TABLA|Peso en rosca por grupos, condición de salida (centros finales de A3/A4; x desde el espejo, z desde la línea base). Fuente: calculos/agente4/tanques/salida/tabla_pesos_centros_c04.csv
| Grupo | Peso [t] | LCG [m] | VCG [m] |
|---|---|---|---|
| Casco (aluminio, K = 0,050) | 14,333 | 8,97 | 1,35 |
| Superestructura | 2,935 | 10,25 | 4,05 |
| Motores y reductores (2,4 kg/kW) | 2,958 | 7,25 | 1,23 |
| Ejes, hélices y timones | 0,874 | 3,00 | 0,40 |
| Sistemas eléctricos (4 baterías, 4.9.1) | 0,710 | 3,80 | 1,20 |
| Tuberías y fluidos de motor | 0,462 | 7,00 | 0,90 |
| Gobierno y contra incendio | 0,500 | 1,60 | 1,20 |
| Ventilación y HVAC | 0,350 | 8,50 | 3,40 |
| Habilitación y butacas | 1,851 | 9,70 | 3,55 |
| Navegación y comunicaciones | 0,150 | 9,50 | 6,00 |
| Cubierta, fondeo y defensas | 0,650 | 12,50 | 2,70 |
| Margen de diseño (15 %) | 3,866 | 8,78 | 1,75 |
| **Peso en rosca** | **29,639** | **8,57 (0,439 Lw)** | **1,83** |
Control: rosca/(LOA·B) = 0,235 t/m², entre el Naiad 17,3 m de aluminio (0,217) y las lanchas de GRP (0,27–0,29). Sensibilidad: con una rosca 10 % mayor, adicional al margen del 15 % ya incluido (rosca de 32,6 t), el cierre da Δ = 38,7 t y MCR = 1 159 kW (A4-08; incluye el efecto de iteración: más peso en motores y en combustible), lo que exigiría 2 × 580–600 kW; es el riesgo principal de la estimación de pesos y se retoma en la sección 5.

## 2.7 Porte bruto en la condición de diseño
TABLA|Porte bruto en la condición de salida (consumibles 100 %, residuos 0). Fuente: A4-01, A4-04, A4-14
| Ítem | Masa [t] | Cálculo |
|---|---|---|
| Combustible (4 146 L netos = 4 362 L geométricos × 0,98 × 0,97 de factor estructural) | 3,525 | 4 146 L × 0,85 t/m³ [EST]; útiles 4 083 L = 300 MN a 21 kn + 20 % de reserva |
| Personas y equipaje (11) | 1,015 | 8 × (75 + 20) + 3 × (75 + 10) kg |
| Equipos de seguridad removibles | 0,275 | balsa de 12 personas, 12 chalecos, 4 aros, pirotecnia (masas de catálogo [EST]) |
| Agua dulce | 0,200 | 200 L útiles: 150 L para 24 h (10 L/persona/día × 11 personas × 1,35 de margen = 149 L, requisito de A4-14) redondeados a 200 L |
| Aceite lubricante limpio | 0,107 | 120 L netos |
| Víveres | 0,050 | 3 kg/persona/día [EST] |
| Aguas negras, grises, aceite sucio, sentinas (en salida: 0) | 0 (0,424 t en plena carga) | tanques vacíos al salir |
| **Porte bruto (salida)** | **5,17** | plena carga con residuos al 100 % (+0,424 t): **5,60 t** (condición de diseño) |
EQ|11|Δ = W_{rosca} + DW = 29,64 + 5,60 = **35,23 t** (plena carga, condición de diseño)   ;   29,64 + 5,17 = 34,81 t (salida)
El cierre ascendente previo de A4-08 (29,64 + 5,25 = 34,88 t) usaba el criterio anterior de aceite, agua y residuos, y se conserva solo como historia del cierre (2.1.1).

## 2.8 Potencia propulsiva por dos métodos
### 2.8.1 Método 1: Savitsky (1964) con el casco real
Se resuelve el equilibrio de fuerzas y momentos del casco prismático planeante [5], con el **Δ de diseño de 35,23 t** (plena carga), KG = 1,838 m, LCG = 8,18 m, b = 5,15 m (manga de pantoque media real), β = 19,14° en el CG, eje inclinado ε = 9,9° (8,5° más 1,4° de quilla elevada), apéndices +12 % y resistencia del aire con Cd = 0,8. Con τ en grados y V en m/s:
EQ|12|C_{L0} = τ^{1,1} · (0,012·λ^{1/2} + 0,0055·λ^{5/2} / C_{v}^{2}) = 4,04^{1,1} × (0,012 × 3,005^{1/2} + 0,0055 × 3,005^{5/2} / 1,520^{2}) = **0,270**
EQ|13|C_{Lβ} = C_{L0} − 0,0065·β·C_{L0}^{0,6} = 0,270 − 0,0065 × 19,14 × 0,270^{0,6} = **0,213** = N / (½·ρ·V²·b²)
Con ρ = 1 025 kg/m³ y V = 10,80 m/s, N = 0,213 × ½ × 1 025 × 10,80² × 5,15² = 338,4 kN (igual a Δ·g·cosτ − T·sinε). Las incógnitas τ, λ y el empuje T resultan del equilibrio de fuerzas y momentos: τ = 4,04°, λ = 3,005 (relación mojada media/manga), eslora mojada de quilla Lk = λ·b + b·tanβ/(2π·tanτ) = 15,48 + 4,02 = 19,50 m. En el equilibrio libre da Lk/Lw = 1,17 > 1 (no físico), por lo que se adopta la resistencia **acotada con Lk = Lw** (resultado conservador; sin acotar daría 37,7 kN). Se corrigió el factor V1 de Savitsky con la forma completa de [7] (aumenta R un 2,7 %): V1 = 10,68 m/s.
EQ|14|D_{f} = ½·ρ·V_{1}²·S·(C_{f} + ΔC_{A}) = ½ × 1 025 × 10,68² × 84,4 × (0,00199 + 0,0004) = **11,78 kN**   (S = λ·b²/cosβ = 84,4 m²; C_{f} ITTC-57 con Re = 1,4·10^{8}; ΔC_{A} = 0,0004)
EQ|15|R_{casco} = N·sinτ + D_{f}·cosτ = 338,4 × sin 4,04° + 11,78 × cos 4,04° = 23,85 + 11,75 = **35,61 kN**
EQ|16|R = R_{casco} + R_{apend} + R_{aire} = 35,61 + 0,12 × 35,61 + 1,41 = 35,61 + 4,27 + 1,41 = **41,3 kN**   (R/Δ = 0,120)
Esta resistencia es la de Δ = 35,23 t; la corrida de A3 con el Δ de salida (34,81 t) da 40,8 kN (distinta condición, ambas correctas). La sensibilidad a la geometría real del casco es de −1,1 % a +0,3 % en MCR (A4-13: b 5,05–5,45 m, β 18,4–20°); banda de −2,5 % a +1,7 %.
EQ|17|P_{E} = R·V = 41,3 kN × 10,80 m/s = **446 kW**
EQ|18|P_{B} = P_{E} / (η_{D}·η_{S}·η_{G}) = 446 / (0,58 × 0,98 × 0,97) = **809 kW** (calma); con margen de servicio de 15 %: P_{B,serv} = 809 × 1,15 = **930 kW**
EQ|19|MCR = P_{B,serv} / 0,90 = 930 / 0,90 ≈ **1 034 kW** → 2 × 519 = 1 038 kW instalados
Rendimientos: η_{o} = 0,58 (η_{H} = η_{R} = 1,00; Z = 5, Ae/A0 ≈ 0,6, carga alta, 21 kn; 0,62 queda como objetivo de la hélice en C2), η_{S} = 0,98, η_{G} = 0,97, η total = 0,552. El margen de servicio del 15 % cubre mar (resistencia añadida 15–25 % con Hs ≤ 4 m, no verificada en `fuentes/`), ensuciamiento y envejecimiento; no entra en el chequeo 4.11 (calma, casco limpio). **Verificación 4.11:** con MCR = 1 038 kW, al 90 % la lancha alcanza **23,1 kn ≥ 21 kn**; 21 kn se obtiene con el 78 % de MCR, y también al 90 % de MCR con margen de servicio del 15 %.
FIG|calculos/agente4/salida/curva_R_PE_V_opcionB.png|14|Curva de resistencia y potencia efectiva contra velocidad (Savitsky válido para Cv ≥ 1, Mercier–Savitsky solo como cota). Fuente: A4-09.

### 2.8.2 Método 2: contraste con regresión de potencia instalada y con Mercier–Savitsky
EQ|20|P_{inst} = 16,9 · (Δ·V)^{0,630} = 16,9 × (35,2 × 21)^{0,630} ≈ **1 085 kW**   (n = 42, σ_{ln} = 0,25; banda ±1σ: 840–1 390 kW)
La regresión de potencia de la muestra (F01 y planilla de la alumna; `calculos/agente4/muestra.py`) da ≈ 1 085 kW para Δ = 35,2 t y 21 kn, consistente con los 1 038 kW de MCR (−4 %); la regresión P–LOA (1 331 kW, σ = 242 kW) es más alta porque la muestra instala potencia para 24–30 kn. El coeficiente Admiralty Δ^{2/3}·V³/P_{B} del diseño es 122, contra ≈ 188 del Hart ORC 181 a 27 kn (más eficiente a mayor velocidad). El BWB Pilot 20 WP (20,3 m, 2 × 478 kW = 956 kW, 22 kn de servicio, 150 L/h a 22 kn [3]) navega con ~600 kW al eje; con 956 kW el modelo de este proyecto da 21,8 kn al 90 %, es decir, el método de diseño es conservador respecto de la lancha comparable (que es más liviana).
Mercier–Savitsky [7] (Varda et al., 2012) se implementó como cota alta: R = 64,8 kN (PE 700 kW) a 21 kn con semiángulo de entrada de 10° [EST], banda 58–75 kN (+40 a +81 % sobre Savitsky). Se lo descarta como método de diseño por las siguientes razones: la reconstrucción de sus términos a partir de la fuente es incierta, fue calibrado con la serie Sklad (error propio de −28 % en un casco) y pediría 1 270 kW de freno a 21 kn, inverosímil frente a la lancha comparable. **No se baja el motor y la incertidumbre de la resistencia es ±20–30 %**; se recomienda ensayo de remolque o CFD en C2 antes de comprometer motor.
**Motores (preliminar, ratings a confirmar con el fabricante [6]):** 2 × ≈ 520 kW de la clase Scania DI13 (331–772 kW según rating) o Volvo Penta D16MH (551 kW), con reductor angular (down-angle) clase ZF 665 [familia no verificada]; ejes a 8,5° (directo 11,1°), hélices de cinco palas Ø 0,85 m (tentativo, C2). Dos motores y dos líneas de ejes cumplen 4.7.1; 2 baterías por motor y un alternador por motor cumplen 4.9; dos timones telecomandados con dos circuitos hidráulicos independientes cumplen 4.10 (el diámetro táctico ≤ 3 L se calcula en C2).

## 2.9 Combustible y autonomía
EQ|21|Q = P_{B,serv} · sfoc / ρ_{comb} = 930 kW × 0,215 kg/kWh / 0,85 kg/L = **235 L/h**   (200 kg/h);   q = 235,3 / 21 kn = **11,2 L/MN**
EQ|22|Aut = V_{útil} / q = 4 083 L / 11,21 L/MN = **364 MN** a 21 kn (304 MN con 20 % de reserva)
Tiempo de 300 MN a 21 kn: 14,29 h; 3 362 L; con +20 % de reserva, 4 034 L ≤ 4 083 L (margen 49 L; la reserva real es de 721 L = 21,5 % del consumo de la misión). El sfoc de 0,215 kg/kWh proviene de las fichas de motores (192–225 g/kWh a plena carga [6]), no de la planilla de la alumna. **Nota sobre las corridas:** los 4 083 L útiles se dimensionaron en A4-11 con 934 kW, 238 L/h y 11,3 L/MN (300 MN × 11,34 L/MN × 1,2 = 4 083 L), el cierre previo con Δ = 34,88 t; la cadena final con Δ = 35,23 t da 930 kW y 11,2 L/MN, de modo que el tanque cumple con 1,2 % de conservadurismo. La corrida de A3 con el Δ de salida (919 kW, 232 L/h, 11,1 L/MN, 369 MN) es una condición distinta y no se adopta. Tanques: volumen geométrico 4 362 L, neto al 98 % × 0,97 de factor estructural 4 146 L, útil 4 083 L (dos tanques integrales de aluminio 5083 simétricos). Contraste: la regresión de fichas da 3 717 L a 21 m; el volumen geométrico de diseño (4 362 L) es +17 % y el útil (4 083 L) +10 %, dentro de 1σ; el BWB 20 WP consume 6,8 L/MN a 22 kn. Se cubre el viaje redondo Buenos Aires–Recalada de 260 MN con 2 914 L, el 71 % del combustible útil.

## 2.10 Centro de gravedad: KG y LCG
EQ|23|KG = Σ(w_{i}·z_{i}) / Σ w_{i}
EQ|24|LCG = Σ(w_{i}·x_{i}) / Σ w_{i}
Con los pesos de 2.6 y 2.7 y los centros reales de los tanques por nivel (módulo de tanques de A4, [13]); LCB y KMt son los de la flotación de equilibrio de cada condición (con asiento):
TABLA|Condiciones de carga: desplazamiento, centros, calado y trimado (calculos/agente4/tanques/salida/condiciones_carga_c04.csv; cierre_kg_lcg_trim_c04.txt)
| Condición | Δ [t] | LCG [m] (Lw) | KG [m] | T medio [m] | LCB equil. [m] | LCG − LCB | Asiento | KMt [m] | GMt sólido [m] |
|---|---|---|---|---|---|---|---|---|---|
| Plena carga (consumibles y residuos 100 %): condición de diseño | 35,23 | 8,18 (0,419) | 1,838 | 0,978 | 8,386 | −1,06 % Lw | 8 cm por popa | 4,834 | 3,00 |
| Salida (consumibles 100 %, residuos 0) | 34,81 | 8,17 (0,419) | 1,853 | 0,972 | 8,391 | −1,13 % Lw | 8,1 cm por popa | 4,834 | 2,98 |
| Media carga (50 %) | 33,08 | 8,41 (0,431) | 1,856 | 0,958 | 8,402 | +0,03 % Lw | ≈ 0 | 4,663 | 2,81 |
| Llegada operativa (comb. 25 %, agua 50 %) | 32,32 | 8,54 (0,438) | 1,864 | 0,951 | 8,406 | +0,67 % Lw | 4,6 cm por proa | 4,573 | 2,71 |
| Llegada (10 % consumibles, residuos 100 %) | 31,74 | 8,62 (0,442) | 1,878 | 0,946 | 8,410 | +1,05 % Lw | 7,1 cm por proa | 4,517 | 2,64 |
**KMt con asiento.** KMt = KB + BMt, con BMt = I_T/∇ por integración de Simpson sobre las secciones. Sin asiento a T = 0,980 m: 0,691 + 4,002 = 4,693 m. Con el asiento de equilibrio de la salida (0,247° por popa, mismo ∇): KB 0,691 + BMt 4,143 = **4,834 m**. El aumento de 0,141 m (+3 %) es solo de BMt: la popa inclinada sumerge secciones más anchas y el momento de inercia de flotación I_T (proporcional a y³) crece 3,5 % mientras Awp apenas varía (+0,5 %, de 77,6 a 78,0 m²). Es una comprobación numérica de la geometría y no un ajuste; por la sensibilidad (casco de pantoques duros con espejo ancho y 3 puntos por sección) se informan **ambos** valores: GMt = 4,834 − 1,853 = 2,98 m (con asiento) y 2,84 m (cota conservadora sin asiento, 4,693 − 1,853).

## 2.11 Verificación del calado y del centro de gravedad frente a la carena
**Calado.** El cierre ascendente de A4-08 (29,64 + 5,25 = 34,88 t) coincide con el casco de la sección 3, que desplaza 34,884 t a T = 0,980 m en agua de mar (hidrostática de referencia, Anexo B, sin asiento; diferencia 0,0 %). La condición de diseño (plena carga, 35,23 t) es 0,35 t mayor: a TPC = 0,795 t/cm son 0,4 cm de calado (0,984 m sin asiento); con el asiento de equilibrio de 8 cm por popa el calado en Lw/2 es 0,978 m, menor que 0,98 m porque se mide con asiento (Tpp = 1,018 m, Tpr = 0,938 m). La cifra de 34,90 t del Anexo B interpolado entre 0,95 y 1,00 m es un error de interpolación (+0,02 t) y no es un valor de diseño. En agua dulce (ρ = 1,000, Río de la Plata aguas arriba de la Recalada) el calado de referencia es 0,991 m (+1,1 cm). El calado total con hélices (cota inferior de la hélice) es 1,15 m, compatible con el canal de acceso (≈ 1,5 m, a confirmar con cartas del SHN). Corrección registrada: en una etapa anterior se midió el francobordo desde un calado total de 1,52–1,58 m; el valor correcto parte de la flotación de casco.
### 2.11.1 Calado de diseño previsto
El calado de diseño previsto surge del dimensionamiento inicial (A3-11: T de casco 0,94 m + 0,60 m de hélices y skeg = 1,55 m, y calado de canal ≤ 1,5 m [EST]); no existe un valor impuesto por la Ordenanza. La carena resultante da T = 0,98 m en la quilla (0,978 m en plena carga) y 1,15 m a la punta de la hélice. Con la misma definición (calado máximo total), la regresión T–LOA de la muestra da 1,575 m (σ = 0,21 m; R² = 0,26): el proyecto queda −27 % (−2,0σ), por debajo de los modelos publicados con hélices (M1 1,55 m; M2 1,42 m; M3 1,35 m; Holyhead 15 m 1,30 m; Naiad 17,3 m 1,50 m; BWB 20 WP 1,4 m; Damen 2205 1,9 m; estos dos últimos sin Δ ni Lw en `fuentes/`). La diferencia con la previsión de 1,55 m se debe casi por completo a que las hélices quedan 0,43 m menos profundas que lo supuesto (quilla elevada 0,34 m hacia el espejo y ejes inclinados a 8,5°); el casco difiere solo 0,04 m. Referido al casco, los modelos tienen T/Lw ≈ 0,052–0,063 [EST: apéndices de 0,55 m] contra 0,050 del proyecto, de modo que el valor es el extremo de la familia y no un dato fuera de ella. Se adopta T bajo por la condición somera de Bahía Blanca (margen de 0,35 m al límite de 1,5 m [EST]). Sus costos son CB = 0,337, GMt ≈ 3 m, cobertura de hélice 0,30 m = 0,36 D y rocker de 0,34 m: con pantoque paralelo el volumen requerido (44 m³, ≈ 45 t) no cierra, y el volumen se ajustó afinando el pantoque y subiendo la quilla (3.2). Si C1 o 4.3.3 muestran rolido excesivo, la alternativa evaluada es CB = 0,30 (T de casco 1,10 m, total 1,27 m) con pantoque más angosto, a costa de menor BMt y mayor calado en canal somero.
FIG|calculos/agente3/r07_calado.png|15.5|Calado de diseño previsto frente a la regresión T–LOA, los modelos y la descomposición 1,55 → 1,15 m (calculos/agente3/c0_r07_calado.py).
### 2.11.2 Centro de gravedad frente a la carena
A T = 0,98 m (referencia): LCB = 8,385 m (0,430 Lw), LCF = 8,057 m, KB = 0,691 m, BMt = 4,002 m, KMt = 4,693 m (sin asiento; 4,834 m en la condición de equilibrio con asiento, 2.10). El LCG de la salida (8,171 m) queda 0,220 m a popa del LCB de equilibrio (8,391 m; −1,13 % Lw; con el LCB de referencia 8,385 m serían −0,214 m = −1,10 %) y el de la llegada 0,205 m a proa (+1,05 % Lw). El criterio de trimado ±1 % Lw es un criterio interno del equipo (A4-05/A4-18) sin fuente normativa [EST]; todas las condiciones caen dentro de ±1,13 % Lw y se excede 0,13 % Lw (2,5 cm de asiento) en la salida, que se acepta como trimado moderado por popa (8 cm sobre 19,5 m) porque el calado a popa (1,014 m) mejora la inmersión de la hélice (cobertura 0,30 m = 0,36 D). El recorrido del LCG por consumo de combustible es de 0,44 m (2,2 % Lw) con los tanques a popa (x = 3,76 m), que no se puede reducir por debajo de ±1,1 % sin llevar combustible a proa.
EQ|25|GM_{t} = KM_{t} − KG = 4,834 − 1,853 = **2,98 m** (salida; con asiento);   2,64 m (llegada);   2,84 m sin asiento (4,693 − 1,853)
**KG estándar frente a KG por suma de pesos.** No hay fuente verificada en `fuentes/` para KG/D; los rangos son [EST] de práctica en lanchas rápidas y semiplaneantes (Watson/Parsons y Larsson–Eliasson, no verificados).
TABLA|KG estándar [EST] y KG por suma de pesos (D = 2,45 m; T = 0,98 m)
| Método | KG [m] | KG/D | Observación |
|---|---|---|---|
| KG/D = 0,70 (rango 0,60–0,80) [EST] | 1,72 (1,47–1,96) | 0,70 | estimación independiente |
| KG/T = 1,6–2,2 [EST] | 1,57–2,16 | – | estimación independiente |
| Cierre A4-08 sin arreglo (valor inicial) | 1,65 | 0,67 | grupos con superestructura simple |
| Suma de pesos final, salida | **1,853** | 0,756 | KG/T 1,89; KG/B 0,31; dentro del rango y +8 % sobre el estándar 0,70 D |
El paso de 1,65 a 1,853 m (+0,20 m, +12 %) se debe a la cabina elevada (piso a z = 3,05 m en el cálculo de pesos), la superestructura (2,94 t a KG 3,60 m), las butacas (1,85 t a 3,00 m), el HVAC (0,35 t a 2,85 m) y el combustible a 1,44 m. No es un error del “estándar”: el arreglo es pesado en altura, pero queda 8 % sobre el medio del rango y 5 % bajo su techo. Compatibilidad con la carena: KG − KB = 1,16 m y KMt − KG = 2,84–2,98 m, de modo que el KG no limita la estabilidad (el GMt alto es característico del casco de 6 m de manga, BMt = 4,0 m). **Piso de cabina a 2,95 m:** los valores canónicos corresponden al piso de 3,05 m con el que se calcularon los pesos; al bajarlo a 2,95 m (4.1) las masas sobre el piso (6,63 t) descienden 0,10 m y el KG baja ≈ 0,019 m (GMt +0,02 m), ganancia pequeña que se recalculará en el cierre de C1 y que no modifica ninguna conclusión. La altura de ojos del patrón baja 0,10 m. La estabilidad completa (superficie libre, criterio aplicable, condición de embarco con prácticos en cubierta, +0,3 m de KG [EST]) es de C1; el GMt (≈ 3 m) es **muy alto**, implica rolido rápido y confort reducido. La superficie libre de combustible ocasiona −0,8 cm de GM (despreciable).

## 2.12 Trimado
EQ|26|asiento = Δ·(LCG − LCB) / MTC = 34,81 × (−0,219) / 0,951 = **−8,0 cm** (salida: 8,0 cm por popa; calados 1,014 m a popa y 0,930 m a proa)
Para cerrar el trimado se tomaron dos medidas (A3-30): (a) subir el LCB del casco de 0,415 a 0,430 Lw (reajustando la forma, sin cambiar Δ, CB ni CP apreciablemente) y (b) correr 0,5 m a popa la cabina y todo su grupo (6,35 t: superestructura, habilitación, HVAC, navegación, personas y víveres), a x = 7,5–13,0 m. No se usó lastre ni tanque de trimado. Con ello se pasó de +0,86 % (salida) y +3,13 % Lw (llegada) por proa a −1,13 % y +1,05 % Lw. El método acotado de resistencia (Lk = Lw) hace a la potencia insensible al LCG; la conclusión es válida pero el contraste con Series 62 o Mercier a 12–16 kn queda pendiente.

## 2.13 Valores finales C0 y conciliación entre agentes
La comparación A3–A4 de 12 magnitudes (Δ, T, LCG, KG, asiento por condición) coincide con diferencia 0,000 (`calculos/agente4/cierre_c0/salida/comparacion_A3_A4.csv`). Única diferencia de presentación: el Agente 3 tabula KMt sin asiento (4,693 m) y el Agente 4 con asiento (4,834 m); se informan ambos (2.10). Las dos verificaciones no son independientes en cuanto a datos de entrada (los scripts se importan entre sí) pero sí en la verificación del equilibrio.
TABLA|Resumen de características principales finales (valores canónicos C0, 2.1.1)
| Variable | Valor | Origen |
|---|---|---|
| LOA / Lw / B / b / D | 21,00 / 19,50 / 6,00 / 5,45 / 2,45 m | A3-11, A3-19 |
| T de diseño (plena carga) / T de referencia / total con hélices | 0,978 / 0,980 / 1,15 m | A4-20, A3-30 |
| Δ de diseño / rosca / porte bruto | 35,23 / 29,64 / 5,60 t (salida: 34,81 t; DW 5,17 t) | A4-14, A4-20 |
| CB / CP / CM / CWP (T = 0,98 m) | 0,337 / 0,711 / 0,474 / 0,752 | A3-30 |
| LCB / LCF (T = 0,98 m) | 8,385 m (0,430 Lw) / 8,057 m (0,413 Lw) | A3-30 |
| KB / BMt / KMt con asiento (sin asiento) / KG / GMt (cota sin asiento) | 0,691 / 4,143 / 4,834 (4,693) / 1,853 / 2,98 (2,84) m | A3-30, A4-20 |
| R / PE a 21 kn | 41,3 kN / 446 kW | A4-13 |
| PB,serv / MCR instalado / V al 90 % MCR | 930 kW / 2 × 519 = 1 038 kW / 23,1 kn | A4-10 |
| Combustible útil / consumo / autonomía | 4 083 L (3,47 t) / 235 L/h = 11,2 L/MN / 364 MN (304 MN con reserva del 20 %) | A4-11, A4-20 |
| TPC / MTC | 0,795 t/cm / 0,951 t·m/cm | A3-30 |

# 3. Formas del casco

## 3.1 Perpendiculares, línea base y referencias
TABLA|Referencias del modelo (A3-16)
| Ítem | Definición adoptada |
|---|---|
| Línea base (z = 0) | canto inferior de la quilla en crujía en el tramo más bajo (x ≈ 10–11 m); la quilla sube 0,34 m en el espejo y hacia la roda |
| Perpendicular de proa (Ppr) | intersección de la roda con la flotación de diseño z = 0,98 m: x = 19,50 m |
| Perpendicular de popa (Ppp) | intersección del espejo con la flotación de diseño: x = 0. Se adopta el espejo y no el eje de mechas (a ≈ 0,40 m a proa del espejo, provisorio) para que Lpp = Lw = 19,50 m |
| Origen y signos | x desde Ppp, positivo a proa; y positivo a estribor; z desde la línea base; cuaderna #n en x = 0,5·n m (#0 = Ppp … #39 = Ppr; tope de roda x = 20,89 m) |
| Eslora de reglas | 19,58 m, mayor que la distancia Ppr–mecha (19,10 m) |
| Referencias para coeficientes | longitud 19,50 m (Lpp); calado de referencia 0,98 m (el calado de diseño en plena carga es 0,978 m); densidad 1,025 (mar) y 1,000 (dulce); coeficientes sobre Lw y bwl |
EQ|27|L_{reglas} = 0,96 · L_{85} = 0,96 × 20,40 = **19,58 m**   (L_{85}: eslora en la flotación al 85 % de D, z = 2,083 m)
Estas referencias son las que se cargarán en *Data > Frame of Reference* y *Data > Coefficients* de Maxsurf Modeler; la intersección de la roda con la flotación de diseño define la perpendicular de proa y el espejo, la de popa, según la consigna.
**Paquete del modelo (`entregables/C0/modelo/`).** Los pasos detallados están en `modelo/LEEME.md`; en resumen: (1) importar `casco/casco_3d.dxf` (metros) como curvas y construir el casco por paneles de aristas vivas (quilla, pantoque y trancanil); (2) *Frame of Reference*: perpendicular de popa en x = 0,000 m (espejo en la flotación), perpendicular de proa en x = 19,500 m y línea base en z = 0,000 m; (3) *Coefficients*: longitud 19,50 m y calado 0,98 m; (4) contrastar con `casco/hidrostaticas_mar_1025.csv` (∇ 34,03 m³; LCB 8,385 m; KMt 4,693 m a T = 0,98 m); (5) en Maxsurf Stability importar `tanques/tanques_espacios_3d.dxf` (una capa `TQ_*` por tanque, sólidos recortados por el casco) o crear cajas con los límites de `tanques/tanques_maxsurf.csv`, cargar densidades y permeabilidades (0,97 factor estructural, llenado 98 %) y las condiciones de carga de `tanques/condiciones_carga_c04.csv`.

## 3.2 Descripción de las formas
Casco monocasco de pantoques duros en V, de aluminio, con cubierta corrida sin borda. **Curvas guía:** quilla/roda con 0,34 m de elevación (rocker) en el espejo, recta hasta x ≈ 7 m y luego ascendente hasta Ppr, con caída de roda de unos 23°; pantoque en planta con máximo de 2,725 m de semimanga (b = 5,45 m), que se cierra hacia proa desde 0,30 Lw; pantoque en altura derivado del deadrise (zc = zk + hc·tanβ), de modo que la geometría es consistente. **Deadrise** β: 16° en el espejo, 18° a 0,25 Lw, 19,1° en el CG, 20° en la sección media, 27° a 0,75 Lw, 38° a 0,95 Lw y 43° en Ppr (48° en la roda). **Cubierta:** trancanil con arrufo (2,55 m en el espejo, 2,45 m mínimo en x = 9,75 m, 3,05 m en Ppr, 3,40 m en la roda), combado 0,06 m, línea de margen continua y sin borda (regala 100 mm). **Sección:** fondo en V y costado con abanico creciente hacia proa; espejo plano inclinado 4°. Cuadernas cada 0,5 m (#0 a #41).
**Restricción de forma y su costo.** Con pantoque paralelo en toda la eslora el volumen sería 44 m³ a T = 0,98 m (Δ ≈ 45 t); para cerrar Δ ≈ 35 t fue necesario cerrar el pantoque en planta desde 0,30 Lw y levantar la quilla en el espejo (rocker). Es una solución de ajuste de volumen y no un casco optimizado en resistencia; se debe validar con Savitsky/CFD en C2. La forma es preliminar, de rectas por sección (sin superficie NURBS, spray rails ni skeg); la superficie del DXF es de líneas y se importa a Maxsurf o Rhino como curvas para generar la superficie.
FIG|calculos/agente3/salida_c03/plano_lineas_c03.png|12.5|Plano de cuadernas, perfil y planta del casco (figura de verificación del modelo; los planos formales en DXF/PDF están en entregables/C0/planos/). Fuente: calculos/agente3/salida_c03.

## 3.3 Hidrostáticas
A la flotación de referencia (T = 0,98 m, ρ = 1,025, asiento 0, sin apéndices) se obtienen: ∇ = 34,03 m³, Δ = 34,88 t (la interpolación lineal del Anexo B da 34,90 t, con un error de +0,02 t), LCB = 8,385 m, KB = 0,691 m, BMt = 4,002 m, KMt = 4,693 m (4,834 m con el asiento de equilibrio de la condición de diseño, 2.10), Awp = 77,6 m², LCF = 8,057 m, TPC = 0,795 t/cm, MTC = 0,951 t·m/cm, superficie mojada 84,1 m² (sin espejo). Con escora a ∇ constante de 5/10/20°, el calado en crujía es 0,968/0,934/0,810 m. El volumen de los apéndices (skeg, bocinas, timones; 0,3–0,5 m³ [EST]) no está incluido: bajaría el calado 0,5–1,5 cm (se evalúa en C1). La tabla completa por calado figura en el Anexo B.
FIG|calculos/agente3/salida_c03/curvas_hidrostaticas_c03.png|13|Curvas hidrostáticas (T = 0,30 a 1,40 m, agua de mar). Fuente: calculos/agente3/salida_c03/hidrostaticas_mar_1025.csv.

## 3.4 Comparación con los objetivos
TABLA|Forma lograda contra objetivos de la sección 2
| Magnitud | Objetivo (cierre por pesos) | Forma lograda | Diferencia |
|---|---|---|---|
| Δ a T = 0,98 m (referencia) | 34,88 t (cierre A4-08) | 34,88 t | ≈ 0 % |
| Δ de diseño (plena carga, T = 0,978 m con asiento) | 35,23 t | 35,23 t (calado +0,4 cm sobre la referencia) | 0 |
| LCB | 0,430 Lw (ajuste de trimado) | 0,430 Lw (8,385 m) | 0 |
| T de casco (referencia) | 0,98 m (mar) | 0,98 m | 0 |
| Lw/∇^{1/3} | > 4,2 | 6,02 (referencia); 6,00 (plena carga) | cumple |
| Lw/b | 3 a 5 | 3,69 (bwl) / 3,58 (b) | cumple |
| fb en Ppr a media carga | ≥ 1 692 mm | 2 092 mm | cumple |
| Cubierta continua sin borda | sí | sí (regala 100 mm) | cumple |
| Verificaciones geométricas | hd ≥ hc, zc ≤ zd, pantoque fuera del agua desde x ≈ 17 m | cumplen | – |
Las referencias del modelo (perpendiculares, línea base, longitud de coeficientes) son las mismas de la sección 2, de modo que los coeficientes y posiciones de centros son compatibles con los de C0, como exige la consigna.
Los planos formales de líneas (C0-PL-01, A2, escala 1:50) son `entregables/C0/planos/C0_plano_lineas.dxf` y `.pdf` (vectorial); las vistas siguientes son recortes del PNG de 220 dpi (`C0_plano_lineas.png`). El casco es de pantoques duros con 3 puntos por sección (quilla, pantoque, trancanil); la tabla completa de offsets cada 0,5 m está en `modelo/casco/offsets_semimangas.csv` y `offsets_puntos.csv`.
APAISADO
VISTA|entregables/C0/planos/vistas/C0_plano_lineas_perfil_planta.png|Plano de líneas C0-PL-01: perfil (buttocks y líneas de agua) y semi-planta. Vista recortada; ver C0_plano_lineas.pdf.
VISTA|entregables/C0/planos/vistas/C0_plano_lineas_cuadernas.png|Plano de líneas C0-PL-01: plano de cuadernas (popa a la izquierda, proa a la derecha).
VISTA|entregables/C0/planos/vistas/C0_plano_lineas_offsets_datos.png|Plano de líneas C0-PL-01: tabla de offsets (cada 2 m), datos de forma y leyenda.
VERTICAL

# 4. Arreglo general

## 4.1 Disposición general, niveles y subdivisión
El arreglo se basa en el Modelo 1 (cabina única, motores en sala central, auxiliares y gobierno a popa) con la cabina desplazada hacia proa para liberar la cubierta de popa de embarco y permitir la extracción de motores por escotillas de cubierta como en el Modelo 3. Quedan una cubierta de embarco de popa de 39,4 m² (7,0 m de largo, hasta la cabina en x = 7,5 m) y una de proa de 25,3 m² (6,5 m), ambas corridas, sin borda, sin obstáculos y con pasillos laterales ≥ 1,22 m (≥ 700 mm, 4.4.2.3).
FIG|calculos/agente3/salida_c04/croquis_arreglo_c04.png|16.5|Croquis del arreglo general preliminar: perfil, plantas de cubierta, bajo cubierta, cabina/timonera y techo (verificación del Agente 3; los planos formales están en entregables/C0/planos/). Fuente: calculos/agente3/salida_c04.
TABLA|Subdivisión estanca (A3-25)
| Mamparo | x [m] | Cuaderna | Función |
|---|---|---|---|
| Espejo (Ppp) | 0,0 | #0 | cierre de popa (inclinación 4°) |
| BH1 | 2,0 | #4 | popa del local de servomotor y timones |
| BH2 | 5,5 | #11 | popa de la sala de máquinas (pasaje de ejes con prensaestopas) |
| BH3 | 10,0 | #20 | proa de la sala de máquinas |
| BH4 | 14,0 | #28 | proa del local de servicios |
| BH5 (colisión) | 18,0 | #36 | a 1,5 m de Ppr = 0,077 Lw (0,05–0,08 Lw por analogía SOLAS II-1/12 [EST]; la Ordenanza no lo fija en el texto leído); sin aberturas |
TABLA|Espacios bajo cubierta y cabina (calculos/agente3/salida_c04/mamparos_espacios.csv)
| Espacio | x [m] | Piso z [m] | Uso |
|---|---|---|---|
| E1 local de servomotor y timones | 0,0–2,0 | 1,00 | 2 servos hidráulicos independientes, vástagos de timón (mecha x = 0,40 m, y = ±1,9 m), escotilla de cubierta |
| E2 auxiliares y combustible | 2,0–5,5 | 0,90 | tanques laterales de combustible (y = ±1,95…3,20 m), grupo electrógeno, 4 baterías en 2 cajas (2 por banda, 2 por motor) fuera del local del motor (4.9.7), tableros, aceite, CO₂ |
| E3 sala de máquinas | 5,5–10,0 | 0,70 | 2 motores (x 6,0–8,5 m, y = ±1,10 m), pasillo central 1,1 m, 1,5 m libres a proa de los motores |
| E4 servicios (bajo cabina) | 10,0–14,0 | 0,70 | agua dulce, aguas negras y grises, pañol de repuestos, achique |
| E5 pañol de proa | 14,0–18,0 | 1,00 | estachas, defensas, repuestos |
| E6 pique y caja de cadenas | 18,0–20,89 | 1,40 | caja de cadenas (molinete en cubierta x = 19,3 m), pique de colisión |
| Cabina/timonera | 7,5–13,0 | 2,95 | piso único, cielorraso 4,95 m, altura libre 2,00 m, techo 5,05 m |
**Niveles de piso:** plan de sala de máquinas z = 0,70 m (sentina bajo plancha); locales de popa 0,90–1,00 m; cubierta principal corrida z = 2,45–3,05 m (según arrufo); piso único de cabina/timonera z = 2,95 m; cielorraso z = 4,95 m; cubierta de señales (techo) z = 5,05 m; mástil abatible hasta 8,05 m [EST]. **Umbral de cabina:** con el piso a 2,95 m el umbral de las puertas exteriores es de 495 mm en la puerta de crujía de popa (x = 7,5 m, cubierta a 2,455 m) y 492 mm en las puertas laterales (x = 10,55 m, cubierta a 2,458 m), ≥ 450 mm (Ord. 4.5, navegación marítima y Río de la Plata exterior; la puerta de crujía del mamparo popel admitiría 400 mm), con margen de 42–45 mm; con 2,90 m las laterales ya no cumplirían (442 mm). El piso original de 3,05 m daba 0,59 m (exceso de 0,14 m sin necesidad normativa). El desnivel se salva con un único paso al nivel del umbral, con agarraderas a cada lado de la puerta y antideslizante (4.4.2.2) [EST], sin peldaños exteriores, para mantener la cubierta corrida (4.4.2.1): el umbral pertenece a la puerta del casillaje y no a la cubierta de embarco, que es continua en x = 0–7,0 m y 13,5–20 m. Con el piso a 2,95 m la altura libre es 2,00 m ≥ 1,98 m y la escalera ESC_SM a sala de máquinas tiene 48,4° (antes 49,6°). La cabina elevada sube el KG respecto de un piso a nivel de cubierta, pero el descenso a 2,95 m lo reduce ≈ 0,02 m (2.11.2).

**Cabina y timonera:** x = 7,5–13,0 m (5,5 m), manga exterior 3,2 m, 11 butacas de 450 × 620 mm (8 prácticos P1–P8 en dos filas de 4: 2 + pasillo + 2; 3 tripulantes T1–T3 en la fila delantera) con paso de 1,02 m (620 mm de ocupación + 400 mm entre personas). Pasillo central 0,70 m = ancho de puertas; pasillo transversal 0,76 m; entre tripulantes 0,60 m. Salidas: puerta de popa en crujía (0,70 m), dos puertas laterales a proa de las butacas (0,70 × 1,85 m, x = 10,55 m) y escotilla de techo de 0,275 m². Inodoro y lavabo en el vestíbulo de cabina (babor) y pañol de chalecos a estribor.
**Visibilidad (4.6.1):** patrón en estrado de 0,30 m, ojos a z = 4,50 m (con el piso a 2,95 m); altura mínima visible sobre cubierta a proa 0,52 m en x = 14 m (0,62 m con el piso a 3,05 m); se ven cabeza y torso de las personas de pie en toda el área de embarco de proa y de popa, reforzado con cámara de popa y ventanas laterales bajas (cálculo geométrico simple, no ensayo). **Puesto de reunión:** 3,90 m² a babor (x = 14–16 m), junto a la balsa de 12 personas con zafa hidrostática, a ≥ 5,5 m de los motores y tanques (4.6.2.10).

## 4.2 Tanques y espacios
Los tanques se dimensionaron con criterios comunes: llenado máximo 98 %, volumen no aprovechable 1,5 %, factor estructural 0,97 [EST], densidades de gasoil 0,85 t/m³ (0,82–0,86, no verificado), aceite 0,89–0,90, agua dulce 1,000 y aguas negras 1,010. No se prevé tanque de servicio diario (cada motor se alimenta por línea independiente del tanque lateral de su banda; a confirmar en C5) ni lastre.
TABLA|Tanques: volúmenes y centros a llenado 98 % (calculos/agente4/tanques/salida/resumen_tanques.csv; x desde el espejo, y + estribor, z desde la línea base)
| Tanque | x [m] | y [m] | z tope [m] | V geom. [L] | V neto 98 % [L] | Masa llena [t] | LCG [m] | TCG [m] | VCG [m] |
|---|---|---|---|---|---|---|---|---|---|
| Combustible estribor / babor (cada uno) | 2,50–5,00 | ±(1,95–3,20) | 1,95 | 2 181 | 2 073 | 1,762 | 3,76 | ±2,36 | 1,44 |
| Aceite limpio (babor) | 3,55–4,15 | −1,20…−0,40 | 1,16 | 126 | 120 | 0,107 | 3,85 | −0,80 | 1,03 |
| Aceite sucio (estribor) | 3,55–4,15 | 0,40…1,20 | 1,16 | 126 | 120 | 0,108 | 3,85 | 0,80 | 1,03 |
| Sentinas y lodos | 8,80–9,40 | ±0,40 | 0,33 | 105 | 100 | 0,095 | 9,10 | 0,00 | 0,22 |
| Agua dulce (estribor) | 11,20–12,00 | 0,90–1,80 | 0,85 | 210 | 200 | 0,200 | 11,59 | 1,26 | 0,68 |
| Aguas negras (babor) | 10,30–11,10 | −1,80…−0,90 | 0,71 | 126 | 120 | 0,121 | 10,69 | −1,20 | 0,59 |
| Aguas grises (babor) | 11,40–12,20 | −1,80…−0,90 | 0,71 | 105 | 100 | 0,100 | 11,79 | −1,17 | 0,60 |
FIG|calculos/agente4/tanques/salida/tanques_planta_perfil.png|15|Planta y perfil de los tanques calculados con el módulo de tanques (reemplazo de Maxsurf Stability). Fuente: calculos/agente4/tanques/salida.
**Verificación de volúmenes:** el combustible geométrico de 4 362 L cabe en las zonas reservadas (4,52 m³, margen 3,6 %) y supera los 4 298 L de tanque de A4-11; el agua dulce (200 L: 150 L para 24 h de 11 personas más margen) y las aguas residuales cubren 24 h. **Disposición y material:** combustible lejos del alojamiento, en E2 a popa de la cabina (criterio de 4.8.3 aunque formalmente aplica a combustibles con punto de inflamación < 60 °C); cofferdams de 0,5 m contra BH1 y BH2; tanques de combustible integrales de aluminio 5083-H116 (4.8.2.4: integrados a la estructura, puesta a masa ≥ 2,5 mm²), rompeolas cada ≤ 1,0 m, pozo de purga, venteo a cubierta abierta ≥ 0,75 m [práctica, sin fuente en `fuentes/`] y llenado en cubierta de popa a cada banda. Agua dulce, negras y grises: tanques independientes de polietileno rotomoldeado (agua dulce también posible en inox 316L); aceite: cajas independientes de aluminio; sentinas: pozo integral. **Simetría:** con un tanque al 10 % y el otro al 100 % la escora es +2,3°, por lo que el sistema de combustible debe llevar bomba de trasiego y válvula de cruce (C5). **Superficie libre:** suma máxima de ρ·I_{T} = 0,29 t·m, equivalente a −0,8 cm de GMt. **Permeabilidades** (práctica SOLAS II-1 / HSC [EST, sin verificar]): tanques llenos 0, vacíos 0,95; sala de máquinas 0,85; acomodación 0,95; pañoles 0,60.
El volumen de los espacios hasta cubierta (con permeabilidades [EST]) es: E1 20,8 m³; E2 38,0 m³; E3 48,9 m³; E4 39,9 m³; E5 29,0 m³; E6 6,7 m³ (`espacios_A4.csv`). Las tablas de sondaje (21 niveles por tanque: volumen, LCG, TCG, VCG, I_{T}, momento de superficie libre) están en `calculos/agente4/tanques/salida/tabla_<TANQUE>.csv`.

## 4.3 Verificación normativa del arreglo
El checklist completo de 50 filas del Agente 4 (`calculos/agente4/cierre_c0/salida/checklist_C044_final.csv`) arroja 25 requisitos cumplidos, 0 incumplidos y 25 por verificar en etapas posteriores (C3–C5); el Agente 3 verifica 21 medidas geométricas con 20 cumplidas y 1 riesgo de C2 (cobertura de hélice). Se resume por artículo. Lectura de la Ordenanza sobre las aberturas: 4.4.1 exige la cubierta de embarco continua y exceptúa de la protección por casillaje a “las tapas al ras o escotillas de acceso”; 4.4.2.1 la exige sin escalones, apéndices ni obstáculos en las zonas de circulación; 4.5 (primer párrafo) manda que en la cubierta de trabajo las tapas sean enrasadas estancas con junta de goma que no sobresalgan; el segundo párrafo (pasahombres y otras aberturas con tapa abisagrada y brazola ≥ 450 mm) aplica fuera de la cubierta de trabajo. Todo lo que está en la cubierta de embarco es, entonces, enrasado, y no corresponde consulta a la Prefectura. La salida de emergencia del techo (0,275 m², z = 5,05 m) es la única abertura con brazola de 450 mm; la escalera de la sala de máquinas está dentro del casillaje de cabina; las ventilaciones salen por el casillaje. Las tapas se calculan para el paso de personas y objetos (C3), con cierre rápido; E1 y E2 permanecen cerradas con traba en navegación; las portas de desagüe (regala ≤ 150 mm, 4.4.4) evitan acumular agua sobre las tapas.
TABLA|Checklist de verificación de la Ordenanza 4-17 sobre el arreglo (resumen)
| Art. | Requisito | Valor de diseño | Estado |
|---|---|---|---|
| 4.4.1 / 4.4.4 | Cubierta de embarco continua, sin borda, regala ≤ 150 mm | continua; regala 100 mm | cumple |
| 4.4.2.3 | Pasillos ≥ 700 mm a ambas bandas | 1,226 m libres (mínimo en x = 13 m) | cumple |
| 4.4.3 | Barandas ≥ 900 mm y ≤ 1,5 m del trancanil | 0,90 m | cumple |
| 4.4.1 / 4.4.2.1 / 4.5 | Cubierta de trabajo sin obstáculos; tapas enrasadas estancas con junta de goma; brazolas ≥ 450 mm en pasahombres y otras aberturas fuera de la cubierta de trabajo | todas las aberturas de la cubierta de embarco (E1, E2, E5, motores, bocas de tanque) con tapas enrasadas estancas; única brazola de 450 mm en la salida de techo de cabina | cumple |
| 4.5 | Puertas exteriores ≥ 600 mm; umbral ≥ 450 mm | 0,70 m; 0,495 m (popa) y 0,492 m (laterales) | cumple |
| 4.6.1 | Visión de la zona de embarco | ver 4.1 | cumple (cálculo geométrico) |
| 4.6.2 | 11 butacas de 450 × 620 mm; paso ≥ 400 mm entre personas; ≥ 120 mm persona–respaldo | 11; 1,02 m de paso | cumple |
| 4.6.2.4 | Pasillos = ancho de puertas y ≥ 500 mm | 0,70 m (central), 0,76 m (transversal), 0,60 m (tripulantes) | cumple |
| 4.6.2.5 / .6 | ≥ 2 salidas (proa y popa); ≥ 500 × 700 mm | popa, 2 laterales a proa, escotilla 0,275 m² | cumple |
| 4.6.2.8 | Altura de cabina ≥ 1 980 mm | 2 000 mm | cumple |
| 4.6.2.10 | Puesto de reunión ≥ 0,35 m²/persona (3,85 m²) | 3,90 m² (margen 1 %) | cumple |
| 4.6.2.11 | Evacuación en ≤ 3 min (Agregado 4) | – | diferido a C4 |
| 4.6.3 | Inodoro y lavabo si el viaje redondo > 1 h | instalados en cabina | cumple |
| 4.7.1 / 4.7.2 | 2 motores; alarmas; arranque independiente | 2 × 519 kW; paneles | cumple el diseño; paneles diferidos a C5 |
| 4.8 | Seguridad de locales de motores y tanques (gasoil no cae formalmente) | tanques integrales Al 5083; extinción fija; ventilación | prácticas adoptadas; detalle a C4–C5 |
| 4.9.1 / 4.9.4 / 4.9.7 | 2 baterías por motor; alternador por motor; baterías aisladas | 4 baterías (2 cajas de 2) en E2 fuera del local del motor; 1 alternador/motor | cumple |
| 4.10 | 2 timones telecomandados; diámetro táctico ≤ 3 L | 2 timones, 2 circuitos hidráulicos | cumple el diseño; diámetro táctico en C2 |
| Agregado 3 | Balsa 100 %, chalecos 100 %, 4 aros, recuperación de hombre al agua | balsa de 12 personas; 12 chalecos; 4 aros | cumple el diseño; ubicaciones detalladas en C4 |
| Mamparo de colisión | 0,05–0,08 Lw desde Ppr (analogía SOLAS) | 0,077 Lw | cumple [EST] |
| Cobertura de hélice | ≥ 0,5 D deseable (práctica, sin fuente) | 0,30 m = 0,36 D | **riesgo de ventilación, C2** |

## 4.4 Accesos y mantenimiento
**Sala de máquinas:** pasillo central de 1,10 m entre motores (la versión previa de 1,8 m se corrigió al acercar los motores a crujía por la altura del cárter), 1,5 m libres a proa de reductores y motores hasta BH3 para filtros y bombas, y ≥ 0,5 m hasta el casco en la zona del cárter (con bancadas). Extracción de motores por escotillas enrasadas de cubierta de 1,9 m (x 5,6–7,4 m) para conjuntos de 2,5 m: extracción inclinada, a verificar con el fabricante (alternativa: panel desmontable en el mamparo de cabina). Acceso desde cabina por escalera inclinada a 48° (peldaños de 0,25 m) con escotilla abisagrada en el pasillo central.
**Tanques:** inspección y bocas de hombre (óvalo ≥ 380 × 530 mm) por la tapa enrasada de E2 en cubierta (x = 4,2 m) y pasillo central de 0,70 m en el piso z = 0,90 m; los tanques de combustible de 1,95 m de alto dejan 0,5 m a cubierta para ventilas y tuberías. Los tanques de E4 se inspeccionan desde el pañol/escotilla del piso de cabina. Escala humana para los planos: persona de pie 1,75 m y sentada con ojos a 1,25 m; ≈ 1,75 m libres entre plan (0,70 m) y cubierta (2,45 m) en la sala de máquinas.
Los planos formales son `entregables/C0/planos/C0_arreglo_general.dxf` y `.pdf` (C0-AG-01, A1, escala 1:50) y `C0_secciones_arreglo.dxf` y `.pdf` (C0-AG-02, A2, cortes transversales A-A en la sala de máquinas y la cabina, y B-B en la cabina, con persona de 1,75 m, pisos, umbrales y escalera); en el informe se incluyen recortes del PNG de 220 dpi en páginas apaisadas. Las abreviaturas (ESC_POP, TC-E, TAD, etc.) están en el cuadro “Abreviaturas” del plano. En E1 y E2 (altura libre 1,5 y 1,58 m) se dibuja la figura agachada. Las cotas del DXF son líneas y texto (no entidades DIMENSION): no se actualizan al editar el dibujo.
APAISADO
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_perfil_popa.png|Arreglo general C0-AG-01: perfil longitudinal, sector de popa (espejo a x ≈ 11 m): locales E1 a E3, niveles de piso y cabina.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_perfil_proa.png|Arreglo general C0-AG-01: perfil longitudinal, sector de proa (hasta x ≈ 23 m; los niveles de piso figuran también en el cuadro de niveles).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cubierta.png|Arreglo general C0-AG-01: planta de cubierta principal (áreas de embarco 39,4 m² popa y 25,3 m² proa).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_bajo_cubierta.png|Arreglo general C0-AG-01: planta bajo cubierta (sala de máquinas, tanques, pañoles y pique).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cabina.png|Arreglo general C0-AG-01: planta de cabina y timonera (NP +2,95).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_techo.png|Arreglo general C0-AG-01: planta de techo (NP +5,05).
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cuadros_caract.png|Arreglo general C0-AG-01: cuadro de características principales (valores canónicos), simbología de capas y abreviaturas.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_cuadros_tanques_niveles.png|Arreglo general C0-AG-01: cuadros de tanques y de niveles de piso.
VISTA|entregables/C0/planos/vistas/C0_arreglo_general_notas_rotulo.png|Arreglo general C0-AG-01: notas, escala gráfica y rótulo.
VISTA|entregables/C0/planos/vistas/C0_secciones_arreglo_cortes.png|Cortes transversales A-A (x = 8,2 m) y B-B (x = 10,55 m), C0-AG-02.
VERTICAL

# 5. Conclusiones y temas abiertos para C1 a C5
**Conclusiones.** (a) El perfil operacional (Bahía Blanca más Río de la Plata) fija LOA = 21 m por el Agregado 2; se parte del Modelo 1 (ORC 181) escalado, con aluminio y dos motores de ≈ 520 kW. (b) El cierre ascendente por pesos da, en la condición de diseño (plena carga), Δ = 35,23 t (rosca 29,64 t + porte bruto 5,60 t) con T = 0,978 m; la carena a T = 0,980 m desplaza 34,88 t (el cierre previo, 29,64 + 5,25 t), de modo que el calado coincide con el previsto por el cierre. (c) 2 × 519 kW dan 21 kn al 78 % de MCR y 23,1 kn al 90 %; la potencia de servicio es 930 kW. (d) El combustible útil de 4 083 L, con 235 L/h = 11,2 L/MN, da 364 MN a 21 kn (304 MN con 20 % de reserva) y cubre la misión de 300 MN + 20 %. (e) Las verificaciones de las dimensiones (4.3.1, 4.3.3 a modo de control, 4.11, Agregado 2) y del arreglo cumplen, con las excepciones enumeradas. (f) Las condiciones de carga cierran dentro de ±1,13 % Lw de trimado. (g) El GMt es 2,98 m con asiento (2,84 m sin asiento).
**Temas abiertos (con responsable de etapa):**
- C1 (estabilidad): GMt de ≈ 3 m (rolido rápido, confort); recalcular KG y GMt con el piso de cabina a 2,95 m (≈ −0,02 m de KG); superficie libre, condición de embarco con prácticos en cubierta (+0,3 m de KG [EST]), criterio de estabilidad aplicable (no hay fuente en `fuentes/`), volumen de apéndices (0,3–0,5 m³), escora por consumo desigual de combustible (+2,3° con un tanque al 10 %); si el rolido resultara excesivo, evaluar CB = 0,30 (2.11.1).
- C2 (propulsión): resistencia con ensayo o CFD (incertidumbre ±20–30 %; Series 62/Compton/Mercier a 12–16 kn); diseño de hélice (η_{o} 0,58 contra objetivo 0,62), cobertura de hélice 0,36 D con riesgo de ventilación (evaluar túneles o mayor inmersión), diámetro táctico ≤ 3 L (4.10), ficha del reductor angular ZF 665 (descenso del eje 0,22 m y ηG [EST]) y del motor (altura cigüeñal–cárter 0,55 m [EST]), tramo de eje expuesto de ≈ 2,5 m.
- C3 (estructura): escantillonado según reglas de clasificación (BV/ABS/DNV HSC, aleaciones 5083/6082 sin fuente verificada), bancadas en el fondo para el cárter, refuerzos de los tanques integrales, resistencia de puertas, rocker y cierre de pantoque como soluciones de volumen.
- C4 (seguridad): evacuación en ≤ 3 min, extinción fija, detección, equipos del Agregado 3, fondeo y amarre, aplicabilidad de 4.8.3 por analogía (consultar a la Prefectura), altura de escala de práctico en la roda de 3,05–3,40 m.
- C5 (sistemas): sistema de combustible con trasiego y cruce, alimentación sin tanque de servicio, instrumentos 4.7.2, instalación eléctrica y baterías (cajas ventiladas), ventilación de la sala de máquinas.
- Operación: distancias de Bahía Blanca estimadas (sin carta del SHN en `fuentes/`); decisión de la alumna sobre el traslado a la Recalada (derrota costera ≈ 398–420 MN [EST], 115 % del combustible útil: escala de reabastecimiento en Quequén o Mar del Plata, o tanque ≈ +15 %, ≈ 4 700 L; la zona de tanques lo admite justo) y frecuencia del traslado; estadística de olas y corrientes de Bahía Blanca; confirmación de Puerto Rosales o Ing. White como puerto de asiento.
- Riesgos de peso: rosca +10 % adicional al margen del 15 % ⇒ Δ = 38,7 t y MCR 1 159 kW (2 × 580–600 kW), con el efecto de iteración en motores y combustible.
- Valores [EST] y pendientes de fuente (pedidos al Agente 2): rangos de CB, CP, CM, CWP y LCB de series de pantoque duro (Series 62, Compton, Blount–Fox, Larsson–Eliasson); KG/D (Watson/Parsons); permeabilidades (HSC Code, SOLAS II-1); T de casco y Δ de BWB 20 WP, Damen 2205, Holyhead 16 m y Naiad; distancias, profundidades, mareas, olas y corrientes de Bahía Blanca; frecuencia del traslado; criterio de trimado ±1 % Lw.
Valores no cerrados: contraste con Series 62 o Mercier a 12–16 kn, fichas reales de reductor, motor y ηG, cobertura de hélice (C2), GMt y estabilidad (C1).

# Referencias
- [1] Prefectura Naval Argentina, Ordenanza 4-17 (Practicaje, lanchas de prácticos), con Agregados 1 a 4. https://www.argentina.gob.ar/sites/default/files/2019/03/1-2017-4.pdf (copia local en contexto/normativa/).
- [2] Departamento de Ingeniería Naval, Proyecto Final, Consigna Nro. 0 “Proyecto básico” (contexto/texto/C0_Proyecto_Basico.txt).
- [3] fuentes/buques_modelo.md y buques_modelo.csv (F01): fichas de astilleros. BWB Pilot 20 WP: https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-20-WP.pdf ; Damen Stan Pilot 2205: https://damen.com/vessels/high-speed-crafts/stan-pilots/stan-pilot-2205-frp ; ZEYA LP: https://comexonline.com.ar/noticias/val/62670/grupo-servicios-maritimos-incorporo-la-lancha-de-practicos-zeya-lp-un-paso-adelante-en-la-innovacion-y-seguridad-maritima.html ; Holyhead 15 m: https://pdf.nauticexpo.com/pdf/holyhead-marine-services/15m-pilot-boat/32852-135957.html
- [4] fuentes/perfil_operacional_local.md (F02): La Nación, qué hacen los prácticos: https://www.lanacion.com.ar/economia/que-hacen-los-practicos-y-por-que-son-fundamentales-para-el-comercio-nid04082026/ ; pontón Recalada: https://www.lanacion.com.ar/sociedad/ponton-recalada-la-ultima-frontera-comercial-del-rio-de-la-plata-nid2200921/ ; Prefectura, estacionario Recalada: https://www.argentina.gob.ar/node/174386 ; Decreto 405/2007 (Uruguay): https://www.impo.com.uy/bases/decretos-reglamento/405-2007 ; Puerto Rosales: https://nabsa.com.ar/ports/bahia-blanca.html ; Bahía Blanca (distancias): https://www.findaport.com/port-of-bahia-blanca ; oleaje del Río de la Plata exterior (INA): https://www.ina.gob.ar/ifrh-2014/Eje4/4.25.pdf
- [5] fuentes/metodos_proyecto.md (F03): Savitsky, D., Hydrodynamic design of planing hulls, Marine Technology 1(1), SNAME, 1964; Savitsky y Brown, Marine Technology 13(4), 1976, https://trid.trb.org/View/44038 ; Radojčić et al., FME Transactions 54(2), 2026, https://simlab.mas.bg.ac.rs/_media/istrazivanje/fme/vol54/2/8_d._radojcic_et_al.pdf ; Watson/Parsons y Larsson–Eliasson (bibliográficos, no verificados).
- [6] fuentes/motores_preliminar.md (F04): Scania DI13: https://www.scania.com/content/dam/group/press-and-media/exhibitions---events/smm-2024/scania-marine-power-solutions-product-range.pdf ; Scania DI13 304M: https://scania.com/content/dam/scanianoe/market/us/experience-scania/news-and-events/DI13304M_662kW.PDF ; Volvo Penta D16MH (fichas BWB).
- [7] fuentes/metodos_ampliacion.md (F05): Varda et al., SORTA 2012 (Mercier–Savitsky, Lahtiharju): https://core.ac.uk/download/34008607.pdf ; Grubišić y Begović (predicción de rosca); masa por persona de 75 kg (MGN 347, MCA).
- [8] Pantocarène / Hart Marine, ORC 181.P-sr, plano de arreglo general N° 2M71003-PL01 (contexto/material_ana/ORC181-GA_end-1_-_MODELO_1.jpg).
- [9] Hart Marine, ORC 156.P-se, plano de arreglo general (contexto/material_ana/ORC_156_-_MODELO_2.jpg).
- [10] Cheoy Lee Shipyards, 15 m Pilot Launch (contexto/material_ana/Pilot_Launch_Cheoy_Lee_-_MODELO_3.jpg).
- [11] Planilla de lanchas de prácticos de la alumna (contexto/material_ana/Datos_Proyecto_Final.xlsx); no se usan las columnas de combustible ni de autonomía.
- [12] Decisiones del equipo: equipo/decisiones_agente3.md (A3-01 a A3-30) y equipo/decisiones_agente4.md (A4-01 a A4-20), con los cálculos reproducibles en calculos/agente3/ y calculos/agente4/.
- [13] Modelo de casco y tanques: calculos/agente3/casco.py, calculos/agente4/tanques/tanques.py; valores finales: calculos/agente3/salida_c04/valores_finales_C0.md.

# Anexo A. Tabla de offsets (resumida)
Offsets del casco cada cuatro cuadernas (cada 2 m). Semimangas a estribor y alturas desde la línea base, en metros; la tabla completa (cuadernas #0 a #41 cada 0,5 m, semimangas a z = 0 a 3,5 m cada 0,25 m) está en `calculos/agente3/salida_c03/offsets_semimangas.csv` y en formato largo en `offsets_puntos.csv`.
TABLA|Offsets resumidos (cuaderna #0 = Ppp; #39 = Ppr)
| Cuaderna | x [m] | z quilla [m] | y pantoque [m] | z pantoque [m] | y trancanil [m] | z trancanil [m] | z cubierta crujía [m] |
|---|---|---|---|---|---|---|---|
| #0 | 0,000 | 0,3381 | 2,5070 | 1,0570 | 2,7900 | 2,5500 | 2,6058 |
| #4 | 2,000 | 0,2484 | 2,6733 | 1,0566 | 2,9502 | 2,5092 | 2,5682 |
| #8 | 4,000 | 0,1725 | 2,7250 | 1,0391 | 3,0000 | 2,4790 | 2,5390 |
| #12 | 6,000 | 0,1104 | 2,7232 | 1,0171 | 3,0000 | 2,4636 | 2,5236 |
| #16 | 8,000 | 0,0621 | 2,5954 | 0,9618 | 3,0000 | 2,4534 | 2,5134 |
| #20 | 10,000 | 0,0284 | 2,3540 | 0,8932 | 3,0000 | 2,4508 | 2,5108 |
| #24 | 12,000 | 0,0170 | 2,0288 | 0,8547 | 2,9753 | 2,5044 | 2,5639 |
| #28 | 14,000 | 0,0543 | 1,6326 | 0,8440 | 2,8334 | 2,6000 | 2,6567 |
| #32 | 16,000 | 0,1907 | 1,1730 | 0,8682 | 2,4702 | 2,7109 | 2,7603 |
| #36 | 18,000 | 0,5185 | 0,6555 | 0,9952 | 1,7816 | 2,8732 | 2,9089 |
| #39 | 19,500 | 0,9800 | 0,2318 | 1,1962 | 0,9888 | 3,0500 | 3,0698 |
| #40 | 20,000 | 1,4976 | 0,0841 | 1,5852 | 0,6633 | 3,1485 | 3,1618 |
| #41 | 20,500 | 2,4812 | 0,0000 | 2,4812 | 0,3043 | 3,2858 | 3,2919 |

# Anexo B. Hidrostáticas
Tabla hidrostática del casco final, agua de mar (ρ = 1,025), asiento 0, sin apéndices. Archivo completo cada 0,05 m: `calculos/agente3/salida_c03/hidrostaticas_mar_1025.csv` (y agua dulce en `hidrostaticas_dulce_1000.csv`). Para T < 0,6 m la flotación pierde la popa (rocker) y Lwl < Lw. Los valores de diseño a T = 0,98 m son los de la fila exacta de la tabla (no interpolar: la interpolación lineal entre 0,95 y 1,00 m da 34,06 m³ y 34,90 t, con error de +0,02 t); no son una condición de carga (2.1.1).
TABLA|Hidrostáticas por calado (fila T = 0,98 m con los valores exactos de la hidrostática de referencia)
| T [m] | ∇ [m³] | Δ [t] | LCB [m] | KB [m] | Awp [m²] | LCF [m] | KMt [m] | KMl [m] | TPC [t/cm] | MTC [t·m/cm] | CB | CP | CM | CWP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,30 | 1,74 | 1,79 | 9,86 | 0,220 | 15,7 | 9,25 | 1,32 | 117,1 | 0,161 | 0,107 | 0,233 | 0,596 | 0,391 | 0,629 |
| 0,40 | 3,76 | 3,86 | 9,35 | 0,292 | 24,8 | 8,68 | 1,83 | 112,5 | 0,254 | 0,222 | 0,266 | 0,614 | 0,433 | 0,703 |
| 0,50 | 6,71 | 6,88 | 9,00 | 0,362 | 34,2 | 8,43 | 2,36 | 97,7 | 0,351 | 0,343 | 0,291 | 0,639 | 0,455 | 0,741 |
| 0,60 | 10,60 | 10,87 | 8,77 | 0,432 | 43,7 | 8,31 | 2,91 | 84,6 | 0,448 | 0,469 | 0,308 | 0,660 | 0,466 | 0,762 |
| 0,70 | 15,45 | 15,84 | 8,62 | 0,501 | 53,4 | 8,26 | 3,48 | 74,3 | 0,547 | 0,600 | 0,320 | 0,677 | 0,472 | 0,773 |
| 0,80 | 21,27 | 21,80 | 8,52 | 0,570 | 63,1 | 8,23 | 4,05 | 66,3 | 0,647 | 0,735 | 0,328 | 0,691 | 0,475 | 0,779 |
| 0,90 | 28,04 | 28,74 | 8,44 | 0,637 | 72,0 | 8,17 | 4,52 | 59,2 | 0,738 | 0,863 | 0,334 | 0,702 | 0,476 | 0,772 |
| 0,95 | 31,74 | 32,53 | 8,41 | 0,671 | 75,6 | 8,10 | 4,64 | 55,8 | 0,775 | 0,919 | 0,336 | 0,707 | 0,475 | 0,760 |
| 0,98 | 34,03 | 34,88 | 8,385 | 0,691 | 77,6 | 8,057 | 4,693 | 53,86 | 0,795 | 0,951 | 0,337 | 0,711 | 0,474 | 0,752 |
| 1,00 | 35,60 | 36,49 | 8,37 | 0,704 | 78,8 | 8,03 | 4,71 | 52,7 | 0,808 | 0,972 | 0,338 | 0,714 | 0,474 | 0,749 |
| 1,10 | 43,70 | 44,79 | 8,30 | 0,768 | 82,3 | 8,02 | 4,44 | 46,4 | 0,844 | 1,048 | 0,368 | 0,731 | 0,504 | 0,763 |
| 1,20 | 52,01 | 53,31 | 8,26 | 0,829 | 84,0 | 8,11 | 4,03 | 40,7 | 0,861 | 1,090 | 0,397 | 0,745 | 0,533 | 0,769 |
| 1,30 | 60,49 | 62,00 | 8,25 | 0,888 | 85,6 | 8,20 | 3,76 | 36,4 | 0,878 | 1,128 | 0,421 | 0,756 | 0,557 | 0,776 |
| 1,40 | 69,14 | 70,87 | 8,25 | 0,946 | 87,3 | 8,28 | 3,56 | 33,0 | 0,895 | 1,165 | 0,443 | 0,765 | 0,579 | 0,783 |

# Anexo C. Reproducción de los cálculos y del informe
Cálculo del casco: `cd calculos/agente3 && python3 c03_ajuste.py 0.43 && python3 c03_genera.py`; arreglo, trimado y valores finales: `python3 c04_arreglo.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c04_valores_finales.py`. Revisión C0: `python3 c0_r07_calado.py; python3 c0_r08_coeficientes.py; python3 c0_r10_perfil.py; python3 c0_r06_umbral.py` (gráficos r07, r08 y r10). Tanques y checklist: `cd calculos/agente4/tanques && python3 run_tanques.py && python3 cierre_tanques.py && python3 checklist_c044.py`; `cd ../cierre_c0 && python3 cierre_c0_final.py`; valores canónicos y modelo 3D de tanques: `cd ../revision_c0 && python3 canon_c0.py && python3 tanques_dxf_maxsurf.py`. Planos: `cd entregables/C0/scripts && python3 planos_lineas.py && python3 planos_arreglo.py && python3 planos_secciones.py` (DXF, PDF y PNG a 220 dpi, más recortes en `planos/vistas/`). Informe: `python3 entregables/C0/scripts/genera_informe_c0.py` (genera `informe_C0.docx` desde `informe_C0.md`). Paquete del modelo para Maxsurf: `entregables/C0/modelo/` (ver `LEEME.md`).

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
| A4-20 | Ratificación del cierre y valores finales C0 |
