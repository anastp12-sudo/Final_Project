# Planos C0 (Agente 5)

Generados por `entregables/C0/scripts/planos_comun.py`, `planos_lineas.py` y `planos_arreglo.py` (ezdxf 1.4, DXF R2010, matplotlib para PDF/PNG).
Modelo en mm reales; la hoja se imprime a escala 1:50 (el PDF tiene el tamaño de hoja a esa escala: A2 594x420 y A1 841x594 mm).

| Plano | Archivos | Contenido |
|---|---|---|
| C0-PL-01 Plano de líneas (A2, 1:50) | `C0_plano_lineas.dxf/.pdf/.png` | perfil con buttocks y líneas de agua, semi-planta, plano de cuadernas (popa izq. / proa der.), pantoque, cubierta, Ppp/Ppr, línea base, flotación de diseño, cuadernas, tabla de offsets, datos de forma, rótulo |
| C0-AG-01 Arreglo General (A1, 1:50) | `C0_arreglo_general.dxf/.pdf/.png` | perfil, planta de cubierta, planta bajo cubierta, planta de cabina y de techo; mamparos y cuadernas; niveles de piso; figuras humanas de 1,75 m; escaleras; 11 butacas; puertas/salidas; baño; barandas; embarco, balsa, puesto de reunión; motores/ejes/hélices/timones; tanques; mástil; cuadros de características, tanques y niveles; rótulo |

Capas: CASCO, ESTRUCTURA, EQUIPOS, TANQUES, COTAS, TEXTO, PERSONAS, EJES (+ ESCALERAS, SEGURIDAD, CUADERNAS, LINEAS_AGUA, BUTTOCKS, TABLA, MARCO).
Los PNG son vistas previas de baja resolución (45 dpi).

## Fuentes de datos
- Casco: `calculos/agente3/casco.py`, `casco_params.json`, `salida_c03/offsets_semimangas.csv` (A3-30).
- Arreglo: `calculos/agente3/salida_c04/arreglo_general.json`, `mamparos_espacios.csv`, `tanques_c04_A3.csv`, `valores_finales_C0.md` (A3-25, A3-30; ratificado por A4-20).
- Tanques/valores: `equipo/decisiones_agente4.md` (A4-14 a A4-20).

## Reservas
- Los tanques se dibujan como cajas recortadas por el casco (forma final: C0.4.2/A4); dimensiones de motor + reductor y forma del timón son [EST].
- Altura libre en E2 (1,58 m) y E1 (1,5 m) menor que 1,75 m (se anota: acceso agachado).
- Escotillas de motor (1,9 m) y brazolas de 450 mm: abiertas (A3-30).
