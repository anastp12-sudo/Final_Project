# Planos C0 FINAL v13 (Agente 5)

Generados por `entregables/C0/scripts/planos_comun.py`, `planos_lineas.py`, `planos_arreglo.py` y `planos_secciones.py` (ezdxf 1.4, DXF R2010, matplotlib para PDF/PNG).
Modelo en mm reales; la hoja se imprime a escala 1:50 (el PDF vectorial tiene el tamaño de hoja a esa escala: A2 594x420 y A1 841x594 mm). Los PNG son de 220 dpi; `vistas/` contiene recortes por vista (usados en el informe).

| Plano | Archivos | Contenido |
|---|---|---|
| C0-PL-01 Plano de líneas (A2, 1:50) | `C0_plano_lineas.dxf/.pdf/.png` | perfil con buttocks y líneas de agua, semi-planta, plano de cuadernas, tabla de offsets, datos de forma (hidrostática de referencia T = 0,98 m (34,55 t, LCB 8,345 m) y condición de diseño v13 32,91 t / T 0,952 m en Lw/2 con asiento; casco con astilla de proa P1 y p_c 1,3), rótulo |
| C0-AG-01 Arreglo General (A1, 1:50) | `C0_arreglo_general.dxf/.pdf/.png` | perfil, planta de cubierta, bajo cubierta, cabina y techo; mamparos; niveles de piso (cabina 2,95 m, umbral 494/484 mm; alojamiento E4 +0,36 m; cocina y toilette bajo cubierta en E4); figuras humanas de 1,75 m (de pie, sentada y agachada en E1/E2); escaleras con peldaños y pasamanos (ESC_SM 51,3°, ESC_ALOJ 59,3°) y escalas verticales; escapes 0,70 x 0,70 m; 2 cuchetas, cocina (estribor) y toilette (babor) en E4 (la cabina solo tiene butacas, consola y pasillos); puertas 1,95 m que abren hacia afuera; hongos de ventilación; motores 2 × 551 kW [NV] con caja a z = 0,70 m y reductor angular, ejes a 7,8° con hélices Ø 0,90 m; parabrisas a 15° con visera y vidrio 12+12; parche de cubierta de 2,20 × 1,30 m con cáncamos (SWL ≥ 2 t); tanque de combustible de 4 315 L; pañol E5 con chaflán de fondo desde x 16,35 y caja de cadenas en dos cajas (A3-118); 11 butacas; áreas de embarco 39,4 / 25,3 m²; tapas enrasadas (única brazola de 450 mm en la salida de techo); cuadros de características (valores canónicos v13), tanques, niveles, simbología y abreviaturas; rótulo |
| C0-CI-01 Pruebas de circulación (A0, 1:40) | `C0_plano_circulacion.dxf/.pdf/.png` (+ recortes `vistas/C0_plano_circulacion_*.png`; script `planos_circulacion.py`) | un nivel por vista (cubierta, cabina, alojamiento, pañol, techo, sala de máquinas operación/servicio), perfil de alturas, rutas R1…R12 con flechas y ancho mínimo acotado, figuras humanas a escala, escaleras y tapas abiertas, evacuación R8 (120/162 s [EST]), tabla de rutas (85 filas: 76 cumplen, 9 aceptadas; trazas v13 en `scripts/datos_circ/rutas_a3_v13.json`, generadas por `scripts/gen_rutas_v13.py`) |
| C0-AG-02 Cortes transversales (A2, 1:50) | `C0_secciones_arreglo.dxf/.pdf/.png` | cortes A-A (x = 8,2 m: sala de máquinas, cabina), B-B (x = 10,55 m: butacas, puertas, umbral) y C-C (x = 11,2 m: alojamiento con cuchetas, pasillo rebajado y tanques bajo cuchetas) con persona de 1,75 m, pisos y niveles |

Capas: CASCO, ESTRUCTURA, EQUIPOS, TANQUES, COTAS, TEXTO, PERSONAS, EJES, ESCALERAS, SEGURIDAD, CUADERNAS, LINEAS_AGUA, BUTTOCKS, TABLA, MARCO.

## Fuentes de datos
- Casco: `calculos/agente3/casco.py`, `casco_params.json`, `salida_c03/offsets_semimangas.csv`.
- Arreglo: `calculos/agente3/salida_c04/arreglo_general.json` (piso de cabina 2,95 m, R-06; JSON v13 de A3, A3-118…120), `mamparos_espacios.csv`, `tanques_c04_A3.csv`, `verificaciones_c04.csv`.
- Valores: `equipo/decisiones_agente3.md`, `decisiones_agente4.md` (valores canónicos C0 v13), `calculos/agente3/salida_c04/valores_finales_C0.md` y `calculos/agente4/cierre_v13/salida/cierre_v13.txt`.

## Reservas
- Tanques como cajas recortadas por el casco; dimensiones de motor + reductor y forma del timón [EST].
- Las cotas son LINE + TEXT (no entidades DIMENSION).
- KG/GMt v13 (A4-91…97) ya incluyen el piso a 2,95 m.
- Los escapes y la altura libre se verifican en el informe (4-17 y analogía HSC/ISO).
