# Registro de cambios v14 (túnel parcial, ejes paralelos, motor real) — C0 y C1

Autor: Agente 3 (2026-12-08). Autoriza: Ana (cambiar C0 y C1 directamente, sin aviso previo). Base: cierre v14 de A4 (A4-174…180, `calculos/agente4/cierre_v14/`), revisión y ratificación de A3 en `equipo/decisiones_agente3.md` (A3-192…197). Estado: aplicado en `calculos/agente3/`; **pendiente de revisión de A4** (protocolo A3–A4: cambia pesos, centros y arreglo) y verificación de A7. **No se tocaron** archivos de A4, entregables (`entregables/`), `casco.py` ni `casco_params.json` (el túnel es un vacío local, A3-187: los offsets del casco son idénticos). Sin commit (lo hace el coordinador/Ana).

Convenciones: x desde el espejo (+proa), y + estribor, z desde la línea base. v13 = estado anterior; v14 = este. Las cifras de potencia/autonomía/hélice son **referencia / orden de magnitud** (serie B, Keller, penalidad del túnel [EST]; sin regresiones nuevas, R² n/a).

## 1. Qué cambió en el diseño (resumen)

| Magnitud | v13 | v14 |
|---|---|---|
| Hélice | D 0,90, Z 5, hub (1,30; ±1,75; 0,152), toe-out | **D 1,00, Z 5, Ae/A0 0,90, P/D 1,076, 770 rpm**, hub (1,30; **±1,10**; **0,2299**), ejes **paralelos** |
| Túnel | no | **sí**: d/D 4 % (D_t 1,08), p 15 %, α 12°, largo 2,99 m, rampa 1,14 m, cielo z 0,770, vacío 0,429 m³ (2 túneles), +0,161 t |
| Motor + reductor | 2,958 t (clase DI13 + ZF 665) | **D16 MH + ZF 2050 A: 4,058 t (+1,10 t)**, elevado +0,03 m (brida z 0,8688 → 0,8988) |
| ε / ψ | 7,79° / 13,83° | **7,33° / 11,32°** (τ 3,99°); motor 2,67° proa abajo |
| Salida del eje (bocina/pasacasco) | x 4,50 | **x 3,66** (tramo expuesto 2,38 m; arbotante x 1,875 sobre el techo del túnel). El x 4,416 de P1b (sin túnel) queda superado |
| Δ plena carga (C1) | 32,91 t | **34,40 t** (+1,496 t = motor 1,10 + túnel 0,161 + hélices 0,040 + margen SUMA 0,195) |
| KG / LCG / T / asiento (C1) | 1,787 / 8,193 / 0,952 / +6,7 cm | **1,768 / 8,184 / 0,974 / +9,6 cm** (A4) — cadena A3: 1,761 / 8,188 / 0,974 / +10,0 cm |
| GMc (C1 / C5) | 2,72 / 2,31 | **2,88 / 2,50** (cota sin crédito −0,11 m: C5 2,39) |
| Equipos | fondeo móvil x 16,0; seguridad x 15,0 | fondeo móvil **x 18,2** (centro físico); seguridad **x 16,0** (A4 proponía 17,0: ver A3-193) |
| Servos de timón | y ±1,5…2,3 (timones en y ±1,75) | y ±0,85…1,65 (vástagos en y ±1,10) |

## 2. Tabla de archivos (C0)

