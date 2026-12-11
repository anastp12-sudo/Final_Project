CARATULA|Alumna / grupo: [completar]|Docente / cátedra: [completar]|Fecha de entrega: [completar]|Legajo: [completar]|Autoría: [completar: nombre de la alumna]|Base: C0 v14 con cierres C4 v3.1 y C5 v3.1 (opción convencional pedida por la alumna; A4-243…252 y A3-245…255); cifras desde `valores_canonicos_C5.md` (v3.1, 2026-12-11)|Estado: propuesta para la alumna (versión C5 v3.1, 2026-12-11), con las decisiones de la sección 11 resueltas por su pedido, las pocas que siguen abiertas y los pendientes [NV] declarados (sección 12)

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
| BA1, BA2, BA4 | bombas de achique: BA1/BA2 eléctricas 24 V de 16 m^{3}/h (sin toma de fuerza); BA4 de servicio con separador | – |
| BI1, BI2 | motobombas diésel autónomas de incendio de 25 m^{3}/h a 380 kPa, en E1 y E5 | – |
| WL | silenciador waterlift del escape húmedo (uno por línea, en E1) | – |
| VF, SC, ST | válvula de fondo, cajón de mar y colador | – |
| NRV | válvula de retención de cierre positivo | – |
| VA-A, VA-B | válvulas aisladoras del colector de incendio, sobre cubierta (x 7,6 y x 12) | – |
| H1…H3 | hidrantes | – |
| TF_E, TF_B | tanques de combustible de estribor y de babor (2 × 2 157 L útiles) | L |
| E1…E6, BH1…BH5 | espacios y mamparos estancos del arreglo general de C0 | – |
| Δ, LCG, KG, GMc | desplazamiento, centro de gravedad longitudinal y vertical, altura metacéntrica corregida | t, m |
| [NV], [EST], [REF] | no verificado en el repositorio; estimado (±30 %); referencia / orden de magnitud | – |

# Resumen

Este informe es la memoria técnica de los **sistemas auxiliares de máquinas** de la lancha de prácticos (L_{OA} 21,00 m, Δ 34,404 t, 2 × Volvo Penta D16 MH 551 kW a 1 900 rpm con inversores ZF 2050 A, hélice de paso fijo, 8 prácticos + 3 tripulantes, 21 kn, 300 MN). Contiene el esquema funcional de combustible, refrigeración, lubricación y achique/lastre/incendio (planos C5_01 a C5_04), la verificación de diámetros y caudales con fórmulas numeradas, las normas aplicadas y cómo se implementaron, y el efecto sobre pesos, estabilidad y autonomía. **Esta es la versión C5 v3.1:** la alumna pidió «la opción más convencional y sin complicaciones», y con ese criterio se resolvieron las decisiones que la v2 había dejado abiertas (motobombas diésel autónomas en lugar de una electrobomba con banco, achique eléctrico sin toma de fuerza, escape húmedo con silenciador waterlift, colector de incendio sobre cubierta). Las cifras son las canónicas de `valores_canonicos_C5.md` v3.1 (A4, acordada con A3 en A4-243…252 / A3-245…255). Resultados principales:

- **Combustible.** Sin cambios respecto de la v2: consumo de **139,4 L/h por motor** al MCR y **248 L/h = 11,80 L/MN** a 21 kn [REF]; **4 249 L necesarios con reserva del 20 % contra 4 315 L útiles (+1,6 %)**, es decir 366 MN totales y 305 MN con reserva [REF / orden de magnitud]. Sin motor auxiliar ni tanque diario; 4 válvulas de cierre rápido con mando desde cubierta (HSC 7.5.3). Las cañerías de cruce (F_X) pasan por encima del escape a z 2,26 m.
- **Refrigeración.** Circuito cerrado agua-glicol 50 % por motor con **agua de mar abierta** (bomba acoplada al motor): **375 kW por motor [EST ±25 %]**, **51,5 m^{3}/h** de diseño, tuberías **DI 102 mm a 1,75 m/s**, dos cajones de mar con válvula de fondo en línea y **dos descargas DN100 por el espejo** (desaparece la DN65 de la BA3) con retención de cierre positivo (Ord. 5/03 Ap. I 1.3.13 a).
- **Lubricación.** Sin cambios: cárter de 50 + 8 L por motor y 20 L por reductor [EST; fichas NV]; primera carga 156 L = 137 kg; reserva limpia de 118 L; descarga de aceite usado a tierra. La línea L_X cruza sobre el escape a z 2,26 m.
- **Achique.** Colector **DN50** (46,6 mm según HSC 10.3.6) con **BA1/BA2 eléctricas de 24 V y 16 m^{3}/h, sin toma de fuerza** (2,26 m/s en DN50 ≥ 2,0 m/s; 28 A cada una), aspiración de emergencia a la bomba de mar de cada motor (10.3.8) y BA4 con separador de 15 ppm. **Lastre: no aplica.**
- **Incendio.** **Dos motobombas diésel autónomas idénticas, BI1 en E1 y BI2 en E5, de 25 m^{3}/h a 380 kPa** (la presión necesaria es 362–366 kPa: el 350 kPa de la v2 no la cubría), con tanque, batería y arranque propios; ninguna está en E3 (HSC 7.7.5.1-.2). Colector DN65 sobre cubierta de BI1 a BI2 con 3 hidrantes y 2 válvulas aisladoras, **sin subida desde E3**.
- **Escape de gases** (faltaba en C0/C1): escape húmedo DN250 por motor a **|y| 1,00, z 2,00** con **silenciador waterlift en E1** y cuello de ganso con boca a z 2,90 m; libera el pasillo entre baterías y tanques (la observación de acceso «a gatas» de la v2 queda cerrada).
- **Efecto global.** Peso neto de C5: **+919 kg sin escape y +1 285 kg con escape (tubo 200 + waterlift 166)** [EST ±30 %]; acumulado C4 + C5 **+2 327 kg = 62 % del margen de 3,73 t**; quedan **1,40 t = 5,6 % de la rosca** (el criterio interno del 15 % **ya se incumplía desde C4**; la opción convencional cuesta unos 290 kg más que la v2). LCG 8,176 → **8,091 m**, KG 1,768 → **1,795 m**, asiento 9,9 → **13,2 cm por popa** (límite 17 cm), GMc de C1 **2,913 m**; K1–K9 cumplen en las 18 condiciones, sin incumplimientos (mínimo GMc 2,453 m en E3-C5).
- **Decisiones:** resueltas por pedido de la alumna: bomba de incendio, achique, colector de cubierta, silenciador y acceso bajo el escape. **Siguen abiertas:** altura de la boca del escape y margen del 15 % (sección 11). **Pendientes [NV]:** Ord. 1/20, 3/05 y 8/99, MARPOL, ABS HSC Parte 4, ISO 15540/15541, fichas del D16 MH, del ZF 2050 A, de la motobomba, del waterlift y de la bomba de achique, y simbología de cátedra (sección 12).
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
| HSC 10.8.2 y 10.8.3 | entrada de gases de escape en espacios con dotación; escape a través del casco cerca de la flotación con medidas contra la entrada de agua | escape húmedo con waterlift y cuello de ganso con antirretorno, boca a z 2,90 m sobre la flotación final de avería (sección 7) |
| HSC 7.5.2, 7.5.4, 10.2.2, 10.2.4.9 | materiales de tuberías de combustible y aceite, flexibles aprobados solo al motor, pantallas contra chorros | inox 316L Ø22×2 y Ø20×2, flexibles solo al motor, bandejas de goteo |
| HSC 10.2.5 | tanques de aceite < 500 L sin válvulas remotas; ventilación del cárter | tanques de aceite limpio y sucio de 120 L sin válvulas remotas |
| HSC 10.3.5, 10.3.6, 10.3.7, 10.3.8, 10.3.12, 10.3.14, 10.3.15 | caudal mínimo de bombas de achique (v ≥ 2 m/s en el colector), diámetro del colector, ramales con colador y retención, aspiración de emergencia, alarmas de nivel | colector DN50 (EQ 16 y 17), BA1/BA2 eléctricas de 16 m^{3}/h (2,26 m/s), ramales DI 25–40, aspiración de emergencia a la bomba de mar de cada motor, 8 flotadores de sentina con panel (sección 6) |
| HSC 10.3.9 | válvula de fondo accesible con husillo hasta el piso | válvula de fondo en línea con eje horizontal y vástago al piso (sección 4.3) |
| HSC 10.4 | lastre: solo regula las naves que lo tienen | no aplica (sección 6.5) |
| HSC 7.7.5.1-.3 | ≥ 2 bombas de incendio independientes de ≥ 25 m^{3}/h; un incendio no debe dejarlas todas fuera; válvulas aisladoras fuera del espacio de máquinas | dos motobombas diésel autónomas BI1 (E1) y BI2 (E5), ninguna en E3; colector sobre cubierta que no atraviesa ningún espacio de máquinas, con 2 aisladoras (sección 6.3) |
| Ord. 5/03 Ap. I 1.3.13 a (F40) | toda descarga que atraviese el casco desde espacios bajo la cubierta de trabajo lleva retención automática con medio seguro de cierre accionable desde lugar accesible | las 2 descargas DN100 del espejo llevan retención de cierre positivo con indicador y chapaleta; las válvulas de fondo y descarga son de bronce |
| Ord. 4-17 4.7.1-4.7.2 y 4.9.4 | alarmas visuales y sonoras de baja presión de aceite y alta temperatura de refrigeración en timonera y sala de máquinas; instrumentos; alimentación eléctrica | alarmas e instrumentos en E3 y timonera; verificación de cargas del alternador (sección 8.4) |
| Ord. 4-17 4.8 | requisitos para combustibles con punto de inflamación < 60 °C | **no aplica**: el combustible es gasoil (PI > 60 °C), lo que además permite no calefaccionar ni separar |
| Ord. 3/79 | normas de navegación para embarcaciones de alta velocidad | se leyó el texto local (F42): no contiene requisitos de sistemas auxiliares; solo clasifica a la lancha como de alta velocidad y fundamenta el uso de la regla NGV/HSC |
| Ord. 7/94 3.6 | caja de cadenas con medios de drenaje; fuera del pique no puede drenar a espacios bajo cubierta | drenaje por gravedad al mar con retención desde la caja de cadenas (se achica solo el pique, por gravedad y bomba manual) |
| Ord. 3/18 8.11.4.1 b | el ejercicio de incendio exige poner en marcha una bomba usando por lo menos dos chorros | dos hidrantes simultáneos de 12,5 m^{3}/h cada uno (25 m^{3}/h) por el colector de cubierta, alimentado por BI1 y BI2 |
| ABS HSC Parte 3 (texto local); Parte 4 | Parte 4 (tuberías, bombas, sentinas, combustible) [NV] | no se pudo contrastar: pendiente (sección 12) |

