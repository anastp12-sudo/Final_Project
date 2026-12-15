# Revisión de suavidad (fairness) del casco C0 v14

Archivo revisado: `casco_C0_v14.igs` (solo lectura; no se modificó la IGES ni C0–C5).
Ejes de la IGES: x desde Ppp, positivo a proa; y a estribor (0 en crujía); z desde la línea base. Metros.
Scripts: `calculos/suavidad_casco_C0/` (`analisis.py` → gráficos y tabla; `sensibilidad.py` → efecto de cada corrección en Δ y LCB).
Gráficos: `salida/graficos_suavidad_C0_v14.pdf` (Fig. 1 a 4, también en PNG).

## Método
- Se leyeron las 12 superficies B-spline. Fondo, costado y cubierta son superficies regladas (rectas en cada sección, cúbicas en x con ~203 estaciones). Por eso la suavidad del casco depende de cuatro curvas guía: quilla/roda, pantoque, trancanil y crujía de cubierta.
- Las curvaturas de las curvas guía se calcularon con derivadas exactas de la B-spline. Con las mismas superficies se calcularon las líneas de agua (z = 0,30 a 2,40 m), los buttocks (y = 0,25 a 2,75 m), la astilla muerta β(x) y el abanico del costado.
- Se marca como defecto un salto o pico de curvatura que no corresponde a una arista viva buscada. El pantoque, la quilla en crujía, el trancanil y el canto del espejo son aristas vivas intencionales y no se cuentan como defecto.
- La IGES reproduce el modelo paramétrico (`calculos/agente3/casco.py`) con un error de 2 mm o menos (4 mm en los últimos 4 cm del pantoque contra la roda). Por eso casi todos los quiebres vienen de cómo está definido el modelo (empalmes C1 entre tramos) y no de la exportación.
- Para cada corrección se calculó el efecto en el modelo sin túnel a T = 0,98 m sin asiento: V 33,708 m³, Δ 34,551 t, LCB 8,345 m (los mismos valores de control del LEEME). El vacío de los túneles no cambia con ninguna de las correcciones.

## Lista priorizada de zonas a corregir

