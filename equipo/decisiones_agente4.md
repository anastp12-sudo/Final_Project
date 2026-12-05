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
