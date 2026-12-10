CARATULA|Alumna / grupo: [completar]|Docente / cátedra: [completar]|Fecha de entrega: [completar]|Legajo: [completar]|Autoría: [completar: nombre de la alumna]|Base: C0 v14 con cierres C4 v3.1 y C5 v2 (A3-232…244, ratificado con A4-224…242); cifras desde `valores_canonicos_C5.md` (v2, 2026-12-10) y A3-242/243|Estado: propuesta preliminar (versión C5 v2, 2026-12-10), con decisiones abiertas para la alumna (sección 11) y pendientes [NV] declarados (sección 12)

# Índice

INDICE

# Simbología y unidades

Se emplea el Sistema Internacional (presiones en kPa; 100 kPa = 1 bar). Ejes: x desde el espejo (+ proa), y positivo a estribor (− babor), z desde la línea base. «HSC 10.3.5» es el Código NGV/HSC 2000 (texto local, capítulo y párrafo); «Ord. 4-17 4.7.1» es la Ordenanza 4-17 de la PNA; «ABS HSC» es la regla ABS para naves de alta velocidad (en el repositorio solo está la Parte 3).

TABLA|Simbología utilizada en el informe
| Símbolo | Descripción | Unidad |
|---|---|---|
| P, MCR | potencia al freno del motor (551 kW a 1 900 rpm, régimen 2 del D16 MH) | kW |
| sfoc | consumo específico de combustible (0,215 kg/kWh adoptado) | kg/kWh |
| ρ_{c}, ρ_{m}, ρ_{a} | densidad del combustible (0,85), del agua de mar (1 025) y del aceite (0,88) | kg/L, kg/m^{3} |
| Q | caudal | L/h, m^{3}/h, L/min |
| d, DI, DN | diámetro, diámetro interior y diámetro nominal de la tubería | mm |
| v | velocidad del fluido | m/s |
| Δp | pérdida de presión o depresión | kPa |
| Q_{c} | calor cedido al agua de mar por motor | kW |
| ΔT | salto de temperatura | K |
| f_{q} | factor de incertidumbre del calor (0,75 a 1,25) | – |
| L, B, D | eslora de reglas (19,5 m), manga (6,00 m) y puntal (2,45 m) | m |
| BA1…BA4 | bombas de achique: BA1/BA2 por toma de fuerza; BA3 eléctrica de emergencia e incendio; BA4 de servicio con separador | – |
| VF, SC, ST | válvula de fondo, cajón de mar y colador | – |
| NRV | válvula de retención de cierre positivo | – |
| VA-1 | válvula aisladora del colector de incendio, sobre cubierta | – |
| H1…H3 | hidrantes | – |
| TF_E, TF_B | tanques de combustible de estribor y de babor (2 × 2 157 L útiles) | L |
| E1…E6, BH1…BH5 | espacios y mamparos estancos del arreglo general de C0 | – |
| Δ, LCG, KG, GMc | desplazamiento, centro de gravedad longitudinal y vertical, altura metacéntrica corregida | t, m |
| [NV], [EST], [REF] | no verificado en el repositorio; estimado (±30 %); referencia / orden de magnitud | – |

# Resumen

Este informe es la memoria técnica de los **sistemas auxiliares de máquinas** de la lancha de prácticos (L_{OA} 21,00 m, Δ 34,404 t, 2 × Volvo Penta D16 MH 551 kW a 1 900 rpm con inversores ZF 2050 A, hélice de paso fijo, 8 prácticos + 3 tripulantes, 21 kn, 300 MN). Contiene el esquema funcional de combustible, refrigeración, lubricación y achique/lastre/incendio (planos C5_01 a C5_04), la verificación de diámetros y caudales con fórmulas numeradas, las normas aplicadas y cómo se implementaron, y el efecto sobre pesos, estabilidad y autonomía. Las cifras son las canónicas de `valores_canonicos_C5.md` v2 (A4) y de A3-242/243. Resultados principales:

- **Combustible.** Consumo de **139,4 L/h por motor** al MCR y **248 L/h = 11,80 L/MN** a 21 kn [REF]. Autonomía: **4 249 L necesarios con reserva del 20 % contra 4 315 L útiles (+1,6 %)**, es decir 366 MN totales y 305 MN con reserva [REF / orden de magnitud]. No hay motor auxiliar ni grupo electrógeno: el «auxiliar» son los dos alternadores 24 V/110 A. Los dos tanques integrales de C0 hacen de almacenamiento y servicio, sin tanque diario; 4 válvulas de cierre rápido con mando desde cubierta (HSC 7.5.3).
- **Refrigeración.** Circuito cerrado agua-glicol 50 % en cada motor, refrigerado por **agua de mar abierta**: **375 kW por motor [EST ±25 %]**, **51,5 m^{3}/h por motor** de diseño, tuberías **DI 102 mm a 1,75 m/s**, dos cajones de mar con válvula de fondo en línea, y **tres descargas por el espejo** (2 × DN100 + 1 × DN65) con retención de cierre positivo (Ord. 5/03 Ap. I 1.3.13 a).
- **Lubricación.** Cárter de 50 + 8 L por motor y 20 L por reductor [EST; fichas NV]; primera carga 156 L = 137 kg; reserva limpia de 118 L (un recambio de un motor y su reductor = 59 %); descarga de aceite usado a tierra.
- **Achique.** Colector **DN50** (46,6 mm según HSC 10.3.6) con BA1/BA2 de 25 m^{3}/h nominales por toma de fuerza (≈ 20 m^{3}/h reales por DN50, ≥ 14,1 m^{3}/h exigidos), aspiración de emergencia a la bomba de mar (10.3.8) y BA4 con separador de 15 ppm. **Lastre: no aplica.**
- **Incendio.** Colector DN65 sobre cubierta con 3 hidrantes y válvula aisladora VA-1 fuera del espacio de máquinas; BA1/BA2 no bastan por sí solas (HSC 7.7.5.1-.2: dos bombas independientes de 25 m^{3}/h, ninguna dentro del mismo compartimiento): se agrega **BA3 de 25 m^{3}/h, eléctrica 24 V en E1, con banco dedicado de 2 × 12 V 150 Ah**.
- **Escape de gases** (faltaba en C0/C1): escape húmedo DN250 por motor, boca en cuello de ganso a z 2,90 m.
- **Efecto global.** Peso neto de C5: **+797 kg sin escape y +997 kg con escape** [EST ±30 %]; acumulado C4 + C5 **+2 039 kg = 55 % del margen de 3,73 t**; quedan **1,69 t = 6,8 % de la rosca** (el criterio interno del 15 % **ya no se cumple**, decide la alumna). LCG 8,176 → **8,099 m**, KG 1,768 → **1,796 m**, asiento 9,9 → **12,9 cm por popa** (límite 17 cm), GMc de C1 **2,907 m**; K1–K9 cumplen en las 18 condiciones (168 criterios, 0 incumplimientos; mínimo GMc 2,447 m en E3-C5).
- **Decisiones abiertas para la alumna:** opción de BA3, colector de incendio sobre cubierta, altura de boca y silenciador del escape, margen del 15 % incumplido y acceso a gatas bajo el escape (sección 11). **Pendientes [NV]:** Ord. 1/20, 3/05 y 8/99, MARPOL, ABS HSC Parte 4, ISO 15540/15541, fichas del D16 MH y ZF 2050 A y simbología de cátedra (sección 12).
- **Planos:** C5_01 combustible, C5_02 refrigeración, C5_03 lubricación, C5_04 achique, lastre e incendio (`.dxf`, `.pdf`, `.png`).

# 1. Alcance, método y fuentes

## 1.1 Objeto

- Diseñar el esquema funcional de los servicios auxiliares de los motores principales y auxiliares: combustible, refrigeración, lubricación y achique, lastre e incendio (objetivo 1 de la consigna C5).
- Verificar que satisfagan los requerimientos reglamentarios y las recomendaciones del fabricante, y que resulten adecuados al tipo y servicio del buque (objetivo 2).
- Entregar un plano por sistema con arreglo de tanques y espacios, componentes, sentido de flujo, simbología, lista de símbolos con características y notas de instalación (resultado 2), y esta memoria técnica con las normas, el funcionamiento de los componentes, las especificaciones de fábrica y el cálculo de verificación (resultado 3).

## 1.2 Normas aplicadas y cómo se implementaron

La consigna pide las Ordenanzas 1/20, 3/05 y 8/99, las reglas de descargas bajo la cubierta de francobordo y de hidrocarburos, y «una regla de construcción a elección». Se adoptó como regla el **Código NGV/HSC 2000** (texto local en español, capítulos 7 y 10), por analogía, y ABS HSC como referencia complementaria; la lancha no es nave HSC certificada (OM 3/79, F42). **Las Ordenanzas 1/20, 3/05 y 8/99 y MARPOL no están en el repositorio: son [NV]** y figuran como pendientes (sección 12); nada de lo que sigue las da por leídas.

TABLA#t12|Normas aplicadas y su implementación en el proyecto
| Norma | Disposición (texto local [V-local] salvo indicación) | Cómo se implementó |
|---|---|---|
| Código NGV/HSC 2000, 7.5.3 y 10.2.4 | válvulas de cierre rápido en los tanques de combustible, cerrables desde fuera del espacio; conexiones por la tapa; sondeos y venteos a lugar seguro | 4 válvulas en la tapa de los tanques con mando por cable desde cubierta de popa y pulsador en timonera; sin conexiones bajo el nivel; sondeo por transmisor hidrostático (secciones 3.2 y 3.4) |
| HSC 7.5.2, 7.5.4, 10.2.2, 10.2.4.9 | materiales de tuberías de combustible y aceite, flexibles aprobados solo al motor, pantallas contra chorros | inox 316L Ø22×2 y Ø20×2, flexibles solo al motor, bandejas de goteo |
| HSC 10.2.5 | tanques de aceite < 500 L sin válvulas remotas; ventilación del cárter | tanques de aceite limpio y sucio de 120 L sin válvulas remotas |
| HSC 10.3.5, 10.3.6, 10.3.7, 10.3.8, 10.3.12, 10.3.14, 10.3.15 | caudal mínimo de bombas de achique (v ≥ 2 m/s en el colector), diámetro del colector, ramales con colador y retención, aspiración de emergencia, alarmas de nivel | colector DN50 (EQ 12 y 13), ramales DI 25–40, aspiración de emergencia a la bomba de mar de cada motor, 8 flotadores de sentina con panel (sección 6) |
| HSC 10.3.9 | válvula de fondo accesible con husillo hasta el piso | válvula de fondo en línea con eje horizontal y vástago al piso (sección 4.3) |
| HSC 10.4 | lastre: solo regula las naves que lo tienen | no aplica (sección 6.5) |
| HSC 7.7.5.1-.3 | ≥ 2 bombas de incendio independientes de ≥ 25 m^{3}/h; un incendio no debe dejarlas todas fuera; válvulas aisladoras fuera del espacio de máquinas | BA1/BA2 por toma de fuerza más BA3 eléctrica en E1; colector sobre cubierta con VA-1 (sección 6.6) |
| Ord. 5/03 Ap. I 1.3.13 a (F40) | toda descarga que atraviese el casco desde espacios bajo la cubierta de trabajo lleva retención automática con medio seguro de cierre accionable desde lugar accesible | las 3 descargas del espejo llevan retención de cierre positivo con indicador y chapaleta; las válvulas de fondo y descarga son de bronce |
| Ord. 4-17 4.7.1-4.7.2 y 4.9.4 | alarmas visuales y sonoras de baja presión de aceite y alta temperatura de refrigeración en timonera y sala de máquinas; instrumentos; alimentación eléctrica | alarmas e instrumentos en E3 y timonera; verificación de cargas del alternador (sección 8.4) |
| Ord. 4-17 4.8 | requisitos para combustibles con punto de inflamación < 60 °C | **no aplica**: el combustible es gasoil (PI > 60 °C), lo que además permite no calefaccionar ni separar |
| Ord. 3/79 | normas de navegación para embarcaciones de alta velocidad | se leyó el texto local (F42): no contiene requisitos de sistemas auxiliares; solo clasifica a la lancha como de alta velocidad y fundamenta el uso de la regla NGV/HSC |
| Ord. 7/94 3.6 | caja de cadenas con medios de drenaje; fuera del pique no puede drenar a espacios bajo cubierta | drenaje por gravedad al mar con retención desde la caja de cadenas (se achica solo el pique, por gravedad y bomba manual) |
| Ord. 3/18 8.11.4.1 b | el ejercicio de incendio exige poner en marcha una bomba usando por lo menos dos chorros | dos hidrantes simultáneos de 12,5 m^{3}/h cada uno (25 m^{3}/h) por el colector de cubierta |
| ABS HSC Parte 3 (texto local); Parte 4 | Parte 4 (tuberías, bombas, sentinas, combustible) [NV] | no se pudo contrastar: pendiente (sección 12) |

## 1.3 Fuentes de verdad y método

