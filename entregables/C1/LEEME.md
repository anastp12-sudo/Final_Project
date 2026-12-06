# Entregable C1 – Cuadernillo de Estabilidad (independiente de C0)

| Carpeta | Contenido |
|---|---|
| `informe/` | `informe_C1.docx` (Word), `informe_C1.pdf`, `informe_C1.md` (fuente), `figuras/` (GZ por condición, KN, KG límite, hidrostáticas, etc.) |
| `planos/` | `C1_01_marcado_francobordo` y `C1_02_aberturas_tanques` (.dxf AutoCAD, .pdf vectorial, .png). Hoja A3 a escala 1:75; el PDF se exporta en A3 exacto, sin reducción |
| `modelo/` | programa propio de estabilidad (`motor/`), resultados (`datos/`), arreglo, aberturas, tanques y casco IGES (`arreglo/`), `LEEME_Maxsurf.md` |
| `scripts/` | generación de gráficos, planos e informe |

Regenerar (desde `scripts/`): `python3 gen_graficos.py && python3 gen_planos.py && python3 gen_informe_md.py && python3 genera_informe_c1.py` y convertir el .docx a PDF con LibreOffice. Los scripts leen `calculos/agente3/salida_c1` y `calculos/agente4/c1_motor/salida`, `c1_salida` (no transcriben cifras a mano, salvo las citadas de decisiones A3/A4 y fuentes F29–F44).

**Método:** Maxsurf Stability no disponible; programa Python propio validado (casos analíticos, C0 y verificación independiente). Herramientas: Python, LibreOffice y Claude (Anthropic) como asistencia en redacción, cálculo y verificación.
**Regla operativa:** GMc ≥ 2,15 m o KGv ≤ KG límite seguro(Δ) − 0,10 m (Δ 26–34 t, LCG 8,0–8,8 m); GM canónico = KMt propio − KGv (C5: 2,310 m; la pendiente de GZ difiere ±1 %); centroide del viento a 2,46 m sobre la base (1,51 m sobre la flotación; brazo a T/2 = 1,98–1,99 m); agua dulce: Δ_dulce = 0,9756 Δ, calado +1,1 cm, línea D 11 mm.
**Pendientes de la alumna:** texto completo de la Ord. 29/71; aprobación de la Prefectura del criterio alternativo (1/16 Ag. 2 1.2.2) y del apartamiento de la marca de francobordo (HSC 2.9.2.1); datos de la carátula; prueba de inclinación real; corrida en Maxsurf. Hs post-avería: 1,4 m conservador (rango 1,4–1,7 m, desacuerdo A3/A4 abierto).
