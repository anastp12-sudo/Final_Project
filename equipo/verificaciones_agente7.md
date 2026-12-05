# Verificaciones independientes (dueño: Agente 7 – Verificador)

## Etapa C0 (lancha 21 m, aluminio) – verificación sobre "Valores canónicos C0 v5 (FINAL)" (A4-27/28) y offsets de A3 (2026-12-05)
Scripts propios (sin importar módulos de A3/A4), en `calculos/agente7/`: `v1_hidrostaticas.py` (integra `offsets_semimangas.csv`: secciones por interpolación lineal en z, Simpson en x sobre 0–19,5 m, sin espejo inclinado), `v2_pesos.py` (rearma rosca y porte desde `arreglo_general.json` + `tanques_c04_A3.csv`), `v3_potencia.py` (Savitsky 1964 propio, ITTC-57 + C_A 0,0004, apéndices 12 % de R casco, aire Cd 0,8, η_S 0,98, η_G 0,97, margen 15 %, sfoc 0,215, ρ gasoil 0,85: declarados por A4 en `potencia.py`/`cierre_v5.py`), `v4_normativa.py` (Ord. 4-17 y muestreo del arreglo). Tolerancias: hidrostáticas ±1 %, pesos ±0,5 %, potencia ±5 %.

| ID | Magnitud | Valor A3/A4 | Valor verificado | Diferencia % | Tolerancia | Estado | Acción y destinatario |
|---|---|---|---|---|---|---|---|
| C0-H01 | ∇ a T 0,98 m | 34,033 m³ | 34,056 m³ | +0,07 | ±1 % | OK | – |
| C0-H02 | Δ mar 1,025 / agua dulce 1,000 | 34,884 / 34,03 t | 34,907 / 34,056 t | +0,07 / +0,08 | ±1 % | OK | – |
| C0-H03 | LCB / LCF (desde espejo) | 8,385 / 7,959 m | 8,380 / 7,959 m | −0,05 / 0,00 | ±1 % | OK | – |
| C0-H04 | KB / BMt / KMt | 0,688 / 3,980 / 4,668 m | 0,688 / 3,979 / 4,667 m | 0,0 / −0,04 / −0,03 | ±1 % | OK | – |
| C0-H05 | Awp / CB / CP / CWP | 76,69 m² / 0,337 / 0,710 / 0,744 | 76,69 / 0,3375 / 0,7098 / 0,7448 | 0,0 / +0,15 / −0,08 / +0,10 | ±1 % | OK | – |
| C0-H06 | Am / bwl / TPC / MTC | 2,457 m² / 5,285 m / 0,786 / 0,907 | 2,461 / 5,281 / 0,786 / 0,907 | +0,16 / −0,08 / 0 / 0 | ±1 % | OK | – |
| C0-H07 | T de equilibrio plena carga (Δ 35,80 t) | 0,985 m (a Lw/2, con asiento) | 0,991 m (calado medio en LCF, sin asiento) | +0,6 (6 mm) | ±1 % | OK (no es discrepancia: distinta definición de T) | A4/A5: en el informe aclarar que 0,985 m es calado a Lw/2 con asiento 7,7 cm (medio en LCF ≈ 0,991 m) |
| C0-P01 | Rosca (margen 15 % sobre 26,264 t = 3,940 t) | 30,204 t | 30,204 t | 0,00 | ±0,5 % | OK | – |
| C0-P02 | Porte bruto plena / salida | 5,60 / 5,17 t | 5,595 / 5,171 t | −0,09 / +0,02 | ±0,5 % | OK | – |
| C0-P03 | Δ plena / salida / llegada 10 % | 35,80 / 35,38 / 32,31 t | 35,799 / 35,375 / 32,306 t | 0,00 / −0,01 / −0,01 | ±0,5 % | OK | – |
| C0-P04 | LCG plena / salida / llegada | 8,189 / 8,182 / 8,619 m | 8,190 / 8,182 / 8,618 m | ≤ 0,01 | ±0,5 % | OK | – |
| C0-P05 | KG plena / salida / llegada | 1,821 / 1,836 / 1,859 m | 1,822 / 1,837 / 1,856 m (llegada: llenado parcial de tanques aproximado) | +0,05 / +0,05 / −0,16 | ±0,5 % | OK | – |
| C0-P06 | GMt sin asiento (KMt 4,668) plena / salida / llegada | 2,85 / 2,83 / 2,76 m | 2,846 / 2,831 / 2,812 m* | −0,1 / 0,0 / +1,9* | informativo | OK (*llegada: A4 usa KMt a T de llegada 4,606 m: 4,606−1,859 = 2,747 ✓) | – |
| C0-P07 | LCG−LCB plena / salida / llegada | −0,19 / −0,20 / +0,21 m | −0,191 / −0,198 / +0,212 m (LCB a su T de equilibrio) | < 0,01 m | ±1 % Lw | OK | – |
| C0-P08 | Asiento = Δ(LCG−LCB)/MTC | 7,7 popa / 8,2 popa / 7,0 proa cm | 7,5 / 7,7 / 8,5* cm (*con LCB a T 0,98; con LCB(T) ≈ 7,6 cm) | −3 / −6 / (+8) | aprox. (A4 trima el casco con fsolve; lineal MTC) | OK (diferencia ≤ 0,6 cm, método lineal) | – |
| C0-R01 | R total 21 kn (Savitsky acotado Lk = Lw) | 42,0 kN | 41,99 kN | −0,01 | ±5 % | OK | – |
| C0-R02 | P_E / trimado dinámico | 454 kW / 4,08° | 453,7 kW / 4,08° | −0,07 | ±5 % | OK | – |
| C0-R03 | P_B calma / servicio (η_o 0,58) / MCR req. | 823 / 946 / 1 051 kW | 823 / 946 / 1 051 kW | 0,0 | ±5 % | OK | – |
| C0-R04 | MCR req. (η_o 0,62) | 984 kW | 984 kW | 0,0 | ±5 % | OK | – |
| C0-R05 | Velocidad al 90 % de 1 038 kW (4.11): calma / +15 % | 22,9 / 20,8 kn | 22,93 / 20,81 kn | 0,1 | ±5 % | OK (≥ 21 kn en calma, como exige 4.11) | – |
| C0-R06 | Consumo de diseño / esperado | 11,4 L/MN = 239 L/h / 8,8 L/MN = 186 L/h | 11,40 L/MN = 239,3 L/h / 8,84 L/MN = 185,6 L/h | 0,0 | ±5 % | OK | – |
| C0-R07 | Autonomía con 4 083 L útiles | 358 MN (299 con reserva 20 %) | 358,2 MN (298,5 con reserva) | 0,0 | ±5 % | OK, pero 298,5 < 300 MN (−0,5 %) | A4: declarar en el informe que con el consumo de diseño la reserva 20 % queda en 19,4 %; cumple con el consumo esperado (385 MN con reserva). Ya señalado por A4 (+0,5 % dentro del error) |
| C0-R08 | Sensibilidad del método: Savitsky libre (sin acotar Lk ≤ Lw) | n/d (A4 informa solo el acotado en `savitsky_acotado`) | Lk = 22,8 m > Lw 19,5 m; R 38,3 kN; P_E 414 kW (−8,8 % vs acotado) | −8,8 | informativo | Observación: el valor adoptado es el conservador; incertidumbre ±20–30 % ya declarada | A4: mantener la leyenda "cota conservadora, Savitsky fuera de validez (Lk > Lw)" en el informe C0 |
| C0-V01 | Valores finales de A3 (`valores_finales_C0.md`) vs tabla v5 | Δ 34,81/35,23 t; rosca 29,64 t; porte 5,17 t; KG 1,840 m; P_E 446 kW; P_B 809/930 kW; 232 L/h, 11,1 L/MN; 369 MN; asiento 8,0 cm | v5: 35,80 t; 30,20 t; 5,60 t; 1,836 m; 454 kW; 823/946 kW; 239 L/h, 11,4 L/MN; 358 MN; 8,2 cm | hasta −1,6 (Δ), −1,9 (rosca), −1,8 (P_E), −2,9 (L/h), +3,1 (MN) | pesos ±0,5 %; potencia ±5 % | **Discrepancia documental**: el archivo de A3 conserva valores previos al cierre v5 (modo "absorbe", Savitsky anterior) | **A3**: regenerar `valores_finales_C0.md` (`c04_valores_finales.py`) con el cierre v5 o marcarlo "superado por A4 v5". **A5**: usar solo la tabla v5 de A4 |
| C0-N01 | Lw/∇^(1/3) > 4,2 (4.3.1.1) | 6,02 | 6,016 | −0,06 | ±1 % | OK | – |
| C0-N02 | 3 < Lw/b < 5 | 3,69 (bwl) / 3,58 (b pantoque) | 3,693 / 3,578 | 0,1 | ±1 % | OK | – |
| C0-N03 | v/√Lw > 4 (4.3.3.1); Lw ≥ 16 m | 4,76; 19,5 m | 4,756; 19,5 m | 0,0 | ±1 % | OK | – |
| C0-N04 | Francobordo en proa ≥ 75·Lw+230 = 1 692 mm (4.3.1.2) | 2 095 mm (media carga) | 2 111 / 2 119 / 2 068 mm (plena / salida / llegada; cubierta en Ppr z 3,05 m − Tpr) | +0,8 | ±1 % | OK | – |
| C0-N05 | Velocidad al 90 % MCR, carga completa, calma (4.11) | 22,9 kn (A4) / 23,1 kn (A3, valores finales) | 22,93 kn (Δ 35,80 t) | 0,1 / −0,7 | ±5 % | OK (A3 cita 23,1 kn con Δ previo) | A3: ver C0-V01 |
| C0-N06 | Butacas 11 ≥ 450 × 620; pasos | 450 × 620; 1,02 m | 0,45 × 0,62 (11 de 11); huelgo entre filas 0,40 / 0,71 m | 0,0 | exacta | OK | – |
| C0-N07 | Altura libre de cabina ≥ 1 980 mm (4.6.2.8) | 2,00 m | 4,95 − 2,95 = 2,000 m | 0,0 | exacta | OK | – |
| C0-N08 | Pasillo central = puertas = 0,70 m (4.6.2.4); puertas 0,70 × 1,95 m | 0,70 m | 2·0,575 − 0,45 = 0,700 m; 3 puertas 0,70 × 1,95 | 0,0 | exacta | OK | – |
| C0-N09 | Salidas: ventanas 0,60 × 0,80 ≥ 500 × 700; una a proa del último asiento y otra a popa (4.6.2.5/6); techo 0,36 m² ≥ 0,25 m² | x 11,8 > frente butacas 11,47; S_POP x 7,5 | igual | 0,0 | exacta | OK | – |
| C0-N10 | Escalas: g+2h 600–660 mm; pendiente | ESC_SM 0,630 / 51,34°; ESC_ALOJ 0,607 / 59,07° | 0,630 / 51,34°; 0,607 / 59,07° | 0,0 | exacta | OK | – |
| C0-N11 | Altura neta del alojamiento (pasillo) ≥ 1,98 m | 1,981–1,996 m | cubierta mín. 2,451 − piso 0,38 − 0,09 = 1,981 m | 0,0 | exacta | OK, margen 1 mm | A3: sin holgura constructiva; subir el techo de E4 ≥ 10 mm o confirmar 0,09 m de vigas/revestimiento al escantillonar (C3) |
| C0-N12 | Cuchetas dentro del casco (semimanga a z 1,10 m ≥ 1,30 + 0,05) | 2,117 m | 2,146 m (x 12,2) / 2,417 m (x 10,2) | +1,4 | ±5 % | OK | – |
| C0-N13 | Pasillo lateral de cubierta ≥ 0,70 m (4.4.2.3) | 1,23 m (puerta abierta 1,17 m) | 1,30 m (semimanga cubierta 3,00 − cabina 1,60 − baranda 0,10) | +5,7 | ±5 % | OK (A3 más conservador) | – |
| C0-N14 | Cobertura de hélice 0,35 D (deseable ≥ 0,5 D) | 0,30 m, marcada "False" en `verificaciones_c04.csv` | no verificado (fuera de alcance de offsets) | n/d | – | Riesgo abierto (ya declarado) | A4/A3: resolver en C2 (túnel o mayor inmersión), no cierra C0 |