## 1.3 Fuentes de verdad y método

- Cifras canónicas: `calculos/agente4/c5_salida/valores_canonicos_C5.md` **v3.1** (A4, ronda 3 y su segunda ronda; respaldos v1, v2 y v3 en la misma carpeta) y decisiones **A4-243…252 / A3-245…255** con el protocolo de debate A3–A4 de CLAUDE.md. Lo marcado «acordada» fue ratificado por ambos; lo «propuesta» espera a la otra parte o a la alumna. Las decisiones A3-232…244 / A4-224…242 siguen vigentes en lo que la v3.1 no cambia. **A3-253…255 (cruces a z 2,26, aberturas de E3, alarma del mezclador) están a la espera de la revisión de A4.**
- Cálculos reproducibles en `calculos/agente4/c5_salida/` (`c5_01` a `c5_07_pesos_v3`, `c5_r2_01` a `c5_r2_03`, `c5_r3_01` a `c5_r3_04`, `c5_k1k9_v3`) y en `calculos/agente3/salida_c5/` (`c5_245_revision`, `c5_245_k1k9`, rutas, penetraciones, ítems de peso, `c5_aberturas_C1_v3.csv`). Se copian a `modelo/` del entregable.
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
- **Auxiliares:** no hay motor auxiliar; el consumo de los alternadores (1,9 kW + 0,08 kW) suma **0,7 L/h (+0,28 %)** al de propulsión. Las motobombas de incendio BI1/BI2 llevan **tanque propio de 15 L** y no toman del combustible de los motores.
- **Cruces sobre el escape (v3.1):** los tramos de cruce F_X_S/F_X_B (suministro de la banda opuesta) y F_X_R (retorno) pasan **por encima** del escape húmedo (|y| 1,00, z 2,00) a **z 2,26 m** (z 2,25 en x 5,32), con 0,051–0,063 m al escape aislado y 0,052–0,070 m al cielo (A3-253; A4-249). La superficie del escape aislado queda a 54–61 °C en servicio (186 °C si falla la inyección de agua, de ahí la alarma del mezclador): el tubo de combustible a 0,03 m sube 3,4 K, margen > 160 K a la autoignición del gasoil [NV]. Los cruces van **continuos, sin juntas ni uniones** sobre la camisa estanca del escape, que protege del goteo y la condensación (sección 7.3).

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
- **Descargas:** **2 pasacascos DN100 en el espejo** (refrigeración de cada motor, a la que se unen aguas abajo del bucle las descargas de BA1/BA2) a |y| 0,46, z 1,75 m (0,77 m sobre la flotación de proyecto), cada uno con retención de cierre positivo con indicador y chapaleta (Ord. 5/03 Ap. I 1.3.13 a). **La DN65 de la BA3 desaparece en la v3.1**: una abertura menos bajo la flotación final de avería. **Bucle interior con ápice a z 2,00 m** (1,02 m sobre la flotación; holgura al cielo 0,25 m), con tramo bridado desmontable sobre ESC_MOT. No hay tomas ni descargas en el fondo a proa del espejo en x 0–3,0 (túneles de hélice). La prueba de BI1 y BI2 se hace por un hidrante, sin descarga propia.
- **Ejes paralelos:** las líneas de mar corren a |y| 0,45–0,50, sin cruzar los ejes (|y| 1,10), con tendido aéreo a z 1,6–2,2 m sobre las baterías; una derivación DN12 (5 L/min [EST]) lubrica el sello del eje en BH2; el arbotante se lubrica con agua de mar.
- **Materiales:** válvulas de fondo y de descarga de bronce con aislante dielectrico respecto del casco de aluminio; tramos pasacasco cortos de Al 5083 soldados al forro; mangueras de refrigeración reforzadas resistentes al fuego en E3; ánodos Al-Zn-In en los cajones.

## 4.2 Verificación de caudales y diámetros

El calor cedido al agua de mar por motor se estima con fracciones de práctica (**no de la ficha**, ±25 %):

EQ|10|Q_{c} = (0,40 + 0,25 + 0,03) · P = 220 + 138 + 17 = 375 kW por motor  (0,68 P; 27 % de la energía del combustible, 1 405 kW)

(camisa y aceite 0,40 P; postenfriador 0,25 P; reductor 0,03 P). El caudal de agua de mar con un salto de 8 K y un +25 % por incertidumbre del calor:

EQ|11|Q_{m} = f_{q} · Q_{c} / (ρ_{m} · c_{p} · ΔT) = 1,25 · 375 / (1 025 · 4,0 · 8) = 0,0143 m^{3}/s = 51,5 m^{3}/h = 14,3 L/s por motor  (nominal 41,2 m^{3}/h = 0,075 m^{3}/h por kW)

El caudal **real** lo da la bomba del motor [NV]; las tuberías deben pasar el de la bomba. Velocidad en la tubería de **DI 102 mm (4 pulgadas)**:

EQ|12|v = 4 Q_{m} / (π · DI^{2}) = 4 · 0,0143 / (π · 0,102^{2}) = 1,75 m/s  (≤ 2,0 m/s en aspiración, práctica)

Con DI 89 daría 2,30 m/s (no cumple el criterio de práctica) y con DI 76, 3,16 m/s. Pérdidas: aspiración (L 3,0 m a 4,9 m con la válvula en línea, ΣK = 5,15: rejilla 1,5, válvula 0,15, colador 2,0 y 3 codos): **0,89 m c.a.**; descarga (L 7,5 m, ΣK 4,5): **0,92 m c.a.**; carga total de las tuberías 3,0 m c.a. (más pérdidas internas del motor [NV]). La rejilla de 230 × 230 mm con 50 % de área abierta tiene una relación de área neta de 3,2 sobre el tubo (82 cm^{2}) y velocidad de paso de 0,58 m/s a +25 %. Las descargas por el espejo (refrigeración más achique de una bomba eléctrica, 51,5 + 16 = 67,5 m^{3}/h por DN100, DI 102) tienen **2,29 m/s** (≤ 3,0 m/s; con la BA de 25 m^{3}/h de la v2 eran 2,60 m/s): cálculo de A5 con el mismo método de A4, que cita ≈ 70 m^{3}/h.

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
| Bomba de agua de mar | del motor (acoplada, convencional); inyección del achique de emergencia | ficha D16 [NV] |
| Mangueras DI 102 | reforzadas con espiral, resistentes al fuego en E3; ISO 15540/15541 [NV] | propuesta |
| Retención de cierre positivo DN100 (×2) | bronce, indicador y chapaleta en el espejo | propuesta v3.1 (la DN65 de la v2 desaparece) |
| Circuito glicol 50 % | 2 × 60 L [EST]; intercambiador y enfriador de aceite ZF | [NV] ficha |
| Derivación DN12 | 5 L/min [EST] al sello de BH2 | propuesta |
| Escape húmedo y waterlift | ver sección 7 y plano C5_02 | propuesta v3.1 |


