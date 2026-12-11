CARATULA|Alumna / grupo: [completar]|Docente / cátedra: [completar]|Fecha de entrega: [completar]|Legajo: [completar]|Autoría: [completar: nombre de la alumna]|Base: C0 v14 con cierres C4 v3.1 y C5 v3.2 (opción convencional pedida por la alumna; A4-243…259 y A3-245…258; verificación de A7 C5v3-V01…V28); cifras desde `valores_canonicos_C5.md` (v3.2, 2026-12-11)|Estado: propuesta para la alumna (versión C5 v3.2, 2026-12-11), con las decisiones de la sección 11 resueltas por su pedido, las pocas que siguen abiertas y los pendientes [NV] declarados (sección 12)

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
| BI1, BI2 | motobombas diésel autónomas de incendio de 25 m^{3}/h a 400 kPa, en E1 y E5 | – |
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

Este informe es la memoria técnica de los **sistemas auxiliares de máquinas** de la lancha de prácticos (L_{OA} 21,00 m, Δ 34,404 t, 2 × Volvo Penta D16 MH 551 kW a 1 900 rpm con inversores ZF 2050 A, hélice de paso fijo, 8 prácticos + 3 tripulantes, 21 kn, 300 MN). Contiene el esquema funcional de combustible, refrigeración, lubricación y achique/lastre/incendio (planos C5_01 a C5_04), la verificación de diámetros y caudales con fórmulas numeradas, las normas aplicadas y cómo se implementaron, y el efecto sobre pesos, estabilidad y autonomía. **Esta es la versión C5 v3.2** (la v3.1 corregida con la verificación de A7 y las decisiones A4-253…259 / A3-256…258): la alumna pidió «la opción más convencional y sin complicaciones», y con ese criterio se resolvieron las decisiones que la v2 había dejado abiertas (motobombas diésel autónomas en lugar de una electrobomba con banco, achique eléctrico sin toma de fuerza, escape húmedo con silenciador waterlift, colector de incendio sobre cubierta). Las cifras son las canónicas de `valores_canonicos_C5.md` v3.2 (A4; acordada con A3 en A4-243…252 / A3-245…255 y revisada en A4-253…259 / A3-256…258; lo que A3 objeta se rotula con ambos valores). Resultados principales:

- **Combustible.** Sin cambios respecto de la v2: consumo de **139,4 L/h por motor** al MCR y **248 L/h = 11,80 L/MN** a 21 kn [REF]; **4 249 L necesarios con reserva del 20 % contra 4 315 L útiles (+1,6 %)**, es decir 366 MN totales y 305 MN con reserva [REF / orden de magnitud]. Sin motor auxiliar ni tanque diario; 4 válvulas de cierre rápido con mando desde cubierta (HSC 7.5.3). Las cañerías de cruce (F_X) pasan por encima del escape a z 2,26 m.
- **Refrigeración.** Circuito cerrado agua-glicol 50 % por motor con **agua de mar abierta** (bomba acoplada al motor): **375 kW por motor [EST ±25 %]**, **51,5 m^{3}/h** de diseño, tuberías **DI 102 mm a 1,75 m/s**, dos cajones de mar con válvula de fondo en línea y **dos descargas DN100 por el espejo** (desaparece la DN65 de la BA3) con retención de cierre positivo (Ord. 5/03 Ap. I 1.3.13 a).
- **Lubricación.** Sin cambios: cárter de 50 + 8 L por motor y 20 L por reductor [EST; fichas NV]; primera carga 156 L = 137 kg; reserva limpia de 118 L; descarga de aceite usado a tierra. La línea L_X cruza sobre el escape a z 2,26 m.
- **Achique.** Colector **DN50** (46,6 mm según HSC 10.3.6) con **BA1/BA2 eléctricas de 24 V y 16 m^{3}/h, sin toma de fuerza** (2,26 m/s en DN50 ≥ 2,0 m/s; 28 A cada una; **BA1 + BA2 = 32 m^{3}/h = 66 % de los 48,2 m^{3}/h de una rotura DN100: no la igualan**, hay que cerrar la válvula de fondo), aspiración de emergencia a la bomba de mar de cada motor (10.3.8) y BA4 con separador de 15 ppm. **Lastre: no aplica.**
- **Incendio.** **Dos motobombas diésel autónomas idénticas, BI1 en E1 y BI2 en E5, de 25 m^{3}/h a 400 kPa** (la presión necesaria es 358–391 kPa según la rugosidad de la manguera; **los 250 kPa en la lanza son criterio de A4, no de la HSC 7.7.5**; motor de 7–8 kW, pendiente de ficha), con tanque, batería y arranque propios; ninguna está en E3 (HSC 7.7.5.1-.2). Colector DN65 sobre cubierta de BI1 a BI2 con 3 hidrantes y 2 válvulas aisladoras, **sin subida desde E3**.
- **Escape de gases** (faltaba en C0/C1): escape húmedo DN250 por motor a **|y| 1,00, z 2,00** con **silenciador waterlift en E1** y cuello de ganso con boca a z 2,90 m; libera el pasillo entre baterías y tanques (la observación de acceso «a gatas» de la v2 queda cerrada **solo en planta**: el acceso a las bocas de TF pasa bajo el escape con 0,97 m de altura libre, A7 C5v3-V23; sección 7.3).
- **Efecto global.** Peso neto de C5: **+919 kg sin escape y +1 285 kg con escape (tubo 200 + waterlift 166)** [EST ±30 %]; acumulado C4 + C5 **+2 327 kg = 62 % del margen de 3,73 t**; quedan **1,40 t = 5,6 % de la rosca** (el criterio interno del 15 % **ya se incumplía desde C4**; la opción convencional cuesta unos 290 kg más que la v2); banda sobre el bruto **+728…+1 842 kg** [EST]. LCG 8,176 → **8,091 m**, KG 1,768 → **1,795 m**, asiento 9,9 → **13,2 cm por popa** (límite 17 cm), TCG **−1,81 cm** (−1,88 con BI2 en y 0,525), GMc de C1 **2,913 m (A4) / 2,919 m (A7) / 2,914 m (A3)**; K1–K9 cumplen en **18 condiciones + 3 de referencia**, sin incumplimientos (mínimo GMc 2,453 m en E3-C5; A7 2,451 m).
- **Ventilación de E3 [REF].** 12 570–12 859 m^{3}/h (criterio del 3 %, ΔT 20 K supuestos); tomas **2 × 0,95 × 0,685 m = 1,30 m^{2} brutos** y salidas **2 × 0,45 m^{2} = 0,90 m^{2} brutos**, con persiana del 70 % libre **supuesta** (ficha pendiente): 0,91 y 0,63 m^{2} netos, que cubren 0,87–0,89 y 0,58–0,60 m^{2}.
- **Decisiones:** resueltas por pedido de la alumna: bomba de incendio, achique, colector de cubierta, silenciador y acceso bajo el escape. **Siguen abiertas:** altura de la boca del escape y margen del 15 % (sección 11); además, de la verificación de A7, la circulación en E1 y E5 al límite, la contrapresión a ralentí sin margen demostrado y el acceso bajo el escape (sección 14). **Pendientes [NV]:** Ord. 1/20, 3/05 y 8/99, MARPOL, ABS HSC Parte 4, ISO 15540/15541, fichas del D16 MH, del ZF 2050 A, de la motobomba, del waterlift y de la bomba de achique, y simbología de cátedra (sección 12).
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

