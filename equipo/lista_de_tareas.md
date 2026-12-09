# Lista de tareas (dueño: Agente 1 – Organizer)
Formato: `- [ ] ID | Agente | Variable/entregable | Info necesaria | Depende de`
Estado al 2026-12-09 (Agente 1). **C0–C3 CERRADOS en v14 (C3 en v14.2; Ana autoriza cambiar C0–C3 si C4 lo requiere)**; etapa en curso: **C4** (sección propia, antes de «División del trabajo»). (Texto previo, 2026-12-07:) **C2 CERRADO** (entregables/C2; Ana decidió NO rehacer C0/C1 con el motor real: la diferencia se documenta en C2 y C3). Etapa en curso: **C3** (sección propia). **C0 CERRADO en v13** (`valores_finales_C0.md`, A4-95: v13 supera v6/v7/v12; los entregables A5 de C0 `[~]` siguen en actualización a v13). C1 CERRADO (entregables/C1). Estados: `[ ]` pendiente, `[~]` en curso, `[x]` hecha. Los agentes 3 y 4 piden actualizaciones de estado al Organizer.

## 0. Marco de la etapa
- Consigna C0 (`contexto/texto/C0_Proyecto_Basico.txt`), resultados esperados: (1) perfil operacional, (2) características principales, (3) formas del casco, (4) arreglo general preliminar.
- Requerimientos del armador: 8 prácticos + 3 tripulantes (11 personas), 21 kn de servicio, 300 MN de autonomía, hélice de paso fijo, Ordenanza 4-17 PNA.
- Herramientas: no hay Maxsurf ni AutoCAD. Formas = modelo paramétrico en Python (offsets + hidrostáticas por integración, exportable a DXF/IGES); tanques y espacios = tablas de volúmenes/centros en Python; planos = DXF (ezdxf) + PDF; informe = .docx (python-docx) + fuente .md. La corrida final en Maxsurf/AutoCAD queda para el alumno con los offsets provistos.
- Todo valor de diseño cita su fuente (`fuentes/`) o su cálculo (`calculos/agenteN/`).

### Restricciones normativas a verificar (Ordenanza 4-17 PNA, art. 4 y Agregados)
| Ref. | Requisito |
|---|---|
| 4.3.1.1 | Lw/∇^(1/3) > 4,2 (Lw en flotación a máxima carga, ∇ volumen de carena en m³) |
| 4.3.1.2 | Francobordo mínimo en perpendicular de proa a media carga: fb = 52,5·Lw + 190 mm (aguas protegidas); fb = 75·Lw + 230 mm (costera: Río de la Plata, zonas marítimas) |
| 4.3.1.3 | 3 < Lw/b < 5 (b = manga en flotación) |
| 4.3.2 | Comportamiento marinero: Beaufort 6 / Hs 4 m (marítima y Río de la Plata); Beaufort 5 / Hs 2 m (rada, ría, Río de la Plata interior); Beaufort 3 / Hs 0,5 m (ríos interiores) |
| 4.3.3 | Si Lw y v difieren del Agregado 2: v/(Lw)^(1/2) ≥ 4 [VERIFICAR la expresión exacta en el PDF, el texto extraído está degradado], RMS aceleración vertical en puesto de mando ≤ 0,275 g (60–80 % de la velocidad mínima), RMS de rolido ≤ 6° |
| 4.3.3.4 | Lw mínima: ≥ 6,5 m ríos interiores; ≥ 16 m Río de la Plata y navegación marítima; ≥ 10,5 m zona protegida |
| Agregado 2 | Eslora total/velocidad: Río de la Plata 21 m/14 kn; Paraná y Uruguay 10 m/10 kn; Bahía Blanca 21 m/14 kn; Quequén y Mar del Plata 13 m/10 kn; San Antonio Este y Deseado 16 m/12 kn; Punta Quilla 21 m/14 kn; Puerto Madryn y San Julián 12 m/14 kn |
| 4.4 | Cubierta de embarco/desembarco continua y completa de proa a popa; sin borda; pasillos de circulación ≥ 700 mm; barandas ≥ 900 mm; tapas enrasadas estancas |
| 4.6.1 | Visibilidad desde la timonera de la zona de embarco/desembarco y de los tripulantes en maniobra |
| 4.6.2 | Acomodación cerrada y ventilada; butacas ≥ 450 mm de ancho, 620 mm en sentido perpendicular al respaldo; ≥ 400 mm entre personas; ≥ 120 mm persona–respaldo enfrentado; pasillos ≥ 500 mm netos e iguales al ancho de las puertas; ≥ 2 salidas (una a proa y otra a popa; salidas laterales ≥ 500 × 700 mm); altura de cabina ≥ 1980 mm; puesto de reunión ≥ 0,35 m²/persona en cubierta; evacuación en ≤ 3 min; cartel de personas máximas |
| 4.6.3 | Inodoro y lavabo si el viaje redondo supera 1 h |
| 4.7 | Mínimo DOS motores = dos vectores de propulsión; alarmas; arranque independiente |
| 4.8 / 4.9 | Ventilación y protección de locales de motores/tanques; baterías aisladas; dos baterías por motor; generador acoplado a cada motor o alternador independiente |
| 4.10 | Dos timones o equivalentes telecomandados; diámetro táctico ≤ 3 esloras; medio auxiliar de gobierno |
| 4.11 | Velocidad requerida con carga completa, mar calmo y 90 % de la potencia máxima continua |

Nota de enlace: los requisitos del armador (21 kn, 300 MN) superan los 14 kn del Agregado 2 para el Río de la Plata y Bahía Blanca; quedan cubiertos con margen. La zona de operación se decide en C0.1.2.

---
## C0 – Proyecto básico

### Parte 1 – Perfil operacional
- [x] C0.1.1 | Agente 2 | Ficha de la Ordenanza 4-17 + OM 3/79 (artículos aplicables, Agregados 1–4) | Los PDF de `contexto/normativa/` | –
- [x] C0.1.2 | Agente 3 | Zona de operación y puerto de asiento (p. ej. Río de la Plata / Bahía Blanca): distancia al punto de embarco, tiempo de viaje redondo, estado de mar y Beaufort de diseño | Agregado 2 de la Ordenanza, derroteros, pilot stations (fuentes 2.1) | C0.1.1
- [x] C0.1.3 | Agente 2 | Buques modelo: 5–10 lanchas de prácticos (eslora, manga, calado, desplazamiento, velocidad, potencia, motores, hélices, material, planos de arreglo y fotos). Fuentes: astilleros (Damen, Camarcon, Alicante, Armón, Metalships, Sanmar), operadores (Prácticos de Buenos Aires, Bahía Blanca), Interpilot, catálogos, Jane's | Parámetros de C0.1.2 | C0.1.2
- [x] C0.1.4 | Agente 2 | Prácticas locales de embarco/desembarco (escala de práctico, defensas, puertos), prestadores locales y requisitos PNA | Zona de C0.1.2 | C0.1.2
- [x] C0.1.5 | Agente 3 | Análisis del perfil operacional de los modelos y adecuación al ámbito local: misión, ciclo de operación (puerto → punto de embarco → regreso), tiempos, % de tiempo a 21 kn, condiciones de carga (salida, llegada, 10 % consumibles) | Fichas de C0.1.3 y C0.1.4 | C0.1.3, C0.1.4
- [x] C0.1.6 | Agente 3 | Selección de los aspectos de los buques modelo que se adoptan, con motivos (inciso d de la consigna) | C0.1.5 | C0.1.5
- [x] C0.1.7 | Agente 4 | Perfil de carga y personas: 11 personas, equipaje de prácticos (kg/persona), víveres, agua, aguas residuales, equipos de seguridad (balsa, chalecos, bote de rescate si corresponde por Agregado 3) | Ordenanza (Agregado 3), C0.1.1 | C0.1.1
- [x] C0.1.8 | Agentes 3+4 | **Debate conjunto 1**: especificación técnica ampliada (requisitos de cátedra + adicionales: zona, estado de mar, materiales, Lw, tipo de casco, número y tipo de motores, hélices o waterjets, número de timones, inodoro, 2 salidas, etc.) | C0.1.5, C0.1.6, C0.1.7 | C0.1.5, C0.1.6, C0.1.7
- [~] C0.1.9 | Agente 5 | Redacción de la Sección 1 del informe .docx: (a) buques modelo con imágenes y planos, (b) análisis operacional y adecuación local, (c) parámetros adoptados y especificación ampliada, (d) aspectos adoptados | Resultados de C0.1.3–C0.1.8 | C0.1.8

### Parte 2 – Características principales
- [x] C0.2.1 | Agente 2 | Base de datos de buques similares (≥ 15): L, Lw, B, T, D, Δ, v, P instalada, peso en rosca, material | Búsqueda en fuentes y catálogos | C0.1.3
- [x] C0.2.2 | Agente 2 | Métodos publicados de proyecto básico para lanchas de planeo o semi-planeo y desplazamiento rápido (Savitsky, Holtrop, Lewis, Watson, Parsons, Larsson, Radojčić; regla de peso en rosca según material) | Bibliografía | –
- [x] C0.2.3 | Agente 3 | Regresiones L–Δ, B–L, T–L, D–L, v–P para la muestra; selección del método (regresión + publicaciones combinados) | Muestra C0.2.1, métodos C0.2.2 | C0.2.1, C0.2.2
- [x] C0.2.4 | Agente 3 | Régimen de navegación a 21 kn: Fn, Fn_∇ y v/√Lw; decisión entre desplazamiento rápido, semi-planeo o planeo | Δ preliminar de C0.2.3 | C0.2.3
- [x] C0.2.5 | Agente 3 | Dimensiones principales L, Lw, B, b, T, D: Lw/∇^(1/3) > 4,2; 3 < Lw/b < 5; Lw mínima por zona; eslora/velocidad del Agregado 2; relaciones B/T, L/D | C0.2.3, C0.2.4, C0.1.8 | C0.2.3, C0.2.4, C0.1.8
- [x] C0.2.6 | Agente 3 | Coeficientes de fineza (CB, CP, CM, CWP) y LCB (con la posición del CB respecto de la sección media y del Fn) | Series sistemáticas, regresión | C0.2.5
- [x] C0.2.7 | Agente 3 | Francobordo mínimo en perpendicular de proa a media carga (fb = 75·Lw + 230 mm costero, o 52,5·Lw + 190 mm si zona protegida) y puntal | Lw de C0.2.5, zona de C0.1.2 | C0.2.5
- [x] C0.2.8 | Agente 4 | Determinación de pesos del buque en rosca por grupos: casco, superestructura, planta propulsora, sistemas, armamento, equipamiento. Peso en rosca preliminar por regresión/fórmula | Material del casco (aluminio/acero/PRFV), muestra C0.2.1, motores de C0.2.9 | C0.2.1, C0.2.5
- [x] C0.2.9 | Agente 4 | Potencia propulsiva preliminar: resistencia (Savitsky/Holtrop/Compton según régimen), coeficientes propulsivos, rendimiento total, potencia de freno a 21 kn con margen de mar y servicio; verificación con la Ordenanza 4.11 (90 % MCR); selección de dos motores y dos líneas de ejes | Δ, régimen C0.2.4, formas C0.2.5 | C0.2.4, C0.2.5
- [x] C0.2.10 | Agente 4 | Porte bruto: combustible para 300 MN a 21 kn (con reserva 10–20 %), personas y equipaje, agua dulce, aceite, víveres, aguas residuales | Consumo específico de C0.2.9, perfil de C0.1.7 | C0.2.9, C0.1.7
- [x] C0.2.11 | Agente 4 | Estimación de la altura del centro de gravedad (KG) estándar por regresión y de posición del LCG de cada grupo de pesos y de cada consumible | Pesos C0.2.8, C0.2.10; arreglo preliminar de C0.4.1 | C0.2.8, C0.2.10
- [x] C0.2.12 | Agentes 3+4 | **Debate conjunto 2**: verificación del calado (Δ = peso en rosca + porte bruto → T obtenido vs. T de diseño), consistencia KG con KB estimado y LCG con LCB. Si no cierra: iterar L, B, Cb, pesos. | C0.2.5–C0.2.11 | C0.2.5–C0.2.11
- [x] C0.2.13 | Agente 4 | Verificación normativa de la potencia y la propulsión: dos motores/vectores, hélice de paso fijo, v/√Lw o Agregado 2, diámetro táctico por timones | C0.2.9, Ordenanza 4.7, 4.10 | C0.2.9
- [~] C0.2.14 | Agente 5 | Redacción de la Sección 2 del informe: regresiones (gráficos), coeficientes, potencia, pesos, calado, verificación de KG/LCB | Cálculos de `calculos/agente3/` y `agente4/` | C0.2.12

### Parte 3 – Formas del casco
- [x] C0.3.1 | Agente 3 | Definición de perpendiculares (Ppr en la intersección de la roda con la flotación de diseño; Ppp según propulsión y gobierno), eslora de reglas (96 % de la eslora a 85 % del puntal) y referencias de coeficientes | T de diseño de C0.2.12 | C0.2.12
- [x] C0.3.2 | Agente 3 | Modelo paramétrico del casco en Python (parámetros: curva de áreas seccionales, cuaderna maestra, quilla, pantoka, astillamiento de fondo, línea de crujía de proa y popa, bocas de túnel si aplica) con tabla de offsets | Dimensiones y coeficientes C0.2.5–C0.2.6 | C0.3.1
- [x] C0.3.3 | Agente 3 | Hidrostáticas por integración (∇, Δ, LCB, VCB, Cb, Cp, Cwp, LCF, KMt, KMl, TPC, MTC) a la flotación de diseño; contraste con valores objetivo de C0.2 y con las relaciones de la Ordenanza | C0.3.2 | C0.3.2
- [x] C0.3.4 | Agente 3 | Verificación de la Ordenanza sobre las formas: Lw/∇^(1/3), Lw/b, francobordo en proa, línea de margen y cubierta continua, sin borda | C0.3.3 | C0.3.3
- [x] C0.3.5 | Agente 4 | Revisión cruzada: LCB y KB del modelo vs. LCG y KG de C0.2.11; ajuste de la distribución de pesos o del LCB | C0.3.3, C0.2.11 | C0.3.3
- [x] C0.3.6 | Agentes 3+4 | **Debate conjunto 3**: aceptación del casco (iterar formas hasta que ∇, LCB y T coincidan con C0.2 y las verificaciones normativas cierren) | C0.3.4, C0.3.5 | C0.3.4, C0.3.5
- [~] C0.3.7 | Agente 5 | Plano de líneas (.dxf y .pdf): plano de cuadernas, longitudinal y de la flotación; tabla de offsets; exportación del modelo 3D (DXF 3D/IGES) | Offsets finales C0.3.2 | C0.3.6
- [~] C0.3.8 | Agente 5 | Redacción de la Sección 3 del informe: descripción de formas, perpendiculares, tabla hidrostática, comparación con objetivo | C0.3.3, C0.3.6 | C0.3.6