- Cifras canónicas: `calculos/agente4/c5_salida/valores_canonicos_C5.md` v2 (A4, ronda 2) y decisiones A3-232…244 / A4-224…242 con el protocolo de debate A3–A4 de CLAUDE.md. Lo marcado «acordada» fue ratificado por ambos; lo «propuesta» espera a la otra parte o a la alumna.
- Cálculos reproducibles en `calculos/agente4/c5_salida/` (`c5_01` a `c5_06`, `c5_r2_01` a `c5_r2_03`, `c5_k1k9_v2`) y en `calculos/agente3/salida_c5/` (`c5_242_revision`, `c5_242_k1k9`, rutas, penetraciones, ítems de peso). Se copian a `modelo/` del entregable.
- **No se usa ninguna regresión** (R² n/a). Las fórmulas son normativas (HSC) o de hidráulica y termodinámica elementales. Las cifras con incertidumbre del orden de ±30 % o más (calor cedido, caudales de combustible, escape, pesos) se rotulan [EST] o [REF] y se usan para dimensionar con sensibilidad, no como dato fino.
- **No existen fichas del D16 MH ni del ZF 2050 A en `fuentes/`.** La web (2026-12-10) dio solo consumo específico 196–215 g/kWh, poder calorífico 42 700 kJ/kg, densidad de referencia 840 kg/m^{3} y alternador 24 V/110 A (publicaciones Volvo Penta 47708488 y 47706705). Todo lo que depende de calor cedido, caudales, volumen de cárter, depresión admisible o toma de fuerza es [NV] o [EST] con sensibilidad.
- Criterios de práctica sin fuente en el repositorio (velocidades máximas por tipo de línea, depresiones admisibles) se rotulan «práctica» y no son requisitos.

## 1.4 Convenciones de estado

- **Acordada:** ratificada por A3 y A4. **Propuesta:** a ratificar. **Condicionada:** depende de una decisión de la alumna o de un dato [NV].
- [NV] no verificado en el repositorio; [EST] ±30 %; [REF] orden de magnitud o límite de rango, no valor adoptado.

# 2. Servicio del buque y requerimientos del fabricante

## 2.1 Servicio

- Lancha de prácticos de aluminio, LOA 21,00 m, B 6,00 m, D 2,45 m, planeo con túnel de hélice, 11 personas, que opera en Bahía Blanca y Río de la Plata con salidas de pocas horas y autonomía de proyecto de 300 MN.
- Velocidad de servicio 21 kn con 977 kW al freno (88,7 % de la potencia máxima de 2 × 551 kW) y hélice de paso fijo (C2); la potencia de servicio da el consumo de la sección 3.
- Sin motor auxiliar ni grupo electrógeno (C0-15): dos alternadores de 24 V y 110 A, uno por motor, banco de 200 Ah. Es un buque de pocos espacios: E1 servo, E2 auxiliares y tanques, E3 máquinas, E4 alojamiento, E5 pañol y E6 pique.

## 2.2 Motor y reductor: lo que se sabe y lo que no

- Motores 2 × **Volvo Penta D16 MH**, 551 kW a 1 900 rpm (régimen 2), 6 cilindros en línea de 16 L, sobrealimentados con postenfriador, con circuito cerrado de agua-glicol e intercambiador montado en el motor (configuración estándar [NV]); reductor con ángulo **ZF 2050 A**; 24 V.
- Datos de ficha disponibles: sfoc 196–215 g/kWh, PCI 42 700 kJ/kg, ρ de referencia 840 kg/m^{3}, alternador 24 V/110 A, peso seco 1 750 kg.
- **No disponibles [NV]:** calor cedido (camisa, aceite, postenfriador), caudal y altura de la bomba de agua de mar, caudal de alimentación y retorno de combustible, depresión máxima y temperatura máxima de combustible, volumen de cárter y de refrigerante, toma de fuerza (par), contrapresión máxima de escape y temperatura del gas, volumen de aceite y enfriador del ZF 2050 A. Se estiman con el criterio rotulado en cada sección y se pidió la guía de instalación al Agente 2.

# 3. C5.1 Sistema de combustible

## 3.1 Descripción y funcionamiento

- **Almacenamiento:** los dos tanques integrales de C0, TF_E y TF_B, de **2 157 L útiles cada uno** (4 315 L), uno por banda en E2; hacen de almacenamiento y de servicio: **no hay tanque diario** porque el gasoil (PI > 60 °C) no necesita calefacción ni separador (HSC 7.5.3 habla de tanques de almacenamiento, decantación o uso diario, pero no obliga a uno de servicio) [propuesta].
- **Alimentación:** cada motor aspira de su banda a través de un **prefiltro/separador de agua duplex** conmutable (10–30 µm, ≥ 900 L/h) en E2 y de un filtro fino del motor; el manifold de E2 tiene por motor un selector de 3 vías en la aspiración acoplado mecánicamente a otro en el retorno: el motor siempre devuelve al tanque del que aspira, con aspiración propia o cruzada.
- **Retorno:** el exceso de la bomba del motor vuelve al tanque a 100 mm bajo la tapa, sin tubo sumergido. Sin enfriador de combustible; **se prohíbe la alimentación cruzada prolongada** (dos motores en un tanque calientan el combustible hasta ~62 °C).
- **Trasiego:** bomba de engranajes 24 V de 30 L/min para recuperar el balance de las bandas tras operar con un solo motor.
- **Llenado y venteo:** llenado DN50 por banda en **x 3,50, |y| 1,95, z 2,935** (brazola 0,45 m) y venteo/rebose DN65 en **x 4,20, |y| 1,95, z 3,077** (brazola 0,60 m): son las posiciones de C1 (A3-134; A4-235 retiró las de A4-226, que eran un error). Alarma de nivel al 95 %.
- **Seguridad:** 4 válvulas de cierre rápido (suministro y retorno de cada tanque) en la tapa, con mando por cable a una caja en cubierta de popa (x ≈ 5,6) y pulsador de «parada de emergencia de combustible» en timonera (HSC 7.5.3, 10.2.4.5). Todas las conexiones salen por la tapa: aspiración a 25 mm del fondo, sin conexión en el fondo del casco; purga de lodos con bomba manual.
- **Auxiliares:** no hay motor auxiliar; el consumo de los alternadores (1,9 kW + 0,08 kW) suma **0,7 L/h (+0,28 %)** al de propulsión.

## 3.2 Verificación de consumo y autonomía

El consumo de cada motor al MCR (régimen 2) se obtiene del sfoc adoptado:

EQ|1|Q_{MCR} = P · sfoc / ρ_{c} = 551 kW · 0,215 kg/kWh / 0,85 kg/L = 139,4 L/h por motor (279 L/h los dos)

A 21 kn la potencia al freno es 977 kW (88,7 % de 1 102 kW, C0 A4-176), con 124 L/h por motor [REF]. Sumando los alternadores (0,69 L/h) y las cargas de C5 (0,05 L/h):

EQ|2|Q_{21 kn} = 247,1 + 0,69 + 0,05 = 247,9 L/h = 247,9 / 21 = 11,80 L/MN

EQ|3|V_{nec} = 11,803 L/MN · 300 MN = 3 541 L;  con reserva del 20 %: 3 541 · 1,20 = 4 249 L ≤ 4 315 L útiles  (margen +66 L = +1,6 %)

EQ|4|Autonomía = 4 315 / 11,803 = 366 MN totales;  con reserva del 20 %: 366 / 1,20 = 305 MN

**[REF / orden de magnitud]:** el resultado depende de la propulsión de C2/C4 (±20–30 %) y el margen de +1,6 % está dentro de esa incertidumbre; con la densidad de referencia de la ficha (0,84 kg/L en lugar de 0,85) el consumo sería 250,8 L/h (11,94 L/MN) y el margen baja a **+0,3 %** (verificación A7, C5-V02); no es un valor adoptado, sino la verificación de que C5 no consume la reserva de la autonomía (C0 daba 367/306 MN).

## 3.3 Diámetros de tubería y depresión

La velocidad se calcula con el caudal de alimentación, que depende de la ficha [NV]; se barren tres valores (×0,5, ×1,0, ×1,5 de 600 L/h por motor):

EQ|5|v = 4 Q / (π · DI^{2}) = 4 · (600/3,6·10^{6}) / (π · 0,018^{2}) = 0,65 m/s  (DI 18 mm; 0,33 a 0,98 m/s con ×0,5 a ×1,5)

Se adopta **tubo inox AISI 316L Ø22×2 (DI 18)**; el criterio de práctica (sin fuente en el repositorio) es aspiración ≤ 1,0 m/s e impulsión/retorno ≤ 1,5 m/s: cumple en todo el barrido. La depresión en la entrada del motor, con prefiltro limpio y sucio, es:

EQ|6|Δp_{ent} = Δp_{línea} + ρ_{c} g h + Δp_{filtro} = 3,6 + 9,7 + 5,0 = 18,3 kPa (limpio);  3,6 + 9,7 + 20,0 = 33,3 kPa (sucio)

Con L = 5,0 m, h = 1,16 m y Re = 2 358 en la línea. El límite de depresión del D16 MH es [NV] (típico de esta clase 0,2–0,4 bar): el prefiltro sucio (0,33 bar) lo roza, por lo que se deja prevista una **elevadora eléctrica de 24 V por línea, que se instala solo si la ficha pide < 0,3 bar** (masa contada).

## 3.4 Retorno, temperatura y trasiego

El retorno de 461 L/h por motor (392 kg/h) con un calentamiento supuesto de 25 K [EST] cede al tanque:

EQ|7|Q_{ret} = ṁ · c_{p} · ΔT = (392/3 600) kg/s · 2,0 kJ/(kg·K) · 25 K = 5,4 kW por tanque

con U de 100 W/m^{2}K en la chapa mojada (2,4 m^{2}) y 25 W/m^{2}K en la seca (2,2 m^{2}), el combustible queda a **+19 K sobre el ambiente (≈ 44 °C a 25 °C)**, y **+37 K (≈ 62 °C)** con dos motores en un tanque: de ahí que no se necesite enfriador y se prohíba la alimentación cruzada prolongada (el límite de temperatura del D16 es [NV]).

El desbalance entre bandas escora el buque; con GMc = 2,82 m:

EQ|8|φ = arctg( M / (Δ · GM_{c}) ) = arctg( 1,71 t·m / (34,4 t · 2,82 m) ) = 1,01°  (desbalance de 0,74 t)

El criterio interno de C0 es ≤ 1°, que equivale a **0,73 t (862 L) de desbalance**. La bomba de trasiego de 30 L/min (1,8 m^{3}/h; tubo Ø28×1,5, DI 25: v = 1,02 m/s, Δp 5,3 kPa en 5 m) mueve 700 L en 23 min; el consumo normal es simétrico.

## 3.5 Llenado, venteo y rebose

El rebose a 250 L/min (falla de la alarma del 95 %) fija la presión sobre la tapa del tanque:

EQ|9|p = Δp_{fricción} + ρ_{c} g (z_{boca} − z_{tapa}) = 2,6 + 10,2 = 12,8 kPa  → columna equivalente sobre la tapa a z = 3,39 m  (venteo DN65, v = 1,22 m/s)

Con DN50 daría 17,2 kPa (z 3,92 m); con limitador de llenado a 125 L/min en DN65 baja a 10,8 kPa (z 3,16 m). Se adopta **DN65** (1,6 veces el llenado). **Pendiente para C3 (A7 C5-V16):** C3 calculó con z_vent = 2,93 m, es decir una altura de proyecto de **2,572 m y no 2,67 m** (2,67 m corresponde a la boca real de 3,077 m); con 3,077 m los paneles del tanque con z_inf ≳ 1,25 m suben ≈ +1 kN/m^{2} (+7 a +14 %) y la tapa pasa de 7,0 a 8,0 kN/m^{2}, sin afectar el espesor gobernante. La presión de prueba **cubre** el rebose: ABS 3-7-1 Tabla 1 exige el mayor entre el tope del rebose (z 3,08 m) y 2,4 m sobre la tapa (z 4,26 m), mayor que la columna de rebose de z 3,39 m. El ángulo de inundación de las cabezas de venteo, con |y| 1,95 y las posiciones de C1, es libre entre 76,4° y 87,3° (con |y| 2,75 serían ~35°: razón por la que se retiraron las posiciones de A4-226).

## 3.6 Componentes y plano

TABLA#t36|Componentes del sistema de combustible (plano C5_01) y su función
| Componente | Función y especificación | Estado |
|---|---|---|
| Tanques TF_E / TF_B | 2 × 2 157 L útiles, aluminio integral (C0); almacenamiento y servicio | acordada |
| Válvulas de cierre rápido (4) | esféricas inox en la tapa; mando por cable a caja de cubierta (x 5,6) y pulsador en timonera | propuesta; ficha [NV] |
| Selectores de 3 vías (2 + 2) | aspiración propia o cruzada y retorno acoplado | propuesta |
| Prefiltro/separador duplex (×2) | 10–30 µm, ≥ 900 L/h, conmutable, en E2 z ≈ 0,95 | práctica |
| Tubería Ø22×2 inox 316L | alimentación y retorno, DI 18; 32 m totales | propuesta |
| Flexibles aprobados | solo el último tramo al motor (ISO 15540/15541 [NV]; HSC 10.2.4.9) | [NV] |
| Bomba de trasiego 24 V | 30 L/min, 1,5 bar, engranajes | propuesta |
| Elevadoras 24 V (opción) | solo si la ficha pide < 0,3 bar | condicionada a ficha [NV] |
| Llenado DN50 y venteo DN65 | posiciones de C1; transmisor hidrostático y tubo de sondeo con tapón en cubierta | acordada |


