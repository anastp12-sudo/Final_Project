# Casco de Ana contra casco C0 v14: comparación con los mismos criterios

Fecha: 15/12/2026. Cálculo: `calculos/comparacion_casco_ana/comparar.py` (salida completa en `comparacion.txt`, figura `gz_comparacion.png`).

## 1. Qué se comparó y cómo

- **Casco de Ana:** `casco_3d.igs` (Maxsurf 6.0, 05/12/2026), el archivo subido. Es idéntico byte a byte (md5 0715ffb6…) al que está en el repo, en `contexto/material_ana/casco_ana/`. La geometría es la que leyó el lector IGES propio (A3-110, ±0,3 % de malla). No tiene cubierta modelada, así que se toma plana en z = 2,80 m.
- **Casco C0 v14:** `casco.py` con p_c 1,3. Es la misma geometría que `casco_C0_v14.igs`.
- **Condición común:** Δ = 34,404 t (plena carga v14), ρ = 1,025 t/m³, asiento 0. Ambos cascos van desnudos, sin túnel ni apéndices.
- **Estabilidad:** KGv común de 1,80 m, el de v14. El casco se toma estanco hasta la cubierta, sin casillaje y con asiento fijo. Se aplican los criterios K1–K6 de C1 (HSC Anexo 8 e IS Code).
- **Resistencia:** Savitsky acotado (`potencia.savitsky_acotado` de A4, el mismo método de diseño de C0). Se usó b = manga de pantoque media entre 0 y 0,6 Lw y β en el CG, con los mismos ε, apéndices y aire para los dos cascos. Como control, para el casco v14 el método reproduce los 40,3 kN oficiales.

## 2. Resultados

| Magnitud | Casco de Ana | C0 v14 |
|---|---|---|
| LOA / B máx. | 21,03 / 4,54 m | 21,00 / 6,00 m |
| Lwl / Bwl / b pantoque máx. | 20,88 / 4,06 / 3,95 m | 19,48 / 5,27 / 5,45 m |
| Calado a Δ 34,40 t | 1,030 m | 0,980 m |
| LOA/B | **4,63** | 3,50 |
| Lw/bwl (Ord. 4-17, 3 < Lw/b < 5) | **5,14: no cumple** (5,29 con b de pantoque) | 3,70: cumple |
| Lw/∇^1/3 (> 4,2) y v/√Lw (> 4) | 6,46 y 4,60: cumple | 6,04 y 4,76: cumple |
| Francobordo de proa a media carga (≥ 1 797 mm) | ≈ 1 790 mm: no cumple por ~7 mm (cálculo A3-112; sin arrufo) | 2 091 mm: cumple |
| CB / CP / CM / CWP | 0,386 / 0,673 / 0,574 / 0,752 | 0,334 / 0,702 / 0,476 / 0,727 |
| LCB (/Lw) ; KB | 8,69 m (0,416) ; 0,726 m | 8,34 m (0,428) ; 0,684 m |
| BMt / KMt | 2,06 / 2,79 m | 3,77 / 4,46 m |
| GM0 (KGv 1,80) | **0,99 m** | **2,66 m** |
| GZ a 30° / ángulo de GZ máx. | 0,29 m / 57,5° | 0,77 m / 45° |
| Área 0–30 / 30–40 / 0–40 [m·rad] | 0,102 / 0,052 / 0,154 | 0,242 / 0,149 / 0,391 |
| K1–K6 con KGv 1,80 | cumple | cumple |
| KG límite (gobierna GZ30 ≥ 0,20 m) | **1,98 m (margen +0,18 m)** | **2,95 m (margen +1,15 m)** |
| Escora con 8 prácticos en una banda | 2,0° | 1,1° |
| Inmersión del canto de cubierta (sección media) | 38° | 26° |
| Semiángulo de entrada / astilla a 0,75 Lw | 12,6° / 40° | 14,5° / 27° |
| R a 21 kn (Savitsky acotado) / PE | 35,7 kN / 385 kW | 40,3 kN / 435 kW |
| λ de Savitsky (válido ≤ 4) | **4,87: fuera de rango** | 3,08 |

