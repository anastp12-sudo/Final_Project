# F63 - C4.1 Amarre y fondeo: normativa (Ord. PNA 7/94, ABS HSC Part 3 Cap. 5, HSC cap. 6, Ord. 4-17)
Fecha de consulta: 2026-12-09. Agente 2. Rótulos: **V-local** = leído en el texto del repo (página/línea citada); **V-web-parafraseo** = recuperado con WebFetch, que NO devuelve texto literal sino un resumen por modelo (los números deben compararse con el PDF oficial); **NV** = no verificado.

## 1. Ordenanza Marítima 7/94 (DPSN) "Régimen técnico del buque" - Tomo 1, equipos de fondeo, amarre, remolque y izado
- URL: https://www.argentina.gob.ar/sites/default/files/1-1994-7-2025.pdf (texto actualizado por DISFC-2024-832 y DISFC-2025-1335-APN-PNA#MSG del 17/09/2025; original 29/11/1994, deroga la OM 6-77). curl: **403 del proxy** (CONNECT tunnel failed) a argentina.gob.ar; **WebFetch sí accedió pero solo entrega paráfrasis** (tablas con columnas desalineadas). Estado: **V-web-parafraseo, NO sustituye al PDF**. Ver F72 (pedido a la alumna: PDF de la Ord. 7/94 vigente, Tablas C1 y C4 completas).
- Estructura: Parte A (generalidades), Parte B (equipos), Parte C (equipo mínimo requerido). No existe Parte D.
- **Parte A 1.2**: "embarcación pequeña" = buque de matrícula nacional con eslora < 24 m. (La lancha, LOA 21,00 m, es embarcación pequeña.)
- **Parte C 1.1 (numeral NE1, servicio irrestricto)**: NE1 = DE^(2/3) + 2·B·(FB + ΣHi) + 0,1·A (DE desplazamiento [t], B manga [m], FB francobordo [m], Hi altura de cada casilla sobre cubierta [m], A área lateral [m²]). Remolcadores: NE1 = DE^(2/3) + 2·(FB·B + ΣHi·bi) + 0,1·A.
- **Parte C 1.2 (numeral NE2, embarcaciones pequeñas)**: monocasco **NE2 = 10,76·L·(B/2 + D) + 5,38·A**; catamarán NE2 = 21,52·L·(b/2 + D) + 5,38·A; trimarán NE2 = 16,14·L·(b/2 + D) + 5,38·A. L = promedio de eslora total y de flotación; B manga; D puntal; A área lateral [m²]. [V-web-parafraseo; definiciones de L, D, A y unidades de A a confirmar en el PDF; las unidades de la fórmula parecen ser métricas (el coeficiente 10,76 = pies²/m² sugiere conversión; NV si A está en m² o ft²)]
- **Parte C 2.2** (embarcaciones pequeñas en navegación marítima a ≤ 10 millas de puerto o fondeadero abrigado): 2.2.2 equipo por NE2 y **Tabla C4**; 2.2.3 si NE2 > 5500 se usa NE1 y Tabla C1; 2.2.4 < 12 m de eslora total: tabla por eslora; **2.2.5 "una sola línea de fondeo para embarcaciones de pasaje o de servicio que fondeen solo en emergencia, sujeto a aprobación de la Autoridad"**; 2.2.6 si NE2 ≤ 1000 la cadena puede reemplazarse por cable de poliamida o acero (tramo de cadena ~9 m o hasta el ancla estibada, carga de rotura ≥ 30 kN, diámetro ≥ 15 mm, protección contra la abrasión). Nota: la navegación de la lancha de prácticos incluye mar abierto/Río de la Plata exterior: **¿aplica 2.2 (≤ 10 millas) o la Parte C 1/NE1?** [NV: decidir con la alumna/PNA].
- **Tabla C4 (NE2)** [V-web-parafraseo; columnas posiblemente mal asignadas; interpolación entre numerales salvo diámetro de cadena que toma el numeral superior; mínimo 2 cabos de amarre]:

