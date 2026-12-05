# Lista de tareas (dueño: Agente 1 – Organizer)
Formato: `- [ ] ID | Agente | Variable/entregable | Info necesaria | Depende de`
Estado al 2026-12-05 (Agente 1). Estados: `[ ]` pendiente, `[~]` en curso, `[x]` hecha. Los agentes 3 y 4 piden actualizaciones de estado al Organizer.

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

### Cierre de C0 (pendiente)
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
- [ ] C1.V1 | Agente 7 | Etapa C1: recálculo independiente de hidrostáticas, curvas cruzadas, GZ, criterios de estabilidad, KG crítico, francobordo y prueba de inclinación | salidas de C1 | C1.3–C1.6
- [ ] C2.V1 | Agente 7 | Etapa C2: resistencia (NTUA/Savitsky), hélice (B-series/Gawn, cavitación), inmersión 0,35 D, ψ ≈ 15°, rpm y reductor | salidas de C2 | C2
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

## Esqueleto de desglose C1 – Cuadernillo de Estabilidad (`contexto/texto/C1_Cuadernillo_Estabilidad.txt`)
Sin Maxsurf Stability: reemplazo por modelo Python propio (hidrostáticas, GZ a grandes ángulos con libre trimado) verificado por A7. Ordenanzas citadas: 1/19, 5/03, 29/71, 1/16, 2/16 (conseguir con A2).
- [ ] C1.1.1 | Agente 2 | Fichas de Ord. 5/03 (francobordo), 29/71 (marcas), 1/16 (criterios y condiciones de carga, 3.6.4), 2/16 (prueba de inclinación) | PNA | –
- [ ] C1.1.2 | Agente 3 | Francobordo mínimo reglamentario: parámetros (L, D, CB), cubierta de francobordo, altura mínima en proa | C1.1.1, casco v7 | C1.1.1
- [ ] C1.1.3 | Agente 3 | Marcas de calado: posición respecto de Ppp/Ppr y fórmulas de transposición, croquis de perfil | C1.1.2 | C1.1.2
- [ ] C1.2.1 | Agente 4 | Condiciones de carga operacionales (salida, llegada 10 %, plena, embarco de prácticos, agua embarcada, balsa/izado) y de la Ord. 1/16 | C0 v7, C1.1.1 | C1.1.1
- [ ] C1.2.2 | Agente 3 | Modelo con apéndices y aberturas de inundación descendente y sus coordenadas; ángulo de inundación | arreglo general | C0.8.2
- [ ] C1.3.1 | Agente 4 | Hidrostáticas y curvas cruzadas (KN) por programa propio; libre trimado | C1.2.1, C1.2.2 | C1.2.1, C1.2.2
- [ ] C1.3.2 | Agente 4 | Criterios de estabilidad intacta aplicables (Ord. 1/16; HSC/Agregado) con GZ, KG crítico y GM mínimo | C1.3.1 | C1.3.1
- [ ] C1.4.1 | Agente 4 | Prueba de inclinación virtual (Ord. 2/16): condición, pesos de prueba, péndulos, 8 movimientos, KG y rosca del buque vacío | C0 pesos, C1.3.1 | C1.3.1
- [ ] C1.4.2 | Agente 3 | Compartimentado/avería si la normativa lo exige (verificar con la alumna/cátedra) | Ord. 1/16 | C1.2.2
- [ ] C1.5.1 | Agente 5 | Cuadernillo (.docx): carátula, características, AG, tanques, condiciones, curvas, criterios, inclinación (ítems a–… de la consigna) | C1.1–C1.4 | C1.3.2, C1.4.1
- [ ] C1.5.2 | Agente 6 | Revisión del cuadernillo contra consigna y Ord. 1/16 | C1.5.1 | C1.5.1
- [ ] C1.V1 | Agente 7 | (ver sección Agente 7) | C1.3, C1.4 | C1.3.2, C1.4.1

## División del trabajo y puntos de debate
- **Agente 3 (formas y dimensiones)**: C0.1.2, C0.1.5, C0.1.6, C0.2.3–C0.2.7, C0.3.1–C0.3.4, C0.4.1, C0.4.5.
- **Agente 4 (pesos, propulsión y espacios)**: C0.1.7, C0.2.8–C0.2.11, C0.2.13, C0.3.5, C0.4.2–C0.4.4.
- **Debates conjuntos**: C0.1.8, C0.2.12, C0.3.6, C0.4.6.
- **Agente 2** abastece las tareas C0.1.1, C0.1.3, C0.1.4, C0.2.1, C0.2.2 antes de que arranquen los Agentes 3 y 4, y atiende pedidos adicionales de fuentes.
- **Agente 7** verifica por etapa (sección propia) y no decide diseño.
- **Agente 5** y **Agente 6** trabajan sobre las salidas de los Agentes 3 y 4, y no definen variables de diseño.
