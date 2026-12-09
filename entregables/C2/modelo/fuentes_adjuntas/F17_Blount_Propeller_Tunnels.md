# F17 - Blount, "Design of Propeller Tunnels for High-Speed Craft"

## Referencia
Blount, D.L. (Donald L. Blount & Assoc., Norfolk VA, USA). *Design of Propeller Tunnels for High-Speed Craft*. Abstract 027, 14 págs. (probable FAST/HIPER; año no indicado en el PDF; referencias hasta 1996, por lo tanto c. 1997, **estimado**). Archivo local: `contexto/material_ana/Tunnel_design_1.pdf` (texto OCR: `contexto/texto/Tunnel_design_1.txt`). Leído completo, incluidas figuras (páginas del PDF indicadas "p.PDF"). Consulta: 2026-12-05.

## Definiciones
- Fn_V = v/(g V^(1/3))^0.5 (Froude volumétrico). Túnel "x %": profundidad vertical = x % del diámetro del túnel en el plano de la hélice (cap. 2, p.PDF 3).
- d/D: huelgo punta-túnel / diámetro de hélice. X: distancia punta de pala a entrada de túnel. alfa: ángulo del techo vs. líneas de agua (buttocks). 2·phi: ángulo incluido del arco del túnel (Fig. 1, p.PDF 11).

## Geometría recomendada (texto)
| Región | Recomendación | Ubicación |
|---|---|---|
| Entrada | Pendiente del techo **<= 15°** respecto de las buttocks para Fn_V <= 2,5; **menor a mayor velocidad**. Ancho de entrada <= ancho del túnel en el plano de la hélice. Techo plano con radios en esquinas preferido a alta velocidad; secciones circulares comunes hasta ~35 kn. Diseño análogo a toma de waterjet | cap. 2.1, p.PDF 3 |
| Hélice | Sección circular concéntrica con hélice, eje longitudinal paralelo a la flotación. Huelgo d/D pequeño mejora eficiencia (puede superar la de aguas abiertas); se usaron **d/D hasta 0,5 %**; limitado por rigidez del soporte del eje. Z y ángulo 2·phi tales que no entre y salga una pala del túnel simultáneamente | cap. 2.2 y 3.3 |
| Posición longitudinal | **X/D recomendado 0,5–0,6** hasta K_T/J_T^2 ≈ 1,5 (límite inferior 0,4: menos produce exceso de resistencia añadida; superior 0,6, sube a ~1,0 para K_T/J_T^2 = 2,0) | Fig. 3, p.PDF 12 (leído del gráfico, aprox.) |
| Salida | Hasta el espejo hidrodinámico; el timón va en la salida. Reducir el área de salida hacia popa: eficaz en semi-planeo 1,0 <= Fn_V <= 2,5 (menos trim, ahorro de potencia en 1,2–2,3); para Fn_V >= 2,8 aumenta potencia; a alta velocidad produce momento de picado y posible inestabilidad. Riesgo de entrada de aire al ir en marcha atrás: aleta abatible en el espejo | cap. 2.3 |

## Cifras clave
- Profundidad de túnel: rara vez > 40 % si el objetivo es reducir calado (squat/sinkage compensa); 100 % solo calado extremo (cap. 3.2, p.PDF 4-5). Ensayos de modelo con 40, 65 y 100 % (Harbaugh-Blount 1973, Ellis-Alder 1977, Koelbel 1979, Borda 1982).
- Fig. 7 (p.PDF 14): aumento de velocidad a potencia constante al reducir d/D de 6 % a 2 % (aumentando D): ~3 % a d/D=3 %, ~7–13 % a d/D=2 % según Fn_V 2,63–2,10; despreciable para d/D > 4 %.
- Fig. 6 (p.PDF 13): bandas aprox. 1-w ≈ 0,8–1,0; 1-t ≈ 0,8–1,0; eta_R ≈ 0,9–1,0 para Fn_V 0,5–5 (lectura gráfica, orientativa).
- Fig. 8 (p.PDF 14): K_P3 (presión a frecuencia de pala, 3 palas, sigma=0,6) baja de ~0,17–0,39 a d/D=1 % a ~0,10–0,23 a d/D=7 %, según K_T/J_T^2 0,05–0,30.
- Fig. 4–5: cambio de trim ~0,03–0,07°/% de reducción de área de salida; reducción de potencia hasta ~0,5–0,7 %/% (Fn_V ~1,5–2).

## Efecto en flotabilidad/sustentación y rendimiento
Intro y Tabla 1 (p.PDF 9): el túnel quita superficie de fondo, con pérdida de flotabilidad y sustentación dinámica a popa (menor ahorro de calado que el esperado); ventajas: menor ángulo de eje, calado, máquina más a popa, mayor D (menos cavitación, menores presiones), eficiencia/alcance mayores con huelgo pequeño; desventajas: más costo constructivo, timón complejo, aire en marcha atrás, resistencia de túnel si es corto. "Sin efecto adverso en eficiencia; puede aumentarla por efecto de carenado."

## No contiene
Valores de ángulo máximo de eje, huelgo a quilla/timón, separación entre hélices ni ángulo de salida: **no figuran en el paper**.

Sirve para: decidir túnel vs. eje inclinado; geometría de pocket (A3/A4).
