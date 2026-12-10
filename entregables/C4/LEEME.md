# Entregable C4 – Seguridad del Equipo (independiente de C0 a C3; coherente con C0 v14 + cierre C4 v3.1: verificación contra las Ordenanzas PNA 7/94 y 3/18)

Estado: propuesta preliminar para la alumna (versión v3.1, 2026-12-10). Cifras canónicas de `valores_canonicos_C4.md` (v3.1, A4) y decisiones A3-216…231 ratificadas con A4-208…223. **Ronda 4:** el informe incluye la sección 7 (verificación contra Ord. 7/94 y 3/18: tabla 7/94 vs ABS vs adoptado, certificados requeridos, inventario del CNSN, cargas nuevas para C3) y la sección 8 (pendientes). Fuentes F63–F74 (F73 y F74: textos locales de las Ordenanzas 7/94 y 3/18). Carátula y rótulos con [completar]. Fuentes F63–F72.

| Carpeta | Contenido |
|---|---|
| `informe/` | `informe_C4.docx` (Word), `informe_C4.pdf`, `informe_C4.md` (fuente generada), `figuras/` |
| `planos/` | `C4_01_fondeo_amarre`, `C4_02_luces_marcas`, `C4_03_incendio`, `C4_04_salvamento`: cada uno en `.dxf` (AutoCAD, mm; capas del dibujo de A3), `.pdf` vectorial (hoja de 420 mm de lado mayor) y `.png` (220 dpi) |
| `modelo/datos_a4/` | salidas de A4 (`valores_canonicos_C4.md`, `c4_fondeo`, `c4_incendio`, `c4_salvamento`, `c4_k1k9_v3`, `c4_reconciliacion_v3`, `c4_mastil_modos`, …) |
| `modelo/datos_a3/` | cuadros CSV de A3 (fondeo/amarre, luces, incendio, salvamento), verificación de luces y de disposición, ratificación A3-222 |
| `modelo/programas_a3/`, `modelo/programas_a4/` | copia de los programas de cálculo y de dibujo (se ejecutan desde `calculos/`; no son autocontenidos) |
| `scripts/` | generadores de planos e informe |

Regenerar (desde `scripts/`): `python3 gen_planos_c4.py && python3 gen_informe_md.py && python3 genera_informe_c4.py`, y convertir con `soffice --headless --convert-to pdf informe_C4.docx`. `gen_informe_md.py` lee los CSV de `calculos/agente3/salida_c4s/` y, si existe, la sección C4 de `equipo/verificaciones_agente7.md` (sección 10 del informe; el informe de A7 verifica la v3, no la v3.1); el texto fijo está en `scripts/texto_c4.md`.

Método: normativa y física elemental; **ninguna regresión** (R² n/a). Todo [NV]/[EST]/[REF] está rotulado en el informe (sección 8: 22 pendientes, incluidos certificado de ancla/cadena, molinete ≥ 2 kW o certificado, poliamida Ø24 con B.S. ≥ 104 kN, consultas a Prefectura y margen remanente de 10,8 % frente al 15 % interno). **Rampa/portillo/tobogán a ambas bandas en lugar de una 2.ª balsa: propuesta, a confirmar por la alumna** (decisión de la coordinación de la sesión, no de la alumna).

Limitaciones del plano (a resolver por A3/la alumna): (1) los símbolos A.1116(30)/A.952(23) son **esquemáticos [NV]** (F71/F72: se obtuvieron códigos, no figuras); (2) el cuadro dibujado en los planos C4_03 y C4_04 abrevia las descripciones (el CSV de A3 las trunca): el texto completo está en las tablas 4.7 y 5.4 del informe; (3) los PDF/PNG se renderizan desde el DXF con ezdxf (colores de capa del dibujo de A3).

Actualización de C0 a C3: con el cierre C4 v3 se usaron `scripts/refresca_c0_c4v3.py` y `scripts/refresca_c1_c3_c4v3.py`; con la **v3.1** (ronda 4) se aplican, en este orden, `scripts/refresca_c0_c4v31.py` (cuerpo y Anexo I de C0 y C0_version_alumna: cifras de plena carga/salida/llegada, fondeo 7/94 vs ABS, certificados, inventario del CNSN, pendientes) y `scripts/refresca_c1_c3_c4v31.py` (reemplaza el anexo de coherencia de C1 [Anexo D], C2 [Anexo J] y C3 [Anexo C; nota de impacto con refuerzo bajo estopor 73,6 kN, bitas de proa 65,4 kN por ramal y bitón de popa 125 kN, sin rehacer los cálculos]). **Los generadores `gen_informe_md.py` de C1 y C2 sobrescriben su `.md`: si se corren, volver a ejecutar `refresca_c1_c3_c4v31.py`.** C0 se regeneró con `entregables/C0/scripts/planos_*.py` (cuadros del arreglo y del plano de líneas con valores v3.1), `actualiza_modelo_c0.py` y, para la versión de la alumna, `C0_version_alumna/_generacion/regenera_planos_alumna.py --run`; luego `genera_informe_*.py` y `soffice --headless --convert-to pdf`. Las tablas de C1/C2/C3 conservan los valores v14 base; el anexo de cada informe da los valores C4 v3.1.

**Cierre C5 v2 (2026-12-10):** se agregó el Anexo B «Coherencia con el cierre C5 v2» (incendio y achique coherentes con BA1–BA3, +2 039 kg acumulados) con `entregables/C5/scripts/refresca_c0_c4_c5.py`; el cuerpo y los planos de C4 no cambian.
