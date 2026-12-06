# Entregable C2 – Diseño de Propulsión (independiente de C0 y C1)

Estado: propuesta preliminar para la alumna. La propuesta v14 de C0 (peso, eje, izado, consumo) NO está aplicada. Carátula y rótulos de planos con [completar] (datos de la alumna). Base: C0 v13 + propuesta v14 no aplicada (informe, apartado 1.5). Los planos se insertan en el informe en hoja a medida, tamaño 1:1 (sin reducción), con escala gráfica en el rótulo.

| Carpeta | Contenido |
|---|---|
| `informe/` | `informe_C2.docx` (Word), `informe_C2.pdf`, `informe_C2.md` (fuente generada), `figuras/` (gráficos PNG) |
| `planos/` | `C2_01_esquema_dimensional_helice` (A2, 1:30), `C2_02_linea_ejes_sala_maquinas` (A3, 1:50, escala humana y niveles de piso), `C2_03_regimen_motor_helice` (A3, gráficos): cada uno en `.dxf` (AutoCAD, capas normalizadas), `.pdf` y `.png`; `img/` = imágenes referenciadas por el DXF de C2_03 |
| `modelo/datos/` | resultados canónicos copiados de `calculos/agente4/c2_salida` y `calculos/agente3/salida_c2` (CSV, TXT, JSON, DXF v2 de A3) |
| `modelo/programas/` | copia de los programas de cálculo de A4 (`c2_*.py`) y A3 (`agente3/c2_*.py`); se ejecutan desde `calculos/` (rutas relativas al repositorio) |
| `modelo/fuentes_adjuntas/` | fichas F07, F08, F19, F20, F22, F26, F45-F54 (fuentes usadas; resúmenes del Agente 2) |
| `scripts/` | generadores de gráficos, planos e informe |

Regenerar (desde `scripts/`): `python3 gen_graficos.py && python3 gen_plano_C2_01.py && python3 gen_plano_C2_02.py && python3 gen_plano_C2_03.py && python3 gen_informe_md.py && python3 genera_informe_c2.py`, y convertir el .docx a PDF con LibreOffice (`soffice --headless --convert-to pdf informe_C2.docx`). Los scripts leen los CSV de `calculos/agente4/c2_salida` y la serie B (`c2_serieB.py`, F51) sin transcribir valores a mano en las tablas generadas; `esquema_geom.py` es copia de la geometría de A3-158 con eje 105 mm.

Declaración de método: cálculos propios en Python; serie B con los coeficientes de F51; sin software comercial. Todo [NV] (no verificado) y [EST] (estimado) está rotulado; las regresiones sin R² informado figuran como "referencia / orden de magnitud".

Falta de la alumna: apunte de cátedra de performance, diagrama de Burrill / Gawn, curvas y rating completos del D16 MH, ficha de rendimiento y descenso del ZF 2050 A, UR M68 original y confirmación de clase del eje (C3), decisión sobre la propuesta v14 de C0.