- Cifras canónicas: `calculos/agente4/c5_salida/valores_canonicos_C5.md` **v3.2** (A4, ronda 3 y sus correcciones; respaldos v1, v2, v3 y v3.1 en la misma carpeta) y decisiones **A4-243…259 / A3-245…258** con el protocolo de debate A3–A4 de CLAUDE.md. Lo marcado «acordada» fue ratificado por ambos; lo «propuesta» espera a la otra parte o a la alumna. Las decisiones A3-232…244 / A4-224…242 siguen vigentes en lo que la v3.1 no cambia. A3-253…255 (cruces a z 2,26, aberturas de E3, alarma del mezclador) fueron aceptadas por A4 en su segunda ronda; A4-253…259 y A3-256…258 (v3.2) quedan como «propuesta» hasta la ratificación mutua: A3 objeta solo la cifra de TCG y GMc (A3-258, por la posición de BI2).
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
- **Cruces sobre el escape (v3.1 y v3.2):** los tramos de cruce F_X_S/F_X_B (suministro de la banda opuesta) y F_X_R (retorno) pasan **por encima** del escape húmedo (|y| 1,00, z 2,00) a **z 2,26 m** (z 2,25 en x 5,32), con 0,051–0,063 m al escape aislado y 0,052–0,070 m al cielo (A3-253; A4-249). La superficie del escape aislado queda a 54–61 °C en servicio (186 °C si falla la inyección de agua, de ahí la alarma del mezclador): el tubo de combustible a 0,03 m sube 3,4 K, margen > 160 K a la autoignición del gasoil [NV]. Los cruces van **continuos, sin juntas ni uniones** sobre la camisa estanca del escape, que protege del goteo y la condensación (sección 7.3).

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
| Retención de cierre positivo DN100 (×2) | bronce, indicador y chapaleta en el espejo | propuesta v3.2 (la DN65 de la v2 desaparece) |
| Circuito glicol 50 % | 2 × 60 L [EST]; intercambiador y enfriador de aceite ZF | [NV] ficha |
| Derivación DN12 | 5 L/min [EST] al sello de BH2 | propuesta |
| Escape húmedo y waterlift | ver sección 7 y plano C5_02 | propuesta v3.2 |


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
- **Incendio (v3.2, opción convencional):** **dos motobombas diésel autónomas idénticas, BI1 en E1** (x 1,30–2,00, y 0,30–0,75, z 1,00–1,65) **y BI2 en E5** (x 15,00–15,70, y 0,45–0,90, dentro del módulo de estiba de estribor, que se parte; A3-247), de **25 m^{3}/h a 400 kPa**, motor de la clase 7–8 kW refrigerado por agua (**pedir 8 kW o la ficha de la bomba**: con η 0,45 la reserva es de solo 8 %), **tanque propio de 15 L**, **batería propia 12 V 50 Ah con arranque manual de respaldo**, escape húmedo DN40 con cuello de ganso (boca z ≥ 2,9 m) y ventilación 2 × DN150 con coaming. **Ninguna está en E3.** Colector **DN65 sobre cubierta**, estribor (|y| 2,45, z 2,60, x 2,3 → 14), de BI1 a BI2, con 3 hidrantes (H1 en x 5,9, H2 en x 13,4, H3 en x 1,8), mangueras Ø38 × 15 m y **2 válvulas aisladoras sobre cubierta (VA-A en x 7,6 y VA-B en x 12)** que lo seccionan; **sin subida desde E3**. BI1 sube por un pasacubierta en x 1,95, y 0,62 y el ramal a H3 cruza la cubierta de popa en la canaleta CAN-3 redefinida (x 1,85–2,05); BI2 se arranca también con un pulsador remoto en timonera (local cerrado por escotilla). CO₂ fijo sin cambio respecto de C4 (2 × 45 kg en cofre de cubierta).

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
| Rotura de una manguera DN100 junto a la válvula de fondo (carga 0,38 m) | 48,2 m^{3}/h = 13,4 L/s | en 60 s el nivel sube a z 0,34 m (piso a 0,70 m); BA1 + BA2 dan 2 × 16 = 32 m^{3}/h = **66 %** del ingreso, **no lo igualan** (neto +16,2 m^{3}/h): con la válvula cerrada a 60 s achican los 0,80 m^{3} en 1,5 min (3,0 min si se cierra a 120 s); sin cerrar, los 3,09 m^{3} netos bajo el piso se llenan en ≈ 11 min; hay que cerrar la válvula de fondo o sumar la aspiración de emergencia (~43 m^{3}/h) |
| Falla del cierre de eje (carga 0,21 m) | 3,1 m^{3}/h por eje | alarma de nivel de E3; una sola bomba de 16 m^{3}/h lo supera |
| Agujero de 50 mm en el fondo de E3 (no reglamentario) | 17,6 m^{3}/h | BA1 + BA2 (32 m^{3}/h) lo superan; una sola (16 m^{3}/h) no |

**Corrección de A4-253 (v3.2), que recoge la observación de A5:** la frase de la v2 («BA1 + BA2 ≈ 46–50 m^{3}/h lo igualan») correspondía a ≈ 20 m^{3}/h reales por bomba de 25 m^{3}/h nominales con toma de fuerza; con 16 m^{3}/h por bomba ya no vale y C5-42 queda reescrito sin afirmar igualdad. No viola HSC 10.3.5 (que pide 14,1 m^{3}/h por bomba) y no cambia pesos ni K1–K9. De ahí: válvulas de fondo accesibles y cerrables desde el piso, y alarma de nivel de E3 en dos etapas (aviso en z 0,45 m, alarma alta en z 0,60 m).

## 6.3 Bombas de incendio y colector

HSC 7.7.5.1-.2 (texto leído; **7.7.5 no fija presión en la lanza**, A7 C5v3-V11/V28): al menos **2 bombas de fuentes independientes, cada una de ≥ 25 m^{3}/h** (y ≥ 2/3 de la de achique: 10,7 m^{3}/h), y un incendio en un compartimiento no debe dejarlas todas fuera de servicio. Sin toma de fuerza solo quedan dos fuentes posibles: el motor diésel autónomo o la bomba eléctrica, y la eléctrica de 25 m^{3}/h exige 4,8–5,9 kW = 200–245 A contra 110 A del alternador (la v2 resolvía esto con un banco de 2 × 12 V 150 Ah cuya autonomía de 27–32 min A7 no pudo demostrar: C5-V13). **Se adopta lo convencional: dos motobombas diésel idénticas, BI1 en E1 y BI2 en E5**, cada una con motor, combustible y arranque propios; E1 y E5 son compartimientos distintos separados por E2–E4, de modo que un incendio en uno no deja fuera a la otra, y **ninguna está en E3**. Una sola motobomba no cumpliría «≥ 2 independientes». El chorro por hidrante:

EQ|19|Q_{h} = 12,5 m^{3}/h = 3,47 L/s a 250 kPa en la lanza → Ø boquilla = √(4 Q / (π · 0,97 · √(2 Δp/ρ))) = 14,4 mm [**250 kPa = criterio propio de A4, no HSC**; con 300 kPa en la lanza harían falta 408–441 kPa]

(A3 recalcula 12,7 m^{3}/h por chorro, 25,4 m^{3}/h con dos). La presión necesaria con la **longitud real del colector** (≈ 18 m de BI1 al hidrante más lejano, 12 m era el supuesto de la v2):

EQ|20|p_{bomba} = 250 + 59 (manguera Ø38 × 15 m, 3,06 m/s) + 23 (colector DN65 de 18 m, 2,03 m/s) + 19 (elevación 1,85 m) + 15 (hidrante) = 366 kPa con manguera lisa; con manguera rugosa (ε 0,15–0,5 mm), colector DI 66/70 de 17–18 m y K 4–6 el rango es **358–391 kPa** (A7: 337–389 kPa) → se especifica **400 kPa** nominal (+2,2 % sobre el máximo, +12 % sobre el mínimo) [EST]

**Correcciones respecto de la v2 y la v3.1:** el 350 kPa de la v2 no cubría ni su propio cálculo (−4 %); los 380 kPa de la v3.1 (A3 obtiene 355–360 kPa con el DI 70 y 66 del tubo Ø76×3) quedaban −2,2…−2,9 % bajo el extremo pesimista de A7 con manguera rugosa. **A4-254 adopta 400 kPa** (A3-257 lo ratifica). Los 250 kPa en la lanza son **criterio propio de A4 [EST]**; la boquilla y la manguera se definen con la ficha [NV] (pedido a A2).

EQ|21|P_{hid} = Q · p = (25/3 600) · 400 · 10^{3} = 2,78 kW;  P_{eje} = 2,78 / (0,55 a 0,45) = 5,05 a 6,17 kW;  P_{motor} = 5,56 · 1,20 / 0,95 = 7,0 kW (η 0,50) → clase 7–8 kW; reserva de un motor de 7 kW × 0,95 = 6,65 kW sobre el eje: +32 / +20 / +8 % (η 0,55 / 0,50 / 0,45) → **pedir 8 kW o la ficha**

(eficiencia de bomba autocebante pequeña 0,50 [EST]; 1,20 de reserva; 0,95 por clima de 40 °C). Autonomía y arranque:

EQ|22|t = V_{tanque} / q = 15 L / 1,76 L/h = 8,5 h  (7,6 h con η 0,45; criterio propio ≥ 3 h, la HSC no fija autonomía)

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
| BA1 / BA2 | eléctricas 24 V autocebantes, 16 m^{3}/h (2,26 m/s en DN50), 28 A c/u, una por banda/banco; **sin toma de fuerza** | propuesta v3.2 (reemplaza la PTO); ficha [NV] |
| BI1 (E1) / BI2 (E5) | motobombas diésel autónomas idénticas, 25 m^{3}/h a 400 kPa, motor clase 7–8 kW (ficha pendiente: 7 u 8 kW), tanque 15 L, batería 12 V 50 Ah y arranque manual, escape DN40, ventilación 2 × DN150; 146 kg c/u | propuesta v3.2 (reemplazan la BA3 y su banco); fichas [NV] |
| BA4 + separador | membrana 24 V, 1,2 m^{3}/h, separador de 15 ppm [NV], E2 babor | acordada |
| Colector de achique DN50 | Al 5083 Ø57×3, bajo el piso; ramales DI 25–40 con colador y retención | acordada |
| Aspiración de emergencia DN65 | a la bomba de agua de mar de cada motor, válvula de 3 vías enclavada; plan B: BI1 | propuesta; aceptación del fabricante [NV] |
| Colector de incendio DN65 | Al 5083 Ø76×3 sobre cubierta de BI1 a BI2, canaletas CAN-1…3 | propuesta v3.2 |
| VA-A / VA-B | aisladoras sobre cubierta en x 7,6 y x 12 (reemplazan la VA-1 de x 9,55) | propuesta v3.2 |
| Hidrantes H1…H3 | DN40, manguera Ø38 × 15 m con lanza, 12,5 m^{3}/h c/u | acordada (C4) |
| Retenciones de descarga (×2) | cierre positivo con indicador y chapaleta en las 2 DN100 del espejo (Ord. 5/03 Ap. I 1.3.13 a) | propuesta v3.2 |
| Flotadores de sentina (8) y panel | alarma en timonera (HSC 10.3.12) | propuesta |
| CO₂ fijo | 2 × 45 kg, cofre de cubierta; DN20 Sch 80 | C4 |