# 5. C5.3 Sistema de lubricación

## 5.1 Descripción y funcionamiento

- El aceite de cada motor circula en circuito propio de cárter húmedo, con enfriador y filtros del motor; el reductor ZF 2050 A tiene su circuito y su enfriador (agua de mar). **El sistema de C5 es el de reposición, trasiego y descarga de aceite usado**, que se detalla a continuación.
- **Tanques de C0:** ACEITE_LIMPIO y ACEITE_SUCIO de 120 L netos (118 L útiles) en E2 a babor, **bomba reversible 24 V de 10 L/min y manifold de 5 válvulas a babor de E2 (x 3,00–3,35)**: extrae el aceite usado del cárter de cada motor y reductor (flexible con válvula y tapón) hacia ACEITE_SUCIO, repone desde ACEITE_LIMPIO y descarga **a tierra** por una conexión de brida estándar en cubierta; hay bomba manual de respaldo y **no hay descarga al mar**. La línea de cruce L_X (aceite) pasa sobre el escape a z 2,26 m, continua y sin juntas (sección 7.3).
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
- **BA1/BA2:** bombas **eléctricas de 24 V, autocebantes, de 16 m^{3}/h**, **sin toma de fuerza** (A4-244; la toma de fuerza del D16 es [NV] y era lo menos convencional): una por banda y por banco de arranque (fuentes independientes, HSC 10.3.5), de 0,66 kW = 28 A cada una en el peor caso (E1) [EST]; sin banco dedicado. Quedan en el frente de los motores (x 9,15–9,55) pero pueden ir a cualquier lugar accesible de E2/E3. Aspiran del colector DN50 y descargan al espejo por la salida DN100 de refrigeración.
- **Aspiración de emergencia (HSC 10.3.8):** el texto exige conectarla a la mayor bomba accionada por motor que **no sea de achique**; BA1/BA2 son de achique, por lo que se conecta a la **bomba de agua de mar de cada motor** (DN65, hasta ~43 m^{3}/h) con válvula de tres vías enclavada, colador y antirretorno; **aceptación del fabricante [NV]**.
- **BA4:** bomba de membrana de 24 V (1,2 m^{3}/h) con separador de hidrocarburos de 15 ppm en E2 babor contra BH1, que descarga a un tanque de lodos y, de ahí, a tierra; no hay descarga de sentinas de servicio al mar (MARPOL [NV]).
- **Incendio (v3.1, opción convencional):** **dos motobombas diésel autónomas idénticas, BI1 en E1** (x 1,30–2,00, y 0,30–0,75, z 1,00–1,65) **y BI2 en E5** (x 15,00–15,70, y 0,45–0,90, dentro del módulo de estiba de estribor, que se parte; A3-247), de **25 m^{3}/h a 380 kPa**, motor de la clase 7–8 kW refrigerado por agua, **tanque propio de 15 L**, **batería propia 12 V 50 Ah con arranque manual de respaldo**, escape húmedo DN40 con cuello de ganso (boca z ≥ 2,9 m) y ventilación 2 × DN150 con coaming. **Ninguna está en E3.** Colector **DN65 sobre cubierta**, estribor (|y| 2,45, z 2,60, x 2,3 → 14), de BI1 a BI2, con 3 hidrantes (H1 en x 5,9, H2 en x 13,4, H3 en x 1,8), mangueras Ø38 × 15 m y **2 válvulas aisladoras sobre cubierta (VA-A en x 7,6 y VA-B en x 12)** que lo seccionan; **sin subida desde E3**. BI1 sube por un pasacubierta en x 1,95, y 0,62 y el ramal a H3 cruza la cubierta de popa en la canaleta CAN-3 redefinida (x 1,85–2,05); BI2 se arranca también con un pulsador remoto en timonera (local cerrado por escotilla). CO₂ fijo sin cambio respecto de C4 (2 × 45 kg en cofre de cubierta).

## 6.2 Colector y bombas de achique

La sección del colector según HSC 10.3.6, con L = 19,5 m, B = 6,00 m y D = 2,45 m:

EQ|16|d = 25 + 1,68 · √(L · (B + D)) = 25 + 1,68 · √(19,5 · 8,45) = 46,6 mm  → **DN50 (DI 50)**

(con L de reglas 19,58 m resulta lo mismo; con LOA 21 m, 47,4 mm). Cada bomba del colector debe mover agua a ≥ 2 m/s (HSC 10.3.5):

EQ|17|Q_{min} = (π/4) · d^{2} · 2 m/s · 3 600 = (π/4) · 0,050^{2} · 2 · 3 600 = 14,1 m^{3}/h

Con las bombas de 16 m^{3}/h adoptadas, la velocidad en el DN50 es

EQ|18|v = 4 Q / (π d^{2}) = 4 · (16/3 600) / (π · 0,050^{2}) = 2,26 m/s  (≥ 2,0 m/s de HSC 10.3.5: el caudal real coincide con el nominal; ya no hay «25 nominal / ~20 reales»)

con alturas de elevación totales de 42, 49 y 52 kPa (E3, E2, E1: L = 6, 12, 15 m; A4 `c5_r3_02`), muy por debajo de la depresión admisible de 60 kPa [EST]. Ramales de aspiración a 8 m^{3}/h (mínimo de HSC 10.3.14): DI 32 → 2,76 m/s, DI 40 → 1,77 m/s, DI 25 → 4,53 m/s (E6, por gravedad más bomba manual). Con los motores parados BA1/BA2 siguen operativas con los bancos de arranque (E2), y la aspiración de emergencia puede tomar la bomba de mar de un motor en marcha (hasta ~43 m^{3}/h) o, como plan B, la propia BI1 (A4-244). Los escenarios siguientes son **criterio propio, no reglamentario**:

TABLA#t62|Escenarios de ingreso de agua en E3 (A4, `c5_04_achique_lastre_incendio.txt`; [EST]; la última columna corrige la v2 con las bombas de 16 m^{3}/h)
| Escenario | Ingreso | Efecto |
|---|---|---|
| Rotura de una manguera DN100 junto a la válvula de fondo (carga 0,38 m) | 48,2 m^{3}/h = 13,4 L/s | en 60 s el nivel sube a z 0,34 m (piso a 0,70 m); BA1 + BA2 dan 2 × 16 = 32 m^{3}/h, **no igualan** el ingreso (neto 16,2 m^{3}/h): hay que cerrar la válvula de fondo o sumar la aspiración de emergencia (~43 m^{3}/h) |
| Falla del cierre de eje (carga 0,21 m) | 3,1 m^{3}/h por eje | alarma de nivel de E3; una sola bomba de 16 m^{3}/h lo supera |
| Agujero de 50 mm en el fondo de E3 (no reglamentario) | 17,6 m^{3}/h | BA1 + BA2 (32 m^{3}/h) lo superan; una sola (16 m^{3}/h) no |

**Observación de A5 a confirmar por A4:** el valor canónico C5-42 conserva la frase de la v2 («BA1 + BA2 ≈ 46–50 m^{3}/h lo igualan»), que correspondía a ≈ 20 m^{3}/h reales por bomba de 25 m^{3}/h nominales; con 16 m^{3}/h por bomba ya no vale, y la tabla anterior es el cálculo corregido. No viola HSC 10.3.5 (que pide 14,1 m^{3}/h por bomba) y no cambia pesos ni K1–K9. De ahí: válvulas de fondo accesibles y cerrables desde el piso, y alarma de nivel de E3 en dos etapas (aviso en z 0,45 m, alarma alta en z 0,60 m).

## 6.3 Bombas de incendio y colector

