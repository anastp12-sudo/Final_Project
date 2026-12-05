# Decisiones de diseño – Agente 4 (C0 partes 1 y 2: C0.1.7, C0.2.8–C0.2.11, C0.2.13)

Estado de todas las decisiones: **propuesta** (pendiente de debate C0.1.8 / C0.2.12 con el Agente 3).
**Caso base** = Opción A del Agente 3 (`equipo/decisiones_agente3.md` A3-07): LOA 18,50, Lw 17,20, B 5,45 (trazado), b 4,95, T 1,50, D 2,30 m, material aluminio, 21 kn, 300 MN, 2 motores + 2 ejes FPP. Todo se recalcula cambiando `calculos/agente4/params.py` (dataclass `Diseno`).
Reproducir: `cd calculos/agente4 && python3 run_caso_base.py` (salidas en `calculos/agente4/salida/`: `resultados_caso_base.txt`, `sensibilidad.csv`, `potencia_caso_base.png`, `regresion_potencia.png`).
Módulos: `params.py`, `carga.py` (C0.1.7), `pesos.py` (C0.2.8), `potencia.py` (C0.2.9), `porte.py` (C0.2.10), `cierre.py` (iteración Δ–potencia, KG/LCG, sensibilidades), `normativa.py` (C0.2.13), `muestra.py` (regresiones de contraste).

## Decisiones

### A4-01 | C0.1.7 | Perfil de carga (sin combustible)
| Ítem | Valor | Criterio |
|---|---|---|
| 8 prácticos | 8 × (75 + 20) = 760 kg | 75 kg/persona (criterio estándar de estabilidad/pasajeros, IMO/SOLAS; **no verificado en `fuentes/`**, ver Pedidos); 20 kg de bolso/equipo de embarque (estimado de ingeniería) |
| 3 tripulantes | 3 × (75 + 10) = 255 kg | 10 kg de efectos personales (estimado) |
| Víveres | 50 kg | 3 kg/persona/día, 1 jornada + 50 % de reserva (estimado) |
| Agua dulce | 150 L (148 kg) | 10 L/persona/día + 35 % reserva (estimado); tanque único |
| Aguas residuales | 100 L (tanque lleno, condición de salida) | Inodoro/lavabo obligatorios si viaje redondo > 1 h (Ord. 4.6.3); dimensión estimada |
| Seguridad removible | 275 kg | Ord. 4-17 Agregado 3 (cat. I): balsa 100 % personas con zafa hidrostática (12 pers. ≈ 140 kg), chalecos SOLAS 100 %, 4 aros, pirotecnia, extintores, dispositivo de recuperación de hombre al agua, bichero; masas de catálogo típicas (estimadas) |
- Total sin combustible ni aceite: 1 588 kg. Condición de llegada: 10 % de combustible, aceite, agua y víveres; personas y residuos al 100 %.