| Archivo | Qué cambió | Por qué |
|---|---|---|
| `calculos/agente3/c0_v14.py` (NUEVO) | Parámetros v14 comunes (d/D, α, p, hub, brida, ε), `CT` = `CascoTunel` (casco + vacío del túnel), `hid()`/`equilibrio()` (hidrostática con vacío, n = 801), `x_salida_eje()`, `huelgo_techo()` (malla modificada) | Fuente única de la geometría v14 para C0, C1 y esquemas; evita tocar `casco.py` |
| `calculos/agente3/casco.py`, `casco_params.json` | **SIN CAMBIOS** | El túnel es un vacío local restado del casco (A3-187); `c03_ajuste.py` no se corrió |
| `calculos/agente3/c04_arreglo.py` | Hub (1,30; ±1,10; 0,2299), D 1,00, ejes paralelos; caja motor +0,03 m; τ 3,99°; huelgo punta–techo del túnel (criterio d/D ≥ 3 % + tolerancia); cielo del túnel ≥ 0,05 m bajo la flotación de C7 (reemplaza la «cobertura 0,5 D»); salida del eje 3,66 m; arbotante x 1,875; luces de apoyos (reemplaza «soporte en x 2,4»); BH1 recortado por los túneles; BH2 con pasaje de ejes a z 0,77; servos y ±0,85…1,65; pesos: motor +1,10 t, túnel +0,161 t y hélices +0,040 t en `maquinaria_lineas`, margen +0,15 × lo agregado; fondeo móvil x 18,2; seguridad x 16,0; sección `propulsion_v14` en el JSON | Aplicar A4-175/178/179 y A3-190/192 al arreglo general de C0 |
| `calculos/agente3/c06_circulacion.py` | Puntos de servicio de los servos de E1: (0,8; ±1,30) → (0,8; ±0,70) | Los servos se movieron a y ±0,85…1,65 (el punto anterior quedó dentro del equipo) |
| `calculos/agente3/c04_cierre_trim.py` | Casco con túnel (`_TKM._CASCO = V14.CT`, solo en el script; el módulo de A4 no se edita), `equilibrio` y `hidrostaticas` con `V14.hid` (n = 801); rosca 27,112 → 28,609 t | Condiciones de carga v14 |
| `calculos/agente3/c04_autonomia.py` | Δ/LCG/KG de C1 v14 (`condiciones_v14.json` V14C); cadena η_o 0,58 de C0 rotulada «orden de magnitud» | El valor de diseño a 21 kn es el de A4-176 (367/306 MN) |
| `calculos/agente3/c04_valores_finales.py` | Tabla única v14: Δ/LCG/KG/GM/asiento de A4-179, MCR/autonomía/consumo de A4-175/176 [REF], hidrostáticas con vacío, filas de túnel, hélice, eje, fondeo/seguridad, BH1/BH2, servos | Entregar la tabla canónica C0 v14 |
| `calculos/agente3/c03_genera.py` | Hidrostáticas con vacío (`hidrostaticas_*.csv`), v13 conservadas como `*_sin_tunel.csv`, `tunel_secciones_v14.csv`, capa `TUNEL` en el DXF; bloque C0.3.3b en el resumen | Hidrostáticas v14; los offsets no cambian |
| `calculos/agente3/c2_192_revision_a4_v14.py` (NUEVO) | Revisión independiente de A4-174…180 (geometría, hidrostática de C1/C5/C7/E3-C5, aritmética, Keller, corrimientos) | Debate A3-192 |
| `calculos/agente3/c2_192_esquemas_v14.py` (NUEVO) | Copia de `c2_188` con d/D 4 %, hub 0,2299, condiciones v14; escribe `C2_01/02/03_*_v14` | Esquemas C2 finales |
| `salida_c03/` (`hidrostaticas_mar_1025.csv`, `hidrostaticas_dulce_1000.csv`, `casco_3d.dxf`, `resumen_c03.txt`; nuevos `*_sin_tunel.csv`, `tunel_secciones_v14.csv`) | Regenerados (con vacío del túnel); `offsets_*.csv` sin cambio | Hidrostáticas v14 |
| `salida_c04/` (`arreglo_general.json`, `verificaciones_c04.csv`, `mamparos_espacios.csv`, `resumen_c04.txt`, `croquis_arreglo_c04.png`, `cierre_trim_c04.{txt,json}`, `condiciones_carga_c04_A3.csv`, `tanques_c04_A3.csv`, `autonomia_c04.{csv,txt}`, `valores_finales_C0.md`, `circulacion_*`, `evacuacion_c04.csv`) | Regenerados | Arreglo, cierre y circulación v14 |
| `salida_c2/C2_01_helice_tunel_v14`, `C2_02_linea_ejes_tunel_v14`, `C2_03_tunel_secciones_v14` (.dxf/.png); `revision_a4_v14_192.{txt,json}` (NUEVOS) | Esquemas finales y revisión | C2 final |

