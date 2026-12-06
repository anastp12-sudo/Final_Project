# Modelo 3D y modelo de tanques C0 FINAL v13 (paquete para Maxsurf)

Lancha de prácticos LOA 21 m. Unidades: m, t, grados. Ejes: x desde la perpendicular de popa (Ppp = espejo en la flotación, x = 0) positivo a proa; y positivo a estribor, 0 en crujía; z desde la línea base (canto inferior de la quilla en crujía, tramo recto), positivo hacia arriba. DXF en R2010 con INSUNITS = 6 (metros).

Aclaración de alcance: en este equipo no se dispuso de Maxsurf; el casco y los tanques se modelaron con Python (`scripts_fuente/casco.py`, `tanques.py`). El DXF 3D del casco contiene **curvas** (polilíneas 3D), no una superficie ni un IGES: sirve para rearmar el casco (loft) en Maxsurf Modeler. Los tanques se entregan como sólidos cerrados (3DFACE + secciones) recortados por el forro y también como tabla de límites (CSV), para recrearlos como cajas con "clip to hull" si la importación DXF falla.

## Contenido
| Ruta | Descripción |
|---|---|
| `casco/casco_3d.dxf` | 42 secciones (polilínea 3D de 3 puntos: trancanil-pantoque-quilla) más líneas de agua, longitudinales, cubierta, espejo, quilla/roda, pantoque, trancanil, perpendiculares y flotación de diseño. Capas: SECCIONES, CUBIERTA, LINEAS_AGUA, LONGITUDINALES, QUILLA_RODA, PANTOQUE, TRANCANIL, ESPEJO, PERPENDICULARES, FLOTACION_DISENO |
| `casco/offsets_semimangas.csv`, `casco/offsets_puntos.csv` | Offsets por cuaderna (#0 a #41, cada 0,5 m): semimangas a z = 0 a 3,5 m cada 0,25 m, y formato largo (x, y, z) de los 3 puntos por sección |
| `casco/hidrostaticas_mar_1025.csv`, `casco/hidrostaticas_dulce_1000.csv` | Hidrostáticas por calado (cada 0,05 m), para contrastar con Maxsurf |
| `tanques/tanques_espacios_3d.dxf` | 8 tanques (`TQ_<nombre>`) y 6 espacios (`ESP_E1`...`ESP_E6`) como sólidos cerrados recortados por el casco, más `REF_EJES` (Ppp y Ppr) |
| `tanques/tanques_maxsurf.csv` | Por tanque/espacio: límites (x_popa, x_proa, y_babor, y_estribor, z_fondo, z_tope), fluido, densidad, volumen geométrico, permeabilidad, llenado máximo 98 %, capa DXF |
| `tanques/resumen_tanques.csv`, `tabla_<TANQUE>.csv`, `espacios_A4.csv`, `condiciones_carga_c04.csv` | Centros esperados, tablas de sondaje (21 niveles), volúmenes de espacios y condiciones de carga para comparar con Maxsurf Stability |
| `arreglo/arreglo_general.json`, `arreglo/mamparos_espacios.csv`, `arreglo/verificaciones_c04.csv`, `arreglo/evacuacion_c04.csv`, `arreglo/circulacion_c06.csv`, `arreglo/circulacion_c06_evac.csv`, `arreglo/valores_finales_C0.md` | Posición de mamparos, espacios, equipos, escaleras, salidas; verificación normativa (142 verificaciones: 129 cumplen, 12 falta dato, 1 no cumple (cobertura estática de la hélice); Ord. 4-17 y analogía HSC/ISO; A3-120) y evacuación estimada [EST] (v13: 125,4 / 174,9 s ≤ 180 s) |
| `scripts_fuente/casco.py`, `casco_params.json`, `tanques.py` | Generadores del casco (v13, p_c 1,3) y módulo de tanques de A4 (histórico v7: los tanques v13 se generan con `calculos/agente3/c04_cierre_trim.py` desde `scripts/tanques_dxf_c0.py`) |

## Pasos en Maxsurf Modeler (casco)
1. *File > New Design* y, en *Data > Units*, fijar metros y toneladas.
2. *File > Import > DXF* (o *Import > Curves/DXF 3D*): elegir `casco/casco_3d.dxf`; marcar "unidades: metros" y "polilíneas 3D como curvas". Si Maxsurf pide mapeo de capas, importar SECCIONES, QUILLA_RODA, PANTOQUE, TRANCANIL, ESPEJO y CUBIERTA como curvas; el resto (LINEAS_AGUA, LONGITUDINALES) son de control.
3. Crear la superficie del casco con *Surface > Add* de control de red mínima y ajustar puntos de control sobre las secciones (casco de pantoques duros: usar una superficie por panel -fondo, costado, cubierta, espejo- con aristas vivas en quilla, pantoque y trancanil; cada sección es una recta por tramos de 3 puntos). Alternativa: cargar `offsets_puntos.csv` en una hoja de cálculo y crear los paneles con *Control Point > Import points*.
4. *Data > Frame of Reference*: perpendicular de popa (AP) en **x = 0,000 m** (espejo en la flotación de diseño), perpendicular de proa (FP) en **x = 19,500 m**, línea base (Baseline) en **z = 0,000 m**.
5. *Data > Coefficients* (o *Analysis > Hydrostatics*): longitud (Lpp/Lw) **19,50 m**, calado **0,98 m**, densidad 1,025 t/m³ (agua de mar) y 1,000 (dulce).
6. Contrastar con `casco/hidrostaticas_mar_1025.csv` en T = 0,98 m: volumen 33,71 m³, desplazamiento 34,55 t, LCB 8,345 m, KB 0,686 m, KMt 4,441 m, TPC 0,764 t/cm, MTC 0,882 t·m/cm, Awp 74,5 m² (tolerancia usual: 1 %; `calculos/agente3/salida_c03/resumen_c03.txt`). Es la hidrostática de referencia sin asiento, no una condición de carga: la de diseño (plena carga v13, cierre de A4: `calculos/agente4/cierre_v13/salida/cierre_v13.txt`) es Δ 32,91 t (banda de casco 31,07–34,98 t), T 0,952 m en Lw/2 con asiento de 7,3 cm por popa (Tpp 0,989 / Tpr 0,915 m; A4-94). El casco es el de p_c 1,3 (A3-118/119); el 1,6 de la v12 está superado.

## Pasos en Maxsurf Stability (tanques y espacios)
1. Abrir el casco del paso anterior (*Open design*) y definir las condiciones de carga en *Loadcase*.
2. *Window > Tanks*: crear los 8 tanques. Opción A: importar `tanques/tanques_espacios_3d.dxf` (capas `TQ_*`) con *Tanks > Import geometry/DXF* y asignar cada capa a un tanque. Opción B (si falla la importación de sólidos): crear cada tanque como caja con los límites del CSV (x_popa, x_proa, y_babor, y_estribor, z_fondo, z_tope) y activar el recorte contra el casco ("clip to hull").
3. Para cada tanque cargar fluido, densidad (gasoil 0,85; aceite 0,89-0,90; agua dulce 1,000; aguas negras 1,010 t/m³) y permeabilidad (0,97 factor estructural; llenado máximo 98 %), según `tanques_maxsurf.csv`.
4. Los espacios `ESP_E1`...`ESP_E6` se definen como compartimientos de inundación con las permeabilidades del CSV ([EST]: E1 0,95; E2 0,85; E3 0,85; E4 0,95; E5 0,60; E6 0,95; vacío 0,95; lleno 0).
5. Cargar las condiciones de `tanques/condiciones_carga_c04.csv` y los pesos de `tanques/tabla_pesos_centros_c04.csv`. Comparar los centros de cada tanque con `resumen_tanques.csv` (p. ej. combustible estribor/babor: 2 305 L geométricos cada uno, útil total 4 315 L, LCG 3,84 m, VCG 1,385 m; A3-77, A4-53; sin cambio en v13).
6. Resultados esperados (plena carga): Δ 32,91 t, T 0,952 m, LCG 8,193 m, KG 1,787 m, GMt sólido 2,60 m (sin asiento; 2,73 m con asiento); salida: Δ 32,48 t, KG 1,802 m, GMt 2,58 / 2,72 m; llegada: Δ 29,24 t, KG 1,838 m, GMt 2,47 / 2,32 m (A4-91…97, `condiciones_carga_c04.csv` = `cierre_v13/salida/condiciones_carga_v13.csv`). **`tabla_pesos_centros_c04.csv` sale de la cadena de A3 (`c04_cierre_trim.py`): LCG 8,206 m y KG 1,780 m en plena carga (A3-118: +0,013 m y −0,007 m respecto de A4); la tabla vigente es la de A4.** Casillaje 1,4 t en (x 10,0; z 4,5) y fondeo/defensas 0,65 t con 0,4 t a x 16,0 (centro del grupo x 14,654).

## Reproducción del paquete
`cd calculos/agente3 && python3 c03_genera.py` (casco con astilla de proa P1 y p_c 1,3, salida_c03; NO correr `c03_ajuste.py`: pisaría `casco_params.json` con p_c 1,6, A3-118); `cd entregables/C0/scripts && python3 tanques_dxf_c0.py` (tanques 3D v13, escribe en modelo/tanques; `python3 actualiza_modelo_c0.py` copia casco, arreglo y scripts fuente).

## Limitaciones
- `casco/casco_C0_v13.igs` (IGES del casco v13, a verificar su importación en Maxsurf); el DXF 3D sigue siendo solo curvas; sin apéndices, skeg ni spray rails (descartados, A3-79).
- Casco de pantoques duros con p_c 1,3 (iE 14,5°): `beta_pts` sin cambio; la V profunda NO se adopta (queda como propuesta separada, sin crédito de resistencia; A3-118). El pañol E5 tiene la esquina inferior exterior recortada desde x 16,35 (chaflán, volumen 2,64 m³, −1 %; se ve en `arreglo/C0_arreglo_general.dxf`; el espacio `ESP_E5` de `tanques/` es la caja intersectada con el casco) y la caja de cadenas es de dos cajas (|y| ≤ 0,5 hasta x 18,6 y nicho |y| ≤ 0,37 hasta x 19,0).
- Valores [NV]: casco de aluminio 12,5 t (banda 10,9–14,3 t), potencia 551 kW por motor, η_o 0,58 (0,55–0,65) y descenso del reductor 0,38 m.
- Permeabilidades y densidades marcadas [EST] sin fuente en `fuentes/`.
- El piso de cabina está a 2,95 m (R-06) y el KG/GMt v13 ya lo incluyen. Alojamiento E4 con piso rebajado a 0,36 m, cuchetas a 1,10 m, cocina (estribor) y toilette (babor) bajo cubierta en x 12,5–13,9 m (A3-104); tanques de agua bajo cuchetas (TAD x 10,3–11,1 estribor; TAG x 11,2–12,0 estribor; TAN x 11,2–12,0 babor).