# 7. Escape de gases de los motores

El escape no estaba definido en C0/C1 (`E3_ESCAPE_GASES = FALTA`); se define aquí como **propuesta de A4 (A4-246) con trazado verificado por A3 (A3-246)**, en su configuración convencional de embarcaciones de trabajo: sin escape seco, sin chimenea en cubierta y sin salida bajo la flotación. La **altura de la boca** (z 2,90 m) sigue siendo una decisión de la alumna.

## 7.1 Tipo, ruta y silenciador

- **Tipo y ruta:** escape **húmedo**, una línea por motor: codo-mezclador a la salida de la turbina, que inyecta 15–20 m^{3}/h de la descarga de refrigeración (mínimo 6,7 m^{3}/h), con **alarma de temperatura alta y de flujo bajo de la inyección (TSH/FSL, A3-255)** porque la falta de agua quema el escape; tubo húmedo **DN250 (DI 254)** a **|y| 1,00, z 2,00** (pendiente 0,01 hacia popa) sobre las baterías BAT y el tablero TAB; pasamamparos de camisa en BH2 y BH1; **silenciador waterlift** (uno por línea) y riser en x 0,15 m hasta el **cuello de ganso con antirretorno y deflector hacia popa, boca a z 2,90 m** (nivel de cubierta de popa 2,55 m + 0,35 m; sobre la flotación final de avería, 1,72–2,01 m: A3-147, A4-113).
- **Waterlift:** cuerpo Ø420 × 800 mm en **E1** (x 0,40–1,20, eje a |y| 1,06, z 1,70–2,12), junto al riser; 0,26 m al cielo y 0,10 m al servo. Lo ubica en E1 porque saca del espacio de máquinas el equipo más pesado y ~13 kg de calor; el eje a |y| 1,06 (A3-246) deja 0,62 m (servo E) y 0,70 m (servo B) de paso en el mapa de circulación (R6e ≥ 0,60 m). Volumen y masa:

EQ|23|V = (π/4) · D^{2} · L = (π/4) · 0,42^{2} · 0,80 = 0,111 m^{3} = 111 L;  m = 38 kg (chapa inox 3 mm +20 %) + 45 kg (agua retenida al 40 %) = 83 kg por línea  (166 kg las dos)

- **Acceso en E2 (observación abierta de A3-243, cerrada en planta; A7 C5v3-V23 la mantiene como observación en altura):** bajar el escape de |y| 1,40 a |y| 1,00 lo saca del pasillo entre baterías y tanques (**0 cm del pasillo BAT–TF de 0,72 m**; 0,50 m sobre BAT y 0,077 m sobre el TAB): las bocas de hombre de los tanques y los prefiltros quedan libres hasta el cielo y la altura útil de E2 vuelve a 1,3–1,5 m; en el mapa de circulación las bocas de TF_E / TF_B quedan a 0,64 / 0,70 m (antes 0,36 / 0,49 m). El escape seco y la ruta B (|y| 2,30) se descartan; el plan B de A4 (|y| 1,40 con acceso por la escotilla de cubierta) no hace falta. **Reserva vigente (A7 C5v3-V23):** A7 reproduce los anchos (TF_E 0,640 m, TF_B 0,671 m desde el pie de ESC_AUX), pero la ruta a las bocas de TF cruza la franja |y| 0,85–1,15 **bajo el escape con 0,97 m de altura libre sobre el piso** (más 3 líneas de caños a 1,35 m): con una altura exigida ≥ 1,30 m la ruta no existe y el acceso sigue siendo agachado, junto a una superficie de 54–61 °C. La observación está «cerrada» solo en planta; **decide la alumna** si acepta el acceso agachado o pide otra disposición (A3 precisará el criterio de altura libre en C5/C6). Los cruces de F_X_S, F_X_R, L_X y L_TS a 1,35 m de altura libre conviene señalizarlos o protegerlos, y F_X_S en x 4,63 tiene solo +0,7 mm sobre los 0,05 m de A4 (sin tolerancia de montaje; A7 C5v3-V19).

## 7.2 Gases y contrapresión

Gas por motor al MCR [EST ±40 %; ficha NV]: 0,94 kg/s (aire 0,90 + gasoil 0,03) a 500 °C tras la turbina [NV]:

EQ|24|Q_{agua,mín} = Q_{c,esc} / (c_{p} · ΔT) = 422 kW / (4,18 · 55) = 1,83 kg/s = 6,6 m^{3}/h;  v_{gas} = Q / A = 1,06 / (π/4 · 0,254^{2}) = 20,9 m/s

(calor al escape 436 kW; 500 → 90 °C = 422 kW; calentamiento 25 → 80 °C; mezcla a ~90 °C: 1,06 m^{3}/s). **Contrapresión** [EST ±40 %]: a plena carga **2,4–2,7 kPa** (tubo y accesorios 1,8–2,1 kPa + waterlift 0,6 kPa; con el waterlift a |y| 1,06 sube 0,04 kPa: 2,4–2,9 kPa; A3 obtiene 2,3–2,8), muy por debajo del límite típico de 10 kPa [NV]. **A ralentí** el gas es 1/10 del caudal, la fricción es despreciable y manda la columna de agua del riser (0,95 m):

EQ|25|p_{ralentí} = ρ_{m} g h = 1 025 · 9,81 · 0,95 = 9,6 kPa (riser lleno);  4,8 kPa con 50 % de llenado (supuesto)

es decir un **rango de 4,8 a 9,6 kPa (A3 con 0,99 m: 4,9–9,9 kPa; A7: 5,0–10,0 kPa, columna de 0,99 m), que roza el límite típico de 10 kPa [NV]: no hay margen demostrado a ralentí (A7 C5v3-V21)**; el waterlift contiene el reflujo del riser (50 L) con solo 15 L de holgura [EST]. El waterlift ayuda porque vacía la columna al parar y evita el reflujo (si la ficha lo admite). **Corrige el «6,7 kPa» de la v2** (sumaba una fricción inexistente a esa carga). DN250 se mantiene (DN200 daría 5,1 y 9,7 kPa); confirmar con la guía del D16 la contrapresión máxima y si exige silenciador (pedido a A2).

## 7.3 Cruces, temperatura y verificación geométrica

- **Cruces por encima del escape:** las líneas L_X (aceite), L_TS, F_X_S/F_X_B (suministro cruzado) y F_X_R (retorno) pasan a **z 2,26 m** (F_X_S a 2,25 en x 5,32), con 0,051–0,067 m al escape aislado y 0,052–0,070 m al cielo (todas ≥ 0,05 m; A3-253); L_X baja a |y| 1,30 y pasa bajo el escape a z 1,62; L_TS a |y| 0,74. La propuesta inicial de A4-246 (bajarlas a z ≤ 1,70) **se retiró** (A4-249): dejaba 0,79 m sobre el piso y cortaba el pasillo de crujía; por encima quedan 1,35 m, como en la v2. Condiciones: **tramos de cruce continuos, sin juntas ni uniones** (las juntas van fuera de la huella |y| 0,85–1,15), **camisa del escape estanca** en x 3,3–4,8 y, sobre el TAB (x 2,5–3,6), sin juntas bridadas y con bandeja deflectora (~8 kg, absorbidos en la banda).
- **Temperatura (A4-249):** escape aislado (20 mm con camisa, OD 0,30 m) con gas y agua a 90 °C y ambiente de 40–50 °C: **superficie 54–61 °C**, 66–72 W/m (0,2 kW por línea en E2); un tubo de combustible quieto a 0,03 m sube 3,4 K, y con flujo menos de 0,01 K. Si falla la inyección (gas seco ~500 °C [NV], régimen permanente) la superficie llega a **186 °C**, por debajo de 220 °C [NV: no está en `fuentes/`] y de la autoignición del gasoil de 225–250 °C [NV], con 34 K de margen; la alarma del mezclador evita llegar a ese régimen.
- **Modelo geométrico de A3:** 37 tuberías con ruta real (127 m); sin interferencias con equipos salvo los extremos de conexión a motor, bomba, cajón y colador (−0,03 m en el extremo del escape al motor); holgura al cielo del tramo horizontal 0,092 m; pasamamparos BH1 6, BH2 12, BH3 1.