### Parte 4 – Arreglo general
- [x] C0.4.1 | Agente 3 | Disposición general preliminar: cubiertas y niveles, subdivisión (mamparos estancos), zona de embarco/desembarco, cabina, timonera, sala de máquinas, pañoles, escaleras y accesos | Modelos de C0.1.6, formas C0.3.2 | C0.3.2
- [x] C0.4.2 | Agente 4 | Definición de tanques (combustible, agua dulce, aceite, aguas grises y negras, lastre si corresponde) y espacios: volúmenes, posiciones, centros de gravedad, permeabilidades, efecto de superficies libres | Porte bruto de C0.2.10, formas C0.3.2 | C0.3.6
- [x] C0.4.3 | Agente 4 | Cálculo de tanques en Python (tablas de volumen, LCG, VCG, TCG vs. nivel) en reemplazo de Maxsurf Stability | C0.4.2 | C0.4.2
- [x] C0.4.4 | Agente 4 | Verificación normativa del arreglo: butacas 450 × 620 mm, pasillos ≥ 700 mm en cubierta y ≥ 500 mm en cabina, altura de cabina ≥ 1980 mm, dos salidas (proa y popa), puesto de reunión ≥ 0,35 m²/persona, inodoro y lavabo si el viaje es > 1 h, timonera con visión de la zona de embarco, aislamiento de baterías, ventilación de sala de máquinas | Ordenanza 4.4–4.9, C0.4.1 | C0.4.1
- [x] C0.4.5 | Agente 3 | Accesibilidad para mantenimiento de motores y tanques (pasillos, bocas de hombre, espacios libres) y escala de la persona humana | C0.4.1, C0.4.2 | C0.4.1, C0.4.2
- [x] C0.4.6 | Agentes 3+4 | **Debate conjunto 4**: cierre del arreglo (volúmenes de tanques vs. valores de diseño, recalcular KG/LCG final, verificar que todos los requisitos de la Ordenanza estén cubiertos) | C0.4.3, C0.4.4, C0.4.5 | C0.4.3, C0.4.4, C0.4.5
- [~] C0.4.7 | Agente 5 | Plano de arreglo general en DXF y PDF: perfil y plantas (cubierta principal, cabina, sala de máquinas, bodegas), cuadros de niveles de piso, escalas, personas a escala, butacas, salidas, tanques | Decisiones C0.4.6 | C0.4.6
- [~] C0.4.8 | Agente 5 | Redacción de la Sección 4 del informe: arreglo general, tanques y espacios, verificación normativa | C0.4.6 | C0.4.6

### Cierre y revisión
- [~] C0.5.1 | Agente 5 | Ensamble del informe C0 en .docx (portada, índice, 4 secciones, anexos con tablas y fuentes) + fuente .md, en `entregables/C0/` | C0.1.9, C0.2.14, C0.3.8, C0.4.8 | C0.1.9, C0.2.14, C0.3.8, C0.4.8
- [~] C0.5.2 | Agente 5 | Entrega del paquete C0: informe .docx, plano de líneas, arreglo general (DXF+PDF), offsets, scripts del modelo de casco y tanques, instrucciones para repetir en Maxsurf | C0.5.1, C0.3.7, C0.4.7 | C0.5.1, C0.3.7, C0.4.7
- [~] C0.6.1 | Agente 6 | Revisión contra el checklist de la consigna: (1) perfil operacional con a–d, (2) características principales con regresión + métodos, coeficientes, LCB, KG, potencia, pesos en rosca y porte bruto, calado, centro de gravedad, (3) formas con perpendiculares y coeficientes coherentes, (4) arreglo general con escala humana, niveles de piso, escaleras, tanques | C0.5.2 | C0.5.2
- [~] C0.6.2 | Agente 6 | Revisión contra la Ordenanza 4-17 (checklist de la tabla del Marco) y cada decisión de diseño con su fuente | C0.5.2 | C0.5.2
- [~] C0.6.3 | Agente 6 | Informe de observaciones en `equipo/revisiones_agente5.md`; las correcciones se reasignan a los agentes y se repite hasta aprobar | C0.6.1, C0.6.2 | C0.6.1, C0.6.2

---
### Tareas surgidas durante C0 (agregadas 2026-12-05)
Valores canónicos vigentes: cierre A4 "v6" (`decisiones_agente4.md`, A4-30…36: Δ 36,08/35,65/32,53 t, rosca 30,42 t, tanque 4 150 L, D hélice 0,90 m, MCR req. 1 060 kW, 2 × 519 kW). El pedido de la alumna menciona "v7": no figura en los archivos; C0.7.9 la define si hace falta (consolidar v6 + A3-50…52). Todo lo de A5 usa SOLO esa tabla.
- [x] C0.7.1 | Agente 2 | Ampliación de buques modelo (30 lanchas, F01) y fichas F09 (BWB Pilot 20/22 WP) y F10 (consumos) | Búsqueda web | C0.1.3
- [x] C0.7.2 | Agentes 3+4 | Re-selección de buques modelo (M1 ORC 181, M2, M3 + BWB 20 WP, NTUA como contraste) y aspectos adoptados; actualización de A3-31…34 / A4-21…24 | F01, F06–F10 | C0.7.1
- [x] C0.7.3 | Agente 3 | Habitabilidad (decisión de la alumna): 2 cuchetas, toilette con inodoro marino/lavamanos, cocina con anafe eléctrico sin gas (A3-36…38) | Ord. 4.6.3 | C0.4.1
- [x] C0.7.4 | Agente 4 | Masas/centros de habilitación y balance eléctrico del anafe (A4-26, A4-29; +0,190 t de A3-41/42 sumados en A4-36) | C0.7.3 | C0.7.3
- [x] C0.7.5 | Agentes 3+5 | Auditoría normativa del arreglo (N-01…N-47: escaleras, escapes, puertas, alturas, cubierta; A3-41…47; revisiones_agente5.md) | F11–F15, Ord. 4.4–4.6 | C0.4.6
- [x] C0.7.6 | Agentes 3+4 | Evaluación de túnel de hélice (F16/F17/F18): DECIDIDO sin túnel; D 0,90 m, hub z 0,215, eje 9,0°, T20 solo reservado (A4-30…32, A3-48…50) | F17, F18 | C0.2.9
- [x] C0.7.7 | Agente 4 | Respuestas a A7: definición de calado (A4-33), Savitsky acotado (A4-34), reserva 20 % → 4 150 L (A4-35), cierre v6 (A4-36) | verificaciones_agente7.md | C0.7.6
- [x] C0.7.8 | Agente 3 | Alineación de `valores_finales_C0.md` con cierre v6 y piso de alojamiento 0,36 m (A3-51/52; C0-V01, C0-N11) | cierre_v6.txt | C0.7.7
- [ ] C0.7.9 | Agentes 3+4 | Confirmación cruzada pendiente: A4 ratifica A3-48/49 y pedidos 1–4 (D 0,90, tanques x 2,5–5,05 m); A3 aplica +1,6 % de volumen de combustible; recalcular `cierre_v6` con el JSON regenerado y emitir la tabla final (v7 si cambia algo) | A3-48…52, A4-30…36 | C0.7.8
- [ ] C0.7.10 | Agente 2 | Pedidos abiertos: Gerr Tabla 7-1 (inaccesible; la alumna debe aportar la página), descenso de reductores angulares ZF 665, efecto ψ→η_o (Gutsche/Boswell), ISO 14122-3 completa, Ord. 3-19 Anexos, Workboat Code cap. 6/15 | INDICE.md (F13–F16) | –

### Cierre de C0 (CERRADO en v13, 2026-12-06; las tareas C0.7.9/C0.8.x refieren a v6/v7 y quedan superadas por v13; solo A5/A6/A7 pendientes de empaquetado y re-verificación)
- [ ] C0.8.1 | Agente 5 | Actualizar informe .docx/.md y planos (líneas, AG) a los valores v7 (v6 vigente) y resolver R-01…R-24 (empaquetar `entregables/C0/modelo/`, DXF de tanques, LEEME_Maxsurf, PNG ≥ 200 dpi, carátula/índice, unificar Δ/DW/consumo/KMt, aclarar T 0,985/0,988/0,98 m) | C0.7.9, revisiones_agente5.md, C0-V01/H07 | C0.7.9
- [ ] C0.8.2 | Agente 3 | Respuestas a R-05, R-06, R-12, R-21 (superficies de cubierta, escalón de umbral, brazolas vs enrasadas, leyenda de planos) y datos de peldaños de ESC_SM/ESC_ALOJ | revisiones_agente5.md | C0.7.9
- [ ] C0.8.3 | Agente 4 | Respuestas a R-02, R-03, R-04, R-07, R-09, R-13, R-16, R-17: condición de diseño única, cadena de consumo, KMt con asiento, calado previsto, KG estándar | revisiones_agente5.md | C0.7.9
- [ ] C0.8.4 | Agente 3 | R-08 (tabla objetivo vs resultado de coeficientes, A3-N02) y R-10 con A2 (perfil de misión Río de la Plata/Bahía Blanca) | A3-N02, F02 | C0.7.9
- [ ] C0.8.5 | Agente 6 | Revisión final (ronda 2) del paquete C0 contra consigna y Ordenanza; cierre de R-01…R-24 | C0.8.1–C0.8.4 | C0.8.1
- [ ] C0.8.6 | Agente 7 | Re-verificación final de los valores v7 del informe (ver sección Agente 7, C0.V3) | C0.8.1 | C0.8.1

### Agente 7 – Verificador (`.claude/agents/verificador.md`; edita solo `equipo/verificaciones_agente7.md` y `calculos/agente7/`)
Verifica sin importar módulos de A3/A4; tolerancias: hidrostáticas ±1 %, pesos ±0,5 %, potencia ±5 %. Discrepancias se devuelven a A3/A4 vía su archivo; A7 no decide diseño.
- [x] C0.V1 | Agente 7 | Verificación independiente de C0 v5: hidrostáticas (H01–H07), pesos/centros (P01–P08), resistencia/potencia/autonomía (R01–R08), normativa (N01–N14) | offsets, arreglo_general.json, cierre_v5 | C0.4.6
- [~] C0.V2 | Agente 7 | Verificar cierre v6/v7: Δ, T (definición A4-33), LCG, KG, GMt con asiento, P_E, MCR, 4 150 L/20,4 % de reserva, +0,190 t, cobertura de hélice, altura de alojamiento 2,001 m; cerrar C0-V01, N11, N14 | cierre_v6.txt, C0.7.9 | C0.7.9
- [ ] C0.V3 | Agente 7 | Re-verificación final: cifras del informe .docx y de los planos contra el cierre vigente, más Ord. 4-17 completa (4.3.1.1 con Δ máxima carga, R-02) | C0.8.1 | C0.8.1
- [x] C1.V1 | Agente 7 | Etapa C1: ver sección C1.6 (C1.V1/C1.V2) | salidas de C1 | C1.3–C1.6
- [ ] C2.V1 (ver C2.V2 para tareas detalladas) | Agente 7 | Etapa C2: resistencia (NTUA/Savitsky), hélice (B-series/Gawn, cavitación), inmersión 0,35 D, ψ ≈ 15°, rpm y reductor | salidas de C2 | C2
- [ ] C3.V1 | Agente 7 | Etapa C3: escantillonado aluminio (reglas/norma elegida), módulo de sección, pesos de estructura vs rosca | salidas de C3 | C3
- [ ] C4.V1 | Agente 7 | Etapa C4: evacuación ≤ 3 min, balsas/chalecos (Agregado 3), arreglo de seguridad | salidas de C4 | C4
- [ ] C5.V1 | Agente 7 | Etapa C5: balance eléctrico, combustible, ventilación, bombas y tuberías | salidas de C5 | C5

## Temas abiertos que pasan a C1–C5
| Tema | Origen | Etapa | Responsable | Nota |
|---|---|---|---|---|
| Inmersión de hélice 0,35 D (deseable ≥ 0,5 D; Gerr Tabla 7-1 no accesible) y ψ ≈ 15° ([EST], pérdida 3,7 % de η_o) | A4-32, A3-48, C0-N14 | C2 | A4 (A3 geometría) | Verificar con hélice real (Gawn/B-series o CFD); reductor angular; T20 reservado |
| Evacuación en ≤ 3 min (4.6.2) [EST] | A3-46, N-35 | C4 | A3/A4 | Estudio con ESC_SM abierta/cerrada (N-05) |
| GM/estabilidad (GMt ≈ 2,8–3,0 m, muy alto), criterios intactos, KG crítico, aberturas de inundación | C0 2.11, R-04, R-09 | C1 | A4 (A3 aberturas) | Cuadernillo (ver esqueleto) |
| Gerr (Propeller Handbook, Boat Mechanical Systems) no accesible: ningún valor atribuido | F16 | C2 | A2 + alumna | Aportar la página de la Tabla 7-1 |
| Altura neta de alojamiento 2,001 m (margen 21 mm) y vigas de 0,09 m | A3-51, C0-N11 | C3 | A3 | Confirmar al escantillonar |
| Masas [EST] de habilitación/electricidad sin fuente (0,391 + 0,190 t) | A4 "Puntos NO cerrados" | C1 (peso en rosca) / C5 | A4 | Prueba de inclinación virtual |
| Savitsky fuera de validez (Lk > Lw), ±20–30 %; asumir acotado | A4-34 | C2 | A4 | Ensayo/CFD o NTUA |
| Calado bajo (0,98 m) vs regresión (1,57 m) | R-07 | C1/C2 | A3/A4 | Justificar y vigilar francobordo |
| Brazolas vs tapas enrasadas en cubierta de embarco; pasamanos y peldaños | R-12, N-02/03/06 | C3/C4 | A3 | Normas ISO 14122-3 pendientes |
| Baterías, generación, baño/cocina eléctrica, aguas negras | A4-29, A3-37/38 | C5 | A4 | Balance eléctrico detallado |
| Marcado de calados y francobordo Ord. 5/03 | consigna C1 | C1 | A3 | |

## C1 – Cuadernillo de Estabilidad (`contexto/texto/C1_Cuadernillo_Estabilidad.txt`) – desglose Agente 1, 2026-12-06
**Entrada canónica: C0 CERRADO en v13** (`calculos/agente3/salida_c04/valores_finales_C0.md`; `equipo/decisiones_agente4.md` A4-95; `calculos/agente4/cierre_v13/salida/cierre_v13.txt`). v13: Δ 32,91 t (plena), LCG 8,193 m, KG 1,787 m, T 0,952 m (Lw/2), GMt 2,60 m sin asiento, Lw 19,50 m, LOA 21 m, B 6,00 m, D 2,45 m, fb Ppr 2 091 mm. Toda cifra de C1 parte de esa tabla; si C0 cambia, se reabre C1.