HSC 7.7.5.1-.2 (texto leído): al menos **2 bombas de fuentes independientes, cada una de ≥ 25 m^{3}/h** (y ≥ 2/3 de la de achique: 10,7 m^{3}/h), y un incendio en un compartimiento no debe dejarlas todas fuera de servicio. Sin toma de fuerza solo quedan dos fuentes posibles: el motor diésel autónomo o la bomba eléctrica, y la eléctrica de 25 m^{3}/h exige 4,8–5,9 kW = 200–245 A contra 110 A del alternador (la v2 resolvía esto con un banco de 2 × 12 V 150 Ah cuya autonomía de 27–32 min A7 no pudo demostrar: C5-V13). **Se adopta lo convencional: dos motobombas diésel idénticas, BI1 en E1 y BI2 en E5**, cada una con motor, combustible y arranque propios; E1 y E5 son compartimientos distintos separados por E2–E4, de modo que un incendio en uno no deja fuera a la otra, y **ninguna está en E3**. Una sola motobomba no cumpliría «≥ 2 independientes». El chorro por hidrante:

EQ|19|Q_{h} = 12,5 m^{3}/h = 3,47 L/s a 250 kPa en la lanza → Ø boquilla = √(4 Q / (π · 0,97 · √(2 Δp/ρ))) = 14,4 mm [práctica: la presión en la lanza no figura en el HSC leído, NV]

(A3 recalcula 12,7 m^{3}/h por chorro, 25,4 m^{3}/h con dos). La presión necesaria con la **longitud real del colector** (≈ 18 m de BI1 al hidrante más lejano, 12 m era el supuesto de la v2):

EQ|20|p_{bomba} = 250 + 59 (manguera Ø38 × 15 m, 3,06 m/s) + 23 (colector DN65 de 18 m, 2,03 m/s) + 19 (elevación 1,85 m) + 15 (hidrante) = 366 kPa  → se especifica **380 kPa** nominal (+3,8 %)

**Corrección respecto de la v2:** el 350 kPa adoptado en A4-232 no cubría ni el 364 kPa de su propio cálculo (−4 %); con 380 kPa hay margen. A3 obtiene 355–356 kPa con el DI 70 del tubo Ø76×3 del modelo (360 con DI 66): 380 kPa queda ratificado con ≥ 4 % (A3-245). La presión en la lanza y los 250 kPa son criterio de práctica [NV]: la HSC 7.7.5 no fija presión.

EQ|21|P_{hid} = Q · p = (25/3 600) · 380 · 10^{3} = 2,64 kW;  P_{eje} = 2,64 / (0,55 a 0,45) = 4,8 a 5,9 kW;  P_{motor} = 5,28 · 1,20 / 0,95 = 6,7 kW → clase 7–8 kW (10 CV)

(eficiencia de bomba autocebante pequeña 0,50 [EST]; 1,20 de reserva; 0,95 por clima de 40 °C). Autonomía y arranque:

EQ|22|t = V_{tanque} / q = 15 L / 1,7 L/h = 8,8 h  (A4 cita 8,9 h; criterio propio ≥ 3 h, la HSC no fija autonomía)

con batería propia de 12 V 50 Ah y arranque manual de respaldo (no depende del banco de 24 V ni de otro motor), refrigeración con ~1,5 m^{3}/h tomados de la descarga de la propia bomba (ΔT 3 K) y escape húmedo DN40 con esa agua. Cada motobomba pesa **146 kg** (85 motor, bomba y bancada; 18 tanque con gasoil; 20 batería; 10 aspiración con válvula de fondo y colador; 8 escape; 5 ventilación) [EST ±30 %; A3 obtiene 152 kg por suma propia, 4 %]. **Todo es [EST]: no existen fichas de motobomba en el repositorio** (pedido a A2).

**Colector (A4-245; A3-245):** DN65 (Al 5083, Ø76×3) sobre cubierta de estribor de BI1 (E1) a BI2 (E5), **sin subida desde E3 y sin la VA-1 de x 9,55**: no atraviesa ningún espacio de máquinas (HSC 7.7.5.3 sin discusión). BI1 alimenta H3 y H1; BI2, H2; ambas al colector común; las **2 aisladoras de cubierta** (VA-A en x 7,6 sobre E3 y VA-B en x 12) lo seccionan en tramos. Se mantiene sobre cubierta y **no se evita la banda de embarco**: la alternativa bajo cubierta cruzaría E3 o E4 (cuchetas) y es menos convencional. Canaleta rasante con tapa y rampa en los umbrales de las puertas laterales (x 7,5 y 10,55; umbral 0,484 m), CAN-1 en la banda de embarco de popa, CAN-2 en S_LAT_E y **CAN-3 redefinida** (x 1,85–2,05, ≈ 2,6 m) para el ramal de H3 que cruza la popa; protección de media caña (+15 kg, CAN-3 absorbida) y [NV: Ord. 3/05]. Longitud modelada BI1–BI2 por cubierta 18,8 m.

## 6.4 Alarmas y cargas eléctricas

Alarmas (HSC 10.3.12, Ord. 4-17 4.7.1): nivel alto de sentinas en E1, E2, E3 (×2), E4, E5 y E6; baja presión de aceite y alta temperatura de agua de cada motor, visual y sonora, en timonera y E3; nivel de TF_E y TF_B; presostato de CO₂. Cargas continuas de C5: 80 W (+ 12 W de BA4) frente a la capacidad del alternador (2 × 24 V × 110 A = 5,3 kW; 6,2 kW a 28 V): el total medio navegando de **1,99 kW ≪ 6,2 kW**. Las **bombas de achique BA1/BA2 consumen 28 A (0,66 kW) cada una solo cuando funcionan**, de su banda y su banco de arranque, y **desaparecen los 183–217 A de la electrobomba de incendio y su banco dedicado**; BI1 y BI2 se arrancan con su propia batería de 12 V.

## 6.5 Lastre: no aplica

HSC 10.4 solo regula las naves que lo tienen. Sin tanques ni bombas de lastre: +1 t equivale a +1,18 kN ≈ +21 kW al freno (2 % de la potencia con autonomía justa), K1–K9 cumplen sin lastre y la escora se gobierna con el trasiego de combustible (sección 3.4).

## 6.6 Componentes y plano

TABLA#t66|Componentes del sistema de achique, lastre e incendio (plano C5_04)
| Componente | Función y especificación | Estado |
|---|---|---|
| BA1 / BA2 | eléctricas 24 V autocebantes, 16 m^{3}/h (2,26 m/s en DN50), 28 A c/u, una por banda/banco; **sin toma de fuerza** | propuesta v3.1 (reemplaza la PTO); ficha [NV] |
| BI1 (E1) / BI2 (E5) | motobombas diésel autónomas idénticas, 25 m^{3}/h a 380 kPa, motor clase 7–8 kW, tanque 15 L, batería 12 V 50 Ah y arranque manual, escape DN40, ventilación 2 × DN150; 146 kg c/u | propuesta v3.1 (reemplazan la BA3 y su banco); fichas [NV] |
| BA4 + separador | membrana 24 V, 1,2 m^{3}/h, separador de 15 ppm [NV], E2 babor | acordada |
| Colector de achique DN50 | Al 5083 Ø57×3, bajo el piso; ramales DI 25–40 con colador y retención | acordada |
| Aspiración de emergencia DN65 | a la bomba de agua de mar de cada motor, válvula de 3 vías enclavada; plan B: BI1 | propuesta; aceptación del fabricante [NV] |
| Colector de incendio DN65 | Al 5083 Ø76×3 sobre cubierta de BI1 a BI2, canaletas CAN-1…3 | propuesta v3.1 |
| VA-A / VA-B | aisladoras sobre cubierta en x 7,6 y x 12 (reemplazan la VA-1 de x 9,55) | propuesta v3.1 |
| Hidrantes H1…H3 | DN40, manguera Ø38 × 15 m con lanza, 12,5 m^{3}/h c/u | acordada (C4) |
| Retenciones de descarga (×2) | cierre positivo con indicador y chapaleta en las 2 DN100 del espejo (Ord. 5/03 Ap. I 1.3.13 a) | propuesta v3.1 |
| Flotadores de sentina (8) y panel | alarma en timonera (HSC 10.3.12) | propuesta |
| CO₂ fijo | 2 × 45 kg, cofre de cubierta; DN20 Sch 80 | C4 |


# 7. Escape de gases de los motores

El escape no estaba definido en C0/C1 (`E3_ESCAPE_GASES = FALTA`); se define aquí como **propuesta de A4 (A4-246) con trazado verificado por A3 (A3-246)**, en su configuración convencional de embarcaciones de trabajo: sin escape seco, sin chimenea en cubierta y sin salida bajo la flotación. La **altura de la boca** (z 2,90 m) sigue siendo una decisión de la alumna.