| NE2 | Anclas (n) | Ancla articulada [kg] | Ancla APA (alto poder de agarre) [kg] | Cadena [m] | Diám. cadena sin/con contrete [mm] | Long. cabos [m] | Cable de remolque, carga de rotura [kN] | Cabo de amarre, carga de rotura [kN] |
|---|---|---|---|---|---|---|---|---|
| 500 | 2 | 27 | 20 | 55 | 8 / - | 55 | 24,9 | 16,9 |
| 600 | 2 | 32 | 23 | 55 | 8 / - | 55 | 28,9 | 17,9 |
| 700 | 2 | 36 | 27 | 55 | 9 / - | 55 | 33,9 | 18,4 |
| 800 | 2 | 41 | 30 | 80 | 9 / - | 65 | 38,8 | 18,9 |
| 1000 | 2 | 50 | 37 | 110 | 11,2 / 11 | 65 | 46,8 | 19,9 |
| 1200 | 2 | 65 | 48 | 130 | 11,2 / 11 | 65 | 55,8 | 21,9 |
| 1600 | 2 | 90 | 68 | 170 | 12,5 / 12,5 | 75 | 70,7 | 25,9 |
| 2000 | 2 | 125 | 95 | 190 | 14 / 14 | 80 | 84,7 | 29,9 |
| 2400 | 2 | 160 | 120 | 210 | 18 / 14 | 90 | 96,6 | 33,9 |
(las filas 1400 y 1800 que devolvió la herramienta eran interpoladas por ella: **no usar**). El rango de la tabla es NE2 = 200-5500. **Valores a confirmar con el PDF antes de adoptar.**
- **Parte A 3 (disposiciones generales)**: 3.1 molinete en general; 3.2 anclas listas para arriar por gravedad al soltar el freno; 3.3 frenos eficaces, el molinete debe poder izar cualquiera de las dos líneas; 3.4 cada línea con boza y estopor; 3.5 inboard de la cadena sujeto con dispositivo de zafada rápida **fuera de la caja de cadenas**; 3.6 caja de cadenas separando cada línea, límites estancos si el inundamiento reduce flotabilidad, achique; 3.7 bitas, cornamusas, pasacabos para amarre/remolque.
- **Parte B 1 (anclas)**: tipos: articulada sin cepo, con cepo, APA (1.1.1); tolerancia ±7 % por ancla con total ≥ requerido (1.1.2); cabeza del ancla sin cepo ≥ 60 % de la masa total (1.1.3); **APA: masa ≥ 75 % de la requerida para articulada** y ensayo con agarre ≥ 2x (1.1.5); ensayos de prueba si ancla > 75 kg o APA > 56 kg (1.3); Tabla B1: cargas de prueba (50 kg -> 23,2 kN?; 75 kg -> 32,4; 100 kg -> 39,1 [unidades NV]).
- **Parte B 3 (molinetes)**: barbotín con ≥ 5 muescas por línea; si diám. de cadena < 26 mm, freno y embrague en una sola línea (3.1.2); **estopor entre molinete y escobén** (3.1.3); fuerza de izado 30 min a 9 m/min: grado 1: 38,8·Dc², grado 2: 41,7·Dc², grado 3: 46,6·Dc² (Dc = diámetro de cadena [mm] -> resultado en N [NV unidades]) (3.1.4); freno resiste 45 % de la carga de rotura de la cadena (3.1.5); ancla < 30 kg puede ir sin maquinaria (3.1.7); ensayo a bordo a 9 m/min con 3 largos (82,5 m) sumergidos (3.3).
- **Parte B 4.1.5**: **mín. 2 bitas a proa y 2 a popa**, altura suficiente para 4 vueltas de cabo. Fibras sintéticas: k = 1,2 (PE/PP), 1,4 (poliéster), 1,6 (poliamida); diám. mínimo de fibra 20 mm (4.1.2, 4.1.4) [V-web-parafraseo].
- No exige tercer ancla (Tablas C1, C2, C4: 2 anclas).

