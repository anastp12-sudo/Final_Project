# F06 | NTUA-1: Resistance of Double-Chine Large High-Speed Craft (1999)

**Referencia:** Grigoropoulos, G.J. y Loukakis, T.A. (1999). *Resistance of Double-Chine Large High-Speed Craft*. Bulletin de l'ATMA (Association Technique Maritime et Aéronautique), Vol. 99, París, junio 1999 (cita según ref. 6 de F07). Copia de la alumna: `contexto/material_ana/NTUA/NTUA_1.pdf`; texto `contexto/texto/NTUA_1.txt`. URL: https://www.researchgate.net/publication/307990935
**Consultada:** 2026-12-05 (PDF leído; tabla 1 contrastada con el PDF).

## Qué es
Presentación de la serie sistemática NTUA (Atenas) de casco de doble pantoque, popa ancha y fondo alabeado ("bottom warp"), para buques grandes y yates en régimen pre-planeo. Solo resistencia (el seakeeping "en mar irregular" se anuncia pero no se presenta). Es la versión corta de F07.

## Rango de validez de la serie (verificado en el texto)
| Parámetro | Rango | Nuestra lancha |
|---|---|---|
| L/B (L = eslora total; B = manga máx. sobre pantoque) | 4,00; 4,75; 5,50 (padre); 6,25; 7,00 | LOA/B = 21/6,0 = 3,5 -> **fuera** (por debajo de 4,00) |
| CDL = ∇/(0,1·Lwl)^3 | 1,00; 1,61; 2,23; 3,00; 3,62; 4,23 | 34,34 m3 / 7,415 = **4,63** -> **fuera** (>4,23) |
| Fn = V/sqrt(g·Lwl) | pre-planeo 0,50–0,90 (ensayos hasta ~1,0) | 0,78 -> dentro |
| Deadrise | 10° en popa, ~70° en proa (alabeado) | nuestra lancha: pantoque simple (a confirmar valor) -> distinta |
| Pantoques | dos, hasta 70 % de la eslora desde el espejo | uno -> distinto |
| Condición | quilla paralela (sin trim estático); trim inicial ±0,5° sin efecto notable | - |
| Escala | modelos 2,29 m (LOA) (2,605 y 2,917 m para L/B 6,25 y 7,00) y modelo padre grande de 3,82 m | - |
| Aplicación declarada | buques 40–150 m, 25–45 kn; "no pertenece a lanchas pequeñas de recreo" | 21 m: eslora **muy por debajo** del uso previsto |

Formas padre: casco L/B = 5,50 (derivado de la propuesta de Savitsky, Roper y Benen 1972; ref. SNAME/ONR 9th Symp.). Los demás L/B se obtienen conservando la sección maestra y cambiando el espaciado de cuadernas. No usa quillotes ("spray rails" no necesarios en el padre).

## Datos extraídos
- Tabla 1 (por modelo y CDL): Lwl [m], S [m2], Δ [kg], LCG [m desde el medio, + a proa], T [m] (modelo). Ej. L/B 5,50 grande CDL 1,61: Lwl 3,497 m; S 1,635 m2; Δ 69,103 kg; LCG -0,511 m; T 0,097 m. (Esta versión **no** da BWL; sí lo da F08.)
- Método: Froude con línea ITTC-1957/58 + CR (coeficiente residual, CR = RR/(½ρ·S·V²)) leído de figuras 4–8 (CR·10^3 vs Fn por CDL, más subida del CG y trim dinámico). Superficie mojada y Lwl **estáticas** (la influencia de usar valores dinámicos es pequeña en pre-planeo).
- Ejemplo del paper: ferry Lwl 115 m, Δ 2520 t, 39,2 kn (Fn 0,60), CDL 1,61, CR = 2,2·10^-3, CF = 1,41·10^-3, R = 135 768 kp, EHP = 36 505 HP.
- Comparación a igual Δ (modelos de 2 m, 29,7 kp): la serie es superior a Series 62, Deep-V (Keuning-Gerritsma), doble pantoque sobre Serie 62 y casco redondeado, en Fn 0,50–0,80.

## Ecuaciones/coeficientes de regresión
**No existen.** El paper no da regresión: los CR están solo en gráficos (los puntos son datos crudos sin alisar; las curvas son polinomios de mínimos cuadrados "solo para distinguir curvas"). Los valores numéricos están en F07 (Apéndice I).

## Para qué sirve / aplicabilidad
- Tarea C0.2.2/C0.2.4 (resistencia): **solo orientativo**; extrapola en L/B y CDL y la forma (doble pantoque alabeado) no es la nuestra. No usar como método primario (corresponde Savitsky/Mercier-Savitsky, F03/F05).
- Útil como referencia cualitativa: el doble pantoque con deadrise alabeado reduce resistencia y aceleraciones frente al pantoque simple en Fn 0,5–0,9 (afirmación de los autores, ver F08).