## 7.4 Masa y normas

- **Masa: 366 kg** [EST ±35 %, banda 240–490]: tubo **200 kg** (la suma de A4 es 177 kg y no 189, error que corrigieron A3-243 y A4-247 b; + ~23 kg de agua retenida en las bases de los risers) más **2 waterlift de 166 kg** (83 kg c/u). **200 kg vale solo con manguera de silicona** (~77 kg de manguera): con inox de 1,5 mm el tubo solo pesa ≈ 152 kg y el total ≈ 280 kg, por encima de la banda anterior. **No estaba en C0.** La ficha del D16 debe confirmar si pide silenciador.
- **Normas:** HSC 10.8.2 (reducir la entrada de gases en espacios con dotación y tomas de aire) y 10.8.3 (escape a través del casco cerca de la flotación: tapas de cierre y medidas contra la entrada de agua; el cuello de ganso con antirretorno es esa medida), hallazgo de A7.

## 7.5 Ventilación de E3 (dato para C1)

Un solo criterio (A4-247 d): el calor cedido al local es el **3 %** del combustible por motor (el balance de C5-21 da 42 kW por motor); el 2 % de la v1/v2 (8 380 m^{3}/h, 0,58 m^{2}) omitía un punto sin base y caía del lado inseguro (A7, C5-V29):

EQ|26|Q_{aire} ≈ 12 570 m^{3}/h (84 kW, ΔT 20 K; A3 con η_{t} 0,40: 82,6 kW = 12 859 m^{3}/h);  A_{entrada} = 12 570 / 3 600 / 4 m/s = 0,87 m^{2} netos (0,89 con 12 859);  A_{salida} = 12 570 / 3 600 / 6 m/s = 0,58 m^{2} netos (0,60) [REF; ficha NV; rango de incertidumbre 0,87–1,45 m^{2} (ΔT 12–20 K, 3–5 %)]

El aire de combustión (5 510 m^{3}/h) sale por el escape, de modo que la salida mínima física es 0,33 m^{2}; se conserva 0,58 m^{2} por prudencia (criterio conservador adoptado en A4-257). **Aberturas de A3 (A3-256, v3.2), con persiana de ~70 % libre [EST; ficha NV]:** dos tomas de **0,95 × 0,685 m** (x 7,55–8,50, z 3,55–4,235) = 0,651 m^{2} **brutos** c/u, **1,302 m^{2} en total = 0,911 m^{2} netos ≥ 0,89** (3,8 m/s); dos salidas en la cara de popa de la casilla de **y 0,50–0,95 × z 3,55–4,55 = 0,45 m^{2} brutos** c/u, **0,90 m^{2} en total = 0,63 m^{2} netos ≥ 0,60** (5,5 m/s), con deflector de 20° hacia arriba. (La v3.1 traía tomas de 0,66 m de alto y salidas de 0,33 m^{2} brutos con |y| hasta 1,45 m: la salida de babor se solapaba 0,425 m con la escala exterior, y sus 0,46 m^{2} netos daban 7,56 m/s, no cumplían los 6 m/s.) **Con persiana de 60 % libre la toma neta sería 0,78 m^{2} y la salida 0,54 m^{2}: no cumplirían; la ficha de persiana es crítica** (pedido a A2). La ventilación de E1 y E5 (motobombas) es aparte (2 × DN150 c/u). Lista en `calculos/agente3/salida_c5/c5_aberturas_C1_v3.csv` (toma 0,651 y salida 0,45 m^{2} brutos); z_{inf} = 3,55 m no cambia, de modo que ni los pesos (rejillas < 5 kg) ni K8/K1–K9 cambian. A4 revisa la geometría y A7 la verifica en C1.

# 8. Efecto en pesos, estabilidad y autonomía

## 8.1 Pesos

TABLA#t81|Pesos de C5 v3.2 por sistema (A4, `c5_07_pesos_v3.txt`; [EST ±30 %])
| Sistema | Masa [kg] | Observación |
|---|---|---|
| Combustible | 133 | A4 v1 129 + venteos DN65 +4 |
| Refrigeración | 479 | v1 456 + aspiración con ruta real +15 + marco de cajones +8 (incluye 138 kg de agua de mar y 127 kg de glicol) |
| Lubricación | 191 | 137 kg son aceite |
| Achique + incendio | 687 | v2 565 + 2 motobombas BI1/BI2 +292 + línea y detector de BI2 +8 − BA3, banco y cargador −144 − bombas de achique (PTO → eléctricas) −20 − descarga DN65 −14 |
| **Bruto C5 sin escape** | **1 490** | |
| Escape de gases | 366 | tubo 200 + 2 waterlift 166; no estaba en C0 |
| **Bruto C5 con escape** | **1 856** | |

EQ|27|Δm_{neto} = 1 490 − 462 (C0) − 110 (C4-15) = **+919 kg** sin escape;  +919 + 366 = **+1 285 kg** con escape  (banda **+728…+1 842 kg** [EST]: ±30 % de lo estimado, es decir del bruto con escape de 1 856,6 kg = ±557 kg, con los retiros de −572 kg fijos; sin escape +471…+1 366 kg; la banda de la v3.1, ±30 % del neto, subestimaba: A7 C5v3-V02, A4-256)

Conciliación v2 → v3.2 (el neto no cambia respecto de la v3.1): +997 → +1 285 kg = **+288 kg** (motobombas +292, línea de BI2 +8, silenciadores +166; −144 de BA3, banco y cargador; −20 de bombas de achique; −14 de la descarga DN65). A3 recalculó partida por partida desde su v2 y obtiene **+918,5 / +1 284,5 kg frente a +918,6 / +1 284,6 kg de A4 (0,01 %)** (A3-249; A4-252). No se suman los +2,6 kg de los cruces ni los ~8 kg de la bandeja sobre el TAB: están dentro de la banda. Las dos motobombas (292 kg) cuestan +148 kg netos sobre la BA3 con banco y cargador (144 kg). **El costo de lo convencional es de unos 290 kg sobre la v2**; si A2 confirmara una toma de fuerza del D16 MH, BI2 podría reemplazarse por bombas accionadas por el motor (ahorro ≈ 150 kg), pero no se adopta sin ficha.

## 8.2 Margen de pesos, centros y estabilidad

- **Acumulado C4 + C5:** +1 042 + 1 285 = **+2 327 kg = 62 % del margen de 3,73 t**; quedan **1,40 t = 5,6 % de la rosca**. El **criterio interno del 15 % ya se incumple desde C4** (quedaba 10,8 %) y ahora más: decide la alumna.
- **Centros** (el margen absorbe, Δ fijo = 34,404 t): LCG 8,176 → **8,091 m** (−8,5 cm); KG 1,768 → **1,795 m** (+2,7 cm); asiento 9,9 → **13,2 cm por popa** (límite 17 cm; v2 12,9 cm); **TCG de C1 con C5 = −1,81 cm** (BI2 en y 0,45–0,90, centro 0,675; A3 y A7) o −1,88 cm (K1–K9 de A4, con BI2 en y 0,525: 146 kg × 0,15 m / 34 400 kg = 0,06 cm de diferencia, sin efecto en el cumplimiento); **el «−2,54 cm» de la v3.1 no salía de ninguna cuenta y se retira** (A4-255, A7 C5v3-V05). Solo C5: ΔLCG −13,5 cm, ΔKG −0,3 cm.
- **K1–K9 con el motor de C1** sin modificar, con mástil v3 y con las aberturas de K8 actualizadas (**2 × DN100 del espejo**, cuello de ganso del escape a |y| 1,00, escapes DN40 y ventilaciones de BI1/BI2): **cumplen las 18 condiciones + 3 de referencia sin cambio de pesos (C1ref, C5ref, E3-C5ref): 18 × 9 = 162 criterios, sin incumplimientos** (la v3.1 decía «16 condiciones, 144 criterios» por contar mal las filas de `c5_k1k9_v3.txt`: A4-258; A3-250 reproduce el resultado y A7 también, C5v3-V08). Peores márgenes: K1 +2,303 (E3-C5), K2 +0,516, K3 29,0° (C8), K4 +0,170, K5 +0,110, K6 +0,275, K7 +0,198 (C7), **K8 +33,8° (C1; las aberturas nuevas no gobiernan, rige TF_LLENADO)**, K9 +2,89 (I1). GMc de C1 **2,913 m (A4) / 2,919 m (A7) / 2,914 m (A3)**; mínimo en E3-C5 **2,453 m (A4) / 2,451 m (A7)** (regla ≥ 2,25–2,30 m; diferencias ≤ 0,006 m por la posición de BI2 y las aberturas, A4-259). El control sin cambios reproduce C1 a ±0,002. **A7 reproduce pesos, centros y K1–K9** (|ΔGMc| ≤ 0,006 m; sección 14; sensibilidad del bruto ±30 %: GMc mínimo 2,416 m y asiento 15,2 cm, dentro de los límites).

