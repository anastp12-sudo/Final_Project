# F21 - Paper 4808: forma de casco de yate a motor, rango desplazamiento a semidesplazamiento

## Referencia
van Oossanen, P.; Heimann, J.; Henrichs, J.; Hochkirch, K. *Motor Yacht Hull Form Design for the Displacement to Semi-Displacement Speed Range*. 10th Int. Conf. on Fast Sea Transportation (FAST 2009), Atenas, 5-8 oct. 2009, pp. 629-643. Archivo: `contexto/material_ana/formas_tunel/Motor_yacht_hull_form_design_Art4808.pdf` (texto en `contexto/texto/Motor_yacht_hull_form_design_Art4808.txt`). Consulta: 2026-12-05.

## Alcance y rango
Yates de 40-50 m, Fn_L 0,3-0,85; ejemplo 45 m, L/B 5,2, L/∇^(1/3) 6,25, 13-24 kn, CFD (ISIS-CFD) + ensayos. **Sin ecuaciones/coeficientes de regresión**; es guía cualitativa y cuantitativa de efectos. Nuestro L/B (3,25) y B/T (6,1) quedan lejos (L/B 5,2 del ejemplo). Datos de partida: Fn_L = V/sqrt(g L_WL); Telfer C_TL = R_T L_WL/(Δ V²); Fn_T = V/sqrt(g T_T) (T_T calado de espejo).

## Datos verificados en el texto
- Casco duro preferible con Fn_L > 0,75 (Blount 1995/2009; NPL destaca). **Nuestro Fn_L = 0,78: en el umbral**; casco redondo superior a Fn menores. Sobre seakeeping: L/B y esbeltez pesan más que la forma de sección (Keuning 1984, Blount 1995).
- Espejo no corre seco hasta Fn_T ~ 2,5-3. A_T/A_X: semidesplazamiento típico 50-80 %; FDHF 20-30 %. A Fn_L 0,35 la resistencia depende mucho de A_T/A_X; a Fn_L 0,60 no depende (Fig. 2).
- Interceptor (50 mm): trimado 1,69° -> 0,73°, resistencia -7 % a Fn_L 0,60; en la joroba -7 a -10 %. Cuñas óptimas solo a una velocidad.
- Spray rails: mejoran resistencia sobre cierta velocidad y mantienen cubierta seca (Bailey 1974).
- Bulbo: efectivo hasta Fn_L 0,55-0,65 (-15 % vs. hard chine a Fn_L 0,60 en el ejemplo; casi igual a NPL).
- Quilla de roda/skeg central y quillas de pantoque/aletas necesarias en casco redondo para rumbo y balance.
- +8 % de manga: +1,5 % de resistencia (CFD), +0,7 % en NPL con reducción similar de L/B.
- Ejemplo de estabilidad: casco redondo "weak bilges" reduce KG límite 20-25 cm vs. hard chine.

## Sirve para
A3: justificar pantoque simple (hard chine) a Fn_L 0,78, interceptores/cuñas, spray rails, skeg. Valor de transición; no para cálculo de resistencia.
