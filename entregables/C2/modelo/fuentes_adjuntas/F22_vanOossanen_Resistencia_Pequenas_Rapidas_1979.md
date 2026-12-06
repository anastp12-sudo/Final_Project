# F22 - van Oossanen (1979): predicción de resistencia de embarcaciones pequeñas de desplazamiento rápido

## Referencia
van Oossanen, P. *Resistance Prediction of Small High-Speed Displacement Vessels: State of the Art*. Symposium "The Impact of 200 Mile Economic Zones", RINA Australian Branch / IMarE, Sydney, 5-7 nov. 1979; International Shipbuilding Progress (pp. 212-224 del PDF; falta la p. 214). Archivo: `contexto/material_ana/formas_tunel/vanOossanen_Resistance_Small_HS_Displacement_Vessels.pdf` (12 págs.; el .txt de `contexto/texto/` es ilegible: texto invertido; se leyó la imagen). Consulta: 2026-12-05.

## Definiciones
Fn∇ = V / sqrt(g ∇^(1/3)) (V m/s). L/∇^(1/3) = 30,57/(Δ/(0,01L)³)^(1/3) (Δ en t largas, L en ft). Superficie mojada: ver Eq. 20 más abajo.

## Rangos de las series (verificados en leyendas de las Figs. 1-14)
| Serie | L/B | B/T | CB | CP | LCB (%L) | Fn∇ |
|---|---|---|---|---|---|---|
| Nordström | 4,83-6,94 | 3,16-3,57 | 0,373-0,410 | 0,576-0,599 | -1,79 a -2,88 (a popa) | 0,9-2,0 |
| De Groot/NSMB | 3,53-10,09 | 2,72-6,58 | 0,293-0,560 | 0,463-0,791 | -11,5 a +3,09 | 0,8-2,7 |
| Serie 63 (5 grupos L/B 2,5-6,0) | 2,52-4,92 | 3,21-9,50 | 0,383-0,636 | 0,577-0,764 | +0,3 a -5,33 | 0,9-2,2 |
| Serie 64 | 8,45-18,26 | 2,0-4,0 | 0,35-0,55 | 0,63 | -6,56 | 0,8-3,0 |
| SSPA | 4,62-8,21 | 3,0-4,0 | 0,40 | 0,68 | -4,15 | 1,0-2,0 |
| NPL (ver F20) | 3,33-7,5 | 1,72-10,21 | 0,397 | 0,693 | -6,4 | 0,5-2,8 |
Residuo R_R/Δ en gráficos Figs. 1-14 (no se digitalizaron).

## Métodos numéricos transcriptos (verificados contra imagen)
### (a) van Oortmerssen (Eq. 16-17), rango: LWL 8-80 m; ∇ 5-3000 m³; L/B 3-6,2; B/T 1,9-4,0; CP 0,50-0,73; CM 0,70-0,97; LCB -7 % a +2,8 % L; i_E 10-46°; **Fn 0-0,50 (extrapolar con cautela)**. **Nuestro casco: B/T 6,12 y Fn 0,78 FUERA de rango.** Coeficientes C1-C4 en p. 221-222 del PDF (no transcriptos: no aplicable).
### (b) Mercier-Savitsky (Eq. 18, Tabla 4), Fn∇ 1,0-2,0
R_T/Δ = A1 + A2 X + A4 U + A5 W + A6 XZ + A7 XU + A8 XW + A9 ZU + A10 ZW + A15 W² + A18 XW² + A19 ZX² + A24 UW² + A27 WU²
X = ∇^(1/3)/L, Z = ∇/B³, U = sqrt(2 i_E) (i_E semiángulo de entrada, grados), W = A_T/A_X. Δ = 100 000 lb (444,97 kN), agua de mar 15 °C, ITTC-1947, CA = 0.
(La asignación de potencias en los términos de 2.º orden A18-A27 se leyó de la imagen; verificar contra F26 original si se usa en cálculo definitivo.)

| Coef. | 1,8 | 1,9 | 2,0 |
|---|---|---|---|
| A1 | 0,05036 | 0,05612 | 0,05967 |
| A5 | -0,15597 | -0,18661 | -0,19758 |
| A6 | -0,17813 | -0,18288 | 0,20152 (signo según imagen) |
| A7 | 0,05099 | 0,04744 | 0,04645 |
| A8 | 0,92859 | 1,18569 | 1,30026 |
| A9 | -0,00308 | -0,00244 | -0,00212 |
| A10 | 0,04111 | 0,04124 | 0,04343 |
| A15 | 0,14928 | 0,18090 | 0,19769 |
| A18 | -1,12178 | -1,38644 | -1,55127 |
| A19 | 0,93144 | 0,78414 | 0,78282 |
| A2, A4, A24, A27 | 0 | 0 | 0 |
Tabla completa Fn∇ 1,0-2,0 (11 columnas) está en la p. 222 del PDF (página 10 del archivo); transcripta en `/home/claude/Final_Project/fuentes/F22_Tabla4_Mercier_Savitsky.csv`.
Corrección por Δ, T, fricción (Eq. 19): (R_T/Δ)corr = (R_T/Δ)eq18 + [(C_F' - C_F,eq18 + C_A)] · ½ · (S/∇^(2/3)) · Fn∇² (el factor ½ se leyó de la imagen; verificar).
S/∇^(2/3) = 2,262 sqrt(L/∇^(1/3)) (1 + 0,046 B/T + 0,00287 (B/T)²) (Eq. 20; ±9 % en 95 %).

**Cálculo indicativo (NO es resultado de diseño)**: con L = 19,5, B = 6,0, ∇ = 35,1 m³ (36 t / 1,025), X = 0,168, Z = 0,163; i_E supuesto 10-20° y A_T/A_X supuesto 0,2-0,4 (estimados, no verificados): R_T/Δ(Fn∇ 1,9) ≈ 0,096-0,104; (1,8) ≈ 0,09-0,10; (2,0) ≈ 0,11-0,12 (sin corrección por Δ ni apéndices). Con Δ = 353 kN => R_T ~ 34-37 kN a 21 kn.
### (c) Holtrop-Mennen 1978 (Eq. 21-26) sin bulbo (para Fn <= 0,45, **no aplicable a 0,78**)
Eq. 22 (1+k), 23 (L_R), 24 (S), 25 (R_R/Δ = C e^(m1 Fn^d + m2 cos(λ Fn^-2))), 26 (i_E): ver imagen p. 223 del PDF.
Otros: Kafali (Eq. 15; L/∇^(1/3) 5,84-8,0; Fn 0,35-0,85), Clement (graficos Fn∇ 1,2-2,6, L/∇^(1/3) 5,2-8,2): sin cifras.

## Texto clave
- Planeo pleno solo para Fn > ~1,1 (V/√L ≈ 3,7) con casco duro; por debajo, casco redondo superior en resistencia y comportamiento en olas. Margen +5/+10 % por rugosidad y apéndices (Kafali). Los métodos son casco desnudo: sin apéndices, quillas, ejes ni soportes.
- Nuestro casco: Fn = 0,78, Fn∇ = 1,91: zona de transición, y en este rango el método Mercier-Savitsky es el de rango adecuado (B/T 6,1 y CB 0,33 fuera de varias series: extrapolación).

## Sirve para
A3: estimación pre-planeo, rangos de series. Ver F26, F20, F23.
