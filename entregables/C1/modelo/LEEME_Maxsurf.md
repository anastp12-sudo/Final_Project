# Repetir el cálculo del cuadernillo C1 en Maxsurf Stability

Maxsurf Stability no estuvo disponible: el cuadernillo se calculó con el programa propio de `motor/`. Para contrastar:

1. **Geometría.** Importar `arreglo/casco_C0_formas.igs` (o `casco_3d.dxf`, curvas; es el casco exterior sin el vacío del túnel, idéntico en v14: A3-187). **Túnel de hélice (v14):** es un vacío local en la popa; sus secciones están en `arreglo/tunel_secciones_v14.csv` (d/D 4 %, D_t 1,08 m, cielo z 0,770 m, largo 2,99 m, rampa 12°, 2 túneles, vacío total 0,429 m³): restarlas del casco (o modelar el casco con el túnel) antes de calcular, porque las hidrostáticas de `datos/` ya lo incluyen en Maxsurf Modeler; ejes: x desde Ppp (+ proa), y + estribor, z desde la línea base. Frame of Reference: Ppp 0,000 / Ppr 19,500 / base 0. Offsets de control: `arreglo/offsets_puntos.csv`.
2. **Aberturas.** Cargar las de `arreglo/aberturas_c1.csv` (x, y, z del borde inferior; clase E/W/F/N) como "downflooding points" (usar las no estancas N y las estancas a la intemperie W/F).
3. **Tanques.** Definir los 8 tanques de `arreglo/tanques_listado.csv` (volumen bruto y útil; centros). Combustible 0,85 t/m³ [EST].
4. **Condiciones.** Cargar los ítems de `datos/c1_condiciones_items.csv` (masa, x, y, z por condición; `rho_iT` es la superficie libre ya calculada) o el resumen `datos/c1_condiciones_resumen.csv`.
5. **Configuración.** Libre trimado; densidad 1,025 t/m³; criterios K1–K9 del informe (HSC Anexo 8 + IS Code + propios); presión de viento 504 Pa, balance 15°, área lateral 48–50 m² con su centroide a **2,46 m sobre la línea base (1,51 m sobre la flotación de C1)**; el brazo del viento se mide hasta T/2 (1,98–1,99 m): no cargar 1,98 m como altura sobre la flotación, porque desplazaría el centroide 0,48 m (A4-118).
6. **GM de referencia.** El GM canónico del cuadernillo es GMc = KMt − KGv con el KMt del programa propio (asiento libre, malla fina); p. ej. C5 (v14): KMt 4,326 − KGv 1,820 = **2,506 m**. El GM que Maxsurf obtenga de la pendiente de GZ puede diferir hasta ±1 % (`datos/c1_a118_canonico.csv`, columna `GM_pendiente_GZ`). Agua dulce: repetir con 1,000 t/m³ (`datos/c1_a118_agua_dulce_K1_K9.csv`; la misma carga cala ≈ 1,1 cm más).
7. **Comparar** contra `datos/hidrostaticas_motor.csv` (±1 %), `datos/gz_curvas.csv` (±0,01 m), `datos/kn_cruzadas.csv` (±1 %), `datos/kg_critico.csv` y `datos/criterios_condiciones.csv`.

Δ de plena carga v14: 34,404 t (T 0,974 m). Hélice Ø 1,00 m y ejes paralelos no afectan la estabilidad más que por el peso y el vacío ya incluidos. Cargar el peso del túnel (0,161 t) y del motor D16 MH + ZF 2050 A (4,058 t) como ya están en `datos/c1_condiciones_items.csv`.

Variante A = casco hasta la cubierta (rige). Para la variante B agregar la casilla (44,0 m³).