Notas: (1) Δ plena carga 35,80 t sobre hidrostática de casco 34,88 t a T 0,98 m: ΔT ≈ +1,2 cm (TPC 0,786), consistente. (2) Las diferencias de asiento provienen de que A4 equilibra el casco trimado y yo uso MTC lineal. (3) Masas [EST] de habilitación y electricidad (A4 "Puntos NO cerrados") no tienen fuente: verificadas solo la suma, no el valor. (4) No hay discrepancias fuera de tolerancia en cálculo; las únicas observaciones son C0-V01 (documental, A3) y C0-N11 (margen de 1 mm).

## Circulación interior y casillaje (pedido de la alumna, 2026-12-05) – arreglo v10 (`arreglo_general.json`)
Script propio `calculos/agente7/circulacion.py` (mapas de ocupación 2,5D, rejilla 0,02 m, ancho libre = 2 × radio inscripto en el cuello de la ruta más ancha; buffers 0,50 y 0,60 m; evacuación con v 1,0–1,3 m/s y flujo de puerta 1,3 p/(m·s)×(W−0,30)). Salidas en `calculos/agente7/salida_circulacion/` (`rutas_a7.csv`, `evacuacion_a7.csv`, `circulacion_a7.txt`, PNG). **Comparación con A3 PENDIENTE**: al cierre de esta verificación no existen `calculos/agente3/salida_c04/circulacion_*` ni `c06_circulacion.py` ni A3-91…; completar la columna "A3" cuando aparezcan. Supuestos míos [SUP]: escala exterior de techo 0,15×0,40 m a babor del mamparo de popa; puerta de toilette 0,60 m en x 7,55–8,15 (A3 no da posición); huellas de cocina tal cual el JSON.