TABLA|Condiciones principales con los pesos de C5 v3.2 (A4, `c5_k1k9_v3.txt`, variante A; C1ref y C5ref son las condiciones sin cambio de C1)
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
| Motobombas de incendio BI1/BI2 | diésel clase 7–8 kW (pedir 8 kW o ficha), 25 m^{3}/h a 400 kPa, tanque 15 L, batería 12 V 50 Ah, escape húmedo DN40, 146 kg | cálculo (sección 6.3) | **ficha [NV]** (pedido a A2) |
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
- **Chorro de incendio** de 12,5 m^{3}/h a 250 kPa en la lanza (criterio propio de A4, no HSC [EST]); eficiencia de bomba autocebante 0,45–0,55; motor de motobomba con 1,20 de reserva y 0,95 por clima; consumo 270 g/kWh (1,7 L/h) y masas de BI1/BI2 [EST ±30 %]; bomba de achique de 16 m^{3}/h con eficiencia global 0,35.
- **Escape:** 500 °C tras la turbina, 0,94 kg/s por motor, agua de inyección 15–20 m^{3}/h, llenado del riser a ralentí 50–100 %, waterlift con K ≈ 3 y 40 % de agua retenida, conductividad de la aislación [EST ±40 %]; 220 °C de superficie máxima y autoignición del gasoil 225–250 °C [NV].
- **Ventilación de E3 [REF] (C5-27):** criterio único del 3 % (12 570–12 859 m^{3}/h; ΔT 20 K y 3 % son supuestos, rango 0,87–1,45 m^{2}); con las aberturas de A3-256 y persiana del 70 % **supuesta** (ficha pendiente) cumplen entrada y salida (0,91 y 0,63 m^{2} netos); con 60 % no cumplirían (sección 7.5).
- **Descargas del espejo y avería:** quedan **2 × DN100** (sin la DN65). Con la flotación final de avería de 2,01 m la boca de z 1,75 m queda sumergida (+26 cm) y con 1,72 m queda 3 cm sobre el agua (A7 C5-V28): dependen de la retención de cierre positivo según el caso; el escape (z 2,90 m) queda 0,89–1,18 m sobre. BI2 (E5) lleva su válvula de fondo DN65 bajo la flotación de proyecto: la considera A7 en C1 (A3-247).

# 13. Fuentes consultadas

- Código NGV/HSC 2000 (`contexto/normativa/Codigo_NGV_2000_HSC.txt`): 7.5.2-7.5.4, 7.7.3, 7.7.5, 10.2, 10.3, 10.4, 10.10.
- Ordenanzas PNA: 4-17 (4.7, 4.8, 4.9), 3/79 (F42), 5/03 Ap. I 1.3.13 (F32, F40), 7/94 (F73, 3.6), 3/18 (F74, 8.11.4).
- ABS HSC Parte 3 (`contexto/normativa/ABS_HSC_estructura.pdf.txt`); Parte 4 [NV].
- Motores y reductores: F49, F50, F53; Volvo Penta, publicaciones 47708488 y 47706705 (leídas 2026-12-10).
- Cálculos: `calculos/agente4/c5_salida/` y `calculos/agente3/salida_c5/`; decisiones A3-232…258 y A4-224…259 (`equipo/decisiones_agente3.md`, `equipo/decisiones_agente4.md`); `equipo/registro_cambios_v14.md` secciones 9, 9b, 9c y 9d; valores canónicos v3.2; verificación de A7 (sección «C5 v3» de `equipo/verificaciones_agente7.md`).
- Coherencia: C4 (cierre v3.1, `entregables/C4/`), C1 (motor de estabilidad), C2 (propulsión y consumo), C3 (estructura).

# 14. Hallazgos de la verificación (Agente 7)

## 14.1 Síntesis

A7 verificó la v3.1 en la sección «C5 v3» de `equipo/verificaciones_agente7.md` (28 verificaciones, C5v3-V01…V28; cálculo propio en `calculos/agente7/c5v3/`). **Reproduce** pesos (+918,6 / +1 284,6 kg; 0,0 %), centros, hidrostáticas y K1–K9 en las 18 condiciones (|ΔGMc| ≤ 0,006 m), la hidráulica del achique y de las motobombas, las holguras de los cruces, la masa del waterlift y la térmica del escape. Sus observaciones y cómo quedan en la v3.2:

TABLA|Hallazgos de A7 sobre la v3.1 y su situación en la v3.2
| Hallazgo (A7) | Situación en la v3.2 |
|---|---|
| V02: banda del neto subestimada (±30 % se aplica al bruto) | **resuelto** (A4-256): **+728…+1 842 kg** |
| V05: «TCG −2,54 cm» de C5-53 sin base | **resuelto** (A4-255): −1,81 (A3, A7; BI2 en y 0,675) / −1,88 cm (A4; y 0,525); el −2,54 se retira |
| V11/V28: la presión de 380 kPa cubre 337–389 kPa (−2,2 % bajo el máximo con manguera rugosa) y los 250 kPa en lanza no son HSC | **resuelto** (A4-254): **400 kPa**, rotulado 250 kPa como criterio propio de A4 [EST]; falta la ficha de manguera/lanza |
| V12: reserva del motor de 7 kW de solo 13 % con η 0,45 | **vigente** (con 400 kPa, +8 %): pedir 8 kW o ficha de la bomba (A2) |
| V15/V16: ventilación de E3: toma solo cumple con persiana ≥ 70 % (+0,9 %) y la salida (0,46 m^{2} netos, 7,56 m/s) no cumplía 6 m/s | **resuelto en geometría** (A4-257, A3-256): tomas 2 × 0,95 × 0,685, salidas 2 × 0,45 m^{2} brutos; **sigue vigente que el 70 % es supuesto** (con 60 % no cumple) y que 3 % / ΔT 20 K son [REF] |
| C5-42 (reportado por A5): BA1 + BA2 no igualan la rotura DN100 | **resuelto** (A4-253): 32 m^{3}/h = 66 % de 48,2 |
| V13: gasoil de BI1/BI2 (15 L) en E1/E5 con escape DN40 y waterlift a 0,15 m | **abierto** (A3): confirmar que C4 cuenta el tanque en el CO₂/aislación de E1; el detector de C4 cubre E1 |
| V19: cruces a z 2,26 con ≥ 0,05 m; F_X_S x 4,63 con +0,7 mm sobre 0,05 m; altura libre 1,35 m | **vigente**: sin tolerancia de montaje; señalizar/proteger los caños a 1,35 m |
| V21: contrapresión a ralentí 5,0–10,0 kPa contra el típico 10 kPa [NV]; reflujo del riser 50 L con 15 L de holgura | **vigente, sin margen demostrado**: pedir la guía del D16 (A2) |
| V23: el acceso a las bocas de TF pasa bajo el escape con 0,97 m de altura libre | **vigente**: «cerrado» solo en planta (sección 7.3); decide la alumna |
| V24: circulación E1: no reproduce 0,62/0,74 m; BI1 roza la abertura de ESC_POP (0,05 m de la escala); waterlift a 0,10–0,15 m | **abierto** (A3): verificar el pie de ESC_POP (1,2 vs 1,55) y que 0,05 m al costado de BI1 admiten el cuerpo |
| V25: circulación E5: escotilla ESC_PP 0,600 m (límite ≥ 0,60), pasillo 0,90 m | **vigente, en el límite** (sin holgura) |
| V26: descargas del espejo DN100 (z 1,75) y flotación de avería 1,72–2,01 m | **vigente**: con 2,01 m quedan sumergidas (+26 cm) y con 1,72 m 3 cm sobre el agua; depende de la retención; falta indicar en el plano qué caso sumerge cada boca |
| V17/V18/V22: térmica del escape, calentamiento de los tubos, masa del waterlift | OK [EST]; la protección real es la alarma de T/flujo del mezclador |
| V01, V03, V04, V06…V10, V14, V27: pesos, acumulado, centros, K1–K9, K8, sensibilidad, achique, autonomía | **OK** |
| C5-V16 (v2): altura de proyecto de C3 con z_vent 2,93 m (2,572 m y no 2,67 m) | **vigente** (sección 3.5; pendiente de C3) |

**No verificado por A7 (no es discrepancia):** fichas de motobomba, waterlift, bomba eléctrica, D16 MH (contrapresión, silenciador, temperatura de gas), persiana de E3 (% libre), k de la aislación, 220 °C de superficie y autoignición 225–250 °C, Ord. 1/20, 3/05, 8/99, MARPOL y ABS Parte 4; ventilación y escape DN40 de BI1/BI2, aspiración de BI2, longitud de ramales, presión de prueba de C3 con las cargas locales de 146 kg, trazados 3D fuera de los cruces y E1/E2/E5 y la curva real de la bomba.

## 14.2 Informe del Agente 7 sobre la versión v3.1 (texto completo, sección «C5 v3» de `equipo/verificaciones_agente7.md`)

