# Decisiones de diseño – Agente 3 (C0 partes 1 y 2)

**Actualización C0.4 (2026-12-05) – decisiones de la alumna (Ana)**: (1) **puerto de asiento: BAHÍA BLANCA**, con operación también en el Río de la Plata ⇒ **LOA 21 m** (Agregado 2 exige 21 m en ambas zonas); A3-01 queda corregida por A3-23 (el puerto ya no es Buenos Aires). (2) **No se usa el combustible del Excel de Ana** (origen desconocido): ver A3-24. (3) Arreglo general C0.4.1/C0.4.5: A3-25…A3-30 al final de este archivo (`calculos/agente3/c04_arreglo.py`, salidas en `calculos/agente3/salida_c04/`).

**Actualización C0.3 (2026-12-05)**: ratificación de A4-07…A4-12 y definición del casco (A3-16…A3-22, al final de este archivo; código `calculos/agente3/casco.py`, `c03_ajuste.py`, `c03_genera.py`, salidas en `calculos/agente3/salida_c03/`). Los valores de CB/CP/CM/CWP, T y francobordo de A3-11/A3-13 quedan reemplazados por los de A3-19/A3-20.

**Actualización C0.1.8 / C0.2.12 (2026-12-05)**: por decisión de coordinación, mientras la alumna decide (A: 18,5 m vía 4.3.3; B: 21 m Río de la Plata, Agregado 2; C: 18,5 m Quequén/Mar del Plata) el equipo avanza con la **Opción B: LOA 21,0 m** (secciones A3-11 a A3-15 y "Para el Agente 4" abajo). Las decisiones A3-05 a A3-09 conservan los valores de la Opción A como alternativa paramétrica (también reproducida en `c0_cierre_opcionB.py`).

Estado de todas las decisiones: **propuesta** (pendiente de debate C0.1.8 / C0.2.12 con el Agente 4 y de revisión de la alumna donde se indica).
Cálculos reproducibles: `calculos/agente3/c0_muestra.py` (muestra), `c0_regresiones.py` (+ `c0_regresiones.json`, gráficos `reg_*.png`), `c0_dimensiones.py` (régimen, dimensiones, coeficientes, verificaciones). Ejecutar con `cd calculos/agente3 && python3 c0_regresiones.py && python3 c0_dimensiones.py && python3 c0_cierre_opcionB.py` (este último importa, sin editarlos, los módulos de `calculos/agente4`; salida en `salida_cierre.txt`).

## Decisiones

### A3-01 | C0.1.2 | Zona de operación y puerto de asiento
- **Valor**: zona principal **Río de la Plata** (incluye Zona de Espera y Alijo), puerto de asiento **Buenos Aires (Dársena Norte / Puerto Madero zona norte)**, con servicio a la Recalada y al canal exterior de acceso. Estado de mar de diseño: Beaufort 6 / Hs 4 m (Ord. 4.3.2, "Marítima o Río de la Plata") para el comportamiento marinero; Beaufort 5 / Hs 2 m en el Río de la Plata interior. Navegación: costera (fb = 75·Lw + 230 mm).
- **Justificación**: es la zona de mayor demanda de practicaje (F02), la que impone las exigencias más duras del Agregado 2 (21 m / 14 kn) y la que condiciona el diseño más allá de Bahía Blanca (mismo valor); además los 300 MN de autonomía y los 21 kn pedidos por el armador son coherentes con recorridos largos hasta la Recalada. Distancias no verificadas (F02: "estimado"): se usan como parámetro, ver A3-05.
- **Alternativas evaluadas** (ver A3-02): Bahía Blanca (21 m/14 kn, igual de exigente); San Antonio Este/Deseado (16 m/12 kn) y Quequén/Mar del Plata (13 m/10 kn), que no exigen 21 m de eslora pero sí Lw ≥ 16 m por "navegación marítima" (4.3.3.4); Paraná/Uruguay (10 m/10 kn, Lw ≥ 6,5 m) con casco/mar completamente distintos al planteo del armador (21 kn, 300 MN).
- **Fuente**: Ord. 4-17 Agregado 2 y art. 4.3 (`contexto/normativa/`), F02 (`fuentes/perfil_operacional_local.md`).

### A3-02 | C0.1.2 | Criterio de eslora (Agregado 2 vs art. 4.3.3) — **CASO LÍMITE PARA LA ALUMNA**
- Se verificó en el PDF (pág. 6, imagen) la expresión de 4.3.3.1: **v/√Lw > 4** con v en nudos (a plena carga y 90 % de la potencia máxima de propulsión) y Lw en metros. Además 4.3.3.2 (RMS aceleración vertical en puesto de mando ≤ 0,275 g entre 60 y 80 % de la velocidad mínima, mar de proa), 4.3.3.3 (RMS de rolido ≤ 6° con mar oblicuo), 4.3.3.4 (Lw ≥ 16 m para Río de la Plata y navegación marítima). Todo "mediante programas informáticos".
- Opciones:
  - **Opción A (propuesta)**: LOA = 18,5 m (Lw = 17,2 m), basada en el Modelo 1 (ORC 181) y la regresión. Se invoca 4.3.3 para apartarse de los 21 m del Agregado 2. Con 21 kn: v/√Lw = 5,06 > 4 (OK); Lw = 17,2 ≥ 16 (OK). **Falta demostrar** 4.3.3.2 y 4.3.3.3 con software de comportamiento en olas (Savitsky-Brown 1976 aporta una estimación de aceleración vertical, pero no es un programa de seakeeping completo): queda como riesgo/tarea para C1–C3 o para consulta a la cátedra.
  - **Opción B (conservadora)**: LOA = 21 m (Lw ≈ 19,5 m; B 6,0; T 1,62; D 2,45; Δ ≈ 36,5 t; P ≈ 1300 kW), cumple el Agregado 2 sin demostración. Costo: ~25 % más desplazamiento y potencia, y se aparta de los modelos de Ana (los tres < 19 m).
  - **Opción C**: zona con eslora exigida < 21 m (San Antonio Este/Deseado 16 m; Quequén/Mar del Plata 13 m): cumple el Agregado 2 con LOA 18,5 m sin demostración, pero la actividad cae lejos de la zona de mayor demanda y se mantiene Lw ≥ 16 m.
- **Observación importante**: ni el Modelo 2 (Lw 14,94 m) ni el Modelo 3 (Lw ≈ 13,65 m) cumplen Lw ≥ 16 m para Río de la Plata/marítima; solo el Modelo 1 (Lw 17,4 m) lo cumple. Cualquier lancha de ~15–16 m de LOA queda fuera de la zona marítima/Río de la Plata.
- **Decisión que debe tomar la alumna (o consultar a la cátedra)**: aceptar la Opción A (con compromiso de demostrar 4.3.3.2–.3) o pasar a la B (21 m). El resto del trabajo está parametrizado: cambiar LOA reproduce todo con `c0_dimensiones.py` (la opción B ya está calculada en la sensibilidad).

### A3-03 | C0.1.5 | Perfil operacional de los modelos y adecuación local
- **Modelo 1 – Hart Marine / Pantocarène ORC 181.P-sr**: LOA 18,55, L casco 18,00, Lw 17,40, BOA 6,14, B casco 5,50, D 2,30, T 1,55 m; 2 × 535 kW, 27 kn, 3 tripulantes + 8 prácticos (= 11 personas, igual al requerimiento del armador); casco CVR/GRP, clasificación BV "HSC", autoadrizante, caseta suspendida; Ana: Δ 28 t, 3000 L; 2 hélices; cubierta de proa sin borda con defensa perimetral; dos motores en sala central, auxiliares y gobierno a popa, tanques de aguas negras/grises bajo piso; 1 inodoro; 2 salidas (popa y lateral).
- **Modelo 2 – ORC 156.P-se**: LOA 16,00, Lw 14,94, B 5,39, D 2,11, T 1,42; 2 × 412 kW, 25 kn, 2 + 7 personas; misma filosofía; no alcanza 11 personas ni Lw 16 m.
- **Modelo 3 – Cheoy Lee 15 m Pilot Launch**: LOA 15, Lw 13,65, B de trazado 4,40, D 2,33, T 1,35; 2 × 357 kW (C18, 714 kW total), 25 kn máx., 2 + 8; casco duro de aluminio con borda alta/defensa, cabina corta a proa y cubierta de popa libre con dos escotillas de motores; Lw insuficiente.
- **Ciclo de operación local** (zona A3-01), cifras ESTIMADAS (F02, no verificado; se parametriza la distancia d al buque): puerto → punto de embarco (d) → embarco/desembarco de prácticos (≈ 20–30 min por maniobra, 6–8 kn) → regreso. Con d = 40 MN: 1,9 h a 21 kn por tramo, ≈ 4,3 h por ciclo; con d = 120 MN (extremo hasta la Recalada, 300 MN = 2 × 120 MN + reserva 20 %): ciclo 11,4 h + maniobras. Viaje redondo > 1 h ⇒ inodoro y lavabo obligatorios (4.6.3).
- **% de tiempo**: ≈ 75–80 % del ciclo a 21 kn (tránsito), 10–15 % a 8–12 kn (canal/puerto), 5–10 % maniobra a baja velocidad (embarco). Sirve de base a Agente 4 para el perfil de combustible de A4 (C0.2.10) (la autonomía de 300 MN a 21 kn queda dimensionante).
- **Condiciones de carga** (para C1 y C0.2.12): (1) plena carga a la salida (11 personas con equipaje, 100 % consumibles); (2) llegada (11 personas, 10 % consumibles); (3) media carga (50 % consumibles) para el francobordo de 4.3.1.2; (4) rosca. Los valores de masas los define el Agente 4 (C0.1.7).
- **Adecuación local**: casco y motores del Modelo 1 en agua dulce/salobre del Río de la Plata (ρ ≈ 1,000 t/m³ en el cálculo de ∇, caso conservador); defensa de proa para el costado del buque; cubierta de embarco continua sin borda (4.4); escalera de práctico entre el primer tercio y la mitad de la eslora del buque (referencia Dec. 405/2007 Uruguay, F02); calado ≤ ~1,5 m compatible con el canal de acceso (pendiente de confirmar con cartas SHN).

### A3-04 | C0.1.6 | Aspectos adoptados de cada modelo
| Aspecto | Modelo | Motivo |
|---|---|---|
| Dimensiones principales y relaciones (L/B, B/T, D) y capacidad 3 + 8 personas | M1 (ORC 181) | Misma dotación que el armador; Lw 17,4 > 16 m; coincide con regresión (A3-07) |
| Arreglo: caseta única con timonera a proa, 8 butacas de prácticos, cubierta de proa libre para embarco | M1 y M2 | Visibilidad de la zona de embarco (4.6.1) |
| Dos motores en una sala de máquinas central, dos líneas de ejes, auxiliares y gobierno a popa | M1 y M2 | Dos vectores (4.7.1), accesibilidad, doble plano de popa para dos timones (4.10) |
| Defensa perimetral de goma, cubierta sin borda | M1 (y M2) | 4.4: cubierta de embarco continua sin borda |
| Aguas negras/grises y baño | M1 | 4.6.3 |
| Hélices de paso fijo FPP en ejes inclinados con skeg/apéndices de proteccion | M1/M2 | Requerimiento del armador (paso fijo) |
| Casco duro con pantoque y deadrise variable (CVR) | M1/M2 | Semiplaneo a 21 kn |
| Cabina corta con acceso a cubierta de popa / escotillas de motores | M3 | Mantenimiento de motores (C0.4.5) |
| NO se adopta: LOA ≤ 16 m (M2/M3) | M2, M3 | Lw < 16 m (4.3.3.4), 7 personas en M2, borda alta en M3 (contradice 4.4) |
- Material: los modelos 1–2 son GRP; la muestra de Ana tiene aluminio (≈ 55 %), GRP y acero. Decisión de material para el debate C0.1.8 (aluminio propuesto por mayor frecuencia en 16–22 m y mejor relación de peso en rosca).

### A3-05 | C0.2.3 | Regresiones (muestra combinada)
- Muestra: Ana (34 lanchas) + 12 filas adicionales de F01 no duplicadas; filtro 14 m ≤ LOA ≤ 23,5 m. **Excluidos**: Kitset (12 m, waterjet), Rubani 1 / Pilot 19 m / HD 200 F (acero, 16–20 kn, desplazamiento), NASAI P14 (T/D incoherentes), Safehaven 42 (13,2 m), BWB Pilot 160 (hielo, 58 t); valores T = 0 o incoherentes (Vigor 56, Pilot crew 17 m, Megalodon) y T < 0,9 m (waterjets de poco calado) fuera de la regresión de T; Naiad 21 t (peso en rosca) fuera de la de Δ; BWB 180 (1 motor) fuera de la de potencia.
- Resultados (LOA en m; ver `c0_regresiones.json`, `reg_*.png`):
| Relación | Ecuación | R² | n | σ | Valor en LOA = 18,5 |
|---|---|---|---|---|---|
| B (BOA)–LOA | B = 0,2259·LOA + 1,300 | 0,62 | 40 | 0,38 | 5,48 m (B/LOA medio 0,300 ± 0,022) |
| T–LOA | T = 0,0543·LOA + 0,467 | 0,29 | 29 | 0,20 | 1,47 m |
| D–LOA | D = 0,0589·LOA + 1,203 | 0,28 | 12 | 0,20 | 2,29 m |
| Lw–LOA | Lw = 1,110·LOA − 3,488 | 0,93 | 12 | 0,72 | 17,04 m (Lw/LOA medio 0,906) |
| Δ–LOA | Δ = 0,1857·LOA^1,734 | 0,38 | 11 | 4,1 t | 29,3 t |
| P instalada–LOA | P = 87,8·LOA − 525 | 0,42 | 34 | 237 kW | 1099 kW |
| Pilotos–LOA | n = 0,295·LOA + 2,46 | 0,10 | 36 | 1,9 | 7,9 (personas 9,9) |
| Combustible–LOA | C = 288,8·LOA − 2194 | 0,24 | 32 | 1070 L | 3150 L |
| Autonomía–Combustible | Aut = 0,0711·C + 70,8 | 0,48 | 10 | 105 MN | 3000 L → 284 MN |
- Lectura: la muestra confirma B/LOA ≈ 0,30 y Lw/LOA ≈ 0,91–0,93; Δ y T tienen dispersión alta (mezcla de material, plena carga y rosca, T con o sin hélices). Personas–LOA no correlaciona (la capacidad la fija el servicio, no la eslora): se fija en 8 + 3 (armador). Consumo medio de la muestra ≈ 11 L/MN (rango 5–17); con 300 MN → ≈ 3300 L (± 25 %); lo calcula el Agente 4 en C0.2.10 con consumo específico real.
- Método combinado (recomendado por la consigna): regresión + Modelo 1 (ORC 181 publicado, que cae sobre la regresión). Métodos publicados: Radojčić et al. 2026 (régimen), Larsson-Eliasson (LCB/fineza), Savitsky (potencia, a cargo de Agente 4) (F03).

### A3-06 | C0.2.4 | Régimen de navegación a 21 kn
- Con Lw = 17,2 m, Δ = 29 t (∇ = 29,0 m³ a ρ = 1,000; 28,3 m³ a ρ = 1,025): **Fn = 0,83; Fn∇ = 1,97; Cv = V/√(g·b) = 1,55; v/√Lw = 5,06 kn/m^0,5**; Lw/∇^(1/3) = 5,60.
- Criterio de F03 (Radojčić 2026): semiplaneo si Fn_L > 0,65 y Fn∇ < 3,0 ⇒ **semiplaneo** (planeo requeriría Fn∇ > 3). Se encuentra después de la "joroba" (Fn ≈ 0,5, ≈ 13 kn) con trimado ya decreciente.
- **Método de potencia sugerido al Agente 4**: Savitsky con corrección/verificación cruzada con Compton o Series 62 (Fn∇ ≈ 2: el límite inferior de validez de Savitsky; Cv 1,55 > 1,0 queda dentro del rango). Holtrop no aplica (F03).
- Verificación 4.3.3.1: v/√Lw > 4 se cumple para v ≥ 16,6 kn (con Lw 17,2); como v debe medirse al 90 % de la potencia máxima y 21 kn está ya pedido con margen según 4.11, el Agente 4 debe confirmar en C0.2.13 que a 90 % de MCR v ≥ 21 kn.

### A3-07 | C0.2.5 | Dimensiones principales (propuesta, Opción A)
| Variable | Valor | Origen |
|---|---|---|
| LOA | **18,50 m** | Modelo 1 (18,55) y regresión (usa 18,5) |
| Lw (flotación, plena carga) | **17,20 m** | Lw/LOA = 0,93 (M1: 0,938; regr.: 17,04) |
| B (manga de trazado, casco) | **5,45 m** | B/LOA = 0,295; regresión 5,48; M1: 5,50 |
| BOA (con defensas) | 6,00 m (≈ +0,55 m) | M1: 6,14 |
| b (manga en flotación) | **4,95 m** | b ≈ B − 0,5 m (flare/pantoque); M1 ≈ 5,0 |
| T (calado total, incluye hélices/skeg) | **1,50 m** | regresión 1,47; M1 1,55 |
| T de trazado en casco (quilla–flotación) | 0,95 m | calculado (c0_dimensiones.py) con CP 0,68, deadrise 20° |
| D (puntal de trazado en sección media) | **2,30 m** | regresión 2,29; M1 2,30 |
| Δ preliminar | **29,0 t** | regresión Δ–LOA = 29,3 t; M1 28 t |
- Verificaciones: Lw/∇^(1/3) = 5,60 > 4,2 OK (margen holgado; el criterio está pensado para cascos más pesados); Lw/b = 3,47 con 3 < Lw/b < 5 OK; B/T(total) = 3,63; LOA/D = 8,04; Lw ≥ 16 OK; Agregado 2: eslora total 21 m NO cumple por 2,5 m ⇒ requiere 4.3.3 (ver A3-02).
- **Cierre de Δ**: este Δ es **preliminar por regresión**. El cierre Δ = peso en rosca + porte bruto (+ T obtenido vs. T de diseño) se hace en el debate conjunto **C0.2.12** con el Agente 4; si no cierra se itera L, B, CB y pesos con `c0_dimensiones.py`.

### A3-08 | C0.2.6 | Coeficientes, LCB y astilla muerta
| Coeficiente | Valor | Cálculo / base |
|---|---|---|
| CB = ∇/(Lw·b·Tcasco) | **0,36** | calculado con sección maestra en V (A_m = b·Tc − ½·b·rise) |
| CP = ∇/(Am·Lw) | **0,68** | adoptado: semiplaneo con popa de espejo (0,65–0,72, Larsson-Eliasson, F03; sin verificar) |
| CM = Am/(b·Tc) | **0,53** | calculado (deadrise 20° a mitad; chine inmerso en sección media) |
| CWP | **0,78** | adoptado: popa de espejo ancha en semiplaneo (0,75–0,82; sin verificar) |
- **LCB = −6 % Lw desde sección media = −1,03 m (a popa de Lw/2), es decir 44 % de Lw medido desde el espejo**: para Fn 0,8–0,9 la bibliografía de planeantes/semiplaneantes (Larsson-Eliasson, F03; no verificada en esta sesión) sugiere LCB 4–8 % a popa; con 44 % se obtiene fondo plano a popa y trimado bajo. Verificar con Savitsky que el LCG para trimado óptimo (≈ 3–4°) caiga en 42–46 % Lw desde el espejo.
- **Astilla muerta (deadrise)**: **16° en el espejo (popa)**, 20° a media nave (sección maestra para el cálculo), creciente a proa hasta ≈ 40–45° (entrada). Es un valor propuesto típico de cascos CVR de semiplaneo (≈ 15–20° a popa); el Modelo 1 no publica el dato (no verificado en el plano: la vista lateral muestra quilla con skeg y fondo en V). El Agente 4 puede usar β = 16° en Savitsky (ángulo en el espejo, β en el centro de presión puede tomarse 18–20° como corrección).
- Nota de convención: coeficientes con T de trazado del casco (0,95 m), NO con el calado total de 1,50 m (que incluye hélices y skeg). Con T total, CB = 0,23. Definir la convención de referencia al modelar (C0.3.1).

### A3-09 | C0.2.7 | Francobordo en proa y puntal
- Zona Río de la Plata ⇒ navegación costera: **fb = 75·Lw + 230 mm = 75·17,2 + 230 = 1520 mm** en la perpendicular de proa a media carga (4.3.1.2).
- Altura mínima de cubierta en la PP de proa sobre la línea base ≈ 1,47 + 1,52 = **2,99 m** (T media carga ≈ T − 0,03 m). Con **D = 2,30 m en media nave**, el sheer y el trimado de proa deben aportar ≈ **0,7 m**: verosímil (ORC 181: quilla recta, cubierta de proa con alto sheer; M1: D 2,30). En C0.3 verificar el francobordo real con el modelo (fb_real ≥ 1520 mm).
- Francobordo en media nave: 2,30 − 1,50 = 0,80 m (T total) o 1,35 m respecto del casco (T casco 0,95 m).
- Fuente: Ord. 4.3.1.2; cálculo en `c0_dimensiones.py`.

### A3-10 | Sensibilidad (opción B, LOA 21 m) — referencia
LOA 21 / Lw 19,5 / B 6,00 / b 5,45 / T 1,62 / D 2,45 / Δ 36,5 t; Fn 0,78; Fn∇ 1,89; Lw/∇^1/3 = 5,88; Lw/b 3,58; v/√Lw 4,76; fb proa 1693 mm; CB 0,34. (Fuente: regresiones evaluadas en LOA = 21 m, `c0_dimensiones.py`.)

### A3-11 | C0.2.5 / C0.2.12 | Dimensiones principales cerradas — **Opción B, LOA 21,0 m** (propuesta; recomendada mientras responde la alumna)
| Variable | Valor | Origen / criterio |
|---|---|---|
| LOA | **21,00 m** | Agregado 2 Ord. 4-17 (Río de la Plata/Bahía Blanca) |
| Lw (plena carga) | **19,50 m** | Lw/LOA = 0,929 (regresión Lw–LOA: 19,8; M1: 0,938) |
| B (trazado) / BOA con defensas | **6,00 m / 6,55 m** | B/LOA = 0,286 (media 0,30±0,02); regresión B–LOA da 6,04 m |
| b (flotación/pantoque, Savitsky) | **5,45 m** | b ≈ B − 0,55 (flare/pantoque), igual criterio que A3-07 |
| T casco (quilla–flotación) | **0,94 m** (agua dulce, ρ 1,000) | cierre de volumen con CP 0,68 y deadrise 20° en sección maestra |
| T con hélices/skeg (calado máximo) | **1,55 m** (calculado 1,54) | T casco + 0,60 (hélices Ø≈0,85 m con ejes inclinados + skeg); regresión T–LOA: 1,61 ± 0,20 |
| D (puntal de trazado, sección media) | **2,45 m** | regresión D–LOA 2,44; M1 escalado |
| Δ cerrado (rosca + porte bruto) | **31,8 t** (rosca 27,3 + DW 4,5) | `cierre.cerrar` de Agente 4 con estas dimensiones (A3-10 daba 36,5 t por regresión: **−13 %** → regresión sobreestima; la tabla de A4 pesa por grupos) |
| Volumen de carena ∇ | **31,8 m³** (ρ 1,000) / 31,0 m³ (ρ 1,025) | Δ/ρ |
| CB (casco, T casco) / CB (T total) | **0,32 / 0,195** | ∇/(Lw·b·T) |
| CP / CM / CWP | **0,68 / 0,47 / 0,78** | CP, CWP adoptados (semiplaneo, A3-08); CM calculado |
| LCB | **0,42 Lw desde el espejo = 8,19 m = −1,56 m (−8 % Lw) desde sección media** | pedido de A4 (A4-05): LCG calculado 0,420 Lw (8,18 m) ⇒ LCG = LCB |
| Deadrise | **16° espejo / 20° media nave / 19° en el CG** | sin cambios respecto de A3-08; entrada hasta 40–45° |
- **Cierre de Δ (iteración)**: se parte de las dimensiones, `cierre.cerrar(d)` itera Δ ↔ potencia ↔ porte bruto (10 iteraciones, tolerancia 0,001 t) y luego se despeja T casco tal que ∇ = Δ/ρ. Como Savitsky de A4 no usa T (solo b, β, Δ, LCG, KG), no hay lazo adicional: T es consecuencia de Δ y de CP. Si la alumna fija T por canal/calado (≤ ~1,5 m, A3-03) se sube CP o b; ver sensibilidad en `c0_cierre_opcionB.py`. **T obtenido 1,54 m vs T de diseño 1,55 m: cierra (±1 %).**
- **Verificaciones (todas OK)**: Lw/∇^(1/3) = 6,16 (> 4,2; 6,21 en agua de mar); Lw/b = 3,58 (3–5); v/√Lw = 4,76 (> 4); Lw = 19,5 ≥ 16; LOA 21 ≥ 21 (Agregado 2); V a 90 % MCR = 22,4 kn ≥ 21 kn (4.11); Fn 0,78, Fn∇ 1,94, Cv 1,48 ⇒ semiplaneo (Radojčić, F03). Lw/∇^(1/3) tan holgado indica que el criterio no condiciona; condiciona Lw/b ≥ 3 (b no debería superar 6,5 m) y v/√Lw.
- **Francobordo en proa (4.3.1.2)**: fb = 75·19,5 + 230 = **1 692 mm** a media carga (T media carga 1,517 m por consumibles al 50 %) ⇒ cubierta en PP ≥ 3,21 m sobre línea base ⇒ con D = 2,45 m, sheer + asiento de proa ≈ **0,76 m** (A: 0,67 m): razonable para casco con quilla recta y cubierta de proa con sheer pronunciado (a verificar en C0.3 con el modelo).
- GM indicativo (KMt de A4 − KG 1,69 m) ≈ 3,3–3,5 m: **muy alto**; indica rolido rápido/incómodo (período corto) y requerirá chequeo de 4.3.3.3 si se pasa a A; en B el cuadernillo C1 definirá si se aumenta KG (superestructura) o se reduce el b. [Estimación de A4, no calculada con carena real.]

### A3-12 | C0.1.8 | Especificación técnica ampliada (propuesta, Opción B)
**Requisitos de la cátedra / armador (C0 y Ord. 4-17)**
- Servicio de practicaje: transporte de 8 prácticos + 3 tripulantes (11 personas), embarco/desembarco en mar; velocidad de servicio **21 kn** (4.11: con carga completa, calma, 90 % MCR) y autonomía **300 MN** a esa velocidad (con reserva); hélices de **paso fijo**; **2 motores** diésel (≥ 2 vectores de propulsión, 4.7.1).
- Eslora total **≥ 21 m** y velocidad ≥ 14 kn (Agregado 2, Río de la Plata); Lw ≥ 16 m (4.3.3.4); Lw/∇^(1/3) > 4,2 (4.3.1.1); 3 < Lw/b < 5 (4.3.1.3); fb proa = 75·Lw + 230 mm a media carga (4.3.1.2); v/√Lw > 4 (4.3.3.1).
- Cubierta de embarco continua y completa de proa a popa, sin escalones ni obstáculos, **sin borda** (regala ≤ 150 mm), pasillos ≥ 700 mm, pasamanos ≥ 900 mm (4.4); cintón perimetral y defensas fijas (botazos/medias cañas) más defensas flexibles/neumáticas (4.1.3); material no madera (4.1.2).
- **Pintado** (4.2.1): casco amarillo internacional RAL 1003; superestructura blanco RAL 9010; cubierta de señales sobre cabina naranja RAL 2005; cubierta gris grafito RAL 7024; letra "P" negra en amuras (4.2.2) y "PRACTICAJE" en mamparos laterales de cabina (4.2.3); señales IRAM 10005 (4.2.4).
- Timonera con visibilidad de la zona de embarco (4.6.1); butacas de ancho ≥ 400 mm (4.6.2.1); ≥ 2 puertas/salidas de emergencia (4.6.2.5); altura de cabina ≥ 1,98 m (4.6.2.8); **inodoro y lavabo** (4.6.3, viaje redondo > 1 h); 2 timones telecomandados (4.10); 2 baterías por motor y alternador por motor (4.9); equipamiento del Agregado 3.
**Requisitos adicionales adoptados del análisis operacional (A3-01..A3-04)**
- Zona: **Río de la Plata** (incl. Zona de Espera y Alijo), puerto de asiento Buenos Aires (Dársena Norte/Puerto Madero N); navegación costera/marítima; estado de mar de diseño **Beaufort 6 / Hs 4 m** (4.3.2), servicio en canal exterior hasta la Recalada (≈ 120 MN a 21 kn, autonomía 2 × 120 + 20 % = 300 MN).
- **Material: aluminio naval** (casco y superestructura; 5083-H116/H321 para chapa de casco y cubierta, 6082-T6 para perfiles y extrusiones; soldadura MIG, procedimientos calificados) [aleaciones propuestas por práctica de astilleros; verificar con Agente 2 cuando haya fuente]; ventaja ~10 t de rosca frente al acero (A4-02).
- **Tipo de casco: monocasco semiplaneante de pantoques duros (hard chine) en V**, deadrise 16° espejo / 20° media nave, quilla recta con skeg/protección de hélices, un pantoque con spray rails a definir en C0.3; calado máximo ≈ 1,55 m con hélices.
- **Propulsión**: 2 motores diésel (≈ 2 × 415 kW MCR, ver A4) + 2 reductores/inversores (ZF 665 o equivalente) + 2 líneas de ejes inclinados (≈ 6°) + 2 hélices de paso fijo de 5 palas; **2 timones** detrás de las hélices con mando hidráulico independiente; sala de máquinas central.
- Cubierta de proa libre de obstáculos para el embarco y de popa con escotillas al ras para motores (M3); acceso a cubierta de popa desde cabina; escalera/guías de práctico según costado del buque.
- Capacidad: 11 personas (8+3) con butacas; víveres para 1 jornada; agua dulce 150 L; aguas residuales 100 L; combustible ≈ 3 430 L de tanque.
- Condiciones de carga de proyecto: (1) salida plena carga; (2) llegada (10 % consumibles); (3) media carga (50 %) para fb; (4) rosca.
- Clasificación/normas: Ord. 4-17 y OM 3-79 (embarcaciones de alta velocidad, a confirmar aplicabilidad); BV/ABS "HSC" como referencia (M1).

### A3-13 | C0.2.12 | Condiciones para que la Opción B cierre (resumen)
Δ = 31,8 t ⇒ T casco 0,94 m ⇒ T total 1,54 m (≤ 1,6 m) ✔; LCG 0,420 Lw = LCB objetivo ✔; MCR 826 kW (2 × 413); combustible 3 429 L; KG 1,69 m. Sin incumplimientos normativos. Pendiente: GM alto, validez de Savitsky (Lk/Lw), hipótesis de ηD.

### A3-14 | Opción A (alternativa, 18,5 m vía 4.3.3) con Δ cerrado por Agente 4
LOA 18,5 / Lw 17,2 / B 5,45 / b 4,95 / D 2,30; **Δ cerrado = 27,0 t** (no 29,0 t por regresión: −7 %) ⇒ T casco 0,92 m / T total 1,47 m; CB 0,35; CM 0,51; LCB 0,42 Lw; fb 1 520 mm; MCR 737 kW. **Corrijo** A3-07/08: los valores a usar si la alumna elige A son estos (se adopta el cierre del Agente 4 por ser ascendente, por grupos, en vez de la regresión Δ–LOA con R² = 0,38). Incumple Agregado 2 por eslora (depende de 4.3.3.2–.3 con software de olas).

### A3-15 | Pedidos al Agente 2 / fuentes
No aparecieron fuentes nuevas en `fuentes/` durante este trabajo (INDICE.md sin cambios; F01–F04, N01). Siguen pendientes (ver abajo) las normas de aleaciones 5083/6082 y la cifra de Hs/estado de mar del Río de la Plata.

## Para el Agente 4 (valores finales propuestos, Opción B – LOA 21 m; estado: propuesta)
| Variable | Valor |
|---|---|
| LOA / Lw | 21,00 m / 19,50 m |
| B (trazado) / BOA / b (flotación, Savitsky) | 6,00 m / 6,55 m / 5,45 m |
| D | 2,45 m |
| T casco / T total con hélices | 0,94 m / 1,55 m |
| Δ (cerrado por `cierre.cerrar`, ρ 1,000 / 1,025) | 31,8 t ⇒ ∇ = 31,8 m³ / 31,0 m³ |
| CB (casco) / CP / CM / CWP | 0,32 / 0,68 / 0,47 / 0,78 |
| LCB | 0,42 Lw desde el espejo (8,19 m; −1,56 m desde sección media) |
| Deadrise | 16° espejo / 20° media nave / 19° en CG |
| Régimen | Fn 0,78; Fn∇ 1,94; Cv 1,48; v/√Lw 4,76; Lw/∇^(1/3) 6,16; Lw/b 3,58; fb proa 1 692 mm |
| Personas | 11 (8 prácticos + 3 tripulantes) |
- Con estos valores `Diseno(LOA=21, Lw=19.5, B=6.0, b=5.45, T=1.62→1.55, D=2.45)` reproduce el cierre de A4 (T no entra en Savitsky); conviene actualizar `OPCION_B_21M.T` a 1,55 m en `params.py`.
- Opción A (alternativa): LOA 18,5 / Lw 17,2 / B 5,45 / b 4,95 / T casco 0,92 / T total 1,47 / D 2,30 / Δ 27,0 t / CB 0,35 / CM 0,51 / LCB 0,42 Lw.
- Pedidos a A4: (1) confirmar con Compton/Series 62 el valor de R/Δ (Savitsky acotado Lk = Lw); (2) reportar MCR con ηo 0,58 y margen 15 % (895–945 kW, ver Debate) para elegir motor; (3) definir arreglo de pesos para que LCG = LCB 0,42 Lw ± 0,5 % (hoy 0,420: ya coincide).

## Pedidos al Agente 2
1. Distancias reales (SHN/Derrotero Argentino) entre Buenos Aires/Dársena Norte y la estación de embarque de Recalada/Zona de Espera, y a Bahía Blanca (para el ciclo de A3-03 y la autonomía).
2. Dato de **deadrise/astillamiento en popa** y de **CB/Cp/LCB** de lanchas de prácticos de 16–22 m (planos de líneas, Hart ORC, Camarc, Damen). Y desplazamiento a **plena carga** (no rosca) de las filas con "n/d".
3. Confirmación del criterio Lw/∇^(1/3) > 4,2 y de 4.3.3 con la Prefectura (procedimiento de autorización de eslora < 21 m) o antecedentes de lanchas de prácticos < 21 m en el Río de la Plata (opción A).
4. Fuente verificable para LCB/fineza de semiplaneantes (Larsson-Eliasson u otra) y para CP de la serie NPL/Compton.
5. Especificación de aleaciones navales de aluminio (5083-H116/H321, 6082-T6: propiedades, soldabilidad) y reglas de clasificación aplicables (BV/ABS/DNV HSC) para C3; y datos de oleaje (Hs, Beaufort) del Río de la Plata exterior.

## Debate con Agente 4
**Estado**: leídos `decisiones_agente4.md` y `calculos/agente4/` (importados, no editados). División: A3 = geometría, régimen, coeficientes, normativa de formas, especificación; A4 = pesos, potencia, porte bruto, KG/LCG.

**Acuerdos**
- (a) Δ por cierre ascendente (rosca + porte bruto) en lugar de regresión Δ–LOA: **acordado**; aplicado a A (27,0 t) y B (31,8 t). La regresión A3-10 (36,5 t) era 13 % alta.
- (b) LCB objetivo 0,42 Lw desde espejo: **acordado**; el cierre da LCG = 0,420 Lw en B (0,416 en A).
- (c) Material aluminio: **acordado** (A4-02); acero +10 t (+43 % en rosca).
- (d) Reserva de combustible 20 %, sfoc 0,215 kg/kWh, motores ≈ 2 × 400 kW: **acordado** como base; B ⇒ 3 429 L.
- (e) Perfil de carga A4-01 (95 kg por práctico con equipo, 85 kg por tripulante): **acordado**; 75 kg/persona es el valor IMO/SOLAS usual para pasajeros; para prácticos con equipo de embarco 95 kg es prudente. No verificado en fuentes (A4 ya lo pide al Agente 2).

**Objeciones / reservas**
1. **ηD = 0,62 (ηo 0,62, ηH = ηR = 1,00)**: es el valor más optimista razonable. A 21 kn con ejes inclinados 6°, hélices de 5 palas con Ae/A0 ≈ 0,6 (cavitación, Keller) y carga alta, ηo típico es 0,55–0,60; ηH = 1,0 supone w ≈ t, plausible, pero la corrección por inclinación (cos ε ≈ 0,995) y los soportes/timones ya van en apéndices. Sensibilidad (B): ηo 0,58 ⇒ MCR 895 kW (+8 %); 0,55 ⇒ 955 kW (+16 %). **Propongo dimensionar el motor con ηo 0,58** y mantener 0,62 como valor objetivo de proyecto de hélice (C2).
2. **Margen de servicio 10 %**: bajo para Hs 4 m / Beaufort 6 con proa al mar (resistencia añadida en olas típica 15–25 % a esta velocidad, más ensuciamiento en agua dulce/salobre). **Propongo 15 %** (871 kW; con ηo 0,58: 945 kW). Efecto en Δ: +0,7 t (+2 %).
3. **Consumo/autonomía**: la combinación P_B,serv + reserva 20 % + sfoc 0,215 es conservadora y coherente con 10–11 L/MN de la muestra (B: 3 429 L = 11,4 L/MN); sólo observo que al calcular todo el recorrido a 21 kn ignora que ≈ 20–25 % del ciclo se hace a 8–12 kn y en maniobra (A3-03): el 20 % de reserva cubre ese ralentí. Sin objeción; reportar también L/MN en cada caso.
4. **75 kg/persona**: sin objeción para pesos; **sí** conviene que en C1 (estabilidad) se use la condición con todos los prácticos en una banda o en cubierta (embarco) y que el criterio de pesos se contraste con la normativa de estabilidad que se elija; hoy sin fuente en `fuentes/`.
5. **KG/D = 0,72 (A) / 0,69 (B)** y GM indicativo 3,3–3,5 m: el KG está dentro del rango típico, pero el GM resultante es muy alto (KMt = KB + BM estimado con Cit 0,040): un casco de pantoques duros de manga 5,45 m y calado 0,94 m tiene BM elevado; con ese GM el período de rolido es corto y se compromete el confort/4.3.3.3 si se pasara a la opción A. **Objeción**: no usar este GM como resultado; calcular con las hidrostáticas del casco real en C0.3.3/C1.
6. **Savitsky al borde de validez (Lk/Lw = 1,0)**: se adopta Lk = Lw (conservador, +4 % de R). Acuerdo, pero pido contraste con Compton/Series 62 (Fn∇ ≈ 2); si el contraste da menos de −10 % de R, el motor se puede bajar.
7. **Rosca de B**: el casco aluminio K = 0,050 t/m³·Lw·B·D es proporcional al volumen de caja; B tiene 27,3 t (+4,5 t sobre A); la relación rosca/(LOA·B) = 0,217 t/m² está en línea con el Naiad 17,3 m (0,217) pero al borde inferior del rango GRP (0,27–0,29): riesgo de rosca subestimada ≈ +5–10 % (+1,4–2,7 t). Pido a A4 un análisis de Δ con rosca +10 %: MCR resultante (≈ 900 kW) debe quedar cubierto por 2 × 450 kW.
**Resultado del debate**: B se cierra con Δ = 31,8 t (sin objeciones al valor, pero con reservas 1, 2 y 7 que podrían subirlo a ≈ 33 t y MCR ≈ 950 kW). Estado: **propuesta, pendiente de respuesta de A4**.


---
# C0.3 – Perpendiculares, modelo de casco e hidrostáticas (Opción B, LOA 21 m)

## Debate con Agente 4 (ratificación de A4-07 a A4-12)
- **Ratificado** (estado: acordada): Δ de salida 34,88 t (rosca 29,64 + DW 5,25); ηo 0,58; margen de servicio 15 %; margen de rosca 15 % y motores 2,4 kg/kW; MCR 1 038 kW = 2 × 519 kW (clase DI13/D16MH, ZF 665); 4.11: 23,1 kn al 90 % MCR; Savitsky acotado como método de diseño y Mercier-Savitsky como cota alta (no se baja motor); 300 MN suficientes para 260 MN ida y vuelta; LCG 0,414 Lw (0,419 con tanque en 0,40 Lw); T casco 0,98 m. Mis objeciones 1, 2, 5, 6 y 7 quedan cerradas por A4-07/A4-09.
- **Observaciones (no cambian valores)**:
  1. T 0,98 m en A4-08 se calculó con ρ = 1,000 y CP 0,68 estimado. El casco real (A3-19) da **Δ = 34,90 t a T = 0,98 m en agua de mar 1,025** (error +0,05 %): con la forma lograda, el calado de diseño en mar es 0,98 m y en agua dulce (ρ 1,000) **0,991 m** (+1,1 cm; T total ≈ 1,59 m). El Río de la Plata es agua dulce/salobre (ρ ≈ 1,000–1,010 aguas arriba de la Recalada; salinidad creciente hacia el exterior): el efecto es +1 a +2 cm de calado, dentro del margen de T total 1,58–1,60 m. Se adopta como calado de diseño el de agua de mar (consigna de esta tarea) e informa el de agua dulce como calado máximo de canal.
  2. **Corrección propia**: en A3-09/A3-11 calculé la altura de cubierta en Ppr con T *total* (1,52 m, incluye hélices); el francobordo se mide desde la flotación, que está a T casco sobre la línea base. Con T media carga 0,955 m (Δ 32,96 t) la cubierta en Ppr debe estar ≥ 0,955 + 1,693 = **2,65 m**; se adoptó 3,05 m (fb 2 095 mm, +24 % sobre el mínimo) por mojadura de cubierta de proa y visibilidad de embarco. No se requería el sheer de 0,76 m que había supuesto.
  3. **LCB vs LCG**: LCB hidrostático = 0,4152 Lw (8,10 m); LCG A4 = 0,414 (salida) / 0,421 (llegada) ⇒ diferencia +0,1 % Lw (salida), asiento por popa/proa < 2 cm. Está dentro de ±1 % Lw: **no hace falta mover el tanque**; con tanque en 0,40 Lw (LCG 0,419) la diferencia es −0,4 % Lw, también válida. Preferible dejar el arreglo actual.
  2b. **Restricción de forma**: con b de pantoque 5,45 m y deadrise 16°–20°, un casco de pantoque paralelo a todo el largo da ∇ ≈ 44 m³ a T = 0,98 (Δ ≈ 45 t); para cerrar Δ 34,9 t fue necesario cerrar el pantoque en planta desde 0,30 Lw y **levantar la quilla 0,30 m en el espejo (rocker)**. Efecto sobre A4: b de pantoque medio entre 0 y 0,6 Lw = 5,15 m (máx. 5,45 m); β = 19,1° en el CG (x = 8,06 m). Savitsky con b = 5,45 queda del lado conservador en resistencia por fricción; pedir a A4 re-evaluar con b = 5,25 ± 0,2 m (sensibilidad) y con la quilla elevada a popa (ver Para el Agente 4).
  4. **GM**: KMt hidrostático = 4,86 m (KB 0,69 + BMt 4,17); GMt sólido con KG A4 1,65 m = **3,21 m** (sin superficie libre): sigue siendo muy alto (rolido rápido); no es resultado de C1.
  5. Volumen de apéndices (skeg, bocinas, timones, ≈ 0,3–0,5 m³ estimado) **no** está en ∇; si se contabilizan, el calado baja ≈ 0,5–1,5 cm. Pedir a A4 el volumen de apéndices en C0.4/C1.

## A3-16 | C0.3.1 | Perpendiculares, línea base y convención (acordar con A4/A5)
| Ítem | Definición adoptada |
|---|---|
| **Línea base** (z = 0) | canto inferior de la quilla en crujía en el tramo más bajo (x ≈ 10–11 m); la quilla sube 0,30 m en el espejo y hacia la roda. **T casco = 0,98 m** sobre la línea base; hélices/skeg bajan 0,60 m más (T total 1,58 m, no modelados) |
| **Ppr** | intersección de la roda (quilla/roda en crujía) con la flotación de diseño z = 0,98 m: x = **19,50 m** |
| **Ppp** | intersección del espejo con la flotación de diseño, x = **0**. Se adopta el espejo y no el eje de mechas porque los dos timones van detrás de las hélices con el eje de mechas a ≈ 0,40 m a proa del espejo (provisorio, C2) y así **Lpp = Lw = 19,50 m**, coincidente con la base de A4 (LCG "desde el espejo") |
| **Origen x** | Ppp, **positivo hacia proa**; y positivo a estribor; z positivo hacia arriba. Escora (+) = estribor abajo; asiento (+) = por popa. Cuaderna #n en x = 0,5·n m (#0 = Ppp … #39 = Ppr, #41 = x 20,5, tope de roda x = 20,89 m) |
| LOA | 21,00 m: de x = −0,11 (trancanil de popa por inclinación del espejo 4°) a x = 20,89 (tope de roda en cubierta) |
| **Eslora de reglas** | 96 % de la eslora en flotación al 85 % D (z = 2,083 m): L85 = 20,40 m ⇒ 0,96·L85 = **19,58 m**; Ppr–mecha = 19,10 m (menor) ⇒ **L_reglas = 19,58 m** (≈ +0,4 % sobre Lw) |
- En Maxsurf (Data > Frame of Reference / Coefficients): Perp. de popa = 0,000 m; Perp. de proa = 19,500 m; línea base = 0,000 (quilla); longitud para coeficientes = 19,50 m (Lpp); calado de diseño 0,98 m; densidad 1,025 (agua de mar) y 1,000 (dulce). Fuente: consigna C0 parte 3; cálculo en `c03_genera.py`.

## A3-17 | C0.3.2 | Modelo paramétrico del casco (hard chine) – `casco.py`
- Curvas guía: quilla/roda zk(x) (recta con rocker 0,30 m a popa en 14 m; ascenso potencial hasta Ppr; Hermite hasta el tope de roda con pendiente 2,4 ≈ 23° de caída de roda); **deadrise** β(x): 16° espejo, 18° (0,25 Lw), 19,1° en el CG, **20° media nave**, 27° (0,75 Lw), 38° (0,95 Lw), 43° en Ppr, 48° en la roda; pantoque en planta hc(x) con máximo 2,725 m (b = 5,45 m), espejo 0,92·hc_max y cierre de proa desde 0,30 Lw (exponente 1,6); **pantoque en altura** zc = zk + hc·tanβ (derivado ⇒ consistente con β); trancanil en planta hd(x) (B/2 = 3,00 m, espejo 2,79 m) y en altura zd(x) con **arrufo** (2,55 m en el espejo; 2,45 m mínimo en x = 9,75 m = D; 3,05 m en Ppr; 3,40 m en la roda); combado 0,06 m.
- Sección: quilla–pantoque–trancanil rectas (fondo en V y costado con **abanico** 10,5° en el espejo, 21,5° en media nave, 36° en x = 15 m: se abre hacia proa); espejo plano con **inclinación 4°** (tope hacia popa). Sin borda (el trancanil es el borde de cubierta, 0 mm).
- Cuadernas cada **0,5 m** (#0 … #41 + roda): `offsets_semimangas.csv` (semimangas a z = 0…3,5 cada 0,25 m + quilla, pantoque, trancanil y centro de cubierta por sección) y `offsets_puntos.csv` (formato largo: cuaderna, punto, x, y, z; #0 con x del espejo inclinado) en `salida_c03/`.
- API (`import casco as C; c = C.Casco()`): `c.seccion(x)`; `c.semimanga(x, z)`; `c.area_sumergida(x, calado, escora_deg, asiento_deg)` (área, centroide, perímetro mojado y polígono recortado, sirve para tanques); `c.poligono_seccion(x)`; `c.volumen(calado, escora, asiento)` (∇, LCB, TCB, VCB); `c.calado_para_volumen`, `c.calado_para_delta`; `c.hidrostaticas(T, rho, asiento_deg, KG)`; `C.secciones(c, paso)`. Verificado: volumen por polígonos vs fórmula analítica −0,03 %.

## A3-18 | C0.3.3 | Ajuste de forma (`c03_ajuste.py`)
- Parámetros fijados por criterio: rocker 0,30 m, hc_tr 0,92, p_c 1,6, s_a 0,20. Libres (mínimos cuadrados): x_ks = 6,0 m, m_k = 4,5, s_f = 0,30 ⇒ **Δ = 34,90 t vs 34,88 (+0,05 %), LCB = 0,4152 Lw vs 0,4165 objetivo (−0,13 % Lw)**, T casco 0,98 m. Los parámetros ajustados están en `casco_params.json` (leídos por `casco.py`).

## A3-19 | C0.3.3 | Hidrostáticas a la flotación de diseño (T = 0,98 m, ρ = 1,025, asiento 0, sin apéndices)
| ∇ m³ | Δ t | LCB m (Lw) | KB m | Awp m² | LCF m (Lw) | BMt m | KMt m | BMl m | KMl m | TPC t/cm | MTC t·m/cm | S m² |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 34,05 | 34,90 | 8,096 (0,4152) | 0,692 | 78,05 | 7,926 (0,4064) | 4,165 | 4,857 | 52,85 | 53,54 | 0,800 | 0,946 | 84,3 (sin espejo) |
- Coeficientes (Lwl 19,50 m, bwl 5,334 m): **CB 0,334, CP 0,710, CM 0,471, CWP 0,750** (A3-08 suponía 0,36/0,68/0,53/0,78; ahora son resultado del casco). Am (x = Lw/2) = 2,46 m². MTC con GML ≈ BML.
- Agua dulce ρ 1,000: Δ(T 0,98) = 34,05 t; T = 0,991 m para 34,88 t. Llegada (31,41 t): T 0,936 m, LCB 0,416 Lw (LCG A4 0,421). Media carga (32,96 t): T 0,955 m. Con escora a ∇ constante (5/10/20°): calado en crujía 0,968/0,934/0,810 m, TCB 0,33/0,60/1,02 m.
- Curvas para T 0,30–1,40 m cada 0,05: `hidrostaticas_mar_1025.csv`, `hidrostaticas_dulce_1000.csv`, `curvas_hidrostaticas_c03.png`. Para T < 0,6 m la flotación pierde la popa (rocker) y Lwl < Lw: CB, CP usan Lwl y bwl de cada T.

## A3-20 | C0.3.4 | Verificaciones normativas
| Criterio | Valor | Resultado |
|---|---|---|
| Lw/∇^(1/3) > 4,2 (4.3.1.1) | 6,02 | cumple |
| 3 < Lw/b < 5 (b = manga en flotación 5,334 m; con b de pantoque 5,45: 3,58) | 3,66 | cumple |
| v/√Lw > 4 (21 kn, Lw 19,5) | 4,76 | cumple |
| Francobordo en Ppr a media carga ≥ 75·Lw + 230 = 1 692 mm | 2 095 mm (cubierta 3,05 m, T 0,955 m) | cumple |
| Cubierta continua sin borda (4.4.4), sin escalones | trancanil C1 continuo, borda 0 mm | cumple |
| Verificaciones geométricas | hd ≥ hc, zc ≤ zd, pantoque fuera del agua desde x ≈ 17 m, deadrise 16/19,1/20° | OK |

## A3-21 | Archivos y uso (salida en `calculos/agente3/salida_c03/`)
`casco_3d.dxf` (R2010, m; capas SECCIONES, ESPEJO, CUBIERTA, LINEAS_AGUA, LONGITUDINALES (y = ±0,5…2,5), QUILLA_RODA, PANTOQUE, TRANCANIL, PERPENDICULARES, FLOTACION_DISENO; polilíneas 3D); `plano_lineas_c03.png` (cuadernas, perfil, planta); `curvas_hidrostaticas_c03.png`; `resumen_c03.txt` (salida completa). Reproducir: `cd calculos/agente3 && python3 c03_ajuste.py && python3 c03_genera.py`.
- **Límites**: forma preliminar en rectas por sección (sin superficie NURBS ni suavizado de pantoque); sin apéndices, spray rails ni skeg; la superficie del DXF es de líneas (importar en Maxsurf/Rhino como curvas y loft/Developable). **Riesgo**: el rocker de 0,30 m y el cierre temprano del pantoque son una solución de ajuste de volumen, y no un casco optimizado en resistencia; validar con Savitsky/CFD en C2.

## A3-22 | Pedidos al Agente 2
(1) Planos de líneas reales de lanchas semiplaneantes de 18–22 m (rocker aft, cierre de pantoque, quilla/roda) para validar CP 0,71 y CWP 0,75; (2) salinidad/densidad de referencia del Río de la Plata entre Buenos Aires y la Recalada; (3) procedimiento de importación de curvas DXF en Maxsurf Modeler (superficies a partir de curvas) si se dispone.

## Para el Agente 4
1. Usar `calculos/agente3/casco.py` para tanques y estabilidad: `from casco import Casco; c = Casco(); c.area_sumergida(x, calado, escora, asiento)` y `c.volumen(...)`; polígono de cuaderna `c.poligono_seccion(x)` (recortar con `casco._clip` por los límites del tanque); `c.hidrostaticas(T, rho, KG=...)`. Coordenadas: x desde el espejo (Ppp) positivo a proa, z desde línea base: **idénticas a las de su LCG/VCG** (`tabla_pesos_centros_final.csv`).
2. Hidrostáticas de diseño: KB 0,692 m, KMt 4,857 m, LCB 8,096 m (0,4152 Lw) ⇒ GMt sólido = 3,21 m con KG 1,65 m (informativo; C1 con superficie libre).
3. Re-evaluar Savitsky con b 5,25–5,45 m, β(CG) 19,1° y quilla 0,30 m más alta en el espejo (afecta Lk/trimado); reportar variación de MCR (si < 3 % se mantiene 2 × 519 kW).
4. Cotas: cubierta 2,45 m en x = 9,75 m, 2,55 m en el espejo, 3,05 m en Ppr; piso de la sala de máquinas ≥ zk + 0,10 m (quilla elevada 0,30 m en el espejo, 0,06 m en x = 8 m); altura libre hasta cubierta ≈ 2,4 m en x = 4,3 m (motores).
5. Aportar volumen de apéndices y KG de condición de embarco (prácticos en cubierta) para C1.

## Para el Agente 5
Plano de líneas: usar `offsets_semimangas.csv` / `offsets_puntos.csv` (offsets por cuaderna), `casco_3d.dxf` (capas listas para AutoCAD/Maxsurf/Rhino; DXF 3D en metros) y las figuras `plano_lineas_c03.png`, `curvas_hidrostaticas_c03.png`. Cuadernas cada 0,5 m desde Ppp (#0) a Ppr (#39). Referencias: Ppp x = 0, Ppr x = 19,50 m, línea base z = 0 (quilla), flotación de diseño z = 0,98 m, y a estribor positivo. Tabla hidrostática: `hidrostaticas_mar_1025.csv`. Para el plano de líneas se dibujan: plano de cuadernas (secciones), perfil (quilla/roda, trancanil, pantoque) y planta (líneas de agua, pantoque, trancanil) con `c.semimanga`/`c.zk`/`c.zd` o con los CSV.


---
# C0.4 – Arreglo general preliminar (Opción B, LOA 21 m; puerto de asiento Bahía Blanca)

## A3-23 | C0.1.2 / C0.1.5 | Corrección del perfil operacional: asiento en BAHÍA BLANCA (decisión de la alumna) — estado: propuesta
- **Reemplaza** la parte de A3-01 (puerto Buenos Aires) y el ciclo de A3-03. Zona de servicio: **Bahía Blanca (zona marítima exterior de la ría, Beaufort 6 / Hs 4 m, 4.3.2) + Río de la Plata (Recalada/Zona de Espera)**. Ambas exigen eslora 21 m / 14 kn en el Agregado 2 ⇒ **LOA 21 m** sin necesidad de 4.3.3. Puerto de asiento propuesto: **Puerto Rosales** (candidato natural, usado principalmente por lanchas de prácticos; F02 §2, nabsa) o Ing. White [no verificado: confirmar con la alumna/prácticos].
- **Distancias (todas ESTIMADAS salvo indicación)**:
| Tramo | MN | Origen |
|---|---|---|
| Puerto Rosales / Ing. White → estación de prácticos de Bahía Blanca (exterior de la ría) | **≈ 40–60 (adopto 50) [ESTIMADO]** | F02 §3: "unas decenas de MN, no verificado"; no hay carta SHN en `fuentes/` (pedido al Agente 2) |
| Bahía Blanca (exterior) → Recalada, tránsito de traslado | **≈ 350 [ESTIMADO]** | cálculo propio por círculo máximo con coordenadas aproximadas (39,0° S 61,9° O y estación Recalada 35°10' S 56°19' O de F02 §6) = 352 MN en línea recta; F02 da ≈ 320 MN Bahía Blanca–Buenos Aires (findaport, NV como derrota de lancha) |
| Buenos Aires → Recalada | ≈ 130 (verificado, F02 §6) | La Nación / PNA |
- **Ciclo local en Bahía Blanca**: puerto → estación (50 MN) → embarque/desembarque (20–30 min, 6–8 kn) → regreso: ida y vuelta 100 MN = 4,8 h a 21 kn + maniobras ≈ **5,3–5,8 h**; consumo ≈ 100 MN × 11,3 L/MN ≈ 1 130 L por ciclo (A4-11): **la autonomía de 300 MN cubre ≈ 2,5–3 ciclos entre reabastecimientos**; con combustible útil de 4 083 L alcanza ≈ 3,5 ciclos.
- **Tránsito al Río de la Plata**: ≈ 350 MN en un tramo = 16,7 h a 21 kn y ≈ 3 950 L (consumo de A4-11 con margen de servicio): **superaría los 300 MN pedidos y consumiría ≈ 97 % del combustible útil con reserva**. Alternativas: (a) tránsito a 14–16 kn (mínimo del Agregado 2 = 14 kn; el consumo por MN baja ≈ 30–40 % [ESTIMADO, no calculado]), (b) tránsito en dos etapas con reabastecimiento en Quequén/Mar del Plata (≈ 150–200 MN c/u [ESTIMADO]), (c) servicio en Río de la Plata solo ocasional. **Se mantiene 300 MN / 4 298 L de tanque** (requisito del armador) y el tránsito se declara como operación especial de traslado (no servicio). **Decisión pendiente de la alumna**: si el traslado debe hacerse en un solo tramo, el tanque debería crecer (≈ +15 % ⇒ 4 950 L) y la zona de tanques del arreglo lo admite (zonas E2 brutas 5,2 m³ ⇒ 4,95 m³ netos al 95 %, justo).
- **Porcentaje de tiempo** (servicio en Bahía Blanca): ≈ 70–75 % a 21 kn, 15 % a 8–12 kn (canal/entrada de la ría), 10–15 % en maniobra/espera: igual que A3-03, base de A4-11.
- **Condiciones**: Bahía Blanca es zona marítima/ría con corrientes de marea y fondos someros en el canal principal (calado ≤ 1,5 m de T total cumple: con el arreglo T total ≈ 1,15–1,4 m, A3-25). Hs: se usa el criterio normativo (Hs 4 m); no hay estadística de olas de Bahía Blanca en `fuentes/` (pedido).
- **Pedidos al Agente 2 (nuevos)**: (1) posición y distancia de la estación de embarque de prácticos de Bahía Blanca y de Puerto Rosales/Ing. White (Derrotero Argentino/SHN, PNA); (2) distancia por derrota entre Bahía Blanca y Recalada con puertos de reabastecimiento intermedios; (3) estadística de olas/corrientes para el exterior de la ría de Bahía Blanca.

## A3-24 | C0.2.3 | Regresiones de combustible SIN los datos de Ana — estado: propuesta
- **Decisión de la alumna**: la columna `Combustible_lts` del Excel de Ana (origen desconocido) **no se usa**. `c0_muestra.py` ahora fija `comb = NaN` para sus filas; las regresiones de combustible y de autonomía usan **solo las fichas de fabricante de `fuentes/buques_modelo.csv`** (función `fuel_f01()`; excluidas: id 9 (<14 m), 17 (hielo), 29 (semidesplazamiento)). Se reejecutó `c0_regresiones.py` (+ `.json`, `reg_LOA_comb.png`, `reg_comb_autonomia.png`).
- **Resultados con datos de fabricante (suficientes: n = 16 y n = 7)**:
| Relación | Ecuación | R² | n | σ | Valor en LOA = 21 m |
|---|---|---|---|---|---|
| Combustible–LOA | C = 290,1·LOA − 2 375 L | 0,36 | 16 | 976 L | **3 717 L** |
| Autonomía–Combustible | Aut = 0,0808·C + 60,6 MN | 0,63 | 7 | 99 MN | 4 298 L ⇒ ≈ 408 MN (autonomía de ficha, a vmax) |
| L/MN de ficha | media 10,5 (7,5–16,7; Damen, BWB) | | 7 | | ≈ 3 150 L por 300 MN |
- Lectura: el combustible de ficha crece con la eslora pero con alta dispersión (R² 0,36). Es **consistente** con A4-11 (4 083 L útiles = 3 471 kg, 11,3 L/MN con reserva 20 %): 4 298 L de tanque queda +16 % sobre la regresión a 21 m (3 717 L) y dentro de 1σ; la autonomía de ficha es a velocidad máxima y no incluye reserva uniforme, por lo que **no se usa para dimensionar**: manda el cálculo de A4 (Savitsky + sfoc + reserva). El valor de A3-05 (3 150 L a 18,5 m; 288,8·LOA − 2 194) queda **reemplazado** por 290,1·LOA − 2 375 (a 18,5 m ⇒ 2 992 L). Los n de las otras regresiones de la tabla A3-05 cambiaron (Δ 13, P 37, personas 37) porque la muestra de F01 creció (filas 26-30); coeficientes en `c0_regresiones.json`.

## A3-25 | C0.4.1 | Subdivisión, niveles y sala de máquinas (Opción B) — estado: propuesta
Ejes de casco.py: x desde el espejo (+proa), y + a estribor, z desde la línea base; cuaderna #n en x = 0,5·n m (clara adoptada: **0,5 m**, cuadernas #0 a #41). Datos completos en `salida_c04/arreglo_general.json` y `mamparos_espacios.csv`; croquis `croquis_arreglo_c04.png`.
| Mamparo | x [m] | cuaderna | Función |
|---|---|---|---|
| Espejo (Ppp) | 0,0 | #0 | cierre de popa (rake 4°) |
| BH1 | 2,0 | #4 | popa del local de servomotor/timones |
| BH2 | 5,5 | #11 | popa de sala de máquinas (pasaje de ejes con prensaestopas) |
| BH3 | 10,0 | #20 | proa de sala de máquinas |
| BH4 | 14,0 | #28 | proa del local de servicios |
| **BH5 (colisión)** | **18,0** | #36 | mamparo de colisión: a 1,5 m de Ppr = 0,077 Lw (dentro de 0,05–0,08 Lw por analogía SOLAS II-1/12 [ESTIMADO; la Ord. 4-17 no lo fija en el texto leído]); sin aberturas |
| Espacio | x ini–fin [m] | Piso z [m] | Uso |
|---|---|---|---|
| E1 local de servomotor y timones | 0,0 – 2,0 | 1,00 | 2 servos hidráulicos independientes, vástagos (mecha x = 0,40, y = ±1,9), escotilla de cubierta |
| E2 auxiliares y tanques de combustible | 2,0 – 5,5 | 0,90 | tanques laterales de combustible (|y| ≥ 1,95), grupo electrógeno, **4 baterías (2 por motor) fuera del local del motor (4.9.7)**, tableros, aceite, CO₂ |
| E3 sala de máquinas | 5,5 – 10,0 | 0,70 | 2 motores, pasillo central 1,8 m, 1,5 m libres a proa de los motores |
| E4 servicios (bajo cabina) | 10,0 – 14,0 | 0,70 | agua dulce, aguas negras/grises, pañol de repuestos |
| E5 pañol de proa | 14,0 – 18,0 | 1,00 | estachas, defensas |
| E6 pique de proa y caja de cadenas | 18,0 – 20,89 | 1,40 | caja de cadenas (molinete en cubierta x = 19,3) |
- **Niveles**: plan sala de máquinas z = 0,70 (0,65 m sobre la quilla: sentina bajo plancha); cubierta principal **corrida y sin borda**, z = 2,45 (x = 9,75) … 2,55 (espejo) … 3,05 (Ppr), regala 100 mm (≤ 150); **piso único de cabina/timonera z = 3,05 m** (umbral ≥ 0,47 m sobre cubierta: Ord. 4.5 exige 450 mm para Río de la Plata exterior/marítima; la puerta de popa admite −50 mm), cielorraso 5,05 (altura libre **2,00 m** ≥ 1,98), cubierta de señales/techo z = 5,15; mástil abatible hasta z = 8,15 [altura ESTIMADA].
- **Sala de máquinas**: 2 motores clase DI13/D16 (~520 kW, **conjunto motor + reductor ≈ 2,5 × 1,1 × 1,45 m** [ESTIMADO: confirmar con el fabricante]) en x = 6,0 … 8,5, y = ±1,45; brida de reductor a z = 1,00; **ejes inclinados 9°** (A4 supuso 6°) hasta hélices Ø 0,85 m (tentativo) en x = 1,30, y = ±1,90, z = 0,256; el eje sale por el fondo en x ≈ 3,97 (tramo expuesto 2,7 m con soporte/botella en x = 2,4 y timón en x = 0,4). **Por qué 9° y no 6°**: con el casco de A3-17 (fondo en V con quilla elevada a popa, hélices dentro del ancho de pantoque) a 6° el eje queda fuera del casco hasta x ≈ 8 m o la hélice interfiere con el fondo; 9° con hélices en y = ±1,9 deja 0,13 m de luz casco-pala. **Consecuencias para C2**: calado total ≈ 1,15 m (menor que 1,58 de A3-16) pero la **cobertura sobre la pala (flotación − punta superior) es de solo 0,30 m = 0,35 D** ⇒ riesgo de ventilación a alta carga; revisar en C2 (túneles de hélice, mayor inmersión con z_hélice menor y eje más inclinado, o hélices a mayor y). Carter del motor a z ≈ 0,45 vs fondo 0,57 ⇒ bancadas y refuerzos locales en el fondo.
- **Acceso**: escalera inclinada (50°) desde la cabina (escotilla abisagrada en el pasillo central, x = 8,4–10,4) al piso de la sala de máquinas; **escotillas enrasadas estancas de extracción de motores** (1,0 × 2,2 m c/u, x = 5,7–7,9, y = ±(0,95–1,95)) en la cubierta de popa, como en el Modelo 3; escotillas con brazola 450 mm a E1, E2 y E5 (Ord. 4.5).

## A3-26 | C0.4.1 | Cabina, timonera y cubierta — estado: propuesta (verificación normativa formal a cargo del Agente 4, C0.4.4)
- **Cabina/timonera única** (como M1): x = 8,0 … 13,5 (5,5 m), manga exterior 3,2 m (interior 3,0), frente con chaflán; ubicada a **0,41–0,69 Lw**: así los motores quedan bajo la cubierta de popa (escotillas) y se libera una **cubierta de embarco de popa de 8 m (42 m²)** y otra de proa de 22,6 m² (x > 14,0).
- **11 butacas** (8 prácticos P1–P8 en 2 filas de 4: 2 | pasillo 0,60 | 2; 3 tripulantes T1–T3 en la fila delantera): 450 × 620 mm; paso entre filas **1,02 m = 620 (ocupación) + 400 mm (entre personas)** ⇒ distancia persona–respaldo siguiente 400 ≥ 120 mm. Pasillo transversal 0,76 m; pasillos ≥ 0,60 m (≥ 0,50 requerido, = ancho de puertas).
- **Salidas**: puerta de popa en crujía (0,80 × 1,90 m), **dos puertas laterales a proa de las butacas** (0,70 × 1,85, x = 11,05) y escotilla de techo 0,50 × 0,55 = 0,275 m² (≥ 0,25) sobre la fila 1. Inodoro y lavabo en el vestíbulo de cabina (babor, x = 8,05–9,0), pañol de chalecos a estribor.
- **Timonera con visibilidad (4.6.1)**: patrón en estrado de 0,30 m, ojos a z = 4,60 (x = 11,65); consola 0,85 m y alféizares 0,85 (proa)/0,60 (popa); altura mínima visible sobre cubierta: proa 0,87 m en x = 14, 0,33 m en x = 15, ≤ 0 desde x = 16; popa 1,27 m en x = 7, 0,48 m en x = 3, ≈ 0 m en x = 0,5 (respaldos de butacas de 1,05 m como obstáculo): se ven **cabeza y torso de las personas en toda el área de embarco**; refuerzo con cámara de popa y ventanas laterales bajas [cálculo geométrico simple, no ensayo].
- **Cubierta**: pasillos laterales de cabina ≥ **1,19 m libres** (≥ 0,70); pasamanos de 0,90 m a ≤ 0,10 m del trancanil (≤ 1,5 m), con aberturas en las áreas de embarco (popa x = 1,0–2,2; proa x > 17); sin borda (regala 100 mm); **cintón perimetral** (D de goma, 0,275 m a cada banda ⇒ BOA 6,55 m) + medias cañas y defensa doble en proa/popa.
- **Puesto de reunión**: 14,0–16,0 × (−2,35 … −0,40) = **3,90 m² ≥ 3,85** (0,35 × 11), a babor, junto a la balsa de 12 personas con zafa hidrostática en cuna centrada en x = 14,6–16,0 (cubierta de proa), a ≥ 5,5 m de los motores y de los tanques (4.6.2.10).
- **Cubierta de señales** (naranja) sobre toda la cabina, escala exterior a babor en el mamparo de popa, mástil abatible en x = 9,2 con radar y antenas.
- **Efecto sobre pesos (estimado con la tabla de A4)**: con motores en x = 7,25 (en vez de 4,29), combustible lateral en x ≈ 3,9, cabina en 8,0–13,5 y piso a 3,05 m: **LCG = 8,27 m = 0,424 Lw (A4: 8,06 m = 0,413 Lw) frente a LCB hidrostático 8,096 m (0,415)**: diferencia +0,18 m (+0,9 % Lw, dentro de ±1 %); **KG ≈ 1,84 m (A4: 1,65 m; +0,19 m por el piso de cabina elevado 0,5 m)** ⇒ GMt sólido baja de 3,2 m a ≈ 3,0 m (sigue alto). A4 debe rehacer centros en C0.4.6.

## A3-27 | C0.4.5 | Accesibilidad para mantenimiento y escala humana
- Motores: pasillo central 1,80 m entre motores; 1,5 m a proa de los reductores/motores hasta BH3 (filtros, bombas); costados exteriores con ≥ 0,5 m hasta el casco en la zona del cárter (con bancadas); extracción por escotillas de cubierta; escalera desde cabina.
- Tanques de combustible (laterales en E2): inspección y bocas de hombre por **escotilla de E2 en cubierta (x = 4,2, brazola 450)** y pasillo central de 0,70 m (|y| < 0,35) en el piso z = 0,90; tanques con altura 1,95 m, dejando 0,5 m a cubierta para ventilas y tuberías. Los tanques de agua dulce/aguas residuales (E4) se inspeccionan desde el pañol/escotilla del piso de cabina [a definir con A4].
- Escalas humanas para el plano (A5): persona de pie 1,75 m y sentada 1,25 m ojos en cabina; altura libre ≥ 1,98 m en cabina, ~1,75 m entre plan (0,70) y cubierta (2,45) en E3; peldaños de la escalera de sala de máquinas 0,25 m, pendiente 50°.

## A3-28 | Verificaciones (ver `salida_c04/verificaciones_c04.csv`)
Todas cumplen (butaca 450 × 620; paso 1,02 m; pasillos; altura 2,00 m; salidas; pasillos de cubierta; barandas; regala; puesto de reunión; inodoro/lavabo; baterías fuera de E3; 2 baterías por motor; mamparo de colisión; combustible 4,95 m³ netos ≥ 4,30 m³). Fuera de alcance y pendiente de A4/A5: ventilación y extinción de la sala de máquinas, aislamiento eléctrico, prueba de evacuación en 3 min (4.6.2.11), colocación de luces/IRAM.

## A3-29 | Riesgos y supuestos abiertos
1. Dimensiones del conjunto motor + reductor y su altura de cárter [ESTIMADO] (pedido a A2: planos de Volvo D16/Scania DI13 con ZF 665). 2. Cobertura de hélice 0,35 D (A3-25). 3. Piso de cabina a 3,05 m elevado por el umbral de 450 mm (efecto en KG y estabilidad C1; alternativa: umbral reducido por convenio con la Prefectura o puertas con escalón exterior). 4. Mamparo de colisión por analogía SOLAS. 5. Embarco por proa en una roda con 3,05–3,40 m de cubierta: verificar con prácticos la altura de la escala. 6. Distancias de Bahía Blanca estimadas (A3-23).

## Para el Agente 4 (C0.4)
1. **Tanques** (zonas reservadas, `arreglo_general.json` → `tanques`; volumen bruto recortado por el casco con forro 30 mm): combustible **TF_E/TF_B** x = 2,4–5,4, |y| ≥ 1,95, z ≤ 1,95: **2,61 m³ c/u (5,21 m³ brutos)** ⇒ 4,95 m³ al 95 % ≥ 4,30 m³ (4 298 L); centroides x = 3,92, |y| = 2,35, z = 1,45; **agua dulce TAD** x = 11,2–12,6, y ≥ 0,9, z ≤ 1,3 (1,12 m³ bruto, para 150 L sobra); **aguas negras TAN** (0,93 m³) y **grises TAG** (0,94 m³) a babor, x = 10,3–11,3 y 11,4–12,6; **aceite TAC** 0,28 m³ en E2. El nivel/forma fina es suyo. Usar `casco.py` (`poligono_seccion`, `_clip`) para recortar. Combustible con llenado lateral ⇒ tanques simétricos: la escora por consumo desigual es tema de C1.
2. **Centros de gravedad (pesos de su tabla)**: motores x = 7,25 m, z ≈ 1,15; ejes/hélices/timones 3,0/0,4; sistema eléctrico 3,8/1,2; gobierno 1,6/1,2; superestructura 10,75/4,05; habilitación 10,2/3,55; personas 10,4/3,85; navegación 10,0/6,0; fondeo y defensas 12,5/2,7; seguridad 15,0/3,3; combustible 3,92/1,45; aceite 2,65/1,15; agua dulce 11,9/0,8; aguas residuales 10,8/0,8 (detalle en `centros_propuestos_t`). Resultado: **LCG 0,424 Lw, KG 1,84 m** (ver A3-26); para acercar el LCG al LCB (0,415 Lw) se puede mover 1 t ≈ 1,7 m hacia popa o avanzar el combustible (ya está lo más a popa posible en E2).
3. **Ejes a 9°**, hélices en y = ±1,9, x = 1,30, z = 0,256 (A3-25): reevaluar eficiencia (ηo 0,58 hipotético), la resistencia de apéndices (botella/soporte de 2,7 m de eje expuesto) y el calado total (≈ 1,15 m, antes 1,58).
4. Combustible: ver A3-23 (tránsito Bahía Blanca–Río de la Plata ≈ 350 MN, 97 % del útil) y A3-24 (regresión de fichas: 3 717 L a 21 m). Decidir con la alumna si el tanque debe ser mayor (zonas admiten ≈ 4,95 m³ netos).
5. Verificación normativa C0.4.4: cifras en `verificaciones_c04.csv`.

## Para el Agente 5 (C0.4)
- **Fuente de coordenadas**: `calculos/agente3/salida_c04/arreglo_general.json` (claves `niveles_piso`, `mamparos`, `espacios`, `cubierta` (perfil de cubierta/quilla cada 0,5 m, áreas de embarco, pasamanos, cintón, puesto de reunión, balsa, mástil, techo, escotillas de motores, puertas de embarco), `cabina` (planta exterior, parabrisas, consola, butacas con x/y, baño, escaleras, salidas, visibilidad), `sala_maquinas` (motores como cajas + eje), `tanques`, `equipos` (cajas x0–x1, y0–y1, z0–z1), `escaleras`, `salidas`), más `mamparos_espacios.csv` (tabla de mamparos y niveles de piso) y `croquis_arreglo_c04.png` (bocetos de perfil, planta de cubierta, bajo cubierta, cabina y techo). Sistema: x desde el espejo (+proa), y + a estribor, z desde la línea base, metros; cuadernas cada 0,5 m (#n en x = 0,5·n).
- **Vistas a dibujar**: perfil (quilla/cubierta con `cubierta.perfil`, flotación 0,98, mamparos, niveles de piso, cabina 8,0–13,5, piso 3,05, techo 5,15, mástil 8,15), planta de cubierta (contorno `semimanga_cub`, cabina `planta_exterior`, escotillas, balsa, puesto de reunión, áreas de embarco, pasamanos, defensas), planta bajo cubierta (pantoque `semimanga_pant`, mamparos, motores, ejes, tanques, equipos), planta de cabina/timonera (butacas, consola, escalera, puertas) y planta de techo. Incluir personas a escala (1,75 m), niveles de piso (cuadro) y escaleras.
- Los tanques son zonas reservadas: la forma final la entrega A4 (C0.4.2).


---
# C0.3.6 / C0.4.6 – Cierre de trimado, correcciones del arreglo y valores finales C0 (debate conjunto A3–A4)

## A3-30 | C0.4.6 | Cierre de trimado y correcciones del arreglo — estado: propuesta (pendiente de ratificación de A4)
Scripts (en `calculos/agente3/`, importan el módulo de tanques de A4 sin editarlo): `c03_ajuste.py 0.43` → `c03_genera.py` → `c04_arreglo.py` → `c04_cierre_trim.py` → `c04_autonomia.py` → `c04_valores_finales.py`. Salidas en `salida_c03/` y `salida_c04/`.
1. **Trimado** (A4-18: salida +0,86 %, llegada +3,13 % Lw). Medidas: (a) **LCB del casco 0,415 → 0,430 Lw** (8,385 m), reajustando x_ks (6,0 → 7,08 m), m_k (4,49 → 4,94) y rocker (0,30 → 0,338 m) con s_f = 0,30 y p_c = 1,6 fijos: Δ 34,884 t, CB 0,337, CP 0,711, CM 0,474, CWP 0,752 (casi sin cambio); KMt 4,69 m. Se probó antes 0,44 y 0,425 sin problemas de forma; con LCB 0,43 la quilla recta se prolonga hasta x ≈ 7 m (más calado a proa). (b) **Cabina y todo su grupo (superestructura, habilitación, HVAC, navegación, personas, víveres; 6,35 t) 0,5 m a popa**: x 7,5–13,0 m. Resultado con los tanques reales de A4: salida **−1,13 % Lw** (8,1 cm por popa), plena carga −1,06 %, media carga +0,03 %, llegada operativa (25 % comb.) **+0,67 %**, llegada (10 %) **+1,05 %** (7,1 cm por proa). Todo ≈ ±1 % Lw. El recorrido de LCG por consumo de combustible (0,44 m = 2,2 % Lw, combustible en x = 3,76 m) no se puede cerrar por debajo de ±1,1 % sin llevar combustible a proa; se acepta trimado por popa moderado en salida. No se mueve el margen de rosca ni los motores. Nuevo KG 1,85 m (salida), GMt sólido 2,98 m, KMt 4,69 m.
2. **Correcciones**: (a) tanques de aceite de A4 (limpio babor, sucio estribor, x 3,55–4,15) incorporados al arreglo (`TAC_L`, `TAC_S`) y pozo de sentinas `TSL` (x 8,8–9,4, bajo el piso, sin conflicto con ESC_SM); GEN acortado a x 2,3–3,4: verificación automática de solapes entre cajas = ninguno. (b) **Pasillo central = puertas = 0,70 m** (puerta de popa y laterales 0,70, antes 0,80/0,70; butacas desplazadas); transversal 0,76 m, entre tripulantes 0,60 m (4.6.2.4, 4.5). (c) Escotillas de motor reducidas a x 5,6–7,4 (junto al mamparo de popa de la cabina): 1,9 m para un conjunto de 2,5 m: extracción inclinada, a verificar (alternativa: panel desmontable en el mamparo de cabina).
3. **Eje a 9°: NO se confirma; error propio corregido.** En A3-25 el cárter (z = 0,45) quedaba por debajo del forro (z = 0,68 en el borde exterior): el motor no cabía. Con el cárter (0,60 m de ancho) sobre el forro + 0,05 m, motores más a crujía (y = ±1,10 m, pasillo 1,1 m) y hélice en y = ±1,75 m, x = 1,30 m, luz casco-pala 0,12 m: **reductor directo ⇒ eje a 11,1°**; **reductor angular (down-angle, descenso del eje de salida ≈ 0,22 m [EST]) ⇒ 8,5°** (adoptado). V-drive: no evaluado en detalle (obliga a reordenar E2/E3); un túnel leve permitiría subir la hélice pero reduce aún más la cobertura (hoy 0,30 m = 0,36 D) y suma riesgo de ventilación: **no recomendado**; riesgo de claras y ventilación queda para C2. Con ε a keel-chord ≈ 9,9° (8,5° + 1,4° de rocker) Savitsky da MCR 1 034 kW (−0,4 %): se mantiene 2 × 519 kW. Calado total con hélices 1,15 m.
4. **Autonomía Bahía Blanca–Recalada (~350 MN)**: se **mantiene la especificación 300 MN a 21 kn (+20 % reserva, 4 083 L útiles)** como dimensionante. Con la curva de A4 (`autonomia_c04.csv`): 21 kn → 11,1 L/MN, 369 MN totales; 17 kn → 10,2 L/MN; **15,5 kn → ≈ 10,5 L/MN (sfoc +5 % por carga parcial), 390 MN totales, 325 MN con 20 % de reserva; 350 MN requieren 3 660 L en 22,6 h (reserva restante 11 %)**. El casco semiplaneante casi no ahorra al bajar la velocidad (R/Δ plano; Savitsky en borde de validez bajo 16 kn y sin joroba representada). Perfil operacional: el traslado se hace con escala de reabastecimiento en Quequén/Mar del Plata (≈ 150–200 MN por tramo, a 21 kn con reserva completa) o, en un solo tramo, a 15–16 kn con reserva reducida (~11 %); no es servicio normal. Esto **completa A3-23**.
5. Entregables regenerados: `arreglo_general.json`, `mamparos_espacios.csv`, `verificaciones_c04.csv` (todas cumplen salvo "cobertura de hélice 0,36 D < 0,5 D", riesgo C2, marcado False), `croquis_arreglo_c04.png`, `cierre_trim_c04.txt/.json`, `condiciones_carga_c04_A3.csv`, `tanques_c04_A3.csv`, `autonomia_c04.txt/.csv`, `valores_finales_C0.md` (tabla única de características principales). Las hidrostáticas, offsets y DXF de `salida_c03/` están regenerados con el casco nuevo: **sustituyen los valores de A3-18/A3-19** (LCB 0,4152 → 0,4300 Lw, KMt 4,857 → 4,693 m, MTC 0,946 → 0,951, Awp 78,05 → 77,59 m²).

## Debate con Agente 4 (C0.4.6)
- **A4-18 (trimado)**: aceptada la propuesta de A4 (mover masas a popa y subir LCB); resuelta con LCB 0,430 Lw + cabina 0,5 m a popa; no hizo falta lastre ni tanque central. Pido a A4 **re-ejecutar** `cierre_tanques.py` con el nuevo `arreglo_general.json` y `casco_params.json` y ratificar (mis números: arriba, `condiciones_carga_c04_A3.csv`).
- **Conciliaciones A4 punto 2**: (a) combustible x 2,5–5,0, z ≤ 1,95: aceptado (4 362 L geom.); (b) aceite incorporado, solape resuelto; (c) tanques de agua/sanitarios con tapa hasta z 0,71–0,85 sobre el piso 0,70 de E4: aceptado con registro bajo el piso de cabina; 200/120/100 L aceptados; (d) pozo de sentinas en x 8,8–9,4 bajo el piso: sin conflicto con ESC_SM. (ii) pasillo vs puertas: resuelto (0,70 m). (iii) brazolas de 450 mm en la cubierta de popa vs 4.4.2.1: sigue abierto a la Prefectura. (i) doble costado del combustible: sin volumen para ello; se acepta tanque integral a costado.
- Savitsky: con el LCG nuevo y ε = 9,9° MCR 1 034 kW (−0,4 %); sin cambio de motor. **Reservas**: el método acotado (Lk = Lw) hace la resistencia insensible al LCG y a ε; la conclusión de autonomía a 15–16 kn depende de él. Pido a A4 un contraste con Series 62/Mercier a 12–16 kn (joroba).
- **Pedido a A4**: descenso del eje de salida y dimensiones de un reductor angular ZF 665 (o equivalente) y altura cigüeñal–cárter de DI13/D16MH (hoy [EST] 0,22 m y 0,55 m).

## Para el Agente 5 (C0.4.6)
- Fuente única de valores del informe: `calculos/agente3/salida_c04/valores_finales_C0.md` (tabla "Características principales finales C0"). Usar `arreglo_general.json` (cabina x 7,5–13,0; motores x 6,0–8,5, y ±1,10; hélices x 1,30, y ±1,75; ejes 8,5°) y el nuevo `croquis_arreglo_c04.png`; offsets/DXF de `salida_c03/` regenerados (LCB 0,430 Lw, rocker 0,338 m).
- Texto: A3-30 (trimado, eje, autonomía), con aclaración de que el valor de eje de A3-25 (9°) y la posición del carter fueron corregidos.


---
# Respuesta a revisión C0 (R-xx) – Agente 3 (2026-12-05)
Alcance A3: R-05, R-06, R-07, R-08, R-10, R-12 (R-02/03/04/09: Agente 4, ver su sección homónima; uso sus valores canónicos C0-01…C0-15: Δ 35,23 t, T 0,978 m, 235 L/h = 11,2 L/MN, 4 083 L útiles). **Estado de todo lo de esta sección: propuesta A3 (pendiente de ratificar A4).** Los bloques "TEXTO" están listos para pegar en el informe. [EST] = estimado/no verificado en `fuentes/`.
Reproducir (desde `calculos/agente3/`): `python3 c0_r07_calado.py; python3 c0_r08_coeficientes.py; python3 c0_r10_perfil.py; python3 c0_r06_umbral.py` (salidas `salida_r07.txt`, `salida_r08.txt`, `salida_r10.txt`, `salida_r06.txt`; gráficos `r07_calado.png`, `r08_coeficientes.png`, `r10_perfil.png`; tabla `r08_coeficientes.csv`). No se modificó ningún resultado existente.

## R-07 | Calado de diseño previsto vs calado obtenido — estado: propuesta
**Decisión: se confirma T casco = 0,98 m (0,978 m en plena carga, C0-04) y T total con hélices = 1,15 m (punta de pala a z = −0,172 m). No se aumenta T en C0.**
Cálculo (`c0_r07_calado.py`):
- Origen del "calado previsto": no era un objetivo, sino un supuesto de dimensionamiento. A3-11 tomó T casco 0,94 m + 0,60 m de apéndices (hélice Ø 0,85 m con eje inclinado + skeg) = **1,55 m total**; A3-03 fijó el límite de canal ≤ 1,5 m [EST, sin carta SHN]; A4-08 usó 1,55 m (solo para la ficha, Savitsky no usa T).
- Descomposición de la diferencia 1,55 → 1,15 m: casco +0,04 m (0,98 vs 0,94); apéndices **−0,43 m** (0,172 vs 0,60 supuesto). La hélice quedó casi dentro del contorno del casco porque la quilla sube 0,34 m hacia el espejo (rocker) y el eje sale a 8,5° en x = 3,8 m (A3-25/A3-30).
- Comparación en la **misma definición** (calado máximo total): regresión T–LOA a 21 m = 1,575 m (σ 0,207 m, R² 0,26, n = 33). T total 1,15 m = −27 % = −2,0σ (el −2,8σ de la revisión compara el T de **casco** 0,98 m, que no es la misma magnitud). Modelos (T publicado = máximo con hélices/skeg): M1 1,55; M2 1,42; M3 1,35; Holyhead 15 m 1,30; Naiad 17,3 m 1,50; BWB 20 WP 1,4; Damen 2205 1,9 m (estos dos, de la lista de la revisión, sin Δ/Lw en `fuentes/`).
- Chequeo de consistencia con el volumen: si a los modelos se les resta 0,55 m de apéndices [EST] su T de casco queda en 0,75–1,00 m, es decir T/Lw = 0,052–0,063 (M1 0,057; Naiad 0,063) contra 0,050 del proyecto; CB implícito M1 = 0,31 y Naiad = 0,28 contra 0,337. Es decir: el proyecto es un casco algo más ancho y menos profundo (b/T = 5,4), en el extremo bajo del rango, no un valor fuera de familia. (El CB de Holyhead da 0,50: su T de 1,3 m probablemente es de casco; no se usa.)
- Costo de T mayor para el mismo ∇ = 34,03 m³ (Lw 19,5 m, b 5,29 m): CB 0,30 ⇒ T casco 1,10 m (total 1,27); CB 0,25 ⇒ 1,32 m (1,49 m, en el límite de canal). Se lograría con pantoque más angosto/astilla mayor: menor BMt y GMt (hoy ≈ 3 m, "muy alto"), más calado para la hélice, menos golpes de proa; a cambio mayor calado en canal somero (Bahía Blanca) y sección más "V".
- Qué se paga con el calado bajo: CB 0,337 alto para el rango de semiplaneantes, **GMt ≈ 3 m** (rolido rápido; a verificar en C1/4.3.3.3), **cobertura de hélice 0,30 m = 0,36 D** (justa), **rocker 0,34 m** (a un casco paralelo le corresponderían ≈ 44 m³ ≈ 45 t: el volumen se cerró afinando el pantoque y subiendo la quilla, como dice 3.2).
**TEXTO (agregar en 2.11, "Calado de diseño previsto")**: "El calado de diseño previsto surge del dimensionamiento inicial (A3-11: T casco 0,94 m + 0,60 m de hélices y skeg = 1,55 m, y calado de canal ≤ 1,5 m [EST]); no existe un valor impuesto por la Ordenanza. La carena resultante da T = 0,98 m en la quilla (0,978 m en plena carga) y 1,15 m a la punta de la hélice. Con la misma definición (calado máximo total), la regresión T–LOA de la muestra da 1,575 m (σ = 0,21 m; R² = 0,26): el proyecto queda −27 % (−2,0σ), por debajo de los modelos publicados (1,30–1,55 m con hélices). La diferencia con la previsión de 1,55 m se debe casi por completo a que las hélices quedan 0,43 m menos profundas que lo supuesto (quilla elevada 0,34 m hacia el espejo y ejes inclinados); la carena de casco solo difiere 0,04 m. Referido al casco, los modelos tienen T/Lw ≈ 0,052–0,063 [EST: apéndices 0,55 m] contra 0,050 del proyecto, de modo que el valor es el extremo de la familia y no un dato fuera de ella. Se adopta T bajo por la condición somera de Bahía Blanca (margen 0,35 m al límite de 1,5 m [EST]). Sus costos son CB = 0,337, GMt ≈ 3 m, cobertura de hélice 0,36 D y rocker 0,34 m. Si C1/4.3.3 muestran rolido excesivo, la alternativa evaluada es CB = 0,30 (T casco 1,10 m, T total 1,27 m) con pantoque más angosto." Gráfico: `r07_calado.png`.
Limitaciones: Δ/Lw de Damen 2205 y BWB no están en `buques_modelo.csv`; el hundimiento de apéndices de los modelos (0,55 m) es [EST]. Pedido a A2 (abajo) para T de casco y calado "sin hélices" de M1/BWB.

## R-08 | Estudio de coeficientes de fineza y posición del LCB — estado: propuesta
Resultado (`c0_r08_coeficientes.py`, `r08_coeficientes.csv/png`; casco T 0,98 m, ρ 1,025):
| Coeficiente | Objetivo inicial (A3-08) | Resultado de la forma | Rango de referencia | Fuente / estado |
|---|---|---|---|---|
| CB (∇/Lw·b·T) | 0,36 | **0,337** | 0,30–0,45 | [EST] semiplaneantes de pantoque duro; sin tabla verificada |
| CP | 0,68 | **0,711** | 0,62–0,75 | [EST] Larsson–Eliasson/Compton (NV) |
| CM | 0,53 | **0,474** | 0,45–0,65 | [EST]; cota geométrica calculada abajo |
| CWP | 0,78 | **0,752** | 0,75–0,85 | [EST] popa de espejo ancha |
| LCB (desde el espejo) | 0,42 Lw | **0,430 Lw** (8,385 m; −7,0 % Lw respecto de sección media) | 0,38–0,46 Lw | [EST] Savitsky/Blount: LCG ≈ 0,40–0,45 L (NV) |
| Lw/b | – | 3,69 | 3–5 | V: Ord. 4.3.1.3 |
| b/T | – | 5,40 | 1,72–10,21 | V: serie Sklad (Varda 2012, F05) |
| Lw/∇^(1/3) | – | 6,02 | > 4,2 | V: Ord. 4.3.1.1 |
| KB/T | – | 0,705 | – | calculado |
| Régimen | – | Fn_L 0,78; Fn_∇ 1,92 | Fn_L > 0,65 y Fn_∇ < 3,0 = semiplaneo | V: Radojčić et al. 2026 (F03) |
Lectura:
1. **CM 0,474 no es un "resultado libre": está acotado por la sección en V.** Con astilla β y semimanga de pantoque b/2, la altura del pantoque sobre la quilla es (b/2)·tanβ = 0,96 m (β = 20°) ≈ T = 0,98 m: el pantoque queda justo en la flotación y la sección es casi un triángulo (CM = 0,50). Con 16° (espejo) el CM de una V pura es 0,61, con ≥ 20,3° es 0,50; la sección maestra real (20°, abanico 21°) da 0,474. Un CM de 0,57–0,89 (rango Sklad, pantoque redondo) no es alcanzable con casco de pantoque duro, deadrise 20° y b/T = 5,4. Por eso el CM final (0,474) quedó bajo el supuesto inicial (0,53) y, a CB casi igual, **CP subió de 0,68 a 0,711** (CP = CB/CM).
2. **CP/Fn:** a Fn_L = 0,78 (después de la joroba, Fn ≈ 0,5) CP alto (≈ 0,71) significa extremos llenos y popa de espejo ancha: penaliza la resistencia de olas en desplazamiento (Fn < 0,5) pero a esta velocidad el casco opera con sustentación dinámica y espejo despegado, por lo que CP 0,62–0,75 es el rango habitual [EST]. CWP 0,752 en el límite inferior del rango reduce el área de flotación (TPC 0,795 t/cm) pero el BMt alto (4,0 m, b/T = 5,4) se debe a la manga, no a CWP.
3. **LCB 0,430 Lw (7 % a popa de sección media):** razón 1 (hidrodinámica): para Fn_L 0,7–0,9 el LCB/LCG a 0,40–0,45 L del espejo reduce el trimado de planeo; con Savitsky (Δ 35,23 t, 21 kn, KG 1,853 m, b 5,45 m, β 19,1°) **R baja ≈ 1 kN por cada 1 % Lw que el LCG avanza** entre 0,36 y 0,44 (46,3 kN a 0,36; 38,5 kN a 0,42; 37,0 kN a 0,44) y el trimado de planeo cae de 4,9° a 2,8°. **Límite de validez:** Lk/Lw = 1,17 a 0,42 y > 1 desde 0,40 (Savitsky supone Lk ≤ Lw); por eso A4 acota Lk = Lw y toma R = 41,9 kN (+9 % frente a 38,5 kN sin acotar), criterio conservador que se mantiene. Razón 2 (trimado estático): LCG−LCB = 1 % Lw = 0,195 m ⇒ asiento 7,2 cm (MTC 0,951 t·m/cm); el LCB se movió de 0,415 a 0,430 Lw (casco, A3-19/A3-30) para que LCG 0,419–0,420 Lw quede a −1,0…−1,1 % Lw (asiento 8 cm). El LCG lo fija el arreglo (pesos, A4), no el casco: el LCB debía acompañarlo, no al revés. Larsson–Eliasson sigue "no verificada" (F03 [5]): el rango de LCB es [EST].
**TEXTO (reemplaza el último párrafo de 2.5 y precede 3.4)**: "Antes de definir la forma se adoptaron objetivos de fineza para un semiplaneante de pantoque duro y popa de espejo (CB 0,36; CP 0,68; CM 0,53; CWP 0,78; LCB 0,42 Lw). La forma resultante (T = 0,98 m) da CB 0,337; CP 0,711; CM 0,474; CWP 0,752 y LCB 0,430 Lw, todos dentro de los rangos típicos [EST, bibliografía sin acceso abierto: Larsson–Eliasson, Compton, Savitsky/Blount]; verificados contra fuente: Lw/b = 3,69 (3–5, Ord. 4.3.1.3), Lw/∇^(1/3) = 6,02 (> 4,2, Ord. 4.3.1.1), b/T = 5,4 (1,72–10,21, serie Sklad) y régimen de semiplaneo (Fn_L = 0,78 > 0,65; Fn_∇ = 1,92 < 3,0, Radojčić et al. 2026). El CM quedó por debajo del objetivo porque con astilla de 20° y b/T = 5,4 el pantoque queda en la flotación y la sección es casi triangular (CM ≤ 0,50); a igual CB, el CP subió a 0,711. El LCB a 0,430 Lw (7 % a popa de la sección media) es coherente con la práctica de LCG de 0,40–0,45 L en semiplaneo: con Savitsky, la resistencia a 21 kn baja ≈ 1 kN por cada 1 % Lw que el LCG avanza (46,3 kN a 0,36 Lw; 38,5 kN a 0,42 Lw) hasta el límite de validez Lk = Lw; se mantiene el valor acotado (41,9 kN). El ajuste fino de 0,415 a 0,430 Lw se hizo para cerrar el trimado estático (8 cm por popa) y es una razón secundaria." Gráfico: `r08_coeficientes.png`.
Limitación honesta: no hay valores verificados de CB/CP/CM/CWP/LCB de series de pantoque duro (Series 62, Clement–Blount 1963; Blount–Fox 1976) en `fuentes/` (F05 §4); los rangos de la tabla son del conocimiento del analista y deben tratarse como [EST] hasta que A2 los consiga. El efecto de CP/CM sobre la resistencia de olas no se cuantificó (el método Savitsky no los usa; Mercier–Savitsky de A4 usa Fn_∇ y Lm).

## R-10 | Perfil operacional reforzado — estado: propuesta
Cálculo (`c0_r10_perfil.py`, `r10_perfil.png`). Consumo a 21 kn = valores canónicos de A4 (C0-07/C0-08: 235 L/h, 11,2 L/MN, 4 083 L útiles); regímenes bajos [EST]: canal 10 kn 80 L/h; maniobra ~5 kn 35 L/h; espera 15 L/h; atraque 8 L/h (casco de semidesplazamiento, 2 motores, carga parcial).
**Tabla 1 – Ciclos de misión (duración, consumo, % del tiempo)**
| Ciclo | Distancia | Tiempo | Consumo | % a 21 kn / 10 kn (canal) / 5 kn (maniobra) / espera + atraque | Estado |
|---|---|---|---|---|---|
| Bahía Blanca, estación a d = 50 MN (caso base) | 100 MN | 6,3 h | 1 126 L (28 % del útil; 11,3 L/MN) | 71 / 9 / 8 / 12 | d [EST] |
| Bahía Blanca, d = 35 MN | 70 MN | 4,9 h | 790 L | 62 / 12 / 10 / 15 | [EST] |
| Bahía Blanca, d = 20 MN | 40 MN | 3,5 h | 454 L | 47 / 17 / 14 / 21 | [EST] |
| Río de la Plata, Buenos Aires–Recalada–Buenos Aires | 260 MN (130 MN V: Km 239,1) | 15,5 h | 2 845 L (70 % del útil) | 71 / 19 / 3 / 6 | 130 MN V; canal 15 MN a 10 kn [EST] |
| Río de la Plata, lanzadera local en Recalada (buques a 10 MN) | 20 MN | 2,0 h | 249 L | 49 / 0 / 26 / 26 | [EST] |
Tramos del ciclo de Bahía Blanca (d = 50): salida y canal interior 3 MN a 10 kn (0,30 h); tránsito 47 MN a 21 kn (2,24 h); preparación/atraque 0,5 h; aproximación y transferencia 0,5 h (≈ 5 kn); espera 0,25 h; regreso simétrico. **Rango de % a 21 kn: 62–71 % para d ≥ 35 MN** (A3-03 decía 75–80 %; se corrige a ≈ 70 % por incluir el canal a 10 kn y las esperas). Con 4 083 L: 3,6 ciclos de d = 50 MN (el reabastecimiento diario es compatible con 2–3 ciclos/día).
**Tabla 2 – Servicio, turnos y embarques [EST salvo indicación]**
| Concepto | Valor | Estado / fuente |
|---|---|---|
| Servicio de la estación de prácticos | continuo, 24 h, VHF 77 y 16 | V: practicajeriodelaplata.com.ar (F02 §6) |
| Prácticos habilitados Río de la Plata | 52 capitanes | V: F02 §6 |
| Prácticos de Bahía Blanca | sin dato | pedido A2 |
| Turnos de la lancha | 3 turnos × 8 h (tripulación de 3 por turno) o 2 × 12 h; lancha en servicio 24 h | [EST] |
| Prácticos por viaje | hasta 8 (4 buques: 1 entra + 1 sale cada uno); típico 2–4 | [EST] (capacidad: requerimiento del armador) |
| Embarques por día en Bahía Blanca | 4–8 (≈ 2–3 ciclos/día de ≈ 6,3 h; ≈ 2,5 ciclos/día con 2/3 de disponibilidad) | [EST]; dimensiona el combustible, no el casco |
| Embarques por día en Recalada | 10–20 (lanzadera de 2 h, 8–10 ciclos/día) | [EST]; el pontón fondeado en el límite exterior transfiere prácticos por escala con ambos buques en movimiento (La Nación, F02 §6, V) |
| Condiciones de mar de diseño | Beaufort 6 / Hs 4 m (4.3.2) | V: Ordenanza |
| Estadística de olas Río de la Plata exterior | Hs 0,6–1,4 m en 80 %; Hs > 3 m en < 1 %; máx. 4,89 m; SE 31,6 % | V: boya Waverider (INA, F02 §6) |
| Estadística de olas/corrientes Bahía Blanca | **no disponible** | limitación; pedido A2 |
| Límite de operación de embarco | suspender con Hs > 2,5–3 m; con Hs 2–3 m bajar a 14–16 kn (mín. Agregado 2: 14 kn) | [EST]; el margen de servicio del 15 % (A4-08) cubre la mar de hasta Hs ≈ 2 m a 21 kn |
**Aclaración de la fila de distancias (R-10c):** son dos pares distintos. "≈ 320 MN" (findaport) es la distancia lineal entre los puertos de Bahía Blanca y Buenos Aires (cálculo propio con coordenadas aproximadas: 313 MN), no una derrota de lancha. "352 MN" es el círculo máximo Bahía Blanca (39,0° S 61,9° O)–Recalada (35°10′ S 56°19′ O), que **cruza la provincia de Buenos Aires y no es navegable**. La derrota costera por Quequén (152 MN) – Mar del Plata (+65) – Cabo San Antonio (+110) – Recalada (+71) suma ≈ **398 MN (≈ 420 MN con 5 % de resguardo) [EST]**. A 21 kn: 19,9 h y ≈ 4 680 L (115 % del útil; 364 MN de autonomía total): el traslado **no se puede hacer en un tramo**; requiere reabastecer en Quequén (152 MN) o Mar del Plata (217 MN). Este valor reemplaza al "≈ 350 MN" de A3-23/A3-30 (el resultado cualitativo —operación especial con escala— se mantiene y se refuerza).
**Frecuencia del traslado (R-10d):** no hay dato. Hipótesis [EST] a confirmar con la alumna: ocasional (relevo de flota o astillero, ≤ 1–2 por año). Por eso no dimensiona el tanque: la regla de diseño sigue siendo 300 MN a 21 kn + 20 % (4 083 L). Si el armador quisiera servicio regular en ambas zonas con una sola lancha, se deberían cargar 4 700 L (+15 %) o fijar una escala fija.
**Distinción de bases:** el puerto de asiento es Bahía Blanca (decisión de la alumna, A3-23); en el Río de la Plata la misma lancha operaría ya sea desplazada (traslado) o con base en Buenos Aires: el ciclo "Buenos Aires–Recalada–Buenos Aires" de 260 MN consume 2 845 L (70 % del útil; 2 886 L = 71 % con 11,1 L/MN) y deja 1 240 L, o sea 43 % de reserva sobre lo consumido.
**TEXTO (reemplaza la tabla 3 y el párrafo "Ciclo en Bahía Blanca" de 1.2.2; agregar Tablas 1 y 2 como Tabla 3b y 3c)**: "El perfil se resume en ciclos de misión (Tabla 3b). En Bahía Blanca, con la estación de embarque a 50 MN [EST] del puerto de asiento, el ciclo de 100 MN dura 6,3 h y consume ≈ 1 130 L (11,3 L/MN medio): 71 % del tiempo a 21 kn, 9 % a 10 kn en canal, 8 % en maniobras de embarco y 12 % en esperas y atraque. Con la estación a 20–35 MN [EST] el porcentaje a 21 kn baja a 47–62 %. En el Río de la Plata, el ciclo Buenos Aires–Recalada (130 MN según la ruta de control, Km 239,1)–Buenos Aires es de 260 MN, 15,5 h y 2 845 L (70 % del combustible útil), con el 71 % del tiempo a 21 kn. La distancia de 320 MN de findaport es lineal entre Bahía Blanca y Buenos Aires; el círculo máximo Bahía Blanca–Recalada (352 MN) cruza tierra, y la derrota costera por Quequén y Mar del Plata mide ≈ 400 MN [EST], por lo que el traslado entre zonas (≈ 20 h a 21 kn y 115 % del combustible útil) requiere reabastecimiento intermedio y se declara operación especial de baja frecuencia [EST]. El estado de mar de diseño es Beaufort 6 / Hs 4 m (Ord. 4.3.2); la boya del Río de la Plata exterior registra Hs ≤ 1,4 m en el 80 % del tiempo y Hs > 3 m en menos del 1 %. De Bahía Blanca no hay estadística de olas ni de corrientes en las fuentes: se declara como limitación; su efecto en el diseño es acotado porque el criterio normativo (Hs 4 m) y el margen de servicio del 15 % ya cubren el caso, y el calado de 1,15 m con hélices favorece el canal somero. Los números de embarques por día (4–8 en Bahía Blanca, 10–20 en Recalada) y los turnos (3 × 8 h) son estimaciones que dimensionan el reabastecimiento, no el casco."
Limitaciones y pedidos: ver "Pedidos al Agente 2".

## R-12 | Brazolas de 450 mm vs tapas enrasadas — estado: propuesta
**Lectura del texto (Ord. 4-17):** 4.4.1 exige que la cubierta de embarco sea "continua y completa de proa a popa" y exceptúa de la protección por casillaje a "las tapas al ras o escotillas de acceso"; 4.4.2.1 la exige "sin escalones, apéndices u otros obstáculos, en las zonas previstas para la circulación"; 4.5 (primer párrafo) manda que "en la cubierta de trabajo serán tapas enrasadas estancas con junta de goma… que no sobresalga de la cubierta"; el segundo párrafo ("pasahombres y otras aberturas en cubierta: tapas abisagradas estancas… brazolas ≥ 450 mm") aplica a las aberturas **fuera** de la cubierta de trabajo. El texto no es ambiguo para la cubierta de embarco: **todo lo que esté en ella es enrasado**. No corresponde consulta a la PNA.
**Resolución por abertura** (posiciones de `arreglo_general.json`):
| Abertura | Ubicación | Tipo adoptado | Cambio |
|---|---|---|---|
| ESC_POP (local de servomotor E1) | cubierta de popa x = 1,3 m, y = 0 | **enrasada**, estanca, tapa abisagrada con junta y cierre rápido | quitar brazola 450 (A3-25: "escala vertical con brazola 450") |
| ESC_AUX (auxiliares/tanques E2) | cubierta de popa x = 4,2 m | **enrasada** | quitar brazola 450 |
| ESC_MOT_E/B (extracción de motores E3) | cubierta de popa x = 5,6–7,4 m; y ±0,55–1,65 m | **enrasada** (ya lo era en el JSON) | ninguno |
| ESC_PP (pañol de proa E5) | cubierta de proa x = 15,6 m, y = −0,6 m | **enrasada** (ya lo era) | quitar la brazola dibujada en el plano para E5 |
| Bocas de llenado (combustible, agua, aguas negras) y sondaje de tanques | cubierta lateral/popa | tapones roscados enrasados (placa de cubierta) [EST ubicación] | agregar al plano si se dibujan |
| ESC_SM (escalera a sala de máquinas) | piso de cabina, x = 7,9–9,9 m | tapa abisagrada **dentro del casillaje** de cabina (no es cubierta de trabajo) | ninguno |
| S_TECHO (salida de emergencia, 0,275 m²) | techo de cabina z = 5,15 m (cubierta de señales) | tapa abisagrada con **brazola 450 mm**, fuera de la cubierta de embarco | única brazola de 450 |
| Ventilaciones y escapes de sala de máquinas | costados/techo de cabina (casillaje, 4.4.1) | por casillaje (conductos con cuello ≥ 450 mm [EST]) | no hay aberturas de ventilación en la cubierta de trabajo |
Con esto: (1) el único elemento con brazola es S_TECHO; (2) la cubierta de embarco (popa x = 0–7,0 m y proa x = 13,5–20 m, y pasillos laterales ≥ 700 mm) queda lisa (4.4.1, 4.4.2.1, 4.4.2.3); (3) las áreas de embarco de R-05 no tienen obstáculos.
Condiciones de proyecto: tapas calculadas para el paso de personas y de objetos (carga de cubierta de C3); cierre de acción rápida; E1/E2 se mantienen cerradas con traba en navegación (acceso solo en puerto o por E3/cabina en emergencia) [EST]; drenaje de cubierta por portas de desagüe (4.4.4, regala ≤ 150 mm) para que el agua no se acumule sobre las tapas; la tapa de extracción del motor (1,9 × 1,1 m) con refuerzo y burletes dobles [EST, verificar con el fabricante, A3-25].
**TEXTO (para 4.3, fila 4.4.2.1/4.5 y 4.4)**: "Todas las aberturas de la cubierta de embarco (escotillas de los locales de servomotor y auxiliares, de extracción de motores y del pañol de proa, bocas de tanque) son tapas enrasadas estancas con junta de goma, con fijación que no sobresale de la cubierta (Ord. 4.4.1 y 4.5, primer párrafo), de modo que la cubierta resulta continua y sin obstáculos (4.4.2.1). Las brazolas de 450 mm de altura mínima (4.5, segundo párrafo) se limitan a las aberturas fuera de la cubierta de trabajo: la salida de emergencia del techo de la cabina. La escalera de acceso a la sala de máquinas está dentro del casillaje de cabina." Plano AG: eliminar brazolas en E1, E2 y E5, la nota 4 y la "consulta a la Prefectura"; dibujar solo la brazola de la tapa de techo.

## R-05 | Áreas de embarco proa/popa — estado: propuesta
**Valor correcto: popa 39,4 m² (x = 0–7,0 m; 7,0 m de largo) y proa 25,3 m² (x = 13,5–20,0 m; 6,5 m de largo)** (`arreglo_general.json`, `cubierta.areas_embarco`: 39,354 y 25,289 m²; `c0_r06_umbral.py`; coinciden con el plano y `resumen_c04.txt`). Los 42 m² (8 m) y 22,6 m² del informe son de una versión previa del arreglo (cabina en x = 8,0 antes de la corrección de C0.4.6: cabina 0,5 m a popa): corregir el informe, no el plano. Con R-12 el área es realmente libre (sin brazolas). Texto: "Áreas libres de embarco: popa 39,4 m² (7,0 m de largo, hasta la cabina en x = 7,5 m) y proa 25,3 m² (6,5 m), ambas sin obstáculos y con pasillos laterales ≥ 1,23 m (≥ 700 mm, 4.4.2.3)."

## R-06 | Umbral de cabina vs escalón del plano — estado: propuesta
Cálculo (`c0_r06_umbral.py`; cubierta z(x) del JSON): con piso de cabina z = 3,05 m el umbral es **595 mm** en la puerta de popa (x = 7,5 m, cubierta 2,455 m) y **592 mm** en las puertas laterales (x = 10,55 m, cubierta 2,458 m) (el 0,47 m del informe solo se da hacia x ≈ 13,5 m, donde no hay puertas). Exigencia 4.5: 450 mm (Marítima/Río de la Plata exterior), con reducción de hasta 50 mm solo para la puerta de crujía del mamparo popel (400 mm).
**Decisión: bajar el piso de cabina a z = 2,95 m** (cielorraso 4,95 m, techo 5,05 m, altura libre 2,00 m ≥ 1,98 m): umbral 495 mm (popa) y 492 mm (laterales) ≥ 450 mm, con margen de 42–45 mm; z = 2,90 m ya NO cumple las laterales (442 mm). Efecto: masas sobre el piso 6,63 t (superestructura, HVAC, habilitación, navegación, personas, seguridad, víveres) ⇒ ΔKG ≈ −0,019 m (KG 1,853 → ≈ 1,834 m; GMt +0,02 m): ganancia pequeña. Se probó en copia temporal del arreglo (`/tmp`, no el archivo del proyecto): visibilidad del puesto de gobierno desde ojos z = 4,50 m (−0,10 m): altura mínima visible a proa en x = 14 m 0,52 m (antes 0,62), cabezas y torsos de pie visibles en toda el área de proa y de popa; altura libre 2,00 m OK. **Nota de implementación**: el chequeo `sill_min` de `c04_arreglo.py` toma el mínimo en toda la cabina (x hasta 13,0, cubierta 2,55 m ⇒ 0,40 m) y daría falso "no cumple": debe evaluarse solo en las puertas (x = 7,5 y 10,55 m).
Alternativa (si no se regeneran planos/hidrostática): conservar z = 3,05 m y corregir el informe y el plano a **0,595 m (popa) y 0,592 m (laterales)**, indicando que cumplen con exceso de 0,14 m; el costo es +0,019 m de KG y un peldaño más alto para 11 personas con equipo.
**Escalón y 4.4.2.1:** el umbral es de la puerta (casillaje), no de la cubierta de embarco: la cubierta x = 0–7,0 y 13,5–20 m es corrida. Peldaños exteriores prohibidos (serían un obstáculo, 4.4.2.1): el desnivel se salva con un solo paso al nivel del umbral, con agarraderas/pasamanos a cada lado de la puerta y antideslizante en el umbral (4.4.2.2) [EST, dibujar en el plano]. La recomendación es **bajar a 2,95 m**; requiere que A3/A5 regeneren `c04_arreglo.py` (Z_CAB y Z_ROOF) y que A4 recalcule KG/GMt (−0,02 m).
**TEXTO (4.1 "Niveles de piso", Tabla 4.3, 2.11)**: "El piso de cabina se ubica en z = 2,95 m, de modo que el umbral de las puertas exteriores es de 495 mm en la puerta de crujía (x = 7,5 m) y 492 mm en las laterales, ≥ 450 mm (Ord. 4.5, Marítima/Río de la Plata exterior). El desnivel se salva con un único paso, sin peldaños exteriores, para mantener la cubierta corrida (4.4.2.1)."

## Pedidos al Agente 2 (nuevos, R-07/R-08/R-10)
1. Valores verificables de CB, CP, CM, CWP y LCB (rangos o tablas) de Series 62 (Clement–Blount 1963), Compton 1986, Blount–Fox 1976 y Larsson–Eliasson; planos de líneas o tablas de Hart ORC 181, BWB 20 WP, Damen 2205 con T de casco/T con hélices.
2. Calado "sin hélices" y Δ a plena carga de BWB 20 WP, Damen 2205, Holyhead 16 m y Naiad (para comparar T de casco).
3. Distancia SHN por derrota Bahía Blanca (estación de prácticos) – Quequén – Mar del Plata – Recalada; posición de la estación de embarque de Bahía Blanca y de Puerto Rosales/Ing. White; profundidades y velocidad máxima en el canal principal (Derrotero Argentino).
4. Estadística de olas, corrientes y mareas del exterior de Bahía Blanca; número de movimientos de buques/año con practicaje en Bahía Blanca y en el Río de la Plata exterior; número de prácticos y modalidad de turnos.

## Debate con Agente 4 (revisión C0)
- Sin superposición: A4 hizo R-02/03/04/09; usé sus valores canónicos (Δ 35,23 t, T 0,978 m, 235 L/h, 11,2 L/MN, 4 083 L).
- A4: confirmar (a) R-07: T casco 0,98/1,15 m como definitivo (no se toca Savitsky: no usa T); (b) R-06: aceptar piso de cabina 2,95 m y recalcular KG (−0,019 m estimado con masas sobre piso 6,63 t) y KMt/GMt; (c) R-10: usar el consumo canónico y el traslado ≈ 400–420 MN (reemplaza 350 MN en la reserva de Recalada: ya no es "97 %" sino 115 %).


# Re-selección de buques modelo (aclaración de la alumna)

Contexto: Ana aclaró que "MODELO 1/2/3" (ORC 181, ORC 156, Cheoy Lee) no eran su elección. El equipo selecciona por criterio propio. Cálculo: `calculos/agente3/seleccion_modelos/seleccion_modelos.py` (salidas: `matriz_seleccion.csv`, `sensibilidad.csv`, `seleccion_modelos.png`, `contraste_modelos.txt`). Estado de todo lo siguiente: **propuesta** (falta debate con Agente 4).

## A3-31 | C0.1.3 | Método de selección — matriz multicriterio (22 candidatos)
Universo: 30 filas de `fuentes/buques_modelo.csv` + planilla de Ana (34 filas, sin usar su combustible) + PDF de Damen 1605/1905/2205, Metal Shark Defiant 64, PDL 16 m, Holyhead 16 m + ORC 181/156 y Cheoy Lee (sin preferencia). Puntaje 0–5 por criterio; total 0–100. Excluyentes (puntaje C4 = 0, se muestran al final): waterjet o una sola hélice (Damen 1605/1905, Couach 2200, BWB 180; Ord. 4.7.1 y requisito FPP).

| Criterio | Peso | Justificación del peso |
|---|---|---|
| C4 dos hélices FPP | 15 | requisito del armador y Ord. 4.7.1; condiciona el arreglo (sala de máquinas, ejes) |
| C7 datos técnicos (dim., potencia, autonomía, consumo) | 15 | sin datos no hay modelo contra el cual calibrar |
| C1 eslora 19–23 m (óptimo 20–22) | 12 | LOA 21 m fija las relaciones de forma |
| C8 arreglo general disponible | 12 | 1.d pide aspectos del GA |
| C2 personas (8+3 = 11) | 10 | define cabina/butacas |
| C5 aluminio | 10 | material de proyecto (pesos, estructura) |
| C6 servicio en mar abierto | 10 | Beaufort 6 / Hs 4 m |
| C3 velocidad 21–25 kn | 8 | régimen de planeo (Fn) comparable |
| C9 compatibilidad Ord. 4-17 (cubierta corrida sin borda) | 8 | no es excluyente: se adapta en el diseño |

**Resultado** (total / % de sorteos con ±40 % en los pesos en el top-3): 1) BWB Pilot 20 WP 88,0 (100 %); 2) BWB Pilot 22 WP 87,0 (100 %); 3) Hart ORC 181 82,0 (100 %); luego Niche Berkeley 74,8, Genesis 18.5 74,8, Camarc/Holyhead 16 m 74,2, Interceptor 60 73,2, Damen 2205 72,2, … Defiant 64 64,0, ZEYA LP 63,8, Cheoy Lee 57,4. Con pesos iguales el top-3 es el mismo. La brecha de 7 puntos entre 3.º y 4.º es robusta. Los puntajes C4–C9 son juicio mío (columna `nota` del CSV); los de C1–C3 salen de regla numérica.

## A3-32 | C0.1.3/1.5 | Modelos elegidos (3) y referencias complementarias (no son modelos)
**Elegidos:** (M-A) **BWB Pilot 20 WP**, (M-B) **BWB Pilot 22 WP** (Baltic Workboats; aluminio, 2 × D16MH 478 kW, 2 hélices FPP ZF; LOA 20,3 y 22,0 m: encuadran los 21 m), (M-C) **Hart Marine ORC 181.P-sr** (3 + 8 personas, único con plano de arreglo general completo; es el único GRP y de 18,55 m: se usa para el GA, no para material ni eslora).
**Tomo 3 y no 4:** el 4.º por puntaje (Berkeley/Genesis) tiene solo datos de la planilla y ningún GA (C8 = 1): no aportaría aspectos adoptables.
**Referencias complementarias** (se citan para un aspecto puntual, sin ser modelo): *ZEYA LP* (único buque argentino de 21 m para Río de la Plata: contexto local, 20 personas; B = 8,2 m sospechosa, sin GA ni propulsión; puntaje 63,8); *Metal Shark Defiant 64* (aluminio 5086, cubierta enrasada 360°, plataforma de embarco de proa, puertas de popa en crujía, escotillas estancas a la maquinaria: respalda las áreas de embarco y las escotillas; sin dimensiones); *Damen Stan Pilot 2205* (22,7 m, 2 × MTU 10V2000 1 800 kW, 2 FPP, BV Sea Area 3, tanque 5 m³/300 MN a vmax; FRP según Damen, aluminio según la planilla: conflicto a resolver; sin GA).
**Descartados** ORC 156 y Cheoy Lee 15 m: LOA 15–16 m, Lw 13,7–14,9 m < 16 m (Ord. 4.3.3.4); dejan de ser modelos.

## A3-33 | C0.1.6 (1.d) | Qué se adopta de cada modelo y por qué
| Modelo | Aspecto adoptado | Por qué |
|---|---|---|
| BWB 20 WP / 22 WP | relaciones principales (LOA/B = 3,38 y 3,44; adoptado 3,50), B interpolada a 21 m = 6,16 m (adoptado 6,00; regresión 6,11); calado y potencia como control; material aluminio y 2 × FPP ZF 665; autonomía y consumo de referencia (150 L/h a 22 kn = 6,8 L/MN; >400 MN con 3 000 L en el 20 WP; ~300 MN en el 22 WP) | únicos modelos de aluminio con 2 FPP y la eslora de 21 m entre ambos |
| ORC 181 | arreglo: cabina única de 11 butacas (3 + 8), motores en sala central, auxiliares y gobierno a popa, tanques de aguas bajo piso, cubierta de proa sin borda con defensa perimetral, dos salidas, caseta elevada | misma dotación que el armador; única fuente de GA completo |
| Defiant 64 (ref.) | cubierta enrasada sin obstáculos y circulación por pasillos laterales, plataforma de embarco, escotillas estancas de maquinaria | respalda 4.4 de la Ord. 4-17 |
| ZEYA LP / Damen 2205 (ref.) | confirmación de que 21–23 m y 2 FPP son tamaño y propulsión en uso en la región y en prácticos | contexto |

## A3-34 | Efecto sobre las decisiones ya tomadas (ver `contraste_modelos.txt`)
- **Dimensiones: NO cambian.** Salen de regresión + cierre por pesos, no de un escalado del ORC 181. Corrección de redacción: el informe no debe decir "se parte del Modelo 1 escalado" (escalar el ORC 181 ×1,13 daría B = 6,95 m y T = 1,75 m, que no se adoptan). Debe decir "regresión + cierre; BWB 20/22 WP (interpolación) y ORC 181 como control". Contraste: B 6,00 (BWB interpolada 6,16; ORC 181 isométrico 6,95); potencia instalada 1 038 kW contra 956 kW de ambos BWB (25 kn en el 22 WP): adoptada ≥ modelo, coherente con el margen de 15 %.
- **Dos alertas que el Agente 4 debe contrastar:** (1) el consumo adoptado, 11,2 L/MN a 21 kn, es 1,64 veces el del BWB 20 WP (6,8 L/MN a 22 kn): o somos conservadores (Δ 35 t, potencia de servicio 930 kW) o el dato del BWB es optimista; no cambia la autonomía exigida (364 MN con margen), pero conviene explicarlo en el informe. (2) el calado 1,15 m con hélices es menor que el de los BWB (1,4 y 1,6 m): confirmar qué calado publican (con hélices/quillote) y su desplazamiento; si fuera comparable, el calado actual sería optimista (el estudio R-07 ya lo acota).
- **Arreglo general: se MANTIENE, re-fundamentado.** ORC 181 sigue como base del GA (cabina única, motores centrales, auxiliares a popa). Cambia la fundamentación de dos puntos que citaban modelos descartados: (a) la *extracción de motores por escotillas de cubierta "como en el Modelo 3"* pasa a respaldarse en el Defiant 64 y, cuando el Agente 2 lo provea, en el GA del BWB; (b) la *cabina desplazada a proa (x = 8,0–13,5 m) y las áreas de embarco de popa 8 m y de proa* son decisiones propias para cumplir 4.4 de la Ord. 4-17 (cubierta corrida, sin borda), no copiadas de un modelo; el Defiant 64 es referencia de cubierta enrasada. La cabina de 5,5 m para 11 butacas y la sala de máquinas (motores ~520 kW, 4,5 m de longitud) no se tocan; se verificarán contra el GA del BWB 20/22 WP cuando llegue (si difiere el largo de sala de máquinas o la posición de la cabina, se reabre A3-25/26).
- Se pierde el argumento "solo el Modelo 1 cumple Lw ≥ 16 m": ahora los tres elegidos cumplen (BWB Lw no publicada; ≈ 0,9 LOA ≥ 18 m [EST]).

## Texto listo para el Agente 5 (reemplaza 1.a, 1.b y 1.d del informe; ajustar la tabla de modelos)
**1.a Selección.** "Los buques modelo se eligieron mediante una matriz multicriterio (tabla y figura 'Matriz de selección'; `calculos/agente3/seleccion_modelos/`) con nueve criterios ponderados: propulsión con dos hélices de paso fijo (15 %), disponibilidad de datos técnicos (15 %), eslora entre 19 y 23 m (12 %), disponibilidad de arreglo general (12 %), capacidad de 8 + 3 personas (10 %), casco de aluminio (10 %), servicio en mar abierto (10 %), velocidad de servicio de 21 a 25 kn (8 %) y compatibilidad con la Ordenanza 4-17 (8 %). Quedaron excluidas las lanchas con waterjet o con una sola hélice. Resultaron elegidos el BWB Pilot 20 WP (88,0 puntos), el BWB Pilot 22 WP (87,0) y el Hart Marine ORC 181 (82,0), que mantienen su lugar en el 100 % de los sorteos con pesos variados ±40 %. Se citan además, como referencias de aspectos puntuales, el ZEYA LP (lancha argentina de 21 m para el Río de la Plata), el Metal Shark Defiant 64 y el Damen Stan Pilot 2205. Los modelos de 15–16 m (ORC 156, Cheoy Lee) se descartaron por tener una eslora en flotación inferior a 16 m (Ord. 4.3.3.4)."
**1.d Aspectos adoptados:** usar la tabla A3-33; cerrar con: "Las dimensiones principales no se escalan de un modelo: provienen de la regresión de la muestra y del cierre por pesos, y se contrastan con la interpolación de los BWB 20 y 22 WP (B = 6,16 m contra 6,00 m adoptado) y con el ORC 181. El arreglo general sigue la disposición del ORC 181; la ubicación de la cabina y las áreas de embarco son propias, para cumplir la cubierta corrida sin borda de la Ordenanza."
Reemplazar en secciones 2 y 4 "Modelo 1 / M2 / M3" por los nombres de los modelos elegidos, y eliminar la frase "se parte del Modelo 1 escalado".

## Pedidos al Agente 2 (re-selección)
1. **BWB Pilot 20 WP y 22 WP**: arreglo general (plano de cubierta y perfil), desplazamiento (rosca y plena carga), calado con y sin hélices, Lw, tanque de agua, ubicación de sala de máquinas y escotillas. Datasheets: https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-20-WP.pdf y https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-22-WP.pdf (verificar si incluyen GA; si no, páginas de producto de bwb.ee y folletos).
2. **ORC 181**: dimensiones y desplazamiento a plena carga con fuente de astillero (hoy solo plano y planilla de Ana).
3. **Defiant 64**: LOA, manga, calado, velocidad, potencia y desplazamiento (ficha de metalsharkboats.com).
4. **Damen 2205**: confirmar material (FRP según la hoja de Damen; aluminio según la planilla de Ana) y obtener el arreglo general.
5. **ZEYA LP**: manga real (¿8,2 m es de un catamarán?), número de motores, propulsión, material y plano (fuentes: comexonline y globalports citadas en `buques_modelo.csv`; consulta a Grupo Servicios Marítimos/Unidelta).

## Debate con Agente 4 (re-selección)
Propongo acordar: (i) los 3 modelos y los criterios; (ii) que A4 contraste el consumo (6,8 contra 11,2 L/MN) y el calado con los BWB; (iii) que A4 revise sus citas a "Modelo 1/2/3" en `decisiones_agente4.md` (regresiones y Savitsky no dependen de ellos).

## Contraste con serie NTUA (formas del casco vs Grigoropoulos & Loukakis) — estado: propuesta (pendiente de debate con A4)
Fuentes: NTUA_1 (resistencia, `contexto/texto/NTUA_1.txt`), NTUA_2 (resistencia + serie, Tabla 1 con LWL, WS, BWL, Δ, LCG, T), NTUA_3 (RAO en olas regulares, Figs. 9–47). Cálculos: `calculos/agente3/c0_ntua_contraste.py` (+`salida_ntua_contraste.txt`), `c0_ntua_aceleracion.py` (+salida), `c0_ntua_variantes.py` (+salida; **no toca** `casco_params.json`). Lecturas gráficas (Fig. 6, Fig. 2 de NTUA_3, RAO) son aproximadas (±25 %). CB de la serie calculada con ρ = 1000 kg/m³ (supuesto: el paper no lo dice).

### A3-N01 | Serie NTUA: qué es y dónde cae nuestro casco
Serie de **doble pantoque**, popa de espejo ancha, fondo alabeado; pantoques sucesivos hasta 70 % de la eslora; astilla 10° en popa → ~70° en proa; pensada para **40–150 m** en pre-planeo (**Fn 0,50–0,90**), CDL = ∇/(0,1·Lwl)³ = 1,00–4,23; L/B (L total / manga máx. en pantoque superior) = 4,00–7,00, padre 5,50 (NTUA_1 §Series, NTUA_2 §3; el extender a L/B 3,25 y 2,5 está "en diseño", NTUA_3). Nuestro casco (resumen_c03): Fn_L 0,78 (dentro del rango), pero **fuera de la serie en dos ejes**: CDL = 4,59 (> 4,23, +8 %) y L/B = 3,85 (con b = 5,45 m; 3,50 con B = 6,00 m) < 4,00; Lw/bwl = 3,69 < 4,29 (mínimo de la serie). Es extrapolación leve, no interpolación; no hay C_R de la serie para nuestro punto (los C_R están solo en figuras, sin tabla).

### A3-N02 | Tabla de referencia de coeficientes de R-08 actualizada (reemplaza [EST] donde la serie permite)
| Coeficiente | Nuestro casco | Rango anterior [EST] | **Rango verificado NTUA** (CDL 3,00–4,23, L/B 4,00–5,50) | Lectura / estado |
|---|---|---|---|---|
| CB (∇/Lw·bwl·T) | 0,337 | 0,30–0,45 | **0,34–0,51** (0,34 en CDL 3,00; 0,40–0,51 en CDL 4,23) | V (calculado de Tabla 1, ρ supuesto). Estamos en el borde inferior: a igual CDL nuestra CB es baja porque Lw/bwl es menor (B/L y T/L mayores). OK |
| LCB desde espejo, /Lw | 0,430 | 0,38–0,46 | **0,355–0,371** si "media" = Lwl/2; **0,396–0,399** si "media" = LOA/2 (ambiguo en el paper; el LCG de la serie es casi constante: −13 a −14,6 % Lwl) | V con la ambigüedad. En ambas lecturas la serie queda **3–7 % Lw más a popa** que nosotros. No transferible directo (otro casco), pero no respalda adelantar más el LCB |
| Lw/bwl | 3,69 | 3–5 (Ord.) | **4,29–5,93** | V. Estamos 14 % bajo el mínimo de la serie |
| bwl/T | 5,40 | 1,72–10,21 (Sklad) | **3,5–6,1** | V. Dentro |
| S/√(∇·Lw) (superficie mojada) | 3,27 | – | **2,7–3,3** | V. Dentro (alto: poco refinado, esperable por Lw/bwl bajo) |
| CDL | 4,59 | – | **1,00–4,23** | V. Fuera (+8 %) |
| Astilla β(x/L) | 16°(0) – 18°(0,25) – 20°(0,5) – 27°(0,75) – 38°(0,95) – 48°(1,04) | – | **10°(0) – 15°(0,25) – 22°(0,5) – 28°(0,7) – ~55° (proa)** (lectura gráfica de NTUA_3 Fig. 2; x/LOA) | V (gráfico). Coincide desde la sección media; difiere en popa (+6° nuestro) y proa (−15°) |
| CP, CM, CWP | 0,711 / 0,474 / 0,752 | 0,62–0,75 / 0,45–0,65 / 0,75–0,85 | **no publicados** (NTUA no da plano de formas numérico) | **siguen [EST]**; se pide a A2 la fuente (Series 62 / Blount–Fox) |
| Régimen | Fn_L 0,78; Fn_∇ 1,92 | Fn_L > 0,65 | pre-planeo Fn 0,50–0,90 (NTUA_1 §Intro) | V |
Texto para el informe: reemplazar "[EST] bibliografía sin acceso abierto" de CB, LCB, bwl/T por "serie NTUA doble pantoque (Grigoropoulos y Loukakis), Tabla 1"; dejar CP, CM, CWP como estimados.

### A3-N03 | (a) ¿Segundo pantoque? — recomendación: **NO adoptarlo; ajustes menores sí** (propuesta)
Justificación cuantitativa:
1. **Resistencia.** NTUA_2 Fig. 6 (CDL 3,00, L/B 5,5, Fn 0,78): R_T/Δ ≈ 0,108 (doble pantoque sin spray rails) contra ≈ 0,113–0,118 (Series 62, doble pantoque s/Series 62, Deep-V, con rails) ⇒ **ventaja ≈ 4–8 %**; a Fn 0,6 ≈ 10 %. Los autores atribuyen la mejora "ligera" a la **popa de espejo ancha**, no al segundo pantoque (solo el DC y su variante de fondo redondo tienen espejo ancho; "might explain their slightly better resistance"). **Nuestro casco ya tiene espejo ancho** (hc_tr = 0,96 hc_max). Nuestro Savitsky acotado da R/Δ = 0,121 (41,9 kN, 35,23 t), coherente con el orden de la serie a CDL 3. Cota superior de ganancia si se pudiera trasladar entero: 8 % × 41,9 kN × 10,8 m/s ≈ 36 kW de P_E ≈ 60 kW al eje (η 0,59) ≈ 6 % de la potencia de servicio; **dentro de la incertidumbre del método (±15–20 %, A4-03)** y sin datos de la serie en nuestro CDL/L/B.
2. **Spray rails.** Para el DC NTUA los rails *aumentan* R; para los de pantoque simple (Series 62, Deep-V) los rails *mejoran* R (NTUA_1 §Resistance, NTUA_2 §2). Es decir: parte de la "ventaja" DC desaparece si el pantoque simple lleva tiras de salpicadura. **Acción barata: agregar spray rails/tiras de pantoque** (soldadas, peso despreciable) y que A4 las evalúe; no cambia el trazado.
3. **Aceleración / olas.** Los papers **no cuantifican** una ventaja del DC en aceleración frente a un pantoque simple: NTUA_3 concluye "fully competitive" con cascos redondos y cita a Blount–Hankley (1976, ensayo a escala real, solo cualitativo). Lo que sí muestran los RAO es el efecto de **L/B y CDL**: a CDL 4,23 y Fn 0,34, el RAO de aceleración en el LCG es similar para L/B 4,00 y 5,50 (≈ 12 y 9 en el máximo) y ≈ 2 veces mayor para L/B 7,00 (≈ 23); en la proa ≈ 43 / 40 / 52. **Casco corto y pesado (el nuestro) está del lado favorable.** El "bajo nivel de impactos" lo atribuyen a la **astilla muy alta en proa** (hasta 70°) y a la baja velocidad (NTUA_3 §Experimental) — esto sí es transferible.
4. **Costo de cambio:** rehacer plano de líneas, offsets, hidrostáticas (C0.3), arreglo de cuadernas, recálculo de C1; ~+0,2–0,4 t por refuerzos de pantoque [EST]; y quedaríamos igual fuera de la serie en CDL y L/B. No se justifica por 4–8 % no demostrable.

**Aceleración vertical en el puesto de mando (Ord. 4.3.3.2; Hs 4 m, Lw 19,5 m ⇒ v_min = 4√Lw = 17,66 kn; 60–80 % = 10,6–14,1 kn ⇒ Fn_L 0,39–0,53).** Estimación de orden de magnitud con RAO NTUA (Fn 0,34, CDL 4,23, olas regulares) y espectro Bretschneider (`c0_ntua_aceleracion.py`), interpolando LCG→proa:
| Tp | a_rms/g en LCG (x = 0,42 Lw) | x = 0,55 Lw (10,7 m) | x = 0,65 Lw (12,7 m) |
|---|---|---|---|
| 7 s | 0,31 | 0,44 | 0,55 |
| 8,5 s | **0,27** | **0,36** | **0,43** |
| 10 s | 0,24 | 0,31 | 0,36 |
(L/B 4,00; L/B 5,50 da ≈ 8 % menos; L/B 7,00 da 1,7 veces más.) **Lectura: el límite de 0,275 g se cumple solo si el puesto de mando está cerca del LCG (≤ 0,45–0,5 Lw ≈ 9–9,8 m desde el espejo) y para períodos largos; a 0,55–0,65 Lw (cabina en x = 8,0–13,5 m, mando en la parte de proa) se esperaría 0,3–0,45 g.** Incertidumbre ±40 % (lectura de gráficos, Fn y CDL no coincidentes, ola regular→espectro lineal, sin ensayo). **Riesgo real de 4.3.3.2**; no se resuelve con el segundo pantoque sino con: (i) ubicar el puesto de mando en la mitad de popa de la cabina (x ≈ 9–10 m; coordinar con A3-25/26), (ii) astilla alta a proa (ver abajo), (iii) verificar con software de seakeeping (strip/Savitsky–Brown) en C1–C3 o consulta a la cátedra. La fórmula de Savitsky–Brown (1976), que NTUA_3 cita pero no reproduce, **no está en `fuentes/`** ⇒ Pedido a A2.

### A3-N04 | Ajustes de parámetros propuestos (sin modificar aún; impacto con `c0_ntua_variantes.py`, T 0,98 m, ρ 1,025)
| Variante | Δ a T = 0,98 | T para Δ base (34,88 t) | LCB/Lw | CB / CM / CWP | KMt | Lectura |
|---|---|---|---|---|---|---|
| Base | 34,88 t | 0,980 | 0,430 | 0,337 / 0,474 / 0,752 | 4,693 | – |
| **P1: astilla de proa 52° a 0,95 Lw y 62° en la roda** (hoy 38°/48°; NTUA ~55–70°) | −0,37 t (−1,1 %) | 0,985 (+5 mm) | **0,4247** (−0,5 % Lw) | 0,333 / 0,474 / 0,741 | 4,725 | **Recomendada.** Casi gratis: Δ, KM sin cambio relevante; menos golpeteo (C3) y mejor entrada; el LCB retrocede 0,10 m hacia el LCG (0,413) y baja el trimado estático de 0,35° a ≈ 0,23° por popa. Sin impacto en arreglo (zona de proa sin maquinaria; −1,2 m² de Awp). Potencia: ~0 (Savitsky no lo sensibiliza) |
| P2: astilla en sección media 23° (hoy 20°; NTUA 22°) | −2,56 t | 1,013 (+3,3 cm) | 0,426 | 0,340 / 0,445 / 0,781 | 4,492 | No recomendada: −0,20 m de KMt, CM 0,445 (< rango), pantoque 0,2 m sobre la flotación; la ganancia en aceleración no está respaldada por los papers |
| P3: astilla en espejo 12° (hoy 16°; NTUA 10°) | +2,51 t | 0,949 | 0,412 | 0,349 / 0,458 / 0,754 | 5,186 | No recomendada: Δ +2,5 t sobre el de cierre (o −3 cm de calado con Δ fijo), KMt +0,5 m, LCB 1,8 % Lw a proa del LCG y menos astilla a popa = más golpeteo (Savitsky–Brown: mayor astilla reduce n_cg, [NV]) |
| **P4 (arreglo, no forma): adelantar el LCG 0,2–0,3 m** | – | – | – | – | – | NTUA: trimado por proa 0,8° **reduce** R, por popa 0,5° la **aumenta** (NTUA_2 §4.4); nuestro LCB está 1,7 % Lw a proa del LCG (A3-19, trim +11,9 cm por popa = 0,35°, dentro de los ~0,5° que "no afectan significativamente"). Con P1 la brecha baja a 1,2 % Lw ⇒ adelantar ≈ 4 t de combustible ≈ 2 m (8 t·m) la anula. Savitsky: −1 kN por 1 % Lw que avanza el LCG, **cota superior** −1,2 kN (−3 %; ≈ −20 kW al eje) porque con Lk acotado el efecto es menor |
**LCB / B/T / Lw/b:** mantener (CB, B/T y S dentro de la serie; Lw/b = 3,69 cumple 4.3.1.3). No adelantar más el LCB (la serie lo tiene más a popa, ≈ 0,36–0,40 Lw).
**Recomendación a debatir con A4:** adoptar **P1** (y spray rails a evaluar por A4) y **P4** (arreglo: tanque de combustible/pesos 0,2–0,3 m a proa), mantener pantoque simple. Si A4 acuerda, A3 aplica P1 en `casco_params.json` y regenera C0.3 (offsets, hidrostáticas, DXF).

### Debate con Agente 4 (NTUA) — propuestas
1. A4: ¿acepta que NTUA no justifica el doble pantoque (ganancia 4–8 % ≈ incertidumbre de Savitsky, atribuida al espejo ancho que ya tenemos)?
2. A4: evaluar tiras de pantoque/spray rails (+R aire/mojado) y, **como contraste** (no método principal), leer C_R de NTUA para L/B 4,00 (CDL 4,23, Fn 0,78) con su CF ITTC-57 para cotejar los 41,9 kN. Ojo: es extrapolación (CDL +8 %, Lw/bwl −14 %).
3. A4: ¿acepta P4 (mover pesos 0,2–0,3 m a proa) y la ubicación del puesto de mando en x ≈ 9–10 m (0,46–0,51 Lw)?
4. Ambos: tratar el 4.3.3.2 (RMS 0,275 g) como **riesgo abierto**: la estimación NTUA da 0,27–0,36 g en el LCG–0,55 Lw.

### Pedidos al Agente 2 (NTUA)
- Savitsky & Brown (1976), "Procedures for hydrodynamic evaluation of planing hulls in smooth and rough water", Marine Technology 13(4): fórmula de n_cg (aceleración en LCG y proa, β, L/B, CΔ).
- Grigoropoulos & Loukakis (2002), SNAME Trans. 110 (Part I): tabla numérica de C_R de la serie, para extraer CP/CM/CWP y C_R sin lectura gráfica.
- Blount & Hankley (1976) (ensayos a escala real DC vs pantoque simple) y Series 62 (Clement–Blount 1963): CP, CM, CWP, LCB.
- Aclarar el origen de la "sección media" (LWL/2 o LOA/2) de la Tabla 1 NTUA (afecta LCB: 0,36 vs 0,40 Lw).


---
# A3-35…A3-40 – Decisión de la alumna (Ana): 2 camas, toilette, cocina + piso de cabina 2,95 m + astilla de proa P1 (Agente 3, 2026-12-05)
Reproducir (desde `calculos/agente3/`): `python3 c03_ajuste.py && python3 c03_genera.py && python3 c04_arreglo.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c04_valores_finales.py`. Salidas: `salida_c04/arreglo_general.json` (claves nuevas `alojamiento`, `toilette`, `cocina`, `nuevos_items_para_A4`), `mamparos_espacios.csv`, `verificaciones_c04.csv` (38 cumplen; 1 incumple, ya conocido: cobertura de hélice 0,35 D), `croquis_arreglo_c04.png`, `salida_c03/*`. Estado: **propuesta** (pendiente de ratificación de A4). [EST] = estimado, sin fuente en `fuentes/`.

## A3-35 | C0.3 | Astilla de proa P1 aplicada (52° a 0,95 Lw, 62° en la roda; antes 38°/48°) — estado: propuesta
- **A4 no objetó P1**: "Debate con Agente 3" de `decisiones_agente4.md` no menciona P1 ni P4 (se leyó completo). Se aplica por instrucción; es reversible (valores previos de `beta_pts`: 38° a 0,95 Lw y 48° en la roda, en `casco.py` línea 54; luego correr `c03_ajuste.py`).
- Se **reajustó** el casco (`c03_ajuste.py`) para conservar Δ = 34,884 t y LCB = 0,430 Lw: x_ks 7,08 → 8,14 m, m_k 4,94 → 5,08, rocker 0,338 → 0,342 m. Efecto (regenerado `salida_c03`): KMt 4,693 → **4,668 m**, KB 0,691 → 0,688, BMt 4,002 → 3,980, CWP 0,752 → **0,744**, Awp 77,6 → 76,7 m², S 84,1 → 83,7 m², LCF 0,413 → 0,408 Lw, MTC 0,951 → 0,907 t·m/cm, bwl 5,289 → 5,285 m; CB/CP/CM 0,337/0,710/0,474 (sin cambio relevante); GMt de salida 2,98 → **2,96 m**; asiento de salida 8,1 → 8,0 cm por popa. Verificaciones 4.3.1.x/4.3.3.1 siguen cumpliendo; francobordo en Ppr 2 095 mm. Potencia: sin efecto (Savitsky usa b, β(CG), no la astilla de proa).
- Avisar a A4: KMt 4,668 (con asiento: recalcular) en lugar de 4,693/4,834 de su tabla canónica; Δ, T y LCB no cambian.

## A3-36 | C0.4 | Alojamiento: 2 cuchetas — estado: propuesta
- **Ubicación**: bajo cubierta, local E4 (x 10,0–14,0 m, entre BH3 y BH4), una cucheta por banda (CU_E, CU_B), x 10,2–12,2 m, cabeza a proa. Razones: (i) es el espacio bajo cubierta más cercano al LCG (8,2 m) que **permite cumplir Ord. 4.8.3** (no motores ni tanques de combustible bajo alojamiento: motores x 6,0–8,5; combustible x 2,5–5,0; BH3 en x = 10,0 entre ambos); (ii) a proa de x = 12,2 m la aceleración vertical crece (RAO NTUA, A3-N03: 0,36–0,43 g rms a 0,55–0,65 Lw vs 0,27 g en el LCG) y los golpes de proa son mayores: la cucheta queda a 0,52–0,63 Lw, es el compromiso mínimo posible; (iii) la proa (E5/E6) tiene altura libre insuficiente (< 1,6 m). Tanques de agua bajo las cuchetas (ver A3-37).
- **Dimensiones**: colchón 2,00 × 0,75 m (≥ 1,90 × 0,70 pedido), base z = 1,00, tope de colchón z = 1,10 m; altura libre sobre el colchón 1,26 m (≥ 0,75 m [EST]); semimanga interior del casco a z = 1,10: 2,12 m (colchón llega a y = 1,30). Pasillo central rebajado (|y| ≤ 0,55; piso z = 0,38 m; ancho 1,10 m) con **altura libre 2,00–2,12 m ≥ 1,98 m** (viga de cubierta 0,09 m [EST]) en x 10,9–13,9 m.
- **Acceso**: escalera marinera a 63° (pasamanos ambos lados) desde la cabina: abertura de 0,75 × 0,60 m en el piso de cabina, en el pasillo transversal (x 10,15–10,90, entre fila 2 y tripulantes, sin tocar butacas), trunk estanco bajo el piso, tapa enrasada. **Salida de emergencia**: escotilla 0,60 × 0,60 m (0,36 m²) a cubierta de proa (x 13,35–13,95), escala vertical, abatible desde ambos lados, enrasada (4.4.2.1); separada 2,2 m de la escalera (2 vías independientes). Pendiente de 63° y 0,36 m² son [EST] (la Ord. 4-17 no fija escalas de alojamiento ni salidas de espacios bajo cubierta).
- **Ventilación**: 8 renovaciones/h sobre 27,8 m³ netos (34,8 brutos × 0,80) = 223 m³/h (mínimo 2 × 30 m³/h); extractor 12/24 V en la escotilla de escape, toma por el HVAC de cabina con rejillas a nivel de cucheta, 2 hongos de ventilación en cubierta [EST].
- **Ruido/fuego**: BH3 con aislación acústica/térmica/ignífuga (A-0 [EST]); la cabecera de popa queda a 1,7 m del motor: ruido en cucheta a verificar (objetivo < 70 dB(A) [EST], C4/C5).
- **Normativa**: PNA solo da 4.8.3 (alojamiento), 4.6.2.x (cabina, salidas) y 4.6.3 (sanitarios); **no hay norma PNA de dimensiones de cuchetas**. Referencias [NV, no están en `fuentes/`]: MLC 2006 Norma A3.1 (camarote ≥ 198 × 80 cm; ≥ 203 cm de altura libre; ships ≥ 200 GT, **no aplicable**, solo orientación: nuestra altura libre sobre colchón es menor por ser cucheta de descanso, no camarote), ISO 9094 (protección contra incendio en embarcaciones pequeñas), SOLAS II-2/13 (medios de escape, analogía). 
- **Pendiente de interpretación PNA**: la cabina de butacas (x 7,5–13,0) ya estaba sobre la sala de máquinas (E3) desde A3-25; si la PNA la considerara "espacio de alojamiento" (4.8.3), haría falta piso/cielo de E3 con aislación A-0 y estanqueidad al gas. Las cuchetas **no** están sobre motores.

## A3-37 | C0.4 | Toilette con inodoro marino y lavamanos; verificación del tanque de aguas negras — estado: propuesta
- Se mantiene en el vestíbulo de cabina, babor (x 7,55–8,50; y −1,45…−0,45; 0,95 × 1,00 m): inodoro marino eléctrico con trituradora (0,37 × 0,46 m) y lavamanos (0,30 × 0,25 m), puerta plegable/corrediza de 0,60 m (no invade el pasillo central de 0,70 m). Cumple 4.6.3 (viaje redondo > 1 h). Sobre cubierta, accesible sin escalera y a mitad de eslora.
- **Tanques**: aguas negras 120 L útiles (TAN, babor, bajo cucheta de babor, extremo de popa, x 10,3–11,1) frente a demanda 11 personas × 4 usos × 2,5 L = **110 L/día** (92 %): **alcanza para 24 h, sin cambios de volumen**; las 2 camas no suman personas (son 8 + 3). Descarga a tierra o a mar fuera de 12 MN [EST, MARPOL Anexo IV a confirmar]. Aguas grises 100 L (lavamanos 11 × 4 × 1 L + pileta ≈ 25 L = 69 L/día) y agua dulce 200 L (150 L/día con +35 %): alcanzan. Tanque negro cerrado con venteo a cubierta, **no** debajo del anafe ni de zona de víveres; la tubería baja por el vacío entre cubierta y piso de cabina (≥ 5° de pendiente, sifón).
- TAD/TAN/TAG (zonas en `arreglo_general.json`) se reubican debajo de las cuchetas: topes de tanque z = 0,84 / 0,71 / 0,69 m < base de cucheta 1,00 m (salida de `c04_cierre_trim.py`, módulo de A4 sin editar).

## A3-38 | C0.4 | Cocina con anafe eléctrico (sin gas) — estado: propuesta
- **Ubicación**: vestíbulo de cabina, estribor (x 7,55–8,50; y 0,45–1,45): mesada de 0,90 m de altura × 0,60 m de fondo con **pileta** (0,40 × 0,34), **anafe eléctrico** de 2 zonas × 1,2 kW (inducción/vitrocerámico, barras antivuelco), **heladera** bajo mesada 12/24 V de ~60 L y campana/extractor a cubierta, detector de humo/calor (C4). Reemplaza al pañol de la cabina (los chalecos van bajo butacas, 4.6.2.3). No invade el pasillo central ni la puerta de popa (|y| ≤ 0,35; la mesada empieza en y = 0,45). Está en el nivel de la cabina, junto a las puertas, con salida directa a cubierta (no bajo cubierta junto a los durmientes).
- **Por qué eléctrico y no gas**: (i) el GLP es más pesado que el aire y se acumula en sentinas/locales bajos (riesgo de explosión), exige locker ventilado en cubierta, válvulas y detectores (ISO 10239 [NV]); (ii) el casco ya tiene sistemas de gases inflamables y combustible (Ord. 4.8.2–4.8.5) y no conviene sumar otro combustible; (iii) la lancha tiene grupo electrogeno y baterías 12/24 V (C5); (iv) la inducción no tiene llama y se apaga al retirar la olla. Costo: depender del GEN/tierra para cocinar (2,4 kW pico) [EST]; **potencia del GEN no definida en `fuentes/`: pedido a A4/Agente 2** (ver abajo). Uso previsto: lancha en espera/atracada o a poca velocidad; no se cocina a 21 kn.
- Visibilidad de popa del puesto de gobierno: la mesada (0,90 m) queda por debajo del respaldo de butacas (1,05 m) que ya limita el rayo: sin cambio (h_min 1,26 m en x = 7).

## A3-39 | C0.4 / R-06 | Piso de cabina a 2,95 m aplicado — estado: propuesta
`c04_arreglo.py`: Z_CAB 3,05 → **2,95** (cielorraso 4,95; techo 5,05; mástil base 5,05, tope 8,05); umbral medido **solo en puertas** (x 7,5 y 10,55): **0,492 m ≥ 0,45** (el mínimo en toda la cabina daba 0,40, falso incumplimiento); VCG de los 7 ítems apoyados en el piso −0,10 m (igual que A4 v2). `arreglo_general.json`/`mamparos_espacios.csv`/`valores_finales_C0.md` actualizados (piso 2,95 m, E4 = alojamiento). Resultado del cierre (con casco P1 y nuevos ítems): rosca 29,64 t sin cambio (los ítems nuevos se absorben en el margen de diseño de A4), LCG 8,583 m (0,440 Lw), KG 1,818 m; plena carga LCG 8,194 m (0,420 Lw), asiento 7,5 cm por proa (ver `cierre_trim_c04.txt`).

## A3-40 | Hojas de ruta
### Para el Agente 4 (ítems nuevos; ejes x desde espejo + proa, y + estribor, z desde línea base; masas [EST]; total 0,391 t)
| Ítem | Masa t | x | y | z |
|---|---|---|---|---|
| 2 cuchetas (estructura + colchón + ropa de cama + estiba; 2 × 50 kg) | 0,100 | 11,2 | ±0,93 | 1,10 |
| Escalera + trunk + tapa estanca (piso cabina) | 0,045 | 10,9 | 0 | 1,75 |
| Escotilla de escape + escala vertical | 0,030 | 13,65 | 0 | 1,50 |
| Aislación BH3 y cielo del alojamiento (7 m² × 8 kg/m²) | 0,056 | 10,1 | 0 | 1,40 |
| Ventilación del alojamiento (extractor, ductos, hongos) | 0,020 | 12,8 | 0 | 2,10 |
| Toilette (inodoro marino, lavamanos, tabiques; parte puede estar ya en "habilitación") | 0,045 | 8,0 | −0,95 | 3,35 |
| Cocina (mesada, pileta, anafe, heladera 60 L, muebles, extractor) | 0,095 | 8,0 | +0,95 | 3,40 |
- **Propuesta**: absorber los 0,391 t en el "margen de diseño" 15 % (reducido en esa cantidad en el arreglo: Δ y rosca no cambian); si A4 prefiere sumarlos, Δ +0,39 t (+1,1 %): T +1 cm. Decide A4. Tanques TAD/TAN/TAG movidos bajo las cuchetas (centros nuevos en `tanques_c04_A3.csv`: AD x 11,60 / NG x 10,70 / GR x 11,59). Carga eléctrica nueva: anafe 2,4 kW pico, heladera ~60 W, extractores ~0,2 kW: verificar GEN (potencia no definida en las fuentes). KMt nuevo 4,668 m (P1). No hay cambios en combustible (4 083 L) ni autonomía.
### Para el Agente 5 (cambios de plano)
1. Piso de cabina **2,95 m** (cielorraso 4,95, techo 5,05, mástil 8,05); umbral 492 mm en puertas.
2. Perfil/plantas: **E4 = alojamiento** (x 10–14): 2 cuchetas 2,00 × 0,75 m, pasillo rebajado z 0,38, escalera a cabina (abertura 0,75 × 0,60 en piso de cabina x 10,15–10,90), escotilla de escape 0,60 × 0,60 en cubierta x 13,35–13,95, tanques de agua bajo cuchetas (tabla `salida_c04/tanques_c04_A3.csv`), pañoles laterales de repuestos x 12,35–13,85.
3. Cabina: toilette (babor) y **cocina (estribor, reemplaza al pañol)** en el vestíbulo; símbolos de anafe, pileta, heladera, inodoro, lavamanos (coordenadas en `arreglo_general.json` → `cocina`, `toilette`).
4. Casco: líneas, offsets, hidrostáticas y DXF regenerados con P1 (`salida_c03/`): usar KMt 4,668 m, CWP 0,744, LCF 0,408 Lw.
5. Tabla de verificaciones: agregar 4.8.3 (cuchetas, no sobre motores/combustible), 4.6.3 (toilette) y las filas nuevas de `verificaciones_c04.csv`.
### Pedidos al Agente 2
- Fuente verificable de habitabilidad: MLC 2006 A3.1 / reglamentación PNA de alojamiento de embarcaciones menores, ISO 9094 (cocina y fuego), ISO 10239 (GLP, para sustentar que se descarta), y la potencia del grupo electrógeno de las lanchas modelo.
### Debate con Agente 4
- A4: (a) ¿absorbe los 0,391 t en el margen o suma a rosca? (b) ¿ratifica P1 (A3-35) y recalcula KMt/GMt en la tabla canónica? (c) ¿potencia del GEN para 2,4 kW de cocina?


---
# A3-41…A3-48 – Corrección del arreglo por la auditoría normativa de A5 (N-01…N-47) (Agente 3, 2026-12-05)
Reproducir (desde `calculos/agente3/`): `python3 c04_arreglo.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c04_valores_finales.py`. Nuevo: `c04_evacuacion.py` (llamado por `c04_arreglo.py`), `salida_c04/evacuacion_c04.csv`. Salidas actualizadas: `arreglo_general.json` (claves nuevas `escaleras[*]` con peldaños, `locales_alturas_netas`, `evacuacion`, `nuevos_items_A3_41_para_A4`), `mamparos_espacios.csv`, `verificaciones_c04.csv` (65 cumplen; 1 incumple, ya conocida: cobertura de hélice 0,35 D), `croquis_arreglo_c04.png`. Estado de todas: **propuesta** (pendiente de A4/A5). Fuentes usadas: `fuentes/F11` (HSC cap. 4), `F12` (SOLAS II-2/13), `F13` (ISO 14122-3 parcial; confirmado solo 600 ≤ g + 2h ≤ 660 mm), todas "V-extracto" y por **analogía** (no obligatorias para una lancha de 11 personas); Workboat Code y alto de puertas/escotillas de escape: no encontrados (F15 pendiente) → se adoptan valores [EST] declarados. Criterio de persona: 1,80 m con casco/chaleco, cuerpo a 0,30 m hacia el lado del pie (A5), margen horizontal ≥ 0,10 m y vertical ≥ 0,05 m.

## A3-41 | N-02…N-07 | Escaleras de cabina (ESC_SM y ESC_ALOJ) — estado: propuesta
| | ESC_SM (cabina → sala de máquinas E3) | ESC_ALOJ (cabina → alojamiento E4) |
|---|---|---|
| Rango z | 2,95 → 0,70 (2,25 m) | 2,95 → 0,38 (2,57 m) |
| Peldaños | 10 contrahuellas h = 0,225 m, huella g = 0,18 m | 11 contrahuellas h = 0,2336 m, g = 0,14 m |
| g + 2h | **0,630 m** ∈ [0,600; 0,660] (ISO 14122-3 cl. 5.1) | **0,607 m** ∈ [0,600; 0,660] |
| Pendiente (valor único) | **51,3°** (antes 48,4/49,6/50/56°) | **59,1°** (antes 63,2°) |
| Tipo | escala de peldaños (stepladder, 45–75°), antideslizante | ídem; ambas con pasamanos a ambos lados, Ø 32 mm, 0,95 m normal a la línea de peldaños, prolongados 0,30 m sobre el piso desde el **borde superior** (N-13) |
| Ancho libre | 0,60 m (abertura 0,70 m) | 0,60 m (antes 0,56; abertura 0,70 m) |
| Sentido / pie | baja hacia popa, tope x 9,95, pie x 8,15 entre los motores | baja hacia proa, tope x 10,40, pie x 11,94 |
| Abertura del piso de cabina | x 7,95–9,95 × y ±0,35 | x 10,40–12,00 × y −0,45…+0,25 (1,60 × 0,70 m, 2 hojas) |
| Abertura en cubierta/trunk | x 7,70–9,95 | x 10,40–12,30 |
| Libre vertical sobre cada peldaño | **2,225 m** ≥ 1,90 | **2,234 m** ≥ 1,90 |
| Cabeza (margen horizontal / holgura vertical mín.) | **0,144 m / 0,051 m** (antes ≈ 0) | **0,134 m / 0,052 m** |
- Cálculo en `escalera_incl()` (400 posiciones de pies a lo largo de la línea de peldaños; cabeza contra viga de cubierta z_d − 0,09, cara inferior del piso de cabina 2,85 y cielorraso). La abertura del piso y el trunk de cubierta (el vacío entre cubierta 2,455 y piso 2,95 se encaja con paredes) cubren toda la trayectoria; en el pie de ESC_SM se puede estar erguido (el trunk llega 0,15 m a popa de la cabeza), aunque E3 solo mida 1,66 m netos.
- **N-07**: la abertura ya no pisa T2: se **reubicaron los tripulantes** (respaldos x 10,85, −0,05 m; T1 y = +1,175; T2 −0,70; T3 −1,15; T2–T3 contiguos como las butacas de prácticos). Pasillos: transversal 0,71 m; entre tripulantes **0,70 m con la escotilla abierta / 1,43 m cerrada**; frente a la consola 0,73 m (todos ≥ 0,70, 4.6.2.4; N-15, N-16, N-17). Rellano compartido entre ambas aberturas: 0,45 m (x 9,95–10,40); no se abren a la vez.
- **N-05/N-08**: tapas con traba, cerradas en navegación, se abren solo en puerto; la abertura de ESC_SM coincide con el pasillo central (0,70 m); cuando está cerrada el pasillo es continuo. Sin choque con butacas, consola, cocina ni toilette (verificado numéricamente). El pozo TSL (x 8,8–9,4) queda bajo la escala.
- **N-01**: el salto cubierta→cabina (0,484–0,494 m) se mantiene en un solo paso (4.4.2.1 prohíbe peldaños exteriores); se agregan 2 agarraderas verticales de 0,40 m (0,9–1,3 m de altura) a cada lado de cada puerta, barra en el marco y umbral antideslizante (`cubierta.agarraderas_puertas`).

## A3-42 | N-09, N-10, N-11, N-36 | Escapes y segunda vía de locales técnicos — estado: propuesta
- **ESC_EMERG** (alojamiento → cubierta): 0,70 × 0,70 m = 0,49 m² (≥ 0,25 de 4.6.2.5 y ≥ 500 × 700 por analogía con 4.6.2.6); escala vertical de 8 peldaños cada 0,276 m, ancho 0,50 m, libre detrás 0,15 m, en x 13,80 contra BH4; a 1,86 m del pie de ESC_ALOJ (HSC 4.7.12: dos vías separadas). Escala vertical: ISO 14122-4 **no verificada**, valores [EST].
- **ESC_E3** (nueva, segunda salida de la sala de máquinas): escotilla de escape enrasada 0,70 × 0,70 m a la cubierta de popa en x 5,55–6,25, escala vertical contra BH2 (x 5,70), en el pasillo central entre motores; separada 2,45 m del pie de ESC_SM. **ESC_AUX2** (nueva, E2 con CO₂ fijo): escotilla 0,70 × 0,70 en x 2,05–2,75, escala contra BH1 (x 2,15); ESC_AUX se amplía a 0,70 × 0,70 (x 4,35); separación 2,20 m.
- **Norma encontrada (F11, F12, analogía, V-extracto)**: HSC 4.7.17 y SOLAS II-2/13.4.2.3 aceptan **un solo medio** de escape en un espacio de máquinas < 5 m de largo (≈ 5 m) sin entrada de rutina; E3 mide 4,5 m y E2 3,5 m. Se adoptan igualmente **dos vías** (el pedido de A5 y la presencia de CO₂ en E2), a costa de 0,07 t [EST]. E1 y E5/E6 (2,0 m, pañoles, sin presencia permanente, sin CO₂) mantienen una sola vía, justificadas por esa misma regla (entrada ocasional, 4.7.18). Falta dato: tamaño de escotilla de escape (no hay valor en F11–F12): se adopta 0,70 × 0,70 [EST].
- Todas las tapas en cubierta de embarco: **enrasadas, estancas, sin brazola** (R-12); las notas de ESC_POP/ESC_AUX ya no dicen "brazola 450" (N-37). ESC_PP movida a y = −0,70 para no pisar la cuna de la balsa (y ≥ −0,35).
- 4.4.1: toda abertura bajo cubierta es tapa al ras o está dentro del casillaje (trunk de ESC_SM/ESC_ALOJ bajo el piso de cabina).

## A3-43 | N-19, N-21, N-31, N-33, N-12, N-40 | Puertas, ventanas de escape, techo — estado: propuesta
- **Puertas** (popa crujía y laterales x 10,55): ancho libre 0,70 m, **alto 1,95 m** (antes 1,85–1,90; cabina neta 2,00 m), umbral 0,484–0,494 m ≥ 0,45 m (4.5), abren **hacia afuera** (ruta de evacuación); las laterales con la hoja abatida 180° contra el casillaje y retén, dejando 1,23 − 0,06 = 1,17 m de pasillo lateral (a 90° quedarían 0,53 m < 0,70, 4.4.2.3). Accionamiento desde ambos lados, cartel fotoluminiscente, iluminación de emergencia 12/24 V y vidrio inastillable (4.6.2.7): especificados; el equipo es de C4.
- **Salida a proa del último asiento (N-31)**: dos **ventanas de escape destacables** de 0,60 × 0,80 m (≥ 500 × 700, 4.6.2.6; 4.6.2.5 admite una ventana destacable) a ambos lados en x 11,50–12,10 (antes del chaflán de 12,1), con antepecho 0,40 m, bisagras a proa y maniguetas. No se usó una puerta porque el umbral en x ≥ 11,9 baja de 0,45 m (0,450 en x 11,9; 0,441 en x 12,1; verificado) y T1 está contra la pared. Total: 3 puertas + 2 ventanas + techo.
- **S_TECHO** 0,60 × 0,60 = 0,36 m² (antes 0,275), brazola 0,45 m, **acceso interior por escala rebatible** (7 peldaños cada ≤ 0,30 m, articulada en la tapa) y exterior por peldaño/agarradera sobre la brazola; **escala exterior** (babor, mamparo de popa, y = −1,25, ancho 0,45 m, peldaños ≤ 0,30 m, 2,60 m de altura): no reduce el pasillo lateral (1,23 − 0,30 = 0,93 m ≥ 0,70).
- Mástil: tope z 8,05 m = **7,07 m sobre la flotación** (abatible) (N-30).

## A3-44 | N-24…N-29 | Alturas netas y locales técnicos — estado: propuesta
- **Viga única 0,09 m + revestimiento 0,01 m** en todo el arreglo. La inconsistencia 0,075/0,09 m de la auditoría: `c04_arreglo.py` y el JSON siempre usaron 0,09 (el mínimo 1,996 m sale de 2,465 − 0,09 − 0,38); no existe 0,075 en el código (se unifica y se documenta; el "2,00–2,12" de A3-36 era redondeo).
- **Cabina neta 2,00 m** = techo 5,05 − viga 0,09 − revestimiento 0,01 − piso terminado 2,95 (margen 20 mm sobre 1,98; ductos HVAC solo en rincones |y| > 1,2 y luminarias embutidas: no reducen el pasillo; asegurar en C3 que la estructura de techo no supere 0,10 m, o subir el techo). **Alojamiento**: pasillo 1,996–2,125 m (margen 16 mm; criterio extendido, la 4-17 no lo exige allí); cuchetas 1,26 m libres.
- **E1 1,42 m, E2 1,48 m, E3 1,66 m (erguido 2,15 m dentro del trunk), E5 1,51 m, E6 1,38 m netos**: son espacios **sin tránsito habitual** (acceso en puerto, sin puesto permanente); 4.6.2.8 habla de la cabina "donde transiten personas" y **no aplica**. Alternativa no adoptada para E3: casillaje bajo cabina hasta el piso (+0,48 m netos), a costa de estructura y masa.

## A3-45 | N-23, N-34, N-46, N-47 | Cubierta — estado: propuesta
- Pasamanos: tramos [0,30–1,0] y [2,2–17,0] (arranque en el extremo de popa), coinciden con la nota. Hongos de ventilación del alojamiento: **al techo de cabina** (x 12,4, y ±1,30, brazola 0,30 m), con ductos Ø 125 mm por los montantes de la consola, fuera de las áreas de embarco (R-12; N-38). Área de embarco de proa neta de la balsa: 25,3 − 0,98 = **24,3 m²** (las escotillas enrasadas no son obstáculo; los pasillos laterales ≥ 1,23 m no cambian).
- Sin cambio (quedan para A4/A5): cámara de popa (N-46), cobertura de hélice 0,35 D (N-47, C2), cocina: detector/extintor (N-44, C4/C5), 4.8.3 con cabina sobre E3 (N-45, consulta a Prefectura), accionamiento eléctrico de puertas/ventanas (C4).

## A3-46 | N-35 | Tiempo de evacuación — [EST], estado: propuesta
`c04_evacuacion.py` (método de distancias, velocidades y flujo por puerta; MSC.1/Circ.1533 simplificado, **no verificado**). Asignación: P1–P4 → puerta de popa; P5–P6 → puerta lateral de babor; P7–P8 → puerta lateral de estribor; T1 → ventana de estribor; T2–T3 → ventana de babor; luego recorrido por el pasillo lateral hasta el puesto de reunión (x 14–16, babor). Parámetros [EST]: reacción 10 s (15), chaleco 30 s (60), velocidad en cabina 1,0 (0,7) m/s, en cubierta 0,8 (0,6) m/s, flujo 1,3 (1,0) p/(s·m), umbral 1,5 (3,0) s, ventana 6 (10) s, posicionado 5 (10) s.
| Escenario | Tiempo | Margen sobre 180 s |
|---|---|---|
| central | **71 s** | 109 s |
| pesimista | **123 s** | 57 s |
| pesimista + puerta lateral de babor bloqueada | 123 s | 57 s |
| pesimista + puerta de popa bloqueada | **126 s** | 54 s |
Domina el tiempo de colocación del chaleco (30–60 s); es una estimación, no la prueba del Agregado 4 punto 6 (la hace la Prefectura, 4.6.2.11). Detalle: `salida_c04/evacuacion_c04.csv`.

## A3-47 | Resumen por ítem de la auditoría
N-01 agarraderas (A3-41) · N-02/N-03 unificado 51,3° y peldaños (A3-41) · N-04/N-07 abertura y cabeza (A3-41) · N-05/N-08 tapas con traba · N-06 ancho 0,60 m (A3-41) · N-09 escape 0,70 × 0,70 · N-10/N-11 (A3-42) · N-12/N-40 (A3-43) · N-13 pasamanos 0,95 m desde el borde superior · N-14 pasillo 0,70 m neto con apoyabrazos retráctiles · N-15 → 0,70/1,43 · N-16/N-17 0,71/0,73 · N-19/N-21 (A3-43) · N-23 (A3-45) · N-24…N-29 (A3-44) · N-30 · N-31 ventanas · N-33 especificado (equipo en C4) · N-34 · N-35 (A3-46) · N-37/N-38 · fuera de A3: N-39 (fabricante), N-44…N-47.

## Para el Agente 4 (C0.4; cambios que mueven masas; ejes x desde espejo + proa, y + estribor, z desde línea base; masas [EST], **no** incluidas en los 0,391 t de A3-40: ver `nuevos_items_A3_41_para_A4`; total **+0,190 t**)
| Ítem | Masa t | x | y | z |
|---|---|---|---|---|
| Trunk/tapa/peldaños de ESC_SM | 0,045 | 8,9 | 0 | 2,2 |
| ESC_E3 (escotilla + escala) | 0,035 | 5,70 | 0 | 1,6 |
| ESC_AUX2 | 0,030 | 2,15 | 0 | 1,7 |
| ESC_AUX 0,70 × 0,70 | 0,005 | 4,35 | 0 | 1,7 |
| 2 ventanas de escape | 0,040 | 11,8 | 0 | 3,8 |
| Escalas de techo + brazola | 0,025 | 8,3 | −0,6 | 3,9 |
| Agarraderas | 0,010 | 10,0 | 0 | 3,6 |
- **Posiciones corregidas de ítems ya adoptados** (misma masa): ESCALERA_ALOJ x 10,9 → 11,2, y −0,10 (abertura 1,6 m); ESCAPE x 13,65 → 13,80 (0,70 × 0,70); VENT_ALOJ x 12,8 → 12,4, z 2,10 → 3,60 (hongos al techo). Butacas de tripulantes: x −0,05 m; y T1 +1,05 → +1,175, T2 0 → −0,70, T3 −1,05 → −1,15 (efecto en TCG ≈ −0,001 m, despreciable). El cierre de trimado de A3 (`cierre_trim_c04.txt`) se regeneró con las posiciones nuevas (los +0,19 t no están sumados: A4 decide si los absorbe en el margen, 13,3 % → ≈ 12,7 %, o los suma).
- Pedido: comprobar con A4 si ESC_E3 (x 5,55–6,25, |y| < 0,35) interfiere con la bancada/cajas de aceite (x 3,55–4,15) o con tuberías de combustible; ESC_AUX2 (x 2,05–2,75) con GEN/TAB (|y| ≥ 0,55: libre).

## Para el Agente 5 (cambios de plano)
1. Perfil/plantas: **ESC_SM** baja **hacia popa** desde x 9,95 (z 2,95) a x 8,15 (z 0,70), 51,3°, abertura de piso x 7,95–9,95 × y ±0,35, trunk en cubierta x 7,70–9,95; **ESC_ALOJ** baja hacia proa desde x 10,40 a x 11,94, 59,1°, abertura x 10,40–12,00 × y −0,45…+0,25. Cotas de peldaños en `escaleras[*].peldanos`. Informe: unificar ángulos (51,3° y 59,1°; borrar 48,4/49,6/50/56/63°).
2. **Tripulantes**: T1 (x 10,85–11,47, y +0,95…+1,40), T2 (y −0,925…−0,475), T3 (−1,375…−0,925); pasillos 0,71 / 0,70–1,43 / 0,73.
3. Nuevas **escotillas enrasadas** de 0,70 × 0,70 en la cubierta de popa: ESC_E3 (x 5,55–6,25) y ESC_AUX2 (x 2,05–2,75); ESC_AUX x 3,85–4,55; ESC_EMERG x 13,25–13,95 (y ±0,35), escala en x 13,80; ESC_PP en y −0,70 (x 15,3–15,9).
4. Puertas: alto 1,95 m, abren hacia afuera (laterales 180° contra el casillaje, hoja hacia popa); **ventanas de escape** 0,60 × 0,80 (antepecho 0,40 m) en x 11,50–12,10, ambos costados; S_TECHO 0,60 × 0,60; escala rebatible interior y escala exterior (y −1,25); agarraderas en las puertas.
5. Techo: hongos de ventilación en x 12,4, y ±1,30 (brazola 0,30); sin hongos en la cubierta de proa. Mástil: tope 8,05 m (7,07 m sobre la flotación).
6. Pasamanos de cubierta desde x 0,30 (tramos 0,30–1,0 y 2,2–17,0). Informe: sección 4.6.2 con las alturas netas (cabina 2,00 m; E1 1,42; E2 1,48; E3 1,66 m), la justificación de "sin tránsito habitual", la estimación de evacuación (71/123/126 s) rotulada [EST] y la lista de referencias externas **analogía, V-extracto** (F11–F13).

## Pedidos al Agente 2
- Altura/ancho de escotillas de escape y pendiente máxima de escaleras en una norma verificable (ISO 9094 cl. 6.2.2, ISO 14122-3 ángulos/pasamanos, ISO 14122-4); Workboat Code (F15 pendiente); MSC.1/Circ.1533 (velocidades y flujos).

## Debate con Agente 4
- A4: (a) ¿acepta el cambio de butacas de tripulantes (T2–T3 contiguos a babor, T1 a estribor, x −0,05 m) y la visión del patrón (ojos x 11,10, antes 11,15; altura mínima visible a proa en x = 14 m: 0,55 m)? (b) ¿absorbe los +0,19 t o los suma? (c) ¿Prefiere un solo medio en E2 (HSC 4.7.17 lo aceptaría) para ahorrar 0,03 t? Propuesta de A3: mantener 2 por el CO₂.

### Respuesta a A4-27…A4-36 y "Para el Agente 3" (túnel, ángulo eje–flujo, cierre v6) — 2026-12-05
Reproducir: `cd calculos/agente3 && python3 c04_eje_psi.py` (salida `salida_c04/eje_psi.txt`); luego `python3 c04_arreglo.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c04_valores_finales.py`. Método de ψ = el de A4 (`helice_tunel.inclinacion`: arccos(cos(elev+τ)·cos(planta)), τ 4,10°); pérdida 0,25 %/° = [EST] de A4, sin fuente (F16 Gerr no accesible).

**A3-48 | C2 / C0.4 | Ángulo eje–flujo ψ ≈ 15°: no se puede bajar con el arreglo; se acepta como [EST] provisional — estado: propuesta (pendiente de A4)**
- Hallazgo: cuando los motores se corren hacia afuera, la divergencia en planta baja (7,9° → 0°) pero el cárter sube con la astilla muerta (z 0,63 → 0,78 m a y 1,60) y la elevación sube (8,9° → 11,5°): el ψ casi no cambia. Elevación + trimado (13°) domina; la planta suma poco (en cuadratura).
| Opción (D 0,90; hub (1,30; yp; z)) | yf / yp m | elev / planta ° | ψ ° | Δη_o [EST] | pasillo entre motores m | tapa–cubierta libre m | ΔKG m | ΔLCG m | cobertura hélice |
|---|---|---|---|---|---|---|---|---|---|
| R (A4-32, base) | 1,10 / 1,75 | 8,9 / 7,9 | 15,2 | 0 | 1,10 | 0,28 | 0 | 0 | 0,39 D |
| M1 motores a y 1,25 | 1,25 / 1,75 | 9,5 / 6,1 | 14,9 | +0,1 % | 1,40 | 0,23 | +0,004 | 0 | 0,39 D |
| M2 motores a y 1,40 | 1,40 / 1,75 | 10,1 / 4,3 | 14,8 | +0,1 % | 1,70 | 0,18 | +0,008 | 0 | 0,39 D |
| M3 paralelos a crujía (y 1,60 / hélice 1,60) | 1,60 / 1,60 | 11,5 / 0 | 15,6 | −0,1 % | 2,10 | 0,12 | +0,014 | 0 | 0,44 D (calado nav. +4,5 cm) |
| H1 hélice a y 1,60 | 1,10 / 1,60 | 9,5 / 6,1 | 14,8 | +0,1 % | 1,10 | 0,28 | 0 | 0 | 0,44 D |
| Reductor angular con descenso 0,30 m (en vez de 0,22) | 1,10 / 1,75 | 8,0 / 7,9 | 14,4 | +0,2 % | 1,10 | 0,28 | 0 | 0 | 0,39 D |
| Reductor en V (brida x 4,0) | 1,40 / 1,60 | 18,9 / 4,2 | 23,3 | −2,0 % | — | — | +0,011 | −0,164 | — (LCG−LCB −1,8 % Lw: descartada) |
| Pocket 10 % D (0,09 m) | 1,10 / 1,75 | 6,5 / 7,9 | 13,2 | +0,5 % | 1,10 | 0,28 | 0 | 0 | **0,17 D** |
| Pocket 20 % D (= T20 de A4) | 1,10 / 1,75 | 5,5 / 7,9 | 12,4 | +0,6 % | 1,10 | 0,28 | 0 | 0 | **0,07 D** |
- Cabe todo en sala de máquinas (semimanga interior ≥ yf + 0,55 con ≥ 0,43 m de holgura hasta yf 1,60; hold1 en `eje_psi.txt`), accesos, escapes (ESC_E3/ESC_SM en |y| < 0,35) y tanques (eje a y ≤ 1,75 < tanques 1,95) no se ven afectados; LCG no cambia (x iguales); KG +0,004 a +0,014 m. Pero ninguna reubicación lateral gana más de 0,4° (0,1 % de η_o) y cada 0,1 m hacia afuera quita 0,05 m de espacio sobre la tapa.
- **Decisión**: **motores se quedan a y 1,10** (no se justifica mover). **ψ ≈ 15° se acepta provisionalmente** con pérdida estimada 3,7 % de η_o ya contenida en el rango 0,58–0,62 [EST]; verificar en C2 con hélice real (Gawn/B-series o CFD) y confirmar con el fabricante que el reductor angular admite el descenso 0,30 m (−0,8°; [EST 0,20–0,30]; pedido a A2). Recomiendo no pasar de ψ ≈ 15° sin esa verificación; **tampoco 14,7° es de fuente**: el criterio "≤ 10°" del arreglo era práctica sin fuente y se refería solo a la elevación.
- Estado: propuesta.

**A3-49 | C2 | "No túnel": coincido; pocket descartado — estado: propuesta (a ratificar por A4)**
- Coincido con A4-32. El pocket no es gratis: cada 0,1 m de profundidad sube el hub 0,10 m y quita 0,10 m de cobertura (pocket 10 % D: cobertura 0,154 m = 0,17 D; 20 %: 0,07 D) a cambio de −2° de ψ (+0,5 % η_o [EST]), +0,8–2 % de R [EST]. Con cobertura 0,35–0,39 D ya baja, la hélice de una lancha que embarca prácticos a 6–8 kn quedaría a ras. La alumna pidió túnel: la respuesta técnica es que **el túnel sirve para calado/ángulo de eje (no restrictivos aquí: 1,25 m < 1,4 m; 9°) y no para inmersión**.
- Si A4 o la alumna insisten en pocket, geometría con Blount (F17): sección circular concéntrica, d/D 3 % = 0,027 m (D túnel 0,927 m), ancho 0,93 m, centro y ±1,75; profundidad 10 % D = 0,09 m sobre el fondo local (techo z 0,89); **techo de entrada ≤ 15° (Fn∇ 1,92 ≤ 2,5)**: con 12° la rampa mide 0,09/tan 12° = 0,42 m, inicio en x = 2,2 m; sección completa desde **X = 0,5–0,6 D = 0,45–0,54 m delante del plano de la hélice (x 1,75–1,84 m)** hasta el espejo; hub z 0,414 (eje 6,5°, ψ 13,2°). Pedir a A4: recalcular cobertura/Keller/η_o, ΔR (≈ +0,8 % [EST] por la mitad de volumen que T20) y ΔLCB (≈ +0,04 m). **No se modela**, solo se reserva el espacio ya pedido (x 0–2,62; y ±1,75).
- Estado: propuesta.

**A3-50 | C0.4.6 | Cambio de arreglo aplicado en `c04_arreglo.py` (R de A4-32) — estado: propuesta (acordada con A4 en lo geométrico, pendiente de su confirmación)**
- `DPROP` 0,85 → **0,90 m**; `CLEAR_HEL` 0,12 → **0,136 m** (15 % D); hub z 0,256 → **0,215 m** (hub (1,30; ±1,75; 0,215)); eje **9,0°** (A4: 8,9°; diferencia por el redondeo de z de brida), directo 11,6°; salida del casco x 3,87 m (tramo expuesto 2,57 m, soporte x 2,4); punta inferior z −0,235; calado total estático 1,215 m (A4, flotación trimada: 1,253 m). Motores, brida (6,0; ±1,10), LCG de masas: sin cambio (cierre v6 de A4 sigue válido). Cobertura estática (T 0,98): 0,315 m = 0,35 D (0,39 D con flotación trimada); queda `False` en `verificaciones_c04.csv` el requisito "≥ 0,5 D deseable": se mantiene como excepción justificada (A4-32: cavitación casi independiente de la inmersión; 0,5 D exigiría calado 1,275 m y ψ +0,9°).
- Todas las demás verificaciones de c04 siguen en `True`; `c04_cierre_trim`, `c04_autonomia`, `c04_evacuacion` regenerados (A3 sigue en modo ABSORBE: **superado por el cierre v6 de A4**, solo se usa para tanques/centros).

**A3-51 | A7 C0-N11 | Altura neta del alojamiento con margen — estado: propuesta**
- Piso central rebajado de **0,38 → 0,36 m**; la verificación se extiende de x 10,9–13,9 a **x 10,0–13,9** (punto más bajo: cubierta 2,451 m en x 10,0). Altura neta mínima = 2,451 − 0,09 − 0,36 = **2,001 m** (≥ 1,98 m: **margen +21 mm**, antes +1 mm). Efectos: +0,02 m de escalón a la escala (pendiente 63° → casi igual), tanques de aguas bajo cuchetas no cambian (y ≥ 0,9), el fondo de casco en |y| ≤ 0,55 está en z ≈ 0,0–0,15: libre. Texto de `valores_finales_C0.md` y de la tabla E4 actualizados.

**A3-52 | A7 C0-V01 | `valores_finales_C0.md` alineado con "cierre v6" de A4 — estado: propuesta**
- `c04_valores_finales.py` ahora **lee** `calculos/agente4/cierre_v6/salida/cierre_v6.txt` (modo SUMA): Δ 36,08 / 35,65 / 32,53 t; rosca 30,42 t; LCG 8,180 / 8,173 / 8,613 m; KG 1,826 / 1,840 / 1,865 m; T(Lw/2) 0,988 m; GMt 2,85–2,99 / 2,83–2,98 / 2,76–2,64 m; R 42,3 kN, P_E 457 kW, P_B 830/954 kW, MCR req. 1 060 kW (se mantienen 2 × 519 kW); 11,49 L/MN = 241 L/h; 4 150 L, 361 MN (301 con reserva 20 %); eje 9,0°, D 0,90; alojamiento 2,001 m. Única cifra no actualizada a v6: autonomía a 15,5 kn (escalada ×4 150/4 083, rotulada [aprox.]).

## Pedidos al Agente 4 (A3-48…52)
1. Confirmar R (D 0,90, hub 0,215, motores y 1,10) y la aceptación provisional de ψ ≈ 15° [EST]; si hay otra métrica de ψ aceptable, indicarla.
2. **Tanques de combustible +1,6 %**: `layout_A4.py` (de A4) fija `LUTIL_COMB = 4083`; subirlo a 4 150 L. Por la altura del tanque (z2 ya 1,953 vs zona 1,95) el ajuste debe ser en largo: **x 2,5–5,05 m** (zona de A3 hasta 5,4 m; cofferdam a BH2 0,45 m, aceptable). Hasta entonces `tanques_c04_A3.csv` sigue en 4 083 L.
3. Recalcular `cierre_v6` con el `arreglo_general.json` regenerado (masas y x/y/z de motores sin cambio: debería reproducir v6; solo cambian eje/hélice y piso de E4).
4. Si se quiere pocket 10 % D (A3-49): recalcular cobertura, ΔR, ΔLCB.
## Pedidos al Agente 2 (A3-48…52)
Descenso del eje de salida de reductores angulares ZF 665 / equivalentes (0,22 vs 0,30 m) y ángulo de eje máximo recomendado por el fabricante (A3-48); fuente del efecto ψ → η_o (Gutsche/Boswell, ya pedido por A4).

## Debate con Agente 4 (túnel / ψ / cierre v6)
- A3 → A4: **coincido con "sin túnel"** (A4-32) y con R. Divergencia resuelta: no prefiero T20 con reductor directo (A3-30 lo anticipaba, pero con D 0,90 y hub 0,215 el directo da 11,6° y la cobertura de T20 es 0,07 D).
- ψ: ningún arreglo lateral lo baja más de 0,4° porque el cárter sube con la astilla (A3-48); la palanca útil es el descenso del reductor angular (−0,8° por +0,08 m, a confirmar con fabricante) o el pocket (con pérdida de cobertura). Pregunta a A4: ¿acepta 15° como [EST] provisional con verificación en C2, o prefiere pocket 10 % D?
- Estado: **A3 aplicó R en el arreglo (A3-50); acuerdo geométrico pendiente de la confirmación de A4 sobre A3-48/49 y sus pedidos 1–4**.

**A3-53 | C0 FINAL | Ratificación de "Valores canónicos C0 v7 (FINAL)" y regeneración de salidas A3 — estado: acordada con Agente 4 (ratifica A4-37…39)**
- Ratifico A4-37 (A3-48/49/50 confirmadas), A4-38 (tanque 4 150 L: x 2,5–5,05 m, z 0–1,949 m, útil 2 × 2 075 L, 1,791 t c/u, centroide x 3,79, z 1,44; cierre v7 = v6) y A4-39 (autonomía vs V) como valores canónicos C0 v7 (C0-01…C0-17); los pedidos 2 y 3 de A3-52 quedan cumplidos.
- Regenerado (sin tocar archivos de A4): `c04_cierre_trim.py` → `tanques_c04_A3.csv` (4 150 L; V geom 2 216,8 L c/u) y condiciones de carga; `c04_arreglo.py` → `arreglo_general.json`, croquis, `verificaciones_c04.csv` (zona TF 2,4–5,4 m no cambia: el tanque de 5,05 m cabe; solo el texto de la verificación 4.8.3 pasa a "x 2,5–5,05"; todas True); `c04_autonomia.py` ahora lee Δ/LCG/KG de plena carga SUMA de `cierre_v7.txt` y el útil de `tanques_c04_A3.csv` (4 150 L): 361 / 301 MN a 21 kn, 11,49 L/MN, **15,5 kn: 398 / 332 MN, 10,42 L/MN** (idéntico a A4-39; se reemplazó la escalada [aprox.]); `c04_valores_finales.py` lee `cierre_v7.txt` → `valores_finales_C0.md` (Δ 36,08/35,65/32,53 t, LCG 8,183/8,175/8,613 m, KG 1,826/1,840/1,865, T 0,988 m, GMt, MCR 1 060 vs 1 038 kW, 4 150 L, 361/301 MN).
- Coincidencia con v7: todos los valores de C0-01…C0-13b coinciden; únicas diferencias de redondeo: LCG−LCB plena carga se muestra −0,19 m = −0,99 % Lw (v7: −0,194 m = −1,00 %) porque el script redondea Lw/dif; sin efecto de diseño.
- Salidas propias de A3 que NO son v7 (modo ABSORBE, rosca sin habilitación sumada de A3): `cierre_trim_c04.*` y `condiciones_carga_c04_A3.csv` (plena carga 35,29 t, LCG 8,190, KG 1,824; dif −1,01 % Lw): solo para tanques/centros, **superadas por v7**; no usar en informe.
- Puntos no cerrados (v7): se aceptan los 5 listados por A4 (en particular z 1,949 vs 1,95 m, ψ ≈ 15° [EST] y sfoc ×1,05 [EST]).

## Para el Agente 5 (lista final de archivos C0 para informe y planos; v7)
- Valores de informe: `calculos/agente3/salida_c04/valores_finales_C0.md` (única tabla A3, alineada a v7) + `equipo/decisiones_agente4.md` (A4-38/39, tabla C0 v7) + `calculos/agente4/cierre_v7/salida/cierre_v7.txt`.
- Planos/arreglo: `salida_c04/arreglo_general.json` (fuente geométrica), `croquis_arreglo_c04.png`, `mamparos_espacios.csv`, `evacuacion_c04.csv`, `resumen_c04.txt`, `tanques_c04_A3.csv` (COMB 2,5–5,05 m, z 1,949), `verificaciones_c04.csv`, `eje_psi.txt`.
- Autonomía: `autonomia_c04.csv/.txt` (v7). Casco: `calculos/agente3/casco_params.json`, `casco.py`.
- No usar: `cierre_trim_c04.*`, `condiciones_carga_c04_A3.csv` (ABSORBE), cualquier valor de v1–v6.

## Debate con Agente 4 (ratificación final C0, A3-53)
- A3 → A4: ratifico C0 v7 (A4-37/38/39) sin objeciones; salidas A3 regeneradas y alineadas (A3-53). Estado: **acordada con Agente 4 (C0 cerrado)**; abiertos solo los 5 puntos [EST] de v7, a tratar en C1/C2.

---
# A3-54…A3-58 – Reevaluación del casco con F20–F27 (Agente 3, 2026-12-05)
Reproducir (en `calculos/agente3/`, no tocan `casco_params.json`): `python3 -I c03_fung_npl.py` (-> `salida_c03/fung_npl_c03.txt`), `c03_var_deadrise.py` (`var_deadrise.txt`), `c03_mercier_savitsky.py` (`mercier_savitsky_c03.txt`), `c03_comparacion_lanchas.py` (`comparacion_lanchas.txt`). **Resultado global: no se cambia la forma** (casco P1 y C0 v7 intactos; `salida_c03/` y `salida_c04/` no se regeneran).

## A3-54 | C0.3 | Fung (F23) vs casco: CP, LCB, A_T/A_X, y definición única de LCB — estado: propuesta
**Definición unificada (para el informe)**: LCB y LCG se miden **desde el espejo (Ppp, x = 0), positivo a proa, como fracción de Lw (19,50 m)**; para comparar con Fung/NPL se da también "% Lw a popa de Lw/2" = 50 − 100·x/Lw. Origen del 43,6 % de NPL: F20 dice 6,4 % L a popa de la maestra = **43,6 % desde el espejo** (50 − 6,4; coherente, no hay ambigüedad); Fung (Eq. 4.6-1) mide **a popa de la maestra** (Lw/2).
| Variable (Fn_L 0,781; Fn∇ 1,92) | Casco (T 0,98) | Fung | NPL | Lectura |
|---|---|---|---|---|
| LCB | 8,385 m = **43,0 % desde espejo = 7,0 % a popa de Lw/2** | 4,1 % a popa (45,9 % desde espejo); aceptable 3–5 % | 6,4 % a popa (43,6 %); óptimo ≈ 6 %, sin ventaja más a proa | casco 0,6 % Lw más a popa que NPL, 2,9 % más que Fung |
| LCG (A4 v7) | 8,183 m = 42,0 % = 8,0 % a popa | – | – | LCG−LCB = −1,0 % Lw |
| CP | 0,710 (máx. área 2,462 m² a x = 9,25 m = 0,474 Lw) | 0,646 (rango tabla 0,61–0,70; > 0,69 "poco probable equilibrado") | 0,693 | **0,02 sobre el rango**; CM 0,474 (Fung implicaría 0,52) |
| A_T/A_X (espejo inclinado a x = 0,05 m) | 1,43 m² / 2,46 = **0,58** (inmersión 0,64 m; Fn_T 4,3: espejo seco) | 0,29 (20–40 % a V/√L > 3; nuestro V/√L = 2,6) | 0,40 | F21: semidesplazamiento 50–80 % |
- **No se ajusta LCB**: llevar LCB a Fung (0,459) o a 0,441 **no es alcanzable** con el modelo (LCB máx. 0,438–0,440 con rocker 0,36 y Δ fijo) y empeora el trimado: LCG−LCB pasaría de −1,0 a −1,8/−2,05 % Lw (≈ 7 cm de asiento por popa por cada 1 %, A3-30). El LCG lo fija el arreglo (A4); NPL (ensayos con trimado, hélices gemelas) respalda 6–6,4 %, y Savitsky (A3-30) premia LCG a proa. Fung es regresión sobre cascos redondos de 30–59 m (L/B ≥ 5): no se lo toma como objetivo, solo como referencia (conclusión coincidente con NPL: 4 % es peor que 6 %).
- **No se ajusta A_T/A_X**: Mercier-Savitsky (A3-56) da R_T/Δ 0,093 con W 0,58 y 0,100 con W 0,29 (el espejo seco a Fn∇ 1,9 no es palanca); bajar a 0,29 exigiría rocker ≈ 0,7 m (el actual 0,34 ya está en el tope 0,36 del ajuste) y subiría la hélice. Queda como parámetro a revisar con CFD/interceptores en C2.
- **CP 0,71 se mantiene** (excepción acotada de 0,02 sobre el rango de Fung/F23 y 0,017 sobre NPL; Fung: "no necesariamente da menor resistencia") — ver A3-55 para la opción de bajarlo.

## A3-55 | C0.3 | Opción P5 (astilla de media nave 20° → 18°): evaluada, **no aplicada** — estado: propuesta
Sensibilidad (refit de x_ks, m_k, rocker a Δ 34,88 t y LCB 0,430; T 0,98): β_mid 20° → CP 0,709, CM 0,474, CWP 0,744, KMt 4,668; **18° → CP 0,653, CM 0,504, CWP 0,720, KMt 4,614 (−0,054 m)**, rocker 0,36, Δ y LCB iguales; 16° no cierra (LCB 0,405, Δ 35,12). P5 llevaría CP a 0,65 (≈ Fung) pero: (i) cambia el fondo bajo sala de máquinas/tanques/eje (A3-48: el cárter sube con la astilla; hundir el fondo cambia tapas, salida del eje, cobertura de hélice) con C0 v7 cerrado; (ii) el beneficio en R no está respaldado por fuente (Fung/NPL no dan sensibilidad a β; Savitsky: menor β → menos R pero más slamming, el pliego C3/NTUA RAO manda); (iii) la Ordenanza 4.3.1.3 se mantiene (Lw/b ≈ 3,7). **Decisión: mantener 20°; P5 queda documentada para C2 si la alumna/A4 piden bajar CP**.

## A3-56 | C0.3 | Validez de Mercier-Savitsky (F22/F26) y NPL (F20); Art. 4808 (F21) — estado: propuesta
- **Mercier-Savitsky** (Eq. 18, Tabla 4 CSV; `c03_mercier_savitsky.py`): Fn∇ 1,92 dentro de 1,0–2,0 (ok); X = ∇^(1/3)/L = 0,166, Z = ∇/B³ = 0,231, i_E 15,5° (secante)–19,3° (proa), W 0,58. **R_T/Δ = 0,093–0,100 (R ≈ 33–35 kN)** vs Savitsky acotado de A4 (C0-10) 0,1196 (42,3 kN): Savitsky queda **+20–27 %** sobre M-S ⇒ consistente con su incertidumbre ±20–30 % y **conservador, no se cambia la potencia**. Salvedades: rangos de X, Z, i_E, W de la regresión no están en F22 (NO verificado); base Δ 444,97 kN sin corrección por tamaño/CA ni apéndices; resultado **indicativo, solo contraste**.
- **NPL** (F20): rango L/B 3,33–7,5 (nuestro 3,25 apenas fuera), B/T 1,72–10,21 (ok), Fn hasta 1,19 (ok), **CB 0,397 fijo vs 0,337 nuestro (−15 %)**, CP 0,693 vs 0,710, A_T/A_X 0,40 vs 0,58. Extrapolación en CB: el residuo R_R/Δ crece con CB; usar NPL solo cualitativamente (LCB 6 % a popa, cuñas óptimas con trimado 1–1,5°, spray rails solo en la mitad de proa; ηH·ηR 0,82–0,88, t 0,05–0,15, ejes 5–12,5° para A4) — las curvas R_R/Δ no están digitalizadas.
- **Art. 4808** (F21, cualitativo; sin ecuaciones de deadrise): casco duro preferible desde Fn_L 0,75 ⇒ **nuestro pantoque simple (duro) a Fn_L 0,78 queda respaldado** (en el umbral; Fung/NPL idem); no hay valores de astilla ni de astilla de proa en F21, por lo que **P1 (52°/62°) se mantiene por NTUA (A3-N04), no por F21**. F21 aporta: L/B y esbeltez pesan más en seakeeping que la forma de sección; casco duro mejor en estabilidad dinámica y rumbo; spray rails (cubierta seca; evaluar con A4, ya en A3-N04); interceptor −7 % de R (a Fn_L 0,60; cuñas óptimas a una sola velocidad: no se adoptan); skeg necesario (ya presente). **L/B**: Lw/B 3,25 (Lw/b flotación = 3,69 con b = 5,3 m; fe de erratas A3-81: antes decía "b flotación 3,69"; dentro de 3–5 de 4.3.1.3) es bajo para los cascos de F20–F23 (≥ 3,33); F21: +8 % de manga ⇒ +1,5 % de R, así que bajar B 6,0 → 5,6 m daría ≈ −1,3 % de R [EST] pero rompe arreglo (cabina, y motores/tanques) y la estabilidad: **no se reabre** (L/B de las lanchas modelo es 3,0–3,8, ver A3-57).

## A3-57 | C0.3 / C0.4 | Comparación con lanchas de prácticos y Damen Stan Pilot 1905 (F27, F01) — estado: propuesta
`c03_comparacion_lanchas.py` (29 lanchas de F01). **LOA/B**: mediana 3,38 (2,56–4,02); nuestro 3,50 (Lw/B 3,25): dentro, Damen 1905 4,02 el más esbelto del lote. **B/T** (T de F01 incluye apéndices en varias): mediana 3,73 (2,21–6,00; 1605 FRP 6,0 y 17 m Swede Ship 5,4 son los de B/T alto); nuestro B/T con T casco 0,98 = **6,1** pero con calado navegacional 1,215–1,253 m (A3-50/A4-33) **4,8–4,9**: dentro del rango de lanchas de calado reducido, y 6,1 solo fuera del rango de Fung (2,57–4,91). **D/LOA**: lanchas con puntal conocido 0,11–0,14 (Damen 1905 0,109; 1605 0,127; 2205 0,115); nuestro 2,45/21 = **0,117**. **Damen 1905 como arreglo de referencia**: el folleto F27 **no trae GA, alturas libres, escaleras ni tanques por posición** (solo cubierta principal con asiento de timonel, prácticos y sanitario; pantry, banqueta y sanitarios bajo cubierta) ⇒ coincide con nuestro arreglo (puente/asientos arriba, servicios abajo) pero **no sirve para validar alturas ni escaleras**. Tanques: 3,6 m³ fuel, 0,3 m³ agua dulce, 0,3 m³ negras para 8+2 personas a 19,3 m, 210 MN a 30 kn con 1 324 kW; nuestro 4,15 m³ fuel (300 MN a 21 kn, 1 038 kW), 200/120/100 L: del mismo orden (fuel +15 % con 21 % más de LOA); agua dulce 200 L < 300 L de Damen: **observación** (11 personas, cocina y ducha ausente; revisar con A4). Propulsión waterjet (no FPP): no aplica a eje/túnel. Un Damen 1905 escalado a 21 m daría B 5,2 m, T 1,2 m: nuestra manga 6,0 m es mayor (más capacidad de estabilidad y espacio), con L/B menor; compensa el calado menor. Alturas libres: sin datos de otras lanchas en el repositorio (solo GA como imagen en `contexto/material_ana/`, no leídas).

## A3-58 | A4-40… | Coordinación con Agente 4 — estado: pendiente
- `decisiones_agente4.md` (leído hasta A4-39 y "Para el Agente 3" de v7) **no contiene aún A4-40…** ni recomendación nueva de huelgos Gerr/ángulo de eje. Por lo pedido, **no se cambian motores, ejes ni `c04_arreglo.py`**; vigentes A3-48…50 y A4-37 (ψ ≈ 15° [EST]; D 0,90; hub 0,215). F19 (Gerr: punta–casco 0,15–0,20 D; hoy 0,136 m = 0,15 D, borde inferior) la recibe A4 para su recomendación; si A4 pide subir el huelgo a 0,18 D (0,162 m), A3 aplicaría hub +0,03 m (cobertura −0,03 m, ψ +0,1…0,4°), a regenerar `c04_arreglo.py`, `salida_c03`/`salida_c04`.

## Para el Agente 4
1. **Sin cambios en pesos, LCB, KMt ni potencia** (casco P1 vigente: Δ 34,88 t a T 0,98, LCB 0,430, KMt 4,668, CP 0,710).
2. Si se adopta P5 (A3-55): KMt −0,054 m, CWP −0,024, Δ y LCB iguales, ΔR de Savitsky a evaluar con β_CG ≈ 18° (no calculado; [EST] ≤ −1 %); a decidir solo en C2.
3. M-S da R 33–35 kN vs 42,3 kN (A4-38): el MCR requerido de 1 060 kW es conservador (Savitsky +20–27 % sobre M-S, indicativo).
4. Revisar agua dulce 200 L vs 300 L de Damen 1905 (A3-57) y responder al huelgo Gerr/ψ (A3-58).

## Debate con Agente 4 (A3-54…58)
A3 → A4: propongo mantener CP 0,71, LCB 0,430 (7,0 % a popa de Lw/2) y A_T/A_X 0,58; Fung se usa solo de contraste (A3-54). Pregunta: ¿ves ventaja en pedir P5 (β_mid 18°) por reducción de R en Savitsky? Estado: **propuesta, pendiente de A4**.

---
# A3-59…A3-62 – Recomendación P7 de A4-40…43 y verificación de mantenimiento/limpieza (Agente 3, 2026-12-05)
Reproducir: `cd calculos/agente3 && python3 c04_arreglo.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c04_valores_finales.py` (sin `-I`: importa `casco.py`; `c04_extraccion.py` nuevo). Salidas regeneradas: `salida_c04/*` (`salida_c03` no cambia: el casco no se toca). `c04_eje_psi.py` NO se regeneró (usa las hipótesis históricas A3-25: x 6,0, descenso 0,22, huelgo 0,136).

## A3-59 | C2 / C0.4 | Eje: hub z 0,152 m, motores 0,5 m a proa, descenso 0,30 m (variante "P6,5" de P7) — estado: propuesta (aplicada en el arreglo; pendiente de A4)
| Variable | v7 | P7 de A4-42 | **Adoptado (A3-59)** |
|---|---|---|---|
| Brida x / BH3-motor | 6,0 / 1,50 m | 7,0 / **0,50 m** | **6,5 / 1,00 m** |
| Descenso reductor angular [EST, sin fuente] | 0,22 | 0,30 | 0,30 |
| Hub z (D 0,90; y 1,75; x 1,30) | 0,215 | 0,152 | **0,152** |
| ε hub-brida (3D) / proyectado x-z | 8,9° / 9,0° | 7,0° | **7,79° / 7,85°** (A3 modela cárter a 0,05 m del forro: z cárter 0,619) |
| ψ (τ 4,10°, planta 7,13°) | 15,2° | 12,9° | **13,8°** |
| Huelgo punta–casco 3D (Gerr F19) | 0,123 m = 0,137 D ✗ | 0,18 m | **0,181 m = 0,201 D** (vertical 0,199 m) |
| Cobertura estática / trimada | 0,35 D / 0,39 D | 0,46 D (trimada) | **0,42 D / ≈ 0,46 D**; calado navegacional 1,316 m < 1,4 m BWB |
- **Por qué no x 7,0 (P7 literal)**: a x 7,0 el motor (x 7,0–9,5) deja **0,50 m a BH3**, menos que los 0,6–0,8 m de servicio del frente (correas, alternador, bomba de agua, polea): **no cumple** el pedido de mantenimiento (A3-60). Mover BH3 (A4 propone) arrastra alojamiento, cuchetas y escaleras. Con 0,5 m de avance el frente queda a 1,00 m (cumple) y ε baja 1,1° (la alumna pidió bajarlo: queda 7,2° bajo 15°). Si A4/alumna prefieren 7,0° se puede subir a x 7,0 y BH3 a 10,5 (costo: cuchetas, ESC_ALOJ, tanques E4 y LCG; no evaluado).
- **Qué cabe (medido, `c04_arreglo.py`)**: carter ≥ forro + 0,05 m (cumple); semimanga libre exterior 0,87 m a z cigüeñal; tapa–viga 0,29 m (v7: 0,28); motores x 6,5–9,0 con 1,00 m a BH2 y a BH3; ESC_E3 (x 5,55–6,25, |y| < 0,35) libre; ESC_SM (pie x 8,15, |y| ≤ 0,30) no pisa motores (y ≥ 0,55) pero queda a **0,25 m** de cada uno en x 8,15–9,0 (ver A3-60); cabina/toilette/cocina (x 7,5–8,5) quedan sobre el cuarto de popa de los motores: sin interferencia vertical (tapa z 2,07 < cubierta 2,46); BH2/BH3 sin cambio; eje sale por el fondo en x 4,50 (v7 3,87), tramo expuesto 3,2 m, apoyo en x 2,4. Soporte/skeg: punta inferior z −0,298 (revisar voladizo, ver Para A4).
- **Riesgo**: descenso 0,30 m y ángulo máximo del reductor **no están en `fuentes/`** (pedido a A2 vigente). Si el fabricante da solo 0,22 m: ε ≈ 8,7° (huelgo 0,20 D se mantiene, hub no depende del descenso) y ψ ≈ 14,6° (v7: 15,2°). ε < 15° (límite de Gerr atribuido por la alumna, **sin verificar en texto**).
- Fuentes/cálculo: A4-40…43; F19 (Gerr, vía A4); `c04_arreglo.py` (sección "Huelgo punta–casco 3D" con la definición de A4-40/41) → `salida_c04/arreglo_general.json`, `verificaciones_c04.csv`.

## A3-60 | C0.4 / C5 | Verificación dedicada de mantenimiento y limpieza (sala de máquinas y tanques) — estado: propuesta (19 cumple · 4 no cumple · 7 falta dato)
Sí debe quedar espacio. Filas `MANT …` en `verificaciones_c04.csv` (valores medidos de las cajas del modelo; `arreglo_general.json → mantenimiento`). Referencias del pedido: manual del fabricante 0,6–0,8 m en el lado de servicio [EST], ABS/ISO 10088 (bocas ≥ 0,38×0,50 / 0,45 m; pasaje 0,6 m; hueco 0,5 m sobre tanque): **ninguno está en `fuentes/`** (pedido a A2).
| Huelgo libre | Medido | Estado |
|---|---|---|
| motor–motor | 1,10 m | cumple |
| motor–BH2 (acople, prensaestopas) / motor–BH3 (correas, alternador, bomba) | 1,00 / 1,00 m | cumple (≥ 0,8 frente) |
| motor–escala ESC_SM (flanco interior, x 8,15–9,0 = 34 % del motor) | **0,25 m** | **no cumple** |
| motor–casco | 0,87 m a z 1,02 pero piso exterior 0,14 m (no transitable) | falta dato (lado de filtros del fabricante) |
| tapa–viga de cubierta | 0,29 m | falta dato (0,5 m del manual) |
| tanque–tanque combustible / E4 TAD–TAN | 3,90 / 1,10 m | cumple |
| TAN–TAG (misma banda, pared común, bocas propias) | 0,00 m | cumple (cada uno con boca) |
| tanque combustible–mamparos BH1/BH2 | 0,50 / 0,45 m | falta dato (ancho mínimo de cofferdam) |
| tanque–casco | 0 (integral Al 5083, A4-13) | cumple |
| corredores tanque–BAT/TAB/TAC/CO2 (E2) | 0,60–0,80 m | cumple |
| servos–BH1 / entre servos / al casco (E1) | 0,70 / 3,00 / 0,25 m | cumple |
| hueco sobre tanque de combustible (tapa 1,949 − viga) | **0,43 m** (< 0,50) | **no cumple** |
| hueco sobre TAD/TAN/TAG (tapa 0,95 − base de cucheta 1,00) | **0,05 m** | **no cumple** (se sirve por la cara del pasillo) |
| extracción motor+reductor monobloc (2,5 m) por ESC_MOT (BFS, `c04_extraccion.py`) | no hay trayectoria (alto libre 1,75 m impide girar) | **no cumple** |
| extracción por partes (reductor + motor 1,70 m [EST]) | ventana 1,85 × 1,30 m: margen 0,08/0,10 m | falta dato (longitud/masa reales) |
- Bocas de hombre de TF (0,40 × 0,55 m en la cara de pasillo y = ±1,95, z 1,15–1,70 = 0,25–0,80 m sobre el piso) con corredor ≥ 0,60 m delante: cumple. Prensaestopas de BH2 (z eje 0,73 m = 0,03 m sobre el piso de E3; 0,17 m bajo el piso de E2) y pasacasco x 4,50: accesibles desde el corredor (0,80 m) con registros de piso 0,60 × 0,60 m [EST]: cumple como reserva geométrica. Sentinas: profundidad 0,57–0,67 m bajo el piso de E3, pozo TSL con registro: cumple. Chumaceras (vano de ejes 5,3 m) y tuberías/válvulas/Racor fuera del pasillo: **falta dato** (sin plano de tuberías/C2).
- **Pendientes que no puedo corregir sin A4/C5**: (i) hueco 0,43 m sobre TF: exige bajar el tope a 1,85 m y ensanchar 0,08 m hacia crujía (corredor a BAT 0,72 m) — tanque de A4 (A4-38, margen de 1 mm); (ii) ESC_SM 0,25 m: pedir al fabricante lado de filtros/varilla hacia el tramo de popa (x 6,5–8,15, pasillo 1,10 m) o escala 60°/9 peldaños (huella más corta, requiere rehacer cabeza/aberturas); (iii) extracción por partes: confirmar piezas y aparejo fijo.

## A3-61 | C0.4 | Correcciones aplicadas al arreglo por la verificación — estado: propuesta
1. **Grupo electrógeno GEN eliminado** de E2 (C0-15/A4-29 = "sin grupo electrógeno"; estaba a 0,50 m del tanque y a 0,15 m de TAC). 2. **CO2** de x 4,6–5,3 (0,05 m de BAT y de ESC_AUX: sin cara libre) a **x 2,6–3,4, y −1,35…−0,65** (0,60 m a BH1 y al tanque; cara libre 1,20 m). 3. **TSL** (pozo de sentinas) de x 8,8–9,4 (bajo ESC_SM) a **x 7,2–7,8** (pasillo libre 1,10 m, 0,35 m del pie de la escala). 4. **TAD/TAN/TAG** de y 0,9 a **y 0,55** (cara pegada al pasillo; bocas 0,40×0,55 m; antes el pasillo quedaba a 0,35 m del tanque); volúmenes brutos suben (TAD 0,60 m³ ≥ 200 L). 5. **ESC_MOT**: 1,80 × 1,10 m (= ancho del motor, sin margen) → **1,85 × 1,30 m** (x 5,6–7,45; y 0,45–1,75) y extracción por partes. 6. Línea de ejes +0,5 m: +0,03 t [EST] (A4-42, 0,06 t/m), x 3,0 → 3,25, descontados del margen de A4.

## A3-62 | C0.4 | Para el Agente 4: masas, centros, LCG y trimado con el arreglo A3-59/61 — estado: propuesta
Medido con la tabla de pesos vieja de A3 (Δ 35,29 t plena carga; **A4 debe rehacer cierre v7/Savitsky con 36,08 t**): `c04_cierre_trim.py`, plena carga:
| | v7 (antes) | A3-59 |
|---|---|---|
| LCG / KG | 8,190 m / 1,824 m | **8,233 m / 1,822 m** |
| LCG − LCB | −0,197 m (−1,01 % Lw) | **−0,152 m (−0,78 % Lw)** |
| Asiento (T 0,98) | 7,7 cm por popa | **5,9 cm por popa** (A4 estimó 4,6 cm con +1,0 m) |
| GMt sólido | 2,98 m | 2,96 m |
Centros nuevos (`centros_propuestos_t`): motores+reductores 2,958 t en **x 7,75, z 1,219** (antes 7,25 / 1,228); líneas de ejes **0,904 t, x 3,25** (antes 0,874 / 3,0); margen 3,445 t (−0,03 t); sin cambio de masas netas. Asiento 4,6 cm de A4 con 1,0 m: lineal da 5,3 cm con 0,5 m; el valor A3 incluye la mezcla de pesos. Salida a 21 kn: R, potencia, consumo: sin cambio esperado (ε baja ψ ~1,4°: ≈ +0,4 % de η_o [EST], no incluido).
**Pedidos a A4**: (1) rehacer cierre v7/Savitsky con LCG +0,043 m; (2) decidir sobre el tanque (hueco 0,43 m: tope 1,85 m + y_int 1,87 m) y la forma/tipo de los tanques de E4; (3) confirmar eliminación de GEN en la tabla de pesos; (4) timón: cuerda y compensación (huelgo punta–timón); (5) soporte/skeg: punta z −0,298, plano de hélice a 1,1 m del soporte.

## Debate con Agente 4 (A3-59…62)
A3 → A4: aplico P7 **parcialmente** (hub 0,152 y descenso 0,30 sí; motores +0,5 m en lugar de +1,0 m) porque x 7,0 deja 0,50 m a BH3 (frente de motor sin acceso para correas/alternadores) y ε/ψ resultan 7,8°/13,8° en vez de 7,0°/12,9°. Si A4 prefiere P7 literal, la alternativa es mover BH3 a 10,5 m y comprimir el alojamiento (cuchetas x 10,7–12,7); lo evalúo si lo pedís. Estado: **propuesta A3, pendiente de A4**.

## Pedidos al Agente 2 (A3-59…62)
(1) Descenso del eje y ángulo máximo del reductor angular (ZF 665/similares) y longitud del motor sin reductor (DI13/D16MH); espacio de servicio recomendado por el fabricante (lados y frente). (2) ABS/ISO 10088/ISO 15083: bocas de hombre, hueco sobre tanques, ancho mínimo de cofferdam. (3) Límite de 15° de Gerr (texto). (4) Distancia mínima entre prensaestopas/chumaceras y vano máximo de líneas de ejes.

---
# A3-63…64 – Parabrisas/consola/techo y spray rails (Agente 3, 2026-12-05)
Reproducir: `cd calculos/agente3 && python3 c04_parabrisas_spray.py && python3 c04_arreglo.py && python3 c03_genera.py` (sin `-I`). Casco, Δ y LCB sin cambio (`resumen_c03.txt` idéntico). Cambios en `c04_arreglo.py`: `PB_INCL`, `PB_VISERA`, parabrisas/techo en el JSON, visibilidad con el borde de proa de la consola (más estricto), 2 filas nuevas en `verificaciones_c04.csv`.

## A3-63 | C0.4 / C3 | Parabrisas inclinado 15° de la vertical, TOPE HACIA PROA (top out), vidrio laminado, visera 0,31 m — estado: propuesta
**Revisión del cuadro de Ana**: es insumo, con errores de sentido. (1) Reflejos: el cuadro dice que el inclinado a proa "refleja menos" y el de popa "más sol"; el pedido sugería lo opuesto para la noche. Calculado (`c04_parabrisas_spray.py`, reflexión especular ojos→vidrio): con el tope hacia **popa** (−25° a −45°) el vidrio mira hacia abajo y refleja la **consola/instrumentos** (glare nocturno, como el tablero de un auto); con el tope hacia **proa** (+10…+25°) refleja el **cielorraso** (oscuro, mate, sin luminarias frente al patrón). Coincide con IMO A.708(17) 4.2 (web, leído): ventanas frontales "inclinadas de la vertical, tope hacia afuera, 10°–25°" para evitar reflejos; vidrio polarizado/tintado prohibido. (2) "Visibilidad abajo/proa: mejor popa" es verdadero solo para el vidrio, pero el límite real es el borde de la consola, no el vidrio. (3) "Desagote": no discrimina a 21 kn (el agua barre el vidrio por el viento relativo); lluvia: limpiaparabrisas. (4) "Más expuesto al sol / visera" es cierto: el tope a proa da 0,31 m de visera propia; el de popa no.
| Variable | Vigente (A3-41) | **Adoptado** |
|---|---|---|
| Inclinación | 45° de la vertical, tope a popa | **15°, tope a proa** (A.708(17): 10–25°) |
| Borde inferior | (13,0; 3,80) = consola 0,85 m sobre piso | **igual** (13,0; z 3,80) |
| Borde superior | (11,9; 4,90) | **(13,31; 4,95)**: 1,15 m sobre la base, al nivel del cielorraso; visera 0,31 m (< 13,5: no invade el área de embarco de proa); techo de señales se prolonga a x 13,26 |
| Vidrio | – | laminado inastillable 8+8 mm PVB (templado), sin tinte polarizado, antirreflejo, 3 paños con montantes ≤ 0,10 m [EST] |
- **Visibilidad** (ojos x 11,10 z 4,50 = piso + estrado 0,30 + 1,25; borde de proa de consola x 12,9): altura mínima visible sobre cubierta **0,99 m (x 13,5), 0,77 (x 14), 0,33 (x 15)**: cabeza y torso de las personas en el área de embarco de proa y del proel (≥ 1,2 m) visibles; pies ocultos (ya admitido en A3-41). Hacia popa 1,25 m en x 7 (cabeza/torso). Lateral (ventana del patrón, alfeizar 0,85): 0,92/0,66/0,41 m sobre la cubierta a y 1,8/2,0/2,2: torso visible en la banda lateral. Elevación del borde superior: 11,5° (≥ 10°, balizas). Con alfeizar 0,75 se gana 0,16 m en x 14: opción si el patrón lo pide. Ord. 4-17 4.6.1: **cumple para cabeza/torso; los pies de personas en x > 14,5 no se ven: complemento con cámara de proa y de popa y ventana lateral baja** (no hay fuente que defina "claramente" en m).
- **Olas verdes (Hs 4 m)**: p0 = 25 kPa sobre el frente de cabina [EST, sin fuente: DNV/ISO 12215-5 y ISO 12216 NV]; p_normal = p0·cos α: 24,1 kPa a 15° (45°: 17,7 kPa, −27 %). Vidrio templado simplemente apoyado 1,1×0,9 m, σadm 30 MPa (Roark β 0,376): **15,7 mm equivalente** → laminado 8+8 [EST], vs 13,4 mm con 45°. Costo estructural: frente de cabina (C3) a 25 kPa, montantes cada ~1,0 m y refuerzo en el borde de la visera (voladizo 0,31 m con 25 kPa: sujetar al bao de techo). El vidrio vertical/top-out recibe más carga que el rake aft, pero el casco a 21 kn en Hs 4 m baja velocidad (A4); el valor es de pre-dimensionamiento.
- **Desempañamiento/limpieza**: desempañador con aire caliente del HVAC + ventilador 24 V; 3 limpiaparabrisas de brazo con rociador (patrón, centro, navegación) y parking a babor [EST]; con top out la lluvia escurre y el vidrio queda sombreado (menos carga térmica).
- **Fuentes/NV**: IMO A.708(17) 4.2 y 3.5 (web); **ISO 11591 y HSC Code cap. 13/15: NV** (no accesibles; el valor 10–25° es de A.708(17)/SOLAS V-22, no verificado en HSC Code). Lanchas de referencia (BWB, Damen): no verifiqué inclinación en `fuentes/` (NV).
- **Riesgo**: top out aumenta la exposición a spray frontal; mitigado por el análisis de A3-64 (cortina < freeboard).

## A3-64 | C0.3 / C2 | Spray rails (chine flats) en el pantoque x 10–19 m, 0,08 m; sin knuckle ni rociadores — estado: propuesta (aplicada como apéndice en `casco_3d.dxf`, capa SPRAY_RAIL)
- **Régimen**: Savitsky 1964 (equilibrio ΔLCG) a 21 kn, Cv 1,48 (B 5,45), β(LCG) 19,2°: trim **3,2°**, λ = 3,3 → eslora mojada 17,9 m ≈ casco entero: **no hay planeo puro** (consistente con Fn_V 1,92, A4 usa Mercier-Savitsky); la raíz de spray queda en proa (x ≈ 17–18, β 41–52°). A4-trim (τ 4,1°, eje) vs 3,2°: la diferencia es de método (Savitsky sin fricción/empuje).
- **Cortina (balística, V²/2g = 5,95 m)**: altura sobre flotación H = (k V sen θ)²/2g = **0,7 m (k 0,8, θ 25°) a 1,3 m (θ 35°)**, hasta 2,0 m (k 1, 35°) [EST, k y θ sin fuente]; la cubierta de proa está a 1,7–2,1 m sobre la flotación (z 2,65–3,05 − 0,98): en mar calmo la lámina **no pasa el trancanil**; en Hs 4 m (olas de proa) sí habrá agua verde/spray de popa a proa sobre la cubierta de proa y hasta la base del parabrisas (z 3,8), con la altura del frente de cabina (x 13) 0,8–1,2 m sobre la cubierta. El parabrisas se dimensiona a 25 kPa (A3-63).
- **Recomendación**: SÍ spray rails (barato, 0,03 m³ ≈ 0,09 % de V, ~0,1 t de aluminio [EST]) para bajar el spray lateral y el mojado de la cubierta lateral/embarco: 1 por banda, **horizontales, al nivel del pantoque, x 10,0–19,0 m desde Ppp, ancho 0,08 m (1,5 % B), espesor 0,02 m, borde exterior con goteo**; empezar en x 10 (≈ 0,5 Lw, donde λ_raíz cruza el pantoque) y terminar en x 19 antes de la roda (P1 52°/62°: el pantoque ahí es casi vertical y el rail pierde efecto). No agrego chine flat adicional ni **spray knuckle** (la roda de 52–62° y el flare existente ya cumple; sin fuente que cuantifique) ni rociadores (las cubiertas deben quedar sin aberturas, R-12).
- **Resistencia (para A4)**: +1…3 % de R (R 33 kN → **+0,3…1,0 kN, +4…11 kW a 21 kn**; estimado ≈ +2 % = **0,66 kN, 7 kW**, 0,9 % de 826 kW MCR) [EST: Savitsky-Brown 1976 y Blount NV, sin fuente en `fuentes/`]; el beneficio de trim es despreciable aquí (λ 3,3). Si A4 considera el margen del 10 % suficiente, no cambia nada; si no, el rail es opcional.
- Casco, Δ (34,88 t) y LCB: **sin cambio** (apéndice).

## Para el Agente 4
(1) Resistencia adicional de los rails: **+0,66 kN (+2 %, rango 0,3–1,0 kN, 7 kW a 21 kn) [EST]**; incorporarla o rechazar los rails. (2) Peso rails ~0,1 t en x ≈ 14, z ≈ 1,0 [EST] y parabrisas/visera: +0,04 t en x 13, z 4,3 [EST]. (3) C3: frente de cabina y montantes a **25 kPa** [EST] con visera de 0,31 m.
## Para el Agente 5
Planos: parabrisas a 15° de la vertical con tope a proa (13,0; 3,80)→(13,31; 4,95), techo de señales hasta x 13,26; spray rails en perfil/planta (x 10–19, 0,08 m); dejar anotado "ISO 11591/HSC Code: NV".
## Debate con Agente 4
A3 → A4: la sugerencia "aft = práctica común, fore = reflejos nocturnos" resulta invertida por reflexión calculada y por A.708(17); propongo top out 15°. Si A4 o la alumna prefieren rake a popa (práctica de lanchas de trabajo), se necesitaría consola mate oscura y visera >= 0,4 m; estado: propuesta A3, pendiente de A4.
## Pedidos al Agente 2
(1) ISO 11591 (campo de visión), HSC Code 13/15 (inclinación ventanas, glare), ISO 12216/12215-5 (presión de frente de cabina y espesores de vidrio). (2) Savitsky-Brown 1976 / Blount: dimensión de spray rails y resistencia. (3) Inclinación de parabrisas de BWB y Damen Stan Pilot.

---
# A3-65…A3-76 – Debate con Agente 4, RONDA 1 (revisión de A4-20…46 y "Valores canónicos C0 v8") (Agente 3, 2026-12-05)
Protocolo: CLAUDE.md "Protocolo de debate A3–A4". Recálculo propio: `cd calculos/agente3 && python3 c04_revision_a4.py` (salida `salida_c04/revision_a4_ronda1.txt`). **Independiente** = pesos, tanque (malla propia), Savitsky 1964 y huelgo 3D escritos aquí, sin importar `potencia.py`/`cierre_v8.py`/`tanques.py` de A4. **No independiente (inevitable)**: `casco.py` (mío) y los datos de `arreglo_general.json`. Estados: "acordada con A4" requiere su ratificación de mis condiciones; hasta entonces **propuesta**. No apliqué cambios; lo no trivial queda para la ronda 2.

## A3-65 | Datos de entrada: coordenadas y masas de A4 vs mi arreglo vigente — estado: propuesta (A3 debe regenerar; ver abajo)
- **Coinciden**: grupos de rosca sin margen 25,803 t, ítems nuevos 0,581 t, ELEC 0,100 t, margen 15 % **3,973 t** (suma) y rosca **30,457 t** = A4-45 (diferencia 0,000 t). Hub (1,30; ±1,75; 0,152), brida (6,5; ±1,10; 0,869), ε 7,79°, planta 7,13°, ψ 13,83°, motores x 6,5–9,0, BH2 5,5, BH3 10,0: idénticos a mi JSON.
- **NO coinciden / desactualizado (error mío, no de A4)**: (1) `arreglo_general.json → tanques TF_E/TF_B` sigue con x 2,4–5,4, y_int **1,95**, z1 **1,95** (A4-44: x 2,5–5,05, y_int 1,87, z2 1,857): mi JSON, mis verificaciones MANT (hueco 0,43 m "no cumple") y `tanques_c04_A3.csv` están anteriores a A4-44. (2) `centros_propuestos_t` conserva el margen "absorbe" 3,445 t y combustible 3,471 t (4 083 L); `valores_finales_C0.md` y `c04_cierre_trim.py`/`c04_valores_finales.py` leen v6/ABSORBE, no v8/SUMA. (3) **`entregables/C0/modelo/arreglo/arreglo_general.json` es una copia anterior** (difiere en cubierta, cabina, sala_maquinas, tanques, equipos, escaleras, mantenimiento, verificaciones, centros): el A5 no debe usarla hasta que se re-exporte. **Propuesta de tarea A3 (ronda 2, tras tu OK)**: regenerar JSON/CSV con TF de A4-44 y centros v8, y alinear `valores_finales_C0.md` con la tabla v8.
- Pregunta de A4 (A4-45): "A3 debe confirmar que `sistemas_electricos` 0,71 t no incluye GEN". **No puedo confirmarlo yo**: esos 0,71 t son tu coeficiente de A4-02 ("4 baterías Ord. 4.9.1"); yo solo puse el centroide (x 3,8; z 1,2). A3-61 quitó el **volumen** del GEN, no su masa. Pedido: desglosá los 0,71 t (4 baterías ≈ 0,2 t, tableros, cables, alternadores) y confirmá que no hay masa de grupo electrógeno; un GEN real (250–300 kg, A4-29) estaría dentro del margen.

## A3-66 | A4-20/27/36/45 | Cierre de Δ, T, KG, LCG (modo SUMA, margen 15 %) — estado: acordada con A3, con condiciones
| Plena / salida / llegada | A4 v8 | Recalculo A3 (propio) | Dif. |
|---|---|---|---|
| Δ t | 36,11 / 35,69 / 32,57 | 36,13 / 35,70 / 32,57 | ≤ 0,02 t (≤ 0,06 %) |
| T (Lw/2) m | 0,990 / 0,985 / 0,958 | 0,990 / 0,985 / 0,958 | 0 |
| KG m | 1,818 / 1,832 / 1,862 | 1,820 / 1,833 / 1,868 | ≤ 6 mm |
| LCG−LCB % Lw | −0,76 / −0,83 / +1,31 | −0,79 / −0,84 / +1,28 | ≤ 0,03 |
| Asiento cm (+popa) | +6,2 / +6,6 / −8,7 | +6,4 / +6,7 / −8,5 | ≤ 0,2 cm |
(Mis líquidos pequeños usan masas/posiciones simplificadas de A4-14 y el centroide del combustible lleno; por eso no es "idéntico".) **Ratifico "suma"** (A4-27): el margen 15 % cubre la incertidumbre de la base (σ 10,3 %, F05), no el alcance nuevo; costo +1,8 % de Δ. **Condiciones**: (a) motores+reductores: 2,958 t = 2,85 kg/kW sobre 1 038 kW, no 2,4 kg/kW (2,49 t): hay +0,47 t de holgura en esa partida (F04: 1,94 kg/kW solo motor; el reductor angular no tiene masa de ficha, [EST]): conviene que A4 lo declare como conservadurismo explícito para no sumar dos veces (margen 15 % sobre una partida ya holgada ≈ +0,07 t); (b) todas las masas de habilitación/electricidad siguen [EST] (punto 1 de "no cerrados v8"): coincido; (c) la sensibilidad de ±0,6 % en Δ es menor que la del ancho de banda de Savitsky (±20–30 %): no justifica rehacer el casco.

## A3-67 | A4-20/45 | Trimado: LCG−LCB −0,76/−0,83/**+1,31 %** Lw — estado: propuesta (no mover masas; reformular el criterio)
- Mi recálculo confirma **+1,28…+1,31 % Lw** en llegada (10 %): 8,5–8,7 cm por proa = **0,26°** (Lw 19,5 m). Para volver a +1,0 % haría falta un momento de **1,8 t·m** (mover los motores 0,6 m a popa: BH2 queda a 0,40 m, **no cabe**; o 0,5 t de lastre 3,5 m a popa: peso muerto inaceptable). **No se resuelve moviendo masas con costo razonable.** El origen es físico: el combustible está a popa de LCB (x 3,79 vs 8,4) y al gastarlo el LCG avanza ≈ 0,43 m.
- **¿Aceptable en semiplaneo? Sí**, con dos argumentos propios: (1) a 21 kn el trimado lo fija el equilibrio dinámico (τ ≈ 3,3–4,1°); el estático de llegada (0,26°) es ≈ 6–8 % de ese valor, y NTUA (c0_ntua_contraste) dice que variaciones de ~0,5° no afectan R significativamente. (2) Con Savitsky **libre**, R/Δ cambia sólo −0,4 % entre +1,0 % y +1,28 % Lw; con **acotado** no cambia nada (ver A3-69). El "±1 % Lw" es un criterio de A4/A3 de diseño, no de la Ordenanza.
- **Propuesta ronda 2**: reformular el criterio como "|asiento estático| ≤ 0,5° (≈ 17 cm) en todas las condiciones" (cumple: máx. 8,7 cm) y rotular en el informe "+1,3 % Lw en llegada: aceptable, sin acción". Registrar además que la condición "llegada 10 %" es transitoria (último tramo del viaje) y que el `asiento` por proa con Tpr 1,002 m no afecta francobordo ni calado de hélice (la hélice ya está a 1,278 m navegacional).

## A3-68 | A4-45 | KG y GMt — estado: acordada con A3, con condición
KG 1,820 / 1,833 / 1,868 m (A4 1,818/1,832/1,862); KMt(T 0,99) 4,683 m (sin asiento) y 4,792 / 4,791 / 4,484 con asiento; **GMt sólido 2,86 / 2,84 / 2,76 (sin asiento) y 2,97 / 2,96 / 2,62 (con asiento)**, igual a A4 (±0,02). **Condición**: para C1 usar **el menor de ambos por condición** (2,86 / 2,84 / **2,62** m), porque el KMt con asiento sube 0,10 m en plena carga (cuña de popa) y no debe tomarse como crédito. Aviso (no es objeción de C0): GMt ≈ 2,6–2,9 m (GM/B ≈ 0,45) implica rolido corto (T_φ ≈ 2,8 s con C = 0,4): confort/aceleraciones a verificar en C1; la corrección por superficie libre es nula en los casos tabulados (tanques al 100 % o vacíos), pero las condiciones intermedias (50 %) no están en la tabla v8.

## A3-69 | A4-34 | Savitsky acotado (Lk ≤ Lw) vs libre — estado: acordada con A3, con condición metodológica
Mi Savitsky propio reproduce: libre τ 3,25°, Lk/Lw **1,17** (A4 1,175), R 38,9 kN; acotado τ 4,11°, R **42,8 kN** (A4 42,4: +0,9 %, por el área frontal de aire); cociente libre/acotado 0,909 (A4: −8,6 %). **Ratifico el acotado como cota conservadora** (con Lk > Lw el modelo prismático no es físico). **Objeción técnica a documentar**: por construcción, el acotado fija Lk = Lw y por lo tanto τ = 4,1° y **R no depende del LCG** (verificado: 42,8 kN para LCG−LCB de −2,3 % a +0,8 %). Con él **no se puede evaluar ningún efecto de LCG/trimado** (p. ej. el de A3-67 o el de mover motores en A4-42); para esas sensibilidades usar el libre como indicador (R ≈ −2 % por cada +1 % Lw de LCG−LCB desplazado a proa) y declarar que ambos son cotas. Mantener la leyenda "±20–30 %" y que la banda inferior (libre + η_o 0,62) es la que se acerca al BWB (A3-75).

## A3-70 | A4-25/45 | η_o 0,58, margen 15 %, MCR 2 × 519 kW — estado: acordada con A3, con condiciones
Mi recálculo (R 42,8 kN, P_E 462 kW, η_D = 0,58, η_S 0,98, η_G 0,97, +15 %, ÷0,90): **MCR req. 1 071 kW (+3,2 % vs 1 038)**; con η_o 0,62: 1 002 kW (−3,5 %). A4: 1 062 / 994 kW. Diferencia +0,8 %: coincido. **Ratifico mantener 2 × 519 kW**, con condiciones: (1) η_o 0,58 es [EST] sin fuente (Adkins-Liebeck "de memoria", pérdida 0,25 %/° de ψ sin fuente): no presentarlo como calculado; (2) la cadena es conservadora en tres niveles apilados (Savitsky acotado +9 %, η_o 0,58 vs 0,62 +7 %, mar +15 %, además de MCR÷0,90): el faltante de +2,4…3,2 % **no justifica subir de motor**, y el rating "519 kW" debe confirmarse contra catálogo (Scania DI13 331–772 kW según rating, F04) en C2; (3) si C2 da η_o < 0,57, o se agregan rails (A3-64: +0,66…0,85 kN ⇒ +1,6…2,0 % de MCR ⇒ ≈ 1 090 kW req. con mi cadena, +5 %), **sí** habría que revisar el motor. **Pedido**: A4 que incorpore la decisión sobre los spray rails (R +0,66 kN [EST]) en v8 vía el gancho `DELTA_R_KN`, o los rechace.

## A3-71 | A4-35/39/45 | Consumo 11,52 L/MN y autonomía 360 MN — estado: propuesta (acordada la cifra; la reserva "20,1 %" no es robusta)
Mi recálculo: **11,61 L/MN** (244 L/h; A4 11,52, +0,8 %); 300 MN = 3 482 L; autonomía 358 MN (298 MN con reserva 20 %); **reserva real 19,2 %** (A4 20,1 %). La diferencia de ~1 pt es el ruido del método (η, R en ±1 %): **la holgura de 0,1 pt de A4 está dentro del error**, y la frase "cumple ≥ 20 %" no es defendible a esa precisión. Además la reserva se aplica sobre un consumo que **ya incluye +15 % de mar y η_o 0,58**: sobre el esperado (9,0 L/MN) la reserva es 54 % y la autonomía 460 MN. Con rails (+0,66…0,85 kN) el consumo sube a 11,7–11,8 L/MN y la reserva cae a **17,5–18,1 %** (tanque requerido 4 220–4 240 L). **Propuesta ronda 2** (opción A, mi preferida): ampliar el tanque a x 2,5–**5,15** (+3,9 % de volumen ≈ 4 310 L; cofferdam a BH2 0,35 m, requiere el dato de ancho mínimo, pedido a A2, y la verificación de BAT/ESC de E2) y presentar la reserva como "≥ 20 % **sobre el consumo de diseño**, ≈ 55 % sobre el esperado". Opción B: dejar 4 150 L y declarar el 20 % "cumplido sin holgura, condicionado a rails y a C2". Decide la alumna/A4 con A3 en la ronda 2 (afecta masa +0,14 t y LCG −0,02 m).

## A3-72 | A4-44 | Tanque de combustible (y_int 1,87; z2 1,857; hueco 0,52 m) — estado: acordada con A3, con condiciones
Integré el tanque por malla propia sobre el casco de A3: V geométrico **2 227,8 L** c/u (A4 2 216,8: +0,5 %), útil 4 171 L (A4 4 150), centroide x 3,79 / z 1,40 (A4 3,79 / 1,44: Δz 4 cm ⇒ KG −0,004 m, despreciable), masa llena 3,60 t (A4 3,582). **Hueco tapa–viga 0,523 m ≥ 0,50 m** ✓ (zd mín 2,470; viga 0,09 [EST]). **Sin interferencias** 3D con ningún equipo/tanque de mi JSON (BAT_E/B, TAB, TAC, CO2, SERVO, TAD/TAN/TAG, TSL): corredores a BAT/TAB 0,72 m, a TAC 0,67 m (≥ 0,60 de A3-60), BH1 0,50 m, BH2 0,45 m. Observación: a z 1,857 el costado está en y 2,85–2,88 m, es decir el tanque real es ≈ 1,0 m de ancho (y_ext 3,20 es nominal y la chapa del casco lo recorta: ya lo hace el módulo de A4). **Condiciones**: (a) A3 regenera JSON/MANT (A3-65) — con esto el ítem "hueco 0,43 m no cumple" de A3-60 pasa a cumple; (b) cofferdam 0,45 m a BH2 y 0,50 m a BH1: sin dato normativo (pedido A2 vigente); (c) 0,52 m es un criterio [EST] de ABS/ISO no verificado; (d) la altura queda libre de ESC_AUX (x 4,35, y 0).

## A3-73 | A4-40/41 | Huelgos de Gerr y ε vs ψ — estado: acordada con A3
Recalculé el huelgo punta–casco 3D (anillo de puntas ⟂ eje vs malla del fondo en V): **0,181 m = 0,201 D** (A4 0,181 / 0,201 D; F19 0,15–0,20 D: **cumple**); ε 3D **7,79°**, planta 7,13°, ψ (τ 4,10°) **13,83°**; cobertura estática punta superior 0,382 m = 0,42 D. Todo idéntico a A4-45/`eje_v8.py`. Definiciones de A4-41 (ε geométrico vs ψ hidrodinámico, rotular por separado) **ratificadas**. Observaciones: (1) ψ usa τ = 4,10° del Savitsky acotado; con τ libre (3,25°) ψ = 13,0°: la cifra 13,8° es cota alta, coherente con "conservador"; (2) el límite de 15° de Gerr sigue **sin verificar en texto** y la pérdida 0,25 %/° de ψ es [EST]: ambos en "no cerrados"; (3) A4-40 usa el tope punta–timón y soporte con cuerda/compensación [EST]: A3 no tiene el timón modelado, queda a C2.

## A3-74 | A4-42/43 | P7 vs P6,5 y túnel descartado (Ellis/Borda) — estado: acordada con A3
- **P7 vs P6,5**: A4 aceptó P6,5 (A4-46 debate). Verifiqué la suma de sensibilidades de A4-42: 8,9° (v7) +0,7° (hub −0,063) −0,85° (motores +0,5 m) −0,94° (descenso +0,08) = 7,8° ✓. Se mantiene P6,5: P7 literal deja 0,50 m al BH3 (A3-59).
- **Túnel**: releí F24 y F25: las cifras de A4 coinciden con la fuente (Ellis y Alder: túnel 100 % D = +43 % de potencia a Fn∇ 4,0; resistencia +50 % desnudo / +32 % con apéndices; 65 % requiere más potencia que 40 %. Borda: túnel 40 % D, mejor caso 121 % de la potencia sin túnel; sideplates +13…+24 %; ejes 12° sin túnel / 5° con túnel; huelgo 7,1 % D vs 0 %). **De acuerdo con descartarlo**, con la salvedad que A4 ya hizo y que subrayo: esos ensayos son a Fn∇ 3–4 y astilla 8,5° (casco de planeo), nuestro Fn∇ es 1,92 y β ≈ 19°: son una **cota cualitativa** (la penalidad crece con la profundidad), no un +43 % aplicable; la decisión descansa sobre todo en que el túnel empeora la cobertura (0,07 D con T20), LCG−LCB (−1,45 %) y la maniobra a 6–8 kn, no en la cifra de potencia. Espacio T20 reservado, sin modelar: de acuerdo (A3-49).

## A3-75 | A4-22/24 | Contraste con la BWB — estado: acordada con A3, con condición
Contraste propio: BWB 20 WP, 150 L/h a 22 kn (F09/F10) ⇒ P_B ≈ 590 kW; con η_total 0,60 ⇒ P_E ≈ 350 kW ⇒ R ≈ 31 kN; Δ ≈ 28–33 t ⇒ R/Δ = 0,10–0,11. Mi Savitsky **libre** da R/Δ 0,110 (38,9 kN / 354 kN) y el **acotado** 0,121: la BWB queda entre ambos; nuestro consumo **esperado** (9,0 L/MN, η_o 0,62, sfoc 0,205, libre o acotado) es ≈ +30 % sobre los 6,8 L/MN de la BWB, explicable por Δ +9 % (36 vs ≈ 33 t), forma (doble pantoque 4–8 %, F06/F07, A3-N03) y condición de carga no declarada. El **11,5 L/MN de diseño** NO debe compararse con la BWB sino con el esperado. **Condición**: el informe debe decir explícitamente que 11,5 es "consumo de diseño con 3 conservadurismos apilados" y 9,0 el "esperado"; la ficha de la BWB sigue sin carga/estado de mar (pedido A2 abierto). Concuerdo con A4-24 (no recalibrar R con una ficha sin condición).

## A3-76 | Resumen ronda 1 y propuestas para ronda 2
**Ratificadas (acordada con A3, con condiciones indicadas)**: A4-20, 27, 34, 36, 37, 38, 40, 41, 42 (P6,5), 43, 44, 45 y valores C0-01…C0-13, C0-17, C0-18. **Objeciones con cifras**: (1) Reserva 20,1 % no robusta (mi recálculo 19,2 %; con rails 17,5–18,1 %) ⇒ A3-71; (2) Savitsky acotado es insensible a LCG ⇒ A3-69; (3) criterio "±1 % Lw" ⇒ A3-67 (+1,31 % aceptable). **Pedidos a A4**: desglose de `sistemas_electricos` 0,71 t (¿GEN?); declarar la holgura de 0,47 t en motores; decidir sobre rails (R +0,66 kN) en el cierre v8→v9; opción A/B de tanque; GMt de C1 = mínimo con/sin asiento. **Tareas de A3 (tras OK de A4)**: regenerar JSON/CSV con TF de A4-44 y centros v8; alinear `valores_finales_C0.md`; aviso al A5 sobre la copia desactualizada en `entregables/C0/modelo/arreglo/`. **Pedidos a A2**: ancho mínimo de cofferdam y hueco sobre tanque (ABS/ISO), límite de 15° de Gerr, descenso del reductor angular (sin cambios). Estado de todo lo anterior: **propuesta de A3 a A4, pendiente de su ratificación en la ronda 2**.


---
# A3-77…A3-82 – Debate con Agente 4, RONDA 2 (respuesta a A4-47…52 y a v9 de `calculos/agente4/ronda2/`) (Agente 3, 2026-12-05)
Cálculo reproducible: `cd calculos/agente3 && python3 c04_ronda2.py` (salida `salida_c04/ronda2_a3_77_81.txt`). A4 ya trabaja en v9 (`tanque_v9.py`, `cierre_v9.py`: tanque 4 315 L, 12+12 +0,30 t, DELTA_R 0); coincido en las tres cifras. Estado: **acordada en lo sustantivo, a confirmar por A4 en su A4-53…55** (aún no escritos en `decisiones_agente4.md` al cerrar esta ronda).

## A3-77 | C0.4 / E2 | Tanque de combustible FINAL v9: x 2,50–5,15 m, y_int 1,87, z2 1,857, 4 315 L útiles — estado: acordada con A4 (según `tanque_v9.py`/`cierre_v9.py`), pendiente su A4-53
- Geometría (la propuesta A3-71 opción A con los valores de A4-44): **x 2,50–5,15** (antes 5,05), y 1,87–3,20 (recortado por el casco), tapa **z 1,857** (no cambia ⇒ hueco a viga **0,52 m ≥ 0,50 m**, el "hueco 0,5 m" se mantiene), BH2 x 5,50 ⇒ **cofferdam 0,35 m** (antes 0,45), a BH1 0,50 m. Cada 0,05 m de x = +83,6 L útiles (Espacio de A4: 4 148 / 4 232 / 4 316 / 4 399 L para x2 5,05 / 5,10 / 5,15 / 5,20).
- Mi malla (casco A3, volumen geométrico, mismas constantes 0,97 × 0,965): **4 327 L** (A4 4 315: +0,3 %); centroide x 3,84, z 1,40 (A4 3,79 / 1,44 a 5,05). Reserva (v9 de A4: 11,68 L/MN): 4 315/(300·11,68) − 1 = **23,1 %** (con 4 150 L: 18,4 %; con 4 232 L: 20,8 %). Elegí 5,15 y no 5,10 porque deja **≥ 20 % aun si se agregaran rails (20,7 %)** y absorbe el error de método (±1 pt) sin discusión.
- Costos: cofferdam 0,35 m **[EST]** (sin norma en `fuentes/`; pedido A2: ancho mínimo de cofferdam combustible/sala de máquinas; si exigiera ≥ 0,45 m, volver a 5,05 y subir y: ver `tanque_v9.py` "x2 5,10 + y_int 1,80"). Corredor a CO2: 0,52 m con y_int 1,87 ⇒ **moví la caja de CO2 0,10 m hacia crujía (y −1,25…−0,55)**: corredor 0,62 m ≥ 0,60 ✓ (y a TAB 1,10 m). BAT 0,72 m, TAC 0,67 m sin cambio; ESC_AUX/ESC_E3 libres.
- **Aplicado**: `c04_arreglo.py` (TF_E/TF_B x 2,5–5,15, y_int 1,87, z 1,857; malla fina; verificación "Combustible cabe en E2" ahora vs 4 315 L; CO2), `arreglo_general.json`, `verificaciones_c04.csv` (no cumple restantes: 4 — cobertura de hélice 0,42 D [C2], ESC_SM–motor 0,25 m, extracción monobloc, hueco TAD/TAN/TAG 0,05 m), `salida_c04/*`, `valores_finales_C0.md` (filas de combustible). **Pendiente de A4**: regenerar `tanques_c04_A3.csv`/layout_A4 con x2 5,15 para que "útil" en valores_finales muestre 4 315 (hoy lee el csv v7: 4 150).

## A3-78 | C3 / C0.4 | Parabrisas: vidrio 12+12 mm (no 8+8), masa +0,30 t — estado: acordada con A4 (A4-49/55)
- **Verificado, A4 tiene razón.** t monolítico equivalente = √(0,376·24,1 kPa·0,9²/30 MPa) = **15,6 mm** (mi 15,7 era el mismo número). El 8+8 laminado da h_ef = **10,1 mm sin acople**, 13,3 con acople 0,3, y solo llega a 15,6 con acople ≥ 0,64 (PVB a 20 °C carga corta: ω no garantizado, y baja al sol). 10+10: 12,6 / 16,4 (necesita ω ≥ 0,23). **12+12: 15,1 mm sin acople (tensión +6 % = 31,8 MPa, FS ≈ 3,8 sobre 120 MPa del templado), 19,5 con ω 0,3** ⇒ **adoptado 12+12 + PVB 1,52 [EST]** (fórmula tipo EN 16612, **sin fuente en `fuentes/`**; la presión 25 kPa también [EST]; pedido A2 vigente: ISO 12215-5/12216/HSC Code).
- **Masa**: área real de los paños (frente 2,00 m + chaflanes 2 × 1,08 m) × 1,19 m = **4,96 m²** (A4 5,4 m² con chaflanes de 1,27 m): 12+12 = 62 kg/m² ⇒ 0,31–0,33 t + montantes 0,03 = **0,34–0,37 t brutas**. La cifra de A3-63 (0,04 t) estaba **mal en un orden de magnitud: corregida**. El vidrio vigente no está identificado en la tabla de pesos (A4-55: 0,05 t [EST]) ⇒ **incremento 0,30 t en x 12,9, z 4,4** (A4 lo suma por `EXTRAS_MASA`; **en el JSON queda solo como `parabrisas.masa_incremento_t`, no como ítem de nuevos, para no contarlo dos veces**). Efecto: +0,8 % de Δ, KG +0,02 m.
- Aplicado en `c04_arreglo.py` (JSON `cabina.parabrisas.vidrio`). La geometría (15° top-out, visera 0,31 m, reflejos) ya estaba acordada (A4-49).

## A3-79 | C0.3 / C2 | Spray rails: **DESCARTADOS** — estado: acordada con A4 (recomendación A4-50 (1))
- Evidencia (`c04_ronda2.py`): (a) **Costo**: ΔR 0,85 kN (adopto el valor de A4, mi 0,66 usaba R de M-S) = +9,2 kW de P_E (+2,0 %), +21 kW de MCR req., +0,23 L/MN (+70 L por 300 MN), **−2,4…2,7 pt de reserva** (4 150 L: 18,4 → 16,1 %), +0,1 t; fuente de 1–3 %: ninguna [EST]. (b) **Beneficio**: cortina 0,7–1,3 m (hasta 2,0 m peor caso, k y θ [EST]) sobre flotación contra trancanil a **1,7–2,1 m** y base del parabrisas a **2,82 m**: sin rail ya no moja cubierta ni vidrio en mar calmo; en Hs 4 m el agua verde es de la ola y a velocidad reducida, donde el rail no actúa; λ = 3,3 (casco entero mojado) y la raíz del spray (x 17–18, β 41–52°) cae justo donde el rail "pierde efecto" (A3-64): **beneficio cuantificable = 0**; el flare/roda de 52–62° ya desvía la lámina. (c) Con tanque 4 315 L el rail cabría (reserva 20,7 %), pero no hay beneficio que lo justifique.
- **Retirados**: apéndice SPRAY_RAIL del DXF (`c03_genera.py`, `SPRAY_RAILS = False`; Δ, LCB y plano sin otro cambio: `resumen_c03.txt` idéntico), 0,1 t y 0,66 kN de los "Para A4". **Nota para C2/ensayo**: observar el spray con video en ensayo de modelo (Fn_V 1,9) y en pruebas de mar; si la alumna pide cubierta más seca, rails atornillados 0,08 m en x 10–17 (no hasta 19) como modificación posterior (reversible con el tanque de 4 315 L). Nada que decidir con la alumna salvo que prefiera rails.

## A3-80 | C0.4 | Criterio de trimado: asiento estático ≤ 0,5° (en vez de LCG−LCB ±1 % Lw) — estado: propuesta A3, **pendiente de ratificación de A4**
- Datos v9 (A4): plena asiento +4,9 cm por popa = **0,14°** (LCG−LCB −0,59 % Lw); llegada 10 % **0,31° por proa** (+1,53 % Lw). 0,5° sobre Lw 19,5 m = 17 cm; en v9 equivale a ≈ **2,5 % Lw** (la regla ±1 % Lw ≈ 0,2°).
- Fuentes: F06 (NTUA 1999, Tabla): "trim inicial ±0,5° sin efecto notable"; F07 (NTUA 2002): trim por proa 0,8° **reduce** R, por popa 0,5° **lo aumenta** (a Fn 0,5–0,9; nuestro Fn_L 0,78). **Matiz honesto**: F06 apoya ±0,5°, F07 dice que por popa sí cuesta. Por eso el criterio: **asiento por popa ≤ 0,5° y por proa ≤ 0,5°**, con plena carga **por popa pequeño** (0,14° ✓) y llegada por proa (0,31° ✓, favorable según F07). "±1 % Lw" es un criterio interno A3/A4 sin fuente (no de la Ordenanza) y en semiplaneo es irrelevante porque a 21 kn el trimado lo fija el equilibrio dinámico (τ 3,3–4,1°, Savitsky acotado insensible al LCG: A3-69). Mantener LCG−LCB como dato informativo (−0,59/+1,53 % Lw). Si A4 prefiere conservar ±1 % Lw, la llegada (+1,53 %) queda declarada "fuera, aceptada por A3-67".

## A3-81 | A4-47/48/51 | Pedidos menores — estado: propuesta/errata
1. **Fe de erratas A3-56**: "b flotación 3,69" → **Lw/b = 3,69 (b = 5,3 m)**; corregido en el texto (línea de L/B).
2. **Agua dulce**: mantener **200 L** (de acuerdo con la inclinación de A4): 11 personas × 15 h de operación ⇒ ≈ 18 L/persona (consumo real [EST] 3–5 L/persona·día con lavado y cocina) = 4–5 veces el uso; 300 L de Damen es dato de referencia sin verificar. Subirlo (+0,1 t, +0,1 m³ en E4 x 11,2–12,2) solo si A2 trae un mínimo normativo mayor. **Pedido A2**: mínimo de agua potable por persona (Ord. 4-17 / HSC).
3. **`sistemas_electricos` 0,71 t**: es el coeficiente de A4-02 (4 baterías Ord. 4.9.1); **A3 no ingresó masa de GEN** (solo centroide x 3,8, z 1,2; A3-60 quitó el volumen) y no tengo desglose propio: declaro "sin GEN" por C0-15/A4-29. A4 debe desglosar (baterías ≈ 0,2 t [EST], tableros, cables, alternadores); si incluyera ~0,3 t de GEN, se resta (margen +0,3 t).
4. **Mantenimiento (4 "no cumple" que quedan en `verificaciones_c04.csv`)**: (a) **ESC_SM a 0,25 m del motor** en x 8,15–9,00 (34 % del largo): el flanco interior queda libre 1,65 m (x 6,5–8,15); mitigación: filtros/varilla del lado de popa (pedido al fabricante, C2), no hay cambio de escala (peldaños de ≥ 0,60 m y pendiente 51° ya ajustados); **límite, a elevar a la alumna si A4 no acepta**. (b) **Hueco sobre TAD/TAN/TAG 0,05 m**: conexiones y bocas por la cara del pasillo (vertical), tope sin uso; aceptado salvo que A4 prefiera tanques de 0,55 m de alto con cucheta más alta (afecta E4: no propuesto). (c) **Extracción del motor por ESC_MOT**: monobloc **no pasa**; por partes (reductor aparte, motor L 1,70 m) **sí pasa** con 0,08 m de margen: aceptado como criterio, a confirmar con dimensiones reales del fabricante (C2). (d) Cobertura de hélice 0,42 D < 0,5 D: ya aceptada (A4-32/42), C2.

## A3-82 | Resumen ronda 2, tareas y avisos
**Acordadas (con A4, a su confirmación escrita)**: A3-77 tanque 4 315 L (x 2,5–5,15), A3-78 vidrio 12+12 y +0,30 t, A3-79 sin spray rails. **Pendiente de A4**: A3-80 (trimado ≤ 0,5°), A3-81 (desglose 0,71 t, aceptar mitigaciones). **Si A4 discrepara en algo**, las posturas y cifras están arriba (tanque 4 232 L/cofferdam 0,40 vs 4 315 L/0,35; ±1 % Lw vs 0,5°) para elevarlas a la alumna. **Aviso al Agente 5**: `entregables/C0/modelo/` (arreglo, casco/DXF, tanques, valores) **debe regenerarse** con `calculos/agente3/salida_c03/` y `salida_c04/` (tanque x 2,5–5,15, CO2 corrido 0,10 m, parabrisas 12+12, sin spray rails; los planos/DXF sin capa SPRAY_RAIL). **Pedidos al Agente 2** (vigentes): ancho mínimo de cofferdam; ISO 12215-5/12216 (espesor y presión del frente de cabina); mínimo de agua potable. Sin commit ni push (instrucción de la ronda).

## A3-83 | A4-59…62 | Condiciones de mantenimiento aplicadas al arreglo; cierre y valores finales C0 a v9 — estado: acordada con A4 (A4-59 vidrio, A4-60 mantenimiento con 3 condiciones, A4-62 tabla v9 única vigente)
- **Aplicado en `c04_arreglo.py`** (corre desde `calculos/agente3`: `python3 c04_arreglo.py`; arreglé dos errores de la corrida interrumpida: orden de cálculo de `piso_exterior_motor` y argumentos duplicados de formato en la fila ESC_SM):
  1. **A4-60.1 ESC_SM**: lado de servicio de AMBOS motores hacia crujía (simétrico); sin escala a 60° (se mantienen 10 peldaños a ~63°); pie sin objetos laterales fijos. El tramo junto a la escala (x 8,15–9,00) es vía de escape, no puesto de trabajo; servicio rutinario en el tramo libre x 6,5–8,15 (1,65 m) y por el frente (1,00 m a BH3). Alternativa si el fabricante lo impide: servicio por el flanco exterior con planchada (+0,1 t [EST]). Verificación: de "no cumple" a "falta dato" [NV: plano del fabricante].
  2. **A4-60.3 extracción de motor**: parche de cubierta abulonado y sellado **2,20 × 1,30 m** (x 5,30–7,50; antes ventana 1,85 × 1,30) sobre cada motor + **2 cáncamos por línea, SWL ≥ 2 t** (motor DI13 ~1,3 t); extracción por partes (eje en BH2, reductor, motor, 2 pasadas). Sin choque con equipos de E2; ESC_E3 fuera del parche. Cuaderno/viga de BH2 desmontable en el parche = C3 [NV]. +0,06 t [EST] absorbidos en el margen 15 %. La fila "monobloc" pasa a informativa (no se exige sacarlo montado).
  3. **A4-60.2 tanques de E4**: hueco 0,05 m sobre TAD/TAN/TAG aceptado con (i) conexiones y boca en la cara del pasillo (y ±0,95), ninguna en la tapa; (ii) panel desmontable ≥ 0,60 × 0,60 m en la base de cada cucheta sobre cada tanque (coordenadas en `arreglo_general.json` → `E4_paneles`); (iii) ropa de cama no fija sobre el panel. Extracción del tanque acostado por el faldón del pasillo (alto libre 0,64 m ≥ lado de sección + 0,05 m).
- **`verificaciones_c04.csv`**: el único "no cumple" es la **cobertura de hélice (0,42 D, C2)**; el resto son "falta dato" [NV] (plano del fabricante del motor/reductor, longitud del motor sin reductor, tapa 0,29 m a viga, chumaceras, tuberías, cofferdam 0,35 m). Los 3 de mantenimiento (ESC_SM-motor, extracción, hueco E4) quedan resueltos con las condiciones.
- **Cierre v9**: `c04_cierre_trim.py` (tanque 4 315 L = mismo override que A4; vidrio 12+12 +0,30 t en x 12,9 z 4,4 sumado en las condiciones), `c04_autonomia.py` y `c04_valores_finales.py` leen ahora `calculos/agente4/ronda2/salida_v9/cierre_v9.txt` (modo SUMA). **Tabla vigente de Δ/LCG/KG/GM = la de A4** (plena carga 36,597 t, LCG 8,253 m, KG 1,837 m, rosca 30,802 t, margen 4,018 t); mi `condiciones_carga_c04_A3.csv` (plena 35,735 t, LCG 8,260, KG 1,836, sin los ítems de habilitación nueva/electricidad que A4 suma) es solo verificación independiente: difiere en la rosca, no en los centros. Autonomía v9: 370 MN a 21 kn, 308 con 20 % de reserva, reserva real a 350 MN 6 %; tanques de combustible idénticos a `tanques_c04_A4_v9.csv`. MCR: con ηo 0,58 la requerida es 1 078 kW (+3,8 % sobre 1 038): **riesgo abierto para C2** (ηo ≥ 0,60), consignado en `valores_finales_C0.md`.
- Regenerados: `salida_c03/*` (casco sin cambios; solo el DXF cambia de fecha), `salida_c04/{arreglo_general.json, croquis_arreglo_c04.png, verificaciones_c04.csv, mamparos_espacios.csv, evacuacion_c04.csv, condiciones_carga_c04_A3.csv, tanques_c04_A3.csv, cierre_trim_c04.*, autonomia_c04.*, valores_finales_C0.md}`. Evacuación [EST]: 71 s central, 126 s peor caso (≤ 180 s).
- Sin commit ni push (instrucción).

### Para el Agente 5 (C0, versión final v9)
Fuente única: `calculos/agente3/salida_c04/valores_finales_C0.md` (tabla) y `arreglo_general.json`, `croquis_arreglo_c04.png`, `verificaciones_c04.csv`, `mamparos_espacios.csv`, `evacuacion_c04.csv`, `autonomia_c04.csv`, `condiciones_carga_c04_A3.csv`, `tanques_c04_A3.csv`; casco/DXF en `salida_c03/`; Δ/LCG/KG/GM y condiciones de carga con vidrio: `calculos/agente4/ronda2/salida_v9/{cierre_v9.txt, condiciones_carga_v9.csv, tanques_c04_A4_v9.csv}`. Debe constar: único "no cumple" = cobertura de hélice (C2); [NV] = plano del fabricante, cofferdam 0,35 m, ISO 12215-5/12216, agua potable mínima, viga/cuaderna de BH2 desmontable (C3).

## Auditoría regla R² ≥ 0,8 (CLAUDE.md "Regla de regresiones", 2026-12-05) — estado: propuesta (pendiente de debate con A4)
Alcance: A3-05, A3-07, A3-08, A3-11, A3-14, A3-24, R-07/R-08, `valores_finales_C0.md`. Clasificación: (a) dato sustentado por base física / ficha / fuente verificada / cálculo; (b) referencia u orden de magnitud solamente. Ningún valor vigente de `valores_finales_C0.md` tiene como única base una regresión con R² < 0,8: las regresiones de A3-05 se usaron como punto de partida (Opción A/B) y fueron reemplazadas por cierres calculados (casco.py, cierre v9 de A4). Falta reescribir las justificaciones, que citan la regresión como "origen".

| Valor | Antes (base) | Clasificación | Nueva base | ¿Cambia? |
|---|---|---|---|---|
| LOA 21,00 m | Agregado 2 Ord. 4-17 | (a) normativa | Agregado 2 (≥ 21 m, Río de la Plata/Bahía Blanca) | No |
| Lw 19,50 m (Lw/LOA 0,929) | Lw–LOA R² 0,93, n 12 | (a) con n pequeño | Lw/LOA 0,929 sobre la muestra (R² 0,93, n 12, rango LOA 14–23,5 m; M1 0,938) + geometría real de casco.py (Lw = 19,50 m medida en flotación) + Lw ≥ 16 m y 3 < Lw/b < 5 (4.3.3.4, 4.3.1.3) | No |
| B 6,00 m (BOA 6,55 m) | B–LOA R² 0,62 (6,04 m) | era (b) | Decisión de diseño: (i) Lw/b entre 3 y 5 ⇒ b entre 3,9 y 6,5 m; con b = 5,45 m, Lw/b = 3,58; (ii) arreglo físico: cabina con 11 butacas 450 × 620 mm, pasillo central 0,70 m, pasillos de embarco ≥ 0,70 m (4.4), motores a ±1,10 m, tanques hasta \|y\| 3,20 m, escaleras; (iii) estabilidad: GMt 2,85 m (KMt 4,668 − KG 1,837) y Fn/Cv (A4-13, cierre v9). Contraste (referencia, n pequeño): BWB 20 WP BOA 6,0 m; Damen/ZEYA; Modelo 1 5,50–6,14 m. **Verificar con `arreglo_general.json` el ancho interior mínimo de cabina** (no recalculado en esta auditoría) | No: se mantiene, reclasificado como decisión de diseño |
| b 5,45 m, bwl 5,285 m | B − 0,55 (criterio propio) | (a) cálculo | Medido en casco.py (`casco_params.json`) | No |
| T casco 0,98 m / T total 1,15–1,32 m | T–LOA R² 0,29 (1,575 m) | era (b) | Cierre por pesos: ∇ = Δ/ρ con Δ de A4 (v9 36,6 t) y forma del casco (hidrostáticas A3-19); hélice Ø 0,90 m y huelgo (F19) para el calado navegacional; canal ≤ 1,5 m [EST]. Regresión T–LOA solo como orden de magnitud (R-07) | No (el valor ya era resultado de cálculo) |
| D 2,45 m | D–LOA R² 0,28 (2,44 m) | era (b) | Fundamento físico: francobordo en Ppr 2 095 mm ≥ 1 692 mm (4.3.1.2); alturas libres: alojamiento 1,98 m netos (A3-44), sala de máquinas, cabina piso z 2,95 m con h libre 2,00 m; sheer 0,6 m (casco.py). Regresión D–LOA solo referencia | No: se mantiene, reclasificado como decisión de diseño |
| Δ 36,6 t | Δ–LOA R² 0,38 (36,5 t en A3-10) | (a) cálculo | Cierre de pesos por grupos de A4 (v9, margen 15 %); la regresión se descartó (−13 %) | No |
| Potencia MCR 2 × 519 kW | P–LOA R² 0,42; A4-03 regresión P(Δ·V) σ_ln 0,25 | (a) cálculo | Savitsky acotado (A4-13), ηo 0,58, margen 15 %; contraste con BWB 20 WP (ficha) y Admiralty. La regresión de potencia de A4 es referencia (σ_ln 0,25 ≈ 25 %; R² a informar por A4) | No |
| Combustible 4 315 L / autonomía | Comb–LOA R² 0,24/0,36; Aut–Comb R² 0,48/0,63 | (a) cálculo | P_B × sfoc 0,215 kg/kWh (fichas Scania/MAN/MTU) × 300 MN/21 kn + 20 % reserva (A4-35/38/53). Regresiones: solo orden de magnitud (3 717 L a 21 m) | No |
| Pilotos/personas | Pilotos–LOA R² 0,10 | (a) requisito | 8 + 3 del armador; regresión descartada | No |
| CB 0,337, CM 0,474, CWP 0,744, CP 0,710 | A3-08 "CP 0,68 y CWP 0,78 adoptados, sin verificar" (Larsson-Eliasson, sin R² declarado) | CP y CWP originales (b); valores vigentes (a) | Valores vigentes calculados del casco real (A3-30, hidrostáticas A3-19); las tablas bibliográficas y NTUA (A3-N02) solo contraste de rango | No (ya son cálculo); eliminar la frase "adoptado" de A3-08 |
| LCB 0,430 Lw, LCG 0,423 Lw | bibliografía 4–8 % a popa (sin R²) | (a) cálculo | Trimado: LCG − LCB = −0,59 % Lw (A4-59/A3-30); LCB ajustado al arreglo de pesos | No |
| Deadrise 16°/20° | "típico CVR 15–20°" (sin R² ni n) | era (b) | Decisión de diseño: Savitsky en rango de validez (β 10–30°), Mercier-Savitsky/NTUA como contraste (A3-54/56), compromiso entre resistencia en calma y aceleración vertical en mar | No: reclasificado como decisión de diseño; sin fundamento cuantitativo independiente ⇒ **propuesta**: A4 verifica el efecto de β ±2° con `c03_var_deadrise.py` |
| fb 1 692 mm | 4.3.1.2 | (a) normativa | Ordenanza | No |
| % de tiempo a 21 kn (71 %, 47–62 %) | estimaciones [EST] del ciclo (A3-23/R-10) | (b) | Distancias [EST] sin carta SHN; no dimensiona nada (la autonomía manda a 300 MN a 21 kn) | No; mantener rotulado [EST] |
| Autonomía a 15,5 kn | Savitsky fuera de validez, ±20–30 % | (b) | Orden de magnitud (ya rotulada orientativa) | No |

**Hallazgos que requieren acción**: (1) A3-05, A3-07 (columna Origen), A3-11, A3-14 citan regresión como "origen/base": reescribir como referencia. (2) Deadrise: sin fundamento independiente (propuesta a debate con A4). (3) A4-03 (regresión de potencia, σ_ln 0,25) y `muestra.py`: A4 debe informar R², n y rango o rotularla referencia. (4) Ningún valor adoptado requiere cambio numérico.

### Texto listo para el Agente 5
**2.2 (reemplaza)**: "Las dimensiones principales no se obtienen de regresiones. LOA = 21,00 m viene del Agregado 2 de la Ordenanza 4-17; Lw = 19,50 m se fija con Lw/LOA = 0,93 (muestra de lanchas de 14–23,5 m, R² = 0,93, n = 12; pequeña, solo respaldo) y la geometría del casco. La manga B = 6,00 m (b = 5,45 m) es una decisión de diseño: 3 < Lw/b < 5 (Ord. 4.3.1.3), arreglo de cabina (11 butacas de 450 mm, pasillos de 0,70 m), sala de máquinas y tanques, y estabilidad (GMt = 2,85 m). El calado (T = 0,98 m en casco) resulta del cierre de desplazamiento Δ = 36,6 t con el casco modelado; el puntal D = 2,45 m, del francobordo de 4.3.1.2 (1 692 mm exigidos, 2 095 mm obtenidos) y de las alturas libres de alojamiento, cabina y sala de máquinas. Potencia (Savitsky, 2 × 519 kW) y combustible (4 315 L, sfoc de fichas de fabricante) se calculan, no se estiman por regresión."
**Tablas de regresión (rótulo)**: "Referencia / orden de magnitud. Regresiones de la muestra de lanchas de 14–23,5 m. Solo Lw–LOA (R² = 0,93, n = 12) supera R² = 0,8; las demás (B 0,62; T 0,29; D 0,28; Δ 0,38; P 0,42; pilotos 0,10; combustible 0,24–0,36; autonomía 0,48–0,63) tienen error de 20–40 % y no se usaron como valor adoptado, solo para ubicar el rango. Informar siempre R², n y rango."
**Quitar**: "las dimensiones provienen de la regresión", "regresión + Modelo 1 (método combinado)" como base de adopción, y "adoptado" en CP/CWP bibliográficos.

### Debate con Agente 4 (auditoría R²)
Propuestas para ratificar/objetar: (i) reclasificación de B y D como decisiones de diseño con los fundamentos de la tabla; (ii) A4 revise A4-03 (regresión de potencia, informar R²) y verifique β ±2°; (iii) A4 confirme el ancho interior mínimo de cabina contra B = 6,00 m. Estado: propuesta.


---
# A3-84…87 – Debate con Agente 4, revisión de A4-63…67 (auditoría R², Agente 3, 2026-12-05)
Reproducir: `cd calculos/agente3 && python3 -I c05_debate_a4_63_67.py` (salida `salida_c04/debate_a4_63_67.txt`). Recalculado por mi cuenta con `casco.py`, `arreglo_general.json` y `potencia.py` (solo la cadena de potencia de A4). Sin commit ni push.

## Debate con Agente 4 (A3-84…87)

### A3-84 | A4-63/64 | Casco Al 14,33 → 12,5 t — estado: **acordada con A4, con condiciones** (valor de diseño 12,5 t; banda 10,9–14,3 t)
- Áreas: fondo 86,5 / costados 71,8 / cubierta 107,8 m² (266 m²): **coinciden con A4**. Espesores por panel (misma forma que ISO 12215-5, k2 ≈ 0,5, σd = min(0,6·240; 0,9·125) = 112 MPa [EST de memoria: ISO 12215-5 no está en `fuentes/`, **[NV]**]): fondo 5,2–6,8 mm, costado 3,7–5,0, cubierta 2,6–3,6 con las presiones [EST] de A4. Los 8/6/5 mm centrales ya incluyen el mínimo de armado/corrosión (4–5 mm): razonables. Presiones de slamming [EST]: **no verificadas**; son la mayor incertidumbre.
- Rigidizadores por conteo (longitudinales 0,35–0,40 m, 2,0/1,5 kg/m; marcos cada 1,0 m, 4 kg/m): 1,17 + 1,02 = **2,19 t** (A4 central 2,02). Mi central: **11,0 t** (A4 10,85, +2 %). Se reproduce.
- Omisiones (brazolas/regala, vigas del parche de extracción 2,2 × 1,3 m y cáncamos, bancadas reforzadas, basamentos de ejes/timones, mamparos de tanque): +8…+15 % ⇒ **11,9–12,7 t**. Coincido: **12,5 t = valor esperado corregido, no "extremo alto"**. Densidad 47 kg/m² de envolvente (41 central; 54 la vigente [sin fuente de comparación]).
- **Adoptar 12,5 t con banda 10,9–14,3 t.** Condiciones: (i) se mantiene el margen de rosca 15 % (no recortarlo); (ii) el peso sigue [NV] hasta verificar con ISO 12215-5/12216 (A2) en C3; (iii) los tanques y la potencia se verifican también con el caso 14,33 t (cota superior).
- Efecto (mi cálculo, hull −1,83 t + margen −0,27 t): **Δ plena 34,49 t (−2,11 t)**; LCG 8,215 m (8,253), KG 1,863 m (1,837: sube porque el casco bajo z 1,35 sale); **T casco 0,975 m (1,002; −27 mm)**; LCB 8,390 m (0,4302 Lw); LCG−LCB −0,90 % Lw, **asiento −0,20°** (≤ 0,5° A3-80 ✓; el criterio ±1 % Lw sigue cumpliendo); KMt 4,661, **GMt 2,798 m** (2,858). Tanque 4 315 L: reserva 31 % (A4-65) en lugar de 23 %.

### A3-85 | A4-65/66 | Potencia: 2 × 551 kW — estado: **acordada con A4, con condiciones**
- Reproduzco la cadena: v9 (14,33 t) MCR req. **1 078 kW** (η_o 0,58) / 1 137 (0,55) / 1 008 (0,62) / 962 (0,65); con 12,5 t: R 40,4 kN, **1 012 / 1 068 / 947 / 903 kW**; 12,5 t + rosca +10 %: 1 109 kW. **Coincido en la banda 0,9–1,15 MW** y en que 519 kW no es rating de catálogo.
- **Ratifico 2 × 551 kW (1 102 kW)** porque cubre 1 078 (η_o 0,58, casco vigente) y 1 109 (casco 12,5 t + rosca +10 %: −0,6 %, límite). Condición: confirmar el rating 551 kW **de un motor concreto**: `motores_preliminar.md` solo documenta 551 kW para el D16MH (según BWB; F09 muestra 478) y para el DI13 solo "331–772 kW por rating" sin 551 explícito ⇒ **[NV]**; si el fabricante solo da 478 o 589/662, la decisión pasa a C2. Dos plantas de 478 (956 kW) NO cubren ni el caso favorable (1 012).
- **Motor/reductor en mi sala de máquinas**: caja del conjunto 2,5 × 1,10 × 1,45 m (x 6,5–9,0, |y| 0,55–1,65, z 0,62–2,07, eje 7,85°) [EST A3-25]. Largo: DI13 ≈ 1,7 m [NV] + reductor angular ≈ 0,8 m [NV] ≈ 2,5 m: justo. Alto: luz a cubierta sobre la caja 0,38–0,39 m ✓. Ancho: el casco en z 0,62 tiene semimanga 1,55–1,62 m < 1,65 de la caja: la esquina inferior externa de la caja **invade el forro 0,03–0,10 m**; sólo se salva porque el cárter es más angosto que el bloque (≈ 0,6–0,7 m ⇒ |y| ≤ 1,45) [NV: plano del fabricante]. **Peso**: 1,295 t/motor (F04) + reductor 0,25–0,45 t: el 2,958 t vigente cabe en la banda; acepto 2,59 t + [NV] como A4 (±0,3 t, ±1 % Δ). Incluir en la caja el reductor angular de 551 kW es [NV].
- Condición: C2 verifica η_o con diagrama de la hélice; el consumo/tanque se calcula con la potencia demandada, no la nominal (A4-66).

### A3-86 | A4-64/65 | β ±2° y ancho de cabina — **calculado por A3**
- **β ±2° (mid, 0,2–0,8 Lw; casco sin re-ajustar, orden de magnitud)** a Δ 36,6 t: β−2: T 0,963 m, KMt 4,805, GMt 2,968, R 41,8 kN, MCR 1 046 kW; β base (20° mid / 19,14° en CG): T 1,002 / 2,858 / 43,0 kN / 1 078; β+2: T 1,041 m, KMt 4,390, GMt 2,553, R 44,4 kN, MCR 1 111 kW. Efecto: ±3 % en R/MCR, ±0,04 m en T, GMt −0,31/+0,11 m; LCB ±0,001 Lw. No gobierna; menor β eleva la aceleración vertical (A3-54/56). Queda como decisión de diseño con sensibilidad declarada.
- **Cabina**: interior 3,00 m (y_int 1,50) = pasillo central 0,70 + 4 butacas × 0,45 + 2 × 0,25 m (butaca contra el costado); exterior 3,20 m; pasillo lateral de cubierta 1,37–1,40 m ≥ 0,70 (4.4) en x 7,5–12,1 m. **B mínimo por cabina + pasillos = 4,60 m ≪ 6,00 m**: la cabina cabe holgadamente y NO gobierna B; B lo fijan Lw/b 3–5 (4.3.1.3), la sala de máquinas (motores ±1,65, tanques |y| ≤ 3,20) y GMt. Escalera ESC_SM en el pasillo central 0,70 m: abertura de piso 0,70 (útil 0,60); pie entre motores deja 0,25 m a cada motor [A3-60]. La reclasificación de B como decisión de diseño se ratifica sobre estos hechos.

### A3-87 | A4-67 | Tabla de auditoría — estado: acordada con A4, con dos correcciones
(i) casco: rotular "valor de diseño 12,5 t, banda 10,9–14,3 t [EST P y omisiones]", no "extremo alto"; (ii) potencia: rating 551 kW [NV] por motor concreto. El resto de la tabla coincide con mi auditoría (B/D decisiones de diseño; sin regresión como dato).

### Para el Agente 4
Si se adopta 12,5 t: (1) masas: casco 12,5 t en x 8,97/z 1,35 (sin cambio de centro), margen 15 % proporcional; (2) arreglo: sin cambios de espacios; tanques sin cambio de tamaño (4 315 L), reserva 31 %; (3) regenerar `condiciones_carga` con Δ 34,49 t, T 0,975 m, LCG 8,215, KG 1,863, GMt 2,80; (4) motores: caja 2,5 × 1,10 × 1,45 m y eje 7,85° sin cambio; reserva de 0,03–0,10 m de interferencia del forro con la esquina inferior (cárter [NV]). Pedido a A2: planos DI13/D16MH + reductor (L, A, H, cárter, rating 551 kW), ISO 12215-5 (presiones de diseño y σ de 5083-H116 soldado).


---
# A3-88…90 – Cierre v10 (FINAL C0): revisión de A4-69…71 y choque motor–forro (Agente 3, 2026-12-05)
Reproducir: `cd calculos/agente3 && python3 c04_arreglo.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c04_valores_finales.py && python3 c06_cierre_v10_A3.py` (y `python3 c03_genera.py` para salida_c03). Sin commit ni push.

## A3-88 | A4-69 | Revisión del cierre v10 (casco 12,5 t, 2 × 551 kW) — estado: **acordada con A4**
Recalculado con `casco.py` y los centros de A3 (arreglo con la caja subida, A3-89; margen de rosca SUMA 15 %, rosca 28,694 t) en `c06_cierre_v10_A3.py` → `salida_c04/cierre_v10_A3.txt`:
| Magnitud | A3 | A4 (v10) | Dif. |
|---|---|---|---|
| Δ plena carga | 34,490 t | 34,489 t | 0,001 t |
| LCG | 8,231 m | 8,211 m | +0,020 m (centros de A3: motores/margen) |
| KG | 1,867 m | 1,864 m | +0,003 m |
| T(Lw/2) con asiento | **0,9696 m** | 0,969 m | 0,6 mm |
| T0 (quilla paralela, `calado_para_delta`) | **0,9750 m** | – | T0 − T(Lw/2) = 5,4 mm |
| Asiento | 0,195° (6,3 cm por popa) | 0,22° (7,4 cm) | LCG−LCB −0,84 % vs −0,95 % Lw |
| GMt sin / con asiento | 2,793 / 2,902 m | 2,787 / 2,919 m | −0,4 % / +0,6 % |
**Los 6 mm de T**: no son de pesos. Mi 0,975 de A3-84 es el calado a **quilla paralela** (T0, sin asiento) para Δ = 34,49 t; el 0,969 de A4 es T en Lw/2 **con** el asiento de equilibrio (Tpp+Tpr)/2. Como el LCF está a popa de Lw/2 (0,409 Lw), con asiento por popa T(Lw/2) < T0 en asiento × (Lw/2 − LCF) ≈ 5 mm. Con la misma definición difieren 0,6 mm. **Convención adoptada: T de diseño = T(Lw/2) con asiento = 0,969 m** (la de v9 y A4-33); T0 0,975 m solo como referencia hidrostática. Potencia, consumo y autonomía: reproducidos (c04_autonomia.py: 10,96 L/MN, 394 MN vs A4 10,97 / 393). Se ratifica la tabla C0 v10 de A4-69 (v1–v9 superadas); la diferencia de LCG (2 cm) no cambia ningún criterio (asiento ≤ 0,5° ✓).

## A3-89 | A4-70 | Choque motor–forro: caja motor-reductor subida 0,08 m — estado: **acordada con A4 (opción A)**, con una condición
Cambio aplicado (c04_arreglo.py: `LIFT_CAJA` 0,08, `DROP_ANG` 0,38): caja 2,5 × 1,10 × 1,45 m en x 6,5–9,0, |y| 0,55–1,65, **z 0,70–2,15** (antes 0,62–2,07); descenso del reductor angular 0,30 → 0,38 m [EST/NV].
Verificación (variantes corridas con la misma geometría; semimanga del casco a z 0,70 = 1,79 m, `motor_forro_v10.py` de A4 reproducido):
| Criterio | Antes (z 0,62) | Opción A (z 0,70, caída 0,38) | Alternativas (z 0,67) |
|---|---|---|---|
| Esquina inferior externa |y| 1,65 vs forro | interferencia 0,098 m | **huelgo 0,14 m** (≥ 0,05 soldadura/aislación) | 0,05 m (justo) |
| Carter (|y| 1,40) vs forro | 0,05 m | **0,13 m** | 0,10 m |
| Eje ε (3D / x-z) | 7,79° / 7,85° | **7,79° / 7,85° (igual)** | con caída 0,30: ε 8,4° (x-z; 0,05 m de subida) |
| ψ eje–flujo | 13,83° | **13,83°**; con caída 0,30: ≈ 14,3° (subida 0,05) a ≈ 14,7° (0,08, estimado) (−0,2 % ηo; ε ≤ 10° ✓) | 14,3° |
| Huelgo punta–casco (3D) | 0,181 m = 0,201 D | **0,181 m = 0,201 D (hub z 0,152 fijo)** ≥ 0,15 D ✓ | = |
| Salida del eje por el fondo | x 4,50 m | x 4,50 m | 4,35 m (con caída 0,30) |
| Luz tapa–cubierta / tapa–viga (viga 0,09) | 0,38 / **0,29 m** | 0,30 / **0,21 m** | 0,33 / 0,24 m |
| Pasillo central entre motores / pie ESC_SM | 1,10 m / 0,25 m a cada motor | **igual** (y no cambia); ESC_SM sin choques | igual |
| Extracción por partes (motor 1,70 m) | PASA | **PASA** (corrimiento a x 5,55 + izado vertical por el parche 2,2 × 1,3 m) | – |
| KG (arreglo A3) | – | +0,003 (A4 estima +0,007) m; GMt −0,007 m: sin efecto en la tabla v10 (±0,01) | – |
**Ratifico**: es la única solución que cumple el huelgo con holgura sin tocar y (pasillo central, 0,70 m), ε, ψ ni el huelgo de hélice. **Costo que hay que decir**: la luz tapa–viga baja de 0,29 a 0,21 m (< 0,30 m [EST] del fabricante para tapa de balancines/filtro; ya era marginal y figuraba "falta dato"): se resuelve por el parche de cubierta (retirar la cubierta sobre el motor), no con la tapa debajo de la viga. **Condiciones [NV]**: (i) descenso 0,38 m del reductor angular fuera del rango [EST] 0,20–0,30 m: si el fabricante da solo 0,30 m, ε sube a 8,7° (≤ 10° ✓, ψ +0,5°, −0,2 % ηo, absorbido por el +8,9 % de potencia); (ii) plano del cárter/colector (A2) para confirmar el huelgo real (el bloque es más angosto que la caja); (iii) si (A) fallara, la caja 0,05 + (C) cárter angosto queda de reserva (huelgo 0,05–0,10). No hay objeción; no hay posturas enfrentadas.

## A3-90 | Regeneración y estado de verificaciones (v10) — estado: acordada con A4 (A4 revisa KG +0,003/+0,007 m y la luz tapa–viga)
- Regenerados: `salida_c03/` (sin cambio de casco; solo DXF), `salida_c04/` (arreglo_general.json, mamparos_espacios.csv, evacuacion_c04.csv, croquis, resumen_c04.txt, verificaciones_c04.csv, condiciones_carga_c04_A3.csv, cierre_trim_c04.*, tanques_c04_A3.csv, autonomia_c04.*, **valores_finales_C0.md = v10**, `cierre_v10_A3.txt` nuevo).
- `condiciones_carga_c04_A3.csv` ahora en modo SUMA (rosca 28,694 t): Δ 34,490 / 34,066 / 30,816 t (plena / salida / llegada) con T 0,970 / 0,964 / 0,935 m.
- `verificaciones_c04.csv` (102 filas): **1 "no cumple"** = cobertura de hélice 0,42 D < 0,5 D (**C2**); **7 "falta dato" [NV]** (lado interior del motor junto a ESC_SM, motor–casco exterior, tapa–viga 0,21 m, extracción por partes con L motor [EST], chumacera intermedia, tuberías, cofferdam); el resto cumple.
- Puntos [NV] vigentes: rating 551 kW de un motor concreto, peso/descenso del reductor, cárter/colector, casco 12,5 t (ISO 12215-5/12216 en C3), η_o 0,55–0,65 (C2).

### Debate con Agente 4 (cierre v10)
A3 → A4: (1) ratifico A4-69/70/71 con A3-88/89; (2) T: convención T(Lw/2) con asiento = 0,969 m, T0 0,975 m solo hidrostático; (3) revisá KG +0,003…+0,007 por la subida de caja y la luz tapa–viga 0,21 m; (4) la caída 0,38 m es [NV]: ¿alcanzás una cifra del fabricante?. Estado: acordada (pendiente de tu revisión de A3-89 por protocolo).

### Para el Agente 5 (lista final de archivos, v10)
- `calculos/agente3/salida_c04/valores_finales_C0.md` (**tabla única v10**), `verificaciones_c04.csv`, `cierre_v10_A3.txt`, `condiciones_carga_c04_A3.csv`, `arreglo_general.json`, `croquis_arreglo_c04.png`, `resumen_c04.txt`, `mamparos_espacios.csv`, `evacuacion_c04.csv`, `tanques_c04_A3.csv`, `autonomia_c04.csv/.txt`, `cierre_trim_c04.txt/.json`.
- `calculos/agente3/salida_c03/` (planos de líneas, offsets, hidrostáticas, DXF); `calculos/agente4/cierre_v10/salida/` (cierre, condiciones, sensibilidades, motor_forro_v10).
- Texto: "La caja motor–reductor se eleva 0,08 m (base z 0,70 m) para librar el forro del fondo en V (huelgo 0,14 m en la esquina externa); el reductor angular desciende 0,38 m [NV] para mantener el eje a 7,8°; la luz tapa–viga queda en 0,21 m, resuelta con el parche de cubierta." Superadas v1–v9; mencionar [NV] y la cobertura de hélice (C2).


---
# C0.6 – PRUEBA DE CIRCULACIÓN (pedido de la alumna, 2026-12-05) – A3-91…A3-95
Script: `calculos/agente3/c06_circulacion.py` (no toca `c04_arreglo.py` ni el JSON v10; evalúa **v10 tal cual** y **v10 + ajustes AJ propuestos**). Salidas en `calculos/agente3/salida_c04/`: `circulacion_c06.csv` (rutas; columnas v10 y AJ), `circulacion_c06_evac.csv`, `circulacion_c06_R1_detalle.csv`, `circulacion_c06.txt`, figuras `circulacion_N0_cubierta.png`, `_N0_cabina.png`, `_N1_alojamiento.png`, `_N2_maquinas.png`, `_N3_panol.png`, `_N4_techo.png`, `_evacuacion.png`, y 25 filas `CIRC …` en `verificaciones_c04.csv` (total 126; el script las reemplaza si se vuelve a correr; si se regenera `c04_arreglo.py` hay que volver a correr c06).

## A3-91 | Método y criterios de la prueba de circulación — estado: propuesta (A4 revisa criterios)
- Mapa de ocupación 2D (celda 0,025 m) por nivel: N0 cubierta+cabina, N1 alojamiento E4, N2 E1/E2/E3, N3 pañol E5/E6, N4 techo. Obstáculos reales del JSON v10: 11 butacas, consola, mesada/heladera, toilette (inodoro, lavamanos), casillaje (paredes 0,10 m), puertas con hoja abatida, balsa (cuna), molinete, escala exterior, tanques TF/TAD/TAN/TAG, baterías, tableros, CO2, cajas de aceite, servos, motores, mamparos sin puerta, escalas (altura libre bajo la escalera), brazola S_TECHO, mástil, hongos.
- Persona = elipse orientada según el rumbo: P50 (hombros 0,50 × espesor 0,30; Ord. 4.6.2.4), P60 (0,60 × 0,35 con chaleco/equipo), CAM (camilla 0,60 × 2,00, solo rumbos 0/90). **Se admite paso de perfil** (hombros en la dirección de marcha, costo ×2,5): es lo que ocurre en la holgura de 0,40 m entre filas. Ruta = A* de 8 vecinos sobre el mapa erosionado. Ancho libre = rayo perpendicular a la ruta sobre el mapa sin erosionar; altura = raster de alturas (cielorraso 2,00; puertas 1,95; E4 2,00–2,15; E3 1,66; E2 1,48–1,57; E1 1,43; bajo escalera = peldaño − 0,10); giros = diámetro del mayor círculo libre en cada cambio de rumbo ≥ 60°.
- Criterios: pasillos cabina ≥ 0,70 m (= puertas, mín. 0,50; 4.6.2.4); holgura entre filas 0,40 m (4.6.2.1); cubierta ≥ 0,70 m (4.4.2.3); servicio ≥ 0,60 m [EST] (F11 HSC 4.7.13 por analogía, 600 mm en espacios sin dotación); altura ≥ 1,90 en puertas, 1,98 en cabina (4.6.2.8), E1–E3 agachado (justificado en A3-41); escalera: 45–75° = escala inclinada, 600 ≤ g+2h ≤ 660 mm (ISO 14122-3 cl. 5.1, analogía, F13). Velocidades [EST]: cabina 1,0 / cubierta 0,8 / escala inclinada 0,5 (baja) y 0,4 (sube) / escala vertical 0,3 m/s (como c04_evacuacion para cabina y cubierta).

## A3-92 | Resultados por ruta (P60 gobierna; v10 → con AJ) — estado: propuesta
| Ruta | Ancho mín. (m) | Altura mín. | v10 | con AJ |
|---|---|---|---|---|
| R1 embarco proa/popa (4 puntos, 8 prácticos, butacas ocupadas) → puerta → butaca | 0,41 (holgura de 0,40 m de las butacas exteriores de fila 1, de perfil; pasillos 0,70) | 1,95 (puerta) | CUMPLE (L ≈ 9,8 m, ≈ 12 s) | igual |
| R2 tripulantes puesto ↔ cubierta (T1, T2, T3; ida y vuelta) | 0,70 | 1,95 | CUMPLE (10–11,5 m) | igual |
| R3 cubierta ↔ cabina por puertas (no hay escalera exterior: salto de umbral 0,494 / 0,484 m en 1 paso; agarraderas) | 0,72 | 1,95 | CUMPLE el umbral ≥ 0,45 (4.5), pero 1 paso de 0,49 m ≫ contrahuella ergonómica 0,15–0,25 m: riesgo (observación) | igual |
| R4 cabina ↔ alojamiento (ESC_ALOJ 59,3°; 11 × 0,235 m; g 0,14; g+2h 0,611; ancho 0,60; rellano 0,26 m) | 0,60 escala; 0,41 gap | 2,00 | CUMPLE; escala inclinada (no escalera); cabeceras alcanzables | igual; franjas junto a la escalera 0,35 m (E) / 0,15 m (B): cucheta B solo por la cabecera; salto 0,74 m piso→colchón |
| R5 butaca → toilette / cocina sin levantar a nadie | 0,41 (gap) – 0,70 | 1,95 | cocina CUMPLE; toilette: ingreso OK pero frente libre al inodoro 0,42 m < 0,50 (no rota el cuerpo) → NO CUMPLE | AJ_WC: inodoro a y −1,22 y tabique a y −0,40 → frente 0,54 m: CUMPLE (círculo libre interior 0,60 m < 0,90) |
| R6a cabina → E3 por ESC_SM (51,3°; 10 × 0,225; g+2h 0,63) | 0,80 | 1,66 (agachado) | CUMPLE | igual |
| R6b popa → E3 por ESC_E3 (6 peldaños) | 1,11 | 1,66 | CUMPLE | igual |
| R6c inspección E3 | pasillo 1,10; reductor/brida/prensaestopas 0,85–0,88 | 1,66 | NO CUMPLE 4/10: **sin acceso al frente de ambos motores** (escalera ESC_SM sobre el pasillo + 0,25 m laterales) **ni a la cara exterior** (piso 0,13 m): no hay recorrido perimetral | igual (**abierto**, ver A3-94) |
| R6d inspección E2 | v10: 0,36 / 0,49 m | 1,48 | **NO CUMPLE 5/9**: bocas de hombre de TF_E/TF_B, prensaestopas BH2 y baterías **inalcanzables** (huecos TAB–BH1 0,30 m, TAB–TAC 0,35, BAT–BH2 0,30, escala ESC_AUX de 0,50 m en el pasillo central de 0,80 m) | AJ_E2 → 0,64 m: CUMPLE 9/9 |
| R6e inspección E1 | 0,57 (servo B) / 0,60 (E) | 1,43 | marginal (0,57 < 0,60 [EST]); E1 solo en puerto | igual (aceptado, ver A3-94) |
| R7 pasillos laterales proa→popa, ambas bandas | 1,19 (min. en x 10,0, hoja de puerta abatida 180°) | – | CUMPLE (≥ 0,70); con la hoja a 90° quedarían 0,53 m → retén obligatorio | igual |
| R7b área de embarco popa (x 1–7) / proa (x 13,5–19) / puesto de reunión | franja libre continua 3,18 / 1,95 m; reunión libre 99,9 % de 3,90 m² | – | CUMPLE | igual |
| R9 tripulación con mar (T3 a molinete, T2 a popa) | 0,70 (= 0,50 + 2 × 0,10 de balanceo) | 1,95 | CUMPLE; interior sin asidero continuo | AJ_ASIDEROS (propuesta) |
| R10a pañol E5 por ESC_PP | v10: la escala cae **dentro de la caja de estiba PANOL_E5** (y −1…1) | 1,53 | NO CUMPLE | AJ_PANOL: 0,62 m CUMPLE |
| R10b fondeo/amarre en proa (molinete) | 1,21 (0,88 a cada lado del molinete) | – | CUMPLE | igual |
| R10c caja de cadenas E6 | **no hay acceso** (BH5 sin aberturas bajo cubierta) | – | NO CUMPLE | AJ_CADENAS: escotilla enrasada 0,60 × 0,60 en x 18,35–18,95: CUMPLE |
| R10d techo por ESC_TECHO_EXT | v10: techo empieza en x 7,80, la escala termina en x 7,50: salto 0,30 m | – | NO CUMPLE | AJ_TECHO: techo desde x 7,50: CUMPLE |
| R10e techo: S_TECHO y mástil | mástil D 0,30 en x 8,70 **solapa** la brazola (x 8,75–9,45) | – | NO CUMPLE | AJ_MAST: mástil a x 8,30 (0,30 m libres): CUMPLE |
Giros (R1–R5, P60): 104 giros, D libre mín. 0,50 m, máx. 1,59 m; 35 con D < 0,90 m (pasillo central 0,70 m = puertas: los giros se hacen en el vestíbulo de popa 0,90 m, el pasillo transversal 0,71 m o de perfil) → "falta dato / observación": 0,90 m solo se cumple en vestíbulo y cubierta.
Camilla 0,60 × 2,00 (A* con rectángulo, rumbos 0/90; prueba ad hoc, no incluida en el CSV): pasa en línea recta por el pasillo central hacia S_POP (4,3 m) y por la cubierta de popa a lo largo de la banda (7,6 m); **no** sale por las puertas laterales (giro de 2,0 m en corredor de ≈ 1,2 m) ni encuentra ruta de la banda a la cubierta de proa; alojamiento: no hay forma de subir una camilla por ESC_ALOJ (59°) ni por ESC_EMERG (vertical) → izado/arrastre con cabo [NV, procedimiento C4]. Evacuación asistida: solo por S_POP.

## A3-93 | Ajustes de circulación propuestos (AJ) — estado: **propuesta**; los que mueven equipos/pesos/centros requieren revisión de A4
| ID | Cambio mínimo | Peso / centro | Ratifica |
|---|---|---|---|
| AJ_E2 | TAB x 2,30–3,20 → 2,65–3,55 (y +0,10); CO2 x +0,15 (2,75–3,55); ESC_AUX (escotilla 0,70 × 0,70 + escala) de x 4,35 → 5,30 (contra BH2, hueco x 4,75–5,45, hoja a 0,10 m de ESC_E3). Abre el hueco BH1–TAB de 0,30 → 0,65 m, deja el pasillo central libre y el corredor TAB–tanque en 0,62 m | movimientos de 0,10–0,95 m de equipos de E2: centros de TAB/CO2 y escotilla; **A4 recalcula** | A4 |
| AJ_PANOL | PANOL_E5 en 2 módulos laterales (|y| 0,45–1,00) con pasillo central 0,90 m y pozo 0,90 × 0,60 bajo ESC_PP | misma masa, simétrico: sin efecto | A4 (informativo) |
| AJ_CADENAS | escotilla enrasada 0,60 × 0,60, x 18,35–18,95, sobre la caja de cadenas (+0,02 t [EST]) | despreciable | A4 (informativo) |
| AJ_TECHO | techo (cubierta de señales) desde x 7,50 (antes 7,80): +0,3 × 3,2 m² ≈ +0,02 t [EST] | despreciable | A4 (informativo) |
| AJ_MAST | mástil abatible de x 8,70 → 8,30 (libre 0,30 m a la brazola de S_TECHO) | 0,4 m × masa del mástil/antenas [EST]; **A4 cuantifica** | A4 |
| AJ_WC | inodoro y = −1,15 → −1,22; tabique del toilette y −0,45 → −0,40 (pasillo central ±0,35 intacto; vestíbulo 0,85/0,90 m) | trivial | A3 (sencilla) |
| AJ_HELADERA | heladera x 8,03–8,53 → 8,00–8,50 (no invadir la butaca P4, solapaba 0,03 m) | trivial | A3 (sencilla) |
| AJ_ASIDEROS | asidero longitudinal en cielorraso sobre el pasillo central + asas en respaldos y pasamanos continuo en el casillaje (z 1,0–1,2) | < 0,02 t | A4 (informativo) |
| AJ_ALOJ (observación) | peldaño abatible 0,30 m en el faldón de las cuchetas (salto 0,74 m) | < 0,01 t | A4 (informativo) |
No se modificó `c04_arreglo.py` ni el JSON: al ratificar A4 se incorporan en v11 (c04_arreglo.py) y se regeneran todos los productos.

## A3-94 | Hallazgos abiertos (sin solución mínima) — estado: propuesta / a decidir con A4
1. **Frente y cara exterior de los motores (E3)**: ESC_SM (y ±0,30) sobre el pasillo de 1,10 m deja 0,25 m a cada lado; el frente (x 9,0–10,0) queda bajo la escalera. Cara exterior: piso de 0,13 m. Opciones: (a) escala ESC_SM abatible/peldaños desmontables para servicio en puerto; (b) aceptar atención por 3 caras si el fabricante da el lado de servicio en crujía (A4-60.1b, [NV]); (c) estrechar la escala a 0,50 m (franjas 0,30 m: sigue < 0,60). **Pido a A4 que decida (a)/(b)** con datos del fabricante.
2. **E1 servo B**: 0,57 m < 0,60 [EST]; E1 solo en puerto: se acepta como marginal (corrimiento de 0,05 m de ESC_POP lo resolvería, no hace falta ahora).
3. **Cuchetas**: la escalera descentrada (y −0,10) deja franjas de 0,35 / 0,15 m; salto de 0,74 m. Entrada por cabecera. Propuesta AJ_ALOJ. 
4. **Cocina**: frente libre a la mesada 0,30 m (x 8,20–8,50): se trabaja de costado desde el vestíbulo; no hay solución sin mover las butacas P3/P4 (pierden 0,10 m de paso): se deja como observación.
5. **Salto de 0,49 m en puertas** (R3): norma pide umbral ≥ 0,45 (4.5) y prohíbe escalones en cubierta (4.4.2.1): no hay alternativa que cumpla ambas; se mantiene con agarraderas.
6. **Salida del techo**: S_TECHO se abre sobre el pasillo central; su escala rebatible cierra el pasillo si se despliega (solo emergencia).

## A3-95 | R8 Evacuación con A* real (cabina + 2 durmientes + maquinista) — estado: propuesta
Mismos parámetros que `c04_evacuacion.py` (PAR central/pesimista/bloqueos). Longitudes por A* (P60; ventanas P50 y P60 pasan: 0,60 = hombros con chaleco, justo). Durmientes: t_reacción +60 s [EST]; escape por ESC_EMERG (escala vertical 2,23 m, 0,3 m/s + 5 s de tapa) o ESC_ALOJ + puerta (el mejor).
| Escenario | T máx. (s) | quién | solo cabina (s) | margen a 180 s |
|---|---|---|---|---|
| central | 120,6 | CU_E | 69,6 | 59 |
| pesimista | 161,8 | CU_E | 121,8 | 18 |
| pesimista, bloqueo popa | 161,8 | CU_E | 122,6 | 18 |
| pesimista, bloqueo lateral babor / estribor | 161,8 | CU_E | 121,8 | 18 |
Todos ≤ 180 s (4.6.2.11); la balsa (cuna x 14,6–16,0) se alcanza 3–11 s antes que el puesto de reunión (t_balsa en el CSV). El margen lo gobiernan los durmientes (hipótesis [EST], el Agregado 4 prueba con personas sentadas); sin ellos el máximo es 123 s. Las butacas exteriores de fila 1 (P1, P4) salen por la holgura de 0,40 m: no se modela el cruce con P2/P3 aún sentados (se asume que salen primero los interiores); por eso P1 es el último de la cabina (69,6 s).

## Pedidos al Agente 2
(1) Texto de ISO 14122-3 (ángulos de escalera/escala inclinada y ancho mínimo), ISO 15085, y ficha HSC/SOLAS de ancho de pasillos de servicio en cámaras de máquinas; (2) dimensiones recomendadas del compartimento de retrete en embarcaciones menores (frente libre, giro); (3) manual de servicio del motor (lado de servicio, frente) para A3-94.1.

## Debate con Agente 4 (circulación)
A3 → A4: (1) revisá AJ_E2 (mueve TAB, CO2 y ESC_AUX: centros del E2) y AJ_MAST (centro del mástil), y confirmá que el pasillo TAB–tanque de 0,62 m y los 0,65 m BH1–TAB no afectan tu A4-60 (bocas de hombre BH_TF a x 3,8: ahora alcanzables con 0,64 m); (2) decidí A3-94.1 (frente de motor): (a) escala abatible o (b) aceptar con dato del fabricante; (3) ¿aceptás el escenario de durmientes (+60 s) como hipótesis de C4? (4) recalculá el efecto en KG/LCG de los AJ (esperado < 0,005 m). Estado: **propuesta, pendiente de ratificación de A4**. Si no hay acuerdo en dos rondas se registran posturas y se eleva a la alumna.

## Para el Agente 5 (plano de circulación a dibujar)
Un plano por nivel, escala 1:50 (cubierta y cabina en 1:25 en detalle), con las rutas como flechas gruesas y el ancho libre mínimo rotulado; usar `salida_c04/circulacion_*.png` como base y `circulacion_c06.csv` como tabla (columnas: ruta, nivel, L, ancho mín. v10/AJ, altura, cumple).
- **N0 cubierta**: pasillos laterales ambas bandas de proa a popa (flecha doble, **1,19 m**, mín. en x 10,0 por la hoja de puerta abatida 180°, 0,06 m); áreas de embarco popa (x 1–7) y proa (x 13,5–19) (≥ 3,18 / 1,95 m); puesto de reunión (x 14–16, y −2,35…−0,40, 3,9 m²); rutas de tripulación (T3 proa, T2 popa) y a molinete (0,88 m a cada lado); escotilla de cadenas (AJ), ESC_PP, ESC_E3, ESC_AUX (x 5,30 AJ), ESC_EMERG; saltos de umbral 0,484 / 0,494 m con agarraderas en S_POP, S_LAT_E/B.
- **N0 cabina**: pasillo central 0,70 m (flecha), vestíbulo 0,90 m, pasillo transversal 0,71 m, holgura de 0,40 m de las butacas exteriores de fila 1 (cota "0,40, paso de perfil"), rutas de las 8 butacas desde S_POP y S_LAT, toilette y cocina, tapas ESC_SM (x 7,95–9,95) y ESC_ALOJ (x 10,40–12,00), ventanas de escape, giros (círculos de 0,90 m en vestíbulo y cubierta).
- **N1 alojamiento (z 0,36)**: ESC_ALOJ (59,3°), pie x 11,94, pasillo 1,10 m, franjas 0,35/0,15 m, cabeceras de cuchetas, ESC_EMERG a x 13,8, altura libre 2,00 m, peldaño abatible AJ_ALOJ.
- **N2 popa (E1/E2/E3)**: recorridos de inspección (flechas), pasillo E3 1,10 m, ESC_SM/ESC_E3, ESC_AUX/ESC_AUX2, corredores de E2 0,62–0,72 m (AJ_E2), **zonas sin acceso en rojo** (frente y cara exterior de motores), alturas 1,66 / 1,48 / 1,43 m.
- **N3 proa**: pañol E5 con pasillo 0,90 m y pozo bajo ESC_PP (AJ_PANOL), caja de cadenas con su escotilla de cubierta.
- **N4 techo**: escala exterior, S_TECHO, mástil a x 8,30 (AJ_MAST), techo desde x 7,50 (AJ_TECHO).
- **Evacuación**: `circulacion_evacuacion.png` (cabina → salidas → puesto de reunión y balsa) con tiempos de `circulacion_c06_evac.csv`.
Marcar "propuesta (AJ) hasta ratificación de A4"; v10 sigue vigente en todo lo demás. Sin commit ni push.

---
# C0.6b – CORRECCIONES DE CIRCULACIÓN v11 (pedido de la alumna, 2026-12-05) – A3-96…A3-99 (estado: **propuesta**, A4 ratifica)
Código: `calculos/agente3/c04_arreglo.py` (v11, JSON regenerado), `c06_circulacion.py` (evalúa el JSON; base v10 en `salida_c04/circulacion_c06_v10_base.csv`), `c06_efecto_masas.py`. Salidas: `salida_c04/circulacion_c06.csv` (col. `clase`, `estado_v11`), `circulacion_*.png`, `verificaciones_c04.csv` (128 filas), `efecto_masas_circulacion_A3-96.txt`.

## Debate con Agente 7 (conciliación)
Coinciden A3 y A7 en butacas exteriores, tapas abiertas, rellano, frente de motores, paneles TAN/TAG/TAD, E2 estribor, cocina. Diferencias: (a) A7 mide 0,28/0,31 m en la franja exterior del motor (yo 0,13 m): adopto "<0,50 en ambos", no es ruta necesaria. (b) A7 solo ve cuello de 0,40 m en butacas; yo agrego que P5/P8 entran por delante (pasillo 0,71). (c) Solo A3: caja de cadenas, escala del pañol E5, techo/mástil, WC, servo B. (d) Rellano: A7 0,48 m; v11 da 0,60 m de rellano, pero el cuello de esquina butaca-abertura (0,42–0,50 m) persiste → traba mutua de tapas. Recalculé (A*, celda 0,025 m) y coincido con A7 en ancho 0,70 de pasillo y 1,95 de puerta.

## A3-96 | Cambios geométricos v11 (propuesta)
1. Fila 1 de butacas 0,10 m a popa (XR1 = 8,40; fila 2 fija): huelgo 0,50 m (P1/P4 entran con 0,51 m). Butaca 450×620 y pasillo 0,70 intactos.
2. Vestíbulo 0,85 m: toilette tabique y −0,40, inodoro y −1,22 (frente 0,54 m), lavamanos x 8,20; cocina en L sin solapes (anafe 7,60–8,10×0,45–1,00; pileta; heladera 45 L [EST] 8,00–8,40).
3. ESC_ALOJ 0,15 m a proa (abertura 10,55–12,15; pie 12,09): rellano compartido con ESC_SM 0,60 m. Peldaño abatible 0,30 m en cabeceras de cuchetas.
4. ESC_SM rebatible hacia proa contra el trunk (modo servicio en puerto) → frente de motores con 1,04–1,11 m; en navegación bajada y trabada (2.ª salida de E3).
5. E2: TAB x 2,64–3,54 / y 0,65–1,25; CO2 +0,10; ESC_AUX a x 5,30 (abertura 4,80–5,50). Bocas de hombre y baterías alcanzables (0,61–0,64 m). ESC_POP a x 1,20 (servo B 0,70 m).
6. Pañol E5 en 3 módulos con pozo bajo ESC_PP (0,62 m); escotilla ESC_CAD 0,60×0,60 (x 18,35–18,95) a la caja de cadenas; techo desde x 7,50; mástil a x 8,30.
7. TAN y TAG intercambiados (TAN 11,2–12,2; TAG 10,3–11,2); bocas en el extremo de proa de la cara de pasillo (A4-62 se mantiene: boca en cara de pasillo).

## A3-97 | Resultado (79 rutas): todas cumplen salvo 9 filas aceptadas con justificación
Operación frecuente (R1–R5, R7, R9, R10b, R11a-S_POP, R12 cabeceras): cumplen. Mantenimiento ocasional (R6c–e, R10a/c/d/e, R11b, R12 TAD/TAN): cumplen con ≥0,60 m. Evacuación c06: 120/162 s (≤180); c04_evacuacion: 71/123 s. Sin pérdida de cumplimientos previos (diff de verificaciones vs HEAD: solo cambian valores).
Sin solución mínima (aceptadas): (i) cara exterior de motores (0,13–0,31 m): no es ruta necesaria, [NV manual]; alternativa: ninguna mínima. (ii) R11c ambas tapas abiertas a la vez: cuello 0,42 m → traba mutua; alternativa: correr ESC_ALOJ ≥0,30 m (choca con consola) o chaflanar tapa. (iii) R11a desde S_LAT_E/B (0,42–0,50): ingresar por S_POP. (iv) TAG: franja 0,15 m; alternativa: TAG a estribor o escala 0,50 m. Con ESC_SM abierta la cabina queda partida: tapa solo sin pasajeros (traba + cartel). Salto 0,49 m de puertas: se mantiene; alternativa: estribo abatible 0,25 m.

## A3-98 | Para el Agente 4 (revisar y ratificar)
Δmasa +0,077 t [EST], LCG +0,010 m, KG +0,0035 m (`efecto_masas_circulacion_A3-96.txt`). Centros que cambian: mástil (x 8,70→8,30), TAB (+0,34 m), CO2 (+0,10), ESC_AUX (+0,95), ESC_ALOJ (+0,15), butacas P1–P4 y prácticos (−0,10), cocina/toilette (≤0,10), TAN↔TAG (±0,95; líquidos), pañol E5 (módulos), ESC_CAD +0,02 t, techo +0,02 t, peldaños +0,012 t, asideros +0,02 t, herraje ESC_SM +0,01 t. Baterías no se mueven. Pido: reemplazar mis masas [EST], confirmar volúmenes TAN (1,0 m) y TAG (0,9 m).

## A3-99 | Para el Agente 5 (plano de circulación)
Un plano por nivel con `circulacion_N0_cubierta/_N0_cabina/_N1_alojamiento/_N2_maquinas/_N3_panol/_N4_techo/_evacuacion.png` y `circulacion_c06.csv`. Cotas de ancho libre: pasillo lateral 1,19; pasillo central 0,70; huelgo 0,50 (P1/P4); transversal 0,71; rellano 0,60; E3 pasillo 1,10 (servicio, ESC_SM rebatida); E2 corredores 0,61–0,64; pañol 0,62; franjas E4 0,35/0,15. Rutas: flechas por clase (operación frecuente / mantenimiento ocasional / emergencia); N2 en dos paneles (navegación / servicio); marcar en rojo cara exterior de motores y bolsillo TAG; escalas humanas (P50 0,50×0,30; P60 0,60×0,35; camilla 0,60×2,00). Sin commit ni push.


---
# C0.6c – CIERRE FINAL v11/v12 (última pasada, respuesta a A7 y a A4-73; 2026-12-05) – A3-100…A3-103
Código: `calculos/agente3/c04_arreglo.py` (cambios mínimos, marcados "A3-100"), `c06_circulacion.py` (texto R11a), `c06_efecto_masas.py` (base v10 corregida: 34,489 t / 8,211 / 1,871, A4-73b), `c06_cierre_v12.py` (nuevo), `c04_cierre_trim.py` (rosca 28,782 t), `c04_autonomia.py` y `c04_valores_finales.py` (leen `calculos/agente4/cierre_v11/salida/cierre_v11.txt`). Reproducir: `cd calculos/agente3 && python3 c04_arreglo.py && python3 c06_circulacion.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c04_valores_finales.py && python3 c06_efecto_masas.py && python3 c06_cierre_v12.py`. Sin commit ni push.

## A3-100 | Resolución de los abiertos de A7 (CI03, CI06, CI09, CI14, CI24) y de A4-73 — estado: acordada con Agente 4 (A4-72/73 ratifican A3-96…98 con estas condiciones; A4 incorpora los cambios de masa de A3-102 en C3)
| ID | Decisión | Fundamento / cifras |
|---|---|---|
| CI03 salto 0,49 m | **Se mantiene (un solo paso), con justificación**; sin peldaño ni estribo. | El umbral lo fija Ord. 4.5 (≥ 450 mm; A3-26: 0,495/0,492 m, margen 42–45 mm); un peldaño exterior sería un obstáculo en la cubierta de embarco (4.4.2.1) y uno interior cerraría el pasillo transversal de 0,71 m. Mitigación ya adoptada: 2 agarraderas verticales de 0,40 m por lado de cada puerta y antideslizante (4.4.2.2). Alternativa (estribo abatible de 0,25 m con retén, sin saliente en navegación) queda como opción para C3/A6 si la alumna lo pide; no se incorpora (peso y mecanismo [NV]). A7: coincide numéricamente (0,495/0,492). |
| CI06 tapa ESC_SM | **Control administrativo + traba mecánica, declarado como condición de uso.** Campo `condicion_de_uso` en `arreglo_general.json` (ESC_SM) y fila "traba mecánica mutua…" en `verificaciones_c04.csv` (estado [NV: herraje]). | Tapa abierta solo en puerto y SIN pasajeros en cabina (con ella abierta S_POP→cabina solo por 0,08–0,29 m, coincide con A7); traba mutua con ESC_ALOJ; cartel; cerrada y trabada en navegación. Geométricamente no hay solución mínima (abertura 0,70 × 2,00 m en el pasillo de 0,70 m); pasarela lateral exigiría ensanchar la cabina. Va a la memoria y al plano (A5) y a A6 como condición de uso. |
| CI09 margen de cabeza | **Cambio: borde de proa del piso de ESC_ALOJ 12,15 → 12,20 m** (a ras de la consola, x 12,2; tapa +0,05 m). | Margen del centro de la cabeza (cuerpo inclinado 0,30 m hacia el pie): 0,142 → 0,191 m. Diferencia con A7 (0,010 m): A7 modela el cuerpo ±0,15 m centrado en el peldaño, yo el centro de la cabeza con inclinación 0,30 m (conservadora hacia el pie). Con cabeza de semiancho 0,12 m (casco): 0,02 → 0,07 m; con el modelo de A7 ≈ 0,04–0,06 m (>0). No se amplía más: la consola limita. ESC_SM queda en 0,144 m (descenso hacia popa; ampliar a 7,85 reduciría el vestíbulo; es escala de servicio/escape de E3). Fila "ESC_ALOJ: margen de cabeza (modelos de cuerpo)" en verificaciones. |
| CI14 antepecho ventanas | **Asa tubular exterior inox 0,60 m a cada lado del marco (1,00–1,60 m sobre cubierta) + estribo empotrado en el casillaje (hueco 0,30 × 0,15 × 0,10 m, sin saliente) a 0,45 m**; la ventana es la 3.ª vía, no la normativa. +0,012 t [EST] (campo `ayudas_salida` en `salidas`). | Antepecho 0,40 m sobre piso de cabina; 0,89 m sobre cubierta exterior. El estribo empotrado no es obstáculo de circulación (4.4.2.1) porque no sobresale. |
| CI24 R11a S_LAT_E 0,50 vs A7 0,418 | **Definición, no geometría; adopto 0,42 m.** Texto actualizado en `circulacion_c06.csv`. | Cuello = esquina butaca P6/P7 (x 10,14) — borde de abertura (x 10,55, y 0,25): distancia esquina–esquina 0,41–0,42 m (A7 0,418 ✓). Yo medía el rayo perpendicular a la ruta (0,50/0,47). Es ruta de ocasión; se ingresa al alojamiento por S_POP (0,70). Sigue "aceptada". |
| CI20 BH2 0,52 vs 0,64 | **Definición (artefacto del punto de destino), sin cambio de geometría.** | Reproduje el script de A7 sobre copia: con destino a 0,25 m de BH2 (5,25; 1,5) da 0,52 m porque el destino mismo tiene radio libre 0,26 m (pared de BH2 a 0,25 m); con destino a 0,40–0,55 m de la pared (4,95; 1,5) o (5,10; 1,55) da 0,64 m = mi cuello TAB–BH1 (2,64 − 2,00). El cuello es 0,64 m en ambos; la ruta cumple ≥ 0,60. Mover TAB (x0 2,70/2,60) no cambia el 0,52 de A7 (verificado). |
| CI16 frente de motores 0,75 vs 1,04/1,11 | **Definición, ambas ≥ 0,60; adopto 0,75 m como valor de proyecto.** | A7 usa el círculo inscripto en el giro entre la esquina del motor (9,00; 0,55) y la esquina de la escala rebatida (9,70; 0,35): distancia 0,728 m ≈ 0,75 (A7 0,752 ✓). Yo medía el ancho perpendicular del frente (1,00 m entre motor/BH3 menos huellas) con elipse de persona (P50 0,50 × 0,30) que gira. Para una persona real el paso es posible (elipse); con círculo de 0,75 m también cumple ≥ 0,60. |
| A4-73a TAB–ACEITE_SUCIO 0,01 m | **TAB x 2,64–3,45 m (fondo 0,81 m; antes 3,54)** → 0,10 m a TAC_S (x 3,55). | ≥ 0,05 m (calor/cables/acceso). El huelgo TAB–BH1 queda en 0,64 m (se descarta correr x0, que lo reduciría). Efecto en masa nulo; centro −0,045 m (A3-102). Fila en verificaciones. |
| A4 TAN 120 L útiles | **TAN de 0,85 m de largo en x 11,35–12,20 m** (zona A3 11,2–12,2 permite hasta 1,0 m). | Pegado al extremo de proa para que la boca BOCA_TAN (x 11,80–12,20, cara de pasillo) quede sobre la cara del tanque; deja 0,25 m al TAG (x 10,3–11,1). Cambio en LCG de TAN +0,175 m (< 0,03 m × 0,12 t, A3-102). A4 lo asienta en `layout_A4.py` (C1). |

## A3-101 | Estado final de verificaciones y circulación (v11 + A3-100) — estado: acordada con Agente 4
- `verificaciones_c04.csv`: **131 filas**; 1 "no cumple" (cobertura de hélice 0,38–0,42 D < 0,5 D: **C2**), 12 "falta dato" [NV] (los 11 de v11 + la traba mecánica de tapas), el resto cumple (118). `circulacion_c06.csv`: 79 rutas × persona, 70 CUMPLE, 9 "NO CUMPLE – aceptada" (cara exterior de motores E/B, R11a S_LAT_E/B P50/P60, R11c, BOCA_TAG), idénticas a v11 en cifras. Evacuación sin cambio: 120/162 s (≤ 180 s); `c04_evacuacion`: 71/123 s.
- Tabla única vigente `salida_c04/valores_finales_C0.md` = **v11 de A4 (A4-72)**: Δ 34,58 / 34,15 / 30,91 t, T 0,970 m, rosca 28,78 t, LCG 8,220 m, KG 1,874 m, GMt 2,78 m (2,66 llegada; 2,50 con asiento), 2 × 551 kW, 4 315 L (reserva 30,7 %, 392 MN / 327 MN con reserva), asiento 7,0 cm. v10 y anteriores superadas. Mi `cierre_trim_c04.txt` (cierre propio con la rosca 28,782 t) es solo contraste: LCG 8,233 m vs 8,220 (A4), KG 1,867 vs 1,874 (diferencia por centros de rosca del JSON; no modifica ninguna decisión; prima A4).
- `autonomia_c04.csv/.txt` y `tanques_c04_A3.csv` regenerados con v11 (TAN 11,2–12,0 / TAG 10,3–11,1 de A4; el CSV no refleja aún el largo 0,85 m de TAN de A3-100, ver A3-102).

## A3-102 | Efecto de los cambios A3-100 en masas y centros — para A4 (revisa y ratifica; no relevante)
`salida_c04/cierre_v12_A3.txt` (script `c06_cierre_v12.py`), respecto de la tabla v11 de A4: Δ **+0,014 t (0,040 %)**, LCG **+0,002 m (+0,009 % Lw)**, KG **+0,0006 m**, T **+0,0002 m**, GMt −0,0006 m: **no modifica masas/centros de forma relevante** (no cambia potencia, tanques ni la tabla v11 a los decimales publicados). Lista para A4 (C3): (1) TAB: centro x 3,090 → 3,045 m (150 kg [EST], 0,81 × 0,60 m, z 0,90–1,80); (2) TAN: x 11,35–12,20 m, largo 0,85 m, centro 11,60 → 11,775 m (≈ 0,118 t de líquido); (3) +0,012 t [EST] de asas y estribos de las ventanas de escape en x 11,8, z 3,40 m (con margen 15 %: +0,014 t); (4) ESC_ALOJ: tapa +0,05 m de largo (≈ +0,0005 t, despreciable, no contada). Además A4-73b: `c06_efecto_masas.py` actualizado a la base v10 corregida (34,489 t / 8,211 m / 1,871 m): total de los 16 ajustes +0,089 t sin margen (15 de A3-98 +0,077 t y el nuevo +0,012 t), LCG +0,011 m, KG +0,0039 m (A4 con margen: +0,102 t; revisar).

## A3-103 | Para el Agente 5 (archivos finales y plano de circulación a dibujar; v11 + A3-100) — estado: acordada con Agente 4
- **Archivos finales** (`calculos/agente3/salida_c04/`): `valores_finales_C0.md` (**tabla única v11**), `verificaciones_c04.csv` (131), `circulacion_c06.csv`, `circulacion_c06_evac.csv`, `circulacion_c06_R1_detalle.csv`, `circulacion_c06.txt`, `arreglo_general.json` (con `condicion_de_uso` de ESC_SM y `ayudas_salida` de ventanas), `croquis_arreglo_c04.png`, `resumen_c04.txt`, `mamparos_espacios.csv`, `evacuacion_c04.csv`, `tanques_c04_A3.csv`, `condiciones_carga_c04_A3.csv`, `autonomia_c04.csv/.txt`, `cierre_trim_c04.txt/.json`, `cierre_v12_A3.txt`, `efecto_masas_circulacion_A3-96.txt`; `calculos/agente3/salida_c03/` (líneas, offsets, hidrostáticas, DXF) y `calculos/agente4/cierre_v11/salida/` (cierre, condiciones, sensibilidades). Superado: `cierre_v10_A3.txt`, `circulacion_c06_v10_base.csv` (línea base histórica).
- **Plano de circulación a dibujar** (una lámina por nivel, con las figuras `circulacion_N0_cubierta.png`, `_N0_cabina.png`, `_N1_alojamiento.png`, `_N2_maquinas.png`, `_N3_panol.png`, `_N4_techo.png`, `_evacuacion.png` como base y `circulacion_c06.csv` como tabla de cotas): **N0 cubierta** pasillo lateral 1,19 m (A7 1,24), rutas de embarco popa/proa → S_POP/S_LAT, puesto de reunión; umbral 0,49 m con 2 agarraderas por lado; **N0 cabina** pasillo central 0,70 m, huelgo entre filas 0,50 m, transversal 0,71 m, rellano 0,60 m, abertura de ESC_ALOJ x 10,55–12,20, ESC_SM x 7,95–9,95, vestíbulo 0,85 m con toilette (inodoro frente 0,54 m) y cocina en L, ventanas de escape con asa y estribo exteriores, leyenda: "ESC_SM abierta solo sin pasajeros; nunca ambas tapas a la vez"; **N1 alojamiento** pasillo 1,10 m, franjas junto a la escala 0,35 m (E) / 0,15 m (B), BOCA_TAD/TAN/TAG con puntos de servicio, TAN 0,85 m (x 11,35–12,20), marcar en rojo el bolsillo TAG; **N2 máquinas** dos paneles (navegación / servicio con ESC_SM rebatida): pasillo E3 1,10 m, frente de motores 0,75 m (círculo) / 1,04–1,11 m (ancho), E2 corredores 0,61–0,64 m, TAB x 2,64–3,45 con 0,10 m a TAC_S; marcar en rojo la cara exterior de los motores; **N3 pañol** pozo 0,62 m, ESC_CAD; **N4 techo** S_TECHO, mástil x 8,30. Escalas humanas: P50 0,50 × 0,30; P60 0,60 × 0,35; camilla 0,60 × 2,00. Flechas por clase (operación frecuente / mantenimiento ocasional / emergencia).
- Texto: citar [NV] herraje de traba de tapas, rating 551 kW, cárter/reductor, casco 12,5 t (ISO 12215-5/12216 en C3); abiertos reales: cobertura de hélice 0,42 D (C2), CI03 sin peldaño (justificado).

## Debate con Agente 4 (cierre final)
A3 → A4: (1) A4-73a resuelto: TAB 2,64–3,45 (0,10 m a TAC_S); (2) A4-73b hecho (base v10 corregida) y total +0,089 t sin margen con el ítem nuevo de ventanas; (3) TAN 0,85 m en x 11,35–12,20: actualizá `layout_A4.py` en C1 (boca en la cara); (4) A3-102: efecto v12 sobre v11 = +0,014 t, +0,002 m, +0,0006 m: pedido de ratificación; (5) revisé tu `cierre_v11.txt`: reproduzco Δ 34,578, T 0,970 y LCG 8,220; mi cierre propio difiere +0,013 m en LCG y −0,007 m en KG (centros de rosca del JSON) y no sustituye al tuyo. Estado: acordada (A4-72/75 ratificaron A3-96…98; la ratificación de A3-102 es un trámite de bajo impacto).
**Pedidos al Agente 2**: ninguno nuevo.


---
# C0.6d – CAMAS, COCINA Y TOILETTE TODOS BAJO CUBIERTA (pedido de la alumna, 2026-12-05) – A3-104…A3-108 (estado: **propuesta**, A4 ratifica; sin commit ni push)
Decisión de la alumna: en las embarcaciones existentes camas, cocina y baño van bajo cubierta; no en la cabina. Código: `calculos/agente3/c04_arreglo.py` (marcas "A3-104"), `c06_circulacion.py`, `c04_cierre_trim.py` (solo reemplaza TAG a estribor en el cálculo de A3), `c04_valores_finales.py`, `c07_efecto_masas_A3_104.py` (nuevo). Reproducir: `cd calculos/agente3 && python3 c04_arreglo.py && python3 c06_circulacion.py && python3 c04_cierre_trim.py && python3 c04_autonomia.py && python3 c04_valores_finales.py && python3 c07_efecto_masas_A3_104.py`. Salidas: `salida_c04/arreglo_general.json`, `verificaciones_c04.csv` (140 filas), `circulacion_c06*.csv/.png/.txt`, `valores_finales_C0.md`, `efecto_masas_A3-104.txt`, `mamparos_espacios.csv`, `croquis_arreglo_c04.png`.

## A3-104 | Arreglo de E4: cuchetas + cocina + toilette bajo cubierta — estado: propuesta
| Variable | Valor adoptado (ejes x desde espejo, y + estribor, z desde línea base) | Justificación / cálculo |
|---|---|---|
| Cabina | Solo 11 butacas (450 × 620, paso 1,12 m), consola y pasillos; se retiran cocina y toilette del vestíbulo de popa (x 7,50–8,40, queda libre 0,90 m). Butacas, pasillos 0,70 m, puertas y ESC_SM/ESC_ALOJ sin cambio. | Decisión de la alumna. Fila "Cabina sin cocina ni toilette". Opción NO aplicada: acortar la cabina 0,85 m (ahorro ~0,2 t, rehace puertas, mástil, S_TECHO): queda para la alumna/A4. |
| Zona de servicios | x 12,50–13,90 (a proa del pie de ESC_ALOJ, x 12,09, y a popa de BH4 menos 0,10 m); pasillo central de 1,10 m libre (piso z 0,36); cuchetas, escala y escotilla de escape (x 13,25–13,95) sin cambio. | E4 = 4 m: cuchetas x 10,2–12,2 + 1,4 m útiles a proa. Los pañoles laterales de E4 (x 12,35–13,85) desaparecen y su contenido pasa a los módulos de E5 (x 14,2–17,8). |
| COCINA (estribor) | x 12,55–13,90, y 0,55–1,05 (fondo 0,50), mesada a z 1,26 (0,90 m sobre el piso del pasillo), base de muebles z 0,56 (el casco corta el zócalo; verificado hy ≥ 1,08 m). De popa a proa: heladera 12/24 V 45 L (x 12,55–12,95, alto 0,67 m [EST]), pileta inox (12,95–13,35), anafe de inducción 2 × 1,2 kW (13,35–13,90) contra BH4. Se cocina de pie en el pasillo. | Anafe a 0,40 m de la heladera (con la pileta de inox entre ambas), 1,15 m de la colchoneta, 1,23 m del cielo (≥ 0,30 m a combustibles [EST], ≥ 0,75 m al cielo con campana [EST]); revestimiento incombustible 0,30 m alrededor; BH4/casco = aluminio. Sin gas. Paso libre 0,80 m con el cocinero en el pasillo (R5c). El anafe queda a 0,20 m del borde de la escotilla de escape: es de inducción (sin llama); riesgo anotado para C4 (manta ignífuga, matafuego, detector). |
| TOILETTE (babor) | Local 1,40 × 0,90 m (x 12,50–13,90, y −1,45…−0,55), puerta plegable 0,60 m sobre el pasillo (x 12,65–13,25), solado z 0,52 (peldaño 0,16 m), interior libre 0,79 × 0,40 m, inodoro marino con trituradora sobre pedestal z 0,80 contra el casco (x 13,44–13,90), lavamanos colgado en la pared de popa. Frente libre al inodoro 0,79 m ≥ 0,50. | Ord. 4.6.3 (inodoro y lavabo). Altura libre 1,92 m (x 12,5) a 1,99 m (x 13,9): **< 1,98 m: justificado como local de uso eventual** (sin marcha ni puesto de trabajo; ≥ 1,90 m). Con solado z 0,43 (libre 1,99) el casco deja solo 0,25 m de piso (V del fondo): descartado. Sentado la cabeza queda a z 2,10 (cielo 2,49). |
| Alturas | Pasillo E4 2,00–2,15 m netos (≥ 1,98 donde se circula); cocinero 2,07 m; cuchetas 1,26 m libres. | `verificaciones_c04.csv` (filas de E4 y de toilette). |
| Ord. 4.8.3 | Sin motores ni tanques de combustible bajo el alojamiento (BH3 x 10,0 entre E3 y E4; combustible x 2,5–5,15). | Fila "Alojamiento: sin motores ni tanques de combustible debajo" sigue cumpliendo. |
| Escape | Cocinero y usuario del toilette salen por ESC_ALOJ (pie x 12,09, a 1,26 m del anafe) o ESC_EMERG (a 0,75 m del toilette): 2 vías independientes. | Evacuación en A3-107. |

## A3-105 | Tanques de agua/aguas servidas y descargas — estado: propuesta (A4 ratifica el efecto en TAN/TAG/TAD)
- **TAG (aguas grises, 100 L)**: de babor x 10,3–11,2 a **ESTRIBOR x 11,2–12,2**, pegado a la cocina (pileta x 12,95: desagüe por gravedad a ~1 m, pendiente ≥ 10 %). Boca en la cara de pasillo, x 11,8–12,2 (libre: ancho 1,45 m).
- **TAD (agua dulce, 200 L)**: de x 11,2–12,2 a **bolsillo de popa de estribor x 10,3–11,1** (huelgo 0,10 m con pared doble a TAG: potable sin pared común con servidas). Provisión a presión: no necesita estar junto a la cocina. Boca en x 10,3–10,7: franja de 0,35 m junto a la escala (v11: TAG tenía 0,15 m): ruta R12 BOCA_TAD **aceptada con justificación** (de perfil; boca de limpieza anual; llenado por cubierta).
- **TAN (aguas negras, 120 L)**: sin cambio (babor x 11,2–12,2), pegado al toilette; inodoro y lavamanos descargan por gravedad (salida del inodoro z ~0,95 sobre el tope 0,72–0,95 del tanque). Tope de los 3 tanques ≤ 0,95 < base de cucheta 1,00 (A3-83/A4-60.2: conexiones y boca en la cara de pasillo; panel ≥ 0,60 × 0,60 en la base de cucheta).
- **Descargas** [MARPOL Anexo IV e ISO 8099 como REFERENCIA; no están en `fuentes/`, ver Pedidos al Agente 2; la Ord. 4-17 no los trata]: TAG por bomba 12/24 V a través del casco a z ≥ 1,60 m (0,62 m sobre la flotación 0,98 m) con válvula antirretorno + cierre; TAN por pump-out a cubierta (conexión estanca enrasada) y bypass a mar solo > 12 MN con válvula antirretorno; **sin pasacascos bajo la flotación en E4**.
- Pañoles de E4: eliminados; bolsillo de babor x 10,3–11,2 libre (bombas de achique y tuberías). Los líquidos TAD (E) + TAG (E) vs TAN (B) producen escora (A3-108).

## A3-106 | Ventilación y extracción — estado: propuesta
Sin ojos de buey en el casco (francobordo/4.4.1; la luz natural no es requisito): ventilación mecánica y descarga sobre el techo de cabina (z 5,05) por los pilares del parabrisas, sin aberturas en la cubierta de trabajo (R-12). Alojamiento: 224 m³/h (8 ren./h sobre 27,9 m³ netos ≥ 4 × 30 = 120 m³/h [EST]). **Cocina**: campana 0,55 × 0,50 con filtro de grasa + ventilador 24 V, **250 m³/h** (zona 6,3 m³; 20 ren./h [EST] daría 126; se adopta el mínimo de campana), ducto 150 mm a HONGO_COC (x 12,45, y +0,95). **Toilette**: extractor 24 V, **60 m³/h** (zona 4,5 m³; 12 ren./h = 54), ducto 100 mm a HONGO_WC (x 12,45, y −0,95). Aire de reposición por el hueco de ESC_ALOJ desde la cabina (HVAC). Los ductos por el pilar del parabrisas/consola (x 12,2–12,9) son [EST]; si la consola no lo admite van por los montantes laterales del casillaje (A5/A6 confirman).

## A3-107 | Pruebas de circulación y evacuación (85 rutas × persona) — estado: propuesta
`circulacion_c06.csv`: **76 CUMPLE, 9 "NO CUMPLE – aceptada"** (las 8 heredadas de v11/A3-100: cara exterior de motores E/B, R11a S_LAT_E/B, R11c ×2 personas… + R12 BOCA_TAD que reemplaza a BOCA_TAG; ninguna ruta nueva ni de v11 empeora). Nuevas: R5 toilette (P50/P60, ancho 0,70/1,11 m, h 1,94 m, frente libre 0,79 m), R5 cocina anafe/pileta/heladera (0,88–1,71 m, h 2,07 m), R5c paso al pie de ESC_EMERG con el cocinero (1,11 m). R4 (11 butacas → rellano → cabeceras → ESC_EMERG) y R12 cabeceras cumplen. Cabina: R1/R2/R3 sin cambio (vestíbulo libre). **Evacuación** (A* real, cabina + 2 durmientes + cocinero + usuario del toilette + maquinista, con cola en ESC_EMERG/ESC_ALOJ): central 123 s, pesimista 166 s (CU_E; margen 14 s), pesimista con bloqueo 166 s: **todos ≤ 180 s** (antes 120/162 s). `c04_evacuacion.py` (cabina): 71/123 s. Verificaciones: 140 filas, 127 cumple, 12 "falta dato" [NV], 1 no cumple (cobertura de hélice, C2, heredado).

## A3-108 | Efecto en masas, centros, trimado, escora y KG — estado: propuesta (**A4 revisa y ratifica**)
`salida_c04/efecto_masas_A3-104.txt` (base A4-72 v11 + v12): Δ **+0,095 t** (+0,28 %, con margen 15 % sobre +0,083 t de sólidos agregados), LCG **+0,037 m** (8,222 → 8,259; +0,19 % Lw), KG **−0,014 m** (1,875 → 1,861), GMt +0,014 m, calado +0,12 cm, asiento estático +1,4 cm a proa (LCG−LCB −0,174 → −0,137 m: −0,89 → −0,70 % Lw, mejora), **escora +0,15° a estribor** con TAD+TAG llenos (TCG +0,0074 m; TAG pasa de babor a estribor: +0,26 t·m). No cambia potencia, tanques de combustible ni autonomía. Mi cierre propio (`cierre_trim_c04.txt`, rosca fija 28,782 t) da LCG 8,268 / KG 1,854 (contraste; prima A4).

### Para el Agente 4 (revisar, recalcular y ratificar)
Masas/coordenadas que cambian [EST A3]: cocina 0,090 t (7,95; z 3,40) → (13,20; y +0,85; z 0,95); toilette 0,045 t (7,95; z 3,35) → (13,20; y −1,00; z 0,80); víveres 0,050 t (8,00; z 3,40) → (13,20; y +0,85; z 1,00) [en JSON `centros_propuestos_t`]; **nuevos**: tabiques/puerta/solado/pedestal del toilette 0,035 t (13,20; −1,00; 0,80), campana + ventilador + ducto + hongo 0,020 t (12,90; +0,95; 3,00), extractor + ducto WC 0,010 t (12,90; −0,95; 3,00), revestimiento incombustible del anafe 0,010 t (13,60; +0,90; 1,50), bomba de grises + antirretorno 0,008 t (12,00; +0,90; 0,50) (todos en `nuevos_items_para_A4`). **Retirar de tu lista F11 las filas "cocina" y "toilette"** (el JSON ya trae el lugar nuevo; evitar doble conteo). `alojamiento_cocina_toilette` pasa de 0,391 t (x 10,16; z 2,19) a 0,469 t (x 12,19; z 1,37). Tanques: **TAG a estribor x 11,2–12,0 (y +0,9…+1,8)**, TAD x 10,3–11,1 (y +0,9…+1,8), TAN igual; `layout_A4.construir_A3` fija TAG a babor (signo −1 y `x` según TAN): hay que actualizarlo (yo lo reemplazo solo en `c04_cierre_trim.cargar`; no edité tus archivos). Con TAG en x 11,2–12,0 el volumen disponible es 105 L geométricos (0,8 × 0,9 m; z2 0,69). **Espacio/volumen**: los pañoles de E4 se eliminan (menos volumen de estiba: A3 lo pasa a E5); el pañol de babor x 10,3–11,2 queda libre (+0,9 × 0,75 × 0,95 m ≈ 0,64 m³ de volumen disponible para bombas/repuestos o lastre/estiba compensatoria de escora); la cabina libera el vestíbulo x 7,50–8,40 (0,9 × 3,0 m de planta, ≈ 5,4 m³ libres, sin uso asignado). Pedidos: (1) ratificar o corregir las masas [EST]; (2) decidir cómo absorber la escora de +0,15° (estiba de repuestos a babor ≈ 0,1 t × 1,0 m, o trasvase) o aceptarla; (3) recalcular trimado/KG/GMt en tu cierre v13 y revisar TAD/TAG (TAG 98 L en 11,2–12,0: sin hueco para 100 L útiles exactos); (4) confirmar que TAN/TAG/TAD "cerca" cumple tu criterio de tuberías (<1,5 m).

### Para el Agente 5 (planos a actualizar)
- **GA (arreglo general)**: perfil y planta bajo cubierta con COCINA (estribor) y TOILETTE (babor) en E4 x 12,50–13,90 (mesada z 1,26, solado z 0,52); tanques TAD (E, x 10,3–11,1), TAG (E, x 11,2–12,2), TAN (B, x 11,2–12,2); cabina SIN cocina/toilette (vestíbulo libre); hongos HONGO_COC/HONGO_WC (x 12,45, y ±0,95) en la planta de techo; pañoles de E4 eliminados. Fuente: `croquis_arreglo_c04.png`, `arreglo_general.json` (claves `alojamiento.cocina`, `alojamiento.toilette`, `alojamiento.paneles_tanques`, `alojamiento.ventilacion.hongos`), `mamparos_espacios.csv`.
- **Circulación**: rehacer `circulacion_N1_alojamiento` (rutas R5 y R5c, bocas TAD/TAG/TAN), `circulacion_N0_cabina` (sin R5), `circulacion_N4_techo` (4 hongos), `circulacion_evacuacion.png`; cotas: pasillo E4 1,10 m, paso con cocinero 0,80 m, puerta del toilette 0,60 m, interior 0,79 × 0,40 m, frente al inodoro 0,79 m, franja TAD 0,35 m (marcar en rojo), altura libre toilette 1,92–1,99 m (uso eventual).
- **Secciones**: transversal por x 13,2 (cocina a estribor con base z 0,56 / mesada z 1,26; toilette a babor con solado z 0,52, pedestal z 0,80, pasillo z 0,36) y longitudinal con las alturas libres; leyenda de ventilación y de descargas (TAG sobre la flotación con antirretorno).
- Texto: citar [EST] masas y alturas, [NV] MARPOL Anexo IV/ISO 8099, anafe de inducción sin gas.

### Pedidos al Agente 2
(1) MARPOL Anexo IV (aguas negras; descarga a > 12 MN con trituración) y ISO 8099 (retención de aguas negras en embarcaciones menores) para citar en lugar de [NV]; (2) ISO 9094 (protección contra incendio, cocinas/anafes: distancias a materiales combustibles) y requisitos de ventilación de cocinas/locales sanitarios a bordo (p. ej. ISO 15083 achique, ISO 9097 ventiladores); (3) normas de altura libre de locales de uso eventual (para el toilette 1,92–1,99 m).

### Debate con Agente 4 (A3-104…108; estado: propuesta, esperando revisión)
A3 → A4: (1) la base que usé es tu v11 (`cierre_v11.txt`: Δ 34,578 t, LCG 8,220, KG 1,874) más A3-100/102; reproduje tu v11 con `c04_cierre_trim.py` (Δ 34,578; T 0,9708 vs 0,970; LCG 8,233 vs 8,220: diferencia ya registrada, prima A4); (2) pido que actualices `layout_A4.py` (TAG a estribor) y recalcules en un cierre v13; (3) objeciones esperadas: masas [EST] (cocina/toilette/ductos), escora 0,15°, BOCA_TAD aceptada. **Puntos abiertos para la alumna** (no decididos): acortar la cabina 0,85 m; alternativa de intercambiar TAD y TAG (boca libre para TAD, TAG al bolsillo con desagüe a 3 m); estribo/mejor asiento de toilette si se quiere 1,98 m (exige ≥ 0,43 m de solado y un casco más ancho en el fondo). Si tras dos rondas no hay acuerdo se registran ambas posturas y se eleva.