# 4. C5.2 Sistema de refrigeración

## 4.1 Descripción y funcionamiento

- **Circuito cerrado** de agua-glicol al 50 % en cada motor (camisas, culata y turbo), enfriado por un intercambiador montado en el motor con **agua de mar en circuito abierto**; el mismo mar enfría el postenfriador del aire de sobrealimentación y el enfriador de aceite del ZF 2050 A. El **enfriador por quilla** se descartó: exigiría 29 m^{2} por motor, el 72 % del fondo mojado entre los dos, inviable con túnel.
- **Ruta del agua de mar** (un circuito independiente por motor, una banda): cajón de mar en el fondo con rejilla → válvula de fondo → colador Y → bomba de agua de mar acoplada al motor → postenfriador / intercambiador / enfriador de aceite → descarga con bucle de seguridad → retención de cierre positivo → espejo. Sentido de flujo indicado en el plano.
- **Cajones de mar:** 2 cajones de aluminio en x 6,10–6,60, |y| 0,15–0,50, con rejilla de 230 × 230 mm. El hueco bajo el piso es 0,55 m en |y| 0,15 y **0,43 m en |y| 0,50**: la **válvula de fondo de bronce DN100 va en línea con eje horizontal** en la cara de proa del cajón y vástago prolongado hasta el piso (HSC 10.3.9), porque sobre el cajón no entra (0,31 + 0,22 = 0,53 m > 0,43 m). Colador Y compacto 0,24 × 0,15 m en x 6,38–6,62, |y| 0,39–0,54. El cajón interrumpe el longitudinal de fondo y 0,30: marco soldado y refuerzo local (+8 kg; C3 no se rehace).
- **Descargas:** 3 pasacascos en el espejo, 2 × DN100 (refrigeración, a la que se unen aguas abajo del bucle las descargas de BA1/BA2) a |y| 0,46, z 1,75 m (0,77 m sobre la flotación de proyecto) y 1 × DN65 (BA3) a |y| 0,75, z 1,90 m, cada una con retención de cierre positivo con indicador y chapaleta (Ord. 5/03 Ap. I 1.3.13 a). **Bucle interior con ápice a z 2,00 m** (1,02 m sobre la flotación; holgura al cielo 0,25 m), con tramo bridado desmontable sobre ESC_MOT. No hay tomas ni descargas en el fondo a proa del espejo en x 0–3,0 (túneles de hélice).
- **Ejes paralelos:** las líneas de mar corren a |y| 0,45–0,50, sin cruzar los ejes (|y| 1,10), con tendido aéreo a z 1,6–2,2 m sobre las baterías; una derivación DN12 (5 L/min [EST]) lubrica el sello del eje en BH2; el arbotante se lubrica con agua de mar.
- **Materiales:** válvulas de fondo y de descarga de bronce con aislante dielectrico respecto del casco de aluminio; tramos pasacasco cortos de Al 5083 soldados al forro; mangueras de refrigeración reforzadas resistentes al fuego en E3; ánodos Al-Zn-In en los cajones.

## 4.2 Verificación de caudales y diámetros

El calor cedido al agua de mar por motor se estima con fracciones de práctica (**no de la ficha**, ±25 %):

EQ|10|Q_{c} = (0,40 + 0,25 + 0,03) · P = 220 + 138 + 17 = 375 kW por motor  (0,68 P; 27 % de la energía del combustible, 1 405 kW)

(camisa y aceite 0,40 P; postenfriador 0,25 P; reductor 0,03 P). El caudal de agua de mar con un salto de 8 K y un +25 % por incertidumbre del calor:

EQ|11|Q_{m} = f_{q} · Q_{c} / (ρ_{m} · c_{p} · ΔT) = 1,25 · 375 / (1 025 · 4,0 · 8) = 0,0143 m^{3}/s = 51,5 m^{3}/h = 14,3 L/s por motor  (nominal 41,2 m^{3}/h = 0,075 m^{3}/h por kW)

El caudal **real** lo da la bomba del motor [NV]; las tuberías deben pasar el de la bomba. Velocidad en la tubería de **DI 102 mm (4 pulgadas)**:

EQ|12|v = 4 Q_{m} / (π · DI^{2}) = 4 · 0,0143 / (π · 0,102^{2}) = 1,75 m/s  (≤ 2,0 m/s en aspiración, práctica)

Con DI 89 daría 2,30 m/s (no cumple el criterio de práctica) y con DI 76, 3,16 m/s. Pérdidas: aspiración (L 3,0 m a 4,9 m con la válvula en línea, ΣK = 5,15: rejilla 1,5, válvula 0,15, colador 2,0 y 3 codos): **0,89 m c.a.**; descarga (L 7,5 m, ΣK 4,5): **0,92 m c.a.**; carga total de las tuberías 3,0 m c.a. (más pérdidas internas del motor [NV]). La rejilla de 230 × 230 mm con 50 % de área abierta tiene una relación de área neta de 3,2 sobre el tubo (82 cm^{2}) y velocidad de paso de 0,58 m/s a +25 %. Las descargas por el espejo (achique más refrigeración, 51,5 + 25 = 76,5 m^{3}/h por DN100) tienen 2,60 m/s (≤ 3,0 m/s).

TABLA#t42|Sensibilidad del caudal de agua de mar por motor (m^{3}/h; A4, `c5_02_refrigeracion.txt`)
| ΔT del agua de mar | f_{q} = 0,75 | f_{q} = 1,00 | f_{q} = 1,25 |
|---|---|---|---|
| 6 K | 41,2 | 55,0 | 68,7 |
| 8 K (adoptado) | 30,9 | 41,2 | **51,5** |
| 10 K | 24,7 | 33,0 | 41,2 |

## 4.3 Componentes y plano

TABLA#t43|Componentes del sistema de refrigeración (plano C5_02)
| Componente | Función y especificación | Estado |
|---|---|---|
| Cajón de mar (×2) | Al 5083, rejilla 230 × 230, x 6,10–6,60, |y| 0,15–0,50, ánodos | acordada (A3-234, A4-236) |
| Válvula de fondo DN100 | bronce, pasaje total, **en línea con eje horizontal**, vástago al piso, indicador | acordada con precisión; ficha [NV] |
| Colador Y DN100 | bronce, 0,24 × 0,15 m, sobre el piso para limpieza | acordada |
| Bomba de agua de mar | del motor (acoplada); inyección del achique de emergencia | ficha D16 [NV] |
| Mangueras DI 102 | reforzadas con espiral, resistentes al fuego en E3; ISO 15540/15541 [NV] | propuesta |
| Retención de cierre positivo DN100 / DN65 | bronce, indicador y chapaleta en el espejo | acordada |
| Circuito glicol 50 % | 2 × 60 L [EST]; intercambiador y enfriador de aceite ZF | [NV] ficha |
| Derivación DN12 | 5 L/min [EST] al sello de BH2 | propuesta |


# 5. C5.3 Sistema de lubricación

## 5.1 Descripción y funcionamiento

- El aceite de cada motor circula en circuito propio de cárter húmedo, con enfriador y filtros del motor; el reductor ZF 2050 A tiene su circuito y su enfriador (agua de mar). **El sistema de C5 es el de reposición, trasiego y descarga de aceite usado**, que se detalla a continuación.
- **Tanques de C0:** ACEITE_LIMPIO y ACEITE_SUCIO de 120 L netos (118 L útiles) en E2 a babor, **bomba reversible 24 V de 10 L/min y manifold de 5 válvulas a babor de E2 (x 3,00–3,35)**: extrae el aceite usado del cárter de cada motor y reductor (flexible con válvula y tapón) hacia ACEITE_SUCIO, repone desde ACEITE_LIMPIO y descarga **a tierra** por una conexión de brida estándar en cubierta; hay bomba manual de respaldo y **no hay descarga al mar**.
- **Normas:** HSC 10.2.5 (tanques de aceite < 500 L sin válvulas remotas) y 7.5.2 (aluminio aceptado en el cárter y en los alojamientos de filtros); Ord. 4-17 4.7: alarma visual y sonora de baja presión de aceite y alta temperatura de agua en timonera y sala de máquinas e instrumentos; se agregan por práctica presión y temperatura del aceite del reductor y nivel de los tanques. Cárter ventilado en circuito cerrado con separador de neblina [estándar D16, NV].

## 5.2 Verificación de volúmenes y trasiego

Los volúmenes son estimaciones (fichas [NV]): cárter 50 L (0,09 L/kW) más 8 L de filtros y enfriador por motor, ZF 20 L.

EQ|13|V_{carga} = 2 · (50 + 8) + 2 · 20 = 156 L;  m = 156 · 0,88 = 137 kg

El aceite de los motores **no** está en el peso seco de 1 750 kg de la ficha. Consumo de aceite en la travesía de 300 MN (energía 13 957 kWh):

EQ|14|m_{aceite} = 13 957 kWh · (0,3 a 1,0 g/kWh) = 4,2 a 14,0 kg = 4,8 a 15,9 L

Reserva: un recambio completo de **un** motor y un reductor es 50 + 20 = 70 L, el **59 %** de la reserva limpia de 118 L (queda 48 L; con filtros 66 % del tanque sucio); el cambio de ambos motores (140 L = 118 %) se hace en dos tandas o con descarga a tierra entre ellas.

El trasiego con aceite SAE 15W-40 es laminar (Re 88–653); con línea Ø20×2 (DI 16) y 10 L/min:

EQ|15|v = 4 Q / (π · DI^{2}) = 4 · (10/60 000) / (π · 0,016^{2}) = 0,83 m/s;  Δp (6 m) = 83 kPa a 15 °C, 50 kPa a 40 °C, 15 kPa a 70 °C

La bomba entrega 3 bar: 50 W hidráulicos y ~143 W eléctricos (6 A a 24 V, intermitente).

## 5.3 Componentes y plano

TABLA#t53|Componentes del sistema de lubricación (plano C5_03)
| Componente | Función y especificación | Estado |
|---|---|---|
| Tanque de aceite limpio / sucio | 120 L netos c/u, E2 babor, sin válvulas remotas (HSC 10.2.5) | C0 |
| Bomba reversible 24 V + manual | 10 L/min, 3 bar, engranajes; manifold de 5 válvulas | propuesta; ficha [NV] |
| Tubería Ø20×2 inox | trasiego, ~18 m, v 0,83 m/s | propuesta |
| Flexibles de vaciado (5) | cárter ×2, reductor ×2 y tanque; válvula de bola con tapón | propuesta |
| Sensores de presión y temperatura | motores y reductores, con alarma (Ord. 4-17 4.7) | propuesta |
| Conexión a tierra | brida estándar en cubierta, aceite usado y lodos; MARPOL Anexo I [NV] | [NV] |


# 6. C5.4 Achique, lastre e incendio

## 6.1 Descripción y funcionamiento

- **Sentinas:** colector de achique **DN50** bajo el piso de E1 a E5 con ramales con colador y retención (DI 40 en E2/E3, DI 32 en E1/E4/E5, DI 25 en E6), seis válvulas de aspiración de 3 vías y 8 flotadores de sentina con panel de alarma único en timonera (HSC 10.3.12).
- **BA1/BA2:** bombas autocebantes de 25 m^{3}/h nominales accionadas por **toma de fuerza en el frente de cada motor** (x 9,05–9,60) [NV: toma de fuerza del D16]: fuentes independientes. Aspiran del colector DN50 y descargan al espejo por la salida DN100 de refrigeración.
- **Aspiración de emergencia (HSC 10.3.8):** el texto exige conectarla a la mayor bomba accionada por motor que **no sea de achique**; BA1/BA2 son de achique, por lo que se conecta a la **bomba de agua de mar de cada motor** (DN65, hasta ~43 m^{3}/h) con válvula de tres vías enclavada, colador y antirretorno; **aceptación del fabricante [NV]**.
- **BA4:** bomba de membrana de 24 V (1,2 m^{3}/h) con separador de hidrocarburos de 15 ppm en E2 babor contra BH1, que descarga a un tanque de lodos y, de ahí, a tierra; no hay descarga de sentinas de servicio al mar (MARPOL [NV]).
- **Incendio:** colector **DN65 sobre cubierta**, estribor (|y| 2,45, z 2,60, x 2,3 → 13,4) con 3 hidrantes (H1 en x 5,9, H2 en x 13,4, H3 en x 1,8) y mangueras Ø38 × 15 m; **BA1/BA2 por una subida en x 9,55 y válvula aisladora VA-1 sobre cubierta**; BA3 por ramal propio. CO₂ fijo sin cambio respecto de C4 (2 × 45 kg en cofre de cubierta).

## 6.2 Colector y bombas de achique

La sección del colector según HSC 10.3.6, con L = 19,5 m, B = 6,00 m y D = 2,45 m:

EQ|16|d = 25 + 1,68 · √(L · (B + D)) = 25 + 1,68 · √(19,5 · 8,45) = 46,6 mm  → **DN50 (DI 50)**

(con L de reglas 19,58 m resulta lo mismo; con LOA 21 m, 47,4 mm). Cada bomba del colector debe mover agua a ≥ 2 m/s (HSC 10.3.5):