## 7.1 Tipo, ruta y silenciador

- **Tipo y ruta:** escape **húmedo**, una línea por motor: codo-mezclador a la salida de la turbina, que inyecta 15–20 m^{3}/h de la descarga de refrigeración (mínimo 6,7 m^{3}/h), con **alarma de temperatura alta y de flujo bajo de la inyección (TSH/FSL, A3-255)** porque la falta de agua quema el escape; tubo húmedo **DN250 (DI 254)** a **|y| 1,00, z 2,00** (pendiente 0,01 hacia popa) sobre las baterías BAT y el tablero TAB; pasamamparos de camisa en BH2 y BH1; **silenciador waterlift** (uno por línea) y riser en x 0,15 m hasta el **cuello de ganso con antirretorno y deflector hacia popa, boca a z 2,90 m** (nivel de cubierta de popa 2,55 m + 0,35 m; sobre la flotación final de avería, 1,72–2,01 m: A3-147, A4-113).
- **Waterlift:** cuerpo Ø420 × 800 mm en **E1** (x 0,40–1,20, eje a |y| 1,06, z 1,70–2,12), junto al riser; 0,26 m al cielo y 0,10 m al servo. Lo ubica en E1 porque saca del espacio de máquinas el equipo más pesado y ~13 kg de calor; el eje a |y| 1,06 (A3-246) deja 0,62 m (servo E) y 0,70 m (servo B) de paso en el mapa de circulación (R6e ≥ 0,60 m). Volumen y masa:

EQ|23|V = (π/4) · D^{2} · L = (π/4) · 0,42^{2} · 0,80 = 0,111 m^{3} = 111 L;  m = 38 kg (chapa inox 3 mm +20 %) + 45 kg (agua retenida al 40 %) = 83 kg por línea  (166 kg las dos)

- **Acceso en E2 (observación abierta de A3-243, ahora cerrada):** bajar el escape de |y| 1,40 a |y| 1,00 lo saca del pasillo entre baterías y tanques (**0 cm del pasillo BAT–TF de 0,72 m**; 0,50 m sobre BAT y 0,077 m sobre el TAB): las bocas de hombre de los tanques y los prefiltros quedan libres hasta el cielo y la altura útil de E2 vuelve a 1,3–1,5 m; en el mapa de circulación las bocas de TF_E / TF_B quedan a 0,64 / 0,70 m (antes 0,36 / 0,49 m). El escape seco y la ruta B (|y| 2,30) se descartan; el plan B de A4 (|y| 1,40 con acceso por la escotilla de cubierta) no hace falta.

## 7.2 Gases y contrapresión

Gas por motor al MCR [EST ±40 %; ficha NV]: 0,94 kg/s (aire 0,90 + gasoil 0,03) a 500 °C tras la turbina [NV]:

EQ|24|Q_{agua,mín} = Q_{c,esc} / (c_{p} · ΔT) = 422 kW / (4,18 · 55) = 1,83 kg/s = 6,6 m^{3}/h;  v_{gas} = Q / A = 1,06 / (π/4 · 0,254^{2}) = 20,9 m/s

(calor al escape 436 kW; 500 → 90 °C = 422 kW; calentamiento 25 → 80 °C; mezcla a ~90 °C: 1,06 m^{3}/s). **Contrapresión** [EST ±40 %]: a plena carga **2,4–2,7 kPa** (tubo y accesorios 1,8–2,1 kPa + waterlift 0,6 kPa; con el waterlift a |y| 1,06 sube 0,04 kPa: 2,4–2,9 kPa; A3 obtiene 2,3–2,8), muy por debajo del límite típico de 10 kPa [NV]. **A ralentí** el gas es 1/10 del caudal, la fricción es despreciable y manda la columna de agua del riser (0,95 m):

EQ|25|p_{ralentí} = ρ_{m} g h = 1 025 · 9,81 · 0,95 = 9,6 kPa (riser lleno);  4,8 kPa con 50 % de llenado (supuesto)

es decir un **rango de 4,8 a 9,6 kPa (A3 con 0,99 m: 4,9–9,9 kPa), que roza el límite típico de 10 kPa [NV]: no hay margen demostrado a ralentí**. El waterlift ayuda porque vacía la columna al parar y evita el reflujo (si la ficha lo admite). **Corrige el «6,7 kPa» de la v2** (sumaba una fricción inexistente a esa carga). DN250 se mantiene (DN200 daría 5,1 y 9,7 kPa); confirmar con la guía del D16 la contrapresión máxima y si exige silenciador (pedido a A2).

## 7.3 Cruces, temperatura y verificación geométrica

- **Cruces por encima del escape:** las líneas L_X (aceite), L_TS, F_X_S/F_X_B (suministro cruzado) y F_X_R (retorno) pasan a **z 2,26 m** (F_X_S a 2,25 en x 5,32), con 0,051–0,067 m al escape aislado y 0,052–0,070 m al cielo (todas ≥ 0,05 m; A3-253); L_X baja a |y| 1,30 y pasa bajo el escape a z 1,62; L_TS a |y| 0,74. La propuesta inicial de A4-246 (bajarlas a z ≤ 1,70) **se retiró** (A4-249): dejaba 0,79 m sobre el piso y cortaba el pasillo de crujía; por encima quedan 1,35 m, como en la v2. Condiciones: **tramos de cruce continuos, sin juntas ni uniones** (las juntas van fuera de la huella |y| 0,85–1,15), **camisa del escape estanca** en x 3,3–4,8 y, sobre el TAB (x 2,5–3,6), sin juntas bridadas y con bandeja deflectora (~8 kg, absorbidos en la banda).
- **Temperatura (A4-249):** escape aislado (20 mm con camisa, OD 0,30 m) con gas y agua a 90 °C y ambiente de 40–50 °C: **superficie 54–61 °C**, 66–72 W/m (0,2 kW por línea en E2); un tubo de combustible quieto a 0,03 m sube 3,4 K, y con flujo menos de 0,01 K. Si falla la inyección (gas seco ~500 °C [NV], régimen permanente) la superficie llega a **186 °C**, por debajo de 220 °C [NV: no está en `fuentes/`] y de la autoignición del gasoil de 225–250 °C [NV], con 34 K de margen; la alarma del mezclador evita llegar a ese régimen.
- **Modelo geométrico de A3:** 37 tuberías con ruta real (127 m); sin interferencias con equipos salvo los extremos de conexión a motor, bomba, cajón y colador (−0,03 m en el extremo del escape al motor); holgura al cielo del tramo horizontal 0,092 m; pasamamparos BH1 6, BH2 12, BH3 1.

## 7.4 Masa y normas

- **Masa: 366 kg** [EST ±35 %, banda 240–490]: tubo **200 kg** (la suma de A4 es 177 kg y no 189, error que corrigieron A3-243 y A4-247 b; + ~23 kg de agua retenida en las bases de los risers) más **2 waterlift de 166 kg** (83 kg c/u). **200 kg vale solo con manguera de silicona** (~77 kg de manguera): con inox de 1,5 mm el tubo solo pesa ≈ 152 kg y el total ≈ 280 kg, por encima de la banda anterior. **No estaba en C0.** La ficha del D16 debe confirmar si pide silenciador.
- **Normas:** HSC 10.8.2 (reducir la entrada de gases en espacios con dotación y tomas de aire) y 10.8.3 (escape a través del casco cerca de la flotación: tapas de cierre y medidas contra la entrada de agua; el cuello de ganso con antirretorno es esa medida), hallazgo de A7.

## 7.5 Ventilación de E3 (dato para C1)

Un solo criterio (A4-247 d): el calor cedido al local es el **3 %** del combustible por motor (el balance de C5-21 da 42 kW por motor); el 2 % de la v1/v2 (8 380 m^{3}/h, 0,58 m^{2}) omitía un punto sin base y caía del lado inseguro (A7, C5-V29):

EQ|26|Q_{aire} ≈ 12 570 m^{3}/h (84 kW, ΔT 20 K);  A_{entrada} = 12 570 / 3 600 / 4 m/s = 0,87 m^{2} netos;  A_{salida} = 12 570 / 3 600 / 6 m/s = 0,58 m^{2} [REF; ficha NV]

