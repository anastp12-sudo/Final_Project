# F23 - Fung (1986): estudios paramétricos y resistencia de buques de desplazamiento de alta velocidad

## Referencia
Fung, S.C. *High Speed Displacement Vessels Parametric Studies and Calm Water Resistance Predictions - State of the Art*. Association of Scientists and Engineers of the Naval Sea Systems Command (ASNE/NAVSEA), Annual Technical Symposium, abril 1986 (AD-A174 626). Archivo: `contexto/material_ana/formas_tunel/Fung_High_Speed_Parametric.pdf` (72 págs.; texto en `contexto/texto/`). Consulta: 2026-12-05.

## Rango (Tabla 2.0-1, pág. T-1, verificada en imagen)
Lancha patrullera rápida (Fast Patrol Boat): LWL 100-192,6 ft (30,5-58,7 m); BX 20-28,9 ft; TX 5-8,4 ft; Δ 180-480 t; V 24-41 kn; V/√L 1,87-3,49; L/B 5,00-7,23; B/T 2,57-4,91; **CB 0,33-0,51**; CP 0,61-0,70; CX 0,54-0,78. Series: FSSS, HSVA'C', SSPA-SFDV, Serie 64, NPL, Mercier-Savitsky, Tang. Aplicables Fn_L 0,3-1,0; "usar parámetros dentro del rango de la base de datos".
Nuestro casco: L/B 3,25 y B/T 6,1 fuera; CB 0,33 en el borde; Fn_L 0,78 dentro; V/√L (kn, ft) = 21/√64 = 2,6 dentro.

## Ecuaciones de selección (leídas de imagen, verificadas)
- CP = 0,56867 + 0,15380 Fn_L - 0,07006 Fn_L² (0,2 < Fn_L < 1,0) -> a Fn_L 0,78: **CP ≈ 0,646**. (Eq. 4.2-1; "no necesariamente da menor resistencia"; CP < 0,6 o > 0,69 poco probable equilibrado.)
- LCB (% a popa de cuaderna maestra) = -2,2189 + 12,3505 Fn_L - 5,4048 Fn_L² (0,4 < Fn_L < 1,0) -> a 0,78: **≈ 4,1 % L a popa de la maestra** (Eq. 4.6-1). Texto: para Fn_L 0,5-0,8 aceptable 3-5 %; no más de 5-6 % a popa a Fn_L = 1.
- A_T/A_X = -0,08573 + 0,396727 Fn_L + 0,10606 Fn_L² (0,4 < Fn_L < 1,0) -> a 0,78: **≈ 0,29** (Eq. 4.7-1). Texto: 8-10 % óptimo a V/√L 1,4-1,7; 20-40 % a V/√L > 3; ganancia > 7 % EHP con A_T/A_X 0,22 a V/√L > 3.
- Superficie mojada (Eq. 3.5-1): S = ∇^(2/3) · 2,262 · sqrt(L/∇^(1/3)) · (1 + 0,046 B/T + 0,00287 (B/T)²).
- N° de olas N = 1,795 (V/√L)². Primera joroba V/√L 0,9-1,0; mayor trimado V/√L 1,3-1,5; ventaja del casco redondo termina en V/√L = 3,3.
- Mercier-Savitsky (§3.5): Fn∇ < 2,0 (ver F22, F26). NPL (§3.7): L/B 3,33-7,5, 32 modelos, A_T/A_X 40 %; NPL da 4-5 % más resistencia que SSPA.

## Guía cualitativa
- Δ/(0,01L)³ es el parámetro más influyente; CB > 0,5 improbable. B/T efecto < 5 % a Fn_L < 0,4, ~0 a 0,4-0,6, 2-3 % más arriba; B/T pesa más en estabilidad que en resistencia.
- +1 % de resistencia por cada +2° de i_E (9,3-13,6°); el máximo de área en cuaderna 11 o más a popa; evitar proa hueca; popa recta; sin hombro en la flotación. CW: reducir área de flotación no ayuda para Fn∇ > 1,0.

## Sirve para
A3: valores objetivo de CP, LCB, A_T/A_X a Fn_L 0,78 (comparar con CB 0,33, LCB 0,43 Lw), rango de validez de métodos.