### Normativa y criterios aplicables (A2 abastece fichas; [VERIFICAR] = no hay texto en el repo, A2 lo consigue)
| Norma | Uso en C1 | Estado de la fuente |
|---|---|---|
| Ord. PNA 1/16 (estabilidad intacta; 3.6.4 contenido del cuadernillo; condiciones de carga mínimas y criterios según servicio/navegación) | Criterios y condiciones de carga obligatorios; estructura del cuadernillo | [VERIFICAR] no está en `contexto/normativa/` |
| Ord. PNA 2/16 (prueba de inclinación; modelo de informe; recomendaciones hidrometeorológicas) | Item 4 y anexo m | [VERIFICAR] |
| Ord. PNA 5/03 (francobordo, buques no pesqueros) | Item 1; la consigna cita 1/19 solo para pesqueros (no aplica) | [VERIFICAR] |
| Ord. PNA 29/71 (marcas de calado) | Item 2 | [VERIFICAR] |
| Ord. PNA 4-17 (art. 4.3.1.2 francobordo en Ppr; 4.3.1.1; 4.4 cubierta sin borda) y OM 3/79 | Ya en repo; fb mínimo de proa es un piso adicional; OM 3/79 para ver si impone estabilidad/compartimentado de alta velocidad | En repo (`contexto/normativa/`) |
| IMO IS Code 2008 (Res. MSC.267(85)), Parte A cap. 2: GZ área 0–30° ≥ 0,055 m·rad, 0–40° ≥ 0,090, 30–40° ≥ 0,030; GZ a ≥ 30° ≥ 0,20 m; GZmáx a ≥ 25°; GM0 ≥ 0,15 m; criterio de clima (2.3) | Referencia o criterio de la Ord. 1/16 si ésta lo remite; el IS Code aplica a ≥ 24 m: aquí LOA 21 m, A4 declara aplicabilidad real | [VERIFICAR] texto; valores numéricos son de memoria, no usar hasta que A2 los fiche |
| IMO HSC Code 2000 (Res. MSC.97(73)) cap. 2 y Anexos 7 (monocasco) / 8 (estabilidad); cap. 2.6 flotabilidad y compartimentado en avería | Solo si la lancha es "high-speed craft" (V ≥ 3,7·∇^0,1667 m/s). Con ∇ ≈ 32 m³ el umbral es ≈ 11,7 m/s (22,7 kn) y la lancha navega a 21 kn: A3/A4 lo verifican y lo registran; lo más probable es que NO sea HSC por definición, pero OM 3/79 puede imponer criterios análogos | F11 tiene solo cap. 4 (escape); resto [VERIFICAR] |
| Compartimentado/avería | La consigna lo pide solo si la normativa lo exige o la cátedra lo solicita. Decidir en C1.1.6 (OM 3/79, Ord. 1/16, 4-17; consulta a la alumna) | Pendiente |

### Sustitución de Maxsurf Stability (NO disponible) – a declarar en el cuadernillo y en la entrega
Todo lo que la consigna asigna a Maxsurf se hace con un programa Python propio (`calculos/agente4/c1_estabilidad/`), verificado de forma independiente por A7 y declarado en la carátula (software, versión de script, método). Tareas afectadas: hidrostáticas por calado y asiento; curvas cruzadas KN(Δ, φ) con libre trimado; GZ a grandes ángulos con libre trimado; ángulos de inundación con aberturas cargadas; criterios de estabilidad (cada uno con valor exigido y obtenido); curva KG crítico / GM mínimo; superficies libres de tanques; apéndices en el modelo. Incluye validar el motor propio contra las hidrostáticas de C0 (tolerancia ±1 %, `casco.py`) y contra una solución analítica (cuña / caja) antes de usarlo. Sin Maxsurf no hay "informe del programa" que copiar: se genera un informe equivalente (tabla del criterio, parámetros, resultado). La corrida final en Maxsurf queda para la alumna con los offsets y condiciones de carga provistos.

### Tareas
Formato: `- [ ] Cx.y.z | Agente N | Entregable | Info necesaria | Depende de`. A3/A4 cierran con debate (CLAUDE.md): cualquier decisión no trivial es "propuesta" hasta ratificación.

#### C1.1 – Fuentes, parámetros y definiciones
- [x] C1.1.1 | Agente 2 | Fichas `fuentes/` de Ord. 1/16 (completa, con 3.6.4, condiciones de carga y criterios por servicio/navegación), 2/16 (con modelo de informe y rangos de escora/pesos de prueba), 5/03, 29/71; texto IS Code 2008 Parte A cap. 2 y HSC Code cap. 2/Anexos 7–8; definición de buque de alta velocidad. Si PNA no es accesible (F14), pedirlas a la alumna | Sitio PNA, F14 | C0 cerrado
- [x] C1.1.2 | Agente 4 | Determinación de la normativa de estabilidad aplicable (servicio "lancha de prácticos", navegación fluvio-marítima Bahía Blanca, eslora 21 m): lista final de criterios (Ord. 1/16 + los de IS/HSC que ésta remita), con propuesta fundamentada y verificación de si la lancha es HSC (V vs 3,7∇^0,1667) | C1.1.1 | C1.1.1
- [x] C1.1.3 | Agente 3 | Parámetros dimensionales de francobordo según Ord. 5/03: L de francobordo, D de francobordo (puntal de trazado a cubierta de francobordo), Cb a 85 % D, cubierta de francobordo (cubierta principal, sin borda), tipo de buque; aplicabilidad real de 5/03 a 21 m | C1.1.1, valores_finales_C0 | C1.1.1
- [x] C1.1.4 | Agente 3 | Cálculo del francobordo mínimo reglamentario (tabla/correcciones de 5/03: Cb, D, sobrelevación, altura mínima de proa, reducción por superestructura) y contraste con 4.3.1.2 de Ord. 4-17 (1 692 mm requerido; 2 091 mm disponible en Ppr en v13) y con el calado de escantillonado; define calado máximo de francobordo y su marca | C1.1.3 | C1.1.3
- [x] C1.1.5 | Agente 3 | Marcas de calado (29/71): posición y tamaño en proa, popa y centro si corresponde; distancia de cada marca a Ppp/Ppr; fórmulas de transposición marcas → perpendiculares y viceversa (incluye efecto del asiento y de la quilla elevada/rocker 0,34 m en el espejo; marca de popa respecto del flanco/hélice); croquis de perfil; posición de la marca de francobordo (disco) | C1.1.4, plano de líneas | C1.1.4
- [x] C1.1.6 | Agentes 3+4 | **Debate conjunto 5**: decisión sobre compartimentado y supervivencia en avería (¿lo exige 1/16, OM 3/79 o HSC?; si sí, hipótesis de avería con mamparos BH1–BH5 y permeabilidades de C0; si no, justificación escrita y consulta a la alumna) y sobre el conjunto de criterios de C1.1.2 | C1.1.2, C1.1.4 | C1.1.2, C1.1.4

#### C1.2 – Modelo, aberturas y condiciones de carga
- [x] C1.2.1 | Agente 3 | Verificación del modelo 3D: apéndices (quillas de alivio/spray rails, hélices, ejes, timones, defensas del cintón), aberturas importantes y estructuras (casilla, timonera) a incluir en los brazos adrizantes (volumen envolvente estanco a la intemperie); nombre, volumen y centro de volumen de cada apéndice (ítem 6b); espesor de forro considerado (aluminio) | `casco.py`, arreglo_general.json | C0 cerrado
- [x] C1.2.2 | Agente 3 | Lista y coordenadas (x, y, z) de aberturas de inundación descendente: puertas de cabina, escotilla de escape del alojamiento 0,70 × 0,70, escotillas de sala de máquinas, ventilaciones (hongos HONGO_COC/HONGO_WC, tomas de aire de motores), portillos/ventanas no estancos, tapas de tanques; clasificación estanca/no estanca, altura de brazola; marcado en el AG | arreglo_general.json, N-xx de revisiones | C1.2.1
- [x] C1.2.3 | Agente 4 | Definición de condiciones de carga (con peso y centro de cada ítem): (1) plena carga salida de puerto, (2) salida con prácticos a bordo, (3) llegada 10 % de consumibles, (4) retorno con práctico, (5) condición ligera / rosca + tripulación, (6) condiciones de la Ord. 1/16 mínimas (según tipo de buque), (7) embarco/desembarco de práctico en costado (momento escorante de personas en el borde), (8) agua embarcada / engelamiento solo si 1/16 lo exige (Bahía Blanca: justificar), (9) izado de pesos (bote/balsa) si hay pescante, (10) superficie libre de tanques (4 315 L combustible alternado, agua, negras) en cada condición, (11) la más desfavorable para la estabilidad | C1.1.2, cierre_v13.txt, tanques_c04_A3.csv | C1.1.2, C1.2.2
- [x] C1.2.4 | Agente 3 | Revisión A3 de las condiciones de carga de A4 (ratificación): LCG y trimado coherentes con arreglo, distribución de personas por zona, calados operacionales sin lastre ni trasvases complejos; flotación de diseño por debajo de marca de francobordo y calado de escantillonado | C1.2.3 | C1.2.3

#### C1.3 – Programa propio, hidrostáticas y criterios (reemplaza Maxsurf Stability)
- [x] C1.3.1 | Agente 4 | Motor de cálculo propio: lee offsets (`casco.py`), hidrostáticas por calado y asiento, libre trimado, curvas cruzadas KN, GZ(φ) a grandes ángulos con aberturas (ángulo de inundación), superficie libre, apéndices; validación contra C0 (±1 %) y casos analíticos; declaración de método y limitaciones | C1.2.1, C1.2.2 | C1.2.1, C1.2.2
- [x] C1.3.2 | Agente 3 | Revisión A3 del motor: verifica volúmenes de apéndices/casilla incluidos, convenciones (Ppp en x = 0, Ppr 19,5, LCB/LCG desde Ppp, escora Ebr+, asiento a popa +) y la geometría de aberturas | C1.3.1 | C1.3.1
- [x] C1.3.3 | Agente 4 | Tablas hidrostáticas (calado 0,5–1,3 m en paso fijo, asiento 0) y curvas hidrostáticas; curvas cruzadas KN para ángulos 0–90° y 5–6 desplazamientos; ángulos de inundación por flotación | C1.3.1, C1.3.2 | C1.3.1, C1.3.2
- [x] C1.3.4 | Agente 4 | Verificación de estabilidad inicial y a grandes ángulos en todas las condiciones de C1.2.3 con libre trimado: criterios de C1.1.2 (valor exigido vs obtenido) con GM corregido por superficie libre, GZ máx. y ángulo, ángulo de inundación, criterio de viento/clima y escora por viraje/pasajeros si la 1/16 lo exige (GMt ≈ 2,5–2,8 m es alto: verificar también rolido/aceleraciones, no solo mínimos; una estabilidad excesiva puede ser un problema de confort) | C1.3.3, C1.1.6 | C1.3.3
- [x] C1.3.5 | Agente 4 | Curva de KG crítico / GM mínimo (por calado, desplazamiento) y margen frente a KG v13 (1,787 m) en cada condición; límites para instrucciones al Capitán | C1.3.4 | C1.3.4
- [x] C1.3.6 | Agente 3 | Revisión A3 de C1.3.4–C1.3.5: ratifica o objeta criterios, ángulo de inundación y consecuencias para el arreglo (alturas de brazola, posición de aberturas, necesidad de lastre); si pide cambios al arreglo, vuelven a C0 (reabrir C0 por regla de A4-95) | C1.3.4, C1.3.5 | C1.3.5
- [x] C1.3.7 | Agentes 3+4 | **Debate conjunto 6**: cierre de estabilidad (todas las condiciones cumplen; medidas correctivas si no; decisión sobre lastre fijo, brazolas o reubicación) | C1.3.4–C1.3.6 | C1.3.6

#### C1.4 – Prueba de inclinación y peso en rosca (Ord. 2/16)
- [x] C1.4.1 | Agente 4 | Condición de carga de la prueba: peso y centro de gravedad de ítems a bordo/faltantes/sobrantes (pesos extraños, personas, tanques vacíos o llenos sin superficie libre) con ajuste a rosca; calados en las marcas en esa condición y asiento/escora admisibles por 2/16 | C1.1.5, C1.2.3, cierre_v13 | C1.1.5, C1.2.3
- [x] C1.4.2 | Agente 4 | Diseño de la prueba: masa y posición de los pesos de prueba (4 grupos/8 movimientos) para escoras requeridas (1–4° según 2/16 [VERIFICAR]), longitud y ubicación de péndulos (≥ 2, ≥ 3 m según norma [VERIFICAR]), elongaciones esperadas de los 8 movimientos con GM de la condición; verificar que la precisión sea suficiente (error de GM, KG) | C1.4.1, C1.3.1 | C1.4.1
- [x] C1.4.3 | Agente 3 | Revisión A3 de C1.4: geometría de pesos de prueba y péndulos sobre el arreglo (accesos, libre de obstáculos), calados en marcas coherentes con C1.1.5, límites de escora/asiento | C1.4.2 | C1.4.2
- [x] C1.4.4 | Agente 4 | Cálculo (sintético) de la prueba: KG y LCG en la condición de prueba y en rosca; comparación con las estimaciones de C0 (27,11 t rosca; márgenes del 15 %); impacto en el cuadernillo (rosca "medida" vs estimada) y declarar que es virtual | C1.4.2, C1.4.3 | C1.4.3
- [x] C1.4.5 | Agente 5 | Informe de la prueba (virtual) con el modelo de la Ord. 2/16 (formato, tablas de movimientos, péndulos, calados, densidad, curvas de inclinación) | C1.4.4 | C1.4.4

#### C1.5 – Cuadernillo (entregables, A5)
Entregables en `entregables/C1/`: cuadernillo .docx (orden a–m de la consigna) + fuente .md + planos DXF/PDF + código y datos del programa propio + LEEME para repetir en Maxsurf.
- [x] C1.5.1 | Agente 5 | Carátula, hoja de cambios y hoja de características (ítem 6a, 6b: astillero, año, servicio, navegación, apéndices, espesor, nomenclatura, referencias Ppp/LB/LC, convención de signos, software = Python propio con versión) | C1.2.1 | C1.2.1
- [x] C1.5.2 | Agente 5 | Arreglo General a escala del cuadernillo (c) y esquema de tanques planta/perfil con tabla Nº, tipo, volumen (d) (de C0, actualizar a v13 y marcar aberturas de inundación) | C1.2.2, `entregables/C0/` | C1.2.2
- [x] C1.5.3 | Agente 5 | Hoja de francobordo y marcas (e): cotas, posición de marcas de francobordo y de calado, croquis de perfil y fórmulas | C1.1.4, C1.1.5 | C1.1.5
- [x] C1.5.4 | Agente 4 | Texto técnico para (f) instrucciones al Capitán para evitar zozobra, (g) ángulos de inundación por flotación con la abertura que los determina, (h) criterios de estabilidad e instrucciones de cálculo (con KG límite) | C1.3.5, C1.3.7 | C1.3.7
- [x] C1.5.5 | Agente 5 | Hojas por condición de carga (i): pesos y centros, hidrostáticos (calados, GM, XB), cada criterio con parámetros y valor exigido/obtenido, curva GZ | C1.2.3, C1.3.4 | C1.3.7
- [x] C1.5.6 | Agente 5 | Curva de KG límite (j), curvas/tablas hidrostáticas (k), curvas cruzadas (l), informe de inclinación (m) | C1.3.3, C1.3.5, C1.4.5 | C1.3.7, C1.4.5
- [x] C1.5.7 | Agente 5 | Ensamble del cuadernillo .docx (a–m, en orden) + paquete: declaración explícita "Maxsurf Stability no disponible; cálculos con programa Python propio verificado por A7" | C1.5.1–C1.5.6 | C1.5.6

