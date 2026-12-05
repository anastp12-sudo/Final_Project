# Características principales finales C0 (Opción B, LOA 21 m, puerto de asiento Bahía Blanca)

Generado por `calculos/agente3/c04_valores_finales.py` a partir de `casco_params.json`, `salida_c04/arreglo_general.json`, `cierre_trim_c04.json`, `tanques_c04_A3.csv` y `autonomia_c04.csv` (tanques y resistencia: módulos de Agente 4 importados). Ejes: x desde el espejo (+proa), y + estribor, z desde la línea base (quilla en x ≈ 10 m). Estado: propuesta del Agente 3, a ratificar por el Agente 4 (ver `decisiones_agente3.md` A3-30).

| Variable | Valor | Observación | Origen |
|---|---|---|---|
| **1. Dimensiones principales (casco.py, `casco_params.json`; Opción B)** |  |  |  |
| Eslora total LOA | 21,00 m | de x = −0,11 a x = 20,89 m | A3-11/A3-16 |
| Eslora en flotación Lw = Lpp | 19,50 m | Ppp = espejo en flotación (x = 0); Ppr = roda en flotación (x = 19,50 m) | A3-16 |
| Eslora de reglas | 19,58 m | 0,96 × L85 (flotación al 85 % D) | A3-16 |
| Manga de trazado B / BOA con cintón | 6,00 m / 6,55 m | cintón 0,275 m por banda | A3-11 |
| Manga de pantoque máx. b / manga en flotación bwl | 5,45 m / 5,285 m | b medio de pantoque 0–0,6 Lw: 5,15 m (Savitsky) | A3-19, A4-13 |
| Puntal D (cubierta en x = 9,75 m) | 2,45 m | cubierta 2,55 m en el espejo; 3,05 m en Ppr; sin borda (regala 100 mm) | A3-17 |
| Calado de casco T (flotación de diseño, mar 1,025) | 0,98 m | agua dulce 1,000: T = 0,991 m para Δ de diseño | A3-19 |
| Calado total con hélices (cota inferior de la hélice) | 1,15 m | hélice Ø 0,85 m con luz casco–pala 0,12 m | A3-30 |
| Francobordo en Ppr (media carga) | 2 095 mm | requerido 75·Lw + 230 = 1 692 mm | A3-20 |
| Deadrise β | 16° espejo / 19,1° en el CG / 20° media nave / 43° Ppr | pantoques duros, quilla elevada (rocker) 0,34 m en el espejo | A3-17, A3-30 |
| **2. Desplazamiento y coeficientes (T = 0,98 m, agua de mar 1,025, asiento 0, sin apéndices)** |  |  |  |
| Desplazamiento de diseño Δ (plena carga, residuos 0) | 34,81 t (salida) / 35,23 t (plena carga con residuos 100 %) | ∇ de casco = 34,03 m³ a T 0,98 m ⇒ Δ = 34,88 t (cierre ascendente A4: rosca + porte bruto) | A4-08/A4-14/A4-18 |
| Peso en rosca | 29,64 t | LCG 8,58 m (0,440 Lw), KG 1,82 m; aluminio naval (margen de rosca 15 %) | A4-07, A3-30 |
| Porte bruto en salida | 5,17 t | 11 personas + equipaje, víveres, 100 % consumibles (combustible 98 % de los tanques) | A4-14 |
| Coeficientes CB / CP / CM / CWP | 0,337 / 0,710 / 0,474 / 0,744 | sobre Lw y bwl | A3-30 (recalculado) |
| Superficie mojada estática / Am / Awp | 83,7 m² / 2,46 m² / 76,7 m² | sin espejo | A3-30 |
| Relaciones | Lw/∇^(1/3) = 6,02; Lw/bwl = 3,69; Lw/b = 3,58; v/√Lw = 4,76 (kn, m) | 4.3.1.1: > 4,2; 3 < Lw/b < 5; 4.3.3.1: > 4 | A3-20 |
| Régimen a 21 kn | Fn = 0,78; Fn∇ = 1,92; Cv = 1,52 | semiplaneo/planeo | A4-13 |
| **3. Hidrostáticas y estabilidad inicial (T = 0,98 m)** |  |  |  |
| LCB / LCF | 8,385 m (0,430 Lw) / 7,959 m (0,408 Lw) | desde el espejo; LCB ajustado de 0,415 a 0,430 Lw para cerrar el trimado | A3-30 |
| KB / BMt / KMt | 0,688 m / 3,980 m / 4,668 m |  | A3-30 |
| KG (salida / llegada) | 1,840 m / 1,864 m | KG/D = 0,76 | A4-18 recalc. |
| GMt sólido (salida / llegada) | 2,96 m / 2,62 m | con superficie libre: 2,96 / 2,61 m; alto: rolido rápido; C1 lo evalúa | A3-30 |
| TPC / MTC | 0,786 t/cm / 0,907 t·m/cm |  | A3-30 |
| **4. Centro de gravedad, trimado (módulo de tanques de A4 + arreglo de A3)** |  |  |  |
| LCG salida / plena carga / media / llegada operativa / llegada | 8,19 / 8,19 / 8,42 / 8,55 / 8,63 m | = 0,420 / 0,420 / 0,432 / 0,439 / 0,443 Lw | A3-30 |
| LCG − LCB (salida) | -0,21 m = -1,06 % Lw | asiento 8,0 cm por popa; T proa/popa 0,931 / 1,013 m | A3-30 |
| LCG − LCB (llegada operativa 25 % comb.) | 0,14 m = 0,72 % Lw | asiento 5,2 cm por proa | A3-30 |
| LCG − LCB (llegada, 10 % consumibles) | 0,21 m = 1,10 % Lw | asiento 7,8 cm por proa; T 0,946 m | A3-30 |
| **5. Resistencia, propulsión y combustible (Savitsky acotado, ηo 0,58, margen de servicio 15 %)** |  |  |  |
| Potencia efectiva PE a 21 kn / R total | 446 kW / 41,3 kN | R/Δ = 0,120; trimado dinámico τ = 4,04°; Lk/Lw = 1,00 (acotado) | A4-13, recalc. A3-30 |
| Rendimiento propulsivo ηD / ηS·ηG | 0,58 / 0,98·0,97 | ηo 0,58 (objetivo de hélice 0,62 en C2) | A4-07 |
| Potencia al freno P_B (calma) / con margen de servicio | 809 kW / 930 kW |  | A4-07 |
| MCR instalada | 2 × 519 kW = 1 038 kW | recalculado con el arreglo final: 1034 kW (−0,4 %): se mantiene; 21 kn al 90 % MCR ⇒ 23,1 kn | A4-10, A4-13, A3-30 |
| Motores / reductores | 2 × clase Scania DI13 / Volvo D16MH (~520 kW) + reductor angular (down-angle) clase ZF 665 [familia no verificada] | ejes a 8,5° (directo: 11,1°); hélices 5 palas Ø 0,85 m (tentativo C2) | A4-10, A3-30 |
| Velocidad de servicio / máxima (4.11) | 21 kn / 23,1 kn | ≥ 14 kn mínimo del Agregado 2 | A4-10 |
| Consumo a 21 kn | 11,1 L/MN (232 L/h) | P_B,serv 919 kW × sfoc 0,215 kg/kWh / 0,85 | A4-11, A3-30 |
| Combustible: tanques (geométrico / neto 98 % / útil) | 4362 L / 4146 L / 4083 L | 2 tanques integrales Al 5083 simétricos, x 2,5–5,0 m, |y| 1,95–3,20 m | A4-14, A4-16 |
| Combustible de proyecto (útil) | 4 083 L = 3,47 t | 300 MN a 21 kn + 20 % de reserva (especificación del armador, se mantiene) | A4-11, A3-23 |
| Autonomía a 21 kn | 369 MN totales; 300 MN + 20 % de reserva | BB–Recalada (~350 MN) a 21 kn consume el 95 % del útil | A3-30 |
| Autonomía a 15,5 kn (sfoc +5 % por carga parcial) | 390 MN totales / 325 MN con 20 % de reserva | 350 MN: 22,6 h, 3662 L, reserva 11 % | A3-30 (cota; Savitsky en borde de validez) |
| **6. Tanques y espacios (A4-14/A4-16 sobre arreglo de A3)** |  |  |  |
| Agua dulce | 200 L netos (210 L geom.) | x 11,20–12,00 m, y 0,90…1,80; LCG 11,60 m, VCG 0,67 m | A4-16 |
| Aguas negras | 120 L netos (126 L geom.) | x 10,30–11,10 m, y -1,80…-0,90; LCG 10,70 m, VCG 0,59 m | A4-16 |
| Aguas grises | 100 L netos (105 L geom.) | x 11,20–12,00 m, y -1,80…-0,90; LCG 11,59 m, VCG 0,58 m | A4-16 |
| Aceite limpio | 120 L netos (126 L geom.) | x 3,55–4,15 m, y -1,20…-0,40; LCG 3,85 m, VCG 1,03 m | A4-16 |
| Aceite sucio | 120 L netos (126 L geom.) | x 3,55–4,15 m, y 0,40…1,20; LCG 3,85 m, VCG 1,03 m | A4-16 |
| Sentinas y lodos | 100 L netos (105 L geom.) | x 8,80–9,40 m, y -0,40…0,40; LCG 9,10 m, VCG 0,22 m | A4-16 |
| Mamparos estancos | BH1 x = 2,0; BH2 5,5; BH3 10,0; BH4 14,0; BH5 (colisión) 18,0 m | cuadernas cada 0,5 m (#n en x = 0,5 n) | A3-25 |
| Cabina/timonera | x 7,5–13,0 m, piso z = 2,95 m (R-06), h libre 2,00 m | 11 butacas 450 × 620 mm, paso 1,02 m; pasillo central = puertas = 0,70 m | A3-26, A3-30 |
| Alojamiento (A3-35) | 2 cuchetas 2,00 × 0,75 m (ER/BR) en E4, x 10,2–12,2 m, colchón z 1,10 m; pasillo central 1,10 m, piso z 0,38 m (h libre ≥ 2,00 m) | escalera a cabina (63°) + escotilla de escape 0,60 × 0,60 m a cubierta; ventilación forzada 223 m³/h; no hay motores ni combustible debajo (4.8.3) | A3-35 |
| Toilette y cocina (A3-35) | toilette 0,95 × 1,00 m (inodoro marino + lavamanos, babor) y cocina 0,95 × 1,00 m (anafe eléctrico 2 × 1,2 kW, pileta, heladera 60 L, estribor) en el vestíbulo de cabina | Ord. 4.6.3; sin gas a bordo | A3-35 |
| Sala de máquinas / local de auxiliares | E3 x 5,5–10,0 m (motores x 6,0–8,5 m, y = ±1,10 m, pasillo 1,1 m); E2 x 2,0–5,5 m | baterías fuera de E3 (4.9.7) | A3-25, A3-30 |
| Tripulación / pasajeros | 11 personas: 8 prácticos + 3 tripulantes | 75 kg + 20/10 kg de equipaje | A4-01 |
| **7. Reservas y riesgos abiertos** |  |  |  |
| Cobertura de hélice (flotación − punta superior) | 0,30 m = 0,35 D | riesgo de ventilación a alta carga: C2 (túnel, mayor inmersión) | A3-30 |
| Eje: salida por el fondo | x = 3,79 m | tramo expuesto ≈ 2,5 m con soporte en x = 2,4 m | A3-30 |

## Supuestos y límites
- [EST] = estimación de ingeniería a confirmar con fabricantes (dimensiones del conjunto motor + reductor angular, descenso del eje de salida 0,22 m, altura del cigüeñal sobre el cárter 0,55 m, densidad del gasoil 0,85 t/m³, permeabilidades).
- Resistencia: Savitsky acotado (Lk = Lw) con geometría real (b 5,15 m, β 19,1°, rocker); es el método de diseño, con Mercier–Savitsky como cota alta (A4-09). Incertidumbre ±20–30 %.
- GMt alto (≈ 3,0 m sólido): resultado preliminar; la estabilidad completa (superficie libre, criterio aplicable) es de C1.
- Distancias de Bahía Blanca estimadas (A3-23); sin carta del SHN en `fuentes/`.
