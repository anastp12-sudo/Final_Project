CARATULA|Alumna: Ana (Departamento de Ingeniería Naval)|Fecha de emisión: 5 de diciembre de 2026|Etapa: C0 – Proyecto básico (perfil operacional, características principales, formas del casco y arreglo general preliminar)|Elaborado por el equipo de proyecto (Agentes 1 a 5); revisión pendiente (Agente 6)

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
| Δ | Desplazamiento (masa) | t |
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
| [EST] | Valor estimado de ingeniería a confirmar | – |

PAGEBREAK

# Resumen y nota de metodología
Se desarrolla el proyecto básico de una lancha de prácticos de 21 m de eslora total, con puerto de asiento en Bahía Blanca y operación también en el Río de la Plata, para 8 prácticos y 3 tripulantes, velocidad de servicio de 21 kn, autonomía de 300 MN, dos motores diésel con hélices de paso fijo y casco de aluminio naval. Los valores finales son los ratificados por los Agentes 3 y 4 (comparación A3–A4 sin diferencias, ver 2.13).

**Nota de metodología sobre las herramientas.** La consigna prevé Maxsurf Modeler/Stability para formas y espacios y AutoCAD para el arreglo general. En este equipo no se dispuso de esos programas, por lo que se los sustituyó por un modelo paramétrico propio en Python (`calculos/agente3/casco.py`), que genera la superficie del casco por cuadernas, calcula las hidrostáticas por integración de áreas seccionales (verificadas contra la fórmula analítica con diferencia de −0,03 %) y un módulo de tanques y espacios (`calculos/agente4/tanques/tanques.py`) que intersecta cajas de espacio con las cuadernas del casco (validado: suma de volúmenes hasta T = 0,98 m = 34,050 m³ contra 34,049 m³ del casco). Los planos se producen en DXF (ezdxf) con exportación a PDF/PNG. Los offsets por cuaderna (`calculos/agente3/salida_c03/offsets_semimangas.csv`, `offsets_puntos.csv`) y el DXF 3D de polilíneas (`casco_3d.dxf`, capas SECCIONES, QUILLA_RODA, PANTOQUE, TRANCANIL, PERPENDICULARES, FLOTACION_DISENO) permiten **cargar el modelo en Maxsurf**: se importan las curvas y se construye la superficie (loft), se fijan en *Data > Frame of Reference* la perpendicular de popa en 0,000 m, la de proa en 19,500 m y la línea base en 0,000 m, y en *Data > Coefficients* la longitud de 19,50 m y el calado de 0,98 m (ver 3.1). La corrida final en Maxsurf/AutoCAD queda como tarea de la alumna con esos archivos; los valores aquí informados deben reproducirse allí dentro de las tolerancias usuales.

**Estado de los resultados.** Los valores marcados [EST] son estimaciones de ingeniería sin fuente verificable en `fuentes/`; se enumeran en la sección 5. La numeración [S-k] al comienzo de cada párrafo indica sección y orden dentro de ella.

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
| Puerto Rosales o Ing. White – estación de prácticos (exterior de la ría) | ≈ 50 MN (rango 40–60) | E | [4], A3-23 |
| Bahía Blanca – Recalada (tránsito de traslado) | ≈ 350 MN (círculo máximo 352 MN; findaport ≈ 320 MN desde Buenos Aires) | E | [4], A3-23 |
| Buenos Aires – estacionario de Recalada | ≈ 130 MN (Km 239,1) | V | [4] |
| Boya Waverider Río de la Plata exterior | Hs 0,6–1,4 m en el 80 % de los casos; Hs máx. 4,89 m (ago. 2005); Hs > 3 m en < 1 % | V | [4] (INA) |
| Ciclo en Bahía Blanca (ida y vuelta 100 MN) | 4,8 h a 21 kn + maniobras = 5,3–5,8 h; ≈ 1 130 L por ciclo | cálculo propio | A3-23, A4-11 |

El estado de mar de la boya del Río de la Plata exterior (Hs ≤ 1,4 m en el 80 % del tiempo, Hs > 3 m en menos del 1 %, máximo 4,89 m) es consistente con el criterio normativo de Hs 4 m (Beaufort 6), que se adopta para el comportamiento marinero. No hay estadística de olas ni de corrientes de Bahía Blanca en las fuentes disponibles; se la declara pendiente (sección 5). El canal principal de Bahía Blanca tiene fondos someros y corrientes de marea, por lo que el calado total reducido (1,15 m con hélices) es una ventaja.

**Autonomía y traslado entre zonas.** El servicio normal en Bahía Blanca (100 MN por ciclo) permite 2,5 a 3 ciclos con los 300 MN pedidos y unos 3,5 con el combustible útil de 4 083 L. El traslado entre Bahía Blanca y la Recalada (≈ 350 MN) excede los 300 MN: a 21 kn consume el 95 % del combustible útil (incluida la reserva); a 15,5 kn alcanza 390 MN totales o 325 MN con 20 % de reserva (cota, método en borde de validez); 350 MN a 15,5 kn requieren 3 660 L en 22,6 h con 11 % de reserva (A3-30). Se declara el traslado como **operación especial**, con escala de reabastecimiento en Quequén o Mar del Plata (≈ 150–200 MN por tramo [EST]) o en un solo tramo a 15–16 kn con reserva reducida. Se mantiene el requisito del armador de 300 MN a 21 kn.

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

Las modificaciones respecto del Modelo 1 son: eslora de 21 m (+13 %), motores más potentes (2 × 519 kW contra 2 × 535 kW por un desplazamiento mayor y un margen de servicio explícito del 15 %), cabina desplazada hacia proa de la sala de máquinas para liberar una cubierta de embarco de popa de unos 42 m², y aluminio en lugar de GRP (el aluminio domina en 16–22 m en la muestra y da menor peso en rosca que el acero, ver 2.6).

# 2. Características principales

## 2.1 Método
Siguiendo la consigna se aplica el método combinado: (a) regresiones de la muestra de buques similares, (b) modelo publicado de potencia y régimen (Savitsky [5], criterio de régimen de Radojčić et al. [5], Mercier–Savitsky [7] como cota) y (c) un cierre ascendente por pesos por grupos (rosca más porte bruto) que fija el desplazamiento, en lugar de usar el valor de regresión. Las dimensiones finales son las de la Opción B (LOA 21 m) ratificadas por los Agentes 3 y 4.