Las cifras entre «Valor A3/A4» corresponden a la **v3.1** y, donde la v3.2 las corrigió, se indica en 14.1. La verificación de la **v2** (C5-V01…V32) sigue en el mismo archivo y se trasladó a la v3.1 en la versión anterior de este informe.

Sin decisiones de diseño. Cálculo propio en `calculos/agente7/c5v3/` (no importa módulos de A3/A4; la geometría de `arreglo_general.json`, `c5_items_A3.csv`, `c5_rutas`/`c5_modelo` y las aberturas de A3 se leen como DATO): `c5_00_items.py` (pesos/centros), `c5_01_hidro.py` + `c5_02_gz.py` + `c5_03_crit.py` (18 condiciones, K1–K9), `c5_05_k8_aberturas.py`, `c5_07_k8_extra.py`, `c5_06_sens.py`, `c5_08_sistemas_v3.py` (bomba de incendio, ventilación, térmica, contrapresión, cruces), `c5_09_e1.py`, `circ_c5.py` (circulación); salidas en `c5v3/salida/`. Sin regresiones (R² n/a). Rótulos: [EST] ±30 %, [REF] orden de magnitud, [NV] no verificado (norma o ficha ausente de `fuentes/`).

**Resumen:** pesos, centros, hidrostáticas y K1–K9 reproducen a A3/A4 (0,01 % en neto; |ΔGMc| ≤ 0,006 m; ningún incumplimiento en las 18 condiciones). Los hallazgos son (1) la **ventilación de E3 solo cumple si las áreas de toma son netas con persiana ≥ 70 % libre (margen +0,9 %; con 60 % no cumple) y las salidas (0,46 m² netos) no cumplen el criterio 0,58 m² / 6 m/s**; (2) la **presión de la motobomba (380 kPa) cubre 337–389 kPa según rugosidad de manguera y K: 2 % corta en el extremo pesimista**, y los 250 kPa en lanza no son HSC; (3) el **acceso a las bocas de TF en E2 pasa bajo el escape con 0,97 m de altura libre** (el ancho 0,64–0,67 m reproduce a A3, pero la «observación cerrada» lo es solo en planta); (4) rótulo «TCG −2,54 cm» de C5-53 inconsistente con el propio K1–K9 de A4 (−1,88 cm; mío −1,81); (5) contrapresión a ralentí sin margen demostrado (≈ límite típico 10 kPa [NV]). Lo demás OK.