EQ|17|Q_{min} = (π/4) · d^{2} · 2 m/s · 3 600 = (π/4) · 0,050^{2} · 2 · 3 600 = 14,1 m^{3}/h

Con 25 m^{3}/h nominales, el DN50 llegaría a v = 4Q/(πd^{2}) = 3,54 m/s y la bomba se autolimita por la depresión de aspiración (≤ 60 kPa [EST]): el caudal real es **24 / 21 / 20 m^{3}/h** para L = 6 / 12 / 15 m, **≥ 14,1 m^{3}/h: cumple**. Se rotula «25 nominal / ~20 reales por DN50». Ramales de aspiración a 8 m^{3}/h (mínimo de HSC 10.3.14): DI 32 → 2,76 m/s, DI 40 → 1,77 m/s, DI 25 → 4,53 m/s (E6, por gravedad más bomba manual).

Con ambos motores parados por inundación de E3 el achique queda solo en BA3, que es de 25 m^{3}/h. Los escenarios siguientes son **criterio propio, no reglamentario**:

TABLA#t62|Escenarios de ingreso de agua en E3 (A4, `c5_04_achique_lastre_incendio.txt`; [EST])
| Escenario | Ingreso | Efecto |
|---|---|---|
| Rotura de una manguera DN100 junto a la válvula de fondo (carga 0,38 m) | 48,2 m^{3}/h = 13,4 L/s | en 60 s el nivel sube a z 0,34 m (piso a 0,70 m); BA1 + BA2 (≈ 46–50 m^{3}/h) lo igualan |
| Falla del cierre de eje (carga 0,21 m) | 3,1 m^{3}/h por eje | alarma de nivel de E3 |
| Agujero de 50 mm en el fondo de E3 (no reglamentario) | 17,6 m^{3}/h | BA1 o BA2 lo superan |

De ahí: válvulas de fondo accesibles y cerrables desde el piso, y alarma de nivel de E3 en dos etapas.

## 6.3 Bomba de incendio y colector

HSC 7.7.5.1-.2 (texto leído): al menos **2 bombas de fuentes independientes, cada una de ≥ 25 m^{3}/h**, y un incendio en un compartimiento no debe dejarlas todas fuera de servicio. **BA1/BA2 están ambas en E3 y una BA3 de 10 m^{3}/h no cumplía** (corrección de A4 por observación de A3): se adopta **BA3 de 25 m^{3}/h a 350 kPa, eléctrica 24 V, en E1**. El chorro por hidrante y la presión de la bomba:

EQ|18|Q_{h} = 12,5 m^{3}/h = 3,47 L/s a 250 kPa en la lanza → Ø boquilla = √(4 Q / (π · 0,97 · √(2 Δp/ρ))) = 14,4 mm [práctica: la presión en la lanza no figura en el HSC leído, NV]

EQ|19|p_{bomba} = 250 + 59 (manguera Ø38 × 15 m, 3,06 m/s) + 19 (colector DN65 de 12 m, 2,03 m/s) + 21 (elevación 2,1 m) + 15 (hidrante) = 364 kPa  → se especifica 350 kPa nominal (4 % menos que la propia suma; A7 obtiene 337–395 kPa según la rugosidad de la manguera). **La presión de 350 kPa y los 250 kPa en la lanza son criterio de práctica [NV]: la HSC 7.7.5 no fija presión**

EQ|20|P_{hid} = Q · p = (25/3 600) · 350 · 10^{3} = 2,43 kW;  P_{eje} = 2,43 / 0,55 = 4,4 kW

Para BA3 eléctrica de 24 V (η de bomba 0,65–0,55) la corriente es de **183–217 A**, que **no puede salir del alternador (110 A)** ni del banco de 200 Ah sin vaciarlo: de ahí el **banco dedicado de 2 × 12 V 150 Ah (~98 Ah útiles [EST])**:

EQ|21|t = C_{útil} / I = 98 Ah / 183 A = 0,54 h = 32 min;  98 / 217 = 27 min

con un cargador/aislador de 24 V 20 A (recarga ~5 h). **La autonomía de 27–32 min es un criterio propio (la HSC no la fija) y no está demostrada** (A7, C5-V13): los «98 Ah útiles» equivalen a un exponente de Peukert n ≈ 1,13; con n = 1,2 el banco (2 × 12 V en serie = 24 V × 150 Ah) da 26 min a 183 A y 21 min a 217 A, y con n = 1,3 solo 19 y 15 min; para 30 min a 217 A harían falta ≈ 150 / 200 / 255 Ah (n 1,1 / 1,2 / 1,3). El margen es nulo o negativo hasta tener la ficha de baterías y de bomba [NV]. Con VA-1 cerrada, BA3 alimenta H1, H2 y H3 sin pasar por E3 (7.7.5.3). **Condiciones del colector de cubierta:** canaleta rasante con tapa y rampa donde cruza el umbral de S_LAT_E (x 10,55, umbral 0,484 m) y en los pasos del lateral (CAN-1 banda de embarco de popa, CAN-2 puerta S_LAT_E, CAN-3 subida de BA1/BA2), protección de media caña (+15 kg) y [NV: Ord. 3/05].

## 6.4 Alarmas y cargas eléctricas

Alarmas (HSC 10.3.12, Ord. 4-17 4.7.1): nivel alto de sentinas en E1, E2, E3 (×2), E4, E5 y E6; baja presión de aceite y alta temperatura de agua de cada motor, visual y sonora, en timonera y E3; nivel de TF_E y TF_B; presostato de CO₂. Cargas continuas de C5: 80 W (+ 12 W de BA4) frente a la capacidad del alternador (2 × 24 V × 110 A = 5,3 kW; 6,2 kW a 28 V): el total medio navegando de **1,99 kW ≪ 6,2 kW**; BA3 funciona solo con su banco.

## 6.5 Lastre: no aplica

HSC 10.4 solo regula las naves que lo tienen. Sin tanques ni bombas de lastre: +1 t equivale a +1,18 kN ≈ +21 kW al freno (2 % de la potencia con autonomía justa), K1–K9 cumplen sin lastre y la escora se gobierna con el trasiego de combustible (sección 3.4).

## 6.6 Componentes y plano

TABLA#t66|Componentes del sistema de achique, lastre e incendio (plano C5_04)
| Componente | Función y especificación | Estado |
|---|---|---|
| BA1 / BA2 | autocebantes 25 m^{3}/h nominales (≈ 20 reales por DN50), 350 kPa, toma de fuerza del motor, frente del motor | acordada; PTO [NV] |
| BA3 | 25 m^{3}/h, 350 kPa, eléctrica 24 V (4,4 kW), E1, banco dedicado 2 × 12 V 150 Ah | acordada como base de pesos; **decide la alumna** |
| BA4 + separador | membrana 24 V, 1,2 m^{3}/h, separador de 15 ppm [NV], E2 babor | acordada |
| Colector de achique DN50 | Al 5083 Ø57×3, bajo el piso; ramales DI 25–40 con colador y retención | acordada |
| Aspiración de emergencia DN65 | a la bomba de agua de mar de cada motor, válvula de 3 vías enclavada | acordada; aceptación del fabricante [NV] |
| Colector de incendio DN65 | Al 5083 Ø76×3 sobre cubierta (11,1 m + subidas), canaletas CAN-1…3 | acordada con condiciones; **decide la alumna** |
| VA-1 | aisladora sobre cubierta, accesible (HSC 7.7.5.3) | acordada |
| Hidrantes H1…H3 | DN40, manguera Ø38 × 15 m con lanza, 12,5 m^{3}/h c/u | acordada (C4) |
| Retenciones de descarga (×3) | cierre positivo con indicador y chapaleta (Ord. 5/03 Ap. I 1.3.13 a) | acordada |
| Flotadores de sentina (8) y panel | alarma en timonera (HSC 10.3.12) | propuesta |
| CO₂ fijo | 2 × 45 kg, cofre de cubierta; DN20 Sch 80 | C4 |


# 7. Escape de gases de los motores

El escape no estaba definido en C0/C1 (`E3_ESCAPE_GASES = FALTA`); se define aquí como **propuesta de A4, con trazado ratificado por A3 (A3-243)** y con **altura de boca y silenciador a decidir por la alumna**.

- **Tipo y ruta:** escape **húmedo**, una línea por motor, con codo-mezclador a la salida de la turbina que inyecta 15–20 m^{3}/h de la descarga de refrigeración (mínimo 6,6 m^{3}/h sin evaporación); tubo o manguera de silicona reforzada / inox 316L fino **DI 254 (DN250)** a **|y| 1,40, z 1,95** con pendiente 0,01 hacia popa, que pasa BH2 y BH1 con pasamuros de camisa y sube en x 0,15 a un **cuello de ganso con antirretorno y deflector hacia popa, boca a z 2,90 m** (nivel de cubierta de popa 2,55 m + 0,35 m; la boca no puede estar bajo la flotación final de avería, 1,72–2,01 m: A3-147, A4-113). El escape seco se descartó (500 °C y ~0,5 t, recorrería E3, E2 y E1 con servos, combustible y CO₂).
- **Gases y contrapresión [EST ±40 %; ficha NV]:** 0,94 kg/s por motor al MCR (aire 0,90 + gasoil 0,03 kg/s) a 500 °C después de la turbina:

EQ|22|Q_{agua,mín} = Q_{c,esc} / (c_{p} · ΔT) = 422 kW / (4,18 · 55) = 1,83 kg/s = 6,6 m^{3}/h;  v_{gas} = Q / A = 1,06 / (π/4 · 0,254^{2}) = 20,9 m/s

(calor al escape 436 kW; 500 → 90 °C = 422 kW; calentamiento 25 → 80 °C; mezcla a ~90 °C: 1,06 m^{3}/s). **Contrapresión orientativa** en DN250: **2,1 kPa a plena carga** (A3: 1,8; A7: 2,3–3,5) y **6,7 kPa a ralentí** según A4; A3 y A7 objetan que a ralentí el caudal es 1/10 y lo que manda es la columna de agua del riser (0,95 m), con una **cota física de 9,5–9,6 kPa, apenas bajo el límite típico de 10 kPa [NV]**: **sin margen demostrado a ralentí**. DN200 daría 5,1 y 9,7 kPa. Se ratifica DN250 con la condición de confirmar con la guía del D16 la contrapresión máxima, la inyección a ralentí y el silenciador.
- **Verificación geométrica con el modelo de A3:** sin interferencia con equipos; cielo 0,14 m en el tramo horizontal; la tubería de BA3 (I_BA3E/B) se sube a z 2,25 y F_T a |y| 1,66; el tramo bajo ESC_MOT es desmontable; el tramo inicial a 500 °C queda a ~0,45 m de F_S2/F_R: **escudo o aislación [NV guía D16]**.
- **Masa:** **200 kg** [EST ±35 %, banda 130–270; la suma de A4 es 177 kg y no 189 (error de suma que corrigió A3 y confirma A7, C5-V19)]. **200 kg vale solo con manguera de silicona** (~77 kg de manguera): con inox de 1,5 mm el tubo solo pesa ≈ 152 kg y el total ≈ 280 kg, por encima de la banda; con silenciador +40 kg por línea [NV]. **No estaba en C0.**
- **Normas del escape:** HSC 10.8.2 (reducir la entrada de gases en espacios con dotación y tomas de aire) y 10.8.3 (escape a través del casco cerca de la flotación: tapas de cierre y medidas contra la entrada de agua; el cuello de ganso con antirretorno es esa medida), que A4 y A3 no habían citado (hallazgo de A7).
- **Observación abierta (A3-243):** el caño a z 1,80–2,10 va a 0,90 m del piso de E2 y cruza el pasillo entre baterías y tanques: **bajo él quedan las bocas de hombre de los TF y el acceso a los prefiltros** (servicio frecuente), a gatas. La alternativa B (|y| 2,30, z 2,05, sobre los TF) no tiene interferencias pero queda a 0,00–0,06 m de la tapa del tanque, no demostrable sin los refuerzos [NV]. Postura A3: aplicar la ruta A y que A4 y la alumna decidan; A4 no respondió en esta ronda.

# 8. Efecto en pesos, estabilidad y autonomía

## 8.1 Pesos

TABLA#t81|Pesos de C5 v2 por sistema (A4, `c5_06_pesos_v2.txt`; [EST ±30 %])
| Sistema | Masa [kg] | Observación |
|---|---|---|
| Combustible | 133 | A4 v1 129 + venteos DN65 +4 |
| Refrigeración | 479 | v1 456 + aspiración con ruta real +15 + marco de cajones +8 (incluye 138 kg de agua de mar y 127 kg de glicol) |
| Lubricación | 191 | 137 kg son aceite |
| Achique + incendio | 565 | v1 394 + BA3 25 m^{3}/h y válvulas +23, banco dedicado +99, cargador +4, descarga DN65 y ramales +28, crédito −9, emergencia +6, colector de cubierta +15, pasamamparos +5 |
| **Bruto C5 sin escape** | **1 368** | fluidos ≈ 410 kg + 77 kg de agua del colector |
| Escape de gases | 200 | no estaba en C0 |
| **Bruto C5 con escape** | **1 568** | |

EQ|23|Δm_{neto} = 1 368 − 462 (C0) − 110 (C4-15) = **+797 kg** sin escape;  +797 + 200 = **+997 kg** con escape  (banda +558…+1 036 kg [EST ±30 %])