## 3. Tabla de archivos (C1)

| Archivo | Qué cambió | Por qué |
|---|---|---|
| `calculos/agente3/c1_122_aberturas.py` | Ángulos preliminares con C1 v14 (T 0,9741; asiento +0,096 m) y casco con vacío (`V14.CT.area_sumergida`) | Condición y casco v14 |
| `calculos/agente3/c1_141_francobordo.py` | Tpp/Tpr de C1/C2/C5 v14 (A4-179), asiento +0,096 m, T 0,974 | Francobordo y marcas |
| `calculos/agente3/c1_143_compartimentos.py` | Compartimientos con el vacío restado (E1 −0,35 m³, E2 −0,08 m³ a cubierta; A4-177: −0,34 / −0,072); Tpp/Tpr v14; ∇ de averías 34,404 t | HSC cap. 2/Anexo 8: permeables sin el túnel |
| `salida_c1/` (`arreglo_general_c1.json`, `aberturas*.csv/.txt`, `compartimentos_143.*`, `averias_143.csv`, `francobordo_141.*`, `marcado_142.txt`, `esq_*.png`, `esquemas_c1_spec.json`) | Regenerados desde el AG v14 (`c1_134`) | C1 v14 |
| **NO regenerados** (dependen de las condiciones de A4 o de A7) | `c1_121_modelo`, `c1_128_inclinacion_modelo` (leen `c1_condiciones_items.csv` v13), `c1_145_revision_averia` (W 32,908 fijo), `c1_113/115` (históricos) y todo `calculos/agente4/c1_*` | A4 corre el motor y `c1_salida` con `CascoTunel` y A4-179; A7 corre los 2 × 13 casos de avería |

## 4. Qué debe regenerar A4 (condiciones numéricas)

1. `c1_motor` / `c1_salida` con el casco de `calculos/agente3/c0_v14.py` (`CT`, d/D 4 %, α 12°, n ≥ 801) y las condiciones de A4-179; **un solo ajuste de A3**: seguridad en x **16,0** (no 17,0): `seg_x = 16.0` en `a4_174` (efecto: LCG −0,008 m, asiento C1 +9,6 → +9,9 cm, T sin cambio apreciable).
2. Tras eso, A3 re-corre `c1_121`, `c1_128`, `c1_145` con las nuevas `c1_condiciones_items.csv`.
3. A7: `calculos/agente7/c1/v02_hidro.py` lee `hidrostaticas_mar_1025.csv`: ahora **con vacío** (las v13 están en `*_sin_tunel.csv`).

## 5. Verificación (resultado de la regeneración)

- Hidrostática v14: T 0,9741 / asiento +9,6 cm / KMt 4,649 de A4 reproducidos con `CascoTunel` (diferencia < 0,1 mm y < 0,1 cm; L0, C1, C5, C7, E3-C5).
- Cadena A3 (arreglo + tanques de A4): C1 34,405 t / LCG 8,188 / KG 1,761 / asiento +10,0 cm / GMc 2,885 (A4: 34,404 / 8,184 / 1,768 / +9,6 / 2,882): la diferencia es la de v13 (A3 usa los centros del arreglo) más el corrimiento de seguridad (0,008 m).
- `verificaciones_c04.csv`: 143 filas; las filas no-«True» son las mismas 12 de v13 (aceptadas/«falta dato»), salvo «cobertura de hélice» que pasa a ser el cielo del túnel (0,124 m bajo C7 ≥ 0,05 m: cumple).
- Evacuación: central 125,4 s, pesimista 174,9 s (≤ 180 s; margen 5,1 s, igual que v13). Pasillos de 0,70 m, escapes (E3/E4/E2) y alojamiento sin cambio; R6e (servos) cumple (0,70 m).
- Huelgo punta–techo del túnel 0,042 m (nominal 0,040; tolerancia ±0,010 m: 20–33 %).