| ID | Magnitud | Valor A3/A4 | Valor verificado | Dif. % | Tolerancia | Estado | Acción y destinatario |
|---|---|---|---|---|---|---|---|
| C0-CI01 | Pasillo lateral de cubierta (x 7,5–13,0) | 1,23 m (1,17 con hoja abierta) | 1,30 m libre; 1,24 m con hoja de S_LAT a 180° (A3 usa 1,60 también en el chaflán x>12,1) | +5,7 | ±5 % | OK (≥0,70 holgado; A3 conservador) | – |
| C0-CI02 | Rutas cubierta: embarco popa/proa → S_POP, S_LAT_E/B, puesto de reunión | n/d | 1,04–1,23 m en todas (cuello en pasillo lateral y a la hoja de S_POP); L 4,6–14 m | – | ≥0,70 | OK | – |
| C0-CI03 | Paso único cubierta → piso de cabina | umbral 0,494 / 0,484 m | 0,495 / 0,492 m en un solo escalón | 0,0 | – | OK numérico; **observación**: 0,49 m con agarraderas, sin peldaño, para 8 prácticos con equipo en cubierta móvil | A3: evaluar peldaño/estribo intermedio fijo (el 4.4.2.1 prohíbe escalones en la cubierta de embarco, no en el acceso) o ratificar con argumento |
| C0-CI04 | Pasillo central de cabina (entre filas) | 0,70 m | 0,70 m geométrico (círculo 0,82 m en el vestíbulo); pasa 0,50 y 0,60 | 0,0 | exacta | OK | – |
| C0-CI05 | Acceso a butacas exteriores P1, P4, P5, P8 (por el huelgo entre filas) | huelgo 0,40 m (4.6.2.1: ≥0,12 m) | 0,40 m: **no pasa buffer 0,50 ni 0,60**; solo de costado; P4 y P8 también por 0,52 m (hueco cocina) | −20 (vs 0,50) | ≥0,50 deseable | Discrepancia de criterio (cumple Ordenanza, no el buffer pedido) | A3: aceptar y declarar "ingreso de costado, butacas exteriores" o ensanchar el paso entre filas a ≥0,50 (pitch 1,12 m, +0,10 m de cabina) |
| C0-CI06 | Tapas de piso ABIERTAS (puerto): ESC_SM hueco 0,70×2,0 m en el pasillo | "cerrada en navegación" | Con ESC_SM abierta la cabina queda partida: S_POP→resto de la cabina/puertas laterales/butacas solo por franjas de 0,12–0,24 m → **ruta imposible** (0,50 y 0,60) | – | – | Cuello de botella (solo en puerto) | A3: no permitir tapa abierta con gente en cabina (traba + cartel) o agregar pasarela lateral; declarar el modo de uso |
| C0-CI07 | Rellano al tope de ESC_SM y ESC_ALOJ (tapas abiertas) | 0,45 m y 0,26 m de profundidad | Círculo inscripto 0,48 m en (10,17; −0,13): sirve a una sola persona; rellanos compartidos, no pasa 0,50 | −4 | ≥0,50 | Discrepancia menor (ambas tapas abiertas a la vez dejan 0,48 m) | A3: prohibir uso simultáneo de las dos escalas o agrandar el rellano (separar tapas ≥0,50 m) |
| C0-CI08 | g+2h y pendiente: ESC_SM / ESC_ALOJ | 0,630 / 51,34°; 0,607 / 59,07° | 0,630 / 51,34°; 0,611 / 59,26° (rise 2,59, avance 1,54, h 235,5, g 140 mm) | 0,0 / +0,7 | ±1 % | OK (ISO 14122-3 600–660); ESC_ALOJ: huella 140 mm y 59° son de stepladder exigente; A3 declara 0,607 (usa contrahuella 0,235 y g 0,14 sobre 2,59/11) | A3: alinear la cifra 0,607 → 0,611 (diferencia de redondeo) |
| C0-CI09 | Margen horizontal cabeza–borde de abertura de piso (persona de 0,30 m de profundidad) | 0,144 / 0,142 m | 0,030 / 0,010 m (con modelo de cuerpo centrado en el peldaño; depende del supuesto) | −79 / −93 | n/d | Discrepancia de método | A3: documentar el modelo del cuerpo en la escala; si el cuerpo ocupa ±0,15 m el margen es ≈0 → ampliar abertura 0,10 m o chaflán |
| C0-CI10 | Toilette: espacio de uso | 0,95×1,00 m, puerta 0,60 | libre sin giro: círculo 0,645 m en la entrada; frente al inodoro solo 0,47 m de fondo (inodoro contra el casco); puerta 0,56–0,60 m pasa 0,50, no 0,60 | – | ≥0,50 | OK justo; sin giro cómodo | A3: confirmar posición de puerta y fijar la profundidad libre ≥0,60 m frente al inodoro |
| C0-CI11 | Cocina: puesto de trabajo | mesada + pileta + anafe + heladera en 0,95×1,0 m | Con las huellas del JSON el anafe queda detrás de la pileta y pegado a la heladera (solapa 0,045 m); superficie de pie libre 0,52 m | – | – | Incoherencia geométrica | A3: reubicar anafe/pileta/heladera (colocar en línea sobre el mamparo) y verificar solapes |
| C0-CI12 | Evacuación de cabina (11 personas, sin demoras) | A3: 70,6 s central (reacción 10 s + chaleco 30 s) / 123 s pesimista | Cabina vacía 7,9 s (v 1,0–1,3), 9,8 s sin S_LAT_B, 10,6 s sin S_POP, 13,6 s solo popa+ventanas, 21,3 s solo S_POP (cola 0,52 p/s en puerta 0,70) | n/a | – | OK, consistente con A3 (dominan las demoras, no el movimiento) | – |
| C0-CI13 | Cubierta: salida de puerta a puesto de reunión | n/d | 4,9–9,7 m ≈ 6–12 s a 0,8 m/s | – | – | OK | – |
| C0-CI14 | Ventanas de escape: antepecho | 0,60×0,80 m, z 3,35 | antepecho 0,40 m sobre piso de cabina y 0,88 m sobre cubierta (caída exterior) | – | – | Observación | A3: prever peldaño/asa exterior o aceptar como 3ª salida |
| C0-CI15 | Sala de máquinas E3: ruta pie ESC_SM ↔ popa (ESC_E3) | pasillo 1,1 m, libre 1,66 m | 1,08 m; altura libre 1,66 m (no se puede ir erguido fuera del trunk: h≥1,80 imposible) | 0,0 | – | OK (agachado, sin guardia permanente) | – |
| C0-CI16 | E3: acceso al extremo de proa de los motores (filtros/correas) | pasillo junto a escala 0,25 m | 0,28 m (franja exterior de motor, no 0,14 m: 0,31 m según offsets a z 0,75); **no hay anillo de circulación**: no pasan 0,30 m ni 0,50 m | +100 (franja) | ≥0,50 | **Cuello / ruta imposible** al frente del motor sin trepar | A3/A4: mover la escala fuera del eje del pasillo (p. ej. escala a babor-crujía con pie en x 7,0) o mantener el servicio solo del lado de popa; declarar en C5 |
| C0-CI17 | E3: franja exterior de motor | 0,14 m (A3) | 0,31 m (offsets a z 0,75, sin cuadernas) | +120 | ±10 % | Discrepancia de dato (ambas <0,50) | A3: aclarar cota (z y espesor de cuaderna/aislante) |
| C0-CI18 | E4 alojamiento: pasillo y escala | pasillo 1,10 m, 2,001 m | 1,20 m (círculo, entre pañoles); pie de escala→escape 1,2 m; altura 2,00 m | 0,0 | – | OK | – |
| C0-CI19 | E4: acceso a paneles de tanques TAN/TAG/TAD bajo la escala | face_pasillo 0,55 m | Franjas laterales de la escala 0,15 m (babor, TAN/TAG) y 0,35 m (estribor, TAD): no pasa ni de costado (0,16–0,36 m); solo se llega arrastrándose bajo la escala (altura 1,2–1,4 m) | – | ≥0,50 | Ruta con cuello (mantenimiento) | A3: ver si la escala puede ir en el eje (huelgo 0,25 m por lado) o mover los paneles de inspección al lado de proa |
| C0-CI20 | E2: acceso a la banda exterior de estribor (bocas de hombre TF_E, BAT_E) | corredor exterior 0,72 m | Se llega solo por huelgos de 0,35 m (TAB–TAC_S) o 0,30 m (BAT–BH2); babor por 0,60 m (popa de CO2) | −30 / 0 | ≥0,50 | Cuello a estribor | A3: correr TAB/TAC_S o dar ≥0,50 m entre equipos; A4: ver pesos si se mueven |
| C0-CI21 | Alturas libres: puertas 1,95 m, cabina 2,00 m, E4 2,00 m, E3 1,66, E2 1,49, E1 1,42 | 1,95 / 2,00 / 2,001 / 1,66 / 1,477 / 1,419 | 1,95 / 2,00 / 2,00 / 1,66 / 1,49 / 1,42 (E2: +0,8 % por interpolación de cubierta) | ≤0,8 | ±1 % | OK; dintel de puerta (1,95) deja 0,10 m a persona de 1,85 m | – |