## 2.2 Regresiones de la muestra
Muestra: 34 lanchas de la planilla de la alumna y 12 filas adicionales de fichas de fabricante [3], con 14 m ≤ LOA ≤ 23,5 m. Se excluyeron Kitset (12 m, waterjet), Rubani 1, Pilot 19 m y HD 200 F (acero, desplazamiento), NASAI P14 (T y D incoherentes), Safehaven 42 (13,2 m), BWB Pilot 160 (hielo, 58 t), calados nulos o incoherentes, T < 0,9 m (waterjets) en la regresión de T, y BWB 180 (un motor) en la de potencia. **Los datos de combustible y autonomía de la planilla de la alumna no se usan** (decisión de la alumna): las regresiones de combustible usan solo fichas de fabricante.

TABLA|Regresiones (LOA en m) evaluadas en LOA = 21 m y valor adoptado. Fuente: calculos/agente3/c0_regresiones.json
| Relación | Ecuación | R² | n | σ | Valor en 21 m | Valor adoptado |
|---|---|---|---|---|---|---|
| B–LOA | B = 0,2425·LOA + 1,021 | 0,54 | 45 | 0,50 m | 6,11 m | 6,00 m |
| T–LOA | T = 0,0501·LOA + 0,523 | 0,26 | 33 | 0,21 m | 1,57 m | 1,15 m con hélices (casco 0,98 m) |
| D–LOA | D = 0,0589·LOA + 1,203 | 0,28 | 12 | 0,20 m | 2,44 m | 2,45 m |
| Lw–LOA | Lw = 1,1095·LOA − 3,488 | 0,93 | 12 | 0,72 m | 19,81 m | 19,50 m |
| Δ–LOA | Δ = 0,0734·LOA^{2,061} | 0,72 | 13 | 4,6 t | 38,96 t | 34,88 t (cierre por pesos) |
| P–LOA (instalada) | P = 89,94·LOA − 558,2 | 0,45 | 37 | 242 kW | 1 331 kW | 1 038 kW |
| Combustible–LOA (fichas) | C = 290,1·LOA − 2 375 | 0,36 | 16 | 976 L | 3 717 L | 4 362 L geom. (cálculo A4) |
| Autonomía–combustible (fichas) | Aut = 0,0808·C + 60,6 | 0,63 | 7 | 99 MN | 4 298 L → ≈ 408 MN a vmax | no se usa para dimensionar |
| Relaciones medias | B/LOA = 0,300 ± 0,026 (n = 45); Lw/LOA = 0,906 ± 0,047 (n = 12) | | | | B/LOA = 0,286; Lw/LOA = 0,929 | |

FIG2|calculos/agente3/reg_LOA_B.png|calculos/agente3/reg_LOA_Lw.png|Regresiones B–LOA (izquierda) y Lw–LOA (derecha).

FIG2|calculos/agente3/reg_LOA_T.png|calculos/agente3/reg_LOA_D.png|Regresiones T–LOA (izquierda) y D–LOA (derecha).

FIG2|calculos/agente3/reg_LOA_disp.png|calculos/agente3/reg_LOA_P.png|Regresiones Δ–LOA (izquierda) y potencia instalada–LOA (derecha).

FIG2|calculos/agente3/reg_LOA_comb.png|calculos/agente3/reg_comb_autonomia.png|Combustible–LOA y autonomía–combustible (fichas de fabricante, sin datos de la planilla de la alumna).

Lectura: la muestra confirma B/LOA ≈ 0,30 y Lw/LOA ≈ 0,91–0,93. El desplazamiento y el calado tienen alta dispersión por mezclar plena carga y rosca y calados con o sin hélices; por eso el desplazamiento no se toma de la regresión sino del cierre ascendente (la regresión da 38,96 t, un 12 % por encima del cierre; el cierre del Agente 4 es por grupos y calibrado con las lanchas de aluminio). El número de personas no correlaciona con la eslora (R² = 0,14): lo fija el servicio (8 + 3). El consumo medio de las fichas es 10,5 L/MN (rango 7,5–16,7), unos 3 150 L por 300 MN, consistente con el cálculo de 2.9.

## 2.3 Régimen de navegación a 21 kn
Con Lw = 19,50 m, ∇ = 34,03 m³, V = 21 kn = 10,80 m/s y b = 5,15 m (manga de pantoque media entre 0 y 0,6 Lw), se calculan los números adimensionales:
EQ|1|Fn = V / √(g·Lw) = 10,80 / √(9,81 × 19,50) = **0,78**
EQ|2|Fn_{∇} = V / √(g·∇^{1/3}) = 10,80 / √(9,81 × 3,240) = **1,92**
EQ|3|C_{v} = V / √(g·b) = 10,80 / √(9,81 × 5,15) = **1,52**
EQ|4|v / √Lw = 21 / √19,50 = **4,76 kn/m^{1/2}**
El criterio de régimen de Radojčić et al. [5] (semiplaneo si Fn > 0,65 y Fn∇ < 3,0) clasifica al casco como **semiplaneante** a 21 kn. Savitsky [5] es válido para Cv ≥ 1 (V ≥ 14,2 kn): 21 kn cae en el rango, pero Fn∇ ≈ 1,9 es el borde inferior del método; por eso se contrasta con un segundo método (2.8). La verificación 4.3.3.1 de la Ordenanza (v/√Lw > 4) se cumple con 4,76.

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
| Calado de casco T (mar 1,025) | 0,98 m | agua dulce 1,000: 0,991 m | A3-19 |
| Calado total con hélices | 1,15 m | hélice Ø 0,85 m, luz casco–pala 0,12 m | A3-30 |
| Deadrise β | 16° espejo / 19,1° en el CG / 20° media nave / 43° Ppr | quilla elevada (rocker) 0,34 m en el espejo | A3-17, A3-30 |
| Desplazamiento de diseño Δ | 34,88 t (∇ = 34,03 m³) | salida 34,81 t; plena carga con residuos 35,23 t | A4-08, A4-14 |

