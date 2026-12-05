# Lista de tareas (dueño: Agente 1 – Organizer)
Formato: `- [ ] ID | Agente | Variable/entregable | Info necesaria | Depende de`
Estados: `[ ]` pendiente, `[~]` en curso, `[x]` hecha. Los agentes 3 y 4 piden actualizaciones de estado al Organizer.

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
- [ ] C0.1.1 | Agente 2 | Ficha de la Ordenanza 4-17 + OM 3/79 (artículos aplicables, Agregados 1–4) | Los PDF de `contexto/normativa/` | –
- [ ] C0.1.2 | Agente 3 | Zona de operación y puerto de asiento (p. ej. Río de la Plata / Bahía Blanca): distancia al punto de embarco, tiempo de viaje redondo, estado de mar y Beaufort de diseño | Agregado 2 de la Ordenanza, derroteros, pilot stations (fuentes 2.1) | C0.1.1
- [ ] C0.1.3 | Agente 2 | Buques modelo: 5–10 lanchas de prácticos (eslora, manga, calado, desplazamiento, velocidad, potencia, motores, hélices, material, planos de arreglo y fotos). Fuentes: astilleros (Damen, Camarcon, Alicante, Armón, Metalships, Sanmar), operadores (Prácticos de Buenos Aires, Bahía Blanca), Interpilot, catálogos, Jane's | Parámetros de C0.1.2 | C0.1.2
- [ ] C0.1.4 | Agente 2 | Prácticas locales de embarco/desembarco (escala de práctico, defensas, puertos), prestadores locales y requisitos PNA | Zona de C0.1.2 | C0.1.2
- [ ] C0.1.5 | Agente 3 | Análisis del perfil operacional de los modelos y adecuación al ámbito local: misión, ciclo de operación (puerto → punto de embarco → regreso), tiempos, % de tiempo a 21 kn, condiciones de carga (salida, llegada, 10 % consumibles) | Fichas de C0.1.3 y C0.1.4 | C0.1.3, C0.1.4
- [ ] C0.1.6 | Agente 3 | Selección de los aspectos de los buques modelo que se adoptan, con motivos (inciso d de la consigna) | C0.1.5 | C0.1.5
- [ ] C0.1.7 | Agente 4 | Perfil de carga y personas: 11 personas, equipaje de prácticos (kg/persona), víveres, agua, aguas residuales, equipos de seguridad (balsa, chalecos, bote de rescate si corresponde por Agregado 3) | Ordenanza (Agregado 3), C0.1.1 | C0.1.1
- [ ] C0.1.8 | Agentes 3+4 | **Debate conjunto 1**: especificación técnica ampliada (requisitos de cátedra + adicionales: zona, estado de mar, materiales, Lw, tipo de casco, número y tipo de motores, hélices o waterjets, número de timones, inodoro, 2 salidas, etc.) | C0.1.5, C0.1.6, C0.1.7 | C0.1.5, C0.1.6, C0.1.7
- [ ] C0.1.9 | Agente 5 | Redacción de la Sección 1 del informe .docx: (a) buques modelo con imágenes y planos, (b) análisis operacional y adecuación local, (c) parámetros adoptados y especificación ampliada, (d) aspectos adoptados | Resultados de C0.1.3–C0.1.8 | C0.1.8