Conciliación: A4 v1 +599 kg; A3 +811 kg (+212 kg: BA3 y banco +122, descargas y ramales +28, aspiración +17, emergencia +6, cajones +8, colector +15, pasamamparos +12, venteos +4); A4 v2 = A3 − 14 kg (cargador +4, descarga DN50 duplicada −9, pasamamparos −7, aspiración −2). La diferencia residual de 14 kg (1,7 %) está dentro de ±30 %; A3 la recalculó (+796,5 / +996,5 kg) y adopta el canónico de A4.

## 8.2 Margen de pesos, centros y estabilidad

- **Acumulado C4 + C5:** +1 042 + 997 = **+2 039 kg = 55 % del margen de 3,73 t**; quedan **1,69 t = 6,8 % de la rosca**. El **criterio interno del 15 % ya se incumple desde C4 y ahora más** (sin escape +1 839 kg = 49 %): decide la alumna.
- **Centros** (el margen absorbe, Δ fijo = 34,404 t): LCG 8,176 → **8,099 m** (−7,7 cm; −9,5 cm de C5 sin escape); KG 1,768 → **1,796 m**; asiento 9,9 → **12,9 cm por popa** (límite 17 cm); TCG −2,76 cm.
- **K1–K9 con el motor de C1** sin modificar, con mástil v3 y con las 3 descargas del espejo y el cuello de ganso del escape como aberturas de K8: **cumplen las 18 condiciones (168 criterios, 0 incumplimientos)**. Peores márgenes: K1 +2,297 (E3-C5), K2 +0,515, K3 29,0° (C8), K4 +0,170, K5 +0,110, K6 +0,274, K7 +0,197 (C7), **K8 +33,8° (C1; A7 obtiene +34,3°: las 3 descargas del espejo y la boca del escape no gobiernan, rige TF_LLENADO con 74,3°)**, K9 +2,94 (I1). GMc de C1 **2,907 m**; mínimo en E3-C5 **2,447 m** (regla ≥ 2,25–2,30 m). El control sin cambios reproduce C1 a ±0,004.

TABLA|Condiciones principales con los pesos de C5 v2 (A4, `c5_k1k9_v2.txt`, variante A; C1ref y C5ref son las condiciones sin cambio de C1)
| Condición | KG [m] | LCG [m] | GMc [m] | T [m] | θ_{f} [°] | K1–K9 |
|---|---|---|---|---|---|---|
| L0 | 1,7985 | 8,4878 | 2,570 | 0,9039 | 83,5 | CUMPLEN |
| C1 | 1,7962 | 8,0989 | 2,907 | 0,9706 | 73,8 | CUMPLEN |
| C2 | 1,8110 | 8,0868 | 2,896 | 0,9644 | 74,3 | CUMPLEN |
| C5 | 1,8514 | 8,5548 | 2,523 | 0,9369 | 81,4 | CUMPLEN |
| C7 | 1,8270 | 8,5875 | 2,499 | 0,9150 | 83,4 | CUMPLEN |
| C8 | 1,8227 | 8,1393 | 2,849 | 0,9651 | 74,8 | CUMPLEN |
| E3-C5 | 1,8466 | 8,6987 | 2,447 | 0,9417 | 82,2 | CUMPLEN |
| I1 | 1,8171 | 8,3173 | 2,729 | 0,9565 | 77,5 | CUMPLEN |
| C1ref | 1,7681 | 8,1756 | 2,886 | 0,9738 | 74,4 | CUMPLEN |
| C5ref | 1,8199 | 8,6407 | 2,506 | 0,9398 | 81,9 | CUMPLEN |

## 8.3 Autonomía y potencia

- Consumo y autonomía: 11,80 L/MN y **366 / 305 MN** [REF / orden de magnitud], sin cambio por C5 (el consumo de alternadores y de C5 suma 0,28 %).
- **Si el margen no absorbiera** el Δ de +2 039 kg (+5,93 %): T +2,67 cm, KG +2,56 cm y autonomía 346 MN (15,2 % de reserva sobre 300 MN) [REF]: es informativo, no es la hipótesis de diseño.
- Cada tonelada de lastre costaría +21 kW (2 % de la potencia); otra razón para que el lastre no aplique.

## 8.4 Cargas eléctricas

Cargas continuas de C5 de 80 W; el alternador entrega 5,3–6,2 kW frente a 1,99 kW de demanda media. Las cargas intermitentes (trasiego de combustible 170 W, trasiego de aceite 145 W, BA4 150 W) y BA3 (4,4–5,2 kW eléctricos = 183–217 A a 24 V durante 27–32 min, no demostrado: sección 6.3) no dependen del alternador. Si C4 cambia el molinete a ≥ 2 kW (Ord. 7/94 3.1.4), la corriente de C5 sube.

# 9. Fichas y especificaciones de fabricante

Las especificaciones de fábrica se citan solo si están en el repositorio o se leyeron en la web el 2026-12-10; lo demás es **[NV]** y debe reemplazarse por la ficha al comprar el equipo.

TABLA#t91|Especificaciones de los equipos principales y estado de la ficha
| Equipo | Especificación adoptada | Origen | Estado |
|---|---|---|---|
| Motor Volvo Penta D16 MH | 551 kW a 1 900 rpm (régimen 2), 24 V/110 A, sfoc 196–215 g/kWh, PCI 42 700 kJ/kg, peso seco 1 750 kg | F49, F53, publicaciones Volvo 47708488/47706705 | ficha parcial; **guía de instalación [NV]** |
| Reductor ZF 2050 A | con ángulo; aceite 20 L [EST]; enfriador por agua de mar | F50, F53 | **ficha [NV]** |
| Bombas de achique/incendio 25 m^{3}/h | autocebantes, 350 kPa, por toma de fuerza (BA1/BA2) y eléctrica 24 V 4,4 kW (BA3) | cálculo (secciones 6.2-6.3) | **ficha [NV]**; PTO [NV] |
| BA4 + separador 15 ppm | membrana 24 V, 1,2 m^{3}/h | cálculo | **[NV]**; MARPOL |
| Válvulas de fondo DN100 | bronce, pasaje total, aislante dielectrico | cálculo | **[NV]** |
| Válvulas de cierre rápido | esféricas inox con cable | HSC 7.5.3 | **[NV]** |
| Banco BA3 | 2 × 12 V 150 Ah, cargador 24 V 20 A | cálculo | **[NV]** |
| Tubería | inox 316L Ø22×2 y Ø20×2; Al 5083 Ø57×3 y Ø76×3; mangueras DI 102 | cálculo | **[NV]**: ISO 15540/15541 |

# 10. Supuestos

- **Fracciones de calor** (camisa y aceite 0,40 P; postenfriador 0,25 P; reductor 0,03 P): práctica de motores rápidos sobrealimentados, ±25 %; ficha NV.
- **Caudal de combustible de alimentación** 600 L/h por motor (×0,5…×1,5) y calentamiento del retorno 25 K [EST].
- **Volúmenes de aceite** (50 + 8 L por motor, 20 L por reductor) [EST]; consumo de aceite 0,3–1,0 g/kWh.
- **Velocidades de práctica** (aspiración ≤ 1,0 m/s combustible y ≤ 2,0 m/s mar; descarga ≤ 3,0 m/s) y depresión de aspiración del achique ≤ 60 kPa [EST]: sin fuente en el repositorio.
- **Chorro de incendio** de 12,5 m^{3}/h a 250 kPa en la lanza (práctica); eficiencia de bomba 0,55–0,65; banco útil ~65 % de 150 Ah.
- **Escape:** 500 °C tras la turbina, 0,94 kg/s por motor, agua de inyección 15–20 m^{3}/h [EST ±40 %].
- **Pesos** [EST ±30 %]; longitudes de tubería de la ruta real de A3 (34 tuberías, 104 m).
- **Margen absorbe** (Δ fijo) para los centros, como en C4; si no absorbiera, ver 8.3.
- Ninguna regresión usada: R² no aplica.

# 11. Decisiones abiertas para la alumna

Las decisiones no triviales las toman la alumna o el protocolo A3–A4; lo que sigue **no lo decidió ningún agente**:

TABLA#t111|Decisiones abiertas
| Decisión | Alternativas y consecuencia | Recomendación de A3/A4 |
|---|---|---|
| **BA3 (bomba de incendio de emergencia)** | (a) eléctrica 24 V 25 m^{3}/h con banco dedicado de 2 × 12 V 150 Ah en E1 (+122 kg, 27–32 min [EST, no demostrado: A7 C5-V13]; base de pesos); (b) motobomba diésel independiente (~90 kg más combustible); (c) tomar la energía de las baterías de arranque de E2 (resta reserva, Ord. 4-17 4.9.1) | base de pesos en (a); la opción la decide la alumna |
| **Colector de incendio sobre cubierta** | DN65 en estribor, con canaletas CAN-1…3 y protección (+15 kg); cruza la banda de embarco de popa y el umbral de S_LAT_E (0,484 m): paso y embarco; la alternativa es un colector bajo cubierta con aislación y fuera de E3 | A3: sobre cubierta (HSC 7.7.5.3) |
| **Altura de la boca del escape y silenciador** | boca a z 2,90 m (cuello de ganso con antirretorno); con silenciador +40 kg por línea [NV] y menos ruido; más alta sería mejor para el humo y la visibilidad | boca a z 2,90 m como base |
| **Margen del 15 % incumplido** | 6,8 % de la rosca (1,69 t) tras C4 + C5; (a) aceptar el criterio interno incumplido, (b) reducir equipos o pesos, (c) revisar el límite | decide la alumna |
| **Acceso bajo el escape** | ruta A (acceso a gatas a bocas de hombre y prefiltros) o ruta B (sobre los TF, no demostrable) | A3: ruta A; A4 sin respuesta |

También sin decidir: el criterio de que el venteo DN65 y la presión de prueba de TF a z 3,08–3,39 m deben confirmarse en C3 (sección 3.5), la elevadora de combustible (solo si la ficha pide < 0,3 bar) y la aceptación del fabricante de la inyección de emergencia a la bomba de mar.

# 12. Supuestos no verificados y pendientes [NV]

Los pendientes que siguen **no se dan por leídos**:

- **Ord. 1/20, 3/05 y 8/99** (texto completo): la 3/05 trata lucha contra incendio (derogó el Agregado 3 de la 4-17) y la 8/99 lucha contra inundación (capacidad de achique y bombas portátiles). Todo C5.4 se contrastó solo con HSC/NGV 2000 y ABS HSC.
- **MARPOL 73/78** Anexos I (sentinas, separador de 15 ppm para < 400 GT, aceite usado), IV (toilette de A3: descarga con retención o desvío a más de 12 MN) y V, y las **reglas de descarga de hidrocarburos** (Prefectura/REGINAVE). Se propone un circuito sin descarga al mar de sentinas de servicio.
- **ABS HSC Parte 4** (capítulo 4: tuberías, bombas, sentinas; 4-6 combustible): el repositorio solo tiene la Parte 3. También SOLAS II-1 reg. 21/35-1 (fórmula de ramales), FSS cap. 5 / NFPA 12 (caudal de CO₂) y MSC/Circ. 647.
- **ISO 15540/15541** (flexibles resistentes al fuego) e ISO 7840.
- **Fichas D16 MH (guía de instalación):** calor cedido, caudal y altura de la bomba de mar, caudales de combustible, depresión y temperatura máximas, volúmenes de cárter y refrigerante, toma de fuerza (par), peso húmedo, contrapresión máxima del escape y silenciador; **ZF 2050 A** (volumen de aceite, enfriador); bombas autocebantes de 25 m^{3}/h; válvulas de fondo DN100; electrobomba 24 V.
- **Simbología de cátedra** para planos de tuberías: los planos usan ISO 10628-2/14617 simplificada con un color y tipo de línea por servicio; reemplazar cuando la cátedra la provea.
- **Consultas a Prefectura:** aluminio en tramos pasacasco y bronce aislado; descargas por el espejo con retención de cierre positivo (1.3.13 a); necesidad de bomba de incendio de emergencia fuera de E3; conexión internacional a tierra (HSC 7.9) para 21 m.
- **Para C3 y A7** (no se rehace C3): presión de prueba de TF con columna a z 3,08–3,39 m (12,8 kPa en el rebose) frente a la altura de proyecto de 2,67 m; interrupción del longitudinal y 0,30 y marco de los cajones (+8 kg); apoyos del colector de cubierta; pasamuros de camisa DN250 en BH1/BH2 (BH1 6, BH2 12, BH3 1 pasamamparos); parche de ESC_MOT; BA3 y su banco en E1 (+140 kg); y las descargas del espejo (ver el punto siguiente).
- **Decisión de A4 a verificar:** DN250 a ralentí sin margen demostrado (sección 7); corregir en `valores_canonicos_C5.md` C5-61 a «4,8–9,6 kPa a ralentí» y C5-63 «177».
- **Ventilación de E3 [REF] (dato para A3, C5-27):** los 8 380 m^{3}/h y 0,58 m^{2} netos suponen un calor a E3 del 2 % del combustible (56 kW), pero el propio balance da ~42 kW por motor (3 %): con 84 kW serían 12 570 m^{3}/h y 0,87 m^{2} (A7, C5-V29). **No fijar 0,58 m^{2} en C1 hasta aclararlo.**
- **Descargas del espejo y avería:** con la flotación final de avería de 2,01 m las bocas de z 1,75 y 1,90 m quedan sumergidas (+26 y +11 cm); con 1,72 m la DN100 queda 3 cm y la DN65 18 cm sobre el agua (A7, C5-V28): dependen de la retención de cierre positivo según el caso; el escape (z 2,90 m) queda 0,89–1,18 m sobre.