#### C1.6 – Revisión y verificación
- [x] C1.6.1 | Agente 6 | Revisión contra la consigna (6 resultados esperados y a–m), Ord. 1/16 (incl. 3.6.4), 2/16, 5/03, 29/71 y las normas de C1.1.2; coherencia con C0 v13; observaciones en `equipo/revisiones_agente5.md` | C1.5.7 | C1.5.7
- [x] C1.V1 | Agente 7 | Recálculo independiente (sin importar módulos de A3/A4): hidrostáticas (±1 %), KN y GZ (±1 % / ±0,01 m), criterios, KG crítico, francobordo, marcas, prueba de inclinación; validación del motor propio con caso analítico; cifras del cuadernillo contra C0 v13 | C1.3.4, C1.4.4 | C1.3.7, C1.4.4
- [x] C1.V2 | Agente 7 | Re-verificación final de las cifras del cuadernillo .docx tras correcciones de A6 | C1.5.7, C1.6.1 | C1.6.1
- [x] C1.6.2 | Agente 1 | Cierre de C1: actualizar estados, trasladar abiertos a C2–C5 (inmersión de hélice, Ord. 5/03, etc.) | C1.V2 | C1.V2

### Dependencias críticas de C1
1. C1.1.1 (normas PNA 1/16, 2/16, 5/03, 29/71 no están en el repo): sin ellas no hay criterios, condiciones mínimas ni francobordo; bloquea todo. Si PNA no es accesible, la alumna debe aportarlas (CLAUDE.md: supervisión humana solo en casos límite, y este lo es).
2. C1.2.2 (aberturas) → C1.3.1 (motor) → C1.3.3–C1.3.5: el ángulo de inundación y KG crítico dependen de las aberturas.
3. C1.1.6 (compartimentado sí/no): puede agregar un bloque de avería con BH1–BH5.
4. C1.3.7 → C1.5.4–C1.5.6 → C1.5.7 → C1.6.1 → C1.V2.
5. Cualquier cambio de arreglo, pesos o formas derivado de C1 reabre C0 (v13 es la única tabla vigente).

## C2 – Diseño de Propulsión (CERRADO 2026-12-07; `contexto/texto/C2_Diseno_Propulsion.txt`) – desglose Agente 1, 2026-12-06
**Entrada canónica: C0 v13 y C1 CERRADOS** (`valores_finales_C0.md`, A4-95, `cierre_v13.txt`; C1 en `entregables/C1/`). Δ 32,91 t (plena), T 0,952 m, LCG 8,193 m, Lw 19,50 m, 2 × 551 kW [NV], hélice 5 palas Ø 0,90 m ≈ 850 rpm, ε 7,8°, ψ ≈ 13,8° [EST], cobertura 0,42 D, hub z 0,152 m, sin túnel (A4-32, A3-48). Si C2 cambia arreglo, pesos o potencia, se reabre C0/C1 (regla A4-95).
**Reglas de C2**: (1) entregables SOLO en `entregables/C2/` (`informe/`, `planos/`, `modelo/`, `scripts/`, `LEEME.md`; nada mezclado con C0/C1); (2) regla de regresiones R² ≥ 0,8 (informar R², n, rango; ~30 % de error = solo "referencia / orden de magnitud"); (3) informe en Word (.docx + fuente .md): páginas numeradas, párrafos numerados, fórmulas numeradas con unidades, cuadro de simbología al inicio, toda fuente adjunta (fichas de motor/reductor, métodos); SI; (4) cálculos en `calculos/agente4/c2_*` y `calculos/agente3/c2_*`; (5) debate A3–A4 (CLAUDE.md): decisión no trivial = propuesta hasta ratificar.
**Faltantes a pedir a la alumna** (caso límite): (a) el "apunte de la cátedra" de performance de hélice 0–Vmax (consigna R8): NO está en el repo (solo se lo menciona en `C2_Diseno_Propulsion.txt`; `contexto/material_ana/` no lo tiene) → sin él se propone método estándar (curvas de empuje/par de la hélice K_T,K_Q(J) con la serie, intersección con curva de resistencia y con la característica del motor, incluidos bollard y marcha atrás/ciaboga) y se marca [NV-cátedra]; (b) página de Gerr Tabla 7-1 (hay captura parcial en `fuentes/gerr/`, F19); (c) si dispone de datos de cátedra de curvas Wageningen B/Gawn (polinomios de Oosterveld o gráficos).

### Puntos abiertos de C0 que C2 toca
| Punto | Valor C0 v13 | Qué cierra C2 |
|---|---|---|
| MCR [NV] 551 kW/motor (instalada 1 102 kW vs requerida 965 kW con ηo 0,58; +14,2 %) | rating no verificado | C2.6.x: ficha real (Volvo D16MH / Scania DI13 / CAT) con rating continuo/intermitente y curva; si baja, reabre C0 (pesos, 4.11) |
| η_o 0,58 (objetivo 0,62 en C2; banda 0,55–0,65) | A4-07 | C2.4.x: η_o real de la serie; ψ → η_o (Gutsche/Boswell); η_H y η_R por 2 métodos |
| Cobertura 0,42 D (0,38 m; deseable ≥ 0,5 D; ψ 13,8°) | A3-48/A4-32 | C2.3.x: claras y cavitación; sin Gerr Tabla 7-1 → aviso, no atribuir valores |
| Reductor angular: descenso 0,38 m [EST], clase ZF 665 | A3-88 | C2.6.x: reducción, descenso y límites de par/rpm de la ficha real; si cambia, A3 reverifica ε y huelgos |
| rpm ≈ 850 y Ø 0,90 m | A4-30 | C2.4.x: óptimos con serie (B/Gawn) y verificación contra rpm del motor |
| Savitsky fuera de validez (Lk > Lw), ±20–30 % | A4-34 | C2.1.x: resistencia por ≥ 2 métodos; Savitsky solo acotado |
| Calado 0,98 m vs regresión; asiento dinámico | R-07 | C2.1.x/C2.3.x |

### Tareas
#### C2.0 – Fuentes y datos
- [x] C2.0.1 | Agente 2 | Fichas `fuentes/` de: Wageningen B-series (Oosterveld–van Oossanen polinomios, coef. K_T/K_Q, rango Z, Ae/A0, P/D, Re) y Gawn (Ae/A0 0,5–1,1, P/D 0,4–2,0); criterio de cavitación Burrill (τ_c vs σ), Keller y Auf'm Keller, Gawn; Holtrop–Mennen y Savitsky/Compton/Radojčić (HSC) como alternativos; estela y deducción: Taylor, Harvald, Holtrop, Hecker, Schoenherr-Kuiper/regresiones planeo, Savitsky-Brown; η_R; ψ y ηo (Gutsche/Boswell); diagramas Bp-δ. Informar R², n y rango de cada regresión | Biblioteca, `contexto/texto/` (Fung, NTUA, Grubisic) | –
- [x] C2.0.2 | Agente 2 | Fichas de fabricante (PDF y datos): motor candidato (Volvo Penta D16MH, Scania DI13, CAT C18/C32, MAN, MTU): potencia por rating (continuo/intermitente/pesado), rpm nominal, curvas de par/potencia/consumo vs rpm, peso, dimensiones, límites (rpm mín. a plena carga, par máx.), certificación; reductor (ZF 665 y angulares/down-angle, Twin Disc, Reintjes, ZF 2000): relación disponible, límite de par/potencia por rpm (kW/rpm), descenso, peso, empuje axial, dimensiones, rotación | Potencia y rpm de C2.5 (iterativo) | C2.0.1 (parcial)
- [x] C2.0.3 | Agente 2 | Gerr Tabla 7-1 e inmersión/huelgos (F16/F19) y documentos de claras de hélice (Gerr, ABS/BV/DNV: huelgo hélice–casco ≥ 0,15–0,25 D, Ayuda de Norma 4-17 si aplica); si inaccesible, pedir a la alumna | F16, F19 | –
- [x] C2.0.4 | Agente 2 | Condiciones de prueba y régimen de potencia exigidos: Ord. 4-17 art. 4.11 (90 % de la potencia máxima continua), OM 3/79 (si impone prueba), condiciones de mar (Beaufort/Hs, Agregado 2), profundidad restringida (puerto/canal: Bahía Blanca), corriente (c. de marea), remolque/rescate | Ord. 4-17, OM 3/79, F42, derrotero | –
- [x] C2.0.5 | Agente 1 | Solicitar a la alumna el apunte de cátedra de performance 0–Vmax (R8) y Gerr (ver Faltantes); registrar en `fuentes/INDICE.md` vía A2 | – | –

#### C2.1 – Resistencia al avance (R1, ≥ 2 métodos)
- [x] C2.1.1 | Agente 4 | Condiciones de cálculo: carga (plena, salida, llegada, prueba = ligera + mínima), mar calmo vs +15 % (margen de mar), limpieza de casco/rugosidad (ΔCf, ks), apéndices (ejes en V, arbotantes, timones, quillas de alivio: Rapp), aire (estructura), profundidad restringida (h/T) y corriente; régimen de potencia (prueba 100 %/90 %); asiento dinámico | C0 v13, C1, C2.0.4 | C0, C1, C2.0.4
- [x] C2.1.2 | Agente 4 | Método 1: Savitsky (planeo/preplaneo) acotado + Compton/Mercier-Savitsky (preplaneo) con curvas R(V), 0–Vmax (0,5–26 kn); verificación de validez (Lk>Lw) | `calculos/agente4/savitsky_real.py`, `resist2.py`, F22, F26, C2.1.1 | C2.1.1
- [x] C2.1.3 | Agente 3 | Método 2: NTUA/serie (F06, F07: doble pantoque, regresión) e interpolación a Fn_∇ y L/B de la lancha; método 3 de contraste (Holtrop o Fung/NPL: F20, F23) | `calculos/agente3/c0_ntua_*.py`, F06, F07, F20, F23 | C2.1.1
- [x] C2.1.4 | Agentes 3+4 | **Debate C2-1**: comparación de R(V) por los 2–3 métodos, selección de la curva de diseño, banda de incertidumbre, margen de resistencia (aparece en margen de potencia); consistencia con C0 (PE 21 kn) | C2.1.2, C2.1.3 | C2.1.2, C2.1.3
- [x] C2.1.5 | Agente 4 | R_T(V) final (servicio y prueba): casco, apéndices, aire, mar, profundidad restringida/corriente/remolque (si aplica) con fórmulas y unidades | C2.1.4 | C2.1.4

#### C2.2 – Coeficientes propulsivos (R2, ≥ 2 métodos)
- [x] C2.2.1 | Agente 4 | Estela w_T(V) por ≥ 2 métodos aplicables a 2 hélices con ejes en V (Harvald/Holtrop/Taylor y regresiones para planeo/semi-planeo; efecto del ángulo ε/ψ 13,8° y del flujo) | F de C2.0.1, C0 (formas, ψ) | C2.0.1
- [x] C2.2.2 | Agente 3 | Deducción de empuje t(V) por ≥ 2 métodos (Holtrop, Harvald, relaciones t–w con timón/arbotante) | C2.0.1, geometría de popa | C2.0.1
- [x] C2.2.3 | Agente 4 | η_R (rotativa relativa) y η_M (mecánica: reductor + línea de ejes) por ≥ 2 métodos; η_H = (1−t)/(1−w); η_D | C2.2.1, C2.2.2, C2.0.2 | C2.2.1, C2.2.2
- [x] C2.2.4 | Agentes 3+4 | **Debate C2-2**: contraste de w, t, η_R (y ηo de C0 = 0,58), elección o rango de diseño dependiente de V | C2.2.1–C2.2.3 | C2.2.1–C2.2.3

#### C2.3 – Diámetro máximo y claras (R3)
- [x] C2.3.1 | Agente 3 | Diámetro máximo alojable: calado en lastre/ligera con asiento, hub z, ε (7,8°), ψ, descenso del reductor, doble casco no, **túnel descartado** (A4-32, A3-48; T20 solo reservado); claras casco/timón/quilla/otra hélice (Gerr, F16, F19); cobertura de 0,42 D y alternativas (D, subida del eje) | `casco.py`, C0 (arreglo, huelgos), C2.0.3 | C2.0.3
- [x] C2.3.2 | Agente 4 | Verificación de inmersión y ventilación (ψ, ε, trimado dinámico, mar, pitching): cobertura mínima (0,5 D deseable) con aviso; huelgo hélice–casco 0,20 D; huelgo de punta a punta | C2.3.1 | C2.3.1
- [x] C2.3.3 | Agente 5 | Esquema dimensional (DXF/PDF) del alojamiento de la hélice: Ø, huelgos, calados, ejes, ε/ψ, timón | C2.3.1, C2.3.2 | C2.3.2
- [x] C2.3.4 | Agentes 3+4 | **Debate C2-3**: Ø máx. adoptado (Ø 0,90 m vs otros), claras, necesidad de T20 | C2.3.1–C2.3.2 | C2.3.1, C2.3.2

#### C2.4 – Cavitación y hélice óptima (R4)
- [x] C2.4.1 | Agente 4 | Relación de áreas expandida necesaria (Ae/A0) por ≥ 2 criterios: Burrill (τ_c con σ_0,7R y empuje), Keller/Auf'm Keller y Gawn; cavitación en la altura de inmersión real; ventilación | R_T, w, t, D (C2.3), C2.0.1 | C2.1.5, C2.2.4, C2.3.4
- [x] C2.4.2 | Agente 4 | Hélice óptima con serie Wageningen B (Bp–δ, Oosterveld) y Gawn: Z (4–5), Ae/A0, P/D, D, N óptimos para 21 kn y condición de prueba (≈ 90 % MCR); η_o, K_T, K_Q, J; iteración con la potencia y las rpm del motor | C2.4.1, C2.2.4 | C2.4.1
- [x] C2.4.3 | Agente 3 | Revisión A3: Ø, paso y rpm vs geometría/huelgos; tamaño de cubo, espesor de pala y escora (rake/skew); consecuencias en el arreglo | C2.4.2 | C2.4.2
- [x] C2.4.4 | Agentes 3+4 | **Debate C2-4**: hélice (Z, Ae/A0, P/D, D, rpm), margen de cavitación, η_o (≥ 0,58 de C0; objetivo 0,62), consistencia con la reducción disponible | C2.4.2, C2.4.3 | C2.4.2, C2.4.3