### Parte 2 – Características principales
- [ ] C0.2.1 | Agente 2 | Base de datos de buques similares (≥ 15): L, Lw, B, T, D, Δ, v, P instalada, peso en rosca, material | Búsqueda en fuentes y catálogos | C0.1.3
- [ ] C0.2.2 | Agente 2 | Métodos publicados de proyecto básico para lanchas de planeo o semi-planeo y desplazamiento rápido (Savitsky, Holtrop, Lewis, Watson, Parsons, Larsson, Radojčić; regla de peso en rosca según material) | Bibliografía | –
- [ ] C0.2.3 | Agente 3 | Regresiones L–Δ, B–L, T–L, D–L, v–P para la muestra; selección del método (regresión + publicaciones combinados) | Muestra C0.2.1, métodos C0.2.2 | C0.2.1, C0.2.2
- [ ] C0.2.4 | Agente 3 | Régimen de navegación a 21 kn: Fn, Fn_∇ y v/√Lw; decisión entre desplazamiento rápido, semi-planeo o planeo | Δ preliminar de C0.2.3 | C0.2.3
- [ ] C0.2.5 | Agente 3 | Dimensiones principales L, Lw, B, b, T, D: Lw/∇^(1/3) > 4,2; 3 < Lw/b < 5; Lw mínima por zona; eslora/velocidad del Agregado 2; relaciones B/T, L/D | C0.2.3, C0.2.4, C0.1.8 | C0.2.3, C0.2.4, C0.1.8
- [ ] C0.2.6 | Agente 3 | Coeficientes de fineza (CB, CP, CM, CWP) y LCB (con la posición del CB respecto de la sección media y del Fn) | Series sistemáticas, regresión | C0.2.5
- [ ] C0.2.7 | Agente 3 | Francobordo mínimo en perpendicular de proa a media carga (fb = 75·Lw + 230 mm costero, o 52,5·Lw + 190 mm si zona protegida) y puntal | Lw de C0.2.5, zona de C0.1.2 | C0.2.5
- [ ] C0.2.8 | Agente 4 | Determinación de pesos del buque en rosca por grupos: casco, superestructura, planta propulsora, sistemas, armamento, equipamiento. Peso en rosca preliminar por regresión/fórmula | Material del casco (aluminio/acero/PRFV), muestra C0.2.1, motores de C0.2.9 | C0.2.1, C0.2.5
- [ ] C0.2.9 | Agente 4 | Potencia propulsiva preliminar: resistencia (Savitsky/Holtrop/Compton según régimen), coeficientes propulsivos, rendimiento total, potencia de freno a 21 kn con margen de mar y servicio; verificación con la Ordenanza 4.11 (90 % MCR); selección de dos motores y dos líneas de ejes | Δ, régimen C0.2.4, formas C0.2.5 | C0.2.4, C0.2.5
- [ ] C0.2.10 | Agente 4 | Porte bruto: combustible para 300 MN a 21 kn (con reserva 10–20 %), personas y equipaje, agua dulce, aceite, víveres, aguas residuales | Consumo específico de C0.2.9, perfil de C0.1.7 | C0.2.9, C0.1.7
- [ ] C0.2.11 | Agente 4 | Estimación de la altura del centro de gravedad (KG) estándar por regresión y de posición del LCG de cada grupo de pesos y de cada consumible | Pesos C0.2.8, C0.2.10; arreglo preliminar de C0.4.1 | C0.2.8, C0.2.10
- [ ] C0.2.12 | Agentes 3+4 | **Debate conjunto 2**: verificación del calado (Δ = peso en rosca + porte bruto → T obtenido vs. T de diseño), consistencia KG con KB estimado y LCG con LCB. Si no cierra: iterar L, B, Cb, pesos. | C0.2.5–C0.2.11 | C0.2.5–C0.2.11
- [ ] C0.2.13 | Agente 4 | Verificación normativa de la potencia y la propulsión: dos motores/vectores, hélice de paso fijo, v/√Lw o Agregado 2, diámetro táctico por timones | C0.2.9, Ordenanza 4.7, 4.10 | C0.2.9
- [ ] C0.2.14 | Agente 5 | Redacción de la Sección 2 del informe: regresiones (gráficos), coeficientes, potencia, pesos, calado, verificación de KG/LCB | Cálculos de `calculos/agente3/` y `agente4/` | C0.2.12

### Parte 3 – Formas del casco
- [ ] C0.3.1 | Agente 3 | Definición de perpendiculares (Ppr en la intersección de la roda con la flotación de diseño; Ppp según propulsión y gobierno), eslora de reglas (96 % de la eslora a 85 % del puntal) y referencias de coeficientes | T de diseño de C0.2.12 | C0.2.12
- [ ] C0.3.2 | Agente 3 | Modelo paramétrico del casco en Python (parámetros: curva de áreas seccionales, cuaderna maestra, quilla, pantoka, astillamiento de fondo, línea de crujía de proa y popa, bocas de túnel si aplica) con tabla de offsets | Dimensiones y coeficientes C0.2.5–C0.2.6 | C0.3.1
- [ ] C0.3.3 | Agente 3 | Hidrostáticas por integración (∇, Δ, LCB, VCB, Cb, Cp, Cwp, LCF, KMt, KMl, TPC, MTC) a la flotación de diseño; contraste con valores objetivo de C0.2 y con las relaciones de la Ordenanza | C0.3.2 | C0.3.2
- [ ] C0.3.4 | Agente 3 | Verificación de la Ordenanza sobre las formas: Lw/∇^(1/3), Lw/b, francobordo en proa, línea de margen y cubierta continua, sin borda | C0.3.3 | C0.3.3
- [ ] C0.3.5 | Agente 4 | Revisión cruzada: LCB y KB del modelo vs. LCG y KG de C0.2.11; ajuste de la distribución de pesos o del LCB | C0.3.3, C0.2.11 | C0.3.3
- [ ] C0.3.6 | Agentes 3+4 | **Debate conjunto 3**: aceptación del casco (iterar formas hasta que ∇, LCB y T coincidan con C0.2 y las verificaciones normativas cierren) | C0.3.4, C0.3.5 | C0.3.4, C0.3.5
- [ ] C0.3.7 | Agente 5 | Plano de líneas (.dxf y .pdf): plano de cuadernas, longitudinal y de la flotación; tabla de offsets; exportación del modelo 3D (DXF 3D/IGES) | Offsets finales C0.3.2 | C0.3.6
- [ ] C0.3.8 | Agente 5 | Redacción de la Sección 3 del informe: descripción de formas, perpendiculares, tabla hidrostática, comparación con objetivo | C0.3.3, C0.3.6 | C0.3.6

