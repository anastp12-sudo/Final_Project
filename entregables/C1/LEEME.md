# Entregable C1 – Cuadernillo de Estabilidad (versión v14; independiente de C0)

| Carpeta | Contenido |
|---|---|
| `informe/` | `informe_C1.docx` (Word), `informe_C1.pdf`, `informe_C1.md` (fuente), `figuras/` (GZ por condición, KN, KG límite, hidrostáticas, etc.) |
| `planos/` | `C1_01_marcado_francobordo` y `C1_02_aberturas_tanques` (.dxf AutoCAD, .pdf vectorial, .png). Hoja A3 a escala 1:75; el PDF se exporta en A3 exacto, sin reducción |
| `modelo/` | programa propio de estabilidad (`motor/`), resultados (`datos/`), arreglo, aberturas, tanques y casco IGES (`arreglo/`), `LEEME_Maxsurf.md` |
| `scripts/` | generación de gráficos, planos e informe |

Regenerar (desde `scripts/`): `python3 gen_graficos.py && python3 gen_planos.py && python3 gen_informe_md.py && python3 genera_informe_c1.py` y convertir el .docx a PDF con LibreOffice. Los scripts leen `calculos/agente3/salida_c1` y `calculos/agente4/c1_motor/salida`, `c1_salida` (no transcriben cifras a mano, salvo las citadas de decisiones A3/A4 y fuentes F29–F44).

**Método:** Maxsurf Stability no disponible; programa Python propio validado (casos analíticos, C0 y verificación independiente). Herramientas: Python, LibreOffice y Claude (Anthropic) como asistencia en redacción, cálculo y verificación.
**Versión v14 (2026-12-09):** casco con túnel parcial de hélice y ejes paralelos a crujía (decisión de Ana), hélice Ø 1,00 m, 2 × D16 MH + ZF 2050 A; Δ de plena carga 34,404 t (T 0,974 m, asiento +9,9 cm). Reemplaza a la emisión del 2026-12-06 (v13, Δ 32,908 t), que se conserva solo como histórico en el Anexo C del informe (`modelo/datos/c1_v14_antes_ahora.md`).
**Regla operativa:** GMc ≥ 2,30 m o KGv ≤ KG límite seguro(Δ) − 0,10 m (Δ 26–35 t, LCG 8,0–8,8 m; 2,30 m cubre el requerido de 2,254–2,272 m en agua dulce, A4-187 / A3-207); GM canónico = KMt propio − KGv (C5: 2,506 m; la pendiente de GZ difiere ±1 %); centroide del viento a 2,46 m sobre la base; agua dulce: Δ_dulce = 0,9756 Δ, línea D a +11 mm.
**Pendientes de la alumna:** texto completo de la Ord. 29/71; aprobación de la Prefectura del criterio alternativo (1/16 Ag. 2 1.2.2) y del apartamiento de la marca de francobordo (HSC 2.9.2.1); datos de la carátula; prueba de inclinación real; corrida en Maxsurf. Hs post-avería declarado **1,5 m** (cálculo 1,61–1,68 m; carta H-5099 de Ana, F62, solo como referencia / orden de magnitud). Decisión de Ana pendiente: subir la cota de escotillas/escobenes para Hs 2,0 m (no aplicado) y, opcional, elevar el llenado de combustible 0,10 m.