Las dimensiones salen de la regresión (B = 6,11 m contra 6,00 m adoptado; D = 2,44 m contra 2,45 m) y del Modelo 1 escalado; el calado y el desplazamiento resultan del cierre por pesos y de la forma del casco (sección 3), no se imponen. Verificaciones de la Ordenanza [1]:
EQ|5|Lw / ∇^{1/3} = 19,50 / 34,03^{1/3} = 19,50 / 3,240 = **6,02** > 4,2   (art. 4.3.1.1)
EQ|6|fb_{mín} = 75·Lw + 230 = 75 × 19,5 + 230 = **1 692 mm**   (art. 4.3.1.2, navegación costera: Río de la Plata)
EQ|7|Δ = ρ·∇ = 1,025 × 34,03 = **34,88 t**
TABLA|Verificaciones de la Ordenanza 4-17 sobre las dimensiones principales
| Artículo | Requisito | Valor de diseño | Resultado |
|---|---|---|---|
| 4.3.1.1 | Lw/∇^{1/3} > 4,2 | 6,02 | cumple |
| 4.3.1.3 | 3 < Lw/b < 5 | 3,69 (bwl 5,289 m); 3,58 (b 5,45 m) | cumple |
| 4.3.1.2 | fb en Ppr a media carga ≥ 1 692 mm | 2 095 mm (cubierta 3,05 m, T media carga 0,955 m) | cumple (+24 %) |
| 4.3.3.1 | v/√Lw > 4 | 4,76 | cumple |
| 4.3.3.4 | Lw ≥ 16 m | 19,50 m | cumple |
| Agregado 2 | LOA ≥ 21 m y v ≥ 14 kn (Bahía Blanca, Río de la Plata) | 21,00 m; 21 kn | cumple |
| 4.11 | 21 kn al 90 % de MCR, carga completa, mar calmo | 23,1 kn | cumple |
| 4.4.4 | Cubierta continua, sin borda (≤ 150 mm) | regala 100 mm | cumple |
Lw/∇^{1/3} tiene un margen amplio (el criterio está pensado para cascos más pesados); condicionan Lw/b ≥ 3 (b no debe superar 6,5 m) y v/√Lw. El francobordo se mide desde la flotación (T de media carga 0,955 m) hasta la cubierta en la perpendicular de proa (3,05 m); el mínimo exigido de 2,65 m de altura de cubierta sobre la línea base se supera con holgura gracias al arrufo (cubierta en la roda 3,40 m), lo que mejora el secado de la cubierta de proa y la visibilidad de embarco. La eslora de reglas (19,58 m) es 0,4 % mayor que Lw.

## 2.5 Coeficientes de fineza y posición del centro de carena
EQ|8|C_{B} = ∇ / (Lw·b_{wl}·T) = 34,03 / (19,50 × 5,289 × 0,98) = **0,337**
EQ|9|C_{P} = ∇ / (A_{m}·Lw) = 34,03 / (2,46 × 19,50) = **0,71**   (C_{M} = A_{m}/(b·T) = 0,474)
Valores resultantes de la forma del casco (no impuestos): CB = 0,337, CP = 0,711, CM = 0,474, CWP = 0,752 (Lw y bwl; superficie mojada estática 84,1 m², Am = 2,46 m², Awp = 77,6 m², sin espejo). El LCB se ajustó de 0,415 a **0,430 Lw (8,385 m desde el espejo; −7 % Lw desde la sección media)**: para Fn 0,8–0,9 la bibliografía de semiplaneantes (Larsson–Eliasson, [5], no verificada) sugiere LCB 4–8 % a popa de la sección media; el ajuste se hizo para cerrar el trimado de las condiciones de carga con el LCG de los pesos (2.12). Los valores supuestos al inicio (CB 0,36, CP 0,68, CM 0,53, CWP 0,78) quedaron reemplazados por los de la forma real.

## 2.6 Pesos del buque en rosca
El peso en rosca se estima por grupos con coeficientes tipo Watson/Parsons [5] calibrados con la muestra (ajuste propio; no hay regresión publicada para 15–22 m en aluminio). Para el casco de aluminio:
EQ|10|W_{casco} = K·Lw·B·D = 0,050 t/m³ × 19,50 × 6,00 × 2,45 m³ = **14,33 t**
Se adopta aluminio naval. Acero: rosca 32,5 t (+9,7 t, +43 %), Δ 37,9 t y MCR 1 078 kW en el caso con la Opción A (A4-02); solo el MED-P16 de la muestra es de acero. Los márgenes acordados entre A3 y A4 son: margen de diseño de peso del 15 % sobre la suma de grupos (σ de predicción de rosca en aluminio ≈ 10,3 % [7]) y peso de motores de 2,4 kg/kW (Scania DI13: 1 295 kg a ~540 kW [6]).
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
Control: rosca/(LOA·B) = 0,235 t/m², entre el Naiad 17,3 m de aluminio (0,217) y las lanchas de GRP (0,27–0,29). Sensibilidad: con una rosca 10 % mayor el cierre da Δ = 38,7 t y MCR = 1 159 kW (A4-08), lo que exigiría 2 × 580–600 kW; es el riesgo principal de la estimación de pesos y se retoma en la sección 5.

## 2.7 Porte bruto en la condición de diseño
TABLA|Porte bruto en la condición de salida (consumibles 100 %). Fuente: A4-01, A4-04, A4-14
| Ítem | Masa [t] | Cálculo |
|---|---|---|
| Combustible (98 % de 4 362 L geométricos) | 3,525 | 4 083 L útiles = 300 MN a 21 kn + 20 % de reserva; gasoil 0,85 t/m³ [EST] |
| Personas y equipaje (11) | 1,015 | 8 × (75 + 20) + 3 × (75 + 10) kg |
| Equipos de seguridad removibles | 0,275 | balsa de 12 personas, 12 chalecos, 4 aros, pirotecnia (masas de catálogo [EST]) |
| Agua dulce | 0,200 | 200 L útiles (10 L/persona/día + 35 %, 2 días) |
| Aceite lubricante limpio | 0,107 | 120 L netos |
| Víveres | 0,050 | 3 kg/persona/día [EST] |
| Aguas negras, grises, aceite sucio, sentinas (en salida: 0) | 0 (0,424 t en plena carga) | tanques vacíos al salir |
| **Porte bruto (salida)** | **5,17** | plena carga con residuos al 100 %: 5,59 t |
EQ|11|Δ = W_{rosca} + DW = 29,64 + 5,17 = **34,81 t** (salida)   ;   34,88 t en el cierre ascendente de A4-08 (DW 5,25 t con el criterio anterior de aceite y agua)

