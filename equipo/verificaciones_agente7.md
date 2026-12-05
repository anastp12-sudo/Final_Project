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