| Pri. | Zona (marca en gráficos) | Ubicación x / z / y [m] | Tipo de problema | Magnitud medida |
|---|---|---|---|---|
| 1 | **P: pie de roda** (quilla/roda, y también pantoque en perfil y buttocks y ≤ 1 m) | x 19,45–19,80; z 0,98–1,35; y 0 (quilla), y 0,14–0,19 (pantoque) | Quiebre de curvatura (G2) justo en la flotación, en Ppr: la ley potencial de la quilla empalma con la roda (Hermite cúbica) solo en pendiente | κ salta de 0,12 a 2,1 1/m (×17) en 5 cm. En el pantoque en perfil salta de 0,01 a 2,06 1/m. Es el defecto más visible (Fig. 4 P) |
| 2 | **B: fondo a x ≈ 14,6 m** (nodo β = 27° del PCHIP de astilla muerta) | x 14,4–14,9; todo el fondo, z 0,3–1,0; y 0–1,5 | Escalón de curvatura transversal a todo el fondo (β es solo C1). Aparece en todas las líneas de agua y buttocks del fondo, como una "línea" en el mapa de cebra | Las líneas de agua pasan de κ −0,04 a −0,18/−0,24 1/m (Δκ −0,11 a −0,15). Buttocks Δκ +0,04 a +0,08 (Fig. 2, 3) |
| 3 | **C: pantoque en planta, arranque del cierre de proa** (s_f) | x 5,80–6,40; z ≈ 1,02; y ≈ 2,72 | Singularidad de curvatura (exponente p_c = 1,3 < 2 → κ infinita en x = 5,85) más una ondulación de la interpolación entre 5,8 y 6,4. Se arrastra a las líneas de agua sobre el pantoque (z ≥ 1,2) y al abanico del costado | Pico de κ −0,60 1/m, luego −0,04, −0,11, −0,06 (ondula). El nivel de alrededor es −0,05 (Fig. 4 C) |
| 4 | **D: fondo a x ≈ 18,5 m** (nodo β = 52°) | x 18,3–18,7; z 0,6–1,2; y 0–0,75 | Igual que B pero más chico | Δκ +0,04 a +0,08 en buttocks; d²β/dx² salta de −2,5 a 0 °/m² |
| 5 | **A: últimos 0,15 m contra el espejo** (trancanil y pantoque en planta, trancanil en perfil, todas las líneas de agua) | x −0,11 a 0,15; z 1,0–2,55; y 2,5–2,8 | "Gancho" de fin de curva: la interpolación cúbica cierra con curvatura contraria (el modelo corta hc/hd/zd en x = 0 con un quiebre de pendiente). Todas las líneas de agua tienen una inflexión en x ≈ 0,1 | κ del trancanil en planta hasta 2 1/m en el extremo, con amplitud de solo 1,8 mm. Visual, sin efecto hidrostático |
| 6 | **Trancanil en perfil (arrufo) en x = 19,5** (nodo del PCHIP del arrufo) | x 19,4–19,6; z 3,05; y ≈ 0,99 | Escalón de curvatura del arrufo | Δκ +0,22 1/m. Sobre cubierta, sin efecto hidrostático |
| 7 | **E: unión PROA / COSTA y FONDO** | x = 20,28; z 2,02–3,22; y 0–0,47 | Las curvas de borde coinciden en posición y tangente, pero hay un pliegue leve entre superficies. El pantoque termina en un punto sobre la roda (borde degenerado) | Ángulo entre normales 0 a 1,2° (máximo contra la roda). Puede molestar en Maxsurf al unir (bond) los bordes |
| 8 | Escalones menores | x 3,9 (s_a: pantoque y trancanil en planta); x 4,875 y 9,75 (nodos β); x 9,75 y 14,0 (nodos del arrufo, fin del rocker de quilla) | Saltos de curvatura chicos (C1 en el modelo) | Δκ 0,003–0,03 1/m. Solo se ven en el peine de curvatura con mucha escala |
| 9 | Túnel de hélice (informativo, es geometría de C2) | Cielo del túnel: x ≈ 1,86; z 0,77; y 0,6–1,4 | Arista en la cresta del túnel: pasa de cielo plano (z 0,770) a una rampa recta de ~12° sin transición. Además, el contorno es poligonal (grado 1, 360 facetas de 1°) | κ de la cresta ≈ 8 1/m en un solo tramo (arista práctica). Redondear con R ≈ 1 m cambia el vacío en menos de 1 L |

**Lo que NO es defecto:** las aristas vivas de quilla, pantoque, trancanil y espejo. Tampoco lo es la concavidad de las líneas de agua de proa (cambian de convexas a cóncavas entre x 15,8 y 17,5), que sale a propósito de la astilla muerta que sube a 52–62°. Las secciones son rectas en fondo y costado (casco reglado), así que en la vista de secciones no hay curvatura que alisar: la suavidad "de secciones" se ve en cómo varían β(x) y el abanico a lo largo del casco (Fig. 3).

## Correcciones sugeridas y efecto en las magnitudes que deben conservarse

Valores calculados con el modelo paramétrico, a T = 0,98 m sin asiento, en el casco sin túnel (`sensibilidad.py`):

