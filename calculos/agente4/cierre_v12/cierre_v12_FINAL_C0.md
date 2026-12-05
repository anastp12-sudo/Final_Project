# CIERRE v12 (FINAL C0) – A4-76 – camas, cocina y toilette bajo cubierta (A3-104…108)
Estado: **A4 ratifica A3-104…108 con condiciones** (ver A4-76/77 en `equipo/decisiones_agente4.md`); tabla v11 SUPERADA. Sin commit ni push.
Reproducir: `cd calculos/agente4/cierre_v12 && python3 -I cierre_v12.py` (salida/cierre_v12.txt, sensibilidades_v12.csv, condiciones_carga_v12.csv, balance_transversal_v12.csv).
Cambio de código: `tanques/layout_A4.py` toma banda (`signo_banda`) y x de TAD/TAN/TAG de la zona de A3 (antes TAG fijo a babor). El control reconstruye v11 con el JSON anterior (`entregables/C0/modelo/arreglo/arreglo_general.json`) y reproduce v11 (Δ 34,578; LCG 8,220; KG 1,874; T 0,970; asiento 7,0 cm).

## Resultado (plena carga, casco 12,5 t)
v11 → v12: ΔΔ +0,095 t (+0,28 %), ΔLCG +0,037 m, ΔKG −0,0138 m, ΔGMt +0,018 m, ΔT +0,26 cm, asiento 7,0 → 5,5 cm por popa; coincide con A3 (+0,095 / +0,037 / −0,0138; GMt +0,014 y calado +0,12 cm: diferencia por KMt con T, no relevante).
Escora (TCG completo, incl. sólidos asimétricos y superficie libre): v11 +0,011°; **v12 +0,135° a estribor** (TCG +0,0066 m; A3: +0,0074 m, +0,15°). Peor de 54 combinaciones (TAD/TAN/TAG × 0/50/100 %, combustible 100/10 % simétrico): **+0,26°**. No hace falta simetrizar. Con combustible desbalanceado (ES 100 %, BR 10 %) la escora es +2,7° igual que en v11 (+2,7°): el cambio de A3 no la empeora; se controla con consumo alternado.

## Valores canónicos C0 **v12 (FINAL)** (ÚNICA tabla vigente; **v11 SUPERADA**, y con ella v1–v10; en conflicto prima esta)
| ID | Variable | Valor v12 (diseño) | Banda / efecto | Origen |
|---|---|---|---|---|
| C0-01 | Δ plena carga / salida / llegada 10 % | **34,67 / 34,25 / 31,00 t** | casco 10,9–14,3 t: 32,83–36,74 t; 12,5 t + rosca +10 %: 37,43 t; 14,33 t + rosca +10 %: 39,75 t (extremo) | cierre_v12 [1][5] |
| C0-02 | Rosca (margen 15 %) / porte bruto | **28,88 t** / 5,80 t | 27,04–30,95 t según casco | cierre_v12 |
| C0-03 | T de diseño (con asiento); Tpp / Tpr | **0,973 m**; 1,001 / 0,945 m | 0,947–1,001 m; 1,010 m con rosca +10 % | cierre_v12 |
| C0-04 | Asiento plena / salida / llegada | **+5,5 cm (+0,16°) / +6,1 cm (+0,18°) por popa; −10,3 cm (−0,30°) llegada** | ≤ 0,5° ✓ | cierre_v12 [5] |
| C0-05 | LCG (plena) / LCG−LCB | **8,257 m = 0,4235 Lw / −0,134 m = −0,69 % Lw** (salida −0,77 %; llegada +1,56 % Lw, antes +1,35 %) | 8,219–8,296 m | cierre_v12 |
| C0-06 | KG plena / salida / llegada | **1,860 / 1,876 / 1,917 m** | 1,835–1,886 m | cierre_v12 |
| C0-07 | GMt sólido sin asiento (plena/salida/llegada); con asiento | **2,80 / 2,77 / 2,67 m**; 2,90 / 2,88 / 2,50 m (KMt 4,657) | banda 2,72–2,86 m; para C1 el menor: **2,50 m** (llegada con asiento) | cierre_v12 |
| C0-08 | R a 21 kn / P_E | **40,7 kN / ≈ 440 kW** (Savitsky acotado) | casco 10,9–14,3: 38,4–43,2 kN | cierre_v12 |
| C0-09 | MCR **requerida** (η_o 0,58; margen 15 %) | **1 018 kW** | η_o 0,55–0,65: 1 073–908; casco 962–1 082; 12,5 t + rosca +10 %: 1 104; peor razonable (14,3 t, η_o 0,55) 1 142 kW | cierre_v12 |
| C0-10 | Potencia **instalada** | **2 × 551 kW = 1 102 kW** (sin cambio; +8,2 % s/ req.) | cubre todo salvo 12,5 t + rosca +10 % (−0,2 %, despreciable), 14,3 t + η_o 0,55 (−3,5 %) y 14,33 t + rosca +10 % (1 180: −6,6 %); C2 decide | A3-85 |
| C0-11 | V al 90 % de 1 102 kW | **24,3 kn calma / 22,2 kn con +15 % servicio** | η_o 0,55: 23,5 / 21,4 kn ≥ 21 ✓ | cierre_v12 [4] |
| C0-12 | Consumo a 21 kn | **diseño 11,03 L/MN = 232 L/h** / esperado 8,56 L/MN = 180 L/h | casco 10,9–14,3: 10,43–11,73 L/MN | cierre_v12 |
| C0-13 | Combustible útil / autonomía a 21 kn | **4 315 L (sin cambio) / 391 MN (326 MN con reserva 20 %); reserva real 30,3 %** (necesario 3 973 L) | 12,5 t + rosca +10 %: 20,1 % (límite); 14,33 t + rosca +10 %: 12,5 % (incumple 20 %) | cierre_v12 |
| C0-14 | Habilitación / eléctrico / parabrisas 12+12 | sin cambio + cocina/toilette bajo cubierta y 5 ítems nuevos (+0,078 t sin margen; +0,090 t con 15 %) | – | A3-104/108 |
| C0-15 | Tanques TAD/TAN/TAG | **TAD x 10,3–11,1, y +0,9…+1,8 (z 0,823; 197 L útiles); TAN x 11,2–12,0, y −1,8…−0,9 (z 0,724; 118 L); TAG x 11,2–12,0, y +0,9…+1,8 (z 0,694; 98,5 L)**; huelgo TAD–TAG 0,10 m; sin solapes; topes < base de cucheta 1,00 (huelgo 0,18/0,28/0,31 m); combustible sin cambio | – | cierre_v12 [6] |
| C0-16 | Escora estática por tanques/sólidos | **+0,135° (estribor) plena carga; peor combinación +0,26°** (criterio A4 ≤ 1°); TCG +0,0066 m | desbalance de combustible 100/10 %: +2,7° (igual que v11; consumo alternado obligatorio) | cierre_v12 [7] |
**Puntos NO cerrados:** (7) masas [EST] de A3-98/104 (≈ 0,3 % de Δ) sin verificar hasta C3; (8) llegada LCG−LCB +1,56 % Lw (> 1 %; asiento −0,30° ≤ 0,5° ✓) a vigilar por A7; (9) TAD de 0,8 m de largo útil 197 L vs 200 L (−1,5 %, heredado); (10) criterio de escora ≤ 1° es [EST A4] (no está en Ord. 4-17).