## 2.8 Potencia propulsiva por dos métodos
### 2.8.1 Método 1: Savitsky (1964) con el casco real
Se resuelve el equilibrio de fuerzas y momentos del casco prismático planeante [5]:
EQ|12|C_{L0} = τ^{1,1} · (0,012·λ^{1/2} + 0,0055·λ^{5/2} / C_{v}^{2})
EQ|13|C_{Lβ} = C_{L0} − 0,0065·β·C_{L0}^{0,6} = Δ·g / (½·ρ·V²·b²)
El método admite el casco con λ libre; en el equilibrio libre da Lk/Lw = 1,07 > 1 (no físico), por lo que se adopta la resistencia **acotada con Lk = Lw** (resultado conservador, +4 % de R). Datos: b = 5,15 m (medio real), β = 19,1° en el CG, apéndices +12 % [5], resistencia del aire con Cd = 0,8, eje inclinado 8,5° más 1,4° de quilla elevada. Con los pesos y centros finales: τ = 4,04°, R = 41,3 kN, R/Δ = 0,120. Se corrigió el factor V1 de Savitsky con la forma completa de [7] (aumenta R un 2,7 %). La sensibilidad a la geometría real del casco es de −1,1 % a +0,3 % en MCR (A4-13: b 5,05–5,45 m, β 18,4–20°); banda de −2,5 % a +1,7 %.
EQ|14|P_{E} = R·V = 41,3 kN × 10,80 m/s = **446 kW**
EQ|15|P_{B} = P_{E} / (η_{D}·η_{S}·η_{G}) = 446 / (0,58 × 0,98 × 0,97) = **809 kW** (calma); con margen de servicio de 15 %: 930 kW
EQ|16|MCR = P_{B,serv} / 0,90 = 930 / 0,90 ≈ **1 034–1 038 kW** → 2 × 519 kW instalados
Rendimientos: η_{o} = 0,58 (η_{H} = η_{R} = 1,00; Z = 5, Ae/A0 ≈ 0,6, carga alta, 21 kn; 0,62 queda como objetivo de la hélice en C2), η_{S} = 0,98, η_{G} = 0,97, η total = 0,551. El margen de servicio del 15 % cubre mar (resistencia añadida 15–25 % con Hs ≤ 4 m, no verificada en `fuentes/`), ensuciamiento y envejecimiento; no entra en el chequeo 4.11 (calma, casco limpio). **Verificación 4.11:** con MCR = 1 038 kW, al 90 % la lancha alcanza **23,1 kn ≥ 21 kn**; 21 kn se obtiene con el 78 % de MCR, y también al 90 % de MCR con margen de servicio del 15 %.
FIG|calculos/agente4/salida/curva_R_PE_V_opcionB.png|14|Curva de resistencia y potencia efectiva contra velocidad (Savitsky válido para Cv ≥ 1, Mercier–Savitsky solo como cota). Fuente: A4-09.

### 2.8.2 Método 2: contraste con regresión de potencia instalada y con Mercier–Savitsky
EQ|17|P_{inst} = 16,9 · (Δ·V)^{0,630} = 16,9 × (34,9 × 21)^{0,630} ≈ **1 070 kW**   (n = 42, σ_{ln} = 0,25; banda ±1σ: 830–1 380 kW)
La regresión de potencia de la muestra (F01 y planilla de la alumna; `calculos/agente4/muestra.py`) da 1 070 kW para Δ = 34,9 t y 21 kn, consistente con los 1 038 kW de MCR (−3 %); la regresión P–LOA (1 331 kW, σ = 242 kW) es más alta porque la muestra instala potencia para 24–30 kn. El coeficiente Admiralty Δ^{2/3}·V³/P_{B} del diseño es 122, contra ≈ 188 del Hart ORC 181 a 27 kn (más eficiente a mayor velocidad). El BWB Pilot 20 WP (20,3 m, 2 × 478 kW = 956 kW, 22 kn de servicio, 150 L/h a 22 kn [3]) navega con ~600 kW al eje; con 956 kW el modelo de este proyecto da 21,8 kn al 90 %, es decir, el método de diseño es conservador respecto de la lancha comparable (que es más liviana).
Mercier–Savitsky [7] (Varda et al., 2012) se implementó como cota alta: R = 64,8 kN (PE 700 kW) a 21 kn con semiángulo de entrada de 10° [EST], banda 58–75 kN (+40 a +81 % sobre Savitsky). Se lo descarta como método de diseño por las siguientes razones: la reconstrucción de sus términos a partir de la fuente es incierta, fue calibrado con la serie Sklad (error propio de −28 % en un casco) y pediría 1 270 kW de freno a 21 kn, inverosímil frente a la lancha comparable. **No se baja el motor y la incertidumbre de la resistencia es ±20–30 %**; se recomienda ensayo de remolque o CFD en C2 antes de comprometer motor.
**Motores (preliminar, ratings a confirmar con el fabricante [6]):** 2 × ≈ 520 kW de la clase Scania DI13 (331–772 kW según rating) o Volvo Penta D16MH (551 kW), con reductor angular (down-angle) clase ZF 665 [familia no verificada]; ejes a 8,5° (directo 11,1°), hélices de cinco palas Ø 0,85 m (tentativo, C2). Dos motores y dos líneas de ejes cumplen 4.7.1; 2 baterías por motor y un alternador por motor cumplen 4.9; dos timones telecomandados con dos circuitos hidráulicos independientes cumplen 4.10 (el diámetro táctico ≤ 3 L se calcula en C2).

## 2.9 Combustible y autonomía
EQ|18|Q = P_{B,serv} · sfoc / ρ_{comb} = 934 kW × 0,215 kg/kWh / 0,85 kg/L = **238 L/h = 11,3 L/MN** (con margen de servicio)
EQ|19|Aut = V_{útil} / q = 4 083 L / 11,1 L/MN = **369 MN** a 21 kn (con 20 % de reserva: 300 MN + reserva)
Tiempo de 300 MN a 21 kn: 14,29 h; 3 315 L a 232 L/h (recálculo final A3-30), 3 978 L con 20 % de reserva; el combustible útil de proyecto es 4 083 L (3,47 t) según A4-11, con el consumo de 238 L/h y 6 kW de auxiliares. El sfoc de 0,215 kg/kWh proviene de las fichas de motores (192–225 g/kWh a plena carga [6]), no de la planilla de la alumna. Tanques: volumen geométrico 4 362 L, neto al 98 % 4 146 L, útil 4 083 L (dos tanques integrales de aluminio 5083 simétricos). Contraste: regresión de fichas 3 717 L a 21 m (el diseño es +16 %, dentro de 1σ) y BWB 20 WP con 6,8 L/MN a 22 kn. La autonomía a 15,5 kn es de 390 MN (cota). Se cubre el viaje redondo Buenos Aires–Recalada de 260 MN con el 76 % del combustible útil.

## 2.10 Centro de gravedad: KG y LCG
EQ|20|KG = Σ(w_{i}·z_{i}) / Σ w_{i}
EQ|21|LCG = Σ(w_{i}·x_{i}) / Σ w_{i}
Con los pesos de 2.6 y 2.7 y los centros reales de los tanques por nivel (módulo de tanques de A4, [13]):
TABLA|Condiciones de carga: desplazamiento, centros, calado y trimado (calculos/agente3/salida_c04/cierre_trim_c04.txt; condiciones_carga_c04.csv)
| Condición | Δ [t] | LCG [m] (Lw) | KG [m] | T medio [m] | LCG − LCB | Asiento | GMt sólido [m] |
|---|---|---|---|---|---|---|---|
| Plena carga (consumibles y residuos 100 %) | 35,23 | 8,18 (0,419) | 1,838 | 0,978 | −1,06 % Lw | 8 cm por popa | 3,00 |
| Salida (consumibles 100 %, residuos 0) | 34,81 | 8,17 (0,419) | 1,853 | 0,972 | −1,13 % Lw | 8,1 cm por popa | 2,98 |
| Media carga (50 %) | 33,08 | 8,41 (0,431) | 1,856 | 0,958 | +0,03 % Lw | ≈ 0 | 2,81 |
| Llegada operativa (comb. 25 %, agua 50 %) | 32,32 | 8,54 (0,438) | 1,864 | 0,951 | +0,67 % Lw | 4,6 cm por proa | 2,71 |
| Llegada (10 % consumibles, residuos 100 %) | 31,74 | 8,62 (0,442) | 1,878 | 0,946 | +1,05 % Lw | 7,1 cm por proa | 2,64 |

