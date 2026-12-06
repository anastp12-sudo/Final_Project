# F49 - Motores marinos de alta velocidad de ~500-650 kW (candidatos para C2.6)

Fecha de consulta: 2026-12-06. Lectura por WebFetch de fichas de fabricante (resumen); sin PDF original descargado. [NV] = no figura en lo leído. Complementa y corrige F04. Todas las potencias son en el volante (kW) salvo indicación.

## Supuestos de C0 contra los que se compara (de `equipo/decisiones_agente4.md` y `revisiones_agente5.md`)
2 x 551 kW; hélice ≈ 850 rpm; MCR requerida 965 kW (total) / 1 038 kW adoptada A4-10; η_o 0,58; ηG 0,97; ηS 0,98; sfoc 0,215 kg/kWh (dimensionado) y 0,205 (esperado).

## Tabla de candidatos reales
| Motor | Rating | kW @ rpm | Cilindrada L | Peso kg | sfoc g/kWh | Fuente |
|---|---|---|---|---|---|---|
| **Cat C18 (comercial)** | A | 339-447 @ 1800 | 18,1 | 1814-1950 (seco) | 207-215 | Cat spec sheet (scene7), https://s7d2.scene7.com/is/content/Caterpillar/CM20260925-744a3-0da7b |
| | B | 412 y 500 @ 2100 | | | 217,1 / 219,6 | idem |
| | C | 533 (715 bhp) @ 2100 | | | 219,6 | idem |
| | **D** | **577 (775 bhp)** y 599 (803 bhp) @ 2100 | | | 218,5 / 220,8 | idem |
| | D² (agua de mar en postenfriador) | 651 @ 2200 | | | 216,0 | idem |
| | E | 747 @ 2300; 847 @ 2300 | | | 224,5 / 214,5 | idem |
| **Volvo Penta D16 MH** (16,12 L, 6 L) | Rating 2, servicio medio comercial | **551 (750 hp) @ 1900** (RC: 516) | 16,12 | 1750 (HE) / 1624 (KC) / 1945 (RC) bobtail | 198 (1200 rpm) a 215 (1900 rpm) | https://pubs.volvopenta.com/publications/47708488 |
| | Rating 1 | 441 y 478 @ 1800 | | | 203-207 | idem; par máx. 3 092-3 267 N·m a 1 200 rpm |
| **MTU 8V 2000 M72** | M72 (carga alta, 1B) | **720 @ 2250** | 17,9 | 2590 (con reductor ZF 2000) | 207 a plena potencia; 214 a 1950 rpm/475 kW (curva hélice) | http://tdxltd.co.nz/app_docs/MTU 8V&10V2000M72.pdf |
| **MTU 10V 2000 M72** | M72 | 900 @ 2250 | 22,3 | 3050 (con reductor ZF 3000) | 206; 209 a 1950 rpm/585 kW | idem |
| Scania DI16 072M (V8, 16,4 L) | IFN/Patrol | 552 (750 hp) y 588-662 kW; rpm del rating [NV: F04 indica 2100 IFN / 2300 patrulla] | 16,4 | ~1660-1670 | [NV] (225 en 304M 846 kW) | https://www.scania.com/content/dam/scanianoe/market/au/products-and-services/engines/marine/Technical-Data_Issue-13.pdf (solo tablas de rechazo de calor leídas) |
| Scania DI13 077M | | 515 y 551 kW (700/750 hp) [rpm NV] | 12,7 | ~1295 | [NV] | idem |
| MAN D2676 LE4xx | | 412 y 478 kW @ 2100 | 12,42 | 1215 | 209-225 | https://pdf.nauticexpo.com/pdf/man-rollo/d2676/69441-129441.html; no alcanza 551 |
| MAN D2862 LE44x | ICFN | 735 @ 1800 | 24,24 | 2270 | 192,3 | F04 (man.eu) |
| Cat C32 (V12, 32,1 L) | A-E | rango 492-1 193 kW; 1 600-2 300 rpm; p. ej. 492 @ 1800, 708 @ 1600, 895 @ 2000, 970 @ 2100, 1081 @ 2300 | 32,1 | [NV] | [NV] | https://www.cat.com/en_US/products/new/power-systems/marine-power-systems/commercial-propulsion-engines/18499457.html . Sobredimensionado en peso/volumen (1 528 x 2 284 mm) |
| Cummins QSM11 (10,8 L) | HO/GS | 493 @ 2300; 526 @ 2500; 474 @ 2300; 449 @ 2300 | 10,8 | 1188 (seco) | ≈ 127,9 L/h a 493 kW (g/kWh no informado en la hoja [NV]; 127,9 L/h a 493 kW) | https://www.sbmar.com/wp-content/uploads/2015/11/QSM11EngineSpecs.pdf ; no alcanza 551 kW; fecha de la hoja [NV] |
| Volvo Penta D13 | D13-900 (nauticexpo) | 662 @ 2300 (pleasure, rating 5) | 12,78 | 1560 | 209 | https://pdf.nauticexpo.com/pdf/volvo-penta/d13-900/21503-126791.html ; pleasure craft, no comercial; ratings comerciales NV |
| Cummins QSK19 | solo ficha G-Drive (grupos) leída | - | 19 | 1900 | - | no sirve (no es propulsión marina) |