### A4-02 | C0.2.8 | Peso en rosca por grupos y elección de material
Método: coeficientes por grupo (estilo Watson/Parsons, F03 §3 [bibliográfico]) con el casco calibrado a la muestra (F01 + base de Ana; **"ajuste propio"**, no hay regresión publicada para 15–22 m en aluminio). Coeficientes marcados [EST] en `pesos.py` son estimaciones a validar.
| Grupo (aluminio) | t | x/Lw (desde espejo) | z (m s/línea base) |
|---|---|---|---|
| Casco (K = 0,050 t/m³ × Lw·B·D) | 10,78 | 0,46 | 1,26 |
| Superestructura (cabina 6,5 m, 25 kg/m² + refuerzos) | 2,77 | 0,47 | 3,45 |
| Motores y reductores (1,95 + 0,45 kg/kW; F04) | 1,77 | 0,22 | 1,10 |
| Ejes, hélices, timones | 0,87 | 0,10 | 0,46 |
| Sistemas eléctricos (4 baterías Ord. 4.9.1) | 0,71 | 0,30 | 1,03 |
| Sistemas tuberías y fluidos de motor | 0,44 | 0,30 | 0,69 |
| Gobierno y contra incendio | 0,50 | 0,12 | 0,80 |
| Ventilación/HVAC | 0,35 | 0,47 | 2,70 |
| Habilitación (11 butacas, revestimientos, sanitario) | 1,73 | 0,47 | 2,85 |
| Navegación y comunicaciones | 0,15 | 0,62 | 4,10 |
| Cubierta, fondeo, defensas | 0,65 | 0,70 | 2,55 |
| Margen de diseño (10 %) | 2,07 | 0,45 | 1,67 |
| **Rosca** | **22,80** | **0,421** | **1,69** |
- Control contra la muestra: rosca/(LOA·B) = 0,226 t/m² (Naiad 17,3 m, aluminio, 21 t: 0,217; GRP Interceptor 48/55: 0,27–0,29); regresión propia Δ = 0,590·(LOA·B)^0,835 (n = 15, σ_ln = 0,17) da Δ = 27,8 t, contra 27,0 t del cierre.
- **Material propuesto: aluminio naval** (casco + superestructura). Acero: rosca 32,5 t (+9,7 t, +43 %), Δ de cierre 37,9 t, MCR 1 078 kW (+46 %), combustible +46 %; solo el Med Marine MED-P16 de la muestra es de acero (F01 id 10). PRFV (referencia; la Ordenanza solo excluye madera): rosca 24,4 t, Δ 28,7 t. Criterios: relación peso/potencia a 21 kn, frecuencia en la muestra (~55 % aluminio según A3-04) y vida de servicio comercial intensivo. Acero solo si la cátedra/armador priorizan costo o resistencia al impacto de la defensa.
- Hipótesis: arreglo con motores a x = 0,22 Lw, tanque de combustible x = 0,34 Lw, cabina centrada en 0,47 Lw (provisorio hasta C0.4.1).

### A4-03 | C0.2.9 | Potencia propulsiva preliminar a 21 kn
- **Método 1 – Savitsky (1964)** con equilibrio de fuerzas y momentos e iteración del trimado (`potencia.savitsky`; ecuaciones y supuestos en el docstring; F03). Datos: β = 19° en el CG (A3-08: 16° espejo / 20° media nave), b = 4,95 m, apéndices +12 % (F03: 8–15 %), aire Cd 0,8, eje inclinado 6°, ηo = 0,62, ηH = ηR = 1,00 (ejes inclinados, w ≈ t), ηD = 0,62, ηS = 0,98, ηG = 0,97, η total = 0,589.
- **Validez**: Cv = 1,55, Fn_L = 0,83, Fn∇ = 2,0 (semiplaneo, coincide con A3-06); Cv está dentro del rango de Savitsky, pero en el equilibrio libre da **Lk/Lw = 1,07 > 1 (no físico)**, es decir el casco está en el borde del régimen prismático. Se adopta la resistencia con tope **Lk = Lw** (LCG equivalente 0,40 Lw, trimado 4,2°), +4 % de R frente al equilibrio libre: resultado conservador (`savitsky_acotado`).
- Resultados (Δ de cierre = 27,0 t): R_casco 28,4 kN + apéndices 3,4 + aire 1,3 → **R_T = 32,9 kN (R/Δ = 0,124; L/D = 8,0)**; **P_E = 355 kW**; P_D = 573 kW; **P_B (calma, casco limpio) = 603 kW**.
- Márgenes y Ordenanza 4.11: con margen de servicio 10 % (mar, ensuciamiento, envejecimiento) P_B,serv = 663 kW. **MCR mínima por 4.11 = P_B/0,90 = 670 kW; MCR adoptada = P_B,serv/0,90 = 737 kW total ⇒ 2 × 370 kW** (por línea). Con esa MCR: 21 kn al 82 % de MCR; velocidad a 90 % MCR = 22,5 kn (calma), 24,0 kn a 100 %; con 10 % de margen de servicio y 90 % MCR = 21,0 kn.
- **Método 2 (contraste) – regresión de la muestra** P_inst = 16,9·(Δ·V)^0,630 (n = 42, σ_ln = 0,25; F01 + Ana; `muestra.py`, `regresion_potencia.png`) ⇒ 918 kW instalados (banda ±1σ: 715–1 177 kW). Es mayor porque la muestra instala potencia para 24–30 kn, no para 21 kn con 90 % MCR. Coeficiente Admiralty Δ^(2/3)·V³/P_B = 138; el Hart ORC 181 (Modelo 1, 2 × 535 kW, 27 kn, 28 t) da ≈ 188 al 90 % de potencia (más eficiente a mayor velocidad, coherente con nuestro P_B conservador). BWB Pilot 20 WP (150 L/h a 22 kn, F03 §4) es consistente con nuestro consumo de 170 L/h incluyendo reserva de servicio.
- **Pendiente**: segundo método publicado (Compton / Series 62 / Mercier-Savitsky) no implementado por falta de coeficientes verificados en `fuentes/` ⇒ Pedido al Agente 2. La estimación es de ±15–20 %: confirmar con ensayo de remolque o CFD no corresponde a C0.
- Cavitación (Keller, Z = 5, D = 0,85 m): Ae/A0 mín ≈ 0,61 por hélice, razonable; diámetro y paso definitivos en C2.
- Selección de motores (candidatos de F04, rating comercial/continuo, **a confirmar con el fabricante**): 2 × ≈ 370–400 kW, p.ej. Scania DI13 (rango 331–772 kW según rating, ~1 295 kg), Volvo Penta D13 / CAT C18 (a la baja). Reductor ZF 665 o equivalente. Peso de motores usado: 1,95 kg/kW (F04).

