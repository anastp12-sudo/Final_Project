# Entregable C5 – Sistemas auxiliares de máquinas (combustible, refrigeración, lubricación, achique/lastre/incendio)

Estado: propuesta para la alumna (versión **C5 v3.1**, 2026-12-11, «la opción más convencional y sin complicaciones»). Cifras canónicas de `valores_canonicos_C5.md` (v3.1, A4) y decisiones A4-243…252 / A3-245…255 (A3-253…255 a la espera de la revisión de A4). La sección C5 de A7 disponible (C5-V01…V32) es la de la **v2**: se incorpora en la sección 14 como histórica, con la tabla de qué sigue vigente; **no existe aún verificación de A7 sobre la v3.1**. Carátula y rótulos de plano con [completar].

| Carpeta | Contenido |
|---|---|
| `informe/` | `informe_C5.docx` (Word), `informe_C5.pdf`, `informe_C5.md` (fuente generada), `figuras/` |
| `planos/` | `C5_01_combustible`, `C5_02_refrigeracion`, `C5_03_lubricacion`, `C5_04_achique_lastre_incendio`: `.dxf` (AutoCAD, mm), `.pdf` vectorial (lado mayor 420 mm) y `.png` (220 dpi), con rótulo de entrega |
| `modelo/datos_a3/`, `datos_a4/`, `datos_a7/` | salidas de cálculo de A3 (rutas, penetraciones, ítems de peso, K1–K9), A4 (`valores_canonicos_C5.md`, `c5_01…c5_06`, `c5_r2_*`, `c5_k1k9_v2`) y A7 |
| `modelo/programas_a3/`, `programas_a4/` | copia de los programas (se ejecutan desde `calculos/`; no son autocontenidos) |
| `scripts/` | generadores de planos e informe, texto fijo `texto_c5.md` y scripts de refresco de C0–C4 |

Regenerar (desde `scripts/`): `python3 gen_planos_c5.py && python3 gen_informe_md.py && python3 genera_informe_c5.py` y convertir con `soffice --headless --convert-to pdf informe_C5.docx` (en `informe/`). `gen_informe_md.py` completa las tablas desde los CSV/TXT y toma la sección C5 de `equipo/verificaciones_agente7.md`.

Método: física elemental y normas (Código NGV/HSC 2000 cap. 7 y 10, Ord. 5/03 Ap. I 1.3.13, Ord. 4-17, 7/94, 3/18; Ord. 3/79 sin requisitos de sistemas); **ninguna regresión** (R² n/a). Todo [NV]/[EST]/[REF] está rotulado.

**Resueltas por el pedido de la alumna (sección 11):** 2 motobombas diésel BI1 (E1) / BI2 (E5) a 380 kPa en lugar de BA3 con banco, achique eléctrico 24 V sin toma de fuerza, colector de cubierta con aisladoras, escape húmedo con waterlift en E1 a |y| 1,00, descargas 2 × DN100. Neto +1 285 kg, C4 + C5 +2 327 kg (62 % del margen; quedan 5,6 %), LCG 8,091, KG 1,795, asiento 13,2 cm. **Siguen abiertas:** altura de la boca del escape y margen del 15 % (incumplido desde C4). **Para A4:** revisar A3-253…255; la frase de C5-42 («BA1 + BA2 lo igualan») ya no vale con bombas de 16 m³/h (el informe 6.2 trae la corrección); recuento de 144 criterios / 16 condiciones frente a 18 condiciones.
**Pendientes [NV]:** Ord. 1/20, 3/05, 8/99, MARPOL, ABS HSC Parte 4, ISO 15540/15541, fichas D16 MH, ZF 2050 A, motobomba, waterlift y bomba de achique, simbología de cátedra.

Limitaciones de los planos: la simbología es ISO 10628-2/14617 simplificada (no la de cátedra); en la v3.1 los rótulos son los del dibujo de A3 (sin reposicionar; `MOVER` vacío en `gen_planos_c5.py`) y algunos textos permanecen cercanos entre sí; las notas [NV] del rótulo de entrega se actualizaron.

**Refresco de C0–C4:** `scripts/refresca_c0_c4_c5v31.py` reemplaza el anexo de la v2 por el de la v3.1 (C0 [Anexo J], C0_version_alumna [Anexo J], C1 [Anexo E], C2 [Anexo K], C3 [Anexo D] y C4 [Anexo B]; idempotente, marca `Coherencia con el cierre C5 v3.1`); `refresca_c0_c4_c5.py` queda como la v2 (no re-ejecutar). **Los generadores `gen_informe_md.py` de C1 y C2 sobrescriben su `.md`: si se corren, reaplicar `refresca_c1_c3_c4v31.py` y luego `refresca_c0_c4_c5v31.py`.** Con la v3.1 también se regeneraron los planos de arreglo general y de circulación de C0 y C0_version_alumna (`gen_rutas_v14.py`, `planos_*.py`, `regenera_planos_alumna.py --run`) y se actualizó `C0/modelo/arreglo/` (`actualiza_modelo_c0.py`). Respaldos de la v2: `scripts/texto_c5_v2_respaldo.md`, `scripts/gen_planos_c5_v2_respaldo.py`.

`modelo/`: copia fresca de `calculos/agente3/salida_c5/` (datos y `c5_245_*`), `calculos/agente4/c5_salida/` (`valores_canonicos_C5.md` v3.1 y respaldos v1, v2, v3; `c5_07_pesos_v3`, `c5_r3_*`, `c5_k1k9_v3`) y de los programas de A3 y A4; `datos_a7/` es de la verificación de la v2.
