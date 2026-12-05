# Planos C0 (Agente 5)

Generados por `entregables/C0/scripts/planos_comun.py`, `planos_lineas.py`, `planos_arreglo.py` y `planos_secciones.py` (ezdxf 1.4, DXF R2010, matplotlib para PDF/PNG).
Modelo en mm reales; la hoja se imprime a escala 1:50 (el PDF vectorial tiene el tamaño de hoja a esa escala: A2 594x420 y A1 841x594 mm). Los PNG son de 220 dpi; `vistas/` contiene recortes por vista (usados en el informe).

| Plano | Archivos | Contenido |
|---|---|---|
| C0-PL-01 Plano de líneas (A2, 1:50) | `C0_plano_lineas.dxf/.pdf/.png` | perfil con buttocks y líneas de agua, semi-planta, plano de cuadernas, tabla de offsets, datos de forma (hidrostática de referencia T = 0,98 m y condición de diseño 35,23 t / 0,978 m), rótulo |
| C0-AG-01 Arreglo General (A1, 1:50) | `C0_arreglo_general.dxf/.pdf/.png` | perfil, planta de cubierta, bajo cubierta, cabina y techo; mamparos; niveles de piso (cabina 2,95 m, umbral 495/492 mm); figuras humanas de 1,75 m (de pie, sentada y agachada en E1/E2); escaleras; 11 butacas; áreas de embarco 39,4 / 25,3 m²; tapas enrasadas (única brazola de 450 mm en la salida de techo); cuadros de características (valores canónicos), tanques, niveles, simbología y abreviaturas; rótulo |
| C0-AG-02 Cortes transversales (A2, 1:50) | `C0_secciones_arreglo.dxf/.pdf/.png` | cortes A-A (x = 8,2 m: sala de máquinas, cabina) y B-B (x = 10,55 m: butacas, puertas, umbral) con persona de 1,75 m, pisos y niveles |

Capas: CASCO, ESTRUCTURA, EQUIPOS, TANQUES, COTAS, TEXTO, PERSONAS, EJES, ESCALERAS, SEGURIDAD, CUADERNAS, LINEAS_AGUA, BUTTOCKS, TABLA, MARCO.

## Fuentes de datos
- Casco: `calculos/agente3/casco.py`, `casco_params.json`, `salida_c03/offsets_semimangas.csv`.
- Arreglo: `calculos/agente3/salida_c04/arreglo_general.json` (el JSON conserva el piso de cabina en 3,05 m; los scripts de plano aplican 2,95 m, R-06), `mamparos_espacios.csv`, `tanques_c04_A3.csv`.
- Valores: `equipo/decisiones_agente3.md`, `decisiones_agente4.md` (valores canónicos C0).

## Reservas
- Tanques como cajas recortadas por el casco; dimensiones de motor + reductor y forma del timón [EST].
- Las cotas son LINE + TEXT (no entidades DIMENSION).
- KG/GMt canónicos corresponden al piso a 3,05 m (bajar a 2,95 m reduce el KG ≈ 0,02 m; recálculo pendiente).