### A4-04 | C0.2.10 | Porte bruto
| Ítem | kg | Cálculo |
|---|---|---|
| Combustible 300 MN + 20 % reserva | 2 471 (2 907 L útiles; **3 060 L de tanque** al 95 %) | t = 300/21 = 14,29 h; P_B,serv 663 kW × 0,215 kg/kWh (F04: 192–225 g/kWh a plena carga, sube en carga parcial) + 6 kW aux × 0,27; ρ = 0,85 t/m³; consumo 170 L/h |
| Aceite lubricante de reserva | 133 | 0,18 kg/kW (estimado; el del cárter está en rosca) |
| Personas y equipaje | 1 015 | A4-01 |
| Víveres / agua dulce | 50 / 148 | A4-01 |
| Aguas residuales | 100 | A4-01 |
| Equipos de seguridad | 275 | A4-01 |
| **Porte bruto** | **4 192 (4,19 t)** | |
- Reserva del 20 %: límite alto del 10–20 % de la lista de tareas; cubre maniobras de embarco a baja velocidad, esperas con motores en ralentí y dispersión de la potencia (±15 %). El perfil operacional del Agente 3 (A3-03: ≈ 75–80 % del tiempo a 21 kn) implica que 300 MN enteras a 21 kn es el caso más desfavorable. Contraste: muestra ≈ 11 L/MN → 3 300 L (A3-05); aquí 3 060 L (10,2 L/MN con reserva).
- **Δ de cierre = rosca 22,80 + DW 4,19 = 27,0 t** (∇ = 26,3 m³ a 1,025). El Agente 3 propuso 29,0 t; diferencia −7 % (> ±5 %, umbral de A3-07) ⇒ se debe reevaluar T casco y CB (ver "Para el Agente 3").

### A4-05 | C0.2.11 | KG estándar y LCG por grupos (caso base, aluminio)
- Salida a plena carga: Δ = 27,0 t; **LCG = 7,16 m desde el espejo = 0,416 Lw**; **KG = 1,65 m (KG/D = 0,72)**. Llegada (10 % consumibles): Δ = 24,5 t; LCG = 0,423 Lw; KG = 1,76 m. Rosca sola: LCG 0,421 Lw, KG 1,69 m.
- Contraste con KB/LCB esperables (indicativo; Agente 3 lo reemplaza con hidrostáticas del casco, C0.3.3): KB ≈ 0,55–0,67 T = 0,83–1,01 m [estimado]; BM_T ≈ 3,2 m (I = 0,040·Lw·b³, estimado) ⇒ KMt ≈ 4,0–4,2 m, **GM indicativo ≈ 2,4–2,5 m** sin superficie libre (valor alto, a verificar en C1 con la carena real; el KG/D = 0,72 está dentro del rango 0,65–0,80 típico de lanchas rápidas con superestructura [estimado, no verificado en fuentes]).
- LCG vs LCB de A3-08 (0,44 Lw desde espejo): diferencia 0,024 Lw = 0,41 m; con LCB 0,44 se necesitaría mover ~1,0 t de pesos 6,5 m a proa. Savitsky muestra que R baja al avanzar el LCG (R = 32,7 kN a 0,40 → 29,7 kN a 0,44 con trimado 4,2° → 3,2°) pero Lk > Lw desde LCG ≈ 0,40–0,41 Lw. **Propuesta: LCB de diseño 0,42 Lw desde espejo** (≈ −8 % Lw desde sección media) y acomodar pesos (tanque de combustible, equipos) para cerrar LCG = LCB ± 0,5 % Lw en C0.3.5.

