# Características principales finales C0 (Opción B, LOA 21 m, puerto de asiento Bahía Blanca)

Generado por `calculos/agente3/c04_valores_finales.py` a partir de `casco_params.json`, `salida_c04/arreglo_general.json`, `cierre_trim_c04.json`, `tanques_c04_A3.csv` y `autonomia_c04.csv`; **Δ, LCG, KG, calados, GMt, potencia y combustible provienen del cierre v11 (FINAL C0) de A4 (`calculos/agente4/cierre_v11/salida/cierre_v11.txt`, A4-72, modo SUMA, con vidrio 12+12; es la única tabla vigente), leído por el script**. Ejes: x desde el espejo (+proa), y + estribor, z desde la línea base (quilla en x ≈ 10 m). **Versión v11** (supera v1–v10). Estado: acordada con el Agente 4 (A3-84…88, A3-96…100 / A4-69…75: casco 12,5 t, 2 × 551 kW [NV], caja motor-reductor subida 0,08 m, correcciones de circulación v11), con las condiciones de mantenimiento de A4-60 (parche de cubierta, paneles de E4, lado de servicio de motores hacia crujía).

| Variable | Valor | Observación | Origen |
|---|---|---|---|
| **1. Dimensiones principales (casco.py, `casco_params.json`; Opción B)** |  |  |  |
| Eslora total LOA | 21,00 m | de x = −0,11 a x = 20,89 m | A3-11/A3-16 |
| Eslora en flotación Lw = Lpp | 19,50 m | Ppp = espejo en flotación (x = 0); Ppr = roda en flotación (x = 19,50 m) | A3-16 |
| Eslora de reglas | 19,58 m | 0,96 × L85 (flotación al 85 % D) | A3-16 |
| Manga de trazado B / BOA con cintón | 6,00 m / 6,55 m | cintón 0,275 m por banda | A3-11 |
| Manga de pantoque máx. b / manga en flotación bwl | 5,45 m / 5,285 m | b medio de pantoque 0–0,6 Lw: 5,15 m (Savitsky) | A3-19, A4-13 |
| Puntal D (cubierta en x = 9,75 m) | 2,45 m | cubierta 2,55 m en el espejo; 3,05 m en Ppr; sin borda (regala 100 mm) | A3-17 |
| Calado de casco T (flotación de diseño, mar 1,025) | 0,98 m (referencia hidrostática) / 0,970 m (T en Lw/2, plena carga v11) | T de diseño = calado en Lw/2 con asiento (A4-33); Tpp/Tpr plena carga 1,005 / 0,935 m; agua dulce 1,000: T = 0,991 m | A3-19, A4-33 |
| Calado navegacional (flotación local en la hélice − punta inferior) | 1,316 m (plena carga trimada; estático 0,98 m: 1,28 m) | hélice Ø 0,90 m, 5 palas, ≈ 850 rpm, huelgo punta–casco 3D 0,18 m = 0,20 D (Gerr F19); hub z 0,152 m (A3-59/A4-42, antes 0,215 m con 0,123 m = 0,137 D); < 1,4 m del BWB | A3-48, A4-32/33 |
| Francobordo en Ppr (media carga) | 2 095 mm | requerido 75·Lw + 230 = 1 692 mm | A3-20 |
| Deadrise β | 16° espejo / 19,1° en el CG / 20° media nave / 43° Ppr | pantoques duros, quilla elevada (rocker) 0,34 m en el espejo | A3-17, A3-30 |
| **2. Desplazamiento y coeficientes (T = 0,98 m, agua de mar 1,025, asiento 0, sin apéndices)** |  |  |  |
| Desplazamiento Δ (plena carga / salida / llegada 10 %) | 34,58 / 34,15 / 30,91 t | cierre v11 de A4 (modo SUMA, casco 12,5 t, con vidrio 12+12); ∇ de casco = 34,03 m³ a T 0,98 m ⇒ 34,88 t sin asiento | A4-27/28/36/59/72 (v11) |
| Peso en rosca / margen de diseño | 28,78 t / 3,75 t (15 %) | rosca sin margen 24,95 t (casco Al 12,5 t, banda 10,9–14,3 t [EST]; v9: 14,33 t) que incluye habilitación nueva y A3-41 0,881 t (14 ítems), electricidad 0,100 t y parabrisas 12+12 0,30 t, sumados ANTES del margen (modo SUMA, A4-59/69) más 15 ajustes de circulación v11 (+0,077 t, A3-98; con margen +0,089 t, A4-72); aluminio naval | A4-07, A4-72 (v11) |
| Porte bruto (salida / plena carga) | 5,37 t / 5,80 t | 11 personas + equipaje, víveres, 100 % consumibles (combustible 98 % de los tanques) | A4-14, A4-36 |
| Coeficientes CB / CP / CM / CWP | 0,337 / 0,710 / 0,474 / 0,744 | sobre Lw y bwl | A3-30 (recalculado) |
| Superficie mojada estática / Am / Awp | 83,7 m² / 2,46 m² / 76,7 m² | sin espejo | A3-30 |
| Relaciones | Lw/∇^(1/3) = 6,02; Lw/bwl = 3,69; Lw/b = 3,58; v/√Lw = 4,76 (kn, m) | 4.3.1.1: > 4,2; 3 < Lw/b < 5; 4.3.3.1: > 4 | A3-20 |
| Régimen a 21 kn | Fn = 0,78; Fn∇ = 1,92; Cv = 1,52 | semiplaneo/planeo | A4-13 |
| **3. Hidrostáticas y estabilidad inicial (T = 0,98 m)** |  |  |  |
| LCB / LCF | 8,385 m (0,430 Lw) / 7,959 m (0,408 Lw) | desde el espejo; LCB ajustado de 0,415 a 0,430 Lw para cerrar el trimado | A3-30 |
| KB / BMt / KMt | 0,688 m / 3,980 m / 4,668 m |  | A3-30 |
| KG (plena carga / salida / llegada) | 1,874 / 1,890 / 1,929 m | KG/D = 0,76 | A4-72 (v11) |
| GMt sólido sin / con asiento (plena carga · salida · llegada) | 2,78 / 2,90 · 2,75 / 2,89 · 2,66 / 2,50 m | con superficie libre ≈ igual (llegada 2,50 m); alto: rolido rápido; C1 lo evalúa | A4-72 (v11) |
| TPC / MTC | 0,786 t/cm / 0,907 t·m/cm |  | A3-30 |
| **4. Centro de gravedad, trimado (módulo de tanques de A4 + arreglo de A3)** |  |  |  |
| LCG plena carga / salida / llegada | 8,220 / 8,213 / 8,691 m | = 0,4215 / 0,4212 / 0,4457 Lw | A4-72 (v11) |
| LCG − LCB (plena carga / salida) | -0,17 m = -0,89 % Lw / -0,19 m = -0,96 % Lw | asiento 7,0 / 7,5 cm por popa; T proa/popa (salida) 0,927 / 1,002 m | A4-72 (v11) |
| LCG − LCB (llegada, 10 % consumibles) | 0,26 m = 1,35 % Lw | asiento 8,8 cm por proa; T 0,936 m | A4-72 (v11) |
| **5. Resistencia, propulsión y combustible (Savitsky acotado, ηo 0,58, margen de servicio 15 %)** |  |  |  |
| Potencia efectiva PE a 21 kn / R total | 437 kW / 40,5 kN | R/Δ = 0,119; trimado dinámico τ = 4,00°; Lk/Lw = 1,00 (acotado) | A4-13, recalc. A3-30 |
| Rendimiento propulsivo ηD / ηS·ηG | 0,58 / 0,98·0,97 | ηo 0,58 (objetivo de hélice 0,62 en C2) | A4-07 |
| Potencia al freno P_B (calma) / con margen de servicio | 793 kW / 912 kW |  | A4-07 |
| MCR instalada | 2 × 551 kW = 1 102 kW [rating NV: confirmar con fabricante] | MCR requerida v11 (casco 12,5 t) con ηo 0,58: 1 015 kW (instalada +8,6 %); ηo 0,55: 1 070 kW; ηo 0,62: 950 kW; banda 0,86–1,14 MW; casco 12,5 t + rosca +10 %: 1 101 kW (−0,1 %). No cubre 14,3 t + ηo 0,55 (1 138 kW) ni 14,33 t + rosca +10 % (1 177 kW): C2 decide con el diagrama de la hélice | A4-69 (v10) |
| Motores / reductores | 2 × clase Scania DI13 / Volvo D16MH (551 kW [rating NV]) + reductor angular (down-angle) clase ZF 665 [familia no verificada] | motores y= ±1,10 m (se mantienen: A3-48); ejes a 7,8° (directo: 11,1°; A3-59: motores 0,5 m a proa; A3-88: caja motor-reductor subida 0,08 m (base z 0,70; huelgo con el forro 0,13 m en el carter y 0,14 m en la esquina |y| 1,65) y descenso 0,38 m [EST/NV: confirmar con ZF; con 0,30 m: ε 8,7°, ψ +0,5°, −0,2 % ηo]); ángulo eje–flujo ≈ 13,8° (A4-30; elev. + trimado dinámico 4,1° + divergencia en planta 7,1°); hélices 5 palas Ø 0,90 m, ≈ 850 rpm (A4-30) | A4-10, A3-48 |
| Velocidad de servicio / al 90 % MCR (4.11) | 21 kn / 24,4 kn calma, 22,2 kn con +15 % de mar (ηo 0,58) | ≥ 14 kn mínimo del Agregado 2; ηo 0,55: 23,5 / 21,4 kn; ηo 0,62: 25,4 / 23,2 kn (4.11 ✓ aun con el peor ηo) | A4-72 (v11) |
| Consumo de diseño a 21 kn | 11,00 L/MN (231 L/h) | P_B,serv 914 kW (83 % de 1 102 kW) × sfoc 0,215 kg/kWh / 0,85; consumo esperado 8,53 L/MN (179 L/h, ηo 0,62, sfoc 0,205) | A4-35/72 (v11) |
| Combustible: tanques (geométrico / neto 98 % / útil) | 4610 L / 4382 L / 4315 L | 2 tanques integrales Al 5083 simétricos, x 2,5–5,15 m (v11, sin cambio de tanque; A3-77/A4-53; cofferdam 0,35 m a BH2 [EST]), |y| 1,87–3,20 m, tapa z 1,857 (hueco 0,52 m a viga) | A4-14, A4-38, A4-44, A4-53 (v9: 4 315 L); A3-77; tanques_c04_A3.csv regenerado |
| Combustible de proyecto (útil) | 4 315 L = 3,67 t (sin cambio en v11: A4-53/59/69/72) | 300 MN a 21 kn + 20 % de reserva: reserva real 30,7 % con consumo de diseño 11,00 L/MN (necesario 3 961 L; calculos/agente4/cierre_v11/salida/cierre_v11.txt; v10: 31,1 % con 10,97 L/MN); casco 10,9–14,3 t: 38–23 %; 12,5 t + rosca +10 %: 20,5 %; 14,33 t + rosca +10 %: 12,8 % (incumple 20 %, caso extremo); con parabrisas 12+12 (+0,30 t) y SIN spray rails (A3-79/A4-53); con rails (+0,85 kN) bajaría a ~28 %; centroide x 3,84, z 1,40 (A3-77) | A4-35/38/53/72 (v11); A3-77/79 |
| Autonomía a 21 kn | 392 MN totales; 327 MN con reserva 20 % | BB–Recalada (~350 MN) a 21 kn consume el 89 % del útil (reserva 12 %); con el consumo esperado (8,53 L/MN) la reserva es 45 % | A4-35/38/72 (v11) |
| Autonomía a 15,5 kn (sfoc +5 % por carga parcial) | 416 MN totales / 346 MN con 20 % de reserva (10,38 L/MN) | recalculado con Δ/LCG/KG v11 y 4 315 L (c04_autonomia.py = A4-39); orientativa (±20–30 %, Savitsky con Cv < 1,2) | A3-30 (cota; Savitsky en borde de validez) |
| **6. Tanques y espacios (A4-14/A4-16 sobre arreglo de A3)** |  |  |  |
| Agua dulce | 200 L netos (210 L geom.) | x 11,20–12,00 m, y 0,90…1,80; LCG 11,60 m, VCG 0,67 m | A4-16 |
| Aguas negras | 120 L netos (126 L geom.) | x 11,20–12,00 m, y -1,80…-0,90; LCG 11,59 m, VCG 0,60 m | A4-16 |
| Aguas grises | 100 L netos (105 L geom.) | x 10,30–11,10 m, y -1,80…-0,90; LCG 10,70 m, VCG 0,57 m | A4-16 |
| Aceite limpio | 120 L netos (126 L geom.) | x 3,55–4,15 m, y -1,20…-0,40; LCG 3,85 m, VCG 1,03 m | A4-16 |
| Aceite sucio | 120 L netos (126 L geom.) | x 3,55–4,15 m, y 0,40…1,20; LCG 3,85 m, VCG 1,03 m | A4-16 |
| Sentinas y lodos | 100 L netos (105 L geom.) | x 8,80–9,40 m, y -0,40…0,40; LCG 9,10 m, VCG 0,22 m | A4-16 |
| Mamparos estancos | BH1 x = 2,0; BH2 5,5; BH3 10,0; BH4 14,0; BH5 (colisión) 18,0 m | cuadernas cada 0,5 m (#n en x = 0,5 n) | A3-25 |
| Cabina/timonera | x 7,5–13,0 m, piso z = 2,95 m (R-06), h libre 2,00 m | 11 butacas 450 × 620 mm, paso 1,02 m; pasillo central = puertas = 0,70 m | A3-26, A3-30 |
| Alojamiento (A3-35) | 2 cuchetas 2,00 × 0,75 m (ER/BR) en E4, x 10,2–12,2 m, colchón z 1,10 m; pasillo central 1,10 m, piso z 0,36 m (h libre neta mínima 2,001 m en x 10,0, margen +21 mm sobre 1,98 m) | escalera a cabina (63°) + escotilla de escape 0,70 × 0,70 m a cubierta; ventilación forzada 223 m³/h; no hay motores ni combustible debajo (4.8.3) | A3-35, A3-48 (obs. 2 de A7) |
| Toilette y cocina (A3-35) | toilette 0,95 × 1,00 m (inodoro marino + lavamanos, babor) y cocina 0,95 × 1,00 m (anafe eléctrico 2 × 1,2 kW, pileta, heladera 60 L, estribor) en el vestíbulo de cabina | Ord. 4.6.3; sin gas a bordo | A3-35 |
| Sala de máquinas / local de auxiliares | E3 x 5,5–10,0 m (motores x 6,5–9,0 m (A3-59), y = ±1,10 m, pasillo 1,1 m, 1,00 m a BH2 y a BH3); E2 x 2,0–5,5 m | baterías fuera de E3 (4.9.7) | A3-25, A3-30 |
| Tripulación / pasajeros | 11 personas: 8 prácticos + 3 tripulantes | 75 kg + 20/10 kg de equipaje | A4-01 |
| **7. Reservas y riesgos abiertos** |  |  |  |
| Mantenimiento E3 (A3-83 / A4-60.1, .3) | parche de cubierta abulonado y sellado 2,20 × 1,30 m sobre cada motor (x 5,30–7,50) + 2 cáncamos SWL ≥ 2 t por línea; extracción por partes (eje en BH2, reductor, motor, 2 pasadas); lado de servicio de ambos motores hacia crujía; ESC_SM sin escala a 60° (10 peldaños a ~63°), vía de escape y no puesto de servicio | +0,06 t [EST] absorbidos en el margen 15 %; viga/cuaderna de BH2 desmontable en el parche = C3 [NV]; plano del fabricante (lado de servicio, longitud del motor sin reductor, masas por pieza) = [NV] | A3-83, A4-60 |
| Mantenimiento E4 (A3-83 / A4-60.2) | hueco 0,05 m sobre TAD/TAN/TAG aceptado con: conexiones y boca en la cara del pasillo (ninguna en la tapa), panel desmontable ≥ 0,60 × 0,60 m en la base de cada cucheta sobre cada tanque, ropa de cama no fija sobre el panel | tanque entero sale acostado por el faldón del pasillo (alto libre ≈ 0,64 m); tanques de PE rotomoldeado, dimensiones [EST] | A3-83, A4-60 |
| Vidrio del parabrisas (A3-78 / A4-55) | laminado 12+12 mm + PVB 1,52 mm, +0,30 t en x 12,9, z 4,4 (incluido en el cierre v11) | sin spray rails | A3-78/79, A4-55/59 |
| Cobertura de hélice (flotación − punta superior) | 0,38 m = 0,42 D (T 0,98 sin asiento); ≈ 0,42 m = 0,46 D con flotación trimada (x 1,3; A4-42) | se adopta sin túnel (A4-32, A3-48): con T20 baja a 0,07 D; la cavitación casi no depende de la inmersión (−3,4 % en p₀) | A3-48, A4-32 |
| Eje: salida por el fondo | x = 4,50 m | tramo expuesto ≈ 2,5 m con soporte en x = 2,4 m | A3-30 |

## Supuestos y límites
- [EST] = estimación de ingeniería a confirmar con fabricantes (dimensiones del conjunto motor + reductor angular, descenso del eje de salida 0,38 m (A3-88; v9: 0,30 m; v7: 0,22 m), rating 551 kW por motor, peso del casco 12,5 t [EST P y omisiones; NV hasta ISO 12215-5/12216 en C3], altura del cigüeñal sobre el cárter 0,55 m, densidad del gasoil 0,85 t/m³, permeabilidades).
- Resistencia: Savitsky acotado (Lk = Lw) con geometría real (b 5,15 m, β 19,1°, rocker); es el método de diseño, con Mercier–Savitsky como cota alta (A4-09). Incertidumbre ±20–30 %.
- GMt alto (≈ 2,8 m sólido): resultado preliminar; la estabilidad completa (superficie libre, criterio aplicable) es de C1.
- Distancias de Bahía Blanca estimadas (A3-23); sin carta del SHN en `fuentes/`.
- A3-100 (cambios mínimos tras A7/A4-73, sobre la v11): TAB x 2,64–3,45 m (antes 3,54); TAN 0,85 m de largo en x 11,35–12,20 m; abertura de ESC_ALOJ hasta x 12,20; asas y estribos exteriores de las ventanas de escape (+0,012 t [EST]). Efecto sobre la tabla: Δ +0,014 t (0,04 %), LCG +0,002 m, KG +0,0006 m, T +0,0002 m (`salida_c04/cierre_v12_A3.txt`): no cambia ninguna cifra de esta tabla al número de decimales mostrado; A4 los incorpora en C3.