# 13. Fuentes consultadas

- Código NGV/HSC 2000 (`contexto/normativa/Codigo_NGV_2000_HSC.txt`): 7.5.2-7.5.4, 7.7.3, 7.7.5, 10.2, 10.3, 10.4, 10.10.
- Ordenanzas PNA: 4-17 (4.7, 4.8, 4.9), 3/79 (F42), 5/03 Ap. I 1.3.13 (F32, F40), 7/94 (F73, 3.6), 3/18 (F74, 8.11.4).
- ABS HSC Parte 3 (`contexto/normativa/ABS_HSC_estructura.pdf.txt`); Parte 4 [NV].
- Motores y reductores: F49, F50, F53; Volvo Penta, publicaciones 47708488 y 47706705 (leídas 2026-12-10).
- Cálculos: `calculos/agente4/c5_salida/` y `calculos/agente3/salida_c5/`; decisiones A3-232…244 y A4-224…242 (`equipo/decisiones_agente3.md`, `equipo/decisiones_agente4.md`); `equipo/registro_cambios_v14.md` secciones 9 y 9b.
- Coherencia: C4 (cierre v3.1, `entregables/C4/`), C1 (motor de estabilidad), C2 (propulsión y consumo), C3 (estructura).

# 14. Hallazgos de la verificación (Agente 7)

## 14.1 Síntesis

El Agente 7 verificó con módulos propios `calculos/agente7/c5/` los cálculos de C5: **coinciden** consumo y autonomía, caudales y velocidades de refrigeración, d del colector, caudal real del DN50, DN65 de emergencia, potencia de BA3, rebose, pesos (+796,6 / +996,6 kg), centros, GMc y K1–K9 en las 18 condiciones (diferencias de K1–K7 ≤ 0,006). Las citas de HSC y de la Ord. 5/03 están bien leídas. Las **observaciones con acción** (ninguna invalida K1–K9 ni el neto) se incorporaron al texto de este informe: banco de BA3 no demostrado (6.3), altura de proyecto de C3 con z_vent 2,93 (3.5), masa y normas 10.8.2/10.8.3 del escape (7), contrapresión a ralentí (7), ventilación de E3 (12), sensibilidad a la densidad (3.2) y presión de incendio como criterio de práctica (6.3). Las 3 descargas del espejo no gobiernan K8.

## 14.2 Informe del Agente 7 (texto completo, sección C5 de `equipo/verificaciones_agente7.md`)

Método: scripts propios en `calculos/agente7/c5/` (`c5_04_sistemas.py` = combustible, refrigeración, achique, incendio/banco, venteo/rebose y ABS 9.1, escape, descargas; `c5_00_items.py` = suma de partidas, centros y comprobaciones físicas de masas; `c5_01_hidro.py`, `c5_02_gz.py`, `c5_03_crit.py`, `c5_05_k8_aberturas.py`, `c5_06_sens.py` = mismo motor A7 de C1/C4 con la base C4 v3.1 de A7 + partidas C5; salidas en `calculos/agente7/c5/salida/`, control sin aberturas nuevas en `salida_ctrl/`). **Ningún módulo de A3/A4 importado**; de ellos solo se leyeron como DATO la lista de partidas (`agente3/salida_c5/c5_items_A3.csv`), los tanques y las aberturas de C1. Hidráulica: Darcy–Weisbach + Colebrook propios; los K de accesorios y la depresión admisible (60 kPa) son supuestos [EST] de A4, declarados. Textos transcriptos por A7 de `contexto/texto/` (HSC 7.5.3, 7.7.5.1–.6, 10.3.5–10.3.8, 10.3.15, 10.4, 10.8; Ord. 5/03 Ap. I 1.3.13; ABS 3-2-2/9.1 y 3-7-1 Tabla 1). Sin regresiones (R² n/a). Rótulos: [EST] ±30 %, [NV] no verificado, [REF] orden de magnitud. Sin decisiones de diseño.

### Resumen
- **Cálculos: coinciden** (consumo/autonomía, caudal de refrigeración y velocidades, d del colector, caudal real DN50, DN65 de emergencia, potencia hidráulica de BA3, rebose, pesos +796,6/+996,6 kg, centros, GMc, K1–K9 en 18 condiciones). Diferencias máximas de K1–K7 ≤ 0,006; K8 +0,5° (sesgo propio conocido).
- **Citas bien leídas** (HSC 7.5.3, 7.7.5, 10.3.6, 10.3.8; Ord. 5/03 Ap. I 1.3.13 a/b/c). Reparos de forma abajo (V19/V20).
- **Observaciones con acción (ninguna invalida K1–K9 ni el neto):**
  1. **Banco de BA3 (C5-45/49): los 27–32 min NO están demostrados.** Los "98 Ah útiles" equivalen a un exponente de Peukert n ≈ 1,13; con n = 1,2 el banco 2 × 12 V (en serie = 24 V × 150 Ah, no 300 Ah) da 26 min a 183 A y 21 min a 217 A; con n = 1,3, 19/15 min. Para 30 min a 217 A hacen falta ≈ 150 / 200 / 255 Ah (n 1,1 / 1,2 / 1,3). La HSC no fija autonomía (criterio propio de A4); es [EST] y el margen es nulo o negativo. A4 ya lo rotula "justo": falta la ficha.
  2. **Columna de C3 (pedido "pendiente C3/A7" de C5-12/A4-235):** C3 (`c3_abs_regla.p_tanque`, todos los llamados) usa **z_vent = 2,93 → altura de proyecto 2,572 m, no 2,67** (2,67 corresponde a la boca real 3,077). Con 3,077: pt de los paneles bajos no cambia (rige la 2.ª ecuación: z 0,2 y z 1,0), pero los **paneles con z_inf ≳ 1,25 m suben ≈ +1 kN/m² (+7 a +14 %)**; la tapa 7,0 → 8,0 kN/m². La presión de prueba **cubre** el rebose: ABS 3-7-1 Tabla 1 exige el mayor de tope del rebose (z 3,08) o 2,4 m sobre la tapa (z 4,26) > columna de rebose z 3,39.
  3. **Escape:** (a) C5-63 aún dice "calculado 189": la suma 74+24+28+16+20+15 es **177** (A3-243 ya lo dijo); (b) contrapresión a ralentí: el **6,7 kPa de A4 suma 1,9 kPa de fricción que a 1/10 del caudal no existe**; la cota física es 4,8 (riser al 50 %) – 9,6 kPa (lleno) frente al límite típico 10 kPa [NV]: sin margen demostrado (A3-243 tiene razón); (c) la masa de 200 kg solo vale si el tubo es manguera de silicona (≈ 77 kg de manguera); con inox 1,5 mm el tubo solo pesa ≈ 152 kg y el total ≈ 280 kg (banda de A3: 130–270); (d) A4/A3 no citan **HSC 10.8.2** (reducir la entrada de gases en espacios con dotación/tomas) ni **10.8.3** (escape a través del casco cerca de la flotación: tapas de cierre y medidas contra la entrada de agua; el cuello de ganso con antirretorno es esa medida).
  4. **Ventilación de E3 (C5-27, dato [REF] para A3):** 8 380 m³/h y 0,58 m² suponen calor a E3 = 2 % del combustible (56 kW total), pero el propio balance C5-21 da ~42 kW por motor (3 %): con 84 kW serían 12 570 m³/h y 0,87 m². No fijar 0,58 m² en C1 hasta aclararlo.
  5. **Sensibilidad de densidad:** con ρ = 0,84 (referencia de la ficha, A4) el consumo es 250,8 L/h (11,94 L/MN) y el margen sobre 4 249 L baja de +1,6 % a **+0,3 %** (4 300 L). P_B de servicio máxima admisible = 995 kW (+1,9 %). Sigue siendo [REF]; no es dato de diseño.
  6. **Presión de incendio 350 kPa:** la HSC 7.7.5 no da presión (confirmado en el texto); 250 kPa en lanza y manguera Ø38 × 15 m son criterio de práctica [NV]. Mi rango de presión de bomba: 337 (manguera lisa) – 395 kPa (rugosa); A4 364 → 350 adoptado queda ≈ 4 % corto de su propia suma (364) y ≈ 11 % de la cota alta.
  7. **K8:** las 3 descargas del espejo y la boca del escape **no gobiernan** (mi motor: ≥ 88° en C1, E3-C5, C7, L0; la de DN100 a z 1,75 no llega a sumergirse); gobierna TF_LLENADO (74,3° en C1; A4 73,8°). Con control sin aberturas nuevas el peor K8 no cambia. La estimación rígida (58°) de A4 es conservadora.