## 6. Corrección C0 «valores finales = V14C» (A3-209, 2026-12-09; pendientes_a3_v14.md)
- `calculos/agente3/c04_valores_finales.py`: l. 109 (LCG 8,176 m, asiento +9,9 cm, GMc 2,89 m) y rótulo de la fila «KB / BMt / KMt» (T 0,98 m sin asiento; el KMt con asiento del cierre es 4,654 m). `c1_141_francobordo.py` l. 84: solo comentario (+9,9 cm).
- `salida_c04/valores_finales_C0.md` regenerado: LCG 8,176 / 8,164 / 8,641 m; LCG-LCB -1,31 / -1,40 / +0,74 % Lw; asiento +9,9 / +10,6 / -5,3 cm; Tpp/Tpr 1,023/0,924 (plena), 0,915/1,020 (salida). Todo igual a `condiciones_v14.json` V14C.
- `arreglo_general.json`, `verificaciones_c04.csv` y circulación: sin cambios (ya con seguridad x 16,0; no dependen del cierre de A4).
- A5 debe refrescar en `entregables/C0/modelo/arreglo/`: `valores_finales_C0.md` (obligatorio); `verificaciones_c04.csv` y `arreglo_general.json` (sin cambio de contenido; confirmar identidad); `informe_C0.md` ya correcto (l. 326); revisar solo LEEME.
- A3-210: ratificación de A4-189 (trabe BH3 T80x4+40x5; anillos T140x6+50x8) en `decisiones_agente3.md`.

## 7. Cierre C4 v3 aplicado a C0 v14 (A3-222…224, 2026-12-09; ratificado con A4-208…215)

| Archivo | Qué cambió | Por qué |
|---|---|---|
| `calculos/agente3/c04_arreglo.py` | Cuna de balsa elevada 0,25 m a babor (x 14,75–16,0, \|y\| 1,60–2,30) con rampa 15° y portillos; puesto de reunión en crujía 3,90 m²; cofre de CO₂ en cubierta de popa (sale de E2); ESC_CAD x 18,20–18,80; nicho de cadena hasta x 19,06 (\|y\| 0,35); mástil Ø193,7×5 sin riostras, tope z 9,25; bloque de pesos C4 neto +981 kg absorbido por el margen | A3-216…221, A4-208…215 |
| `calculos/agente3/c06_circulacion.py` | Punto de balsa (15,35; −1,50), cofre y ESC_CAD; evacuación 174,9 / 125,4 s sin cambio | idem |
| `calculos/agente3/c4_cubierta_seguridad.py` | Planos C4_01, C4_03, C4_04: tubo de cadena x 18,96, bitas abatibles/brida, 7 humo + 4 otros factores + 6 pulsadores + 2 TV, 7 extintores (5 polvo + 2 CO₂), 3 bocas (x 1,8 popa), escalas 3 m, SART 2, pirotecnia 6/6/2 | A4-202…204, 214 |
| `calculos/agente3/c4_luces.py` | L6 z 4,15, L7 z 6,15, mástil Ø193,7, cuña −2°, verificaciones V14b/V15b/V19b; plano C4_02 | A4-209 |
| `calculos/agente3/c04_valores_finales.py` | LCG 8,211, KG 1,798, asiento 8,5 cm por popa, GMc 2,833 m (C1), C2/C5 de `c4_k1k9_v3.txt`; fila de cierre C4 (autonomía 367/306 MN [REF]) | A4-213/215 |
| `calculos/agente3/c4_222_ratificacion.py` y `salida_c4s/` | Revisión reproducible; 4 planos regenerados con cuadros | A3-222 |
| `salida_c04/` (`arreglo_general.json`, `verificaciones_c04.csv`, `circulacion_*`, `valores_finales_C0.md`, `resumen_c04.txt`) | Regenerados | idem |

**A5 debe refrescar** en `entregables/C0/modelo/arreglo/`: `arreglo_general.json`, `verificaciones_c04.csv`, `valores_finales_C0.md`, `circulacion_c06*.csv/txt/png`, `evacuacion_c04.csv`, `croquis_arreglo_c04.png`, `resumen_c04.txt`; y las copias de `salida_c4s` (4 planos C4_01…04 .dxf/.png, cuadros csv) y `informe_C0.md` (cuna, cofre, mástil, valores finales). **No regenerados:** `salida_c1/` y `c1_*` (A4: C1 no se regenera).

