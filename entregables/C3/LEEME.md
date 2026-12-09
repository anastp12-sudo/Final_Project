# Entregable C3 – Diseño de la Estructura (independiente de C0, C1 y C2)

Estado: propuesta preliminar para la alumna. Regla ABS HSC 2013 Part 3; resultados canónicos C3 v14.2 (n_cg 2,496 g, servicio costero) sobre la base C0 v14, C1 v14 y C2 v14 (motor D16 MH real, ejes paralelos, túnel parcial). Carátula y rótulos con [completar].

| Carpeta | Contenido |
|---|---|
| `informe/` | `informe_C3.docx` (Word), `informe_C3.pdf`, `informe_C3.md` (fuente generada), `figuras/` |
| `planos/` | `C3_01` plan de fondo (A1 1:30), `C3_02` plan de cubierta (A1 1:30), `C3_03` sección #14 (A2 1:20), `C3_04` sección #30 (A2 1:20), `C3_05` mamparo BH3 #20 (A2 1:20), `C3_07` detalles de soldadura (A2 1:1): cada uno en `.dxf` (AutoCAD, capas `C3-*`), `.pdf` y `.png` |
| `cuaderno_soldadura/` | `cuaderno_uniones_C3.docx/.pdf/.md` (informe del cuaderno), `cuaderno_uniones_C3.csv` (U1–U24) |
| `modelo/normativa_adjunta/` | texto de la regla ABS HSC 2013 (`ABS_HSC_estructura.txt`) |
| `modelo/datos/` | resultados canónicos de cálculo (v14.2, copia de la ruta de cálculo del proyecto) y plano de túnel de referencia; no es autocontenido: los programas se ejecutan desde el proyecto |
| `modelo/programas/` | copia de los programas de A4 (`c3_*.py`); se ejecutan desde `calculos/agente4/` |
| `modelo/fuentes_adjuntas/` | fichas F55–F60 y F62 |
| `scripts/` | generadores de planos e informe |

Regenerar (desde `scripts/`): `python3 gen_secciones.py && python3 gen_planos_generales.py && python3 gen_cuaderno.py && python3 gen_informe_md.py && python3 genera_informe_c3.py`, y convertir con `soffice --headless --convert-to pdf` los dos `.docx`. Los scripts leen `calculos/agente4/c3_salida` y `calculos/agente3` sin transcribir valores a mano en las tablas.

Declaración de método: fórmulas de la regla aplicadas en Python; sin elementos finitos. Limitaciones: Part 2 y Part 4 de ABS no disponibles; propiedades de ZAT de F57; figuras 3–5 de 3-2-2 ilegibles (F_D = F_V = 1,0 como cota); espesores comerciales > 8 mm sin catálogo [NV]. Todo [NV]/[EST]/[REF] está rotulado; no se usó ninguna regresión con R² < 0,8.

Correcciones v14.2 (A4-189 / A3-210) aplicadas: trabe de BH3 T80×4+40×5 (+8,0 % con ℓ 1,50 m; +43 % con ℓ 1,30 m); σa del pandeo de cubierta 34,8 N/mm² (el 40,2 era de v14; se mantienen 6 mm); anillos del túnel T140×6+50×8 (túnel 223 kg, con arbotante 239 kg); casco 9 678 kg y casco + casilla 10 711 kg; alternativas ≤ 8 mm para cada pieza de 10/12 mm (informe sección 10.5). Pendientes (sección 13): criterio σa 0,85 σyw de mamparo [NV], decisión de cubierta 5 mm (−242 kg [EST], no adoptada), catálogo > 8 mm.