### A4-06 | C0.2.13 | Verificación normativa de propulsión (Ord. 4-17)
| Art. | Requisito | Resultado |
|---|---|---|
| 4.7.1 | ≥ 2 motores / 2 vectores | 2 × diesel + 2 ejes con hélice FPP: cumple (diseño) |
| 4.7.1 | Alarmas sonora y visual (baja presión de aceite, alta temperatura de agua) en gobierno y sala de máquinas | A especificar; la sala de máquinas tiene acceso del personal ⇒ alarma en ambos lugares (C4/C5) |
| 4.7.2 | Arranque/parada independiente desde timonera y desde el motor; instrumentos rpm, aceite, agua, baterías | A especificar (duplicar panel por motor) |
| 4.9.1 / 4.9.4 | 2 baterías por motor (10 arranques × 6 s), generador/alternador por motor | 4 baterías en el peso de sistemas eléctricos; 1 alternador por motor: cumple (diseño) |
| 4.10 | 2 timones telecomandados, diámetro táctico ≤ 3 L, auxiliar < 30 s a 7 kn | 2 timones tras las hélices; dos circuitos hidráulicos independientes eximen el auxiliar; **diámetro táctico no calculado** (C2) |
| 4.11 | 21 kn, carga completa, calma, 90 % MCR | **Cumple**: 22,5 kn a 90 % MCR (MCR 737 kW); 21,0 kn a 90 % MCR incluso con 10 % de margen de servicio. Con MCR mínima (670 kW) cumple justo y sin margen de mar |
| 4.3.3.1 | v/√Lw > 4 (A3-02: v en kn, Lw en m) | 5,06: cumple |
| 4.3.1.1 / 4.3.1.3 | Lw/∇^(1/3) > 4,2; 3 < Lw/b < 5 | 5,80 con ∇ = 26,3 m³; Lw/b = 3,47: cumple |
| Agregado 2 | Eslora 21 m / 14 kn (Río de la Plata) | **LOA 18,5 m no cumple**: depende de la vía 4.3.3 (A3-02, decisión de la alumna). Con Opción B (21 m) el cierre da Δ = 31,8 t y MCR 826 kW |

## Sensibilidades clave (cierre completo Δ–potencia; `salida/sensibilidad.csv`)
| Caso | Rosca t | Δ t | MCR kW | Combustible (tanque) L | KG m | LCG/Lw |
|---|---|---|---|---|---|---|
| Base A3 (aluminio) | 22,8 | 27,0 | 737 | 3 060 | 1,65 | 0,416 |
| Acero | 32,5 | 37,9 | 1 078 | 4 464 | 1,61 | 0,420 |
| PRFV (ref.) | 24,4 | 28,7 | 787 | 3 267 | 1,60 | 0,417 |
| Opción B 21 m (A3-10) | 27,3 | 31,8 | 826 | 3 429 | 1,69 | 0,420 |
| Lw 18,0 (LOA 19,3) | 23,3 | 27,5 | 732 | 3 041 | 1,64 | 0,417 |
| β = 14° / 22° | 22,6 / 22,9 | 26,6 / 27,2 | 675 / 778 | 2 808 / 3 230 | 1,66 / 1,64 | 0,418 / 0,415 |
| ηo 0,55 / 0,68 | 23,1 / 22,6 | 27,7 / 26,5 | 854 / 659 | 3 541 / 2 743 | 1,62 / 1,66 | – |
| sfoc 0,195 / 0,235 | 22,8 | 26,7 / 27,3 | 729 / 744 | 2 750 / 3 377 | – | – |
| Margen servicio 15 % | 22,9 | 27,2 | 778 | 3 229 | 1,64 | 0,415 |
| Δ fija 30 t (Savitsky acotado) | – | 30,0 | 824 | – | – | – |
- Lo más sensible: **material** (±10 t), **ηo/eficiencia de hélice** (−10 % a +16 % de MCR), **astilla muerta β** (±5 % de MCR), **margen de servicio**. Apéndices (8–15 %): ±4 %. Posición de motores y tanques: ±0,01 Lw en LCG y sin efecto en potencia (por el tope Lk = Lw).
- Δ fija (Savitsky, LCG 0,44): 26 t → 709 kW; 29 t → 794 kW; 30 t → 824 kW; 32 t → 885 kW (MCR adoptada, 2 motores).

