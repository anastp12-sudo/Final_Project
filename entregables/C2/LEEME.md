# Entregable C2 – Diseño de Propulsión (versión v14; independiente de C0 y C1)

Estado: propuesta para la alumna sobre **C0 v14 / C1 v14**: ejes paralelos a crujía con **túnel parcial en el casco** (decisión de Ana, 2026-12-08), hélice B5-90 (Z 5, D 1,00 m, A_E/A_0 0,90, P/D 1,076, 770 rpm), 2 × D16 MH + ZF 2050 A, MCR requerida 1 118 kW (instalada 1 102 kW), autonomía 367 / 306 MN (banda 363-381), Δ 34,404 t. Reemplaza a la emisión del 2026-12-06 (C0 v13, sin túnel), que queda solo como historial (Anexos H e I del informe; `modelo/datos/historico_v13`). Cifras de potencia, hélice y autonomía: referencia / orden de magnitud. Carátula y rótulos con [completar].

| Carpeta | Contenido |
|---|---|
| `informe/` | `informe_C2.docx` (Word), `informe_C2.pdf`, `informe_C2.md` (fuente generada), `figuras/` |
| `planos/` | `C2_01_esquema_dimensional_helice` (A2, 1:25), `C2_02_linea_ejes_sala_maquinas` (A3, 1:50, escala humana y niveles de piso), `C2_03_tunel_secciones` (A3, 1:40): `.dxf` (AutoCAD, capas normalizadas), `.pdf` y `.png`. Geometría de los esquemas v14 de A3 (`calculos/agente3/salida_c2/C2_0x_*_v14`) |
| `modelo/datos/` | `c2_v14_*` (performance y régimen v14, de `scripts/perf_v14.py`); `v14/` (salidas de A4 y A3 del cierre v14); `historico_v13/` (emisión anterior) |
| `modelo/programas/` | `v14/` (programas de A4-172…188 y A3-187…192) e `historico_v13/` |
| `modelo/fuentes_adjuntas/` | fichas F07, F08, F16, F17, F19, F20, F22, F24, F25, F26, F45-F54, F62 |
| `scripts/` | `perf_v14.py`, `gen_graficos.py`, `gen_graficos_v14.py`, `gen_plano_C2_0x.py`, `gen_informe_md.py` (+ `v14/*.md` y `hist_tpl_0x.md`), `genera_informe_c2.py` |

Regenerar (desde `scripts/`): `python3 -I perf_v14.py && python3 -I gen_graficos.py && python3 -I gen_graficos_v14.py && python3 -I gen_plano_C2_01.py && python3 -I gen_plano_C2_02.py && python3 -I gen_plano_C2_03.py && python3 -I gen_informe_md.py && python3 genera_informe_c2.py`, y convertir el .docx a PDF con LibreOffice.

Declaración de método: cálculos propios en Python (modelo de A4 en solo lectura); serie B con los coeficientes de F51; sin software comercial. Todo [NV] y [EST] está rotulado; las regresiones sin R² informado figuran como "referencia / orden de magnitud".

Falta de la alumna: Burrill/Gawn y K de Keller bihélice, curvas y cárter del D16 MH, ficha del ZF 2050 A, UR M68 original y clase del eje (C3), masa de la hélice Ni-Al Ø 1,00, percentil/período de la carta H-5099 (F62), datos de carátula.