#### C2.5 – Potencia propulsiva y márgenes (R5)
- [x] C2.5.1 | Agente 4 | P_E, P_D, P_B por condición (prueba, servicio, cargas de C1), con márgenes explícitos (mar, casco sucio, tolerancia del motor, reserva MCR, 90 % MCR de Ord. 4.11) y con la regresión (R² ≥ 0,8); potencia total y por línea | C2.1.5, C2.2.4, C2.4.4 | C2.4.4
- [x] C2.5.2 | Agente 3 | Revisión A3: pesos/centros de motores y reductores finales (impacto en rosca y LCG de C0 v13), tanques de combustible vs consumo (300 MN) | C2.5.1, ficha motor | C2.5.1
- [x] C2.5.3 | Agentes 3+4 | **Debate C2-5**: potencia a instalar vs 551 kW [NV]; si cambia, reabrir C0 (A4-95) | C2.5.1, C2.5.2 | C2.5.1, C2.5.2

#### C2.6 – Motor y reductor reales (R6)
- [x] C2.6.1 | Agente 4 | Selección de motor (modelo y rating comercial real) y reductor (relación, rotación, descenso, límite de par/kW por rpm) con fichas; verificación de potencia, rpm, par y peso/espacio en sala de máquinas | C2.0.2, C2.5.3 | C2.5.3, C2.0.2
- [x] C2.6.2 | Agente 3 | Revisión A3 de dimensiones/descenso/lado de servicio del conjunto en el arreglo (huelgos 0,13/0,14 m, mantenimiento E3) | C2.6.1 | C2.6.1
- [x] C2.6.3 | Agentes 3+4 | **Debate C2-6**: motor y reductor definitivos | C2.6.1, C2.6.2 | C2.6.1, C2.6.2
- [x] C2.6.4 | Agente 5 | Anexo: fichas de fabricante (motor, reductor), curvas y límites, copia en `entregables/C2/informe/anexos/` | C2.6.3 | C2.6.3

#### C2.7 – Régimen motor–hélice (R7)
- [x] C2.7.1 | Agente 4 | Envolvente del motor (límites de par/rpm, curva de hélice K_Q·N², línea de carga ligera/pesada), punto de operación en prueba (90 % MCR) y servicio (21 kn); margen de rpm y de par; verificación del régimen recomendado | C2.4.4, C2.6.3 | C2.6.3
- [x] C2.7.2 | Agente 3 | Revisión A3 de gráficos del régimen motor–hélice (consistencia con rpm y huelgos) | C2.7.1 | C2.7.1
- [x] C2.7.3 | Agente 5 | Gráficos: potencia vs rpm (envolvente + curvas de hélice), par vs rpm, velocidad vs potencia; velocidad máxima de prueba | C2.7.1 | C2.7.2
- [x] C2.7.4 | Agentes 3+4 | **Debate C2-7**: la hélice opera dentro del régimen recomendado del motor (prueba y servicio) | C2.7.1–C2.7.3 | C2.7.1–C2.7.3

#### C2.8 – Performance de 0 a Vmax (R8)
- [x] C2.8.1 | Agente 4 | Curvas de empuje, par, potencia y rpm de la hélice vs velocidad (0 → Vmax en marcha libre), incluyendo bollard pull; intersección con R(V) y límites del motor; con el apunte de la cátedra (si la alumna lo aporta; si no, método estándar K_T/K_Q(J) marcado [NV-cátedra]) | C2.7.4, C2.0.5 | C2.7.4
- [x] C2.8.2 | Agente 3 | Revisión A3 de resultados vs aceleración y tiempos (0–21 kn) coherentes con C0 | C2.8.1 | C2.8.1
- [x] C2.8.3 | Agente 5 | Gráficos de performance 0–Vmax en el informe (con tablas y fórmulas) | C2.8.1 | C2.8.2

#### C2.9 – Informe y entrega (A5), revisión (A6), verificación (A7)
- [x] C2.9.1 | Agente 5 | Estructura de `entregables/C2/` (informe, planos, modelo, scripts, LEEME.md) con plantilla `entregables/plantilla_informe.py`; cuadro de simbología, fórmulas numeradas, párrafos numerados, páginas numeradas, fuentes adjuntas; solo `.docx` (no Excel) | C2.0.1 | C2.0.1
- [x] C2.9.2 | Agente 5 | Redacción de las secciones 1–8 en el orden de la consigna (R1…R8) y Anexos (fichas de fabricante, métodos, tablas) | C2.1.5, C2.2.4, C2.3.3, C2.4.4, C2.5.3, C2.6.4, C2.7.3, C2.8.3 | C2.8.3
- [x] C2.9.3 | Agente 5 | Ensamble y paquete C2 (.docx + .md + planos DXF/PDF + scripts + LEEME) | C2.9.2 | C2.9.2
- [x] C2.9.4 | Agente 6 | Revisión contra consigna C2 (R1–R8, formato Word), regla R² ≥ 0,8, fuentes citadas, unidades y símbolos; observaciones en `equipo/revisiones_agente5.md` | C2.9.3 | C2.9.3
- [x] C2.V2 | Agente 7 | Verificación independiente (sin importar módulos de A3/A4): R(V) ±5 %, w/t, Bp–δ, cavitación, punto de operación, régimen del motor, performance, con tolerancias C0 (potencia ±5 %); cifras del informe | C2.4.4, C2.7.4, C2.8.1 | C2.7.4
- [x] C2.9.5 | Agente 1 | Cierre de C2: actualizar estados y trasladar abiertos a C3–C5; verificar si C0 se reabrió | C2.9.4, C2.V2 | C2.9.4, C2.V2

### Dependencias críticas de C2
1. C2.0.2 (fichas reales) y C2.0.5 (apunte de cátedra) bloquean R6 y R8.
2. C2.1.4 → C2.2.4 → C2.4.4 (Bp–δ itera con w, t y D) → C2.5.3 (potencia) → C2.6.3 (motor) → C2.7.4 → C2.8.1.
3. C2.6.1 puede cambiar el rating 551 kW [NV], el descenso 0,38 m y el peso de motores: reabre C0 por regla A4-95.

## C3 – Diseño de la Estructura (CERRADO v14.2, 2026-12-09; `contexto/texto/C3_Diseno_Estructura.txt`) – desglose Agente 1, 2026-12-07
**Entrada**: C0 v13 y C1 CERRADOS, C2 CERRADO (D16 MH 551 kW + ZF 2050 A i 2,467; hélice B5 Ø 0,90 m; eje 105 mm). **Decisión de Ana: NO se rehacen C0/C1 con el motor real**; C3 trabaja con los valores reales y DOCUMENTA la diferencia respecto de C0 v13: D16 MH +1,0–1,2 t (grupo propulsor 3,95–4,20 t vs 2,958 t), izado >= 2,5 t por línea, autonomía 375 MN (servicio) / 312 MN (severo) vs 300 pedidas [orden de magnitud, C2]. Toda tarea que use un peso/centro de C0 rotula "C0 v13" o "real C2".
**Reglas de C3**: (1) entregables SOLO en `entregables/C3/` (`informe/`, `planos/`, `cuaderno_uniones/`, `modelo/`, `scripts/`, `norma_adjunta/`, `proveedores/`, `LEEME.md`; nada mezclado con C0–C2); (2) regla R² >= 0,8 (regresión citada informa R², n, rango; ~30 % de error = "referencia / orden de magnitud", nunca valor adoptado; el escantillonado sale de la fórmula de la regla, no de regresiones); (3) informe en Word (.docx + fuente .md): fórmulas numeradas con unidades y VALORES de las variables sustituidos; en CADA cálculo, referencia explícita al artículo/fórmula de la regla; cuadro de simbología, párrafos y páginas numerados; en cada miembro, indicar cuál fija la luz de carga; (4) cálculos en `calculos/agente3/c3_*` y `calculos/agente4/c3_*`; (5) debate A3–A4 (CLAUDE.md): decisión no trivial = propuesta hasta ratificar; todo cambio de pesos/centros pasa por A4, de arreglo/formas por A3; A7 verifica después.
**Consigna -> tareas**: R1 regla = C3.1; R2 calado de escantillonado = C3.2; R3 material = C3.3; R4 proveedor = C3.4; R5 soldadura = C3.5; R6 verificación (6.1–6.5, >= 2 secciones + >= 1 mamparo) = C3.6–C3.9; R7 informe/esquemas = C3.10 y C3.12; R8 planos pdf = C3.11; R9 cuaderno de uniones = C3.13.

### Puntos abiertos de C0–C2 que C3 toca
| Punto | Valor previo | Qué cierra C3 |
|---|---|---|
| Peso de casco 12,5 t, banda 10,9–14,3 t (A3, "[NV] ISO 12215-5") | adoptado como [EST], sin regla | C3.9.1: peso estructural real del escantillonado; si sale fuera de banda, informar a A4 (rosca, KG, C1 se documenta, no se rehace) |
| Eje 105 mm (clase) / intermedio 85 mm | C2 (propuesta v14 no aplicada a C0) | C3.8.2: bocina, arbotante, pasacascos y refuerzos; el diámetro del eje lo da la regla de eje (clase) o C2; A4 confirma con la regla elegida |
| Peso real del motor (D16 MH 1,62–1,75 t + ZF; +1,0–1,2 t vs C0) | C2 | C3.8.1: cargas y apoyos de motor/reductor; C3.9.1 peso de bancadas |
| Izado >= 2,5 t por línea, huella 2,90 m, carter semiancho 0,535 m (A3-164) | C2 | C3.8.1: puntos de izado/retiro de motor (escotilla, vigas desmontables) |
| Apoyos de motor / arbotante / soporte del eje | no diseñados | C3.8.1–C3.8.2 (A4 con A3) |
| Altura neta de alojamiento 2,001 m (margen 21 mm) y vigas de 0,09 m | C0 A3-51, N11 | C3.6.4: altura de vigas de cubierta/refuerzos vs 1,98 m (4.6.2); si no entra, A3 ajusta arreglo |
| Brazolas vs tapas enrasadas; pasamanos; peldaños | C0 R-12 | C3.7.4 |
| Presión sobre frente de cabina 25 kPa [EST] y vidrio 12+12 | A3 | C3.7.3: presión de la regla; reemplaza el [EST] |
| Aberturas de inundación y mamparos estancos de C1 | C1 | C3.9.2 (mamparo estanco) coherente con compartimentado de C1 |
| Autonomía 375/312 MN vs 300 | C2 | Solo documentar en informe C3 (cap. de diferencias con C0); no es de estructura |
| Tanques integrales de aluminio (4 315 L, A3-77) | C0 | C3.9.2: mamparos/tanques como mamparo estanco o de tanque (regla) |
| Cavidad de hélice y refuerzos de popa (huelgo, cobertura 0,23–0,43 D) | C2 | C3.8.2 |

### Tareas
#### C3.1 – Regla de construcción (R1; incluye adjuntar la norma)
- [ ] C3.1.1 | Agente 2 | Ficha de normativa PNA aplicable: ¿exige sociedad de clasificación o regla para lanchas de práctico de 21 m (Ord. 4-17, OM 3/79 alta velocidad, Ord. de construcción/certificación)? Registrar si NO exige (entonces la regla es elección de proyecto) y qué reglas acepta [VERIFICAR; F14/F37/F42 no lo resuelven] | F14, F37, F42, `contexto/normativa/` | –
- [ ] C3.1.2 | Agente 2 | Fichas de reglas candidatas (alcance, límites de eslora/velocidad/material, Al): ISO 12215-5/6/7 (+8 timones; 12215-7 es multicasco: solo descartar), ABS "Rules for Building and Classing High-Speed Craft" (y HSNC), DNV HSLC (Rules for Classification of HSLC), LR SSC, BV, RINA; **accesibilidad del archivo**: ABS, DNV, LR, BV, RINA publican las reglas en sus sitios (descarga gratuita a verificar por A2, versión y fecha); **ISO 12215 es de pago (no accesible): pedir PDF a la alumna** (caso límite, avisar de inmediato; ISO 12215-5 también se cita como [NV] en C0). Registrar en la ficha: accesible / a pedir | C3.1.1 | C3.1.1
- [ ] C3.1.3 | Agente 2 | Descargar y guardar la norma elegida en `entregables/C3/norma_adjunta/` (entrega 7: "adjuntar archivo digital"); registrar licencia/uso; si no es descargable, quedar a la espera de la alumna y avisar | C3.1.4 | C3.1.4
- [ ] C3.1.4 | Agente 3 + Agente 4 (DEBATE C3-1) | Elección de la regla: criterios (tipo de buque = lancha de práctico semiplaneadora de aluminio, 21 m, 21 kn servicio, navegación Río de la Plata / marítima con Hs 4 m, categoría de diseño ISO A/B o equivalente, carga de impacto/slamming, disponibilidad del texto, cobertura completa: planchaje + refuerzos + mamparos + cubierta + superestructura + uniones soldadas/simbología) y matriz multicriterio; propuesta A3, revisión A4. La regla debe cubrir también simbología de soldadura (R9) | C3.1.1, C3.1.2 | C3.1.2
- [ ] C3.1.5 | Agente 4 | Parámetros de entrada de la regla desde C0 v13/C1/C2: L, Lw, B, Bc, D, T_LL, desplazamiento a plena carga (con y sin ajuste por motor real), V = 21 kn, ángulo de astilla muerta (deadrise) y centros; tabla "entrada" con fuente | C3.1.4, C3.2.1 | C3.1.4
- [ ] C3.1.6 | Agente 3 | Área de planchaje y paneles/luces según la regla: geometría de la forma (offsets C0) por zona (fondo, pantoque, costado, cubierta, superestructura) y definición de zonas de presión | C3.1.4 | C3.1.4

#### C3.2 – Calado de escantillonado y francobordo (R2)
- [ ] C3.2.1 | Agente 3 | Calado de escantillonado: T_LL 1,10 m (C1) vs calado de diseño y francobordo (Ord. 5/03, F32/F40); el que pida la regla (desplazamiento a plena carga / máximo de carga); justificar; ver banda de peso real C2 (+1,0–1,2 t = +1,3…1,6 cm) | C1 cerrado, F32, F40, C3.1.4 | C3.1.4
- [ ] C3.2.2 | Agente 4 | Revisión (debate C3-2): coherencia con C1/C2; efecto del peso real del motor sobre el calado y el francobordo (documentar, no rehacer C1) | C3.2.1 | C3.2.1

#### C3.3 – Material (R3)
- [ ] C3.3.1 | Agente 2 | Fichas de aleaciones: Al 5083-H116/H321, 5086-H116/H32, 5383, 6082-T6 (y 5754 interior): propiedades mecánicas (Rp0,2, Rm, E, densidad), en ZAT (zona afectada) y soldado (factor de reducción de la regla), grados de la sociedad (ABS/DNV/LR/ISO 12215-3), resistencia a la corrosión, soldabilidad; normas EN 485/573/755, ASTM B928 | C3.1.4 | C3.1.4 (parcial)
- [ ] C3.3.2 | Agente 3 | Selección de grados por elemento: chapas de casco/cubierta, perfiles, tanques, bancadas; criterios (soldabilidad, ZAT, corrosión marina, disponibilidad local, costo), grado mínimo exigido por la regla (6.1) | C3.3.1, C3.1.4 | C3.3.1
- [ ] C3.3.3 | Agente 4 | Revisión de la selección (C3-3): tensiones admisibles de la regla en soldadura (ZAT) y su impacto en escantillones; temperatura (sala de máquinas) | C3.3.2 | C3.3.2