## Para el Agente 3
1. **Δ de diseño**: usar el cierre **27,0 t** (rosca 22,8 + DW 4,2) en lugar de 29,0 t (−7 %). Revisar T casco/CB con ∇ = 26,3 m³ (ρ = 1,025). Si prefiere conservar 29 t, el exceso de ~2 t debe justificarse como margen de peso (la potencia sube a ≈ 794 kW).
2. **LCB**: proponemos LCB objetivo 0,42 Lw desde el espejo (en vez de 0,44), porque el LCG calculado es 0,416 Lw salida / 0,423 Lw llegada y Savitsky da Lk > Lw con LCG > 0,41. Confirmar o proponer un casco con más superficie de sustentación en popa.
3. **Convención de b y deadrise**: confirmar que b = 4,95 m es la manga de pantoque y β en el CG ≈ 19° (16° espejo, 20° media nave).
4. **Régimen**: Savitsky queda al borde de validez (Lk/Lw ≈ 1,07 en equilibrio libre): conviene contrastar con Series 62/Compton si se consigue la fuente.
5. **Material**: confirmar aluminio (A4-02) en C0.1.8.
6. Para el arreglo (C0.4.1): tanque de combustible ≈ 3 060 L (≈ 2,6 m³ útiles + margen) en x ≈ 0,34 Lw; tanque de agua dulce 150 L, aguas residuales 100 L; motores 2 × ≈ 370–400 kW en x ≈ 0,22 Lw; cabina de 6,5 m con altura ≥ 1,98 m (4.6.2); sala de máquinas bajo la cabina sin alojamientos sobre los tanques (4.8.3 aplica solo a combustibles con punto de inflamación < 60 °C: no es el caso, gasoil).

## Pedidos al Agente 2
1. Confirmar la masa por persona estándar (75 kg, MSC.1/Circ.1452 o criterio de la PNA/Ordenanza 3-01) y la cantidad/peso de balsas inflables y equipos del Agregado 3 (categoría que corresponde: cat. I/II/III según la zona).
2. Un **método publicado de contraste** con coeficientes verificables: Compton (1986), Series 62, Blount-Fox o curvas R/Δ vs Fn∇ para lanchas de semiplaneo (Fn∇ ≈ 2, L/∇^(1/3) ≈ 5,8).
3. Verificar el coeficiente de V1 (velocidad media sobre el fondo) de Savitsky 1964 y la formulación original del momento con empuje inclinado.
4. Curvas de consumo específico a cargas parciales y pesos secos/húmedos de Volvo Penta D13/D16, CAT C18, Scania DI13 en rating comercial 350–450 kW y del reductor ZF 665 (kg/kW).
5. Pesos en rosca por grupos de lanchas de aluminio 16–20 m (Damen Stan Patrol/Pilot, Kewatec, BWB) para calibrar los coeficientes [EST] de `pesos.py`; coeficientes de la regla Watson/Parsons en `metodos_proyecto.md`.
6. Dato de rosca y de Δ a plena carga de las filas con "n/d" (A3 también lo pidió).

## Debate con Agente 3
- Leído `decisiones_agente3.md` (A3-01…A3-10) al empezar (estaba vacío; se partió de un caso provisorio 17,5/16,0 m, ver sensibilidad "provisorio previo") y al terminar (valores de A3 incorporados al caso base). Sin solapamiento: Agente 3 = dimensiones, coeficientes, régimen; Agente 4 = pesos, potencia, porte bruto, KG/LCG.
- A debatir en C0.2.12: (a) Δ 27,0 vs 29,0 t y consecuente T; (b) LCB 0,44 vs 0,42 Lw; (c) validez de Savitsky (Lk/Lw); (d) material aluminio; (e) vía 4.3.3 vs 21 m para Agregado 2 (decide la alumna, A3-02): la potencia necesaria apenas cambia (737 → 826 kW).