TABLA|Verificaciones C5v3-V01…V28 del Agente 7 sobre la v3.1 (valores A3/A4 contra valores verificados)
| ID | Magnitud | Valor A3/A4 | Valor verificado | Diferencia % | Tolerancia | Estado | Acción y destinatario |
|---|---|---|---|---|---|---|---|
| C5v3-V01 | Neto de pesos C5 v3 (53 partidas de A3 con ajustes de A4; escape 200 + waterlift 166 aparte) | sin escape +918,6 (A4) / +918,5 (A3); con escape +1 284,6 / +1 284,5; canónico +919 / +1 285 | +918,60 y +1 284,60 kg; bruto sin escape 1 490,6; retiros −572 (C0 −462, C4-15 −110); Δv3−v2 = +288,0 | 0,0 | ±1 kg | OK | – |
| C5v3-V02 | Banda del neto [EST] | +899…+1 670 (±30 % del NETO) | ±30 % del BRUTO con escape (1 856,6 kg) y retiros fijos: +728…+1 842; sin escape +471…+1 366 | −17 / +10 (extremo bajo / alto) | ±30 % rotulado | **OBSERVACIÓN** (la banda de A4 subestima: ±30 % se aplica a lo que se estima, no al saldo; igual que C5-V20) | A4: rotular «±30 % del neto» o usar la banda del bruto |
| C5v3-V03 | Acumulado C4+C5 y margen | +2 327 kg = 62 % de 3,73 t; quedan 1,40 t = 5,6 % de la rosca (criterio 15 % ya incumplido) | 2 327 kg = 62,4 %; 1,405 t = 5,65 % | 0,0 | ±0,5 % | OK (aritmética). Incumplimiento del 15 % interno: decide Ana (no es discrepancia de cálculo) | – |
| C5v3-V04 | Centros de C5 sobre C1 (margen absorbe; centro x 8,78, z 1,75) | dLCG −13,48 cm, dKG −0,30 cm (A3-249); LCG 8,176 → 8,091, KG 1,768 → 1,795 | dLCG −13,48; dKG −0,30; dTCG +0,38 cm; C1: LCG 8,0910, KGv 1,7949 | 0,0 | ±0,1 cm | OK | – |
| C5v3-V05 | TCG de C1 con C5 | C5-53 y `c5_07_pesos_v3.txt`: «TCG −2,54 cm»; el K1–K9 de A4 imprime C1 TCG −1,88 cm | mío −1,81 cm (base C4 −2,19 + 0,38; difiere 0,07 cm de A4 por BI2 en y 0,675 vs 0,525) | +0,73 cm vs rótulo (−29 %) | ±0,1 cm | **DISCREPANCIA MENOR de rótulo** (el valor usado en K1–K9 es correcto; el −2,54 no sale de ninguna cuenta mía ni de A4) | A4: corregir C5-53 a −1,9 cm (o aclarar origen del −2,54) |
| C5v3-V06 | T, LCG, KGv, TCG, GMc, asiento de las 18 condiciones (motor propio, libre trimado) | `c5_k1k9_v3.txt` de A4 | máx /ΔT/ 0,0004 m; /ΔLCG/ 0,0001; ΔKGv −0,0005…−0,0006; ΔTCG +0,0007 (BI2 en y 0,675); /ΔGMc/ ≤ 0,0060 (C2, C3; el resto ≤ 0,0021); GMc C1 2,919 (A4 2,913), mínimo E3-C5 2,451 (2,453) | ≤ +0,2 (GMc) | ±0,5 % | OK | – |
| C5v3-V07 | Asiento de C1 | 9,9 → 13,2 cm por popa (límite 17) | 13,51 crudo; −0,22 de sesgo propio = 13,29 | +0,7 | ±0,5 cm | OK | – |
| C5v3-V08 | K1–K9 en 18 condiciones, variante A, mástil 1,6 m² z 7,0 (A4: 16 + 2 de control; A3: 18) | cumplen todas: K1 +2,303 (E3-C5), K2 +0,516, K3 29,0° (C8), K4 +0,170, K5 +0,110, K6 +0,275, K7 +0,198/0,199 (C7), K8 +33,8° (C1), K9 +2,87/2,89 (I1) | cumplen todas: K1 +2,301 (E3-C5), K2 +0,515, K3 mín 44,0° (C2; = margen 29° sobre 15°), K4 +0,170, K5 +0,109, K6 +0,274, K7 +0,197 (C7), K8 +34,26° (C1), K9 +2,874 (I1) | máx /Δ margen/: K1 +0,0058 (C3); K2 −0,0012; K4 −0,0003; K5 −0,0003; K6 −0,0006; K7 −0,0018; K8 +0,70°; K9 −0,019° | ±0,01 (K1–K7); ±1° (K8, K9) | OK | – |
| C5v3-V09 | K8 con las aberturas nuevas (2 × DN100 del espejo z 1,75; boca del escape |y| 1,00 z 2,90; escapes DN40 de BI1/BI2; ventilaciones de BI1/BI2; tomas y salidas de E3) | las nuevas no gobiernan; gobierna TF_LLENADO (73,8° A4; 74,3° mío) | DN100: 89,8° (C1; no se sumerge en E3-C5, L0, C7); boca del escape 89,1–89,4°; DN40 BI1 89,6–89,9°, BI2 88,7–88,9°; vent. BI1 ≥ 89,3°, BI2 ≥ 88,3°; tomas E3 84,2° (C1) – 87,3°; salidas E3 87,5° | +0,5° (sesgo propio) | ±1° | OK | – |
| C5v3-V10 | Sensibilidad (C1 / E3-C5): C5 bruto ±30 % y margen que NO absorbe (+1,285 t en W) | – | +30 %: GMc 2,956 / 2,487, asiento C1 +15,44 cm (−0,22 sesgo: 15,2 < 17); −30 %: 2,882 / **2,416**, asiento 11,57; sin absorber: GMc 2,913 / 2,471, T +1,83 cm (0,9883) | – | GMc ≥ 2,25–2,30; asiento ≤ 17 | OK (mínimo 2,416 y asiento 15,2 dentro de los límites; el rótulo de `c5_06_sens.txt` «+0,997 t» es de v2: la corrida usa +1,285 t) | – |
| C5v3-V11 | Presión de descarga de motobombas BI1/BI2 (HSC 7.7.5.4: 2 chorros; boquilla Ø14,4; lanza 250 kPa; manguera Ø38 × 15 m; colector DN65 17–18 m; elevación 1,85 m; válvula) | necesaria 362–366 (A4), 355–360 (A3, DI 70); **380 kPa** especificado (+4 %) | chorro 12,6–12,9 m³/h a 250 kPa (Cd 0,97–1,0); total 337–351 kPa con manguera lisa (ε 0,05) y **374–389 kPa con ε 0,5 mm** (DI 66/70, L 17/18, K 4–6); 380 kPa: +12,8 % sobre el mínimo, **−2,2 % bajo el máximo** | −7 / +6 respecto de 362–366 | ±10 % | **OK como orden de magnitud [EST]; observación**: el margen de 4 % de A4 depende de la rugosidad de manguera (no definida) y los 250 kPa en lanza **no son HSC** (7.7.5 solo exige ≥ 25 m³/h y capacidad para alimentar 2 bocas; sin presión: texto leído); con 300 kPa en lanza ~405 kPa | A4: rotular 250 kPa como criterio propio y 380 como [EST]; A2: ficha de bomba (curva a 25 m³/h) y de manguera |
| C5v3-V12 | Potencia, motor y autonomía de BI | hidráulica 2,64 kW; eje 4,8–5,9 kW (η 0,55–0,45); motor 7–8 kW; tanque 15 L a 1,7 L/h = 8,9 h | 2 639 W; 4,80 / 5,28 / 5,86 kW; reserva del motor 7 kW × 0,95 sobre el eje: +39 / +26 / +13 %; 8,8 h | −1 (h) | ±3 % | OK [EST] (con η 0,45 la reserva es 13 %; ficha NV) | A2: ficha |
| C5v3-V13 | HSC 7.7.5 .1–.3 con la nueva arquitectura (texto local l. 3877…) | BI1 (E1) y BI2 (E5), ninguna en E3; colector de cubierta sin atravesar máquinas | .1 ≥ 2 bombas de fuentes independientes, ≥ 25 m³/h y ≥ 2/3 de la de achique (9,4): rige 25 ✓; .2 un incendio en un compartimiento no las deja todas fuera (E1/E5 separadas de E3) ✓; .3 el colector no atraviesa espacios de máquinas: las aisladoras de x 7,6 y 12 son superfluas pero no restan ✓; .4 dos bocas ✓; .5 manguera 15 m ✓. **E1 aloja los servos: no es espacio de máquinas de propulsión, pero la motobomba y su tanque de gasoil (15 L) sí lo hacen un local con combustible: ver observación** | – | – | OK (lectura correcta). Observación: gasoil de BI1 (15 L) en E1 con escape DN40 y waterlift a 0,15 m; el detector de C4 cubre E1 (A4) | A3: confirmar que C4 cuenta el tanque de BI1/BI2 en el cálculo de CO₂/aislación de E1 |
| C5v3-V14 | Achique eléctrico 16 m³/h por DN50 | v 2,26 m/s ≥ 2,0 (10.3.5); 28 A por bomba | v = 16/3 600/1,963·10⁻³ = 2,26 m/s; ≥ 14,1 m³/h ✓; 0,66 kW / 24 V = 27,5 A | 0,0 | ±1 % | OK [EST] (η 0,35; fichas NV) | – |
| C5v3-V15 | Ventilación de E3: criterio 3 % del combustible | 84 kW → 12 570 m³/h (ΔT 20 K); entrada neta 0,87 m² (4 m/s), salida 0,58 m² (6 m/s) | energía 1 405 kW/motor ✓; 84,3 kW → 12 571 m³/h; 0,873 / 0,582 m²; aire de combustión 5 510 m³/h = 44 % del caudal. Sensibilidad: ΔT 15 K → 16 760 m³/h, 1,16 m²; ΔT 12 K → 20 950 m³/h, 1,45 m²; 4 % → 1,16 m²; 5 % → 1,46 m² | 0,0 | ±1 % | OK aritmética; **[REF]: ΔT 20 K y 3 % son supuestos, no norma** (rango plausible 0,87–1,45 m²) | A4: rotular el rango como incertidumbre; A2/Ana: ΔT admisible [NV] |
| C5v3-V16 | Áreas netas vs brutas de E3 (A3-254: toma 2 × 0,95 × 0,66 = 1,254 bruta; salida 2 × 0,33 = 0,66 bruta; persiana 70 % [EST; ficha NV]) | toma 0,878 neta ≥ 0,87 ✓; salida 0,46 neta (< 0,58): «pendiente A4/A7» | toma 0,878 → 3,98 m/s (margen **+0,9 %**); con 60 % libre 0,752 m² (4,64 m/s) **NO cumple**, con 50 % 0,627 (5,6 m/s); salida 0,462 neta → **7,56 m/s > 6** (criterio) y < 0,58 m²; mínimo físico sin aire de combustión 0,33 m² (cumple: 0,462); opción A3 0,418 bruta c/u → 0,585 neta, 5,97 m/s (cumple justo); para 0,58 neta con 70 % hacen falta 0,414 m² brutos c/u | – | ±1 % (área) | **DISCREPANCIA MENOR / ABIERTO**: toma cumple solo con ≥ 70 % libre (sin holgura); salida no cumple el criterio conservador con la geometría vigente (A3 lo declara pendiente); [REF] | A3: adoptar la salida de 0,418 m² bruta c/u o declarar el criterio 0,33 m² (físico); A4: decidir criterio de salida; A2: ficha de persiana (% libre) |
| C5v3-V17 | Temperatura de superficie del escape húmedo aislado (DI 254 + 20 mm aislación + camisa, OD 0,30; gas+agua 90 °C) | normal 54–61 °C (ambiente 40–50 °C), 59–72 W/m; falla de inyección (gas seco 500 °C [NV]) 186 °C | normal: 48,8–60,9 °C (ε camisa 0,9 / 0,3; Churchill-Chu + radiación; k lana 0,040 + 0,00018 (Tm−50)), 57–79 W/m; falla 142 °C (ε 0,9) – 183 °C (ε 0,3); con k × 1,5 / × 2: 169 / 191 °C | normal −4…0; falla −2 | ±10 °C | OK [EST] (A4 queda del lado conservador en ε 0,9; k de aislación NV). Límite 220 °C y 225–250 °C de autoignición **[NV: no están en `fuentes/`]**; margen a 220 °C en falla: 29–78 K; **la protección real es la alarma de T/flujo del mezclador (A3-255)** | – |
| C5v3-V18 | Calentamiento de un tubo Ø22 de combustible quieto a 0,030–0,050 m del escape | +3,4 K (normal, aire local calentado) / +49,7 K (falla) a 30 mm; +2,9 / +43,8 K a 50 mm | solo radiación + convección natural (aire no calentado): +1,2 K / +20,6 K a 30 mm; +1,1 / +18,5 K a 50 mm (F 0,29 / 0,25); con flujo 600 L/h: ≤ 0,007 K/m (A4 < 0,01) | A4 conservador (×2–3) | ±5 K | OK: en servicio el tubo queda ≈ al ambiente a cualquier distancia ≥ 0,03; en falla de inyección ≤ 100 °C (A4) o ≤ 71 °C (mío), por debajo de autoignición [NV]; el riesgo real es el goteo sobre el escape (cruces por encima) → condiciones A4-249 (tramos sin uniones, camisa estanca) | A3: mantener «sin juntas sobre el escape» y camisa estanca (ya en A3-253) |
| C5v3-V19 | Holguras de los cruces por encima del escape a z 2,26 (escape OD 0,30, eje de (0,15; 2,00) a (6,50; 2,0685); cielo = zd − 0,15 [convención A3]) | A3-253: al escape L_X 0,067/0,064, F_X_S 0,051, F_X_R 0,053; al cielo 0,070/0,065, 0,052, 0,054 m; altura libre 1,35 m | L_X x 3,18: 67,3 mm / 69,7; x 3,5: 63,9 / 65,2; L_TS x 3,5: 63,9 / 65,2; F_X_S x 4,63: **50,7** / 51,8; F_X_R x 4,38: 53,4 / 54,0 mm; altura libre bajo el caño 1,349–1,350 m; L_TS a y 0,74: 100 mm horizontales al escape; L_X a y 1,30: 140 mm | 0 (±1 mm) | ±2 mm | OK reproducido: **todas ≥ 0,05 m (F_X_S con +0,7 mm de margen: sin tolerancia de montaje; 0,05 m es criterio de A4, 0,030 el mínimo aceptado)**. Altura libre 1,35 m < 1,40 de mi criterio de rutas (en E2 con cruces el paso es agachado) | A3: rotular que F_X_S x 4,63 no tiene holgura constructiva; señalizar/proteger los caños a 1,35 m |
| C5v3-V20 | Contrapresión del escape DN250 con waterlift, plena carga [EST ±40 %] | 2,4–2,7 (A4) / 2,3–2,8 kPa (A3) | monofásico 1,06–1,81 kPa (gas 0,94 kg/s a 90 °C: ρ 0,973, v 19,1 m/s, q 177 Pa; K accesorios 3,4–5,0 + waterlift K 2,1–3,0); con inyección bifásica (factor 1,5–2,5 [REF]) ~1,7–4,5 | −35…−55 vs monofásico; dentro del rango bifásico | ±40 % | OK como orden de magnitud [EST]: no puedo confirmar ±10 % (la contrapresión depende de la guía del D16 [NV]) | A2: guía D16 |
| C5v3-V21 | Contrapresión a ralentí y volumen de reflujo del waterlift | 4,8–9,6 (A4) / 4,9–9,9 kPa (A3); riser desde el eje del waterlift (z 1,91) a la boca z 2,90 | columna 0,99 m: 5,0 kPa al 50 % de llenado, **10,0 kPa al 100 %** (agua de mar; 9,7 agua dulce); reflujo del riser DN250 = 50 L; waterlift 111 L con 45 L de agua: libre 66 L → cabe con 15 L de holgura [EST] | +4 (vs 9,6) | ±5 % | OK (A3 y A4 correctos): **sin margen demostrado contra el típico 10 kPa [NV]**; el waterlift contiene el reflujo con solo 15 L de holgura | A2: límite D16; A4: dejar el rótulo [NV] |
| C5v3-V22 | Masa de escape y waterlift (C5-63) | tubo 200 + 2 waterlift 166 = 366 kg [EST ±35 %] | waterlift Ø420×800: 110,8 L ✓; 38 kg de chapa = e 3,6 mm en acero/inox con tapas (1,33 m²) o 10,6 mm en Al; agua 45 L = 41 %; tubo: manguera 207 / inox 1,5 mm 282 kg (C5-V19, sin cambio) | 0,0 (V) | ±35 % | OK [EST] (material no definido; ficha NV) | – |
| C5v3-V23 | Circulación E2 (piso 0,90) con escape a |y| 1,00 z 2,00, cruces y componentes C5 | R6d: boca TF_E 0,64 / TF_B 0,70 m; «observación de acceso cerrada»; 0 cm sobre el pasillo BAT–TF (0,72 m) | desde el pie de ESC_AUX (5,1; 0): TF_E **0,640**, TF_B **0,671**, TAB 0,760, ESC_AUX2 → ESC_AUX 0,800 m (≥ 0,60); pasillo BAT–TF 0,72 m sin proyección del escape ✓. **Pero la ruta a las bocas de TF cruza la franja |y| 0,85–1,15 bajo el escape con 0,97 m de altura libre sobre el piso** (con altura exigida ≥ 1,30: ruta imposible; además 3 líneas de caños a 1,35 m); control sin escape ni cruces: 0,640 / 0,671 con 1,48 m | 0 (TF_E) / −4 (TF_B) | ±5 % | OK en planta; **OBSERVACIÓN**: «cerrada» solo en ancho; el acceso a los manholes de TF sigue siendo agachado (≈ 1,0 m) bajo el escape caliente (superficie 54–61 °C) | A3: precisar en C5/C6 el criterio de altura libre; Ana: aceptar o pedir otra disposición |
| C5v3-V24 | Circulación E1 (piso 1,00) con BI1, waterlift y servos (R6e) | servo E 0,62 / servo B 0,70; cara de BI1 0,74; waterlift a 0,11 m de BI1; cielo sobre BI1 0,72 | no reproducible 1:1 (método distinto: mi ancho libre desde la abertura de ESC_POP (1,2; 0) a los frentes de servos y BI1: ≥ 1,16 m; con el pie (1,55; 0) de A3 el extremo cae a 0,15–0,25 m de las caras: 0,32–0,40, artefacto del punto final); cajas: BI1–servo E 0,10 m (dy), BI1–waterlift 0,15 m (3D), waterlift–servo E 0,10 m (dz), cielo sobre BI1 0,709–0,723, sobre waterlift 0,255–0,271 m; **BI1 (y ≥ 0,30) roza la abertura de ESC_POP en x 1,3–1,5 (borde y 0,30; escala de 0,5 m deja 0,05 m)** | – | ±0,05 m | **OBSERVACIÓN** (no puedo confirmar 0,62/0,74; en mi modelo ≥ 0,60 salvo el borde de la escala junto a BI1) | A3: verificar que el pie de ESC_POP (1,2 vs 1,55) y los 0,05 m al costado de BI1 cumplen con el cuerpo de una persona |
| C5v3-V25 | Circulación E5 (BI2 en el módulo de estiba partido; R10a) | R10a 0,61 m; pasillo central 0,90; estiba −0,31 m³ (−9 %) | escotilla ESC_PP 0,600 m (límite ≥ 0,60: sin holgura); pasillo central 0,900 m; ancho al llegar a BI2 desde la escotilla 0,60 (el 0,52 con extremo a 0,25 m de la cara es artefacto); estiba perdida 0,308 m³ de 1,584 (19 % del módulo E; 9 % del total 3,3 m³) | −2 (0,61 vs 0,60) | ±0,02 m | OK (en el límite) | – |
| C5v3-V26 | Descargas del espejo (2 × DN100, z 1,75) y boca del escape (z 2,90) vs flotación final de avería del espejo 1,72–2,01 m (A4-113) | las 2 bocas DN100 bajo la flotación de avería: dependen de la retención de cierre positivo; la DN65 de BA3 desaparece | sin cambio respecto de C5-V28: con 2,01 m quedan sumergidas (+26 cm); con 1,72 m la DN100 queda 3 cm sobre; el escape (z 2,90) queda 0,89–1,18 m sobre; una abertura menos (DN65) | – | – | OK (sin novedad) | A3/A4: indicar en el plano qué caso de avería sumerge cada boca (pendiente V28) |
| C5v3-V27 | Consumo, autonomía y carga eléctrica | sin cambio (248 L/h; 366/305 MN); BA3 eliminada: sin banco ni 183–217 A; BI con batería propia 12 V 50 Ah | C5-V01/V02 vigentes (11,803 L/MN; 366/305 MN); la corriente del achique 28 A por bomba (V14) | 0,0 | ±0,5 % | OK [REF]. Sustituye a C5-V11/V13 (BA3 y banco): **dejan de aplicar** | – |
| C5v3-V28 | Cita de C5-45/46/41 (HSC 7.7.5.1–.5, 10.3.5, 10.3.8) | 7.7.5 correctamente aplicada; plan B de 10.3.8 = BI1 | texto 7.7.5.1–.6 leído (l. 3877–3910): coincide; 7.7.5 **no fija presión** (confirmado) ; 10.3.8: la aspiración de emergencia a bomba que «no sea de achique…»: BI1 (bomba de incendio a motor) califica, la bomba de mar del D16 [NV] | – | – | OK (bien leída) | – |