## Re-verificación de circulación sobre arreglo v11 (A3-96…99; 2026-12-05)
Script `calculos/agente7/circulacion.py` adaptado a v11 (lee el JSON regenerado; modo servicio con ESC_SM rebatida en E3; tapas abiertas por separado/ambas; pared de toilette del JSON; ESC_AUX en x 5,30; puntos de servicio de BOCA_TAD/TAN/TAG de `alojamiento.paneles_tanques`). Salidas: `calculos/agente7/salida_circulacion/` (`circulacion_a7.txt`, `rutas_a7.csv`, `evacuacion_a7.csv`). Comparado con `calculos/agente3/salida_c04/circulacion_c06.csv` (79 filas: 70 CUMPLE, 9 "NO CUMPLE – aceptada"). Nota de método: en E2/E4 A3 mide hasta un anillo de llegada; yo con `exact=False` (snap a 0,45 m) para que sean comparables; en E2 el cuello a popa de TAB (0,52–0,64 m) es el huelgo TAB–BH1 y el círculo inscripto en la esquina da algo menos que el rectángulo.

### Estado de los 21 hallazgos previos (C0-CI01…21)
| ID | Magnitud | Valor A3 v11 | Valor A7 v11 | Dif. % | Tol. | Estado | Acción y destinatario |
|---|---|---|---|---|---|---|---|
| C0-CI01 | Pasillo lateral cubierta | 1,19 m | 1,24 m | +4,2 | ±5 % | Resuelto/OK | – |
| C0-CI02 | Rutas de cubierta | 1,04–1,23 | 1,04–1,23 | 0 | – | OK | – |
| C0-CI03 | Salto único puerta 0,49 m | se mantiene (alt. estribo abatible 0,25 m, no adoptada) | 0,495 / 0,492 m | 0 | – | Abierto, aceptado por A3 con justificación | A3: confirmar al A6 que se mantiene sin estribo (observación de uso con equipo) |
| C0-CI04 | Pasillo central | 0,70 | 0,70 (círculo 0,89) | 0 | exacta | OK (sin regresión) | – |
| C0-CI05 | Acceso butacas exteriores | huelgo 0,50; P1/P4 0,51 | huelgo 0,500 (JSON); P1/P4 0,52; P5/P8 0,64 | +2 | ±5 % | Resuelto (pasa 0,50; no 0,60 en P1/P4) | – |
| C0-CI06 | Tapa ESC_SM abierta parte la cabina | traba + cartel, solo sin pasajeros | S_POP→resto 0,08 m (imposible), S_POP→P1 0,29 m | – | – | Abierto, mitigado solo administrativamente | A3: dejar la restricción en la memoria/plano (A5) y la traba como ítem [NV]; A6: citar como condición de uso |
| C0-CI07 | Rellano ESC_SM/ESC_ALOJ | 0,60 m | 0,600 m (círculo en 10,23; −0,07) | 0 | ≥0,50 | Resuelto (una persona; no 0,60 P60 con equipo) | – |
| C0-CI08 | g+2h ESC_ALOJ | 0,611 | 0,611 (pend. 59,26°) | 0 | ±1 % | Resuelto | – |
| C0-CI09 | Margen horizontal cabeza–borde (ESC_ALOJ) | 0,142 m | 0,010 m (cuerpo ±0,15 m) | −93 | n/d | **Sin cambio** (no tocado en A3-96…99) | A3: documentar el modelo del cuerpo o ampliar abertura/chaflán 0,10 m (quedó fuera de las 9 aceptadas: falta justificar) |
| C0-CI10 | Toilette | frente inodoro 0,54; puerta 0,60 | círculo 0,573; ruta 0,56 (pasa 0,50, no 0,60) | +5 | ≥0,50 | Resuelto (justo) | A3: fijar posición de puerta (no está en el JSON; supuse x 7,55–8,15) |
| C0-CI11 | Cocina | en L sin solapes | sin solapes (anafe/pileta/heladera, JSON); puesto de trabajo 0,28 m inscripto | – | – | Resuelto (geometría); observación: se cocina desde el vestíbulo (0,91 m) | – |
| C0-CI12 | Evacuación | central 120,4 s / pesimista 161,5 s (≤180) | cabina vacía 7,8 s (todas), 21,2 s solo S_POP; con demoras de A3 (40/75 s) ≤ 97 s | n/a | ≤180 s | OK, sin regresión (domina el durmiente, 100 s) | – |
| C0-CI13 | Salida→reunión en cubierta | – | 4,9–9,7 m (6–12 s) | – | – | OK | – |
| C0-CI14 | Antepecho de ventanas de escape | no abordado | 0,40 m cabina / 0,88 m exterior | – | – | Abierto (observación) | A3: peldaño/asa exterior o declarar 3ª salida |
| C0-CI15 | E3 pasillo/altura | 1,10 / 1,66 | 1,08 / 1,66 | −1,8 | ±5 % | OK | – |
| C0-CI16 | Frente de motores E3 | modo servicio: 1,11 (E) / 1,04 (B) | 0,752 (ambos, h≥1,50; frente 0,70 m de fondo; conectado a 0,50) | −32 / −28 | ±10 % | Resuelto en servicio (≥0,60 en ambos); discrepancia de valor (mi cuello es la esquina del trunk con la escala rebatida a 9,70–9,95); en navegación sigue sin anillo | A3: precisar la huella de la escala rebatida; A4: la masa 10 kg [EST] de herrajes |
| C0-CI17 | Franja exterior de motor | 0,13–0,31 (A3 adopta "<0,50 en ambos") | 0,306 m | – | – | Conciliado (no es ruta necesaria) | – |
| C0-CI18 | E4 pasillo | 1,10 / 2,001 | 1,20 / 2,00 | 0 | – | OK | – |
| C0-CI19 | Paneles TAN/TAG/TAD | BOCA_TAD 1,45; TAN 1,96; TAG 0,38 | TAD 1,12; TAN 1,12; TAG 0,36 | −23 / −43 / −5 | ±10 % | TAD/TAN resueltos (≥0,60; diferencia de método, A3 mide a la llegada); TAG persiste | ver fila R12 TAG abajo |
| C0-CI20 | E2 estribor | TF_E 0,64; TF_B 0,61; BAT 1,05; BH2 0,64; TAB 0,81 | TF_E 0,60; TF_B 0,64; BAT_E 0,60; BH2 0,52; TAB 0,76 | −6 / +5 / −43 / −19 / −6 | ±5 % | Mejorado (v10: 0,30–0,35); discrepancia menor en BH2 y BAT_E (cuello TAB–BH1 0,64 con esquina) | A3: confirmar ≥0,60 hacia BH2 y BAT_E (el mío 0,52–0,60); si no, +0,05 m a TAB |
| C0-CI21 | Alturas libres | 1,95 / 2,00 / 2,001 / 1,66 / 1,477 / 1,419 | 1,95 / 2,00 / 2,00 / 1,66 / 1,49 / 1,42 | ≤0,8 | ±1 % | OK, sin regresión | – |