El aire de combustión (5 510 m^{3}/h) sale por el escape, de modo que la salida mínima física es 0,33 m^{2}; se conserva 0,58 m^{2} por prudencia. **Aberturas de A3 (A3-248, A3-254):** dos tomas de 0,95 × 0,66 m (0,627 m^{2} **brutos** = 0,439 m^{2} netos c/u con persiana de ~70 % libre [EST], 0,878 m^{2} ≥ 0,87) y dos salidas en la cara de popa de la casilla de 0,33 m^{2} brutos c/u (~0,46 m^{2} netos en total: ≥ 0,33 m^{2} pero **< 0,58 m^{2}**: **pendiente de A4 y A7**; opción: z 3,55–3,99 = 0,418 m^{2} brutos c/u). La ventilación de E1 y E5 (motobombas) es aparte (2 × DN150 c/u). Lista en `calculos/agente3/salida_c5/c5_aberturas_C1_v3.csv`; no altera pesos ni K1–K9 (z_inf 3,55 m).

# 8. Efecto en pesos, estabilidad y autonomía

## 8.1 Pesos

TABLA#t81|Pesos de C5 v3.1 por sistema (A4, `c5_07_pesos_v3.txt`; [EST ±30 %])
| Sistema | Masa [kg] | Observación |
|---|---|---|
| Combustible | 133 | A4 v1 129 + venteos DN65 +4 |
| Refrigeración | 479 | v1 456 + aspiración con ruta real +15 + marco de cajones +8 (incluye 138 kg de agua de mar y 127 kg de glicol) |
| Lubricación | 191 | 137 kg son aceite |
| Achique + incendio | 687 | v2 565 + 2 motobombas BI1/BI2 +292 + línea y detector de BI2 +8 − BA3, banco y cargador −144 − bombas de achique (PTO → eléctricas) −20 − descarga DN65 −14 |
| **Bruto C5 sin escape** | **1 490** | |
| Escape de gases | 366 | tubo 200 + 2 waterlift 166; no estaba en C0 |
| **Bruto C5 con escape** | **1 856** | |

EQ|27|Δm_{neto} = 1 490 − 462 (C0) − 110 (C4-15) = **+919 kg** sin escape;  +919 + 366 = **+1 285 kg** con escape  (banda +899…+1 670 kg [EST ±30 %])

Conciliación v2 → v3.1: +997 → +1 285 kg = **+288 kg** (motobombas +292, línea de BI2 +8, silenciadores +166; −144 de BA3, banco y cargador; −20 de bombas de achique; −14 de la descarga DN65). A3 recalculó partida por partida desde su v2 y obtiene **+918,5 / +1 284,5 kg frente a +918,6 / +1 284,6 kg de A4 (0,01 %)** (A3-249; A4-252). No se suman los +2,6 kg de los cruces ni los ~8 kg de la bandeja sobre el TAB: están dentro de la banda. Las dos motobombas (292 kg) cuestan +148 kg netos sobre la BA3 con banco y cargador (144 kg). **El costo de lo convencional es de unos 290 kg sobre la v2**; si A2 confirmara una toma de fuerza del D16 MH, BI2 podría reemplazarse por bombas accionadas por el motor (ahorro ≈ 150 kg), pero no se adopta sin ficha.

## 8.2 Margen de pesos, centros y estabilidad

- **Acumulado C4 + C5:** +1 042 + 1 285 = **+2 327 kg = 62 % del margen de 3,73 t**; quedan **1,40 t = 5,6 % de la rosca**. El **criterio interno del 15 % ya se incumple desde C4** (quedaba 10,8 %) y ahora más: decide la alumna.
- **Centros** (el margen absorbe, Δ fijo = 34,404 t): LCG 8,176 → **8,091 m** (−8,5 cm); KG 1,768 → **1,795 m** (+2,7 cm); asiento 9,9 → **13,2 cm por popa** (límite 17 cm; v2 12,9 cm); TCG −2,54 cm. Solo C5: ΔLCG −13,5 cm, ΔKG −0,3 cm.
- **K1–K9 con el motor de C1** sin modificar, con mástil v3 y con las aberturas de K8 actualizadas (**2 × DN100 del espejo**, cuello de ganso del escape a |y| 1,00, escapes DN40 y ventilaciones de BI1/BI2): **cumplen las 18 condiciones, sin incumplimientos** (A4 cita 144 criterios sobre 16 condiciones de proyecto; `c5_k1k9_v3.txt` lista 18 condiciones más 3 de referencia y A3-250 reproduce el resultado). Peores márgenes: K1 +2,303 (E3-C5), K2 +0,516, K3 29,0° (C8), K4 +0,170, K5 +0,110, K6 +0,275, K7 +0,198 (C7), **K8 +33,8° (C1; las aberturas nuevas no gobiernan, rige TF_LLENADO)**, K9 +2,89 (I1). GMc de C1 **2,913 m**; mínimo en E3-C5 **2,453 m** (regla ≥ 2,25–2,30 m). El control sin cambios reproduce C1 a ±0,002. **La verificación independiente de A7 sobre la v3.1 aún no existe** (sección 14).

TABLA|Condiciones principales con los pesos de C5 v3.1 (A4, `c5_k1k9_v3.txt`, variante A; C1ref y C5ref son las condiciones sin cambio de C1)
| Condición | KG [m] | LCG [m] | GMc [m] | T [m] | θ_{f} [°] | K1–K9 |
|---|---|---|---|---|---|---|
| L0 | 1,7975 | 8,4784 | 2,577 | 0,9036 | 83,4 | CUMPLEN |
| C1 | 1,7954 | 8,0910 | 2,913 | 0,9703 | 73,8 | CUMPLEN |
| C2 | 1,8101 | 8,0789 | 2,902 | 0,9641 | 74,2 | CUMPLEN |
| C5 | 1,8505 | 8,5460 | 2,529 | 0,9366 | 81,3 | CUMPLEN |
| C7 | 1,8260 | 8,5782 | 2,505 | 0,9147 | 83,4 | CUMPLEN |
| C8 | 1,8219 | 8,1313 | 2,855 | 0,9647 | 74,7 | CUMPLEN |
| E3-C5 | 1,8457 | 8,6899 | 2,453 | 0,9414 | 82,2 | CUMPLEN |
| I1 | 1,8162 | 8,3091 | 2,735 | 0,9561 | 77,5 | CUMPLEN |
| C1ref | 1,7681 | 8,1756 | 2,886 | 0,9738 | 74,4 | CUMPLEN |
| C5ref | 1,8199 | 8,6407 | 2,506 | 0,9398 | 81,9 | CUMPLEN |

## 8.3 Autonomía y potencia

- Consumo y autonomía: 11,80 L/MN y **366 / 305 MN** [REF / orden de magnitud], sin cambio por C5 (el consumo de alternadores y de C5 suma 0,28 %); las motobombas de incendio usan su propio tanque de 15 L.
- **Si el margen no absorbiera** el Δ de +2 327 kg (+6,76 %): T +3,05 cm, KG +2,44 cm y autonomía 343 MN (14,3 % de reserva sobre 300 MN) [REF]: es informativo, no es la hipótesis de diseño.
- Cada tonelada de lastre costaría +21 kW (2 % de la potencia); otra razón para que el lastre no aplique.

## 8.4 Cargas eléctricas

Cargas continuas de C5 de 80 W; el alternador entrega 5,3–6,2 kW frente a 1,99 kW de demanda media. Las cargas intermitentes (trasiego de combustible 170 W, trasiego de aceite 145 W, BA4 150 W) y las bombas de achique BA1/BA2 (0,66 kW = 28 A cada una, solo en servicio) caen dentro de la capacidad del alternador de su banda. **Ya no hay carga de 183–217 A**: la electrobomba de incendio y su banco de 150 Ah de la v2 se reemplazaron por BI1/BI2 con batería propia (12 V 50 Ah, cargada por el alternador de su motor o por un cargador/aislador). Si C4 cambia el molinete a ≥ 2 kW (Ord. 7/94 3.1.4), la corriente de C5 sube.

# 9. Fichas y especificaciones de fabricante

Las especificaciones de fábrica se citan solo si están en el repositorio o se leyeron en la web el 2026-12-10; lo demás es **[NV]** y debe reemplazarse por la ficha al comprar el equipo.

