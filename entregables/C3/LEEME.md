# Entregable C3 – Diseño de la Estructura (independiente de C0, C1 y C2)

Estado: propuesta preliminar para la alumna. Regla ABS HSC 2013 Part 3; valores canónicos v14.1 de A4-188 (n_cg 2,496 g, servicio costero) sobre la base C0 v14 (motor D16 MH real, ejes paralelos, túnel parcial). Carátula y rótulos con [completar].

| Carpeta | Contenido |
|---|---|
| `informe/` | `informe_C3.docx` (Word), `informe_C3.pdf`, `informe_C3.md` (fuente generada), `figuras/` |
| `planos/` | `C3_01` plan de fondo (A1 1:30), `C3_02` plan de cubierta (A1 1:30), `C3_03` sección #14 (A2 1:20), `C3_04` sección #30 (A2 1:20), `C3_05` mamparo BH3 #20 (A2 1:20), `C3_07` detalles de soldadura (A2 1:1): cada uno en `.dxf` (AutoCAD, capas `C3-*`), `.pdf` y `.png` |
| `cuaderno_soldadura/` | `cuaderno_uniones_C3.docx/.pdf/.md` (informe del cuaderno), `cuaderno_uniones_C3.csv` (U1–U24) |
| `modelo/normativa_adjunta/` | texto de la regla ABS HSC 2013 (`ABS_HSC_estructura.txt`) |
| `modelo/datos/` | resultados canónicos de A4 (`c3_salida`, v14.1) y del A3 (arreglo, plano de túnel de referencia) |
| `modelo/programas/` | copia de los programas de A4 (`c3_*.py`); se ejecutan desde `calculos/agente4/` |
| `modelo/fuentes_adjuntas/` | fichas F55–F60 y F62 |
| `scripts/` | generadores de planos e informe |

Regenerar (desde `scripts/`): `python3 gen_secciones.py && python3 gen_planos_generales.py && python3 gen_cuaderno.py && python3 gen_informe_md.py && python3 genera_informe_c3.py`, y convertir con `soffice --headless --convert-to pdf` los dos `.docx`. Los scripts leen `calculos/agente4/c3_salida` y `calculos/agente3` sin transcribir valores a mano en las tablas.

Declaración de método: fórmulas de la regla aplicadas en Python; sin elementos finitos. Limitaciones: Part 2 y Part 4 de ABS no disponibles; propiedades de ZAT de F57; figuras 3–5 de 3-2-2 ilegibles (F_D = F_V = 1,0 como cota); espesores comerciales > 8 mm sin catálogo [NV]. Todo [NV]/[EST]/[REF] está rotulado; no se usó ninguna regresión con R² < 0,8.

Pendientes señalados en el informe (sección 13): trabe de BH3 (T80x4+40x5 en v14.1 contra T70x4+40x6 en el CSV de cierre), σa del pandeo de cubierta (34,8 contra 40,2 N/mm²), anillos del túnel (−6 %), catálogo > 8 mm.