## 2. ABS Rules for Building and Classing High-Speed Craft, 2013, Part 3 Cap. 5 Sec. 1 "Anchoring, Mooring and Towing Equipment" (V-local, `contexto/texto/ABS_HSC_estructura.txt` líneas 9898-10760; páginas impresas 212-230)
- **3.1 Número de equipo (monocasco) (p. 212-213)**: **EN = k·Δ^(2/3) + m·(B·a + Σ b·h) + n·A**, con (SI) k = 1,0; m = 2; n = 0,1. Δ desplazamiento de trazado a flotación de verano [t]; B manga de trazado [m]; a francobordo desde flotación en rosca a media eslora [m]; h altura en crujía de cada piso de casetas con ancho > B/4 [m]; b ancho de la mayor caseta de cada piso [m]; A área de perfil [m²] del casco, superestructura y casetas sobre la flotación de verano dentro de L (casetas con ancho ≤ 0,25 B pueden excluirse; amuradas/pantallas > 1,5 m se consideran casetas). Fig. 1A (alturas efectivas).
- **5 Equipo (p. 214)**: según Tabla 1; **5.1** el Apéndice 3-5-A1 puede usarse en vez de la Tabla 1 para el ancla (con un ancla, la cadena es la mitad); **5.3 cable de acero** en vez de cadena: resistencia ≥ cadena grado 1 y longitud ≥ 1,5 veces la reemplazada, con 12,5 m de cadena (o hasta el molinete) entre cable y ancla; **5.5 cabo sintético** en vez de cadena si L < 54 m: cadena ≥ distancia molinete-ancla estibada y ≥ 0,2 L; cabo ≥ 1,5 veces la cadena requerida; resistencia ≥ cadena grado 1; poliamida (no polipropileno); si hay HHP/SHHP la combinación debe ser adecuada al agarre verificado.
- **9 Tipos de ancla (p. 215)**: en general sin cepo; cabeza ≥ 3/5 del total; **HHP (agarre ≥ 2x): reducción de masa 25 %**; **SHHP (agarre ≥ 4x): 50 %** (probado según 2-2-1).
- **11.5 Craft < 61 m (p. 219)**: se acepta molinete con certificado de fabricante diseñado para la carga de rotura de la cadena; **si el ancla requerida pesa < 38,5 kg (85 lb) no se exige molinete**.
- **11.3 Soporte del molinete (p. 216-218)**: cargas de operación en la dirección de la cadena: **45 % de la carga de rotura B.S. (con estopor no unido al molinete), 80 % B.S. (estopor unido o sin estopor)**; tensiones ≤ fluencia; cargas de mar: presión **200 kN/m²** normal al eje (hacia proa) y **150 kN/m²** paralela al eje (por f = 1 + B/H ≤ 2,5 de área proyectada); pernos coeficiente de seguridad ≥ 2,0 sobre prueba; estructura: flexión ≤ 85 % y corte ≤ 60 % de la fluencia. Coeficiente de fricción 0,5.
- **15 Escobenes (p. 219)**: bordes redondeados, mínimo ángulo, soldados a doblantes, prueba de manguera ≥ 2,06 bar; chapas dobles y refuerzo contra uñas del ancla (p. 105, 3-2-5/1.17).
- **17 Cabos de remolque y amarre (p. 219-220)**: no exigidos para clasificación, valores de guía en Tabla 2. Si A/EN > 0,9 se aumenta el número de estachas (+1 hasta 1,1; +2 hasta 1,2; +3 > 1,2).
- **19 Bitas, guías, gateras (p. 220-221)**: guía (ISO 3913), SWL ≤ 80 % de la carga de diseño; marcar el SWL en cada pieza; plano de remolque y amarre con ubicación, tipo, SWL, uso.
- **Tabla 1 (SI, p. 222-223)** Equipo para buques de navegación oceánica autopropulsados (2 anclas sin cepo, cadena con contrete; "número intermedio -> usar el numeral inferior"):

| Numeral | EN | n anclas | Masa por ancla [kg] | Cadena total [m] | Ø grado 1 [mm] | Ø grado 2 [mm] | Ø grado 3 [mm] |
|---|---|---|---|---|---|---|---|
| UA1 | 30 | 2 | 75 | 192,5 | 12,5 | - | - |
| UA2 | 40 | 2 | 100 | 192,5 | 12,5 | - | - |
| UA3 | 50 | 2 | 120 | 192,5 | 12,5 | - | - |
| UA4 | 60 | 2 | 140 | 192,5 | 12,5 | - | - |
| UA5 | 70 | 2 | 160 | 220 | 14 | 12,5 | - |
| UA6 | 80 | 2 | 180 | 220 | 14 | 12,5 | - |
| UA7 | 90 | 2 | 210 | 220 | 16 | 14 | - |
| UA8 | 100 | 2 | 240 | 220 | 16 | 14 | - |
| UA9 | 110 | 2 | 270 | 247,5 | 17,5 | 16 | - |
| UA10 | 120 | 2 | 300 | 247,5 | 17,5 | 16 | - |
| UA11 | 130 | 2 | 340 | 275 | 19 | 16 | - |
| UA12 | 140 | 2 | 390 | 275 | 20,5 | 17,5 | - |
| U6 | 150 | 2 | 480 | 275 | 22 | 19 | - |
| U7 | 175 | 2 | 570 | 302,5 | 24 | 20,5 | - |
(filas U8 en adelante: ver archivo; hay tabla en unidades US). **La tabla no tiene filas para EN < 30.**
- **Tabla 2 (cabos de remolque y estachas, p. 226-227)**: empieza en U6 (EN 150): remolque 180 m / 98,0 kN; 3 estachas de 120 m / 54,0 kN. **Para EN < 150 la tabla no da valores** [NV: usar Ord. 7/94 Tabla C4 o criterio del 4.6 del HSC]. El texto no trae la fila U7... salvo U7: 180 m / 112,0 kN; 3 estachas 120 m / 59,0 kN.
- **Apéndice 3-5-A1 (p. 230)**: método alternativo: un ancla mínimo con **poder de agarre HP = 0,0195·A·Vw² + 0,114·Δ·L·Vc^1,825 + 7,74·Np·Ap·Vc² [kg]** (A área frontal sobre flotación [m²]; Vw viento ≥ 50 kn; Δ [t]; L [m]; Vc corriente ≥ 3 kn; Np nº de hélices; Ap área de una hélice [m²]), certificado por el fabricante, fondo intermedio entre fango y arena; cadena = la de la Tabla 1 (mitad si hay un solo ancla). **Atención: la fórmula tal como está impresa tiene unidades dudosas (Vc^1,825 y Δ·L); verificar con A3 antes de usar. Se usa como cota alternativa, no como valor adoptado.** [El texto extraído no permite verificar R²: es una fórmula de regla, no una regresión de proyecto.]
- Estimación de orden de magnitud (NO adoptar; A3 debe calcular con el arreglo real): con Δ = 34,4 t, B = 6,0 m y áreas del arreglo [EST: B·a ~ 6 m², Σb·h ~ 8 m², A ~ 50 m²] resulta EN ~ 40-45 -> UA2 (EN 40): 2 anclas de 100 kg y 192,5 m de cadena de 12,5 mm, reducibles 25 % (HHP: 75 kg) o 50 % (SHHP: 50 kg); con un solo ancla (HSC 6.1.1) y Ap. 5.1 la cadena baja a la mitad (~96 m). Comparar con el "ancla HHP ~60 kg + cadena 40 m" de C0 [EST]: **la cadena de 40 m queda muy por debajo de ABS (192,5 m / 96 m) y de la Ord. 7/94 (>= 110 m para NE2 1000)**, salvo que se adopte cable/sintético (ABS 5.3/5.5) o HSC 6 con justificación.