No hallado en la búsqueda: MTU 8V 2000 M94/M93 y 6R 2000 (hojas de nauticexpo existen, no leídas), curvas de par y de potencia del Cat C18 por rating, curva de consumo del D16 MH a carga parcial (solo plena carga), Scania DI16 072M ficha completa (rpm, g/kWh), MAN D2862 con rating a 2100 rpm.

## Comparación con C0
1. **Potencia**: 551 kW existe exactamente en el Volvo D16 MH (rating 2, 551 kW), **pero a 1 900 rpm, no 2 100-2 300**. En Cat C18 el escalón más cercano es C (533 kW) y D (577 kW) a 2 100 rpm; el D 577 kW da 4,7 % de reserva sobre 551 kW. Scania DI16 072M 552 kW existe (rpm a confirmar).
2. **Régimen**: 2 100 rpm / 850 rpm = 2,47 (Cat C18); 1 900/850 = 2,24 (Volvo D16). Ambas relaciones caen en el rango de los reductores ZF 2050 A/3055 A (F50).
3. **Consumo**: sfoc de fichas = 198-221 g/kWh a plena carga (Volvo 215 a 1 900 rpm/551 kW; Cat 218,5 a 577 kW). El 0,215 kg/kWh de A4 coincide con Volvo/Cat; el 0,205 para consumo esperado solo con carga parcial (Volvo: 203-207 a 1 800 rpm; MTU 8V 207-214).
4. **Rating**: para servicio comercial usar rating de servicio medio (Volvo rating 2 "medium duty commercial"). Las definiciones de rating A-E de Cat (horas/año, factor de carga) no figuran en lo leído [NV]. Pedir curvas de hélice y de par al fabricante.
5. **Peso**: Volvo D16 MH 1 624-1 750 kg (2,95-3,18 kg/kW a 551 kW) y Cat C18 1 814-1 950 kg (3,1-3,4 kg/kW a 577 kW) [cálculo del investigador]. El supuesto de A4 (2,4 kg/kW, tomado del Scania DI13: 1 295 kg a ~540 kW) es **optimista** frente a estos dos: +0,3 a +0,5 t por motor, o sea +0,6 a +1,0 t en total. A3/A4 deben revisar pesos y LCG.
6. **MCR**: 2 x 551 kW = 1 102 kW instalados; cubre la MCR de 1 038 kW (A4-10, 94 %) y los 965 kW requeridos (88 %). Con 2 x 577 kW (Cat C18 D) = 1 154 kW.

## Para qué tarea
C2.6, C2.5, C2.7. A3 (peso/arreglo de motores).