Resumen: 21 hallazgos → 13 resueltos/OK, 4 resueltos con observación (CI05, CI07, CI10, CI16/CI20 parcial), 4 abiertos (CI03, CI06, CI09, CI14) + CI19 TAG aceptado.

### Las 9 filas "NO CUMPLE – aceptada" de A3
| ID | Ruta | A3 | A7 | Dif. % | Estado | Acción y destinatario |
|---|---|---|---|---|---|---|
| C0-CI22 | R6c cara exterior motor E y B (2 filas) | sin ruta (franja 0,13–0,31) | sin ruta (0,12 m con h≥1,50; 0,306 m franja) | – | Coincide | – (no es ruta necesaria; [NV] manual del fabricante) → A4/A3 |
| C0-CI23 | R11c ambas tapas abiertas (P50 y P60) | 0,42 | 0,40 (S_LAT_B) / 0,42 (S_LAT_E); borde–borde por el rellano 0,60 | −5 | Coincide; cuello = esquina butaca P6/P7–abertura | A3: traba mutua mecánica (no solo cartel) |
| C0-CI24 | R11a S_LAT_E (P50, P60) | 0,50 / 0,47 | 0,418 | −16 | Discrepancia menor (A7 más estricto; ambos <0,60) | A3: ingreso a E4 solo por S_POP (0,72) como ya declara; verificar con 0,50 solo si se invoca |
| C0-CI25 | R11a S_LAT_B (P50, P60) | 0,42 / 0,45 | 0,400 | −5 | Coincide | idem |
| C0-CI26 | R12 BOCA_TAG | 0,38 | 0,36 (franja de la escala 0,15 m a babor) | −5 | Coincide (aceptada) | A3/A4: TAG a estribor o escala 0,50 m si la alumna lo pide |
R11a S_POP: A3 0,70 / A7 0,72 (OK). R11b S_LAT: A3 0,70 / A7 0,72 (OK). R11b/ESC_SM sola desde S_POP: imposible en ambos (ver CI06).

### Regresiones
Ninguna: butacas 450×620 (JSON), pasillo central 0,70 (butacas P2/P3 a ±0,35), altura de cabina 2,00 ≥ 1,98, puertas 1,95, E4 2,001 (margen 1 mm sin cambio, ver C0-N11), evacuación 120,4/161,5 s ≤ 180 s (A3; mi cabina vacía 7,8–21,2 s consistente). Pendiente fuera de mi alcance: ratificación de A4 (A3-98, Δmasa +0,077 t, LCG +0,010 m, KG +0,0035 m) y mi re-verificación de pesos/estabilidad cuando A4 lo asiente.