LOA/B de la muestra de lanchas de prácticos del proyecto (n = 41, 15–23,5 m, `c0_muestra.py`): mínimo 2,56, mediana 3,38, percentil 90 3,79, máximo 4,02 (Stan Pilot 1905). **El casco de Ana (4,63) queda fuera del rango de la muestra. El de C0 (3,50) está cerca de la mediana.**

## 3. Lectura

**Tu sospecha es correcta.** La manga de tu casco es chica para su eslora. Lw/b = 5,14 incumple el art. 4.3.1.3 de la Ordenanza 4-17 (límite 5) y LOA/B = 4,63 está por encima de todas las lanchas de prácticos de la muestra (máximo 4,02). Ese es el motivo principal por el que no se adoptó tal cual, no un problema de "calidad" de las formas. Para entrar en la regla con Lw 20,9 m hace falta bwl ≥ 4,18 m, o sea unos 12 cm más en flotación (≈ 4,7 m de manga máxima). Con esa manga cumplirías la regla, pero seguirías siendo la lancha más esbelta de la muestra.

**En qué es mejor tu casco (con números):**
- **Resistencia:** da ≈ 12 % menos a 21 kn (35,7 contra 40,3 kN). Es coherente con lo que se espera de un casco más esbelto y con entrada más fina. Pero no se puede dar como valor, por tres motivos: Savitsky trabaja fuera de rango en tu casco (λ 4,87 > 4); Mercier–Savitsky también queda fuera de rango (Z = 0,50); y la diferencia está dentro de la incertidumbre del método (±15–20 %). Por tu regla de regresiones/errores, queda como **referencia / orden de magnitud**.
- **Comportamiento en olas de proa:** tiene entrada más fina (12,6° contra 14,5°) y V más profunda a proa (40° contra 27° a 0,75 Lw). Es favorable para menos *slamming* y cabeceo, pero solo de forma cualitativa: ninguna fuente del proyecto lo cuantifica a Fn 0,78.
- **Estabilidad a grandes ángulos:** por el puntal de 2,80 m, el canto de cubierta entra más tarde (38° contra 26°) y el GZ máximo llega a 57,5°.

**En qué es mejor el casco C0 v14:**
- **Cumple la Ordenanza 4-17** en L/B y en francobordo. Tu casco no cumple ninguna de las dos, aunque el francobordo falla por milímetros y se arregla con arrufo.
- **Estabilidad inicial y margen de KG:** GM0 de 2,66 m contra 0,99 m. Con el mismo KG tu casco también cumple K1–K6, pero con solo 0,18 m de margen contra 1,15 m. Además, tu cubierta va 0,35 m más arriba, lo que sube el KG real (estimación gruesa: +0,1 m, no calculada) y se come gran parte de ese margen. El criterio de viento (K7) no se calculó para tu casco. Con más obra muerta y menos manga, es el que probablemente gobierne.
- **Calado:** 0,98 contra 1,03 m. Además, la quilla recta hasta la roda lleva la proa 1,03 m bajo agua (C0: 0,36–0,60 m), lo que empeora la maniobra y la varada en el canal de Bahía Blanca.
- **Espacio:** con 4,5 m de manga, el arreglo actual de 11 personas en cabina y bajo cubierta no entra (A3-113, A4-90). No se probó un arreglo propio para tu casco.

**Lo que no se puede concluir:**
- Si tu casco necesita menos potencia de verdad: haría falta un ensayo o CFD, o un método válido para L/B ≈ 5. La serie NTUA (L/B 4–7) podría servir y queda como mejora posible.
- El efecto real de la V profunda en aceleraciones.
- El peso de estructura de tu casco: es más largo y tiene más puntal, así que probablemente pese más, pero no se calculó.
- K7 (viento) y K8 (inundación) para tu casco.
- La verificación en Maxsurf de los dos cascos.

**Conclusión honesta:** el casco C0 no es "mejor" en todo. Es el que cumple la Ordenanza y las especificaciones con márgenes cómodos. El tuyo probablemente es más eficiente y más suave en olas, pero incumple L/B (por la manga) y tiene un margen de estabilidad chico. De tu casco, C0 adoptó una sola cosa: la entrada más fina (p_c 1,3). La V profunda a proa quedó como variante propuesta, no adoptada (informe C0, 3.2.1). Si quisieras acercarte más a tu forma, el camino sería tu casco con bwl ≥ 4,2–4,4 m y arrufo, recalculado contra K1–K9.