## 8. Cierre C4 v3.1 aplicado a C0 v14 (A3-225…231, 2026-12-10; ratificado con A4-216…223)

| Archivo | Qué cambió |
|---|---|
| `calculos/agente3/c04_arreglo.py` | `balsa` con tobogán estribor y portillos de ambas bandas; `epirb` (gabinete lateral estribor x 8,8–9,0, z 4,45–4,85); `escalas_embarco` 2 × 3,2 m; 3 verificaciones nuevas; notas BH5/ESC_CAD estancos y drenaje; pesos desde `c4_pesos_v3.json` v3.1 (+1 042 kg) |
| `calculos/agente3/c06_circulacion.py` | solo notas (evacuación 174,9 / 125,4 s sin cambio) |
| `calculos/agente3/c4_cubierta_seguridad.py` | planos C4_01/03/04: cadena gr. 2, remolque Ø24 104 kN 72 m, 4 estachas 72 m, bitón Ø219,1×10, EPIRB lateral, escalas 3,2 m, tobogán a estribor |
| `calculos/agente3/c4_luces.py` | L6 z 3,75, L7 z 5,75; V14b corregida; plano C4_02 |
| `calculos/agente3/c04_valores_finales.py` | LCG 8,226, KG 1,798, asiento 7,9 cm por popa, GMc 2,824; fila de cierre C4 v3.1 |
| `calculos/agente3/c4_225_ratificacion.py`, `salida_c4s/c4_225_ratificacion.txt` | revisión reproducible |

**A5 debe refrescar** en `entregables/C0/modelo/arreglo/`: `arreglo_general.json`, `verificaciones_c04.csv` (117 filas), `valores_finales_C0.md`, `circulacion_c06*.csv/txt/png`, `evacuacion_c04.csv`, `croquis_arreglo_c04.png`, `resumen_c04.txt`; copias de `salida_c4s` (4 planos C4_01…04 .dxf/.png, cuadros csv, `c4_luces_verificacion.*`) e `informe_C0.md` (cifras +1 042 kg, LCG 8,226, asiento 7,9 cm, L6/L7 3,75/5,75, EPIRB lateral, escalas 3,2 m, tobogán a estribor, tabla fondeo 7/94 vs ABS, certificados, inventario del CNSN, aislación 75,5 m²).

**Impacto en C3 (solo listado, C3 no se rehace):** refuerzo bajo estopor/molinete **73,6 kN** (antes 52,7); molinete 41,4 kN; bitas de proa **65,4 kN por ramal** (antes 41); **bitón de popa 125 kN** (antes 78) con tubo Ø219,1×10; guías SWL ≤ 100 kN; refuerzo bajo el tobogán/portillo de estribor (simétrico al de babor). **A7/C1:** incluir la boca de drenaje de la caja de cadenas (con retención). **A4:** sumar +8 kg del tobogán en v3.2.

## 9. Cierre C5 aplicado a C0 v14 (A3-232…241, 2026-12-10; PROPUESTA pendiente de ratificación de A4-224…234)
| Archivo | Qué cambió |
|---|---|
| `calculos/agente3/c04_arreglo.py` | bloque C5 (+811 kg desde `salida_c5/c5_pesos_A3.json`, margen absorbe, Δ fijo); `sistemas_c5` en `arreglo_general.json` (componentes, 32 tuberías con rutas reales, 3 descargas al espejo) |
| `calculos/agente3/c06_circulacion.py` | componentes de C5 como obstáculos; R6c 0,65 m, R6d 0,61 m, R6e 0,62 m; evacuación 174,9 s sin cambio |
| `calculos/agente3/c04_valores_finales.py` | fuente K1–K9 = `salida_c5/c5_232_k1k9.txt`; asiento por LCG; fila «Cierre C5» |
| `calculos/agente3/c5_modelo.py`, `c5_232_revision.py`, `c5_232_k1k9.py`, `c5_dib.py`, `c5_planos.py` | modelo, recálculo, K1–K9, utilidad de dibujo y 4 planos |
| `calculos/agente3/salida_c5/` | `c5_232_revision.txt`, `c5_232_k1k9.txt/csv`, `c5_pesos_A3.json`, `c5_items_A3.csv`, `c5_rutas.csv`, `c5_penetraciones.csv`, 4 planos `C5_0x_*.dxf/.png` |