#### C3.4 – Proveedor y catálogos (R4)
- [ ] C3.4.1 | Agente 2 | Proveedores/distribuidores de chapas y perfiles de aluminio naval con acceso desde Argentina (p. ej. Aluar, Metalúrgica Cristal, importadores; Alumix; Constellium/Hydro para 5083-H116 y 6082 en Europa) y el catálogo PDF con dimensiones estándar de chapa (largo × ancho × espesor) y perfiles (planos, ángulos, T, bulbos, tubos); certificados de colada; plazo; [VERIFICAR existencia]. Adjuntar en `entregables/C3/proveedores/` | C3.3.2 | C3.3.2
- [ ] C3.4.2 | Agente 3 | Selección del proveedor y tabla de espesores/perfiles comerciales disponibles; redondeo de los escantillones al comercial (no inventar espesores) | C3.4.1, C3.6.x | C3.4.1
- [ ] C3.4.3 | Agente 4 | Revisión (C3-4): peso por m² y por m de perfil comercial; margen entre calculado y adoptado | C3.4.2 | C3.4.2

#### C3.5 – Soldadura (R5)
- [ ] C3.5.1 | Agente 2 | Fichas de procesos y consumibles: MIG (GMAW 131) y TIG (GTAW 141), argón/helio; alambres ER5183, ER5356, ER5556 (AWS A5.10), 4043/4047 para 6082; características (Rm, ductilidad, color, sensibilidad a Mg y temperatura > 65 °C), calificación (ISO 15614-2, ISO 9606-2, EN ISO 15085 (F13)), distorsión; recomendaciones del fabricante del metal | C3.3.1 | C3.3.1
- [ ] C3.5.2 | Agente 3 | Selección de método y consumible por unión (chapa-chapa, cuaderna-chapa, perfil-perfil, bancada), con criterios; propuesta A3 | C3.5.1, C3.3.2 | C3.5.1
- [ ] C3.5.3 | Agente 4 | Revisión (C3-5): resistencia de la unión vs regla (factor de ZAT, garganta) y compatibilidad con 5083/6082; límite de temperatura en sala de máquinas | C3.5.2 | C3.5.2

#### C3.6 – Arreglo estructural y verificación de miembros (R6.1–6.4, R7.1)
- [ ] C3.6.1 | Agente 3 | Sistema estructural (longitudinal / transversal / mixto), separación de cuadernas y longitudinales, vagras, varengas, bulárcamas, baos, puntales, mamparos y su numeración de cuadernas; esquema del plan de fondo y de cubierta con cuadernas numeradas y distancias transversales (R7.1); propuesta (C3-6) | C3.1.5, C3.1.6, C3.3.2 | C3.1.5
- [ ] C3.6.2 | Agente 4 | Revisión (C3-6) del arreglo: coherencia con tanques integrales, sala de máquinas, línea de ejes, mamparos estancos, puertas; regla de continuidad (6.3) | C3.6.1 | C3.6.1
- [ ] C3.6.3 | Agente 3 | Cargas de diseño de la regla (presiones de fondo/impacto, costado, cubierta, mamparos, superestructura): fórmulas con sustitución de valores; factores (kDC, kAR, kL, nCG/aceleración de diseño con V = 21 kn) | C3.6.1 | C3.6.1
- [ ] C3.6.4 | Agente 3 | Escantillonado de planchaje (fondo, costado, cubierta, superestructura): espesor mínimo y por presión (panel menor lado, relación a/b, curvatura); espesor adoptado comercial; **altura de vigas vs 1,98 m (A3-51)** | C3.6.3, C3.4.2 | C3.6.3
- [ ] C3.6.5 | Agente 3 | Refuerzos secundarios (longitudinales/cuadernas): módulo resistente, área de corte, ancho de ala colaborante, luz de carga (indicar qué miembro fija la luz: bulárcama, mamparo, vagra) | C3.6.4 | C3.6.4
- [ ] C3.6.6 | Agente 4 | Miembros principales de apoyo (vagras, bulárcamas, baos fuertes, puntales): módulo, corte, luz y miembro que la fija; verificación de resistencia | C3.6.5 | C3.6.5
- [ ] C3.6.7 | Agente 4 | Revisión cruzada (C3-7): A4 recalcula una muestra independiente de planchaje y refuerzos de A3; A3 la de principales de A4; actas en "Debate con Agente N" | C3.6.4–C3.6.6 | C3.6.6
- [ ] C3.6.8 | Agente 3 | Estabilidad local y proporciones (6.4): esbeltez de almas y alas, relaciones h/t, b/t, pandeo de planchas y de refuerzos, rigidizadores de tripping | C3.6.5, C3.6.6 | C3.6.6
- [ ] C3.6.9 | Agente 4 | Continuidad de la estructura interna (6.3): alineación de longitudinales/vagras/bulárcamas entre cuadernas, transiciones de escantillón, terminaciones, lazos y topes; esquema | C3.6.2, C3.6.6 | C3.6.2
- [ ] C3.6.10 | Agente 4 | Margen de corrosión (6.5): ¿lo discrimina la regla? Aluminio: a menudo sin margen (la regla puede indicar espesor mínimo); registrar "no se discrimina" con cita o el valor; protección catódica/ánodos y galvánica Al–acero (bocina, arbotante) | C3.1.4 | C3.1.4

#### C3.7 – Secciones típicas (R6, R8; >= 2 secciones)
- [ ] C3.7.1 | Agente 3 | Selección de >= 2 secciones típicas representativas: (S1) sala de máquinas (cuaderna de bancada / mamparo), (S2) proa/fondo con impacto (región de slamming, cuaderna a ~0,2–0,3 L), y (S3 opcional) cubierta de embarco/cabina; justificar la elección; indicar cuadernas y sentido de vista (proa/popa) | C3.6.1 | C3.6.1
- [ ] C3.7.2 | Agente 3 | Cálculo completo de S2 (fondo/proa con impacto, presión de slamming) con tabla de miembros, luces y miembro que fija la luz | C3.6.3–C3.6.8, C3.7.1 | C3.7.1
- [ ] C3.7.3 | Agente 3 | Superestructura y cabina: presión de frente (25 kPa [EST] se reemplaza por la regla), vidrio 12+12 y marcos | C3.6.3 | C3.6.3
- [ ] C3.7.4 | Agente 3 | Cubierta de embarco: brazolas/tapas enrasadas, pasamanos y peldaños; cargas en bitas y defensas | C3.6.4 | C3.6.4

#### C3.8 – Sala de máquinas, propulsión y refuerzos locales (A4 líder)
- [ ] C3.8.1 | Agente 4 | Bancadas y apoyos de los 2 × D16 MH + ZF 2050 A (peso real C2, empuje 22–24 kN/hélice, par, inclinación 2,15° [NV]): cargas, vagras de bancada (longitud de apoyo), apoyos elásticos (opcional); **puntos de izado/retiro >= 2,5 t** (vigas, escotilla de motor) | C3.6.3, F49/F53 | C3.6.3
- [ ] C3.8.2 | Agente 4 | Eje, bocina, arbotante y cavidad de hélice: refuerzos locales en popa (empuje, peso de eje 105 mm, vibración), soporte del arbotante, pasacascos; **diámetro del eje por regla (clase)** vs 105 mm C2 | C3.6.3, C2 | C3.6.3
- [ ] C3.8.3 | Agente 3 | Revisión (C3-8) de refuerzos locales: A3 verifica que el arreglo de sala de máquinas (huelgos, accesos, cota de motor) admite los miembros; ε, ψ y huelgos de la hélice | C3.8.1, C3.8.2 | C3.8.2
- [ ] C3.8.4 | Agente 4 | Tanques estructurales integrales (4 315 L, A3-77): presiones de prueba, espesores y refuerzos, rompeolas (baffles) | C3.6.3 | C3.6.3

#### C3.9 – Peso estructural y mamparo estanco (R6, >= 1 mamparo)
- [ ] C3.9.1 | Agente 4 | Peso estructural real (suma de planchaje + refuerzos + bancadas, con soldadura y sobreespesor) vs 12,5 t (banda 10,9–14,3 t); LCG/KG de la estructura; impacto en rosca/KG/calado (documentar en C3; regla: no rehacer C0/C1); **si sale fuera de banda: pedido de decisión a la alumna** | C3.6.4–C3.6.6, C3.8.x | C3.8.4
- [ ] C3.9.2 | Agente 4 | Mamparo estanco (colisión y/o cámara de máquinas): presión de diseño de la regla (columna hasta cubierta de francobordo/estanca), espesor, refuerzos, soldadura perimetral, pasos de mamparo; prueba (estanqueidad) | C3.6.1, C1 aberturas | C3.6.1
- [ ] C3.9.3 | Agente 3 | Revisión (C3-9): mamparos de C1 (compartimentado) coinciden con los de estructura; puertas estancas | C3.9.2 | C3.9.2
- [ ] C3.9.4 | Agente 3 | Diferencias respecto de C0/C1/C2 por el motor real (D16 MH +1,0–1,2 t; izado 2,5 t; autonomía 375/312 MN vs 300): tabla "Qué cambia vs C0" para el informe | C3.9.1, C2 | C3.9.1

#### C3.10 – Informe (A5) y cálculos en Word
- [ ] C3.10.1 | Agente 5 | Estructura de `entregables/C3/` y plantilla Word: fórmulas numeradas con valores, referencia a la regla en CADA cálculo (artículo/ecuación), tabla de miembros con "miembro que fija la luz", cuadro de simbología, regresiones con R², n y rango, fuentes adjuntas; solo `.docx` + `.md` | C3.1.4 | C3.1.4
- [ ] C3.10.2 | Agente 5 | Redacción: selección de regla (R1), calado (R2), material (R3), proveedor (R4), soldadura (R5), verificaciones (R6), esquemas (R7), diferencias con C0–C2 | C3.1–C3.9 | C3.9.4
- [ ] C3.10.3 | Agente 5 | Esquemas de plan de fondo y de cubierta con numeración de cuadernas (DXF + PDF, R7.1) | C3.6.1, C3.6.2 | C3.6.2

#### C3.11 – Planos (R8)
- [ ] C3.11.1 | Agente 5 | Planos PDF (+DXF) de las secciones típicas: cuadernas y sentido de vista indicados; cotas de posición de cada miembro; escantillones; uniones del enchapado; puntales; cotas usadas en la verificación; detalles estructurales (o remisión al cuaderno) | C3.7.2, C3.7.3, C3.8.1 | C3.7.2
- [ ] C3.11.2 | Agente 5 | Plano de sala de máquinas (bancadas, arbotante, izado) y de mamparo estanco | C3.8.1, C3.9.2 | C3.8.2
- [ ] C3.11.3 | Agente 6 | Revisión de planos: consistencia de cotas con el informe | C3.11.1 | C3.11.1

#### C3.12 – Modelo
- [ ] C3.12.1 | Agente 3 | Modelo de cálculo (tabla de escantillones por zona/miembro) exportable en `entregables/C3/modelo/` y `calculos/agente3/c3_*` | C3.6.x | C3.6.8
- [ ] C3.12.2 | Agente 4 | Modelo de pesos estructurales y verificación de resistencia (script reproducible) | C3.9.1 | C3.9.1

#### C3.13 – Cuaderno de uniones por soldadura (R9)
- [ ] C3.13.1 | Agente 2 | Simbología de soldadura de la regla/norma adoptada (p. ej. ISO 2553/AWS A2.4, ISO 12215-6 anexos, ABS) y valores mínimos de garganta/pasos/chain-intermittent por unión | C3.1.4 | C3.1.4
- [ ] C3.13.2 | Agente 3 | Uniones típicas: chapa-chapa (a tope: preparación de borde), refuerzo-chapa, cuaderna-vagra, mamparo-casco, bancada-fondo, superestructura-cubierta, tanque, arbotante-casco; tipo de soldadura, garganta, longitud y paso, secuencia | C3.5.2, C3.13.1, C3.6.x | C3.5.2
- [ ] C3.13.3 | Agente 4 | Verificación de gargantas por la regla (corte y flexión); revisión del cuaderno (C3-10) | C3.13.2 | C3.13.2
- [ ] C3.13.4 | Agente 5 | Cuaderno PDF con símbolos, croquis, WPS referenciados y tabla resumen | C3.13.3 | C3.13.3

#### C3.14 – Revisión, verificación y cierre
- [ ] C3.14.1 | Agente 6 | Revisión del informe contra consigna R1–R9, regla R² >= 0,8, formato Word, referencia explícita a la regla en cada cálculo, luces, proveedor y catálogos; `equipo/revisiones_agente5.md` | C3.10.2, C3.11.1, C3.13.4 | C3.13.4
- [ ] C3.V3 | Agente 7 | Verificación independiente: recalcular >= 1 panel de fondo, 1 refuerzo, 1 principal, 1 mamparo; fórmula y valores de la regla; peso estructural; continuidad; corrosión; estabilidad local; tolerancias (±5 % espesores calculados) | C3.7.2, C3.9.1, C3.9.2 | C3.9.2
- [ ] C3.14.2 | Agente 1 | Cierre de C3: actualizar estados; trasladar abiertos a C4/C5; registrar diferencias C0–C3 | C3.14.1, C3.V3 | C3.14.1, C3.V3

### Dependencias críticas de C3
1. C3.1.1 → C3.1.2 → C3.1.4 (elección de regla) bloquea todo lo demás; **si la norma elegida es ISO 12215 (pago) no está accesible: avisar ya a la alumna** (caso límite).
2. C3.1.4 → C3.2.1 / C3.3.2 → C3.4.1 → C3.6.4–C3.6.6 (espesores comerciales) → C3.7.2 → C3.11.1.
3. C3.6.1 (arreglo) → C3.6.3 (cargas) → C3.6.4 → C3.6.5 → C3.6.6 → C3.6.8; C3.6.9 depende de C3.6.2.
4. C3.9.1 (peso real) puede salir de la banda 10,9–14,3 t: caso límite, decide la alumna.
5. C3.13.1 (simbología) debe salir de la regla; si la regla es ISO, simbología ISO 2553.

## C4 – Seguridad del Equipo (`contexto/texto/C4_Seguridad_Equipo.txt`) – desglose Agente 1, 2026-12-09

