# Entregable C5 – Sistemas auxiliares de máquinas (combustible, refrigeración, lubricación, achique/lastre/incendio)

Estado: propuesta preliminar para la alumna (versión C5 v2, 2026-12-10). Cifras canónicas de `valores_canonicos_C5.md` (v2, A4) y decisiones A3-232…244 / A4-224…242 (ratificadas entre A3 y A4). La sección C5 de A7 (C5-V01…V32) está incorporada en la sección 14. Carátula y rótulos de plano con [completar].

| Carpeta | Contenido |
|---|---|
| `informe/` | `informe_C5.docx` (Word), `informe_C5.pdf`, `informe_C5.md` (fuente generada), `figuras/` |
| `planos/` | `C5_01_combustible`, `C5_02_refrigeracion`, `C5_03_lubricacion`, `C5_04_achique_lastre_incendio`: `.dxf` (AutoCAD, mm), `.pdf` vectorial (lado mayor 420 mm) y `.png` (220 dpi), con rótulo de entrega |
| `modelo/datos_a3/`, `datos_a4/`, `datos_a7/` | salidas de cálculo de A3 (rutas, penetraciones, ítems de peso, K1–K9), A4 (`valores_canonicos_C5.md`, `c5_01…c5_06`, `c5_r2_*`, `c5_k1k9_v2`) y A7 |
| `modelo/programas_a3/`, `programas_a4/` | copia de los programas (se ejecutan desde `calculos/`; no son autocontenidos) |
| `scripts/` | generadores de planos e informe, texto fijo `texto_c5.md` y scripts de refresco de C0–C4 |

Regenerar (desde `scripts/`): `python3 gen_planos_c5.py && python3 gen_informe_md.py && python3 genera_informe_c5.py` y convertir con `soffice --headless --convert-to pdf informe_C5.docx` (en `informe/`). `gen_informe_md.py` completa las tablas desde los CSV/TXT y toma la sección C5 de `equipo/verificaciones_agente7.md`.

Método: física elemental y normas (Código NGV/HSC 2000 cap. 7 y 10, Ord. 5/03 Ap. I 1.3.13, Ord. 4-17, 7/94, 3/18; Ord. 3/79 sin requisitos de sistemas); **ninguna regresión** (R² n/a). Todo [NV]/[EST]/[REF] está rotulado.

**Decisiones abiertas para la alumna:** BA3 (eléctrica con banco / diésel / baterías de arranque), colector de incendio sobre cubierta, altura de boca y silenciador del escape, margen del 15 % incumplido (queda 6,8 %), acceso a gatas bajo el escape.
**Pendientes [NV]:** Ord. 1/20, 3/05, 8/99, MARPOL, ABS HSC Parte 4, ISO 15540/15541, fichas D16 MH y ZF 2050 A, simbología de cátedra.

Limitaciones de los planos: la simbología es ISO 10628-2/14617 simplificada (no la de cátedra); los rótulos superpuestos de C5_02 y C5_04 se reposicionaron en `gen_planos_c5.py` sin cambiar su contenido; algunos textos del dibujo de A3 permanecen cercanos entre sí.

**Refresco de C0–C4:** `scripts/refresca_c0_c4_c5.py` (anexo de coherencia con C5 v2 en C0 [Anexo J], C0_version_alumna [Anexo J], C1 [Anexo E], C2 [Anexo K], C3 [Anexo D] y C4 [Anexo B]; idempotente, marca `Coherencia con el cierre C5 v2`). **Los generadores `gen_informe_md.py` de C1 y C2 sobrescriben su `.md`: si se corren, reaplicar `refresca_c1_c3_c4v31.py` y luego este script.**
