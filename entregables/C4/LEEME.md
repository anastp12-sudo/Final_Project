# Entregable C4 – Seguridad del Equipo (independiente de C0 a C3; coherente con C0 v14 + cierre C4 v3)

Estado: propuesta preliminar para la alumna. Cifras canónicas de `valores_canonicos_C4.md` (v3, A4, 2026-12-09) y decisiones A3-216…224 ratificadas con A4-208…215. Carátula y rótulos con [completar]. Fuentes F63–F72.

| Carpeta | Contenido |
|---|---|
| `informe/` | `informe_C4.docx` (Word), `informe_C4.pdf`, `informe_C4.md` (fuente generada), `figuras/` |
| `planos/` | `C4_01_fondeo_amarre`, `C4_02_luces_marcas`, `C4_03_incendio`, `C4_04_salvamento`: cada uno en `.dxf` (AutoCAD, mm; capas del dibujo de A3), `.pdf` vectorial (hoja de 420 mm de lado mayor) y `.png` (220 dpi) |
| `modelo/datos_a4/` | salidas de A4 (`valores_canonicos_C4.md`, `c4_fondeo`, `c4_incendio`, `c4_salvamento`, `c4_k1k9_v3`, `c4_reconciliacion_v3`, `c4_mastil_modos`, …) |
| `modelo/datos_a3/` | cuadros CSV de A3 (fondeo/amarre, luces, incendio, salvamento), verificación de luces y de disposición, ratificación A3-222 |
| `modelo/programas_a3/`, `modelo/programas_a4/` | copia de los programas de cálculo y de dibujo (se ejecutan desde `calculos/`; no son autocontenidos) |
| `scripts/` | generadores de planos e informe |

Regenerar (desde `scripts/`): `python3 gen_planos_c4.py && python3 gen_informe_md.py && python3 genera_informe_c4.py`, y convertir con `soffice --headless --convert-to pdf informe_C4.docx`. `gen_informe_md.py` lee los CSV de `calculos/agente3/salida_c4s/` y, si existe, la sección C4 de `equipo/verificaciones_agente7.md` (sección 9 del informe); el texto fijo está en `scripts/texto_c4.md`.

Método: normativa y física elemental; **ninguna regresión** (R² n/a). Todo [NV]/[EST]/[REF] está rotulado en el informe (sección 7: 14 pendientes).

Limitaciones del plano (a resolver por A3/la alumna): (1) los símbolos A.1116(30)/A.952(23) son **esquemáticos [NV]** (F71/F72: se obtuvieron códigos, no figuras); (2) el cuadro dibujado en los planos C4_03 y C4_04 abrevia las descripciones (el CSV de A3 las trunca): el texto completo está en las tablas 4.7 y 5.4 del informe; (3) los PDF/PNG se renderizan desde el DXF con ezdxf (colores de capa del dibujo de A3).

Actualización de C0 a C3 con el cierre C4 v3: `scripts/refresca_c0_c4v3.py` (cuerpo y Anexo I de C0 y C0_version_alumna) y `scripts/refresca_c1_c3_c4v3.py` (anexos de coherencia en C1, C2 y C3); C0 regenerado con `entregables/C0/scripts/planos_*.py`, `actualiza_modelo_c0.py` y `figuras_c0.py`. Las tablas de C1/C2/C3 conservan los valores v14 base; el anexo de cada informe da los valores C4 v3.
