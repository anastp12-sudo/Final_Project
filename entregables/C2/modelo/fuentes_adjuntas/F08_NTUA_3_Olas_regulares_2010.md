# F08 | NTUA-3: Dynamic Performance of the NTUA Double-Chine Series Hull Forms in Regular Waves (2010)

**Referencia:** Grigoropoulos, G.J., Damala, D.P. y Loukakis, T.A. (2010). *Dynamic Performance of the NTUA Double-Chine Series Hull Forms in Regular Waves*. The Second Chesapeake Power Boat Symposium, Annapolis, MD, marzo 2010. DOI 10.5957/CPBS-2010-019. URL: https://www.researchgate.net/publication/308475417. Copia: `contexto/material_ana/NTUA/NTUA_3_Regular_Waves.pdf` (texto `contexto/texto/NTUA_3_Regular_Waves.txt`).
**Consultada:** 2026-12-05 (Tabla 1 y Figs. 9–11 contrastadas visualmente con el PDF).

## Alcance y rango de validez
- Misma serie (F06/F07), L/B = 4,00; 4,75; 5,50; 6,25; 7,00, **solo tres CDL = 1,61; 3,00; 4,23** y **solo dos velocidades, Fn = 0,34 y 0,68** (150 curvas, Figs. 3–47), olas regulares **de proa**. Modelos 2,29–2,92 m (chicos, 60 % de los grandes) y 3,82–4,86 m.
- Acelerómetros de 0–10 g en proa (FP), LCG y AP (AP omitido). Muestreo 20 Hz (100 Hz de control). **No se detectaron aceleraciones de impacto (slamming)**, atribuido a Fn bajos y deadrise alto en proa. Linealidad: no significativa a las amplitudes ensayadas.
- Respuestas (RAO adimensional, ITTC 1981/84): heave ξ3/A, cabeceo ξ5/(kA), aceleración vertical a·Lwl/(g·A) (CG y proa), resistencia añadida Raw·Lwl/(ρ·g·BWL²·A²); todo vs λ/Lwl (0,5–4,0).
- Anuncia la extensión a L/B 3,25 y 2,5 y ensayos en mar irregular (no publicados aquí).
- Para nosotros: Fn 0,78 (21 kn) cae **por encima** del mayor Fn ensayado (0,68); LOA/B 3,5 y CDL 4,63 fuera del rango. Cobertura de CDL 4,23 solo para L/B 4,00–7,00 (L/B 4,00 es el más cercano).

## Tabla 1 (por modelo; verificada con el PDF). Celda: Lwl [m], S [m2], BWL [m], Δ [kg], LCG [m], T [m]
Casos cercanos (todos agua dulce; CB y B/T calculados por mí con Δ/ρ):
| L/B | CDL | Lwl | S | BWL | Δ (kg) | LCG | T | CB | B/T | LCG/Lwl |
|---|---|---|---|---|---|---|---|---|---|---|
| 4,00 | 3,00 (grande) | 3,514 | 2,244 | 0,813 | 130,436 | -0,509 | 0,134 | 0,34 | 6,1 | -14,5 % |
| 4,00 | 4,23 (chico) | 2,123 | 0,903 | 0,494 | 40,462 | -0,305 | 0,096 | 0,40 | 5,2 | -14,4 % |
| 4,75 | 4,23 (chico) | 2,150 | 0,859 | 0,422 | 42,039 | -0,294 | 0,100 | 0,46 | 4,2 | -13,7 % |
| 5,50 | 1,61 (grande) | 3,497 | 1,635 | 0,590 | 69,103 | -0,511 | 0,097 | 0,35 | 6,1 | -14,6 % |
Rango de CB de la serie en los CDL ensayados: ~0,25–0,57; **LCB (=LCG, quilla paralela) = -11 % a -15 % de Lwl a popa del medio**, nuestra lancha **-7 %** (0,43·Lw desde el espejo = 8,39 m de 9,75 m medio): más a proa que la serie. Nuestra CB (0,33 con BWL; 0,30 con la manga máx. 6,0 m y ∇ de 35,2 t en agua salada [cálculo mío]) y B/T = 6,1 caen dentro del rango, pero con L/B menor.

## Resultados de seakeeping útiles (lectura gráfica de Fig. 10, L/B 4,00, CDL 4,23; **incertidumbre ±15 %**, no hay tabla numérica)
- Aceleración vertical RAO a·Lwl/(gA): **proa**, picos ≈ 43 (Fn 0,34, λ/Lwl ≈ 1,3) y ≈ 43 (Fn 0,68, λ/Lwl ≈ 1,5–1,75); **LCG**, picos ≈ 13 (Fn 0,34) y ≈ 17 (Fn 0,68). Es decir, la aceleración en el CG es ~1/3 de la de proa. Para L/B 4,75 CDL 1,61 el pico de proa llega a ≈ 57 (Fn 0,68).
- Heave/pitch: respuesta ≈ 1 para λ/Lwl ≥ 2 (sigue la ola), baja a ~0 para λ/Lwl < 0,75.
- Autores: aceleraciones y respuesta "comparables con cascos redondeados para Fn > 1" (SSPA 1213-A, NOVA II); la aceleración de proa **crece con Fn** y heave/pitch decrecen con la velocidad (Fridsma). El doble pantoque aporta "entrada vertical suave por alta carga de manga" (Blount-Hankley 1976, respuesta a Hopkins).
- Ejemplo de uso (ilustrativo, linealidad, ola regular): Lwl 19,5 m, ola de λ = 1,5·Lwl = 29 m y A = 0,73 m (H/λ = 1/20): a_proa ≈ 43·9,81·0,73/19,5 ≈ 16 m/s2 (1,6 g de amplitud); a_CG ≈ 17·9,81·0,73/19,5 ≈ 6,2 m/s2 (0,64 g de amplitud). Para pasar a RMS (art. 4.3.3.2 de la Ord. 4-17: RMS ≤ 0,275 g en el puesto de mando, mar de proa, a 60–80 % de la velocidad mínima exigida) habría que integrar |RAO|²·S(ω) con un espectro de mar (p. ej. Pierson-Moskowitz/JONSWAP) y mapear el puesto de mando entre CG y proa. **El paper no da RMS ni estadísticos en mar irregular.**
- Resistencia añadida (Fig. 11): RAO Raw·Lwl/(ρ·g·BWL²·A²) pico ≈ 6 a λ/Lwl ≈ 1,2–1,4 (Fn 0,34).

## Ecuaciones/coeficientes
No hay regresiones; solo definiciones de RAO (arriba) y M = L/∇^(1/3) = 1,0083·CDL^(-1/3) (según nomenclatura del paper).

## Aplicabilidad
- Art. 4.3.3.2 Ord. 4-17: sirve como **cota cualitativa y orden de magnitud** (el CG se mueve ~1/3 que la proa; la zona de mando conviene cerca del CG); **no** certifica el RMS de nuestra lancha (otra forma, otro L/B y CDL, Fn 0,78 > 0,68, olas regulares). Los cálculos de seakeeping de la Ordenanza deben hacerse con programa propio de movimientos o con Fridsma/Savitsky-Brown (ver F05) y/o con ensayos de modelo.
- Cuantifica qué mejora puede traer un doble pantoque alabeado: ver F09 (BWB WP), que reporta -54 % de aceleración vertical significativa en proa a 25 kn frente a casco convencional.