TABLA|Verificaciones C5-V01…V32 del Agente 7 (valores A3/A4 contra valores verificados)
| ID | Magnitud | Valor A3/A4 | Valor verificado | Diferencia % | Tolerancia | Estado | Acción y destinatario |
|---|---|---|---|---|---|---|---|
| C5-V01 | Consumo a 21 kn (P_B 977 kW [dato C0/C2], sfoc 0,215, ρ 0,85, alternadores 1,9 kW/0,7) | 247,1 + 0,9 = 248 L/h = 11,80 L/MN; MCR 139,4 L/h por motor | 247,1 + 0,69 + 0,05 = 247,9 L/h = 11,803 L/MN; MCR 139,4 | 0,0 | ±0,5 % | OK [REF] | – |
| C5-V02 | Autonomía: necesario 300 MN y con reserva 20 %; útil (2 × 2 157,5 L); total / con 20 % | 3 541 / 4 249 L ≤ 4 315 L (+1,6 %); 366 / 305 MN | 3 541 / 4 249 L; 4 315 L (+1,6 %); 366 / 305 MN | 0,0 | ±0,5 % | OK [REF] (propulsión ±20–30 %). Sensibilidad: ρ 0,84 → +0,3 %; P_B +10 % → 277 MN con 20 %; P_B 941 kW (mi cadena V14-21) → 316 MN | A4: rotular la sensibilidad de ρ (obs. 5) |
| C5-V03 | Tubo de combustible Ø22×2 (DI 18): v a 300/600/900 L/h; retorno 461 L/h × 25 K | 0,33/0,65/0,98 m/s; 5,44 kW | 0,33/0,65/0,98; 5,44 kW | 0,0 | ±0,5 % | OK (los caudales y +25 K son [EST]) | – |
| C5-V04 | Trasiego: desbalance entre TF para 1° de escora (GMc 2,9) | 0,73 t (GMc 2,82) | tan 1° × 34,4 × 2,9 / 2,31 = 0,754 t | +3 | ±5 % | OK | – |
| C5-V05 | Refrigeración: calor al mar 0,68 P; caudal nominal / de diseño (ΔT 8 K, +25 %); DI 102 | 375 kW; 41,2 / 51,5 m³/h; 1,75 m/s; aspiración 0,89 m c.a., descarga 0,92 | 375 kW; 41,2 / 51,5; 1,75 (DI 89: 2,30); 0,90; 0,95 | 0,0 / +3 | ±1 % / ±5 % | OK [EST] (fracciones 0,40/0,25/0,03 de práctica, ficha NV). Keel cooler 29,3 m² por motor (A4 29) | A2: ficha D16 |
| C5-V06 | Descarga unida DN100 (51,5 + 25 m³/h) | 76,5 m³/h; 2,60 m/s ≤ 3,0 | 2,60 m/s (con DN50 real 20 m³/h: 2,43); inyección del escape 15–20 m³/h = 29–39 % del caudal de la bomba de mar (A4 compara solo el mínimo 6,6 = 13 %) | 0,0 | ±1 % | OK | – |
| C5-V07 | HSC 10.3.6: d = 25 + 1,68 √(L (B + D)); L = Lw (1.4.33: envuelta sumergida, 19,5), B 6,00, D 2,45 | 46,6 mm → DN50; bomba ≥ 14,1 m³/h (2 m/s) | 46,57 mm (L 19,58: 46,61; LOA 21: 47,38; 20,25: 46,98) → DN50 (DI 50) cumple en todos; 14,14 m³/h; 2/3 = 9,4 (7.7.5.1) | 0,0 | ±0,1 mm | OK. D 2,45 = "puntal de trazado hasta el nivel de referencia" [NV si es la cubierta principal; +0,1 m cambia d en 0,3 mm] | – |
| C5-V08 | Caudal real de BA1/BA2 (25 nominales) por el colector DN50, aspiración ≤ 60 kPa [EST], L 6/12/15 m | 23,8 / 20,9 / 19,8 m³/h ("~20") | 23,7 / 20,8 / 19,7 (L 12 m con 40 kPa: 16,1; con 80 kPa: 24,7) | −0,4 | ±3 % | OK [EST]: aun con 40 kPa queda ≥ 14,1 (HSC 10.3.5) | – |
| C5-V09 | Aspiración de emergencia DN65 (10.3.8) a la bomba de mar; Q máx con depresión ≤ 40 kPa | 43 m³/h; 18,3 kPa a 25 m³/h | 42,9; 18,3 (v 2,03 m/s); a 51,5 m³/h 54,5 kPa | 0,0 | ±2 % | OK. Texto 10.3.8 leído: excluye "bomba de achique, de propulsión o de aceite"; la bomba de mar del motor no es ninguna de ellas, pero la **aceptación del fabricante es [NV]** (plan B BA3) | A2 |
| C5-V10 | Rotura de manguera DN100 junto a la válvula, carga 0,38 m (criterio propio, no reglamentario) | 48,2 m³/h; 60 s → z 0,34 | Q = Cd A √(2 g h): Cd 0,62 → 47,9 (con Cd 0,6: 46,3; Cd 1,0 sería 77 = cota superior) | −0,6 | ±5 % | OK [EST] | – |
| C5-V11 | BA3: potencia hidráulica 25 m³/h × 350 kPa; corriente con η bomba 0,65/0,55 y motor DC 0,85 | 2 431 W; 183 / 217 A (236 A a 22 V) | 2 431 W; 183 / 217 A; 200/236 A a 22 V (con motor DC 0,80: 195/230 A) | 0,0 | ±1 % | OK (η de ficha NV) | – |
| C5-V12 | Presión de bomba de incendio 250 + manguera Ø38 × 15 m + colector DN65 + 2,1 m + lanza | boquilla Ø14,4; 59 + 19 + 21 + 15 = 364 → 350 kPa | boquilla Ø14,3; manguera 33 (lisa) – 78 kPa (ε 0,5 mm): presión 337–395 kPa | Ø −0,7; presión −4 (vs 364) | ±10 % | OK como orden de magnitud; **350 kPa es criterio de práctica [NV]** (HSC 7.7.5 no da presión) | A4: rotular que 350 kPa y 250 kPa en lanza no son HSC |
| C5-V13 | Autonomía del banco de BA3 (2 × 12 V 150 Ah en serie) | "~98 Ah útiles": 32 min a 183 A, 27 a 217 A, 25 a 236 A | Peukert (H = 20 h): n 1,1 → 36 / 30 / 27 min; n 1,2 → 26 / 21 / 19; n 1,3 → 19 / 15 / 14; n implícito en A4 = 1,13; 30 min a 217 A requiere ≈ 152 / 201 / 254 Ah | −19 a −44 con n 1,2–1,3 | ±10 % | **OBSERVACIÓN** (30 min = criterio propio de A4; no demostrado; ficha de baterías y de bomba NV) | A4/A3: no afirmar 27–32 min como "cumple"; A2: ficha 12 V 150 Ah (corriente continua admisible 1,45 C) y de bomba. Ana: opción (a)/(b)/(c) |
| C5-V14 | HSC 7.7.5.1: ≥ 2 bombas de fuentes independientes, cada una ≥ 25 m³/h y ≥ 2/3 de la de sentina (10.3.5/10.3.6); .2 incendio en un compartimiento no las deja todas fuera; .3 válvulas aisladoras fuera de máquinas | BA1/BA2 (PTO, E3) + BA3 25 m³/h eléctrica en E1; VA-1 sobre cubierta | Texto: 2 × 25 ≥ 9,4 → rige 25; BA3 en E1 sobrevive a incendio en E3; colector de cubierta con VA-1 cumple .3; .4 dos bocas (2 × 12,5 m³/h = 25) y .5 mangueras 10 m mín., ≤ 15 m en máquinas, ≤ 20 m otros: bien citadas | – | – | OK (lectura correcta). BA1/BA2 por PTO [NV] | – |
| C5-V15 | Rebose por el venteo DN65 a 250 L/min (llenado DN50 1,96 m/s) | 12,8 kPa = columna z 3,39 m; DN50 17,2 kPa (z 3,92); 125 L/min z 3,16 | estática 10,17 + dp 2,58 = 12,7 kPa = z 3,39; DN50 17,2 (z 3,92); 125 L/min z 3,16; relación de áreas 1,61 | −0,8 | ±3 % | OK | – |
| C5-V16 | Altura de proyecto de C3 (ABS 3-2-2/9.1: 2/3 tapa→rebose, 2/3 a la cubierta, ≥ 0,46 m sobre la tapa) y prueba | "altura de proyecto de C3 2,67 m" | C3 usa z_vent 2,93 → **2,572 m**; con 3,077 → 2,670 m; pt z 0,2: 25,0 (2.ª ec. con nxx 1,0; C3 con su n_cg: 37,4) no cambia; paneles z_inf 1,6 / 1,857: 9,5 → 10,5 / 7,0 → 8,0 kN/m²; prueba ≥ z 4,26 | +3,8 (altura); +11 / +14 (paneles altos) | ±1 % | **DISCREPANCIA MENOR** (rótulo y z_vent de C3 desactualizados; no afecta el espesor gobernante) | A4 (dueño de C3): z_vent 2,93 → 3,077 en `p_tanque` y verificar los paneles altos del TF y la tapa; corregir "2,67" |
| C5-V17 | Escape húmedo DN250: gas 0,94 kg/s; calor 500 → 90 °C; agua mínima | 0,936 kg/s; 422 kW; 6,6 m³/h | 0,935; 422 kW; 6,9 m³/h (sin evaporación) | +4 | ±10 % | OK [EST] | – |
| C5-V18 | Contrapresión DN250 / DN200 a plena carga y ralentí [EST ±40 %] | DN250 2,1 / 6,7 kPa (A4); 1,8 / 9,5–9,6 (A3); DN200 5,1 / 9,7 | DN250 plena carga 1,2 (monofásica) → 2,3–3,5 (×2–3 bifásico); DN200 2,9 → 5,9–8,8; ralentí: columna 4,8 (50 %) – 9,55 kPa (lleno), fricción despreciable | plena carga ≈ −30…+65 (dentro de ±40 % de A4 salvo el extremo) | ±40 % | **OBSERVACIÓN**: A3 correcto; el 6,7 de A4 suma 1,9 kPa inexistentes a ralentí; límite 10 kPa [NV] sin margen si el riser se llena | A4: corregir C5-61 a "4,8–9,6 kPa a ralentí"; A2: guía D16 |
| C5-V19 | Masa del escape | 189 (A4, C5-63) / 177 (A3) → adoptado 200 [EST ±35 %] | 74+24+28+16+20+15 = 177; manguera (4,75 kg/m × 16,2 m) 77 kg → 207 kg; inox Ø254×1,5 (9,40 kg/m) 152 kg → 282 kg | −6 (189 vs 177) | ±35 % | **OBSERVACIÓN**: 200 solo con manguera; con inox queda corto 30–40 %. Citas HSC 10.8.2/10.8.3 ausentes | A4: corregir "189" y rotular el supuesto de material; citar 10.8.2/10.8.3 |
| C5-V20 | Neto de pesos C5 (52 partidas de A3, ajustes de A4-241 incluidos) | +796,6 (A4) / +796,5 (A3); con escape +996,6; bruto 1 368 kg | +796,60 y +996,60 kg; bruto 1 368,6; retiros −572 (C0 −462, C4-15 −110) | 0,0 | ±1 kg | OK. Banda: A4 +558…+1 036 es ±30 % del neto; ±30 % del bruto (1 369 kg) con retiros fijos da +386…+1 207 kg (sin escape) | A4: rotular la banda |
| C5-V21 | Masas físicas de partidas grandes: tubo Ø22×2 32 m; agua en mangueras DI 102; glicol; aceite; colector DN65 | 32,2; 138,2; 127,2; 102,1 + 35,2; 130,2 (con canaleta) | 31,8; 138,2; 127,2; 102,1 + 35,2; agua 73,9 + tubo ≈ 41 (1,9 kg/m; Al Ø76×3,5 daría 2,16) | −1,2…0 | ±3 % | OK (volúmenes de aceite y glicol [EST], fichas NV) | – |
| C5-V22 | Centros (margen absorbe; centro x 8,78, z 1,75): C5 con escape sobre C1 | dLCG −12,70 cm, dKG −0,19 cm (A3-242); acumulado LCG 8,099 m, KG 1,796 m, TCG −2,76 cm | −12,70 cm; −0,19 cm; dTCG +0,09 → TCG −2,76 cm; LCG 8,0989; KG 1,7960 | 0,0 | ±0,1 cm | OK | – |
| C5-V23 | Acumulado C4 + C5 y margen | +2 039 kg = 55 % de 3,73 t; quedan 1,69 t = 6,8 % de la rosca (sin escape +1 839 kg, 49 %) | 2 039 kg = 54,6 %; 1,693 t = 6,80 %; 1 839 kg = 49,3 % | 0,0 | ±0,5 % | OK (aritmética). **6,8 % < criterio interno 15 %: decide Ana** (no es discrepancia de cálculo) | – |
| C5-V24 | T, asiento, GMc de C1 y mínimo | asiento 9,9 → 12,9 cm por popa (límite 17); GMc C1 2,907; mínimo E3-C5 2,447 (regla ≥ 2,25–2,30) | asiento 13,19 (mi sesgo +0,22 → 12,97); GMc C1 2,913; E3-C5 2,445; 18 condiciones: máx /ΔT/ 0,0003 m, /ΔLCG/ 0,0001, /ΔKGv/ 0,0003, /ΔGMc/ 0,0055 m | GMc +0,2 / −0,1 | ±0,5 % | OK | – |
| C5-V25 | K1–K9, 18 condiciones, variante A (mástil 1,6 m² a z 7,0; +3 descargas del espejo y boca del escape como aberturas) | cumplen todas (168 criterios): K1 +2,297 (E3-C5), K2 +0,515, K3 29,0° (C8), K4 +0,170, K5 +0,110, K6 +0,274, K7 +0,197 (C7), K8 +33,8° (C1), K9 +2,94 (I1) | cumplen todas: K1 +2,295, K2 +0,514, K3 mín 44,0° (C2, C8, E2-C1, E3-C1; = margen 29,0° sobre 15° de A4 en C8), K4 +0,170, K5 +0,109, K6 +0,274, K7 +0,195 (C7), K8 +34,32° (C1), K9 +2,94 (I1) | máx /Δ margen/: K1 +0,0055; K2 −0,0014; K4 −0,0003; K5 −0,0003; K6 −0,0007; K7 −0,0020; K9 +0,0017; K8 +0,70° | ±0,01 (K1–K7, K9); ±1° (K8) | OK. K3: A4 informa el margen sobre 15° (HSC A8 1.5), yo el ángulo (44,0° = 29,0 + 15): coinciden | – |
| C5-V26 | K8 con las aberturas nuevas (descargas del espejo x 0, /y/ 0,46 z 1,75 y 0,75 z 1,90; boca del escape x 0,15, /y/ 1,40, z 2,90) | peor +33,8° (C1) con las 3 descargas y la boca; A3: +35,2° (C3) | θf de las nuevas ≥ 88° (C1: 89,8 / 89,4 / 88,3; DN100 no se sumerge en E3-C5, L0, C7); gobierna TF_LLENADO_E 74,3° (C1) y 75,5° (C3); control sin aberturas nuevas: mismo peor valor | +0,5° (sesgo propio) | ±1° | OK: las aberturas nuevas **no gobiernan** K8 | – |
| C5-V27 | Sensibilidad (C1 / E3-C5): C5 bruto ±30 % [EST] (±471 kg, el margen absorbe) y margen que NO absorbe (+997 kg en W) | – | +30 %: GMc 2,947 / 2,479, asiento +15,04 cm (C1); −30 %: GMc 2,878 / **2,412**, asiento 11,35; sin absorber: GMc 2,909 / 2,461, T +1,4 cm (0,9845 m) | – | regla GMc ≥ 2,25–2,30; asiento ≤ 17 | OK: mínimo 2,412 y asiento 15,0 (14,8 sin sesgo) dentro de los límites | – |
| C5-V28 | Descargas del espejo vs flotación final de avería del espejo (1,72–2,01 m, A4-113) | las 3 bocas quedan bajo la flotación de avería: dependen de la retención de cierre positivo | z 1,75 y 1,90 quedan **sumergidas con 2,01 m** (+26 / +11 cm) y con 1,72 m la DN100 queda 3 cm sobre y la DN65 18 cm sobre; el escape (z 2,90) queda 0,89–1,18 m sobre | – | – | OK (lectura precisa: depende del caso de avería; cuello de ganso del escape no) | A3/A4: indicar en el plano qué caso de avería sumerge cada boca |
| C5-V29 | Ventilación de E3 [REF]: 56 kW (2 %) → 8 380 m³/h → 0,58 m² a 4 m/s | 8 380 m³/h; 0,58 m² | con 2 %: 8 380; 0,58; con 3 % (42 kW por motor de C5-21): 12 570 m³/h; 0,87 m² | +50 | ±30 % [REF] | **OBSERVACIÓN** (inconsistencia interna 2 % vs 3 %) | A4: aclarar; A3: no fijar 0,58 m² |
| C5-V30 | Cita HSC 7.5.3 y "sin tanque diario" (C5-04, C5-09) | válvula directamente en el tanque, cerrable desde fuera del espacio; 4 válvulas (suministro y retorno por TF); tanques "almacenamiento, decantación o uso diario" | Texto: coincide (l. 3289–3293); 10.2.4.5 remite a 7.5.3; ninguna cláusula exige tanque de servicio (10.2.7.1 y .3 solo regulan los de servicio diario si existen); 10.2.4.7.1 y 10.2.4.8 (sondeo y venteo fuera de máquinas) bien aplicadas | – | – | OK (bien leída; la válvula de retorno es más estricta que el texto) | – |
| C5-V31 | Cita HSC 10.3.8 y 10.3.5–10.3.7, 10.3.15, 10.4, 10.3.14 | "mayor bomba a motor que no sea de achique…"; 10.4.1/.2 sin lastre | Texto completo: "…que no sea una bomba de achique de sentina, una bomba de propulsión o una bomba de aceite" (A4 cita con puntos suspensivos; no cambia la conclusión); 10.3.15 (retenciones) ✓; 10.3.14 (≥ 8 t/h) solo rige sin colector ✓; 10.4.1/.2 ✓ (no hay lastre) | – | – | OK | – |
| C5-V32 | Cita Ord. 5/03 Ap. I 1.3.13 (OM_5-03, l. 596–613) | a) retención con cierre seguro e indicador; c) accesorios de acero, bronce u otro dúctil aprobado; tramos entre forro y válvulas de acero (otro material por la Administración en buques no de acero) | Texto coincide. Precisiones: a) **no se exige válvula si el tubo tiene espesor suficiente y no hay riesgo de ingreso de agua** (A4 no menciona la excepción); b) permite mandos locales con indicador en máquinas tripuladas; la regla habla de descargas "bajo la cubierta de trabajo" y de "buques", no de HSC | – | – | OK (bien leída; excepción de a) omitida, no cambia lo adoptado) | A4: citar la excepción como alternativa a consultar con Prefectura |