Cifras: neto C5 +811 kg (A4 +599); acumulado C4+C5 +1 853 kg = 50 % del margen (quedan 1,88 t = 7,5 % de la rosca sin margen); C1 LCG 8,129, KG 1,794, GMc 2,890, T 0,972, asiento ≈ 11,8 cm por popa; K1–K9 sin incumplimientos en 18 condiciones (mínimo GMc E3-C5 2,431; K8 +35,2°).

**A5 debe refrescar:** en `entregables/C0/modelo/arreglo/`: `arreglo_general.json`, `verificaciones_c04.csv`, `valores_finales_C0.md`, `circulacion_c06*.csv/txt/png`, `croquis_arreglo_c04.png`, `resumen_c04.txt`, copia de `salida_c5/` (4 planos) e `informe_C0.md` (+811 kg, +1 853 kg acumulados, LCG/KG/GMc/asiento nuevos, BA3 25 m³/h + banco, colector de cubierta, VA-1, descargas al espejo, [NV] listados).
- **C1 (A7):** 3 aberturas nuevas en el espejo (2×DN100 z 1,75 y 1×DN65 z 1,90, con retención de cierre positivo) en K8; llenado/venteo sin cambio de posición, venteo DN65; hidrantes H1/H2/H3 y subida de colector en cubierta; tablas GM/KG/LCG y hojas de condición con los valores nuevos; `E3_ESCAPE_GASES = FALTA`.
- **C2:** consumo/autonomía sin cambio (11,77 L/MN; 366/305 MN [REF]); carga de las PTO de BA1/BA2 sobre el motor [NV].
- **C3 (no se rehace, solo listado):** presión de prueba del tanque contra rebose por DN65 (13,2 kPa); interrupción del longitudinal y 0,30 y marco de los cajones de mar (+8 kg); apoyos y subida del colector de cubierta; pasamamparos (BH1 4, BH2 10, BH3 1); parche de ESC_MOT contra el tramo desmontable del bucle de descarga; BA3 + banco en E1 (+140 kg).
- **C4:** el sistema contra incendio de C4-15 (motobombas + 3 hidrantes, 0,110 t) se reemplaza por el de C5 (BA3 25 m³/h, colector de cubierta, VA-1, H1/H2/H3); CO₂ sin cambio.
- **Decisiones para Ana:** opción de BA3 (eléctrica con banco / diésel / baterías de arranque); colector de incendio en cubierta; escape de gases; criterio del margen 15 % ya incumplido.


