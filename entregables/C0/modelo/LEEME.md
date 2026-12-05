# Modelo 3D y modelo de tanques C0 (paquete para Maxsurf)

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
| `arreglo/arreglo_general.json`, `arreglo/mamparos_espacios.csv` | Posición de mamparos, espacios y equipos |
| `scripts_fuente/casco.py`, `casco_params.json`, `tanques.py` | Generadores (reproducen todo el paquete) |

## Pasos en Maxsurf Modeler (casco)
1. *File > New Design* y, en *Data > Units*, fijar metros y toneladas.
2. *File > Import > DXF* (o *Import > Curves/DXF 3D*): elegir `casco/casco_3d.dxf`; marcar "unidades: metros" y "polilíneas 3D como curvas". Si Maxsurf pide mapeo de capas, importar SECCIONES, QUILLA_RODA, PANTOQUE, TRANCANIL, ESPEJO y CUBIERTA como curvas; el resto (LINEAS_AGUA, LONGITUDINALES) son de control.
3. Crear la superficie del casco con *Surface > Add* de control de red mínima y ajustar puntos de control sobre las secciones (casco de pantoques duros: usar una superficie por panel -fondo, costado, cubierta, espejo- con aristas vivas en quilla, pantoque y trancanil; cada sección es una recta por tramos de 3 puntos). Alternativa: cargar `offsets_puntos.csv` en una hoja de cálculo y crear los paneles con *Control Point > Import points*.
4. *Data > Frame of Reference*: perpendicular de popa (AP) en **x = 0,000 m** (espejo en la flotación de diseño), perpendicular de proa (FP) en **x = 19,500 m**, línea base (Baseline) en **z = 0,000 m**.
5. *Data > Coefficients* (o *Analysis > Hydrostatics*): longitud (Lpp/Lw) **19,50 m**, calado **0,98 m**, densidad 1,025 t/m³ (agua de mar) y 1,000 (dulce).
6. Contrastar con `casco/hidrostaticas_mar_1025.csv` en T = 0,98 m: volumen 34,03 m³, desplazamiento 34,88 t, LCB 8,385 m, KB 0,691 m, KMt 4,693 m, TPC 0,795 t/cm, MTC 0,951 t·m/cm, Awp 77,6 m² (tolerancia usual: 1 %). Es la hidrostática de referencia sin asiento, no una condición de carga: la de diseño (plena carga) es 35,23 t, T 0,978 m con asiento de 8 cm por popa.

## Pasos en Maxsurf Stability (tanques y espacios)
1. Abrir el casco del paso anterior (*Open design*) y definir las condiciones de carga en *Loadcase*.
2. *Window > Tanks*: crear los 8 tanques. Opción A: importar `tanques/tanques_espacios_3d.dxf` (capas `TQ_*`) con *Tanks > Import geometry/DXF* y asignar cada capa a un tanque. Opción B (si falla la importación de sólidos): crear cada tanque como caja con los límites del CSV (x_popa, x_proa, y_babor, y_estribor, z_fondo, z_tope) y activar el recorte contra el casco ("clip to hull").
3. Para cada tanque cargar fluido, densidad (gasoil 0,85; aceite 0,89-0,90; agua dulce 1,000; aguas negras 1,010 t/m³) y permeabilidad (0,97 factor estructural; llenado máximo 98 %), según `tanques_maxsurf.csv`.
4. Los espacios `ESP_E1`...`ESP_E6` se definen como compartimientos de inundación con las permeabilidades del CSV ([EST]: E1 0,95; E2 0,85; E3 0,85; E4 0,95; E5 0,60; E6 0,95; vacío 0,95; lleno 0).
5. Cargar las condiciones de `tanques/condiciones_carga_c04.csv` y los pesos de `tabla_pesos_centros_c04.csv` (en calculos/agente4/tanques/salida/). Comparar los centros de cada tanque con `resumen_tanques.csv` (p. ej. combustible estribor/babor: 2 181 L geométricos, LCG 3,76 m, VCG 1,44 m).
6. Resultados esperados (plena carga): Δ 35,23 t, T 0,978 m, KG 1,838 m, GMt sólido 3,00 m (KMt 4,834 m con asiento); salida: Δ 34,81 t, KG 1,853 m, GMt 2,98 m.

## Reproducción del paquete
`cd calculos/agente3 && python3 c03_ajuste.py 0.43 && python3 c03_genera.py` (casco); `cd calculos/agente4/revision_c0 && python3 tanques_dxf_maxsurf.py` (tanques 3D).

## Limitaciones
- Sin superficie ni IGES (solo curvas); sin apéndices, skeg ni spray rails.
- Permeabilidades y densidades marcadas [EST] sin fuente en `fuentes/`.
- El piso de cabina se bajó a 2,95 m (R-06); KG y GMt canónicos corresponden a 3,05 m y bajarían ≈ 0,02 m el KG (pendiente de recálculo por el Agente 4).