### Pendiente / no verificado en esta ronda (no es discrepancia)
- [NV]: fichas D16 MH (calor cedido, bomba de mar, PTO, contrapresión, depresión de combustible, volúmenes de cárter/glicol) y ZF 2050 A; ficha de BA1/BA2/BA3 (η, curva), baterías 12 V 150 Ah (descarga continua), Ord. 1/20, 3/05, 8/99, MARPOL, ABS HSC Parte 4, ISO 15540/15541, simbología de planos (A3).
- No recalculado: trazados 3D y holguras (R6c/R6d/R6e, 0,017–0,21 m del escape, acceso a gatas bajo el escape: observación abierta de A3-243), evacuación 174,9 s, plano C5_01…04, caudal de CO₂ (C4), longitudes de tubo (127 m de A4 vs 104 m del modelo de A3: ~26 kg no acreditados, criterio simétrico de A4-241), K de accesorios y depresión admisible de la bomba (supuestos [EST] de A4 usados como dato).

A3APAISADO

# Anexo A. Planos de C5

Los planos (`.dxf` de AutoCAD con capas normalizadas, `.pdf` vectorial y `.png`) están en `entregables/C5/planos/`. Escala sugerida 1:50 (cotas en metros en el modelo; el DXF está en milímetros). Cada plano trae el rótulo de entrega con [completar: alumna/legajo/fecha] y una nota [NV]; los rótulos que se superponían en C5_02 y C5_04 se reposicionaron en el generador (`scripts/gen_planos_c5.py`) sin cambiar su contenido.

VISTA|entregables/C5/planos/C5_01_combustible.png|Plano C5_01: sistema de combustible (planta, perfil, esquema funcional con sentido de flujo, lista de símbolos y notas).

VISTA|entregables/C5/planos/C5_02_refrigeracion.png|Plano C5_02: sistema de refrigeración y escape húmedo (planta, perfil, esquema por motor, lista de símbolos y notas).

VISTA|entregables/C5/planos/C5_03_lubricacion.png|Plano C5_03: sistema de lubricación, trasiego y descarga de aceite usado.

VISTA|entregables/C5/planos/C5_04_achique_lastre_incendio.png|Plano C5_04: achique, lastre (no aplica) e incendio, con colector de cubierta, VA-1 y canaletas CAN-1…3.

VERTICAL

# Anexo B. Rutas de tuberías y pasamamparos (A3)

Las 34 tuberías con ruta real del modelo de A3 (`calculos/agente3/salida_c5/c5_rutas.csv`) y las penetraciones de mamparos (`c5_penetraciones.csv`). Las longitudes y holguras son del modelo geométrico de A3 (sin interferencias salvo extremos de conexión; holgura mínima al cielo 0,05 m en el bucle DN100 de la v1; v2: bucle a z 2,00, holgura 0,25 m).

TABLA|Tuberías con ruta real (A3, `c5_rutas.csv`)
| Tubería | Servicio | Función | DN | Material | L [m] | Flujo |
|---|---|---|---|---|---|---|
| F_S_E | COMB | suministro | 20 | inox 316L Ø22x2 | 0,72 | TF_E -> VCR -> prefiltro |
| F_S2_E | COMB | suministro | 20 | inox 316L Ø22x2 | 1,9 | prefiltro -> BH2 -> motor E |
| F_R_E | COMB | retorno | 20 | inox 316L Ø22x2 | 3,6 | motor E -> BH2 -> VCR -> TF_E |
| F_S_B | COMB | suministro | 20 | inox 316L Ø22x2 | 0,72 | TF_B -> VCR -> prefiltro |
| F_S2_B | COMB | suministro | 20 | inox 316L Ø22x2 | 1,9 | prefiltro -> BH2 -> motor B |
| F_R_B | COMB | retorno | 20 | inox 316L Ø22x2 | 3,6 | motor B -> BH2 -> VCR -> TF_B |
| F_X_S | COMB | cruce suministro | 20 | inox 316L Ø22x2 | 6,28 | selector E <-> selector B |
| F_X_R | COMB | cruce retorno | 20 | inox 316L Ø22x2 | 3,96 | selector retorno E <-> B |
| F_T | COMB | trasiego | 25 | inox 316L Ø28x1,5 | 1,1 | cruce de suministro -> bomba de trasiego (BT) |
| F_LL_E | COMB | llenado | 50 | Al 5083 Ø57x2,5 | 1,04 | boca de llenado cubierta -> TF_E |
| F_V_E | COMB | venteo/rebose | 50 | Al 5083 Ø57x2,5 | 1,27 | TF_E -> cabeza de venteo (gooseneck) z 3,077 |
| R_A_E | REFR | aspiracion | 100 | manguera reforzada DI 102 + tubo Al | 4,9 | cajon de mar -> VF en linea (cara de proa del cajon) -> colador -> bomba del motor E  [A3-242: ruta con VF horizontal] |
| R_D_E | REFR | descarga | 100 | tubo Al Ø114x4 + tramos de manguera | 7,28 | motor E -> bucle (apice z 2,00, A4-236 f) -> BH2 -> BH1 -> espejo |
| R_S_E | REFR | sello de eje | 12 | cobre-niquel Ø16x1 | 1,84 | derivacion DN12 a sello/prensaestopa BH2 eje E |
| B_D_E | ACHI | descarga de BA a la linea de descarga de refrigeracion DN65 | 65 | Al 5083 Ø76x3 | 3,83 | BAE (modo achique) -> retencion -> descarga de refrigeracion DN100 (aguas abajo del bucle) |
| F_LL_B | COMB | llenado | 50 | Al 5083 Ø57x2,5 | 1,04 | boca de llenado cubierta -> TF_B |
| F_V_B | COMB | venteo/rebose | 50 | Al 5083 Ø57x2,5 | 1,27 | TF_B -> cabeza de venteo (gooseneck) z 3,077 |
| R_A_B | REFR | aspiracion | 100 | manguera reforzada DI 102 + tubo Al | 4,9 | cajon de mar -> VF en linea (cara de proa del cajon) -> colador -> bomba del motor B  [A3-242: ruta con VF horizontal] |
| R_D_B | REFR | descarga | 100 | tubo Al Ø114x4 + tramos de manguera | 7,28 | motor B -> bucle (apice z 2,00, A4-236 f) -> BH2 -> BH1 -> espejo |
| R_S_B | REFR | sello de eje | 12 | cobre-niquel Ø16x1 | 1,84 | derivacion DN12 a sello/prensaestopa BH2 eje B |
| B_D_B | ACHI | descarga de BA a la linea de descarga de refrigeracion DN65 | 65 | Al 5083 Ø76x3 | 3,83 | BAB (modo achique) -> retencion -> descarga de refrigeracion DN100 (aguas abajo del bucle) |
| E_ESC_E | ESCAPE | escape humedo DN250 | 250 | acero inox 316L fino o silicona reforzada DI 254 (camisa) | 7,61 | turbina motor E -> codo-mezclador -> BH2 -> BH1 -> riser x 0,15 -> cuello de ganso z 2,90 (antirretorno, deflector a popa); tramo bajo ESC_MOT desmontable (brida) |
| E_ESC_B | ESCAPE | escape humedo DN250 | 250 | acero inox 316L fino o silicona reforzada DI 254 (camisa) | 7,61 | turbina motor B -> codo-mezclador -> BH2 -> BH1 -> riser x 0,15 -> cuello de ganso z 2,90 (antirretorno, deflector a popa); tramo bajo ESC_MOT desmontable (brida) |
| L_B | LUBR | trasiego aceite babor | 15 | inox 316L Ø20x2 | 3,48 | manifold -> carter/reductor ME_B (reversible) |
| L_X | LUBR | cruce aceite a estribor | 15 | inox 316L Ø20x2 | 5,79 | manifold -> carter/reductor ME_E (reversible) |
| L_TS | LUBR | aceite usado a ACEITE_SUCIO (TAC_S) | 15 | inox 316L Ø20x2 | 1,16 | manifold -> TAC_S (aceite usado) |
| L_TL | LUBR | aceite limpio desde ACEITE_LIMPIO (TAC_L) | 15 | inox 316L Ø20x2 | 0,54 | TAC_L -> manifold |
| B_COL | ACHI | colector de achique DN50 | 50 | Al 5083 Ø57x3 | 9,0 | sentinas E1 -> E2 -> E3 (bajo piso, y 0) |
| B_O3 | ACHI | descarga de BA3 (E1) al espejo DN65 | 65 | Al 5083 Ø76x3 | 2,34 | BA3 (modo achique de E1) -> retencion de cierre positivo -> espejo |
| B_EM | ACHI | aspiracion de emergencia E3 DN65 | 65 | Al 5083 Ø76x3 | 0,29 | sentina E3 -> inyeccion a la bomba de mar del motor (10.3.8) |
| I_COL_E | INCE | colector de incendio DN65 | 65 | Al 5083 Ø76x3 | 11,1 | colector de cubierta estribor (x 1,9 -> 13,4) |
| I_RIS | INCE | subida E3 -> cubierta DN65 | 65 | Al 5083 Ø76x3 | 2,47 | BA1/BA2 -> VA-1 (cubierta) |
| I_BA3E | INCE | BA3 (E1) -> cubierta estribor DN65 | 65 | Al 5083 Ø76x3 | 3,44 | BA3 -> colector de cubierta (fuera de E3); pasa BH1 a z 2,25 (A3-242: subido desde 2,10 por el escape) |
| I_BA3B | INCE | BA3 (E1) -> H3 babor DN65 | 65 | Al 5083 Ø76x3 | 3,26 | BA3 -> hidrante H3 (babor) cruzando E1 sobre los servos |

TABLA|Pasamamparos (A3, `c5_penetraciones.csv`; v1: BH1 4, BH2 10, BH3 1; con el escape v2: BH1 6, BH2 12, BH3 1)
| Tubería | Servicio | DN | Mamparo | /y/ [m] | z [m] |
|---|---|---|---|---|---|
| F_S2_E | COMB | 20 | BH2 | 1,96 | 1,1 |
| F_R_E | COMB | 20 | BH2 | 1,74 | 1,2 |
| F_S2_B | COMB | 20 | BH2 | -1,96 | 1,1 |
| F_R_B | COMB | 20 | BH2 | -1,74 | 1,2 |
| R_D_E | REFR | 100 | BH1 | 0,46 | 1,9 |
| R_D_E | REFR | 100 | BH2 | 0,46 | 1,97 |
| R_D_B | REFR | 100 | BH1 | -0,46 | 1,9 |
| R_D_B | REFR | 100 | BH2 | -0,46 | 1,97 |
| E_ESC_E | ESCAPE | 250 | BH1 | 1,4 | 1,97 |
| E_ESC_E | ESCAPE | 250 | BH2 | 1,4 | 2,01 |
| E_ESC_B | ESCAPE | 250 | BH1 | -1,4 | 1,97 |
| E_ESC_B | ESCAPE | 250 | BH2 | -1,4 | 2,01 |
| L_B | LUBR | 15 | BH2 | -0,97 | 1,62 |
| L_X | LUBR | 15 | BH2 | 0,97 | 1,62 |
| B_COL | ACHI | 50 | BH1 | 0,0 | 0,45 |
| B_COL | ACHI | 50 | BH2 | 0,0 | 0,45 |
| I_COL_E | INCE | 65 | BH2 | 2,45 | 2,61 |
| I_COL_E | INCE | 65 | BH3 | 2,45 | 2,61 |
| I_BA3E | INCE | 65 | BH1 | 2,45 | 2,25 |