### 9b. Cierre C5 ronda 2 aplicado (A3-242…244, 2026-12-10; ratificado con A4-235…242; observación de acceso bajo el escape abierta)
Neto C5 **+797 kg sin escape + 200 kg de escape = +997 kg** (canónico A4 v2); acumulado C4+C5 +2 039 kg = 55 % del margen (quedan 1,69 t = 6,8 %); C1 LCG 8,099, KG 1,796, GMc 2,907, asiento 12,9 cm por popa; K1–K9 sin incumplimientos (K8 +33,8°; mín. GMc E3-C5 2,447).
| Archivo | Qué cambió |
|---|---|
| `calculos/agente3/c5_modelo.py` | VF en línea (x 6,60–6,82, z 0,31–0,53); R_A 4,9 m; ápice R_D z 2,00; BL/MAN_L x 3,00–3,35; I_BA3 z 2,25; F_T |y| 1,66; escape DN250 `E_ESC_E/B` (34 tuberías) |
| `calculos/agente3/c5_242_revision.py`, `c5_242_k1k9.py` | revisión independiente (escape, contrapresión, interferencias, pesos v2) y K1–K9 |
| `calculos/agente3/c04_arreglo.py` | pesos v2; `sistemas_c5.escape`, ápice, VF; 5 verificaciones C5 (122 filas) |
| `calculos/agente3/c06_circulacion.py` | obstáculos nuevos; R6d 0,64/0,70, R6c 0,65, R6e 0,62/0,70; nota de acceso bajo el escape |
| `calculos/agente3/c04_valores_finales.py` | fuente `c5_242_k1k9.txt`; fila «Cierre C5 v2» |
| `calculos/agente3/c5_planos.py`, `c5_dib.py`, `salida_c5/` | 4 planos regenerados (escape, VF, ápice, BL/MAN_L, canaletas); `v1_respaldo/` con la versión anterior; `c5_232_revision.py` queda como v1 (NO re-ejecutar) |
**A5 debe refrescar:** `arreglo_general.json`, `verificaciones_c04.csv` (122 filas), `valores_finales_C0.md`, `circulacion_c06*`, `croquis_arreglo_c04.png`, `resumen_c04.txt`, copia de `salida_c5/` e `informe_C0.md`. **C1/A7:** boca del escape (cuello de ganso z 2,90) en K8; `E3_ESCAPE_GASES` ya definido. **C3:** presión de prueba de TF con columna a z 3,08–3,39 m; pasamuros de camisa DN250 en BH1/BH2; descargas del espejo bajo la flotación final de avería. **Decide Ana:** opción de BA3, colector de cubierta, altura de boca y silenciador del escape, margen 15 %. **Pedido a A2:** guía de instalación del D16 MH (contrapresión máxima, temperatura de gas, silenciador).


### 9c. Cierre C5 ronda 3 CONVENCIONAL aplicado (A3-245…252, 2026-12-11; decisión de Ana; PROPUESTA de A3, pendiente de ratificación de A4 en A3-246/247)
Neto C5 **+919 kg sin escape + 366 kg de escape con waterlift = +1 285 kg** (A4 v3 +1 285); acumulado C4+C5 +2 327 kg = 62 % del margen (quedan 1,40 t = 5,6 %); C1 LCG 8,091, KG 1,795, GMc 2,914; K1–K9 sin incumplimientos en 18 condiciones (K8 +33,8°; mín. GMc E3-C5 2,453).
| Archivo | Qué cambió |
|---|---|
| `calculos/agente3/c5_modelo.py` | v3: sin BA3/BAT3/B_O3/I_RIS/I_BA3; BI1 (E1) y BI2 (E5, y 0,45–0,90); waterlift WL_E/B (|y| 0,85–1,27); escape a |y| 1,00 z 2,00; L_X/F_X_S por encima del escape (z 2,23/2,24); I_BI1/I_BI1B/I_BI2, escapes DN40, aspiraciones; 37 tuberías |
| `calculos/agente3/c5_245_revision.py`, `c5_245_k1k9.py` | revisión independiente y K1–K9 (v3); `c5_242_*` queda como v2, `c5_232_*` v1 (no re-ejecutar) |
| `calculos/agente3/c04_arreglo.py` | pesos v3; PANOL_E5_E partido en x 14,2–15,0 y 15,7–17,8; `sistemas_c5` v3 (2 descargas, waterlift, motobombas, ventilación E3); 4 verificaciones nuevas (126 filas aprox.) |
| `calculos/agente3/c06_circulacion.py` | BI2 como obstáculo de N3; R6e servo E 0,62 / BI1 0,74; R10a 0,61; nota de acceso al escape cerrada; evacuación 174,9 / 125,4 s sin cambio |
| `calculos/agente3/c04_valores_finales.py` | fuente `c5_245_k1k9.txt`; fila «Cierre C5 v3 convencional» |
| `calculos/agente3/c5_planos.py`, `salida_c5/` | 4 planos regenerados (C5_01 escape/cruces, C5_02 waterlift y 2 descargas, C5_03 L_X, C5_04 BI1/BI2 con detalle E5, aisladoras, 380 kPa); `c5_aberturas_C1_v3.csv`; respaldo v2 en `salida_c5/v2_respaldo/` |
**A5 debe refrescar** en `entregables/C0/modelo/arreglo/`: `arreglo_general.json`, `verificaciones_c04.csv`, `valores_finales_C0.md`, `circulacion_c06*.csv/txt/png`, `croquis_arreglo_c04.png`, `resumen_c04.txt`, la copia de `salida_c5/` (4 planos .dxf/.png, `c5_rutas.csv`, `c5_penetraciones.csv`, `c5_pesos_A3.json`, `c5_items_A3.csv`, `c5_245_*`) e `informe_C0.md` (BI1/BI2 sin BA3/banco, achique eléctrico, escape con waterlift a |y| 1,00, +1 285 kg, +2 327 kg acumulados, LCG/KG/GMc/asiento nuevos, ventilación E3, pañol de estribor partido).
- **C1 (A7):** 2 × DN100 del espejo (sin DN65), boca del escape a |y| 1,00, escapes DN40 y ventilaciones de BI1/BI2, tomas ampliadas y salidas de aire de E3 (`c5_aberturas_C1_v3.csv`); BI2 con válvula de fondo DN65 bajo flotación en E5. **C3:** pasacubiertas de BI1 y BI2, peso local 146 kg c/u, presión de prueba de TF (sin cambio). **C4:** el sistema de incendio de C4-15 se reemplaza por BI1/BI2 + colector de cubierta; CO₂ sin cambio. **Decide Ana:** altura de boca del escape, margen 15 %.
**Ajustes 3b (A3-253…255, tras A4-249…252):** (1) L_X/L_TS/F_X_S/F_X_R a z 2,26 (F_X_S 2,25 en x 5,32): ≥ 0,05 m al escape y al cielo, tramos continuos sin juntas, camisa de escape estanca; (2) E3_TOMA era 0,437 m² BRUTO: sube a 0,95 x 0,66 = 0,627 bruto (0,439 neto con persiana 70 %) c/u; salidas 0,33 bruto (0,46 m² neto total < 0,58) pendientes de A4/A7; `c5_aberturas_C1_v3.csv` y `c04_arreglo.py` actualizados; (3) alarma TSH/FSL en el codo-mezclador (C5_02). Planos C5_01…04 regenerados. K1–K9 sin cambio. A5 debe refrescar `arreglo_general.json` y la copia de `salida_c5/`.