| Corrección | Qué se toca | Desvío máximo de forma | ΔΔ | ΔLCB | Otros |
|---|---|---|---|---|---|
| **F2: roda G2** (zona P) | Perfil de quilla/roda solo para x > 19,50 (sobre la flotación): quíntica que empalma con la curvatura de la quilla en Ppr y llega al mismo tope de roda (20,89; 3,40) con la misma pendiente | Hasta 5,4 cm en z (la roda se adelanta hasta 4 cm a z 1,2 y se atrasa hasta 1,2 cm a z 2,5); κmax baja de 2,1 a 1,4 1/m | 0 | 0 | No cambian LOA, Lwl ni la altura de roda |
| **F1: β suave** (zonas B, D y nodos menores) | Astilla muerta β(x) suavizada localmente (gaussiana σ 0,35 m) sobre los mismos valores | Altura del pantoque ≤ 6 mm (x 14–19) | −0,022 t (−0,06 %) | −3,3 mm | KMt +1,5 mm, Awp −0,02 % |
| **F3: pantoque en planta** (zona C, y de paso x 3,9) | hc(x) suavizado localmente (σ 0,30 m) entre x 2 y 17 m | Pantoque hasta 7,5 mm hacia crujía en x 5,8–6,0 | −0,001 t | −0,1 mm | KMt −1,0 mm |
| **Las tres juntas** | — | — | **−0,023 t (−0,07 %)** | **−3,4 mm** | KMt +0,1 mm; eslora, manga, calado sin cambio |
| A, 6, 7 (espejo, arrufo en 19,5, unión de proa) | Alinear los 2–3 últimos puntos de control y unir los bordes | ≤ 2 mm | ≈ 0 (están sobre la flotación o se mueven ≤ 2 mm) | ≈ 0 | — |

**Conclusión:** las correcciones propuestas no cambian eslora, manga ni calado. Δ y LCB cambian menos que la precisión del balance de pesos (−23 kg y −3 mm). No hace falta rehacer C1–C5.

**Avisos (correcciones que sí cambiarían las magnitudes):**
- No reemplazar β(x) por un spline cúbico "natural" que pase por los mismos puntos. Se probó: el pantoque sube hasta 6 cm y cambian Δ +0,195 t (+0,56 %), LCB +27 mm y KMt −16 mm. Con eso habría que revisar C1 (estabilidad).
- No subir el exponente del pantoque en planta (p_c) en todo el casco para quitar la singularidad de la zona C. Eso cambia la forma del pantoque de x 5,85 a proa, y p_c 1,3 se adoptó del casco de Ana. Alcanza con un retoque local de ~1 m.
- No bajar la roda por debajo de la flotación al retocar la zona P. F2 deja fijo el punto x 19,50, z 0,98. Si se mueve la quilla a popa de Ppr, cambian Lwl, Δ y LCB.

## Cómo hacerlo en Maxsurf (sugerencia)
1. Importar la IGES y ver *Display > Curvature* (peine de curvatura) en quilla, pantoque y trancanil, y el mapa de cebra o curvatura gaussiana en el fondo. Deberían verse las zonas P, B, C y D en las mismas x de la tabla.
2. Las superficies tienen ~206 puntos de control a lo largo; es demasiado para retocar a mano. Conviene reajustarlas con menos columnas (por ejemplo, 15–25), con la herramienta de ajuste de superficies de la versión de Maxsurf que use (verificar el nombre del comando). Con pocos puntos, las ondulaciones C y A desaparecen solas y los escalones B y D se suavizan.
3. Retocar la zona P moviendo los puntos de la roda entre z 1,0 y 2,0 hacia proa (≈ 3–4 cm a z 1,2–1,5), sin mover el punto de la flotación en Ppr.
4. Después de cada retoque, *Analysis > Hydrostatics* a T 0,98 m. Tolerancia sugerida: Δ ± 0,1 t y LCB ± 10 mm respecto de 34,55 t / 8,345 m (sin túnel). Con estas correcciones el cambio esperado es −0,02 t y −3 mm.

## Limitaciones
- Las curvaturas son de las curvas de la IGES. El mapa de cebra de Maxsurf puede mostrar los mismos defectos con otro aspecto.
- La sensibilidad se calculó con el modelo paramétrico, que reproduce la IGES con un error de 2 mm o menos. No se probó en Maxsurf (no está disponible en este entorno).
- Δ y LCB se dan a T = 0,98 m sin asiento y sin túnel, igual que los valores de control del LEEME. La condición de diseño v14 (T 0,974 m, asiento +9,9 cm) se mueve en la misma proporción.