TABLA#t91|Especificaciones de los equipos principales y estado de la ficha
| Equipo | Especificación adoptada | Origen | Estado |
|---|---|---|---|
| Motor Volvo Penta D16 MH | 551 kW a 1 900 rpm (régimen 2), 24 V/110 A, sfoc 196–215 g/kWh, PCI 42 700 kJ/kg, peso seco 1 750 kg | F49, F53, publicaciones Volvo 47708488/47706705 | ficha parcial; **guía de instalación [NV]** |
| Reductor ZF 2050 A | con ángulo; aceite 20 L [EST]; enfriador por agua de mar | F50, F53 | **ficha [NV]** |
| Motobombas de incendio BI1/BI2 | diésel clase 7–8 kW, 25 m^{3}/h a 380 kPa, tanque 15 L, batería 12 V 50 Ah, escape húmedo DN40, 146 kg | cálculo (sección 6.3) | **ficha [NV]** (pedido a A2) |
| Bombas de achique BA1/BA2 | eléctricas 24 V autocebantes, 16 m^{3}/h, 28 A, sin toma de fuerza | cálculo (sección 6.2) | **ficha [NV]** |
| Silenciador waterlift | Ø420 × 800 mm, 111 L, inox 3 mm, 83 kg con agua retenida; contrapresión 0,6 kPa | cálculo (sección 7) | **ficha [NV]**; ¿lo exige el D16? |
| BA4 + separador 15 ppm | membrana 24 V, 1,2 m^{3}/h | cálculo | **[NV]**; MARPOL |
| Válvulas de fondo DN100 | bronce, pasaje total, aislante dielectrico | cálculo | **[NV]** |
| Válvulas de cierre rápido | esféricas inox con cable | HSC 7.5.3 | **[NV]** |
| Tubería | inox 316L Ø22×2 y Ø20×2; Al 5083 Ø57×3 y Ø76×3; mangueras DI 102 | cálculo | **[NV]**: ISO 15540/15541 |

# 10. Supuestos

- **Fracciones de calor** (camisa y aceite 0,40 P; postenfriador 0,25 P; reductor 0,03 P): práctica de motores rápidos sobrealimentados, ±25 %; ficha NV.
- **Caudal de combustible de alimentación** 600 L/h por motor (×0,5…×1,5) y calentamiento del retorno 25 K [EST].
- **Volúmenes de aceite** (50 + 8 L por motor, 20 L por reductor) [EST]; consumo de aceite 0,3–1,0 g/kWh.
- **Velocidades de práctica** (aspiración ≤ 1,0 m/s combustible y ≤ 2,0 m/s mar; descarga ≤ 3,0 m/s) y depresión de aspiración del achique ≤ 60 kPa [EST]: sin fuente en el repositorio.
- **Chorro de incendio** de 12,5 m^{3}/h a 250 kPa en la lanza (práctica); eficiencia de bomba autocebante 0,45–0,55; motor de motobomba con 1,20 de reserva y 0,95 por clima; consumo 270 g/kWh (1,7 L/h) y masas de BI1/BI2 [EST ±30 %]; bomba de achique de 16 m^{3}/h con eficiencia global 0,35.
- **Escape:** 500 °C tras la turbina, 0,94 kg/s por motor, agua de inyección 15–20 m^{3}/h, llenado del riser a ralentí 50–100 %, waterlift con K ≈ 3 y 40 % de agua retenida, conductividad de la aislación [EST ±40 %]; 220 °C de superficie máxima y autoignición del gasoil 225–250 °C [NV].
- **Ventilación de E3 [REF] (C5-27):** ya con el criterio único del 3 % (12 570 m^{3}/h, 0,87 m^{2} netos de entrada y 0,58 m^{2} de salida); las **salidas de aire de A3 (0,46 m^{2} netos) quedan por debajo de 0,58 m^{2}**: decide A4/A7 (sección 7.5); A7 verifica las aberturas en C1.
- **Descargas del espejo y avería:** quedan **2 × DN100** (sin la DN65). Con la flotación final de avería de 2,01 m la boca de z 1,75 m queda sumergida (+26 cm) y con 1,72 m queda 3 cm sobre el agua (A7 C5-V28): dependen de la retención de cierre positivo según el caso; el escape (z 2,90 m) queda 0,89–1,18 m sobre. BI2 (E5) lleva su válvula de fondo DN65 bajo la flotación de proyecto: la considera A7 en C1 (A3-247).

# 13. Fuentes consultadas

- Código NGV/HSC 2000 (`contexto/normativa/Codigo_NGV_2000_HSC.txt`): 7.5.2-7.5.4, 7.7.3, 7.7.5, 10.2, 10.3, 10.4, 10.10.
- Ordenanzas PNA: 4-17 (4.7, 4.8, 4.9), 3/79 (F42), 5/03 Ap. I 1.3.13 (F32, F40), 7/94 (F73, 3.6), 3/18 (F74, 8.11.4).
- ABS HSC Parte 3 (`contexto/normativa/ABS_HSC_estructura.pdf.txt`); Parte 4 [NV].
- Motores y reductores: F49, F50, F53; Volvo Penta, publicaciones 47708488 y 47706705 (leídas 2026-12-10).
- Cálculos: `calculos/agente4/c5_salida/` y `calculos/agente3/salida_c5/`; decisiones A3-232…255 y A4-224…252 (`equipo/decisiones_agente3.md`, `equipo/decisiones_agente4.md`); `equipo/registro_cambios_v14.md` secciones 9, 9b y 9c; valores canónicos v3.1.
- Coherencia: C4 (cierre v3.1, `entregables/C4/`), C1 (motor de estabilidad), C2 (propulsión y consumo), C3 (estructura).

# 14. Hallazgos de la verificación (Agente 7)

## 14.1 Síntesis

**No existe todavía una verificación del Agente 7 sobre la versión C5 v3.1** (la sección «C5 v3» de `equipo/verificaciones_agente7.md` no está cargada al 2026-12-11); cuando exista, `gen_informe_md.py` la toma de ese archivo y se regenera el informe. Lo que sigue es la verificación de la **versión v2** (C5-V01…V32, `calculos/agente7/c5/`), cuyas conclusiones se trasladan a la v3.1 así:

TABLA|Hallazgos del Agente 7 sobre la v2 y su situación en la v3.1
| Hallazgo (v2) | Situación en la v3.1 |
|---|---|
| Consumo, autonomía, caudales y velocidades de refrigeración, d del colector, rebose, K1–K9 (diferencias K1–K7 ≤ 0,006) | **vigentes sin cambio** (combustible, refrigeración y lubricación no cambian); K1–K9 de la v3.1 son de A4 y A3, **sin verificación de A7 todavía** |
| C5-V13: banco de la BA3 no demostrado (15–26 min con Peukert 1,2–1,3) | **superado**: la BA3 y su banco desaparecen; BI1/BI2 son diésel con batería de arranque propia |
| Caudal real del DN50 con bomba de 25 m^{3}/h (~20 m^{3}/h) y potencia de BA3 | **reemplazado** por BA1/BA2 eléctricas de 16 m^{3}/h (2,26 m/s) y motobombas de 25 m^{3}/h a 380 kPa (la presión de 350 kPa de la v2 queda corregida) |
| C5-V16: altura de proyecto de C3 con z_vent 2,93 m (2,572 m y no 2,67 m) | **vigente** (sección 3.5; pendiente de C3) |
| C5-V19 / escape: suma 177 kg y no 189; masa solo válida con silicona; normas 10.8.2/10.8.3; contrapresión a ralentí | **incorporado**: tubo 200 kg, 4,8–9,6 kPa a ralentí sin margen demostrado; waterlift +166 kg **no verificado por A7** |
| C5-V28: descargas del espejo bajo la flotación de avería | **vigente** para las 2 DN100; la DN65 desaparece |
| C5-V29: ventilación de E3 al 2 % (lado inseguro) | **corregido** a 3 % (12 570 m^{3}/h, 0,87 / 0,58 m^{2}); aberturas de A3 a verificar por A7 en C1 |
| Presión de incendio de 350 kPa como criterio de práctica | **vigente como criterio [NV]**; la bomba se especifica a 380 kPa |

## 14.2 Informe del Agente 7 sobre la versión v2 (texto completo, histórico, sección C5 de `equipo/verificaciones_agente7.md`)

Las cifras de pesos (+797 / +997 kg), centros y alternativas de este texto corresponden a la v2 y **no a la v3.1**.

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

TABLA|Verificaciones C5-V01…V32 del Agente 7 sobre la v2 (valores A3/A4 contra valores verificados)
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