### 9d. Cierre C5 v3.2 aplicado (A3-256…258, 2026-12-11; A4-253…259; PROPUESTA de A3, A4 revisa las salidas de aire)
Sin cambio de pesos ni centros (+1 285 kg; banda +728…+1 842 kg). Cambios: tomas de E3 0,95 × 0,685 (1,30 m² brutos, 0,91 netos); salidas de aire y 0,50–0,95 × z 3,55–4,55 (0,45 m² bruto c/u, 0,63 neto total; antes solapaban la escala exterior de babor); C5_04 con 400 kPa, 250 kPa en lanza (criterio propio de A4), BA1+BA2 = 32 m³/h = 66 % de la rotura DN100; `valores_finales_C0.md`: cruces a z 2,26, GMc 2,913 (A4) / 2,919 (A7) / 2,914 (A3), TCG −1,81 cm (A4 −1,88), 18 + 3 condiciones, banda nueva. Scripts: `c5_256_revision.py` (nuevo), `c04_arreglo.py`, `c04_valores_finales.py`, `c5_planos.py`; `salida_c5/c5_aberturas_C1_v3.csv`.
**A5 debe refrescar** en `entregables/`: `arreglo_general.json`, `verificaciones_c04.csv`, `valores_finales_C0.md`, `resumen_c04.txt`, copia de `salida_c5/` (C5_04 .dxf/.png, `c5_aberturas_C1_v3.csv` -> `modelo/datos_a3/`, `c5_256_revision.txt`) e `informe_C0.md` (C5-42, 400 kPa, ventilación de E3 con áreas brutas/netas, TCG, banda). **C1/A7:** aberturas de E3 (`c5_aberturas_C1_v3.csv`), z_inf sin cambio.