**Entrada**: C0–C3 CERRADOS en v14 (C3 en v14.2). Valores canónicos: `equipo/registro_cambios_v14.md`, `calculos/agente3/salida_c04/valores_finales_C0.md` y `arreglo_general.json` (LOA 21,00 / Lw 19,50 / B 6,00 m; Δ 34,40 t; T 0,974 m; 11 personas). **Ana autorizó cambiar C0–C3 directamente si C4 lo requiere** (registrar cada cambio en `equipo/registro_cambios_v14.md`-estilo: qué, por qué, quién revisa; cambio de pesos/centros/arreglo = debate A3–A4 según CLAUDE.md).
**Consigna -> tareas**: C.4.1 amarre y fondeo = C4.1; C.4.2 luces y marcas = C4.2; C.4.3 incendio = C4.3; C.4.4 salvamento = C4.4; informe, planos y especificaciones = C4.5; revisión/verificación = C4.6.
**Reglas de C4**: (1) entregables SOLO en `entregables/C4/` (`informe/`, `planos/`, `memoria_calculo/`, `especificaciones_fabricante/`, `norma_adjunta/`, `scripts/`, `LEEME.md`), separado de C0–C3; (2) regla R² >= 0,8 (toda regresión citada informa R², n y rango; ~30 % de error = "referencia / orden de magnitud", nunca valor adoptado; el equipo sale de tablas normativas, fichas de fabricante o cálculo físico, no de regresiones); (3) informe en Word (.docx + fuente .md) generado con `entregables/plantilla_informe.py` (fórmulas numeradas con unidades y VALORES; referencia explícita a artículo/tabla de la norma en cada cálculo; epígrafes y párrafos numerados); (4) planos DXF (ezdxf) + PDF, con símbolos IMO A.1116(30) (seguridad contra incendio/salvamento) y A.952(23) (símbolos gráficos de planos de control de averías/incendio; verificar numeración exacta de símbolos en la ficha de A2); (5) cálculos en `calculos/agente3/c4_*` y `calculos/agente4/c4_*`; (6) debate A3–A4 (CLAUDE.md): decisión no trivial = propuesta hasta ratificar; A7 verifica después; (7) toda especificación de fabricante = ficha/catálogo real citado (modelo, masa, dimensiones, certificación); si no hay acceso, rotular [NV] y pedir a la alumna.

### Normativa a identificar y estado en el repo
| Norma | Uso en C4 | En el repo | Acción |
|---|---|---|---|
| Ord. PNA 7/94 (DPSN, equipo de fondeo/amarre) | C4.1 (anclas, cadena, cabos de amarre/remolque) | NO | A2 la busca; la web gubernamental está bloqueada: **pedir a la alumna** (caso límite) |
| Ord. PNA 3/18 (medios de salvamento, tipo de navegación) | C4.4 | NO | Idem: **pedir a la alumna** |
| COLREG 72 (Anexo I, reglas 20–31; Anexo I posición y detalles técnicos de luces) | C4.2 | NO (texto) | A2: texto de reglas 20–31 y Anexo I; si no accede, **pedir a la alumna** |
| SOLAS II-2 (reg. 4–19 según aplicabilidad) y III | C4.3, C4.4 (analogía; lancha < 500 GT sin SOLAS obligatorio: justificar aplicabilidad, nota 1 de la consigna) | Solo extracto reg. 13 escape (F12) | A2: capítulos II-2 y III completos o resumen verificado; **pedir a la alumna** si no accede |
| Código NGV/HSC 2000 (cap. 6 fondeo/remolque/atraque, 7 incendio, 8 salvamento, 13 náutica/luces, 14 radiocomunicaciones) | C4.1, C4.3, C4.4, C4.2 | SÍ (`contexto/texto/Codigo_NGV_2000_HSC.txt`; cap. 6 p. 58, cap. 7 p. 60, cap. 8 p. 103, cap. 13 p. 139) | A2 extrae a fichas; criterio principal (embarcación de alta velocidad, OM 3/79) |
| OM PNA 3/79 (alta velocidad) | marco C4 | SÍ (`OM_3-79_*`, F42) | A2 identifica qué cap. HSC remite y qué agrega (incluye aplicabilidad a < 24 m?) |
| Ord. PNA 4-17 (practicaje) | requisitos propios de la lancha: acomodación, escape, puesto de reunión, salvamento, fondeo (art. 4.4–4.10, Agregados 3 y 4) | SÍ | A2 ficha de lo que toca C4 (Agregado 3: equipos de seguridad; Agregado 4 p. 6 prueba de evacuación) |
| ABS HSC Part 3 Cap. 5 (equipo: anclas, cadenas, amarre) | C4.1 (norma de construcción alternativa a 7/94) | SÍ (`ABS_HSC_estructura.txt`, Part 3 Cap. 5 Sec. 1) | A2 ficha: Equipment Number y tabla de equipo; **verificar que el texto incluya la tabla** |
| IMO A.1116(30) / A.952(23) (símbolos) | C4.3, C4.4 (planos) | NO | A2 lista de símbolos; **pedir a la alumna** si no accede |
| FSS Code, LSA Code, FTP Code, MSC/Circ. 1533 (evacuación), IEC/ISO de luces (COLREG), ISO 15085 (barandas) | cálculo y especificación | NO | A2 solo si hace falta; marcar [NV] |

### Lo que YA existe en C0–C3 (no rehacer; verificar y heredar)
| Tema | Existente (fuente) |
|---|---|
| Fondeo | molinete eléctrico + ancla HHP ~60 kg + cadena 40 m (peso fondeo/defensas 0,65 t, 0,4 t móvil en x 18,2 m, z 2,8; `arreglo_general.json` `desglose_fondeo_defensas`); caja de cadenas |y| <= 0,5 hasta x 18,6 (nicho x 19,0); BH colisión x 18,0 m; pañol E5. **Son [EST]: C4.1 los reemplaza por el cálculo normativo** |
| Salvamento | balsa 12 personas en cuna con zafa hidrostática x 14,6–16,0 (centrada); puesto de reunión 3,90 m² (>= 0,35 x 11), x 14,0–16,0 babor; chalecos bajo butacas; equipos de seguridad removibles 0,275 t en x 16,0 (z 3,01); sin bote de rescate ni pescante (C1.2.3 ítem 9 solo previsto) |
| Luces/marcas | balizas: visión del patrón 11,5° sobre la horizontal; mástil abatible x 8,3, base z 5,05, **tope z 8,05 en el JSON (7,07 m sobre flotación) vs 8,15 m en el encargo: reconciliar en C4.2.1** (debate A3–A4); antenas y radar |
| Incendio | CO2 fijo en E2 (x 2,6–3,4; caja con corredor 0,62 m); extintores [sin cuantificar, N-44 pendiente C4/C5]; detector de humo/calor en cocina; cocina eléctrica sin gas; ventilación con hongos al techo; baterías fuera de E3 (4.9.7) |
| Evacuación/escape | evacuación pesimista 174,9 s (central 125,4 s) <= 180 s, margen 5,1 s [EST]; 2 salidas por local (cabina: puerta popa + 2 laterales + escotilla de techo; E3: ESC_SM + ESC_E3; E2: ESC_AUX + ESC_AUX2; E4: escala + escotilla de escape 0,70 x 0,70); pasillos 0,70 m |
| Estructura (C3) | izado >= 2,5 t por línea (motor); puntos de izado/cáncamos; tapas enrasadas estancas; mamparos BH1–BH5; escantillones v14.2: cargas de molinete y de bitas/cornamusas **no estaban** (refuerzos locales: C4.1.6) |

### Puntos abiertos que C4 toca
| Punto | Origen | Tarea |
|---|---|---|
| Aplicabilidad de SOLAS/HSC/LSA a una lancha de 21 m, 11 personas, < 500 GT | consigna nota 1; F38 | C4.0.3 |
| Extintores y detección (N-44) y cocina eléctrica; 4.8.3 con cabina sobre E3 (N-45, consulta Prefectura) | A3 C0 | C4.3.x |
| Prueba de evacuación (4.6.2.11) y margen 5,1 s: se rehace si C4 cambia puertas/escotillas/balsa | A3-109, A7 | C4.3.5, C4.4.5 |
| Ancho mínimo de cofferdam / protección de tanque de combustible | A2 pedido vigente | C4.3.2 |
| Carga sobre cubierta de proa y refuerzo (molinete, bitas, gateras, escobén) | C3 no lo calculó | C4.1.6 |
| Fondeo móvil x 18,2 y seguridad x 16,0 pueden cambiar con equipo real (peso/centro) → trim, GM, C1 | A3-192/193 | C4.1.5, C4.4.4 (A4; Ana autoriza editar C0–C1) |
| Mástil: altura, apantallamiento por cabina, visión del patrón 11,5° | C0 | C4.2.1 |
| Luces de navegación alternativas por velocidad (HSC cap. 13: 21 kn) y luz de maniobra, luz de práctico "dos luces blancas/escala" (no previsto en C0) | HSC | C4.2.2 |
| Escala de práctico, puntos de remolque, borda y barandas (Ord. 4-17 4.4) | C0 | C4.1.1, C4.4.3 |
| Pesos finales de C4 (equipo de seguridad, extintores, balsa, aros) → rosca, KG, LCG | A4 | C4.5.5 |

### Tareas
#### C4.0 – Fuentes y datos (A2)
- [ ] C4.0.1 | Agente 2 | Fichas de fuentes de C4 en `fuentes/F63…`: Ord. 7/94, Ord. 3/18, COLREG 72 (reglas 20–31 + Anexo I), SOLAS II-2 y III, HSC cap. 6, 7, 8, 13, OM 3/79, Ord. 4-17 (art. 4.4–4.10, Agregados 3–4), ABS HSC Part 3 Cap. 5 (con rótulo V/NV); lista de lo que NO se pudo bajar | – | –
- [ ] C4.0.2 | Agente 2 | **Pedido a la alumna** (caso límite): PDF/texto de Ord. 7/94 y 3/18, COLREG Anexo I, SOLAS II-2/III, A.1116(30) y A.952(23), LSA Code, FSS Code (cap. 4 y 9 si aplica); la web gubernamental está bloqueada por el proxy; registrar en `fuentes/F37`-estilo | C4.0.1 | C4.0.1
- [ ] C4.0.3 | Agente 2 | Análisis de aplicabilidad: qué convenios obligan a la lancha por eslora/GT/pasaje (11 personas, ¿buque de pasaje?; F38), tipo de navegación (Bahía Blanca, zona marítima/costera), y qué cap. del HSC remite la OM 3/79; tabla "norma → obligatoria / analogía / referencia" | C4.0.1 | C4.0.1
- [ ] C4.0.4 | Agente 2 | Catálogos y fichas de fabricante (modelo, masa, dimensiones, certificación MED/USCG/SOLAS, precio de referencia si hay): anclas (HHP/Delta/Bruce), cadena grado 2/3, molinete (Lofrans, Quick, Lewmar), cornamusas/bitas, balsa (Viking, Zodiac, Plastimo, Revere), chalecos (SOLAS/EN 399), aros, luces de navegación (Aqua Signal, Hella, LED COLREG), extintores (Kidde, Amerex), CO2 fijo, detectores, bengalas/cohetes, EPIRB/SART, medios de alarma | C4.0.3 | C4.0.3
- [ ] C4.0.5 | Agente 2 | Símbolos gráficos: tabla de símbolos de A.1116(30) y A.952(23) (código, nombre, figura) y plantillas DXF/bloques reutilizables (propuesta) | C4.0.2 | C4.0.2
- [ ] C4.0.6 | Agente 2 | Buques modelo: equipo de fondeo, salvamento, extinción y luces de 3–5 lanchas de prácticos (Damen Stan Pilot, Camarcon, etc.) para comparar | – | –

#### C4.1 – Amarre y fondeo (C.4.1; A3 líder normativo, A4 pesos y cubierta)
- [ ] C4.1.1 | Agente 3 | Norma elegida (propuesta): Ord. 7/94 o ABS HSC Part 3 Cap. 5 (o HSC cap. 6) con motivo; Equipment Number/numeral de equipo y variables a definir (L, B, D, desplazamiento, áreas laterales proyectadas) | C4.0.1, C4.0.3 | C4.0.3
- [ ] C4.1.2 | Agente 3 | Cálculo del numeral de equipo: áreas laterales de casco sobre la flotación + superestructura (de `arreglo_general.json`), eslora, manga; cuadro de la norma → N.º de anclas, masa, longitud y calibre de cadena, cabos de amarre y de remolque (nº, longitud, carga de rotura); remolque (carga de rotura) | C4.1.1 | C4.1.1
- [ ] C4.1.3 | Agente 4 | Debate C4-1: verificar numeral, tabla y selección; capacidad de molinete (fuerza de izado, velocidad), cadena en caja (volumen, peso, centro), caja de cadenas vs BH colisión | C4.1.2 | C4.1.2
- [ ] C4.1.4 | Agente 2 | Ficha de fabricante: ancla, cadena, molinete, escobén, bozas, bitas/cornamusas, cabos, defensas (cumplir C4.0.4) | C4.1.2 | C4.1.2
- [ ] C4.1.5 | Agente 4 | Pesos y centros del equipo real (ancla, cadena 40 m o la que dé la norma, molinete, cabos, defensas) → actualizar fondeo móvil x 18,2/z; efecto en asiento, KG, GM (C1: Δ, LCG, T, GMc); registrar cambio en C0/C1 si cambia (Ana lo autoriza) | C4.1.4 | C4.1.4
- [ ] C4.1.6 | Agente 3 | Disposición en cubierta y bajo cubierta: posición de molinete, escobén/gatera, estopor, cadena a caja (x 18,2 → caja |y| <= 0,5 hasta x 18,6; verificar volumen), bitas y cornamusas de amarre (proa, popa, través, guía de cabo, gateras), puntos de remolque, trazado de las líneas de fondeo y amarre en la maniobra (con numeración de elementos); compatibilidad con el área de embarco y la balsa; 4.4 cubierta sin obstáculos (tapas enrasadas) | C4.1.2, C4.1.4 | C4.1.2
- [ ] C4.1.7 | Agente 4 | Cargas sobre cubierta: refuerzo estructural local bajo molinete, bitas, escobén, estopor (carga de rotura o 2/3 según norma); pasar a C3 (cambios de escantillón o refuerzo local; Ana autoriza); ESC. peso estructural incremental | C4.1.6 | C4.1.6
- [ ] C4.1.8 | Agente 3 | Descripción de la maniobra de fondeo (largada, garreo, levado) y de amarre (atraque, defensas, escala de práctico), función de cada elemento numerado | C4.1.6 | C4.1.6

