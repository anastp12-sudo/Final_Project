# F09 | Baltic Workboats (BWB) PILOT 20 WP y PILOT 22 WP (wave-piercing, aluminio)

**Consultada:** 2026-12-05. No se descargaron archivos a `fuentes/descargas/`: no hay licencia de reutilización explícita (folleto comercial) y la descarga directa por proxy falló (403); se citan solo URLs. Las imágenes y planos de arreglo general del folleto están como dibujos (no extraíbles como texto).

## Fuentes
1. Datasheet Pilot 20 WP: https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-20-WP.pdf
2. Datasheet Pilot 22 WP: https://bwb.ee/wp-content/uploads/2023/10/BWB-datasheet-PILOT-22-WP.pdf
3. Páginas de producto: https://bwb.ee/vessel/pilot-2000-wp/ ; https://bwb.ee/vessel/pilot-22-wp ; EE.UU.: https://balticworkboatsus.com/vessel/pilot-2000-wp/ (PDF técnico: https://balticworkboatsus.com/wp-content/uploads/sites/2/2018/03/Pilot-2000-WP.pdf, no consultado)
4. Folleto serie wave-piercing, ago. 2019 (**contiene desplazamiento y consumo a 28 kn**): https://bwb.ee/wp-content/uploads/2019/08/BWB-wawe-piercing-aug-2019-veeb3.pdf ; versión anterior https://bwb.ee/wp-content/uploads/2018/03/bwb-wp-series.pdf ; (en el folleto el "22 WP" aparece como **PATROL 22 WP**, lancha de patrulla).
Planos de arreglo general: el folleto los trae en pp. 18–21 (20 WP) y 32–35 (Patrol 22 WP), escala 1:2000; **no pude extraerlos** (texto solo con tabla de datos). Se requiere abrir el PDF a mano. Las páginas de producto no tienen GA.

## Datos (con unidad; origen entre corchetes)
| Dato | Pilot 20 WP | Pilot 22 WP / Patrol 22 WP |
|---|---|---|
| LOA | 20,3 m [1,3,4] | 22,0 m [2,3 pilot]; 21,97 m [4 patrol] |
| Manga | 6,0 m [1,3,4] | 6,4 m [2 datasheet]; 6,0 m [3 página]; 6,40 m [4 patrol] -> **discrepancia** |
| Calado máx. | 1,4 m [1,3,4] (EE.UU.: 4,6 ft) | 1,6 m [2,3 pilot]; 1,75 m [4 patrol] |
| Desplazamiento | **~33 t** [4]; "66 139 lb (30 t)" en página EE.UU. [3] (¿peso?); no figura en datasheet [1] | **~40 t** [4 patrol]; no figura en datasheet del pilot [2] |
| Motores | 2 x Volvo Penta D16MH, 478 kW c/u (956 kW) [1,3] | 2 x D16MH, 2 x 478 kW [2]; 2 x 405 kW [4 patrol] |
| Reductores / hélices | 2 x ZF665(V); 2 hélices paso fijo (FPP) [1,3]; sin diámetro ni paso | 2 x ZF665V (i = 2,517:1); 2 FPP de 5 palas [2,4]; sin diámetro |
| Velocidad | 28 kn [1,3]; 30–31 kn máx. [3 EE.UU., 4]; 22 kn crucero [3 EE.UU.] | 25 kn [2]; 22 kn [4 patrol] |
| Consumo | **150 L/h a 22 kn** [1]; 37 gal/h = 140 L/h a 22 kn [3 EE.UU.]; **220 L/h a 28 kn** [4] | no figura en datasheet [2]; **150 L/h a 20 kn** [4 patrol, 2 x 405 kW, ~40 t] |
| Autonomía | >400 MN a 22 kn [1]; ~400 NM [4]; 300 NM [3 EE.UU. y bwb.ee] | ca. 300 MN [2,4] |
| Tanques | combustible 3000 L; agua 500 L; aguas negras 500 L; grises 300 L [1,4] | 3000 / 500 / 500 L [2,3] |
| Personas | 2 tripulantes + 8 prácticos [1,3] | 3 tripulantes + 8 prácticos [2]; 2–3 [3] |
| Ruido timonera | 59 dB a 22 kn [1]; 63 dB a 28 kn [4] | 62 dB a 20 kn [2] |
| Casco | aluminio 6061-T6 [3 EE.UU.]; doble pantoque, proa wave-piercing + flare, autoadrizable; tuneles de hélice con timones grandes [4] | clasificado Lloyd's Register SSC [2,3] |
Anomalía del datasheet del 22 WP [2]: lista "100 passenger places, 100-person lounge, 5 sillas de ruedas, 40 bicicletas" (parece mezclado con otra unidad; **no usar**).

## Verificación del dato "150 L/h a 22 kn"
- Es real (datasheet del astillero [1], condición **no declarada**: ni carga, ni estado de mar, ni % MCR). La página de EE.UU. [3] dice 140 L/h a 22 kn. Es coherente con la autonomía: 3000 L / 150 L/h = 20 h x 22 kn = 440 MN (>400 MN) sin reserva.
- Del folleto [4] el 20 WP consume 220 L/h a 28 kn (7,9 L/MN) con 956 kW instalados y 31 kn de máxima. Con SFC ~215 g/kWh y diésel 0,84 kg/L [ambos **estimados**]: 150 L/h -> ~590 kW (~61 % de 956 kW); 220 L/h -> ~860 kW (~90 %). Es consistente, pero sin SFC ni curva de potencia real no es verificable.
- El desplazamiento ~33 t del folleto es "approx.", no dice si es lanzamiento, rosca o carga de prueba. Por lo tanto el 6,8 L/MN es una cifra de astillero para condición **no especificada**, probablemente de pruebas con carga parcial [no verificado].

## Relevancia para nuestra lancha (Lw 19,5 m, B 6,0 m, T 0,98 m, Δ 35,2 t, 21 kn)
- 20 WP: misma manga (6,0 m), Δ ~33 t vs 35,2 t, 956 kW vs 1038 kW instalados: es el modelo más parecido; a 22 kn consume 6,8 L/MN contra 11,2 L/MN adoptado (ver F10).
- **Calado**: 1,4 m (20 WP) y 1,6 m (22 WP) contra 1,15 m con hélices adoptado. Los datasheets no aclaran si es calado "con hélices/timones"; es **calado máximo**, o sea con apéndices -> señal de que 1,15 m puede ser optimista; pedir/verificar la definición. El Pilot 15 WP: 0,8 m [4], Damen Stan Pilot 1905 (waterjet): 1,1 m (F10).
- **Hull wave-piercing de doble pantoque**: no es pantoque simple. Los datos de resistencia de la lancha (F07) y aceleración (F08, F09) los comparten conceptualmente.
- Seakeeping publicitado por BWB (serie WP, ensayo comparativo con casco convencional del mismo tamaño en olas de proa): aceleración vertical significativa en proa -54 % a 25 kn (más a 30 kn); amplitud significativa 2/3; slamming >2 g cinco veces menos frecuente [4]. Es dato de fabricante, sin metodología -> "no verificado".
- Arreglo general (pedido A3): **no disponible como texto**; ver pp. 18–21 del folleto [4] (necesita lectura manual). Quedan sin dato: Lw, desplazamiento rosca/plena, calado con/sin hélices, tanque de agua en planta, ubicación de sala de máquinas y escotillas.