## 2.11 Verificación del calado y del centro de gravedad frente a la carena
**Calado.** El cierre ascendente da Δ = 34,88 t; el casco de la sección 3 desplaza **34,90 t a T = 0,98 m** en agua de mar (diferencia +0,05 %), es decir, el calado obtenido coincide con el calado de diseño. En agua dulce (ρ = 1,000, Río de la Plata aguas arriba de la Recalada) el calado es 0,991 m (+1,1 cm). Con la condición de plena carga y residuos (35,23 t) el calado sube 0,9 cm. El calado total con hélices (cota inferior de la hélice) es 1,15 m, compatible con el canal de acceso (≈ 1,5 m, a confirmar con cartas del SHN). Corrección registrada: en una etapa anterior se midió el francobordo desde un calado total de 1,52–1,58 m; el valor correcto parte de la flotación de casco.
**Centro de gravedad frente a la carena.** A T = 0,98 m: LCB = 8,385 m (0,430 Lw), LCF = 8,057 m, KB = 0,691 m, BMt = 4,002 m, KMt = 4,693 m (sin asiento; 4,834 m en la condición de equilibrio con asiento). El LCG de la salida (8,17 m) queda 0,22 m a popa del LCB (−1,13 % Lw) y el de la llegada 0,21 m a proa (+1,05 % Lw); todas las condiciones caen dentro de ±1,13 % Lw (criterio de proyecto ±1 %, excedido 0,13 % Lw = 2,5 cm de asiento en la salida; se acepta como trimado moderado por popa). El recorrido del LCG por consumo de combustible es de 0,44 m (2,2 % Lw) con los tanques a popa (x = 3,76 m), que no se puede reducir por debajo de ±1,1 % sin llevar combustible a proa.
EQ|22|GM_{t} = KM_{t} − KG = 4,834 − 1,853 = **2,98 m** (salida);   2,64 m (llegada)
La altura estándar del centro de gravedad es KG = 1,853 m en salida (KG/D = 0,76; el valor de A4-08, KG/D = 0,67, fue reemplazado al incorporar el arreglo real: piso de cabina a 3,05 m, mástil y equipo a mayor altura, combustible con VCG 1,44 m). Evolución: 1,65 m (estimación previa, 2.10 de A4-05) → 1,853 m (arreglo final). El GMt resultante (≈ 3 m) es **muy alto**: implica rolido rápido y confort reducido; se trata como resultado preliminar y la estabilidad completa (superficie libre, criterio aplicable, condición de embarco con prácticos en cubierta, +0,3 m de KG [EST]) es de C1. La superficie libre de combustible ocasiona −0,8 cm de GM (despreciable).

## 2.12 Trimado
EQ|23|asiento = Δ·(LCG − LCB) / MTC = 34,81 × (−0,219) / 0,951 = **−8,0 cm** (8,0 cm por popa; calados 1,014 m a popa y 0,930 m a proa)
Para cerrar el trimado se tomaron dos medidas (A3-30): (a) subir el LCB del casco de 0,415 a 0,430 Lw (reajustando la forma, sin cambiar Δ, CB ni CP apreciablemente) y (b) correr 0,5 m a popa la cabina y todo su grupo (6,35 t: superestructura, habilitación, HVAC, navegación, personas y víveres), a x = 7,5–13,0 m. No se usó lastre ni tanque de trimado. Con ello se pasó de +0,86 % (salida) y +3,13 % Lw (llegada) por proa a −1,13 % y +1,05 % Lw. El método acotado de resistencia (Lk = Lw) hace a la potencia insensible al LCG; la conclusión es válida pero el contraste con Series 62 o Mercier a 12–16 kn queda pendiente.

## 2.13 Valores finales C0 y conciliación entre agentes
La comparación A3–A4 de 12 magnitudes (Δ, T, LCG, KG, asiento por condición) coincide con diferencia 0,000 (`calculos/agente4/cierre_c0/salida/comparacion_A3_A4.csv`). Única diferencia de presentación: el Agente 3 tabula KMt sin asiento (4,693 m) y el Agente 4 con asiento (4,834 m); el GMt (2,98 y 2,64 m) es idéntico y se informa ese. Las dos verificaciones no son independientes en cuanto a datos de entrada (los scripts se importan entre sí) pero sí en la verificación del equilibrio.
TABLA|Resumen de características principales finales
| Variable | Valor | Origen |
|---|---|---|
| LOA / Lw / B / b / D / T | 21,00 / 19,50 / 6,00 / 5,45 / 2,45 / 0,98 m | A3-11, A3-19 |
| Δ / rosca / porte bruto | 34,88 / 29,64 / 5,25 t | A4-08 |
| CB / CP / CM / CWP | 0,337 / 0,711 / 0,474 / 0,752 | A3-30 |
| LCB / LCF | 8,385 m (0,430 Lw) / 8,057 m (0,413 Lw) | A3-30 |
| KB / BMt / KMt / KG / GMt | 0,691 / 4,002 / 4,693 / 1,853 / 2,98 m | A3-30, A4-20 |
| PE / R a 21 kn | 446 kW / 41,3 kN | A4-13 |
| MCR / V al 90 % MCR | 2 × 519 = 1 038 kW / 23,1 kn | A4-10 |
| Combustible útil / consumo | 4 083 L (3,47 t) / 11,1 L/MN | A4-11 |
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
| Referencias para coeficientes | longitud 19,50 m (Lpp); calado de diseño 0,98 m; densidad 1,025 (mar) y 1,000 (dulce); coeficientes sobre Lw y bwl |
EQ|24|L_{reglas} = 0,96 · L_{85} = 0,96 × 20,40 = **19,58 m**   (L_{85}: eslora en la flotación al 85 % de D, z = 2,083 m)
Estas referencias son las que se cargarán en *Data > Frame of Reference* y *Data > Coefficients* de Maxsurf Modeler; la intersección de la roda con la flotación de diseño define la perpendicular de proa y el espejo, la de popa, según la consigna.