## 3. HSC Code 2000, cap. 6 "Fondeo, remolque y atraque" (V-local, `contexto/texto/Codigo_NGV_2000_HSC.txt` líneas 2802-2857; págs. 58-59)
- 6.1.1: la suposición primordial es que las naves de gran velocidad **solo necesitan un ancla para fines de emergencia**. 6.1.2: riesgos mínimos para quien opera. 6.1.3: bitas, norays, pasacabos, cornamusas y cáncamos fijados sin menoscabar la estanqueidad; cargas de proyecto y limitaciones direccionales en el manual de operaciones. **6.1.4: margen de resistencia ≥ 20 % por encima de la carga basada en la rotura mínima de la cadena o espía**.
- 6.2.1: **mínimo un ancla con cadena (o cadena y espía) y medios de recuperación**; medios seguros para soltar ancla y cadena. 6.2.2: espacio cerrado del equipo de recuperación seguro (acceso, pasarelas, iluminación, protección). **6.2.3: comunicaciones telefónicas bidireccionales entre el compartimiento de gobierno y quienes fondean**. 6.2.4: superficies de desgaste (escobenes) proyectadas contra daños/atasco; medios para asegurar el ancla. 6.2.5: proteger la estructura contra el ancla y la cadena.
- 6.3.1: medios para remolcar la nave en las peores condiciones previstas (eslinga si el cable se sujeta a más de un punto); 6.3.2 radio suficiente en pasacabos; **6.3.3 velocidad máxima de remolque en el manual**. 6.4: pasacabos, bitas y estachas "cuando sea necesario"; estiba protegida del viento.
- **El HSC no da tablas de número de equipo**: fija el mínimo (1 ancla) y el margen del 20 %; las dimensiones salen de ABS 3-5-1 o Ord. 7/94 (comparación a cargo de A3, tarea C4.1.1).

## 4. Ord. 4-17 (V-local, `contexto/texto/Ordenanza_4-17_PNA_Practicaje.txt`)
- **Agregado 3: "Amarre y Fondeo" = "SUPRIMIDO POR V.R. N° 3/01"** (l. 786-ss): la propia Ord. 4-17 no da lista de fondeo: remite a la Ord. 7/94. "Lucha contra incendio" = "DEROGADO POR ORDENANZA 03/05"; "Lucha contra inundación" = "DEROGADO POR ORD. 08/99".
- 4.4.1-4.4.4: cubierta de embarco continua y completa de proa a popa, **sin escalones, apéndices ni obstáculos** (4.4.2.1) -> molinete, bitas y escobén deben quedar fuera de los pasillos de embarco; pasillos ≥ 700 mm (4.4.2.3); pasamanos ≥ 900 mm de altura y ≤ 1,5 m del borde (4.4.3); sin borda; regala ≤ 150 mm (4.4.4).
- 4.7.3: defensas en todo el perímetro de popa si hay propulsores a popa del espejo.
