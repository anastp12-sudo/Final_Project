# F45 - Serie Wageningen B: polinomios de Oosterveld y van Oossanen (KT, KQ)

Fecha de consulta: 2026-12-06. Método de lectura: WebFetch (resume la página; **no se pudo descargar ningún PDF**, curl bloqueado por el proxy, ver F37). Todo lo que sigue es lo que las páginas dicen; lo no confirmado va como [NV].

## Referencia
- Oosterveld, M.W.C.; van Oossanen, P. (1975). *Further computer-analyzed data of the Wageningen B-screw series*. International Shipbuilding Progress, Vol. 22 (julio 1975). Ficha: https://www.marin.nl/publications/further-computer-analyzed-data-of-the-wageningen-b-screw-series (el texto completo requiere cuenta MARIN; rango de validez no figura en la ficha).
- Tablas de coeficientes C(s,t,u,v): **Roddy, Hess, Faller (2006)**, *Neural Network Predictions of the 4-Quadrant Wageningen Propeller Series*, NSWCCD-50-TR-2006/004, Apéndice A, Tabla A1 (pp. A-3 a A-4) - https://apps.dtic.mil/sti/pdfs/ADA455497.pdf . La Tabla A1 existe (KT 39 términos, KQ 47 términos); **no pude transcribirla** (el lector limita la cita). Primeras filas leídas: KT: 8,80496E-03 (s,t,u,v = 0,0,0,0) y -2,04554E-01 (1,0,0,0); KQ: 3,79368E-03 (0,0,0,0) y 8,86523E-03 (2,0,0,0).
- Alternativas con tabla (no leídas): MDPI JMSE 2020, 8(3), 211 (https://www.mdpi.com/2077-1312/8/3/211; las tablas son imagen), CAESES (https://docs.caeses.com/docs/propeller/fundamentals/wageningen-b-series/; sin tablas).
- Implementaciones abiertas con la tabla en código (indicadas por búsqueda; **no leídas**, GitHub no accesible: 403 / límite de fetch): github.com/GijsB/propy (src/propy/wageningen_b.py), github.com/aliozdenisik/kcs-resistance-propulsion (wageningen.py), github.com/anolaisen/propeller-design-b-series (MIT). Si A4 las usa, debe validar contra la Tabla A1 del DTIC o contra un punto de referencia.

## Datos extraídos
| Dato | Valor | Fuente |
|---|---|---|
| Forma | K_T = sum_{n=0..38} C·J^s (P/D)^t (Ae/Ao)^u Z^v ; K_Q = sum_{n=0..46} (idem) | MIT 2.611 (02propeller_test.pdf) |
| Re de los coeficientes | 2×10^6 (se corrige por Reynolds con ΔK_T, ΔK_Q, ecuaciones del paper original [NV]) | NSWCCD 2006; CAESES |
| Modelos de la regresión | 120 hélices B | MARIN; NSWCCD |
| Z | 2 a 7 (CAESES imprime "22 a 77", errata evidente) | NSWCCD Tabla 1 |
| Ae/Ao | 0,30 a 1,05 | NSWCCD; CAESES |
| P/D | 0,5 (o 0,6) a 1,4 según Z y Ae/Ao (NSWCCD "mayormente 0,5-1,4"; CAESES 0,6-1,4) | NSWCCD; CAESES |
| Rango de J | no explícito en las fuentes leídas [NV] | - |
| Precisión de la regresión (R², error) | no informada en las fuentes leídas [NV] | - |
| Fórmulas | J = V_A/(nD); K_T = T/(ρ n² D⁴); K_Q = Q/(ρ n² D⁵); η_o = J K_T/(2π K_Q); σ_N = (p-p_v)/(½ρV_A²) | MIT 02propeller_test |
| Los polinomios dan valores negativos fuera de rango; se recortan a cero | - | MIT |
| Ejemplo de verificación (B5-75, P/D 1,0) | K_T/J² = 0,544 interseca en J = 0,64; η_o ≈ 0,61 (caso 1, D fijo); K_T/J⁴ = 0,544 en J = 0,74, η_o ≈ 0,67 (caso 2, n fijo) | MIT 03kt_kq_design.pdf |

## Advertencias para C2
- Para lanchas rápidas con carga alta es probable salir del rango (P/D > 1,2 a Z = 5, Ae/Ao 0,6-0,9, J alto): **no extrapolar** (ITU Week_07 lo dice: "no extrapolar más allá de los límites del diagrama"). Si la hélice óptima cae fuera, usar Gawn-Burrill [NV: no se hallaron los coeficientes] o series de alta velocidad (Newton-Rader, Gawn) [NV].
- La serie B es de baja carga de cavitación y de sección ojival/aerofoil; con cavitación fuerte las curvas de la serie B no son válidas (ver F46).

## Para qué tarea
C2.4 (diámetro, paso, rpm, Ae/Ao), C2.8 (curvas K_T-K_Q-J). Tarea de A4.