### Parte 4 – Arreglo general
- [ ] C0.4.1 | Agente 3 | Disposición general preliminar: cubiertas y niveles, subdivisión (mamparos estancos), zona de embarco/desembarco, cabina, timonera, sala de máquinas, pañoles, escaleras y accesos | Modelos de C0.1.6, formas C0.3.2 | C0.3.2
- [ ] C0.4.2 | Agente 4 | Definición de tanques (combustible, agua dulce, aceite, aguas grises y negras, lastre si corresponde) y espacios: volúmenes, posiciones, centros de gravedad, permeabilidades, efecto de superficies libres | Porte bruto de C0.2.10, formas C0.3.2 | C0.3.6
- [ ] C0.4.3 | Agente 4 | Cálculo de tanques en Python (tablas de volumen, LCG, VCG, TCG vs. nivel) en reemplazo de Maxsurf Stability | C0.4.2 | C0.4.2
- [ ] C0.4.4 | Agente 4 | Verificación normativa del arreglo: butacas 450 × 620 mm, pasillos ≥ 700 mm en cubierta y ≥ 500 mm en cabina, altura de cabina ≥ 1980 mm, dos salidas (proa y popa), puesto de reunión ≥ 0,35 m²/persona, inodoro y lavabo si el viaje es > 1 h, timonera con visión de la zona de embarco, aislamiento de baterías, ventilación de sala de máquinas | Ordenanza 4.4–4.9, C0.4.1 | C0.4.1
- [ ] C0.4.5 | Agente 3 | Accesibilidad para mantenimiento de motores y tanques (pasillos, bocas de hombre, espacios libres) y escala de la persona humana | C0.4.1, C0.4.2 | C0.4.1, C0.4.2
- [ ] C0.4.6 | Agentes 3+4 | **Debate conjunto 4**: cierre del arreglo (volúmenes de tanques vs. valores de diseño, recalcular KG/LCG final, verificar que todos los requisitos de la Ordenanza estén cubiertos) | C0.4.3, C0.4.4, C0.4.5 | C0.4.3, C0.4.4, C0.4.5
- [ ] C0.4.7 | Agente 5 | Plano de arreglo general en DXF y PDF: perfil y plantas (cubierta principal, cabina, sala de máquinas, bodegas), cuadros de niveles de piso, escalas, personas a escala, butacas, salidas, tanques | Decisiones C0.4.6 | C0.4.6
- [ ] C0.4.8 | Agente 5 | Redacción de la Sección 4 del informe: arreglo general, tanques y espacios, verificación normativa | C0.4.6 | C0.4.6

### Cierre y revisión
- [ ] C0.5.1 | Agente 5 | Ensamble del informe C0 en .docx (portada, índice, 4 secciones, anexos con tablas y fuentes) + fuente .md, en `entregables/C0/` | C0.1.9, C0.2.14, C0.3.8, C0.4.8 | C0.1.9, C0.2.14, C0.3.8, C0.4.8
- [ ] C0.5.2 | Agente 5 | Entrega del paquete C0: informe .docx, plano de líneas, arreglo general (DXF+PDF), offsets, scripts del modelo de casco y tanques, instrucciones para repetir en Maxsurf | C0.5.1, C0.3.7, C0.4.7 | C0.5.1, C0.3.7, C0.4.7
- [ ] C0.6.1 | Agente 6 | Revisión contra el checklist de la consigna: (1) perfil operacional con a–d, (2) características principales con regresión + métodos, coeficientes, LCB, KG, potencia, pesos en rosca y porte bruto, calado, centro de gravedad, (3) formas con perpendiculares y coeficientes coherentes, (4) arreglo general con escala humana, niveles de piso, escaleras, tanques | C0.5.2 | C0.5.2
- [ ] C0.6.2 | Agente 6 | Revisión contra la Ordenanza 4-17 (checklist de la tabla del Marco) y cada decisión de diseño con su fuente | C0.5.2 | C0.5.2
- [ ] C0.6.3 | Agente 6 | Informe de observaciones en `equipo/revisiones_agente5.md`; las correcciones se reasignan a los agentes y se repite hasta aprobar | C0.6.1, C0.6.2 | C0.6.1, C0.6.2

---
## División del trabajo y puntos de debate
- **Agente 3 (formas y dimensiones)**: C0.1.2, C0.1.5, C0.1.6, C0.2.3–C0.2.7, C0.3.1–C0.3.4, C0.4.1, C0.4.5.
- **Agente 4 (pesos, propulsión y espacios)**: C0.1.7, C0.2.8–C0.2.11, C0.2.13, C0.3.5, C0.4.2–C0.4.4.
- **Debates conjuntos**: C0.1.8, C0.2.12, C0.3.6, C0.4.6.
- **Agente 2** abastece las tareas C0.1.1, C0.1.3, C0.1.4, C0.2.1, C0.2.2 antes de que arranquen los Agentes 3 y 4, y atiende pedidos adicionales de fuentes.
- **Agente 5** y **Agente 6** trabajan sobre las salidas de los Agentes 3 y 4, y no definen variables de diseño.