Los planos (`.dxf` de AutoCAD con capas normalizadas, `.pdf` vectorial y `.png`) están en `entregables/C5/planos/`. Escala sugerida 1:50 (cotas en metros en el modelo; el DXF está en milímetros). Cada plano trae el rótulo de entrega con [completar: alumna/legajo/fecha] y una nota [NV]; los rótulos son los del dibujo de A3 (v3.1) y no se reposicionaron; en los cuatro planos algunos textos quedan cercanos entre sí y se leen mejor en el `.dxf` ampliado.

VISTA|entregables/C5/planos/C5_01_combustible.png|Plano C5_01: sistema de combustible (planta, perfil, esquema funcional con sentido de flujo, lista de símbolos y notas).

VISTA|entregables/C5/planos/C5_02_refrigeracion.png|Plano C5_02: sistema de refrigeración y escape húmedo con waterlift (planta, perfil, esquema por motor con alarma TSH/FSL, lista de símbolos y notas).

VISTA|entregables/C5/planos/C5_03_lubricacion.png|Plano C5_03: sistema de lubricación, trasiego y descarga de aceite usado.

VISTA|entregables/C5/planos/C5_04_achique_lastre_incendio.png|Plano C5_04: achique con bombas eléctricas, lastre (no aplica) e incendio con motobombas BI1 (E1) y BI2 (E5) a 380 kPa, colector de cubierta con aisladoras VA-A y VA-B y canaletas CAN-1…3.

VERTICAL

# Anexo B. Rutas de tuberías y pasamamparos (A3)

Las 37 tuberías con ruta real del modelo de A3 (`calculos/agente3/salida_c5/c5_rutas.csv`) y las penetraciones de mamparos (`c5_penetraciones.csv`). Las longitudes y holguras son del modelo geométrico de A3 (sin interferencias salvo extremos de conexión; bucle DN100 a z 2,00 con holgura al cielo de 0,25 m; cruces F_X/L_X a z 2,26 con ≥ 0,05 m al escape y al cielo).

TABLA|Tuberías con ruta real (A3, `c5_rutas.csv`)
| Tubería | Servicio | Función | DN | Material | L [m] | Flujo |
|---|---|---|---|---|---|---|
| F_S_E | COMB | suministro | 20 | inox 316L Ø22x2 | 0,72 | TF_E -> VCR -> prefiltro |
| F_S2_E | COMB | suministro | 20 | inox 316L Ø22x2 | 1,9 | prefiltro -> BH2 -> motor E |
| F_R_E | COMB | retorno | 20 | inox 316L Ø22x2 | 3,6 | motor E -> BH2 -> VCR -> TF_E |
| F_S_B | COMB | suministro | 20 | inox 316L Ø22x2 | 0,72 | TF_B -> VCR -> prefiltro |
| F_S2_B | COMB | suministro | 20 | inox 316L Ø22x2 | 1,9 | prefiltro -> BH2 -> motor B |
| F_R_B | COMB | retorno | 20 | inox 316L Ø22x2 | 3,6 | motor B -> BH2 -> VCR -> TF_B |
| F_X_S | COMB | cruce suministro | 20 | inox 316L Ø22x2 | 6,38 | selector E <-> selector B |
| F_X_R | COMB | cruce retorno | 20 | inox 316L Ø22x2 | 4,0 | selector retorno E <-> B |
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
| E_ESC_E | ESCAPE | escape humedo DN250 | 250 | acero inox 316L fino o silicona reforzada DI 254 (camisa) | 7,56 | turbina motor E -> codo-mezclador -> BH2 -> BH1 -> riser x 0,15 -> cuello de ganso z 2,90 (antirretorno, deflector a popa); tramo bajo ESC_MOT desmontable (brida) |
| E_ESC_B | ESCAPE | escape humedo DN250 | 250 | acero inox 316L fino o silicona reforzada DI 254 (camisa) | 7,56 | turbina motor B -> codo-mezclador -> BH2 -> BH1 -> riser x 0,15 -> cuello de ganso z 2,90 (antirretorno, deflector a popa); tramo bajo ESC_MOT desmontable (brida) |
| L_B | LUBR | trasiego aceite babor | 15 | inox 316L Ø20x2 | 3,48 | manifold -> carter/reductor ME_B (reversible) |
| L_X | LUBR | cruce aceite a estribor | 15 | inox 316L Ø20x2 | 6,26 | manifold -> carter/reductor ME_E (reversible); A3-246: cruza POR ENCIMA del escape (z 2,26; A3-253: >= 0,05 m al escape aislado y al cielo, tramo continuo sin juntas, camisa del escape estanca) y baja a /y/ 1,30, fuera de la huella del escape (/y/ 0,85-1,15), pasa bajo el escape a z 1,62 |
| L_TS | LUBR | aceite usado a ACEITE_SUCIO (TAC_S) | 15 | inox 316L Ø20x2 | 1,22 | manifold -> TAC_S (aceite usado); derivacion de L_X a y 0,74 (0,10 m del escape) |
| L_TL | LUBR | aceite limpio desde ACEITE_LIMPIO (TAC_L) | 15 | inox 316L Ø20x2 | 0,54 | TAC_L -> manifold |
| B_COL | ACHI | colector de achique DN50 | 50 | Al 5083 Ø57x3 | 9,0 | sentinas E1 -> E2 -> E3 (bajo piso, y 0) |
| B_EM | ACHI | aspiracion de emergencia E3 DN65 | 65 | Al 5083 Ø76x3 | 0,29 | sentina E3 -> inyeccion a la bomba de mar del motor (10.3.8) |
| I_COL_E | INCE | colector de incendio DN65 | 65 | Al 5083 Ø76x3 | 12,75 | colector de cubierta estribor (x 1,9 -> 15,05) BI1 - BI2; aisladoras en x 7,6 y 12 (A4-245) |
| I_BI1 | INCE | BI1 (E1) -> cubierta estribor DN65 | 65 | Al 5083 Ø76x3 | 3,13 | BI1 -> colector de cubierta; sube vertical por el pasacubierta x 1,95 y 0,62 (A4-243), sin cruzar E1 sobre el escape |
| I_BI1B | INCE | BI1 (E1) -> H3 babor DN65 sobre cubierta | 65 | Al 5083 Ø76x3 | 2,72 | tramo de cubierta a H3 (babor) protegido con media cana (CAN-3 redefinida: cruce de popa x 1,85-2,05) |
| I_BI2 | INCE | BI2 (E5) -> colector de cubierta DN65 | 65 | Al 5083 Ø76x3 | 2,9 | BI2 -> colector: bajo cubierta a z 2,35 hasta /y/ 2,00, pasacubierta y empalme a y 2,45 |
| E_BI1 | ESCAPE | escape humedo DN40 de BI1 | 40 | inox 316L Ø48 | 2,37 | BI1 -> cuello de ganso z 2,90 (x 0,35, y 0,58) |
| E_BI2 | ESCAPE | escape humedo DN40 de BI2 | 40 | inox 316L Ø48 | 1,75 | BI2 -> cuello de ganso z 3,10 sobre cubierta de proa (x 15,3, y 0,67) |
| A_BI1 | INCE | aspiracion de BI1 DN65 (valvula de fondo) | 65 | manguera DI 65 + bronce | 0,71 | valvula de fondo DN65 en crujia (/y/ 0,40, fuera del tunel /y/ >= 0,55) -> BI1 |
| A_BI2 | INCE | aspiracion de BI2 DN65 (valvula de fondo) | 65 | manguera DI 65 + bronce | 0,52 | valvula de fondo DN65 bajo el piso de E5 -> BI2 |

TABLA|Pasamamparos (A3, `c5_penetraciones.csv`; v1: BH1 4, BH2 10, BH3 1; con el escape v2 y v3.1: BH1 6, BH2 12, BH3 1)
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
| E_ESC_E | ESCAPE | 250 | BH1 | 1,0 | 2,02 |
| E_ESC_E | ESCAPE | 250 | BH2 | 1,0 | 2,06 |
| E_ESC_B | ESCAPE | 250 | BH1 | -1,0 | 2,02 |
| E_ESC_B | ESCAPE | 250 | BH2 | -1,0 | 2,06 |
| L_B | LUBR | 15 | BH2 | -0,97 | 1,62 |
| L_X | LUBR | 15 | BH2 | 1,07 | 1,62 |
| B_COL | ACHI | 50 | BH1 | 0,0 | 0,45 |
| B_COL | ACHI | 50 | BH2 | 0,0 | 0,45 |
| I_COL_E | INCE | 65 | BH2 | 2,45 | 2,61 |
| I_COL_E | INCE | 65 | BH3 | 2,45 | 2,61 |
| I_BI1 | INCE | 65 | BH1 | 2,45 | 2,6 |