## 3.2 Descripción de las formas
Casco monocasco de pantoques duros en V, de aluminio, con cubierta corrida sin borda. **Curvas guía:** quilla/roda con 0,34 m de elevación (rocker) en el espejo, recta hasta x ≈ 7 m y luego ascendente hasta Ppr, con caída de roda de unos 23°; pantoque en planta con máximo de 2,725 m de semimanga (b = 5,45 m), que se cierra hacia proa desde 0,30 Lw; pantoque en altura derivado del deadrise (zc = zk + hc·tanβ), de modo que la geometría es consistente. **Deadrise** β: 16° en el espejo, 18° a 0,25 Lw, 19,1° en el CG, 20° en la sección media, 27° a 0,75 Lw, 38° a 0,95 Lw y 43° en Ppr (48° en la roda). **Cubierta:** trancanil con arrufo (2,55 m en el espejo, 2,45 m mínimo en x = 9,75 m, 3,05 m en Ppr, 3,40 m en la roda), combado 0,06 m, línea de margen continua y sin borda (regala 100 mm). **Sección:** fondo en V y costado con abanico creciente hacia proa; espejo plano inclinado 4°. Cuadernas cada 0,5 m (#0 a #41).
**Restricción de forma y su costo.** Con pantoque paralelo en toda la eslora el volumen sería 44 m³ a T = 0,98 m (Δ ≈ 45 t); para cerrar Δ = 34,9 t fue necesario cerrar el pantoque en planta desde 0,30 Lw y levantar la quilla en el espejo (rocker). Es una solución de ajuste de volumen y no un casco optimizado en resistencia; se debe validar con Savitsky/CFD en C2. La forma es preliminar, de rectas por sección (sin superficie NURBS, spray rails ni skeg); la superficie del DXF es de líneas y se importa a Maxsurf o Rhino como curvas para generar la superficie.
FIG|calculos/agente3/salida_c03/plano_lineas_c03.png|12.5|Plano de cuadernas, perfil y planta del casco (figura de verificación del modelo; los planos formales en DXF/PDF están en entregables/C0/planos/). Fuente: calculos/agente3/salida_c03.

## 3.3 Hidrostáticas
A la flotación de diseño (T = 0,98 m, ρ = 1,025, asiento 0, sin apéndices) se obtienen: ∇ = 34,03 m³, Δ = 34,88 t (la cifra de 34,90 t corresponde a la versión previa con LCB 0,415 Lw), LCB = 8,385 m, KB = 0,691 m, BMt = 4,002 m, KMt = 4,693 m, Awp = 77,6 m², LCF = 8,057 m, TPC = 0,795 t/cm, MTC = 0,951 t·m/cm, superficie mojada 84,1 m² (sin espejo). Con escora a ∇ constante de 5/10/20°, el calado en crujía es 0,968/0,934/0,810 m. El volumen de los apéndices (skeg, bocinas, timones; 0,3–0,5 m³ [EST]) no está incluido: bajaría el calado 0,5–1,5 cm (se evalúa en C1). La tabla completa por calado figura en el Anexo B.
FIG|calculos/agente3/salida_c03/curvas_hidrostaticas_c03.png|13|Curvas hidrostáticas (T = 0,30 a 1,40 m, agua de mar). Fuente: calculos/agente3/salida_c03/hidrostaticas_mar_1025.csv.

## 3.4 Comparación con los objetivos
TABLA|Forma lograda contra objetivos de la sección 2
| Magnitud | Objetivo (cierre por pesos) | Forma lograda | Diferencia |
|---|---|---|---|
| Δ a T = 0,98 m | 34,88 t | 34,88 t | ≈ 0 % |
| LCB | 0,430 Lw (ajuste de trimado) | 0,430 Lw (8,385 m) | 0 |
| T de casco | 0,98 m (mar) | 0,98 m | 0 |
| Lw/∇^{1/3} | > 4,2 | 6,02 | cumple |
| Lw/b | 3 a 5 | 3,69 (bwl) / 3,58 (b) | cumple |
| fb en Ppr a media carga | ≥ 1 692 mm | 2 095 mm | cumple |
| Cubierta continua sin borda | sí | sí (regala 100 mm) | cumple |
| Verificaciones geométricas | hd ≥ hc, zc ≤ zd, pantoque fuera del agua desde x ≈ 17 m | cumplen | – |
Las referencias del modelo (perpendiculares, línea base, longitud de coeficientes) son las mismas de la sección 2, de modo que los coeficientes y posiciones de centros son compatibles con los de C0, como exige la consigna.
PLANOS|*lineas*.png|Plano de líneas (formal, entregables/C0/planos)

# 4. Arreglo general

## 4.1 Disposición general, niveles y subdivisión
El arreglo se basa en el Modelo 1 (cabina única, motores en sala central, auxiliares y gobierno a popa) con la cabina desplazada hacia proa para liberar la cubierta de popa de embarco y permitir la extracción de motores por escotillas de cubierta como en el Modelo 3. Quedan una cubierta de embarco de popa de 42 m² (8 m de largo) y una de proa de 22,6 m², ambas corridas y sin borda.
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
| E2 auxiliares y combustible | 2,0–5,5 | 0,90 | tanques laterales de combustible (y = ±1,95…3,20 m), grupo electrógeno, 4 baterías fuera del local del motor (4.9.7), tableros, aceite, CO₂ |
| E3 sala de máquinas | 5,5–10,0 | 0,70 | 2 motores (x 6,0–8,5 m, y = ±1,10 m), pasillo central 1,1 m, 1,5 m libres a proa de los motores |
| E4 servicios (bajo cabina) | 10,0–14,0 | 0,70 | agua dulce, aguas negras y grises, pañol de repuestos, achique |
| E5 pañol de proa | 14,0–18,0 | 1,00 | estachas, defensas, repuestos |
| E6 pique y caja de cadenas | 18,0–20,89 | 1,40 | caja de cadenas (molinete en cubierta x = 19,3 m), pique de colisión |
| Cabina/timonera | 7,5–13,0 | 3,05 | piso único, cielorraso 5,05 m, altura libre 2,00 m, techo 5,15 m |
**Niveles de piso:** plan de sala de máquinas z = 0,70 m (sentina bajo plancha); locales de popa 0,90–1,00 m; cubierta principal corrida z = 2,45–3,05 m (según arrufo); piso único de cabina/timonera z = 3,05 m, con un umbral ≥ 0,47 m sobre cubierta (el art. 4.5 exige 450 mm para el Río de la Plata exterior y navegación marítima; la puerta de popa admite −50 mm); cubierta de señales z = 5,15 m; mástil abatible hasta 8,15 m [EST]. El piso elevado de cabina sube el KG (+0,19 m) y se señala como tema para C1 (alternativa: reducir el umbral por convenio con la Prefectura).
**Cabina y timonera:** x = 7,5–13,0 m (5,5 m), manga exterior 3,2 m, 11 butacas de 450 × 620 mm (8 prácticos P1–P8 en dos filas de 4: 2 + pasillo + 2; 3 tripulantes T1–T3 en la fila delantera) con paso de 1,02 m (620 mm de ocupación + 400 mm entre personas). Pasillo central 0,70 m = ancho de puertas; pasillo transversal 0,76 m; entre tripulantes 0,60 m. Salidas: puerta de popa en crujía (0,70 m), dos puertas laterales a proa de las butacas (0,70 × 1,85 m, x = 11,05 m) y escotilla de techo de 0,275 m². Inodoro y lavabo en el vestíbulo de cabina (babor) y pañol de chalecos a estribor.
**Visibilidad (4.6.1):** patrón en estrado de 0,30 m, ojos a z = 4,60 m; altura mínima visible sobre cubierta a proa 0,62 m en x = 14 m y a popa 1,36 m en x = 7 m; se ven cabeza y torso de las personas en toda el área de embarco, reforzado con cámara de popa y ventanas laterales bajas (cálculo geométrico simple, no ensayo). **Puesto de reunión:** 3,90 m² a babor (x = 14–16 m), junto a la balsa de 12 personas con zafa hidrostática, a ≥ 5,5 m de los motores y tanques (4.6.2.10).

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
**Verificación de volúmenes:** el combustible geométrico de 4 362 L cabe en las zonas reservadas (4,52 m³, margen 3,6 %) y supera los 4 298 L de tanque de A4-11; el agua dulce (200 L) y las aguas residuales cubren 24 h para 11 personas. **Disposición y material:** combustible lejos del alojamiento, en E2 a popa de la cabina (criterio de 4.8.3 aunque formalmente aplica a combustibles con punto de inflamación < 60 °C); cofferdams de 0,5 m contra BH1 y BH2; tanques de combustible integrales de aluminio 5083-H116 (4.8.2.4: integrados a la estructura, puesta a masa ≥ 2,5 mm²), rompeolas cada ≤ 1,0 m, pozo de purga, venteo a cubierta abierta ≥ 0,75 m [práctica, sin fuente en `fuentes/`] y llenado en cubierta de popa a cada banda. Agua dulce, negras y grises: tanques independientes de polietileno rotomoldeado (agua dulce también posible en inox 316L); aceite: cajas independientes de aluminio; sentinas: pozo integral. **Simetría:** con un tanque al 10 % y el otro al 100 % la escora es +2,3°, por lo que el sistema de combustible debe llevar bomba de trasiego y válvula de cruce (C5). **Superficie libre:** suma máxima de ρ·I_{T} = 0,29 t·m, equivalente a −0,8 cm de GMt. **Permeabilidades** (práctica SOLAS II-1 / HSC [EST, sin verificar]): tanques llenos 0, vacíos 0,95; sala de máquinas 0,85; acomodación 0,95; pañoles 0,60.
El volumen de los espacios hasta cubierta (con permeabilidades [EST]) es: E1 20,8 m³; E2 38,0 m³; E3 48,9 m³; E4 39,9 m³; E5 29,0 m³; E6 6,7 m³ (`espacios_A4.csv`). Las tablas de sondaje (21 niveles por tanque: volumen, LCG, TCG, VCG, I_{T}, momento de superficie libre) están en `calculos/agente4/tanques/salida/tabla_<TANQUE>.csv`.

## 4.3 Verificación normativa del arreglo
El checklist completo de 50 filas del Agente 4 (`calculos/agente4/cierre_c0/salida/checklist_C044_final.csv`) arroja 25 requisitos cumplidos, 0 incumplidos y 25 por verificar en etapas posteriores (C3–C5); el Agente 3 verifica 21 medidas geométricas con 20 cumplidas y 1 riesgo de C2 (cobertura de hélice). Se resume por artículo:
TABLA|Checklist de verificación de la Ordenanza 4-17 sobre el arreglo (resumen)
| Art. | Requisito | Valor de diseño | Estado |
|---|---|---|---|
| 4.4.1 / 4.4.4 | Cubierta de embarco continua, sin borda, regala ≤ 150 mm | continua; regala 100 mm | cumple |
| 4.4.2.3 | Pasillos ≥ 700 mm a ambas bandas | 1,23 m libres | cumple |
| 4.4.3 | Barandas ≥ 900 mm y ≤ 1,5 m del trancanil | 0,90 m | cumple |
| 4.4.2.1 / 4.5 | Sin obstáculos en zona de circulación; tapas enrasadas estancas; brazolas ≥ 450 mm | brazolas de 450 mm en la cubierta de popa (E1, E2, E5, motores) | a aclarar con la Prefectura (conflicto 4.4.2.1 vs 4.5) |
| 4.5 | Puertas exteriores ≥ 600 mm; umbral ≥ 450 mm | 0,70 m; 0,47 m | cumple |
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
| 4.9.1 / 4.9.4 / 4.9.7 | 2 baterías por motor; alternador por motor; baterías aisladas | 4 baterías en E2 fuera del local del motor; 1 alternador/motor | cumple |
| 4.10 | 2 timones telecomandados; diámetro táctico ≤ 3 L | 2 timones, 2 circuitos hidráulicos | cumple el diseño; diámetro táctico en C2 |
| Agregado 3 | Balsa 100 %, chalecos 100 %, 4 aros, recuperación de hombre al agua | balsa de 12 personas; 12 chalecos; 4 aros | cumple el diseño; ubicaciones detalladas en C4 |
| Mamparo de colisión | 0,05–0,08 Lw desde Ppr (analogía SOLAS) | 0,077 Lw | cumple [EST] |
| Cobertura de hélice | ≥ 0,5 D deseable (práctica, sin fuente) | 0,30 m = 0,36 D | **riesgo de ventilación, C2** |

## 4.4 Accesos y mantenimiento
**Sala de máquinas:** pasillo central de 1,10 m entre motores (la versión previa de 1,8 m se corrigió al acercar los motores a crujía por la altura del cárter), 1,5 m libres a proa de reductores y motores hasta BH3 para filtros y bombas, y ≥ 0,5 m hasta el casco en la zona del cárter (con bancadas). Extracción de motores por escotillas enrasadas de cubierta de 1,9 m (x 5,6–7,4 m) para conjuntos de 2,5 m: extracción inclinada, a verificar con el fabricante (alternativa: panel desmontable en el mamparo de cabina). Acceso desde cabina por escalera inclinada a 50° (peldaños de 0,25 m) con escotilla abisagrada en el pasillo central.
**Tanques:** inspección y bocas de hombre (óvalo ≥ 380 × 530 mm) por la escotilla de E2 en cubierta (x = 4,2 m, brazola 450 mm) y pasillo central de 0,70 m en el piso z = 0,90 m; los tanques de combustible de 1,95 m de alto dejan 0,5 m a cubierta para ventilas y tuberías. Los tanques de E4 se inspeccionan desde el pañol/escotilla del piso de cabina. Escala humana para los planos: persona de pie 1,75 m y sentada con ojos a 1,25 m; ≈ 1,75 m libres entre plan (0,70 m) y cubierta (2,45 m) en la sala de máquinas.
PLANOS|*arreglo*.png|Plano de arreglo general (formal, entregables/C0/planos)

# 5. Conclusiones y temas abiertos para C1 a C5
**Conclusiones.** (a) El perfil operacional (Bahía Blanca más Río de la Plata) fija LOA = 21 m por el Agregado 2; se parte del Modelo 1 (ORC 181) escalado, con aluminio y dos motores de ≈ 520 kW. (b) El cierre ascendente por pesos da Δ = 34,88 t (rosca 29,64 t + porte bruto 5,25 t), que coincide con la carena a T = 0,98 m. (c) 2 × 519 kW dan 21 kn al 78 % de MCR y 23,1 kn al 90 %. (d) El combustible útil de 4 083 L da 369 MN a 21 kn (300 MN + 20 % de reserva). (e) Las verificaciones de las dimensiones (4.3.1, 4.3.3, 4.11, Agregado 2) y del arreglo cumplen, con las excepciones enumeradas. (f) Las condiciones de carga cierran dentro de ±1,13 % Lw de trimado.
**Temas abiertos (con responsable de etapa):**
- C1 (estabilidad): GMt de ≈ 3 m (rolido rápido, confort); superficie libre, condición de embarco con prácticos en cubierta (+0,3 m de KG [EST]), criterio de estabilidad aplicable (no hay fuente en `fuentes/`), volumen de apéndices (0,3–0,5 m³), piso de cabina elevado por el umbral de 450 mm, escora por consumo desigual de combustible (+2,3° con un tanque al 10 %).
- C2 (propulsión): resistencia con ensayo o CFD (incertidumbre ±20–30 %; Series 62/Compton/Mercier a 12–16 kn); diseño de hélice (η_{o} 0,58 contra objetivo 0,62), cobertura de hélice 0,36 D con riesgo de ventilación (evaluar túneles o mayor inmersión), diámetro táctico ≤ 3 L (4.10), ficha del reductor angular ZF 665 (descenso del eje 0,22 m y ηG [EST]) y del motor (altura cigüeñal–cárter 0,55 m [EST]), tramo de eje expuesto de ≈ 2,5 m.
- C3 (estructura): escantillonado según reglas de clasificación (BV/ABS/DNV HSC, aleaciones 5083/6082 sin fuente verificada), bancadas en el fondo para el cárter, refuerzos de los tanques integrales, resistencia de puertas, rocker y cierre de pantoque como soluciones de volumen.
- C4 (seguridad): evacuación en ≤ 3 min, extinción fija, detección, equipos del Agregado 3, fondeo y amarre, prueba de la interpretación de brazolas de 450 mm contra 4.4.2.1 y de 4.8.3 por analogía (consultar a la Prefectura), altura de escala de práctico en la roda de 3,05–3,40 m.
- C5 (sistemas): sistema de combustible con trasiego y cruce, alimentación sin tanque de servicio, instrumentos 4.7.2, instalación eléctrica y baterías (cajas ventiladas), ventilación de la sala de máquinas.
- Operación: distancias de Bahía Blanca estimadas (sin carta del SHN en `fuentes/`); decisión de la alumna sobre el traslado a la Recalada (≈ 350 MN: escala de reabastecimiento o tanque ≈ +15 %, 4 950 L; la zona de tanques lo admite justo); estadística de olas y corrientes de Bahía Blanca; confirmación de Puerto Rosales o Ing. White como puerto de asiento.
- Riesgos de peso: rosca +10 % ⇒ Δ = 38,7 t y MCR 1 159 kW (2 × 580–600 kW).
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
Tabla hidrostática del casco final, agua de mar (ρ = 1,025), asiento 0, sin apéndices. Archivo completo cada 0,05 m: `calculos/agente3/salida_c03/hidrostaticas_mar_1025.csv` (y agua dulce en `hidrostaticas_dulce_1000.csv`). Para T < 0,6 m la flotación pierde la popa (rocker) y Lwl < Lw. Los valores de diseño a T = 0,98 m son los de 3.3.
TABLA|Hidrostáticas por calado (valores de diseño a T = 0,98 m, interpolables entre 0,95 y 1,00 m)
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
| 1,00 | 35,60 | 36,49 | 8,37 | 0,704 | 78,8 | 8,03 | 4,71 | 52,7 | 0,808 | 0,972 | 0,338 | 0,714 | 0,474 | 0,749 |
| 1,10 | 43,70 | 44,79 | 8,30 | 0,768 | 82,3 | 8,02 | 4,44 | 46,4 | 0,844 | 1,048 | 0,368 | 0,731 | 0,504 | 0,763 |
| 1,20 | 52,01 | 53,31 | 8,26 | 0,829 | 84,0 | 8,11 | 4,03 | 40,7 | 0,861 | 1,090 | 0,397 | 0,745 | 0,533 | 0,769 |
| 1,30 | 60,49 | 62,00 | 8,25 | 0,888 | 85,6 | 8,20 | 3,76 | 36,4 | 0,878 | 1,128 | 0,421 | 0,756 | 0,557 | 0,776 |
| 1,40 | 69,14 | 70,87 | 8,25 | 0,946 | 87,3 | 8,28 | 3,56 | 33,0 | 0,895 | 1,165 | 0,443 | 0,765 | 0,579 | 0,783 |

# Anexo C. Reproducción de los cálculos y del informe
Cálculo del casco: `cd calculos/agente3 && python3 c03_ajuste.py 0.43 && python3 c03_genera.py`; arreglo, trimado y valores finales: `python3 c04_arreglo.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c04_valores_finales.py`. Tanques y checklist: `cd calculos/agente4/tanques && python3 run_tanques.py && python3 cierre_tanques.py && python3 checklist_c044.py`; `cd ../cierre_c0 && python3 cierre_c0_final.py`. Informe: `python3 entregables/C0/scripts/genera_informe_c0.py` (genera `informe_C0.docx` desde `informe_C0.md`).
