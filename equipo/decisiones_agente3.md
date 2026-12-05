# Decisiones de diseño – Agente 3 (C0 partes 1 y 2)

Estado de todas las decisiones: **propuesta** (pendiente de debate C0.1.8 / C0.2.12 con el Agente 4 y de revisión de la alumna donde se indica).
Cálculos reproducibles: `calculos/agente3/c0_muestra.py` (muestra), `c0_regresiones.py` (+ `c0_regresiones.json`, gráficos `reg_*.png`), `c0_dimensiones.py` (régimen, dimensiones, coeficientes, verificaciones). Ejecutar con `cd calculos/agente3 && python3 c0_regresiones.py && python3 c0_dimensiones.py`.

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

## Para el Agente 4 (valores a usar, Opción A; estado: propuesta)
| Variable | Valor |
|---|---|
| L (LOA) | 18,50 m |
| Lw | 17,20 m |
| B (trazado) / BOA | 5,45 m / 6,00 m |
| b (flotación) | 4,95 m |
| T (calado total, hélices incluidas) / T casco | 1,50 m / 0,95 m |
| D | 2,30 m |
| Δ (preliminar, regresión) | 29,0 t (∇ = 29,0 m³ a ρ = 1,000; 28,3 m³ a 1,025) |
| CB / CP / CM / CWP | 0,36 / 0,68 / 0,53 / 0,78 (con T casco) |
| LCB | −1,03 m desde sección media (a popa) = 44 % Lw desde el espejo |
| Deadrise en el espejo / en media nave | 16° / 20° |
| Régimen a 21 kn | Fn 0,83; Fn∇ 1,97; Cv 1,55; semiplaneo (usar Savitsky + contraste Compton) |
| Personas | 11 (8 prácticos + 3 tripulantes) |
- Referencias del sondeo (muestra, no calculado por el Agente 3): P instalada típica a LOA 18,5 m ≈ 1100 kW (M1: 2 × 535 kW = 1070 kW); consumo medio de la muestra ≈ 11 L/MN.
- Pedido: el Agente 4 debe calcular C0.2.8–C0.2.10 como funciones de L, B, T, Δ, de modo que se pueda iterar rápido; el cierre se hace en C0.2.12. Si el cierre de Δ cambia más de ±5 %, se recalculan T casco y CB (la lógica está en `caso()` de `c0_dimensiones.py`).

## Pedidos al Agente 2
1. Distancias reales (SHN/Derrotero Argentino) entre Buenos Aires/Dársena Norte y la estación de embarque de Recalada/Zona de Espera, y a Bahía Blanca (para el ciclo de A3-03 y la autonomía).
2. Dato de **deadrise/astillamiento en popa** y de **CB/Cp/LCB** de lanchas de prácticos de 16–19 m (planos de líneas, Hart ORC, Camarc, Damen). Y desplazamiento a **plena carga** (no rosca) de las filas con "n/d".
3. Confirmación del criterio Lw/∇^(1/3) > 4,2 y de 4.3.3 con la Prefectura (procedimiento de autorización de eslora < 21 m) o antecedentes: lanchas de prácticos habilitadas en el Río de la Plata con LOA < 21 m (casos locales).
4. Fuente verificable para LCB/fineza de semiplaneantes (Larsson-Eliasson u otra) y para el valor de CP de la serie NPL/Compton.

## Debate con Agente 4
- (sin respuesta aún) Al comenzar (2026-12-05) `equipo/decisiones_agente4.md` estaba vacío: no hay solapamiento. División: Agente 3 = L, Lw, B, T, D, coeficientes, régimen, francobordo; Agente 4 = pesos, potencia, porte bruto, KG/LCG.
- Puntos a debatir en C0.2.12: (a) Δ = rosca + porte bruto vs. 29,0 t; (b) LCG vs. LCB −1,03 m; (c) T obtenido vs. 1,50 m; (d) material (aluminio propuesto) y su efecto sobre rosca; (e) comprobar v ≥ 16,6 kn al 90 % de potencia (4.3.3.1) y 21 kn con 90 % MCR (4.11).
