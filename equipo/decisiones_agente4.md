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

---
# C0.2.12 y cierre – Respuesta al debate con el Agente 3 (Opción B, LOA 21 m, Río de la Plata)
Caso adoptado: LOA 21,0 / Lw 19,5 / B 6,00 / b 5,45 / D 2,45 / T casco 0,94 (T total 1,55) / aluminio. Reproducir: `cd calculos/agente4 && python3 run_cierre_final.py` (nuevos: `resist2.py`, `run_cierre_final.py`; salidas en `calculos/agente4/salida/`: `resultados_cierre_final_opcionB.txt`, `tabla_pesos_centros_final.csv`, `curva_R_PE_V_opcionB.png`). Estado de A4-07…A4-12: **propuesta cerrada por A4; pendiente de ratificación del Agente 3** (todas las objeciones 1, 2, 3, 5, 6, 7 de A3 se aceptan total o parcialmente, ver abajo).

**Correcciones de método hechas en esta pasada (afectan A4-03)**
- C_Lβ = C_L0 − 0,0065·β·C_L0^0,6: ya estaba en la forma correcta en `potencia.py` (no invertido; la inversión estaba en `metodos_proyecto.md`, F05 §2).
- **V1 corregido** a la forma completa de Savitsky (F05 §2): V1 = V·√{1 − [0,012 τ^1,1 √λ − 0,0065 β (0,012 √λ τ^1,1)^0,6]/(λ cos τ)}. La versión previa omitía "/λ" y el término de β, subestimando V1 (0,956 V vs 0,989 V) y la fricción: R sube +2,7 % (opción B: 849 kW de MCR con los supuestos de A3-11, no 826). Interruptor `potencia.V1_FORMA`. [S: forma tomada de openplaning; no contrastada con el original de 1964.]

## A4-07 | Valores acordados de propulsión y pesos (respuesta a objeciones 1, 2, 7)
| Objeción A3 | Respuesta A4 | Valor |
|---|---|---|
| 1. ηD (ηo 0,62 vs 0,58) | **Aceptada**: se dimensiona con ηo = 0,58 (η_D = 0,58; η_total = 0,551). Argumento: Z = 5, Ae/A0 ≈ 0,6, carga alta (Keller) y 21 kn con ejes a 6°; 0,62 queda como objetivo de la hélice en C2. ηH = ηR = 1,00 se mantiene (w ≈ t). Costo: +8 % de MCR (sin otros cambios 849 → 920 kW). | ηo 0,58 |
| 2. Margen de servicio (10 vs 15 %) | **Aceptada 15 %**. Es sobre P_B para mar (Hs ≤ 4 m; resistencia añadida 15–25 % a esta velocidad en la fuente de A3, no verificada en `fuentes/`), ensuciamiento y envejecimiento. Importante: la Ord. 4.11 se verifica en calma y casco limpio, así que el margen no entra en el chequeo 4.11 (que sí cumple, A4-10); sí entra en MCR y combustible. | 15 % |
| 7. Rosca subestimada 5–10 % | **Aceptada parcialmente**: margen de diseño de peso 10 → **15 %** sobre la suma de grupos (+1,4 t, +5 %). Justificación: σ de predicción de rosca en aluminio ≈ 10,3 % (Grubišić-Begović, F05 §3, solo resumen); los grupos con coeficientes [EST] no están calibrados. Rosca/(LOA·B) pasa a 0,235 t/m² (Naiad 0,217; GRP 0,27–0,29) y queda a medio camino. **Además** se corrige el peso de motores de 1,95 a **2,4 kg/kW** (Scania DI13: 1 295 kg a ~540 kW; el 1,95 correspondía al rating de 662 kW): +0,5 t. El caso "rosca +10 % adicional" (extremo) se da en sensibilidades: MCR 1 159 kW (2 × 580), que no queda cubierto por 2 × 520 kW pero sí por 2 × 551–600 kW (ver A4-10). | margen 15 %, motores 2,4 kg/kW |
| 3. Autonomía / L/MN | Sin objeción; se reporta L/MN: 11,3 L/MN con reserva de 20 % incluida (4.083 L útiles/300 MN = 13,6 L/MN contando la reserva). | – |
| 4. 75 kg/persona | F05 §1 verificó 75 kg (MGN 347, MCA; citado como "IMO"; la cita de MSC.1/Circ.1452 sigue NV) ⇒ se mantiene 75 + 20/10 kg (equipaje de F05: 15 kg, nosotros 20 kg de prácticos). Se acepta pedir en C1 la condición con todos los prácticos en banda/cubierta de embarco. | – |
| 5. GM indicativo | **Aceptada**: el GM no es resultado. Mi cifra indicativa con T casco 0,94 (KB 0,85–1,04 + BM 3,7 con Cit 0,040 [EST]) da KMt 4,6–4,8 m y GM ≈ 2,9–3,1 m (KG 1,65 m salida / 1,77 m llegada), algo menor que 3,3–3,5 de A3 (T distinto). Ambas son [estimaciones]; valor de diseño = el de las hidrostáticas del casco real (C0.3.3/C1), con KG de la condición de embarco (prácticos en cubierta, +0,3 m a KG estimado) y superficie libre. | no adoptado |
| 6. Savitsky al borde de validez | **Contrastado** (A4-09). Resultado: el segundo método da más resistencia, no menos (+40 a +81 %), así que no se baja motor. | ver A4-09 |

## A4-08 | Cierre de Δ con valores acordados
- Con ηo 0,58, margen servicio 15 %, margen rosca 15 %, motores 2,4 kg/kW: **Δ = 34,88 t (rosca 29,64 + porte bruto 5,25)**; ∇ = 34,0 m³ (ρ 1,025). LCG = 8,06 m = 0,414 Lw desde espejo; KG = 1,65 m (KG/D 0,67); llegada: Δ 31,41 t, LCG 0,421 Lw, KG 1,77 m. Con tanque de combustible movido a x = 0,40 Lw el LCG pasa a 0,419 Lw ≈ LCB objetivo 0,42 (el tanque de x = 0,34 deja LCG 0,6 % Lw a popa).
- Paso a paso (`salida/resultados_cierre_final_opcionB.txt`): A3-11 original con V1 corregido 31,9 t / 849 kW → ηo 0,58: 32,4 / 920 → + margen 15 % + rosca 15 % + motores 2,4: **34,9 / 1 038 kW**. Sensibilidades sobre el acordado: ηo 0,55: 35,4 t / 1 111 kW; sfoc 0,225: 35,1 t / 1 044 kW; rosca +10 % extra: 38,7 t / 1 159 kW.
- **Consecuencia para A3**: Δ sube 31,8 → **34,9 t (+9,7 %, > ±5 %)** ⇒ T casco (CP 0,68, deadrise 20°, ρ 1,000) pasa de 0,94 a **0,98 m**, T total 1,58 m (vs 1,55 de diseño: +2 %, aceptable; el calado de canal ≈ 1,5–1,6 m queda al límite), CB casco 0,33. A3 debe rehacer CB/CM, Lw/∇^(1/3) = 5,97 (ρ 1,025: 6,0, > 4,2 OK), Lw/b = 3,58 (sin cambio) y fb (media carga). Fn∇ baja a 1,92; Cv 1,48; v/√Lw 4,76 sin cambio. La carga total de entrada de A3 era 31,8 t: **los 3,1 t extra provienen de los márgenes acordados (ηo, 15 %, rosca +15 %, motores)**, no de dimensiones.
- Tabla final de pesos y centros (salida a plena carga; LCG desde espejo; VCG sobre línea base; `salida/tabla_pesos_centros_final.csv`):

| Categoría | Ítem | t | LCG m | x/Lw | VCG m |
|---|---|---|---|---|---|
| rosca | Casco | 14,333 | 8,97 | 0,460 | 1,35 |
| rosca | Superestructura | 2,935 | 9,16 | 0,470 | 3,60 |
| rosca | Motores y reductores | 2,958 | 4,29 | 0,220 | 1,16 |
| rosca | Ejes, hélices, timones | 0,874 | 1,95 | 0,100 | 0,49 |
| rosca | Sistemas eléctricos | 0,710 | 5,85 | 0,300 | 1,10 |
| rosca | Tuberías y fluidos de motor | 0,462 | 5,85 | 0,300 | 0,73 |
| rosca | Gobierno y contra incendio | 0,500 | 2,34 | 0,120 | 0,86 |
| rosca | Ventilación/HVAC | 0,350 | 9,16 | 0,470 | 2,85 |
| rosca | Habilitación y butacas | 1,851 | 9,16 | 0,470 | 3,00 |
| rosca | Navegación y comunicaciones | 0,150 | 12,09 | 0,620 | 4,25 |
| rosca | Cubierta, fondeo, defensas | 0,650 | 13,65 | 0,700 | 2,70 |
| rosca | Margen de diseño 15 % | 3,866 | 8,78 | 0,450 | 1,75 |
| **rosca** | **Subtotal** | **29,639** | **8,19** | **0,420** | **1,72** |
| porte bruto | Combustible (300 MN + 20 %) | 3,471 | 6,63 | 0,340 | 0,55 |
| porte bruto | Aceite de reserva | 0,187 | 4,29 | 0,220 | 0,50 |
| porte bruto | Personas y equipaje (11) | 1,015 | 9,16 | 0,470 | 3,35 |
| porte bruto | Víveres | 0,050 | 10,73 | 0,550 | 3,05 |
| porte bruto | Agua dulce | 0,148 | 10,73 | 0,550 | 0,50 |
| porte bruto | Aguas residuales (lleno) | 0,100 | 4,29 | 0,220 | 0,45 |
| porte bruto | Equipos de seguridad | 0,275 | 10,73 | 0,550 | 3,45 |
| **porte bruto** | **Subtotal** | **5,245** | | | |
| **TOTAL** | **Δ salida** | **34,884** | **8,06** | **0,414** | **1,65** |
Notas: posiciones x/Lw y z de los grupos son hipótesis de arreglo provisoria (C0.4.1); [EST] los coeficientes de pesos.

## A4-09 | Segundo método de resistencia: Mercier-Savitsky (y Lahtiharju) vs Savitsky
- **Fuente**: Varda et al. (2012), SORTA2012, core.ac.uk/download/34008607.pdf (F05 §2): Tabla 3 (A1…A27 por Fn∇ = 1,0–2,0) leída por A4 con WebFetch; las ecuaciones aparecen degradadas, así que la forma de los términos (X = L/∇^(1/3), Z = B³/∇, U = ie², W = AT/AX) se infirió de los encabezados [S]. Corrección de fricción a la nave real con ITTC-57 + CA 0,0004 (forma reconstruida de la Eq. 2). Implementación: `resist2.py`. Compton y Series 62 siguen sin coeficientes (Pedidos).
- **Datos que faltan al método**: semiángulo de entrada de la flotación ie y AT/AX; supuestos ie = 10° (casco hard chine con entrada afinada; **[EST], el resultado depende fuertemente**) y AT/AX = 0,5 (poco sensible). Mercier-Savitsky se calibró con la serie Sklad (Brodarski, popa de espejo), cuyo error en el propio artículo llega a −28 % en un casco.
- **Resultado a 21 kn** (Δ 34,9 t, apéndices +12 %, aire igual): Savitsky acotado R = 41,5 kN (PE 448 kW); Mercier-Savitsky R = 64,8 kN (PE 700 kW) con ie 10°; banda por ie 6°–14°: 58,1–74,9 kN (+40 a +81 % sobre Savitsky). Admiralty: 122 (Savitsky) vs 78 (M-S).
- **Lahtiharju** (Tabla 2): suma implementada, pero la escala de la variable de salida no es legible en la fuente y el casco (CX = 0,47) queda fuera del rango (0,567–0,888) ⇒ **no adoptado**.
- **Curva R–V y PE–V** (0–26 kn): `salida/curva_R_PE_V_opcionB.png` y tabla en `resultados_cierre_final_opcionB.txt`. Savitsky solo es válido para Cv ≥ 1 (V ≥ 14,2 kn); M-S solo para Fn∇ 1–2 (10,8–21,6 kn), fuera de ellos se marca como extrapolado; por debajo de ~14 kn (joroba de semidesplazamiento) **ninguno** de los dos es confiable y no se informa curva fiable de 0 a 14 kn (basta para 4.11 y 21 kn).
- **Dictamen**: M-S está en una cota superior inverosímil. Evidencia empírica: **BWB Pilot 20 WP** (20,3 m, B 6,0 m, aluminio, 2 × 478 kW = 956 kW, 28 kn máx., 22 kn de servicio, 150 L/h a 22 kn; F01 fila 14) navega a 22 kn con ~600 kW al eje, mientras M-S pediría ≥ 1 270 kW a 21 kn en nuestro casco (η 0,551), y Savitsky 812 kW. Con 956 kW nuestro Savitsky da 23,4 kn al 100 % y 21,8 kn al 90 % ⇒ nuestro método es conservador respecto de la lancha comparable (nuestro Δ es mayor, ~35 t vs ~30 t estimado de BWB, que no publica Δ). La regresión de potencia instalada de la muestra (A4-03) da ≈ 1 070 kW para Δ 34,9 t y 21 kn, consistente con 1 038 kW de MCR. **Se mantiene Savitsky acotado (Lk = Lw) para dimensionar**; M-S queda como cota alta de incertidumbre. El criterio de A3 ("si el contraste da < −10 % se baja el motor") **no se cumple**: no se reduce potencia. Recomendación: ensayo de remolque o CFD en C2 antes de comprometer motor; **riesgo a tener presente**: ±20–30 % en P_E.

## A4-10 | Potencia final MCR y familia de motores (C0.2.9 cerrado)
- **P_B(21 kn, calma, limpio, carga completa) = 812 kW** (Savitsky, ηo 0,58, η_total 0,551); con margen 15 % = 934 kW. **MCR mínima por 4.11 = 812/0,90 = 903 kW; MCR adoptada = 934/0,90 = 1 038 kW ⇒ 2 × 519 kW por línea** (A3 estimaba 945 kW con Δ 32,5 t; sube por margen de rosca y V1).
- Verificación 4.11 (carga completa, calma, 90 % MCR): **V = 23,1 kn ≥ 21 kn: cumple**, también al 90 % de MCR con 15 % de margen de servicio (≥ 21 kn). 21 kn se alcanza al 78 % de MCR.
- **Familia de motores (preliminar; ratings a confirmar con el fabricante, F04)** para 2 × ≈ 520–560 kW continuos:
  1. **Scania DI13 (IFN/ICFN)**: 13 L, 331–772 kW según rating, ~1 295 kg c/u (sin fluidos). 2 × 520 kW: V(90 %) = 23,1 kn. Es la que se tomó para el peso de rosca (2,4 kg/kW).
  2. **Volvo Penta D16MH 551 kW** (misma familia que BWB 17/20/22 WP, con ZF 665): 2 × 551 = 1 102 kW; V(90 %) = 24,0 kn; peso no verificado (pedir).
  3. CAT C18 comercial (339–847 kW, ≥ 1 814 kg) o Scania DI16 (477–662 kW, 1 660 kg): más pesados (+0,8–1,1 t por par vs 2,4 kg/kW): quedan dentro del margen de rosca solo con DI13/D16.
  Elección preliminar: **2 × ≈ 520–550 kW (clase DI13/D16MH), con reductor ZF 665 o equivalente**; no 2 × 478 kW (956 kW da 21,8 kn al 90 %, margen insuficiente con el resto de márgenes). El caso extremo "rosca +10 %" (1 159 kW) exigiría 2 × 580–600 kW.
- Cavitación y hélice: Ae/A0 ≥ ~0,6 (Keller) para D ≈ 0,85 m, Z = 5: C2.

## A4-11 | Combustible con la potencia final (C0.2.10) y suficiencia de 300 MN
- P_B,servicio = 934 kW; t = 14,29 h a 21 kn; consumo 238 L/h = 11,3 L/MN; **útil con 20 % de reserva = 4 083 L (3 471 kg); tanque (95 %) = 4 298 L** (antes 3 429 L). Cota BWB 20 WP: 150 L/h a 22 kn (6,8 L/MN): nuestro consumo es mayor (potencia y margen conservadores).
- **Suficiencia**: Buenos Aires–Recalada ≈ 130 MN (F02 §6: km 239,1 y 130 MN de La Nación [V]) ⇒ viaje redondo ≈ 260 MN. Los 300 MN dejan solo **40 MN (15 %)** de reserva sobre el ida y vuelta, pero con el 20 % de reserva de combustible ya incluida la capacidad útil equivale a **≈ 360 MN a 21 kn con el consumo con margen de servicio (≈ 414 MN en calma)**, es decir ≈ 38 % sobre el ida y vuelta. Misión tipo: 260 MN a 21 kn = 2 949 L + 3 h de maniobra/espera a 15 % MCR (≈ 143 L, [EST]) = ≈ 3 090 L = 76 % del útil. Conclusión: **suficiente** para Recalada, y el requisito de 300 MN no necesita aumentarse; no cubre el trayecto a Bahía Blanca (≈ 320 MN de ida, F02: NV). Si se hace parte del servicio a velocidades menores (A3-03: 20–25 % del ciclo a 8–12 kn), el margen crece. Pendiente: confirmar con la alumna si "300 MN" debe entenderse como ida y vuelta + reserva o como autonomía de proyecto.

## A4-12 | Verificación normativa actualizada (Opción B, Δ 34,9 t)
4.11: 23,1 kn al 90 % MCR: cumple. 4.3.3.1 v/√Lw = 4,76 > 4: cumple. 4.3.1.1 Lw/∇^(1/3) = 6,0 > 4,2; 4.3.1.3 Lw/b = 3,58: cumple. Agregado 2: LOA 21,0 m: cumple. Calado total 1,58 m: informativo.

## Para el Agente 3 (actualización)
1. Δ de diseño = **34,9 t** (rosca 29,6 + DW 5,2); ∇ = 34,9 m³ (ρ 1,000) / 34,0 m³ (1,025); rehacer T casco (0,98 m), CB, CM, fb con T de media carga y la hidrostática; LCG = 0,414 Lw (0,419 con tanque de combustible en 0,40 Lw) para LCB 0,42 Lw.
2. MCR 1 038 kW (2 × 519 kW): actualizar A3-12 (decía 2 × 415) y volumen de tanque 4 300 L.
3. GM: usar solo hidrostáticas reales (acordado).

## Valores acordados C0.2 (A4 con A3; ratificar por A3)
| Variable | Valor | Origen |
|---|---|---|
| Dimensiones | LOA 21,00; Lw 19,50; B 6,00; b 5,45; D 2,45; T casco 0,98 (rehacer, antes 0,94); T total ≈ 1,58 | A3-11 / A4-08 |
| ηo / ηD / η total | 0,58 / 0,58 / 0,551 (ηH = ηR = 1) | objeción 1 aceptada |
| Margen de servicio | 15 % (no aplica a 4.11) | objeción 2 aceptada |
| Margen de diseño de peso | 15 % (antes 10 %); motores 2,4 kg/kW | objeción 7 parcial |
| Resistencia | Savitsky acotado (Lk = Lw) con V1 corregido; M-S = cota alta (+40 a +81 %), no adoptada | A4-09 |
| R_T / P_E / P_B a 21 kn | 41,5 kN / 448 kW / 812 kW (calma) | cierre |
| MCR total / por motor | 1 038 kW / ≈ 519 kW (2 × 520–550 kW, clase DI13/D16MH, ZF 665) | A4-10 |
| 4.11 V al 90 % MCR | 23,1 kn (cumple) | A4-10 |
| Δ salida / rosca / porte bruto | 34,88 / 29,64 / 5,25 t | A4-08 |
| LCG / KG (salida) | 8,06 m = 0,414 Lw / 1,65 m (llegada 0,421 Lw / 1,77 m) | A4-08 |
| Combustible | 4 083 L útiles; tanque 4 298 L; 11,3 L/MN con reserva 20 %; 300 MN suficientes para 260 MN ida y vuelta | A4-11 |
| GM | no adoptado; indicativo 2,9–3,1 m, calcular en C1 | objeción 5 |

## Pedidos al Agente 2 (nuevos)
- Pesos y ratings reales (continuo/ICFN, 500–600 kW) de Volvo D16MH, Scania DI13, CAT C18 y del reductor ZF 665; Δ y rosca de BWB Pilot 20 WP; semiángulo de entrada y AT/AX típicos de lanchas semiplaneantes; el texto íntegro de Varda et al. (Eq. 1–3, Lahtiharju escala de salida); coeficientes de Series 62/Compton.


---
# C0.4 – Savitsky con geometría real, tanques, checklist normativo y cierre KG/LCG/trimado (Agente 4, 2026-12-05)
Decisión de la alumna (Ana) recibida: **puerto de asiento Bahía Blanca, opera también en el Río de la Plata ⇒ LOA 21 m confirmada** (la Opción B deja de ser provisoria). Estado de A4-13…A4-19: **propuesta** (pendiente de conciliar con A3; ver "Debate con Agente 3 (C0.4)"). Código en `calculos/agente4/tanques/` (nuevo) y `calculos/agente4/savitsky_real.py`; salidas en `calculos/agente4/tanques/salida/`. Reproducir: `cd calculos/agente4 && python3 savitsky_real.py && cd tanques && python3 run_tanques.py && python3 cierre_tanques.py && python3 checklist_c044.py`. Ejes idénticos a A3 (x desde el espejo + proa, y + estribor, z desde la línea base).

## A4-13 | C0.4 (pedido A3-22 pto 3) | Savitsky con la geometría real del casco
- Geometría leída de `casco.py` (no de supuestos): **b de pantoque medio entre x = 0 y 0,6 Lw = 5,15 m** (máx. 5,45 m; entre 0,25 y 0,6 Lw: 5,03 m), **β(CG, x = 8,06 m) = 19,14°** (medio 0–0,6 Lw: 18,4°), **quilla elevada 0,30 m en el espejo** (ley 0,30(1 − x/14)², cuerda 1,23°). Savitsky no admite quilla curva: el rocker se trata como una inclinación efectiva de la línea de ejes respecto de la quilla (6° + 1,2° = 7,2°) [aproximación EST, solo sensibilidad].
- Resultado (cierre completo Δ–potencia–pesos de `cierre.cerrar`, ηo 0,58, margen 15 %, rosca +15 %; `salida_savitsky_real.txt`):

| Caso | Δ t | R_T kN | MCR kW | ΔMCR | τ | V(90 % de 1 038 kW) kn |
|---|---|---|---|---|---|---|
| A4-08 (b 5,45; β 19; ε 6°) | 34,88 | 41,5 | 1 038 | 0 | 4,00° | 23,1 |
| b 5,45; β 19,1 | 34,90 | 41,6 | 1 041 | +0,3 % | 4,01° | 23,1 |
| b 5,25; β 19,1 | 34,85 | 41,3 | 1 033 | −0,5 % | 4,03° | 23,2 |
| b 5,05 (5,25 − 0,2); β 19,1 | 34,80 | 41,0 | 1 025 | −1,2 % | 4,04° | 23,3 |
| **b 5,15 (medio real); β 19,1; rocker (ε 7,2°)** | 34,80 | 41,0 | **1 026** | **−1,1 %** | 4,03° | 23,3 |
| b 5,15; β 18,4 (medio); rocker | 34,70 | 40,4 | 1 012 | −2,5 % | 3,95° | 23,5 |
| Cota inferior: b 5,05; β 16°; rocker | 34,38 | 38,5 | 964 | −7,1 % | 3,71° | 24,2 |
| Cota superior: b 5,45; β 20°; rocker | 35,00 | 42,1 | 1 055 | +1,7 % | 4,10° | 22,9 |
- **Conclusión**: con la geometría real la potencia cambia entre −1,1 % y +0,3 % (< 3 %) y entre −2,5 % y +1,7 % en toda la banda plausible ⇒ **se mantiene MCR 1 038 kW = 2 × 519 kW (clase DI13/D16MH)**. Savitsky acotado sigue en Lk = Lw (borde de validez). El −7 % de la cota inferior (β 16° en toda la zona mojada) no es físico (el casco tiene 18–20° en la zona mojada). Las incertidumbres de resistencia de A4-09 (±20–30 %, M-S) dominan sobre esta sensibilidad. Estado: propuesta.

## A4-14 | C0.4.2 | Requisitos de volumen de tanques (porte bruto de A4-04…A4-11 + decisión de tanques de servicio)
Criterios comunes: llenado máximo **98 %** (expansión térmica/venteo), **no aprovechable 1,5 %** del volumen geométrico (fondo, aspiración, lodos), factor estructural 0,97 (chapa, refuerzos internos, cuadernas; [EST]); densidades: gasoil 0,85 t/m³ (no verificado, 0,82–0,86), aceite 0,89–0,90, agua dulce 1,000, aguas negras 1,010, sentinas 0,95. Volumen geométrico = V_útil/(0,97·(0,98 − 0,015)).

| Tanque | Requisito (útil) | Cálculo | V geométrico adoptado | V neto (98 %) | Masa llena |
|---|---|---|---|---|---|
| Combustible (2 laterales simétricos) | **4 083 L** (300 MN a 21 kn, P_B,serv 934 kW, sfoc 0,215 kg/kWh de fichas de fabricante, reserva 20 %, A4-11) | 4 083/(0,97·0,965) = 4 362 L | 2 × 2 181 L | 2 × 2 073 L (4 146 L) | 3,525 t |
| Agua dulce | 150 L (11 personas, 24 h, 10 L/pers/día + 35 %; A4-01) → **200 L útiles** (autonomía 2 días de servicio, 4.6.3 lavabo) | 200/(0,97·0,98) | 210 L | 200 L | 0,200 t |
| Aceite lubricante limpio | 1 cambio completo de 2 motores (~2 × 45 L) + reposición | 120 L | 126 L | 120 L | 0,107 t |
| Aceite sucio | = aceite limpio (recolección de cambios) | 120 L | 126 L | 120 L | 0,108 t |
| Aguas negras | 11 personas × 4 usos × ~2,5 L/uso ≈ 110 L/día; sin MARPOL Anexo IV (< 400 GT y < 15 personas, a confirmar) | 120 L | 126 L | 120 L | 0,121 t |
| Aguas grises | lavabo y cocineta ≈ 70 % del agua de aseo | 100 L | 105 L | 100 L | 0,100 t |
| Sentinas y lodos | pozo central + lodos de filtros/separador, descarga a tierra | 100 L | 105 L | 100 L | 0,095 t |
| **Tanque de servicio diario** | **No se requiere**: cada motor se alimenta por línea independiente del tanque lateral de su banda (filtros/separadores de agua, retorno al mismo tanque, válvula de cruce); los tanques principales quedan a 1,4–1,9 m de altura, ≥ nivel de aspiración. Se recomienda sólo si C5 elige alimentación por gravedad. [criterio de ingeniería, a confirmar en C5] | – | – | – | – |
| **Lastre** | No se prevé (el trimado se controla con la posición de los tanques; ver A4-18) | – | – | – | – |
- **Cambios sobre A4-08 (porte bruto)**: combustible 3,471 → 3,525 t (se transporta el 98 % del tanque completo, incluido el no aprovechable); aceite de reserva 0,187 → 0,107 t (aceite limpio) ; agua dulce 0,148 → 0,200 t; residuos 0,100 → 0,424 t (negras + grises + aceite sucio + sentinas, todo lleno en la condición de proyecto). Δ de plena carga de diseño: **34,88 → 35,23 t (+1,0 %)** ⇒ T +0,9 cm (0,980 → 0,990 m a mar, 1,000 en dulce ≈ 1,00 m): dentro del margen de T total (A3-19). Si A3 prefiere mantener Δ 34,9 t, cae a 34,81 t en condición de salida (residuos vacíos) – ver A4-18.
- Volumen de combustible vs A4-11 (4 298 L): 4 362 L geométricos (+1,5 %) por el no aprovechable; A3 reservó 2 × 2,259 m³ = 4,52 m³ (cabe, +3,6 %).
- **Permeabilidades [EST, práctica tipo SOLAS II-1/HSC; no verificadas en `fuentes/`]**: tanques llenos 0 (líquido), vacíos 0,95; sala de máquinas/auxiliares 0,85; vacíos y acomodación 0,95; pañoles 0,60 (A5/C1 deben ratificarlas).
- Superficie libre: combustible máx. ρ·I_T = 0,145 t·m por tanque a ~97 % (tanques laterales angostos, 1,25 m); agua dulce 0,05; resto < 0,05 t·m. Suma de máximos 0,29 t·m ⇒ **−0,8 cm de GM** (Δ 34,8 t). Tanques al 98 % se toman como llenos (sin superficie libre); si se considerara la cámara de expansión: −1,4 cm. Efecto despreciable frente a GMt ≈ 2,9 m (C1 hará el cálculo completo).

## A4-15 | C0.4.2 | Criterios de disposición y material de los tanques
- **Combustible lejos del alojamiento**: tanques en el local de auxiliares E2 (x 2,5–5,0 m), a popa de la cabina (x 8,0–13,5 m) y de la sala de máquinas, **no debajo de espacios de alojamiento** (4.8.3, que formalmente solo rige para combustibles < 60 °C; el gasoil tiene punto de inflamación ≥ 60 °C [ISO 8217, no verificado en fuentes/], pero se adopta como criterio de proyecto). El puesto de reunión (4.6.2.10) debe quedar a proa de x ≈ 11 m, lejos de E2/E3.
- **Simetría y trimado**: dos tanques idénticos en bandas opuestas (TCG ± 2,36 m), consumo alternado o línea de cruce; con un tanque al 10 % y el otro al 100 % la escora es +2,3° (GM 2,9 m): **requiere operar con transferencia/cruce** (el sistema de combustible de C5 debe incluir bomba de trasiego y válvula de cruce). Líquidos sanitarios y aceite en pares aproximadamente simétricos (TCG residual ≤ 0,01 m).
- **Cofferdams**: (i) entre tanques de combustible y mamparo BH2 de sala de máquinas (x 5,5): el tanque se acorta de x = 5,4 (zona A3) a **x = 5,0** ⇒ cofferdam de 0,5 m (≥ 1 espaciado de cuaderna; a confirmar acceso); (ii) entre tanque y mamparo BH1 del servomotor (x 2,0): tanque desde x = 2,5 ⇒ 0,5 m; (iii) agua dulce no comparte mamparo con combustible ni aceite (E4 vs E2, separados por E3: ≥ 4,5 m); (iv) aceite limpio/sucio no comparten mamparo con agua dulce.
- **Accesos y bocas de hombre**: ≥ 1 boca de hombre por tanque de combustible ≥ 450 mm (óvalo 380 × 530 mm mínimo ISO), en la tapa superior, accesible desde la escotilla ESC_AUX de E2 (A3: brazola 450 mm, tapa estanca, 4.5); bocas de limpieza en tanques de agua dulce/sanitarios; tanques de combustible con rompeolas (flat bar perforados cada ≤ 1,0 m) y fondo con pendiente al pozo de purga.
- **Ventilaciones y llenado**: venteo de cada tanque de combustible por tubo con cuello de ganso/llama a cubierta abierta, en el costado de su banda (≥ 0,75 m sobre cubierta; [práctica ISO 10088/ABYC H-33, no verificadas en fuentes/]); llenado en cubierta de popa, boca a cada banda (conectada a las 2 secciones), derrame a recipiente; medición remota (sin visor de vidrio); válvulas de cierre rápido accesibles desde fuera del local; puesta a masa ≥ 2,5 mm² (4.8.2.4). Agua dulce: venteo con filtro; aguas negras: venteo a cubierta, bomba de descarga y válvula de tierra/mar.
- **Material**: **tanques de combustible integrales de aluminio 5083-H116** (parte de la estructura, 4.8.2.4 "integrados a la estructura del casco"). Justificación: (1) el casco es de aluminio (A4-02): sin interfaz galvánica ni peso extra de tanque independiente (≈ −0,3 t frente a un tanque aparte con soportes [EST]); (2) aprovecha el volumen en forma de V sin huecos; (3) compatibilidad con gasoil y soldabilidad; riesgos: la fuga de soldadura contamina el casco y el gasoil con agua/bacterias exige el pozo de purga (mitigación: pruebas de estanqueidad, recubrimiento no necesario en Al 5083 con gasoil). **Tanques pequeños de agua dulce, aguas negras y grises: independientes de PE rotomoldeado (o inox 316L el agua dulce)**: el aluminio no es apto para agua potable sin recubrimiento aprobado, la corrosión por aguas negras es severa y los volúmenes (100–200 L) no justifican chapa integral. **Aceite limpio y sucio: cajas de aluminio 5083 independientes** sobre el piso. **Sentinas/lodos: pozo integral** del casco.

## A4-16 | C0.4.3 | Módulo Python de tanques (reemplazo de Maxsurf Stability)
- `calculos/agente4/tanques/tanques.py`: clase `Espacio(nombre, x1,x2,y1,y2,z1,z2, fluido, rho, f_estr, llenado_max, inutil_frac)`; intersecta la caja con el polígono de cada cuaderna de `casco.py` (recorte de Sutherland-Hodgman y plano del espejo, 61 cuadernas por tanque, Simpson); `props(h, escora, asiento)` → V, LCG, TCG, VCG, I_T (momento de inercia de superficie libre, incluye traslación al centroide de la superficie), I_L; `tabla(n)` volumen-vs-sonda; `nivel_para_volumen`; `condicion(frac)` (masa, centros, ρ·I_T) para el cálculo de pesos/KG/FSM. Soporta escora y asiento arbitrarios (plano de superficie libre) para C1.
- `layout_A4.py`: define los tanques y los dimensiona dentro de las zonas de A3 (`construir_A3`) o con límites propios de A4 (`construir`, usado antes de que A3 publicara el arreglo). `run_tanques.py`: tablas y figuras; `cierre_tanques.py`: pesos, KG, LCG, trimado, FSM; `checklist_c044.py`: checklist.
- **Validación**: (1) suma de volúmenes de espacios hasta z = 0,98 m = 34,050 m³ vs `casco.hidrostaticas` 34,049 m³ (+0,00 %); (2) caja de prueba 1 × 1 × 1 m: V = 1,0000 m³, I_T al 50 % = 0,0833 m⁴ (exacto); (3) volumen conservado a 0/5/10/20° de escora (1 090,5 L) con TCG que crece al escorar.
- **Tanques resultantes** (en las zonas de A3; `resumen_tanques.csv`, `tanques_A4.json`, `tabla_<TANQUE>.csv` con 21 niveles cada uno, `tanques_planta_perfil.png`, `tanques_curvas.png`):

| Tanque | x m | y m | z m (tope) | V geom L | V neto 98 % L | LCG | TCG | VCG (lleno) |
|---|---|---|---|---|---|---|---|---|
| COMB_ES / COMB_BR | 2,50–5,00 | ±(1,95–3,20) | 0–1,93 (casco) | 2 181 | 2 073 | 3,76 | ±2,36 | 1,42 |
| ACEITE_LIMPIO (BR) / ACEITE_SUCIO (ES) | 3,55–4,15 | ±(0,40–1,20) | 0,90–1,16 | 126 | 120 | 3,85 | ∓0,80 | 1,03 |
| SENTINAS_LODOS | 8,80–9,40 | ±0,40 | 0–0,33 | 105 | 100 | 9,10 | 0 | 0,21 |
| AGUA_DULCE (ES) | 11,20–12,00 | 0,90–1,80 | 0–0,86 | 210 | 200 | 11,59 | +1,26 | 0,69 |
| AGUAS_NEGRAS (BR) | 10,30–11,10 | −1,80…−0,90 | 0–0,71 | 126 | 120 | 10,69 | −1,20 | 0,60 |
| AGUAS_GRISES (BR) | 11,40–12,20 | −1,80…−0,90 | 0–0,72 | 105 | 100 | 11,78 | −1,17 | 0,61 |
- Espacios de A3 (E1–E6, `espacios_A4.csv`): volúmenes hasta cubierta E1 20,8; E2 38,0; E3 (sala de máquinas) 48,9; E4 39,9; E5 29,0; E6 6,7 m³ (con permeabilidades [EST]).

## A4-17 | C0.4.4 | Checklist de verificación normativa del arreglo (Ordenanza 4-17: 4.4, 4.5, 4.6, 4.7, 4.8, 4.9 y Agregado 3)
Tabla completa también en `calculos/agente4/tanques/salida/checklist_C044.csv` (50 filas). "Estado" = situación al momento de escribir, con el arreglo de A3 (`verificaciones_c04.csv`: A3 declara cumplidos butacas 450 × 620, paso 1 020 mm, pasillo 0,60 m, h libre 2,00 m, salidas, pasillo lateral 1,19 m, barandas 0,90 m, regala 100 mm, puesto de reunión 3,90 m², inodoro, baterías 4.9.1/4.9.7; **A4 aún no re-verificó esas medidas**). Observaciones de A4 al arreglo actual: (a) pasillo central de cabina 0,60 m = ancho de puerta mínimo (4.6.2.4: igual al de las puertas): puertas laterales 0,70 m y de popa 0,80 m ⇒ **el pasillo debe ser ≥ 0,70–0,80 m** (A3 lo da por cumplido con 0,60 m); (b) puesto de reunión 3,90 m² frente a 3,85 m² requeridos (margen 1 %) y sin distancia declarada a E2/E3 (4.6.2.10); (c) visuales del timonel a las áreas de embarco no verificadas; (d) alarmas/instrumentos de 4.7.1–4.7.2 y la extinción fija 4.8.2.1 en E2/E3 sin definir; (e) tapas de cubierta de popa con brazola 450 mm (ESC_POP, ESC_AUX) en una zona de embarco que 4.4.2.1 pide sin obstáculos: aclarar con la Prefectura o llevar el acceso a los tanques al interior del casillaje.

| Art. | Requisito | Valor / límite | Cómo se verifica sobre el arreglo | Estado | Resp. |
|---|---|---|---|---|---|
| 4.4.1 | Cubierta de embarco expuesta, continua y completa de proa a popa; aberturas bajo cubierta solo con tapas al ras/escotillas o protegidas por casillaje estanco equivalente | continua proa-popa | Perfil/planta: cubierta sin escalones de espejo a roda (A3-20: trancanil continuo C1); listar aberturas de cubierta y su proteccion | A3-ok parcial (forma); aberturas pendientes | A3 |
| 4.4.2.1 | Cubierta corrida sin escalones, apendices ni obstaculos en las zonas de circulacion | sin obstaculos | Planta de cubierta: ubicar cornamusas, bitas, defensas, escotillas; verificar que ninguna invade pasillos ni areas de embarco | pendiente | A3 |
| 4.4.2.2 | Revestimiento antideslizante | si | Nota en el plano y especificacion de acabado (C3) | pendiente | A5 |
| 4.4.2.3 | Areas libres de embarco a proa y a popa y pasillos a ambas bandas hasta los accesos al casillaje | ancho >= 700 mm | Planta: medir ancho libre de pasillo entre trancanil/pasamanos y casillaje en cada banda (min sobre toda la longitud); con B 6,00 m y casillaje 0,85 B queda >= 0,45 m/banda: VERIFICAR (conflicto probable) | pendiente (riesgo) | A3 |
| 4.4.3 | Pasamanos firmes en areas de embarco y pasillos, a <= 1,5 m del borde de trancanil y altura >= 900 mm | h >= 0,90 m; <= 1,5 m del borde | Perfil y planta: cota de pasamanos, distancia al trancanil; fijaciones a estructura | pendiente | A3 |
| 4.4.4 | Sin borda; regala/umbral de trancanil <= 150 mm | 0 mm (A3-20); <= 150 mm | Seccion maestra: altura de regala | A3-ok (borda 0 mm) | A3 |
| 4.5 | En cubierta de trabajo: tapas enrasadas estancas con junta, fijacion que no sobresalga | enrasadas | Listar todas las tapas de cubierta (tanques, sala de maquinas, pañol): tipo enrasado y estanco | pendiente | A3 |
| 4.5 | Pasahombres y otras aberturas en cubierta: tapas abisagradas estancas con maniguetas; brazolas >= 450 mm | brazola >= 450 mm | Idem; aberturas fuera de la zona de circulacion o dentro del casillaje; aclarar con PNA la compatibilidad con 4.4.2.1 (preferible acceso a tanques/maquinas desde dentro del casillaje) | pendiente (interpretacion) | A3/A4 |
| 4.5 | Puertas exteriores estancas con maniguetas, ancho >= 600 mm | >= 600 mm | Planta del casillaje: ancho libre de cada puerta exterior | pendiente | A3 |
| 4.5 | Umbral de puertas: Rio de la Plata exterior / maritima 450 mm; Rada, Ria o Rio de la Plata interior 300 mm (puerta de cabina en crujia del mamparo popel: -50 mm admitido) | >= 450 mm (se adopta el mayor: zona I) | Perfil: altura del umbral sobre cubierta de cada puerta | pendiente | A3 |
| 4.5 | Resistencia de puertas equivalente a la superestructura | equivalente | Especificacion estructural (C3) | diferido C3 | A3 |
| 4.6.1 | Timonera con vision clara de toda la zona de embarco/desembarco y de tripulantes que auxilian | vision total | Perfil/planta: trazar visuales del timonel (ojo a 1,6 m del piso) a las areas de embarco de proa y popa y a ambas bandas; zonas ciegas < 0 | pendiente | A3 |
| 4.6.2 | Espacios de acomodacion cerrados y ventilados con asientos suficientes | 11 asientos (8 practicos + 3 tripulantes) | Contar butacas = 11 en planta; ventilacion HVAC o natural | pendiente | A3 |
| 4.6.2.1 | Butaca: ancho >= 450 mm; longitud 620 mm perpendicular al respaldo por persona; >= 400 mm entre personas; >= 120 mm entre persona y respaldo siguiente | 450 x 620 mm; 400 mm; 120 mm | Planta de cabina acotada con modulo de butaca; medir paso y distancias | pendiente | A3 |
| 4.6.2.2 | Personas sentadas en maniobra/navegacion (diseño sin circulacion en pasillos internos) | sentadas | Plan de uso/operacional (no geometrico) | informativo | A5 |
| 4.6.2.3 | Chalecos salvavidas disponibles (p. ej. bajo butacas) | 100 % personas | Nota en plano: 12 chalecos SOLAS (peso en A4-01) | pendiente | A3 |
| 4.6.2.4 | Pasillos internos longitudinales/transversales/de servicio = ancho de puertas de acceso al casillaje; neto >= 500 mm | >= 500 mm y >= ancho de puerta | Planta de cabina: ancho neto min. de cada pasillo | pendiente | A3 |
| 4.6.2.5 | Al menos 2 puertas/salidas de emergencia en cabina, una a proa y otra a popa de los locales con personas (una puede ser ventana destacable); si no, salida por techo >= 0,25 m2 | 2 salidas (proa y popa) | Planta/perfil: ubicar salidas, separacion longitudinal, acceso libre desde cada butaca | pendiente | A3 |
| 4.6.2.6 | Salidas en mamparos: ancho >= 500 mm, alto >= 700 mm | >= 500 x 700 mm | Medir en alzado | pendiente | A3 |
| 4.6.2.7 | Cierres de salidas de emergencia de accionamiento facil desde ambos lados; senalizacion e iluminacion de emergencia; vidrios inastillables | si | Nota/especificacion (C4) | diferido C4 | A5 |
| 4.6.2.8 | Altura de cabina >= 1 980 mm en todo espacio de transito | >= 1,98 m | Perfil: altura libre cabina (cubierta-cielorraso) en todo punto de transito; incluir viga de cielorraso | pendiente | A3 |
| 4.6.2.9 | Cartel con cantidad maxima de personas visible en cabina | 11 personas | Nota en plano | informativo | A5 |
| 4.6.2.10 | Puesto de reunion en cubierta, junto a la balsa y alejado de espacios de motores y tanques de combustible: >= 0,35 m2/persona | >= 3.85 m2 (11 personas) | Planta de cubierta: area libre del puesto de reunion; distancia a ER (x 1,5-6,6 m) y tanques de combustible (x 7,2-8,9 m); sugerido a proa de x > 12 m | pendiente | A3 |
| 4.6.2.11 | Prueba de evacuacion en <= 3 min (Agregado 4) | 180 s | Estimar tiempo de salida desde la peor butaca por pasillo/puerta (modelo simple de caudal); verificar prueba en C4 | diferido C4 | A4 |
| 4.6.3 | Inodoro y lavabo si el viaje redondo supera 1 h | obligatorio (viaje redondo ~ 12 h) | Planta: ubicar sanitario con lavabo; conectar a tanques de aguas negras y grises (A4-13) | pendiente | A3 |
| 4.7.1 | Dos motores / dos vectores de propulsion; alarmas visual y sonora (baja presion aceite, alta temperatura agua) en gobierno y sala de maquinas | 2 motores; alarmas en 2 sitios | Planta SM: 2 motores en crujia simetrica; panel de alarmas en timonera y SM | A4-ok parcial (2 x 519 kW); paneles pendientes | A3/A4 |
| 4.7.2 | Arranque/parada independiente por motor desde gobierno y desde el motor; instrumentos rpm, presion aceite, temp. agua, carga de baterias | si | Esquema de instrumentos (C5); acceso al motor desde pasillo | diferido C5 | A4 |
| 4.7.3 | Defensas de popa si la propulsion se proyecta a popa del espejo | no aplica (helices bajo casco, ejes en linea) | Confirmar que helices/timones no sobresalen del espejo (timones detras de helice con mecha 0,4 m a proa del espejo) | A4-ok (no aplica) | A3 |
| 4.8 (aplicabilidad) | Aplica solo a motores con combustible de punto de inflamacion < 60 C: el gasoil (>= 60 C) queda fuera; se adoptan igualmente las practicas de 4.8.2.1-4.8.4 como criterio de diseño seguro | gasoil: no aplica formalmente | Confirmar combustible (gasoil, no nafta) en memoria; justificar practica adoptada | A4-ok | A4 |
| 4.8.1 | Max. 12 personas con motor interno y combustible < 60 C | 11 personas, gasoil | no aplica | n/a | - |
| 4.8.2.1 | Sistema fijo de extincion en local de motores, accionado desde fuera (practica adoptada) | si | Nota en plano: agente y mando exterior; cierre de ventilaciones | pendiente | A3/A4 |
| 4.8.2.2 | Sin cierre a distancia de ventilaciones: capacidad de extincion >= 125 % | 125 % o cierre remoto | Decidir cierre remoto de ventilaciones (preferible) | pendiente | A4 |
| 4.8.2.3 | Artefactos electricos en locales de motores/tanques aptos para atmosfera inflamable (practica adoptada; gasoil: ignition protected recomendado) | tipo apto | Especificacion electrica (C5) | diferido C5 | A4 |
| 4.8.2.4 | Tanques de combustible externos fijados permanentemente o integrados a la estructura; no acero sin tratar/PRFV/galvanizado; puesta a masa con cable >= 2,5 mm2 | integral aluminio 5083 (A4-13) | Planos de tanque: integral al casco con mamparos; cable de masa | A4-ok (decision) | A4 |
| 4.8.3 | Motores/tanques de combustible no debajo de espacios de alojamiento (criterio de diseño aunque no aplica formalmente a gasoil) | tanques bajo cubierta principal; cabina sobre cubierta | Perfil: relacion vertical entre tanques (z <= 1,30 m) / ER y cabina (sobre cubierta z = 2,45 m); si PNA lo aplicara por analogia → vacio y cofferdams entre ambos | pendiente (riesgo, ver Debate) | A3/A4 |
| 4.8.4 | Deteccion automatica de gases inflamables con alarma en gobierno; interlock de arranque con ventiladores (practica adoptada para SM; gasoil: sensor de humo/temperatura recomendado) | si | Esquema de seguridad (C4/C5) | diferido C4/C5 | A4 |
| 4.8.5 | Deteccion de incendio con retardo de disparo >= 30 s y alarma sonora y visual | 30 s | Esquema (C4) | diferido C4 | A4 |
| 4.9.1 | Arranque de cada motor con 2 baterias o grupos, >= 10 intentos de 6 s, conmutables | 4 baterias (65 kg c/u en rosca) | Planta SM: ubicar 4 baterias (2 por motor) en cajas ventiladas | A4-ok (peso); ubicacion pendiente | A3 |
| 4.9.2 | Bateria de reserva solo para radio e iluminacion, en la posicion mas alta posible | si | Perfil: ubicar en timonera/techo del casillaje | pendiente | A3 |
| 4.9.3 | Baterias en recipientes plasticos trincados y en espacios con ventilacion adecuada | si | Planta: cajas de baterias con ventilacion | pendiente | A3 |
| 4.9.4 | Generador/alternador acoplado a cada motor propulsor | 1 alternador por motor | Especificacion (C5) | A4-ok | A4 |
| 4.9.6 | Instalacion con conductores navales, protecciones y voltimetro/amperimetro | si | Especificacion (C5) | diferido C5 | A4 |
| 4.9.7 | Baterias e interruptores a cuchilla no en local de motor naftero/tanques de nafta ni en espacios de acomodacion: aislados | baterias fuera de la cabina | Planta: caja de baterias en SM/pañol aislado, no en la cabina | pendiente | A3 |
| Ag.3 zona I | Publicaciones: cartas de la derrota, Codigo Internacional de Señales, cuadro de señales salvavidas, tablas de mareas | SI | Lista de equipo (C4) y estiba en timonera | diferido C4 | A5 |
| Ag.3 zona I | Instrumental: VHF con segundo equipo independiente, radar, barometro, compas magnetico, reloj de mamparo, limpiaparabrisas, sonda ecoica, AIS | SI | Planta de timonera: ubicar consolas, mastil de radar, antenas | pendiente | A3 |
| Ag.3 zona I | Señalizacion: 2 linternas de mano (3 elementos), megafono, reflector orientable desde timonera 360 gr | SI | Nota/estiba; reflector en techo timonera | pendiente | A3 |
| Ag.3 zona I | Salvamento: balsa inflable para 100 % de personas con zafa hidrostatica; chalecos SOLAS 100 %; 4 aros (2 con guindola luminosa); pirotecnia (Ord. 2-87) | balsa 12 pers.; 12 chalecos; 4 aros | Planta de cubierta: cuna de balsa con zafa, area libre de lanzamiento, aros a ambas bandas | pendiente | A3 |
| Ag.3 / 6.1 | Dispositivo articulado de recuperacion de hombre al agua; comunicacion con timonera; reflector articulado >= 25 m; luz propia; bichero y cabo de guia | SI | Planta de cubierta: ubicar pescante/grua y reflector; linea de comunicacion con timonera; no invade pasillos 700 mm | pendiente | A3 |
| Ag.3 zona I | Lucha contra incendio y contra inundacion: derogado por Ord. 03/05 y 08/99 (remite a normas vigentes) | n/a (ver C4) | Referir a C4 (equipo de seguridad) | diferido C4 | A5 |
| Ag.3 | Amarre y fondeo: suprimido por V.R. 3/01 (se define en C4) | n/a (ver C4) | Caja de cadenas en pañol de proa (A4-13) | diferido C4 | A3 |

## A4-18 | C0.4.6 (parte A4) | KG, LCG y trimado finales con las posiciones reales de tanques y centros de A3
Datos: rosca y porte bruto no líquido con los **centros propuestos por A3** (`arreglo_general.json`, `centros_propuestos_t`: rosca LCG 8,655 m = 0,444 Lw, KG 1,813 m; en A4-08 eran 8,19 m = 0,420 Lw y 1,72 m), líquidos con los centros reales de A4-16 por nivel; equilibrio (calado, asiento) con `casco.py` (V = Δ/1,025, LCB = LCG). `cierre_kg_lcg_trim_c04.txt`, `condiciones_carga_c04.csv`, `tabla_pesos_centros_c04.csv`.

| Condición | Δ t | LCG m (/Lw) | KG m | T m (Ppp / Ppr) | LCG − LCB | Asiento | KMt | GMt sólido (con SL) |
|---|---|---|---|---|---|---|---|---|
| Plena carga de diseño (consumibles 100 %, residuos 100 %) | 35,235 | 8,269 (0,4241) | 1,821 | 0,990 (0,961 / 1,020) | +0,178 m = **+0,91 % Lw** | **5,9 cm por proa** (0,18°) | 4,763 | 2,94 m |
| **Salida** (consumibles 100 %, residuos 0 %) | 34,810 | 8,262 (0,4237) | 1,836 | 0,985 (0,957 / 1,013) | +0,168 m = **+0,86 % Lw** | **5,6 cm por proa** | 4,763 | 2,93 m (SL 0) |
| Media carga (50 %) | 33,082 | 8,503 (0,4360) | 1,839 | 0,970 (0,901 / 1,039) | +0,403 m = +2,07 % | 13,8 cm por proa | 4,598 | 2,76 (2,75) m |
| Llegada operativa (comb. 25 %, agua 50 %) | 32,324 | 8,634 (0,4428) | 1,848 | 0,963 (0,872 / 1,054) | +0,532 m = +2,73 % | 18,2 cm por proa | 4,512 | 2,66 (2,66) m |
| **Llegada** (consumibles 10 %, residuos 100 %) | 31,741 | 8,714 (0,4469) | 1,862 | 0,958 (0,854 / 1,062) | +0,610 m = **+3,13 % Lw** | **20,8 cm por proa** (0,61°) | 4,458 | 2,60 (2,59) m |
- **Salida**: cierra dentro de ±1 % Lw (criterio de A3/A4-05; el objetivo estricto de ±0,5 % no se cumple). **Llegada: no cierra** (+3,1 % Lw): la rosca de A3 tiene el LCG 0,47 m más a proa que el supuesto de A4-08 (motores en x 6,0–8,5 en vez de 4,3 m; cabina x 8,0–13,5), y el consumo de combustible (tanques a popa, x 3,76 m) corre el LCG a proa 0,45 m. KG sube de 1,65 a **1,82–1,86 m** (+0,17 m: rosca +0,09 m por las alturas de A3 [mástil, equipo de navegación a 5,4 m, piso de cabina 2,55] y combustible con VCG 1,42 en lugar de 0,55 m).
- **Potencia** con Δ 35,23 t, LCG/KG anteriores y geometría real: MCR requerida 1 039 kW (+0,1 % vs 1 038 kW) ⇒ no cambia. τ = 4,06°, Lk/Lw = 1,00.
- **Alternativas estudiadas** (`cierre_tanques.py`): (A) repartir parte del combustible en un tanque central bajo el piso del pasillo de E3 (hasta 3,3 m³, x ≈ 6,7–7,4 m): **no mejora** (llegada +3,15…3,21 % y salida +1,2…+1,8 %), porque ese tanque sigue a popa del LCG; (B) mover 1 m a popa el bloque maquinaria/electricidad (5,5 t) cambia el LCG −0,81 % Lw (insuficiente por sí solo); (C) trimado en llegada de 0,6° por proa es operativamente aceptable (calado de proa +8 cm, calado en el espejo 0,854 m a Δ 31,7 t) pero el criterio ±1 % no se cumple. **Propuesta A4**: A3 debe correr el LCG de la rosca ≈ 0,3–0,4 m a popa (p. ej. cabina y consola 0,5 m a popa, ER/motores 0,5 m a popa dentro de E3, mástil/equipo de proa a popa) **y/o** subir el LCB del casco a ≈ 0,425–0,43 Lw (casco con volumen algo más a proa); con ambos, salida y llegada quedan en ≈ ±1 % Lw. Mientras tanto se adopta el LCG de salida (8,26 m = 0,424 Lw) para resistencia: Savitsky con LCG más a proa es mejor (menor trimado).
- GMt sólido 2,6–2,9 m (KMt 4,5–4,8): **sigue siendo muy alto** (rolido rápido); no es resultado de C1.

## Debate con Agente 3 (C0.4)
**Leídos**: `calculos/agente3/salida_c04/arreglo_general.json`, `mamparos_espacios.csv`, `verificaciones_c04.csv` (A3 trabaja en paralelo; `equipo/decisiones_agente3.md` aún sin sección C0.4: **pendiente de ratificación de A3**).
1. **Aceptado**: ubicación de los tanques en las zonas de A3 (combustible lateral en E2, agua dulce y sanitarios en E4, sentinas en E3) y los centros de rosca de A3 para los cálculos de A4-18.
2. **Conciliaciones pedidas a A3**: (a) combustible: A3 zonas TF_E/TF_B x 2,5–5,4, z ≤ 1,85, V 2,259 m³ c/u; A4 usa x 2,5–5,0 (cofferdam 0,5 m al BH2), altura hasta z = 1,93 m para 2,181 m³ geométricos c/u (≈ 0,55 m bajo cubierta, A3 pedía 0,6 m): ¿acepta? (b) **solapamiento A3**: la zona TAC de aceite (x 2,3–3,0, y −1,2…−0,4) invade el grupo electrogeno GEN (x 2,3–3,5, y −1,45…−0,55) ⇒ A4 movió aceite limpio a babor (x 3,55–4,15) y creó el tanque de aceite sucio en estribor (x 3,55–4,15, y 0,4–1,2), entre GEN/TAB y las baterías (x 4,2–5,2): ¿A3 lo incorpora al arreglo? (c) agua dulce: A4 pide **200 L** (no 150) y negras 120 L (A3: 100) y grises 100 L: las zonas de A3 admiten; los tanques pequeños sobresalen del piso de E4 (z 0,7) hasta 0,71–0,86 m: ¿aceptable?; (d) **sentinas/lodos 100 L**: no estaba en el arreglo; A4 lo pone en el pozo central de E3 (x 8,8–9,4): reservar sin interferir con los motores (x 6,0–8,5) y la escalera ESC_SM (x 8,7–9,9, y 0): **posible conflicto**, mover a x 9,9–10,0 o al otro lado.
3. **Trimado (A4-18) – punto principal**: con el arreglo actual la llegada tiene LCG 3,1 % Lw a proa del LCB (21 cm por proa). Pedido: mover masas a popa o subir LCB (ver A4-18) y devolver nuevos centros; A4 recalcula. Opciones no recomendadas: lastre o tanque de trimado (+peso muerto).
4. **Objeciones de A4 al arreglo**: (i) tanques de combustible contra el costado (y_ext 3,2 m = hasta el casco): sin doble costado, colisión/varada pueden perforar el tanque: A4 acepta por tratarse de aluminio integral de un casco de B 6 m, pero recomienda longitudinal a 0,2–0,3 m del forro (vacío/pañolete de 0,3 m en el costado) si el volumen lo permite (hoy 4,36 m³ geom vs 4,52 de zonas ⇒ margen 3,6 %: no alcanza para el doble costado salvo ampliar z o x); (ii) pasillo central de cabina 0,60 m vs puertas 0,70–0,80 m (4.6.2.4); (iii) tapas de cubierta de popa con brazola 450 mm vs 4.4.2.1 (obstáculos en zona de embarco); (iv) E2 junta tanques de combustible, grupo electrogeno, baterías y tableros: separación contra incendio y ventilación forzada en E2 (con extractores aptos), y baterías aisladas (4.9.7) en caja ventilada dentro de E2 (no en cabina): bien.
5. **Pedidos de A3 a A4 que quedan cerrados**: Savitsky real (A4-13: MCR sin cambio, 2 × 519 kW), KG/LCG con tanques reales (A4-18), requisitos de volúmenes (A4-14), módulo de tanques (A4-16), checklist (A4-17). **Volumen de apéndices** (skeg/timones): no calculado por A4 (≈ 0,3–0,5 m³ estimado por A3; baja el calado 0,5–1,5 cm): queda en C1.
6. Estado: A4-13…A4-18 **propuesta; pendiente de ratificación de A3** (conciliar puntos 2 y 3).

## A4-19 | Control de fuentes: sin datos de combustible del Excel de Ana
Decisión de la alumna: **no usar los datos de combustible/autonomía de su Excel**. Verificación (`calculos/agente4/tanques/verifica_sin_excel.py`): el combustible de A4 sale de **P_B,serv de Savitsky × sfoc 0,215 kg/kWh** (192–225 g/kWh de fichas de fabricante: Scania, MAN, MTU en `fuentes/motores_preliminar.md`), tiempo de 300 MN a 21 kn y reserva 20 %; la comprobación contra la lancha comparable usa **BWB Pilot 20 WP (150 L/h a 22 kn, ficha del fabricante, F01 fila 14)** y no el Excel. `muestra.py` lee del CSV de Ana solo LOA, BOA, Calado, Desplazamiento, LSW, KW_instalada, V_servicio y Material (regresiones de contraste de Δ y potencia instalada, que **no entran** en el cierre ni en los tanques); **no lee** Combustible_lts ni Autonomia_MN. `run_caso_base.py` solo imprime "autonomía" calculada. Nota: el contraste "muestra ≈ 11 L/MN → 3 300 L" de A4-04 proviene de A3-05, que ya usa solo fichas F01 (`c0_muestra.py`). Si la alumna desea eliminar también esos datos no combustibles (Δ, potencia instalada), `muestra.py` filtra por `src.startswith("F01")` en una línea; hoy no se hace porque son regresiones de contraste.

## Para el Agente 5 (informe, Sección 4: tanques, espacios y verificación normativa; Sección 2: potencia)
- Tablas: `calculos/agente4/tanques/salida/resumen_tanques.csv` (volúmenes y centros), `tabla_<TANQUE>.csv` (volumen–sonda–LCG–TCG–VCG–I_T–momento de superficie libre; 21 niveles), `espacios_A4.csv`, `condiciones_carga_c04.csv` y `tabla_pesos_centros_c04.csv` (pesos y centros por condición), `checklist_C044.csv` (50 filas, columna "cómo se verifica"), `salida_savitsky_real.txt` (sensibilidad de potencia).
- Figuras: `tanques_planta_perfil.png`, `tanques_curvas.png` (volumen vs sonda, centros y superficie libre del tanque de combustible).
- DXF/plano: dibujar los tanques con `tanques_A4.json` (cajas x1,x2,y1,y2,z1,z2 intersectadas con el casco; para el DXF usar los polígonos de `Espacio._poly_caja`).
- Texto para el informe: A4-14 (requisitos), A4-15 (criterios y material), A4-17 (verificación normativa), A4-18 (KG/LCG/trimado).
- Scripts del modelo de tanques a entregar (C0.5.2): `calculos/agente4/tanques/*.py` (+ `calculos/agente3/casco.py`).

## Pedidos al Agente 2 (nuevos, C0.4)
1. Verificación de: ISO 10088 (sistemas de combustible), ABYC H-33/H-24, y reglas de BV/ABS/DNV para tanques integrales de aluminio 5083 (rompeolas, pruebas, acceso); ISO 8217 (punto de inflamación y densidad del gasoil marino).
2. Permeabilidades de espacios y tanques de embarcaciones pequeñas (SOLAS II-1 Reg. 35-1/ HSC Code 2000 cap. 2).
3. Ordenanzas de Prefectura sobre aguas residuales y sentinas para embarcaciones < 400 GT y < 15 personas (MARPOL Anexo I/IV, u otra norma aplicable, no verificada) y requisitos de tanque de aguas negras/grises.
4. Confirmación con la Prefectura de la interpretación de 4.4.2.1 vs 4.5 (brazolas de 450 mm en cubierta de embarco) y de la aplicación por analogía de 4.8.3 al gasoil.
5. Peso y volumen real de aceite de cárter de los motores elegidos (Scania DI13 / Volvo D16MH) y de los filtros/separadores Racor.


---
# C0.3.6 / C0.4.6 – Ratificación final de A4 sobre el arreglo y casco actualizados (A3-30)
Reproducir: `cd calculos/agente4/tanques && python3 run_tanques.py && python3 cierre_tanques.py && python3 checklist_c044.py`, luego `cd ../cierre_c0 && python3 cierre_c0_final.py` (salidas en `tanques/salida/` y `cierre_c0/salida/`). Los módulos leen `casco_params.json` y `arreglo_general.json` de A3 directamente; no hizo falta modificarlos. Casco: LCB 0,430 Lw, cabina 0,5 m a popa (x 7,5–13,0), motores x 6,0–8,5 con reductor angular, ejes 8,5°.

## A4-20 | Ratificación del cierre (estado: **acordada con Agente 3**)
- **Δ, T, LCG−LCB, KG** (salida/llegada): idénticos a `condiciones_carga_c04_A3.csv` (12 magnitudes comparadas, dif. 0,000; `cierre_c0/salida/comparacion_A3_A4.csv`). Salida: Δ 34,810 t, T 0,972 m (Tpp 1,014 / Tpr 0,930), LCG 8,171 m = 0,419 Lw, LCG−LCB −0,219 m = −1,13 % Lw (8,4 cm por popa), KG 1,853 m. Llegada (10 %): Δ 31,741 t, T 0,946 m, LCG 8,615 m = 0,442 Lw, LCG−LCB +0,205 m = +1,05 % Lw (7,1 cm por proa), KG 1,878 m. Plena carga: Δ 35,234 t, −1,06 % Lw; media carga +0,03 %; llegada operativa +0,67 %. **Todas las condiciones dentro de ±1,13 % Lw** (criterio ±1 % de A4-05/A4-18: la salida lo excede en 0,13 % Lw = 2,5 cm de asiento; se acepta como trimado por popa moderado, ver nota). El objetivo estricto ±0,5 % no se cumple en salida ni llegada (rango de LCG por consumo de combustible 0,44 m = 2,2 % Lw con combustible a popa).
- **Nota sobre GMt**: A3 informa KMt 4,693 m (casco sin asiento, T 0,98 m) y GMt 2,98 m; el GMt sale de KMt = 4,834 m del equilibrio **con el asiento real por popa** (el volumen de cuña de popa aumenta BMt). Con quilla paralela GMt sólido de salida sería ≈ 2,84 m. Ambos son preliminares (C1 evalúa estabilidad); el valor alto (rolido rápido) persiste.
- **Tanques sin solapes**: 132 pares (tanques entre sí, vs equipos, vs motores de `arreglo_general.json`, cajas rectas sin recorte del casco): **ninguno**; ningún tanque cruza un mamparo estanco. Volúmenes: combustible 2 × 2 181 L geom. (4 146 L netos al 98 %, **4 083 L útiles** = 3,47 t); agua dulce 200 L; negras 120; grises 100; aceite limpio/sucio 120/120; sentinas 100.
- **Potencia** (Savitsky acotado, b 5,15, β 19,14°, Δ 35,23 t): eje 8,5° + rocker 1,4° = 9,9° ⇒ **MCR 1 034 kW con ηG 0,97 (−0,4 %)**; con ηG 0,96: 1 045 kW (+0,6 %); con 0,95: 1 056 kW (+1,7 %); eje directo 11,1°: 1 028 kW. 4.11: velocidad a 90 % de 1 038 kW = 23,2 kn (ηG 0,97) / 23,0 kn (0,96): **cumple**. **Se mantiene 2 × 519 kW**; el reductor angular tiene ηG ≈ 0,96–0,97 [EST, a confirmar con la ficha del fabricante]; la diferencia queda dentro del margen de servicio (15 %). Peso extra del reductor angular ≈ 0,05–0,10 t por línea [EST], absorbido por el margen de diseño de rosca (3,87 t); LCG sin cambio apreciable (< 0,01 Lw).
- **Checklist normativo (50 filas)** sobre el arreglo final: **25 cumple, 0 no cumple, 25 a verificar en etapa posterior** (`cierre_c0/salida/checklist_C044_final.csv`: columnas `estado_final` y `evidencia_arreglo_final`). Los 25 pendientes son de C3/C4/C5 (estructura, especificación, alarmas, detección, MOB, equipos) o de interpretación de la Prefectura: brazolas de 450 mm vs 4.4.2.1 (filas 4.4.2.1 y 4.5 pasahombres). La fila 4.8.3 pasa a "cumple" (tanques a x ≤ 5,0 m, a popa de la cabina; gasoil). Fuera del checklist: cobertura de hélice 0,36 D (< 0,5 D) = riesgo de ventilación, para C2.
- **Pedido de A3 (reductor angular)**: no hay en `fuentes/` la ficha del ZF 665 angular ni la altura cigüeñal–cárter de DI13/D16MH: siguen [EST] (descenso 0,22 m, 0,55 m) ⇒ nuevo pedido al Agente 2.
- **Pedido de A3 (contraste Series 62/Mercier a 12–16 kn)**: **NO cerrado**. Mercier–Savitsky solo vale para Fn∇ 1–2 (10,8–21,6 kn) y es una cota alta (A4-09, +40 a +81 %), sin coeficientes de Series 62 en `fuentes/`; la autonomía a 15–16 kn es una cota basada en Savitsky acotado.

## Debate con Agente 3 (C0.4.6) – ratificación
- Ratifico A3-30: LCB 0,430 Lw + cabina 0,5 m a popa cierra el trimado; mis números re-ejecutados coinciden con `condiciones_carga_c04_A3.csv` y `valores_finales_C0.md`. Los scripts de A3 importan mis módulos y mis scripts leen sus JSON: coincidencia **no independiente en cuanto a datos de entrada**, pero sí en la verificación de equilibrio (mi `fsolve` con `casco.py`).
- Reservas: (a) trimado de salida 0,13 % Lw sobre el ±1 %; (b) escotillas de motor 1,9 m para un conjunto de 2,5 m (extracción inclinada) a confirmar con el fabricante; (c) brazolas vs 4.4.2.1 a la Prefectura; (d) cobertura de hélice y ventilación en C2.

## Valores finales C0 – ratificados por A4
| Variable | Valor A4 | Valor A3 (`valores_finales_C0.md`) | Dif. |
|---|---|---|---|
| LOA / Lw / B / b máx / D | 21,00 / 19,50 / 6,00 / 5,45 / 2,45 m | ídem | 0 |
| T casco (mar 1,025) / T total con hélices | 0,98 / 1,15 m | ídem | 0 |
| Δ de diseño (cierre ascendente rosca + DW) | 34,88 t (∇ 34,03 m³) | 34,88 t | 0 |
| Rosca / LCG / KG | 29,64 t / 8,57 m (0,439 Lw) / 1,831 m | 29,64 t / 8,57 m / 1,83 m | 0 |
| Δ salida (consumibles 100 %, residuos 0) / plena carga (residuos 100 %) / llegada 10 % | 34,81 / 35,23 / 31,74 t | 34,81 / 35,23 / (31,74) | 0 |
| LCG salida / llegada | 8,171 m (0,419 Lw) / 8,615 m (0,442 Lw) | 8,17 / 8,62 m | 0 |
| LCB (T 0,98) / LCG−LCB salida / llegada | 8,385 m (0,430 Lw) / −1,13 % / +1,05 % Lw | ídem | 0 |
| KG salida / llegada | 1,853 / 1,878 m | ídem | 0 |
| KMt / GMt sólido salida / llegada | 4,834 / 2,98 y 4,517 / 2,64 m (KMt de equilibrio con asiento; sin asiento 4,693 m) | KMt 4,693 (tabla) y GMt 2,98 / 2,64 | **mismo GMt; A3 tabula KMt sin asiento. Vale GMt con asiento, ambos preliminares** |
| PE / R a 21 kn | 446 kW / 41,3 kN | 446 kW / 41,3 kN | 0 |
| P_B calma / con margen 15 % | 809 / 930 kW | ídem | 0 |
| MCR instalada | 2 × 519 = 1 038 kW (requerida 1 034–1 045 kW, ηG 0,97–0,96) | 1 038 kW (1 034) | 0 |
| V al 90 % MCR (4.11) | 23,1 kn | 23,1 kn | 0 |
| Combustible útil / tanque geom. | 4 083 L (3,47 t) / 4 362 L | ídem | 0 |
| Consumo a 21 kn | 11,1 L/MN (232 L/h) | ídem | 0 |
| Tanques de servicio | agua 200, negras 120, grises 100, aceite 120+120, sentinas 100 L | ídem | 0 |
| Checklist 50 filas | 25 cumple / 0 no cumple / 25 a verificar | (A3: `verificaciones_c04.csv`, 21 filas, 20 cumple, 1 riesgo C2) | complementarios |
Valores no cerrados: Series 62/Mercier a 12–16 kn; fichas reales de reductor angular, motor y ηG; cobertura de hélice (C2); GMt/estabilidad (C1).

## Para el Agente 5 (C0.4.6) – archivos exactos (rutas desde `calculos/agente4/`)
- **Pesos y centros**: `tanques/salida/tabla_pesos_centros_c04.csv` (todos los ítems por condición: plena carga, salida, media, llegada operativa, llegada), `tanques/salida/condiciones_carga_c04.csv` (Δ, LCG, KG, T, asiento, KMt, GM por condición), `tanques/salida/cierre_kg_lcg_trim_c04.txt`, `salida/tabla_pesos_centros_final.csv` (A4-08, rosca/DW de referencia sin arreglo).
- **Tanques**: `tanques/salida/tanques_A4.json`, `resumen_tanques.csv/.txt`, `tabla_<TANQUE>.csv` (8 tablas de sondaje/volumen/centros/superficie libre), `espacios_A4.csv`, `tanques_planta_perfil.png`, `tanques_curvas.png`, `validacion.json`.
- **Curva R–V y potencia**: `salida/curva_R_PE_V_opcionB.png`, `salida/resultados_cierre_final_opcionB.txt` (tabla R, P_E, P_B por velocidad), `tanques/salida_savitsky_real.txt`, `cierre_c0/salida/cierre_c0_final.txt` (sensibilidad ηG y ángulo de eje; 4.11).
- **Checklist normativo (50 filas, final)**: `cierre_c0/salida/checklist_C044_final.csv` (el inicial está en `tanques/salida/checklist_C044.csv`).
- **Comparación A3–A4**: `cierre_c0/salida/comparacion_A3_A4.csv`. Tabla única de valores: la sección "Valores finales C0 – ratificados por A4" de este archivo (coincide con `calculos/agente3/salida_c04/valores_finales_C0.md`).
- Texto: A4-13 a A4-20. Para el informe: GMt alto (≈ 3 m) es preliminar; la autonomía a 15–16 kn es cota; los 25 puntos del checklist pendientes son de C3–C5.

## Pedidos al Agente 2 (nuevos, C0.4.6)
- Ficha del reductor angular ZF 665 (o equivalente): peso, descenso del eje de salida, rendimiento ηG; altura cigüeñal–cárter y peso de Scania DI13 / Volvo D16MH; coeficientes de Series 62/Compton para 12–16 kn.


---
# Respuesta a revisión C0 (R-xx) – Agente 4 (2026-12-05)
Reproducir: `cd calculos/agente4/revision_c0 && python3 canon_c0.py && python3 tanques_dxf_maxsurf.py` (salidas en `revision_c0/salida/`: `canon_c0.txt`, `tanques_espacios_3d.dxf`, `tanques_maxsurf.csv`). R-05..R-08, R-10, R-12: Agente 3. **Estado de todo lo de esta sección: propuesta A4 (pendiente de ratificar A3); no cambia ningún resultado de A4-20, solo fija definiciones.**

## Tabla "Valores canónicos C0" **v2 (piso de cabina z = 2,95 m, R-06)** (única; el Agente 5 usa SOLO estos valores en informe y planos; v1 con piso 3,05 m queda anulada)
> **Cambios v1 → v2 (A4, `calculos/agente4/revision_c0/cierre_piso295.py`, salida en `revision_c0/salida_piso295/`)**: se aplica dz = −0,10 m a los VCG de los 7 ítems apoyados en el piso de cabina (6,63 t): superestructura (4,05→3,95), HVAC (3,40→3,30), butacas/habilitación (3,55→3,45), navegación/mástil (6,00→5,90), personas y equipaje (3,85→3,75), equipos de seguridad (2,951→2,851), víveres (3,50→3,40). No se mueven casco, maquinaria, sistemas, equipo de cubierta, margen ni tanques. No se editó nada de A3 (`arreglo_general.json` conserva 3,05). Cambian solo C0-03, 05, 06, 13, 14, 15 (KG −0,019/−0,020 m; GMt +0,02 m). **Sin cambio**: Δ, T, asiento, LCG, LCG−LCB, KMt (4,834/4,517; 4,693), potencia, consumo y autonomía (C0-01, 02, 04, 07–12). Plena carga: KG 1,819 m, GMt 3,02 m. Pendiente menor: el ítem de seguridad (z 2,951, x 15 m) se desplazó por criterio A3 aunque está sobre cubierta (efecto < 0,001 m).

| ID | Variable | Valor canónico | Condición / definición | Fuente / cálculo |
|---|---|---|---|---|
| C0-01 | **Δ de diseño** | **35,23 t** (∇ = 34,37 m³ a ρ 1,025) | **Plena carga de diseño**: 11 personas, consumibles 100 %, residuos 100 % (= "máxima carga" de la Ordenanza 4.3.1.1) | `tanques/salida/condiciones_carga_c04.csv`; `canon_c0.txt` |
| C0-02 | **Porte bruto DW de diseño** | **5,60 t** (5,595) = Δ − rosca | mismo estado; incluye 0,42 t de residuos | 35,234 − 29,639 |
| C0-03 | Rosca | 29,64 t (LCG 8,566 m = 0,439 Lw; KG **1,813 m** [v2; v1 1,831]) | suma de grupos con margen 15 % | `tabla_pesos_centros_c04.csv` |
| C0-04 | Calado de diseño T | **0,978 m** en Lw/2 (Tpp 1,018 / Tpr 0,938; asiento 0,235° = 8 cm por popa) | plena carga en equilibrio. 0,98 m es solo el calado de referencia de las hidrostáticas | `condiciones_carga_c04.csv` |
| C0-05 | Condición de salida | Δ 34,81 t; DW 5,17 t; T 0,972 m; LCG 8,171 m (0,419 Lw); KG **1,834 m** [v2; v1 1,853]; LCG−LCB −0,22 m (−1,13 % Lw) | consumibles 100 %, residuos 0 %: **condición para GMt, trimado y planos** | idem |
| C0-06 | Llegada | Δ 31,74 t; T 0,946 m; LCG 8,615 m; KG **1,858 m** [v2; v1 1,878]; +1,05 % Lw | consumibles 10 %, residuos 100 % | idem |
| C0-07 | Potencia a 21 kn | R 41,3 kN; P_E 446 kW; P_B calma 809 kW; **P_B,serv 930 kW** (+15 %); MCR req. 1 034 kW; instalada 2 × 519 = 1 038 kW | Δ 35,23 t (Savitsky acotado, ηG 0,97) | `canon_c0.txt`, A4-20 |
| C0-08 | Consumo a 21 kn | **235 L/h = 11,2 L/MN** (200 kg/h) | 930 kW × 0,215 kg/kWh ÷ 0,85 kg/L ; ÷ 21 kn | `canon_c0.txt` |
| C0-09 | Autonomía a 21 kn | **364 MN totales** (sin reserva) ; **304 MN con reserva 20 %** | 4 083 L útiles ÷ 11,21 L/MN ; ÷ 1,2 | idem |
| C0-10 | Misión 300 MN | 3 362 L (14,29 h); con +20 % = 4 034 L ≤ 4 083 L (margen 49 L); reserva real 721 L = 21,5 % | cumple consigna | idem |
| C0-11 | Hidrostática de referencia (T = 0,980 m, sin asiento) | Δ 34,88 t (∇ 34,03 m³); LCB 8,385 m (0,430 Lw); KB 0,691; BMt 4,002; **KMt 4,693 m** | es el casco a calado de referencia, **no** una condición de carga | Anexo B (agregar fila, R-18) |
| C0-12 | **KMt de diseño** | **4,834 m** (salida y plena carga, con el asiento de equilibrio); 4,517 m (llegada) | KMt de la flotación real con asiento | `cierre_kg_lcg_trim_c04.txt` |
| C0-13 | **GMt de diseño (sólido)** | **3,00 m** salida (= 4,834 − 1,834) [v2; v1 2,98]; 3,02 m plena carga (KG 1,819) [v1 3,00]; 2,66 m llegada [v1 2,64] llegada | KMt con asiento − KG de la condición | idem |
| C0-14 | GMt cota inferior (sin asiento) | **2,86 m** (= 4,693 − 1,834, hidrostática T 0,98) | informar como "cota conservadora" junto al anterior | `canon_c0.txt` |
| C0-15 | KG por suma de pesos | **1,834 m** salida (KG/D 0,749) [v2; v1 1,853]; plena carga 1,819; VCG cabina+contenido 3,74 m (6,63 t; v1 3,84); KG/D estándar 0,60–0,80 [EST] | ver R-09 | `canon_c0.txt` |

## R-02 | Δ y DW: qué es cada valor
| Valor | Qué representa | Dónde se usa (y dónde NO) |
|---|---|---|
| **35,23 t** (DW 5,60) | Plena carga de diseño, residuos 100 % | **Δ de diseño**: Ordenanza 4.3.1.1/4.3.3, Savitsky/EQ12–19, potencia, Lw/∇^(1/3) |
| 34,81 t (DW 5,17) | Salida: consumibles 100 %, residuos 0 % | GMt, trimado, LCG, tabla 2.10, planos de arreglo |
| 34,88 t (DW 5,25) | Cierre ascendente de A4-08 (rosca 29,64 + DW previo al layout de tanques) y casco a T = 0,980 m (hidrostática exacta 34,884 t) | Solo historia del cierre y Anexo B. DW 5,25 t es previo al arreglo (comb. 3,471 → 3,525 t, aceite 0,187 → 0,107, agua 0,148 → 0,200, residuos 0,100 → 0,424 t) |
| 34,90 t | Interpolación lineal 0,95–1,00 del Anexo B (error de interpolación de +0,02 t): **no es un valor de diseño** | eliminar; reemplazar por 34,88 en 2.11 y poner fila T = 0,98 en Anexo B |
| 31,74 t | Llegada (10 %) | verificación de trimado/GMt |
| 29,64 t | Rosca | pesos |

Tabla de condiciones (rosca 29,639 t; DW = Δ − rosca): plena carga 35,234 / 5,595 / T 0,978 m; salida 34,810 / 5,171 / 0,972; media 33,082 / 3,44 / 0,958 (fb 2 092–2 095 mm: **usar 0,958 m**, el 0,955 es redondeo de una corrida previa); llegada 31,741 / 2,102 / 0,946; rosca 29,639 / 0 / calado sin asiento 0,912 m. **"+0,9 cm"**: 35,234 − 34,884 = 0,35 t ÷ TPC 0,795 t/cm = **0,4 cm** (sin asiento: 0,984 m); con el asiento de equilibrio T(Lw/2) = 0,978 m, por eso resulta menor que 0,98 m (es calado en Lw/2 con 8 cm de asiento). **Savitsky se corrió con 35,23 t**; EQ17 debe usar 35,2 t. Ordenanza: ∇ = 34,37 m³, Lw/∇^(1/3) = 5,997 ≈ 6,00 (con 34,03 m³ da 6,017; ambos cumplen); 4.3.3.1 (v/√Lw = 4,76) es solo control.

## R-03 | Cadena única de potencia, consumo y autonomía
P_E = R·V = 41,3 kN × 10,803 m/s = 446 kW; P_B,calma = 809 kW (η_total 0,552); P_B,serv = 809 × 1,15 = **930 kW** → ṁ = 930 × 0,215 = 200,0 kg/h → Q = 200,0/0,85 = **235,3 L/h** → q = 235,3/21 = **11,21 L/MN** → autonomía = 4 083/11,21 = **364 MN** (304 MN con la reserva del 20 %).
Origen de los demás números (todos explicables, ninguno es de diseño): **919 kW / 232 L/h / 11,1 L/MN / 369 MN** = corrida A3 de `autonomia_c04.txt` con Δ salida 34,81 t (−1,2 % de Δ); **934 kW / 238 L/h / 11,3 L/MN / 360–363 MN** = A4-11, con el cierre previo (Δ 34,88 t, V1 anterior): con él se dimensionó el tanque, 300 × 11,34 × 1,2 = 4 083 L, que es 1,2 % conservador respecto de 11,21. **Nota para 2.9:** "los 4 083 L se dimensionaron con 934 kW; la cadena final con Δ 35,23 t da 930 kW y 11,2 L/MN: el tanque cumple con margen 49 L". 41,3 kN (Δ 35,23) vs 40,8 kN (Δ 34,81 en A3): ambos correctos, distinta condición. El % de reserva en el traslado a Recalada: 350 MN × 11,21 = 3 924 L = 96 % (no 95 %). Ciclo Bahía Blanca: 100 MN ≈ 1 121 L (usar 11,2 L/MN). Recalada–BA 260 MN: 2 914 L = 71 % (R-16c). (P_B de 930 kW con 11,2 L/MN, no 11,1.)
Corrección sobre mi propuesta de R-03 del Agente 6: sus valores "930 kW, 232 L/h, 11,1 L/MN, 369 MN" no son coherentes entre sí (930 kW da 235 L/h); el canónico es el de arriba.

## R-04 | KMt y GMt
- KMt = KB + BMt (BMt = I_T/∇), por integración Simpson (`casco.hidrostaticas`). Sin asiento a T = 0,980: 0,691 + 4,002 = **4,693 m**. Con el asiento de equilibrio de la salida (+0,247° por popa, mismo ∇): KB 0,691 + BMt 4,143 = **4,834 m**. El aumento (+0,141 m, +3 %) es solo de BMt: I_T +3,5 % porque la popa inclinada sumerge secciones más anchas (I_T ∝ y³ pesa la popa; Awp apenas +0,5 %, 77,6 → 78,0 m²). La comprobación es numérica de la geometría A3, no un ajuste; por la sensibilidad (casco de pantoques duros con espejo ancho, 3 puntos por sección) se informa **también la cota sin asiento**.
- **Canónico**: GMt (salida) = KMt_equilibrio − KG = 4,834 − 1,853 = **2,98 m**; sin asiento (T 0,98, hidrostática de referencia) 2,84 m; sin asiento a T 0,972: 2,83 m. Llegada (asiento negativo, BMt baja): KMt 4,517, GMt 2,64 m (sin asiento 2,76).
- LCG − LCB: se usa LCB de la flotación a calado de la condición sin asiento (salida 8,391 m → −0,220 m = −1,13 % Lw; con LCB 8,385 de T 0,98 sería −0,214 m = −1,10 %). La tabla 2.10 debe llevar las columnas LCB(T,sin asiento) y KMt de cada condición (8,386–8,410 m; 4,834/4,834/4,663/4,517). Plano AG: rotular "KMt 4,83 m (con asiento) / GMt 2,98 m (salida); sin asiento 4,69/2,84 m".

## R-09 | KG "estándar" independiente vs KG por suma de pesos
No hay fuente verificada en `fuentes/` para KG/D (`metodos_ampliacion.md`: "KG típico: no hay fuente verificada"); los rangos son **[EST]** de práctica (lanchas rápidas/semiplaneantes; Watson/Parsons, Larsson–Eliasson no verificados) y no se presentan como dato firme.
| Método | KG (m) | Observación |
|---|---|---|
| KG/D = 0,70 (rango 0,60–0,80) [EST] | 1,72 (1,47–1,96) | D = 2,45 m |
| KG/T = 1,6–2,2 [EST] | 1,57–2,16 | T 0,98 m |
| Cierre A4-08 sin arreglo (KG/D 0,67) | 1,65 | grupos con superestructura simple |
| **Suma de pesos final (salida)** | **1,853** (KG/D 0,756; KG/T 1,89; KG/B 0,31) | dentro del rango; +8 % sobre el estándar 0,70 D |
Causa del paso 1,65 → 1,853 m (+0,20 m, +12 %): cabina elevada (piso z 3,05 m para umbral y E3 alta), superestructura 2,94 t a KG 3,60 m, butacas 1,85 t a 3,00 m, HVAC 0,35 t a 2,85 m, combustible a 1,44 m. No es un error del "estándar": el arreglo es pesado en altura; el KG queda 8 % sobre el medio del rango y 5 % bajo su techo. Compatibilidad con la carena: KG − KB = 1,16 m; KMt − KG = 2,84–2,98 m ⇒ no limita la estabilidad (el GMt alto es característico del casco de B = 6 m, BMt 4,0 m). Bajar el piso de cabina 50 mm (R-06) reduce el KG solo 0,007 m (despreciable).

## R-01 (parte A4) | Modelo 3D de tanques y espacios
- `calculos/agente4/revision_c0/salida/tanques_espacios_3d.dxf` (R2010, m, INSUNITS 6; ejes del casco: x desde el espejo + proa, y + estribor, z desde la base): 8 tanques + 6 espacios como sólidos cerrados (9 secciones transversales como POLYLINE 3D cerradas + 3DFACE laterales y tapas = 3 072 caras), **recortados por el forro del casco y el espejo** (mismos polígonos que `tanques.py`); capas `TQ_<nombre>` (8), `ESP_E1…E6`, `REF_EJES` (Ppp/Ppr). Comprobación: volumen por secciones COMB_ES 2,170 m³ (vs 2,181, −0,5 %), E3 48,33 m³ (vs 48,74, −0,9 %: muestreo).
- `.../salida/tanques_maxsurf.csv`: por tanque/espacio, límites (x_popa, x_proa, y_babor, y_estribor, z_fondo, z_tope), densidad del fluido (t/m³), V geométrico (m³), `permeabilidad_tanque_Maxsurf` (0,97 = factor estructural [EST] de tanques; en espacios, la de inundación), llenado máx 0,98, permeabilidad de inundación vacío 0,95 / lleno 0 [EST], capa DXF, material y nota. Permeabilidades de espacios [EST, A4-14]: E1 0,95; E2 0,85; E3 0,85; E4 0,95; E5 0,60; E6 0,95 (sin verificar en `fuentes/`; pedido al Agente 2 ya anotado).
- **Pasos para Maxsurf Stability** (para el `LEEME_Maxsurf.md` del Agente 5): (1) Modeler: importar `casco_3d.dxf` (curvas) y rearmar el casco; Frame of Reference: Ppp 0,000, Ppr 19,500, base 0; Coefficients: Lw 19,50 m, T 0,98 m. (2) Stability: Tanks → "Create tank from DXF/geometry" o importar `tanques_espacios_3d.dxf` y asignar cada capa `TQ_*` a un tanque; si la importación DXF de sólidos falla, crear cada tanque como caja con los límites del CSV (la intersección con el casco la hace Maxsurf con "Clip to hull"). (3) Para cada tanque cargar densidad y permeabilidad del CSV; llenado 98 %. (4) Espacios `ESP_E*` como compartimientos de inundación con su permeabilidad. (5) Cargar las condiciones de `condiciones_carga_c04.csv`/`tabla_pesos_centros_c04.csv`. Los centros esperados están en `tanques/salida/resumen_tanques.csv` para comparar.

## Debate con Agente 3 (R-xx) y pedidos
- A3: confirmar que adopta **35,23 t / T 0,978 m como Δ de diseño** y 34,81 t como salida en `valores_finales_C0.md`, y KMt 4,834 con asiento (+4,693 sin asiento) en `arreglo_general`/plano AG (R-04). Sin cambios en tu geometría.
- Pedido al Agente 2: fuente verificable de KG/D (Watson/Parsons, Larsson–Eliasson o fichas de lanchas con GM/KG) y de permeabilidades (HSC Code 2000, SOLAS II-1) para sustituir los [EST].


---
# Alerta de consumo vs BWB Pilot 20 WP y método NTUA (Agente 4, 2026-12-05)
Reproducir: `cd calculos/agente4/ntua_bwb && python3 -I diag_bwb.py` (módulo `ntua.py`; salidas `salida/diag_bwb.txt`, `salida/waterfall_consumo.csv`). Estado de esta sección: **propuesta A4, pendiente de debate con A3**. Resultado en una línea: **ningún valor canónico cambia** (potencia, Δ, tanques, LCG, KG); se agregan dos cifras informativas de consumo esperado.

## A4-21 | C0.2.9 (contraste) | Método NTUA (Grigoropoulos & Loukakis, 1999)
- **Qué es el método**: el paper (`contexto/texto/NTUA_1.txt`, PDF `contexto/material_ana/NTUA/NTUA_1.pdf`) **no da ecuaciones de regresión**; es una serie sistemática (5 modelos, L/B = 4,00–7,00, C_DL = 1,00–4,23) cuyo **C_R = R_R/(½ρ·WS·V²)** está graficado vs Fn (Figs. 4–8). R = ½ρ·WS·V²(C_F + C_R) con WS y Lwl **estáticos** (pág. 6) y C_F ITTC (aquí ITTC-57 + C_A 0,0004, igual que Savitsky del proyecto). Los C_R de `ntua.py` son **lectura visual** de las figuras (±0,15e-3, ±3–4 %); el paper aclara que las curvas son solo ajuste de ayuda y los puntos son datos crudos sin alisar.
- **Rango de validez vs nuestro casco**: Fn = 0,78 (rango 0,50–0,90: **dentro**); C_DL = 34,37/(0,1·19,5)³ = **4,64 (> 4,23: +10 %, fuera)**; L/B = LOA/B = 21/6 = **3,50 (< 4,00: fuera)**; el casco de la serie es de doble pantoque con alabeo, el nuestro (A3) es de pantoque simple; la serie no incluye apéndices. ⇒ **no cae en el rango; se usa como contraste con extrapolación declarada** (lineal en C_DL con 3,62–4,23 y lineal en L/B con 4,00–4,75; ambas por separado más la cota sin extrapolar).
- **Resultado a 21 kn, Δ 35,23 t** (WS estática 84,7 m² del casco A3 a T 0,978 m con asiento; +12 % apéndices y aire 1,4 kN como en Savitsky del proyecto):
| Método | C_R·10³ | R_casco kN | R_total kN | P_E kW | vs Savitsky |
|---|---|---|---|---|---|
| Savitsky acotado (A4-13/20) | – | 35,6 | **41,3** | 446 | – |
| **NTUA central** (extrapola C_DL y L/B) | 4,70 | 35,5 | **41,2** | 445 | −0,2 % |
| NTUA solo C_DL extrapolado (L/B 4,00) | 5,25 | 38,4 | 44,4 | 479 | +7,5 % |
| NTUA solo L/B extrapolado (C_DL 4,23) | 4,16 | 32,8 | 38,2 | 412 | −7,6 % |
| NTUA sin extrapolar (cota) | 4,68 | 35,4 | 41,1 | 444 | −0,5 % |
| Mercier-Savitsky (ie 10° [EST]) | – | 49,5 | 56,8 | 613 | +38 % |
  Las dos extrapolaciones se compensan (más C_DL sube C_R, menos L/B lo baja); la banda honesta es **±8 %**, no el −0,2 % de la central. R/W = 0,120 (Savitsky) y 0,119 (NTUA): coincidencia independiente (experimento de remolque de una serie de pre-planeo vs teoría de casco prismático planeante).
- **Conclusión**: NTUA **corrobora Savitsky** y **no respalda Mercier-Savitsky** (+38 a +57 %, ya descartado como cota alta en A4-09). **Método de diseño: Savitsky acotado (se mantiene)**; NTUA = contraste con banda ±8 %. Con NTUA central la MCR requerida sería 1 032 kW (−0,2 %) y con la banda ±8 % sería 0,92–1,08 veces 1 034 kW (950–1 120 kW): **no se baja el motor** (criterio A3: −10 % no se cumple).
- Estado: **propuesta**.

## A4-22 | C0.2.10 (diagnóstico) | Por qué 11,2 L/MN (A4) frente a 6,8 L/MN (BWB 20 WP) y qué se adopta
**Datos BWB** (`fuentes/buques_modelo.csv` fila 14, ficha del fabricante, no verificada por A4 en el original): 2 × D16MH 478 kW (956 kW), 28 kn máx., 22 kn "referencia", **150 L/h a 22 kn**, > 400 MN con 3 000 L, **Δ no publicado**. Chequeos: 3 000 L/150 L/h × 22 kn = 440 MN (consistente: es un consumo **sin reserva**); 150 L/h × 0,85 / 0,215 = **593 kW al eje = 62 % de 956 kW** (638 kW = 67 % con sfoc 0,200): el dato corresponde a **potencia parcial, calma y casco limpio**, no a "servicio con margen". Los otros BWB de la misma tabla dan 11,2 L/MN (17 WP, 2 800 L/250 MN a 25 kn) y 10,0 L/MN (22 WP, 3 000 L/~300 MN a 25 kn): **a 25 kn**; escalando 6,8 L/MN por V² da 8,8 L/MN a 25 kn, orden de los 10–11 L/MN. Los datos BWB son coherentes entre sí y con nuestra cifra una vez igualada la velocidad y el margen.

**Cascada (`salida/waterfall_consumo.csv`)**, L/MN a 21 kn salvo el último paso:
| Paso | P_B kW | sfoc | L/MN | L/h |
|---|---|---|---|---|
| 0. A4: servicio (+15 %), η_o 0,58, Δ 35,2 t | 930 | 0,215 | **11,21** | 235 |
| 1. sin margen de servicio (calma/limpio) | 809 | 0,215 | **9,75** | 205 |
| 2. η_o 0,65 (hélice bien adaptada [EST], 0,60–0,70) | 722 | 0,215 | 8,70 | 183 |
| 3. sfoc 0,205 (70–80 % de carga [EST], banda 192–225) | 722 | 0,205 | 8,29 | 174 |
| 4. Δ 28 t (carga ligera [EST]) | 575 | 0,205 | 6,60 | 139 |
| 5. igual a 22 kn (velocidad de la ficha) | 620 | 0,205 | **6,79** | 149 |
| BWB 20 WP (ficha) | ≈ 622 | – | 6,82 | 150 |
Lectura: de 11,2 a 9,75 L/MN (−13 %) es **política de diseño** (margen 15 % de mar/ensuciamiento/envejecimiento, que la ficha del astillero no incluye); el resto (9,75 → 6,8) se explica con tres factores que **A4 no puede verificar** porque faltan datos: η_o del BWB (0,58 nuestro, conservador), sfoc a carga parcial y, sobre todo, **Δ del BWB**. Con el modelo A4 el Δ implícito del BWB para reproducir 150 L/h a 22 kn es **23–29 t** (η_o 0,58–0,65; sfoc 0,215–0,200) contra 35,2 t nuestro; además con η_o 0,65 y Δ ≈ 25 t el modelo da P_B(28 kn) ≈ 890 kW ≤ 956 kW (la vmax de la ficha es alcanzable). **Esto no es una prueba**: la cascada tiene tres incógnitas ajustables y una ecuación; solo demuestra que el dato BWB es **compatible** con nuestro método con un casco de ≈ 25 t a carga ligera y potencia parcial, y que no hay evidencia de un error en R.
- **Δ 35,2 vs BWB**: nuestra plena carga incluye 8 prácticos + 3 tripulantes, 4 083 L de combustible (3,47 t) y residuos; el BWB probablemente se publica a carga ligera (A4-09 ya estimaba ~30 t [EST, no publicado]). A 35,2 t, R/Δ no cambia (0,12): lo que cambia es R absoluto (∝ Δ).
- **Potencia: se mantiene.** R (Savitsky = NTUA ±8 %) → P_B de servicio 930 kW → MCR requerida 1 034 kW → **2 × 519 = 1 038 kW**; 4.11: 23,1 kn al 90 %. El motor se dimensiona por el requisito normativo (21 kn al 90 % de MCR con 15 % de margen), no por la cifra de consumo de un competidor.
- **Consumo: se separan dos cifras**: (i) **de diseño/tanques = 11,2 L/MN (235 L/h)** (servicio, 90 % de la MCR, sfoc 0,215) → autonomía 364 MN (304 con reserva 20 %), **se mantiene**; (ii) **esperado en calma, casco limpio, plena carga = 9,7 L/MN (205 L/h)** (78 % de la MCR) → autonomía 419 MN (349 con reserva 20 %), informativa. **No se reducen los tanques** aunque el esperado sea 13 % menor: el 15 % es margen de diseño acordado (A4-08), el Río de la Plata exige mar/corriente, y el tanque ya está cerrado en el arreglo. Para informe: "el consumo de 11,2 L/MN es de servicio con margen; el de la lancha de referencia (6,8 L/MN a 22 kn) es potencia parcial en calma y con un desplazamiento menor, no publicado; con η_o 0,65, sfoc 0,205 y Δ ≈ 28 t nuestro método reproduce 6,8 L/MN".
- **Cierre de pesos**: potencia instalada y combustible **no cambian** ⇒ Δ (35,23/34,81/31,74 t), T, LCG, KG, GMt y tanques de A4-20 / "Valores canónicos C0 v2" **quedan vigentes**; no se recalculó el cierre porque no hay entrada nueva.
- Sensibilidades abiertas: η_o real (C2: diagrama de hélice), curva de consumo específico del motor elegido a 50–100 % (pedido), Δ y Lw del BWB (pedido). Si C2 da η_o ≥ 0,65 el MCR requerido bajaría ≈ 11 %, pero se decide recién con hélice diseñada.
- Estado: **propuesta**.

## [SUPERADA por v7 FINAL] Valores canónicos C0 **v3** (= v2 sin cambios + 2 filas informativas; el Agente 5 usa estos)
Todas las filas C0-01…C0-15 de la tabla v2 **se mantienen** (incluida C0-08 = 11,2 L/MN de diseño). Se agregan:
| ID | Variable | Valor | Condición / definición | Fuente |
|---|---|---|---|---|
| C0-16 | Consumo **esperado** a 21 kn | **9,7 L/MN = 205 L/h** (P_B 809 kW, 78 % MCR); autonomía 419 MN (349 con reserva 20 %) | calma, casco limpio, Δ 35,23 t, sfoc 0,215; **informativo**, no dimensiona tanques | `ntua_bwb/salida/diag_bwb.txt`, A4-22 |
| C0-17 | Resistencia a 21 kn: contraste NTUA | R 41,2 kN (NTUA central) vs 41,3 kN (Savitsky), banda NTUA ±8 % | Δ 35,23 t; NTUA extrapolado (C_DL 4,64, L/B 3,50) | A4-21 |

## Debate con Agente 3 (alerta BWB / NTUA)
1. **Respuesta a la alerta** (A3-34, punto 1): somos "conservadores en la definición, no en la física": el 11,2 L/MN incluye margen de servicio 15 % (−13 % sin él = 9,7 L/MN) y plena carga de 35 t; el 6,8 L/MN del BWB es potencia parcial (62–67 % de 956 kW) en calma y a un Δ no publicado (implícito 23–29 t). La resistencia R no es la causa: NTUA (experimental) = Savitsky ±8 %.
2. **Pedido a A3 / Agente 2**: Δ (rosca y plena carga), Lw y calado del BWB 20/22 WP; curva de consumo del D16MH y el GA. Con un Δ publicado la cascada deja de tener tres incógnitas y se puede cerrar de verdad. Si el Δ del BWB resulta ≥ 32 t, la diferencia sería **real** y habría que revisar η_o (0,58) en C2.
3. **Para el informe** (reemplaza "contraste de consumo" de 1.d): usar el texto de A4-22 (11,2 de diseño / 9,7 esperado / 6,8 BWB a 22 kn y carga ligera). Evitar escribir que "somos 65 % más que el BWB" sin esas aclaraciones.
4. **Calado de apéndices (alerta 2 de A3-34)**: no se tocó; sigue en R-07/C1.
5. Estado: **propuesta A4 (pendiente de ratificación de A3)**.

## Pedidos al Agente 2 (nuevos)
1. Ficha original BWB 20 WP / 22 WP: desplazamiento, calado, Lw, hélice (D, rpm, ηo si figura), reductor; condición a la que se refiere "150 L/h a 22 kn" (carga, potencia % y mar). Verificar el original: A4 solo vio la fila de `buques_modelo.csv`.
2. Curvas de consumo específico a carga parcial (50–100 %) de Scania DI13 y Volvo D16MH (hoy solo g/kWh a plena carga: 217–228 Scania, 192 MAN).
3. Tablas de la serie NTUA (C_R numérico) si existen en otras publicaciones de Grigoropoulos & Loukakis (el PDF solo trae gráficos; mi lectura es visual ±3–4 %); y Series 62 / Compton para contraste adicional.

---
# Recalibración con BWB 20 WP (Δ ≈ 33 t), NTUA 32 vs 41,2 kN, potencia y habilitación de Ana (Agente 4, 2026-12-05)
Reproducir: `cd calculos/agente4/recalib_a423 && python3 -I recalib_a423.py` (salida `salida/recalib_a423.txt`). Estado de la sección: **propuesta A4, pendiente de A3 (coordenadas) y de C2 (hélice)**.

## A4-23 | C0.2.10 (revisión de A4-22) | NTUA 41,2 kN (A4) vs 32 kN (A2): misma curva, distinta base
- **Lectura de CR**: mi lectura visual (`ntua.py`) contra la tabla numérica de F07 (L/B 4,00, CDL 4,23): diferencias ≤ 1,5 % (Fn 0,767: 4,83 vs 4,807; Fn 0,821: 4,24 vs 4,267). También verifiqué sobre el PDF (Fig. 4, p. 8, ejes 0,4–1,0 y 0–10): × a Fn 0,77 ≈ 4,8e-3. **Ninguna de las dos lecturas está equivocada.**
- **Origen de los 9 kN** (R a 21 kn, Δ 35,234 t; cálculo en `recalib_a423.py` §1): A2: S = 7,66∇^(2/3) = 81,0 m², CR 4,67e-3, C_F 1,92e-3 → **31,9 kN** (casco desnudo) → S real del casco A3 84,7 m² **33,4** → + C_A 0,4e-3 **35,4** → CR extrapolado (CDL 4,64, L/B 3,50) **35,6** → + apéndices 12 % **39,8** → + aire 1,4 kN = **41,2 kN**. Es decir: A2 da R **desnudo sin márgenes**; A4 da R **total de proyecto** (con apéndices, C_A y aire, igual criterio que Savitsky). Para potencia al eje corresponde la total. A2: 32 kN → 345 kW EHP → 585–625 kW al eje con η_total 0,59–0,55 (sin apéndices ni margen); sumando +15–20 % da su 650–750 kW; con apéndices y aire sube a ≈ 800 kW calma (A4: 821 kW).
- **Conclusión**: NTUA y Savitsky coinciden (±8 %); la diferencia con el 32 kN es de **base**, no de lectura. Estado: **propuesta** (A2 a confirmar en su ficha F07 que 32 kN = desnudo).

## A4-24 | C0.2.10 (revisión) | Diagnóstico de la brecha con BWB 20 WP con Δ ≈ 33 t: **corrijo A4-22**
**Qué se corrige**: A4-22 dedujo un Δ implícito de 23–29 t y dijo que con Δ ≥ 32 t "habría que revisar η_o". Con **Δ ≈ 33 t** (folleto 2019, "approx."; 30 t en la página EE.UU.; condición no declarada) y casco A3 como proxy (Lw 19,5 vs ~18,9 del BWB):
| Δ t | η_o / sfoc | P_B 22 kn kW (L/h) vs 150 L/h | P_B 28 kn kW (L/h) vs 220 L/h; tope 956 kW |
|---|---|---|---|
| 33 | 0,58 / 0,215 (A4-22) | 810 (205) **+37 %** | 1 192 (302) +37 %: **no alcanza** |
| 33 | 0,62 / 0,205 | 758 (183) +22 % | 1 115 (269) +22 %: no alcanza |
| 33 | 0,65 / 0,205 | 723 (174) **+16 %** | 1 064 (257) +17 %: no alcanza |
| 30 | 0,65 / 0,205 | 660 (159) +6 % | 988 (238) +8 %: no alcanza |
| 28 | 0,65 / 0,205 | 620 (149) −0 % | 940 (227) +3 %: alcanza |
(NTUA a 22 kn da lo mismo que Savitsky ±3 %; a 28 kn está fuera de su rango y da 20–40 % más.)
- **Términos revisados**: (i) **η_o 0,58 sobreestima la potencia ≈ 12–20 % respecto de 0,62–0,65**: es el término más grande de lo que se puede corregir (acepto que A4-22 lo marcó como incógnita; con Δ publicado ya no se puede escudar en Δ). (ii) **sfoc 0,215 → 0,205** (carga parcial 62–70 %): −5 %. (iii) **densidad 0,85 vs 0,84**: 1,2 %, irrelevante. (iv) **margen 15 %**: no está en la ficha (solo aplica a diseño). (v) **R**: con η_o 0,65 y sfoc 0,205 a Δ 33 t sobran **+16 %**: o el BWB ensayó a **Δ ≈ 27–28 t** (dos puntos de la ficha dan Δ implícito **28,1 t (22 kn) y 26,8 t (28 kn)**, mutuamente consistentes: ver A4-22 que daba 23–29 t con η_o 0,58), o su R es ~14 % menor que el de un pantoque simple (R que cierra la ficha 34,0 kN vs 39,5 kN del modelo). Esto último es verosímil en parte: doble pantoque 4–8 % (A3-N03) + proa wave-piercing + L/B mayor. **No puedo separar Δ de forma del casco con una ficha sin condición**; por eso **no recalibro R** (Savitsky/NTUA siguen: NTUA experimental coincide ±8 %).
- **Recalibración adoptada** (justificada, no ajustada a la ficha): η_o **0,62** (rango 0,60–0,65, hélice de 5 palas, 2 FPP; coincide con el default del proyecto y el "objetivo de C2" de A4-09) y sfoc **0,205** solo para **consumo esperado**; **η_o 0,58 y sfoc 0,215 + 15 % se mantienen para dimensionar** potencia y tanque hasta C2 (objeción 1 del Agente 5 aceptada en A4-09). Con ellos el modelo A4 reproduce BWB a ±6 % si Δ ≈ 28–30 t.
- Estado: **propuesta**. Pedido a A2: condición exacta del "150 L/h" (A2 ya trajo 140 L/h).

## A4-25 | C0.2.11 | Potencia instalada, consumo de diseño/esperado y tanque
Δ de plena carga con la habilitación nueva (A4-26) = **35,74 t**, LCG 8,194 m, KG 1,852 m. R(21 kn) = 41,9 kN; P_E 453 kW (`recalib_a423.py` §4).
| η_o | P_B calma kW | P_B serv. (+15 %) | MCR req. (÷0,90) | V a 90 % de 1 038 kW, calma / con +15 % de mar |
|---|---|---|---|---|
| 0,55 | 866 | 996 | 1 107 | 22,1 / 20,1 kn |
| **0,58 (diseño)** | 821 | 945 | **1 050** | 23,0 / 20,8 kn |
| 0,62 (esperado C2) | 768 | 884 | 982 | 24,0 / 21,8 kn |
| 0,65 | 733 | 843 | 937 | 24,8 / 22,6 kn |
| 0,675 | 706 | 812 | 902 | 25,4 / 23,1 kn |
- **Decisión de potencia: se mantiene 2 × 519 kW (1 038 kW) como MCR de proyecto; NO baja a 2 × 450.** Con 2 × 450 kW (900 kW) el 21 kn al 90 % de MCR con +15 % de mar exige **η_o ≥ 0,676** (inalcanzable en FPP de 5 palas con 21 kn a Δ 36 t); solo en calma pura (sin margen) cumpliría con 0,58 (V = 20,8 kn: ni eso: queda **corto**). Con 2 × 478 kW (D16MH, la del BWB) hace falta η_o ≥ 0,637; con 1 038 kW, η_o ≥ 0,587. Por Ord. 4.11 pura (calma, limpio) el piso es 913 kW (η_o 0,58) pero 4.11 se entiende con Hs moderada y el margen de 15 % es la traducción (A4-08). Nota: con Δ +0,5 t la MCR req. sube a 1 050 kW (+1,1 % vs 1 038 kW, dentro del error de cálculo ±2 %); no se sube a 2 × 525 porque η_o 0,58 ya es conservador frente a 0,62 (req. 982 kW). **Se fija el motor en C2** con diagrama de hélice y curva del fabricante; si η_o ≥ 0,62, la banda defendible es 2 × 491–500 kW (−4 a −5 %, no −10 %).
- **Consumo de diseño (tanques)**: **11,4 L/MN = 239 L/h** (P_B 945 kW, sfoc 0,215, +15 %) a Δ 35,74 t (era 11,2 con Δ 35,23). **Esperado a 21 kn** (calma, limpio, plena carga): **8,8 L/MN = 185 L/h** con η_o 0,62 y sfoc 0,205 (P_B 768 kW, 74 % MCR); **banda 8,4–9,9 L/MN** (η_o 0,65/sfoc 0,205 a 0,58/0,215). **Reemplaza a C0-16 (9,7)**. Para el informe: 11,4 de diseño con margen, 8,8 esperado, BWB 6,8 a 22 kn y carga ligera, comparable 6,4–8,6 L/MN.
- **Combustible de tanque: se mantiene 4 083 L** (2 × 2 181 L brutos de A3): 300 MN × 1,2 × 11,38 = 4 096 L (+0,3 %, 13 L: dentro del error); reserva real tras 300 MN = 19,6 % (antes 21,5 %). Con η_o 0,62 el tanque sería 3 832 L (−6 %, −0,2 t, −1,2 % Δ): **no se reduce hoy** porque el tanque está cerrado en el arreglo y η_o no está verificada; **si C2 confirma η_o ≥ 0,62, reducir a ≈ 3 850 L**. Autonomía a 21 kn: 359 MN (299 con reserva 20 %) con consumo de diseño; 463 MN (386) con el esperado.
- Estado: **propuesta**.

## A4-26 | C0.4.1 / C0.4.6 | Masas de habilitación de Ana: 2 cuchetas, toilette, cocina con anafe (estado: **propuesta; coordenadas provisorias**)
Masas [EST] (kg típicos de equipo marino liviano; ver detalle en `recalib_a423.py` §3):
| Ítem | kg | x provisoria m | z m |
|---|---|---|---|
| 2 cuchetas (estructura Al 36 + colchones ignífugos 20 + ropa 6) | 62 | 10,5 | 3,60 |
| mobiliario, mamparas/puertas toilette y cocina, forro y aislación | 120 | 8,6 | 3,80 |
| toilette: inodoro 10 + lavamanos y grifería 8 + bomba y cañerías 10 + accesorios 4 | 32 | 8,0 | 3,30 |
| cocina: anafe eléctrico 2 hornallas 4 + mesada inox con pileta 25 + trinchero 25 + heladera 12 V 50 L 20 + extractor 4 + vajilla 15 | 93 | 9,0 | 3,55 |
| electricidad adicional (cables, protecciones, inversor 24/230 V 2 kVA) | 40 | 6,0 | 2,00 |
| margen de diseño 15 % sobre lo nuevo (A4-08) | 52 | 8,78 | 1,75 |
| **Rosca nueva** | **399** | | |
| agua dulce +50 L (200 → 250 L: 22,7 L/persona) | 50 | 11,59 | 0,68 |
| aguas grises +30 L (100 → 130 L) | 30 | 11,79 | 0,60 |
| víveres | 30 | 9,0 | 3,55 |
| **Porte bruto nuevo** | **110** | | |
Total **+0,509 t**. Posible solapamiento: la habilitación vigente ya lleva un global de 0,25 t (cabina) y la toilette (inodoro/lavabo, tanques de 120/100 L) estaba en el arreglo; no lo descuento (conservador, ≈ 0,05 t). Anafe **eléctrico** (sin gas a bordo; 1,6 kW ≈ 67 A a 24 V: verificar alternadores y baterías en C5). Aguas negras 120 L alcanzan (11 pers. × 2 usos × 2,5 L = 55 L).
**Cierre provisorio** (misma cadena que `cierre_tanques.py`; A4-20 → nuevo):
| Condición | Δ t | LCG m (/Lw) | KG m | T m (asiento gr) | GMt sólido m |
|---|---|---|---|---|---|
| Plena carga | 35,234 → **35,743** | 8,179 → **8,194** (0,4202) | 1,838 → **1,852** | 0,977 → **0,984** (+0,22) | 2,97 → **2,96** |
| Salida | 34,810 → **35,289** | 8,171 → **8,183** | 1,853 → **1,868** | 0,972 → **0,978** | 2,96 → **2,94** |
| Llegada (10 %) | 31,741 → **32,178** | 8,615 → **8,620** | 1,878 → **1,894** | 0,946 → **0,952** (−0,21) | 2,61 → **2,60** |
Efecto: Δ +1,4 %, T +6–7 mm, LCG +0,015 m (+0,08 % Lw), KG +0,014 m: todo menor que los umbrales de A3 (±5 %); no hay que rehacer el casco. Calado del BWB: 1,4 m "máximo" vs nuestro 1,15 m con apéndices (+0,007 m): lo ve A3 (R-07/C1). Pendiente: coordenadas finales de A3 ("Para el Agente 4"); si las cuchetas reemplazan butacas, descontar ≈ 0,05 t.
- Estado: **propuesta**.

## [SUPERADA por v7 FINAL] Valores canónicos C0 **v4-prov** (cambian respecto de v3; confirma A3 con coordenadas)
| ID | Variable | Valor | Nota |
|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada | 35,74 / 35,29 / 32,18 t | A4-26 |
| C0-07 | Potencia | R 41,9 kN; P_E 453 kW; P_B calma 821; serv. 945 kW; MCR req. 1 050; **instalada 2 × 519 = 1 038 kW (se mantiene)** | A4-25 |
| C0-08 | Consumo de diseño | **11,4 L/MN = 239 L/h**; tanque **4 083 L (se mantiene)**; autonomía 359 MN (299 con reserva 20 %) | A4-25 |
| C0-16 | Consumo esperado (reemplaza 9,7) | **8,8 L/MN = 185 L/h** (banda 8,4–9,9) | η_o 0,62, sfoc 0,205 |
| C0-17 | R NTUA | 41,2 kN total (desnudo A2: 31,9) | A4-23 |

## Debate con Agente 2
1. **32 kN vs 41,2 kN**: mismas lecturas de CR (verificadas contra su tabla de F07, ≤ 1,5 %); la diferencia es de **base** (desnudo con S 81 m² sin C_A, apéndices ni aire vs. total de proyecto con S real 84,7 m²): A2 debe aclarar en F07 que 32 kN es R desnudo. Su 650–750 kW es compatible con el mío (821 kW calma) una vez sumados apéndices y aire; no es una divergencia del método.
2. **Pedido**: condición del "150 L/h" y Δ del BWB (rosca, ensayo); curva sfoc a 50–100 % del D16MH (el Δ implícito 27–28 t y η_o 0,65 son hoy el único cierre posible); Lw y desplazamiento del BWB; geometría de túneles/hélices de la BWB (calado 1,4 m).
3. Reconozco: F10 tenía razón en que 11,2 L/MN está 1,3–1,75 veces arriba de las fichas; **es margen de diseño + η_o conservador**, no un error de R; ya separado en diseño 11,4 / esperado 8,8.

## Debate con Agente 3
1. **Aceptado** (A3-34/F09): Δ del BWB ≈ 33 t; **A4-22 se corrige** (A4-24): el modelo A4 sobreestima 16–37 % a ese Δ; se recalibra η_o (esperado 0,62) y sfoc (0,205); R no se toca.
2. **Potencia (2 × 519 kW) y tanque (4 083 L) se mantienen** (A4-25): no cambia la arquitectura de sala de máquinas ni E2; el reductor/motor se fijan en C2. Mensaje: la banda defendible baja a 2 × 491–500 kW solo si C2 da η_o ≥ 0,62.
3. **Habilitación de Ana**: se estimó +0,51 t (A4-26) con coordenadas provisorias; A3 debe pasar x, y, z finales de cuchetas, toilette, cocina, heladera y mobiliario en "Para el Agente 4" y confirmar si las 2 cuchetas son adicionales a las 11 butacas (si las reemplazan, −0,05 t). Pedido: ¿el tanque de agua dulce de 250 L y grises de 130 L caben en E4/E5 sin tocar mamparos? (cada tanque +0,4 m de largo aprox.).
4. Estado: **propuesta A4, pendiente de ratificar A3**.

---
# Cierre final C0 (v5) – habilitación de A3-40, casco con P1, balance eléctrico (Agente 4, 2026-12-05)
Reproducir: `cd calculos/agente4/cierre_v5 && python3 -I cierre_v5.py` (salida `salida/cierre_v5.txt`; importa `c04_cierre_trim.py` de A3 y el módulo de tanques de A4 sin editarlos; casco = `casco_params.json` con P1, tanques bajo cuchetas de `arreglo_general.json`). Reemplaza a A4-26 y a "v4-prov".

## A4-27 | C0.1.7 / C0.2.8 | ¿El margen de diseño absorbe o suma? **Suma** (estado: propuesta → ratificada, ver debate)
- **Criterio**: el margen de 15 % (A4-08, σ de rosca 10,3 %, F05) cubre el error de estimación de los ítems ya definidos y el crecimiento no previsto. Una ampliación de alcance definida (cuchetas, escotilla, escalera, toilette, cocina) es un ítem **conocido**: absorberla gasta margen sin que cambie la incertidumbre de la base. Con "absorbe" el margen queda en 3,475 t = **13,3 %** de la base (< 15 % que A4 aceptó contra la objeción 7); con "suma" se recalcula 15 % sobre la base nueva (3,940 t).
- **Adoptado**: rosca sin margen 25,773 t + 7 ítems A3-40 (0,391 t, con x, y, z de A3) + electricidad de hotel A4 (0,100 t: inversor/cargador 3 kVA 20 kg, banco de servicio LiFePO4 24 V 200 Ah 50 kg, cables/protecciones 30 kg; x 3,8, z 1,2) = 26,264 t; margen 15 % = 3,940 t; **rosca 30,204 t** (+0,565 t vs 29,639). Se descartan las masas provisorias de A4-26 (+0,51 t) en favor de las de A3 (más desglosadas: incluyen aislación, escalera y escotilla que yo no tenía; el solapamiento de toilette con "habilitación" ≈ 0,05 t **no se descuenta**, queda como reserva).
- **Porte bruto**: sin los +50 L de agua dulce ni +30 L de grises de A4-26: A3-37 verifica 150 L/día con 200 L y 69 L/día con 100 L (tanques ya bajo cuchetas). Se mantienen 200/120/100 L; víveres 0,05 t (A3).
- Efecto (plena carga): Δ 35,23 → **35,80 t (+1,6 %)**, T +7 mm, LCG −0,005 m, KG −0,003 m: menor que el umbral de 5 % de A3: **el casco no se rehace**; la sumergencia a mar queda T 0,985 m (diseño 0,98; francobordo y calado con hélices 1,15 m +0,007 m, sin efecto en C1).

## A4-28 | C0.4.6 | Cierre con casco P1 y coordenadas reales (estado: propuesta → ratificada)
Casco P1 (A3-35): KMt 4,668 m a T 0,98 m, LCB 8,385 m. P1 **ratificada** (no afecta Savitsky: usa b = 5,15 y β = 19,14° en el CG; sí baja KMt 0,025 m y CWP).
| Condición | Δ t | LCG m (/Lw) | KG m | T m (Lw/2) | asiento cm | LCG−LCB m (% Lw) | KMt sin / con asiento | GMt sin / con asiento m | GMt con SL |
|---|---|---|---|---|---|---|---|---|---|
| Plena carga | 35,80 | 8,189 (0,4200) | 1,821 | 0,985 | 7,7 por popa | −0,191 (−0,98 %) | 4,676 / 4,810 | **2,85 / 2,99** | 2,99 |
| Salida | 35,38 | 8,182 (0,4196) | 1,836 | 0,979 | 8,2 por popa | −0,204 (−1,05 %) | 4,667 / 4,811 | **2,83 / 2,98** | 2,98 |
| Llegada (10 %) | 32,31 | 8,619 (0,4420) | 1,859 | 0,953 | 7,0 por proa | +0,208 (+1,07 %) | 4,622 / 4,500 | **2,76 / 2,64** | 2,64 |
(Modo "absorbe", solo informativo: Δ 35,23/34,81/31,74 t, GMt 2,84/2,82/2,74 sin asiento.) Referencia de seguridad para C1: usar el GMt **sin asiento** (menor en salida/plena carga) y el **con asiento** en llegada; la diferencia KMt sin/con asiento refleja que la hidrostática se calcula con casco trimado; C1 la fijará con la flotación real. LCG−LCB dentro de ±1,1 % Lw en toda condición (|asiento| ≤ 8,2 cm, 0,4 % Lw): trimado aceptable.
Potencia (Savitsky acotado, η_o 0,58): R 42,0 kN, P_E 454 kW, P_B calma 823, serv. 946, MCR req. **1 051 kW (+1,3 % vs 1 038, dentro del ±2 % de error)**: **se mantiene 2 × 519 kW**; V al 90 % MCR 22,9 kn calma / 20,8 kn con +15 % de mar (η_o 0,62: 24,0 / 21,8 kn; MCR req. 984 kW). Consumo de diseño **11,4 L/MN = 239 L/h**; esperado **8,8 L/MN = 186 L/h**; tanque requerido 4 103 L vs 4 083 L (+0,5 %: dentro del error; **se mantiene**); autonomía 358 MN (299 con reserva 20 %).

## A4-29 | C0.5 (adelanto) | Balance eléctrico preliminar y generación (responde pedido de A3-40(c)) (estado: propuesta; detalle en C5)
Cargas [EST] en `cierre_v5.py` (tabla completa en la salida). Sistema 24 V CC + inversor 230 V.
- **Navegando a 21 kn** (sin cocina; con climatización 1,2 kW eléctricos supuesta): media **1,9 kW**, pico 3,2 kW (79 A / 133 A a 24 V). **Atracada/espera con cocina**: media 2,3 kW, pico 4,1 kW (anafe 2 × 1,2 kW = 2,4 kW, heladera 60 W, extractores).
- **Generación (Ord. 4.9.4: un alternador por motor)**: 2 alternadores 24 V × 100 A [EST] = 4,1 kW útiles con ambos motores (+115 % sobre la carga media navegando), 2,0 kW con uno. **Alcanza**: **no se instala grupo electrógeno en C0** (ahorra ≈ 250–300 kg, bancada, escape, combustible y volumen que el arreglo de A3 no tiene). La heladera de 60 L (A3) se alimenta a 12/24 V (60 W).
- **Cocina**: 2,4 kW pico exigen **inversor/cargador 3 kVA** (el de 2 kVA de A4-26 era corto) y banco de servicio 24 V 200 Ah (4,8 kWh nominales; 3,8 útiles al 80 %: 1 comida + ≈ 7 h de hotel de 0,36 kW con motores parados). Regla de uso: dos zonas solo con motores en marcha (a ralentí ≈ 35 % de corriente: 1,4 kW, **no alcanza** para 2,3 kW sostenidos: una zona + banco) o con toma de muelle 230 V/16 A (3,7 kW). Ord. 4.9.2 permite usar una de las baterías de arranque para servicios; **se prefiere banco de servicio independiente** (ya incluido en los 0,100 t) para no comprometer el arranque (4.9.1) ni la reserva exclusiva de radio (4.9.2). Baterías fuera de E3 y de espacios de acomodación (4.9.7): ubicación a fijar por A3 (pendiente).
- **Si el armador exige cocina + climatización prolongadas con motores parados**: ≈ 2,3 kW medios (pico 4,0 kW) ⇒ grupo de 6 kW (7,5 kVA), 250–300 kg [EST], **no incluido** en peso ni arreglo. Fuente: ninguna en `fuentes/` (pedido a A2); son estimaciones de C0, no dimensionamiento.

## [SUPERADA por v7 FINAL] Valores canónicos C0 **v5 (FINAL)** (tabla única para el informe; reemplaza v1–v4; en conflicto con cualquier valor previo prima esta)
| ID | Variable | Valor | Origen |
|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada (10 %) | **35,80 / 35,38 / 32,31 t** | A4-27/28 |
| C0-02 | Rosca / porte bruto (plena carga) | 30,20 t (margen 15 % = 3,94 t) / 5,60 t | A4-27 |
| C0-03 | Desplazamiento de casco a T 0,98 m (∇ 34,03 m³) | 34,88 t; T de equilibrio 0,985 m (plena carga) | A3-30, A4-28 |
| C0-04 | LCG (plena / salida / llegada) | 8,189 / 8,182 / 8,619 m = 0,420 / 0,420 / 0,442 Lw | A4-28 |
| C0-05 | LCG − LCB | −0,19 / −0,20 / +0,21 m (−0,98 / −1,05 / +1,07 % Lw) | A4-28 |
| C0-06 | Asiento | 7,7 / 8,2 cm por popa / 7,0 cm por proa | A4-28 |
| C0-07 | KG (plena / salida / llegada) | 1,821 / 1,836 / 1,859 m | A4-28 |
| C0-08 | KMt (casco P1, T 0,98 m, sin asiento) | 4,668 m | A3-35 |
| C0-09 | GMt sólido sin / con asiento (plena / salida / llegada) | 2,85 / 2,99 · 2,83 / 2,98 · 2,76 / 2,64 m (con SL ≈ igual) | A4-28 |
| C0-10 | Resistencia y potencia a 21 kn | R 42,0 kN; P_E 454 kW; P_B 823 kW (calma), 946 kW (+15 %); MCR req. 1 051 kW | A4-28 |
| C0-11 | Potencia instalada | **2 × 519 kW = 1 038 kW** (MCR req. +1,3 %); V al 90 % MCR 22,9 kn (calma) | A4-10/28 |
| C0-12 | Consumo de diseño / esperado | 11,4 L/MN = 239 L/h / 8,8 L/MN = 186 L/h (banda 8,4–9,9) | A4-25/28 |
| C0-13 | Combustible útil / autonomía | 4 083 L / 358 MN (299 con reserva 20 %) a 21 kn con consumo de diseño | A4-28 |
| C0-14 | Habilitación nueva (A3-40) | 0,391 t + electricidad 0,100 t, sumadas a rosca | A4-27 |
| C0-15 | Eléctrico | media 1,9 kW navegando; cocina 2,4 kW pico; 2 alternadores 24 V 100 A; inversor 3 kVA; banco 24 V 200 Ah; **sin grupo electrógeno** | A4-29 |
| C0-16 | Tanques de agua | dulce 200 L / negras 120 L / grises 100 L (bajo cuchetas, sin cambio) | A3-37 |

## Puntos NO cerrados
1. **Masas [EST]** de habilitación y electricidad: sin fuente en `fuentes/`; incertidumbre cubierta por el margen 15 %.
2. **Alternadores 24 V 100 A y cargas**: típicos, no verificados en ficha de motor; **HVAC eléctrico** (1,2 kW) supuesto, sin dato; decisión sobre grupo electrógeno si el armador pide hotel con motores parados (C5).
3. **η_o 0,58 vs 0,62** (hélice, C2): define si baja la MCR a 2 × 491–500 kW y el tanque a ≈ 3 850 L; hoy se mantienen 1 038 kW y 4 083 L.
4. **Ubicación de baterías/banco** (4.9.7): pendiente de A3.
5. Interpretación PNA de "alojamiento" (4.8.3) sobre la cabina de butacas sobre E3 (A3-36): pendiente de consulta a Prefectura.
6. GMt alto (≈ 2,8–3,0 m) y GMt sin/con asiento: criterio fino en C1.

## Debate con Agente 3 (cierre final C0, v5)
1. (a) **Suma, no absorbe** (A4-27): el margen 15 % cubre incertidumbre, no ampliaciones de alcance; Δ +0,565 t (+1,6 %), T +7 mm, bajo umbral de A3. Pedido: actualizar `centros_propuestos_t`: `margen_de_diseno` = 3,940 t (no 3,475) y agregar 0,100 t de electricidad (x 3,8, z 1,2); Δ de A3 pasa a 35,80 t.
2. (b) **P1 ratificada**; KMt 4,668 m; GMt/KMt en la tabla v5 (sin y con asiento).
3. (c) **GEN**: no hace falta; 2 alternadores + inversor 3 kVA + banco 24 V 200 Ah (A4-29). Pedido: ubicar banco e inversor fuera de E3 y de acomodación (4.9.7) y a ≤ 3,8 m del tablero (cables).
4. Mantengo 2 × 519 kW y 4 083 L. **Estado: A4 ratifica el arreglo y casco de A3 (A3-35…A3-40) con las observaciones anteriores; acordada por A4, pendiente de la confirmación de A3 sobre los ítems 1 y 3.**

## Pedidos al Agente 2 (nuevos)
Ficha de alternador del motor candidato (Scania DI13/Volvo D16MH: tensión, corriente), potencia de grupos electrógenos y consumo eléctrico de climatización de lanchas modelo; fuente de MLC/ISO 9094 (ya pedida por A3).

---
# C0/C2 – Túnel de hélice, hélice preliminar, observaciones A7 y +0,19 t de A3 (Agente 4, 2026-12-05)
Reproducir: `cd calculos/agente4/tunel && python3 -I helice_tunel.py` (salida `salida/helice_tunel.txt`, `alternativas.json`) y `cd calculos/agente4/cierre_v6 && python3 -I cierre_v6.py` (salida `salida/cierre_v6.txt`; deriva de `cierre_v5.py` sin editarlo). (Los ID A4-27…A4-29 ya estaban usados; esta sección es A4-30…A4-36.) Fuentes: F17 (Blount, leído con figuras 1 y 3), F18; **F16 (Gerr) no accesible: ningún valor se atribuye a Gerr**.

## A4-30 | C2.1 / C0 | Hélice preliminar, con y sin túnel (estado: **propuesta**)
- **Método** (declarado): óptimo de Betz/Prandtl con pérdidas de perfil (Adkins & Liebeck 1994, **de memoria, no está en `fuentes/`**, pedir verificación a A2) en lugar de Gawn/B-series (no hay tablas en `fuentes/`); cavitación por **Keller** (K = 0,20 bimotor; fórmula clásica, también sin fuente) con inmersión del eje; **Burrill no calculado** (sin curva en fuentes). El η_o absoluto se calibra al supuesto de proyecto (0,60 con D 0,85/900 rpm): **valen las diferencias, no el absoluto**. Pérdida por eje inclinado 0,25 %/° de ψ [EST, sin fuente].
- **Punto de diseño**: 21 kn, w = t = 0,05 (Va 10,26 m/s), R 42,0 kN → T = 22,1 kN/hélice en calma, **25,4 kN con +15 % de mar** (se diseña a servicio); P_B serv. 946 kW → 450 kW entregados por hélice. K_T/J_T² = 0,33 (Fig. 3 de Blount: X/D 0,4–0,6). Fn∇ = 1,92 (≤ 2,5).
- **Resultado**: con Z = 5, la carga es alta: **Keller exige Ae/A0 = 1,12 con D 0,85 (inmersión actual), 1,02 con D 0,90, 0,94 con D 0,95** (≈ ∝ 1/D²; la inmersión pesa poco: p₀ = p_atm + ρgh, bajar el eje 0,35 m cambia p₀ −3,4 %). η_AL a 21 kn: D 0,85: 0,623 (900 rpm)/0,642 (800); D 0,90: 0,646 (800)/0,618 (900); D 0,95: 0,643 (800)/0,608 (900). El óptimo está en **n ≈ 800–850 rpm** (i ≈ 2,5 con motor a 2 100 rpm; el BWB usa ZF 665V i = 2,517, F09) y D 0,90–0,95; con 1 000 rpm la velocidad de punta llega a 45–52 m/s (>45: riesgo de erosión/ruido).
- **Adopto D = 0,90 m, 5 palas, ≈ 850 rpm (i ≈ 2,5), Ae/A0 ≈ 1,0 (≈ Keller)**; η_o +0,01 respecto de D 0,85 (calibrado 0,61 vs 0,60), MCR req. ≈ 1 000 kW (−1,7 %). **No cambia la MCR de 2 × 519 kW** ni el tanque (diferencia menor que el error ±2 %); C2 fija con diagrama del fabricante.
- **Hallazgo nuevo: el ángulo eje-flujo no es 8,5° sino ≈ 14,7°** (elevación 8,4° + trimado dinámico 4,08° + divergencia **en planta 7,9°**: brida en y 1,10, hélice en y 1,75). El 8,5° de A3 es solo la elevación respecto de la base. Costo estimado ≈ 3,7 % de η_o [EST]: Savitsky usa ε 9,9°, sin esa componente. Mitigación sin túnel: acercar la hélice a crujía o los motores hacia afuera (cada 0,1 m de convergencia: −0,7° de planta); hoy la hélice está en y 1,75 por el huelgo al casco (0,12 m).
- Estado: **propuesta**.

## A4-31 | C2.2 | Comparación de alternativas (estado: **propuesta**)
| Alternativa | D m | hub z m | elev. / ψ eje-flujo ° | cobertura estática m (D) | punta–casco m (% D) | Keller Ae/A0 | η_o | MCR req. kW | calado navegac. m |
|---|---|---|---|---|---|---|---|---|---|
| A. actual (angular, sin túnel) | 0,85 | 0,256 | 8,4 / 14,7 | 0,338 (0,40 D) | 0,120 (14 %) | 1,12 | 0,600 | 1 017 | 1,188 |
| A0d. reductor directo, sin túnel | 0,85 | 0,256 | 11,0 / 17,0 | 0,338 | 0,120 | 1,12 | 0,597 | 1 022 | 1,188 |
| A'. sin túnel, hélice bajada a 0,5 D | 0,85 | 0,168 | 9,4 / 15,6 | 0,425 (0,50 D) | 0,208 | 1,11 | 0,599 | 1 017 | 1,275 |
| **R. sin túnel, D 0,90, 850 rpm** | 0,90 | 0,215 | 8,9 / 15,1 | 0,353 (0,39 D) | 0,136 (15 %) | 1,02 | 0,610 | 1 000 | 1,253 |
| T20 túnel 20 %, angular | 0,85 | 0,531 | 5,1 / 12,1 | **0,063 (0,07 D)** | d = 0,026 (3 %) | 1,14 | 0,601 | 1 014 | 0,913 |
| T20d túnel 20 %, directo | 0,85 | 0,531 | 7,8 / 14,2 | 0,063 | 0,026 | 1,14 | 0,598 | 1 020 | 0,913 |
| T30 túnel 30 %, angular | 0,85 | 0,621 | 4,1 / 11,3 | **−0,027 (hélice sobre la flotación)** | 0,026 | 1,15 | 0,602 | 1 014 | 0,823 |
| T40 túnel 40 % | 0,85 | 0,711 | 3,0 / 10,6 | −0,117 | 0,026 | 1,16 | 0,602 | 1 014 | 0,733 |
(Flotación estática en x 1,3 = 1,018 m: T(Lw/2) 0,985 + asiento 7,7 cm por popa; con 0,98 de A3 la cobertura actual es 0,299 m = 0,35 D. Fondo del casco en x 1,3, y 1,75: z 0,801. Calado navegacional = flotación local − punta inferior: el 1,149 m de A3 se calculó con 0,98 y subestima ≈ 4 cm.)
**Efectos del túnel (calculados)**: el túnel **no mejora la inmersión**, la empeora: en T20 el techo llega a la flotación estática (0,98–1,02 m) y la cobertura baja a 0,07 D; en T30/T40 la hélice queda emergida en reposo. Solo sirve a velocidad (techo inundado por la corriente, Blount) y a 6–8 kn (maniobra de embarco del práctico) hay riesgo de aire/ventilación y de marcha atrás sin aleta. Ventajas reales: elevación del eje 8,4 → 5,1° (**ψ −2,6°, η_o +0,2 %**, despreciable), calado −0,3 m (no es restrictivo: 1,19–1,25 < 1,4 m del BWB), **reductor directo viable** con T20d (7,8° ≤ 10°), huelgo punta-túnel 3 % D. Costos: **volumen quitado 0,40 m³ (0,41 t) en T20 y 0,62 m³ en T30**; **LCB +0,087 m (T20) / +0,136 m (T30)** ⇒ LCG−LCB pasa de −0,98 % a **−1,45 % / −1,70 % Lw** (> ±1 % de A3) y asiento +3,5/+5,4 cm; pérdida de sustentación de popa 1,9–2,3 % del área mojada ⇒ **R +2,0 % (T20) / +2,5 % (T30)** [EST, F17 no da cifra], MCR +2 %; más peso/costo de construcción en aluminio, timón en la salida (A3: eje de mecha a 0,4 m, plano de hélice a 1,3 m).
- Un d/D de 3 % (Blount: 0,5–3 %, óptimo ≤ 2 %) sube las presiones inducidas a frecuencia de pala (Fig. 8: K_P3 0,10–0,23 a 7 % → 0,17–0,39 a 1 %): vibración en un casco liviano de aluminio. La ganancia de Blount (Fig. 7: +3 % de velocidad a potencia constante, d/D 3 % frente a 6 %) está fuera de rango frente a nuestro 14 % y no la cuento.
- Estado: **propuesta**.

## A4-32 | C2.3 | Recomendación: **sin túnel** (alternativa R) y geometría de reserva T20 (estado: **propuesta**)
- **Recomiendo no hacer túnel**: (1) no resuelve el problema planteado (cobertura 0,35–0,40 D): lo agrava a 0,07 D; (2) la cavitación casi no depende de la inmersión (−3,4 % en p₀); (3) cuesta +2 % de R, 0,4–0,6 t de flotabilidad de popa y −0,5 % Lw de LCG−LCB, para ganar ≈ 0,2 % de η_o; (4) la maniobra a 6–8 kn con hélice a ras es la operación principal de una lancha de prácticos. El túnel se justificaría con calado limitado (aquí 1,25 < 1,4 m) o con eje > 10° (aquí 8,9°).
- **Adoptar R**: **D 0,90 m, hub (x 1,30; y ±1,75; z 0,215)**, eje 8,9° (angular), ≈ 850 rpm; cobertura estática 0,353 m = 0,39 D (0,5 D exigiría calado 1,275 m y ψ +0,9°, A'); huelgos: punta–casco 0,136 m = 15 % D (orientativo 15–20 % D, F18 no verificado); separación punta–punta 2,60 m = 2,9 D; punta exterior–pantoque 0,40 m = 44 % D; plano de hélice–eje de mecha del timón 0,90 m = 1,0 D; punta inferior z −0,235 m (0,52 m bajo la quilla local ⇒ skeg/protección y soporte en x 2,4); **calado navegacional 1,253 m** (hoy 1,188 con flotación local). Pedir a A3 que baje 0,04 m el hub (0,256 → 0,215) y revise el pasaje de eje.
- **Geometría de reserva del túnel (si el armador o los ensayos de ventilación lo exigen), T20 por banda** (Blount): sección circular concéntrica, D_túnel 0,901 m (d = 0,026 m = 3 % D), **ancho 0,90 m**, centro y = ±1,75; techo en z 0,98 (profundidad 0,18 m = 20 % del diámetro sobre el fondo 0,80); **entrada con techo a 12° (≤ 15° para Fn∇ ≤ 2,5)**, rampa de 0,85 m: **inicio en x = 2,62 m**; sección completa desde **x = 1,77 m** (X = 0,47 m = 0,55 D del plano de la hélice, rango 0,5–0,6 D) **hasta el espejo (x 0)**, salida abierta con timón dentro; hub z 0,531, eje 5,1°. Con túnel, el motor/reductor sigue en x 6,0–8,5: no cambia sala de máquinas, y con reductor directo el eje queda en 7,8°. **No integrar al casco hoy**: solo reservar espacio.
- Estado: **propuesta A4**; la decisión final de la alumna (hélice abierta vs túnel) queda para C2 con ensayo/CFD.

## A4-33 | A7 C0-H07 | Definición del calado (estado: **propuesta**)
- **T de diseño = calado en Lw/2** (media de Tpp y Tpr, con asiento): v6 plena carga **0,988 m** (Tpp 1,028 / Tpr 0,948; asiento 8,0 cm por popa). **Calado medio en LCF** (x 7,84 m) ≈ 0,996 m (A7: 0,991 con v5, sin asiento). **T de referencia hidrostático 0,98 m** = casco sin asiento (solo hidrostáticas). **Calado navegacional** = flotación local en la hélice − punta inferior = 1,253 m (A4-32). El informe debe rotular siempre cuál se usa; francobordo con Tpr. Las diferencias (≤ 1,6 cm) son menores que las tolerancias del cierre.

## A4-34 | A7 C0-R08 | Savitsky libre vs acotado Lk ≤ Lw (estado: **propuesta**)
Con Δ/LCG/KG v6 plena carga: **libre**: Lk = 22,67 m (**1,16 Lw**, fuera de validez), τ 3,29°, R 38,7 kN, P_E 418 kW; **acotado (Lk = Lw)**: τ 4,10°, R 42,3 kN, P_E 457 kW. No acotar **subestima R en −8,6 %** (MCR req. ≈ 970 kW en vez de 1 060 kW). **Se adopta el acotado** (conservador); leyenda para el informe: "cota conservadora; Savitsky fuera de validez para Lk > Lw; incertidumbre ±20–30 %".

## A4-35 | A7 C0-R07 | Reserva de combustible ≥ 20 % (estado: **propuesta**)
Con Δ v6, η_o 0,58, sfoc 0,215, +15 %: 11,49 L/MN; 300 MN = 3 447 L. Con 4 083 L la reserva real es **18,4 %** (A7: 19,4 % con v5). **Tanque útil → 4 150 L (+67 L, +0,057 t en el centroide de los tanques: x 3,76, z 1,44)**: reserva **20,4 %**, autonomía 361 MN (301 MN con reserva 20 %). Ajuste a pedir a A3: +1,6 % de volumen útil (≈ +0,05 m de largo o +0,03 m de alto en cada tanque de 2 073 L; revisar con `tanques_c04_A3.csv`). Con el consumo esperado (8,9 L/MN) la reserva es 55 %.

## A4-36 | C0.4.6 | +0,190 t de A3-41/42 y reubicaciones: **se suman** (estado: **propuesta**)
Mismo criterio de A4-27 (alcance definido ⇒ suma; margen 15 % recalculado): ítems 0,581 t (A3-40 + A3-41) + electricidad 0,100 t; margen 3,968 t; rosca 30,422 t; fuel +0,057 t. Posiciones corregidas de A3 (cuchetas, butacas, ventilación) ya en `arreglo_general.json` (cierre las lee).
| Condición (v6) | Δ t (v5 → v6) | LCG m (/Lw) | KG m | T Lw/2 m | asiento cm | LCG−LCB % Lw | GMt sin / con asiento m |
|---|---|---|---|---|---|---|---|
| Plena carga | 35,80 → **36,08** | 8,180 (0,4195) | 1,826 | 0,988 | 8,0 popa | −1,01 | 2,85 / 2,99 |
| Salida | 35,38 → **35,65** | 8,173 | 1,840 | 0,982 | 8,4 popa | −1,07 | 2,83 / 2,98 |
| Llegada (10 %) | 32,31 → **32,53** | 8,613 | 1,865 | 0,956 | 6,9 proa | +1,05 | 2,76 / 2,64 |
Efecto: Δ +0,8 % (< ±5 % de A3), T +3 mm, KG −0,003 m: el casco no se rehace. **Potencia**: R 42,3 kN, P_E 457 kW, P_B 830/954 kW, MCR req. 1 060 kW (**+2,1 %** vs 1 038: en el borde del error; con η_o 0,61 de A4-30, ≈ 1 040 kW): **se mantiene 2 × 519 kW**; V al 90 % de MCR 22,8 kn calma / 20,7 con +15 %. Consumo diseño 11,5 L/MN = 241 L/h. LCG−LCB sigue en ≈ ±1 % Lw. **Valores C0 v6**: Δ 36,08/35,65/32,53 t; rosca 30,42 t; tanque 4 150 L; resto de la tabla v5 sin cambio salvo T 0,988 m y potencia indicada.
- Interferencia pedida por A3: ESC_E3 (x 5,55–6,25, |y| < 0,35) **no interfiere** con bancada/cajas de aceite (x 3,55–4,15: 1,4 m) ni con los motores (y ≥ 0,55; x ≥ 6,0); líneas de combustible por los costados (tanques en y ±2,36) [EST, sin plano de tuberías]. ESC_AUX2 libre de GEN/TAB (|y| ≥ 0,55).

## Para el Agente 3
1. **Sin túnel hoy.** Subir la hélice a **D 0,90 m, hub (1,30; ±1,75; 0,215)**, eje 8,9° (reductor angular), ≈ 850 rpm; revisar casco/skeg: punta–casco 0,136 m; calado navegacional 1,253 m (no 1,15).
2. **Divergencia en planta del eje (7,9°)**: evaluar motores a y = ±1,25 o hélice a y 1,6 (cada 0,1 m ≈ −0,7° y 1 cm de huelgo).
3. Reservar (no modelar) túnel T20: ancho 0,90 m, y ±1,75, x 0–2,62, techo z 0,98.
4. **Tanques de combustible +1,6 %** (4 150 L útiles). 5. Actualizar `centros_propuestos_t`: margen de diseño 3,968 t, electricidad 0,100 t, 0,190 t de A3-41, combustible +0,057 t.

## Debate con Agente 3 (túnel/cierre v6)
Propongo no tunelar; A3 (A3-30) ya había anticipado "reduce aún más la cobertura". Divergencia posible: A3 puede preferir túnel T20 para reductor directo; costo calculado en A4-31 (+2 % R, LCG−LCB −1,45 %). Estado: **propuesta A4, pendiente de A3**.

## Pedidos al Agente 2
Verificar Adkins & Liebeck 1994 y la fórmula de Keller; curvas Burrill y Gawn/B-series; Gerr Tabla 7-1 (huelgos); efecto del ángulo de eje sobre η_o (Gutsche/Boswell); ratios y alturas de reductor ZF 665 (directo/angular) y rpm nominales del DI13/D16MH.

---
# A4-37…A4-39 – Confirmación de A3-48/49/50, tanque de 4 150 L y "cierre v7 (FINAL C0)" (Agente 4, 2026-12-05)
Reproducir: `cd calculos/agente4/tanques && python3 -I run_tanques.py && python3 -I cierre_tanques.py`; luego `cd ../cierre_v7 && python3 -I cierre_v7.py` (salida `cierre_v7/salida/cierre_v7.txt`; deriva de `cierre_v6.py` sin editarlo). `layout_A4.py`: `LUTIL_COMB` 4 083 → **4 150 L** y tanque `x 2,5–5,05 m`.

## A4-37 | C2 / C0.4 | Confirmo A3-48 (ψ ≈ 15° [EST] provisional) y A3-49 (sin túnel ni pocket) (estado: **acordada con Agente 3**, revisión en C2)
- **A3-48 confirmada**: motores en y 1,10 m, reductor angular, ψ ≈ 15° (R de A4-32: 15,1–15,2°). Coincido con el hallazgo (elevación + trimado dominan; la planta suma en cuadratura; ninguna reubicación gana > 0,4°). Condiciones: (1) pérdida 0,25 %/° = **[EST] de A4 sin fuente** (F16 no accesible; pedido a A2 vigente): ≈ 3,7 % de η_o, contenida en el rango 0,58–0,62 con el que se dimensiona (se diseña con 0,58 = extremo conservador, y 0,62 solo se usa para el consumo esperado); (2) la métrica es la de `helice_tunel.inclinacion`, no hay otra aceptable en `fuentes/`; (3) **revisión en C2** con hélice real y confirmación del fabricante (descenso 0,30 m: −0,8°, [EST 0,20–0,30]); no pasar de ψ ≈ 15° sin esa verificación. El criterio "≤ 10°" queda reducido a la elevación (8,9–9,0°).
- **A3-49 confirmada**: sin túnel y **pocket descartado** (cobertura 0,17 D a cambio de −2° de ψ, +0,5 % de η_o [EST] y +0,8–2 % de R [EST]). La reserva geométrica T20 (A4-32) y el pocket de A3-49 quedan solo como espacio reservado, no modelado.
- **A3-50 confirmada**: D 0,90 m, hub (1,30; ±1,75; 0,215), eje 9,0° (A3) vs 8,9° (A4): diferencia por redondeo de z de brida, sin efecto. Calado navegacional 1,215 m estático / 1,253 m con flotación trimada. Cobertura 0,35 D (estática) – 0,39 D (trimada) queda como excepción justificada.
- A3-51/52: sin objeción; las masas y x/y/z de motores no cambian (cierre v6 reproducido por v7, ver A4-38).

## A4-38 | C0.4.3 / C0.4.6 | Tanque de combustible 4 150 L y cierre v7 (FINAL C0) (estado: **acordada con Agente 3** en lo geométrico)
- **Tanques**: COMB_ES/BR x 2,50–5,05 m (cofferdam a BH2 0,45 m), y 1,95–3,20, z 0–**1,949** m (zona A3: z ≤ 1,95: cumple por 1 mm), V geométrico 2 216,8 L, **útil 2 075,0 L c/u = 4 150,0 L**, 1,791 t c/u (a 98 %), centroide x 3,79, y ±2,36, z 1,44 (v6 suponía x 3,76: efecto < 0,001 m en LCG). En v7 el combustible extra ya está en el tanque (se elimina `COMB_extra_v6` para no duplicar). `tanques_c04_A3.csv` de A3 pasa a 4 150 L al regenerarse (A3 debe volver a correr `c04_cierre_trim.py`).
- **Cierre v7 = v6** (diferencias ≤ 0,001 t, ≤ 3 mm, ≤ 0,004 m): plena carga Δ **36,075 t**, LCG 8,183 m (0,4196 Lw), KG 1,826 m; T(Lw/2) 0,988 m. Modo SUMA (A4-27/36).
- **Definición de T** (A4-33): **T de diseño = calado a Lw/2 con asiento (media de Tpp y Tpr)** = 0,988 m; Tpp 1,028 / Tpr 0,949 m (asiento 7,9 cm por popa). Referencia hidrostática sin asiento 0,98 m (solo KMt/curvas). Calado navegacional 1,253 m.
- **Potencia**: R 42,3 kN; P_E 457 kW; P_B 830 (calma) / 954 kW (+15 %); MCR req. 1 060 kW (+2,1 % vs 1 038; con η_o 0,62: 992 kW, −4,5 %) ⇒ **se mantiene 2 × 519 kW**; V al 90 % MCR 22,8 kn calma / 20,7 con mar. **Consumo de diseño 11,49 L/MN = 241 L/h**; esperado 8,91 L/MN = 187 L/h.
- **Autonomía 21 kn**: 4 150 L ⇒ **361 MN**; con reserva 20 % **301 MN ≥ 300 MN**; reserva real sobre 300 MN **20,4 %** (4 150 vs 3 447 L). Margen de 1 mm en altura del tanque y de 0,4 pt en reserva: sin holgura para nuevos aumentos de consumo; si el MCR requerido sube, hay que ampliar el tanque (la zona A3 admite hasta x 5,4 m).

## A4-39 | C0.4.6 | Autonomía vs velocidad recalculada (reemplaza la escalada [aprox.] de A3) (estado: **propuesta**)
Δ/LCG/KG v7 plena carga, Savitsky acotado, η_o 0,58, +15 % de mar, sfoc 0,215 kg/kWh (×1,05 bajo 60 % MCR: **[EST] heredado de A3, sin curva de fabricante**), 4 150 L:
| V kn | R kN | P_B serv kW | % MCR | L/MN | autonomía MN | con reserva 20 % MN | reserva en 350 MN |
|---|---|---|---|---|---|---|---|
| 21,0 | 42,3 | 954 | 92 | 11,49 | 361 | 301 | 3 % |
| 17,0 | 39,4 | 718 | 69 | 10,68 | 389 | 324 | 11 % |
| **15,5** | 38,4 | 638 | 62 | **10,42** | **398** | **332** | **14 %** |
| 15,0 | 38,1 | 613 | 59 | 10,85 | 382 | 319 | 9 % |
- **A 15,5 kn: 398 MN (332 MN con reserva 20 %)** (A3 escalado: ≈ 396 / 325). El escalón a 15,0 kn es artefacto de la penalidad de sfoc 5 % bajo 60 % MCR [EST]. Savitsky con Cv < 1,2 (V < 16,5 kn) está en el borde de validez y no capta la "joroba" de resistencia: **esta fila es orientativa (±20–30 %)**. Un tramo de 350 MN en un solo tramo queda con 3–14 % de reserva: requiere escala de reabastecimiento (nota de A3 vigente).

## [SUPERADA por v8 FINAL] Valores canónicos C0 **v7**
| ID | Variable | Valor | Origen |
|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada (10 %) | **36,08 / 35,65 / 32,53 t** | A4-38 |
| C0-02 | Rosca (margen 15 % = 3,968 t) / porte bruto | 30,42 t / 5,65 t (36,08 − 30,42) | A4-36/38 |
| C0-03 | T de diseño = calado a Lw/2 con asiento (plena carga) | **0,988 m** (Tpp 1,028 / Tpr 0,949); T hidrostático sin asiento 0,98 m (∇ 34,03 m³); calado navegacional 1,253 m | A4-33/38 |
| C0-04 | LCG (plena / salida / llegada) | 8,183 / 8,175 / 8,613 m = 0,420 / 0,419 / 0,442 Lw | A4-38 |
| C0-05 | LCG − LCB | −0,194 / −0,207 / +0,206 m (−1,00 / −1,06 / +1,05 % Lw) | A4-38 |
| C0-06 | Asiento | 7,9 / 8,3 cm por popa / 6,9 cm por proa | A4-38 |
| C0-07 | KG | 1,826 / 1,840 / 1,865 m | A4-38 |
| C0-08 | KMt (casco P1, T 0,98 m) | 4,668 m | A3-35 |
| C0-09 | GMt sólido sin / con asiento (plena / salida / llegada) | 2,85 / 2,99 · 2,83 / 2,98 · 2,76 / 2,64 m (con SL ≈ igual) | A4-38 |
| C0-10 | Resistencia y potencia a 21 kn | R 42,3 kN; P_E 457 kW; P_B 830 kW (calma) / 954 kW (+15 %); MCR req. 1 060 kW | A4-38 |
| C0-11 | Potencia instalada | **2 × 519 kW = 1 038 kW** (MCR req. +2,1 %; con η_o 0,62: −4,5 %); V al 90 % MCR 22,8 kn calma / 20,7 kn con +15 % | A4-36/38 |
| C0-12 | Consumo de diseño / esperado | 11,49 L/MN = 241 L/h / 8,91 L/MN = 187 L/h | A4-38 |
| C0-13 | Combustible útil / autonomía a 21 kn | **4 150 L** (2 × 2 075) / **361 MN (301 MN con reserva 20 %; reserva real 20,4 % sobre 300 MN)** | A4-38 |
| C0-13b | Autonomía a 15,5 kn | 398 MN (332 con reserva 20 %), 10,42 L/MN; orientativa | A4-39 |
| C0-14 | Habilitación nueva + electricidad | 0,581 t + 0,100 t, sumadas a rosca | A4-36 |
| C0-15 | Eléctrico | media 1,9 kW navegando; cocina 2,4 kW pico; 2 alternadores 24 V 100 A; inversor 3 kVA; banco 24 V 200 Ah; sin grupo electrógeno | A4-29 |
| C0-16 | Tanques de agua | dulce 200 L / negras 120 L / grises 100 L | A3-37 |
| C0-17 | Hélice / eje | sin túnel; D 0,90 m, 5 palas, ≈ 850 rpm (i ≈ 2,5), hub (1,30; ±1,75; 0,215); motores y 1,10; eje 9,0° (elevación); **ψ ≈ 15° [EST] provisional, verificar en C2** | A4-30/32/37 |

## Puntos NO cerrados (v7)
1. Masas [EST] de habilitación/electricidad (sin fuente; cubiertas por el margen 15 %). 2. ψ ≈ 15° y pérdida 0,25 %/° [EST]; η_o 0,58–0,62 (C2). 3. sfoc a carga parcial ×1,05 [EST] y Savitsky bajo Cv 1,2 (fila 15,5 kn). 4. Altura del tanque 1,949 m vs 1,95 m (1 mm). 5. Ubicación de baterías (4.9.7), interpretación PNA de "alojamiento" (4.8.3), alternadores y HVAC [EST] (A4-29).

## Debate con Agente 3 (A3-48…52)
A4 → A3: confirmo A3-48/49/50 (A4-37); aplicado `LUTIL_COMB` 4 150 L y x 2,5–5,05 m (z2 1,949 m); A3 debe regenerar `tanques_c04_A3.csv`, `c04_cierre_trim.py`, `c04_autonomia.py` (que aún usa 4 083 L y la escalada) y `c04_valores_finales.py` leyendo `cierre_v7/salida/cierre_v7.txt` (hoy lee v6). Estado: **acordada A4; pendiente de que A3 regenere sus salidas**.

## Pedidos al Agente 2 (v7)
Sin nuevos; siguen vigentes: descenso del eje de reductores angulares y ángulo máximo del fabricante, efecto ψ → η_o (Gutsche/Boswell), curva de sfoc a carga parcial del DI13/D16MH.

---
# A4-40…A4-43 – Huelgos de Gerr (F19), inclinación del eje y túnel/pocket (Agente 4, 2026-12-05)
Reproducir: `cd calculos/agente4/huelgos && python3 -I eje_huelgos.py` (~60 s; salida `salida/eje_huelgos.txt`). Geometría: `arreglo_general.json` (hub 1,30/±1,75/0,215; brida 6,0/±1,10/0,958; D 0,90) y `calculos/agente3/casco.py`. Fuentes: F19 (figura leída), F24 (Borda), F25 (Ellis y Alder; números releídos en `Ensayos_tunel_2_Ellis.pdf` p. 13), F20, F27. **El límite de 15° de Gerr sigue NO verificado** (solo dicho por la alumna).

## A4-40 | C2 / C0.4 | Huelgos de Gerr con la geometría v7 (estado: **propuesta**)
Método: huelgo punta-casco = distancia mínima 3D entre la circunferencia de puntas (plano ⟂ eje) y el fondo en V (A4-32 usaba solo la vertical: 0,136 m; la 3D es **0,123 m** porque el disco inclinado sube hacia popa donde el fondo se eleva, pendiente −0,031).
| Huelgo (F19) | Exigido | Real v7 | Resultado |
|---|---|---|---|
| Punta–casco | 0,15–0,20 D = 0,135–0,18 m | 0,123 m = 0,137 D | **NO cumple** (déficit 12 mm; ni siquiera 0,15 D) |
| Punta–timón | 0,15 D = 0,135 m | 0,66–0,71 m = 0,73–0,78 D (mecha x 0,40; cuerda 0,5–0,7 m y 25 % de compensación **[EST]**) | cumple |
| Entre hélices | 0,5 D = 0,45 m | 2,60 m = 2,89 D | cumple (sobra) |
| Hélice–soporte/skeg | 0,3 D = 0,27 m | 0,955 m = 1,06 D (soporte x 2,4, espesor 0,15 [EST]); punta interior–crujía 1,30 m = 1,44 D | cumple |
Aparte: la punta inferior queda 0,52 m bajo la quilla local (z −0,235 vs 0,281): requiere skeg/soporte de protección (no es huelgo de Gerr).
**Qué cambiar**: solo el punta–casco: bajar el hub a **z 0,202 m** (0,15 D) o **0,156 m** (0,20 D), o compensar con A4-42. (El 0,3 D de la figura es ambiguo —axial al soporte o a quilla—; se verificó con ambas lecturas.)

## A4-41 | C2 | Inclinación del eje: definición, valor y distinción con ψ (estado: **propuesta**)
- **ε = ángulo entre la recta hub→brida y el plano horizontal, medido en el vertical longitudinal** (+ = sube hacia proa), estático. ε(3D) = **8,90°** (arcsen dz/L, dz 0,743, L 4,80 m); proyectado en x–z 8,98° (A3: 8,98°/"9,0°"): diferencia 0,08°. Con la lancha a flote en reposo (asiento 7,9 cm por popa = 0,23°): 9,13°.
- **ψ = ángulo eje–flujo** (A4-30): ψ = arccos[cos(ε + τ)·cos(planta)], con τ = 4,10° (trimado a 21 kn) y planta 7,87° ⇒ **ψ = 15,16°**. ε a 21 kn respecto de la horizontal real: 13,0°. **Son magnitudes distintas**: ε es geométrica (instalación, la que limitaría Gerr, si el 15° es cierto); ψ es hidrodinámica y la que afecta a η_o [EST 0,25 %/°].
- Verificación de la preferencia de la alumna: ε = 8,9° queda **6,1° por debajo** de 15° (no está "justo en 15°"). Lo que sí ronda 15° es ψ (15,2°): conviene bajarlo (A4-42) y rotularlo siempre como ψ, nunca como "inclinación del eje". Cuidado en el informe: no atribuir a Gerr ningún límite sobre ψ.

## A4-42 | C2 / C0.4 | ¿Se puede bajar ε a 6–7° sin túnel? **Sí: motores 1,0 m a proa (+ descenso 0,30 m)** (estado: **propuesta**)
Sensibilidades (modelo A3: cárter a 0,05 m del fondo, cigüeñal 0,55 m sobre el cárter): **ε −1,69° por +1 m de motor a proa; −1,18° por +0,10 m de descenso del reductor; +1,17° por −0,10 m de hub** (bajar la hélice para cobertura/huelgo SUBE ε: "hélice más sumergida" va contra el ángulo). Motores a popa: empeoran (x 5,7: ε 9,6°, LCG−LCB −1,12 % Lw: fuera de ±1 %; BH2 en x 5,5).
| Paquete (hub resuelto con 3D de Gerr) | xf | descenso | hub z | ε | ψ | cobertura | huelgo punta–casco | Tnav | LCG−LCB |
|---|---|---|---|---|---|---|---|---|---|
| P0 v7 | 6,0 | 0,22 | 0,215 | 8,9° | 15,2° | 0,39 D | 0,123 m (0,14 D) ✗ | 1,253 | −0,99 % |
| P1 v7 + hub p/ 0,15 D | 6,0 | 0,22 | 0,202 | 9,0° | 15,3° | 0,41 D | 0,135 (0,15 D) | 1,266 | −0,99 % |
| P2 v7 + hub p/ 0,20 D | 6,0 | 0,22 | 0,156 | 9,6° | 15,8° | 0,46 D | 0,18 (0,20 D) | 1,312 | −0,99 % |
| P5 | 7,0 | 0,22 | 0,199 | 7,4° | 13,2° | 0,41 D | 0,135 (0,15 D) | 1,269 | −0,57 % |
| P6 | 7,0 | 0,30 | 0,198 | 6,6° | 12,5° | 0,41 D | 0,135 (0,15 D) | 1,270 | −0,57 % |
| **P7 (recomendado)** | **7,0** | **0,30** | **0,152** | **7,0°** | **12,9°** | **0,46 D** | **0,18 (0,20 D)** | 1,316 | −0,57 % |
| P8 | 7,0 | 0,30 | 0,118 | 7,4° | 13,2° | 0,50 D | 0,213 (0,24 D) | 1,350 | −0,57 % |
- Descenso total necesario para ε objetivo con hub v7: con xf 6,0: 0,38 m (7°) / 0,46 m (6°); con xf 7,0: 0,24 m (7°) / 0,34 m (6°). **A3 usa 0,22 m (y A3-48 estimó 0,20–0,30 [EST])**: solo el motor a proa llega a ~7° con el descenso actual (P5).
- **Cabe**: semimanga libre (hold) 0,78 m (≥ 0), tapa–cubierta 0,30 m (v7: 0,28), motores en x 7,0–9,5 (BH3 en 10,0: 0,5 m de acceso; ESC_E3 x 5,55–6,25 queda libre; la escalera central |y| < 0,35 no interfiere con motores y ≥ 0,55). Debe verificarlo A3 en `c04_arreglo.py` (escalera x 7,95–9,95, ventilación, cuchetas/cabina sobre la sala de máquinas).
- **LCG**: motores +1,0 m ⇒ ΔLCG +0,082 m (2,958 t) ⇒ **LCG−LCB de −0,99 % a −0,57 % Lw** (dentro de ±1 %; mejora); asiento ≈ 4,6 cm por popa (lineal, **[EST]**; hay que rehacer cierre v7/Savitsky). Eje 1,0 m más largo (≈ +0,06 t de línea de ejes [EST]; apoyos intermedios).
- Ganancia: ψ −2,3° (15,2 → 12,9°) ⇒ η_o ≈ +0,6 % [EST] y cobertura 0,39 → 0,46 D, sin túnel.
- Riesgos/no verificado: (a) descenso 0,30 m y ángulo máximo del reductor angular **no están en `fuentes/`** (pedido a A2); (b) NPL ejes 5–12,5° (F20) y Borda 12°/5° (F24) **contienen** 7°: coherente; (c) "motor a proa" no es gratis en arreglo: A3 debe validar espacios.

## A4-43 | C2 | Túnel/pocket reevaluado con Borda, Ellis y Gerr: se mantiene A4-32 (sin túnel) (estado: **propuesta**)
- **Publicado**: Ellis y Alder: túnel 100 % D = **+43 % de potencia** (Fn_V 4,0) y **+50 %/+32 %** de resistencia (desnudo/con apéndices); 65 % requiere más potencia que 40 %. Borda: túnel 40 % D, mejor caso (hélice a proa, huelgo 0 %, sin sideplates) **121 % de la potencia** del casco sin túnel; sideplates +13…+24 %; ejes 12° sin túnel/5° con túnel; huelgo 7,1 % D vs 0 %: efecto mínimo en potencia, vibración con 0 %. Ambos a Fn_V 3,0–4,0, casco de astilla 8,5°: **no extrapolables sin ajuste a Fn_V 1,92** (nuestro +2 % de R para T20 es [EST], A4-31); sirven como cota de que la penalidad crece con la profundidad.
- **Con Gerr**: el casco abierto ya da el huelgo de Gerr contra el fondo (A4-40); un túnel/pocket **solo puede subir** la hélice, y exigir 0,15 D de punta-techo daría un túnel de 1,17 m (1,3 D) contra el d/D 3 % de Blount (F17) y 7,1 % de Borda.
- **Cobertura y ψ** (D 0,90, geometría v7, ε 3D): abierta 0,39 D / ψ 15,2°; pocket 10 % D **0,17 D** / ψ 13,2°; pocket/túnel 20 % D **0,07 D** / ψ 12,4°; túnel 40 % D **−0,15 D** (hélice emergida en reposo) / ψ 10,6°. Deseable ≥ 0,5 D: el túnel **empeora** la cobertura en 0,22–0,54 D.
- **Comparación**: P7 baja ψ 2,3° (como el pocket 10–20 %: 2,0–2,8°) y **mejora** la cobertura a 0,46 D, sin pérdida de sustentación ni de volumen (T20: −0,40 m³, LCG−LCB −1,45 %). **Recomendación A4-32 mantenida y reforzada**; túnel y pocket quedan solo como reserva geométrica.

## Recomendación concreta A4 (ε, hélice)
**P7**: hélice D 0,90 m en **hub (1,30; ±1,75; z 0,152)** (huelgo punta–casco 3D 0,18 m = 0,20 D; cobertura estática 0,46 D; calado navegacional 1,316 m < 1,4 m BWB); **motores y reductores angulares 1,0 m a proa (brida x 7,0; y ±1,10)** con **descenso 0,30 m**; **ε = 7,0°** (limite de Gerr 15°: margen 8°), **ψ = 12,9°**. Si el reductor no entrega 0,30 m: P5 (descenso 0,22; hub z 0,199, 0,15 D de huelgo, ε 7,4°, ψ 13,2°, cobertura 0,41 D). Rotular ε y ψ por separado en el informe.

## Para el Agente 3
1. Mover motores/reductores a **brida x 7,0** (x 7,0–9,5), y ±1,10; descenso del reductor 0,30 m (o 0,22: P5); validar espacios (escalera x 7,95–9,95, accesos, BH3 x 10,0, cabina sobre SM) y regenerar `arreglo_general.json`.
2. **Hub z 0,152** (P7) o 0,199 (P5); D 0,90 sin cambio; revisar casco/skeg: punta inferior ≈ z −0,298; soporte x 2,4 (distancia al plano de hélice 1,1 m ≈ 1,2 D, voladizo a verificar).
3. Rehacer `c04_cierre_trim.py`: ΔLCG +0,082 m (LCG−LCB −0,57 %), asiento ≈ 4,6 cm por popa [EST]; KG −0,002 m.
4. Timón: confirmar cuerda y compensación (A4 supuso 0,5–0,7 m y 25 %) para el huelgo punta–timón.
5. Sin túnel ni pocket (A3-49 ratificado).

## Debate con Agente 3 (A4-40…43)
A4 → A3: A3-48 concluyó "ψ no se puede bajar con el arreglo" moviendo motores **hacia crujía** (laterales); aquí se mueve **hacia proa** (longitudinal), que reduce ε 1,7°/m y mejora LCG−LCB; no contradice A3-48 (otro grado de libertad). Pendiente de que A3 valide espacios. Respuesta a A3-58: el huelgo sube bajando el hub (el casco está encima), **no subiéndolo**: para 0,18 D es hub −0,06 m (z 0,152 con 3D, que ya incluye la inclinación del disco), con ε +0,7° si no se mueven motores. Estado: **propuesta A4, pendiente de A3**.

## Pedidos al Agente 2 (A4-40…43)
(1) Verificar en texto el **límite de 15° de Gerr** y si es sobre ε estático; página/ISBN de la figura F19 y si el 0,3 D es axial o a quilla. (2) Descenso y ángulo máximo de reductores angulares (ZF 665/similares) y ángulo máximo de instalación del motor. (3) Cuerda/compensación típicas de timón para lancha de 21 m.

---
# A4-44…A4-46 – Tanque de combustible (hueco), cierre v8 y Valores canónicos C0 v8 (FINAL) (Agente 4, 2026-12-05)
Reproducir: `cd calculos/agente4/cierre_v8 && python3 -I cierre_v8.py` (salida `salida/cierre_v8.txt`) y `python3 -I eje_v8.py`. Entrada: `calculos/agente3/salida_c04/arreglo_general.json` (A3-59/61: brida x 6,5; hub z 0,152; GEN fuera; centros nuevos). Tanque: `tanques/layout_A4.py` (`TF_X1, TF_X2, TF_Y_INT` editables).

## A4-44 | C0.4.3 | Tanque de combustible más bajo: hueco sobre tanque ≥ 0,50 m (estado: **propuesta**, pendiente de A3)
- Cambio: y_interior 1,95 → **1,87 m** (+0,08 m hacia crujía; corredor a BAT 0,80 → 0,72 m, A3-60), x 2,50–5,05 sin cambio, **z2 1,949 → 1,857 m**; V geométrico 2 216,8 L c/u, **útil 2 075,0 L c/u = 4 150,0 L** (98 % de llenado, f_estr 0,97, inútil 1,5 %), 1,791 t c/u. Hueco tapa–viga = zd mín (2,469) − viga 0,09 − 1,857 = **0,522 m ≥ 0,50 m (cumple; antes 0,43)**. Alternativa descartada: alargar a x 2,4 (0,40 m a BH1, falta dato de cofferdam). Centroide x/z del tanque sin cambio relevante (efecto en LCG < 0,001 m, incluido en v8).
- Reserva: 4 150 L vs 300 MN × 11,52 L/MN = 3 455 L ⇒ **20,1 %** (≥ 20 %, holgura de 0,1 pt: cualquier aumento de consumo —p. ej. A3-63— obliga a ampliar; con x 2,4/5,4 hay zona de A3 disponible).
- Pendiente A3: regenerar `tanques_c04_A3.csv`/verificación MANT con z 1,857 y y_int 1,87 (corredor BAT 0,72 ≥ 0,60).

## A4-45 | C0.4 | Cierre v8 con el arreglo A3-59/61 (estado: **propuesta**; Δ/KG/LCG recalculados con tabla A4 de pesos, modo SUMA)
- Δ plena carga/salida/llegada **36,11 / 35,69 / 32,57 t** (v7 36,08/35,65/32,53; +0,035 t: línea de ejes +0,03 t). Rosca 30,46 t (margen 15 % = 3,97 t). GEN: no hay masa de grupo electrógeno en la tabla A4 (C0-15; la habilitación eléctrica es ELEC_HOTEL 0,100 t); el grupo `sistemas_electricos` 0,71 t es de A3: A3 debe confirmar que no incluye GEN.
- T(Lw/2) **0,990 m** (Tpp 1,021 / Tpr 0,959), asiento **6,2 cm por popa** (salida 6,6; llegada 8,7 cm por proa). LCG 8,226 / 8,219 / 8,660 m; **LCG−LCB −0,76 / −0,83 / +1,31 % Lw** (llegada supera ±1 %: era +1,05; sin consecuencia en plena carga/salida; tolerable por consumo del combustible a popa de LCB, a vigilar). KG **1,818 / 1,832 / 1,862 m**; GMt sólido con asiento 2,97 / 2,96 / 2,62 m (sin asiento 2,87 / 2,84 / 2,77).
- **Eje/hélice** (`eje_v8.py`, `arreglo_general.json`): ε(3D) **7,79°** (x-z 7,85°), planta 7,13°, ψ **13,83°**; huelgo punta–casco 3D **0,181 m = 0,201 D** (F19 0,15–0,20 D: **cumple**); cobertura estática 0,42 D (0,378 m) y calado navegacional 1,278 m < 1,4 m BWB (A3). Savitsky: eps_eje = 7,85 + 1,4 (rocker) = **9,25°** (v7 9,9°); η_o 0,58 sin crédito por ψ menor (+0,4 % [EST], A3-62: no incluido, conservador).
- **Potencia 21 kn**: R 42,4 kN; P_E 458 kW; P_B 832 kW calma / 956 kW (+15 %); MCR req. 1 062 kW (+2,4 % vs 1 038; con η_o 0,62: 994 kW, −4,2 %) ⇒ **se mantiene 2 × 519 kW**; V al 90 % MCR 22,8 kn calma / 20,7 kn con +15 %. Consumo **11,52 L/MN = 242 L/h** diseño; **8,93 L/MN = 188 L/h** esperado.
- **Autonomía 21 kn**: 4 150 L ⇒ **360 MN; 300 MN con reserva 20 %** (300,3: sin holgura); a 15,5 kn 397 MN (331 con reserva; orientativa). Esperado: 465 MN.
- Nota de método: el 361/301 MN de v7 baja a 360/300 por Δ +0,035 t y eps 9,25° (consumo 11,49 → 11,52 L/MN).

## A4-46 | C0.4 | Ganchos para A3-63 (parabrisas y deflectores de spray) (estado: **propuesta**)
`cierre_v8.py`, bloque "PARÁMETROS EDITABLES": `EXTRAS_MASA` (lista de dict id/masa_t/x/y/z, sumada a la rosca antes del margen 15 %), `DELTA_R_KN` (resistencia extra a 21 kn, sumada a R_tot y P_E en todos los casos, también autonomía vs V), `EPS_EJE_KEEL`, `ETA_O_*`. Sensibilidad de referencia: +1 kN de R ⇒ +10,8 kW de P_E ⇒ ≈ +25 kW de MCR (+2,4 %) y ≈ −2,4 % de autonomía; **la reserva del 20 % no admite más de ≈ +0,03 kN o +0,01 L/MN sin ampliar tanque**. Al leer A3-63 (ver abajo) se carga y se re-ejecuta.

## [SUPERADA por v9 FINAL C0, A4-58] Valores canónicos C0 **v8**
| ID | Variable | Valor | Origen |
|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada (10 %) | **36,11 / 35,69 / 32,57 t** | A4-45 |
| C0-02 | Rosca (margen 15 % = 3,97 t) / porte bruto | 30,46 t / 5,65 t | A4-45 |
| C0-03 | T de diseño (Lw/2 con asiento, plena carga) | **0,990 m** (Tpp 1,021 / Tpr 0,959); hidrostático sin asiento 0,98 m; calado navegacional 1,278 m | A4-45, A3-59 |
| C0-04 | LCG (plena / salida / llegada) | 8,226 / 8,219 / 8,660 m = 0,422 / 0,421 / 0,444 Lw | A4-45 |
| C0-05 | LCG − LCB | −0,149 / −0,161 / +0,255 m (−0,76 / −0,83 / +1,31 % Lw) | A4-45 |
| C0-06 | Asiento | 6,2 / 6,6 cm por popa / 8,7 cm por proa | A4-45 |
| C0-07 | KG | 1,818 / 1,832 / 1,862 m | A4-45 |
| C0-08 | KMt (casco P1, T 0,98 m) | 4,668 m | A3-35 |
| C0-09 | GMt sólido sin / con asiento (plena / salida / llegada) | 2,87 / 2,97 · 2,84 / 2,96 · 2,77 / 2,62 m | A4-45 |
| C0-10 | Resistencia y potencia a 21 kn | R 42,4 kN; P_E 458 kW; P_B 832 kW (calma) / 956 kW (+15 %); MCR req. 1 062 kW | A4-45 |
| C0-11 | Potencia instalada | **2 × 519 kW = 1 038 kW** (req. +2,4 %; con η_o 0,62 −4,2 %); V 90 % MCR 22,8 kn calma / 20,7 kn con +15 % | A4-45 |
| C0-12 | Consumo de diseño / esperado | 11,52 L/MN = 242 L/h / 8,93 L/MN = 188 L/h | A4-45 |
| C0-13 | Combustible útil / autonomía 21 kn | **4 150 L** (2 × 2 075; z2 1,857 m, y 1,87–3,20, x 2,50–5,05) / **360 MN (300 MN con reserva 20 %; reserva real 20,1 %)** | A4-44/45 |
| C0-13b | Autonomía a 15,5 kn | 397 MN (331 con reserva 20 %), 10,44 L/MN; orientativa | A4-45 |
| C0-14 | Habilitación nueva + electricidad | 0,581 t + 0,100 t, sumadas a rosca | A4-36 |
| C0-15 | Eléctrico | sin grupo electrógeno (GEN eliminado, A3-61); 2 alternadores 24 V 100 A; inversor 3 kVA; banco 24 V 200 Ah | A4-29 |
| C0-16 | Tanques de agua | dulce 200 L / negras 120 L / grises 100 L | A3-37 |
| C0-17 | Hélice / eje | sin túnel; D 0,90 m, 5 palas; hub (1,30; ±1,75; **0,152**); motores y 1,10, brida x **6,5**; descenso reductor 0,30 m [EST, sin fuente]; **ε 7,8°; ψ 13,8°**; huelgo punta–casco 0,20 D; cobertura 0,42 D | A4-42, A3-59, A4-45 |
| C0-18 | Hueco sobre tanque de combustible | 0,52 m (≥ 0,50) | A4-44 |

## Puntos NO cerrados (v8)
1. Masas [EST] de habilitación (cubiertas por margen 15 %). 2. Descenso 0,30 m y ángulo máximo del reductor, límite 15° de Gerr, pérdida 0,25 %/° de ψ: sin fuente. 3. sfoc a carga parcial ×1,05 [EST]. 4. Reserva 20,1 % sin holgura: A3-63 (parabrisas/deflectores) puede obligar a ampliar tanque. 5. LCG−LCB llegada +1,31 % Lw. 6. Mantenimiento (A3-60): ESC_SM 0,25 m, extracción monobloc, TAD hueco 0,05 m: de A3.

## Debate con Agente 3 (A4-44…46)
A4 → A3: acepto P6,5 (motores +0,5 m; BH3 a 1,00 m es razonable: no recomiendo mover BH3). Tanque: apliqué tu propuesta (tope 1,857 m, y_int 1,87); regenerá `tanques_c04_A3.csv` y MANT. Estado: **propuesta A4, pendiente de A3**.
## Pedidos al Agente 2 (v8)
Sin nuevos; siguen vigentes los de v7/A4-40…43 (reductor angular, Gerr 15°, ABS/ISO hueco sobre tanque 0,5 m).

---
# A4-47…A4-52 – Debate con Agente 3, RONDA 1 (revisión de A3-54…A3-64) (Agente 4, 2026-12-05)
Protocolo CLAUDE.md (debate A3–A4): no se toman cambios no triviales solos; todo lo que cambia valores queda como **propuesta para la ronda 2**. Cálculos: `calculos/agente4/ronda1_a363_364/v8_esc{A..F}.py` (copias de `cierre_v8.py` solo con `EXTRAS_MASA`/`DELTA_R_KN` editados; `cierre_v8.py` NO se tocó; salidas `/tmp`, regenerables con `python3 -I v8_escX.py`). Base v8 vigente: Δ 36,11 t, R 42,4 kN, 11,52 L/MN, reserva 20,1 % con 4 150 L.

## Debate con Agente 3 (Ronda 1: A3-54…A3-64)

### A4-47 | A3-54…58 (formas vs Fung/NPL/Mercier) — **ratificada con condiciones** (acordada con A4 en lo sustantivo)
Recalculado: CP = ∇/(Am·Lw) = (34,88/1,025)/(2,462·19,5) = **0,709** (A3: 0,710 ✓); CB = 34,03/(19,5·5,3·0,98) = 0,336 ✓ (B flotación 5,3 m, Lw/b = 3,68 ✓). R Savitsky v8 42,4 kN = 0,1197 Δ (A3 usa 0,1196 ✓): +20–27 % sobre Mercier–Savitsky (33–35 kN) coincide con mi lectura de conservadurismo; **la potencia no se baja por M-S** (sin rangos de validez verificados, F22).
- Ratifico: mantener CP 0,71, LCB 0,430, A_T/A_X 0,58, P5 (18°) **no aplicada**, definición única de LCB/LCG "desde el espejo, % Lw". LCG−LCB v8 = −0,76 % Lw (plena) coherente con A3-54 (−1,0 → −0,78).
- Condiciones/objeciones menores: (a) A3-56 dice "b flotación 3,69": es **Lw/b = 3,69** (b = 5,3 m); corregir el texto (si no, parece fuera de 3–5). (b) P5 "≤ −1 % de R [EST]": sin cálculo; no la pido (coincido con A3 en no reabrir C0). (c) Agua dulce 200 L vs 300 L de Damen: dato de tanque, **no lo decido solo**: 11 personas × 15 h de operación, +100 L = +0,1 t y +0,1 m³ en E4 (afecta LCG/tanques): propuesta para ronda 2 (mi inclinación: mantener 200 L, ya cumple A3-37/Ordenanza si A2 confirma mínimo).

### A4-48 | A3-59…62 (P7 parcial: ε 7,8°, ψ 13,8°, huelgo 0,181 m, motores +0,5 m, hub 0,152, mantenimiento, GEN/CO2/sentinas) — **ratificada con condiciones**
Recalculado con `eje_v8.py` (A4-45, desde su JSON): ε 7,79° (x-z 7,85°), ψ 13,83°, huelgo 3D 0,181 m = 0,201 D (F19 0,15–0,20 D: borde superior; **cumple**), cobertura 0,42 D; LCG 8,226 vs 8,233 m de A3 (diferencia 7 mm = tabla de pesos distinta, tolerable). Acepto P6,5 en vez de P7 literal (ya dicho en A4-45).
- **GEN**: confirmado que la tabla A4 no tiene grupo electrógeno; `sistemas_electricos` 0,71 t (A3) **no puedo verificar si incluye GEN** (el JSON da solo peso/centro). Condición: A3 declara la composición de 0,71 t; si incluía un GEN de ~0,3–0,5 t, se resta en ronda 2 (efecto: −Δ, margen mayor).
- Condiciones persistentes (no cerradas, [EST]): descenso 0,30 m, límite 15° de Gerr, soporte/skeg z −0,298: sin fuente (pedidos a A2).
- Mantenimiento (4 "no cumple"): hueco sobre TF resuelto con A4-44 (0,52 m); pendientes de ronda 2: ESC_SM 0,25 m (motor–escalera), extracción monobloc, TAD/TAN/TAG hueco 0,05 m. No decido cambios de escalera/motor sin su revisión conjunta.

### A4-49 | A3-63 (parabrisas 15° tope a proa, visera 0,31 m, vidrio 8+8) — **ratificada con condiciones** (geometría) / **objeción con cifras** (masa y espesor)
- **Reflejos (recalculado, reflexión especular desde ojos (11,10; 4,50) al punto medio del vidrio)**: top-out 15°: normal (−0,966; +0,259), rayo reflejado (−0,895; +0,446) = **sube** → refleja el cielorraso; rake aft 45°: normal (−0,707; −0,707), reflejado (+0,11; −0,994) = **baja** → refleja consola/instrumentos. **Confirmo la física de A3**: top-out es lo correcto contra el glare nocturno (coincide con IMO A.708(17) 4.2, citado por A3). Condición: cielorraso mate oscuro y **sin luminarias frente al patrón** (si no, el reflejo existe igual).
- **25 kPa**: no es un criterio mío (no figura en `decisiones_agente4.md`); es [EST] de A3. Plausible como pre-dimensionamiento (≈ ρ·g·2,5 m de carga de agua verde); verifico el cálculo de espesor: t = √(β·p·b²/σ) = √(0,376·24,1 kPa·0,9²/30 MPa) = **15,6 mm** monolítico equivalente ✓. **Objeción**: un laminado 8+8 mm **no** equivale a 15,7 mm: entre el límite "sin acople" (2·8³)^(1/3) = **10,1 mm** y el monolítico 16 mm; para carga corta con PVB a 20 °C el acople es parcial. Propongo **10+10 o 12+12 mm** (límite sin acople 12,6 / 15,1 mm) o verificación C3 con ISO 12215-5/12216 (A2 debe conseguirla); la presión 25 kPa queda **[EST], sin fuente**.
- **Masa (objeción con cifras)**: A3 da +0,04 t de parabrisas/visera. Vidrio 8+8 ≈ 40 kg/m²; 10+10 ≈ 50 kg/m². Paños (2,0 m frontal + 2 × ~1,27 m oblicuos = 4,5 m) × 1,19 m = **≈ 5,4 m²** ⇒ **0,22 t (8+8) a 0,27 t (10+10)** + montantes y refuerzo de visera ≈ 0,03 t: **≈ 0,25–0,30 t, 6–7 veces lo propuesto**. Parte ya está en la rosca (parabrisas vigente de 45°, VENTANAS_ESCAPE 0,04 t): como incremento **0,24 t [EST]** a x 12,9, z 4,4 (todo, por falta de dato de A3 del vidrio vigente). Pedido a A3: masa del parabrisas vigente en la tabla para dar el incremento exacto.
- Visibilidad (0,99 m en x 13,5; pies ocultos > 14,5 m) y cámaras: sin objeción; Ord. 4-17 4.6.1 "claramente" sin fuente: A2.

### A4-50 | A3-64 (spray rails 0,08 m, x 10–19) — **ratificada con condiciones**: efecto en R/P/consumo/autonomía/tanque (cierre v8 recalculado)
- **Resistencia**: A3 aplica 2 % a R = 33 kN (M-S) ⇒ 0,66 kN y compara con "826 kW MCR" (dato viejo). Sobre mi R (42,4 kN, MCR 1 038 kW) 1–3 % ⇒ **0,42–1,27 kN; central 2 % = 0,85 kN** (≈ +9 kW de P_E, +0,8 % de 1 038 kW). Control físico: fricción de 2 × 9 m × 0,08 m = 1,44 m² mojados a 10,8 m/s, Cf 0,0025: 0,5·1025·10,8²·0,0025·1,44 = **0,22 kN** (solo fricción; la presión de las caras llevaría al rango 0,4–1,0): el 2 % es razonable; **fuente: ninguna** [EST]. Propuesta para la ronda 2: usar **0,85 kN** (no 0,66).
- Resultados (`v8_esc*.py`, plena carga SUMA, η_o 0,58 diseño; MCR req. base 1 062 kW):
| Esc. | Masa extra (t) | ΔR (kN) | Δ plena (t) | R (kN) | MCR req. (kW) | L/MN | Reserva con 4 150 L | Tanque para 20 % |
|---|---|---|---|---|---|---|---|---|
| v8 base | 0 | 0 | 36,11 | 42,4 | 1 062 | 11,52 | 20,1 % | 4 146 L |
| D masa A3 sola | 0,14 | 0 | 36,27 | 42,6 | 1 068 | 11,57 | 19,6 % | 4 165 L |
| F parabrisas A4 sin rails | 0,24 | 0 | 36,39 | 42,6 | 1 071 | 11,61 | 19,1 % | 4 180 L (+30) |
| A (A3 literal) | 0,14 | 0,66 | 36,27 | 43,3 | 1 084 | 11,75 | **17,7 %** | 4 230 L (+80) |
| B (rails + parab. A4) | 0,34 | 0,66 | 36,50 | 43,6 | 1 091 | 11,83 | **16,9 %** | 4 259 L (+109) |
| E (rails 0,85 + parab. A4) | 0,34 | 0,85 | 36,50 | 43,9 | 1 096 | 11,88 | **16,4 %** | 4 277 L (+127) |
| C (rails 1,0) | 0,34 | 1,00 | 36,50 | 43,9 | 1 100 | 11,92 | 16,0 % | 4 291 L (+141) |
- **Conclusión: la reserva ≥ 20 % NO se mantiene** con ningún escenario que incluya rails (17,7 → 16,0 %); con solo el parabrisas queda en 19,1–19,6 % (< 20 %, sin holgura desde v8). Autonomía 21 kn con 4 150 L: 350–361 MN (300 MN con reserva 20 % ⇒ 292–300 MN); esperado (η_o 0,62) 9,1–9,25 L/MN ⇒ 450–455 MN: la autonomía esperada sobra, la reserva es de **diseño**. Potencia: MCR req. +2,0–3,7 % vs 1 062 kW: con η_o 0,58 queda +5–6 % sobre 1 038 kW (η_o 0,62: −1…−2 %, cumple); **se mantiene 2 × 519 kW** (la V al 90 % MCR con +15 % de mar baja de 20,7 a 20,1–20,4 kn: leve incumplimiento de 21 kn con η_o 0,58, no con 0,62). Δ +0,15…+0,39 t ⇒ T +8 mm; asiento 4,2–5,4 cm por popa (LCG −0,51…−0,66 % Lw, mejor que −0,76 %); llegada LCG−LCB +1,43…+1,61 % Lw (> 1 %, ya señalado).
- **Tanque (decisión de ambos, no tomada)**: ampliar de 4 150 a **≈ 4 280–4 300 L útiles (+130…150 L, +3,2…3,6 %)** si se adoptan rails + parabrisas pesado. Dónde: el tanque largo (x 2,5–5,05 m) tiene hueco 0,52 m sobre tapa (mínimo 0,50): casi sin margen vertical; opción en planta: ensanchar/prolongar ≈ 0,12 m de x (≈ +3 % de volumen) o y_int; afecta pasillo/BAT (A3-60, corredor 0,72 m) y LCG (≈ +0,1 t). Alternativas para la ronda 2: (1) **no adoptar rails** (queda solo parabrisas: +30 L), (2) adoptarlos y ampliar tanque, (3) reducir la reserva a 15 % con aval de la alumna (**no** lo propongo: el requisito 20 % es de A7/C0-R07). Mi recomendación: **(1)** — a Fn∇ 1,9 y λ = 3,3 el beneficio de trim es nulo (A3), el spray lo cubre el flare/roda de 52–62° y el ahorro de ~130 L de tanque evita rehacer E2. Si la alumna valora cubierta seca, (2).

### A4-51 | Pendientes de ronda 2 (propuestas, sin decidir)
1. Rails sí/no y, si sí, ΔR = 0,85 kN [EST], tanque +130–150 L. 2. Masa de parabrisas: incremento = (vidrio 10+10 ≈ 0,27 t + montantes 0,03 t) − masa vigente (A3 informa). 3. 25 kPa y laminado: A2 (ISO 12215-5/12216, HSC Code). 4. Composición de `sistemas_electricos` 0,71 t (¿GEN?). 5. ESC_SM/extracción monobloc/hueco TAD. 6. Agua dulce 200/300 L. 7. Para incorporarlas al cierre: `EXTRAS_MASA` y `DELTA_R_KN` de `cierre_v8.py` (A4-46): **no se editaron** hasta acordar.

### A4-52 | Estado de ratificación Ronda 1
A3-54…58: **acordada con A4 con condiciones** (corregir "b flotación 3,69"; agua 200/300 L a ronda 2). A3-59…62: **acordada con A4 con condiciones** (composición 0,71 t; pendientes de mantenimiento). A3-63: **geometría/reflejos acordada**; **espesor y masa: objetados con cifras** (10+10/12+12, +0,24–0,30 t). A3-64: **propuesta; reserva 20 % no se cumple con rails (16,4–17,7 %)**: ampliar tanque ≈ +130 L o descartar los rails: decisión conjunta en ronda 2.

---
# A4-53…A4-58 – Debate con Agente 3, RONDA 2 (respuesta a A3-65…A3-76) y cierre v9 (FINAL C0) (Agente 4, 2026-12-05)
Cálculos: `calculos/agente4/ronda2/tanque_v9.py` (opciones de tanque) y `cierre_v9.py` (copia de `cierre_v8.py` con tanque x 2,5–5,15, parabrisas 12+12 y sin rails; `cierre_v8.py` no se tocó). Reproducir: `cd calculos/agente4/ronda2 && python3 -I cierre_v9.py` (salida `salida_v9/cierre_v9.txt`). Nota: la línea "Adoptado: ... x 2,5-5,05" de esa salida es texto fijo heredado; el tanque calculado es 4 315 L.

## Debate con Agente 3 (Ronda 2: A3-65…76)

### A4-53 | A3-71/72 | Reserva de combustible y tanque — **acordada con A3 (opción A de A3-71)**
- **Reconciliación 20,1 % vs 19,2 %**: los tanques coinciden (V geom. 2 216,8 vs 2 227,8 L c/u; útil 4 150 vs 4 171 L; ambos: llenado 98 %, f_estr 0,97, inútil 1,5 %, ρ 0,85, sfoc 0,215 con +15 % de mar, η_o 0,58, 300 MN a 21 kn). La diferencia es **solo el consumo**: R 42,4 (A4) vs 42,8 kN (A3, +0,9 % por área frontal de aire) ⇒ 11,52 vs 11,61 L/MN (+0,8 %). 4 150/(300·11,52) = 20,1 %; 4 150/(300·11,61) = **19,2 %**. Acepto que 0,1 pt está dentro del ruido: la frase "≥ 20 %" no era robusta.
- **Opción A adoptada**: tanque x 2,50–**5,15**, y_int 1,87, z2 **1,857** (hueco 0,52 m se mantiene): V geom. 2 305,1 L c/u, **útil 4 315 L** (A3: 4 310). Cofferdam a BH2 **0,35 m** (BH1 0,50; corredor BAT 0,72 sin cambio). Masa llena +0,14 t. **Alternativa B** si A2 exige ≥ 0,45 m de cofferdam: x 2,5–5,05 con y_int **1,84** ⇒ 4 304 L, corredor a BAT 0,69 m (≥ 0,60), cofferdam 0,45 m. Mismo volumen: es una decisión de arreglo de A3, no cambia valores C0.
- **Reserva con cierre v9** (con parabrisas 12+12, sin rails; consumo de diseño 11,68 L/MN): 4 315/(300·11,68) = **23,1 %**; con la cadena de A3 (+0,8 %): **22,2 %**; autonomía 369 MN (308 MN con reserva 20 %). Robusto ≥ 20 % **con parabrisas incluido**. Esperado (9,06 L/MN): reserva 59 %, 476 MN.
- **Con rails (0,85 kN) y parabrisas**: ≈ 11,95 L/MN ⇒ 20,4 % (19,4 % con la cadena de A3): **ni siquiera 4 315 L es robusto con rails** ⇒ ver A4-54.
- Pedido A2 vigente: ancho mínimo de cofferdam y hueco sobre tanque (ABS/ISO).

### A4-54 | A3-64/71 | Spray rails — **DESCARTAR** (propuesta A4; A3 los declara "opcionales" en A3-64, no objetó el descarte: acordada salvo objeción de A3)
Evidencia de beneficio de A3 (A3-64, leída): (i) "el beneficio de trim es despreciable (λ 3,3)"; (ii) beneficio de spray lateral/cubierta seca: **cualitativo**, sin fuente en `fuentes/` (Savitsky-Brown 1976 / Blount NV, pedido a A2); (iii) cortina calculada 0,7–1,3 m < trancanil a 1,7–2,1 m en mar calmo (A3 mismo: "no pasa el trancanil"); con Hs 4 m el agua verde supera cualquier rail. Costo: R +0,66–0,85 kN [EST] (+1,6–2,0 % de MCR), +0,10 t, reserva 20,4 %→19,4 % con 4 315 L. Relación costo/beneficio desfavorable y no cuantificable ⇒ **no se incluyen en C0**; casco sin cambio; queda como opción de C2 si ensayos/NTUA muestran mojado de cubierta, con `DELTA_R_KN` ya disponible. Si la alumna los pide: tanque ≥ 4 430 L (y_int 1,82) + revisar motor (A3-70 cond. 3).

### A4-55 | A3-63 | Vidrio del parabrisas — **acordada con A3 (A3-78, ratificada en A4-59)** (antes: propuesta A4 pendiente de A3)
Postura A3: laminado 8+8, +0,04 t. Postura A4: límite sin acople (2·t³)^(1/3) = 10,1 mm (8+8) < 15,6 mm monolítico equivalente a 25 kPa [EST]; 10+10 ⇒ 12,6 mm; **12+12 ⇒ 15,1 mm** ≈ requerido (el acople parcial del PVB da margen). Adopto **12+12 mm** (≈ 60 kg/m² × 5,4 m² = 0,32 t + montantes 0,03 t − vidrio vigente ≈ 0,05 t [EST]) = **+0,30 t en (12,9; 0; 4,4)** en `EXTRAS_MASA` (efecto: Δ +0,05 t por margen 15 %, KG +0,003). Verificación definitiva en C3 con ISO 12215-5/12216 (A2); 25 kPa sigue [EST]. Si A3 prueba 10+10 con C3, el efecto es −0,05 t (despreciable en Δ, no cambia ninguna conclusión).

### A4-56 | A3-69 | Savitsky acotado vs libre — **acordada con A3**
Acepto la objeción: el acotado fija Lk = Lw ⇒ τ 4,14° y R **no depende del LCG** (no sirve para sensibilidades de trimado). Elección fundamentada: **valor de diseño = acotado** (R 43,05 kN v9; Lk > Lw no es físico en el modelo prismático; cota conservadora para potencia y consumo); **cota inferior = libre** (R 38,95 kN, τ 3,25°, Lk/Lw 1,18; **−9,5 %** en v9, −8,6 % en v8; P_E 421 kW ⇒ MCR req. ≈ 976 kW con la misma cadena). Para efectos de LCG/trimado usar el libre como indicador (≈ −2 % de R por +1 % Lw de LCG−LCB hacia proa, A3-69). La BWB (R/Δ 0,10–0,11) queda entre ambos (libre 0,108; acotado 0,119). Se mantiene la leyenda "±20–30 %" y que 11,7 L/MN es consumo de diseño (3 conservadurismos apilados) y 9,06 el esperado.

### A4-57 | A3-67 | Criterio de trimado — **acordada con A3 (ratifico)**
Reemplazo "LCG−LCB ±1 % Lw" por **|asiento estático| ≤ 0,5°** (≈ 17 cm con Lw 19,5 m). Fuente: NTUA 1 (F06): "trim inicial ±0,5° sin efecto notable"; NTUA 2 (F07): trim por popa 0,5° aumenta R, por proa 0,8° lo reduce (el valor es de modelos de semiplaneo Fn 0,5–0,9: orientativo para nuestro Fn_V 1,9). Condición propia: el sentido penalizante es **por popa**; v9: +4,9 / +5,4 cm por popa (0,14–0,16°) y 10,4 cm por proa en llegada (0,31°): **cumple todos**. LCG−LCB v9: −0,59 / −0,65 / **+1,53 %** Lw (llegada, +1,31 % en v8): rotular "aceptable, sin acción" (A3-67). El ±1 % Lw queda como indicador, no como requisito.

### A4-58 | Pendientes míos y cierre — resueltos
- **`sistemas_electricos` 0,71 t** (`pesos.py` l. 40): 0,30 t cables y tableros + 4 baterías × 0,065 t (Ord. 4.9.1) = 0,26 t + alternadores 0,15 t. **Sin grupo electrógeno** (confirmado; el GEN de A3-61 no tenía masa en mi tabla). Un GEN real (0,25–0,30 t) quedaría dentro del margen de 4,0 t.
- **Holgura de motores**: motores+reductores 2,958 t = 2,85 kg/kW (vs 2,4 kg/kW = 2,49 t): **+0,47 t de conservadurismo explícito** (reductor angular sin ficha); el margen 15 % se aplica sobre ella (+0,07 t): declarado, sin cambio.
- **Agua dulce**: se mantiene **200 L** [EST] (18 L/persona, 11 personas; Damen Stan Pilot F27: 300 L = referencia). 300 L cuesta +0,1 t y 0,1 m³ bajo cuchetas (E4) sin verificar espacio: reabrir solo si A2 trae mínimo normativo > 200 L.
- **Corrección**: "b flotación 3,69" de A3-56 es **Lw/b = 3,69** (b = 5,3 m; ya anotado en A4-47).
- **GMt para C1**: el menor con/sin asiento por condición: 2,85 / 2,83 / **2,58** m (v9).
- **Resultado v9**: Δ 36,60 t, R 43,0 kN, MCR req. 1 078 kW (+3,8 % vs 1 038; con η_o 0,62 −2,9 %), V al 90 % MCR +15 % mar 20,4 kn (η_o 0,58) / 21,4 kn (0,62). **Se mantiene 2 × 519 kW** con la advertencia de A3-70 (η_o ≥ 0,57; confirmar rating en C2). Eje/hélice/huelgos sin cambio (ε 7,8°, ψ 13,8°, 0,181 m).

## Cierre v9 (FINAL C0) y estado
Reemplaza a v8. Cambios vs v8: tanque 4 150 → 4 315 L (x 2,5–5,15), parabrisas 12+12 (+0,30 t), rails descartados. Todo lo anterior: **acordada con A3** (A4-53, 56, 57, 58 y descarte de rails salvo objeción) salvo **A4-55 (espesor/masa del vidrio): propuesta A4 pendiente de A3**; si A3 mantiene 8+8/+0,04 t, el efecto en v9 es Δ −0,28 t, R −0,1 kN y reserva +0,1 pt (no cambia conclusiones); se eleva a la alumna solo si persiste el desacuerdo. Tareas A3 (ya propuestas en A3-76): regenerar JSON/CSV (tanque x 5,15, centros v9), alinear `valores_finales_C0.md`, avisar al A5 de la copia desactualizada.

## [SUPERADA por v10 FINAL C0, A4-69] Valores canónicos C0 **v9 (FINAL)** (cota superior conservadora: casco 14,33 t; v10 la reemplaza como tabla vigente)
| ID | Variable | Valor | Origen |
|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada (10 %) | **36,60 / 36,17 / 32,92 t** | A4-58, cierre_v9 |
| C0-02 | Rosca (margen 15 % = 4,02 t) / porte bruto | 30,80 t / 5,80 t | cierre_v9 |
| C0-03 | T de diseño (Lw/2 con asiento, plena carga) | **0,998 m** (Tpp 1,022 / Tpr 0,973); calado navegacional 1,278 m | cierre_v9, A3-59 |
| C0-04 | LCG (plena / salida / llegada) | 8,253 / 8,246 / 8,698 m = 0,423 / 0,423 / 0,446 Lw | cierre_v9 |
| C0-05 | LCG − LCB | −0,115 / −0,127 / +0,298 m (−0,59 / −0,65 / +1,53 % Lw) | cierre_v9 |
| C0-06 | Asiento (criterio ≤ 0,5°, A4-57) | 4,9 / 5,4 cm por popa; 10,4 cm por proa (llegada) | A4-57 |
| C0-07 | KG | 1,837 / 1,852 / 1,885 m | cierre_v9 |
| C0-08 | KMt (casco P1, T 0,98 m) | 4,668 m | A3-35 |
| C0-09 | GMt sólido sin / con asiento; para C1 el menor | 2,85 / 2,94 · 2,83 / 2,92 · 2,76 / 2,58 m; C1: 2,85 / 2,83 / 2,58 | A3-68, cierre_v9 |
| C0-10 | R y potencia a 21 kn (Savitsky acotado; libre = cota inferior) | R 43,0 kN (libre 38,9; −9,5 %); P_E 465 kW (421); P_B 844 kW calma / 970 kW (+15 %); MCR req. 1 078 kW | A4-56 |
| C0-11 | Potencia instalada | **2 × 519 kW = 1 038 kW** (req. +3,8 %; con η_o 0,62 −2,9 %); V 90 % MCR 22,6 kn calma / 20,4 kn con +15 % | A4-58 |
| C0-12 | Consumo de diseño / esperado | 11,68 L/MN = 245 L/h / 9,06 L/MN = 190 L/h | cierre_v9 |
| C0-13 | Combustible útil / autonomía 21 kn | **4 315 L** (2 × 2 157,5; x 2,50–5,15, y 1,87–3,20, z2 1,857) / **369 MN (308 MN con reserva 20 %; reserva real 23,1 %, 22,2 % con la cadena de A3)** | A4-53 |
| C0-13b | Autonomía a 15,5 kn | 406 MN (339 con reserva 20 %), 10,62 L/MN; orientativa | cierre_v9 |
| C0-14 | Habilitación nueva + electricidad + parabrisas 12+12 | 0,581 t + 0,100 t + 0,30 t, sumadas a rosca | A4-36, A4-55 |
| C0-15 | Eléctrico | sin GEN; `sistemas_electricos` 0,71 t = cables/tableros 0,30 + baterías 0,26 + alternadores 0,15; inversor 3 kVA; banco 24 V 200 Ah | A4-58 |
| C0-16 | Tanques de agua | dulce 200 L [EST] / negras 120 L / grises 100 L | A3-37, A4-58 |
| C0-17 | Hélice / eje | sin túnel; D 0,90 m, 5 palas; hub (1,30; ±1,75; 0,152); brida x 6,5; ε 7,8°; ψ 13,8°; huelgo 0,20 D; cobertura 0,42 D; descenso reductor 0,30 m [EST] | A4-42, A3-59 |
| C0-18 | Hueco sobre tanque de combustible / cofferdam a BH2 | 0,52 m (≥ 0,50) / 0,35 m (sin dato normativo; alternativa B 0,45 m) | A4-53 |
| C0-19 | Spray rails | **no incluidos** | A4-54 |

## Puntos NO cerrados (v9)
1. Masas [EST] de habilitación y vidrio (vidrio 12+12 ya acordado con A3, A4-59; masa 0,30 t sigue [EST]). 2. Descenso 0,30 m, límite 15° de Gerr, pérdida 0,25 %/° de ψ, η_o 0,58: sin fuente. 3. Cofferdam 0,35 m y hueco 0,50 m: sin dato normativo (A2). 4. 25 kPa y ISO 12215-5/12216 (A2). 5. MCR req. +3,8 % con η_o 0,58 (cubierto por η_o real ≥ 0,57; confirmar en C2). 6. ESC_SM/extracción monobloc/hueco TAD (A3). 7. sfoc carga parcial ×1,05 [EST].
## Pedidos al Agente 2 (ronda 2)
Sin nuevos; vigentes: cofferdam y hueco sobre tanque (ABS/ISO), ISO 12215-5/12216/11591, Savitsky-Brown 1976/Blount (rails), Gerr 15°, reductor angular, mínimo de agua dulce.


# A4-59…A4-62 – Debate con Agente 3, RONDA 2 (cierre de A3-77…82) (Agente 4, 2026-12-05)
Cálculos: `calculos/agente4/ronda2/cierre_v9.py` (se le agregó el export CSV; reproducir `cd calculos/agente4/ronda2 && python3 -I cierre_v9.py`). Salidas nuevas: `salida_v9/tanques_c04_A4_v9.csv` (COMB 2 × 2 157,5 = **4 315 L**, x 2,50–5,15) y `salida_v9/condiciones_carga_v9.csv` (3 condiciones, modos SUMA vigente y ABSORBE, con vidrio +0,30 t en x 12,9 / z 4,4). Las salidas viejas de `calculos/agente4/tanques/salida/` (x 5,05; Δ 34,9 t) están **superadas**: no usar.

### A4-59 | A3-78 | Vidrio 12+12 mm, +0,30 t en (12,9; 0; 4,4) — **acordada con A3**
Ratifico A3-78 (A3: 0,34–0,37 t brutas con área real 4,96 m²; A4: 0,32+0,03 t, menos vidrio vigente ~0,05 t [EST] ⇒ +0,30 t; coinciden). **Verificado que v9 lo incluye**: `EXTRAS_MASA` en `cierre_v9.py` línea 24 ⇒ suma a la rosca antes del margen 15 % (modo SUMA); columna `incluye_vidrio` del CSV. Condición: A3 lo deja en el JSON solo como `parabrisas.masa_incremento_t` (no como ítem de "nuevos") para no duplicarlo. Espesor sigue [EST] hasta ISO 12215-5/12216 (A2). Spray rails: descartados (A3-79 = A4-54), acordada. Trimado ≤ 0,5° (A3-80 = A4-57): acordada.

### A4-60 | A3-60/80 | Mantenimiento en sala de máquinas — revisión de mitigaciones — **acordada con A3 con 3 condiciones; sin desacuerdo a elevar**
**Fuente de manual**: NO hay manual de instalación/servicio de Volvo D16 ni Scania DI13 en `fuentes/` (F04 solo da DI13: 1 285–1 295 kg, 12,7–13 L; D16 sin peso). Una búsqueda web solo devolvió índices (Volvo Penta pubs, Scribd) sin leer ninguna página: **todo valor de espacio de servicio del fabricante es [NV]**; se usa práctica de ingeniería, no cifras de manual. Pedido a A2 (ver abajo).
1. **ESC_SM a 0,25 m del flanco (x 8,15–9,0; 0,85 m de los 2,5 m del motor = 34 %)**. Criterio: es una vía de escape (uso en emergencia) con la sala a 4,5 m (E3 de 4,5 m); no es puesto de trabajo. El mantenimiento rutinario (aceite, filtros, correas, varilla) se hace en el tramo de pasillo libre x 6,5–8,15 (1,10 m entre motores, 1,65 m libres) y en el frente (1,00 m a BH3). **Acepto la mitigación (ii) de A3-60 en su primera mitad**: elegir lado de servicio (filtros/varilla/llenado) hacia crujía y hacia el tramo de popa-media. **Rechazo** la segunda (escala a 60°/9 peldaños): rehacer cabeza y aberturas (ya con holgura 0,05 m bajo vigas) por un beneficio de unos 0,05–0,10 m. Condiciones: (a) A3/A5 confirmen con el plano de instalación del motor elegido que ningún punto de servicio diario cae en x 8,15–9,0 del flanco interior; (b) simetría: ambos motores con el lado de servicio hacia crujía (si el fabricante lo permite; si no, para un motor el lado de servicio es el exterior: libre 0,87 m a z 1,02 pero piso transitable de solo 0,14 m ⇒ habría que agregar planchada/pasarela en el flanco exterior, +0,1 t [EST]); (c) pie de la escala sin objetos fijos a los lados.
2. **Hueco 0,05 m sobre TAD/TAN/TAG (E4, bajo cuchetas)**: tanques de 200/120/100 L (A3-37; PE rotomoldeado) servidos por la cara del pasillo (boca 0,40 × 0,55 m, pasillo 1,10 m): práctica normal de tanque bajo cucheta. **Acepto**, con el cambio concreto a A3: **(i) todas las conexiones (venteo, llenado, sonda de nivel, descarga) y la boca de inspección en la cara del pasillo, ninguna en la tapa**; **(ii) base de cucheta con panel desmontable (≥ 0,60 × 0,60 m, tornillos) sobre cada tanque** para retirar el tanque entero (alto ≈ 0,84 m: sale por la cara del pasillo al incluir un panel de faldón), y **(iii) cuchetas no pueden quedar con ropa de cama fija sobre el panel** (nota de uso). Sin esto el hueco 0,05 m **no cumple** y A4 no lo acepta.
3. **Extracción de motor/reductor**: monobloc 2,5 m por ESC_MOT: sin trayectoria (alto libre 1,75 m impide girar) ⇒ **inevitable y aceptable**: ningún lancha de este porte saca el conjunto montado por una escotilla; práctica = por partes (reductor + motor) o con **parche de cubierta (soft patch) abulonado** sobre los motores para el cambio de potencia. **Acepto A3-60 (iii) y A3-80 de A3**: extracción por partes por ESC_MOT (ventana 1,85 × 1,30 m; motor 1,70 m [EST] ⇒ margen 0,08/0,10 m **demasiado escaso para un aparejo real**). Cambios concretos a A3: (a) **dibujar el parche de cubierta desmontable de mínimo 2,2 × 1,3 m** (x ≈ 5,6–7,8, sobre el motor; sin cabina encima: la cabina empieza en x 7,5 ⇒ validar x 5,6–7,45) con chapa abulonada y sellada, en lugar de depender solo de la ventana de ESC_MOT; (b) **viga de izaje fija / 2 cáncamos con SWL ≥ 2 t [EST]** (motor DI13 ≈ 1,3 t, F04; reductor aparte) sobre cada línea de motor (la viga de cubierta tiene hueco 0,29 m); (c) declarar en C5 el procedimiento: desconectar eje en BH2, retirar reductor, luego motor, dos pasadas. **El largo real del motor (D16 / DI13) es [NV]: verificar con la ficha** (pedido a A2).
**Para la alumna** (no es desacuerdo; es validación con datos que no están en `fuentes/`): confirmar con el plano de instalación del fabricante (a) lado de servicio y (b) envolvente del motor (largo/alto) y reductor. Si el motor real supera 1,85 m, el parche de cubierta pasa de recomendado a obligatorio.

### A4-61 | Regeneración de salidas — hecha
`tanques_c04_A4_v9.csv`: COMB_ES/BR x 2,50–5,15, y_int 1,87, z2 1,857, V geom. 2 304,9 L c/u, útil **2 157,5 L c/u = 4 315 L**, masa llena 1,862 t c/u, LCG 3,841 m (A3: 4 310 L; diferencia 0,1 %); demás tanques sin cambio. `condiciones_carga_v9.csv` (SUMA): plena Δ **36,597 t**, LCG 8,253, KG 1,837, T 0,998, GMt 2,853/2,936; salida 36,173 / 8,246 / 1,852 / 0,992; llegada 32,924 / 8,698 / 1,885 / 0,964 (asiento −10,4 cm, GMt 2,758/2,581). **Coinciden con v9 y con la tabla canónica**. Consecuencia: las condiciones de carga del cierre de A3 (`condiciones_carga_c04_A3.csv`, p. ej. Δ 35,29 t) son anteriores a vidrio/tanque 4 315 L ⇒ A3 debe regenerarlas con +0,30 t y centros v9 (propuesta a A3; no editado).

### A4-62 | Tabla canónica
**Confirmo la tabla "Valores canónicos C0 v9 (FINAL)" como ÚNICA vigente** (sin cambios de valores en esta ronda; v1–v8 superadas). Estado: A4-53, 54, 56, 57, 59 y el cierre v9 = **acordada con A3**; A4-60 = acordada con A3 con las condiciones indicadas (pendiente de su confirmación escrita). Cambios concretos pedidos a A3: ver A4-60 (2: conexiones en cara de pasillo + paneles de cucheta; 3: parche de cubierta ≥ 2,2 × 1,3 m + cáncamos SWL ≥ 2 t; 1: lado de servicio hacia crujía) y regenerar condiciones de carga. Pedido a A2: manual de instalación/servicio del Volvo D16 y Scania DI13 (envolvente, lado de servicio, espacio de extracción).


---
# Auditoría regla R² ≥ 0,8 (CLAUDE.md "Regla de regresiones") – Agente 4, 2026-12-05
Reproducir: `cd calculos/agente4/auditoria_r2 && python3 -I auditoria_r2.py` (salida `salida/auditoria_r2.txt`; usa `casco_areas.py`, geometría de A3). Estado de todo lo nuevo: **propuesta** (a debatir con A3; A4 no decide solo). Las tablas "Valores canónicos C0 v9" NO se modificaron: la reclasificación se agrega encima.

## A4-63 | Auditoría: regresiones propias con R² medido
- Δ = k·(LOA·B)^a: n = 17, a 1,19, σ_ln 0,18, **R² = 0,55** (log-log). P_inst = k·(Δ·V)^a: n = 45, σ_ln 0,26, **R² = 0,29** (el "0,42" citado era de otra versión de la muestra; con la muestra actual da 0,29; ambos < 0,8). Rango: 15–22 m, mezcla de materiales y velocidades de 22–30 kn.
- **Veredicto**: ninguna de las dos sirve como dato. Δ = 36,6 t del cierre **no** se contrasta con la regresión de Δ y la potencia de 1 038 kW **no** se respalda con la regresión de potencia (se usaba como "consistente con 1 070 kW", A4-09/A4-10): esas frases quedan retiradas. Se conservan solo como orden de magnitud ("la muestra instala 2 × 380–600 kW para 22–28 kn").
- El coeficiente K_casco = 0,050 t/m³ ("calibrado con la muestra", Watson/Parsons no verificado, F03) hereda R² = 0,55 ⇒ **no es dato**.

## A4-64 | Casco de aluminio: escantillonado preliminar (reemplaza K·Lw·B·D)
Método (física, no regresión): masa = Σ área × espesor × ρ (5083-H116, 2 700 kg/m³) + rigidizadores + mamparos + elementos locales. Áreas de `casco.py` de A3: fondo 86,5 m², costados 71,8 m², cubierta 107,8 m²; mamparos BH0–BH5 (A3) 9,9/10,5/10,9/10,6/9,4/4,6 m². Espesores por panel t = s·√(0,5·p/σ), s 0,35–0,40 m, σ adm 100 MPa, p fondo 50–65 kPa, costado 25–35 kPa, cubierta 12–18 kPa: **p y σ son [EST] (ISO 12215-5 no está en `fuentes/`, pedido a A2)**.
| Caso | Espesores fondo/costado/cubierta | Chapa | Rigid. | Mamparos | Quilla/roda/pantoque | Camas | Pisos int. | Tanques estruct. | Total (×1,06 soldaduras) |
|---|---|---|---|---|---|---|---|---|---|
| bajo | 7/5/4 mm | 3,77 | 1,32 | 1,02 | 0,69 | 0,35 | 0,95 | 0,47 | **9,1 t** |
| **central** | 8/6/5 mm | 4,49 | 2,02 | 1,02 | 0,69 | 0,35 | 1,12 | 0,55 | **10,9 t** |
| alto | 9/6/6 mm | 5,01 | 2,76 | 1,02 | 0,69 | 0,35 | 1,35 | 0,66 | **12,5 t** |
- Vigente (K·Lw·B·D) 14,33 t = **1,32 × central y 1,14 × alto**: queda fuera de la banda. La banda bottom-up es de ±15–20 % (rigidización por factor, espesores [EST]; Grubišić–Begović dan σ ≈ 10,3 % para rosca de aluminio con coeficientes de casco por sección maestra, `metodos_ampliacion.md`): es **dato de base física con incertidumbre declarada**, no ≈ 30 %.
- **Propuesta (para debate con A3)**: pasar el casco de **14,33 t a 12,5 t (extremo alto de la banda: los cálculos bottom-up subestiman por elementos omitidos)**, central 10,9 t como valor esperado. Efecto (ver A4-65): Δ −2,1 t (−5,7 %), MCR req. −6 % (1 014 kW), consumo −6 %. **No se adopta aún**: cambia pesos, centros (x 8,97/z 1,35 del casco), potencia y tanques ⇒ requiere A3. Mientras no se ratifique, v9 queda como **cota superior conservadora** (14,33 t) y se rotula "supuesto de diseño, +14 % sobre el extremo alto de la escantillonada".
- Motores y reductores: **Scania DI13 1 285–1 295 kg secos por motor, mismo bloque 331–772 kW (ficha, F04)** ⇒ 2 × 1,295 = 2,59 t (dato de ficha). Reductor angular: sin ficha [NV]; 0,25–0,45 t c/u ⇒ conjunto 3,09–3,49 t. El valor vigente 2,958 t (2,85 kg/kW) cae dentro de la banda; el criterio "kg/kW" es una regresión implícita: **se reemplaza por 2,59 t (ficha) + reductores [NV, 0,25–0,45 t c/u]**. Cambio ≤ ±0,3 t (±1 % de Δ): no cambia conclusiones.

## A4-65 | Sensibilidades (Savitsky acotado, `potencia.py`; MCR_req = P_B,serv/0,90)
MCR requerida [kW], W 36,6 t (v9):
| η_o | margen serv. 10 % | **15 %** | 20 % |
|---|---|---|---|
| 0,55 | 1 087 | 1 137 | 1 186 |
| **0,58** | 1 031 | **1 078** | 1 125 |
| 0,62 | 964 | 1 008 | 1 052 |
| 0,65 | 920 | 962 | 1 004 |
Efecto del casco (rosca ×1,15 por margen SUMA):
| Casco | Δ plena t | R kN | MCR req. η 0,58 / 0,62 kW | L/MN | Reserva con 4 315 L |
|---|---|---|---|---|---|
| bottom-up bajo | 30,6 | 35,8 | 896 / 838 | 9,71 | 48 % |
| central | 32,6 | 38,1 | 955 / 893 | 10,35 | 39 % |
| alto (12,5 t) | 34,5 | 40,5 | 1 014 / 948 | 10,99 | 31 % |
| **vigente 14,33 t** | 36,6 | 43,0 | **1 078 / 1 008** | 11,68 | 23 % |
| vigente + 10 % rosca | 39,7 | 47,0 | 1 178 / 1 102 | 12,76 | 12,7 % (< 20 %) |
Otras: η_G 0,95: 1 101 kW; Savitsky libre (R −9,5 %): 975 kW; R +20 % (cota de rango M-S/NTUA, **orden de magnitud**): 1 293 kW; sfoc 0,225/0,205: L/MN ±4,7 % (reserva 18 %/29 %); margen servicio 10/20 %: L/MN 11,2/12,2 (reserva 29 %/18 %). Peor caso razonable (η_o 0,55 + vigente): 1 137 kW; mejor (η_o 0,62 + casco central): 893 kW. **La banda total de MCR req. es 0,9–1,15 MW: la potencia no se "demuestra" con un punto**.

## A4-66 | η_o 0,58 y MCR requerida 1 078 kW > 1 038 kW instalados: resolución (propuesta)
- **Base de η_o**: 0,58 **no sale de ninguna fuente** de `fuentes/` (ni de regresión: fue una elección de A4 ante la objeción A3, A4-07 punto 1). Cota física (teoría de cantidad de movimiento, T = R/2/(1−t), Va = V(1−w), w = t 0–0,10): η_ideal 0,86–0,89; con η_o/η_i 0,75–0,85 de hélice real ⇒ 0,64–0,76; reducido por Z = 5, Ae/A0 ≈ 0,6 (cavitación) y ψ 13,8° ([EST] 0,25 %/°) ⇒ 0,58–0,68. **Clasificación (b): supuesto de diseño conservador, banda 0,55–0,65**; se verifica en C2 con diagrama B-series y curva del reductor/motor.
- El desajuste (1 078 vs 1 038 kW, +3,8 %) está dentro de la incertidumbre de cada ingrediente (η_o ±0,03 ⇒ ±5 %; margen 15 % ±5 pts ⇒ ±4 %; R ±8–15 %, NTUA ±8 % F06/F07), pero **la regla no permite "fijar" 519 kW por "dentro del error"**: 519 kW **no es un rating de catálogo** (es MCR_req/2 redondeada).
- **Propuesta de potencia instalada: 2 × 551 kW = 1 102 kW** (rating existente en motores marinos de la muestra: D16MH 551 kW según fichas BWB y Scania DI13 331–772 kW, `motores_preliminar.md`; rating **a confirmar con el fabricante**). Fundamento: (i) cubre el caso base η_o 0,58, margen 15 % y casco vigente (1 078 kW, holgura +2,2 %) y también η_G 0,95 (1 101 kW); (ii) con η_o 0,55 faltan 3 % (1 137 kW): se acepta el riesgo, porque a η_o 0,55 la V al 90 % de MCR con mar es 20,4 kn (< 21) pero la Ord. 4.11 se cumple en calma (V 90 % MCR 23,0 kn); (iii) no cambia peso (mismo bloque DI13, 1,295 t) ni tanque (el consumo lo fija la potencia demandada, no la nominal; el tanque ya sale de P_B,serv). Alternativa: mantener 2 × 519 (solo defendible si A3 ratifica casco ≤ 12,5 t y/o C2 confirma η_o ≥ 0,587 ⇒ MCR req. 1 014–1 038 kW). Las dos alternativas se dejan a debate A3; la decisión final queda en C2 con diagrama de hélice y curva del fabricante. **Estado: propuesta (pendiente de A3).**

## A4-67 | Tabla de auditoría
Clasificación: **(a)** dato sustentado (base física / ficha / fuente verificada / cálculo); **(b)** referencia / orden de magnitud o supuesto de diseño con banda (no es valor "medido": se rotula así en el informe).
| Valor | Antes (base) | Clasificación | Nueva base | ¿Cambia? |
|---|---|---|---|---|
| Casco aluminio 14,33 t (K = 0,050 t/m³·Lw·B·D) | Watson/Parsons "calibrado a la muestra", R² 0,55 | **(b)** supuesto, +14 % sobre extremo alto de escantillonada | Escantillonado área × espesor × ρ: 9,1–10,9–12,5 t (±15–20 %); propuesta 12,5 t | **Propuesta** 14,33 → 12,5 t (Δ −2,1 t); v9 vigente como cota superior hasta que A3 ratifique |
| Superestructura 25 kg/m² ×1,35 + 0,25 t; habilitación, sistemas, HVAC, electrónica, cubierta (grupos [EST]) | estimaciones sin fuente | **(b)** supuesto, banda ±10,3 % de rosca total (Grubišić–Begović, aluminio, resumen) | cubiertos por el margen de 15 % (4,0 t); sensibilidad +10 % rosca: Δ 39,7 t, MCR 1 178 kW, reserva 12,7 % | No (rotular [EST]) |
| Motores 1,95 kg/kW + reductor 0,45 kg/kW (2,958 t) | regresión implícita kg/kW | **(a)** motor: ficha DI13 1,295 t c/u; **(b)** reductor angular [NV] 0,25–0,45 t | 2,59 t + 0,5–0,9 t = 3,09–3,49 t | Sí, ≤ ±0,3 t (±1 % de Δ) |
| Línea de ejes, hélices, timones (0,90 t) | [EST] | **(b)** | sin ficha; ±0,2 t | No |
| Regresión Δ (R² 0,55) y P_inst (R² 0,29) | contraste "consistente" | **no usable** | solo orden de magnitud | Se retira como respaldo |
| KG/D 0,60–0,80 | [EST] de práctica | **(b)**, solo control (no se usa para diseñar: KG sale de la suma de pesos) | KG 1,837 m por suma de pesos [(a) con las incertidumbres de masas]; KG/D 0,75 | No |
| Resistencia R 43,0 kN (Savitsky acotado) | método físico; cota inferior libre −9,5 %; M-S cota alta | **(a)** cálculo físico validado con NTUA ±8 % (F06/F07); incertidumbre declarada ±15 %; **M-S y R +20–30 % = orden de magnitud / cota** | sin cambio; rangos en A4-65 | No |
| η_o 0,58 (η_D 0,58; η_total 0,551) | elección de A4 sin fuente | **(b)** supuesto conservador; cota física 0,86–0,89 | banda 0,55–0,65; verificación C2 | No (se rotula; consumo esperado usa 0,62 también como supuesto) |
| η_H = η_R = 1; η_S 0,98; η_G 0,97 | [EST] | **(b)**, ±2 %; η_G 0,95: MCR 1 101 kW | confirmar con ficha ZF / reductor angular | No |
| Margen de servicio 15 % | decisión (mar, ensuciamiento, envejecimiento) | **(b)** supuesto de diseño; banda 10–20 %: MCR 1 031–1 125 kW | | No |
| Margen de rosca 15 % (4,0 t) | decisión de A4-08 (σ aluminio 10,3 %) | **(b)** supuesto con respaldo parcial (σ 10,3 %) | | No |
| sfoc 0,215 kg/kWh; ×1,05 bajo 60 % MCR | F04: 192–225 g/kWh a plena carga; ×1,05 [EST] | **(a)** 0,215 dentro de ficha a plena carga; **(b)** carga parcial ×1,05; esperado 0,205 (b) | banda ±4,7 %; curva del DI13/D16MH pedida a A2 | No |
| Consumo 11,68 L/MN (diseño) / 9,06 (esperado) | cálculo con (b) apilados | **(b)** diseño = cota superior; reserva 23 % (banda 18–29 % por sfoc y margen) | | No (rotular "de diseño") |
| Tanque 4 315 L | consumo de diseño + 20 % | **(a)** cálculo; reserva 12,7 % con rosca +10 %: no robusto | | No |
| Masa por persona 75 kg + 20/10 kg de equipaje | F05 §1 (MGN 347/MCA) verificado; equipaje 20 kg A4 | **(a)** 75 kg fuente; **(b)** equipaje | | No |
| Savitsky acotado vs libre | acotado = diseño, libre = cota inferior (−9,5 %) | **(a)** físico; ambos informan rango | | No |
| Mercier–Savitsky | +20–27 % sobre Savitsky; "cota superior" | **(b)** solo límite de rango (sin rangos de validez verificados, F22) | | No |
| Masas [EST] (habilitación 0,581 t, electricidad 0,10 t, vidrio 0,30 t, seguridad 0,275 t, víveres/agua, etc.) | estimaciones | **(b)** supuesto; total ≈ 1,5 t, ±30 % ⇒ ±0,5 t (±1,4 % de Δ) | cubiertas por margen 15 % | No |
| Potencia instalada 2 × 519 kW | MCR_req/2 redondeado | **(b)** (no es rating de catálogo); MCR_req 0,9–1,15 MW | **2 × 551 kW (1 102 kW)** rating existente | **Propuesta** (A3) |
| Δ 36,60 t; T 0,998 m; LCG; GMt | consecuencia de lo anterior | **(b)** con banda: Δ 30,6–39,7 t según casco y rosca | cadena de A4-65 | v9 vigente, banda declarada |

## Debate con Agente 3 (auditoría R² ≥ 0,8)
A4 → A3 (propuestas, ninguna adoptada sola): (1) casco 14,33 → 12,5 t (extremo alto de escantillonada) con efecto en Δ −2,1 t, LCG/KG del casco (x 8,97, z 1,35 [A3]), tanques de combustible (consumo −6 %, reserva 31 %): **requiere tu revisión** de espesores/áreas (`casco_areas.py` usa tu `casco.py`), de los pisos interiores 80 m² y de tanques estructurales 0,55 t; (2) potencia instalada 2 × 551 kW (rating a confirmar); si no ratificás (1), la mantengo en 1 078 kW req. ⇒ 2 × 551; (3) revisá mis supuestos de p y σ. Si A3 mantiene K·Lw·B·D, se rotula "supuesto de diseño, cota superior". Estado: **propuesta A4, pendiente de A3**.

## Texto listo para el Agente 5 (informe)
"Regla de regresiones: ninguna regresión con R² < 0,8 se usa como dato. Las regresiones de la muestra (Δ vs LOA·B, R² 0,55; potencia instalada vs Δ·V, R² 0,29; n = 17 y 45, 15–22 m) se muestran solo como orden de magnitud. El peso del casco de aluminio se estima por escantillonado preliminar (área × espesor × densidad más rigidizadores y elementos locales: 9,1–12,5 t, central 10,9 t; la versión por coeficiente de volumen daba 14,3 t y queda como cota superior conservadora). Motores: 1,295 t cada Scania DI13 (ficha). El rendimiento propulsivo η_o = 0,58 y los márgenes de 15 % (servicio y rosca) son supuestos de diseño con banda (η_o 0,55–0,65; margen 10–20 %), no datos medidos. La resistencia a 21 kn se calcula por Savitsky (validado con ensayos NTUA, ±8 %; incertidumbre declarada ±15 %); Mercier–Savitsky y +20–30 % se citan solo como cota de rango. Con estos supuestos la potencia de freno requerida resulta 0,9–1,15 MW según η_o, margen y masa del casco; se propone instalar 2 × 551 kW (1 102 kW; rating a confirmar con el fabricante), que cubre el caso base (1 078 kW) y se verifica en C2 con el diagrama de la hélice. Consumo 11,7 L/MN es de diseño (cota superior); el esperado, 9,1 L/MN (banda 8,4–9,9)."

## Pedidos al Agente 2 (auditoría)
(1) ISO 12215-5 (presiones y espesores de paneles de aluminio) y propiedades de 5083-H116 soldada; (2) ficha de peso del reductor angular ZF y del Volvo D16MH (551 kW); (3) Grubišić–Begović con coeficientes; (4) curva de η_o de hélice B-series (Oosterveld) para Z = 5, Ae/A0 0,6; (5) curva de sfoc a carga parcial.

## A4-68 | Revisión de la auditoría R² de A3 (B, D, Lw, deadrise); sensibilidad a β ±2° — estado: B y D ratificadas con A4 (condiciones); cierre v10 NO emitido (A4-63…67 sin respuesta de A3)
Script: `calculos/agente4/ronda3/sens_beta.py` (Savitsky acotado, v9 plena carga W 36,597 t, LCG 8,253, KG 1,837, η_o 0,58, margen 15 %); KMt de `calculos/agente3/c03_var_deadrise.py` (recalculado).
- **β ±2° (β_CG 19,14°)**: R 41,77 / 43,05 / 44,38 kN (∓3 %); τ 3,94 / 4,14 / 4,34°; MCR req. 1 046 / **1 078** / 1 111 kW (∓3 %, ∓32 kW). Con 2 × 551 kW (1 102 kW) cubre β ≤ 20,8°; con 2 × 519 (1 038) no cubre ni β −2°. KMt (β medio 20 → 18°): 4,668 → 4,614 m (−0,054 m, −1,2 %) ⇒ GMt 2,85 → ≈ 2,80 m. β 16° no es comparable: ese ajuste de A3 no convergió (costo 84; Δ y LCB distintos). Veredicto: el deadrise **no es sensible** (±3 % potencia, ±0,05 m GMt); queda como decisión de diseño sin base independiente, rotulada (b).
- **B 6,00 / D 2,45 vs mis pesos**: Δ 36,6 t y KG 1,837 m (KG/D 0,75) salen de la suma de pesos, no de B ni D. GMt 2,85 m con KMt 4,69 m; la banda de masas (Δ 30,6–39,7 t, A4-65) mueve KMt < 0,1 m ⇒ estabilidad inicial holgada (varias veces el mínimo normativo, a verificar en C2 con curva GZ). Potencia: compatible solo con 2 × 551 kW (A4-66). **Ratifico (acordada con A3, con condiciones)**: B y D como decisión de diseño (b); condición: A3 verifica el ancho interior de cabina (no lo recalculé: es su arreglo). Lw 19,50 por Lw/LOA 0,93 (n 12): lo acepto, la geometría de casco.py lo respalda.
- **R² de mis regresiones** (A4-63): Δ 0,55 (n 17); P_inst 0,29 (n 45): ninguna usada como dato.
- **Cierre v10 (FINAL C0)**: no emitido; A3-84… aún no existe. v9 sigue vigente. Si A3 objeta el casco 12,5 t: posturas 14,33 t (v9, Δ 36,6 t, MCR 1 078 kW) vs 12,5 t (Δ 34,5 t, 1 014 kW).


---
# A4-69…A4-71 – CIERRE v10 (FINAL C0) tras la ratificación de A3-84…87 (Agente 4, 2026-12-05)
Reproducir: `cd calculos/agente4/cierre_v10 && python3 -I cierre_v10.py` (salida `salida/cierre_v10.txt`, `condiciones_carga_v10.csv`, `sensibilidades_v10.csv`) y `python3 -I motor_forro_v10.py` (`salida/motor_forro_v10.txt`). El script reproduce primero v9 (Δ 36,597 t, MCR 1 078 kW) como control (assert). Sin commit ni push.

## A4-69 | Cierre v10 (FINAL C0): casco 12,5 t (banda 10,9–14,3 t) y 2 × 551 kW — estado: **acordada con Agente 3** (A3-84, A3-85, A3-87; sin cambio de arreglo ni de tanque)
Cambios vs v9: casco 14,33 → 12,5 t en (x 8,97; z 1,35); margen de rosca 15 % recalculado (SUMA); potencia instalada 2 × 519 → 2 × 551 kW (rating [NV]: confirmar con fabricante). Nada más.

**Revisión de A3-84/85 (recalculada)**: Δ 34,49 t (A3 34,49 ✓), KG 1,864 (1,863 ✓), LCG 8,211 m (8,215), GMt sin asiento 2,787 m (2,798; −0,4 %), T(Lw/2) 0,969 m (A3 0,975; difiere 6 mm: A3 usa otra definición de calado/asiento, mantengo el mío por consistencia con v9), LCG−LCB −0,95 % Lw (A3 −0,90), asiento +0,22° (≤ 0,5° ✓). MCR req. 1 012 / 1 068 / 947 / 903 kW (η_o 0,58/0,55/0,62/0,65) = A3 exacto; casco 12,5 t + rosca +10 %: **1 098 kW** (A3 1 109: difieren en cómo aplican el +10 %; ambos ≤ 1 102 ± 0,6 %). Coincido.

### Valores canónicos C0 **v10 (FINAL)** (ÚNICA tabla vigente; **superadas v1–v9**; en conflicto con cualquier valor previo prima esta)
| ID | Variable | Valor v10 (diseño) | Banda de incertidumbre y efecto | Origen |
|---|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada 10 % | **34,49 / 34,07 / 30,82 t** | casco 10,9–14,3 t: Δ 32,65–36,56 t (−5,3 / +6,0 %); casco 12,5 t + rosca +10 %: 37,25 t; η_o no afecta Δ | cierre_v10 [1] |
| C0-02 | Rosca (margen 15 %) / porte bruto | **28,69 t** / 5,80 t | rosca 26,85–30,76 t según casco; porte bruto fijo | cierre_v10 |
| C0-03 | T de diseño (Lw/2, con asiento); Tpp / Tpr | **0,969 m**; 1,006 / 0,932 m | 0,943–0,997 m (casco) ; 1,005 m con rosca +10 % | cierre_v10 |
| C0-04 | Asiento (plena / salida / llegada) | **+7,4 / +7,9 cm por popa (+0,22°); −8,4 cm (−0,25°) llegada** | criterio ≤ 0,5° ✓ (A4-57); casco bajo: +9,6 cm (0,28°) | cierre_v10 [5] |
| C0-05 | LCG (plena) / LCG−LCB | **8,211 m = 0,421 Lw / −0,185 m = −0,95 % Lw** (salida −1,02 %; llegada +1,29 %) | 8,169–8,252 m | cierre_v10 |
| C0-06 | KG (plena / salida / llegada) | **1,864 / 1,879 / 1,918 m** | 1,838–1,890 m (alto = casco liviano) | cierre_v10 |
| C0-07 | GMt sólido sin asiento (plena / salida / llegada); con asiento | **2,79 / 2,76 / 2,66 m**; 2,92 / 2,90 / 2,52 m (KMt 4,650 m) | banda 2,71–2,85 m (plena); para C1 el menor: **2,52 m** (llegada con asiento) | cierre_v10 [5] |
| C0-08 | R a 21 kn / P_E | **40,4 kN / 437 kW** (Savitsky acotado, η_o no entra) | casco 10,9–14,3: 38,2–43,0 kN; libre −9,5 %; M-S/NTUA cota +20–30 % (orden de magnitud) | cierre_v10 |
| C0-09 | MCR **requerida** (η_o 0,58; margen servicio 15 %) | **1 012 kW** | η_o 0,55–0,65: 1 068–903 kW; casco 10,9–14,3: 957–1 077 kW; banda total 0,85–1,16 MW; peor caso razonable (14,3 t, η_o 0,55) 1 135 kW; 12,5 t + rosca +10 %: 1 098 kW | cierre_v10 [2] |
| C0-10 | Potencia **instalada** | **2 × 551 kW = 1 102 kW** [rating NV] (+8,9 % sobre la req. de diseño; +2,2 % sobre 1 078 de v9) | cubre todo salvo (14,3 t + η_o 0,55: 1 135, −2,9 %) y (14,33 t + rosca +10 %: 1 174, −6 %); se acepta, C2 decide | A3-85 |
| C0-11 | V al 90 % de 1 102 kW | **24,4 kn calma / 22,3 kn con +15 % servicio** (η_o 0,58) | η_o 0,55: 23,6 / 21,5 kn ≥ 21 ✓ (Ord. 4.11 ✓ incluso con el peor η_o) | cierre_v10 [4] |
| C0-12 | Consumo a 21 kn | **diseño 10,97 L/MN = 230 L/h** (P_B 911 kW = 83 % de 1 102; sfoc 0,215) / esperado 8,51 L/MN = 179 L/h (η_o 0,62, 205 g/kWh) | casco 10,9–14,3: 10,37–11,67 L/MN; sfoc ±0,01: ±4,7 % | cierre_v10 [3] |
| C0-13 | Combustible útil / autonomía a 21 kn | **4 315 L (sin cambio) / 393 MN (328 MN con reserva 20 %); reserva real 31,1 %** (necesario 3 951 L) | casco 10,9–14,3: reserva 39–23 %, aut. 416–370 MN; 12,5 t + rosca +10 %: 20,8 % (límite); 14,33 + rosca +10 %: 13,0 % (**incumple 20 %**: caso extremo, ver puntos abiertos) | cierre_v10 |
| C0-14 | Habilitación nueva / eléctrico / parabrisas 12+12 | sin cambio: 0,581 t + 0,100 t + 0,30 t | – | v9 |
| C0-15 | Hélice/eje, tanques de agua, hueco sobre tanque, rails | sin cambio (C0-15…19 de v9) salvo motor/forro, ver A4-70 | – | v9 |
**¿Cambia el tanque con 551 kW?** No: el consumo lo fija la potencia demandada (R, Δ), no la nominal; 83 % de carga ⇒ sin penalización de sfoc por carga parcial (< 60 %). 4 315 L se mantiene; la reserva sube de 23,1 a 31,1 % solo por el menor Δ.
**Puntos NO cerrados (v10)**: (1) casco 12,5 t [EST P y omisiones; NV hasta ISO 12215-5/12216 en C3]; (2) rating 551 kW de un motor concreto, peso reductor 0,25–0,45 t, planos (A2); (3) η_o 0,55–0,65 sin fuente (C2: diagrama B-series); (4) masas [EST] habilitación/vidrio; (5) descenso 0,30 m, 15° Gerr, 0,25 %/°; (6) cofferdam 0,35 m/hueco 0,50 m sin norma; (7) LCG−LCB en salida −1,02 % Lw (marginal, el criterio vigente es el asiento ≤ 0,5°, A4-57).
**Pedidos al Agente 2**: planos DI13/D16MH + reductor angular (L, A, H, cárter, rating 551 kW); ISO 12215-5 (presiones y σ del 5083-H116 soldado); sin otros nuevos.

## A4-70 | Choque caja motor-reductor con el forro (0,03–0,10 m): propuesta de corrección a A3 — estado: **propuesta (pendiente de A3; NO aplicada en sus archivos)**
Medición (`motor_forro_v10.py`): con la caja de A3 (|y| ext 1,65; base z 0,62; x 6,5–9,0) la semimanga mínima del casco a z 0,62 es 1,552 m ⇒ interferencia **0,098 m** (el extremo alto del rango de A3). La semimanga crece ≈ 3 m por m de z (fondo en V), por eso **subir es mucho más eficaz que trasladar**: base z 0,67 m ⇒ huelgo 0,05; z 0,70 ⇒ 0,14 m.
Opciones: (A) **subir la caja 0,08 m (z 0,62 → 0,70)**: huelgo con forro 0,14 m (≥ 0,05 de soldadura/aislación [EST]); costo: luz a cubierta 0,385 → 0,305 m, KG +0,007 m (2,96 t × 0,08 / 34,5 t), GMt −0,007 m (irrelevante), eje: mantener ε 7,85° y subir el descenso del reductor angular 0,30 → 0,38 m [EST, NV con el reductor] (o aumentar ε ≈ 0,08/L_eje; revisar huelgo de hélice con A4). (B) trasladar hacia crujía 0,148 m por banda: **descartada**, deja el pasillo central en 0,40 m < 0,70 m (A3-60). (C) angostar la caja a |y| ≤ 1,45 por cárter: huelgo 0,10 m, pero [NV] hasta plano del fabricante: queda como alternativa de verificación, no como solución.
**Propuesta concreta a A3**: adoptar (A), caja z 0,70–2,15, |y| 0,55–1,65, y verificar que el mantenimiento del A4-60 (parche de cubierta 2,2 × 1,3 m, extracción vertical) no pierde la luz mínima de 0,30 m sobre cabezales; si la perdiera, usar (A) con 0,05 m (huelgo 0,05) + (C) al recibir los planos. Pedido a A2: plano del cárter/colector. **A3 decide y actualiza `arreglo_general.json`**; yo recalculo KG/hueco de eje cuando lo ratifique (efecto ≤ 0,01 m).

## A4-71 | Debate con Agente 3 (cierre v10)
Pedidos a A3: (1) ratificar A4-69 (tabla v10) y A4-70 (opción A); (2) regenerar `condiciones_carga`/`valores_finales_C0.md` con la tabla v10 (Δ 34,49 t, T 0,969 m, LCG 8,211, KG 1,864, GMt 2,79) y avisar al A5 de que v9 está superada; (3) diferencia de T (0,975 A3 vs 0,969 A4): aclarar definición (A3-84), sin efecto en otras cifras; (4) A3 verifica que su arreglo no cambia con Δ −2,1 t (T −27 mm: hueco de fondo/huelgo de hélice mejoran). Estado: propuesta hasta respuesta de A3.


---
# A4-72…A4-75 – CIERRE v11 (FINAL C0) tras A3-96…99 (circulación) (Agente 4, 2026-12-05)
Reproducir: `cd calculos/agente4/cierre_v11 && python3 -I cierre_v11.py` (salida `salida/cierre_v11.txt`, `condiciones_carga_v11.csv`, `sensibilidades_v11.csv`). Usa `arreglo_general.json` v11 (tanques) + los 15 ajustes de masa/centro de `c06_efecto_masas.py` aplicados como pares (+nuevo, −viejo) sobre la rosca v10, y los líquidos de mi módulo `tanques/layout_A4.py` (TAN/TAG intercambiados). Sin commit ni push.

## A4-72 | Revisión de A3-96…98 y cierre v11 — estado: **A4 ratifica A3-96…98 con condiciones (A4-73); cierre v11 propuesta hasta respuesta de A3**
**Recalculado**: Δ +0,089 t con margen 15 % SUMA (A3 +0,077 t sin margen: las 15 filas suman +0,077 t ✓; A3 las "absorbe" en el margen, yo las cuento en la SUMA porque son partidas antes no listadas; elegí lo conservador); LCG +0,009 m (A3 +0,010 ✓); KG +0,0033 m (A3 +0,0035 ✓). Δ 34,49 → **34,58 t**; T 0,969 → 0,970 m; asiento 7,4 → 7,0 cm (+0,21°, ≤ 0,5° ✓); LCG−LCB −0,95 → **−0,89 % Lw** (mejora); GMt 2,78 m (sin cambio); MCR req. 1 012 → 1 015 kW (+0,3 %): **2 × 551 kW se mantiene, tanque 4 315 L se mantiene** (reserva 30,7 %). Las masas [EST] de A3 (ESC_CAD 20 kg, techo 20 kg, asideros 20 kg, peldaños 12 kg, herraje 10 kg, heladera 45 L) son plausibles y de efecto < 0,3 %: se aceptan; pasan a NV en C3.
**Hallazgo 1 (corrijo mi tabla v10)**: la KG v10 publicada (1,864) NO incluía la caja motor subida 0,08 m (opción A de A4-70, ya adoptada por A3 en el JSON: motores z 1,219 → 1,299). Recalculada v10 con ese JSON: **KG 1,871** (Δ, LCG, T no cambian). Ya está incluida en los valores v11; GMt v10 corregido 2,78 (no 2,79). Control en `cierre_v11.py` [0].
**Hallazgo 2 (error mío en el módulo de tanques)**: `layout_A4.construir_A3` ubicaba el TAG en `max(x0, x0_TAN+0,9)`; con el intercambio A3-96 quedaba en x 12,1–12,9 (fuera de la zona y a proa del mamparo en 12,2) y daba LCG de TAG 12,49 m. Corregido (ahora x 10,3–11,1; sin efecto sobre v10, donde coincidía). Con ello TAN x 11,2–12,0 (V 126 L geom./118 útiles ≥ 120 L netos pedidos: ver nota), TAG x 10,3–11,1 (105/98,5 L), TAD x 11,2–12,0 (210/197 L).
**Tanques (A3-98 pide confirmar TAN 1,0 m y TAG 0,9 m)**: confirmo las zonas; mis tanques tienen 0,8 m de largo (cabe en 1,0 y 0,9 m; holgura 0,2/0,1 m para boca de hombre y venteo). Sin solapes (AABB entre los 8 tanques + BAT, TAB, CO2, pañoles E4): ninguno. Topes z: TAD 0,841, TAN 0,724, TAG 0,676 < base de cucheta 1,00 (huecos 0,16/0,28/0,32 m; no hay hueco ≥ 0,50 m sobre ellos y no se exige: son agua/sanitarios, inspección por boca en cara de pasillo, A4-62). Combustible: sin cambio (x 2,5–5,15, tapa z 1,857, hueco ≥ 0,50 m a viga de cubierta de A3-77).
**Nota TAN**: V neto con 0,8 m de largo es 118 L útiles < 120 L pedidos; se resuelve alargando TAN a 0,85 m (z2 0,77 m) — A4 lo hará en el cierre de tanques C1 (efecto en LCG < 0,03 m·0,12 t); queda como condición menor.

### Valores canónicos C0 **v11 (FINAL)** (ÚNICA tabla vigente; **v10 SUPERADA**, y con ella v1–v9; en conflicto prima esta)
| ID | Variable | Valor v11 (diseño) | Banda de incertidumbre y efecto | Origen |
|---|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada 10 % | **34,58 / 34,15 / 30,91 t** | casco 10,9–14,3 t: 32,74–36,65 t (−5,3 / +6,0 %); casco 12,5 + rosca +10 %: 37,33 t; casco 14,33 + rosca +10 %: 39,65 t (extremo) | cierre_v11 [1] |
| C0-02 | Rosca (margen 15 %) / porte bruto | **28,78 t** / 5,80 t | 26,94–30,85 t según casco | cierre_v11 |
| C0-03 | T de diseño (Lw/2, con asiento); Tpp / Tpr | **0,970 m**; 1,005 / 0,935 m | 0,945–0,999 m; 1,007 m con rosca +10 % | cierre_v11 |
| C0-04 | Asiento plena / salida / llegada | **+7,0 cm (+0,21°) / +7,5 cm (+0,22°) por popa; −8,8 cm (−0,26°) llegada** | ≤ 0,5° ✓; casco bajo +9,2 cm; alto +4,6 cm | cierre_v11 [5] |
| C0-05 | LCG (plena) / LCG−LCB | **8,220 m = 0,422 Lw / −0,174 m = −0,89 % Lw** (salida −0,96 %; llegada +1,35 %) | 8,180–8,261 m | cierre_v11 |
| C0-06 | KG plena / salida / llegada | **1,874 / 1,890 / 1,929 m** (incluye motores z +0,08) | 1,847–1,901 m (alto = casco liviano) | cierre_v11 |
| C0-07 | GMt sólido sin asiento (plena/salida/llegada); con asiento | **2,78 / 2,75 / 2,66 m**; 2,90 / 2,89 / 2,50 m (KMt 4,653) | banda 2,70–2,84 m; para C1 el menor: **2,50 m** (llegada con asiento) | cierre_v11 |
| C0-08 | R a 21 kn / P_E | **40,5 kN / ≈ 437 kW** (Savitsky acotado) | casco 10,9–14,3: 38,3–43,1 kN; M-S/NTUA cota +20–30 % | cierre_v11 |
| C0-09 | MCR **requerida** (η_o 0,58; margen 15 %) | **1 015 kW** | η_o 0,55–0,65: 1 070–906; casco 960–1 079; 12,5 t + rosca +10 %: 1 101; peor razonable (14,3 t, η_o 0,55) 1 138 kW | cierre_v11 [2] |
| C0-10 | Potencia **instalada** | **2 × 551 kW = 1 102 kW** [rating NV] (+8,6 % s/ req.) | cubre todo salvo 14,3 t + η_o 0,55 (−3,2 %) y 14,33 t + rosca +10 % (1 177: −6,4 %); C2 decide | A3-85 |
| C0-11 | V al 90 % de 1 102 kW | **24,4 kn calma / 22,2 kn con +15 % servicio** | η_o 0,55: 23,5 / 21,4 kn ≥ 21 ✓ (Ord. 4.11) | cierre_v11 [4] |
| C0-12 | Consumo a 21 kn | **diseño 11,00 L/MN = 231 L/h** (P_B 914 kW = 83 %) / esperado 8,53 L/MN = 179 L/h | casco 10,9–14,3: 10,40–11,70 L/MN | cierre_v11 [3] |
| C0-13 | Combustible útil / autonomía a 21 kn | **4 315 L (sin cambio) / 392 MN (327 MN con reserva 20 %); reserva real 30,7 %** (necesario 3 961 L) | casco 10,9–14,3: reserva 38–23 %, aut. 415–369 MN; 12,5 t + rosca +10 %: 20,5 % (límite); 14,33 t + rosca +10 %: 12,8 % (incumple 20 %: caso extremo) | cierre_v11 |
| C0-14 | Habilitación / eléctrico / parabrisas 12+12 | sin cambio (0,581 + 0,100 + 0,30 t) más 15 ajustes v11 (+0,077 t) | – | v10 + A3-98 |
| C0-15 | Tanques TAD/TAN/TAG, hélice/eje, combustible, rails | TAD x 11,2–12,0 (z 0,841); TAN x 11,2–12,0 (z 0,724); TAG x 10,3–11,1 (z 0,676); combustible sin cambio; motor/forro: caja z 0,70 (A4-70 opción A) | – | cierre_v11 [6] |
**Puntos NO cerrados** (igual que v10, más): (7) TAB–ACEITE_SUCIO separados solo 0,01 m (ver A4-73); (8) masas [EST] de A3-98 (≤ 0,3 % de Δ) sin verificar hasta C3; (9) TAN a 0,85 m de largo para 120 L útiles.

## A4-73 | Condiciones a A3 (derivadas de la revisión) — estado: **propuesta**
(a) **TAB corrido a x 2,64–3,54 deja 0,01 m a ACEITE_SUCIO (x 3,55–4,15; y 0,4–1,2 vs TAB y 0,65–1,25; ambos z ≥ 0,9)**: no hay solape pero sí interferencia práctica (calor, cables, acceso). Pido: TAB x 2,60–3,45 (−0,09 m de fondo, 0,81 m) o correr ACEITE_SUCIO/LIMPIO hasta que haya ≥ 0,05 m a BAT (hoy 0,05 m): decide A3 y revisa el corredor de 0,62 m. Efecto en masas nulo. (b) El script A3 `c06_efecto_masas.py` usa base Δ 32,78 t / LCG 8,19 (v8): los incrementos son válidos pero actualizá la base a 34,49 / 8,211 / 1,871 (v10 con caja motor +0,08). (c) El cierre A3 `cierre_v10_A3.txt` da LCG 8,231 vs 8,211 (A4): diferencia +0,02 m aceptada (≈ 0,1 % Lw), sin efecto en el criterio.

## A4-74 | Autocrítica y cambios de código propios
`tanques/layout_A4.py` línea 108 (TAG): corregido (ver Hallazgo 2); no altera v5–v10 (en esos el JSON tenía TAG a proa de TAN). La tabla v10 (A4-69) tenía KG 1,864: superada.

## A4-75 | Debate con Agente 3 (cierre v11)
Pedidos: (1) ratificar la tabla v11 (A4-72) y las condiciones A4-73; (2) regenerar `valores_finales_C0.md`/`condiciones_carga` con v11 y avisar a A5/A7 que v10 está superada (Δ 34,58; T 0,970; LCG 8,220; KG 1,874; GMt 2,78; asiento 7,0 cm); (3) confirmar que TAD/TAN/TAG de 0,8 m de largo caben en tus zonas (sí: 1,0/1,0/0,9 m). Estado de A4-72: propuesta ratificada por mí; "acordada con Agente 3" cuando A3 responda sobre A4-73.
**Pedidos al Agente 2**: ninguno nuevo (siguen planos DI13/D16MH + reductor, ISO 12215-5).


## A4-76 | Revisión de A3-104…108 (camas, cocina y toilette bajo cubierta) y cierre v12 (FINAL C0) — estado: **acordada con A4 (A4 ratifica A3-104…108 con las condiciones de A4-77); pendiente que A3 confirme el cierre**
Código: `calculos/agente4/cierre_v12/cierre_v12.py` (+ `tanques/layout_A4.py` ajustado: banda y x de TAD/TAN/TAG salen de la zona de A3; TAG a estribor). Salidas en `cierre_v12/salida/`, documentos `cierre_v12/cierre_v12_FINAL_C0.md` y `valores_canonicos_C0_v12.md`.
**Recálculo**: (1) Control: con el JSON v11 (`entregables/C0/modelo/arreglo/`) el script reproduce v11 exacto (Δ 34,578; LCG 8,220; KG 1,874; T 0,970; asiento 7,0 cm). (2) v12 (casco 12,5 t): Δ 34,673 t (+0,095 = +0,28 %), LCG 8,257 (+0,037), KG 1,860 (−0,0138), T 0,973, asiento 5,5 cm por popa, LCG−LCB −0,69 % Lw: **coincide con A3-108**. GMt 2,80 (+0,018 vs +0,014 de A3: KMt con T). (3) Masas [EST] de cocina 90 kg (mesada, pileta inox, anafe 2×1,2 kW, heladera 45 L, muebles), toilette 45 kg + tabiques 35 kg (8 m² × 4 kg/m²) y ductos: razonables; el neto sin margen es +0,078 t (0,218 nuevos − 0,140 viejos), con margen 15 % (SUMA) +0,090 t; los 0,005 t restantes hasta +0,095 t son el margen sobre el ELEC/ajustes v11 reponderado (diferencia de redondeo del modo SUMA, no investigada más). Doble conteo: no (cocina/toilette fuera de F11, `alojamiento_cocina_toilette` excluido). (4) Tanques: sin solapes; TAD x 10,3–11,1 (z2 0,823; huelgo 0,10 m a TAG), TAG x 11,2–12,0 (z2 0,694; 98,5 L útiles), TAN sin cambio (118 L); topes < 1,00 m (cucheta); separaciones < 0,05 m: solo ACEITE–BAT/CO2 (la condición A4-73(a) TAB–ACEITE_SUCIO queda cumplida). (5) Potencia/autonomía: MCR req. 1 018 kW (+3 kW), 1 102 kW instalados bastan; 391 MN, reserva 30,3 %.
**Escora (balance transversal, `[7]`)**: TCG total incluye sólidos asimétricos (cocina y/o toilette ±), tanques y superficie libre: v11 +0,011°; v12 plena carga **+0,135° a estribor** (TCG +0,0066 m; A3: 0,0074 m / 0,15°). 54 combinaciones TAD/TAN/TAG (0/50/100 %) × combustible 100/10 %: peor **+0,26°** (TAD y TAG llenos, TAN 50 %, combustible 10 %), GMt corr. ≥ 2,67 m. Momento máximo 0,38 t m = 0,32 t a 1,2 m de la crujía. Criterio [EST A4] ≤ 1°: cumple con amplio margen, **no hace falta simetrizar** (se descarta intercambiar TAD/TAG o lastrar el pañol de babor). Con combustible desbalanceado (ES 100 %/BR 10 %) +2,7° ya en v11: el cambio no lo empeora; se corrige con consumo alternado/trasvase.
**Condiciones/observaciones (A4-77)**: (a) consumo alternado de combustible obligatorio (ya en A4-60); (b) llegada: LCG−LCB sube de +1,35 a +1,56 % Lw (asiento −0,30° ≤ 0,5°): A7 la vigila; (c) masas [EST] hasta C3; (d) A3 mantiene BOCA_TAD (franja 0,35 m) y la altura de toilette 1,92–1,99 m como puntos abiertos de la alumna (no son de A4); (e) el cierre propio de A3 (LCG 8,268) difiere +0,011 m del mío (A4 prima).

## A4-77 | Valores canónicos C0 v12 (FINAL; supera v11) — estado: **propuesta hasta confirmación de A3**
| ID | Variable | Valor v12 (diseño) | Banda / efecto | Origen |
|---|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada 10 % | **34,67 / 34,25 / 31,00 t** | casco 10,9–14,3 t: 32,83–36,74 t; 12,5 t + rosca +10 %: 37,43 t; 14,33 t + rosca +10 %: 39,75 t (extremo) | cierre_v12 [1][5] |
| C0-02 | Rosca (margen 15 %) / porte bruto | **28,88 t** / 5,80 t | 27,04–30,95 t según casco | cierre_v12 |
| C0-03 | T de diseño (con asiento); Tpp / Tpr | **0,973 m**; 1,001 / 0,945 m | 0,947–1,001 m; 1,010 m con rosca +10 % | cierre_v12 |
| C0-04 | Asiento plena / salida / llegada | **+5,5 cm (+0,16°) / +6,1 cm (+0,18°) por popa; −10,3 cm (−0,30°) llegada** | ≤ 0,5° ✓ | cierre_v12 [5] |
| C0-05 | LCG (plena) / LCG−LCB | **8,257 m = 0,4235 Lw / −0,134 m = −0,69 % Lw** (salida −0,77 %; llegada +1,56 % Lw, antes +1,35 %) | 8,219–8,296 m | cierre_v12 |
| C0-06 | KG plena / salida / llegada | **1,860 / 1,876 / 1,917 m** | 1,835–1,886 m | cierre_v12 |
| C0-07 | GMt sólido sin asiento (plena/salida/llegada); con asiento | **2,80 / 2,77 / 2,67 m**; 2,90 / 2,88 / 2,50 m (KMt 4,657) | banda 2,72–2,86 m; para C1 el menor: **2,50 m** (llegada con asiento) | cierre_v12 |
| C0-08 | R a 21 kn / P_E | **40,7 kN / ≈ 440 kW** (Savitsky acotado) | casco 10,9–14,3: 38,4–43,2 kN | cierre_v12 |
| C0-09 | MCR **requerida** (η_o 0,58; margen 15 %) | **1 018 kW** | η_o 0,55–0,65: 1 073–908; casco 962–1 082; 12,5 t + rosca +10 %: 1 104; peor razonable (14,3 t, η_o 0,55) 1 142 kW | cierre_v12 |
| C0-10 | Potencia **instalada** | **2 × 551 kW = 1 102 kW** (sin cambio; +8,2 % s/ req.) | cubre todo salvo 12,5 t + rosca +10 % (−0,2 %, despreciable), 14,3 t + η_o 0,55 (−3,5 %) y 14,33 t + rosca +10 % (1 180: −6,6 %); C2 decide | A3-85 |
| C0-11 | V al 90 % de 1 102 kW | **24,3 kn calma / 22,2 kn con +15 % servicio** | η_o 0,55: 23,5 / 21,4 kn ≥ 21 ✓ | cierre_v12 [4] |
| C0-12 | Consumo a 21 kn | **diseño 11,03 L/MN = 232 L/h** / esperado 8,56 L/MN = 180 L/h | casco 10,9–14,3: 10,43–11,73 L/MN | cierre_v12 |
| C0-13 | Combustible útil / autonomía a 21 kn | **4 315 L (sin cambio) / 391 MN (326 MN con reserva 20 %); reserva real 30,3 %** (necesario 3 973 L) | 12,5 t + rosca +10 %: 20,1 % (límite); 14,33 t + rosca +10 %: 12,5 % (incumple 20 %) | cierre_v12 |
| C0-14 | Habilitación / eléctrico / parabrisas 12+12 | sin cambio + cocina/toilette bajo cubierta y 5 ítems nuevos (+0,078 t sin margen; +0,090 t con 15 %) | – | A3-104/108 |
| C0-15 | Tanques TAD/TAN/TAG | **TAD x 10,3–11,1, y +0,9…+1,8 (z 0,823; 197 L útiles); TAN x 11,2–12,0, y −1,8…−0,9 (z 0,724; 118 L); TAG x 11,2–12,0, y +0,9…+1,8 (z 0,694; 98,5 L)**; huelgo TAD–TAG 0,10 m; sin solapes; topes < base de cucheta 1,00 (huelgo 0,18/0,28/0,31 m); combustible sin cambio | – | cierre_v12 [6] |
| C0-16 | Escora estática por tanques/sólidos | **+0,135° (estribor) plena carga; peor combinación +0,26°** (criterio A4 ≤ 1°); TCG +0,0066 m | desbalance de combustible 100/10 %: +2,7° (igual que v11; consumo alternado obligatorio) | cierre_v12 [7] |
**Puntos NO cerrados:** (7) masas [EST] de A3-98/104 (≈ 0,3 % de Δ) sin verificar hasta C3; (8) llegada LCG−LCB +1,56 % Lw (> 1 %; asiento −0,30° ≤ 0,5° ✓) a vigilar por A7; (9) TAD de 0,8 m de largo útil 197 L vs 200 L (−1,5 %, heredado); (10) criterio de escora ≤ 1° es [EST A4] (no está en Ord. 4-17).

## A4-78 | Debate con Agente 3 (cierre v12)
Pedidos: (1) confirmar la tabla v12 y que A3 regenere `valores_finales_C0.md`/`condiciones_carga` con estos valores (Δ 34,67; T 0,973; LCG 8,257; KG 1,860; GMt 2,80; asiento 5,5 cm; escora 0,135°) y avise a A5/A7 que v11 está superada; (2) aceptar que `layout_A4.py` ya toma banda/x de la zona (no editar su `c04_cierre_trim.cargar`, o dejarlo: da lo mismo); (3) objeciones/ronda 2: si A3 discrepa en las masas [EST] las revisamos en C3. **Pedidos al Agente 2**: criterio de escora estática admisible para embarcaciones de servicio (ISO 12217/HSC) y MARPOL IV/ISO 8099 (ya pedidos por A3).

# A4-79…A4-84 – Auditoría Grubišić (F28) (Agente 4, 2026-12-05)
Código/salida: `calculos/agente4/grubisic_a79/grubisic_a79.py` y `salida.txt` (reproducir: `python3 -I grubisic_a79.py`). Pregunta de la alumna: **el casillaje NO se calculó con Grubišić** (ni el casco): v12 usa escantillonado propio (A4-64, casco 12,5 t) y `pesos.py` (casillaje 25 kg/m² × área × 1,35 + 0,25 = 2,935 t, [EST] sin fuente). Regla R² ≥ 0,8 (CLAUDE.md) aplicada: se usan ec. 39–41, 46, 47, 50, 52, 53, 62; NO 51, 54, 55.

## A4-79 | W100 (casco) por Grubišić (ec. 30–41) con NUESTRO arreglo — estado: **propuesta (contraste, no adoptado)**
Entradas: LOA 21,0; LWL = LP 19,5; BM 6,0; DX 2,45; TX 0,98; Δ 34,67 t (v12; ∇ 33,8 m³); N_WTB 5 (BH1–BH5; con 6 incluye espejo); N_LR 3 (G3, 150 MN; supuesto A4: rango 2–4); f_SRV PATROL 1,089 (**no hay PILOT**; rango MIL 1,007–WORK 1,384); f_MAT AL 7,86·10⁻³.
S1 73,5; S2 76,9; S3 100,0; S4 44,1 (52,9 con 6) → S_R 227,3 m²; f_DIS 0,923 (rango DB1 0,906–1,274 ✓); C_T/D 0,915 (0,828–1,042 ✓); **E_S = 192 m²** (DB1 hasta ~1 700 ✓). Nota: S1 (73,5) < fondo real de A3 (86,5 m²): el método usa su propia superficie, no la geométrica (S2, S3 sí coinciden con A3: 76,9/100 vs 71,8/107,8).
**W_S central = 8,46 t** (N 3, PATROL, N_WTB 5); banda paramétrica (N 2–4, MIL…WORK, N_WTB 5–6) **7,3–11,9 t**; ±10,3 % (IMAM): 7,6–9,3 t. Con Δ iterado (W100 baja ⇒ Δ baja ⇒ S1, f_DIS bajan) converge a **7,3 t / Δ 25,6 t** (inconsistente con el resto del cierre: se muestra solo como sensibilidad, el Δ real lo fija la rosca completa).
**Validación de la escala ×10⁻³: coherente pero NV formal.** (a) El paper NO trae ejemplo de buque con W_S (solo K0 = 0,0112: 0,0112·1500^1,3318 = 190 t ✓ Fig. 7). (b) Prueba de consistencia propia: f_MAT medio ponderado de DB1 (7 MS, 12 HTS, 7 FRP, 8 AL) = 11,64 ⇒ 11,64·10⁻³·f_SAR(N=3)·1,05 = 0,0111 vs K0 0,0112 (−0,9 %): solo con 10⁻³ cierra. (c) Reproduje el ejemplo ilustrativo de A2 (S_R 177,2; E_S 174,2; E_S^1,33 = 956; W100 7,44 t) ✓ (valida la aritmética, no la escala). Conclusión: escala 10⁻³ casi segura, pero **NV hasta ver IMAM 2009**; K_S = 1 sin prototipo.
**Contraste**: 8,46 t (banda 7,3–11,9) vs mi escantillonado **12,5 t (banda 10,9–14,3)**: −32 % del valor de diseño, −22 % del central de A4-64. Se solapan solo en 10,9–11,9 t. Pero ojo: **W100 de Grubišić incluye la superestructura** ("proporciones medias", §7.2) ⇒ comparable con casco + casillaje (12,5 + 1,1 = 13,6 t; central A4-64 + casillaje = 12,0 t): Grubišić resulta 30–38 % más liviano. Causas posibles (no verificadas): (i) DB1 solo 8 buques de aluminio y f_MAT "tentativo"; (ii) pesos de DB1 parcialmente sintetizados (ec. 5–7); (iii) nuestro casco (B 6,0, D 2,45, 5 mamparos, tanques estructurales, camas, pisos) más pesado que el promedio de la base; (iv) mi escantillonado alto en espesores [EST] (σ adm 100 MPa). Karayannis (solo rango Al 0,0082–0,0169; E_m = 160,5): 8,2–16,9 t: el 12,5 t cae adentro. **No hay base para cambiar 12,5 t**; Grubišić es una cota inferior independiente y avisa que 12,5 t puede ser conservador.

## A4-80 | Casillaje con base física (superficie × espesor × ρ + refuerzos + puertas) — estado: **propuesta**
Geometría (A3: cabina x 7,5–13,0; y ±1,6; piso z 2,95 → techo 5,05; chaflán de proa; frente = parabrisas): perímetro 16,56 m × altura 2,0 = **paredes 33,1 m²** + **techo 17,1 m²**. Aluminio 5083, ρ 2 700 kg/m³ (4 mm = 10,8 kg/m²). Espesores mínimos: **ISO 12215-5/-8 NO está en fuentes/ (pedido a A2): 3–5 mm son [EST/NV]** (práctica de superestructura soldada de Al en 15–25 m).
| Caso | t pared/techo | Aberturas (ventanas) | Chapa | Refuerzos | Puertas + otros* | Total |
|---|---|---|---|---|---|---|
| bajo | 3 mm | 35 % | 313 kg | +30 % | 0,08 + 0,10 t | **0,59 t** |
| central | 4 mm | 30 % | 435 kg | +40 % | 0,12 + 0,18 t | **0,91 t** |
| alto | 5 mm | 20 % | 588 kg | +50 % | 0,16 + 0,30 t | **1,34 t** |
*otros = trunks de las 2 escaleras, consola/timonera, base de mástil/radar. Vidrios: parabrisas 12+12 (0,30 t) ya contado; **vidrios laterales (~6–8 m² × 8 mm ≈ 0,12–0,16 t): NV en qué grupo están** (los sumo a la propuesta).
**Propuesta: casillaje 1,1 t (banda 0,7–1,5 t) en vez de 2,935 t.** El vigente equivale a ~40 kg/m² sobre 50 m² de chapa (chapa de 4 mm = 10,8 kg/m²; ×1,4 refuerzos ≈ 15 kg/m²): sobreestimado ~2,5×, porque `pesos.py` toma 25 kg/m² como chapa+refuerzos ×1,35 sobre una "superficie envolvente" que cuenta piso y mamparos ya contados en el casco. No hay fuente del 25 kg/m². Comparación: Grubišić no lo separa (W100); su W_S ya lo incluye (A4-79).

## A4-81 | Resto de los grupos: ¿tienen sustento? — estado: **propuesta (clasificación)**
| Grupo (vigente) | Sustento | Contraste Grubišić (R² ≥ 0,8; L = 20,25) |
|---|---|---|
| Motores 2 × 1 295 kg (≈ 2,59 t; en pesos.py 1,95 kg/kW) | **Ficha de fabricante (F04 Scania DI13)** ✓ (el kg/kW de pesos.py es solo equivalente) | – |
| Reductor 0,45 kg/kW [EST]; ejes 35 kg/m [EST]; hélices NiBrAl 0,14 t c/u [EST]; timón 0,12 t [EST]; escape/aislación 0,35 [EST] | **Sin fuente**: reductor sin ficha (NV); (43) W_FPP = 1,1·D³·A_E/A_0 sin R² (solo cota) | W200 (46) R² 0,933: **9,65 t** vs vigente (motores+reductores+líneas+tuberías) 4,32 t: **2,2×**; discrepancia grande a revisar (ver abajo) |
| Eléctrico 0,71 t [EST] (baterías 4 × 65 kg por Ord. 4.9.1 ✓ norma; cables [EST]) | parcial | W300 (47) R² 0,919: 1,97 t vs 0,81 (con ELEC_HOTEL) |
| Navegación/comunicaciones 0,15 t [EST] | sin ficha (A2 puede pedir equipos) | W400 (50) R² 0,884: 0,47 t |
| Sistemas/gobierno/contra incendio/HVAC (0,46+0,5+0,35) [EST] | sin fuente | W500 (52) R² 0,918: 4,04 t vs ≈ 1,3 t |
| Habilitación 1,851 + cubierta/fondeo 0,65 [EST]; butacas 25 kg | butacas: ficha? (NV); resto [EST] | W600 (53) R² 0,841: 5,92 t vs ≈ 2,5 t |
| Margen 15 % | criterio de diseño (Tabla 13 de F28 propone 5–12 % por grupo, electrónica 50 %) | – |
Suma de grupos Grubišić (casco 8,46 + W200…W600 + W_U 1,25) = **31,8 t** (30,6 t iterado) vs vigente 25,1 t sin margen / 28,9 t con margen: **el total concuerda (dentro de ~10 %) pero la distribución es opuesta**: Grubišić casco liviano (−4 t) y resto pesado (+10 t). Lectura A4: las ecuaciones de grupo son de otra población (buques 10–60 m, motores más pesados, outfit de MY/MIL) y los coeficientes [EST] del resto de los grupos podrían estar bajos; **recomiendo que el margen de 15 % sobre la suma se mantenga justamente porque los grupos no-casco tienen poco sustento**. W700 (54, 55) excluidos por R² < 0,8. Ninguna ecuación de grupo se adopta (sin validación, n pequeño, R² de la misma muestra).

## A4-82 | ¿La banda de rosca total es consistente con σ = 13,22 % (n = 143)? — estado: **propuesta**
**Aclaración pedida por A2**: el **±10,3 % (Al) y ±6,6 % (PRFV) NO provienen de este paper (EB06)**: vienen del resumen de Grubišić y Begović, IMAM 2009 (F05, `metodos_ampliacion.md`, "V sólo el resumen"). EB06 da solo σ = 13,22 % global (media 0,285 %, error estándar 1,105 %, IC95 2,185; DB2 de 143 buques, 75 Al, 19 PILOT), sin desglose por material. En A4-64 y A4-77 donde se cita ±10,3 % hay que leer "IMAM 2009 (F05)"; el 10 % de la Tabla 13 de EB06 es margen tentativo de estructura de Al, no σ medido.
Cuentas: rosca sin margen 25,11 t; σ 13,22 % = **3,32 t** (±3,82 t sobre 28,88 t: 1σ 25,1–32,7 t; 2σ 21,2–36,5 t); el margen de 15 % (3,77 t) = **1,13 σ** (1,46 σ con 10,3 %). La banda actual del cierre (casco 10,9–14,3: rosca 27,04–30,95 t = −6,4/+7,2 %; rosca +10 %: +2,5 t) es **más angosta que 1σ (±13 %)** porque solo varía el casco y un +10 % global: **no es una banda de incertidumbre de rosca total**; con ±13,22 % la rosca iría de 25,1 a 32,7 t (Δ 31,0–38,8 t aprox.). Sí es consistente que el margen (1,1σ) cubra "una desviación estándar" que recomienda §6.1. Salvedad: σ describe el error del método de Grubišić contra la base, no de nuestra suma bottom-up con [EST]; se usa por analogía. Propuesta: informar la rosca como 28,9 t (margen 15 %) con **banda ±13 % (25,1–32,7 t)** para C0/C1 y verificar potencia/autonomía en el extremo +13 % (ver C0-13: 12,5 % de reserva con 14,33 t + rosca +10 % ya incumple 20 %).

## A4-83 | Propuesta de casco y casillaje y efecto en el cierre v12 — estado: **propuesta; NO adoptada en valores canónicos hasta que A3 revise**
- **Casco: mantener 12,5 t (banda 10,9–14,3 t); Grubišić 8,5 t (7,3–11,9) queda como contraste inferior NV** (escala, sin PILOT, 8 buques Al). **Casillaje: 1,1 t (0,7–1,5 t) en lugar de 2,935 t** (−1,8 t).
Efecto (cierre v12, `salida.txt` §3, modo SUMA con margen 15 %):
| Caso | Δ t | T m | LCG m | KG m | GMt m | asiento cm (LCG−LCB % Lw) | MCR req. kW | L/MN | Autonomía MN (reserva) |
|---|---|---|---|---|---|---|---|---|---|
| v12 (casco 12,5 + casillaje 2,935) | 34,67 | 0,973 | 8,257 | 1,860 | 2,80 | 5,5 (−0,69) | 1 018 | 11,03 | 391 (30,3 %) |
| **Propuesta: 12,5 + 1,1** | **32,56** | 0,941 | 8,141 | 1,744 | 2,85 | **10,7 (−1,45)** | **954** | 10,35 | 417 (39,0 %) |
| casillaje 0,7 / 1,5 | 32,10 / 33,02 | 0,934 / 0,948 | 8,113 / 8,167 | 1,716 / 1,770 | 2,86 / 2,84 | 11,9 / 9,6 | 941 / 968 | 10,20 / 10,49 | 423 / 411 |
| Contraste: Grubišić W100 total 8,46 (+ timonera 0,25) | 26,93 | 0,857 | 7,932 | 1,733 | 2,60 | 19,4 (−2,94) | 795 | 8,62 | 500 |
Lectura: el casillaje propuesto da **Δ −2,1 t (−6,1 %), KG −0,12 m, MCR −64 kW, combustible −6 %**; **el LCG se corre 0,12 m a popa (casillaje alto en x 10,25) y el asiento por popa sube de 5,5 a 10,7 cm** (LCG−LCB −1,45 % Lw; mi límite habitual |LCG−LCB| ≈ 1 % Lw): **requiere revisión de A3** (ubicación de pesos/tanques o aceptar asiento; el pañol/camas se pueden correr a proa) y recálculo de llegada/escora. GMt mejora (+0,05 m). Con Grubišić completo el Δ cae a 26,9 t (T 0,857): no coherente con el casco de la alumna (T = 0,98 m) ni con la potencia instalada (1 102 kW sobre-dimensionado 39 %): **descartado como valor**, útil como cota.
Nota: la mayor parte del efecto viene de corregir el casillaje, no del casco.

## A4-84 | Debate con Agente 3 (Auditoría Grubišić)
Pedidos a A3 (revisar después de su otro asunto): (1) ratificar/objetar A4-80 (casillaje 1,1 t; confirmar áreas de paredes y techo y qué vidrios laterales y puertas incluye su arreglo/habilitación); (2) ratificar mantener casco 12,5 t (A4-79); (3) si ratifica el casillaje, A3 define la compensación de LCG/asiento (+5 cm por popa) antes de que A4 emita cierre v13; (4) verificar que BM = 6,0 y N_WTB = 5 son las entradas correctas para S2–S4. Estado: **propuesta hasta respuesta de A3**; los valores canónicos v12 NO se tocan. **Pedidos al Agente 2**: (a) IMAM 2009 completo (Grubišić y Begović) para confirmar la escala ×10⁻³ de f_MAT, la definición de L_P y N_WTB, y el σ por material; (b) ISO 12215-5/-8 (espesores mínimos y presiones de superestructura de Al) y, si existiera, ficha de reductor ZF y de equipos de navegación; (c) un casillaje real de lancha de Al de 15–25 m (peso por m²) como contraste.

---
# C0.8 – REVISIÓN DEL CASCO DE LA ALUMNA Y DE A3-110…113 – A4-85…A4-89 (estado: **propuesta**; valores canónicos v12 NO modificados; sin commit ni push)
Código: `calculos/agente4/c08_ana/a4_85_revision_ana.py` (salida `salida_a4_85.txt`) y `a4_85b_tanques.py` (`salida_a4_89.txt`); usan `casco.py` de A3 en solo lectura y `potencia.py` mío. Reproducir: `cd calculos/agente4/c08_ana && python3 -I a4_85_revision_ana.py && python3 -I a4_85b_tanques.py`. Revisé A3: reproduje sus variantes A/C/D (T, LCB, KMt: coinciden a 3 decimales) y recalculé trimado y GMt.

## A4-85 | Entrada más fina y V profunda a proa: Δ, trimado y GMt (con mis LCG/KG) — estado: **propuesta**
Convención: LCG−LCB < 0 = CG a popa del CB = asiento por popa. MTC propio de cada variante.
| Variante (Δ v12 34,67 t; LCG 8,257; KG 1,860) | T m | LCB m (/Lw) | LCG−LCB (% Lw) | asiento cm | KMt / GMt m |
|---|---|---|---|---|---|
| base | 0,977 | 8,388 (0,430) | −0,67 | +5,0 popa | 4,66 / 2,80 |
| A p_c 1,3 | 0,982 | 8,343 (0,428) | −0,44 | +3,4 | 4,44 / 2,58 |
| C β 33/58 | 0,998 | 8,081 (0,414) | **+0,90** | −7,1 proa | 4,78 / 2,92 |
| D = A+C | 1,000 | 8,062 (0,413) | **+1,00** | −8,0 | 4,56 / 2,70 |
| F = A + β 30/55 | 0,991 | 8,200 (0,421) | +0,29 | −2,3 | 4,50 / 2,64 |
| **Con casillaje 1,1 t (A4-83; Δ 32,56; LCG 8,141; KG 1,744)**: base | 0,950 | 8,414 | **−1,40** | **+10,1 popa** | 4,61 / 2,87 |
| ídem A | 0,954 | 8,374 | −1,20 | +8,9 | 4,39 / 2,65 |
| ídem C | 0,970 | 8,103 | +0,20 | −1,5 | 4,74 / 2,99 |
| ídem **D** | 0,972 | 8,088 | **+0,27** | **−2,1** | 4,51 / 2,77 |
| ídem F | 0,963 | 8,228 | −0,45 | +3,4 | 4,46 / 2,71 |
**Corrección a A3-113**: el LCB de la variante C (8,081) frente a mi LCG 8,257 da LCG−LCB = +0,176 m = **+0,90 % Lw (7 cm por proa), no +2,1 % Lw**; está dentro de mi umbral habitual de 1 % Lw (D justo en el borde: +1,00 %). Hallazgo: **la V profunda a proa es justamente la compensación del corrimiento a popa del LCG que produce el casillaje de 1,1 t** (A4-83): con D el LCG−LCB pasa de −1,40 % (10 cm por popa) a +0,27 % (2 cm por proa). Es un trimado estático; la lancha navega con trimado dinámico de ~4° (Savitsky) y el LCG, no el LCB, es lo que entra en Savitsky. GMt baja 0,10–0,12 m con D (sigue ≫ 1 m; rolido menos "duro", beneficio). Lw/BWL sin cambio (3,63–3,80, cumple 3–5). Sin consumo alternado el cambio de LCG por combustible (A4-77) no cambia (tanques de combustible a x 2,5–5,15, lejos de la proa).

## A4-86 | Efecto en resistencia/potencia (orden de magnitud) — estado: **propuesta (sin crédito en valores canónicos)**
- Savitsky (C0-10) es prismático: **no captura la forma de proa**. Para A, C o D los datos de entrada que lee (b 5,15; β 19,14° en el CG; Δ; LCG; KG) no cambian: R_tot = 40,7 kN (v12) / 38,1 kN (casillaje 1,1) idénticos. Lo que sí cambia es el LCG por el casillaje, no por la proa.
- Orden de magnitud de la proa: A3 (Mercier-Savitsky F22, ±30 %, Z fuera de rango) da −3 a −6 % de RT/Δ; mi estimación **0 a −3 % de R** (≈ −1 a −3 % por 1° de semiángulo de entrada con ~1° de reducción, [EST] sin fuente directa; NPL F20 muestra tendencia a favor de entradas ≤ 12°). Incertidumbre mayor que el efecto: **no se descuenta MCR**; es reserva (MCR 1 038 kW → 985–1 038 kW si se confirmara en ensayo/CFD). La V profunda a proa no reduce la resistencia (aumenta T +21 mm y S casi igual).
- Ana vía Savitsky acotado (b 3,95; β 10–13°; Lw 20,9; mismo Δ y KG): R_tot 32,9–34,2 kN (−16 a −19 % vs 40,7 kN); M-S de A3: −6 a −12 %. **Es una cota, no un valor**: prismático con b de pantoque 3,95 m, Lk acotado, fuera de rango (Z 0,50); la ventaja viene sobre todo de la manga (menos superficie y astilla efectiva), que no se puede adoptar (Lw/b 5,14).
## A4-87 | Seakeeping — estado: **propuesta (cualitativa con RAO de F08; no hay modelo propio)**
- F08 (NTUA, Fn 0,34–0,68): RAO de aceleración vertical a·Lw/(g·A) ≈ 43 en proa y ≈ 17 en el CG; no cubre nuestro Fn_L ≈ 0,78 (sube con Fn). Escalando solo por Lw (a ∝ 1/Lw): Ana (Lw 20,9) tiene −6,7 % de aceleración que nuestro casco (19,49) **por ser más larga**, no por la forma. Por metro de amplitud de ola en el pico regular: proa 2,2 g (nuestro) vs 2,1 g (Ana); CG 0,87 vs 0,81 g (RAO de otra serie; no son RMS en irregular).
- **Art. 4.3.3 / Agregado 2** (RMS ≤ 0,275 g): la vía de software solo se exige si LOA < 21 m; nuestro LOA 21,0 m cumple por eslora (A4 normativa.py); no hay verificación RMS en C0 (tarea de C1/A7 con RAO + espectro).
- A_T/A_X: Ana 0,60 vs nuestro 0,58 (A3-111): **popa equivalente**: el amortiguamiento de cabeceo por popa es el mismo; la diferencia es la proa (entrada 12,6° vs 15,5° y β 40°/68° vs 27°/52° en 0,75/0,9 Lw). Fracción de Awp a proa de 0,75 Lw: 9,0 vs 10,1 % (A3): no hay más amortiguamiento por flotación.
- Factor de impacto en proa de Savitsky-Brown 1976 (**NV: no está en fuentes/**; pedido a A2 reiterado): (5/3 − β/30): β 27°: 0,767; 30°: 0,667; 33°: 0,567 (**−26 %** vs 27°); Ana 40°: 0,333. Si el impacto lo domina la estación 0,75 Lw, β 33° baja la aceleración de impacto de proa del orden de 20–25 % [EST]; con β 30/55° (F) ~13 %. La entrada fina (p_c 1,3) reduce además el ángulo de impacto vertical. Cuantificable solo con ensayo/CFD (C2).
## A4-88 | GMt 0,92 m del casco de Ana — estado: **propuesta (razonabilidad)**
- 0,92 = KMt 2,78 (A3) − KG 1,86 (mío v12): **aritméticamente correcto, pero optimista**: el KG de Ana es ≥ el nuestro (mismos pesos, caja de 4,53 m obliga a apilar cabina/habilitación y puntal 2,80 m sin arrufo); con KG 1,95–2,05 y superficie libre 0,1–0,2 m [EST] (agua dulce/negra/gris y combustible alternado) el GMt fluido queda **0,5–0,8 m**.
- Escora estática por 8 prácticos a 1,8 m de crujia (0,095 t c/u): **2,5°** (Ana, GMt 0,92) vs 0,8° (nuestro, 2,80); con viento y 11 personas en banda se acerca a los límites de escora de HSC/4-17 (criterio completo NV; C1 con curva GZ). Periodo de rolido ≈ 3,8–4,6 s (Ana) vs ≈ 2,5 s (nuestro, k = 0,40 B) [EST].
- Conclusión: GMt < 1 m **no es absurdo** para una lancha de 4,5 m de manga (Stan Pilot 4,8 m), pero deja poco margen operativo y no se verifica con la normativa disponible; **el casco de Ana no se adopta por Lw/b 5,14 > 5 y francobordo de proa 1 790 < 1 797 mm** (A3-112, verificados). El GMt de 2,6–3,0 m del nuestro es alto (rolido rápido): si C1 lo permite, un GMt objetivo 1,8–2,2 m por menor manga es una línea a evaluar por A3, no ahora.
## A4-89 | Espacios: combustible, sala de máquinas, tanques de agua, pañol — estado: **propuesta**
(`salida_a4_89.txt`, Δ 34,67 t). **Combustible (x 2,5–5,15) y sala de máquinas: sin efecto** (aguas arriba de x 8: la proa no los toca). **Tanques de agua (x 10,3–12,0, y ≤ 1,8, z ≤ 0,82)**: con C la astilla en x 12,2 pasa de 22,4° a 24,6° (el fondo sube hasta ≈ 0,07–0,08 m en y = 1,8: pérdida ≲ 5–8 % de ~120 L en AGUAS_NEGRAS/GRISES); con A (p_c 1,3) la semimanga a x 10,3–12,2 **baja 0,13 m** (2,352→2,221; 2,076→1,943) y el pantoque desciende 0,06–0,09 m: A3 debe **reverificar el recorte tanque/casco** (y ≤ 1,8). **Proa**: x 16 (pañol E5 0,300 t a x 16,1): semimanga en flotación 1,206 → 1,128 (A) / 0,975 (C) / 0,978 (D) m (−19 %) y pantoque a 1,02 m (antes 0,93): menos volumen útil: **A3 verifica pañol de proa y local del ancla**.

## A4-90 | Ratificación de A3-113 — estado: **acordada con A3 pendiente (A4 ratifica con condiciones)**
1. **p_c 1,3 (iE 14,5°): ratifico** (KMt −0,22, GMt 2,58 aún alto; T +5 mm; LCB −45 mm). **p_c 1,0 / s_f 0,25: no ratifico** (KMt −0,63; sin sustento de resistencia: mi estimación 0 a −3 % ± mayor).
2. **β 33/58°: ratifico condicionada a**: (a) adoptar el casillaje de 1,1 t (A4-83; entonces D da LCG−LCB +0,27 %, asiento −2 cm) — si el casillaje queda en 2,935 t usar **F (β 30/55)** (+0,29 %) o D con el borde de +1,00 %; (b) A3 reverifica tanques de agua, pañol E5 y ancla (A4-89); (c) ningún crédito de MCR/combustible ni de aceleración en valores canónicos (C0). La razón correcta es corregir el LCB, no la reducción de resistencia ni el slamming (cualitativos).
3. **No adoptar** manga 4,5 m, quilla recta hasta la roda, puntal plano: **ratifico** (Lw/b 5,14, francobordo 1 790 mm, GMt 0,5–0,9 m, 2,5° de escora con 8 personas; popa con β 10° y rocker 0,45 m: más slamming en popa y A_T/A_X igual).
4. Pesos canónicos: sin cambio. Si A3 adopta D/F, el cambio de casco (S −1,4 m² A; ±0 t) no mueve el peso del casco (Grubišić a recalcular: <0,1 %). Recalcularé cierre v13 cuando A3 fije casillaje + variante.
### Debate con Agente 3 (C0.8)
**Para el Agente 3**: (1) corregí tu "+2,1 % Lw" de la variante C: es +0,90 % (A4-85); confirmá; (2) elegí D (con casillaje 1,1 t) o F (si 2,935 t) y regenerá `casco_params.json` solo cuando A4-83/A4-80 esté ratificado; (3) reverificá recorte de tanques AGUA_DULCE/NEGRAS/GRISES (x 10,3–12,0) por semimanga −0,13 m (A) y astilla +2° (C); (4) pañol E5 (x 16,1) y local del ancla con semimanga −19 % en x 16; (5) acordame si aceptás que el crédito de resistencia queda en 0 en C0; (6) pregunta a la alumna sobre el rocker 0,45 m de su IGES (tu punto abierto): sin respuesta no afecta a este cierre. **Pedido al Agente 2**: Savitsky y Brown 1976 (aceleraciones de impacto) y criterio de estabilidad de la Ordenanza 4-17/HSC (GM mínimo y GZ), reiterados. Estado: **propuesta hasta tu ratificación**.


---
# A4-91…A4-97 – CIERRE v13 (FINAL C0) tras A3-114…117 (Agente 4, 2026-12-05)
Reproducir: `cd calculos/agente4/cierre_v13 && python3 -I cierre_v13.py` (salida `salida/cierre_v13.txt`, `condiciones_carga_v13.csv`, `variantes_v13.csv`). Cadena = v12 (control [0] reproduce v12: Δ 34,673; LCG 8,257; KG 1,860; asiento 5,5 cm) con tres cambios: casillaje 1,4 t (10,0; 4,5), casco `p_c` 1,3 (copia en memoria de `casco.py`; NO se toca `casco_params.json`) y fondeo 0,4 t a x 16,0. Sin commit ni push. Sin regresiones nuevas (R² no aplica): todo es físico (áreas × espesor × ρ; hidrostática de `casco.py`; Savitsky acotado).

## A4-91 | Revisión del casillaje 1,4 t de A3-115 — estado: **A4 ratifica (propuesta hasta confirmación de A3 sobre el cierre)**
Recalculé la tabla central: paredes brutas 16,56 × 2,10 = 34,8 m²; techo 17,06 + 0,6 = 17,7 m²; aberturas 18,8 m² (puertas 4,09 + rejillas 0,96 + vidrios 11,4 + parabrisas 2,3) ⇒ chapa neta de pared 16,0 m²; chapa 4 mm = 173 kg, techo 5 mm = 238 kg, vidrio 11,4 m² × (25 + 8 kg/m²) = 376 kg ⇒ con refuerzos 288 + puertas 164 + otros 140 (de A3, no recalculados: [NV]) **1,380 t = A3 exacto**. Aceptada mi objeción de A4-80 (h = 2,10, no 2,0; vidrios laterales sí cuentan: eran el hueco de mi 1,1 t). Contraste: mi 0,91 t + 0,12–0,16 t de vidrio = 1,03–1,07 t; A3 es +30 % (techo caminable de 5 mm, 11,4 m² de vidrio de 10 mm con marco vs 6–8 m² de 8 mm). Espesores NV (ISO 12215-5/-8 no está en `fuentes/`): **valor de diseño 1,4 t, banda adoptada 1,0–1,7 t** (efecto: Δ 32,45–33,25 t, asiento 8,4–6,5 cm, MCR 951–975 kW: despreciable para las decisiones). Centro: z ponderado de los componentes = 4,42 m (A3 4,5; mi 3,95 era bajo) ⇒ ΔKG −0,003 m si se usara 4,42: se acepta **(x 10,0; z 4,5)**. x 10,0 coherente (techo 10,17; paredes 10,10; mástil 8,3).
Diferencias de cierre con A3: Δ 32,91 t (= A3); KG 1,787 (A3 1,79); GMt 2,82 sin corrimientos (A3 2,80); LCG 8,150 vs 8,161 de A3 (+0,011 m, ya aceptado en A4-76(e): prima A4) y asiento 10,3 vs 9,3 cm. **T (A3-117 pto 4)**: A3 usa `calado_para_delta` (calado a asiento 0: 0,950 a 32,56 t; 0,9546 a 32,91 t); el mío es el calado a Lw/2 en equilibrio CON asiento (0,941 / 0,946): misma hidrostática, distinta definición; **mantengo T a Lw/2 con asiento** (C0-03) y A3 puede informar el calado a asiento 0 como referencia.

## A4-92 | Corrimientos de masa de A3-116 (0,7 t) — estado: **ratifico PARCIALMENTE (solo fondeo 0,4 t a x 16,0); objeto seguridad a x 17 y TAD a x 14,5**
Efecto individual (casillaje 1,4 t, casco base, `[3]`): ancla/cadena/defensas 0,4 t de x 12,5 a 16,0: **+0,043 m** (−1,6 cm de asiento) ✓ A3; equipos de seguridad 0,275 t de 15,0 a 17,0: +0,017 m ✓ A3; TAD 10,7 → 14,5: +0,023 m (A3 dice +0,012: mi cuenta da el doble; masa 0,2 t × 3,8 m / 32,9 t). Total A3 con los tres = +0,083 m (no +0,07).
(1) **Fondeo 0,4 t a x 16,0: ratifico.** Razón física: el arreglo actual tiene el pañol E5 (x 14,2–17,8; centro 16,1), la caja de cadenas (x 18,2–19,8) y el molinete (x 19,3); el centro x 12,5 del grupo "fondeo/defensas" vino de v7 y ya no representa el arreglo (ni siquiera el ESC_CAD). Si el ancla y la cadena (≈ 0,15 t [EST]) van realmente a x 19, el efecto sube (0,4 t a x 19,0: +0,079 m, asiento 7,3 cm). **Condición a A3: desglosar los 0,4 t (ancla, cadena, defensas, estachas)**; las defensas del cintón son perimetrales y no se corren. (2) **Seguridad a x 17: objeto.** x > 17 es el área de embarco de proa (pasamanos abiertos, 4.4: cubierta de embarco libre de obstáculos); +0,017 m = 0,09 % Lw no justifica tocar evacuación (A3-76). Queda en x 15,0 (si A3 puede llevarla a 16,0 dentro del pañol/fuera del embarco: +0,008 m, indiferente). (3) **TAD a x 14,5: objeto.** Queda en E5 a proa de BH4 (estanco), solapa PANOL_E5_E (|y| 0,9–1,0), a z ≈ 1,4 (KG +0,006 m) y exige cruzar el mamparo con la tubería de agua de E4; beneficio +0,023 m (−0,9 cm). (4) **Lastre: no.**
Con lo adoptado (solo fondeo a 16,0) el asiento baja 1,6 cm; no hace falta más (ver A4-93).

## A4-93 | Decisión de forma de proa con casillaje 1,4 t: **p_c 1,3 SOLO (no V más profunda)** — estado: **propuesta (afecta formas: A3 regenera `casco_params.json`)**
Cálculo (`[2]`, `variantes_v13.csv`; Δ 32,91 t, LCG 8,150 sin corrimientos / 8,193 con fondeo a 16,0; KG 1,787):
| Variante | corrimientos | T m | LCB m | asiento cm | LCG−LCB % Lw | KMt / GMt m |
|---|---|---|---|---|---|---|
| base (p_c 1,6) | ninguno | 0,946 | 8,418 | +10,3 popa | −1,37 | 4,61 / 2,82 |
| **A p_c 1,3** | ninguno | 0,950 | 8,378 | +8,9 | −1,17 | 4,39 / 2,60 |
| **A p_c 1,3** | **fondeo a 16,0 (ADOPTADO)** | **0,952** | **8,376** | **+7,3 (0,21°)** | **−0,94** | **4,39 / 2,60** |
| A | los 3 de A3 | 0,953 | 8,374 | +5,8 | −0,73 | 4,39 / 2,61 |
| D = A + β 33/58° | ninguno / fondeo | 0,980 / 0,982 | 8,081 / 8,079 | −2,1 / −3,8 (proa) | +0,36 / +0,58 | 4,53 / 2,74 |
| F = A + β 30/55° | ninguno / fondeo | 0,965 / 0,967 | 8,226 / 8,225 | +3,5 / +1,8 | −0,39 / −0,16 | 4,46 / 2,67 |
Criterios: asiento ≤ 0,5° (A4-57, acordado): **cumplen todas** las variantes (la peor, base sin corrimientos: 0,30° = 10,3 cm; ni el casco 9,1 t llega: 12,8 cm = 0,38°). Objetivo blando [EST A4] |LCG−LCB| ≤ 1 % Lw (≈ 7,8 cm): **A + fondeo lo cumple (−0,94 %)**; base sola no (−1,37 %). GMt 2,60 m ≫ cualquier mínimo plausible (el criterio completo de estabilidad HSC/4-17 es NV, sin cambio). Ord. 4-17: 4.3.1.1 Lw/∇^(1/3) = 6,14 > 4,2 ✓; 4.3.1.3 Lw/b = 3,79 ✓; 4.11 ✓ (A4-96).
**Decisión: p_c 1,3 solo.** La V profunda (C/D/F) ya NO hace falta para el trimado (con 1,4 t el LCG no está tan a popa como con 1,1 t, A4-90 2(a) se cumple "con holgura"), y sus beneficios son cualitativos (slamming ≈ −20–25 % [EST] sin fuente; resistencia 0 a −3 %, sin crédito) frente a costos medibles: T +30 mm, los tanques TAD/TAN/TAG pierden 4 / 19 / 20 % de volumen (z2 +0,01/+0,04/+0,04 m: aún caben bajo cucheta, pero hay que redibujarlos), el pañol E5 −7 % (2,49 vs 2,67 m³) y cambia el CP. **Queda como propuesta separada para A3/alumna**: si se quisiera por slamming, D con fondeo a 16,0 es hidrostáticamente válida (+0,58 % Lw, asiento −3,8 cm por proa, GMt 2,74) y F (β 30/55) es la más neutra (−0,16 %, +1,8 cm); no entra en valores canónicos.
**Efecto de p_c 1,3 en tanques y pañol (A4-89 pedía reverificar; `[5]`)**: TAD/TAN/TAG con la caja intersectada con el casco p_c 1,3: **210 / 126 / 105 L geométricos idénticos** (z2 0,823 / 0,724 / 0,694): **no hace falta recortar tanques de agua**. (El −0,13 m de semimanga de A4-89 es a z = T, pero los tanques están limitados por el fondo en V a |y| ≤ 1,8, que no cambia.) Pañol E5 (cajas PANOL_E5_E/B1/B2): volumen real 2,67 → 2,64 m³ (−1 %); la esquina inferior exterior (|y| 1,0; z 1,0) sale del casco desde **x 16,35** (con p_c 1,6 ya salía desde 16,53): A3 debe cortar esa esquina (chaflán de fondo) en E y B2. Caja de cadenas (|y| 0,5; z0 1,4): sale del casco desde x 18,66 (18,77 antes): A3 la reduce a x ≤ 18,6 en ese ancho o sube z0.

## A4-94 | Cierre v13: pesos y resultados (hull A, casillaje 1,4 t, fondeo a 16,0) — estado: **propuesta hasta confirmación de A3**
Rosca 27,11 t (sin margen 23,58 + margen 15 % SUMA 3,08; −1,77 t vs v12 por casillaje −1,535 t × 1,15); Δ 32,91 t (−1,76 t, −5,1 %); casco 12,5 t sin cambio (S −1,4 m² ≪ 1 %). R 38,5 kN (−5,4 %), P_E 416 kW, τ 3,89° (v12 4,01°). MCR req. 965 kW (−5,2 %); 2 × 551 kW instalados (+14,2 % sobre la requerida). Consumo 10,46 L/MN = 220 L/h (P_B 868 kW = 79 % de 1 102; sfoc 0,215); autonomía 413 MN a 21 kn (344 con 20 % de reserva); reserva real **37,6 %** (necesario 3 764 L de 4 315 L). Sensibilidades en [6]/[7]: rosca +13,22 % (σ EB06): Δ 36,32 t, MCR 1 069 kW (1 102 cubre); 14,33 t + rosca +10 %: 1 116 kW (+1,3 % sobre instalada; η_o 0,55: 1 177, −6,4 %), reserva 18,8 % (< 20 %: caso extremo, igual que v12 pero menos grave: antes 12,5 %).
**Decisiones que NO cambian**: potencia 2 × 551 kW (sobredimensionada +14 % pero el rating es NV y C2 decide si se baja; no se recorta por ahorro de un solo cálculo), tanque de combustible 4 315 L (reserva 37,6 %: un recorte movería E2/BH2-BH3 y el LCG, y A3 pidió no tocar combustible; C1/C2 pueden discutirlo), hélice/eje, tanques de agua, rails.
**Eje ε vs ψ**: ε (3D, estático, fijado por el arreglo/caja motor z 0,70) = **7,79°** (7,85° en x–z): **no cambia**. Trimado dinámico τ 3,89° ⇒ ε_din = 11,68° y **ψ = 13,66°** (v12 13,76°; límite 15° de Gerr, NV F19) ⇒ margen 1,34°. Asiento estático +0,21° (suma 8,00° sobre la horizontal en reposo). T a popa baja: Tpp 1,001 → 0,989 m; la cobertura estática de la hélice baja ≈ 12 mm (0,42 D → 0,41 D; criterio NV) y el huelgo geométrico punta-casco (0,181 m = 0,201 D) no depende de T.
**Escora ([12])**: plena carga +0,152° a estribor (TCG +0,0069 m; v12 +0,135°); peor de 54 combinaciones TAD/TAN/TAG × combustible: **+0,30°** (≤ 1° ✓, GMt corr. 2,48 m); combustible desbalanceado 100/10 %: +3,1° ⇒ **consumo alternado obligatorio** (igual que v12).
**Llegada**: LCG−LCB +1,37 % Lw (v12 +1,56 %), asiento −8,9 cm (−0,26° ≤ 0,5° ✓), GMt con asiento **2,32 m** (el menor de C0, para C1).

## A4-95 | Valores canónicos C0 **v13 (FINAL)** (ÚNICA tabla vigente; **v12 SUPERADA**, y con ella v1–v11; en conflicto prima esta) — estado: **propuesta hasta confirmación de A3**
| ID | Variable | Valor v13 (diseño) | Banda de incertidumbre y efecto | Origen |
|---|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada 10 % | **32,91 / 32,48 / 29,24 t** | casco 10,9–14,3 t: 31,07–34,98 t; cota inferior Grubišić corr. 9,1 t: 29,00 t; casillaje 1,0–1,7 t: 32,45–33,25 t; 12,5 t + rosca +10 %: 35,49 t; rosca +13,2 % (1σ EB06): 36,32 t; 14,33 t + rosca +10 %: 37,81 t (extremo) | cierre_v13 [6][10] |
| C0-02 | Rosca (margen 15 % SUMA) / porte bruto | **27,11 t** / 5,80 t | 23,20 (casco 9,1) – 29,18 t (casco 14,3) | cierre_v13 |
| C0-03 | T de diseño (a Lw/2, con asiento); Tpp / Tpr | **0,952 m**; 0,989 / 0,915 m | 0,925–0,982 m (casco); 1,021 m extremo. Calado a asiento 0 (def. de A3, casco base): 0,955 m | cierre_v13 |
| C0-04 | Asiento plena / salida / llegada | **+7,3 cm (+0,21°) / +8,0 cm (+0,23°) por popa; −8,9 cm (−0,26°) llegada** | ≤ 0,5° ✓ (A4-57); casco 10,9: +9,8; 14,3: +4,6; 9,1: +12,8 cm (0,38°) | cierre_v13 [10] |
| C0-05 | LCG (plena) / LCG−LCB | **8,193 m = 0,420 Lw / −0,183 m = −0,94 % Lw** (salida −1,04 %; llegada +1,37 %) | LCG 8,09 (casco 9,1) – 8,26 m | cierre_v13 |
| C0-06 | KG plena / salida / llegada | **1,787 / 1,802 / 1,838 m** | 1,754–1,811 (casillaje 1,0–1,7); 1,761–1,839 (casco/rosca) | cierre_v13 |
| C0-07 | GMt sólido sin asiento (plena/salida/llegada); con asiento | **2,60 / 2,58 / 2,47 m**; 2,73 / 2,72 / **2,32 m** (KMt 4,390; p_c 1,3) | banda 2,41 (casco 9,1) – 2,73 m; para C1 el menor: **2,32 m** (llegada con asiento) | cierre_v13 |
| C0-08 | R a 21 kn / P_E / τ | **38,5 kN / 416 kW / 3,89°** (Savitsky acotado; no ve la forma de proa: sin crédito por p_c 1,3) | casco 10,9–14,3: 36,4–41,0 kN; M-S/NTUA cota +20–30 % (orden de magnitud) | cierre_v13 |
| C0-09 | MCR **requerida** (η_o 0,58; margen 15 %) | **965 kW** | η_o 0,55–0,65: 1 017–861; casco 10,9–14,3: 911–1 027; 12,5 + rosca +10 %: 1 043; peor razonable (14,3 t, η_o 0,55) 1 083; 14,33 + 10 %: 1 116 (η_o 0,55: 1 177) | cierre_v13 [7] |
| C0-10 | Potencia **instalada** | **2 × 551 kW = 1 102 kW** [rating NV] (+14,2 % s/ req.; sin cambio) | cubre todo salvo 14,33 t + rosca +10 % (−1,3 %; con η_o 0,55 −6,4 %); C2 decide si se baja | A3-85 |
| C0-11 | V al 90 % de 1 102 kW | **25,1 kn calma / 22,9 kn con +15 % servicio** (η_o 0,58) | η_o 0,55: 24,3 / 22,2 kn ≥ 21 ✓ (Ord. 4.11 ✓) | cierre_v13 [9] |
| C0-12 | Consumo a 21 kn | **diseño 10,46 L/MN = 220 L/h** (P_B 868 kW = 79 %) / esperado 8,11 L/MN = 170 L/h | casco 10,9–14,3: 9,87–11,14 L/MN | cierre_v13 [8] |
| C0-13 | Combustible útil / autonomía a 21 kn | **4 315 L (sin cambio) / 413 MN (344 MN con reserva 20 %); reserva real 37,6 %** (necesario 3 764 L) | 12,5 + 10 %: 27,2 %; rosca +13,2 %: 24,1 %; 14,33 + 10 %: 18,8 % (**< 20 %**, extremo); casco 10,9–14,3: 45,7–29,2 % | cierre_v13 |
| C0-14 | Casillaje / habilitación / eléctrico / parabrisas 12+12 | **casillaje 1,4 t (10,0; 4,5) con vidrios laterales (antes 2,935 t)**; resto sin cambio | casillaje 1,0–1,7 t [NV espesores] | A3-115, A4-91 |
| C0-15 | Tanques de agua, combustible, hélice/eje, rails | TAD x 10,3–11,1 (z2 0,823; 197 L útiles), TAN x 11,2–12,0 (0,724; 118 L), TAG x 11,2–12,0 (0,694; 98,5 L): **sin recorte con p_c 1,3**; combustible x 2,5–5,15 sin cambio; fondeo/defensas 0,4 t a x 16,0 (grupo de 0,65 t: centro x 14,65) | pañol E5 2,64 m³ (−1 %) con esquina exterior cortada desde x 16,35 | cierre_v13 [5] |
| C0-16 | Escora estática | **+0,152° (estribor) plena carga; peor combinación +0,30°** (≤ 1° [EST A4]); combustible 100/10 %: +3,1° ⇒ consumo alternado | – | cierre_v13 [12] |
| C0-17 | Eje: ε (3D) / ε_din / ψ | **7,79° / 11,68° / 13,66°** (límite 15° NV) | sin cambio de ε; ψ −0,10° | cierre_v13 [11] |
**Puntos NO cerrados (v13)**: (1) espesores del casillaje y de la chapa del casco [NV] hasta ISO 12215-5/-8 (A2); (2) desglose de los 0,4 t de fondeo/defensas (si las defensas no se corren el efecto baja: +0,043 → ~+0,03 m: asiento 8–9 cm, sigue ≤ 0,5°); (3) rating 551 kW, reductor, η_o 0,55–0,65 (C2); (4) llegada LCG−LCB +1,37 % Lw (> 1 %; asiento ≤ 0,5° ✓) para A7; (5) criterio de escora ≤ 1° es [EST A4]; (6) la V profunda queda como propuesta separada sin crédito; (7) masas [EST] de A3-98/104 (≈ 0,3 % de Δ); (8) T con asiento (A4) vs sin asiento (A3): definición, no discrepancia; (9) Grubišić 8,5–9,1 t es solo cota inferior NV (escala IMAM 2009).

## A4-96 | Debate con Agente 3 (cierre v13) — **Para A3: exactamente qué regenerar**
Estado de lo mío: A4-91 (casillaje 1,4 t) y A4-93 (p_c 1,3) = **propuesta; "acordada con Agente 3" cuando ratifiques**; A4-92 objeta 2 de tus 3 corrimientos (argumentos y cifras arriba). Si no estás de acuerdo con las objeciones, mi alternativa con cifras: con los 3 corrimientos de A3 el asiento es 5,8 cm (−0,73 % Lw); con solo el fondeo 7,3 cm (−0,94 %): ambos cumplen; la diferencia es de 1,5 cm. Si tras dos rondas seguimos en desacuerdo se eleva a la coordinadora con ambas cifras.
1. **Casco**: en `casco_params.json` poner **`p_c` = 1,3** (iE 14,5°). **No** cambiar `beta_pts` (V profunda NO adoptada). Verificá `casco.py` (LCB 8,376 a 32,91 t; Lw/BWL; Awp, S).
2. **Arreglo/pesos** (`arreglo_general.json`, `centros_propuestos_t`): `superestructura` = **1,4 t en x 10,0 / z 4,5** (vidrios laterales dentro; el parabrisas 12+12 de 0,30 t sigue aparte); `equipo_cubierta_fondeo_defensas` = 0,65 t con **0,4 t movidos a x 16,0** (centro del grupo **x 14,65**, z 2,7; desglosar ancla/cadena/defensas/estachas); `equipos de seguridad removibles` queda en **x 15,0**; **TAD no se mueve**; sin lastre.
3. **Tanques de agua**: **sin cambio** (V geométrico idéntico con p_c 1,3: 210/126/105 L; tope z 0,823/0,724/0,694 < 0,95). No hay recorte que hacer; si vas a la variante D, recortar según [5] (z2 0,835/0,762/0,730).
4. **Pañol de proa E5 y caja de cadenas**: cortar la esquina inferior exterior (|y| 1,0; z 1,0) de `PANOL_E5_E` y `PANOL_E5_B2` desde **x 16,35** (chaflán de fondo), verificar que el pozo de ESC_PP y el pasillo central de 0,90 m siguen; `CAJA_CAD`: |y| ≤ 0,5 solo hasta x 18,6 (o z0 más alto); volumen de pañol 2,64 m³ (−1 %): confirmar que alcanza para estachas/defensas/repuestos (0,3 t [EST]).
5. **Regenerar** `condiciones_carga`/`valores_finales_C0.md` con la tabla v13 (A4-95), avisar a A5/A7 que **v12 está superada**, y revisar que ninguna cota del arreglo dependa de T 0,973 (ahora 0,952: huecos de fondo mejoran).
6. **Responder**: (a) ¿ratificás A4-91 (casillaje 1,4 t, banda 1,0–1,7) y A4-93 (p_c 1,3 solo)? (b) ¿aceptás objetar seguridad a x 17 (zona de embarco) y TAD a 14,5? (c) ¿criterio de asiento: ≤ 0,5° normativo (A4-57) y 1 % Lw ≈ 7,8 cm solo como objetivo blando [EST], A7 verifica? (d) desglose de los 0,4 t; (e) la V profunda: ¿se la propone a la alumna aparte (D o F, sin crédito de resistencia)?
**Pedidos al Agente 2**: ISO 12215-5/-8 (espesores y presiones de superestructura), casillaje real de lancha de Al 15–25 m, IMAM 2009 completo, Savitsky–Brown 1976 (reiterados); ficha de reductor y rating 551 kW.

## A4-97 | Autocrítica
(1) En A4-83 usé T 0,941 (calado a Lw/2 con asiento) y A3 su calado a asiento 0: no era error de ninguno (A4-91). (2) A4-89 sobreestimó el efecto de p_c 1,3 en los tanques: usé la semimanga a z = T; los tanques están limitados por el fondo en V (no cambia). (3) La tabla v12 afirmaba 14,33 t + rosca +10 % → 1 177 kW; con v13 es 1 116 kW (η_o 0,58): cambio por el casillaje, no por error.

---
# ETAPA C1 – Ronda 1 (A4-98 en adelante). Base: C0 v13 (A4-95). Scripts: `calculos/agente4/c1_normativa.py`, `c1_condiciones.py`; salidas en `calculos/agente4/c1_salida/`.

## A4-98 | C1.1.2 Normativa de estabilidad aplicable y lista final de criterios — estado: **propuesta (para A3; la aceptación del criterio alternativo la aprueba la Prefectura: [NV], consulta a la alumna/cátedra)**
**(1) ¿HSC por definición? SÍ.** V ≥ 3,7·∇^0,1667 (F29 Ag.1 2.8). ∇ = 32,91/1,025 = 32,1 m³ ⇒ umbral **6,60 m/s = 12,8 kn**; V = 21 kn = 10,80 m/s = 1,64 × umbral (llegada y rosca+3: 1,67–1,69). `c1_normativa.txt`. **Corrección al plan:** `lista_de_tareas.md` (tabla normativa, fila HSC) dice "umbral ≈ 11,7 m/s (22,7 kn); lo más probable es que NO sea HSC": no es reproducible (3,7·32^(1/6) = 6,6 m/s). A1 debe corregirlo. Solo en maniobra de embarco (6–8 kn [EST A3]) la lancha no es HSC; la condición de diseño (21 kn) sí.
**(2) Marco** (F29 V-extracto, F35 V-extracto; ambos "verificar contra el PDF antes de citar"): Ord. 1/16 Ag. 2 (marítima; numeral cúbico L·B·D ≈ 21·6·2,45 = 309 m³ ≥ 50) con: 1.2.2 (L < 24 m: criterios alternativos con aprobación de la Prefectura), 3.5.1 (HSC desde 2002 cumplen HSC Code 2000) y HSC Code 2.3.3 (monocasco ⇒ **Anexo 8**; el Anexo 7 es multicasco, no aplica). Agregado 3 (fluvial) no aplica (navegación marítima/Bahía Blanca). **OM 3/79 (texto en repo, leído completo): trata reglas de rumbo y zonas de velocidad; NO contiene criterios de estabilidad ni de compartimentado** (descarta la hipótesis del plan). **Ord. 4-17 (texto en repo): no define criterios de estabilidad;** solo 4.3.1.1–.3 (ya verificados), 4.3.2 (comportamiento marinero en Beaufort 6 / Hs 4 m en navegación marítima/Río de la Plata exterior: se atiende en C1/C3 como análisis, no como criterio numérico) y 4.5 (brazolas y umbrales ≥ 450 mm, entra en aberturas).
**(3) Lista final de criterios** (se verifica CADA uno en todas las condiciones de A4-99, con "exigido / obtenido / margen"; donde dos normas piden lo mismo rige el más severo):
| # | Criterio | Exigido | Fuente (estado) |
|---|---|---|---|
| K1 | GM inicial corregida por superficie libre | ≥ 0,15 m | HSC A8 1.6; F29 2.2.4; IS 2.2.4 (V-extracto) |
| K2 | GZ a θ ≥ 30° | ≥ 0,20 m | HSC A8 1.4; F29 2.2.2 |
| K3 | Ángulo de GZmáx | ≥ 15° (HSC) y **≥ 25° (1/16, IS 2.2.3; más severo, se informa y rige)**; si no se cumple 25° pero sí 15°, se registra y se consulta | HSC A8 1.5; F29 2.2.3 |
| K4 | Área GZ 0–30° | ≥ 0,055 m·rad (θmáx ≥ 30°); si θmáx < 30°: A = 0,055 + 0,001·(30° − θmáx) (A8 1.2; ≥ 0,07 si θmáx = 15°) | HSC A8 1.2 [**leer 1.2 contra original: F35 lo marca**]; F29 2.2.1 |
| K5 | Área GZ 30°–40° (o hasta θf si < 40°) | ≥ 0,03 m·rad | HSC A8 1.3; F29 2.2.1 |
| K6 | Área GZ 0–40° (o hasta θf) | ≥ 0,09 m·rad | F29 2.2.1 / IS 2.2.1 (solo 1/16-IS; HSC no la pide) |
| K7 | Criterio meteorológico (viento + balance) | φ0 ≤ 16° o 80 % del ángulo de inmersión del borde de cubierta (el menor); área b ≥ área a; P = **504 Pa** (F29; HSC con Vw = 13,8 m/s daría 141 Pa, menos severo; Beaufort NV); balance φ1 = **15°** (HSC A8 1.1: apéndices sumergidos y sin datos de ensayo) en lugar de 109·k·X1·X2·√(r·s) | HSC A8 1.1 (F35); IS 2.3 (F34). **El IS 2.3 con tablas queda FUERA de rango (2.3.5): B/d = 6,30 > 3,5 y KG/d − 1 = 0,88 > 0,5** (`c1_normativa.txt`); además el momento de viento requiere área lateral y brazo (A3, abajo) |
| K8 | Flotación de aberturas | θf = ángulo al que se sumerge la abertura no estanca más baja; acota las áreas K5/K6/K7; brazola/umbral ≥ 450 mm | F29 (3.x, consigna ítem 5a); Ord. 4-17 4.5 |
| K9 | Escora estática por personas en el borde (embarco/desembarco) | **≤ 5° y borde de cubierta no sumergido** | **[EST A4] criterio de servicio propio, sin fuente normativa** (el IS Parte B de aglomeración/pasajeros es NV, no está en fichas; el HSC A8 no lo trae según F35). Si A3/alumna prefieren 10°, no cambia la conclusión (máx. 1,5°) |
Informativos (NO exigencias, rotulados "referencia / orden de magnitud", `c1_normativa.txt` [2]): período de rolido ≈ 4,0 s (fórmula IS reconstruida; **estabilidad excesiva**, rolido rápido: consigna del cuadernillo/seakeeping, no mínimo); escora de giro a 21 kn con R = 3–5 Lw ≈ 7°–4° (circular estacionario, ángulo chico) — el criterio de giro del HSC/IS Parte B es [NV]; HSC 2.1.5 (planeantes: chine tripping, pérdida de estabilidad transversal con velocidad, porpoising) = análisis cualitativo (F35, F36), **no hay criterio numérico en fuentes**. Ver C1.3.4.
**(4) No exigido / sin dato:** criterio de aglomeración de pasajeros y de giro de la 1/16 (NV); compartimentado y avería: ninguna fuente leída lo exige (HSC cap. 2 parte B, 2.6 **no leída**: NV; 11 personas, GT ≈ 100 [EST]) ⇒ postura preliminar para C1.1.6 = no se verifica por norma, se justifica por escrito y se consulta a la alumna; **no se decide acá.** Hielo: ver A4-99 (8).
**Qué pido para cerrarlo:** A2: texto original HSC Anexo 8 (1.1–1.3) y Parte B/2.6 de HSC, Ord. 1/16 Ag. 2 1.2.2, Agregado 1 3.4 (condiciones mínimas), climatología de Bahía Blanca (T mínima del aire y del mar) — ver "Pedidos al Agente 2".

## A4-99 | C1.2.3 Condiciones de carga de C1 (peso y centro por ítem, SL, embarco, la más desfavorable) — estado: **propuesta (para A3: C1.2.4)**
Fuente de ítems: `c1_salida/c1_condiciones_items.csv` (cada ítem: masa, x, y, z, ρ·iT); resumen `c1_condiciones_resumen.csv`; texto `c1_condiciones.txt`. Reproduce C0 v13 **al 0,02 %** (Δ, KG, LCG, GMt con asiento) en C1, C2 y C5. ρ = 1,025 t/m³ (ρ = 1,000: T +10 mm, GMc +0,017 m en C5: despreciable).
**Hallazgo de reproducibilidad:** `cierre_v13/cierre_v13.py`, corrido hoy contra el `arreglo_general.json` actual, aplica el corrimiento de fondeo DOS veces (el JSON ya trae el grupo en x 14,654 por A3-118) y da LCG 8,209 / GMt 2,723 en vez de 8,193 / 2,733. Los valores guardados (`salida/*.csv`, A4-95) son correctos; c1_condiciones.py NO duplica el corrimiento. A7: usar el JSON actual sin reaplicar `ancla_x`.
Tabla (T a Lw/2 con asiento libre; asiento + por popa; GMc = KMt(con asiento) − KG − SL/Δ):
| ID | Condición | Δ t | LCG m | KG m | T m | asiento cm | GMc m | escora° |
|---|---|---|---|---|---|---|---|---|
| L0 | Rosca (referencia, no operativa) | 27,112 | 8,633 | 1,788 | 0,884 | −5,6 | 2,342 | 0 |
| C1 | **Plena carga** 8+3, consumibles 100 %, residuos 100 % | 32,908 | 8,193 | 1,787 | 0,952 | +7,3 | 2,733 | 0,15 |
| C2 | **Salida con prácticos**, residuos 0 % | 32,484 | 8,181 | 1,802 | 0,946 | +8,0 | 2,717 | 0,11 |
| C3 | Salida solo tripulación (3), residuos 0 % | 31,724 | 8,155 | 1,756 | 0,934 | +9,3 | 2,764 | 0,11 |
| C4 | Media carga (50 %/50 %); base del fb 4-17 4.3.1.2 | 30,655 | 8,447 | 1,810 | 0,930 | −1,1 | 2,499 | 0,08 |
| C5 | **Llegada/retorno con prácticos**, consumibles 10 %, residuos 100 % | 29,235 | 8,684 | 1,838 | 0,917 | −8,9 | 2,316 | 0,06 |
| C6 | Llegada solo tripulación, 10 % | 28,475 | 8,668 | 1,787 | 0,905 | −7,8 | 2,357 | 0,06 |
| C7 | Ligera: rosca + 3 tripulantes + equipos, tanques vacíos | 27,642 | 8,726 | 1,818 | 0,894 | −9,2 | 2,281 | 0 |
| C8 | Envolvente de SL máxima (cada tanque al llenado de máx. ρ·iT: combustible 95 %, agua 63 %, negras/grises 95 %, sentinas 36 %, aceites 5 %) | 32,372 | 8,237 | 1,797 | 0,946 | +5,9 | 2,669 | 0,09 |
| E1/E2/E3-C1 | Embarco en el costado (estribor, proa x 14–16,4): 1 / 4 / 8+1 en el borde, sobre C1 | 32,908 | 8,21–8,33 | 1,786–1,783 | 0,953–0,957 | +6,7…+2,1 | 2,724 / 2,691 / 2,655 | 0,35 / 0,70 / 1,25 |
| E1/E2/E3-C5 | ídem sobre C5 | 29,235 | 8,70–8,84 | 1,837–1,833 | 0,917–0,921 | −9,5…−14,4 | 2,308 / 2,277 / 2,243 | 0,34 / 0,79 / 1,52 |
| E4-C5 | 4 prácticos en el borde de popa (aberturas PE_POP x 1,0–2,2) | 29,235 | 8,591 | 1,833 | 0,914 | −5,5 | 2,370 | 0,84 |
| H1-C5 | Hombre al agua: +0,12 t izados a y 3,2 / z 3,3 (4-17 6.1.1) | 29,355 | 8,661 | 1,844 | 0,918 | −8,1 | 2,326 | 0,38 |
| I1 | INFORMATIVA (no aprobable): combustible 100 %/10 % | 31,232 | 8,427 | 1,806 | 0,937 | −0,7 | 2,538 | **2,99** |
**Supuestos de personas** (todos [EST A4] salvo la masa): 95 kg práctico con equipo / 85 kg tripulante (A4-01; A3 lo acordó en `decisiones_agente3.md`, punto (e)); sentados: CG a 0,80 m sobre el piso de cabina (z 3,75, igual al agregado v13; el centro de las 11 en las butacas de A3 da x 9,745 vs 9,9 del agregado: −0,5 cm de LCG, despreciable; el agregado se conserva); de pie en cubierta CG a 0,90 m sobre cubierta (sin fuente). Borde: centro a 0,45 m del borde (trancanil 0,10 + 0,35). Momento escorante 1 práctico en el borde = 0,226 t·m; 4 = 0,85; 8+1 = 1,67.
**(8) Agua embarcada / engelamiento / absorción / izado — solo si corresponde:**
- *Engelamiento*: **no se incluye como condición** [propuesta]. Razón: el HSC 2.1.2 (F35) lo pide para zonas con riesgo; Bahía Blanca (≈ 38,7° S) y el Río de la Plata no tienen engelamiento marino por salpicadura en ninguna estación [conocimiento general; **NV: no hay climatología en `fuentes/`**] ⇒ pedido a A2 (T mínima aire/mar). El cuadernillo debe declarar "no apto para zonas con engelamiento". Condición de reapertura: dato que lo contradiga.
- *Agua embarcada en cubierta*: no se modela. Cubierta sin borda, regala 0,10 m (A3, 4.4): el agua drena libre por el costado; no hay agua atrapada ni superficie libre en cubierta. (Si 1/16 pide una condición específica, [NV].)
- *Absorción de agua*: no aplica (casco, superestructura y cubierta de Al; sin madera ni espuma absorbente).
- *Izado de pesos*: la lancha **no tiene pescante ni grúa** (grep del arreglo). Único izado: dispositivo articulado de recuperación de hombre al agua (4-17 6.1.1): H1 con 0,12 t [EST] a y 3,2 m (0,2 m fuera del cintón); **A3 debe ubicar el dispositivo (x, y, z, alcance)**. La balsa (0,14 t [EST], en cuna, x 14,6–16,0) ya está en el peso de seguridad; la extracción de motor es en puerto (fuera de C1).
**(10) Superficie libre:** corregida en todas las condiciones con llenado < 98 % (F29 3.1.2); GM − GMc ≤ 0,014 m en condiciones operativas (C4: 0,014; C5: 0,006); envolvente C8: 0,017 m; peor caso con todos los tanques al máximo y Δ de C5: ≈ 0,019 m. No se aplica la omisión de tanques pequeños (F29 3.1.12): se incluyen todos. Con GMs ≈ 2,3–2,8 m la SL no es dimensionante.
**(11) La más desfavorable (preselección; la decisión final es de C1.3.4 con GZ):** por GM: **C5** (menor GMc entre las operativas: 2,316 m; es el mínimo Δ con prácticos + KG máximo 1,838 m) y, con embarco, **E3-C5 = 2,243 m / 1,52°** (límite no operativo) y **E2-C5 = 2,277 m / 0,79°** (operativa adoptada: máx. 4 prácticos en el borde); por Δ máximo/francobordo mínimo: **C1**; por GZ a grandes ángulos (KG alto, Δ bajo, periodo): **C7 (ligera)** y **C6**; por escora: E3-C5 y la informativa I1 (+3,0°: consumo alternado **obligatorio**, va a las instrucciones al Capitán). Lo que verificará C1.3.4 con GZ: C1, C5, C7, E2-C5/E3-C5, C8; el resto por interpolación de KN.
Sensibilidad del KG de C5 (peso en rosca [EST], hasta la prueba de inclinación): +0,05 / +0,10 / +0,20 m ⇒ GMc 2,266 / 2,216 / 2,116 m (≫ 0,15). Las bandas de C0-06 (1,754–1,839) ya están cubiertas.
**Lo que NO está resuelto:** (a) Ord. 1/16 Ag. 1 3.4 (condiciones de carga mínimas por tipo de buque) no leída: las C1–C8 son propias; si la 1/16 pide una que no está, se agrega. (b) Los 5° de K9 son [EST A4]. (c) Z de personas de pie, x/y/z del hombre al agua y número máximo de prácticos en el borde (propongo ≤ 4 simultáneos en una banda; el cuadernillo debe decirlo al Capitán).

## A4-100 | Pedidos y debate (ronda 1 C1) — para A3 y A2
**Para Agente 3 (aberturas, C1.2.2 / C1.2.1; los necesito para K7 y K8):** (1) coordenadas (x, y, z) del borde bajo de cada abertura de inundación descendente, clasificadas estanca a la intemperie / no estanca / sin cierre, con altura de brazola (≥ 450 mm, 4-17 4.5): puertas S_POP (x 7,5; umbral 0,494), S_LAT_E/B (x 10,55, y ±1,6; umbral 0,484), escotilla de escape x 13,8, escotillas ESC_MOT/ESC_AUX/ESC_E3 (enrasadas), hongos HONGO_E/B (x 12,4, y ±1,30, brazola 0,30 m < 450: **objeción posible a revisar**), HONGO_COC/WC, **tomas de aire de la sala de máquinas** (no ubicadas en lo que leí; son las más críticas), ventanas de escape destacables x 11,5–12,1, escotilla de techo S_TECHO; (2) volumen envolvente estanco a la intemperie de casilla/timonera para los brazos adrizantes (casillaje cerrado z 2,95–4,95, x 7,5–13) y área lateral proyectada sobre la flotación con su centroide vertical (para el momento de viento de K7); (3) **ubicación del dispositivo articulado de hombre al agua** y de las zonas de embarco lateral; (4) confirmar que se acepta limitar a ≤ 4 prácticos simultáneos en el borde y K9 ≤ 5°. **Revisión que pido (C1.2.4):** supuestos de personas, que el centro de las butacas coincida con tu arreglo, y que el consumo alternado sea operativamente aceptable.
**Revisé de A3 antes de apoyarme:** `condiciones_carga_c04_A3.csv` (A3-118) tiene KMt 4,51 y GM 2,73 en plena carga: coincide con mi GMt con asiento 2,733 (v13), pero su columna `asiento_cm_(+proa)` tiene signo opuesto al mío y T/LCG de plena difieren 0,016 m (su KG 1,780 vs 1,787; LCG 8,206 vs 8,193): probablemente aún arrastra el corrimiento duplicado. Pedido: regenerar con el JSON actual y comparar con `c1_condiciones_resumen.csv`.
**Para Agente 2:** (i) HSC Code 2000 Anexo 8 (texto IMO) y cap. 2 parte B/2.6 (daños) ; (ii) Ord. 1/16 Ag. 2 1.2.2 y Ag. 1 3.4 (condiciones mínimas); (iii) climatología de Bahía Blanca (T aire mínima, T mar) para el engelamiento; (iv) definición de "pasajero" y "buque de pasaje" de la 1/16 (¿8 prácticos son pasajeros?).
**Autocrítica:** (1) mi primera corrida reprodujo el doble corrimiento de v13 (LCG 8,209) y lo detecté al validar contra el CSV (corregido). (2) El criterio K3 mezcla dos normas: el 25° de la 1/16-IS es más severo que el 15° del HSC; lo dejé rigiendo para no relajar sin fuente completa.

---
# ETAPA C1 – Ronda 2 (A4-101 en adelante). Motor propio: `calculos/agente4/c1_motor/` (`motor.py`, `c1_geom.py`, `c1_crit.py`, `c1_run.py`, `c1_tablas.py`, `c1_revision_a3.py`, `c1_impacto_a3.py`, `validacion.py`, `c1_graficos.py`); salidas en `c1_motor/salida/`. Reproducir: `cd calculos/agente4/c1_motor && python3 -I validacion.py && python3 -I c1_run.py && python3 -I c1_tablas.py` (~2 min, 4 núcleos).

## A4-101 | Debate con Agente 3: revisión y recálculo de A3-121…126 — estado: **A4 ratifica (con las condiciones marcadas); "acordada con Agente 3" cuando A3 confirme las condiciones**
Recalculé con mi motor (no con el de A3) cada cifra verificable (`salida/revision_a3.txt`):
| A3 | Qué revisé | Mi cifra | Veredicto |
|---|---|---|---|
| 121 | 0,85 D = 2,0825; popa x −0,077; roda x 20,313; L85; 0,96 L85 | 20,390 m; 19,574 m (idénticos) | **ratifico** |
| 121 | ∇(0,85 D) y Cb | 130,14 m³ (A3 129,9: +0,2 %, por el voladizo de popa x < 0 y el motor); Cb 0,523 (L 19,913) / 0,532 (0,96 L85) vs 0,522 / 0,531 | **ratifico** (dif 0,001) |
| 121 | V a cubierta; GT = K1·V | V casco 181,1 m³ (A3 180,6); GT 44,4 (sin casilla) / 55,6 (con casilla) vs 44-55 | **ratifico GT 44-55 [NV: fórmula del Convenio 1969 fuera de fuentes]. RETIRO mi "GT ≈ 100 [EST]" de A4-98 (era ~2× el real).** El HSC aplica por definición de velocidad (A4-98 (1)), no por GT; el GT solo afecta a 29/71 (umbral 50 NV) y a la postura de C1.1.6 (no se apoya en GT) |
| 122 | fb(Ppr) ≥ 75 Lw + 230 = 1 692,5 mm; disponible C1/C2/C5/C7/C4 | 2 135 / 2 144 / 2 089 / 2 109 / 2 115 mm (1,23-1,27×); Tpr máx 1,3575 m; T medio máx 1,3945 m ⇒ Δ casco 69,5 t (A3 ≈ 69) | **ratifico** |
| 123 | Fórmulas de transposición (T_pr = d_a + 1,21875 (d_f − d_a); d_f = T_pp − 0,82051 t); geometría de la roda/pantoque | 16/19,5 = 0,82051 ✓; 19,5/16 = 1,21875 ✓; marcas a x 16,0 sobre el costado con pantoque a 0,816 m (calado local 0,93 m) ✓ | **ratifico** el método; **objeto** el uso de la 1.ª corrección de asiento (abajo) |
| 123 | Δ_tab(T) + 100·t·TPC·(Lw/2 − LCF)/Lw vs Δ exacto | **C1: 32,411 + 0,481 = 32,893 vs 32,908 t (−0,05 %); C5: −0,10 %** (A3: +0,18 %) | La diferencia de +0,18 % **no es del método sino del equilibrio de C0** (ver A4-102 (b): `T3.equilibrio` integra con n = 121 estaciones). Propongo para el cuadernillo la **tabla Δ–LCG → T, Tpp, Tpr exacta** (`calados_delta_lcg.csv`) en lugar de la corrección de 1.er orden |
| 124 | Casco moldeado = `resumen_c03.txt`; forro 6 mm [EST] = S·t = 0,49 m³ (+1,46 % ∇) ; apéndices 0,12 m³ [EST ±50 %] | S·t/∇ = 1,46 % ✓; con forro + apéndices el calado baja **0,80-0,82 cm** (C1/C5) y **KN cambia ≤ +0,19 %** (GZ +0,0010 m a 30°) | **ratifico**: el motor es del casco **moldeado**; las tablas dan una columna "Δ con forro y apéndices" (+1,46 % V + 0,12 m³). No entra al GZ (efecto < 0,2 %, favorable). Rotulado [EST] |
| 124 | Variantes A (casco a cubierta) / B (+casilla 44,0 m³) | A y B **coinciden hasta φ ≈ 70°** (la casilla, de semiancho 1,6 m, recién se sumerge a esa escora); GZ(80°) A 0,284 / B 0,286 m (C1) | **acepto las dos**; **rige A** (cota inferior); B es informativa. Ninguno de K1–K9 depende de la casilla |
| 124 | Área lateral para viento (plena): 48,7 m², centroide 1,51 m s/flotación (Z = 1,99 m) | casco 33,50 m² (z 1,80) + casilla 13,85 (3,79) + mástil 1,0 (6,2) = **48,3 m², Z = 1,99 m** (−0,8 %); C5 49,1 m²; C7 49,5 m² | **ratifico** |
| 125 | Tabla de aberturas y clases; brazolas ≥ 450 mm | Mis ángulos (trim libre, volumen y LCG constantes, C1) vs A3 (asiento fijo +0,217°): borde de cubierta **32,3° vs 33,2°**; S_LAT 80,3° vs 84,5°; ESC_MOT 72,7° vs 69,9°; llenado/venteo de combustible **52,5° vs 47,9°** | **ratifico** clases y cotas. **Los ángulos oficiales son los del motor** (`inundacion.csv`: 26 aberturas × 18 condiciones); difieren ≤ 4,6° por el asiento libre; no cambia ninguna conclusión |
| 126 | R1-R4 | ver abajo | R1 ratifico; R2 **ratifico la necesidad y objeto el dimensionado**; R3-R4 sin objeción |
**Respuestas a A3 (ronda 1):** (i) GT: hecho (arriba). (ii) Sí, las dos variantes (rige A). (iii) La corrección de forro no entra al GZ ni a los valores canónicos de C0; va en una columna aparte [EST]. (iv) Reproducido: ver fila A3-123. (v) Anotado: espero tu `condiciones_carga_c04_A3.csv` regenerado (solo para comparar; mis condiciones están en `c1_salida/c1_condiciones_resumen.csv`). (vi) **El punto de inundación base es doble y no se elige uno**: (1) el **borde de cubierta** (32,1-34,0°) solo entra como "ángulo de inmersión del borde" de K7 (φ0 ≤ 80 % de ese ángulo = 25,7-27,2°; no limita porque φ0 ≤ 16°); (2) θf de K5/K6/K7 = abertura **no estanca** más baja = **llenado/venteo de combustible propuesto (52,5-59,0°)**, que no acota K5/K6 (> 40°) ni K7 (> 50°). Los hongos del AG v13 (> 90°) y las puertas/ventanas estancas (80,0-84,5°) no mandan.
**Impacto en pesos/centros de los cambios de arreglo (R1, R2) — `c1_impacto_a3.py`, masas [EST] (orden de magnitud):** R1 (hongos +0,15 m ×4): 1,9 kg ⇒ ΔKG +0,2 mm. R2: conductos de las tomas E3 (2 × 0,10 m², 2 m, Al 3 mm + rejillas) **57 kg a (7,5; 0; 3,75)**, llenado/venteo de combustible 12 kg a x 3,8, venteos TAD/TAN/TAG 8 kg a x 11,8; **total 0,177 t** (0,6 % de Δ; A3 estimó < 0,02 t: subestima ~9×) ⇒ **C1: ΔKG +10,3 mm, ΔLCG −1,6 mm, T +0,23 cm, asiento −0,02 cm; C5: ΔKG +11,2 mm, ΔLCG −4,8 mm, T +0,25 cm, asiento +0,04 cm; ΔGM = −ΔKG**. Si las tomas se dimensionan por calor (0,40 m² c/u, ver abajo): 0,218 t, ΔKG +12,7/+13,8 mm. **Efecto en K1–K9: nulo** (GM 2,2-2,7 m, margen de K7 0,2 m·rad). El margen de diseño de 2,862 t (15 %) y el rubro HVAC (0,35 t, x 8,5) los absorben: **no se modifica Δ ni la tabla canónica C0 v13**; sí hay que agregar los ítems al arreglo cuando A3 los defina.
**Objeción al dimensionado de R2 (tomas de aire de E3):** 0,10 m² por motor corresponde **solo al aire de combustión** (551 kW × ~6 kg/kWh ≈ 0,9 kg/s ≈ 0,75 m³/s a 8 m/s, como calculó A3). La ventilación de la sala (calor radiado ≈ 3-5 % de la potencia de combustible ≈ 40-70 kW por motor; ΔT 15 K ⇒ ~2,5-3,5 m³/s por motor) es **3-5× mayor**: a 6-8 m/s darían 0,4-0,6 m² por motor, que **no entran** en la ranura |y| 0,5-0,9 propuesta. **Orden de magnitud [EST ±50 %; ISO 8861 y ficha del motor NV]**: no es un dato de diseño; pido a A2 la ficha de los motores (calor radiado, aire de combustión) y ISO 8861, y a A3 que re-estudie la ubicación (p. ej. dos tomas laterales en los costados de la casilla a z ≥ 3,55 m, que no cambian θf: > 80°).
**Estado de los desacuerdos:** ninguno que elevar. Condiciones para pasar a "acordada con A3": (1) A3 acepta que los ángulos de inundación oficiales son los del motor; (2) A3 define el dimensionado de las tomas con datos del motor; (3) A3 usa n ≥ 481 estaciones en `c04_cierre_trim.equilibrio` si lo vuelve a usar (hoy n = 121: error de LCB +1,6 cm y de asiento 0,6 cm, A4-102 (b)).
**`cierre_v13.py` (es mío): corregido el doble corrimiento de fondeo.** El `arreglo_general.json` ya trae el grupo en x 14,654 (A3-118); `cierre()` parte ahora siempre de la posición original (`X_FIJO` = 12,5, 0,25 t de defensas fijas + 0,4 t móviles a x 16,0). Regenerado: plena LCG 8,193 / GMt 2,733, salida 8,181 / 2,717, llegada 8,684 / 2,322 (= A4-95; control v12: LCG 8,257). **A3: tu `condiciones_carga_c04_A3.csv` y cualquier script que reaplique el corrimiento sobre el JSON actual tiene el mismo problema** (aviso, no edito tu archivo).

## A4-102 | C1.3.1 Motor de estabilidad propio — estado: **propuesta (A3 revisa el método)**
**Método** (`motor.py`): del `casco.py` de A3 (solo lectura) tomo la polilínea de cada sección (quilla–pantoque–trancanil–centro de cubierta, simétrica); para cada (T, asiento, escora) recorto las 1 601 secciones (x −0,11…20,89 m) con el semiplano sumergido y el plano del espejo (Sutherland-Hodgman vectorizado), integro área y momentos por Simpson ⇒ V, LCB, TCB, VCB. Hidrostáticas de plano: semimanga yw = ½ dA/dT por diferencias finitas por estación (Awp, LCF, I_T, I_L, BM, KM, TPC, MTC). **Libre trimado:** Newton 2×2 sobre (T, θ) con V = Δ/ρ y LCB = LCG a cada escora (continuación); si |θ| > 5° (escoras > ~70°, solución sin sentido físico) se fija θ = ±5° y solo se resuelve T (bandera `acotado`; irrelevante para los criterios, que usan ≤ 50°). KN = yB cos φ + zB sin φ; GZ = KN − KGv sin φ − TCG cos φ, KGv = KG + ΣρiT/Δ (superficie libre como KG virtual, F29 3.1.2). Plano en ejes del casco con normal n = (sin θ, −cos θ sin φ, cos θ cos φ) (sin singularidad en 90°). No hay regresiones: toda cifra sale de geometría; **sin R² que informar**.
**Validación (`salida/validacion.txt`):**
| Prueba | Resultado |
|---|---|
| (a) Hidrostáticas vs `casco.hidrostaticas` (T 0,5-1,3 m; asiento −0,5…+0,5°) | V ≤ 0,03 %, LCB ≤ 0,03 %, KB ≤ 0,011 %, KMt ≤ 0,12 %, Awp ≤ 0,16 %, KML ≤ 0,39 % (extremos T 0,5 y 1,3; en T 0,98: ≤ 0,005 %) |
| (b) Convergencia de malla (T 0,9517, 0,215°) | V 32,1505 / LCB 8,17729 con n = 3 201; n = 1 601: 32,1511 / 8,17713 (≤ 0,002 %). **`casco.volumen` con n = 121 (el de `T3.equilibrio`, C0 v13): V −0,19 %, LCB +1,6 cm** |
| (c1) Caja 10×4×3, T 1,0, KG 1,4: GZ vs fórmula de costados verticales (φ ≤ 25°) | dif ≤ 5·10⁻¹⁴ m; a 35-90° (cubierta/fondo) vs integración por trama de puntos independiente: ≤ 0,0006 m (resolución de la trama) |
| (c2) Cuña (V, k = 1,5): KN vs triángulo sumergido analítico (0-50°) | dif ≤ 2·10⁻¹² m |
| (c3) Trimado libre de caja (δ = 0,05-0,20 m) | θ idéntico a atan(12 T δ/L²) (6 cifras) |
| (e) Simetría KN(+20°) = −KN(−20°) | suma 2·10⁻¹⁶ |
| (f) Con escora 10/30/50° vs `casco.volumen` (otra implementación del corte, n = 801, mismo plano y rango x ≥ 0) | V, LCB, TCB, VCB ≤ 0,003 %; con el voladizo de popa (x −0,11…0), que el motor sí incluye, V +0,10-0,22 % a 30-50° (físico) |
**Contra C0 v13** (C1 plena / C5 llegada; `c1_run.txt`): T 0,9517 / 0,9165 vs 0,9519 / 0,9167 m (−0,02 %); KMt con asiento 4,509 / 4,154 vs 4,520 / 4,160 (−0,24 / −0,14 %); **GMc 2,722 / 2,310 vs 2,733 / 2,316 (−0,40 / −0,26 %)**; todas las 18 condiciones dentro de ±0,5 % en T, KMt y GM (**cumple ±1 %**). **Asiento:** 6,7 cm / −9,3 cm vs 7,3 / −8,9 cm de C0: la diferencia (≈ 0,6 cm = 0,02°) **es el error de cuadratura de `T3.equilibrio` (n = 121)**, no del motor (convergencia (b)); no cambia ningún cumplimiento (≤ 0,5°) ni la tabla canónica A4-95, que **queda vigente**; se agrega la nota "asiento C0 v13 sobrestimado ~0,6 cm por malla de 121 estaciones".
**Resultado clave:** GZ(1°)/sin 1° = 2,716 vs GMc 2,722 (C1): la pendiente inicial de la curva coincide con KMt − KGv (0,2 %).

## A4-103 | C1.3.3-C1.3.4 Criterios K1–K9 por condición (exigido vs obtenido) — estado: **propuesta (A3 revisa; criterio alternativo: aprobación de la Prefectura [NV])**
Variante A (rige), KG virtual con superficie libre, trim libre, GZ simétrico (TCG = 0 salvo en K7 donde se resta |TCG| cos φ, lado desfavorable y K9). 1° de paso (`gz_curvas.csv`). Exigidos: K1 ≥ 0,15 m; K2 ≥ 0,20 m; K3 ≥ 25° (1/16-IS; HSC 15°); K4 ≥ 0,055 m·rad; K5 ≥ 0,030; K6 ≥ 0,090; K7 φ0 ≤ min(16°, 0,8 θcub) y b ≥ a (P 504 Pa, φ1 15° HSC A8 1.1); K8 θf ≥ 40°; K9 ≤ 5° y borde no sumergido.
| Cond | Δ t | KGv m | GMc m | GZ30 m | φ(GZmax)° (GZmax m) | A0-30 | A30-40 | A0-40 m·rad | K7 φ0°; b/a | θcub° | θf° | K9 escora° |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L0 | 27,112 | 1,788 | 2,333 | 0,750 | 47 (0,964) | 0,2336 | 0,1468 | 0,3804 | 4,6; 3,08 | 34,0 | 59,0 | – |
| **C1** | 32,908 | 1,787 | 2,722 | 0,756 | 45 (0,931) | 0,2399 | 0,1467 | 0,3866 | 3,4; 3,51 | 32,3 | 52,5 | – |
| C2 | 32,484 | 1,802 | 2,706 | 0,750 | 45 (0,925) | 0,2383 | 0,1455 | 0,3838 | 3,5; 3,44 | 32,4 | 52,7 | – |
| C3 | 31,724 | 1,756 | 2,753 | 0,776 | 46 (0,966) | 0,2456 | 0,1508 | 0,3965 | 3,5; 3,49 | 32,8 | 53,2 | – |
| C4 | 30,655 | 1,824 | 2,490 | 0,732 | 46 (0,914) | 0,2311 | 0,1426 | 0,3737 | 3,9; 3,27 | 32,8 | 55,3 | – |
| **C5** | 29,235 | 1,844 | 2,310 | 0,715 | 46 (0,901) | 0,2241 | 0,1396 | 0,3637 | 4,4; 3,13 | 33,1 | 57,5 | – |
| C6 | 28,475 | 1,793 | 2,351 | 0,743 | 46 (0,945) | 0,2316 | 0,1452 | 0,3768 | 4,4; 3,19 | 33,4 | 58,0 | – |
| C7 | 27,642 | 1,818 | 2,272 | 0,730 | 46 (0,932) | 0,2273 | 0,1428 | 0,3701 | 4,7; 3,06 | 33,7 | 59,0 | – |
| C8 (SL máx.) | 32,372 | 1,815 | 2,658 | 0,742 | 45 (0,915) | 0,2357 | 0,1440 | 0,3796 | 3,5; 3,40 | 32,4 | 53,0 | – |
| E1-C1 / E2 / E3 | 32,908 | 1,786-1,783 | 2,713 / 2,681 / 2,645 | 0,756-0,753 | 45 | 0,2397-0,2378 | 0,1467-0,1462 | 0,3863-0,3840 | n/a | 32,2-32,1 | 52,5-53,1 | 0,36 / 0,70 / 1,25 |
| E1-C5 / E2 / E3 | 29,235 | 1,843-1,839 | 2,302 / 2,269 / 2,235 | 0,715-0,711 | 46 | 0,2238-0,2214 | 0,1396-0,1389 | 0,3634-0,3604 | n/a | 33,1-33,0 | 57,5-58,2 | 0,34 / 0,80 / **1,53** |
| E4-C5 (popa) | 29,235 | 1,840 | 2,363 | 0,721 | 46 (0,909) | 0,2267 | 0,1408 | 0,3675 | n/a | 33,2 | 57,0 | 0,84 |
| H1-C5 | 29,355 | 1,850 | 2,319 | 0,713 | 46 (0,897) | 0,2237 | 0,1391 | 0,3629 | n/a | 33,1 | 57,3 | 0,39 |
(I1 informativa, combustible 100 %/10 %: GMc 2,530, K9 = 3,03° ≤ 5° pero consumo alternado obligatorio. Criterios completos "exigido / obtenido / margen / cumple" por condición y variante: `criterios_condiciones.txt/.csv` (288 filas, **0 incumplimientos**).)
**Márgenes mínimos (variante A, 17 condiciones):** K1 2,235 m (E3-C5; 15× lo exigido); K2 0,711 m (3,6×); K3 45° (exigido 25°); K4 0,2214 m·rad (4,0×); K5 0,1389 (4,6×); K6 0,3604 (4,0×); K7 b/a ≥ 3,06 (C7) y φ0 ≤ 4,7° (límite 16°); K8 θf ≥ 52,5° (exigido 40°); K9 ≤ 1,53° (exigido 5°; borde de cubierta se sumerge a 32-33°). **Todas las condiciones cumplen todos los criterios; no hay ninguna que requiera cambio de arreglo por estabilidad.** La peor por margen relativo: **E3-C5** (K1, K2, K4-K6, K9) y **C7** (K7); la de menor GZ de grandes ángulos: C5/C7 (GZmax 0,90 m).
**K7 — sensibilidad (honestidad sobre la incertidumbre):** el ángulo de balance φ1 = 15° es el del HSC A8 1.1 (sin datos de ensayo); el IS 2.3 con tablas queda fuera de rango (A4-98). Reconstruyendo la fórmula del IS con valores genéricos (k 0,7; X1 ≈ 0,8; X2 ≈ 0,78; r ≤ 1; s ≈ 0,1) da ≈ 15° también [orden de magnitud, tablas NV]. **b/a = 1 recién para φ1 = 33,0° (C1), 30,5° (C5), 30,1° (C7)**: la verificación resiste un balance 2× el adoptado. Con φ1 = 25°: b/a 1,54 / 1,37 / 1,34.
**Sensibilidades (todas no cambian conclusiones):** KG +0,20 m (A4-99) ⇒ GM ≥ 2,0 m; KN cambia ≤ 0,19 % por forro/apéndices; KN a 30° / 40° varía 0,05 / 0,06 m (3 %) entre LCG 8,0 y 9,2 m (`c1_tablas.txt` [7]): por eso las condiciones usan su LCG exacto y no la tabla cruzada.
**Variante B (con casilla):** idéntica a A hasta ~70°; criterios iguales; informativa.

## A4-104 | C1.3.2 Tablas, KN y KG crítico — estado: **propuesta**
(1) **Hidrostáticas** `hidrostaticas_motor.csv` (T 0,50-1,30 m paso 0,05; asiento −0,5, −0,25, 0, +0,25, +0,5°; columnas V, Δ mar/dulce, Δ con forro y apéndices [EST], LCB, KB, Awp, LCF, I_T, BMt, KMt, KML, TPC, MTC, Tpp, Tpr). Valores a asiento 0 (ρ 1,025): T 0,95 m → Δ 32,29 t, KMt 4,386, TPC 0,745 t/cm, MTC 0,852 t·m/cm; T 1,00 → 36,09 t, KMt 4,471; **KMt máximo 4,48 m en T ≈ 1,05 m** (pantoque/cubierta); T 1,30 → 60,76 t. (2) **Calados con trim libre** para Δ 26-34 t y LCG 8,0-8,8 m: `calados_delta_lcg.csv` (T a Lw/2, Tpp, Tpr, asiento, KMt). (3) **Curvas cruzadas KN 0-90°** (paso 2,5°; Δ 24-69 t; trim libre; LCG = LCB adrizado con asiento 0): `kn_cruzadas.csv`, `gz_kn.png`; p. ej. Δ 30 t: KN 0,368 / 0,682 / 0,953 / 1,197 / 1,646 / 2,067 (5/10/15/20/30/40°). Para las condiciones se usa el GZ directo (LCG exacto), no la tabla.
(4) **KG crítico por desplazamiento** (KG virtual máx. que cumple cada criterio, por bisección; `kg_critico.csv`, `kg_critico.png`): K1 ≈ 3,9-4,3 m; K2 ≈ 2,88-2,92; K3 ≈ 2,87-2,97; K4 ≈ 3,03-3,05; K5 ≈ 2,93-2,99; K6 ≈ 3,02-3,06; **K7 rige: 2,42 (Δ 24 t) – 2,49 (27) – 2,53 (29) – 2,58 (32) – 2,60 (34) – 2,63 (36 t) – 2,78 (55 t)**. Operativas: KGv 1,756-1,850 m ⇒ **margen ≥ 0,64 m en Δ 27 t y ≥ 0,74 m en Δ 33 t respecto del KGv máximo operativo 1,85 m** (el KG puede subir 35-40 % antes de incumplir K7). Con φ1 = 25°, K7 conserva b/a ≥ 1,34 en C1/C5/C7 a su KG de diseño. KG real máx. = KGv máx − ΣρiT/Δ (≤ 0,019 m).
(5) **Calado límite por estabilidad (C1.3.5, propuesta para A3 `T_est`):** con KG 1,85 m todo se cumple hasta **Δ 55 t (T medio 1,23 m; θf 40,1°)**; a 60 t (T 1,29 m) θf cae a 12,9°: limita **el llenado/venteo de combustible propuesto (y ±2,7; z 2,93)** y no la estabilidad de forma (K7 KGmax 2,78 m a 55 t). T_LL provisional 1,10 m de A3 (Δ ≈ 44 t) **cumple con margen** (θf ≈ 46°). Si el venteo se sube o se lleva hacia crujía (p. ej. a la pared de la casilla, θf > 80°), T_est queda fijado por la regla de proa (1,39 m) y por el borde de cubierta (θcub 21° a 69 t).

## A4-105 | Lo que no cumple / requiere cambios de arreglo: PROPUESTAS a A3 y a la alumna (**NO aplicadas**; todas requieren reapertura por A4-95) — estado: **propuesta**
**Estabilidad: ningún criterio K1–K9 incumple en ninguna condición; no pido cambio de arreglo por estabilidad.** Lo que sí queda abierto:
**Para A3 (arreglo):** (1) **R1 hongos 0,30 → 0,45 m**: ratifico (+1,9 kg, ΔKG +0,2 mm). (2) **R2 tomas de aire de E3**: ratifico que deben definirse en la casilla (4.4.1), pero con **área a recalcular por calor, no solo combustión** (0,4-0,6 m² por motor, orden de magnitud [EST]); ≈ +0,10 t (conductos de 0,40 m²), ΔKG ≈ +6 mm. (3) **Llenado/venteo de combustible**: definir (x, y, z, brazola ≥ 0,45 m) — es el punto no estanco más bajo (52,5°); **se recomienda llevarlo a ≤ 2,0 m de crujía o a la casilla** (θf > 60° y T_est liberado), sin costo de masa (12 kg). (4) **Escape de gases**: cota inferior z ≥ 1,5 m con antirretorno (inundación > 90° en el motor; la cota no limita); masa del silenciador/tubos a verificar en C5. (5) **Venteos TAD/TAN/TAG por los hongos**: ratifico (8 kg). (6) **Dispositivo de hombre al agua:** sigo necesitando su (x, y, z, alcance): H1 usa y 3,2 m / z 3,3 / x 3,0 [EST] y da 0,39° (K9); aun con el doble de momento sería < 1°. (7) **Zonas de embarco lateral:** sin objeción a ≤ 4 prácticos simultáneos por banda (E2: 0,8°, K9 5°); E3 (8+1 en el borde) da 1,53° y también cumple: **se puede relajar a "8 en una banda" si A3/la alumna lo prefieren** (decisión operativa).
**Para la alumna / cátedra [NV]:** (a) aprobación por la Prefectura del criterio alternativo (Ord. 1/16 Ag. 2 1.2.2, L < 24 m) — texto original HSC Anexo 8 1.1-1.3 a verificar (F35 lo marca); (b) φ1 = 15° (HSC) vs IS 2.3 (fuera de rango): resiste hasta 30-33°; (c) K9 (5°) es criterio propio [EST A4]; (d) ¿los 8 prácticos son "pasajeros"? (afecta HSC "passenger craft" > 12 pasajeros, 29/71 y compartimentado de C1.1.6; **con GT 44-55 y 11 personas no se apoya nada en GT**); (e) Ord. 5/03: fórmula FB_geom y definición de L (LL'66: 19,913 m) para el francobordo mínimo [NV]; (f) marcas de calado a x 16,0 en el costado (desvío de 29/71 por la geometría de la roda).
**Pedidos al Agente 2:** ficha del motor (calor radiado y aire de combustión de 551 kW), ISO 8861 (ventilación de sala de máquinas), HSC Anexo 8 1.1-1.3 y Parte B/2.6 (texto IMO), IS Code 2.3 tablas k/X1/X2/s (solo para referencia), Convenio de Arqueo 1969 (K1, V), Ord. 5/03 Ap. I 2.3 y 2.4.2.

## A4-106 | Debate con Agente 3 (C1 ronda 2) y autocrítica
**Debate (ronda 2; A3-121…126):** ratifico A3-121, 122, 124, 125 y 126 R1/R3/R4; A3-123 el método (no la 1.ª corrección de asiento); A3-126 R2 con objeción de dimensionado (arriba). **Sin desacuerdos a elevar.** Pido a A3: (1) confirmar que los ángulos de inundación oficiales son los del motor; (2) ubicar llenado/venteo de combustible y dispositivo de hombre al agua; (3) revisar mi motor (método A4-102 y `validacion.py`) y mis condiciones C1–C8/E/H (A4-99; supuesto de personas); (4) re-estudiar el área de las tomas de E3 con la ficha del motor. Un cambio de A3 que mueva pesos, centros, potencia o tanques requiere revisión de A4 (impacto cuantificado arriba).
**Autocrítica:** (1) "GT ≈ 100" (A4-98) era un error de ~2×: retirado; no se había apoyado ninguna decisión en él. (2) El asiento de C0 v13 (7,3 cm) estaba sobrestimado ~0,6 cm por la malla de 121 estaciones de `T3.equilibrio`, que yo mismo usé en `cierre_v13.py`/`c1_condiciones.py` sin chequear convergencia: lo detecta el motor nuevo; no cambia ningún cumplimiento. (3) `cierre_v13.py` aplicaba el corrimiento de fondeo dos veces con el JSON actual: corregido (A4-101). (4) El balance φ1 = 15° y el criterio K9 de 5° son supuestos [EST/HSC simplificado]: se informó su sensibilidad. (5) Las masas de R1/R2 son [EST] (orden de magnitud). (6) No se usó ninguna regresión (regla R² ≥ 0,8: n/a).

---
# ETAPA C1 – Ronda 3 (A4-107 en adelante): cuadernillo como manual de usuario de la tripulacion (pedido de Ana). Scripts: `calculos/agente4/c1_cond_final.py`, `c1_inclinacion.py` (salidas en `c1_salida/c1_cond_final.txt`, `c1_inclinacion.txt`, `c1_inclinacion_estados.csv`; ~40 s c/u; `python3 -I`). Sin regresiones (R² n/a): todo sale del motor propio (A4-102) o de aritmetica; los errores de instrumentos son supuestos [EST] rotulados.

## A4-107 | C1.1.6 / condiciones: ¿los practicos cuentan como pasajeros? (analisis INDEPENDIENTE; A3 hace el suyo y se contrastan) — estado: **propuesta (A3 contrasta)**
**Fuentes leidas:** `contexto/texto/Ordenanza_4-17_PNA_Practicaje.txt` (texto local completo, ver 1.2, 1.3, 2.3, 2.4, 2.5, 4.4) y `fuentes/F38` (1/16, 5/03, HSC: V-extracto de A2), F29, F35.
| Punto | Texto | Lectura |
|---|---|---|
| 4-17 2.3 | "Personal calificado: **profesionales dedicados al asesoramiento a bordo de rutas de navegación**, personal terrestre y embarcado de la Marina Mercante, ... autoridades ..., agentes maritimos, ... y otras personas vinculadas con el quehacer navegatorio" | el practico es, por definicion, el "profesional dedicado al asesoramiento a bordo de rutas de navegacion" |
| 4-17 2.4 | "Pasajero: es toda persona que **no sea miembro de la tripulacion ni personal calificado**" | **el practico NO es pasajero** (norma especifica de este servicio) |
| 4-17 1.3 | mas de 12 personas "como personal calificado": estudio particular | la propia ordenanza los cuenta como categoria aparte; 8 + 3 = 11 ≤ 12 |
| 4-17 2.5 | los servicios complementarios (p. ej. transporte de pasajeros) **no pueden ser simultaneos** con el transporte de personal calificado | nunca van pasajeros reales junto con los practicos |
| 4-17 1.2 | las embarcaciones "cumpliran con la reglamentacion vigente que le sea de aplicacion **como embarcacion de pasajeros**" | zona gris: obliga a aplicar lo de pasaje en lo que corresponda por tamano/zona; no redefine "pasajero" |
| 1/16 Ag.1 2.1/2.2 (F38, V-extracto), 5/03 5.14, HSC 1.4.46-47 | "buque de pasaje": > 12 pasajeros; pasajero = quien no es tripulante ni "persona empleada u ocupada a bordo en cualquier cometido relacionado con las actividades del buque" | para esta lancha, cuyo servicio **es** el practicaje, el practico encaja en la exclusion (cometido relacionado con la actividad), pero la lectura es interpretativa |
**Conclusion tecnica A4 (independiente):** (1) **Por 4-17 2.3-2.4 los practicos NO son pasajeros** (confianza media-alta; texto local verificado). (2) **Aun si lo fueran, la lancha no es "buque/nave de pasaje"**: el umbral es **> 12 pasajeros** (1/16 2.1, 5/03 5.14, HSC 1.4.47 [V-extracto]) y hay 8 (11 personas con la tripulacion, ≤ 12). Por lo tanto 1/16 3.3.3 ("Buques de Pasaje") y el HSC "passenger craft" no se activan por numero [NV: texto 1/16 3.3.3 no leido; no se descarta que 4-17 1.2 lo traiga igual]. (3) **No se puede cerrar al 100 % sin la 1/16 original ni la opinion de la PNA** (4-17 1.2 es ambiguo) => por pedido de Ana se adopta **el supuesto conservador "los 8 practicos SON pasajeros"** y queda **rotulado como supuesto** en el cuadernillo y en el informe.
**Consecuencias del supuesto (todas cuantificadas, ninguna cambia el arreglo):** (a) peso: 95 kg/practico con equipo [A4-01, acordada] ≥ 75 kg de pasajero tipico [F39, ejemplo]: ya conservador; (b) **criterio de aglomeracion** (`c1_cond_final.py` B): las 11 personas juntas en el borde de estribor (8 en proa x 14-16,4 + 3 en popa): **C1: escora 1,68°; C5: 2,09°** (GZ completo del motor; lineal 1,67/2,08°) vs referencia **10°** [NV: ejemplo F39; 1/16 3.3.3 y IS Code no leidos] y borde de cubierta sumergido recien a 32-33°: **cumple con margen 5×**; (c) el set de condiciones (A4-108) ya incluye todas las combinaciones con y sin practicos, de modo que **no se agregan condiciones** por este supuesto; (d) avería/compartimentado (C1.1.6): no se apoya en "pasajeros" ni en GT (A4-101); sin cambio; (e) si finalmente son pasajeros, 4-17 8 equipara inspecciones de todos modos.
**Pedido a A2/alumna:** Ord. 1/16 Ag.1 2.2 y 3.3.3 (texto original), y consulta a la PNA/DPSN sobre 4-17 1.2.

## A4-108 | C1.2 Set final de condiciones de carga del cuadernillo y ejemplos de uso — estado: **propuesta (A3 revisa)**
**Reglamentarias minimas:** F29 solo confirma (extracto) que Ord. 1/16 Ag.1 **3.4.1 define condiciones minimas** para pasaje (4), carga, madera, apoyo costa afuera y pesqueros, **sin una especifica para lanchas de practico** [NV]. Por analogia con buques de pasaje (conocimiento general IS Code Parte B 3.5, **NV: texto no leido**) adopto las 4: (a) salida con todos los pasajeros y 100 % consumibles = **C2**; (b) llegada con todos los pasajeros y 10 % = **C5**; (c) salida sin pasajeros, 100 % = **C3**; (d) llegada sin pasajeros, 10 % = **C6**. Criterios K1-K9 (A4-103) en todas: **cumplen 8/8**. Todas las condiciones de la tabla de A4-99 se recalcularon con el motor (A4-103); GM corregido por SL, KG virtual.
| Id | Condicion | Delta t | KGv m | GM m | Escora ° | T m | Asiento cm (− proa) | θ borde ° | Tipo | Ejemplo de uso para la tripulacion |
|---|---|---|---|---|---|---|---|---|---|---|
| C2 | Salida con 8 practicos + 3 trip., consumibles 100 % | 32,484 | 1,802 | 2,717 | +0,11 | 0,946 | +8,0 | 32,4 | REGL. (a) [NV] | "Zarpo con todo lleno y los 8 practicos: comparo mi planilla con esta hoja" |
| C1 | Plena carga de diseño (+ residuos 100 %) | 32,908 | 1,787 | 2,733 | +0,15 | 0,952 | +7,3 | 32,3 | PROPIA: envolvente de Δ máx. | Mayor calado/menor francobordo posible; no superar |
| C5 | Llegada con 8 + 3, consumibles 10 % | 29,235 | 1,844 | 2,317 | +0,06 | 0,917 | −8,9 | 33,1 | REGL. (b) [NV]; **menor GM de las operativas normales** | "Vuelvo con poco combustible y todos a bordo" |
| C3 | Salida solo tripulación, 100 % | 31,724 | 1,756 | 2,764 | +0,11 | 0,934 | +9,3 | 32,8 | REGL. (c) [NV] | "Salgo a buscar a los prácticos" |
| C6 | Llegada solo tripulación, 10 % | 28,475 | 1,793 | 2,357 | +0,06 | 0,905 | −7,8 | 33,4 | REGL. (d) [NV] | "Vuelvo vacía" |
| C4 | Media carga (11 pers., 50 %) | 30,655 | 1,824 | 2,499 | +0,08 | 0,930 | −1,1 | 32,8 | PROPIA (4-17 4.3.1.2: francobordo a media carga) | Condición intermedia de navegación |
| C7 | Ligera: rosca + 3 trip. + equipos, tanques vacíos | 27,642 | 1,818 | 2,281 | 0,00 | 0,894 | −9,2 | 33,7 | PROPIA: Δ mínimo | Astillero / varada / sin combustible |
| E2-C1 / E2-C5 | Embarco por el costado: 4 prácticos esperando en el borde de proa | 32,908 / 29,235 | 1,785 / 1,841 | 2,691 / 2,277 | +0,70 / +0,79 | 0,955 / 0,919 | +4,6 / −11,8 | 32,2 / 33,0 | PROPIA (4-17 4.4) | "Embarcan de a 4; no más de 4 esperando en una banda" |
| E3-C5 | Embarco EXTREMO: 8 prácticos + 1 trip. en el borde | 29,235 | 1,839 | 2,243 | +1,52 | 0,921 | −14,4 | 33,0 | PROPIA: límite, no maniobra | Muestra que aun así queda estable (K9 ≤ 5°) |
| E4-C5 | Embarco por popa-costado (aberturas PE_POP), 4 prácticos | 29,235 | 1,840 | 2,370 | +0,84 | 0,914 | −5,5 | 33,2 | PROPIA (4-17 4.4.2.3) | Desembarco por popa |
| H1-C5 | Hombre al agua: 0,12 t izados en el brazo articulado (y 3,2 m, z 3,3 m [EST; A3-130 propone x 8,5 / y 3,5]) | 29,355 | 1,850 | 2,326 | +0,38 | 0,918 | −8,1 | 33,1 | PROPIA (4-17 6.1) | "Recupero a una persona por estribor: escora ≤ 0,4°" |
| AGL | Aglomeración de las 11 personas en un borde (supuesto 'pasajeros', A4-107) | 32,9 / 29,2 | – | 2,70 / 2,29 | +1,68 / +2,09 | – | – | 32,3 / 33,1 | PROPIA (supuesto) | No se opera; verifica el supuesto |
| C8 / I1 | SL máxima (envolvente) / combustible desparejo ES 100 %-BR 10 % | 32,372 / 31,232 | 1,815 / 1,806 | 2,668 / 2,538 | +0,09 / **+2,99** | – | – | 32,4 / 32,6 | C8 verificación; **I1 PROHIBIDA** | I1 es el ejemplo de "qué pasa si no alterno los tanques" |
(L0 = rosca 27,112 t, KG 1,788, LCG 8,633: referencia, no operativa.) **Mínimo GM corregido entre las operativas: E3-C5 2,235 m (motor); sin E3: C7 2,272.** Engelamiento: **no aplica en la zona (Bahía Blanca)** [NV: climatología pedida a A2, A4-98]; "izado de pesos": H1 (único izado a bordo; no hay grúa); "agua embarcada / absorción de agua": sin dato de desagües (C3/C4) [NV]. **Cada hoja de condición del cuadernillo (consigna 6 i)** lleva: pesos y (x, y, z), hidrostáticas (T, Tpp, Tpr, KMt, GM), K1-K9 exigido/obtenido y GZ. Una tabla de "uso" (columna final) se incluye en el índice de condiciones.

## A4-109 | C1.4.1, 1.4.2, 1.4.4 Prueba de inclinacion virtual (modelo A3-131) — estado: **propuesta (A3 revisa pesos/posiciones; ver observaciones)**
`c1_inclinacion.py`: la rosca L0 (C0 v13) es el "buque real" a recuperar; se simulan las lecturas con el motor (GZ completo, no tan φ lineal), se invierten como en una prueba real y se estima la precision (Monte Carlo N = 20 000, semilla fija).
**Condición de prueba (1.4.1):** rosca 27,112 t + 3 tripulantes en butacas (0,255 t) + 3 técnicos de pie en crujía en cabina (x 8,6/9,2/9,8; z 3,85 [EST]; 0,255 t) + instrumentos 0,05 t + **4 pesos de 0,687 t** (w1/w3 x 3,0 popa z 2,79; w2/w4 x 14,3 proa z 2,92; y ±2,2 m inicial). **Δ 30,420 t, LCG 8,662 m, KG 1,920 m, T(Lw/2) 0,933 m, asiento −9,4 cm (por proa), KMt 4,191, GM 2,271 m (IACS ≥ 0,20)**; calados en marcas: popa x 0 **0,886 m**, proa x 16 **0,963 m** (planos de flotación; A3-131 provisorio 0,886/0,965: coincide); Tpp 0,886 / Tpr 0,980. Sobrantes a retirar (sin pesos de prueba) 0,560 t = **2,07 %** de la rosca (≤ 4 %); faltantes 0 (se supone toda la rosca instalada, tanques vacíos y sentinas secas). **Atención:** la rosca L0 de C0 incluye el margen 15 % (2,86 t) como si fuera peso real; en una prueba real lo medido reemplaza al margen.
**Elongaciones esperadas (1.4.2)** (secuencia A3-131, 8 movimientos; GZ del motor):
| Estado | Σy m | φ ° | P1 L 4,6 cm | P2 L 3,9 cm | U L 2,8 cm |
|---|---|---|---|---|---|
| 0 inicial | 0 | −0,05 | −0,4 | −0,3 | −0,2 |
| 1 | −2,2 | −1,30 | −10,4 | −8,9 | −6,4 |
| 2 | −4,4 | −2,56 | −20,6 | −17,5 | −12,5 |
| 3 | −2,2 | −1,30 | −10,4 | −8,9 | −6,4 |
| 4 | 0 | −0,05 | −0,4 | −0,3 | −0,2 |
| 5 | +2,2 | +1,21 | +9,7 | +8,2 | +5,9 |
| 6 | +4,4 | +2,47 | +19,8 | +16,8 | +12,1 |
| 7 | +2,2 | +1,21 | +9,7 | +8,2 | +5,9 |
| 8 | 0 | −0,05 | −0,4 | −0,3 | −0,2 |
(A3 daba 20,4/17,3/12,4 cm: difiere ≤ 1 %, por el GZ no lineal y el KG final.) **IACS Rec. 31 [V-extracto F31]:** escora inicial 0,05° ≤ 0,5° OK; escora 1,21–2,56° a cada banda (1–4°) OK; deflexión ≥ 15 cm: P1 20,6 / P2 17,5 OK (largo mínimo para 15 cm: 3,35 m); 3 instrumentos (≥ 2, uno péndulo) OK; 4 pesos (≥ 4) OK; asiento 9,4 cm < 20 cm (1 % L, [NV conocimiento general]). **[NV]** Ord. 2/16 (modelo de informe y tolerancias), calma/viento.
**Inversión y KG/LCG de rosca (1.4.4):** con lecturas ideales, GM = 2,2633 m → KG de prueba 1,9277 (verdadero 1,9200): sesgo **+7,7 mm** de la fórmula lineal (KM crece con la escora; costados verticales darían solo 3,5 mm). **Corrección propuesta para el informe:** restar 7,7 mm (con el KN de Maxsurf) o usar KG = (KN(φ) − TCG cos φ)/sin φ por estado. Con la corrección: **KG de rosca 1,7889 m vs C0 1,7880 (+0,9 mm); LCG 8,633 (= C0)**; sin corregir +8,7 mm.
**Precisión (supuestos [EST]: lectura 1 mm uniforme, L ±2 mm, peso ±0,3 %, y ±5 mm, calado ±5 mm/lectura con 4 lecturas, ρ ±0,0015, z de personas/instrumentos ±0,10 m, x ±0,15 m, z de pesos ±0,03 m):** σ(GM) 0,017 m (0,75 %); σ(KG de prueba) 0,022 m; **σ(KG rosca) 0,025 m (1,4 %; IC95 ±0,050 m)**; **σ(LCG rosca) 0,013 m (IC95 ±0,026 m)**; σ(Δ rosca) 0,185 t (0,68 %; IC95 ±0,36 t). Dominan el Δ leído de los calados (TPC 0,72 t/cm) y la sustracción de los pesos de prueba (2,75 t; z 2,8–2,9 m), no el péndulo. **Conclusión:** la prueba, así diseñada, recupera KG y LCG de rosca con precisión de ~±5 cm / ±3 cm, **bien dentro del margen de C0 (+0,20 m en KG; A4-99)**; en una prueba real el resultado reemplaza al de C0 y las 17 condiciones se recalculan.
**Observaciones a A3-131:** (1) los técnicos y el instrumental son supuestos míos (z 3,85/3,0): A3 confirme; (2) los pesos z 2,79/2,92 y sus posiciones son de A3; el error de 3 cm en z cuesta ~1 mm en KG; (3) si el combustible no se puede vaciar, cambia la condición (SL; A4 recalcula); (4) el sesgo de escora finita debe figurar en el informe de prueba.

## A4-110 | C1.5 f), g), h) Instrucciones al Capitan en lenguaje claro — estado: **propuesta (A3 revisa; "criterio alternativo" requiere aprobacion de la Prefectura [NV])**
Datos: `c1_cond_final.py` (C, D, E), `c1_motor/salida/kg_critico.csv`, `inundacion.csv`. Todo lo que sigue sale de cálculos de A4-103/104.
**(h) Limites y como verificar una carga (el "paso a paso"):**
1. Armar la planilla: peso y posición (x desde espejo, z desde quilla) de cada ítem: rosca (27,112 t; 8,633; 1,788), personas (95 kg/práctico, 85 kg/tripulante), cada tanque con su % de llenado, equipos, cargas.
2. Calcular Δ = Σ pesos y KG = Σ(peso·z)/Δ; LCG = Σ(peso·x)/Δ.
3. **Corrección por superficie libre:** sumar al KG la pérdida de los tanques con llenado < 98 % (en la hoja de cada tanque: ρ·i_T, máx. 0,19 t·m para un tanque de combustible; todos al máximo: 0,017 m). Esto es chico: **no es el problema de esta lancha**, pero se hace igual.
4. **Límites (Δ 24-34 t):** GM corregido = KMt − KG virtual **≥ 1,95 m**; o KG virtual ≤ **KG límite(Δ) − 0,10 m** (KG límite 2,42 m a 24 t, 2,49 a 27, 2,53 a 29, 2,58 a 32, 2,60 a 34 t; rige el criterio meteorológico K7). Mínimos legales que cubre: GM ≥ 0,15 m, GZ(30°) ≥ 0,20 m, área 0-30° ≥ 0,055 m·rad, GZmáx a ≥ 25°. **Δ máximo de servicio 32,9 t** (calado medio 0,95 m, plena carga).
5. Entrar a la tabla Δ–LCG para obtener calados (popa/proa) y asiento: comparar con el francobordo mínimo de proa 4-17 4.3.1.2 (1 692 mm; disponible 2 090–2 144 mm) .
6. **Si no cumple:** bajar pesos altos, correr combustible/agua a los tanques bajos, sacar carga de cubierta, reducir personas en cubierta; **no salir**.
7. **Ejemplo resuelto (llegada, C5):** Δ 29,235 t, KG 1,838 m + SL 0,006 m = 1,844 m; KMt 4,16 m ⇒ GM 2,32 m ≥ 1,95 ✓; KG límite a 29 t = 2,53 m ⇒ margen 0,69 m ✓; escora estática +0,06°.
8. **Regla del peso agregado:** cada 0,1 t en el techo (z 5,5 m) sube el KG 0,011 m; el margen (≥ 0,6 m) tolera > 5 t, pero **no cargar más de 0,5 t en cubierta o techo sin recalcular** (criterio práctico [EST]).
**(f) Evitar la zozobra (medidas especiales):**
- Cerrar y trincar **antes de zarpar** puertas y ventanas estancas (S_LAT, S_VENT, ventilaciones: se mojan a 80°), tapas de escotillas y **tapa del llenado/venteo de combustible** (punto no estanco más bajo: 52-59°; hoy sin ubicación definida, **A3 debe fijarla ≥ 0,45 m sobre cubierta y cerca de crujía**, A4-105 (3)).
- **Embarco por el costado: máximo 4 prácticos esperando en una banda** (escora 0,8°); **el límite extremo es 8 + 1 (1,5°) y no es una maniobra normal.** Repartir; no juntar toda la gente en un borde (las 11 personas juntas dan 2,1°, aún aceptable).
- **Alternar los tanques de combustible** (babor/estribor): ES 100 % y BR 10 % da 3,0° permanente; para ≤ 1° la diferencia entre bandas no debe pasar **30 %** de un tanque (≤ 0,5° → 15 %). Cada 3,3° por 100 % de diferencia.
- Evitar tanques de agua/aceite/lodos a medias innecesarios (SL máx. 0,017 m: dato, no riesgo). Mantener tanques bajos más llenos que altos (no hay altos).
- **Mar y velocidad:** la estabilidad estática con escora ≥ 30° es grande (GZmáx 0,90–0,97 m a 45–47°), pero el HSC 2.1.5 [V-extracto F35] advierte para planeadoras: *chine tripping*, porpoising y pérdida de estabilidad transversal con la velocidad. **Sin ensayos ni criterio normativo (F36): reducir velocidad con mar de aleta/cuartas y evitar giros cerrados a régimen de planeo** (criterio cualitativo [EST], hasta que C2/ensayos lo cuantifiquen).
- No izar pesos con el brazo articulado salvo el hombre al agua (≤ 0,12 t: 0,4°).
- Engelamiento: no aplica en Bahía Blanca [NV, climatología pedida].
**(g) Ángulos de inundación (por abertura; mínimos entre las 17 condiciones; motor, trim libre):** borde de cubierta (trancanil) **32,1–33,7°** (no es abertura: entra en K7); **llenado/venteo de combustible 52,5–59,0°** (propuesta de A3 aún sin ubicación; la abertura NO estanca más baja); salida del motor (ESC_MOT, clase E) 72,7–84,4°; puertas laterales S_LAT 80,0–85,6°; ventanas S_VENT 80,3–83,7°; ventilación fija 81,3–84,4°; **todo lo demás (hongos de ventilación, puerta de popa, escotillas de escape, parabrisas) > 90°**; tomas de aire de E3 y escape de gases: > 90° pero **sin dimensionar** (A3/A4-101). La hoja del cuadernillo da la tabla por condición (`inundacion.csv`: 26 aberturas × 18 condiciones). **Lectura práctica:** ninguna abertura estanca se moja antes de 52° y la regla de K8 (θf ≥ 40°) se cumple con 12° de margen; el borde de cubierta toca el agua a 32° (K9: escora estática ≤ 5° y borde sin sumergir).
**Pendiente [NV]:** que la Prefectura apruebe el criterio alternativo (< 24 m, 1/16 Ag.2 1.2.2) y las reglas 1,95 m / 0,10 m / 0,5 t / 30 % son de A4 [EST]: **A3 las revisa**.

## A4-111 | Debate con Agente 3 (C1 ronda 3), pedidos y autocritica
**A3 debe contrastar:** (1) mi postura de "pasajeros" (A4-107: NO por 4-17 2.3-2.4; supuesto SÍ por Ana) con su análisis independiente: si coincide, estado → "acordada con Agente 3"; si no, registrar y elevar tras dos rondas; (2) A4-108 set de condiciones (en particular que C2 y C1 sean ambas "salida/plena" y que I1 aparezca como PROHIBIDA); (3) A4-109: posiciones de técnicos/instrumentos (z 3,85/3,0) y la corrección de 7,7 mm; (4) A4-110: reglas operativas (1,95 m; 0,5 t; 30 %) y la ubicación del llenado/venteo, del dispositivo de HAA (x 8,5/y 3,5, A3-130: **mi H1 sigue con y 3,2/x 3,0; la diferencia es < 0,05° — no recalculada**) y de las tomas de aire.
**Pedidos a Agente 2:** Ord. 1/16 Ag.1 2.2, 3.3.3 y 3.4.1 (texto original); IS Code Parte B 3.5 (condiciones mínimas) y cap. 8 (información al capitán); Ord. 2/16 (modelo de informe); climatología de Bahía Blanca para el engelamiento.
**Autocrítica:** (1) las condiciones reglamentarias mínimas son por analogía con buques de pasaje: **NV** hasta leer 1/16 3.4.1; (2) los errores de instrumentos del Monte Carlo son supuestos míos, no de una ficha; (3) mi primera inversión dio KG +7,7 mm: no es error de cálculo sino la escora finita (detectado al validar contra el valor verdadero); (4) K9 5° y φ1 15° siguen siendo supuestos [EST/HSC]; (5) "GM ≥ 1,95 m" es una regla simplificada que resume K7 en Δ 24-34 t: fuera de ese rango (Δ ≥ 45 t) no vale (GM mín. cae a 1,5 m; no es operativo).

---
# ETAPA C1 – Ronda 4 (A4-112 en adelante): normas reales F40–F44 (OM 5/03, OM 2/16, OM 3/79, HSC 2000, 29/71). Estado de las normas: F40, F41, F43 VERIFICADAS sobre texto completo; F42 sin criterios de estabilidad; F44 solo marcado.
Scripts nuevos/modificados (todo en `calculos/agente4/`, `python3 -I`): `c1_motor/c1_averia.py` (avería, ~4 min, 1 núcleo), `c1_motor/c1_llenado_thf.py`, `c1_motor/c1_run.py` + `c1_tablas.py` (regeneran `salida/inundacion.csv`, `criterios_condiciones.csv`, `kg_critico.csv`; ahora leen `aberturas_c1.csv` de A3-134), `c1_inclinacion.py` (rehecho), `c1_condiciones.py` (errata). Salidas: `c1_motor/salida/averia.txt`, `averia_casos.csv` (100 casos), `averia_gz.csv`, `llenado_thf.txt`; `c1_salida/c1_inclinacion.txt`, `c1_inclinacion_estados.csv`, `c1_cond_final.txt`, `c1_condiciones.txt`. **Regresiones: ninguna usada como dato (R² n/a).** Único R² informado: el de la recta tan φ vs momento de la prueba de inclinación (procedimiento normativo de la 2/16, n = 9, φ 0-3,5°), no es un dato de diseño.

## A4-112 | Fe de erratas y ajuste de K1–K9 con valores verificados (HSC Anexo 8, F43) — estado: **propuesta (A3 revisa)**
**(1) Ángulo de inundación del llenado/venteo de combustible (A3-134 R2c: llenado x 3,50, venteo x 4,20, |y| 1,95, z 2,935/3,077) con el motor (`c1_llenado_thf.py`, paso 0,5°).** Discrepancia A7 (76,9–86,9°) vs A3 (69,0/70,9°): **la causa es el asiento.** Asiento LIBRE (V y LCB = LCG a cada escora; la lancha trimea por proa ≈ 2–3° a ese ángulo): llenado 76,4° (C1), 76,8 (C2), 77,6 (C3), 81,2 (C4), 84,8 (C5), 85,7 (C6), 87,3° (C7); venteo 76,7–86,1°. Con asiento FIJO en 0: 69,1/70,9° (C1) = **exactamente la cifra de A3** (con el asiento adrizado +0,215°: 68,4/70,3°). Es decir, A3 acertó con su método y su dato; el valor de diseño es el de asiento libre (práctica de curvas KN/IS Code y coherente con el GZ de K1–K9), que sube el ángulo 7–12°. **A7 ratificado (±0,5°, paso de 1°; mi C1 76,4 vs su 76,9); A3 69,0° queda como cota inferior de asiento fijo.** `inundacion.csv` ya incorpora R2c: la abertura NO estanca más baja es el llenado (76,4° en C1); **el parche sellado ESC_MOT (clase E) 72,7° es más bajo pero es una tapa abulonada que no se abre en la mar.** Tomas de aire de E3 (A3-140 pedía calcularlas): 85,6° (C1), 89,2° (C5), > 90° (C7). Ref. 5/03 1.4.4 (ventilaciones no sumergidas a < 70°; solo rada < 18 m): cumple (≥ 76,4°). **θf (K8, mínimo de llenado/venteo/tomas por condición) = 76,4–86,1° (antes 52,5–59,0° con la posición provisoria de A3-125).**
**(2) Filas anómalas de `kg_critico.csv` (Δ 55/60/69 t).** Causa hallada: el valor θf = 40,1 / 12,9 / 5,5° no era del llenado sino de la **salida de gases del espejo (E3_ESCAPE_GASES, cota 1,5 m, solo propuesta de A3; x 0, |y| 1,1)**, que a esos desplazamientos queda bajo el agua; con θf < 30° los criterios de áreas daban "KG máx = 1,0 m" (piso de la bisección, no un resultado). **Corrijo A4-104 (5):** "limita el llenado/venteo" era errónea. Ahora la salida de gases se informa en una columna aparte (`theta_escape_gases_z1p5`) y θf excluye ese marcador; las filas 60/69 t dan valores reales: θf 52,1°/46,5° (llenado), KGv máx 2,77 m (K5) / 2,69 m (K5), y las celdas no calculables figuran "n/c". Consecuencia: **por estabilidad de forma T_est no limita hasta Δ ≥ 69 t (T 1,40 m)** (KGv máx ≥ 2,69 m ≫ 1,85 m operativo); lo que limita antes es la regla de proa (4-17 4.3.1.2, 1,39 m) y la cota de la salida de gases (ver A4-113).
**(3) Momento escorante de un práctico (A4-99 / `c1_condiciones.txt`):** 0,226 era m·y_borde; lo correcto, del asiento al borde, es m(y_borde − y_butaca) = **0,324 t·m** (P1 sentado en y −1,025). Para 4 prácticos 0,850 y para 8 prácticos 1,671 t·m (las butacas se compensan). **Hallazgo adicional:** el escenario E3 ("8 prácticos + 1 tripulante en el borde") en realidad mueve **8 prácticos** (`B_PROA` tiene 8 puestos y `mover` hace `zip`): T3 no se movió; 1,52–1,53° corresponde a 8 en el borde. Con T3 también en el borde (+0,085·(2,3 + 1,15) ≈ +0,29 t·m, +17 %) la escora sería ≈ 1,8° (escala lineal; ≪ K9 5°). No cambia ninguna conclusión; el rótulo "8 + 1" de A4-99/108/110 debe leerse "8".
**(4) Técnicos de la prueba de inclinación a ±0,6 m (pedido de A3-139/137):** hecho en `c1_inclinacion.py` (x 8,6 y +0,6; x 9,8 y −0,6; x 11,0 y 0; z 3,85): condición de prueba Δ 30,420 t, LCG 8,667 m (antes 8,662), KG 1,920 m, escora inicial −0,05°; ver A4-115.
**(5) Criterios K1–K9 con las fuentes verificadas (F43: HSC Anexo 8 monocasco p.230-232; F41 2/16).** Implementado en `c1_crit.py`/`c1_run.py` (etiquetas) y regenerado `criterios_condiciones.csv` (144 filas variante A, **0 incumplimientos**):
| K | Exigido (adoptado) | Fuente verificada | Cambio respecto de A4-103 |
|---|---|---|---|
| K1 | GM corregida ≥ 0,15 m | HSC A8 1.6 [V] | ninguno (mín. 2,235 m, E3-C5) |
| K2 | GZ(30°) ≥ 0,20 m | HSC A8 1.4 [V] (GZmáx ≥ 0,2 m a ≥ 30°; mi lectura GZ(30°) es la más estricta) | ninguno (mín. 0,711 m) |
| K3 | θ(GZmáx) ≥ **15°** | HSC A8 1.5 [V]; el 25° es IS Code 2008 / 1/16 [NV, F34] | **adoptado 15° (HSC); 25° queda informativo** (cumple: mín. 45°) |
| K4 | área 0-30° ≥ 0,055 m·rad (θmáx ≥ 30°); 0,055 + 0,001(30° − θmáx) si 15° ≤ θmáx < 30° (0,07 a 15°) | HSC A8 1.2 [V] | ninguno (mín. 0,2214) |
| K5 | área 30°-40° (o hasta θF si < 40°) ≥ 0,03 m·rad | HSC A8 1.3 [V] | ninguno (mín. 0,1389) |
| K6 | área 0-40° ≥ 0,09 m·rad | **NO está en el HSC A8** (F43: "no hay área 0-40°"); es IS Code 2008 2.2.1.1 (F34) / 1/16 [NV texto 1/16] | **rotulado "IS Code, no HSC"**; se mantiene por ser más estricto (mín. 0,3604) |
| K7 | criterio meteorológico IS 3.2: P = 500(Vw/26)² [V]; φ0 ≤ min(16°, 0,8 θ cubierta) [V]; φ1 = 15° sin ensayos [V] | HSC A8 1.1 [V] | P = **504 Pa** (≡ Vw 26,1 m/s, conservador; con Vw = 13,8 m/s, Beaufort 6 de 4-17 4.3.2 [Beaufort: conocimiento general, NV], P = 141 Pa, 3,6× menos severo); φ0 ≤ 4,7° ≪ 10° (por eso no hace falta la superficie antideslizante de A8 1.1); b/a ≥ 3,06 (C7) |
| K8 | θf ≥ 40° | HSC A8 1.3 + nota 100: θF solo **acota** las áreas de K5 y K7; **no existe un mínimo normativo de θF** | **rotulado "margen propio de A4"**; θf = 76,4–86,1° |
| K9 | escora estática por personas/izado ≤ 5° y borde de cubierta fuera del agua | **criterio propio A4 [EST], rotulado** (el límite de 10° es HSC 2.11-2.12, Parte B, solo > 12 pasajeros: no aplica) | rótulo "CRITERIO PROPIO" en las salidas; máx. 1,53° (E3, 8 prácticos); I1 informativa 3,03° |
Nota: en el HSC Anexo 8 no hay criterio de aglomeración ni de giro (monocasco): el uso de 10° como referencia de aglomeración en A4-107 queda como **referencia** (HSC 2.10-2.12 = solo pasaje > 12). Mínimos de margen por K (variante A, 17 condiciones): K1 +2,085; K2 +0,511 m; K3 +30°; K4 +0,166; K5 +0,109; K6 +0,270 m·rad; K7 b/a 3,06; K8 +36,4°. **Ninguna condición pide cambio de arreglo.**
**(6) Otras verificaciones de F43 (A3-142 ya las hizo; las confirmo):** portillos fijos ≥ 1 m sobre la flotación de proyecto (2.2.7.6): VENT_FIJA z 3,55, S_VENT 3,35 ⇒ margen > 2,3 m ✓; brazolas/umbrales 2.2.7.3/2.2.8.2.2: 0,45 ≥ 0,38 m ✓ (hongos 0,45).

## A4-113 | C1.1.6 Estabilidad con avería (HSC 2.6, 2.15, Anexo 8 sec. 2): aplicabilidad, hipótesis y cálculo — estado: **propuesta (A3 revisa)**
**(a) ¿Aplica a esta lancha?** Leído el texto completo (`contexto/texto/Codigo_NGV_2000_HSC.txt`, 1.3, 1.4.10, 1.4.30, 1.4.46-47, 2.6, 2.15). (i) **Alcance (1.3.1, 1.3.4):** el Código se aplica a naves de gran velocidad en **viajes internacionales**, y las naves de carga solo si tienen **arqueo bruto ≥ 500** (1.3.4.2; las de pasaje si > 12 pasajeros, 1.4.47). Esta lancha: GT 44–55 (A4-101, [NV: fórmula de arqueo]) ≪ 500; 8 prácticos + 3 tripulantes = 11 ≤ 12; los prácticos no son pasajeros por 4-17 2.3-2.4 (A4-107, acordada). (ii) 1.4.30 (V ≥ 3,7∇^0,1667; 21 kn = 1,64×V_lim) define "nave de gran velocidad" pero **no extiende el alcance**: es condición necesaria, no suficiente (**mi lectura difiere de A3-143 "HSC por velocidad": llegamos a la misma práctica —verificar— por distinto camino**). (iii) 1.4.10: no es nave de pasaje ⇒ "nave de carga" ⇒ **si el Código aplicara, valen 2.6 + 2.15 (Parte C) y Anexo 8 sec. 2 (no Parte B)**. (iv) En el derecho nacional: 1/16 Ag. 2 3.5.1 (F29, V-extracto: HSC 2000 para naves de gran velocidad construidas desde 2002) y el "criterio alternativo" 1.2.2 (L < 24 m, aprobación de la Prefectura) podrían hacerlo exigible por la vía nacional: **texto original [NV]**; 5/03 4.4.2 (F40) deja el francobordo de las naves de gran velocidad a criterio de la Prefectura; OM 3/79 (F42) no trae nada. **Conclusión: por texto leído NO es obligatoria (alcance HSC); es exigible solo si la Prefectura/1/16 3.5.1 equipara la lancha a nave HSC. Por prudencia (y porque A3-143 corrige su postura) se VERIFICA con carácter voluntario y se rotula "cumple (voluntario)". Retiro la postura "no se verifica" de A4-98 (4).**
**(b) Hipótesis (todo del texto, valores con ∇ = 32,105 m³ de C1 = flotación de proyecto, HSC 1.4.21; ∇^(1/3) = 3,178 m):** lateral 2.6.7: longitud min(0,75∇^(1/3) = **2,384**; 3 + 0,225∇^(1/3) = 3,715; 11) = **2,384 m**, penetración 0,2∇^(1/3) = **0,636 m**, altura total, en cualquier punto del perímetro; proa 2.6.8.1.1: 2,384 m desde la roda (solo E6; BH5 a 18,0 m queda fuera); popa 2.6.8.1.2: zona a popa de un plano a 0,636 m del extremo popel (E1); **fondo con desgarro 2.6.9:** 55 % L = 10,73 m desde proa y (L/2 + 10) % L = 3,85 m en cualquier lugar (L = 19,5 m), penetración min(0,04∇^(1/3) = 0,127; 0,5) m, ancho 0,1∇^(1/3) = 0,318 m (la altura de la zona vulnerable, fig. 2.6.8.1, no está en el texto [NV]: se toma toda la altura, conservador); fondo sin desgarro 2.6.10: 2,38 × 0,64 × 0,064 m. Permeabilidades 2.6.2: máquinas 0,85 (E1 servo, E2, E3), alojamiento 0,95 (E4), provisiones 0,60 (E5), espacio perdido 0,95 (E6), tanques 0 / 0,95·(1 − llenado) (TF: C1 100 %, C5 10 %, C7 0). (A3-143 puso E1 en 0,95 en A4; **correcto es 0,85 (máquinas) como usé acá**: a 0,95 el efecto es < 1 %.) Locales de C0 (BH0 0; BH1 2,0; BH2 5,5; BH3 10,0; BH4 14,0; BH5 18,0): E1 20,9; E2 37,6; E3 48,2; E4 39,5; E5 28,8; E6 6,2 m³ (a cubierta; A3-143: 20,37/37,56/48,21/39,49/28,75/6,24: coinciden ≤ 2,4 % —E1 incluye el voladizo del espejo desde x −0,11—). **Un compartimento tocado se inunda entero (sin subdivisión longitudinal: conservador); un mamparo dentro de la extensión se considera dañado ⇒ se inundan los dos contiguos.** Como la extensión (2,38 m) es menor que todos los locales (3,5–4,5 m salvo E1/E6) los grupos posibles son **11: E1, E1+E2, E2, E2+E3, E3, E3+E4, E4, E4+E5, E5, E5+E6, E6** (los 10 de A3-143 + E1 solo = popa 2.6.8.1.2) **+ E4+E5+E6 (55 % L desde proa, fondo 2.6.9) = 12 grupos**; E2 incluye la inundación del tanque (pared interior y 1,87 m; A3-143). Sensibilidad asimétrica ("franja" de 0,636 m solo): escora ≤ 0,21°.
**(c) Método:** flotabilidad perdida (`c1_averia.py`; `MotorAv` hereda el motor de A4-102 con formas negativas μ·V_local bajo la flotación) a masa y G de la condición sana (KG virtual), equilibrio libre de asiento (V y LCB = LCG, Newton, tope 25°) a cada escora (−10° a 90°), GZ = KN − KGv sen φ − TCG cos φ; el espacio inundado no aporta flotabilidad (incluye su pérdida de inercia de flotación). Condiciones: **C1 (flotación de proyecto, 32,9 t), C5 (menor GM, combustible 10 %), C7 (ligera)** y, para 5/03 7.1 (T_cmp), **T_LL provisional 1,10 m de A3 (Δ = 44,09 t a asiento 0, LCG 8,225 m; KG 1,85 m)**. **100 casos.** Aberturas: `aberturas_c1.csv` (A3-134): se separan "A\*" (no estancas + estancas a la intemperie, sin la salida de gases) y "B" (A\* + escotillas estancas de uso en evacuación; 2.6.13). **No validado contra otro motor para averías** (el motor sana sí: A7 C1.V1; la ampliación a flotabilidad perdida se probó con simetría y conservación de volumen: casos de un solo local simétricos dan escora = TCG/GM ≈ 0,05–0,19°): **A7 debe re-verificar un caso (p. ej. C1 E3).**
**(d) Resultados (C1/C5/C7: 36 casos de servicio sin las variantes "franja" ni el tanque solo, más 39 de sensibilidad; csv `averia_casos.csv`, 100 filas con T_LL):**
- **2.15 (carga): inclinación ≤ 15° (hasta 20° transitorio): CUMPLE todos.** Escora de equilibrio 0,00–0,19° (las averías llenan locales completos y simétricos; la escora es solo la del TCG); **inclinación total máxima (escora + asiento) 4,6°** (C5 E4+E5+E6); asientos extremos −4,6° (C5 E4+E5+E6, por proa) y +3,8° (C1 E1+E2, por popa: Tpp 1,72 m).
- **Anexo 8 sec. 2 (residual):** gama ≥ 15° desde el equilibrio: **mín. 44,6° (C1 E1+E2)** (limitada por la inundación progresiva de la abertura más baja, ESC_POP/llenado, 44,7°); área ≥ 0,015 m·rad hasta min(27°, θ inundación progresiva): **mín. 0,148 m·rad** (C5 E2+E3), 10× lo exigido; **GZ residual máx. ≥ M/Δ + 0,04 (mín. 0,10 m): exigido 0,110–0,123 m (viento 120,9 Pa → 0,036–0,044 m; 11 personas en una banda → 0,070–0,083 m) vs obtenido ≥ 0,665 m** (C5 E2+E3) — 5,4×. 2.6.12.3 francobordo positivo en el borde (puestos de embarco: C4 [NV] sin definir): **mín. 0,83 m (C1 E1+E2)**.
- **2.6.12.1 (flotación final ≥ 50 % de Hs bajo toda abertura por la que pueda inundarse):** el margen mínimo flotación-abertura da **Hs admisible = 2 × margen = 1,74 m (A\*; C5 E4+E5+E6, escoben/pañol) / 1,67 m (B, con escotillas)**; con Hs 4 m (Ord. 4-17 4.3.2: 50 % = 2,0 m) **NO cumple en ningún caso, y no puede cumplir**: con la cubierta a 2,45–2,55 m y la lancha intacta a T 0,95 m el franco libre es ya 1,5 m < 2,0 m. Es una exigencia del HSC pensada para el Hs de la limitación operativa de la nave (anexo 12 / 17); se reporta el **Hs máximo post-avería ≈ 1,7 m**, no un "no cumple".
- **T_LL 1,10 m (Δ 44,09 t, KG 1,85 m; 5/03 7.1 T_cmp):** 2.15 y Anexo 8 sec. 2 **cumplen todos** (inclinación total máx. 5,1° [E4+E5+E6]; gama mín. 30,5° [E1+E2]; área ≥ 0,158; GZ residual ≥ 0,581 m; francobordo de borde ≥ 0,49 m; Hs admisible mín. 0,96 m) ⇒ **T_cmp ≥ 1,10 m: el compartimentado no limita el calado de francobordo** (el criterio que rige sigue siendo 4-17 4.3.1.2 en proa, 1,394 m, A3-141).
**(e) Lo que NO cumple o queda abierto y mi propuesta (A3/Ana; NO aplicada, requiere reapertura A4-95 solo si se adopta):** (1) **Salida de gases del espejo (A3: z ≥ 1,5 m, solo cota mínima):** la flotación final en el espejo llega a **1,72 m (C1 E1+E2), 2,01 m con T_LL**: con z 1,5 m la abertura se sumerge en el equilibrio (inundación progresiva por el escape ⇒ gama 0° en C1 E1+E2 y E2+E3 si se la incluye). **Propuesta: z inferior ≥ 2,55 m (nivel de cubierta de popa) con cuello de ganso + válvula antirretorno**, lo que da Hs admisible ≈ 1,7 m, igual al de las demás aberturas; para Hs 2 m haría falta 2,72 m y para 4 m 3,72 m (inviable). (2) **Limitación operativa post-avería: Hs ≤ 1,7 m** y volver a puerto a velocidad reducida (instrucción del cuadernillo, f); (3) subdivisión adicional/espuma: **no hace falta** (todos los criterios formales cumplen con margen 5–10×); (4) **etapas intermedias de inundación (Anexo 8 2.2: GZmáx ≥ 0,05 m y gama ≥ 7°) NO evaluadas [NV]**: requieren tiempos de inundación/aberturas de comunicación; con locales simétricos y gama final ≥ 44° se espera cumplan, pero queda para C2/C3 o Maxsurf; (5) la altura de la zona vulnerable de fondo (fig. 2.6.8.1) no está en el texto [NV]; (6) 2.6.4-2.6.5 (espacios perdidos) y los tanques de E4 (1,67 m³) no modelados individualmente (< 1,5 % del volumen inundado).

## A4-114 | Debate con Agente 3 (C1 ronda 4): revisión de A3-141…144 y cierre de A3-137/139/140 — estado: propuesta
**Revisé y recalculé (no solo leí):**
- **A3-141 (5/03 Ap. I):** reproduzco con el casco (`CascoA3`) L85 = 20,390 m (popa x −0,0771, roda x 20,313), 0,96·L85 = 19,574; roda–mecha (x 0,40) = 19,913 m **mayor ⇒ L = 19,913** (5.3); **Fb_geom = D L /(11,247 L − 72,556) = 323,7 mm** (A3 323,6) con D = 2,461 m; H_B = 0,09 L (1 + L/(−270)) = **1,660 m**; 4-17 4.3.1.2 = 75·19,5 + 230 = 1 692,5 mm rige (5,2×). **Ratifico**: acordada con Agente 3. Propuesta T_LL = calado de proyecto 0,95 m: **no hay objeción de estabilidad ni de avería** (T_est ≥ 1,40 m; T_cmp ≥ 1,10 m, A4-112/113); la asignación es de A3/Prefectura.
- **A3-142:** (5c) llenado: 76,4° con motor (A4-112), no 69,0° (asiento fijo) ⇒ cumple 5/03 1.4.4 (70°) con margen 6,4°. Marca de francobordo en x 10,36 m: T en x 10,36 = 0,9495 m (motor, C1) y LCF 7,79 m (A3 7,78) ✓; el apartamiento de HSC 2.9.2.1 solo importa si el HSC aplica (A4-113 a): **sin objeción de estabilidad**. Escalas de calado y relaciones d_f = T_pp − 0,82051 t: no recalculadas (geometría de A3). Pasillos y portillos: confirmados (A4-112 (6)).
- **A3-143:** sus 10 casos están contenidos en mis 12 grupos (+E1 solo y +E4+E5+E6); volúmenes ≤ 2,4 %; E1 μ 0,85 (máquinas, HSC 2.6.2; A3-143 anota 0,95 "de A4": no tengo ese dato, uso 0,85). **Los resultados de A4-113 responden a A3-144 (2).**
- **A3-137/139/140 (cierres):** (i) técnicos fuera del hueco ESC_SM: **hecho** (x 8,6/9,8/11,0; y +0,6/−0,6/0); (ii) llenado/venteo en `inundacion.csv`: **hecho** (76,4–87,3°; A3 69,0° reproducido con asiento fijo); (iii) tomas de E3 calculadas: 85,6° (C1); (iv) H1 "≤ 0,4°" → **"≤ 0,5°"** (A3-138 d): adoptado en el cuadernillo.
**Debate sobre aplicabilidad (diferencia de camino, mismo resultado):** A3-143 ("HSC aplica por velocidad") vs A4-113 (a) (alcance 1.3.1/1.3.4: viaje internacional y GT ≥ 500 para cargas): **pido a A3 que revise la lectura de 1.3.4.2**; si coincide, queda "acordada con Agente 3: se verifica voluntariamente, no es exigible por el HSC; la Prefectura puede exigirlo por 1/16 3.5.1 [NV]". Si no coincide tras dos rondas, se eleva con ambas posturas (no cambia ninguna cifra).
**Pido a A3:** (1) ratificar las posiciones de las aberturas de A3-134 usadas (llenado, venteo, tomas, ESC_*, S_*), (2) definir la **salida de gases** (cota ≥ 2,55 m con cuello de ganso, A4-113 e 1), la altura de zona vulnerable del fondo si la obtiene A2, y los puestos de embarco (2.6.12.3), (3) confirmar el pendulo P3 de 3,0 m y que ESC_SM deja pasar P1 (A4-115).

## A4-115 | C1.4 Prueba de inclinación REHECHA con la Ord. PNA 2/16 real (F41) — estado: **propuesta (A3 revisa pesos/posiciones/péndulos)**
Qué cambia respecto de A4-109 (que usaba IACS Rec. 31, F31, como sustituto): la 2/16 **no** fija pesos de 2-4 % del Δ, ni ≥ 4 pesos, ni GM ≥ 0,20 m, ni asiento máximo (eso era IACS/IS Code); **sí** fija: escora inicial ≤ 0,5°; **escora de 1° mínimo y 4° máximo a cada banda** (2.2.2.8); péndulos: 3 recomendados, 2 mínimo, deflexión ≥ 15 cm a cada lado (largo normalmente ≥ 3 m, 4-6 m recomendado; Anexo 1 1.4); 8 movimientos con la secuencia de la fig. A1-4.3.2-1 (0 → 1/3 → máx → 2/3 → 0 → 2/3 → máx → 1/3 → 0 del momento máximo a una y otra banda; el 8.º se omite si la recta cierra); gráfico W·x vs tan φ (recta, bandas ±4 %); personas y pesos de prueba se restan para llegar al rosca. **Aplicabilidad:** numeral cúbico ≈ 293-309 m³ > 50 m³ ⇒ **prueba obligatoria** (2/16 2.1.1; HSC 2.7.1 también); HSC 2.7.2 (KG calculado) y 2.16/2/16 2.1.2 (gemela ≤ 4 % a L ≤ 18 m, 2 % a 24-50 m; ≈ 3,5 % a 19,6 m [lectura propia]) **no aplican** (primera unidad).
**Nuevo diseño (`c1_inclinacion.py`, motor propio, GZ completo; 4 pesos de 0,687 t de A3-131; la secuencia 2/16 exige momentos 1/3 y 2/3, que la de A3-131 (1/2) no daba):** posición inicial y(w1…w4) = (−1,0; −2,0; +2,0; +1,0) m con w1/w3 en x 3,0 (popa) y w2/w4 en x 14,3 (proa), Σy = 0; movimientos: (1) w1 −1→+1; (2) w2 −2→+2; (3) w1 +1→−1; (4) w2 +2→−2; (5) w3 +2→−2; (6) w4 +1→−1; (7) w3 −2→+2; (8) w4 −1→+1 ⇒ Σy = 0, +2, +6, +4, 0, −4, −6, −2, 0 m (fracciones 0, 1/3, 1, 2/3, 0, 2/3, 1, 1/3, 0 exactas), momento máx. 0,687 × 6 = 4,12 t·m. Pesos a ≤ 2,0 m de crujía (cubierta ancha 2,95-3,0 m). **Condición:** rosca 27,112 t + 3 tripulantes en butacas + 3 técnicos (x 8,6 y +0,6; x 9,8 y −0,6; x 11,0 y 0; z 3,85) + instrumentos 0,05 t + 4 pesos: **Δ 30,420 t, LCG 8,667 m, KG 1,920 m, T(Lw/2) 0,933 m, asiento −9,6 cm (proa), GM 2,268 m**; calados en marcas popa 0,885 / proa 0,964 m; sobrantes 0,560 t = 2,07 % de la rosca; pesos de prueba 9,0 % del Δ.
**Elongaciones esperadas (cm; P1 L 4,6 m, P2 3,9 m, P3 3,0 m [propuesta A4], tubo U 2,8 m solo control):** estado 0 (inicial) φ −0,05°: −0,4/−0,3/−0,2/−0,2; 1: +1,10°: 8,8/7,5/5,7/5,4; **2: +3,41°: 27,4/23,2/17,9/16,7**; 3: +2,24°: 18,0/15,3/11,8/11,0; 4: −0,05°; 5: −2,33°: −18,8/−15,9/−12,2/−11,4; **6: −3,50°: −28,1/−23,9/−18,4/−17,1**; 7: −1,19°: −9,5/−8,1/−6,2/−5,8; 8: −0,05°. **Chequeo 2/16: escora inicial 0,05° ≤ 0,5° ✓; bandas 1,10 (1/3) – 3,41/3,50° (máx.) dentro de 1-4° ✓; deflexión máx. ≥ 15 cm en los 3 péndulos (mín. 18,4 cm en P3; el largo mínimo para 15 cm a 3,5° es 2,45 m) ✓; secuencia ✓; recta tan φ vs momento: R² = 0,999987 (n = 9, φ 0-3,5°; procedimiento de la 2/16, no regresión de diseño), desvío máx. 0,29 % ≪ ±4 % ✓.**
**Inversión y precisión (Monte Carlo N = 20 000, errores de instrumentos [EST] como A4-109):** la fórmula lineal tan φ = M/(Δ·GM) con KM creciente con la escora da un **sesgo +17,8 mm** en KG (antes +7,7 mm con 2,6°; crece con tan²φ): **debe corregirse en el informe** (con el KN de Maxsurf/motor, o KG = (KN(φ) − TCG cos φ)/sen φ por estado); con la corrección KG de rosca 1,7902 m vs C0 1,7880 (+2,2 mm), LCG 8,633 = C0. σ(GM) 0,016 m (0,72 %); **σ(KG rosca) 0,025 m (IC95 ±0,048 m); σ(LCG rosca) 0,013 m (±0,026 m); σ(Δ rosca) 0,185 t (±0,36 t)** (dominan el Δ leído de calados y la sustracción de los pesos, no el péndulo). Dentro del margen +0,20 m de C0. **[NV]** modelo de informe completo (F41 p.25-28), firmas de la Prefectura, condiciones de viento/mar; **el péndulo P3 y que ESC_SM deje pasar P1 son de A3.**

## A4-116 | Pedidos y pendientes (C1 ronda 4)
**Pedidos al Agente 2:** (1) texto original Ord. 1/16 Ag. 2 3.5 (¿HSC exigible a naves de gran velocidad < 500 GT en navegación nacional?) y Ag. 1 3.3.3/3.4; (2) figura HSC 2.6.8.1 (altura vulnerable del fondo) y definición de "Aproa" 4.4.1; (3) Convenio de Arqueo 1969 (GT 44-55 [NV], decide 1.3.4.2); (4) horas a refugio al 90 % de la velocidad máxima (1.3.4) no necesarias si GT < 500; (5) HSC 2.7/2.14 informe de prueba y cap. 18 (manual de operación: lugar de la limitación Hs post-avería); (6) Hs de la limitación operativa (anexo 12, 2.6.12.1) distinto del Hs 4 m de 4-17 4.3.2.
**Para Ana/Prefectura [NV]:** (a) ¿se exige la avería? (A4-113 a); (b) Hs post-avería 1,7 m en el manual; (c) aprobación del criterio alternativo (1/16 Ag.2 1.2.2) con K1–K9 como están rotulados (K6 IS Code, K8 y K9 propios).
**Autocrítica:** (1) el K3 de 25° y el "área 0-40° ≥ 0,09" no eran HSC (los había rotulado "1/16-IS" sin poder verificar): ahora separados; (2) la atribución del θf de 12,9° al llenado en A4-104 (5) era errónea (era la salida de gases); (3) el escenario E3 movía 8 y no 8 + 1; (4) el momento de 1 práctico (0,226) era un error de fórmula; (5) la avería usa flotabilidad perdida sin tiempos de inundación ni etapas intermedias y con locales sin subdivisión longitudinal (conservador en simetría, optimista en etapas); (6) no validé el cálculo de avería contra otro programa (pedido a A7); (7) Hs 4 m del 4-17 no es comparable con la regla 2.6.12.1 sin la limitación operativa del HSC.

## A4-117 | Debate con Agente 3 (C1 ronda 4b): recálculo de A3-141…144 y contraste con calados de carga — estado: **acordada con Agente 3 en lo numérico (A3-141); resto propuesta**
`calculos/agente4/c1_fb_revision.py` → `c1_salida/c1_fb_revision.txt` (complementa A4-114; sin regresiones, todo fórmula normativa).
- **Recalculo A3-141:** Fb_geom = D L/(11,247 L − 72,556) = **323,7 mm** (A3 323,6); H_B = **1,660 m**; 4-17 4.3.1.2 = 75·19,5 + 230 = **1 692,5 mm**; z cubierta en Ppr 3,050 m (deducida de T_m,max y asiento de A3) ⇒ fb Ppr real C1 **2 135 mm** (1,26×) ✓ A3. Rige la 4-17 (5,2×). Ratifico.
- **Calado máximo 1,394 m — aclaración (no objeción):** vale con el asiento de plena carga (7,4 cm por popa). **A asiento 0 es 1,357 m** (3,050 − 1,6925); con asiento por proa baja más. Propongo rotularlo "1,357 m a asiento 0 / 1,394 m con 7,4 cm por popa".
- **Contraste con mis calados:** C1 T_m 0,952 m: margen 0,405 m (asiento 0) / 0,442 m (A3). **T_LL 1,10 m (A4-113, Δ 44,09 t, asiento 0): fb Ppr 1 950 mm = 1,15× la 4-17 ⇒ cumple, margen 0,257 m** (con 7,4 cm por popa 1 987 mm); Fb centro 1 361 mm; HSC 2.2.7.6 borde inf. ≥ 2,10 m vs 3,55 m (VENT_FIJA) ⇒ ✓ 1,45 m. Es decir: T_est ≥ 1,40 (A4-112), T_cmp ≥ 1,10 (A4-113) y 4-17 1,357–1,394: **rige 4-17 en proa (≥ 1,357 m); nadie limita antes de 1,10 m**. T_LL = 0,95 m (calado de proyecto) sin objeción de A4; T_LL 1,10 m no es condición de carga (Δ +34 %), solo prueba de que hay reserva.
- **Marca única x 10,36 m / apartamiento HSC 2.9.2.1:** T(10,36) = 0,9497 m (A3 0,9497 ✓); sin objeción de estabilidad; el apartamiento es trámite con la Prefectura [NV] (el HSC no es exigible por alcance, A4-113 a). **Escala de proa 10–14 / popa 8–14:** de geometría de A3 (no recalculé); T(16) ≥ 0,93 > pantoque 0,816 coherente con mis calados. **Compartimientos (A3-143):** ya corridos (A4-113, 12 grupos ⊃ sus 10); E1 μ 0,85. **Aplicabilidad HSC:** A3 aún sin responder sobre 1.3.4.2 (ronda 1 de 2); no cambia cifras.
- **Desacuerdos abiertos:** ninguno numérico.

## A4-118 | C1 cierre de observaciones mayores de A6 (R01–R04) y A7 (V25–V40): regla de estabilidad segura, agua dulce, GM canónico, centroide del viento — estado: **propuesta (A3 revisa; A5 regenera hojas/tablas/planos desde los CSV listados)**
`calculos/agente4/c1_a118.py` (4 procesos, ~2 min) → `c1_salida/c1_a118.txt`, `c1_a118_canonico.csv`, `c1_a118_agua_dulce_K1_K9.csv`, `c1_a118_kglim_rejilla.csv`, `c1_a118_tabla81_nueva.csv`, `c1_a118_tabla_tripulacion.csv`. Se regeneró `c1_cond_final.txt` (usa el canónico) y `c1_inclinacion.txt` (solo la errata 3,54 t). **Validación previa:** el script recalcula con ρ 1,025 las 144 verificaciones y reproduce `criterios_condiciones.csv` sin ninguna diferencia (0/144). Sin regresiones.

**R01 (regla no conservadora).** Rejilla Δ 26–34 t × LCG 8,0–8,8 (45 nodos de la tabla 9.2) × ρ 1,025 y 1,000: KG límite K1–K7 por bisección en cada nodo (rige siempre K7). Hallazgos: (i) KGlím baja con LCG creciente (−0,05 m por 0,4 m) y con agua dulce (−0,004 m): la tabla 8.1 vigente (LCG = LCB) es 0,021–0,028 m **no conservadora**; (ii) con KMt de la tabla 9.2 (máx. 4,649 m en Δ 34 / LCG 8,0) "GMc ≥ 1,95" admitiría KGv 2,699 > KGlím − 0,10 = 2,515: **falla en 16 de 45 nodos** (LCG 8,0 y 8,2). **Regla adoptada (propuesta):** (a) KGv ≤ KGlím_seguro(Δ) − 0,10 con KGlím_seguro = mínimo sobre LCG y ρ (2,447 / 2,468 / 2,487 / 2,504 / 2,520 / 2,536 / 2,550 / 2,563 / 2,575 para Δ 26…34; KGv máx. operativo 2,347…2,475 m; independiente de LCG y densidad); **o** (b) GMc ≥ **2,15 m** (máximo GMmín. en toda la rejilla 2,034 m + 0,10 = 2,134 → 2,15; vale en mar y dulce, Δ 26–34, LCG 8,0–8,8; E3-C5 con LCG 8,835 queda 0,035 fuera del rango, no operativa y KGlím varía ≈ −0,004 m). Cada una basta por sí sola; (b) es suficiente, no necesaria (tabla "GMc mínimo por LCG" en `c1_a118_tabla_tripulacion.csv`: 1,70–2,17 m, menos restrictiva si el LCG es popel de 8,4). Frente a ellas: KGv de las condiciones 1,756–1,850 m ≤ 2,35–2,46 (margen ≥ 0,56 m); GMc 2,235 (E3-C5, no operativa) a 2,753 ≥ 2,134 (margen ≥ 0,10; C5 0,176; C7 0,138).

**R02 (agua dulce).** Mismo Δ y LCG con ρ 1,000, 18 condiciones: T +1,03…1,13 cm; Tpr +1,3 cm; asiento ≈ 0,4–0,6 cm menos por popa; Fb Ppr −13…−14 mm (C4 2 099 ≥ 1 692,5; C5 2 074); KMt +0,013…0,022 m (GMc sube); K2, K4–K7 bajan ≤ 0,002 m·rad/m (K7 −0,0012…−0,0014 m·rad), θf baja ≈ 1° (mín. 75,4° en C1); **144 verificaciones (K1–K8 en 18 condiciones; K9 en las 9 de personas/izado/I1): 0 incumplimientos** (tabla completa con márgenes mar vs dulce en el CSV). **Línea "D" (5/03 6.2 y 8.5.5):** FWA = Δ/(40·Tcm) cm con Δ 32,908 t y TPC 0,754 en C1 (T_LL) = 1,09 cm → **11 mm** por encima del borde superior de la línea FB (z 0,961 m); control físico: mismo Δ en dulce sube 1,13 cm ✓. Con "D" se carga el mismo Δ de servicio (32,9 t): sin pérdida de carga. Lectura de calados en dulce (ej. 6.5): d_a 0,900 / d_f 0,950 → Tpr 0,961, T 0,930; Δ_dulce = 30,446 × 0,9756 = **29,703 t** (−0,743 t). Regla: Δ_dulce = Δ_tabla × 0,9756; para saber cuánto calará una carga en dulce entrar con Δ × 1,025 (≈ +1,1 cm); el volumen desplazado sube 2,5 % (no el calado: A6 "≈2,4 %" es de volumen).

**R03 (GM canónico).** Definición única: GMs = KMt − KG; GMc = KMt − KGv = KMt − KG − Σρ·iT/Δ; KMt, T, Tpp, Tpr y asiento del **programa propio con asiento libre (malla fina = tabla 9.2)**, no los de C0 (121 estaciones): tabla `c1_a118_canonico.csv` (todas las condiciones, con las columnas viejas y las diferencias). Con SL = 0 (C2, C3) GMs = GMc. Diferencias: KMt −0,006…−0,011 m, asiento −0,5…−0,6 cm (menos popel; A7 lo da 0,2 cm mayor que el motor en C1: 6,9 vs 6,7), T ≤ 0,3 mm; Tpr ±3 mm (Fb Ppr −3 mm en C1: 2 132). **Cifra canónica C5: KMt 4,154; GMs 2,316; GMc = 2,310** (K1; coincide con la tabla 9.2 ±1 mm, 4,153 por interpolación); 2,317 (ej. 6.3), 2,322 y 2,316 se retiran; el GM por pendiente de GZ (ajuste 1–3°) es 2,310 en C5 (A7 2,305 con su casco: ±0,5 %), rotulado "pendiente de GZ, ±1 %". C1: asiento +6,7 cm (1.2: C0 7,3 / motor 6,7 / A7 6,9). Aglomeración con KMt propio: GMc 2,692 / 2,280 (escoras 1,67° / 2,09° sin cambio).

**R04 (centroide del viento).** El cálculo K7 **siempre** usó el brazo Z = z_c − T/2 (IS 2.3), así que **K7, lw1 y el momento no cambian** (lw1 C1 0,1499 m; verificado). Es un error de rótulo: C1 z_c = **2,462 m sobre la base = 1,510 m sobre la flotación** (T 0,952); brazo hasta T/2 = **1,986 m** (1,978–1,986 en C1…L0); área 48,35 m² (casco 33,5 a 1,80; casilla 13,8 a 3,79; mástil 1,0 a 6,2). A Maxsurf se carga 2,46 m sobre la base (1,51 sobre flotación); cargar 1,98 sobre la flotación lo corre 0,476 m (+24 % de brazo).

**Erratas mías corregidas.** (1) 7.16 "2,86 t" → **3,54 t** (27,112 − 27,112/1,15; estaba en `c1_inclinacion.py`, ya corregido; resultados idénticos). (2) Densidad 0,863: no es error, el combustible usa 0,85 t/m³; el "100 %" de la hoja es el volumen neto 2 191 L (98 % de lo estructural: 1,8624 t = 2,191 m³ × 0,85) y 2 157,5 L es lo útil (neto − 1,5 % inútil): rotular "100 % = 1,862 t (2 191 L netos); útil 2 157,5 L".

**Qué cifras cambian / cuáles no (para A5).** Cambian: GMc, KMt, GMs, T, Tpp, Tpr, asiento y Fb Ppr de las hojas 7.2–7.16 y 6.3 (tabla del CSV canónico; ≤ 0,011 m y ≤ 0,6 cm); la regla de 6.2 paso 4, resumen y "seis reglas" (GMc ≥ 2,15 m; tabla 8.1 nueva con 0,021–0,028 m menos); GM 2,317 → 2,310; nota "Δ × 0,9756" → procedimiento y marca D (11 mm); 6.1/LEEME_Maxsurf (rótulo del centroide); 7.16 (3,54 t). **No cambian:** Δ, LCG, TCG, KG, SL de todas las condiciones; K1–K9 (cumple/no cumple y márgenes de mar: 0/144 diferencias); K7, lw1, θf, θ_borde; hojas de inclinación; avería; francobordos reglamentarios (1 692,5 mm; 323,7 mm).
**Pedido a A3:** revisar (i) la regla (a)/(b) y que el rango de uso sea Δ 26–34 t y LCG 8,0–8,8 m; (ii) la línea "D" de 11 mm y su posición en el plano 1 (T_LL + 11 mm). Sin desacuerdos abiertos.

## A4-119 | C2.1 Resistencia al avance por 3 métodos, R(V)/PE(V) 0–26 kn, cargas — estado: **propuesta (A3 revisa)**
`calculos/agente4/c2_resistencia.py` → `c2_salida/c2_resistencia.txt`, `c2_R_V.csv` (3 métodos × 3 cargas), `c2_R_V_diseno.csv`. Reproduce C0 (R_tot 38,5 kN, PE 416 kW a 21 kn, C1). Geometría de `casco.py` v13 y condiciones C1 canónicas (A4-118): C1 plena 32,908 t / C5 llegada 29,235 t / C7 ligera 27,642 t.
**Métodos (con validez, R², n):** **M1 Savitsky 1964 acotado Lk ≤ Lw** (planeo, equilibrio de fuerzas y momentos; no es regresión; válido Cv ≥ 1 = V ≥ 13,8 kn; ±20–30 % por Lk > Lw, A4-34). **M2 Mercier-Savitsky 1973** (F22 Eq. 18-20, Tabla 4 CSV; regresión de n = 1 285 puntos, 118 modelos, 7 series; **R² no informado** por la fuente, error < 10 % en 90 % de los casos; Fn_∇ 1,0–2,0 = 10,9–21,7 kn: **orden de magnitud/cota**, no valor adoptado). **M3 Froude con C_R medido de la serie NTUA** (F07 Apéndice I, L/B 4,00, CDL 3,00/3,62/4,23; ITTC-57; datos medidos, no regresión; **extrapolado**: L/B 3,5–3,85 < 4,00, CDL 4,3 > 4,23, doble pantoque alabeado; Fn 0,22–1,14: **orden de magnitud**). Geometría usada (C1): iE = 17,0° (16,1–17,8, de la flotación de `casco.py`), A_T/A_X = 0,63, b_wl 5,17 m, S 80,4 m², CDL 4,33.
**ERRATA de A4-09 (mía):** `resist2.py` usaba X = L/∇^(1/3), Z = B³/∇ y U = iE² (inferidos de encabezados degradados de Varda); F22 (leída de imagen) da **X = ∇^(1/3)/L, Z = ∇/B³, U = √(2 iE)** y con ellas se reproduce el cálculo indicativo de F22 (R/Δ 0,09–0,10 a Fn_∇ 1,9). Con las definiciones correctas M-S da **32,6 kN** (casco desnudo, 21 kn, C1) y no 64,8 kN: **el "dictamen" de A4-09 (M-S = cota superior inverosímil, +56 %) se retira**; la conclusión de C0 (Savitsky acotado como método de dimensionado) se mantiene, ahora respaldada por M-S.
**Resultado a 21 kn, C1, casco desnudo:** M1 **33,1** / M2 **32,6** / M3 **34,3** kN (media 33,3; dispersión entre métodos ±2,5 %). C5: 29,4 / 31,8 / 29,5; C7: 27,8 / 30,8 / 27,5. Acuerdo notable pero **no reduce la incertidumbre absoluta (±20–30 %)**: dos de los tres métodos están extrapolados. Sensibilidad M2: iE 10–20° → 29,5–33,7 kN; A_T/A_X 0,1–0,5 → 35,4–34,1; b 5,45 en vez de 5,17 → 32,3. M3: CDL 4,23 vs 4,33 → 33,6 vs 34,3. Trimado: NTUA 2,2–2,3° vs Savitsky τ 3,89° (acotado, conservador). F20 Fig. 46 (leída de imagen, p. 84 del PDF): factor de predicción de potencia (1+x) ≈ 1,03–1,06 a Fn_∇ 1,5–2,0 para 17–33 m (correlación modelo-buque; no aplicado, es del orden del margen).
**Curva de diseño (propuesta):** V ≥ 14 kn = M1; V < 14 kn (Savitsky inválido, Cv < 1) = M3 × [M1/M3 a 14 kn] (1,15–1,23) para continuidad: **"referencia / orden de magnitud"**, solo para la curva de rendimiento (C2.8), no para dimensionar. R_tot (casco + 12 % apéndices + aire; calma; limpio) C1: 0,5 kN a 2 kn, 4,5 (6 kn), 17,5 (10), 27,1 (12), 33,4 (14), 38,5 (21), 43,4 kN (26 kn); PE 4/14/90/167/240/416/580 kW. **No hay joroba de R(V) por encima de 14 kn** (R/Δ crece monótono; el pico de C_R en Fn 0,44 = 11,8 kn queda debajo de la rampa V²): el empuje de diseño es el de 21 kn.
**Apéndices:** estimación física [EST geometría: ejes 2,5 m × 0,10 m a ψ 13,8°, arbotantes, timones L·T/30 (F20), cubos, interferencia ×1,5]: 1,3 kN → 2,0 kN con interferencia = **6 %** de R_casco a 21 kn (3 % a 14 kn, 8 % a 25 kn) frente al **12 %** de C0 (3,98 kN). Propuesta: **mantener 12 % como cota de diseño** hasta tener planos de apéndices (A3); la diferencia (≈ 2 kN = 5 % de R_tot) es holgura potencial.
**Ensuciamiento:** +0,0004 de CA = +1,9 kN (+5,8 % R_casco): dentro del margen de servicio 15 %.
**Mar (adicional, orden de magnitud):** F08 (NTUA 3, Fig. 11): RAO Raw·L/(ρ g B² A²) pico ≈ 6 a λ/L 1,2–1,4, **solo Fn 0,34** (nuestro 0,78 fuera); forma lognormal supuesta [EST]; espectro Bretschneider; mar de proa pura. R_aw = 15 % de R_tot calma (el margen de servicio de C0) se alcanza con **Hs ≈ 1,0–1,35 m** (Tp 4–7 s) y 25 % con 1,25–1,7 m: el margen 15 % cubre ≈ el 80 % de los casos del Río de la Plata (Hs 0,6–1,4 m, perfil_operacional_local §6). Con Hs 4 m (4-17 4.3.2) R_aw da 25–80 kN (65–200 % de R calma, ±50–100 %): **a 21 kn no se mantiene con Hs 4 m**; la exigencia de la Ordenanza es v ≥ 14 kn (Agregado 2), que se verifica con A4-124 (C2.5). El "15–25 %" de A4-07 (fuente de A3 no verificada) queda como orden de magnitud consistente solo hasta Hs ≈ 1,3–1,7 m.
**Profundidad restringida:** Schlichting-Lackenby (ΔV/V = 0,1242 (A_x/h² − 0,05)^0,5 + 1 − tanh(g h/V²)^0,25; **[NV: de memoria; pedir a A2]**), válida Fn_h < 0,9: h = 30/20/15 m → pérdida de velocidad 0,3/1,7/3,9 %. Con h < 14,7 m a 21 kn Fn_h > 0,9 (crítico a h = 11,9 m, Fn_h = 1): **sin método aplicable**; riesgo señalado, no cuantificado; propuesta operativa: limitar a 14–16 kn en canales < 15 m [profundidades de Bahía Blanca/Río de la Plata: NV, pedir a A2].
**Corriente:** no cambia R(V_agua) sino la velocidad sobre fondo: 2 kn en contra → V_fondo 19 kn, tiempo y combustible por MN +11 %; mantener 21 kn sobre fondo exige 23 kn de agua (R +5 %, PE +15 %). Valor de corriente [NV]. **Remolque:** no aplica como requisito (bollard en C2.8).
**Sin cambio de C0:** R_tot 38,5 kN se confirma. Cambios solo a proponer: apéndices (6 vs 12 %) y laguna a < 14 kn.

## A4-120 | C2.1 Pedidos y debate sobre resistencia — estado: propuesta
**Pedidos al Agente 2:** (1) Schlichting/Lackenby y el efecto de profundidad en semiplaneantes (Fn_h > 1; Savitsky, Molland); (2) profundidades de canal y corrientes de marea de Bahía Blanca y Río de la Plata (SHN); (3) Mercier-Savitsky 1973: Tabla VI original y límites de iE/A_T/A_X (F26 ilegible); verificar mis definiciones de X, Z, U contra el informe SIT-DL-73-1667; (4) Blount-Fox 1976 y Series 62 (Radojčić 2014) para un tercer método con base en datos de planeadoras; (5) planos de apéndices (A3).
**Debate con A3 (C2.1.3, suyo = NTUA formal/Holtrop/Fung):** mi M3 es un contraste propio, **no sustituye** su cálculo NTUA; le pido que (a) revise las definiciones de M-S corregidas (errata), (b) calcule la A_T/A_X y el iE con su criterio y compare con los míos (17,0° / 0,63), (c) confirme CDL con Lw y ∇ de C1 (4,33 y no 4,59/4,63: ese es a T 0,98 sin asiento), (d) los apéndices del arreglo (ejes expuestos 2,5 m, arbotante en x 2,4, timones). Si su R difiere > 10 % de 33–34 kN a 21 kn se debate (ronda 1 pendiente).

## A4-121 | C2.2 Estela w(V), deducción t(V), η_H, η_R por 3 métodos — estado: **propuesta (A3 revisa; la alumna decide el valor de P)**
`calculos/agente4/c2_propulsivos.py` → `c2_salida/c2_propulsivos.txt/.csv`. Fn = V/√(g Lw); Fn(21 kn) = 0,78; M = Lw/∇^(1/3) = 6,13.
**Métodos:** **(N) NPL Bailey 1976 (F20; leí yo las Figs. 43–45 del PDF, págs. 81–83):** curvas medias de los autores a modelos autopropulsados bihélice, ejes 5–12,5°, M ≈ 6, sin cuña; **lectura gráfica ±0,02 (w), ±0,03 (t, P); dispersión de puntos ±0,04–0,05; n ≈ 10–15 puntos por curva (conteo visual); no son regresiones (sin R²)**; Fn 0,3–1,1; casco redondo CB 0,397 (el nuestro doble pantoque 0,335); sin corrección de escala. **(H) Holtrop-Mennen 1982 bihélice (F48):** R² y n no informados, buques de desplazamiento ⇒ **orden de magnitud**. **(B) física:** capa límite turbulenta de placa plana (perfil 1/7) bajo el fondo en el disco (huelgo punta–casco 0,198 m > δ = 0,13 m a 21 kn) ⇒ w_BL ≈ 0 (solo w).
| V kn (Fn) | w_T NPL | t NPL | P = η_Hη_R NPL | η_H NPL | η_R implícita | w H | t H | η_R H (P/D 1,2) | P H |
|---|---|---|---|---|---|---|---|---|---|
| 12 (0,45) | +0,008 | 0,080 | 0,871 | 0,928 | 0,94 | 0,020 | 0,032 | 0,998 | 0,986 |
| 16 (0,60) | −0,004 | 0,038 | 0,876 | 0,958 | 0,92 | 0,020 | 0,032 | 0,998 | 0,985 |
| 21 (0,78) | −0,017 | 0,020 | **0,883** | 0,964 | 0,92 | 0,019 | 0,032 | 0,998 | 0,985 |
| 24 (0,89) | −0,022 | 0,015 | 0,888 | 0,964 | 0,92 | 0,019 | 0,032 | 0,998 | 0,985 |
(< 10,8 kn / Fn < 0,4 NPL extrapolado: t sube a ≈ 0,12–0,16 hacia Fn 0,3.) Holtrop casi no depende de V (solo vía C_V); sensibilidad P/D 1,0–1,4: P_H 0,97–1,00.
**Discrepancia central:** C0 (A4-07) supuso η_H = η_R = 1,00; Holtrop da P = 0,99 (compatible); **NPL, el único dato medido de bihélice con ejes inclinados y M ≈ 6 del repo, da P = 0,88 ± 0,03 a 21 kn** (w ≈ 0, t ≈ 0,02 → η_H 0,96; η_R implícita 0,92). Posible causa: la η_R del modelo con eje inclinado y flujo oblicuo (no hay dato propio de ψ 13,8°: los ejes de NPL llegan a 12,5°). **Propuesta:** P_diseño = 0,88–0,93 para dimensionar la potencia (0,88 cota conservadora; 1,00 cota optimista); valor definitivo con ensayo de autopropulsión/CFD. Impacto en MCR en A4-123. Además: la estimación física w ≈ 0 respalda w_T ≈ 0 (NPL y Holtrop difieren < 0,04 en w, no es la fuente de la discrepancia).
**Estela w y t "en función de V":** w_T(V) casi constante (−0,02…+0,01); t(V) decrece con V (0,08 a 12 kn → 0,02 a 21 kn): la hélice trabaja a menor deducción a velocidad de servicio; a bollard (V = 0) t no está en las fuentes [NV].

## A4-122 | C2.2 η_mecánica — estado: propuesta
M1: η_S 0,98 × η_G 0,97 = 0,951 (C0, A4-07; [EST]). M2 por componente: reductor angular 2 etapas 0,985² = 0,970 × línea de ejes 0,985 = 0,955 [NV: valores típicos de catálogo, sin fuente en `fuentes/`]. **Se mantiene 0,951**, banda 0,94–0,97 (±1,5 %). Ni F49 ni F50 dan eficiencias: **pedido a A2** (ZF 2050 A: ficha de rendimiento; el kW/rpm de la hoja no la incluye). A carga parcial (< 30 %: 6–10 kn) η_G baja 1–2 puntos.

## A4-123 | C2.6/C2.5 (previo) Impacto del motor/reductor reales y de P sobre C0 v13 — estado: **propuesta para A3 y la alumna (NO APLICADO en C0)**
`calculos/agente4/c2_impacto_motor.py` → `c2_salida/c2_impacto_motor.txt`.
**(1) Peso (F49/F50):** C0 v13 motores+reductores 2,958 t (= 1 038 kW × 2,85 kg/kW; el valor usa 1 038 y no 1 102 kW). Real: D16 MH 1 624–1 750 kg (RC 1 945) + ZF 2050 A 350 kg, ×2 = **3,95–4,20 t (4,59 t con RC)**: +0,99 a +1,24 t (+33–42 %); kg/kW 2,95–3,18 (RC 3,53) vs 2,4 supuesto. Efecto (sumado sin margen): Δ 32,91 → **33,90–34,15 t (+3,0–3,8 %)**, LCG −0,013 a −0,016 m (grupo en x 7,75), KG −0,014 a −0,018 m, **R +3,1–3,9 %, MCR requerida +3,1–3,9 % (965 → 994–1 002 kW)**. Pesos "secos" [NV]. Si el margen de diseño de 15 % (3,54 t) absorbe el aumento, la rosca no cambia: decide A3/alumna (modo SUMA de A4-07 pide sumar y recalcular).
**(2) Reductor ZF 2050 A 10° (F50) vs 6° de C0:** el ángulo de salida es fijo 10° respecto del eje del motor; para ε 7,85° el motor se inclina 2,15° (límite del D16 MH [NV]); si no, ε = 10° ⇒ ψ 15,8°, η_o −0,54 % [EST A4-30: 0,25 %/°]; R sin cambio (−0,4 %). La caja de F50 es de 589 × 640 × 575 mm (L × B × H), 350 kg, mayor que la clase ZF 665 supuesta: A3 reverifica descenso (0,38 m EST), huelgos 0,13/0,14 m y ε. Capacidad: a 1 900 rpm Medio 716 kW, Continuo 591 kW ≥ 551 kW (margen 7 % continuo): **cumple**. Par de entrada 2 769 N·m; salida 6 234 N·m (844 rpm).
**(3) rpm:** D16 MH 551 kW está a **1 900 rpm** (no 2 100): con i estándar 2,467 la hélice gira a **770 rpm** (−9,4 % vs 850 de C0); 844 rpm exige i = 2,250 "especial" [NV plazo/costo]; el óptimo de A4-30 (800–850 rpm, D 0,90) se desplaza ⇒ C2.4 (D 0,95–1,0 o i especial).
**(4) Rating:** 551 kW es "rating 2, servicio medio" a 1 900 rpm; F49 anota "RC: 516" [NV: significado]; con 2 × 516 = 1 032 kW instalados el margen cambia (tabla). Pedir a A2 la curva de par y el rating continuo.
**(5) MCR requerida total (kW), base 1 102 kW instalados** (MCR = P_B,calma × 1,15 / 0,90, PE de A4-119): Δ 32,9 t: η_o 0,58: P 1,00 → 965 (−12,5 %), P 0,93 → 1 037 (−5,9 %), **P 0,88 → 1 096 (−0,5 %)**; η_o 0,62: 902 / 970 / 1 025. Con motores reales (Δ 34,0 t): η_o 0,58, P 0,88 → **1 133 kW (+2,9 %: NO cubre)**; P 0,93 → 1 072 (cubre −2,7 %); η_o 0,62, P 0,88 → 1 060 (cubre). Con 1 032 kW (rating continuo 516, NV) solo cubre con P ≥ 0,93 y η_o 0,62.
**Conclusión/propuesta:** (a) no se reabre C0 todavía: la potencia de 2 × 551 kW **cubre solo si η_o ≥ 0,60 o P ≥ 0,93**; el caso crítico (η_o 0,58, P 0,88, motores reales) falta 2,9 %; (b) A3 revisa el peso de motores (+1,0–1,2 t; rosca/LCG/arreglo y sala de máquinas: D16 MH ≈ 1,6–1,75 t por unidad) y el descenso del ZF 2050 A; (c) la alumna decide el rating de referencia (551 vs 516) y si se acepta i especial 2,25; (d) C2.4 (Bp–δ con B-series, F45) fija η_o: si η_o ≥ 0,62 no hay que reabrir C0 (A4-95 aplica solo si cambia arreglo, pesos o potencia: el peso de motores sí cambia ⇒ **reapertura formal de C0 v13 → v14 propuesta si A3 y la alumna aceptan los pesos reales**).

## A4-124 | Pedidos y siguientes pasos (C2 ronda 1) — estado: propuesta
**Pedidos al Agente 2:** los de A4-120 y A4-122, más: (6) rating continuo/curva de par del D16 MH y límite de inclinación longitudinal (manual Volvo 47708488); (7) peso con fluidos; (8) apunte de cátedra de performance (R8) vía A1/alumna; (9) verificar mis lecturas de F20 Figs. 43–45 (A4 las leyó del PDF, págs. 81–83) y, si es posible, digitalizarlas; (10) Burrill/Keller y B-series (F45/F46) ya están: A4 los usa en C2.4.
**Siguiente (ronda 2):** R(V) final y T por hélice (C2.1.5), Bp–δ con B-series y P de diseño (C2.4), potencia y márgenes (C2.5), selección y régimen (C2.6–2.7), performance 0–Vmax (C2.8). **Autocrítica:** (1) la errata de resist2.py estuvo vigente en A4-09; (2) M2 y M3 son extrapolados: su acuerdo con M1 (±2,5 %) no prueba exactitud; (3) la RAO de mar tiene forma supuesta y Fn distinto; (4) las lecturas gráficas de NPL tienen ±0,03; (5) Schlichting de memoria; (6) los apéndices físicos usan geometría estimada.
