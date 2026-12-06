# F47 - Performance de la hélice en todo el rango de velocidades (cero a marcha libre) y bollard pull

Fecha de consulta: 2026-12-06. **El "apunte de la cátedra adjunto" a la consigna C2 NO está en el repo**: se buscó en `contexto/texto/` (solo `C2_Diseno_Propulsion.txt`, que lo menciona) y `contexto/material_ana/` (carpetas NTUA, casco_ana, formas_tunel, pesos; sin apunte de hélice). **Pedir a la alumna el apunte.**

## Fuentes leídas (WebFetch, resumen)
1. MIT OCW 2.611: *Propeller open water test* (https://ocw.mit.edu/courses/2-611-marine-power-and-propulsion-fall-2006/a0b75e4570cbaebb07e9862996334217_02propeller_test.pdf) y *KT-KQ design* (.../b921c150102f7aaad1edb11b826e119d_03kt_kq_design.pdf).
2. de Zwaan, A.P. (1991), *Choice of N Optimum Ducted Propeller*, Informe 778, TU Delft SHL: https://repository.tudelft.nl/file/File_51f464c8-9bc7-4dcf-80b3-eb9325eda2f9 (hélices con tobera Ka; polinomios de K_T/K_Q en P/D y J; **no es 4 cuadrantes**).
3. ITU Week_07 (https://web.itu.edu.tr/takinaci/dersler/advpropsys/week_07/Week_07.pdf): 5 casos de diseño con B-series (D fijo, n fijo, potencia y n dados, bollard pull, hélice existente).
4. Roddy et al. 2006, NSWCCD-50-TR-2006/004 (https://apps.dtic.mil/sti/pdfs/ADA455497.pdf): serie B en **4 cuadrantes** por redes neuronales (para J = 0 y maniobra) [contenido de las curvas NV; solo se leyó el apéndice de la serie B].

## Datos útiles
| Dato | Valor | Fuente |
|---|---|---|
| Eficiencia abierta | η_o = (T V_A)/(2π n Q) = J K_T/(2π K_Q); cero en J = 0 y en K_T = 0 | MIT |
| Diseño con D fijo | K_T/J² = T/(ρ D² V_A²); n = V_A/(J D) | MIT |
| Diseño con n fijo | K_T/J⁴ = T n²/(ρ V_A⁴); D = V_A/(J n) | MIT |
| Bollard pull (J = 0) | coef. de Bendemann η_B = K_T^1,5/(π K_Q) | de Zwaan (1991) |
| Bollard pull orientativo | P/D ≈ 0,6 favorece el bollard pull; ≈ 130 N de empuje por bhp en el ejemplo de remolcador (4 palas, Ae/Ao = 1, 800 kW, 180 rpm, D 2,5 m: ≈ 135 kN) | ITU Week_07 (orden de magnitud, no usar como valor adoptado) |
| Densidad | agua dulce 1000, agua de mar 1025 kg/m³ | de Zwaan |
| Marcha libre | punto de K_T = 0 (empuje nulo) a J_0; con casco, la marcha libre real es el cruce de la curva de potencia absorbida con la del motor [procedimiento estándar; no hay fuente de cátedra] | - |

## Faltantes
- Apunte de cátedra (ver arriba) y curvas B-series K_T-K_Q-J en 4 cuadrantes (Van Lammeren / Roddy [NV]).
- Para el rango entre cero y V_máx se puede aplicar la serie B con los polinomios de F45 (J desde 0 hasta J_0 donde K_T = 0), sujeto al rango de validez.

## Para qué tarea
C2.8; C2.7 (régimen del motor).
