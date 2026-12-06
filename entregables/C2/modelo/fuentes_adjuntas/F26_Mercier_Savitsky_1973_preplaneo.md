# F26 - Mercier & Savitsky (1973): resistencia de cascos con espejo en régimen pre-planeo

## Referencia
Mercier, J.A. y Savitsky, D. *Resistance of Transom-Stern Craft in the Pre-Planing Regime*. Davidson Laboratory, Stevens Institute of Technology, Report SIT-DL-73-1667, junio 1973 (AD-764 958). Archivo: `contexto/material_ana/formas_tunel/Mercier_Semiplanning_AD0764958.txt` (solo .txt OCR, muy ruidoso; no hay PDF). Consulta: 2026-12-05.

## Método (texto verificado)
- Regresión sobre 118 modelos de 7 series (NPL 23, Nordström 9, De Groot 12, SSPA 9, Serie 64 27, Serie 63 21, Serie 62 17 hard chine). 1285 puntos, 11 Fn∇ = 1,0...2,0. Error < 10 % en 90 % de los casos.
- R_T/Δ = f(X = ∇^(1/3)/L, Z = ∇/B³ (=CΔ), U = sqrt(2 i_E), W = A_T/A_X), 14 términos (ver F22 §4.4, donde se transcribió Eq. 18 y Tabla 4 desde imagen). Δ = 100 000 lb, agua de mar, ITTC-1947/Schoenherr, CA = 0.
- Rango (texto): Fn∇ 1,0-2,0; **i_E >= 11° para A_T/A_X ~ 0,41-0,52 (parente NPL 100A)**; extrapolar es especulativo; recomienda L/∇^(1/3) > 8 con ángulos de entrada bajos (formas finas) y ángulos altos solo para formas gruesas (Serie 62). Límites exactos en Figs. 11-16 (no legibles en el OCR).
- Corrección por otro Δ (Eq. 19 de F22) y S/∇^(2/3) = 2,262 sqrt(L/∇^(1/3)) (1 + 0,046 B/T + 0,00287 (B/T)²) (±9 % en 95 % de casos; el texto OCR coincide con Fung F23 Eq. 3.5-1).
- Efecto de LCG: Apéndice B (aproximado), datos de Serie 62/63 óptimos en LCG de la serie.
- Para planeo verdadero: acoplar con Savitsky 1964 (continuidad buena cerca de Fn∇ 2,0, Figs. 20a-b).
- Efecto de parámetros (NPL 100A): a mayor L/∇^(1/3) menor R/Δ; mayor i_E aumenta R (+8 % por +4° en Fn∇ 1,5; no aplicar con i_E < 11°).

## NO transcripto desde este archivo
Tabla VI (coeficientes) ilegible en el OCR; usar la Tabla 4 de F22 (verificada visualmente contra imagen del PDF de van Oossanen).

## Para nuestro casco
Fn∇ = 1,91 (casi en el extremo 2,0), X = 0,168, Z = 0,163 (con B=6,0), CB 0,33. i_E y A_T/A_X no conocidos: ver F22 para cálculo indicativo.

## Sirve para
A3: estimación de R_T/Δ pre-planeo (C0.2.2/2.4); comparación con Savitsky.