#### C4.2 – Luces y marcas (C.4.2; A3 líder, A4 mástil/eléctrica)
- [ ] C4.2.1 | Agente 3 | Lista de luces COLREG 72 (Reglas 20–31): topes (1 o 2 de tope según longitud < 50 m), costados rojo/verde (en combinadas < 20 m? la lancha mide 21 m: justificar), alcance (3 MN para 12–50 m, 2 MN si 12–20), popa, remolque, anclaje, no gobierno, restricción de maniobra, buque de práctico (Regla 29: luz blanca sobre roja, visibles 360°), luz de maniobra, luz de destellos si aplica; marcas diurnas (bola de fondeo, otros); sectores de visibilidad por luz (225° tope, 112,5° costado, 135° popa); **reconciliar mástil 8,05 vs 8,15 m** | C4.0.1, C4.0.3 | C4.0.3
- [ ] C4.2.2 | Agente 3 | Posiciones y distancias mínimas COLREG Anexo I: separación vertical de luces de tope, luz de tope por encima de las de costado, distancia horizontal entre luces de costado y luces de tope, luces a ≥ 1 m sobre cubierta, luz de popa; combinación de luces; apantallamiento (2.9, 3.9); alcance de visibilidad con la cabina/techo; verificación numérica de cada cota | C4.2.1, C4.1.6 | C4.2.1
- [ ] C4.2.3 | Agente 4 | Debate C4-2: revisar las cotas verticales, longitudinales y transversales y su coherencia con el mástil abatible (x 8,3, z 5,05–8,05/8,15), antenas/radar (sombras), energía (corriente de luces LED, alimentación de emergencia), norma HSC cap. 13 (luces de alta velocidad) | C4.2.2 | C4.2.2
- [ ] C4.2.4 | Agente 2 | Fichas de luces (modelo, alcance, ángulo, certificación COLREG, potencia) | C4.2.1 | C4.2.1
- [ ] C4.2.5 | Agente 3 | Cuadros del plano: (a) N.º de luz / color / alcance / ángulo de visión; (b) condición de navegación (en marcha, fondeado, práctico, no gobernado, remolcando, restricción) → N.º de luces visibles simultáneamente | C4.2.2, C4.2.4 | C4.2.2, C4.2.4
- [ ] C4.2.6 | Agente 4 | Mástil: altura final, estructura (si cambia de x 8,3 o de altura: peso y centro → KG), abatible, soportes y apoyos; informar a C3 (techo, refuerzos); luces de emergencia | C4.2.3 | C4.2.3

#### C4.3 – Seguridad contra incendio (C.4.3; A4 líder sistemas activos/pasivos, A3 arreglo y evacuación)
- [ ] C4.3.1 | Agente 4 | Análisis normativo: HSC cap. 7 (categorías de espacios, divisiones A/B, aislamiento, materiales, detección, extinción fija y portátil, bombas, ventilación) vs SOLAS II-2 vs Ord. 4-17; categoría de cada local (E1, E2, E3, E4 alojamiento, cocina, cabina/timonera, pañoles, tanque de combustible, baterías) | C4.0.1, C4.0.3 | C4.0.3
- [ ] C4.3.2 | Agente 4 | Sistemas pasivos: divisiones estructurales de incendio (aluminio: aislamiento A-30/B-15 o equivalente; pañol E5), materiales no combustibles, protección de tanques y cofferdam, ventilación y cierres de ventilación y combustibles; efecto de pesos de aislamiento sobre rosca/KG | C4.3.1 | C4.3.1
- [ ] C4.3.3 | Agente 4 | Sistemas activos: detección y alarma (humo, calor, llama) en E2, E3, E4, cabina, cocina; extinción fija en sala de máquinas (CO2 existente: verificar volumen y masa de CO2 por regla, 40 % del volumen bruto de E3? cálculo explícito para E2/E3), extintores portátiles (cantidad, tipo, ubicación), bomba de incendio y mangueras (si la norma lo exige), manta antifuego; nueva cantidad de CO2 y botellas si cambia | C4.3.1 | C4.3.1
- [ ] C4.3.4 | Agente 3 | Debate C4-3: revisar categorías y verificar ubicación (accesos, puertas, ventanas, cierres de ventilación y combustibles, control remoto), compatibilidad con arreglo y tanques; pide A4 reubicar CO2 o locales si hace falta | C4.3.2, C4.3.3 | C4.3.2, C4.3.3
- [ ] C4.3.5 | Agente 3 | Medios de evacuación: 2 vías por local, tiempos (evacuación <= 3 min = 180 s; margen 5,1 s), señalización fotoluminiscente, iluminación de emergencia, balsa y puesto de reunión desde el plano de incendio; rehacer `c04_evacuacion.py` si C4 cambia puertas/escotillas; verificar vs HSC 4.7 y MSC/Circ. 1533 (si disponible) | C4.3.4 | C4.3.4
- [ ] C4.3.6 | Agente 2 | Fichas de fabricante: detectores, panel, extintores, CO2 (botellas, válvulas, tubería), mangueras, bomba, aislamiento A-30/B-15 y paneles en aluminio | C4.3.3 | C4.3.3
- [ ] C4.3.7 | Agente 4 | Pesos de C4.3 y centros → rosca/KG/trimado (debate A3–A4 por CLAUDE.md); carga eléctrica del sistema (a C5) | C4.3.6 | C4.3.6

#### C4.4 – Medios y dispositivos de salvamento (C.4.4; A4 líder cálculo, A3 ubicación)
- [ ] C4.4.1 | Agente 4 | Análisis normativo: Ord. 3/18 (tipo de navegación) vs SOLAS III vs HSC cap. 8 vs Ord. 4-17 Agregado 3; lista de equipos requeridos: balsas (capacidad 100 % de las 11 personas, sobrecapacidad por falla de una), chalecos (1 por persona + niños/extra + luz), aros salvavidas (nº, luces, rabiza, humo), bote de rescate/MOB (¿necesario?), señales pirotécnicas (cohetes, bengalas, humo), EPIRB/SART/VHF portátil, botiquín, radio, medios de alarma y megáfono, reflector radar | C4.0.1, C4.0.3 | C4.0.3
- [ ] C4.4.2 | Agente 4 | Cálculos: capacidad de balsa (personas x 0,35 m²/persona 4.6.2.10 y 0,35 de puesto de reunión), carga a izar y botar (peso de la balsa 12 pers. ~70–90 kg), alcance de caída/lanzamiento (HSC 8), estiba por zafa hidrostática, tiempos de embarco; cantidad y tipo de chalecos (SOLAS LSA 2.2, HSC 8) | C4.4.1 | C4.4.1
- [ ] C4.4.3 | Agente 3 | Ubicación a bordo: balsa (en cuna x 14,6–16,0), aros (popa/proa, ambos bordes), chalecos (bajo butacas, cabina, cubierta), señales, botiquín, puestos de reunión, vías de evacuación desde cabina/alojamiento; compatibilidad con área de embarco (4.4.2.1) y fondeo (C4.1.6); recuperación de hombre al agua (escala, red) | C4.4.2 | C4.4.2
- [ ] C4.4.4 | Agente 4 | Pesos y centros de los equipos reales → seguridad removible (0,275 t en x 16,0) y rosca/KG/GM de C1; consigna para A3 | C4.4.5 | C4.4.5
- [ ] C4.4.5 | Agente 2 | Fichas de fabricante: balsa (modelo, masa, dimensiones, certificación y servicio anual), chalecos, aros, pirotecnia, EPIRB/SART, botiquín | C4.4.1 | C4.4.1
- [ ] C4.4.6 | Agente 3 | Debate C4-4: revisar cantidad de equipos, ubicación e interferencia con tapas y embarco; plan de evacuación/abandono (secuencia, rutas, puestos) | C4.4.3, C4.4.4 | C4.4.3, C4.4.4

#### C4.5 – Informe, planos y especificaciones (A5)
- [ ] C4.5.1 | Agente 5 | Informe Word `entregables/C4/informe/informe_C4.docx` + `.md` con `plantilla_informe.py`: C4.1–C4.4 (normativa, cálculo con fórmulas numeradas y referencia a artículo/tabla, función y criterio de ubicación, descripción de maniobra), conclusiones, anexos de fichas de fabricante | C4.1.8, C4.2.5, C4.3.5, C4.4.6 | C4.1.8, C4.2.5, C4.3.5, C4.4.6
- [ ] C4.5.2 | Agente 5 | Plano C4-01 Fondeo y amarre: perfil y planta con elementos numerados y trazado de cabos y cadena (DXF + PDF) | C4.1.6, C4.1.8 | C4.1.6, C4.1.8
- [ ] C4.5.3 | Agente 5 | Plano C4-02 Luces y marcas: perfil con luces numeradas, vista de frente del mástil con cotas de distancias verificadas, dos cuadros (N.º/color/alcance/ángulo; condición/luces visibles) (DXF + PDF) | C4.2.5 | C4.2.5
- [ ] C4.5.4 | Agente 5 | Plano C4-03 Seguridad contra incendio y evacuación: planta (cubierta, bajo cubierta, cabina, techo) y perfil; símbolos A.1116(30)/A.952(23); cuadro [símbolo / cantidad / descripción / ubicación] (DXF + PDF) | C4.3.5, C4.0.5 | C4.3.5, C4.0.5
- [ ] C4.5.5 | Agente 5 | Plano C4-04 Medios de salvamento y evacuación: planta y perfil; símbolos; cuadro [símbolo / cantidad / descripción / ubicación] (DXF + PDF) | C4.4.6, C4.0.5 | C4.4.6, C4.0.5
- [ ] C4.5.6 | Agente 5 | Memoria de cálculo `entregables/C4/memoria_calculo/` (copias de scripts y salidas) y `especificaciones_fabricante/` (fichas) | C4.1.4, C4.2.4, C4.3.6, C4.4.5 | C4.1.4, C4.2.4, C4.3.6, C4.4.5
- [ ] C4.5.7 | Agente 5 | Cambios en C0–C3 (si los hay): pesos, KG, tablas de C0/C1/C3; registrar en `equipo/registro_cambios_v14.md`-estilo y actualizar entregables C0–C3 solo por orden de A3/A4/Ana | C4.1.5, C4.3.7, C4.4.4 | C4.1.5, C4.3.7, C4.4.4

#### C4.6 – Revisión, verificación y cierre
- [ ] C4.6.1 | Agente 6 | Revisión del informe y planos contra la consigna (cada resultado esperado 1–9 y subítems 2.1–2.3, 7.1–7.3, 9.1–9.3), regla R² >= 0,8, formato Word, símbolos IMO, cuadros, cotas, fuentes; `equipo/revisiones_agente5.md` | C4.5.1–C4.5.7 | C4.5.1–C4.5.7
- [ ] C4.V4 | Agente 7 | Verificación independiente: recalcular numeral de equipo y selección, cotas COLREG (>= 3), volumen de CO2 y extintores, capacidad de balsa/chalecos, evacuación (tiempo), cambios de peso/centro; registrar en `equipo/verificaciones_agente7.md` | C4.1.5, C4.2.3, C4.3.7, C4.4.4 | C4.5.1
- [ ] C4.6.2 | Agente 1 | Cierre de C4: actualizar estados; trasladar abiertos a C5 (balance eléctrico, ventilación); registrar diferencias C0–C4 | C4.6.1, C4.V4 | C4.6.1, C4.V4

### Dependencias críticas de C4
1. C4.0.1 → C4.0.2 → C4.0.3: sin Ord. 7/94, 3/18, COLREG Anexo I y símbolos A.1116/A.952 no hay cálculo normativo ni planos. **Avisar ya a la alumna** (caso límite; la web gubernamental está bloqueada).
2. C4.1.1 → C4.1.2 → C4.1.4 → C4.1.5/C4.1.6/C4.1.7 (equipo real fija pesos, cubierta y refuerzos; puede mover trimado/GM de C1).
3. C4.2.1 (mástil 8,05/8,15) → C4.2.2 → C4.2.3 → C4.2.5 → C4.5.3.
4. C4.3.1 → C4.3.2/C4.3.3 → C4.3.4 → C4.3.5 (evacuación vuelve a verificarse; margen 5,1 s) → C4.5.4.
5. C4.4.1 → C4.4.2 → C4.4.3 (ubicación) ↔ C4.1.6 (cubierta de proa compartida: fondeo, balsa, área de embarco) → C4.5.5.
6. C4.1.5, C4.3.7, C4.4.4 (pesos) → debate A3–A4 → C0/C1 si cambian → C4.V4.

## División del trabajo y puntos de debate
- **C4**: A2 = C4.0.1–C4.0.6, C4.1.4, C4.2.4, C4.3.6, C4.4.5; A3 = C4.1.1, C4.1.2, C4.1.6, C4.1.8, C4.2.1, C4.2.2, C4.2.5, C4.3.4, C4.3.5, C4.4.3, C4.4.6; A4 = C4.1.3, C4.1.5, C4.1.7, C4.2.3, C4.2.6, C4.3.1–C4.3.3, C4.3.7, C4.4.1, C4.4.2, C4.4.4; debates C4-1…C4-4; A5 = C4.5.x; A6 = C4.6.1; A7 = C4.V4; A1 = C4.6.2.
- **C3**: A2 = C3.1.1–C3.1.3, C3.3.1, C3.4.1, C3.5.1, C3.13.1; A3 = C3.1.4 (propone), C3.1.6, C3.2.1, C3.3.2, C3.4.2, C3.5.2, C3.6.1, C3.6.3–C3.6.5, C3.6.8, C3.7.x, C3.8.3, C3.9.3–C3.9.4, C3.12.1, C3.13.2; A4 = C3.1.5, C3.2.2, C3.3.3, C3.4.3, C3.5.3, C3.6.2, C3.6.6, C3.6.7, C3.6.9, C3.6.10, C3.8.1, C3.8.2, C3.8.4, C3.9.1, C3.9.2, C3.12.2, C3.13.3; debates C3-1…C3-10; A5 = C3.10.x, C3.11.1–C3.11.2, C3.13.4; A6 = C3.11.3, C3.14.1; A7 = C3.V3.
- **C2**: A2 = C2.0.1–C2.0.4; A3 = C2.1.3, C2.2.2, C2.3.1, C2.4.3, C2.5.2, C2.6.2, C2.7.2, C2.8.2; A4 = C2.1.1–C2.1.2, C2.1.5, C2.2.1, C2.2.3, C2.3.2, C2.4.1–C2.4.2, C2.5.1, C2.6.1, C2.7.1, C2.8.1; debates C2-1…C2-7; A5 = C2.3.3, C2.6.4, C2.7.3, C2.8.3, C2.9.x; A6 = C2.9.4; A7 = C2.V2.
- **C1 (CERRADO)**: A3 = C1.1.3–C1.1.5, C1.2.1, C1.2.2, C1.2.4, C1.3.2, C1.3.6, C1.4.3; A4 = C1.1.2, C1.2.3, C1.3.1, C1.3.3–C1.3.5, C1.4.1, C1.4.2, C1.4.4, C1.5.4; debates C1.1.6 y C1.3.7; A2 = C1.1.1; A5 = C1.5.x; A6 = C1.6.1; A7 = C1.V1/V2.
- **Agente 3 (formas y dimensiones)**: C0.1.2, C0.1.5, C0.1.6, C0.2.3–C0.2.7, C0.3.1–C0.3.4, C0.4.1, C0.4.5.
- **Agente 4 (pesos, propulsión y espacios)**: C0.1.7, C0.2.8–C0.2.11, C0.2.13, C0.3.5, C0.4.2–C0.4.4.
- **Debates conjuntos**: C0.1.8, C0.2.12, C0.3.6, C0.4.6.
- **Agente 2** abastece las tareas C0.1.1, C0.1.3, C0.1.4, C0.2.1, C0.2.2 antes de que arranquen los Agentes 3 y 4, y atiende pedidos adicionales de fuentes.
- **Agente 7** verifica por etapa (sección propia) y no decide diseño.
- **Agente 5** y **Agente 6** trabajan sobre las salidas de los Agentes 3 y 4, y no definen variables de diseño.