**Pendiente / no verificado en esta ronda (no es discrepancia)**
- [NV]: fichas de motobomba diésel 25 m³/h a 380 kPa, waterlift para 551 kW (K, volumen, masa), bomba eléctrica 24 V 16 m³/h, D16 MH (contrapresión máxima, si exige silenciador, temperatura de gas 500 °C, PTO ya no usada), persiana de E3 (% libre), k de la aislación, 220 °C de superficie y autoignición 225–250 °C (no están en `fuentes/`); Ord. 1/20, 3/05, 8/99; MARPOL; ABS Parte 4.
- No recalculado: ventilación y escape DN40 de BI1/BI2 (aire de combustión, calor 2,6 kW), aspiración de BI2 con válvula de fondo en E5 (altura estática ≤ 3 m [EST de A4]), longitud de tubería de los ramales, presión de prueba de C3 con las nuevas cargas locales de 146 kg (pedido de A3-252 a C3), trazados 3D fuera de los cruces y de E1/E2/E5, y la curva real de la bomba.

# Anexo A. Planos de C5

Los planos (`.dxf` de AutoCAD con capas normalizadas, `.pdf` vectorial y `.png`) están en `entregables/C5/planos/`. Escala sugerida 1:50 (cotas en metros en el modelo; el DXF está en milímetros). Cada plano trae el rótulo de entrega con [completar: alumna/legajo/fecha] y una nota [NV]; los rótulos son los del dibujo de A3 (v3.2) y no se reposicionaron; en los cuatro planos algunos textos quedan cercanos entre sí y se leen mejor en el `.dxf` ampliado.

VISTA|entregables/C5/planos/C5_01_combustible.png|Plano C5_01: sistema de combustible (planta, perfil, esquema funcional con sentido de flujo, lista de símbolos y notas).

VISTA|entregables/C5/planos/C5_02_refrigeracion.png|Plano C5_02: sistema de refrigeración y escape húmedo con waterlift (planta, perfil, esquema por motor con alarma TSH/FSL, lista de símbolos y notas).

VISTA|entregables/C5/planos/C5_03_lubricacion.png|Plano C5_03: sistema de lubricación, trasiego y descarga de aceite usado.

VISTA|entregables/C5/planos/C5_04_achique_lastre_incendio.png|Plano C5_04: achique con bombas eléctricas, lastre (no aplica) e incendio con motobombas BI1 (E1) y BI2 (E5) a 400 kPa (250 kPa en lanza = criterio de A4), colector de cubierta con aisladoras VA-A y VA-B y canaletas CAN-1…3.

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
